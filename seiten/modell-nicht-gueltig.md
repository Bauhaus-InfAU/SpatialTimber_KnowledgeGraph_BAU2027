---
zustaendig: Iuliia
bestaetigt: ""
titel: Modell nicht immer gültig
gruppe: grenzen
gruppen: [grenzen]
ebene: 1
kurz: Der Layout Generator liefert nicht immer gültige Grundrisse. Code repariert vieles, manches bleibt ungültig.
quellen:
  - "ag:src/spatialtimber_apartments/evaluation/validity.py:123-133"
  - "hub:stc/src/stc/floorplan/generated_judge.py, generated_repair.py"
  - "wissen/05_Layout_Generator.md"
  - "hub:apps/layout/MODEL_CARD.md:129"
  - "ag:docs/evaluation.md:21-23"
  - "ag:docs/webapp.md:65,180"
  - "ag:docs/reproducibility.md:12,62-63"
  - "hub:apps/layout/web/src/how.tsx:198,249,263"
  - "hub:apps/layout/web/src/howExample.ts:1-4"
  - "hub:apps/studio/server/src/stc_studio/generator.py:64"
---

# Modell nicht immer gültig

Der [[layout-generator|Layout Generator]] ist ein Bildmodell. Er malt für jede Rasterzelle einer Wohnung eine Raumart, kennt aber keine Planungsregeln. Deshalb trifft er manchmal die Zimmerzahl nicht oder malt Räume ohne Zugang. Der häufigste Fehler sind zu wenige Schlafzimmer. Dazu kommt, dass das Modell nur mit 1.587 Wohnungen aus [[swiss-dwellings|Swiss Dwellings]] trainiert wurde. Deshalb wird jeder Entwurf danach geprüft, wenn nötig repariert und an den [[24-kriterien|Entwurfskriterien]] gemessen. Die Anwendungen zeigen, welche Entwürfe die Prüfung bestehen.

![Quelle: Hub, Layout Generator, "How it works"](../abbildungen/how/layout/21.png)

## Gültigkeit beim Modell ("Strict Validity v1.2")

| Klasse | Bedeutung |
|---|---|
| gültig (EXACT_VALID) | richtige Zimmerzahl, je 1 Wohnzimmer und Küche, mindestens 1 Bad, alle Räume erreichbar, Räume im Rahmen der Trainingsdaten |
| knapp daneben (COUNT_FALLBACK) | 3 oder 4 Schlafzimmer gewünscht, 1 oder 2 fehlen, sonst alles erfüllt |
| ungültig (INVALID) | alle übrigen |

Die Engine des Modells ordnet jeden Entwurf einer dieser drei Klassen zu. "Im Rahmen der Trainingsdaten" heißt: Jeder Raum liegt bei 14 Formmaßen zwischen dem kleinsten und dem größten Wert, den Räume derselben Art in den Trainingswohnungen hatten.

## Beispiele

| Lauf | Ergebnis |
|---|---|
| Automatischer Lauf in der Test-App des Modells | 6 Versuche: 3 gültig, 3 ungültig |
| Fester Lauf mit 4 Versuchen, gleiche Wohnung | 2 gültig, 2 ungültig |
| Wohnung "Deep", 8,13 × 13,75 m, 4 Zimmer, in der App des Layout Generators | 8 Entwürfe, richtige Zimmerzahl: 1 wie gemalt, 3 nach der Nachbearbeitung |
| Test im Design Studio, 20 Wohnungen, je 5 Versuche | 19 mit richtiger Zimmerzahl, 7 bestehen alle Prüfungen |

## Grenzen

- Für das endgültige Modell gibt es keine Gültigkeitsquote, weil der Testteil der Daten gesperrt ist. Der Beitrag zur Konferenz eCAADe 2026 nennt für ein früheres Modell an einer Wohnung 51 % gültige Grundrisse. Mit nachträglich trainierten Zusatzmodulen, die das Modell zu vollständigen, gut erschlossenen und geometrisch sauberen Grundrissen lenken, waren es 80 %. Die Unterlagen des endgültigen Modells führen solche Zusatzmodule nicht auf.
- Die Stützpunkte an der Fassade stammen im Training aus echten Raumgrenzen, in der Anwendung aus dem Gebäude oder von Hand.
- Die Beispiele sind Einzelläufe und keine Statistik.
