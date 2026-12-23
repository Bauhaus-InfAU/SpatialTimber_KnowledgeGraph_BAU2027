---
zustaendig: Iuliia
bestaetigt: ""
titel: Swiss Dwellings
gruppe: daten
gruppen: [daten]
ebene: 1
kurz: Datensatz echter Schweizer Wohnungsgrundrisse (Archilyse AG). Eine von Hand bereinigte Teilmenge von 1.987 Wohnungen trainierte den Layout Generator.
quellen:
  - "hub:apps/layout/MODEL_CARD.md"
  - "ag:datasets/apartment2000"
  - "wissen/05_Layout_Generator.md"
  - "hub:apps/layout/MODEL_CARD.md:102-110"
  - "hub:apps/layout/web/src/links.ts:14"
  - "hub:apps/layout/web/src/how.tsx:174,186,198"
  - "hub:apps/furnisher/web/src/how.tsx:346"
  - "ag:datasets/apartment2000/README.md:64-66,133,141-151,192-206,236"
  - "ag:configs/data/marker_augmentation.json:5-9"
  - "ag:datasets/apartment2000/metadata/schema07_spatial500_v1.json:188-191"
  - "ag:docs/dataset.md:61"
---

# Swiss Dwellings

Ein Grundrissmodell, das wie gebaute Wohnungen entwerfen soll, muss an gebauten Wohnungen lernen, nicht an Regeln. Dafür braucht es viele echte Grundrisse in einheitlicher Form, die ein Programm lesen kann. Swiss Dwellings ist eine solche Sammlung Schweizer Wohngebäude von Archilyse AG, veröffentlicht auf Zenodo. Das Projekt hat daraus 500 Geschosse von Hand bereinigt und knapp 2.000 Wohnungen herausgeschnitten. Mit ihnen wurde der [[layout-generator|Layout Generator]] trainiert und geprüft. Zu den Nutzungsrechten siehe [[lizenzen|Lizenzen]]. Auch der [[neufert|Neufert-4.0]]-Benchmark nutzt Wohnungen aus Swiss Dwellings.

![Quelle: Hub, Layout Generator, "How it works"](../abbildungen/how/layout/13.png)

## Teilmenge "apartment2000"

| | Wert |
|---|---|
| Ausgangsmenge | 500 Geschosse → 2.000 Wohnungen |
| ausgeschlossen | 13 (Fassadenfehler, Räume mit nur punktförmiger Berührung, falsch nummerierte Bäder, vermischte Wohnungen) |
| verwendet | 1.987 aus 499 Geschossen |
| Aufteilung nach Geschossen | Training 1.587, Validierung 200, Test 200 (gesperrt) |
| Fläche | 21 bis 275 m², Mittel 92,2 m² |
| Schlafzimmer 0 / 1 / 2 / 3 / 4 | 8,7 / 24,2 / 39,4 / 23,7 / 4,0 % |

Mit den Trainingswohnungen lernt das Modell. Mit den Validierungswohnungen wird während der Entwicklung geprüft, wie gut es ist. Die Testwohnungen sind gesperrt, an ihnen wurde bisher nicht gemessen.

## Aufbereitung

- Jedes Geschoss wurde zentriert, so gedreht, dass seine Wände dem Raster folgen, und auf das Raster von 0,625 m gelegt.
- Auf der Fassade wurden Stützpunkte nach einer festen Regel ergänzt, im Abstand von 5,0 bis 6,25 m. Die Regel geht von den echten Raumgrenzen aus.
- Im Training werden die Wohnungen zufällig gedreht, gespiegelt und verschoben. So sieht das Modell mehr Varianten, ohne dass neue Grundrisse nötig sind.
- Der Beitrag des Projekts zur Konferenz eCAADe 2026 nutzte noch einen früheren Trainingssatz: 1.768 Wohnungen aus 18.510 bereinigten Wohnungen von Swiss Dwellings.

## Grenzen

- Die Trainingsdaten sind nicht veröffentlicht.
