---
zustaendig: Martin
bestaetigt: ""
titel: Verfügbarkeit
gruppe: projekt
gruppen: [projekt]
ebene: 1
kurz: Der Demonstrator ist öffentlich auf GitHub, die Modelle auf Hugging Face. Er läuft lokal unter Windows mit NVIDIA-GPU.
quellen:
  - "hub:README.md, docs/ARCHITECTURE.md, setup/repos.lock.json"
  - "wissen/01_Gesamtsystem.md"
  - "hub:README.md:3-13"
  - "hub:README.md:28-39"
  - "hub:README.md:47-49"
  - "hub:setup/README.md:29"
  - "hub:setup/README.md:37-46"
  - "hub:setup/README.md:99"
  - "hub:setup/repos.lock.json:73-90"
  - "hub:apps/layout/MODEL_CARD.md:64"
  - "hub:apps/*/app.json:5"
---

# Verfügbarkeit

Ein Forschungstool nützt nur, wenn andere es starten können. Code und Modelle sind deshalb öffentlich auf GitHub und Hugging Face. Einstieg ist das [[design-studio|Design Studio]] über den Launcher. Gebraucht werden ein Windows-Rechner, eine NVIDIA-Grafikkarte für die zwei Modelle und die Berlin-Daten. Was erlaubt ist, regeln die [[lizenzen|Lizenzen]]. Entstanden ist alles im Projekt, siehe [[partner-foerderung|Partner und Förderung]], gebaut für die BAU München im Januar 2027.

> **Abbildung (eine):** Launcher mit den sieben Apps.

## Wo

| | |
|---|---|
| App | github.com/Bauhaus-InfAU/SpatialTimber (Apache 2.0) |
| Structure-Modell | huggingface.co/Bauhaus-InfAU/SpatialTimber-StructureSurrogate |
| Layout-Modell | huggingface.co/Bauhaus-InfAU/SpatialTimber-LayoutGenerator, dazu das Basismodell FLUX.1-schnell |

## Was man braucht

| | |
|---|---|
| System | Windows, git, Node 20.11.0, Python 3.12 |
| GPU | NVIDIA für die zwei Werkzeuge mit Modell; Layout-Modell ~25 GB Grafikspeicher (gemessen auf RTX PRO 6000) |
| Daten | Berlin-Daten ~4,5 GB, Modellgewichte, Archiv |
| Start | setup\buttons\Start SpatialTimber.cmd, dann http://127.0.0.1:8760/ |

## Sieben Apps

Launcher, Design Studio, Archive, Apartment Mix, Layout Generator, Furnisher, Structure Check. Jede läuft lokal. Ein Zugang von außen ist optional vorbereitet.

## Grenzen

- Chat, Brief- und Research-Jobs brauchen Internet und ein KI-Konto.
- Das Archiv liegt außerhalb von Git (eigenes Repo ohne Remote). Weitergegeben wird es als Git-Bundle (`setup\make_bundle.ps1`, dann `bootstrap.ps1 -Data`).
