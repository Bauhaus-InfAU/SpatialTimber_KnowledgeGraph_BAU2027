---
zustaendig: Patrick
bestaetigt: ""
titel: Material (BSP m³)
gruppe: kennwerte
gruppen: [kennwerte]
ebene: 1
kurz: Länge der tragenden Wände mal Geschosshöhe mal 0,15 m: das Brettsperrholz-Volumen der Wände in m³.
quellen:
  - "hub:apps/studio/web/src/studio/perfPanel.ts"
  - "wissen/08_Studio_Ablauf.md"
  - "hub:apps/studio/web/src/studio/perfPanel.ts:39-41"
  - "hub:apps/studio/web/src/studio/perfPanel.ts:109-113"
  - "hub:apps/studio/web/src/studio/perfPanel.ts:120-140"
  - "hub:apps/studio/web/src/studio/perfPanel.ts:163"
  - "hub:stc/src/stc/structure/vendor/stbridge/evaluate.py:48"
  - "hub:stc/src/stc/structure/vendor/stbridge/evaluate.py:84"
  - "hub:apps/studio/web/src/how.tsx:190"
  - "hub:apps/studio/web/src/howExample.ts:4 (structure: removed 216.25, interior 281.875, after.wall 631.875)"
---

# Material (BSP m³)

Ein Ziel des Projekts ist, mit weniger Holz zu bauen. Dafür muss sichtbar werden, was eine schlankere Tragstruktur bringt. Der Kennwert rechnet die tragende Wandlänge in Kubikmeter Brettsperrholz um. Jede Wand, die laut [[structure-surrogate|Structure Surrogate]] nicht tragen muss und die [[gradientensuche|Gradientensuche]] deshalb entfernt, spart Material. Die Wandstärke ist fest, siehe [[ein-aufbau|Ein Aufbau, ein Lastfall]]. Decken zählen nicht mit.

> **Abbildung (eine):** Geschoss vorher und nachher, tragende Wände farbig, entfernte hohl, m³ darunter.

## Definition

**Material = tragende Wandlänge × 2,8 m × 0,15 m** in m³ Brettsperrholz.

- Tragende Wandlänge = Fassade und Wohnungsgrenzen plus die Innenwände, die bleiben, über alle Geschosse.
- Das Panel zeigt dazu den Anteil der entfernten Innenwand an aller Innenwand.

## Beispiel

| | Wert |
|---|---|
| Innenwand gesamt | 282 m |
| nicht tragend | 216 m (77 %) |
| eingespart | 216 × 2,8 × 0,15 ≈ 91 m³ |
| tragend danach | 632 m, also ≈ 265 m³ |

Die 91 m³ und 265 m³ sind aus der Formel abgeleitet und stehen nicht auf der Doku-Seite.

## Grenzen

- Decken zählen nicht mit ("the decks and the CO2 come with the take-off").
- Trennwände, die stattdessen gebaut werden, zählen nicht mit.
