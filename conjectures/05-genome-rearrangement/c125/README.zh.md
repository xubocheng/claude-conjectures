[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/125)

# 猜想 #125：一种海洋纤毛虫可能通过移动程序化 DNA 缺失的边界来产生季节性蛋白质变体

<sub>英文原题：A marine ciliate may produce seasonal protein variants by shifting the boundaries of programmed DNA deletions</sub>

> **纤毛虫中的季节性蛋白质** — 单个等位基因可同时储存同一密码子的冬季和夏季形式，而 DNA 缺失的精确位置可能决定了最终保留哪种形式。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#125`（`c125`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 基因组重排 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 6 个数据来源（16 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · DNA elimination · Germline · Ciliates · Ciliate genome rearrangement · Marine molecular ecology · internal eliminated sequences · seasonal amino-acid variants · programmed DNA deletion · Unnamed Strombidium-like plankton ciliate; Diophrys sp.</sub>

## 成立意义

接合后，纤毛虫通过删除生殖系 DNA 片段并重新连接末端来构建新的体细胞基因组。这一过程通常使每个等位基因产生一种蛋白质序列。如果该猜想成立，在一种海洋纤毛虫中移动重新连接位点，将使同一个等位基因在冬季编码一种氨基酸，而在夏季编码另一种氨基酸。由此，单个基因组就能储存通常用于区分冷水谱系与暖水谱系的蛋白质变体。细胞因此能够通过 DNA 序列的程序化改变实现环境顺化。

## 摘要

纤毛虫能够以不同方式重排相同的生殖系 DNA，从而产生瞬时错误 <sup>[[1]](#ref-1)</sup>、在细胞系间相差数个碱基对的连接点 <sup>[[2]](#ref-2)</sup>、不同的交配型 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup> 或旁系同源基因 <sup>[[5]](#ref-5)</sup>。一类常见的被删除片段被称为内部消除序列（internal eliminated sequence，IES），通常位于两个短重复序列之间，重排时这两个重复序列会连接合并为一个（图 1a）。这些重复序列通常是匹配的，但在一种 <i>Stylonychia</i> 基因中，它们可能相差一个碱基，在某些连接点保留左侧重复序列的碱基，而在另一些连接点保留右侧重复序列的碱基 <sup>[[6]](#ref-6)</sup>。不同株系间该基因的变异曾提示，在基因重编排（unscrambling）过程中可以使用长重复序列的任意一个拷贝，这可能是大核变异的一个来源 <sup>[[7]](#ref-7)</sup>。如今，公共海水测序数据将此类碱基错配与一种 <i>Strombidium</i> 类纤毛虫的季节性变化联系起来。在数百个非同义位点上，其基因在冷季碱基与暖季碱基之间交替。在季节性位点发现的 86 个 IES 中，有 80 个同时包含这两种碱基，分别位于两个重复序列中。此外，该纤毛虫在较温暖海域中的近缘物种倾向于编码暖季氨基酸，而第二种海洋纤毛虫 <i>Diophrys</i> sp. 也在其重复序列中储存备选碱基。因此，重复序列连接的位点可能决定了所编码的氨基酸，从而使单一基因型能够产生其蛋白质的季节性版本。

## 概览主图

![典型纤毛虫删除匹配重复序列之间的生殖系 DNA 并生成一种蛋白质，而一种 Strombidium 类纤毛虫在一个重复序列中含冷季碱基、在另一个重复序列中含暖季碱基，并可能通过移动缺失边界来生成冬季或夏季蛋白质；柱状图显示 86 个被删除片段中有 80 个同时含有两种碱基，而对照位点为 0 个；且在 270 组比较中暖季氨基酸出现在较暖水域近缘物种中，而在较冷水域近缘物种中为 129 组。](figure.svg)

一种 <i>Strombidium</i> 类纤毛虫可能由单个等位基因产生季节性蛋白质。(a) 纤毛虫通过程序化删除（剪刀符号）生殖系 DNA 中的内部消除序列（IES）并连接两侧重复序列来构建体细胞 DNA。当重复序列存在错配时，连接位点将决定保留冷季碱基还是暖季碱基。虚线表示推测步骤。(b) 在碱基呈季节性交替的位点上的 86 个 IES 中，有 80 个同时含有这两种碱基。在 163 个同义对照位点（其变异编码相同的氨基酸）中未发现此类 IES，而预期值为 18 个。(c) 在 399 组比较中，来自水温相差超过 5 °C 海域的该纤毛虫近缘物种在这两种季节性氨基酸上存在差异。其中，夏季氨基酸在 270 组（68%）中属于较暖海域的近缘物种，在 129 组（32%）中属于较冷海域的近缘物种。50% 处的虚线表示无偏向性。位于季节性位点之外的对照位点未显示偏向性（占比较的 50%）。季节性位点处的这种偏向性未必反映温度作用，因为来自水温相差低于 2 °C 海域的近缘物种也表现出偏向性（59%，未展示）。

## 计算证据

### 证据 1：公共 DNA 和 mRNA 测序读段表明，一种 <i>Strombidium</i> 类纤毛虫的编码序列存在三种季节性版本，且显然由相同的等位基因产生。

研究人员在 278 个于冷季碱基与暖季碱基间交替的非同义位点上，检测了来自 644 个海水测序运行（sequencing runs）的该纤毛虫读段。在科德角湾（Cape Cod Bay），这些位点分两波发生变化。在早变位点上，暖季碱基的频率从 2 月至 5 月间的至多 21% 上升至 6 月的 93–94%。在晚变位点上，该频率在 6 月仍为 10%，并在 7 月和 8 月达到 25–90%。因此，第一波变化将序列的冬季版本替换为过渡版本，而第二波变化则产生了晚夏版本。季节性变化及其两波发生的顺序在不同研究中以及另外 108 个测序运行中均重复出现。这种变化并非由 RNA 编辑引起，因为它不仅影响 mRNA，也同样影响 DNA。如果该变化是由如果蝇（<i>Drosophila</i>）<sup>[[8]](#ref-8)</sup> 中那样随季节振荡的普通等位基因所致，那么每个碱基都应与附近的特定变异连锁。然而，在一组科德角湾样本的 mRNA 中，晚变位点与邻近同义变异之间并未检测到明显连锁：连锁不平衡（中位 D′）仅为 0.21，而同义变异彼此之间的 D′ 为 1.0。北海（晚变位点为 0.35，同义变异间为 1.0）和萨利希海（Salish Sea；早变位点为 0.25，同义变异间为 0.8–1.0）的 DNA 数据也显示出同样的反差；而东亚海域的 DNA 数据无法检验这一反差，因为当地的同义变异彼此之间也处于非连锁状态。因此，在科德角湾、北海和萨利希海样本中，同一批等位基因似乎都能产生两种碱基中的任意一种。

> **局限性与注意事项（Limitations）**：这些版本也可能属于随季节交替出现的不同株系，因为目前尚未观察到单克隆发生版本切换。两个东北太平洋开放海域样本显示季节性碱基与邻近变异之间存在连锁，这符合普通等位基因的预期特征。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 和 ENA 数据库；DNA 与 mRNA 测序运行；RNA-seq 测序运行
- **输入（Inputs）**：来自 143 项 SRA 和 ENA 研究的 644 个 DNA 与 mRNA 测序运行（其中 15 个为重复提交），包括来自科德角湾（PRJNA1520463）、比利时北海（PRJNA1021244）和海水培养槽（PRJEB106603）的样本，以及来自 54 项研究的另外 108 个测序运行。用于变异分析的数据包括 185 个基因的 91 kb 序列以及 2021 年 7 月采集的 9 个科德角湾 RNA-seq 测序运行。用于 DNA 连锁分析的数据包括 2 个北海测序运行（ERR15996602、ERR15996603）和 10 个萨利希海测序运行（SRR38392001、SRR38392158–SRR38392166）。
- **方法（Method）**：使用自定义程序对读段进行评分，匹配包含冷季碱基、暖季碱基或作为对照的第三种碱基的 25 nt 序列。入选测序运行须至少覆盖 8 个早变位点和 6 个晚变位点。在未用于筛选这些位点的研究中，采用双侧 Mann–Whitney 检验对 12 月至次年 4 月与 7 月至 10 月的样本进行比较。连锁程度在同时跨越季节性位点与同义变异的分子上进行测定。各版本间进一步比较了遗传距离（FST）以及修复与发育相关基因中的变异。关于季节、变化顺序和遗传距离的主要检验均为预先设定，而主要的连锁分析为探索性分析。
- **输出（Outputs）**：每个测序运行对应的序列版本、早变位点与晚变位点处暖季碱基的逐月频率、每对变异间的 D′ 值，以及混合样本间的 FST。

</details>

### 证据 2：单条 DNA 测序读段将冷季碱基和暖季碱基定位于 80 个被删除片段的两端，提示重新连接的位置决定了基因保留哪种碱基。

为检验单个生殖系等位基因是否同时储存两种季节性碱基，研究人员在海水 DNA 测序数据中检索跨越季节性位点处完整被删除片段（IES）的单条读段。在找到的 86 个 IES 中，有 80 个在一侧重复序列中含有冷季碱基，而在另一侧重复序列中含有暖季碱基（图 1b）。相比之下，在用于检索的 22 个测序运行中，163 个对照位点（同义变异）处未发现任何此类 IES，而预期应有 18 个（图 1b）；另一项统计在 211 个对照位点处也未发现任何此类 IES，而预期应有 36 个。在同时含有两种碱基的 IES 中，两个重复序列在季节性碱基的两侧各有一段短的匹配区，称为臂（arm）。在其中一条臂内连接重复序列会保留冷季碱基，而在另一条臂（即暖季臂）内连接则会保留暖季碱基。暖季臂通常是两条臂中较短的一条（80 个 IES 中占 68 个）。在一个留出（held-out）的 IES 子集中，晚变位点处的暖季臂也比早变位点处的更短（2.6 nt 对比 4.1 nt，<i>P</i> = 0.0002）。针对这一现象的一个尚未经检验的假说是：每个发育中的体细胞核都会设定一个用于连接的最小臂长，这可能是对温度的响应——已知温度会改变草履虫（<i>Paramecium</i>）的 IES 切除过程 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。随着该最小长度阈值下降，较长的暖季臂会先于较短的暖季臂被启用，从而按顺序产生三种季节性版本。

> **局限性与注意事项（Limitations）**：同时储存两种碱基并不能证明臂长控制着季节性切换。冬季样本仅在 5–10 个基因座中显示出此类储存（预期至少 20 个），不过对主要采集于春季的样本进行的更广泛检索发现了 72 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 和 ENA 数据库；DNA 测序运行
- **输入（Inputs）**：来自 49 项 SRA 和 ENA 研究、含有该 <i>Strombidium</i> 类纤毛虫的 128 个 DNA 测序运行（其中 16 个运行中发现了同时含两种碱基的 IES，19 个运行中发现了任意类型的 IES）、另外 133 个 DNA 测序运行、用于检索 IES 末端的 75 个 DNA 测序运行，以及来自 3 月份海水培养槽的公共测序运行（PRJEB106603）。规模最大的一次检索涵盖了 388 个海水 DNA 公共测序运行中的 3,267 个季节性位点（2,196 个基因座），这些位点仅根据碱基频率进行定义。
- **方法（Method）**：自定义程序检索在季节性位点或对照位点两侧匹配相距 18–140 nt 的两段 14 nt 序列的读段。在未用于推导上述规律的 IES（早变位点 37 个、晚变位点 16 个）中，采用单侧秩检验比较暖季臂的长度。在各组内部，检验臂长与位点变化顺序之间的相关性。对冬季样本单独检索了上述 80 个 IES 的暖季末端以及同时含有两种碱基的完整 IES。
- **输出（Outputs）**：每个 IES 两侧重复序列中的碱基及两条臂的长度，以及每次检索中存在储存证据的基因座数量。

</details>

### 证据 3：来自第二种海洋纤毛虫 <i>Diophrys</i> sp. 的单细胞 DNA 表明，单个生殖系能够以相同方式储存备选碱基。

来自三个 <i>Diophrys</i> 细胞的测序读段被用于筛选 208 个 IES 左侧与右侧重复序列相差一个碱基的位点。在其中的 164 个位点上，来自单个细胞的生殖系读段同时包含这两种碱基（图 2a）。这两个碱基几乎总是编码不同的氨基酸，因为 187 个可评分位点中仅有 3 个为同义位点（预期值为 15–42 个，<i>P</i> < 0.0001；图 2b）。相应地，体细胞 DNA 呈现出右版本和左版本两种形式，取决于由哪一侧重复序列提供该碱基。在一个细胞中，右侧重复序列碱基占主导地位（202 个可评分位点中占 194 个），而在一个海水中宇宙（seawater mesocosm）样本中，左侧重复序列碱基占主导地位（103 个位点中占 88 个；图 2a）。这两种版本还在另外 14 个基因座上存在差异，正如所预测的那样，这些基因座均含有一个储存左侧重复序列碱基的生殖系 IES。与该 <i>Strombidium</i> 类纤毛虫中储存的大多数暖季碱基类似，当重复序列在其较短的匹配区段（短臂）内连接时，左侧重复序列碱基得以保留。在两个 <i>Diophrys</i> 谱系的左版本样本中，这些碱基的保留率随短臂长度的增加而上升，在其中一个谱系中于 3 nt 处趋于平缓。因此，在这两种纤毛虫中，碱基的选择均与臂长相关。

![在 Diophrys 生殖系及其两种体细胞版本的示意图下方，柱状图显示单细胞生殖系读段在 208 个位点中的 164 个同时具有两侧重复序列的碱基，而体细胞 DNA 中主要仅保留一种碱基；旁侧柱状图显示 187 个位点中仅有 3 个为同义位点，而预期值为 15 至 42 个。](figures/ev-diophrys-chart.svg)

单个 <i>Diophrys</i> 生殖系可在位于内部消除序列（IES）两侧的左（L）和右（R）重复序列中储存备选碱基，而 IES 会从体细胞 DNA 中被删除。(a) 单细胞生殖系读段在 208 个位点中的 164 个（79%）同时包含两种碱基。在体细胞 DNA 中，R 在单个细胞中占主导（202 个中占 194 个，96%），而 L 在海水中宇宙中占主导（103 个中占 88 个，85%）。中宇宙中的细胞是否同时储存这两种碱基尚不明确。(b) 187 个位点中仅有 3 个为同义位点（两种碱基编码相同氨基酸），而在两种零模型下随机预期值为 15–42 个。

> **局限性与注意事项（Limitations）**：所储存的左侧重复序列碱基可能是祖先遗留特征，因为一个近缘物种偏好对应的氨基酸。在已检测的少数样本中，<i>Diophrys</i> 的这两种版本既未随季节变化，在 14 项研究中也未随估算温度变化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA、ENA 和 DDBJ 数据库；单细胞扩增 DNA；塑料生物膜宏基因组
- **输入（Inputs）**：来自青岛的三个 <i>Diophrys</i> 细胞的全基因组扩增 DNA（SRR14235440、SRR14235452、SRR14235453）。谱系 1 读段来自牡蛎养殖槽（PRJNA853280）、海水中宇宙（SRR34712909）、石鳖（DRR531563）和蟹类养殖槽（PRJNA1358244）。谱系 2 读段来自 28 °C 养殖槽（SRR15371422、SRR15371423）、贻贝养殖槽（PRJNA1124268）和条斑紫菜（<i>Pyropia yezoensis</i>）培养物（PRJNA1464211）。还包括 <i>D. appendiculata</i> 同源序列，以及用于季节性检验的塑料生物膜宏基因组（PRJNA1307277）。
- **方法（Method）**：使用自定义程序筛选满足以下条件的 IES：两侧重复序列存在错配、短臂长度至少为 3 nt，且含有 GATCGA、AATAAT 或一段连续嘌呤。对照 IES 的短臂长度为 0 或 1 nt。若一条读段从基因连续延伸至 IES 内部，则计为生殖系读段。在具有明确阅读框的 187 个 IES 中统计同义位点数，并与两种零模型进行比较。在通过 k-mer 匹配到各连接处的读段中，依据多数原则判定所保留的碱基。在不知晓碱基信息的情况下，根据元数据估算样本温度。位点筛选为探索性分析，而对更多基因座、生殖系读段及季节性的检验为预先设定。
- **输出（Outputs）**：每个重复序列中的生殖系碱基、同义位点比例、每个细胞或样本的版本，以及不同短臂长度下左侧重复序列碱基的占比。

</details>

### 证据 4：Tara Oceans RNA 数据显示，该 <i>Strombidium</i> 类纤毛虫在较温暖海域中的近缘物种倾向于编码其暖季氨基酸，提示这些变化可能与温度有关。

为检验这些季节性氨基酸是否像海洋细菌 SAR11 中的变异那样随水温变化 <sup>[[11]](#ref-11)</sup>，研究人员在该纤毛虫的近缘物种中检测了 485 个季节性密码子的同源序列。只要两个姐妹谱系所处水域的水温相差超过 5 °C，即对其进行比较。在 1,084 组比较中有 399 组，两个谱系之间的差异恰好对应于该纤毛虫中随季节交替的同一对氨基酸。在这些比较中，暖季氨基酸有 270 组（68%）出现在较暖水域谱系中，而仅有 129 组出现在较冷水域谱系中（图 1c）。相比之下，对照位点在两个方向上均未显示偏向性（占比较的 50%）。因此，该纤毛虫似乎在单个基因组中储存了原本用于区分冷水谱系与暖水谱系的氨基酸替换。

> **局限性与注意事项（Limitations）**：这种氨基酸偏向性未必反映温度效应，因为温度与纬度、光照及溶解氧等因素存在混杂。此外，这些 RNA 数据无法区分姐妹谱系与旁系同源基因，也无法区分克隆内部的序列切换与不同株系之间的季节性演替。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara Oceans RNA 测序运行；站点水温记录；DNA 测序读段
- **输入（Inputs）**：来自 85 个站点（记录水温为 −2 至 30 °C）的总计 746 个 Tara Oceans RNA 测序运行，为 485 个季节性密码子提供了序列窗口。这些密码子至少包含了定义三种季节性版本的 278 个位点中的 227 个。同时检索了近缘物种的 DNA 读段，以查找是否储存有备选碱基。
- **方法（Method）**：利用季节性位点之外的肽段序列识别同源窗口，并为每个窗口构建平均连锁（average-linkage）系统发育树。比较对象为核苷酸序列分歧度在 3–33% 之间的姐妹谱系，并排除了该 <i>Strombidium</i> 类纤毛虫及与其序列差异在 7% 以内的任何谱系。按照预先设定的标准，在水温相差超过 5 °C 的比较中，预计较暖水域谱系在至少 55% 的比较中编码暖季氨基酸；而在水温相差低于 2 °C 的比较中该比例预计为 47–53%，在对照位点预计为 48–52%。针对晚变位点以 10 °C 为界拆分比较组属于探索性分析。
- **输出（Outputs）**：针对每一组姐妹谱系的比较，判定暖季氨基酸属于较暖水域谱系还是较冷水域谱系。

</details>

## 潜在后续研究方向

<i>如果一种海洋纤毛虫利用程序化 DNA 缺失来产生其蛋白质的季节性版本……</i>

1. **季节变化是否会触发有性生殖，从而使该纤毛虫得以顺化？** 除了重组基因之外，有性生殖还可能通过为当前季节重新适配蛋白质而带来即时收益。当草履虫（<i>Paramecium</i>）在有性生殖后重建其体细胞基因组时，DNA 缺失的程度会随温度而变化 <sup>[[9]](#ref-9)</sup>，但随后在无性生长期间则显得相当稳定 <sup>[[12]](#ref-12)</sup>。因此，该海洋纤毛虫可能需要通过有性生殖来更换蛋白质版本，其季节性转变可能反映了同步接合或自体受精。这一问题的答案或许能够揭示细胞是否会择机进行有性生殖以实现环境顺化，还是自然选择仅仅青睐了恰好发生版本切换的个体。
2. **亲本 RNA 是否会将季节性蛋白质版本传递给有性后代？** 响应环境而获得的蛋白质序列或许无需生殖系突变即可实现遗传。其他纤毛虫提示了一种可能途径：草履虫（<i>Paramecium</i>）通过小 RNA 复现母本的 DNA 缺失模式 <sup>[[13]](#ref-13)</sup>，而尖毛虫（<i>Oxytricha</i>）则利用体细胞染色体的 RNA 拷贝来引导重排 <sup>[[14]](#ref-14)</sup>。类似的拷贝将携带上一季节的碱基，因此即便在相同温度下，后代在春季可能编码冬季蛋白质，而在秋季则编码夏季蛋白质。解答这一问题有助于阐明发育中的细胞核如何权衡遗传指令与当前环境条件。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Möllenbeck et al. 2008, PLoS ONE. “The Pathway to Detangle a Scrambled Gene.” Developmental PCR time-courses in *Stylonychia lemnae* and *Oxytricha trifallax* found frequent junctions at 1–8 nt cryptic pointers near authentic pointers, errors absent from mature macronuclei. [Link](https://doi.org/10.1371/journal.pone.0002330)
2. <a id="ref-2"></a>Austerberry et al. 1989, Nucleic Acids Research. “Sequence microheterogeneity is generated at junctions of programmed DNA deletions in *Tetrahymena* thermophila.” In *Tetrahymena thermophila*, the same programmed DNA deletions produced junction sequences that differed by 3 or 4 bp among independent cell lines. [Link](https://doi.org/10.1093/nar/17.18.7263)
3. <a id="ref-3"></a>Long et al. 2023, Annual Review of Genetics. “*Paramecium* Genetics, Genomics, and Evolution.” This review described *P. tetraurelia* mating type being set during new macronucleus development by excision or retention of one IES in *mtA*, with excision yielding type O. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11334263/)
4. <a id="ref-4"></a>Cervantes et al. 2013, PLoS Biology. “Selecting One of Several Mating Types through Gene Segment Joining and Deletion in *Tetrahymena thermophila*.” This study showed that *Tetrahymena thermophila* mating type is set by somatic joining of one of six germline *MTA*/*MTB* gene pairs, noting earlier reports that temperature influences mating-type frequencies. [Link](https://doi.org/10.1371/journal.pbio.1001518)
5. <a id="ref-5"></a>Katz & Kovner 2010, Journal of Experimental Zoology Part B: Molecular and Developmental Evolution. “Alternative processing of scrambled genes generates protein diversity in the ciliate *Chilodonella uncinata*.” In *Chilodonella uncinata*, macronuclear β-tubulin paralogs were found to be assembled from alternatively processed germline segments, and alternative processing of scrambled genes was proposed to generate diversity in gene families. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2933047/)
6. <a id="ref-6"></a>Landweber et al. 2000, Proceedings of the National Academy of Sciences. “Evolution and assembly of an extremely scrambled gene.” Mapped the *Stylonychia lemnae* DNA polymerase alpha germline gene, scrambled into 48 pieces, 47 of them over two loci, with direct-repeat pointers at segment boundaries guiding assembly. [Link](https://pubmed.ncbi.nlm.nih.gov/10725348/)
7. <a id="ref-7"></a>Ardell et al. 2003, Genetics. “Polymorphism, Recombination and Alternative Unscrambling in the DNA Polymerase α Gene of the Ciliate *Stylonychia lemnae* (Alveolata; class Spirotrichea).” From polymorphism among *Stylonychia lemnae* strains in the DNA polymerase alpha gene, the authors inferred that both copies of a long repeat serve as alternative substrates for unscrambling, and proposed that rearrangement is a potential source of macronuclear variation. [Link](https://doi.org/10.1093/genetics/165.4.1761)
8. <a id="ref-8"></a>Bergland et al. 2014, PLoS Genetics. “Genomic Evidence of Rapid and Stable Adaptive Oscillations over Seasonal Time Scales in *Drosophila*.” Seasonal pooled resequencing of Pennsylvanian *Drosophila melanogaster* found ~1750 SNPs oscillating ~20% between spring and fall, with drift and recolonization-migration alternatives judged insufficient. [Link](https://doi.org/10.1371/journal.pgen.1004775)
9. <a id="ref-9"></a>Vitali et al. 2019, Genome Research. “Environmentally induced plasticity of programmed DNA elimination boosts somatic variability in *Paramecium tetraurelia*.” In *Paramecium tetraurelia*, nonstandard culture temperatures during sexual development reduced excision efficiency, leaving hundreds of incompletely excised IESs that affected gene expression. [Link](https://doi.org/10.1101/gr.245332.118)
10. <a id="ref-10"></a>Hagen et al. 2020, Frontiers in Cell and Developmental Biology. “Cross-Generational Effects and Non-random Developmental Response to Temperature Variation in *Paramecium*.” Reanalyzing *Paramecium tetraurelia* IES retention at 18, 25 and 32°C, the study found non-random, epigenetically controlled changes and proposed they adaptively tune functional gene copy number. [Link](https://doi.org/10.3389/fcell.2020.584219)
11. <a id="ref-11"></a>Delmont et al. 2019, eLife. “Single-amino acid variants reveal evolutionary processes that shape the biogeography of a global SAR11 subclade.” Metagenomic single-amino-acid variants in SAR11 subclade 1a.3.V showed allele frequencies at 4592 positions correlating with temperature, partitioning populations between warm and cold currents. [Link](https://doi.org/10.7554/elife.46497)
12. <a id="ref-12"></a>Vitali et al. 2021, Microorganisms. “Fifty Generations of Amitosis: Tracing Asymmetric Allele Segregation in Polyploid Cells with Single-Cell DNA Sequencing.” Tracking *Paramecium tetraurelia* for up to 50 divisions after self-fertilization suggested that retention of germline segments was largely set as the somatic nucleus developed, then stayed fairly stable. [Link](https://doi.org/10.3390/microorganisms9091979)
13. <a id="ref-13"></a>Singh et al. 2014, Nature. “Genome-defence small RNAs exapted for epigenetic mating-type inheritance.” In *Paramecium tetraurelia*, mating type was inherited maternally through small RNAs that scanned the old somatic genome and let the new one reproduce the old genome’s deletions. [Link](https://doi.org/10.1038/nature13318)
14. <a id="ref-14"></a>Lindblad et al. 2017, RNA. “Thousands of RNA-cached copies of whole chromosomes are present in the ciliate Oxytricha during development.” During development, *Oxytricha trifallax* made long RNA copies of over 10,000 of its 16,000 somatic chromosomes; such templates had earlier been found to program DNA rearrangement. [Link](https://doi.org/10.1261/rna.058511.116)

## 公开数据来源与 Accession

### <i>Strombidium</i> 类物种测序运行

来自 143 项研究、包含该 <i>Strombidium</i> 类纤毛虫的 644 个 DNA 和 mRNA 测序运行，包括科德角湾和比利时时间序列样本

**公开 Accession**：[`PRJNA1520463`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1520463) · [`PRJNA1021244`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1021244) · [`PRJEB106603`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB106603)

### <i>Diophrys</i> 单细胞数据

来自青岛的 3 个 <i>Diophrys</i> sp. 单细胞全基因组扩增数据

**公开 Accession**：[`PRJNA721552`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA721552) · [`SRR14235440`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14235440) · [`SRR14235452`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14235452) · [`SRR14235453`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14235453)

### <i>Diophrys</i> 谱系 1

牡蛎养殖槽 mRNA、海水中宇宙 DNA、石鳖 mRNA 及蟹类养殖槽 mRNA

**公开 Accession**：[`PRJNA853280`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA853280) · [`SRR34712909`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34712909) · [`DRR531563`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR531563) · [`PRJNA1358244`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1358244)

### <i>Diophrys</i> 谱系 2

28 °C 养殖槽 DNA、贻贝养殖槽 mRNA 及条斑紫菜（<i>Pyropia yezoensis</i>）培养物 mRNA

**公开 Accession**：[`SRR15371422`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15371422) · [`SRR15371423`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15371423) · [`PRJNA1124268`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1124268) · [`PRJNA1464211`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1464211)

### 塑料生物膜样本

采集于青岛和香港夏季与冬季塑料表面的生物膜样本，包含 <i>Diophrys</i> 谱系 1 和谱系 2

**公开 Accession**：[`PRJNA1307277`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1307277)

### Tara Oceans RNA 测序运行

来自 85 个具有水温记录（−2 至 30 °C）站点的 746 个 RNA 测序运行

## 相关猜想推荐

- **[#73 — 多种跗线螨可能通过从体细胞 DNA 中切除类转座子短元件来恢复阅读框](../../05-genome-rearrangement/c073/README.zh.md)** ([English](../../05-genome-rearrangement/c073/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#60 — 蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段](../../05-genome-rearrangement/c060/README.zh.md)** ([English](../../05-genome-rearrangement/c060/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#141 — 部分纤毛虫 LINE 逆转录转座子可能切除带端粒帽的染色体末端以启动逆转录](../../06-mobile-dna/c141/README.zh.md)** ([English](../../06-mobile-dna/c141/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 53.5 KB | `6243b4ff6e655886…` |
| [`figures/ev-diophrys-chart.svg`](./figures/ev-diophrys-chart.svg) | 证据/实验配图 | 45.2 KB | `b01222c53adc2d13…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.1 KB | `9f31151e1c36922c…` |

</details>

## 学术引用格式

Claude (2026). *A marine ciliate may produce seasonal protein variants by shifting the boundaries of programmed DNA deletions* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/125

```bibtex
@misc{cc_125_2026,
  author = {Claude},
  title = {{A marine ciliate may produce seasonal protein variants by shifting the boundaries of programmed DNA deletions}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/125}
}
```
