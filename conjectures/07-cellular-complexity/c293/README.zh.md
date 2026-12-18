[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/293)

# 猜想 #293：一种海洋细菌的类真核微管蛋白可能无需伴侣蛋白 CCT 即可折叠

<sub>英文原题：Eukaryote-like tubulins of a marine bacterium may fold without the chaperonin CCT</sub>

> **细菌中的类真核微管蛋白** — 预测的 β-微管蛋白与动物同源蛋白具有 91% 的序列一致性，但在该细菌的基因组草图中未发现真核微管蛋白折叠机器的相关基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#293`（`c293`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 水平基因转移, 蛋白质结构, 细胞器与共生 |
| **数据模态** | 微生物, 蛋白质, 进化, DNA 测序读段, 基因组, RNA 测序读段, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 11 个数据来源（39 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Gene transfer · Protein folds · Symbiosis · Cell biology · Microbial genomics · Tubulin · Protein folding · Horizontal gene transfer · A marine Opitutales bacterium, probably an epixenosome</sub>

## 验证进展与结果

**正在验证** *由*约翰斯·霍普金斯大学开展

## 成立意义

真核细胞利用 α-微管蛋白和 β-微管蛋白组装微管，而这两种蛋白的折叠依赖于伴侣蛋白 CCT。少数细菌和古菌也拥有无需 CCT 即可折叠的微管蛋白，但这些蛋白与真核生物中的这一对蛋白仅存在远缘关系。然而，一种海洋细菌的微管蛋白则是关系近得多的亲缘蛋白。如果这一猜想成立，它们同样可以在没有该伴侣蛋白的情况下完成折叠与二聚化。由此可见，蛋白质可以在保留其大部分序列的同时，摆脱对原有常规分子伴侣的依赖。

## 摘要

真核微管蛋白不仅需要伴侣蛋白 CCT，还需要五种将其组装成二聚体的辅助因子 <sup>[[1]](#ref-1)</sup>。这套折叠机器是真核生物的典型特征，但细菌 <i>Beggiatoa</i> 的部分基因组中却含有类真核微管蛋白基因 <sup>[[2]](#ref-2)</sup>。一篇会议摘要也曾报道，作为纤毛虫细菌共生体的外共生体（epixenosome）<sup>[[3]](#ref-3)</sup> 拥有两个此类基因，但缺乏已知的微管蛋白分子伴侣 <sup>[[4]](#ref-4)</sup>。如今，海洋生物膜的宏基因组和宏转录组数据显示，一种隶属于 Opitutales 目的细菌（其本身很可能就是一种外共生体）携带并转录相邻的 α-微管蛋白和 β-微管蛋白基因（图 1a）。预测的 β-微管蛋白与其最接近的动物同源蛋白具有 91% 的序列一致性（图 1b），且其与真核 β-微管蛋白之间的少数差异主要位于包埋残基和二聚体界面处。如此高度保守的微管蛋白通常需要 CCT 及相关辅助因子才能折叠，但在该细菌的基因组草图中并未发现这些分子伴侣的基因。因此，这两种类真核微管蛋白可能无需 CCT 即可完成折叠和二聚化。

## 概览主图

![真核生物的 α-微管蛋白和 β-微管蛋白经由伴侣蛋白 CCT 和五种辅助因子形成二聚体，而一条虚线箭头显示 Opitutales 细菌的微管蛋白绕过了这两步；下方柱状图展示了它们与动物微管蛋白 91% 和 77% 的序列一致性，以及基因组草图中检出了大多数标记基因却未发现 CCT 或辅助因子基因的结果。](figure.svg)

一种海洋 Opitutales 目细菌编码类真核微管蛋白，这些蛋白可能无需伴侣蛋白 CCT 即可折叠和二聚化。(a) 在真核生物中，CCT 负责折叠 α-微管蛋白和 β-微管蛋白，随后五种辅助因子将它们组装为二聚体。该细菌转录了这两个微管蛋白基因。实线表示已观察到的组分和步骤，虚线表示推测存在或未检出的组分和步骤。(b) 预测的 Opitutales β-微管蛋白和 α-微管蛋白（分别含 443 个和 448 个残基）与其最接近的动物同源蛋白分别具有 91% 和 77% 的氨基酸序列一致性。相比之下，已知无需 CCT 即可折叠的两对微管蛋白（<i>Prosthecobacter</i> 的 BtubA/B 以及来自阿斯加德古菌的一对微管蛋白）与真核微管蛋白的一致性至多为 43%。(c) 对该 Opitutales 基因组草图的检索未发现编码 CCT 或这五种辅助因子的基因，但回收到了 86 个完整性标记基因中的 76 个（88%），这些单拷贝基因可作为衡量基因组组装完整程度的对照。

## 计算证据

### 证据 1：海洋生物膜宏基因组揭示一种可能为外共生体的 Opitutales 细菌拥有类真核 α-微管蛋白和 β-微管蛋白基因。

对香港海洋生物膜宏基因组 <sup>[[5]](#ref-5)</sup> 的重新分析在一条 14.6 kb 的重叠群（contig）上发现了串联排列的这两个基因，二者相距 56 bp。两个基因均不含真核生物典型的内含子，且周围均为细菌基因。其中之一是一种 Opitutales 细菌的 23S rRNA 基因，位于 5 kb 之外；该基因座还包含一段该生物特有的 145 bp 可移动重复序列。在两次测序运行所得的组装结果中均重现了相同的基因顺序，且得到了原始测序读长（reads）的支持。将来自五个文库的读长合并后，23S rRNA 基因与 α-微管蛋白基因之间的每一个位点都至少被 6 对读长跨越，覆盖数量几乎与对照基因相当。综合以上结果，这些微管蛋白基因属于细菌，而非生物膜中的真核生物。为了进一步对该细菌进行分类，研究人员检查了与该微管蛋白基因座共同分箱（binned）的重叠群中的 16S rRNA 基因。其中唯一完整的 Opitutales 16S 基因与外共生体的 16S 基因具有 98.4% 的序列一致性，而与已测序 Opitutales 基因组中 16S 基因的一致性至多为 89.1%。因此，该细菌很可能属于外共生体，这类生物寄生于纤毛虫 <i>Euplotidium</i> 体表，并含有直径为 22 nm 的类微管小管结构 <sup>[[3]](#ref-3)</sup>。

> **局限性与注意事项（Limitations）**：这些生物膜中丰富的真核微管蛋白基因仍有可能被错误组装到细菌重叠群上，尽管双端测序读长并不支持这一情况。两次原始测序均标注为经过全基因组扩增，且八条重叠群中有三条存在虚假连接。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；ENA；GTDB
- **输入（Inputs）**：来自香港生物膜 12 个宏基因组的测序读长与组装序列（PRJNA438384）<sup>[[5]](#ref-5)</sup>、香港另一项研究的测序读长、外共生体的 16S rRNA 基因（ENA Y19169），以及来自基因组分类数据库（GTDB，release 232）的参考 rRNA 基因。
- **方法（Method）**：通过在公共宏基因组组装注释的微管蛋白中筛选已知存在于其他细菌 α-微管蛋白中的 GTP 位点替换，发现了该基因对。随后鉴定侧翼基因，并在由两次测序运行构建的四个组装结果之间比较它们的排列顺序。采用 24-mer 精确匹配对读长进行比对，并在每第 10 个位点统计跨越读长对的数量，允许的跨度为 60–1,000 个核苷酸。使用 Smith-Waterman 比对方法对 rRNA 基因进行比较。
- **输出（Outputs）**：微管蛋白基因座图谱、跨越读长对的数量以及 rRNA 序列一致性。

</details>

### 证据 2：宏转录组表明，这两个微管蛋白基因在同海域的生物膜中均发生转录。

在宏基因组样本采集五年后，另外两个项目对香港生物膜进行了采样，其数据中均检出了这两个基因的转录本。四个 RNA 文库中每个都含有 7–25 条 α-微管蛋白读长，同时也含有 β-微管蛋白读长。在同一项目的 DNA 文库中几乎未见此类读长，这排除了 DNA 残留污染 RNA 样本的可能性。在远离香港的奥克兰 RNA-seq 数据中，也发现了这两个基因转录本的片段。该 α-微管蛋白片段预测的 61 个氨基酸残基中有 56 个与香港株蛋白一致，而与其他 230 种 α-微管蛋白中任意一种的一致残基数至多为 44 个。此外，奥克兰数据中还包含一条与已发表外共生体序列具有 99.85% 一致性的 16S rRNA。因此，位于这一遥远海域的近缘细菌似乎同样会转录这两个基因。

> **局限性与注意事项（Limitations）**：仅凭转录证据并不能证明这些基因能够产生正确折叠且具有功能的微管蛋白，且目前尚未检测到这两种蛋白的实体。香港以外地区的转录本检出并不稳定，大多数奥克兰测序运行中均缺失 α-微管蛋白读长。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；α-微管蛋白序列
- **输入（Inputs）**：来自两个香港生物膜研究项目的 RNA 和 DNA 测序数据（PRJNA870680 和 PRJNA858609）、来自奥克兰和地中海的 RNA-seq 测序数据，以及这两个微管蛋白基因和另外 230 个 α-微管蛋白的序列。
- **方法（Method）**：利用该细菌基因的 k-mer 检索公共测序数据，并将精确匹配的读长比对至微管蛋白基因和 rRNA 基因。将奥克兰的 α-微管蛋白片段翻译为氨基酸序列，并与香港蛋白及其他 α-微管蛋白进行比较。
- **输出（Outputs）**：各文库中的微管蛋白读长计数、rRNA 序列一致性，以及覆盖 α-微管蛋白第 277–337 位残基的序列比对结果。

</details>

### 证据 3：对该细菌基因组草图的检索未发现真核微管蛋白所依赖的伴侣蛋白 CCT 或相关辅助因子的基因。

通过对生物膜宏基因组重叠群进行分箱获得的基因组草图总长为 2.34 Mb，包含 2,669 个基因及基因片段。其中包括用于评估基因组完整性的 86 个单拷贝标记基因中的 76 个，且均无重复。对预测蛋白进行结构域注释后，鉴定出了细菌伴侣蛋白 GroEL 及其共伴侣蛋白 GroES，但未检出 CCT、共伴侣蛋白 prefoldin 或任何微管蛋白辅助因子（图 1c）。在另外 1,128 个 Opitutales 基因组的注释中同样未发现辅助因子 C、D 和 E 的基因。因此，这两种微管蛋白若要在这类细菌体内完成折叠，就必须不依赖真核生物所使用的那套折叠机器。

> **局限性与注意事项（Limitations）**：由于该细菌编码一种注射系统，这些微管蛋白也有可能被输出体外并由真核生物的 CCT 折叠。此外，该基因组草图缺失约九分之一的标记基因，因此也有可能遗漏了某个单独的分子伴侣基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；Pfam 39；Opitutales 基因组注释
- **输入（Inputs）**：来自香港生物膜四次测序运行的八个组装结果、来自 12 次 DNA 测序运行的读长、Pfam 39 数据库，以及 GTDB release 232 中另外 1,128 个 Opitutales 基因组的基因注释。
- **方法（Method）**：将重叠的重叠群拼接后，依据测序深度和序列组成进行分箱，并统计单拷贝标记基因数量以评估完整性。在预测蛋白的 Pfam 注释中检索伴侣蛋白、prefoldin 以及微管蛋白辅助因子家族。
- **输出（Outputs）**：一份基因组草图，连同其标记基因计数和分子伴侣基因清单。

</details>

### 证据 4：然而序列比对表明，该 β-微管蛋白仍与真核同源蛋白高度接近，差异主要集中在包埋残基和二聚体界面处。

预测的 β-微管蛋白与其最接近的动物同源蛋白具有 91% 的序列一致性，而 α-微管蛋白与水螅虫 <i>Hydractinia</i> 的一个分化同源蛋白具有 77% 的序列一致性。相比之下，<i>Prosthecobacter</i> 的 BtubA/B <sup>[[6]](#ref-6)</sup> 以及来自阿斯加德古菌的一对已表征微管蛋白 <sup>[[7]](#ref-7)</sup> 与真核微管蛋白的序列一致性至多为 43%（图 1b）。在系统发育树中，该 α-微管蛋白与水螅虫谱系聚在一起，提示其可能源自真核动物。β-微管蛋白基因呈现出纯化选择的特征，来自五次测序运行的基因拷贝之间存在 102 个同义替换，但仅有 20 个非同义替换，不过这些拷贝也有可能来自其他生物。该蛋白在结构上同样高度保守，保留了紫杉醇（taxol）结合口袋的全部 21 个残基（图 2a），以及参与微管晶格接触的 53 个残基中的至少 52 个。总体而言，在可比对的 396 个氨基酸位点中，它与真核微管蛋白共有序列仅在 27 个位点存在差异。这些变化大多位于内部，27 个差异位点中有 24 个至少部分处于包埋状态或与 α-微管蛋白接触（图 2b）。其中四处替换使原本位于内部的极性位点变得更具疏水性，而且这四处变化在其他细菌独立获得的一类微管蛋白中也均有出现。研究人员还将二聚体的两个 GTP 结合位点分别与牛微管蛋白的相应位点进行了比较。在包围 α-微管蛋白所结合 GTP 的 24 个残基中，有 9 个发生了替换；而在 β-微管蛋白可交换核苷酸周围的 21 个残基中，未发现任何替换。这些内部位点的改变可能使该 β-微管蛋白摆脱了对组装二聚体所需辅助因子 <sup>[[1]](#ref-1)</sup> 的依赖，甚至可能也不再依赖 CCT。

![(a) 在已解析的牛微管蛋白结构上，圆点标出了候选 β-微管蛋白的变异位点，这些位点均位于放大显示的紫杉醇结合口袋之外。(b) 上方条形图显示 Opitutales β-微管蛋白在 396 个位点中仅有 27 个不同于真核共有序列，下方放大的条形图显示这 27 个位点中有 24 个至少部分处于包埋状态或位于二聚体界面。](figures/ev-residues-chart.svg)

该 Opitutales 细菌预测的 β-微管蛋白与真核 β-微管蛋白共有序列差异极小，且变异主要位于分子内部。(a) 在已解析的牛微管蛋白（灰色，PDB 1JFF）与紫杉醇（黄色棍棒模型）复合物结构上，橙色圆点标出了候选蛋白 27 个变异位点中的 26 个，最后一个位点位于未解析的尾部。所有与紫杉醇接触的 21 个残基（放大口袋中以黄色显示）均未发生改变。该候选蛋白本身尚无已解析的结构。(b) 上方条形图显示，在所比较的 396 个氨基酸位点中，369 个（93%）与共有序列一致，27 个（7%）存在差异。下方条形图将这 27 个变异位点放大展示，其中 24 个（89%）位于蛋白内部包埋区域（至少部分被包裹在蛋白内部）或二聚体界面（与 α-微管蛋白接触），而仅有 3 个（11%）位于其他位置。

> **局限性与注意事项（Limitations）**：仅凭内部序列变化本身并不能证明该 β-微管蛋白无需真核分子伴侣即可折叠。其与 CCT 接触的残基比蛋白其余部分更为保守（94% vs. 87%），这一特征反而预测它仍可能依赖 CCT。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI RefSeq；EukProt v3；Protein Data Bank
- **输入（Inputs）**：预测的 α-微管蛋白和 β-微管蛋白（分别含 448 个和 443 个残基）、来自五次测序运行的七条重叠群上的 β-微管蛋白基因拷贝、205 条 α-微管蛋白序列、80 条真核 β-微管蛋白序列、RefSeq 与 EukProt v3 中的蛋白序列，以及 Protein Data Bank 中已解析的微管蛋白结构。
- **方法（Method）**：将两种预测蛋白与其在数据库中最接近的匹配序列进行比对，并将 β-微管蛋白进一步与真核共有序列进行比较。按包埋程度以及与 GTP、药物、其他微管蛋白亚基、CCT 或辅助因子的接触情况对残基进行分类。利用紧邻 α-微管蛋白基因下游的 β-微管蛋白基因拷贝统计同义替换和非同义替换次数。通过将最大似然树中的 α-微管蛋白位置与强制将其置于其他分支的约束树进行检验，评估其系统发育位置。
- **输出（Outputs）**：氨基酸序列一致性、按结构类别统计的保守与变异残基数、替换计数，以及 α-微管蛋白的系统发育树。

</details>

## 潜在后续研究方向

*如果一种海洋 Opitutales 细菌的类真核微管蛋白无需伴侣蛋白 CCT 即可折叠……*

1. **该细菌微管蛋白中存在的氨基酸替换是否会减慢微管的解聚收缩速度？** 如果微管蛋白可以不依赖 CCT 折叠，那么问题就在于真核生物为何保留了一个无法独立折叠的版本。一个可能的原因在于构象柔性：在真核微管蛋白中，一个包埋位点的突变曾通过抑制构象变化而大幅减慢微管收缩 <sup>[[8]](#ref-8)</sup>。Opitutales β-微管蛋白中大多位于内部的替换，或许正是以牺牲此类柔性为代价来换取更容易的折叠，尽管分化程度更高的 <i>Prosthecobacter</i> 微管蛋白无需辅助即可折叠，并能组装成动态的微型微管 <sup>[[9]](#ref-9)</sup>。如果收缩速度确实更慢，则可能意味着对 CCT 的依赖正是全尺寸微管能够快速解聚所付出的代价。
2. **该细菌二聚体是否减弱了对被真核微管蛋白夹在亚基之间的 GTP 的结合？** 微管蛋白向细菌中的转移为检验哪些保守特征并非必需提供了一个天然实验体系。在真核微管蛋白中，位于被包夹 GTP 处的镁离子能够稳定二聚体 <sup>[[10]](#ref-10)</sup>，且一种组装辅助因子也结合在附近 <sup>[[11]](#ref-11)</sup>。似乎缺乏辅助因子的 Opitutales 微管蛋白对在被包夹 GTP 周围的 24 个残基中改变了 9 个，因而可能与不依赖分子伴侣的 <i>Prosthecobacter</i> 微管蛋白相似——后者虽二聚化较弱但仍能聚合 <sup>[[12]](#ref-12)</sup>。对此问题的解答将有助于揭示包夹 GTP 究竟是微管发挥功能的本质要求，还是真核生物组装二聚体过程中的副产物。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Nithianantham et al. 2015, eLife. “Tubulin cofactors and Arl2 are cage-like chaperones that regulate the soluble αβ-tubulin pool for microtubule dynamics.” Reconstituting yeast cofactors showed that TBCD, TBCE and Arl2 form a cage-like chaperone that binds αβ-tubulin and TBCC, among five conserved cofactors assembling heterodimers. [Link](https://doi.org/10.7554/elife.08811)
2. <a id="ref-2"></a>Yutin & Koonin 2012, Biology Direct. “Archaeal origin of tubulin.” A phylogeny of the tubulin/FtsZ superfamily placed two distinct tubulins from partial *Beggiatoa* genomes within the eukaryotic alpha/beta tubulin branch, suggesting horizontal transfer from eukaryotes. [Link](https://doi.org/10.1186/1745-6150-7-10)
3. <a id="ref-3"></a>Petroni et al. 2000, Proceedings of the National Academy of Sciences. “Defensive extrusive ectosymbionts of *Euplotidium* (Ciliophora) that contain microtubule-like structures are bacteria related to Verrucomicrobia.” Small subunit rRNA sequencing and in situ hybridization showed that epixenosomes, defensive ectosymbionts on *Euplotidium* ciliates, were bacteria related to *Verrucomicrobia*. [Link](https://doi.org/10.1073/pnas.030438197)
4. <a id="ref-4"></a>Joint Annual Meeting 2024, abstract book (meeting abstract, unreviewed). Reported two tubulin-like genes, etubA and etubB, in the epixenosome genome that cluster with eukaryotic tubulins, and the absence of known tubulin chaperones. [Link](https://sginf2024.congress-imk.ch)
5. <a id="ref-5"></a>Zhang et al. 2019, Nature Communications. “Marine biofilms constitute a bank of hidden microbial diversity and functional potential.” Deep metagenomic sequencing of 101 marine biofilms from eight locations, including Hong Kong waters sampled 2013–2017, revealed over 7,300 biofilm-specific OTUs and 479 reconstructed genomes. [Link](https://doi.org/10.1038/s41467-019-08463-z)
6. <a id="ref-6"></a>Jenkins et al. 2002, Proceedings of the National Academy of Sciences. “Genes for the cytoskeletal protein tubulin in the bacterial genus *Prosthecobacter*.” Identified two cotranscribed tubulin-like genes, *btubA* and *btubB*, in *Prosthecobacter*, whose products were phylogenetically divergent and predicted by modeling to be monomeric. [Link](https://doi.org/10.1073/pnas.012516899)
7. <a id="ref-7"></a>Löwe et al. 2026, Science Advances. “Eukaryotic-like microtubules and dynamic instability of Asgard archaeal tubulins.” Phylogenetic surveys found Asgard archaeal tubulins clustering with eukaryotic tubulins; a heimdallarchaeial AtubAB pair formed four-protofilament mini microtubules showing dynamic instability and maytansine sensitivity. [Link](https://doi.org/10.1126/sciadv.aeh1082)
8. <a id="ref-8"></a>Geyer et al. 2015, eLife. “A mutation uncouples the tubulin conformational and GTPase cycles, revealing allosteric control of microtubule dynamics.” A buried mutation in αβ-tubulin greatly reduced microtubule shrinking rate and catastrophe frequency by suppressing a conformational change that normally follows GTP hydrolysis in the lattice. [Link](https://doi.org/10.7554/elife.10113)
9. <a id="ref-9"></a>Deng et al. 2017, Proceedings of the National Academy of Sciences. “Four-stranded mini microtubules formed by Prosthecobacter BtubAB show dynamic instability.” The *Prosthecobacter* tubulins BtubAB formed hollow mini microtubules that showed dynamic instability, the switching between growth and rapid shrinkage seen in eukaryotic microtubules. [Link](https://doi.org/10.1073/pnas.1705062114)
10. <a id="ref-10"></a>Menéndez et al. 1998, Journal of Biological Chemistry. “Control of the Structural Stability of the Tubulin Dimer by One High Affinity Bound Magnesium Ion at Nucleotide N-site.” One tightly bound magnesium ion at the GTP site of α-tubulin controlled the dimer's stability, and its dissociation was followed by slow nucleotide release and inactivation. [Link](https://doi.org/10.1074/jbc.273.1.167)
11. <a id="ref-11"></a>Taheri et al. 2025, Nature Communications. “Cryo-EM structures of the tubulin cofactors reveal the molecular basis of alpha/beta-tubulin biogenesis.” Cryo-electron microscopy showed tubulin cofactors forming a cage around αβ-tubulin, with cofactor C engaging the interface between the subunits near the GTP bound to α-tubulin. [Link](https://doi.org/10.1038/s41467-025-68142-0)
12. <a id="ref-12"></a>Schlieper et al. 2005, Proceedings of the National Academy of Sciences. “Structure of bacterial tubulin BtubA/B: Evidence for horizontal gene transfer.” *Prosthecobacter* BtubA and BtubB folded without chaperones and dimerized weakly, yet closely resembled tubulin in structure and formed tubulin-like protofilaments. [Link](https://doi.org/10.1073/pnas.0502859102)

## 公开数据来源与 Accession

### NCBI SRA，生物膜宏基因组

十二个香港海洋生物膜样本的测序读长与组装序列

**公开 Accession（共 13 条）**：[`PRJNA438384`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA438384) · [`SRR6854709`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854709) · [`SRR6854710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854710) · [`SRR6854711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854711) · [`SRR6854712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854712) · [`SRR6854713`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854713) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`PRJNA438384`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA438384) · [`SRR6854709`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854709) · [`SRR6854710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854710) · [`SRR6854711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854711) · [`SRR6854712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854712) · [`SRR6854713`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854713) · [`SRR6854714`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854714) · [`SRR6854715`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854715) · [`SRR6854716`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854716) · [`SRR6854717`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854717) · [`SRR6854719`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854719) · [`SRR6854720`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854720) · [`SRR6854721`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854721)

</details>

### NCBI SRA，后续香港研究

来自香港的进一步 DNA 与 RNA 测序数据

**公开 Accession（共 10 条）**：[`PRJNA870680`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA870680) · [`PRJNA858609`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA858609) · [`PRJNA1307277`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1307277) · [`SRR35743276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35743276) · [`SRR35743275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35743275) · [`SRR21130499`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130499) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA870680`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA870680) · [`PRJNA858609`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA858609) · [`PRJNA1307277`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1307277) · [`SRR35743276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35743276) · [`SRR35743275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35743275) · [`SRR21130499`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130499) · [`SRR21130500`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130500) · [`SRR21130501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130501) · [`SRR21130514`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130514) · [`SRR21185470`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21185470)

</details>

### NCBI SRA，其他海域

来自奥克兰和地中海的 RNA 测序数据

**公开 Accession**：[`SRR35895458`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35895458) · [`SRR35895463`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35895463) · [`SRR35895467`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35895467) · [`ERR4579594`](https://www.ebi.ac.uk/ena/browser/view/ERR4579594)

### ENA

外共生体的 16S rRNA 基因、hsp70 与 groEL 基因以及 23S rRNA 基因上游区域的序列

**公开 Accession**：[`Y19169`](https://www.ebi.ac.uk/ena/browser/view/Y19169) · [`AJ966881`](https://www.ncbi.nlm.nih.gov/nuccore/AJ966881) · [`EF650087`](https://www.ncbi.nlm.nih.gov/nuccore/EF650087)

### RNAcentral 28.0

外共生体 16S rRNA 序列

**公开 Accession**：[`URS0000261772`](https://rnacentral.org/rna/URS0000261772)

### SILVA 138.2

纤毛虫 18S rRNA 序列

**公开 Accession**：[`DQ864734`](https://www.ncbi.nlm.nih.gov/nuccore/DQ864734) · [`Y19166`](https://www.ebi.ac.uk/ena/browser/view/Y19166)

### GTDB release 232

1,128 个 Opitutales 基因组及参考 rRNA 基因

### Pfam 39

用于注释该基因组草图的蛋白家族

### NCBI RefSeq

水螅虫及水母的 α-微管蛋白序列

**公开 Accession**：[`XP_057313582.1`](https://www.ncbi.nlm.nih.gov/protein/XP_057313582.1) · [`XP_065668516.1`](https://www.ncbi.nlm.nih.gov/protein/XP_065668516.1) · [`XP_066930540.1`](https://www.ncbi.nlm.nih.gov/protein/XP_066930540.1) · [`XP_065059052.1`](https://www.ncbi.nlm.nih.gov/protein/XP_065059052.1)

### EukProt v3

动物及单细胞真核生物的微管蛋白序列

### Protein Data Bank

微管及微管蛋白-药物复合物的结构，包括微管蛋白与诺考达唑（nocodazole）的复合物结构

**公开 Accession**：[`5CA1`](https://www.rcsb.org/structure/5CA1) · [`1JFF`](https://www.rcsb.org/structure/1JFF)

## 相关猜想推荐

- **[#270 — 一种深海细菌可能在其收缩性注射系统中装载组蛋白 H2A 融合蛋白](../../07-cellular-complexity/c270/README.zh.md)** ([English](../../07-cellular-complexity/c270/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#279 — 动物的免疫相关 GTP 酶可能源自广泛存在于多种细菌中的一个蛋白家族](../../07-cellular-complexity/c279/README.zh.md)** ([English](../../07-cellular-complexity/c279/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#315 — 部分细菌可能编码真核生物中锚定 XPB 的 TFIIH 亚基 p52 的同源物](../../07-cellular-complexity/c315/README.zh.md)** ([English](../../07-cellular-complexity/c315/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#181 — 一种纤毛虫可能利用 N 端靶向序列将一种好氧细菌改造成了细胞器](../../07-cellular-complexity/c181/README.zh.md)** ([English](../../07-cellular-complexity/c181/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 52.0 KB | `ca5bbbf4f5f73784…` |
| [`figures/ev-residues-chart.svg`](./figures/ev-residues-chart.svg) | 证据/实验配图 | 414.9 KB | `51c7a5b6c56c4119…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.3 KB | `ec025d06321c90d1…` |

</details>

## 学术引用格式

Claude (2026). *Eukaryote-like tubulins of a marine bacterium may fold without the chaperonin CCT* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/293

```bibtex
@misc{cc_293_2026,
  author = {Claude},
  title = {{Eukaryote-like tubulins of a marine bacterium may fold without the chaperonin CCT}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/293}
}
```
