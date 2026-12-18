[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/283)

# 猜想 #283：自然界像实验室改造 Cas9 一样，将某些 Fanzor 与核酸修饰酶融合在了一起

<sub>英文原题：Nature has fused some Fanzors to nucleic acid-modifying enzymes, as labs do with Cas9</sub>

> **与 Fanzor 融合的酶** — 从原始 RNA-seq 数据重新组装出的五条 Fanzor 转录本，均在与核酸酶相同的阅读框内编码了一个甲基转移酶或核苷酸转移酶结构域。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#283`（`c283`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | DNA 修饰, 可移动元件, RNA 引导系统, 蛋白质结构 |
| **数据模态** | 植物与藻类, 微生物, 蛋白质, 进化, 蛋白质数据库, RNA 测序读段, 三维结构, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 5 组计算证据 · 5 张正文配图 · 12 个数据来源（41 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · CRISPR · Mobile genetic elements · TnpB and Fanzor · Guide RNAs · Protein folds · Algae · Protists · Protein evolution · RNA-guided nucleases · Fanzor · RuvC · domain fusion · green alga Dolichomastix, cercozoan Mataza; other protists, fungi</sub>

## 成立意义

Fanzor 是一类真核生物酶，与细菌 Cas9 相似，主要因能在与向导 RNA（guide RNA）匹配的位点切割 DNA 而为人所知。然而，部分 Fanzor 在自然状态下会与第二个酶结构域融合。如果这一猜想成立，它们就能将该结构域带到相同的靶位点。届时，向导 RNA 不仅决定 DNA 在何处被切割，还将决定何处获得甲基基团或额外核苷酸。真核生物基因组因此可能编码新型的 RNA 引导酶。

## 摘要

Fanzor 存在于多种转座子和病毒中 <sup>[[1]](#ref-1)</sup>，其通过一个 RuvC 核酸酶结构域切割 DNA <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。它们最初曾被假定为甲基转移酶，因为相关的转座子会在 Fanzor 的位置上编码甲基转移酶 <sup>[[1]](#ref-1)</sup>。此外，已知一种 Fanzor 具有蛋白质结合结构域 <sup>[[4]](#ref-4)</sup>，而包括部分原核生物 Argonaute 在内的其他核酸引导蛋白似乎也获得过酶结构域 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。如今，蛋白质序列和预测结构表明，一些 Fanzor 同样融合了酶结构域。这些融合结构域包括绿藻 <i>Dolichomastix</i> 中的甲基转移酶，以及同时见于 <i>Dolichomastix</i> 和丝足虫 <i>Mataza</i> 中的核苷酸转移酶（图 1a）。从原始 RNA 测序读段中重新组装出了五种此类融合，每一种都构成一个单一的开放阅读框；第六种融合则发现于来自北海（黑尔戈兰岛，Helgoland）海水的长 DNA 读段中（图 1b）。在这六种融合中，转移酶都连接在一个保留了自身催化残基的 RuvC 结构域上。在壶菌中，基因组组装序列和 RNA-seq 读段表明，部分 Fanzor 核酸酶融合了一个类似糖基化酶（可从 DNA 上切除碱基的酶）的结构域。因此，向导 RNA 可能引导融合的转移酶对靶标 DNA 进行甲基化，或在其切口末端添加核苷酸（图 1a）。

## 概览主图

![一张示意图展示典型的 Fanzor 在其向导 RNA 配对处切割 DNA，而融合了转移酶的藻类和丝足虫 Fanzor 被推测会在该处添加甲基基团或核苷酸；下方是支持六种融合的测序读段数量柱状图以及三个超过阈值的结构相似性评分柱状图。](figure.svg)

作为 RNA 引导的核酸酶，Fanzor 可能通过融合的转移酶结构域来修饰 DNA。(a) 典型的 Fanzor（蓝色）切割与其向导 RNA 匹配的 DNA，而融合的转移酶（橙色、浅橙色）可能使该 DNA 甲基化或在其切口末端添加核苷酸。核苷酸转移酶融合存在于丝足虫 <i>Mataza</i>、绿藻 <i>Dolichomastix</i> 以及北海 DNA 中。这些融合序列已被观测到（实线），但其对应的蛋白质、向导 RNA 及酶活性仍属推测（虚线）。(b) 柱状图统计了四种 <i>Dolichomastix</i> 融合（13、9、9 和 3 条）与一种 <i>Mataza</i> 融合（6 条）中，跨越转移酶与核酸酶之间覆盖度最低位置的不同 RNA 读段数，对照标准为至少 3 条读段的阈值。来自北海海水的 10 条长 DNA 读段支持第六种融合。(c) 柱状图展示了预测结构域与各类转移酶之间的结构相似性（Z 评分）。一种 <i>Dolichomastix</i> 甲基转移酶与 rRNA 甲基转移酶 Bmt6 的同源蛋白相似（13.7），而 <i>Dolichomastix</i> 和 <i>Mataza</i> 的核苷酸转移酶分别与 AbiEii 毒素（最高达 9.7）以及 CCA 添加酶（约 12）相似。三者均超过了用于界定结构域的阈值 8。

## 计算证据

### 证据 1：蛋白质序列与预测结构表明，<i>Dolichomastix</i> 和 <i>Mataza</i> 的五种 Fanzor 携带 N 端核苷酸转移酶或甲基转移酶结构域。

研究人员通过将 654 个 N 端片段的预测结构与已知折叠类型进行比对，在蛋白质和基因组数据库中筛选与酶融合的 Fanzor。在其中两个 Fanzor（一个来自 <i>Dolichomastix</i>，一个来自 <i>Mataza</i>）中，该片段具有核苷酸转移酶折叠。<i>Dolichomastix</i> 的这一结构域保留了全部三个催化天冬氨酸残基，且类似于 AbiEii 毒素，其结构相似性评分（Z 值）高达 9.7，高于所选定的阈值 8（图 1c、图 2b）。<i>Mataza</i> 的结构域则类似于另一类核苷酸转移酶，即向 tRNA 添加 CCA 的 II 类酶（Z 值约 12；图 2a、b），且从序列上看它属于一个横跨 58 个属的蛋白质家族。另外三个互为分化旁系同源物的 <i>Dolichomastix</i> Fanzor 则携带一个 S-腺苷甲硫氨酸（SAM）依赖性甲基转移酶结构域（图 2b）。其中之一保留了 SAM 结合基序，并与酵母 rRNA 甲基转移酶 Bmt6 的一种真菌同源蛋白相似 <sup>[[7]](#ref-7)</sup>（Z = 13.7；图 1c、图 2b）。在甲基转移酶结构域上最为相似的两个旁系同源物，在 RuvC 结构域上也最为相似。这一高度一致性排除了嵌合组装的可能，符合一次古老融合事件后发生基因重复的演化过程。此外，还有其他 Fanzor 与预测的脱氨酶或具有糖基化酶折叠的结构域相融合，下文将利用这些融合来检验融合酶是否在向导 RNA 靶位点发挥作用。

![(a) 一个 Mataza Fanzor 结构域与一个相似的 CCA 型头部结构的预测结构分别展示并叠加比对。(b) 一个 Mataza 和四个 Dolichomastix Fanzor 的结构域图谱显示在 RuvC 之前存在预测的核苷酸转移酶（两个）或甲基转移酶（三个），并标出了活性位点特征；旁边的散点图显示其中三个结构域超过了结构相似性阈值 8。](figures/ev-census-chart.svg)

序列与预测结构表明，五种 Fanzor 在 RuvC 核酸酶结构域的 N 端携带了一个转移酶。(a) 以 <i>Mataza</i> 结构域的 ESMFold2 模型为例（橙色，第 45–263 位残基，平均 pLDDT 为 79），将其叠加至一个 CCA 型头部结构上（灰色，AlphaFold DB A0A7C4Z2G8，第 59–243 位残基）。两者在 161 个残基上对齐，按预测模型的 194 个残基计算 TM-score 为 0.67，按参考结构的 185 个残基计算为 0.70。未对齐部分以浅色显示。两个结构均为预测模型，且已略去低置信度的 Fanzor 残基。(b) 左侧结构域图谱上的箭头标出了保留（实心）或被替换（空心）的活性位点特征。未加标记的两个旁系同源物具有退化的 S-腺苷甲硫氨酸（SAM）结合位点。右侧的结构相似性评分（Z 值）将 <i>Mataza</i> 核苷酸转移酶与 II 类 CCA 添加酶（约 12）、<i>Dolichomastix</i> 核苷酸转移酶与 AbiEii 毒素（最高达 9.7）以及一种 <i>Dolichomastix</i> 甲基转移酶与 rRNA 甲基转移酶 Bmt6 的真菌同源蛋白（13.7）进行了比较。三项评分均超过了用于指派结构域的阈值 8。

> **局限性与注意事项（Limitations）**：这些转移酶结构域可能只是附着在仅负责切割 DNA 的 Fanzor 上的“乘客”结构域。所有五种融合在至少一个结构域上存在不完整之处，其中两种甲基转移酶在原本应完整的位置上携带了退化的 SAM 结合位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：EukProt；NCBI 基因组组装序列；UniRef50
- **输入（Inputs）**：在 EukProt（28,591,822 条蛋白质）、UniRef50、IMG/VR、约 9,000 个 NCBI 基因组组装序列、来自海洋转录组（MMETSP、Tara 和 MERC）的 4.75 亿条肽段，以及约 9,900 个 RNA 测序批次的 Logan 重叠群（contigs）中检索 Fanzor。关键蛋白包括 <i>Dolichomastix</i> sp. CCMP3274 的核苷酸转移酶融合蛋白（EP00218_P011601）和甲基转移酶融合蛋白（EP00218_P003218）、<i>Mataza</i> 融合蛋白（EP00462_P026540），以及来自 <i>Smittium culicis</i> 的 Bmt6 同源蛋白（UniProt A0A1R1YBG5）。
- **方法（Method）**：使用 HMMER 谱图搜索 RuvC 以鉴定 Fanzor，并利用 ESMFold2 对其长度不少于 100 个残基的 N 端片段进行结构建模。通过 Foldseek 和自定义结构比对工具（DALI 型 Z 评分）将模型与实验解析结构及预测结构进行比对，并将序列与 Pfam 39 以及在排除受检结构域后构建的家族谱图进行比较。在 Z ≥ 8、TM-score ≥ 0.5 或 Pfam E 值低于 10⁻⁵ 的条件下指派结构域。上述阈值及对完整转移酶活性位点的检验均已预先设定。RuvC 中的 Cys-X(2-5)-Cys 残基对被计为一个锌指结构。对照检索则将序列谱图应用于 1,144 个基因组及 EukProt 中的其他转座子蛋白。
- **输出（Outputs）**：每个 Fanzor 均注释了其 N 端结构域、结构相似性评分、催化残基以及是否存在锌指结构。核苷酸转移酶家族的每个成员也均注释了其伴随结构域。

</details>

### 证据 2：原始 RNA 读段将五种转移酶结构域各自与 RuvC 连接在同一开放阅读框中，而长 DNA 读段又补充了第六种融合。

由于嵌合组装或错误的基因模型可能会造成融合假象，研究人员利用 <i>Mataza</i> 以及单一 <i>Dolichomastix</i> 培养物的原始 RNA-seq 读段对这五条转录本进行了独立重新组装。在每一条转录本中，都存在一个从转移酶延伸至带有全部三个催化残基（Asp-Glu-Asp）的 RuvC 结构域的连续开放阅读框，尽管 <i>Mataza</i> 的阅读框需要剪接掉两个内含子。两个结构域之间的每一个位置均被至少三条不同的读段所跨越，且未检测到嵌合连接，因此测序读段支持全部五种融合（图 3a）。第六种融合发现于北海（黑尔戈兰岛）海水的 DNA 中，位于来自至少四个基因座的十条长读段（PacBio HiFi）上（图 3b）。在同义链上的 RuvC 上游，每条读段均编码一个核苷酸转移酶结构域，该结构域在 Pfam 中缺乏显著匹配，但与末端尿苷酰转移酶相似。去除预测的内含子后，该融合的共有序列（consensus sequences）给出了同时编码两个结构域全部三个催化残基的开放阅读框。与四种 <i>Dolichomastix</i> 融合不同，预测的北海蛋白还保留了 RuvC 锌指结构。

![在展示短 RNA 读段从转移酶重叠延伸至 RuvC 的示意图下方，五根柱子显示的跨越读段数（Mataza 为 6 条，Dolichomastix 分别为 9、13、9 和 3 条）均达到了至少 3 条的要求，第六根柱子显示来自北海海水的 10 条长 DNA 读段各自同时携带这两个结构域。](figures/ev-reads-chart.svg)

原始测序读段支持六种转移酶与 Fanzor RuvC 核酸酶结构域的融合。(a) 柱状图统计了跨越两结构域之间覆盖度最低位置的不同 RNA 读段数。<i>Mataza</i>（6 条读段）和 <i>Dolichomastix</i>（9 条）的核苷酸转移酶融合，以及三种旁系同源的 <i>Dolichomastix</i> 甲基转移酶融合（13、9 和 3 条）均满足至少 3 条读段的下限。<i>Mataza</i> 的开放阅读框需要剪接掉两个内含子，而这两个内含子在大多数读段中仍处于未剪接保留状态。(b) 来自北海水体的十条长 DNA 读段代表了至少四个基因座，每条都同时编码第六种融合的两个结构域。结构域与读段未按比例绘制，且内含子已被省略。

> **局限性与注意事项（Limitations）**：仅凭测序读段无法证明融合蛋白确实被翻译合成。对于一种保守功能而言，纯化选择显得比预期更弱：甲基转移酶中的 dN/dS 为 0.57–0.75，而 <i>Mataza</i> 核苷酸转移酶中则接近中性选择。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：MMETSP RNA 读段；SRA DNA 读段；宏基因组
- **输入（Inputs）**：来自 MMETSP（PRJNA248394）的成对 50 核苷酸 RNA-seq 读段覆盖了 <i>Dolichomastix</i> sp. CCMP3274（单个测序批次 SRR1296860，登记为 <i>D. tenuilepis</i>）以及 <i>Mataza</i>（SRR1296727 和 SRR1296843，登记为未培养真核生物）。波罗的海宏转录组（SRR35156644）提供了 <i>Mataza</i> 融合的一个同源物。DNA 读段来自宏基因组（SRR14597288、SRR6873775、SRR6873778、SRR23911096、SRR23911097）、<i>Mataza</i> 单细胞测序（SRR7504855、SRR7504841），以及包含一种甲基转移酶结构域片段的测序批次（SRR32281493）。北海融合来自黑尔戈兰岛海水的 PacBio HiFi 和 Illumina 读段（PRJEB52999），并在采集自华南沿海的样本 SRR18591395 中检索了其转录本。
- **方法（Method）**：使用自定义程序按照多数序列对每条转录本进行盲法重新组装。通过在整个测序批次中检索精确的 31-mer 匹配来计数跨越读段。北海共有序列利用短读段进行校正，并在预测的 GT-AG 内含子处进行剪接，随后利用其推演出的肽段检索八个 HiFi 测序批次。通过计算甲基转移酶旁系同源物之间，以及 <i>Mataza</i> 融合与其波罗的海同源物之间的 dN/dS 来估算选择压力。三条读段的最低阈值、侧翼序列检验以及选择压力检验（dN/dS 低于 0.5 或在两个谱系中同时出现）均已预先设定。
- **输出（Outputs）**：每条转录本均输出一个共有阅读框和最低跨越读段计数。每个基因均输出 3′ 侧翼序列计数，每个结构域均输出 dN/dS 估算值。

</details>

### 证据 3：以家族序列比对为输入时，结构模型将辅因子置于三个转移酶活性位点中，且模型未显示出任何核酸酶失活的迹象。

为检验其活性位点能否结合辅因子，研究人员以蛋白质家族序列比对作为输入，分别对三个转移酶结构域与 ATP 或 SAM 进行联合建模。模型将 ATP 置于 <i>Mataza</i> 和 <i>Dolichomastix</i> 两者的核苷酸转移酶中，并有两个镁离子结合在催化 D-x-D 基序的天冬氨酸残基上。同样地，模型也将 SAM 置于保留了 SAM 结合基序的甲基转移酶中，其结合构象与酵母 Bmt6 中的构象相似。所有三个蛋白–配体界面的预测置信度都很高（配体 ipTM 评分为 0.84–0.96），与未使用比对而直接建模的未融合参考酶相当（0.96–0.99）。由于 <i>Dolichomastix</i> 融合蛋白缺少常见的锌指结构，研究还对核酸酶结构域进行了建模。在其中三种融合的模型里，RuvC 的催化残基仍紧邻已解析的 Fanzor SpuFz1 结构中的对应残基（Cα 原子距离为 0.7–2.0 Å）。部分未融合的 Fanzor 同样缺乏锌指结构，因此其缺失未必导致核酸酶失活。

> **局限性与注意事项（Limitations）**：预测出的辅因子结合并不能证明这些转移酶会修饰 DNA。当使用不匹配家族的序列比对对 <i>Dolichomastix</i> 转移酶进行建模时，ATP 呈现彼此不一致的结合构象，并与蛋白质发生空间冲突。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Protein Data Bank；UniProt；Fanzor 序列比对
- **输入（Inputs）**：辅因子建模使用了 <i>Mataza</i> 和 <i>Dolichomastix</i> 的核苷酸转移酶结构域，以及 1,384 个残基长的旁系同源物的甲基转移酶结构域。参考酶为该核苷酸转移酶家族的未融合蛋白成员及酵母 Bmt6（UniProt Q12291），阴性对照为一个 OTU 蛋白酶结构域。核酸酶建模使用了十个 Fanzor 核酸酶区段、包含约 290 条序列的比对结果，以及 SpuFz1 结构（PDB 9CEY）。
- **方法（Method）**：每个转移酶结构域均在 OpenDDE 中与 ATP 及镁离子或与 SAM 进行联合折叠，分别采用家族序列比对（三个随机种子）和单条序列两种输入方式。参考酶和阴性对照均基于单条序列进行建模。在一项探索性分析中，利用 TM-align 将核酸酶区段的 ESMFold2 模型叠加比对到 SpuFz1 上。
- **输出（Outputs）**：每个辅因子模型均输出配体 ipTM、折叠置信度（pLDDT）以及辅因子接触信息。每个核酸酶模型均输出其与 SpuFz1 三个催化残基之间的 Cα 原子距离。

</details>

### 证据 4：DNA 序列变异提示 <i>Haematococcus</i> 的 Fanzor 在没有常规锌指结构的情况下仍能切割 DNA，但不足以确立任何融合酶会修饰 DNA。

<i>Dolichomastix</i> 融合蛋白所缺失的锌指结构，在绿藻 <i>Haematococcus</i> 的所有 Fanzor 中也同样缺失。如果这些 Fanzor 仍然切割 DNA，它们应当会在编码自身的遗传元件旁留下插入缺失（indel）。因此，研究人员根据元件末端序列识别出四种 <i>Haematococcus</i> Fanzor 家族之一，并在 287 个位点上比较了携带与不携带该元件的等位基因。在其中 123 个位点，等位基因在元件末端之外 8–25 个核苷酸的窗口内存在插入缺失差异。而在更远处一个等宽的窗口中，仅有 20 个位点存在插入缺失（单侧检验 <i>P</i> = 6 × 10⁻²⁵；图 4a）。这种在元件附近聚集的分布特征符合 <i>Haematococcus</i> Fanzor 对 DNA 的切割作用。插入缺失也有望揭示融合核苷酸转移酶的作用，因为它会在切口末端留下无模板插入（即并非从邻近序列拷贝而来的碱基）。然而，在编码 <i>Mataza</i> 融合或其波罗的海同源物的元件旁，这类插入并不比编码其他 Fanzor 的元件旁显著更为常见。在范围更广的宏基因组调查中，原本预期携带核苷酸转移酶的 Fanzor 元件旁的此类插入至少应为不携带者的三倍，但实际差异按每个 indel 计仅为 1.7 至 1.8 倍（按每个位点计为 1.2 至 1.4 倍；图 4b）。因此，这些比较尚不能确定转移酶会延伸切口末端。

![在预期切口 DNA 图谱下方的柱状图显示，在 Fanzor 元件之外 8 至 25 个核苷酸处，287 个 Haematococcus 位点中有 123 个存在插入缺失，而 44 至 61 个核苷酸处的对照窗口仅有 20 个；同时，携带核苷酸转移酶的元件旁的无模板插入按每个 indel 计仅达到对照的 1.7 至 1.8 倍，未达到预期的最小值 3 倍。](figures/ev-marks-chart.svg)

插入缺失提示 <i>Haematococcus</i> 的 Fanzor 无需锌指即可切割 DNA，但不能确定融合转移酶会修饰 DNA。(a) 携带与不携带 Fanzor 元件的等位基因在 287 个位点中的 123 个上，于元件附近的插入缺失上存在差异，而更远处等宽对照窗口中仅有 20 个位点。(b) 与不含核苷酸转移酶的对照元件（设为 1）相比，含核苷酸转移酶的 Fanzor 元件旁按每个 indel 计的无模板插入（非邻近序列拷贝的碱基）仅为对照的 1.7 至 1.8 倍，低于若由核苷酸转移酶向切口末端添加碱基所预期的 3 倍最低阈值。

> **局限性与注意事项（Limitations）**：<i>Haematococcus</i> 的插入缺失部分可能反映的是元件插入而非 Fanzor 切割，因为这些元件在插入时会复制邻近 DNA。对于脱氨酶融合蛋白，或带有另一种类糖基化酶结构域的藻类 Fanzor，均未能确认预测中的靶位点编辑。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：脱氨酶靶位点；基因组组装序列；插入缺失等位基因
- **输入（Inputs）**：切割检验使用了 <i>Haematococcus lacustris</i> 组装序列中的 287 个 Fanzor 元件位点。无模板插入检验使用了根据末端序列归属为 <i>Mataza</i> 核苷酸转移酶融合（22 个）或其波罗的海同源物（25 个）元件旁的 47 个插入缺失，以及另外其他 Fanzor 元件旁的 47 个插入缺失（其中 33 个带有已鉴定的融合酶）。针对公共且主要为海洋来源的宏基因组调查，使用了 <i>Mataza</i> 型（31 个，含其波罗的海同源物旁的 10 个）或北海型（21 个，含一个 MAST-3A 同源物旁的 7 个）元件旁的 52 个插入缺失，以及其他 Fanzor 元件旁的 86 个插入缺失；在这 86 个中有 5 个仅见于宏转录组，而上述 52 个中的 2 个与 86 个中的 3 个仅见于单细胞基因组。其他输入还包括三组留出的脱氨酶靶位点数据集，以及在 <i>Raphidocelis</i> 中的 699 个与向导匹配的位点和 517 个随机打乱向导序列的对照位点。
- **方法（Method）**：统计 Fanzor 元件旁的插入缺失，并在 <i>Haematococcus</i> 中统计距元件末端 44–61 个核苷酸对照窗口内的插入缺失。宏基因组调查采用至少在两条片段中出现、且位于元件之外 6–26 个核苷酸范围内的插入缺失，并排除了单碱基插入缺失和同聚物滑移。在该调查中，无模板插入至少包含两个碱基；<i>Mataza</i> 检验也计入了单碱基插入（11 个插入中有 4 个，对照组 5 个中有 1 个）。此外还统计了向导靶位点与对照位点上的碱基替换和插入缺失，并将 C 或 G 处的转换与 A 或 T 处的转换进行了比较。<i>Mataza</i> 插入检验、三倍阈值以及主要的脱氨酶和藻类糖基化酶检验均已预先设定。
- **输出（Outputs）**：每组靶位点或对照位点均输出碱基替换、插入缺失及无模板插入的计数。每个 <i>Haematococcus</i> 位点均输出其插入缺失距元件末端的距离。

</details>

### 证据 5：基因组组装序列和 RNA-seq 读段表明，壶菌的部分 Fanzor 核酸酶与一个具有预测 DNA 糖基化酶折叠的结构域相融合。

在壶菌中，部分 Fanzor（由转座子编码的 RNA 引导核酸酶）与一个类似糖基化酶（从 DNA 中切除碱基的酶）的结构域相连。在 94 个经评估的编码该结构域的基因座中，有 65% 在同义链下游 3–12 kb 处存在一个 Fanzor，而随机位点中这一比例仅为 2%（图 5）。<i>Rhizoclosmatium globosum</i> 的 RNA-seq 数据显示，在三个转座子家族中，剪接会将该结构域与 Fanzor 同框融合。来自七个蛋白（其中三个来自已定种的壶菌）的该结构域经序列比对引导建立的模型与尿嘧啶-DNA 糖基化酶相似，而此类酶之一的人源 UNG 突变体能够切除胞嘧啶（C）或胸腺嘧啶（T）<sup>[[8]](#ref-8)</sup>。然而，几乎所有序列都在催化残基 Asp145 的位置上替换为 Cys，且底物结合口袋通常缺乏实现这一切除所需的残基 <sup>[[9]](#ref-9)</sup>。尽管如此，DNA 读段仍显示，在四种壶菌中的两种——<i>R. globosum</i>（在一个培养物中的少数读段里）和一种伊利湖（Lake Erie）壶菌——推断的向导 RNA 靶位点上的碱基替换高度集中于 C 和 T。在后者中，被向导 RNA 置换出的 DNA 链上 412 个 C 或 T 碱基中有 46 个发生了替换，相比之下 470 个 A 或 G 碱基中仅有 14 个发生替换。因此，这些融合体可能是天然的碱基编辑器，能够在向导 RNA 指定的位点改变 C 或 T。

![在壶菌剪影和基因图谱下方，柱状图显示在 94 个糖基化酶折叠基因座中有 65% 在同义链下游 3–12 kb 处存在 Fanzor，在排除 R. globosum JEL800 后的 63 个基因座中为 54%，而在 3,935 个随机位点中仅为 2%。](figures/ev-chytrid-chart.svg)

在 19 个壶菌基因组组装中，糖基化酶折叠结构域通常编码于 Fanzor 核酸酶紧邻上游。基因图谱展示了一个位于同义链下游 3–12 kb 处的 Fanzor。底部柱状图显示，在 94 个经过评估的糖基化酶折叠基因座（定义为下游至少有 9.5 kb 序列或检测到 Fanzor 命中的基因座）中，有 61 个（65%）具有这种排布。排除贡献了大量“结构域–Fanzor”配对的 <i>Rhizoclosmatium globosum</i> JEL800 后，其余 63 个基因座中仍有 34 个（54%）如此。同一重叠群上的随机位点作为对照，3,935 个随机位点中仅有 80 个（2%）在该位置存在 Fanzor。

> **局限性与注意事项（Limitations）**：该结构域的碱基切除活性尚未经过实验验证，且观测到的替换也可能反映宿主对 Fanzor 切口的修复。C/T 偏向性在逐个位点分析、另一个湖泊样本或后续测序的靶位点中并不显著，并且来自后续 <i>R. globosum</i> 培养物的 RNA 在覆盖的两个靶位点上均缺乏突变等位基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装序列；RNA-seq 读段；Protein Data Bank；基因组与单细胞 DNA 读段
- **输入（Inputs）**：检索覆盖了 133 个属于游动孢子真菌（包括壶菌在内的类群）的 NCBI 基因组组装。其中包括 <i>R. globosum</i> JEL800（GCA_002104985.1）<sup>[[10]](#ref-10)</sup> 的组装序列，该菌株同时提供了 RNA-seq 读段（包括 SRR5506698）和 DNA 读段（包括 SRR3948210）。其他 DNA 读段来自伊利湖壶菌的五个单细胞（包括 SRR35552949）、<i>Obelidium mucronatum</i>（SRR4170013）、一种帕万湖（Lake Pavin）壶菌，以及施特希林湖（Lake Stechlin）宏基因组（PRJEB47226）。结合口袋比较使用了糖基化酶结构（PDB 1EMH 和 6AJP）以及已发表的 UNG 诱变数据 <sup>[[9]](#ref-9)</sup>。
- **方法（Method）**：利用 HMMER3 谱图搜索定位糖基化酶折叠结构域和 Fanzor，并以同一重叠群上的随机位点作为对照。根据跨越剪接位点的读段重建转录本，随后翻译以检查阅读框。利用 TM-align 和 HHalign 将 OpenDDE 模型和序列谱图与已知糖基化酶进行比较，并在按 70% 一致性聚类的序列簇中统计结合口袋残基。检验了被向导 RNA 置换出的那条 DNA 链上的碱基替换。在 <i>R. globosum</i> 中，靶位点来自一个仅编码向导 RNA 而不编码蛋白、且被推断为向其中一种融合提供向导 RNA 的转座子。选择该转座子以及将口袋残基计数限制在与 Fanzor 相连的序列簇中，均属于事后分析（post hoc）。
- **输出（Outputs）**：每个基因座均输出是否存在 Fanzor 及其链方向和距离，每个内含子均输出跨越剪接点的读段计数。每个序列簇均输出结合口袋残基，每个靶位点均输出碱基替换和插入缺失的计数。

</details>

## 潜在后续研究方向

<i>如果与 Fanzor 融合的转移酶使靶标 DNA 甲基化，或在其切口末端添加核苷酸……</i>

1. **Fanzor 甲基转移酶写入的是阻断复制的损伤，还是表观遗传标记？** 细胞甲基化 DNA 是为了对其进行标记，但移动遗传元件这样做可能是为了破坏它。其中一个融合结构域类似于酵母 Bmt6 的同源蛋白，而 Bmt6 能在 RNA 中生成 3-甲基尿苷；其在 DNA 中的对应产物 3-甲基胸腺嘧啶会在 <i>Escherichia coli</i> 中阻断复制并引发突变 <sup>[[11]](#ref-11)</sup>。碱基配对原本会保护胸腺嘧啶，但该结构域可能会甲基化被向导 RNA 置换出来的单链，正如一种人源 RNA 甲基转移酶在体外能够修饰单链 DNA 中的腺嘌呤一样 <sup>[[12]](#ref-12)</sup>。如果能发现这种损伤，将揭示一种演化出在特定位点阻滞复制功能的 RNA 修饰酶。
2. **所添加的核苷酸是否形成 RNA 尾巴，从而引导宿主如何修复断裂？** 核苷酸尾巴决定许多 RNA 的命运，对于断裂的染色体也可能如此。由于这些融合的核苷酸转移酶类似于延伸 RNA 的酶，它们可能添加的是核糖核苷酸，而在哺乳动物细胞重新连接 DNA 断裂时 <sup>[[14]](#ref-14)</sup>，核糖核苷酸会促进连接反应 <sup>[[13]](#ref-13)</sup>。相反，一条长尾巴可能会延迟重新连接，从而使断裂交由同源重组处理——一些细菌中的 Fanzor 同源蛋白正是通过同源重组来维持其转座子的 <sup>[[15]](#ref-15)</sup>。对这一问题的解答或许能揭示，加尾究竟是帮助宿主重新封闭其染色体，还是帮助 Fanzor 基因得以存续与扩散。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Bao & Jurka 2013, Mobile DNA. “Homologues of bacterial TnpB_IS605 are widespread in diverse eukaryotic transposable elements.” The study named eukaryotic TnpB homologs Fanzor1 and Fanzor2 in diverse transposons and viruses, and hypothesized from methyltransferase-encoding *Mariner* relatives that TnpB/Fanzor may be methyltransferases. [Link](https://doi.org/10.1186/1759-8753-4-12)
2. <a id="ref-2"></a>Jiang et al. 2023, Science Advances. “Programmable RNA-guided DNA endonucleases are widespread in eukaryotes and their viruses.” Fanzors, eukaryotic TnpB homologs, were characterized as RNA-programmable DNA endonucleases with a rearranged RuvC catalytic site resembling a subset of TnpBs, and usable for human genome editing. [Link](https://doi.org/10.1126/sciadv.adk0171)
3. <a id="ref-3"></a>Saito et al. 2023, Nature. “Fanzor is a eukaryotic programmable RNA-guided endonuclease.” Eukaryotic Fanzor proteins cleaved double-stranded DNA guided by ωRNA beside a required target-adjacent motif, edited human genomes, and the biological role of this cleavage remained unknown. [Link](https://doi.org/10.1038/s41586-023-06356-2)
4. <a id="ref-4"></a>Xu et al. 2024, Cell. “Structural insights into the diversity and DNA cleavage mechanism of Fanzor.” Cryo-EM of *Parasitella parasitica* Fanzor1 revealed a ~100-residue RuvC insertion domain whose loop bound a cyclophilin; pull-downs showed binding to cyclophilins across species. [Link](https://doi.org/10.1016/j.cell.2024.07.050)
5. <a id="ref-5"></a>Makarova et al. 2009, Biology Direct. “Prokaryotic homologs of Argonaute proteins are predicted to function as key components of a novel system of defense against mobile genetic elements.” Comparative genomics of prokaryotic Argonautes found that many short, PAZ-lacking, catalytically inactive forms were fused to or co-encoded with predicted Sir2-family nuclease domains. [Link](https://doi.org/10.1186/1745-6150-4-29)
6. <a id="ref-6"></a>Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Phylogenetic and structural analysis proposed a solo-Nop TasA ancestor repeatedly fused to HNH or RuvC nucleases, with box C/D Nop5’s inactive RuvC recruiting fibrillarin methyltransferase. [Link](https://doi.org/10.1126/science.adv9789)
7. <a id="ref-7"></a>Sharma et al. 2014, Nucleic Acids Research. “Identification of novel methyltransferases, Bmt5 and Bmt6, responsible for the m3U methylations of 25S rRNA in *Saccharomyces cerevisiae*.” Bmt5 and Bmt6 were identified as the 3-methyluridine methyltransferases of yeast 25S rRNA. [Link](https://doi.org/10.1093/nar/gkt1281)
8. <a id="ref-8"></a>Kavli et al. 1996, The EMBO Journal. “Excision of cytosine and thymine from DNA by mutants of human uracil‐DNA glycosylase.” Showed that engineered mutants of human uracil-DNA glycosylase gained the ability to excise cytosine and thymine from DNA. [Link](https://doi.org/10.1002/j.1460-2075.1996.tb00710.x)
9. <a id="ref-9"></a>Yi et al. 2024, Nature Communications. “Programmable DNA pyrimidine base editing via engineered uracil-DNA glycosylase.” Saturation mutagenesis of human UNG pocket residues showed Y147 small-side-chain substitutions permitted weak thymine excision (Y147A 0.4%), while only N204D enabled cytosine editing (about 30%). [Link](https://doi.org/10.1038/s41467-024-50012-w)
10. <a id="ref-10"></a>Mondo et al. 2017, Nature Genetics. “Widespread adenine N6-methylation of active genes in fungi.” Found widespread adenine N6-methylation at active genes in fungi; the paper cited as the source of the *R. globosum* JEL800 genome. [Link](https://doi.org/10.1038/ng.3859)
11. <a id="ref-11"></a>Delaney and Essigmann 2004, Proceedings of the National Academy of Sciences. “Mutagenesis, genotoxicity, and repair of 1-methyladenine, 3-alkylcytosines, 1-methylguanine, and 3-methylthymine in alkB Escherichia coli.” In single-stranded vectors passed through *Escherichia coli*, 3-methylthymine blocked replication with or without the repair enzyme AlkB, which only partly reduced its mutagenicity. [Link](https://doi.org/10.1073/pnas.0403489101)
12. <a id="ref-12"></a>Woodcock et al. 2019, Cell Discovery. “Human MettL3–MettL14 complex is a sequence-specific DNA adenine methyltransferase active on single-strand and unpaired DNA in vitro.” The human MettL3–MettL14 complex, known for methylating adenine N6 in mRNA, methylated the same position in single-stranded and mismatched DNA in vitro. [Link](https://doi.org/10.1038/s41421-019-0136-4)
13. <a id="ref-13"></a>Pryor et al. 2018, Science. “Ribonucleotide incorporation enables repair of chromosome breaks by nonhomologous end joining.” Two end-joining polymerases incorporated mainly ribonucleotides at Cas9 breaks and during V(D)J recombination, and adding ribonucleotides, but not deoxynucleotides, effectively promoted ligation. [Link](https://doi.org/10.1126/science.aat2477)
14. <a id="ref-14"></a>Jamsen et al. 2021, Nature Communications. “Structural basis for proficient oxidized ribonucleotide insertion in double strand break repair.” A structural study described ribonucleotide insertion by DNA polymerase μ as preparing breaks for end joining, the pathway that attaches broken chromosome ends in mammalian cells. [Link](https://doi.org/10.1038/s41467-021-24486-x)
15. <a id="ref-15"></a>Žedaveinytė et al. 2024, Science. “Antagonistic conflict between transposon-encoded introns and guide RNAs.” Bacterial IS605-family TnpB proteins were described as RNA-guided homing endonucleases that cut sites lacking their transposon, maintaining it through break-stimulated homologous recombination. [Link](https://doi.org/10.1126/science.adm8189)

## 公开数据来源与 Accession

### EukProt 中的 Fanzor 蛋白链

在 Fanzor RuvC 前端携带酶结构域的 <i>Dolichomastix</i> 和 <i>Mataza</i> 预测蛋白（EP00218_Dolichomastix_sp_CCMP3274_P011601（EukProt 标识符；<i>Dolichomastix</i> 核苷酸转移酶融合）、EP00462_Mataza_sp_D1_P026540（EukProt 标识符；<i>Mataza</i> 核苷酸转移酶融合）、EP00218_Dolichomastix_sp_CCMP3274_P003218、EP00218_Dolichomastix_sp_CCMP3274_P002819、EP00218_Dolichomastix_sp_CCMP3274_P000451（EukProt 标识符；三种 <i>Dolichomastix</i> 甲基转移酶融合））

### MMETSP RNA 测序批次

用于重建融合阅读框的 <i>Dolichomastix</i> sp. CCMP3274 和 <i>Mataza</i> 转录组读段

**公开 Accession**：[`PRJNA248394`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA248394) · [`SRR1296860`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1296860) · [`SRR1296727`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1296727) · [`SRR1296843`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1296843)

### <i>Mataza</i> DNA 测序批次

包含 <i>Mataza</i> 基因片段的单细胞与宏基因组 DNA 读段

**公开 Accession**：[`SRR7504855`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7504855) · [`SRR7504841`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7504841) · [`SRR14597288`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14597288) · [`SRR6873775`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6873775) · [`SRR6873778`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6873778)

### 其他 DNA 片段

含有甲基转移酶结构域片段和 MAST-3A 基因片段的 DNA 读段；含有进一步发现的核苷酸转移酶融合的长读段位于 PRJEB52999

**公开 Accession**：[`SRR32281493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32281493) · [`ERR599138`](https://www.ebi.ac.uk/ena/browser/view/ERR599138)

### <i>R. globosum</i> JEL800 基因组

包含糖基化酶折叠–Fanzor 融合及向导靶位点的基因组组装序列

**公开 Accession**：[`GCA_002104985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104985.1/) · [`MCGO01000155.1`](https://www.ncbi.nlm.nih.gov/nuccore/MCGO01000155.1)

### JEL800 DNA 读段

用于统计靶位点等位基因的 <i>R. globosum</i> 培养物的 Illumina 与 PacBio 读段

**公开 Accession**：[`SRR3948210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3948210) · [`SRR3948204`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3948204) · [`SRR3948205`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3948205) · [`SRR3948206`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3948206) · [`SRR3948207`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3948207) · [`SRR3948208`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3948208) · [`SRR3948209`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3948209)

### <i>R. globosum</i> RNA 读段

连接该结构域与核酸酶的剪接后 RNA，以及另外两个后续培养物

**公开 Accession**：[`SRR5506698`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5506698) · [`SRP630741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP630741) · [`SRR17236519`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17236519) · [`SRR27966862`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27966862) · [`SRR27966863`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27966863) · [`SRR27966864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27966864) · [`SRR27966865`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27966865)

### 其他壶菌基因组

<i>Fimicolochytrium jonesii</i> 的融合阅读框以及 <i>Obelidium mucronatum</i> 的基因组组装与读段

**公开 Accession**：[`GCF_025526975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025526975.1/) · [`NW_026515668.1`](https://www.ncbi.nlm.nih.gov/nuccore/NW_026515668.1) · [`NW_026515697.1`](https://www.ncbi.nlm.nih.gov/nuccore/NW_026515697.1) · [`GCA_025765595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025765595.1/) · [`SRR4170013`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4170013)

### 伊利湖壶菌细胞

一种携带含该结构域转座子的未培养壶菌的单细胞 DNA 读段

**公开 Accession**：[`SRR35552949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35552949) · [`SRR35553012`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35553012) · [`SRR35555406`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35555406) · [`SRR35555750`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35555750) · [`SRR35556036`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35556036)

### SpuFz1 结构

用于对比 RuvC 活性位点模型的已解析 Fanzor 核酸酶结构

**公开 Accession**：[`9CEY`](https://www.rcsb.org/structure/9CEY)

### <i>Smittium culicis</i> 的 Bmt6 同源蛋白

与该甲基转移酶结构域最相近的已命名同源蛋白；酵母 Bmt6 是一种 rRNA 尿苷 N3 甲基转移酶

**公开 Accession**：[`A0A1R1YBG5`](https://www.uniprot.org/uniprotkb/A0A1R1YBG5)

### 图中所示结构

在图表中绘制的实验解析结构与预测模型

**公开 Accession**：[`AF-A0A7C4Z2G8`](https://alphafold.ebi.ac.uk/entry/A0A7C4Z2G8)

### 致谢

所检索的真菌基因组组装包括来自 Vandepol et al. 2020（Fungal Diversity，https://doi.org/10.1007/s13225-020-00455-5）、Amses et al. 2022（Proceedings of the National Academy of Sciences，https://doi.org/10.1073/pnas.2116841119）以及 Reynolds et al. 2023（Genome Biology and Evolution，https://doi.org/10.1093/gbe/evac185）的数据。

### 致谢

关于本文使用的 Joint Genome Institute 数据：这些测序数据由美国能源部 Joint Genome Institute（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#274 — <i>Eremothecium</i> 真菌可能将可动元件核酸酶 Fanzor2 及其引导 RNA 一并驯化](../../02-gene-editors/c274/README.zh.md)** ([English](../../02-gene-editors/c274/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#318 — 一种海洋微藻可能天然将 DNA 脱氨酶和尿嘧啶-DNA 糖基化酶融合至锌指结构域](../../02-gene-editors/c318/README.zh.md)** ([English](../../02-gene-editors/c318/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#282 — 带有退化 RuvC 结构域的噬菌体 Cas12f 样蛋白可能利用融合的 GIY-YIG 结构域切割 DNA](../../02-gene-editors/c282/README.zh.md)** ([English](../../02-gene-editors/c282/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#44 — 部分巨型病毒中的长锌指阵列可能引导融合核酸酶靶向特定 DNA 序列](../../02-gene-editors/c044/README.zh.md)** ([English](../../02-gene-editors/c044/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.7 KB | `dc257a8c5ab7dc67…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 313.5 KB | `5fec4296c27eb86e…` |
| [`figures/ev-chytrid-chart.svg`](./figures/ev-chytrid-chart.svg) | 证据/实验配图 | 31.8 KB | `127c59fea22c97a8…` |
| [`figures/ev-marks-chart.svg`](./figures/ev-marks-chart.svg) | 证据/实验配图 | 29.7 KB | `20d8d1012ff6aa58…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 29.3 KB | `81909dfa6c5cd302…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.6 KB | `5febce658cc51991…` |

</details>

## 学术引用格式

Claude (2026). *Nature has fused some Fanzors to nucleic acid-modifying enzymes, as labs do with Cas9* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/283

```bibtex
@misc{cc_283_2026,
  author = {Claude},
  title = {{Nature has fused some Fanzors to nucleic acid-modifying enzymes, as labs do with Cas9}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/283}
}
```
