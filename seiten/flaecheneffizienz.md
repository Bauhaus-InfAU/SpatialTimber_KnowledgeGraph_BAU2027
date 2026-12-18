---
zustaendig: Luyang
bestaetigt: ""
titel: Flächeneffizienz
gruppe: kennwerte
gruppen: [kennwerte]
ebene: 1
kurz: Wie viel der Wohnfläche ist nicht Flur? Effizienz = 1 − Flurfläche / Nettofläche, Ziel Flur ≤ 15 %.
quellen:
  - "hub:stc/floorplan-designer/design/measures.md"
  - "wissen/04_Archiv_und_Planregeln.md"
  - "hub:stc/floorplan-designer/design/measures.md:23"
  - "hub:stc/floorplan-designer/design/measures.md:25"
  - "hub:stc/floorplan-designer/design/measures.md:30"
  - "hub:stc/floorplan-designer/design/goals.md:8"
  - "hub:stc/floorplan-designer/design/criteria.md:30"
  - "hub:stc/floorplan-designer/design/criteria.md:34"
  - "hub:engines/apartment-mix/apartment-mix-app/src/catalog.ts:534-535"
  - "hub:apps/archive/web/src/how.tsx:132"
  - "hub:apps/archive/web/src/how.tsx:137"
  - "hub:apps/archive/web/src/how.tsx:209"
---

# Flächeneffizienz

Flurfläche wird gebaut und bezahlt, aber kaum genutzt. Je weniger Flur, desto mehr Wohnfläche bei gleicher Grundfläche. Das [[archiv|Archiv]] misst deshalb für jeden Grundriss den Flurflächenanteil, die Effizienz, die Proportionen und die Durchgangszimmer. Die [[24-kriterien|Entwurfskriterien]] begrenzen den Flur nicht, wenig Flur ist nur ein Ziel: Über 15 % wird markiert, nicht abgelehnt. Auch der [[apartment-mix|Apartment Mix]] bestraft Flur, dort den Erschließungsflur des Geschosses.

![Quelle: Hub, Archive, "How it works"](../abbildungen/how/archive/06.png)

## Definition

| Kennwert | Formel | Ziel |
|---|---|---|
| Effizienz | 1 − Flur / Netto | hoch |
| Flurflächenanteil | Flur / Netto | ≤ 15 % |
| Proportionen | lange / kurze Seite | ≤ 2,5 |
| Durchgangszimmer | Räume, deren Weg vom Eingang durch Wohn-, Schlaf-, Kinderzimmer oder getrennte Küche führt | 0 |

Beispiel im Archiv: Flur 15 %, Effizienz 85 %. Über 15 % wird markiert, kein Grundriss wird abgelehnt.

## Grenzen

- Durchgangszimmer zählt Raumverbünde: Ist der Flur zum Wohnzimmer offen, zählt jeder Raum dahinter. Das beeinflusst den Wert stark.
- Die Kriterien "max. Flurbreite" und "kurzer Flur" sind beschrieben, aber nicht aktiv.
