---
zustaendig: Iuliia
bestaetigt: ""
titel: Möblierungsscore
gruppe: kennwerte
gruppen: [kennwerte, regeln]
ebene: 1
kurz: Zahl von 0 bis 100: Wie gut passen die Pflichtmöbel mit Bewegungsfläche in die Räume? Grenze im Tool: 90.
quellen:
  - "furn:furnisher-engine/src/engine/scorer.ts"
  - "wissen/06_Furnisher.md"
  - "furn:furnisher-engine/src/engine/scorer.ts:37-41,45-61,70-76,88"
  - "furn:furnisher-engine/src/library/default/fallbacks.json:3-4"
  - "furn:docs/2026-11-24-update.md:57 (2 statt 5 Punkte), :87 (Wohnung)"
  - "hub:stc/src/stc/floorplan/tools.py:2893; hub:stc/src/stc/data/design_standard/criteria_lines.json:40,44"
  - "hub:apps/archive/web/src/how.tsx:172 (Archiv 90 bis 100, Median 97)"
  - "hub:apps/furnisher/web/src/how.tsx:191 (Beispiel 93,6), :358"
  - "furn:neufert-benchmark/out/analysis.json:951 (36,8 %)"
---

# Möblierungsscore

Ob eine Wohnung bewohnbar ist, lässt sich schwer in Regeln fassen. Man kann es aber gut daran messen, ob die nötigen Möbel hineinpassen. Der Möblierungsscore zählt, an wie vielen gültigen Stellen der [[furnisher|Furnisher]] jedes Pflichtmöbel aufstellen kann. Zwei oder mehr Stellen geben den vollen Wert, eine Stelle weniger, keine Stelle nichts. Daraus entstehen Werte von 0 bis 100 je Raum und je Wohnung. Die Möbel folgen dem [[howoge|HOWOGE-Katalog]]. Ab 90 gilt eine Wohnung als möblierbar, das ist Kriterium 24 der [[24-kriterien|Entwurfskriterien]].

![Quelle: Hub, Furnisher, "How it works", Möbel mit dem Furnisher gerechnet](../abbildungen/how/furnisher/14_moebel.png)

## Berechnung

| Stufe | Regel |
|---|---|
| Möbel | an keiner Stelle 0, an einer Stelle 0,75, an zwei und mehr Stellen 1; passt nur eine Ausweichvariante, zählt der Wert zu 85 % |
| Raum | 100 × Summe aus Möbelwert mal Gewicht; ein Ersatzteil zieht je nach Regel 2 bis 15 Punkte ab |
| Gewichte | Schlafzimmer: Bett 0,6, Schrank 0,4; Kinderzimmer: Bett 0,7, Schrank 0,3; sonst zählen alle Möbel gleich |
| Wohnung | Mittel der Raumwerte, gewichtet nach Raumfläche; Flure werden nicht bewertet |

## Werte

| | Wert |
|---|---|
| Archiv | 78 bis 100, Median 97; jede Wohnung, die die Entwurfskriterien erfüllt, hat mindestens 90 |
| Neufert-Bestand | 36,8 % der Wohnungen erreichen mindestens 90 |
| Beispiel | Schlafzimmer 85, Kinderzimmer 100, Wohnzimmer 100, Bad 98, Küche 75, Wohnung 93,6 |
| Möblierbar im Design Studio | mindestens 90 Punkte und in jedem Raum alle Möbel |
