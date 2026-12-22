---
zustaendig: Patrick
bestaetigt: ""
titel: Structure Check
gruppe: werkzeuge
gruppen: [werkzeuge]
ebene: 1
kurz: Eigene App zum Ausprobieren des Surrogates: Wände zeichnen und sofort sehen, wie stark jede Wand und Decke ausgenutzt ist. Schlägt Wände vor, die am meisten helfen.
quellen:
  - "hub:apps/structure/server/check.py"
  - "wissen/07_Structure_Check.md"
  - "hub:apps/structure/server/check.py:5-12 (Format, Fassade optional), 22-23 (400 Kandidaten, 24 exakt), 75-76 (1 bis 5 Geschosse), 115-121 (Kennzahlen)"
  - "hub:apps/structure/INTERFACE.md:106 (~90 ms)"
  - "hub:ui/src/planLoad.tsx:1-30 (Farbrampe Hafer bis Ton bei 0,95, über 1,0 schraffiert)"
  - "hub:apps/structure/web/src/App.tsx:55-56 (Fassade aus, 15.12.2026), 117,136,140 (Schwelle 100 %, bis 40 Runden)"
  - "hub:apps/structure/web/src/howData.ts:11 und hub:apps/structure/mock/data2.py:19-28 (Beispiel A40-3S, mit Fassade)"
  - "hub:stc/src/stc/structure/vendor/stbridge/evaluate.py:288-291,321-333 (Auflagerzellen)"
---

# Structure Check

Wer Wände setzt, will sofort sehen, was das für das Tragwerk bedeutet, und am besten auch, welche Wand am meisten hilft. Der Structure Check macht den [[structure-surrogate|Structure Surrogate]] dafür bedienbar: Jede Änderung am Gebäude geht an das Modell, die Antwort kommt in wenigen Millisekunden als farbige Ausnutzungskarte. Hauptwert ist die [[ausnutzung-p99|Ausnutzung p99]]. Der Reiter "Ask the model" nutzt die [[gradientensuche|Gradientensuche]] und schlägt Wände zum Hinzufügen oder Herausnehmen vor.

![Quelle: Hub, Structure Check, "How it works"](../abbildungen/how/structure/14.png)

## Input und Output

| | |
|---|---|
| **Input** | Umriss, 1 bis 5 Geschosse, Auflager, Kerne, gezeichnete Innenwände, Schalter Fassadenwände |
| **Output** | Ausnutzung je Element, max, p99, Mittel, überlastete Pixel, Wandmeter über 1,0, Verformung relativ |

## So funktioniert es

1. Jede Änderung schickt das Gebäude an das Modell, Antwort in ~90 ms (Modell allein ~5 ms).
2. Farbe: Hafer (0) bis Ton (0,95), bis 1,0 Ton, darüber Ton mit dunkler Schraffur.
3. "Ask the model": Kandidaten von Wand zu Wand, mindestens 2,5 m lang und 2,5 m Abstand zu parallelen Wänden und Rand. Die 400 besten nach Gradient bleiben, die besten 24 werden exakt nachgerechnet. Das gilt fürs Hinzufügen und fürs Herausnehmen.
4. "Keep adding" wiederholt das bis zur Schwelle (Standard 100 %, einstellbar 70 bis 150 %), höchstens 40 Runden.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Beispiel 40 × 13,75 m, 3 Geschosse, 2 Kerne, 18 Auflager | p99 277 % → 104 % mit 4 Wänden (gerechnet mit Fassadenwänden) |
| Startzustand seit 15.12.2026 | ohne Fassadenwände, mit einigen Innenwänden; Gebäude steht auf Kernen und Wänden, Auflager bleiben am Umriss |

## Grenzen

- Verformung in cm, in der App bisher nur relativ angezeigt.
- Deckenzellen direkt am Auflager zählen nicht in die Kennzahlen.
