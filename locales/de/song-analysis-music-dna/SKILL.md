---
name: song-analysis-music-dna
description: Einen einzelnen Titel nach Genre, Stimmung, Instrumentierung, Rhythmus, Harmonik, Gesang, Arrangement und Produktion analysieren. Belegte Music DNA und englische Prompts für eigene Musik erstellen. Für Audioanalyse, Versionsprüfung und Referenzen für Music DNA Studio.
license: MIT
metadata:
  version: "1.1"
---

# Songanalyse und Music DNA

Eine konkrete Aufnahme in vergleichbare musikalische Merkmale zerlegen und daraus ein eigenständiges Musikstück entwerfen. Die Analyse auf Deutsch verfassen, sofern keine andere Sprache gewünscht ist.

## Beleglage

Jede Aussage kennzeichnen und die Quelle angeben. Audiobelege mit Aufnahmeversion, Methode und Zeitstelle versehen.

- **Bestätigt** — Die Aussage ist für diese Version durch offizielle Angaben, eine Partitur, ein Interview mit dem Produktionsteam oder eine andere zuverlässige Quelle belegt. Kataloge und Tempodatenbanken liefern Hinweise und können Schätzungen oder andere Fassungen enthalten.
- **Audiomessung** — Nur für tatsächlich verarbeitete Audiodateien. Bei Schätzungen von Tempo und Tonart Methode, Eingabe und Unsicherheit angeben.
- **Höreindruck** — Was tatsächlich gehört wurde. Erinnerungen ausdrücklich als solche kennzeichnen. Im Studio-Modus zählt nur die aktuelle Hörprüfung. Textzusammenfassungen ihrer Quelle zuordnen.
- **Schlussfolgerung** — Die Anhaltspunkte für die Deutung nennen. Angaben ohne tragfähige Belege offenlassen.

Wenn die Aufnahme nicht zugänglich ist, angeben, welche öffentlichen Quellen oder Erinnerungen verwendet wurden und was überprüft werden konnte. Keine Messwerte, Hörprüfungen, Mitwirkenden, Instrumente oder Formteile erfinden.

## Vorgehen

1. Titel, Interpret, Album und Aufnahmeversion bestimmen. Originalveröffentlichung, Liveaufnahme, Remix, Remaster und Cover auseinanderhalten.
2. Für diese Version Tempo, Tonart, Taktart, Dauer und Mitwirkende recherchieren. Primärquellen bevorzugen. Bei Widersprüchen beide Angaben nennen und halbes oder doppeltes Tempo sowie Dur-Moll-Parallelen berücksichtigen.
3. Ist die Datei analysierbar, etwa mit Python und librosa Tempo und Tonart schätzen sowie Dauer und abschnittsweise Energie messen. Der Vergleich von Chroma mit Krumhansl-Profilen liefert mögliche Tonarten. Abtastrate und Methode notieren. Modulationen, Modi und Mehrdeutigkeit bei mehrstimmigen Aufnahmen berücksichtigen. RMS zeigt Energie und reicht allein nicht zur Bestimmung der Form. Abweichungen von veröffentlichten Daten angeben.
4. Je nach Beleglage untersuchen:
   - **Genre:** Haupt- und Nebengenres, Arrangementstil und Merkmale der Epoche, jeweils mit Begründung.
   - **Stimmung:** Gefühl, Atmosphäre und deren Entwicklung in belegten Formteilen.
   - **Instrumente:** Klangfarbe, Funktion, Einsatzzeitpunkt und emotionale Wirkung. Akustische Instrumente von Imitationen und unklaren Synthesizerklängen unterscheiden.
   - **Tempo und Rhythmus:** BPM, Taktart, Groove und empfundenes Tempo. BPM allein bestimmt keine Taktart. Beschreibende Bereiche: langsam 60–80, moderat 80–110, mittel 110–125, lebhaft 125–140, schnell ab 140.
   - **Tonart und Harmonik:** mögliche Tonarten, Modi, Modulationen und belegte Akkordmerkmale. Dur oder Moll allein bestimmt keine Stimmung. Vollständige Akkordfolgen nur mit Belegen angeben.
   - **Gesang:** Eindruck vom Tonumfang, Klangfarbe, Vortrag, Harmonien, Dopplung, Hall und Delay. Identität oder formales Stimmfach nicht allein aus der Klangfarbe ableiten.
   - **Arrangement und Produktion:** belegte Formteile, Steigerungen, Höhepunkt, Stereoraum, Kompression und Balance. Hörbare Effekte von unbestätigten Geräten, Plugins und Mitwirkenden trennen.

## Prompts für eigene Musik

Konkrete, separat nutzbare Merkmale für Genre, Stimmung, Tempo, belegte Tonart, Instrumentierung, Gesang, Arrangement, Produktion, Refrain und emotionale Entwicklung beschreiben. Neue Entscheidungen zu Tempo, Harmonik und anderen Merkmalen von Fakten über die Referenz trennen. Keine erkennbaren Melodien, Liedtexte, charakteristischen Passagen oder die Stimme bestimmter Interpretinnen und Interpreten nachahmen. Künstler-, Band- und Titelnamen aus Generierungsprompts heraushalten. Funktionen und Grenzen eines Werkzeugs in dessen offizieller Dokumentation prüfen.

Zwei kopierbare englische Codeblöcke mit kurzer Erläuterung liefern: einen kommagetrennten Style-Prompt mit möglichst höchstens 200 Zeichen einschließlich Leerzeichen und Satzzeichen sowie eine ausführliche Fassung. Bei Fragen zur Liedtextstruktur Abschnittsmarken und eigene Beispiele ohne Zitate aus der Referenz liefern.

## Ausgabe

Titel, Interpret und Version nennen, gefolgt von zwei oder drei belegten Sätzen zu den wichtigsten Merkmalen. Genre und Stimmung, Instrumente, BPM, Taktart, Tonart, Dauer, Gesang, Arrangement, Produktion und Prompts behandeln. Mit fünf bis acht Music-DNA-Stichworten abschließen. An die Beleglage anpassen. Bei Aufruf durch Studio nur die für die Fusion benötigten Merkmale zurückgeben und Studio nicht erneut starten.

Für einfache Vergleiche oder Kombinationen ein bis zwei abstrakte Merkmale pro Titel auswählen, ihre Herkunft nennen und ihre Vereinbarkeit erklären. Für Gewichte, Zuordnungen, Datenbankpflege oder Iterationen Music DNA Studio verwenden, falls installiert. Quellen, Version, Unsicherheit, Eigenständigkeit und Promptlänge prüfen.
