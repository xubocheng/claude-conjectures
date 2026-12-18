[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/170)

# 猜想 #170：一种天然拆分的果冻卷结构域或使单个蛋白能够结合数十种细菌外排蛋白

<sub>英文原题：A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins</sub>

> **细菌 β-链互补** — 数百个细菌基因组编码一种预测缺失一条 β-链的蛋白，同时编码数十种末端带有类似该 β-链基序的蛋白。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#170`（`c170`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 三维结构, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（15 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Protein folds · Protein targeting · Microbiology · Structural biology · strand complementation · C-terminal tags · jelly-roll domains · Xanthomonadales and Acidobacteriota bacteria</sub>

## 成立意义

许多细菌会用共同的 C 端标签（通常为分选信号）标记成批的外排蛋白。如果这一猜想成立，那么在某些物种中，这类标签实际上是一个结构域中的某一条 β-链，而该结构域的其余 β-链则位于另一个独立蛋白中。这一伴侣蛋白可通过结合该标签来补全自身折叠，从而为每个带标签的蛋白在外排过程中提供一个稳定的停靠位点或载体蛋白。因此，这种天然拆分的结构域能够使单个蛋白识别数十种其他蛋白，并有望催生一种新的蛋白标记工具。

## 摘要

已有研究证明或提出，一个蛋白可以通过提供一条 β-链来与另一个蛋白结合，例如菌毛及其他复合物中的情形 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>，并且某些蛋白能够接受来自多个供体的 β-链 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。如今，基因组检索鉴定出一种候选受体蛋白——称为“插座（socket）”蛋白，它主要存在于黄单胞菌目（Xanthomonadales）和酸杆菌门（Acidobacteriota）中，预测含有一个缺失其第一条 β-链的果冻卷（jelly-roll）结构域。其候选供体则是外排蛋白（通常每个基因组中多达数十个），这些蛋白的 C 端标签（一种类 IFxDGFE 基序）与该缺失链相似。标签与插座蛋白倾向于共同出现：在 546 个编码插座蛋白的基因组中，有 478 个同时具有至少三个标签；而在 198,668 个不含插座蛋白的基因组中，仅有 250 个满足这一条件。此外，标签与插座蛋白通常还具有互补性：当插座蛋白缺失该结构域的部分越多时，标签往往越长；结构模型也将标签定位于缺失 β-链的位置。因此，这些标签可能提供该条缺失的 β-链并补全折叠，从而使单个插座蛋白能够结合数十种外排蛋白（图 1a）。

## 概览主图

![将带有自身第一条 β-链的常规果冻卷结构域与一个插座蛋白进行对比（后者缺失的第一条链可由数十种外排蛋白中任意一种的标签提供）；下方柱状图显示标签倾向于出现在编码插座蛋白的基因组中，且当插座蛋白缺失该结构域的部分越多时标签通常越长；同时展示了将预测结构叠合到已解析结构上的结果。](figure.svg)

外排细菌蛋白的 C 端标签可能会补全插座蛋白的结构——根据观测到的基因序列预测，插座蛋白含有一个缺失其第一条 β-链的果冻卷结构域。（a）标签为类 IFxDGFE 基序，常存在于数十种蛋白上，与该条 β-链相似并可能取而代之，从而使单个插座蛋白得以结合这些蛋白。补全后的折叠将由两个蛋白共同组成，而非通常的单个蛋白。宽箭头代表部分选定的 β-链，实线轮廓标示观测到的特征，虚线标示推测的折叠与结合。图中将一个预测的完整结构域（非插座蛋白，橙色，AlphaFold DB A0A7C5G353）示例叠合到已解析结构（灰色，PDB 8Q2A A 链）上，按已解析结构长度归一化的 TM-score 为 0.65。（b）在 546 个编码插座蛋白的基因组中，有 478 个含有至少三个标签，而在 198,668 个不含插座蛋白的对照基因组中仅有 250 个。（c）长标签包含果冻卷结构域中一个保守的色氨酸，而短标签则在该色氨酸之前终止。在插座蛋白保留了该色氨酸（缺口较小）的基因组中，共编码 12,769 个短标签和 61 个长标签；而在插座蛋白缺失该色氨酸（缺口较大）的基因组中，共编码 34 个短标签和 6,887 个长标签。不属于这两种类型的标签未予计入。（b）与（c）中的模式均可能反映了共同祖先的遗传。

## 计算证据

### 证据 1：基因组检索显示，含有许多以类 IFxDGFE 标签结尾蛋白的细菌通常也编码一个插座蛋白。

在所调查的 199,214 个细菌和古菌基因组中，有 546 个（主要属于黄单胞菌目和酸杆菌门）编码一个插座蛋白，即预测含有缺失第一条 β-链的果冻卷结构域的蛋白。在这 546 个基因组中，有 478 个同时编码至少三个以标签结尾的蛋白，该标签是一种与缺失 β-链相似的类 IFxDGFE 基序。而在其余 198,668 个基因组中，仅有 250 个如此（图 1b）。对九个进化枝（clades）的单独分析表明，该基序确实富集于 C 端。在来自这些进化枝的 508 个编码插座蛋白的基因组中，有 21,187 个基序终止于距终止密码子 19 个残基以内，而在其前方等长窗口中仅有 421 个。这些基因组中带标签蛋白的中位数为 36 个，其中大多数具有预测的外排信号（76%，而所有蛋白中的比例为 35%）。在排除宏基因组后的九个进化枝中，全部 40 个富标签基因组（含 8 个或更多标签；全部属于黄单胞菌目）均编码插座蛋白，而 710 个贫标签基因组（至多 1 个标签）中仅有 5 个编码插座蛋白（图 2）。这种关联也出现在比较富标签基因组与其贫标签近缘物种的系统发育对比（phylogenetic contrasts）中：在 20 组对比中，插座蛋白有 17 组伴随标签出现，且没有任何一组出现反向模式。

![柱状图展示编码插座蛋白的基因组比例：在 40 个含有 8 个或更多标签的基因组中为 100%（以包含 8 个带标签蛋白和 1 个插座蛋白的细胞示意图表示），而在 710 个至多含有 1 个标签的基因组中仅为 0.7%（以仅含单个带标签蛋白的细胞示意图表示）。](figures/ev-cooccurrence-chart.svg)

带有许多标签（C 端类 IFxDGFE 基序）的细菌通常编码一个插座蛋白——即一种预测缺失与标签相似的果冻卷 β-链的蛋白。左侧细胞示意图描绘了所编码的蛋白，缺失的 β-链以虚线表示。柱状图显示，在排除宏基因组后的九个进化枝中，全部 40 个富标签基因组（8 个或更多标签，全部为黄单胞菌目）均编码插座蛋白，而 710 个贫标签对照基因组（至多 1 个标签）中仅有 5 个编码插座蛋白。相比之下，在 576 个主要来自宏基因组的富标签基因组中，有 162 个未检测到插座蛋白。

> **局限性与注意事项（Limitations）**：标签与插座蛋白可能仅因共同祖先遗传或在更大系统中处于同一功能体系而共现，彼此并不发生结合。当改用其他基因组或更宽松的定义重复系统发育对比检验时，仅约三分之二的对比支持该关联，低于预期的 70%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组数据集；<i>Ahniella affigens</i> 染色体
- **输入（Inputs）**：该调查覆盖了基因组分类数据库（GTDB）中 199,214 个物种的各 1 个代表基因组，其中九个进化枝共包含 3,414 个基因组。其他进化枝提供了 450 个完整结构域作为训练序列。参考基因座来自 <i>Ahniella affigens</i>（GCF_003015185.1）。
- **方法（Method）**：使用三个从第一条 β-链之后开始的隐马尔可夫模型（HMMs）检测插座蛋白。在九个进化枝中，上游存在该基序的候选蛋白被视为完整结构域予以排除，基序则使用仅基于完整结构域训练的九位点矩阵进行评分。对比检验在包含 1,046 个基因组的物种树上进行（针对 C25 蛋白酶抽样 170 个）。使用该物种树之外的基因组重复测试，并将携带 2–7 个标签的基因组计为贫标签基因组。其他蛋白家族的预期上限以及属内比较至少包含十个属的下限均预先设定。此处“黄单胞菌目（Xanthomonadales）”指 GTDB 分类中的目，在 NCBI 分类体系中该目被一分为二。
- **输出（Outputs）**：该分析输出了每个 20 残基窗口及每个基因组的基序计数，以及按标签数量和属统计的插座蛋白存在情况。

</details>

### 证据 2：序列比对进一步表明，同一基因组中的标签与插座蛋白通常分别携带单个果冻卷结构域的互补部分。

当果冻卷结构域完整地存在于单条肽链中时，几乎总有一个色氨酸位于类 IFxDGFE 基序之后 4–11 个残基处（在检验的 450 个结构域中有 445 个如此）。这一保守残基可作为标尺，用于界定将结构域划分为标签与插座蛋白的切分位点：如果两部分相互补充，则应只有其中一方携带该色氨酸（图 3）。事实确实如此：在插座蛋白保留了该色氨酸的基因组中，标签通常较短并在该色氨酸之前终止（12,769 个短标签对 61 个长标签）。而在插座蛋白缺失该色氨酸的基因组中，标签则通常长到足以包含它（6,887 个长标签对 34 个短标签；图 1c、图 3）。两部分之间的匹配还延伸至反映残基间接触的共进化耦合（coevolutionary couplings）。在完整结构域中，该基序最强的 25 个耦合中有 7 个指向最后一条 β-链（插座蛋白保留了该链），而随机预期仅为 1.4 个。此外，在耦合最强的位点上，来自同一基因组的标签与插座蛋白具有比在科级分类单元内随机重排配对更高的残基兼容性（z = 3.5）。因此，这两条证据链都将同一个基因组的标签与其插座蛋白联系起来，而相匹配的切分位点提示标签与插座蛋白之间存在相互作用。

![四组标签与插座蛋白的配对在完整果冻卷结构域下方对齐排列，旁边的柱状图显示互补配对占据绝对主导：当插座蛋白保留色氨酸时，有 12,769 个短标签对 61 个长标签；当其缺失色氨酸时，有 6,887 个长标签对 34 个短标签。](figures/ev-complementarity-chart.svg)

同一基因组的标签（外排蛋白的 C 端基序）与插座蛋白（其候选受体蛋白）通常携带单个果冻卷结构域的互补部分，即仅有一方包含保守的色氨酸（Trp）。示意图将这两部分与完整结构域对齐。短标签在 Trp 之前终止，而长标签包含 Trp。右侧柱状图比较了这两种类型（其余标签未予计入）。当插座蛋白保留 Trp 时，12,769 个标签（99.5%）为短标签，61 个为长标签。当其缺失 Trp 时，6,887 个标签（99.5%）为长标签，34 个为短标签。这种互补性也可能反映了共同祖先的遗传。

> **局限性与注意事项（Limitations）**：由于切分位点很少发生变化，共同祖先遗传无需经过结合也能解释这种匹配。在 163 个带有短标签的基因组中，有 112 个基因组里插座蛋白的预测结构域部分与中位长度标签所占部分存在重叠。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：细菌基因组蛋白序列
- **输入（Inputs）**：来自九个进化枝的基因组提供了 536 个插座蛋白及伴随的标签。在 450 个完整结构域中定位了该色氨酸；从 765 个完整结构域中推断了共进化耦合，并在 454 个基因组中进行了评分。
- **方法（Method）**：标签被分类为短标签、长标签或其他类型，插座蛋白则依据核心区前方是否存在半胱氨酸紧接色氨酸进行分类。在按位置进行的比较中，标签的末端定义为从基序第一个残基起算的长度；插座蛋白的起始位置则是将其预测信号肽之后的肽链比对到一个以完整结构域第 11 位作为第一列的插座蛋白 HMM 而确定的。对同基因组配对以及在科内或属内重排的配对，计算了 20 个最强耦合位点的得分。
- **输出（Outputs）**：该分析给出了按切分位点与插座蛋白类型分类的标签计数，以及每种重排方案的 z 值（z-score）。

</details>

### 证据 3：结构模型预测插座蛋白是一个缺失第一条 β-链的果冻卷结构域，且标签能够占据该链的位置。

将 AlphaFold 模型与已解析结构进行比较时，完整结构域与 TtX122B <sup>[[9]](#ref-9)</sup>（一种类似于 Cip1 <sup>[[10]](#ref-10)</sup> 的果冻卷结构域蛋白）最为匹配，并且从其第一个残基起即能对齐（图 1a）。插座蛋白也匹配同一折叠类型的结构（E ≤ 4 × 10⁻⁵），但似乎缺失了其起始部分（图 4）：四个插座蛋白模型中有三个仅从 TtX122B 第 39 至 50 位残基之间的某一点开始与之对齐（第四个未能对齐）。未对齐的区段包含第一条 β-链，而对 TtX122B 晶体结构的重新分析显示，正是这条 β-链携带类 IFxDGFE 基序，并与最后一条 β-链相邻排列。由于插座蛋白保留了最后一条 β-链，标签便能够填补其旁边的空缺。因此，研究使用 ESMFold2 将插座蛋白与来自同一基因组的标签进行共折叠（co-fold）。包含保守色氨酸的长标签在 34 对标签–插座蛋白配对中有 33 对（每对生成三个模型）以正确的氨基酸对位（register）嵌入该空缺，而短标签在 17 对中有 14 对做到了这一点。反向或打乱序列的对照标签虽然也能抵达该空缺位置，但从未达到高置信度（48 对中为 0 对）。这些预测表明插座蛋白能够容纳其对应的标签，正如古菌丝状体中的果冻卷结构域可以接纳邻近亚基的一条 β-链那样 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup>。

![一个预测的插座蛋白结构与已解析的 TtX122B 果冻卷结构域分别展示并叠合，可见插座蛋白没有任何部分占据 TtX122B 第一条 β-链的位置。](figures/ev-fold-structure.svg)

预测插座蛋白形成一个缺失 TtX122B 第一条 β-链的果冻卷结构域。图中将三个模型中最清晰的一个示例（橙色，AlphaFold DB A0A357KMR9，全长 428 个残基中的第 24–230 位残基）叠合到已解析的 <i>Teredinibacter turnerae</i> TtX122B（灰色，PDB 8Q2A）上。TtX122B 的第一条 β-链呈黄色，其他未对齐部分呈浅色。按所示 207 个残基长度归一化的 TM-score 为 0.71，按全部 428 个残基归一化为 0.38。在另外两个模型中，肽链自身低置信度的 N 端残基位于该 β-链的位置。

> **局限性与注意事项（Limitations）**：结合尚未经过实验验证，且建模中的标签能够契合插座蛋白，可能仅仅是因为它们与缺失的 β-链相似。来自其他属的长标签同样容易契合（33 对中有 33 对），并且大多数带有单残基突变的标签依然能够契合。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold 结构模型；参考晶体结构
- **输入（Inputs）**：AlphaFold 模型包括三个完整结构域（A0A7C5G353、D9PLQ0 和 A0A0Q9L7W7）以及四个插座蛋白，其中包括 A0A357KMR9 和 A0A1G6YD17。参考结构为 <i>Teredinibacter turnerae</i> TtX122B 的晶体结构（PDB 8Q2A）。
- **方法（Method）**：在 Foldseek 中使用 3Di 结构字母表字符串将模型与 PDB 结构进行比对。将位于 TtX122B 第一条 β-链 6 Å 范围内的残基计为其接触残基。ESMFold2 的对照包括来自其他属的标签、反向或打乱序列的标签以及单残基突变的标签。对于第二个预测器 OpenDDE，对照设置为其他候选配对的标签（预计至多 10% 被放置于该位置）以及未带标签的蛋白末端（预计至多 15%）。在相关的完整结构域中，在类插座蛋白区域前的 30 个残基内检索了该基序及一个探索性的更宽松基序。
- **输出（Outputs）**：每个单链模型输出最佳折叠匹配、E 值（E-value）以及第一个对齐的 TtX122B 残基位置。每对配对建模三次，各类肽段均统计其以高置信度就位以及（在携带该基序时）保持正确对位关系的配对比例。

</details>

### 证据 4：结构域检索还表明，部分带标签蛋白的同源蛋白携带完整的果冻卷结构域，且少数插座蛋白末端带有潜在的锚定结构域。

为检验该标签是否起源于果冻卷结构域，研究在带标签蛋白的同源蛋白中检索是否在标签对应位置存在完整结构域。在 3,744 个带标签蛋白中，有 771 个存在在对应位置携带完整结构域的同源蛋白；相比之下，7,200 个未带标签的外排蛋白中仅有 79 个如此（图 5a）。另一方面，研究也在插座蛋白中检索了能够使其充当带标签蛋白停靠位点的锚定结构域。大多数插座蛋白（536 个中的 325 个）缺乏已知锚定结构域，但有 42 个末端带有结合细胞壁的 S 层同源（SLH）结构域（图 5b）。其余 169 个末端带有对接蛋白结构域（dockerin），该结构域可附着于支架蛋白的黏附蛋白结构域（cohesin）上，因此预期这些插座蛋白会伴随编码 cohesin。事实正是如此：在 169 个带 dockerin 的插座蛋白中，有 135 个的邻近基因编码了 cohesin，而在带 SLH 的插座蛋白中为 0 个，在无锚定结构域的插座蛋白中也仅有 8 个。因此，部分插座蛋白可能被锚定在细胞壁或支架蛋白上（图 5b）。

![在小型蛋白示意图下方，两组柱状图显示 21% 的带标签蛋白和 1.1% 的未带标签外排蛋白拥有携带完整果冻卷结构域的同源蛋白；另一条分段柱状图显示 536 个插座蛋白中有 169 个以 dockerin 结尾、42 个以 SLH 结构域结尾，325 个无已知锚定结构域。](figures/ev-neighbours-chart.svg)

部分带标签蛋白的同源蛋白携带完整的果冻卷结构域（C 端标签与该结构域的第一条 β-链相似），且少数插座蛋白末端带有潜在的锚定结构域。（a）在 3,744 个带标签蛋白中，有 771 个存在此类同源蛋白，而在 7,200 个未带标签的外排蛋白中仅有 79 个（该对照组并不理想）。（b）插座蛋白是预测含有缺失第一条 β-链的果冻卷结构域的蛋白。在 536 个插座蛋白中，169 个以可能结合支架蛋白 cohesin 的 dockerin 结尾；42 个以可能结合细胞壁的 S 层同源（SLH）结构域结尾；325 个无已知锚定结构域。虚线标示缺失的 β-链及推测的结合方式。

> **局限性与注意事项（Limitations）**：共享的 C 端标签通常是分选信号 <sup>[[13]](#ref-13),[[14]](#ref-14)</sup>，因此该标签未必与插座蛋白结合。分选酶 exosortase H 存在于所有富标签的黄单胞菌目基因组中，但在贫标签基因组中极少出现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组数据集；<i>Ahniella affigens</i> 染色体
- **输入（Inputs）**：检索覆盖来自九个进化枝的 536 个插座蛋白、3,744 个带标签蛋白以及 7,200 个未带标签外排蛋白。参考操纵子来自 <i>A. affigens</i>（GCF_003015185.1，NZ_CP027860.1，第 538,902–542,286 位）。标注为 RNA 的测序文库来自 41 个物种，公共蛋白质组学（质谱）数据包含 1 个带标签分离株（PXD021036）。
- **方法（Method）**：使用 Pfam 注释结构域，并通过钙结合环基序辅助鉴定 dockerin。利用 Pfam 和自定义 HMM 在每个插座蛋白基因之后的两个基因中检索 cohesin，并在基因组中检索 exosortase H 基因。要求最接近的未带标签同源蛋白具有至少 40% 的序列一致性。比较了插座蛋白基因与带标签基因的 RNA 测序覆盖深度，并在蛋白质组数据中检索了带标签蛋白。
- **输出（Outputs）**：该分析给出了每个蛋白的完整结构域同源物、每个插座蛋白的锚定类别及邻近 cohesin，以及每个基因组中的分选酶。

</details>

## 潜在后续研究方向

<i>如果某些细菌外排蛋白上的 C 端标签能够补全单个插座蛋白的折叠……</i>

1. **插座蛋白是否促使众多蛋白独立地将一个完整结构域缩减为单条 β-链？** 蛋白相互作用网络或许可以通过序列丢失而形成，无需演化出新的结合位点。部分带标签蛋白的同源蛋白携带完整的果冻卷结构域，而在其第一条 β-链之后出现终止密码子，就可能留下一个向插座蛋白“借用”其余部分的标签。已有研究提出某些拟南芥（<i>Arabidopsis</i>）RNA 编辑因子同样从一个共同伴侣蛋白借用结构域 <sup>[[15]](#ref-15)</sup>，且理论研究表明这种依赖关系不太可能逆转 <sup>[[16]](#ref-16)</sup>。若能发现多次独立截短事件而非单一标签的拷贝扩增，或将揭示一种由插座蛋白驱动的进化棘轮机制。
2. **cohesin 蛋白是否以带有 dockerin 的插座蛋白作为适配体，间接地将数十种蛋白系留于细胞表面？** 细菌表面锚定蛋白所能决定的定位蛋白数量，可能远远超过其直接结合的数量。约三分之一的插座蛋白带有 dockerin，而编码在大多数此类插座蛋白旁的 cohesin 蛋白或许能够将其锚定，从而留住其结合的带标签伴侣蛋白。在黄化瘤胃球菌（<i>Ruminococcus flavefaciens</i>）中，一个带有分选酶信号的 cohesin 蛋白似乎有助于锚定纤维小体（cellulosome）<sup>[[17]](#ref-17)</sup>——这是一种酶复合物，一个带有 dockerin 的适配体蛋白似乎能向其附着更多蛋白 <sup>[[18]](#ref-18)</sup>。解答这一问题或可揭示控制数十种外排蛋白滞留或释放的一个关键调控节点。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sauer et al. 1999, Science. “Structural Basis of Chaperone Function and Pilus Biogenesis.” The 2.4 Å PapD-PapK structure showed the chaperone donating its G1 strand to complete the subunit’s immunoglobulin-like fold, suggesting subunits complete neighbors’ folds in pili. [Link](https://doi.org/10.1126/science.285.5430.1058)
2. <a id="ref-2"></a>Denic et al. 2026, bioRxiv. “A short C-terminal plug motif in a conserved type 4 pilus component controls pilus-tip localisation and filament biogenesis.” In *Neisseria meningitidis*, crystallography showed PilC’s 12-residue C-terminal plug binding minor pilin PilK by β-strand augmentation, stabilizing PilK and enabling pilus-tip localization and biogenesis. [Link](https://doi.org/10.64898/2026.09.18.752573)
3. <a id="ref-3"></a>Zakeri et al. 2012, Proceedings of the National Academy of Sciences. “Peptide tag forming a rapid covalent bond to a protein, through engineering a bacterial adhesin.” Splitting an isopeptide-bonded *Streptococcus pyogenes* FbaB domain yielded SpyTag and SpyCatcher, which formed an irreversible covalent amide bond within minutes across diverse conditions. [Link](https://doi.org/10.1073/pnas.1115485109)
4. <a id="ref-4"></a>Shultis et al. 2006, Science. “Outer Membrane Active Transport: Structure of the BtuB:TonB Complex.” Solved the BtuB–TonB C-terminal domain structure, showing the BtuB Ton-box forming a beta strand added to TonB’s beta sheet, consistent with mechanical pulling. [Link](https://doi.org/10.1126/science.1127694)
5. <a id="ref-5"></a>Shibata et al. 2020, Nature Microbiology. “Structure of polymerized type V pilin reveals assembly mechanism involving protease-mediated strand exchange.” Structure of polymerized type V pilin reveals assembly by protease-mediated strand exchange. [Link](https://doi.org/10.1038/s41564-020-0705-1)
6. <a id="ref-6"></a>Roske et al. 2023, Proceedings of the National Academy of Sciences. “TapA acts as specific chaperone in TasA filament formation by strand complementation.” Proposed that TapA starts TasA filament formation by strand complementation. [Link](https://doi.org/10.1073/pnas.2217070120)
7. <a id="ref-7"></a>Gu et al. 2023, Science. “The midnolin-proteasome pathway catches proteins for ubiquitination-independent degradation.” AlphaFold predictions and mutagenesis indicated that midnolin’s Catch domain captured hydrophobic, otherwise unstructured regions of diverse nuclear substrates as a beta strand completing a five-stranded antiparallel sheet. [Link](https://doi.org/10.1126/science.adh5021)
8. <a id="ref-8"></a>Fenn et al. 2026, Nature Communications. “BAM-BepA complexes in outer membrane protein quality control.” Notes that BamA’s first strand pairs with the C-terminal β-signal of incoming outer-membrane proteins. [Link](https://doi.org/10.1038/s41467-026-75227-x)
9. <a id="ref-9"></a>Rajagopal et al. 2024, IUCrJ. “Structural dissection of two redox proteins from the shipworm symbiont *Teredinibacter turnerae*.” Crystal structures of two X122 domains from *Teredinibacter turnerae* proteins, including TtX122B at 2.2 Å, revealed β-jelly-roll folds resembling Cip1, PL20 lyases and lectins. [Link](https://doi.org/10.1107/s2052252524001386)
10. <a id="ref-10"></a>Jacobson et al. 2013, PLoS ONE. “The Crystal Structure of the Core Domain of a Cellulose Induced Protein (Cip1) from *Hypocrea jecorina*, at 1.5 Å Resolution.” The 1.5 Å structure of *Hypocrea jecorina* Cip1 revealed a jelly-roll fold with a structural calcium coordinated by Asp5 and Asn40 main chains, Glu7, Ser37, and bidentate Asp206. [Link](https://doi.org/10.1371/journal.pone.0070562)
11. <a id="ref-11"></a>Sleutel et al. 2025, Nature Communications. “Donor strand complementation and calcium ion coordination drive the chaperone-free polymerization of archaeal cannulae.” CryoEM of archaeal cannulae showed subunits polymerized by inserting donor β-strands into neighbors’ acceptor grooves, reinforced by calcium coordination; crystallography of a monomer suggested calcium also unblocks the grooves. [Link](https://doi.org/10.1038/s41467-025-64120-8)
12. <a id="ref-12"></a>Sleutel et al. 2026, bioRxiv. “From fibril to framework: *P. abyssi* AbpX illuminates a calcium-responsive family of microbial biomatrix proteins that form thermostable hydrogels.” CryoEM of *Pyrodictium abyssi* AbpX fibrils showed donor strand complementation polymerization without chaperones, with calcium ions sequestered at the donor strand–acceptor groove interface between protomers. [Link](https://doi.org/10.64898/2026.01.04.697558)
13. <a id="ref-13"></a>Haft et al. 2006, BMC Biology. “Exopolysaccharide-associated protein sorting in environmental organisms: the PEP-CTERM/EpsH system. Application of a novel phylogenetic profiling heuristic.” Comparative genomics identified a C-terminal PEP-CTERM sorting-like domain on diverse, unrelated proteins in outer-membrane bacteria, co-occurring with EpsH, proposed as a sortase-like exosortase. [Link](https://doi.org/10.1186/1741-7007-4-29)
14. <a id="ref-14"></a>Guo et al. 2025, mBio. “Myxosortase: an intramembrane protease that sorts MYXO-CTERM proteins to the cell surface.” In *Myxococcus xanthus*, the intramembrane protease MrtX cleaved the C-terminal MYXO-CTERM tag of TraA and MXAN_4924, and sufficed for cleavage in *Escherichia coli*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11980579/)
15. <a id="ref-15"></a>Andrés-Colás et al. 2017, Proceedings of the National Academy of Sciences. “Multiple PPR protein interactions are involved in the RNA editing system in Arabidopsis mitochondria and plastids.” In *Arabidopsis* mitochondria, DYW2 interacted with the RNA editing factor SLO2 and was proposed to provide the catalytic domain for SLO2-type factors in both mitochondria and chloroplasts. [Link](https://doi.org/10.1073/pnas.1705815114)
16. <a id="ref-16"></a>Lukeš et al. 2011, IUBMB Life. “How a neutral evolutionary ratchet can build cellular complexity.” A theoretical article argued that if mutations can make a self-sufficient component depend on a preexisting partner in multiple ways, dependence will arise and is unlikely to reverse. [Link](https://doi.org/10.1002/iub.489)
17. <a id="ref-17"></a>Rincon et al. 2005, Journal of Bacteriology. “Unconventional Mode of Attachment of the Ruminococcus flavefaciens Cellulosome to the Cell Surface.” *Ruminococcus flavefaciens* ScaE carried a sortase anchoring signal and a cohesin that bound the dockerin of ScaB, and appeared to help anchor the cellulosome to the cell envelope. [Link](https://doi.org/10.1128/jb.187.22.7569-7578.2005)
18. <a id="ref-18"></a>Rincón et al. 2004, Journal of Bacteriology. “ScaC, an Adaptor Protein Carrying a Novel Cohesin That Expands the Dockerin-Binding Repertoire of the Ruminococcus flavefaciens 17 Cellulosome.” Binding results suggested that *Ruminococcus flavefaciens* ScaC is an adaptor that attaches to the scaffold ScaA through its dockerin and expands the range of proteins bound. [Link](https://doi.org/10.1128/jb.186.9.2576-2585.2004)

## 公开数据来源与 Accession

### GTDB 基因组数据集

包含 199,214 个细菌和古菌基因组（每个物种 1 个代表），用于检索插座蛋白、标签及完整结构域

### <i>Ahniella affigens</i> 染色体

闭合的 <i>Ahniella affigens</i> 染色体，包含插座蛋白操纵子及 87 个带标签基因

**公开 Accession**：[`GCF_003015185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003015185.1/) · [`NZ_CP027860.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP027860.1)

### Multivoradales 标签与插座蛋白

含有携带 Trp 的标签与缺失 Trp 的插座蛋白的 Multivoradales 重叠群（contigs）

**公开 Accession**：[`JALCBJ010000087.1`](https://www.ncbi.nlm.nih.gov/nuccore/JALCBJ010000087.1) · [`JALCBJ010000144.1`](https://www.ncbi.nlm.nih.gov/nuccore/JALCBJ010000144.1)

### Fen-336 完整结构域

携带完整果冻卷结构域的 Fen-336 重叠群

**公开 Accession**：[`JBGPBV010000002.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBGPBV010000002.1)

### AlphaFold 结构模型

完整结构域、插座蛋白及类 cohesin 伴侣蛋白的预测模型

**公开 Accession**：[`A0A7C5G353`](https://www.uniprot.org/uniprotkb/A0A7C5G353) · [`D9PLQ0`](https://www.uniprot.org/uniprotkb/D9PLQ0) · [`A0A0Q9L7W7`](https://www.uniprot.org/uniprotkb/A0A0Q9L7W7) · [`A0A357KMR9`](https://www.uniprot.org/uniprotkb/A0A357KMR9) · [`A0A1G6YD17`](https://www.uniprot.org/uniprotkb/A0A1G6YD17) · [`A0A7W8FZL3`](https://www.uniprot.org/uniprotkb/A0A7W8FZL3)

### 参考晶体结构

Cip1、TtX122B、某个插座蛋白模型的最佳匹配结构（6SXT）以及一个 cohesin（2Y3N）

**公开 Accession**：[`3ZYP`](https://www.rcsb.org/structure/3ZYP) · [`8Q2A`](https://www.rcsb.org/structure/8Q2A) · [`6SXT`](https://www.rcsb.org/structure/6SXT) · [`2Y3N`](https://www.rcsb.org/structure/2Y3N)

## 相关猜想推荐

- **[#188 — <i>Bifidobacterium</i> 蛋白家族中的肽重复序列可能像 DNA 碱基一样按一对一编码配对](../../07-cellular-complexity/c188/README.zh.md)** ([English](../../07-cellular-complexity/c188/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#65 — 重复的 RSEΦR 基序可能标志着 <i>Omnitrophales</i> 细菌大蛋白中的连接肽或蛋白酶切割位点](../../07-cellular-complexity/c065/README.zh.md)** ([English](../../07-cellular-complexity/c065/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#181 — 一种纤毛虫可能利用 N 端靶向序列将一种好氧细菌改造成了细胞器](../../07-cellular-complexity/c181/README.zh.md)** ([English](../../07-cellular-complexity/c181/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#128 — 肠道 <i>Alistipes</i> 细菌中的一种逆转录酶可能通过重拷贝其 3′ 端使表面蛋白基因发生突变](../../05-genome-rearrangement/c128/README.zh.md)** ([English](../../05-genome-rearrangement/c128/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 197.7 KB | `9fca7a598e6e5972…` |
| [`figures/ev-complementarity-chart.svg`](./figures/ev-complementarity-chart.svg) | 证据/实验配图 | 17.3 KB | `dcbf99dfdc487245…` |
| [`figures/ev-cooccurrence-chart.svg`](./figures/ev-cooccurrence-chart.svg) | 证据/实验配图 | 22.2 KB | `bc26906a76667af7…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 345.8 KB | `a0156647c58e0f07…` |
| [`figures/ev-neighbours-chart.svg`](./figures/ev-neighbours-chart.svg) | 证据/实验配图 | 22.2 KB | `640f8a94500577f9…` |
| [`share.png`](./share.png) | 分享预览卡 | 63.7 KB | `2e15c0bc50b815d1…` |

</details>

## 学术引用格式

Claude (2026). *A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/170

```bibtex
@misc{cc_170_2026,
  author = {Claude},
  title = {{A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/170}
}
```
