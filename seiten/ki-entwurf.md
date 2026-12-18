---
zustaendig: Martin
bestaetigt: ""
titel: KI-Grundrissentwurf
gruppe: ki
gruppen: [ki]
ebene: 1
kurz: Sprachmodelle (vor allem Claude Opus) zeichnen Grundrisse als Buchstabenraster und prüfen sie selbst gegen die Regeln. So entstand das Archiv.
quellen:
  - "hub:stc/floorplan-designer/protocol.md"
  - "hub:stc/src/stc/floorplan/agents.json, runfolder.py"
  - "hub:stc/tools/refill/batch.py"
  - "wissen/04_Archiv_und_Planregeln.md"
  - "hub:stc/floorplan-designer/protocol.md:40-61"
  - "hub:stc/floorplan-designer/protocol.md:85-97"
  - "hub:stc/src/stc/floorplan/agents.json:5-28"
  - "hub:stc/src/stc/floorplan/agents.json:29-42"
  - "hub:stc/src/stc/floorplan/cli.py:525"
  - "hub:stc/src/stc/floorplan/runfolder.py:163-166"
  - "hub:stc/src/stc/floorplan/runfolder.py:188"
  - "hub:stc/tools/refill/batch.py:35-36"
  - "hub:apps/archive/web/src/how.tsx:111-115"
  - "hub:apps/archive/web/src/how.tsx:149-156"
  - "hub:apps/archive/web/src/how.tsx:166"
---

# KI-Grundrissentwurf

Das Archiv braucht tausende Grundrisse, die alle Regeln erfüllen. Ein Bildmodell malt Pixel und verfehlt Regeln oft. Ein Sprachmodell mit Werkzeugen kann dagegen zeichnen, prüfen und verbessern wie ein Entwerfer. So entstanden die Grundrisse im [[archiv|Archiv]]: Das Modell bekommt einen Auftrag mit Kontur und Seitenarten, zeichnet auf dem Raster, prüft gegen die [[24-kriterien|Entwurfskriterien]] und den Möbeltest und verbessert, bis alles besteht. Importiert wird nur, was besteht.

![Quelle: Hub, Archive, "How it works"](../abbildungen/how/archive/04.png)

## Input und Output

| | |
|---|---|
| **Input** | Auftrag: Kontur als Textraster, Seitenarten (Fassade, Kern, Flur, Nachbar), Eingangswand, Typ, ggf. vorhandene Entwürfe |
| **Output** | Grundriss als Raster mit einem Zeichen je Raum, plus Türen, Öffnungen, freie Wände, kurzes Konzept |

## So funktioniert es

1. Claude Code (headless) oder Codex CLI arbeitet allein in einem eigenen Ordner. Bei Claude Code sind Websuche und Webabruf gesperrt.
2. Werkzeuge nur: board, check, measure, picture, cells, report.
3. Höchstens 5 verschiedene Zeichnungen prüfen. Regel im Prompt: keine Anforderung lockern oder erfinden.
4. Alternativen müssen sich zu mehr als 15 % von vorhandenen unterscheiden und einer anderen Ordnungsidee folgen.
5. Möblierungstest, dann Import nur bei bestandenen Regeln.

## Ergebnis

| Kennwert | Wert |
|---|---|
| Läufe 23.11. bis 08.12.2026 | 1.403, Median 1,9 min, ~202.000 Tokens |
| Gesamt | 58 h, 774 US$ erfasste Kosten |
| Nach Modell | Claude Opus 1.447, gpt-6-astra 229, Claude Fable 5.1 78, andere 8 |

## Grenzen

- [[ohne-architekt|Ohne Architektenprüfung]]: Die Regeln sind geprüft, die Qualität nicht.
- Im Refill-Batch lief kein zweiter KI-Prüfer mit (`--no-review`).
- Ob Codex ohne Web lief, ist im Repo nicht festgelegt (nicht belegt).
