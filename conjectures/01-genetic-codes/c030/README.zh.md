[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/30)

# 猜想 #30：两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸

<sub>英文原题：Mitochondria of two marine protists may encode most prolines with four-base codons</sub>

> **可能的四碱基脯氨酸密码子** — 在这些线粒体中，丝氨酸密码子 UCU 和 UCC 几乎总是紧跟一个额外碱基，且主要位于相关蛋白中通常为脯氨酸的位置。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#30`（`c030`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 遗传密码与翻译, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（19 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Genetic code and translation · Frameshifting · Mitochondria · Codon reassignment · Protists · Molecular biology · Evolutionary genomics · genetic code · mitochondrial translation · ribosomal frameshifting · Two unnamed marine protists</sub>

## 成立意义

细胞几乎总是每次读取三个碱基的遗传密码，因此多出一个碱基通常会使基因的其余部分发生移码。若该猜想成立，额外碱基将成为两种海洋原生生物线粒体遗传密码中的常规组成部分。在这两种线粒体中，四碱基密码子将是编码脯氨酸的主要方式，在很大程度上取代近缘物种中所用的标准三联体密码子。由此可见，密码子不仅在含义上能够发生演化，在长度上同样可以演化。

## 摘要

此前已报道的三联体读取例外包括：<i>Euplotes</i> 纤毛虫特定密码子处的移码现象 <sup>[[1]](#ref-1)</sup>，以及一种海绵线粒体中的移码现象 <sup>[[2]](#ref-2)</sup>。原生生物 <i>Perkinsus</i> 的线粒体甚至似乎在一个基因的两个位点上使用了五碱基脯氨酸密码子 <sup>[[3]](#ref-3)</sup>，但其仍用三联体编码其他脯氨酸 <sup>[[4]](#ref-4)</sup>。如今，来自两种未命名海洋原生生物的公共测序数据揭示，只有当几乎每一个 UCU 或 UCC 密码子都延伸出第四个碱基（A、G 或 U；图 1a）时，其线粒体基因才能保持在正确的阅读框内。由此形成的四碱基单元在两个物种的 RNA 中均保持完整（940 次观测中占 938 次，每次观测对应一个片段及位点）。尽管这些单元均以一个丝氨酸密码子开头，但它们大多与相关蛋白中的保守脯氨酸位点对齐（图 1c），且数量远超标准脯氨酸三联体。因此，这两种原生生物可能使用四碱基密码子编码其约 85% 的线粒体脯氨酸。

## 概览主图

![在线粒体 RNA 中，相关原生生物由三联体 CCN 编码脯氨酸，而两种海洋原生生物可能由四碱基 UCUA 编码脯氨酸（此时按三联体读取会导致移码）；柱状图显示额外碱基聚集在 UCU 或 UCC 附近，且四碱基单元与丝氨酸三联体不同，主要与保守脯氨酸对齐。](figure.svg)

两种海洋原生生物可能使用四碱基密码子编码绝大多数线粒体脯氨酸（约 85%）。(a) 在相关原生生物线粒体中主要为脯氨酸三联体 CCN（N 为任意碱基）的位置，这两种原生生物具有四碱基单元（UCU 或 UCC 加上一个额外的 A、G 或 U）。将每个单元作为一个密码子读取可保持阅读框，而按三联体读取同一段 RNA 则会插入丝氨酸并导致移码。虚线表示推测或预测的翻译方式。(b) 在不偏倚任何密码子的（与参考蛋白的）比对中，原生生物 1 的 83 个额外碱基（+1 移码）和原生生物 2 的 76 个额外碱基位于距离 UCU 或 UCC 两个密码子之内，而位于其他位置的分别仅有 12 个和 5 个。(c) 在保守位点（即在远缘参考蛋白中完全不变的位置）上，来自两种原生生物的 142 个四碱基单元中有 136 个与脯氨酸对齐；相比之下，在至少 15 条 RefSeq 参考序列中同一残基保守率达 70% 的位点上，94 个对照丝氨酸三联体（UCA 或 UCG）中仅有 4 个与脯氨酸对齐。两种原生生物共有的位点在四碱基单元计数中计两次，在对照中计一次。

## 计算证据

### 证据 1：只有当几乎每一个 UCU 或 UCC 密码子都延伸出第四个碱基时，来自两种海洋原生生物的线粒体基因序列才能保持在阅读框内。

我们将这两种未命名物种的线粒体重叠群（contigs）与远缘参考蛋白进行比对，以定位表现为正向（+1）移码的额外碱基。在第一个物种中，无偏倚比对（即不偏向任何密码子的比对）发现了 95 个正向移码，而反向（−1）移码仅有 2 个。在这些正向移码中，有 83 个位于阅读框内 UCU 或 UCC 的两个密码子范围内，另有 12 个位于其他位置。第二个物种也呈现出相同的聚集模式，有 76 个正向移码位于这些密码子附近，5 个位于其他位置（图 1b、2b）。我们在另一项单独的比对中检验了这些密码子本身，允许每个 UCU 或 UCC 与其后的一个碱基共同组成四碱基单元（即四联体，quadruplet）。在两个物种中共比对到的 188 个 UCU 和 UCC 密码子中，有 187 个只有作为四联体时才能维持阅读框（图 2a）。将这两个密码子视为四联体后，在两个此前未用于发现该模式的基因中也获得了完整的开放阅读框（open reading frames）。

![当 UCU 纳入第四个碱基时基因保持在阅读框内，而当 UCU 作为三联体时则发生移码；柱状图显示 188 个 UCU 和 UCC 密码子中有 187 个仅作为四联体时维持阅读框，且两种原生生物中分别有 83 个和 76 个正向移码位于 UCU 或 UCC 的两个密码子之内，而位于其他位置的仅有 12 个和 5 个。](figures/ev-frame-chart.svg)

只有当几乎每一个 UCU 或 UCC 密码子都纳入第四个碱基形成四联体时，两种原生生物的线粒体基因才能保持在阅读框内。(a) 在偏向四联体的比对中，这 188 个密码子中有 187 个仅作为四联体时维持阅读框。计数合并了两种原生生物，二者共享大部分位点。(b) 柱状图统计了无偏倚比对中的额外碱基数（相对于远缘参考蛋白的 +1 移码）。在原生生物 1 和原生生物 2 中，分别有 83 个和 76 个额外碱基位于阅读框内 UCU 或 UCC 的两个密码子范围内，而位于其他位置的仅有 12 个和 5 个。

> **局限性与注意事项（Limitations）**：用于计数四联体的比对本身偏向四联体，不过无偏倚比对也发现了大致相同的位点。原本预期不同物种间的四联体位点会存在差异，但在其中一个物种中发现的全部 89 个位点也均出现在另一个物种中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：新组装的重叠群（contigs）及 Logan 重叠群；Sequence Read Archive；参考蛋白集
- **输入（Inputs）**：从公共 Sequence Read Archive 测序数据组装的线粒体重叠群，以及 183 条远缘参考蛋白。第一个物种：ERR13828567_8203、ERR13828567_12891、ERR13828567_10028、ERR13828567_10197 和 SRR35862876_5163。第二个物种（同一文库重复提交两次）：SRR12108688_276365 (Logan)、SRR41633903_157341、SRR41633903_3143331、SRR41633903_3779399、SRR41633903_4088803 和 SRR41633903_4841543。
- **方法（Method）**：使用自定义程序通过动态规划将重叠群比对到蛋白质上，允许使用 2、3 或 4 个碱基的密码子（BLOSUM62 矩阵，标准遗传密码，空位开启罚分 −12，空位延伸罚分 −1，终止密码子罚分 −20，最低得分 160）。偏向四联体的比对将四联体按脯氨酸打分而不施加移码罚分，而无偏倚比对则对所有密码子一视同仁。该模式的推导以及将 UCC 纳入其中属于探索性分析，但关于四联体获得与丢失的检验则是在事前预先设定的。
- **输出（Outputs）**：每个物种中每次移码的位置和方向，以及四联体的数量。

</details>

### 证据 2：来自两个物种的原始 DNA 和 RNA-seq 测序读长几乎总是包含这第四个碱基，不支持组装错误或通过 RNA 编辑将其切除的解释。

为检验这第四个碱基是否为组装错误，我们在四联体位点（即 UCU 或 UCC 之后紧跟该碱基的位置）检查了原始 DNA 测序读长（reads）。这些读长跨越完整四联体的次数在第一个物种中约为 7,500 次，在第二个物种中为 927 次，而缺失一个碱基的 7 条读长中有 6 条被归因于一个假基因片段（图 3a）。即便该第四个碱基存在于基因组中，它仍可能在翻译前通过 RNA 编辑被切除。然而，在来自第一个物种的三个 RNA-seq 测序批次（runs）中，所有跨越四联体的约 100 个片段均保留了其全部四个碱基。污染性 DNA 也会产生相同结果，但其读长不会高度集中于基因区域。这些 RNA-seq 数据不支持 DNA 污染的解释，因为其中 93% 的线粒体读长位于基因上，而在 DNA 测序批次中该比例仅为 41%。对来自八个公共项目的 RNA 进行的更广泛分析覆盖了两个物种的 98 个四联体位点。在此分析中，RNA 中的几乎每一次观测（940 次中的 938 次，每次观测对应一个片段及位点）也都保留了完整的四联体（图 3b）。因此，在任一物种所覆盖的位点上，RNA 编辑似乎都不会切除碱基。在一项单独计数中，在珊瑚 RNA 中发现的第三个物种共享了 41 个四联体中的 40 个。

![两张柱状图显示第四个碱基在两种原生生物的 DNA 读长中分别出现约 7,500 次和 927 次，在 RNA 观测中出现 940 次中的 938 次；而代表缺失一个碱基的读长柱形（若存在组装错误或 RNA 编辑则应有较高数值）几乎为空。](figures/ev-reads-chart.svg)

来自两种原生生物的原始线粒体测序读长在 UCU 或 UCC 密码子之后（四联体位点）几乎总是包含第四个碱基，这不支持组装错误或经由 RNA 编辑切除的假说。(a) 在原生生物 1 和原生生物 2 中，DNA 读长跨越完整四联体（如 TCTA）的次数分别约为 7,500 次和 927 次。缺失一个碱基的 7 条读长中有 6 条归因于一个假基因片段。(b) 在两种原生生物共 98 个四联体位点上，940 次 RNA 观测（每次对应一个 RNA-seq 片段及位点）中有 938 次保留了第四个碱基，而缺失一个碱基和额外多出一个碱基的情况各仅有 1 次。

> **局限性与注意事项（Limitations）**：仅凭测序读长无法直接证明这些转录本正在被翻译，不过四联体下游存在纯化选择，表明这些基因并非假基因。现有的 RNA-seq 数据无法区分成熟 mRNA 与其前体。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive DNA 数据；Sequence Read Archive RNA-seq 数据
- **输入（Inputs）**：11 个完整的 Sequence Read Archive 测序批次。第一个物种的 DNA 数据来自三个实验室：SRR35862876、SRR35862950、SRR35862961、ERR13828555、ERR13828567 和 SRR22455143。第一个物种的 RNA 数据：SRR38479233、SRR38479234 和 SRR28959727。第二个物种的 DNA 数据：SRR12108688 及其重复提交批次 SRR41633903。更广泛的 RNA 分析使用了来自项目 PRJNA1463485、PRJNA805205、PRJNA748687、PRJNA1138483、PRJNA1334536、PRJNA1344283、PRJNA1180108 和 PRJNA1141374 的测序批次。第九个项目（PRJNA809041）的读长低于本分析设定的 95% 序列一致性阈值。
- **方法（Method）**：使用自定义程序招募线粒体读长及其配对端读长（mate），筛选条件为匹配两个或更多各包含至少 12 个不同 3-mer 的 25-mer。每条跨越四联体位点的读长均被判定为保留全部四个碱基或缺失一个碱基。为控制污染性 DNA 的影响，比较了第一个物种 RNA 与 DNA 测序批次中位于基因上的线粒体读长占比。更广泛的分析则对四联体位点处的 RNA 片段进行打分，并比较了四联体下游与上游的非同义替换率与同义替换率之比（dN/dS）。
- **输出（Outputs）**：每条读长及每个位点上碱基的保留或缺失情况、各测序批次覆盖的位点数，以及 RNA 和 DNA 读长位于基因上的比例。

</details>

### 证据 3：蛋白质比对将绝大多数此类四联体置于保守脯氨酸位点，提示它们是这两个物种线粒体中的主要脯氨酸密码子。

四联体（UCU 或 UCC 加上紧随其后的碱基）的编码含义是根据远缘参考蛋白中氨基酸完全不变的位点推断出来的。在第一个物种的 77 个四联体中有 74 个、在第二个物种的 65 个四联体中有 62 个，其对应的不变氨基酸均为脯氨酸（图 4）。相比之下，对照三联体 UCA 和 UCG 大多与丝氨酸对齐，极少与脯氨酸对齐（94 个保守位点中仅占 4 个）。此外，在与四联体对应的位置上，近缘原生生物大多具有标准的脯氨酸三联体 CCN（47 个位点上 203 个密码子中占 175 个；图 1a）。若将其计为脯氨酸密码子，四联体在第一个物种和第二个物种已发现的线粒体脯氨酸中分别占 84% 和 86%。其中一部分脯氨酸可能源于核糖体的简单 +1 滑动（slippage），因为以 UCC 开头的四联体其末尾正好是脯氨酸三联体 CCN。然而，约 94% 的四联体以丝氨酸密码子 UCU 开头，因此其末尾为 CUN——在标准遗传密码中，CUN 编码亮氨酸。CUN 的含义也有可能像其他线粒体密码子那样发生过重新分配 <sup>[[5]](#ref-5)</sup>，但处于阅读框内的 CUN 在 20 个保守位点中有 12 个与亮氨酸对齐，而从未与脯氨酸对齐（图 4）。这一结果不支持 CUN 发生普遍的密码子重分配，因此大多数四联体似乎在不包含常规脯氨酸三联体的情况下直接编码了脯氨酸。

![三组小型比对上方的柱状图显示：在两种原生生物的保守四联体位点中分别有 74/77 和 62/65 为脯氨酸，而 UCA 和 UCG 中仅为 4/94（主要与丝氨酸对齐），CUN 中为 0/20（主要与亮氨酸对齐）。](figures/ev-proline-chart.svg)

两种原生生物的大多数线粒体四联体（UCU 或 UCC 加上下一个碱基）与保守脯氨酸对齐，提示它们编码脯氨酸。柱状图显示具有脯氨酸的保守位点百分比（对于四联体，指在远缘参考蛋白中完全不变的位点）。在原生生物 1 和原生生物 2 中，分别有 96% 和 95% 与四联体对齐的保守位点为脯氨酸。对于阅读框内的对照三联体（统计在至少 15 条 RefSeq 参考序列中保守率达 70% 的位点），该比例分别为 4%（UCA 和 UCG）和 0%（CUN，其中 N 为任意碱基）。柱状图下方给出了示例四联体及对照三联体与其通常对齐的参考残基之间的对应连线。

> **局限性与注意事项（Limitations）**：核糖体滑动（ribosomal slippage）<sup>[[4]](#ref-4)</sup> 至 CUN 而非四碱基解码，仍是默认解释。由某种 tRNA 将 CUN 解读为脯氨酸也具有合理性，因为某些可能近缘的网状粘菌（slime nets）和部分酵母线粒体 <sup>[[6]](#ref-6)</sup> 似乎正是如此。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：线粒体基因序列；参考蛋白数据库
- **输入（Inputs）**：两个物种及其近缘谱系的线粒体基因，包括与它们共同构成一个演化支的四个谱系。183 条远缘参考蛋白包括 <i>cox1</i>、<i>cox2</i>、<i>cob</i>、<i>rps12</i> 及 <i>nad</i> 等基因产物的同源蛋白。
- **方法（Method）**：在局部蛋白比对（Biopython PairwiseAligner，BLOSUM62 矩阵，空位开启罚分 −11，空位延伸罚分 −1）的完全不变位点上统计参考残基。该统计在无偏倚比对中再次重复，其中自定义程序不偏向任何密码子，并对二碱基和四碱基密码子施加同等罚分（BLOSUM62，空位开启 −12，空位延伸 −1，终止密码子 −12，比对得分高于 140）。阅读框内的 CUN、UCA 和 UCG 用作对照三联体。由四联体编码的脯氨酸占比计算为四联体数量除以四联体与 CCN 三联体总数之和。对每个四联体之前密码子的检验是在事前预先设定的。
- **输出（Outputs）**：第一个和第二个物种中每种四联体（无论是否比对上）的数量：UCUA（56 和 49）、UCUG（22 和 17）、UCUU（18 和 16）、UCCG（4 和 4）以及 UCCA（1 和 3）。

</details>

### 证据 4：线粒体重叠群编码了一种在反密码子旁带有异常碱基的脯氨酸 tRNA，但密码子计数结果不支持该 tRNA 与四联体之间存在四碱基配对。

对重叠群的检索未发现任何反密码子与 UCU 或 UCC 匹配的 tRNA，不过许多其他生物的线粒体也在未编码此类 tRNA 的情况下使用这些密码子。该检索确实发现了一个完整的脯氨酸 tRNA，其反密码子环大小正常，且具有标准的反密码子（UGG）。然而，在紧邻反密码子的第 37 位上是腺嘌呤 A（A37），而使用三联体脯氨酸密码子的近缘原生生物在该位置上则是预期的鸟嘌呤 G（G37；图 5a）。在不等鞭毛类（stramenopiles，这两个原生生物可能所属的类群，不含网状粘菌纲 labyrinthulids）全部 238 个经评分的 RefSeq 线粒体基因组中，脯氨酸 tRNA 也均缺少 A37。G37 的甲基化可抑制 +1 移码 <sup>[[7]](#ref-7)</sup>，而在缺少该甲基化修饰时，<i>Escherichia coli</i> 的脯氨酸 tRNA 能够与四个或五个 mRNA 碱基配对 <sup>[[8]](#ref-8)</sup>。类比针对某些酵母线粒体提出的假说 <sup>[[9]](#ref-9)</sup>，A37 可以与诸如 UCUA 等四联体的第一个 U 配对，从而留出反密码子去读取 CUA（图 5b）。这种配对方式应在两方面影响密码子使用。首先，与滑动机制不同，该配对会选择性淘汰紧跟在 U 后面的 CUN 密码子，因为这四个碱基会拼出一个四联体。在这两种原生生物中，CUN 密码子很少出现在 U 之后，但在具有四联体的第三个物种中并未严格回避这一排列。其次，同一配对方式应优先选择 UCC 而非 UCU，因为 UCU 的第三个碱基会在核糖体严格监控的反密码子中间位置形成一个 G–U 错配。然而，约 94% 的四联体均以 UCU 开头（图 5b），且密码子频率与替换率均未显示出对 UCC 的正向选择。因此，四联体究竟如何被读取仍有待阐明。

![两个脯氨酸 tRNA 三叶草结构示意图显示：近缘原生生物为 G37，而这两种原生生物为 A37（全部 238 个不等鞭毛类基因组均缺乏该特征）；配对示意图旁的柱状图显示，约 94% 的四联体以 UCU 开头（该碱基会形成 G–U 错配），尽管四碱基配对理论上应更偏好 UCC。](figures/ev-trna-chart.svg)

两种原生生物预测的线粒体脯氨酸 tRNA 具有异常碱基，但密码子计数不支持其与四联体（推测的四碱基脯氨酸密码子）发生四碱基配对。(a) 紧邻 UGG 反密码子的第 37 位为 A（A37），而采用三联体脯氨酸密码子的近缘原生生物为 G37。在原生生物可能所属的不等鞭毛类全部 238 个经评分的参考线粒体基因组中，脯氨酸 tRNA 均缺乏 A37。(b) 推测的配对方式（虚线）理论上应更偏好 UCC 而非 UCU，因为 UCU 会形成一个 G–U 错配（叉号）。然而，只有约 6% 的四联体以 UCC 开头，约 94% 以 UCU 开头。图中以 A 作为第四个碱基的示例。

> **局限性与注意事项（Limitations）**：由于这些可能尚不完整的重叠群似乎缺少许多 tRNA 基因，因此也可能由输入线粒体的外部 tRNA 来读取四联体。此外，A37 在读取三联体的线粒体脯氨酸 tRNA 中也很常见，因此仅凭 A37 不足以实现四碱基解码。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：新组装的重叠群及 Logan 重叠群；Sequence Read Archive；RefSeq 线粒体基因组
- **输入（Inputs）**：两种原生生物的线粒体重叠群及 DNA 测序读长，包括携带 tRNA 基因的重叠群 SRR35862876_2222 和 SRR35862950_1237（使用自定义程序从公共读长组装而成）。针对 A37 的单独检索覆盖了 ERR13828567、SRR22455128、SRR22455129、SRR22455142 和 SRR12108688。比较分析使用了采用三联体脯氨酸密码子的近缘原生生物（SRR24919644）以及 18,220 条 RefSeq 线粒体记录（2026 年 11 月 25 日），其中包括蠼螋 <i>Cordax unidentatus</i>（NC_087585）。
- **方法（Method）**：使用 ARAGORN（参数 -t -l -gc4，原生生物使用 -ps85，近缘物种使用 -ps95）预测 tRNA 基因。利用双端测序读长对将完整的脯氨酸 tRNA 基因与含有四联体的基因连接起来，并根据侧翼序列在原始 DNA 读长中识别反密码子环。使用自定义程序统计密码子使用情况、注释移码，并记录 RefSeq 记录中第 37 位的碱基。统计了两种原生生物及第三个物种中紧跟在 U 之后的阅读框内 CUN 密码子数。为评估对 UCC 的选择作用，比较了第一个物种四联体第三位碱基中 C 的频率与二倍简并嘧啶结尾密码子中 C 的频率，并将该位点的替换率与基线水平进行比较。关于近缘原生生物中 G37 的检验以及在重叠群中检索亮氨酸 tRNA 基因的检验均为事前预先设定。
- **输出（Outputs）**：预测到的 tRNA 基因，包括脯氨酸（反密码子环 GUUGGAG）、丝氨酸（反密码子 UGA、CGA 和 GCU）、色氨酸、酪氨酸、组氨酸、谷氨酰胺、谷氨酸和甲硫氨酸 tRNA。以及每条读长、每个重叠群和每条 RefSeq 记录中脯氨酸 tRNA 第 37 位的碱基类型。

</details>

## 潜在后续研究方向

*若两种海洋原生生物的线粒体以四碱基密码子编码大部分脯氨酸……*

1. **四碱基密码子是否通过将碱基替换转化为移码，从而使原本非必需的脯氨酸也得以保留？** 保守氨基酸通常被认为具有重要功能，但其中一部分或许仅仅是因为其密码子而得以留存。诸如 UCUA 变为 GCUA 等替换四碱基脯氨酸的突变，会留下一个游离碱基并引起移码。据预测，同样对点突变施加重罚的人工遗传密码会减缓蛋白质演化 <sup>[[10]](#ref-10)</sup>；而在 <i>Perkinsus</i> 线粒体中，正如在这两种原生生物中一样，额外碱基的位置也是保守的 <sup>[[4]](#ref-4)</sup>。若脯氨酸的丢失速率慢于使用三联体的近缘物种，则可表明密码子长度限制了蛋白质的改变方式。
2. **丝氨酸 tRNA 是否在 UCU 和 UCC 变为四碱基密码子之前就已停止读取这两个密码子？** 密码子的延伸只能沿着避免破坏正在使用该密码子的基因的演化路径发生。在经过工程改造的 <i>Escherichia coli</i> 中，将三联体从其原有含义中解放出来改善了四碱基解码 <sup>[[11]](#ref-11)</sup>；而这两种原生生物似乎正是解放了 UCU 和 UCC，同时保留了 UCA 和 UCG 编码丝氨酸。单一的 tRNA 修饰即可造成这种分化，因为带有修饰摆动尿苷的 <i>Neurospora crassa</i> 线粒体 tRNA 似乎仅读取以 A 或 G 结尾的密码子 <sup>[[12]](#ref-12)</sup>。若能找到回避使用 UCU 和 UCC 的近缘物种，将有助于证明密码子在变长之前会先经历空置阶段。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Gaydukova et al. 2022, bioRxiv. “Non-triplet genetic code in *Euplotes* ciliates is a result of neutral evolution.” Transcriptomes of several *Euplotes* species showed internal stop codons specifying ribosomal frameshifting, with frameshift gains exceeding losses about tenfold, consistent with neutral mutation rather than selection. [Link](https://doi.org/10.1101/2022.10.12.511967)
2. <a id="ref-2"></a>Rosengarten et al. 2008, BMC Genomics. “The mitochondrial genome of the hexactinellid sponge *Aphrocallistes vastus*: Evidence for programmed translational frameshifting.” Sequencing the *Aphrocallistes vastus* mitochondrial genome revealed +1 frameshifts in *cox3* and *nad6* at the rare UGG codon, retained in cDNA, suggesting programmed translational frameshifting. [Link](https://doi.org/10.1186/1471-2164-9-33)
3. <a id="ref-3"></a>Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” Sequencing of *Perkinsus* mitochondrial genes implied AGGY, UAGGC, and UCGGU encoded glycine and CCCCU proline (twice in *cox1*), with specialized tRNAs tentatively favored over frameshifting. [Link](https://doi.org/10.1371/journal.pone.0019933)
4. <a id="ref-4"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Found 75 unedited mitochondrial frameshifts across four *Perkinsus* species and no extended-anticodon tRNAs, proposing ribosomal slippage at unused codons; triplets encoded other glycines and prolines. [Link](https://doi.org/10.1093/molbev/msac191)
5. <a id="ref-5"></a>Žihala et al. 2020, Molecular Phylogenetics and Evolution. “Evolution of the genetic code in the mitochondria of Labyrinthulea (Stramenopiles).” Analyzing labyrinthulean mitochondrial genetic codes, the study found UUA acting as a stop codon rather than leucine in all labyrinthuleans studied, alongside other codon reassignments. [Link](https://doi.org/10.1016/j.ympev.2020.106908)
6. <a id="ref-6"></a>Xu 2026, GitHub repository ry-xu/genome-research (not peer-reviewed). Found CUU and CUA, leucine in the standard code, where related proteins have proline in yeast mitochondria (286 of 290 times). [Link](https://github.com/ry-xu/genome-research)
7. <a id="ref-7"></a>Gamper et al. 2015, Nature Communications. “Maintenance of protein synthesis reading frame by EF-P and m1G37-tRNA.” Showed that m1G37 methylation of tRNAPro, together with EF-P, suppressed +1 frameshifting at slippery CC[C/U]-[C/U] motifs, most strongly when placed at the second codon. [Link](https://doi.org/10.1038/ncomms8226)
8. <a id="ref-8"></a>Kimbrough et al. 2025, Nature Communications. “An RNA modification prevents extended codon-anticodon interactions from facilitating +1 frameshifting.” Cryo-EM and smFRET showed that *Escherichia coli* tRNAProL lacking m1G37 formed four or five codon-anticodon base pairs while shifting into the +1 frame. [Link](https://doi.org/10.1038/s41467-025-62342-4)
9. <a id="ref-9"></a>Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” In *Kazachstania sinensis* and related frameshifting yeasts, an A→G change at position 37 of mitochondrial tRNA-Cys was proposed to pair with the skipped C, decoding CTGY quadruplets as cysteine. [Link](https://doi.org/10.1093/femsyr/foy028)
10. <a id="ref-10"></a>Calles et al. 2019, Nucleic Acids Research. “Fail-safe genetic codes designed to intrinsically contain engineered organisms.” Simulations predicted that artificial codes in which point mutations are selected against could slow protein evolution, and four-base codes were designed on the same principle. [Link](https://doi.org/10.1093/nar/gkz745)
11. <a id="ref-11"></a>Chatterjee et al. 2014, ChemBioChem. “A Bacterial Strain with a Unique Quadruplet Codon Specifying Non‐native Amino Acids.” In recoded *Escherichia coli*, deleting release factor 1 removed competing recognition of UAG, and an engineered tRNA read four-base UAGN codons more efficiently. [Link](https://doi.org/10.1002/cbic.201402104)
12. <a id="ref-12"></a>Heckman et al. 1980, Proceedings of the National Academy of Sciences. “Novel features in the genetic code and codon reading patterns in Neurospora crassa mitochondria based on sequences of six mitochondrial tRNAs.” *Neurospora crassa* mitochondrial tRNA sequences suggested that unmodified wobble uridine can read all four codons of a family, and modified uridine only those ending in A or G. [Link](https://doi.org/10.1073/pnas.77.6.3159)

## 公开数据来源与 Accession

### SRA，第一个物种

包含第一种原生生物线粒体测序读长的 DNA 测序批次

**公开 Accession**：[`SRR35862876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862876) · [`SRR35862950`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862950) · [`SRR35862961`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862961) · [`ERR13828555`](https://www.ebi.ac.uk/ena/browser/view/ERR13828555) · [`ERR13828567`](https://www.ebi.ac.uk/ena/browser/view/ERR13828567) · [`SRR22455143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22455143)

### SRA，第二个物种

包含第二种原生生物线粒体测序读长的单个 DNA 文库（重复提交两次）

**公开 Accession**：[`SRR12108688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12108688) · [`SRR41633903`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41633903)

### SRA RNA-seq

包含第一种原生生物线粒体转录本的三个 RNA 测序批次

**公开 Accession**：[`SRR38479233`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38479233) · [`SRR38479234`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38479234) · [`SRR28959727`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28959727)

### 已组装重叠群

由公共测序批次组装而成的重叠群，携带两种原生生物的线粒体蛋白编码基因及 tRNA 基因

**公开 Accession**：[`ERR13828567`](https://www.ebi.ac.uk/ena/browser/view/ERR13828567) · [`SRR35862876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862876) · [`SRR35862950`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862950) · [`SRR12108688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12108688) · [`SRR41633903`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41633903)

### SRA 比较测序批次

一个使用三联体脯氨酸密码子的近缘物种，以及另一生物未检测到移码的 A37 对照重叠群

**公开 Accession**：[`SRR24919644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24919644) · [`SRR7121891`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7121891)

### RefSeq 线粒体基因组

用于检索脯氨酸 tRNA 反密码子环的 18,220 条记录，其中包括蠼螋 <i>Cordax unidentatus</i>

**公开 Accession**：[`NC_087585`](https://www.ncbi.nlm.nih.gov/nuccore/NC_087585)

## 相关猜想推荐

- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#121 — 部分狭茧蜂亚科寄生蜂的线粒体可能将 CU 解读为苏氨酸的双碱基密码子](../../01-genetic-codes/c121/README.zh.md)** ([English](../../01-genetic-codes/c121/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#42 — 部分大型噬菌体可能将四联体 CGGN 作为单个密码子解码为亮氨酸或谷氨酸](../../01-genetic-codes/c042/README.zh.md)** ([English](../../01-genetic-codes/c042/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#43 — 一种天然甘氨酸 tRNA 或可在某一目肠道细菌中读取四碱基密码子](../../01-genetic-codes/c043/README.zh.md)** ([English](../../01-genetic-codes/c043/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 34.5 KB | `31642987cafb0b48…` |
| [`figures/ev-frame-chart.svg`](./figures/ev-frame-chart.svg) | 证据/实验配图 | 23.3 KB | `11bd6ef073dc0d69…` |
| [`figures/ev-proline-chart.svg`](./figures/ev-proline-chart.svg) | 证据/实验配图 | 19.5 KB | `1bc2d7ae29a665ae…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 19.2 KB | `5bf8d6c48e62e6cb…` |
| [`figures/ev-trna-chart.svg`](./figures/ev-trna-chart.svg) | 证据/实验配图 | 46.9 KB | `850bff9d42a73f5d…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.4 KB | `376737e7eb626b77…` |

</details>

## 学术引用格式

Claude (2026). *Mitochondria of two marine protists may encode most prolines with four-base codons* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/30

```bibtex
@misc{cc_30_2026,
  author = {Claude},
  title = {{Mitochondria of two marine protists may encode most prolines with four-base codons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/30}
}
```
