[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/282)

# 猜想 #282：带有退化 RuvC 结构域的噬菌体 Cas12f 样蛋白可能利用融合的 GIY-YIG 结构域切割 DNA

<sub>英文原题：Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain</sub>

> **一种候选的 RNA 引导型 GIY-YIG 核酸酶** — 在全部 33 个全长融合蛋白中，常规的 Cas12 核酸酶结构域（RuvC）均缺失其第一个催化天冬氨酸，而 GIY-YIG 结构域则保留了其活性位点基序。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#282`（`c282`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | RNA 引导系统, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（6 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Phages and archaeal viruses · TnpB and Fanzor · Nucleases · Guide RNAs · CRISPR biology · Protein evolution · Cas12f · GIY-YIG nuclease · RuvC loss · Phages and integrated mobile elements of bacteria; hosts unassigned</sub>

## 成立意义

CRISPR–Cas12 蛋白利用向导 RNA 识别 DNA 靶标，并通过 RuvC 核酸酶结构域将其切割。在许多谱系中，RuvC 已经发生退化，仅保留结合 DNA 而不进行切割的功能。然而，一些带有退化 RuvC 的噬菌体 Cas12f 样蛋白融合携带着一个 GIY-YIG 核酸酶结构域。如果这一猜想成立，该结构域将替代 RuvC 来切割其靶标。这些蛋白将成为已知首类使用该类型核酸酶的天然 CRISPR 效应蛋白。由此可见，蛋白可通过与不相关酶发生融合，重新获得已丧失的催化活性。

## 摘要

CRISPR 效应蛋白能够获得新的核酸酶结构域：已有多个成员在演化过程中获得了 HNH 结构域 <sup>[[1]](#ref-1)</sup>，且研究者也在实验室中将 Cas9 与 GIY-YIG 结构域进行了人工融合 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。如今，来自噬菌体及整合可移动元件的序列揭示了 GIY-YIG 结构域与 Cas12f 样核心的天然融合体（图 1a）。在蛋白序列比对中，RuvC 的第一个催化天冬氨酸存在于 25 个活性 Cas12f1 蛋白中的 22 个里，但在全部 33 个全长融合蛋白中均缺失（图 1b）。相比之下，尽管该结构域整体序列分化很大，这 33 个融合蛋白却全部保留了 GIY-YIG 活性位点基序中的 6 个残基。这些融合基因座还具备 RNA 引导系统的特征：大多数编码一个预测的支架（即向导 RNA 的折叠部分；图 1c），且部分基因座携带含有与候选靶标相匹配间隔序列的 CRISPR 阵列。因此，这些噬菌体蛋白可能利用向导 RNA 识别 DNA，但改用 GIY-YIG 而非 RuvC 进行切割（图 1a）。

## 概览主图

![Cas12f1 将向导 RNA 固定在 DNA 上并利用 RuvC 进行切割，而带有退化 RuvC 的噬菌体 Cas12f 样蛋白则被推测利用其融合的 GIY-YIG 结构域进行切割；下方柱状图显示全部 33 个融合蛋白均缺失 RuvC 天冬氨酸但保留 GIY-YIG 基序，且大多数融合基因座具有预测的向导 RNA 支架。](figure.svg)

噬菌体 Cas12f 样蛋白可能利用融合的 GIY-YIG 核酸酶结构域切割 DNA，尽管切割活性尚未经过实验测定。(a) 活性 Cas12f1（上）利用向导 RNA 识别 DNA 并使用 RuvC 核酸酶（蓝色）进行切割，而融合蛋白（下）具有退化的 RuvC（灰色），并可能转而使用 GIY-YIG（橙色）。虚线轮廓标示推测的特征。(b) 在序列比对中，RuvC 的第一个催化天冬氨酸（D）存在于 25 个活性 Cas12f1 蛋白（对照）中的 22 个里，但在 33 个全长融合蛋白中均不存在。全部 33 个融合蛋白均保留了 GIY-YIG 活性位点基序中的 6 个残基（圆圈）。(c) RNA 结构检索在 68 个融合基因座中的 55 个以及缺少 GIY-YIG 的未融合近缘蛋白的 558 个基因座中的 372 个里预测到一个共有支架（向导 RNA 的折叠部分）。该支架未能匹配编码 Cas12f 和 Cas12m 样蛋白的其余 969 个 Cas12 基因座（对照）中的任何一个。上述计数包含用于构建支架模型的基因座。

## 计算证据

### 证据 1：蛋白序列比对显示，在全部 33 个全长 Cas12f 样融合蛋白中 RuvC 均已退化，而 GIY-YIG 活性位点基序保持完整。

在谱图比对中，一个代表性融合蛋白的核心区匹配到 Cas12f1（HHsearch 概率 99.8%），而 Cas12f1 需要一个锌指结构和三个酸性 RuvC 残基才能切割 DNA。其中第一个残基即 RuvC-I 天冬氨酸，存在于 25 个活性 Cas12f1 蛋白中的 22 个里，但在全部 33 个融合蛋白中均缺失，且这些融合蛋白同样缺少锌指结构和 RuvC-III 催化基序（图 2b）。在 Cas12f1 的一些无活性近缘蛋白中，预测有一个 HTH 样结构域取代了这两个部分 <sup>[[4]](#ref-4)</sup>。该天冬氨酸在全部 40 个未融合近缘蛋白（缺乏 GIY-YIG）中也同样缺失，因此该天冬氨酸的丢失并非融合蛋白所特有。丢失的酸性残基有时可由另一个残基替代，正如在一些催化位点发生重排的相关 TnpB 核酸酶中所见 <sup>[[4]](#ref-4)</sup>，但这些融合蛋白在预期位置上并未保守保留任何替代残基。在核心区之外，该代表性融合蛋白还含有一个匹配至 GIY-YIG 家族 T5orf172 的 C 端结构域（概率 98.2%）。该结构域似乎是单次获得事件的结果，因为 33 个融合蛋白中有 32 个聚集于同一进化枝（分支支持率 0.999），且该结构域与核心区共同分化（Mantel r = 0.48）。这 33 个结构域目前平均仅共享 39% 的序列一致性，但均保留了 GIY-YIG 活性位点基序的 6 个残基。根据一个同源蛋白的 AlphaFold 模型，这 6 个残基中的两个（R395 和 E423）对应于 GIY-YIG 核酸酶 I-TevI 中对催化至关重要的残基 <sup>[[5]](#ref-5)</sup>（图 2a）。在如此高度分化的结构域中该基序仍保持保守，这反对功能丧失的假说。

![(a) 将一个同源蛋白预测的 GIY-YIG 结构域叠合至已解析的 I-TevI 结构域上，TM-score 为 0.50。(b) 三类比对蛋白的对比显示，活性 Cas12f1 具有 RuvC-I 天冬氨酸（22/25）、锌指（74/77）和 RuvC-III 基序，而 33 个融合蛋白均不具备上述位点，但全部保留了 6 个 GIY-YIG 活性位点残基；未融合近缘蛋白同样缺失天冬氨酸和锌指。](figures/ev-residues-chart.svg)

蛋白序列比对表明，Cas12f 样核心与 GIY-YIG 结构域的融合蛋白具有退化的 RuvC 核酸酶结构域。(a) 一个同源蛋白预测的 GIY-YIG 结构域（橙色，AlphaFold DB A0A6N7XIU3）叠合至已解析的 I-TevI R27A 突变体催化结构域（灰色，PDB 1LN0）上。按已解析结构长度归一化的 TM-score 为 0.50。未比对部分呈浅色显示，圆点标示 Arg152 和 Glu177 及其在 I-TevI 中的对应残基。该同源蛋白在融合蛋白 13% 的覆盖范围内具有 30.4% 的序列一致性。(b) 数字表示含有各位点的蛋白数量，其中锌指使用了更大的对比数据集。作为对照的活性 Cas12f1（上）需要所标记的三个位点来切割 DNA。全部 33 个全长融合蛋白（中）均缺失这些位点，但保留了 GIY-YIG 活性位点基序中的 6 个残基（圆圈），尽管其 GIY-YIG 结构域平均仅共享 39% 的序列一致性。未融合近缘蛋白（下）不含 GIY-YIG 结构域，同时也缺失 RuvC-I 天冬氨酸和锌指。各结构域未按比例绘制。

> **局限性与注意事项（Limitations）**：仅凭活性位点残基的保守性并不足以证明该融合结构域能够切割 DNA。六项间接检测均未发现切割预期产生的基因组痕迹，且切割活性本身尚未经过实验测定。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Protein Data Bank；AlphaFold DB；Pfam
- **输入（Inputs）**：序列比对包含 33 个全长融合蛋白（来自 68 个基因座）、40 个未融合近缘蛋白、12 个外群蛋白和 25 个活性 Cas12f1 蛋白。此外，还在 312 条未融合序列、125 条外群序列和 77 条 Cas12f1 序列中检索了锌指结构域。使用的结构包括 AsCas12f1（PDB 8J12）、I-TevI R27A（PDB 1LN0）以及一个同源蛋白的模型（AlphaFold A0A6N7XIU3，在融合蛋白 13% 的覆盖范围内序列一致性为 30.4%）。使用的 Pfam 谱图为 PF10544（T5orf172）、PF01541（GIY-YIG）和 PF07282（锌指）。
- **方法（Method）**：在这项探索性分析中，融合蛋白按 90% 序列一致性进行单连锁聚类，对比序列按 50% 一致性聚类（从中分别随机抽取 40、12 和 25 条序列用于比对），并利用 HHsearch 进行结构域注释。在 AsCas12f1 第 364 位点处检索了潜在的替代酸性残基。使用 TM-align 将 AlphaFold 模型叠合到 I-TevI 上（按 I-TevI 结构长度归一化的 TM-score 约为 0.5）。使用 FastTree（LG 模型）构建核心区的系统发育树，并通过 999 次置换的 Mantel 检验比较核心区与结构域的距离矩阵。文献检索仅部分覆盖了最相近研究 <sup>[[1]](#ref-1),[[4]](#ref-4)</sup> 的补充材料，未发现关于该融合蛋白的报道，不过文献 <sup>[[1]](#ref-1)</sup> 的表 S1 列出了该代表性融合蛋白所属的聚类簇。
- **输出（Outputs）**：每个蛋白的 RuvC 和 GIY-YIG 活性位点残基、核心区的系统发育树，以及锌指结构域的存在情况（在 33 个融合蛋白中检出 0 个、312 个未融合近缘蛋白中检出 0 个、77 条 Cas12f1 序列中检出 74 个）。

</details>

### 证据 2：RNA 结构检索在大多数融合基因座中预测到一个向导 RNA 支架，提示 RNA 仍可引导 Cas12f 样核心结合至 DNA。

研究者利用候选支架与 CRISPR 重复序列相连的协方差（序列与结构）模型，对每个基因终止密码子周围的区域进行检索，以寻找向导 RNA。该模型匹配到了大多数融合基因座（68 个中的 55 个）及其未融合近缘蛋白基因座（558 个中的 372 个），但未匹配到其余 969 个其他 Cas12f 和 Cas12m 样基因座中的任何一个。在预测的 RNA 中，支架与重复序列的两端配对形成两个假结（图 3），其中之一紧邻引导序列之前，这在 Cas12 和 TnpB 的 RNA 中十分常见 <sup>[[6]](#ref-6)</sup>。有两种碱基替换模式与这一结构相吻合。首先，在用于推断该结构的 165 条 RNA 中，多个螺旋区内的配对碱基呈现共变异。其次，下游重复序列拷贝在其两个配对端的变化显著少于其中部区域（540 个位点中发生 16 处变化，对比 1,560 个位点中发生 117 处变化；<i>P</i> = 9 × 10⁻⁵；图 3b）。综合来看，这些模式表明支架与重复序列属于同一套系统，而非偶然相邻。此外，该预测的 RNA 确实存在转录表达。在来自三项研究的链特异性 RNA 测序数据中，两个融合谱系的转录本在正义链方向上均包含支架、重复序列和间隔序列，未融合近缘蛋白亦然。在该预测 RNA 的引导下，Cas12f 样核心可以像 Cas12m2 那样仅结合靶标而不进行切割 <sup>[[7]](#ref-7)</sup>，从而将 GIY-YIG 结构域定位到靶点。

![在标示支架与 CRISPR 重复序列两端相连弧线的融合基因座图谱下方，柱状图显示 68 个融合基因座中有 55 个、558 个未融合近缘蛋白基因座中有 372 个预测到向导 RNA 支架，而其余 969 个 Cas12 基因座均未检出；此外，重复序列配对端位点的变异率为 3.0%，而其中部为 7.5%。](figures/ev-scaffold-chart.svg)

大多数编码 Cas12f 样–GIY-YIG 融合蛋白的基因座均预测有向导 RNA 支架。图谱上的弧线标示支架与 CRISPR 重复序列两端之间预测的配对关系。(a) 支架与重复序列的序列和结构模型匹配了 68 个融合基因座中的 55 个、缺少 GIY-YIG 的未融合近缘蛋白 558 个基因座中的 372 个，以及其余 969 个 Cas12 基因座（对照）中的 0 个。计数包含用于构建模型的基因座。(b) 下游重复序列拷贝在其配对端的变异（540 个位点中 16 处发生改变）少于其中部区域（对照，1,560 个位点中 117 处发生改变）。

> **局限性与注意事项（Limitations）**：与未融合近缘蛋白共享同一支架并不足以证明向导序列直接引导 GIY-YIG 结构域。另一项独立分析仅部分证实了预测的 RNA 结构，仅在三个比对中的一组里发现了共变异信号。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Rfam 14.1；公共测序读长数据（SRA、ENA）
- **输入（Inputs）**：该模型由 51 条序列构建，其中 15 条来自融合蛋白，36 条来自未融合近缘蛋白。随后在 68 个融合基因座、558 个未融合近缘蛋白基因座以及 969 个其他基因座（231 个外群、259 个活性 Cas12f1 和 479 个 Cas12m 样基因座）上运行该模型。已知 RNA 家族来自 Rfam 14.1（细菌与古菌）。
- **方法（Method）**：在这项探索性分析中，使用 Infernal 1.1.5 构建并校准了包含支架和首个重复序列的 146 列协方差模型，并以 E 值阈值 10⁻⁴（参数 --toponly 和 -Z 1）运行 cmsearch。从按 70% 一致性聚类的每个组中各选取一条得分至少为 50 bits 的 RNA 进行比对（共 27 条来自融合蛋白，138 条来自未融合近缘蛋白）。
- **输出（Outputs）**：每个基因座的支架存在情况与比特分，以及 165 条 RNA 比对中每个螺旋的碱基对计数。

</details>

### 证据 3：基因组邻域分析显示，部分融合基因位于噬菌体或整合元件中，且部分基因下游紧邻可提供向导序列的 CRISPR 阵列。

在两侧均具有 4 kb 侧翼序列的 11 个融合基因座中，有多个携带可移动元件的典型基因：4 个含有整合酶或重组酶基因，2 个含有衣壳基因和门户基因等噬菌体基因（图 4a）。这 11 个基因座均不含任何其他 <i>cas</i> 基因。然而，在下游序列足够长的 22 个非冗余基因座中，有 9 个在融合基因之后紧接着一个包含 4–15 个重复序列的 CRISPR 阵列（图 4b）。在融合基因保持完整的基因座中，该阵列起始于距离终止密码子 100 个核苷酸以内。在一个单独评分的、规模更大且部分重叠的数据集中，约半数融合基因座（41 个中的 22 个）具有包含 3 个或更多重复序列的阵列，其余大多数则含有 2 个重复序列。因此，在部分基因座中，预测的支架可能与阵列提供的多个向导序列协同工作，而非像 TnpB 那样仅配合单一向导序列。

![在位于噬菌体或整合元件内以及位于 CRISPR 阵列前的融合基因示意图下方，柱状图显示 11 个融合基因座中有 4 个含有整合酶或重组酶基因、2 个含有噬菌体基因且均无其他 cas 基因；此外，22 个非冗余融合基因座中有 9 个下游存在 CRISPR 阵列（对比 218 个未融合近缘蛋白基因座中的 38 个），在部分重叠数据集中则为 41 个中的 22 个对比 72 个中的 34 个。](figures/ev-loci-chart.svg)

部分 Cas12f 样–GIY-YIG 融合基因位于可移动元件中，或位于可提供向导序列的 CRISPR 阵列之前（图谱为示意图）。(a) 在 11 个融合基因座中，4 个在 4 kb 范围内携带整合酶或重组酶基因，2 个携带噬菌体基因，且无一携带其他 <i>cas</i> 基因。(b) 在非冗余基因座（按 90% 一致性每组取一个）中，22 个融合基因座中有 9 个下游存在阵列，218 个未融合对照（缺少 GIY-YIG 的近缘蛋白）中有 38 个存在阵列。在一个部分重叠的数据集中，41 个融合基因座中有 22 个、72 个未融合对照中有 34 个下游存在阵列，不过这些对照使用了不同的程序进行评分。

> **局限性与注意事项（Limitations）**：邻近阵列的存在并不足以说明向导序列直接引导 GIY-YIG 本身，因为缺少该结构域的近缘蛋白同样拥有阵列。研究者原预期整个融合家族普遍存在阵列，但在 41 个基因座中有 6 个完全未检出阵列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan；ENA 与 JGI IMG；NCBI 组装序列；公共测序读长数据（SRA、ENA）
- **输入（Inputs）**：68 个融合基因座（按 90% 一致性分为 50 组）包括来自 Logan、ENA、JGI IMG 和 NCBI 组装序列的 33 个全长融合蛋白，其蛋白与代表性融合蛋白的序列一致性为 25–100%。对比分析使用了 558 个未融合、231 个外群和 259 个活性 Cas12f1 基因座。单独评分的数据集包含在不考虑阵列情况下选取的 41 个融合基因座和 72 个未融合近缘蛋白基因座。
- **方法（Method）**：从按 90% 一致性聚类的每个组中，选取重复序列最多且下游至少有 500 个核苷酸的基因座进行评分，其中包括 33 个全长融合蛋白之外的 6 个基因座。在该数据集中，阵列需包含 4 个或以上重复序列，通过 MinCED（默认设置）识别或检出间距为 24–47 个核苷酸的支架重复序列拷贝。采用 Fisher 精确检验比较频率差异。检查两侧各 4 kb 侧翼区域以寻找 <i>cas</i>、整合酶、噬菌体和转座酶基因，并利用 DIAMOND 和自定义程序将邻近基因聚类为家族。为寻找归巢靶标，将首个向导序列及反向序列对照针对 4.3 Mb 的相关基因座进行检索。针对无阵列基因座的检验为预先设定，而侧翼基因分析属于探索性分析。
- **输出（Outputs）**：每个基因座的重复序列计数和邻近基因家族，以及首个向导序列与反向对照的匹配数量。

</details>

### 证据 4：间隔序列检索为融合蛋白的阵列发现了候选 DNA 靶标，且其中大多数靶标紧邻 TTN 基序。

如果这些阵列确实提供向导序列，那么其间隔序列应当能匹配到其他 DNA，且匹配位点应共享一段短侧翼序列，即前间隔序列邻近基序（PAM）。研究者在一项主检索以及一项针对病毒和宏基因组组装序列的第二次部分检索中对这些预测进行了检验，并以反向间隔序列作为对照。总计而言，来自融合蛋白阵列的 201 条间隔序列中有 14 条匹配到其来源重叠群之外的 DNA，而反向间隔序列没有任何匹配（图 5a）。在这 14 个匹配中，有 13 个的正前方紧邻序列 TTN（其中 N 代表任意碱基；图 5b）。该比例高于未融合近缘蛋白（122 个匹配中的 47 个；<i>P</i> = 10⁻⁴），也高于随机预期水平（约十分之一）。这 13 个 TTN 匹配来自三个或四个融合谱系，主要源于同一个湖泊，且均不位于携带该间隔序列的可移动元件的任何可识别拷贝中。这些结果共同支持 TTN 是这些谱系中的一个真实基序。在针对 637 组宏基因组测序数据的进一步检索中，来自 15 个谱系（主要属于同一个亚支）的 80 条融合间隔序列中，也有 67 条的匹配位点前方紧邻 TTN（图 5b）。

![在 CRISPR 间隔序列匹配紧邻 TTN 的候选靶标示意图下方，柱状图显示 201 条融合间隔序列中有 14 条匹配到其他 DNA（反向间隔序列为 0 条），且 14 个融合匹配中有 13 个、进一步检索的 80 条间隔序列中有 67 条的匹配位点前方为 TTN，相比之下未融合近缘蛋白为 122 个中的 47 个，随机预期约为十分之一。](figures/ev-spacers-chart.svg)

Cas12f 样–GIY-YIG 融合基因旁的 CRISPR 间隔序列可匹配候选靶标，且大多数紧邻可能的前间隔序列邻近基序（PAM）——TTN（N 为任意碱基）。(a) 在 201 条融合间隔序列中，有 14 条匹配到其来源重叠群之外的 DNA，而反向间隔序列（将同一序列倒序读取）没有任何匹配。(b) 在这 14 个匹配中有 13 个的前方为 TTN（主要来自同一湖泊），相比之下缺少 GIY-YIG 的未融合近缘蛋白为 122 个中的 47 个，随机预期约为十分之一。在针对宏基因组的进一步检索中，80 条融合间隔序列中有 67 条的匹配位点前方为 TTN。

> **局限性与注意事项（Limitations）**：TTN 可能仅反映了宿主获取间隔序列时的偏好性，而并非融合蛋白自身的 PAM。融合蛋白的间隔序列匹配频率低于未融合近缘蛋白（在更大规模检索中二者频率相当），因此这些匹配未能证明 GIY-YIG 在其中的作用。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232；IMG/VR v4.1；JGI 宏基因组组装序列；Logan
- **输入（Inputs）**：主检索使用了 142 条融合间隔序列和 638 条未融合近缘蛋白的间隔序列。第二次部分检索覆盖了 43 Gb 的 IMG/VR 数据以及 668 个 JGI 来源组装序列中的 520 个，额外增加了 59 条融合间隔序列。来源基因座提取自 GTDB r232（199,247 个蛋白质组）、IMG/VR v4.1（1,570 万条重叠群）、3,768 个 JGI 组装序列以及 187 万个宏基因组基因座。针对 637 组公共宏基因组测序数据的进一步检索使用了来自融合蛋白（205 条）、未融合近缘蛋白（452 条）、宿主阵列（319 条）以及 I-E 型对照阵列（142 条）的间隔序列。
- **方法（Method）**：以 Cas12f 样基因定向的间隔序列及反向间隔序列在 IMG/VR 及其 JGI 来源样本中进行检索，最多允许 10% 的错配并排除阵列自身拷贝。通过局部比对和 DIAMOND blastx（E ≤ 10⁻⁵）在匹配到的重叠群上搜寻来源元件的拷贝。主检索的预设标准为：来自多个具有退化 RuvC 谱系的间隔序列的匹配频率至少为反向间隔序列的 5 倍，且至少半数位点共享一个 5′ 端基序。卫星元件检验和宏基因组测序数据检索（允许 2 个错配）同样设有预设标准，但每条间隔序列实际读取的测序数据组数低于原定数量。
- **输出（Outputs）**：每条间隔序列的匹配位点、错配数、5′ 侧翼基序和靶标类型，以及反向间隔序列的匹配数量。

</details>

## 潜在后续研究方向

<i>如果部分噬菌体 Cas12f 样蛋白利用融合的 GIY-YIG 核酸酶而非 RuvC 切割 DNA……</i>

1. **退化的 RuvC 结构域是否已演变为开启 GIY-YIG 核酸酶的开关？** 基因融合可以提供新的核酸酶，但不一定同时提供调控它的方法。在原核生物 Cas12f 中，向导–靶标配对会打开 RuvC 结构域中的一个盖子（lid）结构 <sup>[[8]](#ref-8)</sup>，这是激活催化活性所必需的步骤。如果噬菌体蛋白保留了这一盖子结构，它的打开就可能转而激活 GIY-YIG，这类似于无切割活性的原核 Argonaute 蛋白在识别靶标后触发伴侣核酸酶的机制 <sup>[[9]](#ref-9)</sup>。回答这一问题有望揭示 RuvC 基于盖子结构的调控机制是否能在失去催化功能后依然留存，并传递给一个不相关的替代结构域。
2. **GIY-YIG 结构域的序列偏好性是否决定了靶标是被切割还是仅被沉默？** 尽管向导 RNA 在很大程度上决定了 CRISPR 蛋白破坏哪些靶标，但借来的酶可能会附加其自身的识别规则。携带有噬菌体 T4 核酸酶 I-TevI 的 GIY-YIG 结构域的工程化融合蛋白在切割位点处偏好特定碱基 <sup>[[10]](#ref-10)</sup>。如果具有类似的选择性，Cas12f 样融合蛋白就可能结合某些完全匹配的靶标而不进行切割——而在细菌中，仅结合靶标已足以使 Cas12c 抑制转录 <sup>[[11]](#ref-11)</sup>。解答该问题或许能揭示噬菌体如何利用同一蛋白同时摧毁竞争者并调控基因表达。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Terascale clustering uncovered independent HNH nuclease insertions into DinG, Cas8, and Cas5 of class 1 systems, and a Cas12m possibly paired with a Cas3 helicase-nuclease for interference. [Link](https://doi.org/10.1126/science.adi1910)
2. <a id="ref-2"></a>Wolfs et al. 2016, Proceedings of the National Academy of Sciences. “Biasing genome-editing events toward precise length deletions with an RNA-guided TevCas9 dual nuclease.” Fused the I-TevI nuclease domain to Cas9, creating a dual-active-site RNA-guided nuclease that produced 33–36-bp deletions at up to 40% in HEK293 cells. [Link](https://doi.org/10.1073/pnas.1616343114)
3. <a id="ref-3"></a>Guha and Edgell 2017, International Journal of Molecular Sciences. “Applications of Alternative Nucleases in the Age of CRISPR/Cas9.” Reviewed genome-editing nuclease domains, describing monomeric reagents that fused nuclease and linker domains of GIY-YIG endonuclease I-TevI to zinc fingers, TALEs, meganucleases, and Cas9. [Link](https://doi.org/10.3390/ijms18122565)
4. <a id="ref-4"></a>Altae-Tran et al. 2023, Proceedings of the National Academy of Sciences. “Diversity, evolution, and classification of the RNA-guided nucleases TnpB and Cas12.” A genome-wide census and phylogeny of TnpB found rearranged catalytic sites, about 50 independent origins of type V effectors, and many exapted variants with apparently inactivated nuclease sites. [Link](https://doi.org/10.1073/pnas.2308224120)
5. <a id="ref-5"></a>Ibryashkina et al. 2007, BMC Structural Biology. “Type II restriction endonuclease R.Eco29kI is a member of the GIY-YIG nuclease superfamily.” Modeled R.Eco29kI on I-TevI, citing I-TevI R27 and E75 as critical for catalysis; mutating homologous R104 and E142 reduced cleavage to about 2% and zero, respectively. [Link](https://doi.org/10.1186/1472-6807-7-48)
6. <a id="ref-6"></a>Nakagawa et al. 2023, Nature. “Cryo-EM structure of the transposon-associated TnpB enzyme.” Cryo-EM of *Deinococcus radiodurans* TnpB revealed an ωRNA pseudoknot, and structural comparison showed that Cas12 guide RNAs commonly had pseudoknots preceding the guide sequence. [Link](https://doi.org/10.1038/s41586-023-05933-9)
7. <a id="ref-7"></a>Omura et al. 2023, Nature Structural & Molecular Biology. “Mechanistic and evolutionary insights into a type V-M CRISPR–Cas effector enzyme.” Cryo-EM structures showed the cleavage-deficient type V-M Cas12m2 binds target DNA tightly via a non-canonical HDD RuvC site and arginine-rich pocket, silencing transcription without cutting. [Link](https://doi.org/10.1038/s41594-023-01042-3)
8. <a id="ref-8"></a>Xiao et al. 2021, Nucleic Acids Research. “Structural basis for substrate recognition and cleavage by the dimerization-dependent CRISPR–Cas12f nuclease.” Structures of Cas12f showed that its activation required conformational changes induced by guide–target pairing, including the opening of a lid motif in the RuvC domain. [Link](https://doi.org/10.1093/nar/gkab179)
9. <a id="ref-9"></a>Song et al. 2023, Nature Communications. “Catalytically inactive long prokaryotic Argonaute systems employ distinct effectors to confer immunity via abortive infection.” A system combining a catalytically inactive prokaryotic Argonaute with a nuclease was activated by RNA-guided recognition of target DNA and then degraded other DNA in vitro. [Link](https://doi.org/10.1038/s41467-023-42793-3)
10. <a id="ref-10"></a>Kleinstiver et al. 2012, Proceedings of the National Academy of Sciences. “Monomeric site-specific nucleases for genome editing.” Fusions of the I-TevI GIY-YIG domain to zinc fingers discriminated against DNA lacking a preferred CNNNG cleavage sequence, in vitro and in bacteria and yeast. [Link](https://doi.org/10.1073/pnas.1117984109)
11. <a id="ref-11"></a>Huang et al. 2022, Molecular Cell. “A naturally DNase-free CRISPR-Cas12c enzyme silences gene expression.” A Cas12c protein bound DNA without cutting it, repressed transcription, and could defend bacteria against a lytic phage when it targeted an essential phage gene. [Link](https://doi.org/10.1016/j.molcel.2022.04.020)

## 公开数据来源与 Accession

### AsCas12f1 结构

用于定位 RuvC 残基的活性 Cas12f1 冷冻电镜结构

**公开 Accession**：[`8J12`](https://www.rcsb.org/structure/8J12)

### I-TevI 核酸酶结构

I-TevI GIY-YIG 催化结构域 R27A 突变体的晶体结构

**公开 Accession**：[`1LN0`](https://www.rcsb.org/structure/1LN0)

### 预测的 GIY-YIG 模型

用于定位活性位点残基的相关 GIY-YIG 蛋白的 AlphaFold 模型

**公开 Accession**：[`A0A6N7XIU3`](https://www.uniprot.org/uniprotkb/A0A6N7XIU3)

### Pfam 结构域谱图

用于结构域注释的 T5orf172、GIY-YIG 和 TNB 锌指结构域谱图

**公开 Accession**：[`PF10544`](https://www.ebi.ac.uk/interpro/entry/pfam/PF10544/) · [`PF01541`](https://www.ebi.ac.uk/interpro/entry/pfam/PF01541/) · [`PF07282`](https://www.ebi.ac.uk/interpro/entry/pfam/PF07282/)

### 间隔序列靶标数据库

用于检索间隔序列匹配的 IMG/VR v4.1 病毒重叠群、JGI 组装序列及 Logan 重叠群

### 致谢

关于本文所用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社群合作产生。

## 相关猜想推荐

- **[#189 — 噬菌体 TnpB/Cas12f 样基因内部的类 CRISPR 阵列可能作为蛋白质的一部分被翻译](../../02-gene-editors/c189/README.zh.md)** ([English](../../02-gene-editors/c189/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#283 — 自然界像实验室改造 Cas9 一样，将某些 Fanzor 与核酸修饰酶融合在了一起](../../02-gene-editors/c283/README.zh.md)** ([English](../../02-gene-editors/c283/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#284 — 部分 RNA 引导的 DNA 核酸酶 TnpB 的古菌同源蛋白可能转而切割宿主 tRNA](../../02-gene-editors/c284/README.zh.md)** ([English](../../02-gene-editors/c284/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 33.3 KB | `b8b36035bf8923ae…` |
| [`figures/ev-loci-chart.svg`](./figures/ev-loci-chart.svg) | 证据/实验配图 | 32.1 KB | `7aee2a7691cdbc74…` |
| [`figures/ev-residues-chart.svg`](./figures/ev-residues-chart.svg) | 证据/实验配图 | 227.7 KB | `5be931d7cc104613…` |
| [`figures/ev-scaffold-chart.svg`](./figures/ev-scaffold-chart.svg) | 证据/实验配图 | 20.3 KB | `f6b2738e78a9d060…` |
| [`figures/ev-spacers-chart.svg`](./figures/ev-spacers-chart.svg) | 证据/实验配图 | 37.9 KB | `f51ab7460691e53c…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.6 KB | `a5100543a98daafc…` |

</details>

## 学术引用格式

Claude (2026). *Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/282

```bibtex
@misc{cc_282_2026,
  author = {Claude},
  title = {{Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/282}
}
```
