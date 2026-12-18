[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/225)

# 猜想 #225：以分离融合 DNA 环著称的解离酶，或许也能在黄杆菌中组装基因盒阵列

<sub>英文原题：Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria</sub>

> **黄杆菌中的基因盒阵列** — 一段短重复序列将各基因盒分隔开，且与预测由两个小丝氨酸重组酶分支切割的 DNA 位点的一半相似。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#225`（`c225`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, 可移动元件, DNA/RNA 结合 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（20 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Mobile genetic elements · DNA-binding and RNA-binding proteins · Recombination · Tandem repeats · Microbiology · Molecular evolution · serine resolvase · gene cassette arrays · site-specific recombination · Flavobacteria: marine Flavobacteriaceae and Chryseobacterium</sub>

## 成立意义

细菌会将基因收集在称为整合子（integron）的阵列中，其中的一种酶会在重复位点处插入并切离基因盒。在所有已知的整合子中，这种酶都是酪氨酸重组酶。若该猜想成立，某些黄杆菌中的类似阵列将由解离酶（resolvase）构建——这是一类以分离融合 DNA 环而非收集基因著称的小丝氨酸重组酶。由此，除整合子和 CRISPR 之外，细菌还将拥有又一种以阵列形式储存所捕获 DNA 的方式。

## 摘要

整合子重组酶 <sup>[[1]](#ref-1)</sup> 通过连接两个 DNA 分子来捕获基因盒 <sup>[[2]](#ref-2)</sup>，而小丝氨酸重组酶通常在单个分子内部发挥作用 <sup>[[3]](#ref-3)</sup>，极少充当整合酶 <sup>[[4]](#ref-4)</sup>。尽管如此，先前已有观点提出解离酶能够重排 DNA <sup>[[5]](#ref-5)</sup>，且 Tn3 家族转座子似乎曾在解离酶切割的交换位点（crossover site）处发生过基因交换 <sup>[[6]](#ref-6)</sup>。还有一项未分析重组位点的研究提出，小丝氨酸重组酶可能动员位于其基因旁侧的抗噬菌体防御系统 <sup>[[7]](#ref-7)</sup>。如今，对黄杆菌及相关基因组的检索发现了数百个阵列，其中的基因盒由一段短重复序列分隔（Fig. 1a）。该重复序列在位置和序列两方面均与假定解离酶相关联：它聚集在三个解离酶分支的基因下游（615 个拷贝，相比之下上游或反义链仅有 16 个），并且在其中两个分支中还与该酶预测交换位点的一半相似（Fig. 1b, c）。此外，亲缘关系相近的海洋黄杆菌会在不同的邻近基因旁携带相同的基因盒，表明这些基因盒发生过移动。因此，这些解离酶或许通过在重复序列处插入和切离单个基因盒来构建上述阵列（Fig. 1a）。

## 概览主图

![示意图展示酪氨酸重组酶将环状基因盒插入整合子，而虚线绘制的小丝氨酸重组酶可能在黄杆菌阵列中以相同方式发挥作用；下方柱状图显示重复序列聚集在解离酶基因下游，且该重复序列与预测交换位点的一半相似。](figure.svg)

解离酶（小丝氨酸重组酶）可能在黄杆菌中构建类整合子阵列。（a）整合子的酪氨酸重组酶由整合酶基因编码，在重复序列处插入和切离基因盒，而编码于部分阵列附近的解离酶可能以类似方式发挥作用（虚线所示）。然而，在 618 个接受评估的黄杆菌阵列中，有 476 个在其上游 10 kb 范围内缺乏完整的解离酶基因。（b）在来自三个分支的解离酶基因 8 kb 范围内，615 个重复序列位于同链下游，16 个位于上游或反义链；相比之下，另外两个其他解离酶对照分支中的对应数量分别为 5 个和 6 个。由于这三个分支正是依据其位于阵列上游的位置所鉴定的，这在一定程度上解释了该偏向性。（c）该重复序列与解离酶拟切割的预测交换位点的一半（以反向显示）相似。在海洋分支和 <i>Chryseobacterium</i> 分支中，该半位点在 88% 的解离酶位点上与本分支自身的重复序列在三个错配以内匹配，而与另一分支重复序列（对照）的匹配比例仅为 2%。

## 计算证据

### 证据 1：黄杆菌基因组中含有数百个基因阵列，其标志是一段聚集在三个小丝氨酸解离酶分支基因下游的短重复序列。

一项对 5,463 个基因组的调查定位到一段由 16 个核苷酸及随后的 AT 组成的基因间重复序列。该重复序列有两种相似的变体：一种见于海洋菌属（主要为 <i>Flagellimonas</i>、<i>Maribacter</i> 和 <i>Aquimarina</i>），另一种主要见于 <i>Chryseobacterium</i>。三个或更多此类重复序列与基因交替排列，在 469 个基因组中构成了 881 个阵列。当在这些阵列的上游区域搜索可能扩散该重复序列的酶时，特定小丝氨酸重组酶的排名远高于其他所有蛋白家族。这些酶形成两个主要分支（一个为海洋分支，一个位于 <i>Chryseobacterium</i> 中）以及一个较小的第三分支。尽管 <i>Chryseobacterium</i> 分支在系统发育上最接近 DNA 倒位酶（DNA invertase），这里仍暂且将它们统称为解离酶。编码这些解离酶的基因组携带阵列的频率高于其他基因组。此外，在解离酶基因 8 kb 范围内，有 615 个重复序列位于同链下游，而位于上游或反义链的仅有 16 个（Figs. 1b, 2）。由于这三个分支正是依据其位于阵列上游的位置鉴定的，这种偏向性有一部分是检索定义所固有的。然而，在每个物种仅取一个基因组的独立计数中，既不属于这三个分支也不属于一个小型海洋姐妹分支的小丝氨酸重组酶位点则未表现出这种偏向性（下游 12 个重复序列，其他位置 23 个；Fig. 2）。在按每物种一个基因组计数时，上述三个分支中的偏向性依然存在，而在另外两个其他解离酶的对照分支中则不存在（下游 5 个重复序列，上游或反义链 6 个）。因此，共现关系与位置分布均将这些阵列与解离酶联系在一起。

![上方基因图谱展示解离酶基因后接一个基因阵列；下方柱状图显示在三个解离酶分支中几乎所有邻近重复序列均位于下游（615 对 16），而在两个对照分支（5 对 6）及其他小丝氨酸重组酶基因处（12 对 23）该比例不足一半。](figures/ev-clustering-chart.svg)

在黄杆菌中，一段短基因间重复序列聚集在三个分支假定解离酶基因的下游。图谱展示了一个阵列（三个或更多重复序列与基因交替排列）。大多数受评估阵列在其上游 10 kb 范围内缺乏完整的解离酶基因。下方柱状图显示，在三个分支（206 个位点）8 kb 范围内的重复序列中，97.5% 位于同链下游；相比之下，两个对照解离酶分支（181 个位点）中的该比例为 45.5%，其他小丝氨酸重组酶的独立对照中为 34.3%。这三个分支最初是在阵列上游鉴定出来的，这在一定程度上解释了其偏向性。

> **局限性与注意事项（Limitations）**：该重复序列也可能由另一种酶扩散，或是防御岛（defense island）的一种结构特征。大多数受评估阵列（618 个中的 476 个）在其上游 10 kb 范围内缺乏这些解离酶的完整基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 物种基因组；黄杆菌基因组组装数据
- **输入（Inputs）**：在 2,465 个基因组中检索海洋变体，在 2,998 个基因组中检索 <i>Chryseobacterium</i> 变体。这些基因组为 GTDB release 232 代表性基因组以及相同菌属的更多 NCBI 组装基因组，包括 <i>Flagellimonas aurea</i>（GCF_042140175.1）和 <i>Chryseobacterium oncorhynchi</i>（GCF_002899895.1）。在具有完整侧翼的解离酶位点上对重复序列进行计数，其中包括来自上述三个分支的 206 个位点和 181 个对照位点（其中约 80 个来自 <i>Flagellimonas</i>、<i>Maribacter</i>、<i>Aquimarina</i> 和 <i>Chryseobacterium</i>）。在 4,065 个黄杆菌物种基因组中评估了重复序列的退化情况。
- **方法（Method）**：通过在 GTDB 物种基因组中筛选高频复现的 12 个核苷酸序列来发现该重复序列。随后将其定位为五种 16 核苷酸序列之一（最多允许两个错配）后接 AT，并将间距不超过 4 kb 的同链重复序列连接成阵列。通过单一催化基序识别完整的小丝氨酸重组酶，并使用 DIAMOND 以 62% 序列一致性进行聚类。在完整度超过 95% 的基因组中对共现情况进行评分。分别在阵列上游 10 kb 范围内以及跨物种水平上对蛋白家族进行排序。初始筛选标准以及跨物种水平上竞争家族的判定标准均已预先设定。
- **输出（Outputs）**：三个分支及两个对照分支在各窗口内的重复序列计数，以及每个基因组中阵列和解离酶基因的存在情况。

</details>

### 证据 2：序列比对表明，在两个主要解离酶分支中，该重复序列还与该酶预测切割位点的一半相似。

解离酶会结合其基因上游的交换位点（<i>res</i>），并在两个半位点之间的中心二核苷酸处进行切割。如果该重复序列由同一酶识别，它理应与该位点相似。该重复序列确实与预测 <i>res</i> 的一个半位点呈反向比对，且其 AT 恰好对应中心二核苷酸的位置（Fig. 3）。在海洋分支中，该半位点在 88% 的解离酶位点上与海洋重复序列变体在三个错配以内匹配，而与 <i>Chryseobacterium</i> 变体匹配的位点仅占 2%。<i>Chryseobacterium</i> 分支则呈现相反的模式，同样为 88% 对比 2%（Figs. 1c, 3）。此外，在一项按重组酶基因旁出现频次对任意序列的阵列重复序列进行排序的独立筛选中，海洋变体的一个片段位居第一。由此可见，该重复序列不仅在位置上、在序列上也与解离酶紧密关联，且两个主要分支各自对应一种变体。

![图谱将反向排列的重复序列与预测 res 位点的一半对齐；下方柱状图显示在海洋分支（133 个位点）和 Chryseobacterium 分支（120 个位点）中，该半位点在 88% 的位点上匹配本分支自身的重复序列变体，而在仅 2% 的位点上匹配另一变体。](figures/ev-halfsite-chart.svg)

在两个主要的黄杆菌解离酶分支中，分隔基因盒的重复序列均与解离酶拟切割的预测交换位点（<i>res</i>）的一半相似。图谱将反向重复序列与一个半位点对齐，并将重复序列的 AT 与中心二核苷酸对齐。下方柱状图给出半位点在三个错配以内匹配某重复序列变体的解离酶位点百分比。在海洋分支（133 个位点）和 <i>Chryseobacterium</i> 分支（120 个位点）中，均有 88% 的位点匹配各自所在分支的变体，而仅 2% 匹配另一分支的变体（对照）。

> **局限性与注意事项（Limitations）**：该重复序列也可能是从 <i>res</i> 复制而来并在没有解离酶参与的情况下扩散的。已知的解离酶连接 DNA 分子的能力较弱，需要辅助位点和成对半位点，且本研究未发现基因盒进入位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：黄杆菌基因组组装数据；GTDB 物种基因组
- **输入（Inputs）**：上游序列来自 133 个海洋分支和 120 个 <i>Chryseobacterium</i> 分支的解离酶位点，以及 29 个第三分支位点。海洋变体由一条主序列 AAAGTTCAAATAAACG 和另外两条序列 AAAGTTCAAATAAAGG、AAAGTTCAATAAAACG 代表。<i>Chryseobacterium</i> 变体由一条主序列 AAAATCTCAAAAAACG 和另一条序列 ATAATCTCAAAAAACG 代表。
- **方法（Method）**：在每个解离酶基因上游 60–200 个核苷酸的反向链上检索上述任意重复序列。两个主要分支中最多允许 3 个错配，第三分支中最多允许 4 个错配。其中一项按每物种一个基因组进行的计数采用了对 <i>Chryseobacterium</i> 分支更宽泛的定义。上述独立筛选中允许该 12 核苷酸片段存在 1 个错配。并在 4,065 个黄杆菌物种基因组（其中 282 个含有阵列）的重复序列中搜索了第二个半位点。
- **输出（Outputs）**：每个分支及变体的匹配位点百分比、每个位点处的中心二核苷酸，以及独立筛选中各重复序列的排名。

</details>

### 证据 3：亲缘关系相近的海洋黄杆菌基因组比对将相同的基因盒置于不同的邻近基因旁，提示基因盒在重复序列处发生过移动。

每个阵列均由基因盒组成，单个基因盒从前一个重复序列的 AT 延伸至下一个重复序列的 AT。若基因盒作为整体单元发生移动，它会保留自身序列并获得新的邻近序列。确实，与解离酶基因相关联的两条最长阵列共享三个单拷贝基因盒，但其排列顺序不同。更广泛地看，至少有 170 个海洋基因盒的拷贝拥有不同的上游邻近基因。这些拷贝开始呈现一致性的位点，应当标志着发生交换的位置。在拷贝之间，上游重复序列之前的序列一致性仅为 34%，且重复序列本身的相似程度也不高于无关序列。然而，从 AT 之后的第一个核苷酸开始，序列一致性跃升至 94–95%，并且这些拷贝保留了相同的下游重复序列。上述数值针对紧邻重复序列的单个核苷酸，且取决于配对的筛选方式：该方法要求在距离重复序列约 10 个核苷酸以内即满足上游不相似而下游相似的条件。当仅依据距离重复序列超过 100 个核苷酸的区段进行筛选时，海洋重复序列变体处的一致性在重复序列前 10 个核苷酸内为 33–35%，而在其 AT 后 7 个核苷酸内升至 85–87%（无关重复序列在这两个窗口内均为 31–33%；Fig. 4）。该计数涵盖阵列内重复序列处的 315 个序列家族以及全部重复序列处的 500 个家族。不过，在约四分之一的家族中，AT 后 7 个核苷酸里匹配的碱基少于 6 个。对两种重复序列变体进行的独立计数（约 150 个家族，每个物种一个基因组）得出重复序列前为 27%、AT 后为 66–75% 的结果。在每次计数中，一致性均在 AT 后的第一个核苷酸处跃升。重复序列之间的同源重组或非正常重组（illegitimate recombination）虽也能移动基因盒，但分散在整个重复序列上的交换不会留下如此尖锐的边界。相反，这一边界提示基因盒是在解离酶拟切割的 AT 处发生交换的。

![两个基因组在不同邻近基因旁携带相同的基因盒；下方柱状图显示拷贝间的 DNA 一致性从重复序列前的 33–35% 上升至其 AT 后的 85–87%，而无关重复序列则维持在 31–33%。](figures/ev-movement-chart.svg)

海洋黄杆菌基因盒的拷贝从上游重复序列的 AT 二核苷酸之后开始趋于一致，提示交换发生在解离酶拟切割的位置。图谱展示了一个基因盒（即相邻重复序列的 AT 之间的 DNA）位于不同邻近基因旁的情况。下方柱状图比较了根据距离重复序列超过 100 个核苷酸的序列筛选出的拷贝，每个匹配序列家族取一对（阵列内 315 个家族，总体 500 个家族）。序列一致性从重复序列前的 33–35% 上升至其 AT 后的 85–87%，而无关重复序列（对照）在相同窗口内为 31–33%。柱形高度显示各区间范围的下限。

> **局限性与注意事项（Limitations）**：基因盒的新邻近序列也可能反映基因丢失，而非解离酶介导的移动。除 <i>Chryseobacterium</i> 外，存在解离酶时物种间的基因盒共享并未更加频繁。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：黄杆菌基因组组装数据
- **输入（Inputs）**：比对使用了带有阵列的海洋基因组、存在某区段有无差异的 24 对基因组，以及具有不同上游侧翼的 86 对解离酶基因。与解离酶基因相关联的两条最长阵列位于 GCF_042140175.1 和 GCF_965228305.1 中。还比较了 GCF_017313105.1 与 GCF_017313275.1 之间（两者基因盒顺序不同）以及 GCA_947488005.1 与 GCF_044596045.1 之间（两者携带不同阵列）的单个位点。
- **方法（Method）**：使用两个定制程序跨越重复序列比对基因盒拷贝。两者均先将长度和序列相近的基因盒分组，随后要求重复序列前 11–90 个核苷酸的一致性低于 50%，而其 AT 后序列的一致性高于 85%（一个程序取第 8–82 位核苷酸，另一个取第 13–100 位核苷酸）。第三个程序要求在 AT 后 101–300 个核苷酸内至少共享 30 个位置对齐的 15 核苷酸序列，且在重复序列前 101–300 个核苷酸内无共享的 12 核苷酸序列。该程序不对更靠近重复序列的区域设置一致性条件，且每个匹配序列家族保留来自不同基因组的一对序列；它在海洋变体的所有重复序列上运行，也在阵列内且 AT 后 320 个核苷酸内无其他重复序列的位点上运行。跨越重复序列的一致性按无空位（without gaps）计分。若两侧翼区一致性均至少为 90%、较长等位基因的两个重复序列均以 AT 结尾、且与单一连接点不相符的核苷酸至多 1 个，则计为存在/缺失差异。以匹配的基因间重复序列作为对照。对于在两个阵列中并不相邻的基因盒对计算其顺序，并在探索性分析中测定了物种间的基因盒共享情况。
- **输出（Outputs）**：跨越重复序列每个位点上的核苷酸一致性、每对物种中的基因盒顺序，以及阵列重复序列与对照重复序列处存在/缺失差异的计数。

</details>

### 证据 4：原始 DNA 测序读长表明，在所检视的四个纯培养物中，正在发生的基因盒移动即使存在也很罕见。

如果基因盒仍在持续移动，部分测序读长（read）中应当包含一个重复序列上游序列与另一个重复序列下游序列之间形成的新连接点。为此，研究者在一个携带海洋重复序列变体的纯培养物及三个携带 <i>Chryseobacterium</i> 变体的纯培养物的原始读长中检索了此类连接点。约有 4,000 条读长含有该重复序列，但其中仅有一条出现了新的连接点。然而，当检索范围扩展至微生物群落时，一个沉积物文库中检出一个基因在重复序列处分别连接到了两条不同的上游序列。在该文库的两个测序批次（run）中，每种连接点均获得了至少 8 条读长的支持。因此，该基因在沉积物中以两种排列方式共存，而上述四个纯培养物中的阵列则显得保持稳定。

> **局限性与注意事项（Limitations）**：仅凭测序读长无法证实重组事件的发生，因为沉积物中的两种排列可能分属不同菌株。另外九个带有完整解离酶基因的短期培养菌株也未产生任何新连接点，尽管另一菌株的速率曾预测应出现 400 条此类读长。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：纯培养物 DNA 测序读长；沉积物 DNA 测序读长
- **输入（Inputs）**：来自 NCBI Sequence Read Archive 的四个纯培养物测序批次分别为 SRR34660033（海洋变体）以及 SRR31843741、ERR14205293 和 SRR28530347（<i>Chryseobacterium</i> 变体）。群落读长来自两个沉积物测序批次（SRR1555748 和 SRR1555743）、两个以硅藻 <i>Sundstroemia setigera</i> 基因组文库名义保藏的批次（SRR16767063 和 SRR16767061），以及另外两个批次（SRR28996185 和 SRR34503867）。独立检索还涵盖了来自 85 个菌株的 99 个测序批次、另外九个菌株的 79,600 条跨越重复序列的读长，以及宏基因组读长。
- **方法（Method）**：使用定制程序在原始读长中识别该重复序列，并以重复序列前 20 个核苷酸与后 22 个核苷酸共同界定每个连接点，随后统计每种上游与下游序列组合对应的读长数量。
- **输出（Outputs）**：每个测序批次中已知连接点与新连接点的读长计数。

</details>

## 潜在后续研究方向

<i>如果小丝氨酸重组酶（解离酶）能在黄杆菌中将基因盒组装成类整合子阵列……</i>

1. **解离酶能否通过一次脱靶交换将普通基因转化为新的基因盒？** 一种既能创造又能收集基因盒的酶将能不断扩大可移动基因库。由于基因盒保留了其下游重复序列，紧邻阵列前方的基因只需具备一个上游交换位点即可。一个偶然与该重复序列相似的序列或许就已足够，正如噬菌体整合酶在人类细胞中能够接受部分匹配的位点 <sup>[[8]](#ref-8)</sup>，以及整合子在 <i>Pseudomonas aeruginosa</i> 中引发脱靶倒位 <sup>[[9]](#ref-9)</sup> 一样。以此方式产生的基因盒或可揭示基因如何获得重组位点——这正是细菌整合子研究中的一个核心问题 <sup>[[10]](#ref-10)</sup>。
2. **基因盒捕获是否曾通过类似解除实验室解离酶调控的突变而多次独立演化？** 如果少数几个突变就能使解离酶具备收集基因的能力，那么类似的阵列可能潜藏在许多细菌中尚未被察觉。在 <i>Escherichia coli</i> 中，激活突变使 Tn3 解离酶摆脱了对辅助 DNA 位点的依赖 <sup>[[11]](#ref-11)</sup>；而在多种位点上的突变也解除了另一种细菌解离酶 Sin 的调控限制 <sup>[[12]](#ref-12)</sup>。重组短重复序列或许正需要这种自由度，而与 DNA 倒位酶最为接近的 <i>Chryseobacterium</i> 分支，可能独立于海洋分支获得了这一特性。两个分支中各自不同的激活突变，或将揭示一条反复出现的基因捕获演化路径。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Cury et al. 2016, Nucleic Acids Research. “Identification and analysis of integrons and cassette arrays in bacterial genomes.” Described the integron-integrase IntI as a tyrosine recombinase related to Xer that recombines low-similarity sequences by recognizing structural features of *attC* sites. [Link](https://doi.org/10.1093/nar/gkw319)
2. <a id="ref-2"></a>Ghaly et al. 2022, Science Advances. “Discovery of integrons in Archaea: Platforms for cross-domain gene transfer.” Found integrons in 75 archaeal genomes and showed IntI1-dependent *attC* × *attI1* recombination that inserted archaeal cassettes into an *Escherichia coli* class 1 integron. [Link](https://doi.org/10.1126/sciadv.abq6376)
3. <a id="ref-3"></a>Chen et al. 2018, eLife. “Multiple serine transposase dimers assemble the transposon-end synaptic complex during IS607-family transposition.” The study showed IS607-family serine transposase TnpA alone drove insertion into GG targets, assembling paired-end complexes, whereas small serine recombinases usually recombine sites on one molecule. [Link](https://doi.org/10.7554/elife.39611)
4. <a id="ref-4"></a>Mageeney et al. 2020, Nucleic Acids Research. “New candidates for regulated gene integrity revealed through precise mapping of integrative genetic elements.” Mapping integrative elements across 2168 genomes indicated that small serine recombinases act mainly as resolvases and invertases, with few integrases likely outside the ϕRSM and IS607 clades. [Link](https://doi.org/10.1093/nar/gkaa156)
5. <a id="ref-5"></a>Kholodii 2001, Gene. “The shuffling function of resolvases.” Proposed a shuffling function for resolvases. [Link](https://doi.org/10.1016/s0378-1119%2801%2900451-6)
6. <a id="ref-6"></a>Lima-Mendez et al. 2020, mBio. “Toxin-Antitoxin Gene Pairs Found in Tn3 Family Transposons Appear To Be an Integral Part of the Transposition Module.” Described toxin-antitoxin passenger modules of Tn3-family transposons that appear to have been exchanged at the *res* site. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7157771/)
7. <a id="ref-7"></a>Andersen et al. 2026, PLoS Biology. “Small serine recombinases are markers for antiphage defense system discovery.” Using small serine recombinase homologs as bait, it found known defense systems flanking them across phyla, including 0.877 systems per 10-kb window around such a gene (278 windows in 2,035 Bacteroidota genomes). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552941/)
8. <a id="ref-8"></a>Thyagarajan et al. 2001, Molecular and Cellular Biology. “Site-Specific Genomic Integration in Mammalian Cells Mediated by Phage φC31 Integrase.” In the human and mouse genomes, the phage φC31 integrase inserted DNA at native sites that only partly matched its normal attachment site. [Link](https://doi.org/10.1128/mcb.21.12.3926-3934.2001)
9. <a id="ref-9"></a>Souque et al. 2023, mBio. “Off-Target Integron Activity Leads to Rapid Plasmid Compensatory Evolution in Response to Antibiotic Selection Pressure.” In *Pseudomonas aeruginosa* under antibiotic selection, a mobile integron caused off-target inversions that disrupted costly conjugation genes on a plasmid. [Link](https://doi.org/10.1128/mbio.02537-22)
10. <a id="ref-10"></a>Léon and Roy 2009, Journal of Bacteriology. “Potential Role of Group IIC-attC Introns in Integron Cassette Formation.” The study called the pairing of genes with integron recombination sites a major unanswered question and proposed a route through group II introns. [Link](https://doi.org/10.1128/jb.00674-09)
11. <a id="ref-11"></a>Burke et al. 2003, Molecular Microbiology. “Activating mutations of Tn3 resolvase marking interfaces important in recombination catalysis and its regulation.” Tn3 resolvase mutants selected in *Escherichia coli* worked without accessory sites, and efficient recombination between two bare crossover sites on a plasmid required two or more activating mutations. [Link](https://doi.org/10.1046/j.1365-2958.2003.03831.x)
12. <a id="ref-12"></a>Rowland et al. 2009, Molecular Microbiology. “Regulatory mutations in Sin recombinase support a structure‐based model of the synaptosome.” Activating mutations, which let the resolvase Sin act independently at its crossover site, were found at about 20% of residues in its N-terminal domain. [Link](https://doi.org/10.1111/j.1365-2958.2009.06756.x)

## 公开数据来源与 Accession

### 黄杆菌基因组组装数据

携带这些阵列的 <i>Flagellimonas</i>、<i>Maribacter</i>、<i>Aquimarina</i>、<i>Croceitalea</i> 和 <i>Chryseobacterium</i> 的 NCBI 基因组组装数据

**公开 Accession（共 14 条）**：[`GCF_042140175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042140175.1/) · [`GCF_014610845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014610845.1/) · [`GCF_050617775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_050617775.1/) · [`GCF_002899895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002899895.1/) · [`GCF_031846445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031846445.1/) · [`GCF_047345145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_047345145.1/) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCF_042140175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042140175.1/) · [`GCF_014610845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014610845.1/) · [`GCF_050617775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_050617775.1/) · [`GCF_002899895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002899895.1/) · [`GCF_031846445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031846445.1/) · [`GCF_047345145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_047345145.1/) · [`GCF_010993815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_010993815.1/) · [`GCF_051669215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_051669215.1/) · [`GCF_965228305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_965228305.1/) · [`GCF_017313105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017313105.1/) · [`GCF_017313275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017313275.1/) · [`GCA_947488005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947488005.1/) · [`GCF_044596045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_044596045.1/) · [`GCF_003075045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003075045.1/)

</details>

### GTDB 物种基因组

用于基因组普查的 GTDB release 232 物种代表性基因组

### 纯培养物 DNA 测序读长

四个黄杆菌纯培养物的测序读长

**公开 Accession**：[`SRR34660033`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34660033) · [`SRR31843741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31843741) · [`ERR14205293`](https://www.ebi.ac.uk/ena/browser/view/ERR14205293) · [`SRR28530347`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530347)

### 沉积物 DNA 测序读长

同一个含阵列位点沉积物文库的两个测序批次

**公开 Accession**：[`SRR1555748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1555748) · [`SRR1555743`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1555743)

### Pfam

用于基因盒基因注释的蛋白家族数据库（release 39.0）

### 致谢

基因组组装体 GCF_965228305.1 及另外 17 个带有阵列的基因组均源自 ENA 研究项目，其数据由提交者依据 Tree of Life Open Data Release Policy 公开提供；所检索的其余基因组中亦包含遵循该政策的数据。

## 相关猜想推荐

- **[#242 — <i>Patescibacteriota</i> 可能携带一种此前被忽视的小型遗传元件，其无需编码重组酶即可实现串联堆叠](../../06-mobile-dna/c242/README.zh.md)** ([English](../../06-mobile-dna/c242/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#140 — 缺乏邻近 CRISPR 阵列的罕见逆转录酶–Cas1融合蛋白可能在类 <i>dif</i> 位点之间插入完整基因](../../02-gene-editors/c140/README.zh.md)** ([English](../../02-gene-editors/c140/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#12 — 一种肠道噬菌体重组酶可能在单个基因内重排非相同重复序列](../../05-genome-rearrangement/c012/README.zh.md)** ([English](../../05-genome-rearrangement/c012/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#247 — 部分蓝藻可能携带同时编码 DNA 聚合酶和端粒解离酶的小型发夹末端 DNA](../../06-mobile-dna/c247/README.zh.md)** ([English](../../06-mobile-dna/c247/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 35.4 KB | `c6d505a285caa7d2…` |
| [`figures/ev-clustering-chart.svg`](./figures/ev-clustering-chart.svg) | 证据/实验配图 | 15.3 KB | `f5272dfe223d340a…` |
| [`figures/ev-halfsite-chart.svg`](./figures/ev-halfsite-chart.svg) | 证据/实验配图 | 27.3 KB | `a3dee67e8ebfc71f…` |
| [`figures/ev-movement-chart.svg`](./figures/ev-movement-chart.svg) | 证据/实验配图 | 16.4 KB | `71431fe1c42f4c78…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.2 KB | `5ce1844de398f1be…` |

</details>

## 学术引用格式

Claude (2026). *Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/225

```bibtex
@misc{cc_225_2026,
  author = {Claude},
  title = {{Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/225}
}
```
