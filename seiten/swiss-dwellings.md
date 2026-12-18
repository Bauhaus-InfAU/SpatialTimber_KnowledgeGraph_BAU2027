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

Ein Grundrissmodell, das wie gebaute Wohnungen entwerfen soll, muss an gebauten Wohnungen lernen, nicht an Regeln. Dafür braucht es viele echte Grundrisse in einheitlicher, maschinenlesbarer Form. Swiss Dwellings ist eine solche Sammlung Schweizer Wohngebäude, veröffentlicht auf Zenodo. Der [[layout-generator|Layout Generator]] hat an knapp 2.000 Wohnungen daraus gelernt. Zu den Nutzungsrechten siehe [[lizenzen|Lizenzen]]. Auch der [[neufert|Neufert-4.0]]-Benchmark nutzt Schweizer Wohnungen.

![Quelle: Hub, Layout Generator, "How it works"](../abbildungen/how/layout/13.png)

## Teilmenge "apartment2000"

| | Wert |
|---|---|
| Ausgangsmenge | 500 Geschosse → 2.000 Wohnungen |
| ausgeschlossen | 13 (Fassadenfehler, Punktkontakte, Bad-Präfix, gemischte Quelle) |
| verwendet | 1.987 aus 499 Geschossen |
| Aufteilung nach Geschossen | Training 1.587, Validierung 200, Test 200 (versiegelt) |
| Fläche | 21 bis 275 m², Mittel 92,2 m² |
| Schlafzimmer 0 / 1 / 2 / 3 / 4 | 8,7 / 24,2 / 39,4 / 23,7 / 4,0 % |

## Aufbereitung

- Geschosse zentriert, gedreht und auf das 0,625-m-Raster gebracht.
- Stützpunkte aus echten Raumgrenzen nach fester Regel, Abstand 5,0 bis 6,25 m.
- Im Training gedreht, gespiegelt, verschoben.
- Das eCAADe-2026-Paper nutzte noch 1.768 Wohnungen aus 18.510 bereinigten.

## Grenzen

- Bereinigung und Ausschnitt sind nicht dokumentiert, die Skripte nur per Hash referenziert.
- Im Engine-Repo ist die Quelle nicht genannt, nur in der Hub-Modellkarte. Die genutzte Version ist nicht festgehalten.
- Die Trainingsdaten sind nicht veröffentlicht.
