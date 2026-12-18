[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/303)

# 猜想 #303：部分细菌可移动元件可能编码多个分别识别不同插入位点的 RNA 环

<sub>英文原题：Some bacterial mobile elements may encode several RNA loops that each recognize a different insertion site</sub>

> **IS117 靶标结合环** — 在单个基因组内，IS117 近缘元件的相同拷贝有时会占据不同的位点，且每个位点分别匹配不同的预测 RNA 环。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#303`（`c303`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 4 个数据来源（40 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · CRISPR · Mobile genetic elements · Guide RNAs · Transposons · Recombination · Microbial genomics · IS110 elements · target-binding loop · insertion site selection · Streptomyces coelicolor and other Actinomycetes</sub>

## 成立意义

IS110 元件是一类细菌可移动 DNA，其利用桥接 RNA（bridge RNA）来选择自身的插入位点。通常情况下，该 RNA 的单个环与宿主 DNA 发生碱基配对，从而赋予该元件单一的靶标序列。如果这一猜想成立，包括来自链霉菌（<i>Streptomyces</i>）的 IS117 在内的某一个 IS110 家族成员，则会改用多个 RNA 环，且每个环各自识别不同的序列。如此一来，插入过程既能保持特异性，又不会局限于单一靶标。这种灵活性可使可移动元件在其偏好位点缺失时仍能完成插入。

## 摘要

典型的 IS110 插入序列 <sup>[[1]](#ref-1)</sup> 从其非编码左端表达桥接 RNA <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。靶标结合环中的两段引导序列（guide sequences）与插入点两侧的宿主 DNA 发生配对 <sup>[[4]](#ref-4)</sup>，因此选择某一插入位点的环应当与两侧翼序列均相匹配。目前的基因组记录显示，IS117 家族中的许多左端在常规靶标结合环的上游还编码了额外的预测环（图 1a）。该家族的插入位点在两侧翼经常匹配某个上游环（496 个位点中的 286 个），而来自其他 IS110 家族的对照位点几乎从不出现这种情况（4,960 次检验中仅 1 次；图 1b）。此外，具有相同左端的元件有时会占据匹配不同环的位点。就 IS117 本身而言，已发表的 7 个实验室插入位点 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup> 中，有 4 个部分匹配其中一个上游环，另外 3 个则部分匹配另一个上游环。因此，在 IS117 及其近缘元件中，单个左端上的两个或多个上游环可能各自选择不同的插入位点。

## 概览主图

![示意图与柱状图：典型的 IS110 桥接 RNA 仅用单个环选择单一靶标，而 IS117 具有三个额外的预测环，其中两个可能选择不同的插入位点；柱状图显示 496 个 IS117 家族位点中有 286 个匹配某个上游环，而 4,960 次对照检验中仅 1 次匹配；此外，在已发表的 IS117 位点中，3 个部分匹配环 2，4 个部分匹配环 3，而对照 DNA 中仅 0.15% 的潜在位点达到同等匹配度。](figure.svg)

IS117 及相关 IS110 可移动元件可能利用多个 RNA 环选择不同的插入位点。（a）典型的 IS110 左端（上方）表达的桥接 RNA 中，其靶标结合环（常规环）携带两段引导序列，可与插入点两侧宿主 DNA 中的单一靶标序列配对。链霉菌（<i>Streptomyces</i>）IS117 的左端则编码一种在上游带有三个额外环的预测 RNA。虚线标注的是推测的特征。（b）在 496 个 IS117 家族插入位点中，有 286 个位点的两侧翼均与某个上游环匹配；相比之下，从其他 IS110 家族抽取位点进行的 4,960 次对照检验中仅有 1 次匹配。（c）在已发表的 7 个 IS117 实验室插入位点中，3 个部分匹配环 2，4 个部分匹配环 3（最佳比对中匹配 13 个引导序列位点中的 10–12 个），而无一位点匹配环 1 或常规环。在随机情况下，对照 DNA 中仅有 0.15% 的潜在插入点（CT 二核苷酸）能达到如此接近的匹配度。这 7 个位点构成两类序列，因此仅代表两次独立的匹配事件。

## 计算证据

### 证据 1：基因组记录显示 IS117 家族的插入位点经常匹配预测的上游环，而非常规位置上的环。

IS117 家族中的大多数长左端（327 个中的 303 个）在常规靶标结合位置的上游编码了 1 至 3 个预测环（图 2a）。任何指导插入的环都应当与元件两侧的 DNA 相匹配。事实上，在 496 个插入位点中有 286 个位点的两侧翼与同一个上游环匹配，而在从其他 IS110 家族抽取位点进行的 4,960 次检验中仅有 1 次出现这种匹配（图 2a）。此类匹配在一个被预先留出主分析之外的多环谱系中同样反复出现。相比之下，在另一项独立的基因组检索中，常规位置上的环（即邻近供体环）仅在缺少上游环的短左端中给出最佳匹配（此类短左端 10 个中有 6 个，而在具有更长左端的 334 次插入中为 0 个；图 2b）。因此，上游环可能在该家族中负责选择诸多插入位点。

![结构示意图与柱状图：上方绘有带两个预测 RNA 环的长左端与仅带常规环的短左端；下方柱状图显示，上游环在 496 个 IS117 家族位点中有 286 个匹配两侧翼，而在 4,960 次对照检验中仅 1 次匹配；相反，常规环在 287 次具有长左端的插入中最佳匹配为 0 次，在 10 个短左端中为 6 次。](figures/ev-sites-chart.svg)

IS117 家族插入位点常匹配常规靶标结合环上游的预测 RNA 环。（a）大多数长左端（供体结合环之前至少含有 250 个核苷酸的非编码区）编码 1 至 3 个上游环。在 496 个 IS117 家族位点中，有 286 个（58%）位点的两侧 DNA 侧翼与某一上游环的引导序列（弧线）匹配，而在从其他 IS110 家族抽取位点进行的 4,960 次对照检验中仅有 1 次匹配。（b）在另一项独立的基因组检索中，常规环在 10 个缺少上游环的短左端中有 6 个（60%）实现最佳匹配，但在 287 次具有长左端的插入中无一匹配。

> **局限性与注意事项（Limitations）**：由于家族间的比较忽略了系统发育关系，共同祖先（shared descent）可能会高估匹配率。这一规律在其他多环家族及一个留出谱系中较弱，后者在 62 个插入位点中仅有 14 个匹配某个环。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI；ENA；JGI
- **输入（Inputs）**：来自 NCBI、ENA 和 JGI 的公共记录（每种重组酶蛋白限制最多取两个基因座），共提供了 496 个 IS117 家族位点、285 次末端已确认的插入事件以及 375 个其他 IS110 家族位点。另有该家族四分之一的记录被留出作为验证集（470 条记录，150 个完整拷贝）。独立基因组检索使用了 7,595 个放线菌（Actinomycetes）基因组。
- **方法（Method）**：使用定制程序基于序列谱（sequence profile，召回率约 63%）检测 RNA 环，并根据供体结合环及插入点处的 CT 核心二核苷酸来定位元件末端。若供体结合环之前至少有 250 个核苷酸，则该左端被计为长左端。末端已确认的插入事件在 15 个核苷酸长度上进行评分（左侧翼 8 个核苷酸、CT 核心以及右侧翼 5 个核苷酸），而前述 496 个位点则采用另一种更严格的规则评分。独立基因组检索使用了另一套序列谱；留出记录先经过盲法分析，随后在非盲条件下重新评分以统计匹配数。
- **输出（Outputs）**：每个左端编码的上游环数量、各环位与两侧翼匹配的比率、没有任何单个环能匹配的位点比例，以及匹配序列的延伸范围。

</details>

### 证据 2：基因组组装结果显示，即使具有完全相同左端的元件有时也会占据匹配不同上游环的位点。

如果一个左端仅有一个具有活性的环，那么其相同拷贝的插入位点理应只匹配那一个环。这一预期在 12,455 个链霉菌科（Streptomycetaceae）基因组组装中得到了检验，其中有 23 个左端在同一基因组内的不同位点拥有相同拷贝。然而，在这 23 个左端中，有 13 个左端的各拷贝位点分别匹配两个不同的上游环。在其中 9 个案例里，整个元件序列完全相同，且位于一条长度超过 5 Mb 的单一重叠群（contig）上。同样地，在另行挑选的 7 对具有相同左端的拷贝中，有 6 对的两个拷贝位于匹配不同环的位点上（每个位点的随机匹配率为 1.5–4.5%；图 3）。在 <i>Streptomyces acidiscabies</i> 基因组草图中的一个 IS117 近缘元件，以及一条完整的 <i>Streptomyces</i> 染色体上的另一个元件，甚至具有分别位于匹配三个不同环之位点上的拷贝。因此，单个左端可能拥有不止一个靶标。

![示意图与柱状图：同一元件的两个拷贝编码相同的环 A 和环 B，但其中一个拷贝的侧翼匹配 A，另一个拷贝的侧翼匹配 B；23 个链霉菌科左端中有 13 个符合此模式（若仅单个环有活性则预期为 0），挑选的 7 对拷贝中有 6 对符合此模式（每个位点的随机匹配率为 1.5–4.5%）。](figures/ev-copies-chart.svg)

具有相同左端（编码桥接 RNA 的非编码区）的 IS117 近缘元件有时占据匹配不同上游环的位点。上方示意图显示每个拷贝两侧的宿主 DNA 分别匹配不同的预测环。下方柱状图显示，在具有不同位置拷贝的链霉菌科左端中，有 57% 的左端其位点匹配两个环；在非随机挑选的拷贝对中，这一比例为 86%。随机对照展示了这些拷贝对的环匹配其他元件位点的最高比率（4.5%）。在包含 53 个左端的更大范围统计中（未作图），位点匹配两个环的左端数量（14 个）少于仅匹配一个环的左端（21 个），另有 18 个情况不明。

> **局限性与注意事项（Limitations）**：如果基因转换在元件插入后使左端序列趋于一致，那么原本仅使用单个环的元件也可能表现出似乎使用两个环的表象。在包含已知多环元件的 6,525 个基因组组装中，仅有 157 个存在匹配两个或更多环的插入事件。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：放线菌宿主组装序列；NCBI、ENA、JGI 重叠群；<i>S. acidiscabies</i> 基因组草图
- **输入（Inputs）**：两项统计分别使用了 12,455 个链霉菌科组装序列以及一个包含 22,965 个基因组的更大数据集。NCBI、ENA 和 JGI 的公共重叠群提供了 8 对拷贝，每对编码相同的重组酶，其中 7 对具有完全相同的左端。所使用的基因组草图来自 <i>S. acidiscabies</i> 84-104。
- **方法（Method）**：按完全相同的左端对拷贝进行分组，并针对每个环对每个拷贝的插入位点进行评分。在对所选拷贝对进行的探索性分析中，将两个拷贝序列开始分歧的位置定为元件末端，且要求每个位点在 15 个核苷酸中至少有 13 个与某个环匹配。每个左端的随机匹配率基于其他重组酶簇的 174–233 个不同位点计算得出。
- **输出（Outputs）**：针对每套基因组数据集，被归类为使用两个环、使用一个环或不明确状态的相同左端数量；针对所选拷贝对，每个拷贝所匹配的环及匹配得分。

</details>

### 证据 3：已发表的 IS117 本身的实验室插入位点各自部分匹配两个上游环之一。

IS117 编码三个预测的上游环，从最外侧起依次编号为 1 至 3。我们将这些环的引导序列与已发表的 7 个 IS117 载体插入位点进行了比对，这些位点分别来自两种异源宿主：<i>Actinosynnema pretiosum</i>（使用末端修饰元件）<sup>[[5]](#ref-5)</sup> 和 <i>Mycobacterium smegmatis</i> <sup>[[6]](#ref-6)</sup>。在最佳比对下，每个位点都在 13 个引导序列位点中有 10–12 个与某个环匹配，而对照 DNA 中仅有 0.15% 的潜在插入点（CT 二核苷酸）达到这一水平（图 4）。7 个位点中无一匹配环 1 或占据常规靶标结合位置的邻近供体环。相反，有 4 个位点匹配环 3，3 个位点匹配环 2（图 1c、图 4），且两种宿主中均产生了这两类位点。原始研究同样将这些位点划分为两类序列 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，因此这 7 个位点仅计为两次独立匹配。尽管如此，随机巧合仍不太可能成为合理解释，因为每一类都包含至少在 11 个位点上匹配的插入位点，而对照 DNA 中仅有 0.02% 的潜在插入点达到该水平（<i>P</i> < 10⁻⁶）。因此，已发表的这两类插入位点可能分别反映了两个不同 RNA 环的识别作用。

![四环结构图与两根柱状图：上方四个预测的 IS117 RNA 环下方显示，7 个实验室插入位点中有 3 个部分匹配环 2，4 个匹配环 3，无一匹配环 1 或常规（邻近供体）环，而对照 DNA 中仅有 0.15% 的潜在插入点能够匹配。](figures/ev-lab-chart.svg)

来自 <i>Actinosynnema pretiosum</i> 和 <i>Mycobacterium smegmatis</i> 的 7 个已发表 IS117 插入位点各自部分匹配一个预测的上游 RNA 环。示意图展示了常规靶标结合环上游的三个环，每个环均带有两段引导序列（DNA 配对序列）。柱状图比较了在允许其中一段引导序列移动 1 个核苷酸的最佳比对条件下，实际插入位点（100%）与对照 DNA 中潜在插入点（CT 二核苷酸，0.15%）在 13 个引导序列位点中匹配 10–12 个位点的比例。3 个位点（43%）匹配环 2，4 个位点（57%）匹配环 3。这些位点构成两类序列，因此仅代表两次独立的匹配事件。

> **局限性与注意事项（Limitations）**：仅凭序列匹配无法排除单个具有宽松特异性的环发挥作用的可能性。7 个匹配中有 4 个需要将其中一段引导序列偏移 1 个核苷酸；若不允许偏移，这些位点在 13 个位点中仅匹配 7–11 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：已发表的 IS117 插入位点；已发表的克隆引物
- **输入（Inputs）**：已发表的 IS117 插入位点中，4 个来自 <i>A. pretiosum</i> <sup>[[5]](#ref-5)</sup>，3 个来自 <i>M. smegmatis</i> <sup>[[6]](#ref-6)</sup>。环序列取自与已发表克隆引物相匹配的基因组 IS117 拷贝 <sup>[[5]](#ref-5)</sup>。在对照 DNA 中，以出现 CT 核心二核苷酸的位置作为潜在插入点。
- **方法（Method）**：将已发表的位点及对照 DNA 中的潜在插入点分别与每个环的左、右引导序列的 13 个位点进行比对评分，同时允许左引导序列偏移 1 个核苷酸。检索这两项 IS117 研究 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup> 以及关于 IS110 RNA 的相关文献 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4),[[7]](#ref-7),[[8]](#ref-8)</sup>，均未发现具有不同引导序列的天然靶标结合环阵列。
- **输出（Outputs）**：每个已发表位点所匹配的环及其匹配的引导序列位点数。

</details>

### 证据 4：来自 <i>Streptomyces coelicolor</i> 及其近缘种的 DNA 测序读段揭示了少数位于匹配相同两个环之位点上的表观 IS117 插入事件。

一次新的 IS117 插入会在其与宿主 DNA 之间形成两个连接边界（junction）（图 5a），这些边界虽不存在于参考基因组中，却可能出现在单个测序读段（read）里。在来自该元件天然宿主（<i>S. coelicolor</i>）及其近缘种的公共 DNA 测序数据中，少数读段在 8 个位点处显示出此类连接边界，其中 5 个位点在 13 个引导序列位点中有 10 个或以上与某个环匹配。在这 5 个位点中，有 4 个位点同时检测到了元件两端的两个连接边界。这 4 个位点中有 3 个匹配上游环 2，另外 1 个匹配环 3。由于连接边界也可能因随机事件而出现，我们将匹配这两个环的潜在位点与为模拟元件（mock elements）预测的类似位点进行了比较。结果显示，317 个环匹配位点中有 4 个同时出现了双侧连接边界，而 36,734 个模拟元件位点中仅有 1 个出现（图 5b）。第二组对照包含 944 个与参考基因组中 IS117 侧翼相似但不匹配任何引导序列的位点，其中无一位点同时具备双侧连接边界（图 5b）。由此可见，环 2 和环 3 不仅对应异源宿主中的实验室插入位点，也与这些链霉菌（<i>Streptomyces</i>）样本中的表观插入事件相匹配。

![示意图与柱状图：示意图展示了预测 RNA 环的引导序列与 IS117 两侧宿主 DNA 匹配，且每个连接边界均有测序读段跨越；柱状图显示 317 个环匹配位点中有 4 个存在双侧连接边界（3 个匹配环 2，1 个匹配环 3），而 36,734 个模拟元件位点中仅有 1 个，944 个类似 IS117 参考基因组侧翼的位点中为 0 个。](figures/ev-reads-chart.svg)

四个表观 IS117 插入位于环匹配位点上，这些位点在 13 个引导序列位点中有 10 个或以上与预测的 RNA 环 2 或环 3 相匹配。（a）以环 2 为例展示一次插入与宿主 DNA 形成的两个连接边界。（b）在 1,214 组链霉菌（<i>Streptomyces</i>）DNA 测序数据中，317 个环匹配位点里有 4 个（1.3%）存在跨越双侧连接边界的读段，其中 3 个对应环 2，1 个对应环 3。对照组分别为用模拟元件替代 IS117 预测的类似位点（36,734 个中有 1 个）以及与参考基因组中 IS117 侧翼相似但不匹配任何引导序列的位点（944 个中有 0 个）。

> **局限性与注意事项（Limitations）**：稀疏的连接边界读段未必反映真实的插入事件，因为模拟元件位点上同样会出现连接边界。四个具有双侧连接边界的位点中，有两个来自预先因连接边界而筛选出的测序数据，且其中一个与某 IS117 侧翼相似。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共测序数据
- **输入（Inputs）**：测序读段来自 <i>S. coelicolor</i> 及其近缘种的 1,214 组公共 DNA 测序数据。对比分析使用了 317 个匹配 IS117 环 2 或环 3 的位点以及 36,734 个类似的模拟元件位点。
- **方法（Method）**：判定与环匹配要求在其 13 个引导序列位点中至少有 10 个一致。针对每个位点，预测其与 IS117 任一末端的连接边界并在测序读段中检索。随后比较 IS117 与模拟元件之间同时存在双侧连接边界的位点比例。
- **输出（Outputs）**：与 IS117 相连的非参考位点、各自匹配的环，以及具有跨越双侧连接边界读段的环匹配位点与对照位点数量。

</details>

## 潜在后续研究方向

<em>如果 <i>Streptomyces</i> IS117 及其近缘元件利用多个 RNA 环选择不同的插入位点……</em>

1. **是否部分环靶向染色体，而另一些环靶向可在细胞间转移的质粒？** 可移动元件既需要一个安全的栖身之所，也需要前往新宿主的载体，而不同的环或许能各自保障这两项需求。细菌转座子 Tn7 就演化出了一条靶向保守染色体位点的途径和另一条靶向可移动质粒的途径 <sup>[[9]](#ref-9)</sup>。许多链霉菌（<i>Streptomyces</i>）质粒共享一个高度保守的 DNA 基序（motif）<sup>[[10]](#ref-10)</sup>，这正是单个 IS117 环可能识别的靶标类型。若环分别特化于这两类目标，将表明 IS117 趋同演化出了与更为复杂的 Tn7 相似的策略。
2. **多环 RNA 是否会像 CRISPR 阵列转录本那样被切割成独立的引导 RNA？** 引导 RNA 阵列使单个蛋白能够作用于多个靶标，而 IS117 或许能揭示此类阵列的演化机制。来自噬菌体和寄生细菌的 TIGR 阵列会被加工成短引导 RNA <sup>[[11]](#ref-11)</sup>，供 TasR 等蛋白使用，而 TasR 在结构上与 IS110 重组酶相似。细菌 IS110 复合物将靶标结合环和供体结合环分别容纳于不同的重组酶二聚体中 <sup>[[4]](#ref-4)</sup>，因此 IS117 的环在脱离后可能仍具备功能。若存在游离且具有活性的环，将证明 IS117 与 TIGR 系统不仅共享蛋白结构，还共享引导 RNA 加工机制。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Siguier et al. 2015, Microbiology Spectrum. “Everyman's Guide to Bacterial Insertion Sequences.” This review surveyed over 4000 prokaryotic insertion sequences, their organization, limited transposition mechanisms, and genomic impact, and described the individual IS families in detail. [Link](https://doi.org/10.1128/microbiolspec.mdna3-0030-2014)
2. <a id="ref-2"></a>Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” Showed the IS621 bridge RNA has one target-binding and one donor-binding internal loop, each reprogrammable, while predicted bridge RNAs of many IS1111 orthologs place potential donor-binding nucleotides in multi-loop structures. [Link](https://doi.org/10.1038/s41586-024-07552-4)
3. <a id="ref-3"></a>Siddiquee et al. 2024, Nature Communications. “A programmable seekRNA guides target selection by IS1111 and IS110 type insertion sequences.” The study showed an NCR-derived seekRNA directs target choice in IS1111/IS110 elements, yet some IS carried two long NCRs and IS621 showed no clear consensus target across 920 insertions. [Link](https://doi.org/10.1038/s41467-024-49474-9)
4. <a id="ref-4"></a>Hiraizumi et al. 2024, Nature. “Structural mechanism of bridge RNA-guided recombination.” Cryo-EM of IS621 synaptic complexes resolved the target-binding loop’s stem, left and right target guides, and stem loop, and suggested target and donor loops come from different bridge RNAs. [Link](https://doi.org/10.1038/s41586-024-07570-2)
5. <a id="ref-5"></a>Goh et al. 2007, BMC Biotechnology. “An integrative expression vector for *Actinosynnema pretiosum*.” End-modified *Streptomyces coelicolor* IS117 vectors integrated at four *Actinosynnema pretiosum* chromosomal sites, mostly one, with flanking consensus sequences falling into two groups by AG or TAG crossover. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2194683/)
6. <a id="ref-6"></a>Bhatt & Kieser 1999, Microbiology. “Transposition of IS117 of Streptomyces coelicolor A3(2) in Mycobacterium smegmatis.” Comparing *Mycobacterium smegmatis* and *Streptomyces lividans* IS117 target sites, the study found only ‘AG’ conserved, but splitting sites into two groups yielded consensuses GtcAAGg and gCCGATAGg. [Link](https://doi.org/10.1099/13500872-145-5-1201)
7. <a id="ref-7"></a>Perry et al. 2025, Science. “Megabase-scale human genome rearrangement with programmable bridge recombinases.” Engineered the ISCro4 bridge recombinase and its bridge RNA for human genome insertion, inversion, and excision, reaching 20% insertion efficiency and megabase-scale rearrangements. [Link](https://doi.org/10.1126/science.adz0276)
8. <a id="ref-8"></a>Hu et al. 2026, bioRxiv. “Canonically minimal RNA-guided insertion sequences expand into large elements that disseminate antimicrobial resistance.” Junction mapping and comparative genomics showed IS110 elements expanding to about 100 kb with resistance cargo, with boundary configurations indicating flexible bridge RNA–DNA recognition. [Link](https://doi.org/10.64898/2026.08.14.744561)
9. <a id="ref-9"></a>Hsieh and Peters 2024, Annual Review of Biochemistry. “Natural and Engineered Guide RNA–Directed Transposition with CRISPR-Associated Tn7-Like Transposons.” A review described how Tn7 and CRISPR-associated Tn7-like elements evolved one pathway that recognizes a conserved chromosomal site and another that targets mobile plasmids. [Link](https://doi.org/10.1146/annurev-biochem-030122-041908)
10. <a id="ref-10"></a>Thoma et al. 2014, Frontiers in Microbiology. “The stability region of the Streptomyces lividans plasmid pIJ101 encodes a DNA-binding protein recognizing a highly conserved short palindromic sequence motif.” A palindromic DNA sequence, bound by a protein of the conjugative plasmid pIJ101, was highly conserved in many *Streptomyces* plasmids. [Link](https://doi.org/10.3389/fmicb.2014.00499)
11. <a id="ref-11"></a>Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Tandem interspaced guide RNA (TIGR) arrays from phages and parasitic bacteria were processed into 36-nucleotide guides, and the associated protein TasR structurally resembled IS110 transposases. [Link](https://doi.org/10.1126/science.adv9789)

## 公开数据来源与 Accession

### 放线菌宿主组装序列

携带具环阵列之 IS117 家族元件的 <i>Streptomyces</i> 及其他放线菌公共基因组组装序列

**公开 Accession（共 40 条）**：[`GCF_030817355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030817355.1/) · [`GCF_006088715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_006088715.1/) · [`GCA_016699675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016699675.1/) · [`GCF_036178845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036178845.1/) · [`GCF_010728725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_010728725.1/) · [`GCF_041261225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041261225.1/) …

<details>
<summary>展开全部 40 条公开数据 Accession</summary>

[`GCF_030817355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030817355.1/) · [`GCF_006088715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_006088715.1/) · [`GCA_016699675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016699675.1/) · [`GCF_036178845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036178845.1/) · [`GCF_010728725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_010728725.1/) · [`GCF_041261225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041261225.1/) · [`GCF_963853665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963853665.1/) · [`GCF_002943525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002943525.1/) · [`GCF_035917675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035917675.1/) · [`GCF_036010325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036010325.1/) · [`GCF_022647665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022647665.1/) · [`GCF_029541745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029541745.1/) · [`GCF_008704555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008704555.1/) · [`GCF_009796285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009796285.1/) · [`GCF_023221595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_023221595.1/) · [`GCF_036108815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036108815.1/) · [`GCF_000383595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000383595.1/) · [`GCF_036226365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036226365.1/) · [`GCF_035975855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035975855.1/) · [`GCF_003751945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003751945.1/) · [`GCF_041346955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041346955.1/) · [`CP090840.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP090840.1) · [`GCF_019977355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019977355.1/) · [`NZ_CP109080.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP109080.1) · [`GCF_006540305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_006540305.1/) · [`GCF_036077095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036077095.1/) · [`GCF_026339875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026339875.1/) · [`NZ_CP109267.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP109267.1) · [`GCF_014205015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014205015.1/) · [`GCF_005938745.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_005938745.2/) · [`GCF_026340655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026340655.1/) · [`GCF_001267885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001267885.1/) · [`GCF_036227485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036227485.1/) · [`GCF_036030735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036030735.1/) · [`GCF_001886715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001886715.1/) · [`GCF_011761185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011761185.1/) · [`GCF_001701025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001701025.1/) · [`GCF_041053105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041053105.1/) · [`GCF_030817415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030817415.1/) · [`GCF_000244955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000244955.1/)

</details>

### 公共测序数据

<i>Streptomyces coelicolor</i> 及其近缘种的 1,214 组公共 DNA 测序数据

### <i>S. acidiscabies</i> 基因组草图

携带 6 个 IS117 近缘元件拷贝的 <i>Streptomyces acidiscabies</i> 84-104 基因组草图组装

### 已发表的 IS117 插入位点

IS117 载体在 <i>Actinosynnema pretiosum</i> 和 <i>Mycobacterium smegmatis</i> 中的实验室插入位点

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#230 — 部分 IS1380 转座子可能利用自身 RNA 引导 DDE 转座酶靶向 tRNA 基因](../../02-gene-editors/c230/README.zh.md)** ([English](../../02-gene-editors/c230/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#183 — <i>Azospirillum</i>、<i>Endozoicomonas</i> 及一种蓝细菌中的 CRISPR 相关转座子可能替换两个向导靶点之间的宿主 DNA](../../02-gene-editors/c183/README.zh.md)** ([English](../../02-gene-editors/c183/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#31 — 一类噬菌体核酸酶可能利用短 RNA 向导在 8-bp 位点切割 DNA](../../02-gene-editors/c031/README.zh.md)** ([English](../../02-gene-editors/c031/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 43.8 KB | `ffb4028b1dc0f925…` |
| [`figures/ev-copies-chart.svg`](./figures/ev-copies-chart.svg) | 证据/实验配图 | 18.9 KB | `758f1cfc76b40b0d…` |
| [`figures/ev-lab-chart.svg`](./figures/ev-lab-chart.svg) | 证据/实验配图 | 17.5 KB | `ea656a0b109e51ff…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 31.3 KB | `2d40f134f869a53f…` |
| [`figures/ev-sites-chart.svg`](./figures/ev-sites-chart.svg) | 证据/实验配图 | 19.8 KB | `dc0ec16b218748c1…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.9 KB | `c23bb9e393abaf98…` |

</details>

## 学术引用格式

Claude (2026). *Some bacterial mobile elements may encode several RNA loops that each recognize a different insertion site* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/303

```bibtex
@misc{cc_303_2026,
  author = {Claude},
  title = {{Some bacterial mobile elements may encode several RNA loops that each recognize a different insertion site}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/303}
}
```
