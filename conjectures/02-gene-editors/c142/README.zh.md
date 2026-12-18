[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/142)

# 猜想 #142：一种寄生甲藻可能利用植物 PPR 编码规则选择腺苷进行线粒体 RNA 编辑

<sub>英文原题：A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing</sub>

> **候选线粒体 RNA 编辑酶** — 依据植物中已知的 RNA 识别编码，少数融合蛋白的重复序列与被编辑腺苷紧邻上游的碱基相匹配。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#142`（`c142`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, DNA/RNA 结合, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 蛋白质数据库, RNA 测序读段, DNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（30 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA editing and modification · DNA-binding and RNA-binding proteins · Repeat proteins · Deaminases · Mitochondria · Algae · Protein evolution · PPR proteins · Mitochondrial RNA editing · Dinoflagellates · Hematodinium, dinoflagellate parasites of crabs, and kin</sub>

## 成立意义

甲藻会对其线粒体 RNA 中的大量腺苷进行编辑，但负责该过程的酶尚不明确。与之相对，陆生植物编辑的是胞苷，并借助五肽重复序列（pentatricopeptide repeat，PPR）蛋白按已知编码规则以每个重复单元读取一个 RNA 碱基的方式来选择靶位点。若本猜想成立，寄生甲藻 <i>Hematodinium</i> 中的少数 PPR 蛋白将遵循这一植物编码选择腺苷，并由其融合的脱氨酶完成编辑。由此，同一套编码规则便可在远缘谱系中指导不同类型的 RNA 编辑。

## 摘要

<i>Hematodinium</i> 的线粒体 mRNA 存在广泛编辑 <sup>[[1]](#ref-1)</sup>，但 PPR 蛋白在甲藻 RNA 编辑中所起的作用此前一直未获证实 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>。此类蛋白已被认为参与原生生物 <i>Diplonema</i> 的腺苷编辑 <sup>[[5]](#ref-5),[[6]](#ref-6),[[7]](#ref-7)</sup>，且在植物中其重复序列决定编辑位点紧邻上游的 RNA 序列 <sup>[[8]](#ref-8)</sup>。本研究现将该植物编码应用于一个 <i>Hematodinium</i> 转录组中的 PPR–脱氨酶融合蛋白，以预测每个融合蛋白会在约 1,100 个线粒体腺苷中选择哪一个。公共 DNA 与 RNA 测序读段表明，在这约 1,100 个腺苷中至少有 25 个被编辑（图 1a）。使用其中一种重复序列识别程序时，在 17 个融合蛋白中有 3 个所预测的腺苷确实为被编辑位点，而随机期望仅为 0.56 个融合蛋白（图 1b）。因此，少数融合蛋白可能利用该植物编码识别终止于腺苷前三个核苷酸处的序列，随后将该腺苷编辑为 G（图 1a）。

## 概览主图

![一种陆生植物蛋白以每个重复单元读取一个碱基的方式识别 RNA 并将 C 编辑为 U，而 Hematodinium 的 PPR–脱氨酶融合蛋白可能利用相同编码将 A 编辑为 G；下方柱状图显示，少数融合蛋白与被编辑腺苷的匹配频次高于随机预期，且匹配位点在 57% 的 RNA 读段中显示为 G，而在 DNA 读段中仅占 0.3%。](figure.svg)

少数五肽重复序列（PPR）–脱氨酶融合蛋白可能对 <i>Hematodinium</i> 的线粒体腺苷进行编辑。(a) 植物 PPR 蛋白通过每个重复单元读取一个上游碱基来选择胞苷，而该融合蛋白可能依据此植物编码来选择腺苷。在超过 25 个位点观察到 A-to-G 编辑。虚线标示假定的结合、间隔及催化作用；重复单元与碱基形状仅为示意。(b) 当某个融合蛋白依据编码预测的腺苷（在约 1,100 个腺苷中拟合度最高者）为已编辑位点时，即记为一次匹配。在使用三种重复序列识别程序时（n 表示融合蛋白数），分别有 3、7 和 5 个融合蛋白实现匹配，而随机预期（通过打乱重复序列或重抽位点得到）分别为 0.56、1.0–1.5（若重抽位点保留序列上下文则为 5.0）和 0.37。然而，在另外预测的 8 个位点中，有 7 个未被编辑。(c) 在合并两个 <i>Hematodinium</i> 物种数据的 8 个融合蛋白匹配位点上，G 出现在 57% 的 RNA 读段（142,118 条中的 81,489 条）和 0.3% 的 DNA 读段（10 条，对应 3,202 条含 A 读段）中。在随机对照中，32 个随机选取的腺苷各自在 RNA 读段中含 G 的比例均不超过 0.4%。

## 计算证据

### 证据 1：<i>Hematodinium</i> 蛋白质序列显示，在植物编码规则下，少数 PPR–脱氨酶融合蛋白与被编辑腺苷上游碱基的匹配程度优于随机预期。

研究利用基于 Pfam 的程序在一个 <i>Hematodinium</i> sp. 转录组中定位了每个融合蛋白的重复序列，并按每个重复单元对应一个碱基的规则将其解码为预测 RNA 靶序列（图 2a）。在植物中，此类靶序列终止于被编辑碱基上游第 4 个核苷酸处 <sup>[[8]](#ref-8)</sup>。因此，我们将每个预测靶序列与约 1,100 个线粒体腺苷上游的碱基进行比对，测试间隔使其末端位于腺苷前 0–10 个核苷酸处。整体而言，本次检验中的 23 个被编辑腺苷在间隔为 3 个核苷酸时与靶序列的拟合度最佳（对 11 种间隔校正后 <i>P</i> 约为 0.001），比植物中少一个核苷酸。这些腺苷的拟合度也显著优于碱基组成相似的对照位点（<i>P</i> = 0.001）。为识别个体匹配，我们按 3 个核苷酸间隔下每个融合蛋白的拟合度对全部腺苷进行排序（图 2a）。在 17 个融合蛋白中有 3 个融合蛋白将某个被编辑腺苷排在首位，而在缺乏脱氨酶的 52 个未融合 PPR 蛋白家族中这一数字为 0（在其各自最佳间隔下为 52 个中有 2 个）。这 3 个匹配的融合蛋白显著高于随机预期的 0.56 个（该计数的 <i>P</i> = 0.05，已对 11 种间隔进行校正）。在允许更长重复单元的规则下，融合蛋白产生了 5 个匹配（<i>P</i> = 0.001）。使用第二种和第三种重复序列识别程序时，此类匹配同样高于随机水平：第二种程序在 15 个融合蛋白中得到 7 个匹配，而随机预期为 1.0–1.5 个（在保留上下文的对照下为 5.0 个）；第三种程序在 16 个融合蛋白中得到 5 个匹配，随机预期为 0.37 个（图 2b）。此外，<i>cox1</i> 第 427、592 和 1048 位点的匹配在不同程序间重复出现。综合来看，这些结果提示少数融合蛋白能够识别被编辑位点。

![将融合蛋白的预测靶序列与经排序的线粒体腺苷上游碱基进行比对；成对柱状图显示，在三种重复序列识别程序下，分别有 17 个中的 3 个、15 个中的 7 个和 16 个中的 5 个融合蛋白将已编辑腺苷排在首位，而随机预期分别为 0.56、1.0–1.5（保留序列上下文时为 5.0，未绘出）和 0.37。](figures/ev-code-chart.svg)

在植物五肽重复序列（PPR）编码规则下，少数 <i>Hematodinium</i> PPR–脱氨酶融合蛋白与被编辑腺苷的匹配频次高于随机预期。(a) 每个重复单元决定预测 RNA 靶序列中的一个碱基。根据终止于上游 3 个核苷酸处的序列与该靶序列的拟合程度对线粒体腺苷进行排序（碱基仅作示意，错配以空心表示）。当被编辑腺苷排在首位时，即记为融合蛋白匹配。(b) 三种重复序列识别程序分别给出 3、7 和 5 个匹配的融合蛋白，而通过打乱重复序列或重抽位点估算的随机预期分别为 0.56、1.0–1.5（保留序列上下文时为 5.0）和 0.37。不同分析中的计数存在差异。

> **局限性与注意事项（Limitations）**：部分匹配可能反映的是局部序列上下文特征，而非融合蛋白的特异性识别。结果尚未证明融合蛋白比未融合 PPR 蛋白（其中也有部分发生匹配）更频繁地匹配被编辑位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：EukProt；Pfam；线粒体基因序列
- **输入（Inputs）**：<i>Hematodinium</i> sp. SG-2012 的蛋白质序列（EukProt v3 EP00397，来自转录组 GEMP01）依所用程序不同产生了 12–17 个融合蛋白家族和 45–65 个未融合 PPR 家族。另一个程序仅对包含 6 个或更多连续重复单元的阵列进行评分：涵盖 16 个融合家族中的 9 个，以及来自同一培养物转录本的 34 个未融合 PPR 蛋白。这 12–17 个融合家族和 45–65 个未融合家族针对 <i>cox1</i>、<i>cob</i> 和 <i>cox3</i> 中的 999–1,100 个腺苷进行了评分（基于 Pfam 的程序为 1,095 个）。所用的 Pfam 37 模型包括 PF01535、PF13041、PF12854 和 PF13812。
- **方法（Method）**：定制程序用于定位重复单元、解码每个单元的第 5 位和第 35 位残基，并对每个腺苷打分。基于 Pfam 的程序使用 jackhmmer 鉴定脱氨酶，按 70% 序列一致性将蛋白聚为家族，并对具有至少 4 个重复单元的融合家族进行评分。另外两项分析（包括计数最低的那项）使用了从蛋白质推断的核苷酸序列。零假设模型通过打乱重复单元或重抽位点构建，部分随机化对照则保留密码子位置以及 −4 至 +1 位的核苷酸。采用 Fisher 精确检验比较融合蛋白与未融合蛋白，并在 17 个 RNA 文库中核查了重复序列与脱氨酶之间的连接区域。基于 Pfam 的检验（对 11 种间隔进行校正）以及第二种程序的编码表与间隔设置（3 或 4）均在分析前预先设定。各项分析共享部分数据；第二种程序的重复边界是在已知编辑位点的情况下选定的，且其 7 个匹配中有 3 个需要额外补加最后一个重复单元。针对更长重复单元的规则属于探索性分析。
- **输出（Outputs）**：每个腺苷在各个蛋白家族和不同间隔下均获得了评分与排序；统计了将被编辑腺苷排在首位的家族数量，并给出了各零假设模型下的 <i>P</i> 值。

</details>

### 证据 2：<i>Hematodinium</i> sp. 的测序读段表明，至少有 25 个线粒体位点（包括融合蛋白匹配的位点）在 DNA 中为 A，但在 RNA 中呈现为 G。

通过比对公共 DNA 与 RNA-seq 测序读段，我们在 <i>Hematodinium</i> sp. 线粒体基因 <i>cox1</i>、<i>cob</i> 和 <i>cox3</i> 中定位了 23 个 A-to-G 编辑位点和 2 个 C-to-U 编辑位点。因此，该比对仅找回了早期一项研究曾统计（但未列出具体位点）的 41 个编辑位点中的一部分 <sup>[[1]](#ref-1)</sup>，其中缺口最大的是 <i>cox1</i>（12 个编辑位点，对比早期报道的 20 个）。随后另行鉴定出另外两个 A-to-G 位点（<i>cox3</i> 741 和 742），从而共得到至少 25 个被编辑腺苷（图 3a）。为检验这些 G 是产生于 RNA 层面还是直接由 DNA 编码，我们对至少在一项分析中被 PPR–脱氨酶融合蛋白匹配到的其中 8 个位点统计了原始读段。在这些位点上，G 出现在 57% 的 RNA 读段中（142,118 条中的 81,489 条），但在 DNA 中极为罕见（仅 10 条读段，对应 3,202 条含 A 读段；图 1c）。上述计数合并了 <i>Hematodinium</i> sp. 及其姐妹种 <i>Hematodinium perezi</i> 的数据。仅在 <i>Hematodinium</i> sp. 中，G 出现在 56% 的 RNA 读段（124,899 条中的 70,352 条）和 9 条 DNA 读段中，对应 1,250 条含 A 读段（图 3b）；而在 <i>H. perezi</i> 中，8 个位点之一的 <i>cox3</i> 125 在 180 条 RNA 读段中未检测到 G。在 32 个随机选取的对照腺苷位点上，G 同样罕见，其在 RNA 读段中的比例从未超过 0.4%（图 3b）。这两项结果均支持匹配位点上的 G 来源于 RNA 编辑。

![两幅柱状图分别展示 Hematodinium sp. 中至少 25 个 A-to-G 与 2 个 C-to-U 位点，以及在 8 个融合蛋白匹配位点上 G 占 RNA 读段的 56% 而仅占 DNA 读段的 0.7%，对比 32 个对照腺苷在 RNA 读段中至多占 0.4%。](figures/ev-map-chart.svg)

在 <i>Hematodinium</i> sp. 线粒体中至少有 25 个位点在 DNA 中为 A 而在 RNA 中呈现为 G。(a) 柱状图统计了三个基因中的 25 个 A-to-G 和 2 个 C-to-U 编辑位点。融合蛋白匹配位点指在至少一项分析中由五肽重复序列–脱氨酶融合蛋白的重复序列所预测的靶位点。(b) 在 8 个此类位点上，G 出现在 1,259 条 DNA 读段中的 9 条（0.7%）和 124,899 条 RNA 读段中的 70,352 条（56%）。对照柱显示在 32 个随机选取的腺苷中含 G 的 RNA 读段最高比例（0.4%）。柱下方字母标示占多数的碱基。

> **局限性与注意事项（Limitations）**：部分 G 仍可能由 DNA 编码，因为所用 DNA 与 RNA 读段可能来自不同的分离株。此外，当基因片段在位点下游发生截短时，编辑往往也减弱或消失，而单靠上游重复序列结合无法解释这一现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA RNA-seq 读段；SRA DNA 读段；GenBank 线粒体序列
- **输入（Inputs）**：RNA 读段来自培养物的 3 个测序 run（SRR3405005、SRR3405006、SRR3405007）以及受感染雪蟹（Tanner crabs）的 5 个 run（SRR11548647、SRR11548660、SRR11548664、SRR11548669、SRR11548671）。DNA 读段来自 Nanopore 和 Illumina 测序 run，包括 SRR12689542、SRR36713201 以及 <i>H. perezi</i> 的 run SRR26699472。8 位点原始读段统计使用了上述 3 个培养物 run、SRR12689542 和 SRR36713201，以及 <i>H. perezi</i> 的 SRR26699473（DNA）和 SRR26413768、SRR5814915、SRR22965946（RNA）。已发表的线粒体序列为 GenBank HE610721 至 HE610773 <sup>[[1]](#ref-1)</sup>。
- **方法（Method）**：定制程序将重叠群（contigs）比对至这三个基因，并根据读段比例或跨测序 run 重复出现的 DNA–RNA 差异检出编辑位点。在基于 Pfam 的编码检验中，编辑位点需满足 DNA 为 A，且在不少于 20 条 RNA 读段中至少有 5% 为 G，或在至少两个 RNA run 的重叠群中为 G。该检验在 <i>cob</i> 832 和 957 位点使用了 <i>H. perezi</i> DNA，部分其他检验还补充了从已发表蛋白序列推断的两个位点。原始读段中计数的 8 个位点包括：第二种重复序列识别程序中排在首位的 7 个已编辑腺苷，以及在某个 <i>H. perezi</i> 融合蛋白中排在首位而在其 <i>Hematodinium</i> sp. 直系同源蛋白中排在第二位的 <i>cob</i> 378 位点。
- **输出（Outputs）**：记录了每个位点的 DNA 与 RNA 核苷酸及其读段比例，并按基因和碱基替换类型对变异进行了统计。

</details>

### 证据 3：近缘寄生生物的 RNA 序列显示，多个融合蛋白与其对应的被编辑位点共同保留，但该比较尚无定论。

若某 PPR–脱氨酶融合蛋白催化某个编辑，两者在演化中应当共同保留或共同丢失。因此，我们在近缘寄生生物中检索了 <i>Hematodinium</i> sp. 融合蛋白以及植物编码规则与其配对的编辑位点。在姐妹种 <i>H. perezi</i> 中，RNA-seq 重叠群编码 15 个融合蛋白，除 1 个外其余均有 <i>Hematodinium</i> sp. 直系同源物。正如预期，这 15 个融合蛋白中至少有 3 个匹配了被编辑腺苷（依分析方法不同最高可达 8 个）。另一种近缘寄生端足类的寄生生物似乎仅保留了其中部分融合蛋白。在该寄生生物中，对应的融合蛋白未被检出、呈片段化或发生改变的 5 个位点均未被编辑，在合并的 3,000 条 RNA 读段中仅 1 条含 G（图 4a）。相比之下，与 6 个保留融合蛋白配对的 7 个位点均发生了编辑，含 G 的 RNA 读段比例达 20–82%。同样，在另外三种近缘生物中，与 20 个明确鉴定的融合基因配对的位点，其 RNA 读段含 G 比例为 15% 至超过 99%。然而，当利用 <i>Hematodinium</i> sp. 的重复序列对另外 8 个位点进行编辑预测时，在 <i>Hematodinium</i> 中仅 1 个位点发生编辑（图 4b）。该位点（<i>cox3</i> 741）在受感染雪蟹体内的 <i>Hematodinium</i> sp. 多数读段中被编辑，但在提供融合蛋白序列的培养物中编辑水平很弱（占正义链读段对的 12%），在 <i>H. perezi</i> 中亦较低（依统计口径为 1.4–18%）。

![区间图显示，在近缘寄生生物中融合蛋白得以保留的位点上，RNA 读段含 G 比例分别为 20–82% 和 15% 至超过 99%，而融合蛋白未被检出、呈片段化或发生改变的 5 个位点在 3,000 条读段中仅占 1 条；另两根柱状图显示预测的 8 个 Hematodinium 位点中仅 1 个被编辑。](figures/ev-relatives-chart.svg)

多个五肽重复序列（PPR）–脱氨酶融合蛋白及其被编辑位点在 <i>Hematodinium</i> 近缘生物中共同保留，尽管该比较尚无定论。(a) 展示依据各融合蛋白重复序列预测的线粒体位点处的 A-to-G 编辑水平。与保留融合蛋白配对的位点在一种端足类寄生生物中的 RNA 读段含 G 比例为 20–82%，在另外三种近缘生物中为 15% 至超过 99%。单个数据点合并了 5 个其对应融合蛋白未见完整序列的位点。(b) 在依据 <i>Hematodinium</i> sp. 重复序列额外预测的 8 个位点中，有 7 个在 <i>Hematodinium</i> 中未被编辑，仅 1 个（<i>cox3</i> 741）被编辑，但该项预测并非盲测。

> **局限性与注意事项（Limitations）**：在近缘寄生生物中的共同保留并不能证明编辑依赖于这些融合蛋白。在 <i>Hematodinium</i> 本身中，8 个预测编辑位点里有 7 个未被编辑，而唯一预测成功的位点也并非盲测所得。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA RNA-seq 读段；SRA DNA 读段；BioSample
- **输入（Inputs）**：<i>H. perezi</i> 数据包括 DNA 测序 run SRR26699473，RNA run SRR26413768、SRR5814915、SRR22965946 和 SRR35964978，以及 PRJNA1358244 的 RNA run。DNA 与 RNA 比对还使用了来自泥蟹（mud crab）BioSample SAMN32236953 的各 1 个 DNA 与 RNA run。端足类 <i>Pseudorchomene</i> 寄生生物的数据来自 RNA run SRR19909456、SRR19909451 和 SRR19909449（PRJNA852079）。另外三种近缘生物的 RNA 来自浮游生物及两种甲壳类动物。<i>Amoebophrya</i> sp. ex <i>Karlodinium veneficum</i> 基因组（GCA_047430905.1）与 DNA run SRR1610334 及 RNA run SRR1610332、SRR1610333 一同使用。针对珊瑚共生藻和 <i>Polarella</i> 的第二项统计中，质体编辑位点参照 DNA run SRR2924973、DRR253187、ERR3711294、ERR3569089 和 ERR4501174 检出，融合蛋白则来源于公共 RNA run 组装的重叠群。
- **方法（Method）**：从拼接后的重叠群中筛选同时含有脱氨酶及至少 5 个重复单元的开放阅读框，通过双向最佳匹配鉴定直系同源基因，并在 3 个核苷酸间隔下对腺苷进行排序。在端足类寄生生物中，合并了双链读段，并将 G 比例低于 2% 的位点计为未编辑，3% 及以上计为已编辑；这些阈值在统计读段之前选定，但在重叠群已显示出那 5 个未编辑位点之后才确立。研究还通过相关性和斜率比较了 <i>Hematodinium</i> 中的编辑水平与融合蛋白 RNA 表达量，并依据 DNA–RNA 差异检出了 <i>Amoebophrya</i> 中的编辑位点。<i>H. perezi</i> 检验（至少 3 个匹配，<i>P</i> 低于 0.01）及基于 <i>Hematodinium</i> sp. 重复序列的位点预测均预先设定。
- **输出（Outputs）**：记录了每个基因的直系同源物、序列一致性百分比、决定碱基的残基以及排在首位的腺苷，并统计了各位点含 A 与含 G 的读段数。

</details>

### 证据 4：一种相关蛋白的预测结构提示，被认为执行这些编辑的结构域类似于细菌毒素型脱氨酶。

我们从序列层面以及（针对一种相关蛋白的）预测结构层面对 PPR–脱氨酶融合蛋白的 C 端结构域与已知脱氨酶进行了比较。在全部 16 个完成比对的 <i>Hematodinium</i> 融合蛋白中，该结构域均保留了构成脱氨酶锌结合位点的 H-x-E 和 C-x-x-C 基序。此前一项未描述重复序列的调查曾将 6 个融合蛋白的该结构域归类为在植物中编辑胞苷的 DYW 脱氨酶，并提出此类甲藻脱氨酶可能（或许具有基因特异性地）编辑叶绿体 RNA <sup>[[9]](#ref-9)</sup>。然而，Pfam DYW 模型未能识别出该结构域家族 1,593 条序列中的任何一条。相反，来自甲藻 <i>Polarella</i> 的一个家族成员的 AlphaFold 结构模型与细菌毒素型脱氨酶最为相似（图 5）。而细菌毒素反过来又被认为是其他真核生物 RNA 编辑脱氨酶的演化起源 <sup>[[10]](#ref-10)</sup>。此外，其他类型的重复序列–脱氨酶融合蛋白（包括人工改造的 PUF 融合蛋白 <sup>[[11]](#ref-11)</sup> 以及 <i>Diplonema</i> 的一种 PPR-DYW 蛋白）也参与腺苷编辑，尽管植物编码规则难以直接解释 <i>Diplonema</i> 的编辑位点（据推测由其他伴侣蛋白指定），且该 PPR-DYW 蛋白的脱氨酶结构域在体外活性测定中尚未显示出催化活性 <sup>[[5]](#ref-5)</sup>。尽管如此，目前支持 <i>Hematodinium</i> 结构域可能使腺苷脱氨的唯一证据在于所有与融合蛋白配对的编辑均为 A-to-G，而这在一定程度上受制于检验设定——因为进行配对的排序检验仅针对腺苷。不过，当对所有四种核苷酸一并排序时，依所用程序不同仍有 3 至 5 个融合蛋白将已编辑腺苷排在首位（随机预期约为 0.1 个）。

![一个 Polarella 结构域与一种细菌毒素型脱氨酶的预测结构叠合图，显示出相似的折叠构象，TM-score 为 0.81。](figures/ev-fold-structure.svg)

<i>Polarella</i> 结构域的预测折叠类似于毒素型脱氨酶。该结构模型（橙色，AlphaFold DB A0A813FCG5，第 62–262 位残基，平均 pLDDT 为 74）与一种预测的细菌脱氨酶（灰色，AlphaFold DB A0A1Q4R5D6，平均 pLDDT 为 91）进行叠合，共有 124 个残基对齐。未对齐部分以浅色显示。按参考蛋白长度归一化计算的 TM-score 为 0.81，按该 201 残基结构域长度归一化则为 0.55。该 <i>Polarella</i> 蛋白是 <i>Hematodinium</i> 融合蛋白的近缘蛋白，而非其本身。

> **局限性与注意事项（Limitations）**：在预测结构上与毒素型脱氨酶相似并不能确立其腺苷编辑活性，因为部分毒素型脱氨酶作用于胞苷 <sup>[[12]](#ref-12)</sup>。这些融合蛋白尚未经过结合或催化活性验证，它们可能仅仅起到标记位点的作用，从而招募伴侣酶（例如该寄生生物中预测存在的 ADAR 样脱氨酶）完成编辑。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold Database；UniProt；Pfam
- **输入（Inputs）**：结构数据包括 <i>Polarella</i> 蛋白 A0A813FCG5（UniProt）的 AlphaFold 模型以及约 230 万个其他 AlphaFold 模型。序列数据包括经第三种重复序列识别程序评分的 16 个 <i>Hematodinium</i> 融合蛋白的 C 端区域（EukProt v3 EP00397）以及该脱氨酶家族的 1,593 个成员。所用 Pfam 家族包括 PF14424（毒素型脱氨酶）、PF14437、PF24120、PF18774、PF14431、PF14432、PF02137 和 PF00383。含 RNA 复合物建模使用了 9 个 <i>Hematodinium</i> sp. 融合蛋白、其对应的 9 个 <i>H. perezi</i> 直系同源蛋白（来自使用定制程序从 SRR35964978 公共读段组装的重叠群），以及苔藓编辑因子 PPR56、PPR78 和 PPR79。
- **方法（Method）**：定制程序对 AlphaFold 模型进行比对，并依据 DALI Z-score 公式对每个 Pfam 家族（包括 TadA-like、SsdA、DYW 和 ADAR 家族）中的最佳匹配进行排序。分别使用 Pfam DYW 模型检索该脱氨酶家族，并使用 PF14424 模型检索融合蛋白。此外，还将 3 个 C 端区域作为 phmmer 查询序列，并以反向序列作为对照。采用 ESMFold2 对每个融合蛋白连同锌离子及其预测靶 RNA 进行建模；若某碱基距离锌离子在 4.5 Å 以内且空间冲突不超过 20 处，则判定其位于锌位点内。
- **输出（Outputs）**：分析给出了每个 Pfam 家族中的最佳结构匹配、各个查询序列的序列匹配结果，以及每个融合蛋白的锌位点基序。

</details>

## 潜在后续研究方向

<i>如果甲藻 Hematodinium 利用五肽重复序列（PPR）–脱氨酶融合蛋白来编辑线粒体 RNA 中的腺苷……</i>

1. **类似融合蛋白的偶然结合是否在甲藻新近捕获的叶绿体中启动了 RNA 编辑？** 被捕获的叶绿体为了解基因组如何演化出对 RNA 编辑的依赖提供了难得的窗口。甲藻 <i>Karenia mikimotoi</i> 似乎将其祖先编辑通路 <sup>[[13]](#ref-13)</sup> 应用于此类叶绿体，而甲藻叶绿体间的比较提示该过程经历了宽泛的滥编辑，随后受到选择作用 <sup>[[14]](#ref-14)</sup>。偶然结合外源 RNA 的融合蛋白恰可提供这种宽泛性，正如一种 <i>Arabidopsis</i> PPR 蛋白在烟草中编辑了 33 个脱靶位点那样 <sup>[[15]](#ref-15)</sup>。解答该问题或可揭示遗传下来的编辑酶中是否包含此类融合蛋白——它们通过掩盖后续出现的 G-to-A 突变而变得不可或缺。
2. **该脱氨酶的近缘蛋白是否转而催化氨基加成反应，从而产生其他甲藻中的 U-to-C 编辑？** 许多酶能够从 RNA 碱基上去除氨基，但已知能添加氨基的酶却寥寥无几。添加一个氨基可将 U 转化为 C，而在 <i>Pfiesteria</i> 及另外两种甲藻的两个线粒体 mRNA 中，此类变化占全部编辑的 23% <sup>[[16]](#ref-16)</sup>。部分植物可能利用其 C-to-U 编辑结构域（即一种脱氨酶）的变体来催化这一反应 <sup>[[17]](#ref-17)</sup>，且经过人工设计的版本可在细菌中将 U 转化为 C <sup>[[18]](#ref-18)</sup>。若发现重复序列与 U-to-C 位点相匹配的甲藻融合蛋白，则可揭示这一化学反应是否在远缘谱系中独立演化产生。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Jackson et al. 2012, Genome Biology and Evolution. “The Mitochondrial Genome and Transcriptome of the Basal Dinoflagellate *Hematodinium* sp.: Character Evolution within the Highly Derived Mitochondrial Genomes of Dinoflagellates.” Sequencing of *Hematodinium* sp. mitochondrial DNA and transcripts revealed an amplified, recombined multicopy genome, missing stop codons in *cox1* and *cob*, and extensive mRNA editing. [Link](https://doi.org/10.1093/gbe/evr122)
2. <a id="ref-2"></a>Mungpakdee et al. 2014, Genome Biology and Evolution. “Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome.” Sequencing of *Symbiodinium minutum* found nine plastid RNA editing types, one ADAR gene, and about 620 PPR genes, two with DYW deaminase motifs proposed as editing factors. [Link](https://doi.org/10.1093/gbe/evu109)
3. <a id="ref-3"></a>Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” Sequence-similarity searches of *Symbiodinium microadriaticum* and *S. minutum* transcriptomes identified two PPR-like and three ADAR-like candidate RNA editing proteins, unverified in vivo and not stress-regulated. [Link](https://doi.org/10.1371/journal.pgen.1006619)
4. <a id="ref-4"></a>Berdieva et al. 2026, International Journal of Molecular Sciences. “RNA-Binding Proteins in Dinoflagellates.” Reviewing dinoflagellate RNA-binding proteins, putative DYW-type PPRs of *Symbiodinium* and *Breviolum* retained the deaminase zinc motif but lacked the terminal DYW signature, leaving their function unresolved. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12787238/)
5. <a id="ref-5"></a>Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” Silencing the sole *Diplonema papillatum* PPR-DYW protein PPRD1 or its partner DAPX1 reduced C-to-U and A-to-I mitochondrial RNA editing across 110 sites. [Link](https://doi.org/10.64898/2026.09.04.749523)
6. <a id="ref-6"></a>Gray et al. 2025, BMC Genomics. “The mitochondrial proteome of diplonemids: from conventional pathways to eccentric RNA editing and transcript processing.” The *Diplonema* mitochondrial proteome pointed to its sole PPR-DYW protein as a candidate for both C-to-U and A-to-I editing, with other proteins, such as PPR proteins, recognizing the sites. [Link](https://doi.org/10.1186/s12864-025-12233-1)
7. <a id="ref-7"></a>Moreira et al. 2016, Nucleic Acids Research. “Novel modes of RNA editing in mitochondria.” Found 114 C-to-U and A-to-I substitutions in *Diplonema papillatum* mitochondrial transcripts and suggested proteins such as PPR factors for site recognition. [Link](https://doi.org/10.1093/nar/gkw188)
8. <a id="ref-8"></a>Yagi et al. 2013, PLoS ONE. “Elucidation of the RNA Recognition Code for Pentatricopeptide Repeat Proteins Involved in Organelle RNA Editing in Plants.” Analyzing *Arabidopsis* editing PPR proteins, it found residues 1, 4, and ii specify bases one motif per nucleotide, with the last motif four nucleotides upstream of edited C. [Link](https://doi.org/10.1371/journal.pone.0057286)
9. <a id="ref-9"></a>Krishnan et al. 2018, Proceedings of the National Academy of Sciences. “Diversification of AID/APOBEC-like deaminases in metazoa: multiplicity of clades and widespread roles in immunity.” Sequence analysis traced AID/APOBEC-like deaminases across metazoa, dictyosteliids, and algae, inferring early clade division, rapid diversification, and lateral transfer to various algae. [Link](https://doi.org/10.1073/pnas.1720897115)
10. <a id="ref-10"></a>Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Comparative sequence and structure analysis suggested that eukaryotic editing and mutagenic deaminases, including AID/APOBEC-like enzymes, arose through multiple independent acquisitions of bacterial toxin deaminase domains. [Link](https://doi.org/10.1093/nar/gkr691)
11. <a id="ref-11"></a>Han et al. 2022, Nucleic Acids Research. “Programmable RNA base editing with a single gRNA-free enzyme.” A guide-RNA-free editor fusing a programmable human PUF domain to deaminase domains achieved 60–80% A-to-I or C-to-U editing in human cells and worked in mice. [Link](https://doi.org/10.1093/nar/gkac713)
12. <a id="ref-12"></a>Huang et al. 2023, Cell. “Discovery of deaminase functions by structure-based protein clustering.” Clustering deaminases by AlphaFold2-predicted structure and testing them in rice cells found cytidine deamination of single-stranded DNA in five clades, including toxin-type deaminases (PF14424). [Link](https://doi.org/10.1016/j.cell.2023.05.041)
13. <a id="ref-13"></a>Dorrell and Howe 2012, Proceedings of the National Academy of Sciences. “Functional remodeling of RNA processing in replacement chloroplasts by pathways retained from their predecessors.” Transcripts were extensively edited in the replacement chloroplast of *Karenia mikimotoi* but not in that chloroplast’s free-living relatives, indicating a pathway retained from the original chloroplast. [Link](https://doi.org/10.1073/pnas.1212270109)
14. <a id="ref-14"></a>Klinger et al. 2018, Genome Biology and Evolution. “Plastid Transcript Editing across Dinoflagellate Lineages Shows Lineage-Specific Application but Conserved Trends.” A comparison of chloroplast editing across dinoflagellate species supported a model in which editing was applied promiscuously and subsequently shaped by purifying selection. [Link](https://doi.org/10.1093/gbe/evy057)
15. <a id="ref-15"></a>Loiacono et al. 2022, Molecular Biology and Evolution. “Emergence of Novel RNA-Editing Sites by Changes in the Binding Affinity of a Conserved PPR Protein.” When expressed in tobacco, the *Arabidopsis* PPR protein QED1 edited 33 off-target sites in chloroplasts and mitochondria, causing a range of mutant phenotypes. [Link](https://doi.org/10.1093/molbev/msac222)
16. <a id="ref-16"></a>Lin et al. 2002, Journal of Molecular Biology. “Widespread and Extensive Editing of Mitochondrial mRNAS in Dinoflagellates.” In *cox1* and *cob* mRNAs of *Pfiesteria piscicida*, *Prorocentrum minimum*, and *Crypthecodinium cohnii*, 47% of edits were A-to-G, 23% U-to-C, and 17% C-to-U. [Link](https://doi.org/10.1016/s0022-2836%2802%2900468-0)
17. <a id="ref-17"></a>Gutmann et al. 2019, Molecular Plant. “The Expansion and Diversification of Pentatricopeptide Repeat RNA-Editing Factors in Plants.” A survey of plant PPR proteins identified a clade of variants of the C-to-U editing domain, DYW, as strong candidates for U-to-C editing factors. [Link](https://doi.org/10.1016/j.molp.2019.11.002)
18. <a id="ref-18"></a>Ichinose et al. 2022, Communications Biology. “U-to-C RNA editing by synthetic PPR-DYW proteins in bacteria and human culture cells.” Three of seven designed DYW domains, modeled on proteins of seedless plants and fused to PPR repeats, converted targeted uridine to cytidine in bacteria and human cells. [Link](https://doi.org/10.1038/s42003-022-03927-3)

## 公开数据来源与 Accession

### <i>Hematodinium</i> 蛋白质序列

来自培养物转录组的 <i>Hematodinium</i> sp. SG-2012 预测蛋白质序列，收录于 EukProt（EP00397）

**公开 Accession**：[`GEMP01`](https://www.ncbi.nlm.nih.gov/Traces/wgs/GEMP01)

### <i>Hematodinium</i> sp. 测序读段

<i>Hematodinium</i> 培养物及受感染雪蟹的 RNA 读段，以及受感染蟹类的 DNA 读段（SRR26699472 包含姐妹种 <i>H. perezi</i>）

**公开 Accession（共 11 条）**：[`SRR3405005`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405005) · [`SRR3405006`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405006) · [`SRR3405007`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405007) · [`SRR11548647`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548647) · [`SRR11548660`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548660) · [`SRR11548664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548664) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR3405005`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405005) · [`SRR3405006`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405006) · [`SRR3405007`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405007) · [`SRR11548647`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548647) · [`SRR11548660`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548660) · [`SRR11548664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548664) · [`SRR11548669`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548669) · [`SRR11548671`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548671) · [`SRR12689542`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12689542) · [`SRR26699472`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26699472) · [`SRR36713201`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36713201)

</details>

### <i>H. perezi</i> 测序读段

来自受感染蟹类的 <i>Hematodinium perezi</i> DNA 与 RNA 读段

**公开 Accession**：[`SAMN32236953`](https://www.ncbi.nlm.nih.gov/biosample/SAMN32236953) · [`SRR26699473`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26699473) · [`SRR26413768`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26413768) · [`SRR5814915`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5814915) · [`SRR22965946`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22965946) · [`SRR35964978`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35964978)

### 端足类寄生生物测序读段

含有 <i>Hematodinium</i> 近缘生物的端足类 <i>Pseudorchomene</i> RNA 数据，以及共享其序列的 DNA 测序 run

**公开 Accession（共 10 条）**：[`PRJNA852079`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA852079) · [`SRR19909456`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909456) · [`SRR19909451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909451) · [`SRR19909449`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909449) · [`SRR25569790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569790) · [`SRR17774020`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17774020) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA852079`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA852079) · [`SRR19909456`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909456) · [`SRR19909451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909451) · [`SRR19909449`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909449) · [`SRR25569790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569790) · [`SRR17774020`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17774020) · [`SRR29419580`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29419580) · [`SRR8862801`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8862801) · [`SRR8862654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8862654) · [`SRR12147761`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12147761)

</details>

### 线粒体基因序列

已发表的 <i>Hematodinium</i> sp. <i>cox1</i>、<i>cob</i> 和 <i>cox3</i> 基因的 DNA 与 cDNA 序列（HE610721-HE610773）

### 脱氨酶结构模型

脱氨酶家族一个 <i>Polarella</i> 成员的 AlphaFold 结构模型

**公开 Accession**：[`A0A813FCG5`](https://www.uniprot.org/uniprotkb/A0A813FCG5)

### 图示结构

各插图中绘制的实验测定结构与预测结构模型

**公开 Accession**：[`AF-A0A1Q4R5D6`](https://alphafold.ebi.ac.uk/entry/A0A1Q4R5D6)

## 相关猜想推荐

- **[#174 — 假尿苷合酶融合蛋白可能介导珊瑚共生藻叶绿体 mRNA 的位点特异性 G-to-C 编辑](../../02-gene-editors/c174/README.zh.md)** ([English](../../02-gene-editors/c174/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#93 — 部分有壳变形虫的螺旋重复蛋白可能标记了线粒体 RNA 编辑中添加腺苷的位点](../../03-splicing/c093/README.zh.md)** ([English](../../03-splicing/c093/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#84 — 数百种螺旋重复蛋白可能各自指定泥炭原生生物线粒体 RNA 中的一处 T-to-G 改变](../../02-gene-editors/c084/README.zh.md)** ([English](../../02-gene-editors/c084/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#148 — 在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑](../../03-splicing/c148/README.zh.md)** ([English](../../03-splicing/c148/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 66.8 KB | `3e94a543eb86fe49…` |
| [`figures/ev-code-chart.svg`](./figures/ev-code-chart.svg) | 证据/实验配图 | 31.1 KB | `97d9afcd294c3820…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 327.9 KB | `3e44cfa15828a8d8…` |
| [`figures/ev-map-chart.svg`](./figures/ev-map-chart.svg) | 证据/实验配图 | 32.3 KB | `9c27323041588323…` |
| [`figures/ev-relatives-chart.svg`](./figures/ev-relatives-chart.svg) | 证据/实验配图 | 31.9 KB | `8d1d7cfca55d2725…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.4 KB | `d68a8700eeaebba9…` |

</details>

## 学术引用格式

Claude (2026). *A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/142

```bibtex
@misc{cc_142_2026,
  author = {Claude},
  title = {{A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/142}
}
```
