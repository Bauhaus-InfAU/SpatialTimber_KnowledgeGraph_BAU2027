---
zustaendig: Patrick
bestaetigt: ""
titel: FE-Trainingslayouts
gruppe: daten
gruppen: [daten]
ebene: 1
kurz: 184.550 synthetische Trainingslayouts, augmentiert aus rund 5.000 mit FE in Karamba3D gerechneten Gebäuden. An ihnen hat der Structure Surrogate gelernt.
quellen:
  - "HF: Bauhaus-InfAU/SpatialTimber-StructureSurrogate (Modellkarte)"
  - "wissen/07_Structure_Check.md"
  - "hub:apps/structure/MODEL_CARD.md:117-131 (Rechnung, Umfang, Lücken)"
  - "fem:README.md:169-177 (Branch docs/modelling-clarifications; Lastfall, BSP anisotrop, Decken ohne Öffnungen, keine Kerne)"
  - "hub:stc/src/stc/structure/vendor/stbridge/evaluate.py:388-391 (viele Versagensfälle: Median-Spitze 7,8)"
  - "Patrick Schäferling, Gespräch 16.12.2026 (Bereich 50 × 16 m, 2 bis 5 Geschosse, Auflager, Wände, ca. 5.000, 50-fach)"
---

# FE-Trainingslayouts

Ein Surrogate kann nur lernen, was in seinen Trainingsdaten steckt. Es brauchte deshalb tausende Gebäude mit bekanntem Tragverhalten, auch viele, die versagen, damit das Modell den Unterschied lernt. Ein Grasshopper-Skript erzeugte zufällige Grundrisse mit zufälligen Auflagern und Wänden, Karamba3D rechnete sie. Alle wurden mit [[ein-aufbau|einem Aufbau und einem Lastfall]] gerechnet, und das bestimmt, was der [[structure-surrogate|Structure Surrogate]] kann. Deshalb ersetzt er [[kein-nachweis|keinen statischen Nachweis]].

![Quelle: Deck v35](../abbildungen/deck/karamba_00.jpg)

## Rechnung

| | Wert |
|---|---|
| Programm | Karamba3D in Grasshopper, linear-elastisch (Version nicht dokumentiert) |
| Bauteile | Wände und Decken BSP 150 mm, 5 Lagen, anisotrope Schalen mit Ersatzsteifigkeit nach Eurocode 5 |
| Last | ein Lastfall vertikal 1,35 G + 1,5 Q, kein Wind |
| Anschlüsse | Linienanschluss Wand–Decke |

## Umfang

| | Wert |
|---|---|
| Gebäude | ca. 5.000 gerechnet (4.111 laut Projektnotiz, ungeklärt) |
| Bereich | bis 50 × 16 m, 2 bis 5 Geschosse, Wände 3 bis 19 Rasterfelder |
| Auflager | zufällig an den Langseiten |
| Training | 184.550 Layouts in 110 Dateien |
| Test | 21.000 |
| Augmentierung | 50-fach: Verschieben, 180° drehen, spiegeln |
| Ergänzung | Layouts ohne Wände, weil ein früheres Modell deren Versagen übersah |

Viele Layouts versagen bewusst. Im ersten Datenpaket liegt die Spitzenausnutzung im Median bei etwa 7,8.

## Grenzen

- Kerne und Öffnungen nicht modelliert, Decken immer durchgehend.
- Lasten in kN/m² und Auflagermodellierung in Karamba nicht dokumentiert. Bereich und Auflagerlage nennt nur Patrick, nicht die Modellkarte.
- Trainingsdaten und -code liegen nicht im Repo.
