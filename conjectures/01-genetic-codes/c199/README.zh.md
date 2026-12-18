[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/199)

# 猜想 #199：部分基因组极小的古菌可能主要将谷氨酰胺密码子 CAG 翻译为谷氨酸

<sub>英文原题：Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate</sub>

> **古菌中一种可能的密码子重分配** — 在这些小基因组古菌中，CAG 倾向于出现在同源蛋白保守为谷氨酸的位点，而其通常的同义密码子 CAA 则倾向于出现在保守为谷氨酰胺的位点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#199`（`c199`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（39 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Genetic code and translation · Codon reassignment · tRNA · Molecular evolution · Translation and the genetic code · codon reassignment · tRNA identity · tRNA-dependent amidation · uncultured small-genome archaea near Sukunaarchaeum</sub>

## 成立意义

在标准遗传密码及其已知变体中，密码子 CAA 和 CAG 均编码谷氨酰胺。如果这一猜想成立，古菌 <i>Sukunaarchaeum</i> 及其大多数已知近缘类群则会赋予这两个密码子不同的含义，将 CAG 主要读作谷氨酸。由于古菌先将谷氨酸氨酰化连接到谷氨酰胺 tRNA 上，随后才将其转化为谷氨酰胺，因此逃逸这一转化步骤的 tRNA 就会保留其携带的谷氨酸。由此，跳过单个酶促步骤便可能改变遗传密码。

## 摘要

细菌 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup> 和古菌 <sup>[[3]](#ref-3)</sup> 中已有其他有义密码子重分配的预测报道，且人们已提出可利用仅氨酰化识别 CAG 的 tRNA 的工程化合成酶作为重分配密码子的工具 <sup>[[4]](#ref-4)</sup>。天然密码子重分配可通过蛋白保守位点来检测，在这些位点上，大多数同源蛋白共有的氨基酸指示了该密码子所编码的氨基酸。对 <i>Sukunaarchaeum</i> 极度精简的基因组 <sup>[[5]](#ref-5)</sup> 及十个未培养近缘类群的蛋白比对现已表明，在这一支系中 CAG 极少占据保守的谷氨酰胺位点。相反，在 <i>Sukunaarchaeum</i> 中，CAG 在 47 个保守位点中有 29 个与谷氨酸对齐，而在十个近缘类群中则在 284 个保守位点中有 163 个与谷氨酸对齐（图 1b）。相比之下，CAA 主要与谷氨酰胺对齐，对照基因组中的 CAG 亦如此。此外，该支系识别 CAG 的 tRNA 缺乏一个碱基对，而该碱基对有助于将谷氨酰胺 tRNA 标记出来，以便将其谷氨酸转化为谷氨酰胺的酰胺基转移酶 GatDE 识别 <sup>[[6]](#ref-6)</sup>（图 1a、c）。因此，<i>Sukunaarchaeum</i> 及其大多数已知近缘类群可能主要将 CAG 读作谷氨酸，而 CAA 则仍主要作为谷氨酰胺密码子。

## 概览主图

![在典型古菌中，GatDE 将识别 CAG 的 tRNA 上携带的谷氨酸转化为谷氨酰胺，而在 Sukunaarchaeum 及其大多数近缘类群中，该 tRNA 以 G–C 取代了 A–U，因而可能逃逸转化并在 CAG 处掺入谷氨酸；柱状图显示 CAG 主要位于保守谷氨酸位点，CAA 主要位于谷氨酰胺位点，且近缘类群的全部 14 个识别 CAG 的 tRNA 基因均为 G–C，而古菌总体中该比例仅占 0.1%。](figure.svg)

<i>Sukunaarchaeum</i> 及其大多数已知近缘类群可能主要将谷氨酰胺密码子 CAG 读作谷氨酸。(a) 在典型古菌中，识别 CAG 的 tRNA 受体茎第一对碱基（A–U）有助于酰胺基转移酶 GatDE（黄色）识别该 tRNA，进而 GatDE 将其上连接的谷氨酸（浅橙色）转化为谷氨酰胺。在 <i>Sukunaarchaeum</i> 及其大多数近缘类群中，该碱基对为 G–C，这可能使该 tRNA 逃逸候选 GatDE 的转化作用。虚线标示推测的步骤。(b) 在至少 80% 的同源蛋白共有同一种氨基酸的保守蛋白位点上，CAG 在 <i>Sukunaarchaeum</i> 的 47 个位点中有 29 个与谷氨酸对齐，在十个近缘类群的 284 个位点中有 163 个与谷氨酸对齐，而与谷氨酰胺对齐的分别仅有 1 个和 6 个。对照谷氨酰胺密码子 CAA 在 1,073 个位点中有 579 个与谷氨酰胺对齐，有 115 个与谷氨酸对齐。其余残基省略未示。(c) 来自近缘类群及相关重叠群的全部 14 个识别 CAG 的 tRNA 基因均具有 G–C。在所调查古菌（对照）的 6,040 个此类基因中，有 6 个为 G–C，5,970 个为 A–U。

## 计算证据

### 证据 1：蛋白比对显示，在 <i>Sukunaarchaeum</i> 及十个近缘类群的合并数据中，CAG 主要占据保守谷氨酸位点，而 CAA 主要占据保守谷氨酰胺位点。

将来自十个 <i>Sukunaarchaeum</i> 近缘类群宏基因组组装基因组的蛋白比对至 Swiss-Prot 同源蛋白，后者的保守氨基酸指示了各密码子所编码的氨基酸（图 2a）。在这些基因组的合并数据中，CAG 在其 284 个保守位点中有 163 个与谷氨酸对齐，仅有 6 个与谷氨酰胺对齐（图 2b）。这一谷氨酸占比（57%）接近标准谷氨酸密码子 GAG（65%）。CAA 则表现出相反的偏好性，在其 1,073 个保守位点中有 579 个与谷氨酰胺对齐，有 115 个与谷氨酸对齐。在独立组装的 <i>Sukunaarchaeum</i> 基因组 <sup>[[5]](#ref-5)</sup> 中，CAA 同样倾向于谷氨酰胺，而 CAG 在其 47 个保守位点中有 29 个与谷氨酸对齐，仅有 1 个与谷氨酰胺对齐（非盲法检验）。此外，CAA 并未像同义密码子那样自由替换 CAG。<i>Sukunaarchaeum</i> 近缘类群之间的比较仅发现 32 次 CAG 到 CAA 的替换，而预期值为 274 次，这一缺口远大于其他小基因组古菌中的情况。另一种替代重分配的解释是，CAG 仅因来自 GAG 的突变漂变而进入谷氨酸位点。由于同样的突变也会将谷氨酸密码子 GAA 变为 CAA，这种漂变理应也会将 CAA 带入这些位点。然而，在保守谷氨酸位点上，CAG 与 GAG 的合并比值远高于 CAA 与 GAA 的比值（0.50 对比 0.03，而在该支系之外的 22 个对照基因组中为 0.02 对比 0.01），这更支持密码子重分配而非突变漂变。

![在一张展示两个密码子与同源蛋白保守氨基酸对齐情况的示意图旁，成对柱状图显示：在 Sukunaarchaeum 中有 62% 的 CAG 保守位点位于谷氨酸，在十个近缘类群中有 57%，接近谷氨酸密码子 GAG 的 65%，而 CAA 在谷氨酰胺位点的占比为 54%。](figures/ev-codons-chart.svg)

在 <i>Sukunaarchaeum</i> 及十个近缘类群的合并数据中，CAG 主要占据保守谷氨酸位点。(a) 至少 80% 同源蛋白共有同一种氨基酸的保守位点指示了与其对齐的密码子所编码的氨基酸。(b) 在 <i>Sukunaarchaeum</i>（非盲法检验）中，CAG 在 47 个保守位点中有 29 个与谷氨酸对齐、1 个与谷氨酰胺对齐，而在近缘类群的 284 个位点中相应为 163 个和 6 个。在近缘类群的对照中，谷氨酰胺密码子 CAA 在 1,073 个位点中有 115 个与谷氨酸对齐、579 个与谷氨酰胺对齐，而谷氨酸密码子 GAG 在 65% 的位点与谷氨酸对齐。各密码子的其余位点省略未示。

> **局限性与注意事项（Limitations）**：仅凭序列比对尚不能证明 CAG 被翻译为谷氨酸。统计检验仅在十个近缘类群中的五到九个里排除了突变漂变，且条件最宽松的检验在 24 个对照基因组中有 3 个出现了假阳性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装数据（ENA/NCBI/JGI/Logan）；<i>Sukunaarchaeum</i> 基因组；经过人工审阅的 Swiss-Prot 蛋白（Reviewed Swiss-Prot proteins）；Pfam-A 结构域模型；GTDB r232 古菌基因组
- **输入（Inputs）**：十个近缘类群的基因组包含 12 条宏基因组重叠群（其中至少两条为闭合环状序列），分别来自 ENA（ERZ1764467、ERZ925373、ERZ21818090、ERZ28654971、ERZ28011780）、NCBI（GCA_041442895.1、GCA_041443065.1、GCA_041447055.1）、JGI（3300071366、3300045476）和 Logan（SRR23031602）。同源序列来自 Pfam-A 以及 35,368 条经过人工审阅的 Swiss-Prot 蛋白，覆盖全部古菌条目及十个模式细菌菌株。还针对 22 个对照基因组计算了密码子比值。将已发表的 <i>Sukunaarchaeum</i> 基因组（GCA_059737155.1）及 24 个对照古菌（0.30–0.50 Mb）与 178 个 GTDB r232 古菌（每个目取一个代表）进行了比较。在 18 个该支系基因组或片段（3,210 个位点）及 14 个其他小基因组古菌中统计了密码子替换数。
- **方法（Method）**：在不考虑密码子的情况下构建的标记基因树上，这十个基因组与 <i>Sukunaarchaeum</i> 聚为一枝（支持度 0.999）。在屏蔽 CAG 后翻译其阅读框，并使用 phmmer 检索 Swiss-Prot（要求覆盖同源蛋白长度的至少 70% 且序列一致性至少 30%）。保守位点要求至少有三个同源蛋白且一致性达 80%。密码子比值来自 Pfam 检索（E ≤ 1e−8，共有发射概率 ≥ 0.5）。将 <i>Sukunaarchaeum</i> 阅读框在屏蔽 CAG 和 CAA 后使用 DIAMOND 进行检索，保守位点要求有十个参考基因组且一致性达 80%。该检验预先设定了标准，且是在检视了 <i>Sukunaarchaeum</i> 测序读段（DRR628309、DRR628310）中的 14 个位点之后进行的。在序列一致性至少为 80–85% 的序列间统计替换数，同一基因组中的等效同义替换给出了预期次数。比较了将 CAG 翻译为谷氨酸前后 Pfam 评分与 ESMFold2 置信度的变化。
- **输出（Outputs）**：按保守氨基酸分类的各基因组及合并密码子计数，以及保守谷氨酸位点上的密码子比值；观测与预期的密码子替换次数；将 CAG 翻译为谷氨酸后每个蛋白的评分变化。

</details>

### 证据 2：对照基因组的比对结果不支持方法学偏差，因为在所有具有足够保守位点的对照中，CAG 均倾向于谷氨酰胺。

对照包括基因组较小或 A+T 含量较高的古菌，这两种特征都可能使该方法偏向谷氨酸。在针对 Pfam 蛋白结构域的检索中，在所有 16 个至少具有十个保守 CAG 位点的对照中，CAG 均最常与谷氨酰胺对齐（图 3a）。在 40 个更小的古菌基因组（0.30–0.47 Mb）中，每一个也都倾向于谷氨酰胺。作为阳性对照，Pfam 检索成功重现了已报道的 Njordarchaeales 古菌中的密码子重分配 <sup>[[3]](#ref-3)</sup>，其中精氨酸密码子 CGG 在 74 个保守位点中有 47 个与色氨酸对齐。为了将 <i>Sukunaarchaeum</i> 近缘类群与对照直接比较，随后将 CAG 置于从类谷氨酰胺（0）到类谷氨酸（1）的尺度上进行评分。CAG 在四个富含 A+T 的对照中得分接近 0，而在参与该比较的九个近缘类群中分别介于 0.61 至 0.95 之间（合并评分为 0.85；95% 区间为 0.79–0.91；图 3b）。在根据观测计数调整阈值后，对密码子和该猜想均设盲的两项分析中也出现了同样差异。两项分析均在全部十个近缘类群中将 CAG 指定为谷氨酸（其中至少五个具有高置信度），且均未在 36 条对照序列中做出错误指定。

![柱状图显示 CAG 在 16 个对照中的 16 个以及 40 个小古菌基因组中的 40 个里均倾向于谷氨酰胺，在谷氨酸方面则为零；而在从类谷氨酰胺（0）到类谷氨酸（1）的尺度上，CAG 在四个富含 A+T 的对照中接近 0，在九个 Sukunaarchaeum 近缘类群中则位于 0.61 至 0.95。](figures/ev-controls-chart.svg)

对照基因组不支持存在偏向谷氨酸的方法学偏差。(a) 在 16 个至少具有十个保守 CAG 位点的对照中有 16 个、以及在 40 个小基因组对照古菌（0.30–0.47 Mb）中有 40 个，CAG 均最常与谷氨酰胺对齐，没有任何一个倾向于谷氨酸。(b) 基于蛋白比对的 CAG 评分将 CAG 置于谷氨酰胺密码子 CAA（0）与谷氨酸密码子 GAA 和 GAG（1）之间。CAG 在四个富含 A+T 的对照（其碱基组成可能使该方法产生偏差的古菌）中得分为 −0.06，而在九个 <i>Sukunaarchaeum</i> 近缘类群中为 0.61–0.95（合并评分为 0.85）。

> **局限性与注意事项（Limitations）**：极端基因组精简仍可能使该方法产生偏差，因为该支系的完整基因组比任何对照都小。两项部分设盲的分析仅在根据观测计数调整阈值后才检出 CAG 重分配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：对照参考基因组；GTDB r232 古菌基因组；宏基因组组装数据（ENA/NCBI/JGI/Logan）
- **输入（Inputs）**：27 个对照基因组（19 个古菌和 8 个细菌）涵盖了富含 A+T 的古菌、DPANN 类群的小基因组古菌，以及据报道存在其他密码子重分配的物种。其中包括 <i>Nanoarchaeum equitans</i>（GCA_000008085.1）、<i>Methanocaldococcus jannaschii</i>（GCF_000091665.1）、Njordarchaeales（GCA_027068385.1）、<i>Anaeroplasma bactoclasticum</i>（GCF_003550015.1）和 <i>Absconditicoccus praedator</i>（GCF_021057185.1）。其他输入包括 40 个小型古菌基因组（0.30–0.47 Mb）以及代表可能姐妹基因组的 GCA_041443045.1 的一条 95-kb 重叠群。提交给盲法分析的 66 个条目包括十个近缘类群、相关重叠群、来自 21 个其他基因组的 42 个片段、三个模拟重分配序列以及两个未改动基因组。
- **方法（Method）**：其中 22 个对照经历了与十个近缘类群相同的 Pfam 检索，40 个小基因组则与 120 个参考古菌进行了比较。为了将密码子定位到谷氨酰胺至谷氨酸的尺度上，在屏蔽该密码子后将含有它的基因比对至 Pfam 模型。若某位点偏向谷氨酸或谷氨酰胺至少两倍，则计为信息位点。Pfam 检索对照和该尺度分析的标准均在每次运行前预先设定。对于两项盲法分析，条目均被打乱顺序并重新命名，且每项分析使用不同的自定义程序。盲法分析的阈值是在检视对照序列之后调整的。
- **输出（Outputs）**：每个对照基因组在 CAG 位点上的保守氨基酸；各组 CAG 在谷氨酰胺至谷氨酸尺度上的位置及其 95% 区间；每个基因组或片段的盲法密码子指定结果。

</details>

### 证据 3：tRNA 基因序列指向了一种可能机制，因为 <i>Sukunaarchaeum</i> 及全部十个近缘类群中识别 CAG 的 tRNA 均缺乏标记谷氨酰胺 tRNA 的碱基对。

研究人员对 tRNA 基因的受体茎第一对碱基进行了比较，该碱基对有助于细菌酰胺基转移酶 <sup>[[7]](#ref-7)</sup> 及其古菌对应酶 GatDE <sup>[[6]](#ref-6),[[8]](#ref-8)</sup> 识别谷氨酰胺 tRNA。在 <i>Methanothermobacter</i> 中，带有 G1:C72 的 tRNAGln 突变体在体外表现出低 50 倍的酰胺基转移酶活性，尽管 GatE 仍能结合该突变体 <sup>[[8]](#ref-8)</sup>。在针对古菌基因组的调查中，在 6,040 个识别 CAG 的 tRNA 基因里，有 5,970 个的第一对碱基为谷氨酰胺型的 A1:U72，仅 6 个为 G1:C72。相比之下，在 <i>Sukunaarchaeum</i> 以及来自十个近缘类群和相关重叠群的全部 14 个此类基因中，该碱基对均为 G1:C72（图 1c）。识别 CAA 的 tRNA 未发生此改变，在 <i>Sukunaarchaeum</i> 及该支系其他位置发现的全部九个基因中均保留了谷氨酰胺型的 A1。这 14 个识别 CAG 的 tRNA 还具有一些谷氨酸 tRNA 的特征。其中 13 个具有 G51:C63 碱基对，该碱基对存在于全部 61 个参考谷氨酸 tRNA 中，但在 64 个谷氨酰胺 tRNA 中仅出现于 15 个。两个在屏蔽反密码子后根据序列预测 tRNA 对应氨基酸的分类器，各自均将谷氨酸排在其中五或六个基因的首位，并在全部 14 个基因中将谷氨酸排在谷氨酰胺之前。在另一项屏蔽受体茎的非盲法比较中，至少 12 个基因的得分仍更接近谷氨酸 tRNA 而非谷氨酰胺 tRNA，因此这些改变超出了第一对碱基的范围。在这些改变中，A1:U72 的缺失可能使识别 CAG 的 tRNA 逃逸 GatDE 的酰胺化作用并保留其谷氨酸（图 1a）。

> **局限性与注意事项（Limitations）**：识别 CAG 的 tRNA 也可能起源于谷氨酸 tRNA，后者本就无需逃逸 GatDE。在另外两个宏基因组分箱（bins）中，尽管其唯一检出的识别 CAG 的候选 tRNA 缺乏 G1:C72，CAG 依然与谷氨酸对齐。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装数据（ENA/NCBI/JGI）；<i>Sukunaarchaeum</i> 基因组；GTDB r232 代表基因组；对照参考基因组
- **输入（Inputs）**：十个近缘类群及相关重叠群提供了 14 个识别 CAG 的 tRNA(CUG) 基因、9 个识别 CAA 的 tRNA(UUG) 基因以及 16 个谷氨酸 tRNA 基因。将这些基因与来自 <i>Sukunaarchaeum</i> 的 tRNA 基因、存在重叠的参考古菌集合（在 51:63 碱基对比较中为 37 个），以及两个宏基因组分箱（分别来自伊利湖：JGI 3300057159；Logan SRR31514691、SRR31514744、SRR31534962，以及来自北极：ENA ERZ27247672）进行了比较。古菌 GTDB r232 代表基因组提供了 6,040 个折叠良好的 tRNA(CUG) 基因。分类器接收了来自 45 个基因组或片段的 783 个 tRNA 基因，其中 595 个的反密码子被屏蔽。
- **方法（Method）**：tRNA 基因通过与 Rfam RF00005 的全长匹配（得分至少 25 bits）进行鉴定，或在 <i>Sukunaarchaeum</i> 中使用 tRNAscan-SE 鉴定。使用自定义三叶草折叠程序调查了 10,111 个古菌 GTDB r232 代表基因组，以获取折叠良好的 tRNA(CUG) 基因。自定义程序比较了识别元件与序列相似性。在屏蔽第 34–36 位碱基后，两个独立分类器将每个基因与全部 20 种氨基酸的 tRNA 类别进行比较，并在除谷氨酸和谷氨酰胺之外的类别上评估其准确率。
- **输出（Outputs）**：每类 tRNA 在识别位点上的核苷酸；每个分类器为每个屏蔽后的基因排在首位的氨基酸，及其在谷氨酸与谷氨酰胺之间的选择结果。

</details>

### 证据 4：同源性检索发现了 GatDE 的候选基因，即在该支系中维持 CAA 作为谷氨酰胺密码子的酰胺基转移酶。

研究人员对十个 <i>Sukunaarchaeum</i> 近缘类群检索了 GatDE 的两个亚基；古菌首先将谷氨酸连接到其谷氨酰胺 tRNA 上，再由 GatDE 将该谷氨酸酰胺化转化为谷氨酰胺 <sup>[[6]](#ref-6)</sup>。全部十个近缘类群均具有一个类 GatE 基因，且其中九个还具有一个可能的类 GatD 基因（其中六个通过天冬酰胺酶型结构域鉴定，三个通过序列比对鉴定）。该支系似乎还编码第二种酰胺基转移酶，具有类 GatA 和类 GatB 亚基。每个基因组均有一个 GatA 型酰胺酶基因，以及两个拷贝的 GatE 与 GatB 共有的结构域，这与两个亚基均存在时的预期相符。在六个基因组中，候选基因还匹配了 <i>Sukunaarchaeum</i> 中注释的 GatA、GatB、GatD 和 GatE 蛋白（其中一处 GatB 匹配结果不明确）。酰胺化功能本身不可能完全丧失，因为 CAA 依然主要与谷氨酰胺对齐。相反，在所提出的机制下，候选 GatDE 会继续作用于识别 CAA 的 tRNA，但使识别 CAG 的 tRNA 得以逃逸。

> **局限性与注意事项（Limitations）**：仅凭同源性无法证明 GatDE 具有活性或会跳过识别 CAG 的 tRNA。在所测试的每一个参考基因组中均存在的三个 GatDE 结构域（包括一个被认为接触 tRNA 的结构域）在这些候选蛋白中均未被检出。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装数据（ENA/NCBI/JGI）；Pfam-A 结构域模型；<i>Sukunaarchaeum</i> 基因组
- **输入（Inputs）**：检索覆盖了十个近缘类群及相关重叠群的预测蛋白。查询序列为 Pfam-A 结构域模型以及 <i>Sukunaarchaeum</i> 中注释的四个酰胺基转移酶亚基（GatA、GatB、GatD 和 GatE）。
- **方法（Method）**：候选亚基通过其 Pfam 结构域进行鉴定，包括 GatB_N（GatE 和 GatB）、asparaginase（GatD）和 amidase（GatA），并结合使用 <i>Sukunaarchaeum</i> 亚基序列进行 jackhmmer 检索。对于未检出天冬酰胺酶结构域的基因组，通过直接序列比对检索 GatD 同源物。
- **输出（Outputs）**：每个基因组的候选酰胺基转移酶基因及其内部检出的结构域。

</details>

## 潜在后续研究方向

<i>若 Sukunaarchaeum 及其大多数已知近缘类群主要将谷氨酰胺密码子 CAG 译为谷氨酸……</i>

1. **在结构上类似谷氨酸 tRNA 是否有助于识别 CAG 的 tRNA 结合古菌延伸因子？** 遗传密码改变的难易程度取决于 tRNA 必须绕过多少重保护机制。豌豆叶绿体中的一种保护机制是细菌型延伸因子，它负责将 tRNA 递送至核糖体，但会排斥携带谷氨酸的谷氨酰胺 tRNA <sup>[[9]](#ref-9)</sup>。<i>Sukunaarchaeum</i> 近缘类群中识别 CAG 的 tRNA 可能与古菌延伸因子紧密结合，因为它们大多数在 51:63 碱基对处与谷氨酸 tRNA 一致，而该位点在细菌 <i>Thermus thermophilus</i> 中负责调节结合亲和力 <sup>[[10]](#ref-10)</sup>。解答这一问题将揭示密码子重分配是否仅需结合更紧密的 tRNA，抑或还需要选择性更低的延伸因子。
2. **在采用标准遗传密码的微生物中，CAG 被误译为谷氨酸的频率是否高于 CAA？** 即使在普通微生物中，被视为完全同义的密码子在含义上也可能存在细微差异。与古菌相似，大多数细菌也在 tRNA 上将谷氨酸转化为谷氨酰胺 <sup>[[11]](#ref-11)</sup>，且分枝杆菌在某些条件下会以较高比例用谷氨酸替代谷氨酰胺 <sup>[[12]](#ref-12)</sup>。在细菌 <i>Acidithiobacillus ferrooxidans</i> 中，识别 CAG 的 tRNA 与谷氨酸 tRNA 共有某些结构特征 <sup>[[13]](#ref-13)</sup>，因此它可能比识别 CAA 的 tRNA 更频繁地逃逸转化。若存在此类偏向，则可能意味着 <i>Sukunaarchaeum</i> 将一种普遍存在的翻译差错演变成了其遗传密码的固定规则。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening over 250,000 bacterial and archaeal genomes found five new arginine codon (AGG, CGA, CGG) reassignments, all bacterial, with no validated archaeal reassignments. [Link](https://doi.org/10.7554/elife.71402)
2. <a id="ref-2"></a>Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” ACA was predicted to encode aspartate in a clade of uncultivated Acidimicrobiales, whose tRNA(UGU) lacks the G1:C72 threonine identity element. [Link](https://doi.org/10.1099/mgen.0.001896)
3. <a id="ref-3"></a>Melnykov 2026, bioRxiv. “New genetic codes in bacteria and archaea identified with a fast k-mer based algorithm.” A k-mer genome-screening method identified candidate new genetic code variants in bacteria and archaea, including the first archaeal sense-codon reassignment. Journal version: PNAS 123:e2610659123. [Link](https://doi.org/10.64898/2026.04.02.715157)
4. <a id="ref-4"></a>O’Donoghue et al. 2011, Proceedings of the National Academy of Sciences. “Rational design of an evolutionary precursor of glutaminyl-tRNA synthetase.” Archaeal *Methanothermobacter* GluRS preferred tRNAGln(CUG); an engineered variant acylated only this CAG-reading isoacceptor, suggested as a tool for reassigning freed codons in engineered *E. coli*. [Link](https://doi.org/10.1073/pnas.1117294108)
5. <a id="ref-5"></a>Harada et al. 2025, bioRxiv. “A cellular entity retaining only its replicative core: Hidden archaeal lineage with an ultra-reduced genome.” *Candidatus* Sukunaarchaeum mirabile, a deep-branching dinoflagellate-associated archaeon, had a 238-kb genome encoding mainly replication, transcription, and translation machinery, lacking metabolic pathways. Journal version: Current Biology 2026, doi 10.1016/j.cub.2026.09.042. [Link](https://doi.org/10.1101/2025.05.02.651781)
6. <a id="ref-6"></a>Sheppard et al. 2008, Nucleic Acids Research. “From one amino acid to another: tRNA-dependent amino acid biosynthesis.” Reviewed how most prokaryotes form Gln-tRNA and Asn-tRNA by amidotransferase-catalyzed amidation of misacylated Glu-tRNA or Asp-tRNA, coupling ammonia release with a tRNA-dependent kinase. [Link](https://doi.org/10.1093/nar/gkn015)
7. <a id="ref-7"></a>Giegé & Eriani 2023, Nucleic Acids Research. “The tRNA identity landscape for aminoacylation and beyond.” This review reported that bacterial tRNA-dependent amidotransferases recognized the U1–A72 pair of tRNA-Asn and tRNA-Gln, while G1–C72 in tRNA-Asp acted as an antideterminant. [Link](https://doi.org/10.1093/nar/gkad007)
8. <a id="ref-8"></a>Oshikane et al. 2006, Science. “Structural Basis of RNA-Dependent Recruitment of Glutamine to the Genetic Code.” The *Methanothermobacter thermautotrophicus* GatDE–tRNAGln structure showed tRNAGln recognition by indirect readout of D-loop shape complementarity, independent of the anticodon. [Link](https://doi.org/10.1126/science.1128470)
9. <a id="ref-9"></a>STANZEL et al. 1994, European Journal of Biochemistry. “Discrimination against misacylated tRNA by chloroplast elongation factor Tu.” Pea chloroplast elongation factor Tu bound charged glutamate tRNA but not glutamine tRNA mischarged with glutamate, whereas the *Escherichia coli* factor bound both. [Link](https://doi.org/10.1111/j.1432-1033.1994.tb19956.x)
10. <a id="ref-10"></a>Sanderson and Uhlenbeck 2007, RNA. “The 51–63 base pair of tRNA confers specificity for binding by EF-Tu.” One residue of *Thermus thermophilus* elongation factor Tu stabilized binding of tRNAs with guanine in T-stem pair 51:63, and mutating this pair changed the affinity of several tRNAs. [Link](https://doi.org/10.1261/rna.485307)
11. <a id="ref-11"></a>Nakamura et al. 2006, Science. “Ammonia Channel Couples Glutaminase with Transamidase Reactions in GatCAB.” Work on *Staphylococcus aureus* showed that GatCAB, which converts tRNA-bound glutamate to glutamine in most bacteria, recognized glutamine tRNA by its first base pair and D loop. [Link](https://doi.org/10.1126/science.1127156)
12. <a id="ref-12"></a>Javid et al. 2014, Proceedings of the National Academy of Sciences. “Mycobacterial mistranslation is necessary and sufficient for rifampicin phenotypic resistance.” Mycobacteria substituted glutamate for glutamine, and aspartate for asparagine, at high rates under specific growth conditions. [Link](https://doi.org/10.1073/pnas.1317580111)
13. <a id="ref-13"></a>Salazar et al. 2003, Proceedings of the National Academy of Sciences. “Coevolution of an aminoacyl-tRNA synthetase with its tRNA substrates.” In *Acidithiobacillus ferrooxidans*, the CAG-reading glutamine tRNA shared two structural elements and a glutamyl-tRNA synthetase with both glutamate tRNAs, whereas a second synthetase preferred the CAA-reading tRNA. [Link](https://doi.org/10.1073/pnas.1936123100)

## 公开数据来源与 Accession

### 支系宏基因组组装数据

包含 <i>Sukunaarchaeum</i> 相关基因组重叠群的公开宏基因组组装数据及测序运行（runs）

**公开 Accession（共 11 条）**：[`ERZ1764467`](https://www.ebi.ac.uk/ena/browser/view/ERZ1764467) · [`ERZ21818090`](https://www.ebi.ac.uk/ena/browser/view/ERZ21818090) · [`ERZ925373`](https://www.ebi.ac.uk/ena/browser/view/ERZ925373) · [`ERZ28654971`](https://www.ebi.ac.uk/ena/browser/view/ERZ28654971) · [`ERZ28011780`](https://www.ebi.ac.uk/ena/browser/view/ERZ28011780) · [`3300071366`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071366) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`ERZ1764467`](https://www.ebi.ac.uk/ena/browser/view/ERZ1764467) · [`ERZ21818090`](https://www.ebi.ac.uk/ena/browser/view/ERZ21818090) · [`ERZ925373`](https://www.ebi.ac.uk/ena/browser/view/ERZ925373) · [`ERZ28654971`](https://www.ebi.ac.uk/ena/browser/view/ERZ28654971) · [`ERZ28011780`](https://www.ebi.ac.uk/ena/browser/view/ERZ28011780) · [`3300071366`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071366) · [`3300045476`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045476) · [`SRR23031602`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23031602) · [`GCA_041442895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041442895.1/) · [`GCA_041443065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041443065.1/) · [`GCA_041447055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041447055.1/)

</details>

### 对照基因组

用作标准遗传密码及已知密码子重分配对照的古菌与细菌基因组

**公开 Accession（共 26 条）**：[`GCA_030055615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030055615.1/) · [`GCA_964347835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964347835.1/) · [`GCA_019894715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019894715.1/) · [`GCF_000091665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000091665.1/) · [`GCF_000017185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000017185.1/) · [`GCF_003550015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003550015.1/) …

<details>
<summary>展开全部 26 条公开数据 Accession</summary>

[`GCA_030055615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030055615.1/) · [`GCA_964347835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964347835.1/) · [`GCA_019894715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019894715.1/) · [`GCF_000091665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000091665.1/) · [`GCF_000017185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000017185.1/) · [`GCF_003550015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003550015.1/) · [`GCF_000016525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000016525.1/) · [`GCF_000012545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000012545.1/) · [`GCA_000008085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000008085.1/) · [`GCF_021057185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021057185.1/) · [`GCA_002438785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002438785.1/) · [`GCA_002399785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002399785.1/) · [`GCA_002404835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002404835.1/) · [`GCA_018829335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018829335.1/) · [`GCA_035655375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035655375.1/) · [`GCA_002483745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002483745.1/) · [`GCA_000402355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000402355.1/) · [`GCA_002404995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002404995.1/) · [`GCA_002297045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002297045.1/) · [`GCA_027068385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027068385.1/) · [`GCA_964577235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964577235.1/) · [`GCA_964480435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964480435.1/) · [`GCA_038874355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038874355.1/) · [`GCA_038874475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038874475.1/) · [`GCA_020854825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020854825.1/) · [`GCA_030606485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030606485.1/)

</details>

### <i>Sukunaarchaeum</i> 基因组

已发表的 <i>Sukunaarchaeum</i> 基因组，238 kb；对其密码子和 tRNA 基因进行了计数

**公开 Accession**：[`AP040136`](https://www.ncbi.nlm.nih.gov/nuccore/AP040136)

### 经过人工审阅的 Swiss-Prot 蛋白

全部古菌及十个细菌模式菌株的 35,368 条经过人工审阅的蛋白链

### GTDB r232 代表基因组

用于确定 tRNA(CUG) G1:C72 基础发生率以及 <i>Sukunaarchaeum</i> 密码子计数的代表性古菌基因组

### Pfam 与 Rfam 模型

用于鉴定保守比对列的蛋白家族模型，以及用于 tRNA 识别的通用 tRNA 模型

**公开 Accession**：[`RF00005`](https://rfam.org/family/RF00005)

### 致谢

关于本文使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#66 — 一种真菌的线粒体遗传密码可能将通常同义的密码子 AGU 和 AGC 拆分，分别编码丝氨酸和精氨酸](../../01-genetic-codes/c066/README.zh.md)** ([English](../../01-genetic-codes/c066/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#4 — 部分土壤细菌可能将谷氨酸密码子 GAA 解读为第 23 种氨基酸](../../01-genetic-codes/c004/README.zh.md)** ([English](../../01-genetic-codes/c004/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#132 — 湖泊细菌中的某些巨型 DNA 元件可能将异亮氨酸密码子 AUA 主要解读为亮氨酸](../../01-genetic-codes/c132/README.zh.md)** ([English](../../01-genetic-codes/c132/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#118 — 部分土壤病毒 tRNA 可能将终止密码子 UAG 作为四核苷酸密码子的一部分进行解码](../../01-genetic-codes/c118/README.zh.md)** ([English](../../01-genetic-codes/c118/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 72.7 KB | `138c015f6d9c0b13…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 28.9 KB | `1aad2aefacc2f81f…` |
| [`figures/ev-controls-chart.svg`](./figures/ev-controls-chart.svg) | 证据/实验配图 | 27.5 KB | `7507f8a609079e7a…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.1 KB | `d421686259b2c539…` |

</details>

## 学术引用格式

Claude (2026). *Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/199

```bibtex
@misc{cc_199_2026,
  author = {Claude},
  title = {{Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/199}
}
```
