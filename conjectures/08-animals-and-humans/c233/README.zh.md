[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/233)

# 猜想 #233：人类睡眠慢波期间神经元电流产生的磁场或可直接偏移 MRI 相位

<sub>英文原题：Magnetic fields from neuronal currents may directly shift MRI phase during human sleep slow waves</sub>

> **MRI 中的睡眠慢波** — 常规 MRI 扫描或许无需借助血流变化，即可直接捕捉睡眠大脑中的电活动。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#233`（`c233`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | 信号传导与生理学 |
| **数据模态** | 人类生物学 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 3 个数据来源（3 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Neuroscience · Mammals · Magnetic resonance imaging · sleep slow waves · simultaneous EEG-fMRI · neuronal current MRI · Healthy adult humans, non-REM sleep</sub>

## 成立意义

传统观点认为，功能性 MRI 仅能通过血流的延迟变化间接探测神经元活动。然而，神经元电流也会产生微弱的磁场。若该猜想成立，在睡眠期的慢速电活动波形（慢波）期间，该磁场会瞬间偏移图像相位——即 MRI 在记录图像亮度的同时所记录的信号角度。当将数小时的扫描数据与脑电图（EEG）对齐并取平均时，这种微弱的相位偏移便会显现出来。因此，常规 MRI 序列有望在睡眠大脑中直接捕捉到缓慢神经元电流的踪迹。

## 摘要

迄今为止，证明 MRI 能够探测神经元磁场的最佳证据或许来自离体龟小脑研究 <sup>[[1]](#ref-1)</sup>。在人类研究中，已有 MRI 文献报道了来自 δ 波和 θ 波的磁场 <sup>[[2]](#ref-2)</sup> 以及癫痫样棘波期间的信号变化 <sup>[[3]](#ref-3)</sup>，但关于 α 波的结果存在矛盾 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。一项自旋锁定（spin-lock）研究也报告了提示性证据（综述见 <sup>[[1]](#ref-1)</sup>）。如今，一项同步 EEG 与 3 特斯拉（3-tesla）MRI 的公开数据集表明，在非快速眼动（non-REM）睡眠期间，MRI 信号的相位（角度）与根据额叶 EEG 慢波所预测的磁场变化保持一致。在 10 名成年人中，测得的相位偏移估计为预测幅度的 0.67 倍；对同一数据集的另一项独立再分析在另外 5 名受试者中得出了相近的值（0.64）（图 1a、b）。与微弱磁场的预期表现一致，图像亮度并未随预测磁场变化，且相位在零延迟时与预测磁场的跟踪效果最佳。因此，慢波期间的神经元电流或许能够通过其产生的磁场直接使 MRI 相位发生偏移（图 1a）。

## 概览主图

![常规功能性 MRI 在数秒后通过血流引起的亮度变化观测神经元活动，而睡眠慢波可能通过其磁场在零延迟下偏转 MRI 相位角；柱状图显示在 10 名成年人及另外 5 名受试者中相位均跟踪预测磁场而亮度不跟踪，且相位不跟踪时间置换后的 EEG，从而排除了心跳或呼吸伪迹的解释。](figure.svg)

额叶睡眠慢波的神经元磁场可能使 MRI 相位（信号角度）发生偏移。(a) 功能性 MRI（fMRI）通常通过数秒后改变亮度的血流变化来探测神经元活动，而该磁场会在慢波期间瞬间使相位发生偏移（图中角度有所夸大，波形为理想化示意）。虚线标示假说或预测结果。(b) 柱状图展示了针对 EEG 预测磁场的回归斜率，其中 1 代表预测的偏移量。在 10 名成年人中，相位斜率为 0.67 ± 0.15（标准误），在同一数据集的另外 5 名受试者中为 0.64（95% 置信区间：0.39–0.88）。作为对照的图像亮度斜率为 −0.03 ± 0.04。(c) 在全部 15 名受试者中，使用同一时刻 EEG 时的相位斜率为 0.59（95% 置信区间：0.43–0.76），而使用时间置换 EEG（取自另一心动和呼吸周期同一时相的对照）时仅为 0.01 ± 0.02。若伪迹锁定于心跳或呼吸，在置换后仍应持续存在。运动和流体流动仍可能是引起该相位偏移的潜在原因。

## 计算证据

### 证据 1：10 名成年人在非快速眼动睡眠期的同步 EEG 与 MRI 显示，MRI 相位跟踪由额叶慢波预测的磁场。

慢波引起的任何相位偏移都将极为微弱，因此研究者对公开数据集中共计 39 小时的睡眠功能性 MRI 扫描进行了平均以期检出该偏移。研究假设存在一个简单的额叶电流源，据此从额叶 EEG 预测慢波的磁场，并将相位对该预测值进行回归。所得斜率表示实测偏移量占预测偏移量的比例。在样本拆分分析中，用于开发该方法的 7 名成年人的斜率为 0.56 ± 0.05（图 2）。将该模型原封不动地应用于留出的 3 名成年人时，斜率为 0.48 ± 0.05，说明这一关联可推广至建模数据之外。经进一步校正后，对全部 10 名成年人的最终分析得出斜率为 0.67 ± 0.15（图 2）。在针对留出组受试者的 6 项检验中，该偏移也表现出符合预期的特征。特别是，它正如磁场效应所应有的那样在零延迟处达到峰值，而紧随慢波之后出现的血流动力学和脑脊液振荡 <sup>[[6]](#ref-6)</sup> 则会滞后数秒。综上所述，斜率与时间特征均支持在这些记录中存在锁定于慢波的相位偏移。

![位于 0（无 MRI 相位偏移）与 1（EEG 预测偏移）之间的柱状图显示，7 名建模组成年人的斜率为 0.56，3 名留出组成年人为 0.48，全部 10 人为 0.67。](figures/ev-phase-chart.svg)

MRI 相位跟踪由额叶 EEG 慢波预测的磁场。EEG 与 MRI 在睡眠期间同步记录。回归斜率表示实测偏移量占预测偏移量的比例。用于方法开发的 7 名成年人斜率为 0.56 ± 0.05，3 名留出组成年人为 0.48 ± 0.05，经过进一步校正后全部 10 名成年人为 0.67 ± 0.15。误差棒表示标准误，其中前两组仅涵盖扫描仪噪声。留出组的相位偏移在零延迟处达到峰值，但并非特异于额叶电流源。

> **局限性与注意事项（Limitations）**：与预测磁场存在相关性并不能确定该相位偏移的来源。一个平滑的白质电流分布图即可解释留出组成年人中的大部分斜率，使额叶电流源仅余 0.10 ± 0.11。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：OpenNeuro ds005127；同步睡眠 EEG；整夜睡眠 fMRI
- **输入（Inputs）**：OpenNeuro 数据集 ds005127 提供了 10 名健康成年人的同步 61 导联 EEG 与 3 特斯拉 MRI 数据（采用常规序列，并由数据集作者从原始线圈数据重建相位图像）。每位受试者在扫描仪中睡眠两晚，共计产生 39 小时的可用非快速眼动（non-REM）睡眠数据。
- **方法（Method）**：将 MRI 相位对自定义程序根据额叶 EEG 慢波预测的磁场进行回归分析。利用呼吸引起的图像位移对符号方向进行了独立于慢波的核查。样本拆分分析、针对留出组的 6 项检验以及另外 570 项检验均已预先指定。上述额外检验复用了已经观测过的数据，而最终分析中的校正则属于事后分析（post hoc）。
- **输出（Outputs）**：获得了 7 名建模组成年人、3 名留出组成年人以及最终分析中全部 10 名成年人的相位斜率及其标准误。

</details>

### 证据 2：对同一数据集的另一项独立再分析在另外 5 名受试者中发现了相同的相位偏移，并排除了锁定于心跳或呼吸的伪迹。

该再分析在原有 10 名成年人的基础上增加了 5 名受试者，并采用不同的源电流模型根据 EEG 预测磁场。在这 15 名受试者中，MRI 相位再次跟踪预测磁场，斜率为 0.59（95% 置信区间：0.43–0.76；图 3）。仅针对新增的 5 名受试者也得出了相近的斜率 0.64（0.39–0.88），且在采用原分析的额叶电流源模型时该结果依然成立。然而，如果心跳或呼吸在同一时刻同时干扰了 EEG 和 MRI 相位，也可能产生这种关联。为检验这一可能性，研究者将每次扫描期间记录的 EEG 替换为来自另一心动和呼吸周期同一时相的 EEG。若存在每个周期都会重复出现的伪迹，在进行这种 EEG 置换后该伪迹应依然存在。然而结果却显示，斜率从 0.59 降至 0.01 ± 0.02，这正符合锁定于慢波的相位偏移的预期（图 1c、图 3）。

![小波形图显示置换后的 EEG 与当前扫描处于心跳和呼吸周期的同一时相但不包含其慢波；柱状图显示新增 5 名受试者的斜率为 0.64，全部 15 人为 0.59，而采用置换 EEG 时斜率降至 0.01（若存在心跳或呼吸伪迹，斜率本应持续存在）。](figures/ev-replication-chart.svg)

对同一数据集的再分析在另外 5 名受试者中发现了 MRI 相位偏移，并排除了锁定于心跳或呼吸的伪迹。左侧理想化波形展示了置换 EEG 对照，其取自另一心动和呼吸周期的同一时相。右侧柱状图展示了 MRI 相位对 EEG 预测磁场的回归斜率。新增受试者的斜率为 0.64（95% 置信区间：0.39–0.88），全部 15 名受试者为 0.59（0.43–0.76）。置换 EEG 得到的斜率为 0.01 ± 0.02，而锁定于心跳或呼吸的伪迹理应使斜率保持不变（虚线柱）。但锁定于慢波自身的伪迹仍有可能存在。

> **局限性与注意事项（Limitations）**：EEG 置换无法排除锁定于慢波自身（例如微小体动）的伪迹。所有睡眠数据均来自同一台扫描仪及同一种扫描序列类型，因此缺乏独立研究中心的重复验证。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：OpenNeuro ds005127；同步睡眠 EEG；清醒视觉 fMRI
- **输入（Inputs）**：该再分析使用了 OpenNeuro ds005127 中 15 名受试者的同步 EEG 和 3 特斯拉 MRI 数据。在清醒人群中的检索仅使用了功能性 MRI 数据。
- **方法（Method）**：分别在全部 15 名受试者及新增 5 名受试者中将 MRI 相位对 EEG 预测磁场进行回归，并使用置换后的 EEG 重复该回归分析。在一侧大脑半球幅度更大的慢波（偏侧化慢波）被用于检验体动影响。
- **输出（Outputs）**：获得了全部 15 名受试者、新增 5 名受试者、EEG 置换对照以及偏侧化慢波对应的斜率及其不确定度。

</details>

### 证据 3：在 10 名成年人中作为对照分析的 MRI 幅度图像表明，图像亮度并不跟踪预测磁场。

在对最初 10 名成年人的最终分析中，图像亮度对预测磁场的回归斜率为 −0.03 ± 0.04，而相位的斜率为 0.67 ± 0.15（图 4）。这种反差符合微弱神经元磁场的预期，尽管有一项建模研究预测亮度变化最高可达数个百分点且相位偏移可能相互抵消 <sup>[[7]](#ref-7)</sup>。另外两项检验在 15 名受试者中利用精细源模型（从所有 EEG 导联估算脑内电流）更直接地探讨了其成因。首先，相位应当仅沿 MRI 所敏感的那一个方向跟踪神经元磁场。结果确实显示，该敏感方向上的斜率（1.43 ± 0.12）远大于另外两个非敏感方向上的斜率（0.14 ± 0.10 与 0.20 ± 0.06）。其次，与电流成正比的磁场应当在每个波形的正负两个半波期间均引起相位偏移，而实测相位也确实跟踪了这两个半波。负半波的斜率是正半波的 1.4 倍，这与根据未滤波 EEG 预测的 1.2 倍比值相近。综合来看，这些结果与神经元磁场效应相吻合。

![在先降后升的预测磁场下，相位指针随之摆动而脑图像保持亮度恒定；在代表预测偏移量 1 的虚线柱下方，实线柱显示 10 名成年人中 MRI 相位的斜率为 0.67 ± 0.15，而作为对照的亮度斜率为 −0.03 ± 0.04。](figures/ev-specificity-chart.svg)

在 10 名睡眠成年人中，MRI 相位（信号角度）跟踪根据 EEG 预测的磁场，而作为对照的图像亮度（信号幅度）则不然。左侧理想化示意图展示了磁场、相位和亮度随时间的变化（其中角度有所夸大）。右侧实线柱显示对预测磁场进行回归得到的斜率（± 不确定度）：相位为 0.67 ± 0.15，亮度为 −0.03 ± 0.04。虚线柱标示预测的相位偏移（斜率为 1）。仅相位发生偏移符合微弱神经元磁场的预期，但流体流动或微小体动也可能产生类似效应。

> **局限性与注意事项（Limitations）**：亮度对照无法区分神经元磁场与流体流动或微小体动。观测中还存在一个幅度大得多、类似体动的相位梯度随慢波变化，且最严格的伪迹控制检验在留出组成年人中未得出定论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：OpenNeuro ds005127；同步睡眠 EEG；整夜睡眠 fMRI
- **输入（Inputs）**：对照分析使用了最初 10 名成年人（包括 3 名留出组受试者）的 EEG、相位图像和幅度图像，以及同一数据集（OpenNeuro ds005127）中 15 名受试者的记录。
- **方法（Method）**：将图像亮度对额叶电流源产生的磁场进行回归，并针对每个磁场方向及每个半波分别拟合相位。除额叶电流源外（其非敏感前后方向与敏感方向上的磁场在形态上相似但符号相反），非敏感方向均作为阴性对照。15 名受试者的分析是在已知最初 10 人结果之后才制定的，且精细源模型是在这 10 人中的 7 人数据上调参的。进一步分析（15 名受试者、64 小时睡眠）使用全部 EEG 导联来预测磁场，未对图像进行拟合。最严格的对照使用了多种伪迹回归变量的组合。
- **输出（Outputs）**：分析得出了全部 10 名成年人及 3 名留出组受试者的亮度斜率、各磁场方向的拟合强度，以及每个半波的相位斜率。

</details>

### 证据 4：每位睡眠者个体化的功能网络图谱比平均图谱能更准确地预测相位偏移，且清醒受试者在看到字母后也出现了相关的相位偏移。

慢波在头皮表面看起来十分平滑，但其电流可能沿着功能网络传导，而不同人的功能网络空间布局存在差异。在患者中，即便处于深睡眠期，直接记录自大脑皮层的慢电位相关性模式也与自发功能性 MRI 信号相似 <sup>[[8]](#ref-8)</sup>。为检验电流是否沿功能网络分布，研究者结合 EEG 与每位受试者自身的功能网络图谱，预测了磁场的精细空间结构。在最初的 10 名成年人中，实测相位偏移为预测值的 0.61 倍（95% 置信区间：0.47–0.74）。当将两种图谱同时纳入拟合时，个体化自身网络图谱的斜率为 0.57，而其他受试者平均网络图谱的斜率仅为 0.12（图 5a）。在新增的 5 名受试者中，仅使用自身网络图谱得出的斜率为 0.64（0.51–0.77）。对同一批受试者的另一项独立分析也发现了这一关联（0.44 ± 0.06；15 人中有 14 人呈正相关）。睡眠中的相位偏移在皮层沟回两侧壁上还呈现相反的符号，仿佛电流在每一侧沟壁内部环流。在另外 4 台扫描仪上接受无 EEG 扫描并观看字母的清醒受试者中也出现了这一模式。该模式在字母呈现后半秒内即出现（图 5b），而血流反应则在 4 秒时才达到峰值。在 119 名受试者中，有 93 人的该模式符号一致，且在另外 79 名受试者中具有相近的强度。因此，在清醒人群中，MRI 相位同样可能携带着皮层电流的踪迹。

![两组柱状图显示，受试者自身功能网络对 MRI 相位偏移的预测优于平均网络，且清醒成年人在观看字母后也出现相关偏移，不过另一项磁场模型未发现类似偏移。](figures/ev-networks-chart.svg)

受试者自身网络比平均网络更准确地预测了 MRI 相位偏移（事后分析）。(a) 将两者共同拟合时，10 名睡眠者的斜率分别为 0.57（自身网络）和 0.12（平均网络）。仅用自身网络时斜率为 0.61，在另外 5 名受试者中为 0.64。(b) 在清醒成年人中，一种相关模式在字母出现前测得每 1% 亮度变化对应 33 µV·mm，而在字母出现后 0.1–0.4 秒达到 345。在 0.1–0.9 秒内，该数值分别为 329（119 名成年人）和 324（另外 79 名成年人）。另一项磁场模型在 61 名留出组成年人中未发现类似偏移。须线表示 95% 置信区间。

> **局限性与注意事项（Limitations）**：功能网络检验是在已知最初 10 名成年人结果后才选定的。采用其他磁场模型对同一批字母任务扫描数据进行的分析结果存在分歧，其中一项分析在 61 人的留出组中未发现类似偏移。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：整夜睡眠 fMRI；同步睡眠 EEG；清醒视觉 fMRI
- **输入（Inputs）**：睡眠分析使用了来自最初 10 名成年人和新增 5 名受试者的同步 EEG 与 3 特斯拉 MRI 数据（ds005127）。字母任务仅使用了来自另外 4 台 3 特斯拉扫描仪上 198 名清醒成年人的功能性 MRI 数据（ds008792）。
- **方法（Method）**：根据图像亮度的相关性绘制功能网络图谱，并将 MRI 相位对基于这些图谱和 EEG 预测的磁场进行回归。该网络检验属于事后分析（post hoc）。针对字母任务，磁场是根据图像亮度对字母产生响应的皮层沟回折叠形态预测的。分析代码在新增的 5 名睡眠者以及建模阶段未曾见过的 79 名清醒受试者数据上进行了独立重跑。
- **输出（Outputs）**：分析得出了每位受试者自身网络与平均网络对应的相位斜率，以及皮层沟回中该模式的强度、符号及时间动态特征。

</details>

## 潜在后续研究方向

*如果睡眠人脑中慢波的磁场确实会使 MRI 相位发生偏移……*

1. **各脑区的慢波电流是否决定了其自身血流反应的幅度？** 血流波动可能有助于清除睡眠大脑中的代谢废物，但其调控机制尚无定论。在人类中，神经慢波先于与脑脊液流动相耦合的血流振荡出现 <sup>[[6]](#ref-6)</sup>，然而全脑觉醒信号也可能同时触发这三者。在猴视觉皮层中，血流反应以位点特异性的方式跟踪局部电活动 <sup>[[9]](#ref-9)</sup>；而在人脑各脑区内，血流反应或许会随着引起 MRI 相位偏移的电流增强而增大。这种耦合可能意味着各脑区的慢波有助于调控其自身的液体交换。
2. **外侧沟附近起源的慢波是始于深埋的脑岛，还是始于其上覆皮层？** 慢波的起源位置或可揭示是什么促使大脑皮层进入深睡眠。在人类中，头皮记录到的慢波更常起源于前额叶区域 <sup>[[10]](#ref-10)</sup>，但 EEG 建模却在外侧沟——即掩盖脑岛的皮层褶皱——周围发现了弥散的起源热点 <sup>[[11]](#ref-11)</sup>。在离体龟小脑中曾用于指示电流流向 <sup>[[12]](#ref-12)</sup> 的平均 MRI 相位可在脑深部进行测量，因此有望揭示脑岛电流是否早于上覆皮层电流出现。这种先后顺序可能意味着感知身体状态的脑岛参与启动了慢波。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Roth 2023, Sensors. “Can MRI Be Used as a Sensor to Record Neural Activity?” This review judged the isolated turtle cerebellum study possibly the best evidence yet for direct neuronal current detection. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9918955/)
2. <a id="ref-2"></a>Chow et al. 2021, IEEE Access. “Investigating the Axonal Magnetic Fields Corresponding to Delta and Theta Waves in the Human Brain Using Direct Detection MRI.” In 3-tesla echo-planar scans of 15 volunteers with closed eyes, the authors reported the magnetic fields of delta and theta waves. [Link](https://doi.org/10.1109/access.2021.3120711)
3. <a id="ref-3"></a>Sundaram et al. 2010, Magnetic Resonance in Medicine. “Fast human brain magnetic resonance responses associated with epileptiform spikes.” Reported MRI phase and magnitude changes concurrent with EEG spikes in epilepsy. [Link](https://doi.org/10.1002/mrm.22561)
4. <a id="ref-4"></a>Konn et al. 2004, Magnetic Resonance Imaging. “Initial attempts at directly detecting alpha wave activity in the brain using MRI.” The study made initial attempts to detect alpha wave activity in the human brain directly with MRI, and its data were consistent with detection in three of four people. [Link](https://doi.org/10.1016/j.mri.2004.10.012)
5. <a id="ref-5"></a>Mandelkow et al. 2007, NeuroImage. “Heart beats brain: The problem of detecting alpha waves by neuronal current imaging in joint EEG–MRI experiments.” Simultaneous EEG and MRI showed no sign of alpha waves, and heartbeat artifacts affected both signals. [Link](https://doi.org/10.1016/j.neuroimage.2007.04.034)
6. <a id="ref-6"></a>Fultz et al. 2019, Science. “Coupled electrophysiological, hemodynamic, and cerebrospinal fluid oscillations in human sleep.” Simultaneous EEG and accelerated fMRI in sleeping humans showed neural slow waves during NREM sleep were followed by hemodynamic oscillations coupled to macroscopic CSF flow waves. [Link](https://doi.org/10.1126/science.aax5440)
7. <a id="ref-7"></a>Xue et al. 2006, NeuroImage. “Direct MRI detection of neuronal magnetic fields in the brain: Theoretical modeling.” Modeled MRI magnitude and phase changes from the magnetic fields of synchronously active dendrites and axons. [Link](https://doi.org/10.1016/j.neuroimage.2005.12.041)
8. <a id="ref-8"></a>He et al. 2008, Proceedings of the National Academy of Sciences. “Electrophysiological correlates of the brain's intrinsic large-scale functional architecture.” Slow cortical potentials recorded on the human brain had a correlation structure similar to that of spontaneous fMRI fluctuations across wakefulness, slow-wave sleep, and REM sleep. [Link](https://doi.org/10.1073/pnas.0807010105)
9. <a id="ref-9"></a>Logothetis et al. 2001, Nature. “Neurophysiological investigation of the basis of the fMRI signal.” In monkey visual cortex, local field potentials gave a better estimate of the blood-oxygen MRI response than did multiunit spiking. [Link](https://doi.org/10.1038/35084005)
10. <a id="ref-10"></a>Massimini et al. 2004, Journal of Neuroscience. “The Sleep Slow Oscillation as a Traveling Wave.” In high-density EEG of sleeping humans, slow oscillations originated more frequently in prefrontal–orbitofrontal regions and traveled over the scalp from front to back. [Link](https://doi.org/10.1523/jneurosci.1318-04.2004)
11. <a id="ref-11"></a>Murphy et al. 2009, Proceedings of the National Academy of Sciences. “Source modeling sleep slow waves.” Source modeling of high-density EEG found that individual slow waves had distinct cortical origins, which together formed diffuse hot spots centered on the lateral sulci. [Link](https://doi.org/10.1073/pnas.0807933106)
12. <a id="ref-12"></a>Sundaram et al. 2016, NeuroImage. “Direct neural current imaging in an intact cerebellum with magnetic resonance imaging.” In stimulated, isolated turtle cerebellum, MRI phase shifts matched the time course of local field potentials, and the distribution of neuronal current was estimated from an averaged phase map. [Link](https://doi.org/10.1016/j.neuroimage.2016.01.059)

## 公开数据来源与 Accession

### 整夜睡眠 fMRI

健康成年人睡眠期间采集的带有相位图像的整夜 3 特斯拉 fMRI 扫描序列

**公开 Accession**：[`ds005127`](https://openneuro.org/datasets/ds005127)

### 同步睡眠 EEG

在同一整夜扫描期间同步记录的 61 导联 EEG 数据，附带睡眠分期信息

**公开 Accession**：[`ds005127`](https://openneuro.org/datasets/ds005127)

### 清醒视觉 fMRI

无 EEG 的清醒期字母任务 fMRI 数据；其中 61 人作为留出组

**公开 Accession**：[`ds008792`](https://openneuro.org/datasets/ds008792)

### 致谢

谨此致谢由 Czech-BioImaging 大型研究基础设施项目（LM2023050）支持的 CEITEC 核心设施 MAFIL，感谢其为获取本页面所展示的科学数据提供的支持。

### 致谢

整夜睡眠 fMRI：Picchioni、Duyn 与 de Zwart（CC BY 4.0 协议），doi:10.18112/openneuro.ds005127.v2.0.3；数据提交者论文：doi:10.1016/j.jneumeth.2018.09.019。

## 相关猜想推荐

- **[#273 — 人类缺失的五个内耳毛细胞基因可能在其他哺乳动物中反复共同丢失](../../08-animals-and-humans/c273/README.zh.md)** ([English](../../08-animals-and-humans/c273/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#22 — 鲨鱼中的大多数嗅觉受体可能属于一个很大程度上被忽视的 GPR139 样家族](../../08-animals-and-humans/c022/README.zh.md)** ([English](../../08-animals-and-humans/c022/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#281 — 一种常见的人类移码变异可能减少并缩短肌肉蛋白肌钙腔蛋白的长型亚型](../../08-animals-and-humans/c281/README.zh.md)** ([English](../../08-animals-and-humans/c281/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#237 — 弱选择或基因转换可能在部分拟杆菌目（<i>Bacteroidales</i>）中维持双圈 DNA 序列周期性](../../05-genome-rearrangement/c237/README.zh.md)** ([English](../../05-genome-rearrangement/c237/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 43.1 KB | `71cf5050f93f7f23…` |
| [`figures/ev-networks-chart.svg`](./figures/ev-networks-chart.svg) | 证据/实验配图 | 15.1 KB | `a25f2c53b360b138…` |
| [`figures/ev-phase-chart.svg`](./figures/ev-phase-chart.svg) | 证据/实验配图 | 13.7 KB | `a6566a33b9923afd…` |
| [`figures/ev-replication-chart.svg`](./figures/ev-replication-chart.svg) | 证据/实验配图 | 21.2 KB | `4e025463cac6085c…` |
| [`figures/ev-specificity-chart.svg`](./figures/ev-specificity-chart.svg) | 证据/实验配图 | 23.1 KB | `f804e77b6c7d99bb…` |
| [`share.png`](./share.png) | 分享预览卡 | 49.2 KB | `35fd1a04cac4a752…` |

</details>

## 学术引用格式

Claude (2026). *Magnetic fields from neuronal currents may directly shift MRI phase during human sleep slow waves* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/233

```bibtex
@misc{cc_233_2026,
  author = {Claude},
  title = {{Magnetic fields from neuronal currents may directly shift MRI phase during human sleep slow waves}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/233}
}
```
