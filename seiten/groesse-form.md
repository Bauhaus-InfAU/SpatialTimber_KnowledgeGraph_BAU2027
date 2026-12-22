---
zustaendig: Patrick
bestaetigt: "Patrick, 22.12.2026"
titel: Größe und Form
gruppe: grenzen
gruppen: [grenzen]
ebene: 1
kurz: Gebäude höchstens 19,375 × 59,375 m, 1 bis 5 Geschosse, nur rechtwinklig, Riegel oder L. Größere Dächer gehen, aber ohne Tragwerksprüfung.
quellen:
  - "wissen/01_Gesamtsystem.md, 02_Site_und_Building.md"
  - "hub:apps/studio/server/src/stc_studio/fill.py:533-542"
  - "hub:apps/studio/server/src/stc_studio/fill.py:544-552"
  - "hub:apps/studio/server/src/stc_studio/precheck.py:1-12"
  - "hub:apps/studio/server/src/stc_studio/precheck.py:22-25"
  - "hub:stc/src/stc/structure/vendor/stbridge/encode.py:9-12"
  - "hub:stc/src/stc/structure/vendor/stbridge/encode.py:32-34"
  - "hub:apps/studio/web/src/building/outlineCheck.ts:17"
  - "hub:apps/studio/web/src/site/plan.ts:182-186"
  - "hub:apps/studio/web/src/how.tsx:234"
  - "hub:apps/mix/web/src/how.tsx:359-360"
---

# Größe und Form

Nicht jedes Gebäude passt ins Tool. Die Grenzen kommen vor allem aus dem Eingaberaster des [[structure-surrogate|Structure Surrogate]]: 32 × 96 Knoten auf dem [[raster|Raster 0,625 m]] ergeben höchstens 19,375 × 59,375 m und 1 bis 5 Geschosse. Diese kommen aus klassischen Wohnbautiefen, die wegen der Belichtung meist nicht tiefer als 14.0 m werden und der brandschutzrechtlichen Schwelle bei 50.0m der offenen Bauweise. Der [[apartment-mix|Apartment Mix]] kann nur Riegel und L, Innenhöfe und Staffelgeschosse gibt es nicht. Größere Gebäude werden nicht gesperrt: Es gibt eine Warnung, und die Strukturschritte entfallen.

![Quelle: Hub, Structure Check, "How it works"](../abbildungen/how/structure/09.png)

## Grenzen

| Grenze | Wert | Grund |
|---|---|---|
| Fläche | 19,375 × 59,375 m | Surrogate-Raster 32 × 96 Knoten, (32 − 1) × 0,625 und (96 − 1) × 0,625 |
| Geschosse | 1 bis 5 | 17 Eingabelagen |
| Form | rechtwinklig | Raster |
| Grundform | Riegel oder L | Mix-Engine; L nur im Verfahren "Apartments-first", jeder Schenkel braucht einen Kern |
| Innenhöfe | nicht möglich | Kontur ohne Löcher |
| Geschosse gleich | eine Kontur für alle | kein Staffelgeschoss, kein anderes Erdgeschoss |

## Was bei Überschreitung passiert

- Warnung, aber keine Sperre. Die Kontur erscheint gelb.
- Die Strukturschritte werden übersprungen ("outline too large").
- Jede Wohnung bekommt ihren ersten regelkonformen Grundriss.
