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

Ist eine Möblierungsschwelle von 90 Punkten zu streng oder zu lasch? Das lässt sich nur an gebauten Wohnungen beantworten. Neufert 4.0 ist ein öffentlicher Datensatz mit 20.419 gebauten Schweizer Wohnungen, abgeleitet aus [[swiss-dwellings|Swiss Dwellings]]. Der [[furnisher|Furnisher]] hat sie alle möbliert und für jede den [[moeblierungsscore|Möblierungsscore]] berechnet. Ergebnis: Nur 36,8 % der Wohnungen erreichen 90 Punkte. Die Schwelle verlangt also mehr, als die meisten gebauten Wohnungen leisten.

> **Abbildung (eine):** Balken je Zimmerzahl und je Raumtyp, Linie bei 90.

## Umfang

| | Wert |
|---|---|
| Wohnungen | 20.419 (15.237 eindeutige) |
| Räume | 84.716 |

Ein Viertel der Wohnungen sind Kopien eines anderen Grundrisses. Gerechnet wurde deshalb jeder Grundriss nur einmal, sein Ergebnis gilt für alle Kopien.

## Ergebnis nach Zimmerzahl

| 1Z | 2Z | 3Z | 4Z | 5Z |
|---|---|---|---|---|
| 88,9 | 87,1 | 84,3 | 79,9 | 82,0 |

Die Werte sind der mittlere Wohnungsscore auf einer Skala von 0 bis 100.

## Ergebnis nach Raum

| Kinderzimmer | Schlafzimmer | Wohnzimmer | Bad | Küche | WC |
|---|---|---|---|---|---|
| 97,6 | 93,0 | 79,7 | 71,1 | 52,7 | 51,7 |

In 39 % der Küchen findet der Furnisher keinen Platz für die Küchenzeile, sie erreichen 0 Punkte. Bei gleicher Fläche schneiden rechteckige Küchen und Schlafzimmer besser ab als L-förmige. Im Wohnzimmer ist es umgekehrt.

## Grenzen

- Die Werte stammen vom August 2026, aus der Zeit vor den kleineren Ersatzmöbeln. Mit Ersatzmöbeln würden mehr Räume vollständig möbliert, die Werte wären heute also etwas höher.
- Damals bekamen Bäder in 1- und 2-Zimmer-Wohnungen noch eine Badewanne statt einer Dusche.
- Der größte Schlafraum einer Wohnung gilt als Schlafzimmer, alle weiteren als Kinderzimmer mit kleinerem Möbelsatz.
