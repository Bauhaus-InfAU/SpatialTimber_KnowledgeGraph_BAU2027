---
zustaendig: Martin
bestaetigt: ""
titel: Berlin-Daten
gruppe: daten
gruppen: [daten]
ebene: 1
kurz: Offene Geodaten Berlins: 3D-Gebäude (LoD2), Grundstücke, Straßen, Bäume. Daraus entsteht die Stadtansicht im Studio.
quellen:
  - "hub:setup/fetch_berlin.py"
  - "hub:apps/studio/server/data/berlin_preview/PREVIEW.json"
  - "wissen/02_Site_und_Building.md"
  - "hub:setup/fetch_berlin.py:1-41"
  - "hub:setup/fetch_berlin.py:63-68"
  - "hub:setup/fetch_berlin.py:76-87"
  - "hub:apps/studio/server/src/stc_studio/site_stream.py:1-12"
  - "hub:apps/studio/server/src/stc_studio/site.py:7-11"
  - "hub:apps/studio/server/src/stc_studio/site.py:37"
  - "hub:apps/studio/server/data/berlin_preview/PREVIEW.json:4-23"
  - "hub:setup/README.md:63"
  - "hub:apps/studio/README.md:36"
---

# Berlin-Daten

Eine Aufstockung lässt sich nur an einem echten Gebäude überzeugend zeigen, mit seinem Dach, seiner Straße und seinen Nachbarn. Das [[design-studio|Design Studio]] lädt dafür offene Berliner Stadtdaten: 3D-Gebäude aus dem Geoportal, Kataster und Straßenraum aus ALKIS, dazu wenige OpenStreetMap-Objekte. Ein Skript holt sie von den Anbietern und bereitet sie für die 3D-Ansicht auf, das Projekt veröffentlicht sie nicht neu, siehe [[lizenzen|Lizenzen]]. Deshalb arbeitet das Tool [[nur-berlin|nur in Berlin]].

> **Abbildung (eine):** 3D-Stadtausschnitt mit Gebäuden, Straßen und Bäumen. Quelle: Design Studio, Schritt Site.

## Quellen und Inhalt

| Quelle | Inhalt | Lizenz |
|---|---|---|
| Geoportal Berlin, LoD2 CityGML | 925 Kacheln à 1 × 1 km, ~1,8 GB | dl-de/zero-2.0 |
| WFS gdi.berlin.de, 11 Layer | ALKIS-Gebäude und Flurstücke, Fahrbahn, Gehweg, Radweg, Parken, Grün, Tram, Straßennetz, Straßen- und Anlagenbäume | dl-de/zero-2.0 |
| OpenStreetMap | Bänke, Spielplätze | ODbL |

## Aufbereitung

1. Boden-Datenbank (1,8 GB), ALKIS-Grundrisse mit Adressen (0,3 GB), Adressindex für die Suche.
2. CityGML in ein kompaktes Binärformat für die 3D-Ansicht (250-m-Zellen, zwei Detailstufen, 0,5 GB).
3. Ohne LoD2: ALKIS-Grundriss × Geschosszahl × 3 m.

## Ergebnis

| | Wert |
|---|---|
| ganze Stadt | ~4,5 GB, mehrere Stunden, meist für die WFS-Layer |
| Vorschau im Repo | 1 × 1 km, 589 Gebäude, Stand 15.12.2026 |
| Koordinaten | EPSG:25833 (UTM 33N) |

Zur Laufzeit lädt das Studio nichts nach. Nur mit `STC_GROUND_ONLINE=1` fragt die 2D-Karte fehlende Daten online ab.
