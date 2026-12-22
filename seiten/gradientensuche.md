---
zustaendig: Patrick
bestaetigt: "Patrick, 22.12.2026"
titel: Gradientensuche
gruppe: ki
gruppen: [ki]
ebene: 1
kurz: Das Surrogate rechnet rückwärts, welche Wand die Last am stärksten senkt. So findet das Tool in Sekunden, welche Wände tragen müssen und welche nicht.
quellen:
  - "hub:apps/structure/server/check.py"
  - "hub:stc/src/stc/structure/vendor/stbridge/thin.py"
  - "wissen/07_Structure_Check.md"
  - "hub:stc/src/stc/structure/vendor/stbridge/thin.py:100-128 (J, Rückwärtsdurchlauf), 36-38 (48, 16, 600 s)"
  - "hub:apps/structure/server/check.py:22-30 (400, 24, J), 209-212 (Summe je Kandidat), 271-272 (24 je Richtung)"
  - "hub:apps/structure/web/src/how.tsx:167 (Spearman 0,12, gemessen im Structure Check)"
  - "hub:apps/structure/web/src/howData.ts:11 (p99 2,765 → 1,039)"
  - "hub:apps/studio/web/src/howExample.ts:4 (216,25 von 281,875 m)"
  - "hub:stc/src/stc/structure/search.py:1-20 (Grundrisswahl mit Gradient)"
---

# Gradientensuche

Ausprobieren, welche Wand das Tragwerk verbessert oder entbehrlich ist, kostet mit herkömmlicher FEM bei hunderten Kandidaten hunderte Rechnungen. Weil der [[structure-surrogate|Structure Surrogate]] ein neuronales Netz ist, geht es damit effizienter. Ein einziger Rückwärtsdurchlauf zeigt für jedes Wand-Pixel, wie stark es die Ausnutzung verändert. Daraus lassen sich alle potenziellen Wände zur Optimierung des Tragwerks in einem Schritt identifizieren. Nur sie können per Forward Pass "exakt" nachgerechnet werden. Das [[design-studio|Design Studio]] findet so beispielsweise nichttragende Innenwände. Auch die Auswahl der Pool-Grundrisse erfolgt nach dieser Logik: je Grundriss werden die Pixel addiert, an denen Wände positioniert sind. So können die Grundrisse anhand ihrer strukturellen Leistungsfähigkeit ausgewählt werden.

![Quelle: Hub, Structure Check, "How it works"](../abbildungen/how/structure/18.png)

## Input und Output

| | |
|---|---|
| **Input** | Gebäude; Kandidaten werden selbst erzeugt: freie Wandlinien (Hinzufügen) oder vorhandene Innenwandstücke (Entfernen) |
| **Output** | gewählte Wände, Ausnutzung davor und danach |

## So funktioniert es

1. Überlastmaß J = Σ softplus(10 (u − 0,8)) / 10 über alle belasteten Pixel, glatt, damit es einen Gradienten hat.
2. Ein Rückwärtsdurchlauf gibt die Wirkung jedes Pixels (im Beispiel 23 ms).
3. Je Kandidat wird die Wirkung über seine Pixel und Geschosse summiert.
4. Die besten werden exakt nachgerechnet: 24 im Structure Check (aus 400 vorsortierten), Batches zu 48 beim Entfernen im Studio.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Hinzufügen, Beispiel | p99 277 % → 104 % mit 4 Wänden |
| Entfernen, Beispiel | 216 von 282 m Innenwand nicht tragend |
| Rangkorrelation Gradient zu exakt | Spearman 0,12 |

## Grenzen

- Der Gradient allein sortiert schlecht (Spearman 0,12). Deshalb wird jeder Vorschlag exakt nachgerechnet.
- "Exakt" heißt exakt laut Surrogate, nicht laut FE-Rechnung.
