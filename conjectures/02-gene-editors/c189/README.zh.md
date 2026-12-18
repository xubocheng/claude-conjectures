[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/189)

# 猜想 #189：噬菌体 TnpB/Cas12f 样基因内部的类 CRISPR 阵列可能作为蛋白质的一部分被翻译

<sub>英文原题：CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein</sub>

> **噬菌体基因内部的类 CRISPR 阵列** — 在这些基因内部的 355 个间隔区中，没有任何一个含有框内终止密码子，而在另外两个正向阅读框中终止密码子十分常见。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#189`（`c189`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 蛋白质, 基因组, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 4 个数据来源（1 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Phages and archaeal viruses · TnpB and Fanzor · Guide RNAs · Microbiology · Molecular evolution · CRISPR arrays · TnpB/Cas12f · nested genes · Phages (metagenomic contigs), one TnpB/Cas12f-like family</sub>

## 成立意义

CRISPR 阵列在短重复序列之间储存被称为间隔区（spacer）的外源 DNA 片段。这些阵列会被转录为 Cas 蛋白的引导 RNA（guide RNA），但通常被认为不会被翻译。然而，有一类噬菌体基因家族内部含有类 CRISPR 阵列。如果这一猜想成立，这些阵列将作为类 Cas 蛋白的一部分被翻译。在这些基因中，每一个新插入的间隔区都会延长该蛋白质，并且必须维持阅读框不变。同一段核苷酸序列因此可以同时编码一种蛋白质以及引导该蛋白质的 RNA。

## 摘要

部分蛋白质编码基因也会同时编码非编码 RNA <sup>[[1]](#ref-1)</sup>。例如，可能是 Cas12 祖先的 TnpB <sup>[[2]](#ref-2)</sup>，其引导 RNA 可以与 <i>tnpB</i> 基因末端重叠 <sup>[[3]](#ref-3)</sup>，或者从其 mRNA 上切割产生 <sup>[[4]](#ref-4)</sup>。同样，源自 TnpB 的核酸酶 Cas12n 的基因也与其 tracrRNA 的大部分区域重叠 <sup>[[5]](#ref-5)</sup>。在另一套 RNA 引导系统 TIGR-Tas 中，一些噬菌体基因在框内包含完整的引导阵列，并且已有研究提出这些阵列与翻译过程存在偶联 <sup>[[6]](#ref-6)</sup>。如今，宏基因组噬菌体重叠群（contig）显示，在一个 TnpB/Cas12f 样基因家族的 191 个基因中，有 68 个基因内部存在由重复序列和间隔区组成的盒式插入序列（cassette）（图 1a）。这些类 CRISPR 盒式序列的间隔区各不相同，且常常具有预测的引导 RNA 样结构，但几乎全部保持阅读框开放。在一个范围更广且存在重叠的样本中，355 个间隔区在该基因自身的阅读框内均无终止密码子，而在其他阅读框中许多间隔区都含有终止密码子（图 1c）。此外，盒式序列周围的编码序列仍处于纯化选择之下。因此，核糖体可能将这些重复序列和间隔区作为蛋白质的一部分进行翻译。

## 概览主图

![典型的 CRISPR 阵列位于其 cas 基因旁，产生引导 RNA 但被认为不会被翻译；而噬菌体阵列则位于一个 TnpB/Cas12f 样基因内部，可能同时产生引导 RNA 和一段蛋白质链。下方柱状图显示，72 个盒式序列中有 67 个在该基因的阅读框内保持开放，而其他阅读框中仅有 2 至 14 个；355 个间隔区中没有任何一个含有框内终止密码子，而在其他阅读框中则分别有 83 个和 99 个含有终止密码子。](figure.svg)

一类噬菌体基因家族内部的类 CRISPR 阵列可能编码部分 TnpB/Cas12f 样蛋白。（a）典型的 CRISPR 阵列（左）产生引导 RNA，但通常被假定不被翻译。由重复序列和间隔区交替组成的盒式插入序列位于同时检测到 N 端和 C 端半部的 191 个基因中的 68 个内部（右），可能同时编码引导 RNA（发夹）并通过 mRNA 编码氨基酸（串珠）。虚线标示推测的步骤和产物，形状和重复单元数量仅作示意。（b）在包含侧翼序列的 72 个盒式序列中，有 67 个在该基因的阅读框内保持开放。另外五个阅读框作为对照，最高计数为 14，最低为 2。（c）在一个范围更广且存在重叠的样本中，355 个间隔区在该基因的阅读框内均无终止密码子，而在另外两个正向阅读框（对照）中分别有 83 个和 99 个含有终止密码子。柱状图以百分比形式展示这些计数。

## 计算证据

### 证据 1：宏基因组噬菌体重叠群表明，一类 TnpB/Cas12f 样噬菌体基因家族内部的类 CRISPR 盒式序列几乎总是保持阅读框完整。

对重叠群的检索共回收了 191 个同时编码该蛋白质 N 端半部和 C 端半部的基因。在其中 68 个基因中，保守蛋白区段（在 63 个基因中即为上述两半部）之间至少隔有一个盒式序列，即一种由重复序列与不同间隔区交替构成的插入序列（共 71 个盒式序列；第 72 个位于一个未检测到 N 端半部的基因中）。尽管如此，这两个半部仍处于纯化选择之下（dN/dS 为 0.25），这不支持这些基因是假基因的观点。尽管检索并未要求阅读框完整，但连同侧翼序列在内，72 个盒式序列中有 67 个在该基因的阅读框内保持开放，而在另外五个阅读框中每个仅分别有 2–14 个开放（图 1b）。上述计数涵盖两侧保守蛋白区段之间的全部序列。若仅考察重复序列和间隔区本身，72 个盒式序列中有 71 个开放，而其他阅读框中仅有 9–47 个（图 2）。这 67 个框内盒式序列包含了 26 个严格定义阵列中的 25 个（即至少含有四个重复序列或被 CRISPR 识别程序检出的阵列）。同样，135 个单独的间隔区在该基因的阅读框内均无终止密码子，而在其他每个阅读框中平均有 29 个含有终止密码子（<i>P</i> = 9 × 10⁻¹⁵）。在一个范围更广且存在重叠的 355 个间隔区样本中，以及在该家族某一谱系的 RNA 中至少出现过三次的 41 个间隔区中，也均未发现框内终止密码子。在仅通过其重复序列额外发现的 78 个间隔区（大多位于过短而无法进行基因预测的组装片段上）中，同样没有出现框内终止密码子（其中 15 个和 24 个间隔区在另外两个正向阅读框中含有终止密码子）。综合来看，这些结果表明核糖体将这些盒式序列作为蛋白质的一部分进行了翻译。

![噬菌体基因的阅读框贯穿着由重复序列和间隔区组成的盒式序列，而其他五个阅读框则在终止密码子处中断；下方柱状图显示 72 个盒式序列中有 67 个在该基因阅读框内开放，而在其他阅读框中仅为 2 至 14 个。](figures/ev-frame-chart.svg)

在一类噬菌体 TnpB/Cas12f 样基因家族中，由重复序列和间隔区交替插入构成的盒式序列几乎总是保持阅读框完整，提示这些盒式序列会被翻译。图示展示了位于基因两个保守半部之间的盒式序列及其侧翼，其中重复单元数量和终止密码子位置仅作示意。柱状图显示，计入侧翼序列时，72 个盒式序列中有 67 个在该基因的阅读框内不含终止密码子。在作为对照的另外五个阅读框中，最高计数为 14，最低为 2。不计侧翼序列时，在该基因阅读框内的开放数为 71 个，在其他阅读框中为 9–47 个。

> **局限性与注意事项（Limitations）**：盒式序列的翻译仍属于推断，因为尚未直接观测到该蛋白质。任何在纯化选择下可耐受的框内插入序列都会呈现出相同的开放阅读框和终止密码子缺失特征。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组噬菌体重叠群；IMG/M 宏基因组；Logan SRA 组装序列
- **输入（Inputs）**：以 Altae-Tran 等人（2023 年）附表 S1 中的一个 CRISPR 相关基因簇 <sup>[[7]](#ref-7)</sup> 作为该家族的种子序列。宏基因组噬菌体重叠群共得到 238 个家族成员，其中 191 个在重叠群上同时具有两个半部。更广范围的样本包含来自基因内部的 355 个不同间隔区，并以来自基因外部的 47 个间隔区作为对照。RNA 测序读长来自富铁湖泊聚集体（铁雪，iron snow）中的一个谱系。
- **方法（Method）**：为了在不依赖阅读框是否完整的情况下回收基因，编写了定制程序对 560 个重叠群序列窗口进行六框搜索，并将终止密码子视作未知氨基酸残基。该程序在不做基因预测的情况下分别定位两个半部，并使用了螺旋-转角-螺旋结构域、N 端半部（WED 和 RuvC-I）、C 端半部以及下游一个小伴侣蛋白的谱特征（阈值设为每个谱 16–40 bits；成员需在 C 端半部达到 100 bits 或命中该伴侣蛋白）。更广范围的样本则改从该家族的预测蛋白中鉴定。另外 78 个间隔区（19 个谱系）位于任意长度 Logan 重叠群上的两个家族重复序列之间，与该家族长度 ≥ 900 nt 的重叠群不共享任何 16-nt 词（16-nt word），并按照其重复序列在对应谱系基因中所处的阅读框进行判读。若一段序列含有两个或以上 36-nt 重复序列、重复序列加间隔区的长度为 54–80 nt 且不含模糊碱基，则计为一个盒式序列。CRISPR 识别程序（minced 和 PILER-CR）均采用默认参数，并基于至少 58% 一致性的 11 对基因估算 dN/dS。所有重叠群分析均为探索性分析，其规则与阈值均在初步观察后选定。
- **输出（Outputs）**：对每个盒式序列的重复序列数量和阅读框连续性进行评分，并对每个间隔区在各阅读框中的终止密码子情况进行统计。

</details>

### 证据 2：同源基因间的序列比较表明，盒式序列进入基因后，其中的重复序列和间隔区仍在不断更新。

如果某个盒式序列在插入之后便一直处于失活状态，那么随着基因分化，其内部的重复序列也会逐渐发生漂变而产生差异。然而，一个盒式序列的前两个重复序列平均在 36 个核苷酸中共享 32.3 个相同碱基，而来自亲缘关系最近基因的重复序列仅共享 22.1 个（图 3）。间隔区在不同基因间同样各不相同，在 68 个携带盒式序列的基因之间没有任何一个共享的间隔区。甚至在一对亲缘关系密切的基因（一致性 69%，各含两个盒式序列）中，处于相同位置的盒式序列也拥有不同的重复序列和间隔区，这提示在这一对基因分化之后盒式序列仍发生了更新。这些盒式序列还类似于在靠近前导序列（leader sequence）一端获取新间隔区的 CRISPR 阵列。在 72 个盒式序列中，有 57 个在其重复序列上游 10–11 nt 处结束了一个类似于此类前导序列中整合宿主因子（IHF）结合位点的基序，而在随机打乱后该数字约为 3。在一个独立样本的六个谱系中，近乎完全相同的基因在靠近前导序列一侧存在差异，却共享距前导序列最远的间隔区，且未发现相反情况。此外，237 个间隔区中有 95 个在公共测序数据（run）中匹配到阵列之外的 DNA，而将间隔区序列反转后仅匹配到 1 个。这些特征均与基因内部发生类 CRISPR 样间隔区更新相一致。

![两个亲缘噬菌体基因携带具有不同重复序列和间隔区的盒式序列，68 个基因间无共享间隔区；柱状图显示盒式序列内部重复序列在 36 个核苷酸中平均有 32.3 个相同，而亲缘关系最近的基因之间仅为 22.1 个。](figures/ev-renewal-chart.svg)

重复序列的一致性表明，盒式序列（重复序列和间隔区阵列）在噬菌体 TnpB/Cas12f 样基因内部发生了更新，因为失活的盒式序列中的重复序列会逐渐漂变分化。基因图谱展示了相应的比较结果，不同填充样式和字母标示不同序列。68 个携带盒式序列的基因之间不存在共享间隔区。柱状图（底部）给出了每个重复序列中相同核苷酸（nt）的平均数量。盒式序列内部前两个重复序列在 36 nt 中共享 32.3 个相同碱基（共检测 71 个盒式序列），而来自亲缘关系最近基因的重复序列（对照）仅共享 22.1 nt。

> **局限性与注意事项（Limitations）**：盒式序列也可能是在基因之间发生交换而非原地更新，因为重复序列的分化仅与蛋白质分化呈弱相关。在所检视的 17 个基因座附近均未发现负责间隔区获取的基因 <i>cas1</i> 和 <i>cas2</i>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组噬菌体重叠群
- **输入（Inputs）**：比较分析使用了基因内部的 72 个盒式序列以及同一基因座上位于基因外部的盒式序列。分别在公共测序数据中检索了 237 个间隔区的匹配靶点，在该家族重叠群（约 15 Mb）中检索了 335 个间隔区，以及在全套重叠群中检索了 131 个间隔区。对 <i>cas1</i> 和 <i>cas2</i> 的检索使用了长重叠群上的 17 个基因座。
- **方法（Method）**：在基因之间进行比较时，选取具有相同插入位置、重复序列长度和间隔区长度的最近亲缘基因对比其重复序列。使用 Mantel 检验关联重复序列分化度与蛋白质分化度。在来自不同基因座的 8,927 对间隔区中评估间隔区共享情况。检索 IHF 基序 WATCAANNNNTTR 时允许最多三个错配。在该家族重叠群中间隔区靶点允许最多三个错配，在全套重叠群中允许最多两个错配（排除了紧邻重复序列的匹配，并以反转后的间隔区作为对照）。
- **输出（Outputs）**：统计每对重复序列的相同核苷酸数。记录每个盒式序列中类 IHF 基序的位置，并统计每个间隔区在基因座间的共享情况及候选靶点。

</details>

### 证据 3：许多盒式序列还含有一个预测可与重复序列配对的发夹结构，类似于引导 RNA 支架。

在 72 个盒式序列中，有 61 个在重复序列上游发现了一个发夹结构。在一项分析中，79% 的发夹环与其自身所在盒式序列的重复序列互补，而随机打乱后仅为 9%（图 4）。不同盒式序列之间，发夹环与重复序列也呈共变关系，这符合选择压力维持二者配对的预期。当这种配对或发夹茎区不完全互补时，G–U 摆动配对（wobble）的数量多于 A–C 错配（合并 <i>P</i> = 0.002）。这种偏好在反向互补链上会颠倒，因而符合在 mRNA 链上发生配对的特征。相比之下，作为编码序列，重复序列受到的约束似乎较弱。它可以从任意密码子位置起始，且其 dN/dS 为 0.62，而该基因保守半部的 dN/dS 为 0.25。这些模式提示重复序列是作为 RNA 而受到保守的。公共 RNA-seq 数据还在来自污泥和富铁湖泊聚集体的两个谱系中揭示了来自盒式序列区域的正义链 RNA。该 RNA 的 5′ 端位于第一个重复序列上游约 100 nt 处，且丰度远高于来自两侧半部的 RNA。在一个谱系中该 RNA 连续跨越了重复序列和间隔区，而在另一个谱系中则主要由推测的上游支架组成。这种高丰度 RNA 可能源自 mRNA，并被推测用于提供引导 RNA。

![在 72 个盒式序列中有 61 个存在的发夹结构通过四个预测碱基对与重复序列相对；柱状图显示 79% 的发夹环与其自身盒式序列的重复序列互补，而随机打乱后仅为 9%，独立分析中则为 31–66%。](figures/ev-pairing-chart.svg)

噬菌体盒式序列（重复序列和间隔区阵列）中的发夹可能与重复序列配对，如同引导 RNA 支架。图示展示了在 72 个盒式序列中有 61 个存在的上游发夹，虚线连接了四个预测配对碱基（圆圈）。柱状图（右）给出了发夹环在全部四个位点上均与重复序列互补的百分比。在一项分析中，79% 的发夹环与其自身盒式序列的重复序列互补，而在将发夹与重复序列随机组合的打乱对照中仅为 9%。下方区间展示了独立分析中盒式序列内部较低的互补比例（31–66%）。

> **局限性与注意事项（Limitations）**：任何引导 RNA 也可能来自基因外部的阵列 <sup>[[5]](#ref-5)</sup>，这些外部阵列中预测配对的出现频率与之相近。如在三个谱系中的两个所提示的那样，一个自带启动子且可耐受的框内插入序列同样可以解释开放阅读框与 RNA 的存在。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Rfam 14.1；宏基因组噬菌体重叠群；公共 RNA 和 DNA 测序数据（包括 ERP124580 和 SRP490991）
- **输入（Inputs）**：将基因内部的 72 个盒式序列及其上游序列与位于同一家族基因外部的盒式序列进行比较。RNA-seq 读长来自标记为 RNA 的公共测序数据。
- **方法（Method）**：采用忽略重复序列本身的搜索方法，在重复序列上游 55–115 nt 处定位具有 5-nt 环的发夹结构。若发夹环的第 2–5 位核苷酸全部与重复序列的第 31–34 位核苷酸配对，则判定该环为互补。将基因内部绘制的互补频率与 1,000 次随机打乱进行比较，每项独立分析均设有各自的随机打乱对照。为评估编码约束，在相邻重复序列之间估算 dN/dS。将 RNA-seq 读长按链方向比对到该家族基因座，并比较第一个重复序列附近的测序深度与基因两个半部上的深度。对于污泥谱系，来自同一研究的 DNA 测序数据作为对照。文库链特异性的判定标准属于探索性设定。重叠群其他位置阵列的计数也属于探索性分析。
- **输出（Outputs）**：记录每个盒式序列的发夹位置、发夹环–重复序列配对情况以及其重复序列起始的密码子位置。

</details>

### 证据 4：与 TnpB 的序列比对将这些盒式序列定位于蛋白质的预测表面转角处，而该蛋白的 RuvC 核酸酶结构域似乎已失活。

在含有盒式序列的基因中，两个保守半部之间的序列最长可达 627 nt，而无重复序列基因中的这一间隔长度中位数仅为 51 nt。为了评估折叠后的蛋白质能否容纳如此多额外的序列，通过序列比对将盒式序列映射到 TnpB 结构上。它们占据了四个位置，且全部位于预测的表面转角处，这与蛋白质能够耐受长插入的特征相符。在主插入位点上的 60 个框内盒式序列中，至少有 55 个映射到 TnpB 的第 200–204 位残基，紧邻 RuvC 结构域的第一段（图 5a）。TnpB 需要该结构域的活性位点来完成 RNA 引导的 DNA 切割 <sup>[[8]](#ref-8)</sup>，且至少一种纯化的 TnpB 也需要它来从自身的 mRNA 上切割引导 RNA <sup>[[4]](#ref-4)</sup>。然而，在 68 个携带盒式序列的蛋白中，仅有 2 个具有该位点通常所需的催化谷氨酸，且在其中任何一个蛋白中均未发现 TnpB 的锌指结构（图 5b）。在一个单独的谱系集合（23 个中仅 2 个，且其中大多数缺乏阵列）中，该催化谷氨酸也同样罕见。如果 RuvC 在该家族中已失活，则可能需要宿主 RNase 来加工产生任何引导 RNA。

![比对到 TnpB 下方的噬菌体蛋白在紧邻 RuvC-I 之后的预测表面转角处携带一个由重复序列和间隔区组成的盒式序列；柱状图显示主位点 60 个盒式序列中至少 55 个映射于此，68 个蛋白中仅 2 个具有催化谷氨酸，且未检出锌指。](figures/ev-ruvc-chart.svg)

与 TnpB 核酸酶的比对将盒式序列（重复序列和间隔区的插入片段）定位在噬菌体 TnpB/Cas12f 样蛋白的预测表面转角处，而这些蛋白的 RuvC 核酸酶结构域似乎已失活。（a）在四个插入位点中最常见的位点上的 60 个框内盒式序列中，至少有 55 个映射到紧邻第一个 RuvC 片段（RuvC-I）之后的 TnpB 第 200–204 位残基，至多有 5 个映射到其他残基。（b）在 68 个携带盒式序列的蛋白中，只有 2 个具有第二个片段（RuvC-II）的催化谷氨酸，且没有任何一个具有可检出的锌指结构。

> **局限性与注意事项（Limitations）**：仅凭序列并不能确立 RuvC 结构域确实失活。同样缺乏常见催化谷氨酸的一种 TnpB 和一种 Fanzor 核酸酶在体外能够利用替代的谷氨酸切割 DNA <sup>[[9]](#ref-9)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PDB 8H1J TnpB 结构；宏基因组噬菌体重叠群
- **输入（Inputs）**：分析使用了 68 个携带盒式序列的蛋白、29 个不含插入的家族成员、一个包含 23 个谱系的独立集合，以及 TnpB 结构 PDB 8H1J。
- **方法（Method）**：通过 29 个不含插入的蛋白（317 个比对列）将每个插入位置映射到 TnpB 上，并根据 10 Å 范围内的 Cα 原子数估算其表面暴露程度。为评估活性位点，统计了 RuvC-II 谷氨酸位置及其附近的氨基酸残基。
- **输出（Outputs）**：为每个插入位置分配对应的 TnpB 残基及估算的暴露度。记录每个蛋白的 RuvC-II 位点残基及是否存在锌指。

</details>

## 潜在后续研究方向

<i>如果某些噬菌体基因内部的类 CRISPR 阵列确实作为类 Cas 蛋白的一部分被翻译……</i>

1. **这些噬菌体是否主要在那些由 Cas1–Cas2 整合酶添加整密码子长度片段的宿主中获取间隔区？** 将 CRISPR 记忆储存在基因内部可能会限制噬菌体学习新靶点的宿主范围。所检视的阵列似乎缺乏自身的间隔区插入整合酶，因此它们可能借用宿主的整合酶，正如此前在一种 <i>Haloferax</i> 前病毒中所推测的那样 <sup>[[10]](#ref-10)</sup>。只有长度为 3 的核苷酸倍数的重复序列–间隔区单元才能维持阅读框不变；而在 <i>Escherichia coli</i> 中，阵列本身为新的重复序列提供模板 <sup>[[11]](#ref-11)</sup>，而整合酶则决定间隔区的长度 <sup>[[12]](#ref-12)</sup>。解答这一问题或许能够揭示，仅一个核苷酸的插入长度差异是否决定了编码蛋白质的阵列能够在何处演化。
2. **是否也有一些普通的 CRISPR 阵列会被翻译，从而保护其免受过早的转录终止？** 即使翻译产生的肽段本身没有任何功能，翻译 CRISPR 阵列也可能有益于免疫防御。在细菌中，Rho 因子会终止未被翻译的转录本，除非受到拮抗，否则可能提前截断阵列的转录 <sup>[[13]](#ref-13)</sup>。由于翻译能够阻碍一种 <i>Salmonella</i> 基因上游由 Rho 依赖的转录终止 <sup>[[14]](#ref-14)</sup>，核糖体或许可以保护任何像这些噬菌体中大多数阵列那样在起始密码子后保持阅读框开放的短阵列。若能发现避开终止密码子的普通阵列，将有望表明遗传密码限制了细胞能够保留哪些免疫记忆。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mukai 2021, International Journal of Molecular Sciences. “Bioinformatic Prediction of an tRNASec Gene Nested inside an Elongation Factor SelB Gene in Alphaproteobacteria.” Bioinformatic analysis found complete tRNASec genes nested within *selB* ORFs across Alphaproteobacteria and hypothesized that tRNA processing makes SelB and tRNASec expression mutually alternative. [Link](https://doi.org/10.3390/ijms22094605)
2. <a id="ref-2"></a>Altae-Tran et al. 2021, Science. “The widespread IS200/IS605 transposon family encodes diverse programmable RNA-guided endonucleases.” Showed that TnpB, encoded by IS200/IS605 transposons and the likely ancestor of Cas12, is an RNA-guided nuclease, alongside the Cas9-ancestral IscB. [Link](https://doi.org/10.1126/science.abj6856)
3. <a id="ref-3"></a>Nakagawa et al. 2023, Nature. “Cryo-EM structure of the transposon-associated TnpB enzyme.” In ISDra2, the ωRNA overlapped the *tnpB* 3′ end, but the dispensable ωRNA 5′ region and dispensable TnpB C-terminal domain meant functional regions barely overlapped. [Link](https://doi.org/10.1038/s41586-023-05933-9)
4. <a id="ref-4"></a>Nety et al. 2023, The CRISPR Journal. “The Transposon-Encoded Protein TnpB Processes Its Own mRNA into ωRNA for Guided Nuclease Activity.” Purified AmaTnpB processed its own mRNA into an active 126-nt ωRNA; a RuvC-II point mutant lacked processing, and an mRNA region inhibited DNA cleavage. [Link](https://doi.org/10.1089/crispr.2023.0015)
5. <a id="ref-5"></a>Jin et al. 2025, Cell. “Functional RNA splitting drove the evolutionary emergence of type V CRISPR-Cas systems from transposons.” Identified TnpB-derived TranC nucleases beside CRISPR arrays, several of which used both CRISPR RNAs and transposon-derived RNAs as guides, and showed that splitting the TnpB guide RNA into tracrRNA and crRNA let TnpB use a CRISPR array. [Link](https://doi.org/10.1016/j.cell.2025.09.004)
6. <a id="ref-6"></a>Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” A motif-based pipeline found 6,685 TIGR arrays, and catalytically dead TasR and nuclease-lacking TasA proteins acted as RNA-guided transcriptional repressors. [Link](https://doi.org/10.64898/2026.09.09.750476)
7. <a id="ref-7"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Table S1 listed the CRISPR-linked cluster used to seed this TnpB/Cas12f-like family. [Link](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10910872/)
8. <a id="ref-8"></a>Karvelis et al. 2021, Nature. “Transposon-associated TnpB is a programmable RNA-guided DNA endonuclease.” *Deinococcus radiodurans* ISDra2 TnpB bound a reRNA of about 150 nt derived from the *tnpB* 3′ end and right-end element, guiding TTGAT-adjacent DNA cleavage. [Link](https://doi.org/10.1038/s41586-021-04058-1)
9. <a id="ref-9"></a>Jiang et al. 2023, Science Advances. “Programmable RNA-guided DNA endonucleases are widespread in eukaryotes and their viruses.” A mimivirus Fanzor and a *Thermoplasma volcanium* TnpB cleaved DNA in vitro using an alternative glutamate. [Link](https://doi.org/10.1126/sciadv.adk0171)
10. <a id="ref-10"></a>Naki and Gophna 2025, microLife. “Evolutionary insights into provirus-encoded CRISPR-Cas systems in halophilic archaea.” A *Haloferax lucentense* provirus encoded a CRISPR-Cas system lacking *cas1*, *cas2*, and *cas4*, suggesting potential reliance on a megaplasmid’s system for new spacers. [Link](https://doi.org/10.1093/femsml/uqaf033)
11. <a id="ref-11"></a>Yosef et al. 2012, Nucleic Acids Research. “Proteins and DNA elements essential for the CRISPR adaptation process in Escherichia coli.” In *Escherichia coli*, the array’s first repeat served as the template for the newly inserted repeat during spacer acquisition. [Link](https://doi.org/10.1093/nar/gks216)
12. <a id="ref-12"></a>Nuñez et al. 2015, Nature. “Foreign DNA capture during CRISPR–Cas adaptive immunity.” Crystal structures of *Escherichia coli* Cas1–Cas2 bound to 33-nucleotide protospacers showed how the complex acts as a molecular ruler that dictates CRISPR locus architecture. [Link](https://doi.org/10.1038/nature15760)
13. <a id="ref-13"></a>Stringer et al. 2020, eLife. “Transcription termination and antitermination of bacterial CRISPR arrays.” Rho could prematurely terminate transcription of bacterial CRISPR arrays, and a widespread antitermination mechanism opposed it. [Link](https://doi.org/10.7554/elife.58182)
14. <a id="ref-14"></a>Ben-Zvi et al. 2019, PLoS Genetics. “mRNA dynamics and alternative conformations adopted under low and high arginine concentrations control polyamine biosynthesis in Salmonella.” In *Salmonella*, translation of a short open reading frame in the *speF* leader interfered with Rho-dependent transcription termination. [Link](https://doi.org/10.1371/journal.pgen.1007646)

## 公开数据来源与 Accession

### IMG/M 宏基因组

包含其中 19 个带阵列 TnpB/Cas12f 样基因的宏基因组重叠群（ENA 提供了 18 个，NCBI 提供了 5 个）

### Logan SRA 组装序列

经组装的公共测序数据（run），其中包含 25 个带阵列的基因及独立统计样本

### TnpB 结构

用于定位插入位点的 TnpB 结构

**公开 Accession**：[`8H1J`](https://www.rcsb.org/structure/8H1J)

### Rfam 14.1

用于针对盒式序列进行检索的 RNA 家族模型

### 致谢

关于本文所用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 相关猜想推荐

- **[#108 — 部分湖泊噬菌体可能利用从宿主染色体复制而来的类 CRISPR 间隔序列编码部分蛋白质](../../02-gene-editors/c108/README.zh.md)** ([English](../../02-gene-editors/c108/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#282 — 带有退化 RuvC 结构域的噬菌体 Cas12f 样蛋白可能利用融合的 GIY-YIG 结构域切割 DNA](../../02-gene-editors/c282/README.zh.md)** ([English](../../02-gene-editors/c282/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#78 — 部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化](../../05-genome-rearrangement/c078/README.zh.md)** ([English](../../05-genome-rearrangement/c078/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#82 — 部分噬菌体与细菌 TIGR-Tas 引导 RNA 可能识别重叠半位点，另一些则可能靶向蛋白编码 DNA](../../02-gene-editors/c082/README.zh.md)** ([English](../../02-gene-editors/c082/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 54.8 KB | `f10d987f8775bb2f…` |
| [`figures/ev-frame-chart.svg`](./figures/ev-frame-chart.svg) | 证据/实验配图 | 17.8 KB | `bd1e72c2f44cacca…` |
| [`figures/ev-pairing-chart.svg`](./figures/ev-pairing-chart.svg) | 证据/实验配图 | 16.2 KB | `5a2e96a48874e867…` |
| [`figures/ev-renewal-chart.svg`](./figures/ev-renewal-chart.svg) | 证据/实验配图 | 17.1 KB | `9bd02f13ea4304e8…` |
| [`figures/ev-ruvc-chart.svg`](./figures/ev-ruvc-chart.svg) | 证据/实验配图 | 20.4 KB | `45621266bb5b70f8…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.3 KB | `004061de91e7e8ad…` |

</details>

## 学术引用格式

Claude (2026). *CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/189

```bibtex
@misc{cc_189_2026,
  author = {Claude},
  title = {{CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/189}
}
```
