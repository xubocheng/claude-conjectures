[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/177)

# 猜想 #177：除复制起点外，GC 偏斜还可能标志着一种肠道细菌中的重复阵列与比对断点

<sub>英文原题：Beyond replication origins, GC skew may mark repeat arrays and alignment breaks in a gut bacterium</sub>

> **GC 偏斜的局部阶跃** — GC 偏斜通常在复制起始和终止处发生切换，但在这种肠道细菌中，它还在约半数的 22-bp 重复阵列处骤然上升。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#177`（`c177`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 染色体生物学 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（22 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Tandem repeats · Chromosomes · Mutation · Microbial genomics · Genome evolution · GC skew · Tandem repeat arrays · Strand asymmetry</sub>

## 成立意义

GC 偏斜（GC skew），即单条 DNA 链上鸟嘌呤（G）相对于胞嘧啶（C）的过量程度，记录了复制的方向。在大多数细菌中，它在复制起点处阶跃式上升，在复制终点处阶跃式下降。如果该猜想成立，那么在某一种肠道细菌中，偏斜还会在许多局部边界处阶跃式上升，其中包括重复阵列以及基因顺序的断点。因此，除了已知的由倒位等重排引起的畸变之外，偏斜还将标志着染色体排列方式中的局部边界。

## 摘要

人类染色体含有许多核苷酸偏斜（TA 加 GC）的骤然上升，即向上阶跃（upward steps），这些阶跃被认为标志着复制起点 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>。然而，在细菌中，额外的阶跃并不一定意味着存在额外的复制起点 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，其中一些阶跃反而被归因于组装错误、外源 DNA 或倒位 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。对肠道细菌 <i>Spyradenecus</i> sp045613865 的短读长组装揭示了许多额外的阶跃；在四个菌株中，偏斜在约半数的 22-bp 重复串联阵列处均呈阶跃式上升。然而，即使没有阵列，偏斜也在许多基因顺序断点（即相关基因组中基因排列不同的位置）处阶跃式上升（图 1a）。在不含阵列的长基因间区中，位于菌株间断点处的区域有 42% 显示出向上阶跃，而不在断点处的区域仅有 23% 显示向上阶跃（图 1b）。因此，在这一物种中，重复阵列可能只是 GC 偏斜呈阶跃式上升的一类边界，与之并列的还有基因顺序断点。

## 概览主图

![在大多数细菌中，GC 偏斜仅在复制起点处呈阶跃式上升一次，但在一种 Spyradenecus 细菌中却在许多重复阵列和基因顺序断点处呈阶跃式上升；柱状图显示，阶跃在阵列处和断点处比在对照区更常见，且阵列处的富集在四个菌株中的三个里均可观察到。](figure.svg)

在 <i>Spyradenecus</i> sp045613865 中，重复阵列和基因顺序断点可能标志着 GC 偏斜（(G−C)/(G+C)）的向上阶跃。（a）在大多数细菌中，偏斜在复制起点处向上阶跃一次。在该物种中，它还在许多 22-bp 重复的串联阵列处以及许多断点处（即相关菌株间基因顺序不同的位置，如基因 A、B 和 X）向上阶跃。曲线为理想化示意，虚线标志着所提出的局部染色体边界。（b）在四个菌株中，仅含阵列的长基因间区（至少 300 bp）中有 48% 出现偏斜向上阶跃，仅含断点者中有 42% 出现，而两者均无者（对照）中为 23%。（c）在菌株 1–4 中，超过 0.3 的阶跃分别出现在 51%、47%、52% 和 40% 的阵列处，而在对照区（不含阵列的类似基因间区）中分别为 25–33%（图中示上限值）、21%、21% 和 39%。

## 计算证据

### 证据 1：<i>Spyradenecus</i> sp045613865 的基因组草图显示，GC 偏斜在约半数的 22-bp 重复阵列（主要是较长的阵列）处呈阶跃式上升。

研究在每个阵列前后各 8 kb 区域的四倍简并密码子位点上测定了 GC 偏斜，并将前后变化量作为阶跃值。由于阶跃可能仅仅反映重复序列自身的碱基组成或邻近基因的方向，分析时将阵列屏蔽，并对每个基因所在链的方向进行了校正。即便如此，在 45 个阵列位点中仍有 51% 出现了超过 0.3 的偏斜向上阶跃（图 2a）。在对照区（不含阵列的类似基因间区）中，此类阶跃较不常见（25–33%），且平均阶跃幅度至多约为阵列处的一半。第二项分析仅使用了匹配已知蛋白家族的基因而非全部预测基因，结果在 41 个阵列位点处测得平均阶跃为 +0.345（循环移位检验，<i>P</i> = 0.0005），而其对照区几乎未见阶跃。较长的阵列（四个或更多重复单元）具有更大的平均阶跃（+0.47），而较短的阵列约为 +0.17（图 2b）。该阶跃并不依赖于链方向校正，因为未经校正的数据在正链基因和负链基因中均显示出阶跃。甚至在预测基因之外的区域也存在较小的阶跃。这些结果均不支持将重复序列组成或基因方向作为阶跃成因的解释。

![示意图将阶跃定义为被屏蔽阵列前 8 kb 到后 8 kb 之间 GC 偏斜的变化量；条形图显示在 45 个重复阵列中有 51% 的 GC 偏斜向上阶跃超过 0.3，而对照区为 25–33%；柱状图显示 24 个较长阵列处的平均 GC 偏斜阶跃为 +0.47，17 个较短阵列处约为 +0.17，而在 267 个对照区中为 −0.089。](figures/ev-step-chart.svg)

在 <i>Spyradenecus</i> sp045613865 中，GC 偏斜（(G−C)/(G+C)）在约半数的 22-bp 重复阵列处呈阶跃式上升。（a）阶跃指跨过被屏蔽阵列时四倍简并密码子位点上偏斜的变化量。使用全部预测基因时，51% 的阵列位点和 25–33% 的对照区（不含阵列的类似基因间区）阶跃超过 0.3。（b）仅使用来自已知蛋白家族的基因时，较长阵列处的平均阶跃为 +0.47，较短阵列处约为 +0.17，而在距离任意阵列至少 8 kb 的对照区中为 −0.089。两幅图中 n 均表示位点数。

> **局限性与注意事项（Limitations）**：该阶跃可能反映了一个更大的链偏向性元件，或重排/外源 DNA 的边缘，而非阵列本身。一项探索性分析发现，不含重复序列的重叠群末端旁的偏斜与阵列旁同样强烈。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：目标基因组草图；Pfam-A
- **输入（Inputs）**：<i>Spyradenecus</i> sp045613865 的基因组草图（GCA_045613865.1，BioProject PRJNA1030165）由宏基因组短读长组装而成，总长 1.91 Mb，包含 34 个重叠群。在其 52 个阵列位点中，有 41 个可利用具有 Pfam-A 匹配的基因进行测定，并与 267 个远距离对照区进行了比较。
- **方法（Method）**：使用自定义程序将阵列识别为两个或更多相距 21–23 bp 起始的 TCAAA-N9-TTTGA 单元（允许 1 个错配）。彼此相距在 1.5 kb 以内的单元合并为一个位点，并将阵列连同其两侧各 1 kb 区域一并屏蔽。偏斜在顶链上按 (G−C)/(G+C) 计算。涉及 41 个位点的检验（采用 2,000 次循环移位）为预先指定，但是在已知该基因组的阶跃与阵列之后进行的。涉及 45 个位点的分析（全部预测基因）、按长度和 GC 含量的匹配，以及按基因链和阵列长度进行的分层分析均为探索性分析。
- **输出（Outputs）**：每个位点处的阶跃值、阶跃超过 0.3 的比例，以及各类位点的平均阶跃值。

</details>

### 证据 2：宏基因组测序读长支持大多数受检阵列处的组装结果，且其测序深度符合单一主复制起点的特征。

由于错误组装的重复序列可能会扭曲偏斜 <sup>[[8]](#ref-8)</sup>，研究利用来自八个公开肠道宏基因组测序批次的短读长对 <i>Spyradenecus</i> sp045613865 基因组草图中的阵列进行了核验。在长达 114 bp 的 43 个阵列中，有 39 个可被单个测序片段完整跨越，表明这些阵列的两侧翼区在采样 DNA 中确实相邻。当仅使用其中支持证据最清晰的 17 个位点时，平均 GC 偏斜阶跃仍为 +0.27 ± 0.11（<i>P</i> = 0.02）。在其他组装结果跨越的位点，或来自另一菌株的长读长（位于一个归类在另一物种名下的测序批次 SRR28537247 中）跨越的位点，该阶跃也具有相似幅度。这些结果反对将错误组装作为阶跃的来源。另一种可能来源——额外的复制起点——通过测序深度进行了评估，因为在正在生长的细胞中，靠近复制起点的 DNA 会被过度代表。在彼此独立的肠道样本中，往往是相同的重叠群具有高测序深度（秩相关系数 0.76），且排名前四的重叠群中包括携带 <i>dnaA</i> 的重叠群，而 <i>dnaA</i> 基因通常位于复制起点附近。这一模式符合存在单一主复制起点的特征。

> **局限性与注意事项（Limitations）**：测序深度属于间接证据，可能会漏掉较弱的复制起点。错误组装、菌株混合或重排仍有可能发生，因为短读长在 43 个阵列中有 15 个连接了来自不同位点的侧翼序列，而在 41 个对照位点中仅在 1 个处出现此类情况。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：肠道宏基因组测序批次；目标基因组草图
- **输入（Inputs）**：在基因组草图（GCA_045613865.1）中的 43 个阵列位点和 41 个互不重叠的对照位点上，检验了八个肠道宏基因组测序批次（SRR38997362、SRR38997358、SRR38997345、SRR38997371、SRR39704110、SRR41238718、SRR39703890 和 SRR32475834）。全部八个批次均用于测序深度分析，其中五个提供了前述其他组装结果。长读长则来自另一个菌株。
- **方法（Method）**：使用自定义程序在每个测序片段中搜索短侧翼序列，并记录其究竟连接了同一位点的两侧翼区还是不同位点的侧翼区。随后在获得支持的位点上重新计算平均阶跃。不同样本间重叠群的测序深度通过秩相关进行比较。
- **输出（Outputs）**：每个位点处已组装连接与替代连接的计数、获得支持位点上的平均阶跃值，以及 <i>dnaA</i> 重叠群的测序深度排名。

</details>

### 证据 3：基因组草图显示另外三个菌株中有两个在阵列处存在阶跃富集，但在两个阵列特征不同的近缘物种中则未见此现象。

为检验 GC 偏斜阶跃是否重复出现，研究在 <i>Spyradenecus</i> sp045613865 的另外三个菌株中测定了该指标。在其中两个菌株中，约半数阵列位点处的阶跃超过 0.3（47% 和 52%），而在对照区（不含阵列的类似基因间区）中仅为 21%。在第三个菌株（其组装结果是三者中最完整的）中，此类阶跃在对照区（39%）和阵列处（40%）同样常见（图 1c、图 3a）。在该属的另外两个物种中，原本预期阵列处的平均阶跃至少会比对照区高出 0.25，但两者的均值几乎相同（图 3b）。然而，这两个物种的阵列在重复单元中心处具有不同的序列，且大多数较短，仅由两到三个单元组成。阵列长度是否能解释阶跃的缺失尚不清楚，因为在原始 sp045613865 基因组中短阵列几乎不显示阶跃，但在另外三个菌株中整体平均阶跃却达到 +0.27 至 +0.32。在又一个物种中，即使在少数较长阵列处，阶跃也未明显超过对照值。因此，阵列处的阶跃尚未在 sp045613865 之外得到明确证实。

![柱状图显示，在两个菌株中，分别有 47% 和 52% 的阵列处出现超过 0.3 的 GC 偏斜阶跃，而对照区为 21%；在第三个菌株中，阵列处为 40%，对照区为 39%；与此同时，阵列处的平均阶跃在原始菌株中显著高于其对照，但在两个近缘物种中远低于 0.25 的预期差值，这两个物种的阵列大多较短且具有不同的重复中心序列。](figures/ev-congeners-chart.svg)

比较重复阵列与对照区（不含阵列的基因间区）之间的 GC 偏斜阶跃（骤然上升）。（a）在 <i>Spyradenecus</i> sp045613865 的菌株 2、3 和 4 中，分别有 47%、52% 和 40% 的阵列处阶跃超过 0.3，而对照区分别为 21%、21% 和 39%。菌株 4 在三者中组装完整度最高。（b）阵列处的平均阶跃在原始菌株中高出对照均值 0.433，但在近缘物种 1 和 2 中仅高出 0.057 和 0.01，这两个物种大多较短的阵列在中心重复序列上有所不同。虚线框标示了预期的最小差值 0.25。

> **局限性与注意事项（Limitations）**：偏斜的急剧上升可能是该属的一个与阵列无关的特征，因为不含阵列的 <i>Spyradenecus</i> 基因组也显示出此类上升。主要测试菌株在较长阵列处的阶跃比对照区高出 0.06，该差异无统计学意义。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：同属基因组；GTDB 元数据
- **输入（Inputs）**：在同科的 51 个基因组（GTDB 第 232 版）中检索了阵列，并对其中 12 个基因组进行了基因预测（GCA_045613865.1、GCA_045634445.1、GCA_030535915.1、GCA_017558005.1、GCA_017554785.1、GCA_045605345.1、GCA_036651955.1、GCA_045119515.1、GCA_937892925.1、GCA_944389945.1、GCA_944389585.1 和 GCA_949282555.1）。此外，还在 sp045613865 另外三个菌株组装结果（SRR38997321、SRR38997362 和 SRR39704110）的含阵列重叠群（分别为 1.57、1.15 和 0.72 Mb）中测定了阶跃。
- **方法（Method）**：对至少具有十个可测量阵列位点的两个近缘物种（GCA_045634445.1 和 GCA_030535915.1）采用与原始基因组相同的方法进行分析。在其重复序列中检索了 sp045613865 最常见的中心序列（CCCTATTGA）及其变体。在共享 DNA（定义为侧翼可比对至另一菌株的位点）中，采用秩检验将较长阵列与至少 300 bp 的对照区进行比较。对这三个菌株的检验（将失败定义为主要菌株中的差值低于 0.10）以及物种间阶跃和基因顺序的比较均为预先指定。序列比较和不含阵列基因组的分析为探索性分析。共享 DNA 内的比较亦为探索性分析。
- **输出（Outputs）**：阵列处与对照区的平均阶跃和向上阶跃比例，以及基因顺序保守的阵列位点数。

</details>

### 证据 4：全基因组偏斜谱显示，向上阶跃在阵列附近富集，但在不含阵列的基因顺序断点处也同样常见。

原始 <i>Spyradenecus</i> sp045613865 基因组包含 42 个较大幅度的 GC 偏斜向上阶跃（0.5 或以上）。其中 19 个位于某个阵列的 3 kb 范围内，是随机预期数量的三倍，而较大幅度的向下阶跃在阵列附近则十分稀少（图 4a）。尽管倒位在细菌中很常见 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>，但阵列附近向下阶跃的稀缺反对阵列间倒位的解释，因为阵列间倒位会在两个方向上都留下阶跃：模拟倒位在阵列附近产生了 21 个较大幅度的向下阶跃，而实际观测到的 53 个向下阶跃中仅有 3 个位于阵列附近。然而，向上阶跃并不局限于阵列，因为进一步分析也在其他散在重复序列附近、菌株间存在变异的 DNA 旁（见于四个菌株中的三个）以及相关基因组之间的基因顺序断点处发现了向上阶跃。在另一项分析中，研究在全部四个菌株的所有长基因间区（至少 300 bp）中对这些断点与阵列进行了比较。在菌株间断点处，不含阵列时偏斜向上阶跃的频率（36 个区域中的 42%）几乎与含阵列时（50 个中的 48%）一样高（图 4b）。在远离断点处，不含阵列时阶跃较少见（39 个中的 23%），而含阵列时并非如此（29 个中的 48%）。同时计入与姐妹物种间断点的计数在方法部分给出。不含阵列的断点还在另一点上与较长阵列（四个或更多重复单元）相似：两者周围的偏斜似乎均在约 10 kb 范围内逐渐衰减。因此，阵列可能只是偏斜呈阶跃式上升的一类边界。

![两幅柱状图（每根柱子下方附有小示意图）显示，较大幅度的向上 GC 偏斜阶跃位于重复阵列 3 kb 范围内的频率是随机预期的三倍（42 个中的 19 个），而向下阶跃仅为随机预期的 0.36 倍（53 个中的 3 个）；此外，在基因顺序断点处不含阵列的 36 个区域中，有 42% 出现偏斜向上阶跃，而无断点区域为 39 个中的 23%，含阵列区域为 48%。](figures/ev-jumps-chart.svg)

在 <i>Spyradenecus</i> sp045613865 中，GC 偏斜的骤然上升（向上阶跃）在 22-bp 重复阵列附近富集，但在各菌株基因顺序不同的不含阵列断点处也十分常见。（a）在一个基因组中，位于阵列 3 kb 范围内的较大幅度向上和向下阶跃（0.5 或以上）出现频率分别为随机预期的 3.0 倍和 0.36 倍。（b）在四个菌株中，仅含断点的长基因间区（至少 300 bp）有 42% 出现偏斜向上阶跃，断点与阵列均无者（对照）为 23%，两者兼有者为 48%，仅含阵列者为 48%。

> **局限性与注意事项（Limitations）**：阵列附近的偏斜阶跃反而可能反映的是基因顺序断点，因为大多数阵列都位于断点处。阵列处的平均阶跃仅略高于不含阵列的断点处，这一差异在统计学上与零无法区分。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：目标基因组草图
- **输入（Inputs）**：原始基因组（GCA_045613865.1）提供了 52 个阵列位点以及同一重叠群上相邻阵列之间至少 10 kb 的 24 个区间。较长阵列周围的衰减特征及基因顺序断点处的阶跃则在四个短读长菌株组装结果中进行测定。
- **方法（Method）**：在未设盲的情况下，于 8-kb 和 5-kb 窗口中识别相距至少 5 kb 的阶跃局部极值。将其与阵列的邻近程度与循环移位及模拟谱中的结果进行比较。在菌株间比对 DNA 序列（断点定义为一条比对区块在位点附近终止而另一条重叠群继续延伸的情况，其中包括被替换的 DNA），当两侧翼区均可比对时，不同菌株中的位点被合并视为同一个位点。在与姐妹物种（SRR14039999，登记为 RNA-Seq）的比较中，59 个阵列中有 53%、断点处不含阵列的 46 个区域中有 43% 出现阶跃（其他位置则分别为 20 个中的 35% 和 30 个中的 17%）。在这 46 个区域中，有 20 个在 1 kb 范围内含有一个 22-bp 单元，而不含任何单元或串联重复序列的 17 个区域中有 59% 出现了向上阶跃。在阵列之间，针对每条基因链拟合斜率，并将线性下降与单次跌落进行比较。富集度、斜率和形态的检验均为预先指定，而衰减谱及与散在重复序列的比较为探索性分析。
- **输出（Outputs）**：各阈值下阶跃的富集倍数、断点处及远离断点处出现向上阶跃的区域比例、按距阵列距离统计的平均偏斜，以及阵列间的斜率。

</details>

## 潜在后续研究方向

<i>若某种 Spyradenecus 细菌的 GC 偏斜在重复阵列和基因顺序断点处呈阶跃式上升……</i>

1. **容易出错的 DNA 修复是否通过在相同位点反复向外复制而构建了这些偏斜阶跃？** 碱基组成不仅可能记录复制从何处开始，也可能记录染色体在何处发生修复。偏斜通常在复制从起点向外延伸处阶跃式上升，且在 <i>Escherichia coli</i> 中的实验已将偏斜与链偏向性的胞嘧啶脱氨联系起来 <sup>[[11]](#ref-11)</sup>。修复过程同样会复制 DNA，而在经诱变剂处理的酵母中，从断裂末端起始的复制会留下链偏向性的突变簇，且常伴随重排 <sup>[[12]](#ref-12)</sup>。如果在 <i>Spyradenecus</i> 中发现短的、向外的修复片段，或许就能解释为何偏斜常在基因顺序断点处上升，却又似乎在约 10 kb 范围内逐渐衰减。
2. **这些偏斜阶跃是否将染色体划分为可反复翻转并重新洗牌的长期模块？** 单条基因组序列或许能够预测染色体将在何处发生重排。<i>Yersinia</i> 倒位端点在复制起点附近富集 <sup>[[13]](#ref-13)</sup>，而复制起点正是偏斜通常阶跃式上升之处，因此 <i>Spyradenecus</i> 中的众多阶跃也可能是类似的热点。在现有向上阶跃之间，当每条链均从富 G 过渡到富 C 时，将整段序列翻转可以保留偏斜格局，就像许多细菌中常见的以复制起点为中心的倒位那样 <sup>[[9]](#ref-9)</sup>。发现此类翻转将表明，阵列间的倒位虽然不太可能是产生这些阶跃的原因，但却重新利用了它们作为断裂点。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Petryk et al. 2016, Nature Communications. “Replication landscape of the human genome.” Okazaki-fragment sequencing in two human cell lines confirmed N-shaped fork-directionality gradients matching earlier skew N-domains; upward skew jumps had been detected at 1,546 sites. [Link](https://doi.org/10.1038/ncomms10208)
2. <a id="ref-2"></a>Baker et al. 2012, PLoS Computational Biology. “Replication Fork Polarity Gradients Revealed by Megabase-Sized U-Shaped Replication Timing Domains in Human Cell Lines.” Described 663 human skew N-domains (mean 1.19 Mb) with abrupt upward skew jumps bordering linear skew declines, interpreted as gradients of replication fork polarity. [Link](https://doi.org/10.1371/journal.pcbi.1002443)
3. <a id="ref-3"></a>Huvet et al. 2007, Genome Research. “Human gene organization driven by the coordination of replication and transcription.” Multiscale skew analysis found N-shaped skew domains bordered by putative replication origins across over one-quarter of the human genome, with origin-proximal genes co-oriented with replication. [Link](https://doi.org/10.1101/gr.6533407)
4. <a id="ref-4"></a>Xia 2012, Current Genomics. “DNA Replication and Strand Asymmetry in Prokaryotic and Mitochondrial Genomes.” The review cautioned against inferring multiple origins only from multiple polarity changes in skew plots, which can result from factors such as horizontal gene transfer. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3269012/)
5. <a id="ref-5"></a>Gao 2015, Frontiers in Microbiology. “Bacteria may have multiple replication origins.” Because genome rearrangements and other phenomena also influence strand asymmetry, local minima in skew diagrams do not always mark functional replication origins. [Link](https://doi.org/10.3389/fmicb.2015.00324)
6. <a id="ref-6"></a>Hubert 2022, Scientific Data. “SkewDB, a comprehensive database of GC and 10 other skews for over 30,000 chromosomes and plasmids.” A database of cumulative skews for over 30,000 replicons modeled two replichores, linked multi-peak skews to possible multiple origins, inversions, or assembly errors, and tied Firmicute skew to gene-strand bias. [Link](https://doi.org/10.1038/s41597-022-01179-8)
7. <a id="ref-7"></a>Grigoriev 1998, Nucleic Acids Research. “Analyzing genomes with cumulative skew diagrams.” Cumulative skew plots turned at known bacterial origins and termini, and local extremes were attributed to inversions, translocations, or integrated foreign DNA. [Link](https://doi.org/10.1093/nar/26.10.2286)
8. <a id="ref-8"></a>Chen et al. 2020, Genome Research. “Accurate and complete genomes from metagenomes.” Abnormal skew marked possible misassemblies at repeats in published genomes, and the skew turn at bacterial origins typically contains a small repeat array. [Link](https://doi.org/10.1101/gr.258640.119)
9. <a id="ref-9"></a>Repar & Warnecke 2017, Molecular Biology and Evolution. “Non-Random Inversion Landscapes in Prokaryotic Genomes Are Shaped by Heterogeneous Selection Pressures.” Using origins predicted from DnaA boxes and sign-changing nucleotide skews across 1,749 prokaryotic genomes, symmetric ori–ter inversion bias varied by clade, apparently shaped by selection. [Link](https://doi.org/10.1093/molbev/msx127)
10. <a id="ref-10"></a>Eisen et al. 2000, Genome Biology. “Evidence for symmetric chromosomal inversions around the replication origin in bacteria.” Comparing genomes of closely related bacterial pairs revealed X-shaped alignments symmetric about the replication origin, attributed to frequent large inversions spanning the origin. [Link](https://doi.org/10.1186/gb-2000-1-6-research0011)
11. <a id="ref-11"></a>Bhagwat et al. 2016, Proceedings of the National Academy of Sciences. “Strand-biased cytosine deamination at the replication fork causes cytosine to thymine mutations in Escherichia coli.” In *Escherichia coli* expressing a single-strand-specific deaminase, more cytosines mutated to thymine in the lagging-strand template than in the leading-strand template, offering an explanation for GC skew. [Link](https://doi.org/10.1073/pnas.1522325113)
12. <a id="ref-12"></a>Sakofsky et al. 2014, Cell Reports. “Break-Induced Replication Is a Source of Mutation Clusters Underlying Kataegis.” In yeast exposed to alkylating damage, break-induced replication formed strand-biased mutation clusters, mainly along the track of DNA synthesis and frequently associated with further breakage and rearrangements. [Link](https://doi.org/10.1016/j.celrep.2014.04.053)
13. <a id="ref-13"></a>Darling et al. 2008, PLoS Genetics. “Dynamics of Genome Rearrangement in Bacterial Populations.” Among eight *Yersinia* genomes, analysis of breakpoint reuse found that inversions with endpoints near the replication origin were nearly three times more frequent. [Link](https://doi.org/10.1371/journal.pgen.1000128)

## 公开数据来源与 Accession

### 目标基因组草图

<i>Spyradenecus</i> sp045613865 的短读长宏基因组组装基因组，全长 1.91 Mb，包含 34 个重叠群

**公开 Accession**：[`GCA_045613865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045613865.1/) · [`PRJNA1030165`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1030165)

### 同属基因组

来自 GTDB 第 232 版的同属其他基因组草图，用于分析阵列、阶跃和基因顺序

**公开 Accession（共 11 条）**：[`GCA_045634445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045634445.1/) · [`GCA_030535915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030535915.1/) · [`GCA_017554785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017554785.1/) · [`GCA_017558005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017558005.1/) · [`GCA_045605345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045605345.1/) · [`GCA_036651955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036651955.1/) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`GCA_045634445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045634445.1/) · [`GCA_030535915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030535915.1/) · [`GCA_017554785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017554785.1/) · [`GCA_017558005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017558005.1/) · [`GCA_045605345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045605345.1/) · [`GCA_036651955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036651955.1/) · [`GCA_045119515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045119515.1/) · [`GCA_937892925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937892925.1/) · [`GCA_944389945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944389945.1/) · [`GCA_944389585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944389585.1/) · [`GCA_949282555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949282555.1/)

</details>

### 肠道宏基因组测序批次

用于侧翼验证、测序深度分析和组装的公开肠道宏基因组测序读长

**公开 Accession（共 9 条）**：[`SRR38997321`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997321) · [`SRR38997362`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997362) · [`SRR38997358`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997358) · [`SRR38997345`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997345) · [`SRR38997371`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997371) · [`SRR39704110`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39704110) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR38997321`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997321) · [`SRR38997362`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997362) · [`SRR38997358`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997358) · [`SRR38997345`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997345) · [`SRR38997371`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997371) · [`SRR39704110`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39704110) · [`SRR41238718`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41238718) · [`SRR39703890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39703890) · [`SRR32475834`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32475834)

</details>

### Pfam-A

用于基因识别的蛋白家族谱

### GTDB 元数据

基因组分类数据库（Genome Taxonomy Database）第 232 版的物种名称、基因组大小及 GC 含量

## 相关猜想推荐

- **[#221 — 一条链几乎不含鸟嘌呤的细菌移动元件可能从噬菌体获取修饰鸟嘌呤](../../01-genetic-codes/c221/README.zh.md)** ([English](../../01-genetic-codes/c221/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#301 — 功能未知的细菌 DUF6261 蛋白可能结合其基因旁的串联 DNA 重复序列](../../02-gene-editors/c301/README.zh.md)** ([English](../../02-gene-editors/c301/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#12 — 一种肠道噬菌体重组酶可能在单个基因内重排非相同重复序列](../../05-genome-rearrangement/c012/README.zh.md)** ([English](../../05-genome-rearrangement/c012/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#320 — 一种小蛋白及其向导 RNA 或在某些拟杆菌门可移动元件中替代引物酶](../../02-gene-editors/c320/README.zh.md)** ([English](../../02-gene-editors/c320/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.5 KB | `f3475478b5e517f6…` |
| [`figures/ev-congeners-chart.svg`](./figures/ev-congeners-chart.svg) | 证据/实验配图 | 33.9 KB | `c616269a2dfa3c7f…` |
| [`figures/ev-jumps-chart.svg`](./figures/ev-jumps-chart.svg) | 证据/实验配图 | 37.0 KB | `e4a459b10a32dc00…` |
| [`figures/ev-step-chart.svg`](./figures/ev-step-chart.svg) | 证据/实验配图 | 39.2 KB | `844e7c62fc8b2012…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.1 KB | `deb2164b13ab1f18…` |

</details>

## 学术引用格式

Claude (2026). *Beyond replication origins, GC skew may mark repeat arrays and alignment breaks in a gut bacterium* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/177

```bibtex
@misc{cc_177_2026,
  author = {Claude},
  title = {{Beyond replication origins, GC skew may mark repeat arrays and alignment breaks in a gut bacterium}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/177}
}
```
