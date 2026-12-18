---
zustaendig: Luyang
bestaetigt: ""
titel: Ohne Architektenprüfung
gruppe: grenzen
gruppen: [grenzen]
ebene: 1
kurz: Die 1.762 Archivgrundrisse erfüllen alle Regeln, aber kein Architekt hat sie einzeln angesehen. Geprüft ist Regelkonformität, nicht Qualität.
quellen:
  - "wissen/04_Archiv_und_Planregeln.md, 11_Offene_Punkte.md"
  - "hub:apps/archive/web/src/how.tsx:163"
  - "hub:apps/archive/web/src/how.tsx:208"
  - "hub:apps/archive/web/src/how.tsx:250-252"
  - "hub:stc/floorplan-designer/design/criteria.md:73"
  - "hub:stc/floorplan-designer/design/goals.md:7-8"
  - "hub:stc/floorplan-designer/design/measures.md:3"
  - "hub:stc/tools/refill/batch.py:35-36"
  - "hub:stc/src/stc/floorplan/runfolder.py:162-166"
---

# Ohne Architektenprüfung

Tausende Grundrisse einzeln von Architekten prüfen zu lassen, ist im Projekt nicht leistbar. Der [[ki-entwurf|KI-Grundrissentwurf]] füllt das [[archiv|Archiv]] deshalb automatisch, und gesichert ist nur, was sich messen lässt: die [[24-kriterien|Entwurfskriterien]] und die Möblierung. Gestalterische Qualität wie Raumfolge, Blickbeziehungen und Wohngefühl deckt kein Kriterium ab. Das ist eine bewusste Grenze, die man im Gespräch offen sagen sollte.

![Quelle: Deck v35](../abbildungen/deck/08_we_cant_design_it.png)

## Was geprüft ist

- alle 24 aktiven Kriterien, darunter voller Möbelsatz in jedem Raum außer Flur und Gesamtscore ≥ 90
- bei Alternativen: Unterschied zu vorhandenen Entwürfen > 15 %

## Was nicht geprüft ist

- Einschätzung: Raumfolge, Blickbeziehungen, Wohnqualität deckt kein Kriterium ab.
- 7 beschriebene, aber nicht aktive Kriterien
- ob Tageslicht und Flurfläche gut genug sind (Ziele, keine Pflicht); Schächte sind nur ein Kennwert
- keine Bauordnungsprüfung: Kriterien und Kennwerte sind die des Projekts
- im Refill-Batch auch kein zweiter KI-Prüfer (`--no-review`)

## Ausnahme

9 Grundrisse kamen über Studio-Jobs ins Archiv. Eine Person hat sie im Studio bestätigt.

## Antwort für das Gespräch

"Jeder Grundriss besteht die Regeln. Welcher davon gut ist, entscheidet weiterhin der Architekt."
