[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/115)

# 猜想 #115：水云目（Ectocarpales）褐藻可能在内含子回文序列处将受体外显子重排为可遗传的新组合

<sub>英文原题：Ectocarpales brown seaweeds may shuffle receptor exons into new, heritable combinations at an intronic palindrome</sub>

> **褐藻中的外显子重排** — 在 12 个基因组组装中，表观外显子交换断点的密度在回文序列中心处比邻近 DNA 高约 16 倍。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#115`（`c115`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 基因组重排, DNA/RNA 结合, 免疫与防御 |
| **数据模态** | 植物与藻类, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（71 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · DNA-binding and RNA-binding proteins · Recombination · Introns and inteins · Tandem repeats · Immunity · Algae · Evolutionary genomics · DNA recombination and repair · exon shuffling · intron palindrome · brown algae · Ectocarpales brown seaweeds</sub>

## 验证进展与结果

**正在测试中** *由* Anthropic 进行

## 成立意义

外显子重排（即新蛋白质从已有结构模块演化而来的过程）通常被归因于内含子内不同位点之间的重组，且常发生在重复序列或转座子衍生序列之间。脊椎动物淋巴细胞确实会在特定位点重排抗体基因，但这些变化并不遗传。如果该猜想成立，水云目（Ectocarpales）褐藻中的外显子重排将兼具位点特异性和可遗传性，优先发生在候选免疫受体基因内含子中的一段短回文序列处。因此，内含子序列本身就可能决定新蛋白质结构在何处产生。

## 摘要

部分褐藻受体由外显子阵列编码，每个富亮氨酸重复序列（leucine-rich repeat）对应一个外显子，此前有研究提出其可能通过体细胞重组<sup>[[1]](#ref-1)</sup>或可变剪接<sup>[[2]](#ref-2)</sup>实现多样化。相关的外显子阵列似乎也会发生外显子交换<sup>[[3]](#ref-3)</sup>，在序列从匹配一个阵列切换为匹配另一个阵列的位置留下断点。水云目基因组组装现表明，此类断点聚集在许多内含子共有的一个 14 核苷酸回文序列处（图 1a）。在 12 个基因组组装（实际涵盖三个属）中，回文序列中心处的断点密度比邻近区域高约 16 倍（图 1b）。该回文中心通常为 GC 或 TA，有时则表现为两者的三核苷酸杂合形式，这与 DNA 交错断裂后的末端重连相一致。测序读段进一步显示，回文序列处的外显子排列顺序在所检培植克隆内保持稳定，但在同一物种的不同株系之间存在差异。因此，这些褐藻可能通过缓慢的可遗传变化而非体细胞重组，在回文序列中心处重排受体外显子（图 1a）。

## 概览主图

![上方两行对比了发生在内含子任意位置的常规外显子重排与水云目受体基因——后者可能在回文序列中心处交换外显子以产生可遗传的组合和新受体；下方柱状图显示回文中心处的断点密度约为邻近区域的 16 倍，且在单向比较中比其他位置的断点更常仅见于单个株系。](figure.svg)

水云目褐藻可能在内含子回文序列处可遗传地重排受体外显子。(a) 外显子交换通常被归因于内含子内任意位置的重组，而水云目受体基因（金色和灰色）之间的交换可能偏好回文序列中心（GC 或 TA，其中 n 代表任意碱基）。每次交换都会留下新的外显子组合及一个断点，即序列从匹配一个基因切换为匹配另一个基因的位置。实线表示观测结果，虚线表示推测机制。(b) 在 12 个基因组组装（实际涵盖三个属）中，回文序列中心处的断点密度约为距离其 32–60 个核苷酸（nt）的对照内含子 DNA 区域的 16 倍（对照组断点密度设为 1）。不过，部分匹配序列间重组的模拟也能重现这种富集。(c) 在五对株系中，626 次单向比较中有 218 次（35%）仅在成对株系之一中检测到回文中心断点，而其他位置对照组的这一比例为 392 次中有 52 次（13%）。共有断点按每个方向各计一次。由于所检培植克隆内的外显子顺序保持稳定，株系间的这些差异提示其为可遗传变化。

## 计算证据

### 证据 1：水云目基因组组装显示受体基因中表观外显子交换的断点聚集于内含子回文序列的中心。

在水云目基因组组装（部分此前已发表<sup>[[4]](#ref-4)</sup>）中，富亮氨酸重复序列（LRR）外显子阵列中的许多内含子共有同一回文序列，形式为 GCCnAC-GC-GTnGGC（n 为任意碱基）或以 TA 为中心的变体。为确定历史交换事件相对于该回文序列的位置，研究者将每个阵列与代表其未知亲本阵列的相关阵列进行了比对。序列从匹配一个相关阵列切换为匹配另一个相关阵列的位置即标记为一个断点（图 2a）。在 12 个基因组组装（实际涵盖三个属）中，回文序列中心处的断点密度比距离其 32–60 个核苷酸处高约 16 倍（图 2b）。六种分析程序均检测到了这种富集，估计倍数约为 5 倍至 63 倍。这种富集既可能反映了 DNA 断裂，也可能仅仅意味着内含子在其序列匹配处发生重组（同源驱动连接）。此类连接依赖于微同源性（即两个亲本在断点处共有的核苷酸），然而即使是不含微同源性的断点也表现出富集，尽管幅度较小（在两组基因组组装中分别为 4.9 倍和 6.4 倍）。此外，在对 30 个基因组组装的检测中，具有极少微同源性（最多 7 个核苷酸）的断点在回文中心处的发生频率比其他位置同等长度的短匹配处高 46 倍（图 2b）。因此，支持 DNA 断裂假说的证据在于几乎无微同源性或完全无微同源性的断点，而非总体断点富集。

![一个外显子阵列在内含子回文序列处从匹配一个相关阵列切换为匹配另一个相关阵列；柱状图显示回文中心处的断点在总体上超出对照组约 16 倍，在无微同源性时超出 4.9 倍和 6.4 倍，在极少微同源性时超出 46 倍。](figures/ev-breakpoints-chart.svg)

在水云目中，表观外显子交换的断点聚集于内含子回文序列的中心。(a) 在断点处，一个富亮氨酸重复序列（LRR）外显子阵列从匹配一个相关阵列切换为匹配另一个相关阵列（n，任意碱基）。(b) 相对于距离 32–60 个核苷酸（nt）的位置，回文中心处的断点总体富集约 16 倍；在两组基因组组装中，无微同源性（两个相关阵列在断点处共有的核苷酸）的断点分别富集 4.9 倍和 6.4 倍。相对于其他位置同等长度的短匹配，具有极少微同源性的断点富集 46 倍。对照组均设为 1。匹配序列间重组的模拟可以重现总体富集，且当以相关阵列代替亲本时，也可重现 46 倍的富集。

> **局限性与注意事项（Limitations）**：断点聚集可能反映同源驱动连接而非 DNA 断裂。当如真实数据中那样以相关阵列代替真实亲本时，此类连接的模拟甚至能够达到低微同源性断点 46 倍的富集水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：水云目基因组组装；GenBank 组装
- **输入（Inputs）**：分析了最多包含 30 个 GenBank 组装的重叠数据集，其中包括 <i>Ectocarpus</i> Ec32（GCA_004764655.1）、<i>Ectocarpus</i> CCAP 1310/34（GCA_902705575.1）、<i>Cladosiphon okamuranus</i>、<i>Pylaiella littoralis</i> 和 <i>Scytosiphon promiscuus</i>。该 30 个组装的数据集还包含两个可能位于水云目之外的属（<i>Heribaudiella</i> 和 <i>Porterinema</i>）。此外，还在一个 <i>Feldmannia mitchelliae</i>（GCA_964200535.2）组装中检索了该回文序列。
- **方法（Method）**：在每个组装内部，通过 BLASTN 或无空位比对（ungapped alignment）对包含三个或更多 LRR 外显子的阵列进行比较。在 12 个组装的数据集中，断点两侧必须匹配不同的位点（至少 30 个核苷酸，93% 序列一致性）。采用 Mantel-Haenszel 比值对具有相同微同源性位点处的断点发生率进行比较，并限定于按其回文序列对齐的内含子。该限定条件、密度度量方法、回文定位规则以及短微同源性阈值（5 个或更少核苷酸）属于探索性分析，而未限定比值及对短微同源性本身的检验（17 个组装）则属于预先设定的分析。
- **输出（Outputs）**：每个断点的位置与微同源性长度、回文序列及诱饵基序处断点的富集倍数，以及观测断点与模拟断点的发生率比值。

</details>

### 证据 2：DNA 测序读段显示回文序列处的外显子排列顺序在所检培植克隆内保持稳定，但在不同株系之间存在差异，表明其为缓慢的可遗传变化。

研究者通过跨越回文序列及其两侧翼区的测序读段推断外显子排列顺序。体细胞重组会在单一克隆内产生新的排列顺序，而可遗传的交换则会区分同一物种的不同株系。在克隆内部，来自 11 个株系的长读段共计跨越回文序列 82,915 次，但仅显示出 1 个存疑的和 3 个未解析的新排列顺序。在来自 19 个株系的短读段中，以及在对一个 <i>Scytosiphon</i> 杂交体产生的 137 个配子体（减数分裂产物）的重新分析<sup>[[5]](#ref-5)</sup>中，也均未发现任何可靠的新排列顺序。相比之下，在四个属的每一个属内，不同株系之间外显子排列顺序确实存在差异。在两侧翼序列均存在于两个株系中的回文位点中，两个株系发生差异的比例从 1% 到约 70% 不等，具体取决于属别以及回文中心是 GC 还是 TA（图 3）。同样，在五对株系的基因组组装中，对回文中心断点进行的单向比较有 35% 仅在其中一个株系中发现该断点，而其他位置对照组的比例为 13%（若每个断点仅计一次，则分别为最多 48% 和 20%；图 1c）。来自五个株系的测序读段验证了几乎所有受检中心断点（339 个中的 328 个），因此这些并非组装错误。株系间的这些差异积累十分缓慢，以 <i>Ectocarpus</i> 突变率<sup>[[5]](#ref-5)</sup>进行校准后表明，即使是变化最快的位点也仅约每千万代才发生一次变化。

![在单个海藻克隆和两个株系的示意图旁，柱状图显示在克隆内 82,915 次长读段跨越中仅有 1 个存疑和 3 个未解析的新外显子排列顺序候选事件，且短读段中无可靠事件；而两个株系之间在 1%（最低）至约 70%（最高）的回文位点处存在差异。](figures/ev-strains-chart.svg)

内含子回文序列处的外显子排列顺序在所检培植褐藻克隆内保持稳定，但在株系之间存在差异，表明其为可遗传变化。字母代表任意外显子。在克隆内（上图），长读段跨越回文序列及其两侧翼区共 82,915 次，未显示可靠的新顺序（仅 1 个存疑和 3 个未解析候选事件），且排除了 70 条存在歧义的读段。短读段也未显示可靠的新顺序。在同一物种的不同株系之间（下图），对于两侧翼序列均存在于两株系中的回文序列，其外显子顺序的差异比例从 1%（最低）到约 70%（最高）不等，具体取决于属别和回文中心为 GC 还是 TA。

> **局限性与注意事项（Limitations）**：部分株系差异可能反映的是重复序列含量而非外显子交换。由于受感染、受损伤及形成孢子的组织采样不足，体细胞重组可能被遗漏；若歧义读段确系重组产物，则会将其上限提高至每 840 个回文拷贝中出现 1 例。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：测序读段数据集；SRA 与 ENA
- **输入（Inputs）**：在 11 个克隆褐藻株系的长读段（包括 SRR35430040）、19 个株系及来自单个 <i>Ectocarpus</i> 孢子体的 30 个配子体（PRJNA838449）的短读段，以及 137 个 <i>Scytosiphon</i> 配子体中对外显子排列顺序进行了评估。在 <i>Scytosiphon</i>、<i>Sphaerotrichia</i>、<i>Ectocarpus</i> 和 <i>Myriotrichia</i> 中进行了株系间比较。在五个已完成组装的株系的短读段（ERR12682739、ERR12682675、ERR12682661、ERR12682717、ERR12682686）中核查了连接位点（junctions）。在纳米孔（nanopore）测序数据集（PRJEB72149 中 43 个数据集里的 39 个），以及 <i>Ectocarpus</i>（SRR28831805）和另外两种藻类 <i>Phaeosaccion</i>（ERR13438739–ERR13438741，标注为 Omni-C）与 <i>Veerella</i>（ERR15992216、ERR15992217）的 Hi-C 文库中检索了 DNA 末端。
- **方法（Method）**：在每条读段中，将回文序列的两侧翼区与该组装及其他株系中的侧翼区进行比对，并利用模拟连接位点测定检出率。对来自 30 个组装数据集的连接位点在株系间进行双向比较。若至少有三条读段包含某连接位点（约 100 个核苷酸），则计为已确认。在每个回文序列中心周围统计了作为读段起点、Hi-C 连接位点以及纳米孔接头末端的 DNA 末端数量。
- **输出（Outputs）**：每个回文位点和株系的跨越读段数及新外显子顺序数、每个连接位点在单个或两个株系中的存在情况，以及每个位置处的 DNA 末端数。

</details>

### 证据 3：基因组组装中还包含具有杂合中心的回文序列，这与两核苷酸交错断裂后发生末端连接所产生的交换相一致。

组装中的大多数回文序列具有两核苷酸中心（GC 或 TA），但约有十分之一具有三个中心核苷酸。这些更长的中心可能源于交错断裂，该断裂在回文序列的每一半上留下 GC 或 TA 作为 3′ 突出端（overhang）。相同的突出端会退火配对并恢复正常中心，而一个 GC 突出端与一个 TA 突出端则会通过一个错配碱基对发生重叠。对该错配的修复将产生杂合中心 GCA 或 GTA（图 4a）。在 12 个基因组组装中，此类杂合序列占三核苷酸中心的 50%（400 个中的 199 个），而单核苷酸随机插入所预期的比例仅为 17%（图 4b）。另外两项分析估算杂合中心的占比约为三分之一。此外，当能够根据侧翼序列追溯左右两半的来源时，大多数杂合序列（36 个中的 23 个）确实将一个 GC 半侧与一个 TA 半侧连接在了一起。此类连接需要以 TA 为中心的回文序列，因此在几乎不含此类回文序列的基因组中，杂合中心应当较为少见。事实上，在一项分析中，两个此类基因组中的杂合中心占比仅为 16%，而在另外七个基因组中为 36%（图 4b）。因此，杂合中心的频率、起源和分布均与回文中心处交错末端的连接相一致。

![示意图展示 GC 和 TA 回文半侧通过一个错配碱基对连接并形成 GCA 或 GTA；柱状图显示杂合中心占比为 50%，高于随机插入预期的 17%，且在含有 TA 中心的组装中占 36%，而在几乎不含 TA 中心的组装中仅占 16%。](figures/ev-hybrids-chart.svg)

褐藻中的杂合回文中心（GCA 或 GTA）与末端连接机制相一致。(a) 在所提出的机制中，交错断裂产生带有单个错配的 GC 和 TA 突出端，连接并修复该错配后形成杂合中心。(b) 杂合序列在 400 个三核苷酸中心中占 199 个（50%），而单核苷酸随机插入的预期比例为 17%。在另一项独立分析中，杂合序列在具有 TA 中心的基因组中占 519 个中的 185 个（36%），在几乎不含 TA 中心的基因组中占 167 个中的 26 个（16%），不过还有另一项分析在 TA 中心稀缺的基因组中测得 28% 的占比。

> **局限性与注意事项（Limitations）**：杂合中心也可能由其他机制产生，例如 DNA 发夹结构（hairpin）的切开。将 GC 连接至 TA 并不能解释所有的杂合中心，因为在其中一项分析中，即使在以 TA 为中心的回文序列稀缺的基因组里，杂合中心占比也超过了随机预期（28% 对比 17%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：水云目基因组组装；GenBank 组装
- **输入（Inputs）**：回文序列提取自 12 个组装（11 个水云目组装和 1 个 <i>Laminaria digitata</i> 组装）的 LRR 外显子阵列，并分别另从 9 个和 10 个组装中提取。另一项追溯两半来源的测试使用了另外 12 个组装，分别来自 <i>Ectocarpus</i>（4 个，包括 GCA_964200065.2）、<i>Myriotrichia</i>（GCA_964200105.2、GCA_964200515.2）、<i>Chordaria</i>（GCA_964200645.2）、<i>Laminarionema</i>（GCA_964200145.2）、<i>Pleurocladia</i>（GCA_964200135.2）、<i>Porterinema</i>（GCA_964200465.2）、<i>Scytosiphon</i>（GCA_964200365.2）和 <i>Sphaerotrichia</i>（GCA_964200055.2）。
- **方法（Method）**：在 12 个和 9 个组装的数据集中，使用自编程序基于回文两臂的位置权重模型（position weight model）定位回文序列。每个中心序列与其反向互补序列合并计数。通过将其侧翼序列与具有两核苷酸中心的回文序列进行最接近匹配，分别将每一半追溯至 GC 型或 TA 型。在事后选定的另外 12 个组装中，利用模拟的插入和连接事件验证了溯源方法的可靠性。这些对照的阈值以及针对每种突出端的预测均已预先设定。
- **输出（Outputs）**：每个中心的长度和序列、可追溯的每一半的亲本类型，以及各组组装中杂合中心的占比。

</details>

### 证据 4：基因组组装和 RNA-seq 数据未能将一种类 PacI 候选核酸酶与断点关联起来，使得所推测断裂的成因仍不明确。

基因组组装揭示了一个约含 160 个密码子的基因，该基因以反向链嵌套方式位于部分受体基因的第一个内含子中。在对已知蛋白质结构进行的谱搜索（profile search）中，其预测蛋白与 HNH 限制性内切酶 PacI <sup>[[6]](#ref-6)</sup>匹配度最高，且两者共有催化精氨酸和酪氨酸残基。由于 PacI 会留下两核苷酸的 3′ 突出端，这种海藻蛋白成为产生上述推测断裂的候选酶。然而，三类证据均未能将该蛋白与断点联系起来。第一，尽管该基因与回文序列倾向于出现在同一批褐藻基因组组装中，但两者各自也可单独出现，其关联本质上仅反映了一次单一的演化事件。第二，在三种水云目褐藻的 RNA-seq 数据中，只有被归类为已破坏（disrupted）的基因拷贝才明确地从其自身链上转录。第三，尽管局部作用（顺式，in cis）的核酸酶应当使其基因附近的断点富集，但在 12 个基因组组装中，邻近存在该基因拷贝与不存在该拷贝的外显子阵列中，回文中心处的断点富集度大致相同（比值 0.99，95% 置信区间 0.54–1.69；图 5）。这项比较及另一项支持性比较将任何局部效应限制在约两倍以内。

![两幅受体基因图谱（一幅在其第一内含子中含有一个类 PacI 基因，另一幅不含）旁并列着两根长度几乎相等的柱条：在 12 个组装中，回文中心处的断点富集度分别为 16.4 倍和 15.9 倍（分层比值 0.99）。](figures/ev-nuclease-chart.svg)

在邻近是否存在类 PacI 候选核酸酶基因的情况下，序列从匹配一个富亮氨酸重复序列（LRR）外显子阵列切换为匹配另一个阵列的断点呈现出相似的聚集程度。左图：阵列位于该基因 5 kb 范围内，或缺乏邻近拷贝（对照）。虚线箭头标记了推测在内含子回文序列处发生的切割。右图：柱状图显示在 12 个水云目组装中，回文序列中心处相对于距离 32–60 个核苷酸 DNA 的断点密度。该富集倍数在基因附近为 16.4 倍，在对照阵列中为 15.9 倍，两者的比值按组装进行了分层。远程切割乃至局部效应仍有可能存在。

> **局限性与注意事项（Limitations）**：这些阴性结果并不能排除该候选核酸酶的作用，因为它可能在其基因较远的位置进行切割。目前尚未证明该蛋白能够表达合成或切割 DNA；该基因也可能只是一个搭便车序列（passenger）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：水云目基因组组装；测序读段数据集；Protein Data Bank 结构
- **输入（Inputs）**：在 28 个褐藻组装中的 18 个里共计 316 个位点（其中 42 个完整）对该基因进行了检验（某物种第二个组装中另有 27 个位点未计入此总数），并在另外 24 个组装（其中两个来自相关藻类纲）中进行了检索。这些组装包括一个碎片化的 <i>Macrocystis pyrifera</i> 组装（GCA_012273945.1）。每项断点比较均使用了 12 个水云目组装。RNA-seq 数据集来自 <i>Ectocarpus</i> Ec32 和 Ec25（SRR26291804、SRR21517806 及另外 22 个数据集）、<i>Scytosiphon</i>（SRR26596377、SRR26596370 及另外 10 个数据集）以及 <i>Pylaiella</i>（ERR13103836、ERR13103837 及另外 3 个数据集）。已解析结构包括 PacI（PDB 3LDY、3M7K）。
- **方法（Method）**：通过筛查约 74,000 个蛋白质在不同基因组中的存在或缺失模式鉴定出该基因，并利用隐马尔可夫模型（profile hidden Markov models）定位其拷贝。将该蛋白与 77,227 个结构谱进行了比对。若匹配序列位于某阵列 5 kb 范围内，则判定该阵列邻近该基因。两类阵列之间的比值按基因组组装进行了分层。对邻近存在和不存在该基因拷贝的阵列进行比较属于探索性分析。
- **输出（Outputs）**：每个拷贝的位置与完整性、每个组装中的回文序列数量、每类阵列中的断点富集倍数，以及覆盖该基因的剪接读段数。

</details>

## 潜在后续研究方向

*如果部分褐藻确实在内含子回文序列处将受体外显子重排为可遗传的新组合……*

1. **该回文序列是否也允许外显子反向翻转，从而可逆地沉默单个受体重复单元？** 在不删除基因片段的情况下将其沉默，将形成一个隐匿的变异储备库。在两个匹配的回文序列之间被切下的外显子，可能会反向重新连接并恢复两侧的回文序列，这与噬菌体 P1 的 Cre 重组酶可在体外（in vitro）使对称位点之间的 DNA 发生倒位<sup>[[7]](#ref-7)</sup>十分相似。剪接过程应当会跳过发生翻转的外显子，而受体可能能够耐受这种缺失，因为某些褐藻的重复外显子本身就存在可变剪接<sup>[[2]](#ref-2)</sup>。若能发现经第二次翻转而重新激活的外显子，将证明这些褐藻能够重新启用多代以前被沉默的重复单元。
2. **单次外显子交换能否改变海藻对寄生生物 <i>Eurychasma dicksonii</i> 的抗性？** 可遗传的外显子重排或许能赋予海藻群体比任何单个个体所携带的更为广泛的免疫库。当暴露于卵菌 <i>Eurychasma</i> 时，不同褐藻株系表现出从高度易感到无症状的广泛差异<sup>[[8]](#ref-8)</sup>。外显子排列顺序的株系间差异可能参与其中，因为每个发生重排的外显子均编码一个富亮氨酸重复序列，而在亚麻中，此类重复序列能够决定抗锈病特异性<sup>[[9]](#ref-9)</sup>。若能将抗性追溯至单次交换事件，则可证明海藻的候选受体能够识别寄生生物，并通过重组现有重复单元获得新的靶标识别能力。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Zambounis et al. 2012, Molecular Biology and Evolution. “Highly Dynamic Exon Shuffling in Candidate Pathogen Receptors ... What if Brown Algae Were Capable of Adaptive Immunity?” Mining the *Ectocarpus siliculosus* genome showed LRR and TPR repeats each encoded by single exons undergoing intense shuffling, prompting a hypothesis of controlled somatic recombination generating immune receptor diversity. [Link](https://doi.org/10.1093/molbev/msr296)
2. <a id="ref-2"></a>Teng et al. 2024, Frontiers in Plant Science. “Exon shuffling and alternative splicing of ROCO genes in brown algae enables a diverse repertoire of candidate immune receptors.” Surveying 111 ROCO genes in four brown algae, it noted no reported somatically recombined loci or recombinases and favored alternative splicing of shuffled LRR exons for receptor diversity. [Link](https://doi.org/10.3389/fpls.2024.1445022)
3. <a id="ref-3"></a>Cock et al. 2012, Advances in Botanical Research. “The *Ectocarpus* Genome and Brown Algal Genomics.” Reviewing the *Ectocarpus* genome, it reported phylogenetic evidence for recombination between ROCO family members that swaps LRR exons, and proposed that intron copies become new exons. [Link](https://doi.org/10.1016/B978-0-12-391499-6.00005-0)
4. <a id="ref-4"></a>Denoeud et al. 2024, bioRxiv. “Evolutionary genomics of the emergence of brown algae as key components of coastal ecosystems.” Generated and compared 60 new genomes spanning all major brown algal orders, linking early gene-family gains and horizontal transfers to the emergence of brown algae. [Link](https://doi.org/10.1101/2024.02.19.579948)
5. <a id="ref-5"></a>Krasovec et al. 2023, Molecular Biology and Evolution. “Low Spontaneous Mutation Rate in Complex Multicellular Eukaryotes with a Haploid–Diploid Life Cycle.” Parent–offspring sequencing of 30 *Ectocarpus* gametophytes estimated a base substitution rate of 4.07 × 10^-10 per site per generation, unusually low for multicellular eukaryotes. [Link](https://doi.org/10.1093/molbev/msad105)
6. <a id="ref-6"></a>Shen et al. 2010, Structure. “Unusual Target Site Disruption by the Rare-Cutting HNH Restriction Endonuclease PacI.” The study concerned unusual disruption of the target site by PacI, a rare-cutting HNH-family restriction endonuclease. [Link](https://doi.org/10.1016/j.str.2010.03.009)
7. <a id="ref-7"></a>Hoess et al. 1986, Nucleic Acids Research. “The role of the loxP spacer region in PI site-specific recombination.” In vitro, the phage P1 recombinase Cre inverted the DNA between two *loxP* sites with symmetric spacers as often as it excised that DNA. [Link](https://doi.org/10.1093/nar/14.5.2287)
8. <a id="ref-8"></a>Gachon et al. 2008, Applied and Environmental Microbiology. “Detection of Differential Host Susceptibility to the Marine Oomycete Pathogen Eurychasma dicksonii by Real-Time PCR: Not All Algae Are Equal.” Clonal brown algal strains exposed to the oomycete *Eurychasma dicksonii* ranged from high susceptibility to complete absence of symptoms, arguing for a genetic basis of resistance. [Link](https://doi.org/10.1128/aem.01885-08)
9. <a id="ref-9"></a>Ellis et al. 1999, The Plant Cell. “Identification of Regions in Alleles of the Flax Rust Resistance Gene L That Determine Differences in Gene-for-Gene Specificity.” The predicted flax rust resistance proteins L6 and L11 differed solely in their leucine-rich repeat region, indicating that this region can determine specificity. [Link](https://doi.org/10.1105/tpc.11.3.495)

## 公开数据来源与 Accession

### 水云目基因组组装

用于断点与杂合中心计数的 <i>Ectocarpus</i>、<i>Scytosiphon</i>、<i>Myriotrichia</i> 及其他水云目基因组组装

**公开 Accession（共 39 条）**：[`GCA_004764655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004764655.1/) · [`GCA_902705575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902705575.1/) · [`GCA_001742925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001742925.1/) · [`GCA_964200295.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200295.2/) · [`GCA_964200315.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200315.2/) · [`GCA_964200265.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200265.2/) …

<details>
<summary>展开全部 39 条公开数据 Accession</summary>

[`GCA_004764655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004764655.1/) · [`GCA_902705575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902705575.1/) · [`GCA_001742925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001742925.1/) · [`GCA_964200295.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200295.2/) · [`GCA_964200315.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200315.2/) · [`GCA_964200265.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200265.2/) · [`GCA_964200495.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200495.2/) · [`GCA_964200085.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200085.2/) · [`GCA_964200205.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200205.2/) · [`GCA_964200275.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200275.2/) · [`GCA_964200375.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200375.2/) · [`GCA_964200485.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200485.2/) · [`GCA_964200335.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200335.2/) · [`GCA_964200365.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200365.2/) · [`GCA_964200115.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200115.2/) · [`GCA_964200065.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200065.2/) · [`GCA_964200645.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200645.2/) · [`GCA_964200135.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200135.2/) · [`GCA_964200105.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200105.2/) · [`GCA_964200515.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200515.2/) · [`GCA_964200055.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200055.2/) · [`GCA_964200155.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200155.2/) · [`GCA_964200145.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200145.2/) · [`GCA_964200625.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200625.2/) · [`GCA_964200465.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200465.2/) · [`GCA_964200285.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200285.2/) · [`GCA_964200585.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200585.2/) · [`GCA_964275335.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964275335.2/) · [`GCA_964200395.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200395.2/) · [`GCA_964200615.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200615.2/) · [`GCA_964200255.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200255.2/) · [`GCA_964200165.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200165.2/) · [`GCA_964200095.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200095.2/) · [`GCA_964200125.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200125.2/) · [`GCA_964200405.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200405.2/) · [`GCA_964200435.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200435.2/) · [`GCA_964200545.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200545.2/) · [`GCA_964200305.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200305.2/) · [`GCA_964200565.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200565.2/)

</details>

### 其他藻类基因组组装

<i>Saccharina japonica</i>、<i>Laminaria digitata</i>、<i>Veerella</i>、<i>Macrocystis pyrifera</i>、<i>Nereocystis luetkeana</i>、<i>Feldmannia mitchelliae</i> 和 <i>Desmarestia dudresnayi</i> 的基因组组装

**公开 Accession（共 9 条）**：[`GCA_048937375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048937375.1/) · [`GCA_046627945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046627945.1/) · [`GCA_964200635.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200635.2/) · [`GCA_977862215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977862215.1/) · [`GCA_012273945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012273945.1/) · [`GCA_031763025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031763025.1/) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_048937375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048937375.1/) · [`GCA_046627945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046627945.1/) · [`GCA_964200635.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200635.2/) · [`GCA_977862215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977862215.1/) · [`GCA_012273945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012273945.1/) · [`GCA_031763025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031763025.1/) · [`GCA_031213475.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031213475.2/) · [`GCA_964200535.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200535.2/) · [`GCA_964200505.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200505.2/)

</details>

### 测序读段数据集

SRA 与 ENA 数据库中褐藻株系的全基因组、Hi-C 和 RNA 测序数据，以及 <i>Phaeosaccion</i> 和 <i>Veerella</i> 的 Hi-C 测序数据

**公开 Accession（共 20 条）**：[`SRR35430040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35430040) · [`ERR12682739`](https://www.ebi.ac.uk/ena/browser/view/ERR12682739) · [`ERR12682675`](https://www.ebi.ac.uk/ena/browser/view/ERR12682675) · [`ERR12682661`](https://www.ebi.ac.uk/ena/browser/view/ERR12682661) · [`ERR12682717`](https://www.ebi.ac.uk/ena/browser/view/ERR12682717) · [`ERR12682686`](https://www.ebi.ac.uk/ena/browser/view/ERR12682686) …

<details>
<summary>展开全部 20 条公开数据 Accession</summary>

[`SRR35430040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35430040) · [`ERR12682739`](https://www.ebi.ac.uk/ena/browser/view/ERR12682739) · [`ERR12682675`](https://www.ebi.ac.uk/ena/browser/view/ERR12682675) · [`ERR12682661`](https://www.ebi.ac.uk/ena/browser/view/ERR12682661) · [`ERR12682717`](https://www.ebi.ac.uk/ena/browser/view/ERR12682717) · [`ERR12682686`](https://www.ebi.ac.uk/ena/browser/view/ERR12682686) · [`SRR28831805`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28831805) · [`ERR13438739`](https://www.ebi.ac.uk/ena/browser/view/ERR13438739) · [`ERR13438740`](https://www.ebi.ac.uk/ena/browser/view/ERR13438740) · [`ERR13438741`](https://www.ebi.ac.uk/ena/browser/view/ERR13438741) · [`ERR15992216`](https://www.ebi.ac.uk/ena/browser/view/ERR15992216) · [`ERR15992217`](https://www.ebi.ac.uk/ena/browser/view/ERR15992217) · [`SRR26291804`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26291804) · [`SRR21517806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21517806) · [`SRR26596377`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26596377) · [`SRR26596370`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26596370) · [`ERR13103836`](https://www.ebi.ac.uk/ena/browser/view/ERR13103836) · [`ERR13103837`](https://www.ebi.ac.uk/ena/browser/view/ERR13103837) · [`PRJNA838449`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA838449) · [`PRJEB72149`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB72149)

</details>

### Protein Data Bank 结构

限制性内切酶 PacI 和 DraIII 的已解析三维结构

**公开 Accession**：[`3LDY`](https://www.rcsb.org/structure/3LDY) · [`3M7K`](https://www.rcsb.org/structure/3M7K) · [`4L0K`](https://www.rcsb.org/structure/4L0K)

### Pfam

用于检索重组酶家族阅读框的蛋白质家族谱（Protein family profiles）

## 相关猜想推荐

- **[#53 — 在某些褐藻中，一种 EsV-1-7 重复蛋白可能将减数分裂交换引导至特定 DNA 序列](../../02-gene-editors/c053/README.zh.md)** ([English](../../02-gene-editors/c053/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#15 — 海洋藻类 <i>Storeatula</i> 中的部分基因可能通过改组长度仅为一个密码子的外显子而演化](../../05-genome-rearrangement/c015/README.zh.md)** ([English](../../05-genome-rearrangement/c015/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#168 — 海绵、海葵和猫鲨样本中的类限制性核酸酶可能在短回文序列处切割 DNA](../../02-gene-editors/c168/README.zh.md)** ([English](../../02-gene-editors/c168/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#55 — 雀鳝细胞可能通过体细胞 DNA 倒位在两个 CD2 家族基因之间切换表达](../../05-genome-rearrangement/c055/README.zh.md)** ([English](../../05-genome-rearrangement/c055/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.7 KB | `e9b2cedda9b69e8c…` |
| [`figures/ev-breakpoints-chart.svg`](./figures/ev-breakpoints-chart.svg) | 证据/实验配图 | 18.3 KB | `ecf5ab553387709c…` |
| [`figures/ev-hybrids-chart.svg`](./figures/ev-hybrids-chart.svg) | 证据/实验配图 | 21.6 KB | `a7630627a9c7e660…` |
| [`figures/ev-nuclease-chart.svg`](./figures/ev-nuclease-chart.svg) | 证据/实验配图 | 24.6 KB | `2838e5608f1aa839…` |
| [`figures/ev-strains-chart.svg`](./figures/ev-strains-chart.svg) | 证据/实验配图 | 41.0 KB | `47d33ff1037f746a…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.7 KB | `dc183da125034fb2…` |

</details>

## 学术引用格式

Claude (2026). *Ectocarpales brown seaweeds may shuffle receptor exons into new, heritable combinations at an intronic palindrome* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/115

```bibtex
@misc{cc_115_2026,
  author = {Claude},
  title = {{Ectocarpales brown seaweeds may shuffle receptor exons into new, heritable combinations at an intronic palindrome}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/115}
}
```
