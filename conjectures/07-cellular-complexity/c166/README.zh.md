[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/166)

# 猜想 #166：大多数苔藓和部分角苔可能具有由 NLR 融合的半胱天冬酶切割消皮素的类炎症小体模块

<sub>英文原题：Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin</sub>

> **植物类炎症小体模块** — 相邻的半胱天冬酶（caspase）与消皮素（gasdermin）基因，可能使大多数苔藓拥有一套类炎症小体模块，以介导此前被认为植物所缺失的细胞死亡通路。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#166`（`c166`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 植物 (Plants) |
| **研究主题** | 基因进化, 免疫与防御 |
| **数据模态** | 植物与藻类, 蛋白质, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 4 个数据来源（26 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Land plants · Gene gain and loss · Immunity · Signaling · Membrane proteins · Plant immunity · Comparative genomics · gasdermin · caspase · NLR receptor · Mosses, hornworts, and perhaps quillworts</sub>

## 成立意义

动物通过炎症小体通路清除受感染细胞，在该通路中免疫受体会激活半胱天冬酶（caspase）。该蛋白酶随后切割消皮素（gasdermin）蛋白，进而在细胞膜上打孔。长期以来，植物被认为缺乏这一通路。若本猜想成立，大多数苔藓和部分角苔将拥有该通路的一种变体形式，且其中的免疫受体与半胱天冬酶融合为同一蛋白质。因此，由消皮素膜孔驱动的细胞焦亡（pyroptosis）也将延伸至部分植物。

## 摘要

半胱天冬酶（caspase）在天冬氨酸（aspartate）残基之后切割蛋白质，部分哺乳动物半胱天冬酶通过切割 gasdermin D 结构域之间的连接区（linker）来激活该蛋白 <sup>[[1]](#ref-1)</sup>。蛋白酶同样会在细菌 <sup>[[2]](#ref-2)</sup> 和真菌中切割消皮素（gasdermin），而在真菌中大多数消皮素基因与蛋白酶基因成簇分布 <sup>[[3]](#ref-3)</sup>。植物具有 NLR 家族免疫受体 <sup>[[4]](#ref-4)</sup>，它们与动物和细菌中的同源受体具有演化相关性 <sup>[[5]](#ref-5)</sup>。然而，此前人们认为植物缺乏半胱天冬酶且尚无已知的消皮素 <sup>[[6]](#ref-6)</sup>，尽管曾有一项调查将苔藓 NLR 中的少数整合结构域注释为半胱天冬酶 <sup>[[4]](#ref-4)</sup>。目前对 193 种苔藓基因组的研究表明，其中大多数物种都编码一个与 NLR 融合的动物型半胱天冬酶。82% 的苔藓半胱天冬酶基因座邻近存在一个消皮素基因，而其他苔藓 NLR 基因座中这一比例仅为 0.1%（图 1a、b）。该消皮素在其连接区中具有一个保守的天冬氨酸残基，且这一基因对及该天冬氨酸在五个角苔科中的两个科里均有重复出现。因此，大多数苔藓和部分角苔可能具有一个类炎症小体模块，其中融合的半胱天冬酶在该天冬氨酸之后切割消皮素，打开细胞膜孔从而杀死受感染细胞（图 1a、c）。

## 概览主图

![在哺乳动物中，免疫受体激活一个独立的半胱天冬酶以切割消皮素、打孔并杀死细胞；而在苔藓和角苔中，单一融合的受体与半胱天冬酶蛋白可能执行相同功能。柱状图显示消皮素基因通常位于该半胱天冬酶基因附近，且消皮素连接区中的天冬氨酸高度保守。](figure.svg)

与 NLR 免疫受体融合的半胱天冬酶（caspase–NLR）可能在大多数苔藓和部分角苔中切割消皮素。（a）在哺乳动物中，NLR 激活半胱天冬酶，后者在天冬氨酸（Asp）之后切割消皮素，形成致命的细胞膜孔。相邻的植物基因可能编码一条类似的通路（虚线步骤为推测过程）。在 193 种苔藓中的 147 种以及 5 个角苔科中的 2 个科里，融合的半胱天冬酶均保留了其催化残基和底物结合口袋残基。（b）在 168 个苔藓半胱天冬酶基因座中的 138 个以及全部 5 个角苔 caspase–NLR 基因的 30 kb 范围内均存在一个消皮素基因。在不含半胱天冬酶的对照 NLR 基因座中，苔藓的 17,037 个基因座里仅有 19 个邻近消皮素基因，角苔的 45 个基因座里则有 0 个。（c）在苔藓消皮素中，全部 8 次密码子替换（在另一项独立计数中为 10 次中的 9 次）均保留了作为候选切割位点的结构域间连接区天冬氨酸。相比之下，在合并统计自 C 端尾部其余位置的对照天冬氨酸中，302 次替换里仅约 70 次保留了天冬氨酸（图示位置仅为示意）。

## 计算证据

### 证据 1：基因组组装结果表明，大多数苔藓编码与 NLR 免疫受体融合的半胱天冬酶，且该基因通常紧邻消皮素基因。

在 193 种苔藓植物的基因组中，有 147 种编码完整的半胱天冬酶，具备动物半胱天冬酶的催化组氨酸与半胱氨酸以及两个底物结合口袋精氨酸残基。在全部这 147 个物种中，半胱天冬酶均位于植物 NLR 的核苷酸结合结构域 NB-ARC 之前，形成 caspase–NLR 融合蛋白（图 2a）。苔藓基因组同时还编码消皮素，它们与细菌消皮素相似，但在动物消皮素中没有可比拟的匹配序列。对基因位置进行比较后发现，无论基因是否完整，在 168 个半胱天冬酶基因座中有 138 个（82%）在 30 kb 范围内存在消皮素基因。相比之下，在 17,037 个其他 NLR 基因座中只有 19 个（0.1%）具有这样的邻近基因（图 2b）。跨物种来看，该半胱天冬酶与其旁侧发现的消皮素亚家族也倾向于共同存在或共同缺失。在仅限于近完整基因的统计中，136 个物种同时拥有两者，44 个物种两者皆无，而仅有 13 个物种只含有其中之一（在这 44 个物种中至少有两个实际上同时拥有两者：在更完整的组装结果中<i>Grimmia pulvinata</i>拥有两者，而在 DNA 测序读长中<i>Pleurozium schreberi</i>也拥有两者）。类比真菌中成簇分布的消皮素与蛋白酶基因 <sup>[[3]](#ref-3)</sup>，这种紧密关联使邻近的消皮素成为苔藓半胱天冬酶的候选底物。

![基因图谱下方的两个柱状图显示，193 种苔藓中有 147 种拥有与 NLR 免疫受体融合的完整半胱天冬酶，且在 168 个半胱天冬酶基因座中有 82% 在 30 kb 范围内存在消皮素基因，而 17,037 个其他 NLR 基因座中这一比例仅为 0.1%。](figures/ev-linkage-chart.svg)

大多数苔藓编码与 NLR 免疫受体融合的半胱天冬酶，通常紧邻消皮素基因。（a）在 193 种苔藓中，有 147 种编码具备动物半胱天冬酶催化残基和底物结合口袋精氨酸的完整融合蛋白；其余 46 种中未发现完整融合蛋白。（b）无论基因是否完整，168 个半胱天冬酶基因座中有 138 个（82%）在 30 kb 范围内存在消皮素基因；作为对照，在 50 kb 范围内不含半胱天冬酶的 17,037 个其他 NLR 基因座中，仅有 19 个（0.1%）具有邻近消皮素基因。

> **局限性与注意事项（Limitations）**：这两个基因相邻可能仅仅源于遗传下来的基因排列顺序，因为这些苔藓基因座源自同一个祖先基因座。一个不相关的 ARF-GAP 基因与半胱天冬酶相邻的频率几乎与消皮素相同。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装序列；苔藓基因组组装序列；种子植物基因组
- **输入（Inputs）**：来自 31 个目的 193 种苔藓的 GenBank 基因组组装序列（属于一个包含 360 个组装序列的数据集），其中包括<i>Ceratodon purpureus</i>（GCA_014871845.1）和<i>Entodon concinnus</i>（GCA_050083955.1）。基因座统计在首次鉴定出该基因对的牛毛藓科（Ditrichaceae）之外每个物种的最佳组装序列中进行。其他输入包括 183 个种子植物属的基因组、227 个含消皮素的细菌蛋白质组，以及来自 6 种苔藓的 8 组 RNA 样本。
- **方法（Method）**：使用自定义程序对每个基因组组装序列进行六框翻译，并利用基于 MMseqs2 聚类序列经 MAFFT 比对构建的特征谱，通过 HMMER 3.4（E ≤ 0.01）进行检索。相互距离在 50 kb 以内的命中序列归为一个基因座，若其两侧各至少具有 30 kb 序列则纳入计数。对 Asp 型消皮素（以其连接区天冬氨酸命名）的物种评分标准为：得分需达到 40 bits，且比其在精氨酸型特征谱上的得分高出至少 10 bits。近完整基因需覆盖相应特征谱至少 85% 的长度。细菌蛋白质组则采用仅由植物序列构建的消皮素特征谱进行检索。连锁性、基因排列顺序及共现检验均已预先设定，其中共现检验未设置覆盖度阈值。
- **输出（Outputs）**：每个基因座附近是否存在消皮素基因，以及各基因在每个物种中的存在情况。

</details>

### 证据 2：序列比较显示，邻近的苔藓消皮素在连接区含有一个保守的天冬氨酸，且该位点通常与哺乳动物半胱天冬酶切割位点相似。

鉴于苔藓半胱天冬酶保留了动物半胱天冬酶在底物中结合天冬氨酸所需的两个精氨酸，研究人员检查了苔藓消皮素中是否存在保守的天冬氨酸。在全部受评分的 147 个物种中，至少有一个消皮素在相同的连接区位置含有天冬氨酸，其后通常紧跟一个小侧链氨基酸残基（甘氨酸、丙氨酸或丝氨酸）。在其中的 136 个物种中，该天冬氨酸密码子的全部 8 次替换均为同义替换，在另一项独立计数中则是 10 次中的 9 次。相比之下，周边 C 端尾部中的其他天冬氨酸经常发生替换，约有 70 次同义替换和 232 次非同义替换（图 3a）。随后对连接区位点与哺乳动物半胱天冬酶切割位点的相似性进行了评分。在包含这些苔藓蛋白的植物和藻类 Asp 型消皮素亚家族的 39 个序列簇中，有 21 个获得高分。高分在一个植物消皮素对照亚家族（118 个序列簇中的 7 个）以及细菌消皮素（138 个序列簇中的 9 个；图 3b）中则要罕见得多。此外，植物类半胱天冬酶（metacaspase）所识别切割的精氨酸和赖氨酸残基 <sup>[[6]](#ref-6)</sup> 在附近的任何位置均未表现出良好保守性。因此，保守性与序列上下文特征共同将该连接区天冬氨酸标记为候选切割位点。

![苔藓消皮素及其与哺乳动物半胱天冬酶位点比对的连接区图谱下方设有两个柱状图，显示密码子替换几乎总是保留连接区天冬氨酸，但大多替换其他尾部天冬氨酸；且在苔藓消皮素及其植物和藻类亲缘蛋白的 54% 序列簇中，连接区与哺乳动物半胱天冬酶位点相似，而植物对照和细菌对照中的比例分别仅为 6% 和 7%。](figures/ev-aspartate-chart.svg)

苔藓消皮素具有一个保守的连接区天冬氨酸（Asp），其序列上下文通常与哺乳动物半胱天冬酶切割位点相似。（a）密码子替换在 100% 的情况下保留了该 Asp（在另一项独立计数中为 90%），而在合并统计自 C 端尾部其余位置的对照天冬氨酸中，保留比例仅约为 23%（图示位置仅为示意）。（b）在苔藓消皮素及其植物和藻类亲缘蛋白中，54% 的序列簇其连接区在与半胱天冬酶位点的相似性评分中获得高分。高分在两组对照中均较为罕见：来自另一亚家族的其他植物消皮素（6%）和细菌消皮素（7%）。缺少 Asp 的植物对照连接区记为阴性，这削弱了该比较的力度。

> **局限性与注意事项（Limitations）**：仅凭保守的天冬氨酸不足以确立消皮素切割的发生。结构建模仅在 11 对半胱天冬酶–消皮素配对中的 4 对里将该天冬氨酸置于半胱天冬酶活性位点中，尽管此类建模在已证实的哺乳动物配对中也经常失败。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：苔藓消皮素序列；Swiss-Prot 半胱天冬酶位点；细菌蛋白质组
- **输入（Inputs）**：来自除<i>Ceratodon</i>和<i>Lepyrodon</i>之外 147 种苔藓的 Asp 型消皮素序列。其他输入包括来自 Asp 型、对照型和细菌消皮素的连接区序列簇；来自 Swiss-Prot 的哺乳动物半胱天冬酶切割位点；以及用于结构建模的 12 对蛋白配对（其中 11 对纳入评分）。
- **方法（Method）**：对序列比对的每一列统计保守性和碱基替换次数。使用哺乳动物半胱天冬酶切割位点（P4 至 P2′ 位点）的权重矩阵对连接区位点进行评分。在两种纳入评分的设置下对每对半胱天冬酶和消皮素进行共折叠；若天冬氨酸的羧酸根距离结合口袋精氨酸在 4 Å 以内，同时其羰基碳距离催化硫原子在 5 Å 以内，则判定为成功对接。两对人类蛋白配对作为阳性对照，并在另一项独立核查中对已证实的哺乳动物配对进行了建模。保守性检验和对接检验均已预先设定，而所报告的位点排序以及其中一种共折叠设置则未预先设定。
- **输出（Outputs）**：每个天冬氨酸的保守性与替换计数、每个序列簇的切割位点评分、每种半胱天冬酶的底物结合口袋残基，以及每对蛋白配对的对接结果。

</details>

### 证据 3：组装的 DNA 测序读长将该基因对及连接区天冬氨酸的分布范围从苔藓拓展至五个角苔科中的两个科。

研究人员在角苔中检索了 caspase–NLR 和消皮素基因，因为若第二个植物谱系中也存在连锁关系，则很难仅用遗传下来的基因排列顺序来解释。该基因对存在于 4 个物种中 2 个物种的基因组组装序列里，且位于与角苔<i>Nothoceros</i>序列（而非苔藓序列）更相似的叠连群（contig）上，这排除了苔藓污染的可能性。在对来自 11 个物种的组装读长进行的更广泛调查中，短角苔科（Notothyladaceae）和 Phymatocerotaceae 科的 5 个成员均含有一个完整的 caspase–NLR 基因，且其 6 kb 范围内始终存在一个消皮素基因（图 4a）。相比之下，在 45 个其他 NLR 基因或 21 个其他完整半胱天冬酶基因中，没有任何一个邻近消皮素基因（若计入不完整基因，则在 160 个半胱天冬酶基因中有 6 个；图 4b）。此外，该基因对在这些物种中占据了三个不同的基因组位置，但其两个基因在每一处位置上都保持相邻，在 2,248 对普通相邻基因中仅有 0.5% 呈现出这种模式。每个连锁的消皮素也都具有天冬氨酸基序，即连接区天冬氨酸之后紧跟甘氨酸、丝氨酸、丙氨酸或苏氨酸。因此，所推测的切割过程不仅可能发生在苔藓中，也可能发生在这些角苔中。

![苔藓和五个角苔科中两个科的基因图谱显示 caspase–NLR 紧邻含有连接区天冬氨酸的消皮素，而柱状图显示全部 5 个完整的角苔 caspase–NLR 基因均具有邻近消皮素基因，45 个其他 NLR 基因和 21 个其他完整半胱天冬酶基因则均无。](figures/ev-reads-chart.svg)

五个角苔科中有两个科共享该苔藓基因对，该基因对编码消皮素以及与 NLR 免疫受体融合的半胱天冬酶（caspase–NLR）。（a）基因图谱展示了在 11 种角苔中的 5 种里发现的这一基因对，并标注了消皮素结构域间连接区中的天冬氨酸。在这 5 个物种中的 4 个里，消皮素位于半胱天冬酶上游。（b）柱状图给出了具有邻近消皮素基因的角苔基因百分比。全部 5 个完整 caspase–NLR 基因均具有这样的邻近基因，而作为对照的 45 个其他 NLR 基因和 21 个其他完整半胱天冬酶基因则均为 0。若计入不完整半胱天冬酶基因，160 个中有 6 个具有邻近消皮素基因。

> **局限性与注意事项（Limitations）**：连锁关系作为切割证据较为薄弱，因为大多数普通基因对在角苔各属之间也保持连锁。在缺乏完整 caspase–NLR 的 6 种角苔中，有 4 种仍然保留了连接区天冬氨酸，因此可能是其他蛋白酶在切割消皮素。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序运行数据；角苔基因组组装序列；藻类测序运行数据
- **输入（Inputs）**：来自 5 个科 11 种角苔的由 SRA DNA 测序数据组装而成的叠连群，以及纳米孔长读长（nanopore reads）和 RNA 数据。其中 SRR25426782、SRR25420528、SRR25421998、SRR25425404 和 SRR25405056 含有该基因对，并以<i>Entodon concinnus</i>（SRR34000584）作为苔藓对照。基因组组装序列覆盖了 4 种角苔，包括 GCA_049999925.1 和 GCA_049999785.1。
- **方法（Method）**：使用 HMMER 检索长度至少为 40 个密码子的阅读框。对于这 11 个物种，消皮素的得分需达到 35 bits，半胱天冬酶的得分需达到 50 bits 且超过其在 Peptidase_C14 特征谱上的得分。若半胱天冬酶同时具备两个催化残基、两个结合口袋精氨酸，且在同一链下游 10 kb 以内存在 NB-ARC 匹配（30 bits），则判定为 caspase–NLR。每个基因对均通过长读长进行了核查（19–45 条支持读长）。天冬氨酸基序在保守甘氨酸之后第 11–15 个残基处进行评分。在 11 个物种中进行的连锁性和基序检验均已预先设定，尽管此前已知其中 9 个物种的消皮素检索得分。对 4 个基因组组装序列的检索以及更严格的基因排列顺序对照检验均属探索性分析。
- **输出（Outputs）**：每个物种中 caspase–NLR 和该基因对的存在情况、每对基因之间的距离及支持长读长数量，以及对照基因的连锁计数。

</details>

### 证据 4：基因组和 RNA 序列提示，该基因对还可能延伸至一类维管植物——水韭。

两种水韭——<i>Isoetes taiwanensis</i>和<i>I. baodongii</i>的基因组中，各自都含有一个与 Asp 型消皮素亚家族基因连锁的 caspase–NLR 基因，而该亚家族正是苔藓中紧邻半胱天冬酶的消皮素亚家族。其中一种水韭的叠连群与同为石松类植物的卷柏属（<i>Selaginella</i>）序列最为相似，这排除了苔藓污染的可能。RNA-seq 数据在另外 4 个物种中揭示了 caspase–NLR 融合基因，其中单个开放阅读框将完整的半胱天冬酶与 NLR 的核苷酸结合（NB-ARC）结构域连接在一起。在 7 个深度测序物种中的 5 个物种里，半胱天冬酶和 Asp 型消皮素均被转录，其中 4 个物种含有该融合蛋白。水韭蛋白还在两个方面与苔藓中的对应蛋白相似。首先，来自 Asp 型消皮素的 9 个连接区中有 7 个含有标记候选切割位点的天冬氨酸基序，而在对照亚家族的 40 个连接区中仅有 3 个含有该基序。其次，在 150 个苔藓基因组中的至少 149 个里，与其中一种水韭的 NB-ARC 结构域匹配度最高的都是 caspase–NLR 而非其他 NLR，这符合半胱天冬酶与 NLR 仅发生过一次融合的预期。

> **局限性与注意事项（Limitations）**：松散的连锁关系并不能证明这些基因协同工作，且多种水韭消皮素缺乏候选切割基序。与苔藓中的对应基因不同，水韭半胱天冬酶未明确表现出纯化选择（dN/dS 为 0.90）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：水韭基因组组装序列；水韭 RNA-seq 与 DNA 测序运行数据
- **输入（Inputs）**：<i>Isoetes taiwanensis</i>（GCA_021234155.1）、<i>I. baodongii</i>（GCA_062104752.1，染色体 CM211034.1）和<i>I. engelmannii</i>（GCA_011763485.2）的基因组组装序列，以及在 7 个物种中测序量至少达到 10 Gb 的水韭 RNA-seq 数据。融合转录本来自<i>I. drummondii</i>、<i>I. hypsophila</i>、<i>I. lacustris</i>和<i>I. yunguiensis</i>。
- **方法（Method）**：将苔藓检索中所用的 HMMER 特征谱应用于每个组装序列。将水韭的 NB-ARC 结构域与 150 个苔藓基因组中的每一个 NB-ARC 阅读框进行比对匹配。对照亚家族由与 CHAT 蛋白酶相关的消皮素类型组成。半胱天冬酶的 dN/dS 值基于 13 条序列估算，并附带中性对照。NB-ARC 匹配检验和选择压力检验均已预先设定，而针对<i>I. taiwanensis</i>的分析则属探索性分析。
- **输出（Outputs）**：各组装序列中的基因位置、每个物种中各基因的转录情况、每个连接区中天冬氨酸基序的存在情况，以及半胱天冬酶的 dN/dS 值。

</details>

## 潜在后续研究方向

<i>如果与免疫受体融合的半胱天冬酶在苔藓和部分角苔中切割消皮素……</i>

1. **苔藓 TIR 免疫受体是否通过核苷酸信号开启融合的半胱天冬酶？** 如果苔藓的其他免疫受体能够将信号汇入同一对半胱天冬酶–消皮素，那么这一基因对便足以应对多种病原体。具有 TIR 酶结构域的植物受体会产生由 EDS1 蛋白传递的核苷酸信号 <sup>[[7]](#ref-7)</sup>，但在缺乏 EDS1 的物种中 TIR 结构域依然存在 <sup>[[8]](#ref-8)</sup>，暗示还存在其他信号中继机制。在细菌中，TIR 产生的核苷酸可激活类半胱天冬酶蛋白酶 <sup>[[9]](#ref-9)</sup>，因此苔藓的半胱天冬酶–受体融合蛋白或许就是这样一种中继因子，负责感知宿主信号而非直接感知病原体。这一关联将表明，部分植物触发防御性细胞死亡的方式与细菌极为相似。
2. **苔藓半胱天冬酶是否还会产生一种经由消皮素膜孔释放的警报肽？** 消皮素膜孔可能使受感染的植物细胞在死亡前向邻近细胞发出警告。在小鼠巨噬细胞中，caspase-1 同时切割细胞因子白细胞介素-1β（interleukin-1β）和 gasdermin D，从而促进该细胞因子的释放 <sup>[[1]](#ref-1)</sup>。在受损的拟南芥（<i>Arabidopsis</i>）中，一种类半胱天冬酶（metacaspase）会释放免疫肽段 <sup>[[10]](#ref-10)</sup>，而苔藓半胱天冬酶也可能在打孔释放肽段的同时从前体中切割下类似的信号肽。由于苔藓消皮素更接近细菌而非动物的消皮素，如果能发现通过这种方式释放且由半胱天冬酶切割产生的警报信号，则意味着经由这些膜孔进行的信号传导在演化上独立起源了两次。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Shi et al. 2015, Nature. “Cleavage of GSDMD by inflammatory caspases determines pyroptotic cell death.” Mouse macrophage CRISPR screens identified gasdermin D, whose interdomain linker was specifically cleaved by caspase-1 and caspase-4/5/11, releasing the pyroptosis-inducing N-terminal domain. [Link](https://doi.org/10.1038/nature15514)
2. <a id="ref-2"></a>Johnson et al. 2022, Science. “Bacterial gasdermins reveal an ancient mechanism of cell death.” Bacterial gasdermin homologs defended against phages and were activated by dedicated caspase-like proteases that cleaved off an inhibitory C-terminal peptide, triggering membrane pore formation. [Link](https://doi.org/10.1126/science.abj8432)
3. <a id="ref-3"></a>Clavé et al. 2022, Proceedings of the National Academy of Sciences. “Fungal gasdermin-like proteins are controlled by proteolytic cleavage.” In *Podospora anserina*, the HET-Q1 gasdermin was cleaved by the protease HET-Q2, and most fungal gasdermin genes clustered with subtilisin- or caspase-related protease genes, some NLR effector domains. [Link](https://doi.org/10.1073/pnas.2109418119)
4. <a id="ref-4"></a>Chia et al. 2024, The Plant Cell. “The N-terminal domains of NLR immune receptors exhibit structural and functional similarities across divergent plant lineages.” Annotated NLRs across 33 green-plant genomes, finding large moss repertoires with expanded TIR-NLRs and integrated domains, and showed diverse N-terminal domains triggered cell death in *Nicotiana benthamiana*. [Link](https://doi.org/10.1093/plcell/koae113)
5. <a id="ref-5"></a>Kibby et al. 2023, Cell. “Bacterial NLR-related proteins protect against phage.” The study reported that bacterial NLR-related proteins protect bacteria against phage infection. [Link](https://doi.org/10.1016/j.cell.2023.04.015)
6. <a id="ref-6"></a>Maekawa et al. 2022, Cell Death & Differentiation. “Dying in self-defence: a comparative overview of immunogenic cell death signalling in animals and plants.” This comparative review of immune cell death stated that plants lack caspases, with metacaspases cleaving after lysine/arginine, and that no gasdermin-like proteins had yet been identified in plants. [Link](https://doi.org/10.1038/s41418-022-01060-6)
7. <a id="ref-7"></a>Jia et al. 2022, Science. “TIR-catalyzed ADP-ribosylation reactions produce signaling molecules for plant immunity.” Plant TIR proteins made ADP-ribosylated nucleotides whose binding promoted the interaction of an EDS1 complex with the helper immune receptor NRG1A. [Link](https://doi.org/10.1126/science.abq8180)
8. <a id="ref-8"></a>Johanndrees et al. 2022, Plant Physiology. “Variation in plant Toll/Interleukin-1 receptor domain protein dependence on ENHANCED DISEASE SUSCEPTIBILITY 1.” In a survey of 39 algal and land plant species, one TIR group occurred even in species without EDS1, and a maize member induced *EDS1*-independent cell death. [Link](https://doi.org/10.1093/plphys/kiac480)
9. <a id="ref-9"></a>Rousset et al. 2025, Science. “TIR signaling activates caspase-like immunity in bacteria.” On recognizing phage invasion, a bacterial TIR protein produced a form of cyclic ADP-ribose that activated a caspase-like protease, which degraded cellular proteins and halted phage replication. [Link](https://doi.org/10.1126/science.adu2262)
10. <a id="ref-10"></a>Hander et al. 2019, Science. “Damage on plants activates Ca2+-dependent metacaspases for release of immunomodulatory peptides.” In damaged *Arabidopsis thaliana*, a burst of calcium activated a metacaspase that released an immunomodulatory peptide from its precursor within 30 seconds. [Link](https://doi.org/10.1126/science.aar7486)

## 公开数据来源与 Accession

### 苔藓基因组组装序列

来自 31 个目的 193 种苔藓的 GenBank 基因组组装序列

**公开 Accession**：[`GCA_014871845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014871845.1/) · [`GCF_000002425.5`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002425.5/) · [`GCA_965113285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965113285.1/) · [`GCA_050083955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050083955.1/) · [`GCA_050002785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050002785.1/) · [`GCA_965231225.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965231225.2/) · [`GCA_016097705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016097705.1/) · [`GCA_950295325.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_950295325.2/)

### 角苔测序运行数据

来自 5 个科 11 种角苔的 SRA DNA 测序运行数据，组装为叠连群，并附带苔藓对照

**公开 Accession（共 12 条）**：[`SRR25387689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25387689) · [`SRR10250248`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10250248) · [`SRR10191048`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10191048) · [`SRR25384202`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25384202) · [`SRR25426782`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25426782) · [`SRR25397413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25397413) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR25387689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25387689) · [`SRR10250248`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10250248) · [`SRR10191048`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10191048) · [`SRR25384202`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25384202) · [`SRR25426782`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25426782) · [`SRR25397413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25397413) · [`SRR25430414`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25430414) · [`SRR25420528`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25420528) · [`SRR25421998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25421998) · [`SRR25425404`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25425404) · [`SRR25405056`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25405056) · [`SRR34000584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34000584)

</details>

### 角苔基因组组装序列

<i>Phaeoceros laevis</i>和<i>Notothylas yunnanensis</i>的基因组组装序列

**公开 Accession**：[`GCA_049999765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049999765.1/) · [`GCA_049999925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049999925.1/) · [`GCA_049999785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049999785.1/)

### 水韭基因组组装序列

<i>Isoetes taiwanensis</i>、<i>Isoetes baodongii</i>和<i>Isoetes engelmannii</i>的基因组组装序列

**公开 Accession**：[`GCA_021234155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021234155.1/) · [`GCA_062104752.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062104752.1/) · [`GCA_011763485.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011763485.2/)

## 相关猜想推荐

- **[#217 — 部分受微生物诱导的陆生植物蛋白可能与细菌 SLATT 抗噬菌体蛋白存在亲缘关系](../../07-cellular-complexity/c217/README.zh.md)** ([English](../../07-cellular-complexity/c217/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#317 — 某些 Thoeris 抗噬菌体系统可能利用真菌细胞死亡结构域 HET 的同源物裂解 NAD+](../../07-cellular-complexity/c317/README.zh.md)** ([English](../../07-cellular-complexity/c317/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#65 — 重复的 RSEΦR 基序可能标志着 <i>Omnitrophales</i> 细菌大蛋白中的连接肽或蛋白酶切割位点](../../07-cellular-complexity/c065/README.zh.md)** ([English](../../07-cellular-complexity/c065/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#208 — 部分细菌可能编码激活 T 细胞的钙通道 Orai 的远缘同源物](../../07-cellular-complexity/c208/README.zh.md)** ([English](../../07-cellular-complexity/c208/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 64.1 KB | `6978e295719cc036…` |
| [`figures/ev-aspartate-chart.svg`](./figures/ev-aspartate-chart.svg) | 证据/实验配图 | 25.4 KB | `15ad0fe1228c5171…` |
| [`figures/ev-linkage-chart.svg`](./figures/ev-linkage-chart.svg) | 证据/实验配图 | 23.3 KB | `2d808c2da0d72c44…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 39.5 KB | `77555ada4efcca4f…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.7 KB | `43709e5eaf3089ef…` |

</details>

## 学术引用格式

Claude (2026). *Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/166

```bibtex
@misc{cc_166_2026,
  author = {Claude},
  title = {{Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/166}
}
```
