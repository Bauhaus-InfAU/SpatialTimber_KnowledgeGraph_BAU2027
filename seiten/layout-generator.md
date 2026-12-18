---
zustaendig: Luyang
bestaetigt: ""
titel: Layout Generator
gruppe: ki
gruppen: [ki, werkzeuge]
ebene: 1
kurz: Ein Diffusionsmodell (FLUX.1-schnell mit Adaptern) malt in eine Wohnungskontur ein Raumlabel je Rasterzelle. Wände, Türen und Möbel ergänzt danach Code.
quellen:
  - "engine: SpatialTimber Apartment_Generators 0.5.0"
  - "hub:apps/layout/MODEL_CARD.md"
  - "HF: Bauhaus-InfAU/SpatialTimber-LayoutGenerator"
  - "wissen/05_Layout_Generator.md"
  - "hub:apps/layout/MODEL_CARD.md:19,74-82,89-96,104,116-123,129"
  - "hub:apps/layout/INTERFACE.md:8,10"
  - "hub:apps/layout/web/src/how.tsx:198,249"
  - "hub:apps/layout/web/src/howExample.ts:1-4"
  - "hub:apps/studio/server/src/stc_studio/generator.py:5,64"
  - "hub:stc/src/stc/floorplan/generated_repair.py:80"
  - "ag:docs/inference.md:40,42"
  - "ag:docs/reproducibility.md:20"
  - "ag:configs/training/final_step23805.json:3"
---

# Layout Generator

Für Wohnungskonturen, zu denen das Archiv nichts hat, braucht es einen Grundriss aus dem Nichts. Regeln allein erzeugen selten Grundrisse, die sich wie gebaute Wohnungen anfühlen. Der Layout Generator ist deshalb ein Bildmodell, das an echten Wohnungen aus [[swiss-dwellings|Swiss Dwellings]] gelernt hat. Es bekommt die Kontur mit Eingang und Stützen als Bild und malt in rund 3,3 bis 3,5 s ein Raumlayout. Weil ein Bildmodell keine Regeln kennt, prüft danach Code die Zimmerzahl und ordnet die Vorschläge nach den [[24-kriterien|Entwurfskriterien]].

![Quelle: Hub, Layout Generator, "How it works"](../abbildungen/how/layout/20.png)

## Input und Output

| | |
|---|---|
| **Input** | Bild 64 × 64 Zellen (40 × 40 m): Wohnung weiß, Eingang rot, Stützen blau. Dazu Schlafzimmerzahl 0 bis 4 |
| **Output** | 64 × 64 Raumlabels, 12 Typen (Wohnzimmer, Küche, Bad 1 bis 3, Schlafzimmer 1 bis 4, Flur, Balkon, Abstellraum) |

## So funktioniert es

1. Basis: FLUX.1-schnell, 12 Mrd. Parameter, eingefroren. Kein Text, kein Prompt.
2. Ein Bild-Adapter (LoRA, Rang 32) liest die Kontur, zwei Zahl-Adapter die Schlafzimmerzahl.
3. Genau 8 Rechenschritte aus Rauschen, ohne Guidance. Gleicher Seed ergibt dasselbe Layout.
4. Pixel werden auf 12 erlaubte Farben gerundet, dann Mehrheit je 8 × 8-Pixelblock.
5. Code räumt auf, repariert bis zu 40 Züge, setzt Türen und möbliert.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Trainingsdaten | 1.987 Wohnungen (1.587 Training) |
| Gelernte Parameter | 133,9 Mio. (rund 1 % der Basis) |
| Training | 23.805 Schritte |
| Tempo RTX PRO 6000 | ~3,2 bis 3,5 s je Layout, ~25 GB GPU-Speicher, Laden ~52 s |
| Beispiel "Deep" | 8 Entwürfe, richtige Zimmerzahl: 1 roh, 3 nach Bearbeitung |

## Grenzen

- Nicht jeder Entwurf ist gültig, siehe [[modell-nicht-gueltig|Modell nicht immer gültig]].
- Für das finale Modell gibt es keine Gültigkeitsrate, der Testdatensatz ist versiegelt. Das eCAADe-2026-Paper nennt 51 % für ein früheres Modell an einer Wohnung.
- Im Studio standardmäßig aus. Eingeschaltet höchstens 5 Versuche je Wohnung ohne Archivtreffer.
