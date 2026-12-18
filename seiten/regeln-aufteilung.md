---
zustaendig: Iuliia
bestaetigt: ""
titel: Wohnungsaufteilung
gruppe: regeln
gruppen: [regeln]
ebene: 1
kurz: Feste Mindestmaße beim Schneiden der Wohnungen: 3,75 m Breite, Mittelflur ab 8,75 m Tiefe, Wände auf Stützen.
quellen:
  - "mix: walls.ts, snap.ts, catalog.ts"
  - "wissen/03_Apartment_Mix.md"
  - "mix:apartment-mix-app/src/layout.ts:33-48"
  - "mix:apartment-mix-app/src/frontage.ts:36-38, 79"
  - "mix:apartment-mix-app/src/middleCorridor.ts:30-36"
  - "mix:apartment-mix-app/src/freeform.ts:1469-1481, mix:apartment-mix-app/src/placement.ts:56-66"
  - "mix:apartment-mix-app/src/snap.ts:9-63"
  - "mix:apartment-mix-app/src/catalog.ts:38-79, 337-339, 561, 768-777"
  - "mix:apartment-mix-app/src/supports.ts:9-10"
  - "mix:apartment-mix-app/README.md:131-133, 170-176, 294-295"
---

# Wohnungsaufteilung

Ein freier Schnitt durch ein Geschoss erzeugt leicht zu schmale Wohnungen, Türen ohne Platz oder Wände, die neben den Stützen enden. Der [[apartment-mix|Apartment Mix]] schneidet deshalb nach festen Regeln: Mindestbreiten, Mindesttiefen, ein Mittelflur bei tiefen Gebäuden und Platz für die Tür am Kern. Dazu gehören die [[fassadenregel|Fassadenregel]] und das Schieben der Wände auf [[kerne-stuetzen|Kerne und Stützen]]. Verstöße kosten Strafpunkte, und das Sortieren übernimmt den Rest.

![Quelle: Hub, Apartment Mix, "How it works"](../abbildungen/how/mix/12.png)

## Regeln

| Regel | Wert |
|---|---|
| Mindestbreite jedes raumtiefen Teils | 3,75 m (6 Raster) |
| Wohnung mit Fenstern zu beiden Seiten | mindestens 4,375 m breit (7 Raster) |
| Schmale 1-Zimmer-Wohnung (Fassade < 4,375 m) | mindestens 8,75 m tief |
| Mittelflur | wenn der Bereich gegenüber den Kernen tiefer als 8,75 m ist, Breite 1,875 m |
| Tür am Kern | braucht 1,25 m, sonst 1,875 m Flurkante |
| Flurende | 3 Raster in der letzten bedienten Wohnung |
| Wand auf Stütze | bis 3 Raster schieben, Tausch der Nachbarn bis 12 |
| Umtypen | Wohnung außerhalb ihres Typbereichs (Toleranz 5 %, mind. 1 m²) wird umbenannt (+3 Strafpunkte) |

## Stützenstatus

- bedient: Eine Wand irgendeines Geschosses trifft die Stütze. Gebäudeecken und Kernflanken zählen immer.
- unbedient: keine Wand dort, aber Platz für eine spätere Trennwand (+4).
- "awkward": Auf jedem Geschoss steht eine Wand bis 4 Raster daneben, zu nah für einen Raum, zu weit zum Schieben (+40). Solche Gebäude fallen weg.
- Stützen stehen an der Fassade, 3,75 bis 6,25 m auseinander.
