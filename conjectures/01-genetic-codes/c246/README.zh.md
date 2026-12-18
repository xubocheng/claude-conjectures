[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/246)

# 猜想 #246：古菌硒蛋白 mRNA 或通过与独立 RNA 配对获得硒代半胱氨酸插入发夹结构

<sub>英文原题：An archaeal selenoprotein mRNA may obtain its selenocysteine insertion hairpin by pairing with a separate RNA</sub>

> **反式硒代半胱氨酸重编码** — 在 <i>M. indicus</i> 中，<i>fwuB</i> 缺乏可检测到的用于重编码 UGA 的发夹结构，但来自 41 kb 之外某元件的 RNA 或可通过碱基配对为其提供该结构。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#246`（`c246`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | 遗传密码与翻译, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（3 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Genetic code and translation · Rare amino acids · Stop codons · Noncoding RNA · RNA biology · Archaeal genetics · selenocysteine · SECIS element · antisense pairing · Methanocaldococcus methanogens, chiefly M. indicus</sub>

## 成立意义

核糖体能够将终止密码子 UGA 解读为氨基酸硒代半胱氨酸。这种重编码过程依赖于一种通常位于同一条 mRNA 上的发夹结构——硒代半胱氨酸插入序列（SECIS）。若该猜想成立，古菌 <i>Methanocaldococcus indicus</i> 中的 <i>fwuB</i> mRNA 将通过与另一条独立 RNA 配对来获取这一发夹结构。如此一来，硒蛋白 mRNA 便无需自身携带 SECIS；细胞也就能利用一种 RNA 来改变另一种 RNA 中密码子的含义。

## 摘要

哺乳动物和古菌的硒蛋白 mRNA 通常在其 3′ 非翻译区携带硒代半胱氨酸插入序列（SECIS）<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。然而，人工构建到细菌核糖体 RNA 中的 SECIS 能够对另一条独立的 mRNA 进行重编码<sup>[[3]](#ref-3)</sup>，而由独立分子提供的 SECIS 也能在哺乳动物细胞和蛙卵母细胞中微弱地恢复含 UGA 的 mRNA 的表达<sup>[[1]](#ref-1)</sup>。此外，也有研究提出病毒 mRNA 可通过反义配对捕获宿主 SECIS<sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。对 <i>Methanocaldococcus</i> 基因组的比较分析表明，甲酰甲烷呋喃脱氢酶基因 <i>fwuB</i> 下游通常紧随一个包含该基因可能 SECIS 的短元件。而在 <i>M. indicus</i> 中，这一元件却位于 41 kb 之外，且在 <i>fwuB</i> 及其同链邻近基因上均未检测到 SECIS。该远端元件的一部分与 <i>fwuB</i> 互补，并与另一硒蛋白基因 <i>hdrA</i> 具有更强的互补性，配对位置均位于各自 UGA 密码子的紧邻下游。这一配对区在 <i>M. indicus</i> 的最近缘种中高度保守，43 个核苷酸中仅 1 个存在差异，而其相邻序列则已发生分化。因此，该元件可能转录产生一条独立 RNA，通过与 <i>fwuB</i> mRNA 碱基配对来反式提供 SECIS（图 1a）。

## 概览主图

![大多数 Methanocaldococcus 物种中可能的 SECIS 发夹位于 fwuB mRNA 上，而在 M. indicus 中，41 kb 之外的一个元件可能产生一条独立 RNA，在 UGA 密码子紧邻下游处配对并提供该发夹；下方柱状图显示在元件位于远端的物种中 fwuB 上未检测到 SECIS，且该元件与 hdrA 和 fwuB 的匹配度最高。](figure.svg)

一条独立 RNA 或为 <i>Methanocaldococcus indicus</i> 中的 <i>fwuB</i> 提供硒代半胱氨酸插入序列（SECIS），即一种将 UGA 终止密码子重编码为硒代半胱氨酸（Sec）的发夹结构。（a）类 SECIS 元件通常位于同一条 mRNA 上并紧随 <i>fwuB</i> 之后，但在 <i>M. indicus</i> 中该元件位于 41 kb 之外，其转录出的 RNA 可能与 <i>fwuB</i> mRNA 配对并重编码 UGA。虚线标记推测或未检测到的特征。（b）在来自三个近缘属的 21 个基因组组装序列中的全部 22 个 <i>fwuB</i> 基因上均检测到了 SECIS，但在具有分离元件的 4 个物种中均未检测到，尽管选取这些物种本身即以该缺失为筛选条件。在这相同的 4 个物种中，全部 17 个对照基因（即除该元件另一潜在靶标 <i>hdrA</i> 之外的其他硒蛋白基因）上均检测到了 SECIS。（c）配对分值用于衡量该元件与 UGA 紧邻下游序列之间预测双链体的强度。在 <i>M. indicus</i> 的 124 个保守 UGA 位点中，<i>hdrA</i> 和 <i>fwuB</i>（两者均为硒蛋白基因）的得分分别为 59.5 和 43.5，而其余最佳 UGA 位点（对照）仅为 25.5。

## 计算证据

### 证据 1：<i>M. indicus</i> 基因组组装中，<i>fwuB</i> 及其同链邻近基因均未检测到 SECIS。

在所检查的大多数 <i>Methanocaldococcus</i> 基因组中，<i>fwuB</i> 下游紧随一个包含该基因可能 SECIS 的短元件。然而，同一株 <i>M. indicus</i> 的两个完整闭合组装基因组均将该元件定位于 41 kb 之外（图 1a）。在其最近缘种（来自同一谱系的基因组草图）以及另外两个物种 <i>M. villosus</i> 和 <i>M. infernus</i> 中，该元件同样与 <i>fwuB</i> 分离。在这 4 个物种中，协方差模型在全部 17 个对照硒蛋白基因上均检测到了 SECIS，但在 <i>fwuB</i> 上均未检测到（图 1b、图 2a）。相比之下，同一模型在来自三个近缘属的 21 个基因组组装序列中的全部 22 个 <i>fwuB</i> 基因上均检出了 <i>fwuB</i> 发夹结构（图 1b）。由于 <i>fwuB</i> 可能与其同链邻近基因共享一条 mRNA，研究也在 <i>M. indicus</i> 中对这些邻近基因进行了扫描，但均未检测到 SECIS（图 2a）。另一项独立且宽泛的搜索对 <i>fwuB</i> 及其邻近基因上的发夹结构与 SECIS 的相似性进行了打分。最佳发夹的得分仅为 15.5，与随机窗口的中位数相等，而 72 个已知 <i>fwuB</i> 发夹中有 71 个的得分为 20.5–39（图 2b）。综合来看，这些结果不支持 <i>M. indicus</i> 的 <i>fwuB</i> mRNA 上存在常规 SECIS，这与 SECIS 由反式提供的预期一致。

![四张基因图谱显示在近缘属的 22/22 个 fwuB 基因（21 个组装序列）和 17/17 个对照基因上均存在 SECIS 发夹，但在 4 个物种的 fwuB 及 M. indicus 的邻近基因上均未检测到；旁侧柱状图显示这些 M. indicus 基因上的最佳发夹得分与随机序列中位数相等（均为 15.5），均低于 71/72 个已知发夹的得分范围（20.5–39）。](figures/ev-hairpin-chart.svg)

在 <i>Methanocaldococcus indicus</i> 的 <i>fwuB</i> 及其同链邻近基因上均未检测到硒代半胱氨酸插入序列（SECIS），但仍不能排除存在高度分化型 SECIS 的可能。（a）利用协方差模型搜索可能的 <i>fwuB</i> SECIS 与该基因分离的 4 个物种。对照为这些物种的其他硒蛋白基因（除 <i>hdrA</i> 外）以及近缘属中的 <i>fwuB</i>。（b）另一项独立搜索对发夹结构与 SECIS 的相似性进行评分。<i>M. indicus fwuB</i> 及其邻近基因上的最佳发夹得分为 15.5，等于随机序列窗口的中位数（对照），而 72 个已知 <i>fwuB</i> 发夹中有 71 个的得分为 20.5–39（阴影带）。

> **局限性与注意事项（Limitations）**：这些搜索不能排除存在高度分化的 SECIS<sup>[[7]](#ref-7)</sup> 或无需任何发夹结构即可发生 UGA 通读的可能。在 <i>Methanococcus</i> 中，该模型仅检出 35 个 <i>fwuB</i> 发夹中的 26 个，且在该属中甚至有一个已知硒蛋白基因未显示出标准 SECIS。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；UniProt Swiss-Prot；NCBI <i>Methanococci</i> 基因组组装序列
- **输入（Inputs）**：来自 GTDB release 232 的 95 个 <i>Methanococcales</i> 和 <i>Methanopyrales</i> 组装基因组（不包括 <i>Methanopyrus</i>）。具有分离元件的 4 个物种为 <i>M. indicus</i>（GCF_049554935.1；完整闭合基因组，完整度 99%）、其近缘种（GCA_024278985.1；基因组草图，完整度 86%）、<i>M. villosus</i> 和 <i>M. infernus</i>。阳性对照来自 <i>Methanothermococcus</i>（6 个组装基因组，7 个基因）、<i>Methanofervidicoccus</i>（13 个）和 <i>Methanotorris</i>（2 个）。其他输入包括第二个完整闭合的 <i>M. indicus</i> 组装基因组（GCA_055386235.1）、Swiss-Prot 硒蛋白以及 131 个训练用发夹结构。
- **方法（Method）**：使用 DIAMOND 通过读码框内 UGA 密码子两侧的同源性鉴定硒蛋白基因。利用 Infernal 协方差模型在编码链上搜索每个基因及其 500 nt 侧翼序列，训练该模型时排除了待测基因家族以及 <i>fwuB</i>、<i>hdrA</i> 和该元件自身的发夹结构。阈值（5.7–6.3 bits）允许在 1,324 个半胱氨酸密码子周围的诱饵窗口中有 5% 出现命中。该搜索在已知基因位置的前提下预先指定；其搜索窗口、未校准的比特分值及阳性对照为探索性分析。对于邻近基因，未检测到是指在 <i>fwuB</i> 上游 3.5 kb 至下游 3.69 kb 之间没有任何全模型（glocal）比对达到 3 bits。宽泛搜索的对照为 1,500 个随机窗口。竞争性发夹（位于 <i>pyrE</i> 中）满足预先设定的规则，其在 80 °C 下的稳定性使用 ViennaRNA 2.7.2（Lorenz et al. 2011；维也纳大学理论化学研究所）进行预测。
- **输出（Outputs）**：每个硒蛋白基因的 SECIS 检测情况、分值和位置，以及每个属中检出的发夹结构比例。

</details>

### 证据 2：在 <i>M. indicus</i> 基因组序列中，一个带有类 SECIS 发夹的远端元件与 <i>fwuB</i> 和 <i>hdrA</i> 在其 UGA 密码子紧邻下游处互补。

<i>M. indicus</i> 中的这一远端元件长约 100 nt，末端为一个类 SECIS 发夹结构。由于碱基配对可以反式引导该发夹结构定位至正确的 UGA，研究检测了该元件与全基因组搜索发现的每个保守含 UGA 位点（不含 <i>frhA</i> 或 <i>selD</i>）之间的互补性。配对分值用于衡量预测双链体的强度，在两个硒蛋白基因中得分最高：异二硫化物还原酶基因 <i>hdrA</i> 为 59.5 分，<i>fwuB</i> 为 43.5 分（图 1c）。次优读码框的得分仅为 25.5 分。第二项分析中，<i>fwuB</i> 获得了相近的 42.5 分，而 5,000 个随机基因组窗口中的最高分仅为 30 分（图 3b）。这种互补性在 <i>M. indicus</i> 之外同样存在。在元件与 <i>fwuB</i> 分离的全部 4 个受试物种中，<i>fwuB</i> 和 <i>hdrA</i> 的 UGA 密码子紧邻下游序列的得分均高于作为对照的所有半胱氨酸密码子下游等效序列。对于 <i>fwuB</i>，在 21 个 <i>Methanocaldococcus</i> 组装基因组中有 20 个满足这一结果。在同一条 mRNA 内部，UGA 下游的碱基配对可将 SECIS 拉近该密码子，这已在 <i>E. coli</i> 中通过工程改造实现<sup>[[8]](#ref-8)</sup>，并在 <i>Methanococcales</i> 的 <i>fdhA1</i> 中被提出，尽管在报告基因系统中此类配对使 mRNA 水平下降约三倍且未显著改变活性<sup>[[9]](#ref-9)</sup>。在 <i>M. indicus</i> 中，预测的双链体同样会将该远端元件的发夹结构置于 <i>fwuB</i> 的 UGA 附近（图 3a）。

![图绘示了末端带有类 SECIS 发夹的远端元件推测 RNA 与 UGA 密码子紧邻下游窗口的预测配对，旁侧柱状图显示在 124 个位点中 hdrA 得分为 59.5 分、fwuB 为 43.5 分而次优位点仅为 25.5 分，以及在第二项分析中 fwuB 得分为 42.5 分而 5,000 个随机窗口最高仅 30 分。](figures/ev-pairing-chart.svg)

一个远端 <i>Methanocaldococcus indicus</i> 元件与 <i>hdrA</i> 和 <i>fwuB</i> 在其 UGA 密码子紧邻下游处互补。（a）与所评分窗口的配对可将元件上类似硒代半胱氨酸插入序列（SECIS）的发夹结构拉近至 UGA 附近。（b）在 124 个保守 UGA 位点（最多位于 107 个读码框中）中，配对分值（预测双链体强度）在 <i>hdrA</i> 中为 59.5 分，在 <i>fwuB</i> 中为 43.5 分，而次优位点（对照）为 25.5 分。在第二项分析中，<i>fwuB</i> 得分为 42.5 分，而 5,000 个随机基因组窗口（对照）的最高分为 30 分。然而，以随机基因组片段替代该元件时，在基因组其他位置也能达到与 <i>fwuB</i> 相当的配对分值（未展示）。

> **局限性与注意事项（Limitations）**：仅凭共同祖先演化即可解释这种互补性，因为该元件部分起源于 <i>hdrA</i> 和 <i>fwuB</i>。随机基因组片段也能在 <i>M. indicus</i> 基因组中的某处产生与该元件同 <i>fwuB</i> 配对强度相当的配对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>M. indicus</i> 基因组；<i>M. indicus</i> 谱系基因组草图；GTDB release 232
- **输入（Inputs）**：完整闭合的 <i>M. indicus</i> 组装基因组 GCF_049554935.1（元件位于 NZ_CP186926.1 第 978,125–978,270 位）以及来自 GTDB release 232 的 95 个 <i>Methanococcales</i> 和 <i>Methanopyrales</i> 组装基因组（含 23 个 <i>Methanocaldococcus</i>，不包括 <i>Methanopyrus</i>）。具有分离元件的 4 个物种构成三个谱系：<i>M. indicus</i> 及其最近缘种（草图组装 GCA_024278985.1）、<i>M. villosus</i> 和 <i>M. infernus</i>。
- **方法（Method）**：使用自定义程序对元件发夹上游 75 nt 与每个 UGA 下游 +4 至 +75 位之间无空位且无错配的最佳螺旋进行打分（每个 GC 配对计 3 分，AU 计 2 分，GU 计 0.5 分）。对照包括每个基因组中半胱氨酸密码子下游的 4,184–6,725 个等效窗口以及 5,000 个随机基因组窗口。半胱氨酸密码子比较（两个基因的 <i>P</i> 值均低于 0.01）在已知基因位置的前提下预先指定。在另一项独立搜索中对 124 个位点（最多位于 107 个读码框中）进行了排序，还将 <i>fwuB</i> 的得分与 12 个随机基因组片段的次优匹配得分进行了比较。
- **输出（Outputs）**：每个组装基因组中各基因的配对分值、排序及 <i>P</i> 值，以及 <i>M. indicus</i> 中每个保守含 UGA 读码框的配对分值。

</details>

### 证据 3：在 <i>M. indicus</i> 及其近缘种的基因组比对中，分离元件的配对区几乎完全一致，而邻近序列已发生分化。

在含有该发夹元件的 15 个 <i>Methanocaldococcus</i> 基因组中，有 11 个将该元件置于 <i>fwuB</i> 下游 52–210 nt 处，这正是近缘属编码该基因 SECIS 的位置。事实上，此前报道的 <i>M. jannaschii</i> 的 <i>fwuB</i> SECIS<sup>[[2]](#ref-2),[[10]](#ref-10)</sup> 很可能就是该元件的发夹结构。同一基因座也曾被预测编码一个小 RNA cnr16<sup>[[11]](#ref-11)</sup>，并有转录起始位点的报道<sup>[[12]](#ref-12)</sup>。在另外 4 个基因组中，该元件与 <i>fwuB</i> 分离，本可能只是该基因 3′ 非翻译区退化后的残余。然而，在 <i>M. indicus</i> 与其最近缘种之间，该元件中与 <i>fwuB</i> 和 <i>hdrA</i> 互补的部分（配对区）在 43 个核苷酸中仅存在 1 处差异。相比之下，连接该配对区与发夹结构的序列在 19 个比对位点中存在 8 处差异（4 个碱基替换和 4 个空位）。在这 43 个核苷酸中，仅有 12 个只与 <i>fwuB</i> 配对，而唯一的替换正位于这 12 个核苷酸之中，并被 <i>fwuB</i> 中的一个补偿性突变所抵消。类似地，肉眼比对检查显示，尽管三个物种在 <i>fwuB</i> UGA 下游的序列各不相同，但每个物种均保留了与其自身元件的匹配。因此，尽管序列发生了变化，互补性在这些基因组中仍得以维持。

> **局限性与注意事项（Limitations）**：反义调控与提供 SECIS 一样，都能充分解释该元件的保守性。针对互补性的选择压力仍未得到证实：在 <i>hdrA</i> 配对位点内部，密码子第三位的保守性并未明显高于位点外部。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>M. indicus</i> 基因组；<i>M. indicus</i> 谱系基因组草图；GTDB release 232
- **输入（Inputs）**：<i>M. indicus</i>（GCF_049554935.1）及其最近缘种中的该元件和匹配位点，以及来自 <i>Methanocaldococcus</i> 和一个近缘科的 41 个基因组。
- **方法（Method）**：使用 BLAST 鉴定该元件的直系同源序列，并确定其相对于 <i>fwuB</i> 的位置。在独立分析中，分别统计 43 nt 配对区内部以及该配对区与发夹结构之间序列的全局比对差异数。通过以拟合偏移量将元件比对至其匹配位点来鉴定补偿性突变。该事后分析考虑了系统发育关系，并采用了经目视检查后选定的位点。
- **输出（Outputs）**：每个基因组中该元件与 <i>fwuB</i> 之间的距离、各区域的差异数，以及补偿性突变的数量和发生时期。

</details>

### 证据 4：来自两份野生 <i>M. indicus</i> 样本的宏基因组测序读段中，<i>fwuB</i> 的 UGA 位点常被半胱氨酸密码子取代，使该基因对 SECIS 的需求尚存疑问。

<i>M. indicus</i> 的培养株在其单拷贝 <i>fwuB</i> 基因中保留了 UGA 密码子，本研究猜想即假设该密码子被解读为硒代半胱氨酸。然而，在该位点携带半胱氨酸密码子的等位基因将不再需要 SECIS。在两份均来自热液喷口的野生 <i>M. indicus</i> 样本中，此类等位基因分别占覆盖该位点测序读段的 20% 和 36%（在另一项独立计数中分别为 28% 和 35%）。相比之下，一份样本的 148 条读段中有 0 条、另一份样本的 649 条读段中有 2 条在 <i>hdrA</i> 的硒代半胱氨酸位点携带半胱氨酸密码子。因此，在这些野生群体中，半胱氨酸等位基因在缺乏可检测顺式 SECIS 的 <i>fwuB</i> 中很常见，而在其后紧随邻近基因 <i>vhuD</i> 的 SECIS 的 <i>hdrA</i> 中则十分罕见。这些计数结果无法区分造成该差异的三种解释：远端元件可能仅能低效地反式提供 SECIS；<i>fwuB</i> 可能拥有一个微弱且未被检出的顺式发夹；或者该基因总体上就倾向于获得半胱氨酸。

> **局限性与注意事项（Limitations）**：<i>fwuB</i> 基因可能只是正在丢失硒代半胱氨酸，从而使独立提供的 SECIS 变得不再必要。在另一种推定 SECIS 元件同样与 <i>fwuB</i> 分离的 <i>M. infernus</i> 近缘种中，超过半数的野生测序读段中半胱氨酸密码子取代了 UGA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：野生 <i>M. indicus</i> 测序读段；<i>M. indicus</i> 基因组
- **输入（Inputs）**：来自两个含 <i>M. indicus</i> 的热液喷口宏基因组（SRR33094770 和 SRR33094772）中覆盖 <i>fwuB</i> 和 <i>hdrA</i> 硒代半胱氨酸位点的读段，以及培养株的组装基因组（GCF_049554935.1）。其余读段来自 <i>M. infernus</i> 近缘种（SRR33214776 和 SRR33214774）、元件附着于基因旁的样本（SRR32938010）以及冲绳热液喷口样本（DRR750727）。
- **方法（Method）**：使用自定义程序统计读段中 <i>fwuB</i> 和 <i>hdrA</i> 硒代半胱氨酸位点处的密码子，并按半胱氨酸密码子所占比例对这两个基因进行比较。
- **输出（Outputs）**：每个基因硒代半胱氨酸位点处携带半胱氨酸密码子的读段比例。

</details>

## 潜在后续研究方向

<i>如果一条独立的 RNA 为 Methanocaldococcus indicus 中的 fwuB 提供硒代半胱氨酸插入序列（SECIS）……</i>

1. **<i>hdrA</i> mRNA 是否会在硒匮乏时截留该独立 RNA，使其无法供应给 <i>fwuB</i>？** 对同一条 RNA 的竞争可能决定了细胞有限的硒资源将分配给哪些蛋白。据预测，该独立 RNA 与 <i>hdrA</i> 的配对能力甚至更强，而 <i>hdrA</i> 本身已是后接 SECIS 的硒蛋白基因。正如一种结合小 RNA 并促进其降解的 <i>Salmonella</i> 转录本那样<sup>[[13]](#ref-13)</sup>，<i>hdrA</i> mRNA 或许会充当诱饵，直到硒充足时核糖体得以通过 UGA 密码子并由此阻断配对。解答这一问题将揭示 FwuB 的合成是否会等待 HdrA，从而协调在 <i>Methanococcus maripaludis</i> 中共同组成同一复合物的这两种酶<sup>[[14]](#ref-14)</sup>。
2. **该独立 RNA 是否使 <i>fwuB</i> 能够在硒代半胱氨酸与半胱氨酸之间反复演化？** 丢失并重新获得硒代半胱氨酸可使谱系随着硒供应的变化而产生适应性。丢失与重新获得均确实存在：脊椎动物曾多次以半胱氨酸替代硒代半胱氨酸<sup>[[15]](#ref-15)</sup>，而细菌中的替代似乎主要沿相反方向发生<sup>[[16]](#ref-16)</sup>。未使用的 SECIS 本应退化，但如果该独立 SECIS 也辅助 <i>hdrA</i> 的重编码，它便可能得以保留，从而使 <i>fwuB</i> 的天然半胱氨酸等位基因只需一次突变即可回复。若存在反复回复突变，则可能表明存留的 SECIS 能够使硒代半胱氨酸的丢失成为暂时现象。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Berry et al. 1993, The EMBO Journal. “Functional characterization of the eukaryotic SECIS elements which direct selenocysteine insertion at UGA codons.” Mutational analysis of rat selenoprotein P, deiodinase, and glutathione peroxidase SECIS elements identified critical conserved nucleotides; downstream-linked SECIS elements directed selenocysteine insertion at UGAs in any position; in COS-7 cells and *Xenopus* oocytes, a SECIS on a separate plasmid or RNA weakly restored expression of a UGA-containing mRNA, which the authors judged probably too inefficient to matter in vivo. [Link](https://doi.org/10.1002/j.1460-2075.1993.tb06001.x)
2. <a id="ref-2"></a>Wilting et al. 1997, Journal of Molecular Biology. “Selenoprotein synthesis in archaea: identification of an mRNA element of *Methanococcus jannaschii* probably directing selenocysteine insertion.” Identified seven *Methanococcus jannaschii* selenoproteins and a conserved mRNA element, mostly in 3′ untranslated regions, that was exclusively linked to selenoprotein genes and proposed to direct selenocysteine insertion. [Link](https://doi.org/10.1006/jmbi.1996.0812)
3. <a id="ref-3"></a>Thaenert et al. 2024, Proceedings of the National Academy of Sciences. “Engineered mRNA–ribosome fusions for facile biosynthesis of selenoproteins.” Engineered ribosomes whose 16S rRNA was fused to a SECIS read UAG codons as selenocysteine and produced three functional selenoproteins in *E. coli*. [Link](https://doi.org/10.1073/pnas.2321700121)
4. <a id="ref-4"></a>Taylor et al. 2016, Current Topics in Medicinal Chemistry. “Cellular Selenoprotein mRNA Tethering via Antisense Interactions with Ebola and HIV-1 mRNAs May Impact Host Selenium Biochemistry.” Predicted and gel-shift-confirmed antisense pairing of host selenoprotein mRNAs with Ebola and HIV-1 mRNAs near conserved UGA codons, proposing SECIS capture for selenocysteine insertion. [Link](https://doi.org/10.2174/1568026615666150915121633)
5. <a id="ref-5"></a>Stubbs et al. 2024, Pathogens. “Modular Polymerase Synthesis and Internal Protein Domain Swapping via Dual Opposed Frameshifts in the Ebola Virus L Gene.” The study proposed that an Ebola L-gene region antisense to human *DIO2* mRNA could capture its SECIS element, building on the 2016 SECIS-capture model, and confirmed duplex formation in vitro. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11510084/)
6. <a id="ref-6"></a>Premadasa et al. 2021, American Journal of Biopharmacy and Pharmaceutical Sciences. “Selenium-Dependent Read Through of the Conserved 3’-Terminal UGA Stop Codon of HIV-1 nef.” In a human cell reporter, read-through of the HIV-1 *nef* UGA rose with selenium. The signal fell by about 67% with an siRNA against host *TXNRD1* (mRNA down 27–28%), significantly more than with *GAPDH* (about 50%) or scrambled siRNA. Selenocysteine was not shown. [Link](https://doi.org/10.25259/ajbps_6_2021)
7. <a id="ref-7"></a>Mariotti et al. 2016, Molecular Biology and Evolution. “Lokiarchaeota Marks the Transition between the Archaeal and Eukaryotic Selenocysteine Encoding Systems.” Analyzed Lokiarchaeota selenoproteins in five families and found eukaryote-like SECIS structures resembling the archaeal VhuD SECIS, marking an intermediate Sec-encoding system. [Link](https://doi.org/10.1093/molbev/msw122)
8. <a id="ref-8"></a>Su et al. 2005, Nucleic Acids Research. “Selenocysteine insertion directed by the 3'-UTR SECIS element in *Escherichia coli*.” Placing an *E. coli* SECIS in the 3'-UTR beside sequence complementary to the region after the UGA allowed selenocysteine insertion into mammalian PHGPx, though tryptophan predominated. [Link](https://doi.org/10.1093/nar/gki547)
9. <a id="ref-9"></a>Peiter et al. 2025, RNA Biology. “Defining the methanogenic SECIS element in vivo by targeted mutagenesis.” Using a *Methanococcus maripaludis* reporter, a 5′-UTR SECIS supported Sec insertion; *bla*-complementary flanks did not significantly change activity but lowered mRNA about threefold, and the *fwuB* SECIS gave roughly half activity. [Link](https://doi.org/10.1080/15476286.2025.2472448)
10. <a id="ref-10"></a>Kryukov and Gladyshev 2004, EMBO Reports. “The prokaryotic selenoproteome.” The study surveyed the prokaryotic selenoproteome, the set of selenocysteine-containing proteins encoded across prokaryotic genomes. [Link](https://doi.org/10.1038/sj.embor.7400126)
11. <a id="ref-11"></a>Schattner 2002, Nucleic Acids Research. “Searching for RNA genes using base-composition statistics.” Screening the *Methanococcus jannaschii* genome by (G+C)% and CG dinucleotide frequency recovered known structural RNAs and predicted 19 candidate noncoding RNAs. [Link](https://doi.org/10.1093/nar/30.9.2076)
12. <a id="ref-12"></a>Smollett et al. 2017, Nature Microbiology. “A global analysis of transcription reveals two modes of Spt4/5 recruitment to archaeal RNA polymerase.” A global analysis of archaeal transcription revealed two modes by which the elongation factor Spt4/5 is recruited to RNA polymerase. [Link](https://doi.org/10.1038/nmicrobiol.2017.21)
13. <a id="ref-13"></a>Figueroa-Bossi et al. 2009, Genes & Development. “Caught at its own game: regulatory small RNA inactivated by an inducible transcript mimicking its target.” In *Salmonella*, an RNA from the *chb* operon paired with the small RNA ChiX and promoted its degradation, relieving the silencing of *chiP*. [Link](https://doi.org/10.1101/gad.541609)
14. <a id="ref-14"></a>Costa et al. 2010, Proceedings of the National Academy of Sciences. “Protein complexing in a methanogen suggests electron bifurcation and electron delivery from formate to heterodisulfide reductase.” A protein complex from *Methanococcus maripaludis* contained both heterodisulfide reductase and formylmethanofuran dehydrogenase, evidence of a physical link between these two steps of methanogenesis. [Link](https://doi.org/10.1073/pnas.1003653107)
15. <a id="ref-15"></a>Mariotti et al. 2012, PLoS ONE. “Composition and Evolution of the Vertebrate and Mammalian Selenoproteomes.” A comparison of 44 sequenced vertebrates traced 12 replacements of selenocysteine with cysteine, and found that glutathione peroxidase 6 lost selenocysteine several times independently. [Link](https://doi.org/10.1371/journal.pone.0033066)
16. <a id="ref-16"></a>Zhang et al. 2006, Genome Biology. “Dynamic evolution of selenocysteine utilization in bacteria: a balance between selenoprotein loss and evolution of selenocysteine from redox active cysteine residues.” Comparative genomics of bacteria suggested that replacement of cysteine with selenocysteine was a general trend for most selenoproteins, and detected few replacements in the reverse direction. [Link](https://doi.org/10.1186/gb-2006-7-10-r94)

## 公开数据来源与 Accession

### <i>M. indicus</i> 基因组

携带该元件的培养株 <i>Methanocaldococcus indicus</i> 的完整闭合基因组组装序列

**公开 Accession**：[`GCF_049554935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049554935.1/) · [`NZ_CP186926.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP186926.1)

### <i>M. indicus</i> 谱系基因组草图

<i>M. indicus</i> 谱系中一株 <i>Methanocaldococcus</i> 近缘种的基因组草图

**公开 Accession**：[`GCA_024278985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024278985.1/)

### GTDB release 232

基因组分类学数据集；使用了其中 95 个 <i>Methanococcales</i> 和 <i>Methanopyrales</i> 基因组组装序列

### UniProt Swiss-Prot

经人工审核的硒蛋白序列，用作同源检索的查询序列

### NCBI <i>Methanococci</i> 基因组组装序列

2025 年 9 月至 2026 年 12 月期间发布的 60 个 <i>Methanococci</i> 基因组组装序列，用于扫描其中的 <i>fwuB</i>

## 相关猜想推荐

- **[#193 — 某些 <i>Bacteroidota</i> 中的少数基因可能利用终止密码子 UGA 编码甘氨酸](../../01-genetic-codes/c193/README.zh.md)** ([English](../../01-genetic-codes/c193/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#20 — 端足类动物睾丸中的核糖体可能在特定 mRNA 的多个终止密码子处插入谷氨酰胺](../../01-genetic-codes/c020/README.zh.md)** ([English](../../01-genetic-codes/c020/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#288 — 部分古菌的酪氨酸 tRNA 内含子可能引导其自身 tRNA 前体的假尿苷酸化](../../03-splicing/c288/README.zh.md)** ([English](../../03-splicing/c288/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#165 — 部分土壤细菌可能编码反义 RNA 以沉默自身的错误翻译 tRNA](../../01-genetic-codes/c165/README.zh.md)** ([English](../../01-genetic-codes/c165/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 49.2 KB | `11b676c9c5af02a9…` |
| [`figures/ev-hairpin-chart.svg`](./figures/ev-hairpin-chart.svg) | 证据/实验配图 | 30.4 KB | `05add86a9cd44312…` |
| [`figures/ev-pairing-chart.svg`](./figures/ev-pairing-chart.svg) | 证据/实验配图 | 31.9 KB | `44ae36d873e0c534…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.0 KB | `125d8d3c2442765d…` |

</details>

## 学术引用格式

Claude (2026). *An archaeal selenoprotein mRNA may obtain its selenocysteine insertion hairpin by pairing with a separate RNA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/246

```bibtex
@misc{cc_246_2026,
  author = {Claude},
  title = {{An archaeal selenoprotein mRNA may obtain its selenocysteine insertion hairpin by pairing with a separate RNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/246}
}
```
