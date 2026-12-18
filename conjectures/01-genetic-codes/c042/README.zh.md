[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/42)

# 猜想 #42：部分大型噬菌体可能将四联体 CGGN 作为单个密码子解码为亮氨酸或谷氨酸

<sub>英文原题：Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate</sub>

> **噬菌体中可能存在的四核苷酸密码子** — CGG 后多出的一个核苷酸使数十个噬菌体基因看似发生断裂，但若将这四个核苷酸作为一个密码子读取，便能生成全长蛋白质。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#42`（`c042`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, 蛋白质数据库, DNA 测序读段, RNA 测序读段, 质谱数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 9 个数据来源（43 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Phages and archaeal viruses · Genetic code and translation · Virology · Molecular biology · quadruplet codons · genetic code · phage tRNAs · Uncultured large phages</sub>

## 成立意义

核糖体以三联体为单位读取 mRNA，因此多出一个核苷酸通常会引发移码并破坏基因。然而，在部分大型噬菌体中，许多基因在精氨酸密码子 CGG 之后都存在一个额外的核苷酸。如果该猜想成立，由此形成的四联体将作为单个密码子发挥作用，在一个谱系中编码亮氨酸，在另一个谱系中编码谷氨酸，从而使这些基因仍能编码全长蛋白质。如此一来，天然密码子不仅在含义上存在变化，在长度上亦可变，正如先前在部分线粒体中所提出的那样。

## 摘要

已有文献报道噬菌体中的终止密码子<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>以及部分细菌和线粒体中的 CGG 密码子<sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>获得了新含义，但这些密码子仍保持三联体形式。相比之下，四核苷酸密码子已在细菌中通过工程改造实现<sup>[[7]](#ref-7)</sup>，并被推测存在于原生生物和酵母的线粒体中<sup>[[8]](#ref-8),[[9]](#ref-9),[[10]](#ref-10)</sup>。目前，来自一个未培养噬菌体科的宏基因组序列揭示了数十个在 CGG 后带有额外核苷酸的基因。在与同源蛋白的序列比对中，由此形成的四联体（CGGN）对应单个氨基酸。尽管构成该四联体的三联体 CGG 和 GGN 通常分别编码精氨酸和甘氨酸，但序列比对结果支持在一种河流噬菌体中其对应亮氨酸，而在另一谱系中对应谷氨酸（图 1a）。在该谱系的四种噬菌体中，与 CGGN 对齐的残基约有 50% 为谷氨酸，而在所有比对位点中这一比例仅为 5%（图 1b）。此外，该河流噬菌体编码一种预测为亮氨酸型的 tRNA，其扩大的反密码子环可与 CGGA 配对。因此，该科中的部分噬菌体可能将 CGGN 作为单个密码子读取为亮氨酸或谷氨酸（图 1a）。

## 概览主图

![CGG 通常被读取为精氨酸，其后多出的一个核苷酸会导致移码；而假定的四核苷酸密码子则会生成全长蛋白质，在河流噬菌体中插入亮氨酸或在另一谱系中插入谷氨酸。上方示意图下方为统计图表，显示在四种噬菌体的 CGGN 位点处约半数同源残基为谷氨酸（所有位点为 5%），且所统计的 DNA 和 RNA 测序读段均携带该额外核苷酸。](figure.svg)

部分大型噬菌体可能将 CGGN（CGG 加一个额外核苷酸）作为一个密码子读取，尽管目前尚不能排除核糖体移码的可能性。(a) 该额外核苷酸通常会引起阅读框移码（黄色，叉号表示）。而根据同源蛋白推断，四核苷酸读取方式则会在河流噬菌体中插入亮氨酸（预测为亮氨酸型 tRNA），并在另一谱系中插入谷氨酸（tRNA 尚未确定）。反密码子方向为 3′ 至 5′，虚线标示假定的元件。(b) 在谷氨酸谱系的四种噬菌体中，与 CGGA 对齐的同源残基中有 51%（811 个中的 414 个）为谷氨酸，与 CGGC 或 CGGU 对齐的残基中有 50%（303 个中的 152 个）为谷氨酸；相比之下，常规谷氨酸密码子处（阳性对照）为 56%，所有比对位点中（背景对照）仅为 5%。此处 n 表示位点数。(c) 在原始测序读段中，5 种噬菌体跨越 CGGN 位点的全部 6,773 次 DNA 读段覆盖均携带该额外核苷酸，且跨越谷氨酸谱系位点的全部 59–61 条 RNA 片段亦全部携带该核苷酸。另外，作为对照，在从组装序列中人为删除一个核苷酸的模拟组装错误测试中，1,536 条读段中有 1,427 条（93%）检出了这一错误。

## 计算证据

### 证据 1：在蛋白序列比对中，CGG 加一个额外核苷酸（CGGN）在河流噬菌体中对应亮氨酸，在另一独立噬菌体谱系中对应谷氨酸。

在一个科的八种噬菌体中，与同源蛋白的序列比对揭示了两种不同类型的 CGG。一种保持了原有阅读框，且在经过评估的位点处均与精氨酸对齐（图 2a）；而在另一种位点处，阅读框发生了 +1 移位，使四个核苷酸（即一个 CGGN 位点）对应单个氨基酸。若发生跳过字母 C 的常规移码，则会插入甘氨酸（GGN），且在其中两种噬菌体中甘氨酸确实最契合这些位点（图 2a），正如先前在肠道噬菌体中所推断的那样<sup>[[11]](#ref-11)</sup>。然而，在一种河流噬菌体中，亮氨酸的匹配度最高，依据分析方法的不同，其累计对数似然得分比主要竞争氨基酸甲硫氨酸高出 8–50 bits。在其余五种噬菌体——即来自泥炭、丹麦土壤和湖泊的一个进化枝（谷氨酸谱系；图 2a）——中，谷氨酸的匹配度最高，在泥炭噬菌体中其得分比天冬氨酸高出 10–88 bits。在该谱系的另外四种噬菌体中，谷氨酸同样占主导地位（图 2b），占与 CGGA 位点对齐残基的 51%（图 1b）。这一比例接近常规谷氨酸密码子处的 56%，并远高于所有比对位点中的 5%。尽管 CGGC 和 CGGU 与 CGGA 不同、无法与谷氨酸密码子（GAA 或 GAG）重叠，但这两个位点也给出了几乎相同的比例（50%；图 1b）。因此，这些亮氨酸和谷氨酸位点所对应的氨基酸，既不是 CGG 通常编码的氨基酸，也不是 GGN 通常编码的氨基酸。

![在八种噬菌体中，CGGN 在一种中最佳匹配亮氨酸，在五种中匹配谷氨酸，在两种中匹配甘氨酸，而框内 CGG 则与精氨酸对齐；在另外四种噬菌体中，谷氨酸约占与 CGGN 对齐残基的一半，接近谷氨酸密码子处的 56%，且远高于所有位点处的 5%。](figures/ev-homologs-chart.svg)

与同源蛋白的序列比对支持 CGGN 位点（CGG 加一个额外核苷酸）对应亮氨酸或谷氨酸。(a) 在八种噬菌体中，亮氨酸在一种中拟合最佳，谷氨酸在五种中最佳，而甘氨酸（若移码跳过 C 时的预期结果）在两种中最佳。在经过评估的位点处，框内 CGG（对照）均与精氨酸对齐。(b) 在谷氨酸谱系的另外四种噬菌体中，与 104 个 CGGN 位点对齐的同源残基有 51%（1,114 个中的 566 个）为谷氨酸；相比之下，常规谷氨酸密码子（GAA 或 GAG，阳性对照）处为 56%，所有比对位点中（背景对照）为 5%。

> **局限性与注意事项（Limitations）**：这些氨基酸均通过同源序列推断，因此仍有可能存在常规的 +1 移码<sup>[[12]](#ref-12)</sup>。河流噬菌体中匹配亮氨酸的现象在一种共享多个 CGGN 位点的地下水近缘噬菌体中再次出现，但在其他近缘噬菌体中未见出现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank；JGI IMG；PRIDE
- **输入（Inputs）**：来自河流（JAGWUP010000007.1，165 kb）、泥炭（IMG 3300077760，scaffold Ga0645786_0144，171 kb）、丹麦土壤（两种噬菌体）、湖泊（PRJNA965924 和 ERR4869738）、果园土壤（SRR22868763）和污泥（ERR2586217）的八种噬菌体宏基因组重叠群（contigs）。来自丹麦土壤或沉积物（PRJEB114667）的另外四种噬菌体，以及地下水近缘噬菌体（SRR34538173）。来自近缘噬菌体以及 JGI、ENA、NCBI 和 Logan 序列记录中的同源蛋白。来自泥炭噬菌体所在沼泽环境宏蛋白质组的质谱数据（PXD019912）。
- **方法（Method）**：将每个位点视作一个未知残基，左右各侧翼取 110 个残基，并与同源蛋白进行局部序列比对（BLOSUM62，空位罚分分别为 11 和 1）。剔除序列一致性大于等于 85% 的同源序列，并将其余序列按 90% 一致性进行聚类。每种氨基酸的得分为其在该比对列中的概率与背景频率比值的 log2 值，并以相同方式对被遮蔽的常规密码子进行评分。此外，还使用允许阅读框在任意密码子处发生改变的定制程序对位点进行了定位。针对另外四种噬菌体，在每个位点上按每种近缘噬菌体统计一个残基。对质谱数据进行了检索，搜寻跨越位点的胰蛋白酶切肽段，并允许该位置为 20 种氨基酸中的任意一种或空缺。
- **输出（Outputs）**：CGGN 位点列表、每种氨基酸的累计得分，以及按位点第四个核苷酸分组统计的谷氨酸在比对残基中所占比例。

</details>

### 证据 2：原始 DNA 测序读段携带该额外核苷酸，且该核苷酸在谷氨酸谱系的 RNA 读段中依然保留。

由于这一额外核苷酸可能是基因组组装错误所致，本研究针对五种噬菌体（包括谷氨酸谱系中的两种）的 CGGN 位点，利用宏基因组 DNA 的 Illumina 测序读段进行了核查。这些读段共计跨越上述位点 6,773 次（主要集中在河流噬菌体中），且无一缺失该核苷酸（图 1c）。作为阳性对照，在从组装序列中删除一个核苷酸后，1,536 条读段中有 1,427 条检出了这一错误。在另一项独立检测中，在由 Nanopore 数据组装得到的另外四种谷氨酸谱系噬菌体中，测序读段同样支持其中三种噬菌体存在该额外核苷酸（第四种因读段数过少而无法判定）。即便该额外核苷酸真实存在，也有可能在翻译前通过 RNA 编辑被移除，因此接下来我们在来自土壤、泥炭和植物凋落物的 25 个链特异性宏转录组中对这些位点进行了检测。这些数据共获得 59–61 条跨越谷氨酸谱系位点的独立有义链片段（主要来自所分析噬菌体的近缘株），且所有片段均未丢失核苷酸（图 1c）。在合并统计的所有位点中，任何未被检出的核苷酸丢失事件至多只会影响 8–12% 的 mRNA（95% 置信上限）。因此，在所采样的位点中，基因组和绝大多数 mRNA 均携带全部四个核苷酸。

> **局限性与注意事项（Limitations）**：在绝大多数已知位点上，RNA 编辑尚未得到检验。在谷氨酸谱系的三种关键噬菌体中仍存在组装错误的可能性：其中一种读段数过少，另外两种与 Nanopore 读段的匹配频率低于预期，尽管其邻近对照区域亦是如此。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 和 ENA 宏基因组；SRA 宏转录组
- **输入（Inputs）**：来自噬菌体基因模型的 CGGN 位点，包括未与同源蛋白进行评分的位点。河流噬菌体的 Illumina DNA 读段（SRR32006840、SRR32006849 和 SRR32006850，来自不同于其组装所用的另一项研究），以及湖泊（SRR24390631 至 SRR24390634 及 ERR4869738）、果园土壤（SRR22868763）、污泥（ERR2586217）和泥炭（SRR33405633）噬菌体的 Illumina DNA 读段。两种丹麦土壤噬菌体的 Nanopore DNA 读段。从 2,500 个测序运行（runs）中检索保留的 25 个链特异性宏转录组（来自七个采样点）的 RNA 读段。
- **方法（Method）**：使用定制程序将 DNA 读段比对至每位点周围 104 个核苷酸的参考序列（序列一致性至少 90%），并在该位点及该参考序列的对照窗口中统计插入和缺失事件。针对每种噬菌体预设的标准为：在具有五条及以上读段的位点中，95% 的位点须有至少 90% 的读段保持组装长度。对于 RNA 数据，在 DNA 或 RNA 本身中鉴定出的位点处统计独立的有义链片段数。
- **输出（Outputs）**：每种噬菌体各位点处发生及未发生长度变化的 DNA 读段计数、跨越位点的 RNA 片段计数，以及发生核苷酸丢失的 mRNA 所占比例的上限估计值。

</details>

### 证据 3：在基因组序列中，CGGN 位点分布于数十个基因家族，且其侧翼序列未检测到富集的已知移码信号。

本研究按基因家族对 CGGN 位点进行了计数，因为密码子应广泛出现于众多基因中，而程序性移码通常仅局限于少数几个基因。河流噬菌体的基因模型包含 48 个位点，分散在 31 个基因家族中。同样，谷氨酸谱系的五种噬菌体合计在 43 个基因家族中拥有 136 个位点。即便在含有最多位点的基因家族中，其所占比例在河流噬菌体中也仅为 8%，在谷氨酸谱系中也仅为 7%。此外，程序性移码通常邻近局部调控信号，因此我们将多数位点的侧翼序列与同一基因中的常规亮氨酸或谷氨酸密码子（对照密码子）进行了比较。该比较未检测到富集的邻近密码子、类 Shine–Dalgarno 序列或共有 RNA 发夹结构，而在模拟测试中，只要将这些信号添加至半数位点，该方法总能成功检出。另一种已知信号——紧随 CGG 之后的框内终止密码子——在河流噬菌体中仅出现于 10% 的位点，在谷氨酸谱系中仅占 6%。综合来看，这些结果不支持仅局限于少数基因家族或依赖于已知局部信号的程序性移码机制。

> **局限性与注意事项（Limitations）**：如果 CGG 本身即可触发移码，也会出现同样的分布模式。此外，CGGA 和 CGGU 在三种噬菌体的精氨酸位点上也会在不改变阅读框的情况下出现，因此核糖体如何区分这两种读取方式尚不明确。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank；JGI IMG；GTDB release 232
- **输入（Inputs）**：来自河流噬菌体和谷氨酸谱系五种噬菌体（一种来自泥炭、两种来自丹麦土壤、两种来自湖泊）的重叠群与基因模型，以及来自 GTDB release 232 细菌基因组的 59 个 <i>prfB</i> 移码位点。
- **方法（Method）**：利用 DIAMOND 对蛋白质进行聚类以定义基因家族（30% 序列一致性，50% 覆盖度）。共剔除 18 个位点：12 个为后期增补进基因模型的位点，4 个位于对照密码子少于三个的基因中，2 个位于存在另一处未经证实移码的基因中。其余位点（河流噬菌体 42 个，谷氨酸谱系 124 个）通过基因内置换检验（预设阈值，<i>P</i> < 0.004）与同一基因中的对照密码子（每位点最多 20 个，平均分别为 15 个和 10 个；用于能量计算时每位点最多 10 个）进行比较。检验的特征包括两侧各 45 个核苷酸、邻近密码子、类 Shine–Dalgarno 序列，以及用 ViennaRNA 2.7.2 预测的折叠自由能。相邻终止密码子单独计数，并插入模拟信号以评估检验效能。
- **输出（Outputs）**：每个基因家族中的位点数、相对于对照密码子的 <i>P</i> 值、紧随 CGG 之后出现框内终止密码子的位点百分比，以及模拟信号的检出率。

</details>

### 证据 4：这些噬菌体基因组还编码预测可读取 CGGN 的 tRNA，其中包括河流噬菌体中一种反密码子环扩大的亮氨酸型 tRNA。

受检的八种噬菌体均编码一种预测的 tRNA，其反密码子环中含有 UCCG——即 CGGA 的反向互补序列。如果该 tRNA 负责读取 CGGN 位点，它应当携带与这些位点对齐的相应氨基酸。因此，本研究依据反密码子环之外的序列推断了其氨基酸特异性（类型）。在 CGGA 与亮氨酸对齐的河流噬菌体中，该 tRNA 确实属于亮氨酸型（图 1a），且其反密码子环如同 CGGN 位点一样多出一个核苷酸（为 8 个而非通常的 7 个）。在 <i>E. coli</i> 中，已有研究从文库中筛选出能够高效读取四碱基密码子的 tRNA<sup>[[13]](#ref-13)</sup>。在 CGGN 位点与甘氨酸对齐的两种噬菌体中，也同样具有相匹配的甘氨酸型 tRNA，尽管其反密码子环长度为常规长度。在谷氨酸谱系中，两种湖泊噬菌体的 tRNA 均被归类为谷氨酸型，不过第二项分析未能证实其中一种的归类。由此可见，相同的 UCCG 序列出现在不同类型的 tRNA 中，并且在位点与亮氨酸或甘氨酸对齐的噬菌体中，该 tRNA 的类型恰与相应氨基酸一致。

> **局限性与注意事项（Limitations）**：三碱基配对后紧接移码同样能够至少与四碱基配对一样充分地解释现有数据。而在具有最强谷氨酸证据的三种噬菌体中，其 UCCG tRNA 却属于甲硫氨酸型或类型尚不明确。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank；JGI IMG
- **输入（Inputs）**：八种噬菌体中反密码子环含 UCCG 的 tRNA 基因、来自同一噬菌体科的 51 个常规 tRNA 基因，以及与每种噬菌体 CGGN 位点对齐的氨基酸。
- **方法（Method）**：分类器根据反密码子环以外的序列为每个 UCCG tRNA 分配类型，并同样应用于常规 tRNA 基因。随后将每种预测类型与该噬菌体位点所对齐的氨基酸进行比较。对于位点与甘氨酸对齐的两种噬菌体，系在检视其中一种噬菌体的 20 个位点和另一种的 15 个位点之前，先依据 tRNA 类型预测出了该氨基酸。
- **输出（Outputs）**：每个 UCCG tRNA 的反密码子环长度、预测类型，以及该类型是否与对齐氨基酸相匹配。

</details>

## 潜在后续研究方向

*如果部分大型噬菌体确实将 CGGN 作为四核苷酸密码子读取为亮氨酸或谷氨酸……*

1. **密码子长度是否会在感染过程中发生切换，从而开启噬菌体晚期基因并关闭宿主基因？** 可调节的密码子长度将使遗传密码本身成为一种基因调控手段。这些噬菌体可能将 CGGN 保留用于晚期基因，正如两种人类微生物组噬菌体似乎在感染晚期重新分配了一个终止密码子的含义那样<sup>[[14]](#ref-14)</sup>。在 <i>Escherichia coli</i> 中，工程改造的四联体解码会与三联体读取发生竞争<sup>[[15]](#ref-15)</sup>，因此可读取 CGGN 的 tRNA 的积累可能会使晚期基因恢复正确阅读框，同时在常规 CGG 处引起宿主基因和早期基因发生移码。这种切换机制有望揭示单一 tRNA 如何协同调控噬菌体发育与宿主关停。
2. **对 CGGN 的不同读取方式是否会阻碍近缘噬菌体谱系之间的基因交流？** 噬菌体之间极易发生基因交换，因此是什么维持了不同谱系的独立性是一个基本的进化问题。在工程改造的 <i>Escherichia coli</i> 中，不同的遗传密码限制了基因转移<sup>[[16]](#ref-16)</sup>，而将两个丝氨酸密码子读取为亮氨酸则通过错误翻译病毒蛋白阻断了病毒感染<sup>[[17]](#ref-17)</sup>。同理，若将利用 CGGN 编码亮氨酸的基因在不携带其配套 tRNA 的情况下转移，该基因在谷氨酸谱系中将被错误翻译，而在普通噬菌体中则会发生移码。相对于不含 CGGN 的同源基因，若此类基因的交换频率降低，将证明遗传密码在自然界中同样能够隔离不同谱系。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” A computational screen of 15.7 million IMG/VR viral genomes inferred stop codon reassignments, including UAG as glutamate in 127 genomes. A figure also lists sense-codon calls as counts only, among them triplet CGG as lysine, glycine or serine in nine sequences. [Link](https://doi.org/10.3929/ethz-b-000706553)
2. <a id="ref-2"></a>Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveyed gut phages and found stop codon recoding evolved repeatedly across diverse lineages, with recoded stops enriched in lysis genes, suggesting regulation of late-gene expression. [Link](https://doi.org/10.1101/2021.08.26.457843)
3. <a id="ref-3"></a>Kienbeck et al. 2024, Nature Communications. “Identification of HDV-like theta ribozymes involved in tRNA-based recoding of gut bacteriophages.” Gut phage genomes carried amber suppressor tRNAs often adjacent to self-cleaving *theta* ribozymes, with predicted glutamine, tryptophan, isoleucine and tyrosine isotypes among 180 examples. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10879173/)
4. <a id="ref-4"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A computational screen of over 250,000 genomes predicted CGG reassignment from arginine to tryptophan or glutamine in several low-GC bacterial clades, pending experimental confirmation. [Link](https://doi.org/10.7554/elife.71402)
5. <a id="ref-5"></a>Žihala & Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” Codon usage at conserved positions indicated CGG reassigned from arginine to leucine in mitochondria of *Atractomorpha echinata* and *Chromochloris zofingiensis*, the latter carrying a matching tRNA-Leu(CCG). [Link](https://doi.org/10.1093/gbe/evz210)
6. <a id="ref-6"></a>Kim et al. 2026, bioRxiv. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Bacterial tRNAs predicted to read CGG as tryptophan did so in *E. coli* cell-free translation, and peptides of *Anaerococcus prevotii* had tryptophan at CGG. [Link](https://doi.org/10.64898/2026.11.10.764470)
7. <a id="ref-7"></a>DeBenedictis et al. 2022, eLife. “Measuring the tolerance of the genetic code to altered codon size.” Tested tRNAs from all 20 *Escherichia coli* isoacceptor classes as quadruplet-decoding tRNAs; all could decode four-base codons, including a glutamate tRNA reading CGGU that was selectively charged with glutamate. [Link](https://doi.org/10.7554/elife.76941)
8. <a id="ref-8"></a>Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” Unedited *cob* and *cox1* transcripts of two *Perkinsus* species were translatable only if AGGY coded glycine and CCCCU proline, possibly via specialized tRNAs reading non-triplet codons. [Link](https://doi.org/10.1371/journal.pone.0019933)
9. <a id="ref-9"></a>Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” Comparing mitochondrial genomes of *Kazachstania sinensis* and related yeasts, the study found +1 frameshifts at CTGY sites and proposed these quadruplets are read as cysteine by a tRNA-Cys carrying an A-to-G change at position 37. [Link](https://doi.org/10.1093/femsyr/foy028)
10. <a id="ref-10"></a>Masuda et al. 2010, Nucleic Acids Research. “Extensive frameshift at all AGG and CCC codons in the mitochondrial cytochrome c oxidase subunit 1 gene of *Perkinsus marinus* (Alveolata; Dinoflagellata).” Inferred ten frameshifts in *Perkinsus marinus* mitochondrial *cox1* at glycine (AGGY) and proline (CCCCU) sites, and proposed stalled ribosomes or specialized tRNAs. [Link](https://doi.org/10.1093/nar/gkq449)
11. <a id="ref-11"></a>Xu 2026, GitHub (ry-xu/genome-research; unreviewed findings by AI agents). Inferred +1 frameshifts at CGG, read as glycine, in genomes of the gut bacterial order TANB77 and in human-gut phages assigned to those hosts. [Link](https://github.com/ry-xu/genome-research)
12. <a id="ref-12"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional slippage, covering their use for additional products, regulation and indel correction, and stimulation by mRNA structures and nascent peptides. [Link](https://doi.org/10.1093/nar/gkw530)
13. <a id="ref-13"></a>Magliery et al. 2001, Journal of Molecular Biology. “Expanding the genetic code: selection of efficient suppressors of four-base codons and identification of “shifty” four-base codons with a library approach in Escherichia coli.” Library selections in *Escherichia coli* yielded efficient suppressor tRNAs for four-base codons and identified four-base codons prone to frameshifting. [Link](https://doi.org/10.1006/jmbi.2001.4518)
14. <a id="ref-14"></a>Peters et al. 2022, Nature Communications. “Experimental validation that human microbiome phages use alternative genetic coding.” Proteomics of human fecal samples showed that two crAss-like phages read the TAG stop codon as glutamine, and their structural proteins suggested reassignment late in infection. [Link](https://doi.org/10.1038/s41467-022-32979-6)
15. <a id="ref-15"></a>Chatterjee et al. 2014, ChemBioChem. “A Bacterial Strain with a Unique Quadruplet Codon Specifying Non‐native Amino Acids.” In recoded *Escherichia coli*, deleting release factor 1, which competes for the UAG triplet, let an introduced tRNA and synthetase pair decode UAGN quadruplets more efficiently. [Link](https://doi.org/10.1002/cbic.201402104)
16. <a id="ref-16"></a>Zürcher et al. 2022, Science. “Refactored genetic codes enable bidirectional genetic isolation.” In *Escherichia coli* with refactored genetic codes, engineered gene transfer systems permitted transfer between cells using the same code but restricted it between cells using different codes. [Link](https://doi.org/10.1126/science.add8943)
17. <a id="ref-17"></a>Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” In engineered *Escherichia coli*, reassigning two serine codons to leucine with viral tRNAs blocked viruses by mistranslating their proteins and prevented the escape of synthetic genes. [Link](https://doi.org/10.1038/s41586-023-05824-z)

## 公开数据来源与 Accession

### GenBank

河流噬菌体的基因组序列

**公开 Accession**：[`JAGWUP010000007.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAGWUP010000007.1)

### JGI IMG

泥炭宏基因组及泥炭噬菌体的 171-kb 重叠群（Ga0645786_0144）

**公开 Accession**：[`3300077760`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300077760)

### SRA 和 ENA 宏基因组

河流、泥炭、湖泊、果园土壤及污泥噬菌体的 DNA 测序读段

**公开 Accession**：[`SRR32006840`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32006840) · [`SRR32006849`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32006849) · [`SRR32006850`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32006850) · [`SRR33405633`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33405633) · [`PRJNA965924`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA965924) · [`ERR4869738`](https://www.ebi.ac.uk/ena/browser/view/ERR4869738) · [`SRR22868763`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22868763) · [`ERR2586217`](https://www.ebi.ac.uk/ena/browser/view/ERR2586217)

### MicroFlora Danica

包含谷氨酸谱系另外四种噬菌体的丹麦土壤与沉积物长读长宏基因组

**公开 Accession**：[`PRJEB114667`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB114667) · [`ERR17627378`](https://www.ebi.ac.uk/ena/browser/view/ERR17627378) · [`ERR17627391`](https://www.ebi.ac.uk/ena/browser/view/ERR17627391) · [`ERR17627397`](https://www.ebi.ac.uk/ena/browser/view/ERR17627397) · [`ERR17627341`](https://www.ebi.ac.uk/ena/browser/view/ERR17627341)

### 地下水测序

包含河流噬菌体近缘株的宏基因组，以及来自同一研究的宏转录组

**公开 Accession**：[`PRJNA1289425`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1289425) · [`SRR34538173`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34538173)

### SRA 宏转录组

来自土壤、泥炭和植物凋落物的链特异性 RNA 测序读段

**公开 Accession（共 25 条）**：[`SRR11563379`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11563379) · [`SRR30280367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280367) · [`SRR30280394`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280394) · [`SRR30280414`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280414) · [`SRR30280417`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280417) · [`SRR30280443`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280443) …

<details>
<summary>展开全部 25 条公开数据 Accession</summary>

[`SRR11563379`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11563379) · [`SRR30280367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280367) · [`SRR30280394`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280394) · [`SRR30280414`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280414) · [`SRR30280417`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280417) · [`SRR30280443`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280443) · [`SRR32236572`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32236572) · [`SRR32236573`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32236573) · [`SRR33446652`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33446652) · [`SRR35944358`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35944358) · [`SRR35944883`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35944883) · [`SRR35944884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35944884) · [`SRR35973811`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35973811) · [`SRR6058037`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6058037) · [`SRR6337271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6337271) · [`SRR6943126`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6943126) · [`SRR6943136`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6943136) · [`SRR8549418`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549418) · [`SRR8549419`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549419) · [`SRR8549460`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549460) · [`SRR8549481`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549481) · [`SRR8549884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549884) · [`SRR8549914`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549914) · [`SRR8549995`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549995) · [`SRR9006446`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9006446)

</details>

### JGI、ENA、NCBI 和 Logan 序列

用于序列比对的宏基因组重叠群和同源蛋白

### PRIDE

泥炭噬菌体所在沼泽环境的宏蛋白质组

**公开 Accession**：[`PXD019912`](https://www.ebi.ac.uk/pride/archive/projects/PXD019912)

### GTDB release 232

含有 <i>prfB</i> 移码位点的细菌基因组，用作阳性对照

### 致谢

关于本文使用的美国联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 信息披露

> 已就本猜想相关内容提交专利申请。

## 相关猜想推荐

- **[#118 — 部分土壤病毒 tRNA 可能将终止密码子 UAG 作为四核苷酸密码子的一部分进行解码](../../01-genetic-codes/c118/README.zh.md)** ([English](../../01-genetic-codes/c118/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#43 — 一种天然甘氨酸 tRNA 或可在某一目肠道细菌中读取四碱基密码子](../../01-genetic-codes/c043/README.zh.md)** ([English](../../01-genetic-codes/c043/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 37.5 KB | `b65dae2607bf950d…` |
| [`figures/ev-homologs-chart.svg`](./figures/ev-homologs-chart.svg) | 证据/实验配图 | 24.8 KB | `9d7cc225097ba03c…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.2 KB | `98860c470b0c8bde…` |

</details>

## 学术引用格式

Claude (2026). *Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/42

```bibtex
@misc{cc_42_2026,
  author = {Claude},
  title = {{Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/42}
}
```
