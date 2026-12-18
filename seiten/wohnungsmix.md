---
zustaendig: Martin
bestaetigt: ""
titel: Wohnungsmix
gruppe: pipeline
gruppen: [pipeline]
ebene: 1
kurz: Die Fläche jedes Geschosses wird in Wohnungen nach einem gewünschten Mix aufgeteilt. Bis zu 100 Optionen entstehen, bewertet nach Möblierbarkeit, Form und Tragwerk.
quellen:
  - "wissen/03_Apartment_Mix.md"
  - "wissen/08_Studio_Ablauf.md (Schritt Floor)"
  - "hub:apps/studio/web/src/how.tsx:48-80"
  - "hub:apps/studio/web/src/how.tsx:178-182"
  - "hub:apps/mix/web/src/how.tsx:157-159"
  - "hub:apps/mix/web/src/how.tsx:175"
  - "hub:apps/mix/web/src/how.tsx:317"
  - "hub:apps/mix/web/src/how.tsx:344"
  - "hub:apps/mix/web/src/how.tsx:358-363"
  - "hub:apps/mix/web/src/how/data.json (mix: gross 1650, net 1299.33, units 21; run: options 32, ms 18039)"
  - "hub:stc/src/stc/floorplan/option_scores.py:37-38"
  - "hub:apps/studio/web/src/studio/pipeline.ts:511"
---

# Wohnungsmix

Ein Geschoss lässt sich auf unzählige Arten in Wohnungen teilen, und nur wenige davon treffen den gewünschten Mix und lassen sich gut bewohnen. Der [[apartment-mix|Apartment Mix]] löst das in zwei Stufen: Erst rechnet er aus Nettofläche und Wunschmix, wie viele Wohnungen welcher Größe passen. Dann schneidet er die Geschosse auf dem Raster zu und verwirft Schnitte, die feste Regeln verletzen. Übrig bleiben viele gültige Optionen. Die [[bewertung-optionen|Optionsbewertung]] sortiert sie, und das Studio wählt die beste automatisch.

![Quelle: Hub, Design Studio, "How it works"](../abbildungen/how/studio/10.png)

## Input und Output

| | |
|---|---|
| **Input** | Gebäude mit Kernen und Stützen, Mix (z. B. 30 % 1-Zimmer), Flurbreite |
| **Output** | Optionen mit Wohnungsgrenzen je Geschoss und für jede Wohnung einen Auftrag (Kontur, Seitenarten, Eingang) |

## So funktioniert es

1. Erst das Programm: Wohnungszahl und -größen aus Nettofläche und Mix.
2. Dann die Geometrie: Wohnungen auf Geschosse verteilen (bis 10 Varianten), um Kerne gruppieren, bis 8 Reihenfolgen je Kern, Schnittlinien auf dem Raster.
3. Feste Regeln der [[regeln-aufteilung|Wohnungsaufteilung]] sortieren schlechte Schnitte aus. Wände innerhalb 3 Zellen rücken auf Stützen.
4. Im Studio wird die beste Option automatisch gewählt: 60 % möblierbar, 25 % Form, 15 % Struktur.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Beispiel | 1.650 m² brutto (550 m² × 3) → 1.299 m² netto → 21 Wohnungen |
| Laufzeit Beispiel | 2.136 Kandidatengeschosse, 32 Optionen, 18 s auf einem Desktop |
| Im Studio | 40 bis 80 s |

## Grenzen

- Kein gelerntes Modell, sondern Suche mit Regeln. Ein neuronales Netz war geplant, die Aufgabe erwies sich als zu komplex.
- Kann in Ausnahmefällen kleine Teile eines Geschosses frei lassen (Verfahren "Apartments-first", offen beim Autor).
- Nur Riegel oder L, gleiche Kontur auf jedem Geschoss.
