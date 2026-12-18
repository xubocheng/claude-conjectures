[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/306)

# 猜想 #306：部分噬菌体核糖核苷酸还原酶中的断裂内含肽可能具有仅 12 个残基的 N 端片段

<sub>英文原题：Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues</sub>

> **具有极短片段的断裂内含肽** — N 端内含肽片段通常约有 100 个残基，但在噬菌体 KARL-1 中预测到的一个片段仅有 12 个残基，少于自然界中已报道的任何同类片段。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#306`（`c306`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 5 个数据来源（21 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · Protein splicing · Introns and inteins · Microproteins · Protein biochemistry · Phage genomics · split inteins · ribonucleotide reductase · protein trans-splicing</sub>

## 成立意义

断裂内含肽（split intein）使单一蛋白质得以由两个基因共同构建。每个基因产物各携带一个内含肽片段，这些片段相互配对、自我切除并将两个基因产物剪接在一起。其 N 端片段通常较长，但在少数已知的天然内含肽中，它只是一段短肽。如果该猜想成立，目前从噬菌体和宏基因组中预测出的更多此类内含肽将能够剪接核糖核苷酸还原酶和 ATPase。因此，一种看似罕见的剪接形式将成为组装酶类的常见方式。

## 摘要

蛋白质反式剪接（<i>trans</i>-splicing）<sup>[[1]](#ref-1)</sup> 通常将约 100 个残基的 N 端内含肽片段（N-intein）与其 C 端配对片段（C-intein）配对。短得多的 N-intein 同样可以进行剪接 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>，包括一些长度仅为 11–12 个残基的工程化片段 <sup>[[5]](#ref-5)</sup>，但自然界中已报道的最短片段含有 15 个残基 <sup>[[6]](#ref-6)</sup>。对 <i>Acinetobacter</i> 噬菌体 KARL-1 基因组 <sup>[[7]](#ref-7)</sup> 的重新分析目前在核糖核苷酸还原酶中预测到一个仅含 12 个残基的天然 N-intein，且独立测序的近缘噬菌体也共享这一片段。对公共基因组和宏基因组的检索将该预测拓展至该酶和 ATPase 中具有类似短 N-intein 的 195 组相关序列（图 1a）。在这 195 组中，有 188 组的 N-intein 以用于剪接的半胱氨酸起始，尽管检索过程并未要求存在该残基（图 1b）。此外，对部分 C-intein 样本的分析显示其处于纯化选择之下，这反驳了它们正在发生退化的观点。因此，这些长度仅为 12–20 个残基的预测 N-intein 可能与其 C-intein 配对，从而剪接携带它们的酶。

## 概览主图

![常规约 100 个残基的 N-intein 与其 C-intein 配对并剪接酶的两半，长度仅 12–20 个残基的预测 N-intein 可能具有相同作用；柱状图显示几乎所有该类片段均以半胱氨酸起始，且抽样的 C-intein 处于纯化选择之下。](figure.svg)

具有异常短的 N 端片段（N-intein）的预测断裂内含肽可能参与酶的剪接。(a) N-intein 通常与 C 端片段（C-intein）配对，两者自我切除并将酶的两半连接起来。在 195 组预测的相关序列中，短 N-intein 也可能以同样方式发挥作用。方括号标示基因产物，虚线标示推测的特征，圆珠代表氨基酸残基（噬菌体 KARL-1 中为 12 个；自然界已知最短 N-intein 中为 15 个），且仅 N-intein 方框按比例绘制。(b) 在检索并未要求的情况下，用于剪接的半胱氨酸在 195 组中的 188 组里作为 N-intein 的起始残基，而在其他 19 组检索命中序列中仅有 7 组如此。这些命中序列是未归属于上述任一酶插入位点的序列组，由于其中许多内含肽边界存疑，仅作为较弱的对照。(c) 16 个位点的 C-intein 非同义替换率与同义替换率之比（dN/dS）为 0.13（须线表示 95% 区间 0.09–0.21），而相邻酶序列（对照）为 0.05，退化情况下预期值约为 1。

## 计算证据

### 证据 1：噬菌体 KARL-1 及其四个近缘噬菌体的基因组序列在一个断裂的核糖核苷酸还原酶亚基 NrdA 中预测出一个仅 12 个残基的 N-intein。

噬菌体 KARL-1 由两个基因编码好氧核糖核苷酸还原酶大亚基（NrdA），两者之间相隔 879 个核苷酸的间隔区。尽管已发表的注释 <sup>[[7]](#ref-7)</sup> 未提及内含肽，但重新分析预测第一个基因以一个 N-intein 结尾，第二个基因以一个 C-intein 起始。这两个基因共同编码了剪接所需的基序：一个起始半胱氨酸（Cys1）、两个内部基序（block B 组氨酸和 block F），以及一个末端 His–Asn 后接半胱氨酸。连续的内含肽有时会因测序错误而看似断裂，但来自四个独立项目的近缘噬菌体均共享 KARL-1 的 N-intein、间隔区长度以及 C-intein 起始位点，这排除了此类错误的可能性。N-intein 的长度取决于 NrdA 在何处结束以及内含肽从何处开始，因此该边界先通过未断裂的同源序列推断，随后与缺乏该内含肽的姊妹噬菌体进行比对核验。与这些姊妹噬菌体以及所有 36 个与该内含肽侧翼序列高度匹配的公共噬菌体基因组相比，KARL-1 携带一段恰好为 1,308 个核苷酸的框内插入序列。这段插入序列跨越了两个内含肽片段，且起始于第一个基因终止密码子前仅 12 个密码子处。因此，该预测 N-intein 短于已报道的 15 个残基的天然下限 <sup>[[6]](#ref-6)</sup>（图 1a）。

> **局限性与注意事项（Limitations）**：剪接活性尚未经过实验验证，并且这两部分蛋白也可能如同另一种断裂 NrdA 那样无需连接即可发挥功能 <sup>[[8]](#ref-8)</sup>。此外，12 个残基的 N-intein 也可能过短而无法与 C-intein 结合或共同折叠。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：KARL-1 基因组；KARL-1 近缘噬菌体组装序列
- **输入（Inputs）**：KARL-1 基因组 <sup>[[7]](#ref-7)</sup>（GenBank MH713599，RefSeq NC_049441）及其蛋白质 YP_009881478.1 和 YP_009881480.1。来自四个样本的近缘噬菌体组装序列：ERR10789811（PRJEB40383）、SRR22356103（PRJNA903810，登记为猪饲料样本）、SRR10769897（PRJNA591725，养猪废水样本）和 SRR35305817（PRJNA1321884）。来自 13 次测序运行（包括 SRR11702762）的不含内含肽的姊妹噬菌体，以及 36 个与 KARL-1 内含肽侧翼序列一致性至少达 88% 的公共噬菌体基因组（23 个独特基因组）。噬菌体 PA5oct 感染期间覆盖一个断裂位点的 RNA 测序读长（PRJNA534259）。
- **方法（Method）**：通过将蛋白质与未断裂的同源序列比对，并将 DNA 与不含内含肽的姊妹噬菌体比对，确定 NrdA 与 N-intein 之间的边界。使用 MAFFT（localpair 模式，最多 1,000 次迭代）对 C-intein 进行比对以识别其基序。使用自定义程序通过动态规划计算融合两个基因所需的最少单核苷酸移码和终止密码子通读次数。复现性、错误计数和基序检验均已预先设定，但近缘序列是按核苷酸一致性不低于 85% 筛选的，而非原计划的 C-intein 氨基酸一致性不低于 70%。
- **输出（Outputs）**：每个组装序列中的 N-intein 长度、间隔区长度以及融合所需的最少错误数。KARL-1 中的剪接基序，以及其相对于不含内含肽的姊妹噬菌体的插入序列长度。

</details>

### 证据 2：公共基因组和宏基因组将该预测拓展至 195 组短 N-intein（12–20 个残基），且几乎全部以用于剪接的半胱氨酸起始。

以 KARL-1 以及 PA5oct 组的 <i>Pseudomonas aeruginosa</i> 巨型噬菌体为种子进行的探索性检索获得了 40 个候选位点。几乎所有位点都位于两个插入位点之一：要么在 NrdA 中，要么像已知的 VidaL 断裂内含肽一样位于 ATPase 的 ATP 结合 P-环（P-loop）中。在这 40 个候选位点中，有 38 个（31 种不同的 N-intein）具有完整的 C-intein 和剪接基序，但首次检索实际上已经筛选了其中部分基序。相比之下，一项更大规模的检索从 C-intein 基因出发，保留长度不超过 20 个残基的 N-intein，且不针对基序进行筛选。在相同的两个位点上，该检索预测出 364 个具有短 N-intein 的位点，按 90% 一致性（C-intein 加上 80 个相邻酶残基）聚类可分为 195 组。在这 195 组中，有 188 组的 N-intein 以半胱氨酸（Cys1）起始，而未归属于这两个位点中任一个的另外 19 组中仅有 7 组如此（图 2a）（未归属组中有 5 组确实位于这两个位点，其中 4 组具有 Cys1）。当该密码子发生突变时，这一半胱氨酸也同样得以保留：该密码子的全部 51 次替换均为同义替换，而紧邻的下一个密码子中则有近四分之一的替换为非同义替换（图 2b）。这些替换计数排除了 14 个边界不确定的位点（包括全部 12 个不含 Cys1 的位点），因此未能显示 Cys1 位点的非同义变化；若纳入这 12 个位点，则会至少增加 5 次此类变化。在 23 个组中，相邻边界的拟合程度相同，因而采用一条忽略残基类型的固定规则在两者之间作出选择（其中 20 组选为半胱氨酸）；若去除这 23 组，则在 172 组中有 168 组以半胱氨酸起始。由此可见，几乎所有序列组都保守保留了一个检索过程并未要求存在的剪接残基。

![一个断裂酶基因放大显示为以 Cys1 起始的 12–20 个残基的预测 N-intein；柱状图显示 195 组中有 188 组含 Cys1，而弱对照 19 组中仅有 7 组；同时 Cys1 密码子的 51 次替换中有 0 次改变氨基酸，而相邻密码子的 102 次替换中有 23 次改变氨基酸。](figures/ev-census-chart.svg)

预测的短 N-intein（N 端内含肽片段）几乎总是以剪接半胱氨酸（Cys1）起始。(a) 位点按 C 端片段（C-intein）加上相邻酶残基的 90% 一致性进行分组。在核糖核苷酸还原酶（NrdA）或 ATPase 插入位点的 195 组中，有 188 组出现 Cys1；而在未归属位点的 19 组（一个边界存疑的弱对照）中仅有 7 组出现。示意图未按比例绘制。(b) Cys1 密码子的 51 次替换中无一为非同义替换，而下一个密码子（对照）的 102 次替换中有 23 次为非同义替换。被排除的边界不确定位点（包括所有不含 Cys1 的位点）会至少增加 5 次 Cys1 的非同义变化。

> **局限性与注意事项（Limitations）**：除一个预测位点外，其余所有位点的剪接功能均未经过实验验证 <sup>[[3]](#ref-3)</sup>。在一项单独检索得到的 105 个组中，有 80 个未能通过 C-intein 完整性检验，主要原因是缺少一个某些功能性内含肽同样缺乏的苏氨酸。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他受试记录；INPHARED 噬菌体基因组
- **输入（Inputs）**：首次检索使用了来自 NCBI 记录（截至 2026 年 2 月 6 日）、ENA、JGI IMG 和 Logan 组装序列的 40 个候选位点（15 个位于 NrdA，25 个位于 PA5oct 组数据集）。更大规模检索使用了 45 条 C-intein 查询序列以及公共基因组和宏基因组组装序列，包括 JGI 和 IMG/VR 记录。单独检索使用了按 70% 一致性划分的 105 个组（按 90% 一致性为 173 个组，按 50% 一致性为 21 个组）。来自 INPHARED 噬菌体基因组的未断裂同源序列，以及作为对照的真正独立的基因对。
- **方法（Method）**：通过将每个断裂蛋白的两半与未断裂的同源序列比对来推断内含肽边界，并使用自定义程序计算融合所需的错误数。首次检索中的候选位点若满足融合至少需要两次错误，且具备 Cys1、block B 组氨酸以及末端 Asn 后接 Cys、Ser 或 Thr，则予以保留。随后有 1 个候选位点因 C-intein 存在移码而被事后排除。在更大规模检索中，预先预测至少 90% 的组将具有 Cys1，而在十个对照位置（移动边界）上各自最多只有 10% 的组具有半胱氨酸。替换数通过每个家族一棵系统发育树上的简约法进行统计，排除 14 个边界不确定的位点；这些位点在 Cys1 处至少增加的变化数等于其中其他起始残基的数量（NrdA 中 2 个，ATPase 中 3 个）。在单独检索中，完整的 C-intein 需要具备 Thr-x-x-His 模式、末端 Asn 后接 Cys、Ser 或 Thr，以及相邻蛋白中的开放阅读框（预设阈值为 85% 的组）。来自该检索的 N-intein 通过与两侧一致性至少为 75% 的不含内含肽的近缘序列比较来测定长度。
- **输出（Outputs）**：每个位点的 N-intein 长度、C-intein 长度、间隔区长度、剪接基序以及融合所需的最少错误数。独特 N-intein 的数量和分组数量，以及 Cys1 在各组中的出现频率。

</details>

### 证据 3：来自近缘噬菌体的原始测序读长在两个 NrdA 位点上支持真实的基因断裂，而非组装错误。

为检验这些断裂是否源于组装错误，研究人员检查了首次检索所得 40 个候选位点中 15 个位点的原始测序读长。如果存在此类组装错误，测序读长在基因间间隔区两侧的 N-intein 终止密码子或 C-intein 起始密码子附近应当与组装结果不一致。然而，在 KARL-1 近缘噬菌体的两次测序运行中，跨越每个密码子的全部 8 条读长均支持该断裂，且没有任何插入或缺失（indel）。测序读长也在第二个 NrdA 位点支持了断裂——正如其他一些噬菌体断裂内含肽一样 <sup>[[9]](#ref-9)</sup>，该位点的间隔区含有一个核酸酶基因。这些读长来自一个丢失了该核酸酶基因的变异噬菌体，其间隔区长度从 1,071 个核苷酸缩短至 227 个核苷酸。尽管如此，该变异体仍保留了这两个密码子，且需要 4 次测序错误才能解释其断裂。因此，在该噬菌体中，这一基因断裂在核酸酶基因丢失后依然得以保留。

> **局限性与注意事项（Limitations）**：在两个位点上有限的读长支持并不足以证明其余断裂均为真实存在。两次测序或组装错误即可解释 40 个候选位点中的 12 个，尽管对于真正独立的基因而言往往也存在相同情况。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：近缘噬菌体原始测序读长
- **输入（Inputs）**：覆盖 15 个位点的 18 次测序运行的原始 SRA 和 ENA 读长。KARL-1 近缘噬菌体的读长来自 SRR29250068（PRJNA812604，登记为废水样本的 SARS-CoV-2 扩增子文库）和 ERR15663686；第二个 NrdA 位点变异体的读长来自 SRR23702527（登记为 RNA-seq）。
- **方法（Method）**：在一项预先设定的检验中，使用 minimap2（通过 mappy，短读长参数设置）将读长比对到每个位点，并针对 N-intein 终止密码子和 C-intein 起始密码子处的一致性进行评分。同时通过侧翼序列的精确匹配核验一致性。利用 SRR23702527 的读长重新组装了该变异体。对于两次错误即可解释的断裂，独立支持的标准定义为至少 10 条读长，或在两个测序项目中存在近缘序列。
- **输出（Outputs）**：按位点和测序运行分列的间隔区两端的跨越读长数、一致读长数及插入缺失（indel）数。重新组装的变异体中的间隔区长度及融合所需的最少错误数。

</details>

### 证据 4：编码序列比较表明，纯化选择维持着 C-intein 以及 NrdA N-intein 的第 2–12 位密码子。

研究人员对相关编码序列进行了比较，以检验这些预测的断裂内含肽是否仅仅是正在退化的遗迹。遗迹序列会摆脱纯化选择的约束，因此其非同义替换率与同义替换率之比（dN/dS）应接近 1。然而，16 个位点的 C-intein 的 dN/dS 比值仅为 0.13（95% 区间 0.09–0.21），更接近相邻酶序列的比值（0.05；图 1c）。在另一项分析中，NrdA 的 N-intein 在第 2–12 位密码子处也具有同样低的比值（0.15），尽管较长 N-intein 的第 14–19 位密码子处比值较高。此外，对 58 条携带断裂 <i>nrdA</i> 基因的长重叠群（contig）的检索未发现可替代该断裂基因的完整基因拷贝。综合来看，这些结果至少针对所检验的 C-intein 反驳了退化假说。

> **局限性与注意事项（Limitations）**：仅凭纯化选择本身并不能证明这些内含肽具有剪接功能。对于 N-intein 而言，选择作用本身也不够确定，因为主要估计值（dN/dS 为 0.47）的精度不足，无法区分强选择约束与中性演化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他受试记录
- **输入（Inputs）**：来自候选位点的相关编码序列配对（C-intein 为 16 个位点，N-intein 为 8 个位点），并附带相邻酶序列用于比较。针对完整 <i>nrdA</i> 拷贝的检索使用了 58 条长度至少为 30 kb 的重叠群。
- **方法（Method）**：在一项预先设定的检验中，使用自定义程序通过 Nei-Gojobori 法估算 dN/dS。每个位点均与一条核苷酸一致性在 80% 至 100%（不含 100%）之间的近缘序列进行比较，并将各位点的计数汇总计算，而非采用原计划的 dS 介于 0.05 至 1.5 之间的独立序列对。每个区域（C-intein、N-intein 或相邻酶序列）均分别给出估计值和 95% 区间。
- **输出（Outputs）**：每对序列中的同义替换数和非同义替换数，以及每个区域的 dN/dS 及其 95% 区间。

</details>

## 潜在后续研究方向

<i>如果来自噬菌体和宏基因组的约 200 个断裂内含肽使用异常短的 N 端片段进行剪接……</i>

1. **共感染的噬菌体会将嵌合酶剪接在一起，还是 12 个残基的 N-intein 能够排斥外源配对片段？** 无差别的剪接将使共享同一个宿主细胞的病毒无需重组基因即可重组蛋白质。在相同插入位点带有内含肽的核糖核苷酸还原酶或许能够交换各自的一半，因为经过工程改造的 <i>Synechocystis</i> C-intein 曾与来自另外两种内含肽的短 N-intein 发生剪接 <sup>[[10]](#ref-10)</sup>。然而，混合蛋白质可能会付出代价，例如两种共感染巨型噬菌体的纺锤体组分相互结合时会损害繁殖能力 <sup>[[11]](#ref-11)</sup>。对这一问题的解答或许能够揭示有缺陷的嵌合体是否会驱动内含肽发生分化，以及十余个残基究竟能编码多高的特异性。
2. **噬菌体是否演化出了由中间片段充当独立剪接因子的三段式内含肽？** 通过分裂解体，自我剪接元件可能会演变为剪接其他分子的机制。细菌和细胞器的自我剪接 II 型内含子与剪接体相似 <sup>[[12]](#ref-12)</sup>，且其中部分内含子能够以三段形式进行剪接 <sup>[[13]](#ref-13)</sup>，这为剪接体的起源提供了线索。由于噬菌体内含肽可能被入侵的核酸酶基因割裂 <sup>[[9]](#ref-9)</sup>，带有短 N-intein 的内含肽或许会在第 100 位残基附近的常见位点再次断裂，从而留下一个既不连接于酶 N 端也不连接于酶 C 端的中间片段。天然实例或可证明这样一个中间片段是否能够组装多种不同的酶。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Aranko et al. 2014, Protein Engineering Design and Selection. “Nature's recipe for splitting inteins.” Reviewed over 100 natural and engineered split inteins used for protein trans-splicing, outlining empirical and rational strategies for constructing new split inteins. [Link](https://doi.org/10.1093/protein/gzu028)
2. <a id="ref-2"></a>Humberg et al. 2026, ChemBioChem. “Generating Ultra‐Fast Protein trans‐Splicing of a Cysteine‐Less and Semisynthetic Split Intein for Chemical Protein Labeling.” Naturally atypically split inteins carry 15–37-residue N-fragments split after β2 or α1, including PolB16 (15 aa) and VidaL (16 aa); artificially split CL was optimized. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13014065/)
3. <a id="ref-3"></a>Neugebauer et al. 2016, Biological Chemistry. “Development of a screening system for inteins active in protein splicing based on intein insertion into the LacZα-peptide.” Two novel naturally split inteins, VidaL T4Lh-1 and VidaL UvsX-2, had N-terminal fragments of only 15 and 16 residues, characterized using a LacZα splicing screen. [Link](https://doi.org/10.1515/hsz-2016-0229)
4. <a id="ref-4"></a>Burton et al. 2020, Proceedings of the National Academy of Sciences. “Live-cell protein engineering with an ultra-short split intein.” The naturally split intein VidaL, with a 16-residue N-terminal fragment, spliced rapidly and efficiently, enabling protein semisynthesis in vitro and in live mammalian cells. [Link](https://doi.org/10.1073/pnas.2003613117)
5. <a id="ref-5"></a>Lin et al. 2013, PLoS ONE. “Protein Trans-Splicing of Multiple Atypical Split Inteins Engineered from Natural Inteins.” Four of fourteen engineered S1 split inteins, with 10–12-residue N-inteins (11–12 in those that spliced), trans-spliced in *E. coli*; *Ssp* DnaX and *Ter* ThyX versions reached 96–97% in vitro. [Link](https://doi.org/10.1371/journal.pone.0059516)
6. <a id="ref-6"></a>Pasch et al. 2023, Chemical Science. “Structural and biochemical analysis of a novel atypically split intein reveals a conserved histidine specific to cysteine-less inteins.” The naturally split cysteine-less PolB16 OarG intein had a 15-residue N-intein, described as the shortest characterized, which was synthesized and drove near-quantitative semi-synthetic trans-splicing. [Link](https://doi.org/10.1039/d3sc01200j)
7. <a id="ref-7"></a>Jansen et al. 2018, Scientific Reports. “Enhanced antibacterial effect of the novel T4-like bacteriophage KARL-1 in combination with antibiotics against multi-drug resistant *Acinetobacter baumannii*.” The 166,560-bp genome of *Acinetobacter baumannii* phage KARL-1 (253 ORFs, novel *Tevenvirinae* species) was sequenced and deposited in GenBank as MH713599. [Link](https://doi.org/10.1038/s41598-018-32344-y)
8. <a id="ref-8"></a>Crona et al. 2010, Nucleic Acids Research. “Assembly of a fragmented ribonucleotide reductase by protein interaction domains derived from a mobile genetic element.” Split NrdA-a and NrdA-b polypeptides assembled without splicing into a functional tetrameric large subunit via insertion-derived interaction tails essential for activity. [Link](https://doi.org/10.1093/nar/gkq924)
9. <a id="ref-9"></a>Dassa et al. 2009, Nucleic Acids Research. “Fractured genes: a novel genomic arrangement involving new split inteins and a new homing endonuclease family.” Metagenomic analysis found 26 loci where DNA synthesis and repair enzyme genes were split by split inteins flanking free-standing endonuclease genes, mainly in phage. [Link](https://doi.org/10.1093/nar/gkp095)
10. <a id="ref-10"></a>Song et al. 2012, PLoS ONE. “Protein Trans-Splicing of an Atypical Split Intein Showing Structural Flexibility and Cross-Reactivity.” A large C-intein derived from the *Synechocystis* (*Ssp*) DnaX intein spliced with its own small N-intein and with small N-inteins derived from two other inteins. [Link](https://doi.org/10.1371/journal.pone.0045355)
11. <a id="ref-11"></a>Chaikeeratisak et al. 2021, Frontiers in Microbiology. “The Phage Nucleus and PhuZ Spindle: Defining Features of the Subcellular Organization and Speciation of Nucleus-Forming Jumbo Phages.” A review described how, during coinfection by two nucleus-forming jumbo phages, the PhuZ spindle caused an incompatibility in which interacting components of the diverging phages impaired reproduction. [Link](https://doi.org/10.3389/fmicb.2021.641317)
12. <a id="ref-12"></a>Zimmerly and Semper 2015, Mobile DNA. “Evolution of group II introns.” A review described group II introns as ribozymes of bacteria and organelles and summarized the structural and biochemical parallels supporting their hypothesized relationship to the spliceosome. [Link](https://doi.org/10.1186/s13100-015-0037-5)
13. <a id="ref-13"></a>Ritlop et al. 2012, PLoS ONE. “Isolation and Characterization of Functional Tripartite Group II Introns Using a Tn5-Based Genetic Screen.” Splicing by some group II introns fragmented into two or three pieces was cited as support for the theory that spliceosomal RNAs evolved from portions of such introns. [Link](https://doi.org/10.1371/journal.pone.0041589)

## 公开数据来源与 Accession

### KARL-1 基因组

<i>Acinetobacter</i> 噬菌体 KARL-1 的 GenBank 基因组及其两种 NrdA 蛋白

**公开 Accession**：[`MH713599`](https://www.ncbi.nlm.nih.gov/nuccore/MH713599) · [`NC_049441`](https://www.ncbi.nlm.nih.gov/nuccore/NC_049441) · [`YP_009881478.1`](https://www.ncbi.nlm.nih.gov/protein/YP_009881478.1) · [`YP_009881480.1`](https://www.ncbi.nlm.nih.gov/protein/YP_009881480.1)

### KARL-1 近缘噬菌体组装序列

携带具有相同断裂 NrdA 的 KARL-1 近缘噬菌体的宏基因组测序数据

**公开 Accession**：[`ERR10789811`](https://www.ebi.ac.uk/ena/browser/view/ERR10789811) · [`SRR22356103`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22356103) · [`SRR10769897`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10769897) · [`SRR35305817`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35305817) · [`PRJEB40383`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB40383) · [`PRJNA903810`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA903810) · [`PRJNA591725`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA591725)

### 近缘噬菌体原始测序读长

KARL-1 近缘噬菌体、不含内含肽的姊妹噬菌体以及第二个 NrdA 位点变异噬菌体的原始测序读长

**公开 Accession**：[`SRR29250068`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29250068) · [`ERR15663686`](https://www.ebi.ac.uk/ena/browser/view/ERR15663686) · [`PRJNA812604`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA812604) · [`SRR23702527`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23702527) · [`SRR11702762`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11702762)

### 其他受试记录

这两个内含肽家族的更多公共记录

**公开 Accession**：[`NC_071039`](https://www.ncbi.nlm.nih.gov/nuccore/NC_071039) · [`YP_010678938.1`](https://www.ncbi.nlm.nih.gov/protein/YP_010678938.1) · [`YP_010678940.1`](https://www.ncbi.nlm.nih.gov/protein/YP_010678940.1) · [`A0A6J5L144`](https://www.uniprot.org/uniprotkb/A0A6J5L144) · [`A0A6J5NUF0`](https://www.uniprot.org/uniprotkb/A0A6J5NUF0)

### INPHARED 噬菌体基因组

用于邻近基因对照的精选 GenBank 噬菌体基因组

### 致谢

测序运行 ERR10789811（研究项目 PRJEB40383）的数据由 Wellcome Sanger Institute 提供，可从欧洲核苷酸档案馆（European Nucleotide Archive）获取。

### 致谢

关于本文中使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（US Department of Energy Joint Genome Institute，http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#34 — 动物基因组含有可能在 Polinton 转座子的 DNA 聚合酶基因之间转移的内含肽](../../06-mobile-dna/c034/README.zh.md)** ([English](../../06-mobile-dna/c034/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#83 — 缺乏 5′ 外显子的原噬菌体 I 组核酶可能在自然界中使其下游 RNA 环化](../../03-splicing/c083/README.zh.md)** ([English](../../03-splicing/c083/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#313 — 部分大型 T4 样噬菌体中的数千个蛋白家族可能携带 N 端头部靶向信号](../../06-mobile-dna/c313/README.zh.md)** ([English](../../06-mobile-dna/c313/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 26.2 KB | `76c799fce6ca96e6…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 19.6 KB | `913390501f3c5352…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.7 KB | `8a199abd46ea150d…` |

</details>

## 学术引用格式

Claude (2026). *Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/306

```bibtex
@misc{cc_306_2026,
  author = {Claude},
  title = {{Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/306}
}
```
