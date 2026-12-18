---
zustaendig: Martin
bestaetigt: ""
titel: Gebäude
gruppe: pipeline
gruppen: [pipeline]
ebene: 1
kurz: Auf die Kontur kommen Treppenkerne an die Nordfassade und Stützen nach festen Abständen. Dazu wählt man 1 bis 5 Geschosse.
quellen:
  - "hub:ui/src/building/cores.ts"
  - "hub:apps/studio/web/src/site/supportsSpaced.ts, storeys.ts"
  - "wissen/02_Site_und_Building.md"
  - "hub:ui/src/building/cores.ts:9-15"
  - "hub:ui/src/building/cores.ts:20-22"
  - "hub:ui/src/building/cores.ts:196-216"
  - "hub:apps/studio/web/src/site/supportsSpaced.ts:4-22"
  - "hub:apps/studio/web/src/site/supportsSpaced.ts:410-412"
  - "hub:apps/studio/web/src/site/chain.ts:40-44"
  - "hub:apps/studio/web/src/site/storeys.ts:24-25"
  - "hub:apps/studio/web/src/ui/MixTab.tsx:29-31"
  - "hub:apps/studio/web/src/how.tsx:36-45"
  - "hub:apps/studio/web/src/how.tsx:234-238"
  - "hub:ui/src/building/model.ts:44"
---

# Gebäude

Auf der Grundfläche müssen Treppenkerne und Stützen stehen, bevor Wohnungen geplant werden können. Von Hand gesetzt, wäre jedes Gebäude anders und schwer vergleichbar. Das Tool setzt sie deshalb nach festen Regeln, siehe [[kerne-stuetzen|Kerne und Stützen]]: Kerne an die sonnenärmste lange Fassade, Stützen an die Kernecken und gleichmäßig an die Fassaden. Alles liegt auf dem [[raster|Raster 0,625 m]]. Gleiche Kontur ergibt immer dasselbe Gebäude. Wer will, verschiebt Kerne und Stützen danach von Hand.

![Quelle: Hub, Design Studio, "How it works"](../abbildungen/how/studio/08.png)

## Input und Output

| | |
|---|---|
| **Input** | Kontur aus dem Schritt Standort, Zahl der Geschosse, Kerntyp, Kernzahl, Spannweite |
| **Output** | Gebäude mit Kernen, Stützen, Geschossen |

## So funktioniert es

1. Kerne kommen an die lange Fassade, die am meisten nach Norden zeigt, also die wenigste Sonne bekommt.
2. Jeder Kern sitzt mittig in einem gleich langen Abschnitt, mindestens 4,375 m von Enden und Nachbarkernen. Was nicht passt, fällt weg.
3. Stützen kommen an Kernecken und dann gleichmäßig verteilt an die Fassaden, höchstens 6,25 m auseinander (Standard).
4. Alles ist deterministisch: gleiche Kontur ergibt gleiches Gebäude.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Geschosse | 1 bis 5 |
| Geschosshöhe | 2,8 m; Decke in der 3D-Ansicht 0,26 m |
| Kern Standard | 5,00 × 6,25 m, L-Treppe um Aufzug |
| Kerne im Studio | 1 bis 6, Größe 2,5 bis 10 m einstellbar |
| Doku-Beispiel | 4 Geschosse, 2 Kerne, 18 Stützen |

## Grenzen

- [[groesse-form|Größe und Form]] sind begrenzt: höchstens 19,375 × 59,375 m, nur Riegel und L.
- Geschosshöhe ist fest. Jedes Geschoss hat dieselbe Kontur.
