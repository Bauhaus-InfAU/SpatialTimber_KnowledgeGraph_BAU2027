---
zustaendig: Martin
bestaetigt: ""
titel: Lizenzen
gruppe: projekt
gruppen: [projekt]
ebene: 1
kurz: Hub-Code und beide Modelle sind Apache-2.0. Furnisher MIT. Für die Mix-Engine und die Swiss-Dwellings-Teilmenge gibt es keine Lizenz.
quellen:
  - "wissen/10_Herkunft_Personen_Papers.md"
  - "hub:engines/*/manifest.json"
  - "hub:NOTICE:4-10; hub:LICENSE:1-3"
  - "hub:stc/README.md:64-68; hub:stc/src/stc/structure/VENDOR.md:6"
  - "hub:apps/layout/MODEL_CARD.md:2,36-37,102,141-143; hub:apps/structure/MODEL_CARD.md:169"
  - "furn:LICENSE:1-3; hub:engines/furnisher/manifest.json:38; hub:engines/furnisher-d9d6a25/manifest.json:39"
  - "hub:engines/apartment-mix/manifest.json:4"
  - "hub:apps/studio/server/src/stc_studio/ground.py:15-16; hub:apps/studio/server/src/stc_studio/site.py:241"
---

# Lizenzen

Wer das Tool nachnutzen will, fragt zuerst, was erlaubt ist. Der größte Teil ist offen nutzbar, Code und Gewichte meist unter Apache-2.0. Zwei Lücken bleiben: Die Trainingsdaten aus [[swiss-dwellings|Swiss Dwellings]] haben keine angegebene Lizenz, und der Code des [[layout-generator|Layout Generator]] steht wegen übernommener Teile unter GPL-3.0. Was das für die [[verfuegbarkeit|Verfügbarkeit]] heißt, steht dort.

> **Abbildung (eine):** Tabelle als Ampel: grün offen, gelb mit Auflagen, grau ohne Angabe.

## Übersicht

| Teil | Lizenz |
|---|---|
| Hub-Code (apps, stc, ui, setup, docs) | Apache-2.0, außer stc/structure/vendor |
| Strukturcode in stc/structure/vendor | keine Lizenzdatei, mit Zustimmung des Autors veröffentlicht |
| Layout-Engine | GPL-3.0 (wegen UniCombine-Code), iCCDM-Encoder MIT |
| Layout-Gewichte | Apache-2.0 (Entscheidung Projektleitung 15.12.2026) |
| Surrogate-Gewichte | Apache-2.0 |
| Basismodell FLUX.1-schnell, Training-Adapter | Apache-2.0 (eigene Modellkarten) |
| Furnisher | MIT seit 15.12.2026; gepinnte Stände mit Zustimmung der Autoren |
| Mix-Engine | keine Lizenz, mit Zustimmung der Autorin veröffentlicht |
| Swiss-Dwellings-Teilmenge | keine Lizenz angegeben, nicht veröffentlicht |
| Berlin-Daten | dl-de/zero-2.0; OSM ODbL |
| Logos der Geldgeber und Universitäten | nicht zur Weiternutzung lizenziert |

## Offen

- Ob Apache-2.0-Gewichte aus GPL-Code und lizenzlosen Daten so haltbar sind, ist nicht geprüft. Das ist eine Frage für die Rechtsabteilung, nicht für das Tool.
- Die gepinnten Furnisher-Stände im Demonstrator stammen von vor der MIT-Lizenz.
