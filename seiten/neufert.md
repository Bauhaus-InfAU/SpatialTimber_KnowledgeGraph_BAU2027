---
zustaendig: Iuliia
bestaetigt: ""
titel: Neufert 4.0
gruppe: daten
gruppen: [daten]
ebene: 1
kurz: Benchmark: Der Furnisher hat 20.419 echte Schweizer Wohnungen bewertet. Nur 36,8 % erreichen 90.
quellen:
  - "furn:neufert-benchmark"
  - "Zenodo 14223942"
  - "wissen/06_Furnisher.md"
  - "furn:neufert-benchmark/README.md:3-4 (Zenodo, aus Swiss Dwellings), :48-52 (Raumzuordnung), :71 (ca. 2 % Fehlräume)"
  - "furn:neufert-benchmark/out/analysis.json:2-30 (Zimmerzahl), :104-165 (Räume), :841-950 (Form), :951 (Histogramm, 36,8 %), :1116 (Umfang)"
  - "furn:neufert-benchmark/out/convert_report.txt:6 (15.237 eindeutige)"
  - "git log furn: 2d7cd5f, 12.08.2026 (Stand); furn:docs/2026-11-24-update.md:41,195"
---

# Neufert 4.0

Ist eine Möblierungsschwelle von 90 zu streng oder zu lasch? Das lässt sich nur am Bestand beantworten. Neufert 4.0 ist ein aus [[swiss-dwellings|Swiss Dwellings]] abgeleiteter Benchmark mit über 20.000 gebauten Schweizer Wohnungen. Der [[furnisher|Furnisher]] hat sie alle möbliert und den [[moeblierungsscore|Möblierungsscore]] berechnet. Ergebnis: Die Mehrheit gebauter Wohnungen schafft 90 nicht. Die Schwelle verlangt also mehr als der Durchschnitt des Bestands.

> **Abbildung (eine):** Balken je Zimmerzahl und je Raumtyp, Linie bei 90.

## Umfang

| | Wert |
|---|---|
| Wohnungen | 20.419 (15.237 eindeutige) |
| Räume | 84.716 |

## Ergebnis nach Zimmerzahl

| 1Z | 2Z | 3Z | 4Z | 5Z |
|---|---|---|---|---|
| 88,9 | 87,1 | 84,3 | 79,9 | 82,0 |

## Ergebnis nach Raum

| Kinderzimmer | Schlafzimmer | Wohnzimmer | Bad | Küche | WC |
|---|---|---|---|---|---|
| 97,6 | 93,0 | 79,7 | 71,1 | 52,7 | 51,7 |

Küche: 39 % erreichen 0. Bei gleicher Fläche schneiden rechteckige Küchen und Schlafzimmer besser ab als L-Formen. Im Wohnzimmer ist es umgekehrt.

## Grenzen

- Stand August 2026, vor den Ersatzteilen. Einschätzung: Heute wären die Werte etwas höher. Nachgemessen ist das nicht.
- Damals bekamen 1- und 2-Zimmer-Bäder noch die Wanne statt der Dusche.
- Der größte Schlafraum gilt als Schlafzimmer, alle weiteren als Kinderzimmer mit kleinerem Möbelsatz.
