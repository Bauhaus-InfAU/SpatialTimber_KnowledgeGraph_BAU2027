---
zustaendig: Iuliia
bestaetigt: ""
titel: HOWOGE-Katalog
gruppe: daten
gruppen: [daten, regeln]
ebene: 1
kurz: Wohnungsbewertungssystem der Berliner HOWOGE (2016). Liefert Wohnungsgrößen für den Mix und Möbelmaße für den Furnisher.
quellen:
  - "HOWOGE: Das Wohnungsbewertungssystem für Neubauprojekte, Planungskatalog V 2.0, 2016"
  - "wissen/06_Furnisher.md, 03_Apartment_Mix.md"
  - "mix:apartment-mix-app/src/types.ts:80-90, mix:apartment-mix-app/README.md:387-389"
  - "hub:apps/furnisher/web/src/how.tsx:197-206, 334, 344, 357"
  - "hub:apps/furnisher/README.md:63, 75"
  - "hub:stc/src/stc/core/room_rules.py:100"
---

# HOWOGE-Katalog

Wohnungsgrößen und Möbel sollen nicht frei erfunden sein, sondern sich auf eine erprobte Planungspraxis stützen. Diese Grundlage liefert die HOWOGE, eine Berliner Wohnungsbaugesellschaft, mit ihrem Planungskatalog von 2016. Der [[apartment-mix|Apartment Mix]] übernimmt von der HOWOGE die Wohnungstypen und ihre Zielgrößen. Der [[furnisher|Furnisher]] übernimmt aus dem Katalog die Möbel mit ihren Bewegungsflächen und prüft automatisch, ob sie in die Räume passen, siehe [[moeblierungsscore|Möblierungsscore]]. In einigen Punkten weicht die Engine vom Katalog ab.

## Wohnungstypen im Mix (Standard)

| Typ | Anteil | Ziel | Bereich |
|---|---|---|---|
| 1-Zimmer | 30 % | 33 m² | 27 bis 40 m² |
| 2-Zimmer | 30 % | 52 m² | 40 bis 60 m² |
| 3-Zimmer | 10 % | 70 m² | 60 bis 80 m² |
| 4-Zimmer | 20 % | 93 m² | 80 bis 100 m² |
| 5-Zimmer | 10 % | 100 m² | 100 bis 115 m² |

Zielfläche und Bereich stammen laut Code aus Vorgaben der HOWOGE und wurden aus der Grasshopper-Definition des Projekts übernommen. Alle Werte lassen sich in der App ändern.

## Möbel: Katalog und Engine

| | Katalog | Furnisher |
|---|---|---|
| Doppelbett | 200 × 210, Modul 370 × 300 | gleich |
| Schrank | Modul 280 × 150 | Bewegungsfläche 30 cm weniger tief |
| Dusche, WC | Katalogmodul | kleinere Bewegungsfläche |
| Prüfung | von Hand, 1 bis 3 Punkte je Raum | automatisch, 0 bis 100 |
| Raumgewicht | nach Raumtyp 3, 2 oder 1 | nach Fläche |

Maße in cm. Ein Modul ist ein Möbelstück zusammen mit seiner Bewegungsfläche.

## Grenzen

- Die Flächenbereiche, die der Katalog je Wohnungstyp vorgibt, prüft der Furnisher nicht.
- Der Katalog wird zitiert, liegt dem Tool aber nicht bei.
- Auch die Grundrissregeln des Demonstrators berufen sich auf den Katalog. Danach hat jede Wohnung ein Wohnzimmer, alle übrigen Zimmer sind Schlafräume. Eine 3-Zimmer-Wohnung hat also zwei Schlafräume.
