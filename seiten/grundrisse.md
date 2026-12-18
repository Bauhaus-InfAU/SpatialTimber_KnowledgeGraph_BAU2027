---
zustaendig: Martin
bestaetigt: ""
titel: Grundrisse
gruppe: pipeline
gruppen: [pipeline]
ebene: 1
kurz: Jede Wohnung bekommt einen Innengrundriss: zuerst aus dem Archiv, optional vom Layout-Modell. Gewählt wird, was alle Regeln erfüllt und das Tragwerk am wenigsten belastet.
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
---

# Grundrisse

Jede Wohnung braucht einen Grundriss, der die Regeln erfüllt, möblierbar ist und dem Tragwerk möglichst wenig schadet. Live zu entwerfen dauert zu lange und ist unsicher. Deshalb setzt das Tool meist fertige Grundrisse aus dem [[archiv|Archiv]] ein, passend zur Kontur, auch gespiegelt oder gestreckt. Diese Grundrisse entstanden vorab im [[ki-entwurf|KI-Grundrissentwurf]]. Unter den passenden Kandidaten gewinnt der, der die Stabilität am wenigsten verschlechtert. Findet sich nichts, kann der [[layout-generator|Layout Generator]] einspringen.

![Quelle: Hub, Design Studio, "How it works"](../abbildungen/how/studio/11.png)

## Input und Output

| | |
|---|---|
| **Input** | Wohnungskonturen mit Seitenarten und Eingang |
| **Output** | je Wohnung ein regelkonformer, möblierbarer Grundriss in Nutzung und bis zu 2 weitere Optionen, Protokoll mit Kandidaten und Grund der Wahl |

## So funktioniert es

1. **Sammeln:** passende Grundrisse aus dem Archiv (1.762) und dem Projekt, auch gespiegelt. Gestreckte um ganze Rasterbänder, bis die Wohnung 3 regelkonforme hat.
2. **Prüfen:** Planregeln, dann Möblierung. Stopp bei 12 gültigen Kandidaten mit verschiedenen Wänden.
3. **Optional:** bis 5 Versuche des Layout-Modells je leerer Wohnung (Standard, einstellbar bis 50).
4. **Wählen:** Je Wohnung der Kandidat, der die Stabilität am wenigsten verschlechtert. Danach bis zu 3 Tauschrunden.
5. **Optionen:** Der gewählte ist Plan A und kommt in Nutzung. Bis zu 2 weitere regelkonforme mit anderen Wänden werden als B und C gemessen und angeboten.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Zeit im Studio | 21 bis 64 s |
| Zielwert | je 50 % Schächte und Stabilität |
| Gleichstand | innerhalb 2 % gewinnt der Grundriss mit weniger Schächten |
| Doku-Beispiel | 16 von 17 Wohnungen gefüllt |

## Grenzen

- Ohne passende Konturen im Archiv bleibt eine Wohnung leer oder hängt am Layout-Modell. Dessen Grundriss kann eine Regel brechen, das Protokoll sagt welche.
- Ist das Gebäude zu groß für das Strukturmodell, bekommt jede Wohnung ihren ersten regelkonformen Grundriss.
