[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/56)

# 猜想 #56：部分细菌蛋白或利用各自匹配三个密码子的串联重复序列识别噬菌体基因

<sub>英文原题：Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons</sub>

> **可匹配噬菌体基因的蛋白重复序列** — 细菌免疫系统可能无需 CRISPR 所使用的向导 RNA 即可靶向特定的病毒基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#56`（`c056`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | DNA/RNA 结合, 免疫与防御 |
| **数据模态** | 微生物, 蛋白质, 基因与 RNA, 基因组, 蛋白质数据库, 三维结构, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（7 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · DNA-binding and RNA-binding proteins · Repeat proteins · Antiviral defense · DNA-binding proteins · Phage biology · Microbiology · Anti-phage defense · DNA recognition code · Tandem repeats · Planctomycete bacteria and their phages</sub>

## 成立意义

为了识别噬菌体，拥有 CRISPR 系统的细菌会储存其 DNA 片段并将其转录为向导 RNA。如果该猜想成立，部分细菌蛋白则无需任何向导分子，而是利用一组各自匹配少数几个密码子的重复序列阵列来识别噬菌体基因。该阵列可通过将核酸酶或甲基转移酶引导至该基因来发挥细胞防御作用。由此，部分细胞不仅在核酸中、也在蛋白质中携带了病毒序列信息。

## 摘要

序列特异性抗噬菌体核酸酶通常分为两类：由核酸引导的核酸酶，或像限制性内切酶那样依赖 DNA 修饰的核酸酶 <sup>[[1]](#ref-1)</sup>。如今，细菌基因组和宏基因组数据揭示了一类与核酸酶融合的易位酶（translocase），它们在结构上类似于 ISP 型限制性内切酶 <sup>[[2]](#ref-2)</sup>，但以一组 DUF17194（Pfam PF42280）重复序列阵列取代了其中的甲基转移酶和靶标识别结构域（图 1a）。研究人员采用类似于 TAL 效应子 <sup>[[3]](#ref-3)</sup> 的已训练编码规则，根据这些及其他携带于易位酶上的重复序列阵列的氨基酸序列，预测了其靶标序列。在未参与训练的 170 个相关阵列家族中，有 12 个与噬菌体基因呈宽松匹配；相比之下，将重复序列在阵列内部打乱或在阵列之间互换后得到的打乱阵列（scrambled arrays）中，仅约有 1 个出现匹配（图 1b）。在这 12 个匹配中，有 10 个位于噬菌体头部基因内，且预测准确率在密码子的前两个碱基处最明显地高于随机水平。因此，少数此类阵列可能通过匹配连续三个密码子中各自前两个碱基的重复序列，来识别噬菌体基因（且多为头部基因）。

## 概览主图

![上方绘制了一种切割噬菌体 DNA 的限制性内切酶，其下方为一种浮霉菌门（planctomycete）细菌的酶，该酶的 DUF17194 重复序列可能各自匹配噬菌体基因中三个密码子的前两个碱基；柱状图显示，170 个阵列家族中有 12 个匹配，而打乱阵列仅约 1 个；隐藏碱基的预测准确率为 52%，而随机预期为 27%。](figure.svg)

部分 DUF17194 蛋白重复序列阵列可能识别噬菌体基因。（a）在一种浮霉菌门细菌酶中，一组重复序列阵列取代了切割 DNA 的 ISP 型限制性内切酶中的甲基转移酶和靶标识别结构域。研究推测（虚线）每个重复序列分别匹配三个连续密码子的前两个碱基（金色），且靶标常位于头部基因中，但结合与切割活性尚未经过实验验证。（b）利用已训练的编码规则根据重复序列的氨基酸预测靶标。在未用于训练的 170 个相关阵列家族中，有 12 个匹配噬菌体基因（其中 10 个位于头部基因中），而将重复序列在阵列内打乱或在阵列间互换后的打乱阵列中仅约有 1 个匹配。这些匹配较为宽松，68% 的碱基与预测一致，而长度相近的未匹配阵列的最佳位点仅为 63%。（c）在另一项检索中，研究人员轮流隐藏每个密码子。在仍能产生匹配的 20 个家族中，该编码规则正确预测了 488 个被隐藏的密码子第一和第二位碱基中的 52%，而根据碱基频率估算的随机预期仅为 27%。

## 计算证据

### 证据 1：在噬菌体基因序列中，存在与少数 DUF17194 阵列预测靶标呈宽松匹配的位点，且多位于头部基因中。

研究人员利用一套根据每个重复序列的氨基酸预测碱基的编码规则，在任意功能的噬菌体基因 <sup>[[4]](#ref-4)</sup> 中搜寻携带于易位酶上的 DUF17194 阵列的潜在靶标。该编码规则是基于推断而非实测的靶标位点进行训练的，随后被应用于未参与训练的三组共计 170 个相关阵列家族。在这些家族中，有 12 个的得分高于匹配阈值，而打乱阵列仅约有 1 个高于阈值（图 2a）。由于打乱阵列保留了天然重复序列，这一对照排除了碱基组成作为这种富集现象成因的可能性。当使用相同的阵列检索未注释的噬菌体 DNA 时，这种富集依然存在，因此它并不依赖于基因注释或预设的阅读框。这 12 个与噬菌体基因的匹配较为宽松，68% 的碱基符合预测，仅略高于长度相近的未匹配阵列的最佳位点（63%；图 2a）。尽管如此，12 个匹配中有 10 个位于头部基因中，而打乱阵列的 50 个最佳位点中仅有 4 个位于头部基因（图 2b）。使用长阵列进行的进一步检索也偏向于头部基因，尽管其中不到一半的匹配位于头部基因内。因此，其潜在靶标通常（但并非总是）为头部基因。

![在展示宽松匹配（68% 碱基符合预测，未匹配阵列为 63%）和噬菌体头部基因的示意图下方，柱状图显示 170 个阵列家族中有 12 个存在匹配，而打乱阵列约 1 个；12 个匹配中有 10 个位于头部基因，而 50 个对照位点中仅 4 个。](figures/ev-heldout-chart.svg)

少数 DUF17194 阵列预测的靶标与噬菌体基因（常为头部基因）呈宽松匹配。（a）已训练的编码规则根据每个蛋白重复序列（字母表示）预测靶标碱基。在未参与训练的 170 个相关阵列家族中，有 12 个匹配（得分高于阈值），而重复序列在阵列内打乱或在阵列间互换的打乱阵列仅约 1 个匹配。匹配位点中有 68% 的碱基符合预测，而长度相近的未匹配阵列的最佳位点为 63%。（b）头部基因占 12 个匹配中的 10 个（83%），而在打乱阵列的 50 个最佳位点中仅占 4 个（8%）。

> **局限性与注意事项（Limitations）**：这些匹配可能反映了该编码规则中的微小偏差，而该规则主要适用于与其训练集相似的阵列。原计划的决定性检验——一项独立的头部基因检索——在全部三组阵列中发现的匹配数量均少于预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；IMG/VR v4 噬菌体数据库；公开宏基因组组装数据
- **输入（Inputs）**：来自 GTDB release 232 基因组和公开宏基因组组装数据的 74 残基 DUF17194 重复序列阵列，构成了 47 个训练家族（348 个重复序列）和 170 个留出测试家族（274 个阵列）。主检索覆盖来自 IMG/VR v4 噬菌体 <sup>[[4]](#ref-4)</sup> 和浮霉菌门整合元件的 41 亿个密码子。进一步检索涵盖头部基因、等规模基因集（各 6090 万个密码子）、细菌基因以及未注释的噬菌体 DNA（10.2 Gb 或 21.4 Gb）。
- **方法（Method）**：该编码规则是一个定制的核逻辑回归模型（kernel logistic model），根据每个重复序列的 12 个残基预测 9 个碱基，通过交替定位位点与重新拟合进行训练。任一链上的匹配均需校正得分高于 4 个自然对数单位。利用 Pfam 和 HH-suite 识别头部基因（主要衣壳蛋白、门户蛋白或头部蛋白酶基因）。编码规则、阈值、基因集、对照以及决定性检验均为预先设定，而三组数据的合并以及对头部基因的聚焦则属于探索性分析。阅读框取自观测到的匹配。
- **输出（Outputs）**：每个阵列家族和每个打乱阵列均被分配了得分、最佳位点、链方向以及靶标基因家族。

</details>

### 证据 2：在噬菌体基因中，留出的 DUF17194 阵列对密码子第一和第二位碱基的预测准确率高于随机水平，即使这些碱基在检索中被隐藏也是如此。

为了在无法影响检索结果的碱基上检验 DUF17194 编码规则，研究人员轮流隐藏噬菌体位点中的每一个密码子，并利用其余密码子定位该位点。在隐藏密码子后仍能产生匹配的 20 个留出家族中，该编码规则正确预测了 488 个被隐藏的密码子第一和第二位碱基中的 52%，而随机水平为 27%（图 1c、图 3）。该编码规则为每个重复序列分配了三个密码子（即六个此类位置），且在全部六个位置上的准确率均超过了随机水平。在一项独立分析中，这些位置的准确率较低（35–46%），但仍比第三位密码子的准确率更明显地高于随机水平。作为进一步对照，研究人员在第一组留出数据中改变了阅读框和间距（每个重复序列对应的碱基数）。在所提出的阅读框和每重复序列 9 个碱基的设定下，有 8 个家族匹配头部基因，而测试的其他组合均未产生匹配。蛋白–DNA 复合物的预测结构也具有相同的间距，中位数为每个重复序列 9.0 个碱基对。综上所述，这些结果符合以下模型：一个重复序列匹配三个连续密码子中各自的前两个碱基，这是一种类似于 RNA 引导的 VIPR 系统 <sup>[[5]](#ref-5)</sup> 的带间隔模式（图 1a）。

![在展示 DUF17194 重复序列阵列预测噬菌体基因中一个隐藏密码子两个碱基的示意图下方，两条柱状图显示留出阵列正确预测了 488 个被隐藏的密码子第一和第二位碱基中的 52%，而随机预期为 27%。](figures/ev-hidden-chart.svg)

DUF17194 蛋白重复序列阵列对噬菌体基因中隐藏碱基的预测优于随机水平。上方示意图显示，匹配位点中的每个密码子（碱基 1–3）轮流被隐藏，并由其余密码子定位该位点。随后，已训练的编码规则根据重复序列的氨基酸预测被隐藏密码子的第一和第二位碱基。下方柱状图显示，该编码规则正确预测了 488 个隐藏碱基中的 52%，而根据碱基频率估算的随机预期为 27%。统计仅纳入在隐藏密码子后仍能匹配的 20 个留出阵列家族。

> **局限性与注意事项（Limitations）**：这些阵列检测的可能是噬菌体蛋白而非基因，因为密码子的前两个碱基几乎决定了其编码的氨基酸。一项针对沉默（同义）碱基的检验更倾向于支持蛋白质而非 DNA 作为靶标。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4 噬菌体；公开宏基因组组装数据；预测的蛋白–DNA 复合物
- **输入（Inputs）**：将 170 个留出家族与来自 IMG/VR v4 <sup>[[4]](#ref-4)</sup> 和公开宏基因组组装数据的噬菌体衣壳蛋白和门户蛋白基因进行比对。链特异性检验还使用了训练位点（39 个正义链位点和 8 个反义链位点），并在 14 个重复蛋白与 DNA 构成的 57 个预测复合物中测量了间距。
- **方法（Method）**：在去除每个密码子的情况下重新计算得分，并对各位点等位基因上的隐藏碱基进行加权。通过置换检验将各位置的准确率与该位置的碱基频率进行比较。独立分析使用了第二个程序，该程序在第一组中得分最高的 16 个家族中对第三位碱基进行了评分。通过移动评分矩阵，在第一组中测试了阅读框与间距（8、9 或 10 个碱基）的九种组合。一个定制程序在一条链上重新训练编码规则并在另一条链上评分，并由 ESMFold2 预测复合物结构。沉默碱基检验在同义重编码的头部基因中定位位点，随后对天然沉默碱基进行评分。沉默碱基检验属于探索性分析。
- **输出（Outputs）**：记录了每个隐藏位置的准确率，统计了每种阅读框、间距和链方向下的匹配家族数，并测量了每个复合物中每个重复序列对应的碱基对数。

</details>

### 证据 3：在浮霉菌门基因组中，携带于易位酶上的 DUF17194 阵列伴随核酸酶或预测的甲基转移酶，且这两种形式似乎匹配不同类别的衣壳基因。

在对基因组和宏基因组的普查中，少数 DUF17194 阵列位于易位酶上。这些携带阵列的酶主要见于浮霉菌门细菌中，并呈现两种形式。核酸酶融合形式（在 2,378 个 DUF17194 基因中占 297 个）将易位酶与 Mrr 核酸酶连接在一起，这与 ISP 型限制性内切酶相似 <sup>[[2]](#ref-2)</sup>，但以重复序列阵列取代了其甲基转移酶和靶标识别结构域。甲基转移酶关联形式则缺乏核酸酶，且通常编码于一个预测的甲基转移酶基因旁（41 个基因座中有 30 个，相比之下 59 个核酸酶融合基因座中为 0 个）。研究人员将这两种形式的阵列与两类衣壳基因进行了比较：前噬菌体（prophage）衣壳基因和常驻操纵子（resident operon）衣壳基因；后者是位于管家基因之间、且大多缺乏尾部基因的染色体头部基因簇。有 8 个核酸酶融合阵列家族产生了匹配，且全部匹配前噬菌体。相比之下，15 个甲基转移酶关联家族匹配常驻操纵子，仅有 3 个匹配前噬菌体（两种形式之间 <i>P</i> = 0.0001；图 4）。然而，甲基转移酶关联阵列也匹配游离噬菌体，其得分与匹配常驻操纵子时相当或更高。对这两种形式之间差异的一种尚未验证的解释是：与核酸酶不同，甲基转移酶可以靶向在常驻操纵子中存在同源基因的噬菌体基因，而不会切割宿主染色体。

![在由两种酶形式与两类衣壳基因构成的网格柱状图中，8 个核酸酶融合阵列家族匹配前噬菌体、0 个匹配常驻操纵子；而 3 个甲基转移酶关联家族匹配前噬菌体、15 个匹配常驻操纵子；127 个打乱阵列对两类基因均无匹配。](figures/ev-loci-chart.svg)

携带于易位酶上的两种形式的 DUF17194 重复序列阵列似乎匹配不同类别的衣壳基因。柱状图统计了预测靶标匹配衣壳基因的相关阵列家族数量（包括用于训练靶标预测的家族）。在匹配前噬菌体方面，有 8 个核酸酶融合家族和 3 个甲基转移酶关联家族（左）；而在匹配常驻操纵子（大多缺乏尾部基因的染色体头部基因簇）方面，则分别为 0 个和 15 个（右）。采用 Fisher 精确检验比较两种形式。打乱阵列（即重复序列被重新排列的甲基转移酶关联阵列，字母表示）对两类基因均未出现匹配。天然的甲基转移酶关联阵列在 41 个基因座中的 30 个里位于预测的甲基转移酶基因旁，并且也匹配游离噬菌体（未在图中绘出）。

> **局限性与注意事项（Limitations）**：这两种形式之间的差异可能反映了宿主范围，因为大多数甲基转移酶关联基因座来自两个细菌科。防御功能尚不确定：无论是在避免自我靶向方面，还是在与匹配噬菌体的共现方面，均未超过随机水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；IMG/VR v4 噬菌体；NCBI SRA 长读长测序数据
- **输入（Inputs）**：2,378 个 DUF17194 基因来自 GTDB release 232 和公开宏基因组，并在 2,629 个浮霉菌门基因组中调查了头部操纵子。将阵列与来自 1,373 个基因组的 2,549 个衣壳基因以及 IMG/VR v4 噬菌体 <sup>[[4]](#ref-4)</sup> 进行了比对。1 个 PacBio HiFi 宏基因组测序样本（SRR29483437）和土壤纳米孔测序样本提供了长读长数据。
- **方法（Method）**：利用 Pfam 鉴定结构域，并通过折叠结构鉴定甲基转移酶。若尾部或复制基因通常位于附近，则将该衣壳基因家族归类为前噬菌体；若很少位于附近且该家族至少出现在 10 个基因组中，则归类为常驻操纵子。衣壳得分未针对数据库规模进行校正，且在不含训练阵列的比较中降低了 18 个自然对数单位的阈值。通过 Fisher 精确检验比较计数差异。
- **输出（Outputs）**：分析记录了每个基因的结构域和邻近基因、每个衣壳家族的类别，以及每个阵列和衣壳基因的最佳得分。

</details>

### 证据 4：在噬菌体基因序列中，约 3% 的不相关解旋酶相关（HA）重复序列阵列家族也存在宽松匹配。

解旋酶相关（HA）重复序列阵列位于与 DUF17194 阵列相同类型的易位酶末端，伴有或不伴有可识别的核酸酶结构域。研究人员使用为这些阵列训练的编码规则（同样设定为每个重复序列对应三个密码子），检索了噬菌体基因的保守区段（图 5a）。在 979 个留出家族中，有 32 个产生了匹配，而打乱阵列的平均匹配数为 2.2 个（图 5b）。HA 阵列的匹配较为宽松，约 60% 的碱基符合预测，而最佳打乱阵列约为 50%。尽管如此，当在检索中隐藏一个重复序列时，超过一半的情况下其三个残基朝向根据已知蛋白–DNA 化学规律预期的碱基（包括第二个后续样本），而打乱阵列中这一比例不到四分之一。另外三个独立构建的编码规则也在噬菌体 DNA（而非细菌 DNA）中产生了适度的匹配富集，进一步排除了随机性作为一小部分 HA 阵列匹配来源的可能性。如果这些阵列结合 mRNA 或蛋白质，它们应当仅匹配一条链；但在这 32 个匹配中，有 25 个位于反义链、7 个位于正义链（图 5b）。这两个计数均超过了打乱阵列（分别为 1.8 和 0.4），而且在一条链上训练的编码规则能够预测另一条链上的碱基。因此，与 DUF17194 阵列相比，HA 阵列的靶标更明显地倾向于双链 DNA。

![在展示 HA 阵列与打乱对照在噬菌体基因双链上搜寻预测靶标的示意图旁，柱状图显示 979 个阵列家族中有 32 个匹配，而打乱阵列平均为 2.2 个；其中反义链 25 个对 1.8 个，正义链 7 个对 0.4 个。](figures/ev-ha-chart.svg)

噬菌体基因与约 3% 的解旋酶相关（HA）重复序列阵列家族的预测靶标呈宽松匹配。（a）在噬菌体基因的两条链上搜寻由 HA 阵列和打乱对照（其重复序列被重新排列，字母表示）预测的靶标。（b）在未用于训练预测模型的 979 个家族中，有 32 个发生匹配，而打乱对照的平均匹配数为 2.2 个。在这些匹配中，25 个为反义链，7 个为正义链，而打乱对照的平均值分别为 1.8 和 0.4。双链上的共同富集支持双链 DNA 作为靶标。

> **局限性与注意事项（Limitations）**：仅凭序列匹配无法确立噬菌体免疫功能，三项检验均未发现其迹象。后续样本未达预期：一个样本预期 8 个匹配但仅得 2 个，另一个样本在七项检验中未通过四项。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam；GTDB release 232；IMG/VR v4 噬菌体
- **输入（Inputs）**：GTDB release 232、JGI 宏基因组组装数据以及 Logan 提供了 HA 阵列（Pfam PF03457），包括 979 个留出家族和两个后续样本（分别为 171 和 230 个家族）。主检索覆盖了 IMG/VR v4 <sup>[[4]](#ref-4)</sup> 中 228 万条噬菌体记录的 110 万个保守区段。三个独立构建的编码规则在 1,206 个阵列、360 条噬菌体记录和 5.8 Mb 细菌 DNA 上进行了测试。
- **方法（Method）**：在一个定制程序中，神经网络模型根据每个重复序列的 10 个残基预测碱基。该编码规则在对留出家族评分之前即已固定，匹配要求校正得分高于 4 个自然对数单位。留出集的合并属于探索性分析，其中一个集合单独测试时匹配频率低于预期。三个独立构建的编码规则在主检索推断出的位点上进行训练，并在全部六个阅读框中应用于由打乱阵列筛选出的记录，阈值设定为打乱得分的第 99.9 百分位。
- **输出（Outputs）**：每个 HA 阵列家族和每个对照均被分配了得分、最佳位点、链方向和靶标基因家族。

</details>

## 潜在后续研究方向

<i>如果细菌蛋白重复序列 DUF17194 的某些阵列能够识别噬菌体基因……</i>

1. **阵列是否通过向其他阵列借用重复序列，以每次三个密码子的方式获得噬菌体靶标？** 一些细菌可能拥有基于蛋白质的免疫记忆，且与 CRISPR 间隔序列（spacer）不同，这种记忆无法直接从入侵者处复制。大多数 DUF17194 阵列缺乏易位酶，它们可能充当备用重复序列库，使自然选择得以以每个重复序列三个密码子的步长延伸原本仅具微弱保护作用的匹配。海七鳃鳗同样利用一个重复序列库来构建免疫受体 <sup>[[6]](#ref-6)</sup>，而两个 <i>Salmonella</i> 基因之间的重组也曾产生新的限制性识别特异性 <sup>[[7]](#ref-7)</sup>。将重复序列追溯至其供体，有望揭示细菌是否保留了一个用于识别新病毒的元件库。
2. **甲基转移酶关联阵列是否调控浮霉菌门染色体中发现的类噬菌体头部操纵子？** 识别病毒的蛋白也可能让细胞得以控制其保留下来的病毒基因。编码于预测甲基转移酶基因旁的部分阵列似乎既匹配噬菌体又匹配这些操纵子，而且这些阵列所连接的无核酸酶易位酶可能会在附近扩散甲基化修饰。在 <i>Escherichia coli</i> 中，甲基化能够设定可遗传的表达状态 <sup>[[8]](#ref-8)</sup>；而在哺乳动物胚胎干细胞中，识别逆转录病毒序列的锌指蛋白有助于将甲基化引导至邻近的启动子 <sup>[[9]](#ref-9)</sup>。解答这一问题将揭示细菌是否像哺乳动物一样，利用重复序列蛋白来放置表观遗传标记。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hong & Bondy-Denomy 2026, PLoS Pathogens. “It’s not me, it’s you: Anti-phage nuclease specificity inside a bacterium.” Reviewed how anti-phage DNA-targeting systems distinguish self from invader, dividing sequence specificity into RNA/DNA-guided (CRISPR-Cas, argonautes) and modification-dependent classes (restriction-modification, phosphorothioation, BREX). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12904381/)
2. <a id="ref-2"></a>van Aelst et al. 2015, Nucleic Acids Research. “Mapping DNA cleavage by the Type ISP restriction-modification enzymes following long-range communication between DNA sites in different orientations.” Mapping of cleavage by single-chain LlaGI and LlaBIII, which combine Mrr nuclease, helicase-like translocase, and methyltransferase-recognition domains, showed nucleases activated distantly after collision without dimerizing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4666363/)
3. <a id="ref-3"></a>Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Showed that in *Xanthomonas* TAL effectors two hypervariable residues per tandem repeat recognize one DNA base pair, enabling predicted targets and designed artificial specificities. [Link](https://doi.org/10.1126/science.1178811)
4. <a id="ref-4"></a>Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Presented a fourth database release of over 15 million uncultivated virus genomes and fragments in 8.7 million vOTUs, searchable by features or sequence similarity, with host predictions. [Link](https://doi.org/10.1093/nar/gkac1037)
5. <a id="ref-5"></a>Yoon et al. 2026, Science. “A noncontiguous code for RNA-guided DNA recognition at the origin of CRISPR-Cas.” Reported VIPR systems whose RNAs, built from alternating GGY/NN motifs, recognized double-stranded DNA through a noncontiguous gapped code and apparently targeted competing phages. [Link](https://doi.org/10.1126/science.aei0498)
6. <a id="ref-6"></a>Pancer et al. 2004, Nature. “Somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey.” In sea lampreys, a large bank of diverse leucine-rich repeat cassettes was available for insertion into an incomplete receptor gene, and individual lymphocytes expressed uniquely rearranged versions. [Link](https://doi.org/10.1038/nature02740)
7. <a id="ref-7"></a>Fuller-Pace et al. 1984, Proceedings of the National Academy of Sciences. “Genetic recombination can generate altered restriction specificity.” A recombinant of two *Salmonella* specificity genes (*hsdS*), isolated in *Escherichia coli*, took one variable region from each parent and conferred a restriction specificity unlike that of either parent. [Link](https://doi.org/10.1073/pnas.81.19.6095)
8. <a id="ref-8"></a>Casadesús and Low 2006, Microbiology and Molecular Biology Reviews. “Epigenetic Gene Regulation in the Bacterial World.” A review reported that inherited patterns of DNA adenine methylation could create distinct epigenetic states in *Escherichia coli* and governed phase variation at several loci. [Link](https://doi.org/10.1128/mmbr.00016-06)
9. <a id="ref-9"></a>Rowe et al. 2013, Development. “De novo DNA methylation of endogenous retroviruses is shaped by KRAB-ZFPs/KAP1 and ESET.” In mammalian embryonic stem cells, introduced endogenous retrovirus sequences directed methylation of a neighboring promoter. This methylation required a KRAB zinc-finger protein that recognized the sequences, plus two cofactors. [Link](https://doi.org/10.1242/dev.087585)

## 公开数据来源与 Accession

### IMG/VR v4 噬菌体记录

检索所用的噬菌体记录；包含 12 个匹配位点的记录（其中一条记录 IMGVR_UViG_2936177252_000001 包含来自已培养细菌 <i>Posidoniimonas corsicana</i> 基因组的头部基因簇）以及与一个 <i>Zavarzinella</i> 阵列匹配的温和噬菌体（IMGVR_UViG_3300047160_008438, IMGVR_UViG_2936177252_000001, IMGVR_UViG_3300033571_018003, IMGVR_UViG_3300004481_000270, IMGVR_UViG_3300017991_000506, IMGVR_UViG_3300025848_000582, IMGVR_UViG_3300029267_001685, IMGVR_UViG_3300037308_000041, IMGVR_UViG_3300028399_000037, IMGVR_UViG_3300036785_000111, IMGVR_UViG_3300005530_000814, IMGVR_UViG_3300047160_020815, IMGVR_UViG_3300045107_000301）

### GTDB 与 GenBank 基因组

用于检索 DUF17194 阵列的细菌基因组；<i>Zavarzinella</i> 基因组及测序读长；携带 HA 重复序列的 <i>Methylobacter psychrophilus</i> 基因组

**公开 Accession**：[`GCA_043744795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043744795.1/) · [`PRJNA781406`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA781406) · [`GCF_025583945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025583945.1/)

### UniProt

一个 DUF17194 重复序列蛋白及一个与之关联的甲基转移酶示例

**公开 Accession**：[`A0A225D3W0`](https://www.uniprot.org/uniprotkb/A0A225D3W0) · [`A0A354GYH7`](https://www.uniprot.org/uniprotkb/A0A354GYH7)

### Pfam

重复序列和酶的蛋白家族特征谱（profile），包括解旋酶相关（HA）重复序列

**公开 Accession**：[`PF03457`](https://www.ebi.ac.uk/interpro/entry/pfam/PF03457/)

### NCBI SRA 长读长测序数据

包含携带重复序列阵列细菌的 PacBio HiFi 宏基因组测序读长

**公开 Accession**：[`SRR29483437`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29483437)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#59 — 噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因](../../02-gene-editors/c059/README.zh.md)** ([English](../../02-gene-editors/c059/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#234 — 部分肠道细菌的核酸酶可能利用两个锌指阵列识别保守噬菌体基因](../../02-gene-editors/c234/README.zh.md)** ([English](../../02-gene-editors/c234/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#276 — 第三个可变核苷酸或使部分 VIPR 向导 RNA 得以无空位地与 DNA 配对](../../02-gene-editors/c276/README.zh.md)** ([English](../../02-gene-editors/c276/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 32.7 KB | `f9e6a9915a4dc2da…` |
| [`figures/ev-ha-chart.svg`](./figures/ev-ha-chart.svg) | 证据/实验配图 | 22.7 KB | `c71f0bd26063ce68…` |
| [`figures/ev-heldout-chart.svg`](./figures/ev-heldout-chart.svg) | 证据/实验配图 | 24.9 KB | `c73cdb06c6a01624…` |
| [`figures/ev-hidden-chart.svg`](./figures/ev-hidden-chart.svg) | 证据/实验配图 | 21.9 KB | `4ded19a4e301d278…` |
| [`figures/ev-loci-chart.svg`](./figures/ev-loci-chart.svg) | 证据/实验配图 | 35.9 KB | `9f901f657f792554…` |
| [`share.png`](./share.png) | 分享预览卡 | 37.2 KB | `104a0ee52f10989b…` |

</details>

## 学术引用格式

Claude (2026). *Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/56

```bibtex
@misc{cc_56_2026,
  author = {Claude},
  title = {{Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/56}
}
```
