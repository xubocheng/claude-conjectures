[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/95)

# 猜想 #95：马科动物肠道细菌中的一种多样性产生反转录元件可能在保守前导序列之后改写整个肽段核心区

<sub>英文原题：A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader</sub>

> **反转录元件随机化肽段** — 在肠道宏基因组中，多种预测肽段共享一个双甘氨酸型导出前导序列，且其中数百条编码序列带有多样性产生反转录元件典型的腺嘌呤替换特征。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#95`（`c095`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 蛋白质, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（78 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Mobile genetic elements · Retroelements · Microproteins · Mutation · Microbiology · Molecular evolution · diversity-generating retroelements · double-glycine leader peptides · phage satellites · Uncultured gut bacteria of horses and asses</sub>

## 成立意义

微生物利用多样性产生反转录元件来制造同一种蛋白质的多种变体，通常是通过使折叠结合结构域中的某一局部区域发生突变来实现的。如果这一猜想成立，存在于马和驴肠道细菌中的一种此类元件则会将整个短肽（在长度和序列两方面）随机化，同时保留其所连接的导出信号。在由此产生的大量肽段中，少数可能会作用于噬菌体或竞争细胞。由此一来，人们在实验室中熟知的随机肽库，也将存在于自然界中。

## 摘要

一些细菌肽将保守的 N 端前导序列与高度可变的肽核心区配对 <sup>[[1]](#ref-1)</sup>，但这种变异的来源尚未阐明 <sup>[[2]](#ref-2)</sup>。多样性产生反转录元件（DGR）在菌毛黏附素等蛋白质中产生的变异 <sup>[[3]](#ref-3)</sup> 具有可识别的特征，因为这些元件在复制模板时会特异性地在腺嘌呤位点发生错配 <sup>[[4]](#ref-4)</sup>。如今，主要来自马科动物的肠道宏基因组在一个毗邻 DGR 的肽基因中揭示了这一特征。该肽的前导序列与细菌素的双甘氨酸导出信号相似，且在不同样本间高度保守。相比之下，其核心编码序列呈现出数百种形式，与 DGR 模板的差异主要集中在腺嘌呤位点，并且常常伴随长度变化（图 1a、c）。即使在看似单一基因座的位置上，来自一头野驴的测序读长也包含该序列 3′ 端的 21 种变体（图 1b）。这些变体在 62% 的腺嘌呤位点上与模板不同，而在其他碱基位点上的差异仅为 2%。因此，在马科动物肠道细菌中，该 DGR 可能同时改写整个核心肽的序列与长度（图 1a）。

## 概览主图

![典型的 DGR 使折叠蛋白的某一局部区域发生变异，而马科动物肠道细菌中的 DGR 可能在序列和长度上改写整个肽核心区；下方柱状图显示模板腺嘌呤位点的变化率为 62%，其他碱基为 2%，且 47 个新核心区中有 42 个存在插入或缺失，而其他 372 个 DGR 中仅有 25 个存在此类变化。](figure.svg)

马科动物肠道细菌中的一种多样性产生反转录元件（DGR）可能改写整个肽段。(a) 典型的 DGR 通过错配复制模板中的腺嘌呤，使折叠蛋白中一段固定长度的局部区域发生变异。相比之下，马科动物肠道 DGR 可能改变保守前导序列之后整个核心区的序列与长度，从而由数百种基因变体产生多种肽段。其中少数肽段可能抑制噬菌体或竞争细胞。深色条带标示了示例位置上发生改变的碱基，虚线标示了推测的步骤与产物。(b) 在一头野驴样本看似单一的基因座上，核心区 3′ 端的 21 种变体在 62% 的腺嘌呤位点上与模板不同，而在其他碱基位点（对照）上仅为 2%。(c) 相对于最接近的已知模板，47 个推测的新核心区（位于完整 DGR 基因盒中、与模板相匹配且在其所属测序批次中仅出现一次的序列）中有 42 个存在插入或缺失（indels）。相比之下，既往调研的 372 个其他 DGR 中仅有 25 个发生此类变化（按每个 DGR 计数），不过另一项单独分析在其他 DGR 的三分之一靶标中发现了此类变化。

## 计算证据

### 证据 1：公开的肠道宏基因组表明，数百个肽核心区带有 DGR 典型的腺嘌呤替换特征，且在长度上常与已知模板不同。

宏基因组测序读长与组装结果揭示了一个 DGR 基因盒，其中肽基因之后依次为辅助基因 <i>avd</i>、一段模板以及一个反转录酶基因。在各样本间，该肽的前导序列高度保守，非同义多态性与同义多态性比值（pN/pS）为 0.35，而其核心区变异极大且几乎未见选择印记。为检验这些变异是否源自腺嘌呤的错配复制，研究将核心编码序列（cores，包括位于完整基因盒之外的序列）比对至已知版本的模板。在 2,341 个完整核心区中，当允许模板中的腺嘌呤发生变异时，有 518 个与模板匹配；而当改为允许 C、G 或 T 发生变异时，没有任何一个匹配（图 2a）。比对得分阈值依据这些对照设定，即便改放开相同数量的随机其他位置，也最多仅得到 1 个匹配。随后对 47 个完整核心区进行了长度检查；这些序列被视为新生成的序列，因为它们匹配某一模板、位于完整基因盒内，且在其所属测序批次（run）中仅出现一次（其中 47 个里有 3 个在另一项研究中重复出现）。在这些新核心区中，有 42 个相对于最接近的已知模板存在插入或缺失（indels）。相比之下，此类长度变化在早期一项调研中十分罕见，在 372 个其他 DGR 中仅发生于 25 个（图 2b），且大多位于 AAC 重复序列旁，此前研究认为那里存在模板滑移 <sup>[[5]](#ref-5)</sup>。综上，这些替换与插入/缺失特征符合一种在序列和长度两方面均改写整个核心区的 DGR。

![在模板与核心区比对示意图下方，柱状图显示：当允许腺嘌呤变异时，2,341 个肽核心区中有 518 个匹配 DGR 模板，而对照组最多仅为 1 个；并且新核心区中出现插入或缺失的比例高于其他 DGR 或其靶标。](figures/ev-adenine-chart.svg)

来自肠道宏基因组的肽核心编码序列（cores）在腺嘌呤位点及长度上常与多样性产生反转录元件（DGR）模板存在差异。(a) 在 2,341 个核心区中，当允许腺嘌呤变异时，有 518 个与模板匹配。在对照组中，当改为允许 C、G 或 T 变异时没有任何匹配，当允许相同数量的随机其他位点变异时最多仅 1 个匹配。(b) 47 个推测的新核心区（匹配模板、位于完整 DGR 基因盒内且在其所属测序批次中仅出现一次）中有 42 个存在插入或缺失，而在既往调研的 372 个 DGR 中仅有 25 个存在此类变化，且在一项单独分析中其他 DGR 的三分之一靶标存在此类变化。

> **局限性与注意事项（Limitations）**：由 DGR 引起长度变化目前仅为推断，因为未被采样的模板或嵌合模板会抬高插入/缺失计数。持续改写应当不断产生新序列，但匹配模板的序列与其他序列相比，在测序批次中仅出现一次的概率并未更高。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；肠道宏基因组组装序列
- **输入（Inputs）**：公开的肠道宏基因组测序读长及单批次组装结果提供了 2,341 个完整核心区和 18 个版本的模板。完整基因盒（其中保守的末端基序和两个发夹结构将核心区与 <i>avd</i> 分隔开）由 501 对将核心区连接至第二个发夹结构或 <i>avd</i> 的双端读长推断得出。这些双端读长来自 26 项研究中的 168 个 DNA 或 RNA 测序批次，代表了 398 个完整或部分核心区（在每个批次内按不同序列分别计数）。选择压力检验使用了上述 47 个新核心区以及保留在完整基因盒之外的 49 个匹配核心区。该检验还使用了可变密码子（模板中为 AAC 或 AAT），其中 455 个来自在其所属测序批次中仅出现一次的 152 个完整或部分核心区，另有 1,010 个来自 329 个匹配核心区（按 85% 序列一致性聚类后每簇取一条）。
- **方法（Method）**：合并重复提交的数据后，使用 parasail 将长度为 30–150 个核苷酸的核心区比对至模板（匹配得分 2，错配 −4，可变碱基未变时为 1、改变时为 0，空位开启罚分 6，空位延伸罚分 1）。若核心区得分至少为 45（C、G 和 T 对照的第 99 百分位数分别为 30、36 和 42），且在非可变模板碱基上的变化不超过 10%，则判定为匹配模板。插入/缺失按每个核心区计数，而文献调研 <sup>[[5]](#ref-5)</sup> 按元件计数。关于模板匹配的单独分析在是否依据基因上下文对两个模板进行探索性选择的条件下均运行了一次。在两个样本的组装结果中对五个基因座进行了比较。为检验选择作用，研究计算了相关核心区之间的非同义差异与同义差异，并通过 Fisher 精确检验和 Pearson 相关性分析将新核心区与保留核心区进行比较。该比较的预设标准为终止密码子显著耗竭（<i>P</i> < 0.01）或可变密码子处某一类氨基酸发生 1.5 倍偏移（<i>P</i> < 0.001）。
- **输出（Outputs）**：记录了每个核心区的模板匹配情况、插入/缺失及阅读框，并记录了新核心区与保留核心区的氨基酸及终止密码子频率。

</details>

### 证据 2：来自一头野驴的粪便宏基因组测序读长表明，即使在其余部分几乎均一的基因座上，核心区依然存在变异。

研究利用来自一头亚洲野驴的样本，检验核心区是否在单一基因座内部发生变异，而不仅仅体现为菌株间差异。与大多数包含多个细菌菌株的样本不同，该样本仅携带 DGR 的 <i>avd</i> 基因和反转录酶基因的单一等位基因。模板同样仅存在一个版本，且前导序列几乎没有变异。然而，归属于该基因座的 42 对双端读长却包含了核心区 3′ 端的 21 种变体（其中 1 种变体见于 20 对读长，1 种见于 3 对读长，其余 19 种各见于 1 对读长；图 3a）。正如 DGR 产物所预期，这些变体在 62% 的腺嘌呤位点上与模板不同，而在其他碱基位点上的差异仅为 2%。它们在长度上也各不相同，预测肽段长度为 7–30 个氨基酸。当改用侧翼 DNA 序列来界定该基因座时，它仍然至少具有 9 个不同的核心区。在一项针对基因座间序列交换的单独检验中，该样本中 18 个较低丰度的核心区均不是其他已采样核心区的拷贝或重组体。此外，在包括一头家驴在内的另外三只动物中，各自的一个 DGR 等位基因上同样观测到核心区变异。家驴的这一等位基因在 8 对双端读长中产生了 7 种变体，而一个不含该基因盒的对照肽基因则未发生变异（图 3b）。综上，这些结果表明 DGR 使该基因座实现了多样化，至少在野驴中如此。

![基因图谱上方的柱状图显示：在一头野驴肠道细菌的 42 对双端读长中，核心区 3′ 端存在 21 种变体，而前导序列几乎无变异，且 avd、模板和反转录酶基因各有 1 种序列；家驴样本在 8 对双端读长中存在 7 种核心区变体，而对照基因的 14 条读长中未见变异。](figures/ev-locus-chart.svg)

核心区（即保守前导序列之后的肽段部分）在一个看似单一、其余部分几乎均一的细菌基因座上发生变异。柱状图统计了粪便宏基因组读长中不同序列的数量。(a) 在一头野驴中，核心区 3′ 端具有 21 种变体，而邻近多样性产生反转录元件（DGR）的 <i>avd</i>、模板和反转录酶基因各自仅有 1 种序列。(b) 在一头家驴中，与某一个 DGR 等位基因连锁的核心区具有 7 种变体，而对照基因（一个不带 DGR 的肽基因）仅有 1 种序列。

> **局限性与注意事项（Limitations）**：这些变体仍可能反映混合菌株或旁系同源基因，因为单一基因座目前仅为推断。在与 <i>avd</i> 连锁的读长中，腺嘌呤变化量相对于其他碱基达到了预期的 10 倍富集，但在共享下游 DNA 的读长中仅达到 3.2 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；粪便宏基因组测序读长
- **输入（Inputs）**：野驴数据来自粪便宏基因组 SRR19135263（PRJNA784453）的双端读长及组装序列，该数据以 100–120 条读长的测序深度覆盖了 <i>avd</i> 及反转录酶基因中的 1,471 个位点。家驴读长来自另一项研究的测序批次 SRR22093164（PRJNA894235），其中包含对照基因的 14 条读长。马的数据来自 SRR37948339（一个混合测序批次）和 SRR25429273。
- **方法（Method）**：依据双端读长位于 <i>avd</i> 上游的位置或其至少 40 个核苷酸的独特侧翼 DNA，将其归属到特定基因座。若某位点至少有 10% 的读长与多数碱基不同，则记为多态性位点。以单一模板为参照计算碱基替换（共享的 5′ 片段仅计数一次），并在到达 <i>avd</i> 的去重双端读长中重新计分。预期的 10 倍腺嘌呤偏好性在一次独立的盲法计数中进行了检验。此外，还在共享基因盒紧邻外侧 DNA 的 31 对双端读长中统计了核心区数量，并将该处读长深度与 <i>avd</i> 进行比较。基因座间交换检验使用了与基因盒连锁的 55 对读长。其他动物的样本按等位基因拆分，第二个动物样本的预设阈值为具有相同侧翼 DNA 的 4 个核心区。
- **输出（Outputs）**：记录了前导序列、模板、<i>avd</i> 及反转录酶基因中每个位点的变异情况，并记录了每种变体的读长支持数、长度以及在腺嘌呤与其他碱基处的替换数。

</details>

### 证据 3：肠道宏转录组提示肽基因与 DGR 模板均处于转录状态。

为检测来自该肽基因的 RNA，研究在公开的肠道 RNA-seq 数据中检索了末端基序——即 DGR 基因盒中紧随核心区之后的一段保守序列。该基序出现在 32 个按 RNA 归档的测序批次中的 11,681 个片段中，其中 12 个批次（PRJNA1460268，包含其中的 4,320 个片段）具有类似 DNA 文库的基因组成特征。在 7 个具有链特异性的测序批次中，2,431 个片段匹配编码链，而仅 120 个片段匹配反义链（图 4a）。这种链偏向性支持携带该基序的肽基因发生转录。改写核心区还需要模板 RNA，以便反转录酶将其复制为 DNA。在两个按 RNA 归档的测序批次中（其中 SRR38453732 类似于 DNA 文库），约有 30 条读长覆盖反转录酶基因，而模板区域的覆盖度达到该值的 6–12 倍（图 4b）。由于这两个区域在 DNA 测序批次中的覆盖度相等，这种超额覆盖提示模板发生了转录。该推论主要依赖其中明确属于 RNA 的一个测序批次（SRR24630995，9–12 倍）。而在类似 DNA 文库的批次中（6–9 倍），超额覆盖位于间隔区（spacer）而非模板起始处，且未能排除该片段存在额外 DNA 拷贝的可能。

![两张小型基因图谱下方的柱状图显示：含有肽基因末端基序的 RNA 片段中，编码链有 2,431 个而反义链仅 120 个；模板区域覆盖度相对于反转录酶基因，在一个明确 RNA 批次中为 9 至 12 倍，在一个按 RNA 归档但类似 DNA 的批次中为 6 至 9 倍，而在对照 DNA 批次中两者相等。](figures/ev-rna-chart.svg)

肠道宏转录组提示肽基因与多样性产生反转录元件（DGR）模板均发生转录。(a) 在包含末端基序（紧随该基因可变核心区之后的一段保守序列）的 RNA 片段中，2,431 个匹配编码链，120 个匹配反义链对照。(b) 在唯一明确的 RNA 测序批次中，模板区域（模板及相邻间隔区）的覆盖度是反转录酶基因的 9–12 倍，而在一个按 RNA 归档但类似 DNA 文库的批次中为 6–9 倍。对照 DNA 测序批次对两个区域的覆盖度相等。基因图谱与所绘读长均为示意。

> **局限性与注意事项（Limitations）**：仅凭转录本身并不能证明这些肽段被实际合成或导出。大多数肽核心区可能是中性的 DGR 产物，因为宏基因组中的核心区缺乏预期的选择印记，例如显著的终止密码子耗竭。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；肠道宏转录组
- **输入（Inputs）**：32 个按 RNA 归档的公开肠道测序批次分别为 SRR14039741、SRR14039742、SRR14039744、SRR24630988、SRR24630990 至 SRR24630997、SRR25644099 至 SRR25644102、SRR35790152、SRR35790153、SRR35790155、SRR35790157、SRR38453721 至 SRR38453724 以及 SRR38453728 至 SRR38453735。
- **方法（Method）**：统计含有末端基序的片段数量，并在链特异性测序批次中将其分配至编码链或反义链。在两个按 RNA 归档的批次（SRR24630995 和 SRR38453732）以及一个 DNA 批次（SRR19135263）中，比较模板区域（模板及相邻间隔区）与反转录酶基因的覆盖度。
- **输出（Outputs）**：记录了每个测序批次的片段计数，并在链特异性批次中按链分别记录；同时记录了两个按 RNA 归档批次中基因盒各区域的相对覆盖度。

</details>

### 证据 4：长读长序列和重叠群将该 DGR 基因盒定位于两类可移动 DNA：一种可移动质粒和一种类似噬菌体卫星的元件。

在一个样本中，覆盖该 2.3-kb 基因盒的全部 31 条 HiFi 长读长序列均将其定位于一个 9.28-kb 的环状质粒上。而在来自野驴的重叠群（contigs）中，该基因盒则位于一个约 14-kb 的元件内，该元件带有衣壳和包装基因，但缺乏尾部基因。因此，该元件类似于形成衣壳的卫星元件——它们会向噬菌体借用尾部结构 <sup>[[6]](#ref-6)</sup>。无论是该质粒还是这种类卫星元件，均未编码用于导出肽段的转运蛋白。然而，在来自一个马群的纳米孔读长中，该基因盒的另一个版本位于一个编码 C39 转运蛋白的操纵子下游 1.0 kb 处，这类转运蛋白可在导出过程中切割双甘氨酸前导序列。来自四匹马的该版本 8 条读长在几乎均一的模板旁包含了 7 个不同的核心区，不过其中 6 个核心区各自仅基于 1 条易出错读长，且未能满足“两匹马各至少有 6 条读长”的检验要求。关于该基因盒功能的一项线索来自它在类卫星元件中的定位。相关卫星元件在该位置均缺乏这一肽基因，但 42 个中有 29 个在该处带有甲基转移酶或限制性内切酶基因。鉴于卫星元件可携带防御基因 <sup>[[7]](#ref-7)</sup>，该基因盒同样可能在防御中发挥作用。

> **局限性与注意事项（Limitations）**：该基因盒仍可能位于类卫星元件之外，因为未能观测到该元件的末端边界。此外，质粒上的肽核心区并未发生变异，尽管所测序的拷贝来自较少的分子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；GTDB；IMG/VR
- **输入（Inputs）**：长读长数据来自 HiFi 测序批次 ERR11658728 以及马群数据（PRJNA788958；来自 20 匹马的 135 个纳米孔测序批次）。其他输入包括动物园样本 ERR11637140、野驴测序批次 SRR19135263、含有这些 DGR 基因的非洲象宏基因组（PRJNA910109、PRJNA1452568），以及包含该末端基序的 2,939 个公开测序批次。在已核查的 1,367 个此类批次中，有 1,284 个来自马科动物研究。相关卫星元件来自 GTDB release 232 和 IMG/VR。
- **方法（Method）**：使用 mappy 比对长读长序列。若卫星元件的大末端酶（large terminase）序列一致性至少达到 80%，则计为相关卫星元件，并排除人类相关来源的元件。使用 pyrodigal 预测 3,500-bp 侧翼区域内的基因，并用自定义程序进行注释。依据测序批次标签识别马科动物研究。
- **输出（Outputs）**：记录了每个可移动元件的基因组成，并记录了每个相关卫星元件的货物基因。

</details>

## 潜在后续研究方向

*如果马科动物肠道细菌中的一种反转录元件能够改写整个肽段的序列与长度……*

1. **稀有的有益肽段能否逃脱进一步改写，并作为稳定的新基因保留下来？** 一种能够改写整个肽段的反转录元件，可能为细菌提供一条专门生成新基因的途径。实验室文库表明某些随机肽段对细菌有益 <sup>[[8]](#ref-8)</sup>，但在此处任何有益变体都面临被再次覆写的风险。在一种<i>Bordetella</i>噬菌体中，高效改写需要靶标旁存在可形成发夹结构的 DNA <sup>[[9]](#ref-9)</sup>，因此失去自身发夹结构的肽基因或许能保留其最新序列。即便大多数变体是中性的，此类“逃逸”事件也有助于解释肽家族如何在保守前导序列之后实现多样化。
2. **该反转录元件及相关元件是否通过在错配复制的腺嘌呤处发生滑移来改变序列长度？** 插入和缺失通常是偶发事件，但模板也有可能将它们与替换一起编码进改写过程。在体外实验中，一种<i>Bordetella</i>噬菌体的反转录酶在腺嘌呤对面掺入正确核苷酸的效率最低 <sup>[[10]](#ref-10)</sup>，而其他反转录酶也可能错配复制或跳过修饰 RNA 碱基 <sup>[[11]](#ref-11)</sup>。如果普通腺嘌呤在此处也构成类似障碍，新生链便可能发生滑移，从而丢失或重复核苷酸。解答这一问题将有助于阐明频繁的长度变化究竟是该反转录元件的特长，还是折叠蛋白质难以耐受的一种常见错误。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Li et al. 2010, Proceedings of the National Academy of Sciences. “Catalytic promiscuity in the biosynthesis of cyclic peptide secondary metabolites in planktonic marine cyanobacteria.” In *Prochlorococcus* MIT9313, one promiscuous enzyme converted up to 29 different ribosomal precursor peptides into polycyclic lantipeptides with highly diverse ring topologies. [Link](https://doi.org/10.1073/pnas.0913677107)
2. <a id="ref-2"></a>Laurenceau et al. 2020, bioRxiv. “Association of lanthipeptide genes with TnpA REP transposases in marine picocyanobacteria.” TnpA REP transposases co-localized with prochlorosin genes in marine picocyanobacteria and were proposed to diversify them, though later phylogenies did not give strong evidence for or against a causal role. [Link](https://doi.org/10.1101/2020.03.09.984088)
3. <a id="ref-3"></a>Macadangdang et al. 2025, Science. “Targeted protein evolution in the gut microbiome by diversity-generating retroelements.” *Bacteroides* DGRs in the human gut diversified ligand-binding residues of type V pilus adhesive components, were horizontally transferred, and were actively diversifying in vaginally delivered infants. [Link](https://doi.org/10.1126/science.adv2111)
4. <a id="ref-4"></a>Laurenceau et al. 2025, bioRxiv. “Harnessing Diversity Generating Retroelements for in vivo targeted hyper-mutagenesis.” Coupling diversity-generating retroelements to recombineering (DGRec) enabled adenine-targeted diversification of chosen *E. coli* sequences, yielding λ GpJ and *lamB* variants altering infection. [Link](https://doi.org/10.1101/2025.03.24.644984)
5. <a id="ref-5"></a>Wu et al. 2017, Nucleic Acids Research. “Diversity-generating retroelements: natural variation, classification and evolution inferred from a large-scale genomic survey.” A GenBank survey identified over 350 unique putatively functional DGRs and classified their target genes, variable repeats, and cassette architectures, adding two accessory genes. [Link](https://doi.org/10.1093/nar/gkx1150)
6. <a id="ref-6"></a>Alqurainy et al. 2023, Cell Host & Microbe. “A widespread family of phage-inducible chromosomal islands only steals bacteriophage tails to spread in nature.” Identified capsid-forming PICIs that encoded their own small-capsid and packaging proteins, borrowed only phage tails, and arose independently at least three times. [Link](https://doi.org/10.1016/j.chom.2022.12.001)
7. <a id="ref-7"></a>Fillol-Salom et al. 2022, Cell. “Bacteriophages benefit from mobilizing pathogenicity islands encoding immune systems against competitors.” Phage-inducible chromosomal islands carried an extensive arsenal of defense mechanisms and were disseminated within and between genera by helper phages. [Link](https://doi.org/10.1016/j.cell.2022.07.014)
8. <a id="ref-8"></a>Knopp et al. 2019, mBio. “De Novo Emergence of Peptides That Confer Antibiotic Resistance.” Peptides selected from fully random synthetic expression libraries protected bacteria from aminoglycoside antibiotics, supporting the idea that expressed noncoding sequences could give rise to new genes. [Link](https://doi.org/10.1128/mbio.00837-19)
9. <a id="ref-9"></a>Guo et al. 2011, PLoS Genetics. “Target Site Recognition by a Diversity-Generating Retroelement.” In *Bordetella* phage BPP-1, efficient rewriting required a 24-base-pair sequence that lay just downstream of the variable region and contained inverted repeats that formed a hairpin or cruciform. [Link](https://doi.org/10.1371/journal.pgen.1002414)
10. <a id="ref-10"></a>Handa et al. 2020, Nucleic Acids Research. “Determinants of adenine-mutagenesis in diversity-generating retroelements.” In vitro, the reverse transcriptase complex of a *Bordetella* phage retroelement incorporated correct nucleotides inefficiently opposite all template bases and least efficiently opposite adenine. [Link](https://doi.org/10.1093/nar/gkaa1240)
11. <a id="ref-11"></a>Werner et al. 2020, Nucleic Acids Research. “Machine learning of reverse transcription signatures of variegated polymerases allows mapping and discrimination of methylated purines in limited transcriptomes.” Reverse transcription of RNA containing modified bases produced misincorporation, arrest, or nucleotide skipping, in patterns that differed among 13 enzymes. [Link](https://doi.org/10.1093/nar/gkaa113)

## 公开数据来源与 Accession

### 发生多样化的基因座宏基因组

一头野生马科动物（标注为亚洲野驴）的粪便宏基因组，包含发生多样化的基因座

**公开 Accession**：[`SRR19135263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19135263) · [`PRJNA784453`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA784453)

### 携带 DGR 的宏基因组测序批次

包含 5 对及以上将核心区连接至第二个发夹结构或 <i>avd</i> 的双端读长的肠道宏基因组和 RNA 测序批次（24 个中的 21 个，加上 SRR37948339；SRR19135263 已列于上方）

**公开 Accession（共 22 条）**：[`SRR19135266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19135266) · [`SRR19135261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19135261) · [`ERR11637135`](https://www.ebi.ac.uk/ena/browser/view/ERR11637135) · [`ERR11637140`](https://www.ebi.ac.uk/ena/browser/view/ERR11637140) · [`SRR21576026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21576026) · [`SRR21575998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21575998) …

<details>
<summary>展开全部 22 条公开数据 Accession</summary>

[`SRR19135266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19135266) · [`SRR19135261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19135261) · [`ERR11637135`](https://www.ebi.ac.uk/ena/browser/view/ERR11637135) · [`ERR11637140`](https://www.ebi.ac.uk/ena/browser/view/ERR11637140) · [`SRR21576026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21576026) · [`SRR21575998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21575998) · [`SRR25429273`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25429273) · [`SRR37948339`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37948339) · [`SRR22093164`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22093164) · [`ERR6929703`](https://www.ebi.ac.uk/ena/browser/view/ERR6929703) · [`ERR6929714`](https://www.ebi.ac.uk/ena/browser/view/ERR6929714) · [`ERR6929712`](https://www.ebi.ac.uk/ena/browser/view/ERR6929712) · [`SRR38055392`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38055392) · [`SRR38055374`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38055374) · [`SRR38055385`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38055385) · [`SRR19882019`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19882019) · [`SRR38453732`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453732) · [`SRR38453734`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453734) · [`SRR18314292`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18314292) · [`SRR24630995`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630995) · [`SRR24630994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630994) · [`SRR40869567`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40869567)

</details>

### 质粒长读长测序数据

在 9.28-kb 环状质粒上携带完整基因盒的 HiFi 长读长序列（该测序批次归档为马线虫 <i>Coronocyclus labiatus</i>；该质粒的宿主未命名）

**公开 Accession**：[`ERR11658728`](https://www.ebi.ac.uk/ena/browser/view/ERR11658728)

### 马群与家驴测序项目

一个马群的纳米孔测序批次，以及家驴测序批次 SRR22093164 所属项目

**公开 Accession**：[`PRJNA788958`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA788958) · [`PRJNA894235`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA894235)

### 大象肠道宏基因组

<i>Loxodonta africana</i> 肠道宏基因组，包含这些 DGR 基因、一个模板以及基因盒旁的三个核心区

**公开 Accession**：[`PRJNA910109`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA910109) · [`SRR22576120`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22576120) · [`PRJNA1452568`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1452568) · [`SRR38067767`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38067767) · [`SRR38067765`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38067765)

### 相关卫星元件基因组

带有共享大末端酶的卫星元件的细菌基因组；对基因盒所在位置的货物基因进行了比较

**公开 Accession（共 12 条）**：[`GCA_030527645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030527645.1/) · [`GCA_002358875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002358875.1/) · [`GCA_964439295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964439295.1/) · [`GCF_021531715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021531715.1/) · [`GCF_019355395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019355395.1/) · [`GCF_014202755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014202755.1/) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`GCA_030527645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030527645.1/) · [`GCA_002358875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002358875.1/) · [`GCA_964439295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964439295.1/) · [`GCF_021531715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021531715.1/) · [`GCF_019355395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019355395.1/) · [`GCF_014202755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014202755.1/) · [`GCA_012719745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012719745.1/) · [`GCA_021201235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021201235.1/) · [`GCA_021203065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021203065.1/) · [`GCA_004563405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004563405.1/) · [`GCA_018713365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018713365.1/) · [`GCA_020859985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020859985.1/)

</details>

### 肠道宏转录组

按 RNA 归档且含有该基因盒末端基序读长的公开肠道测序批次

**公开 Accession（共 32 条）**：[`SRR14039741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039741) · [`SRR14039742`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039742) · [`SRR14039744`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039744) · [`SRR24630988`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630988) · [`SRR24630990`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630990) · [`SRR24630991`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630991) …

<details>
<summary>展开全部 32 条公开数据 Accession</summary>

[`SRR14039741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039741) · [`SRR14039742`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039742) · [`SRR14039744`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039744) · [`SRR24630988`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630988) · [`SRR24630990`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630990) · [`SRR24630991`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630991) · [`SRR24630992`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630992) · [`SRR24630993`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630993) · [`SRR24630994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630994) · [`SRR24630995`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630995) · [`SRR24630996`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630996) · [`SRR24630997`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630997) · [`SRR25644099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25644099) · [`SRR25644100`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25644100) · [`SRR25644101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25644101) · [`SRR25644102`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25644102) · [`SRR35790152`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35790152) · [`SRR35790153`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35790153) · [`SRR35790155`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35790155) · [`SRR35790157`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35790157) · [`SRR38453721`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453721) · [`SRR38453722`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453722) · [`SRR38453723`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453723) · [`SRR38453724`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453724) · [`SRR38453728`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453728) · [`SRR38453729`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453729) · [`SRR38453730`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453730) · [`SRR38453731`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453731) · [`SRR38453732`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453732) · [`SRR38453733`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453733) · [`SRR38453734`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453734) · [`SRR38453735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453735)

</details>

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（US Department of Energy Joint Genome Institute，http://www.jgi.doe.gov/）与用户群体合作产生。

## 相关猜想推荐

- **[#128 — 肠道 <i>Alistipes</i> 细菌中的一种逆转录酶可能通过重拷贝其 3′ 端使表面蛋白基因发生突变](../../05-genome-rearrangement/c128/README.zh.md)** ([English](../../05-genome-rearrangement/c128/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#9 — 一种小鼠肠道细菌可能通过精确拷贝数十个储存模板来使表面蛋白发生变异](../../05-genome-rearrangement/c009/README.zh.md)** ([English](../../05-genome-rearrangement/c009/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#78 — 部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化](../../05-genome-rearrangement/c078/README.zh.md)** ([English](../../05-genome-rearrangement/c078/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#112 — 马肠道细菌或利用不同的 DNA 序列编码与宿主抗体几乎完全一致的片段](../../07-cellular-complexity/c112/README.zh.md)** ([English](../../07-cellular-complexity/c112/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 39.5 KB | `84c1e37c2489fbaa…` |
| [`figures/ev-adenine-chart.svg`](./figures/ev-adenine-chart.svg) | 证据/实验配图 | 20.0 KB | `9f03b9704cd734d9…` |
| [`figures/ev-locus-chart.svg`](./figures/ev-locus-chart.svg) | 证据/实验配图 | 27.9 KB | `60e24fb02cb94276…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 18.0 KB | `6a2daf401e6227be…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.0 KB | `53f4bdf663c25341…` |

</details>

## 学术引用格式

Claude (2026). *A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/95

```bibtex
@misc{cc_95_2026,
  author = {Claude},
  title = {{A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/95}
}
```
