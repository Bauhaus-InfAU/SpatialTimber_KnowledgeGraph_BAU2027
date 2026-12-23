---
zustaendig: Iuliia
bestaetigt: ""
titel: Apartment Mix
gruppe: werkzeuge
gruppen: [werkzeuge]
ebene: 1
kurz: Prozedur ohne Lernen: rechnet aus Fläche und Wunschmix die Wohnungen und schneidet die Geschosse auf dem 0,625-m-Raster zu. Liefert bis zu 100 bewertete Optionen.
quellen:
  - "engine: SpatialTimber_DesignExplorer/apartment-mix-app, Pin 0a3147a (mix:manifest.json:6-7)"
  - "hub:stc/src/stc/floorplan/option_scores.py:37"
  - "wissen/03_Apartment_Mix.md"
  - "mix:apartment-mix-app/src/mix.ts:146, mix:apartment-mix-app/src/walls.ts:19-34, mix:apartment-mix-app/src/middleCorridor.ts:87-98"
  - "mix:apartment-mix-app/src/combinations.ts:446-449, mix:apartment-mix-app/src/variants.ts:20-23"
  - "mix:apartment-mix-app/src/catalog.ts:294-339, 348, 535-566, 768-791"
  - "mix:apartment-mix-app/src/nearCopies.ts:27, mix:apartment-mix-app/README.md:151, 204-214"
  - "hub:apps/mix/web/src/how/data.json:1 (mix, run), hub:apps/mix/web/src/how.tsx:192, 344, 356"
---

# Apartment Mix

Ein Geschoss in Wohnungen zu teilen ist ein Puzzle aus Fläche, Wohnungsmix, Kernen, Stützen und Fassade. Schneidet man einfach drauflos, entstehen leicht zu tiefe, dunkle oder nicht möblierbare Wohnungen. Die Apartment-Mix-Engine arbeitet deshalb mit prozeduralen Algorithmen: Sie geht feste Schritte in einer festen Reihenfolge durch, und jeder Schritt berücksichtigt bestimmte Vorgaben. Zuerst rechnet sie das Programm aus, also wie viele Wohnungen welcher Größe ins Gebäude passen. Erst danach verteilt sie die Wohnungen auf die Geschosse und schneidet sie auf dem Raster zu, nach den Regeln der [[regeln-aufteilung|Wohnungsaufteilung]], darunter die [[fassadenregel|Fassadenregel]]. So lässt sich jedes Ergebnis auf eine Regel zurückführen. Ein neuronales Netz war geplant, die Aufgabe erwies sich dafür aber als zu komplex.

![Quelle: Hub, Apartment Mix, "How it works"](../abbildungen/how/mix/11_flure.png)

## Input und Output

| | |
|---|---|
| **Input** | Kontur (Riegel oder L), Kerne, Stützen, Geschosse, Mix, Wohnungen je Kern (Standard 4), Flurbreite 1,5 m |
| **Output** | bis 100 Optionen (Format apartment-mix-layouts v1) mit Wohnungsringen, Flächen, Eingängen, Fluren, Stützenstatus |

## So funktioniert es

1. **Programm:** Aus der Fläche des Gebäudes und dem gewünschten Mix rechnet die Engine aus, wie viele Wohnungen welcher Größe hineinpassen.
2. **Verteilung:** Die Engine verteilt die Wohnungen auf die Geschosse. Dafür probiert sie drei Strategien in zusammen 10 Versuchen. Bis zu 6 dieser Verteilungen gehen in die nächsten Schritte.
3. **Schneiden:** Die Engine schneidet jedes Geschoss auf dem Raster von 0,625 m in Wohnungen. Dafür hat sie zwei Verfahren: Das eine plant das ganze Geschoss auf einmal (Apartments-first), das andere teilt den Bereich um jeden Kern einzeln auf (Fragments).
4. **Kombinieren und bewerten:** Die Engine setzt die Geschosse zu ganzen Gebäuden zusammen und schiebt Wohnungswände auf die Stützen. Dann bewertet sie jedes Gebäude. Eine fehlende Wohnung oder ein Regelverstoß verschlechtert die Bewertung stark, kleine Mängel nur wenig.
5. **Auswählen:** Die Engine behält die 5 besten Verteilungen und je Verteilung die 25 besten Gebäude, zusammen also bis zu 125. Fast gleiche Gebäude fallen heraus, übrig bleiben höchstens 100 Varianten. Diese prüft danach die [[bewertung-optionen|Optionsbewertung]] im Design Studio auf Möblierbarkeit (60 %), Form (25 %) und Tragwerk (15 %).
