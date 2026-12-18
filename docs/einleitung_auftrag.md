# Auftrag: Einleitungen der Unterseiten neu schreiben

Ziel: Auf jeder Unterseite (`/mnt/project-files/tool-analyse/kg-pilotseiten/details/<thema>/NN.md`) den ERSTEN Absatz direkt unter der Überschrift `# ...` neu schreiben. Sonst nichts an der Datei ändern (Front Matter, Bild, Abschnitte bleiben unverändert).

## Regeln (vom Projektleiter vorgegeben)
1. Erst das Problem kompakt, dann die Lösung und warum dieser Weg gewählt wurde.
2. Länge 3 bis 6 Sätze, etwa 350 bis 600 Zeichen. Ein Absatz, eine Zeile in der Datei.
3. KEINE Personennamen, nicht wer es gemacht hat.
4. Deutsch, kurze klare Sätze, für gebildete Laien (Messegespräch). Kein Gedankenstrich "—".
5. Alle `[[ziel|Text]]`-Links, die im alten ersten Absatz standen, müssen im neuen Absatz wieder vorkommen (gleiche Ziele). Keine neuen Links erfinden.
6. Keine neuen Zahlen erfinden. Zahlen nur aus derselben Seite, der Themenseite (`kg-pilotseiten/<thema>.md`) oder den Repos. Das Problem darf eine plausible Begründung sein, die nirgends steht; dann bitte im Rückbericht auflisten.
7. Die Unterseite steht unter einer Themenseite. Nicht die Einleitung der Themenseite wiederholen, sondern das Problem dieses Teilaspekts.

## Beispiel (Themenseite Structure Surrogate)
"Im Entwurfsprozess muss das Tragverhalten hundertfach bewertet werden: für jede Wohnungsaufteilung, jede Variante, jede verschobene Wand. Eine FE-Rechnung ist dafür zu langsam. Zugleich soll das Werkzeug nicht nur bewerten, sondern auch zeigen, wo eine zusätzliche Wand das Tragwerk am meisten verbessert. Ein neuronales Netz leistet beides: ... Diese Bild-zu-Bild-Aufgabe legt ein U-Net nahe, hier mit ResNet-Encoder."

## Quellen zum Nachlesen
- Seite selbst und Themenseite; Wissensdateien `/mnt/project-files/tool-analyse/wissen/`.
- Repos lokal: `/tmp/st/repos/SpatialTimber` (Hub, auch apps/*/web/src/how.tsx), `SpatialTimber-Apartment_Generators`, `SpatialTimber-FEM_Surrogate`, `SpatialTimber-Furnisher`.

## Dateisystem
`/mnt/project-files` ist ein Netzlaufwerk: immer mit Pfad mit Schrägstrich am Ende arbeiten, nie den ganzen Ordner durchsuchen, nur die eigenen Dateien anfassen. Ersetzen am besten per kurzem Python-Skript (Datei lesen, ersten Absatz nach `\n# Titel\n\n` ersetzen, schreiben).

## Rückbericht (kurz)
- Zahl der geänderten Dateien.
- Liste der Problem-Aussagen, die nirgends belegt sind (Datei + Satz).
- Auffälligkeiten (z. B. Seite widerspricht Repo).
