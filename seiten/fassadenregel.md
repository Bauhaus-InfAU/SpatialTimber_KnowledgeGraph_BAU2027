---
zustaendig: Martin
bestaetigt: ""
titel: Fassadenregel
gruppe: regeln
gruppen: [regeln]
ebene: 1
kurz: Jeder Raum, der ein Fenster braucht, muss 2,5 m gerade Fassade bekommen. Seit diese Regel im Mix steckt, sind fast alle Optionen möblierbar.
quellen:
  - "mix: Commit 24.11.2026, Martin Bielik"
  - "wissen/03_Apartment_Mix.md"
  - "mix:apartment-mix-app/src/frontage.ts:28-38, 58-61, 79, 221-223"
  - "mix:apartment-mix-app/src/catalog.ts:343-352, 559, 768-772"
  - "mix:apartment-mix-app/docs/2026-11-24-update.md:7, 18-21, 31-46, 60-71, 89"
  - "hub:apps/mix/web/src/how.tsx:215"
---

# Fassadenregel

Beim Schneiden der Wohnungen entstanden anfangs tiefe Wohnungen mit zu wenig Fassade. Ihnen fehlte [[tageslicht|Tageslicht]], und sie ließen sich nicht möblieren, siehe [[moeblierungsscore|Möblierungsscore]]. Die Fassadenregel verhindert das schon im [[apartment-mix|Apartment Mix]]: Jeder Raum mit Fenster braucht ein gerades Fassadenstück von 2,5 m. Wohnungen, die das nicht schaffen, kosten so viele Strafpunkte wie eine fehlende Wohnung. Gebäude mit Verstoß fallen weg, solange es bessere gibt.

![Quelle: Hub, Apartment Mix, "How it works"](../abbildungen/how/mix/13.png)

## Regel

- Fensterräume = Zimmerzahl des Typs (3-Zimmer: 3).
- Jeder Fensterraum braucht 2,5 m gerade Fassade (4 Raster). Am offenen Ende eines Abschnitts reicht das Fenster, 1,25 m.
- Hat die Wohnung nur einen geraden Abschnitt, muss sie auch mit 1 Raster weniger bestehen. Beispiel 3-Zimmer: 13 Raster, 8,125 m.
- Schmale 1-Zimmer-Wohnung (Fassade unter 4,375 m): mindestens 8,75 m tief.
- Verstoß kostet in der Engine +50 Strafpunkte je Wohnung, so viel wie eine fehlende Wohnung.
- Gebäude mit Fassadenverstoß fallen weg, solange es bessere gibt. Diese Prüfung kommt vor der Stützenprüfung.
- Beim Schneiden schätzen beide Verfahren die Fassade. Das Urteil am Ende ist exakt.

## Wirkung (zusammen mit dem Mittelflur)

| Gebäudetiefe | vorher sauber | nachher sauber |
|---|---|---|
| 13,75 m | 62,7 % | 100 % |
| 15 m | 87,6 % | 100 % |
| 16,25 m | 6,0 % (also ~94 % mit Mängeln) | 100 % |

Test: 72 Aufbauten (3 Gebäude × 6 Tiefen × 4 Mixe). "Sauber" heißt: keine Wohnung fällt durch eine geometrische Prüfung. Möbliert wurde dafür nicht.

## Herkunft

Eingeführt am 24.11.2026 im Composer-Projekt von Martin Bielik, mit einem KI-Coding-Agenten, zusammen mit dem Mittelflur. Abschaltbar mit FACADE_RULE = false.
