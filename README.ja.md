<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <strong>日本語</strong> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Bonggeun Jung — 開発者ポートフォリオ

[homesweetlove.github.io](https://homesweetlove.github.io/) にある **Bonggeun Jung の開発者ポートフォリオ**です。AI エージェント、セキュリティ、システム性能、ML ツールを扱う韓国語・英語の GitHub Pages サイトで、静的な HTML、CSS、バニラ JavaScript で構築されており、ビルド手順はありません。

[![Live Site](https://img.shields.io/badge/Live%20Site-homesweetlove.github.io-0a66c2?style=flat-square&logo=googlechrome&logoColor=white)](https://homesweetlove.github.io/)
[![GitHub Pages](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-222222?style=flat-square&logo=githubpages&logoColor=white)](https://pages.github.com/)
[![Portfolio checks](https://img.shields.io/github/actions/workflow/status/homesweetlove/homesweetlove.github.io/portfolio.yml?branch=main&style=flat-square&label=Portfolio%20checks)](https://github.com/homesweetlove/homesweetlove.github.io/actions/workflows/portfolio.yml)
[![HTML](https://img.shields.io/badge/HTML-static-e34f26?style=flat-square&logo=html5&logoColor=white)](./index.html)
[![CSS](https://img.shields.io/badge/CSS-no%20framework-1572b6?style=flat-square&logo=css3&logoColor=white)](./assets/style.css)
[![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-f7df1e?style=flat-square&logo=javascript&logoColor=black)](./assets/home.js)
[![Languages](https://img.shields.io/badge/Languages-KO%20%7C%20EN-2ea44f?style=flat-square)](./assets/i18n.js)

![homesweetlove.github.io demo](docs/demo.gif)

## ライブサイト

**https://homesweetlove.github.io/**

| ページ | 内容 |
| --- | --- |
| [Home](https://homesweetlove.github.io/) | 注目のエンジニアリング事例、RamFlow 測定チャート、その他の公開プロジェクト、資格情報と連絡先 |
| [Engineering case studies](https://homesweetlove.github.io/work.html) | TorchClinic、RamFlow Linux、RamFlow Windows、sEMG 肘角度研究、Test Failure Triage Agent、Luma、Subject Japan |
| [Labs & tools](https://homesweetlove.github.io/labs.html) | Android アプリ、ウェブデモ、ブラウザ生産性ツール、授業課題、韓英 IT ニュース |
| [Credentials](https://homesweetlove.github.io/credentials.html) | 証明書とバッジ 54 件 — AI、セキュリティ、データ、開発者認定、業界アカデミー、ドローン免許（公開検証リンク 46 件）— および最近のベンチマークとコンテスト |
| [Resume](https://homesweetlove.github.io/resume.html) · [CV](https://homesweetlove.github.io/cv.html) | 1 ページの履歴書と、拡張した学術・エンジニアリング記録 |
| [Browser tools](https://homesweetlove.github.io/tools.html) | ローカルファーストの文書エディタ、JSON ワークベンチ、テキスト整形、Unix 時刻変換、フォーカスタイマー |
| [Study Notes](https://homesweetlove.github.io/notes/) | ブラウザに保存するキーボード優先の授業ノート。PDF、DOCX、Markdown、HTML、TXT、JSON への書き出しに対応 |

## ハイライト

- **システム性能** — [RamFlow Linux](https://homesweetlove.github.io/work.html#ramflow-linux)（Rust、cgroup v2）は、8 つの VM 構成で 160 の対応ブロックにわたり CPU スケジューリング方針を比較します。[RamFlow Windows](https://homesweetlove.github.io/work.html#ramflow)（C# / .NET、WPF）はバックグラウンドプロセスの優先度を下げてフォアグラウンドアプリを保護します。合成負荷の競合下で、Chrome と VS Code のタスクにおける p95 レイテンシの中央値は 45–49% 低下し、バックグラウンドのスループットは約 60% 低下しました。
- **ML ツール** — [TorchClinic](https://homesweetlove.github.io/work.html#torchclinic)（Python、PyTorch）はモジュールごとの実行時間、メモリ、活性化をプロファイルします。1 台の NVIDIA GB10 で 8 つのアーキテクチャにわたり、実行時間の少なくとも 10% を占める注入ボトルネックの 90% を検出し、無害な 197 件では偽陽性は 0 件でした。
- **AI エージェントとセキュリティ** — [Test Failure Triage Agent](https://homesweetlove.github.io/work.html#triage)（Python、Sentry）は、模擬エージェントの反復呼び出し失敗を追跡し、修正を検証します。資格情報ページは、間接プロンプトインジェクションに関する Sentry Agent Tracing Challenge の記事へリンクしています。
- **研究** — [sEMG 肘角度推定](https://homesweetlove.github.io/work.html#semg): 30 名の参加者の公開データを用い、表面 EMG からの連続回帰と知識蒸留を継続中です。開発用交差検証のみで、独立した試験は未実施です。
- **プロダクト** — [Luma](https://homesweetlove.github.io/work.html#luma) は WinUI 3 / WebView2 のブラウザソースプレビュー、[Subject Japan](https://homesweetlove.github.io/work.html#subject-japan) はテスト署名済み ARM64 APK を含むオフラインファーストの Android 旅行アプリです。
- **二言語 UI** — 韓国語ブラウザには韓国語、それ以外には英語を表示し、KO/EN トグルで選択を上書きできます（`assets/i18n.js`）。ライトテーマとダークテーマに対応しています。
- **検索設定** — `robots.txt` はすべてのクローラを許可し `sitemap.xml` を指します。サイトマップには home、work、labs、resume、CV、credentials の各ページがあります。Google Search Console の検証ファイルがルートにあります。

注目プロジェクトは静的 HTML で手作業により選定しており、新しいリポジトリが自動追加されることはありません。一部のウィジェットは、公開 GitHub メタデータが利用できる場合にそれを読み取ります。

## 技術スタック

| 領域 | 用途 |
| --- | --- |
| HTML, CSS, vanilla JavaScript | すべてのページ。フレームワーク、バンドラ、サーバー側コードなし |
| GitHub Pages | `main` からのホスティングとデプロイ |
| JetBrains Mono (Google Fonts) | サイトの書体 |
| Python 3.12, Playwright 1.55.0, pypdf 6.1.1 | CI 検査: レイアウトのはみ出し、言語トグル、実験パネル、履歴書の印刷長 |
| GitHub Actions | HTML、assets、または検査スクリプトに触れるプッシュとプルリクエストで `Portfolio checks` ワークフローを実行 |

## ローカル開発

サイトを見るのにインストールやビルド手順は不要です。リポジトリのルートを HTTP で配信してください。

```bash
git clone https://github.com/homesweetlove/homesweetlove.github.io.git
cd homesweetlove.github.io
python -m http.server 8000
# open http://localhost:8000/
```

CI と同じブラウザ検査を実行します（スクリプトが `channel="chrome"` で Chromium を起動するため、Google Chrome が必要です）。

```bash
python -m pip install playwright==1.55.0 pypdf==6.1.1
python .github/scripts/check_portfolio.py
```

スクリプトは独自のローカルサーバーを起動し、`index`、`work`、`resume`、`cv`、`torchclinic` を 320、390、768、1366 px で検査したあと、スクリーンショットと resume/CV の PDF を `previews/` に書き出します。

公開するには `main` にコミットしてください。GitHub Pages はこのユーザーサイトのリポジトリを https://homesweetlove.github.io/ で配信します。

## リポジトリ構成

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

## 連絡先

- GitHub: [@homesweetlove](https://github.com/homesweetlove)
- LinkedIn: [homesweetlove](https://www.linkedin.com/in/homesweetlove/)
- 所在地: 韓国・ソウル
