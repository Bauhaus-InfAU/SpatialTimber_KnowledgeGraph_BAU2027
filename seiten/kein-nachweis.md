---
zustaendig: Patrick
bestaetigt: ""
titel: Kein statischer Nachweis
gruppe: grenzen
gruppen: [grenzen]
ebene: 1
kurz: Das Tool vergleicht Grundriss-Optionen früh im Entwurf nach ihrem Tragverhalten. Den Nachweis für die Baugenehmigung macht weiterhin ein Tragwerksplaner.
quellen:
  - "Modellkarte Structure Surrogate, Abschnitt Limitations (Hugging Face)"
  - "Structure Check, 'How it works', Abschnitt 7 Limits"
  - "Offene Punkte: tool-analyse/wissen/11_Offene_Punkte.md"
  - "hub:apps/structure/MODEL_CARD.md:18,98-103,119-129,144-161"
  - "hub:apps/structure/web/src/how.tsx:188-207 (Limits)"
  - "hub:stc/src/stc/structure/vendor/stbridge/evaluate.py:385-394 (Rangfolge relativ, kein Sicherheitscheck)"
  - "hub:apps/studio/web/src/how.tsx:237 (No structural proof)"
---

# Kein statischer Nachweis

Auf der Messe kommt schnell die Frage, ob das Tool die Statik ersetzt. Die Antwort ist nein. Der [[structure-surrogate|Structure Surrogate]] ist ein Werkzeug zum Sortieren, nicht zum Bemessen: Er sagt, welche von zwei Optionen günstiger trägt und wo es eng wird, aber nicht, ob ein Gebäude hält. Er schätzt, statt zu rechnen, kennt nur einen festen Aufbau und eine vereinfachte Geometrie, siehe [[fe-trainingslayouts|FE-Trainingslayouts]]. Ein Ingenieur prüft das Gebäude.

> **Abbildung (eine):** Zwei Optionen nebeneinander, gleiche Fläche, unterschiedliche p99. Darunter der Hinweis "Vergleich, kein Nachweis".

## Warum kein Nachweis

| Grund | Was das bedeutet |
|---|---|
| Schätzung, keine Rechnung | Einzelwerte liegen etwa ±0,1 daneben, R² 0,749 |
| Ein fester Aufbau | nur BSP 150 mm, ein vertikaler Lastfall, kein Wind |
| Vereinfachte Geometrie | keine Öffnungen, keine Treppenkerne in den [[fe-trainingslayouts|FE-Trainingslayouts]], nur rechtwinklig im 0,625-m-Raster |
| Lücken in der Dokumentation | Karamba-Version, Lasten in kN/m², Auflagermodellierung nicht festgehalten |
| Verformung | in cm, in der App nur relativ angezeigt, kein Grenzwertnachweis |
| Bestand | das Gebäude darunter geht nur als Auflagerpunkte ein |

Der Code selbst schreibt: Die Rangfolge ist relativ, kein Sicherheitscheck.

## Was das Tool trotzdem leistet

- Es zeigt früh, welche Wände tragen müssen, bevor ein Statiker einsteigt.
- Es sortiert tausende Optionen in Sekunden, siehe [[ausnutzung-p99|Ausnutzung p99]].
- Es schlägt Wände vor, die die Last am stärksten senken.

## Antwort für das Gespräch

"Das Tool ersetzt den Statiker nicht. Es hilft, unter vielen Varianten früh die tragfähigeren zu finden. Die gewählte Variante rechnet danach ein Tragwerksplaner nach."
