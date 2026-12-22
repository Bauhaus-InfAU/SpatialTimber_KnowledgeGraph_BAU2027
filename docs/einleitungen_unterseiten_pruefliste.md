# Einleitungen der Unterseiten: Prüfliste (18.12.2026)

Alle damals 163 Unterseiten hatten eine neue Einleitung (erst Problem, dann Lösung, keine Namen). Geschrieben von 5 Agenten nach `einleitung_auftrag.md`. Sicherung vorher: `kg-pilotseiten_vor_einleitung_2026-12-18/details/`.

## Änderungen seit dem 18.12.2026
Entfernt am 22.12.2026: Unterseiten Personen 01 bis 03, Kein Nachweis "Antwort für das Gespräch", Structure Check "Anzeige und Farben" und "Startzustand ohne Fassade", Structure Surrogate "Dach in der richtigen Lage". Die übrigen Unterseiten dieser Themen sind nachnummeriert (Nummer = Position in `skripte/nodes.py`). Nummern unten beziehen sich auf den neuen Stand.

## 1. Begründungen ohne Beleg
Etwa 140 Problem-Sätze sind plausible Begründungen, die so in keiner Quelle stehen (Beispiel: "Alle denkbaren Wände einzeln durchzurechnen wäre zu langsam"). Fast jede Unterseite hat einen. Prüfen sollten das die Zuständigen beim Bestätigen (`bestaetigt:`).

## 2. Widersprüche, die die Agenten gefunden haben
- **Optionen 100 oder 125:** wohnungsmix/02 sagt bis 100 Optionen und zugleich "125 Optionen brauchen 25 bis 30 s". `scoring_live.py` nennt 125, `how.tsx` "keeps up to 100".
- **Beispiel 21 oder 17 Wohnungen:** wohnungsmix/01 nennt 21 (Mix data.json), Studio how.tsx misst 17. Vermutlich zwei Beispiele.
- **FE-Rechnungen 4.111 oder ca. 5.000:** Die Themenseite FE-Trainingslayouts nennt ca. 5.000, fe-trainingslayouts/04 jetzt 4.111 → 205.550 (passt zu 184.550 + 21.000), mit "ungeklärt".
- **Verformung:** Einleitung structure-surrogate/04 (Ausgabe) sagt cm (deine Entscheidung). Code schreibt mm, die Modellkarte nennt die Einheit ungeklärt.
- **Eingabelagen 16, 17 oder 20:** ausnutzung-p99 zählt 16 Karten, groesse-form 17 Eingabelagen, ein-aufbau/02 20 Eingangskanäle (17 + 2 GPS + Nähe).
- **fe-trainingslayouts/03:** Startzustand "ohne Fassadenwände", der Test darunter rechnet "nur mit Fassade und Kernen".
- **Archiv 1.762 oder 1.711:** Die Themenseite Archiv nennt den Widerspruch selbst.
- **Dubletten:** gebaeude/01 ≈ kerne-stuetzen/01 (Kerntypen), gebaeude/02 ≈ kerne-stuetzen/03 (Stützen).

## 3. Weggefallene Aussagen
- gradientensuche/03: Kandidaten sind nur Innenwände der Grundrisse, nie Wohnungsgrenzen, Flur-, Kern- oder Fassadenwände.
- gradientensuche/02: Das Design Studio fügt keine Wände hinzu.
Beides stand nur im alten ersten Absatz. Bei Bedarf in einen Abschnitt übernehmen.

## 4. Namen außerhalb der Einleitung
Im Text darunter stehen weiter Namen: apartment-mix/03, apartment-mix/08, furnisher/03, furnisher/06, structure-check/02, structure-surrogate/01, fassadenregel/01. Dazu `zustaendig:` und Quellen im Front Matter (gewollt).
