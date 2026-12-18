# SpatialTimber Knowledge Graph (BAU 2027)

Der Knowledge Graph für den Messestand auf der BAU 2027 in München. Das 1-Minuten-Video erklärt das Projekt. Der Graph ist unser Werkzeug, um im Gespräch danach jede Frage mit Inhalt beantworten zu können. Er läuft auf einem 43"-Touchscreen im Hochformat (1080 × 1920 px). Die Inhalte sind auch die Grundlage für den Abschlussbericht.

## Schnell anschauen

`kg_morph_prototyp.html` herunterladen und im Browser öffnen (Chrome oder Edge). Die Datei ist offline lauffähig, Schriften und Bilder sind eingebettet. Das Browserfenster am besten auf Hochformat stellen.

- Antippen eines Themas: Der Graph unten ordnet sich um das Thema, darüber erscheint die Seite.
- Unterseiten erscheinen als Knoten unter dem Thema im unteren Graphen.
- Über dem Thema stehen seine Gruppe und das Logo. Antippen führt zur Gruppe bzw. zurück zur Übersicht.
- **Prüfmodus:** Oben links stehen Knöpfe mit den Namen der Zuständigen. Ein Klick zeigt die eigenen Seiten mit Status (○ offen, ✓ bestätigt), einen Sprung zur Seite und den Link "bearbeiten" in den GitHub-Editor. Der Status ist so aktuell wie die zuletzt gebaute HTML.
- Für den Messebildschirm `kg_morph_prototyp.html?messe` öffnen, dann ist der Prüfmodus ausgeblendet.

## Aufbau

```
kg_morph_prototyp.html     fertiger Prototyp (erzeugt, nicht von Hand ändern)
seiten/                    43 Themenseiten (Ebene 1), eine Markdown-Datei pro Thema
seiten/details/<thema>/    163 Unterseiten (Ebene 2), 01.md, 02.md, ...
abbildungen/               Bilder, die von den Seiten verwendet werden
zustaendigkeiten.md        wer welche Seiten prüft
docs/                      Prüfliste und Schreibregeln
skripte/                   Generator für den Prototyp
```

Hierarchie: SpatialTimber (Mitte) → 8 Gruppen (Pipeline, Regeln, Kennwerte, Daten, Werkzeuge, Projekt, Grenzen, Modelle) → 43 Themen → 163 Unterseiten. Die Gruppen, Themen und Querverbindungen stehen in `skripte/nodes.py`.

## Eure Seiten finden und bestätigen

Jede Seite hat oben einen Kopf (Front Matter), zum Beispiel:

```yaml
---
titel: Structure Surrogate
zustaendig: Patrick
bestaetigt: ""
---
```

1. Eure Seiten findet ihr über `zustaendigkeiten.md` oder mit einer Suche nach `zustaendig: <Name>` im Ordner `seiten/`. Unterseiten gehören zur Person des Themas.
2. Seite lesen, gegen Code, Daten und euer Wissen prüfen, Fehler direkt im Markdown korrigieren.
3. Wenn die Seite stimmt: `bestaetigt: "Name, TT.MM.JJJJ"` eintragen.
4. Commit und Push (oder Pull Request).

Bitte besonders prüfen:

- **Einleitungen.** Viele der Problem-Sätze ("warum brauchen wir das?") sind plausibel formuliert, aber nicht belegt. Liste: `docs/einleitungen_unterseiten_pruefliste.md`.
- **Markierungen im Text** wie "(nicht belegt)" oder "Einschätzung". Sie zeigen, was beim automatischen Abgleich mit den Repos nicht bestätigt werden konnte. Nach eurer Prüfung bitte entfernen.
- **Widersprüche**, die schon bekannt sind, stehen ebenfalls in der Prüfliste.

## Regeln für den Text

- **Einleitung unter dem Titel:** erst kompakt das Problem, dann die Lösung und warum dieser Ansatz. Bis zu etwa 7 Zeilen.
- **Keine Personennamen** in den Inhalten (Ausnahme: Seite Personen). Wer etwas gemacht hat, steht nur im Front Matter.
- **Keine Hinweise** wie "ungeklärt" oder "ungeprüft" in der Einleitung.
- **Links** auf andere Themen: `[[id]]` oder `[[id|Anzeigetext]]`. Höchstens 3 Querverbindungen pro Themenseite, sie erscheinen als Linien im Graphen.
- **Abschnitte** (Themenseiten): "Input und Output", "So funktioniert es", "Ergebnis", "Grenzen". Keine Abschnitte "Quellen" oder "Verwandt". Quellen gehören ins Front Matter (`quellen:`).
- **Eine Abbildung pro Seite:** `![](../abbildungen/...)`, bei Unterseiten `![](../../../abbildungen/...)`.
- **Länge:** Die Seitenkarte ist 1250 px hoch. Derzeit sind etwa 50 Seiten länger und müssen gescrollt werden.
- Einheit der Verformung: **cm**.
- Keine Gedankenstriche (—).

## Prototyp neu erzeugen

Voraussetzung: Python 3 mit `markdown`, `Pillow` und `numpy`.

```sh
pip install markdown pillow numpy
python skripte/morph_gen.py
```

Das schreibt `kg_morph_prototyp.html` neu. Abbildungen aus den "How it works"-Seiten werden als SVG eingebettet und in die Farbe der Gruppe umgefärbt. `skripte/howfig.js` ist das Exportskript dafür (braucht einen lokalen Build des Hub-Repos und Playwright); für normale Textänderungen wird es nicht gebraucht.

Neue Themen, Unterseiten oder Querverbindungen müssen zusätzlich in `skripte/nodes.py` eingetragen werden.

## Stand

Entwurf vom 18.12.2026. Inhalte aus dem Hub-Repo Bauhaus-InfAU/SpatialTimber (Stand 8d234fb), den Modell-Repos und den Projektunterlagen zusammengetragen und von Agenten gegen die Repos geprüft. Noch keine Seite ist von den Zuständigen bestätigt.
