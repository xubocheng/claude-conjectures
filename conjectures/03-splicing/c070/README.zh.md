[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/70)

# 猜想 #70：一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷

<sub>英文原题：A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA</sub>

> **裸藻核糖体 RNA** — 在博奈尔岛的微生物席中，这种未培养原生生物的 DNA 在这些位点大多为 C，但其核糖体 RNA 几乎总是显示为 U。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#70`（`c070`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 单细胞数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（53 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA editing and modification · Genetic code and translation · Ribosomes · Protists · RNA biology · Protist evolution · C-to-U editing · ribosomal RNA · Euglenozoa · uncultured Gaulosia-related euglenids, Bonaire mats</sub>

## 成立意义

核糖体 RNA（rRNA）构成核糖体的核心，而细胞核编码的 rRNA 通常被视为其对应基因的忠实转录本。如果这一猜想成立，单细胞鞭毛虫类群——裸藻（euglenids）中的一支海底谱系将成为例外，在转录后将这些 RNA 中的许多胞苷转化为尿苷。因此，其核糖体组装过程将包含一个 RNA 编辑步骤。更普遍地说，用于对生物进行分类的 rRNA 基因并不总能预测其核糖体中的实际 RNA 序列。

## 摘要

此前已知 rRNA 的 C-to-U 编辑发生于植物卷柏属（<i>Selaginella</i>）<sup>[[1]](#ref-1)</sup> 以及裸藻近缘类群双鞭毛虫（diplonemids）<sup>[[2]](#ref-2)</sup> 的线粒体中。在线粒体之外，tRNA <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>、7SL RNA <sup>[[5]](#ref-5)</sup> 以及人类前体 rRNA <sup>[[6]](#ref-6)</sup> 的少数位点也曾报道存在 C-to-U 改变。然而，来自博奈尔岛微生物席的 DNA 和 RNA 测序读段如今揭示了约 90 个位点，其中一支未培养裸藻谱系的核 rRNA 在这些位点上与相应的 DNA 存在差异。在与同一参考序列其余部分完全一致的读段中，这些位点在 96.1% 的 DNA 碱基判读中为 C，但在 99.7% 的 RNA 碱基判读中为 U（图 1a、b）。更大范围的扫描发现其他类型的差异极少，且一些近缘谱系也表现出类似的 C-to-U 差异偏好。因此，该博奈尔谱系可能先转录出在这些保守位点带有 C 的 18S 和 28S rRNA，随后再将 C 编辑为 U（图 1a）。

## 概览主图

![从基因到核糖体的过程中，酵母无需编辑即可将 T 转录为 U，而一种海底裸藻基因中为 C、rRNA 中为 U，两者之间以虚线表示将胞苷编辑为尿苷的步骤；柱状图显示 DNA 中 96.1% 为 C 对比 rRNA 中 99.7% 为 U，以及 81 处 C-to-U 差异对比另外两种类型各 1 处差异。](figure.svg)

一种海底裸藻可能在核糖体 RNA（rRNA）中将胞苷（C）编辑为尿苷（U）。(a) 作为典型真核生物的酵母从基因编码的 T 转录出 U，而该裸藻可能转录出 C，随后由一种未知酶将其转化为 U。裸藻 18S 和 28S rRNA 在约 90 个保守位点（图中绘出 4 个）与 DNA 不同。在 39 个可比对的 18S 位点中，编辑将在其中 36 个位点恢复与酵母一致的碱基。实线框表示观测结果，虚线框表示推测步骤。(b) 柱状图汇总了在与同一参考序列其余部分完全一致的读段中，92 个候选编辑位点（rRNA 中覆盖 91 个）的碱基判读数（n）。DNA 判读中 96.1% 为 C、3.9% 为 T，而 rRNA 判读中 0.3% 为 C、99.7% 为 U。由于 DNA 和 RNA 来自不同细胞，编码 T 的基因拷贝仍可能提供这些 U。(c) 在所扫描的约 6,750 个未预先筛选位点中，有 81 个位点在 DNA 中为 C 而在 rRNA 中为 U。其他类型的差异作为对照，包括 1 个 U-to-C（DNA 中为 T）差异和 1 个 A-to-G 差异。

## 计算证据

### 证据 1：博奈尔微生物席的宏基因组和宏转录组揭示约 90 个 rRNA 位点，其中一个裸藻谱系在这些位点上 DNA 多为 C 而 RNA 为 U。

研究人员在精确匹配片段中对 DNA 和 RNA 进行了比较，这些片段除 92 个候选编辑位点（除 1 个外其余均位于 18S 和 28S 中）外，与同一参考 rDNA 单元完全一致。在这些位点上，1,991 次 DNA 碱基判读中有 96.1% 为 C，而 164,666 次 RNA 碱基判读中有 99.7% 为 U（图 2）。对约 6,750 个未预先筛选位点的更广泛扫描同样发现了 81 处 C-to-U 差异，但仅有 1 处 U-to-C 差异和 1 处 A-to-G 差异（要求 DNA 和 RNA 中主要碱基比例均至少为 70%，且片段中最多存在 1 处嘌呤–嘧啶错配，该过滤条件可限制颠换；图 1c）。多项检验评估了这些 U 是否仅仅来自编码 T 的基因拷贝。首先，此类基因拷贝应当产生在候选位点全为 T 的 DNA 片段，然而在跨越四个或更多位点的 221 条精确匹配 DNA 片段中，没有任何一条全为 T（图 2）。该结果将编码 T 的基因拷贝比例限制在精确匹配 DNA 的 1.5% 以下。其次，尽管精确匹配会合并不同株系，但可溯源至编码 C 的株系的 28S RNA 在碱基判读中仍有 1,011 次为 U，仅 4 次为 C。第三，保留了 5′ 间隔区的体前体 rRNA（precursor rRNA）在 40 条高度匹配片段中有 38 条含有 U，而相应的 DNA 几乎总是含有 C。这些位点的保守性体现在酵母在 39 个可比对 18S 位点中的 36 个位点编码 T，因此 U 恢复了常见碱基（图 1a）。这些结果支持存在 RNA 编辑，并提示在所检测的少数最靠近 5′ 端的 18S 位点上，U 在间隔区被切除之前就已经出现。

![绘有一条带 U 的裸藻 rRNA 位于其两种可能来源之间——带有 C 的基因以及在 221 条 DNA 片段中未发现的虚线表示的编码 T 拷贝，旁边的柱状图显示 1,991 次 DNA 碱基判读中 C 占 96.1%，164,666 次 rRNA 碱基判读中 U 占 99.7%。](figures/ev-rrna-chart.svg)

一支博奈尔裸藻谱系在 92 个候选编辑位点上 DNA 多为 C 而 rRNA 为 U。左图：五个位点示例说明 U 如何可能源于 RNA 编辑或源于编码 T 的基因拷贝。右图：柱状图汇总了精确匹配片段的碱基判读数（n），这些片段除候选位点外均与同一参考 rDNA 单元一致。判读结果中 DNA 为 96.1% C，rRNA 为 99.7% U（覆盖 91 个位点）。全 T DNA 对照用于检验编码 T 的基因拷贝，但在跨越四个或更多位点的 221 条 DNA 片段中，没有任何一条在每位点都为 T。DNA 和 RNA 来自不同细胞。

> **局限性与注意事项（Limitations）**：由于 DNA 和 RNA 来自不同细胞，这些 U 仍有可能转录自编码 T 的基因拷贝。尽管与编码 T 株系相匹配的 RNA 占比很小，但远高于这些株系在 DNA 中所占的比例。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA 测序运行；BioProject PRJNA1429302；组装的 rDNA 参考序列
- **输入（Inputs）**：项目 PRJNA1429302 提供了 12 个 DNA 测序运行（SRR37433709–14、17、28、37–40）和 20 个非链特异性 RNA 测序运行（SRR37433715、16、18–27、29–36）。参考 rDNA 单元由 SRR37433739 组装而成。精确匹配比较使用了 9 个 DNA 和 20 个 RNA 测序运行，更大范围扫描使用了 7 个 DNA 测序运行，而更宽松匹配使用了全部 12 个 DNA 测序运行。前体比较使用了 12 个 DNA 和 10 个 RNA 测序运行。
- **方法（Method）**：使用自定义程序以嘌呤/嘧啶种子比对每个片段的双端读段，保留精确匹配结果并去除重复（DNA 中位测序深度为 23 倍）。这 92 个位点包括位于间隔区 ITS1 中的 1 个位点。更宽松的匹配还允许在该裸藻支系的其他候选位点存在差异。通过 DNA 片段在候选位点带有 C 的株系特异性 28S 变异体，将 RNA 溯源至编码 C 的株系（145 个变异体中有 66 个，其中 50 个被 RNA 覆盖）。保留 5′ 间隔区的片段通过 31-mers 筛选，最多允许 2% 的其他差异。未使用精确匹配时的上限基于来自同一间隔区家族的 47 条片段计算得出。随机引物对照将引物所读取的 83 个候选位点碱基与基因编码 U 位点的碱基进行了比较。子抽样包含成熟 RNA 的 1%，而留出检验则在两个微生物席中挑选位点并在另外两个微生物席中进行评估。
- **输出（Outputs）**：每个位点上 C 和 T（DNA）或 C 和 U（RNA）的计数、这些碱基沿每条片段的分布模式，以及编码 T 基因拷贝频率的上限。

</details>

### 证据 2：来自其他测序项目的 DNA 和 RNA 读段显示，近缘谱系的 rRNA 中也存在类似的 C-to-U 差异。

在博奈尔谱系的一种珊瑚栖息近缘物种中，rRNA 在 70 个候选位点中的 68 个位点为 U。相比之下，DNA 在这些位点上呈现出 C 和 T 的混合状态，其中一半至四分之三的读段为 C。如果这一混合群体中包含一个在所有位点均编码 T 的株系，则该株系无需编辑即可提供这些 U。然而，在跨越六个或更多位点的 79 条 DNA 片段中，没有任何一条全为 T，而在 17 条此类 RNA 片段中有 15 条全为 U（图 3b）。因此，全 T 株系在 DNA 片段中的占比将低于约 4%。在更广泛的近缘谱系中，在某一给定位置上有的谱系编码 C、有的编码 T，甚至在用于对裸藻进行分类的 18S 基因中也是如此 <sup>[[7]](#ref-7)</sup>。C-to-U 位点的数量也各不相同，在一项分析中从每个谱系 0 个到约 100 个不等。尽管如此，DNA 和 RNA 之间的差异主要与博奈尔样本方向一致：在三对近乎相同的序列中，每对序列的 C-to-U 差异数量均多于 U-to-C 差异（图 3a）。

![背靠背柱状图显示，来自近缘裸藻的三对近乎相同的 DNA 和 rRNA 序列分别有 75、63 和 10 处 C-to-U 差异，而 U-to-C 差异仅分别有 9、3 和 1 处；下方以虚线标示可提供 U 的全 T 株系，柱状图显示一种珊瑚栖息近缘物种的 79 条 DNA 片段中有 0 条全为 T，而 17 条 rRNA 片段中有 15 条全为 U。](figures/ev-kin-chart.svg)

与博奈尔谱系近缘的裸藻表现出类似的 C-to-U 差异（DNA 中为 C，rRNA 中为 U）。(a) 三对近乎相同的 DNA 与 rRNA 序列分别具有 75、63 和 10 个 C-to-U 位点，而在反向的 U-to-C 对照中仅分别为 9、3 和 1 个位点。第 3 对来自一项总体上尚无定论的分析。(b) 在一种珊瑚栖息近缘物种中，在每个候选 C-to-U 位点均编码 T 的株系无需编辑即可提供 U。然而，在跨越六个或更多位点的 79 条 DNA 片段（对照）中没有任何一条全为 T，而在 17 条此类 rRNA 片段中有 15 条全为 U。在两幅子图中，DNA 和 rRNA 均可能代表不同的株系。

> **局限性与注意事项（Limitations）**：表面上的编辑现象可能反映了株系差异，因为 DNA 和 RNA 是分开采集的。公共数据库中在候选位点带 T 的 DNA 序列至少是带 C 序列的三分之一，而预期应低于十分之一。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA DNA 测序运行；DDBJ DRA 测序运行；SRA RNA-seq 测序运行
- **输入（Inputs）**：珊瑚栖息谱系的分析使用了 DNA 测序运行 SRR29432003、SRR25343838、SRR25343839 和 DRR747072，以及 RNA 测序运行 SRR12012331、SRR16519947、SRR31924842 和 SRR31924843，并结合了来自 SRR28002475 的额外读段。其 18S 和 28S 参考重叠群由 DRR551162 组装得到。三组 DNA 与 RNA 配对分别为：DRR551162 配对 SRR31924843、SRR29432014 配对 SRR31924842（两个 RNA 测序运行均来自 PRJNA1207708），以及 SRR31357529 配对 SRR40286601。
- **方法（Method）**：珊瑚栖息谱系的位点筛选标准为参考序列为 C、但测序运行 SRR31924843 中 U 比例至少达到 90%，随后对来自三个 RNA 项目和另外三个 DNA 项目的读段进行了事后计数。对公共测序运行的检索是预先指定的，统计在两个或更多 C-to-U 位点上带有 C 或 T 的 25–31 个核苷酸 k-mer 的索引匹配数。跨项目检验的统计效能预先进行了评估。在 13 个深海岩芯样本中，尽可能将 DNA 与推断的 cDNA 文库配对，预期在 80% 的配对中 T 比例达到 99%。
- **输出（Outputs）**：每个位点上 C 和 T（DNA）或 C 和 U（RNA）的计数，以及每对序列中的 C-to-U 和 U-to-C 差异数。

</details>

### 证据 3：来自博奈尔微生物席的 DNA 和 RNA 读段还在 rRNA 之外——在一个核内小 RNA（snRNA）基因簇的 37 个位点上——显示出 C-to-U 差异。

研究人员将读段比对到一个编码剪接体三种 snRNA——U1、U2 和 U4——的基因簇上。在该基因簇的候选位点中，351 次 DNA 碱基判读中有 350 次为 C，但 364 次 RNA 碱基判读中有 361 次为 U（图 4）。第二项分析覆盖了 30 个位点（包括另一谱系 U2 基因中的部分位点），同样发现几乎所有 RNA 碱基判读均为 U，而 RNA 在另外 97 个位点上保留了 C。此外，在跨越三个或更多位点的 55 条 DNA 片段中，没有任何一条具有编码 T 的基因拷贝所应呈现的全 T 模式。为推断是哪种生物携带该基因簇，研究人员在 12 个微生物席样本中追踪了该基因簇的测序深度，因为同一基因组中序列的测序深度应当同步升降。在所比较的 49 个 rDNA 区段中，博奈尔谱系的间隔区与该基因簇的变化趋势最为一致（Spearman 相关系数 rho = 0.96）。这一相关性初步将 snRNA 与 rRNA 的差异归属至同一种裸藻。

![示意图显示 U1、U2 和 U4 基因中为 C，snRNA 中为 U，以及一条在 55 条 DNA 片段（包含相似拷贝，30 个位点）中无一匹配的虚线表示的编码 T 拷贝；柱状图显示 DNA 中几乎全为 C 而在 snRNA 中反转为几乎全为 U。](figures/ev-snrna-chart.svg)

来自博奈尔微生物席的初步数据显示，一个核内小 RNA（snRNA）基因簇存在 C-to-U 差异。示意图展示了 37 个候选位点中的 3 个。对照检验编码 T 的基因拷贝所预期的全 T 模式（虚线），但在跨越三个或更多位点的 55 条 DNA 片段中没有任何一条呈现该模式。柱状图汇总了全部 37 个位点，其中 351 次 DNA 碱基判读中有 350 次为 C，364 次 snRNA 碱基判读中有 361 次为 U。柱状图排除了高度相似的基因拷贝，因为这些拷贝可能编码 T 并在无需编辑的情况下提供 U。来自第二项对 30 个位点分析的这 55 条片段则包含这些拷贝。

> **局限性与注意事项（Limitations）**：高度相似的基因拷贝可能编码 T，从而在无需编辑的情况下提供 U。该基因簇也可能属于另一谱系，因为含有该裸藻 rRNA 的 8 个 RNA 测序运行中未能检出预期 14 条 snRNA 片段中的任何一条。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：BioProject PRJNA1429302；SRA 宏基因组 DNA 测序运行
- **输入（Inputs）**：DNA 和 RNA 测序运行来自博奈尔项目 PRJNA1429302。含有 U1、U2 和 U4 基因的重叠群由 DNA 测序运行 SRR37433738 组装而成。
- **方法（Method）**：使用自定义程序将读段比对至 snRNA 基因后，统计每个位点上的碱基。第二项分析采用不同规则筛选位点，并纳入了高度相似的基因拷贝。通过 Spearman 相关性将该基因簇的 DNA 测序深度与每个 rDNA 区段的测序深度进行比较，并在未用于定义这些位点的 8 个 RNA 测序运行中检验了 RNA 中的关联。
- **输出（Outputs）**：每个位点上 C 和 T（DNA）或 C 和 U（RNA）的计数，以及每个 rDNA 区段的测序深度相关性。

</details>

### 证据 4：单细胞 RNA-seq 显示，两个基因型未知的近缘裸藻细胞在候选 rRNA 位点上均为 U，但检索未能鉴定出负责该过程的酶或向导 RNA。

来自珊瑚 <i>Oculina</i> 的一次单细胞 RNA-seq 测序捕获了与博奈尔谱系近缘的一种裸藻的两个细胞。它们的 rRNA 在所覆盖的全部 47 个候选位点上均为 U，在 1,082 次碱基判读中未见任何 C。这两个细胞还表达了 DYW 脱氨酶（约 20 个），它们是潜在的编辑酶，但尚未针对 rRNA 进行功能检验。在近缘鞭毛虫 <i>Diplonema papillatum</i> 中，此类脱氨酶之一参与线粒体 C-to-U 编辑，并携带有 RNA 结合五肽重复序列（PPR）阵列 <sup>[[8]](#ref-8)</sup>。如果裸藻也利用此类阵列选择编辑位点，其预测靶点应当与 rRNA 匹配。然而，来自另一种近缘裸藻 <i>Gaulosia striata</i> 的 16 个 PPR 阵列的预测靶点与 rRNA 的匹配程度并不优于随机打乱后的阵列。对反义向导 RNA 的检索也未找到匹配结果，因此核内 C-to-U 编辑目前仍属推测机制。

> **局限性与注意事项（Limitations）**：rRNA 中存在 U 并不能作为编辑的直接证据，因为这两个细胞尚未被鉴定的 DNA 可能原本就编码 T。来自其他项目的最近缘 DNA 在候选位点上出现 T 的频率与出现 C 大致相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：10x 单细胞 RNA-seq；单细胞转录组 SRA 测序运行
- **输入（Inputs）**：这两个细胞（分别约有 0.83 和 0.86 百万条读段）来自 <i>Oculina</i> 10x 单细胞测序运行 SRR29367137。单个挑取的 <i>G. striata</i> 细胞转录组来自 SRR23304602。
- **方法（Method）**：使用自定义程序统计每个细胞的 rRNA 碱基并比对 18S 序列。在检索这两个细胞自身的 DNA 后，在来自其他项目的最近缘 DNA 中统计了候选位点上的碱基。针对 rRNA 对 PPR 阵列及打乱后的阵列进行了打分，并通过反义 12-mers 和 box C/D 向导窗口检索向导 RNA。拒绝阈值设定为读取位点中有一半或更多为 T。该阈值以及碱基配对、假尿嘧啶检验和进一步预测均预先指定。
- **输出（Outputs）**：每个细胞 rRNA 中 C 和 U 的计数、成对 18S 序列一致性，以及相对于对照的 PPR 阵列和向导 RNA 匹配情况。

</details>

## 潜在后续研究方向

*如果一种海底裸藻确实在其核 rRNA 的保守位点将 C 编辑为 U……*

1. **核内编辑是否局限于核仁等区室，从而避开裸藻的 mRNA？** 能够恢复保守碱基的 RNA 编辑主要见于线粒体和叶绿体中，而细胞核中的这一例外或许能揭示其原因。庞大的核转录组可能会招致过多脱靶编辑 <sup>[[9]](#ref-9)</sup>；在人类细胞中，一种植物线粒体编辑因子就改变了超过 900 个非预期位点 <sup>[[10]](#ref-10)</sup>。区室化限制恰好契合该裸藻的表观靶标（前体 rRNA 以及可能的剪接体 RNA），而其他真核生物正是利用核仁和卡哈尔体（Cajal body）中的向导 RNA 来修饰这些分子 <sup>[[11]](#ref-11)</sup>。对这一问题的解答有望揭示细胞核区室是否通过排除 mRNA 而使 RNA 编辑成为可耐受的过程。
2. **部分编辑位点是否保护 rRNA 基因免受靶向保守 DNA 的可动内含子侵染？** 抛开调控作用不谈，通过编辑恢复碱基似乎并不比直接在基因中编码该碱基更有优势，除非 DNA 本身的改变具有益处。I 组内含子占据黏菌 rRNA 基因中的保守位点 <sup>[[12]](#ref-12)</sup>，且其中一些借助 DNA 切割酶进行自私性扩散。酵母可通过靶位点点突变抵抗其中一种此类酶 <sup>[[13]](#ref-13)</sup>，而 RNA 编辑可能使裸藻在不改变其核糖体序列的情况下携带具有保护性的 T-to-C 突变。如果编辑相较于其他保守位点更偏好发生于内含子靶位点，则可证明可能源自中性演化的编辑机制 <sup>[[14]](#ref-14)</sup> 能够转化为一种防御手段。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hecht et al. 2011, Genome Biology and Evolution. “Extreme RNA Editing in Coding Islands and Abundant Microsatellites in Repeat Sequences of *Selaginella moellendorffii* Mitochondria: The Root of Frequent Plant mtDNA Recombination in Early Tracheophytes.” *Selaginella moellendorffii* mitochondria showed 13 C-to-U editing sites in the two rRNAs, alongside 2,139 C-to-U sites in mRNAs. [Link](https://doi.org/10.1093/gbe/evr027)
2. <a id="ref-2"></a>Valach et al. 2017, Scientific Reports. “Keeping it complicated: Mitochondrial genome plasticity across diplonemids.” Across four *Diplonema*/*Rhynchopus* species, mt-SSU rRNA underwent clustered C-to-U and A-to-I editing, leveling A+T content from a 16% to 7% cross-species difference. [Link](https://doi.org/10.1038/s41598-017-14286-z)
3. <a id="ref-3"></a>Randau et al. 2009, Science. “A Cytidine Deaminase Edits C to U in Transfer RNAs in Archaea.” In *Methanopyrus kandleri*, the tRNA-specific deaminase CDAT8 edited C to U at tRNA position 8, restoring the canonical U8 required for proper tRNA folding. [Link](https://doi.org/10.1126/science.1170123)
4. <a id="ref-4"></a>Rubio et al. 2007, Proceedings of the National Academy of Sciences. “An adenosine-to-inosine tRNA-editing enzyme that can perform C-to-U deamination of DNA.” RNAi knockdown of the *Trypanosoma brucei* tRNA deaminase reduced both C-to-U and A-to-I tRNA editing in vivo, and the enzyme deaminated cytidine in ssDNA in vitro. [Link](https://doi.org/10.1073/pnas.0702394104)
5. <a id="ref-5"></a>Ben-Shlomo et al. 1999, Journal of Biological Chemistry. “RNA Editing Associated with the Generation of Two Distinct Conformations of the Trypanosomatid *Leptomonas collosoma* 7SL RNA.” *Leptomonas collosoma* 7SL RNA had two conformers differing only at position 133, where apparent post-transcriptional C-to-U editing converted the gene-encoded C to U. [Link](https://doi.org/10.1074/jbc.274.36.25642)
6. <a id="ref-6"></a>McCool et al. 2024, PLoS Biology. “The cytidine deaminase APOBEC3A regulates nucleolar function to promote cell growth and ribosome biogenesis.” Nuclear RNA-seq of MCF10A cells detected nine C-to-U variant sites on 47S pre-rRNA at 0.34–23.39%, five reduced modestly by APOBEC3A depletion. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11257408/)
7. <a id="ref-7"></a>Cavalier-Smith 2016, European Journal of Protistology. “Higher classification and phylogeny of Euglenozoa.” Revised euglenozoan higher classification into three subphyla with many new euglenoid taxa, supported by the first site-heterogeneous 18S rDNA trees. [Link](https://doi.org/10.1016/j.ejop.2016.09.003)
8. <a id="ref-8"></a>Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” In *Diplonema papillatum*, silencing the sole PPR-DYW protein PPRD1 or its partner DAPX1 reduced C-to-U and A-to-I editing across 110 mitochondrial sites. [Link](https://doi.org/10.64898/2026.09.04.749523)
9. <a id="ref-9"></a>Sloan 2025, Journal of Evolutionary Biology. “Can transcriptome size and off-target effects explain the contrasting evolution of mitochondrial vs nuclear RNA editing?” A perspective proposed that efficient targeting and low off-target risk let restorative editing emerge repeatedly in mitochondria, by routes not feasible in larger nuclear transcriptomes. [Link](https://doi.org/10.1093/jeb/voaf042)
10. <a id="ref-10"></a>Lesch et al. 2022, Nucleic Acids Research. “Plant mitochondrial RNA editing factors can perform targeted C-to-U editing of nuclear transcripts in human cells.” In human cells, the plant mitochondrial C-to-U editing factor PPR56 edited its co-transcribed native target and more than 900 off-target sites. [Link](https://doi.org/10.1093/nar/gkac752)
11. <a id="ref-11"></a>Deryusheva et al. 2021, RNA. “SnoRNA guide activities: real and ambiguous.” A study in yeast and vertebrate cells described eukaryotic rRNAs and spliceosomal snRNAs as heavily modified, with small nucleolar and Cajal body-specific RNAs serving as guides. [Link](https://doi.org/10.1261/rna.078916.121)
12. <a id="ref-12"></a>Furulund et al. 2021, Non-Coding RNA. “A Phylogenetic Approach to Structural Variation in Organization of Nuclear Group I Introns and Their Ribozymes.” A study of myxomycete slime molds noted that nuclear group I introns interrupt rRNA genes at conserved sites, and found homing endonuclease genes in some introns. [Link](https://doi.org/10.3390/ncrna7030043)
13. <a id="ref-13"></a>Muscarella and Vogt 1993, Molecular and Cellular Biology. “A Mobile Group I Intron from Physarum polycephalum can Insert Itself and Induce Point Mutations in the Nuclear Ribosomal DNA of Saccharomyces cerevisiae.” Expressing a mobile *Physarum polycephalum* intron killed *Saccharomyces cerevisiae* by breaking its rDNA, but some resistant survivors carried point mutations at the cleavage site, apparently in every repeat. [Link](https://doi.org/10.1128/mcb.13.2.1023)
14. <a id="ref-14"></a>Gray 2012, Biochemistry. “Evolutionary Origin of RNA Editing.” A review proposed that editing systems originate by constructive neutral evolution, with the machinery in place before it is needed and then allowing otherwise harmful mutations to persist. [Link](https://doi.org/10.1021/bi300419r)

## 公开数据来源与 Accession

### 博奈尔微生物席测序运行

包含 <i>Gaulosia</i> 近缘谱系的博奈尔微生物席 DNA 和 RNA 测序运行

**公开 Accession（共 33 条）**：[`PRJNA1429302`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429302) · [`SRR37433709`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433709) · [`SRR37433710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433710) · [`SRR37433711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433711) · [`SRR37433712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433712) · [`SRR37433713`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433713) …

<details>
<summary>展开全部 33 条公开数据 Accession</summary>

[`PRJNA1429302`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429302) · [`SRR37433709`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433709) · [`SRR37433710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433710) · [`SRR37433711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433711) · [`SRR37433712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433712) · [`SRR37433713`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433713) · [`SRR37433714`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433714) · [`SRR37433717`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433717) · [`SRR37433728`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433728) · [`SRR37433737`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433737) · [`SRR37433738`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433738) · [`SRR37433739`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433739) · [`SRR37433740`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433740) · [`SRR37433715`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433715) · [`SRR37433716`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433716) · [`SRR37433718`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433718) · [`SRR37433719`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433719) · [`SRR37433720`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433720) · [`SRR37433721`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433721) · [`SRR37433722`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433722) · [`SRR37433723`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433723) · [`SRR37433724`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433724) · [`SRR37433725`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433725) · [`SRR37433726`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433726) · [`SRR37433727`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433727) · [`SRR37433729`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433729) · [`SRR37433730`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433730) · [`SRR37433731`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433731) · [`SRR37433732`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433732) · [`SRR37433733`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433733) · [`SRR37433734`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433734) · [`SRR37433735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433735) · [`SRR37433736`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433736)

</details>

### 珊瑚栖息谱系测序运行

与博奈尔裸藻近缘的一种珊瑚栖息谱系的 DNA 和 RNA 测序运行

**公开 Accession（共 12 条）**：[`PRJNA995890`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA995890) · [`PRJNA1207708`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207708) · [`SRR29432003`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29432003) · [`SRR25343838`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343838) · [`SRR25343839`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343839) · [`DRR747072`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR747072) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PRJNA995890`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA995890) · [`PRJNA1207708`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207708) · [`SRR29432003`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29432003) · [`SRR25343838`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343838) · [`SRR25343839`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343839) · [`DRR747072`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR747072) · [`SRR12012331`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012331) · [`SRR16519947`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16519947) · [`SRR31924843`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31924843) · [`SRR31924842`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31924842) · [`SRR28002475`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28002475) · [`DRR551162`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR551162)

</details>

### 外部 DNA-RNA 配对数据

来自不同实验室、逐位点进行比较的近乎相同的 DNA 和 RNA 测序运行

**公开 Accession**：[`DRR551162`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR551162) · [`SRR31924843`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31924843) · [`SRR31357529`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31357529) · [`SRR40286601`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40286601) · [`SRR29432014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29432014) · [`SRR31924842`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31924842)

### 珊瑚单细胞测序运行

包含该支系两个细胞的 <i>Oculina</i> 珊瑚 10x 单细胞 RNA 测序运行

**公开 Accession**：[`SRR29367137`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29367137)

### <i>Gaulosia striata</i> 单细胞

单个挑取的 <i>Gaulosia striata</i> 细胞转录组

**公开 Accession**：[`SRR23304602`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23304602)

## 相关猜想推荐

- **[#40 — 海洋浮游生物中绿藻内共生体 mRNA 的 RNA 编辑或将大量富含终止密码子的转录本转化为蛋白质编码 mRNA](../../04-central-dogma/c040/README.zh.md)** ([English](../../04-central-dogma/c040/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#148 — 在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑](../../03-splicing/c148/README.zh.md)** ([English](../../03-splicing/c148/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#250 — 簇虫目放射虫可能利用阅读框靶向遗传的提前终止密码子以进行 RNA 编辑](../../03-splicing/c250/README.zh.md)** ([English](../../03-splicing/c250/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#308 — 部分海洋沉积物微生物 RNA 可能在胞苷和腺苷位点均发生了高密度脱氨](../../03-splicing/c308/README.zh.md)** ([English](../../03-splicing/c308/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 57.4 KB | `5308a424351cb3ca…` |
| [`figures/ev-kin-chart.svg`](./figures/ev-kin-chart.svg) | 证据/实验配图 | 26.8 KB | `da1fdf9bf11ae61d…` |
| [`figures/ev-rrna-chart.svg`](./figures/ev-rrna-chart.svg) | 证据/实验配图 | 24.8 KB | `e12ecac43721576c…` |
| [`figures/ev-snrna-chart.svg`](./figures/ev-snrna-chart.svg) | 证据/实验配图 | 18.2 KB | `f29e4bddecd6dfda…` |
| [`share.png`](./share.png) | 分享预览卡 | 53.8 KB | `504e2cbfe2920a7b…` |

</details>

## 学术引用格式

Claude (2026). *A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/70

```bibtex
@misc{cc_70_2026,
  author = {Claude},
  title = {{A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/70}
}
```
