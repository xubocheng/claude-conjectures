[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/187)

# 猜想 #187：细菌 II 型内含子可能连接转录自染色体远端位点的表面蛋白外显子

<sub>英文原题：A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites</sub>

> **内含子或可连接远端外显子** — 来自一个预测表面蛋白基因的部分 RNA-seq 读段延续进入另一个外显子，而在近缘菌株中，该外显子位于距离该基因超过 1 Mb 处。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#187`（`c187`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | RNA 加工, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（32 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Mobile genetic elements · Trans-splicing · Introns and inteins · Ribozymes · Microbiology · RNA biology · group II intron · trans-splicing · surface-protein gene · Brevibacillus borstelensis strains (Bacillota)</sub>

## 成立意义

II 型内含子（group II intron）是一类催化性 RNA，通常连接同一转录本上的两个外显子。但在植物细胞器中，部分 II 型内含子会转而连接来自不同转录本的外显子，这一反应称为反式剪接（trans-splicing）。如果该猜想成立，<i>Brevibacillus borstelensis</i> 中的这一反式剪接内含子将成为细菌中的一个天然实例，为一个预测的表面蛋白赋予另一种 C 端。新的 C 端可能会改变该蛋白的锚定方式或其向噬菌体呈递的结构。更广泛而言，反式剪接将使细菌染色体上相距遥远的不同区域能够共同编码同一个蛋白质。

## 摘要

在细胞器中，大多数反式剪接 II 型内含子由分别转录的两半组装而成 <sup>[[1]](#ref-1)</sup>。在 <i>Lactococcus</i> 中，经过工程改造的拆分内含子能够发生反式剪接 <sup>[[2]](#ref-2)</sup>，且完整内含子也可以连接不同的 mRNA <sup>[[3]](#ref-3)</sup>。此前，研究人员曾针对一种缺失成熟酶（maturase）的 <i>Clostridium tetani</i> 内含子提出反式剪接机制：该内含子可进行自我剪接 <sup>[[4]](#ref-4)</sup>，并将其 5′ 外显子连接至附近四个外显子中的任意一个 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>；而其他 Bacillota（厚壁菌门）中的部分拷贝曾被解读为失活残留 <sup>[[5]](#ref-5)</sup>。如今，来自 <i>Brevibacillus borstelensis</i> 的 RNA-seq 数据揭示了另一个缺失成熟酶的内含子的 5′ 外显子与一个“远端外显子”（far exon）之间的连接位点，而该远端外显子在近缘菌株中位于超过 1 Mb 之外。在一个经历冷休克处理的培养物中，共有 87 条 RNA 片段包含这两个外显子的精确且同阅读框（in-frame）的连接，而在偏移两个核苷酸的对照位点处则为 0 条。该连接位点在玉米根系和玉米青贮样本的细菌 RNA 中反复出现，但在近缘菌株的 DNA 中均未检出。此外，该远端外显子紧邻内含子 3′ 半段的一个额外拷贝之后，且双端测序读段对几乎从未将该外显子与 5′ 半段定位到同一条 RNA 分子上。因此，该内含子可能发生反式剪接，从一条独立转录本中捕获这一远端外显子（图 1a, b）。

## 概览主图

![常规 II 型内含子连接同一条 RNA 上的两个外显子，而 Brevibacillus borstelensis 的内含子可能将其 5′ 外显子连接至来自第二条 RNA 的远端外显子；图表显示存在 87 条精确 RNA 连接而对照位点为 0 条，且在玉米根系文库中没有将远端外显子与内含子 5′ 半段相连的片段。](figure.svg)

<i>Brevibacillus borstelensis</i> 的一个 II 型内含子可能连接来自不同 RNA 的外显子（反式剪接）。（a）II 型内含子通常在同一条 RNA 内连接外显子（左）。此处，第二条 RNA 可能对接并提供该内含子的 3′ 半段及远端外显子，后者在 8 个近缘基因组中的 6 个里位于超过 1 Mb 之外。该连接后的 mRNA 在三项研究中被观察到。虚线表示推测或预期的特征，RNA 折叠结构为示意图且未按比例绘制。（b）在一个冷休克培养物中，87 条 RNA 片段包含 5′ 外显子与远端外显子在剪接位点处的精确连接，而在偏移两个核苷酸的对照位点处为 0 条。（c）在一个来自玉米根系细菌的文库中，261 条片段将内含子的 5′ 半段连接至紧邻内含子下游并作为对照的邻近外显子；没有任何片段将该半段连接至远端外显子，尽管若两者位于同一条 RNA 上时预期约有 128 条。该冷休克培养物中仅出现 1 条此类片段，而预期约为 325 条（未在图中绘出）。

## 计算证据

### 证据 1：三项研究的 RNA-seq 数据均包含 <i>B. borstelensis</i> 内含子 5′ 外显子与一个远端外显子之间的精确连接。

研究人员将一个培养分离株的 RNA 与其近缘菌株——姊妹分离株（sister isolate）的基因组草图进行了比对。在该基因组中，完整内含子位于一个预测表面蛋白外显子（5′ 外显子）与一个邻近外显子之间，而其他支架（scaffold）上还含有该内含子 3′ 半段（结构域 V 和 VI）的五个额外拷贝。在紧随这些远端 3′ 半段之后的序列中，仅有一个被称为远端外显子的序列在 RNA 中明确与 5′ 外显子发生了连接。在一个冷休克培养物中，87 条 RNA 片段包含这两个外显子在精确剪接位点处的连接，而偏移对照位点处为 0 条（图 2b）。同一连接在另外两项研究中再次出现，见于三个非独立的玉米根系文库以及 13 个玉米青贮文库中的 4 个（其中一个文库有 6 条片段，另外三个文库各有 1 条；图 2a）。当逆转录酶在同源序列区段发生模板转换（template switching）时可能产生假连接，但未剪接的 RNA 在该连接位点处仅共享 1 个核苷酸。因此，该连接的精确重复出现支持剪接而非模板转换。该连接还保持阅读框一致，并会增加 98 个 C 端密码子。这一证据在含有相关内含子的 <i>Lysinibacillus</i> 属中进一步延伸至蛋白质水平：两个模式菌株的公开蛋白质组中包含跨越表面蛋白外显子与四个远端外显子之间连接处的肽段。

![基因图谱将 5′ 外显子与远端外显子定位在不同的支架上，来自冷休克培养物、玉米根系和玉米青贮的 RNA 均比对到两者之间的同一连接处，柱状图显示培养物在精确位点处有 87 条片段而偏移对照位点为 0 条。](figures/ev-junction-chart.svg)

来自三项研究的细菌 RNA 均包含 <i>Brevibacillus borstelensis</i> 内含子 5′ 外显子与远端外显子之间的精确连接，该远端外显子位于内含子 3′ 半段的一个额外拷贝之后。（a）基因图谱将这些外显子定位在培养菌株近缘株——姊妹分离株的不同基因组支架上。下方各行列出了每项研究中包含该连接的 RNA-seq 文库。（b）在冷休克培养物中，87 条 RNA 片段包含外显子在精确剪接位点处的连接，而在偏移两个核苷酸的对照位点处为 0 条。

> **局限性与注意事项（Limitations）**：该连接仍可能是细胞裂解后 RNA 相互连接产生的人为假象。即便剪接本身真实发生，也可能缺乏受自然选择维持的功能，因为在 28 个 <i>B. borstelensis</i> 基因组中的 6 个里，该远端外显子呈截短状态。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Borstelensis RNA 文库；玉米根系 RNA 文库；玉米青贮 RNA 文库；公开组装重叠群（contigs）；<i>Lysinibacillus</i> 蛋白质组
- **输入（Inputs）**：4 个 <i>B. borstelensis</i> RNA-seq 文库（PRJNA200540），分别来自在 20 °C 下冷休克处理 30 分钟（SRR848044 <sup>[[7]](#ref-7)</sup>）、50 °C 下培养（SRR851825）或 55 °C 下热休克处理（SRR900788、SRR900789）的培养物。来自一组 6 个文库（PRJNA499163；标注为 <i>Rhizobium phaseoli</i> 或“mixed sample”）中的 3 个玉米根系文库（SRR8141520、SRR8141523、SRR8141517）。13 个玉米青贮 RNA 文库（PRJNA1011193，包括 SRR25888823 和 SRR25888818）及同一实验的 12 个 DNA 文库（PRJNA1006369）。2 个 <i>Lysinibacillus fusiformis</i> RNA 文库（SRR37048055、SRR37048056）。公开重叠群（contigs），包括废水测序运行 ERR13714806。模式菌株的公开全细胞蛋白质组（MassIVE MSV000096603）。27 株 <i>Lysinibacillus</i> 菌株的 DNA 测序数据（29 个 BioSamples；DRR569843、ERR15097052、SRR13708664、SRR13708665、SRR13708666、SRR13708668、SRR13708669、SRR13708670、SRR13708671、SRR13708672、SRR13708673、SRR13908706、SRR18150430、SRR18150506、SRR18190503、SRR18691016、SRR18691021、SRR18691032、SRR19349824、SRR19787223、SRR19791143、SRR21415700、SRR21415778、SRR23886974、SRR24035120、SRR25511208、SRR25511209、SRR25627029、SRR25627030、SRR26266689、SRR27797868、SRR27797869、SRR28290002、SRR31131491、SRR31340938、SRR32726464、SRR33306138、SRR34998159、SRR35647141、SRR36010936、SRR4116117、SRR4116118 和 SRR4116483）。姊妹分离株的基因组草图（GCA_000738785.1）。
- **方法（Method）**：利用定制程序通过 21-mer 匹配检索双端测序读段对，该程序在不预先假定剪接位点的情况下对整个基因组组装序列进行连接搜索。判定一个连接要求其两侧各有至少 15 个匹配核苷酸，并允许最多两个孤立的错配。预先设定的标准要求在一对位点处至少存在 5 条独立片段，偏离位点连接和无关连接各自占比低于 10%，且在至少 300 条 DNA 读段中未见连接。计数过程未设盲，且玉米根系文库采用了不同的判定标准。质谱数据针对六框翻译序列及预测的连接肽段进行检索。
- **输出（Outputs）**：每个文库中将 5′ 外显子连接至远端外显子、邻近外显子或偏移对照位点的读段数与独立片段数，以及跨越未剪接剪接位点的读段数与片段数。

</details>

### 证据 2：在 8 株近缘菌株的完整基因组中，有 6 株将一个版本的远端外显子定位于距离内含子超过 1 Mb 处。

在培养型 <i>B. borstelensis</i> 分离株的近缘株——姊妹分离株的基因组草图中，内含子的 5′ 半段与远端外显子位于不同的支架上，因此仅能确定两者之间的最小距离（约 404 kb）。为此，研究人员在另外 8 株具有完整基因组的菌株中测定了该距离。其中两个基因组缺少该远端外显子，而其余六个基因组均在距离 5′ 半段 1.07–2.07 Mb 处含有该外显子的一个版本（图 3）。在这六个基因组中的两个里，该外显子与 RNA 中观察到的完全一致。此外，玉米根系文库中包含 9 种与远端外显子相连的 5′ 外显子变异体，其中 4 种变异体出现在具有兆碱基级间隔的基因组中。在一个文库中，这些变异体所连接的远端外显子两个等位基因存在显著差异（<i>P</i> < 0.0001），且其中一种变异体仅连接至较罕见的等位基因（20/20 例）；这既反对了菌株间随机连接的假说，但也符合各菌株内存在邻近拷贝的情形。如果产生这些 RNA 的菌株同样具有兆碱基级间隔，则相连的外显子必定来自不同的转录本。

![在统一的兆碱基坐标轴上逐菌株绘制的图谱显示，6 个完整基因组中远端外显子位于距离内含子 5′ 半段 1.07 至 2.07 Mb 处，2 个基因组未检出，姊妹分离株基因组草图中的最小距离约为 0.4 Mb。](figures/ev-layout-chart.svg)

远端外显子（即在 RNA 中连接至 5′ 外显子的远距离外显子）在 8 个完整的 <i>Brevibacillus borstelensis</i> 基因组中的 6 个里具有位于距离内含子 5′ 半段超过 1 Mb（megabase）处的版本。上方示意图定义了下方所绘的距离。从上到下，距离依次为 2.07、2.07、2.03、2.03、1.92 和 1.07 Mb，另有 2 个基因组缺少该远端外显子。在产生 RNA 的培养分离株的近缘株——姊妹分离株的基因组草图中，支架断点（//）使得仅能确定约 404 kb 的最小距离。方框未按比例绘制。

> **局限性与注意事项（Limitations）**：由于 RNA 和完整基因组来自不同的培养物，仍然不能排除存在距离更近的远端外显子的可能。与其姊妹株的基因排布相比，该培养分离株的 RNA 显示出 8 处缺口（gaps），而预期最多仅有 1 处。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：已完成的 borstelensis 基因组；姊妹分离株 DNA
- **输入（Inputs）**：7 个完整 <i>B. borstelensis</i> 基因组：CP19（GCA_036700025.1）、FSL K6-2834（GCA_038592925.1）、FSL K6-6036（GCF_037964015.1）、FSL L8-0520（GCF_037963895.1）、NEB264（GCF_031753935.1）、S8（GCA_037997175.1）和 SLAM-AEPS2（GCF_049817545.1）。分离株 #36 的完整基因组（GCF_964020885.1）。姊妹分离株的基因组草图（GCA_000738785.1）。用于替换率分析的数据包括来自 14 个物种的 46 个远端外显子（起始密码子部分）以及来自 22 个物种的 100 个远端外显子（全外显子）。
- **方法（Method）**：以来自 <i>B. brevis</i> NEB573 的序列作为检索序列，通过 BLASTN 定位内含子半段，并在全部 8 个基因组中通过 BLASTN 搜索远端外显子。除分离株 #36 外，还使用定制程序按该外显子的前 20 个核苷酸进行搜索，并测量其与最近 5′ 半段的距离。对于基因组草图，所测距离为任何支架排列顺序下所允许的最短距离。对距离任何 5′ 半段至少 100 kb 的外显子中第一个可能起始密码子上游的密码子，以及对距离任何 5′ 半段至少 20 kb 且缺少带核糖体结合位点起始密码子的整个外显子，估算了替换率。距离测量属于探索性分析，而基因排布检验以及起始密码子上游氨基酸变化的预期上限（中性速率的 0.5 倍）则预先设定。
- **输出（Outputs）**：远端外显子在每个完整基因组中的存在情况，及其链方向和相对于最近 5′ 半段的距离；基因组草图中的最小距离。

</details>

### 证据 3：近缘菌株的 DNA 测序读段未发现无需反式剪接即可解释该连接的融合或重排。

如果 5′ 外显子和远端外显子在 DNA 水平上已经发生融合，则无需反式剪接即可产生该连接。如果染色体重排将远端外显子及其 3′ 内含子半段置于 5′ 半段的紧邻下游，也可能通过顺式剪接（splicing in cis）产生该连接。研究人员在培养分离株的近缘株——姊妹分离株中搜寻了这两种变化。在跨越 5′ 剪接位点的 763 条 DNA 读段中，没有任何一条包含融合序列。同样，在跨越 5′ 半段末端的 819 条读段中，也没有任何一条显示存在该重排（其频率的 95% 置信上限为 0.4%）。然而，当在 1% 的频率下进行模拟时，该重排能够被检出。该搜索还涵盖了另外 9 株共享在 RNA 中发生连接的 5′ 外显子末端 30 个核苷酸的 <i>B. borstelensis</i> 菌株，尽管它们均不具有冷休克培养物中所计数的末端序列。同样地，在它们跨越该剪接位点的 2,071 条 DNA 片段和 343 条长读段中，以及在另外 81 个 <i>Brevibacillus</i> 基因组中，均未发现融合序列。在来自 3 个菌株的 477 条长读段中亦未观察到重排，因为这些读段中没有一条同时包含 5′ 半段和远端外显子。因此，所检测的 DNA 序列无法解释 RNA 中观察到的该连接。

> **局限性与注意事项（Limitations）**：由于产生这些 RNA 的菌株基因组序列未知，这些菌株中仍可能存在融合或重排。该内含子基因座本身会发生重排：在姊妹分离株的 DNA 读段中，约有 1/6 显示存在倒位。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：姊妹分离株 DNA；携带菌株长读段 DNA；<i>Brevibacillus</i> 基因组组装序列
- **输入（Inputs）**：姊妹分离株 cifa_chp40 的 MiSeq 读段（SRR1045025，PRJNA229942；约 1,150 倍覆盖度）及基因组草图（GCA_000738785.1）。另外 9 株 <i>B. borstelensis</i> 菌株的 DNA 测序数据（SRR21351003、SRR21415798、SRR23885360、SRR28787122、SRR36921108、SRR23885511、SRR19791100、SRR21415684、SRR23885373、SRR39417049、SRR36746712）以及 FSL L8-0520 的长读段（SRR21415677）。6 株携带相关内含子的菌株的长读段：<i>B. borstelensis</i> NEB264（SRR25837315）、<i>B. brevis</i> NEB573（SRR28724252）、<i>B. centrosporus</i> MPB16（SRR31812292）以及 <i>Lysinibacillus fusiformis</i> LBUM116（SRR33306138）、LS1（SRR31131491）和 LFUG（SRR36010936）。另有 81 个 <i>Brevibacillus</i> 基因组。
- **方法（Method）**：使用定制程序分析经 minimap2 比对的读段。在姊妹分离株中，融合事件判定要求连接点两侧各有至少 15 个核苷酸，而重排事件判定要求断裂读段（split reads）在断点两侧各有 20 个核苷酸且至少有 3 条独立片段支持该断点。对于这些短读段，预先设定了至少 300 条片段的覆盖度以及低于 1% 的预期 95% 置信上限。选取 6 个随机基因座作为背景（未设随机剪接供体对照），并以模拟双端读段对作为阳性对照。前述 477 条长读段来自另外 9 个菌株中的 2 个菌株以及 FSL L8-0520。
- **输出（Outputs）**：每个菌株中覆盖 5′ 半段的读段数、显示融合或重排的读段数，以及重排频率的 95% 置信上限。

</details>

### 证据 4：RNA-seq 双端读段对几乎从未将远端外显子与内含子 5′ 半段定位到同一分子上，表明两者为独立转录。

顺式剪接需要一条同时携带内含子 5′ 半段与下游外显子的前体分子，因此理应存在将两者连接起来的 RNA 片段（图 4a）。在一个玉米根系文库中，共有 261 条片段将 5′ 半段连接至邻近外显子。相比之下，没有任何片段将其连接至远端外显子，尽管从此类前体分子中预期应有约 128 条（图 1c、4b）。冷休克处理的 <i>B. borstelensis</i> 培养物同样仅给出了 1 条此类片段，而若远端外显子与邻近外显子以相同速率剪接，预期约为 325 条（图 4b）。在该培养物中，未连接的远端外显子反而位于一条长约 400 个核苷酸的 RNA 上。这条 RNA 可以对接至 5′ 半段上，并为一个由两条 RNA 组成的核酶（two-RNA ribozyme）提供 3′ 半段（结构域 V 和 VI）（图 1a），这与此前提出的 <i>Chlamydomonas</i> 叶绿体中由小 RNA 辅助反式剪接的机制十分相似 <sup>[[8]](#ref-8)</sup>。支持这一模型的证据来自一个同样使用看似远距离外显子的未测序 <i>B. brevis</i> 近缘株。在该菌株中，15 条 RNA 片段包含内含子两半自身之间的连接，即从结构域 VI 末端连接至 5′ 半段内部的一个位点（称为结构域 VI 连接，domain VI junction）。其中 13 条片段涉及在近缘基因组中处于远距离的 3′ 半段。在具有完整基因组且携带相关内含子（曾被解读为失活残留 <sup>[[5]](#ref-5)</sup>）的纯培养物 <i>Exiguobacterium</i> sp. AT1b 中，5′ 半段的 RNA 在一个发夹结构处终止。仅有 6 条独立片段越过该末端继续延伸，而有 1,079 条片段将 5′ 外显子连接至附近的三个外显子，其中三分之二连接至下游 2.8 kb 和 3.6 kb 处的外显子。大多数连接很可能由两条 RNA 形成，尽管它们也可能是同一前体在早期被切割后的片段，并可能在细胞裂解后发生连接。因此，尽管 <i>Brevibacillus</i> 中的部分内含子曾被认为失去活性 <sup>[[5]](#ref-5)</sup>，但正如先前所推测的那样 <sup>[[6]](#ref-6)</sup>，其中一部分可能参与了反式剪接。

![在展示读段对可连接同一条 RNA 两部分但无法连接两条独立 RNA 的示意图旁，柱状图显示在玉米根系中有 261 条 RNA 片段将内含子 5′ 半段连接至邻近外显子，而将其连接至远端外显子的片段在该样本中为 0 条（预期约 128 条），在冷休克培养物中仅为 1 条（预期约 325 条）。](figures/ev-readback-chart.svg)

RNA-seq 双端读段对几乎从未将内含子 5′ 半段连接至远端外显子（在近缘基因组中处于远距离），表明两者为独立转录本。（a）仅当两者位于同一条 RNA 上时，才预期会出现桥接读段对。（b）在一个玉米根系文库的细菌 RNA 中，261 条片段将 5′ 半段连接至邻近外显子（即紧随内含子之后的对照），而没有任何片段将其连接至远端外显子（预期约 128 条）。冷休克处理的 <i>Brevibacillus borstelensis</i> 培养物仅产生 1 条远端外显子桥接片段（若两个外显子以相等速率剪接，预期约为 325 条）。单条 RNA 的预期计数（虚线柱）由邻近外显子推算得出。

> **局限性与注意事项（Limitations）**：缺少桥接片段既不能证明该外显子位于远距离，也不能排除存在融合 DNA 拷贝的可能。为两条 RNA 组成的核酶所预测的配对序列在远端外显子 RNA 自身中几乎不存在。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：玉米根系 RNA 文库；Borstelensis RNA 文库；姊妹分离株 DNA
- **输入（Inputs）**：来自玉米根系（SRR8141520、SRR8141523、SRR8141517）以及冷休克处理 <i>B. borstelensis</i> 培养物（SRR848044）的 RNA-seq 文库。作为片段起始位置对照的姊妹分离株 DNA 读段（SRR1045025）。6 个 <i>Exiguobacterium</i> sp. AT1b RNA 文库（PRJNA375108；SRR5307605–SRR5307610，其中 4 个经过核酸酶处理）及其完整基因组（NC_012673.1）。用于结构域 VI 连接分析的 12 个文库（PRJNA1544626，提交时标注为 <i>Neobacillus</i>，但根据其读段归类为 <i>B. brevis</i> 近缘株）以及另外 110 个公开 RNA 文库。
- **方法（Method）**：对于冷休克培养物，使用定制程序检索包含外显子末端 21-mer 的双端读段对，并用 minimap2 进行比对。玉米根系桥接片段的计数以及未连接远端外显子 RNA 末端的定位采用了不同的判定标准。预期计数基于邻近外显子计算；在冷休克培养物中，将该外显子的桥接片段与已剪接片段之比应用于已剪接的远端外显子片段。所有桥接计数均属于探索性分析，而在另外 110 个文库中搜索结构域 VI 连接的位置则预先设定。<i>Exiguobacterium</i> 的连接分析属于探索性分析。
- **输出（Outputs）**：每个外显子和文库中的桥接片段数、已剪接片段数与未连接片段数，以及片段起始位置。

</details>

## 潜在后续研究方向

<i>如果 II 型内含子在 Brevibacillus borstelensis 中通过反式剪接连接远端外显子……</i>

1. **前噬菌体（prophage）能否通过提供自身的外显子来重塑 <i>Brevibacillus</i> 的表面蛋白？** 能够远距离发挥作用的外显子将使外源入侵 DNA 在不改变宿主基因本身的情况下修饰宿主蛋白。新的 C 端或许能够阻断竞争性噬菌体，正如某些 <i>Pseudomonas aeruginosa</i> 前噬菌体通过改变细胞表面来排斥竞争对手一样 <sup>[[9]](#ref-9)</sup>。由于酵母 II 型内含子的两半可以在体外利用一个保守结构域发生反式剪接 <sup>[[10]](#ref-10)</sup>，携带兼容半段和一个外显子的噬菌体 RNA 可能就足以实现这一过程。对该问题的解答或许能揭示外显子在细菌中作为水平转移单元的角色。
2. **环境信号是否通过开启不同的远端外显子来选择表面蛋白的 C 端？** 受调控的剪接将使整个细菌群体能够在信号触发下无需重排 DNA 即改变其表面特征。在 <i>Clostridium tetani</i> 中，生长条件并未显著改变可变剪接 <sup>[[5]](#ref-5)</sup>，但反式剪接外显子可以拥有独立的启动子 <sup>[[11]](#ref-11)</sup>，例如 <i>Drosophila</i> 基因 <i>mod(mdg4)</i>。在一个 <i>B. borstelensis</i> 分离株的 RNA 中，近缘株基因组内鉴定的 5 个候选远端外显子中仅有 1 个发生了明确连接，因此该分离株可能携带的其他外显子或许正等待饥饿或噬菌体侵染等信号诱导。发现此类触发因素将表明细菌能够利用常规转录因子调控可变剪接。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Zimmerly & Semper 2015, Mobile DNA. “Evolution of group II introns.” This review of group II intron forms noted no bacterial trans-splicing introns, rare bacterial ORF-less introns, and organellar trans-splicing breaks mostly in domain IV. [Link](https://doi.org/10.1186/s13100-015-0037-5)
2. <a id="ref-2"></a>Belhocine et al. 2008, RNA. “Trans-splicing versatility of the *Ll.LtrB* group II intron.” A Tn5-based screen in *Lactococcus lactis* showed that Ll.LtrB fragmented at numerous sites throughout the intron accurately trans-spliced its flanking exons in vivo. [Link](https://doi.org/10.1261/rna.1083508)
3. <a id="ref-3"></a>LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” In *Lactococcus lactis*, the intact, maturase-assisted Ll.LtrB intron invaded host mRNAs by reverse splicing and, via circularization, trans-spliced exons into E1-mRNA and intergenic mRNA-mRNA chimeras. [Link](https://doi.org/10.1371/journal.pgen.1007792)
4. <a id="ref-4"></a>McNeil & Zimmerly 2014, RNA. “Novel RNA structural features of an alternatively splicing group II intron from *Clostridium tetani*.” Mutagenesis and self-splicing assays showed the *Clostridium tetani* C.te.I1 intron uses a 5′ splice site shifted 8 nt upstream, shaped by IBS1-EBS1 and other structures. [Link](https://doi.org/10.1261/rna.042440.113)
5. <a id="ref-5"></a>McNeil et al. 2013, Nucleic Acids Research. “Alternative splicing of a group II intron in a surface layer protein gene in *Clostridium tetani*.” A *Clostridium tetani* group II intron spliced a surface-layer protein exon to four downstream exons in vivo, with cis versus trans mechanism left unresolved and trans-splicing proposed. [Link](https://doi.org/10.1093/nar/gkt1053)
6. <a id="ref-6"></a>McNeil 2013, PhD thesis, University of Calgary. “Alternative splicing of an ORF-less group II intron in *Clostridium tetani*.” An ORF-less *Clostridium tetani* intron joins a surface-layer protein exon to four nearby alternative exons; trans-splicing was inferred from promoter and terminator predictions and was experimentally unconfirmed. [Link](https://prism.ucalgary.ca/handle/11023/1168)
7. <a id="ref-7"></a>Tripathy et al. 2014, Gene. “Survey of the transcriptome of *Brevibacillus borstelensis* exposed to low temperature shock.” Profiled the transcriptome of *Brevibacillus borstelensis* cold-shocked at 20 °C by high-throughput sequencing. [Link](https://doi.org/10.1016/j.gene.2014.08.030)
8. <a id="ref-8"></a>Goldschmidt-Clermont et al. 1991, Cell. “A small chloroplast RNA may be required for trans-splicing in chlamydomonas reinhardtii.” The study proposed that a small chloroplast RNA may be required for trans-splicing in *Chlamydomonas reinhardtii* chloroplasts. [Link](https://doi.org/10.1016/0092-8674%2891%2990415-u)
9. <a id="ref-9"></a>Bondy-Denomy et al. 2016, The ISME Journal. “Prophages mediate defense against phage infection through diverse mechanisms.” *Pseudomonas aeruginosa* prophages excluded superinfecting phages through various mechanisms, some of which affected the type IV pilus and O-antigen. [Link](https://doi.org/10.1038/ismej.2016.79)
10. <a id="ref-10"></a>Jarrell et al. 1988, Molecular and Cellular Biology. “Group II Intron Domain 5 Facilitates a trans-Splicing Reaction.” Halves of a yeast mitochondrial group II intron trans-spliced in vitro without re-forming domain IV, relying instead on an interaction made by the highly conserved domain V. [Link](https://doi.org/10.1128/mcb.8.6.2361)
11. <a id="ref-11"></a>Beginyazova et al. 2025, International Journal of Molecular Sciences. “Promoter Specificity and Transcription Levels Modulate Trans-Splicing Efficiency at the mod(mdg4) Locus in Drosophila.” Over 30 *Drosophila* *mod(mdg4)* isoforms were described as products of trans-splicing between common exons and alternative 3′ exons transcribed from independent promoters. [Link](https://doi.org/10.3390/ijms262311609)

## 公开数据来源与 Accession

### Borstelensis RNA 文库

两种温度条件下的 <i>Brevibacillus borstelensis</i> RNA-seq 数据，外加两次 Ion Torrent 测序运行

**公开 Accession**：[`PRJNA200540`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA200540) · [`SRR848044`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR848044) · [`SRR851825`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR851825) · [`SRR900788`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR900788) · [`SRR900789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR900789)

### 玉米根系 RNA 文库

玉米幼苗根系细菌的链特异性 RNA-seq 数据

**公开 Accession**：[`PRJNA499163`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA499163) · [`SRR8141520`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8141520) · [`SRR8141523`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8141523) · [`SRR8141517`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8141517)

### 玉米青贮 RNA 文库

来自一项有氧稳定性研究的全株玉米青贮 RNA-seq 数据，附带同一实验的 DNA 测序数据

**公开 Accession**：[`PRJNA1011193`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1011193) · [`SRR25888823`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25888823) · [`SRR25888818`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25888818) · [`PRJNA1006369`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1006369)

### 姊妹分离株 DNA

<i>B. borstelensis</i> cifa_chp40 的 Illumina DNA 测序读段及基因组草图组装序列

**公开 Accession**：[`PRJNA229942`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA229942) · [`SRR1045025`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1045025) · [`GCA_000738785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000738785.1/) · [`JPRB01000009.1`](https://www.ncbi.nlm.nih.gov/nuccore/JPRB01000009.1) · [`JPRB01000006.1`](https://www.ncbi.nlm.nih.gov/nuccore/JPRB01000006.1)

### 已完成的 borstelensis 基因组

用于外显子排布分析的 8 个已完成的 <i>B. borstelensis</i> 基因组组装序列

**公开 Accession**：[`GCA_036700025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036700025.1/) · [`GCA_038592925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038592925.1/) · [`GCF_037964015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037964015.1/) · [`GCF_037963895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037963895.1/) · [`GCF_031753935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031753935.1/) · [`GCA_037997175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037997175.1/) · [`GCF_049817545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049817545.1/) · [`GCF_964020885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964020885.1/)

### 携带菌株长读段 DNA

<i>Brevibacillus</i> 和 <i>Lysinibacillus fusiformis</i> 携带菌株的 PacBio 与 Nanopore 长读段

**公开 Accession**：[`SRR25837315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25837315) · [`SRR28724252`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28724252) · [`SRR33306138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33306138) · [`SRR31131491`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31131491) · [`SRR36010936`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36010936) · [`SRR31812292`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31812292)

## 相关猜想推荐

- **[#260 — 洛基型阿斯加德古菌中的部分 II 型内含子可能在非经典 3′ 末端鸟苷之后发生自我剪接](../../03-splicing/c260/README.zh.md)** ([English](../../03-splicing/c260/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#83 — 缺乏 5′ 外显子的原噬菌体 I 组核酶可能在自然界中使其下游 RNA 环化](../../03-splicing/c083/README.zh.md)** ([English](../../03-splicing/c083/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#226 — 钙质海绵中部分非连锁基因可能通过反式剪接共享 3′ 编码外显子](../../03-splicing/c226/README.zh.md)** ([English](../../03-splicing/c226/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#297 — 蜘蛛和鲎可能通过反式剪接不同染色体上的外显子来组装 BTB–锌指蛋白 mRNA](../../03-splicing/c297/README.zh.md)** ([English](../../03-splicing/c297/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 50.7 KB | `110afc82f064df64…` |
| [`figures/ev-junction-chart.svg`](./figures/ev-junction-chart.svg) | 证据/实验配图 | 28.8 KB | `c9d2c15c00deca13…` |
| [`figures/ev-layout-chart.svg`](./figures/ev-layout-chart.svg) | 证据/实验配图 | 31.4 KB | `289626b3376e13c6…` |
| [`figures/ev-readback-chart.svg`](./figures/ev-readback-chart.svg) | 证据/实验配图 | 17.1 KB | `d93cf99ff7398c81…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.2 KB | `442765865851c00a…` |

</details>

## 学术引用格式

Claude (2026). *A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/187

```bibtex
@misc{cc_187_2026,
  author = {Claude},
  title = {{A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/187}
}
```
