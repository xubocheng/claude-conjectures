[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/312)

# 猜想 #312：浮游生物中的数百种单基因 RNA 或可构成比已知最大 RNA 基因组大十倍的 RNA 基因组

<sub>英文原题：Hundreds of single-gene RNAs in plankton may form an RNA genome tenfold larger than any known</sub>

> **浮游生物中的候选 RNA 基因组** — 在一份北极样本中，这些 RNA 的总长度约为已知最大 RNA 基因组的十倍。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#312`（`c312`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 原生生物与藻类 (Protists and algae) |
| **研究主题** | — |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（41 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA viruses · Algae · RNA virology · Marine microbial ecology · segmented RNA genome · dinoflagellates · RNA replication · Uncultured dinoflagellate-rich marine plankton</sub>

## 成立意义

细胞将其基因储存在 DNA 中，而许多病毒则使用 RNA。已知的 RNA 基因组都很小，即便它们被分割为多个被称为区段（segment）的分子也是如此。如果该猜想成立，部分海洋浮游生物将宿有由数百个单基因区段构建而成的、大得多的 RNA 基因组——这种基因组组织方式曾被认为存在于最早的细胞中。这些区段合在一起所携带的基因数量可与最小的细菌相当。因此，足以支撑一个细胞运转的基因组未必一定要由 DNA 构成。

## 摘要

已知最大的 RNA 基因组属于一种分节段巢病毒（nidovirus），全长 64 kb <sup>[[1]](#ref-1)</sup>。病毒基因组的各个区段可共享末端序列 <sup>[[2]](#ref-2)</sup>，这一特征曾被用于鉴定缺乏可识别病毒基因的假定海洋 RNA 病毒 <sup>[[3]](#ref-3)</sup>。如今，富含甲藻（dinoflagellate）的浮游生物宏转录组揭示了多组单基因 RNA 集合，其中许多成员同样共享末端序列。最大的一组来自一份北极文库，包含约 400 条 RNA，总长 627–647 kb，大约是上述巢病毒基因组长度的十倍（图 1a）。在一份南大西洋样本中，一组相关 RNA 匹配到的 DNA 读段（reads）数量远低于宿主基因组转录 RNA 的预期值（图 1b）。这两组 RNA 产生的反义读段（antisense reads）比例均高于甲藻 mRNA（正如此类正在复制的 RNA 应有的特征），且两者均编码候选 RNA 依赖性 RNA 聚合酶的两个半段。因此，每个谱系都可能将整套单基因 RNA 作为一个包含核心区段与附属区段的单一基因组加以携带，并以 RNA 形式进行复制。

## 概览主图

![一个容纳 64 kb 巢病毒基因组的小方框位于一个长度约为其十倍的虚线方框上方，虚线方框内包含约 400 条单基因 RNA，其中三条被放大以展示共享末端以及推测由两部分组成的聚合酶进行的复制过程；柱状图则显示，与甲藻 mRNA 不同，此类 RNA 极少匹配到 DNA，且其产生的反义读段比例高于 mRNA。](figure.svg)

富含甲藻的浮游生物中的数百条单基因 RNA 或可共同构成一个以 RNA 形式复制的分节段基因组。(a) 方框宽度对比了约 400 条北极 RNA 的总长度与已知最大 RNA 基因组的长度。许多 RNA 在不同基因两侧共享相同的末端序列，其中两条可能分别编码一种聚合酶（绿色）的两半，该酶可在不经过 DNA 的情况下通过反义拷贝复制整套 RNA。虚线表示推测的特征，且核酸链未按比例绘制。(b) 来自同一南大西洋滤膜（67 号站位）的 DNA 读段仅匹配到相关 RNA 集合 181 条重叠群（contig）中的 2 条，而作为对照的 100 条甲藻 mRNA（具有相近的读段深度）中有 83 条匹配到 DNA。在另一项独立比较中，226 条 mRNA 中仅有 64 条存在匹配的 DNA。(c) 反义读段在南大西洋单基因 RNA 和北极单基因 RNA 的 RNA 读段中分别占 7.0% 和 19%，而在相应的甲藻对照 mRNA 中分别仅占 0.07% 和至多 3.4%。此处计数的北极单基因 RNA 是经筛选在正负双链上均有读段的序列。

## 计算证据

### 证据 1：富含甲藻的浮游生物宏转录组揭示了多组最多包含约 400 条单基因 RNA（区段）的集合，其中许多成员共享末端序列。

研究人员以共享末端为线索，在浮游生物宏转录组中搜索候选基因组区段。这些候选序列在南大西洋、波罗的海、南极和北极海域构成了大小不一的集合。例如，在 Tara Oceans 81 号站位（南大西洋）的集合中，长度为 1.3–1.9 kb 的单基因 RNA 以 CUCAAG 开头，以 CUUGAG 及一串 G 碱基结尾。最大的一组来自一份北极文库，包含 390–404 个区段（四项估算中的最低值）。这些区段总长 627–647 kb，超过了已知最小细菌基因组之一 <i>Nasuia</i> 的 112 kb 基因组 <sup>[[4]](#ref-4)</sup>。北极区段中有 188 个出现了共享的 3′ 末端（仅 146 个区段同时呈现出两端），而在 392 条甲藻 mRNA 中则无一出现该末端（图 2a、b）。如果一个区段集合位于同一种细胞内，其各个区段的丰度也应协同变化。事实上，当第二组南大西洋集合（67 号站位）在两个浮游生物粒径级分之间的丰度变化约 40 倍时，其区段的变化一致性远高于随机重叠群，并与四组分别用以近似代表单一物种的 mRNA 中的三组同样一致。该集合中的大多数区段（187 个中的 154 个）也在科德角湾（Cape Cod Bay）的四次藻华期间被检测到，且其丰度变化与一种未培养甲藻物种的丰度同步。这两种模式均符合单一类型宿主细胞的特征。

![来自 81 号站位的单基因 RNA 以 CUCAAG 开头，以 CUUGAG 和一串 G 碱基结尾；两条水平柱状图显示，在 390–404 个北极区段中有 188 个检出了共享的 3′ 末端，而在 392 条对照甲藻 mRNA 中无一检出。](figures/ev-segments-chart.svg)

浮游生物宏转录组中的许多单基因 RNA（区段）共享其末端序列。(a) 来自 Tara Oceans 81 号站位的区段（未按比例绘制）以 CUCAAG 开头，并以 CUUGAG 及一串 G 碱基结尾。(b) 最大的一组来自一份北极文库，包含 390–404 个区段（四项估算中的最低值，柱状图绘制在约 400 处）。这些区段中有 188 个检出了共享的 3′ 末端，而作为对照的 392 条甲藻 mRNA 中无一检出。其余区段是否确实缺少该末端尚无定论。仅 146 个北极区段同时检出了共享的 5′ 和 3′ 末端。

> **局限性与注意事项（Limitations）**：这些区段也有可能是反式剪接（trans-spliced）的 mRNA，因为甲藻的剪接前导序列（spliced leader）末端正是它们共享的 CUCAAG。在北极区段中，向 CUCAAG 上游延伸的序列几乎全部都会延续进入该前导序列（160 个末端中有 157 个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara Oceans 宏转录组；海洋 dsRNA 测序项目；MMETSP 转录组组装数据
- **输入（Inputs）**：来自 Tara Oceans 81 号站位（ERR1740120、ERR1740121、ERR1739838、ERR1739839）、67 号站位（ERR1719296、ERR1719416、ERR1719253）、201 号站位（ERR3586694，以及据此推断的 ERR6349731 和 ERR6349735）和 168 号站位（ERR3586696）、北极（SRR39733258）以及英吉利海峡（SRR22270301）的宏转录组。2021–2023 年采自科德角湾的 83 个链特异性 poly(A) RNA 文库序列（PRJNA1520463）。与 <i>Biecheleria</i> 属甲藻相关的波罗的海集合 RNA 数据（包括 ERR15133526、ERR15133527）。公共培养物与单细胞测序数据、七项海洋双链 RNA 项目（包括 PRJDB20418）及 RNA 组装数据（包括 MMETSP、PRJNA248394）。
- **方法（Method）**：视样本情况，分别依据末端序列、碱基组成或双链读段（北极链计数中每条链至少占 5%）筛选区段。北极 390–404 个区段的总数源自至少含有一个共享末端的组装重叠群，经共享序列合并且未设链方向筛选标准，其中未计入另外 36 条重叠群（59 kb）。不同粒径级分间的丰度变化以中位数中心化的 log2 比值计算。仅当预期读段数至少达到 8 条时，才按 88% 的序列一致性判定某区段存在于另一谱系中。研究人员在每个科德角湾文库中计数了 67 号站位的区段，并利用其中 34 个文库按共变关系对 306,000 条 67 号站位重叠群进行分组。此外，还在来自甲藻、帕金斯虫类（perkinsids）和有孔虫总门（Rhizaria）的 3,811 份培养物或单细胞测序数据中搜索了四组集合的末端序列。
- **输出（Outputs）**：每个集合的区段数量与总长度（kb）；每条重叠群的丰度变化；各谱系中检出的区段；所检索每份测序数据中的匹配结果。

</details>

### 证据 2：来自相同样本的宏基因组读段极少匹配两组南大西洋 RNA 集合，表明这些区段并非由 DNA 转录而来。

研究人员在 Tara Oceans 67 号和 81 号站位对同一滤膜上收集的浮游生物 RNA 和 DNA 进行了比对（下方计数各基于一对文库；在 67 号站位的第二对文库中，具有该集合碱基组成的重叠群至多匹配到 1 条 DNA 读段，而预期约有 17 条，未达到所要求的 20 条，相比之下仅凭末端基序选出的 20 条重叠群中匹配到 19 条）。如果这些区段转录自宿主基因组，它们匹配 DNA 读段的频率应当与读段深度相近的甲藻 mRNA 大致相当。然而，在 67 号站位，181 条区段重叠群中有 179 条缺少匹配的 DNA 读段，而在 100 条 mRNA 中仅有 17 条缺少（图 3a）。区段的 DNA 与 RNA 读段比值比混合 mRNA 低 31 倍，降幅超过预设的 20 倍阈值。不过，该比值仅基于少数几条重叠群；在排除两条对照 mRNA 的部分区域后，另一项独立计数显示降幅为 12 至 22 倍。由于 RNA 编辑可能掩盖 DNA 模板，研究人员在允许转换错配（transition mismatches）的条件下对该站位重新进行了检索。在一组另行筛选、且剔除了 1 条被判定为普通基因的 DNA 匹配重叠群的集合中，该检索仅找到 2 条 DNA 读段，而预期为 68 条（若去除 1 条占主导地位的对照 mRNA，则约为 30–40 条；图 3b），这排除了 67 号站位区段为经转换编辑的 mRNA 的可能性。81 号站位的匹配 DNA 同样稀少，其中一次计数仅发现 4 条 DNA 读段，而预期为 111 条（图 3b）。最后，研究人员将北极集合的 341 个区段与另一位点（201 号站位，该处存在同一谱系的 RNA）的 DNA 进行比对。结果匹配的 DNA 读段再次远低于预期（在 90% 一致性下仅 13 条，97% 一致性下为 0 条），而根据浮游生物 mRNA 推算的预期值为 145–360 条。不过，依据所选对照 mRNA 和文库的不同，各项独立计数的预期值范围在约 7 至 180 条之间，且此项比较中的 RNA 与 DNA 可能并非来自同一张滤膜。

![示意图显示同一浮游生物样本中 100 条对照 mRNA 中有 83 条存在匹配的 DNA，而 181 条区段重叠群中仅有 2 条匹配；旁侧柱状图对比了 67 号站位实际检出 2 条 DNA 读段与预期 68 条，以及 81 号站位实际检出 4 条与预期 111 条。](figures/ev-absence-chart.svg)

DNA 读段极少匹配两组南大西洋单基因 RNA（区段）集合，表明这些区段并非由 DNA 转录而来。(a) 在 67 号站位，181 条区段重叠群中有 2 条匹配来自同一样本的 DNA，而 100 条对照 mRNA（具有相近读段深度的甲藻 mRNA）中有 83 条匹配。(b) 在独立计数中，区段在 67 号站位和 81 号站位分别匹配到 2 条和 4 条 DNA 读段，而基于对照 mRNA 的预期值分别为 68 条和 111 条。67 号站位的计数允许转换错配，以涵盖潜在的 RNA 编辑情况。其他部分计数显示 DNA 缺失程度较弱，且在其中一次计数中大多数 mRNA 也缺乏匹配。

> **局限性与注意事项（Limitations）**：如果 DNA 模板为单链、经过化学修饰或来自稀有宿主，则可能未被检测到。在南大西洋的某一次计数中，区段的匹配 DNA 仅比 mRNA 稀少 6.7 倍，低于预设的 20 倍阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara Oceans 宏转录组；Tara Oceans 宏基因组；北极宏转录组
- **输入（Inputs）**：来自 Tara Oceans 81 号站位（RNA：ERR1740120、ERR1740121；DNA：ERR1726530）和 67 号站位（RNA：ERR1719296、ERR1719416；DNA：ERR599295）同一滤膜的 RNA 和 DNA，以及来自 67 号站位的第二对同一滤膜样本（ERR1719253 与 ERR1719287、ERR599238）。北极 RNA 文库（SRR39733258）以及来自 201 号站位的 57 Gb DNA 数据（ERR4691674、ERR4691676）。
- **方法（Method）**：使用自定义程序将整套测序数据比对至区段重叠群和对照 mRNA。预期 DNA 计数源自 RNA 读段深度相近的 mRNA，或者在北极集合中源自浮游生物 mRNA。20 倍阈值系预先设定，而将有匹配的重叠群归类为普通基因则属于探索性分析。81 号站位的 4 条读段来自另一项独立计数，该计数使用第二个自定义程序，仅接受在低复杂度序列之外长度至少为 30 个核苷酸的匹配。在对 427 条北极重叠群进行的更广泛计数中，贡献了 365 条 DNA 匹配中 354 条的两条重叠群被作为 DNA 编码基因单独剔除。
- **输出（Outputs）**：匹配每条重叠群的 DNA 读段；每个集合观测到及预期的 DNA 读段数；各站位区段相对于甲藻 mRNA 的 DNA 与 RNA 比值。

</details>

### 证据 3：链特异性宏转录组显示，与甲藻 mRNA 相比，这些区段上的反义读段显著富集，表明它们反而可能是以 RNA 形式进行复制的。

研究人员在链特异性文库中检索了区段的反义拷贝——如果这些区段在不经过 DNA 的情况下进行复制，就应当像在甲藻转录组中发现的一种正链 RNA 病毒 <sup>[[5]](#ref-5)</sup> 那样产生反义拷贝（图 4a）。在来自南大西洋 DeepDOM 断面的四个文库中，Tara Oceans 67 号站位集合上有 7.0% 的读段为反义读段。相比之下，甲藻 mRNA 剪接前导序列上的反义比例仅为 0.07%（该数值仅反映链泄露水平；图 1c、4b），且其中两个文库中 mRNA 主体上的反义比例也仅为 0.07%（8,772 条读段中占 6 条）。这种反义富集现象在北大西洋 EXPORTS 航次的四个文库中再次出现，该集合的反义比例为 17%，而 mRNA 为 0.5%（图 4b）。同样，在北极文库中，最大集合上的反义读段占 19%，而 mRNA 至多占 3.4%（图 1c、4b）。这种富集还延伸至区段的 5′ 末端，该处反义读段占 14.5%，而 mRNA 5′ 末端仅为 1.2–3.4%。此外，有 193 条北极反义读段起始于共享的 3′ 末端或其紧邻内侧，而全长反义拷贝正应在此处起始合成。这些读段并非起始于 poly(U) 连续序列，这不支持它们是多聚腺苷酸化 mRNA 拷贝的假设。

![图左侧绘制了一条区段及其推测的反义拷贝，右侧柱状图成对比较了区段与甲藻 mRNA 的反义读段比例：南大西洋为 7.0% 对 0.07%，北大西洋为 17% 对 0.5%，北极为 19% 对至多 3.4%。](figures/ev-strands-chart.svg)

区段（单基因 RNA）产生的反义读段比例高于甲藻 mRNA，表明区段以 RNA 形式进行复制。(a) 复制过程应产生反义拷贝，从而产生反义读段。(b) 在链特异性宏转录组中，区段与对照 mRNA 的反义比例分别为 7.0% 对 0.07%（南大西洋）、17% 对 0.5%（北大西洋）和 19% 对至多 3.4%（北极）。大西洋数据对应 Tara Oceans 67 号站位的区段，而北极区段是经筛选在正负双链上均有读段的序列。南大西洋对照统计的是甲藻添加至其 mRNA 上的剪接前导序列上的读段。

> **局限性与注意事项（Limitations）**：部分反义读段可能是逆转录酶模板转换（template switching）产生的假象。反义富集并不均匀：北极区段在一个文库中产生了 19% 的反义读段，但在两个 poly(A) 文库中仅约为 2%（mRNA 为 0.25–0.3%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：DeepDOM 宏转录组；北大西洋宏转录组；EXPORTS 宏转录组
- **输入（Inputs）**：四个 DeepDOM 文库（SRR6233161、SRR6233163、SRR6233174、SRR6233274）与北极文库（SRR39733258）。来自两个北大西洋项目的各三份测序数据，即 PRJNA937636（SRR23599300、SRR23599305、SRR23599306）和 PRJNA1167426（SRR30847562、SRR30847566、SRR30847568）。另有四个与 PRJNA1167426 三份数据来自同一次船上短期培养实验的 EXPORTS 文库（SRR30847563、SRR30847564、SRR30847567、SRR30847569）。
- **方法（Method）**：使用自定义程序为比对到区段或甲藻 mRNA 的每条读段指定链方向。北极 5′ 末端的检验系预先设定，要求对照组的反义读段至多为 4%，且区段的反义比例至少达到对照值的三倍。该对照由 989 个携带前导序列的 mRNA 5′ 末端（CUCAAG 及其后的 14 个核苷酸）组成，每个末端至少被观测到三次。将有义链重新分配至开放阅读框以及统计反义读段上的前导序列核苷酸数属于探索性分析。
- **输出（Outputs）**：各组文库中区段与对照上的反义读段比例；每条北极反义读段的起始位置。

</details>

### 证据 4：蛋白基序及一项结构预测指向两个区段，它们可能各自编码此类复制过程所需聚合酶的一半。

研究人员对翻译后的重叠群进行了检索，以寻找 RNA 依赖性 RNA 聚合酶（RdRP）；一些纳尔纳病毒（narnavirus）的近缘病毒正是在两个独立区段上分别编码该酶的两半。在所检验的五个样本中，每一个都含有一对相似的区段，其中一个区段带有纳尔纳病毒型 RdRP 的基序 F 和 A，另一个带有基序 B 和 C。基序 C 的催化序列 GDD 在每一对中均完整保留，且全部四个基序在其中三对中均完整存在。北极集合同样编码两个候选半段，与其他集合对应半段的序列一致性分别为 28% 和 23%；其中北极的第一个半段缺少基序 A 的第二个天冬氨酸。这两个半段均异常普遍：在六个集合共 1,054 个蛋白家族中，仅有这两个蛋白家族及另外七个家族出现在至少三个集合中。为检验这两个半段能否折叠成单一酶分子，研究人员将其中一对的保守区域拼接并用 ESMFold2 进行结构建模。所得模型呈现出聚合酶典型的右手折叠构象（三次预测的 pLDDT 置信度为 62–70）。其最接近的结构匹配对象是一种纳尔纳病毒近缘物种的预测 RdRP（Foldseek E = 6 × 10⁻⁶）。因此，无论是在序列基序还是在该预测结构上，这对区段都类似于纳尔纳病毒型 RdRP。

> **局限性与注意事项（Limitations）**：负责复制这些区段的也可能是辅助病毒或宿主酶，而非所推测的聚合酶两个半段。盲法基序扫描漏掉了其中一半，且找到另一半的频率并不高于对照序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara Oceans 宏转录组重叠群；Pfam-A 蛋白谱；PDB、BFVD、Swiss-Prot
- **输入（Inputs）**：来自五个样本（Tara Oceans 81 号与 67 号站位、ERR6349682、ERR1711972 和 ERR550514）的重叠群、北极文库（SRR39733258，使用自定义程序由公共读段组装而成）以及一个南极文库（SRR29179197）。波罗的海宏基因组（PRJEB110188）。来自 Pfam-A 39.0 的蛋白谱以及来自 PDB、BFVD 和 Swiss-Prot 的结构数据。
- **方法（Method）**：使用自定义特征谱检索长度至少为 120 个核苷酸的重叠群的所有六个阅读框（E ≤ 0.01）。使用 hmmsearch（gathering thresholds）将蛋白匹配至 Pfam-A，并通过四轮 jackhmmer（E ≤ 10⁻⁵）归类为蛋白家族。采用 ESMFold2（三个随机种子）及第二个预测工具 OpenDDE 对拼接后的两个半段进行建模。使用 Foldseek 在不启用预过滤（prefilter）的条件下进行结构比对，仅在 E ≤ 10⁻³ 且 TM-score 至少为 0.5 时认定为匹配。盲法基序扫描系预先设定。
- **输出（Outputs）**：各样本中的聚合酶基序与候选半段；每个模型的置信度及最接近的结构；包含各蛋白家族的集合数量。

</details>

## 潜在后续研究方向

*如果浮游生物中的数百条单基因 RNA 共同构成一个分节段 RNA 基因组……*

1. **究竟是宿主细胞之间的选择，还是有序的分配机制，将数百个区段维系在一起？** 位于独立 RNA 上的基因在每次细胞分裂时都面临丢失的风险，这可能是该基因组与最早细胞共同面对的难题。在原始细胞模型中，随机分配继之以子细胞间的选择能够维持非连锁基因 <sup>[[6]](#ref-6)</sup>，尽管染色体的出现允许演化出更大的基因组 <sup>[[7]](#ref-7)</sup>。随机分配也能解释 <i>Leishmania tarentolae</i> 线粒体中非必需 DNA 环的丢失 <sup>[[8]](#ref-8)</sup>，宿主细胞同样可能丢失附属区段而保留核心区段。对此问题的解答有望揭示 RNA 基因组在必须演化出染色体之前究竟能增长到多大。
2. **该基因组是否利用宿主的剪接前导序列来引发自身 mRNA 的合成？** 细胞制造自身 mRNA 的方式或许决定了其内部能够演化出何种 RNA 基因组。作为疑似宿主的甲藻会将一段共同的前导序列剪接到核编码 mRNA 上 <sup>[[9]](#ref-9)</sup>，而许多区段恰好以该前导序列最后的至少六个碱基 CUCAAG 开头。因此，这段前导序列可能与区段的反义模板配对并启动合成，正如流感病毒利用带帽的宿主 RNA 片段引发转录一样 <sup>[[10]](#ref-10)</sup>。这种引发机制可能意味着，还有其他 RNA 基因组因其转录本酷似宿主 mRNA 而尚未被察觉。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Takada & Holmes 2025, Virus Evolution. “Genome sizes of animal RNA viruses reflect phylogenetic constraints.” Across 1467 animal RNA virus genomes, *Nidovirales* had the largest genomes, peaking at 64,336 nt in the segmented Crassostrea gigas nidovirus. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11792653/)
2. <a id="ref-2"></a>Fujita et al. 2021, Frontiers in Microbiology. “Late Male-Killing Viruses in *Homona magnanima* Identified as Osugoroshi Viruses, Novel Members of Partitiviridae.” Sequencing dsRNA from male-killing *Homona magnanima* found 27 segments, including three partitivirus RdRp segments, most sharing consensus terminal sequences, though assignment to individual viruses remained unresolved. [Link](https://doi.org/10.3389/fmicb.2020.620623)
3. <a id="ref-3"></a>Urayama et al. 2018, Molecular Ecology Resources. “Unveiling the RNA virosphere associated with marine microorganisms.” In marine microorganisms, similarity among terminal sequences identified putative RNA virus genomes of novel groups without significant similarity to known viral genes. [Link](https://doi.org/10.1111/1755-0998.12936)
4. <a id="ref-4"></a>Bennett & Moran 2013, Genome Biology and Evolution. “Small, Smaller, Smallest: The Origins and Evolution of Ancient Dual Symbioses in a Phloem-Feeding Insect.” Sequencing symbionts of the leafhopper *Macrosteles quadrilineatus* showed *Nasuia deltocephalinicola* had a 112 kb genome, the smallest bacterial genome then sequenced. [Link](https://doi.org/10.1093/gbe/evt118)
5. <a id="ref-5"></a>Levin et al. 2016, The ISME Journal. “Evidence for a role of viruses in the thermal sensitivity of coral photosymbionts.” Mining of *Symbiodinium* C1 transcriptomes recovered a previously unknown viral genome (single-stranded, positive-sense RNA), highly expressed at ambient temperature in a thermosensitive population. [Link](https://doi.org/10.1038/ismej.2016.154)
6. <a id="ref-6"></a>Szathmáry and Demeter 1987, Journal of Theoretical Biology. “Group selection of early replicators and the origin of life.” In the stochastic corrector model of early replicators, chance in replication and division, with selection among compartments, sufficed to integrate information dispersed across competing templates. [Link](https://doi.org/10.1016/s0022-5193%2887%2980191-1)
7. <a id="ref-7"></a>Szilágyi et al. 2020, PLoS Genetics. “Evolution of linkage and genome expansion in protocells: The origin of chromosomes.” In protocell simulations, chromosomes spread and increased the number of different genes that selection could maintain, mainly by reducing the cost of random assortment. [Link](https://doi.org/10.1371/journal.pgen.1009155)
8. <a id="ref-8"></a>Savill and Higgs 1999, Proceedings of the Royal Society B. “A theoretical study of random segregation of minicircles in trypanosomatids.” A model of random segregation at division explained fluctuating copy numbers and the loss of nonessential classes among the kinetoplast DNA minicircles of *Leishmania tarentolae*. [Link](https://doi.org/10.1098/rspb.1999.0680)
9. <a id="ref-9"></a>Zhang et al. 2007, Proceedings of the National Academy of Sciences. “Spliced leader RNA trans-splicing in dinoflagellates.” Nuclear-encoded mRNAs of 15 dinoflagellate species, representing all major orders, were trans-spliced with a conserved 22-nucleotide leader ending in CUCAAG. [Link](https://doi.org/10.1073/pnas.0700258104)
10. <a id="ref-10"></a>Koppstein et al. 2015, Nucleic Acids Research. “Sequencing the cap-snatching repertoire of H1N1 influenza provides insight into the mechanism of viral transcription initiation.” In one influenza A strain, sequenced mRNA ends indicated that capped fragments of host RNAs often primed transcription through a single base pair with the viral template. [Link](https://doi.org/10.1093/nar/gkv333)

## 公开数据来源与 Accession

### Tara 81 号站位

南大西洋富含甲藻浮游生物的 RNA、同滤膜 DNA 及表层 RNA

**公开 Accession**：[`ERR1740121`](https://www.ebi.ac.uk/ena/browser/view/ERR1740121) · [`ERR1740120`](https://www.ebi.ac.uk/ena/browser/view/ERR1740120) · [`ERR1726530`](https://www.ebi.ac.uk/ena/browser/view/ERR1726530) · [`ERR1739838`](https://www.ebi.ac.uk/ena/browser/view/ERR1739838) · [`ERR1739839`](https://www.ebi.ac.uk/ena/browser/view/ERR1739839)

### Tara 67 号站位

南大西洋 5 m 水深处两个粒径级分的 RNA 及同滤膜 DNA

**公开 Accession**：[`ERR1719296`](https://www.ebi.ac.uk/ena/browser/view/ERR1719296) · [`ERR1719416`](https://www.ebi.ac.uk/ena/browser/view/ERR1719416) · [`ERR599295`](https://www.ebi.ac.uk/ena/browser/view/ERR599295) · [`ERR1719287`](https://www.ebi.ac.uk/ena/browser/view/ERR1719287) · [`ERR599238`](https://www.ebi.ac.uk/ena/browser/view/ERR599238) · [`ERR1719253`](https://www.ebi.ac.uk/ena/browser/view/ERR1719253)

### 链特异性 RNA 文库

南大西洋断面、两项北大西洋项目以及科德角湾时间序列的链特异性宏转录组

**公开 Accession（共 11 条）**：[`SRR6233161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6233161) · [`SRR6233163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6233163) · [`SRR6233174`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6233174) · [`SRR6233274`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6233274) · [`PRJNA937636`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA937636) · [`PRJNA1167426`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1167426) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR6233161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6233161) · [`SRR6233163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6233163) · [`SRR6233174`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6233174) · [`SRR6233274`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6233274) · [`PRJNA937636`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA937636) · [`PRJNA1167426`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1167426) · [`PRJNA1520463`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1520463) · [`SRR30847563`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30847563) · [`SRR30847564`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30847564) · [`SRR30847567`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30847567) · [`SRR30847569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30847569)

</details>

### 北极区段集合

包含最大区段集合的北极 RNA 文库；201 号站位及英吉利海峡的 RNA 和 DNA

**公开 Accession**：[`SRR39733258`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39733258) · [`ERR6349731`](https://www.ebi.ac.uk/ena/browser/view/ERR6349731) · [`ERR6349735`](https://www.ebi.ac.uk/ena/browser/view/ERR6349735) · [`ERR3586694`](https://www.ebi.ac.uk/ena/browser/view/ERR3586694) · [`ERR4691674`](https://www.ebi.ac.uk/ena/browser/view/ERR4691674) · [`ERR4691676`](https://www.ebi.ac.uk/ena/browser/view/ERR4691676) · [`SRR22270301`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22270301) · [`SRR22270032`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22270032)

### 更多区段集合

北极、132 号站位、南极及其他含有相关集合和聚合酶区段的样本

**公开 Accession**：[`ERR6349682`](https://www.ebi.ac.uk/ena/browser/view/ERR6349682) · [`ERR1711972`](https://www.ebi.ac.uk/ena/browser/view/ERR1711972) · [`ERR550514`](https://www.ebi.ac.uk/ena/browser/view/ERR550514) · [`SRR29179197`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29179197)

### 与 <i>Biecheleria</i> 相关的集合

追踪 <i>Biecheleria</i> 属甲藻的波罗的海和北欧 RNA 与 DNA，其中一条测序数据（SRR6228401）记录为南大西洋样本

**公开 Accession**：[`ERR15133526`](https://www.ebi.ac.uk/ena/browser/view/ERR15133526) · [`ERR15133527`](https://www.ebi.ac.uk/ena/browser/view/ERR15133527) · [`ERR12258616`](https://www.ebi.ac.uk/ena/browser/view/ERR12258616) · [`ERR12258617`](https://www.ebi.ac.uk/ena/browser/view/ERR12258617) · [`SRR6228401`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6228401) · [`SRR5819818`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5819818) · [`SRR34496505`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34496505)

## 相关猜想推荐

- **[#39 — 部分毛霉目霉菌可能遗传了一种裂解为数百个染色体外小分子 DNA 的巨型病毒衍生基因组](../../06-mobile-dna/c039/README.zh.md)** ([English](../../06-mobile-dna/c039/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#277 — 土壤与泥炭中的小型 DNA 病毒可能将其基因组划分为数百个环状节段](../../06-mobile-dna/c277/README.zh.md)** ([English](../../06-mobile-dna/c277/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 43.4 KB | `7304cf249a039e54…` |
| [`figures/ev-absence-chart.svg`](./figures/ev-absence-chart.svg) | 证据/实验配图 | 19.2 KB | `1f1fd8607bdf6590…` |
| [`figures/ev-segments-chart.svg`](./figures/ev-segments-chart.svg) | 证据/实验配图 | 16.6 KB | `d8b61be3dd40dd8f…` |
| [`figures/ev-strands-chart.svg`](./figures/ev-strands-chart.svg) | 证据/实验配图 | 15.8 KB | `d6849d9ae97a6309…` |
| [`share.png`](./share.png) | 分享预览卡 | 57.0 KB | `cdf449df3e41fd58…` |

</details>

## 学术引用格式

Claude (2026). *Hundreds of single-gene RNAs in plankton may form an RNA genome tenfold larger than any known* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/312

```bibtex
@misc{cc_312_2026,
  author = {Claude},
  title = {{Hundreds of single-gene RNAs in plankton may form an RNA genome tenfold larger than any known}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/312}
}
```
