[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/138)

# 猜想 #138：I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续

<sub>英文原题：A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome</sub>

> **病毒 RNA 中的候选内含子** — ORFan3 未在蘑菇 DNA 中发现，但与病毒 RNA 在 141 个不同位点相连，其中三分之二的位点紧随其预测靶序列之后。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#138`（`c138`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 真菌 (Fungi) |
| **研究主题** | RNA 加工, 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（58 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Splicing and RNA processing · Mobile genetic elements · Ribozymes · Introns and inteins · RNA viruses · RNA biology · Virology · group I intron · hypovirus · subviral RNA · Button mushroom, spruce-root fungus, hypoviruses</sub>

## 成立意义

I 组内含子是一类能够从转录本中自我剪接并可通过逆剪接插入其他 RNA 的催化性 RNA，但学界此前认为它们仅以 DNA 形式遗传。如果该猜想成立，在双孢蘑菇中发现的 RNA 分子 ORFan3 将成为一个例外。由于缺乏 DNA 拷贝，这种内含子将通过插入 RNA 病毒基因组并随其一同复制而存续。由此，RNA 基因组与 DNA 基因组一样，同样能够承载可移动内含子。

## 摘要

此前研究发现 ORFan3 与低毒力病毒 AbV2 发生融合（该融合曾被解释为可变剪接 <sup>[[1]](#ref-1)</sup>），并被描述为可能属于亚基因组 RNA <sup>[[2]](#ref-2)</sup>。RNA 融合也可通过逆剪接产生，即 I 组内含子插入至与其引导序列发生碱基配对的位点 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。序列比对现表明，ORFan3 的部分区域与这类内含子相似，且预测其引导序列靶向 G-C-U 三联体。在公共 RNA-seq 测序读长中，ORFan3 在 141 个位点与 AbV2 相连，其中 67% 直接紧随该三联体之后，而随机期望比例仅为 1.7%（图 1a、b）。然而，与传统内含子不同，在蘑菇基因组测序读长中并未检测到 ORFan3。相反，这些连接分子似乎是以 RNA 形式被复制的，因为病毒复制过程中产生的负链也包含连接位点，其中绝大多数存在于一种来自云杉根系的相关 RNA 与其对应低毒力病毒之间（图 1c）。因此，ORFan3 可能是一种仅以 RNA 形式存在并在 AbV2 基因组内复制的 I 组内含子（图 1a）。

## 概览主图

![典型 I 组内含子在宿主 DNA 中遗传，而未在蘑菇 DNA 中发现的 ORFan3 则被推测插入低毒力病毒 RNA 的 GCU 之后并随其一同复制；柱状图显示其 67% 的病毒连接位点紧随 GCU 之后（随机期望为 1.7%），且几乎所有侧翼长度足以定位的负链连接位点均与低毒力病毒相连。](figure.svg)

双孢蘑菇 ORFan3 可能是一种在低毒力病毒 AbV2 内复制的纯 RNA I 组内含子。（a）典型 I 组内含子以 DNA 形式遗传，经转录后发生自我剪接，并可通过逆剪接插入与其引导序列碱基配对的 RNA 中。ORFan3 具有预测的内含子折叠结构且在抽样蘑菇 DNA 测序读长中未检出，它可能插入 AbV2 RNA 并随其复制。实线轮廓表示观测到的特征，包括 ORFan3 与其他序列相接的各连接位点（分别观测到），虚线则表示推测或未检出的特征。RNA 折叠结构为示意图。（b）在与 ORFan3 相连的 141 个 AbV2 位点中，有 94 个（67%）直接紧随预测引导序列的靶标 GCU 之后，而基于序列组成随机期望的比例为 1.7%。（c）在病毒复制过程中合成的互补 RNA 负链上，21 个 ORFan3 连接位点比对至 AbV2，1 个未比对上。对于云杉根系中的一种相关 RNA，1,388 个负链连接位点比对至其低毒力病毒，7 个未比对上（末端过短无法定位者未计入）。

## 计算证据

### 证据 1：协变模型检索表明 ORFan3 的部分区域在序列和预测结构上均与 I 组内含子相似。

将 1,954 个核苷酸长的 ORFan3 RNA 与 Rfam 的 I 组内含子协变模型进行比对，该模型同时对保守碱基配对和一级序列进行打分。该模型匹配到 ORFan3 的第 136–597 位核苷酸（E 值低于 10⁻¹²），但未匹配到 100 条随机打乱序列中的任何一条。如果预测结构在进化上保守，其配对碱基在演化过程中也应发生协同变化。在不考虑配对信息的情况下将 ORFan3 与 30 个近缘序列进行多序列比对时，预测核心区 40 对碱基对中有 14 对确实呈现此类协变，其中 1 对为边缘显著协变（图 2）。综合来看，这些结果支持其具有 I 组内含子折叠结构。与低毒力病毒及其他部分 RNA 病毒中已知的自剪切核酶不同 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，具有该折叠结构的核酶能够催化 ORFan3 所推测的这类剪接反应。

![预测的 ORFan3 核心 RNA 结构示意图呈现 I 组内含子折叠，其中 14 对协变碱基对分布于 P3、P5、P6a、P6b、P7 和 P8 螺旋区。](figures/ev-fold-chart.svg)

预测的 ORFan3 核心区类似于 I 组内含子。该图展示了 Rfam I 组模型预测的 P3 至 P9 螺旋结构。在 40 对带框线标注的核心碱基对中，有 14 对在 ORFan3 及其近缘序列间发生协变，其中 1 对为边缘显著。P9 未进行协变检验。圆点标示 G·U 配对，箭头按 5′ 至 3′ 方向指示链走向。虚线圈代表未绘制区域，P2 与 P2.1 已省略。

> **局限性与注意事项（Limitations）**：仅凭预测结构无法证实剪接活性，该活性尚未在体外实验中得到验证。ORFan3 与该内含子模型的匹配处于临界水平，在一次检索中得分略高于 Rfam 阈值，而在另一次检索中略低于阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Rfam 协变模型；RNA 5′ 端文库
- **输入（Inputs）**：ORFan3 序列（1,954 个核苷酸）及 Rfam 的 I 组内含子协变模型。用于比对的 30 个近缘序列（其中 17 个为 DNA 拷贝），不包括云杉根系近缘序列。来自 <i>A. bisporus</i> 的 RNA 5′ 端测序文库。
- **方法（Method）**：ORFan3 源自一项探索性筛选，该筛选在约 400 个测序运行（runs）中检索于三个或以上位点与共存病毒相连的 RNA。通过两次独立检索将其与模型进行打分比对，并以 100 条随机打乱序列作为零假设对照。检查起始于其游离 5′ 端的测序读长，以确认是否存在剪接所添加的额外鸟苷。文献检索未发现任何自然且可遗传地靶向病毒 RNA 基因组的 I 组内含子报道，尽管工程改造的内含子可以将一段货物 RNA 剪接至此类基因组上 <sup>[[7]](#ref-7)</sup>。
- **输出（Outputs）**：每次检索的比特分（bit score）、E 值及匹配到的随机打乱序列数；协变核心碱基对数量，以及带有额外鸟苷的 5′ 端测序读长数量。

</details>

### 证据 2：蘑菇基因组测序读长未显示 ORFan3 若作为传统内含子本应具有的 DNA 拷贝。

研究者在宿主 DNA 中检索 ORFan3，以检验其是否如传统 I 组内含子那样由宿主基因组编码 <sup>[[8]](#ref-8)</sup>，或如某些类病毒元件那样仅以 RNA 形式存在 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。检索覆盖了双孢蘑菇 829 个 DNA 测序运行中约五分之一的碱基，结果仅发现 1 处短匹配（22 个核苷酸），而随机期望约有 4 处。其中两个已测序菌株已知含有 ORFan3 RNA，从而提供了更直接的检验机会。即便对这两个菌株的测序运行进行全量检索，也未发现与 ORFan3 连续匹配超过 19 个核苷酸的序列。早期一项研究同样未在蘑菇基因组中发现 ORFan3 <sup>[[1]](#ref-1)</sup>。一项测序深度低得多的进一步检索对云杉根系中发现的 ORFan3 近缘序列给出了相似结果，该序列的推定宿主为鹅膏菌属（<i>Amanita</i>）真菌。包含该真菌的 28 个 DNA 测序运行未产生任何匹配读长，而若存在 DNA 拷贝，预期应产生约 35 条匹配读长。这些结果不支持蘑菇中存在 ORFan3 的 DNA 拷贝，也不支持其近缘序列在推定宿主中存在物种层面的 DNA 拷贝。

> **局限性与注意事项（Limitations）**：DNA 起源的可能性仍不能排除，因为其他真菌基因组中存在完整的 ORFan3 样元件。ORFan3 在推测复制它的低毒力病毒中并未表现出固定插入位点，且其丰度与该病毒的相关性不如与其他三种 RNA 的相关性紧密 <sup>[[2]](#ref-2)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蘑菇 DNA 项目；鹅膏菌属（<i>Amanita</i>）DNA 测序运行
- **输入（Inputs）**：针对 ORFan3，使用了来自 829 个公共 <i>A. bisporus</i> DNA 测序运行的 502 Gb 数据，包括项目 PRJDB41039、PRJNA1106218 和 PRJEB98569。针对近缘序列，使用了来自其挪威采样点的 20 个 DNA 测序运行（121 Gb）以及来自其他地区且含有推定 <i>Amanita</i> 宿主的 8 个测序运行。
- **方法（Method）**：使用自定义程序在蘑菇 DNA 测序读长中检索 65 个 ORFan3 22-mer，并将短匹配数量与随机期望进行比较。对含有 ORFan3 RNA 的两个菌株的测序运行进行了全量检索，以寻找最长精确匹配。针对近缘序列，统计了含有其推定宿主的测序运行中的匹配读长数。
- **输出（Outputs）**：每个 DNA 测序运行中的匹配读长数、两个菌株中的最长精确匹配长度，以及 <i>Amanita</i> 宿主的合并测序覆盖度。

</details>

### 证据 3：相反，蘑菇 RNA-seq 测序读长显示 ORFan3 在众多位点与低毒力病毒 AbV2 相连，其中大多数位点为预测的逆剪接靶标。

插入病毒 RNA 会在 ORFan3 的两端各留下一个连接位点。在对 143 个公共 RNA-seq 测序运行的检索中，确实发现 ORFan3 的每一端均与 AbV2 相连，而该病毒在蘑菇样本中几乎总是与 ORFan3 伴随出现。这些连接位点比对至 141 个不同的病毒位点，其中 ORFan3 的 3′ 端在 123 个位点相连，5′ 端在 67 个位点相连（图 3）。如果 ORFan3 通过逆剪接插入——该过程选择与内含子引导序列配对的位点 <sup>[[3]](#ref-3)</sup>——那么连接位点应紧随其预测引导序列的靶标 G-C-U 之后。这一三联体直接位于 141 个位点中 94 个位点（67%）的前方，而随机期望比例为 1.7%。另有两项结果不支持无选择性的随机连接。首先，在 80 个测序运行中，病毒正义链与 205 个对照 RNA 正义链之间的连接并未明显偏好 G-C-U，且按各自 RNA 丰度校正后，其发生频率比 ORFan3 的连接低约 28,000 倍。其次，在一份同时含有 ORFan3 近缘序列的两个等位基因及其低毒力病毒两个毒株的云杉根系样本中，每个等位基因几乎专门与不同的病毒毒株相连。因此，这些连接位点难以用建库过程中产生的嵌合体来解释，而是展现出逆剪接所预期的位点偏好性。

![上方示意 ORFan3 与低毒力病毒 AbV2 中 G-C-U 的预测配对及其 5′ 端和 3′ 端连接（分别为 67 个和 123 个位点），下方柱状图显示 141 个不同位点中有 94 个直接紧随 G-C-U 之后，而随机期望为 1.7%。](figures/ev-joints-chart.svg)

ORFan3 RNA 主要在预测的逆剪接靶标处与低毒力病毒 AbV2 相连，逆剪接即内含子插入至与其引导序列发生碱基配对的位点。顶部圆点标示 ORFan3 引导序列与其靶标 G-C-U 之间的预测配对。示例测序读长代表在 143 个蘑菇 RNA-seq 测序运行中于 141 个不同病毒位点发现的连接，其中 67 个位点与 ORFan3 的 5′ 端相连，123 个与 3′ 端相连，部分位点为两端共有。下方柱状图显示 94 个位点（67%）直接紧随 G-C-U 之后（基于序列组成随机期望为 1.7%），而 47 个位点（33%）位于其他位置。

> **局限性与注意事项（Limitations）**：如果 ORFan3 是一种独立的卫星样 RNA，连接与模板转换同样可能产生这些连接位点 <sup>[[11]](#ref-11)</sup>。该靶向并非病毒特异性，因为 ORFan3 的 3′ 端也以类似的 G-C-U 偏好性与宿主 RNA 相连。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蘑菇 RNA-seq 项目；AbV2 参考序列；双孢蘑菇基因组
- **输入（Inputs）**：以 <i>A. bisporus</i> 名义保藏的公共 RNA 测序运行：143 个用于病毒连接分析（794 Gb，15 个项目），80 个用于与对照 RNA 比较，322 个用于共存分析（532 Gb，超过其碱基总量的四分之一）。在这 322 个运行中，对 102 个运行（14 个项目）同时检索了病毒与宿主连接。两个 AbV2 序列（参考序列 KY357507.1 及一条 11,028 个核苷酸的序列）以及宿主基因组组装 GCF_000300575.1、GCA_000300575.2 和 GCA_001682475.1。
- **方法（Method）**：在两项主要检索中对连接位点进行计数。143 个运行的检索采用预先设定的标准且仅覆盖病毒 RNA，而 102 个运行的检索同时覆盖宿主 RNA。后者要求与 ORFan3 末端有 18 个核苷酸匹配（最多允许 1 个错配），且紧邻一个比对上的 20 个核苷酸侧翼序列（最多允许 2 个错配）。此外，还在全量测序运行中统计了宿主 5′ 端连接。根据序列组成估算随机期望水平，并按项目统计两端共有的位点。在共存分析中，根据与 ORFan3 或 AbV2 的 22-mer 集合的匹配情况统计双端读长；判定在一个运行中检出需满足 ORFan3 至少 3 对双端读长、AbV2 至少 10 对双端读长。
- **输出（Outputs）**：ORFan3 各末端在病毒与宿主 RNA 上的连接位点（包括宿主 mRNA 上的一个 5′ 端连接位点 SRR35109405），连同读长计数及前置三联体；每个测序运行中 ORFan3 与 AbV2 的存在情况。

</details>

### 证据 4：链特异性 RNA-seq 在病毒负链上揭示了相似的连接位点，主要见于云杉根系真菌的一种 ORFan3 近缘序列，表明相连 RNA 被复制。

为检验相连的 RNA 是否被复制，研究者在负链（即病毒复制酶合成的互补 RNA）上检索了连接位点。大多数证据来自 ORFan3 的云杉根系近缘序列，该序列同样伴随一种低毒力病毒出现。在 9 个根系和土壤文库中，该近缘序列的 1,388 个负链连接位点比对至该病毒，仅 7 个比对至其他位置（图 4）（另有 24 个末端呈游离状态，222 个因过短而无法定位）。在这些链上，该近缘序列的两端也倾向于连接至相同的病毒位点，这正是插入事件所要求的特征。在其中一个文库中，与 5′ 端相连的 57 个位点中有 42 个同时也与 3′ 端相连，而随机期望仅约 20 个。ORFan3 本身在蘑菇 RNA 中产生的负链连接数量少得多，但同样几乎全部与病毒 RNA 相连（5′ 端 9 个连接中有 9 个，3′ 端 13 个连接中有 12 个）。然而，在其中一个文库里，单一病毒位点占该近缘序列连接读长的约 30%。尽管如此，ORFan3 及其近缘序列似乎均会连同病毒序列一起被复制。

![上方示意病毒复制酶将相连的正链复制为负链，下方柱状图显示对于 ORFan3 近缘序列，有 1,388 个负链连接位点与低毒力病毒相连，而未比对至该病毒的仅 7 个；对于 ORFan3，相应数字为 21 个对 1 个。](figures/ev-strands-chart.svg)

ORFan3 及其近缘序列似乎随低毒力病毒 RNA 一同被复制。顶部示意病毒复制酶被推测将相连的正链复制为互补负链。连接位点指 ORFan3 或其近缘序列与其他序列相接的位点。下方柱状图统计链特异性 RNA-seq 中侧翼长度足以定位的负链连接位点（合并 5′ 端和 3′ 端）。对于云杉根系近缘序列，在 9 个根系和土壤文库中，1,388 个连接位点比对至其低毒力病毒，7 个未比对上。对于 ORFan3，在 1 个双孢蘑菇文库中，21 个连接位点比对至其低毒力病毒，1 个未比对上。

> **局限性与注意事项（Limitations）**：反义链测序假象或链归属错误的读长可能模拟出复制现象。在其中一个文库中，游离 ORFan3 正链的数量是病毒的 23 至 30 倍，提示可能存在另一种聚合酶在扩增 ORFan3。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：云杉根系近缘序列文库；链特异性蘑菇文库
- **输入（Inputs）**：含有云杉根系近缘序列及其低毒力病毒的 9 个链特异性 RNA 文库，来自两个实验室的 8 份根系和土壤样本。根系文库 SRR10849351。1 个 <i>A. bisporus</i> 链特异性总 RNA 文库（SRR15044029），连同来自同一项目（PRJNA743905）的配套总 RNA 文库（SRR15044030）及 5′ 端文库（SRR15044023–25 和 SRR15044027）。公共污水 RNA 测序运行（PRJNA1247874，11 个运行；PRJNA771693，18 个运行）。
- **方法（Method）**：自定义程序按链方向对连接位点进行分类，并在最多允许 2 个错配的条件下比对 ORFan3 的 20 个核苷酸侧翼序列。对近缘序列的连接计数未采用盲法。共有位点的随机期望水平计算考虑了测序深度。链归属的对照包括蘑菇文库中的高丰度宿主基因以及根系和土壤文库中的管家基因。
- **输出（Outputs）**：按链方向、末端和文库分类的连接位点计数及前置三联体；各候选内含子及其病毒按链方向统计的测序覆盖度。

</details>

## 潜在后续研究方向

*如果双孢蘑菇 ORFan3 是一种在低毒力病毒基因组内复制的纯 RNA I 组内含子……*

1. **低毒力病毒是否会在物种间传播 ORFan3 样内含子并将其带入真菌基因组？** I 组内含子在物种间传播的途径尚不明确，而 RNA 病毒可能是被忽视的载体。部分真菌基因组含有 ORFan3 的近缘序列，它们或许由病毒从另一物种带入后再逆转录拷贝至 DNA 中。这两个步骤在真菌中均有先例：一种低毒力病毒可在两种栗疫病菌（<i>Cryphonectria</i>）之间传播 <sup>[[12]](#ref-12)</sup>，且双链 RNA 病毒的基因似乎已整合进入细胞核基因组 <sup>[[13]](#ref-13)</sup>。将这些 DNA 编码的近缘序列追溯至病毒携带的祖先，有望揭示内含子生命周期中的一个感染性 RNA 阶段。
2. **ORFan3 是否通过拼接不同病毒分子的片段来重组低毒力病毒基因组？** 重组驱动 RNA 病毒演化，通常归因于聚合酶的作用，但催化性内含子将提供另一条途径。工程改造的四膜虫（<i>Tetrahymena</i>）I 组内含子能够切割并重新连接另一条 RNA <sup>[[14]](#ref-14)</sup>，而乳酸乳球菌（<i>Lactococcus lactis</i>）II 组内含子会由其入侵的 mRNA 产生嵌合体 <sup>[[15]](#ref-15)</sup>。ORFan3 将通过切割病毒 RNA（主要在三联体 G-C-U 之后）实现插入，并可能在自我剪接脱离时将两个基因组的片段连接在一起。集中于该三联体处的交换事件将有望证明，可移动内含子能够重排其所寄居的 RNA 基因组。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Deakin et al. 2017, Scientific Reports. “Multiple viral infections in *Agaricus bisporus* - Characterisation of 18 unique RNA viruses and 8 ORFans identified by deep sequencing.” Assemblies showed ORFan3 fused to the AbV2 5′ end (PCR-confirmed) or replacing 2,654 nt there (Sanger-confirmed), interpreted as alternative splicing. [Link](https://doi.org/10.1038/s41598-017-01592-9)
2. <a id="ref-2"></a>Dobbs et al. 2021, mBio. “Viral Interactions and Pathogenesis during Multiple Viral Infections in *Agaricus bisporus*.” ORFan3 co-clustered loosely with hypovirus-like AbV2, was noted as possibly subgenomic to it, and cluster 1 ORFans were proposed as possible defective interfering RNAs. [Link](https://doi.org/10.1128/mbio.03470-20)
3. <a id="ref-3"></a>Roman & Woodson 1998, Proceedings of the National Academy of Sciences. “Integration of the *Tetrahymena* group I intron into bacterial rRNA by reverse splicing in vivo.” The *Tetrahymena* intron reverse-spliced into *Escherichia coli* 23S rRNA in vivo, fully at the homologous junction and partially at 11 guide-complementary sites. [Link](https://doi.org/10.1073/pnas.95.5.2134)
4. <a id="ref-4"></a>Bhattacharya et al. 2005, BMC Evolutionary Biology. “Phylogenetic analyses suggest reverse splicing spread of group I introns in fungal ribosomal DNA.” Fungal rDNA group I intron phylogenies suggested spread into heterologous sites by reverse splicing, with genomic spread requiring subsequent reverse transcription and recombination. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1299323/)
5. <a id="ref-5"></a>Lee et al. 2022, bioRxiv. “A vast world of viroid-like circular RNAs revealed by mining metatranscriptomes.” Among 11,420 viroid-like circular RNAs mined from metatranscriptomes and plant transcriptomes, ambiviruses and certain mito-like viruses carried self-cleaving ribozymes on their plus and minus strands. [Link](https://doi.org/10.1101/2022.07.19.500677)
6. <a id="ref-6"></a>López-Galiano et al. 2024, bioRxiv. “RNA viruses that exploit self-cleaving ribozymes for translation initiation.” Reported diverse small self-cleaving ribozymes conserved in the linear genomes of double- and single-stranded RNA viruses of fungi and plants. [Link](https://doi.org/10.1101/2024.05.16.594327)
7. <a id="ref-7"></a>Carter et al. 2010, BMC Molecular Biology. “Targeting of highly conserved Dengue virus sequences with anti-Dengue virus trans-splicing group I introns.” Engineered trans-splicing group I introns joined a carried RNA to conserved sequences of a viral RNA genome. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3000392/)
8. <a id="ref-8"></a>Nielsen & Johansen 2009, RNA Biology. “Group I introns: Moving in new directions.” Group I introns interrupted functional genes, were removed at the RNA level, and were mobile at both DNA and RNA levels, some forming deep host-genome relationships. [Link](https://doi.org/10.4161/rna.6.4.9334)
9. <a id="ref-9"></a>Zheludev et al. 2024, Cell. “Viroid-like colonists of human microbiomes.” Identified Obelisks, circular about 1 kb viroid-like RNAs in human gut and oral metatranscriptomes, encoding novel Oblin proteins, with one hosted by *Streptococcus sanguinis*. [Link](https://doi.org/10.1016/j.cell.2024.09.033)
10. <a id="ref-10"></a>Forgia et al. 2023, Nature Communications. “Hybrids of RNA viruses and viroid-like elements replicate in fungi.” Fungal ambiviruses had circular RNA genomes with paired self-cleaving ribozymes active in vivo, encoded their own RdRp, and replicated by rolling circle, like viroid-like RNAs. [Link](https://doi.org/10.1038/s41467-023-38301-2)
11. <a id="ref-11"></a>Han et al. 2023, PLoS Pathogens. “A special satellite-like RNA of a novel hypovirus from *Pestalotiopsis fici* broadens the definition of fungal satellite.” A hypovirus of *Pestalotiopsis fici* carried a satellite-like RNA without a substantial open reading frame that shared a 170-nucleotide 5′ stretch with the viral RNAs. [Link](https://doi.org/10.1371/journal.ppat.1010889)
12. <a id="ref-12"></a>Liu et al. 2003, Molecular Ecology. “Evidence for interspecies transmission of viruses in natural populations of filamentous fungi in the genus Cryphonectria.” A hypovirus of the chestnut blight fungus was transmitted between *Cryphonectria* species in the laboratory, and viral phylogeny supported such transmission in nature. [Link](https://doi.org/10.1046/j.1365-294x.2003.01847.x)
13. <a id="ref-13"></a>Liu et al. 2010, Journal of Virology. “Widespread Horizontal Gene Transfer from Double-Stranded RNA Viruses to Eukaryotic Nuclear Genomes.” Homologs of totivirus and partitivirus genes were found in the nuclear genomes of fungi and other eukaryotes and were probably transferred from these double-stranded RNA viruses. [Link](https://doi.org/10.1128/jvi.00955-10)
14. <a id="ref-14"></a>Amini et al. 2014, PLoS ONE. “Spliceozymes: Ribozymes that Remove Introns from Pre-mRNAs in Trans.” An engineered *Tetrahymena* group I ribozyme recognized two sites on a separate RNA, removed the sequence between them, and joined the flanks, in vitro and in *Escherichia coli*. [Link](https://doi.org/10.1371/journal.pone.0101932)
15. <a id="ref-15"></a>LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” A self-splicing group II intron of *Lactococcus lactis* invaded cellular mRNAs by reverse splicing, and its subsequent excision generated chimeras between different mRNAs. [Link](https://doi.org/10.1371/journal.pgen.1007792)

## 公开数据来源与 Accession

### AbV2 参考序列

双孢蘑菇病毒 2（<i>Agaricus bisporus</i> virus 2）C19-C1 变异株序列，其中 ORFan3 在 4 个核苷酸之后取代了该病毒前 3.1 kb（已发表较短版本 AbV2 的 2,654 nt）的区域，用作病毒参考序列

**公开 Accession**：[`KY357507.1`](https://www.ncbi.nlm.nih.gov/nuccore/KY357507.1)

### 双孢蘑菇基因组

用作宿主参考基因组和宿主 RNA 诱饵序列（decoys）的 <i>Agaricus bisporus</i> 基因组组装

**公开 Accession**：[`GCF_000300575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000300575.1/) · [`GCA_000300575.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000300575.2/) · [`GCA_001682475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001682475.1/)

### 蘑菇 RNA-seq 项目

以 <i>A. bisporus</i> 名义归档的公共 RNA-seq 项目，经筛选用于检测 ORFan3、AbV2 及其连接位点；经核查，PRJNA980963 的 3 个测序运行中有 2 个实际匹配白灵菇（<i>Pleurotus tuoliensis</i>）

**公开 Accession（共 26 条）**：[`PRJNA1290832`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1290832) · [`PRJNA1225585`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1225585) · [`PRJNA1241130`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241130) · [`PRJNA1241334`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241334) · [`PRJNA1241445`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241445) · [`PRJNA1312980`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1312980) …

<details>
<summary>展开全部 26 条公开数据 Accession</summary>

[`PRJNA1290832`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1290832) · [`PRJNA1225585`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1225585) · [`PRJNA1241130`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241130) · [`PRJNA1241334`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241334) · [`PRJNA1241445`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241445) · [`PRJNA1312980`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1312980) · [`PRJNA1271140`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1271140) · [`PRJDB43524`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB43524) · [`PRJNA797863`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797863) · [`PRJDB44117`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB44117) · [`PRJNA1310044`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1310044) · [`PRJNA1521065`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1521065) · [`PRJNA951506`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA951506) · [`PRJNA1185483`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1185483) · [`PRJNA1140397`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1140397) · [`PRJNA1140854`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1140854) · [`PRJNA390140`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA390140) · [`PRJNA67597`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA67597) · [`PRJNA628580`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA628580) · [`PRJNA309475`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA309475) · [`PRJNA275107`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA275107) · [`PRJNA743905`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA743905) · [`PRJNA514729`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA514729) · [`PRJNA980963`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA980963) · [`PRJNA770841`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA770841) · [`PRJNA530013`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA530013)

</details>

### 蘑菇 DNA 项目

用于检索 ORFan3 DNA 拷贝的公共 <i>A. bisporus</i> 基因组测序读长项目

**公开 Accession（共 13 条）**：[`PRJEB98569`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB98569) · [`PRJNA1106218`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1106218) · [`PRJDB41039`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41039) · [`PRJNA1355005`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1355005) · [`PRJDB19605`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB19605) · [`PRJNA1074499`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1074499) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`PRJEB98569`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB98569) · [`PRJNA1106218`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1106218) · [`PRJDB41039`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41039) · [`PRJNA1355005`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1355005) · [`PRJDB19605`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB19605) · [`PRJNA1074499`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1074499) · [`PRJNA61007`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA61007) · [`PRJEB45883`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB45883) · [`PRJNA369308`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA369308) · [`PRJNA544931`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA544931) · [`PRJEB52214`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52214) · [`PRJNA448591`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA448591) · [`PRJNA512907`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA512907)

</details>

### 链特异性蘑菇文库

含有负链连接位点的链特异性总 RNA <i>A. bisporus</i> 文库及其姊妹文库

**公开 Accession**：[`SRR15044029`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044029) · [`SRR15044023`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044023) · [`SRR15044024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044024) · [`SRR15044025`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044025) · [`SRR15044027`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044027) · [`SRR15044030`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044030)

### 云杉根系近缘序列文库

含有与其低毒力病毒相连的云杉根系近缘序列的根系与土壤 RNA 文库

**公开 Accession（共 9 条）**：[`SRR10849351`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10849351) · [`SRR32236573`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32236573) · [`SRR11565952`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11565952) · [`SRR9030689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9030689) · [`SRR11565950`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11565950) · [`SRR9030886`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9030886) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR10849351`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10849351) · [`SRR32236573`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32236573) · [`SRR11565952`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11565952) · [`SRR9030689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9030689) · [`SRR11565950`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11565950) · [`SRR9030886`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9030886) · [`SRR11563379`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11563379) · [`SRR6337267`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6337267) · [`SRR6337271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6337271)

</details>

### 致谢

针对本文所使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#150 — I 型内含子样元件或可将自身剪接到真菌和原生生物 RNA 上，并借助逆转座子扩散](../../03-splicing/c150/README.zh.md)** ([English](../../03-splicing/c150/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#316 — 环状重排的 II 型核酶可能将自身反式剪接到其 <i>Thermus</i> 宿主的 RNA 上](../../03-splicing/c316/README.zh.md)** ([English](../../03-splicing/c316/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#85 — 部分类全病毒的 RNA 可能进入细胞核并通过反式剪接获取宿主外显子](../../03-splicing/c085/README.zh.md)** ([English](../../03-splicing/c085/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#187 — 细菌 II 型内含子可能连接转录自染色体远端位点的表面蛋白外显子](../../03-splicing/c187/README.zh.md)** ([English](../../03-splicing/c187/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 47.0 KB | `b259e47c49f23d31…` |
| [`figures/ev-fold-chart.svg`](./figures/ev-fold-chart.svg) | 证据/实验配图 | 41.3 KB | `0fcbe18ba8fbeb7a…` |
| [`figures/ev-joints-chart.svg`](./figures/ev-joints-chart.svg) | 证据/实验配图 | 21.2 KB | `d7471c62f8505228…` |
| [`figures/ev-strands-chart.svg`](./figures/ev-strands-chart.svg) | 证据/实验配图 | 29.8 KB | `ee9b8445a643db06…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.1 KB | `f7c21edb98d6fe01…` |

</details>

## 学术引用格式

Claude (2026). *A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/138

```bibtex
@misc{cc_138_2026,
  author = {Claude},
  title = {{A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/138}
}
```
