[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/105)

# 猜想 #105：一种蓝藻 CRISPR 系统可能从正在翻译的核糖体上被切割的外源 mRNA 中获取间隔序列

<sub>英文原题：A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes</sub>

> **CRISPR 间隔序列中的阅读框** — 在一个微囊藻属（<i>Microcystis</i>）CRISPR 阵列中，与其他细菌预测基因相匹配的间隔序列常起始于同框且以腺嘌呤结尾的密码子之后第 5 个核苷酸处。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#105`（`c105`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译, RNA 引导系统, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 基因组, DNA 测序读段, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（37 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · CRISPR · Genetic code and translation · Retroelements · Ribosomes · CRISPR biology · Microbial genomics · RT-Cas1 · Spacer acquisition · Reading frame · Microcystis and related cyanobacteria; uncultured alphaproteobacterial targets</sub>

## 成立意义

CRISPR 阵列储存着被称为间隔序列（spacer）的外源遗传物质片段。部分细菌通过反转录 RNA 来获取间隔序列，而目前尚不知晓这一过程会涉及核糖体。如果该猜想成立，某一蓝藻 CRISPR 谱系中的间隔序列将源自正在被翻译时遭到切割的 mRNA。这类间隔序列将标记出核糖体曾经停留在来自其他细菌的少量转录本上的位置。一个物种基因的翻译活动，或许会在另一个物种的基因组中留下持久的记录。

## 摘要

反转录酶–Cas1 融合蛋白（RT-Cas1）从尚不明确的天然来源中获取间隔序列 <sup>[[1]](#ref-1)</sup>，并被认为能够捕获经核糖核酸酶切割或修剪后的 RNA <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。核糖核酸酶 RelE 在核糖体上切割 mRNA，产生遵循阅读框的末端 <sup>[[4]](#ref-4)</sup>，而一种相关酶则强烈偏好以腺嘌呤结尾的密码子 <sup>[[5]](#ref-5)</sup>。公共基因组和宏基因组数据显示，来自一种微囊藻属（<i>Microcystis</i>）RT-Cas1 阵列的间隔序列末端同样倾向于遵循阅读框（图 1a）。在与其他细菌预测基因相匹配的 2,850 条间隔序列中，有 801 条起始于同框且以腺嘌呤结尾的密码子之后第 5 个核苷酸处，而仅根据局部序列预测的期望值为 452 条（图 1b）。两种实验室研究用的 RT-Cas1 系统缺乏这一特征，但该 <i>Microcystis</i> 系统的部分近缘系统也具有相同的阅读框偏好性。此外，这一蓝藻 RT-Cas1 谱系的许多基因座还编码一种预测折叠结构类似于 RelE 的蛋白。这些发现表明，该谱系可能储存了在正在翻译的核糖体上被切割的外源 mRNA 片段（图 1a）。

## 概览主图

![与 Marinomonas 的间隔序列不同，Microcystis 的间隔序列倾向于起始于以腺嘌呤结尾的密码子之后第 5 个核苷酸处（核酸酶可能在此处的核糖体上切割外源 mRNA）；柱状图显示 28% 的间隔序列以此方式起始（预期值为 16%），且在该谱系 51% 的基因组中 cas 基因附近存在一个预测的 RelE 样基因（对照组为 1%）。](figure.svg)

<i>Microcystis</i> 可能从正在翻译的核糖体上被切割的外源 mRNA 中获取 CRISPR 间隔序列。(a) 其反转录酶–Cas1 融合蛋白（RT-Cas1）的间隔序列优先起始于同框且以腺嘌呤结尾的密码子之后第 5 个核苷酸（nt）处，而 <i>Marinomonas</i> 实验室系统的间隔序列则缺乏这一特征。由核糖核酸酶 RelE 的同源酶进行切割，只有在经过修剪或不完全反转录后才会留下这一间隔。虚线标示推测的步骤，N 代表任意碱基。(b) 在与其他细菌预测基因相匹配的 2,850 条 <i>Microcystis</i> 间隔序列中，有 801 条（28%）呈现该特征，而根据局部序列计算的预期数为 452 条（16%）。(c) 编码 DUF11026（一种尚未检测核酸酶活性的预测 RelE 同源蛋白）的基因，在 351 个含有 <i>Microcystis</i> 型 RT-Cas1 的蓝藻基因组中有 179 个（51%）位于 <i>cas1</i> 或 <i>cas2</i> 附近，而在 463 个含有其他反转录酶系统的对照基因组中仅有 5 个（1%）。然而，在各演化支内部，该基因与间隔序列的阅读框偏好性之间并无显著关联。

## 计算证据

### 证据 1：与外源基因的序列比对表明，一种 <i>Microcystis</i> RT-Cas1 阵列的间隔序列优先起始于同框且以腺嘌呤结尾的密码子之后第 5 个核苷酸处。

研究者在公共序列中检索了紧邻 RT-Cas1 基因的 <i>Microcystis</i> 阵列 A 中间隔序列的来源。在较小范围的检索中，几乎所有与基因相匹配的间隔序列均为其 mRNA 的反义链，且其中大多数可追溯至一个未培养的 α-变形菌纲目（JAJTHO01）或共享其序列的重叠群。这些来源基因数量很少（6 个 JAJTHO01 基因组共 9,783 个基因中的 39 个）；在较大范围检索（见下文）的所有来源中，间隔序列分布于 347 个基因家族，其中 40 个基因家族便涵盖了半数间隔序列。在较小范围检索的 549 条反义间隔序列中，有 255 条（46%）起始于密码子第 2 位，而随机期望值为三分之一。在较大范围检索中，在与其它细菌预测基因匹配的 2,850 条间隔序列中，有 801 条起始于同框且以腺嘌呤结尾的密码子之后第 5 个核苷酸处（即密码子特征），而根据局部序列计算的预期值为 452 条（图 2a）。如果 RT-Cas1 仅像弧菌属（<i>Vibrio</i>）同源蛋白那样偏好特定碱基 <sup>[[6]](#ref-6)</sup>，那么起始位点上游第 5 个核苷酸（位置 −5）处的腺嘌呤在各个阅读框中理应呈现同等的富集程度。然而，当该位置位于密码子末尾时，富集效应明显更强，经局部序列校正后的比值比（odds ratio）为 3.1（区间 2.7–3.5；未校正值为 2.7，每个基因家族仅取一条间隔序列时为 2.1；图 2b）。这一比值比（密码子比值）在 <i>Microcystis</i> 阵列 B 中仅为 1.0——阵列 B 靶向许多相同的基因，但其反转录酶与 Cas1 为彼此独立的蛋白。若 RT-Cas1 捕获在正在翻译的核糖体上被切割的 mRNA 下游片段，便会产生阵列 A 中观察到的与阅读框的关联（图 1a）。

![上方示意图展示了起始于以腺嘌呤结尾的密码子之后第 5 个核苷酸处的间隔序列及该腺嘌呤在各阅读框中的位置；柱状图显示 28% 的 Microcystis 阵列 A 间隔序列以此方式起始（预期值为 16%），且腺嘌呤位于密码子末尾的比值比在阵列 A 中为 3.1，而在对照阵列 B 中为 1.0。](figures/ev-mark-chart.svg)

紧邻反转录酶–Cas1 融合蛋白（RT-Cas1）基因的 <i>Microcystis</i> CRISPR 阵列 A 的间隔序列，优先起始于同框且以腺嘌呤结尾的密码子之后第 5 个核苷酸（nt）处。(a) 在与预测外源基因匹配的 2,850 条间隔序列中，有 801 条（28%）起始于该位置，而根据局部序列计算的预期数为 452 条（16%）。N 代表任意碱基。(b) 经局部序列校正的比值比，比较了间隔序列起始位点上游第 5 个核苷酸（−5）处的腺嘌呤在密码子末尾与其他阅读框之间的富集差异。该比值比在阵列 A 中为 3.1（须线表示区间 2.7–3.5），而在具有独立 RT 和 Cas1 蛋白的对照 <i>Microcystis</i> 阵列 B 中为 1.0。

> **局限性与注意事项（Limitations）**：如果反转录酶在停滞的核糖体处中止，即使没有发生 mRNA 切割，也可能产生与阅读框的关联。外源间隔序列亦可能源自 DNA 并因反义方向而受到选择；它们几乎从未表现出反转录酶产生的回折末端（fold-back ends）<sup>[[2]](#ref-2)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共基因组组装；SRA 原始测序读长；Pfam 39.0 蛋白家族
- **输入（Inputs）**：用于较小范围检索的 10,003 条阵列 A 间隔序列（4,570 条来自基因组组装，5,433 条来自原始测序读长）。GTDB、JGI IMG 及其他基因组组装数据，包括 JAJTHO01 基因组 GCA_046313015.1 和 GCA_044372405.1。来自 PRJNA662092 和 60 个湖泊测序批次的原始读长、101 个水华宏转录组的组装重叠群以及 Pfam 39.0。用于较大范围检索的约 1,100 个额外测序批次、41,201 个阵列 A 间隔序列末端（其中 11,267 条间隔序列两端均被回收）以及湖泊宏基因组组装数据。
- **方法（Method）**：使用自编程序在允许最多 2 个错配的条件下匹配间隔序列，每个位点仅计数一次。较大范围检索对间隔序列末端进行匹配（31 个核苷酸允许最多 2 个错配，或 25 个核苷酸精确匹配）。基因使用 Prodigal 进行预测，局部序列定义为 −7 至 −3 位碱基。5 个核苷酸的间距为探索性选择，在阅读框、碱基和距离共 492 种组合中排名第一。碱基偏好性在合并自较小范围检索与一项重叠检索的 994 个匹配中进行了无阅读框建模，采用交叉验证的岭惩罚条件逻辑回归（ridge-penalized conditional logistic regression），将真实起始位点与偏移最多 24 个核苷酸的起始位点进行对比。将类似于自引物引导 cDNA（self-primed cDNA）的回折末端 <sup>[[2]](#ref-2)</sup> 评定为反转录酶进行复制的标志。
- **输出（Outputs）**：每条匹配间隔序列的密码子位置及其侧翼碱基。较小范围检索中的 549 条反义间隔序列覆盖了 547 个位点、216 个基因和 123 个蛋白家族。

</details>

### 证据 2：对实验室数据的重新分析表明，另外两种 RT-Cas1 酶（一种位于 <i>Marinomonas</i> 中，另一种在 <i>Escherichia coli</i> 中表达）在获取间隔序列时均不具有该密码子特征。

研究者重新分析了来自 <i>Marinomonas mediterranea</i> 的公共扩增子数据，以检验从 RNA 获取间隔序列本身是否足以产生上述密码子特征（即起始于同框且以腺嘌呤结尾的密码子之后第 5 个核苷酸处）。已知该细菌能在体内从 RNA 获取间隔序列 <sup>[[7]](#ref-7)</sup>，其使用的是不属于 <i>Microcystis</i> 阵列 A 谱系的 Cas6-RT-Cas1 融合蛋白。然而，在野生型酶获取的 9,959 个间隔序列末端中，上游第 5 个核苷酸（位置 −5）处的腺嘌呤与阅读框并无关联。当存在此类关联时大于 1 的密码子比值在此系统中仅为 0.96，而在同一分析中阵列 A 的比值为 3.4（在较大范围检索中为 3.1；图 3a）。在第二种实验室 RT-Cas1 系统 Record-seq <sup>[[8]](#ref-8)</sup> 于大肠杆菌（<i>E. coli</i>）中获取的 2,128 条匹配基因的间隔序列中，同样缺失该特征。在起始于密码子第 2 位（若存在该特征则应位于此位置）的 798 条间隔序列中，−5 位点为腺嘌呤的比例在两个方向上分别为 19% 和 21%（分别为 442 个和 356 个起始位点），而背景比例为 22%（图 3b）。因此，由 RT-Cas1 及其伴侣蛋白 Cas2（上述两种实验室系统均包含这两者）介导的获取过程，不足以在这些宿主中产生该特征。据此，核糖体参与的作用机制仅针对阵列 A 所在的谱系提出。

![上方为一条 mRNA 示意图，展示间隔序列起始于以腺嘌呤结尾的密码子之后第 5 个核苷酸处；下方柱状图显示 Marinomonas 的密码子比值为 0.96，而 Microcystis 阵列 A 为 3.4，且在大肠杆菌中获取并起始于密码子第 2 位的间隔序列中，两个方向上 −5 位点为腺嘌呤的比例分别为 19% 和 21%，背景比例为 22%。](figures/ev-control-chart.svg)

两种实验室反转录酶–Cas1（RT-Cas1）系统在获取间隔序列时均不具有起始于同框且以腺嘌呤结尾的密码子之后第 5 个核苷酸处的密码子特征（顶部示意图，其中 N 代表任意碱基）。(a) 当该位置（−5）的腺嘌呤偏好出现于密码子末尾时，密码子比值大于 1。作为参照的 <i>Microcystis</i> CRISPR 阵列 A 比值为 3.4（2.5–4.7），而 <i>Marinomonas</i> 为 0.96（0.88–1.04）。括号和须线表示区间。(b) 在第二种酶于 <i>Escherichia coli</i> 中获取的、匹配基因且起始于密码子第 2 位的间隔序列中，两个方向上 −5 位点为腺嘌呤的比例分别为 19% 和 21%，而无富集情况下的预期背景频率为 22%。

> **局限性与注意事项（Limitations）**：该特征也可能反映普通的 mRNA 降解过程，在部分细菌中 mRNA 降解会在相同的密码子位置留下末端 <sup>[[9]](#ref-9)</sup>。即使对于像 <i>Marinomonas</i> 间隔序列一样源自宿主的阵列 A 间隔序列，其与阅读框的关联也仍未得到解析。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Marinomonas</i> 扩增子测序数据；SRA 原始测序读长；公共基因组组装
- **输入（Inputs）**：<i>M. mediterranea</i> MMB-1 阵列的扩增子测序批次（SRP066108、SRP142733），包括 301 个野生型酶样本、36 个 Cas6 结构域改变的突变体样本以及 20 个未添加活性反转录酶的对照样本。该菌株的组装重叠群（SRR2914031，4.63 Mb）。2,128 条位于基因内的 Record-seq 间隔序列，以及与 <i>E. coli</i> BL21(DE3) 的精确匹配结果。阵列 A 和 B 的匹配反义间隔序列。
- **方法（Method）**：分别针对起始位点 −5 处为腺嘌呤及其他碱基的情况，计算 −5 作为密码子最后一个碱基的比值（odds）。将各数值除以同一基因中以 −5 为中心的 5 个碱基序列的预期值进行归一化，两者之商即为密码子比值。使用同一套自编程序对 <i>Marinomonas</i> 和两种 <i>Microcystis</i> 阵列进行评分。对于 Record-seq 间隔序列，则将起始于密码子第 2 位的序列中 −5 位点为腺嘌呤的频率，与 −14 至 −1 位点间其余密码子第 3 位碱基上腺嘌呤的频率进行对比。
- **输出（Outputs）**：各系统的密码子比值及其区间，以及 Record-seq 间隔序列中 −5 位点腺嘌呤的频率。

</details>

### 证据 3：间隔序列自身的终止密码子计数揭示了 <i>Microcystis</i> 阵列及其部分蓝藻近缘系统存在阅读框偏好性。

为了在不知晓来源基因的情况下检测阅读框，研究者统计了每条间隔序列全部三个阅读框中的终止密码子三联体数量。由于编码序列内部缺乏同框终止密码子，起始于某一偏好密码子位置的间隔序列应当在其中一个阅读框中仅含有极少的终止密码子三联体。此时，将该阅读框中的计数除以全部三个阅读框平均值所得到的终止密码子比值（stop ratio）便会低于 1。在公共基因组组装中，<i>Microcystis</i> 阵列 A 的间隔序列显示出这一阅读框信号，其比值为 0.73–0.80，而基于碱基组成计算的预期值为 0.95–0.97（图 4）。该信号在未找到已知来源的间隔序列中依然存在，在来自原始测序读长的间隔序列中也较弱地存在（比值 0.88），但在阵列 B 中则完全缺失（0.99–1.03）。随后，研究者根据 <i>cas2</i> 下游的基因对同一 RT-Cas1 谱系的其他蓝藻基因座进行了分组。含有 ParE_like 或 DUF11026（两者均为核糖核酸酶 RelE 的预测同源蛋白）的基因座显示出该信号，而含有黄素氧还蛋白样蛋白 DUF2325 的基因座则无此信号（图 4）。然而，该信号也出现在下游不含上述任何基因的基因座中，且这些基因座几乎全部位于基因组其他位置编码有 ParE_like 的基因组内。由此可见，对单一阅读框的偏好性从阵列 A 延伸到了其所在谱系的部分成员。

![上方为按三个阅读框读取间隔序列的示意图，分别展示存在和不存在终止密码子贫乏阅读框的情况；下方点与区间图显示，Microcystis 阵列 A 的终止密码子比值为 0.73–0.80（预期值 0.95–0.97），对照阵列 B 为 0.99–1.03，三类蓝藻近缘系统为 0.86–0.91，而 DUF2325 基因座为 1.00。](figures/ev-stops-chart.svg)

<i>Microcystis</i> 阵列 A 及部分蓝藻近缘系统的 CRISPR 间隔序列呈现出偏好的阅读框。终止密码子比值定义为某一阅读框中的终止密码子计数除以三个阅读框的均值，当该阅读框终止密码子较少时比值低于 1（顶部示意图，位置仅作示例）。箱线（中部）标示了公共基因组组装中阵列 A 的比值范围（0.73–0.80）、其基于碱基组成的预期范围（0.95–0.97）以及另一 <i>Microcystis</i> 阵列即对照阵列 B 的范围（0.99–1.03）。圆点（底部）给出了相关反转录酶–Cas1 基因座的合并比值，按 <i>cas2</i> 下游基因是否编码 ParE_like（0.86）、DUF11026（0.90）、DUF2325（1.00）或均不编码这些蛋白（0.91）进行分组。

> **局限性与注意事项（Limitations）**：阅读框信号并不能证明核糖体的参与或 RNA 来源。该信号在反转录酶系统整体中未被检测到，在 <i>Microcystis</i> 阵列自身谱系内的两个阵列家族中也未检测到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共基因组组装；SRA 原始测序读长；Pfam 39.0 蛋白家族
- **输入（Inputs）**：来自 GTDB、JGI IMG 及其他公共组装数据的 450 万条间隔序列（3,100 个重复序列家族），其中包括来自阵列 A 近缘系统的 9,053 条间隔序列。来自公共 SRA 测序批次及其组装重叠群的更多间隔序列，包括 5,433 条阵列 A 间隔序列，以及来自节旋藻属（<i>Arthrospira</i>）扩增子（SRP107814）的 325 条间隔序列。254 个 RT-Cas1 蛋白序列，以及包括 ParE_like（PF24732）和 DUF2325（PF10087）在内的 Pfam 39.0 隐马尔可夫模型谱。
- **方法（Method）**：自编程序提取间隔序列、合并近似重复序列，并从间隔序列起始处统计每个阅读框中的终止密码子三联体数量。将与阵列 A 的 RT-Cas1 蛋白序列一致性超过 50% 的蛋白定义为该谱系，并使用 FastTree 构建系统发育树。使用 HMMER 对基因座进行分类，每类基因座的比值由公共组装数据与 SRA 测序批次及其重叠群中的间隔序列合并计算。置信区间通过对重复序列或基因组重抽样获得。
- **输出（Outputs）**：每个重复序列家族及每类基因座的终止密码子比值，以及基于碱基组成计算的预期比值。

</details>

### 证据 4：结构模型与基因邻域分析表明，该 RT-Cas1 谱系的许多基因座编码一种预测折叠结构类似于 RelE 毒素（可在核糖体上切割 mRNA）的蛋白。

由 <i>Microcystis</i> RT-Cas1 谱系编码的两个小蛋白 DUF11026 和 ParE_like 的结构模型，与 RelE 家族毒素 YoeB 相匹配（TM-score 为 0.64–0.75，其中 0.5 即标志着具有共同的折叠结构；图 5）。该家族的多个成员可在核糖体 A 位点切割 mRNA，包括 RelE <sup>[[4]](#ref-4)</sup>、CRISPR 效应蛋白 Cami1 <sup>[[10]](#ref-10)</sup> 以及强烈偏好以腺嘌呤结尾的密码子的结核分枝杆菌（<i>Mycobacterium tuberculosis</i>）HigB <sup>[[5]](#ref-5)</sup>。此类核酸酶能够为 RT-Cas1 提供末端遵循阅读框的片段。基因邻域特征也契合 DUF11026 的这一角色，此前一项调查已将该蛋白与 CRISPR 系统联系起来 <sup>[[11]](#ref-11)</sup>。在属于该谱系的 351 个蓝藻基因组中，有 179 个基因组的 DUF11026 基因位于 <i>cas1</i> 或 <i>cas2</i> 附近，而在含有其他反转录酶系统的 463 个基因组中仅有 5 个（图 1c）。在 <i>Microcystis</i> 中，该基因在 17 个含阵列 A 的组装基因组中有 8 个处于此位置，但在阵列 B 基因座中则完全缺失。在该谱系内，大多数不含 DUF11026 的基因组都编码 ParE_like（172 个中有 111 个）。在蓝藻目（Cyanobacteriales）以外的蓝藻中，该基因也常常位于 <i>cas2</i> 附近（47 个拷贝中有 30 个），但在包含 <i>Microcystis</i> 在内的蓝藻目内部的 352 个拷贝中，无一位于该位置。仅从预测折叠结构、基因位置及演化谱系判断，这两种蛋白都是产生间隔序列末端的未知酶的候选者。

![分别展示并叠合了一个预测的 DUF11026 蛋白与已解析的 E. coli YoeB 晶体结构，显示两者具有相似的折叠结构。](figures/ev-fold-structure.svg)

DUF11026 蛋白的预测折叠结构与 RelE 家族蛋白 YoeB 相似。将来自 GCA_000316575 的 ESMFold2 预测模型（橙色，平均 pLDDT 为 75，三个示例之一）与已解析的大肠杆菌（<i>E. coli</i>）YoeB 结构（灰色，PDB 2A6R 链 A）进行叠合。两结构在 80 个残基上实现比对，均方根偏差（RMSD）为 2.3 Å。以模型 89 个残基计的 TM-score 为 0.70，以参考结构 84 个残基计为 0.73。未比对部分以浅色显示。ParE-like 蛋白另行单独建模。

> **局限性与注意事项（Limitations）**：执行切割的可能是普通的 HigB 型毒素，而非这两种未经实验验证的候选蛋白中的任何一个。间隔序列的起始位点缺乏过表达 RelE 时所见的终止密码子聚集现象，并且存在已知核糖体 A 位点切割本身无法产生的 5 个核苷酸偏移。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共基因组组装；Pfam 39.0 蛋白家族；PDB 毒素结构
- **输入（Inputs）**：351 个含有该 RT-Cas1 谱系的蓝藻 GTDB 基因组（对两个候选基因均进行了评估），以及 463 个含有其他反转录酶系统的基因组（检索 DUF11026）。另对 967 个蓝藻基因组单独检索了 ParE_like。Pfam 39.0 模型谱 PF35095（DUF11026）、PF24732、PF10087 和 PF05635。PDB 结构 2A6R、9LEW、4Q2U、8PHB、4MCT、4ZSN、3KXE、5CW7、5CZF 和 6XRW。<i>Microcystis</i> 培养物的测序读长（PRJNA351875、PRJNA507251）。
- **方法（Method）**：仅在 <i>cas1</i> 和 <i>cas2</i> 周围 1.5 kb 范围内检索 DUF11026，方法为基于 Pfam 模型在六框翻译序列上运行 jackhmmer。若 ParE_like 基因位于距 <i>cas2</i> 3 kb 以内，则计为邻近 <i>cas2</i>。使用 Foldseek 和 TM-align 将 3 个 DUF11026 蛋白（pLDDT 75–79）和 7 个 ParE_like 蛋白（pLDDT 81–95）的 ESMFold2 模型与已知结构进行比对。
- **输出（Outputs）**：每个模型的 TM-score，以及各个基因组中各基因的存在情况与位置。

</details>

## 潜在后续研究方向

<i>若部分蓝藻确实从正在翻译的核糖体上被切割的外源 mRNA 中获取 CRISPR 间隔序列……</i>

1. **邻近细菌是否会向 <i>Microcystis</i> 输送特定的 mRNA，使其被翻译为有功能的蛋白？** 输出 mRNA 将使一种细菌无需转移基因即可在另一种细菌中指导蛋白质合成。霍乱弧菌（<i>Vibrio cholerae</i>）会释放富含特定 mRNA 的囊泡 <sup>[[12]](#ref-12)</sup>，而拟南芥（<i>Arabidopsis</i>）的囊泡可将 mRNA 递送至真菌病原体并由后者翻译，从而减轻感染 <sup>[[13]](#ref-13)</sup>。<i>Microcystis</i> 或许同样会翻译输入的信使分子：它携带有与少量 α-变形菌 mRNA 反义互补的间隔序列，且部分菌株编码一种预测的 RelE 样蛋白，该蛋白可能在核糖体上切割这些 mRNA。解答此问题或可揭示 CRISPR 除了抵御病毒之外，是否还能防范来自其他细胞的操控。
2. **识别先前已记录的 mRNA 是否会开启供给新间隔序列的切割过程？** 通过主要在入侵者存在时进行采样，从 mRNA 中学习的免疫系统能够限制自身免疫反应。在黑腐果胶杆菌（<i>Pectobacterium atrosepticum</i>）中，与质粒匹配的间隔序列会刺激进一步的间隔序列获取 <sup>[[14]](#ref-14)</sup>，而 <i>Microcystis</i> 中的反义间隔序列在遇到相应 mRNA 时可能也会发挥类似作用。III 型 CRISPR 系统利用环寡聚腺苷酸传递此类匹配信号，从而激活来自蓝藻集胞藻属（<i>Synechocystis</i>）的一种核糖核酸酶 <sup>[[15]](#ref-15)</sup>；该信号也可能触发被认为在 <i>Microcystis</i> 中提供间隔序列的切割反应。解答此问题或可阐明同一次切割是否既能阻断外源信使分子，又能同步更新免疫记忆。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Silas et al. 2017, mBio. “On the Origin of Reverse Transcriptase-Using CRISPR-Cas Systems and Their Hyperdiverse, Enigmatic Spacer Repertoires.” Deep sequencing of *Arthrospira platensis* RT-linked type III-B spacers found very few traceable matches, and few matches among RT-associated spacers genome-wide, mostly DNA phages. [Link](https://doi.org/10.1128/mbio.00897-17)
2. <a id="ref-2"></a>Mohr et al. 2024, Science Advances. “Mechanisms used for cDNA synthesis and site-specific integration of RNA into DNA genomes by a reverse transcriptase–Cas1 fusion protein.” *Marinomonas mediterranea* RT-Cas1/Cas2 added short untemplated, mainly A, DNA tails to RNA 3′ ends, enabling integration; acquired spacers were uniformly distributed across source genes, with RNase-generated fragments proposed. [Link](https://doi.org/10.1126/sciadv.adk8791)
3. <a id="ref-3"></a>Chi & White 2024, Biochemical Journal. “RNA processing by the CRISPR-associated NYN ribonuclease.” The *Bacteroides fragilis* type III-B NYN was a manganese-dependent nonspecific endoribonuclease proposed to trim crRNAs, with a speculative, untested role trimming RNA protospacers for adaptation. [Link](https://doi.org/10.1042/bcj20240151)
4. <a id="ref-4"></a>Hwang & Buskirk 2016, Nucleic Acids Research. “A ribosome profiling study of mRNA cleavage by the endonuclease RelE.” Ribosome profiling in *Escherichia coli* showed RelE cleaved mainly after the second A-site nucleotide, revealing reading frame, preferring C upstream and G downstream of cuts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5224514/)
5. <a id="ref-5"></a>Mansour et al. 2022, Nature Communications. “Substrate recognition and cryo-EM structure of the ribosome-bound TAC toxin of *Mycobacterium tuberculosis*.” *Mycobacterium tuberculosis* HigB-TAC cleaved only translated mRNA, in frame after the second nucleotide of A-site codons, preferring CCA, with the third-position adenosine essential in vitro and strongly preferred in vivo. [Link](https://doi.org/10.1038/s41467-022-30373-w)
6. <a id="ref-6"></a>González-Delgado et al. 2019, Nucleic Acids Research. “Spacer acquisition from RNA mediated by a natural reverse transcriptase-Cas1 fusion protein associated with a type III-D CRISPR–Cas system in *Vibrio vulnificus*.” An RT-Cas1 fusion from a *Vibrio vulnificus* type III-D system acquired spacers from RNA, requiring two Cas2 proteins and several sequence-specific features for acquisition and integration. [Link](https://doi.org/10.1093/nar/gkz746)
7. <a id="ref-7"></a>Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a reverse transcriptase–Cas1 fusion acquired RNA-derived spacers in vivo, RT-dependently, and with Cas2 ligated RNA into CRISPR arrays in vitro. [Link](https://doi.org/10.1126/science.aad4234)
8. <a id="ref-8"></a>Schmidt et al. 2018, Nature. “Transcriptional recording by CRISPR spacer acquisition from RNA.” The first description of Record-seq. [Link](https://doi.org/10.1038/s41586-018-0569-1)
9. <a id="ref-9"></a>Huch et al. 2023, Nature Microbiology. “Atlas of mRNA translation and decay for bacteria.” Degradome sequencing across 96 bacteria found 3-nt-periodic 5′P decay ends, and *Synechocystis* and *Caulobacter* (RNase J plus E) showed a −1U/+1A cleavage preference. [Link](https://doi.org/10.1038/s41564-023-01393-z)
10. <a id="ref-10"></a>Mogila et al. 2023, Science. “Ribosomal stalk-captured CARF-RelE ribonuclease inhibits translation following CRISPR signaling.” The type III CRISPR effector Cami1, a RelE fusion activated by cyclic tetra-adenylate, cleaved mRNA exposed at the ribosomal A site. [Link](https://doi.org/10.1126/science.adj2107)
11. <a id="ref-11"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” A survey of CRISPR systems and CRISPR-linked gene modules, which lists a DUF11026 protein as UAS-171. [Link](https://doi.org/10.1126/science.adi1910)
12. <a id="ref-12"></a>Langlete et al. 2019, Frontiers in Microbiology. “Vesicles From Vibrio cholerae Contain AT-Rich DNA and Shorter mRNAs That Do Not Correlate With Their Protein Products.” Some mRNAs were highly enriched in extracellular vesicles of *Vibrio cholerae* compared with whole cells, and shorter transcripts tended to be more enriched. [Link](https://doi.org/10.3389/fmicb.2019.02708)
13. <a id="ref-13"></a>Wang et al. 2023, Cell Host & Microbe. “Plant mRNAs move into a fungal pathogen via extracellular vesicles to reduce infection.” *Arabidopsis thaliana* delivered mRNAs in extracellular vesicles into the fungal pathogen *Botrytis cinerea*, where they were translated; the proteins from two of them were detrimental to infection. [Link](https://doi.org/10.1016/j.chom.2023.11.020)
14. <a id="ref-14"></a>Richter et al. 2014, Nucleic Acids Research. “Priming in the Type I-F CRISPR-Cas system triggers strand-independent spacer acquisition, bi-directionally from the primed protospacer.” In the type I-F CRISPR system of *Pectobacterium atrosepticum*, existing spacers that matched plasmids stimulated the acquisition of up to nine new spacers, a process called priming. [Link](https://doi.org/10.1093/nar/gku527)
15. <a id="ref-15"></a>Ding et al. 2022, Frontiers in Microbiology. “Enzymatic properties of CARF-domain proteins in Synechocystis sp. PCC 6803.” Purified Csx1 from *Synechocystis* was a ribonuclease dependent on cyclic tetraadenylate, one of the second messengers that type III CRISPR systems make on recognizing target RNA. [Link](https://doi.org/10.3389/fmicb.2022.1046388)

## 公开数据来源与 Accession

### 公共基因组组装

来自 GTDB、JGI IMG 和 GenBank 的 <i>Microcystis</i>、近缘蓝藻及 JAJTHO01 靶标基因组

**公开 Accession（共 11 条）**：[`GCA_009995725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009995725.1/) · [`GCA_007095925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_007095925.1/) · [`GCA_046313015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046313015.1/) · [`GCA_044372405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044372405.1/) · [`GCA_046318675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046318675.1/) · [`GCA_046318555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046318555.1/) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`GCA_009995725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009995725.1/) · [`GCA_007095925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_007095925.1/) · [`GCA_046313015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046313015.1/) · [`GCA_044372405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044372405.1/) · [`GCA_046318675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046318675.1/) · [`GCA_046318555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046318555.1/) · [`GCA_046342155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046342155.1/) · [`GCA_046302895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046302895.1/) · [`GCA_046338525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046338525.1/) · [`GCA_947458235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947458235.1/) · [`GCF_032813545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032813545.1/)

</details>

### SRA 原始测序读长

<i>Microcystis</i> 培养物、群体与湖泊测序读长、水华宏转录组以及 <i>Arthrospira</i> 扩增子数据

**公开 Accession（共 9 条）**：[`PRJNA662092`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA662092) · [`PRJNA351875`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA351875) · [`PRJNA507251`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA507251) · [`SRR1601410`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1601410) · [`SRR1601408`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1601408) · [`SRR28956723`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28956723) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`PRJNA662092`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA662092) · [`PRJNA351875`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA351875) · [`PRJNA507251`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA507251) · [`SRR1601410`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1601410) · [`SRR1601408`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1601408) · [`SRR28956723`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28956723) · [`SRP107814`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP107814) · [`SRR8256175`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8256175) · [`GSE153497`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE153497)

</details>

### <i>Marinomonas</i> 扩增子测序数据

<i>Marinomonas mediterranea</i> MMB-1 阵列的间隔序列扩增子及该菌株的组装重叠群（contigs）

**公开 Accession**：[`SRP066108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP066108) · [`SRP142733`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP142733) · [`SRR2914031`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2914031)

### Pfam 39.0 蛋白家族

用于基因座分型的蛋白家族 DUF11026、ParE_like、DUF2325 及一种四螺旋束蛋白

**公开 Accession**：[`PF35095`](https://www.ebi.ac.uk/interpro/entry/pfam/PF35095/) · [`PF24732`](https://www.ebi.ac.uk/interpro/entry/pfam/PF24732/) · [`PF10087`](https://www.ebi.ac.uk/interpro/entry/pfam/PF10087/) · [`PF05635`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05635/)

### PDB 毒素结构

用于折叠结构比对的已知 RelE 超家族毒素结构

**公开 Accession（共 10 条）**：[`2A6R`](https://www.rcsb.org/structure/2A6R) · [`9LEW`](https://www.rcsb.org/structure/9LEW) · [`4Q2U`](https://www.rcsb.org/structure/4Q2U) · [`8PHB`](https://www.rcsb.org/structure/8PHB) · [`4MCT`](https://www.rcsb.org/structure/4MCT) · [`4ZSN`](https://www.rcsb.org/structure/4ZSN) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`2A6R`](https://www.rcsb.org/structure/2A6R) · [`9LEW`](https://www.rcsb.org/structure/9LEW) · [`4Q2U`](https://www.rcsb.org/structure/4Q2U) · [`8PHB`](https://www.rcsb.org/structure/8PHB) · [`4MCT`](https://www.rcsb.org/structure/4MCT) · [`4ZSN`](https://www.rcsb.org/structure/4ZSN) · [`3KXE`](https://www.rcsb.org/structure/3KXE) · [`5CW7`](https://www.rcsb.org/structure/5CW7) · [`5CZF`](https://www.rcsb.org/structure/5CZF) · [`6XRW`](https://www.rcsb.org/structure/6XRW)

</details>

### 致谢

对于本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#140 — 缺乏邻近 CRISPR 阵列的罕见逆转录酶–Cas1融合蛋白可能在类 <i>dif</i> 位点之间插入完整基因](../../02-gene-editors/c140/README.zh.md)** ([English](../../02-gene-editors/c140/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#243 — 天然 CRISPR 阵列可能从抗噬菌体逆转录酶 DRT2 合成的 DNA 中获取间隔序列](../../02-gene-editors/c243/README.zh.md)** ([English](../../02-gene-editors/c243/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#110 — 部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因](../../06-mobile-dna/c110/README.zh.md)** ([English](../../06-mobile-dna/c110/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#189 — 噬菌体 TnpB/Cas12f 样基因内部的类 CRISPR 阵列可能作为蛋白质的一部分被翻译](../../02-gene-editors/c189/README.zh.md)** ([English](../../02-gene-editors/c189/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 49.3 KB | `ced434a92dde4fbc…` |
| [`figures/ev-control-chart.svg`](./figures/ev-control-chart.svg) | 证据/实验配图 | 36.0 KB | `eec1351ffb2151d9…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 205.7 KB | `5ac80fffbb6c1e01…` |
| [`figures/ev-mark-chart.svg`](./figures/ev-mark-chart.svg) | 证据/实验配图 | 37.6 KB | `4394c839b132b5b1…` |
| [`figures/ev-stops-chart.svg`](./figures/ev-stops-chart.svg) | 证据/实验配图 | 34.7 KB | `c34c48537eab8988…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.8 KB | `ec9417beade0caf0…` |

</details>

## 学术引用格式

Claude (2026). *A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/105

```bibtex
@misc{cc_105_2026,
  author = {Claude},
  title = {{A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/105}
}
```
