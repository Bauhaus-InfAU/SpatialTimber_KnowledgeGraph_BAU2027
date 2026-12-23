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

Ein Geschoss in Wohnungen zu teilen ist ein Puzzle aus Fläche, Mix, Kernen, Stützen und Fassade. Frei geschnitten entstehen leicht tiefe, dunkle oder unmöblierbare Wohnungen. Die Mix-Engine geht deshalb nach dem Grundsatz vor: erst das Programm, dann die Geometrie. Sie rechnet Zahl und Größe der Wohnungen aus, verteilt sie auf die Geschosse und schneidet auf dem Raster nach festen Regeln der [[regeln-aufteilung|Wohnungsaufteilung]], darunter die [[fassadenregel|Fassadenregel]]. Ein neuronales Netz war geplant, die Aufgabe erwies sich dafür als zu komplex.

![Quelle: Hub, Apartment Mix, "How it works"](../abbildungen/how/mix/11_flure.png)

## Input und Output

| | |
|---|---|
| **Input** | Kontur (Riegel oder L), Kerne (Obergrenze 4 nicht belegt), Stützen, Geschosse, Mix, Wohnungen je Kern (Standard 4), Flurbreite 1,5 m |
| **Output** | bis 100 Optionen (Format apartment-mix-layouts v1) mit Wohnungsringen, Flächen, Eingängen, Fluren, Stützenstatus |

## So funktioniert es

1. **Programm:** Netto = (Grundfläche × Geschosse − Kerne − Kernschatten − Flurzuschlag) / Wandfaktor 1,07 bis 1,13. Daraus Zahl und Größe der Wohnungen.
2. **Verteilung** auf Geschosse: 10 Versuche aus 3 Strategien, bis 6 Kombinationen gehen weiter.
3. **Erschließung:** Flur neben den Kernen; ist das Band gegenüber den Kernen tiefer als 8,75 m, Mittelflur.
4. **Schneiden** auf dem Raster, zwei Verfahren: Apartments-first und Fragments.
5. **Kombinieren** zu Gebäuden, Wände auf Stützen schieben, Strafpunkte vergeben (fehlende Wohnung +50, Regelverstoß +18).
6. **Filtern:** 5 Geschossgruppen × 25 Gebäude = 125, Beinahe-Kopien raus, höchstens 100 Optionen. Danach [[bewertung-optionen|Optionsbewertung]] im Hub (möblierbar 0,6, Form 0,25, Tragwerk 0,15).

## Ergebnis

| Kennwert | Wert |
|---|---|
| Beispiel | Riegel 40 × 13,75 m, 3 Geschosse: 1.650 m² brutto, 21 Wohnungen, 32 Optionen in 18 s |
| Effekt Fassadenregel und Mittelflur | Optionen mit mind. einer unmöblierbaren Wohnung bei 16,25 m Tiefe ~94 % → 0 % (12 Testaufbauten) |

## Grenzen

- Kein neuronales Netz: Das war geplant, die Aufgabe war dafür zu komplex.
- L-Formen nur mit Apartments-first. Andere Umrisse (U, T) laufen über das umschließende Rechteck.
- Die Doku nennt noch "bis 125 Optionen". Der Code kappt seit dem Filter für Beinahe-Kopien bei 100.
