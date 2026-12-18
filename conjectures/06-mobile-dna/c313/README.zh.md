[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/313)

# 猜想 #313：部分大型 T4 样噬菌体中的数千个蛋白家族可能携带 N 端头部靶向信号

<sub>英文原题：Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals</sub>

> **噬菌体头部的候选分选信号** — 在宏基因组中，原本不相关的噬菌体蛋白共享短前导序列，其中特征最明确的序列以 T4 头部蛋白酶切割的基序结尾。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#313`（`c313`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 质谱数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 4 个数据来源（0 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · Protein targeting · Virology · bacteriophage capsid · protein sorting signals · metagenomics · Large and huge T4-like phages from metagenomes</sub>

## 成立意义

噬菌体可在其头部携带蛋白，并在感染时将其与 DNA 一同注入宿主细胞。在 T4 噬菌体中，少数此类蛋白由一段被称为前导序列（leader）的短 N 端序列引导进入头部。如果该猜想成立，T4 的某些大型近缘噬菌体将以远超 T4 的规模利用前导序列，将其作为众多不相关蛋白的分选信号。病毒由此得以在感染伊始便备妥一组种类广泛的现成蛋白。

## 摘要

短 N 端序列（即前导序列）甚至可以将外源蛋白引导至 T4 <sup>[[1]](#ref-1)</sup> 和 P1 <sup>[[2]](#ref-2)</sup> 噬菌体的头部。在 T4 中，前导序列随后会被头部蛋白酶切除，该蛋白酶同时也切割衣壳蛋白。类似的前导序列也存在于近缘噬菌体中 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，并曾被提出用于装载多种不同的货物蛋白 <sup>[[5]](#ref-5)</sup>。如今，来自大型 T4 样噬菌体的宏基因组重叠群（contig）揭示了多种类型的候选前导序列，根据检索方法的不同，这些序列由约 2,000–2,700 个原本不相关的蛋白家族所共享（图 1a）。特征最明确的前导序列类型均以衣壳蛋白的切割基序 hydrophobic-x-Glu（其中 x 为任意残基）结尾。在其中一种类型的最后一个位点上，Glu 出现了 546 次，而化学性质相近的 Asp 仅出现 2 次；相比之下，在紧邻其下游的位点上，这两种残基的出现频率大致相等（图 1b）。因此，在大型 T4 样噬菌体的多个演化支中，短前导序列可能共同标记了数千个不相关的蛋白家族，促使其被装载入头部（图 1a）。

## 概览主图

![模式图显示噬菌体 T4 将少数携带前导序列的蛋白装载入其头部，而部分大型 T4 样噬菌体在约 2,000–2,700 个不相关蛋白家族上携带可能以同样方式装载的候选前导序列；下方柱状图显示某一前导序列类型以 Glu 而非 Asp 结尾，且以 Glu 结尾的前导序列与 T4 样头部共同出现。](figure.svg)

短 N 端序列（即前导序列）可能共同将数千个蛋白家族引导进入部分大型 T4 样噬菌体的头部。(a) 在 T4 中，头部蛋白酶（带缺口的圆圈）在蛋白装载后切除前导序列（箭头）。在大型近缘噬菌体中，不相关的蛋白家族（不同几何形状；跨越多个演化支共计约 2,000–2,700 个，单个重叠群上最多可达 29 个）共享候选前导序列，它们在装载中的作用以及被蛋白酶切割的过程尚属推测而未经实验验证（虚线）。(b) 一种前导序列类型以 T4 衣壳蛋白的切割基序 hydrophobic-x-Glu（x 代表任意残基）结尾。在 604 个蛋白家族中，该前导序列类型的最后一位点包含 546 个 Glu 和 2 个化学性质相似的 Asp，而紧邻其下游合并统计的对照位点则包含 724 个 Glu 和 741 个 Asp。其余残基已省略。(c) 在 10,227 条含有 T4 样头部基因的宏基因组重叠群中，有 530 条（5.2%）出现两个或以上以 Glu 结尾的前导序列；而在 25,871 条编码另外两种头部类型之一的对照重叠群中，这一现象一次也未出现。

## 计算证据

### 证据 1：宏基因组重叠群揭示了在大型 T4 样噬菌体多个演化支中由数千个不相关蛋白家族共享的短 N 端前导序列。

研究人员通过两种途径检索候选前导序列，即原本不相关的蛋白所共享的 N 端序列。基于序列模式的检索揭示了 10 种锚定于起始密码子的前导序列类型（A–J）。在筛选出的 5,878 条至少含有两个前导序列的重叠群中，A–I 型出现在 2,068 个蛋白家族里，其中部分家族似乎在不同类型之间发生过前导序列的替换。随后新增的 J 型出现在 117 条独立重叠群上的 25 个蛋白家族中。另一项不依赖预设模式且通过人工目视筛选命中结果的独立检索，共发现 2,718 个蛋白家族，其前导序列被判定为与 T4 前导序列一样以 Glu 结尾。这些前导序列构成 36 个序列群，自动化核验在 34 个可检测的序列群中证实了其中 21 个确实以 Glu 结尾。前导序列有时十分丰富，单条重叠群上最多可出现在 29 个蛋白家族中，但它们在噬菌体谱系与基因类别间均呈选择性分布。在噬菌体层面，10,227 条携带 T4 样头部基因的重叠群中有 530 条含有两个及以上以 Glu 结尾的前导序列，而 25,871 条编码另外两种头部之一的对照重叠群中则无一检出（图 1c）。在另一组包含 2,036 个噬菌体基因组及长重叠群的独立数据集中，不依赖模式的统计也得出了一致的对比结果。在该数据集中，对于由 5 个及以上不相关蛋白共享的 N 端序列，在含有 T4 样衣壳蛋白基因的基因组中，122 例中有 52 例以 hydrophobic-x-Glu 结尾；而在既无该基因又无 T4 样蛋白酶基因的基因组中，77 例中仅有 5 例。在基因层面，编码尾部、门户蛋白（portal）、复制及其他若干核心功能的基因极少编码前导序列（2,291 个基因中仅 4 个）。由于在 T4 中前导序列本身即足以介导蛋白装载 <sup>[[1]](#ref-1)</sup>，上述发现将这些携带前导序列的蛋白识别为候选头部货物蛋白。

> **局限性与注意事项（Limitations）**：共享的 N 端序列也可能源于 DNA 复制事件，或承担头部装载以外的功能。携带前导序列的基因并未在头部蛋白酶基因旁富集，且在四个演化支的头部基因附近极为罕见或完全缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组噬菌体重叠群（Metagenomic phage contigs）；其他噬菌体重叠群（Other phage contigs）；对照基因组（Control genomes）
- **输入（Inputs）**：基于模式的检索涵盖了 14,977 条宏基因组重叠群（其中 5,878 条含两个及以上前导序列），针对 J 型另增加 786 条重叠群，并以来自其他噬菌体类群的 8,689 条重叠群和 46 个基因组作为对照。不依赖模式的检索涵盖了 39,641 个携带前导序列的基因、10,227 条含 T4 样头部基因的重叠群、25,871 条含 S78 或 SU10 型头部基因的重叠群以及 82,174 条对照重叠群。针对 T4 所用前导序列类型的进一步检索在 5,050 条重叠群上匹配到 6,571 个蛋白（其中 306 条重叠群含有 T4 样基因）；随后设置的过滤条件共有来自 1,446 个家族的 5,140 个蛋白通过。
- **方法（Method）**：在基于模式的检索中，自定义程序将前导序列模式匹配至基因起始区，并以基因内部位点作为其中九种类型的对照。匹配到的蛋白依据前导序列下游区域按 30% 序列一致性聚类为蛋白家族。若同一条重叠群上的两个基因在核苷酸 −20 至 +45 区间内具有 80% 的一致性而下游序列不相关，则判定该基因起始区 DNA 发生了复制。不依赖模式的检索未使用任何已知的噬菌体基因、蛋白酶或切割位点，共检测到 126 个共享 N 端序列群；其中 42 个被选定为前导序列，并按其最后一个保守残基分类（36 个 Glu、3 个 Ala 和 3 个 Lys）。自动化核验在不考虑氨基酸种类的情况下定位保守区段的终点。
- **输出（Outputs）**：检索结果为每个蛋白分配了前导序列类型和所属蛋白家族，并统计了每条重叠群及每类功能基因中的前导序列数量。

</details>

### 证据 2：序列比对表明，特征最明确的前导序列以 T4 样衣壳蛋白的切割基序结尾。

对于特征最明确的三种前导序列类型（C、H 和 J），其最后一个残基可以独立于检索模式加以确定。这三种类型均以 hydrophobic-x-Glu 结尾，这正是 T4 头部蛋白酶切割衣壳蛋白和前导序列的共同基序。在 604 个蛋白家族中，C 型前导序列的最后一位点由 Glu 占据 546 次，而由 Asp 占据仅 2 次；在 T4 中，Asp 虽允许蛋白装载但会抑制切割 <sup>[[5]](#ref-5)</sup>。在保守性中止的紧邻下游位点，这两种化学性质相近的残基出现频率大致相当（图 1b、图 2）。对 Glu 的偏好同样延伸至 H 型（71 个 Glu，0 个 Asp）以及全部 81 个 J 型蛋白。在不依赖模式的检索中，至少在一条重叠群上存在 T4 样基因的序列群里，共享 N 端同样倾向于以 Glu 结尾（28 个中有 16 个）；而在包含菌毛蛋白（pilin）和信号肽在内的其余序列群中则极少如此（81 个中仅 7 个）。此外，C 型前导序列末端的 Glu 比同一蛋白中的其他 Glu 残基变化更少（非同义分歧度分别为 0.018 与 0.061）。相比之下，在同义位点上，前导序列的分歧度与基因其余部分大致相当，这排除了其作为保守 DNA 元件的可能性。综合来看，这些结果提示末端的 Glu 标记了一个切割位点，从而将这些前导序列与噬菌体头部联系起来。

![序列比对与统计图显示前导序列 C、H 和 J 型均对齐于 T4 头部蛋白酶切割衣壳蛋白的 hydrophobic-x-Glu 基序；柱状图显示它们末位分别为 546、71 和 81 个 Glu 对比 2、0 和 0 个 Asp，而 C 型紧邻下游则出现 724 个 Glu 和 741 个 Asp。](figures/ev-motif-chart.svg)

三种类型的前导序列（一种短 N 端序列）均以 hydrophobic-x-Glu（x 代表任意残基）结尾，即噬菌体 T4 的头部蛋白酶切割衣壳蛋白的基序。上方虚线标示了前导序列所推测但尚未经验证的切割位点。下方柱状图比较了 Glu 与化学性质相似的 Asp 的数量（其余残基已省略）。在前导序列的最后一个位点上，Glu 在 Glu 与 Asp 总数中所占比例在 C 型中为 99.6%（546/548），在 H 型（71/71）和 J 型（81/81）中均为 100%。而在合并统计 C 型前导序列紧邻下游位点的对照中，Glu 的占比为 49.4%（724/1,465）。

> **局限性与注意事项（Limitations）**：仅凭切割基序本身并不足以证实切割发生或蛋白被装载入头部。另外三种前导序列类型在检索模式不限制末端残基的情况下，仅有不到一半的蛋白家族以 Glu 结尾。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组噬菌体重叠群（Metagenomic phage contigs）；其他噬菌体重叠群（Other phage contigs）
- **输入（Inputs）**：C 型（604 个家族）和 H 型（83 个家族）前导序列来自基于模式检索所得的 5,878 条重叠群，J 型（81 个蛋白）来自 117 条独立重叠群。共享 N 端序列群来自不依赖模式的检索。
- **方法（Method）**：自定义程序统计了前导序列最后一位点及紧邻下游位点的残基数量，并以各位点的信息熵衡量保守程度。在不依赖模式的检索中，采用不考虑氨基酸种类的规则来定位保守区段的终点。随后将前导序列密码子的非同义与同义分歧度与同一基因其余部分进行了比较。
- **输出（Outputs）**：该分析给出了每个位点的残基计数与信息熵、各类密码子的分歧度，以及每个共享 N 端序列群的最后一个保守残基。

</details>

### 证据 3：来自某一肠道噬菌体演化支的宏基因组序列提示，其前导序列末端可能与头部蛋白酶及衣壳切割位点发生了协同演化。

某一肠道噬菌体演化支编码了发生变异的头部蛋白酶，由疏水残基取代了 T4 酶的 Arg55 和 Tyr57（共 22 条序列）。衣壳蛋白的预测切割位点也随之不同，在全部 23 条衣壳蛋白前肽（propeptide）中，均由小残基（Ala 或 Gly）取代了 hydrophobic-x-Glu 中的 Glu。在同时包含这两个基因的全部 19 个基因组区域中，上述两项变化均成对出现。如果如所推测的那样，该变异蛋白酶也负责切割前导序列，那么这些前导序列同样应当以小残基结尾（图 3a）。针对这种以 Ala、Ser 或 Cys 结尾的前导序列开展的定向检索匹配到了 181 个蛋白家族。在这些家族中，有 124 个位于依据序列相似性归入该演化支的 111 个区域内（总计 143 个区域；其中 5 个区域可见头部基因，且全部属于该演化支的类型）。在预留的测试序列中，此类前导序列出现在该演化支 9.2% 的基因上，而在保留 Arg55 及以 Glu 结尾之衣壳位点的 Glu 型噬菌体中仅占 0.04%（图 3b）。在该演化支的 13 个完整基因组中也观察到了幅度较小的富集（占基因总数的 2.9%，而 Glu 型噬菌体为 0.20%）。因此，该演化支的前导序列可能连同其衣壳切割位点一起，由 Glu 转换为了小残基。

![模式图显示在某一肠道噬菌体演化支中，疏水残基取代了 T4 头部蛋白酶的 Arg55 和 Tyr57，且小残基在衣壳位点及所推测的前导序列末端取代了 Glu；柱状图显示以 Ala、Ser 或 Cys 结尾的前导序列出现在该演化支预留测试基因的 9.2%，而 Glu 型噬菌体仅为 0.04%（全基因组水平分别为 2.9% 对比 0.20%）。](figures/ev-clade-chart.svg)

在某一肠道噬菌体演化支中，前导序列（一种短 N 端序列）可能与头部蛋白酶及预测的衣壳切割位点发生了协同变化。(a) 疏水残基取代了 T4 蛋白酶的 Arg55 和 Tyr57，而小残基在未经实验验证的切割位点（虚线）前取代了 Glu。(b) 在预留的测试序列中，9.2% 的该演化支基因（13/141）编码以 Ala、Ser 或 Cys 结尾的前导序列，而在保留 Arg55 和以 Glu 结尾之衣壳位点的 Glu 型噬菌体中这一比例仅为 0.04%（2/5,284）。在完整基因组中，两者的相应比例分别为 2.9% 和 0.20%。由于检索过程本身要求这些特定末端，这一对比结果在一定程度上存在循环论证。

> **局限性与注意事项（Limitations）**：前导序列的富集在一定程度上存在循环论证，因为检索模式本身要求以小残基结尾。对该演化支的 13 个基因组进行不依赖模式的检索，未发现由 4 个及以上不相关蛋白共享的以 Ala 或 Ser 结尾的 N 端序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组噬菌体重叠群（Metagenomic phage contigs）
- **输入（Inputs）**：该肠道噬菌体演化支由 13 个完整基因组、22 个头部蛋白酶、23 个衣壳蛋白前肽及 19 个同时包含上述两个基因的基因组区域作为代表。针对第二个演化支（其蛋白酶以 Tyr 取代 Arg55）的检验使用了 IMG/VR 重叠群，并将 Logan 重叠群预留用于测试。
- **方法（Method）**：依据与 T4 头部（前头部，prohead）蛋白酶 gp21 的 Arg55 和 Tyr57 相对应的残基对蛋白酶进行分类。使用相同的以 Ala、Ser 或 Cys 结尾的前导序列模式，对该肠道噬菌体演化支和 Glu 型噬菌体的基因起始区进行评分，且针对该演化支预留序列测试的阈值均已事先设定。对于第二个演化支，通过探索性模式在 72 个以 M-N-[LIFY]-K 起始的不相关蛋白家族中定位了首个 hydrophobic-x-Asp/Glu 基序。
- **输出（Outputs）**：该分析给出了每个基因组区域的蛋白酶类型和衣壳蛋白前肽末端，以及各噬菌体组中携带以 Ala、Ser 或 Cys 结尾的前导序列的基因百分比。

</details>

### 证据 4：两种可培养近缘噬菌体的病毒粒子蛋白质组包含部分携带前导序列的蛋白，但这至多只能为蛋白装载入头部提供微弱证据。

研究人员在已发表的成熟病毒粒子质谱数据中检索了候选货物蛋白，成熟病毒粒子理论上应包含被装载入头部的蛋白。由于大多数前导序列类型来自未培养噬菌体，研究者转而检测了两种可培养近缘噬菌体（均为 Vi01 样噬菌体）的病毒粒子。在第一种噬菌体中，N 端与前导序列匹配度最高的 5 个蛋白中有 4 个在病毒粒子中被检出。在第二种噬菌体中，通过序列比对鉴定出这 4 个蛋白的同源对应蛋白，其中 3 个在病毒粒子中被检出。

> **局限性与注意事项（Limitations）**：在病毒粒子中检出蛋白也可能反映样品污染，而非真正被装载入头部。在另外五个蛋白质组中，与 T4 前导序列宽松匹配的蛋白的检出频率几乎不高于对照组（26 个中检出 7 个，而预期值为 5.3 个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：可培养噬菌体病毒粒子蛋白质组（Cultured phage virion proteomes）
- **输入（Inputs）**：该分析使用了两种可培养 Vi01 样噬菌体的病毒粒子蛋白质组，包含来自第一种噬菌体的 5 个候选蛋白以及第二种噬菌体中其中 4 个蛋白的对应同源蛋白。其余噬菌体包括 Atu_ph07（490 kb）及另外四种，而另外五个蛋白质组则来自三种 T4 近缘噬菌体和两种大型噬菌体。
- **方法（Method）**：对于每种噬菌体，均在质谱于病毒粒子中鉴定的蛋白中检索候选蛋白。第二种噬菌体的检出阈值事先设定，而同源对应蛋白的序列匹配以及其余噬菌体的前导序列判别标准（针对 Atu_ph07 的定制规则及针对其余噬菌体的阈值截断）均属探索性分析。在另外五个蛋白质组中，对照蛋白按分子量大小及预测的晚期启动子进行了匹配。
- **输出（Outputs）**：每个候选蛋白在每种噬菌体的病毒粒子中均被判定为“检出”或“未检出”。

</details>

## 潜在后续研究方向

*如果 N 端前导序列确实在部分大型 T4 样噬菌体中将数千个蛋白家族引导进入头部……*

1. **细菌是否会模拟这些前导序列，将抗病毒酶“偷运”进正在组装的噬菌体头部？** 依赖短标签来装载大量蛋白可能会使病毒面临宿主的蓄意破坏。携带前导序列的宿主核酸酶或许能进入新组装的头部，经头部蛋白酶激活后摧毁包装其中的 DNA。这种装载与激活机制已有先例：哺乳动物抗病毒 APOBEC 酶可被包装进 HIV-1 颗粒 <sup>[[6]](#ref-6)</sup>，且一种细菌防御性核酸酶仅在其伴侣蛋白酶将其激活后才切割 DNA <sup>[[7]](#ref-7)</sup>。若能发现前导序列模拟物，将有望揭示一种在病毒粒子内部发挥作用以保护邻近细菌的免疫机制。
2. **这些噬菌体是否会注入抗 CRISPR 蛋白，使单个病毒颗粒就能攻克具有免疫力的细菌？** 病毒所携带的蛋白可能在任何病毒基因表达之前就决定感染的成败。在具有 CRISPR 免疫的 <i>Pseudomonas aeruginosa</i> 中，仅在入侵后才合成抗 CRISPR 蛋白的噬菌体往往会失败，除非多个噬菌体在同一细胞内协同作用 <sup>[[8]](#ref-8)</sup>。像 T4 那样对 DNA 进行糖基化修饰仅能阻碍部分 CRISPR 系统 <sup>[[9]](#ref-9)</sup>，因此由前导序列携带的货物蛋白中可能包含现成的抗 CRISPR 蛋白，正如 T4 会向 <i>Escherichia coli</i> 注入特定限制性内切酶的抑制剂 <sup>[[10]](#ref-10)</sup> 一样。解答这一问题将有助于阐明这些噬菌体在数量稀少、难以寻获协同伙伴时，是否仍能在免疫细菌群体中传播。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mullaney & Black 1996, Journal of Molecular Biology. “Capsid Targeting Sequence Targets Foreign Proteins into Bacteriophage T4 and Permits Proteolytic Processing.” Showed that a capsid targeting sequence directed foreign proteins into bacteriophage T4 heads and allowed their proteolytic processing there. [Link](https://doi.org/10.1006/jmbi.1996.0470)
2. <a id="ref-2"></a>Gonzales et al. 2022, Viruses. “New Insights into the Structure and Assembly of Bacteriophage P1.” The N-terminal 30 residues of P1 DarB directed a reporter protein to the capsid. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9024508/)
3. <a id="ref-3"></a>Repoila et al. 1994, The EMBO Journal. “Genomic polymorphism in the T‐even bacteriophages.” The study examined genomic polymorphism among the T-even bacteriophages. [Link](https://pubmed.ncbi.nlm.nih.gov/8076614/)
4. <a id="ref-4"></a>Comeau et al. 2007, Virology. “Modular architecture of the T4 phage superfamily: A conserved core genome and a plastic periphery.” Sequenced and compared seven T4-like phages, described a series of novel internal proteins, and reported a T4-like leader, with the protease site, at the start of one gene (ORF081). [Link](https://doi.org/10.1016/j.virol.2006.12.031)
5. <a id="ref-5"></a>Kuhn & Thomas 2022, Viruses. “The Beauty of Bacteriophage T4 Research: Lindsay W. Black and the T4 Head Assembly.” Suggested that the capsid targeting sequence may let T4-like phages incorporate various proteins. [Link](https://doi.org/10.3390/v14040700)
6. <a id="ref-6"></a>Xu et al. 2020, Microorganisms. “The Role of APOBECs in Viral Replication.” Packaging of antiviral APOBEC deaminases into virions was first noted with HIV-1, although packaging was not a prerequisite for viral inhibition. [Link](https://doi.org/10.3390/microorganisms8121899)
7. <a id="ref-7"></a>Tuck et al. 2025, Science. “Recurrent acquisition of nuclease-protease pairs in antiviral immunity.” A nuclease acquired by multiple, otherwise unrelated bacterial antiviral systems was a proenzyme that cleaved DNA only after activation by its partner protease. [Link](https://doi.org/10.1126/science.aea8769)
8. <a id="ref-8"></a>Borges et al. 2018, Cell. “Bacteriophage Cooperation Suppresses CRISPR-Cas3 and Cas9 Immunity.” Against CRISPR immunity in *Pseudomonas aeruginosa*, anti-CRISPR phages failed below a critical population size, succeeding only when multiple genomes contributed a sufficient inhibitor dose to one cell. [Link](https://doi.org/10.1016/j.cell.2018.06.013)
9. <a id="ref-9"></a>Vlot et al. 2017, Nucleic Acids Research. “Bacteriophage DNA glucosylation impairs target DNA binding by type I and II but not by type V CRISPR–Cas effector complexes.” Glucosylation of phage T4 DNA interfered with type I-E and type II-A CRISPR systems, whereas the type V-A nuclease Cas12a still bound and cleaved glucosylated DNA. [Link](https://doi.org/10.1093/nar/gkx1264)
10. <a id="ref-10"></a>Silas et al. 2025, Nature Communications. “Anti-restriction functions of injected phage proteins revealed by peeling back layers of bacterial immunity.” The injected T4 proteins Ip2 and Ip3 inhibited distinct subtypes of type IV restriction endonucleases found in wild *Escherichia coli* strains. [Link](https://doi.org/10.1038/s41467-025-63056-3)

## 公开数据来源与 Accession

### 宏基因组噬菌体重叠群

从宏基因组组装而成的大型及巨型 T4 样噬菌体重叠群，包括肠道噬菌体

### 其他噬菌体重叠群

用作对照比较集的 8,689 条其他噬菌体类群重叠群

### 对照基因组

用作对照比较集的 46 个对照基因组

### 可培养噬菌体病毒粒子蛋白质组

已发表的噬菌体 Sajous1（PMC10892097）和 LIMEstone1（PMC3296691）的病毒粒子蛋白列表

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#311 — 部分细菌的收缩性注射系统可能携带 RNA 聚合酶作为货物](../../07-cellular-complexity/c311/README.zh.md)** ([English](../../07-cellular-complexity/c311/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#65 — 重复的 RSEΦR 基序可能标志着 <i>Omnitrophales</i> 细菌大蛋白中的连接肽或蛋白酶切割位点](../../07-cellular-complexity/c065/README.zh.md)** ([English](../../07-cellular-complexity/c065/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#68 — 部分淡水 T4 样噬菌体可能向宿主核糖体提供自身编码的 16S 核糖体 RNA](../../06-mobile-dna/c068/README.zh.md)** ([English](../../06-mobile-dna/c068/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 45.3 KB | `7cbf04b3572581dd…` |
| [`figures/ev-clade-chart.svg`](./figures/ev-clade-chart.svg) | 证据/实验配图 | 21.8 KB | `9c5a4c5dc3b69f25…` |
| [`figures/ev-motif-chart.svg`](./figures/ev-motif-chart.svg) | 证据/实验配图 | 20.1 KB | `e4215506bebe1544…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.3 KB | `841715ef68a032c2…` |

</details>

## 学术引用格式

Claude (2026). *Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/313

```bibtex
@misc{cc_313_2026,
  author = {Claude},
  title = {{Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/313}
}
```
