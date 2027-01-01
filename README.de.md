<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <strong>Deutsch</strong> |
  <a href="./README.fr.md">Français</a>
</p>

# Bonggeun Jung — Entwickler-Portfolio

**Bonggeun Jungs Entwickler-Portfolio** unter [homesweetlove.github.io](https://homesweetlove.github.io/): eine zweisprachige (Koreanisch/Englisch) GitHub-Pages-Website zu KI-Agenten, Sicherheit, Systemleistung und ML-Werkzeugen. Sie ist mit statischem HTML, CSS und Vanilla-JavaScript ohne Build-Schritt gebaut.

[![Live Site](https://img.shields.io/badge/Live%20Site-homesweetlove.github.io-0a66c2?style=flat-square&logo=googlechrome&logoColor=white)](https://homesweetlove.github.io/)
[![GitHub Pages](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-222222?style=flat-square&logo=githubpages&logoColor=white)](https://pages.github.com/)
[![Portfolio checks](https://img.shields.io/github/actions/workflow/status/homesweetlove/homesweetlove.github.io/portfolio.yml?branch=main&style=flat-square&label=Portfolio%20checks)](https://github.com/homesweetlove/homesweetlove.github.io/actions/workflows/portfolio.yml)
[![HTML](https://img.shields.io/badge/HTML-static-e34f26?style=flat-square&logo=html5&logoColor=white)](./index.html)
[![CSS](https://img.shields.io/badge/CSS-no%20framework-1572b6?style=flat-square&logo=css3&logoColor=white)](./assets/style.css)
[![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-f7df1e?style=flat-square&logo=javascript&logoColor=black)](./assets/home.js)
[![Languages](https://img.shields.io/badge/Languages-KO%20%7C%20EN-2ea44f?style=flat-square)](./assets/i18n.js)

![homesweetlove.github.io demo](docs/demo.gif)

## Live-Website

**https://homesweetlove.github.io/**

| Seite | Inhalt |
| --- | --- |
| [Home](https://homesweetlove.github.io/) | Ausgewählte Engineering-Fallstudien, RamFlow-Messdiagramm, weitere öffentliche Projekte, Nachweise und Kontakt |
| [Engineering case studies](https://homesweetlove.github.io/work.html) | TorchClinic, RamFlow Linux, RamFlow Windows, sEMG-Ellbogenwinkel-Forschung, Test Failure Triage Agent, Luma, Subject Japan |
| [Labs & tools](https://homesweetlove.github.io/labs.html) | Android-Apps, Web-Demos, Browser-Produktivitätswerkzeuge, Kursarbeiten und zweisprachige IT-Nachrichten |
| [Credentials](https://homesweetlove.github.io/credentials.html) | 54 Zertifikate und Badges — KI, Sicherheit, Daten, Entwicklerzertifizierungen, Branchenakademien und Drohnenlizenzen (46 mit öffentlichen Prüflinks) — sowie aktuelle Benchmarks und Wettbewerbe |
| [Resume](https://homesweetlove.github.io/resume.html) · [CV](https://homesweetlove.github.io/cv.html) | Einseitiger Lebenslauf und erweiterte akademische und technische Laufbahn |
| [Browser tools](https://homesweetlove.github.io/tools.html) | Local-first-Dokumenteneditor, JSON-Workbench, Textbereinigung, Unix-Zeitumrechner, Fokus-Timer |
| [Study Notes](https://homesweetlove.github.io/notes/) | Tastaturorientierte Kursnotizen im Browser, mit Export nach PDF, DOCX, Markdown, HTML, TXT und JSON |

## Highlights

- **Systemleistung** — [RamFlow Linux](https://homesweetlove.github.io/work.html#ramflow-linux) (Rust, cgroup v2) vergleicht CPU-Scheduling-Richtlinien über 160 gepaarte Blöcke in acht VM-Konfigurationen. [RamFlow Windows](https://homesweetlove.github.io/work.html#ramflow) (C# / .NET, WPF) senkt die Priorität von Hintergrundprozessen, um die Vordergrund-App zu schützen; unter synthetischer Konkurrenz sank die mediane p95-Latenz bei Chrome- und VS-Code-Aufgaben um 45–49%, während der Hintergrunddurchsatz um etwa 60% sank.
- **ML-Werkzeuge** — [TorchClinic](https://homesweetlove.github.io/work.html#torchclinic) (Python, PyTorch) profiliert Laufzeit, Speicher und Aktivierungen je Modul. Auf einer NVIDIA GB10 über acht Architekturen erkannte es 90% der injizierten Engpässe, die mindestens 10% der Laufzeit kosteten, mit 0 falsch Positiven in 197 harmlosen Fällen.
- **KI-Agenten und Sicherheit** — [Test Failure Triage Agent](https://homesweetlove.github.io/work.html#triage) (Python, Sentry) verfolgt wiederholte Aufruffehler eines simulierten Agenten und prüft die Korrektur. Die Nachweisseite verlinkt den Sentry-Agent-Tracing-Challenge-Beitrag zu indirekter Prompt-Injection.
- **Forschung** — [sEMG-Ellbogenwinkelschätzung](https://homesweetlove.github.io/work.html#semg): laufende kontinuierliche Regression aus Oberflächen-EMG mit Knowledge Distillation auf öffentlichen Daten von 30 Teilnehmenden. Nur Entwicklungs-Kreuzvalidierung; unabhängige Tests stehen noch aus.
- **Produkte** — [Luma](https://homesweetlove.github.io/work.html#luma), eine WinUI-3-/WebView2-Browserquellen-Vorschau, und [Subject Japan](https://homesweetlove.github.io/work.html#subject-japan), eine Offline-first-Android-Reise-App mit testsigniertem ARM64-APK.
- **Zweisprachige UI** — koreanische Browser erhalten Koreanisch, andere Englisch; ein KO/EN-Umschalter überschreibt die Wahl (`assets/i18n.js`). Helle und dunkle Themes werden unterstützt.
- **Sucheinrichtung** — `robots.txt` erlaubt alle Crawler und verweist auf `sitemap.xml`, die die Seiten home, work, labs, resume, CV und credentials auflistet. Eine Google-Search-Console-Verifizierungsdatei liegt im Stammverzeichnis.

Ausgewählte Projekte werden von Hand in statischem HTML kuratiert; neue Repositories werden nicht automatisch hinzugefügt. Einige Widgets lesen öffentliche GitHub-Metadaten, wenn sie verfügbar sind.

## Tech-Stack

| Bereich | Verwendung |
| --- | --- |
| HTML, CSS, vanilla JavaScript | Alle Seiten; kein Framework, Bundler oder serverseitiger Code |
| GitHub Pages | Hosting und Deployment von `main` |
| JetBrains Mono (Google Fonts) | Typografie der Website |
| Python 3.12, Playwright 1.55.0, pypdf 6.1.1 | CI-Prüfungen: Layout-Überlauf, Sprachumschalter, Experiment-Panels, Drucklänge des Lebenslaufs |
| GitHub Actions | Workflow `Portfolio checks` bei Pushes und Pull Requests, die HTML, Assets oder das Prüfskript betreffen |

## Lokale Entwicklung

Zum Ansehen der Website sind keine Installation und kein Build-Schritt nötig. Stellen Sie das Repository-Stammverzeichnis über HTTP bereit:

```bash
git clone https://github.com/homesweetlove/homesweetlove.github.io.git
cd homesweetlove.github.io
python -m http.server 8000
# open http://localhost:8000/
```

Führen Sie dieselben Browserprüfungen wie CI aus (erfordert Google Chrome, weil das Skript Chromium mit `channel="chrome"` startet):

```bash
python -m pip install playwright==1.55.0 pypdf==6.1.1
python .github/scripts/check_portfolio.py
```

Das Skript startet einen eigenen lokalen Server, prüft `index`, `work`, `resume`, `cv` und `torchclinic` bei 320, 390, 768 und 1366 px und schreibt Screenshots sowie Resume-/CV-PDFs nach `previews/`.

Zum Veröffentlichen committen Sie nach `main`. GitHub Pages stellt dieses User-Site-Repository unter https://homesweetlove.github.io/ bereit.

## Repository-Struktur

```text
.
├── index.html              # Home
├── work.html               # Engineering case studies
├── labs.html               # Labs, apps, demos and tools index
├── credentials.html        # Certificates, badges, benchmarks
├── resume.html, cv.html    # Resume and CV (print to PDF)
├── torchclinic.html        # TorchClinic CPU report
├── tools.html              # Browser work tools
├── pdf-tools.html          # PPTX conversion and PDF merge, in the browser
├── readme-generator.html   # GitHub profile README generator
├── hwp-editor.html         # HWP/HWPX editor in the browser
├── notes/index.html        # Study Notes
├── 404.html                # Not-found page
├── assets/                 # CSS, JS, charts, screenshots
│   ├── style.css, i18n.js  # Shared styles and KO/EN switching
│   ├── home.css, home.js   # Home page
│   └── ramflow-chart.js    # RamFlow measurement chart
├── robots.txt, sitemap.xml # Search engine directives and sitemap
├── previews/               # Screenshots and PDFs from CI checks
├── .github/
│   ├── workflows/portfolio.yml
│   └── scripts/check_portfolio.py
├── PROFILE_README.md       # Snapshot of the GitHub profile README
└── README.md, README.ko.md, README.ja.md, README.zh-CN.md, README.es.md, README.de.md, README.fr.md # This file and translations
```

## Kontakt

- GitHub: [@homesweetlove](https://github.com/homesweetlove)
- LinkedIn: [homesweetlove](https://www.linkedin.com/in/homesweetlove/)
- Standort: Seoul, Südkorea
