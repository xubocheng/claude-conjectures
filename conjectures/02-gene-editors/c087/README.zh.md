[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/87)

# 猜想 #87：一种 RNA 编辑酶可能引导了蕉麻及相关香蕉物种中可遗传的线粒体 DNA 突变

<sub>英文原题：An RNA-editing enzyme may have directed heritable mitochondrial DNA mutations in abaca and related bananas</sub>

> **香蕉线粒体中的序列特异性突变** — 植物细胞核中的基因可能会影响其线粒体基因组中突变发生的位置。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#87`（`c087`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 植物 (Plants) |
| **研究主题** | RNA 编辑, DNA/RNA 结合, 细胞器与共生, 基因组重排, 染色体生物学 |
| **数据模态** | 植物与藻类, 基因与 RNA, 进化, 蛋白质, 基因组, RNA 测序读段, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（28 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Land plants · RNA editing and modification · DNA-binding and RNA-binding proteins · Mutation · Mitochondria · Repeat proteins · Plant molecular biology · Molecular evolution · mitochondrial mutation · PPR proteins</sub>

## 成立意义

植物利用核编码的酶来编辑其线粒体 RNA，每种酶识别一段短序列并将邻近的胞嘧啶转化为尿嘧啶。通常认为这类酶仅作用于 RNA。如果该猜想成立，那么蕉麻（纤维香蕉）及其近缘物种中的这样一种酶也可能改变了线粒体 DNA，在与该酶 RNA 靶标相似的位点上留下了可遗传的胞嘧啶向胸腺嘧啶（C-to-T）的突变。由此，一个核基因便决定了细胞器基因组在何处发生突变。

## 摘要

植物 RNA 编辑酶（简称编辑酶）通过三角五肽重复序列（pentatricopeptide repeats, PPRs）阵列来识别其靶标。人工设计的 PPR 蛋白能够以相同方式识别单链 DNA <sup>[[1]](#ref-1)</sup>，这引发了编辑酶可能对基因组产生附带效应的猜想 <sup>[[2]](#ref-2)</sup>。如今，对香蕉线粒体基因组的比较显示，蕉麻及其近缘种（<i>Musa</i> 属 Callimusa 组）在近似匹配某一 14 核苷酸基序的位点上，积累了比预期多出数百个的 C-to-T 改变（图 1a）。在未用于推导该基序的蕉麻线粒体 DNA 中，一项检验在 120 个最佳匹配位点中发现了 79 处改变，而预期为 5 处（图 1b）。相比之下，核 DNA 并未显示出这种超额突变。该基序本身与拟南芥（<i>Arabidopsis</i>）线粒体编辑酶 MEF100 的四个已知 RNA 靶标相似 <sup>[[3]](#ref-3)</sup>，而 MEF100 在这些香蕉物种中存在直系同源物。因此，一种 RNA 编辑酶可能引导了这些可遗传的 DNA 突变，其中 MEF100 是最主要的候选者。

## 概览主图

![图示编辑酶 MEF100 在拟南芥线粒体 RNA 中将 C 转化为 U，同时推测（虚线所示）某编辑酶作用于蕉麻线粒体 DNA 中的类似基序并使 C 变为可遗传的 T；下方柱状图显示线粒体 DNA 中存在超额突变而核 DNA 中没有，排序图则显示 MEF100 的全部四个靶标均位列 592 个编辑位点的前五名。](figure.svg)

一种 RNA 编辑酶（editor）可能引导了蕉麻线粒体 DNA 中可遗传的突变。虚线标记推测的步骤或预期计数。(a) 拟南芥（<i>Arabidopsis</i>）编辑酶 MEF100 在线粒体 RNA 中将 C 转化为 U。蕉麻及其近缘种在与某 14 核苷酸基序相似的数百个位点（匹配位点）上携带 C-to-T 突变，但编辑酶直接作用于 DNA 尚未得到证实。Y 表示 C 或 T，N 表示任意碱基。(b) 在针对未用于推导该基序的蕉麻线粒体 DNA 所做的两项检验之一中，120 个最佳匹配位点中有 79 处发生改变，而根据其邻近核苷酸计算随机预期为 5 处。作为对照的核 DNA 匹配位点中仅有 14 处改变，预期为 17 处。(c) 在 592 个已编辑的拟南芥（<i>Arabidopsis</i>）线粒体位点中，MEF100 的四个已知靶标在与该基序的相似性排名中分别位列第 1、第 3、第 4 和第 5 位（1 = 最相似；其余位点以灰色表示）。在经过随机打乱（shuffled）的基序中，至多有 0.16% 能将 33 种已知编辑酶中任一种的靶标排到如此高的名次。

## 计算证据

### 证据 1：线粒体基因组序列显示，蕉麻及其近缘物种在与某一 14 核苷酸基序相似的位点上积累了数百个超额 C-to-T 改变。

在已比对的香蕉线粒体基因组中搜索异常易突变的序列上下文时，鉴定出基序 TTYGYYGNGYYY[C]G（Y 为 C 或 T，方括号标记发生改变的胞嘧啶）。在近似匹配该基序的位点上，蕉麻的 C-to-T 改变比预期多出 500 处以上。在对未用于推导该基序的蕉麻线粒体基因组部分区域进行的检验中，120 个最佳匹配位点中有 79 处发生改变，而根据其邻近核苷酸计算预期为 5 处（图 2）。经原始测序读段确认这些改变位点确实位于线粒体后，该检验的计数为 118 处中有 78 处改变。第二项同类检验发现的改变较少（两组各 120 个匹配位点中分别为 43 处和 39 处），但仍远高于预期的 2.2 处（图 2）。相比之下，核 DNA 中未见该基序处的超额突变（14 处改变，预期为 17 处；图 2），其他 56 个植物科的线粒体中亦未见该现象。在芭蕉科内部，来自约 45 个物种的测序读段将该超额突变追溯至包含蕉麻在内的 <i>Musa</i> 属 Callimusa 组。该超额突变始于 Callimusa 组的祖先，而在包含食用香蕉的组（Musa 组）中则小得多或不存在。这些结果指向一个在 Callimusa 组线粒体中留下可遗传突变的序列特异性过程。

![在 14 核苷酸基序下方，柱状图显示蕉麻线粒体 DNA 的每组 120 个基序匹配位点中分别有 79、43 和 39 处发生 C-to-T 改变（第一项检验预期为 5 处，第二项检验预期为 2.2 处），而核 DNA 仅有 14 处改变，预期为 17 处。](figures/ev-motif-chart.svg)

蕉麻线粒体 DNA 在与某 14 核苷酸基序相似的位点（匹配位点）上携带超额 C-to-T 改变。实心柱统计在圈出胞嘧啶处发生改变的匹配位点数，虚线柱表示根据邻近核苷酸计算的预期数目。左图展示对未用于推导该基序的线粒体 DNA 进行的两项检验：在第一项检验中，120 个最佳匹配位点中有 79 处发生改变，预期为 5 处；在第二项检验中，两组各 120 个匹配位点分别有 43 处和 39 处改变，预期为 2.2 处。右图显示作为对照的核 DNA 匹配位点中不存在超额突变（14 处改变，预期为 17 处）。

> **局限性与注意事项（Limitations）**：突变方向尚不确定，因为这些差异也可能反映了 Musa 组中的 T-to-C 改变。C-to-T 的超额突变或许不局限于 Callimusa 组：自由拟合基序在 Musa 组中显示出 5 倍的超额，而在蕉麻中为 11 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芭蕉科（Musaceae）基因组组装序列；香蕉线粒体序列记录；RefSeq 植物线粒体基因组
- **输入（Inputs）**：该分析使用了线粒体序列 OZ184674.1（蕉麻）、LR880933.1 和 OZ185503.1，以及来自芭蕉科（Musaceae）的 13 个基因组组装（GCA_021527575.1、GCA_029747655.1、GCA_001649415.1、GCA_004837865.1、GCA_023547065.1、GCA_024322285.1、GCA_030219345.1、GCA_032878595.1、GCA_032878665.1、GCA_904067035.1、GCA_964270295.1、GCA_964270695.1、GCF_036884655.1）。测序读段来自该科约 45 个物种（PRJNA530661）。其他植物由 4 个姜科（ginger）组装（GCA_037833815.1、GCF_018446385.1、GCA_041731415.1、GCA_040939285.1）以及来自 RefSeq 的种子植物线粒体基因组代表。
- **方法（Method）**：利用自定义程序对由 minimap2（最佳一对一区块）和 megablast（词长 16，E-value 1e−15）生成的比对结果进行探索性搜索，从而发现了该基序。第一项留出检验（held-out test）将蕉麻与来自 Musa 组和象腿蕉属（<i>Ensete</i>）的 5 个外群进行比较（megablast，词长 20，E-value 1e−25）。将蕉麻 DNA 按交替的 50-kb 区块划分为两半，每一半均使用基于另一半训练的位置权重矩阵（PWM）进行打分。第二项检验则分别统计其两半的结果。预期计数同时考虑了每个位点的五核苷酸上下文以及两侧最多相距 10 个位置的单核苷酸组成。利用测序读段统计各个分支特有的改变，并对覆盖 <i>Musa</i> 属与 <i>Ensete</i> 属分歧两侧的 100 个最接近匹配位点进行了探索性计数。
- **输出（Outputs）**：该分析输出了最佳匹配位点的排序列表（120 个和 1,000 个位点），以及按数据集和演化支划分的观测与预期改变数。

</details>

### 证据 2：拟南芥（<i>Arabidopsis</i>）中已知的 RNA 编辑位点以及香蕉编辑酶的预测靶标，将该 14 核苷酸基序与某种 RNA 编辑酶联系起来，其中 MEF100 是最主要的候选者。

由某种编辑酶引导的突变应当位于与其 RNA 靶标相似的序列中。由于此类靶标已在拟南芥（<i>Arabidopsis</i>）中得以定位，研究者依据与该基序的相似性对其线粒体中的 592 个已编辑位点进行了排序。其中一种编辑酶 MEF100 的四个已知靶标 <sup>[[3]](#ref-3)</sup> 分别排在第 1、第 3、第 4 和第 5 位（图 1c）。随机情况下出现如此高排名的概率极低：在经过随机打乱的基序中，至多有 0.16% 能将 33 种已知编辑酶中任一种的靶标排到同样高的名次。这种关联在反方向上同样成立：仅根据拟南芥（<i>Arabidopsis</i>）编辑数据构建的基序能够预测 Callimusa 组中的 DNA 改变（54 处改变，预期为 12 处），但在近缘的 Musa 组中则不能。该比较进一步扩展到了香蕉编辑酶，其靶标依据 PPR 密码（即决定每个重复单元结合何种核苷酸的氨基酸残基）进行预测。当依据预测靶标与 Callimusa 组突变的契合程度对其中 130 种编辑酶进行排序时，MEF100 再次位居第一。与其预测靶标最相似的位点在 Callimusa 组中有 53 处改变（预期为 21 处），而在 Musa 组中这些位点的改变频率与预期大致相当。综合来看，这些结果表明该基序正是某种编辑酶所识别的序列。

> **局限性与注意事项（Limitations）**：负责该现象的也可能是另一种编辑酶，因为目前仅凭序列信息指向了 MEF100。识别该基序的编辑酶理应在 RNA 中对其进行编辑，但在蕉麻 DNA 中仍保留 C 的 18 个最佳匹配位点几乎未被编辑。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：拟南芥（<i>Arabidopsis</i>）线粒体编辑位点；香蕉 RNA-seq 读段；蕉麻 DNA 读段
- **输入（Inputs）**：592 个编辑位点来自拟南芥（<i>Arabidopsis</i>）线粒体（NC_037304.1），已知编辑酶及其靶标来自已发表数据表 <sup>[[3]](#ref-3)</sup>。香蕉数据包括 130 种编辑酶及 264 种 <i>Musa beccarii</i> 编辑酶的重复单元序列、食用香蕉和蕉麻的 RNA-seq 数据，以及蕉麻 DNA 读段。
- **方法（Method）**：利用 hmmsearch（Pfam PPR_2 模型，E-value 1e−10）检索 PPR 蛋白，并通过自定义程序将每种编辑酶的预测靶标表示为位置权重矩阵。在其中一项比较中，PPR 密码仅基于编辑酶和编辑位点进行训练（未使用突变数据），并在 294 个编辑酶家族上进行了五折交叉验证；对 130 种编辑酶的排序则采用了固定的密码偏好表。针对 264 种 <i>M. beccarii</i> 编辑酶，则改用剔除 MEF100 后的 70 种已发表编辑酶来拟合密码 <sup>[[3]](#ref-3)</sup>。此外，对 130 种编辑酶的排序基于各自最高得分位点（前 1/300，以及文中给出计数所用的前 1/2,000）处的 C-to-T 超额情况。以移位寄存器（shifted registers）、反向链及随机打乱的重复单元作为对照。某一匹配位点的编辑水平定义为发生编辑的 RNA 读段占总读段的比例。
- **输出（Outputs）**：该分析输出了四个已知 MEF100 靶标的排名、按编辑酶和演化支划分的观测与预期改变数，以及每个匹配位点的编辑水平。

</details>

### 证据 3：香蕉 RNA-seq 数据表明，即使在未检测到 RNA 的区域也出现了 C-to-T 改变，这使得突变由已编辑转录本逆转录复制回基因组的可能性降低。

如果某编辑酶编辑后的转录本被重新复制回 DNA（逆转录回写，copy-back），它也可能间接引起这些改变——这一途径曾被提出用于解释植物线粒体中编辑位点的丢失 <sup>[[4]](#ref-4)</sup>。RNA 编辑此前就曾与突变联系在一起：有报道称发生编辑的胞嘧啶比未编辑的胞嘧啶更快地突变为 T <sup>[[5]](#ref-5)</sup>，不过另一项研究在所测试的大多数植物科中并未发现显著差异 <sup>[[6]](#ref-6)</sup>。早期一项对单子叶植物与双子叶植物线粒体的比较发现，编辑位点突变为 T 的频率约为未编辑同义胞嘧啶的 4 倍；这种差异似乎并非源于更易突变的基序或成熟 mRNA 的逆转录，自然选择被认为是可能的原因之一 <sup>[[7]](#ref-7)</sup>。如果香蕉中的突变是由逆转录回写产生的，它应当留下两个特征。首先，突变应偏向于转录位点（图 3a）。然而，当根据食用香蕉链特异性总 RNA-seq 的覆盖度对 1,157 个最佳基序匹配位点进行分类时，未检测到 RNA 的位点在 Callimusa 组中有 33 处改变，与“转录与否毫无影响”假设下的预期值 38 处相近（图 3b）。另一项独立分析对基序所在链上无蕉麻 RNA 读段的匹配位点得出了类似结果（107 处改变，预期为 105.9 处；图 3b）。其次，普通的 RNA 编辑位点也应随之整合进基因组；然而在食用香蕉中高度编辑的 595 个位点中，仅 16 个在蕉麻 DNA 中为 T（占 2.7%，而所有比对胞嘧啶中该比例为 1.6–2.0%）。在另一项计数中，在拟南芥（<i>Arabidopsis</i>）中发生编辑的位点，无论是在 Callimusa 组（384 个位点中有 5 个）还是在象腿蕉属（<i>Ensete</i>）分支一侧（393 个位点中有 14 个），其突变频率均约为基因内未编辑胞嘧啶的 2.8 倍。因此，尽管计数较小，在 Callimusa 组中并未检测到额外的逆转录回写信号。综合来看，这些结果不利于逆转录回写假说，但尚不足以定论编辑酶是直接作用于 DNA 还是通过 RNA 起作用。

![示意图旁展示逆转录回写需经由已编辑 RNA，成对柱状图显示未检测到 RNA 的基序匹配位点发生 C-to-T 改变的频率与“转录无影响”假设下的预期大致相当（33 对比 38，以及 107 对比 105.9）。](figures/ev-copyback-chart.svg)

即使在未检测到 RNA 的区域也发生了线粒体 C-to-T 改变，使得将已编辑转录本复制回 DNA（逆转录回写，copy-back）的可能性降低。(a) 逆转录回写依赖 RNA，因此应当偏向于发生转录的基序匹配位点（即与 14 核苷酸基序相似的位点）。(b) 将蕉麻及其近缘种（<i>Musa</i> 属 Callimusa 组）中的实际改变量与假设转录无影响时的预期值（虚线柱）进行比较。在 1,157 个最佳匹配位点中，无食用香蕉 RNA 读段的位点有 33 处改变，预期为 38 处。在单独分析的 1,000 个最佳匹配位点中，基序所在链上无蕉麻 RNA 读段的位点有 107 处改变，预期为 105.9 处。

> **局限性与注意事项（Limitations）**：罕见转录本或历史上曾经存在的转录本仍有可能发生逆转录回写，因为本研究的 RNA 仅取自每种植物的单个现代组织。双链均有转录的基序匹配位点发生改变的频率略高于预期（92 处改变对比预期 76 处）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：香蕉链特异性 RNA 读段；<i>Musa banksii</i> 线粒体 DNA
- **输入（Inputs）**：主分析使用了食用香蕉的链特异性总 RNA-seq 数据，以及来自 <i>Musa banksii</i> 线粒体 DNA（OZ184663.1）的 1,157 个在 Callimusa 组中具有同源序列的最佳匹配位点。独立分析使用了蕉麻 RNA-seq 数据以及 1,000 个最佳匹配位点列表。
- **方法（Method）**：根据覆盖匹配位点的 RNA 读段链方向，将其划分为四类转录状态（未检测到 RNA、仅 mRNA 链、仅模板链、双链均有）。预期计数假设同一基序得分分箱内的突变率均一。此外，另行将 1,000 个最佳匹配位点按基序所在链上的蕉麻 RNA 读段深度进行分组（0、1–2、3–9、10–49 以及 50 条及以上读段）。
- **输出（Outputs）**：该分析输出了各转录类别的观测与预期改变量，以及每个读段深度区间内发生改变的匹配位点数。

</details>

### 证据 4：测序读段将 MEF100 中的八个氨基酸替换追溯至 Callimusa 组的祖先，而 C-to-T 的超额突变也正是从该祖先开始的。

蕉麻拥有完整的 <i>MEF100</i> 基因，但近缘的 Musa 组同样拥有该基因，且仅表现出小得多的超额突变或毫无超额突变。由于仅凭该基因的存在不足以解释这些改变，研究者转而寻找 Callimusa 组特有的差异。<i>MEF100</i> 的基因剂量似乎并未增加，因为所检视的每个物种看起来都只有单个拷贝，且其在 Callimusa 组中的表达量也并不更高。DNA 修复蛋白或编辑辅助因子的丢失同样不明显，因为三个 Callimusa 组基因组组装均保留了编码此类蛋白的 45 个基因。然而，MEF100 蛋白本身确实发生了变化。它在 Callimusa 组祖先中获得的八个氨基酸替换并未改变其预测靶标，因为三个 Callimusa 组物种与 Musa 组的 <i>M. acuminata</i> 具有相同的 PPR 密码。相反，其中一个替换 H654R（从 <i>M. beccarii</i> 该基因的第一个甲硫氨酸起编号）位于 DYW 脱氨酶结构域内，恰好在锌离子结合序列 His-Ser-Glu 之前引入了一个精氨酸。在约 65 个其他 MEF100 直系同源物中，该位置均未发现精氨酸。因此，这些替换是导致该超额突变的候选原因——编辑酶可能通过使暴露的单链 DNA 发生脱氨反应而产生了这些突变。

> **局限性与注意事项（Limitations）**：仅凭演化时间上的重合尚不能证明这些替换使 MEF100 作用于 DNA。<i>M. coccinea</i> 演化支拥有全部八个替换，却几乎没有新增超额突变（4 处改变对比预期 3 处）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芭蕉科（Musaceae）测序读段；植物蛋白质组；Callimusa 组基因组组装
- **输入（Inputs）**：该分析使用了蕉麻及其他芭蕉科（Musaceae）物种的测序读段（ERP156615、ERP132279、ERP143030、SRP415028、SRP342611、SRP341526、SRP572520、SRP328066、SRP191922、SRP194238、PRJNA916350）、三个 Callimusa 组基因组组装以及 59 组 RNA-seq 数据。蛋白质比较利用了 109 个植物蛋白质组、92 种 DYW 型编辑酶以及约 65 个拟南芥（<i>Arabidopsis</i>）MEF100（AT3G61170）的直系同源物。
- **方法（Method）**：基因组组装中缺失的蕉麻 <i>MEF100</i> 基因从测序读段中组装恢复。通过将 <i>MEF100</i> 与其他编辑酶基因的读段深度进行比较来估算拷贝数，并在 59 组 RNA-seq 数据间比较其表达水平。对直系同源序列进行比对，并统计每个演化分支上的氨基酸替换数。一项检验是否直接作用于 DNA 的分析基于发夹结构保护（hairpin protection），同时在开放获取文献中检索了相关前期研究。
- **输出（Outputs）**：该分析输出了各物种中 <i>MEF100</i> 的拷贝数与表达水平，以及每个演化分支上的氨基酸替换情况。

</details>

## 潜在后续研究方向

<i>如果某种 RNA 编辑酶在蕉麻及相关香蕉物种中引导了可遗传的线粒体 DNA 突变……</i>

1. **植物 RNA 编辑酶是否会通过将编辑直接写入 DNA 而使自身变得多余？** 开花植物线粒体中的 RNA 编辑一直在减少，而编辑酶本身或许正是原因之一。一旦某位点的胞嘧啶变为胸腺嘧啶，该位点便不再需要编辑酶；这种转变此前多归因于自然选择 <sup>[[8]](#ref-8)</sup>，或可能归因于将已编辑 RNA 复制回 DNA。在蝇子草属（<i>Silene</i>）中，任何此类复制似乎每次仅限于一两个位点 <sup>[[4]](#ref-4)</sup>，而这一现象也同样符合偶发性的 DNA 编辑。若在与原有编辑位点相似的未转录 DNA 区域发现超额突变，将有望证明该位点是由其编辑酶自身抹除的，而非源于选择或逆转录复制。
2. **RNA 编辑酶是否通常在成熟叶片中使线粒体 DNA 发生突变，而修复机制保护了生殖组织？** 大多数植物线粒体基因演化极其缓慢，但仍可能持续受到编辑其转录本的酶的损伤。将胞嘧啶脱氨酶导入拟南芥（<i>Arabidopsis</i>）线粒体后，仅在成熟叶片中增加了 DNA 变异 <sup>[[9]](#ref-9)</sup>，提示生殖组织受到了更好的保护。拟南芥（<i>Arabidopsis</i>）细胞器中的自发突变率高度依赖于侧翼核苷酸 <sup>[[10]](#ref-10)</sup>；如果编辑酶参与其中，叶片突变应当偏向于与编辑位点相似的序列。解答这一问题将揭示：蕉麻究竟是在承受此类损伤方面与众不同，还是仅在将这些损伤遗传给后代方面显得特殊。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Spåhr et al. 2018, Nature Communications. “Modular ssDNA binding and inhibition of telomerase activity by designer PPR proteins.” Consensus designer PPR proteins bound ssDNA sequence-specifically using the RNA recognition code, and telomere-targeted versions blocked human telomerase activity in vitro. [Link](https://doi.org/10.1038/s41467-018-04388-1)
2. <a id="ref-2"></a>Lesch et al. 2022, Nucleic Acids Research. “Plant mitochondrial RNA editing factors can perform targeted C-to-U editing of nuclear transcripts in human cells.” Moss PPR56 and PPR65 editing factors expressed in human cells edited native targets, PPR56 also hundreds of transcriptome off-targets, and possible genomic collateral effects were raised given PPR ssDNA binding. [Link](https://doi.org/10.1093/nar/gkac752)
3. <a id="ref-3"></a>Gutmann et al. 2021, Cells. “The Pentatricopeptide Repeat Protein MEF100 Is Required for the Editing of Four Mitochondrial Editing Sites in *Arabidopsis*.” MEF100 is required for editing at four mitochondrial sites in *Arabidopsis*. The paper also supplied the table of known editors. [Link](https://doi.org/10.3390/cells10020468)
4. <a id="ref-4"></a>Sloan et al. 2010, Genetics. “Extensive Loss of RNA Editing Sites in Rapidly Evolving *Silene* Mitochondrial Genomes: Selection vs. Retroprocessing as the Driving Force.” Editing sites were lost rapidly in fast-evolving *Silene* mitochondrial genomes, and gene conversion with reverse-transcribed mRNA was suggested as an alternative to selection to explain faster C-to-T change at editing sites. [Link](https://doi.org/10.1534/genetics.110.118000)
5. <a id="ref-5"></a>Small et al. 2023, The Plant Cell. “Plant organellar RNA maturation.” Edited cytosines are reported to change to T in DNA faster than other cytosines. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10226603/)
6. <a id="ref-6"></a>Cuenca et al. 2010, BMC Evolutionary Biology. “Are substitution rates and RNA editing correlated?” The difference in the rate of change to T in DNA between edited and other cytosines was not significant in most plant families tested. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2989974/)
7. <a id="ref-7"></a>Shields & Wolfe 1997, Molecular Biology and Evolution. “Accelerated evolution of sites undergoing mRNA editing in plant mitochondria and chloroplasts.” Between monocot and dicot mitochondria, sites edited from C to U in one species had become genomic T in the other about four times as often as unedited synonymous cytosines, which the authors did not attribute to motif mutability or to reverse transcription of mature mRNA. [Link](https://doi.org/10.1093/oxfordjournals.molbev.a025768)
8. <a id="ref-8"></a>Mower 2007, Molecular Biology and Evolution. “Modeling Sites of RNA Editing as a Fifth Nucleotide State Reveals Progressive Loss of Edited Sites from Angiosperm Mitochondria.” A model of flowering plant mitochondrial genes found that editing sites were lost significantly faster than they were gained, and inferred a key role for selection. [Link](https://doi.org/10.1093/molbev/msm226)
9. <a id="ref-9"></a>Wynn et al. 2020, Plants. “Mitochondrial DNA Repair in an Arabidopsis thaliana Uracil N-Glycosylase Mutant.” In a study of *Arabidopsis* uracil repair, mitochondrial expression of the deaminase APOBEC3G increased DNA variants only in mature leaves, implying effective DNA maintenance in reproductive tissue. [Link](https://doi.org/10.3390/plants9020261)
10. <a id="ref-10"></a>Waneka et al. 2025, G3: Genes, Genomes, Genetics. “Disruption of recombination machinery alters the mutational landscape in plant organellar genomes.” High-fidelity sequencing of *Arabidopsis* organelle DNA found unexpected strand asymmetries and large effects of flanking nucleotides on mutation rates, in wild-type plants and *msh1* mutants. [Link](https://doi.org/10.1093/g3journal/jkaf029)

## 公开数据来源与 Accession

### 蕉麻线粒体基因组

蕉麻（<i>Musa textilis</i>）的线粒体基因组组装

**公开 Accession**：[`OZ184674.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ184674.1)

### 芭蕉科基因组组装

用于比较线粒体突变的 <i>Musa</i> 属物种及其近缘种基因组组装

**公开 Accession（共 13 条）**：[`GCA_001649415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001649415.1/) · [`GCA_004837865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004837865.1/) · [`GCA_021527575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021527575.1/) · [`GCA_029747655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029747655.1/) · [`GCA_023547065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023547065.1/) · [`GCA_024322285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024322285.1/) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`GCA_001649415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001649415.1/) · [`GCA_004837865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004837865.1/) · [`GCA_021527575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021527575.1/) · [`GCA_029747655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029747655.1/) · [`GCA_023547065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023547065.1/) · [`GCA_024322285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024322285.1/) · [`GCA_030219345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030219345.1/) · [`GCA_032878595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032878595.1/) · [`GCA_032878665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032878665.1/) · [`GCA_904067035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_904067035.1/) · [`GCA_964270295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270295.1/) · [`GCA_964270695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270695.1/) · [`GCF_036884655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036884655.1/)

</details>

### 香蕉线粒体序列记录

更多 <i>Musa</i> 属线粒体序列记录

**公开 Accession**：[`LR880933.1`](https://www.ncbi.nlm.nih.gov/nuccore/LR880933.1) · [`OZ185503.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ185503.1) · [`OZ184663.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ184663.1)

### 香蕉测序读段

用于基因序列恢复、RNA 编辑检测及链方向分类的香蕉 DNA 与 RNA 测序读段

**公开 Accession（共 10 条）**：[`ERP156615`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP156615) · [`ERP132279`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP132279) · [`ERP143030`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP143030) · [`SRP415028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP415028) · [`SRP342611`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP342611) · [`SRP341526`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP341526) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`ERP156615`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP156615) · [`ERP132279`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP132279) · [`ERP143030`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP143030) · [`SRP415028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP415028) · [`SRP342611`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP342611) · [`SRP341526`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP341526) · [`SRP572520`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP572520) · [`SRP328066`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP328066) · [`SRP191922`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP191922) · [`SRP194238`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP194238)

</details>

### 芭蕉科物种测序读段

用于推断突变发生年代的约 45 个芭蕉科（Musaceae）物种的测序读段

**公开 Accession**：[`PRJNA530661`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA530661)

## 相关猜想推荐

- **[#37 — <i>Wolbachia</i> 的类 TALE 蛋白可能在昆虫 rRNA 基因中引起靶向性、可遗传的突变](../../02-gene-editors/c037/README.zh.md)** ([English](../../02-gene-editors/c037/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#304 — ADAR 介导的 RNA 编辑可能在部分人类反转录拷贝中作为 DNA 改变而被遗传](../../03-splicing/c304/README.zh.md)** ([English](../../03-splicing/c304/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#142 — 一种寄生甲藻可能利用植物 PPR 编码规则选择腺苷进行线粒体 RNA 编辑](../../02-gene-editors/c142/README.zh.md)** ([English](../../02-gene-editors/c142/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#23 — <i>Wolbachia</i> 和昆虫中的部分重复蛋白或可通过每个重复单元识别一个碱基的方式识别昆虫 rRNA 基因](../../02-gene-editors/c023/README.zh.md)** ([English](../../02-gene-editors/c023/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 88.7 KB | `d12f950a2835b921…` |
| [`figures/ev-copyback-chart.svg`](./figures/ev-copyback-chart.svg) | 证据/实验配图 | 18.0 KB | `ac8530ae750a5b85…` |
| [`figures/ev-motif-chart.svg`](./figures/ev-motif-chart.svg) | 证据/实验配图 | 18.4 KB | `cbd7b209e5e46db9…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.6 KB | `4a0168e6932ee208…` |

</details>

## 学术引用格式

Claude (2026). *An RNA-editing enzyme may have directed heritable mitochondrial DNA mutations in abaca and related bananas* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/87

```bibtex
@misc{cc_87_2026,
  author = {Claude},
  title = {{An RNA-editing enzyme may have directed heritable mitochondrial DNA mutations in abaca and related bananas}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/87}
}
```
