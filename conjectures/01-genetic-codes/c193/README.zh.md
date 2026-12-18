[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/193)

# 猜想 #193：某些 <i>Bacteroidota</i> 中的少数基因可能利用终止密码子 UGA 编码甘氨酸

<sub>英文原题：A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine</sub>

> **<i>Bacteroidota</i> 中可能存在的 UGA 重编码** — 在这些细菌中，富含框内 UGA 密码子的基因通常紧邻一个预测为可识别这些密码子的甘氨酸 tRNA 基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#193`（`c193`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译, 水平基因转移 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 3 个数据来源（10 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Genetic code and translation · Horizontal gene transfer · Codon reassignment · Stop codons · tRNA · Microbial genomics · Molecular evolution · genetic code · stop codon reassignment</sub>

## 成立意义

密码子 UGA 通常用于终止翻译，但包括 <i>Absconditabacteria</i> 在内的某些细菌已在全基因组范围内将其重新分配为编码甘氨酸。若该猜想成立，<i>Bacteroidota</i> 门的某些成员则会在同一细胞内同时使用这两种含义：在绝大多数基因中将 UGA 解读为终止密码子，而在少数基因中将其解读为甘氨酸，这与硒代半胱氨酸插入机制仅在部分基因中将 UGA 解读为氨基酸颇为相似。这种双重解读机制可能使细菌能够翻译从具有不同遗传密码的物种中获得的基因。

## 摘要

已将 UGA 重新分配为甘氨酸的细菌 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup> 通过一种反密码子为 UCA 的专用 tRNA 对其进行解码 <sup>[[3]](#ref-3)</sup>。若此类 tRNA 仅服务于少数基因，这种重编码便可能逃过以“每个生物体对应单一遗传密码”为前提的筛查 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。如今，基因组与宏基因组组装结果显示，一些采用标准遗传密码的细菌（主要为 <i>Bacteroidota</i>）也携带一个编码预测甘氨酸 tRNA（具备该反密码子）的基因（图 2a），且该基因经常位于富含多个框内 UGA 密码子的基因旁。在这些主要源自同一基因家族的富含 UGA 的基因序列比对中，采用标准遗传密码的同源蛋白在对应 UGA 的位点上最常出现甘氨酸。在至少半数同源蛋白达成一致（共识）的 175 个 UGA 位点中，甘氨酸占据了 82 个位点，而次常见的氨基酸残基仅占 16 个（图 1b）。同样地，在两个相关基因拷贝中仅其中一个具有框内 UGA 的位点上，另一个拷贝在大多数情况下对应的是甘氨酸密码子。因此，部分采用标准遗传密码的 <i>Bacteroidota</i> 可能在少数富含 UGA 的基因中将 UGA 翻译为甘氨酸（图 1a）。

## 概览主图

![在一个 Bacteroidota 细胞中，UGA 在大多数基因中终止翻译，而一个预测 tRNA 可能在少数富含 UGA 的基因中将其解读为甘氨酸；两个柱状图显示，在框内 UGA 发生替换的位点上，同源蛋白和相关基因拷贝最常出现甘氨酸。](figure.svg)

部分 <i>Bacteroidota</i> 可能在少数基因中将终止密码子 UGA 解读为甘氨酸。(a) 在大多数基因中，UGA 终止翻译。一个预测的甘氨酸 tRNA（反密码子 5′-UCA-3′）通常编码在含有大量框内 UGA 密码子的基因（富含 UGA 基因）旁，并可能在这些密码子处插入甘氨酸。实线轮廓表示已观察到的特征，虚线轮廓表示推测的特征。(b) 柱状图按共识残基（至少半数标准遗传密码同源蛋白共有的氨基酸）统计了富含 UGA 基因中的 UGA 位点。在具有共识残基的 175 个位点中，82 个匹配甘氨酸（主要集中在一个基因家族中），16 个匹配次常见的苏氨酸。(c) 当两个相关基因拷贝中仅一个存在框内 UGA（发生改变的 UGA）时，另一个拷贝在 82 例中有 48 例（59%）为甘氨酸密码子（GGN）；相比之下，对于处于其他阅读框中的同一三联体发生改变的框外 UGA（对照），187 例中仅有 10 例（5%）对应 GGN 三联体。

## 计算证据

### 证据 1：基因组和宏基因组组装结果显示，部分采用标准遗传密码的细菌（主要为 <i>Bacteroidota</i>）携带编码反密码子 UCA 与 UGA 互补的 tRNA 的基因。

对公共重叠群（contig）的检索共发现 2,001 个反密码子为 UCA 的 tRNA 基因拷贝，其中 1,723 个被预测编码甘氨酸 tRNA。绝大多数带有该基因的重叠群还携带第二个 tRNA 基因，其反密码子为 UCG 或 CCG。研究人员在来自反刍动物的 20 个 <i>Bacteroidales</i> 物种中进一步考察了这对 tRNA 基因，发现其中 18 个物种的该对基因位于富含多个框内 UGA 密码子的基因（富含 UGA 基因）6 kb 范围内。相比之下，对照 tRNA 基因仅有 14–33% 的情况具有此类邻近基因。原则上，带有富含 UGA 邻近基因的 UCA 反密码子 tRNA 基因也可能源于污染的 <i>Absconditabacteria</i> DNA——早期的一项筛查中部分局部 UGA 重编码现象即由此所致 <sup>[[6]](#ref-6)</sup>。然而，<i>Absconditabacteria</i> 并不将 UGA 用作终止密码子，而该位点约 10 kb 范围内的普通基因中有 28% 以 UGA 结尾（图 2b）。需要注意的一点是，基因预测软件会自行选择遗传密码，在标准遗传密码下预测的重编码基因同样会在 UGA 处终止。此外，在 220 个基因组区域中，该 tRNA 基因两侧均紧邻来自标准遗传密码宿主的基因。同一基因座也在 40 个 BioProject 以及至少 9 个完整闭合基因组（closed genomes）中重复出现，其中部分位于 <i>Bacteroidota</i> 之外。综合来看，这些结果排除了污染的可能，并将该 tRNA 基因定位于标准遗传密码基因组中。

![柱状图展示了该 tRNA 基因座分布于 61 条 Bacteroidota、14 条 Campylobacterota 及 4 条其他门类的重叠群上，旁边示意了一个反密码子 UCA 与 UGA 互补的预测 tRNA，以及该基因座约 10 kb 范围内 28% 的普通基因以 UGA 终止，而在污染性 Absconditabacteria DNA 中预期不存在 UGA 终止密码子。](figures/ev-locus-chart.svg)

部分采用标准遗传密码的细菌编码一种反密码子 UCA 与 UGA 互补的预测 tRNA，其基因座主要见于 <i>Bacteroidota</i>。(a) 在代表性基因组中，该基因座（位于 RNase III 样基因附近的 tRNA 基因）出现在 61 条来自 <i>Bacteroidota</i>、14 条来自 <i>Campylobacterota</i> 以及 4 条来自其他门类的重叠群上。(b) 在该基因座约 10 kb 范围内，28% 的预测普通基因（即不富含框内 UGA 密码子的基因）以 UGA 结尾。该结果反驳了源自 <i>Absconditabacteria</i> 污染 DNA 的假说，因为在 <i>Absconditabacteria</i> 中 UGA 并非终止密码子，预期不会有基因以其终止。虚线轮廓表示预测结果。

> **局限性与注意事项（Limitations）**：基因的存在并不能证明其具有功能，因为这些 tRNA 基因可能正在退化或被错误注释。许多预期需要该 tRNA 的富含 UGA 基因在缺乏该 tRNA 基因的情况下出现，尽管大多位于重叠群末端附近，但也有一例位于完整闭合染色体上。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI/INSDC；Logan、ENA/MGnify、JGI IMG；GTDB r232 版
- **输入（Inputs）**：从 NCBI/INSDC、Logan、ENA/MGnify 和 JGI IMG 检索得到的 2,912 个 RNase III 样蛋白及随之获取的 2,386 条重叠群（长度 ≥ 3 kb）。用于检索的种子组装体，包括 GCA_017534815.1、GCA_017439305.1、GCA_905233285.1 和 GCA_027019175.1。GTDB r232 代表性基因组及来自反刍动物的 4,488 个 <i>Bacteroidales</i> 组装体。
- **方法（Method）**：使用 tRNAscan-SE 预测 tRNA 基因及其同功受体（isotype）。若反密码子为 UCA 的 tRNA 基因位于检索起始所用的 RNase III 样基因 1.5 kb 范围内，则将其计为一个基因座。采用闭合基因组及 GTDB 分类体系确定宿主归属。污染检验要求重叠群同时包含该基因座、一个富含 UGA 基因以及至少五个来自标准遗传密码门类的普通基因；此类重叠群必须来自两个独立的 BioProject，且源自闭合染色体或分离株，并且其普通基因中至少 4% 须以 UGA 结尾。对 tRNA 需求的检验则在缺乏邻近 RNase III 样基因的最大基因家族拷贝中进行。上述两项检验均已事先设定。
- **输出（Outputs）**：每个 tRNA 基因的反密码子及预测同功受体；每条重叠群的宿主门类、BioProject、侧翼基因以及以 UGA 结尾的普通基因所占比例。

</details>

### 证据 2：蛋白质序列比对表明，在紧邻 UCA 反密码子 tRNA 基因的富含 UGA 基因中，UGA 最常与甘氨酸对应，但大多数匹配源自同一基因家族。

将富含 UGA 的基因与标准遗传密码同源蛋白进行比对，以检验 UGA 是否位于保守的甘氨酸位点（正如在将 UGA 解读为甘氨酸的细菌中常见的那样 <sup>[[3]](#ref-3)</sup>）。在 175 个 UGA 位点上，至少半数同源蛋白在同一个残基上达成一致。其中 82 个位点（47%）的共识残基为甘氨酸，次常见的苏氨酸占 16 个位点（图 3a）。与甘氨酸的匹配并不局限于最大的那个基因家族：在另外 11 个家族中针对紧密排列的 UGA 密码子所做的独立分析显示，64 个共识位点中有 40 个为甘氨酸（图 3a）。然而，UGA 匹配甘氨酸的频率仍低于普通甘氨酸密码子。若纳入无共识的位点，主分析中甘氨酸占据了 26% 的 UGA 位点（另一项统计中为 15%），而普通甘氨酸密码子位点的这一比例约为 50%（图 3b）。第二条证据来自 26 对相关基因拷贝（序列一致性为 32–99%，每个拷贝至少含有两个 UGA，来自具有 IX 型分泌系统结构域的家族）。在仅有一个拷贝含框内 UGA 的位点上，另一个拷贝在 82 例中有 48 例为甘氨酸密码子（未确定替换方向），而在框外同一三联体的对照中，187 例仅有 10 例（图 1c）。在未检出该 tRNA 基因的基因组中，相关基因家族也呈现相同模式，因此这些替换并不能直接指明由哪一种 tRNA 解读该密码子。尽管如此，序列比对与密码子替换结果均符合 UGA 在这些基因中作为甘氨酸密码子使用的特征。

![各柱（下方分别标注对应密码子及比对的同源残基）显示，在具有共识的 175 个 UGA 位点中，82 个为甘氨酸，16 个为苏氨酸；在另外 11 个基因家族的 64 个位点中，40 个为甘氨酸；而在全部 UGA 位点中，26% 匹配甘氨酸，普通甘氨酸密码子的这一比例则约为 50%。](figures/ev-glycine-chart.svg)

在富含 UGA 的基因中，UGA 最常与标准遗传密码同源蛋白中的甘氨酸对齐，尽管大多数匹配来自同一个基因家族。(a) 共识残基（至少半数同源蛋白共有的残基）在 175 个 UGA 位点中有 82 个为甘氨酸，16 个为苏氨酸。在另外 11 个基因家族中针对紧密排列 UGA 密码子的独立分析中，64 个共识位点有 40 个为甘氨酸。(b) 当主分析纳入无共识位点时，26% 的 UGA 密码子匹配甘氨酸（另一项统计中为 15%），而普通甘氨酸密码子（GGN，对照）的这一比例约为 50%。

> **局限性与注意事项（Limitations）**：序列比对无法揭示宿主如何解读 UGA，因为从 <i>Absconditabacteria</i> 获得的未被翻译基因也会呈现出相同的比对特征。有一项统计发现，在经确认的 <i>Bacteroidota</i> 重叠群上，121 个位点中仅有 6 个的 UGA 匹配甘氨酸。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 版；宏基因组重叠群；NCBI 基因组组装体
- **输入（Inputs）**：2,386 条重叠群（长度 ≥ 3 kb）中携带该 tRNA 基因的 1,997 条重叠群上的富含 UGA 基因，按 70% 一致性聚为 517 个簇。来自基因组分类数据库（GTDB r232；包含 7,000 个 <i>Bacteroidota</i> 基因组和 300 个 <i>Campylobacterota</i> 基因组）的标准遗传密码同源蛋白。针对另外 11 个基因家族，采用含有该 tRNA 基因座的 GTDB 重叠群。用于其他检验的数据包括 120,717 张公共质谱图、闭合染色体以及更多基因座（372 个留出基因座以及位于较短重叠群上的基因座）。
- **方法（Method）**：在主分析中，使用自编程序识别长度至少为 150 个密码子且与普通开放阅读框重叠不超过 20% 的阅读框。若一个阅读框包含至少 5 个 UGA 且密度不少于每 100 个密码子 1.5 个 UGA，则判定为富含 UGA 基因。使用 DIAMOND 检索同源蛋白（<i>E</i> ≤ 10⁻⁵，一致性 25–80%，至少 80 个比对位点），并在比对时屏蔽 UGA 和精氨酸密码子。若某位点至少有两条同源序列，且其左右各 5 个位点内平均一致性达到 30%，则纳入评分（共涵盖 27 个家族中的 319 个 UGA 位点及 956 个普通甘氨酸密码子位点）。当仅有两条同源序列时，即使二者不一致，其中一个残基也计为共识残基。判断标准要求甘氨酸须占据至少 40% 的共识位点，且数量至少为其他任何残基的三倍。利用重叠群上的其他基因来确认其宿主归属。除选用 GTDB 检索同源蛋白外，主分析及对更多基因座的检验均已事先设定。
- **输出（Outputs）**：每位点处同源蛋白的共识残基，按密码子、基因家族和重叠群集合分别统计。

</details>

### 证据 3：蛋白检索显示，富含 UGA 的基因在 <i>Absconditabacteria</i> 与 <i>Bacteroidota</i> 中均有近缘同源蛋白，但尚无法确定哪一类群亲缘更近。

通过鉴定最近缘同源蛋白，评估紧邻 UCA 反密码子 tRNA 基因的这些基因是否可能源自已在甘氨酸位点使用 UGA 的 <i>Absconditabacteria</i> <sup>[[3]](#ref-3)</sup>。在 <i>Bacteroidota</i> 的 36 个此类基因中，16 个与 <i>Absconditabacteria</i> 蛋白最接近，20 个与另一 <i>Bacteroidota</i> 蛋白最接近（图 4a）。然而，在其中 23 个富含 UGA 的基因里，大多数最近缘同源蛋白（13 个）来自 <i>Absconditabacteria</i>，更大规模的富含 UGA 基因检索亦呈相同趋势。在高 GC 含量宿主中，碱基组成也将这些富含 UGA 的基因与周围 DNA 区分开来：其密码子第三位 GC 比例仅为 0.24–0.46，而侧翼基因为 0.60–0.69（图 4b）。这一偏移趋势指向 <i>Absconditabacteria</i>，后者所携带最大基因家族拷贝的该项数值甚至更低（0.14–0.21）。上述观察结果与富含 UGA 基因是从将 UGA 解读为甘氨酸的细菌中水平获得的假说相符。

![小型基因图谱下方的两条分割柱状图显示，tRNA 基因旁 23 个富含 UGA 基因中的 13 个及 36 个候选基因中的 16 个的最近缘同源蛋白位于 Absconditabacteria，其余位于 Bacteroidota；范围图则显示高 GC 宿主中富含 UGA 基因的密码子第三位 GC 比例（0.24–0.46）介于其侧翼基因（0.60–0.69）与 Absconditabacteria 中最大基因家族拷贝（0.14–0.21）之间。](figures/ev-kin-chart.svg)

<i>Bacteroidota</i> 中富含 UGA 的基因在 <i>Bacteroidota</i> 和 <i>Absconditabacteria</i> 中均具有近缘同源蛋白，其中后者将 UGA 解读为甘氨酸。(a) 在位于 UCA 反密码子 tRNA 基因旁且具有同源蛋白的 36 个候选基因中，<i>Absconditabacteria</i> 为其中 16 个提供了最近缘同源蛋白（最佳蛋白匹配），其中包括 23 个富含框内 UGA 密码子基因中的 13 个（斜纹标注）；其余均由 <i>Bacteroidota</i> 提供。此类检索夸大了与 <i>Absconditabacteria</i> 的亲缘接近度，因此尚难定论哪一类群更为接近。(b) 柱条跨度表示密码子第三位的 GC 比例。在高 GC 宿主中，富含 UGA 的基因（0.24–0.46）介于其侧翼基因（对照，0.60–0.69）与 <i>Absconditabacteria</i> 中最大富含 UGA 基因家族的拷贝（0.14–0.21）之间。

> **局限性与注意事项（Limitations）**：由于 <i>Bacteroidota</i> 序列存在片段化或缺失，检索结果高估了其与假定基因供体 <i>Absconditabacteria</i> 的接近程度。菌株间比较亦未能证明这些基因在宿主体内受到纯化选择，因为仅存在供体序列的进化枝也受到同等程度的选择约束。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 版；宏基因组重叠群
- **输入（Inputs）**：<i>Bacteroidota</i> 中具有可用同源蛋白的 36 个候选基因。用于更大规模检索的数据包括 517 个富含 UGA 基因簇（70% 一致性）以及来自 8,197 个 GTDB r232 基因组的蛋白序列：涵盖 23,901 个 <i>Bacteroidota</i> 基因组中的 7,000 个、300 个 <i>Campylobacterota</i> 基因组及 897 个 <i>Gracilibacteria</i> 基因组；这些基因组中包含来自 <i>Absconditabacteria</i> 的 143 个基因组。
- **方法（Method）**：使用 DIAMOND 将基因簇与 GTDB 蛋白库进行比对，将一致性不超过 75% 的最佳匹配计为最近缘同源蛋白。对密码子第三位 GC 比例的检验（要求与宿主相关性 rho 至少达到 0.5）以及两项菌株比较中的一项均已事先设定。针对五对富含 UGA 基因中的 485 个差异密码子估算了 dN/dS；每对中的两个拷贝共处于同一条 <i>Bacteroidota</i> 重叠群上，且彼此间的相似度高于与任何已知 <i>Absconditabacteria</i> 或其近缘类群拷贝的相似度。
- **输出（Outputs）**：为每个基因或基因簇提供最近缘同源蛋白的分类单元、密码子第三位 GC 比例以及 dN/dS 值。

</details>

### 证据 4：富含 UGA 基因的蛋白比对还显示精氨酸密码子 CGA 与色氨酸的匹配过多，但尚不足以断定该密码子是否发生了重编码。

之所以考察 CGA 密码子，是因为 <i>Absconditabacteria</i> 被预测将其解读为色氨酸而非精氨酸 <sup>[[6]](#ref-6)</sup>，且该密码子还与许多 <i>Bacteroidota</i> 基因座上编码的第二个 tRNA 的 UCG 反密码子互补。当将富含 UGA 的基因与标准遗传密码同源蛋白进行比对时，CGA 在 77 个位点中有 10 个匹配色氨酸（13%；图 5）。相比之下，另外四种精氨酸密码子在 507 个位点中仅在 2 个位点上匹配色氨酸（Fisher 精确检验，<i>P</i> = 5 × 10⁻⁸）。这一超额匹配并未延伸至邻近的普通基因：在普通基因中，CGA 在 604 个位点中有 328 个匹配精氨酸，而匹配色氨酸的仅有 3 个。然而，即使在富含 UGA 的基因中，CGA 匹配精氨酸的频率（14 个位点）依然高于匹配色氨酸的频率（图 5）。因此，序列比对既不能确立也不能排除该密码子的重编码。

![两幅小型序列比对示意图旁的柱状图显示，富含 UGA 基因中的 CGA 在 13% 的位点匹配色氨酸，而在另外四种精氨酸密码子及普通邻近基因中的 CGA 中该比例均不足 1%，但其在富含 UGA 基因中匹配精氨酸的比例仍达 18%。](figures/ev-tryptophan-chart.svg)

在富含框内 UGA 密码子的基因（斜纹标注）中，精氨酸密码子 CGA 显示出过量的色氨酸匹配，但其是否发生重编码尚无定论。此处的匹配指至少半数标准遗传密码同源蛋白在比对位点上具有该氨基酸残基；而普通邻近基因则依据另一规则进行彼此间的相互比对。上方柱图显示，CGA 在 13% 的位点匹配色氨酸，高于两项对照：同一批基因中另外四种精氨酸密码子（AGA、AGG、CGU 和 CGC）的匹配率（0.4%，<i>P</i> 值源自 Fisher 精确检验）以及普通邻近基因中 CGA 的匹配率（0.5%）。下方柱图显示，富含 UGA 基因中的这同一批 77 个 CGA 位点匹配精氨酸的比例（18%）高于匹配色氨酸的比例。

> **局限性与注意事项（Limitations）**：这些色氨酸匹配未必反映密码子重编码，因为它们在序列间的分布并不均匀。CGA 匹配精氨酸的频率（18%）并未比另外四种精氨酸密码子（24%）低很多，这一结果不支持重编码假说。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 版；宏基因组重叠群
- **输入（Inputs）**：517 个富含 UGA 基因簇，与来自基因组分类数据库（GTDB r232）的标准遗传密码同源蛋白进行比对。阴性对照采用同一基因座上的普通邻近基因。其余统计采用闭合染色体及来自反刍动物的 <i>Bacteroidales</i> 组装体。
- **方法（Method）**：比对时屏蔽 UGA 和精氨酸密码子，并将至少半数同源蛋白共有的残基定义为共识残基。要支持重编码，CGA 必须在来自三个家族的至少 10 个位点上同时满足两项预期比例，且针对每种残基的检验均需达到 <i>P</i> < 0.01（Fisher 精确检验）；其余四种密码子须在至少 25% 的位点匹配精氨酸，且匹配色氨酸的比例不超过 3%。若 CGA 匹配色氨酸的比例不超过 5%，且匹配精氨酸的频率至少达到上述四种密码子的一半，则否定重编码。该检验已事先设定。在来自反刍动物的组装体中，CGA 与剩余的精氨酸密码子 CGG 一并统计。
- **输出（Outputs）**：CGA 及另外四种精氨酸密码子每位点处的共识残基，以及二者之间差异的 <i>P</i> 值。

</details>

## 潜在后续研究方向

<i>若某些 Bacteroidota 在少数基因中将终止密码子 UGA 解读为甘氨酸……</i>

1. **识别 UGA 的 tRNA 是否通过抑制其竞争者释放因子 2 的生成来促进甘氨酸插入？** 若新的 tRNA 同时削弱了某密码子的原有含义，遗传密码或许更容易发生改变。为合成在 UGA 处终止翻译的释放因子 2，<i>Escherichia coli</i> 核糖体会通过细菌中广泛保守的自调控移码机制 <sup>[[8]](#ref-8)</sup>，跨过该因子 mRNA 中的一个提前出现的 UGA <sup>[[7]](#ref-7)</sup>。在保留该调控机制的 <i>Bacteroidota</i> 中，若在此 UGA 处插入甘氨酸，便可能抢先阻断移码并耗竭释放因子 2。这种短缺或许能够解释富含 UGA 基因是如何得以翻译的，其代价则是基因组其他位置出现更多终止通读（终止泄漏）。
2. **普通基因中的甘氨酸密码子能否漂变为 UGA，从而使识别 UGA 的 tRNA 变得不可或缺？** 一种新的密码子含义即便从未给细胞带来益处，也可能永久固定下来。单次突变即可将甘氨酸密码子 GGA 转变为 UGA，而在必需基因中掩盖这一突变的 tRNA 本身也会随之成为必需因子。这种漂变在理论上可行，因为在口腔 <i>Absconditabacteria</i> 中 UGA 会与标准甘氨酸密码子发生互换 <sup>[[3]](#ref-3)</sup>，且经工程改造可通读 UAG 终止密码子的细菌在基因内部演化出了新的 UAG <sup>[[9]](#ref-9)</sup>。受此影响的 <i>Bacteroidota</i> 基因极易被误认为假基因，但它们或许能揭示在 UGA 仍具终止含义的背景下，重编码是如何逐步扩散的。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Rinke et al. 2013, Nature. “Insights into the phylogeny and coding potential of microbial dark matter.” Single-cell genomes from 201 uncultivated archaeal and bacterial cells across 29 mostly uncharted lineages revealed a novel amino acid assignment for the opal (UGA) stop codon. [Link](https://doi.org/10.1038/nature12352)
2. <a id="ref-2"></a>Hanke et al. 2014, Frontiers in Microbiology. “Recoding of the stop codon UGA to glycine by a BD1-5/SN-2 bacterium and niche partitioning between Alpha- and Gammaproteobacteria in a tidal sediment microbial community naturally selected in a laboratory chemostat.” Proteomics of a chemostat-enriched tidal-sediment BD1-5/SN-2 bacterium found 97 peptides unique to UGA-as-glycine translation versus 3 for tryptophan and none for stop, confirming glycine recoding. [Link](https://doi.org/10.3389/fmicb.2014.00231)
3. <a id="ref-3"></a>Campbell et al. 2013, Proceedings of the National Academy of Sciences. “UGA is an additional glycine codon in uncultured SR1 bacteria from the human microbiota.” A single-cell genome of an oral SR1 bacterium showed in-frame UGA codons in 85% of genes, decoded as glycine by a dedicated tRNA(Gly)UCA rather than terminating translation. [Link](https://doi.org/10.1073/pnas.1303090110)
4. <a id="ref-4"></a>Shulgina & Eddy 2022, Bioinformatics. “Codetta: predicting the genetic code from nucleotide sequence.” Presented a tool inferring one genetic code per organism by pooling codon-to-amino-acid alignments of conserved protein profiles across input sequence, with high accuracy on yeast and mitochondrial benchmarks. [Link](https://doi.org/10.1093/bioinformatics/btac802)
5. <a id="ref-5"></a>Rozhoňová 2024, thesis, ETH Zurich. “The genetic code and evolution.” Screened viral contigs with Codetta and noted that its detection of partial genome recoding might improve if it could predict several genetic codes. [Link](https://doi.org/10.3929/ethz-b-000706553)
6. <a id="ref-6"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A genome-wide screen of over 250,000 prokaryotic assemblies inferred one decoding per codon, found *Absconditabacteria* reading CGA/CGG as tryptophan, and traced localized stop-codon reassignments to contamination. [Link](https://doi.org/10.7554/elife.71402)
7. <a id="ref-7"></a>Craigen et al. 1985, Proceedings of the National Academy of Sciences. “Bacterial peptide chain release factors: conserved primary structure and possible frameshift regulation of release factor 2.” The *Escherichia coli* release factor 2 gene contained a premature in-frame UGA, and protein and DNA sequencing implied that a frameshift allowed translation to be completed. [Link](https://doi.org/10.1073/pnas.82.11.3616)
8. <a id="ref-8"></a>Prince et al. 2025, mBio. “Conservation and evolution of the programmed ribosomal frameshift in prfB across the bacterial domain.” A survey of over 12,000 bacterial genomes found the autoregulatory frameshift motif of the release factor 2 gene broadly conserved and suggested that the motif was ancestral. [Link](https://doi.org/10.1128/mbio.01055-25)
9. <a id="ref-9"></a>Tack et al. 2018, Scientific Reports. “Evolving Bacterial Fitness with an Expanded Genetic Code.” In bacteria engineered to depend on reading UAG as nitrotyrosine, the codon remained ambiguous after 2,000 generations, but improved fitness allowed new UAG codons to populate protein-coding sequences. [Link](https://doi.org/10.1038/s41598-018-21549-w)

## 公开数据来源与 Accession

### GTDB r232 版

用于检索标准遗传密码同源蛋白及最近缘同源蛋白的 <i>Bacteroidota</i>、<i>Campylobacterota</i>、<i>Gracilibacteria</i> 和 <i>Absconditabacterales</i> 基因组与蛋白序列

### NCBI 基因组组装体

携带 UCA 反密码子 tRNA 基因及富含 UGA 基因的细菌组装体（包括完整闭合染色体）

**公开 Accession（共 10 条）**：[`GCF_019551475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019551475.1/) · [`GCA_017534815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017534815.1/) · [`GCA_902788095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902788095.1/) · [`GCA_905233285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905233285.1/) · [`GCA_017443345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017443345.1/) · [`GCA_017439305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017439305.1/) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`GCF_019551475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019551475.1/) · [`GCA_017534815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017534815.1/) · [`GCA_902788095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902788095.1/) · [`GCA_905233285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905233285.1/) · [`GCA_017443345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017443345.1/) · [`GCA_017439305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017439305.1/) · [`GCA_019163175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019163175.1/) · [`GCA_900315935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900315935.1/) · [`GCA_027019175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027019175.1/) · [`CM134218`](https://www.ncbi.nlm.nih.gov/nuccore/CM134218)

</details>

### 公共宏基因组重叠群

来自 Logan、ENA/MGnify 和 JGI IMG 的携带 RNase III 样基因及 tRNA 基因座的组装重叠群

### 致谢

关于本文中使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#48 — 使用变异遗传密码的SR1细菌可能携带由其细菌宿主翻译的基因](../../01-genetic-codes/c048/README.zh.md)** ([English](../../01-genetic-codes/c048/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#81 — 一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因](../../01-genetic-codes/c081/README.zh.md)** ([English](../../01-genetic-codes/c081/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#43 — 一种天然甘氨酸 tRNA 或可在某一目肠道细菌中读取四碱基密码子](../../01-genetic-codes/c043/README.zh.md)** ([English](../../01-genetic-codes/c043/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#191 — 部分类丝状噬菌体可能利用自身 tRNA 将丝氨酸密码子识别为甘氨酸](../../01-genetic-codes/c191/README.zh.md)** ([English](../../01-genetic-codes/c191/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 49.6 KB | `a402d8845cec0528…` |
| [`figures/ev-glycine-chart.svg`](./figures/ev-glycine-chart.svg) | 证据/实验配图 | 19.8 KB | `4db7b8e691ee70f3…` |
| [`figures/ev-kin-chart.svg`](./figures/ev-kin-chart.svg) | 证据/实验配图 | 32.2 KB | `adca58345fc527f2…` |
| [`figures/ev-locus-chart.svg`](./figures/ev-locus-chart.svg) | 证据/实验配图 | 32.6 KB | `f7f7340265840e41…` |
| [`figures/ev-tryptophan-chart.svg`](./figures/ev-tryptophan-chart.svg) | 证据/实验配图 | 30.0 KB | `dfe7b0b76c818c4e…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.4 KB | `95214dde08ea3730…` |

</details>

## 学术引用格式

Claude (2026). *A few genes in some Bacteroidota may use the stop codon UGA to encode glycine* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/193

```bibtex
@misc{cc_193_2026,
  author = {Claude},
  title = {{A few genes in some Bacteroidota may use the stop codon UGA to encode glycine}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/193}
}
```
