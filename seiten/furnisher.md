---
zustaendig: Iuliia
bestaetigt: ""
titel: Furnisher
gruppe: werkzeuge
gruppen: [werkzeuge]
ebene: 1
kurz: Eine Regel-Engine stellt Pflichtmöbel mit Bewegungsfläche in jeden Raum und zählt, wie oft jedes Möbel passt. Daraus entsteht ein Möblierungsscore von 0 bis 100.
quellen:
  - "Repo SpatialTimber-Furnisher, MIT seit 15.12.2026 (furn:LICENSE:1-3). Lead, Kern, Bibliothek, CLI, Benchmark: Iuliia Osintseva; Ersatzteile, gemeinsame Logik, App-Schnittstelle: Martin Bielik (git log; hub:ui/src/project.ts:107)"
  - "HOWOGE: Das Wohnungsbewertungssystem für Neubauprojekte, Planungskatalog V 2.0, 2016 (hub:apps/furnisher/web/src/how.tsx:344)"
  - "Im Demonstrator: Commits 8130eaf (Studio, Archiv), 0f0601a (Furnisher-App) (hub:engines/furnisher/manifest.json:4-8,43-46)"
  - "furn:furnisher-engine/description.md:3 (Port einer Grasshopper/Python-Pipeline); furn:AGENTS.md:9-14"
  - "furn:furnisher-engine/src/engine/placer.ts:210-212 (Tür 0,90/0,80), :430 (40 Schritte), :691 (Ecke), :936-940 (Fenster)"
  - "furn:furnisher-engine/src/engine/scorer.ts:37-61; furn:furnisher-engine/src/library/default/fallbacks.json:3"
  - "furn:furnisher-engine/src/library/default/furniture_library.json:4-8 (50 Teile, 80 Varianten)"
  - "hub:stc/src/stc/floorplan/tools.py:2893 (Schwelle 90); hub:stc/src/stc/data/design_standard/criteria_lines.json:40 (Untergrenze 60)"
  - "hub:apps/furnisher/web/src/how.tsx:352-358 (Grenzen); furn:neufert-benchmark/out/analysis.json:951,1116"
---

# Furnisher

Ob ein Grundriss bewohnbar ist, zeigt sich erst an den Möbeln. Maßregeln für Räume sagen das nicht sicher, und von Hand lässt sich das bei tausenden Grundrissen nicht prüfen. Der Furnisher übernimmt diese Prüfung. Er stellt in jeden Raum die Möbel, die der Raumtyp braucht, jedes mit seiner Bewegungsfläche. Dabei hält er Türbereiche frei und beachtet Fenster. Er zählt, an wie vielen Stellen jedes Möbel passt, und probiert kleinere Ersatzteile, wenn ein Möbel nirgends passt. Daraus entsteht der [[moeblierungsscore|Möblierungsscore]] je Raum und Wohnung. Die Idee, eine Wohnung danach zu bewerten, wie gut und wie vielfältig sie sich möblieren lässt, stammt aus dem HOWOGE-Katalog und aus der Forschung von Ramon Weber ([Weber, Mueller, Reinhart: "A hypergraph analysis framework shows carbon reduction potential of effective space use in housing", Nature Communications 2024](https://doi.org/10.1038/s41467-024-52506-z)).

![Quelle: Hub, Furnisher, "How it works", Möbel mit dem Furnisher gerechnet](../abbildungen/how/furnisher/14_moebel.png)

## Input und Output

| | |
|---|---|
| **Input** | Räume als Umrisse mit Raumtyp, Türpunkte, Fensterpunkte |
| **Output** | je Raum eine Punktzahl von 0 bis 100, die Lage jedes Möbels, die Zahl seiner möglichen Stellen und ein verwendetes Ersatzteil |
| **Wohnung** | Aus den Raumwerten entsteht ein Wert für die ganze Wohnung, der [[moeblierungsscore|Möblierungsscore]]. |

## So funktioniert es

1. Jeder Raum wird für sich allein möbliert und bewertet. Der Wert der Wohnung ist der Mittelwert aus allen Räumen, nach ihrer Fläche gewichtet.
2. In jedem Raum bleibt zuerst die Fläche neben der Tür frei, damit man den Raum betreten und durchqueren kann.
3. Dann stellt der Furnisher die Möbel in einer festen Reihenfolge auf, das wichtigste Möbel zuerst: im Schlafzimmer zum Beispiel erst das Bett, dann den Schrank. Diese Reihenfolge lässt sich im Furnisher selbst ändern.
4. Für jedes Möbel probiert der Furnisher möglichst viele Stellen und Ausrichtungen aus und nimmt eine, an der das Möbel mit seiner Bewegungsfläche Platz hat.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Möbelbibliothek | Eigene Möbel je Wohnungsgröße, für Wohnungen mit 1 bis 5 Zimmern. Zusammen 58 Möbel in 91 Varianten, davon 22 kleinere Ersatzteile |
| Bewertung eines Möbels | Jedes Möbel bekommt mehr Punkte, wenn es an mehreren Stellen im Raum stehen kann, und keine, wenn es nirgends Platz findet. So werden Wohnungen bevorzugt, die sich auf mehrere Arten einrichten lassen. |
| Möblierbar im Design Studio | Eine Wohnung gilt als möblierbar, wenn sie mindestens 90 Punkte erreicht und in jedem Raum alle Möbel stehen. |
| Vergleich mit gebauten Wohnungen | Von 20.419 gebauten Schweizer Wohnungen erreichen 36,8 % diese 90 Punkte, siehe [[neufert|Neufert 4.0]]. |

## Grenzen

- Nicht geprüft werden Wege durch die Wohnung, Tageslicht, Schall und Kosten. Flure, Abstellräume und Balkone werden nicht möbliert.
- Einige Bewegungsflächen sind kleiner als im [[howoge|HOWOGE-Katalog]]: beim Schrank 30 cm weniger tief, bei Dusche und WC ebenfalls kleiner. Die Möbel selbst haben die Maße des Katalogs.
