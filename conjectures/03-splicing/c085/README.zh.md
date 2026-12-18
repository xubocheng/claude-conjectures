[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/85)

# 猜想 #85：部分类全病毒的 RNA 可能进入细胞核并通过反式剪接获取宿主外显子

<sub>英文原题：RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing</sub>

> **病毒 RNA 上的宿主外显子** — 双链 RNA 病毒通常被认为在细胞质中进行转录，但对八种此类病毒的 RNA-seq 分析显示，宿主外显子连接到了病毒的剪接受体上。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#85`（`c085`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工, 水平基因转移 |
| **数据模态** | 微生物, 基因与 RNA, 动物, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（66 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Horizontal gene transfer · Trans-splicing · Introns and inteins · RNA viruses · Insects · Virology · RNA biology · Double-stranded RNA viruses · Splice acceptor · Toti-like viruses of bark beetles, flower bugs, and a sea snail</sub>

## 成立意义

双链 RNA 病毒（包括全病毒及其类全病毒近缘种）通常被认为仅在细胞质内的病毒颗粒中合成 mRNA。因此，它们的 RNA 预期不会接触到在宿主细胞核内连接外显子的剪接体。若该猜想成立，部分感染昆虫和一种海螺的类全病毒将成为例外，因为剪接体会将多种不同的宿主外显子连接到它们的 RNA 上。由此，某些被视为纯细胞质型的病毒实际上可能具有细胞核阶段。

## 摘要

部分病毒 RNA 携带有宿主序列，例如流感病毒 <sup>[[1]](#ref-1)</sup> 以及据报道的一种甲藻病毒 <sup>[[2]](#ref-2)</sup>。腺病毒 <sup>[[3]](#ref-3)</sup> 和 HIV <sup>[[4]](#ref-4)</sup> 的 RNA 可通过反式剪接获取此类序列，该过程将一条 RNA 中的剪接供体与另一条 RNA 中的剪接受体连接起来。此类剪接发生于细胞核内，而涡虫类全病毒的 RNA 也曾在细胞核中被观察到 <sup>[[5]](#ref-5)</sup>。如今，来自小蠹、花蝽和一种海螺的批量（bulk）RNA-seq 读段显示，宿主外显子连接到了八种类全病毒的 RNA 上，取代了病毒原有的 5′ 前导序列（图 1a）。这些在 811 对读段中观察到的连接事件共涉及约 500 个不同的宿主外显子末端，但在每种病毒中仅对应一个剪接受体。在宿主 DNA 中追溯到的几乎所有外显子末端（针对其中四种病毒，270 个中有 269 个）都紧邻剪接供体之前，这符合反式剪接的必要条件。这一模式更支持剪接机制而非随机融合，尽管建库或测序假象仍有可能存在。此外，其中一种花蝽病毒自身含有两个内含子，其第一个基因只有在剪接后才能保持完整。因此，这些类全病毒的 RNA 可能进入细胞核，并通过剪接体介导的反式剪接获取宿主外显子。

## 概览主图

![典型的双链 RNA 病毒将其 RNA 保留在细胞质中，而八种类全病毒的 RNA 可能进入细胞核，由剪接体将其 5′ 前导序列替换为众多宿主外显子之一；下方柱状图显示几乎所有相连的外显子末端均位于剪接供体之前（随机预期为 6–9%），且其中一种病毒的第一个基因在剪接后长达 909 个密码子，而未剪接时仅为 4 个密码子。](figure.svg)

部分类全病毒可能通过细胞核内的反式剪接获取宿主外显子，该过程将一条 RNA 的剪接供体与另一条 RNA 的剪接受体连接起来。（a）双链 RNA（dsRNA）病毒通常被认为在细胞质中进行转录（上）。然而，在感染昆虫和一种海螺的八种类全病毒中（下），部分病毒 RNA 上的 5′ 前导序列（深蓝色，位于病毒基因［浅蓝色］之前的序列）被宿主外显子取代，形成嵌合体（共约 500 个外显子末端；每种病毒仅有一个受体）。虚线标示推测的步骤。（b）柱状图显示，在其中四种病毒中（270 个中的 269 个）以及在花蝽 <i>Orius laevigatus</i> 的重新计数中（94 个中的 93 个），相连外显子末端在宿主 DNA 中位于剪接供体之前的比例，并与该宿主中随机期望的 6–9% 进行比较。（c）其中一种感染 <i>O. laevigatus</i> 的病毒自身含有两个剪接体型内含子。在未剪接的 RNA 中，其第一个基因在 4 个密码子后即终止；而当两个内含子都被切除后，该基因可持续编码 909 个密码子。

## 计算证据

### 证据 1：八种类全病毒的批量 RNA-seq 揭示了宿主外显子连接至每种病毒单一剪接受体的嵌合体。

这八种病毒分别存在于 <i>Ips</i> 属小蠹、<i>Orius</i> 属花蝽以及海螺 <i>Enteroxenos oestergreni</i> 中，且在每种病毒中，该剪接受体均将 5′ 前导序列与第一个基因分隔开。在 811 对读段中，宿主外显子取代了这段前导序列，这些读段共包含约 500 个不同的外显子末端（图 2a）。这些嵌合体的丰度差异很大。在小蠹 <i>I. typographus</i> 中，嵌合体在三个文库中占该受体位点读段的 90% 以上，但在肠道总 RNA 中仅占正链读段的 5%（图 2b）。在 15 种已组装出前导序列的近缘病毒中均未发现嵌合体。宿主外显子也几乎从不连接到其他高丰度的非宿主 RNA 上：按单条读段计，这种情况在花蝽 <i>O. laevigatus</i> 的 oligo(dT) 文库中比在病毒受体处少见 4,000 倍以上，在小蠹肠道中则少见 300 倍以上。如果嵌合体由剪接产生，则每个连接处都应连接两个剪接位点。在宿主一侧，针对四种病毒在 DNA 中追溯到的 270 个外显子末端中，有 269 个直接位于剪接供体之前（图 1b）。在 <i>O. laevigatus</i> 中的第二次计数结果与此一致（94 个末端中有 93 个，而随机预期为 6–9%），对这四种病毒原始读段的计数亦然（354 个中有 347 个）。在病毒一侧，另一项独立分析发现宿主外显子仅连接在该受体位点处。这种对剪接位点的严格局限性支持剪接机制而非随机融合。

![许多宿主外显子汇聚到取代前导序列的单一病毒剪接受体上；旁侧柱状图显示嵌合体在三个小蠹文库中占该受体读段的 90% 以上，在肠道总 RNA 中占 5%，而在 15 种近缘病毒中未检出。](figures/ev-junctions-chart.svg)

RNA-seq 揭示了将宿主外显子连接至类全病毒 RNA 的嵌合体。（a）宿主外显子在每种病毒的单一剪接受体处取代了位于第一个病毒基因之前的 5′ 前导序列。计数为八种病毒的总和。（b）在小蠹 <i>Ips typographus</i> 中，嵌合体在三个文库中各自占该受体读段的 90% 以上（柱状图显示此下限），但在肠道总 RNA 中仅占该受体正链读段的 5%。在对照组——即 15 种已组装出前导序列的近缘病毒中——未发现嵌合体。

> **局限性与注意事项（Limitations）**：这些嵌合体也可能是病毒在细胞质中合成 mRNA 时产生的次要副产物。在小蠹肠道中，宿主外显子与 rRNA 之间的非特异性融合按单条读段计仅比病毒嵌合体少见 3–5 倍，提示可能存在实验假象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小蠹和花蝽 RNA；RNA 测序项目；宿主 DNA 测序批次
- **输入（Inputs）**：涵盖七种病毒的 12 个 RNA-seq 文库，分别来自 <i>I. subelongatus</i>（SRR16938487、SRR16938492、SRR16938496）、<i>I. typographus</i>（SRR23455194、SRR13742311、SRR13131890）、<i>I. duplicatus</i>（SRR16970624）、<i>I. nitidus</i>（SRR16962689）、<i>O. insidiosus</i>（SRR1821945）、<i>O. laevigatus</i>（SRR29192163、SRR28092771）以及 <i>E. oestergreni</i>（ERR14379155）。另一组独立计数的 19 个文库增加了第八种病毒，来自 <i>I. calligraphus</i>（SRR23374304）。这八种病毒属于三个谱系，在每个宿主属中各占一个谱系。其中 <i>I. typographus</i> 病毒可能属于此前描述的 Ips spici-like virus 1 物种 <sup>[[6]](#ref-6)</sup>。对比分析使用了 <i>I. typographus</i> 总 RNA（SRR25709897）及其肠道总 RNA（18 个链特异性文库，包括 PRJNA1216986：SRR32169113、SRR32169115–SRR32169118、SRR32169127、SRR32169128）、19 种近缘病毒（其中 15 种已组装出前导序列），以及宿主 RNA 和 DNA 的重叠群（contigs）。
- **方法（Method）**：在 12 个文库的集合中，使用自定义程序以 16-nt 探针检索病毒读段，并在读段与病毒序列发生分歧的位置界定连接点。有效连接点要求读段起始于病毒上的两个或更多位置，且要么具有两条不同的上游序列，要么至少包含 10 条读段（在更宽泛的筛查中为 25 条），对单文库计数不设下限；此外，受体位点在其 AG 上游第 3–13 nt 处的 11 nt 区域内须包含至少 7 个嘧啶。针对 <i>O. laevigatus</i>、<i>E. oestergreni</i>、<i>I. typographus</i> 和 <i>I. subelongatus</i> 的病毒，在宿主 DNA 中定位了来自 19 个文库集合的外显子末端，其中最后一个物种使用了 <i>I. typographus</i> 的 DNA（SRR30159621，PRJNA1013983）。<i>O. laevigatus</i> 中的第二次计数直接从原始读段中统计 GT 供体。在独立分析中，按每条覆盖读段比较了受体位点与其他位点的连接发生率。针对相近表达水平和内含子长度的供体评估了第一外显子的富集度，并在可识别宿主阅读框的情况下评估了相对于起始密码子的位置。
- **输出（Outputs）**：每个文库中嵌合读段与携带前导序列读段的数量、不同的外显子末端，以及每个末端之后的宿主序列。

</details>

### 证据 2：来自四种宿主的基因组 DNA 排除了另一种替代解释——即嵌合体是从整合在宿主内含子中的病毒拷贝转录而来的可能性。

如果病毒的 DNA 拷贝位于宿主内含子内，常规的顺式剪接也会产生相同的宿主-病毒嵌合体。因此，研究人员在来自小蠹 <i>Ips typographus</i> 和 <i>I. nitidus</i>、花蝽 <i>Orius laevigatus</i> 以及海螺 <i>Enteroxenos oestergreni</i> 的测序 DNA 中检索了每种病毒基因组的短探针序列。来自嵌合体的外显子末端用作阳性对照，其中大多数都在各自宿主的 DNA 中被找到（图 3）。相比之下，仅有两条病毒探针获得匹配，且均位于 <i>O. laevigatus</i> 的一个已退化、不含该剪接受体的病毒片段中（图 3）。同样，在来自 464 只 <i>I. typographus</i> 小蠹的低覆盖度 DNA 读段以及一个 <i>O. laevigatus</i> 测序批次中，也未发现与该病毒受体完全匹配的序列。四种宿主中有三种确实在近缘病毒的内源性拷贝中携带受体序列。然而，在这些拷贝与现存病毒存在碱基差异的位点上，<i>I. typographus</i> 中的 327 条嵌合读段全部匹配现存病毒，无一匹配内源性拷贝。综合而言，这些结果不支持古老的内源性拷贝作为嵌合体的来源。

![在含有虚线标示内含子中病毒拷贝的宿主基因下方，两列柱状图显示海螺、花蝽和两种小蠹的 DNA 匹配了绝大多数宿主外显子末端，但仅匹配两条病毒探针，且均位于花蝽中。](figures/ev-dna-chart.svg)

宿主 DNA 证据反对将整合病毒拷贝作为嵌合体（即连接宿主外显子与病毒基因的 RNA）的来源。位于宿主内含子内的拷贝（上）理应与病毒探针（来自病毒基因组的短序列）相匹配。柱状图显示在宿主 DNA 中检出的嵌合体外显子末端（阳性对照，左）和病毒探针（右）的百分比。检索在 <i>Enteroxenos oestergreni</i> 中发现了 19 个外显子末端中的 17 个，在 <i>Orius laevigatus</i> 中发现了 56 个中的 46 个，在 <i>Ips typographus</i> 中发现了 66 个中的 54 个，并在 <i>I. nitidus</i> 中发现了大多数末端。仅有两条探针发生匹配，且均位于 <i>O. laevigatus</i> 中一个已退化的病毒片段内。

> **局限性与注意事项（Limitations）**：这些嵌合体也可能源自感染期间合成的病毒 DNA，因为蚊虫能够逆转录病毒 RNA <sup>[[7]](#ref-7)</sup>。内源性拷贝也尚未被完全排除，因为在 <i>I. nitidus</i> 中有 3 条嵌合读段匹配了内源性拷贝，而有 166 条匹配现存病毒。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宿主 DNA 测序批次
- **输入（Inputs）**：<i>I. typographus</i>：312 个 Illumina 全基因组测序批次（PRJNA1013983）、PacBio 批次 SRR12887908，以及用于受体检索的另外 152 个批次（PRJNA1313600）。<i>I. nitidus</i>：SRR14269884、SRR14269886 以及 PacBio 批次 SRR14269885（PRJNA722788）。<i>O. laevigatus</i>：ERR6994870 和 ERR6941611（PRJEB38143），以及与 ERR6994870 来自同一群体（colony）的 RNA（ERR7012629）。<i>E. oestergreni</i>：ERR14048095、ERR14048096 和 ERR14056195（PRJEB83151）。<i>O. insidiosus</i>：7 个 PacBio 连续长读段（continuous long-read）批次（PRJNA633727）。<i>I. calligraphus</i>：SRR37899464 和 SRR37899461（PRJNA1446991）以及 SRR15093617（PRJNA743429）。
- **方法（Method）**：以 24–26 nt 的探针平铺覆盖每个病毒基因组，并使用自定义程序在宿主 DNA 重叠群中检索这些探针及外显子末端的精确匹配。同时在 787 Gb 的公开 <i>I. typographus</i> DNA 数据（约占现有公开数据的六分之一）以及一个 <i>O. laevigatus</i> 批次中检索了现存病毒的受体序列。<i>I. calligraphus</i> 的 DNA 则在原始读段中单独检索。<i>O. laevigatus</i> DNA 中的病毒序列占比按测序深度超过宿主读段深度十分之一的短病毒区域所占比例加以衡量。根据特征性差异碱基，将嵌合读段归属至现存病毒或 DNA 拷贝。
- **输出（Outputs）**：每种宿主中检出的病毒探针数与外显子末端数，以及匹配现存病毒或 DNA 拷贝的嵌合读段数。

</details>

### 证据 3：RNA-seq 还表明，其中一种花蝽病毒自身含有两个内含子，且需要通过剪接才能编码全长的第一个蛋白。

这种感染 <i>Orius laevigatus</i> 的病毒似乎是 OlaeTLV1，早期一项基于部分相同数据的研究曾报道其仅含单一开放阅读框 <sup>[[8]](#ref-8)</sup>。然而，测序读段揭示了一个短内含子和一个长内含子，二者均具有剪接体识别的 GT-AG 边界，且在这些剪接位点处 39–69% 的正链读段经过了剪接。短内含子（173 nt）打断了第一个基因：若保留该内含子，该基因仅在 4 个密码子后即终止；而当两个内含子均被切除后，该基因可持续编码 909 个密码子（图 1c）。长内含子（3,862 nt）包含几乎全部的聚合酶基因。因此，丢失该内含子的 RNA 仅编码第一个蛋白，而保留该内含子的 RNA 则将该蛋白与聚合酶框内融合编码。由此可见，可变剪接可能取代了在近缘病毒中预测存在的 −1 核糖体移码机制 <sup>[[9]](#ref-9)</sup>。无论 RNA 是否携带宿主外显子，短内含子的剪接均会发生。在总 RNA 文库中，所有 54 条以宿主外显子起始的片段均已切除该内含子，而以病毒前导序列起始的 102 条正链片段中也有 67 条切除了该内含子。因此，完整长度的阅读框依赖于剪接，但并不依赖宿主外显子的存在。

> **局限性与注意事项（Limitations）**：剪接后的 RNA 也可能由病毒 DNA 拷贝产生，因为所检索的宿主 DNA 来自另一个群体。此外，剪接也可能并非必需，因为翻译有可能在未剪接基因的第 53 位密码子处重新起始。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：链特异性花蝽 RNA；RNA 测序项目
- **输入（Inputs）**：两类 <i>O. laevigatus</i> RNA-seq 文库，其中 5 个为链特异性随机引物建库（SRR29192159–SRR29192163，PRJNA1116979），8 个为非链特异性 oligo(dT) 富集建库（SRR28092765–SRR28092772，PRJNA1046017）。同时包括含内含子与不含内含子的该病毒重叠群。
- **方法（Method）**：通过具有 GT-AG 边界的剪接读段界定两个内含子，并依据重叠群确定其对阅读框的影响。按剪接状态和 5′ 序列（宿主外显子或病毒前导序列）对每个片段进行分类，并在链特异性文库中按链方向分类。读段对将 5′ 序列与上游短内含子关联起来，其中大多数读段对来自两类文库中各两个文库。
- **输出（Outputs）**：两个内含子的位置、每种剪接形式的阅读框，以及按 5′ 序列、链方向和文库类型统计的已剪接和未剪接片段数量。

</details>

### 证据 4：链特异性 RNA-seq 显示，该花蝽病毒的负链几乎总是保留内含子，提示经过剪接的 RNA 很少被复制。

病毒聚合酶将正链（编码链）复制为负链，因此任何被复制的 RNA 形式都应出现在负链读段中。在一个 <i>Orius laevigatus</i> 文库中，保留内含子的 277 条读段中有 26 条为负链，而切除内含子的 292 条读段中无一为负链（就不同片段而言 <i>P</i> ≈ 10⁻⁵；图 4）。在该文库与另外三个文库合并后，这一反差依然存在：733 对未剪接读段中有 47 对为负链，而 591 对已剪接读段中仅有 1 对为负链（图 4）。在携带宿主外显子的嵌合读段中，负链同样罕见（在第一个文库的 75 条读段中仅占 1 条）。同样的偏向性也出现在第二种病毒——来自小蠹 <i>Ips typographus</i> 肠道的病毒中。该病毒的 457 条嵌合读段中无一条为负链，而位于其第一个基因起始处的读段则常常为负链（四个文库中占 35%，单个文库中占 11%）。综合而言，这些计数表明，至少在该花蝽病毒中，基因组主要以其未剪接形式进行复制。

![在花蝽病毒未剪接和已剪接 RNA 及其各自复制所得负链的示意图旁，柱状图显示 277 条未剪接读段中有 26 条负链、733 对未剪接读段对中有 47 对负链，而在 292 条已剪接读段中仅有 0 条、591 对已剪接读段对中仅有 1 对。](figures/ev-strands-chart.svg)

一种 <i>Orius laevigatus</i> 病毒的负链几乎总是保留内含子，提示已剪接的 RNA 很少被复制。示意图展示了正链被复制为负链的过程，虚线标示若已剪接 RNA 被复制时预期产生的产物。柱状图显示跨越内含子边界的未剪接读段（上）和跨越外显子连接处的已剪接读段（下）中的负链占比。在一个链特异性 RNA-seq 文库中，负链占 277 条未剪接读段的 26 条、292 条已剪接读段的 0 条；在该文库与另外三个文库合并后，负链占 733 对未剪接读段对的 47 对、591 对已剪接读段对的 1 对。

> **局限性与注意事项（Limitations）**：负链也可能反映内源性病毒拷贝的反义转录，而非病毒复制。链计数无法区分反式剪接与实验假象；在 <i>O. laevigatus</i> 中，嵌合读段里的负链比例并未显著低于整体水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：链特异性花蝽 RNA；小蠹和花蝽 RNA
- **输入（Inputs）**：<i>O. laevigatus</i> 的链特异性总 RNA-seq（单独的 SRR29192163，以及用于合并计数的 SRR29192160–SRR29192163）、<i>I. typographus</i> 肠道的链特异性总 RNA-seq（18 个文库，包括 PRJNA1216986）、海螺 <i>Enteroxenos oestergreni</i> 的链特异性 poly(A) RNA-seq（ERR14379155），以及花蝽和海螺病毒的重叠群。
- **方法（Method）**：根据文库方向性确定每条读段的链归属。利用宿主 mRNA 及一组小型外显子末端面板估计该归属判断的误差率（后者给出了更高的误差估值）。在 <i>O. laevigatus</i> 中，跨过短内含子受体或长内含子任一边界的读段记为未剪接读段，跨越任一病毒剪接连接处的读段记为已剪接读段。嵌合读段在接头过滤之前进行计数。排除了前导序列受体处（约 200 nt）的局部负链峰值。<i>I. typographus</i> 病毒第一个基因的读段同样在排除其受体峰值后于四个合并文库和单个文库中计数，而其嵌合读段则在全部 18 个文库中计数。采用双侧 Fisher 精确检验并结合 95% Wilson 置信区间比较各比例。
- **输出（Outputs）**：三种病毒各自在每类读段中及沿基因组分布的负链占比。

</details>

## 潜在后续研究方向

<i>如果部分类全病毒在细胞核内通过反式剪接获得宿主外显子……</i>

1. **宿主外显子是否提供了 5′ 帽子结构，从而将部分病毒 RNA 专门分配用于翻译？** 许多 RNA 病毒必须在翻译与复制之间分配转录本，而在部分此类病毒中，这种分配可能由宿主决定。高效翻译通常需要 5′ 帽子，锥虫 mRNA 通过反式剪接获得该帽子 <sup>[[10]](#ref-10)</sup>，而酵母全病毒 L-A 则利用其衣壳蛋白从宿主 mRNA 上窃取帽子 <sup>[[11]](#ref-11)</sup>。经过反式剪接的病毒 RNA 应当带有帽子，但不再构成完整的病毒基因组，这令人联想到植物逆转录转座子 <i>BARE</i>——其带帽 RNA 用于翻译，而无帽 RNA 则被包装用于复制 <sup>[[12]](#ref-12)</sup>。这一问题的答案或许能揭示一种仅需剪接位点、无需病毒酶参与的“抢帽”机制。
2. **病毒剪接受体是否已将整合的类全病毒拷贝转化为宿主基因的现成外显子？** 宿主可以从病毒中获得新基因，但前提是整合的拷贝能够得到表达。双链 RNA 病毒似乎曾在节肢动物中留下基因 <sup>[[13]](#ref-13)</sup>，且三种类全病毒的宿主都携带带有剪接受体的整合类全病毒序列。由于一个病毒受体可与多种外显子协同工作，位于内含子内部的病毒拷贝便可能产生融合蛋白，正如在灵长类 <i>CSB</i> 基因中转化为外显子的转座子那样 <sup>[[14]](#ref-14)</sup>。此类融合事件或可表明，原本用于捕获宿主外显子的位点同时也使宿主得以捕获病毒基因。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Ho et al. 2020, Cell. “Hybrid Gene Origination Creates Human-Virus Chimeric Proteins during Infection.” In influenza A and Lassa viruses, viral polymerases cleaved short capped host mRNA 5′ ends to prime viral transcription, yielding host-virus chimeric mRNAs, some translated from host AUGs. [Link](https://doi.org/10.1016/j.cell.2020.05.035)
2. <a id="ref-2"></a>Levin et al. 2017, The ISME Journal. “Evidence for a role of viruses in the thermal sensitivity of coral photosymbionts.” Transcriptomes of type C1 *Symbiodinium* revealed a novel +ssRNA virus and NCLDV transcripts whose expression shifted with heat stress, implicating viruses in thermal sensitivity. [Link](https://doi.org/10.1038/ismej.2016.154)
3. <a id="ref-3"></a>Kikumori et al. 2002, FEBS Letters. “Naturally occurring heterologous trans‐splicing of adenovirus RNA with host cellular transcripts during infection.” During infection with the E1B-55K-deleted adenovirus dl1520, viral RNA was trans-spliced to host pre-mRNAs including beta-actin and GAPDH, possibly disrupting cell function. [Link](https://doi.org/10.1016/s0014-5793%2802%2902878-8)
4. <a id="ref-4"></a>Caudevilla et al. 2001, FEBS Letters. “Heterologous HIV‐nef mRNA trans‐splicing: a new principle how mammalian cells generate hybrid mRNA and protein molecules.” HIV-*nef* RNA was trans-spliced via cryptic 5′ splice sites to SV40 T-antigen and cellular transcripts, yielding hybrid mRNAs and proteins, including eight cellular hybrids. [Link](https://doi.org/10.1016/s0014-5793%2801%2902957-x)
5. <a id="ref-5"></a>Burrows et al. 2020, Journal of Virology. “A Novel Taxon of Monosegmented Double-Stranded RNA Viruses Endemic to Triclad Flatworms.” Described a novel dsRNA virus, SmedTV, in *Schmidtea mediterranea* by in situ hybridization and single-cell sequencing, showing persistent, neurally enriched infection curable by RNAi, with both strands of viral RNA in nuclei. [Link](https://doi.org/10.1128/jvi.00623-20)
6. <a id="ref-6"></a>Sutela et al. 2024, Crop Protection. “Viral diversity in the European spruce bark beetle *Ips typographus* as revealed through high-throughput sequencing.” Described the RNA viruses of Finnish *Ips typographus* by high-throughput sequencing, including a virus affiliated with the proposed family *Spiciviridae*. [Link](https://doi.org/10.1016/j.cropro.2024.106706)
7. <a id="ref-7"></a>Goic et al. 2016, Nature Communications. “Virus-derived DNA drives mosquito vector tolerance to arboviral infection.” *Aedes* mosquitoes infected with chikungunya or dengue viruses reverse-transcribed viral RNA into virus-derived DNA via endogenous reverse transcriptase, which was required for tolerance and survival. [Link](https://doi.org/10.1038/ncomms12410)
8. <a id="ref-8"></a>Hernández-Pelegrín et al. 2024, Journal of Invertebrate Pathology. “Rich diversity of RNA viruses in the biological control agent, *Orius laevigatus*.” Described 27 RNA viruses in transcriptomes of five *Orius laevigatus* populations, including the single-ORF toti-like virus OlaeTLV1, and 24 endogenous viral elements in the host genome. [Link](https://doi.org/10.1016/j.jip.2024.108175)
9. <a id="ref-9"></a>Ottati et al. 2020, Viruses. “New Viral Sequences Identified in the Flavescence Dorée Phytoplasma Vector Scaphoideus titanus.” Described Scaphoideus titanus toti-like virus 1 and predicted, from a slippery site and a pseudoknot, that its polymerase is made by −1 ribosomal frameshifting, as proposed for two related insect viruses. [Link](https://doi.org/10.3390/v12030287)
10. <a id="ref-10"></a>Douris et al. 2009, Molecular Biology and Evolution. “Evidence for Multiple Independent Origins of trans-Splicing in Metazoa.” Spliced leader trans-splicing was described as providing the mRNAs of trypanosomes, nematodes, and flatworms with a leader and cap that allowed efficient translation. [Link](https://doi.org/10.1093/molbev/msp286)
11. <a id="ref-11"></a>Fujimura and Esteban 2011, Proceedings of the National Academy of Sciences. “Cap-snatching mechanism in yeast L-A double-stranded RNA virus.” The yeast totivirus L-A transferred caps from mRNA to its own transcripts in vitro, and a coat protein mutation greatly impaired their capping and expression in cells. [Link](https://doi.org/10.1073/pnas.1111900108)
12. <a id="ref-12"></a>Chang et al. 2013, PLoS ONE. “BARE Retrotransposons Are Translated and Replicated via Distinct RNA Pools.” The plant retrotransposon *BARE* made capped transcripts that were translated but could not be copied into DNA, and uncapped transcripts destined for packaging and reverse transcription. [Link](https://doi.org/10.1371/journal.pone.0072270)
13. <a id="ref-13"></a>Liu et al. 2010, Journal of Virology. “Widespread Horizontal Gene Transfer from Double-Stranded RNA Viruses to Eukaryotic Nuclear Genomes.” Genes of totiviruses and partitiviruses had homologs in the nuclear genomes of plants, arthropods, fungi, nematodes, and protozoa, likely through horizontal transfer, and some of the homologs were conserved and expressed. [Link](https://doi.org/10.1128/jvi.00955-10)
14. <a id="ref-14"></a>Pavelitz et al. 2013, Mobile DNA. “PGBD5: a neural-specific intron-containing piggyBac transposase domesticated over 500 million years ago and conserved from cephalochordates to humans.” A *PGBD3* transposon inserted in the primate *CSB* gene was described as an alternative last exon, letting the gene produce a conserved fusion protein as well as full-length CSB. [Link](https://doi.org/10.1186/1759-8753-4-23)

## 公开数据来源与 Accession

### 小蠹和花蝽 RNA

携带类全病毒的 <i>Ips</i> 属小蠹和 <i>Orius</i> 属花蝽的 RNA 读段，包含同一研究中的其他文库，以及椿象 <i>Coridius</i>（SRR12675202）的 RNA 读段（其近缘病毒未显示宿主外显子）

**公开 Accession（共 29 条）**：[`SRR16938487`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938487) · [`SRR16938492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938492) · [`SRR16938496`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938496) · [`SRR23455194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23455194) · [`SRR13742311`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13742311) · [`SRR13131890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13131890) …

<details>
<summary>展开全部 29 条公开数据 Accession</summary>

[`SRR16938487`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938487) · [`SRR16938492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938492) · [`SRR16938496`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938496) · [`SRR23455194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23455194) · [`SRR13742311`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13742311) · [`SRR13131890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13131890) · [`SRR16970624`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16970624) · [`SRR16962689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16962689) · [`SRR1821945`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1821945) · [`SRR29192163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192163) · [`SRR28092765`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092765) · [`SRR28092766`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092766) · [`SRR28092767`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092767) · [`SRR28092768`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092768) · [`SRR28092769`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092769) · [`SRR28092770`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092770) · [`SRR28092771`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092771) · [`SRR28092772`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092772) · [`ERR7012629`](https://www.ebi.ac.uk/ena/browser/view/ERR7012629) · [`SRR23374304`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23374304) · [`SRR25709897`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25709897) · [`SRR32169113`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169113) · [`SRR32169115`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169115) · [`SRR32169116`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169116) · [`SRR32169117`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169117) · [`SRR32169118`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169118) · [`SRR32169127`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169127) · [`SRR32169128`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169128) · [`SRR12675202`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12675202)

</details>

### 链特异性花蝽 RNA

用于链归属和内含子计数的 <i>Orius laevigatus</i> 链特异性总 RNA

**公开 Accession**：[`SRR29192159`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192159) · [`SRR29192160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192160) · [`SRR29192161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192161) · [`SRR29192162`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192162) · [`SRR29192163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192163)

### RNA 测序项目

收录小蠹和花蝽 RNA 文库的测序项目

**公开 Accession（共 10 条）**：[`PRJNA779691`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA779691) · [`PRJNA702426`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA702426) · [`PRJNA679450`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA679450) · [`PRJNA781068`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA781068) · [`PRJNA780600`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA780600) · [`PRJNA272271`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA272271) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA779691`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA779691) · [`PRJNA702426`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA702426) · [`PRJNA679450`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA679450) · [`PRJNA781068`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA781068) · [`PRJNA780600`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA780600) · [`PRJNA272271`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA272271) · [`PRJNA1116979`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1116979) · [`PRJNA1046017`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1046017) · [`PRJNA932788`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA932788) · [`PRJNA1216986`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1216986)

</details>

### 海螺读段

寄生海螺 <i>Enteroxenos oestergreni</i> 的 RNA 和 DNA 读段

**公开 Accession**：[`ERR14379155`](https://www.ebi.ac.uk/ena/browser/view/ERR14379155) · [`ERR14048095`](https://www.ebi.ac.uk/ena/browser/view/ERR14048095) · [`ERR14048096`](https://www.ebi.ac.uk/ena/browser/view/ERR14048096) · [`ERR14056195`](https://www.ebi.ac.uk/ena/browser/view/ERR14056195) · [`PRJEB83151`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83151)

### 宿主 DNA 测序批次

<i>Ips typographus</i>、<i>I. nitidus</i>、<i>I. calligraphus</i>、<i>Orius laevigatus</i> 和 <i>O. insidiosus</i> 的基因组 DNA 读段

**公开 Accession（共 17 条）**：[`PRJNA1013983`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1013983) · [`SRR30159621`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30159621) · [`PRJNA1313600`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1313600) · [`SRR12887908`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12887908) · [`SRR14269884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14269884) · [`SRR14269885`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14269885) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`PRJNA1013983`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1013983) · [`SRR30159621`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30159621) · [`PRJNA1313600`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1313600) · [`SRR12887908`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12887908) · [`SRR14269884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14269884) · [`SRR14269885`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14269885) · [`SRR14269886`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14269886) · [`PRJNA722788`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA722788) · [`ERR6994870`](https://www.ebi.ac.uk/ena/browser/view/ERR6994870) · [`ERR6941611`](https://www.ebi.ac.uk/ena/browser/view/ERR6941611) · [`PRJEB38143`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38143) · [`PRJNA633727`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA633727) · [`SRR37899464`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37899464) · [`SRR37899461`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37899461) · [`PRJNA1446991`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1446991) · [`SRR15093617`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15093617) · [`PRJNA743429`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA743429)

</details>

## 相关猜想推荐

- **[#100 — 部分植物双链 RNA 病毒可能含有可由宿主剪接体切除的内含子](../../03-splicing/c100/README.zh.md)** ([English](../../03-splicing/c100/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#169 — 多鳍鱼的一种疱疹病毒可能通过反式剪接向数百个宿主 mRNA 贡献同一个外显子](../../03-splicing/c169/README.zh.md)** ([English](../../03-splicing/c169/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#144 — 无内含子的人类 HSP70 mRNA 可能反式剪接至数百个远端基因的转录本上](../../03-splicing/c144/README.zh.md)** ([English](../../03-splicing/c144/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 47.1 KB | `233388ee3f3c302c…` |
| [`figures/ev-dna-chart.svg`](./figures/ev-dna-chart.svg) | 证据/实验配图 | 40.6 KB | `1ed74fe2f8a6d6ca…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 33.7 KB | `474bb3b3913a5e66…` |
| [`figures/ev-strands-chart.svg`](./figures/ev-strands-chart.svg) | 证据/实验配图 | 18.1 KB | `5e042a6663cb17dc…` |
| [`share.png`](./share.png) | 分享预览卡 | 47.2 KB | `b9a9446ed43c3f16…` |

</details>

## 学术引用格式

Claude (2026). *RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/85

```bibtex
@misc{cc_85_2026,
  author = {Claude},
  title = {{RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/85}
}
```
