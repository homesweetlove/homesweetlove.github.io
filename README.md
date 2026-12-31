<p align="center">
  <strong>English</strong> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Bonggeun Jung — Developer Portfolio

**Bonggeun Jung's developer portfolio** at [homesweetlove.github.io](https://homesweetlove.github.io/): a bilingual (Korean/English) GitHub Pages site covering AI agents, security, systems performance and ML tooling. It is built with static HTML, CSS and vanilla JavaScript, with no build step.

[![Live Site](https://img.shields.io/badge/Live%20Site-homesweetlove.github.io-0a66c2?style=flat-square&logo=googlechrome&logoColor=white)](https://homesweetlove.github.io/)
[![GitHub Pages](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-222222?style=flat-square&logo=githubpages&logoColor=white)](https://pages.github.com/)
[![Portfolio checks](https://img.shields.io/github/actions/workflow/status/homesweetlove/homesweetlove.github.io/portfolio.yml?branch=main&style=flat-square&label=Portfolio%20checks)](https://github.com/homesweetlove/homesweetlove.github.io/actions/workflows/portfolio.yml)
[![HTML](https://img.shields.io/badge/HTML-static-e34f26?style=flat-square&logo=html5&logoColor=white)](./index.html)
[![CSS](https://img.shields.io/badge/CSS-no%20framework-1572b6?style=flat-square&logo=css3&logoColor=white)](./assets/style.css)
[![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-f7df1e?style=flat-square&logo=javascript&logoColor=black)](./assets/home.js)
[![Languages](https://img.shields.io/badge/Languages-KO%20%7C%20EN-2ea44f?style=flat-square)](./assets/i18n.js)

![homesweetlove.github.io demo](docs/demo.gif)

## Live Site

**https://homesweetlove.github.io/**

| Page | What it covers |
| --- | --- |
| [Home](https://homesweetlove.github.io/) | Featured engineering case studies, RamFlow measurement chart, other public projects, credentials and contact |
| [Engineering case studies](https://homesweetlove.github.io/work.html) | TorchClinic, RamFlow Linux, RamFlow Windows, sEMG elbow-angle research, Test Failure Triage Agent, Luma, Subject Japan |
| [Labs & tools](https://homesweetlove.github.io/labs.html) | Android apps, web demos, browser productivity tools, coursework and bilingual IT news |
| [Credentials](https://homesweetlove.github.io/credentials.html) | 54 certificates and badges — AI, security, data, developer certifications, industry academies and drone licences (46 with public verification links) — plus recent benchmarks and competitions |
| [Resume](https://homesweetlove.github.io/resume.html) · [CV](https://homesweetlove.github.io/cv.html) | One-page resume and extended academic and engineering record |
| [Browser tools](https://homesweetlove.github.io/tools.html) | Local-first document editor, JSON workbench, text cleanup, Unix time converter, focus timer |
| [Study Notes](https://homesweetlove.github.io/notes/) | Keyboard-first course notes stored in the browser, with PDF, DOCX, Markdown, HTML, TXT and JSON export |

## Highlights

- **Systems performance** — [RamFlow Linux](https://homesweetlove.github.io/work.html#ramflow-linux) (Rust, cgroup v2) compares CPU scheduling policies over 160 paired blocks in eight VM configurations. [RamFlow Windows](https://homesweetlove.github.io/work.html#ramflow) (C# / .NET, WPF) lowers background process priority to protect the foreground app; under synthetic contention, median p95 latency on Chrome and VS Code tasks fell 45–49%, while background throughput fell about 60%.
- **ML tooling** — [TorchClinic](https://homesweetlove.github.io/work.html#torchclinic) (Python, PyTorch) profiles per-module runtime, memory and activations. On one NVIDIA GB10 across eight architectures it detected 90% of injected bottlenecks costing at least 10% of runtime, with 0 false positives in 197 harmless cases.
- **AI agents & security** — [Test Failure Triage Agent](https://homesweetlove.github.io/work.html#triage) (Python, Sentry) traces repeated-call failures of a mock agent and verifies the fix. The credentials page links the Sentry Agent Tracing Challenge write-up on indirect prompt injection.
- **Research** — [sEMG elbow-angle estimation](https://homesweetlove.github.io/work.html#semg): ongoing continuous regression from surface EMG with knowledge distillation on public data from 30 participants. Development cross-validation only; independent testing is pending.
- **Products** — [Luma](https://homesweetlove.github.io/work.html#luma), a WinUI 3 / WebView2 browser source preview, and [Subject Japan](https://homesweetlove.github.io/work.html#subject-japan), an offline-first Android travel app with a test-signed ARM64 APK.
- **Bilingual UI** — Korean browsers get Korean and others get English; a KO/EN toggle overrides the choice (`assets/i18n.js`). Light and dark themes are supported.
- **Search setup** — `robots.txt` allows all crawlers and points to `sitemap.xml`, which lists the home, work, labs, resume, CV and credentials pages. A Google Search Console verification file is in the root.

Featured projects are curated by hand in static HTML; new repositories are not added automatically. Some widgets read public GitHub metadata when it is available.

## Tech Stack

| Area | Used for |
| --- | --- |
| HTML, CSS, vanilla JavaScript | All pages; no framework, bundler or server-side code |
| GitHub Pages | Hosting and deployment from `main` |
| JetBrains Mono (Google Fonts) | Site typography |
| Python 3.12, Playwright 1.55.0, pypdf 6.1.1 | CI checks: layout overflow, language toggle, experiment panels, resume print length |
| GitHub Actions | `Portfolio checks` workflow on pushes and pull requests that touch HTML, assets or the check script |

## Local Development

No install or build step is needed to view the site. Serve the repository root over HTTP:

```bash
git clone https://github.com/homesweetlove/homesweetlove.github.io.git
cd homesweetlove.github.io
python -m http.server 8000
# open http://localhost:8000/
```

Run the same browser checks as CI (requires Google Chrome, because the script launches Chromium with `channel="chrome"`):

```bash
python -m pip install playwright==1.55.0 pypdf==6.1.1
python .github/scripts/check_portfolio.py
```

The script starts its own local server, checks `index`, `work`, `resume`, `cv` and `torchclinic` at 320, 390, 768 and 1366 px, and writes screenshots and resume/CV PDFs to `previews/`.

To publish, commit to `main`. GitHub Pages serves this user-site repository at https://homesweetlove.github.io/.

## Repository Structure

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

## Contact

- GitHub: [@homesweetlove](https://github.com/homesweetlove)
- LinkedIn: [homesweetlove](https://www.linkedin.com/in/homesweetlove/)
- Location: Seoul, South Korea
