---
zustaendig: Martin
bestaetigt: ""
titel: Möblierung
gruppe: pipeline
gruppen: [pipeline]
ebene: 1
kurz: Jeder Raum jeder Wohnung wird mit Pflichtmöbeln getestet. Nur Grundrisse mit Score ab 90 kommen durch.
quellen:
  - "wissen/06_Furnisher.md"
  - "wissen/04_Archiv_und_Planregeln.md (Kriterium 24)"
  - "hub:stc/floorplan-designer/design/criteria.md:73"
  - "hub:stc/floorplan-designer/design/measures.md:21"
  - "hub:apps/studio/web/src/how.tsx:104-110"
  - "hub:apps/furnisher/web/src/how.tsx:4"
  - "hub:apps/furnisher/web/src/how.tsx:333"
  - "hub:apps/furnisher/web/src/how.tsx:344-345"
  - "hub:apps/furnisher/web/src/how.tsx:357"
  - "hub:apps/archive/web/src/how.tsx:172"
  - "hub:apps/studio/server/src/stc_studio/candidates.py:27-33"
---

# Möblierung

Ein Grundriss kann alle Maßregeln erfüllen und trotzdem unbewohnbar sein, weil Bett, Schrank oder Küche nirgends hineinpassen. Deshalb prüft der [[furnisher|Furnisher]] jeden Grundriss mit echten Möbeln: Er probiert jedes Pflichtmöbel an jeder Stelle entlang der Wände und hält Türen, Fenster und Bewegungsflächen frei. Daraus entsteht der [[moeblierungsscore|Möblierungsscore]]. Die Prüfung läuft nicht als eigener Schritt am Ende, sondern in jedem Grundrissschritt. Eine Wohnung gilt ab 90 Punkten, wenn jeder Raum außer dem Flur voll möbliert ist.

![Quelle: Hub, Furnisher, "How it works"](../abbildungen/how/furnisher/01.png)

## Input und Output

| | |
|---|---|
| **Input** | Räume als Polygone, Türen, Fenster, Wohnungstyp |
| **Output** | Score je Raum und Wohnung, gewählte Möbellagen |

## So funktioniert es

1. Läuft nicht als eigener Schritt am Ende, sondern als Prüfung in jedem Grundrissschritt.
2. Jedes Möbel wird an jeder Stelle entlang der Wände probiert, Türen, Fenster und Bewegungsflächen bleiben frei.
3. Möbel passt an 2 oder mehr Stellen: 1; an einer: 0,75; nirgends: 0; nur kleinere Größe: × 0,85.
4. Raumscore gewichtet die Möbel (Bett 60 %, Schrank 40 %), Wohnungsscore = Mittel nach Raumfläche.
5. Möbelmaße folgen dem [[howoge|HOWOGE-Katalog]] (Planungskatalog V 2.0, 2016), teils etwas kleiner.
6. Schwelle: Wohnung ≥ 90 und jeder Raum außer dem Flur voll möbliert.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Archiv | 90 bis 100, Median 97 |
| Beispiel | Wohnung 93,6 |

## Grenzen

- Prüft Möblierbarkeit, nicht Wohnqualität.
- Dusche und WC haben kleinere Bewegungsflächen als der Katalog, der Schrank ist 30 cm weniger tief.
