---
zustaendig: Martin
bestaetigt: ""
titel: Kerne und Stützen
gruppe: regeln
gruppen: [regeln]
ebene: 1
kurz: Treppenkerne kommen an die Nordfassade, Stützen in festen Abständen an die Fassaden. Beides ist deterministisch und Grundlage für Mix und Tragwerk.
quellen:
  - "hub:ui/src/building/cores.ts"
  - "hub:apps/studio/web/src/site/supportsSpaced.ts"
  - "wissen/02_Site_und_Building.md"
  - "hub:ui/src/building/cores.ts:1-15"
  - "hub:ui/src/building/cores.ts:20-22"
  - "hub:ui/src/building/cores.ts:196-216"
  - "hub:ui/src/building/model.ts:43-44"
  - "hub:engines/apartment-mix/apartment-mix-app/src/corePlan.ts:45-60"
  - "hub:apps/studio/web/src/site/supportsSpaced.ts:4-22"
  - "hub:apps/studio/web/src/site/supportsSpaced.ts:410-412"
  - "hub:apps/studio/web/src/how.tsx:73"
  - "hub:stc/src/stc/structure/vendor/stbridge/encode.py:205-250"
  - "hub:apps/structure/MODEL_CARD.md:125"
---

# Kerne und Stützen

Kerne und Stützen bestimmen, wo Wohnungen enden und wie Lasten abgetragen werden. Würde jede App sie anders setzen, passten Aufteilung, Grundrisse und Tragwerksmodell nicht zusammen. Deshalb gilt ein einziger Regelsatz für alle Apps: Kerne an die lange Fassade, die am meisten nach Norden zeigt, Stützen an die Kernecken und gleichmäßig an die Fassaden. Das [[design-studio|Design Studio]] zeigt sie, der [[apartment-mix|Apartment Mix]] schiebt Wände auf die Stützen, im [[structure-surrogate|Structure Surrogate]] sind sie die Auflager.

![Quelle: Hub, Apartment Mix, "How it works"](../abbildungen/how/mix/01.png)

## Kerne

| Regel | Wert |
|---|---|
| Typ Standard "stair-wrap" | 5,00 × 6,25 m, L-Treppe um Aufzug |
| Typ "twin-lift" | 5,625 × 3,125 m, ein Aufzug, gerade Treppe, mit Flurstreifen |
| Lage | lange Fassade, die am meisten nach Norden zeigt |
| Abstand | mindestens 4,375 m zu Enden und zueinander |

## Stützen

1. Jede Kernecke bis 2,5 m von der Kontur wird Stütze.
2. Fassade gleichmäßig auffüllen, höchstens die Spannweite (3,75 bis 6,25 m, Standard 6,25 m).
3. Giebel symmetrisch, Gegenseite gespiegelt.
4. Stütze nahe einer Ecke (≤ 1,25 m) rastet auf die Ecke, wenn die Abstände passen.

## Grenzen

- Kerne sind nicht im Training des Surrogates ("not modelled: one continuous slab"). Das Studio liest sie nur über die Wohnungsgrenzen am Kern, die Decke ist darüber geschlossen.
