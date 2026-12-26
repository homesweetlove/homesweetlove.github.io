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
