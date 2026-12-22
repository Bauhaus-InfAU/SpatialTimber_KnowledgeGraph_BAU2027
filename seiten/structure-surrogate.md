---
zustaendig: Patrick
bestaetigt: "Patrick, 22.12.2026"
titel: Structure Surrogate
gruppe: ki
gruppen: [ki]
ebene: 1
kurz: Ein neuronales Netz schätzt in ~5 ms, wie stark jede Wand und Decke eines Holzgebäudes ausgenutzt ist. Es ersetzt die FE-Rechnung beim Vergleichen, nicht beim Nachweis.
quellen:
  - "Modellkarte: huggingface.co/Bauhaus-InfAU/SpatialTimber-StructureSurrogate (Apache-2.0), Kopie hub:apps/structure/MODEL_CARD.md"
  - "Code (nur Inferenz): Repo SpatialTimber-FEM_Surrogate, Pin 62cafca (hub:setup/repos.lock.json:43, hub:apps/structure/server/engine.py:34)"
  - "Auswertung in den Apps: SpatialTimber `apps/structure/server/check.py`"
  - "Trainiert von Patrick Schäferling, TU Dresden (hub:apps/structure/MODEL_CARD.md:165)"
  - "fem:surrogate/model.py:96-172 (Pin 62cafca; Architektur, Maske)"
  - "fem:surrogate/inference.py:21-22,24-42,94-127 (Pin 62cafca; Skalierung, Lagen, Zusatzkanäle)"
  - "hub:apps/structure/MODEL_CARD.md:31,66-96,119-161"
  - "hub:stc/src/stc/structure/vendor/stbridge/encode.py:107-126 (Rastergröße, Zentrierung)"
  - "hub:apps/structure/INTERFACE.md:106 (5 ms, 90 ms, 0,3 s)"
  - "hub:apps/structure/web/src/howData.ts:11 (Beispiel p99 2,765 → 1,039)"
  - "Patrick Schäferling, Gespräch 16.12.2026 (Trainingsbereich 2 bis 5 Geschosse, Verformung in cm)"
---

# Structure Surrogate

Im Entwurfsprozess muss das Tragverhalten hundertfach bewertet werden: für jede Wohnungsaufteilung, jede Variante, jede verschobene Wand. Eine FE-Rechnung ist dafür zu langsam. Zugleich soll das Werkzeug nicht nur bewerten, sondern auch zeigen, wo eine zusätzliche Wand das Tragwerk am meisten verbessert. Ein neuronales Netz leistet beides: Es schätzt die Ausnutzung jedes Wand- und Deckenelements in Millisekunden, und sein Rückwärtsdurchlauf zeigt für jedes Rasterfeld, wie stark eine Wand dort helfen würde. Eingabe und Ausgabe sind Bilder desselben Rasters, ein Grundriss hinein, Karten der Ausnutzung und Deckenverformung je Bauteil heraus. Diese Bild-zu-Bild-Aufgabe legt ein U-Net nahe, hier mit ResNet-Encoder.

![Netz schätzt das FE-Ergebnis (Schema)](../abbildungen/how/structure/an_surrogate.png)

## Input und Output

| | |
|---|---|
| **Input** | 17 Lagen aus 0 und 1 auf 32 × 96 Knoten à 0,625 m: je Geschoss Decke, Wände X, Wände Y; Dach; Auflager. Plus 3 berechnete Lagen (Position, Nähe zum Auflager). |
| **Output** | 16 Lagen Ausnutzung je Element (Rohwert × 85), 6 Lagen Deckenverformung je Ebene (Rohwert × 10). |
| **Nicht Eingabe** | Dicke, Material, Lasten, Öffnungen. Sie stecken fest im Training. |

## So funktioniert es

1. Der Grundriss wird auf das 0,625-m-Raster gelegt, lange Seite längs, mittig, und in 17 Bilder zerlegt.
2. Das Netz (13.922.282 Parameter, U-Net mit ResNet-Encoder und CBAM-Attention) übersetzt diese Bilder in 22 Ergebniskarten. Wo kein Bauteil ist, wird die Ausgabe auf 0 gesetzt.
3. Der [[structure-check|Structure Check]] liest daraus Kennwerte, vor allem Ausnutzung p99.
4. Für "Welche Wand hilft?" liefert ein Rückwärtsdurchlauf die Wirkung jedes Pixels. Die 24 besten Kandidaten werden exakt nachgerechnet (Gradientensuche).

## Ergebnis

| Kennwert | Wert |
|---|---|
| Trainingsdaten | 184.550 synthetische Layouts, 21.000 Test, siehe [[fe-trainingslayouts|FE-Trainingslayouts]] |
| Güte R² gesamt | 0,96 (Ausnutzung 0,95 bis 0,99, Verformung 0,99) |
| Beispiel | p99 277 % → 104 % mit 4 zusätzlichen Wänden |

## Grenzen

- Kein Nachweis, siehe [[kein-nachweis|Kein statischer Nachweis]].
- Nur BSP 150 mm, ein vertikaler Lastfall, kein Wind.
- Treppenkerne und Öffnungen nicht im Training.
- Verformung in cm (Rohwert aus Karamba). Code und Modellkarte nennen mm bzw. "nicht geklärt". Die Apps zeigen sie nur relativ.
