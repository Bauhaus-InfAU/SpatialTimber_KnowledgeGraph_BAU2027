---
zustaendig: Patrick
bestaetigt: ""
titel: Ein Aufbau, ein Lastfall
gruppe: grenzen
gruppen: [grenzen]
ebene: 1
kurz: Das Surrogate kennt nur 150-mm-Brettsperrholz und einen vertikalen Lastfall. Andere Wandstärken, Materialien oder Wind kann es nicht abbilden.
quellen:
  - "HF: Bauhaus-InfAU/SpatialTimber-StructureSurrogate (Modellkarte)"
  - "wissen/07_Structure_Check.md, 11_Offene_Punkte.md"
  - "hub:apps/structure/MODEL_CARD.md:82,121-125,156-158"
  - "fem:surrogate/inference.py:24-42 (Pin 62cafca; keine Dicke, kein Material in der Eingabe)"
  - "fem:README.md:173-176 (Branch docs/modelling-clarifications)"
  - "hub:apps/studio/web/src/how.tsx:190 (Material = tragende Wandlänge × 2,8 m × 0,15 m)"
  - "hub:apps/structure/web/src/how.tsx:195 (andere Aufbauten brauchen neues Training)"
---

# Ein Aufbau, ein Lastfall

Ein Surrogate kann nur die Dinge als Eingabe nehmen, die in seinen Trainingsdaten variiert wurden. Die [[fe-trainingslayouts|FE-Trainingslayouts]] variierten Grundriss, Wände und Auflager, nicht aber Material, Dicke und Last. Diese sind im [[structure-surrogate|Structure Surrogate]] deshalb fest eingebaut: Brettsperrholz 150 mm, ein vertikaler Lastfall, kein Wind. Für einen anderen Aufbau müsste man neue FE-Daten rechnen und neu trainieren. Auch das [[material|Material]] ist deshalb nur Wandlänge mal fester Dicke.

![Quelle: Hub, Structure Check, "How it works"](../abbildungen/how/structure/02.png)

## Was fest ist

| | Wert |
|---|---|
| Wände und Decken | BSP 150 mm, 5 Lagen, anisotrop |
| Last | ein Lastfall vertikal 1,35 G + 1,5 Q |
| Wind, Erdbeben, Punktlasten | nicht enthalten |
| Öffnungen | nicht enthalten, Decken durchgehend |
| Kerne | nicht enthalten, gehen als BSP-Wände ein |
| Geschosshöhe | 2,8 m im Studio für die Materialmenge; im Training nicht dokumentiert (nicht belegt) |

## Antwort für das Gespräch

"Das Modell rechnet einen festen Holzbau-Aufbau. Für einen anderen Aufbau müsste man neue FE-Daten rechnen und neu trainieren."

## Offen

- Lasten in kN/m², Steifigkeiten und Karamba-Version sind nicht dokumentiert.
- Das Studio rechnet Material als tragende Wandlänge × 2,8 m × 0,15 m BSP.
