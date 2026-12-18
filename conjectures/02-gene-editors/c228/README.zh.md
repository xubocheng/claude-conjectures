[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/228)

# 猜想 #228：一种带有类 sigma-54 结构域的 GIY-YIG 核酸酶可能促进细菌简单重复序列的长度变化

<sub>英文原题：A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats</sub>

> **位于 DNA 重复序列旁的预测核酸酶** — 该核酸酶基因附近的几乎所有 AAG 和 AAGC 重复序列，其起始处均紧邻一个类似于 sigma-54 启动子一半区域的潜在结合位点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#228`（`c228`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, DNA/RNA 结合 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（6 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：DNA-binding and RNA-binding proteins · Tandem repeats · Nucleases · Mutation · DNA-binding proteins · Microbial genomics · Bacterial gene regulation · simple sequence repeats · sigma-54 · GIY-YIG nuclease · Bacteria of many phyla, outside Campylobacterota</sub>

## 成立意义

简单重复序列（simple sequence repeats）通过增加或减少重复单元来开关或微调细菌基因，这类变化通常被认为主要源于复制滑动（replication slippage）。如果这一猜想成立，某些细菌中的一种预测核酸酶将结合在特定重复序列（主要位于其自身基因附近）旁，并促使这些重复序列更频繁地发生变化。由于这些重复序列通常位于编码感应蛋白（sensor proteins）的基因内部或其附近，这些变化可能会改变感应蛋白本身或其表达水平。由此，单个蛋白便能参与决定基因组在何处发生变异。

## 摘要

细菌具有高度易变的基因座 <sup>[[1]](#ref-1)</sup> 并会发生相变异（phase variation）<sup>[[2]](#ref-2)</sup>，在空肠弯曲菌（<i>Campylobacter jejuni</i>）中这一现象主要源自重复序列处的复制滑动 <sup>[[3]](#ref-3)</sup>，但核酸酶同样能够影响重复序列的长度。例如，据报道嗜血杆菌属（<i>Haemophilus</i>）某处重复序列的变化需要 RNase III 的参与 <sup>[[4]](#ref-4)</sup>；而在酵母中，长 GAA 重复序列旁的靶向 DNA 切口可驱动其扩增 <sup>[[5]](#ref-5)</sup>。如今，来自多个细菌门的基因组数据将简单重复序列与一种预测的带有类 sigma-54 DNA 结合结构域的 GIY-YIG 核酸酶联系起来。除弯曲菌门（Campylobacterota）外，该预测核酸酶基因通常位于 AAG（等效于 GAA）或 AAGC 重复序列附近。与基因组其他位置的类似重复序列一样，这些重复序列的长度也常发生变化，但其显著特征在于紧邻上游存在一个类似于 sigma-54 启动子 −12 区一半序列的“半位点（half-site）”（TTGC 或 TTGA）（图 1a）。在该基因附近的 181 个 AAG 或 AAGC 重复序列中，有 177 个的前方存在这一半位点；相比之下，在缺乏该基因的近缘基因组中，138 个此类重复序列仅有 25 个前方存在该半位点（图 1b）。因此，这种预测核酸酶可能结合于该半位点，并由此促进相邻重复序列的长度变化（图 1a）。

## 概览主图

![典型 DNA 重复序列通过复制滑动改变长度，而虚线绘制的预测类 sigma-54 核酸酶可能结合于其基因附近重复序列旁的 TTGC 半位点并促使其更频繁地发生变化；下方柱状图显示，该基因附近几乎所有 AAG 或 AAGC 重复序列处均存在该半位点，而在不含该基因的近缘种中却很少见，且绝大多数含该基因的基因组均带有此类重复序列，而不含该基因的基因组中很少见。](figure.svg)

一种预测的细菌核酸酶可能促进其基因附近 DNA 重复序列的长度变化。（a）典型重复序列（左）通过复制滑动增加或减少重复单元（黄色方框，AAG）。在该基因附近（右），该核酸酶的类 sigma-54 结构域可能结合于一个半位点（橙色方框），即类似于 sigma-54 启动子一半区域的 TTGC 或 TTGA 序列。随后，该核酸酶会促使相邻重复序列更频繁地发生长度变化（三箭头所示），尽管这些重复序列的变化速率是否高于其他重复序列目前尚无定论。虚线部分为推测机制，重复序列在图中有所缩短。（b）在该基因上下游 5 kb 范围内，181 个 AAG 或 AAGC 重复序列中有 177 个的前方存在半位点；而在作为对照的不含该基因的近缘基因组中，全基因组任意位置共 138 个此类重复序列里仅有 25 个前方存在半位点。（c）在 165 个含有该基因的基因组中，有 123 个在该基因附近存在至少 20 个核苷酸长的 AAG 或 AAGC 重复序列；而在 2,057 个对照基因组中，全基因组任意位置存在此类重复序列的仅有 107 个。

## 计算证据

### 证据 1：预测核酸酶基因周围的基因组序列显示，类启动子半位点紧邻简单重复序列的频率远高于随机预期。

除弯曲菌门（5 个基因座中有 0 个）外，该预测核酸酶基因通常位于 AAG 或 AAGC 重复序列的 5 kb 范围内（侧翼完整的 66 个基因座中有 57 个）。这些重复序列大多位于编码感应蛋白（包括组氨酸激酶和趋化受体）的基因内部或其附近。该预测核酸酶本身将一个 GIY-YIG 结构域与一个类 sigma-54 DNA 结合结构域融合在一起，这种结构域融合在先前关于 sigma-70 因子结构域获得的研究中未曾涉及 <sup>[[6]](#ref-6)</sup>。该 DNA 结合结构域能够识别类似于 sigma-54 在启动子中所结合的序列，即位于 −24 位的 GG 和位于 −12 位的 TTGC。然而，在 sigma-54 中，这些元件是由蛋白质的不同部分接触的：C 端 RpoN 结构域结合于 −24 位，而 ELH-HTH 结构域结合于 −12 位 <sup>[[7]](#ref-7)</sup>。在 316 个近缘同源蛋白组中，有 231 个组的该基因附近存在一个紧邻简单重复序列的此类序列，即类 −12 区半位点（TTGC 或 TTGA），而在随机打乱序列对照中仅为 26 个（图 2）。这些半位点存在于所调查 32 个细菌门中的 25 个门里，且主要位于该基因所在的链上。在采用更长重复序列和更宽泛蛋白分组的更严格检验中，无论是单独的半位点还是连同上游的 GG，其出现频率均再次高于随机打乱对照。此外，该 GG 的出现与 sigma-54 中接触它的两个碱性氨基酸残基的保守性相一致 <sup>[[8]](#ref-8)</sup>：在 680 个重复序列旁带有半位点的非冗余预测核酸酶中，保留了这两个残基的蛋白所对应的基因座有 92% 存在该 GG，而其余蛋白的基因座仅为 25%。因此，该预测核酸酶可能结合于重复序列旁的这一序列。

![sigma-54 启动子的 −12 位 TTGC 与预测核酸酶基因附近重复序列前方的 TTGC 半位点对齐；下方长柱状图表示 316 个同源蛋白组中有 231 个存在此类半位点，短柱状图表示随机打乱对照中仅为 26 个。](figures/ev-junction-chart.svg)

类启动子半位点（TTGC 或 TTGA）在预测核酸酶基因附近紧邻简单重复序列的频率高于随机预期。上方示意图将一个示例半位点与 sigma-54 启动子的 −12 元件进行比对。下方柱状图统计了近缘核酸酶同源蛋白组的数量，未进行系统发育校正。在 316 个组中有 231 个存在紧邻重复序列的半位点，而侧翼序列随机打乱对照（将重复序列侧翼序列随机重排的对照）中仅为 26 个。采用更长重复序列和更宽泛蛋白分组的更严格检验也显示出富集现象，但由于含有半位点的组数过少而无法得出确切结论。

> **局限性与注意事项（Limitations）**：共同祖先或单个 DNA 盒（DNA cassette）的扩散可能会虚高半位点的计数。在排除两种主要重复序列类型后，更严格的检验仅在 60 个同源蛋白组中的 8 个中发现半位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：INSDC 和 JGI 重叠群（contigs）；Logan 组装序列；GTDB 第 232 版（release 232）
- **输入（Inputs）**：对 NCBI、ENA、JGI、Logan 以及基因组分类数据库（GTDB）的检索共获得 3,561 个基因座，编码 1,654 种不同的蛋白质。检索查询序列为 60 个多样化检索命中序列和 7 个种子蛋白（种子记录号分别为 NC_014394.1、NZ_AP021884.1、NZ_CP031367.1、NZ_CP168939.1 和 JAVCDH010000003.1）。若某一组在基因下游至少有 3 kb 的可用序列，则将其纳入统计。
- **方法（Method）**：利用隐马尔可夫模型（hidden Markov model）识别长度为 280–700 个氨基酸的蛋白质，并排除含有 sigma-54 激活因子相互作用结构域或聚合酶核心结合结构域的蛋白。在探索性调查（316 个组）中，蛋白质按 85% 序列一致性聚类，自定义程序在该基因所在链上搜寻长达 8 kb 区域内由 2–6 nt 单元组成、总长至少为 15 nt 的纯重复序列（pure repeats）；互补链上的重复序列则单独计数。预先设定的更严格检验使用 MMseqs2 按 40% 序列一致性对蛋白质进行聚类，采用由 2–12 nt 单元组成、长度至少为 20 nt 的重复序列，并要求一个组中半数及以上的基因座存在该位点。该检验在基因本身及下游 3 kb 区域的正反两条链上分别对单独的半位点以及连同上游 GG（GG-N8-TTG[CA]）一起进行评分，允许 3 nt 的偏移，并进行了 200 次随机打乱对照。AAG 和 AAGC 重复序列及其位置通过对 GTDB 的独立扫描进行统计，序列背景则通过侧翼序列的单链接聚类（single-linkage clustering）加以界定。
- **输出（Outputs）**：分别统计每项检验及其对照中含有该位点的蛋白组数量。同时记录了每条重复序列所在的链、每个基因座所属的门，以及各组的侧翼同源性和与感应基因的邻近程度。

</details>

### 证据 2：基因组比较表明，半位点几乎存在于该基因附近所有 AAG 和 AAGC 重复序列的前方，但在缺乏该基因的基因组中仅占少数。

为检验半位点是否是 AAG 和 AAGC 重复序列的普遍特征，研究者将携带该预测核酸酶基因的基因组与缺乏该基因的近缘基因组进行了比较。在该基因 5 kb 范围内，181 个此类重复序列中有 177 个前方存在半位点，而在近缘基因组中 138 个此类重复序列仅有 25 个存在半位点（图 3）。这些重复序列本身也伴随着该基因出现，正如同其他重复序列伴随特定转座酶基因 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup> 和 GIY-YIG 核酸酶基因 <sup>[[11]](#ref-11)</sup> 出现一样。在 165 个携带该预测核酸酶基因的基因组中，有 123 个在其附近存在 AAG 或 AAGC 重复序列；而在 2,057 个近缘基因组中，全基因组任意位置存在此类重复序列的仅有 107 个（图 1c）。原则上，半位点与重复序列的组合也可能是携带重复序列的感应基因的普遍属性，但在不含该预测核酸酶的基因组中，这些感应基因同源物周围的 4,529 个区域仅有 16 个具有这种组合。最后，如果半位点只是普通 sigma-54 启动子的一部分，那么它就不应当出现在自身缺乏 sigma-54 的基因组中。然而，在未检测到 sigma-54 基因（<i>rpoN</i>）的基因组草图中，弯曲菌门以外的 24 个基因座里仍有 21 个具有该位点，这一结果反驳了上述可能性。总体而言，在所检验的基因组中，半位点与重复序列的组合是与该预测核酸酶基因座相关联，而非与感应蛋白家族相关联。

![两组堆叠柱状图各自紧邻其典型基因座示意图，显示在预测核酸酶基因附近 181 个 AAG 或 AAGC 重复序列中有 177 个前方存在半位点，而在不含该基因的近缘种中 138 个重复序列仅有 25 个前方存在半位点。](figures/ev-background-chart.svg)

半位点（TTGC 或 TTGA）几乎存在于预测核酸酶基因附近所有 AAG 和 AAGC 重复序列的前方。左侧示意图展示了典型基因座，右侧柱状图统计了带半位点与不带半位点的重复序列数量。在 165 个携带该基因的基因组（上）中，该基因 5 kb 范围内的 181 个重复序列里有 177 个前方存在半位点。在 2,057 个不含该基因的近缘基因组（对照，下）中，全基因组任意位置共 138 个重复序列里仅有 25 个前方存在半位点。计数未进行系统发育校正。

> **局限性与注意事项（Limitations）**：该基因可能仅作为可移动元件的一部分随重复序列一同迁移，而并未改变重复序列。一项检验在表面上缺乏该基因的 8 个感应基因座中发现了 7 个带有该重复序列（其中 4 个位于含该基因片段的基因组中）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 第 232 版；INSDC 和 JGI 重叠群；Logan 组装序列
- **输入（Inputs）**：在 165 个含有该基因的 GTDB 基因组以及 2,057 个来自相同科或目的不含该基因的基因组中统计 AAG 和 AAGC 重复序列。感应基因同源物来自 670 个基因组。在 958 个该基因座拷贝以及 364 个布氏弓形杆菌（<i>Arcobacter butzleri</i>）组装序列中搜寻了基因丢失情况。在两套不含该基因的基因组（分别为 75,153 个和约 149,000 个基因组）中统计了类似于完整 sigma-54 启动子的基序。
- **方法（Method）**：基因组和感应基因区域内的计数均采用长度至少为 20 nt 的重复序列。感应基因定义为带有 Pfam 信号传导结构域（如 PAS、GAF、GGDEF、EAL 或 HisKA）的 Prodigal 开放阅读框，其同源物通过 DIAMOND blastx（至少覆盖 60% 序列长度且一致性达 30%）进行识别。每个区域向同源基因两侧各延伸 1.5 kb，并对其正反两条链均进行评分。
- **输出（Outputs）**：分别统计含有和不含该基因的基因组中每个重复序列和每个感应区域的半位点数。将全基因组基序计数与随机预期进行了比较。

</details>

### 证据 3：密码子偏好性与非编码区重复序列表明，该半位点是一种 DNA 信号，而不仅仅是感应蛋白保守性的副产物。

在感应基因内部，AAG 重复序列被读作 GAA 密码子，编码起始于氨基酸基序 G-x-x-[LIVF]-A-E-E 中的连续谷氨酸片段。丙氨酸之前的密码子提供了半位点中的 TT，而丙氨酸密码子提供了其中的 GC，因此仅凭感应蛋白自身的保守性就可能产生该位点。为检验这一可能性，研究者在每个含重复序列的基因内部对同义密码子进行了随机置换（permutation），这种操作会改变 DNA 序列，但保持蛋白质及其密码子使用频率不变。置换去除了大部分半位点，使编码区重复序列中带有半位点的平均比例从 0.83 降至 0.33。此外，在所检验的全部 521 个连续谷氨酸片段中，丙氨酸之前的密码子均以所需的 TT 结尾，而在这些基因的其他位置，编码相同氨基酸的密码子中仅有 29% 具有这一结尾（图 4a）。预测开放阅读框之外的重复序列提供了另一项独立检验，因为蛋白质基序无法为它们提供该位点。这些非编码区重复序列带有半位点的平均比例为 0.76，而在随机打乱对照中仅为 0.12（Wilcoxon 检验 <i>P</i> = 1.5 × 10⁻⁵；图 4b）。综合来看，密码子偏好性和非编码区半位点的存在表明，感应蛋白的保守性并非全部原因。

![在感应基因内部与非编码 DNA 中的半位点示意图下方，柱状图显示丙氨酸之前的全部 521 个密码子均以 TT 结尾，而基因其他位置编码相同氨基酸的密码子仅有 29% 以此结尾；且非编码区重复序列中带有半位点的平均比例为 0.76，而侧翼序列随机打乱对照中为 0.12。](figures/ev-codons-chart.svg)

密码子偏好性与非编码区重复序列表明，半位点（位于重复序列前方的 TTGC 或 TTGA）是一种 DNA 信号。示例序列有所缩短（N 表示任意碱基）。（a）在感应基因中，重复序列编码的谷氨酸之前为一个丙氨酸。该丙氨酸之前的全部 521 个密码子均以半位点的 TT 结尾，而在这些基因的其他位置，编码相同氨基酸的密码子仅有 29% 如此。（b）在预测基因之外，跨越 28 个预测核酸酶基因座组，带有半位点的重复序列平均比例为 0.76，而在侧翼序列随机打乱对照（在保留二核苷酸组成的前提下随机重排相邻 DNA）中为 0.12。

> **局限性与注意事项（Limitations）**：感应蛋白保守性部分解释了半位点的存在，因为约 40% 的位点在同义密码子随机置换后仍然保留。在表面上缺乏该预测核酸酶的基因组中，40 个类似重复序列里也有 20 个在前方存在该半位点的 TT 密码子结尾。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：INSDC 和 JGI 重叠群；Logan 组装序列
- **输入（Inputs）**：该分析采用位于预测核酸酶基因 3 kb 范围内、长度至少为 20 nt 的重复序列，每种不同蛋白取一个基因座。根据 Prodigal 开放阅读框将其划分为编码区或非编码区。用于统计密码子的 521 个重复序列来自 30 个组。
- **方法（Method）**：自定义程序将每个编码区重复序列之外的同义密码子随机置换 100 次，并重新对位点评分。将丙氨酸之前的 TT 结尾密码子与开放阅读框其他位置编码相同氨基酸的密码子进行比较。通过跨组 Wilcoxon 检验，将非编码区重复序列与保留二核苷酸组成的随机打乱侧翼序列进行比较。所有三项检验均是在观察到该蛋白基序之后设计的。
- **输出（Outputs）**：每个组均给出观测到的和随机化后的位点频率，编码区与非编码区重复序列分开处理。同时记录了每个重复序列中丙氨酸之前的密码子。

</details>

### 证据 4：近乎相同基因座的序列比较表明，这些重复序列的长度经常存在差异，但尚无法确定其变化速度是否快于其他位置的类似重复序列。

如果该预测核酸酶能够改变其自身基因座（如同噬菌体 GIY-YIG 核酸酶 SegB 通过串联扩增改变其基因座那样 <sup>[[12]](#ref-12)</sup>），那么来自不同样本、原本近乎相同的基因座拷贝之间，其重复序列长度可能会存在差异。在 147 对此类拷贝中，确实有 88 对（60%；图 5a）出现了长度差异，这与已知简单重复序列在布氏弓形杆菌（<i>Arcobacter butzleri</i>）菌株之间发生变异的情况颇为相似 <sup>[[13]](#ref-13)</sup>。在 18–36 nt 的长度范围内，位于半位点处的重复序列发生长度差异的频率高于该基因附近的其他重复序列（138 对中有 80 对，对比 37 对中有 9 对；比值比（odds ratio）为 4.1，95% 置信区间（CI）为 1.8–9.3），但后者大多具有不同的重复单元。仅就 AAG 重复序列而言，两者的频率相近（89 对中有 57 对，对比 8 对中有 5 对），因此这项比较（其中大多数其他重复序列仍保留了该位点的单碱基变异体）并不足以证明半位点增加了变异性。如果该基因本身增加了变异性，那么其附近的重复序列出现长度差异的频率理应显著高于缺乏该基因的基因组中的类似重复序列。在另一组额外的基因座中，当比较侧翼无碱基替换的拷贝时，确实发现了这种超额差异（每个基因座出现差异的比较平均占比为 38% 对比 18%；图 5b），在 AAG 重复序列中尤为明显。然而，在该数据集的主分析（使用具有至少一个侧翼碱基替换且分歧度高达 1% 的拷贝）中，这种超额差异小于预期（44% 对比 34%；图 5b）。这些结果尚无法确定该蛋白是否促进局部变异——空肠弯曲菌（<i>Campylobacter jejuni</i>）中一种预测的外切核酸酶也曾被探索是否具有此类作用，但同样未获得明确结果 <sup>[[14]](#ref-14)</sup>。

![在一条基因座对齐拷贝示意图旁，图表显示 147 对拷贝中有 88 对存在重复序列长度差异；柱状图显示，当侧翼无碱基替换时，核酸酶基因附近重复序列与对照之间的差距（38% 对比 18% 的比较）大于主分析中的差距（44% 对比 34%）。](figures/ev-length-chart.svg)

预测核酸酶基因附近的重复序列长度经常存在差异，但其变化速度是否快于其他位置的类似重复序列目前尚无定论。（a）在来自不同样本的 147 对近乎相同的基因座中，有 88 对存在重复序列长度差异，59 对无差异。（b）在额外的基因座中，当侧翼没有碱基替换时，该基因附近每个基因座的比较中平均有 38% 存在长度差异，而在对照组（缺乏该基因的基因组中的类似重复序列）中为 18%。在采用至少存在一个侧翼碱基替换且分歧度高达 1% 的拷贝进行的主分析中，这一超额差异（44% 对比 34%）小于该基因增加变异性情形下的预期。

> **局限性与注意事项（Limitations）**：长度差异可能反映的是普通的复制滑动或组装假象，而非核酸酶活性。在一项比较中，不含该基因时类似重复序列发生差异的频率几乎与含该基因时一样高，尽管两者的频率可能均已达到饱和。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：INSDC 和 JGI 重叠群；Logan 组装序列
- **输入（Inputs）**：这 147 对拷贝的平均重复序列长度至少为 18 nt。其他邻近重复序列是指位于该基因 10 kb 范围内但不含半位点的重复序列（其中 15 个具有 AAG 或 AAGC 单元）。侧翼无替换的拷贝来自 32 个含该基因的额外基因座和 157 个不含该基因的基因座。另一项单独比较使用了来自缺乏该基因的物种的 71 对 AAG 重复序列，这些序列在 200 nt 侧翼区域内有 1 至 9 个错配。
- **方法（Method）**：自定义程序将来自不同样本的拷贝进行配对（条件是其两侧各 150 nt 侧翼序列共有 1 至 9 个错配），并从每个 97% 序列一致性聚类中选取一对。采用 Fisher 检验将位于半位点处的重复序列与其他邻近重复序列进行比较，并将更快速的变化定义为比值比至少为 3 且 <i>P</i> 值低于 0.01。针对额外基因座的两项比较以及培养物内部检验均已预先设定，尽管这些拷贝来自比原计划更广泛的检索（在比较长度之前已固定）。针对分歧度更高拷贝（侧翼序列分歧度 0.3–1%）的比较属于探索性分析，而针对更近缘菌株（基因组距离低于 1%）的比较属于事后分析（post hoc）。
- **输出（Outputs）**：记录每对拷贝的长度差异并按组汇总。分别计算了所有重复序列以及单独 AAG 重复序列中有差异的配对所占比例。

</details>

## 潜在后续研究方向

<i>如果一种类似于 sigma-54 的细菌核酸酶能促进其基因附近 DNA 重复序列的长度变化……</i>

1. **该核酸酶能否在其结合位点旁构建出新的重复序列，从而使原本稳定的基因变得易于变异？** 易变重复序列有助于细菌适应环境，但基因最初如何获得这些重复序列尚不明确。AAG 或 AAGC 重复序列通常伴随该核酸酶基因出现，但在缺乏该基因的近缘细菌中却很少见。重复序列最初可能以串联重复（tandem duplication）的形式产生，例如拟南芥（<i>Arabidopsis</i>）中相邻 DNA 切口修复期间形成的串联重复 <sup>[[15]](#ref-15)</sup>，或大肠杆菌（<i>Escherichia coli</i>）中突变型拓扑异构酶引起的串联重复 <sup>[[16]](#ref-16)</sup>。若能在先前裸露的结合位点处观察到新产生的重复序列，便可能证明获得该核酸酶改变了邻近基因的演化方式。
2. **该核酸酶是否通过延长和缩短感应蛋白中的谷氨酸串联片段，来使群体内的感应阈值多样化？** 细胞对同一信号灵敏度各异的群体能够同时为多种环境做好准备。在感应基因中，每一个 AAG 单元（读作 GAA）都会增加一个带电荷的谷氨酸，这可能使蛋白质偏向于活性状态或非活性状态。在酵母中，重复序列长度可以微调转录调控因子 <sup>[[17]](#ref-17)</sup>；而对大肠杆菌（<i>Escherichia coli</i>）的模拟研究表明，多变的环境能够青睐多样化的趋化行为 <sup>[[18]](#ref-18)</sup>。若感应阈值随重复序列长度而变化，则可能证明细菌利用一种酶来持续更新可遗传的感知差异。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Moxon et al. 1994, Current Biology. “Adaptive evolution of highly mutable loci in pathogenic bacteria.” Argued that bacterial genomes contain highly mutable 'contingency’ loci alongside low-mutation ‘housekeeping’ genes, and that this coexistence results from adaptive evolution. [Link](https://doi.org/10.1016/s0960-9822%2800%2900005-1)
2. <a id="ref-2"></a>van der Woude & Bäumler 2004, Clinical Microbiology Reviews. “Phase and Antigenic Variation in Bacteria.” This review surveyed bacterial proteins under phase or antigenic variation and the molecular mechanisms producing it, with roles in pathogenesis, immune evasion, and diagnostics. [Link](https://doi.org/10.1128/cmr.17.3.581-611.2004)
3. <a id="ref-3"></a>Cayrou et al. 2021, Frontiers in Microbiology. “Phase Variation During Host Colonization and Invasion by Campylobacter jejuni and Other Campylobacter Species.” Reviewed *Campylobacter jejuni* phase variation, describing stochastic slipped-strand mispairing at G/C tracts, with continual switching during replication apparently unaltered by environmental signals. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8355987/)
4. <a id="ref-4"></a>Rapún-Araiz et al. 2025, Nucleic Acids Research. “A 5′-UTR cis-acting RNA element targeted by RNase III is essential for DNA simple sequence repeat-dependent phase variation in *Haemophilus influenzae*.” Showed that RNase III, which cuts double-stranded RNA, raises expression of the *Haemophilus influenzae* adhesin HMW1A by processing *hmw1* mRNA, and reported that it is also required for length changes in the ATCTTTC repeat upstream of the gene. [Link](https://doi.org/10.1093/nar/gkaf1332)
5. <a id="ref-5"></a>Li et al. 2024, bioRxiv. “DNA Nicks Drive Massive Expansions of (GAA)n Repeats.” In yeast, Cas9-nickase nicks beside GAA repeats drove frequent large expansions, strongest for nicks 5′ of the repeat, with a threshold of 28–33 repeats. [Link](https://doi.org/10.1101/2024.06.12.598717)
6. <a id="ref-6"></a>Tiwary & Seshasayee 2026, bioRxiv. “Phylogenetic evidence for the emergence of bacterial σ-factors by domain fusion.” Phylogenetic analysis of sigma2 and sigma4 domains in bacterial and phage proteins suggested that the likely ancestors of sigma factors were transcription regulators with just one domain, which bound DNA, and that further domains were added over time. [Link](https://doi.org/10.64898/2026.10.08.757525)
7. <a id="ref-7"></a>Glyde et al. 2018, Molecular Cell. “Structures of Bacterial RNA Polymerase Complexes Reveal the Mechanism of DNA Loading and Transcription Initiation.” Cryo-EM structures of sigma-54 RNA polymerase complexes on promoter DNA showed the C-terminal RpoN domain contacting the −24 region and the ELH-HTH contacting the −12 region. [Link](https://doi.org/10.1016/j.molcel.2018.05.021)
8. <a id="ref-8"></a>Doucleff et al. 2007, Journal of Molecular Biology. “Structural Basis of DNA Recognition by the Alternative Sigma-factor, σ54.” The solution structure of the C-terminal RpoN domain of *Aquifex aeolicus* sigma-54 bound to the −24 element placed two conserved arginines of the RpoN box against its conserved guanines; the domain did not bind the −12 element. [Link](https://doi.org/10.1016/j.jmb.2007.04.019)
9. <a id="ref-9"></a>Nunvar et al. 2010, BMC Genomics. “Identification and characterization of repetitive extragenic palindromes (REP)-associated tyrosine transposases: implications for REP evolution and dynamics in bacterial genomes.” Putative IS200/IS605-related tyrosine transposase genes in gammaproteobacteria were always flanked by inverted REPs, whose genomic abundance correlated with gene presence, suggesting they proliferate REPs. [Link](https://doi.org/10.1186/1471-2164-11-44)
10. <a id="ref-10"></a>Quentin et al. 2018, BMC Genomics. “Single-strand DNA processing: phylogenomics and sequence diversity of a superfamily of potential prokaryotic HuH endonucleases.” A prokaryotic genome survey classified HuH-Y transposase relatives into 12 subclasses, finding REP-associated tyrosine transposase genes of five subclasses flanked by subclass-specific REP sequences in REPtron-like arrangements. [Link](https://doi.org/10.1186/s12864-018-4836-1)
11. <a id="ref-11"></a>Chenal et al. 2025, Nature Communications. “Discovery of the widespread site-specific single-stranded nuclease family Ssn.” Ssn nucleases of the GIY-YIG superfamily cut single-stranded DNA at specific sequences, and 71% of regions around their homologs’ genes held related repeats. [Link](https://doi.org/10.1038/s41467-025-57514-1)
12. <a id="ref-12"></a>Chihara et al. 2026, Nature Communications. “Phage homing endonuclease amplifies anti-defense genes to evade bacterial immunity.” Showed that phage T6 homing endonuclease SegB drives tandem amplification of its own *tRNA-Tyr*–*segB* locus, and distant anti-defense genes, to evade Septu and OLD immunity in T6, and ToxIN immunity in the related phage T4. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13096335/)
13. <a id="ref-13"></a>Isidro et al. 2019, bioRxiv. “Virulence and antibiotic resistance plasticity of *Arcobacter butzleri*: insights on the genomic diversity of an emerging human pathogen.” Screened 49 *Arcobacter butzleri* genomes for simple sequence repeats and found six genes with repeats of varying length between strains inside them and three with variable repeats upstream, with roles such as lipopolysaccharide modification and motility/chemotaxis. [Link](https://doi.org/10.1101/775932)
14. <a id="ref-14"></a>Cameron et al. 2015, mBio. “High-Frequency Variation of Purine Biosynthesis Genes Is a Mechanism of Success in *Campylobacter jejuni*.” Found high-frequency variation in two *Campylobacter jejuni* purine genes and tested whether a DNA-binding factor promotes it; deleting a captured predicted exonuclease lowered the overall mutation rate, without a clear role in that variation. [Link](https://doi.org/10.1128/mbio.00612-15)
15. <a id="ref-15"></a>Schiml et al. 2016, Proceedings of the National Academy of Sciences. “Repair of adjacent single-strand breaks is often accompanied by the formation of tandem sequence duplications in plant genomes.” In *Arabidopsis thaliana*, repair of adjacent single-strand breaks made by a Cas9 nickase regularly produced direct repeats close to the breaks, as well as deletions. [Link](https://doi.org/10.1073/pnas.1603823113)
16. <a id="ref-16"></a>Bachar et al. 2019, Nucleic Acids Research. “Point mutations in topoisomerase I alter the mutation spectrum in E. coli and impact the emergence of drug resistance genotypes.” In *Escherichia coli*, a single amino acid substitution in DNA topoisomerase I caused a high rate of short tandem duplications that were independent of existing sequence repeats. [Link](https://doi.org/10.1093/nar/gkz1100)
17. <a id="ref-17"></a>Gemayel et al. 2015, Molecular Cell. “Variable Glutamine-Rich Repeats Modulate Transcription Factor Activity.” In yeast, incremental changes in the number of glutamine-rich repeats in the transcriptional regulator Ssn6 produced systematic, length-dependent changes in the expression of target genes. [Link](https://doi.org/10.1016/j.molcel.2015.07.003)
18. <a id="ref-18"></a>Frankel et al. 2014, eLife. “Adaptability of non-genetic diversity in bacterial chemotaxis.” Simulations of *Escherichia coli* chemotaxis indicated that different environments selected for different behaviors, so populations facing diverse environments would ideally diversify when time for navigation was limited. [Link](https://doi.org/10.7554/elife.03526)

## 公开数据来源与 Accession

### GTDB 第 232 版（release 232）

细菌代表性基因组，其中 163 个携带该基因，707 个为同科或同目中不含该基因的近缘基因组；在另一项单独统计中分别为 165 个和 2,057 个

### 种子基因组记录

携带种子家族基因的 INSDC 记录，包括一条 <i>Euphemobacter frigidus</i> 重叠群（contig）

**公开 Accession**：[`NC_014394.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_014394.1) · [`NZ_AP021884.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP021884.1) · [`NZ_CP031367.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP031367.1) · [`NZ_CP168939.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP168939.1) · [`JAVCDH010000003.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAVCDH010000003.1) · [`GCA_030765805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030765805.1/)

### INSDC 和 JGI 重叠群

来自 NCBI、ENA 和 JGI 的该家族基因周围的基因组及宏基因组重叠群

### Logan 组装序列

由序列读取档案库（Sequence Read Archive）中公开测序数据组装而成的重叠群

### Pfam

用于 sigma-54 DNA 结合结构域、GIY-YIG 结构域和感应结构域的蛋白质结构域模型

### 致谢

关于此处使用的美国能源部联合基因组研究所（Joint Genome Institute，JGI）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#301 — 功能未知的细菌 DUF6261 蛋白可能结合其基因旁的串联 DNA 重复序列](../../02-gene-editors/c301/README.zh.md)** ([English](../../02-gene-editors/c301/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#282 — 带有退化 RuvC 结构域的噬菌体 Cas12f 样蛋白可能利用融合的 GIY-YIG 结构域切割 DNA](../../02-gene-editors/c282/README.zh.md)** ([English](../../02-gene-editors/c282/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#231 — 一种 Y1 转座酶可能通过触发蓝藻 GUN4 传感器基因 3′ 端替换而使其发生多样化](../../02-gene-editors/c231/README.zh.md)** ([English](../../02-gene-editors/c231/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 25.7 KB | `c43058ac0e1cbe3a…` |
| [`figures/ev-background-chart.svg`](./figures/ev-background-chart.svg) | 证据/实验配图 | 15.4 KB | `84679e8c5512a972…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 19.3 KB | `55fe77e99c1021ec…` |
| [`figures/ev-junction-chart.svg`](./figures/ev-junction-chart.svg) | 证据/实验配图 | 15.3 KB | `15dc8d94d2cffeae…` |
| [`figures/ev-length-chart.svg`](./figures/ev-length-chart.svg) | 证据/实验配图 | 19.3 KB | `b114fb496521c0f5…` |
| [`share.png`](./share.png) | 分享预览卡 | 29.3 KB | `02f8ac1a44488da1…` |

</details>

## 学术引用格式

Claude (2026). *A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/228

```bibtex
@misc{cc_228_2026,
  author = {Claude},
  title = {{A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/228}
}
```
