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

Damit Wohnungsgrößen und Möbel nicht frei erfunden sind, braucht das Tool eine fachliche Grundlage aus der Praxis. Diese liefert der Planungskatalog einer Berliner Wohnungsbaugesellschaft. Der [[apartment-mix|Apartment Mix]] übernimmt daraus Wohnungstypen und Größen. Der [[furnisher|Furnisher]] übernimmt die Möbel und Bewegungsflächen und prüft sie automatisch, siehe [[moeblierungsscore|Möblierungsscore]]. An einigen Stellen weicht die Engine bewusst etwas vom Katalog ab.

![Quelle: Deck v35](../abbildungen/deck/18_howoge_animation_poster.jpg)

## Wohnungstypen im Mix (Standard)

| Typ | Anteil | Ziel | Bereich |
|---|---|---|---|
| 1-Zimmer | 30 % | 33 m² | 27 bis 40 m² |
| 2-Zimmer | 30 % | 52 m² | 40 bis 60 m² |
| 3-Zimmer | 10 % | 70 m² | 60 bis 80 m² |
| 4-Zimmer | 20 % | 93 m² | 80 bis 100 m² |
| 5-Zimmer | 10 % | 100 m² | 100 bis 115 m² |

Ziel und Bereich: laut Code aus dem HOWOGE-Brief, übernommen aus der Grasshopper-Definition. Die Anteile nennt nur die README "HOWOGE figures". Ob sie im Katalog stehen, ist nicht belegt. Alle Werte lassen sich in der App ändern.

## Möbel: Katalog und Engine

| | Katalog | Furnisher |
|---|---|---|
| Doppelbett | 200 × 210, Modul 370 × 300 | gleich |
| Schrank | Modul 280 × 150 | Freifläche 30 cm weniger tief |
| Dusche, WC | Katalogmodul | kleinere Freifläche |
| Prüfung | von Hand, 1 bis 3 Punkte je Raum | automatisch, 0 bis 100 |
| Raumgewicht | nach Typ 3/2/1 | nach Fläche |

## Grenzen

- Die Flächenbereiche des Katalogs prüft der Furnisher nicht.
- Der Katalog wird zitiert, nicht mitgeliefert.
- Auch das Raumprogramm je Typ in den Hub-Regeln (R1: Schlafzimmer = Zimmerzahl − 1) beruft sich auf den Katalog.
