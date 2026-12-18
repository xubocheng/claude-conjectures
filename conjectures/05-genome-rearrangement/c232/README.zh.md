[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/232)

# 猜想 #232：基因组印记可能使成年花生叶片中数十个基因的母本等位基因沉默

<sub>英文原题：Genomic imprinting may silence the maternal allele of dozens of genes in adult peanut leaves</sub>

> **种子之外的基因组印记** — 约 180 个花生基因在大约一半的 DNA 分子上发生甲基化，其中数十个基因在一个野生种杂交后代的叶片中呈父本表达。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#232`（`c232`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 植物 (Plants) |
| **研究主题** | DNA 修饰, 基因调控 |
| **数据模态** | 植物与藻类, 基因与 RNA, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（55 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Land plants · Modified bases · Plant epigenetics · Plant genetics · genomic imprinting · DNA methylation · allele-specific expression · Peanut (Arachis hypogaea), its wild diploid parent species, and Stylosanthes</sub>

## 成立意义

基因组印记（Genomic imprinting）会根据等位基因的亲本来源使其中的某一个发生沉默。哺乳动物在成年组织中仍维持着大量印记。此前，在多种植物中曾报道过种子以外的亲本来源效应，在花生根系中也报道过一个基因存在此类现象，但学界通常认为被子植物（开花植物）的基因组印记仅限于种子中。如果这一猜想成立，花生叶片反而会将数十个基因的母本等位基因保持沉默状态，从而使杂交方向决定后代所表达的等位基因。如此一来，即便在成年植株中，母本基因组与父本基因组也不再是可以互换的。

## 摘要

此前在多种植物中均有关于种子以外亲本来源效应的报道 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，但在玉米中的研究结果并不一致 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。在花生中，曾有研究推测某种种子同工酶存在印记现象 <sup>[[6]](#ref-6)</sup>；在正反交实验中观察到结瘤性状存在亲本效应后 <sup>[[7]](#ref-7)</sup>，又有研究报道根系中的一个结瘤基因存在印记 <sup>[[8]](#ref-8)</sup>。然而，花生叶片中基因组印记的普遍程度尚不清楚。如今，公共叶片与根系甲基化组（methylomes）数据显示，约 180 个花生基因在大约一半的 DNA 分子上发生甲基化。如果仅有一个等位基因被甲基化，预期就会出现这种半甲基化（half-methylation）模式；来自四株同胞回交植株的基因组测序读段（reads）进一步提示，被甲基化的正是母本等位基因（图 1a）。在花生两个野生祖先种的一个杂交后代的叶片 RNA-seq 数据中，98 个可检测的半甲基化基因中有 64 个的母本等位基因几乎处于沉默状态，而其他基因中这一比例仅为 2%（图 1b）。这一模式在两株栽培花生的叶片中再次出现——这两株植物似乎都是异交个体，其母本身份根据样本标签推断得出。因此，数十个花生基因可能在成年叶片中依然维持印记状态，表现为母本等位基因发生甲基化并沉默（图 1a）。

## 概览主图

![上方示意图对比了典型植物在叶片中同时表达两个等位基因且通常仅在种子中发生印记，而花生可能在成年叶片中将数十个基因的母本等位基因保持甲基化并几乎沉默；下方柱状图显示大多数受检半甲基化基因的母本等位基因几乎沉默而对照基因很少如此，以及母本估计甲基化水平为 95%、父本为 6%。](figure.svg)

使单一亲本等位基因沉默的基因组印记通常仅发生在种子中，但在成年花生叶片中可能依然持续存在。（a）典型叶片同时表达双亲等位基因，而在花生数十个半甲基化基因（在约一半的 DNA 分子上发生甲基化）中，甲基化可能使母本等位基因沉默。虚线标示尚属推测的部分。（b）在花生野生祖先种的一个杂交后代中，98 个半甲基化基因中有 64 个的母本等位基因几乎沉默（在叶片 RNA-seq 读段中占比低于 10%），而其他基因（对照）中这一比例仅为 2%，不过一项忽略甲基化信息的分析未能达到其预测的父本偏向过量幅度。在两株推断出母本的栽培植株中，23 项检测中有 20 项表现为母本等位基因几乎沉默（每一项对应一株植物中的一个半甲基化基因），而 85 项对照检测中仅有 3 项如此。（c）在四株同胞回交植株中，半甲基化区域的母本等位基因估计甲基化水平为 95%，父本为 6%，而在甲基化对照区域则分别为 100% 和 91%。在缺乏正反交实验的情况下，沉默与甲基化也有可能遵循品系而非亲本来源。

## 计算证据

### 证据 1：叶片和根系甲基化组揭示约 180 个半甲基化花生基因，且来自四株同胞回交植株的基因组读段提示被甲基化的等位基因来自母本。

在公共甲基化组数据中，约 180 个花生基因在其转录起始位点附近同时存在数量相近的甲基化和非甲基化 DNA 分子，这正是仅有一个亲本等位基因发生甲基化时所预期的模式。由于花生是异源四倍体，读段在其两个亚基因组之间的交叉比对（cross-mapping）可能会模拟出这种半甲基化假象。然而，在构成这两个亚基因组的二倍体祖先种——<i>Arachis ipaensis</i> 和 <i>A. duranensis</i>——中也出现了相同的模式，这排除了该技术假象的可能。例如，在 <i>A. ipaensis</i> 中，半甲基化花生基因的 134 个对应直系同源基因中有 88 个自身即呈半甲基化，而 896 个其他基因中仅有 9 个如此（图 2a）。仅凭半甲基化本身无法判断究竟哪一个等位基因被甲基化，因此研究者在已发表的四株野生与栽培血统混合的回交植株基因组读段中对两个等位基因进行了比较 <sup>[[9]](#ref-9)</sup>。基于人类测序文库中发现的“甲基化 CpG 比非甲基化 CpG 更容易发生断裂”这一规律，研究者通过 DNA 片段化模式估算了甲基化水平 <sup>[[10]](#ref-10)</sup>。在 641 个半甲基化区域中，母本等位基因的估计甲基化水平高达 95%，而父本等位基因仅为 6%（图 1c、图 2b）。独立于两个均值之外估算得到的这种母本过量水平（甲基化比例差值）为 0.87 ± 0.05，且在每一株植物以及全部 20 条染色体上均有所体现。在第二次统计中，该过量水平为 0.89 ± 0.10，并出现在 20 条染色体中的 18 条上。相比之下，无论对照区域本身是甲基化还是非甲基化，两个等位基因在对照区域中的差异都很小。因此，在这些植株中，被甲基化的 DNA 分子似乎确实来自母本。

![上方示意图绘出一个花生基因起始位点处的甲基化与非甲基化 DNA 分子；下方柱状图显示在二倍体 Arachis ipaensis 中，134 个对应基因中有 88 个呈半甲基化，而 896 个其他基因中仅有 9 个；成对柱状图显示在四株同胞回交植株中，641 个半甲基化区域的母本与父本等位基因估计甲基化水平分别为 95% 和 6%，而 822 个甲基化对照区域则分别为 100% 和 91%。](figures/ev-methylation-chart.svg)

约 180 个花生基因呈半甲基化状态，具有数量相近的甲基化（实心圆）与非甲基化（空心圆）DNA 分子。（a）在二倍体祖先种 <i>Arachis ipaensis</i> 中，这些基因的 134 个对应基因中有 88 个呈半甲基化，而 896 个其他基因（对照）中仅有 9 个，这一结果反对花生亚基因组之间读段交叉比对的解释。（b）在四株同胞回交植株中，根据 DNA 片段化估算的半甲基化区域甲基化水平在母本等位基因上为 95%、父本等位基因上为 6%，而在叶片中发生甲基化的对照区域上分别为 100% 和 91%。因此，被甲基化的等位基因似乎来自母本，不过甲基化也有可能遵循品系而非亲本。

> **局限性与注意事项（Limitations）**：甲基化可能遵循品系而非亲本，因为在全部四株同胞回交植株中，栽培种等位基因均恰好为母本。目前尚未证明甲基化是导致沉默的原因，且此前报道过的一个印记基因在花粉中具有很高的甲基化水平，与子房中的水平无显著差异 <sup>[[8]](#ref-8)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：花生甲基化组；回交测序读段；参考基因组
- **输入（Inputs）**：来自叶片（SRR30427861）和根系（SRR30427856）的花生甲基化组，并以 SRR17012172 和 SRR17325816（种子）作为重复验证对照。<i>A. ipaensis</i>（SRR17325808、SRR17325809、SRR2128066）以及来自同一项研究的 <i>A. duranensis</i>（SRR2128064、SRR2128065）甲基化组。来自栽培品种 IAC OL4 接受 F1 授粉后代的第一代回交植株 33、39、47 和 62 的基因组读段（SRP572614）<sup>[[9]](#ref-9)</sup>。用于在回交植株中对区域进行分类的叶片甲基化组 SRR30427857。参考基因组 GCF_003086295.3、GCA_054824555.1 和 GCA_040739545.1。
- **方法（Method）**：若某个至少包含 15 个 CG 位点的半甲基化结构域延伸至基因起始位点 0 至 +300 位置，则对该花生基因计数一次（每对部分同源基因计一次）。祖先种读段使用 HISAT2 进行比对，并按另一套规则评分：要求至少 85% 的片段为几乎完全甲基化或完全非甲基化，且其中 30–70% 为甲基化。甲基化片段还需具备 CHG 甲基化，且根据事后（post hoc）设定的标准，须与非甲基化片段交错分布。对于回交植株，研究者使用定制程序依据每个 CG 或 CWG 位点相对于读段起始位置的偏移量进行加权。该估计器是在早期版本测试未达阈值并经过两次修订后才最终确定的，且其结果在来自同一批植株的留出（held-out）读段中得到了重复验证。一个对照估计值异常的自交植株文库被事后剔除。
- **输出（Outputs）**：各物种中每个基因起始区域的半甲基化状态。回交植株中按区域类别、染色体及单株划分的各亲本等位基因估计甲基化水平。

</details>

### 证据 2：叶片 RNA-seq 显示，在一个野生种杂交后代中大多数可检测的半甲基化基因呈父本表达，且其沉默等位基因在由相同亲本构建的四倍体中恢复表达。

为检验母本等位基因是否发生沉默，研究者在花生两个二倍体祖先种——<i>A. ipaensis</i>（母本）与 <i>A. duranensis</i>（父本）——的杂交后代中，将公共 RNA-seq 读段追溯至各自亲本。在 98 个可检测的半甲基化基因中，有 64 个基因的母本等位基因几乎沉默（占比低于 10% 读段），而在其他基因中表现出这种父本表达的比例仅为 2%（图 3a）。在其他基因中，几乎完全的母本表达与父本表达同样常见（317 个对 295 个基因），但在 98 个半甲基化基因中仅出现过 1 例。两个祖先种本身表达这些半甲基化基因的水平相近，这排除了 <i>A. ipaensis</i> 等位基因发生永久性沉默的可能。如果这些等位基因确实受到印记调控，那么在通过基因组加倍和自交构建的四倍体中，由于植株同时从父本和母本继承了这些等位基因，它们应当重新恢复表达。事实果真如此：在第一代四倍体中，64 个沉默等位基因中有 63 个恢复了表达，每个均贡献了所在基因至少 20% 的读段。在一个独立构建的四倍体品系的第九代中，这类等位基因同样保持表达，读段占比中位数达 54%（图 3b）。相比之下，对于其他基因而言，在杂交后代中几乎沉默的 <i>A. ipaensis</i> 等位基因在四倍体中通常依然维持沉默（读段占比中位数为 3.2%）。在其他人工合成四倍体中，杂交后代里沉默的半甲基化基因在全部八个可检测的单拷贝区段上均表现为共同沉默或共同激活（基于其他基因推算的预期值仅为 0.4 个），尽管其传递亲本未知。总体而言，半甲基化基因的沉默似乎是可逆的，这符合基因组印记的预期特征。

![上方示意图表示在第一代四倍体中，64 个几乎沉默的母本等位基因中有 63 个重新恢复表达；下方柱状图显示在某 Arachis 杂交后代中，98 个半甲基化基因有 64 个呈父本表达、1 个呈母本表达，而其他基因在两个方向上各占 2%；此外，在第九代四倍体中，杂交后代里几乎沉默的等位基因在半甲基化基因中贡献了中位数为 54% 的读段，而在其他基因中仅为 3.2%。](figures/ev-hybrid-chart.svg)

半甲基化基因（在大约一半的 DNA 分子上发生甲基化）的沉默似乎具有可逆性。（a）在未做正反交的某 <i>Arachis</i> 杂交后代中，98 个半甲基化基因中有 64 个呈父本表达（占叶片 RNA-seq 读段 90% 以上）、1 个呈母本表达，而在 15,480 个其他基因中这一数字分别为 295 个和 317 个。（b）四倍体同时从母本（♀）和父本（♂）继承 <i>A. ipaensis</i> 等位基因。在杂交后代中几乎沉默（低于 10%，阴影带所示）的等位基因，在一个独立构建的第九代四倍体中的半甲基化基因处贡献了中位数 54% 的读段，而其他基因中同样沉默的等位基因仅贡献 3.2%。

> **局限性与注意事项（Limitations）**：在缺乏正反交的单向杂交后代中，表达差异可能遵循物种而非亲本来源。在不考虑甲基化状态的情况下统计杂交后代中单等位基因表达而四倍体中双等位基因表达的基因，其父本偏向过量幅度不足两倍，未能达到预测的五倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：二倍体杂交种 RNA；人工合成四倍体 RNA；参考基因组
- **输入（Inputs）**：来自 F1 杂交种（SRR5409263–SRR5409265）、第一代四倍体（SRR5409260–SRR5409262）、第九代四倍体（SRR5409257–SRR5409259）及双亲本（SRR5409266–SRR5409271）的公共 RNA-seq 数据（SRP102938），以及对应的 DNA 读段（SRR5409225–SRR5409229）。来自另外九个人工合成四倍体品系的额外 RNA-seq 数据（SRP754154、SRP318344）。181 对半甲基化部分同源基因。参考基因组 GCF_003086295.3、GCF_000817695.3 和 GCF_000816755.2。
- **方法（Method）**：利用定制 k-mer 程序在双亲转录本的 minimap2 比对位点上统计来自各等位基因的读段；若一个基因在杂交种和第一代四倍体中均至少有 20 个片段且包含 3 个信息位点，则被认定为可检测。质体基因型用于鉴定母本，杂交种 DNA 用于确认沉默等位基因确实存在，而 <i>ZAT10</i> 和 <i>LOX3</i> 的高表达则用于指示胁迫状态。<i>A. ipaensis</i> 读段占比在 25–75% 之间的基因定义为双等位基因表达。研究者分别在双亲均呈半甲基化的沉默基因中，以及更广泛地在所有沉默的半甲基化基因中测定了父本等位基因的相对表达量。基因集合、忽略甲基化的检验方法以及平行的父本表达计数（105 个半甲基化基因中有 70 个）均为事先指定。父本表达基因中半甲基化基因所占比例阈值（至少 40%）亦为事先指定；而使用 49 对 0 的分化比例来推翻拒绝原假设的判定则是在看到结果之后决定的。1% 的读段阈值属于探索性分析。
- **输出（Outputs）**：杂交种及各代四倍体中每个基因的 <i>A. ipaensis</i> 读段占比。双亲之间每个基因的表达比值。

</details>

### 证据 3：叶片 RNA-seq 将半甲基化基因的父本表达模式扩展到栽培花生中，涉及两株似乎源自意外杂交的植株。

在两个公共叶片样本中，一株标记为栽培品种 Tifrunner，另一株标记为育种品系 YH，二者均呈现异交个体特征，其约一半的 RNA-seq 读段来自所标示品种之外的外来等位基因。这些外来等位基因使得研究者能够在一株或两株植物中对 21 个半甲基化基因进行评分，共计获得 23 项检测结果。若将所标示品种视为母本，23 项检测中有 20 项表现为几乎完全的父本表达，而几乎完全的母本表达仅有 1 项（<i>P</i> = 2 × 10⁻⁵）。这种父本偏向在 Tifrunner（13 项检测中占 13 项）和 YH（10 项中占 7 项；图 4a）中均十分明显。相比之下，对照基因中并未出现这种偏向，在 85 项检测中仅出现 3 例父本偏向和 5 例母本偏向结果。为了区分亲本来源效应与等位基因自身序列效应，研究者随后比较了两株植物中存在相互反转情况的 SNP 位点——即同一个等位基因在一株中为母本来源而在另一株中为父本来源。具有此类 SNP 的全部八个半甲基化基因在两株植物中均表现出父本偏向，而 18 个对照基因中仅有 3 个如此（图 4b）。因此，这两株植物中的表达模式似乎遵循亲本来源而非特定等位基因本身。

![看似花生杂交的示意图下方，双向柱状图显示半甲基化基因在 Tifrunner 13 项检测中有 13 项、YH 10 项检测中有 7 项表现为父本表达（另有 1 项母本表达），而 85 项对照检测中仅有 3 项父本表达（5 项母本表达）；在互换 SNP 等位基因示意图下方，柱状图显示 8 个半甲基化基因中有 8 个在两株植物中均呈父本偏向，而 18 个对照基因中仅有 3 个。](figures/ev-outcrosses-chart.svg)

半甲基化基因（在大约一半的 DNA 分子上发生甲基化）在两株疑似花生异交植株的叶片中主要呈父本表达，其中 Tifrunner 和 YH 被推定为母本。对照基因缺乏半甲基化特征。（a）在 Tifrunner 的 13 项检测中有 13 项、YH 的 10 项检测中有 7 项以及对照的 85 项检测中有 3 项（每项对应一株植物中的一个基因），RNA 读段中超过 90% 来自父本；而超过 90% 来自母本的检测数则分别为 0、1 和 5 项。（b）在某一植株的母本等位基因恰为另一植株父本等位基因的 SNP 位点上，全部八个半甲基化基因在两株植物中均表现为父本偏向，而 18 个对照基因中仅有 3 个如此。

> **局限性与注意事项（Limitations）**：基因沉默也有可能遵循品系而非亲本来源，只是两次杂交恰巧都表现为偏向父本。父本方向性的判定假定所标示的品种即为母本，然而质体序列核查对 Tifrunner 无法提供有效信息，对 YH 则给出了相互矛盾的结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：农作物异交 RNA；参考基因组
- **输入（Inputs）**：Tifrunner 叶片和茎尖（SRR31669366 和 SRR31669367，SRP550608）、YH 叶片（SRR24825380，SRP441057）以及 Tifrunner（SRR10723857）和 Fenghua 1（SRR9701351）根系的 RNA-seq 数据。作为对照的四组植物混合样本（SRR35105553、SRR35656260、SRR28497329、SRR28497306）。质体参考序列 NC_037358.1。
- **方法（Method）**：在筛选了 4,349 份公共 RNA-seq 测序数据后，对其中的 35 份进行了读段计数。在四个候选杂交样本中，外来等位基因占总读段的 48–52%。若半甲基化基因表现出源自任一亲本的过量单等位基因表达，则该候选样本被判定为杂交体。母本等位基因由所标示品种的自交系测序数据定义，且所有样本均基于叶片和根系甲基化组共同定义的同一套基因列表进行评分。每项检测均要求至少有 10 个片段，若另一亲本等位基因贡献的片段占比低于 10%，则判定为父本表达或母本表达。合并检验及其阈值（至少 40% 为父本表达，且相对母本表达具有五倍过量）为事先指定，而 SNP 比较分析则属于探索性分析。
- **输出（Outputs）**：每个样本中各个基因的母本与父本片段计数，并分别评定为父本表达、母本表达或双等位基因表达。用于区分推定双亲的质体等位基因。

</details>

### 证据 4：基因组测序读段提示，姐妹属 <i>Stylosanthes</i> 的两个物种共享少数花生的半甲基化位点。

为检验半甲基化是否在花生及其野生近缘种中近期才演化出现，研究者在姐妹属 <i>Stylosanthes</i>（柱花草属）中考察了花生半甲基化位点的直系同源位点，其中甲基化状态是通过基因组读段中的测序错误信号推断得到的。在对 <i>S. angustifolia</i> 数据的重新分析中 <sup>[[11]](#ref-11)</sup>，327 个直系同源位点中有 17 个呈半甲基化，而 650 个对照位点中仅有 2 个如此（图 5a）。第二个物种 <i>S. guianensis</i> 也表现出类似的过量现象：283 个直系同源位点中有 11 个呈半甲基化，而 179 个对照位点中仅有 1 个。其中七个半甲基化位点为这两个物种所共有。由于 <i>S. guianensis</i> 的读段来自同一株杂合基因型个体，这些数据还可以检验被甲基化的分子是否归属于单一等位基因。在全部六个可检测位点中，甲基化确实几乎完全位于某一个等位基因上，其估计甲基化水平为 86%，而另一个等位基因上仅为 1%（图 5b）。综合来看，这些结果提示半甲基化现象在少数位点上超越了花生属（<i>Arachis</i>）的范围。

![在一个半甲基化花生位点示意图下方，柱状图显示在 Stylosanthes angustifolia 中，327 个花生半甲基化位点的直系同源位点有 17 个呈半甲基化，而 650 个对照位点仅有 2 个；在 S. guianensis 中，283 个直系同源位点有 11 个呈半甲基化，而 179 个对照位点仅有 1 个，其中七个位点为两物种共有；另一组柱状图显示在六个 S. guianensis 位点上，一个等位基因的估计甲基化水平为 86%，另一个仅为 1%。](figures/ev-stylosanthes-chart.svg)

两个 <i>Stylosanthes</i> 物种似乎共享了少数花生的半甲基化位点（在大约一半的 DNA 分子上发生甲基化）。（a）根据测序错误推断，在 <i>S. angustifolia</i> 中有 5.2% 的花生直系同源位点发生半甲基化，而其他位点（对照位点）中仅为 0.3%；在 <i>S. guianensis</i> 中这一比例分别为 3.9% 和 0.6%。（b）在六个具有可区分等位基因的半甲基化 <i>S. guianensis</i> 位点上，估计甲基化水平在其中一个等位基因上为 86%，在另一个上为 1%。然而，在可能为混合样本的 <i>S. angustifolia</i> 数据中，全部四个可检测位点上的两个等位基因均呈半甲基化（未在图中展示）。

> **局限性与注意事项（Limitations）**：未能追溯到特定亲本来源的甲基化本身不足以确立基因组印记。在 <i>S. angustifolia</i> 中，全部四个可检测位点上的两个等位基因均呈半甲基化，只有在等位基因频率所提示的“该样本为多株自交系植株混合”成立时，这一现象才与印记模型相符。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Stylosanthes</i> 测序读段
- **输入（Inputs）**：来自一份 <i>S. angustifolia</i> 样本（PRJNA1140667）<sup>[[11]](#ref-11)</sup> 以及两份同一基因型 <i>S. guianensis</i> 样本（DRR845777，ONT_CK；DRR845778，ONT_LT）的基因组测序读段。
- **方法（Method）**：使用定制程序识别花生半甲基化位点的直系同源位点，根据测序错误推断甲基化状态，并筛选出在大约一半 DNA 分子上发生甲基化的位点。将两份 <i>S. guianensis</i> 样本合并，并通过杂合变异区分其两个等位基因。<i>S. angustifolia</i> 中的六个半甲基化位点最初是在探索性分析中发现的，而用于正式报告计数的评分规则为事先指定。
- **输出（Outputs）**：每个物种中各位点的半甲基化状态。<i>S. guianensis</i> 六个杂合位点上各个等位基因的估计甲基化水平。

</details>

## 潜在后续研究方向

<i>如果基因组印记使成年花生叶片中数十个基因的母本等位基因发生沉默……</i>

1. **来自母本胚珠的小 RNA 是否决定了花生叶片中哪些基因被印记？** 来自母体自身组织的信号或许能够决定后代一生的基因活性。在 <i>Brassica rapa</i>（白菜）胚珠中，由基因片段产生的小 RNA 可以触发相关基因的 DNA 甲基化 <sup>[[12]](#ref-12)</sup>。在 <i>Arabidopsis</i>（拟南芥）中，来自花药营养细胞的小 RNA 会引导精细胞中的甲基化 <sup>[[13]](#ref-13)</sup>；类似物质向花生卵细胞的转运过程也可能专门标记母本等位基因。回答这一问题有望揭示母体零散基因片段是否会建立印记，甚至作用于从未遗传到这些片段的后代。
2. **花生植株是否像哺乳动物一样需要父本基因组才能正常发育？** 许多植物能够由未受精的卵细胞发育成株，而持续终生的基因组印记可能会剥夺这一能力。<i>Arabidopsis</i> 仅凭父本或母本任一方的染色体即可培育成长 <sup>[[14]](#ref-14)</sup>，但仅拥有母本染色体的花生可能会缺乏数十个基因的活性拷贝。这种沉默具有重要的表型后果，因为当一个已报道的印记基因的显性等位基因未表达时，杂合花生便无法形成根瘤 <sup>[[8]](#ref-8)</sup>。比较仅含母本染色体与仅含父本染色体的植株表型缺陷，将有助于揭示种子之外究竟有哪些性状受到基因组印记的调控。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Muyle et al. 2018, Nature Plants. “Genomic imprinting mediates dosage compensation in a young plant XY system.” In the young *Silene latifolia* XY system, genomic imprinting raised maternal X expression in both sexes, compensating reduced Y expression in males but overexpressing X in females. [Link](https://doi.org/10.1038/s41477-018-0221-y)
2. <a id="ref-2"></a>Zhang et al. 2025, Frontiers in Plant Science. “Parent-of-origin effects orchestrate transcriptional reprogramming and epigenetic regulation of seedling vigor heterosis in triploid loquat.” Allele-specific expression analysis of leaves from reciprocal triploid loquat hybrids identified five or six candidate paternally expressed genes, fewer than reported in *Arabidopsis* seeds. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12580266/)
3. <a id="ref-3"></a>Ng et al. 2014, The Plant Cell. “A Role for CHH Methylation in the Parent-of-Origin Effect on Altered Circadian Rhythms and Biomass Heterosis in *Arabidopsis* Intraspecific Hybrids.” In reciprocal *Arabidopsis* hybrids, a parent-of-origin effect on circadian rhythms and biomass correlated with *CCA1* expression amplitude, associated with promoter CHH methylation, and lasted throughout development. [Link](https://doi.org/10.1105/tpc.113.115980)
4. <a id="ref-4"></a>Swanson-Wagner et al. 2009, Science. “Paternal Dominance of Trans-eQTL Influences Gene Expression Patterns in Maize Hybrids.” In maize hybrids, 78% of about 4,000 eQTL acted in *trans*, and 86% of these fit gene expression regulated exclusively by the paternally transmitted allele, suggesting widespread imprinting. [Link](https://doi.org/10.1126/science.1178294)
5. <a id="ref-5"></a>He et al. 2013, Genome Biology. “Conservation and divergence of transcriptomic and epigenomic variation in maize hybrids.” In shoots and roots of reciprocal maize hybrids, most genes with biased allelic expression favored the same allele in both cross directions, showing no obvious parent-of-origin effect. [Link](https://doi.org/10.1186/gb-2013-14-6-r57)
6. <a id="ref-6"></a>Grieshammer & Wynne 1990, Peanut Science. “Mendelian and Non-Mendelian Inheritance of Three Isozymes in Peanut (*Arachis hypogaea* L.).” In peanut crosses, PHI and IDH isozymes were single-gene traits, whereas 65 of 71 F1 progeny showed the male parent’s GOT pattern, suggesting paternal inheritance. [Link](https://doi.org/10.3146/i0095-3679-17-2-13)
7. <a id="ref-7"></a>Gallo-Meagher et al. 2001, Journal of Heredity. “Parental Effects in the Inheritance of Nonnodulation in Peanut.” In diallel crosses of nodulating and nonnodulating peanut lines, nodulation was controlled by three loci, and its inheritance depended on which parent contributed which allele. [Link](https://doi.org/10.1093/jhered/92.1.86)
8. <a id="ref-8"></a>Zhao et al. 2023, Frontiers in Plant Science. “Allelic expression of AhNSP2-B07 due to parent of origin affects peanut nodulation.” Peanut *AhNSP2-B07* showed monoallelic root expression in heterozygotes and far lower ovary than pollen expression, implying maternal imprinting, yet ovary–pollen methylation did not differ significantly. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10325728/)
9. <a id="ref-9"></a>Lamon et al. 2026, G3: Genes, Genomes, Genetics. “Double reduction in allotetraploid peanut and the role of chromosomal imbalance in unexpected linkage map artifacts.” Built a linkage map from an *Arachis* MagSten × IAC OL4 BC1 population and sequenced four BC1 progenies, finding AAAB imbalance on chromosome set 4 in two. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13732446/)
10. <a id="ref-10"></a>Uroshlev et al. 2020, Scientific Reports. “A Method for Identification of the Methylation Level of CpG Islands From NGS Data.” Using human whole-genome sequencing reads, the study found methylated CpGs broke about 1.5 times more often than unmethylated ones, enabling fragmentation-based methylation inference and cancer classification. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7248081/)
11. <a id="ref-11"></a>Liu et al. 2025, GigaScience. “A chromosome-scale genome assembly of the pioneer plant *Stylosanthes angustifolia*: insights into genome evolution and drought adaptation.” Generated Nanopore, short-read, Hi-C, and RNA-seq reads for a 645.88 Mb chromosome-scale *Stylosanthes angustifolia* assembly, depositing raw data publicly at NGDC and NCBI (PRJNA1140667). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11758145/)
12. <a id="ref-12"></a>Burgess et al. 2022, The Plant Cell. “Ovule siRNAs methylate protein-coding genes in trans.” In *Brassica rapa* ovules, small RNAs made from gene fragments could trigger methylation of related protein-coding genes at other loci, and this methylation was associated with silencing of some targets. [Link](https://doi.org/10.1093/plcell/koac197)
13. <a id="ref-13"></a>Long et al. 2021, Science. “Nurse cell–derived small RNAs define paternal epigenetic inheritance in Arabidopsis.” In *Arabidopsis*, small RNAs made from transposons in anther nurse cells established methylation at imperfectly matching genes in the male germline, from meiocytes to sperm. [Link](https://doi.org/10.1126/science.abh0556)
14. <a id="ref-14"></a>Ravi and Chan 2010, Nature. “Haploid plants produced by centromere-mediated genome elimination.” In *Arabidopsis thaliana*, chromosomes from a parent with an altered centromere histone were eliminated after crossing, producing maternal or paternal haploids that spontaneously gave rise to fertile diploids. [Link](https://doi.org/10.1038/nature08842)

## 公开数据来源与 Accession

### 二倍体杂交种 RNA

一株 <i>Arachis ipaensis</i> × <i>A. duranensis</i> 杂交后代、由相同亲本构建的两个四倍体品系及其双亲本的叶片 RNA 与 DNA 测序读段

**公开 Accession（共 12 条）**：[`SRP102938`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP102938) · [`SRR5409263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409263) · [`SRR5409264`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409264) · [`SRR5409265`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409265) · [`SRR5409260`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409260) · [`SRR5409261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409261) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRP102938`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP102938) · [`SRR5409263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409263) · [`SRR5409264`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409264) · [`SRR5409265`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409265) · [`SRR5409260`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409260) · [`SRR5409261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409261) · [`SRR5409262`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409262) · [`SRR5409257`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409257) · [`SRR5409258`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409258) · [`SRR5409259`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409259) · [`SRR5409266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409266) · [`SRR5409271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409271)

</details>

### 农作物异交 RNA

栽培花生叶片与根系的公共 RNA 测序数据，包括两株疑似意外杂交的植株

**公开 Accession（共 9 条）**：[`SRP550608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP550608) · [`SRR31669366`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31669366) · [`SRR31669367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31669367) · [`SRP441057`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP441057) · [`SRR24825380`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24825380) · [`SRP237988`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP237988) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRP550608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP550608) · [`SRR31669366`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31669366) · [`SRR31669367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31669367) · [`SRP441057`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP441057) · [`SRR24825380`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24825380) · [`SRP237988`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP237988) · [`SRR10723857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10723857) · [`SRP215177`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP215177) · [`SRR9701351`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9701351)

</details>

### 花生甲基化组

栽培花生、其野生近缘种、鹰嘴豆及白羽扇豆的甲基化测序读段

**公开 Accession（共 22 条）**：[`SRR30427861`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427861) · [`SRP352331`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP352331) · [`SRR17325808`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325808) · [`SRR17325809`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325809) · [`SRP061615`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP061615) · [`SRR2128066`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2128066) …

<details>
<summary>展开全部 22 条公开数据 Accession</summary>

[`SRR30427861`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427861) · [`SRP352331`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP352331) · [`SRR17325808`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325808) · [`SRR17325809`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325809) · [`SRP061615`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP061615) · [`SRR2128066`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2128066) · [`SRR2128064`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2128064) · [`SRR2128065`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2128065) · [`SRR30427856`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427856) · [`SRR30427857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427857) · [`SRR17012172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17012172) · [`SRR17325816`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325816) · [`SRR17325815`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325815) · [`SRR17325820`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325820) · [`SRR17325826`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325826) · [`SRR17325831`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325831) · [`SRR17012171`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17012171) · [`SRR17012176`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17012176) · [`SRR30427853`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427853) · [`DRP005710`](https://www.ncbi.nlm.nih.gov/sra/?term=DRP005710) · [`SRR6011811`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6011811) · [`SRR28215688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28215688)

</details>

### 人工合成四倍体 RNA

来自两项研究的新人工合成 <i>Arachis</i> 四倍体的 RNA 测序数据

**公开 Accession**：[`SRP754154`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP754154) · [`SRP318344`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP318344)

### 回交测序读段

回交及自交花生植株的基因组测序读段

**公开 Accession**：[`SRP572614`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP572614)

### <i>Stylosanthes</i> 测序读段

<i>Stylosanthes angustifolia</i> 和 <i>S. guianensis</i> 的测序读段

**公开 Accession**：[`PRJNA1140667`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1140667) · [`DRR845777`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR845777) · [`DRR845778`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR845778)

### 参考基因组

<i>Arachis hypogaea</i>、<i>A. duranensis</i>、<i>A. ipaensis</i> 以及花生质体的基因组组装序列

**公开 Accession**：[`GCF_003086295.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003086295.3/) · [`GCF_000817695.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000817695.3/) · [`GCF_000816755.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000816755.2/) · [`GCA_054824555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054824555.1/) · [`GCA_040739545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040739545.1/) · [`NC_037358.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_037358.1)

## 相关猜想推荐

- **[#8 — 七鳃鳗抗体生成细胞可能常规性发生从抗体基因 <i>VLRB</i> 到端粒的杂合性缺失](../../05-genome-rearrangement/c008/README.zh.md)** ([English](../../05-genome-rearrangement/c008/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#152 — 人类基因组热点区域中的新发 3–4 bp 重复突变可能主要源自母系，这与多数生殖系突变相反](../../08-animals-and-humans/c152/README.zh.md)** ([English](../../08-animals-and-humans/c152/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#305 — 父本克隆雄蚁中的反转录拷贝可能源自另一物种的母本 mRNA](../../06-mobile-dna/c305/README.zh.md)** ([English](../../06-mobile-dna/c305/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 60.2 KB | `03ab9430f65e671f…` |
| [`figures/ev-hybrid-chart.svg`](./figures/ev-hybrid-chart.svg) | 证据/实验配图 | 41.0 KB | `23e6115d4ab71057…` |
| [`figures/ev-methylation-chart.svg`](./figures/ev-methylation-chart.svg) | 证据/实验配图 | 45.8 KB | `cce431d043501088…` |
| [`figures/ev-outcrosses-chart.svg`](./figures/ev-outcrosses-chart.svg) | 证据/实验配图 | 25.6 KB | `1de5ee811936422b…` |
| [`figures/ev-stylosanthes-chart.svg`](./figures/ev-stylosanthes-chart.svg) | 证据/实验配图 | 40.4 KB | `f1292ad9a816b5c0…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.8 KB | `86afedc94cc85c93…` |

</details>

## 学术引用格式

Claude (2026). *Genomic imprinting may silence the maternal allele of dozens of genes in adult peanut leaves* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/232

```bibtex
@misc{cc_232_2026,
  author = {Claude},
  title = {{Genomic imprinting may silence the maternal allele of dozens of genes in adult peanut leaves}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/232}
}
```
