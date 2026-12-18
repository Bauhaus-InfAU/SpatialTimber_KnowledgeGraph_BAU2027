---
zustaendig: Martin
bestaetigt: ""
titel: Design Studio
gruppe: werkzeuge
gruppen: [werkzeuge]
ebene: 1
kurz: Die zentrale App: führt vom Berliner Dach über Mix und Grundrisse bis zu den tragenden Wänden in einem Lauf. Ein KI-Chat hilft beim Entwerfen.
quellen:
  - "hub:apps/studio/"
  - "wissen/08_Studio_Ablauf.md"
  - "wissen/09_Studio_KI_Funktionen.md"
  - "hub:apps/studio/README.md:3-7"
  - "hub:apps/studio/web/src/how.tsx:67-74"
  - "hub:apps/studio/web/src/how.tsx:86-93"
  - "hub:apps/studio/web/src/how.tsx:154"
  - "hub:apps/studio/web/src/how.tsx:199-210"
  - "hub:apps/studio/web/src/how.tsx:234-238"
  - "hub:apps/studio/web/src/studio/pipeline.ts:509-511"
  - "hub:apps/studio/server/src/stc_studio/pipeline.py:81-87"
  - "hub:apps/studio/server/src/stc_studio/fill.py:24-31"
  - "hub:apps/studio/server/src/stc_studio/fill.py:94"
  - "hub:apps/studio/server/src/stc_studio/archive_add.py:3"
  - "hub:apps/studio/server/src/stc_studio/jobfolder.py:376-382"
---

# Design Studio

Die einzelnen Werkzeuge lösen jeweils einen Teil der Aufgabe, ein Entwurf braucht aber alle zusammen in der richtigen Reihenfolge. Das Design Studio verbindet sie: Man wählt Standort und Gebäude, dann rechnet ein Lauf drei Schritte, nämlich Geschosse aufteilen, Grundrisse aus dem [[archiv|Archiv]] füllen und mit der [[gradientensuche|Gradientensuche]] tragende Wände bestimmen. Das Studio trainiert selbst nichts. Ein Chat mit einem KI-Orchestrator schlägt zusätzliche Jobs vor, etwa neue Grundrisse per [[ki-entwurf|KI-Grundrissentwurf]]. Jeder Job wird vom Menschen bestätigt.

![Quelle: Deck v35](../abbildungen/deck/demonstrator_poster.jpg)

## Input und Output

| | |
|---|---|
| **Input** | Standort, Geschosse, Mix, Gewichte, Toleranz |
| **Output** | Projektordner mit Aufteilung, Grundrisswahl, Wandausdünnung, Kennwerten |

## So funktioniert es

1. **Floor:** Mix-Engine im Browser, bis zu 100 Gebäudeoptionen. Gewichtet 60 % möblierbar, 25 % Form, 15 % Struktur. Die beste gewinnt.
2. **Apartments:** Grundrisse aus dem [[archiv|Archiv]] (1.762 geprüfte) einsetzen, prüfen, höchstens 12 regelkonforme je Wohnung. Gewählt wird nach Stabilität und Schächten, je 50 %. Seit 16.12.2026 bekommt jede Wohnung bis zu 3 Optionen (A in Nutzung, B und C zur Wahl).
3. **Walls:** [[gradientensuche|Gradientensuche]] entfernt Innenwände, die nicht tragen müssen. Toleranz 5 %.
4. **Chat:** Ein Claude-Orchestrator schlägt Jobs vor, etwa neue Grundrisse per [[ki-entwurf|KI-Grundrissentwurf]]. Der Architekt bestätigt jeden Job.

## Ergebnis

| Schritt | Zeit (gemessen, Modell geladen) |
|---|---|
| Floor | 40 bis 80 s |
| Apartments | 21 bis 64 s |
| Walls | 2 bis 7 s |

## Grenzen

- Chat, Brief- und Research-Jobs brauchen Internet. Einschätzung: Auch Entwurfsjobs, denn sie laufen über Claude Code oder Codex.
- Ins Archiv kommt ein Grundriss nur per Klick des Architekten.
- Nur Riegel oder L, höchstens 5 Geschosse, Geschosshöhe fest 2,8 m. Kein Tragwerksnachweis.
