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

Bewohnbarkeit lässt sich schlecht in Regeln fassen, aber gut daran messen, ob die Möbel passen. Der Möblierungsscore zählt, wie viele gültige Lagen der [[furnisher|Furnisher]] für jedes Pflichtmöbel findet: zwei oder mehr Lagen geben den vollen Wert, eine Lage weniger, keine Lage nichts. Daraus werden Raum- und Wohnungswerte von 0 bis 100. Die Möbel folgen dem [[howoge|HOWOGE-Katalog]]. Ab 90 gilt eine Wohnung als möblierbar, das ist Kriterium 24 der [[24-kriterien|Entwurfskriterien]].

![Quelle: Hub, Furnisher, "How it works"](../abbildungen/how/furnisher/06.png)

## Berechnung

| Stufe | Regel |
|---|---|
| Möbel | 0 Lagen → 0, 1 Lage → 0,75, 2 und mehr → 1; nur eine spätere Variante passt → × 0,85 |
| Raum | 100 × Σ Wert × Gewicht; Ersatzteil −2 Punkte; 1-Zimmer-Wohnzimmer ohne Esstisch −10 |
| Gewichte | Schlafzimmer Bett 0,6, Schrank 0,4; Kinderzimmer 0,7 / 0,3; sonst gleich |
| Wohnung | flächengewichtetes Mittel der Räume, Flure ohne Wertung |

## Werte

| | Wert |
|---|---|
| Archiv | 90 bis 100, Median 97 |
| Neufert-Bestand | 36,8 % der Wohnungen ≥ 90 |
| Beispiel | Schlafzimmer 85, Kinderzimmer 100, Wohnzimmer 100, Bad 98, Küche 75, Wohnung 93,6 |
| Schwellen in stc | Qualität ≥ 90 und jeder Raum möbliert; Untergrenze ≥ 60 |

## Grenzen

- 0,75, 0,85 und die Gewichte sind nicht begründet dokumentiert. Die 2 Punkte schon: Bei 5 Punkten fielen 31 statt 7 Wohnungen unter 90.
- Die Kriterienliste fragt selbst, ob neben 90 die Untergrenze 60 bleiben soll.
