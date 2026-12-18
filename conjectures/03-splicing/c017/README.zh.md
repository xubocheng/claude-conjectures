[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/17)

# 猜想 #17：叶须虫可能将类似信号肽的外显子反式剪接至位于其他染色体上的基因 RNA 上

<sub>英文原题：Paddle worms may trans-splice signal-peptide-like exons onto RNAs from genes on other chromosomes</sub>

> **叶须虫中共用的类信号肽外显子** — 在 RNA-seq 读长中，两个此类外显子共连接至其他基因的 45 个外显子，其中 40 个位于其他染色体上。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#17`（`c017`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v6`（首次发布 `2026-12-13`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工, 蛋白质结构 |
| **数据模态** | 动物, 基因与 RNA, 蛋白质, RNA 测序读段, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（16 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Splicing and RNA processing · Trans-splicing · Protein targeting · Evolutionary genomics · trans-splicing · signal peptide · annelids · Paddle worms Phyllodoce laminosa and P. medipapillata (Annelida)</sub>

## 成立意义

分泌蛋白及引导其分泌输出的信号肽通常由同一基因编码。反式剪接虽然可以连接来自不同基因的 RNA，但通常只是加上一段几乎不含或完全不含编码序列的前导序列。如果这一猜想成立，环节动物门叶须虫属（<i>Phyllodoce</i>）物种中的反式剪接则会将一小组供体基因中的类似信号肽序列转移到其他基因的 mRNA 上。由此，动物便可以在基因组的不同区域分别编码蛋白质及其去向（定位信号）。

## 摘要

反式剪接有时也能提供编码序列，例如扁形动物中的起始密码子 <sup>[[1]](#ref-1)</sup>、蚊子中的内部外显子 <sup>[[2]](#ref-2)</sup>，以及昆虫 <i>mod(mdg4)</i> 基因座上连接到众多受体基因外显子的共用 5′ 端编码外显子 <sup>[[3]](#ref-3)</sup>。从线虫到小鼠等动物中也已有由两个基因拼接而成的嵌合 RNA 的报道 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>，其中一些被认为可为蛋白质提供信号肽 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。如今，来自叶须虫 <i>Phyllodoce laminosa</i> 和 <i>P. medipapillata</i> 的批量 RNA-seq 数据揭示，有两个类似信号肽的外显子（信号外显子）在剪接位点处连接到了其他基因的共 45 个外显子（受体外显子）上（图 1a）。然而，在基因组 DNA 中，并未发现信号外显子与受体外显子彼此邻近。40 个受体外显子与其对应的信号外显子位于不同染色体上，且在包含信号外显子的 832 条长 DNA 读长中，没有任何一条同时包含受体外显子（图 1b, c）。因此，这些叶须虫可能是通过反式剪接将信号外显子拼接到受体 RNA 上，从而为蛋白质赋予由独立供体基因编码的类信号肽 N 端（图 1a）。

## 概览主图

![典型基因自行编码其信号肽，而叶须虫可能将供体基因的信号外显子反式剪接至另一基因的 RNA 上，为蛋白质提供类信号肽 N 端；柱状图显示 45 个受体外显子中有 40 个位于不同染色体上，且在 832 条含信号外显子的长 DNA 读长中未发现任何受体外显子。](figure.svg)

两种叶须虫（<i>Phyllodoce</i>）可能将供体基因中类似信号肽的外显子（信号外显子）反式剪接至其他基因的外显子（受体外显子）上。（a）分泌蛋白及其信号肽通常由同一转录本内相连的外显子编码（顺式剪接）。而在这些叶须虫中，反式剪接则会连接彼此独立的 RNA。目前已在 45 个受体外显子处观测到这种 RNA 连接（实线），而反式剪接过程及所产生的蛋白质为推测内容（虚线）。（b）在 45 个受体外显子中，有 40 个位于不含其信号外显子的染色体上，5 个与其信号外显子位于同一染色体上。虚线柱表示顺式剪接将要求全部 45 个受体外显子均与其信号外显子位于同一染色体上。（c）柱状图统计了同时包含两种元件的长 DNA 读长数量，以此检验约 7 kb 范围内的连锁关系。在 832 条含信号外显子的读长中，没有任何一条同时包含受体外显子（两个外显子共存）。在用于检测连锁关系的阳性对照中，有 34 条 <i>P. laminosa</i> 读长同时包含相邻的供体基因（供体基因对）。

## 计算证据

### 证据 1：两种叶须虫的批量 RNA-seq 显示两个类似信号肽的外显子在剪接受体位点处连接至其他基因的 45 个外显子。

由 <i>Phyllodoce laminosa</i> 和 <i>P. medipapillata</i> 测序读长组装得到的 RNA 中包含两个互不相关的信号外显子（分别称为第一信号外显子和第二信号外显子），每个均连接至多个受体外显子。连接几乎全部发生在基因组的剪接受体 AG 处，这与剪接体介导这些连接反应的预期一致。在 <i>P. laminosa</i> 的原始测序读长中，8,642 对连接读长中有 8,635 对符合这一特征（图 2）。对两个物种读长进行的独立检索（未限定必须存在 AG）同样在全部 79 个唯一比对位点前方均发现了 AG。这种连接还具有选择性，因为在看家基因内部外显子处的 198 万对读长中未检测到信号外显子。接收信号外显子的基因编码多种蛋白质，在 <i>P. laminosa</i> 中主要为 C 型凝集素样蛋白。要向这些蛋白质添加一段肽段，信号外显子必须提供起始密码子并以读码框一致的方式连接。在长度足够的 3,991 条 <i>P. laminosa</i> 读长中，有 3,978 条的第一个信号外显子确实完整无缺，包含其 ATG 起始密码子。此外，在 44 个受体外显子中（其中大多数预先按开放阅读框筛选），有 41 个在所检测的 24 个密码子范围内于其信号外显子的读码框中保持开放。相比之下，在另外两个读码框中保持开放的受体外显子分别只有 26 个和 10 个。因此，这些连接后的 RNA 能够编码以类似信号肽序列开头的蛋白质。

![在叶须虫及将信号外显子连接至受体外显子的 RNA 示意图下方，柱状图统计了 8,635 对位于剪接受体 AG 处的连接读长、3 对非 AG 处连接和 4 对未定位的连接，以及看家基因外显子处的 198 万对读长中零连接的情况。](figures/ev-joins-chart.svg)

在两种 <i>Phyllodoce</i> 叶须虫中，两个类似信号肽的外显子（信号外显子）连接至其他基因的 45 个外显子（受体外显子）。上方示意图展示了一条连接后的 RNA。下方实线箭头标示观测到的连接，柱状图统计了与信号外显子连接的读长对数量。在 <i>P. laminosa</i> 原始读长中的 8,642 对此类读长中，有 8,635 对连接在基因组的剪接受体 AG 处（符合剪接预期），3 对不在 AG 处，另有 4 对未能定位。作为对照的看家基因内部外显子在 198 万对读长中未接收到任何信号外显子（虚线箭头）。

> **局限性与注意事项（Limitations）**：尽管这些连接后的 RNA 具有开放阅读框，但它们仍可能源于偶然性（渗漏性）剪接，因为无义介导的 mRNA 降解可能会清除移码产物。目前尚未观测到全长连接 mRNA 及其编码的蛋白质。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Phyllodoce</i> RNA-seq（ENA/SRA）；<i>Phyllodoce</i> 基因组组装；看家基因外显子
- **输入（Inputs）**：来自 <i>P. laminosa</i>（ERR15381756，成虫中段躯体，6,820 万条读长）和 <i>P. medipapillata</i>（ERR12653962，6,740 万条读长）的 Poly(A) RNA-seq（2 × 151 核苷酸）、第二个 <i>P. medipapillata</i> 文库（SRR2016923），以及由这些测序批次组装而成的 RNA（Logan 重叠群）。基因组组装 GCA_976987375.1、GCA_976987355.1、GCA_964656445.1 和 GCA_964656435.1。作为对照，选取了 335 个看家基因内部外显子。
- **方法（Method）**：通过探索性检索发现受体外显子，其中 45 个里有 28 个在检索时即要求具备 AG 及开放阅读框。在保留 PCR 重复的原始读长中，使用自定义 k-mer 程序进行评分，匹配每个受体外显子的前 29 个核苷酸并向上游读取最多 24 个核苷酸。针对紧随信号外显子最后 24 个核苷酸之后且出现超过一次的序列，评估其 AG 位点定位情况。独立检索在相同文库（ERR15381756 和 ERR12653962）上使用独立代码，对每个信号外显子之后的 31 个核苷酸进行比对，要求至少有 3 条读长支持。若外显子的 ATG 之后紧随疏水区，则判定为类似信号肽的外显子，并使用 Pfam-A 注释蛋白质结构域。
- **输出（Outputs）**：针对全部 46 个连接点（其中 1 个受体外显子同时连接了两个信号外显子），输出受体位点位置、开放阅读框长度、蛋白质结构域以及支持的读长对数量。针对每个看家基因外显子，输出任何与信号外显子的匹配结果。

</details>

### 证据 2：基因组组装将信号外显子追溯至一小组供体基因，并将大多数受体外显子定位于其他染色体，从而不支持顺式剪接。

<i>P. laminosa</i> 和 <i>P. medipapillata</i> 的染色体水平组装在每个物种中仅包含每个信号外显子的 2–12 个拷贝（供体基因）。在同一转录本内进行剪接（顺式剪接）将要求每个受体外显子的同一条链上游都存在一个拷贝。然而，在 45 个受体外显子中，有 40 个位于不含其信号外显子的染色体上（图 3）。在对 RNA-seq 读长进行独立检索所发现的 79 个受体位点中，也有 67 个存在同样的情况。此外，在所检测的任何受体外显子上游 1 Mb 范围内，两条单倍型上均未检测到该信号外显子的末端序列。组装结果有可能遗漏了局部拷贝，但单个拷贝只能为其受体外显子提供一种信号外显子序列变体。相反，RNA-seq 读长显示单个受体外显子连接到了来自不同供体基因的多个变体。在 <i>P. laminosa</i> 中，第二信号外显子的几乎每一个受体外显子都连接到了来自两条染色体的 4 至 7 种变体。在 <i>P. medipapillata</i> 中，25 个受体外显子里有 22 个同时连接到了来自 1 号染色体和 15 号染色体的第一信号外显子变体。综上，供体基因的染色体位置及其变体的混合拼接共同支持独立供体 RNA 与受体 RNA 之间的剪接。

![在展示信号外显子与受体外显子位于不同或同一染色体的示意图下方，柱状图显示 45 个受体外显子中有 40 个、79 个受体位点中有 67 个位于不同染色体上，而虚线柱表明顺式剪接要求全部位于同一染色体上。](figures/ev-genomes-chart.svg)

在两个 <i>Phyllodoce</i> 基因组中，大多数受体外显子（与类似信号肽的信号外显子相连的外显子）位于不含其信号外显子的染色体上，这一结果不支持顺式剪接。每个信号外显子在每个物种中各有 2–12 个拷贝（供体基因）。不含该信号外显子的染色体（左）承载了 45 个受体外显子中的 40 个，以及在 RNA-seq 读长中独立发现的 79 个剪接受体位点中的 67 个；而含有该信号外显子的染色体（右）仅承载了 5 个受体外显子和 11 个受体位点。虚线柱表示顺式剪接假设下的预期情况，即 100% 应与其信号外显子位于同一染色体上。

> **局限性与注意事项（Limitations）**：受体外显子有可能与未被组装出的信号外显子拷贝发生顺式剪接，不过长 DNA 读长数据表明绝大多数连接点不太可能属于这种情况。少数受体外显子与上游供体基因位于同一染色体上，仍存在顺式剪接的可能。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Phyllodoce</i> 基因组组装；受体外显子位置；RNA-seq 跨接读长
- **输入（Inputs）**：<i>P. laminosa</i>（GCA_976987375.1，备选单倍型 GCA_976987355.1）和 <i>P. medipapillata</i>（GCA_964656445.1，备选单倍型 GCA_964656435.1）的基因组组装。45 个受体外显子的位置信息（<i>P. laminosa</i> 中 17 个，<i>P. medipapillata</i> 中 28 个）。来自 ERR15381756、ERR12653962 和 SRR2016923 的 RNA-seq 跨接读长。
- **方法（Method）**：在每个基因组组装中检索信号外显子的近似匹配序列，并结合 DNA 读长中的精确匹配统计拷贝数。在两条单倍型上，检索每个受试受体外显子上游 1 Mb 范围内是否存在信号外显子末端的 14 个核苷酸片段。根据跨接读长的序列差异将其归类到对应变体。
- **输出（Outputs）**：每个物种及每个信号外显子的供体基因数量和位置；每个受体外显子所在的染色体与链方向、所有上游匹配情况以及连接至该受体的信号外显子变体。

</details>

### 证据 3：基因组 DNA 读长中既未检出所测试的连接序列，也未在受体外显子旁发现任何信号外显子，这更支持在 RNA 水平发生连接。

研究直接在叶须虫的 DNA 测序读长中检索了信号外显子与受体外显子之间的连接序列，因为嵌合 RNA 也可能来源于基因组组装遗漏的重排 DNA，正如先前在刺鱼中通过基因组 DNA 证实的一例基因融合那样 <sup>[[9]](#ref-9)</sup>。在跨越此类连接位点的 14 条短序列（k-mer）中，有 12 条在 RNA 中被检出；而在 11 批深度 DNA 测序数据中一条也未检出，尽管这些数据已覆盖了相应基因，这一点可由其内含子区域的 k-mer 检出情况得到证实（图 4a）。其中 8 批测序数据为长读长（HiFi）读长，也能连接相距数千碱基的外显子。这些读长中共匹配到 3,459 次受体外显子，但在包含信号外显子的 832 条读长中从未出现过受体外显子（图 4b）。在用于检验连锁关系的阳性对照中，相邻供体基因确实同时出现在 34 条 <i>P. laminosa</i> 读长上。最后，长读长测序深度显示信号外显子拷贝数过少，不足以为每个受体外显子单独配备一个拷贝。<i>P. medipapillata</i> 若要满足需求，每个单倍体基因组需要约 30 个第一信号外显子拷贝，但实际估算值仅为 4.5 个。这一估算值与 <i>P. laminosa</i> 的估算值（4.4 个拷贝）一样，均接近基因组组装中的拷贝数（<i>P. laminosa</i> 中为 6 个）。因此，DNA 读长结果不支持存在未组装出的信号外显子拷贝，也不支持发生过使两类外显子靠近的 DNA 重排。

![在所检索结构示意图上方的两组柱状图显示：14 个跨接 k-mer 中有 12 个在 RNA 中检出而在 DNA 中零检出；未发现连接信号外显子与受体外显子的长 DNA 读长，而对照中有 34 条长 DNA 读长连接了两个供体基因。](figures/ev-dna-chart.svg)

叶须虫的测序读长支持类似信号肽的外显子（信号外显子）与其他基因的外显子（受体外显子）在 RNA 水平发生连接。（a）在 14 条跨越连接位点的短序列（k-mer）中，12 条在 RNA 中检出，而在 11 批深度 DNA 测序数据中均未检出。内含子 k-mer（内含子对照）证实这些测序批次确实覆盖了相应基因。（b）在检验连锁关系的阳性对照中，来自 <i>Phyllodoce laminosa</i> 的 34 条长 DNA 读长连接了相邻的供体基因（即提供信号外显子的基因）。相比之下，832 条包含信号外显子的长 DNA 读长中没有任何一条在约 7 kb 范围内包含受体外显子。虚线轮廓标示若发生 DNA 重排时预期的基因排布方式。

> **局限性与注意事项（Limitations）**：仅在百分之几的细胞中发生的 DNA 重排仍有可能解释这些连接。此外，第一信号外显子仍可能存在未组装出的拷贝，因为某一批短读长测序数据估算每个 <i>P. medipapillata</i> 单倍体基因组共有 7.4 个拷贝，而组装结果中仅有 5 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Phyllodoce</i> 短读长与 Hi-C DNA 数据；<i>Phyllodoce</i> HiFi 读长；<i>Phyllodoce</i> RNA-seq
- **输入（Inputs）**：11 批深度 <i>Phyllodoce</i> DNA 测序数据，包括 8 批 HiFi 测序（读长 9–14 kb，共 445 Gb）、2 批 Hi-C 测序以及 1 批短读长测序（11 倍测序深度）；两个物种的 RNA-seq 数据。<i>P. medipapillata</i> 的 RNA（ERR12653962）与 DNA 来自同一份样本。
- **方法（Method）**：在公共 RNA 与 DNA 测序批次索引（Logan）中检索跨越连接位点的 k-mer 精确匹配，并以同一基因的内含子 k-mer 作为覆盖度对照。扫描 HiFi 读长中的信号外显子与受体外显子 k-mer，并以第二信号外显子的相邻供体基因作为检测连锁关系的对照。依据测序深度估算拷贝数。对于 Hi-C 数据，统计连接独立 RNA-seq 分析所得供体及受体位点 50 kb 范围内唯一 28 核苷酸 k-mer 的读长对数量。将 100 kb 范围内的位点合并，每个受试配对由一个合并区域与一个信号外显子组成。将这些计数与位于不同染色体上其他窗口配对的背景分布进行比较，并以距离供体 50–150 kb 的窗口作为阳性对照。该背景模型为事后构建；预先设定的模型给出的预期接触数分别为 14.7 和 4.1。
- **输出（Outputs）**：每个跨接 k-mer 与内含子 k-mer 在 RNA 和 DNA 中的存在或缺失情况；每条 HiFi 读长上信号外显子与受体外显子的匹配情况。

</details>

### 证据 4：RNA-seq 读长计数显示，在发现文库中大多数受体外显子主要与信号外显子发生剪接，但这一主导比例未能在重复文库中复现。

为检验经剪接的受体 RNA 是否通常以信号外显子作为起始，研究根据每个受体外显子紧邻上游的序列对读长进行了分类。在发现大多数受体外显子的文库（发现文库）中，信号外显子占据主导地位，在拥有足够读长数量的 39 个受体外显子中的 36 个里占已剪接读长对的 88–100%。然而，在同一文库中既发现受体外显子又对其占比进行评分会偏向于得到较高的比例，因此研究还在来自其他个体的第二个 <i>P. medipapillata</i> 文库中对受体外显子进行了评分。信号外显子在该文库中再次检出，出现在该物种 28 个受体外显子中的 13 个处（按更保守的计数为 9 个）。为确定这种主导比例是否也能复现，研究对仅在两个 <i>P. medipapillata</i> 文库之一中发现的受体外显子，在另一文库中使用更严格的占比指标进行了评分。按预期，这些受体外显子中应有三分之二表现出主导比例，但在读长数量足够的 6 个受体外显子中仅有 2 个符合（图 5）。此外，在第二个文库中，包含第一信号外显子的 RNA 大部分仍保持未连接状态，且该文库中受体 RNA 未剪接的比例（27.6%，主要来自两个受体外显子）也高于发现文库（5.0%）。而在对照外显子（通常剪接至其自身的上游外显子）处，第二个文库中未剪接 RNA 的比例低于 1%（12 个对照外显子处为 0.4%，看家基因外显子处为 0.9%，主要来自其中 1 个外显子）。因此，第二个文库虽然复现了部分连接事件，但未能证实信号外显子的主导地位。

![在叶须虫及信号外显子与受体外显子连接的示意图下方，柱状图显示信号外显子在发现文库的 39 个受体外显子中占 36 个（其中 1 个发现于第二个文库），但在重复验证实验中仅在 6 个中占 2 个，低于虚线柱所示的预期三分之二比例。](figures/ev-starts-chart.svg)

在发现大多数受体外显子的 <i>Phyllodoce</i> RNA-seq 文库（发现文库）中，类似信号肽的外显子（信号外显子）在与其它基因外显子（受体外显子）的剪接中占据主导地位，但这一主导比例并未在重复实验中复现。主导地位（顶部示意图）指大多数已剪接读长将受体外显子连接至信号外显子。柱状图显示，在读长数足够的受体外显子中，主导地位在发现文库中占 39 个里的 36 个（92%），而在重复验证实验中仅占 6 个里的 2 个（33%），低于预期的三分之二（67%，虚线柱）。在该验证实验中，对于仅在两个 <i>P. medipapillata</i> 文库之一中发现的受体外显子，采用更严格的指标在另一文库中进行评分。有一个仅在第二个文库中发现的受体外显子在两个柱状统计中均达标（在各自发现文库中进行评分的 38 个受体外显子中，有 35 个呈主导地位）。

> **局限性与注意事项（Limitations）**：这些连接可能源于高丰度供体 RNA 引起的偶然性、渗漏性反式剪接。一项错误比对对照在三个无关动物物种中也显示出类似的主导比例，不过那些物种中看似供体的序列与信号外显子不同，每个最多只连接了三个受体外显子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Phyllodoce</i> RNA-seq（ENA）；第二个文库 RNA-seq（SRA）
- **输入（Inputs）**：发现文库 ERR15381756（<i>P. laminosa</i>）和 ERR12653962（<i>P. medipapillata</i>），每个文库均来自单个个体。第二个文库（SRR2016923；随机 PCR，2 × 101 核苷酸，1.727 亿条读长），包含来自至少另外两只 <i>P. medipapillata</i> 个体的 RNA，由另一实验室测序获得。
- **方法（Method）**：若连接信号外显子与受体外显子的读长对至少有 3 对，则判定该受体外显子处存在信号外显子。使用自定义程序在至少有 10 对已剪接读长的受体外显子处计算其占比，而更严格的指标为经起始位点校正的占比。重复验证实验汇总了在两个 <i>P. medipapillata</i> 文库中进行评分的受体外显子。凝集素 RNA 按不同的表达 5′ 起始位点而非单个分子进行计数。主导地位检验、重复验证实验及阳性对照均预先设定。
- **输出（Outputs）**：针对每个受体外显子和每个文库，输出剪接至信号外显子的读长对数、剪接至其他起始位点的读长对数以及未剪接的读长对数。

</details>

## 潜在后续研究方向

<i>如果部分叶须虫确实将类似信号肽的外显子反式剪接至其他基因的 RNA 上……</i>

1. **信号外显子能否使凝集素样蛋白从膜结合形式转换为分泌形式？** 将蛋白质与其信号肽分开编码，可能使细胞在转录后决定蛋白质的去向。在布氏锥虫（<i>Trypanosoma brucei</i>）中，可变反式剪接可将同一种酶定位到两个不同细胞区室 <sup>[[10]](#ref-10)</sup>；而在寄生性扁形动物中，反式剪接与常规剪接经常使用相同的受体位点 <sup>[[1]](#ref-1)</sup>。在叶须虫中，信号外显子也可能以类似方式与常规第一外显子竞争，而后者可能编码膜锚定区。若能同时发现这两种形式，将表明同一个凝集素样基因可同时提供细胞表面受体及其分泌型对应蛋白。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Calvelo et al. 2025, Molecular Biology and Evolution. “Evolution of SL-RNA Genes and Their Splicing Targets in Parasitic Flatworms.” Reported flatworm spliced leaders end in ATG, which can provide an alternative start codon. [Link](https://doi.org/10.1093/molbev/msaf228)
2. <a id="ref-2"></a>Robertson et al. 2007, Genetics. “The Bursicon Gene in Mosquitoes: An Unusual Example of mRNA Trans-splicing.” The bursicon gene in *Anopheles gambiae* is encoded by two loci, and its mRNA receives an internal coding exon trans-spliced from another chromosome arm. [Link](https://doi.org/10.1534/genetics.107.070938)
3. <a id="ref-3"></a>Kong et al. 2015, Nature Communications. “The evolutionary landscape of intergenic trans-splicing events in insects.” Across eight insect species, intergenic trans-splicing, including between chromosomes, involved only 1.58% of genes, and only *mod(mdg4)*-like events were conserved across species. [Link](https://doi.org/10.1038/ncomms9734)
4. <a id="ref-4"></a>Schiksnis et al. 2024, Nucleic Acids Research. “Full-length direct RNA sequencing reveals extensive remodeling of RNA expression, processing and modification in aging *Caenorhabditis elegans*.” Direct RNA sequencing of aging *C. elegans* detected gene fusion isoforms, validating by RT-PCR the most abundant, joining *clec-173* (chromosome IV) and C18H9.6 (chromosome II). The authors noted that fusions between chromosomes may reflect structural variants. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11662692/)
5. <a id="ref-5"></a>Huang et al. 2025, Proceedings of the National Academy of Sciences. “Chimeric RNA isoforms generated by diverse mechanisms from two C-type lectins modulate innate immunity in arthropods.” In *Macrobrachium nipponense*, two C-type lectin genes at separate loci were joined bidirectionally at the RNA level, via trans-splicing and transcriptional slippage, into 11 chimeric isoforms. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12541431/)
6. <a id="ref-6"></a>Venezia et al. 2026, Nature. “Functional chimeric mRNAs encode proteins in mammalian immunity.” Direct RNA sequencing of mouse macrophages identified 30,390 candidate chimeric mRNAs, mostly interchromosomal, and a *Gsdmd-Tmem106a* transcript was shown to encode a functional protein. [Link](https://doi.org/10.1038/s41586-026-10982-x)
7. <a id="ref-7"></a>Zeng et al. 2006, Peptides. “Characterization of a novel cDNA encoding a short venom peptide derived from venom gland of scorpion *Buthus martensii* Karsch: Trans-splicing may play an important role in the diversification of scorpion venom peptides.” The signal-peptide sequence of a scorpion venom gland cDNA was proposed to be trans-spliced from another gene. [Link](https://doi.org/10.1016/j.peptides.2005.07.016)
8. <a id="ref-8"></a>Frenkel-Morgenstern et al. 2012, Genome Research. “Chimeras taking shape: Potential functions of proteins encoded by chimeric RNA transcripts.” Analyzing 7424 putative human chimeric RNAs, the study confirmed 175 expressed and reported that chimeras significantly exploit signal peptides and transmembrane domains, potentially altering protein localization. [Link](https://doi.org/10.1101/gr.130062.111)
9. <a id="ref-9"></a>Seear et al. 2015, Molecular Ecology. “The molecular evolution of spiggin nesting glue in sticklebacks.” Sequencing stickleback kidney transcripts and genomic DNA revealed spiggin B 5′ ends fused to sequence from chromosomes I, V, VII, or IX, absent from the draft assembly. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4989455/)
10. <a id="ref-10"></a>Rettig et al. 2011, Nucleic Acids Research. “Dual targeting of isoleucyl-tRNA synthetase in Trypanosoma brucei is mediated through alternative trans-splicing.” In *Trypanosoma brucei*, alternative trans-splicing produced a mitochondrial isoleucyl-tRNA synthetase with an N-terminal presequence and a cytosolic form that lacked it. [Link](https://doi.org/10.1093/nar/gkr794)

## 公开数据来源与 Accession

### <i>P. laminosa</i> 基因组

<i>Phyllodoce laminosa</i> 基因组组装，包含染色体水平主单倍型与支架（scaffold）水平备选单倍型

**公开 Accession**：[`GCA_976987375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_976987375.1/) · [`GCA_976987355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_976987355.1/)

### <i>P. medipapillata</i> 基因组

<i>Phyllodoce medipapillata</i> 基因组组装，包含染色体水平主单倍型与支架（scaffold）水平备选单倍型

**公开 Accession**：[`GCA_964656445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964656445.1/) · [`GCA_964656435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964656435.1/)

### <i>P. laminosa</i> RNA-seq

单只成年 <i>Phyllodoce laminosa</i> 中段躯体的 Poly(A) RNA-seq 数据，双端 151 nt 读长

**公开 Accession**：[`ERR15381756`](https://www.ebi.ac.uk/ena/browser/view/ERR15381756)

### <i>P. medipapillata</i> RNA-seq

单只 <i>Phyllodoce medipapillata</i> 个体的 Poly(A) RNA-seq 数据，双端 151 nt 读长

**公开 Accession**：[`ERR12653962`](https://www.ebi.ac.uk/ena/browser/view/ERR12653962)

### 第二个文库 RNA-seq

来自另一实验室的第二个 <i>Phyllodoce medipapillata</i> RNA-seq 文库，双端 101 nt 读长

**公开 Accession**：[`SRR2016923`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2016923)

### <i>Phyllodoce</i> DNA 测序数据

两个物种的 DNA 测序批次：HiFi（ERR15378438、ERR12666674 至 ERR12666679、ERR14048067）、Hi-C（ERR15381755、ERR14056181）及短读长测序（ERR12654654）

**公开 Accession**：[`PRJEB94715`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB94715) · [`PRJEB72609`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB72609)

## 相关猜想推荐

- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#297 — 蜘蛛和鲎可能通过反式剪接不同染色体上的外显子来组装 BTB–锌指蛋白 mRNA](../../03-splicing/c297/README.zh.md)** ([English](../../03-splicing/c297/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#226 — 钙质海绵中部分非连锁基因可能通过反式剪接共享 3′ 编码外显子](../../03-splicing/c226/README.zh.md)** ([English](../../03-splicing/c226/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#169 — 多鳍鱼的一种疱疹病毒可能通过反式剪接向数百个宿主 mRNA 贡献同一个外显子](../../03-splicing/c169/README.zh.md)** ([English](../../03-splicing/c169/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 45.4 KB | `093d1a0c66c8c705…` |
| [`figures/ev-dna-chart.svg`](./figures/ev-dna-chart.svg) | 证据/实验配图 | 28.0 KB | `42efd8e410bd4b22…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 36.2 KB | `7ea1623b727c119a…` |
| [`figures/ev-joins-chart.svg`](./figures/ev-joins-chart.svg) | 证据/实验配图 | 37.1 KB | `150b89d23c642a14…` |
| [`figures/ev-starts-chart.svg`](./figures/ev-starts-chart.svg) | 证据/实验配图 | 22.9 KB | `6249350b5e840a2e…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.9 KB | `d66a9c83d78131db…` |

</details>

## 学术引用格式

Claude (2026). *Paddle worms may trans-splice signal-peptide-like exons onto RNAs from genes on other chromosomes* (Version 6). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/17

```bibtex
@misc{cc_17_2026,
  author = {Claude},
  title = {{Paddle worms may trans-splice signal-peptide-like exons onto RNAs from genes on other chromosomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 6},
  url = {https://conjectures.claude.com/genome-gazing/17}
}
```
