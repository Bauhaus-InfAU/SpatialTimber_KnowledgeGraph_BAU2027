---
zustaendig: Martin
bestaetigt: ""
titel: Nur Berlin
gruppe: grenzen
gruppen: [grenzen]
ebene: 1
kurz: Standorte gehen nur in Berlin, weil nur dort die Stadtdaten eingebunden sind. Von Hand gezeichnete Gebäude gehen überall.
quellen:
  - "hub:apps/studio/server/src/stc_studio/site.py:32"
  - "wissen/02_Site_und_Building.md"
  - "hub:apps/studio/server/src/stc_studio/site.py:1-16"
  - "hub:setup/fetch_berlin.py:58-68"
  - "hub:apps/studio/web/src/how.tsx:235"
  - "hub:apps/studio/server/data/berlin_preview/PREVIEW.json:5"
---

# Nur Berlin

Die Frage, ob das Tool auch in anderen Städten funktioniert, betrifft nur die Stadtdaten, nicht die Methode. Eingebunden sind die [[berlin-daten|Berlin-Daten]] mit festem Koordinatensystem, Adresssuche und 3D-Gebäuden. Für eine andere Stadt bräuchte es deren 3D-Gebäude und Kataster und eine angepasste Aufbereitung. Im [[design-studio|Design Studio]] kann man ein Gebäude aber auch ohne Standort zeichnen, dann gelten alle anderen Schritte unverändert. Zur [[verfuegbarkeit|Verfügbarkeit]]: Die Berlin-Daten lädt man einmal herunter.

> **Abbildung (eine):** Berlin-Umriss mit Datenkacheln.

## Warum

- Koordinatensystem fest EPSG:25833, Szenenursprung in Berlin (E 392795,95 / N 5825964,65).
- Adresssuche, 3D-Gebäude und Straßenraum kommen aus Berliner Daten, lokal gespeichert. Die Doku sagt: "The site picker knows one city model".
- Download-Adressen und Gesamtausschnitt Berlins sind im Skript fest eingetragen.

## Was eine andere Stadt bräuchte

1. LoD2-Gebäude und Kataster der Stadt.
2. Eine angepasste Aufbereitung wie fetch_berlin.py.
3. Anderes Koordinatensystem und anderer Ursprung.

Diese Liste ist eine Einschätzung, im Repo ist das nicht beschrieben (nicht belegt).

## Antwort für das Gespräch

"Die Methode ist ortsunabhängig. Eingebunden sind nur die Berliner Daten." (Einschätzung)
