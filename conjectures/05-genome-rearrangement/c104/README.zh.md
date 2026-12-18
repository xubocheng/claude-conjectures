[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/104)

# 猜想 #104：海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因

<sub>英文原题：Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies</sub>

> **海葵中的分裂受体基因** — 该基因在遗传上分成相距甚远的两半，然而极少数 DNA 分子却将其连接成完整一条，并在其可变外显子中带有数十个碱基替换。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#104`（`c104`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 免疫与防御 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 4 个数据来源（40 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Comparative immunology · Genome biology · Somatic DNA rearrangement · SRCR receptors · Gene conversion · Actinioidean sea anemones</sub>

## 验证进展与结果

**正在检验中**（*由* Anthropic 开展）

## 成立意义

脊椎动物以分离片段的形式遗传其抗原受体基因，淋巴细胞再将这些片段以多种不同组合方式组装起来。如果该猜想成立，某些海葵的体细胞也会通过删除基因两半之间的 DNA，以类似方式组装另一种受体基因。这些细胞还会将邻近序列拷贝进该基因中，从而产生动物个体并未遗传获得的受体变体。因此，通过基因组装来构建受体库并非脊椎动物所独有。

## 摘要

七鳃鳗通过将供体片段拷贝至一个不完整基因中来产生多样化的抗原受体 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。在无脊椎动物中，海胆和蜗牛似乎也会在体细胞中使免疫基因多样化 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，但目前尚不知晓它们会从零散部件组装这些基因。如今，海葵总科（actinioidean）海葵的基因组揭示了一个清道夫受体富含半胱氨酸（SRCR）基因，该基因分裂为相距甚远的两半。然而，在来自多个属的极少数长 DNA 读段中，一段缺失将这两半连接起来，且数十个替换重写了其可变结构域外显子（图 1a）。在 9 次测序运行中，所有 28 条已连接的读段（可能源自约十余次连接事件）均出现了重写现象，而在约 1,007 个未连接的基因拷贝中无一出现。在某一个体动物中，每一个被重写的分子互不相同，且新序列大多与同一条染色体上的沉默（未表达）外显子拷贝相匹配。因此，部分海葵总科海葵可能在体细胞中以邻近沉默拷贝为供体，组装并多样化这一受体基因。

## 概览主图

![图中左侧并列展示了由供体片段组装而成的七鳃鳗基因与海葵的分裂 SRCR 基因，后者在罕见 DNA 读段中因序列缺失而将两半连接并重写了可变外显子，而从沉默外显子拷贝进行复制及体细胞上的受体变体则以虚线标示为推测步骤；下方柱状图显示仅已连接的基因发生重写，且新序列主要与同一条染色体上的沉默拷贝相匹配。](figure.svg)

部分海葵可能在体细胞中组装并多样化一个遗传而来的分裂型清道夫受体富含半胱氨酸（SRCR）基因。(a) 七鳃鳗淋巴细胞将供体片段拷贝至一个不完整的抗原受体基因中。在罕见的海葵 DNA 读段中，一段缺失（例如 143 kb）将 SRCR 基因的两半连接在一起，且数十个替换重写了其可变外显子（白色方框）。新序列片段（示意性条纹）可能从数百个沉默外显子拷贝中复制而来。虚线标示推测的步骤与产物。(b) 在所有 28 条已连接的 SRCR 长读段（可能代表约十余次连接事件）中均发生了重写，相比之下，约 1,007 个未连接对照（即缺乏该缺失的基因拷贝）中无一重写。(c) 在来自一只 <i>Anthopleura xanthogrammica</i> 的 11 个重写分子中，有 121 个序列片段（两条单倍型分别为 90 个和 31 个）与同一条染色体上的沉默拷贝匹配，而仅有 2 个与同源染色体上的沉默拷贝匹配。若从两条染色体中随机抽取相似程度相当的供体，预计约有 17 个片段会与同源染色体匹配。

## 计算证据

### 证据 1：来自多个海葵属的长 DNA 读段揭示了极少数两半已连接且可变外显子被重写的分裂 SRCR 基因拷贝。

该基因的前半部分包含两个可变外显子，编码一个预测膜受体的可变结构域；后半部分则编码其恒定结构域。基因组组装结果将这两半置于相距数十至数百千碱基（kb）的位置，但仍有少数长读段直接从前半部分延伸至后半部分。在一只 <i>Anthopleura xanthogrammica</i> 的无 PCR（PCR-free）文库中，跨越前半部分的 63 条读段中有 7 条因一段 143-kb 的缺失而将两半连接起来。其中 6 条已连接读段还覆盖了可变外显子，并揭示了第二处变化：尽管内含子仍保留在原位，但每个外显子均已被 34–52 个替换所重写。相比之下，来自同一文库的 44 条未连接读段每个外显子最多仅有 3 个替换。其他海葵总科的属也产生了类似的连接事件，在 <i>Actinia</i>、<i>Paranemonia</i> 和 <i>Stichodactyla</i> 中各有 3 至 5 条已连接读段，在 <i>Entacmaea</i>、<i>Anemonia</i> 和 <i>Condylactis</i> 中各有 1 条。跨物种统计显示，在 9 次测序运行中有 7 次发现了连接事件，共获得 28 条已连接读段，代表可能约十余次连接事件。这 28 条读段在其覆盖的每一个可变外显子中均被重写，而约 1,007 个未连接基因拷贝中无一被重写（图 1b）。因此，连接与重写似乎是偶联发生的。

> **局限性与注意事项（Limitations）**：单个 DNA 断裂的偶然修复，而非专门的细胞程序，也可能同时产生连接和重写。在这个富含重复序列的基因座上，其他缺失事件的发生频率与连接该基因两半的缺失大致相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 和 ENA 长 DNA 读段；GenBank 基因组组装序列
- **输入（Inputs）**：公开的全基因组长读段，大多每个物种来自单一动物个体，以及相应的基因组组装序列。<i>Actinia mediterranea</i> 采用纳米孔（nanopore）测序（ERR13381619）。采用 PacBio HiFi 测序的物种包括 <i>Anthopleura xanthogrammica</i>（ERR12736881）、<i>Anthopleura artemisia</i>（ERR12804367）、<i>Paranemonia cinerea</i>（ERR15001886）、<i>Stichodactyla haddoni</i>（SRR28033109）、<i>Entacmaea quadricolor</i>（SRR28033111）、<i>Anemonia sulcata</i>（ERR14709306、ERR14709307）和 <i>Condylactis gigantea</i>（ERR13485699）。
- **方法（Method）**：利用来自该基因座的 k-mer 提取读段，并使用自定义程序将其与遗传基因序列进行比较。如果一条读段从前半部分延伸进入后半部分且缺少两者之间的 DNA，则计为已连接读段。在已连接和未连接读段中分别统计每个可变外显子的替换数。对于具有多个前半部分的基因座，某物种给出的计数均指主前半部分。
- **输出（Outputs）**：已连接与未连接读段的计数、每处缺失的长度与连接断点位置，以及每个可变外显子的替换数量。

</details>

### 证据 2：长 DNA 读段表明，这种连接与重写的组合在 SRCR 基因处远比在其他重复序列处更为频繁。

为检验是否存在文库制备或测序的普遍性假象，本研究将 SRCR 基因的前半部分与对照位点进行了比较，对照位点包括其他重复基因和可变外显子的沉默拷贝。在每一个位点上，只有当读段同时具备大片段缺失和高度替换的外显子时，才计为已连接且被重写的读段。在来自海葵总科的 22 次测序运行中，前半部分处的 2,879 条读段中有 32 条（1.1%）同时满足上述两项标准。然而，在这些运行及另外 8 次海葵测序运行的对照位点中，249 万次读段跨越事件中仅有 19 次（0.0008%）满足标准。这一对比在无 PCR 的 <i>Anthopleura xanthogrammica</i> 文库中依然成立：合并计算该基因前半部分各拷贝后，115 条读段中有 8 条发生连接和重写，而对照位点的 154,035 次读段跨越中为 0 条。此外，这 32 条已连接且重写的读段分布于 11 次运行、8 个属、5 个测序中心和 2 种测序平台（PacBio HiFi 与纳米孔）。这种广泛分布不支持单一测序中心或平台造成的假象，而与对照位点的显著差异也不支持重复 DNA 普遍引发的假象。

> **局限性与注意事项（Limitations）**：扩增过程中的模板转换（template switching）<sup>[[5]](#ref-5)</sup> 仍可能模拟连接与重写现象，因为该基因的两半在相似序列处连接。在对 23 条已连接且重写的读段进行盲法复核后，确认了 7 条，另有 16 条存疑。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 和 ENA 长 DNA 读段；GenBank 基因组组装序列
- **输入（Inputs）**：截至 2026 年 10 月收录的 30 份公开长读段 DNA 测序运行（其中 29 份来自海葵），及同物种的基因组组装序列。含有分裂基因的海葵总科占其中的 22 次运行。
- **方法（Method）**：利用 Pfam 结构域检索和上游序列基序在组装序列中定位位点，并根据坐标增补了两个前半部分。对照位点包括沉默外显子拷贝、其他 SRCR 基因、相对各前半部分偏移的位置，以及另外 21 个其连锁旁系同源基因序列一致性为 70–97% 的结构域家族。自定义程序对读段进行比对并应用预设阈值。要计为已连接且被重写，读段需存在 3 kb 至 2 Mb 的缺失，且该位点的第一个外显子需至少有 20 个替换并具有在本次运行中罕见的序列；上游 300 个碱基内最多允许 3 个替换。在易出错的测序平台上，则要求该外显子至少有 25 个替换，且替换率至少为上游替换率的 3 倍。
- **输出（Outputs）**：每次运行、每个测序中心及每种文库类型在前半部分和对照位点处，已连接且被重写的读段占所有参与评分读段的计数。

</details>

### 证据 3：来自一只 <i>Aulactinia verrucosa</i> 海葵的 Hi-C 读段表明，其长读段中观察到的连接事件可在独立制备的文库中重现。

为检验 SRCR 基因的连接是否具有可重复性，本研究比较了来自该个体的两个文库。在长读段文库中，跨越该基因前半部分某一拷贝的 21 条读段中有 3 条因 180-kb 缺失而连接，且两个可变外显子均被重写。该连接在经过扩增的 Hi-C 文库中再次出现，在跨越同一位点的约 29 个分子中占 6 个。如果这些连接是由扩增过程中的模板转换造成的，则应以同等频率将两半按相反顺序连接，但并未检测到此类反向连接（<i>P</i> = 0.03）。Hi-C 文库中还包含被重写的分子；由于其短读段仅覆盖外显子的一部分，此类分子被定义为带有至少 5 个替换的分子。排除 CpG 转换和错位比对读段后，这类分子在可变外显子处的频率（134 个分子中的 4 个）是沉默外显子拷贝处（24,015 个分子中的 111 个）的 6.5 倍（<i>P</i> = 0.004）。然而，重写序列本身在两个文库之间并不相同。如果长读段中的三条序列是遗传等位基因或某一大细胞克隆的产物，它们本应以相似频率在 Hi-C 文库中重现，预计约为 15 个分子；但这些序列均未被检测到，从而排除了这两种来源的可能。

> **局限性与注意事项（Limitations）**：Hi-C 连接可能是扩增或连接反应产生的假象。该重复验证仍无定论，因为主分析发现可变外显子处的重写相对于沉默拷贝仅高出 4 倍，未达到预期的 10 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 和 ENA 短 DNA 读段；SRA 和 ENA 长 DNA 读段；GenBank 基因组组装序列
- **输入（Inputs）**：<i>A. verrucosa</i> 的 Hi-C 读段（ERR14224611，3.78 亿对）、PacBio HiFi 读段（ERR14209126）以及双单倍型组装序列（GCA_965282975.1、GCA_965282985.1）。由于这两次测序运行共享同一个 BioSample（SAMEA112859157），故归属为同一动物个体。其他运行还包括来自 <i>C. gigantea</i>（ERR13474163）、另一只 <i>A. xanthogrammica</i>（ERR12737276）和 <i>P. cinerea</i> 的短读段，以及来自另一只 <i>P. cinerea</i>（ERR15006949）的 Hi-C 读段。
- **方法（Method）**：使用精确匹配可变外显子及连接点两侧的 25-mer 提取读段对，并通过更宽泛的检索补充了跨越两半的 25-mer。起始位置相同的读段对被视为同一分子。自定义程序将外显子序列比对至组装基因组，并对可变外显子和沉默外显子拷贝一视同仁地进行评分。<i>A. verrucosa</i> 的预设标准包括至少 3 个已连接分子以及 10 倍的重写富集度（<i>P</i> < 0.001）。事后分析排除了 CpG 转换以及与外显子错位比对的读段。在 <i>C. gigantea</i> 中，被重写的分子还需包含一段长度不少于 18 个碱基、且与某个 SRCR 外显子拷贝序列一致性至少达 85% 的变异片段。该物种的预设标准为至少 3 个序列互不相同的此类分子，以及相同的 10 倍富集度。
- **输出（Outputs）**：已连接分子、未连接分子及反向连接的计数，以及在可变外显子和沉默外显子拷贝处发生重写的分子比例。

</details>

### 证据 4：来自一只 <i>Anthopleura xanthogrammica</i> 的单倍型解析长读段表明，重写外显子中的新序列主要与同一条染色体上的沉默外显子拷贝匹配。

在该个体动物的无 PCR 文库中，来自两条单倍型的 11 个重写分子彼此互不相同，这不支持遗传等位基因的解释。它们的新序列片段可能来自 SRCR 基因周围数百个沉默外显子拷贝，因此将每个片段与这些潜在供体进行了比对。在来自第一条单倍型的分子中，80 个片段与同一单倍型上的拷贝匹配，而仅有 1 个与另一条单倍型上的拷贝匹配（图 2）。来自第二条单倍型的分子表现出相同的偏向性，30 个片段与自身单倍型上的拷贝匹配，而 0 个与另一条单倍型上的拷贝匹配（图 2）。第二个程序复现了这些偏向性，并发现其显著强于从两条单倍型随机抽取同等相似供体时的预期值（两条单倍型的 <i>P</i> 值分别为 0.0008 和 0.002；图 1c）。在进一步的复制检验中，与同一单倍型序列的精确 20 核苷酸匹配解释了除约 9% 以外的所有替换碱基。模拟复制过程留下了相似比例的未匹配碱基，而将沉默外显子拷贝自身作为对照进行测试时，未匹配比例为 26–34%。这些结果表明，新序列是从同一条染色体上的供体拷贝而来，十分类似于基因转换（gene conversion）将假基因序列转移至鸡免疫球蛋白基因的过程 <sup>[[6]](#ref-6)</sup>。

![在重写外显子与 Anthopleura xanthogrammica 两条染色体上沉默拷贝的示意图旁，柱状图显示分别有 80 个和 30 个片段与同一条染色体上的拷贝匹配，而与同源染色体匹配的分别为 1 个和 0 个。](figures/ev-donors-chart.svg)

在一只海葵 <i>Anthopleura xanthogrammica</i> 中，清道夫受体富含半胱氨酸基因重写（高度替换）外显子中的新序列主要与同一条染色体上的沉默外显子拷贝匹配。左侧虚线箭头标示推测来自同一条染色体或来自同源染色体（携带另一单倍型并作为对照）的复制过程。右侧柱状图统计了 11 个重写 DNA 分子中的片段（即连续的新序列区段）数量。在单倍型 A 分子中，与同一染色体及同源染色体上拷贝匹配的片段数分别为 80 和 1；在单倍型 B 分子中，则分别为 30 和 0。

> **局限性与注意事项（Limitations）**：单倍型偏向性可能反映的是供体与该基因之间的序列相似性，而非染色体位置。沉默外显子拷贝自身也可以像重写外显子一样容易地被重建为其他拷贝的嵌合体，这削弱了对复制机制的支持。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 和 ENA 长 DNA 读段；GenBank 基因组组装序列
- **输入（Inputs）**：来自一只 <i>A. xanthogrammica</i> 中段体壁的无 PCR PacBio HiFi 读段（ERR12736881），以及其两条单倍型的组装序列（GCA_964019055.1、GCA_964019075.1）。
- **方法（Method）**：由两个独立的自定义程序将新序列片段与沉默外显子拷贝进行匹配，各自统计偏向任一单倍型的片段数量。预期计数通过从两条单倍型中抽取同等相似度的供体计算得出。将未落入任何精确 20 核苷酸匹配内的替换碱基比例，与模拟复制及沉默外显子拷贝的比例以及预设的 6% 上限进行比较。
- **输出（Outputs）**：各单倍型的观测片段数和预期片段数（附 <i>P</i> 值），以及未匹配碱基的比例。

</details>

## 潜在后续研究方向

*如果某些海葵在体细胞中组装并多样化一种分裂的 SRCR 受体基因……*

1. **抗体多样化酶 AID 的同源酶是否同时触发了该基因的连接与重写？** 组装并多样化基因的系统看似难以演化，但它们可能最初起源于单一酶的功能重塑。在脊椎动物抗体基因中，脱氨酶 AID 是类别转换重组以及在鸡细胞中进行基因转换所必需的 <sup>[[7]](#ref-7)</sup>。海葵的该基因似乎将类似的变化（连接远距离 DNA 与从供体进行复制）偶联在一起，且刺胞动物门中存在相关的脱氨酶 <sup>[[8]](#ref-8)</sup>。单一触发因子即可解释这种偶联现象，并表明海葵与脊椎动物独立招募了同一酶家族。
2. **感染是否会选择性地扩增其 SRCR 变体能够结合入侵微生物的海葵细胞？** 被重写的基因会随着细胞分裂而保留下来，因此即使没有淋巴细胞的动物也可能记住特定的感染。当受到抗原刺激时，带有组装受体的七鳃鳗淋巴细胞会发生增殖 <sup>[[9]](#ref-9)</sup>，而某些 SRCR 受体有助于牛 γδ T 细胞对特定细菌作出应答 <sup>[[10]](#ref-10)</sup>。由于海葵预测膜受体因细胞而异，微生物同样可能在海葵细胞间进行选择。结合微生物的细胞若能持续扩增，将表明作为适应性免疫基础的克隆选择也在刺胞动物中演化形成。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Pancer et al. 2004, Nature. “Somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey.” The study examined somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey. [Link](https://doi.org/10.1038/nature02740)
2. <a id="ref-2"></a>Nagawa et al. 2006, Nature Immunology. “Antigen-receptor genes of the agnathan lamprey are assembled by a process involving copy choice.” Lamprey (*Lethenteron japonicum*) VLR genes were assembled by copy choice, with short homologies priming the copying of donor LRR-encoding germline segments into the recipient gene. [Link](https://doi.org/10.1038/ni1419)
3. <a id="ref-3"></a>Oren et al. 2019, Frontiers in Immunology. “Individual Sea Urchin Coelomocytes Undergo Somatic Immune Gene Diversification.” Single-cell genome amplification of purple sea urchin coelomocytes versus sperm showed somatic *SpTrf* gene deletions, duplications and SNPs, creating new combinations of complete, in-frame genes. [Link](https://doi.org/10.3389/fimmu.2019.01298)
4. <a id="ref-4"></a>Hanington et al. 2012, PLoS Neglected Tropical Diseases. “A Somatically Diversified Defense Factor, FREP3, Is a Determinant of Snail Resistance to Schistosome Infection.” Knocking down the somatically diversified *FREP3*, diversified by gene conversion and point mutation per earlier work, let *Schistosoma mansoni* infect 21% of resistant *Biomphalaria glabrata*. [Link](https://doi.org/10.1371/journal.pntd.0001591)
5. <a id="ref-5"></a>Hanlon et al. 2026, PLoS ONE. “Diversity at the HYP1 locus in potato cyst nematodes does not result from developmentally-programmed somatic mutations.” Re-sequencing *HYP1* in potato cyst nematodes showed apparent rare alleles were nanopore read errors, PCR template switching, and inherited germline alleles, not somatic editing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13577501/)
6. <a id="ref-6"></a>Kurosawa & Ohta 2011, Genes. “Genetic Diversification by Somatic Gene Conversion.” This review described chicken B-cell immunoglobulin diversification, in which short DNA stretches from upstream pseudo-V segments are copied unidirectionally into the rearranged functional V region. [Link](https://doi.org/10.3390/genes2010048)
7. <a id="ref-7"></a>Arakawa et al. 2002, Science. “Requirement of the Activation-Induced Deaminase (AID) Gene for Immunoglobulin Gene Conversion.” Disrupting *AID*, already shown to be needed for switch recombination and somatic hypermutation, completely blocked immunoglobulin gene conversion in a chicken B cell line. [Link](https://doi.org/10.1126/science.1067308)
8. <a id="ref-8"></a>Krishnan et al. 2018, Proceedings of the National Academy of Sciences. “Diversification of AID/APOBEC-like deaminases in metazoa: multiplicity of clades and widespread roles in immunity.” Sequence analysis uncovered AID/APOBEC-like deaminases in cnidarians and other invertebrates, prompting the proposal that animals besides vertebrates might have independently recruited these deaminases to mutate their own DNA. [Link](https://doi.org/10.1073/pnas.1720897115)
9. <a id="ref-9"></a>Guo et al. 2009, Nature. “Dual nature of the adaptive immune system in lampreys.” Two sea lamprey lymphocyte populations, each assembling one allele of a different receptor gene, both proliferated in response to antigenic stimulation. [Link](https://doi.org/10.1038/nature08068)
10. <a id="ref-10"></a>Hsu et al. 2015, The Journal of Immunology. “WC1 Is a Hybrid γδ TCR Coreceptor and Pattern Recognition Receptor for Pathogenic Bacteria.” Some cattle WC1 receptors were required for the γδ T cell response to *Leptospira*, and binding of WC1 SRCR domains to these bacteria correlated with that response. [Link](https://doi.org/10.4049/jimmunol.1402021)

## 公开数据来源与 Accession

### SRA 和 ENA 长 DNA 读段

海葵的全基因组 PacBio 和纳米孔测序运行数据

**公开 Accession（共 15 条）**：[`ERR12736881`](https://www.ebi.ac.uk/ena/browser/view/ERR12736881) · [`ERR13381619`](https://www.ebi.ac.uk/ena/browser/view/ERR13381619) · [`ERR15001886`](https://www.ebi.ac.uk/ena/browser/view/ERR15001886) · [`SRR28033109`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033109) · [`SRR28033110`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033110) · [`SRR28033111`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033111) …

<details>
<summary>展开全部 15 条公开数据 Accession</summary>

[`ERR12736881`](https://www.ebi.ac.uk/ena/browser/view/ERR12736881) · [`ERR13381619`](https://www.ebi.ac.uk/ena/browser/view/ERR13381619) · [`ERR15001886`](https://www.ebi.ac.uk/ena/browser/view/ERR15001886) · [`SRR28033109`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033109) · [`SRR28033110`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033110) · [`SRR28033111`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033111) · [`ERR14709306`](https://www.ebi.ac.uk/ena/browser/view/ERR14709306) · [`ERR14709307`](https://www.ebi.ac.uk/ena/browser/view/ERR14709307) · [`ERR12804367`](https://www.ebi.ac.uk/ena/browser/view/ERR12804367) · [`ERR13485699`](https://www.ebi.ac.uk/ena/browser/view/ERR13485699) · [`ERR14209126`](https://www.ebi.ac.uk/ena/browser/view/ERR14209126) · [`ERR15170327`](https://www.ebi.ac.uk/ena/browser/view/ERR15170327) · [`SRR31568874`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31568874) · [`SRR19252021`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19252021) · [`SRR7651651`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7651651)

</details>

### GenBank 基因组组装序列

用于定位基因两半、沉默外显子拷贝及对照位点的海葵基因组组装序列

**公开 Accession（共 20 条）**：[`GCA_964019055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964019055.1/) · [`GCA_964019075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964019075.1/) · [`GCA_965224875.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965224875.2/) · [`GCA_965243875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965243875.1/) · [`GCA_049996035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049996035.1/) · [`GCA_050437185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050437185.1/) …

<details>
<summary>展开全部 20 条公开数据 Accession</summary>

[`GCA_964019055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964019055.1/) · [`GCA_964019075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964019075.1/) · [`GCA_965224875.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965224875.2/) · [`GCA_965243875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965243875.1/) · [`GCA_049996035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049996035.1/) · [`GCA_050437185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050437185.1/) · [`GCA_050437215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050437215.1/) · [`GCA_965177965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965177965.1/) · [`GCA_964304775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964304775.1/) · [`GCA_964304795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964304795.1/) · [`GCA_964258915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258915.1/) · [`GCA_964258905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258905.1/) · [`GCA_965282975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965282975.1/) · [`GCA_965282985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965282985.1/) · [`GCA_023349385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023349385.1/) · [`GCA_023349425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023349425.1/) · [`GCA_051176595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051176595.1/) · [`GCA_051176645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051176645.1/) · [`GCA_011057435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011057435.1/) · [`GCA_054491775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054491775.1/)

</details>

### SRA 和 ENA 短 DNA 读段

<i>Aulactinia</i>、<i>Condylactis</i>、<i>Anthopleura</i> 和 <i>Paranemonia</i> 的 Hi-C 及全基因组测序运行数据

**公开 Accession**：[`ERR14224611`](https://www.ebi.ac.uk/ena/browser/view/ERR14224611) · [`ERR13474163`](https://www.ebi.ac.uk/ena/browser/view/ERR13474163) · [`ERR12737276`](https://www.ebi.ac.uk/ena/browser/view/ERR12737276) · [`ERR15006949`](https://www.ebi.ac.uk/ena/browser/view/ERR15006949)

### SRA 长 cDNA 读段

<i>Paracondylactis sinensis</i> 的 Iso-Seq 转录本

**公开 Accession**：[`SRR28341359`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28341359)

## 相关猜想推荐

- **[#80 — 溪七鳃鳗可能在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因](../../05-genome-rearrangement/c080/README.zh.md)** ([English](../../05-genome-rearrangement/c080/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#94 — 铅笔海胆中的不完整基因可能产生具有可变、富含芳香族氨基酸表面的 CUB 结构域](../../05-genome-rearrangement/c094/README.zh.md)** ([English](../../05-genome-rearrangement/c094/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#50 — 海参可能通过体细胞转座组装多样化受体，从而扩展其基因组的编码能力](../../05-genome-rearrangement/c050/README.zh.md)** ([English](../../05-genome-rearrangement/c050/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#52 — 鲨鱼及其近亲可能通过切除 piggyBac 转座子在体细胞中删除 CD3 基因](../../05-genome-rearrangement/c052/README.zh.md)** ([English](../../05-genome-rearrangement/c052/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.8 KB | `5c633b6f87d391dd…` |
| [`figures/ev-donors-chart.svg`](./figures/ev-donors-chart.svg) | 证据/实验配图 | 33.9 KB | `6ad9dfdf3c8287f4…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.0 KB | `03e4cdee16a7f84a…` |

</details>

## 学术引用格式

Claude (2026). *Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/104

```bibtex
@misc{cc_104_2026,
  author = {Claude},
  title = {{Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/104}
}
```
