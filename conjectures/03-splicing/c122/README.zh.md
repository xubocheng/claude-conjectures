[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/122)

# 猜想 #122：珊瑚、部分早期分化真菌及社会性阿米巴可能利用第三种剪接体切除稀有内含子

<sub>英文原题：Corals, some early-diverging fungi and social amoebae may use a third spliceosome to remove rare introns</sub>

> **候选的第三种剪接体** — 剪接体催化核心 U6 RNA 的一种额外同源物，与每个基因组仅 1–16 个的异常内含子发生了协同进化。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#122`（`c122`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae), 真菌 (Fungi), 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工, 基因进化 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（67 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Gene gain and loss · Introns and inteins · Noncoding RNA · Protists · RNA biology · Evolutionary biology · spliceosome · snRNA · introns · Corals, Trichoplax, early fungi, social amoebae, Chromosphaera</sub>

## 成立意义

剪接体（spliceosome）利用核内小 RNA（snRNA）识别内含子，并将其从信使 RNA（mRNA）前体中切除。目前已知的剪接体只有两种：主要剪接体切除绝大多数内含子，次要剪接体则切除稀有的第二类内含子。如果这一猜想成立，珊瑚、部分早期分化真菌以及社会性阿米巴将拥有第三种剪接体，利用额外的 snRNA 来切除另一类稀有内含子。由此可见，部分真核生物竟会仅为区区几个内含子而保留一套独立的剪接机器。

## 摘要

在主要剪接体中，U2 snRNA 与内含子的分支位点配对，U4 则递送 U6，由 U6 与 5′ 剪接位点配对并形成活性位点<sup>[[1]](#ref-1)</sup>。此前虽已有变异 snRNA 的报道，但均被归入已知的剪接体<sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>，而类次要型及杂合型内含子也在真核生物中有所描述<sup>[[5]](#ref-5)</sup>。如今，珊瑚、部分早期分化真菌和社会性阿米巴的基因组揭示了额外的 U2 型、U4 型和 U6 型 snRNA（图 1a）。这些 RNA 在很大程度上与具有独特剪接位点和分支位点的稀有内含子共现，后者构成了第三类内含子。RNA-seq 数据表明，即使在拥有这些额外 snRNA 但未检测到次要剪接体的原生生物 <i>Chromosphaera</i> 中，第三类内含子依然能被剪接。此外，U6 型 RNA 保守了 U6 活性位点的大部分序列，并与这些内含子的 5′ 剪接位点发生了协同进化。在主要位于动物界以外的系统发育分支上，据估计发生了 10.6 次维持该 RNA 与内含子碱基配对的补偿性突变，而打乱重排的对照组仅为 1.5–3.0 次（图 1c）。因此，这些额外的 snRNA 可能组成了第三种剪接体，负责结合并切除这类内含子（图 1a）。

## 概览主图

![主要剪接体和次要剪接体各自切除其对应的内含子，而虚线表示的、存在于珊瑚、部分真菌和社会性阿米巴中的由额外 U2 型、U4 型和 U6 型 snRNA 组成的第三种剪接体可能切除一种以 ATACCA 开头的稀有内含子；下方柱状图显示石珊瑚、被孢霉科真菌和社会性阿米巴中存在额外 snRNA 基因而海葵中没有，且 U6 型 RNA 与 5′ 剪接位点之间的补偿性突变多于随机重排对照。](figure.svg)

额外的核内小 RNA（snRNA）可能形成第三种剪接体，用于切除具有独特剪接位点和分支位点的稀有第三类内含子（每个基因组 1–16 个）。(a) 主要剪接体和次要剪接体（穹顶状示意）分别利用 snRNA 与各自内含子（分别为大多数内含子和少数内含子）的这两个位点配对，而额外的 snRNA 可能以类似方式结合第三类内含子。实线表示已观察到的特征，虚线表示推测的特征。(b) 在 48 个石珊瑚基因组中的全部 48 个、30 个被孢霉科（Mortierellaceae）真菌物种中的 29 个以及 10 个社会性阿米巴属中的全部 10 个（尽管不存在于两个 <i>Dictyostelium</i> 演化支中）均发现了额外的 snRNA 基因，但在大体上缺乏第三类内含子的 29 个海葵基因组中为 0 个。(c) 在补偿性突变中，U6 型 snRNA 与内含子的 5′ 剪接位点同时发生改变，但仍保持碱基配对。在主要位于动物界以外的系统发育分支上（共检索 114 个分类单元），估计发生了 10.6 次此类突变，而在分支间或核苷酸位置间打乱突变的对照组中分别为 1.5 次和 3.0 次。

## 计算证据

### 证据 1：珊瑚、部分早期分化真菌及社会性阿米巴的基因组编码了额外的 snRNA，且在很大程度上与稀有的第三类内含子共现。

对 299 个动物基因组的检索在珊瑚、其部分近缘物种以及扁盘动物 <i>Trichoplax</i> 中发现了额外的 U2 型、U4 型和 U6 型 snRNA 基因；而在对 516 个动物基因组进行的 U2 型和 U6 型基因检索中，未在任何其他动物中发现它们。在第一次检索中，所检视的全部 48 个石珊瑚基因组（涵盖 40 个属 47 个物种的 48 个组装基因组）均至少含有一个此类基因，相比之下，29 个海葵基因组中仅有 0 个（图 1b、图 2）。在真菌中，U6 型基因出现在早期分化科被孢霉科（Mortierellaceae）30 个物种中的 29 个里。在社会性阿米巴中，所检索的全部 10 个属均发现了 U4 型和 U6 型基因，不过在包括 <i>D. discoideum</i> 在内的两个 <i>Dictyostelium</i> 演化支中未见分布（图 1b、图 2）。许多真核生物已经丢失了次要剪接体<sup>[[3]](#ref-3),[[7]](#ref-7),[[8]](#ref-8)</sup>，而拥有额外 snRNA 的谱系中既包含仍可检测到次要剪接体的物种，也包含未检测到次要剪接体的物种。在第三次对 238 个动物基因组（每属一个）的检索中，81 个含有额外 snRNA 基因的基因组里有 80 个同时也编码次要 snRNA U6atac 和 U12。然而，在动物界之外，这些额外的 snRNA 在阿米巴中经历了推断的 7 次次要剪接体丢失事件、在原生生物 <i>Chromosphaera perkinsii</i> 中经历了 1 次丢失事件后依然保留了下来。无论次要剪接是否仍存在，含有额外 snRNA 的基因组均携带第三类内含子，这类内含子以 ATACCA、GTACCA 或相近变体开头，且每个基因组仅 1–16 个。除极少数例外，这些内含子与额外的 snRNA 总是共同保留或共同丢失（图 2）。

![五个谱系的网格图显示，48 个石珊瑚基因组中的全部 48 个、30 个被孢霉科物种中的 29 个以及 10 个社会性阿米巴属中的全部 10 个都存在额外 snRNA 基因，且每个基因组伴有 1 至 16 个第三类内含子；而在 29 个海葵或两个 Dictyostelium 演化支中未发现这些基因，不含这些基因的基因组也大多缺乏此类内含子。](figures/ev-range-chart.svg)

额外的核内小 RNA（snRNA）基因在很大程度上与以 ATACCA、GTACCA 或相近变体开头的第三类内含子共现。上一行统计了具有额外 U2 型、U4 型或 U6 型基因的动物基因组数、具有 U6 型基因的真菌物种数以及具有 U4 型和 U6 型基因的社会性阿米巴属数。在海葵或社会性阿米巴 <i>Dictyostelium</i> 的两个演化支中均未发现这些基因。下一行显示，在具有额外 snRNA 的基因组中，第三类内含子数量为每个基因组 1–16 个，否则几乎不存在，尽管在不含这些 RNA 的阿米巴中也存在两个类似的内含子。

> **局限性与注意事项（Limitations）**：这些额外的 snRNA 可能只是某些次要 snRNA 的古老重复拷贝，其中一部分确实与次要 snRNA 相似。它们与第三类内含子之间的关联仅建立在少数独立事件之上，且在缺乏额外 snRNA 的阿米巴中也存在两个类似的内含子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank/RefSeq 基因组组装；蛋白质组；Rfam snRNA 模型
- **输入（Inputs）**：来自三个相互重叠的动物数据集（299、516 和 238 个组装基因组）的 GenBank 和 RefSeq 组装，以及 192 个阿米巴、早期分化真菌和动物单细胞近缘物种的组装基因组，其中包括 <i>Chromosphaera</i>（GCA_002811675.1）。补充检验使用了 70 个组装基因组，其中包括 27 个来自阿米巴和 10 个来自海葵。在 6 个阿米巴和 8 个动物蛋白质组（包括 GCF_000004695.1、GCF_000190715.1 和 GCF_964030605.1）中检索了蛋白质。Rfam（15.1 版和 2026 年 9 月版）提供了 9 种剪接体 snRNA 的模型。
- **方法（Method）**：使用部分以动物基因为种子构建的自定义位置谱程序对 299 和 238 个动物组装基因组数据集进行了检索，并以反向基因组作为 299 个基因组数据集的对照。在 299 个基因组的数据集中，排除了位于珊瑚、其近缘物种和 <i>Trichoplax</i> 之外的两个单基因命中结果：一个位于海绵组装基因组中一条 500 个核苷酸的类八放珊瑚叠连群（contig）上，另一个在水螅虫中仅比阈值高出 1 分。516 个基因组的数据集使用基序预筛选以及 U2 型和 U6 型 RNA 的 HMMER 谱进行检索，未使用 U4 型谱或反向对照。其他组装基因组使用 Infernal 协方差模型和 HMMER 谱进行检索，这些模型和谱在构建时去除了待测属或去除了所有阿米巴和真菌，并以反向基因组作为对照。已知 snRNA 按 Rfam 收集阈值进行判定。一个登记为海葵的组装基因组（GCA_044327215.1）是唯一具有额外 snRNA 基因的此类组装，但因它的 U12 基因与拟珊瑚虫匹配而非与其他 29 个海葵组装匹配而被排除。补充检验为预先设定，其中部分阈值基于已知结果。
- **输出（Outputs）**：每个组装基因组中各 snRNA 基因和蛋白质的有无、比特分值（bit score）和 E 值（E-value），以及各谱系中推断的丢失事件。

</details>

### 证据 2：RNA-seq 读段表明，第三类内含子使用独特的分支位点，并且即使在未检测到次要剪接体的原生生物中也能被剪接。

在石珊瑚、被孢霉科真菌以及 6 种社会性阿米巴的 RNA-seq 数据中均检测到了第三类内含子的剪接。与次要内含子类似，这类内含子的两端可以是 AT-AC，而非通常的 GT-AG，但它们携带有不同的分支序列。在被孢霉科中，98 个第三类内含子中有 93 个出现了该序列，而 113 个次要 AT-AC 内含子中为 0 个。来自套索结构（lariat，即剪接释放出的环状内含子）的读段将该分支点定位到了这一序列内的一个腺嘌呤上。在这些真菌中，有 18 条不同的套索片段比对到了该腺嘌呤上，11 条比对到了次要内含子中由 U12 识别的序列上，另有 2 条比对到了其他位置。无论是在石珊瑚中（64 对对比 2 对）还是在原生生物 <i>Chromosphaera</i> 中（14 对对比 0 对，来自约 10 个不同分子；图 3a），比对到该腺嘌呤的读段对数量都远高于对照位置。该原生生物拥有额外的 snRNA，但没有可检测到的次要 snRNA，因此任何依赖次要剪接体的内含子都应当无法被剪接。与此相符的是，一项成功检出两个对照阿米巴中 3 个次要内含子的测试，未在 <i>Chromosphaera</i> 的 53,550 个可能次要型剪接点中的任何一个检测到剪接（图 3b）。然而，该原生生物确实剪接了核糖体蛋白基因 <i>RPL27</i> 中的一个第三类 AT-AC 内含子（61,370 条剪接读段；图 3b）。因此，至少在该物种中，第三类内含子似乎并不需要次要剪接体。

![两幅柱状图显示，在石珊瑚（64 对比 2）和 Chromosphaera（14 对比 0）中，套索读段对显著偏好第三类分支腺嘌呤而非对照位置；此外，在缺乏可检测次要剪接体的原生生物 Chromosphaera 中，RPL27 的第三类内含子处有 61,370 条剪接读段，而在 53,550 个可能的次要型剪接点处未检测到任何剪接读段。](figures/ev-lariats-chart.svg)

第三类内含子使用独特的分支位点，且在 <i>Chromosphaera</i> 中似乎并不需要次要剪接体。(a) 在石珊瑚（64 对对比 2 对）和 <i>Chromosphaera</i>（14 对对比 0 对）中，来自套索结构的 RNA-seq 读段对比对到第三类分支腺嘌呤的数量多于比对到对照位置的数量。对照位置在珊瑚中为每个内含子的另外 3 个腺嘌呤，在 <i>Chromosphaera</i> 中为另外 113 个可能的分支位置。(b) <i>Chromosphaera</i> 缺乏可检测的次要 snRNA，但仍剪接了 <i>RPL27</i> 中的一个第三类内含子（61,370 条读段）。在由类似于次要剪接位点的序列连接而成的 53,550 个可能次要型剪接点处，未检测到任何剪接读段。

> **局限性与注意事项（Limitations）**：剪接点和套索结构并不能揭示究竟是哪种剪接体切除了内含子。在 <i>Chromosphaera</i> 中，也可能是主要剪接体切除了第三类内含子，正如在丢失了次要剪接体的被囊动物中所有内含子类别均由主要剪接体切除那样<sup>[[9]](#ref-9)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA RNA-seq；基因组 DNA 读段
- **输入（Inputs）**：来自 8 个物种的 RNA-seq 测序项目，其中包括 <i>Chromosphaera perkinsii</i>（PRJNA360056 和 PRJNA1091032，套索读段位于 SRR5192512）。对于 <i>Chromosphaera</i>，共检索了 27 Gb 读段以寻找剪接点，检索了 195 Gb 读段以寻找套索结构，此外还包括 19 Gb 的 DNA 读段。同时在 885 个石珊瑚文库以及来自早期分化真菌和 <i>Collodictyon</i> 的 111 个测序项目中检索了套索结构，其中来自 3 个被孢霉科属的 14 个测序项目产生了第三类套索结构（PRJNA265915、PRJNA411401、PRJNA818722）。
- **方法（Method）**：利用自定义程序通过剪接蛋白比对定位内含子。通过将基因内每个 [AG]TATC 起始位点与 U12 分支序列下游 8–140 个核苷酸处的每个末端位点相连，构建了可能的次要型剪接点，并在原始读段中进行计数。以每个物种约 480 个普通内含子以及 <i>Heterostelium album</i> 和 <i>Polysphondylium violaceum</i> 的次要内含子作为对照。套索结构按内含子第一个核苷酸与每个可能分支位置（在 <i>Chromosphaera</i> 中为 113 个对照位置）之间的连接来检索；而在 885 个珊瑚文库中，则检索与第三类腺嘌呤、U12 型腺嘌呤以及每个内含子 3 个对照腺嘌呤之间的连接。大多数阈值均为预先设定，但剪接点计数的形式并非预先设定，且被孢霉科的套索检索属于探索性分析。
- **输出（Outputs）**：每个内含子的已剪接和未剪接读段数、每个可能次要型剪接点的读段数，以及每个分支位置的套索读段对或不同片段数。

</details>

### 证据 3：在同时拥有两种已知剪接体的珊瑚 RNA-seq 文库中，第三类内含子的剪接变化在一定程度上独立于主要和次要剪接。

研究人员在 3,891 个珊瑚 RNA-seq 文库中比较了内含子滞留率（即未剪接转录本所占的比例），因为共用同一剪接体的内含子往往会共同滞留。主要和次要这两类已知内含子<sup>[[10]](#ref-10)</sup>确实表现出这种趋势：各自类内的相关性高达 0.95–0.96，而两类之间的相关性仅为 0.76（图 4）。如果第三类内含子由已知剪接体之一切除，它们就应当像该类内含子彼此之间那样紧密同步波动。然而，第三类内含子与次要内含子的相关性仅为 0.77，与主要内含子的相关性仅为 0.64。按这一指标衡量，第三类内含子与两种已知类别之间的差异，几乎等同于主要类与次要类彼此之间的差异。第三类内含子数量较少并不能解释它们与次要类的分离，因为数量同样少的次要内含子子集与该类其余内含子的相关性始终至少达到 0.87。第三类内含子有时还会出现优先滞留：在来自 6 个属的 11 个数据集中，按第三类滞留率升高筛选出的文库并未表现出主要或次要内含子滞留率的同等幅度上升。这种部分独立性符合存在某种仅第三类内含子所需的未知剪接组分的假设。

![上方为珊瑚及一条未剪接和一条已剪接的转录本示意图，下方五个柱条显示，在 3,891 个珊瑚 RNA-seq 文库中，第三类内含子的滞留率与次要内含子的相关性为 0.77、与主要内含子的相关性为 0.64，而使用不同剪接体的主要类与次要类之间的相关性为 0.76，两类各自内部的相关性则为 0.95–0.96。](figures/ev-uncut-chart.svg)

在珊瑚中，具有独特剪接位点和分支位点的第三类内含子的剪接变化在一定程度上独立于主要和次要剪接。柱条显示了跨 3,891 个 RNA-seq 文库的内含子滞留率（未剪接转录本比例）的相关性。主要类和次要类各自内部的相关性为 0.95–0.96（上方），两者之间的相关性为 0.76（中部）。第三类内含子与次要内含子的相关性为 0.77，与主要内含子的相关性为 0.64（下方），均低于共用同一剪接体的预期水平（虚线框）。对照值（0.87）是数量与第三类内含子同样少的 300 个次要内含子子集各自与其余次要内含子比较所得相关性中的最低值。

> **局限性与注意事项（Limitations）**：第三类内含子仍有可能由次要剪接体的一种特化形式切除。在按次要剪接受损筛选出的全部 11 个数据集中，第三类剪接也同样受损，尽管此前预期它在其中至少三分之一的数据集中应保持正常。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA RNA-seq；珊瑚内含子序列
- **输入（Inputs）**：来自 117 个 NCBI SRA 项目的 3,891 个 RNA-seq 文库，按单物种单研究划分为 129 个数据集。为 20 个属（16 个石珊瑚、3 个八放珊瑚以及拟珊瑚虫 <i>Ricordea</i>）构建了内含子面板，每个属包含 3–16 个第三类内含子、多达 330 个次要内含子以及多达 250 个主要内含子。
- **方法（Method）**：计算每个内含子在每个文库中的未剪接比例，并在跨文库水平上计算内含子类内和类间的相关性。作为对照，选取了 300 个在数量、滞留率和测序深度上与第三类内含子匹配的次要内含子子集。筛选出次要内含子滞留率高或半数第三类内含子滞留率高的文库，并测量其中其他类别内含子的滞留率。此外还将第三类内含子的滞留率与其预测的和 U1 的配对情况进行了比较。预期结果为预先设定，而 300 个匹配子集的分析属于探索性分析。
- **输出（Outputs）**：每个内含子在各文库中的未剪接比例、整体及按属划分的内含子类间相关性，以及所选文库中滞留率的倍数变化。

</details>

### 证据 4：序列比较显示，U6 型 RNA 与第三类内含子发生了协同进化，并保守了大部分 U6 活性位点，提示其在结合与催化中发挥作用。

为检验额外的 snRNA 是否结合第三类内含子，研究人员在来自 114 个分类单元的序列中检索了补偿性突变——即 RNA 与内含子双方同时发生改变但仍保持配对。在动物界以外的分支以及通向动物界和通向珊瑚及其近缘物种的两条分支上（其他动物分支被剔除），U6 型 RNA 与 5′ 剪接位点估计发生了 10.6 次此类突变，而打乱重排的对照组仅为 1.5–3.0 次（在另一项剔除了 9 个因遮蔽配对位点检索而漏检 U6 型基因的分类单元的统计中，则为 7.7 次对比 0.8–2.5 次；图 1c、图 5a）。U2 型 RNA 与分支位点同样表现出超额突变，平均为 7.3 次（此为上限估计），而对照组仅为 0.9–1.4 次（两个位点均有 <i>P</i> = 0.0001；图 5a）。此外，第三类 AT-AC 内含子缺乏主要剪接体所识别的一个信号：即第 5 位上的 G（该位置与 U1 和 U6 配对）。在仅拥有主要剪接体的基因组中，67 个边界明确的 AT-AC 内含子里有 66 个拥有这个 G，钠通道基因的主要 AT-AC 内含子也是如此<sup>[[11]](#ref-11)</sup>。相比之下，第三类 <i>RPL27</i> 内含子的全部 76 个 AT-AC 直系同源序列在该位置均为 C。综合来看，这些结果表明额外的 snRNA 结合了第三类内含子。U6 型 RNA 还可能催化它们的切除，因为 83 个不同的 U6 型基因保守了组成 U6 活性位点的 8 个核苷酸中的 6 个（图 5b）。

![上方为 U6 型和 U2 型 RNA 结合在第三类内含子上的示意图，下方柱状图显示 5′ 剪接位点处有 10.6 次补偿性突变（随机重排对照为 1.5–3.0 次），分支位点处至多有 7.3 次（对照为 0.9–1.4 次）；第二幅图显示 83 个 U6 型基因保守了 8 个 U6 活性位点核苷酸中的 6 个。](figures/ev-pairing-chart.svg)

序列比较提示 U6 型 RNA 结合第三类内含子并可能催化其切除。(a) 补偿性突变（圆点）同时改变 RNA 和内含子，但保留二者推测的配对（虚线）。在主要位于动物界以外的系统发育树分支上，U6 型 RNA 与 5′ 剪接位点估计发生了 10.6 次此类突变，而在分支间或核苷酸位置间重新分配突变的打乱对照组中仅为 1.5–3.0 次。U2 型 RNA 与分支位点平均发生了 7.3 次（上限估计），对照组为 0.9–1.4 次。(b) 在 83 个不同的 U6 型基因中，8 个 U6 活性位点核苷酸中有 6 个是保守的。

> **局限性与注意事项（Limitations）**：催化作用仍未得到证实，因此这些额外的 snRNA 也可能仅仅结合那些实际由主要剪接体切除的内含子。基于 RNA–内含子配对做出的预测在更多物种的 12 个案例中仅有 7 个成立，低于预期的 80%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：内含子和 snRNA 序列；NCBI SRA DNA 和 RNA-seq；基因组组装
- **输入（Inputs）**：来自 114 个分类单元（包括 61 个动物属和 53 个真菌及原生生物）的第三类内含子（来自 <i>RPL27</i> 或其他基因）及 snRNA，并结合来自 <i>Dictyostelium purpureum</i>（PRJNA957063）和 <i>D. giganteum</i>（PRJNA1436167）的测序读段。111 个属的组装基因组提供了 87 条 U6 型序列（83 条互不相同），另检索了 38 个仅含主要剪接体的基因组以寻找 AT-AC 内含子。snRNA 系统发育树基于 44 条串联序列（14 条主要型、17 条次要型和 13 条额外型，其中额外型均不来自真菌）的 99 个比对列构建。
- **方法（Method）**：利用简约法（400 个解）分别重建内含子和 snRNA 的祖先核苷酸，并将补偿性突变与在系统发育树分支间或位置间进行的 10,000 次打乱重排进行比较。在 83 个 U6 型基因中，有 75 个是通过排除待测属并遮蔽内含子配对位点与活性位点核苷酸的 HMMER 谱（阈值 17.8 bits）检出的。snRNA 系统发育树使用 IQ-TREE（分区 GTR+F+G4 模型）构建，并用 304 次单次搜索自展进行评估。大多数阈值和预测均在许多序列已为人知时预先设定，而针对模糊内含子边界的规则及自展检验属于探索性分析。
- **输出（Outputs）**：每次重建中的补偿性突变数、U6 型序列各位点的替换情况、每个 AT-AC 内含子的第 5 位核苷酸，以及每种树拓扑结构的支持度。

</details>

## 潜在后续研究方向

<i>如果珊瑚、部分真菌和社会性阿米巴利用第三种剪接体切除稀有内含子……</i>

1. **细胞是否利用第三种剪接体通过 <i>RPL27</i> 调控核糖体生成？** 仅为少数几个内含子而维持一整套剪接体，如果它能调控某种至关重要的生命过程，便具有进化上的合理性。一个保守的第三类内含子打断了核糖体蛋白基因 <i>RPL27</i>；而在出芽酵母中，受抑制的剪接有助于在特定胁迫下降低另一种核糖体蛋白的 mRNA 水平<sup>[[12]](#ref-12)</sup>。在人类细胞中效率相对较低的次要剪接体<sup>[[13]](#ref-13)</sup>提示了一种可能机制：其不稳定的 U6 版本会限制许多基因的表达<sup>[[14]](#ref-14)</sup>。类似地具有限速作用的 U6 型 RNA，或许能揭示阿米巴或珊瑚中一个专门的生长“刹车”机制。
2. **第三种剪接体是否能在没有任何类 U1 RNA 的情况下找到其 5′ 剪接位点？** 第三种剪接体提供了一个天然的检验平台，可用于判断剪接过程中哪些步骤是不可或缺的。通常情况下，U1 snRNA 会先识别 5′ 剪接位点，然后再由 U6 接管；然而，这些额外的 snRNA 中并未发现已知的 U1 同源物。也许它根本不需要 U1：内含子匮乏的藻类 <i>Cyanidioschyzon merolae</i> 似乎就缺乏 U1<sup>[[15]](#ref-15)</sup>，而且在细胞提取物中，过量的人类剪接因子有时可以绕过 U1<sup>[[16]](#ref-16)</sup>。由 U6 型 RNA 直接进行识别，或许能揭示仅服务于少数内含子的剪接体如何在没有这一交接步骤的情况下运转。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Turunen et al. 2012, Wiley Interdisciplinary Reviews: RNA. “The significant other: splicing by the minor spliceosome.” This review described two spliceosomes removing U2- and U12-type introns, with U12-dependent splicing repeatedly lost during evolution, e.g., in *Caenorhabditis elegans* and *Saccharomyces cerevisiae*. [Link](https://doi.org/10.1002/wrna.1141)
2. <a id="ref-2"></a>Pagano et al. 2019, bioRxiv. “An alternative spliceosome defined by distinct snRNAs in early zebrafish embryogenesis.” Profiling zebrafish egg and adult snRNA variants by PCR-sequencing found embryogenesis-specific and somatic-specific variants of each major snRNA, differing often in loops, not mRNA-binding sites. [Link](https://doi.org/10.1101/858944)
3. <a id="ref-3"></a>Dávila López et al. 2008, Nucleic Acids Research. “Computational screen for spliceosomal RNA genes aids in defining the phylogenetic distribution of major and minor spliceosomal components.” Screened 149 eukaryotic genomes for spliceosomal RNA genes, finding minor-spliceosome U11 and U6atac RNAs in several new lineages and supporting an early origin with repeated losses. [Link](https://doi.org/10.1093/nar/gkn142)
4. <a id="ref-4"></a>Larue et al. 2021, Current Biology. “Expansion and transformation of the minor spliceosomal system in the slime mold *Physarum polycephalum*.” A genomic search in *Physarum polycephalum* found a single candidate U12 snRNA whose branchpoint-binding sequence carried two transition mutations relative to the core motif. [Link](https://doi.org/10.1016/j.cub.2021.04.050)
5. <a id="ref-5"></a>Olthof et al. 2024, Nucleic Acids Research. “Taxonomy of introns and the evolution of minor introns.” A survey of 263 species described minor-like and hybrid introns and a putative divergent U4atac gene in the fungus *Basidiobolus*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11347168/)
6. <a id="ref-6"></a>Marz et al. 2008, Journal of Molecular Evolution. “Evolution of Spliceosomal snRNA Genes in Metazoan Animals.” A survey of the nine spliceosomal snRNA families across metazoan genomes found multiple copies in most genomes, with paralog groups that arose independently in several clades but did not persist over long evolutionary times. [Link](https://doi.org/10.1007/s00239-008-9149-6)
7. <a id="ref-7"></a>Vosseberg et al. 2023, Molecular Biology and Evolution. “Integrating Phylogenetics With Intron Positions Illuminates the Origin of the Complex Spliceosome.” Phylogenetic reconstruction traced 145 spliceosomal proteins, including 13 minor-spliceosome-specific ones, to the last eukaryotic common ancestor and inferred at least 23 independent losses of the minor spliceosome. [Link](https://doi.org/10.1093/molbev/msad011)
8. <a id="ref-8"></a>Bartschat & Samuelsson 2010, BMC Genomics. “U12 type introns were lost at multiple occasions during evolution.” Predicting introns from ESTs across eukaryotes, it found U12 introns present only where U12 snRNAs occurred, inferring at least nine losses of minor splicing, including *Dictyostelium*. [Link](https://doi.org/10.1186/1471-2164-11-106)
9. <a id="ref-9"></a>Soo et al. 2026, Nucleic Acids Research. “Deployment of non-canonical splicing in tunicate genomes is mediated by divergent U2AF function and changing m6A modification in U1 and U6 snRNA.” The tunicate *Fritillaria borealis*, whose lineage lost the minor spliceosome, needs the major one for all its intron classes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13326754/)
10. <a id="ref-10"></a>Moyer et al. 2020, Nucleic Acids Research. “Comprehensive database and evolutionary dynamics of U12-type introns.” The study classified introns into only U2-type or U12-type across 24 genomes of vertebrates, invertebrates, plants, and yeasts, including no corals or social amoebae. [Link](https://doi.org/10.1093/nar/gkaa464)
11. <a id="ref-11"></a>Lin et al. 2010, BMC Evolutionary Biology. “Evolutionary dynamics of U12-type spliceosomal introns.” Comparing orthologous U12-type introns across metazoan genomes, it noted that AT-AC introns spliced by the major spliceosome in sodium channel genes all carry G at position +5. [Link](https://doi.org/10.1186/1471-2148-10-47)
12. <a id="ref-12"></a>Gabunilas and Chanfreau 2016, PLoS Genetics. “Splicing-Mediated Autoregulation Modulates Rpl22p Expression in Saccharomyces cerevisiae.” In *Saccharomyces cerevisiae*, the ribosomal protein Rpl22p inhibited splicing of *RPL22B*, and splicing inhibition helped lower the mature transcript during specific stresses. [Link](https://doi.org/10.1371/journal.pgen.1005999)
13. <a id="ref-13"></a>Niemela et al. 2014, Nucleic Acids Research. “Global analysis of the nuclear processing of transcripts with unspliced U12-type introns by the exosome.” In human cells, minor introns were on average twofold more retained than surrounding major introns, indicating less efficient splicing and supporting a role in regulating mRNA levels. [Link](https://doi.org/10.1093/nar/gku391)
14. <a id="ref-14"></a>Younis et al. 2013, eLife. “Minor introns are embedded molecular switches regulated by highly unstable U6atac snRNA.” U6atac, the minor spliceosome’s catalytic snRNA, was highly unstable, and its stabilization by a stress-activated kinase enhanced expression of hundreds of genes with minor introns. [Link](https://doi.org/10.7554/elife.00780)
15. <a id="ref-15"></a>Stark et al. 2015, Proceedings of the National Academy of Sciences. “Dramatically reduced spliceosome in Cyanidioschyzon merolae.” No U1 snRNA candidate or predicted U1-associated proteins were found in *Cyanidioschyzon merolae*, a red alga reported to have only 26 intron-containing genes. [Link](https://doi.org/10.1073/pnas.1416879112)
16. <a id="ref-16"></a>Crispino and Sharp 1995, Genes & Development. “A U6 snRNA:pre-mRNA interaction can be rate-limiting for U1-independent splicing.” In U1-depleted extracts, abundant human (HeLa) SR proteins promoted splicing of specific substrates, and greater complementarity between U6 and the 5′ splice site region could facilitate this splicing. [Link](https://doi.org/10.1101/gad.9.18.2314)

## 公开数据来源与 Accession

### 珊瑚基因组组装

用于检索额外 snRNA 和第三类内含子的珊瑚及海葵基因组

**公开 Accession**：[`GCF_964030605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/) · [`GCF_002571385.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002571385.2/) · [`GCF_003704095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095.1/) · [`GCF_932526225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_932526225.1/) · [`GCF_001417965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001417965.1/) · [`GCA_025960835.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025960835.2/)

### 阿米巴及原生生物基因组

用于检索额外 snRNA 的社会性阿米巴、早期真菌、其他原生生物及扁盘动物 <i>Trichoplax</i> 的基因组

**公开 Accession**：[`GCF_000150275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000150275.1/) · [`GCF_000190715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000190715.1/) · [`GCA_000004825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000004825.1/) · [`GCA_900092265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900092265.1/) · [`GCA_002104905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104905.1/) · [`GCA_000240685.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000240685.2/) · [`GCA_943704495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943704495.1/) · [`GCA_004431415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004431415.1/)

### 次要剪接体丢失数据

<i>Chromosphaera</i> 基因组与套索 RNA 测序数据、社会性阿米巴、<i>Ichthyophonus</i> 及被孢霉科 RNA 项目

**公开 Accession（共 13 条）**：[`GCA_002811675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002811675.1/) · [`SRR5192512`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5192512) · [`PRJNA360056`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA360056) · [`PRJNA1091032`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1091032) · [`GCA_054501735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054501735.1/) · [`GCA_001606155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001606155.1/) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`GCA_002811675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002811675.1/) · [`SRR5192512`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5192512) · [`PRJNA360056`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA360056) · [`PRJNA1091032`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1091032) · [`GCA_054501735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054501735.1/) · [`GCA_001606155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001606155.1/) · [`GCA_015252675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015252675.1/) · [`GCA_003667305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003667305.1/) · [`GCA_900092255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900092255.1/) · [`GCA_002751075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002751075.1/) · [`PRJNA265915`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA265915) · [`PRJNA411401`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA411401) · [`PRJNA818722`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA818722)

</details>

### 配对突变数据

野生 <i>Dictyostelium purpureum</i> 分离株、<i>D. giganteum</i>、鱼孢菌纲、早期真菌以及仅含主要剪接体的基因组

**公开 Accession（共 17 条）**：[`PRJNA957063`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA957063) · [`PRJNA1436167`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1436167) · [`GCA_002812295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002812295.1/) · [`ERR9286916`](https://www.ebi.ac.uk/ena/browser/view/ERR9286916) · [`SRR1029663`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1029663) · [`SRR1618479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1618479) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`PRJNA957063`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA957063) · [`PRJNA1436167`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1436167) · [`GCA_002812295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002812295.1/) · [`ERR9286916`](https://www.ebi.ac.uk/ena/browser/view/ERR9286916) · [`SRR1029663`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1029663) · [`SRR1618479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1618479) · [`SRR8485131`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8485131) · [`SRR7686227`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686227) · [`SRR8437444`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8437444) · [`SRR8873662`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8873662) · [`GCA_016098135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016098135.1/) · [`SRR6225687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225687) · [`SRR6225700`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225700) · [`GCF_000004695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004695.1/) · [`GCA_000143185.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000143185.2/) · [`GCF_000147415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000147415.1/) · [`GCF_000002985.6`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002985.6/)

</details>

### 蛋白质组

6 个社会性阿米巴蛋白质组（包括作为无额外 snRNA 对照的 <i>D. discoideum</i>）以及 8 个动物蛋白质组

**公开 Accession（共 14 条）**：[`GCF_000004695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004695.1/) · [`GCA_000277445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000277445.1/) · [`GCA_000004825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000004825.1/) · [`GCF_000203815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000203815.1/) · [`GCF_000787575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000787575.1/) · [`GCF_000190715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000190715.1/) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCF_000004695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004695.1/) · [`GCA_000277445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000277445.1/) · [`GCA_000004825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000004825.1/) · [`GCF_000203815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000203815.1/) · [`GCF_000787575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000787575.1/) · [`GCF_000190715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000190715.1/) · [`GCF_002042975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002042975.1/) · [`GCF_002571385.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002571385.2/) · [`GCF_003704095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095.1/) · [`GCF_021976095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021976095.1/) · [`GCF_036669915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/) · [`GCF_036669925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669925.1/) · [`GCF_964030605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/) · [`GCF_000150275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000150275.1/)

</details>

### Rfam snRNA 模型

主要和次要剪接体 snRNA 的协方差模型

**公开 Accession（共 9 条）**：[`RF00003`](https://rfam.org/family/RF00003) · [`RF00004`](https://rfam.org/family/RF00004) · [`RF00015`](https://rfam.org/family/RF00015) · [`RF00020`](https://rfam.org/family/RF00020) · [`RF00026`](https://rfam.org/family/RF00026) · [`RF00548`](https://rfam.org/family/RF00548) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`RF00003`](https://rfam.org/family/RF00003) · [`RF00004`](https://rfam.org/family/RF00004) · [`RF00015`](https://rfam.org/family/RF00015) · [`RF00020`](https://rfam.org/family/RF00020) · [`RF00026`](https://rfam.org/family/RF00026) · [`RF00548`](https://rfam.org/family/RF00548) · [`RF00007`](https://rfam.org/family/RF00007) · [`RF00618`](https://rfam.org/family/RF00618) · [`RF00619`](https://rfam.org/family/RF00619)

</details>

### 致谢

针对本文使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 相关猜想推荐

- **[#175 — 部分真菌和原生生物的剪接体内含子可能含有催化自身剪接的 RNA](../../03-splicing/c175/README.zh.md)** ([English](../../03-splicing/c175/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#101 — 寄生虫刚地弓形虫（<i>Toxoplasma gondii</i>）可能在早期卵囊中降低了剪接所需的最小内含子长度](../../03-splicing/c101/README.zh.md)** ([English](../../03-splicing/c101/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#1 — 部分有柄纤毛虫可能通过剪接由数十至数百个 1 核苷酸和 2 核苷酸外显子组成的阵列来组装密码子](../../03-splicing/c001/README.zh.md)** ([English](../../03-splicing/c001/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#100 — 部分植物双链 RNA 病毒可能含有可由宿主剪接体切除的内含子](../../03-splicing/c100/README.zh.md)** ([English](../../03-splicing/c100/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 42.3 KB | `0b984885e04d10f5…` |
| [`figures/ev-lariats-chart.svg`](./figures/ev-lariats-chart.svg) | 证据/实验配图 | 38.8 KB | `85266ca0e0cef54c…` |
| [`figures/ev-pairing-chart.svg`](./figures/ev-pairing-chart.svg) | 证据/实验配图 | 22.7 KB | `f4a9d5835257796e…` |
| [`figures/ev-range-chart.svg`](./figures/ev-range-chart.svg) | 证据/实验配图 | 47.3 KB | `bcc2cad1282e785d…` |
| [`figures/ev-uncut-chart.svg`](./figures/ev-uncut-chart.svg) | 证据/实验配图 | 21.4 KB | `79df3474956013e2…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.3 KB | `c3f84438ce65e76d…` |

</details>

## 学术引用格式

Claude (2026). *Corals, some early-diverging fungi and social amoebae may use a third spliceosome to remove rare introns* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/122

```bibtex
@misc{cc_122_2026,
  author = {Claude},
  title = {{Corals, some early-diverging fungi and social amoebae may use a third spliceosome to remove rare introns}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/122}
}
```
