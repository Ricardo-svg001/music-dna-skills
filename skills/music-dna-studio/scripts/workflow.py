"""Validate a Music DNA job and record evidence for each distinct revision."""
import argparse
import hashlib
import json
import re
import sqlite3
import sys
from pathlib import Path

from meter import counted_letters, load_forms

STAGES = ("資料", "音樂分析", "詞格分析", "創作規劃", "詞格制定", "填詞", "驗收", "編曲交稿")
MODES = {"analysis": (1, 2, 3), "prompt": (1, 2, 4, 8),
         "lyrics": (1, 3, 4, 5, 6, 7), "full": tuple(range(1, 9))}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, *keys):
    require(isinstance(obj, dict), "需要 JSON 物件")
    for key in keys:
        value = obj.get(key)
        require(isinstance(value, str) and value.strip() not in ("", "TODO", "待填"), f"請填寫 {key}")


def check_form(form):
    fields(form, "pattern")
    sizes = form.get("lengths")
    require(isinstance(sizes, list) and sizes and all(type(n) is int and n > 0 for n in sizes),
            "lengths 須為正整數陣列")
    pattern = form["pattern"]
    require(re.fullmatch("[A-Z]+", pattern) and len(pattern) == len(sizes), "每句須有一個大寫韻位")
    for mark in set(pattern) - {"X"}:
        require(pattern.count(mark) >= 2, f"{mark} 只有一個位置，請補配對或改 X")


def check_reference(form):
    if "template_id" not in form:
        return
    index = form["template_id"]
    catalog = load_forms()
    require(type(index) is int and 1 <= index <= len(catalog), "找不到指定段落範本")
    template = catalog[index - 1]
    require(form["lengths"] == template["lengths"], f"第 {index} 筆範本的句數或字數不符")
    if template["pattern"] != form["pattern"]:
        fields(form, "rhyme_reason")
    roles = form.get("roles", template["roles"])
    require(isinstance(roles, list) and len(roles) == template["lines"]
            and all(isinstance(role, str) and role.strip() for role in roles), "每句須有一個寫作功能")


def verify(job):
    mode = job.get("mode")
    require(mode in MODES, "mode 可選 analysis / prompt / lyrics / full")
    stages = MODES[mode]
    for number in stages:
        detail = ""
        if number == 1:
            fields(job, "source", "audio")
            detail = job["source"] + "｜音訊 " + job["audio"]
        elif number == 2:
            fields(job, "dna", "evidence")
            detail = job["evidence"]
        elif number == 3:
            fields(job, "observation")
            form_id = job.get("reference_id")
            if form_id is None:
                fields(job, "custom_reason")
                detail = "自訂｜" + job["custom_reason"]
            else:
                forms = load_forms()
                require(type(form_id) is int and 1 <= form_id <= len(forms), "查無詞格編號")
                form = forms[form_id - 1]
                detail = f"已讀 #{form_id} {form['title']} {form['section']} {form['lengths']} {form['pattern']}"
                detail += f" {form['syntax']} · {form['density']} · {' → '.join(form['roles'])}"
        elif number == 4:
            fields(job, "plan")
            detail = job["plan"]
        elif number == 5:
            forms = job.get("forms")
            order = job.get("order")
            require(isinstance(forms, dict) and forms, "缺少 forms")
            require(isinstance(order, list) and order and all(isinstance(k, str) and k.strip() for k in order)
                    and set(order) == set(forms), "order 必須按順序列出所有計畫段落，重複段也要列出")
            for form in forms.values():
                check_form(form)
                check_reference(form)
            detail = " → ".join(order)
        elif number == 6:
            verses = job.get("verses")
            require(isinstance(verses, list) and len(verses) == len(order), "實際段數與 order 不符")
            for verse in verses:
                fields(verse, "type")
                require(isinstance(verse.get("lines"), list) and all(isinstance(s, str) for s in verse["lines"]),
                        "lines 須為字串陣列")
            detail = f"{len(verses)} 段"
        elif number == 7:
            detail = check_lyrics(forms, order, verses)
            fields(job, "review")
        elif number == 8:
            fields(job, "arrangement", "full_prompt", "short_prompt", "exclude", "direction")
            detail = job["arrangement"]
        yield number, detail


def check_lyrics(forms, order, verses):
    errors = []
    endings = []
    total = 0
    for index, (name, verse) in enumerate(zip(order, verses), 1):
        label = f"第{index}段 {name}"
        form = forms[name]
        lines = verse["lines"]
        if verse["type"] != name or len(lines) != len(form["lengths"]):
            errors.append(label + " 段名或句數不符")
            continue
        groups = verse.get("rhymes", {})
        readings = verse.get("readings", {})
        require(isinstance(groups, dict) and isinstance(readings, dict), label + " 韻部格式有誤")
        for pos, (line, size, mark) in enumerate(zip(lines, form["lengths"], form["pattern"]), 1):
            place = f"{label} 第{pos}句"
            try:
                chars = counted_letters(line)
            except ValueError as error:
                errors.append(f"{place} {error}")
                continue
            if len(chars) != size:
                errors.append(f"{place} {len(chars)}/{size}字")
                continue
            total += 1
            if mark == "X":
                continue
            final = readings.get(str(pos))
            allowed = groups.get(mark)
            if not (isinstance(final, str) and re.fullmatch("[a-zü]+", final)
                    and isinstance(allowed, list) and final in allowed):
                errors.append(f"{place} 尾字「{chars[-1]}」韻母 {final} 不合 {mark} {allowed}")
            endings.append(f"{index}.{pos} {chars[-1]}({final})")
    require(not errors, "；".join(errors))
    return f"{total}句符合，指定韻位 {len(endings)} 處（依填報讀音） " + " ".join(endings)


def run(path):
    job = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(job, dict), "任務須為 JSON 物件")
    encoded = json.dumps(job, sort_keys=True, ensure_ascii=False).encode()
    digest = hashlib.sha256(encoded).hexdigest()
    report = []
    passed = True
    try:
        for number, detail in verify(job):
            report.append(f"{number} {STAGES[number-1]}｜{detail}")
    except ValueError as error:
        passed = False
        mode = job.get("mode")
        if mode not in MODES:
            raise
        failed = MODES[mode][len(report)]
        report.append(f"{failed} {STAGES[failed-1]} 退回｜{error}")
    with sqlite3.connect(str(path) + ".sqlite3") as db:
        db.execute("CREATE TABLE IF NOT EXISTS checks (id INTEGER PRIMARY KEY, digest TEXT, passed INTEGER, report TEXT)")
        db.execute("BEGIN IMMEDIATE")
        last = db.execute("SELECT digest FROM checks ORDER BY id DESC LIMIT 1").fetchone()
        if last != (digest,):
            db.execute("INSERT INTO checks(digest, passed, report) VALUES(?,?,?)",
                       (digest, passed, json.dumps(report, ensure_ascii=False)))
        count = db.execute("SELECT COUNT(*) FROM checks WHERE passed=0 AND id > "
                           "(SELECT COALESCE(MAX(id),0) FROM checks WHERE passed=1)").fetchone()[0]
        rejected = db.execute("SELECT COUNT(*) FROM checks WHERE passed=0").fetchone()[0]
    print(f"Music DNA 4.2 · {job['mode']} · {digest[:12]} · 累計退回 {rejected} 次")
    print(*report, sep="\n")
    if passed:
        print("適用欄位與格式通過，來源、讀音和聽感仍由填報者核對。")
        return 0
    if count >= 3:
        print("連續三版未通過，請說明卡點並重新檢視規格。")
        return 3
    return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", type=Path)
    args = parser.parse_args()
    try:
        sys.exit(run(args.job))
    except (OSError, ValueError, TypeError, sqlite3.Error) as error:
        sys.exit(f"無法完成驗收：{error}")
