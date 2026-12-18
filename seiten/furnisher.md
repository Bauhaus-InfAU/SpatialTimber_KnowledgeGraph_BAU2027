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

Ob ein Grundriss bewohnbar ist, entscheidet sich an den Möbeln. Maßregeln allein sagen das nicht, und von Hand prüfen ist bei tausenden Grundrissen unmöglich. Der Furnisher automatisiert diese Prüfung: Er platziert die Pflichtmöbel jedes Raums samt Bewegungsfläche, freien Türbereichen und Fensterregeln, tastet dazu jede Wand ab und sucht bei Bedarf andere Positionen oder Ersatzteile. Das Ergebnis ist der [[moeblierungsscore|Möblierungsscore]] je Raum und Wohnung. Er läuft im Browser, als Kommandozeile und in Grasshopper.

![Quelle: Hub, Furnisher, "How it works"](../abbildungen/how/furnisher/14.png)

## Input und Output

| | |
|---|---|
| **Input** | Räume als Polygone in Metern mit Namen, Türpunkte, Fensterpunkte, Wohnungstyp 1 bis 4, optional Raumfläche |
| **Output** | je Raum Score 0 bis 100 und "möbliert ja/nein", je Möbel Lage und Ersatzteil |
| **Wohnung** | flächengewichtetes Mittel der Räume, Flure zählen nicht, siehe [[moeblierungsscore|Möblierungsscore]] |

## So funktioniert es

1. Türbereiche 0,90 m (Bad, WC 0,80 m) bleiben frei.
2. Möbel kommen in fester Reihenfolge, zum Beispiel Schlafzimmer: Bett, dann Schrank. Jede Variante wird auch gespiegelt versucht.
3. Jede Wand wird in 40 Schritten abgetastet. Gültig ist eine Lage, wenn Möbel und Bewegungsfläche frei sind. Belegte Flächen werden danach abgezogen.
4. Bleibt ein Raum unvollständig, sucht die Engine andere Positionen (bis 300 Läufe), dann Ersatzteile. Ein Ersatzteil kostet 2 Punkte je Raum. Passt nur eine spätere Variante, zählt das Möbel × 0,85.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Möbelbibliothek | 4 Sätze (je Wohnungsgröße), 50 Teile in 80 Varianten, davon 14 Ersatzteile |
| Möbelwert | 0 Positionen → 0, 1 → 0,75, 2 und mehr → 1 |
| Schwelle im Tool | Wohnung ≥ 90, jeder Raum möbliert; daneben Untergrenze 60 |
| Vergleich Bestand | 20.419 Schweizer Wohnungen, 36,8 % erreichen ≥ 90, siehe [[neufert|Neufert 4.0]] |

## Grenzen

- Nicht geprüft: Wege durch die Wohnung, Tageslicht, Schall, Kosten, Flur, Abstellraum, Balkon.
- Werte 0,75 und 0,85 sowie die Gewichte sind nirgends begründet.
- Einige Bewegungsflächen kleiner als im [[howoge|HOWOGE-Katalog]] (Schrank 30 cm weniger tief, Dusche, WC). Die Möbel selbst haben Katalogmaß.
