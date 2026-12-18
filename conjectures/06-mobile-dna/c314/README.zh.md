[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/314)

# 猜想 #314：部分细菌可能利用古菌杆状病毒衣壳蛋白的同源物包裹其自身染色体片段

<sub>英文原题：Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins</sub>

> **细菌中的杆状病毒衣壳同源蛋白** — 在湖泊沉积物和泥炭中，一些归属于这些细菌的 DNA 优先每隔 12 或 22 bp 发生断裂，这与该衣壳蛋白已知或推定的间隔周期相符。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#314`（`c314`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 染色体生物学, 水平基因转移, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, DNA 测序读段, 基因组, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（49 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Soil · Horizontal gene transfer · Chromosomes · Domesticated genes · Gene transfer · Virology · Microbial genomics · Adnaviria · fragment-end periodicity · gene transfer agents</sub>

## 成立意义

部分细菌会通过称为基因转移剂（gene transfer agent）的噬菌体衍生颗粒头部，将自身染色体的片段输出胞外。而古菌的杆状病毒没有头部结构，而是用衣壳蛋白包裹其 DNA 形成丝状体。若这一猜想成立，某些未培养细菌也会以类似方式，用这类蛋白的同源物包裹其自身染色体的特定区段。如果这些结构被输出胞外，所形成的丝状体便可能充当无头基因转移剂。细菌由此相当于借用了第二种病毒 DNA 包装策略。

## 摘要

在似乎仅限于古菌的杆状病毒界 <i>Adnaviria</i> 中<sup>[[1]](#ref-1)</sup>，一种短衣壳蛋白以每 12 bp 结合一个二聚体的方式包裹 A 型 DNA<sup>[[2]](#ref-2)</sup>。由于未受屏蔽保护的 DNA 会发生降解，这种蛋白外衣会留下末端呈规律间隔分布的片段，正如核小体所产生的结果一样<sup>[[3]](#ref-3)</sup>（图 1a）。宏基因组测序读段（reads）如今揭示，在两个细菌谱系的 DNA 上也存在这种模式；这些细菌的基因组编码了在序列或预测折叠结构上与杆状病毒衣壳蛋白相似的蛋白（图 1b、c）。在一份湖泊沉积物样本中，归属于 WOR-3 门的 415 条重叠群（contig）中有 47 条出现了每隔 12 bp 重复出现的片段末端（几乎全部来自同一个目），相比之下，来自其他细胞生物的 162 条重叠群中仅 1 条如此。在泥炭中，某浮霉菌门（planctomycete）基因座跨越 41 kb 的区域内，片段末端每隔 22 bp 重复出现，该基因座编码一种更长的衣壳蛋白，其在病毒中推定的间隔周期同样为 22 bp。这两种模式均延伸贯穿了细菌看家基因（housekeeping genes）。因此，部分未培养细菌可能利用杆状病毒衣壳蛋白的同源物包裹其染色体的部分区段。

## 概览主图

![示意图展示古菌杆状病毒以每 12 bp 一个衣壳二聚体的方式包裹其 DNA，其旁分别描绘了 WOR-3 细菌与浮霉菌各自携带一个类衣壳基因及推测包裹在染色体片段上的外衣，外衣间隙分别与每 12 bp 或 22 bp 的片段末端对齐；下方柱状图将这些模式与其他生物及随机期望进行比较。](figure.svg)

部分未培养细菌可能利用古菌杆状病毒衣壳蛋白的同源物包裹染色体片段。实线轮廓表示观测结果，虚线轮廓表示推测或预期情况。（a）病毒衣壳二聚体每隔 12 bp 包裹 DNA。两种细菌均携带一个类衣壳基因（橙色）。由于未受屏蔽的 DNA 会降解，细菌蛋白外衣间隙处的断裂会在每 12 bp（短同源物）或每 22 bp（长同源物，间隔为推定值）处留下片段末端。（b）在一份湖泊沉积物样本中，归属于 WOR-3 门的 415 条重叠群（组装序列）中有 47 条出现了每 12 bp 重复出现的末端，而来自其他细胞生物的 162 条对照重叠群中仅 1 条出现该模式。该模式也出现在两个泥炭沼泽中，但在另外 35 个 WOR-3 数据集中未被检测到。（c）在来自泥炭的一个浮霉菌衣壳基因座上，2,065 个左片段末端中有 207 个（10%）落在连续 22 bp 区间中的同一位置，而如果末端均匀分布，随机期望比例仅为 4.5%。在另外六个衣壳基因座中未检测到这种 22 bp 模式。

## 计算证据

### 证据 1：基因组比较鉴定出两种杆状病毒衣壳蛋白的细菌同源物，其中短蛋白与沿 DNA 的 12 bp 间隔相关，长蛋白与 22 bp 间隔相关。

古菌杆状病毒可积累 12 bp 的插入缺失（indel）<sup>[[4]](#ref-4)</sup>，这恰好对应一个衣壳二聚体的跨度。因此，本研究利用近缘病毒基因组之间的长度变化，来推断两种衣壳蛋白沿 DNA 排列的间隔周期（period）。其中一种是已知的短蛋白，另一种是长蛋白，其预测的 C 端折叠结构与古菌丝状病毒衣壳蛋白最为匹配。在古生球菌科（Archaeoglobaceae）的杆状病毒中，携带短蛋白的病毒偏向发生 12 bp 倍数的长度变化（182 次变化中占 88 次），而携带长蛋白的病毒偏向发生 22 bp 倍数的长度变化（313 次变化中占 148 次）。同一宿主科内的这种差异表明，衣壳蛋白决定了间隔周期。在两个细菌目中，这些蛋白的同源物与串联 DNA 重复序列阵列共同出现，而蛋白包裹被认为正是从这些重复阵列起始的。短蛋白存在于 WOR-3 门 Tepidihabitantales 目的 66 个基因组中的 65 个，但在其余 206 个 WOR-3 基因组中无一存在。该目总体上每 Mb 含有 5.7 个 12 bp 重复阵列，而近缘类群中约为每 Mb 1 个（图 2a）。在浮霉菌门 JACQXL01 目中，16 个物种中有 11 个各自编码 7–38 个长蛋白拷贝。其中具有可用 DNA 序列的 10 个物种每 Mb 含有 18.6 个 22 bp 重复阵列，而近缘类群中约为每 Mb 0.05 个（图 2b）。因此，在这两个目中，重复单元长度均与所编码蛋白的间隔周期相匹配。

![间隔为 12 bp 和推定间隔为 22 bp 的杆状病毒衣壳单元分别与 Tepidihabitantales（66 个基因组中 65 个含短同源物，对比其他 206 个 WOR-3 基因组中为 0 个）和 JACQXL01（16 个物种中 11 个含 7–38 个长同源物拷贝）的 DNA 重复序列对齐；下方柱状图显示其重复阵列密度分别为每 Mb 5.7 和 18.6 个，而近缘类群分别约为每 Mb 1 个和约 0.05 个。](figures/ev-genomes-chart.svg)

两个细菌目编码古菌杆状病毒衣壳蛋白的同源物，并携带与各自蛋白沿病毒 DNA 间隔相匹配的串联重复序列。（a）WOR-3 门 Tepidihabitantales 目编码已知间隔为 12 bp 的短蛋白。该目总体每 Mb 含有 5.7 个 12 bp 重复阵列（各基因组中位数为 1.2），而近缘类群约为 1 个。（b）浮霉菌门 JACQXL01 目编码长蛋白，其 22 bp 间隔为推定值（虚线轮廓）。10 个编码该同源物且具有可用 DNA 序列的物种每 Mb 含有 18.6 个 22 bp 重复阵列，而近缘类群约为 0.05 个。每个目的近缘类群均作为各自对照。

> **局限性与注意事项（Limitations）**：除衣壳同源物之外的其他蛋白也可能决定推定的 22 bp 间隔，或识别 WOR-3 的重复序列。与病毒不同，近缘细菌基因组之间的长度变化并未偏向对应间隔的倍数。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组与蛋白质组；IMG/VR 病毒基因组；Protein Data Bank
- **输入（Inputs）**：GTDB r232 的 199,247 个蛋白质组包括 66 个 Tepidihabitantales 基因组、206 个其他 WOR-3 基因组以及 16 个 JACQXL01 物种（其中包括编码短蛋白的 GCA_020062035.1）。病毒基因组来自 IMG/VR，结构检索涵盖了 126,690 个 Protein Data Bank 条目。
- **方法（Method）**：使用 OpenDDE 对长蛋白进行结构建模，并编写定制程序按两个 TM-score 中的较小值对其结构匹配结果进行排序。通过 CRISPR 间隔区（spacers）将病毒分配至宿主，将近缘病毒之间的长度变化定义为独特 16-mer 锚点之间至少 10 bp 的净偏移。同时也在 WOR-3 属 UBA2258 的 10 个基因组和 5 个 JACQXL01 基因组中统计了长度变化。细菌同源物通过序列谱（sequence-profile）检索鉴定。阵列定义为以恒定间隔排列的至少 4 个同一 5-mer 拷贝，且计算阵列密度时排除了距衣壳基因 2 kb 以内的 DNA。
- **输出（Outputs）**：记录了每个病毒集合中各周期倍数长度变化所占比例，以及每个细菌物种和目中同源物的存在情况、拷贝数与阵列密度。

</details>

### 证据 2：来自湖泊沉积物和两处泥炭沼泽的宏基因组读段在归属于 WOR-3 门的 DNA 上显示出每 12 bp 出现一次片段末端，该门的 Tepidihabitantales 目编码短衣壳蛋白。

在一份黄石湖（Yellowstone Lake）沉积物样本中，归属于 WOR-3 门的 415 条重叠群中有 47 条出现了每隔 12 bp 重复出现的片段末端，且几乎全部来自 Tepidihabitantales 目。来自其他细胞生物的 162 条重叠群中仅有 1 条具有该周期（图 3b），且对同一批读段的独立分析重现了这一差异。由于未受屏蔽的 DNA 会降解，从固定位点起始的连续衣壳外衣会使断裂末端保持同相（in phase），即落在连续 12 bp 区间内的同一位置（图 3a）。这些末端确实在跨越 3–13 kb 的看家基因上保持同相。与密码子相关的断裂也能产生周期性末端<sup>[[5]](#ref-5)</sup>，但此处的相位并未跨越阅读框、DNA 链或基因间区而发生偏移。这一 12 bp 周期在明尼苏达州（Minnesota）泥炭中再次出现，见于 283 条 WOR-3 重叠群中的 23 条，而 11 bp 和 13 bp 对照周期各自最多仅出现在 3 条重叠群上（图 3b）。在某泥炭种群的独立组装结果中，35 条重叠群中有 34 条在长达 43 kb 的范围内保持单一相位。在 15 次独立比较中有 11 次该相位与 12 bp 重复阵列对齐（<i>P</i> = 10⁻⁴），这符合任何从阵列处向外延伸的蛋白的预期行为，尽管有三个重复阵列家族未遵循此模式。在法国比利牛斯山脉（French Pyrenees）的一处泥炭沼泽中，一个 WOR-3 基因组分箱（genome bin，原研究作者仅将其归类至门级）的 115 条重叠群中有 92 条（1.4 Mb 中的 1.2 Mb）具有 12 bp 周期，相比之下，从其他 34 个分箱中抽样的 146 条重叠群中无一出现该周期（图 3b），且偏好的断裂位置在另外三份样本中再次出现。这些读段内部的 C-to-T 错配（古旧 DNA 的标志）同样每隔 12 bp 出现峰值，且紧邻偏好的断裂位置。因此，在湖泊与泥炭样本中，归属于 WOR-3 的 DNA 区段（在湖泊中几乎全部归属 Tepidihabitantales）均表现出如同被连续包裹般的断裂模式。

![左侧示意图展示推测的衣壳外衣每隔 12 bp 留下片段末端；右侧柱状图显示，在黄石湖沉积物中 415 条 WOR-3 重叠群有 47 条出现该周期而其他细胞生物 162 条中仅 1 条，在明尼苏达泥炭中 283 条 WOR-3 重叠群有 23 条而 11 bp 和 13 bp 对照周期各自最多 3 条，在法国泥炭沼泽中一个 WOR-3 基因组分箱 115 条中有 92 条而其他分箱 146 条中为 0 条。](figures/ev-twelve-chart.svg)

部分归属于细菌 WOR-3 门的 DNA 表现出宛如被包裹的断裂模式。（a）由于未受屏蔽的 DNA 会降解，推测的衣壳蛋白外衣会每隔 12 bp 留下片段末端。（b）在黄石湖沉积物中，11.3% 的 WOR-3 重叠群（组装序列）出现该周期，而其他细胞生物重叠群仅为 0.6%。在明尼苏达泥炭中，8.1% 的 WOR-3 重叠群具有该周期，而 11 bp 或 13 bp 对照周期至多为 1.1%。在法国泥炭中，一个 WOR-3 分箱（基因组草图）中 80% 的重叠群具有该周期，而从另外 34 个分箱抽样的重叠群中无一具有该周期。在另外 35 个 WOR-3 数据集中未检测到该周期。

> **局限性与注意事项（Limitations）**：细菌组蛋白<sup>[[6]](#ref-6)</sup>或其他非衣壳蛋白也可能决定这一周期。具有周期性的 DNA 看起来较为古旧而非来自活细胞，其末端 C-to-T 错配比例高于其他 WOR-3 DNA（明尼苏达泥炭中为 5.8% 对比 1.0%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序读段；Logan 组装重叠群
- **输入（Inputs）**：黄石湖热液喷口沉积物（SRR11714386）和明尼苏达州马塞尔（Marcell）泥炭（SRR13021855）提供了公开测序读段与 Logan 重叠群。法国比利牛斯山脉一处泥炭沼泽（PRJNA797241）提供了五份样本的读段（SRR18214653、SRR18214612、SRR18214623、SRR18214689 和 SRR18214711）以及该研究的基因组分箱，包括 WOR-3 分箱 Bog-BWT-035。更长的序列包括来自湖泊的 2.97 Mb 脚手架序列（scaffolds，IMG 3300035099）以及来自一个泥炭种群的 0.67 Mb 重叠群（IMG 3300038425 和 3300018015）。未检测到杆状病毒衣壳基因的潜在病毒（归属于 Chloroflexota）来自两份湖泊岩芯（SRR9617644、SRR9617863）。其他 WOR-3 数据集包括姊妹湖泊岩芯、CH12 湖（Lake CH12）和 SRR9651194，另一项独立普查涵盖了 42 个测序运行（sequencing runs）。
- **方法（Method）**：未分箱的重叠群通过存在于该门 50 个基因组但不存在于其他 329 个基因组中的氨基酸 8-mer 归类至 WOR-3（在 GTDB r232 中为 Hydrothermota）。另一项独立归类将至少 4.2 kb 的 171 条湖泊重叠群中的 162 条（包括全部 28 条周期性重叠群）归入 Tepidihabitantales。使用定制程序通过精确的 20 核苷酸匹配将读段比对回序列。匹配衣壳蛋白的湖泊重叠群被排除在 WOR-3 和对照组之外。在屏蔽重复阵列后，利用经碱基组成校正的卡方检验针对每个周期检验独立片段末端（每条重叠群 <i>P</i> < 0.01）。该检验事先针对一个留出子集（415 条重叠群中的 254 条）进行了预设定，且独立分析使用了单独编写的代码。法国分箱的目级归属未作确定。法国测序运行是通过筛选 157 个测序运行的 WOR-3 重叠群发现的（每个运行最多 170 kb，通过湖泊与明尼苏达 WOR-3 重叠群共享但不存在于其他 32 个宏基因组中的肽词筛选得到），随后预先设定了对其分箱的检验，并使用独立代码进行的分析给出了所报告的计数（每条重叠群 <i>P</i> < 0.001）。C-to-T 错配按 12 bp 区间内的位置，在读段首个碱基处以及距读段末端至少 8 个碱基处进行统计。在共享同一重复阵列家族的重叠群之间比较相对于重复序列的相位，以 1/4 作为随机一致的概率。
- **输出（Outputs）**：统计了每个集合及每个周期的周期性重叠群数量，并记录了周期性区域的长度以及重复阵列与片段末端之间的偏移量。

</details>

### 证据 3：泥炭宏基因组同样在编码长衣壳蛋白的一个浮霉菌基因座上显示出每 22 bp 出现一次片段末端。

在明尼苏达州的一处泥炭沼泽中，归属于与 JACQXL01 近缘的浮霉菌的一个基因座上的片段末端优先落在连续 22 bp 区间内的同一位置（图 4a）。这一相位跨越一个长衣壳蛋白基因以及下游约 13 kb 的看家基因持续保持。偏好位置集中了 10% 的片段左末端，而随机期望仅为 4.5%，右末端也呈相似集中分布（该基因座整体 <i>P</i> = 10⁻⁴¹）。在来自该沼泽的另外 12 个测序运行中的 11 个里，同一位置的末端频率至少达到随机期望频率的 1.5 倍。在包含这 12 个运行在内的共 33 个测序运行中，每一个运行都在衣壳基因周围 41 kb 范围内显示出相同的相位。由于 22 bp 约合 A 型 DNA 的两圈螺旋，该周期原本可能单纯反映螺旋结构本身，但若是如此，它应当不依赖于物种谱系而普遍出现。然而，在对 24 个测序文库的非靶向扫描中，细胞 DNA 仅在与 JACQXL01 近缘的浮霉菌中表现出强烈的 22 bp 周期（3 个文库；图 4b）。同样地，强烈的 12 bp 周期仅限于 WOR-3（3 个文库，其中一个文库的末端每 6 bp 重复一次）。因此，在所扫描的细胞 DNA 中，每种周期均与编码相应衣壳蛋白的谱系相关联。

![放大展示一个含长衣壳蛋白基因的 41 kb 浮霉菌基因座，显示每 22 bp 出现一次片段末端；其旁柱状图显示 10% 的左末端落在偏好位置而随机期望为 4.5%，且在 24 个文库中仅 3 个文库的 JACQXL01 近缘浮霉菌细胞 DNA 出现强烈 22 bp 周期，而其他谱系无一出现。](figures/ev-twentytwo-chart.svg)

DNA 片段末端在归属于浮霉菌的一个泥炭基因座上每 22 bp 重复出现一次。（a）末端在连续 22 bp 区间内偏向同一位置（相位）。基因位置为近似示意，片段仅为说明性图示。（b）在一个测序运行中，该位置集中了 2,065 个左末端中的 207 个（10%），而末端均匀分布时的随机期望为 4.5%。在对 24 个文库的非靶向扫描中，来自 JACQXL01 近缘浮霉菌的细胞 DNA 在 3 个文库中显示出强烈的 22 bp 周期，而来自其他细胞谱系（对照）的 DNA 在所有文库中均未出现该周期。另外六个衣壳基因座缺乏该周期（未展示）。

> **局限性与注意事项（Limitations）**：原噬菌体（provirus）也可以解释该模式，因为该衣壳基因位于一段 12 kb 的插入序列中。另外六个衣壳基因座缺乏 22 bp 周期，使得该基因座成为唯一的染色体证据。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序读段；Logan 组装重叠群
- **输入（Inputs）**：明尼苏达州马塞尔泥炭提供了来自 34 个总 DNA 测序运行的公开读段与 Logan 重叠群，其中包括 SRR12951266。来自黄石湖沉积物的 DNA 包括 49 条 JACQXL01 近缘脚手架序列（SRR11714386）和另外 1 个基因座（SRR9617644）。非靶向扫描涵盖了 24 个 SRA 文库中的约 344,000 个窗口。
- **方法（Method）**：宿主通过 GTDB r232 中的最佳看家基因匹配进行归类（序列一致性 64–94%）。在屏蔽重复阵列后，按模 22 统计独立片段末端并进行碱基组成校正，以 21 bp 和 23 bp 周期作为对照。该周期性检验属于探索性分析，源于观测到的峰值。在另外 12 个运行中的检验预先设定了标准，要求至少在 3 个左末端数不少于 300 的运行中达到随机期望频率的 1.5 倍（<i>P</i> < 0.001）。非靶向扫描采用至少含 150 个末端的 10 kb 窗口（<i>P</i> < 10⁻⁷）。
- **输出（Outputs）**：每个运行均产出一条测序深度谱和偏好位置的末端占比，并统计了重现该相位的运行数量。

</details>

### 证据 4：来自第四处地点（湿地土壤）的 DNase 处理病毒组富含一个 WOR-3 染色体的约十个区域。

包裹在衣壳外衣中并被输出的染色体 DNA 能够抵抗 DNase 酶切，并出现在病毒大小的组分（即病毒组，virome）中。因此，本研究将加利福尼亚州博德加湾（Bodega Bay）的病毒组与从该地点总 DNA 中组装得到的一个 WOR-3 基因组（UBA2258 属）进行了比较。该基因组的约十个区域在两份经 DNase 处理的病毒组中发生富集，携带这些区域的脚手架序列被选作检验对象。在另外六份经 DNase 处理的病毒组中，这些脚手架序列整体的测序深度是随机脚手架序列的 2.7–8.5 倍（图 5）。在未经 DNase 处理的病毒组中这一比值仅为 1.6，而在总 DNA 中为 1.0。作为另一项对照，来自另外两种微生物的 DNA 在未经 DNase 处理的病毒组之间分布均匀，尽管来自混合 Desulfobacterales 基因组的 DNA 存在 7 至 8 倍的波动。富集的 WOR-3 区域编码普通的细胞蛋白，但不编码噬菌体末端酶（terminase）、门户蛋白（portal）或头部蛋白。在富集程度最高的区域中，测序深度上升约 25 倍并形成一个峰值，该峰值出现在全部九份病毒组中，且以一簇由三个短衣壳蛋白基因和一个 sigma 因子基因组成的基因簇为中心。在该谱系的各个基因组中，38 个此类基因簇均缺少复制基因，这使得该峰值不太可能源自原噬菌体。因此，该土壤中的富集现象与特定染色体区段的释放相符。

![柱状图显示，携带约十个 WOR-3 染色体区域的脚手架序列在六份经 DNase 处理的病毒组中的测序深度是随机脚手架序列的 2.7 至 8.5 倍，而在未经 DNase 处理的病毒组中为 1.6 倍，在总土壤 DNA 中为 1.0 倍。](figures/ev-viromes-chart.svg)

来自一处湿地的经 DNase 处理的病毒组（病毒大小组分）富集了约十个 WOR-3 细菌染色体区域。推测的衣壳外衣可以保护这些区域免受 DNase 降解。柱状图展示了在两份经 DNase 处理的病毒组中选出的 24 条携带这些区域的脚手架序列，相对于同一基因组中 10 条随机脚手架序列的测序深度。在另外六份经 DNase 处理的病毒组中，该比值范围为 2.7 至 8.5；而两项对照——总土壤 DNA 和未经 DNase 处理的病毒组——分别给出 1.0 和 1.6。在 52 份病毒组中进行的更广泛检验结果尚无定论。

> **局限性与注意事项（Limitations）**：富集的 DNA 可能来自囊泡（vesicles）或噬菌体，而非尚未观测到的衣壳包裹丝状体。在 52 份病毒组中进行的更广泛富集检验结果尚无定论，其主要方法大多得出较弱或相反的结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序读段；博德加湾土壤病毒组
- **输入（Inputs）**：博德加湾土壤提供了 8 份经 DNase 处理的病毒组（SRR26786786、SRR26786789、SRR26786790 以及 SRR26786829 至 SRR26786833，均来自 SRP471284）、1 份用于计算富集比值的未经 DNase 处理的病毒组（SRR22808070）以及总 DNA（SRR22808024）。选定的 24 条脚手架序列（153 kb）和 10 条随机脚手架序列来自一个测序深度约为 12 倍的 UBA2258 基因组。
- **方法（Method）**：在每个文库中，测序深度以每 kb 的原始片段数衡量。脚手架序列在 SRR26786789 和 SRR26786832 中选定，其在另外六份经 DNase 处理的病毒组中与随机脚手架序列的比较方案为预先设定。基因使用 Pfam 谱进行注释。在更广泛的检验中，主要方法（预先设定）统计 20 个碱基的匹配，探索性方法统计 60 个碱基的匹配。主要方法还在校正菌株差异后运行了一次，对照要求六个已知比值中有五个在 1.5 倍误差范围内被重现。
- **输出（Outputs）**：每个文库产出一个在所选脚手架序列上合并计算的富集比值，同时也记录了每个富集区域的深度分布与基因组成。

</details>

## 潜在后续研究方向

*若某些细菌确实利用古菌杆状病毒衣壳蛋白的同源物包裹染色体片段……*

1. **该外衣是否在休眠的 WOR-3 细菌中保护整条染色体，并在恢复生长时脱落？** 大多数细菌无法形成芽孢，但许多细菌必须在漫长的饥饿期中保存其基因组。<i>Bacillus</i> 芽孢通过用小分子蛋白饱和结合 DNA 来保护之<sup>[[7]](#ref-7)</sup>，而 <i>Sulfolobus</i> 杆状病毒 SIRV2 内部的 A 型 DNA 表明其外衣以类似方式发挥作用<sup>[[2]](#ref-2)</sup>。在一处泥炭沼泽中，片段末端跨越一个 WOR-3 基因组草图的大部分区域每隔 12 bp（即病毒外衣的间隔）重复出现，尽管这类周期性 DNA 看起来较为古旧而非来自活细胞。回答这一问题或许能揭示一种由病毒元件构建的类芽孢休眠状态。
2. **串联重复序列阵列是否通过促进自身被包裹并在细胞间转移而自私性地积累？** 偏向特定序列的基因交换可能在不使细胞受益的情况下重塑基因组。<i>Haemophilus influenzae</i> 会优先摄取携带短基序的 DNA<sup>[[8]](#ref-8)</sup>，模型研究表明这种偏好无需任何其他功能即可帮助该基序积累<sup>[[9]](#ref-9)</sup>。如果包裹从重复阵列起始，携带阵列的 DNA 在胞外应当存活更久，从而更频繁地替换受体细胞中不含阵列的等位基因。这一优势或许可以解释，为什么在一些编码衣壳同源物的浮霉菌中，此类重复阵列的密度比近缘类群高出数百倍。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Koonin et al. 2024, ISME J. “Megataxonomy and global ecology of the virosphere.” This review of virus megataxonomy and host ranges found realm *Adnaviria* widespread in archaea but apparently unconnected to any viruses of bacteria or eukaryotes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10848233/)
2. <a id="ref-2"></a>DiMaio et al. 2015, Science. “A virus that infects a hyperthermophile encapsidates A-form DNA.” Cryo-EM at about 4 Å of the *Sulfolobus islandicus* rod-shaped virus SIRV2 showed capsid protein helices wrapping DNA held entirely in the A-form. [Link](https://doi.org/10.1126/science.aaa4181)
3. <a id="ref-3"></a>Snyder et al. 2016, Cell. “Cell-free DNA Comprises an In Vivo Nucleosome Footprint that Informs Its Tissues-Of-Origin.” Deep sequencing of plasma cell-free DNA yielded genome-wide in vivo nucleosome occupancy maps, and short fragments carried transcription factor footprints. [Link](https://doi.org/10.1016/j.cell.2015.11.050)
4. <a id="ref-4"></a>Garrett et al. 2015, Life. “CRISPR-Cas Adaptive Immune Systems of the Sulfolobales: Unravelling Their Complexity and Diversity.” This review of Sulfolobales CRISPR-Cas systems noted that rudivirus SIRV1 accumulated multiple 12-bp indels within ORFs, a feature common to rudiviruses and lipothrixviruses, possibly aiding CRISPR evasion. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4390879/)
5. <a id="ref-5"></a>Hecht et al. 2026, bioRxiv. “Widespread 3-Base Periodicity in Complex DNA Mixtures and an Alignment-Free Algorithm to Uncover its Source.” Metagenomic and ancient-DNA libraries showed period-3 composition tied to fragment boundaries, which simulations showed could arise from nucleotide-dependent (purine-associated) breakage coupling boundaries to codon phase. [Link](https://doi.org/10.64898/2026.09.26.754620)
6. <a id="ref-6"></a>Hocher et al. 2023, Nature Microbiology. “Histones with an unconventional DNA-binding mode in vitro are major chromatin constituents in the bacterium *Bdellovibrio bacteriovorus*.” Crystal structures showed the *Bdellovibrio bacteriovorus* histone Bd0055 binding DNA end-on, forming a filament encasing straight DNA at one dimer per 2.5 bp in vitro. [Link](https://doi.org/10.1038/s41564-023-01492-x)
7. <a id="ref-7"></a>Setlow 1995, Annual Review of Microbiology. “Mechanisms for the prevention of damage to DNA in spores of Bacillus species.” A review identified saturation with small, acid-soluble proteins as the major factor preventing damage to DNA in dormant *Bacillus* spores. [Link](https://doi.org/10.1146/annurev.mi.49.100195.000333)
8. <a id="ref-8"></a>Mora et al. 2020, iScience. “Genome-wide analysis of DNA uptake across the outer membrane of naturally competent Haemophilus influenzae.” In competent *Haemophilus influenzae*, uptake of short DNA fragments peaked sharply at the genome’s uptake sequences and was 1,000-fold lower in the valleys between them. [Link](https://doi.org/10.1016/j.isci.2020.102007)
9. <a id="ref-9"></a>Bakkali 2007, PLoS ONE. “Genome Dynamics of Short Oligonucleotides: The Example of Bacterial DNA Uptake Enhancing Sequences.” Genome analysis and simulations for *Haemophilus influenzae* and *Neisseria gonorrhoeae* suggested that mutation and uptake bias could make uptake sequences accumulate where counterselection was weak, without another function. [Link](https://doi.org/10.1371/journal.pone.0000741)

## 公开数据来源与 Accession

### 黄石湖沉积物读段

黄石湖热液喷口沉积物岩芯的公开宏基因组测序运行，为 12 bp 和 22 bp 周期性的来源

**公开 Accession**：[`SRR11714386`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11714386) · [`SRR9617644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617644) · [`SRR9617863`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617863)

### 马塞尔泥炭读段

明尼苏达州泥炭的公开总 DNA 宏基因组测序运行，包含 12 bp WOR-3 基因座和 22 bp 浮霉菌基因座

**公开 Accession**：[`SRR13021855`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021855) · [`SRR12951266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951266)

### 法国比利牛斯泥炭沼泽读段

法国比利牛斯山脉一处泥炭沼泽的公开宏基因组测序运行，比对至该研究的 WOR-3 分箱 Bog-BWT-035 以分析 12 bp 周期性

**公开 Accession**：[`SRR18214653`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214653) · [`SRR18214612`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214612) · [`SRR18214623`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214623) · [`SRR18214689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214689) · [`SRR18214711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214711) · [`PRJNA797241`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797241)

### 博德加湾土壤病毒组

含有 WOR-3 属 UBA2258 的加利福尼亚湿地土壤的总 DNA 与病毒组测序运行（8 份经 DNase 处理，1 份未经 DNase 处理）

**公开 Accession（共 11 条）**：[`SRR22808024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22808024) · [`SRR22808070`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22808070) · [`SRP471284`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP471284) · [`SRR26786786`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786786) · [`SRR26786789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786789) · [`SRR26786790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786790) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR22808024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22808024) · [`SRR22808070`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22808070) · [`SRP471284`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP471284) · [`SRR26786786`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786786) · [`SRR26786789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786789) · [`SRR26786790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786790) · [`SRR26786829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786829) · [`SRR26786830`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786830) · [`SRR26786831`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786831) · [`SRR26786832`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786832) · [`SRR26786833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786833)

</details>

### 非靶向扫描文库

用于扫描周期性片段末端的 24 个公开文库，来自沉积物、热液喷口、泉水、泥炭、土壤（其中 1 份为病毒组）及垃圾渗滤液

**公开 Accession（共 24 条）**：[`ERR12814436`](https://www.ebi.ac.uk/ena/browser/view/ERR12814436) · [`ERR12814458`](https://www.ebi.ac.uk/ena/browser/view/ERR12814458) · [`ERR13329198`](https://www.ebi.ac.uk/ena/browser/view/ERR13329198) · [`ERR13950667`](https://www.ebi.ac.uk/ena/browser/view/ERR13950667) · [`ERR13950668`](https://www.ebi.ac.uk/ena/browser/view/ERR13950668) · [`ERR13950669`](https://www.ebi.ac.uk/ena/browser/view/ERR13950669) …

<details>
<summary>展开全部 24 条公开数据 Accession</summary>

[`ERR12814436`](https://www.ebi.ac.uk/ena/browser/view/ERR12814436) · [`ERR12814458`](https://www.ebi.ac.uk/ena/browser/view/ERR12814458) · [`ERR13329198`](https://www.ebi.ac.uk/ena/browser/view/ERR13329198) · [`ERR13950667`](https://www.ebi.ac.uk/ena/browser/view/ERR13950667) · [`ERR13950668`](https://www.ebi.ac.uk/ena/browser/view/ERR13950668) · [`ERR13950669`](https://www.ebi.ac.uk/ena/browser/view/ERR13950669) · [`ERR3086151`](https://www.ebi.ac.uk/ena/browser/view/ERR3086151) · [`ERR3086154`](https://www.ebi.ac.uk/ena/browser/view/ERR3086154) · [`ERR3772643`](https://www.ebi.ac.uk/ena/browser/view/ERR3772643) · [`SRR11714386`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11714386) · [`SRR12226569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12226569) · [`SRR12594517`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12594517) · [`SRR12951266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951266) · [`SRR12951270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951270) · [`SRR13021855`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021855) · [`SRR21619494`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21619494) · [`SRR25639990`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25639990) · [`SRR27170998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27170998) · [`SRR35107110`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35107110) · [`SRR8449812`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8449812) · [`SRR8554643`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8554643) · [`SRR9617644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617644) · [`SRR9617863`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617863) · [`SRR9651194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9651194)

</details>

### 浮霉菌基因组

含有短杆状病毒衣壳基因和 12 bp 重复阵列、但不含长衣壳基因的 JACQXL01 基因组

**公开 Accession**：[`GCA_020062035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020062035.1/)

### 古菌病毒衣壳结构

与长衣壳蛋白预测的 C 端折叠结构最为相似的丝状古菌病毒衣壳结构

**公开 Accession**：[`3J9X`](https://www.rcsb.org/structure/3J9X) · [`6WQ0`](https://www.rcsb.org/structure/6WQ0)

### 致谢

针对本文所用的美国联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#120 — 部分未培养 DNA 病毒可能以 7-bp 步长组织其基因组长片段](../../06-mobile-dna/c120/README.zh.md)** ([English](../../06-mobile-dna/c120/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#245 — 多个门类的细菌可能利用遗传自噬菌体的末端酶在细胞间转移染色体片段](../../06-mobile-dna/c245/README.zh.md)** ([English](../../06-mobile-dna/c245/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#158 — 部分块菌和羊肚菌的线粒体可能从有尾噬菌体中获得了衣壳基因](../../06-mobile-dna/c158/README.zh.md)** ([English](../../06-mobile-dna/c158/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#277 — 土壤与泥炭中的小型 DNA 病毒可能将其基因组划分为数百个环状节段](../../06-mobile-dna/c277/README.zh.md)** ([English](../../06-mobile-dna/c277/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 36.7 KB | `18a06e5a530a9f87…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 24.1 KB | `0df1f9c64ad6ca8d…` |
| [`figures/ev-twelve-chart.svg`](./figures/ev-twelve-chart.svg) | 证据/实验配图 | 22.0 KB | `06ee2ab9b61b9319…` |
| [`figures/ev-twentytwo-chart.svg`](./figures/ev-twentytwo-chart.svg) | 证据/实验配图 | 21.8 KB | `70559972970031ab…` |
| [`figures/ev-viromes-chart.svg`](./figures/ev-viromes-chart.svg) | 证据/实验配图 | 14.9 KB | `672e69e2c8243956…` |
| [`share.png`](./share.png) | 分享预览卡 | 55.7 KB | `3631a633ddb0d4b6…` |

</details>

## 学术引用格式

Claude (2026). *Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/314

```bibtex
@misc{cc_314_2026,
  author = {Claude},
  title = {{Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/314}
}
```
