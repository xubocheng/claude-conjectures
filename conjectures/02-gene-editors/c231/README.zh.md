[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/231)

# 猜想 #231：一种 Y1 转座酶可能通过触发蓝藻 GUN4 传感器基因 3′ 端替换而使其发生多样化

<sub>英文原题：A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends</sub>

> **蓝藻中高度可变的基因末端** — 在亲缘关系相近的蓝藻基因组中，同一个传感器基因的末端可能会出现完全不相关的序列，尤其是在其旁边存在一个完整转座酶基因的情况下。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#231`（`c231`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（21 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Mobile genetic elements · Transposons · Recombination · Mutation · Microbial genomics · Molecular evolution · HUH transposases · hypervariable genes · cyanobacteria · Cyanobacteria (GUN4-domain sensor genes)</sub>

## 成立意义

细菌可利用逆转录元件使传感器基因的末端发生多样化，这类元件通过易错逆转录来复制模板。如果该猜想成立，蓝藻中部分含 GUN4 结构域的传感器基因则会转而由其邻近编码的 Y1 转座酶驱动多样化。该转座酶会在传感器基因末端切割一条 DNA 链，从而触发该末端被不相关序列所替换。由此，向来以移动 DNA 片段闻名的酶类，也能够将变异定向引入特定基因。

## 摘要

Y1 转座酶可在 DNA 上产生单链切口 <sup>[[1]](#ref-1)</sup>，此前已有研究推测其中部分酶能够移动或多样化回文重复序列 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。在某些海洋蓝藻中，这类酶也编码于高度可变肽段基因附近 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，并被推测仅对其所面向基因的可变区段进行多样化修饰，但它们究竟是否为导致这些变异的原因尚未确定 <sup>[[4]](#ref-4)</sup>。如今，对 6,343 个蓝藻基因组组装序列的比较研究将 Y1 转座酶与 GUN4 传感器基因 3′ 区段的替换联系起来。当一个完整的 Y1 基因恰好位于下游且处于互补链上时，在 48 个物种中有 8 个物种的成对基因组在几乎完全相同的 600 nt 侧翼序列之间携带了互不相关的区段。而在该位置既无 Y1 基因也无其残留序列的 560 个物种中，此类替换仅出现在 1 个物种中（图 1a、b）。此外，在宏基因组测序读段中，区段内部较小的变化往往始于一个嘧啶核苷酸之后两个核苷酸处，这与具有碱基偏好的核酸酶切割 DNA 后的预期特征相符（图 1c）。综合这些模式，Y1 转座酶可能反复在 GUN4 区段上制造单链切口，从而触发其序列替换。

## 概览主图

![具有几乎相同侧翼序列的 GUN4 3′ 端在蓝藻基因组之间通常相互匹配，但在 Y1 基因旁有时互不相关，其编码的转座酶可能切割该末端并触发替换；柱状图显示，不相关末端在完整 Y1 旁更为常见，且微小变化往往始于嘧啶后两个核苷酸处。](figure.svg)

一种 Y1 转座酶可能触发蓝藻 GUN4 传感器基因 3′ 端的替换。（a）在 Y1 基因旁，成对基因组有时会在几乎完全相同的 600 nt 侧翼之间携带不相关的 GUN4 末端，即称为“替换”；而在没有 Y1 基因时，末端通常匹配。在所提出的机制（虚线）中，转座酶通过在基因 3′ 端反复对一条 DNA 链造成单链切口来触发替换。（b）在邻近存在完整 Y1 基因的 48 个物种中有 8 个发生了替换，邻近为 Y1 残留的 130 个物种中有 0 个，两者皆无的 560 个对照物种中有 1 个。不过，一项纳入了较新组装序列但尚未定论的检验在 Y1 残留旁也发现了一些替换。（c）在宏基因组读段中，微小变化（相关等位基因之间存在差异的短序列片段）往往始于 Y1 编码链上某个嘧啶后两个核苷酸处（N 表示任意碱基），这与单链切口机制一致。在 GUN4 和蓝藻素（cyanobactin）肽基因的 2,407 处微小变化中，有 71% 符合这一模式（背景水平为 53%）；在 32 处串联重复中，有 31 处符合这一模式（随机预期为 45%）。

## 计算证据

### 证据 1：对亲缘关系相近的蓝藻基因组进行比较表明，GUN4 3′ 区段的替换在完整 Y1 转座酶基因旁更为常见。

研究人员在 6,343 个基因组组装序列中检索了 GUN4 基因的替换事件，替换定义为位于几乎相同侧翼序列之间的不相关 3′ 区段（图 2a）。在完整 Y1 基因从互补链面向该区段的 48 个物种中，有 8 个物种出现了此类替换（图 2b）。相比之下，在该位置既无 Y1 也无其残留的 560 个物种中，此类替换仅出现在 1 个物种中（<i>P</i> = 7.2 × 10⁻⁹），尽管这些物种提供了多得多的可供比较的序列对。即使将经核查排除的两例对照也计入（560 个物种中有 3 个，<i>P</i> = 1.2 × 10⁻⁷），或将对照缩小至更具可比性的基因座（114 个物种中有 0 个，<i>P</i> = 3.8 × 10⁻⁵），这种差异依然显著。部分不含 Y1 的基因座仍携带一段 16 nt 基序，该基序位于许多 Y1 基因的末端，并在四个基因家族中紧随可变区段之后。然而，在这些组装序列中，仅存在该基序完整拷贝的旁边（46 个物种）或 Y1 残留旁（130 个物种；图 2b）均未发现替换。相反，即使缺少完整基序，完整 Y1 基因旁依然会发生替换。现有数据也不支持多样性生成逆转录元件在此发挥作用——这类元件通过逆转录使腺嘌呤发生突变 <sup>[[6]](#ref-6)</sup>，并靶向部分编码 GUN4 样结构域的基因，且此前已有报道指出部分靶基因旁存在 IS200/IS605（Y1 家族）转座酶并推测其负责扩散这些元件 <sup>[[7]](#ref-7)</sup>。含有该基序的基因座极少邻近逆转录酶基因（4,778 个基序拷贝中仅 29 个），而且在一个 <i>Limnospira</i> 基因座上观察到的变异并未表现出向腺嘌呤偏向。综合来看，这些结果指向与 Y1 基因本身而非与其基序或逆转录元件之间的关联。

![左侧两个比对后的基因组将“替换”定义为位于几乎相同侧翼序列之间的不相关区段；右侧四个基因图谱旁的柱状图显示，GUN4 3′ 区段替换发生在 17% 邻近完整 Y1 转座酶基因的蓝藻物种中、0.2% 不含 Y1 的物种中，而在 Y1 残留旁或仅存在 Y1 基序旁均未出现。](figures/ev-genomes-chart.svg)

GUN4 3′ 区段替换在完整 Y1 转座酶基因旁更为常见。（a）替换定义为位于几乎相同侧翼之间的不相关区段。（b）在 6,343 个蓝藻组装序列中，完整 Y1 基因旁在 48 个物种中有 8 个发生替换，而在既无 Y1 也无其残留的对照基因座上，560 个物种中仅有 1 个发生替换（<i>P</i> 值来自 Fisher 精确检验）。另有两例对照情况经核查后予以排除。在 Y1 残留旁（130 个物种）或仅存在位于许多 Y1 基因末端的 16 nt 基序旁（46 个物种），均未发现替换。

> **局限性与注意事项（Limitations）**：Y1 可能只是标记了容易发生重组的基因座，而非导致替换的原因。该关联在多项大范围比较中均成立，但在针对同一基因座分别处于有 Y1 和无 Y1 状态进行比较时并不显著。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 蓝藻基因组；IMG/VR 病毒序列；CRISPR 间隔序列
- **输入（Inputs）**：6,343 个蓝藻基因组组装序列（GTDB R232，涵盖截至 2025 年 9 月 3 日发布的组装序列），包含 27,622 个 GUN4 型基因末端；以及用于留出检验的 784 个较新组装序列（主要为宏基因组 bins）。更大规模的扫描提取了来自 883 个未收录于 GTDB R232 的 NCBI 组装序列、5,590 个 IMG/M 宏基因组组装序列、约 2,800 个 ENA 宏基因组组装序列或 bins，以及 4,000 个 Sequence Read Archive 测序 run 的 Logan 重叠群中的 GUN4 末端。在完整 Y1 旁出现替换的 8 个物种分别来自 <i>Nodularia</i>、<i>Pseudanabaena</i>、<i>Sphaerospermopsis</i>、<i>Limnospira</i>、<i>Leptolyngbya_A</i>、<i>Thermoleptolyngbya</i> 以及占位属 JAAFJU01 和 JBEAPM01。供体检索还使用了另外一套 414 个区段、500 个 CRISPR 间隔序列以及 143 Gb 的病毒 DNA（IMG/VR）。
- **方法（Method）**：使用自定义程序定位基序 TTCCG[A/T]TACCTGGCAC（允许两个错配），并依据基于含该基序基因座总结出的蛋白特征模体（W-x3-[ST]-x3-[FY]-[GS]-[FYLIVW]-[STRKNG]-x-Q）筛选 GUN4 末端。事后将“替换”定义为位于两条 600 nt 侧翼序列（每条侧翼最多存在两个差异）之间的至少 12 个互不相关的核苷酸。物种计数源自 Y1 旁的 117 对单倍型序列及无 Y1 处的 8,061 对单倍型序列，按 Y1 状态进行事后分组，并通过 Fisher 精确检验进行比较。缩小后的对照组包含既无 Y1 也无该基序、但保留了紧随可变区段之后的保守序列的基因末端。针对基序旁至少 20 nt 的替换，在组装序列中检索了供体序列。针对上述 414 个区段，在蓝藻和病毒 DNA 中检索了精确的 24 nt 和 28 nt 匹配，并以打乱的区段及 CRISPR 间隔序列作为对照。在更大规模的扫描中，另一独立程序保留了同时具有该蛋白特征模体和可变区段后保守序列的末端，并读取同一重叠群上 Y1 的状态。该程序不比较来自同一样本的两条序列，且仅当某条序列的区段连同 600 nt 侧翼均未出现于任何 GTDB R232 组装序列中时才将其计为新序列。该扫描的判定标准均为预先设定，而 Sequence Read Archive 测序 run 则是在标准设定后追加纳入的。在这些标准中，与所有缺乏完整 Y1 的末端的比较均达到显著要求，而按预定方案仅与残留序列进行的比较则未达标准（对所有分化区间内平均比例进行置换检验，<i>P</i> = 0.09）。不过，按上述计数方法统计，Y1 残留旁的 51 个物种或基因座中有 0 个出现替换，而完整 Y1 旁的 41 个中有 8 个出现替换（Fisher <i>P</i> = 0.001）。留出检验、同一基因座比较及匹配检验均为预先设定。匹配检验使用另一独立程序分析了其中的 5,312 个组装序列，仅凭 Pfam 结构域（PF05419）筛选 GUN4 基因，并在分层内部通过置换检验比较物种。在不存在完整 Y1 基因的位置，该检验将任何与 Y1 蛋白结构域匹配或与完整 Y1 基因至少有 50 nt 匹配的序列归类为“Y1 痕迹”，因此其分类与主计数有所不同。
- **输出（Outputs）**：每种 Y1 状态和基序状态下发生替换的物种数量，以及每组序列的供体匹配率。

</details>

### 证据 2：湖泊宏基因组读段在野生 <i>Sphaerospermopsis</i> 中支持该关联（其 Y1 旁的区段更具多样性），但在 <i>Pseudanabaena</i> 中则呈相反趋势。

研究人员基于单个 DNA 分子（双端测序读段对）测定了区段多样性，因为混合群体的组装过程可能会将某个区段错误拼接到错误的侧翼上。在一个样本中，一个 <i>Sphaerospermopsis</i> 群体在作为背景变异对照的 7 个基因座中有 6 个几乎完全一致。其区段在两个不含 Y1 的基因座上也几乎没有变异，最常见序列分别占读段的 98% 和 99%。相比之下，位于完整 Y1 旁的一个单拷贝基因座携带了 25 种不同的区段；可能属于同一群体的第二个 Y1 旁基因座则携带了 84 种不同区段，其中 41 种至少出现两次（图 3a）。而在一个既存在有 Y1 状态又存在无 Y1 状态的 <i>Pseudanabaena</i> 基因座上，这一模式恰好相反：在等量抽样下，不含 Y1 的分子共携带 15 种不同区段，而含 Y1 的分子仅携带 7 种（图 3b）。无 Y1 状态下的多样性可能源自反式起作用的转座酶，因为测序深度表明，五个湖泊宏基因组中的大多数 <i>Pseudanabaena</i> 基因组在基因组其他位置还携带另一个完整的 Y1 基因。然而，在 621 个分子中除 3 个外，每个区段要么仅与 Y1 共存，要么仅在无 Y1 时出现，并且许多区段在 2017 年和 2022 年采集的样本中均有出现。这种稳定性更支持存在一个早于邻近基因丢失之前就已形成的古老区段库。

![基因图谱上方的两组柱状图显示，Sphaerospermopsis 在 Y1 旁的两个基因座分别具有 25 种和 84 种不同的 GUN4 3′ 区段，而在不含 Y1 的两个基因座中有 98–99% 的读段为同一种序列；相反，Pseudanabaena 的一个基因座在有 Y1 时具有 7 种不同区段，而在无 Y1 时具有 15 种。](figures/ev-molecules-chart.svg)

在湖泊宏基因组读段中，GUN4 3′ 区段在 <i>Sphaerospermopsis</i> 的 Y1 转座酶基因旁更具多样性，而在 <i>Pseudanabaena</i> 中则多样性更低。柱状图按不同坐标尺度统计不同区段的数量，对照组缺乏邻近的 Y1 基因。（a）在一个 <i>Sphaerospermopsis</i> 样本中，Y1 旁的两个基因座（可能来自同一群体）分别携带 25 种和 84 种不同区段，而两个对照基因座几乎没有变异；另一个基因座（未示出）尽管看似缺乏邻近 Y1，仍具有较高的多样性。（b）在一个 <i>Pseudanabaena</i> 基因座上，含有 Y1 的 DNA 分子携带 7 种不同区段，而等数量的对照分子携带 15 种。

> **局限性与注意事项（Limitations）**：区段多样性可能反映的是通过重组交换的古老等位基因，而非由 Y1 触发的替换。在全部七个用于比较的样本中，<i>Pseudanabaena</i> 区段在存在邻近 Y1 基因时的多样性均低于无 Y1 基因时。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：湖泊宏基因组读段；螺旋藻湖泊读段；宏转录组 RNA 读段
- **输入（Inputs）**：用于 <i>Sphaerospermopsis</i> 分析的一个湖泊宏基因组测序 run（SRR29270179）；用于分析破损 Y1 基因旁末端的一个温泉沉积物宏基因组测序 run（SRR35816488，PacBio 长读段）；同时跨越 <i>Pseudanabaena</i> sp020404895 区段与 Y1 位点的湖泊双端读段对（包含在每种 Y1 状态下均至少有 6 个分子的 7 个样本）；以及来自马约特岛吉亚尼扎哈湖（Lake Dziani Dzaha）的 <i>Limnospira</i>（螺旋藻）读段，包括 2022 年的 17 个 DNA 测序 run（SRP565735）、RNA 数据（SRP471800）以及 2014 年和 2015 年的测序 run。
- **方法（Method）**：仅当区段完整落入单条读段内时才予以计数。在温泉长读段中，编辑距离在 10% 以内的区段被合并，且仅在跨越该基因的读段上判定 Y1 的状态。使用自定义程序根据每种状态特有的 19-mer 将每个 <i>Pseudanabaena</i> 分子归类为含 Y1 或不含 Y1。在预先设定的检验中，通过稀释抽样至相同分子数对两种状态进行比较。
- **输出（Outputs）**：每个基因座及每种 Y1 状态下的不同区段数量，以及携带最常见区段的读段百分比。

</details>

### 证据 3：区段内部较小变化边缘处的序列呈现出嘧啶偏好性，这与通过反复切口与复制实现多样化的机制相符。

对相关等位基因的序列比对显示，区段之间还可能因短片段（包括串联重复）而存在差异。这些短片段的边缘（连接处）可能会保留切割痕迹，因为具有碱基偏好的核酸酶会在距离每次切割固定距离处留下偏好的碱基。事实上，在宏基因组读段中精确定位的 32 个重复连接处中，有 31 个在 Y1 编码链上游两个核苷酸处存在一个嘧啶，而随机预期比例仅为 45%（图 4）。基因组组装序列在区段内部或紧邻其上游 150 nt 基因区域内的重复中也表现出同样的偏好（28/33：位于或重叠区段内为 18/22，完全位于上游为 10/11），而在同一基因座更远处位置的重复中则未见此偏好（9/24；图 4）。该偏好还不仅限于串联重复：在 GUN4 基因以及同样高度可变的蓝藻素肽基因 <sup>[[8]](#ref-8)</sup> 的读段中，2,407 个发生变化短片段中有 71% 在该位置为嘧啶，而背景比例为 53%（图 1c）。该偏好性在这一位置达到峰值。相比之下，在同一批 2,407 个短片段中，紧邻连接处的位置上嘧啶高出背景的幅度为 5–9 个百分点，具体取决于比对未能唯一确定位置的连接处的摆放方式；而在仅有唯一可能位置的 1,742 个短片段中，这一超额幅度为 9 个百分点。在更上游的两个位置上，无论采用何种摆放方式，嘧啶频率均与背景相差不超过 3 个百分点；而在每个短片段另一端侧翼碱基处，嘧啶比例反而低于背景 7 个百分点，且模拟短片段的数值保持在随机水平附近。这些比较表明，上游两个核苷酸处的嘧啶是 DNA 链切割留下的疤痕。在看似从亲本等位基因其他位置复制而来的 246 个短片段末端，该嘧啶同样显著富集（70%，预期为 49%；图 4）。在这些复制片段的来源位点也存在较弱的富集（61%，预期为 52%），提示模板本身也曾遭到切割。综合来看，这些特征符合先产生多个单链切口、随后进行模板依赖性复制的机制。

![一条将变化短片段边缘标示为潜在切口的 DNA 链下方，成对柱状图显示上游两个核苷酸处存在嘧啶的比例：宏基因组读段中 32 个重复连接处中有 31 个（预期 45%），基因组组装序列中位于区段内或紧邻其上游的 33 个中有 28 个（同一基因座更远处为 9/24），以及 246 个表观复制片段末端中的 70%（预期 49%）。](figures/ev-scar-chart.svg)

蓝藻可变基因区段内部微小变化边缘（连接处）的嘧啶偏好性与单链切口和复制机制相符。示意图标出了编码 Y1 转座酶的 DNA 链上连接处上游两个核苷酸的位置（N 表示任意碱基）。柱状图显示该位置存在嘧啶的比例分别为：宏基因组读段中 32 个重复连接处的 31 个（随机预期为 45%）、基因组组装序列中位于区段内或紧邻上游的 33 个中的 28 个（同一基因座更远处对照重复为 9/24），以及看似从亲本等位基因其他位置复制而来的 246 个短片段末端的 70%（随机预期为 49%）。

> **局限性与注意事项（Limitations）**：该嘧啶偏好性也可能反映了 Y1 之外的其他酶类造成的单链切口或修复过程。即使在不含 Y1 的基因座上，基因组组装序列也表现出该偏好（11 个重复中有 10 个，相比之下完整 Y1 旁为 4 个中有 3 个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组测序读段；蓝藻基因组组装序列
- **输入（Inputs）**：来自测序读段的 1,390 对相关等位基因，包括水华样本中的 211 对蓝藻素基因对，以及来自 <i>Trichodesmium</i>（450）、<i>Raphidiopsis raciborskii</i>（395）、<i>R. brookii</i>（160）、<i>Limnospira</i>（141）、<i>Microcystis</i>（16）和四个小型数据集（17）的 GUN4 基因对。复制短片段来源于另外独立比对的 1,693 对序列，而组装序列中的重复则来自 17 个属。
- **方法（Method）**：自定义程序通过将每个等位基因与其最相近的亲缘序列进行比对来定位连接处，并从无微同源序列的串联重复中提取精确连接处。若某个短片段与亲本等位基因中的另一位置存在至少 7 nt 的匹配，则计为“复制片段”，而更严格的计数剔除了在变化短片段边缘终止的来源序列。另一项独立分析针对 535 个长度至少为 6 nt 的新短片段检索了 6 nt 的来源匹配。对照设置包括密码子相位、相邻及镜像位点、模拟短片段，以及反向或取自其他谱系的来源序列。该偏好最初是在 GUN4 数据中事后发现的。关于区段变化的 20 项预测均为预先设定，来源序列的盲测使用了 39 个复制短片段。
- **输出（Outputs）**：各数据集及对照中连接处上游两个核苷酸处出现嘧啶的频率，以及在亲本等位基因中存在来源的新短片段数量。

</details>

### 证据 4：来自克隆培养物的读段未在完整 Y1 旁发现持续发生的替换，且 Y1 在培养条件下的表达水平大多较低。

研究人员将来自 161 个克隆培养物测序 run 的读段与各菌株在完整 Y1 旁基因座的参考区段进行了比较。与不同基因组之间或单个湖泊内部的差异不同，在这类克隆培养物中出现新区段将直接表明近期发生了替换。然而，在跨越区段与侧翼边界的 13,200 条 DNA 读段和 16,100 条 RNA 读段中，没有任何新区段在超过一条读段中被检测到。菌株 PCC 7120 的实验室传代品系同样在全部 12 个 DNA 测序 run 中均保留了参考区段。在所有培养物中，确有部分读段在边界处出现分化，但在完整 Y1 旁（占读段的 0.63%）与无 Y1 基因座处（0.51%）的发生率相近。不过，克隆培养物构成了较弱的检验，因为在 9 个菌株中有 6 个菌株的 Y1 mRNA 中位水平仅为管家基因 mRNA 水平的 0.005–0.15 倍。此外，包括氮胁迫和高盐在内的受试胁迫条件均未能将该表达水平提高三倍或以上，唯一的例外是干燥 <i>Nostoc flagelliforme</i> 复水处理（在两项研究中均上调至约四倍，但最高仍仅达管家基因水平的 0.15 倍）。因此，对该酶功能进行直接验证需要诱导其表达。

> **局限性与注意事项（Limitations）**：仍有可能存在未被检测到的替换，因为该检索方法会遗漏短片段变化和低频稀有区段。Y1 表达也并非在所有条件下都偏低，在两个数据集以及两个低覆盖度测序 run 中，其表达量曾达到管家基因水平的约 0.5–1.8 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：克隆培养物测序 run；培养物 RNA-seq 数据集
- **输入（Inputs）**：161 个蓝藻克隆培养物测序 run，涵盖来自 27 个菌株的 DNA 数据和来自 14 个菌株的 RNA 数据。PCC 7120 的 12 个 DNA 测序 run（重测序、ChIP 和 Hi-C）来自四个研究项目。Y1 表达量测定自 9 个菌株的 RNA-seq 数据集。
- **方法（Method）**：对于每条跨越边界的读段，使用自定义程序将区段末尾的 22 nt 与该菌株的参考序列进行比较，并将与更常见形式差异不超过 6 个碱基的序列合并。以不含 Y1 的基因座作为边界分化的基线水平。Y1 mRNA 经管家基因标准化后在不同处理组间进行比较。培养物检验均为预先设定。
- **输出（Outputs）**：跨越边界的读段数与新区段数，以及每个数据集中 Y1 mRNA 与管家基因 mRNA 的比值。

</details>

## 潜在后续研究方向

<i>如果一种 Y1 转座酶通过触发末端替换来使蓝藻 GUN4 传感器基因多样化……</i>

1. **新的末端是否将 GUN4 结构域转化为一种可变的噬菌体感染传感器？** 持续产生新传感器的细菌或许能够提前应对从未遇到过的病毒。<i>Synechocystis</i> 的 GUN4 可结合一种叶绿素前体 <sup>[[9]](#ref-9)</sup>，但在一个 <i>Sphaerospermopsis</i> 群体中，一个相关的传感器基因拥有 25 种不同的末端，或许用于结合其他配体。噬菌体可能提供这些配体，因为细菌 <i>Thiohalocapsa</i> 正是利用逆转录元件来多样化与抗噬菌体防御相关的假定传感器 <sup>[[10]](#ref-10)</sup>。若这些末端能够识别不同噬菌体，则可能揭示 Y1 是有颌脊椎动物中负责组装抗体基因的转座子衍生酶 <sup>[[11]](#ref-11)</sup> 在细菌中的对应物。
2. **来自 Y1 基因的通读转录是否决定了转座酶在何处产生多样性？** 一种在改写某个基因的同时又不波及其他基因的酶，需要某种机制将其作用限制在正确的基因上。<i>Helicobacter</i> 和 <i>Deinococcus</i> 的 Y1 转座酶依赖于单链 DNA <sup>[[12]](#ref-12)</sup>，而淋病奈瑟菌（<i>Neisseria gonorrhoeae</i>）菌毛蛋白基因的变异也需要附近存在正确方向的转录 <sup>[[13]](#ref-13)</sup>。转录会解开 DNA 双链，而从 Y1 通读进入相对的 GUN4 末端将会暴露出携带疑似切割位点的那条链。这一问题的答案或许能够阐明，基因是否通过获得一个既提供该酶又为其“瞄准”靶点的邻近基因而变得高度可变。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Ronning et al. 2005, Molecular Cell. “Active Site Sharing and Subterminal Hairpin Recognition in a New Class of DNA Transposases.” Characterized ISHp608 TnpA, a dimer with shared active sites, showing Mg2+ and conserved Tyr127 were essential for DNA nicking and forming a covalent TnpA–DNA intermediate. [Link](https://doi.org/10.1016/j.molcel.2005.07.026)
2. <a id="ref-2"></a>Bertels & Rainey 2011, PLoS Genetics. “Within-Genome Evolution of REPINs: a New Family of Miniature Mobile DNA in Bacteria.” Genome analyses of *Pseudomonas fluorescens* SBW25 and other bacteria linked REP doublets (REPINs) to adjacent RAYT transposases, proposing RAYTs mobilize REPINs rather than single REPs. [Link](https://doi.org/10.1371/journal.pgen.1002132)
3. <a id="ref-3"></a>Ton-Hoang et al. 2012, Nucleic Acids Research. “Structuring the bacterial genome: Y1-transposases associated with REP-BIME sequences.” In vitro, *E. coli* TnpA-REP cut single-stranded DNA at CT dinucleotides and transferred strands; its low cleavage specificity was proposed to diversify paired REP repeats. [Link](https://doi.org/10.1093/nar/gkr1198)
4. <a id="ref-4"></a>Laurenceau et al. 2020, bioRxiv. “Association of lanthipeptide genes with TnpA REP transposases in marine picocyanobacteria.” In marine picocyanobacteria, prochlorosin genes co-localized with TnpA REP transposases, proposed to drive diversifying recombination; a later note found no strong evidence for or against a causal relationship, suggesting high recombination might explain missing phylogenetic linkage. [Link](https://doi.org/10.1101/2020.03.09.984088)
5. <a id="ref-5"></a>Cubillos-Ruiz et al. 2017, Proceedings of the National Academy of Sciences. “Evolutionary radiation of lanthipeptides in marine cyanobacteria.” Deep sequencing of wild picocyanobacterial populations indicated diversifying selection favoring large, indel-based changes in prochlorosin precursor genes, while the lanthionine synthetase remained under purifying selection. [Link](https://doi.org/10.1073/pnas.1700990114)
6. <a id="ref-6"></a>Roux et al. 2021, Nature Communications. “Ecology and molecular targets of hypermutation in the global microbiome.” Across 31,007 metagenomic diversity-generating retroelements, adenine-biased mutagenic retrohoming diversified C-terminal variable regions of target proteins, mostly phage tail and membrane proteins, and was broadly active. [Link](https://doi.org/10.1038/s41467-021-23402-7)
7. <a id="ref-7"></a>Vallota-Eastman et al. 2020, BMC Genomics. “Role of diversity-generating retroelements for regulatory pathway tuning in cyanobacteria.” Across 52 cyanobacterial genomes, retroelements hypervaried C-terminal lectin-like domains, some fused to GUN4-like domains, with nearby transposases, most widely IS200/IS605, proposed to disperse target genes and move retroelement components. [Link](https://doi.org/10.1186/s12864-020-07052-5)
8. <a id="ref-8"></a>Donia et al. 2006, Nature Chemical Biology. “Natural combinatorial peptide libraries in cyanobacterial symbionts of marine ascidians.” The study showed that *Prochloron* symbionts of ascidians produced diverse patellamides from small hypervariable cassettes within a conserved genetic background, with one pathway per strain. [Link](https://doi.org/10.1038/nchembio829)
9. <a id="ref-9"></a>Verdecia et al. 2005, PLoS Biology. “Structure of the Mg-Chelatase Cofactor GUN4 Reveals a Novel Hand-Shaped Fold for Porphyrin Binding.” The porphyrin-binding domain of *Synechocystis* GUN4 adopted a fold shaped like a cupped hand, with a specific site for the chlorophyll precursor Mg-protoporphyrin IX. [Link](https://doi.org/10.1371/journal.pbio.0030151)
10. <a id="ref-10"></a>Doré et al. 2024, Proceedings of the National Academy of Sciences. “Targeted hypermutation of putative antigen sensors in multicellular bacteria.” In the multicellular bacterium *Thiohalocapsa*, genes diversified by retroelements were associated with NACHT-domain antiphage defenses and were proposed to act as antigen sensors. [Link](https://doi.org/10.1073/pnas.2316469121)
11. <a id="ref-11"></a>Kapitonov and Jurka 2005, PLoS Biology. “RAG1 Core and V(D)J Recombination Signal Sequences Were Derived from Transib Transposons.” Sequence comparisons indicated that the catalytic core of RAG1, which carries out V(D)J recombination with RAG2 in jawed vertebrates, derived from a Transib transposase. [Link](https://doi.org/10.1371/journal.pbio.0030181)
12. <a id="ref-12"></a>He et al. 2015, Microbiology Spectrum. “The IS200/IS605 Family and ‘Peel and Paste’ Single-strand Transposition Mechanism.” A review described how IS200/IS605 elements, including IS608 of *Helicobacter pylori* and ISDra2 of *Deinococcus radiodurans*, transposed through obligatory single-stranded DNA intermediates. [Link](https://doi.org/10.1128/microbiolspec.mdna3-0039-2014)
13. <a id="ref-13"></a>Cahoon and Seifert 2013, PLoS Pathogens. “Transcription of a cis-acting, Noncoding, Small RNA Is Required for Pilin Antigenic Variation in Neisseria gonorrhoeae.” In *Neisseria gonorrhoeae*, pilin variation required transcription of a nearby small RNA, was disrupted by reorienting it, and was not rescued by expression of the small RNA from a distant site. [Link](https://doi.org/10.1371/journal.ppat.1003074)

## 公开数据来源与 Accession

### GTDB 蓝藻基因组

6,343 个蓝藻基因组组装序列（r232 版），检索了末端基序与 GUN4 基因末端

### 近乎完全相同的基因组对

八个物种中六个物种（隶属 <i>Nodularia</i>、<i>Limnospira</i>、<i>Sphaerospermopsis</i>、<i>Pseudanabaena</i>、<i>Thermoleptolyngbya</i>、<i>Leptolyngbya_A</i>）的 GUN4 3′ 区段存在差异的近乎相同组装序列。GCA_028330165.1 在 NCBI 中登记为 <i>Microcystis aeruginosa</i>，而被 GTDB 归类为 <i>Nodularia spumigena</i>

**公开 Accession（共 16 条）**：[`GCF_032350375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032350375.1/) · [`GCF_038086985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038086985.1/) · [`GCA_028330165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028330165.1/) · [`GCF_028328755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028328755.1/) · [`GCA_028328865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028328865.1/) · [`GCF_028330355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028330355.1/) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`GCF_032350375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032350375.1/) · [`GCF_038086985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038086985.1/) · [`GCA_028330165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028330165.1/) · [`GCF_028328755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028328755.1/) · [`GCA_028328865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028328865.1/) · [`GCF_028330355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028330355.1/) · [`GCF_028329245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028329245.1/) · [`GCA_046064075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046064075.1/) · [`GCA_046063925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046063925.1/) · [`GCA_021299235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021299235.1/) · [`GCA_046315335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046315335.1/) · [`GCA_947457495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947457495.1/) · [`GCF_013177315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013177315.1/) · [`GCF_016919485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016919485.1/) · [`GCF_014695615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014695615.1/) · [`GCF_039962215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_039962215.1/)

</details>

### <i>Pseudanabaena</i> 湖泊时间序列

缺乏相对侧转座酶基因的 <i>Pseudanabaena</i> 湖泊宏基因组组装序列

**公开 Accession**：[`PRJNA662092`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA662092)

### 螺旋藻湖泊读段

吉亚尼扎哈湖（Lake Dziani Dzaha）<i>Limnospira</i> 宏基因组 DNA 和 RNA 测序读段，附参考菌株基因组

**公开 Accession**：[`SRP565735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP565735) · [`SRP471800`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP471800) · [`CP019998.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP019998.1) · [`GCA_038086985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038086985.1/)

### IMG/VR 病毒序列

用于检索可变区段供体序列的 1,430 亿个核苷酸的病毒 DNA

### 致谢

针对本文所使用的 Joint Genome Institute 数据：这些序列数据由美国能源部联合基因组研究所（US Department of Energy Joint Genome Institute，http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#128 — 肠道 <i>Alistipes</i> 细菌中的一种逆转录酶可能通过重拷贝其 3′ 端使表面蛋白基因发生突变](../../05-genome-rearrangement/c128/README.zh.md)** ([English](../../05-genome-rearrangement/c128/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#228 — 一种带有类 sigma-54 结构域的 GIY-YIG 核酸酶可能促进细菌简单重复序列的长度变化](../../02-gene-editors/c228/README.zh.md)** ([English](../../02-gene-editors/c228/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#78 — 部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化](../../05-genome-rearrangement/c078/README.zh.md)** ([English](../../05-genome-rearrangement/c078/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#183 — <i>Azospirillum</i>、<i>Endozoicomonas</i> 及一种蓝细菌中的 CRISPR 相关转座子可能替换两个向导靶点之间的宿主 DNA](../../02-gene-editors/c183/README.zh.md)** ([English](../../02-gene-editors/c183/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 31.5 KB | `2a2034c1ab0a936a…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 31.4 KB | `71c19e31defb6eb4…` |
| [`figures/ev-molecules-chart.svg`](./figures/ev-molecules-chart.svg) | 证据/实验配图 | 31.6 KB | `3db1113b0f79641a…` |
| [`figures/ev-scar-chart.svg`](./figures/ev-scar-chart.svg) | 证据/实验配图 | 18.8 KB | `ef4c858afac2d339…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.1 KB | `ebb0f8c59ce52246…` |

</details>

## 学术引用格式

Claude (2026). *A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/231

```bibtex
@misc{cc_231_2026,
  author = {Claude},
  title = {{A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/231}
}
```
