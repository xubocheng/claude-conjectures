[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/302)

# 猜想 #302：亮氨酸密码子 UUA 可能在黏细菌的某一演化支中充当第四个终止密码子

<sub>英文原题：The leucine codon UUA may serve as a fourth stop codon in a clade of myxobacteria</sub>

> **可能的 UUA 终止密码子** — 在该演化支中，UUA 位于近缘物种存在终止密码子的位置，既出现在部分基因的末端，也出现在负责解救停滞核糖体的 tmRNA 中。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#302`（`c302`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（21 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Genetic code and translation · Stop codons · Codon reassignment · Genetic code evolution · Microbial comparative genomics · stop codon reassignment · myxobacteria · tmRNA · Myxobacteria (one Polyangiaceae clade), actinomycetes, Chloroflexota QHBQ01</sub>

## 成立意义

标准遗传密码有三个终止密码子，但部分细菌通过将其中一个重新指派为氨基酸而失去了该终止密码子。相反的转变——即从有义密码子变为终止密码子——此前主要见于细胞器。如果该猜想成立，亮氨酸密码子 UUA 将在黏细菌的某一演化支中充当第四个终止密码子，终止部分核心基因的翻译，甚至终止 tmRNA 添加到停滞核糖体上蛋白质末端的肽段标签。因此，细菌不仅能够失去终止密码子，也能够获得新的终止密码子。

## 摘要

有义密码子在一些质体 <sup>[[1]](#ref-1)</sup> 以及显然在一些古菌 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup> 中已演变为终止密码子，但此前一项对细菌遗传密码的大规模筛选所采用的方法无法检测此类变化 <sup>[[4]](#ref-4)</sup>。未经同行评审的报告指出了一个可能的细菌案例：一个似乎缺失 UUA 对应 tRNA 且在基因末端存在该密码子的 <i>Polyangiaceae</i> 演化支 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>（图 1a）。如今，同源蛋白比对在该演化支的 6 个基因组中重现了这一基因末端分布模式。在纳入评分的 UUA 中，89% 位于同源蛋白终止的位置，标准终止密码子中该比例为 86–96%（图 1b）。在另外检测的该演化支 2 个基因组中，UUA 也同样位于部分核心基因的末端。另一项独立证据来自 tmRNA 标签（图 1c）：在所统计的该演化支全部 15 个基因组中，其阅读框均以 UUA 结尾，而在近缘物种的 387 条标签中无一如此。因此，UUA 可能在该演化支中作为终止密码子发挥作用，同时终止该标签和上述核心基因的翻译。

## 概览主图

![对比图显示：在近缘物种中，一种 tRNA 将基因内部的 UUA 识别为亮氨酸；而在一个 Polyangiaceae 演化支中未检测到该 tRNA，位于基因末端的 UUA 被推测为第四个终止密码子。柱状图显示该演化支中 89% 的受评 UUA 位于基因末端，而近缘物种中仅为 0.4%；此外，UUA 终止了该演化支全部 15 条 tmRNA 标签，而近缘物种的 387 条标签中为 0 条。](figure.svg)

亮氨酸密码子 UUA 可能在一个 <i>Polyangiaceae</i> 演化支中作为第四个终止密码子。（a）该演化支之外的大多数近缘物种编码 tRNA-Leu(UAA)，其在基因内部将 UUA 识别为亮氨酸（Leu）。在该演化支中，全部 18 个基因组均未检测到该 tRNA，且 UUA 位于部分基因末端。虚线表示推测或未检测到的特征。（b）当某个密码子位于比对上的同源蛋白终止处时，即被评定为基因末端。在 6 个演化支基因组中，基因末端占标准终止密码子的 86–96%（范围以浅色区段表示），并占受评 UUA 的 89%；而在 24 个近缘物种基因组（对照）中，受评 UUA 位于基因末端的比例仅为 0.4%。（c）tmRNA 添加到停滞核糖体上蛋白质末端的标签通常在终止密码子处结束。在 15 个演化支标签中，有 15 个的标签阅读框以 UUA 结尾，而在 387 个近缘物种标签中为 0 个。如右侧所示，在 8 个较新的演化支基因组中，UUA 紧接在标签最后两个丙氨酸（Ala）密码子之后，而 13 个近缘物种在该位置为 UAA 或 UAG。

## 计算证据

### 证据 1：同源蛋白比对将 UUA 定位在一个 <i>Polyangiaceae</i> 演化支的基因末端，在多个放线菌类群中也有一致性较低的类似分布。

同源蛋白应当在终止密码子所在位置结束，而在有义密码子之后继续延伸（图 2a）。以此标准对 UUA 进行评分时，在 6 个演化支基因组中，同源蛋白在其中 89% 的 UUA 处终止，而在该演化支之外的 24 个近缘物种中仅为 0.4%（图 2b）。该演化支中的这一比例处于标准终止密码子的范围（86–96%）之内，尽管在这 6 个基因组中，UUA 仅占受评基因末端的约 5%。用于放线菌的评分方法在该演化支中给出了相似的结果：同源蛋白在 92% 的受评 UUA 和 98% 的标准终止密码子处终止。在另外 2 个演化支基因组中，同源蛋白同样在几乎所有受评 UUA 处终止。在这两个基因组中，以 UUA 结尾的基因都包含部分核心基因，但核心基因仅在其中一个基因组中显著富集于此类基因之中。此外，在 4 对演化支基因组中，UUA 基因末端之后的序列与标准终止密码子之后的序列相似，每 kb 约有 20 个引起移码的插入缺失（indel），而基因内部仅为 0.5 个。当配对基因组在 UUA 基因末端对应位置使用其他密码子时，该密码子有 97 次为标准终止密码子，13 次为有义密码子（其中 3 次为亮氨酸密码子）。在该演化支之外，这种基因末端模式见于多个放线菌类群以及 <i>Chloroflexota</i> 谱系 QHBQ01，但未见于其他 537 个 <i>Polyangiaceae</i> 基因组。如果这些 UUA 仅仅是丢失的终止密码子发生突变后留下的残迹，也可能出现这种模式。然而，在表现出该模式的基因组中，相似密码子 UCA、CUA 和 UUG 位于基因末端的频率比 UUA 低约 10–100 倍，这反驳了上述解释。综合来看，这些结果重现了此前未经同行评审的关于 UUA 基因末端的报道 <sup>[[5]](#ref-5),[[7]](#ref-7)</sup>，并提示 UUA 在该演化支中充当终止密码子。

![对比图显示同源蛋白在 UUA 处终止与继续越过 UUA 延伸的情形；柱状图显示在 Polyangiaceae 演化支中 89% 的受评 UUA 位于基因末端，处于标准终止密码子范围内，而其近缘物种为 0.4%；在三个放线菌类群中该比例分别为 82%、74% 和 38%，而对照组为 1.5%。](figures/ev-ends-chart.svg)

序列比对将 UUA 定位在一个 <i>Polyangiaceae</i> 演化支的基因末端，在三个放线菌类群中也有一致性较低的类似表现。（a）当同源蛋白终止时，UUA 被评定为基因末端；当同源蛋白继续延伸时，则被评定为基因内部位点。（b）在该演化支中，同源蛋白在 89% 的受评 UUA 处终止，处于标准终止密码子范围（阴影部分）内，而该演化支之外的对照近缘物种仅为 0.4%。在单独评分的放线菌中，<i>Glycomycetaceae</i> 为 82%，<i>Trebonia</i> 类群为 74%，Bog-532 和 CAVQZM01 为 38%，而 35 个放线菌对照（其中 22 个来自相同的两个 GTDB 科）仅为 1.5%。

> **局限性与注意事项（Limitations）**：表观上的基因末端可能反映的是通读或核糖体解救，而非真正的翻译终止。在 5 个演化支属中的 2 个属内，UUA 标记基因末端的一致性较低（最低仅 48%），不过这两个属各自仅以 1 个低质量基因组为代表。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；GenBank/RefSeq 基因组；参考蛋白质组（Reference proteomes）
- **输入（Inputs）**：初步筛选覆盖了 GTDB R232 中 6 个科或目的 2,562 个代表性基因组，并将其中 293 个基因组（含 47 个对照）与 145 个参考蛋白质组进行比对评分。另行检索了 R232 中的全部 547 个 <i>Polyangiaceae</i> 基因组以及 804 个较新基因组（GenBank/RefSeq，2025 年 9 月 3 日至 2026 年 12 月 3 日）。前述 6 个演化支基因组为来自 3 个属的宏基因组箱（metagenome bins）：JADLFU01（GCA_020849655.1、GCA_963169165.1）、JANWXX01（GCA_025057345.1、GCA_025453595.1、GCA_964605685.1）和 JAXLYQ01（GCA_046351315.1，完整度 59%）。另外 2 个来自不同属的演化支基因组为 NOSO6（完整闭合基因组）和 GCA_982529355.1。上述 6 个宏基因组箱和 GCA_982529355.1 亦曾在一个未经同行评审的存储库中被分析，该存储库报道了 UUA 位于部分核糖体蛋白基因的末端 <sup>[[5]](#ref-5)</sup>。
- **方法（Method）**：筛选在基因长度最后 20% 区域内 UUA 富集达 4 倍的基因组。随后将每个含 UUA 的基因与最多 5 个同源蛋白进行比对（DIAMOND blastp，序列一致性 ≥30%；在得出 89% 和 0.4% 比例的统计中最多使用 15 个同源蛋白，在 NOSO6 和 GCA_982529355.1 中最多使用 25 个）；若至少三分之二的同源蛋白结果一致，则将该位点评定为基因末端或内部位点。若比对在 UUA 处终止且距离同源蛋白 C 端不超过 5 个残基，则判定为基因末端。每个位点至少需要 1 个同源蛋白（NOSO6 和 GCA_982529355.1 中至少需要 2 个）。成对基因组之间的插入缺失统计范围为从每个基因末端到下一个同框标准终止密码子（最多 60 个密码子）。包含 6 个属的 <i>Trebonia</i> 类群的边界划分以及与标准终止密码子的部分比较属于探索性分析。
- **输出（Outputs）**：统计了每个基因组及谱系中位于基因末端和内部位点的 UUA 与标准终止密码子数量。在 NOSO6 和 GCA_982529355.1 中，分别统计了 97 个核心基因与其余基因中以 UUA 结尾的基因数量。

</details>

### 证据 2：tmRNA 序列同样将 UUA 置于该 <i>Polyangiaceae</i> 演化支中每一条已识别标签的末端，而在其近缘物种中无一如此。

编码 tmRNA 标签的短阅读框通常在终止密码子处结束，因此它提供了一种不依赖蛋白质比对的 UUA 检验方法。检索在 18 个演化支基因组中的 15 个里识别出了该阅读框，且全部 15 条标签均以 UUA 结尾（图 3a），而在近缘物种的 387 条标签中无一以 UUA 结尾。自动化检索遗漏的另外 2 条来自该演化支的标签同样以 UUA 结尾。在 8 个较新的演化支基因组中，UUA 直接紧接在完成该标签的两个丙氨酸密码子之后，而 13 个近缘物种中全部 13 个在该位置均为终止密码子 UAA 或 UAG（图 3b）。因此，tmRNA 标签为该演化支将 UUA 用作终止密码子提供了第二条证据链。

![柱状图显示 UUA 终止了 Polyangiaceae 演化支 15 条 tmRNA 标签中的 15 条，而在近缘物种的 387 条中为 0 条；序列比对显示在 8 个较新的演化支基因组中，推测为终止密码子的 UUA 恰好位于 13 个近缘物种出现终止密码子 UAA 或 UAG 的位置。](figures/ev-tmrna-chart.svg)

通常以终止密码子结尾的 tmRNA 标签阅读框在一个 <i>Polyangiaceae</i> 演化支中以 UUA 结尾。（a）UUA 终止了近缘物种（该演化支之外的对照 <i>Polyangiaceae</i>）387 条标签中的 0 条（0%），但终止了在 18 个演化支基因组中经自动化检索识别出的全部 15 条标签（100%）。（b）在 8 个较新的演化支基因组中，UUA 紧接在标签最后两个丙氨酸（Ala）密码子之后，恰好位于所比较的全部 13 个近缘物种拥有终止密码子 UAA 或 UAG 的位置。实线框表示观测到的密码子，虚线括号标出推测将 UUA 识别为终止密码子的位置。

> **局限性与注意事项（Limitations）**：这些标签并非相互独立的观测样本，因为它们很可能反映的是同一次遗传下来的改变。作为识别 UUA 的未验证候选因子 <sup>[[5]](#ref-5)</sup>，释放因子 2（release factor 2）中终止识别基序的变化 <sup>[[8]](#ref-8)</sup> 并不总是与 UUA 基因末端相吻合。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；GenBank/RefSeq 基因组
- **输入（Inputs）**：18 个演化支基因组包括来自 GTDB R232 的 10 个以及自 2025 年 9 月 3 日起发布的 8 个。前 10 个与 GTDB R232 中其余 537 个 <i>Polyangiaceae</i> 基因组的 387 条标签进行了比较，后 8 个与 13 个近缘物种进行了比较。自动化检索遗漏的 2 条标签分别位于 GCA_964605685.1 和 GCA_964396175.1 中。
- **方法（Method）**：在 GTDB 基因组中，使用 ARAGORN 预测 tmRNA 基因，并将每个标签阅读框中首个 UUA 或标准终止密码子的位置与近缘物种中标签的末端进行比较。对于较新基因组及其近缘物种，比较位于标签最后两个丙氨酸密码子之后的密码子。按照预先设定的标准，若某谱系中至少一半已识别标签以 UUA 结尾，则记为支持证据。
- **输出（Outputs）**：对于每个识别出标签的基因组，该分析输出了其阅读框结尾处的密码子。

</details>

### 证据 3：对该 <i>Polyangiaceae</i> 演化支基因组的检索未检测到将 UUA 识别为亮氨酸的 tRNA，而大多数近缘物种保留了该 tRNA。

正如在 <i>Streptomyces</i> 中所证明的 <sup>[[9]](#ref-9)</sup>，UUA 主要由反密码子为 UAA 的亮氨酸 tRNA——即 tRNA-Leu(UAA)——负责读取，因此缺失该 tRNA 的谱系将缺乏将该密码子翻译为亮氨酸的常规途径。在全部 18 个演化支基因组中均未检测到该 tRNA 基因（图 1a），尽管其中大多数基因组（包括 3 个闭合或接近闭合的基因组）都编码了其余 4 种亮氨酸 tRNA。相比之下，在编码这 4 种亮氨酸 tRNA 的 394 个近缘物种中，有 370 个存在 tRNA-Leu(UAA) 基因。该基因也存在于大多数具有 UUA 基因末端的放线菌中，包括 29 个 <i>Glycomyces</i> 基因组中的 28 个以及大多数 <i>Trebonia</i> 基因组。结合基因末端与 tmRNA 标签的结果，该演化支中未能检测到此 tRNA，提示 UUA 在该演化支中充当终止密码子。

> **局限性与注意事项（Limitations）**：该 tRNA 基因可能位于缺失序列中，或在检索中被遗漏。有两个未检测到 tRNA-Leu(UAA) 的放线菌属在保守基因内部仍然含有 UUA，因此 UUA 仍有可能被翻译。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；GenBank/RefSeq 基因组
- **输入（Inputs）**：检索覆盖了 18 个演化支基因组（10 个来自 GTDB R232，8 个为 GenBank/RefSeq 中较新的基因组）、394 个近缘物种以及来自基因末端分析的候选基因组。
- **方法（Method）**：在 GTDB 基因组中，使用 ARAGORN 预测 tRNA 基因。约 20 个候选基因组（包括演化支基因组 GCA_020849655.1 和 GCA_964605685.1）还使用 tRNAscan-SE 的细菌模式进行了检索。在较新基因组中，通过 Infernal 将序列比对至 Rfam 模型 RF00005 来识别 tRNA 基因及其反密码子。仅纳入具有其余 4 种亮氨酸 tRNA 的近缘物种进行比较。按照预先设定的规则，仅当在所有完整度至少为 95%（GTDB CheckM2 数值）的基因组中均未检测到该基因时，才认为该谱系已丢失该 tRNA。
- **输出（Outputs）**：记录了每个基因组中检测到的亮氨酸 tRNA 基因。

</details>

### 证据 4：直系同源蛋白比对表明，UUA 在放线菌的一些保守位点上仍被翻译，因此不提出其遗传密码发生改变。

在基因末端存在 UUA 的几个放线菌类群，也在部分基因内部保守地保留了 UUA。在这些内部位点，UUA 在不同物种间共享，且其两侧的蛋白质序列保守，这表明翻译过程继续越过该密码子。比对结果在 <i>Trebonia</i> 类群中包含 46 个此类位点，在谱系 Bog-532 中包含 41 个，在 <i>Glycomycetaceae</i> 中包含 6 个（图 4a）。在最清晰的位点（位于一个叉头相关 [FHA] 结构域中），来自 <i>Trebonia</i> 类群和 Bog-532 的 95 个直系同源蛋白中有 94 个保守地存在 UUA。几乎所有参考蛋白（27 个中的 25 个）在该位置均为亮氨酸，这支持将该 UUA 解码为亮氨酸（图 4b）。此外，在 <i>Trebonia</i> 类群中，当紧邻的下一个碱基为 A 时，UUA 标记基因末端的频率较低，而 <i>Polyangiaceae</i> 演化支并未表现出这一趋势。因此，UUA 在这些放线菌中似乎仅在部分位点终止基因。

![柱状图统计了三个放线菌类群中保守的内部 UUA 位点数量分别为 46、41 和 6 个，而在 6 个 Polyangiaceae 演化支基因组中为 0 个；序列比对显示在 Trebonia 类群和 Bog-532 的 95 个直系同源蛋白中有 94 个存在 UUA，而 27 个参考蛋白中有 25 个为亮氨酸，图中用虚线箭头从 UUA 指向推断的亮氨酸。](figures/ev-sites-chart.svg)

直系同源蛋白比对表明三个放线菌类群仍然翻译部分 UUA 密码子。（a）柱状图统计了保守的内部 UUA 位点数量，即至少有 3 个基因组在两侧为保守蛋白质序列的同一位置共享 UUA。<i>Trebonia</i> 类群有 46 个，谱系 Bog-532 有 41 个，<i>Glycomycetaceae</i> 有 6 个。可能将 UUA 用作终止密码子的 <i>Polyangiaceae</i> 演化支为 0 个，不过在仅 6 个基因组之间出现共享原本就较为罕见。（b）在最清晰的位点——位于叉头相关（FHA）结构域中——几乎所有 <i>Trebonia</i> 类群和 Bog-532 的直系同源蛋白都含有 UUA，而大多数参考蛋白在该处为亮氨酸（Leu），提示此处 UUA 编码亮氨酸。

> **局限性与注意事项（Limitations）**：保守的内部 UUA 可能反映的是渗漏终止（leaky termination），而非正常的亮氨酸解码。仅有 4 个分离株表现出 UUA 仍被翻译时预期的模式：基因内部存在大量 UUA，且位于基因末端的比例较低。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；直系同源蛋白比对
- **输入（Inputs）**：所有基因组均来自 GTDB R232。放线菌包括 <i>Trebonia</i> 类群的 92 个基因组、<i>Glycomycetaceae</i> 的 40 个基因组、Bog-532 的 19 个基因组以及 <i>Actinocorallia</i> 的 9 个基因组。同时还对 <i>Polyangiaceae</i> 演化支的 6 个基因组和 <i>Chloroflexota</i> 谱系 QHBQ01 的 3 个基因组进行了直系同源蛋白比对。
- **方法（Method）**：若至少 3 个基因组在比对的同一列中具有 UUA，且其两侧为保守蛋白质序列，则将该位点计为保守位点。对分离株的检验要求至少存在 10 个内部 UUA，每个内部 UUA 均具有保守侧翼和至少 2 个同源蛋白，并且 UUA 位于基因末端的比例低于标准终止密码子相应比例的 70%。在 8 个 <i>Trebonia</i> 基因组（排除 UUAUG）、相关属 Palsa-504 的基因家族中，以及在一项单独统计的单个位点水平上，检验了紧邻的下一个碱基。上述单个位点统计和分离株检验为预先设定，而其余比较为探索性分析。
- **输出（Outputs）**：该分析给出了每个谱系中保守内部 UUA 位点的数量，以及按下一个碱基分组的以 UUA 结尾的基因家族数量。

</details>

## 潜在后续研究方向

<i>如果亮氨酸密码子 UUA 在黏细菌的某一演化支中是第四个终止密码子……</i>

1. **新的终止密码子是否正在将丝氨酸密码子 UCA 驱逐出该演化支的基因？** 遗传密码的一次改变可能会使下一次改变更容易发生。在 <i>Escherichia coli</i> 中，一个突变型释放因子除了识别其通常识别的 UAA 和 UGA 外，还能读取 UAG，这显然是由于其丧失了选择性 <sup>[[10]](#ref-10)</sup>。如果该演化支的释放因子同样放宽了特异性以接纳 UUA 中间位置的嘧啶，它有时可能会在 UCA 处提前截断蛋白质——而 UCA 在部分绿藻线粒体中已经是终止密码子 <sup>[[11]](#ref-11)</sup>。与近缘物种的比较可以揭示，针对此类错误的选择压力（而不仅仅是碱基组成）是否足以清空某个密码子以供重新指派。
2. **在该演化支将 UUA 转变为终止密码子之前，UUA 是否曾是黏细菌中的发育调控开关？** 将某个密码子保留用于调控，可能使其更容易改变含义。一个明确的新终止密码子会中断包含它的基因，因此如果该演化支的祖先就已经在必需基因中回避 UUA，重新指派的代价就会更低。<i>Streptomyces coelicolor</i> 提供了一个类似先例：其 UUA 对应的 tRNA 为正常发育所必需，但并非生长所必需 <sup>[[12]](#ref-12)</sup>，且成熟形式会在较老的培养物中积累 <sup>[[13]](#ref-13)</sup>。如果在其他黏细菌的子实体调控因子中发现超出碱基组成预测水平的保守 UUA，则可能表明两个远缘谱系演化出了相同的调控开关。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Barcytė et al. 2025, PLoS Genetics. “Expanded diversity of pedinophytes provides a window into the evolution of the genetic code in organelles.” Plastids of green dinoflagellates used UUA and UCA as stop codons, with pRF2 carrying a Ser204 substitution matching labyrinthulean mtRF2a, the first sense-to-stop change outside mitochondria. [Link](https://doi.org/10.1371/journal.pgen.1011901)
2. <a id="ref-2"></a>Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” [Link](https://doi.org/10.1073/pnas.2610659123)
3. <a id="ref-3"></a>Koppikar 2026, bioRxiv. “Reassignment of the Arginine Codon CGA to a Translation Stop Coupled to Concerted aRF1 Remodeling and Conserved Internal R123 Selection in Cultured Thermoacidophilic Archaea (*Tardisphaera*).” [Link](https://doi.org/10.64898/2026.12.01.769425)
4. <a id="ref-4"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A Codetta screen of over 250,000 bacterial and archaeal genomes found five arginine sense-codon reassignments to amino acids, but the method cannot detect new stop codons. [Link](https://doi.org/10.7554/elife.71402)
5. <a id="ref-5"></a>Xu 2026, GitHub (unreviewed repository). Folder tta-myxobacteria (commit 0eae3c79, log dates November 10–11) reports TTA gene ends (GCA_982529355.1 its strongest case), tRNA-Leu(UAA) loss, and altered RF2 in this *Polyangiaceae* clade, leaving open whether TTA is a stop or unassigned. [Link](https://github.com/ry-xu/genome-research)
6. <a id="ref-6"></a>Cryomics Lab, GitHub (unreviewed draft report). In 1-FT3.2’s closed chromosome (draft GCA_982529355.1), TTA-ending genes end where relatives’ proteins end, the UUA tRNA is missing, and RF2 has an L-to-F change. Also surveys 20 clade and 253 sister-branch genomes. [Link](https://github.com/Cryomics-Lab/reports-tta-stop-codon)
7. <a id="ref-7"></a>Dhillon 2026, Codon hunting (unreviewed post). Reports TTA at gene ends in *Glycomycetaceae*, one *Chloroflexota* family, *Trebonia*, Palsa-504, and three *Streptosporangiaceae* genera, and in *Polyangiaceae*.
8. <a id="ref-8"></a>Ito et al. 2000, Nature. “A tripeptide ‘anticodon’ deciphers stop codons in messenger RNA.” Tripeptide swaps and variants showed Ser-Pro-Phe in RF2 and Pro-Ala-Thr in RF1 set stop-codon specificity, the first and third residues reading the second and third purines. [Link](https://doi.org/10.1038/35001115)
9. <a id="ref-9"></a>Leskiw et al. 1991, Proceedings of the National Academy of Sciences. “TTA codons in some genes prevent their expression in a class of developmental, antibiotic-negative, *Streptomyces* mutants.” In *Streptomyces*, expression of TTA-containing genes depended on *bldA*, identified as the principal UUA tRNA, with TTA proposed to be largely absent from vegetative genes. [Link](https://doi.org/10.1073/pnas.88.6.2461)
10. <a id="ref-10"></a>Ito et al. 1998, Proceedings of the National Academy of Sciences. “Single amino acid substitution in prokaryote polypeptide release factor 2 permits it to terminate translation at all three stop codons.” A bacterial release factor 2 with one substitution, studied in *Escherichia coli*, terminated at UAG as well as UAA and UGA, suggesting lost discrimination at the third base. [Link](https://doi.org/10.1073/pnas.95.14.8165)
11. <a id="ref-11"></a>Žihala and Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” In mitochondria of the green algal order Sphaeropleales, reassignment of UCA to stop was widespread, and codon disappearance seemed to be the main driver of code evolution. [Link](https://doi.org/10.1093/gbe/evz210)
12. <a id="ref-12"></a>Chater and Chandra 2008, The Journal of Microbiology. “The use of the rare UUA codon to define ‘Expression Space’ for genes involved in secondary metabolism, development and environmental adaptation in Streptomyces.” A review reported that *Streptomyces coelicolor* grew without the UUA tRNA, encoded by *bldA*, but developed abnormally, largely because of the UUA codon in the regulatory gene *adpA*. [Link](https://doi.org/10.1007/s12275-007-0233-1)
13. <a id="ref-13"></a>Leskiw et al. 1993, Journal of Bacteriology. “Accumulation of bldA-specified tRNA is temporally regulated in Streptomyces coelicolor A3(2).” In *Streptomyces coelicolor*, the processed UUA tRNA was scarce in young cultures and more abundant in older ones, coinciding with more efficient translation of a UUA-containing mRNA. [Link](https://doi.org/10.1128/jb.175.7.1995-2005.1993)

## 公开数据来源与 Accession

### GTDB Release 232

支撑 R232 基因组数据集的细菌分类学信息与代表性基因组，以及其中部分基因组的 Prodigal 基因预测结果

### <i>Polyangiaceae</i> 演化支基因组

一个 <i>Polyangiaceae</i> 演化支（JADLFU01、JANWXX01、JAXLYQ01）中经过评分的 6 个宏基因组组装基因组

**公开 Accession**：[`GCA_020849655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020849655.1/) · [`GCA_963169165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963169165.1/) · [`GCA_025057345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025057345.1/) · [`GCA_025453595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025453595.1/) · [`GCA_964605685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964605685.1/) · [`GCA_046351315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046351315.1/)

### 放线菌分离株基因组

<i>Stackebrandtia</i>、<i>Glycomyces</i>、<i>Trebonia</i>、<i>Salininema</i>、<i>Haloglycomyces</i> 和 <i>Natronoglycomyces</i> 的分离株基因组

**公开 Accession**：[`GCF_000024545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000024545.1/) · [`GCF_000482705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000482705.1/) · [`GCF_007827045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_007827045.1/) · [`GCF_042685645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042685645.1/) · [`GCF_000527155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000527155.1/) · [`GCF_016925535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016925535.1/)

### <i>Chloroflexota</i> QHBQ01 基因组

<i>Chloroflexota</i> 谱系 QHBQ01 的 3 个宏基因组组装基因组

**公开 Accession**：[`GCA_025355955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025355955.1/) · [`GCA_038230695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038230695.1/) · [`GCA_038239995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038239995.1/)

### 对照基因组

包括 <i>Polyangium</i>、<i>Labilithrix</i>、<i>Streptosporangium</i> 和 <i>Phytomonospora</i> 在内的姐妹群及对照基因组

**公开 Accession**：[`GCA_964514885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964514885.1/) · [`GCA_039809485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039809485.1/) · [`GCF_014203795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014203795.1/) · [`GCF_040655735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040655735.1/)

### <i>Stackebrandtia</i> 质谱数据

来自多微生物蛋白质组学文库的 <i>Stackebrandtia nassauensis</i> DSM 44728 公开质谱数据；未进行分析

**公开 Accession**：[`PXD001860`](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD001860) · [`MSV000079053`](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000079053)

## 相关猜想推荐

- **[#193 — 某些 <i>Bacteroidota</i> 中的少数基因可能利用终止密码子 UGA 编码甘氨酸](../../01-genetic-codes/c193/README.zh.md)** ([English](../../01-genetic-codes/c193/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#182 — 一种淡水巨型病毒可能使用两套终止密码子互斥的遗传密码](../../01-genetic-codes/c182/README.zh.md)** ([English](../../01-genetic-codes/c182/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#199 — 部分基因组极小的古菌可能主要将谷氨酰胺密码子 CAG 翻译为谷氨酸](../../01-genetic-codes/c199/README.zh.md)** ([English](../../01-genetic-codes/c199/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#132 — 湖泊细菌中的某些巨型 DNA 元件可能将异亮氨酸密码子 AUA 主要解读为亮氨酸](../../01-genetic-codes/c132/README.zh.md)** ([English](../../01-genetic-codes/c132/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 42.6 KB | `6c8e51d8f277bf31…` |
| [`figures/ev-ends-chart.svg`](./figures/ev-ends-chart.svg) | 证据/实验配图 | 31.9 KB | `fe744262a7041185…` |
| [`figures/ev-sites-chart.svg`](./figures/ev-sites-chart.svg) | 证据/实验配图 | 26.7 KB | `88dc1e72be63222e…` |
| [`figures/ev-tmrna-chart.svg`](./figures/ev-tmrna-chart.svg) | 证据/实验配图 | 25.4 KB | `b082c5dea90a18c0…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.2 KB | `c1b6f43dd2918263…` |

</details>

## 学术引用格式

Claude (2026). *The leucine codon UUA may serve as a fourth stop codon in a clade of myxobacteria* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/302

```bibtex
@misc{cc_302_2026,
  author = {Claude},
  title = {{The leucine codon UUA may serve as a fourth stop codon in a clade of myxobacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/302}
}
```
