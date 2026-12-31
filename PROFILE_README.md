# i_so_free · @homesweetlove

Computer science undergraduate and student researcher at Daegu Catholic University. I study how CPU scheduling affects response time and how to find bottlenecks in PyTorch models.

대구가톨릭대학교 컴퓨터공학과 학부연구생입니다. 운영체제의 자원 관리와 딥러닝 모델 진단을 연구하고, 표면근전도로 팔꿈치 각도를 추정하는 실험을 진행하고 있습니다.

[Portfolio](https://homesweetlove.github.io/) · [Case studies](https://homesweetlove.github.io/work.html) · [Resume](https://homesweetlove.github.io/resume.html) · [CV](https://homesweetlove.github.io/cv.html) · [LinkedIn](https://www.linkedin.com/in/homesweetlove/)

## Selected work

| Project | What I tested | Explore |
| --- | --- | --- |
| [TorchClinic](https://github.com/homesweetlove/torchclinic) | Which PyTorch layers slow a model down? | [ResNet-18 CPU report](https://homesweetlove.github.io/torchclinic.html) |
| [RamFlow Linux](https://github.com/homesweetlove/RamFlow_Linux) | How do CPU groups affect Chrome latency? | [Compare 8 VM configurations](https://homesweetlove.github.io/work.html#ramflow-linux) |
| [RamFlow Windows](https://github.com/homesweetlove/RamFlow_Windows) | What do background jobs give up for a faster foreground app? | [English and Korean reports](https://github.com/homesweetlove/RamFlow_Windows/tree/main/paper) |
| [Surface EMG](https://github.com/homesweetlove/semg_kd.lab) | Can smaller models estimate elbow angle more accurately with a teacher? | [Compare 6 models](https://homesweetlove.github.io/work.html#semg) |
| [Test Failure Triage](https://github.com/homesweetlove/test-failure-triage-agent) | Why did a simulated agent keep calling the same failing tool? | [Compare traces](https://homesweetlove.github.io/test-failure-triage-agent/) |
| [Subject Japan](https://github.com/homesweetlove/Subject-Japan) | How can travelers ask for sizes offline? | [App screenshots](https://homesweetlove.github.io/work.html#subject-japan) |

<details>
<summary>Measurements, limitations and source data</summary>

### [TorchClinic](https://github.com/homesweetlove/torchclinic) · Python, PyTorch

A profiler that measures module time, memory and activation statistics, then ranks possible optimizations by the strength of the evidence. Across eight architectures on one NVIDIA GB10, the detector found **90% of injected bottlenecks costing at least 10% of runtime**. It flagged none of 197 harmless cases. Hook overhead and fused Transformer paths limit what it can measure.

[Run the example](https://github.com/homesweetlove/torchclinic#quick-start) · [Technical report](https://github.com/homesweetlove/torchclinic/blob/main/docs/technical_report.md) · [v0.1.0 and raw data](https://github.com/homesweetlove/torchclinic/releases/tag/v0.1.0)

### RamFlow · Rust, C# and operating systems

How much responsiveness can a foreground app gain when selected background jobs yield CPU time?

- **[Linux](https://github.com/homesweetlove/RamFlow_Linux)** uses run-queue delay and CPU cgroup membership to choose between task and session controls. The [Chrome study](https://github.com/homesweetlove/RamFlow_Linux/blob/main/docs/evidence/2026-11-26-cgroup-scaling/README.md) recorded 38,400 operations in 160 paired blocks across eight configurations on one Hyper-V host.
- **[Windows](https://github.com/homesweetlove/RamFlow_Windows)** restores priorities when contention ends. In a [single-PC study](https://github.com/homesweetlove/RamFlow_Windows/blob/main/docs/REAL_APP_STUDY.ko.md) under synthetic load, median block-level p95 latency fell **45–49%** across four Chrome and VS Code workflows. Background throughput fell about 60%.

### [Surface EMG and elbow-angle estimation](https://github.com/homesweetlove/semg_kd.lab) · Python

Compared large teachers with directly trained and distilled students across six model families. On 30 participants in development cross-validation, GRU had the lowest distilled MAE (18.155°). Transformer showed the largest improvement over direct training (0.362°). Independent testing is pending.

[English overview](https://github.com/homesweetlove/semg_kd.lab/blob/main/README.en.md) · [Results](https://github.com/homesweetlove/semg_kd.lab/tree/main/results/six-family) · [Recompute the tables](https://github.com/homesweetlove/semg_kd.lab/blob/main/docs/REPRODUCIBILITY.md)

</details>

<details>
<summary>More public projects</summary>

- [MusicCut](https://github.com/homesweetlove/MusicCut) — Android multitrack editing, DSP and optional on-device stem separation.
- [Luma](https://github.com/homesweetlove/Luma) — WinUI 3 and WebView2 browser preview with user-approved automation.
- [YeaAnBus](https://github.com/homesweetlove/YeaAnBus-OpenSource) — Android transit information for Andong and Yecheon.
- [IDEONQ Clinic](https://github.com/homesweetlove/ideonq-clinic) — [interactive demo](https://ideonq-clinic.vercel.app) with synthetic records.
- [Daily IT News](https://github.com/homesweetlove/Daily_IT_News) — [Korean articles and English translations](https://github.com/homesweetlove/Daily_IT_News/blob/main/news/en/README.md).
- [Payroll Manager](https://github.com/homesweetlove/payroll-manager) — attendance processing and spreadsheet exports.
- [Club Recruitment](https://github.com/homesweetlove/club_recruitment) — club introduction, recruitment and study archive.

</details>

## Certifications & badges

54 credentials — 46 with a public verification link — covering AI, security, data, developer certifications, industry academies and drone licences. Every certificate is issued to Bonggeun Jung.
AI·보안 수료증·배지와 데이터·개발 자격, 산업 아카데미, 드론 자격 54종(공개 검증 링크 46종)입니다.

| Provider | Credential | Result | Verify |
| --- | --- | --- | --- |
| Cisco Networking Academy | Introduction to Cybersecurity (Ver. 3.0) | Final exam 100% | [Credly](https://www.credly.com/badges/049beea4-505a-40ca-91ea-8941c2bd9a89/public_url) |
| APIsec University | Building Security into AI | 20/20 (100%) | [Credly](https://www.credly.com/badges/18eca4e1-da8f-4f8e-851c-fcc9600e1bfa/public_url) |
| APIsec University | OWASP API Security Top 10 | Quizzes 100% | [Credly](https://www.credly.com/badges/3bf7add5-548d-4ca5-b447-b42b435469e8/public_url) |
| APIsec University | API Security Fundamentals '25 | Final exam 20/20 | [Credly](https://www.credly.com/badges/cfeffb60-abe9-4a03-ada7-671e25ba4cbb/public_url) |
| APIsec University | Getting Started in API Pen-Testing | Module quizzes 100% | [Credly](https://www.credly.com/badges/27273fd2-effd-474a-bddb-10b8639296eb/public_url) |
| MongoDB University | Using Voyage Models with MongoDB | 10/10 (100%) | [Credly](https://www.credly.com/badges/c2eb19b4-ed69-4fe2-9a70-3d991064bed7/public_url) |
| OpenAI Academy | 9 course badges + 2 pathway certificates (Build with AI · Codex Pathway; Build With AI · OpenAI API Pathway) | Completed | [Wallet (11)](https://oaiacademy.credential.net/profile/bonggeunjung837823/wallet) |
| AI Security University | MCP Security Fundamentals | Passed | [Verify](https://aisec.university/verify/472dc810-f8f3-43ff-9b80-8d9e6dd7e16e) |
| AI Security University | LLM Security Fundamentals | Passed | [Verify](https://aisec.university/verify/37e8d27c-c13c-42d2-9de6-48ef523e74ee) |
| AI Security University | Managing Your Agentic Employees | 10/10 (100%) | [Verify](https://aisec.university/verify/ef0707ab-1b4c-4454-8fd4-3a84eeb24cda) |
| AI Security University | Introduction to AI Security | Passed | [Verify](https://aisec.university/verify/647caf16-c7e5-4210-bfce-74a9eb985b4b) |
| AI Security University | Zero Touch API Governance | Passed | [Verify](https://aisec.university/verify/9ac62c9f-81ed-4e3c-95f5-5b853da065fa) |
| AI Security University | AI Security for Everyone | Modules passed | [Verify](https://aisec.university/verify/f1d20914-a02e-407d-b923-b81f1a225682) |
| IBM SkillsBuild | Cybersecurity Fundamentals | Passed | [Credly](https://www.credly.com/badges/f09d3d7c-84dd-4bc8-b5c7-b674c503949a/public_url) |
| IBM SkillsBuild | AI Fundamentals: Foundations for Understanding AI | Passed | [Credly](https://www.credly.com/badges/885256e9-ea8c-4677-ac09-210fcba329d3/public_url) |
| AWS Training and Certification | AWS Knowledge: Cloud Essentials | Training badge | [Credly](https://www.credly.com/badges/98eafe8e-916b-42e9-b6f0-7aa95e0a816d/public_url) |
| AWS Training and Certification | AWS Knowledge: Serverless | Training badge | [Credly](https://www.credly.com/badges/c3e1abc0-ad82-4537-8614-4b81413081b0/public_url) |
| AWS Training and Certification | AWS Knowledge: Security Champion | Training badge | [Credly](https://www.credly.com/badges/e543f025-37bd-44c5-9a95-6ae758b91680/public_url) |
| AWS Training and Certification | AWS Knowledge: AI Driven Development Lifecycle Foundations | Training badge | [Credly](https://www.credly.com/badges/37400d5f-6f7c-41c3-b599-4ff8b7dc1a6b/public_url) |
| Securiti Education | AI Security & Governance Certification | 1.5 CPE | [Verify](https://education.securiti.ai/verification/150EB4BD8-150EB271F-14AC72E80/) |
| Neo4j GraphAcademy | Neo4j & Generative AI Certification | 50/50 (100%) | [Verify](https://graphacademy.neo4j.com/c/3a369f16-3b38-4e0b-8f97-ad083baf838c/) |
| Neo4j GraphAcademy | Neo4j Certified Professional | 77/80 (96.3%) | [Verify](https://graphacademy.neo4j.com/c/4c14a62b-ace3-42bf-992c-b43837cd963f/) |
| Neo4j GraphAcademy | Neo4j Graph Data Science Certification | 45/50 (90%) | [Verify](https://graphacademy.neo4j.com/c/35450746-60fb-4d61-85df-e5b547ac5ad1/) |
| appsec.training | Securing Agentic Systems | 8/8 labs (24/24 flags) · exam 100% | [Verify](https://app.appsec.training/verify/ASA-2026-GNFAJ4) |
| Applied AI Course | AI Cybersecurity | 20/20 (100%) | [Verify](https://www.appliedaicourse.com/blog/verify-certificate/?id=CYB-PCP6K3Q8) |
| Hugging Face | AI Agents Course · Unit 1: Fundamentals of Agents | 100% | [Certificate](https://huggingface.co/datasets/agents-course/certificates/resolve/main/certificates/xxibgoasis/2026-12-26.png) |
| Hugging Face | MCP Course · Unit 1: Fundamentals of MCP | 100% | [Certificate](https://huggingface.co/datasets/mcp-course/certificates/resolve/main/certificates/xxibgoasis/2026-12-26.png) |
| Kaggle Learn | Intro to Machine Learning | 13/13 | [Certificate](https://www.kaggle.com/learn/certification/jungbongegeun/intro-to-machine-learning) |
| EASA · Luxembourg Directorate of Civil Aviation (DAC) | EU Drone Operator Licence — A1/A3 Open Subcategory | Online training completed · valid through Dec 31, 2031 | [Verify](https://learningzone.eurocontrol.int/ilp/customs/Reports/DACUASComp/Certificate/Validation/22491336/?key=ceb5ab727ccc4368807af7f39af42019f0821802c91f98566fd74766bfdf3449) |
| FAA TRUST (Pilot Institute) | The Recreational UAS Safety Test | Completion certificate · token EASY29674140747 | Token only (FAA verifies on request) |
| Starbucks Global Academy (Starbucks × Arizona State University) | ASU CA100: Starbucks Coffee Academy 100 — Honor Certificate of Completion | Quiz 7 + final 100% (24/24) | [Certificate](https://courses.starbucksglobalacademy.com/certificates/0b48a7c7751d498dac131158fd240c13) · [Badge](https://courses.starbucksglobalacademy.com/badges/assertions/7fcb7aa3-7f1e-429c-95f1-4cb9eb46ce9f/) |
| Starbucks Global Academy (Starbucks × Arizona State University) | ASU CA300BC: Starbucks Coffee Academy 300: Brew and Craft — Honor Certificate of Completion | Final 100% | [Certificate](https://courses.starbucksglobalacademy.com/certificates/35188491cb7b468f96ccf75fe374d79f) · [Badge](https://courses.starbucksglobalacademy.com/badges/assertions/c980b983-5b7f-413b-b1e0-7d88825040c4/) |
| Starbucks Global Academy (Starbucks × Arizona State University) | ASU CA300OF: Starbucks Coffee Academy 300: Origin & Farmer Support — Honor Certificate of Completion | Final 100% | [Certificate](https://courses.starbucksglobalacademy.com/certificates/8a73e36bc2284adeac25fa61c87b8d58) |
| Starbucks Global Academy (Starbucks × Arizona State University) | ASU CA300RB: Starbucks Coffee Academy 300: Roast and Blend — Honor Certificate of Completion | Final 100% | [Certificate](https://courses.starbucksglobalacademy.com/certificates/c87f25b0a2b4424486c337c3bfa57227) · [Badge](https://courses.starbucksglobalacademy.com/badges/assertions/6f7db0e8-c700-4dd8-be23-df5e231accfa/) |
| The Global Health Network × University of Oxford | Introduction to Data Management for Clinical Research Studies | Final quiz 92% (pass 80%) · credential d9cb9c30-b9dd-4094-a097-3cdb46b2c4aa | Sign-in required (no public link) |
| Databricks Academy | Academy Accreditation — Generative AI Fundamentals | 100/100 · no expiry | [Verify](https://credentials.databricks.com/742143e3-2709-4417-a22d-ef8600ac70e4) |
| Databricks Academy | Academy Accreditation — Databricks Fundamentals | 100/100 · no expiry | [Verify](https://credentials.databricks.com/c0254915-c003-4782-8435-3c4c2bbbbf6f) |
| Apollo GraphQL (Apollo Odyssey) | Graph Developer – Associate Certification | Passed · does not expire | [Verify](https://www.apollographql.com/tutorials/certifications/22c385fa-b69a-4b39-afc6-90e03499efb6) |

Also completed without a public link: Google Skills — Introduction to Generative AI (badge); Claude Academy — Claude Code 101, Claude Code in action, Introduction to Model Context Protocol, Model Context Protocol: Advanced topics, Build an MCP server (badges confirmed by email); FAA TRUST — The Recreational UAS Safety Test (no public lookup page; the FAA verifies the token on request); The Global Health Network × University of Oxford — Introduction to Data Management for Clinical Research Studies (the member page requires sign-in).

[Credly profile (12 badges)](https://www.credly.com/users/bonggeun-jung) · [OpenAI Academy wallet (11 credentials)](https://oaiacademy.credential.net/profile/bonggeunjung837823/wallet) · [Portfolio credentials page](https://homesweetlove.github.io/credentials.html)

## Selected competitions & benchmarks

Confirmed public results. · 공개 확인된 참가·실측 기록입니다.

| Benchmark | Result | Evidence |
| --- | --- | --- |
| Sentry Agent Tracing Challenge (DEV Community) | Published submission, Inbox Dojo: an email agent (Qwen3-0.6B) queued an attacker email on 4 of 6 indirect prompt-injection attacks; spotlighting, context trimming and a deterministic policy gate cut that to 0 of 6, with 58.8% fewer prompt tokens (29,985 → 12,351) and p50 latency 4.27 s → 2.86 s | [DEV.to post](https://dev.to/homesweetlove/the-email-said-ignore-previous-instructions-my-agent-obeyed-sentry-showed-the-exact-span-where-1bk8) |
| FINAL-Bench CellOS-NeuroCore · Brain Teaching Challenge — T5 (Memory Transfer) | Personal best 94.544 — 5th of 43 participants (overall 43rd, 175.195 pts) | [Leaderboard](https://final-bench-cellos-neurocore.hf.space/) |
| FINAL-Bench ViKernel-RedTeam · AI Model Hacking Hackathon (Season 1) | 4,700 pts (47 Tier S) — tied 4th | [Benchmark](https://huggingface.co/spaces/FINAL-Bench/ViKernel-RedTeam) |
| CLIC 2027 — 8th Challenge on Learned Image Compression (Image CPU track, team DOUNOR) | Validation at 0.3 / 0.15 / 0.075 bpp: 31.43 / 28.67 / 25.89 dB PSNR, 36–38 s CPU decode | [Challenge](https://clic2027.compression.cc/) |
| CrunchDAO — DataCrunch Equity Market Neutral #2 | Registered; first valid runs submitted and active model `dounor-datacrunch2` selected (public out-of-sample score −0.00185) | [Competition](https://hub.crunchdao.com/competitions/datacrunch-2) |
