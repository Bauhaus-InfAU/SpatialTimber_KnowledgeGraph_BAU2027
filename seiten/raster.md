---
zustaendig: Martin
bestaetigt: ""
titel: Raster 0,625 m
gruppe: regeln
gruppen: [regeln]
ebene: 1
kurz: Alles im Tool liegt auf einem Raster von 0,625 m: Wände, Wohnungen, beide Modelle. Das hält die Teile kompatibel.
quellen:
  - "wissen/01_Gesamtsystem.md (Grundannahmen)"
  - "hub:apps/studio/web/src/site/plan.ts"
  - "hub:apps/studio/web/src/site/plan.ts:13"
  - "hub:apps/studio/web/src/site/plan.ts:306-320"
  - "hub:stc/floorplan-designer/protocol.md:32"
  - "hub:stc/floorplan-designer/protocol.md:93"
  - "hub:stc/src/stc/structure/vendor/stbridge/encode.py:9-12"
  - "hub:stc/src/stc/structure/vendor/stbridge/encode.py:32"
  - "hub:engines/apartment-mix/apartment-mix-app/src/layout.ts:32-41"
  - "hub:ui/src/building/cores.ts:20-22"
  - "hub:apps/studio/web/src/site/supportsSpaced.ts:410-412"
  - "hub:apps/studio/server/src/stc_studio/parametric.py:1-5"
  - "hub:apps/studio/web/src/how.tsx:204"
  - "ag:src/spatialtimber_apartments/webapp/native_bc.py:189"
---

# Raster 0,625 m

Werkzeuge, die zusammenarbeiten sollen, brauchen ein gemeinsames Maß, sonst passen Wohnungsschnitte, Grundrisse und Tragwerksmodell nicht aufeinander. Alle Teile des Tools rechnen deshalb auf einem Raster von 0,625 m: die Kontur, die Wohnungsschnitte des [[apartment-mix|Apartment Mix]], die Grundrisse, das Layout-Modell und das Eingaberaster des [[structure-surrogate|Structure Surrogate]]. Wände sitzen auf Zellkanten, Räume bestehen aus ganzen Zellen. Dafür sind nur rechtwinklige Grundrisse möglich.

![Quelle: Hub, Structure Check, "How it works"](../abbildungen/how/structure/06.png)

## Regel

- Raster entlang der Hauptrichtung der Dachkanten, auf dem Dach zentriert.
- Wände sitzen auf Zellkanten, Räume bestehen aus ganzen Zellen. Jede Wand ist ein 0,15-m-Paneel mittig auf der Rasterlinie, Raumgrößen gelten innen.
- Abgeleitete Maße: Mindestbreite Wohnung 3,75 m (6 Zellen), Abstand Kern 4,375 m (7), Stützen höchstens 6,25 m (10).

## Folgen

- Surrogate-Raster 32 × 96 Knoten, also höchstens 19,375 × 59,375 m, siehe [[groesse-form|Größe und Form]].
- Nur rechtwinklige Grundrisse.
- Grundrisse lassen sich in ganzen Bändern strecken.
- Warum gerade 0,625 m, ist im Repo nicht begründet (nicht belegt).
