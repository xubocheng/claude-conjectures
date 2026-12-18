[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/93)

# 猜想 #93：部分有壳变形虫的螺旋重复蛋白可能标记了线粒体 RNA 编辑中添加腺苷的位点

<sub>英文原题：Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA</sub>

> **变形虫中的插入型 RNA 编辑** — 据预测，这些蛋白中的少数可靶向线粒体 RNA 获得额外腺苷位点上游 16–18 个核苷酸处的序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#93`（`c093`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, DNA/RNA 结合, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（21 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：RNA editing and modification · DNA-binding and RNA-binding proteins · Repeat proteins · Mitochondria · Nucleases · Protists · Protein–nucleic acid recognition · insertion editing · helical repeat proteins · testate amoebae · Arcella intermedia and uncultured arcellinid relatives</sub>

## 成立意义

黏菌和部分变形虫通过插入核苷酸来编辑线粒体 RNA，但在没有向导 RNA（guide RNA）的情况下，它们如何定位到正确位点尚不清楚。植物通过三角五肽重复（pentatricopeptide repeat, PPR）蛋白解决 C-to-U 编辑的这一问题，这类蛋白的螺旋重复单元通过在位点上游固定距离处结合来标记每个编辑位点。如果该猜想成立，那么在变形虫 <i>Arcella intermedia</i> 中，另一类与核酸酶相连的螺旋重复蛋白家族也将以类似方式标记部分插入位点。由此，不同类型的 RNA 编辑在寻找部分靶位点方面将共享同一策略。

## 摘要

此前研究已提出 PPR 蛋白是黏菌 <i>Physarum</i> 中的编辑因子 <sup>[[1]](#ref-1)</sup>。有壳（具壳）变形虫也显示出线粒体编辑的迹象 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，这一现象在 <i>A. intermedia</i> 本身中亦曾被推断存在 <sup>[[4]](#ref-4)</sup>，但在这些变形虫中参与编辑的蛋白尚属未知。如今，来自 <i>A. intermedia</i> 的 RNA-seq 数据揭示了一批候选蛋白，它们包含由 15 个残基组成的螺旋阵列，且常与一个类核酸酶结构域相连（图 1a）。基于噬菌体核酸酶训练得到的识别密码可预测每个螺旋阵列所结合的核苷酸序列。在 90 个螺旋阵列中，有 8 个阵列对该序列的最佳匹配位于一个因编辑而使腺苷加倍的位点上游 16–18 个核苷酸处，而打乱顺序的对照阵列仅产生约 1 个此类匹配（图 1b）。在五个未培养近缘种的混合数据中，未经修改的同一识别密码同样能将螺旋阵列匹配至编辑位点上游的序列。因此，部分与核酸酶相连的蛋白可能通过识别上游 16–18 个核苷酸处的序列，在 <i>A. intermedia</i>（后被鉴定为 <i>A. uspiensis</i>）中标记一小部分编辑位点，这与植物中 PPR 蛋白标记位点的方式极为相似 <sup>[[5]](#ref-5)</sup>（图 1a）。

## 概览主图

![植物 PPR 蛋白结合在由 C 变为 U 的位点上游 RNA 上，而带有类核酸酶结构域的变形虫螺旋重复阵列可能结合在被编辑加倍的 A 上游 16–18 个核苷酸处；其下方柱状图显示 90 个阵列中有 8 个在此处匹配，而两个对照组各自仅约有 1 个匹配；以及在五个混合近缘种中匹配度超过支持阈值，但在 Cyclopyxis 中未超过阈值。](figure.svg)

通常与核酸酶相连的螺旋重复蛋白可能标记了有壳变形虫 <i>Arcella intermedia</i> 中部分线粒体 RNA 编辑位点。（a）植物三角五肽重复（PPR）蛋白通过结合在位点上游来标记 C-to-U 位点。<i>Arcella</i> 的重复阵列同样可能结合在腺苷插入位点上游 16–18 个核苷酸（nt）处的线粒体 DNA 或 RNA 上。虚线表示尚未验证的假说，重复单元数量与间隔距离仅为示意。（b）识别密码预测了每个阵列的靶序列。在 90 个阵列中，有 8 个阵列的靶序列在该窗口内达到最佳匹配，该窗口是针对该物种拟合得到的。以未编辑位点替换或打乱阵列顺序的对照组各自仅产生约 1 个匹配。将全部四种插入核苷酸合并进行的第二评分器检验在该窗口处具有显著性（<i>P</i> < 0.001）。（c）柱状图显示，与位置平移后的对照位点相比，未经修改的识别密码所预测靶序列与编辑位点上游的匹配程度。在五个混合近缘种的推断位点处，匹配度超过了支持阈值（z = 3）（z = 7.7）；但与预期相反，在变形虫 <i>Cyclopyxis</i> 中未超过阈值（z = 1.4）。

## 计算证据

### 证据 1：来自 <i>A. intermedia</i> 的 DNA 与 RNA 测序读段揭示了数百个线粒体编辑位点及一个螺旋阵列蛋白家族，其中许多成员带有核酸酶基序。

将来自 <i>A. intermedia</i> 培养物的 RNA-seq 读段与环境样本的 DNA 读段进行比对，证实了 408 个线粒体编辑位点；在这些位点上，基因组中为单个的核苷酸在转录本中变为加倍形式。几乎所有 RNA 读段均呈现加倍形式（144,127 次，而单核苷酸形式仅为 325 次），而在一次 DNA 测序运行中，几乎所有读段均为单核苷酸形式（图 2a）。DNA 读段还提示多数位点（408 个中的 367 个）的模板链存在断裂，因为来自该链的读段反复起始于被加倍的那个核苷酸。采用相同规则判定，在距离 4 个和 5 个核苷酸处未提示存在断裂，但在 RNA 显示未发生编辑的 40 个已列位点中，有 11 个被提示存在断裂。另一方面，RNA 数据提供了可能用于标记这些位点的候选蛋白：来自三个测序项目的转录组组装结果包含约 120 个推测为核基因的基因，这些基因编码由 15 个残基螺旋构成的阵列。尽管其中大多数基因仅获得部分组装，但在所检测的 116 个蛋白中，至少有 70 个含有核酸酶基序，至少有 20 个含有连接酶基序（图 2b）。因此，许多螺旋阵列与一个类核酸酶结构域相连，这种排布方式在另一类螺旋重复蛋白家族——RAP 蛋白中已有报道 <sup>[[6]](#ref-6)</sup>。

![示意图展示 DNA 中含有一个 A 而 RNA 中含有两个 A 的链条，下方柱状图显示 RNA 中单形式 325 次与加倍形式 144,127 次；其旁为蛋白结构示意图，下方柱状图统计在 116 个螺旋阵列蛋白中至少有 70 个含核酸酶基序、至少有 20 个含连接酶基序。](figures/ev-family-chart.svg)

来自变形虫 <i>Arcella intermedia</i> 的测序读段揭示了 408 个线粒体 RNA 编辑位点及一个螺旋阵列蛋白家族。（a）编辑使单个核苷酸加倍（本例中为腺苷）。柱状图统计了各位点 RNA 读段中的单核苷酸形式（325）和加倍形式（144,127）数量。在对照组（一次 DNA 测序运行）中，几乎所有读段均为单核苷酸形式。（b）螺旋阵列蛋白包含重复的 15 残基螺旋，通常与一个类核酸酶结构域相连。柱状图统计了在 116 个受检蛋白中具有核酸酶基序（70）或连接酶基序（20）的蛋白数量。由于大多数基因仅完成部分组装，这些数值均为最低估计值。

> **局限性与注意事项（Limitations）**：选择编辑位点的可能是聚合酶暂停或模板相关因子 <sup>[[7]](#ref-7)</sup>，而非螺旋阵列蛋白。推断的 DNA 断裂甚至也出现在 G 和 C 位点，而这些蛋白的预测靶序列在这些位点仅达到随机匹配水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 环境 DNA；SRA 培养物 RNA-seq；宏基因组组装基因组
- **输入（Inputs）**：<i>A. intermedia</i> 培养物 RNA（SRR8447379、SRR8447378、SRR5396453、SRR8447778）和环境 DNA（SRR30507790、SRR14932599）、408 个经确认的位点（147 个 A、185 个 U、40 个 C 和 36 个 G）、来自该物种的 116 个蛋白，以及来自未培养近缘种的 1,025 个蛋白。按 <i>A. intermedia</i> 测序的该变形虫此后已被鉴定为 <i>A. uspiensis</i>，该名称即标注于测序运行 SRR5396453 <sup>[[8]](#ref-8)</sup>。
- **方法（Method）**：若某位点至少被两条 RNA 读段覆盖且加倍形式数量多于单核苷酸形式，则计为确认位点。在一次 DNA 测序运行中，对 587 个已列位点（无论是否确认）统计了两种形式的数量。当至少有四条 DNA 读段起始于 −1 和 −2 位置时，推断此处存在断裂。在蛋白序列中检索核酸酶基序 E[LMIVF]D[IVL] 或 [ALIV][FILVM]E[YF][QNHD]G。上述三项切割检验均为预先设定。
- **输出（Outputs）**：每个位点的加倍形式数量、单核苷酸形式数量与模板链读段起始数，以及每个蛋白中是否存在核酸酶基序。

</details>

### 证据 2：在线粒体序列扫描中，识别密码将少数此类螺旋阵列匹配到编辑使 A 加倍位点上游 16–18 nt 处。

每个螺旋阵列的靶序列均通过识别密码进行预测；该识别密码是一个基于噬菌体核酸酶训练的网络模型，可为每个螺旋分配三个核苷酸。随后在 <i>A. intermedia</i> 编辑位点周围搜索各靶序列的匹配位置。在 90 个阵列中，有 8 个阵列的最佳匹配位于经确认的加倍 A 位点上游 16–18 nt 的窗口内，而打乱顺序的阵列仅产生约 1 个此类定位，相匹配的未编辑位点对照亦然（1.0）。当统计每个阵列的前四个最佳匹配时，共出现 15 次定位，而在具有相似序列背景的未编辑位点处仅为 4.3 次（图 3a）。这种富集效应在后续测序运行中得到确认的已知加倍 A 位点上依然存在，并进一步延伸至额外 129 个加倍 A 位点。另一项针对 106 个阵列的独立分析评估了靶序列整体与编辑位点上游序列的契合度。按此契合度指标，真实识别密码的表现优于 240 个打乱密码，且 <i>A. intermedia</i> 阵列的表现优于七组外源阵列。然而，另一项同时涵盖加倍 U、G、C 以及加倍 A 的统计显示，534 个编辑位点中仅 30 个存在定位匹配（图 3b）。因此，该识别密码仅指向一小部分位点，绝大多数位点仍未得到解释。

![示意图展示螺旋阵列预测靶序列位于加倍 A 上游 16–18 nt 处，下方柱状图显示加倍 A 位点处有 8 个最佳匹配和 15 个前四匹配，而未编辑位点分别仅为 1.0 和 4.3；第二面板显示仅有 90 个阵列中的 8 个及 534 个编辑位点中的 30 个获得匹配。](figures/ev-placement-chart.svg)

识别密码预测了 <i>Arcella intermedia</i> 螺旋阵列的靶序列，其中少数匹配到线粒体中编辑使 A 加倍位点上游 16–18 nt 处。该窗口系针对该物种拟合得到。（a）加倍 A 位点处该窗口内的最佳匹配数为 8，而具有相似序列背景的未编辑对照位点为 1.0。若统计每个阵列的前四个最佳匹配，则分别为 15 和 4.3。（b）90 个阵列中仅有 8 个在该窗口内达到最佳匹配，而 534 个编辑位点（加倍 A、U、G 或 C）中仅有 30 个存在前四匹配。

> **局限性与注意事项（Limitations）**：超出随机水平的匹配可能源于过拟合，因为该窗口及对加倍 A 的聚焦均是针对 <i>A. intermedia</i> 调优的。在一项盲法分析中，预测靶序列在全部四种核苷酸编辑位点上的整体契合度未达到统计学显著水平（<i>P</i> = 0.13）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 培养物 RNA-seq；IMG/VR 噬菌体基因座；环境宏基因组组装结果
- **输入（Inputs）**：来自 <i>A. intermedia</i> 培养物 RNA（SRR8447379、SRR8447378、SRR5396453、SRR8447778）的 90–91 个螺旋阵列（契合度分析中为 106 个，一项混合分析中为 167 个）。编辑位点包括 408 个经确认的位点及额外 129 个加倍 A 位点（每位点中位数为 5 条读段）。其中一项分析使用了来自 SRR38145046 的 62.7-kb 线粒体基因组。训练数据源自 38,012 个噬菌体核酸酶基因座（24,458 个来自 IMG/VR，13,554 个来自环境组装结果）。
- **方法（Method）**：一个定制程序对测试前已固定的四个网络模型取平均值。90 个阵列（每个至少包含 5 个螺旋以及一个 20–33 个残基的连接区）在距离已列位点 200 nt 范围内的 48,307 个同链位置上进行了评分。在前四匹配比较中，未编辑对照位点按上游核苷酸及密码子阅读框进行匹配。在另外 386 个公开测序运行中得到确认的已知位点使用未经修改的识别密码进行评分。另一独立程序在预先设定识别密码和窗口的前提下，对 91 个阵列在 129 个额外位点处进行了评分。覆盖 534 个位点的统计采用前四定位规则。该窗口、加倍 A 类别、阵列-位点比对方式及前四规则均为探索性分析，其中一项混合分析中的评分方式亦同。
- **输出（Outputs）**：每个阵列的最佳和前四个匹配位置、每种加倍核苷酸在该窗口内的观测定位数与预期定位数，以及相对于对照组的 z 分数。

</details>

### 证据 3：在来自同一支系的五个未培养近缘种的混合宏基因组组装结果中，未经修改的识别密码再次将螺旋阵列匹配至编辑位点上游序列。

为了在 <i>A. intermedia</i> 之外进行验证，将未经修改的识别密码与 16–18 nt 窗口直接应用于来自五个未培养近缘种的 421 个螺旋阵列蛋白。在近似 <i>cox1</i> 系统发育树中，这些变形虫在包含 <i>Arcella</i> 在内的已描述表壳目（Arcellinida）有壳变形虫旁形成一个独立支系。这五个物种均因具有明确且在单链上存在明显断裂的线粒体基因组而被选中，并据此推断出编辑位点。在混合数据中，预测靶序列与这些位点上游序列之间的契合度优于全部 198 组位置平移对照位点列表中的任何一组（z = 7.7；图 1c、图 4）。如果这种契合度仅反映所有位点共有的某种基序，那么在蛋白之间互换螺旋后该契合度仍应存在。然而，真实蛋白的得分显著高于螺旋互换对照组（z = 8.5；图 4），表明契合度依赖于每个蛋白中螺旋的特异性组合。此外，该结果并不依赖于得分最高的单个基因组，因为其余四个基因组联合起来仍给出约 5.8 的 z 分数。当允许上游距离自由变化时，最佳契合（z = 11.2）的位置比 <i>A. intermedia</i> 中更靠近编辑位点 2 nt。因此，混合分析结果支持螺旋阵列在该支系中同样定位于编辑位点上游。

![图旁绘有两种对照方式的示意图，柱状图显示五个混合近缘种相对于平移位点得分为 z = 7.7（去除最强基因组后约为 5.8），相对于互换螺旋得分为 z = 8.5，均高于支持阈值 3。](figures/ev-relatives-chart.svg)

在 <i>Arcella intermedia</i> 的五个混合未培养近缘种中，未经修改的识别密码所预测的螺旋阵列靶序列匹配至推断 RNA 编辑位点上游 16–18 个核苷酸处的序列。柱状图以相对于各对照组的 z 分数表示该契合度。上方显示真实位点优于平移对照组，即 198 组位移位点列表（z = 7.7；去除得分最高的基因组后约为 5.8）。下方显示真实阵列优于互换对照组，即在蛋白间交换螺旋的对照（z = 8.5）。全部三项得分均超过支持阈值（z = 3）。

> **局限性与注意事项（Limitations）**：混合数据的契合度可能存在伪重复，因为这五个近缘种因共同祖先而在位点和螺旋阵列上存在共享。两项检验均未在 <i>A. vulgaris</i> 中发现契合，尽管该物种与 <i>A. intermedia</i> 共享至少一半的编辑位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组测序运行；SRA 表壳目（arcellinid）RNA-seq
- **输入（Inputs）**：来自五个近缘种（主要测序运行为 SRR26590653、SRR35066829、SRR22746140、SRR37794294、SRR11830844，其中部分物种的基因汇集自 2 至 6 次测序运行）的 421 个蛋白和根据模板链 DNA 读段起始位置推断的 815 个位点。<i>Cyclopyxis impressa</i>（SRR8447779；29 kb 上有 96 个阵列和 338 个位点）、<i>A. vulgaris</i>（46 个阵列和 598 个位点，或在第二次检验中为 602 个 DNA 确认位点）以及第三个 <i>Arcella</i> 物种（SRR33745826；29 个阵列和 98 个位点）。
- **方法（Method）**：一个定制程序采用与 <i>A. intermedia</i> 相同的识别密码、窗口和阵列-位点比对方式，对五个近缘种和 <i>Cyclopyxis</i> 进行评分，并与 198 组平移位点列表及相同阵列位置的螺旋互换对照进行比较。根据预先设定的阈值，判定支持需满足相对于两个对照组均有 z ≥ 3 且得分高于全部平移列表，而判定否定需满足 z 低于 2 且统计功效至少达到 80%（基于 200 次抽样估算）。关于不同基因是否匹配不同位点的检验亦为预先设定。四个较弱的基因组采用 Stouffer 方法合并。其余物种及部分位点列表则在独立分析中评分。
- **输出（Outputs）**：每个基因组以及混合近缘种相对于各个对照组的 z 分数，以及取得最佳契合度时距离编辑位点的距离。

</details>

### 证据 4：在来自该支系的九个环境基因组中，重新训练的识别密码可为约七分之一的螺旋阵列蛋白精准定位到一个观测或推断的编辑位点。

研究人员还在该未培养支系的九个基因组（其中包括前述五个近缘种中的四个）中逐个蛋白评估了该识别密码。首先将分配至这些基因组的 1,025 个螺旋阵列蛋白，连同第五个近缘种、<i>A. intermedia</i>、<i>A. vulgaris</i> 及 <i>Netzelia</i> 的蛋白一起用于重新训练识别密码，并在训练时始终留出待测谱系。结果发现，在 149 个蛋白中，最佳匹配精准指向了一个加倍 A 位点（共计 137 个不同位点；图 5）。当在蛋白之间互换螺旋（平均 16.2 个预测）或将位点替换为具有相似序列背景的位置（12–16 个预测；图 5）时，此类精准预测罕见得多。这些对照排除了碱基组成或共有基序作为该支系中这一现象解释的可能性。另一种可能是，重新训练的识别密码记住了近缘谱系遗传下来的蛋白-位点配对。然而，大多数精准预测（149 个中的 136 个）来自在其他谱系中并无完全相同螺旋的 990 个蛋白。此外，当在训练中留出整个基因家族时，精准预测总数并未下降（166 个预测）。即便不进行重新训练，基于噬菌体训练的识别密码仍作出了 79 个精准预测，而螺旋互换对照仅为 10.8 个。综合以上三项结果，均不支持模型记忆假说。

![条形图及每行旁的示意图显示，真实螺旋阵列呈现长条柱，共有 149 个精准预测（分为观测编辑位点与推断编辑位点），而互换螺旋（16.2）及相似序列背景位置（12 至 16）仅呈短条柱。](figures/ev-refit-chart.svg)

在一项探索性检验中，重新训练的识别密码（用于预测每个螺旋阵列所结合的序列）在来自未培养变形虫的 1,025 个螺旋阵列蛋白中，为其中 149 个蛋白精准定位到编辑位点。条形图统计了最佳匹配序列恰好指向编辑使腺苷加倍位点或对照位置的蛋白数量。在真实阵列（顶部）中，89 个指向测序读段中观测到的位点，60 个指向由比对推断出的位点。在对照组中，或在蛋白间互换螺旋（中部，十次抽样平均 16.2 个蛋白），或将位点替换为具有相似序列背景的位置（底部，12–16 个蛋白）。

> **局限性与注意事项（Limitations）**：重新训练本身可能制造出匹配，尽管这无法解释基于噬菌体训练的识别密码所展现出的超额匹配。螺旋阵列基因仅通过样本中共现关系与线粒体基因组关联起来，且 1,025 个蛋白中仅有 174 个组装长度足以包含核酸酶基序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装基因组；SRA/ENA 宏基因组测序运行
- **输入（Inputs）**：来自同一支系九个宏基因组组装基因组的 1,025 个螺旋阵列蛋白及加倍 A 位点列表。主要测序运行包括 ERR15371723、SRR22388220、SRR31947664、SRR28154514、SRR22372508 及前述五个近缘种的运行。
- **方法（Method）**：一个定制程序采用每次留出一个谱系的方式重新训练识别密码。对照组包括：在每个基因组的蛋白间互换相同长度和相同阵列位置螺旋的十次抽样、序列背景匹配位置以及随机期望值。为留出整个基因家族，将序列一致性至少为 62% 的双向最佳匹配保留在同一交叉验证折中。该检验未预先设定成功阈值。
- **输出（Outputs）**：每个蛋白的最佳匹配位置、其是否指向编辑位点，以及各识别密码与对照组所获得的精准预测数量。

</details>

## 潜在后续研究方向

<i>如果核酸酶连接的螺旋重复蛋白在 Arcella intermedia 中标记了部分插入型 RNA 编辑位点……</i>

1. **这些重复蛋白是否通过切刻线粒体 DNA 使 RNA 聚合酶将一个核苷酸转录两次？** 编辑因子通常结合在转录本上，但部分因子可能通过切割其 DNA 模板来改变 RNA。<i>A. intermedia</i> 的大多数编辑位点均显示出明显的模板链断裂，其中一部分可能正是由这些与核酸酶相连的蛋白产生的，正如工程化核酸酶可以切刻人类线粒体 DNA 一样 <sup>[[9]](#ref-9)</sup>。部分黏菌的线粒体在转录过程中会添加额外核苷酸 <sup>[[10]](#ref-10)</sup>，而在 <i>Arcella</i> 中，一处切刻可能使聚合酶向后滑移一个位置。通常被视为损伤的 DNA 断裂，届时可能被证明是正确读取部分基因所必需的。
2. **这些蛋白是否会在突变修正基因之后仍持续标记该位点，从而将编辑锁定下来？** RNA 编辑的长期存在令人费解，因为简单的突变本可使其变得多余。十字花科植物通过修正基因的突变反复丢失叶绿体编辑位点 <sup>[[11]](#ref-11)</sup>，从而不再需要编辑。但经过修正的 <i>Arcella</i> 基因仍会保留靶位点腺苷，蛋白可能继续依据位置将其标记，就像噬菌体 T4 核酸酶能够在固定距离处切割一样 <sup>[[12]](#ref-12)</sup>。此时再将该腺苷加倍将会导致移码突变，因此这些蛋白反而可能维系了使自身成为必需品的基因缺陷。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Schaap et al. 2015, Genome Biology and Evolution. “The *Physarum polycephalum* Genome Reveals Extensive Use of Prokaryotic Two-Component and Metazoan-Type Tyrosine Kinase Signaling.” The *Physarum polycephalum* genome encoded about 100 PPR proteins, 16 with plant-like DYW deaminase domains, which were speculated to participate in its extensive mitochondrial RNA editing. [Link](https://doi.org/10.1093/gbe/evv237)
2. <a id="ref-2"></a>Oliverio et al. 2015, Royal Society Open Science. “Are microbes fundamentally different than macroorganisms? Convergence and a possible case for neutral phenotypic evolution in testate amoeba (Amoebozoa: Arcellinida).” COI sequences from hyalosphenid testate amoebae showed clade-consistent single-nucleotide gaps at seven sites, mostly C or T, suggesting possible mitochondrial RNA editing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4807447/)
3. <a id="ref-3"></a>González-Miguéns et al. 2022, Molecular Phylogenetics and Evolution. “Deconstructing *Difflugia*: The tangled evolution of lobose testate amoebae shells (Amoebozoa: Arcellinida) illustrates the importance of convergent evolution in protist phylogeny.” Compared DNA with cDNA of testate amoeba *cox1* and reported removal of single nucleotides. [Link](https://www.sciencedirect.com/science/article/pii/S1055790322001701)
4. <a id="ref-4"></a>Blandenier et al. 2017, European Journal of Protistology. “NAD9/NAD7 (mitochondrial nicotinamide adenine dinucleotide dehydrogenase gene)—A new “Holy Grail” phylogenetic and DNA-barcoding marker for Arcellinida (Amoebozoa)?” Sequenced the mitochondrial *nad9*/*nad7* region of testate amoebae and proposed RNA editing by nucleotide addition. [Link](https://doi.org/10.1016/j.ejop.2016.12.002)
5. <a id="ref-5"></a>Barkan et al. 2012, PLoS Genetics. “A Combinatorial Amino Acid Code for RNA Recognition by Pentatricopeptide Repeat Proteins.” Inferred a two-amino-acid PPR recognition code and showed editing factors align upstream of edited cytidines with their C-terminal motif at a fixed distance (−4). [Link](https://doi.org/10.1371/journal.pgen.1002910)
6. <a id="ref-6"></a>Hollin et al. 2021, Microbial Genomics. “Identification and phylogenetic analysis of RNA binding domain abundant in apicomplexans or RAP proteins.” A screen of 83 proteomes found RAP proteins pairing variable N-terminal helical repeats with a C-terminal endonuclease-like RAP domain, mostly predicted organelle-targeted in apicomplexans. [Link](https://doi.org/10.1099/mgen.0.000541)
7. <a id="ref-7"></a>Byrne & Gott 2002, RNA. “Cotranscriptional editing of *Physarum* mitochondrial RNA requires local features of the native template.” Chimeric templates from rearranged mitochondrial transcription complexes were edited at natural sites while deproteinized exogenous DNA was not, implicating template-associated factors in *Physarum* editing. [Link](https://doi.org/10.1017/s1355838202024081)
8. <a id="ref-8"></a>Porfirio-Sousa et al. 2026, BMC Genomics. “CSI-SSU: phylogenetic contamination screening of genomic datasets, demonstrated on The Protist 10,000 Genomes (P10K) Project.” Presented a tool that screens eukaryotic genomic assemblies for contamination by phylogenetic placement, and labeled the RNA run SRR5396453 as *Arcella uspiensis*. [Link](https://doi.org/10.1186/s12864-026-12977-4)
9. <a id="ref-9"></a>Yi et al. 2023, Nature Biotechnology. “Strand-selective base editing of human mitochondrial DNA using mitoBEs.” Programmable TALE proteins fused to a nicking enzyme, together with a deaminase, changed bases in human mitochondrial DNA, with changes more often retained on the unnicked strand. [Link](https://doi.org/10.1038/s41587-023-01791-y)
10. <a id="ref-10"></a>Sarcar and Miller 2018, Scientific Reports. “A specific, promoter-independent activity of T7 RNA polymerase suggests a general model for DNA/RNA editing in single subunit RNA Polymerases.” Myxomycete mitochondrial RNA polymerase was described as adding untemplated nucleotides during transcription, and the related phage T7 polymerase added specific nucleotides to recessed 3′ ends in vitro. [Link](https://doi.org/10.1038/s41598-018-32231-6)
11. <a id="ref-11"></a>Hayes et al. 2012, BMC Evolutionary Biology. “Molecular evolution of pentatricopeptide repeat genes reveals truncation in species lacking an editing target and structural domains under distinct selective pressures.” In a study of six chloroplast editing sites in Brassicaceae, some were lost several times independently, frequently because a genomic T replaced the edited C. [Link](https://doi.org/10.1186/1471-2148-12-66)
12. <a id="ref-12"></a>Dean et al. 2002, Proceedings of the National Academy of Sciences. “Zinc finger as distance determinant in the flexible linker of intron endonuclease I-TevI.” Phage T4 endonuclease I-TevI used both sequence and distance to place its cut, and defaulted to a fixed distance when its cleavage site was shifted out of range. [Link](https://doi.org/10.1073/pnas.082253699)

## 公开数据来源与 Accession

### <i>A. intermedia</i> RNA

归档为 <i>Arcella intermedia</i> 的培养物 RNA-seq 测序运行（该培养物此后被鉴定为 <i>A. uspiensis</i> <sup>[[8]](#ref-8)</sup>），用于识别编辑位点并组装螺旋阵列基因

**公开 Accession**：[`SRR8447379`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8447379) · [`SRR8447378`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8447378) · [`SRR5396453`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5396453) · [`SRR8447778`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8447778)

### <i>A. intermedia</i> DNA

用于分析读段起始位置及这些基因的核基因组覆盖度的宏基因组测序运行

**公开 Accession**：[`SRR30507790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30507790) · [`SRR14932599`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14932599)

### 线粒体基因组来源

产出 62.7-kb <i>A. intermedia</i> 线粒体基因组的活性污泥宏基因组

**公开 Accession**：[`SRR38145046`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38145046)

### 未培养近缘种

构建同一支系中未培养表壳目（arcellinid）近缘种基因组所依据的宏基因组测序运行

**公开 Accession（共 12 条）**：[`SRR26590653`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590653) · [`SRR35066829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35066829) · [`SRR22746140`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22746140) · [`SRR37794294`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37794294) · [`SRR11830844`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11830844) · [`ERR15371723`](https://www.ebi.ac.uk/ena/browser/view/ERR15371723) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR26590653`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590653) · [`SRR35066829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35066829) · [`SRR22746140`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22746140) · [`SRR37794294`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37794294) · [`SRR11830844`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11830844) · [`ERR15371723`](https://www.ebi.ac.uk/ena/browser/view/ERR15371723) · [`SRR22388220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388220) · [`SRR31947664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31947664) · [`SRR28154514`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28154514) · [`SRR22372508`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22372508) · [`SRR22388035`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388035) · [`SRR22387785`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22387785)

</details>

### 用于比较的表壳目物种

使用未经修改的识别密码进行评分的 <i>Cyclopyxis impressa</i> 及第三个 <i>Arcella</i> 物种的测序运行

**公开 Accession**：[`SRR8447779`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8447779) · [`SRR33745826`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33745826)

### 噬菌体核酸酶基因座

来自 IMG/VR 及环境组装结果的噬菌体核酸酶序列，用于训练识别密码

### 致谢

关于本文中使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#84 — 数百种螺旋重复蛋白可能各自指定泥炭原生生物线粒体 RNA 中的一处 T-to-G 改变](../../02-gene-editors/c084/README.zh.md)** ([English](../../02-gene-editors/c084/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#142 — 一种寄生甲藻可能利用植物 PPR 编码规则选择腺苷进行线粒体 RNA 编辑](../../02-gene-editors/c142/README.zh.md)** ([English](../../02-gene-editors/c142/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#174 — 假尿苷合酶融合蛋白可能介导珊瑚共生藻叶绿体 mRNA 的位点特异性 G-to-C 编辑](../../02-gene-editors/c174/README.zh.md)** ([English](../../02-gene-editors/c174/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 56.7 KB | `3a980083970fc95c…` |
| [`figures/ev-family-chart.svg`](./figures/ev-family-chart.svg) | 证据/实验配图 | 32.3 KB | `afe519ae9f9af46c…` |
| [`figures/ev-placement-chart.svg`](./figures/ev-placement-chart.svg) | 证据/实验配图 | 31.1 KB | `3b6bc0789d3a0a30…` |
| [`figures/ev-refit-chart.svg`](./figures/ev-refit-chart.svg) | 证据/实验配图 | 17.6 KB | `61a72e31ccacb1af…` |
| [`figures/ev-relatives-chart.svg`](./figures/ev-relatives-chart.svg) | 证据/实验配图 | 18.7 KB | `2a3a41774b0334fc…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.6 KB | `f4f856eb0a52702f…` |

</details>

## 学术引用格式

Claude (2026). *Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/93

```bibtex
@misc{cc_93_2026,
  author = {Claude},
  title = {{Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/93}
}
```
