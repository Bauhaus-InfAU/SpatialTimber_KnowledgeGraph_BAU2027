---
zustaendig: Patrick
bestaetigt: ""
titel: Papers
gruppe: projekt
gruppen: [projekt]
ebene: 1
kurz: Drei Veröffentlichungen: die Layout-Methode (eCAADe 2026), die Gesamtpipeline (CAADRIA 2027) und ein Beitrag zur CAAD Futures 2025.
quellen:
  - "wissen/10_Herkunft_Personen_Papers.md"
  - "hub:ui/src/links.ts:27-29 (alle Projekt-Papers, Status)"
  - "hub:apps/layout/MODEL_CARD.md:147-148; hub:apps/structure/MODEL_CARD.md:173"
  - "hub:apps/layout/web/src/how.tsx:198 (früherer Datensatz, Reward-Adapter)"
  - "hub:apps/layout/web/src/links.ts:16-18 (arXiv-Referenzen)"
  - "hub:stc/deps.lock.json:2; hub:stc/src/stc/config.py:19 (Code aus dem CAADRIA-Ordner)"
---

# Papers

Ergebnisse aus Forschungsprojekten gelten erst, wenn sie begutachtet veröffentlicht sind. Die Methode hinter dem [[layout-generator|Layout Generator]] ist auf der eCAADe 2026 erschienen, die ganze Pipeline auf der CAADRIA 2027 angenommen. Ein drittes Paper zur Verbesserung KI-generierter Grundrisse ist bei der CAAD Futures 2025 im Druck. Wer beteiligt war, steht unter [[personen|Personen]], die Förderung unter [[partner-foerderung|Partner und Förderung]].

> **Abbildung (eine):** Titelseiten beider Papers.

## Veröffentlichungen

| Titel | Ort | Stand |
|---|---|---|
| Modular Cross-scale Residential Layout Generation with Performance-aware Control | eCAADe 2026 | doi 10.52842/conf.ecaade.2026.1.261 |
| Rooftop Chess: Automated Design of Mixed Housing Vertical Extensions | CAADRIA 2027 | angenommen, noch ohne DOI |
| Bridging the Gap: Enhancing AI-Generated Floor Plans with Multi-Modal Data Integration | CAAD Futures 2025 | im Druck, Springer CCIS 2941 |

Autorenlisten der Papers stehen nicht im Repo.

## Unterschied Paper und Demonstrator

- Das eCAADe-Paper nutzte einen früheren Datensatz (1.768 aus 18.510 Wohnungen) und Reward-Adapter für "performance-aware control".
- Die Unterlagen des finalen Modells (1.987 Wohnungen) nennen keine Reward-Adapter.
- Teile des Studio-Codes stammen aus dem Experimentordner des CAADRIA-Papers.

## Referenzen der Layout-Engine

UniCombine (arXiv 2503.09277), AttriCtrl (arXiv 2508.02151), iCCDM (arXiv 2602.02114).
