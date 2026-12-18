---
zustaendig: Iuliia
bestaetigt: ""
titel: Optionsbewertung
gruppe: kennwerte
gruppen: [kennwerte]
ebene: 1
kurz: Jede Mix-Option bekommt einen Wert aus drei Teilen: 60 % möblierbar, 25 % Form, 15 % Tragwerk.
quellen:
  - "hub:stc/src/stc/floorplan/option_scores.py"
  - "wissen/03_Apartment_Mix.md"
  - "hub:stc/src/stc/floorplan/option_scores.py:15-23"
  - "hub:stc/src/stc/floorplan/option_scores.py:37-38"
  - "hub:stc/src/stc/floorplan/option_scores.py:544-576"
  - "hub:stc/src/stc/floorplan/option_scores.py:602-621"
  - "hub:apps/studio/server/src/stc_studio/ranking.py:9-28"
  - "hub:stc/src/stc/structure/options.py:47-61"
  - "hub:apps/studio/web/src/studio/perfPanel.ts:45-54"
  - "hub:apps/studio/web/src/studio/pipeline.ts:52"
  - "hub:apps/studio/web/src/studio/pipeline.ts:199-202"
---

# Optionsbewertung

Der [[apartment-mix|Apartment Mix]] liefert bis zu 100 gültige Optionen, und niemand will sie alle anschauen. Es braucht eine Rangfolge, die sagt, welche Aufteilung am meisten verspricht. Die Optionsbewertung fasst drei Fragen zu einer Zahl zusammen: Gibt es für jede Wohnung einen Archiv-Grundriss mit gutem [[moeblierungsscore|Möblierungsscore]] (60 %)? Sind die Wohnungen gut geformt (25 %)? Wie trägt das Gebäude, gemessen an der [[ausnutzung-p99|Ausnutzung p99]] (15 %)? Das Studio nimmt die beste Option automatisch.

![Quelle: Hub, Apartment Mix, "How it works"](../abbildungen/how/mix/22.png)

## Formel

**Gesamt = 0,6 furnishable + 0,25 shape + 0,15 structure** (über vorhandene Werte renormiert)

| Teil | Berechnung |
|---|---|
| furnishable | (ja + ½ vielleicht) / Wohnungen. "ja" = ein regelkonformer Archiv-Grundriss passt genau, auch gespiegelt; "vielleicht" = nur gleiche Kontur und Typ |
| shape | Mittel aus Kompaktheit, Ecken (4 / Ecken), Fassade, Tiefe |
| structure | Mittel aus min(1, 1/Spitze) und min(1, 1/p99) der Ausnutzung auf den Wohnungsgrenzen |
| Mix-Treffer | 100 − ½ Σ Abweichung in Prozentpunkten, nur im Performance-Panel angezeigt |

## Reihenfolge

Optionen, die eine gesperrte Wohnung zerschneiden oder eine unmögliche Wohnung enthalten, kommen zuletzt. Sonst entscheidet der Gesamtwert, bei Gleichstand die Strafpunkte der Mix-App.

## Im Studio

- Gewichte einstellbar, Standard 60 / 25 / 15, "program" 0.
- Zusatzkriterien wählbar: Fassade, zweiseitig, Erschließung.
- Die Mix-App selbst rechnet ohne structure.
