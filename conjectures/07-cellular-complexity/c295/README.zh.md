[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/295)

# 猜想 #295：缺乏信号识别颗粒的细菌的膜蛋白在异源表达时可能仍需要该颗粒

<sub>英文原题：Membrane proteins from bacteria lacking the signal recognition particle may still need it when heterologously expressed</sub>

> **信号识别颗粒丢失** — 膜蛋白到达细胞膜是否需要协助，部分取决于其所处的细胞环境。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#295`（`c295`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因进化, 遗传密码与翻译 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（19 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Protein targeting · Membrane proteins · Gene loss · Membrane protein biogenesis · Microbial evolutionary genomics · signal recognition particle · gene loss · membrane protein targeting · Diverse bacteria</sub>

## 验证进展与结果

**正在测试中**，<i>由</i>约翰斯·霍普金斯大学开展

## 成立意义

大多数细胞利用信号识别颗粒（SRP）将新生蛋白靶向递送至细胞膜以完成膜插入。部分细菌已经丢失了 SRP，人们原本可能会认为它们的膜蛋白已经适应了 SRP 的缺失。但如果该猜想成立，当这些蛋白由另一种细胞的机器合成时，它们反而仍会需要 SRP。在它们原本的宿主细胞中，较慢的翻译速率或膜结合 mRNA 可能使 SRP 变得并非必需。因此，对靶向因子的需求取决于合成该蛋白的细胞环境。

## 摘要

信号识别颗粒（SRP）通常被描述为在进化上普遍保守 <sup>[[1]](#ref-1)</sup>，但已有若干细菌被发现缺乏 SRP <sup>[[2]](#ref-2)</sup>，且 <i>Streptococcus mutans</i> 在其被敲除后仍能存活 <sup>[[3]](#ref-3)</sup>。在 <i>Escherichia coli</i> 中，较慢的翻译速度可部分代偿 SRP 的缺失 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，且有一种小蛋白在由膜结合 mRNA 翻译时无需 SRP 即可插入膜中 <sup>[[6]](#ref-6)</sup>。如今，一项对 126,387 个近乎完整的细菌基因组的调查发现，其中有 10,938 个既不编码 SRP 蛋白 Ffh 也不编码其受体 FtsY，这反映出该系统的多次独立丢失，且这种丢失延伸到了自由生活物种（图 1a）。在大多数缺乏 SRP 的支系中，SRP 所停靠的核糖体蛋白（uL29）已发生序列分化。相比之下，膜蛋白仍然保留了 SRP 通常识别的信号。在来自另一套基因组数据集的 30 个缺乏 SRP 的支系中，这些蛋白的首个跨膜螺旋的疏水性仍与保留 SRP 的近缘物种大致相当（图 1b）。因此，当由另一种细胞的机器合成时，来自缺乏 SRP 的细菌的膜蛋白可能与它们的直系同源物一样需要 SRP。

## 概览主图

![典型细菌中 SRP 将疏水性首个螺旋带至细胞膜，缺乏 SRP 的细菌仍保留该螺旋，而在异源宿主中其蛋白被推测在有 SRP 时可正常插入、无 SRP 时则插入不良；下方柱状图显示首个螺旋的疏水性几乎未变，且 uL29 在 52 个支系中的 40 个发生了分化。](figure.svg)

缺乏信号识别颗粒（SRP）的细菌的膜蛋白在异源表达时可能仍需要该颗粒。（a）SRP 通常停靠在核糖体蛋白 uL29 上，并识别新生蛋白疏水性的首个跨膜螺旋以进行膜插入。在缺乏 SRP 的细菌中，该螺旋仍然具有疏水性，但较慢的翻译或膜结合 mRNA 可能使 SRP 变得并非必需；而在异源宿主中，若没有 SRP，同一蛋白可能插入不良。实线表示观测结果，虚线表示推测。（b）在来自另一套基因组数据集的 30 个缺乏 SRP 的支系中，相对疏水性（首个螺旋减去后续螺旋）仅比保留 SRP 的近缘物种低 0.0006 ± 0.0019 kcal/残基。作为模拟对照，将首个螺旋削弱 3% 会使该指标降低 0.017 kcal/残基。（c）在被归类为缺乏 SRP 的 52 个支系中，有 40 个支系的 uL29 分化程度高于核糖体蛋白中位数，而随机期望值为 26 个支系。分化程度定义为相对于保留 SRP 的姐妹支系的序列保守性丧失。

## 计算证据

### 证据 1：基因组序列揭示数十个细菌支系缺乏 SRP 及其受体，但保留了用于插入膜蛋白的机器。

一项对 126,387 个近乎完整基因组的调查发现，有 10,938 个基因组既不编码 SRP 蛋白 Ffh，也不编码其受体 FtsY。这些基因组几乎全部（10,473 个）分布在跨越 36 个门的 52 个支系中。这些支系中的大多数基因组（8,066 个）来自 Patescibacteriota（即候选门辐射类群），这是一个小基因组门，此前已有报道称其许多成员缺乏两个 SRP 亚基 <sup>[[7]](#ref-7)</sup>。然而，SRP 在更大的基因组中也同样缺失，因为来自其他门的 2,407 个基因组中有 793 个超过了 2.5 Mb。在从这些支系抽样的基因组中开展的两项进一步检索均支持 SRP 的缺失。首先，灵敏度更高的 Pfam 谱仅在 208 个基因组中的 9 个里检测到 Ffh 的信号结合结构域，而保留 SRP 的姐妹支系中的全部 181 个基因组均检测到了该结构域。其次，SRP RNA 的一个保守基序仅在 104 个基因组中的 3 个里被发现，而姐妹支系 91 个基因组中有 71 个存在该基序。相比之下，编码膜插入机器组分的 <i>secY</i>、<i>secA</i> 和 <i>yidC</i> 在缺乏 SRP 的支系中各自存在于至少 96% 的基因组中。另一项针对 32,012 个物种的系统发育分析推断出大约 35 次 SRP 的独立丢失；若赋予 SRP 重新获得与丢失相同的权重，则推断出 22 次丢失。因此，细菌已多次丢失整套靶向系统。

> **局限性与注意事项（Limitations）**：仅凭丢失事件本身并不能证明膜蛋白仍然需要 SRP，因为它们的膜插入过程可能已经变得更容易。在最严格的系统发育分析中，GTP 酶基因 <i>lepA</i> 推断出的丢失次数几乎与 SRP 一样多。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组分类数据库（GTDB）；Pfam；细菌基因组序列
- **输入（Inputs）**：该调查使用了 126,387 个完整度至少为 90% 的细菌基因组、基因组分类数据库（GTDB）系统发育树、Pfam 结构域谱，以及 <i>E. coli</i> 的 Ffh 和 FtsY 序列。另一项独立的系统发育分析涵盖了 GTDB 中 189,801 个细菌物种中的 32,012 个。
- **方法（Method）**：使用 DIAMOND 在基因组中检索 Ffh（阈值 200 bits）和 FtsY（阈值 170 bits），并将同时缺乏两者的基因组在 GTDB 树上归类为至少包含五个基因组的支系。随后，在从这些支系及其姐妹支系抽样的基因组中，使用 Pfam 谱检索蛋白质组，并在 DNA 中检索 SRP RNA 第 8 螺旋的碱基配对基序。系统发育分析在树的三种处理方式下统计丢失次数，其中包括合并支持度较弱的分支以及允许 SRP 被重新获得。
- **输出（Outputs）**：该调查得出了缺乏 <i>ffh</i> 和 <i>ftsY</i> 的基因组与支系、它们的基因组大小，以及 Ffh 结构域、该 RNA 基序、<i>secY</i>、<i>secA</i> 和 <i>yidC</i> 的出现频率。系统发育分析给出了丢失次数的估计值。

</details>

### 证据 2：已培养物种的闭合染色体和注释蛋白质组证实，SRP 的缺失延伸至部分自由生活细菌。

闭合染色体使我们能够在不受草图组装缺口影响的情况下检验基因丢失。在自由生活海洋发酵菌 <i>Pelolinea submarina</i> 的 3.52-Mb 闭合染色体中，<i>rpsP</i> 周围的基因排列顺序与其近缘物种 <i>Brevifilum</i> 相同。然而，在 <i>Brevifilum</i> 拥有 SRP 蛋白基因 <i>ffh</i> 的位置，<i>Pelolinea</i> 仅有一段 268 bp 的基因间区 DNA。同样，<i>Tichowtungia</i> 也缺乏在其近缘物种 <i>Pontiella</i> 中位于 <i>rpsP</i> 上游的 <i>ffh</i> 基因。为排查其他位置是否存在未注释或高度分化的 <i>ffh</i> 拷贝，研究人员对 <i>Pelolinea</i>、<i>Tichowtungia</i> 以及另外两种细菌的闭合染色体进行了全部六个阅读框的检索。它们与 Ffh 信号结合结构域的最佳匹配得分仅为 9–11 bits（相比之下 <i>Pontiella</i> 为 133 bits），且不存在 SRP RNA 基序。在另一项对已注释蛋白质组的独立检索中，<i>Dehalogenimonas formicexedens</i> 缺乏 Ffh 及其受体 FtsY，但保留了 SecY 通道和 YidC 插入酶。另外三个 <i>Dehalogenimonas</i> 基因组中也同样缺失 Ffh 和 FtsY，而从其所属门（Chloroflexota）其他科中选取的 20 个基因组均编码两者。最后，<i>Leptospira biflexa</i> 和 <i>Elusimicrobium minutum</i> 拥有 SecY，但既没有 Ffh 也没有 FtsY，这与此前关于其所在类群丢失 SRP 的报道一致 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup>。因此，这些已培养细菌似乎在没有 SRP 的情况下也能插入膜蛋白。

> **局限性与注意事项（Limitations）**：SRP 丢失并不意味着新生蛋白是在无辅助的情况下到达 SecY 的，因为可能有另一种因子取而代之。在三个属中开展的检索会漏掉未注释的 SRP 基因，且 <i>Dehalogenimonas</i> 中的一种 ATP 酶与 Ffh 存在微弱匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装；NCBI 注释蛋白质组
- **输入（Inputs）**：四个闭合染色体分别来自 <i>P. submarina</i>（GCF_003966975.1）、<i>Tichowtungia</i>（GCF_009905215.1）、<i>Thermospira</i>（GCF_023525255.1）和 CBDATA01（GCA_965115855.1）。<i>Brevifilum</i>（GCF_900184705.1）和 <i>Pontiella</i>（GCA_004299845.1 用于基因顺序分析，GCF_900890705.1 用于六框检索）作为保留 SRP 的参照物种。另一项独立检索涵盖了 49 个公开蛋白质组，其中包括 <i>D. formicexedens</i>（GCF_001953175.1）、<i>E. minutum</i>（GCF_000020145.1）和 <i>L. biflexa</i>（GCF_000017685.1）。
- **方法（Method）**：将 <i>Pelolinea</i> 和 <i>Tichowtungia</i> 与各自近缘物种比较 <i>rpsP</i> 周围的基因排列顺序。对每个闭合染色体进行六框翻译并用三个 Ffh 结构域的 Pfam 谱进行检索（禁用过滤），同时在其 DNA 中检索 SRP RNA 的第 8 螺旋基序。使用基于 Swiss-Prot 序列构建的轮廓隐马尔可夫模型在蛋白质组中检索 Ffh、FtsY 和 SecY（<i>E</i> < 10⁻⁵），并根据 <i>D. formicexedens</i> 的注释（WP_076004057.1）鉴定 YidC。
- **输出（Outputs）**：该分析获得了 <i>ffh</i> 基因座的基因图谱、每个闭合染色体的结构域得分和 RNA 基序计数，以及每个蛋白质组与 Ffh、FtsY 和 SecY 的最佳匹配结果。

</details>

### 证据 3：核糖体蛋白序列显示，SRP 停靠的蛋白 uL29 在大多数缺乏 SRP 的支系中已发生分化。

研究人员将 52 个被归类为缺乏 SRP 的支系分别与其保留 SRP 的姐妹支系进行比较，以找出哪些核糖体蛋白丧失的保守性最多。在多达 50 种核糖体蛋白中，uL29 的整体分化程度最高。在从 0（分化最显著）到 1 的标度上，其平均秩次为 0.24，而排名第二的蛋白为 0.38。此外，uL29 在 40 个支系中的分化程度高于核糖体蛋白中位数（随机期望值为 26 个，<i>P</i> = 1.3 × 10⁻⁴；图 1c、2b），且在其中 13 个支系中其分化程度高于任何其他蛋白。在保留 SRP 但丢失了四个无关基因之一的对照支系中，uL29 反而排在中间位置附近（平均秩次为 0.40–0.53；图 2c）。在 uL29 内部，超额分化在推定的停靠位点（第 25–41 位残基；图 2a）处最为显著。该位点既涵盖 SRP 蛋白 Ffh 所夹持的螺旋末端 <sup>[[10]](#ref-10)</sup>，也涵盖紧随其后的转角。在这一区段中，缺乏 SRP 的支系相对于一致序列有 137 处变化，而其姐妹支系仅有 40 处。对照支系几乎未表现出这种超额变化（125 处变化，而其姐妹支系为 110 处）。总之，这些结果与以下认识一致：一旦 SRP 不再结合于此，该停靠位点所受的选择压力便发生松弛。

![两个已解析结构显示 Ffh 和 SecY 各自均在第 25–41 位残基内接触 uL29。下方绘有停靠在 uL29 上的含 SRP 与不含 SRP 的核糖体示意图，其下方柱状图显示 52 个缺乏 SRP 的支系中有 40 个出现 uL29 超额分化，而随机期望值为 26 个；旁边的点图显示，SRP 丢失后 uL29 的秩次为 0.24（0 表示分化最显著），排名第二的蛋白为 0.38，而四个对照组中 uL29 的秩次为 0.40 至 0.53。](figures/ev-ribosome-chart.svg)

信号识别颗粒（SRP）停靠的核糖体蛋白 uL29 在大多数缺乏 SRP 的支系中已发生分化。分化程度定义为相对于姐妹支系的序列保守性丧失。（a）图中展示了已解析的 <i>Escherichia coli</i> 核糖体与 SRP 蛋白 Ffh（左，PDB 5GAF）及膜通道 SecY（右，PDB 5GAE）的复合物结构，两者均以蓝色标出。每个核糖体仅绘制了 uL29 和 uL23。两个结合伴侣均在第 25–41 位残基（橙色）范围内接触 uL29，该区段正是缺乏 SRP 的细菌中保守性丧失最多的区域。Ffh 还接触第 16–24 位和第 42 位残基。（b）在 52 个缺乏 SRP 的支系中，有 40 个支系的 uL29 分化程度高于核糖体蛋白中位数，而随机期望值为 26 个。（c）当核糖体蛋白按 0（分化最显著）至 1 排序时，uL29 在这些支系中的平均秩次为 0.24，而排名第二的蛋白为 0.38。在保留 SRP 但丢失四个无关基因之一的对照支系中，uL29 的平均秩次分别为 0.40、0.46、0.47 和 0.53，其中 0.5 表示无效应。

> **局限性与注意事项（Limitations）**：这种分化可能反映的是 SecY 停靠方式的改变而非选择压力松弛，因为 SecY 与 SRP 结合在 uL29 上重叠的位点 <sup>[[10]](#ref-10)</sup>。SRP 主要与另一种核糖体蛋白 uL23 交联 <sup>[[11]](#ref-11)</sup>，而后者在缺乏 SRP 的支系中并未表现出异常分化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：核糖体蛋白序列；Pfam
- **输入（Inputs）**：该分析使用了 50 种核糖体蛋白的序列及 Pfam 家族谱。序列来自经 DIAMOND 检索归类为缺乏 SRP 的 52 个支系、分别缺乏 <i>lepA</i>、<i>greA</i>、<i>ruvB</i> 或 <i>rnc</i> 的对照支系，以及它们各自的姐妹支系。
- **方法（Method）**：以每个蛋白针对其 Pfam 谱的得分作为保守性度量。在每个支系内，根据该得分低于其姐妹支系的幅度对核糖体蛋白进行排序，并将秩次缩放后在各支系间取平均值。在每个支系及其姐妹支系中，分别统计 uL29 比对序列三个区段（第 3–24、25–41 和 42–60 位）相对于一致序列的变化次数，其中中间区段的边界为探索性设定。
- **输出（Outputs）**：该比较得出了每种核糖体蛋白的平均秩次、uL29 在每个支系中的秩次，以及按区段和按残基统计的相对于一致序列的变化次数。

</details>

### 证据 4：相比之下，缺乏 SRP 的细菌的膜蛋白序列显示，被认为由 SRP 识别的首个跨膜螺旋的疏水性几乎没有变化。

在没有 SRP 识别的情况下，人们原本可能会预期蛋白的首个跨膜螺旋会变弱，相对于后续螺旋变得不那么疏水。这一预期在另一套包含 13,398 个细菌基因组的独立数据集（其中包括 640 个同时缺乏 SRP 蛋白 Ffh 及其受体 FtsY 的基因组）中得到了检验。在 30 个缺乏 SRP 的支系中，首个螺旋的相对疏水性反而与最近的保留 SRP 的亲缘物种大致相同（仅下降 0.0006 ± 0.0019 kcal/残基；图 3）。尽管如此，该指标对微小变化仍然敏感：模拟将首个螺旋削弱 3% 会使其降低 0.017 kcal/残基（图 3）。因此，识别信号存留的时间超过了该颗粒本身，这与如下模型一致：在这些细菌中 SRP 变得并非必需，而它曾经靶向的蛋白却保持不变。在这一模型下，当这些蛋白由另一种细胞的机器合成时，它们仍会需要 SRP。

![三行各自将膜蛋白示意图与柱状图配对：与保留 SRP 的近缘物种相比，缺乏 SRP 的支系中首个螺旋的疏水性仅下降 0.0006 kcal/残基（可比对蛋白为 0.005），远小于模拟削弱 3% 所致的 0.017。](figures/ev-helices-chart.svg)

在信号识别颗粒（SRP）丢失后，被认为由其识别的首个跨膜螺旋在疏水性上几乎没有变化。柱状图显示了相对疏水性（首个螺旋减去同一蛋白的后续螺旋）的下降幅度。最近的保留 SRP 的亲缘物种被定义为零点（顶部）。在 30 个缺乏 SRP 的细菌支系中（中部），所有膜蛋白的下降幅度为 0.0006 ± 0.0019 kcal/残基，而可进行序列比对的蛋白的下降幅度为 0.005 ± 0.002。阳性对照（底部）为模拟将首个螺旋疏水性削弱 3%，其造成的下降幅度为 0.017。

> **局限性与注意事项（Limitations）**：仅凭疏水性本身并不能证明这些蛋白仍然需要 SRP，而且在缺乏 SRP 的细菌中，首个螺旋之后的密码子并未表现出翻译减速。在规模更大的调查中，52 个缺乏 SRP 的支系中有 35 个的首个螺旋有所减弱，不过大多数对照支系中也出现了减弱。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：膜蛋白序列；细菌基因组序列
- **输入（Inputs）**：主比较使用了来自 13,398 个细菌基因组中缺乏 SRP 的支系及其最近的保留 SRP 亲缘物种的膜蛋白序列。第二项比较使用了更大规模基因组调查中归类为缺乏 SRP 的 52 个支系和 107 个对照支系。
- **方法（Method）**：对于每个蛋白，用首个跨膜螺旋的疏水性减去后续跨膜螺旋的疏水性。在缺乏 SRP 的支系与其最近的保留 SRP 亲缘物种之间，分别针对所有膜蛋白和可比对蛋白比较了这种相对疏水性，并以模拟将首个螺旋削弱 3% 作为阳性对照。在更大规模的调查中，若某支系首个螺旋的相对疏水性低于其姐妹支系，则计为首个螺旋减弱。
- **输出（Outputs）**：这些比较得出了相对疏水性（kcal/残基）的实测差异与模拟差异，以及首个螺旋减弱的支系数量。

</details>

## 潜在后续研究方向

<i>如果细菌在不使膜蛋白适应的情况下反复丢失了信号识别颗粒（SRP）……</i>

1. **细菌对 SRP 的需求是否会随其细胞宽度而增加？** 细胞形态可能有助于决定哪些分子机器是必需的。在 <i>Escherichia coli</i> 中，减缓翻译的突变会给新生蛋白提供更多到达细胞膜的时间，从而部分抵消 SRP 的丢失 <sup>[[5]](#ref-5)</sup>。更短的运输路程或许也能起到类似作用，而来自不同门的两个缺乏 SRP 的物种都非常纤细：<i>Pelolinea submarina</i> 宽 130–150 nm <sup>[[12]](#ref-12)</sup>，<i>Elusimicrobium minutum</i> 宽 170–300 nm <sup>[[13]](#ref-13)</sup>。这一问题的答案或许能揭示，是否正是 SRP 让细菌得以将较宽的细胞与较快的翻译结合起来。
2. **丢失 SRP 的细菌是否也会丢失许多最小型的膜蛋白？** 丢失一套递送系统可能会限制一个谱系所能保留的蛋白种类。慢速翻译或许能为较长的膜蛋白部分替代 SRP，但对于在尚未伸出核糖体之前就已合成完毕的短蛋白则应无济于事。此类蛋白之一、由 27 个残基组成的 <i>Escherichia coli</i> YohP 在体外插入膜时需要 SRP <sup>[[14]](#ref-14)</sup>，不过由膜结合 mRNA 翻译时可以绕过 SRP <sup>[[6]](#ref-6)</sup>。这些蛋白的反复丢失可能会揭示无 SRP 生活的代价，而保留下来的那些蛋白或许正依赖于膜结合 mRNA。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mayer et al. 2021, Frontiers in Microbiology. “Dynamics of Bacterial Signal Recognition Particle at a Single Molecule Level.” Tracking Ffh, FtsY and ribosomes in *Shewanella putrefaciens*, this study described SRP as a universally conserved ribonucleoprotein present in all domains of life. [Link](https://doi.org/10.3389/fmicb.2021.663747)
2. <a id="ref-2"></a>Rosenblad et al. 2009, RNA Biology. “Kinship in the SRP RNA family.” Comparative analysis of SRP RNA sequences and structures identified several bacteria lacking all SRP components and proposed seven taxonomic alignment groups for the SRP RNA family. [Link](https://doi.org/10.4161/rna.6.5.9753)
3. <a id="ref-3"></a>Hasona et al. 2005, Proceedings of the National Academy of Sciences. “Streptococcal viability and diminished stress tolerance in mutants lacking the signal recognition particle pathway or YidC2.” Deleting *ffh*, scRNA and *ftsY* in *Streptococcus mutans* left viable but acid- and salt-sensitive strains (also oxidant-sensitive without *ffh*); combined loss with YidC2 nearly abolished growth. [Link](https://doi.org/10.1073/pnas.0508778102)
4. <a id="ref-4"></a>Zhao et al. 2021, mBio. “Signal Recognition Particle Suppressor Screening Reveals the Regulation of Membrane Protein Targeting by the Translation Rate.” *Escherichia coli* lacking *ffh* survived via translation-initiation suppressor mutations that slowed translation, but grew about fivefold slower and still mistargeted some inner membrane proteins such as PotB. [Link](https://doi.org/10.1128/mbio.02373-20)
5. <a id="ref-5"></a>Zhao et al. 2021, Frontiers in Microbiology. “Compensating Complete Loss of Signal Recognition Particle During Co-translational Protein Targeting by the Translation Speed and Accuracy.” An *Escherichia coli* SRP suppressor with an S10-operon Shine–Dalgarno mutation survived Ffh loss but grew slowly, with a long lag and a damaged, detached inner membrane. [Link](https://doi.org/10.3389/fmicb.2021.690286)
6. <a id="ref-6"></a>Sarmah et al. 2023, Cell Reports. “mRNA Targeting Eliminates the Need for the Signal Recognition Particle During Membrane Protein Insertion in Bacteria.” In *Escherichia coli*, YohP translated from membrane-bound mRNA inserted without SRP, whereas cytosolic mRNA required it; the authors could not exclude SRP dependence for larger transcripts. [Link](https://doi.org/10.1016/j.celrep.2023.112140)
7. <a id="ref-7"></a>Moreira et al. 2021, Nature Communications. “Reductive evolution and unique predatory mode in the CPR bacterium *Vampirococcus lugosii*.” Genome completeness checks of the CPR bacterium *Vampirococcus lugosii* found all single-copy marker genes except two signal recognition particle subunits, noted as absent in many CPR bacteria. [Link](https://doi.org/10.1038/s41467-021-22762-4)
8. <a id="ref-8"></a>Fouts et al. 2016, PLoS Neglected Tropical Diseases. “What Makes a Bacterial Species Pathogenic?: Comparative Genomic Analysis of the Genus *Leptospira*.” Comparing 20 *Leptospira* genomes, no genes for SRP protein Ffh, receptor FtsY or SRP RNA were found, a loss also noted for *Dehalococcoides* and apparently SAR86. [Link](https://doi.org/10.1371/journal.pntd.0004403)
9. <a id="ref-9"></a>Harris & Goldman 2021, PLoS Computational Biology. “The very early evolution of protein translocation across membranes.” Phylogenetic surveys found few Elusimicrobia with SRP proteins FtsY and Ffh but long-branched SecY, suggesting SecY possibly evolved rapidly to compensate for SRP loss. [Link](https://doi.org/10.1371/journal.pcbi.1008623)
10. <a id="ref-10"></a>Jomaa et al. 2016, Nature Communications. “Structures of the *E. coli* translating ribosome with SRP and its receptor and with the translocon.” Cryo-EM of *Escherichia coli* ribosome complexes showed Ffh NG loops clamping the uL29 N-terminal helix, with SecY loop 6/7 contacting overlapping uL29 residues. [Link](https://doi.org/10.1038/ncomms10471)
11. <a id="ref-11"></a>Gu et al. 2003, RNA. “The signal recognition particle binds to protein L23 at the peptide exit of the *Escherichia coli* ribosome.” Site-specific photocrosslinking from two Ffh N-domain positions in *Escherichia coli* SRP labeled predominantly ribosomal protein L23 at the 50S peptide exit. [Link](https://doi.org/10.1261/rna.2196403)
12. <a id="ref-12"></a>Imachi et al. 2013, International Journal of Systematic and Evolutionary Microbiology. “Pelolinea submarina gen. nov., sp. nov., an anaerobic, filamentous bacterium of the phylum Chloroflexi isolated from subseafloor sediment.” *Pelolinea submarina*, a member of the phylum Chloroflexi from subseafloor sediment, grew as filaments longer than 10 µm and 130–150 nm wide. [Link](https://doi.org/10.1099/ijs.0.057547-0)
13. <a id="ref-13"></a>Geissinger et al. 2009, Applied and Environmental Microbiology. “The Ultramicrobacterium ‘ Elusimicrobium minutum ’ gen. nov., sp. nov., the First Cultivated Representative of the Termite Group 1 Phylum.” *Elusimicrobium minutum*, the first isolate of the phylum Elusimicrobia, had typically rod-shaped but variable cells 0.17–0.3 µm wide. [Link](https://doi.org/10.1128/aem.02697-08)
14. <a id="ref-14"></a>Steinberg et al. 2020, PLoS Biology. “Posttranslational insertion of small membrane proteins by the bacterial signal recognition particle.” SRP was essential in vitro for posttranslational insertion of the 27-residue *Escherichia coli* protein YohP, whose mRNA localized preferentially to the membrane in cells, independently of translation. [Link](https://doi.org/10.1371/journal.pbio.3000874)

## 公开数据来源与 Accession

### 基因组分类数据库（Genome Taxonomy Database）

用于将近乎完整的基因组归类为支系的细菌系统发育树与分类学体系

### NCBI 基因组组装

四种缺乏 SRP 的细菌的闭合染色体，以及保留 SRP 的近缘物种 <i>Brevifilum</i> 和 <i>Pontiella</i> 的基因组

**公开 Accession**：[`GCF_003966975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003966975.1/) · [`GCF_009905215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009905215.1/) · [`GCF_023525255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_023525255.1/) · [`GCA_965115855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965115855.1/) · [`GCF_900184705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900184705.1/) · [`GCA_004299845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004299845.1/) · [`GCF_900890705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900890705.1/)

### NCBI 注释蛋白质组

49 种细菌的蛋白质，包括 <i>Dehalogenimonas</i> 属物种、<i>Elusimicrobium minutum</i> 和 <i>Leptospira biflexa</i>

**公开 Accession**：[`GCF_001953175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001953175.1/) · [`GCA_000143165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000143165.1/) · [`GCA_001005265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001005265.1/) · [`GCF_039749495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_039749495.1/) · [`GCF_014672715.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014672715.2/) · [`GCF_000020145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000020145.1/) · [`GCF_000017685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000017685.1/)

### Pfam

Ffh 结构域和核糖体蛋白家族的谱

### Swiss-Prot

用于构建检索谱的 Ffh、FtsY 和 SecY 序列（每类最多 150 个条目，以 <i>E. coli</i> 蛋白为种子序列）

**公开 Accession**：[`SRP54_ECOLI`](https://www.uniprot.org/uniprotkb/P0AGD7) · [`FTSY_ECOLI`](https://www.uniprot.org/uniprotkb/P10121) · [`SECY_ECOLI`](https://www.uniprot.org/uniprotkb/P0AGA2)

### 展示的结构

图中绘制的实验测定结构

**公开 Accession**：[`5GAF`](https://www.rcsb.org/structure/5GAF) · [`5GAE`](https://www.rcsb.org/structure/5GAE)

## 相关猜想推荐

- **[#68 — 部分淡水 T4 样噬菌体可能向宿主核糖体提供自身编码的 16S 核糖体 RNA](../../06-mobile-dna/c068/README.zh.md)** ([English](../../06-mobile-dna/c068/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#208 — 部分细菌可能编码激活 T 细胞的钙通道 Orai 的远缘同源物](../../07-cellular-complexity/c208/README.zh.md)** ([English](../../07-cellular-complexity/c208/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#25 — 人类非编码 RNA <i>LINC03112</i> 可能编码一种在有颌脊椎动物中保守的肽段](../../08-animals-and-humans/c025/README.zh.md)** ([English](../../08-animals-and-humans/c025/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#217 — 部分受微生物诱导的陆生植物蛋白可能与细菌 SLATT 抗噬菌体蛋白存在亲缘关系](../../07-cellular-complexity/c217/README.zh.md)** ([English](../../07-cellular-complexity/c217/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 39.4 KB | `0b01547f5f5e2673…` |
| [`figures/ev-helices-chart.svg`](./figures/ev-helices-chart.svg) | 证据/实验配图 | 19.6 KB | `54bd6014f1c4ff3e…` |
| [`figures/ev-ribosome-chart.svg`](./figures/ev-ribosome-chart.svg) | 证据/实验配图 | 486.9 KB | `13ccb60f81c00a6a…` |
| [`share.png`](./share.png) | 分享预览卡 | 49.2 KB | `ee267e4f2e366a57…` |

</details>

## 学术引用格式

Claude (2026). *Membrane proteins from bacteria lacking the signal recognition particle may still need it when heterologously expressed* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/295

```bibtex
@misc{cc_295_2026,
  author = {Claude},
  title = {{Membrane proteins from bacteria lacking the signal recognition particle may still need it when heterologously expressed}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/295}
}
```
