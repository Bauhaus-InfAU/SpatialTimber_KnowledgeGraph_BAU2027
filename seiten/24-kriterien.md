---
zustaendig: Luyang
bestaetigt: ""
titel: Entwurfskriterien
gruppe: regeln
gruppen: [regeln]
ebene: 1
kurz: Die Regeln, die jeder Grundriss im Archiv erfüllen muss: Raumgrößen, Fenster, Türen, Erreichbarkeit und Möblierung ab 90.
quellen:
  - "hub:stc/floorplan-designer/design/criteria.md"
  - "hub:stc/src/stc/data/rulesets/rules.json"
  - "wissen/04_Archiv_und_Planregeln.md"
  - "hub:stc/floorplan-designer/design/criteria.md:3"
  - "hub:stc/floorplan-designer/design/criteria.md:11-21"
  - "hub:stc/floorplan-designer/design/criteria.md:25-73"
  - "hub:apps/archive/web/src/how.tsx:76"
  - "hub:apps/archive/web/src/how.tsx:252"
---

# Entwurfskriterien

Ob ein automatisch erzeugter Grundriss brauchbar ist, muss ohne Architekten entschieden werden können. Dafür gibt es 24 aktive Entwurfskriterien, die jeder Grundriss bestehen muss: Programm, Größe und Form der Räume, Licht, Küche, Wege, Türen und Möbel. Fenster und [[tageslicht|Tageslicht]] stecken in Kriterium 11, das letzte ist der [[moeblierungsscore|Möblierungsscore]] von mindestens 90. Der [[ki-entwurf|KI-Grundrissentwurf]] muss sie alle bestehen, bevor ein Grundriss ins Archiv kommt.

![Quelle: Hub, Design Studio, "How it works"](../abbildungen/how/studio/03.png)

## Die Kriterien in Gruppen

| Gruppe | Kriterien |
|---|---|
| Programm | 1 genau eine Küche, Raumprogramm |
| Größe und Form | 2 Mindestfläche, 3 Mindestbreite, 4 Schlafzimmer größter Schlafraum, 7 Raum aus einem Stück, 8 keine Löcher, 9 höchstens 8 Ecken, 10 Seitenverhältnis ≤ 2,5 |
| Loggia | 5 an der Fassade, 6 vom Wohnzimmer |
| Licht | 11 ≥ 1,25 m Außenwand je Aufenthaltsraum, 17 kein Flur an der Fassade |
| Küche | 12 offene Küche mit ≥ 2,5 m Öffnung, 13 Küche nur vom Wohnraum erreichbar ist offen |
| Wege | 14 erreichbar nur über Flur, Wohnzimmer oder Studio, 15 Eingang in Verteiler, 16 ab 2 Zimmern in den Flur, 18 Schlafräume vom Flur, 23 Durchgang ≥ 1,1 m |
| Türen | 19 Eingang 1,25 m, 20 Innentüren 1,25 m, 21 Öffnungen ≥ 1,25 m, 22 private Räume geschlossen |
| Möbel | 24 voller Möbelsatz in jedem Raum außer Flur, Gesamtscore ≥ 90 |

## Beispielmaße (lichte Maße)

| Raum | Fläche min | Breite min |
|---|---|---|
| Wohnzimmer | 14,68 m² | 2,35 m |
| Schlafzimmer | 9,04 m² | 2,35 m |
| Bad | 3,42 m² | 1,725 m |

## Grenzen

- 7 weitere Kriterien sind beschrieben, aber nicht aktiv (z. B. max. Flurbreite 1,725 m).
- Abstellraum ist nicht erlaubt.
- Projektregeln, keine Bauordnungsprüfung. Ein Projekt schaltet Zeilen per Häkchen an oder ändert die fett gedruckten Zahlen.
