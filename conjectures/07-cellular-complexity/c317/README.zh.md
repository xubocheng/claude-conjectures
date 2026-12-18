[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/317)

# 猜想 #317：某些 Thoeris 抗噬菌体系统可能利用真菌细胞死亡结构域 HET 的同源物裂解 NAD+

<sub>英文原题：Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET</sub>

> **细菌中的 HET 结构域** — 细菌 HET 结构域的一个大演化支常编码于 Thoeris 抗噬菌体基因附近，并保留了 TIR 酶用于裂解 NAD+ 的谷氨酸残基。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#317`（`c317`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 免疫与防御, 酶与代谢, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 5 个数据来源（11 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Antiviral defense · Immunity · Eukaryote origins · Microbiology · Immunology · antiphage defense · heterokaryon incompatibility · TIR domains · Bacteria of at least five phyla, mostly metagenomes; fungi</sub>

## 成立意义

当不相容的真菌菌株融合时，含有异核体不相容性（HET）结构域的蛋白能够杀死融合细胞。该结构域也存在于细菌中，但其在细菌中的活性尚不明确。如果这一猜想成立，部分此类细菌中的 HET 将作为一种酶发挥作用，通过裂解 NAD+ 来协助抗噬菌体防御系统 Thoeris。反过来，这种细菌酶也有助于揭示 HET 如何杀死真菌细胞。更广泛地说，HET 将与 gasdermin 一样，成为真菌自我识别与细菌免疫所共有的结构域之一。

## 摘要

柄孢壳菌（<i>Podospora anserina</i>）等真菌的 HET 结构域 <sup>[[1]](#ref-1)</sup> 被认为是 Toll/白细胞介素-1 受体（TIR）结构域的远缘同源物 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。TIR 酶参与 I 型 Thoeris 系统的作用过程：噬菌体感染会触发其裂解 NAD+ 并产生一种信号分子 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>；该信号分子与效应蛋白的 SLOG 结构域结合，进而耗竭 NAD+ 并中止感染 <sup>[[4]](#ref-4),[[6]](#ref-6)</sup>（图 1a）。如今，细菌基因组和宏基因组揭示了一个 HET 蛋白家族，其中有一个大演化支常编码在 Thoeris 或其他含 SLOG 结构域效应蛋白的基因附近。在该演化支及其近缘成员的 97 个 HET 基因座中，有 71 个出现了此类效应蛋白；而在该家族其余部分的 68 个基因座中，仅有 11 个存在此类效应蛋白（图 1b）。这些效应蛋白中有半数以上属于 III 型而非 I 型 Thoeris。此外，这些基因座上几乎所有的 HET 结构域都保留了 TIR 酶的催化谷氨酸残基，且结构预测显示该残基位于一个类似 TIR 的活性位点中。因此，这一大演化支中的 HET 蛋白可能通过裂解 NAD+ 来协助 Thoeris 防御——既可能是为了产生信号分子，也可能是为了直接耗竭 NAD+（图 1a）。

## 概览主图

![上方并列展示的通路显示 TIR 酶在 I 型 Thoeris 中裂解 NAD+，并以虚线标示细菌 HET 裂解 NAD+ 以产生信号分子或直接耗竭 NAD+ 的假说；下方柱状图显示 HET 基因常位于效应蛋白基因附近，且预测的 HET 活性位点具有 TIR 样特征。](figure.svg)

真菌异核体不相容性（HET）细胞死亡结构域的部分细菌同源物可能在 Thoeris 抗噬菌体防御中裂解 NAD+。(a) 在 I 型 Thoeris 中，Toll/白细胞介素-1 受体（TIR）酶裂解 NAD+ 以产生信号分子，该信号与效应蛋白的 SLOG 结构域结合，随后由效应蛋白耗竭 NAD+。几乎所有细菌 HET 都保留了 TIR 酶的催化谷氨酸（Glu），其中一些可能产生信号分子或直接耗竭 NAD+。虚线表示假说或预测，细菌基因排列顺序仅作示意。(b) 在一个大演化支及其近缘成员的 97 个 HET 中，有 71 个在前后四个基因范围内编码有 Thoeris 或其他含 SLOG 结构域的效应蛋白（其中半数以上来自 III 型 Thoeris），而在其余 68 个细菌 HET 中仅有 11 个如此。(c) 在耐盐嗜冷海杆菌（<i>Psychromarinibacter halotolerans</i>）HET 的预测结构中，六个保守残基中有五个与 TIR 酶 SARM1 的活性位点相匹配，而八个非 TIR 的 α/β 对照蛋白各自至多匹配六个残基中的一个。

## 计算证据

### 证据 1：在细菌基因组和宏基因组中，HET 常编码于 Thoeris 或其他含 SLOG 结构域效应蛋白附近，且主要集中在一个大型 HET 演化支内。

一项基因组调查在至少五个门中发现了同一个 HET 蛋白家族，这补充了此前关于细菌 HET 基因的报道 <sup>[[3]](#ref-3),[[7]](#ref-7),[[8]](#ref-8)</sup>。在该家族的 165 个基因座中，约有一半通过宽松阈值的 Pfam 检索在 HET 前后四个基因范围内检出了含 SLOG 结构域的效应蛋白。在这 82 个基因座中，有 46 个的效应蛋白为 III 型 Thoeris 的 ThcA（其信号分子在 2025 年的一项调查中仍未获表征 <sup>[[9]](#ref-9)</sup>），其余大多数则为 I 型 Thoeris 的 ThsA。与效应蛋白的配对在一个大 HET 演化支及其近缘成员中（97 个基因座中的 71 个）远比在该家族其他成员中（68 个基因座中的 11 个；图 2b）更为常见。由于近缘基因座并非相互独立，研究中还对每个 HET 谱系仅计数一次，并以远离 HET 的随机窗口作为对照。根据不同的评分标准，在 17 个谱系中有 4 个或 5 个在 HET 旁伴随效应蛋白，而在 29 条含 HET 的长重叠群的随机窗口中，至多仅有 1 条出现效应蛋白（<i>P</i> = 0.0045–0.02）。为检验这些基因组是否只是在全基因组范围内普遍富含 Thoeris，随后在其中一部分重叠群上对 HET 基因座与随机窗口进行了比较。效应蛋白出现在 21 个 HET 基因座中的 12 个，但在 55 个随机窗口中均未出现（<i>P</i> = 0.001；图 2a）。因此，在这些重叠群上，Thoeris 基因确实富集于 HET 附近。

![上方示意含有一个 HET 基因座及远处随机窗口的重叠群；下方柱状图显示在 21 个 HET 基因座中有 12 个存在效应蛋白基因，而 55 个窗口中为 0 个；堆叠柱状图显示大型 HET 演化支及其近缘成员的 97 个基因座中有 71 个存在效应蛋白基因，而该家族其余部分的 68 个基因座中仅有 11 个。](figures/ev-neighbours-chart.svg)

细菌 HET 常编码于 Thoeris 或其他含 SLOG 结构域效应蛋白附近，且主要集中在一个大型演化支内。示意图展示了一个 HET 基因座（涵盖 HET 两侧各四个基因）以及一个随机窗口（以距离 HET 至少 30 kb 处为中心、长度 20 kb 的对照区域）。(a) 在相同的长重叠群（至少 70 kb）上，21 个 HET 基因座中有 12 个（57%）检出效应蛋白，而 55 个随机窗口中均未检出。(b) 在该大型演化支及其近缘成员的 97 个基因座中有 71 个检出效应蛋白，而在 HET 家族其余部分的 68 个基因座中仅有 11 个。

> **局限性与注意事项（Limitations）**：基因组邻近性并不能确立其在 Thoeris 中的功能作用，因为 HET 可能是搭便车基因，或者独立发挥杀伤细胞的作用。在 17 个谱系中仅有 5 个在 HET 旁伴随效应蛋白，未达到提供支持证据所需的 6 个谱系阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI；ENA；Logan（SRA）；GTDB；NCBI
- **输入（Inputs）**：经 50% 序列一致性聚类、代表序列长度至少为 243 个氨基酸的基因组和宏基因组蛋白。主数据集包含分属 26 个谱系的 165 条含 HET 重叠群（162 个不同的蛋白）。对照为 29 条长度至少 70 kb 的含 HET 重叠群上的 68 个随机窗口。长重叠群比较使用了其中 21 条重叠群和 55 个窗口，其 21 个 HET 基因座来自一个基本独立的 57 条重叠群集合。首次 GTDB（release 232）计数使用了 37 个 HET 基因（其中部分也位于主数据集中）以及 400 个含效应蛋白但不含 HET 的基因组（每个属一个）。第二次计数则追踪位于效应蛋白前后四个基因范围内的基因在其他属中的同源物（序列一致性至少 30%）。
- **方法（Method）**：利用 HMMER 和全长细菌特征谱（profile）鉴定 HET。使用自定义程序根据 Pfam 38.2 匹配结果（E ≤ 0.001），对邻近基因及以距离 HET 至少 30 kb 处为中心的 20-kb 随机窗口进行分类。长重叠群比较中的 HET 基因座则按聚集阈值（gathering thresholds）单独进行注释。含有 SLOG 结构域（LD_cluster3、LD_cluster2、STALD，或在第五个阳性谱系中为 LSDAT）的基因被计为效应蛋白，尽管 ThcA 也可能改为激活 ThcB4 的核酸酶结构域 <sup>[[10]](#ref-10)</sup>。通过单侧 Fisher 精确检验将谱系（受支持的演化支或序列簇）与随机窗口进行比较，并排除因重叠群末端而被截断的基因座。该检验、窗口抽样与评分方式以及防御基因预测均在事前预先设定，但六个谱系的阈值是在已知对照结果和总计数之后选定的。演化支比较以及长重叠群符号检验（双侧检验，跨越 20 个复制子）属于探索性分析。一篇关于 Thoeris 普查的预印本 <sup>[[9]](#ref-9)</sup> 列出了与四个 HET 基因座相匹配的 TIR 序列，但未命名 HET。
- **输出（Outputs）**：每个 HET 基因座和每个随机窗口前后四个基因范围内效应蛋白及 TIR 基因的存在情况，以及每个谱系中效应蛋白的存在情况。

</details>

### 证据 2：基因树与序列比对表明，HET 与 Thoeris 基因曾多次发生配对，而非仅在共同祖先中发生过一次。

研究人员在 III 型 Thoeris 中追溯了 HET–Thoeris 配对的演化历史，该系统的两个核心基因分别编码含 SLOG 结构域的蛋白 ThcA 和大型 TIR 蛋白 ThcB4 <sup>[[10]](#ref-10)</sup>。在来自 132 个基因座的这些核心基因系统发育树上，HET 呈斑块状分布，按简约法至少需要 12 次获得或丢失事件。这种斑块状分布本可能源于一次祖先配对及随后的垂直遗传与基因丢失，在此情况下，相似的 HET 基因理应仍位于相似的核心基因旁。这一预期在近乎相同的基因座间通常成立，但四组谱间比较却发现，高度近缘的 HET 蛋白（序列一致性 73–83%）编码于远缘的核心蛋白（序列一致性 28–55%）旁。这些不一致至少需要三次新的配对事件，其中或是 HET 发生转移，或是核心基因发生转移。由 32 个基因座分别构建的 HET 系统发育树与核心基因系统发育树之间同样存在冲突：尽管两棵树的一致性高于随机预期，但调和两棵树之间的拓扑差异至少需要 13 次子树剪枝-重接（subtree prune-and-regraft）操作。因此，仅靠垂直遗传和基因丢失无法解释 HET 在这些基因座中的分布。

> **局限性与注意事项（Limitations）**：重复配对并不能证实 HET 与 Thoeris 具有共同功能。所有含 HET 的基因座均来自定向检索，而一项基因组调查所获得的 93 个 III 型 Thoeris 基因座中均不含有完整的 HET。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Thoeris 基因座蛋白序列；HET 蛋白序列
- **输入（Inputs）**：来自 132 个 III 型 Thoeris 基因座的 ThcA 和 ThcB4 序列，其中 33 个含有 HET。系统发育树比较及 496 次成对序列一致性比较使用了其中 32 个含 HET 的基因座。
- **方法（Method）**：使用 MAFFT 和 FAMSA 对序列进行比对并修剪，随后利用 IQ-TREE 在两种替换模型（LG+G4 和 LG+C20+F+G4）下推断系统发育树。若分支的 SH-aLRT 支持度低于 80 或超快自展（ultrafast bootstrap）支持度低于 95（在更严格的分析中分别为 90 和 99），则将该分支合并折叠。通过简约法统计获得与丢失事件次数，并根据成对序列一致性以及两棵树之间的剪枝-重接距离来评估新配对事件。
- **输出（Outputs）**：每对基因座之间的序列一致性，以及获得或丢失事件、新配对事件和剪枝-重接操作的最小次数。

</details>

### 证据 3：蛋白序列比对显示，细菌 HET 家族广泛保留了裂解 NAD+ 的 TIR 酶的活性位点残基，包括催化谷氨酸。

研究人员将细菌 HET 与已知可裂解 NAD+ 的 TIR 或 TIR 样结构域（包括动物蛋白 TEP1 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup> 和 SARM1 的结构域）进行了比对。与真菌 HET <sup>[[13]](#ref-13)</sup> 一样，该细菌家族保守保留了一个谷氨酸残基（Glu186），对应于 SARM1 的催化残基。几乎每条序列中都存在该谷氨酸，无论是在与 Thoeris 相关的大型演化支及其近缘成员中（97 条中的 96 条），还是在该家族其余部分中（68 条中的 66 条）。总计有六个保守的 HET 残基对应于 TIR 酶的活性位点，其中 SARM1 共享其中五个，而 TEP1 共享的更少。在这六个残基中，有两个涉及 HET 究竟会将 NAD+ 转化为环状信号分子，还是仅仅将其耗竭。其一是一个色氨酸残基，它是细菌 TIR 酶生成环状产物所必需的 <sup>[[5]](#ref-5)</sup>，但也同样存在于主要水解 NAD+ 的 SARM1 中；另一个是一个精氨酸残基，它是抗噬菌体系统 CBASS 中耗竭 NAD+ 的 TIR 酶的典型特征，但也存在于蜡样芽孢杆菌（<i>Bacillus cereus</i>）中负责生成 Thoeris 信号的 ThsB 中 <sup>[[4]](#ref-4)</sup>。因此，序列比对结果符合 HET 裂解 NAD+ 的机制，但无法区分信号生成与直接耗竭。

> **局限性与注意事项（Limitations）**：HET 也可能作为感应器或接头蛋白而非酶发挥作用，因为许多 TIR 样结构域并不具有催化活性。本文比较的 18 个比对位点未能预测真核生物 TIR 结构域的实测活性 <sup>[[14]](#ref-14)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：细菌 HET 序列比对；真核 TIR 活性数据；ThcA 序列
- **输入（Inputs）**：按参考蛋白 A0ABV7GLV8 编号的细菌 HET 家族比对序列，其中六个保守残基为 Ser44、Tyr45、Asp115、Arg180、Trp182 和 Glu186。比较对象包括 SARM1 TIR 结构域、细菌酶 AbTir、CBASS TIR 效应蛋白、蜡样芽孢杆菌（<i>Bacillus cereus</i>）ThsB、TEP1 的 DUF4062 结构域以及 154 个具有实测活性的真核 TIR 结构域。配体结合口袋比较使用了 131 条 ThcA 序列及 15 个含 HET 的 III 型 Thoeris 谱系。
- **方法（Method）**：基于 AbTir 和 SARM1 中的配体接触位点选取 18 个位置，将 HET 与 TIR 酶进行比对。针对其中 138 个真核结构域，采用受试者工作特征曲线下面积（AUC）对基于这些位点预测活性的效果进行评分。在每个含 HET 的谱系与其最近的不含 HET 的基因座之间，统计 14 个 ThcA 口袋残基处的氨基酸替换数，并以同样分化程度但均不含 HET 的序列对作为对照。
- **输出（Outputs）**：各蛋白家族的活性位点残基、活性预测的 AUC 值以及每个谱系的 ThcA 口袋残基替换数。

</details>

### 证据 4：结构预测将这些保守的 HET 残基聚集在一起，形成类似于 TIR 酶 SARM1 活性位点的空间排布。

为检验是否存在类似 TIR 的活性位点，研究人员将海洋细菌耐盐嗜冷海杆菌（<i>Psychromarinibacter halotolerans</i>）HET 的预测结构叠合至已解析的、可裂解 NAD+ 的 SARM1 TIR 结构域结构上。在与 TIR 酶活性位点对齐的六个保守 HET 残基中，有五个与 SARM1 的相同残基重合，其中 Glu186 与 SARM1 的催化残基 Glu642 重叠（图 1c）。相比之下，八个非 TIR 的 α/β 蛋白各自至多匹配六个残基中的一个（图 1c）。然而，在整体折叠上，这八个非 TIR 蛋白与 SARM1 的相似程度与 HET 大致相当（TM-score 为 0.54–0.67，而 HET 为 0.56）。因此，细菌 HET 具有 TIR 样活性位点的证据在于保守残基的匹配，而非整体折叠相似性。

> **局限性与注意事项（Limitations）**：仅凭预测的活性位点尚不能证明细菌 HET 能够裂解 NAD+。结构预测未能显示 HET 与同一基因座的 Thoeris 蛋白之间发生对接（33 对中 0 对），尽管该测试的效力较弱。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：预测蛋白结构；PDB；AlphaFold DB
- **输入（Inputs）**：耐盐嗜冷海杆菌（<i>Psychromarinibacter halotolerans</i>）HET 及三个细菌同源物的预测结构，以及 SARM1 TIR 结构（PDB 7NAK）。共折叠分析使用了编码于同一基因座的 33 对 HET 与 Thoeris 蛋白。
- **方法（Method）**：利用 ESMFold2 从单条序列预测 HET 结构，并使用 TM-align 将其叠合到 SARM1 TIR 结构域上。HET 的 TM-score 按该结构域的长度（140 个残基）进行归一化。使用 HHsearch 针对 PDB100（2023 年 5 月）以及使用 HHalign 对序列特征谱进行比较。蛋白对在无多序列比对的条件下使用 ESMFold2 进行共折叠，并评估其对接情况。
- **输出（Outputs）**：每个模型的 TM-score 和活性位点残基对应关系，以及每对蛋白之间是否存在预测对接。

</details>

## 潜在后续研究方向

<i>如果某些细菌 HET 结构域在 Thoeris 抗噬菌体防御中裂解 NAD+……</i>

1. **不同的真菌 HET 蛋白是否通过共享的 NAD+ 衍生信使受体来杀伤细胞？** 真菌可能利用类似于细菌和植物免疫的胞内警报信号来排斥不相容菌株。与细菌 HET 一样，真菌 HET 也保留了 TIR 酶的催化谷氨酸；在植物中，这类酶能够产生可与独立受体结合的信号分子 <sup>[[15]](#ref-15)</sup>。HET 也可能只是单纯耗竭 NAD+，但在柄孢壳菌（<i>Podospora anserina</i>）中，抑制不相容性的突变同样能抑制过表达 HET 结构域所引起的细胞死亡 <sup>[[16]](#ref-16)</sup>，暗示存在下游通路。共享受体机制或许能够解释多种多样的识别蛋白如何触发相同的死亡反应。
2. **当噬菌体阻断 Thoeris TIR 酶或其信号分子时，细菌 HET 是否充当备份防线？** 免疫系统可能保留看似冗余的酶类，因为病毒难以同时使它们全部失效。在枯草芽孢杆菌（<i>Bacillus subtilis</i>）中，噬菌体蛋白可以截留激活细菌 Thoeris 的信号分子 <sup>[[17]](#ref-17)</sup>，或抑制另一种防御系统的 TIR 酶 <sup>[[18]](#ref-18)</sup>。HET 至多只是 TIR 的远亲，或许能够逃避此类抑制蛋白，或通过直接耗竭 NAD+ 而无需产生可被截留的信号分子。解答这一问题有助于解释为何 HET 似乎会反复与本已拥有 TIR 蛋白的 Thoeris 系统配对。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Clavé et al. 2024, PLoS Genetics. “het-B allorecognition in *Podospora anserina* is determined by pseudo-allelic interaction of genes encoding a HET and lectin fold domain protein and a PII-like protein.” Characterized the het-B locus of *Podospora anserina* and named a predicted β-sheet-rich domain behind HET (HAD), found only in filamentous fungi. It suggested that HET and TIR might share a mode of action. [Link](https://doi.org/10.1371/journal.pgen.1011114)
2. <a id="ref-2"></a>Uehling et al. 2017, PLoS Pathogens. “Do fungi have an innate immune response? An NLR-based comparison to plant and animal immune systems.” Reviewing fungal NLRs, it reported homology between the fungal HET domain and TIR, and framed NLR-controlled vegetative incompatibility as part of a putative fungal innate immune system. [Link](https://doi.org/10.1371/journal.ppat.1006578)
3. <a id="ref-3"></a>Dyrka et al. 2014, Genome Biology and Evolution. “Diversity and Variability of NOD-Like Receptors in Fungi.” Surveying 198 fungal genomes for NLRs, remote-homology searches linked the HET domain of *Podospora* HET-e1 to bacterial and animal TIR domains across roughly 100 residues. [Link](https://doi.org/10.1093/gbe/evu251)
4. <a id="ref-4"></a>Ofir et al. 2021, Nature. “Antiviral activity of bacterial TIR domains via immune signalling molecules.” Phage infection triggered Thoeris TIR-domain proteins to produce a cyclic ADP-ribose isomer that activated ThsA, which depleted NAD and caused abortive infection. [Link](https://doi.org/10.1038/s41586-021-04098-7)
5. <a id="ref-5"></a>Manik et al. 2022, Science. “Cyclic ADP ribose isomers: Production, chemical structures, and immune signaling.” Determined that TIR-domain NAD+ hydrolysis yields O-glycosidically cyclized cADPR isomers, with 3′cADPR a potent activator of Thoeris ThsA antiphage effector proteins. [Link](https://doi.org/10.1126/science.adc8969)
6. <a id="ref-6"></a>Ka et al. 2020, Nature Communications. “Structural and functional evidence of bacterial antiphage protection by Thoeris defense system via NAD+ degradation.” Purified *Bacillus cereus* ThsB, a monomeric TIR-domain protein, did not cleave NAD+ or ribonucleotides in vitro, whereas ThsA rapidly hydrolyzed NAD+ to nicotinamide and ADPR. [Link](https://doi.org/10.1038/s41467-020-16703-w)
7. <a id="ref-7"></a>Naito et al. 2015, PNAS. “Minimal genomes of mycoplasma-related endobacteria are plastic and contain host-derived genes for sustained life within Glomeromycota.” Found four HET-domain genes in endobacteria of an arbuscular mycorrhizal fungus. [Link](https://doi.org/10.1073/pnas.1501676112)
8. <a id="ref-8"></a>Torres-Cortés et al. 2015, PNAS. “Mosaic genome of endobacteria in arbuscular mycorrhizal fungi: Transkingdom gene transfer in an ancient mycoplasma-fungus association.” Found a HET-domain gene in endobacteria of an arbuscular mycorrhizal fungus. [Link](https://doi.org/10.1073/pnas.1501540112)
9. <a id="ref-9"></a>Yirmiya et al. 2025, bioRxiv (since published in Cell, 2026, doi 10.1016/j.cell.2026.11.001). “Systematic discovery of TIR-based immune signaling systems in bacteria.” Scanning bacterial defense islands identified TIR-based antiphage systems with about 30 predicted effectors, verified 15 new systems, and found Thoeris types producing 2′cADPR or cADPR. [Link](https://doi.org/10.64898/2025.12.03.692087)
10. <a id="ref-10"></a>van den Berg et al. 2024, Cell Host & Microbe. “Bacterial homologs of innate eukaryotic antiviral defenses with anti-phage activity highlight shared evolutionary roots of viral defenses.” Described type III Thoeris in *Pseudomonas aeruginosa*, with core proteins ThcA and ThcB4, a putative nuclease effector domain in ThcB4, and no change in NAD+ during infection. [Link](https://doi.org/10.1016/j.chom.2024.07.007)
11. <a id="ref-11"></a>Osinski et al. 2026, bioRxiv. “TIR-like NADases act in bacterial immunity and the RNA vault.” Showed that the TIR-like DUF4062 domain cleaves NAD+ in a bacterial antiphage system and in human TEP1. [Link](https://doi.org/10.64898/2026.05.01.722283)
12. <a id="ref-12"></a>Oelerich 2024, doctoral thesis abstract, University of Cologne. “Cross-kingdom comparison of HeLo domains and characterisation of novel TIR-like NAD+ hydrolysing enzymes.” Reported earlier that a TIR-like domain of human TEP1 hydrolyzes NAD+, which required a catalytic glutamate. [Link](https://kups.ub.uni-koeln.de/73159/)
13. <a id="ref-13"></a>Wojciechowski et al. 2022, PLoS Computational Biology. “Exploring a diverse world of effector domains and amyloid signaling motifs in fungal NLR proteins.” Surveying fungal NLR N-terminal effector domains, the study described the HET domain as cell-death inducing with remote TIR homology and a conserved functional glutamate. [Link](https://doi.org/10.1371/journal.pcbi.1010787)
14. <a id="ref-14"></a>Hurieva et al. 2026, bioRxiv. “Conserved catalytic activity of immune TIR domains in animals.” Expressed 154 eukaryotic TIR domains in *Escherichia coli* and measured cyclic ADP-ribose isomers in lysates by LC-MS. [Link](https://doi.org/10.64898/2026.04.20.719644)
15. <a id="ref-15"></a>Huang et al. 2022, Science. “Identification and receptor mechanism of TIR-catalyzed small molecules in plant immunity.” Plant TIR proteins made two nucleotides, likely second messengers, whose receptor was a complex of PAD4 with EDS1, a protein required for signaling by TIR immune sensors. [Link](https://doi.org/10.1126/science.abq3297)
16. <a id="ref-16"></a>Paoletti and Clavé 2007, Eukaryotic Cell. “The Fungus-Specific HET Domain Mediates Programmed Cell Death in Podospora anserina.” Overexpressing the isolated HET domain of *het-E* killed *Podospora anserina* cells, and mutations that suppressed incompatibility suppressed this death, whereas inactivating the partner gene *het-C* did not suppress it. [Link](https://doi.org/10.1128/ec.00129-07)
17. <a id="ref-17"></a>Leavitt et al. 2022, Nature. “Viruses inhibit TIR gcADPR signalling to overcome bacterial defence.” Phage Tad1 proteins bound and sequestered the signaling molecule made by TIR proteins, leaving bacterial Thoeris defense inactive. [Link](https://doi.org/10.1038/s41586-022-05375-9)
18. <a id="ref-18"></a>Loyo and Grossman 2025, PLoS Genetics. “A phage-encoded counter-defense inhibits an NAD-degrading anti-phage defense system.” The Nip protein of phage Φ3T bound the TIR domain of *Bacillus subtilis* SpbK, inhibited its NAD+ cleavage, and blocked SpbK-mediated antiphage defense. [Link](https://doi.org/10.1371/journal.pgen.1011551)

## 公开数据来源与 Accession

### Pfam HET 家族

真菌 HET 结构域的特征谱，其同样可匹配该细菌蛋白

**公开 Accession**：[`PF06985`](https://www.ebi.ac.uk/interpro/entry/pfam/PF06985/)

### SARM1 TIR 结构

已解析的 SARM1 TIR 结构域，用于叠合细菌 HET 的预测模型

**公开 Accession**：[`7NAK`](https://www.rcsb.org/structure/7NAK)

### 可培养的 HET 携带菌

携带细菌 HET 的五株可培养海洋细菌的基因组，包括 <i>Psychromarinibacter halotolerans</i>、<i>Algirhabdus cladophorae</i> 和 <i>Poseidonibacter</i> 菌株 A1R12，以及一株作物根际分离株的测序数据

**公开 Accession**：[`GCF_042647705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042647705.1/) · [`GCF_018861145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018861145.1/) · [`GCF_003318235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003318235.1/) · [`GCF_032922545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032922545.1/) · [`GCF_044772865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_044772865.1/) · [`SRR31386517`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31386517)

### 宏基因组 HET 基因座

HET 紧邻 Thoeris 基因的宏基因组组装基因组，在 GTDB 中分类为 <i>Paucimonas</i> 和 <i>Ferruginibacter</i>（在 NCBI 中分别标注为 Burkholderiales bacterium 和 <i>Chitinophaga pinensis</i>）

**公开 Accession**：[`GCA_016177875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016177875.1/) · [`GCA_943373145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943373145.1/)

### 参考 HET 蛋白

携带保守催化位点谷氨酸残基的参考细菌 HET 蛋白

**公开 Accession**：[`A0ABV7GLV8`](https://www.uniprot.org/uniprotkb/A0ABV7GLV8)

### 致谢

关于本文中使用的 Joint Genome Institute 数据：这些测序数据由美国能源部 Joint Genome Institute（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#92 — 单密码子外显子的串联阵列或编码含 HET 细胞死亡结构域真菌蛋白中的可变区段](../../03-splicing/c092/README.zh.md)** ([English](../../03-splicing/c092/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#145 — 在部分细菌和古菌中，类五肽重复序列可能将 RNA 识别与环核苷酸信号转导偶联](../../07-cellular-complexity/c145/README.zh.md)** ([English](../../07-cellular-complexity/c145/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#278 — 细菌防御蛋白可能利用类 ADAR1 结构域感知病毒 Z-DNA](../../07-cellular-complexity/c278/README.zh.md)** ([English](../../07-cellular-complexity/c278/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#166 — 大多数苔藓和部分角苔可能具有由 NLR 融合的半胱天冬酶切割消皮素的类炎症小体模块](../../07-cellular-complexity/c166/README.zh.md)** ([English](../../07-cellular-complexity/c166/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 31.2 KB | `51ee40bcb5deaaa5…` |
| [`figures/ev-neighbours-chart.svg`](./figures/ev-neighbours-chart.svg) | 证据/实验配图 | 20.5 KB | `6054e9cd1c09bbe2…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.1 KB | `8556b9b736f8b7d9…` |

</details>

## 学术引用格式

Claude (2026). *Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/317

```bibtex
@misc{cc_317_2026,
  author = {Claude},
  title = {{Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/317}
}
```
