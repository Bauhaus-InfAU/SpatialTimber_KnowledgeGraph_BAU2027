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

Teilt man ein Geschoss nur nach Fläche auf, entstehen leicht Wohnungen, die zu schmal für ein Zimmer sind, Türen ohne Platz davor oder Wände, die knapp neben einer Stütze enden. Der [[apartment-mix|Apartment Mix]] schneidet deshalb nach festen Regeln. Sie legen Mindestbreiten und Mindesttiefen fest, einen Mittelflur für tiefe Gebäude und genug Platz für jede Wohnungstür. Dazu gehören die [[fassadenregel|Fassadenregel]] und das Schieben der Wände auf [[kerne-stuetzen|Kerne und Stützen]]. Pläne, die eine Regel verletzen, stellt die Engine in der Rangfolge nach hinten oder verwirft sie ganz.

![Quelle: Hub, Apartment Mix, "How it works"](../abbildungen/how/mix/12.png)

## Regeln

| Regel | Wert |
|---|---|
| Mindestbreite jedes raumtiefen Teils | 3,75 m (6 Raster) |
| Wohnung mit Fenstern zu beiden Seiten | insgesamt mindestens 4,375 m breit (7 Raster) |
| Mittelflur | 1,875 m breit (3 Raster), sobald das Wohnungsband gegenüber den Kernen sonst tiefer als 8,75 m wäre |
| Platz für die Wohnungstür | 1,25 m gemeinsame Kante, wenn die Tür direkt am Kern liegt, sonst 1,875 m Kante am Flur |
| Flurende | Der Flur läuft noch 1,875 m (3 Raster) an der letzten Wohnung entlang, die er erschließt, und endet dann. |
| Wand auf Stütze | Wand um bis zu 1,875 m (3 Raster) verschieben oder zwei Nachbarwohnungen tauschen, wenn die Stütze bis zu 7,5 m (12 Raster) entfernt ist |
| Umtypen | Liegt die Fläche außerhalb des Bereichs ihres Typs (Toleranz 5 % der Grenze, mindestens 1 m²), zählt die Wohnung als der Typ, zu dessen Bereich sie passt. |

## Stützenstatus

- Bedient: Auf mindestens einem Geschoss endet eine Wohnungswand an der Stütze. Stützen an Gebäudeecken und an den Seiten der Kerne gelten immer als bedient.
- Unbedient: Keine Wand trifft die Stütze. Auf mindestens einem Geschoss ist aber genug Abstand, mindestens 3,125 m (5 Raster), für eine spätere Trennwand.
- Ungünstig: Auf jedem Geschoss endet eine Wand höchstens 2,5 m (4 Raster) neben der Stütze. Das ist zu nah für einen Raum dazwischen. Gebäude mit solchen Stützen bietet die Engine nicht an, solange es Gebäude ohne sie gibt.
- Die Stützen stehen an der Fassade, 3,75 m bis 6,25 m voneinander entfernt.
