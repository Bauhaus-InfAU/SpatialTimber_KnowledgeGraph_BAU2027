---
zustaendig: Martin
bestaetigt: ""
titel: Tragwerk
gruppe: pipeline
gruppen: [pipeline]
ebene: 1
kurz: Das Surrogate schätzt in Millisekunden, wie stark jede Wand und Decke ausgenutzt ist. Danach werden überflüssige tragende Innenwände zu leichten Trennwänden.
quellen:
  - "wissen/07_Structure_Check.md"
  - "wissen/08_Studio_Ablauf.md (Schritt Walls)"
  - "hub:stc/src/stc/structure/vendor/stbridge/thin.py"
  - "hub:stc/src/stc/structure/vendor/stbridge/thin.py:1-21"
  - "hub:stc/src/stc/structure/vendor/stbridge/thin.py:36-38"
  - "hub:stc/src/stc/structure/vendor/stbridge/evaluate.py:54-62"
  - "hub:apps/studio/web/src/how.tsx:120-136"
  - "hub:apps/studio/web/src/howExample.ts:4 (structure: before 2.35, after 0.96, removed 216.25 of 281.875 m, 384 evaluations, 0.5 s)"
  - "hub:apps/studio/server/src/stc_studio/pipeline.py:86-87"
  - "hub:apps/studio/web/src/studio/pipeline.ts:511"
  - "hub:apps/structure/MODEL_CARD.md:123"
  - "hub:apps/structure/MODEL_CARD.md:154-158"
---

# Tragwerk

Im Holzbau trägt jede Wand, die stehen bleibt, Kosten und Material. Gleichzeitig muss das Gebäude halten. Welche Innenwände wirklich tragen müssen, ließe sich mit FE-Rechnungen nur langsam herausfinden. Der [[structure-surrogate|Structure Surrogate]] schätzt das Tragverhalten in Millisekunden, und die [[gradientensuche|Gradientensuche]] entfernt Schritt für Schritt Innenwandstücke, solange kein Element über die Grenze steigt. Wohnungsgrenzen und Fassade tragen immer. Was entfällt, bleibt als leichte Trennwand im Plan und spart [[material|Material]].

![Quelle: Hub, Design Studio, "How it works"](../abbildungen/how/studio/13.png)

## Input und Output

| | |
|---|---|
| **Input** | Gebäude mit allen Grundrissen |
| **Output** | Liste der tragenden Innenwände, Ausnutzungskarte, p99 |

## So funktioniert es

1. Wohnungsgrenzen (Trenn-, Flur- und Kernwände) und Fassade tragen immer.
2. Jedes Innenwandstück ist Kandidat zum Entfernen. Ein Stück reicht von Knoten zu Knoten, keine einzelnen 0,625-m-Schritte.
3. Ein Stück darf weg, wenn kein belastetes Element über max(Start × 1,05; 1,0) steigt.
4. Je Runde: nach Gradient ordnen, die besten 48 exakt prüfen, bis zu 16 zusammen entfernen. Ein gescheitertes Stück wird nicht erneut versucht.
5. Entfernte Wände bleiben im Plan als leichte Trennwände.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Beispiel | 216 von 282 m Innenwand müssen nicht tragen (77 %) |
| Höchste Ausnutzung danach | 0,96 (nur Wohnungswände: 2,35) |
| Rechenaufwand Beispiel | 384 Vorhersagen in 0,5 s auf der Grafikkarte |
| Zeit im Studio | 2 bis 7 s |

## Grenzen

- Vergleich, kein Nachweis. Ein Ingenieur prüft das Gebäude.
- Toleranz 5 % Standard, einstellbar 0 bis 20 %.
- Keine Öffnungen, keine Wandstärken, nur ein vertikaler Lastfall.
