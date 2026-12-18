---
zustaendig: Patrick
bestaetigt: ""
titel: Personen
gruppe: projekt
gruppen: [projekt]
ebene: 1
kurz: Wer welchen Teil gebaut hat, laut den Repositories.
quellen:
  - "wissen/10_Herkunft_Personen_Papers.md"
  - "hub:CLAUDE.md"
  - "hub:ui/src/project.ts:20-21 (alle Genannten haben zugestimmt), :32-53 (Team), :74-76 (Koordination, Betreuung), :89-96 (Leads), :104-109 (Beiträge, Formular A der Projektleitung, 15.12.2026)"
  - "hub:engines/apartment-mix/manifest.json:3; hub:engines/apartment-mix/apartment-mix-app/docs/2026-11-24-update.md:7,90"
  - "hub:engines/furnisher/manifest.json:33-37; git log furn (Autoren je Ordner)"
  - "hub:apps/structure/MODEL_CARD.md:165; hub:stc/src/stc/structure/VENDOR.md:3"
  - "hub:CLAUDE.md:16; hub:ui/src/links.ts:3; git log hub (270 Commits, alle Martin Bielik)"
---

# Personen

Das Tool ist aus mehreren Teilen zusammengesetzt, die unterschiedliche Personen der beiden Partner gebaut haben, siehe [[partner-foerderung|Partner und Förderung]]. Diese Seite ordnet die Teile den Beteiligten zu, damit man im Gespräch weiß, wer zu welchem Teil Auskunft geben kann. Die Methoden sind in [[papers|Papers]] beschrieben. Die Freigaben einzelner Autoren stehen unter [[lizenzen|Lizenzen]].

> **Abbildung (eine):** Pipeline mit Namen an den Schritten.

## Zuordnung laut Repos

| Teil | Personen |
|---|---|
| Apartment-Mix-Engine | Iuliia Osintseva (Lead); Fassadenregel und Mittelflur: Martin Bielik |
| Furnisher | Iuliia Osintseva (Lead: Kern, Bibliothek, CLI, Benchmark); Martin Bielik (Ersatzteile, gemeinsame Logik, App-Schnittstelle) |
| Structure Surrogate | Patrick Schäferling, TU Dresden (Lead, Training); Martin Bielik (Prototyp, Oberfläche) |
| Layout Generator | Luyang Zhang (Lead, Konzept, Entwicklung); Martin Bielik (Konzept, Prototyp, Oberfläche) |
| Hub, Studio, Archiv | Martin Bielik (Lead; alle Hub-Commits); Projektleitung genehmigt Änderungen an main |

## Leitung

- Projektkoordination: Patrick Schäferling. Koordination des Repos (Hub): Martin Bielik.
- Betreuung: Prof. Matthias Beckh (TU Dresden), Prof. Reinhard König (Weimar). Sie gelten als Betreuung, nicht als Autoren.

## Offen

- In den Apps stehen Namen nur im About-Panel. Alle Genannten haben laut Repo zugestimmt.
