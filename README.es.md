<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <strong>Español</strong> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Bonggeun Jung — Portafolio de desarrollador

**Portafolio de desarrollador de Bonggeun Jung** en [homesweetlove.github.io](https://homesweetlove.github.io/): un sitio de GitHub Pages bilingüe (coreano/inglés) sobre agentes de IA, seguridad, rendimiento de sistemas y herramientas de ML. Está construido con HTML, CSS y JavaScript vanilla estáticos, sin paso de compilación.

[![Live Site](https://img.shields.io/badge/Live%20Site-homesweetlove.github.io-0a66c2?style=flat-square&logo=googlechrome&logoColor=white)](https://homesweetlove.github.io/)
[![GitHub Pages](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-222222?style=flat-square&logo=githubpages&logoColor=white)](https://pages.github.com/)
[![Portfolio checks](https://img.shields.io/github/actions/workflow/status/homesweetlove/homesweetlove.github.io/portfolio.yml?branch=main&style=flat-square&label=Portfolio%20checks)](https://github.com/homesweetlove/homesweetlove.github.io/actions/workflows/portfolio.yml)
[![HTML](https://img.shields.io/badge/HTML-static-e34f26?style=flat-square&logo=html5&logoColor=white)](./index.html)
[![CSS](https://img.shields.io/badge/CSS-no%20framework-1572b6?style=flat-square&logo=css3&logoColor=white)](./assets/style.css)
[![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-f7df1e?style=flat-square&logo=javascript&logoColor=black)](./assets/home.js)
[![Languages](https://img.shields.io/badge/Languages-KO%20%7C%20EN-2ea44f?style=flat-square)](./assets/i18n.js)

![homesweetlove.github.io demo](docs/demo.gif)

## Sitio en vivo

**https://homesweetlove.github.io/**

| Página | Qué cubre |
| --- | --- |
| [Home](https://homesweetlove.github.io/) | Casos de estudio de ingeniería destacados, gráfico de mediciones de RamFlow, otros proyectos públicos, credenciales y contacto |
| [Engineering case studies](https://homesweetlove.github.io/work.html) | TorchClinic, RamFlow Linux, RamFlow Windows, investigación sEMG del ángulo del codo, Test Failure Triage Agent, Luma, Subject Japan |
| [Labs & tools](https://homesweetlove.github.io/labs.html) | Aplicaciones Android, demos web, herramientas de productividad en el navegador, trabajos de curso y noticias de TI bilingües |
| [Credentials](https://homesweetlove.github.io/credentials.html) | 54 certificados e insignias — IA, seguridad, datos, certificaciones de desarrollador, academias del sector y licencias de dron (46 con enlaces públicos de verificación) — además de benchmarks y concursos recientes |
| [Resume](https://homesweetlove.github.io/resume.html) · [CV](https://homesweetlove.github.io/cv.html) | Currículum de una página y registro académico y de ingeniería ampliado |
| [Browser tools](https://homesweetlove.github.io/tools.html) | Editor de documentos local-first, banco de trabajo JSON, limpieza de texto, conversor de tiempo Unix, temporizador de concentración |
| [Study Notes](https://homesweetlove.github.io/notes/) | Notas de curso orientadas al teclado y almacenadas en el navegador, con exportación a PDF, DOCX, Markdown, HTML, TXT y JSON |

## Destacados

- **Rendimiento de sistemas** — [RamFlow Linux](https://homesweetlove.github.io/work.html#ramflow-linux) (Rust, cgroup v2) compara políticas de planificación de CPU en 160 bloques emparejados y ocho configuraciones de VM. [RamFlow Windows](https://homesweetlove.github.io/work.html#ramflow) (C# / .NET, WPF) reduce la prioridad de los procesos en segundo plano para proteger la aplicación en primer plano; bajo contención sintética, la latencia p95 mediana en tareas de Chrome y VS Code bajó un 45–49%, mientras que el rendimiento en segundo plano bajó alrededor de un 60%.
- **Herramientas de ML** — [TorchClinic](https://homesweetlove.github.io/work.html#torchclinic) (Python, PyTorch) perfila el tiempo de ejecución, la memoria y las activaciones por módulo. En una NVIDIA GB10 y ocho arquitecturas detectó el 90% de los cuellos de botella inyectados que costaban al menos el 10% del tiempo de ejecución, con 0 falsos positivos en 197 casos inocuos.
- **Agentes de IA y seguridad** — [Test Failure Triage Agent](https://homesweetlove.github.io/work.html#triage) (Python, Sentry) rastrea fallos de llamadas repetidas de un agente simulado y verifica la corrección. La página de credenciales enlaza el artículo de Sentry Agent Tracing Challenge sobre inyección indirecta de prompts.
- **Investigación** — [estimación del ángulo del codo con sEMG](https://homesweetlove.github.io/work.html#semg): regresión continua en curso a partir de EMG de superficie con destilación de conocimiento sobre datos públicos de 30 participantes. Solo validación cruzada de desarrollo; la prueba independiente está pendiente.
- **Productos** — [Luma](https://homesweetlove.github.io/work.html#luma), una vista previa de fuente de navegador con WinUI 3 / WebView2, y [Subject Japan](https://homesweetlove.github.io/work.html#subject-japan), una aplicación de viaje Android offline-first con un APK ARM64 firmado de prueba.
- **Interfaz bilingüe** — los navegadores en coreano reciben coreano y el resto inglés; un interruptor KO/EN anula la elección (`assets/i18n.js`). Se admiten temas claro y oscuro.
- **Configuración de búsqueda** — `robots.txt` permite todos los rastreadores y apunta a `sitemap.xml`, que lista las páginas home, work, labs, resume, CV y credentials. Hay un archivo de verificación de Google Search Console en la raíz.

Los proyectos destacados se seleccionan a mano en HTML estático; los repositorios nuevos no se añaden automáticamente. Algunos widgets leen metadatos públicos de GitHub cuando están disponibles.

## Stack técnico

| Área | Uso |
| --- | --- |
| HTML, CSS, vanilla JavaScript | Todas las páginas; sin framework, empaquetador ni código del lado del servidor |
| GitHub Pages | Alojamiento y despliegue desde `main` |
| JetBrains Mono (Google Fonts) | Tipografía del sitio |
| Python 3.12, Playwright 1.55.0, pypdf 6.1.1 | Comprobaciones de CI: desbordamiento de diseño, interruptor de idioma, paneles de experimento, longitud de impresión del currículum |
| GitHub Actions | Flujo de trabajo `Portfolio checks` en pushes y pull requests que tocan HTML, assets o el script de comprobación |

## Desarrollo local

No hace falta instalar ni compilar para ver el sitio. Sirva la raíz del repositorio por HTTP:

```bash
git clone https://github.com/homesweetlove/homesweetlove.github.io.git
cd homesweetlove.github.io
python -m http.server 8000
# open http://localhost:8000/
```

Ejecute las mismas comprobaciones de navegador que CI (requiere Google Chrome, porque el script lanza Chromium con `channel="chrome"`):

```bash
python -m pip install playwright==1.55.0 pypdf==6.1.1
python .github/scripts/check_portfolio.py
```

El script inicia su propio servidor local, comprueba `index`, `work`, `resume`, `cv` y `torchclinic` a 320, 390, 768 y 1366 px, y escribe capturas de pantalla y PDF de resume/CV en `previews/`.

Para publicar, haga commit en `main`. GitHub Pages sirve este repositorio de sitio de usuario en https://homesweetlove.github.io/.

## Estructura del repositorio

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

## Contacto

- GitHub: [@homesweetlove](https://github.com/homesweetlove)
- LinkedIn: [homesweetlove](https://www.linkedin.com/in/homesweetlove/)
- Ubicación: Seúl, Corea del Sur
