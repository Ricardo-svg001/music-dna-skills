"""Browse lyric forms and check one Mandarin stanza per invocation."""
import argparse
import json
from pathlib import Path
import sys

database = Path(__file__).resolve().parents[1] / "references" / "mandarin.jsonl"


def load_forms():
    forms = []
    for line in database.read_text(encoding="utf-8").splitlines():
        form = json.loads(line)
        lengths = [sum(map(int, part.split("+"))) for part in form["phrases"].split()]
        if (lengths != form["lengths"] or
                not len(lengths) == form["lines"] == len(form["pattern"]) == len(form["finals"].split())):
            raise ValueError(form["title"] + form["section"])
        if len(form["roles"]) != len(lengths) or not form["syntax"] or not form["density"]:
            raise ValueError(f"詞格註記不完整：{form['title']} {form['section']}")
        forms.append(form)
    return forms


def counted_letters(line):
    letters = "".join(c for c in line if c.isalnum())
    if any(c.isascii() or c.isdecimal() for c in letters):
        raise ValueError("請先移除標籤，將英數按唱法展開成等音節漢字。")
    return letters


def check(lengths, pattern):
    lines = []
    for line in sys.stdin:
        try:
            letters = counted_letters(line)
        except ValueError as error:
            raise SystemExit(str(error)) from error
        if letters:
            lines.append(letters)
    valid = len(lines) == len(lengths)
    for i in range(max(len(lengths), len(lines))):
        if i >= len(lines):
            print(i + 1, "缺句")
        elif i >= len(lengths):
            print(i + 1, "多句")
        else:
            actual = len(lines[i])
            valid &= actual == lengths[i]
            print(i + 1, f"{actual}/{lengths[i]}字", pattern[i], lines[i][-1])
    print("句數字數符合，請另核韻" if valid else "請修正句數或字數")
    return 0 if valid else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="")
    parser.add_argument("--id", type=int)
    parser.add_argument("--density", help="密韻、隔句韻、疏韻、自由或混合韻位")
    parser.add_argument("--role", help="搜尋逐句功能，例如反轉、等待")
    parser.add_argument("--syntax", help="搜尋句法，例如排比、復沓")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--lengths")
    parser.add_argument("--pattern")
    args = parser.parse_args()
    forms = load_forms()
    if args.lengths or args.pattern:
        if not (args.lengths and args.pattern and args.check) or args.id is not None:
            parser.error("自訂格請一起提供 --lengths --pattern --check，省略 --id")
        try:
            lengths = list(map(int, args.lengths.split(",")))
        except ValueError:
            parser.error("請用半形逗號分隔整數")
        if min(lengths) < 1 or len(lengths) != len(args.pattern) or not args.pattern.isascii() or not args.pattern.isalpha() or not args.pattern.isupper():
            parser.error("每句需要正整數字數和一個大寫韻位")
        return check(lengths, args.pattern)
    if args.id is not None:
        if not 1 <= args.id <= len(forms):
            parser.error("查無此編號")
        form = forms[args.id - 1]
        if args.check:
            return check(form["lengths"], form["pattern"])
        print(json.dumps(form, ensure_ascii=False))
    elif args.check:
        parser.error("請指定 --id 或自訂格")
    else:
        for index, form in enumerate(forms, 1):
            name = " ".join(form[key] for key in ("artist", "title", "section"))
            if args.density and args.density != form["density"]:
                continue
            if args.role and not any(args.role in role for role in form["roles"]):
                continue
            if args.syntax and args.syntax not in form["syntax"]:
                continue
            if args.query in name:
                print(index, name, form["lengths"], form["pattern"], form["syntax"], form["density"])


if __name__ == "__main__":
    sys.exit(main())
