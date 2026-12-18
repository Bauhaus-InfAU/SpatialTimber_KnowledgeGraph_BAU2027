---
zustaendig: Iuliia
bestaetigt: ""
titel: Modell nicht immer gültig
gruppe: grenzen
gruppen: [grenzen]
ebene: 1
kurz: Der Layout Generator liefert nicht immer gültige Grundrisse. Code repariert vieles, manches bleibt ungültig.
quellen:
  - "ag:src/spatialtimber_apartments/evaluation/validity.py:123-133"
  - "hub:stc/src/stc/floorplan/generated_judge.py, generated_repair.py"
  - "wissen/05_Layout_Generator.md"
  - "hub:apps/layout/MODEL_CARD.md:129"
  - "ag:docs/evaluation.md:21-23"
  - "ag:docs/webapp.md:65,180"
  - "ag:docs/reproducibility.md:12,62-63"
  - "hub:apps/layout/web/src/how.tsx:198,249,263"
  - "hub:apps/layout/web/src/howExample.ts:1-4"
  - "hub:apps/studio/server/src/stc_studio/generator.py:64"
---

# Modell nicht immer gültig

Ein Diffusionsmodell malt Pixel, es kennt keine Regeln. Der [[layout-generator|Layout Generator]] trifft deshalb manchmal die Zimmerzahl nicht oder malt Räume ohne Zugang. Häufigster Fehler ist ein Schlafzimmer zu wenig. Dazu kommt, dass das Modell nur an knapp 2.000 Wohnungen aus [[swiss-dwellings|Swiss Dwellings]] gelernt hat. Deshalb wird jeder Entwurf danach geprüft, repariert und an den [[24-kriterien|Entwurfskriterien]] gemessen. Nur gültige Entwürfe kommen in Nutzung.

![Quelle: Hub, Layout Generator, "How it works"](../abbildungen/how/layout/21.png)

## Gültigkeit beim Modell ("Strict Validity v1.2")

| Klasse | Bedeutung |
|---|---|
| EXACT_VALID | Zimmerzahl, je 1 Wohnzimmer und Küche, ≥ 1 Bad, alles erreichbar, Räume im Rahmen der Trainingsdaten |
| COUNT_FALLBACK | bei 3 oder 4 gewünschten Schlafzimmern fehlen 1 bis 2, sonst gültig |
| INVALID | Rest |

## Beispiele

| Lauf | Ergebnis |
|---|---|
| AUTO50 (Engine-App) | 6 Versuche: 3 EXACT_VALID, 3 INVALID |
| FIXED4, gleiche Wohnung | 4 Versuche: 2 EXACT_VALID, 2 INVALID |
| "Deep" 8,13 × 13,75 m, 4 Zimmer (Hub-App) | 8 Entwürfe, richtige Zimmerzahl: 1 roh, 3 nach Bearbeitung |
| Studio-Test, 20 Wohnungen, je 5 Versuche | 19 mit richtiger Zimmerzahl, 7 regelkonform |

## Grenzen

- Für das finale Modell gibt es keine Gültigkeitsrate, der Test ist versiegelt. Das eCAADe-Paper nennt für ein früheres Modell an einer Wohnung 51 % gültig, mit Reward-Adaptern 80 %.
- Stützpunkte kommen im Training aus echten Raumgrenzen, in der Anwendung aus dem Gebäude oder von Hand.
- Einschätzung: Die Beispiele sind Einzelläufe und keine Statistik.
