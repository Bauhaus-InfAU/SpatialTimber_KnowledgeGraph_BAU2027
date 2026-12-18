---
zustaendig: Martin
bestaetigt: ""
titel: Standort
gruppe: pipeline
gruppen: [pipeline]
ebene: 1
kurz: Der Nutzer wählt in Berlin ein Gebäude, das Tool schneidet das Dach und legt das 0,625-m-Raster darauf. Daraus entsteht die Kontur der Aufstockung.
quellen:
  - "hub:setup/fetch_berlin.py"
  - "hub:apps/studio/web/src/site/cut.ts, precheck.ts, plan.ts"
  - "wissen/02_Site_und_Building.md"
  - "hub:apps/studio/web/src/site/cut.ts:4-13"
  - "hub:apps/studio/web/src/site/cut.ts:19-23"
  - "hub:apps/studio/web/src/site/precheck.ts:2-12"
  - "hub:apps/studio/web/src/site/plan.ts:182-187"
  - "hub:apps/studio/web/src/site/plan.ts:306-320"
  - "hub:apps/studio/web/src/how.tsx:21-30"
  - "hub:apps/studio/server/src/stc_studio/precheck.py:4-10"
  - "hub:setup/README.md:63"
  - "hub:setup/fetch_berlin.py:37"
  - "hub:apps/studio/server/data/berlin_preview/PREVIEW.json:23"
---

# Standort

Eine Aufstockung beginnt auf einem bestehenden Dach. Dessen Form ist unregelmäßig, das Tool braucht aber eine saubere, rechtwinklige Grundfläche auf einem festen Raster. Deshalb wird das echte Berliner Dach aus den [[berlin-daten|Berlin-Daten]] (Geoportal, ALKIS) in Schnitthöhe aufgeschnitten. Das Raster wird an der Hauptrichtung der Dachkanten ausgerichtet, und alle Zellen, die ganz im Schnitt liegen, ergeben die Kontur. So entsteht aus jedem realen Gebäude in Sekunden eine Grundfläche, mit der alle weiteren Schritte rechnen können.

![Quelle: Hub, Design Studio, "How it works"](../abbildungen/how/studio/07.png)

## Input und Output

| | |
|---|---|
| **Input** | Adresse oder Klick auf ein Gebäude in Berlin, Schnitthöhe |
| **Output** | Kontur der Aufstockung auf dem [[raster|Raster 0,625 m]], Nordrichtung, Fußhöhe |

## So funktioniert es

1. Behalten werden nur Dachflächen, die nach oben zeigen und über der Schnitthöhe liegen.
2. Startwert der Schnitthöhe: die Flachdachebene (Aufzugsüberfahrt wird abgeschnitten), sonst die Traufe.
3. Das Raster folgt der Hauptrichtung der Dachkanten (größte Kantenlänge je Richtung), lange Seite entlang x, auf dem Dach zentriert.
4. Kontur = alle Rasterzellen, die ganz im Dachschnitt liegen, vereinigt zu einem rechtwinkligen Polygon ohne Innenhöfe.
5. Ohne Standort kann man das Gebäude im [[design-studio|Design Studio]] auch von Hand zeichnen.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Datenumfang ganze Stadt | ~4,5 GB, mehrere Stunden Download |
| Vorschau im Repo | 1 × 1 km, 589 Gebäude |
| Einrasten | Traufe, Flachdachebenen, höchster Punkt (Fangbereich 0,4 m), Pfeiltasten 0,1 m |
| Doku-Beispiel | Kontur 35,625 × 10 m (57 × 16 Zellen, 356 m² je Geschoss), Basis 20,4 m über Grund |

## Grenzen

- Nur Berlin.
- Über 19,375 × 59,375 m gibt es eine Warnung. Nichts wird gesperrt, nur der Strukturteil entfällt.
