[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/235)

# 猜想 #235：真螨目螨虫可能在缺乏 DNA 聚合酶 ε 大亚基 POLE1 的情况下复制其基因组

<sub>英文原题：Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε</sub>

> **部分螨虫缺失一种关键聚合酶亚基** — 几乎所有真核生物都具有这种前导链聚合酶，但在尘螨及其真螨目近缘物种的 96 个基因组中，均未发现内源性 <i>POLE1</i>。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#235`（`c235`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 染色体生物学, 基因进化 |
| **数据模态** | 动物, 基因与 RNA, 进化, RNA 测序读段, 基因组, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 8 个数据来源（117 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Replication and repair · Gene loss · DNA replication · Comparative genomics · polymerase epsilon · Dcc1 · gene loss · Acariform mites; ticks, spiders, and parasitiform mites as controls</sub>

## 成立意义

真核生物通常利用聚合酶 ε（polymerase epsilon）复制 DNA 前导链，并利用聚合酶 δ（polymerase delta）复制后随链。聚合酶 ε 在酵母中是必需的，但某些寄生微生物和共生真菌已丢失其部分或全部组分。如果该猜想成立，包括叶螨和尘螨在内的真螨目（acariform）螨虫将成为首个被证实缺失其大亚基的动物，其 DNA 的两条链都将由聚合酶 δ 复制。这些螨虫还需要通过另一种机制来激活复制解旋酶，这意味着即便在动物 DNA 复制的核心机器中，演化也可能对其进行重新布线。

## 摘要

聚合酶 ε（Pol ε）的大亚基 POLE1 包含一个催化半区（catalytic half）和一个非催化半区（noncatalytic half）<sup>[[1]](#ref-1)</sup>。在酵母中，Pol δ 可以作为催化半区较慢的替代者，但激活复制解旋酶仍然需要 Pol ε 的其余部分 <sup>[[2]](#ref-2)</sup>。目前的基因组组装和测序读段（reads）表明，所检测的真螨目螨虫均缺乏可检出的 <i>POLE1</i> 任一半区拷贝（图 1a）。尽管部分样本中含有归因于其他生物的 <i>POLE1</i> 序列，但在 96 个基因组或 202 个 RNA-seq 测序运行（runs）中均未发现内源性基因（图 1b）。相比之下，来自蜱、蜘蛛及其他无脊椎动物的 84 个对照运行中，有 83 个至少包含催化半区的一个片段。这些螨虫同样缺乏可检出的 Pol ε 伴侣蛋白 Dcc1 的内源性转录本，但保留了 Pol δ。因此，真螨目螨虫可能在没有 POLE1 的情况下复制其 DNA，转而使用 Pol δ 复制两条链（图 1a）。

## 概览主图

![基因与复制叉示意图显示在其他动物中 POLE1 为前导链提供 Pol ε，而在真螨目螨虫中未检测到 POLE1，虚线标注的 Pol δ 接管该链；下方柱状图显示几乎所有对照样本均存在 POLE1，而 96 个真螨目基因组和 202 个 RNA-seq 运行中均无内源拷贝，且叶螨中有 8,584 条读段匹配 POLD1 而匹配 POLE1 的读段数为零。](figure.svg)

真螨目螨虫可能在没有聚合酶 ε（Pol ε）大亚基 POLE1 的情况下复制 DNA。（a）在蜱等其他动物中，Pol ε 复制前导链，Pol δ 复制后随链；而在叶螨等真螨目螨虫中，Pol δ 可能同时复制两条链。实线轮廓表示已观测到的特征，虚线轮廓表示推测或未检出的特征。（b）柱状图显示含 <i>POLE1</i> 的样本百分比（对于对照 RNA-seq 运行，则指其催化半区）。在对照样本（蜱、蜘蛛及其他非真螨目无脊椎动物）中，全部 12 个基因组均含有该基因，84 个 RNA-seq 运行中有 83 个至少包含其催化半区的部分序列。在 96 个真螨目基因组和 202 个运行中均未发现内源性拷贝。部分基因组和 25 个运行确实含有 <i>POLE1</i> 序列，但经核查的序列均归因于其他生物。（c）在来自二斑叶螨（<i>Tetranychus urticae</i>）的 2.106 亿条（210.6 million）RNA-seq 读段中，有 8,584 条匹配 Pol δ 基因 <i>POLD1</i>（对照），但没有一条匹配 <i>POLE1</i>。

## 计算证据

### 证据 1：真螨目两个目（order）的基因组组装均缺乏可检出的内源性 <i>POLE1</i>，尽管它们几乎总是含有其他复制基因。

在 96 个真螨目基因组组装中均未发现内源性 <i>POLE1</i>，而来自蜱、蜘蛛和一种鲎的全部 12 个染色体水平组装均编码了全长蛋白及其伴侣蛋白 Dcc1。早期的基因表在部分此类真螨目螨虫中也同样缺少 <i>POLE1</i> <sup>[[3]](#ref-3)</sup>。部分真螨目组装中确实含有 <i>POLE1</i> 序列，但依据最相似同源物和测序深度等证据，经核查的这些序列均归因于寄生虫或其他生物。内源性拷贝仍有可能被随机组装缺口所掩盖，若是如此，其他复制基因也应一并缺失。然而，在 21 个真螨目组装中，这些对照基因几乎总是达到了所选定的 50 bits 比对得分阈值，而内源性 <i>POLE1</i> 和 <i>Dcc1</i> 从未达到（图 2）。另一种可能是 POLE1 已分化得过于遥远而无法被识别，因此研究使用序列谱（sequence profiles）搜寻了其非催化半区和短 C 端尾部。这些序列谱甚至能在亲缘关系遥远的贾第虫（<i>Giardia</i>）中识别出非催化半区（52 bits），但在 12 个真螨目物种的预测蛋白质中仅给出微弱匹配（11–31 bits）。同样，C 端尾部在 78 个组装中仅在 3 个中出现可能匹配（且全部被判定为外源），而类似的 Pol α 尾部（对照）在 75 个组装中均被检出（图 2）。因此，在受检物种中，全长 <i>POLE1</i> 不太可能因随机缺口或序列分化而被隐藏。

![柱状图显示在真螨目螨虫组装的 231 次搜索中其他复制基因至少在 226 次中被检出，而内源性 POLE1 和 Dcc1 均未被检出；78 个组装中有 75 个检出 Pol α 尾部，而可能的 POLE1 尾部仅在 3 个中检出且全部被判定为外源。](figures/ev-genomes-chart.svg)

真螨目螨虫基因组组装缺乏可检出的内源性 <i>POLE1</i>（该基因编码聚合酶 ε 大亚基）。柱状图显示出现匹配的搜索百分比（每个靶标和组装计为一次搜索）。上方：用于控制组装缺口影响的 11 个复制基因在至少 226/231 次搜索中达到 50 bits 的比对得分，而内源性 <i>POLE1</i> 为 0/20（剔除了一个含有微孢子虫拷贝的组装），其伴侣基因 <i>Dcc1</i> 为 0/21。下方：序列谱在 3/78 个组装中检测到可能的 POLE1 C 端尾部（均判定为外源），而类似的 Pol α 尾部（对照）在 75/78 个组装中被检出。

> **局限性与注意事项（Limitations）**：这些基因组组装中有许多是经过污染物过滤的草图 <sup>[[4]](#ref-4)</sup>，有可能遗漏了 <i>POLE1</i>。大多数真螨目物种仍保留了 POLE2，该亚基与 POLE1 结合，并在某些真菌中随 POLE1 一同丢失 <sup>[[5]](#ref-5)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：真螨目基因组组装；对照螨虫基因组组装；UniRef50 与 Pfam-A
- **输入（Inputs）**：在 96 个真螨目基因组中搜寻了 <i>POLE1</i>，并在其中 78 个基因组（76 个物种）中搜寻了其尾部区域。这些基因组未涵盖长须螨（snout mites）、海螨（marine mites）、Sphaerolichida 或古甲螨类（Palaeosomata）。六框翻译（six-frame）普查使用了 38 个物种的 39 个组装，包括 GCF_000239435.1 和 GCA_015350385.1。其他输入数据包括 12 个 UniProt 蛋白质集、UniRef50、Pfam-A 38.2，以及 59 个按门（phylum）级别过滤过污染物的甲螨（moss mite）草图基因组（58 个物种）。对照基因组来自蜱、蜘蛛、一种鲎，以及非真螨目螨虫西方盲走螨（<i>Galendromus occidentalis</i>，GCF_000255335.2）和瓦螨（<i>Varroa</i>）。此外还核查了两个错误标注的组装（GCA_031001835.1、GCA_034699045.1）、来自 <i>Fuscozetes fuscipes</i>（GCA_034702105.1）的一个 <i>Dcc1</i> 重叠群（contig），以及两个尘螨组装中的 <i>POLE1</i> 基因（contig NW_027461524.1；读段 SRR15535177、SRR19446306）的序列来源。
- **方法（Method）**：使用 MMseqs2 和 DIAMOND blastx 对截至 2026 年 11 月公开的组装（包括 <i>Tetranychus urticae</i> 参考基因组 <sup>[[6]](#ref-6)</sup>）进行六框翻译搜索。使用基于 122 个非螯肢动物真核生物构建的 HMMER 谱，在长度至少为 25 个密码子的开放阅读框中搜寻尾部序列，潜在匹配需达到 22 bits。还使用针对孤立非催化半区的序列谱对 40 个组装进行了搜索。根据最相似同源物、读段深度、重现性及密码子使用偏好推断序列来源。RefSeq 中位于簇虫（gregarine）样基因之间的粉尘螨（<i>Dermatophagoides farinae</i>）基因 <i>PolE1</i> 被计为外源基因；两个含有 <i>POLE1</i> 的错误标注组装则被重新归属为一种非真螨目捕食螨和一种跳虫。以 E ≤ 1e−10 且查询覆盖度达 50% 作为检出标准为预先设定，而 50 bits 阈值以及将 <i>T. urticae</i> 中的边缘匹配判定为偶然发生的结论属于事后分析（post hoc）。
- **输出（Outputs）**：记录每个组装中每个基因的最佳 bit 得分和查询覆盖度；记录每个受检 <i>POLE1</i> 重叠群的可能来源及其相对于 <i>POLD1</i> 和 <i>POLA1</i> 的测序深度。

</details>

### 证据 2：独立于任何基因组组装搜寻的 76 个真螨目物种 RNA-seq 数据同样缺乏可检出的内源性 <i>POLE1</i> 和 <i>Dcc1</i>。

由于基因组组装可能会遗漏基因，研究也在无参考基因组组装的转录本中搜寻了 <i>POLE1</i>。来自非真螨目螨虫、蜱和其他无脊椎动物的全部 84 个对照运行均含有该基因的至少一部分，其中 83 个含有其催化半区的部分序列。相比之下，202 个真螨目运行中仅有 25 个含有任何 <i>POLE1</i> 序列，且全部归因于其他生物（图 3）。<i>Dcc1</i> 呈现类似模式，出现在 71 个对照运行中，但在真螨目中仅出现在 2 个运行中，且这 2 个运行均含有来自非真螨目捕食螨的序列。对一种尘螨和一种叶螨原始读段的搜索也未发现内源性 <i>POLE1</i>。在叶螨中，有 8,584 条读段匹配 Pol δ 基因 <i>POLD1</i>，但没有一条匹配 <i>POLE1</i>（图 1c）（相比之下，两个对照螨虫样本分别为 424 对 63 和 241 对 75）。这些基于序列的搜索仍可能漏掉短而高度分化的残余片段，因此研究还搜寻了真螨目蛋白质的预测结构。该结构搜索足够灵敏，能够在约 20% 序列一致性下识别出另一聚合酶亚基 POLD3（在 12 个蛋白质集中的 4 个内检出）。然而，它在 POLE1 方面唯一发现的只是在一个较早的尘螨蛋白质集中可能属于外源的催化半区。因此，转录本结果与基因组组装一致，而结构搜索结果则不支持存在短残余片段。

![两幅柱状图显示全部 84 个对照 RNA-seq 运行均含 POLE1、71 个含 Dcc1，但在 202 个真螨目螨虫运行中两者均无内源拷贝，其中分别有 25 个含 POLE1 和 2 个含 Dcc1 均被判定为外源。](figures/ev-rna-chart.svg)

无参考基因组组装的真螨目螨虫 RNA-seq 数据缺乏可检出的内源性 <i>POLE1</i> 和 <i>Dcc1</i>。柱状图显示含有编码 DNA 聚合酶 ε 大亚基的 <i>POLE1</i> 任一部分（左）或 <i>Dcc1</i>（右）的运行百分比。在来自对照无脊椎动物（非真螨目螨虫、蜱、蜘蛛等）的 84 个运行中，所有运行均含 <i>POLE1</i>，71 个含 <i>Dcc1</i>（不区分来源统计）。在 202 个真螨目运行中，25 个含 <i>POLE1</i>、2 个含 <i>Dcc1</i>，但所有这些序列均被判定为外源（归因于其他生物）。

> **局限性与注意事项（Limitations）**：内源性 <i>POLE1</i> 序列可能被遗漏或误判为污染。在 4 个无爪螨（<i>Blomia</i>）测序项目中有 2 个反复出现同一 <i>POLE1</i> 尾部序列，但仅因其 DNA 测序运行中几乎不含或完全不含该序列而被判定为外源。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 运行重叠群；原始读段运行；AlphaFold DB 真螨目模型
- **输入（Inputs）**：Logan v1.2 重叠群来自 238 个真螨目运行（202 个有效运行，涵盖 76 个物种和 127 个 BioProject）和 128 个对照运行（84 个有效运行，涵盖 32 个物种）。对照物种包括非真螨目（寄螨目，parasitiform）螨虫、蜱、蜘蛛、其他螯肢动物、昆虫、一种水蚤以及缓步动物。原始读段来自二斑叶螨（<i>Tetranychus urticae</i>，2.106 亿条读段；SRR30944856、SRR26668142）、屋尘螨（<i>Dermatophagoides pteronyssinus</i>，1.224 亿条读段；SRR27980644、SRR32627771）以及两个对照样本（各 2,000 万条读段；SRR29686341、SRR28880402）。第二个对照在数据库中登记为 <i>Varroa</i>，但其 <i>POLE1</i> 读段与 <i>Stratiolaelaps</i> 最接近。结构搜索使用了分属 12 个集合的 129,866 个 AlphaFold DB 模型（11 个真螨目蛋白质组和 1 个混合集合）。
- **方法（Method）**：使用自定义程序对翻译后的重叠群进行搜索，主要采用人源查询序列。人源 POLE1 被拆分为催化半区（第 1–1200 位残基）、非催化半区（1201–2000）和尾部（2001–2286），命中要求 E ≤ 1e−5 且得分比 POLD1、POLA1 和 REV3L 高出至少 10 bits。若某运行对 POLD1、POLA1 和 MCM2 的覆盖度均达到 50%，则判定为有效运行（informative）。序列来源依据最相似同源物（UniRef100、NCBI NR）、重现性和测序深度推断。使用 384 条模拟尾部序列及两个对照片段（POLA1 尾部和 POLD3 N 端）评估灵敏度。对编码至少两个 POLE1 7-mer 的原始读段使用 BLASTX 进行核验，并基于 7-mer 对 <i>POLD1</i> 读段进行计数。利用 Foldseek 将 POLE1 的三个部分与 AlphaFold DB 模型进行比对。重叠群筛选标准为预先设定，而 <i>Blomia</i> 的 DNA 深度比较属于探索性分析。
- **输出（Outputs）**：记录每个运行的基因检出情况、查询覆盖度和原始读段计数；记录每个 <i>POLE1</i> 重叠群的深度与可能来源，并记录各序列一致性水平下模拟尾部的检出情况。

</details>

### 证据 3：来自真螨目两个目的未过滤 DNA 测序运行同样缺乏可检出的内源性 <i>POLE1</i>，这反对了其在基因组组装或过滤过程中被剔除的可能。

研究搜寻了原始 DNA 读段，因为它们应当保留组装过程中可能被遗漏的基因。在全部 11 个对照样本（非真螨目螨虫、蜱和其他螯肢动物）中均发现了内源性 <i>POLE1</i> 的催化半区，但在 34 个真螨目物种中均未发现。在另一项独立搜索中，156 个真螨目运行中有 70 个运行的未过滤重叠群确实含有 <i>POLE1</i> 序列，但经核查的序列均归因于其他生物。内源性拷贝的测序深度理应与螨虫自身的 Pol δ 基因 <i>POLD1</i> 大致相当，然而这 360 个 <i>POLE1</i> 重叠群通常仅达到该深度的一小部分（<i>POLE1</i> 与 <i>POLD1</i> 深度比值的中位数为 0.0545）。最强的候选序列出现在甲螨 <i>Fuscozetes fuscipes</i> 中，其深度接近预期水平（比值为 0.86），但在其他方面呈现外源特征：它与真菌的匹配度略高于任何动物，且位于一条 GC 含量偏高、分布着无内含子开放阅读框的重叠群上。此外，该样本中似乎含有真菌，因为 68 个通用基因中有 66 个存在第二个拷贝（通常为真菌来源），其深度在该重叠群深度的两倍以内，GC 比例差值在 0.06 以内。因此，即便是这一最强候选序列也似乎来自其他生物。

> **局限性与注意事项（Limitations）**：内源性 <i>POLE1</i> 有可能隐藏在尚未溯源的重叠群中。此外，短读段搜索仅覆盖了该基因的催化半区（酵母可丢失该区域），而未覆盖非催化半区（酵母所必需的区域）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 运行重叠群；原始读段运行；特定命名螨虫运行；原始 DNA 读段运行
- **输入（Inputs）**：Logan v1.2 重叠群来自 228 个真螨目 DNA 运行（156 个有效运行，按标注共 117 个物种）。逐个核查的运行包括 SRR22812167（<i>Fuscozetes</i>）、SRR33927369（<i>Aculops</i>）、SRR17308057 与 SRR8453802（<i>Atropacarus</i>）、SRR13742053（<i>Blomia</i>），以及 SRR22764661 与 ERR15978952（<i>Nothrus</i>）。原始 DNA 读段来自 34 个可检出 <i>POLD1</i> 的真螨目物种和 11 个对照样本（非真螨目螨虫、蜱、蜘蛛、一种蝎子以及鲎）。
- **方法（Method）**：每个物种最多选取 4 个运行的重叠群，使用与 RNA-seq 重叠群相同的自定义程序、查询序列和判定标准进行搜索。依据最相似同源物（10 bits 优势差值）、重现性、密码子第三位 GC 含量以及相对于 <i>POLD1</i> 和 <i>POLA1</i> 的深度推断来源。将原始读段与非螨虫蛋白的 9 残基肽段进行匹配。每个物种需至少有 30 条 <i>POLD1</i> 读段；若 <i>POLE1</i> 读段比例达到对照预期速率的四分之一，则计为内源性，除非其与非螨虫生物的序列一致性至少达到 70%。该项对 32 个物种进行分类的分析采用盲法实施，不过其阈值是在已知其他分析结果的情况下设定的。对其余两个物种（<i>Nothrus palustris</i> 和 <i>Platynothrus peltifer</i>）的分类检验、深度比较以及 <i>Fuscozetes</i> 来源归因属于探索性分析。
- **输出（Outputs）**：记录每个运行中的 <i>POLE1</i> 重叠群及其深度，并对经核查的重叠群记录其可能来源。

</details>

### 证据 4：在 888 个动物基因集的 TrEMBL 蛋白质注释中，仅真螨目螨虫同时缺乏内源性 POLE1 及其两个伴侣蛋白。

由于注释缺口可能会模拟节肢动物中发生的真实基因丢失 <sup>[[7]](#ref-7)</sup>，研究将真螨目基因集与其他动物基因集进行了比较。在 7 个真螨目基因集中，仅 1 个来自尘螨的基因集含有 POLE1 条目，且这些条目归因于其他生物。所有 7 个真螨目基因集还均缺少 Dcc1 和 Ctf8 的注释，这两者是结合 Pol ε 的滑动钳加载复合体（clamp loader）的两个亚基（图 4）。相比之下，来自螨虫最近亲缘类群（其他螯肢动物）的全部 15 个基因集均注释了 POLE1 和 Dcc1。在 881 个非真螨目基因集中确实存在个别注释缺口，其中 4.8% 缺少 POLE1 条目。然而，这 881 个基因集中没有任何一个同时缺少 POLE1、Dcc1 和 Ctf8（95% 置信上限为 0.4% 的基因集；图 4）。因此，这一对比为排除“常规注释缺口导致真螨目模式”的解释提供了较弱的证据。

![示意图以实线绘制其他动物中的 POLE1、Dcc1 和 Ctf8，并以虚线绘制真螨目螨虫中的对应蛋白；旁侧柱状图显示 881 个对照基因集中有 4.8% 缺少 POLE1 条目且无一同时缺少三者，而全部 7 个真螨目基因集均缺少这三者的内源性条目。](figures/ev-labels-chart.svg)

在 TrEMBL 数据库的动物基因集中比较 DNA 聚合酶 ε 大亚基 POLE1 及其伴侣蛋白 Dcc1 和 Ctf8 的注释情况。图形表示常见模式，尽管 Ctf8 在对照组（非真螨目动物）中也常未被注释。柱状图显示 881 个对照基因集（上方）中有 42 个缺少 POLE1，且没有一个同时缺少全部三种蛋白。全部 7 个真螨目螨虫基因集（下方）均缺少这三种蛋白（已排除其中 1 个基因集中归因于其他生物的 POLE1 条目）。这一对比针对“常规注释缺口”仅提供了较弱的反对证据，因为在 Ensembl 数据库的 374 个非真螨目基因集中，常规注释缺口也在 2 个基因集中产生了相同模式。

> **局限性与注意事项（Limitations）**：仅凭注释缺失并不足以确立基因丢失。在另一数据库中，注释缺口在 374 个非真螨目基因集的 2 个中产生了相同模式，其中包括 1 个基因组实际上编码了 POLE1 和 Dcc1 的蜱基因集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt TrEMBL 基因集
- **输入（Inputs）**：UniProt TrEMBL 提供了 1,313 个至少包含 8,000 个条目的动物基因集，其中 888 个为有效基因集（7 个来自真螨目螨虫，15 个来自其他螯肢动物，866 个来自其他动物）。两个尘螨条目为 A0A6P6YC66 和 A0A6P6Y4D8（<i>Dermatophagoides pteronyssinus</i>）。Ensembl Metazoa 提供了用于独立核查的 374 个非真螨目基因集。
- **方法（Method）**：使用自定义程序对每个基因集现有的 Pfam 注释进行评分。若六个对照复制蛋白（CDC45、Pol α、PCNA、MCM2、一个 GINS 亚基以及引物酶大亚基）均已注释，则该基因集判定为有效。若注释了两个 POLE1 特异性结构域（DUF1744 或 POL2_thumb）中的任意一个，即计为存在 POLE1；Dcc1 和 Ctf8 则依据其家族注释进行计数。
- **输出（Outputs）**：记录每个基因集中各项注释的存在情况，并按分类群统计单独或同时缺少相应注释的基因集数量。

</details>

## 潜在后续研究方向

<i>如果真螨目螨虫在没有 DNA 聚合酶 ε 大亚基 POLE1 的情况下复制其基因组……</i>

1. **残存的亚基 POLE2 是否更换了结合伴侣，从而将聚合酶 δ 锚定到复制解旋酶上？** 一个在原酶系消失后仍存留的亚基，能够揭示演化如何重新布线细胞的核心机器。大多数真螨目物种保留了 POLE1 的伴侣蛋白 POLE2，而在体外实验中，其酵母同源蛋白协助聚合酶 ε（而非聚合酶 δ）与解旋酶协同工作 <sup>[[8]](#ref-8)</sup>。新演化出的相互作用界面可能使 POLE2 将聚合酶 δ 与 DNA 解旋偶联起来，这与古菌 <i>Thermococcus kodakarensis</i> 通过解旋酶结合亚基锚定自身聚合酶 <sup>[[9]](#ref-9)</sup> 的机制颇为相似。解答这一问题将揭示螨虫是否重新构建了一种专职的前导链聚合酶，抑或仅保留 POLE2 用于启动复制。
2. **这些螨虫是否利用聚合酶 δ 将旧组蛋白传递至两条新生 DNA 链？** 改变 DNA 的复制方式也可能改变细胞传递表观遗传记忆的方式。在芽殖酵母中，两个聚合酶 ε 亚基协助将带有修饰的旧组蛋白提供给前导链 <sup>[[10]](#ref-10)</sup>，而一个聚合酶 δ 亚基负责向后随链提供 <sup>[[11]](#ref-11)</sup>。在缺乏 POLE1 的情况下，前导链传递途径将失去常规锚定点，从而面临旧组蛋白分配不均的风险——在解旋酶突变的哺乳动物胚胎干细胞中，这种情况会破坏此类表观遗传记忆 <sup>[[12]](#ref-12)</sup>。由于缺乏常规的前导链聚合酶，这些螨虫有望揭示组蛋白的传递究竟跟随聚合酶还是跟随特定的 DNA 链。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Kazlauskas et al. 2020, Nucleic Acids Research. “Diversity and evolution of B-family DNA polymerases.” All *Entamoeba* and some microsporidia lacked PolEpsilon entirely or its inactive C-terminal half, and their PolAlpha C-terminal domains resembled PolEpsilon’s. [Link](https://doi.org/10.1093/nar/gkaa760)
2. <a id="ref-2"></a>Yeeles et al. 2017, Molecular Cell. “How the Eukaryotic Replisome Achieves Rapid and Efficient DNA Replication.” In reconstituted yeast replisomes, Pol ε was required for CMG activation, and Pol δ-catalyzed leading-strand synthesis with Pol ε lacking its catalytic domain was over threefold slower. [Link](https://doi.org/10.1016/j.molcel.2016.11.017)
3. <a id="ref-3"></a>Greenhalgh et al. 2020, eLife. “Genome streamlining in a minute herbivore that manipulates its host plant.” Of 390 orthogroups containing *Drosophila* essential genes, 48 lacked members across Acariformes, including *Aculops lycopersici* and *Tetranychus urticae*, and 21 were absent only in *A. lycopersici*. [Link](https://doi.org/10.7554/elife.56689)
4. <a id="ref-4"></a>Collins et al. 2023, Communications Biology. “The MetaInvert soil invertebrate genome resource provides insights into below-ground biodiversity and evolution.” Across 54 oribatid mite drafts, 97 core metazoan genes went undetected, suggesting early losses; drafts retained only target-phylum and unassigned contigs. [Link](https://doi.org/10.1038/s42003-023-05621-4)
5. <a id="ref-5"></a>Dallaire et al. 2025, bioRxiv. “Reductive evolution of the DNA replication machinery in endosymbiotic fungi.” Glomeraceae arbuscular mycorrhizal fungi lost leading-strand replisome polymerase complexes, catalytic and noncatalytic subunits together, for about 360 My, with *Rhizophagus irregularis* cycling only in symbiosis. [Link](https://doi.org/10.1101/2025.09.02.673565)
6. <a id="ref-6"></a>Grbić et al. 2011, Nature. “The genome of *Tetranychus urticae* reveals herbivorous pest adaptations.” Presented the completely sequenced and annotated 90-Mb *Tetranychus urticae* genome, the first complete chelicerate genome, revealing detoxification and polyphagy-associated gene families. [Link](https://doi.org/10.1038/nature10640)
7. <a id="ref-7"></a>Thomas et al. 2020, Genome Biology. “Gene content evolution in the arthropods.” Across 76 arthropod genomes and 38,195 orthogroups, gene family gains and losses occurred at fairly stable rates, with emergent families at insect and lepidopteran origins. [Link](https://doi.org/10.1186/s13059-019-1925-7)
8. <a id="ref-8"></a>Langston et al. 2014, Proceedings of the National Academy of Sciences. “CMG helicase and DNA polymerase ε form a functional 15-subunit holoenzyme for eukaryotic leading-strand DNA replication.” With purified yeast proteins, the POLE2 counterpart Dpb2, which binds the helicase, allowed stable helicase-dependent synthesis by polymerase ε but gave polymerase δ no such help. [Link](https://doi.org/10.1073/pnas.1418334111)
9. <a id="ref-9"></a>Oki et al. 2021, Nucleic Acids Research. “Family D DNA polymerase interacts with GINS to promote CMG-helicase in the archaeal replisome.” In *Thermococcus kodakarensis*, two copies of polymerase D attached to the helicase component GINS through their DP1 subunits, a type of link reported as conserved in eukaryotes. [Link](https://doi.org/10.1093/nar/gkab799)
10. <a id="ref-10"></a>Karri et al. 2024, Nucleic Acids Research. “Defective transfer of parental histone decreases frequency of homologous recombination by increasing free histone pools in budding yeast.” In budding yeast, parental histone transfer to the leading strand involved the polymerase ε subunits Dpb3 and Dpb4 and appeared independent of transfer to the lagging strand. [Link](https://doi.org/10.1093/nar/gkae205)
11. <a id="ref-11"></a>Tian et al. 2024, Proceedings of the National Academy of Sciences. “DNA polymerase delta governs parental histone transfer to DNA replication lagging strand.” The polymerase δ subunit Pol32 bound histones and mediated their transfer to the lagging strand, and its deletion sent parental histones predominantly to the leading strand. [Link](https://doi.org/10.1073/pnas.2400610121)
12. <a id="ref-12"></a>Wenger et al. 2023, Nature Genetics. “Symmetric inheritance of parental histones governs epigenome maintenance and embryonic stem cell identity.” In mammalian embryonic stem cells with mutant MCM2, asymmetric segregation of parental histones compromised the inheritance of histone modifications, and developmental competence was diminished. [Link](https://doi.org/10.1038/s41588-023-01476-x)

## 公开数据来源与 Accession

### 真螨目基因组组装

进行六框翻译搜索的 38 个真螨目螨虫物种中 36 个物种的公开基因组组装（除疥螨 <i>Sarcoptes scabiei</i> 和粉尘螨 <i>Dermatophagoides farinae</i> 之外的全部物种）

**公开 Accession（共 36 条）**：[`GCA_003076615.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003076615.3/) · [`GCA_905397405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905397405.1/) · [`GCF_000239435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000239435.1/) · [`GCA_003675995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003675995.1/) · [`GCA_002135145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002135145.1/) · [`GCA_029204025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029204025.1/) …

<details>
<summary>展开全部 36 条公开数据 Accession</summary>

[`GCA_003076615.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003076615.3/) · [`GCA_905397405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905397405.1/) · [`GCF_000239435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000239435.1/) · [`GCA_003675995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003675995.1/) · [`GCA_002135145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002135145.1/) · [`GCA_029204025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029204025.1/) · [`GCA_021730765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021730765.1/) · [`GCF_028296485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028296485.1/) · [`GCF_014898815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014898815.1/) · [`GCF_050580445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_050580445.1/) · [`GCA_022750525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022750525.1/) · [`GCA_019968535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019968535.1/) · [`GCA_905368565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905368565.1/) · [`GCA_015350385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015350385.1/) · [`GCA_022876805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022876805.1/) · [`GCA_040055235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040055235.1/) · [`GCA_000988845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000988845.1/) · [`GCA_000988905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000988905.1/) · [`GCA_003675905.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003675905.2/) · [`GCA_051106175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051106175.1/) · [`GCA_050580425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050580425.1/) · [`GCA_051106155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051106155.1/) · [`GCA_023373905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023373905.1/) · [`GCA_023170135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023170135.1/) · [`GCA_051403075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051403075.1/) · [`GCA_048013815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048013815.1/) · [`GCA_003956705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003956705.1/) · [`GCA_013372475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013372475.1/) · [`GCA_049115135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049115135.1/) · [`GCA_036759885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036759885.1/) · [`GCA_028476895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028476895.1/) · [`GCA_032467915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032467915.1/) · [`GCA_964342145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964342145.1/) · [`GCA_025882695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025882695.1/) · [`GCA_025170145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025170145.1/) · [`GCA_034698365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034698365.1/)

</details>

### 对照螨虫基因组组装

西方盲走螨（<i>Galendromus occidentalis</i>）基因组以及归档于家甜食螨（<i>Lepidoglyphus destructor</i>）名下的一个植绥螨科基因组

**公开 Accession**：[`GCF_000255335.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000255335.2/) · [`GCA_031001835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031001835.1/)

### Logan 运行重叠群

来自 SRA、ENA 和 DDBJ 公开数据库的螨虫及螯肢动物对照样本 RNA 与 DNA 测序运行的无参组装重叠群

### 原始读段运行

二斑叶螨（<i>Tetranychus urticae</i>）、屋尘螨（<i>Dermatophagoides pteronyssinus</i>）以及两个寄螨目对照样本的 RNA 测序运行（每个对照 2,000 万条读段）

**公开 Accession**：[`SRR30944856`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30944856) · [`SRR26668142`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26668142) · [`SRR27980644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27980644) · [`SRR32627771`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32627771) · [`SRR29686341`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29686341) · [`SRR28880402`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28880402)

### AlphaFold DB 真螨目模型

使用 Foldseek 搜索的真螨目蛋白质 AlphaFold DB 结构模型（129,866 个模型）

### 特定命名螨虫运行

含有其他生物 <i>POLE1</i>、<i>Blomia</i> 尾部序列或开放 <i>Ctf8</i> 命中结果的螨虫 RNA 与 DNA 测序运行，以及缺乏这些序列的对照运行

**公开 Accession（共 17 条）**：[`PRJNA702011`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA702011) · [`SRR13742053`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13742053) · [`SRR26067960`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26067960) · [`SRR11560400`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11560400) · [`SRR26067961`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26067961) · [`SRR22812167`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22812167) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`PRJNA702011`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA702011) · [`SRR13742053`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13742053) · [`SRR26067960`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26067960) · [`SRR11560400`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11560400) · [`SRR26067961`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26067961) · [`SRR22812167`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22812167) · [`SRR33927369`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33927369) · [`SRR21762743`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21762743) · [`SRR17308057`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17308057) · [`SRR8453802`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8453802) · [`SRR15533141`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15533141) · [`SRR26331722`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26331722) · [`SRR18036331`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18036331) · [`SRR32966884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32966884) · [`SRR21659844`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21659844) · [`SRR22764661`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764661) · [`ERR15978952`](https://www.ebi.ac.uk/ena/browser/view/ERR15978952)

</details>

### 原始 DNA 读段运行

归档于 35 个真螨目物种名下的 DNA 测序运行（34 个有效；SRR2175485 虽归档于 <i>Halotydeus destructor</i> 名下，但实际来自芽孢杆菌 <i>Bacillus</i> 基因组项目，不含 <i>POLD1</i> 读段，未予计入）以及 11 个完成原始读段计数的对照样本，并包含 <i>Platynothrus peltifer</i> 和 <i>Nothrus palustris</i> 的第二个样本

**公开 Accession（共 54 条）**：[`SRR30666556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30666556) · [`SRR23341998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23341998) · [`SRR23622211`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23622211) · [`SRR9323028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9323028) · [`SRR31118780`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31118780) · [`SRR10854645`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10854645) …

<details>
<summary>展开全部 54 条公开数据 Accession</summary>

[`SRR30666556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30666556) · [`SRR23341998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23341998) · [`SRR23622211`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23622211) · [`SRR9323028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9323028) · [`SRR31118780`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31118780) · [`SRR10854645`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10854645) · [`SRR5313423`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5313423) · [`SRR5311039`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5311039) · [`SRR2175485`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2175485) · [`SRR7825318`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7825318) · [`SRR15410508`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15410508) · [`SRR12261230`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12261230) · [`SRR35262161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35262161) · [`SRR30894732`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30894732) · [`SRR30894669`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30894669) · [`SRR30894750`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30894750) · [`SRR35262127`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35262127) · [`SRR13236589`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13236589) · [`SRR23097372`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23097372) · [`SRR22764700`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764700) · [`SRR7617918`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7617918) · [`SRR5000706`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5000706) · [`SRR13742053`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13742053) · [`SRR28415498`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28415498) · [`SRR33763638`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33763638) · [`SRR11566245`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11566245) · [`SRR22764636`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764636) · [`SRR22764661`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764661) · [`SRR22812177`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22812177) · [`SRR32215492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32215492) · [`SRR32215493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32215493) · [`SRR8453797`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8453797) · [`SRR21208378`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21208378) · [`SRR22764701`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764701) · [`SRR13837415`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13837415) · [`ERR14150121`](https://www.ebi.ac.uk/ena/browser/view/ERR14150121) · [`DRR209118`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR209118) · [`DRR292370`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR292370) · [`DRR209102`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR209102) · [`SRR24400925`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24400925) · [`SRR29674251`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29674251) · [`SRR19894970`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19894970) · [`SRR19894967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19894967) · [`SRR34134218`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34134218) · [`SRR1177033`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1177033) · [`SRR1177038`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1177038) · [`SRR891580`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR891580) · [`DRR054563`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR054563) · [`SRR15403652`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15403652) · [`SRR786943`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR786943) · [`SRR1209305`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1209305) · [`SRR7239290`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7239290) · [`SRR25621808`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25621808) · [`ERR15978952`](https://www.ebi.ac.uk/ena/browser/view/ERR15978952)

</details>

### UniProt TrEMBL 基因集

带有 Pfam 注释的动物基因集，包含此后已从 UniProt 移除的两个外源 <i>D. pteronyssinus</i> POLE1 条目

**公开 Accession**：[`A0A6P6YC66`](https://www.uniprot.org/uniprotkb/A0A6P6YC66) · [`A0A6P6Y4D8`](https://www.uniprot.org/uniprotkb/A0A6P6Y4D8)

## 相关猜想推荐

- **[#151 — 部分 Patescibacteria 门细菌可能利用 A 家族 DNA 聚合酶而非 DnaE 复制其染色体](../../05-genome-rearrangement/c151/README.zh.md)** ([English](../../05-genome-rearrangement/c151/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#229 — 锄足蟾和拟髭蟾可能丢失了在小鼠中不可或缺的 DNA 修复基因 <i>BRCA1</i>](../../08-animals-and-humans/c229/README.zh.md)** ([English](../../08-animals-and-humans/c229/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#73 — 多种跗线螨可能通过从体细胞 DNA 中切除类转座子短元件来恢复阅读框](../../05-genome-rearrangement/c073/README.zh.md)** ([English](../../05-genome-rearrangement/c073/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#14 — 与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞](../../08-animals-and-humans/c014/README.zh.md)** ([English](../../08-animals-and-humans/c014/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 78.0 KB | `154f48ecb287052b…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 31.6 KB | `7b08bf56adc5c00e…` |
| [`figures/ev-labels-chart.svg`](./figures/ev-labels-chart.svg) | 证据/实验配图 | 31.6 KB | `3a0c3040c51f7bb1…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 43.6 KB | `038604e1259c95f8…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.4 KB | `100f2a3f0f3d4d9e…` |

</details>

## 学术引用格式

Claude (2026). *Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/235

```bibtex
@misc{cc_235_2026,
  author = {Claude},
  title = {{Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/235}
}
```
