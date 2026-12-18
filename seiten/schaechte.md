---
zustaendig: Martin
bestaetigt: ""
titel: Schächte
gruppe: kennwerte
gruppen: [kennwerte]
ebene: 1
kurz: Kleinste Zahl gemeinsamer Steigschächte, die alle Bäder und Küchen erreichen. Weniger Schächte heißt einfachere Installation.
quellen:
  - "hub:stc/src/stc/evals/shafts.py"
  - "wissen/04_Archiv_und_Planregeln.md, 08_Studio_Ablauf.md"
  - "hub:stc/src/stc/evals/shafts.py:8-31"
  - "hub:stc/src/stc/evals/shafts.py:48-53"
  - "hub:stc/src/stc/evals/shafts.py:55-61"
  - "hub:stc/src/stc/archive/interiors.py:263-268"
  - "hub:apps/studio/server/src/stc_studio/pipeline.py:84"
  - "hub:apps/studio/server/src/stc_studio/fill_search.py:44"
  - "hub:stc/src/stc/structure/search.py:13-18"
  - "hub:stc/src/stc/structure/search.py:70"
---

# Schächte

Jeder Steigschacht kostet Fläche und Installation, und Schächte müssen auf jedem Geschoss an derselben Stelle stehen. Ein Grundriss mit Bad und Küche weit auseinander braucht mehr davon. Deshalb zählt dieser Wert, wie viele Schächte nötig sind, wenn WC, Waschbecken, Dusche und Spüle innerhalb fester Reichweiten liegen müssen. Das [[design-studio|Design Studio]] wählt Grundrisse auch danach, zu 50 % neben der Stabilität. Die [[gradientensuche|Gradientensuche]] wird so auch auf Schächte ausgerichtet. Im [[archiv|Archiv]] ist es eine Filterachse.

![Quelle: Hub, Archive, "How it works"](../abbildungen/how/archive/11.png)

## Definition

| Anschluss | Reichweite weich / hart |
|---|---|
| WC | 2,5 / 4 m |
| Waschbecken | 4 / 6 m |
| Dusche, Wanne, Spüle, Waschmaschine | 4 / 5 m |

- Abstand als Manhattan-Abstand (nur waagrecht und senkrecht), weil Leitungen an Wänden laufen.
- Seit 08.12.2026 gilt die weiche Reichweite als Grenze. Die Küche wird bis zur gezeichneten Arbeitsplatte gemessen.
- Ein Schacht steht an einer Wand, auf jedem Geschoss an derselben Stelle.
- Im Archiv: Schächte je Wohnung allein, ohne Teilen mit Nachbarn.

## Nutzung

- Grundrisswahl im Studio: Zielwert je 50 % Schächte und Stabilität.
- Bei Gleichstand im Tragwerk (innerhalb 2 %) gewinnt der Grundriss mit weniger Schächten.
