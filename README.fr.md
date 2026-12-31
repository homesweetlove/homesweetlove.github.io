<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <strong>Français</strong>
</p>

# Bonggeun Jung — Portfolio de développeur

**Portfolio de développeur de Bonggeun Jung** sur [homesweetlove.github.io](https://homesweetlove.github.io/) : un site GitHub Pages bilingue (coréen/anglais) consacré aux agents d’IA, à la sécurité, aux performances système et aux outils de ML. Il est construit en HTML, CSS et JavaScript vanilla statiques, sans étape de compilation.

[![Live Site](https://img.shields.io/badge/Live%20Site-homesweetlove.github.io-0a66c2?style=flat-square&logo=googlechrome&logoColor=white)](https://homesweetlove.github.io/)
[![GitHub Pages](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-222222?style=flat-square&logo=githubpages&logoColor=white)](https://pages.github.com/)
[![Portfolio checks](https://img.shields.io/github/actions/workflow/status/homesweetlove/homesweetlove.github.io/portfolio.yml?branch=main&style=flat-square&label=Portfolio%20checks)](https://github.com/homesweetlove/homesweetlove.github.io/actions/workflows/portfolio.yml)
[![HTML](https://img.shields.io/badge/HTML-static-e34f26?style=flat-square&logo=html5&logoColor=white)](./index.html)
[![CSS](https://img.shields.io/badge/CSS-no%20framework-1572b6?style=flat-square&logo=css3&logoColor=white)](./assets/style.css)
[![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-f7df1e?style=flat-square&logo=javascript&logoColor=black)](./assets/home.js)
[![Languages](https://img.shields.io/badge/Languages-KO%20%7C%20EN-2ea44f?style=flat-square)](./assets/i18n.js)

![homesweetlove.github.io demo](docs/demo.gif)

## Site en ligne

**https://homesweetlove.github.io/**

| Page | Contenu |
| --- | --- |
| [Home](https://homesweetlove.github.io/) | Études de cas d’ingénierie mises en avant, graphique de mesures RamFlow, autres projets publics, titres et contact |
| [Engineering case studies](https://homesweetlove.github.io/work.html) | TorchClinic, RamFlow Linux, RamFlow Windows, recherche sEMG sur l’angle du coude, Test Failure Triage Agent, Luma, Subject Japan |
| [Labs & tools](https://homesweetlove.github.io/labs.html) | Applications Android, démos web, outils de productivité dans le navigateur, travaux de cours et actualités IT bilingues |
| [Credentials](https://homesweetlove.github.io/credentials.html) | 54 certificats et badges — IA, sécurité, données, certifications développeur, académies sectorielles et licences de drone (46 avec liens publics de vérification) — ainsi que des benchmarks et concours récents |
| [Resume](https://homesweetlove.github.io/resume.html) · [CV](https://homesweetlove.github.io/cv.html) | CV d’une page et dossier académique et d’ingénierie étendu |
| [Browser tools](https://homesweetlove.github.io/tools.html) | Éditeur de documents local-first, établi JSON, nettoyage de texte, convertisseur d’heure Unix, minuteur de concentration |
| [Study Notes](https://homesweetlove.github.io/notes/) | Notes de cours orientées clavier, stockées dans le navigateur, avec export PDF, DOCX, Markdown, HTML, TXT et JSON |

## Points forts

- **Performances système** — [RamFlow Linux](https://homesweetlove.github.io/work.html#ramflow-linux) (Rust, cgroup v2) compare des politiques d’ordonnancement CPU sur 160 blocs appariés dans huit configurations de VM. [RamFlow Windows](https://homesweetlove.github.io/work.html#ramflow) (C# / .NET, WPF) abaisse la priorité des processus d’arrière-plan pour protéger l’application au premier plan ; sous contention synthétique, la latence p95 médiane des tâches Chrome et VS Code a baissé de 45–49%, tandis que le débit d’arrière-plan a baissé d’environ 60%.
- **Outils de ML** — [TorchClinic](https://homesweetlove.github.io/work.html#torchclinic) (Python, PyTorch) profile le temps d’exécution, la mémoire et les activations par module. Sur un NVIDIA GB10 et huit architectures, il a détecté 90% des goulots d’étranglement injectés coûtant au moins 10% du temps d’exécution, avec 0 faux positif sur 197 cas inoffensifs.
- **Agents d’IA et sécurité** — [Test Failure Triage Agent](https://homesweetlove.github.io/work.html#triage) (Python, Sentry) retrace les échecs d’appels répétés d’un agent simulé et vérifie le correctif. La page des titres lie l’article Sentry Agent Tracing Challenge sur l’injection indirecte de prompts.
- **Recherche** — [estimation de l’angle du coude par sEMG](https://homesweetlove.github.io/work.html#semg) : régression continue en cours à partir d’EMG de surface avec distillation de connaissances sur des données publiques de 30 participants. Validation croisée de développement uniquement ; les tests indépendants sont en attente.
- **Produits** — [Luma](https://homesweetlove.github.io/work.html#luma), un aperçu de source navigateur WinUI 3 / WebView2, et [Subject Japan](https://homesweetlove.github.io/work.html#subject-japan), une application de voyage Android offline-first avec un APK ARM64 signé de test.
- **Interface bilingue** — les navigateurs en coréen reçoivent le coréen et les autres l’anglais ; un basculeur KO/EN remplace ce choix (`assets/i18n.js`). Les thèmes clair et sombre sont pris en charge.
- **Configuration de recherche** — `robots.txt` autorise tous les robots d’indexation et pointe vers `sitemap.xml`, qui liste les pages home, work, labs, resume, CV et credentials. Un fichier de vérification Google Search Console se trouve à la racine.

Les projets mis en avant sont sélectionnés à la main dans du HTML statique ; les nouveaux dépôts ne sont pas ajoutés automatiquement. Certains widgets lisent les métadonnées GitHub publiques lorsqu’elles sont disponibles.

## Stack technique

| Domaine | Usage |
| --- | --- |
| HTML, CSS, vanilla JavaScript | Toutes les pages ; aucun framework, bundler ni code côté serveur |
| GitHub Pages | Hébergement et déploiement depuis `main` |
| JetBrains Mono (Google Fonts) | Typographie du site |
| Python 3.12, Playwright 1.55.0, pypdf 6.1.1 | Contrôles CI : débordement de mise en page, bascule de langue, panneaux d’expérience, longueur d’impression du CV |
| GitHub Actions | Workflow `Portfolio checks` sur les pushes et pull requests qui touchent le HTML, les assets ou le script de contrôle |

## Développement local

Aucune installation ni étape de compilation n’est nécessaire pour consulter le site. Servez la racine du dépôt en HTTP :

```bash
git clone https://github.com/homesweetlove/homesweetlove.github.io.git
cd homesweetlove.github.io
python -m http.server 8000
# open http://localhost:8000/
```

Exécutez les mêmes contrôles navigateur que la CI (nécessite Google Chrome, car le script lance Chromium avec `channel="chrome"`) :

```bash
python -m pip install playwright==1.55.0 pypdf==6.1.1
python .github/scripts/check_portfolio.py
```

Le script démarre son propre serveur local, contrôle `index`, `work`, `resume`, `cv` et `torchclinic` à 320, 390, 768 et 1366 px, et écrit les captures d’écran ainsi que les PDF resume/CV dans `previews/`.

Pour publier, validez sur `main`. GitHub Pages sert ce dépôt de site utilisateur à l’adresse https://homesweetlove.github.io/.

## Structure du dépôt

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
- Lieu : Séoul, Corée du Sud
