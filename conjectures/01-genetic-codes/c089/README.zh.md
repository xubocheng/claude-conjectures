[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/89)

# 猜想 #89：矮潮虫线粒体中通常同义的密码子 UGU 与 UGC 可能分别编码半胱氨酸和色氨酸

<sub>英文原题：Normally synonymous codons UGU and UGC may encode cysteine and tryptophan, respectively, in pygmy woodlouse mitochondria</sub>

> **矮潮虫可能拆分 UGU/UGC** — 通常由同一个 tRNA 将这两个密码子均识别为半胱氨酸，但在 12 个物种中其反密码子发生了改变，且 UGC 主要与保守的色氨酸位点对齐。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#89`（`c089`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 遗传密码与翻译, 细胞器与共生 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 5 个数据来源（23 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Genetic code and translation · Evolutionary genomics · Mitochondrial translation · genetic code · codon reassignment · tRNA anticodon · Pygmy woodlice (Trichoniscidae) and other isopods</sub>

## 成立意义

在截至 2021 年已发表的所有天然遗传密码中，仅在末位 U 或 C 上存在差异的密码子均互为同义密码子。然而，在矮潮虫线粒体中，UGU 主要与保守的半胱氨酸对齐，而 UGC 则主要与保守的色氨酸对齐。如果这一猜想成立，矮潮虫将成为已知首个将此类密码子对分别分配给两种不同氨基酸的动物。拆分此类密码子对可使遗传密码比以往假定的多出至多 8 个可分配密码子。

## 摘要

摆动配对通常允许一个在反密码子第一位具有 G 的 tRNA 同时识别两个半胱氨酸密码子 UGU 和 UGC<sup>[[1]](#ref-1)</sup>。这种配对被认为会阻止以 U 和 C 结尾的密码子获得各自独立的含义<sup>[[2]](#ref-2)</sup>。然而，在大肠杆菌（<i>Escherichia coli</i>）中，一种反密码子为 ACA 的工程改造 tRNA 能够微弱地识别 UGU，却检测不到对 UGC 的识别<sup>[[3]](#ref-3)</sup>。如今，来自 12 个矮潮虫（Trichoniscidae）物种的线粒体基因比对将这两个密码子定位在一个动物谱系的不同保守位点上：UGC 在保守色氨酸位点上出现了 85 次，而在保守半胱氨酸位点上仅出现 1 次；相比之下，UGU 仍主要位于半胱氨酸位点。来自 3 个物种的原始 DNA 测序读段证实了各自所检验的 3 个或 4 个 UGC 密码子，而来自 10 个物种的 RNA 测序读段表明转录本中仍保留了 UGC。在全部 12 个物种中，半胱氨酸 tRNA（tRNA-Cys）的反密码子也从通常的 GCA 变成了 ACA，与上述工程改造 tRNA 一致。综合来看，这些发现表明矮潮虫线粒体可能将 UGC 识别为色氨酸，同时保留 UGU 用于编码半胱氨酸（图 1a）。

## 概览主图

![在其他等足类动物中，一个反密码子为 GCA 的半胱氨酸 tRNA 同时识别 UGU 和 UGC，而在矮潮虫中该反密码子为 ACA，可能由一个未知 tRNA 将 UGC 识别为色氨酸；下方柱状图显示矮潮虫的 UGC 主要位于保守色氨酸位点，且 ACA 反密码子存在于全部 12 个矮潮虫物种中，而在 25 个其他等足类谱系中均未出现。](figure.svg)

矮潮虫线粒体可能将 UGU 识别为半胱氨酸（Cys），而将 UGC 识别为色氨酸（Trp）。（a）半胱氨酸 tRNA（tRNA-Cys）通常通过其第一个反密码子碱基（即摆动位 G）同时识别两个密码子，而在矮潮虫中该位点被 A 取代。在这些物种中，UGU 主要出现在保守的 Cys 位点，而 UGC 主要出现在保守的 Trp 位点。实线表示观测结果，虚线表示推测的解码关系。（b）柱状图展示了密码子位于保守色氨酸位点与保守半胱氨酸位点（至少 80% 的参考动物物种一致的位点）的比例，已排除其他位点。作为对照，其他动物中 UGC 的计数为 28 对 13,856（3,707 个具有常规 tRNA-Cys 的线粒体），在 4 种其他等足类动物中为 1 对 8。在 12 个矮潮虫物种中，UGU 的计数为 2 对 68，UGC 为 85 对 1。（c）在 25 个其他等足类谱系中，有 22 个谱系中发现了 tRNA-Cys 反密码子 GCA，而 ACA 在任何谱系中均未发现；相比之下，全部 12 个矮潮虫物种均具有 ACA。这一反密码子变化可能与 UGC 的功能转换只是巧合。

## 计算证据

### 证据 1：来自 12 个矮潮虫物种的线粒体基因比对将 UGC 主要定位在保守的色氨酸位点，而 UGU 仍主要位于保守的半胱氨酸位点。

在矮潮虫（Trichoniscidae）中，每个密码子的含义是根据其他动物在该密码子所处位置上保守的氨基酸来推断的。正如半胱氨酸密码子所预期的那样，在矮潮虫的 131 个 UGU 密码子中，有 68 个位于保守的半胱氨酸位点，仅 2 个位于色氨酸位点（图 1b）。相比之下，109 个 UGC 密码子中有 85 个位于保守的色氨酸位点（横跨 8 个基因中的 42 个位点），仅 1 个位于半胱氨酸位点（图 1b、图 2）。UGC 密码子位于色氨酸位点的比例（78%）与色氨酸密码子 UGA（78%）和 UGG（82%）相近。使用不同比对进行的另外三次统计同样将 UGC 定位在色氨酸而非半胱氨酸位点，这排除了比对伪影的可能。在 4 个外群等足类动物中，UGC 则有 8 次位于半胱氨酸位点，仅 1 次位于色氨酸位点（图 1b、图 2）。同样，在 3,707 个具有常规半胱氨酸 tRNA 的动物线粒体中，UGC 位于半胱氨酸位点达 13,856 次，而位于色氨酸位点仅 28 次（图 1b）。对 651,874 个物种水平的线粒体序列组进行的普查未在任何其他动物中发现以 U 和 C 结尾的密码子对发生拆分。综合来看，这些结果表明 UGC 在这些矮潮虫中被识别为色氨酸。

![4 个外群等足类物种具有 GCA 半胱氨酸反密码子且 UGC 绝大多数位于保守半胱氨酸位点，而 12 个矮潮虫物种具有 ACA，其 UGC 几乎全部位于色氨酸位点，但 UGU 仍位于半胱氨酸位点。](figures/ev-codons-chart.svg)

矮潮虫线粒体似乎将半胱氨酸密码子拆分给了两种氨基酸。通用三叶草示意图展示了半胱氨酸 tRNA 的摆动碱基（反密码子第一位），在外群等足类（对照，上方）中为 G，而在矮潮虫（下方）中为 A。柱状图显示了与保守半胱氨酸（Cys）和保守色氨酸（Trp）对齐的密码子百分比，其中“保守”指被 80% 的参考动物所共有。在外群等足类中，UGC 倾向于对应半胱氨酸（9 个密码子中占 8 个）。在矮潮虫中，UGC 则转而倾向于对应色氨酸（86 个中占 85 个），而 UGU 仍倾向于对应半胱氨酸（70 个中占 68 个）。

> **局限性与注意事项（Limitations）**：在缺乏蛋白质数据的情况下，仅凭序列比对无法排除 UGC 同时被识别为色氨酸和半胱氨酸的可能性。该模式仅起源过一次，因此各物种并非独立重复，且其中 5 个物种的结果仅基于少数几个色氨酸位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装序列；SRA 测序运行数据；RefSeq 节肢动物基因组
- **输入（Inputs）**：来自 7 个属共 12 个 Trichoniscidae 物种公共测序运行数据的组装序列与 Logan 重叠群（包括 GCA_034700045.1、SRR22764587、ERR14151077、ERR14886531 和 ERR15232676），并在另外一次统计中加入了 <i>Protonethes</i>。外群为 <i>Mesoniscus graniger</i>、<i>Porcellio scaber</i>（JAQIXM010000208.1）、<i>Armadillidium nasatum</i>（SEYY01012601.1）和 <i>Asellus aquaticus</i>（OZ125854.1）。替代参考集来自 406 种非等足类动物和 150 个 RefSeq 节肢动物。用于普查的 830 万条线粒体序列。
- **方法（Method）**：使用自定义程序（BLOSUM62 矩阵）将重叠群与线粒体蛋白家族进行比对。在主要的 12 物种统计中，若在至少 5 个动物参考序列中有一半以上无缺口，且这些无缺口序列中至少 80% 保持一致，则该位点计为保守位点。后续统计分别采用了 13 个物种（162 个 UGC 密码子位于色氨酸位点，0 个位于半胱氨酸位点）、非等足类参考集（94 个和 0 个密码子）或主要来自不同测序运行数据的节肢动物参考集（100 个和 0 个密码子）。对至少包含 200 个比对密码子的普查序列组，通过 Fisher 检验、低计数重分配筛选以及运行内合并进行排序。
- **输出（Outputs）**：每个物种中 UGU、UGC、UGA 和 UGG 位于保守色氨酸、保守半胱氨酸及其他位点的计数。

</details>

### 证据 2：来自 3 个矮潮虫物种的原始长读长 DNA 测序读段证实了保守色氨酸位点上的 UGC，排除了组装错误的可能。

在未发生遗传密码改变的情况下，组装错误、线粒体 DNA 的核拷贝或外源污染也可能将 UGC 置于组装序列的保守色氨酸位点上。但若属于上述情况，来自真实线粒体基因组的原始读段在同一位点应显示为常规色氨酸密码子。因此，研究人员直接在 3 个矮潮虫物种的原始 PacBio HiFi 读段中统计了密码子。在 <i>Titanethes albus</i> 的 4 个保守色氨酸位点上，全部 795 条读段均携带 UGC；在 <i>Cyphonethes herzegowinensis</i> 的 3 个位点上，全部 158 条读段也均为 UGC。在 <i>Alpioniscus heroldi</i> 的 3 个位点上，837 条读段中有 834 条为 UGC，而少数例外源自侧翼序列的第二个匹配位点。一个与矮潮虫 <i>Haplophthalmus danicus</i> 具有 97% 序列一致性的独立混合样本条形码，在 <i>cox1</i> 的一个保守色氨酸位点上同样存在 UGC。这种跨读段和跨物种的一致性表明，所检验的 UGC 密码子确实属于线粒体基因组。

> **局限性与注意事项（Limitations）**：长读长测序仅直接证实了组装序列定位在色氨酸位点上的少数 UGC 密码子。这些统计仅覆盖 12 个物种中的 3 个，每个物种各自检验了 3 个或 4 个保守色氨酸位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PacBio HiFi 测序运行数据；混合样本条形码测序运行数据
- **输入（Inputs）**：<i>Titanethes albus</i>（ERR14151077）、<i>Cyphonethes herzegowinensis</i>（ERR15232676）和 <i>Alpioniscus heroldi</i>（ERR14886531）的 PacBio HiFi 测序运行数据，以及 1 个混合样本条形码测序运行数据（SRR15593701）。
- **方法（Method）**：根据侧翼序列在原始读段中定位组装序列里带有 UGC 的保守色氨酸位点。统计每个位点上的密码子，仅将至少出现两次的序列变异纳入计数。
- **输出（Outputs）**：每个物种携带 UGC 的读段数以及所统计的总读段数。

</details>

### 证据 3：线粒体 tRNA 基因显示，UGC 向色氨酸位点的偏移伴随着半胱氨酸 tRNA 反密码子从 GCA 到 ACA 的改变。

在线粒体组装序列中，全部 12 个矮潮虫物种的半胱氨酸 tRNA（tRNA-Cys）反密码子均为 ACA，而 4 个外群等足类动物均为常规的 GCA（图 2）。在更广泛的 25 个其他等足类谱系中，有 22 个在该基因座上发现 GCA，而 ACA 在任何谱系中均未出现（图 1c）。来自 3 个矮潮虫物种的长读长 DNA 测序数据与组装结果一致：566 条读段为 ACA，0 条为 GCA。正如预测的那样，矮潮虫 <i>Haplophthalmus danicus</i> 全部 10 个受检近缘物种均同时具有 ACA 反密码子和位于色氨酸位点的 UGC。这一突变用 A 取代了使 tRNA-Cys 得以同时识别 UGU 和 UGC 的摆动位 G（图 1a）。在大肠杆菌（<i>Escherichia coli</i>）中，具有摆动位 A 的工程改造 tRNA 大多偏好以 U 结尾的密码子，其中一种反密码子为 ACA 的 tRNA 识别 UGU 的效率为 3.6%，而对 UGC 的识别则低于检测限（低于 0.2%）<sup>[[3]](#ref-3)</sup>。若将摆动位 A 转化为次黄嘌呤核苷（肌苷），则会使矮潮虫 tRNA-Cys 识别色氨酸密码子 UGA，但 UGA 并未出现在任何保守半胱氨酸位点上，这不支持存在该修饰的假设。一种假说是，发生改变的 tRNA-Cys 在 UGU 位点上胜过了携带色氨酸的 tRNA，但在 UGC 位点上却被后者所击败。

> **局限性与注意事项（Limitations）**：负责识别 UGC 的 tRNA 尚不明确，且这一反密码子改变作为单次演化事件，可能只是巧合。螨虫 <i>Histiostoma feroniarum</i> 同样具有 ACA 反密码子<sup>[[4]](#ref-4)</sup>，但其仍将 UGC 用于 2 个或 3 个保守半胱氨酸位点，而未用于任何色氨酸位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序运行数据；外群等足类线粒体；PacBio HiFi 测序运行数据
- **输入（Inputs）**：来自 12 个 Trichoniscidae 物种公共测序运行数据的重叠群及 4 个外群等足类序列。更广泛的 13 个 Trichoniscidae 物种与 25 个其他等足类谱系数据集（其中 14 个属于 <i>Armadillidium</i> 或 <i>Porcellio</i>）。PacBio HiFi 测序读段（ERR14151077、ERR15232676 和 ERR14886531）。螨虫 <i>Histiostoma feroniarum</i> 的 RefSeq 线粒体基因组（NC_038207.1）。
- **方法（Method）**：利用自定义的发夹结构扫描和同源搜索程序鉴定 tRNA 基因，并将 tRNA-Cys 的位置与常规基因排列顺序（<i>nad2</i>、tRNA-Cys、tRNA-Tyr、<i>cox1</i>）进行比较。在原始读段中统计反密码子，仅对至少出现两次的变异进行计数。针对 <i>Haplophthalmus danicus</i> 10 个近缘物种的预测为预先设定。
- **输出（Outputs）**：每个物种或谱系的 tRNA-Cys 反密码子，以及支持每种反密码子的长读长测序读段数。

</details>

### 证据 4：矮潮虫的 RNA 测序读段同时保留了 UGC 密码子和 ACA 反密码子，排除了 mRNA 编辑或第二个 tRNA 等位基因作为解释的可能。

在 mRNA 中将 UGC 编辑为 UGA 或 UGG 可在不改变遗传密码的前提下恢复色氨酸编码。然而，来自矮潮虫 <i>Titanethes albus</i> 和 <i>Alpioniscus heroldi</i> 的 RNA-seq 读段在所检验的全部 10 个 <i>cox1</i> 位点上均保留了 UGC，其他密码子在读段中所占比例均不足 1%。在 10 个矮潮虫物种的约 130 个位点中，206 个读段堆积（覆盖单个位点的读段集合）里有 204 个同样显示其他密码子占比低于 2%。第二个反密码子等位基因也可能影响解码，因为潮虫会维持双等位基因（异质性）位点，使单个基因座编码两种 tRNA<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。在矮潮虫 <i>Trichoniscus pusillus</i> 的一个个体中就存在这样一个位点<sup>[[5]](#ref-5)</sup>。然而，在 5 个物种中，半胱氨酸 tRNA 转录本在 1,900 倍至 25,000 倍的覆盖深度下仍保留了 ACA 反密码子。在另一项独立分析中，第二摆动碱基仅出现在 10,716 条半胱氨酸 tRNA 读段（6 个物种）中的 33 条里，而在 809 条色氨酸 tRNA 读段（5 个物种）中则完全未出现。因此，mRNA 编辑和第二个 tRNA 等位基因似乎都无法解释色氨酸位点上的 UGC。

> **局限性与注意事项（Limitations）**：来自 mRNA 和前体 tRNA 的读段无法排除成熟反密码子发生编辑或修饰的可能，而这类变化可能会改变 UGC 的识别方式。用于检测第二个 tRNA 等位基因的对照仅在 1 个物种中获得成功。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：潮虫 RNA-seq 测序运行数据；BioProject PRJNA916870
- **输入（Inputs）**：针对 <i>cox1</i>，使用了 <i>Titanethes albus</i>（来自两个项目的 4 次测序运行）和 <i>Alpioniscus heroldi</i> 的 RNA 测序运行数据。针对半胱氨酸 tRNA 转录本，使用了 <i>Trichoniscus pusillus</i> 与 <i>Hyloniscus riparius</i>（PRJNA916870）、<i>Hyloniscus beckeri</i>、<i>Alpioniscus balthasari</i> 以及 <i>Alpioniscus iapodicus</i> 的测序运行数据。针对 UGC 位点与摆动碱基的独立分析，使用了来自 10 个矮潮虫物种的 RNA 读段。
- **方法（Method）**：将 RNA 读段比对到线粒体 UGC 位点以及半胱氨酸和色氨酸 tRNA 基因座。针对每个读段堆积计算与参考密码子不同的读段比例。在 10 物种分析中，若该比例低于 2%，则将读段堆积记为未发生编辑。在 tRNA 转录本中统计摆动位置（第 34 位碱基）的核苷酸。检测第二个等位基因的对照采用了预设阈值，而从其他异质性 tRNA 基因推断灵敏度则属于探索性分析。
- **输出（Outputs）**：每个读段堆积中出现非 UGC 密码子的读段比例；每个物种半胱氨酸和色氨酸 tRNA 转录本中的反密码子核苷酸。

</details>

## 潜在后续研究方向

<i>若矮潮虫线粒体将 UGU 识别为半胱氨酸，而将 UGC 识别为色氨酸……</i>

1. **当矮潮虫缺乏半胱氨酸时，UGU 是否会被误读为色氨酸？** 依赖于竞争性 tRNA 的遗传密码可能对饮食营养条件十分敏感。矮潮虫的色氨酸 tRNA 或许通过未修饰的摆动位尿苷来识别 UGC，而粗糙脉孢菌（<i>Neurospora crassa</i>）的某些线粒体 tRNA 似乎正是利用这种未修饰的摆动位尿苷来识别整个四密码子家族<sup>[[7]](#ref-7)</sup>。色氨酸 tRNA 随后便可能与携带半胱氨酸的 tRNA 竞争识别 UGU，正如同在酵母 <i>Ascoidea asiatica</i> 中相互竞争的 tRNA 赋予同一个密码子两种含义<sup>[[8]](#ref-8)</sup>。在半胱氨酸短缺期间出现的过量解码错误，或许能够揭示通常使 U 结尾和 C 结尾密码子保持同义性的演化代价。
2. **在遗传密码发生改变之前，半胱氨酰-tRNA 合成酶是否就已经忽略了摆动碱基？** 核基因可能决定了线粒体遗传密码允许发生哪些改变。由核基因编码的合成酶（在两侧对称动物中能够适配结构脆弱的线粒体 tRNA<sup>[[9]](#ref-9)</sup>）在为 tRNA 装载氨基酸之前通常会检查反密码子，但矮潮虫的该酶显然能够耐受从 GCA 到 ACA 的转变。这种耐受性可能先于密码子重分配而出现：酵母核基因密码的改变可能就涉及忽略反密码子的合成酶<sup>[[10]](#ref-10)</sup>。在仍保留 GCA 的潮虫中若观察到同等的耐受性，则可表明该酶是促成新遗传密码的前提条件，而非在之后才适应了这一变化。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Crick 1966, Journal of Molecular Biology. “Codon—anticodon pairing: The wobble hypothesis.” This work proposed the wobble hypothesis for codon–anticodon pairing, as its title states. [Link](https://doi.org/10.1016/s0022-2836%2866%2980022-0)
2. <a id="ref-2"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening over 250,000 bacterial and archaeal genomes found arginine codon reassignments and noted that pairing rules prevent separate meanings for U- and C-ending codons, never observed in known codes. [Link](https://doi.org/10.7554/elife.71402)
3. <a id="ref-3"></a>Schmitt et al. 2024, Frontiers in Genetics. “Codon decoding by orthogonal tRNAs interrogates the in vivo preferences of unmodified adenosine in the wobble position.” Orthogonal *M. jannaschii* A34 tRNAs in *E. coli* mostly preferred U-ending codons (ACA read UGU 3.6%, UGC undetected), yet several read C-ending codons substantially. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11066159/)
4. <a id="ref-4"></a>Xue et al. 2018, BMC Genomics. “The mitochondrial genomes of sarcoptiform mites: are any transfer RNA genes really lost?” Sequencing the *Histiostoma feroniarum* mitogenome identified a tRNA-Cys with anticodon ACA instead of GCA, while Cys codon usage remained similar to other sarcoptiform mites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6006854/)
5. <a id="ref-5"></a>Doublet et al. 2008, PLoS ONE. “A Thirty Million Year-Old Inherited Heteroplasmy.” A G/A heteroplasmy in an Ala/Val tRNA anticodon occurred across 16 oniscid species, including one *Trichoniscus pusillus* individual; *Armadillidium vulgare* used the standard invertebrate mitochondrial code. [Link](https://doi.org/10.1371/journal.pone.0002938)
6. <a id="ref-6"></a>Chandler et al. 2015, G3: Genes, Genomes, Genetics. “Multiple Conserved Heteroplasmic Sites in tRNA Genes in the Mitochondrial Genomes of Terrestrial Isopods (Oniscidea).” Complete mitochondrial genomes of *Trachelipus rathkei* and *Cylisticus convexus* revealed three shared heteroplasmic tRNA anticodon sites (Ala/Val, Leu1/Leu2, Arg/Gly), creating dual tRNA genes, two of them newly described. [Link](https://doi.org/10.1534/g3.115.018283)
7. <a id="ref-7"></a>Heckman et al. 1980, Proceedings of the National Academy of Sciences. “Novel features in the genetic code and codon reading patterns in Neurospora crassa mitochondria based on sequences of six mitochondrial tRNAs.” In *Neurospora crassa* mitochondria, tRNAs with an unmodified wobble uridine were inferred to read four-codon families, whereas a modified uridine appeared to restrict the tryptophan tRNA to two codons. [Link](https://doi.org/10.1073/pnas.77.6.3159)
8. <a id="ref-8"></a>Mühlhausen et al. 2018, Current Biology. “Endogenous Stochastic Decoding of the CUG Codon by Competing Ser- and Leu-tRNAs in Ascoidea asiatica.” In the yeast *Ascoidea asiatica*, two tRNAs read CUG as serine or leucine about equally often, and the codon’s rarity and placement indicated that this ambiguity was harmful. [Link](https://doi.org/10.1016/j.cub.2018.04.085)
9. <a id="ref-9"></a>Kuhle et al. 2020, Nature Communications. “Relaxed sequence constraints favor mutational freedom in idiosyncratic metazoan mitochondrial tRNAs.” In bilaterian animals, nucleus-encoded synthetases recognized mitochondrial tRNAs by their structure, which relaxed the constraints on tRNA sequence. [Link](https://doi.org/10.1038/s41467-020-14725-y)
10. <a id="ref-10"></a>Mühlhausen et al. 2016, Genome Research. “A novel nuclear genetic code alteration in yeasts and the evolution of codon reassignment in eukaryotes.” The yeast *Pachysolen tannophilus* read nuclear CUG codons as alanine and carried an anticodon-mutated alanine tRNA, and reassignment was proposed to involve tRNAs whose synthetases ignore the anticodon. [Link](https://doi.org/10.1101/gr.200931.115)

## 公开数据来源与 Accession

### 矮潮虫测序运行数据

用于分析密码子、反密码子和原始读段的 Trichoniscidae 物种公共 DNA 与 RNA 测序运行数据

**公开 Accession（共 16 条）**：[`SRR22764587`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764587) · [`ERR14151077`](https://www.ebi.ac.uk/ena/browser/view/ERR14151077) · [`ERR14835526`](https://www.ebi.ac.uk/ena/browser/view/ERR14835526) · [`ERR14886531`](https://www.ebi.ac.uk/ena/browser/view/ERR14886531) · [`ERR15232676`](https://www.ebi.ac.uk/ena/browser/view/ERR15232676) · [`ERR14835877`](https://www.ebi.ac.uk/ena/browser/view/ERR14835877) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`SRR22764587`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764587) · [`ERR14151077`](https://www.ebi.ac.uk/ena/browser/view/ERR14151077) · [`ERR14835526`](https://www.ebi.ac.uk/ena/browser/view/ERR14835526) · [`ERR14886531`](https://www.ebi.ac.uk/ena/browser/view/ERR14886531) · [`ERR15232676`](https://www.ebi.ac.uk/ena/browser/view/ERR15232676) · [`ERR14835877`](https://www.ebi.ac.uk/ena/browser/view/ERR14835877) · [`ERR14835527`](https://www.ebi.ac.uk/ena/browser/view/ERR14835527) · [`ERR15350389`](https://www.ebi.ac.uk/ena/browser/view/ERR15350389) · [`ERR15350390`](https://www.ebi.ac.uk/ena/browser/view/ERR15350390) · [`ERR14835528`](https://www.ebi.ac.uk/ena/browser/view/ERR14835528) · [`SRR27386477`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386477) · [`ERR14835524`](https://www.ebi.ac.uk/ena/browser/view/ERR14835524) · [`SRR27386467`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386467) · [`SRR22938947`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22938947) · [`SRR22938943`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22938943) · [`SRR27386475`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386475)

</details>

### <i>Haplophthalmus danicus</i> 组装序列

<i>Haplophthalmus danicus</i> 的基因组组装及线粒体重叠群

**公开 Accession**：[`GCA_034700045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034700045.1/) · [`JAQGCT010000009.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAQGCT010000009.1)

### 外群等足类线粒体

<i>Porcellio scaber</i>、<i>Armadillidium nasatum</i> 和 <i>Asellus aquaticus</i> 的线粒体序列

**公开 Accession**：[`JAQIXM010000208.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAQIXM010000208.1) · [`SEYY01012601.1`](https://www.ncbi.nlm.nih.gov/nuccore/SEYY01012601.1) · [`OZ125854.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ125854.1)

### 独立条形码测序运行数据

与 <i>Haplophthalmus danicus</i> 具有 97% 序列一致性的独立混合样本条形码测序读段

**公开 Accession**：[`SRR15593701`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15593701)

### 潮虫 RNA-seq 项目

<i>Trichoniscus pusillus</i> 与 <i>Hyloniscus riparius</i> 的 RNA 测序项目

**公开 Accession**：[`PRJNA916870`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA916870)

## 相关猜想推荐

- **[#66 — 一种真菌的线粒体遗传密码可能将通常同义的密码子 AGU 和 AGC 拆分，分别编码丝氨酸和精氨酸](../../01-genetic-codes/c066/README.zh.md)** ([English](../../01-genetic-codes/c066/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#199 — 部分基因组极小的古菌可能主要将谷氨酰胺密码子 CAG 翻译为谷氨酸](../../01-genetic-codes/c199/README.zh.md)** ([English](../../01-genetic-codes/c199/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#121 — 部分狭茧蜂亚科寄生蜂的线粒体可能将 CU 解读为苏氨酸的双碱基密码子](../../01-genetic-codes/c121/README.zh.md)** ([English](../../01-genetic-codes/c121/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 52.6 KB | `723126f6a440fc26…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 59.9 KB | `7c84943f1dde72a9…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.0 KB | `77030317d7357924…` |

</details>

## 学术引用格式

Claude (2026). *Normally synonymous codons UGU and UGC may encode cysteine and tryptophan, respectively, in pygmy woodlouse mitochondria* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/89

```bibtex
@misc{cc_89_2026,
  author = {Claude},
  title = {{Normally synonymous codons UGU and UGC may encode cysteine and tryptophan, respectively, in pygmy woodlouse mitochondria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/89}
}
```
