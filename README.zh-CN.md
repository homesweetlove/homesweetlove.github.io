<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <strong>简体中文</strong> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Bonggeun Jung — 开发者作品集

位于 [homesweetlove.github.io](https://homesweetlove.github.io/) 的 **Bonggeun Jung 开发者作品集**：一个涵盖 AI 智能体、安全、系统性能和 ML 工具的韩英双语 GitHub Pages 站点。它使用静态 HTML、CSS 和原生 JavaScript 构建，没有构建步骤。

[![Live Site](https://img.shields.io/badge/Live%20Site-homesweetlove.github.io-0a66c2?style=flat-square&logo=googlechrome&logoColor=white)](https://homesweetlove.github.io/)
[![GitHub Pages](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-222222?style=flat-square&logo=githubpages&logoColor=white)](https://pages.github.com/)
[![Portfolio checks](https://img.shields.io/github/actions/workflow/status/homesweetlove/homesweetlove.github.io/portfolio.yml?branch=main&style=flat-square&label=Portfolio%20checks)](https://github.com/homesweetlove/homesweetlove.github.io/actions/workflows/portfolio.yml)
[![HTML](https://img.shields.io/badge/HTML-static-e34f26?style=flat-square&logo=html5&logoColor=white)](./index.html)
[![CSS](https://img.shields.io/badge/CSS-no%20framework-1572b6?style=flat-square&logo=css3&logoColor=white)](./assets/style.css)
[![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-f7df1e?style=flat-square&logo=javascript&logoColor=black)](./assets/home.js)
[![Languages](https://img.shields.io/badge/Languages-KO%20%7C%20EN-2ea44f?style=flat-square)](./assets/i18n.js)

![homesweetlove.github.io demo](docs/demo.gif)

## 在线站点

**https://homesweetlove.github.io/**

| 页面 | 内容 |
| --- | --- |
| [Home](https://homesweetlove.github.io/) | 精选工程案例研究、RamFlow 测量图表、其他公开项目、资质与联系方式 |
| [Engineering case studies](https://homesweetlove.github.io/work.html) | TorchClinic、RamFlow Linux、RamFlow Windows、sEMG 肘关节角度研究、Test Failure Triage Agent、Luma、Subject Japan |
| [Labs & tools](https://homesweetlove.github.io/labs.html) | Android 应用、网页演示、浏览器效率工具、课程作业以及韩英 IT 新闻 |
| [Credentials](https://homesweetlove.github.io/credentials.html) | 54 项证书与徽章 — AI、安全、数据、开发者认证、行业学院和无人机执照（其中 46 项带有公开核验链接）— 以及近期基准测试和竞赛 |
| [Resume](https://homesweetlove.github.io/resume.html) · [CV](https://homesweetlove.github.io/cv.html) | 一页简历，以及扩展的学业与工程记录 |
| [Browser tools](https://homesweetlove.github.io/tools.html) | 本地优先文档编辑器、JSON 工作台、文本清理、Unix 时间转换器、专注计时器 |
| [Study Notes](https://homesweetlove.github.io/notes/) | 以键盘操作为先、保存在浏览器中的课程笔记，支持导出 PDF、DOCX、Markdown、HTML、TXT 和 JSON |

## 亮点

- **系统性能** — [RamFlow Linux](https://homesweetlove.github.io/work.html#ramflow-linux)（Rust、cgroup v2）在八种 VM 配置下，通过 160 个配对区块比较 CPU 调度策略。[RamFlow Windows](https://homesweetlove.github.io/work.html#ramflow)（C# / .NET、WPF）降低后台进程优先级以保护前台应用；在合成争用条件下，Chrome 和 VS Code 任务的 p95 延迟中位数下降了 45–49%，后台吞吐量下降约 60%。
- **ML 工具** — [TorchClinic](https://homesweetlove.github.io/work.html#torchclinic)（Python、PyTorch）分析各模块的运行时间、内存和激活值。在一台 NVIDIA GB10 上、覆盖八种架构时，它检出了占运行时间至少 10% 的注入瓶颈中的 90%，并在 197 个无害案例中得到 0 个假阳性。
- **AI 智能体与安全** — [Test Failure Triage Agent](https://homesweetlove.github.io/work.html#triage)（Python、Sentry）追踪模拟智能体的重复调用失败并验证修复。资质页面链接了关于间接提示注入的 Sentry Agent Tracing Challenge 文章。
- **研究** — [sEMG 肘关节角度估计](https://homesweetlove.github.io/work.html#semg)：基于 30 名参与者的公开数据，正在进行表面 EMG 的连续回归与知识蒸馏。目前仅完成开发交叉验证；独立测试尚未进行。
- **产品** — [Luma](https://homesweetlove.github.io/work.html#luma) 是 WinUI 3 / WebView2 浏览器源预览，[Subject Japan](https://homesweetlove.github.io/work.html#subject-japan) 是带有测试签名 ARM64 APK 的离线优先 Android 旅行应用。
- **双语界面** — 韩语浏览器显示韩语，其他浏览器显示英语；KO/EN 切换可覆盖该选择（`assets/i18n.js`）。支持浅色和深色主题。
- **搜索设置** — `robots.txt` 允许所有爬虫并指向 `sitemap.xml`，站点地图列出 home、work、labs、resume、CV 和 credentials 页面。根目录中有 Google Search Console 验证文件。

精选项目在静态 HTML 中手工挑选；新仓库不会自动加入。部分小组件会在公开 GitHub 元数据可用时读取它们。

## 技术栈

| 领域 | 用途 |
| --- | --- |
| HTML, CSS, vanilla JavaScript | 所有页面；无框架、打包器或服务端代码 |
| GitHub Pages | 从 `main` 托管和部署 |
| JetBrains Mono (Google Fonts) | 站点字体 |
| Python 3.12, Playwright 1.55.0, pypdf 6.1.1 | CI 检查：布局溢出、语言切换、实验面板、简历打印长度 |
| GitHub Actions | 在触及 HTML、assets 或检查脚本的推送和拉取请求上运行 `Portfolio checks` 工作流 |

## 本地开发

查看站点无需安装或构建步骤。通过 HTTP 提供仓库根目录：

```bash
git clone https://github.com/homesweetlove/homesweetlove.github.io.git
cd homesweetlove.github.io
python -m http.server 8000
# open http://localhost:8000/
```

运行与 CI 相同的浏览器检查（需要 Google Chrome，因为脚本以 `channel="chrome"` 启动 Chromium）：

```bash
python -m pip install playwright==1.55.0 pypdf==6.1.1
python .github/scripts/check_portfolio.py
```

该脚本会启动自己的本地服务器，在 320、390、768 和 1366 px 下检查 `index`、`work`、`resume`、`cv` 和 `torchclinic`，并将截图以及 resume/CV PDF 写入 `previews/`。

发布时提交到 `main`。GitHub Pages 会在 https://homesweetlove.github.io/ 提供此用户站点仓库。

## 仓库结构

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

## 联系方式

- GitHub: [@homesweetlove](https://github.com/homesweetlove)
- LinkedIn: [homesweetlove](https://www.linkedin.com/in/homesweetlove/)
- 地点: 韩国首尔
