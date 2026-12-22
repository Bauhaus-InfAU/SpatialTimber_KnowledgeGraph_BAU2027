---
zustaendig: Patrick
bestaetigt: "Patrick, 22.12.2026"
titel: Ausnutzung p99
gruppe: kennwerte
gruppen: [kennwerte]
ebene: 1
kurz: Der Hauptwert für das Tragwerk: 99 von 100 belasteten Stellen liegen unter diesem Wert. 100 % ist die Grenze.
quellen:
  - "hub:stc/src/stc/structure/vendor/stbridge/evaluate.py"
  - "wissen/07_Structure_Check.md"
  - "hub:stc/src/stc/structure/vendor/stbridge/evaluate.py:288-291,321-352 (Auslassung, Kennzahlen), 385-394 (p99 als Standard)"
  - "fem:README.md:111-113 (Pin 62cafca; 0,95 und 1,0)"
  - "hub:apps/structure/server/check.py:115-121 (over_m, smooth)"
  - "hub:apps/structure/MODEL_CARD.md:145 (±0,1)"
---

# Ausnutzung p99

Der [[structure-surrogate|Structure Surrogate]] liefert für jedes Pixel einen Ausnutzungswert. Zum Vergleichen von Varianten braucht man aber eine Zahl. Das Maximum ist ungeeignet, weil einzelne Spitzen an punktförmigen Auflagern es verfälschen. p99 ist der Wert, unter dem 99 % der belasteten Pixel liegen, und damit robuster. Der [[structure-check|Structure Check]] zeigt ihn als Hauptwert, das Studio rankt Varianten standardmäßig danach. Er bleibt ein Vergleichswert, siehe [[kein-nachweis|Kein statischer Nachweis]].

![Quelle: Hub, Structure Check, "How it works"](../abbildungen/how/structure/15.png)

## Definition

- Ausnutzung 1,0 = Grenze. Unter 0,95 sicher, 0,95 bis 1,0 kritisch, über 1,0 überlastet.
- p99: Wert, unter dem 99 % der belasteten Pixel liegen. Wände und Decken aller Geschosse in einem Topf.
- Ausgelassen werden je Auflagerknoten die 4 angrenzenden Deckenzellen. Dort entstehen Spitzen aus der punktförmigen Lagerung.

## Weitere Kennzahlen

| Kennzahl | Bedeutung |
|---|---|
| max | höchster Einzelwert |
| Mittel | Durchschnitt aller belasteten Pixel |
| überlastete Pixel | Zahl über 1,0 |
| Wandmeter über 1,0 | Wandpixel über 1,0 mal 0,625 m |

## Grenzen

- Einzelwerte ±0,1. p99 ist deshalb nur zum Vergleichen gedacht.
- Der Code selbst sagt: Die Rangfolge ist relativ, kein Sicherheitsnachweis.
