---
zustaendig: Martin
bestaetigt: ""
titel: Archiv
gruppe: werkzeuge
gruppen: [werkzeuge, daten]
ebene: 1
kurz: 1.762 Wohnungsgrundrisse, von KI gezeichnet und gegen die Regeln geprüft. Das Studio setzt sie in neue Wohnungen ein.
quellen:
  - "hub:apps/archive/web/src/how.tsx"
  - "hub:stc/src/stc/archive/"
  - "wissen/04_Archiv_und_Planregeln.md"
  - "hub:apps/archive/web/src/how.tsx:168-172"
  - "hub:apps/archive/web/src/how.tsx:158-165"
  - "hub:apps/archive/web/src/how.tsx:208"
  - "hub:apps/archive/web/src/how.tsx:213"
  - "hub:apps/archive/web/src/how.tsx:222-224"
  - "hub:apps/archive/README.md:3-8"
  - "hub:stc/src/stc/floorplan/reuse.py:11-15"
  - "hub:stc/src/stc/floorplan/reuse.py:858"
  - "hub:stc/src/stc/core/drawing_keys.py:36-38"
  - "hub:stc/src/stc/floorplan/stretch.py:9-13"
  - "hub:stc/src/stc/floorplan/stretch.py:23-24"
  - "hub:stc/src/stc/archive/store.py:9-12"
  - "hub:apps/studio/server/tests/fixtures/test_building/expect.json:5"
  - "hub:apps/studio/server/tests/fixtures/test_building/expect.json:19"
  - "hub:apps/studio/server/src/stc_studio/pipeline.py:54"
---

# Archiv

Gute Grundrisse zu entwerfen dauert, live auf der Messe wie im Entwurf. Deshalb gibt es einen Vorrat an fertigen, geprüften Grundrissen, die zu einer Wohnungskontur passen und sofort eingesetzt werden können. Jeder erfüllt die [[24-kriterien|Entwurfskriterien]], hat eine Möblierung von mindestens 90 und ist vermessen, etwa nach [[schaechte|Schächten]] und [[flaecheneffizienz|Flächeneffizienz]]. Passt kein Grundriss genau, wird ein ähnlicher gespiegelt oder um ganze Rasterbänder gestreckt. Nichts wird überschrieben, das Archiv wächst nur.

![Quelle: Hub, Archive, "How it works"](../abbildungen/how/archive/02.png)

## Input und Output

| | |
|---|---|
| **Input** | Wohnungskontur (in der Archiv-App gezeichnet, im Studio aus dem Mix) oder Wertebereiche im Parallelplot |
| **Output** | passende Grundrisse, auch gespiegelt oder gestreckt, mit allen Kennwerten, bestmöbliert zuerst |

## So funktioniert es

1. Grundrisse stammen aus KI-Läufen mit fester Prüfung (24 Kriterien, Möbeltest).
2. Passstufen: gleiche Kontur mit gleichen Seitenarten und Eingangswand, oder nur gleiche Kontur. Gespiegelt in jeder Symmetrie der Kontur, höchstens 4.
3. Strecken: ganze 0,625-m-Bänder einfügen oder entfernen, nie durch Bad, WC, Küche, Tür oder freie Wand, höchstens 6 Zellen (3,75 m).
4. Speicher ist inhaltsadressiert und nur anhängend, nichts wird überschrieben.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Grundrisse | 1.762 auf 596 Konturen |
| Nach Typ | 1Z 224, 2Z 328, 3Z 468, 4Z 483, 5Z 259 |
| Fläche | 27 bis 146 m², Median 84 |
| Möblierung | 90 bis 100, Median 97 |
| Herkunft | 1.400 aus dem Refill-Batch, 350 per Skript repariert, 9 aus Studio-Jobs, 3 sonstige |

## Grenzen

- Kein Architekt hat die Grundrisse einzeln geprüft. Nur die 9 aus Studio-Jobs hat eine Person bestätigt.
- Ungleich verteilt: bis zu 29 Grundrisse je Kontur, 228 Konturen mit nur einem. Eine frei gezeichnete Kontur hat oft keinen Treffer.
- 1.762 ist der aktuelle Stand (App, README, Testdaten vom 09.12.2026). Kommentare und Tests des Studio-Servers nennen 1.711. Einschätzung: ein älterer Archivstand aus der Zeit von Handover H339.
