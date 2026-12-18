[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/136)

# 猜想 #136：部分细菌可能对其蛋白质中的特定色氨酸和苯丙氨酸残基进行碘化修饰

<sub>英文原题：Some bacteria may iodinate specific tryptophan and phenylalanine residues in their proteins</sub>

> **细菌蛋白质的碘化修饰** — 在海洋细菌 <i>Cellulophaga</i> 的六个培养物所测质谱中，某一个色氨酸残基始终携带碘原子，而在其中三个培养物中检出的另外 1,552 个色氨酸残基则从未出现碘化。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#136`（`c136`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 酶与代谢 |
| **数据模态** | 微生物, 蛋白质, 进化, 质谱数据, 三维结构, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（32 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Soil · Rare amino acids · Microbiology · Proteomics · protein iodination · post-translational modification · metaproteomics · Marine, soil, and bog bacteria; cultured Cellulophaga</sub>

## 成立意义

蛋白质碘化修饰最为人所知的例子发生在甲状腺中，甲状腺会将碘原子连接到甲状腺球蛋白酪氨酸残基的芳香环上。色氨酸和苯丙氨酸同样具有芳香环，但目前尚未确立它们作为天然蛋白质碘化位点的地位。如果这一猜想成立，部分细菌便会在某些外泌蛋白的单个位点上对色氨酸——以及可能对苯丙氨酸——进行碘化修饰。由此，天然蛋白质的化学多样性将比目前所认识的更为丰富。

## 摘要

在甲状腺之外，人们已在植物蛋白中发现过碘化酪氨酸和碘化组氨酸 <sup>[[1]](#ref-1)</sup>，过氧化物酶在体外也可催化生成这两种修饰 <sup>[[2]](#ref-2)</sup>。在细菌中，已知的碘化靶标包括小分子化合物 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup> 以及肽类抗生素 darobactin 中的一个色氨酸残基 <sup>[[5]](#ref-5)</sup>。一份 2020 年的科研基金报告（17H03788）还描述了一种海洋细菌的类卤过氧化物酶（haloperoxidase-like protein）中的碘代酪氨酸。如今，通过对海水、培养细菌、两种土壤及一处泥炭沼泽的公开质谱数据进行重新分析，研究者在细菌结合蛋白与转运蛋白中发现了碘化修饰，且大多位于单个残基上。若属意外碘化，预期同一蛋白质中应有部分拷贝未被修饰；然而，这些残基中的许多位点只要被检出便均携带碘原子。在海水样本中，9 个色氨酸或苯丙氨酸残基在其全部 55 张谱图中均呈碘化状态，这些谱图主要来自单一数据集（图 1a、b）。在海洋细菌 <i>Cellulophaga</i> 的六个培养物中，聚糖结合蛋白 SusD 上的一个色氨酸残基同样始终发生碘化，而其他检出的色氨酸残基则从未被碘化。因此，部分细菌可能会自行将碘原子添加到其外泌结合蛋白与转运蛋白的单个色氨酸和苯丙氨酸残基上。

## 概览主图

![甲状腺将碘添加到甲状腺球蛋白的酪氨酸上，而海洋细菌可能将碘添加到外泌结合蛋白或转运蛋白的单个色氨酸或苯丙氨酸上；柱状图显示海水样本中的 9 个残基始终携带碘，人为假象常会留下未修饰拷贝，且六个 Cellulophaga 培养物中有一个色氨酸携带碘，而其中三个培养物检出的其余色氨酸均未携带碘。](figure.svg)

部分海洋细菌可能对其外泌蛋白中的单个残基进行碘化修饰。(a) 甲状腺对甲状腺球蛋白中的酪氨酸进行碘化，而细菌的外泌结合蛋白和转运蛋白则在色氨酸（Trp）或苯丙氨酸（Phe）上携带碘（I）。图中位点仅作示意，细菌芳香环上的具体取代位置尚未确定。一种未知的细菌酶可能负责催化加碘（虚线所示），尽管样品前处理仍是一个可能的碘来源。(b) 柱状图显示从未以未修饰形式被检出的修饰残基或肽段所占百分比。海水蛋白质中的全部 9 个残基（9/9）在其所有 55 张质谱图中均处于碘化状态，这些谱图主要来自单一数据集。实验假象通常会留下未修饰拷贝。在两项假象对照中，含氧化色氨酸的 47 条肽段（意外氧化）中只有 19 条始终处于修饰状态，而马软骨样本的 14 条碘化肽段（其中一条为牛抑肽酶 bovine aprotinin；意外碘化）中则有 0 条始终处于修饰状态。(c) 在海洋细菌 <i>Cellulophaga</i> 的六个培养物中，聚糖结合蛋白 SusD 的一个色氨酸残基在其全部 28 张谱图中均被碘化，而在其中三个培养物（对照）中检出的另外 1,552 个色氨酸残基无一携带碘。

## 计算证据

### 证据 1：在主要来自单一数据集的海水宏蛋白质组质谱中，细菌外泌蛋白的 9 个残基始终携带碘。

由于细菌中的基因排列顺序提示部分外泌结合蛋白可能携带卤素，研究者在公开的海水宏蛋白质组数据中检索了卤化肽段。检索结果在 ABC 底物结合蛋白、凝集素样蛋白（LamG、PA14 和 CBM9 样蛋白）以及一种 TonB 依赖性转运蛋白的 9 个位点上发现了碘。碎片离子将这些位点鉴定为 7 个色氨酸和 2 个苯丙氨酸。其中 6 个位点仅携带碘，并被第二个检索程序独立检出；其余 3 个位点（均为色氨酸）则仅依据质量数推断为携带碘外加一个 CH₂ 或 HNCO 加合物。另有一张来自其中某蛋白近缘同源物的谱图则符合携带两个碘原子的特征。在这 9 个位点中的 4 个位点及全部 55 张谱图中的 35 张，均匹配到 Latescibacterota 门下的同一个目。在主数据集的 162,674 张谱图中，碘代色氨酸（35 张谱图）和碘代苯丙氨酸的亚胺离子（immonium ions，即不经数据库检索直接计数的单残基碎片）比碘代组氨酸和碘代酪氨酸更为常见。然而，35 张碘代色氨酸谱图中有 26 张未能指认到具体肽段，且在第二个实验室的海水数据集中仅有碘代酪氨酸离子再次出现（39 张谱图）。主数据集中的污染角蛋白以及 1,371 条其他含色氨酸肽段（按定义已排除上述碘化位点）均未发现碘化。如果碘化是样品前处理过程中副反应等意外事件所致 <sup>[[6]](#ref-6)</sup>，受影响蛋白的部分拷贝应当会逃过修饰。作为对比考察的两组假象对照均表现出这一特征：在 47 条含氧化色氨酸的肽段中，有 28 条同时也以未修饰形式被检出（图 2）。同样，马软骨蛋白质组中的意外碘化影响了 11 个色氨酸和 3 个酪氨酸（无苯丙氨酸），但始终留有未修饰拷贝。相比之下，上述 9 个位点在其全部 55 张谱图（29 个肽段-上机运行组合；50 张谱图来自单一主数据集，24 张来自单一特定位点）中均呈碘化状态，且这种未检出未修饰形式的现象使其明显区别于上述两种假象对照（图 2）。

![堆叠柱状图显示海水蛋白中的 7 个色氨酸和 2 个苯丙氨酸仅以碘化形式被检出，而 47 条氧化肽段中的 28 条以及马软骨样本中全部 14 条意外碘化肽段均同时也检出了未修饰形式。](figures/ev-seawater-chart.svg)

海水中细菌外泌蛋白的 9 个残基只要被检出便均携带碘（I）。柱状图显示始终处于修饰状态或同时也以未修饰形式检出的残基或肽段所占比例。全部 9 个残基（上方）在其所有 55 张质谱图中均被碘化，其中 50 张来自同一数据集。在假象对照（下方）中，含氧化（O）色氨酸的 47 条肽段中有 28 条以及马软骨样本中全部 14 条意外碘化肽段（其中一条为牛抑肽酶）同时也以未修饰形式被检出，而另有 19 条肽段始终呈氧化状态。化学结构式展示了在未指定环位点发生修饰的色氨酸（Trp）、苯丙氨酸（Phe）和酪氨酸（Tyr）。样品前处理仍有可能导致这 9 个残基发生碘化。

> **局限性与注意事项（Limitations）**：样品前处理中使用的碘乙酰胺（iodoacetamide）<sup>[[7]](#ref-7)</sup> 被怀疑可能是碘源 <sup>[[8]](#ref-8)</sup>，有可能引入了碘修饰。重复性尚无定论：来自另外三个实验室的谱图既未检出这些位点，也未检出对应蛋白，尽管其中两个位点在其他样本中再次出现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PRIDE；GTDB；UniRef100
- **输入（Inputs）**：检索覆盖了 47 个 PRIDE 峰列表文件（145 万张谱图），来自 PXD018067（主数据集；马尾藻海，水深 20–800 m）、PXD045395（同一实验室）、PXD034421（第二个实验室）以及 PXD030684（太平洋）。其他谱图来自另一实验室（PXD020896；南海，定向检索已知位点肽段）和马软骨样本（PXD017153）。肽段匹配至 GTDB 基因组，包括 GCA_964508175、GCA_965215345、GCA_938091905、GCA_003972865、GCA_022451045、GCA_002693325、GCA_965243025、GCA_965206595 和 GCA_002722645；另使用 UniRef100 2026_03 核查含碘代亚胺离子谱图是否存在假匹配。
- **方法（Method）**：使用自定义程序将谱图与带有单个附加质量的胰蛋白酶切肽段进行匹配，并以诱饵质量（decoy masses）作为对照。半胱氨酸烷基化（部分实验方案会省略该步骤 <sup>[[9]](#ref-9)</sup>）被设为固定修饰。有效匹配要求母离子质量误差在 5 ppm 以内且得分至少为 15（离子阱数据为 22），更严格的阈值为 30（离子阱数据为 35）。位点汇总自多项未设定总体假发现率（FDR）的探索性检索，并使用 Sage（1% FDR）作为第二个验证程序。重复性检验预先设定，共覆盖 181,908 张谱图。
- **输出（Outputs）**：每个位点碘化谱图与未修饰谱图的计数，以及各类残基亚胺离子的计数。

</details>

### 证据 2：来自 <i>Cellulophaga</i> 培养物、两种土壤及一处泥炭沼泽的质谱表明，主要发生于单个残基的碘化修饰并不局限于海水样本。

海洋细菌 <i>Cellulophaga</i> 的公开蛋白质组数据仅覆盖了四个预测携带卤素的色氨酸之一。该残基位于聚糖结合蛋白 SusD 中，在六个培养物的全部 28 张谱图中均被碘化，而其余 1,552 个色氨酸均未携带碘（图 1c）。这种严格局限于预测位点的特征，与细胞自主实施碘化修饰相符。在来自第二个实验室的同一菌株的三次上机运行中，该位点再次成为唯一被检出的碘化色氨酸（6 张谱图，其同位素比值符合碘元素特征，另伴随 1 张微弱的未修饰对应谱图）。陆地样本中同样含有碘化蛋白：在一份荷兰土壤样本中，结合蛋白 XylF 的五种变体在一个推定的糖结合色氨酸上携带碘，且同批次的第二份样本重现了全部五种变体。然而，在该土壤样本（12 张谱图）以及一份草原土壤样本（PXD008895，1 张谱图）中，一条 SusD 肽段在其两个色氨酸残基上均携带了碘，表明该修饰并不总是局限于单个残基。在一处明尼苏达州泥炭沼泽样本中，XylF 同样发生了碘化，尽管仅出现在 10 张谱图中的 5 张里。在该沼泽酸杆菌门（Acidobacteriota）的六类 TonB 依赖性转运蛋白中，碘化则更为稳定一致（91 张谱图，且无明确未修饰对应谱图）。这些碘修饰被指认在苯丙氨酸、酪氨酸，或（主要基于间接证据）色氨酸上。若为意外碘化，预计会波及这些残基之外的位点，但同一批转运蛋白的另外 393 条肽段均未见碘化。在这些转运蛋白中，正如在细菌培养物中一样，碘化修饰仅限于特定位点。

> **局限性与注意事项（Limitations）**：由于部分样本曾使用碘乙酰胺处理，碘原子可能源自样品前处理而非细菌细胞本身。另外，在前述六类沼泽转运蛋白显示碘化的对应位置上，另有八类沼泽转运蛋白并未出现碘化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PRIDE；MassIVE；JGI 组装序列；GTDB
- **输入（Inputs）**：<i>Cellulophaga</i> 质谱数据来自 PXD010000（六个培养物，其中三个受噬菌体感染）、PXD005440（明显未进行烷基化处理的样本）以及 MSV000098485（PXD066074；第二个实验室）。荷兰土壤质谱数据来自 PXD011738 及另外 14 份样本。明尼苏达州泥炭沼泽质谱数据来自 PXD019912，其中一次检索使用了来自 JGI 组装序列和 GTDB 的蛋白质序列。此外，还检索了一项草原土壤数据（PXD008895）、瑞典泥炭数据（PXD009096）、PXD014877 以及 PXD034365（<i>Ruegeria</i>）。
- **方法（Method）**：培养物、土壤与泥炭沼泽数据在不同标准下分别进行检索，各数据集中的其他肽段作为对照。其余土壤样本则通过在检索参数中不允许碘化修饰时统计未修饰形式的方式进行间接检验。第二个实验室谱图的得分阈值、土壤重复验证、沼泽碘化位点的判定标准以及深层泥炭检验均预先设定。靶向 SusD 检索的得分阈值为探索性设定，且事后排除了三个沼泽匹配结果。
- **输出（Outputs）**：培养物、土壤与泥炭沼泽中各位点的碘化谱图及未修饰谱图计数。

</details>

### 证据 3：在与选定参考结构叠合的蛋白质模型中，五个海水样本的碘化色氨酸位于预测的糖结合口袋附近。

研究者将海水样本中的 6 个碘化位点（5 个色氨酸和 1 个苯丙氨酸）映射到了近缘同源蛋白的结构模型上。每个模型均与一个相关蛋白的参考结构进行叠合，参考结构中结合的糖分子用于标记潜在的结合口袋（图 3a）。全部 6 个位点均位于距该糖分子 6 Å 以内（范围为 2.3–5.6 Å）。由于碘化修饰也可能仅仅偏好表面暴露的残基，研究选取了具有相似表面暴露度的其他色氨酸和苯丙氨酸作为对照，结果在这 28 个对照残基中仅有 3 个处于相同距离范围内（Fisher 精确检验，<i>P</i> = 6 × 10⁻⁵）。仅针对色氨酸进行分析时，该差异依然显著（5/5 个碘化位点对比 3/15 个对照位点，<i>P</i> = 0.004；图 3b），且当仅统计可靠模型中的色氨酸时该结论仍然成立。因此，基于这些参考结构，结构模型提示海水蛋白中的碘化色氨酸倾向于位于结合口袋处。

![(a) 一个同源蛋白模型叠合到已解析的近缘蛋白结构上，圆点标出靠近参考结构糖分子的 Trp278。(b) 一个碘化色氨酸与一个对照色氨酸的示意图，右侧柱状图显示 5/5 个碘化色氨酸对比 3/15 个对照色氨酸位于 6 Å 以内（p = 0.004）。](figures/ev-pockets-chart.svg)

在近缘同源蛋白的结构模型中，海水蛋白中发生碘化的五个色氨酸位于预测的糖结合口袋附近。(a) 在一个示例中，一个同源蛋白模型（橙色，AlphaFold DB A0A2E9RBD2，第 170–353 位残基，平均 pLDDT 为 93）叠合到已解析的近缘结构（灰色，黄色为葡萄糖，PDB 5J6Y A 链）上，共比对上 149 个残基。按模型的 184 个残基计算 TM-score 为 0.67，按参考结构的 188 个残基计算 TM-score 为 0.66。未比对部分以浅色显示。圆点标记了 Trp278 的主链位置，该残基对应一个碘化色氨酸，其芳香环距葡萄糖分子不到 4 Å。该预测模型本身不含糖分子。(b) 示意图（左侧，位置仅作示意）显示携带碘（I）的色氨酸。参考糖分子来自一个经筛选并叠合的相关蛋白结构，用以标记结合口袋。柱状图（右侧）显示，5/5 个碘化色氨酸（100%）位于距该糖分子 6 Å 以内，而具有相似表面暴露度的其他色氨酸对照中仅有 3/15 个（20%）位于该距离内（Fisher 精确检验）。采用其他参考结构或比对方式时，部分碘化位点距糖分子更远。

> **局限性与注意事项（Limitations）**：空间邻近性并不能证明其具有生物学功能，因为结合口袋也可能只是将活性碘物种引导至某一个芳香环附近。采用其他参考结构或结构比对方案时，部分碘化位点距糖分子更远，可达 13.8 Å。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Protein Data Bank；AlphaFold 模型；ESMFold 模型
- **输入（Inputs）**：在近缘同源蛋白的 ESMFold 与 AlphaFold 模型中考察上述 6 个海水位点，并以 PDB 7VEW、5HON、5J6Y 和 1I82 作为参考结构。
- **方法（Method）**：将糖分子从各参考结构迁移至叠合后的模型中，并测量其与每个芳香环之间的距离。6 Å 阈值属于探索性设定。
- **输出（Outputs）**：每个残基距糖分子的距离，以及各位点组与各对照组中位于 6 Å 以内的比例。

</details>

### 证据 4：编码海水碘化蛋白的基因组通常含有潜在的碘化候选基因，但尚未能锁定具体的催化酶。

研究者检索了与海水肽段相匹配的基因组，以寻找可能提供碘化催化酶的两个蛋白家族。第一个家族类似于卤过氧化物酶（haloperoxidases），即已知的卤化酶 <sup>[[10]](#ref-10)</sup>。在匹配到碘化肽段的 11 个基因组中，有 6 个含有钒依赖性卤过氧化物酶样基因（其中 4 个基因序列完整）。第二个家族为 CRTAC1/UnbV，由外泌 β-螺旋桨（β-propeller）蛋白组成。在另一项单独统计中，编码碘化位点的 8 个基因组中有 7 个拥有大量 β-螺旋桨基因（每个基因组含 8–45 个）。相比之下，在 576 条未修饰肽段中，仅有 40 条来自含有 8 个或以上此类基因的基因组。由于酶基因与其底物基因在染色体上可能相邻排列，研究还分析了基因邻域（gene neighborhoods）。在两个门中，β-螺旋桨基因均富集于碘化蛋白家族基因旁：绿弯菌门（Chloroflexota）在预期为 1 个的情况下观测到 23 个此类邻近基因，而疣微菌门（Verrucomicrobiota）在预期为 74 个的情况下观测到 372 个。如果这些邻近基因编码一种残基特异性酶，它们理应优先伴随产物中含有目标残基的基因出现。在疣微菌门中，当凝集素样 LamG 蛋白基因拥有此类邻近基因时，其在碘化对应位置编码色氨酸的概率确实更高。然而，这种关联在受检的 7 个碘化位点中无一获得重复验证。催化碘化的酶依然未知，碘化修饰的生物学目的亦尚未明确。

> **局限性与注意事项（Limitations）**：细菌未必需要专门的残基特异性酶，因为非特异性卤过氧化物酶同样可以催化加碘反应。唯一一个编码碘化位点的绿弯菌门基因组中，并未检出 β-螺旋桨家族成员。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB；Pfam
- **输入（Inputs）**：GTDB 提供了与海水肽段匹配的基因组、来自 36,918 个物种的 166,188 个 CRTAC1/UnbV 基因（PF07593），以及 10,691 个疣微菌门 LamG 基因。
- **方法（Method）**：若某 β-螺旋桨基因距离结合蛋白基因不超过 2 个基因，或距离转运蛋白基因不超过 3 个基因，则计为邻近基因。按属（genus）分层后，对每个多序列比对位点与该类邻近基因的关联度进行排序，重复验证标准要求位点排名进入前 5%。这些位点检验均预先设定，而整个基因家族的计数统计以及 8 个基因的阈值则属于探索性分析。
- **输出（Outputs）**：各基因组的基因计数、各门中观测与预期的邻近基因数，以及每个位点的关联度排名。

</details>

## 潜在后续研究方向

<i>若部分海洋细菌确实对其外泌结合蛋白和转运蛋白中的单个色氨酸和苯丙氨酸进行碘化修饰……</i>

1. **碘化色氨酸是否会形成卤键，从而帮助结合蛋白区分结构相似的聚糖？** 单个碘原子可以让蛋白质通过标准氨基酸无法形成的化学键来识别糖分子。部分结构模型将 5 个碘化色氨酸置于预测的糖结合口袋附近，在那里卤素可能发挥重要作用：对青枯雷尔氏菌（<i>Ralstonia solanacearum</i>）凝集素中的色氨酸进行氟化改造便改变了其聚糖亲和力 <sup>[[11]](#ref-11)</sup>。碘能够形成卤键——即与氧原子之间的短程方向性相互作用 <sup>[[12]](#ref-12)</sup>，因此与一个糖环发生堆积的碘代色氨酸或许能够“抓牢”相邻糖分子上的特定羟基。发现这类卤键有望揭示仅凭蛋白质序列无法识别的聚糖结合偏好。
2. **碘是否是部分海洋细菌在稀薄聚糖环境中生长所需的微量营养素？** 细菌在自然界中所需元素的清单可能仍不完整。在被证实对胶原交联及果蝇（<i>Drosophila</i>）存活不可或缺之前，溴在动物体内的必需功能也曾长期不为人知 <sup>[[13]](#ref-13)</sup>。已知一种海洋黄杆菌（flavobacterium）能够富集碘 <sup>[[14]](#ref-14)</sup>，而另一种细菌 <i>Cellulophaga</i> 似乎将碘修饰携带在聚糖结合蛋白上，其中碘原子可能足以增强结合亲和力以捕获低浓度聚糖。回答这一问题或可解释此类细菌为何富集碘，从而揭示在富糖培养基中被掩盖的营养需求。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Kiferle et al. 2021, Frontiers in Plant Science. “Evidences for a Nutritional Role of Iodine in Plants.” Re-searching public *Arabidopsis thaliana* proteomic spectra identified 106 iodinated peptides, mostly at Tyr with five at His, in chloroplast photosynthetic proteins and root peroxidases. [Link](https://doi.org/10.3389/fpls.2021.616868)
2. <a id="ref-2"></a>Jokumsen et al. 2024, Free Radical Biology and Medicine. “Elevated levels of iodide promote peroxidase-mediated protein iodination and inhibit protein chlorination.” Peroxidase/H2O2 systems with rising iodide iodinated anastellin and albumins in vitro, reaching over 20% modification at specific Tyr and His residues of BSA while suppressing chlorination. [Link](https://doi.org/10.1016/j.freeradbiomed.2024.04.230)
3. <a id="ref-3"></a>Gui et al. 2024, Nature Chemical Biology. “Enediyne natural product biosynthesis unified by a diiodotetrayne intermediate.” The study revealed a cryptic role of iodide in enediyne biosynthesis, implicating enzymes E4 and E5 in iodination, and noted no bacterial iodinase had been functionally characterized. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11658463/)
4. <a id="ref-4"></a>Pang & Townsend 2025, Angewandte Chemie International Edition. “Sequential Reconstruction of Calicheamicin γ1I Iodo‐Thiobenzoate by Selective Carrier Protein Trapping Reveals a Flavin‐Dependent Iodinase.” Reconstituted in vitro the iodinated ring of calicheamicin, showing that the flavin-dependent enzyme CalO3 iodinates a precursor tethered to a carrier protein. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12469858/)
5. <a id="ref-5"></a>Kramer et al. 2025, ACS Omega. “Expanding the Range of Darobactin Derivatives by Amber Stop Codon Suppression To Introduce Non-canonical Amino Acids.” Used amber stop codon suppression to install non-canonical phenylalanines at darobactin A position 7, citing earlier work showing DarH brominates or iodinates W1 C-8. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12079272/)
6. <a id="ref-6"></a>Müller & Winter 2017, Molecular & Cellular Proteomics. “Systematic Evaluation of Protein Reduction and Alkylation Reveals Massive Unspecific Side Effects by Iodine-containing Reagents.” Comparing 13 reduction and alkylation conditions on HeLa digests, iodine-containing reagents caused extensive offsite alkylation, notably of methionine, cutting in-gel methionine-peptide identifications over 9-fold. [Link](https://doi.org/10.1074/mcp.m116.064048)
7. <a id="ref-7"></a>Breier et al. 2020, Science Robotics. “Revealing ocean-scale biochemical structure with a deep-diving vertical profiling autonomous vehicle.” Described Clio, a deep-diving autonomous vehicle that surveyed the Sargasso Sea to 1,000 m and returned filtered biomass for genomic and proteomic measurements; the preprint’s methods state alkylation with iodoacetamide. [Link](https://doi.org/10.1126/scirobotics.abc7104)
8. <a id="ref-8"></a>Bagwan et al. 2018, bioRxiv. “Comprehensive quantification of the modified proteome reveals oxidative heart damage in mitochondrial heteroplasmy.” An open search placed iodine on tryptophan in a mammalian proteome; the authors named iodoacetamide as the most probable source. [Link](https://doi.org/10.1101/296392)
9. <a id="ref-9"></a>Kale et al. 2025, ISME Communications. “FISH-FACS proteomics: enhanced label-free quantitative proteome analysis from low cell numbers of uncultured environmental microorganisms.” Combined cell sorting with proteomics of uncultured North Sea bacteria, omitting reduction and alkylation from the direct digestion of sorted cells (PXD057908). [Link](https://doi.org/10.1093/ismeco/ycaf145)
10. <a id="ref-10"></a>Blasiak & Drennan 2008, Accounts of Chemical Research. “Structural Perspective on Enzymatic Halogenation.” Reviewed structural and mechanistic features of five halogenase classes, emphasizing flavin-dependent, non-heme iron and nucleophilic halogenases and the role of halide-binding sites in selectivity; notes a possibly self-halogenated residue in an algal haloperoxidase. [Link](https://doi.org/10.1021/ar800088r)
11. <a id="ref-11"></a>Tobola et al. 2018, ACS Chemical Biology. “Effect of Noncanonical Amino Acids on Protein–Carbohydrate Interactions: Structure, Dynamics, and Carbohydrate Affinity of a Lectin Engineered with Fluorinated Tryptophan Analogs.” Fluorinated tryptophans engineered into a lectin of the bacterium *Ralstonia solanacearum* changed its affinity for fucosylated glycans, weakening carbohydrate–aromatic interactions but adding weak hydrogen bonds to sugar hydroxyls. [Link](https://doi.org/10.1021/acschembio.8b00377)
12. <a id="ref-12"></a>Auffinger et al. 2004, Proceedings of the National Academy of Sciences. “Halogen bonds in biological molecules.” A survey of protein and nucleic acid structures identified short contacts between oxygen and carbon-bound halogens, including iodine, as potentially stabilizing interactions that could affect ligand binding. [Link](https://doi.org/10.1073/pnas.0407607101)
13. <a id="ref-13"></a>McCall et al. 2014, Cell. “Bromine Is an Essential Trace Element for Assembly of Collagen IV Scaffolds in Tissue Development and Architecture.” Bromide was a required cofactor for forming sulfilimine cross-links in collagen IV, and dietary bromine deficiency was lethal in *Drosophila*, whereas replenishment restored viability. [Link](https://doi.org/10.1016/j.cell.2014.05.009)
14. <a id="ref-14"></a>Amachi et al. 2007, Applied and Environmental Microbiology. “Hydrogen Peroxide-Dependent Uptake of Iodine by Marine Flavobacteriaceae Bacterium Strain C-21.” The marine Flavobacteriaceae strain C-21 accumulated iodine in the presence of glucose and iodide, through uptake that depended on hydrogen peroxide. [Link](https://doi.org/10.1128/aem.01592-07)

## 公开数据来源与 Accession

### 海水宏蛋白质组

来自两个实验室的公开海水宏蛋白质组谱图（马尾藻海；太平洋、大西洋和南大洋），另加一套未检出位点的太平洋数据集和一套来自另一实验室的南海数据集

**公开 Accession**：[`PXD018067`](https://www.ebi.ac.uk/pride/archive/projects/PXD018067) · [`PXD045395`](https://www.ebi.ac.uk/pride/archive/projects/PXD045395) · [`PXD034421`](https://www.ebi.ac.uk/pride/archive/projects/PXD034421) · [`PXD030684`](https://www.ebi.ac.uk/pride/archive/projects/PXD030684) · [`PXD020896`](https://www.ebi.ac.uk/pride/archive/projects/PXD020896)

### 明尼苏达州泥炭沼泽蛋白质组

来自一处明尼苏达州泥炭沼泽的公开蛋白质组谱图

**公开 Accession**：[`PXD019912`](https://www.ebi.ac.uk/pride/archive/projects/PXD019912)

### 培养物、土壤与泥炭蛋白质组

公开的细菌培养物（<i>Cellulophaga</i>、<i>Ruegeria</i>）、荷兰土壤、草原土壤及瑞典泥炭的蛋白质组谱图

**公开 Accession**：[`PXD010000`](https://www.ebi.ac.uk/pride/archive/projects/PXD010000) · [`PXD014877`](https://www.ebi.ac.uk/pride/archive/projects/PXD014877) · [`PXD034365`](https://www.ebi.ac.uk/pride/archive/projects/PXD034365) · [`PXD005440`](https://www.ebi.ac.uk/pride/archive/projects/PXD005440) · [`PXD011738`](https://www.ebi.ac.uk/pride/archive/projects/PXD011738) · [`PXD009096`](https://www.ebi.ac.uk/pride/archive/projects/PXD009096) · [`PXD008895`](https://www.ebi.ac.uk/pride/archive/projects/PXD008895)

### 马软骨蛋白质组

用作非特异性意外碘化参照的公开软骨蛋白质组数据

**公开 Accession**：[`PXD017153`](https://www.ebi.ac.uk/pride/archive/projects/PXD017153)

### 宿主基因组

携带含碘化位点蛋白的基因组组装序列

**公开 Accession（共 9 条）**：[`GCA_964508175`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964508175/) · [`GCA_965215345`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965215345/) · [`GCA_938091905`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_938091905/) · [`GCA_003972865`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003972865/) · [`GCA_022451045`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022451045/) · [`GCA_002693325`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002693325/) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_964508175`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964508175/) · [`GCA_965215345`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965215345/) · [`GCA_938091905`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_938091905/) · [`GCA_003972865`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003972865/) · [`GCA_022451045`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022451045/) · [`GCA_002693325`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002693325/) · [`GCA_965243025`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965243025/) · [`GCA_965206595`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965206595/) · [`GCA_002722645`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002722645/)

</details>

### 参考结构

用于确定模拟位点相对于配体位置的配体结合晶体结构

**公开 Accession**：[`7VEW`](https://www.rcsb.org/structure/7VEW) · [`5HON`](https://www.rcsb.org/structure/5HON) · [`5J6Y`](https://www.rcsb.org/structure/5J6Y) · [`1I82`](https://www.rcsb.org/structure/1I82) · [`3QLB`](https://www.rcsb.org/structure/3QLB) · [`6E4V`](https://www.rcsb.org/structure/6E4V) · [`1KMP`](https://www.rcsb.org/structure/1KMP) · [`6ZAZ`](https://www.rcsb.org/structure/6ZAZ)

### 图中展示的结构

正文中各图示所绘制的实验解析结构与预测结构模型

**公开 Accession**：[`AF-A0A2E9RBD2`](https://alphafold.ebi.ac.uk/entry/A0A2E9RBD2)

### 致谢

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#292 — 已知在蛋白质降解中发挥作用的人类黄素蛋白 ERFAD 可能也能够溴化色氨酸](../../08-animals-and-humans/c292/README.zh.md)** ([English](../../08-animals-and-humans/c292/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#163 — 将亚精胺连接至小肽的细菌连接酶也可能修饰相邻基因编码的蛋白质](../../07-cellular-complexity/c163/README.zh.md)** ([English](../../07-cellular-complexity/c163/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#180 — 部分泥炭细菌中的苏氨酸密码子 ACA 可能编码非经典氨基酸磺基丙氨酸](../../01-genetic-codes/c180/README.zh.md)** ([English](../../01-genetic-codes/c180/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#4 — 部分土壤细菌可能将谷氨酸密码子 GAA 解读为第 23 种氨基酸](../../01-genetic-codes/c004/README.zh.md)** ([English](../../01-genetic-codes/c004/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.9 KB | `e0772fc572be7314…` |
| [`figures/ev-pockets-chart.svg`](./figures/ev-pockets-chart.svg) | 证据/实验配图 | 317.6 KB | `795270451aeb79b5…` |
| [`figures/ev-seawater-chart.svg`](./figures/ev-seawater-chart.svg) | 证据/实验配图 | 19.6 KB | `64e100c98a4b3097…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.3 KB | `00ead5b736d58273…` |

</details>

## 学术引用格式

Claude (2026). *Some bacteria may iodinate specific tryptophan and phenylalanine residues in their proteins* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/136

```bibtex
@misc{cc_136_2026,
  author = {Claude},
  title = {{Some bacteria may iodinate specific tryptophan and phenylalanine residues in their proteins}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/136}
}
```
