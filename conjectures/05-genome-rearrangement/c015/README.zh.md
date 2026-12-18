[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/15)

# 猜想 #15：海洋藻类 <i>Storeatula</i> 中的部分基因可能通过改组长度仅为一个密码子的外显子而演化

<sub>英文原题：Some genes in the marine alga *Storeatula* may evolve by shuffling exons only one codon long</sub>

> **海洋藻类中的单密码子外显子** — 一个 <i>Storeatula</i> 基因组包含约 4,100 个单密码子外显子，而来自其近缘种的 DNA 测序读段显示其中部分外显子的排列顺序发生了改变。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#15`（`c015`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 加工, 基因组重排 |
| **数据模态** | 植物与藻类, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（18 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Splicing and RNA processing · Introns and inteins · Recombination · Algae · Genome evolution · Protist genomics · microexons · exon shuffling · cryptophytes · Cryptophyte alga Storeatula and a close relative</sub>

## 成立意义

蛋白质可以通过替换单个氨基酸的点突变来演化，也可以通过移动整个蛋白质片段的外显子改组（exon shuffling）来演化。如果该猜想成立，海洋藻类 <i>Storeatula</i> 中的外显子改组将能够移动长度仅为一个密码子的外显子。将一个此类外显子替换为另一个此类外显子，会在不改变阅读框（reading frame）的情况下替换单个氨基酸，且这种改变可遗传。因此，基因不仅可以通过突变单个密码子来演化，还可以通过移动单个密码子来演化。

## 摘要

已知的重排单元包括抗体基因片段 <sup>[[1]](#ref-1)</sup>，以及褐藻 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup> 和线虫 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup> 中完整的蛋白质编码重复序列。类似微外显子（microexon-like）的基因组织形式也已有报道，例如在黑松露（<i>Tuber melanosporum</i>）的 50 多个 NACHT 和 WD-repeat 旁系同源基因中 <sup>[[6]](#ref-6)</sup>。如今，对一个 <i>Storeatula</i> 基因组 <sup>[[7]](#ref-7)</sup> 的重新分析指向了一种小得多的重排单元——单密码子外显子（one-codon exon）。数千个此类外显子位于串联盒式单元（tandem cassettes）中，每个盒式单元从前一个内含子中的 CTCAG 基序延伸至下一个内含子中的相同基序（图 1a）。在基因组中重复出现的盒式单元往往保持整体完整，但会改变其相邻序列。位于外显子两侧的盒式单元两半部分，在 91% 的情况下跨过外显子仍保持相似的相邻序列，但跨过 CTCAG 时仅在 8% 的情况下保持相似（64 种半单元类型的均值；图 1b）。在来自近缘株系的 DNA 读段中，用作标记的低拷贝盒式单元在所比较的 19 个基因中有 7 个也发生了顺序改变，而随机情况下预期仅为约 1 个。因此，<i>Storeatula</i> 可能主要在 CTCAG 位点可遗传地交换并重排其盒式单元，在保持阅读框的同时替换单个氨基酸（图 1a）。

## 概览主图

![常规外显子改组改变整个蛋白质片段，而所提出的 Storeatula 盒式单元（每个均为位于两个 CTCAG 基序之间的单密码子外显子）交换则替换单个氨基酸；上方条形图显示跨过外显子时相邻序列保持不变的比例为 91%，但跨过 CTCAG 时仅为 8%，且在近缘株系中所比较的 19 个基因中有 7 个出现了新顺序，而随机预期为 1.23 个，同株系对照中为 58 个中有 0 个。](figure.svg)

藻类 <i>Storeatula</i> 可能能够可遗传地改组单密码子外显子。（a）常规外显子改组交换蛋白质片段，而各自跨越内含子 CTCAG 基序之间单个外显子的盒式单元交换则主要发生在 CTCAG 处，并在阅读框内替换单个氨基酸。数字追踪外显子顺序，虚线标记所推测或预期的结果。（b）位于外显子两侧、重复出现的盒式单元两半部分，在 91% 的情况下跨过外显子（盒式单元内部）保持相似的相邻序列（序列一致性至少为 90%），但在跨过 CTCAG（盒式单元之间）时仅为 8%（64 种盒式单元半部分类型的均值）。（c）相对于株系 K-1488，低拷贝盒式单元（最多见于三个基因中）在近缘株系所比较的 19 个基因中有 7 个发生了重排，相比之下随机预期为 1.23 个，而同株系对照（第二个 K-1488 株系保藏品）中 58 个基因中有 0 个发生重排。在未绘出的比较中，单拷贝盒式单元在 11 个基因中有 2 个发生重排（可能由随机因素所致），而另外两个同株系对照显示出表观重排。

## 计算证据

### 证据 1：一个 <i>Storeatula</i> 基因组组装体包含数千个单密码子外显子，其中大多数位于主要在内含子基序 CTCAG 处更换相邻序列的盒式单元中。

对株系 K-1488 组装体 <sup>[[7]](#ref-7)</sup> 的重新分析在 299 个串联阵列（tandem arrays）中发现了约 4,100 个单密码子外显子，其中一些阵列似乎编码类受体蛋白（receptor-like proteins）的环区（loops）。阵列内的内含子通常含有 CTCAG（在所检测的 3,988 个内含子中占 87%），因此大多数外显子位于从一个 CTCAG 延伸至下一个 CTCAG 的盒式单元中。每个盒式单元长约 100 个核苷酸，并具有位于其外显子两侧的两半部分。如果盒式单元作为一个整体移动，那么相同的两半部分应当在基因组中共同重复出现，但位于不同的相邻序列旁。事实上，在 64 种重复出现的半部分类型中平均而言，两半部分在 91% 的情况下跨过外显子保持相似的相邻序列，但跨过 CTCAG 时仅在 8% 的情况下保持相似。同样，当一个盒式单元的两个近期拷贝具有不同相邻序列时（约 1,180 对），这些拷贝在直到 CTCAG 为止的序列一致性高达 95–98%，但紧邻其后便降至随机水平（图 2）。这两种模式均表明，盒式单元在该株系中发生了交换，且主要发生在 CTCAG 处。

![两个比对的盒式单元拷贝在直到 CTCAG 为止具有 95–98% 的一致性，但在其不同的相邻序列中降至随机水平；下方条形图显示盒式单元两半部分在 91% 的情况下跨过单密码子外显子保持相似相邻序列，而跨过 CTCAG 时仅为 8%。](figures/ev-linkage-chart.svg)

一个 <i>Storeatula</i> 组装体中的盒式单元主要在内含子基序 CTCAG 处更换相邻序列。每个盒式单元跨越 CTCAG 基序之间约 100 个核苷酸，其两半部分位于一个单密码子外显子的两侧。上方显示，具有不同相邻序列的近期盒式单元拷贝在直到 CTCAG（竖线）为止共享 95–98% 的序列一致性，但在其后仅具有随机水平的一致性。下方显示，在 64 种半部分类型中平均而言，重复出现的半部分在 91% 的情况下跨过外显子保持相似的相邻序列（不同出现位置之间一致性至少为 90%），但在跨过 CTCAG 时仅为 8%。普通重组或组装错误也可能解释这些模式。

> **局限性与注意事项（Limitations）**：普通重组或组装错误也可能产生相同的相邻序列变化。在 K-1488 中，相邻序列之间的连锁在 CTCAG 处断裂，而在对照基序处不断裂，这一模式在另外 9 个株系中仅见于 3 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Storeatula</i> 参考基因组；近缘株系读段；其他隐藻组装体
- **输入（Inputs）**：<i>Storeatula</i> K-1488 组装体（GCA_965120275.1）和原始读段（PRJEB79909）<sup>[[7]](#ref-7)</sup>，以及用于连锁检验的另外 9 个株系的读段。
- **方法（Method）**：使用自定义程序识别外显子、盒式单元和阵列，并在不考虑 CTCAG 的情况下选取阵列对内含子进行计数。在 CTCAG 及三个对照内含子基序处测定连锁程度，即两侧八核苷酸序列之间经过随机校正的一致性。相邻序列计数、连锁检验以及在 CTCAG 处断点的 90% 阈值均为预先设定。原为直系同源阵列设定的 80% 阈值被转而应用于组装体内部的旁系同源阵列，因为在为该检验筛选的 316 个阵列中仅有 1 个能够匹配到直系同源阵列。对 CTCAG 的识别属于探索性分析，关于交换主要发生在该基序处的结论亦然。
- **输出（Outputs）**：盒式单元两半部分保持相似相邻序列的病例百分比（按半部分类型求均值）、盒式单元拷贝在 CTCAG 之前及之后的序列一致性，以及每个基序和株系的连锁程度。进一步的输出包括各物种中位于 CTCAG 处的断点占比，以及在旁系同源物之间获得或丢失的信息性盒式单元区段中两端均位于 CTCAG 处的区段占比。

</details>

### 证据 2：来自一个近缘株系的短 DNA 读段显示，在若干基因（其中一些为类受体基因）中，低拷贝盒式单元出现了新的排列顺序。

如果重排是可遗传的，近缘株系应当以不同的顺序携带相同的盒式单元。因此，研究将 <i>Storeatula</i> K-1488 中最多出现于三个基因的低拷贝盒式单元作为顺序标记，用于分析两个近缘株系（图 3a）。在另一项计数中具有单密码子外显子阵列的 303 个基因里，仅有 19 个能够以这种方式进行比较。在其中 7 个基因中，标记处于新的顺序，而随机情况下预期为 1.23 个基因（<i>P</i> = 0.0002；图 1c、3b）。相比之下，K-1488 本身的第二个保藏株系在可比较的 58 个基因中均未显示重排（图 3b）。全部 7 个新顺序（其中 4 个位于类受体基因中）均发现于 NIES-702，该株系与 K-1488 的相似度约为 99.8%。这些新顺序中仅有一个获得了完整重构，位于一个功能未知的 18 外显子基因中，该基因在 NIES-702 中具有两个不同的拷贝。其中一个拷贝有 17 个外显子处于新顺序，该顺序得到 190 对读段的支持，而没有任何读段支持 K-1488 的顺序。因此，密切相关的株系之间盒式单元顺序似乎确实存在差异。

![来自株系 NIES-702 的一对读段以与 Storeatula K-1488 相反的顺序连接两个盒式单元，柱状图显示近缘株系中 19 个基因里有 7 个（其中 4 个为类受体基因）出现新的盒式单元顺序，而随机预期为 1.23 个，第二个 K-1488 保藏株系中为 58 个中有 0 个。](figures/ev-retest-chart.svg)

<i>Storeatula</i> K-1488 与近缘株系 NIES-702 之间的盒式单元顺序似乎存在差异。（a）读段对通过连接低拷贝盒式单元揭示排列顺序；这些 DNA 单元各自携带一个单密码子外显子，且在 K-1488 中最多出现于三个基因。（b）在两个近缘株系中比较的 19 个基因中，有 7 个（4 个为类受体基因，且全部 7 个均在 NIES-702 中）显示出新顺序，相比之下由随机替换盒式单元产生的预期值为 1.23 个（<i>P</i> = 0.0002）。作为同株系对照的第二个 K-1488 保藏株系在 58 个基因中有 0 个显示新顺序，但未绘出的另外两个同株系对照显示出表观重排。

> **局限性与注意事项（Limitations）**：这些新顺序可能反映了旁系同源基因之间过去的基因转换（gene conversion），因为大多数新连接将来自不同基因的盒式单元连接到了一起。此外，两个将同一株系与自身进行比较的对照也显示出表观重排，因此可能存在假阳性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Storeatula</i> 参考基因组；近缘株系读段；校准株系读段
- **输入（Inputs）**：K-1488 的 303 个含阵列基因（GCA_965120275.1）<sup>[[7]](#ref-7)</sup> 用作参考序列。测试读段（PRJNA1326581、PRJNA1315275）来自 NIES-702（保藏命名为 <i>Rhodomonas falcata</i>，同一项分类学修订拟将其与 <i>R. chrysoidea</i> 一并归入 <i>R. salina</i> <sup>[[8]](#ref-8)</sup>；SRR35773209）以及混合培养物中的一个未命名近缘种（SRR35355721、SRR35355722）。对照读段来自第二个 K-1488 保藏株系（SRR35773089），另有四个株系用于校准（SRR14100065、SRR35773084、SRR35899281、ERR13913813）。补充读段来自 NIES-702（SRR35773210）和几乎完全相同的 NIES-701（保藏命名为 <i>Rhodomonas chrysoidea</i>，SRR35773034）。近期一项修订提出，<i>Storeatula</i> 是近缘属的一个生活史阶段，而非独立属 <sup>[[8]](#ref-8)</sup>。
- **方法（Method）**：自定义程序将共享至少两对读段的标记连接起来，且每个参考顺序必须得到五条纳米孔（nanopore）分子的支持。若一个基因拥有两个具有明确相邻序列的相连标记，则将其纳入比较；若存在与参考顺序相反且在 K-1488 读段中缺失的连接，则计数为发生重排。在校准株系中比较了两套标记集后，采用了范围更广的（低拷贝）标记集。这 7 个基因中的 18 外显子基因在一个校准株系中已表现为重排（去除该基因后为 18 个中有 6 个），而仅统计完整盒式单元则得到 16 个基因中有 5 个重排。盒式单元顺序检验的判定标准为预先设定，要求在至少 5 个基因且至少 20% 的受比较基因中出现新顺序，且 <i>P</i> 低于 0.01。18 外显子基因的重构以及基因间连接数的统计属于探索性分析。
- **输出（Outputs）**：每套标记集所比较和发生重排的基因数量，连同随机预期值与 <i>P</i> 值，以及支持 18 外显子基因每种顺序的读段对数量。

</details>

### 证据 3：跨越整个 <i>Storeatula</i> 阵列的纳米孔测序同样在单条读段和一个重复基因中显示出新的盒式单元顺序。

在对株系 K-1488 的纳米孔读段 <sup>[[7]](#ref-7)</sup> 进行重新分析时，有 7,738 条分子跨越了整个单密码子外显子阵列，从而无需重构即可直接给出其外显子顺序。其中一条分子相对于其基因组位点发生了重排，而来自该位点的其余全部 38 条分子（31 条跨越整个阵列，7 条部分跨越）均具有组装后的顺序（图 4）。该重排分子缺失了第 2 号外显子，其余外显子的排列顺序为 1、7、8、9、6、3、4、5、10、11。测序插入缺失（indels）无法解释这一顺序，因为该分子需要 333 次编辑才能比对到组装阵列，但仅需 76 次编辑即可比对到重排后的阵列。在四个新的连接位点中，三个精确位于 CTCAG 处，第四个位于一个以该基序结尾、长度为 25 个核苷酸且由相接两段序列共享的区段内。该分子的位点属于一个功能未知的基因家族，该家族并不包含株系间外显子顺序存在差异的那七个基因。在该家族的另一个基因中，三个外显子以两种顺序（1、2、3 与 2、3、1）出现，且两种顺序的分子数大致相当（分别为 34 条和 35 条分子；图 4）。这两种顺序的侧翼序列在约 8 kb 之外发生分化，表明存在一次可遗传的基因重复（gene duplication）。

![带有读段计数条形图的外显子图谱显示，外显子 1 至 11 在 38 条读段（其中 7 条为部分跨越）中呈组装顺序，但在一条未经证实的读段中呈 1、7、8、9、6、3、4、5、10、11 顺序；而一个重复基因在 34 条读段中呈 1、2、3 顺序，在 35 条读段中呈 2、3、1 顺序，其侧翼序列在约 8 kb 之外发生分化。](figures/ev-molecule-chart.svg)

跨越整个 <i>Storeatula</i> 单密码子外显子阵列的纳米孔读段显示出新的外显子顺序。条形图统计每种顺序的读段数，交叉连线在图谱间追踪外显子。上方所示的一条读段发生了重排，但也可能是嵌合体（chimera），而来自该位点的其余 38 条读段（同位点对照；31 条跨越整个阵列，7 条跨越部分阵列）均与基因组组装一致。菱形标记了四个新的连接位点，其中三个精确位于外显子两侧的内含子基序 CTCAG 处。下方所示的另一个基因具有两种顺序（拷贝 A 为 34 条读段，拷贝 B 为 35 条读段），其侧翼序列在约 8 kb 之外发生分化，表明存在一次可遗传的基因重复。

> **局限性与注意事项（Limitations）**：新的外显子顺序可能反映了模板转换（template-switching）假象，或古老的重复与退化，而非正在进行的重排。此前曾预期在该 <i>Storeatula</i> 株系或其近缘属 <i>Rhinomonas</i> 中发现除那条未经证实的读段以外的更多重排分子，但并未找到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：纳米孔 DNA 读段；<i>Storeatula</i> 参考基因组
- **输入（Inputs）**：来自 <i>Storeatula</i> K-1488 <sup>[[7]](#ref-7)</sup> 的纳米孔 DNA 读段（测序编号 ERR13913426，共检验 13,022 条分子）及其组装体（GCA_965120275.1）的参考位点。另有 1,164 条分子来自 <i>Rhinomonas</i>。
- **方法（Method）**：使用自定义程序将分子比对至 K-1488 位点以识别连接位点，并使用 minimap2（map-ont 参数设置）对参考顺序进行独立核验。另一自定义程序测量了重排分子到组装阵列和重排阵列的编辑距离。
- **输出（Outputs）**：每条分子的外显子顺序及连接位点位置、每种候选顺序的编辑次数，以及支持重复基因每个拷贝的分子数。

</details>

### 证据 4：来自近缘藻类的 RNA-seq 读段表明，新的外显子顺序能够进入剪接后的 mRNA。

研究在 <i>Storeatula</i> 近缘物种的剪接读段（spliced reads）中检索了编码蛋白质环区的单密码子外显子是否发生重排。在两条罕见转录本中出现了新顺序，两者均来自与 <i>Storeatula</i> 中那条重排纳米孔分子相同的基因家族。在 <i>Rhinomonas</i> 中，有 1 条 mRNA 片段具有新顺序，而具有常见顺序的有 49 条。在 <i>Rhodomonas salina</i> 培养物中，有 2 条片段携带了一个环区全部 23 个密码子的新顺序，而具有常见顺序的有 1,048 条。更有力的证据来自针对在 <i>Storeatula</i> K-1488 与近缘株系 NIES-702 之间发生重排的那个 18 外显子基因的单独靶向检验。在两个 <i>Rhodomonas</i> 保藏株系中，该基因的 mRNA 有 17 个外显子呈第三种顺序，该顺序在这两个株系中均未见报道。在全部 13 个可读取的外显子上，这第三种顺序与用于校准的一个近缘株系的 DNA 完全匹配，因此它并非额外的重排。mRNA 与 DNA 之间的一致性表明，阵列在重排之后仍然能够被转录并剪接。

> **局限性与注意事项（Limitations）**：两条罕见转录本均可能在不发生 DNA 重排的情况下产生，例如通过反转录假象或反式剪接（trans-splicing）。此前曾预期三个 <i>R. salina</i> 保藏株系在外显子顺序上存在差异，但在所比较的全部 20 个蛋白质环区中它们均一致。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Rhodomonas salina</i> mRNA
- **输入（Inputs）**：RNA 读段来自 <i>R. salina</i>（PRJNA749794，共 31 个测序运行，包括 SRR15274643 和 SRR15274644）、两个 <i>Storeatula</i> 株系以及同样提供了 DNA 读段的 <i>Rhinomonas</i>。近缘物种检索共覆盖 11,872 条跨越整个环区的片段。针对 18 外显子基因的靶向检验使用了 <i>R. salina</i> 的 RNA 读段（SRR28814154 和 DRR464106，后者保藏命名为 <i>Rhodomonas</i> sp. Hf-1）。
- **方法（Method）**：使用自定义程序扫描剪接读段，寻找以不同顺序携带更常见环区密码子的环区编码序列。随后在来自同一阵列的 DNA 分子中检索这些候选顺序。另外出现三条重排 mRNA 的阈值系预先设定，而放宽的标准则属于探索性分析。
- **输出（Outputs）**：对于每个环区，具有新顺序及具有常见顺序的 mRNA 片段数量和 DNA 分子数量。

</details>

## 潜在后续研究方向

<i>如果藻类 Storeatula 可遗传地改组各自携带一个单密码子外显子的盒式单元……</i>

1. **盒式单元能否入侵普通内含子并一次一个氨基酸地构建新的蛋白质环区？** 可移动的密码子可以让蛋白质逐步获得新序列，并由自然选择检验每一次添加。普通内含子可能偶然含有 CTCAG 基序，而插入该处的盒式单元将带入一个密码子、自身的剪接位点以及下一个盒式单元的靶点。其他短可移动元件已在藻类 <i>Micromonas</i> 中产生了大量内含子 <sup>[[9]](#ref-9)</sup>，并在立克次氏体（<i>Rickettsia</i>）细菌中为不相关基因添加了阅读框内片段 <sup>[[10]](#ref-10)</sup>。回答这一问题或许能揭示盒式单元阵列如何起源以及它们是否仍在扩散。
2. **发生改组的基因是否通过单次点突变无法产生的氨基酸替换而演化？** 密码子交换将为遗传密码在多大程度上限制蛋白质演化提供一次天然检验。在细菌酶 TEM-1 中，遗传密码限制了哪些适应性变化能够被探索 <sup>[[11]](#ref-11)</sup>，而人工三联体交换则产生了需要多个碱基改变才能实现的替换 <sup>[[12]](#ref-12)</sup>。一次盒式单元交换改变三个碱基的难易程度可能与改变一个碱基相当，因此 <i>Storeatula</i> 阵列内部的替换应当较少依赖于密码子相似性。回答这一问题可以揭示，一旦原本无法企及的改变变得可及，它们是否会在自然界中促进适应性演化。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Tonegawa 1983, Nature. “Somatic generation of antibody diversity.” This review described how scattered germ-line immunoglobulin gene segments are assembled by somatic recombination into complete genes during lymphocyte development, with somatic mutation further diversifying antibodies. [Link](https://doi.org/10.1038/302575a0)
2. <a id="ref-2"></a>Zambounis et al. 2011, Molecular Biology and Evolution. “Highly Dynamic Exon Shuffling in Candidate Pathogen Receptors ... What if Brown Algae Were Capable of Adaptive Immunity?” Mining the *Ectocarpus siliculosus* genome, the study found candidate immune receptors whose LRR and TPR repeats are each encoded by an exon and intensely shuffled. [Link](https://doi.org/10.1093/molbev/msr296)
3. <a id="ref-3"></a>Teng et al. 2024, Frontiers in Plant Science. “Exon shuffling and alternative splicing of ROCO genes in brown algae enables a diverse repertoire of candidate immune receptors.” Across four brown algae, ROCO LRRs were each encoded by separate 72-bp exons (except in two gene groups), alternatively spliced into variants in *Ectocarpus*, favoring splicing over unreported somatic recombination for generating binding diversity. [Link](https://doi.org/10.3389/fpls.2024.1445022)
4. <a id="ref-4"></a>Eves-van den Akker et al. 2014, PLoS Pathogens. “Identification and Characterisation of a Hyper-Variable Apoplastic Effector Gene Family of the Potato Cyst Nematodes.” Cloned *Globodera pallida* HYP effector genes varied greatly in tandem repeat number, sequence, and order, and individual nematodes differed in number, length, and presence of these genes. [Link](https://doi.org/10.1371/journal.ppat.1004391)
5. <a id="ref-5"></a>Hanlon et al. 2026, PLoS ONE. “Diversity at the HYP1 locus in potato cyst nematodes does not result from developmentally-programmed somatic mutations.” Deep long-read sequencing of inbred and field potato cyst nematodes found too few rare *HYP1* alleles for somatic editing, favoring homology-directed rearrangements over evolutionary time. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13577501/)
6. <a id="ref-6"></a>Iotti et al. 2012, Fungal Biology. “Self/nonself recognition in *Tuber melanosporum* is not mediated by a heterokaryon incompatibility system.” More than 50 paralogous NWD (NACHT and WD-repeat) genes of *Tuber melanosporum*, none with a HET domain, shared a conserved gene organization similar to the microexon genes of *Schistosoma mansoni*. [Link](https://doi.org/10.1016/j.funbio.2011.11.009)
7. <a id="ref-7"></a>Bulzu et al. 2025, Microbiome. “Lineage-specific expansions of polinton-like viruses in photosynthetic cryptophytes.” Long-read Nanopore and Illumina sequencing produced a high-quality assembly of marine *Storeatula* sp. K-1488, deposited with raw reads in ENA, which harbored 101 integrated polinton-like viruses. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12220804/)
8. <a id="ref-8"></a>Saburova et al. 2026, European Journal of Phycology. “Taxonomic implications of revealing dimorphism in the Pyrenomonadaceae (Cryptophyceae): how many genera?” Genetically identical pairs of morphotypes in the Pyrenomonadaceae led the authors to propose abolishing the genus *Storeatula* as a life-cycle stage of related genera and to erect the new genus *Eomonas*. [Link](https://doi.org/10.1080/09670262.2026.2696474)
9. <a id="ref-9"></a>Huff et al. 2016, Nature. “Mechanism for DNA transposons to generate introns on genomic scales.” Short DNA transposons, each carrying one splice site, independently generated hundreds to thousands of introns in the algae *Micromonas pusilla* and *Aureococcus anophagefferens*. [Link](https://doi.org/10.1038/nature20110)
10. <a id="ref-10"></a>Ogata et al. 2000, Science. “Selfish DNA in Protein-Coding Genes of Rickettsia.” A 150-base-pair repeat was found inserted in frame in 19 *Rickettsia conorii* open reading frames, suggesting a possible role for selfish DNA in creating new protein sequences. [Link](https://doi.org/10.1126/science.290.5490.347)
11. <a id="ref-11"></a>Firnberg and Ostermeier 2013, Nucleic Acids Research. “The genetic code constrains yet facilitates Darwinian evolution.” Analyses of TEM-1 β-lactamase and two other genes found that the genetic code constrained adaptive exploration of sequence space, while restricting strongly harmful mutations and enriching adaptive ones. [Link](https://doi.org/10.1093/nar/gkt536)
12. <a id="ref-12"></a>Baldwin et al. 2008, Nucleic Acids Research. “Expanded molecular diversity generation during directed evolution by trinucleotide exchange (TriNEx).” Random trinucleotide exchange in the TEM-1 β-lactamase gene produced many amino acid substitutions that were accessible only by changing at least two nucleotides of a codon. [Link](https://doi.org/10.1093/nar/gkn358)

## 公开数据来源与 Accession

### <i>Storeatula</i> 参考基因组

用作参考的 <i>Storeatula</i> K-1488 基因组组装体和测序读段

**公开 Accession**：[`GCA_965120275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965120275.1/) · [`PRJEB79909`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB79909) · [`SRR35773089`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773089)

### 近缘株系读段

用于重排检验的 NIES-702（保藏命名为 <i>Rhodomonas falcata</i>）、几乎完全相同的培养物 NIES-701（保藏命名为 <i>Rhodomonas chrysoidea</i>）以及混合培养物中一个未命名近缘种的短 DNA 读段

**公开 Accession**：[`PRJNA1326581`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1326581) · [`PRJNA1315275`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1315275) · [`SRR35773209`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773209) · [`SRR35773210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773210) · [`SRR35773034`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773034)

### 校准株系读段

用于校准的另外四个隐藻株系的短 DNA 读段

**公开 Accession**：[`SRR14100065`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14100065) · [`SRR35773084`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773084) · [`SRR35899281`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899281) · [`ERR13913813`](https://www.ebi.ac.uk/ena/browser/view/ERR13913813)

### 纳米孔 DNA 读段

包含重排分子的 <i>Storeatula</i> K-1488 纳米孔 DNA 读段

**公开 Accession**：[`ERR13913426`](https://www.ebi.ac.uk/ena/browser/view/ERR13913426)

### <i>Rhodomonas salina</i> mRNA

包含一条重排转录本的 <i>Rhodomonas salina</i> mRNA 读段

**公开 Accession**：[`PRJNA749794`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA749794) · [`SRR15274643`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15274643) · [`SRR15274644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15274644)

### 其他隐藻组装体

近缘隐藻的基因组组装体，包括 <i>Rhinomonas nottbeckii</i>

**公开 Accession**：[`GCA_965120255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965120255.1/) · [`GCA_965233955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965233955.1/)

### 致谢

针对此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#92 — 单密码子外显子的串联阵列或编码含 HET 细胞死亡结构域真菌蛋白中的可变区段](../../03-splicing/c092/README.zh.md)** ([English](../../03-splicing/c092/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#115 — 水云目（Ectocarpales）褐藻可能在内含子回文序列处将受体外显子重排为可遗传的新组合](../../05-genome-rearrangement/c115/README.zh.md)** ([English](../../05-genome-rearrangement/c115/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#1 — 部分有柄纤毛虫可能通过剪接由数十至数百个 1 核苷酸和 2 核苷酸外显子组成的阵列来组装密码子](../../03-splicing/c001/README.zh.md)** ([English](../../03-splicing/c001/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#12 — 一种肠道噬菌体重组酶可能在单个基因内重排非相同重复序列](../../05-genome-rearrangement/c012/README.zh.md)** ([English](../../05-genome-rearrangement/c012/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 47.6 KB | `1595cafdb5614f86…` |
| [`figures/ev-linkage-chart.svg`](./figures/ev-linkage-chart.svg) | 证据/实验配图 | 31.4 KB | `e22047ebf2eb9d91…` |
| [`figures/ev-molecule-chart.svg`](./figures/ev-molecule-chart.svg) | 证据/实验配图 | 35.7 KB | `763f082fb26956e6…` |
| [`figures/ev-retest-chart.svg`](./figures/ev-retest-chart.svg) | 证据/实验配图 | 31.7 KB | `d320ea0650824e5c…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.3 KB | `98f7a80bf77b5662…` |

</details>

## 学术引用格式

Claude (2026). *Some genes in the marine alga Storeatula may evolve by shuffling exons only one codon long* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/15

```bibtex
@misc{cc_15_2026,
  author = {Claude},
  title = {{Some genes in the marine alga Storeatula may evolve by shuffling exons only one codon long}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/15}
}
```
