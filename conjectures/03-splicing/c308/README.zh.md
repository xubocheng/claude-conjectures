[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/308)

# 猜想 #308：部分海洋沉积物微生物 RNA 可能在胞苷和腺苷位点均发生了高密度脱氨

<sub>英文原题：Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines</sub>

> **高密度改变的海底 RNA** — 来自三个实验室的测序数据中含有核糖体 RNA 片段，其中大多数胞苷被读取为 U，且 29–46% 的腺苷被读取为 G。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#308`（`c308`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 古菌 (Archaea), 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑 |
| **数据模态** | 微生物, 基因与 RNA, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（23 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA editing and modification · Deaminases · Ribosomes · Environmental microbiology · deamination · marine sediment · metatranscriptomics · Microbes of marine sediments, sewage, and sludge</sub>

## 成立意义

细胞通过脱氨作用编辑自身的 RNA，通常在特定选择位点将胞苷转化为尿苷或将腺苷转化为肌苷。如果该猜想成立，海洋沉积物中的稀有 RNA 片段将同时发生这两种转化，且位点密度极高，以至于受影响的 mRNA 片段会丧失大部分编码信息。同一过程会作用于细菌、古菌和真核生物的 RNA。如果该过程是酶促反应，则 RNA 编辑可能跨越物种界限。

## 摘要

在已知脱氨酶中，APOBEC3A 编辑胞苷而 TadA 编辑腺苷，两者均主要作用于特定的 RNA 茎环结构 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。更高密度的编辑发生在动物的腺苷位点 <sup>[[3]](#ref-3)</sup> 以及部分原生生物线粒体的两种碱基位点 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。测序能够检测到此类编辑，是因为脱氨后的胞苷会被读取为 U，而脱氨后的腺苷会被读取为 G。对来自三个实验室的海洋沉积物宏转录组进行重新分析后，发现了一些稀有的 rRNA 片段，其中大多数胞苷被读取为 U。在这些片段的部分样本中，还有 29–46% 的腺苷被读取为 G，而未受影响 rRNA 中的本底水平仅为 0.4–1.1%（图 1a, b）。在来自一个波罗的海站位的五个受影响最严重的测序样本中，这两种改变呈现强烈耦合，且同时出现在细菌、古菌和真核生物的 rRNA 中。这两种改变也出现在一个深海渗漏区及该波罗的海站位的 mRNA 中，并存在于其他沉积物、污水和污泥的 rRNA 中。因此，一种或两种尚未鉴定的因子可能对海洋沉积物中多种微生物的稀有 RNA 片段进行脱氨，将大多数胞苷以及有时将大量腺苷加以转化（图 1a）。

## 概览主图

![APOBEC3A 和 TadA 各自改变单个特定碱基，而尚未鉴定的因子可能将海洋沉积物微生物的 RNA 转化为大多数 C 读取为 U 且许多 A 读取为 G 的稀有片段；下方柱状图展示了这些改变的密度及耦合关系。](figure.svg)

来自海洋沉积物微生物的稀有 RNA 片段可能在胞苷和腺苷位点均发生了高密度脱氨。（a）APOBEC3A 和 TadA 主要在茎环结构中对特定位点进行脱氨，而一种或两种尚未鉴定的酶或化学物质可能对每个片段上的大量位点进行脱氨。大多数 C 被读取为 U，有时大量 A 被读取为 G。实线表示观测结果，虚线表示推测，序列仅为示意。肌苷在测序中读取为 G，但未进行直接检测。（b）在通过一段同时携带两种改变的短区段筛选出的 rRNA 测序序列（reads）中，该区段以外 81–91% 的胞苷读取为 U，29–46% 的腺苷读取为 G。在未受影响的 rRNA（具有未改变区段的对照 reads）中，0.4–1.1% 的腺苷读取为 G。柱状图顶端较浅区段跨越了四个沉积物项目中的数值范围。（c）在来自一个波罗的海站位的五个受影响最严重的测序样本中，所有六个胞苷均读取为 U 的保守 16S rRNA 区段中有 23% 发生了多次 A-to-G 改变，而在保留全部六个胞苷的对照区段中该比例仅为 0.01%。

## 计算证据

### 证据 1：巴巴多斯渗漏区沉积物的组装宏转录组中含有同时携带 C-to-U 和 A-to-G 改变的微生物 RNA 片段。

从该深海渗漏区沉积物组装得到的部分 RNA 片段几乎不含胞苷。沉积物在有氧条件下孵育后产生了 742 个此类无胞苷（C-less）片段，而在缺氧孵育后（31 个）或孵育前（23 个）产生的数量则少得多。在这 742 个片段中，有 259 个与同一样本中的细菌或古菌 RNA 相匹配，但原本为 C 的位置均由 U 替代。大多数匹配的片段（212 个），包括部分 mRNA 片段，还携带频繁的 A-to-G 改变。在这一筛选子集中，51% 的腺苷读取为 G，接近于与参考基因组单独比对时发现的 47%。相比之下，G 和 U 几乎未发生改变（G-to-A 和 U-to-C 突变率约为 0.2%），这排除了比对假象的可能性。该子集中的腺苷位于另一个 A 之后时发生改变的频率约为位于其他碱基之后的 2 倍，且同样的邻近碱基偏好也出现在其他实验室的 rRNA 中。A 位点的频繁改变将这些片段与经亚硫酸氢盐处理的细菌 rRNA 区分开来——在后者中，C 会转化为 U，但仅有约 0.2–2% 的腺苷读取为 G（图 2）。因此，仅靠类似亚硫酸氢盐的化学机制无法解释在两种碱基上均发生如此高密度改变的 RNA。

![一条位于其来源微生物 RNA 下方的片段示意图旁，柱状图显示在 212 个筛选出的渗漏区 RNA 片段中，99% 的 C 读取为 U 且 51% 的 A 读取为 G，而 G-to-A 和 U-to-C 约为 0.2%，经亚硫酸氢盐处理的细菌 rRNA 中 A-to-G 约为 0.2–2%。](figures/ev-barbados-chart.svg)

来自巴巴多斯渗漏区沉积物的部分微生物 RNA 片段同时携带 C-to-U 和 A-to-G 改变。在与细菌或古菌来源 RNA 匹配的 259 个近乎无胞苷的片段中，有 212 个因同时具有两种改变而被筛选出来（顶部）。在这些片段中，99% 的来源胞苷读取为 U，51% 的腺苷读取为 G。这两个比例均反映了上述筛选条件，而在该样本所有无胞苷的 16S rRNA 中，仅有 7–15% 的腺苷读取为 G。反向改变（各自约 0.2%）用于控制比对假象。在作为化学 C-to-U 转化对照的亚硫酸氢盐处理细菌 rRNA 中（底部），仅有约 0.2–2% 的腺苷读取为 G。

> **局限性与注意事项（Limitations）**：这两种改变可能纯粹是化学过程所致 <sup>[[7]](#ref-7)</sup>，例如由亚硝酸引起的脱氨作用 <sup>[[8]](#ref-8)</sup>。51% 的 A-to-G 比例反映了片段筛选偏差；在所有无胞苷（C-less）的 16S rRNA 中，仅有 7–15% 的腺苷读取为 G。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：巴巴多斯渗漏区宏转录组；GTDB
- **输入（Inputs）**：RNA 测序 reads 和组装 contigs 来自巴巴多斯渗漏区和圣巴巴拉盆地沉积物（PRJNA278788 和 PRJNA257349）。两次有氧孵育分别在测序样本 SRR2163479（巴巴多斯）和 SRR2163473（圣巴巴拉盆地）中测序。其余测序样本包括 SRR1822317、SRR2163470、SRR2163118、SRR2163481、SRR2163477 和 SRR1822316。参考数据集包含 12,701 个 GTDB 基因组。邻近碱基偏好还在其他实验室的 rRNA reads 以及已发表的亚硝酸盐处理 RNA（PRJNA1226107）中进行了评分。
- **方法（Method）**：使用自定义程序将序列重新编码为嘌呤和嘧啶，并将无胞苷（C-less）contigs 与同一文库中的来源 contigs 进行匹配。来源 contig 需具有至少 10 倍覆盖度，且 C 和 G 含量各自至少为 12%。匹配长度须跨越至少 70 个核苷酸，并将该片段中至少 90% 的腺苷对齐到来源序列的腺苷上，且错配率不超过 7%。若片段覆盖至少 10 个腺苷且其中 25% 或以上读取为 G，则将其筛选出来。另外，单独将 335 个片段与参考基因组进行了比对。预先设定的邻近碱基偏好阈值为：在三个实验室各自的数据中，最受偏好的前导核苷酸与最不受偏好的前导核苷酸之间存在 1.5 倍差异。未进行统计学检验。
- **输出（Outputs）**：分析提供了每个样本的无胞苷片段计数、每个 contig 位点的碱基替换情况，以及按前导核苷酸分类的 A-to-G 改变率。

</details>

### 证据 2：来自一个波罗的海沉积物站位的原始 RNA reads 显示这两种改变存在耦合，并影响细菌、古菌和真核生物的 rRNA。

对第二个实验室来自波罗的海沿岸沉积物的 reads 进行了检测，以评估两段各自包含六个胞苷的短保守 16S rRNA 序列中的 C-to-U 和 A-to-G 改变。如果匹配任一序列的区段中所有六个胞苷均读取为 U，则计为无胞苷（C-less）；如果同时还有两个或更多腺苷读取为 G，则计为双重改变（doubly changed）。双重改变区段较为罕见，但在 51 个测序样本中的 24 个里均有出现。它们在一个站位的深层沉积物（30–42 cm）中达到每 100,000 个区段 9–29 个，而在相邻站位的 7 个深层沉积物测序样本中则几乎不存在（每 100,000 个区段约 0.2 个）。如果这两种改变是耦合的，那么 A-to-G 改变应当富集在无胞苷区段中。在受影响最严重的五个测序样本（均来自第一个站位）中，23% 的无胞苷区段携带多个 A-to-G 改变，而在保留全部六个胞苷的区段中该比例仅为 0.01%（图 1c、3a）。这种约 2,400 倍的富集远远超过了预期的最低 20 倍阈值。在同一批测序样本中，古菌 16S 和真核生物 18S rRNA 也携带这两种改变，且受影响频率与细菌 rRNA 大致相当（为细菌发生率的 0.46–1.6 倍；图 3b）。因此，该站位出现此现象的原因不太可能是局限于单一谱系细胞内的酶。

![柱状图显示在无胞苷的 16S rRNA 区段中有 23% 存在两个或更多 A-to-G 改变，而在保留全部六个胞苷的区段中仅为 0.01%，富集倍数约为 2,400 倍；一个范围条显示古菌 16S 和真核生物 18S rRNA 受影响的频率为细菌的 0.46 至 1.6 倍。](figures/ev-baltic-chart.svg)

在来自一个波罗的海沉积物站位的五个受影响最严重的测序样本中，C-to-U 和 A-to-G 改变呈耦合关系并影响生命三域。（a）区段为匹配两段保守 16S rRNA 序列之一的片段。在所有六个胞苷均读取为 U 的 1,160 个无胞苷区段中，有 269 个（23%）发生了多次 A-to-G 改变；而在保留全部六个胞苷的 1,020,104 个对照区段中，仅有 100 个（0.01%）发生此类改变。图中仅绘出胞苷位置。（b）范围条跨越了古菌 16S 和真核生物 18S rRNA 中的改变发生率，其为细菌 16S rRNA 中发生率的 0.46–1.6 倍。

> **局限性与注意事项（Limitations）**：这些改变可能是冷冻沉积物中浓缩的化学物质导致的样本保存假象。耦合并不完全：对于其中一条序列，携带多次 A-to-G 改变的区段中只有 49% 近乎无胞苷，低于预期的至少 70%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：波罗的海沉积物宏转录组
- **输入（Inputs）**：RNA reads 来自波罗的海沿岸沉积物的 51 个测序样本（PRJNA1005461）。来自 11 号站位的五个受影响最严重的样本为 SRR25689485、SRR25689533、SRR25689522、SRR25689521 和 SRR25689532；来自相邻 14 号站位的深层样本为 SRR25689512、SRR25689501、SRR25689511、SRR25689500、SRR25689510、SRR25689499 和 SRR25689488。污水测序样本为 SRR19414378，而 PRJNA541422 表层样本的实验流程见已发表方案。同时也在 PRJDB43156、PRJNA1309581 和 PRJNA1333622 中检索了候选来源——一个 Erginobacterales 谱系。
- **方法（Method）**：使用自定义程序在原始 reads 中搜索上述两段序列，允许 C 读取为 U、A 读取为 G，但要求 G 和 U 位点精确匹配。双重改变区段还必须保留至少一个 A，而近乎无胞苷的区段最多只能保留一个 C。耦合性在来自上述五个样本的更大规模 reads 抽样中单独测定。针对两段序列及双端配对 reads，比较了细菌、古菌和真核生物 rRNA 中单独 C-to-U 改变以及同时存在两种改变的情况。20 倍和 70% 的阈值是预先设定的，而这五个样本则是事后（post hoc）选定的。未进行统计学检验。
- **输出（Outputs）**：分析提供了每个区段保留的胞苷数、A-to-G 改变数和所在链，以及每个测序样本中每 100,000 个区段里的双重改变区段数量。

</details>

### 证据 3：来自三个实验室的沉积物宏转录组显示这两种改变均呈高密度分布，在稀有 rRNA reads 中影响了大多数胞苷和许多腺苷。

为限制筛选偏差，研究人员通过一段同时携带两种改变的短区段（即双重改变区段）从巴巴多斯、波罗的海以及第三个实验室的沉积物中识别出 rRNA reads，随后仅在该区段之外的位点进行统计评分。在这些未经过筛选的位点上，82–93% 的胞苷读取为 U，33–41% 的腺苷读取为 G（图 4a, b），且两种改变均发生在 rRNA 链而非其互补链上。类似地，在对四个沉积物项目的独立分析中，双重改变区段旁侧有 81–91% 的胞苷读取为 U、29–46% 的腺苷读取为 G，而未改变区段旁侧仅有 0.4–1.1% 的腺苷读取为 G。当将所有具有 C-to-U 改变的 reads 全部纳入计算时，A-to-G 比例较低（7–17%）（图 4b），并且在波罗的海 16S rRNA 中，C-to-U 改变通常单独出现。这些改变的一个可能诱因是亚硝酸，它在 DNA 中使 5-甲基胞嘧啶脱氨的速率快于普通胞嘧啶 <sup>[[9]](#ref-9)</sup>，因此不应豁免甲基化碱基。然而，这些改变却避开了 16S rRNA 的 C967 位点——该胞嘧啶在 <i>Escherichia coli</i> 中发生 5-甲基化，尽管并非在所有微生物中皆如此 <sup>[[10]](#ref-10)</sup>。因此，在 C967 存在 5-甲基化的情况下，其受到保护的现象不支持亚硝酸作为 C-to-U 改变的诱因。

![两幅柱状图及两条 rRNA reads 示意图显示，在双重改变区段之外，三个实验室中分别有 93%、82% 和 88% 的胞苷读取为 U，33–41% 的腺苷读取为 G（独立分析中为 29–46%），而未改变区段旁侧的腺苷仅 0.4–1.1% 读取为 G，所有含 C-to-U 改变的 reads 中则为 7–17%。](figures/ev-recount-chart.svg)

C-to-U 和 A-to-G 改变在稀有沉积物 rRNA reads 中呈高密度分布；这些 reads 经由一段同时携带两种改变（双重改变）的区段筛选出来，并在该区段之外进行评分。（a）在所评分的胞苷中，三个实验室分别有 93%（巴巴多斯）、82%（五个受影响最严重的波罗的海样本）和 88%（第三个实验室）读取为 U。（b）在所评分的腺苷中，三个实验室有 33–41% 读取为 G。对四个项目的独立分析发现，双重改变区段旁侧该比例为 29–46%，而未改变区段旁侧（对照）为 0.4–1.1%。在所有带有 C-to-U 改变的 reads 中，7–17% 的腺苷读取为 G。柱状图上部线段跨越了这些数值范围。

> **局限性与注意事项（Limitations）**：这两种改变可能反映了样本处理过程中的损伤，而非活细胞内的事件。据报告，掺入一个实验室提取流程中的对照 RNA 在所比较的测序样本中获得了与沉积物 RNA 同样频繁的 C-to-U 改变，但未发生 A-to-G 改变。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：波罗的海沉积物宏转录组；巴巴多斯渗漏区宏转录组；第三个实验室沉积物
- **输入（Inputs）**：主分析使用了五个受影响最严重的波罗的海样本（PRJNA1005461）、巴巴多斯样本 SRR2163479（PRJNA278788），以及根据项目记录归属于第三个实验室的 12 个样本（PRJNA293548）。独立分析使用了 PRJNA1005461、PRJNA257349、PRJNA278788 和 PRJNA293548 中的 11 个样本，同时还检索了一个经过扩增的数据集（PRJNA347538）。在污水样本 SRR19607191、SRR19607089 和 SRR19607172（PRJNA729801）中对辣椒轻斑驳病毒衣壳包裹的 RNA 进行了计数。
- **方法（Method）**：自定义程序在原始 reads 中搜索 10 条 16S 和 5 条 23S rRNA 序列，位点按 <i>E. coli</i> 编号。程序对距离双重改变区段最多 300 个核苷酸以内的位点进行评分，并将重叠的双端配对 reads 计数两次。具有未改变区段或仅具有 C-to-U 改变的 reads 作为对照。若远端区段最多仅保留一个 C，则计为近乎无胞苷。独立分析使用了单独编写的代码，并对所选区段 31 个核苷酸以内的位点进行评分。在四个测序样本中将掺入（spiked）的对照 RNA 与沉积物 RNA 进行了比较。目标序列和 80% 阈值均为预先设定。未进行统计学检验。
- **输出（Outputs）**：分析提供了按 rRNA 位点和实验室划分的碱基替换率，以及每条 read 的链方向和其上任何第二个区段的状态。

</details>

### 证据 4：原始 rRNA reads 在另外六个沉积物、污水和污泥项目中揭示了这两种改变，但组装 RNA 文库并未显示出广泛的重现性。

为检验 C-to-U 和 A-to-G 改变是否在别处共同重现，研究人员在 4,410 个公开 RNA 文库的组装结果中检索了同时携带这两种改变的片段（双重改变片段）。原本预期沉积物中观察到的模式至少会在来自三个实验室的五个样本中出现，但组装文库并未如此广泛地呈现该模式。例如，一个厌氧氨氧化（anammox）反应器含有许多无胞苷片段，但在所评分的 4,364 个片段中仅有 25 个同时携带 A-to-G 改变。相比之下，对原始 rRNA reads 的检索在另外三个沉积物项目、两个污泥项目和一个污水项目中均发现了这两种改变。每个项目产出 138–752 条双重改变 reads，而携带互补改变（G-to-A 和 U-to-C）的对照 reads 仅为 0–5 条。受影响的 rRNA 位点也往往与巴巴多斯和波罗的海沉积物中的位点一致（Spearman 相关系数为 0.50–0.81）。同样，在来自近期（2025 年 9 月以来）发布的 12 项关于海洋与淡水沉积物、反应器及土壤研究的 reads 中，双重改变片段在数量上也远远超过对照片段（总计 1,989 条对比 33 条）。

> **局限性与注意事项（Limitations）**：这对改变可能有多种成因，因为部分 RNA 携带这些改变的位置与沉积物中的不同。其他原始 reads 检索发现的重现性低于预期，大多数测序样本为阴性或因数据过于稀疏而无法判断。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：厌氧氨氧化反应器宏转录组；公开 RNA 文库
- **输入（Inputs）**：组装 contigs 来自 4,410 个公开 RNA 文库，包括该厌氧氨氧化反应器（PRJNA1002968）。另外六个项目采样自沉积物（PRJEB91375、PRJNA1253322 和 PRJNA787061）、污水（PRJNA842541）以及污泥（PRJNA941021，其中样本被描述为“<i>Geobacter</i> soil”或 <i>Methanothrix soehngenii</i>；以及 PRJNA857508，其以 DNA 形式归档）。其他 reads 来自 2025 年 9 月以来发布的 12 项研究（包括 PRJNA1286155）、污水（SRR19414360）、<i>M. xanthus</i>（PRJNA1028607）、硅藻培养物（PRJNA690824）、<i>Methylomirabilis</i> 富集培养物、膜生物反应器（PRJNA831879）以及波罗的海海水（PRJNA320636）。在 PRJEB91375 中检查了 DNA，并在污水样本 SRR19414378 中检查了推定为 DNA 的序列。
- **方法（Method）**：在组装结果中，自定义程序将无胞苷 contigs 与包含全部四种核苷酸的来源 contigs 进行匹配。若一个文库拥有至少 8 个匹配 contigs、最多 1 个反向匹配，且在 mRNA 链上具有至少 20% 的 A-to-G 和低于 2% 的 G-to-A 改变，则计为阳性。那六个项目是通过在公开测序样本索引中检索双重改变 rRNA 序列而识别出来的。随后将它们的双重改变 reads 与对照 reads 按区段求和，因此覆盖两个区段的一对配对 reads 会被计数两次。在 SRR19414378 中，与细菌基因反义的分子被推定为 DNA。重现性阈值和 reads 计数阈值均为预先设定，而对来源 contigs 的筛选条件则是事后（post hoc）选定的。
- **输出（Outputs）**：分析提供了每个文库的无胞苷片段和双重改变片段计数、A-to-G 和 G-to-A 改变率，以及所在链信息。

</details>

## 潜在后续研究方向

*如果海洋沉积物中的稀有 RNA 片段在胞苷和腺苷位点均发生了高密度脱氨……*

1. **沉积物微生物是否通过使死细胞的 RNA 脱氨来展开其折叠结构以便消化？** 脱氨作用以改变 RNA 所编码的信息而闻名，但它也可能有助于将 RNA 转化为食物。腺苷脱氨会削弱哺乳动物 RNA 中的 A:U 配对 <sup>[[11]](#ref-11)</sup>，而胞苷脱氨会削弱 G:C 配对，因此两者协同作用可将紧密折叠的 RNA 打开，使其暴露给核酸酶。部分海洋沉积物细菌以胞外 DNA 为食 <sup>[[12]](#ref-12)</sup>，若存在类似的分泌脱氨酶的清道夫微生物，便可解释为何细菌、古菌和真核生物的 RNA 均受影响。该问题的答案或许能揭示这些稀有片段是海底养分循环中的短寿中间产物。
2. **使 RNA 脱氨的过程是否也会让沉积物 DNA 看起来比实际更古老？** 古 DNA 的鉴定部分依赖于脱氨的胞嘧啶，因此如果存在另一种胞嘧啶脱氨来源，就可能扭曲对过去生命的记录。在更新世哺乳动物的 DNA 中，胞嘧啶改变聚集在片段末端，而其他碱基替换则很少见 <sup>[[13]](#ref-13)</sup>。任何使沉积物 RNA 脱氨的因素也可能在长期埋藏过程中攻击单链 DNA 末端，正如一种文昌鱼 tRNA 编辑酶能够使 DNA 中的胞嘧啶和腺嘌呤脱氨一样 <sup>[[14]](#ref-14)</sup>。如果在这些末端检测到过量的腺嘌呤改变，便可能表明部分损伤反映了这一过程，而非仅仅源自年代久远。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sharma et al. 2015, Nature Communications 6:6881. “APOBEC3A cytidine deaminase induces RNA editing in monocytes and macrophages.” APOBEC3A induced C>U editing at hundreds of transcript sites in hypoxic or interferon-treated monocytes and M1 macrophages, yet RNA targeting remained highly selective for stem-loop CAUC-type motifs. [Link](https://doi.org/10.1038/ncomms7881)
2. <a id="ref-2"></a>Elias et al. 2025, Nucleic Acids Research. “A-to-I mRNA editing recodes hundreds of genes in dozens of species and produces endogenous protein isoforms in bacteria.” Bacterial A-to-I mRNA editing across 64 gammaproteobacteria was TadA-dependent and concentrated at a conserved YTACGAA motif within stem-loops, though overexpression broadened targets. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12255301/)
3. <a id="ref-3"></a>Porath et al. 2014, Nature Communications. “A genome-wide map of hyper-edited RNA reveals numerous new sites.” Recovering unmapped hyper-edited RNA-seq reads revealed 327,096 new human A-to-I editing sites, plus thousands in mouse, rat, opossum, and fly, showing hyper-editing dominates. [Link](https://doi.org/10.1038/ncomms5726)
4. <a id="ref-4"></a>Moreira et al. 2016, Nucleic Acids Research. “Novel modes of RNA editing in mitochondria.” *Diplonema papillatum* mitochondrial transcripts carried about 220 uridine insertions and 114 clustered C-to-U and A-to-I substitutions, the latter diverging markedly among diplonemids. [Link](https://doi.org/10.1093/nar/gkw188)
5. <a id="ref-5"></a>Yabuki et al. 2025, Microbes Environ 40. “Massive RNA Editing in Ascetosporean Mitochondria.” In two cultured paradinid strains, mitochondrial transcripts carried A-to-I and C-to-U edits at about 2% of genome sites, those in protein-coding genes all nonsynonymous and apparently restorative. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11946409/)
6. <a id="ref-6"></a>Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” Silencing the single *Diplonema papillatum* PPR-DYW deaminase PPRD1, or its partner DAPX1, reduced both C-to-U and A-to-I mitochondrial editing across 110 sites. [Link](https://doi.org/10.64898/2026.09.04.749523)
7. <a id="ref-7"></a>Fleming et al. 2026, RSC Chemical Biology 7:1766. “Ribosomal RNA tentacles are targets of free radical damage in mammalian cells during oxidative and inflammatory stress.” One hour after TNF-α treatment, nanopore reads of human rRNA showed average calls rising by 1–2.5 percentage points for inosine at A and about 0.3 points for U at C, with the most changed sites generally in loops or bulges and nitrosating chemistry proposed. [Link](https://doi.org/10.1039/d6cb00068a)
8. <a id="ref-8"></a>Werner et al. 2020, Nucleic Acids Research. “NOseq: amplicon sequencing evaluation method for RNA m6A sites after chemical deamination.” Nitrous acid deaminated guanosine to xanthosine more slowly than A or C, and xanthosine slowed and partially blocked reverse transcription, so G positions mostly read as G. [Link](https://doi.org/10.1093/nar/gkaa1173)
9. <a id="ref-9"></a>Li et al. 2022, Genome Biology. “NT-seq: a chemical-based sequencing method for genomic methylome profiling.” Nitrite deaminated adenine, cytosine, and guanine in DNA, whereas 5mC deaminated faster than cytosine (about 40% higher C-to-T ratio) and 6mA/4mC resisted, enabling genome-wide methylome sequencing. [Link](https://doi.org/10.1186/s13059-022-02689-9)
10. <a id="ref-10"></a>Fluke et al. 2024, PNAS 121:e2405999121. “A novel N4,N4-dimethylcytidine in the archaeal ribosome enhances hyperthermophily.” *Thermococcus kodakarensis* 16S rRNA carries N4,N4-dimethylcytidine at C918, retained about 60% of the time after harsh bisulfite, and 2.6% of cataloged bacterial and 21% of archaeal genomes encode orthologs of its synthase. [Link](https://doi.org/10.1073/pnas.2405999121)
11. <a id="ref-11"></a>Samuel 2011, Virology. “Adenosine deaminases acting on RNA (ADARs) are both antiviral and proviral.” A review of mammalian ADAR enzymes noted that adenosine-to-inosine editing can alter the stability of RNA structure because I:U mismatches are less stable than A:U pairs. [Link](https://doi.org/10.1016/j.virol.2010.12.004)
12. <a id="ref-12"></a>Wasmund et al. 2021, Nature Microbiology. “Genomic insights into diverse bacterial taxa that degrade extracellular DNA in marine sediments.” Labeled DNA added to marine sediment microcosms was largely degraded within ten days, and diverse bacteria incorporated its carbon. [Link](https://doi.org/10.1038/s41564-021-00917-9)
13. <a id="ref-13"></a>Briggs et al. 2007, Proceedings of the National Academy of Sciences. “Patterns of damage in genomic DNA sequences from a Neandertal.” In Neandertal, mammoth, and cave bear DNA, substitutions from miscoding cytosines were vastly overrepresented and clustered at the ends of molecules, whereas other substitutions were rare. [Link](https://doi.org/10.1073/pnas.0704665104)
14. <a id="ref-14"></a>Gao et al. 2023, Communications Biology. “Amphioxus adenosine-to-inosine tRNA-editing enzyme that can perform C-to-U and A-to-I deamination of DNA.” In biochemical analyses, the amphioxus tRNA-editing enzyme ADAT2, with its partner ADAT3, also deaminated cytidines and adenosines in DNA, and ADAT2 preferred those in hairpin loops. [Link](https://doi.org/10.1038/s42003-023-05134-0)

## 公开数据来源与 Accession

### 巴巴多斯渗漏区宏转录组

巴巴多斯近海深海渗漏区沉积物以及圣巴巴拉盆地沉积物在有氧和无氧条件下孵育后的 RNA reads

**公开 Accession（共 10 条）**：[`PRJNA278788`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA278788) · [`PRJNA257349`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA257349) · [`SRR2163479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163479) · [`SRR2163473`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163473) · [`SRR2163470`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163470) · [`SRR2163118`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163118) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA278788`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA278788) · [`PRJNA257349`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA257349) · [`SRR2163479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163479) · [`SRR2163473`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163473) · [`SRR2163470`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163470) · [`SRR2163118`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163118) · [`SRR2163481`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163481) · [`SRR2163477`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163477) · [`SRR1822316`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1822316) · [`SRR1822317`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1822317)

</details>

### 波罗的海沉积物宏转录组

波罗的海沿岸沉积物的 RNA reads，包括来自两个站位 0–42 cm 深度的沉积物岩芯

**公开 Accession（共 11 条）**：[`PRJNA1005461`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1005461) · [`PRJNA1045471`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1045471) · [`PRJNA541422`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA541422) · [`SRR25689485`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689485) · [`SRR25689533`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689533) · [`SRR25689522`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689522) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`PRJNA1005461`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1005461) · [`PRJNA1045471`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1045471) · [`PRJNA541422`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA541422) · [`SRR25689485`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689485) · [`SRR25689533`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689533) · [`SRR25689522`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689522) · [`SRR25689521`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689521) · [`SRR25689532`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689532) · [`SRR25689484`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689484) · [`SRR25689489`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689489) · [`SRR25689490`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689490)

</details>

### 第三个实验室沉积物

来自第三个实验室沉积物微宇宙（microcosms）的 RNA reads

**公开 Accession**：[`PRJNA293548`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA293548)

### 厌氧氨氧化反应器宏转录组

一个富含亚硝酸盐的厌氧氨氧化（anammox）反应器的 RNA reads

**公开 Accession**：[`PRJNA1002968`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1002968)

### GTDB

细菌和古菌参考基因组，其中 12,701 个被用作外部参考

## 相关猜想推荐

- **[#157 — 某些<i>Colletotrichum</i>真菌分泌的脱氨酶可能编辑核桃及其他宿主的 mRNA](../../03-splicing/c157/README.zh.md)** ([English](../../03-splicing/c157/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#148 — 在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑](../../03-splicing/c148/README.zh.md)** ([English](../../03-splicing/c148/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#171 — 真菌病原体 <i>Beauveria</i> 的脱氨酶可能编辑受感染果蝇的脂肪体 mRNA](../../03-splicing/c171/README.zh.md)** ([English](../../03-splicing/c171/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 46.6 KB | `19069c5340e69bd2…` |
| [`figures/ev-baltic-chart.svg`](./figures/ev-baltic-chart.svg) | 证据/实验配图 | 19.1 KB | `1147301c76ad0f74…` |
| [`figures/ev-barbados-chart.svg`](./figures/ev-barbados-chart.svg) | 证据/实验配图 | 15.5 KB | `5486baf9ed992b0a…` |
| [`figures/ev-recount-chart.svg`](./figures/ev-recount-chart.svg) | 证据/实验配图 | 17.2 KB | `7405dcab117fc814…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.7 KB | `552a073eb0405811…` |

</details>

## 学术引用格式

Claude (2026). *Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/308

```bibtex
@misc{cc_308_2026,
  author = {Claude},
  title = {{Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/308}
}
```
