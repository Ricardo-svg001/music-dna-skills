---
name: music-dna-studio
description: Musikalische Merkmale aus 2 bis 5 Referenztiteln herausarbeiten und verbinden. Music-DNA-Datensätze, einen eigenständigen Entwurf und englische Prompts erstellen. Generierte Ergebnisse bewerten und gezielt weiterentwickeln.
license: MIT
metadata:
  version: "2.0"
---

# Music DNA Studio

Analysieren, entwerfen, generieren, bewerten und überarbeiten. Die Analyse auf Deutsch verfassen, sofern keine andere Sprache gewünscht ist. Ohne Generierungswerkzeug einsatzfertige Prompts liefern und das Ergebnis bewerten, sobald es vorliegt. Nur tatsächlich durchgeführte Generierungen und Hörprüfungen als solche angeben.

## Referenzen und Datensätze

Den installierten Skill `song-analysis-music-dna` verwenden oder den benachbarten [Songanalyse-Skill](../song-analysis-music-dna/SKILL.md) lesen. Wenn er fehlt, zunächst die vorgegebenen Merkmale, Gewichte und Einschränkungen anhand der folgenden Belegregeln ordnen. Falls eine vollständige Analyse nötig ist, um den ergänzenden Skill bitten.

Einheitliche Begriffe für Genre, Stimmung, Instrumente, Tempo und Rhythmus, Tonart und Harmonik, Gesang, Arrangement und Produktion verwenden. Nur so tief analysieren, wie es die Fusion erfordert. Aussagen als **Bestätigt**, **Audiomessung**, **Höreindruck** oder **Schlussfolgerung** kennzeichnen. Eine Quelle oder Aufnahmeversion, Methode und Zeitstelle nennen. Höreindrücke setzen tatsächliches Hören voraus. Halbes und doppeltes Tempo, Modulation und modale Mehrdeutigkeit beachten. Unbelegte Angaben offenlassen.

Pro Aufnahme diese Felder erfassen:

```text
song_title, artist, release_year, version, primary_genre, secondary_genres, mood, atmosphere, bpm, time_signature, musical_key, chord_progression, instruments, vocal_type, vocal_timbre, vocal_delivery, arrangement, production_style, emotional_progression, confidence_level, sources
```

Felder mit mehreren Werten einheitlich formatieren. Quelle und Belegstufe pro Feld zuordnen. Für die Gesamtbewertung zählt die am schwächsten belegte wichtige objektive Angabe: high bei übereinstimmenden Belegen, medium bei plausiblen, aber mehrdeutigen Messungen und low bei fehlenden oder deutlich widersprüchlichen Belegen. Sicherheit über die Stimmung erhöht die Sicherheit über Tempo oder Tonart nicht.

Beim Speichern zuerst nach einer bestehenden Music-DNA-Datenbank am angegebenen oder zugänglichen Ort suchen. Eine Tabelle bevorzugen, andernfalls `music_dna.csv` verwenden. Je eine Zeile pro Titel, Interpret und Version. Liveaufnahmen, Remixe, Remaster und Bearbeitungen getrennt halten. Mehrdeutige Versionen klären, wenn davon die Dublettenprüfung abhängt. Weiterhin gültige Felder und Quellen behalten.

## Fusion

- Zwei bis fünf Referenzen verwenden. Bei einer Referenz eine Einzelanalyse oder einen Entwurf anbieten. Bei mehr als fünf eine Auswahl treffen helfen.
- Pro Referenz zwei bis vier charakteristische, unabhängig verwendbare Merkmale herausarbeiten. Keine erkennbaren Melodien, Liedtexte oder charakteristischen Passagen übernehmen.
- Nichtnegative Gewichte auf insgesamt 100 % normieren. Bei ausschließlich null oder widersprüchlichen Vorgaben nachfragen. Ohne Vorgabe gleichmäßig gewichten und die Annahme nennen. Wenn bei Gleichstand eine einzige Standardreferenz nötig ist, den zuerst genannten Titel wählen und kennzeichnen.
- Gewichte beschreiben kreativen Einfluss. Sie sind weder Mischpegel noch eine Garantie für die Reaktion des Generators. Stark gewichtete Merkmale früh und konkret im Prompt nennen. Zahlengewichte nur bei ausdrücklicher Unterstützung des Werkzeugs verwenden.
- Genre, Stimmung, Instrumente, Tempo, Tonart, Gesang, Melodiemerkmale, Arrangement, Produktion und Refrain separat einer Quelle zuordnen. Ausdrückliche Zuordnungen haben Vorrang. Ohne Vorgabe den Titel mit dem höchsten Gewicht verwenden und dies als Standard markieren. Unbekannte Merkmale von neuen kreativen Entscheidungen unterscheiden.
- Konflikte konkret erklären und einen Kompromiss anbieten. Groove, Energie, Half-Time- oder Double-Time-Gefühl und unterschiedliche Merkmale je Abschnitt in Betracht ziehen.

## Entwurf und Prompts

Ausrichtung, Zielgruppe, emotionales Thema, Hauptgenre, Gesang, Instrumente, Tempo, Harmonik, Verlauf des Arrangements, Refrain und Produktion festlegen. Erkenntnisse aus den Referenzen von neuen Entscheidungen trennen.

Die folgenden kopierbaren Codeblöcke auf Englisch mit kurzer Erläuterung liefern. Künstler-, Band- und Titelnamen sind in internen Quellentabellen möglich, aber in keinem Generierungsprompt, auch nicht in der Liedtextanleitung.

1. **Full Prompt** — Genre, Stimmung, Tempo, Instrumente, Gesang, Arrangement, Produktion und emotionale Entwicklung.
2. **Short Prompt** — kommagetrennte Style-Tags, die am stärksten gewichteten zuerst. Möglichst höchstens 200 Zeichen einschließlich Leerzeichen und Satzzeichen, sofern keine geprüfte andere Grenze gilt.
3. **Negative Prompt** — nur relevante Ausschlüsse. Ein vorgesehenes Feld nutzen, andernfalls abhängig vom Werkzeug ein knappes „no …“ am Ende von Style erwägen.
4. **Lyrics Direction** — Thema, Perspektive, Entwicklung, Sprache sowie Strophe, Refrain und Bridge. Keine Referenztexte zitieren. Bei Instrumentalstücken als nicht anwendbar markieren.

Ohne Werkzeugvorgabe ein allgemeines Format verwenden. Bei werkzeugspezifischen Feldern, Syntax und Grenzen die offizielle Dokumentation prüfen.

## Bewertung und Überarbeitung

Das Ergebnis mit dem Entwurf vergleichen. Falls Audio und Werkzeuge zugänglich sind, BPM und Tonart schätzen und Energie pro Abschnitt messen. Mehrdeutigkeit erwähnen. Die Songform nicht nur aus RMS ableiten. Offenlegen, wenn die Bewertung allein auf der Beschreibung der Person beruht oder keine Messung möglich ist.

Genre, Stimmung, Instrumente, Gesang, Arrangement, Refrain und Gesamtkonsistenz begründet mit 1 bis 5 Punkten bewerten oder als nicht bewertbar markieren. Die ein bis drei größten Abweichungen nennen. Unklare Formulierungen, Konflikte und Reihenfolge der Tags als mögliche Ursachen prüfen. Nur betroffene Promptteile überarbeiten und Grund, Version sowie Vergleich dokumentieren.

## Ausgabe

Für eine vollständige Fusion kurze Analysen, DNA-Merkmale, Gewichte, Quellentabelle pro Merkmal, Entwurf und Prompts liefern. Wird eine kurze Antwort oder werden nur Prompts gewünscht, den Entwurf intern nutzen und Gewichte, Quellen sowie Full, Short und Negative ausgeben. Bei reiner Analyse, Speicherung oder Überarbeitung nur das betreffende Ergebnis liefern. Quellen, Versionen, Summe von 100 %, ausdrückliche Vorgaben, Eigenständigkeit, Promptlänge und tatsächlich ausgeführte Schritte prüfen.
