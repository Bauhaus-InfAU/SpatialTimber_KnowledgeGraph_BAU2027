---
zustaendig: Luyang
bestaetigt: ""
titel: Tageslicht
gruppe: kennwerte
gruppen: [kennwerte]
ebene: 1
kurz: Anteil der Aufenthaltsfläche, die näher als 3,75 m an einem Fenster liegt. Einfacher Abstandswert, keine Lichtsimulation.
quellen:
  - "hub:stc/floorplan-designer/design/measures.md"
  - "wissen/04_Archiv_und_Planregeln.md"
  - "hub:stc/floorplan-designer/design/measures.md:22"
  - "hub:stc/floorplan-designer/design/measures.md:28"
  - "hub:stc/floorplan-designer/inventory.md:77"
  - "hub:stc/floorplan-designer/design/criteria.md:46"
  - "hub:engines/apartment-mix/apartment-mix-app/src/frontage.ts:6-16"
  - "hub:apps/archive/web/src/how.tsx:133-134"
  - "hub:apps/archive/web/src/how.tsx:138"
  - "hub:apps/archive/web/src/how.tsx:210-212"
  - "hub:stc/src/stc/floorplan/tools.py:197"
---

# Tageslicht

Tageslicht ist für Wohnungen entscheidend, eine echte Lichtsimulation für tausende Grundrisse aber zu aufwendig. Deshalb wird es über den Abstand zum Fenster geschätzt: Gezählt wird der Anteil der Aufenthaltsfläche, der näher als 3,75 m an einem Fenster desselben Raums liegt. Der Wert folgt aus DIN V 18599-4. Die [[24-kriterien|Entwurfskriterien]] verlangen dazu mindestens 1,25 m Außenwand je Raum, die [[fassadenregel|Fassadenregel]] sorgt schon beim Schneiden für genug Fassade. Im [[archiv|Archiv]] ist der Wert eine Filterachse.

![Quelle: Hub, Archive, "How it works"](../abbildungen/how/archive/07.png)

## Definition

- Anteil der Fläche von Wohnzimmer, Studio, Schlaf-, Kinderzimmer und getrennter Küche, die näher als 3,75 m an einem Fenster desselben Raums liegt. Die offene Küche zählt zum Wohnzimmer.
- Gemessen in gerader Linie innerhalb des Raums, im lichten Raum.
- 3,75 m nach DIN V 18599-4: 2,5 × (Sturz 2,25 m − Arbeitshöhe 0,8 m) = 3,6 m, aufgerundet aufs Raster.
- Weitere Stufen gemessen: 4,375 / 5,625 / 6,25 m.
- Beispiel im Archiv: 6,7 m² dunkel, 89 % versorgt.

## Verwandte Werte

| Kennwert | Definition |
|---|---|
| Fenster je 10 m² | gerade Fassadenstücke ≥ 1,25 m je 10 m² |
| Nassräume an Fassade | Anteil Bad und WC mit Außenwand |

## Grenzen

- Keine Simulation: Orientierung, Verschattung und Fenstergröße fehlen.
- Fenster sind nicht entworfen: jedes gerade Außenwandstück ≥ 1,25 m zählt als Fenster.
