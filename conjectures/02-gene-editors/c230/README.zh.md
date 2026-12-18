[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/230)

# 猜想 #230：部分 IS1380 转座子可能利用自身 RNA 引导 DDE 转座酶靶向 tRNA 基因

<sub>英文原题：Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes</sub>

> **与 tRNA 匹配的转座子尾部** — 这些转座子常位于 tRNA 基因下游 1 kb 以内，其与 tRNA 互补的尾部序列所转录的 RNA 可能在无需 Cas 蛋白的情况下引导转座子插入该位置。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#230`（`c230`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（6 条 Accession） · 8 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Mobile genetic elements · Transposons · Guide RNAs · tRNA · Microbiology · insertion sequences · RNA-guided transposition · tRNA genes · An IS1380-family insertion-sequence clade, mostly in Bdellovibrionota</sub>

## 成立意义

部分可移动遗传元件通过引导 RNA 与靶标配对来选择插入位点。迄今为止，研究发现 DDE 类转座酶仅在伴侣蛋白（如 CRISPR–Cas 效应蛋白）的协助下才能遵循引导 RNA 进行靶向。如果这一猜想成立，那么在细菌转座子的某一演化支中，元件自身编码的 RNA 便能够在无需这些伴侣蛋白的情况下引导 DDE 转座酶靶向 tRNA 基因。因此，转座子只需改变一段短 RNA 序列，即可演化出新的靶标偏好性。

## 摘要

转座子 IS608 通过自身 DNA 中的引导序列与靶标进行碱基配对 <sup>[[1]](#ref-1)</sup>，IS110 则通过自身编码的桥接 RNA（bridge RNA）<sup>[[2]](#ref-2)</sup>——亦被称为 seekRNA <sup>[[3]](#ref-3)</sup>——实现靶标配对，但两者均不使用 DDE 转座酶。V-K 型 CRISPR 相关转座子借助 crRNA 和 Cas 效应蛋白到达 tRNA 基因（图 1a）。长读长测序数据与基因组组装结果如今表明，主要分布于<i>Bdellovibrionota</i>（蛭弧菌门）中的某一 IS1380 演化支的 DDE 转座子，常常位于 tRNA 基因下游 1 kb 以内且指向该 tRNA 基因。在 80 个转座子谱系中，最新近的插入事件已有 48% 呈现这一排列方式，而邻近的其他转座酶基因及邻近随机靶位点的这一比例分别为 2.6% 和 0.24%（图 1b）。此外，这些转座子在转座酶基因之外的尾部区域还携带一段与 tRNA 互补的序列区段。在位于不同类型 tRNA 基因旁的近缘元件配对比较中，该区段通常与元件自身相邻 tRNA 的匹配度高于与其近缘元件相邻 tRNA 的匹配度（187 对对比 50 对）。因此，在该演化支的某一分支中已检测到的尾部 RNA，可能无需 Cas 蛋白即可通过碱基配对引导转座酶靶向 tRNA 基因（图 1a）。

## 概览主图

![CRISPR 相关转座子借助 crRNA 和 Cas 蛋白到达 tRNA 基因，而某一 IS1380 演化支则可能在无需 Cas 的情况下通过自身尾部 RNA 的碱基配对实现靶向；下方柱状图显示其近半数插入事件朝向 tRNA 基因，且其尾部区段通常与自身相邻 tRNA 的匹配度高于与近缘元件相邻 tRNA 的匹配度。](figure.svg)

主要分布于<i>Bdellovibrionota</i> 中的某一 IS1380 转座子演化支可能利用其尾部（即转座酶基因之外的区域）转录的 RNA 靶向 tRNA 基因。(a) V-K 型转座子使用 CRISPR RNA（crRNA）和 Cas 蛋白，而在其中一个分支中检测到的尾部 RNA 则可能在无 Cas 蛋白的情况下通过与 tRNA 基因（黄色）碱基配对来引导转座酶。虚线表示推测步骤。(b) 在该演化支中，最新近拷贝有 48% 的谱系（n；即相关拷贝群组）的插入朝向 tRNA 基因（位于下游 1 kb 以内并指向该 tRNA 基因），较古老拷贝的这一比例为 43%。最新近拷贝是指具有近乎完全相同的孪生拷贝，或占据一个在其余样本中亦被发现为空位点的位点。对照分别为该演化支以外的邻近转座酶基因（2.6%）以及邻近随机靶位点基序（0.24%）。(c) 在位于不同类型 tRNA 基因旁的近缘转座子非独立配对（n）中，尾部与 tRNA 呈松散互补的区段在 187 对中更匹配自身相邻的 tRNA，而在 50 对中更匹配近缘元件的 tRNA。紧邻该区段的对照窗口（相邻区域）的对应比例为 124 对 114。

## 计算证据

### 证据 1：长读长 DNA 测序数据与组装结果显示，某一 IS1380 演化支中无论新近还是古老拷贝，均有近半数位于 tRNA 基因下游 1 kb 以内。

研究人员通过转座子与宿主 DNA 的连接位点，定位了该演化支的拷贝——该演化支主要见于蛭弧菌门（<i>Bdellovibrionota</i>，在 265 个具有分类学名称的组装基因组中占 198 个）。若某一拷贝位于 tRNA 基因下游 1 kb 以内且其转座酶基因指向该 tRNA 基因，则计为朝向 tRNA 基因。在长读长数据中，该演化支有 56% 的连接位点朝向 tRNA 基因（在将某项大型研究单独分开统计的另一项计数中，这一比例为 41–45% 的谱系），而其他 IS1380 元件极少呈现此特征（图 2）。在 80 个谱系（相关拷贝群组）中，最新近拷贝已有 48% 朝向 tRNA 基因，频率与其他拷贝（595 个谱系中的 43%）大致相当。相比之下，该演化支以外的邻近转座酶基因以及邻近随机出现的该演化支靶位点基序中，分别仅有 2.6% 和 0.24% 具有此排列方式（图 2）。这种富集效应还延伸至 113 个带有转座印记的拷贝（即存在靶位点重复，且在同一位点亦观察到无插入状态）。在这些拷贝中，有 67 个位于 tRNA 基因下游 3 kb 以内，而随机期望值仅为 2 个。仅凭方向本身并不能说明靶向性，因为位于 tRNA 基因附近的其他插入序列也大多指向 tRNA 基因，但拷贝的位置分布提示其对 tRNA 基因下游靶标存在松散的偏好性。

![基因图谱显示一个 IS1380 拷贝位于 tRNA 基因下游 1 kb 以内且其转座酶基因指向该 tRNA 基因；柱状图显示该演化支最新近拷贝和较古老拷贝中分别有 48% 和 43% 的谱系、以及长读长连接位点中有 56% 呈此排列，而其他 IS1380 元件连接位点、其他邻近转座酶基因及邻近随机靶位点的对应比例分别为 1.9%、2.6% 和 0.24%。](figures/ev-junctions-chart.svg)

某一 IS1380 演化支中近半数拷贝朝向 tRNA 基因，即位于其下游 1 kb 以内且转座酶基因指向该 tRNA 基因。柱状图展示了最新近拷贝（48%）与较古老拷贝（43%）在各谱系（相关拷贝群组）中的这一占比，以及在与宿主 DNA 的长读长连接位点中的占比（56%，2,951 个中的 1,667 个）。最新近拷贝是指具有近乎完全相同的孪生拷贝，或占据一个在其余样本中亦被发现为空位点的位点。对照分别为其他 IS1380 元件的连接位点（209 个中的 4 个）、该演化支以外的邻近转座酶基因，以及邻近随机出现的该演化支靶位点基序。

> **局限性与注意事项（Limitations）**：拷贝位于 tRNA 基因附近的原因可能是插入后的自然选择，而非插入前的靶向引导。部分 IS110 和 ISL3 转座子尽管缺乏与 tRNA 互补的序列，也同样偏爱 tRNA 基因，因此该基因座本身的特征可能发挥了作用。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：长测序读长；基因组组装；宏基因组组装
- **输入（Inputs）**：该演化支的连接位点源自原始长读长数据，并排除了与转运-信使 RNA（tmRNA）互补或缺乏 tRNA 互补区段的类群。上述 113 个带有转座印记的拷贝属于来自 15 个谱系的稀有拷贝，其中 68 个来自同一项研究。
- **方法（Method）**：利用自定义程序识别连接位点。若某一拷贝的插入位点在公共组装基因组或同一次测序运行中亦被发现为空位点，或在同一样本中存在相似度达 99.5% 的孪生拷贝，则将其计为最新近拷贝。事先设定了 45% 的预测占比阈值。
- **输出（Outputs）**：分别针对该演化支、113 个带有转座印记的拷贝以及其他 IS1380 元件，统计了其相对于 tRNA 基因的位置和方向。

</details>

### 证据 2：近缘元件的序列比对表明，转座子尾部一段与 tRNA 互补的区段与其相邻 tRNA 之间存在松散的协同变异。

该区段与 tRNA 的 D 臂及受体链（acceptor strand）互补。为检验其是否随插入位点而变化，研究人员对位于不同类型 tRNA 基因下游的近缘元件配对进行了比较（图 3a）。在 187 对元件中，该区段与元件自身相邻 tRNA 的匹配度高于与其近缘元件相邻 tRNA 的匹配度，而相反情况仅见于 50 对（图 1c、3b）。在紧邻的对照窗口中，这种偏向几乎消失（124 对对比 114 对）。在第二组组装基因组中，整个尾部区域再次呈现出这种偏向（68 对对比 19 对），而另一对照——转座酶基因——则无此偏向（45 对对比 44 对；图 3b）。然而，这种匹配较为松散。在按氨基酸定义的 17 种 tRNA 类型中，该演化支两个主要分支里仅分别有 13% 和 29% 的情形以相邻 tRNA 类型匹配度最高，不过仍高于随机期望值（6%）。即便如此，当相同的尾部出现在多种类型的 tRNA 旁时，它与这些 tRNA 的匹配度通常仍高于近缘尾部（长读长数据中 76 个尾部中的 56 个）。匹配的区段原本也可能是捕获侧翼 DNA 的结果，但完全一致的 tRNA 序列片段十分稀少，这不支持侧翼序列捕获作为普遍来源。综合来看，这些比较结果支持碱基配对在位点选择中发挥了作用。

![在两个近缘转座子及其相邻的不同类型 tRNA 示意图旁，四组柱状图显示尾部区段在 187 对（对比 50 对）中、整个尾部在 68 对（对比 19 对）中更匹配自身相邻的 tRNA，而相邻窗口对照为 124 对 114，转座酶基因对照为 45 对 44。](figures/ev-tracking-chart.svg)

转座子尾部（即转座酶基因之外的区域）中一段与 tRNA 互补的区段，与其相邻 tRNA 之间存在松散的协同变异。(a) 在位于不同类型 tRNA 基因旁的近缘转座子配对中，将该区段分别与两条 tRNA 的 D 臂及受体链进行比对；在较大的分支及第 2 组数据中，还一并比对其 T 臂。(b) 在组装数据集 1 中，该区段在 187 对中更匹配自身相邻的 tRNA，而在 50 对中更匹配近缘元件的 tRNA；在数据集 2 中，整个尾部在 68 对中呈现此趋势，对比反向的 19 对。各自的对照——紧邻该区段的窗口与转座酶基因——比例分别为 124 对 114 和 45 对 44。各配对之间并非相互独立。

> **局限性与注意事项（Limitations）**：宿主碱基组成或 tRNA 对称性可能部分解释了转座子尾部为何与其相邻 tRNA 匹配。在某一组装基因组子集中，以其他宿主的 tRNA 作为对照时，转座酶基因表现出与尾部区段同等程度的残余偏向。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装；物种代表性基因组；长测序读长；tRNA 基因集
- **输入（Inputs）**：结合元件自身宿主及其他宿主的 tRNA 基因集，分析了来自约 520 个谱系的元件（主要位于宏基因组重叠群上）。第二组数据集包含来自其他组装基因组的 185 个谱系，其尾部序列一致性低于 90%。
- **方法（Method）**：利用自定义程序对每个尾部区段与每条 tRNA 进行匹配评分。配对元件的转座酶序列一致性超过 40%，近缘元件配对则超过 80%。对于上述 76 个尾部及来自同一转座酶类群（70% 一致性）的相关尾部，采用其他宿主的 tRNA 进行评分并剔除匹配度最高的类型。针对两项进一步检验（一项基于独立测序运行，另一项在第二组数据中按氨基酸类型进行）事先设定了统计学阈值。
- **输出（Outputs）**：记录每对元件中匹配度更高的 tRNA，并统计每个分支中相邻 tRNA 类型取得最高匹配度的频率。

</details>

### 证据 3：该演化支不同分支间的比较将尾部互补序列的一次获得和一次丢失与插入位点的相应转变联系起来。

研究人员利用转座子尾部发生的两起自然演化事件，检验互补性发生改变的元件是否如碱基配对靶向假说所预测的那样偏好不同的基因。在第一起事件中，一个亚分支获得了约 20 个与转运-信使 RNA（tmRNA）互补的核苷酸。在朝向 RNA 基因的连接位点中，该亚分支有 20 个中的 8 个位于 tmRNA 基因下游，而近缘元件的 52 个位点中无一如此（图 4a）。在第二起事件中，一个分支丢失了与 tRNA 互补的区段，其 34 个基因座中无一位于 tRNA 基因附近，而其姊妹分支的 37 个基因座中有 21 个位于 tRNA 基因附近（图 4b）。这两次转变均支持元件尾部序列与其基因组插入位置之间存在关联。

![四个转座子示意图下方的柱状图显示：在一个尾部获得约 20 个与 tmRNA 互补核苷酸的亚分支中，20 个连接位点中有 8 个位于 tmRNA 基因下游，而近缘元件中为 52 个中的 0 个；在一个丢失了 tRNA 互补区段的分支中，34 个基因座中有 0 个位于 tRNA 基因附近，而其姊妹分支中为 37 个中的 21 个。](figures/ev-events-chart.svg)

转座子尾部（即转座酶基因之外的区域）发生的两起单次演化改变均伴随着插入位点的转变。(a) 在一个获得约 20 个与转运-信使 RNA（tmRNA）互补核苷酸的亚分支中，朝向 RNA 基因的 20 个转座子–宿主连接位点里有 8 个位于 tmRNA 基因下游，而缺乏该序列的近缘元件中为 52 个中的 0 个。(b) 在一个丢失了 tRNA 互补区段的分支中，34 个基因座里有 0 个位于 tRNA 基因附近，而保留该区段的姊妹分支中为 37 个中的 21 个。尾部示意图仅标示发生变化的序列。

> **局限性与注意事项（Limitations）**：上述获得和丢失均属于单次演化事件，因此观察到的插入模式可能仅反映了共同祖先的遗传效应。此外，互补性最低的拷贝朝向 tRNA 基因的频率（45%）几乎与配对更好的近缘拷贝（48%）相近。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：长测序读长；基因组组装；宏基因组组装
- **输入（Inputs）**：互补序列获得事件基于该亚分支的 20 个连接位点及近缘元件的 52 个连接位点进行评估；丢失事件则基于该分支的 34 个基因座及其姊妹分支的 37 个基因座进行评估。此外还比较了 6 对尾部序列变异体。
- **方法（Method）**：利用自定义程序在发生序列改变的各分支及其最亲近的近缘分支中，对转座子相对于 tmRNA 和 tRNA 基因的位置进行评分。事先设定了互补性最低拷贝的判定标准。
- **输出（Outputs）**：统计每个分支中位于 tmRNA 基因下游的连接位点数量，或位于 tRNA 基因附近的基因座数量。

</details>

### 证据 4：序列比对表明该尾部可形成保守的 RNA 二级结构，且 RNA 测序读长显示该尾部在某一分支中被转录。

与已知的引导 RNA 类似，经过比对的尾部序列在包含一段可变序列（即此处的 tRNA 互补区段）的同时，还具有保守的结构特征。这些保守特征包括一个类似于 rRNA 操纵子的 boxA 基序，以及两条预计可形成假结（pseudoknot）的互锁螺旋。在 57 条不同的尾部序列中，有 50 条同时存在这两条螺旋，且其预测的碱基配对高度保守。在 32 条尾部序列的比对中，90.6% 的螺旋位点处于配对状态，而作为对照将配对伴侣位置进行偏移时，配对比例仅为 32–60%。此外，螺旋中的 10 对碱基里有 6 对发生了补偿性替换（compensatory substitutions），且 500 次随机打乱对照中无一显示出同等水平的配对率或共变程度。随后研究人员利用摆动碱基对（wobble pairs）确定了发生折叠的链，因为 G·U 配对在互补链上会变为 A·C 错配。在转座酶正义链（即其转录出的 RNA 可与 tRNA 配对的那条链）上，两个主要分支中的 G·U 配对数均多于 A·C 错配数（分别为 63 对配对对比 24 个错配，以及 31 对对比 6 个），且这种偏斜程度强于对照。结合覆盖其中一个分支尾部区域的 RNA 测序读长，这些结果提示存在一种与转座酶 mRNA 由同一条链转录而来的结构化 RNA。

> **局限性与注意事项（Limitations）**：仅凭二级结构和转录证据尚不足以证明尾部 RNA 确实与转座酶或 tRNA 结合。一项关于该区段与 tRNA 之间预期 G·U 配对的检验未能通过，本研究中另有至少 11 项其他检验亦未获支持。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Rfam；RNA 测序读长；焦点基因组组装
- **输入（Inputs）**：分析使用了来自近缘元件的 57 条不同尾部序列、32 条尾部序列的比对结果，以及来自其中一个分支的 RNA 测序读长。单序列折叠分析采用了基因组 `GCA_963719505.1` 的重叠群 `CAVRCF010000001.1` 上长度为 2,018 bp 的元件。
- **方法（Method）**：利用自定义程序统计序列比对、500 次打乱对照以及配对伴侣偏移对照中的碱基配对与共变情况。同时使用 RNAalifold 对序列比对进行了二级结构折叠，并对单条尾部序列进行了独立折叠并与打乱序列进行比较。针对目视挑选的螺旋所做的分析属于探索性分析。与 tRNA 之间 G·U 配对的检验以及上述 11 项及以上的其他检验均已事先设定。
- **输出（Outputs）**：记录了每条尾部的基序、互补区段及螺旋排布，以及配对位点数、补偿性替换数和 G·U 配对数。

</details>

## 潜在后续研究方向

*如果某一 IS1380 转座子演化支利用自身的引导 RNA 靶向 tRNA 基因……*

1. **引导 RNA 是否会捕获新生 tRNA 并搭乘 RNA 聚合酶前往插入位点？** 识别 RNA 而非 DNA 的引导分子将使转座子能够根据基因的转录活性来选择靶标。在该演化支的主要分支中，推测的引导序列与 tRNA 的 5′ 端区域呈松散互补，并携带 boxA——在大肠杆菌（<i>Escherichia coli</i>）中，boxA 基序有助于将核糖体 RNA 与 RNA 聚合酶连接起来 <sup>[[4]](#ref-4)</sup>。该引导序列或许能在 tRNA 折叠之前将其捕获，正如嗜热栖热菌（<i>Thermus thermophilus</i>）的 CRISPR 复合物通过新生 RNA 锚定到聚合酶上那样 <sup>[[5]](#ref-5)</sup>。由聚合酶携带转座酶可以解释转座子为何插入在 tRNA 基因下游，且无需 Cas 蛋白解旋 DNA。
2. **引导 RNA 是否会演化为追踪可在宿主间携带转座子的基因组岛？** 简单转座子无法独自离开宿主细胞，因此靶标选择可能决定了其传播范围。基因组岛作为原核生物 DNA 的可移动区段，通常整合在 tRNA 或转运-信使 RNA 基因处 <sup>[[6]](#ref-6)</sup>——这分别正是该演化支及其一个亚分支的表观靶标。苜蓿中华根瘤菌（<i>Sinorhizobium meliloti</i>）中的基因组岛偏好特定的 tRNA 基因 <sup>[[7]](#ref-7)</sup>，而微调至识别此类基因的引导 RNA 可将转座子拷贝恰好置于其下游、即基因组岛内部。解答这一问题或许能揭示单个引导 RNA 如何同时找到染色体“栖息地”与转移“载体”，而细菌 CRISPR 相关转座子则是将这两项职能分配给两条不同途径来完成的 <sup>[[8]](#ref-8)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Morero et al. 2018, Nucleic Acids Research. “Targeting IS608 transposon integration to highly specific sequences by structure-based transposon engineering.” Crystal structure and in vitro assays showed IS608 selects its TTAC target by base pairing with a transposon-encoded guide, and extended engineered pairing retargeted integration to 12- and 17-nt sites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5934647/)
2. <a id="ref-2"></a>Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” IS110 insertion sequences expressed a structured noncoding RNA that bound their recombinase and base-paired with both the target DNA and the element itself, and its two loops could be reprogrammed to direct insertion, excision and inversion. [Link](https://doi.org/10.1038/s41586-024-07552-4)
3. <a id="ref-3"></a>Siddiquee et al. 2024, Nature Communications. “A programmable seekRNA guides target selection by IS1111 and IS110 type insertion sequences.” In four IS1111 and one IS110 family elements, a short RNA from the noncoding region, the seekRNA, copurified with the transposase, was essential for transposition, and could be reprogrammed to a new target. [Link](https://doi.org/10.1038/s41467-024-49474-9)
4. <a id="ref-4"></a>Singh et al. 2016, mBio. “SuhB Associates with Nus Factors To Facilitate 30S Ribosome Biogenesis in Escherichia coli.” Experiments in *Escherichia coli* indicated that Nus factors and SuhB promoted ribosomal RNA maturation by forming a loop between the RNA’s boxA sequence and RNA polymerase. [Link](https://doi.org/10.1128/mbio.00114-16)
5. <a id="ref-5"></a>Liu et al. 2019, Nature Communications. “Target preference of Type III-A CRISPR-Cas complexes at the transcription bubble.” Binding to a nascent transcript tethered a type III CRISPR complex of *Thermus thermophilus* to the transcription elongation complex, without direct contact with RNA polymerase. [Link](https://doi.org/10.1038/s41467-019-10780-2)
6. <a id="ref-6"></a>Hudson et al. 2014, Nucleic Acids Research. “Islander: a database of precisely mapped genomic islands in tRNA and tmRNA genes.” A search of 2,168 prokaryotic genomes mapped 3,919 candidate genomic islands in tRNA and transfer-messenger RNA genes, which were described as the usual integration sites. [Link](https://doi.org/10.1093/nar/gku1072)
7. <a id="ref-7"></a>Vladimirova et al. 2024, International Journal of Molecular Sciences. “Hot Spots of Site-Specific Integration into the Sinorhizobium meliloti Chromosome.” In 27 *Sinorhizobium meliloti* strains, only some tRNA genes served as integration sites, and certain of these were hot spots for prophages or genomic islands. [Link](https://doi.org/10.3390/ijms251910421)
8. <a id="ref-8"></a>Hsieh and Peters 2024, Annual Review of Biochemistry. “Natural and Engineered Guide RNA–Directed Transposition with CRISPR-Associated Tn7-Like Transposons.” Bacterial Tn7 and its CRISPR-associated relatives were described as having two targeting pathways, one for a conserved chromosomal site and one for plasmids that move between cells. [Link](https://doi.org/10.1146/annurev-biochem-030122-041908)

## 公开数据来源与 Accession

### 焦点基因组组装

<i>CAKZJW01</i> sp963719505 基因组；元件位于重叠群的 42,790–44,807 位点

**公开 Accession**：[`GCA_963719505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963719505.1/) · [`CAVRCF010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/CAVRCF010000001.1)

### 转座酶家族模型

NCBIfam IS1380 等效同源蛋白（equivalog）模型及 Pfam DDE 转座酶轮廓谱（profiles）

**公开 Accession**：[`NF033539`](https://www.ncbi.nlm.nih.gov/genome/annotation_prok/evidence/NF033539/) · [`PF13701`](https://www.ebi.ac.uk/interpro/entry/pfam/PF13701/) · [`PF01609`](https://www.ebi.ac.uk/interpro/entry/pfam/PF01609/)

### tRNA 家族模型

用于确认 tRNA 基因的 Rfam tRNA 协方差模型

**公开 Accession**：[`RF00005`](https://rfam.org/family/RF00005)

### 物种代表性基因组

涵盖 185,579 个物种、每个物种一个基因组，用于检索相关元件

### 宏基因组组装

在已组装基因座调查中产出 69 个相关基因座的宏基因组数据

### 致谢

针对本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社群合作产生。

## 相关猜想推荐

- **[#303 — 部分细菌可移动元件可能编码多个分别识别不同插入位点的 RNA 环](../../02-gene-editors/c303/README.zh.md)** ([English](../../02-gene-editors/c303/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#183 — <i>Azospirillum</i>、<i>Endozoicomonas</i> 及一种蓝细菌中的 CRISPR 相关转座子可能替换两个向导靶点之间的宿主 DNA](../../02-gene-editors/c183/README.zh.md)** ([English](../../02-gene-editors/c183/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#323 — <i>Desulfobulbales</i> 细菌中的部分可移动元件可能由 CRISPR 引导的酪氨酸重组酶介导插入](../../02-gene-editors/c323/README.zh.md)** ([English](../../02-gene-editors/c323/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 46.0 KB | `1a7dbfff4811cd39…` |
| [`figures/ev-events-chart.svg`](./figures/ev-events-chart.svg) | 证据/实验配图 | 18.2 KB | `3ce38ed459199ba8…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 17.2 KB | `73105cd0b5205530…` |
| [`figures/ev-tracking-chart.svg`](./figures/ev-tracking-chart.svg) | 证据/实验配图 | 30.2 KB | `76ec4b8533f7b4ce…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.1 KB | `3b0f2442c0936c6e…` |

</details>

## 学术引用格式

Claude (2026). *Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/230

```bibtex
@misc{cc_230_2026,
  author = {Claude},
  title = {{Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/230}
}
```
