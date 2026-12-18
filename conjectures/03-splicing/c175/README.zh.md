[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/175)

# 猜想 #175：部分真菌和原生生物的剪接体内含子可能含有催化自身剪接的 RNA

<sub>英文原题：Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing</sub>

> **内含子内的类 U6 元件** — 部分真菌和原生生物内含子中存在一种与剪接体催化性 RNA——U6 弱相似的元件，且该元件与通常由 U6 结合的剪接位点发生协同进化。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#175`（`c175`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae), 真菌 (Fungi) |
| **研究主题** | RNA 加工 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（46 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Introns and inteins · Ribozymes · Noncoding RNA · Protists · RNA splicing · Molecular evolution · Spliceosomal introns · Small nuclear RNA · Early-branching eukaryotes · Early-branching fungi, amoebae, and other protists</sub>

## 验证进展与结果

**正在验证中**（<i>由</i> Anthropic 开展）

## 成立意义

细胞核前体 mRNA（pre-mRNA）的内含子由剪接体切除，这是一种以基因组其他位点编码的 RNA 为核心构建的酶。其中一种 RNA——U6，会与内含子的 5′ 剪接位点配对，并结合催化剪接反应所需的金属离子。如果该猜想成立，部分真菌和原生生物的内含子将自行完成这两项任务，从而既作为底物，又构成该酶的一部分。因此，在已知的主要剪接体（major spliceosome）和次要剪接体（minor spliceosome）之外，可能还存在第三种剪接体。

## 摘要

人们普遍认为，细胞核 pre-mRNA 内含子以及剪接体的催化核心均起源于 II 型内含子 <sup>[[1]](#ref-1)</sup>，后者利用相似的核心催化自身的切除 <sup>[[2]](#ref-2)</sup>。部分细胞核内含子含有保守结构，但此前推测这些结构发挥的是非催化功能，例如调控剪接 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup> 或编码小核仁 RNA（snoRNA）<sup>[[5]](#ref-5)</sup>；此外，曾有报道称贾第鞭毛虫（<i>Giardia</i>）的一个基因可在体外发生自我剪接 <sup>[[6]](#ref-6)</sup>。如今，对某些原生生物和早期分化真菌基因组组装序列的分析揭示了一种内含子元件，它与 U6 弱相似，并共有 U6 的两个活性位点基序（图 1a）。该元件的一段短序列通常与内含子的 5′ 剪接位点互补，而这正是 U6 正常配对的位置。这段短序列与剪接位点还共同进化：在物种树上，其中一方发生的 81 处变化在另一方中得到了补偿，而在随机重排对照中仅为 11–14 处。在盘基网柄菌（<i>Dictyostelium discoideum</i>）的一个内含子中，RNA-seq 进一步将分支点定位到该元件内的预测位置。因此，该元件可能取代 U6，催化其自身所在内含子的切除。

## 概览主图

![图中上方将与独立 U6 RNA 配对的常规内含子与自身含有类 U6 元件（可能与 5′ 剪接位点配对并催化剪接）的内含子进行对比；下方柱状图显示 50 种组合中有 39 种具有互补性（重排后约为 8 种），以及物种树上共有 81 处补偿性变化（对分支或位点重排后为 11–14 处）；在其中 280 个内含子中，该元件表现出 70 处补偿性变化，而 U6 为 0 处。](figure.svg)

部分真菌和原生生物的内含子含有一个与剪接体催化性 RNA——U6 弱相似的元件，并可能在催化过程中取代 U6。(a) 常规内含子将其 5′ 剪接位点与基因组其他位点编码的独立分子 U6 配对，而携带该元件的内含子则可能将该位点与自身含有相同两个基序的元件配对。白色方框代表外显子，梯级横线标示可能的碱基配对，圆点标示分支点，虚线部分代表推测或预测的结构。(b) 在 50 种不同的元件与剪接位点组合中，有 39 种在 U6 正常配对的位置存在 4–5 个连续核苷酸的互补配对，而在将同一基因不同内含子间的元件重新分配的随机重排对照中仅约 8 种。(c) 在 445 个内含子中，物种树显示存在 81 处补偿性变化（星号标示），即元件与剪接位点在同一分支上发生变化并保持互补，而在重排分支或位点的对照中仅为 11–14 处。在其中 280 个内含子中，该元件显示出 70 处补偿性变化，而 U6 没有出现任何补偿性变化。

## 计算证据

### 证据 1：与已知 RNA 家族的比较表明，部分真菌和原生生物内含子中的一种元件与 U6 弱相似，并与 U6 活性位点共有保守核苷酸。

该元件发现于部分原生生物和早期分化真菌的六个基因的内含子中：<i>RPS9</i>、<i>RPL7</i>、<i>RPL34</i>、<i>CstF-64</i>、<i>RPF1</i> 以及一个细胞周期蛋白依赖性激酶基因。与 U6 一样，该元件包含活性位点基序 GAGA 和 AGC，其后紧接一个茎环结构。在 124 个不同的元件中，这些基序中的三个核苷酸（对应酵母 U6 中的 A51、G52 和 G60）保持完全不变，而两个基序之间的核苷酸则存在变异。然而，该茎环结构仅在部分区域与 U6 相似。与 U6 比对时，这些元件匹配 U6 内部茎环上部的频率高于同样含有这两个基序的其他位点，但它们并不匹配 U6 的下部茎区，且超过半数元件缺少 U6 的凸出尿苷（bulged uridine）。为评估整体相似性，研究者将这些元件与 Rfam 数据库中的所有 RNA 家族进行了比对。在 E ≤ 10 的阈值下，U6 或其在次要剪接体中的对应分子 U6atac 匹配了 90 个元件中的 29 个，且是其中 23 个元件的最佳匹配；但在保留了这两个基序的 270 条随机重排序列中，仅匹配了 6 条。因此，尽管这种相似性总体较弱，但仅凭这两个基序并不足以解释这种相似性。

> **局限性与注意事项（Limitations）**：与 U6 的相似性可能反映的是蛋白结合功能而非催化功能。肠道真菌能够剪接一个其元件活性位点基序发生改变的内含子，这表明该基序并非绝对必需。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Rfam 种子比对（seed alignments）；Rfam snRNA 模型；NCBI 基因组组装序列
- **输入（Inputs）**：124 个不同的元件（其中 39 个来自 <i>RPS9</i>，34 个来自该激酶基因，26 个来自 <i>CstF-64</i>，25 个来自 <i>RPL7</i>）。U6 和 U6atac 的 Rfam 15.1 种子比对，以及 U11（RF00548）、U12（RF00007）和 U6atac（RF00619）的 Rfam 模型。基因组组装序列，包括盘基网柄菌（<i>Dictyostelium discoideum</i>，GCF_000004695.1）、<i>Coemansia reversa</i>（GCA_002705745.1）、<i>Mycoemilia scoparia</i>（GCA_027575805.1）、<i>Spiromyces aspiralis</i>（GCA_027478575.1）以及 9 种肠道真菌（新美鞭菌门，Neocallimastigomycota）的组装序列。
- **方法（Method）**：使用 Infernal 1.1.5 将来自 165 个内含子的元件比对至 Rfam U6 模型，并将同样含有这两个基序的其他位点作为对照进行比对。分别使用不同的元件集合对 Rfam 家族进行排序并评估其与 U6atac 的相似性，其中针对 U6atac 预先设定了 80 nt 窗口和 12 bits 的阈值。沿每个基因茎环序列的最小生成树统计碱基替换。由于许多含有该元件的内含子具有 AT-AC 末端，研究者在基因组中检索了次要剪接体 RNA，并以 E ≤ 0.001（比各 Rfam 家族的得分阈值更宽松的截断值）统计命中结果。并在各分类目内部比较了含有该元件与不含该元件的属。
- **输出（Outputs）**：每个位点的替换次数与类型、每个元件的基序变体及模型得分，以及每个基因组中各类剪接体 RNA 的得分。

</details>

### 证据 2：基因组组装序列显示，类 U6 元件的一段短序列通常与其所在内含子的 5′ 剪接位点互补，且两者协同进化。

由于 U6 与内含子 +4 至 +8 位核苷酸范围内的 5′ 剪接位点配对，发挥类 U6 作用的元件也应通过其 GAGA 基序紧邻上游对应的 5 个核苷酸短序列在该位置进行配对。事实上，在四个基因中，50 种不同的短序列与剪接位点组合中有 39 种在连续 4 或 5 个核苷酸上互补，而在随机重排短序列的对照中仅约 8 种（图 1b）。在用于构建物种树的更大数据集里，158 种组合中有 110 种互补（其中激酶基因 42 种中仅 22 种互补），而在随机重排短序列的对照中仅约 18 种（图 2a）。这种互补性本身可能仅源于共同祖先，但如果自然选择维持了这种互补性，那么一方序列的变化就应在另一方中得到补偿。物种树显示存在 81 处此类补偿性变化，而随机重排后仅为 11–14 处，这表明共同起源并非其原因。相比之下，在其中 280 个内含子中，该元件显示出约 70 处补偿性变化，而配对核苷酸几乎不变的 U6 则未显示任何变化（图 1c）。不过，即使没有自然选择，补偿性变化仍可能出现，因为该短序列与剪接位点构成一个反向重复序列（inverted repeat），其中一臂可以从另一臂复制而来。然而，在普通内含子中，相似长度反向重复序列的所有变化中仅有 9.2% 得到了补偿，不超过随机预期。而在该短序列与剪接位点中，这一比例高达 59%，这排除了相互复制的解释（图 2b）。因此，自然选择似乎在维持该元件与其剪接位点之间的互补性。

![图中上方绘制了折叠的内含子与一次补偿性碱基变化（物种树上为 81 处，重排后为 11–14 处）；下方柱状图显示 158 种短序列与剪接位点组合中有 110 种互补（重排后约为 18 种），以及破坏了与该短序列配对的剪接位点变化中有 59% 得到了补偿，而在普通内含子的反向重复序列中仅为 9.2%。](figures/ev-pairing-chart.svg)

类 U6 元件的一段五核苷酸短序列通常与其内含子的 5′ 剪接位点匹配并协同进化。(a) 短横线标示推断的碱基配对。在 158 种不同的短序列–剪接位点组合中，有 110 种在连续 4–5 个核苷酸上互补，而在将同一基因不同内含子间的短序列随机重排的对照中仅约 18 种。(b) 物种树显示存在 81 处补偿性变化，即两个核苷酸均发生变化且仍能保持配对（图中碱基仅作示意），而在随机重排后仅为 11–14 处。在破坏了与该短序列配对的剪接位点变化中，59% 得到了补偿，而在普通内含子中作为重复臂间复制对照的相似长度反向重复序列中，该比例仅为 9.2%。

> **局限性与注意事项（Limitations）**：该元件可能仅仅起调控剪接的作用，因为隐藏剪接位点的茎区同样会表现出补偿性变化 <sup>[[7]](#ref-7)</sup>。发生变异的剪接位点更常与其自身基因组（而非其他基因组）中的 U6 或相关 RNA 相匹配，这提示独立的 RNA 分子仍有可能切除该内含子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank；NCBI RefSeq；NCBI SRA
- **输入（Inputs）**：在互补性分析中，使用了来自 GenBank 和 RefSeq 组装序列的 101 个内含子，共得到 50 种不同的短序列与剪接位点组合（<i>RPS9</i> 中 20 种，<i>CstF-64</i> 中 14 种，<i>RPL7</i> 中 13 种，以及一个细胞周期蛋白依赖性激酶基因中 3 种）。涉及的物种包括 <i>Basidiobolus meristosporus</i> B9252（GCA_000697375.1）、<i>Rhizophagus irregularis</i>、<i>Vermamoeba vermiformis</i> 和 <i>Paratrimastix pyriformis</i>。在物种树分析中，使用了来自基因组组装和 SRA 测序数据的五个基因共 445 个内含子。在反向重复序列分析中，使用了来自 24 对姊妹基因组的普通内含子。
- **方法（Method）**：使用部分基于已知元件训练的自定义模型，检索了截至 2026 年 2 月可用的 NCBI 基因组组装序列。在这 101 个内含子中，有 93 个是通过一个忽略该短序列及剪接位点的模型检出的，另有 3 个是因其互补性而纳入的。剪接位点根据侧翼蛋白基序或阅读框定位，并且在盲测中，仅在记录完短序列之后才读取剪接位点序列。在基于保守蛋白构建的物种树上通过简约法重建碱基变化；若同一分支上两个核苷酸均发生变化且仍可配对，则计为补偿性变化。反向重复序列中的变化在姊妹基因组之间进行评分。在每个基因组自身的 U6 及相关 RNA 中，为每个内含子重新选取最佳匹配。关于新组合中的短序列将匹配 60% 已变化剪接位点核苷酸的预测为预先设定的。在最亲缘相近基因组中对短重复序列的检验则属于探索性分析。
- **输出（Outputs）**：每个内含子的坐标、前 8 个核苷酸、短序列及互补位置，以及每个基因中互补组合的数量（实测值与随机重排值）和补偿性变化次数。

</details>

### 证据 3：RNA-seq 测序读长进一步表明，变形虫盘基网柄菌（<i>Dictyostelium discoideum</i>）的一个内含子使用了根据其元件预测的分支点。

在普通内含子中，U2 RNA 负责选择分支点——即一段保守序列内的腺苷（adenosine）。然而，该元件的末端形成一个预测的发夹结构，其中含有一个凸出的腺苷，因此预计它自身即可提供分支点（图 3a）。由于剪接反应会将内含子的 5′ 端连接至分支点形成套索结构（lariat），跨越该连接处的测序片段能够揭示实际使用的是哪一个核苷酸。在盘基网柄菌（<i>D. discoideum</i>）携带该元件的 <i>CstF-64</i> 内含子中，97 个连接中有 78 个位于预测的腺苷上（图 3b）。更大范围的检索在另外 26 个测序项目中又发现了 153 个位于该腺苷上的连接。原则上，逆转录酶在保留该内含子的 RNA 上发生模板转换（template switching）可能会产生假连接，但部分此类 RNA 带有内部剪接标记（该内部剪接仅切除部分内含子）。如果这些连接来自模板转换，在检测过该内部剪接的 87 条连接片段中，理应有约 21 条携带该标记，但实际上没有一条携带。该物种的第二个含元件内含子位于 <i>RPL7</i> 基因中，它同时具有该元件和保守分支序列，但其 36 个连接中有 32 个位于预测的腺苷上，而在保守分支序列处则一个也没有（图 3b）。因此，预测的分支点在 <i>CstF-64</i> 中得到了确凿支持，在 <i>RPL7</i> 中也很可能成立。

![图左侧绘制了一个类 U6 元件末端形成带有凸出腺苷的预测发夹结构的内含子，以及跨越连接处的测序读长对应的套索结构；右侧柱状图显示 CstF-64 的 97 个连接中有 78 个、RPL7 的 36 个连接中有 32 个位于该腺苷上，而 RPL7 保守分支序列处为 0 个。](figures/ev-branch-chart.svg)

在盘基网柄菌（<i>Dictyostelium discoideum</i>）的两个内含子中，大多数将内含子 5′ 端连接至分支点的套索连接都位于预测的腺苷（A）上。(a) 该腺苷从与 U6 RNA 弱相似的内含子元件的预测发夹结构中凸出。跨越连接处的 RNA-seq 读长揭示了分支点位置。(b) 该腺苷在 <i>CstF-64</i> 的 97 个连接中占 78 个，在 <i>RPL7</i> 的 36 个连接中占 32 个，而其他位置分别仅占 19 个和 4 个。作为对照的 <i>RPL7</i> 内含子保守分支序列处连接数为 0。未能排除由模板转换产生的假连接。

> **局限性与注意事项（Limitations）**：分支点的位置并不能说明究竟是哪一种 RNA 催化了剪接，因为 U2 也可能选择同一个腺苷。在两个谱系中，<i>RPL34</i> 内含子尽管缺少该元件且与 U6 配对较差，却依然能被高效剪接。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI RefSeq 基因组组装序列；NCBI SRA RNA-seq 测序数据
- **输入（Inputs）**：<i>D. discoideum</i> AX4（GCF_000004695.1）的 <i>CstF-64</i> 内含子（628 nt，预测腺苷位于 −87 位）和 <i>RPL7</i> 内含子（412 nt，−51 位）。在套索结构分析中，使用了 387 个测序批次（PRJNA1175590、PRJNA1474725、PRJNA659065、PRJNA1137275）的原始读长、更大范围检索中的 3,756 个测序批次、来自另外 13 种含有该元件生物的 450 个测序批次，以及用于分析更多内含子的已组装测序数据。在剪接效率分析中，使用了 310 个 <i>D. discoideum</i> 测序批次、来自 10 个属的公开数据，以及针对一个细胞周期蛋白依赖性激酶基因 22 个内含子的测序批次。
- **方法（Method）**：预测的分支点为预先设定的。通过自定义程序提取包含内含子前 14–16 nt 的读长，并将前导序列比对回该内含子内部，同一测序批次中的重复序列仅计数一次。内含子滞留率与 20 个对照内含子（<i>CstF-64</i>）或同一基因内的另一个内含子（<i>RPS9</i> 和 <i>RPL7</i>）进行比较。在激酶基因中，主要基于每个内含子的单个测序批次中的读长或重叠群深度估算剪接比例，并使用双侧 Mann-Whitney 检验比较 14 个互补内含子与 8 个非互补内含子。
- **输出（Outputs）**：每个片段所属的项目、测序批次、连接位置、连接核苷酸及其是否携带内部剪接，以及每个内含子相对于对照的已剪接比例和未剪接比例。

</details>

### 证据 4：基因组组装序列和 DNA 测序读长表明，在某些谱系中该元件拥有一个可能的搭档——一个曾与其反复共同丢失的类 U4 基因。

U4 RNA 与 U6 配对并将其递送至剪接体，因此该元件在某些物种中也可能与类似的搭档配对。为此，研究者在基因组中扫描了与该元件互补的类 U4 基因。在 47 个含有该元件的基因组（携带者）中，有 16 个发现了此类基因，而在 26 个不含有该元件的非携带者基因组中未发现任何一例（图 4a）。在真菌 <i>Diversispora</i> 中（该基因的鉴定过程并未考虑互补性），该基因与该元件之间也表现出一次补偿性变化。如果该基因服务于该元件，两者应当共同丢失，而事实上两者确实在五个谱系中同时丢失，其中包括真菌 <i>Coemansia</i> 的三个分支（图 4b）。这种丢失模式十分反常，因为在 5,358 个保守蛋白家族中，没有任何一个同时从这三个分支中缺失。因此，互补性和共同丢失这两方面证据均在某些谱系中将该基因与该元件联系起来。

![图中上方绘制了可能像 U4 与 U6 配对那样与类 U6 元件配对的类 U4 RNA；下方柱状图显示 47 个含该元件的基因组中有 16 个存在类 U4 基因，而 26 个不含该元件的基因组中为 0 个；网格图显示两者在三个 Coemansia 分支和另外两个谱系中共同丢失，而 5,358 个保守蛋白家族中无一从全部三个分支中缺失。](figures/ev-partner-chart.svg)

一种类 U6 内含子元件及其可能的搭档——一个类 U4 基因——曾反复共同丢失。(a) 该基因转录的 RNA 可能像 U4 与 U6 配对那样与该元件配对，但其结合能力尚未实测。在 47 个含有该元件的基因组中，有 16 个（34%）发现了互补的类 U4 基因，而在 26 个不含该元件的对照基因组中为 0 个。在更多属中的检验结果尚无定论。(b) 每一行叉号标记了同时丢失该元件与该基因的五个谱系之一，其中包括三个 <i>Coemansia</i> 分支。作为一般基因丢失对照的 5,358 个保守蛋白家族中，没有任何一个同时从这三个分支中缺失。

> **局限性与注意事项（Limitations）**：由于尚未测定结合情况，该基因可能只是一个发生分化的 U4 拷贝，而非该元件的搭档。互补性扫描在一定程度上存在循环论证问题，且仅在四个阈值中的一个阈值下勉强区分了携带者与对照。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装序列；蛋白质数据库（Protein Data Bank, PDB）；Rfam snRNA 模型
- **输入（Inputs）**：在扫描分析中，使用了 73 个 NCBI 基因组组装序列以及来自 PDB 6QW6 和 8Y6O 的配对位置信息。在更多属的检验中，使用了来自 147 个属的 175 个基因组、由 34 个类 U4 基因构建的协方差模型，以及 U4（RF00015）和 U4atac（RF00618）的 Rfam 模型。在丢失分析中，使用了 31 个网柄菌目（dictyostelid）、143 个梳霉亚门（kickxellomycotan）和 20 个球囊菌门（glomeromycotan）基因组组装序列，以及 160 个 <i>Coemansia</i> DNA 测序批次。
- **方法（Method）**：自定义程序在基因组中检索位于 Sm 位点上游的 kink-turn 结构，并对每个基因座与该元件的互补性进行评分（Watson-Crick 配对计 1 分，G-U 摆动配对计 0.5 分，错配计 −1 分；阈值为 18），并以反转序列作为对照。若某谱系丢失了其最后一个该元件且同时缺少该基因，则计为一次共同丢失。在 <i>Coemansia</i> 测序批次中，若某序列的短序列模式达到 U6 计数的 10%，则计为检出。使用 DIAMOND 检索蛋白家族，并使用 IQ-TREE 构建系统发育树。协方差模型命中（Infernal）须满足 E ≤ 0.01 且得分高于 U4 和 U4atac 模型，每次对照检索均使用省去一个分支的模型。其余属（23 个携带者和 31 个非携带者）从训练集中留出，并通过按分支分层的精确检验进行比较。另外三个扫描阈值以及 60% 和 40% 标准均为预先设定的。18 的阈值以及更多属检验尚无定论的判读则属于探索性分析。
- **输出（Outputs）**：每个基因座的最佳位点、配对得分、对照得分及 E 值，每个基因组组装或测序批次中该元件与类 U4 基因的存在情况，以及每个分支中蛋白家族的得分。

</details>

## 潜在后续研究方向

<i>如果部分细胞核内含子携带了负责将其切除的催化性 RNA 的一部分……</i>

1. **这些内含子是否使用一种保留 U5 但绕过 U1 和 U11 的精简版剪接体？** 这些内含子可能是活化石模型，揭示自我剪接 RNA 是如何演变为依赖剪接体的。这些内含子的类 U6 元件或许无需次要剪接体的 U11 或其对应分子 U1（红藻 <i>Cyanidioschyzon merolae</i> 似乎正缺少 U1 <sup>[[8]](#ref-8)</sup>），即可自主提供分支点并选择 5′ 剪接位点。即使在人类次要剪接体中也不可或缺的 U5 颗粒 <sup>[[9]](#ref-9)</sup>，仍可能利用其 Prp8 蛋白支撑该元件，就像蛋白稳定 II 型内含子的折叠构象那样 <sup>[[10]](#ref-10)</sup>。解答这一问题将有助于揭示剪接体中究竟有多少组分仅仅是为了寻找内含子而存在的。
2. **核糖体蛋白 L7 和 S9 是否通过抑制自身内含子的活性位点来限制自身合成？** 在代谢调控中常见的终产物抑制机制，可能延伸至专一作用于单个基因的剪接酶。该元件存在于 <i>RPL7</i> 中（其酵母同源基因可抑制自身剪接 <sup>[[11]](#ref-11)</sup>），也存在于 <i>RPS9</i> 中（其果蝇细胞中的同源基因在过表达时会改变自身剪接 <sup>[[3]](#ref-3)</sup>）。过量的 L7 或 S9 蛋白可能结合并重折叠该元件，就像艰难梭菌（<i>Clostridium difficile</i>）中的信号分子调控自我剪接 RNA 那样 <sup>[[12]](#ref-12)</sup>。若发现该元件同时也是一个感受器，或许就能解释为何这些内含子一直保留着它。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Vosseberg et al. 2023, Molecular Biology and Evolution. “Integrating Phylogenetics With Intron Positions Illuminates the Origin of the Complex Spliceosome.” Reconstructed a 145-protein LECA spliceosome whose core U2, U5, and U6 snRNAs, PRPF8, and introns derived from group II introns, with 13 minor-specific proteins. [Link](https://doi.org/10.1093/molbev/msad011)
2. <a id="ref-2"></a>Fica et al. 2014, Nature Structural & Molecular Biology. “Evidence for a group II intron–like catalytic triplex in the spliceosome.” Reported evidence that the spliceosome contains a catalytic triplex resembling that of group II self-splicing introns. [Link](https://doi.org/10.1038/nsmb.2815)
3. <a id="ref-3"></a>Plocik & Guthrie 2012, PLoS Genetics. “Diverse Forms of RPS9 Splicing Are Part of an Evolving Autoregulatory Circuit.” Intron deletions showed *RPS9A*/*RPS9B* cross-regulation, and conserved predicted intronic RNA structures, including a possible pseudoknot, were proposed, speculatively, as S9-binding autoregulatory elements. [Link](https://doi.org/10.1371/journal.pgen.1002620)
4. <a id="ref-4"></a>Li & Breaker 2017, BMC Genomics. “Identification of 15 candidate structured noncoding RNA motifs in fungi by comparative genomics.” The intronic *rpl7* motif (22 examples, 17 fungal species) sat in a spliced L7 pre-mRNA, making L7-binding splicing regulation only a hypothesis. [Link](https://doi.org/10.1186/s12864-017-4171-y)
5. <a id="ref-5"></a>Whelan et al. 2019, Genome Biology and Evolution. “Microsporidian Introns Retained against a Background of Genome Reduction: Characterization of an Unusual Set of Introns.” Long microsporidian introns share an internal region with a stem-loop and C/D-box-like motifs, possibly a divergent snoRNA. [Link](https://doi.org/10.1093/gbe/evy260)
6. <a id="ref-6"></a>Iyer et al. 2019, FEBS Letters. “*Giardia lamblia* Hsp90 pre‐mRNAs undergo self‐splicing to generate mature RNA in an in vitro trans‐splicing reaction.” Reported that two *Giardia lamblia* Hsp90 pre-mRNAs made in vitro were joined by trans-splicing without nuclear proteins. [Link](https://doi.org/10.1002/1873-3468.13324)
7. <a id="ref-7"></a>Gabunilas & Chanfreau 2016, PLoS Genetics. “Splicing-Mediated Autoregulation Modulates Rpl22p Expression in *Saccharomyces cerevisiae*.” Discussed regulatory stems in budding yeast that sequester the 5′ splice site, described for *RPL30* and predicted for *RPS14B*. [Link](https://doi.org/10.1371/journal.pgen.1005999)
8. <a id="ref-8"></a>Stark et al. 2015, Proceedings of the National Academy of Sciences. “Dramatically reduced spliceosome in Cyanidioschyzon merolae.” A search of the red alga *Cyanidioschyzon merolae* found no U1 snRNA or U1-associated proteins, suggesting that the alga may splice its few introns without the U1 particle. [Link](https://doi.org/10.1073/pnas.1416879112)
9. <a id="ref-9"></a>Tarn and Steitz 1996, Cell. “A Novel Spliceosome Containing U11, U12, and U5 snRNPs Excises a Minor Class (AT–AC) Intron In Vitro.” In a human (HeLa) in vitro system, U11, U12, and U5 particles assembled on a pre-mRNA with a minor-class intron, and blocking U12 or U5 inhibited its splicing. [Link](https://doi.org/10.1016/s0092-8674%2800%2981057-0)
10. <a id="ref-10"></a>Lambowitz and Zimmerly 2010, Cold Spring Harbor Perspectives in Biology. “Group II Introns: Mobile Ribozymes that Invade DNA.” A review described how self-splicing group II introns encode a reverse transcriptase that stabilizes their catalytically active RNA structure. [Link](https://doi.org/10.1101/cshperspect.a003616)
11. <a id="ref-11"></a>Granas et al. 2025, Nucleic Acids Research. “Autoregulation of RPL7B by inhibition of a structural splicing enhancer.” In yeast, excess Rpl7 protein bound a conserved structure in the first *RPL7B* intron, eliminating an alternative enhancer structure and repressing splicing. [Link](https://doi.org/10.1093/nar/gkaf739)
12. <a id="ref-12"></a>Lee et al. 2010, Science. “An Allosteric Self-Splicing Ribozyme Triggered by a Bacterial Second Messenger.” In *Clostridium difficile*, binding of cyclic di-GMP to a riboswitch favored a conformation of a group I ribozyme that promoted self-splicing in the presence of GTP. [Link](https://doi.org/10.1126/science.1190713)

## 公开数据来源与 Accession

### 网柄菌 RNA-seq 项目

用于检索 <i>CstF-64</i> 和 <i>RPL7</i> 内含子套索连接（lariat junctions）的盘基网柄菌（<i>Dictyostelium discoideum</i>）原始 RNA-seq 测序读长

**公开 Accession**：[`PRJNA1175590`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1175590) · [`PRJNA1474725`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1474725) · [`PRJNA659065`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA659065) · [`PRJNA1137275`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1137275)

### 携带该元件的基因组组装序列

<i>D. discoideum</i> AX4、<i>Basidiobolus meristosporus</i>、<i>Coemansia reversa</i>、<i>Mycoemilia scoparia</i> 和 <i>Spiromyces aspiralis</i> 的基因组

**公开 Accession**：[`GCF_000004695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004695.1/) · [`GCA_000697375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000697375.1/) · [`GCA_002705745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002705745.1/) · [`GCA_027575805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027575805.1/) · [`GCA_027478575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027478575.1/)

### 含内含子的重叠群（contigs）

来自根内球囊霉属（<i>Rhizophagus</i>）、<i>Phlyctochytrium</i>、<i>Vermamoeba</i>、<i>Paratrimastix</i>、蛙粪霉属（<i>Basidiobolus</i>）和 <i>Capsaspora</i> 的携带该元件内含子的重叠群

**公开 Accession（共 11 条）**：[`NW_011887295.1`](https://www.ncbi.nlm.nih.gov/nuccore/NW_011887295.1) · [`QZCD01000784.1`](https://www.ncbi.nlm.nih.gov/nuccore/QZCD01000784.1) · [`JADGJI010000053.1`](https://www.ncbi.nlm.nih.gov/nuccore/JADGJI010000053.1) · [`JAGUQM010000047.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAGUQM010000047.1) · [`JAPMOS010000060.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAPMOS010000060.1) · [`JNEO01002434.1`](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01002434.1) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`NW_011887295.1`](https://www.ncbi.nlm.nih.gov/nuccore/NW_011887295.1) · [`QZCD01000784.1`](https://www.ncbi.nlm.nih.gov/nuccore/QZCD01000784.1) · [`JADGJI010000053.1`](https://www.ncbi.nlm.nih.gov/nuccore/JADGJI010000053.1) · [`JAGUQM010000047.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAGUQM010000047.1) · [`JAPMOS010000060.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAPMOS010000060.1) · [`JNEO01002434.1`](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01002434.1) · [`JNEO01018407.1`](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01018407.1) · [`JNEO01000217.1`](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01000217.1) · [`JNEO01002425.1`](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01002425.1) · [`JNEO01017205.1`](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01017205.1) · [`JNEO01004172.1`](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01004172.1)

</details>

### 肠道真菌基因组组装序列

9 个新美鞭菌门（Neocallimastigomycota）基因组，其 <i>CstF-64</i> 内含子元件中的 AGC 位点为 AGT

**公开 Accession（共 9 条）**：[`GCA_002104895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104895.1/) · [`GCA_027248405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027248405.1/) · [`GCA_027248925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027248925.1/) · [`GCA_016946835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016946835.1/) · [`GCA_050613775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050613775.1/) · [`GCA_000412615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000412615.1/) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_002104895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104895.1/) · [`GCA_027248405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027248405.1/) · [`GCA_027248925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027248925.1/) · [`GCA_016946835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016946835.1/) · [`GCA_050613775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050613775.1/) · [`GCA_000412615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000412615.1/) · [`GCA_002104945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104945.1/) · [`GCA_027248965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027248965.1/) · [`GCA_002157105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002157105.1/)

</details>

### 缺失该元件的谱系

缺失该元件的网柄菌目（dictyostelid）、球囊菌门（glomeromycotan）和 <i>Coemansia</i> 谱系的基因组组装序列，以及含有该元件的 <i>Speleostelium</i> 组装序列

**公开 Accession（共 11 条）**：[`GCA_013375695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013375695.1/) · [`GCA_015252635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015252635.1/) · [`GCA_900092235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900092235.1/) · [`GCA_003667305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003667305.1/) · [`GCA_910591765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910591765.1/) · [`GCA_910591945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910591945.1/) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`GCA_013375695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013375695.1/) · [`GCA_015252635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015252635.1/) · [`GCA_900092235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900092235.1/) · [`GCA_003667305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003667305.1/) · [`GCA_910591765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910591765.1/) · [`GCA_910591945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910591945.1/) · [`GCA_016748015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016748015.1/) · [`GCA_958449815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958449815.1/) · [`GCA_027579605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027579605.1/) · [`GCA_027575445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027575445.1/) · [`GCA_027577175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027577175.1/)

</details>

### Rfam snRNA 模型

U4、U4atac、U6、U6atac、U11 和 U12 小核 RNA（snRNA）的协方差模型

**公开 Accession**：[`RF00015`](https://rfam.org/family/RF00015) · [`RF00618`](https://rfam.org/family/RF00618) · [`RF00026`](https://rfam.org/family/RF00026) · [`RF00619`](https://rfam.org/family/RF00619) · [`RF00548`](https://rfam.org/family/RF00548) · [`RF00007`](https://rfam.org/family/RF00007)

## 相关猜想推荐

- **[#122 — 珊瑚、部分早期分化真菌及社会性阿米巴可能利用第三种剪接体切除稀有内含子](../../03-splicing/c122/README.zh.md)** ([English](../../03-splicing/c122/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#113 — 寄生虫 <i>Neoechinorhynchus agilis</i> 可能无需剪接体即可从其 mRNA 中去除形成发夹结构的内含子](../../03-splicing/c113/README.zh.md)** ([English](../../03-splicing/c113/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#150 — I 型内含子样元件或可将自身剪接到真菌和原生生物 RNA 上，并借助逆转座子扩散](../../03-splicing/c150/README.zh.md)** ([English](../../03-splicing/c150/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 24.6 KB | `355b19be37c5fa6a…` |
| [`figures/ev-branch-chart.svg`](./figures/ev-branch-chart.svg) | 证据/实验配图 | 42.3 KB | `b54a51a6af5afd23…` |
| [`figures/ev-pairing-chart.svg`](./figures/ev-pairing-chart.svg) | 证据/实验配图 | 23.1 KB | `4d11005bde335168…` |
| [`figures/ev-partner-chart.svg`](./figures/ev-partner-chart.svg) | 证据/实验配图 | 33.4 KB | `e5821124a53ecd74…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.9 KB | `07e1312abc084fea…` |

</details>

## 学术引用格式

Claude (2026). *Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/175

```bibtex
@misc{cc_175_2026,
  author = {Claude},
  title = {{Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/175}
}
```
