<p align="center">
  <a href="./README.md">English</a> |
  <strong>한국어</strong> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Bonggeun Jung — 개발자 포트폴리오

[homesweetlove.github.io](https://homesweetlove.github.io/)에 있는 **Bonggeun Jung의 개발자 포트폴리오**입니다. AI 에이전트, 보안, 시스템 성능, ML 도구를 다루는 한국어·영어 GitHub Pages 사이트이며, 정적 HTML, CSS, 바닐라 JavaScript로 만들었고 빌드 단계가 없습니다.

[![Live Site](https://img.shields.io/badge/Live%20Site-homesweetlove.github.io-0a66c2?style=flat-square&logo=googlechrome&logoColor=white)](https://homesweetlove.github.io/)
[![GitHub Pages](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-222222?style=flat-square&logo=githubpages&logoColor=white)](https://pages.github.com/)
[![Portfolio checks](https://img.shields.io/github/actions/workflow/status/homesweetlove/homesweetlove.github.io/portfolio.yml?branch=main&style=flat-square&label=Portfolio%20checks)](https://github.com/homesweetlove/homesweetlove.github.io/actions/workflows/portfolio.yml)
[![HTML](https://img.shields.io/badge/HTML-static-e34f26?style=flat-square&logo=html5&logoColor=white)](./index.html)
[![CSS](https://img.shields.io/badge/CSS-no%20framework-1572b6?style=flat-square&logo=css3&logoColor=white)](./assets/style.css)
[![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-f7df1e?style=flat-square&logo=javascript&logoColor=black)](./assets/home.js)
[![Languages](https://img.shields.io/badge/Languages-KO%20%7C%20EN-2ea44f?style=flat-square)](./assets/i18n.js)

![homesweetlove.github.io demo](docs/demo.gif)

## 라이브 사이트

**https://homesweetlove.github.io/**

| 페이지 | 다루는 내용 |
| --- | --- |
| [Home](https://homesweetlove.github.io/) | 대표 엔지니어링 사례 연구, RamFlow 측정 차트, 기타 공개 프로젝트, 자격과 연락처 |
| [Engineering case studies](https://homesweetlove.github.io/work.html) | TorchClinic, RamFlow Linux, RamFlow Windows, sEMG 팔꿈치 각도 연구, Test Failure Triage Agent, Luma, Subject Japan |
| [Labs & tools](https://homesweetlove.github.io/labs.html) | Android 앱, 웹 데모, 브라우저 생산성 도구, 수업 과제, 한·영 IT 뉴스 |
| [Credentials](https://homesweetlove.github.io/credentials.html) | 자격증과 배지 54종 — AI, 보안, 데이터, 개발 자격, 산업 아카데미, 드론 자격(공개 검증 링크 46종) — 그리고 최근 벤치마크와 공모전 |
| [Resume](https://homesweetlove.github.io/resume.html) · [CV](https://homesweetlove.github.io/cv.html) | 한 페이지 이력서와 확장된 학업·엔지니어링 기록 |
| [Browser tools](https://homesweetlove.github.io/tools.html) | 로컬 우선 문서 편집기, JSON 워크벤치, 텍스트 정리, Unix 시간 변환기, 집중 타이머 |
| [Study Notes](https://homesweetlove.github.io/notes/) | 브라우저에 저장되는 키보드 우선 수업 노트. PDF, DOCX, Markdown, HTML, TXT, JSON 내보내기 지원 |

## 주요 내용

- **시스템 성능** — [RamFlow Linux](https://homesweetlove.github.io/work.html#ramflow-linux)(Rust, cgroup v2)는 여덟 가지 VM 구성에서 160개 대응 블록에 걸쳐 CPU 스케줄링 정책을 비교합니다. [RamFlow Windows](https://homesweetlove.github.io/work.html#ramflow)(C# / .NET, WPF)는 백그라운드 프로세스 우선순위를 낮춰 포그라운드 앱을 보호합니다. 합성 경합 조건에서 Chrome과 VS Code 작업의 p95 지연 중앙값이 45–49% 감소했고, 백그라운드 처리량은 약 60% 감소했습니다.
- **ML 도구** — [TorchClinic](https://homesweetlove.github.io/work.html#torchclinic)(Python, PyTorch)는 모듈별 실행 시간, 메모리, 활성화를 프로파일링합니다. 하나의 NVIDIA GB10에서 여덟 아키텍처에 걸쳐, 실행 시간의 최소 10%를 차지하는 주입 병목의 90%를 검출했고, 무해한 사례 197건에서 거짓 양성은 0건이었습니다.
- **AI 에이전트와 보안** — [Test Failure Triage Agent](https://homesweetlove.github.io/work.html#triage)(Python, Sentry)는 모의 에이전트의 반복 호출 실패를 추적하고 수정을 검증합니다. 자격 페이지는 간접 프롬프트 인젝션에 대한 Sentry Agent Tracing Challenge 글을 연결합니다.
- **연구** — [sEMG 팔꿈치 각도 추정](https://homesweetlove.github.io/work.html#semg): 참가자 30명의 공개 데이터로 표면 EMG에서 연속 회귀와 지식 증류를 진행 중입니다. 개발 교차검증만 수행했으며, 독립 시험은 아직 진행하지 않았습니다.
- **제품** — [Luma](https://homesweetlove.github.io/work.html#luma)는 WinUI 3 / WebView2 브라우저 소스 프리뷰이고, [Subject Japan](https://homesweetlove.github.io/work.html#subject-japan)은 테스트 서명된 ARM64 APK를 포함한 오프라인 우선 Android 여행 앱입니다.
- **이중 언어 UI** — 한국어 브라우저는 한국어를, 그 외 브라우저는 영어를 받으며, KO/EN 토글로 선택을 덮어쓸 수 있습니다(`assets/i18n.js`). 라이트 테마와 다크 테마를 지원합니다.
- **검색 설정** — `robots.txt`는 모든 크롤러를 허용하고 `sitemap.xml`을 가리키며, 사이트맵에는 홈, work, labs, resume, CV, credentials 페이지가 있습니다. Google Search Console 검증 파일이 루트에 있습니다.

대표 프로젝트는 정적 HTML에서 직접 선별하며, 새 저장소가 자동으로 추가되지는 않습니다. 일부 위젯은 공개 GitHub 메타데이터가 있을 때 이를 읽습니다.

## 기술 스택

| 영역 | 용도 |
| --- | --- |
| HTML, CSS, vanilla JavaScript | 모든 페이지. 프레임워크, 번들러, 서버 측 코드 없음 |
| GitHub Pages | `main`에서 호스팅과 배포 |
| JetBrains Mono (Google Fonts) | 사이트 서체 |
| Python 3.12, Playwright 1.55.0, pypdf 6.1.1 | CI 검사: 레이아웃 넘침, 언어 토글, 실험 패널, 이력서 인쇄 길이 |
| GitHub Actions | HTML, assets 또는 검사 스크립트를 건드리는 푸시와 풀 리퀘스트에서 `Portfolio checks` 워크플로 실행 |

## 로컬 개발

사이트를 보는 데 설치나 빌드 단계는 필요 없습니다. 저장소 루트를 HTTP로 제공하세요.

```bash
git clone https://github.com/homesweetlove/homesweetlove.github.io.git
cd homesweetlove.github.io
python -m http.server 8000
# open http://localhost:8000/
```

CI와 같은 브라우저 검사를 실행합니다(스크립트가 `channel="chrome"`으로 Chromium을 실행하므로 Google Chrome이 필요합니다).

```bash
python -m pip install playwright==1.55.0 pypdf==6.1.1
python .github/scripts/check_portfolio.py
```

스크립트는 자체 로컬 서버를 시작하고, `index`, `work`, `resume`, `cv`, `torchclinic`을 320, 390, 768, 1366 px에서 검사한 뒤, 스크린샷과 resume/CV PDF를 `previews/`에 기록합니다.

게시하려면 `main`에 커밋하세요. GitHub Pages는 이 사용자 사이트 저장소를 https://homesweetlove.github.io/ 에서 제공합니다.

## 저장소 구조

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

## 연락처

- GitHub: [@homesweetlove](https://github.com/homesweetlove)
- LinkedIn: [homesweetlove](https://www.linkedin.com/in/homesweetlove/)
- 위치: 대한민국 서울
