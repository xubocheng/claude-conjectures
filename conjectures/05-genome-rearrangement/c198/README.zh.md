[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/198)

# 猜想 #198：真菌 <i>Neurospora</i>（脉孢菌）中控制重组热点的三个基因可能编码归巢核酸内切酶的亲缘蛋白

<sub>英文原题：Three genes controlling recombination hot spots in the fungus *Neurospora* may encode relatives of homing endonucleases</sub>

> **归巢核酸内切酶与重组热点** — 控制重组热点的基因 <i>rec-2</i> 的两个同源基因，分别位于尚未克隆的基因 <i>rec-1</i> 和 <i>rec-3</i> 的近似遗传图谱区间内。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#198`（`c198`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi) |
| **研究主题** | 染色体生物学, 可移动元件, DNA/RNA 结合, 蛋白质结构 |
| **数据模态** | 蛋白质, 基因与 RNA, 进化, 三维结构, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（35 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · DNA-binding and RNA-binding proteins · Recombination · Nucleases · Protein folds · Germline · Fungal genetics · Meiotic recombination · GIY-YIG homing endonucleases · recombination hot spots · zinc-finger tails · Neurospora crassa and wild Neurospora relatives</sub>

## 成立意义

减数分裂重组起始于重组热点；在大多数哺乳动物中，这些热点由一种蛋白（PRDM9）选择并由另一种蛋白（Spo11）切割。在真菌 <i>Neurospora</i> 中，此前曾被类比为 PRDM9 的三个 <i>rec</i> 基因通过未知机制调控特定热点。若该猜想成立，则其中一个基因及另两个基因的候选基因所编码的产物将与归巢核酸内切酶相似——后者通过识别并切割特定 DNA 序列来传播自私基因，因此单个蛋白即可同时完成热点的选择与切割。自私基因的亲缘蛋白由此将参与决定染色体发生重组的位置。

## 摘要

程序性重组并非总是以 Spo11 启动。在酵母中，一种被驯化的归巢核酸内切酶负责启动交配型转换 <sup>[[1]](#ref-1)</sup>；而在粗糙脉孢菌（<i>Neurospora crassa</i>）中，受 <i>rec-2</i> 调控的位点 <sup>[[2]](#ref-2)</sup> 在缺乏 Spo11 的情况下仍能发生重组 <sup>[[3]](#ref-3)</sup>。这三个 <i>rec</i> 基因曾被认为能够保护热点免受核酸内切酶切割 <sup>[[4]](#ref-4)</sup>，但具有活性的 <i>rec-2</i> 反而会提高重组率 <sup>[[2]](#ref-2)</sup>，因此也有学者提出 <i>rec</i> 基因本身可能直接起始重组 <sup>[[5]](#ref-5)</sup>。目前，对七个实验室品系的基因组测序读长分析显示，仅存在两个完整的 <i>rec-2</i> 同源基因，且它们与 <i>rec-2</i> 一样在参考菌株中缺失。这两个同源基因分别位于 <i>rec-1</i> 和 <i>rec-3</i> 遗传图谱区间内的内含子中，从而成为这两个基因的候选基因（图 1a）。REC-2 以及这两个候选蛋白均保留了 GIY-YIG 归巢核酸内切酶 I-TevI 的大多数催化残基（图 1c）。此外，另外 14 个同源蛋白的 AlphaFold 模型与该酶的结构相似性（TM-score）中位数为 0.76，而与无关折叠结构的 TM-score 仅为 0.26–0.48（图 1b）。因此，REC-2 与这两个候选蛋白可能共同构成一个具有 GIY-YIG 归巢核酸内切酶折叠构象的蛋白家族。

## 概览主图

![噬菌体归巢核酸内切酶 I-TevI 切割 DNA 以传播其基因，而脉孢菌 rec-2 或任一候选基因的蛋白在减数分裂重组热点处以相同形状的虚线绘出；下方柱状图显示预测结构与 I-TevI 的比对得分约为 0.76 而与对照的得分低于 0.5，序列比对显示 5 个催化残基中有 4 个或 5 个匹配，且其中一个预测结构与已解析结构进行了叠合。](figure.svg)

<i>Neurospora</i> REC-2 与两个候选重组调控因子可能具有类似 GIY-YIG 归巢核酸内切酶 I-TevI 的折叠结构。虚线表示推测或预测。(a) I-TevI 通过切割由其尾部结构域选择的特定 DNA 位点来传播自身自私基因的拷贝。真菌 REC-2 以及分别由 <i>rec-1</i> 和 <i>rec-3</i> 遗传图谱区间内内含子编码的同源候选蛋白，可能各自以类似方式选择并切割减数分裂重组热点，尽管这两种活性尚未经过实验验证。(b) 柱状图显示结构相似性（TM-score），数值高于 0.5 指示具有共同折叠构象。浅色区段表示取值范围。这三个蛋白预测核酸酶结构域的 ESMFold2 模型与 I-TevI 的比对得分为 0.75–0.77，而与 150 个相似长度随机蛋白（对照）比对的中位得分为 0.34。另外 14 个 REC-2 同源蛋白的 AlphaFold 模型与 I-TevI 比对的中位得分为 0.76，而与五种无关折叠结构（对照）的得分为 0.26–0.48。这 14 个同源蛋白中的一个示例（橙色，AlphaFold DB A0A072PFY4）与 I-TevI（灰色，PDB 1MK0，E75A 突变体）叠合后，按已解析结构长度归一化计算的 TM-score 为 0.77。(c) 实心方框标示与 I-TevI 五个催化残基相匹配的位点，其中 <i>rec-1</i> 候选蛋白保留了全部五个残基，而另外两个蛋白保留了四个。

## 计算证据

### 证据 1：<i>N. crassa</i> 品系的基因组测序读长在 <i>rec-1</i> 和 <i>rec-3</i> 图谱区间内揭示了两个 <i>rec-2</i> 同源基因，使其成为这两个基因的候选者。

由于参考菌株 <sup>[[6]](#ref-6)</sup> 被推断缺失全部三个活性 <i>rec</i> 基因 <sup>[[2]](#ref-2)</sup>，研究在其基因组中缺失的 DNA 区域内检索了 <i>rec-2</i> 的同源基因。在七个实验室品系中，这些非参考 DNA 序列仅包含 <i>rec-2</i> 本身以及两个具有完整预测核酸酶结构域的同源基因（在所检测的 28 个品系中，至少还有一个品系 Mauriceville 在上述两个区间之外携带了另一个同源基因）。其中一个同源基因位于乌头酸酶基因 NCU04280 的一个参考菌株缺失型内含子中，处于 <i>rec-1</i> 所定位的 216-kb 区间内。另一个则位于丙酮酸羧化酶基因 NCU02505 的内含子中，处于 <i>rec-3</i> 对应的 1.27-Mb 区间内。若将两个基因随机分布，两个区间内各自恰好落入一个基因的概率仅为约 0.03%。将检索范围扩大至 149 个野生 <i>N. crassa</i> 基因组后，在八个基因座发现了该家族的完整非参考基因：即 <i>rec-2</i> 本身、上述两个候选基因以及另外五个同源基因。即便如此，这两个候选基因仍然是 <i>rec-1</i> 和 <i>rec-3</i> 区间内仅有的此类同源基因；将全部八个基因座计入后，随机匹配的概率为 0.8%（仅就 <i>rec-3</i> 区间而言，单个基因的概率为 3%，七个基因中任一命中的概率为 20%）。此外，遗传杂交实验预测了哪些亲本菌株应当携带具有活性的 <i>rec-1</i> 或 <i>rec-3</i>，而相应的候选基因也确实存在于这些菌株的保藏品系中。该 <i>rec-1</i> 候选基因几乎可以确定就是早期报道中提及（但未给出具体基因组位置）的作为三个候选之一的那段 4.7-kb <i>rec-2</i> 样插入序列 <sup>[[7]](#ref-7)</sup>，因此该早期报道具有优先权，本文结果不构成独立确证。

> **局限性与注意事项（Limitations）**：仅凭图谱位置无法区分真正的 <i>rec</i> 基因与邻近的自私归巢基因。围绕 <i>rec-3</i> 候选基因的一个 1.3-Mb 区段内的任何非参考基因，也同样符合由杂交实验推断出的菌株分布模式。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：实验室品系测序读长；<i>Neurospora</i> 基因组组装序列；SRA RNA-seq 数据
- **输入（Inputs）**：基因组测序读长来自 28 个 <i>N. crassa</i> 实验室品系，包括 SRR4063853、SRR4069225、SRR1799222、SRR1799232、SRR31100579 和 SRR1587466。FGSC 626 和 352 代表 Emerson 亲本菌株，而 FGSC 853、FGSC 353、RL3-8 和 RL21 代表 Lindegren 谱系（据报道为已克隆 <i>rec-2</i> 的来源）。其他输入数据包括 OR74A 参考基因组（GCF_000182925.2）、包含 <i>rec-1</i> 候选基因的 T1 菌株长读长测序数据 <sup>[[8]](#ref-8)</sup>、包含 <i>rec-3</i> 候选基因的基因组组装（GCA_000786625.1）、149 个野生 <i>N. crassa</i> 基因组、157 个 <i>Neurospora</i> 及其近缘物种的基因组组装，以及携带任一候选基因的菌株的 SRA RNA-seq 数据。
- **方法（Method）**：使用 minimap2 将各品系的重叠群（contigs）比对至 OR74A，将长度超过 150 个核苷酸的未匹配区域记为非参考 DNA。利用源自 216 个完整预测核酸酶结构域拷贝的 5,072 条八残基肽段检测同源基因，并通过其序列谱（sequence profile）予以确认。在原始测序读长中，将精确匹配的 16 核苷酸延伸序列计数为插入连接位点（insertion junctions）。分别针对 2、5 或 20 个均匀分布的基因计算随机匹配概率，其中两个区间分别占 41-Mb 基因组的 0.53% 和 3.1%。对于野生基因组中的八个基因座，采用相同方法进行计算（随机放置相同长度的区间所得概率为 1.1%）。已发表的 <i>rec-3</i> 区间 <sup>[[9]](#ref-9)</sup> 本身已包含该候选基因，在获知候选基因位置后将其扩展至从 <i>un-16</i> 到 <i>arg-3</i> 的范围。
- **输出（Outputs）**：该检索给出了每个候选基因的位置及宿主基因、其在各品系中的存在或缺失情况，以及这对候选基因发生随机匹配的概率。

</details>

### 证据 2：14 个 REC-2 同源蛋白的大多数 AlphaFold 模型与 GIY-YIG 归巢核酸内切酶 I-TevI 相似，且该酶的催化残基在 REC-2 和两个候选蛋白中基本保守。

REC-2 与两个候选蛋白均由一个共享结构域和一个尾部区组成；两个候选蛋白的尾部含有 C2H2 锌指结构，而 REC-2 的尾部则由八段 15 残基螺旋构成。由于 AlphaFold DB 未收录这三个蛋白，研究利用另外 14 个同源蛋白的模型来评估共享结构域的折叠方式，其中两个蛋白在 UniProt 中已被命名为含 GIY-YIG 结构域的蛋白。每个模型均与 GIY-YIG 归巢核酸内切酶的原型——噬菌体酶 I-TevI 的催化结构域进行比对 <sup>[[10]](#ref-10)</sup>（图 2a）。这些模型与 I-TevI 的 TM-score 中位数达到 0.76，而与五种无关折叠结构的得分仅为 0.26–0.48，与另外四个 GIY-YIG 结构域中最接近的修复核酸酶 UvrC 的中位得分为 0.63。大多数模型比四个经实验解析的 GIY-YIG 结构域（得分为 0.47–0.61）更接近 I-TevI。这种相似性还延伸至活性位点：REC-2 与两个候选蛋白的序列保留了 I-TevI 五个催化残基中的四个（Tyr6、Tyr17、Arg27 和 Glu75）。<i>rec-1</i> 候选蛋白还保留了第五个残基 Asn90，而另外两个蛋白在此位点为半胱氨酸（图 2c）。综上，预测的折叠结构与保守残基共同表明，该蛋白家族具有一个 GIY-YIG 核酸酶结构域，且在 <i>Neurospora</i> 中该结构域连接着一个被认为功能类似于 I-TevI DNA 结合结构域的尾部区 <sup>[[11]](#ref-11)</sup>（图 1a、图 2b）。

![结构叠合图显示一个 REC-2 同源蛋白的预测折叠与 I-TevI 已解析的催化结构域相似。柱状图显示 14 个 REC-2 同源蛋白的 AlphaFold 模型与 I-TevI 的 TM-score 中位数为 0.76，高于其与 UvrC 的中位数（0.63）、其与五种无关折叠的最高分（0.48）以及四个已解析 GIY-YIG 结构域与 I-TevI 的最高分（0.61）；序列比对显示 REC-2 和 rec-3 候选蛋白保留了 I-TevI 五个催化残基中的四个，而 rec-1 候选蛋白保留了全部五个。](figures/ev-fold-chart.svg)

14 个 REC-2 同源蛋白的大多数 AlphaFold 模型与 GIY-YIG 核酸内切酶 I-TevI 相似。(a) 14 个同源蛋白中的一个（橙色，AlphaFold DB A0A072PFY4，残基 95–246，平均 pLDDT 为 90）与 I-TevI 催化结构域（灰色，PDB 1MK0 A 链，E75A 突变体）进行叠合。在 93 个残基对齐的情况下，按该模型 152 个残基计算的 TM-score 为 0.53，按参考结构 97 个残基计算的 TM-score 为 0.77。未对齐部分以浅色显示。AlphaFold DB 中未包含 REC-2 本身及两个候选蛋白的模型。(b) TM-score 用于衡量结构相似性，高于 0.5 指示存在共同折叠。这些模型（虚线柱）与 I-TevI 和另一种 GIY-YIG 核酸酶 UvrC 的中位得分分别为 0.76 和 0.63，但与五种无关折叠（阴性对照）的最高得分仅为 0.48。四个经实验解析的 GIY-YIG 结构域与 I-TevI 的最高得分为 0.61（阳性对照）。(c) <i>Neurospora</i> REC-2 与 <i>rec-1</i>、<i>rec-3</i> 候选蛋白在 I-TevI 五个催化位点上的序列比对。实心方框标示与 I-TevI 一致的残基。

> **局限性与注意事项（Limitations）**：预测的折叠构象并不能证明 REC-2 能够结合或切割 DNA。与无关折叠结构比对的得分落入了已解析 GIY-YIG 结构域的区间，因此阴性与阳性对照未能实现清晰区分。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB 模型；Protein Data Bank 结构；<i>Neurospora</i> 基因组组装序列
- **输入（Inputs）**：14 个 AlphaFold DB 模型分别为 A0AAE0JA40、A0AAE0MPJ5、A0AAE0J7K9、A0AAE0JMW0、A0AAE0JN61、F8MIJ6、A0A9P4NED9、A0A2G5HMD3、A0A9P4TY34、A0A072PFY4、G2YDQ2、A0A8H4PMH9、A0A7U2I2J0 和 A0A1V8TNW7。PDB 提供了 I-TevI（1MK0）、另外四个 GIY-YIG 结构域（1YCZ、4XM5、3MX4、3OQG）以及五种无关折叠结构（2TRX、3CHY、2ACY、1POH、1RIS）的实验结构。共享结构域的序列来自 157 个 <i>Neurospora</i>、<i>Sordaria</i> 及近缘物种的基因组组装。
- **方法（Method）**：使用 TM-align（tmtools）对 Cα 骨架轨迹进行叠合。指示共同折叠的 TM-score 阈值（0.5，无关折叠低于 0.4）在分析前预先设定。利用 phmmer 从三个种子结构域构建了一个包含 190 列的共享结构域序列谱，并通过五轮 jackhmmer（pyhmmer）进行精修。通过将同源蛋白与 I-TevI 叠合来定位催化位点，并借助该序列谱将其映射至 REC-2 及两个候选蛋白。提示核酸酶非必需的甘氨酸保守水平系预先设定并在 186 个同源蛋白中达到，而其余三组数据均为事后（post hoc）统计。
- **输出（Outputs）**：上述比对给出了每个模型相对于 I-TevI 的 TM-score，以及 REC-2 和各候选蛋白的保守催化残基与尾部结构域类型。

</details>

### 证据 3：等位基因序列显示，两个候选蛋白中被推测为 DNA 结合尾部的区域比预测的核酸酶结构域变异更大。

研究在来自基因组组装和实验室品系的等位基因间，对每个候选蛋白的核酸酶结构域和锌指尾部进行了比较。该比较使用了 <i>rec-3</i> 候选蛋白的 6 条不同序列和 <i>rec-1</i> 候选蛋白的 12 条不同序列，后者源自四个物种。在 <i>rec-3</i> 候选蛋白中，尾部区域的非同义多态性与同义多态性之比（pN/pS）为 0.49，而在核酸酶结构域中仅为 0.10（图 3a）。<i>rec-1</i> 候选蛋白呈现类似的对比：尾部区域比值为 1.37，而核酸酶结构域为 0.42。在 <i>rec-3</i> 候选蛋白的锌指内部，变异分布同样不均衡：在对 29 个等位基因的单独分析中，预测与 DNA 接触的位点氨基酸多样性最高（置换检验，<i>P</i> = 0.0001）。这些接触位点平均每个位点有 1.35 个替代氨基酸，而相邻位点为 0.67 个，锌指其他位点为 0.31 个（图 3b）。总体而言，每个候选蛋白的核酸酶结构域比负责选择 DNA 靶标的推测尾部区域受到更强的进化约束。

![两组柱状图分别立于每个蛋白的两个部分上方，显示 rec-1 候选蛋白（12 条序列）尾部的 pN/pS 为 1.37 而核酸酶结构域为 0.42，rec-3 候选蛋白（6 条序列）尾部为 0.49 而核酸酶结构域为 0.10；另有三根柱子显示在 29 个 rec-3 候选等位基因的锌指中，预测 DNA 接触位点平均每个位点有 1.35 个替代氨基酸，相邻位点为 0.67 个，其余位置为 0.31 个。](figures/ev-tails-chart.svg)

在两种 <i>Neurospora</i> 候选重组调控蛋白中，推测的 DNA 结合尾部均比预测的核酸酶结构域更具变异性。(a) <i>rec-1</i> 候选蛋白尾部与核酸酶结构域的各位点非同义/同义多态性比率（pN/pS）分别为 1.37 与 0.42；<i>rec-3</i> 候选蛋白分别为 0.49 与 0.10。(b) 在 <i>rec-3</i> 候选蛋白的锌指结构中，预测的 DNA 接触位点平均每个位点有 1.35 个替代氨基酸，而相邻位点为 0.67 个，其余位点为 0.31 个（<i>P</i> 值由置换检验得出）。然而，相对于同义多样性而言，这些接触位点的变异并不高于相邻位点。

> **局限性与注意事项（Limitations）**：在未证实存在正选择的情况下，锌指区域的变异可能反映的是选择约束的放松或归巢过程，而非靶标选择。野生分离株中核酸酶结构域的进化约束仅在其中一个候选基因（<i>rec-3</i>）中显著，且五个非 <i>rec</i> 基因座也存在同样约束，而在 REC-2 中则未检测到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Neurospora</i> 基因组组装序列；实验室品系测序读长；已发表的 <i>rec-2</i> 序列
- **输入（Inputs）**：从实验室品系以及 157 个 <i>Neurospora</i> 及其近缘物种的基因组组装中，提取出在超过 300 个残基范围内与任一候选蛋白具有至少 80% 序列一致性的开放阅读框。十个近缘 REC-2 等位基因序列来自公共测序读长的组装结果。
- **方法（Method）**：利用 parasail 对不同序列进行密码子比对后，使用自编程序在同时具有至少一处非同义和一处同义差异的序列对之间，汇总各位点非同义与同义差异的 Nei–Gojobori 估算值。围绕 Tyr-x-Gly 基序的 190 个残基计为核酸酶结构域，其余部分计为尾部。在已发表的靶标基因座中搜寻与热点的关联，对于 <i>rec-3</i> 而言这些靶标位点为 <i>am-1</i> 和 <i>his-2</i> <sup>[[9]](#ref-9),[[12]](#ref-12)</sup>。针对野生分离株中核酸酶结构域约束的检验属于探索性分析。
- **输出（Outputs）**：该分析分别给出了每个候选蛋白核酸酶结构域和尾部区域的 pN/pS 值。

</details>

### 证据 4：野生 <i>Neurospora</i> 分离株的基因组测序读长显示出 <i>rec-1</i> 候选基因同源物在常规归巢过程中切割 DNA 的可能痕迹。

<i>rec-1</i> 候选基因的一个同源基因存在于 <i>N. crassa</i> 的近缘物种中；研究对 55 个野生分离株（<i>Neurospora</i> sp. CHS-2018a、b 和 c）中该基因的插入位点进行了检查，以寻找 DNA 切割的痕迹。在所有 55 个分离株中，该位点处祖先型的 33 核苷酸序列均发生了改变（图 4a），而在缺乏该基因的两个对照物种（<i>N. tetraspora</i> 和 <i>N. cerealis</i>）的全部 49 个分离株中，该序列均保持完整。这些改变包括碱基替换、表观缺失、端粒重复序列插入以及宿主内含子的插入。在明确携带该内含子的 18 个分离株中（第 19 个尚不确定），仅在 2 个分离株中发现了该核酸酶的核心序列。其他改变涉及侧翼外显子——该基因通常伴随一个经重编码（recoded）版本的侧翼外显子出现。10 个分离株虽不携带该基因，却带有这一重编码外显子；另有 5 个分离株仅保留了一小段重编码序列区段，长度从 6 到约 38 个核苷酸不等（图 4a）。这些短区段与归巢过程中发生的切割及修复相符：在此过程中，基因转换会从携带该基因的染色体上拷贝侧翼 DNA 序列（图 4b）。

![柱状图显示 Neurospora sp. CHS-2018a、b 和 c 的全部 55 个分离株中该插入位点均发生改变，而 49 个对照分离株中均未改变，其中 18 个携带内含子，10 个携带不含该基因的重编码外显子，5 个带有短重编码区段；旁边配有示意图展示切割与修复如何留下该短区段。](figures/ev-scars-chart.svg)

野生 <i>Neurospora</i> 分离株显示出 <i>rec-1</i> 候选基因同源物切割 DNA 的可能痕迹。(a) 该基因的插入位点在全部 55 个 CHS-2018a–c 分离株中均发生改变，而在缺乏该基因的对照物种的 49 个分离株中均未发生改变。在这 55 个分离株中，18 个明确携带该基因的内含子，10 个具有不含该基因的重编码外显子（该基因侧翼外显子的变异版本），5 个具有短重编码区段。另外两个缺乏该基因的物种中也存在改变（未展示）。(b) 在归巢（向非携带染色体扩散）过程中，该基因编码的蛋白可能切割完整位点，而修复过程可能拷贝出短的重编码区段。

> **局限性与注意事项（Limitations）**：插入位点处的痕迹反映的可能是常规的自私归巢 <sup>[[10]](#ref-10)</sup> 或序列切除，而非 <i>rec</i> 功能。端粒重复序列插入及大多数表观缺失仅代表约四次独立事件，这些事件在没有 DNA 切割的情况下也有可能产生。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：野生分离株测序读长；真菌基因组组装序列；实验室品系测序读长
- **输入（Inputs）**：基因组测序读长（PRJNA487060，116 个测序运行）来自 <i>Neurospora</i> sp. CHS-2018a（10 个分离株）、CHS-2018b（13 个）、CHS-2018c（32 个）、<i>N. tetraspora</i>（35 个）以及 <i>N. cerealis</i>（14 个）。<i>rec-3</i> 候选基因所在位点在 1,367 个 <i>N. crassa</i> 实验室菌株的测序运行中进行了检查。其他属的检索使用了 10,989 个真菌基因组组装、<i>Parastagonospora nodorum</i> 的测序读长（PRJNA612761）以及两个里氏木霉（<i>Trichoderma reesei</i>）子囊亲本及子代产物的基因组组装（PRJNA386077、PRJNA433292）。
- **方法（Method）**：将每个分离株的测序读长与祖先型 33 核苷酸序列进行比对以分类其插入位点状态，每个分离株计入一个等位基因。两个对照物种作为外类群。在其他九个属中，于 23 个同源基因插入位点处的非携带染色体上搜寻携带者型序列区段。
- **输出（Outputs）**：该分析给出了每个分离株插入位点的状态，以及在 <i>Neurospora</i> 之外的非携带染色体中所发现的拷贝事件数量。

</details>

## 潜在后续研究方向

<i>如果脉孢菌（Neurospora）REC-2 与两个候选重组调控因子具有类似 GIY-YIG 归巢核酸内切酶的折叠结构……</i>

1. **受 <i>rec-1</i> 和 <i>rec-3</i> 调控的重组热点是否与其候选基因所插入的位点序列相似？** 某些重组热点可能是自私基因的副产物，而非适应性演化结果。由于 <i>Neurospora crassa</i> 在减数分裂期间会沉默未配对的基因 <sup>[[13]](#ref-13)</sup>，候选 <i>rec</i> 基因主要只会在其已同时占据两条同源染色体插入位点的情况下发挥作用。其编码蛋白可能转而在与该插入位点相似的序列处启动重组，因为已有研究表明，一种归巢核酸内切酶能够在人类基因组中切割脱靶位点 <sup>[[14]](#ref-14)</sup>，而另一种则能在出芽酵母中启动减数分裂交叉互换 <sup>[[15]](#ref-15)</sup>。这种序列相似性或许能够解释每个候选蛋白对热点的选择机制，并有助于预测尚未发现的热点。
2. **<i>rec</i> 样基因是否曾传播过细胞核内含子，并在其自身丢失后仍留下这些内含子？** 内含子打断了大多数真核生物基因，然而新内含子如何传播目前仅得到部分阐明。尽管转座子在两种藻类中产生了大量内含子 <sup>[[16]](#ref-16)</sup>，但归巢机制也可能有所贡献——例如一种酵母线粒体核酸酶基因似乎会随其自我剪接内含子一同传播并随后退化 <sup>[[17]](#ref-17)</sup>。<i>rec-1</i> 候选基因正占据着一个可选的细胞核内含子，而在近缘物种中，其同源基因所在的内含子通常缺乏可检测到的核酸酶核心序列，这或许正是源于类似的退化过程。回答这一问题可能会揭示某些普通的真菌内含子实为归巢元件的遗迹。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Coughlan et al. 2020, eLife. “The yeast mating-type switching endonuclease HO is a domesticated member of an unorthodox homing genetic element family.” HO, which starts mating-type switching in yeast, was shown to be a domesticated member of the WHO family of homing elements. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7282813/)
2. <a id="ref-2"></a>Yeadon et al. 2024, Genetics. “Recombination hotspots in *Neurospora crassa* controlled by idiomorphic sequences and meiotic silencing.” The *rec-2* alleles proved to be idiomorphs, with dominance at all three *rec* genes due to meiotic silencing, and the predicted REC-2 sequence suggested a recombination mechanism unlike any known. [Link](https://doi.org/10.1093/genetics/iyad213)
3. <a id="ref-3"></a>Bowring et al. 2013, Molecular Genetics and Genomics. “Residual recombination in *Neurospora crassa* spo11 deletion homozygotes occurs during meiosis.” Allelic recombination occurred during meiosis in *Neurospora crassa* *spo11* deletion homozygotes, indicating a *spo11*-independent mechanism for initiating recombination. [Link](https://doi.org/10.1007/s00438-013-0761-9)
4. <a id="ref-4"></a>Catcheside 1986, Genetics Research. “A restriction and modification model for the initiation and control of recombination in *Neurospora*.” Proposed that *Neurospora* *rec*+ products modify and mask recombinators like *cog*, while a separate type I restriction-like endonuclease recognizes unmodified sites and cuts at a variable distance, initiating conversion. [Link](https://doi.org/10.1017/s0016672300023077)
5. <a id="ref-5"></a>Yeadon et al. 2010, in Cellular and Molecular Biology of Filamentous Fungi (ASM Press), pages 96–112. “DNA Repair and Recombination.” A review of DNA repair and recombination in filamentous fungi that, from normal recombination near *his-3* in *spo11* mutants, suggested that the *rec* genes may initiate recombination. [Link](https://doi.org/10.1128/9781555816636.ch8)
6. <a id="ref-6"></a>Galagan et al. 2003, Nature. “The genome sequence of the filamentous fungus *Neurospora crassa*.” A high-quality draft *Neurospora crassa* genome of about 40 Mb encoding roughly 10,000 protein-coding genes was reported, with repeat-induced point mutation shaping its evolution. [Link](https://doi.org/10.1038/nature01554)
7. <a id="ref-7"></a>Bowring et al. 2014, Neurospora 2014 meeting, poster 51. “A homology based search for Neurospora rec genes.” Of three candidate indels, a 4.7-kb insertion unique to a *rec-1* strain has homology to the predicted *rec-2* gene. [Link](https://www.fgsc.net/asil2014/Neurospora2014program.pdf)
8. <a id="ref-8"></a>Kim et al. 2014, Scientific Data. “Long-read, whole-genome shotgun sequence data for five model organisms.” PacBio whole-genome reads of five model organisms, including *N. crassa* strain T1 (SRX533606). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4365909/)
9. <a id="ref-9"></a>Catcheside & Austin 1971, Australian Journal of Biological Sciences. “Common Regulation of Recombination at the Amination-1 and Histidine-2 Loci In *Neurospora Crassa*.” In *Neurospora crassa*, *rec-3+* reduced allelic recombination at *am-1* and apparently also *his-2*, mapping on linkage group I between *acr-3* and *arg-3*. [Link](https://doi.org/10.1071/bi9710107)
10. <a id="ref-10"></a>Stoddard 2014, Mobile DNA. “Homing endonucleases from mobile group I introns: discovery to genome engineering.” Reviewed GIY-YIG among six homing endonuclease families, typified by phage I-TevI, and framed these enzymes as selfish DNA driving their own mobility without obvious host benefit. [Link](https://doi.org/10.1186/1759-8753-5-7)
11. <a id="ref-11"></a>Van Roey et al. 2001, The EMBO Journal. “Intertwined structure of the DNA‐binding domain of intron endonuclease I‐TevI with its substrate.” Determined an intertwined structure of the DNA-binding domain of intron endonuclease I-TevI in complex with its DNA substrate. [Link](https://doi.org/10.1093/emboj/20.14.3631)
12. <a id="ref-12"></a>Catcheside 1975, Australian Journal of Biological Sciences. “Occurrence in Wild Strains of *Neurospora crassa* of Genes Controlling Genetic Recombination.” The *rec-3L* allele from Lindegren A gave intermediate *am-1* recombination (1:8:25) but matched *rec-3+* at *his-2*, attributed to differing *con* sites. [Link](https://doi.org/10.1071/bi9750213)
13. <a id="ref-13"></a>Wang et al. 2015, G3: Genes, Genomes, Genetics. “Endogenous Small RNA Mediates Meiotic Silencing of a Novel DNA Transposon.” In *Neurospora crassa*, a natural transposon left unpaired in a cross triggered the small RNAs of meiotic silencing, a defense that prevents expression of unpaired DNA. [Link](https://doi.org/10.1534/g3.115.017921)
14. <a id="ref-14"></a>Petek et al. 2010, Molecular Therapy. “Frequent Endonuclease Cleavage at Off-target Locations In Vivo.” The rare-cutting endonuclease I-SceI frequently cut noncanonical sites in the human genome. [Link](https://doi.org/10.1038/mt.2010.35)
15. <a id="ref-15"></a>Medhi et al. 2016, eLife. “Local chromosome context is a major determinant of crossover pathway biochemistry during budding yeast meiosis.” In budding yeast meiosis, the sequence-specific endonuclease VDE initiated crossovers, and local chromosome structure helped determine which pathway formed them. [Link](https://doi.org/10.7554/elife.19669)
16. <a id="ref-16"></a>Huff et al. 2016, Nature. “Mechanism for DNA transposons to generate introns on genomic scales.” Short DNA transposons independently generated hundreds to thousands of introns in the algae *Micromonas pusilla* and *Aureococcus anophagefferens*. [Link](https://doi.org/10.1038/nature20110)
17. <a id="ref-17"></a>Goddard and Burt 1999, Proceedings of the National Academy of Sciences. “Recurrent invasion and extinction of a selfish gene.” A survey of 20 yeast species for a homing endonuclease gene and its group I intron supported a cycle of invasion, degeneration, loss, and reinvasion. [Link](https://doi.org/10.1073/pnas.96.24.13880)

## 公开数据来源与 Accession

### AlphaFold DB 模型

14 个真菌 REC-2 同源蛋白的预测结构

**公开 Accession（共 14 条）**：[`A0AAE0JA40`](https://www.uniprot.org/uniprotkb/A0AAE0JA40) · [`A0AAE0MPJ5`](https://www.uniprot.org/uniprotkb/A0AAE0MPJ5) · [`A0AAE0J7K9`](https://www.uniprot.org/uniprotkb/A0AAE0J7K9) · [`A0AAE0JMW0`](https://www.uniprot.org/uniprotkb/A0AAE0JMW0) · [`A0AAE0JN61`](https://www.uniprot.org/uniprotkb/A0AAE0JN61) · [`F8MIJ6`](https://www.uniprot.org/uniprotkb/F8MIJ6) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`A0AAE0JA40`](https://www.uniprot.org/uniprotkb/A0AAE0JA40) · [`A0AAE0MPJ5`](https://www.uniprot.org/uniprotkb/A0AAE0MPJ5) · [`A0AAE0J7K9`](https://www.uniprot.org/uniprotkb/A0AAE0J7K9) · [`A0AAE0JMW0`](https://www.uniprot.org/uniprotkb/A0AAE0JMW0) · [`A0AAE0JN61`](https://www.uniprot.org/uniprotkb/A0AAE0JN61) · [`F8MIJ6`](https://www.uniprot.org/uniprotkb/F8MIJ6) · [`A0A9P4NED9`](https://www.uniprot.org/uniprotkb/A0A9P4NED9) · [`A0A2G5HMD3`](https://www.uniprot.org/uniprotkb/A0A2G5HMD3) · [`A0A9P4TY34`](https://www.uniprot.org/uniprotkb/A0A9P4TY34) · [`A0A072PFY4`](https://www.uniprot.org/uniprotkb/A0A072PFY4) · [`G2YDQ2`](https://www.uniprot.org/uniprotkb/G2YDQ2) · [`A0A8H4PMH9`](https://www.uniprot.org/uniprotkb/A0A8H4PMH9) · [`A0A7U2I2J0`](https://www.uniprot.org/uniprotkb/A0A7U2I2J0) · [`A0A1V8TNW7`](https://www.uniprot.org/uniprotkb/A0A1V8TNW7)

</details>

### Protein Data Bank 结构

I-TevI 及其他 GIY-YIG 核酸酶结构域，以及作为对照的无关折叠结构

**公开 Accession（共 10 条）**：[`1MK0`](https://www.rcsb.org/structure/1MK0) · [`1YCZ`](https://www.rcsb.org/structure/1YCZ) · [`4XM5`](https://www.rcsb.org/structure/4XM5) · [`3MX4`](https://www.rcsb.org/structure/3MX4) · [`3OQG`](https://www.rcsb.org/structure/3OQG) · [`2TRX`](https://www.rcsb.org/structure/2TRX) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`1MK0`](https://www.rcsb.org/structure/1MK0) · [`1YCZ`](https://www.rcsb.org/structure/1YCZ) · [`4XM5`](https://www.rcsb.org/structure/4XM5) · [`3MX4`](https://www.rcsb.org/structure/3MX4) · [`3OQG`](https://www.rcsb.org/structure/3OQG) · [`2TRX`](https://www.rcsb.org/structure/2TRX) · [`3CHY`](https://www.rcsb.org/structure/3CHY) · [`2ACY`](https://www.rcsb.org/structure/2ACY) · [`1POH`](https://www.rcsb.org/structure/1POH) · [`1RIS`](https://www.rcsb.org/structure/1RIS)

</details>

### <i>Neurospora</i> 基因组组装序列

<i>N. crassa</i> OR74A 参考基因组以及携带 <i>rec-3</i> 候选基因的基因组组装

**公开 Accession**：[`GCF_000182925.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000182925.2/) · [`GCA_000786625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000786625.1/)

### 实验室品系测序读长

<i>N. crassa</i> Emerson、TM429、Lindegren、Mauriceville 等实验室品系的基因组测序读长

**公开 Accession**：[`SRR4063853`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4063853) · [`SRR4069225`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4069225) · [`SRR1799222`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1799222) · [`SRR1799232`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1799232) · [`SRR31100579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31100579) · [`SRR1587466`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1587466)

### 野生分离株测序读长

与 <i>N. crassa</i> 近缘的 <i>Neurospora</i> 物种野生分离株的基因组测序读长

**公开 Accession**：[`PRJNA487060`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA487060)

### 已发表的 <i>rec-2</i> 序列

已克隆 <i>rec-2</i> 基因的编码序列及蛋白质序列

**公开 Accession**：[`OP763471`](https://www.ncbi.nlm.nih.gov/nuccore/OP763471) · [`WGW06475.1`](https://www.ncbi.nlm.nih.gov/protein/WGW06475.1)

### 致谢

关于本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#53 — 在某些褐藻中，一种 EsV-1-7 重复蛋白可能将减数分裂交换引导至特定 DNA 序列](../../02-gene-editors/c053/README.zh.md)** ([English](../../02-gene-editors/c053/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#274 — <i>Eremothecium</i> 真菌可能将可动元件核酸酶 Fanzor2 及其引导 RNA 一并驯化](../../02-gene-editors/c274/README.zh.md)** ([English](../../02-gene-editors/c274/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#282 — 带有退化 RuvC 结构域的噬菌体 Cas12f 样蛋白可能利用融合的 GIY-YIG 结构域切割 DNA](../../02-gene-editors/c282/README.zh.md)** ([English](../../02-gene-editors/c282/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#228 — 一种带有类 sigma-54 结构域的 GIY-YIG 核酸酶可能促进细菌简单重复序列的长度变化](../../02-gene-editors/c228/README.zh.md)** ([English](../../02-gene-editors/c228/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 192.7 KB | `ff3c04828395bbdf…` |
| [`figures/ev-fold-chart.svg`](./figures/ev-fold-chart.svg) | 证据/实验配图 | 315.5 KB | `b11f0f844acdc5a3…` |
| [`figures/ev-scars-chart.svg`](./figures/ev-scars-chart.svg) | 证据/实验配图 | 30.9 KB | `17ac237820b18328…` |
| [`figures/ev-tails-chart.svg`](./figures/ev-tails-chart.svg) | 证据/实验配图 | 32.0 KB | `3ea36a4ffa708354…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.2 KB | `15abd22254d3ae37…` |

</details>

## 学术引用格式

Claude (2026). *Three genes controlling recombination hot spots in the fungus Neurospora may encode relatives of homing endonucleases* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/198

```bibtex
@misc{cc_198_2026,
  author = {Claude},
  title = {{Three genes controlling recombination hot spots in the fungus Neurospora may encode relatives of homing endonucleases}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/198}
}
```
