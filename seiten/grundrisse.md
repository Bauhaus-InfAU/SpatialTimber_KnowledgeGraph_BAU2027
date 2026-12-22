---
zustaendig: Martin
bestaetigt: ""
titel: Grundrisse
gruppe: pipeline
gruppen: [pipeline]
ebene: 1
kurz: Jede Wohnung bekommt einen regelkonformen Grundriss aus dem Archiv. Welcher, entscheidet der Gradient des Strukturmodells: eingesetzt wird, was das Tragwerk am wenigsten belastet.
quellen:
  - "wissen/08_Studio_Ablauf.md (Schritt Apartments)"
  - "hub:apps/studio/server/src/stc_studio/fill.py, candidates.py"
  - "hub:apps/studio/server/src/stc_studio/fill.py:7-31"
  - "hub:apps/studio/server/src/stc_studio/fill.py:94"
  - "hub:apps/studio/server/src/stc_studio/candidates.py:68"
  - "hub:apps/studio/server/src/stc_studio/candidates.py:1220-1221"
  - "hub:apps/studio/server/src/stc_studio/parametric.py:43-45"
  - "hub:apps/studio/server/src/stc_studio/pipeline.py:16-23"
  - "hub:apps/studio/server/src/stc_studio/pipeline.py:76-77"
  - "hub:stc/src/stc/structure/search.py:13-27"
  - "hub:stc/src/stc/structure/search.py:69-70"
  - "hub:apps/studio/web/src/how.tsx:86-98"
  - "hub:stc/src/stc/structure/vendor/stbridge/furnish.py:166-205"
---

# Grundrisse

Je Wohnung gibt es meist mehrere regelkonforme Grundrisse, und jeder stellt seine Innenwände woanders hin. Alle Kombinationen exakt zu rechnen dauert zu lange. Deshalb nutzt das Tool den Gradienten des [[structure-surrogate|Structure Surrogate]]: Er zeigt je Pixel, wie stark eine Wand dort die Last erhöht. Je Kandidat wird er über die neuen Wände summiert, der kleinste wird eingesetzt, dann wird neu gerechnet. Die Kandidaten stammen aus dem [[archiv|Archiv]], gezeichnet im [[ki-entwurf|KI-Grundrissentwurf]].

![Grundrisswahl nach Gradient (Schema)](../abbildungen/how/structure/grundrisswahl_gradient.png)

## Input und Output

| | |
|---|---|
| **Input** | Wohnungskonturen, je Wohnung die regelkonformen Kandidaten |
| **Output** | je Wohnung ein Grundriss und bis zu 2 Optionen, mit Protokoll |

## So funktioniert es

1. **Sammeln:** passende Grundrisse aus dem Archiv (1.762), geprüft auf Regeln und Möblierung, bis 12 je Wohnung.
2. **Gradient:** ein Rückwärtsdurchlauf durch das Surrogate, alle Wohnungen leer.
3. **Schätzen und einsetzen:** Summe über die neuen Wände je Kandidat, der kleinste kommt in den Plan, dann neu rechnen.
4. **Tauschen:** bis zu 3 Runden mit exakter Vorhersage. Zweites Kriterium sind die Schächte, Gewicht einstellbar.

## Ergebnis

Im Studio 21 bis 64 s, im Doku-Beispiel 16 von 17 Wohnungen gefüllt.

## Grenzen

- Der Gradient ist eine lineare Schätzung, darum wird nach jedem Einsetzen neu gerechnet.
- Ohne passende Kontur im Archiv bleibt eine Wohnung leer oder hängt am [[layout-generator|Layout Generator]].
