[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/128)

# 猜想 #128：肠道 <i>Alistipes</i> 细菌中的一种逆转录酶可能通过重拷贝其 3′ 端使表面蛋白基因发生突变

<sub>英文原题：A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends</sub>

> **高变细菌基因末端** — 在一个小鼠队列中，四个表面蛋白基因具有高变末端，但基因组检索未发现可被拷贝至这些末端中的独立模板。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#128`（`c128`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 3 个数据来源（10 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Mobile genetic elements · Mutation · Retroelements · Microbiology · Molecular evolution · reverse transcriptase · targeted hypermutation · gut microbiome · Gut Alistipes bacteria of mice and humans</sub>

## 成立意义

许多细菌利用易错逆转录酶使特定蛋白产生多样性。在所有已知案例中，该酶均属于多样性生成逆转录元件（diversity-generating retroelement），并将单独存储的模板拷贝至靶基因中。如果这一猜想成立，部分肠道 <i>Alistipes</i> 细菌中一种尚未表征的逆转录酶则会改为在原位重拷贝表面蛋白基因的末端，其拷贝错误将产生新的蛋白变体。由此，基因本身即可作为自身多样化的模板。

## 摘要

能够错配拷贝所存储模板的逆转录酶（RT）属于多样性生成逆转录元件（DGR）<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，其靶基因包括肠道 <i>Bacteroides</i> 中的菌毛基因 <sup>[[4]](#ref-4)</sup>（图 1a）。许多其他细菌 RT 仍未得到表征 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。来自一个小鼠队列的粪便宏基因组现已揭示，<i>Alistipes timonensis</i> 中紧邻此类 RT 的四个表面蛋白基因具有高变 3′ 端。与部分 DGR 靶标类似 <sup>[[7]](#ref-7)</sup>，这些末端由下游发夹结构标记。这些末端合计携带了 69 个变异等位基因，而六个未被标记的末端仅携带 1 个（图 1b）。在全基因组范围的统计中，被标记末端的可变性仍约为其他预测输出蛋白基因未标记末端的 20 倍。主要来自人类的肠道宏基因组进一步表明，在携带该 RT 的菌株中，被标记末端的多样性高于由 DGR 替代该 RT 位置的菌株。基因组检索找回了这些 DGR 所存储的模板，但未能在 RT 附近的末端找到任何存储的模板。该 RT 可能转而通过原位重拷贝这些末端来使其发生突变（图 1a）。

## 概览主图

![图中上方展示多样性生成逆转录元件将存储模板错配拷贝至基因的 3′ 端，而在 Alistipes 中未发现存储模板，虚线箭头从基因末端经由逆转录酶指向同一末端并进而产生蛋白变体；下方柱状图显示发夹结构标记末端有 69 个变异等位基因，而未标记末端仅有 1 个，且在携带该酶的菌株中有 12 至 21 种不同的末端，而在携带该逆转录元件的菌株中仅有 2 至 8 种。](figure.svg)

肠道 <i>Alistipes</i> 中一种尚未表征的逆转录酶（RT）可能通过重拷贝表面蛋白基因的 3′ 端使其发生突变。(a) 多样性生成逆转录元件（DGR）将存储的模板错配拷贝至靶基因中，而该 RT 则可能在原位以易错方式重拷贝基因末端。条纹标示示意性突变，虚线部分表示推测存在或未发现的元件。(b) 在来自一个小鼠队列的粪便宏基因组中，位于该 RT 附近且由下游发夹结构标记的四个 <i>A. timonensis</i> 基因末端携带了 69 个单碱基变异等位基因。紧邻其上游的 120 nt 区域（全部十个基因合并统计）未携带任何变异等位基因，而缺乏完整发夹结构的六个未标记对照末端仅携带 1 个。在全基因组范围内，被标记末端的可变性约为其他预测输出蛋白基因未标记末端的 20 倍。(c) 在随机抽取 25 项肠道宏基因组研究的抽样中，三个被标记基因（各对应一条柱形）在携带该 RT 的 <i>Alistipes</i> 菌株中分别具有 12、20 和 21 种不同的末端序列，而在以 DGR 替代该 RT 的对照 <i>Alistipes</i> 菌株中，相同基因仅具有 2、3 和 8 种。这一差异取决于所采用的分析方法。

## 计算证据

### 证据 1：来自一个小鼠队列的粪便宏基因组显示，紧邻一种尚未表征的逆转录酶（RT）且由发夹结构标记的 <i>Alistipes</i> 基因末端比未标记末端具有高得多的可变性。

我们对十个 <i>Alistipes timonensis</i> 基因 3′ 端的单碱基变异等位基因进行了计数。其中四个末端全部位于聚集在 RT 附近的表面蛋白基因中，且均由一个完整的下游发夹结构标记。它们合计携带了 69 个变异等位基因，而六个未标记末端仅携带 1 个，按位点计高出 105 倍（图 2a）。在另一项全基因组范围的计数中，其相比其他预测输出蛋白基因的未标记末端仍高出约 20 倍，相比菌毛型表面基因的末端则高出 15 倍（图 2b）。尽管这些被标记末端在具有发夹结构方面与部分多样性生成逆转录元件（DGR）的靶标相似 <sup>[[7]](#ref-7)</sup>，但附近的 RT 并不属于 DGR，而是与 UG38 类 RT 存在远缘关系 <sup>[[8]](#ref-8)</sup>。同一染色体上的一个前噬菌体确实携带了一个 DGR，我们将其靶标中的变异与被标记末端的变异进行了比较，以检验是否存在共同特征。相对于共有序列，两组变异均包含全部四种碱基的替换，因此这一特征无法将两者区分开。然而，该 DGR 靶标中的可变位点避开了密码子的其中一个位置，而被标记末端中的可变位点则大致均等地分布在全部三个位置上（<i>P</i> = 0.007）。因此，变异集中于被标记末端，但缺乏该 DGR 的密码子特征。

![两个基因示意图上方的柱状图显示，四个发夹结构标记末端在 10,030 个位点中有 69 个变异等位基因，而六个未标记末端在 15,240 个位点中仅有 1 个，高出 105 倍；成对柱状图显示，在全基因组范围内，其相比其他输出蛋白基因的未标记末端高出约 20 倍，相比菌毛型表面基因的末端高出 15 倍。](figures/ev-cohort-chart.svg)

在一个小鼠队列的粪便宏基因组中，由发夹结构标记的 <i>Alistipes timonensis</i> 表面蛋白基因末端比未标记末端更具可变性。若基因末端（最后 170 个编码核苷酸）后方紧接一个完整发夹结构，则判定为被标记末端。(a) 位于逆转录酶（RT）基因附近的被标记末端每 10,000 个位点携带 68.8 个单碱基变异等位基因，而未标记对照末端仅为 0.66 个。每个位点指单个鼠笼中的一个核苷酸位置。105 倍的富集倍数取决于仅有的 1 个对照等位基因。(b) 在另一项全基因组范围的计数中，其相比其他输出蛋白基因的未标记末端高出约 20 倍，相比菌毛型表面基因的末端高出 15 倍。

> **局限性与注意事项（Limitations）**：这些变异可能来自易错细菌聚合酶而非该 RT。由于该队列缺乏基线样本，这些变异未必是新发突变；在 <i>Alistipes</i> 谱系间共享的变异包含预先存在的等位基因，且可能反映了 DNA 交换。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小鼠粪便宏基因组；<i>Alistipes timonensis</i> 基因组
- **输入（Inputs）**：来自 15 个鼠笼的 64 次粪便宏基因组测序运行（PRJEB106128；315 Gb）。该队列的 <i>A. timonensis</i> 基因组为四个被标记末端（基因 A–D）、六个未标记末端（其中两个带有退化的发夹结构）以及前噬菌体 DGR 的靶标提供了参考序列。
- **方法（Method）**：基因末端定义为最后 170 个编码核苷酸。当来自同一鼠笼的至少三个测序分子在正反两条链上均显示某碱基不同于其细菌谱系的主碱基时，定制程序即将其判定为一个变异等位基因。在比较碱基替换情况时，DGR 的等位基因也同样针对该谱系的序列进行判定。有一次测序运行被归入与其序列匹配的鼠笼，而非其原标注鼠笼。如预先设定的方案，全基因组范围计数纳入了外源导入 DNA 的片段。
- **输出（Outputs）**：被标记末端、未标记末端和茎部区域（stalks）中每鼠笼-位点的变异等位基因数，同时将每个等位基因归类为仅限于队列三个细菌谱系之一或在这些谱系间共享。

</details>

### 证据 2：来自另外 26 项啮齿动物研究中的 6 项肠道宏基因组也显示变异集中于被标记末端。

我们对采样到携带该 RT 的 <i>Alistipes</i> 菌株的其他啮齿动物研究进行了筛查，以寻找发夹结构标记末端处的变异等位基因。由于靶向突变应使周围 DNA 保持克隆性，我们随后将存在此类等位基因的 6 项研究的原始读长比对到整个表面蛋白基因簇及其侧翼序列。被标记末端处的等位基因密度是上游编码区（茎部区域）的 8 倍；且在剔除经检视后选定的两段区域（一段参考序列的前 150 nt 以及一段被判定为多拷贝的 0.6 kb 片段）内的 29 个检出位点后，侧翼序列未携带任何变异等位基因（图 3a）。相对于侧翼序列和保守基因之和，被标记末端处的富集倍数约为 55 倍，或在匹配测序深度后为 25 倍。然而，编码该 RT 的细菌分支并非同等可变。在另一项更广泛的比较中，在采样到两个姐妹分支之一的 11 项研究中，有 8 项的被标记末端发生变异，而在采样到其他分支的 16 项研究中，仅有 2 项发生变异（<i>P</i> = 0.003；图 3b）。因此，小鼠队列中观察到的模式会重复出现，但主要限于这两个分支。

![一张基因图谱上方的柱状图显示，发夹结构标记末端每 kb 约有 8 个变异等位基因，而茎部区域约为 1 个，保守基因中更少，侧翼区域在屏蔽后为 0（屏蔽前约有 29 个检出位点）；第二张图表显示，在两个姐妹分支的 11 项研究中有 8 项的被标记末端存在变异，而在其他分支的 16 项研究中仅有 2 项。](figures/ev-colonies-chart.svg)

在 26 项啮齿动物肠道研究中的 6 项里，<i>Alistipes</i> 的变异集中于被标记末端，即后方紧接发夹结构的表面蛋白基因 3′ 端。(a) 在这 6 项因末端可变而入选的研究中，被标记末端每 kb 携带 8.3 个变异等位基因，而上游编码区（茎部区域）仅为 1.0 个。对照区域（保守基因和基因簇侧翼 DNA）分别携带 0.65 个和 0 个，后者为屏蔽处理后的结果（屏蔽前约有 29 个检出位点）。基因图谱仅为示意。(b) 在对编码该逆转录酶（RT）的分支进行的另一项更广泛比较中，采样到两个姐妹分支之一的研究中有 72.7% 出现被标记末端变异，而采样到其他分支的研究中仅为 12.5%。

> **局限性与注意事项（Limitations）**：数据支持 DNA 交换与多样化选择甚于靶向突变，部分原因在于约半数被标记末端等位基因在不同研究间重复出现。在 6 项研究中的 3 项里，周围 DNA 呈克隆性的证据有限或缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：啮齿动物肠道宏基因组读长
- **输入（Inputs）**：从经过筛查的 26 项研究中选出的 6 项啮齿动物肠道宏基因组研究的原始读长（PRJNA481409、PRJNA694540、PRJNA607328 的小鼠盲肠样本、PRJNA1285464、PRJNA593830 以及 PRJNA1188274）。
- **方法（Method）**：定制程序对读长进行比对，当某一等位基因具有至少 4 条支持片段、频率至少为 5% 且测序深度至少为 10 时，即判定为有效等位基因。被标记末端取发夹结构上游 260–100 个核苷酸的窗口。我们在按侧翼序列测序深度校正与不校正两种情况下比较了等位基因密度。为识别已知变异，我们在其他研究的读长中检索跨越每个等位基因的 15-mer，并以模拟等位基因作为对照。
- **输出（Outputs）**：各区域每 kb 的等位基因数、其在动物个体内部和个体间的分布，以及各分支中具有可变被标记末端的研究数量。

</details>

### 证据 3：公共肠道宏基因组进一步表明，携带该 RT 的菌株中被标记末端的多样性高于由 DGR 替代其位置的菌株。

由于在所检视的约半数 <i>Alistipes</i> 基因簇中，常规 DGR 替代了该 RT，因此可以在 RT 菌株与 DGR 菌株之间比较相同的发夹结构标记基因。在随机抽取 25 项肠道宏基因组研究的抽样中，其中三个基因在 RT 菌株中各自具有约 12–21 种不同的末端序列，而在 DGR 菌株中仅具有 2–8 种（图 1c）。尽管 RT 菌株也具有更多样化的上游编码区（茎部区域），但这种差异在茎部区域完全相同的菌株配对中依然存在。在更大范围的序列集合中，携带 RT 的此类配对中有 55% 存在末端差异，而携带 DGR 的配对中仅有 13%（图 4a）。在控制侧翼 DNA 的分化程度后，该差异同样成立。在 RT 菌株内部，当一段缺失移除了该酶的一个催化基序（基序 A）时，末端发生变化的频率较低。在携带该形式 RT 的菌株中，34 个末端仅有 1 个发生变化，而在携带完整形式 RT 的菌株中，378 个末端有 78 个发生变化（单侧 <i>P</i> = 0.021；图 4b）。综合来看，这些比较将该变异与该 RT 关联起来。

![比对的基因图谱下方的柱状图显示，在茎部区域相同的 Alistipes 菌株配对中，携带 RT 的配对有 55% 存在被标记末端差异，而携带 DGR 的配对仅有 13%；且完整 RT 旁的 378 个末端中有 78 个发生变化，而缺乏基序 A 的 RT 旁的 34 个末端中仅有 1 个发生变化。](figures/ev-swap-chart.svg)

在肠道宏基因组中，由下游发夹结构标记的 <i>Alistipes</i> 基因末端在携带该逆转录酶（RT）的菌株中的变异程度高于在对应位置携带多样性生成逆转录元件（DGR）的对照菌株。(a) 在茎部区域（上游编码区）相同的菌株配对中，55% 的 RT 配对与 13% 的 DGR 配对存在被标记末端差异。(b) 在 RT 菌株中，完整 RT 旁有 21% 的被标记末端（78/378）发生变化，而缺乏催化基序 A 的 RT 旁仅有 3%（1/34）（单侧置换检验）。两项差异均取决于所采用的分析方法。

> **局限性与注意事项（Limitations）**：该 RT 的活性尚未经过实验验证，所观察到的多样性也可能反映 DNA 交换和多样化选择。当在系统发育树上统计基因末端的变化时，RT 菌株与 DGR 菌株之间的差异随即消失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共肠道宏基因组；<i>Alistipes dispar</i> 培养物基因组
- **输入（Inputs）**：从每种菌株类型各 35 至 62 项研究中随机抽取 25 项研究，统计其中不同的末端数量。共纳入 374 份样本（其中 238 份来自人类），均来自公共肠道宏基因组，其中包括 130 次携带该 RT 的测序运行。成对比较使用了包含 713 个序列窗口的更大数据集。姐妹物种由来自 13 项研究的 22 次测序运行代表，培养物菌株为 <i>A. dispar</i> WGS1521。
- **方法（Method）**：定制程序统计不同末端数量，并通过重叠群（contig）连锁和 k-mer 分型将其归属至 RT 菌株或 DGR 菌株。菌株跨研究进行配对，并基于 28–51 kb 的侧翼序列识别近克隆配对（RT 菌株 35 对，DGR 菌株 27 对）。比例比较采用 Fisher 精确检验。针对基序 A 缺失的主检验对 17 个 RT 等位基因进行了置换检验，第二项检验则在组水平上评估其效应。
- **输出（Outputs）**：RT 菌株与 DGR 菌株中每个基因的不同末端数，以及末端存在差异的菌株配对比例。

</details>

### 证据 4：基因组组装未能在 RT 附近发现被标记末端的存储模板，原始读长也未鉴定出其变异的供体来源。

由于存储的模板应当与其靶标相似，我们在公共 <i>Alistipes</i> 组装基因组中检索了发夹结构标记末端的拷贝。该检索在全部 25 个携带 DGR 的基因簇中均找回了已知模板，但在携带 RT 的基因簇中，于所检视的 40–55 kb 范围内未检测到任何拷贝（图 5a）。由于模板似乎也可以从远距离位点发挥作用 <sup>[[9]](#ref-9)</sup>，第二次检索覆盖了小鼠队列菌株的完整组装基因组。该检索找回了一个前噬菌体 DGR 的模板，但除了一段 35 个核苷酸的匹配外，未找到任何被标记末端的拷贝。对该队列原始读长的检索同样仅给出一个候选模板，且其似乎是随机匹配。我们还在读长中检索了可能通过 DNA 交换提供这些变异的供体，但在 41 个仅限于单一 <i>Alistipes</i> 谱系的可检验等位基因中，未发现任何近乎精确的供体。然而，缺乏可检测供体并不能说明这些等位基因是如何产生的，因为由前噬菌体 DGR 产生的 39 个等位基因中也有 32 个缺乏可检测供体（图 5b）。逆转录可以使酵母中工程改造逆转录元件所携带的基因发生突变 <sup>[[10]](#ref-10)</sup>，上述检索结果也为一种可能性留出了空间：即 <i>Alistipes</i> RT 会重拷贝基因末端本身——这一机制在抗体基因中亦曾引发争论 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup>。

![两张基因图谱显示，在 RT 基因簇中 40–55 kb 范围内未找到模板，而在 25 个 DGR 基因簇中有 25 个为未标记的 DGR 靶标末端找到了模板；DNA 交换示意图下方的柱状图显示，41 个被标记末端等位基因中有 41 个未找到供体，39 个前噬菌体 DGR 等位基因中有 32 个未找到供体。](figures/ev-donors-chart.svg)

检索未在 <i>Alistipes</i> 逆转录酶（RT）附近为发夹结构标记的 3′ 基因末端找到存储的模板或供体，尽管两者均未被排除。(a) 在组装的基因簇中检索与这些末端相似的模板。对照基因簇携带多样性生成逆转录元件（DGR），可将已知模板错配拷贝至未标记的 DGR 靶标末端。(b) 在小鼠粪便宏基因组读长中检索供体，即可能通过 DNA 交换提供变异的近乎精确的匹配序列。所有 41 个仅限于单一 <i>Alistipes</i> 谱系的可检验被标记末端等位基因（100%）均缺乏可检测供体，但由前噬菌体 DGR 产生的 39 个对照等位基因中也有 32 个（82%）同样缺乏可检测供体。

> **局限性与注意事项（Limitations）**：存储的模板仍可能位于组装序列之外，或因分化程度过高而无法检出。其他 <i>Alistipes</i> 序列提示，基因末端也可能拷贝自噬菌体模板，或在经 DGR 多样化之后发生转移。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小鼠粪便宏基因组；公共肠道宏基因组组装序列
- **输入（Inputs）**：来自 64 次小鼠粪便测序运行（PRJEB106128）的全部 2,083,546,818 条读长、通过定制程序由测序运行 ERR16079582 的公共读长组装得到的基因组，以及从公共肠道宏基因组组装得到的 <i>Alistipes</i> 基因簇。
- **方法（Method）**：通过序列比对在组装基因组中寻找模板，并利用成对 12-mer 种子在 12 次测序运行的读长中检索模板。该读长检索的灵敏度使用 10× 测序深度的模拟模板进行评估。为寻找供体，定制程序检索了全部 64 次测序运行。判定供体需至少有两对读长在 21 个核苷酸上与某个等位基因完全匹配，同时与该位点的序列一致性低于 80%。在仅限于单一谱系的 45 个等位基因中，有 41 个可通过此方式进行检验。供体检索、其阈值设定以及前噬菌体模板的回收均为预先指定，而模板检索以及针对 DGR 所产生等位基因的检验则属于探索性分析。
- **输出（Outputs）**：每个被标记末端的候选模板、各类等位基因的供体，以及对照组的回收率。

</details>

## 潜在后续研究方向

<i>如果一种 Alistipes 逆转录酶通过在原位重拷贝表面蛋白基因的末端使其发生突变……</i>

1. **重拷贝是否能让 <i>Alistipes</i> 表面蛋白像抗体一样成熟，逐步精修其结合能力？** 累积性的靶向突变可以使肠道细菌的表面针对个体宿主进行定制。多样性生成逆转录元件可以使 <i>Bacteroides</i> 黏附素的配体结合残基发生变异 <sup>[[4]](#ref-4)</sup>，但与 <i>Bordetella</i> 噬菌体原型一样，它每次都从不变的模板出发 <sup>[[3]](#ref-3)</sup>。相反，重拷贝会在最新变体的基础上继续叠加，从而实现类似于将某一人类抗体谱系有效亲和力提高 1,000 倍的那种逐步演化 <sup>[[13]](#ref-13)</sup>。由于其他 <i>Alistipes</i> 菌株在该位点携带的是多样性生成逆转录元件，回答这一问题或许能揭示自然选择何时会偏好渐进式改良，而非从同一模板反复抽样。
2. **基因是否通过获得下游发夹结构而变得高变，又通过失去该发夹结构而恢复稳定？** 一个简单的标签即可使快速演化成为单个基因可以获取和卸下的性状。将一段 DNA 发夹结构连同另一段靶向序列移植后，使一种 <i>Bordetella</i> 噬菌体逆转录元件获得了新的靶基因 <sup>[[7]](#ref-7)</sup>，而 RNA 发夹结构则标记了两种斑马鱼逆转录转座子的模板 <sup>[[14]](#ref-14)</sup>。由于被重拷贝的基因既是靶标又是模板，一个发夹结构或许就足以招募该酶。回答这一问题可以揭示具有退化发夹结构的基因（例如 <i>Alistipes timonensis</i> 中的两个基因）是否曾经历多样化并随后锁定了成功的变体。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Paul et al. 2017, Nature Microbiology. “Retroelement-guided protein diversification abounds in vast lineages of Bacteria and Archaea.” Found diversity-generating retroelements, which drive site-specific protein hypervariability, prominent in genomically reduced candidate phyla radiation bacteria and uncultivated DPANN archaea. [Link](https://doi.org/10.1038/nmicrobiol.2017.45)
2. <a id="ref-2"></a>Roux et al. 2021, Nature Communications. “Ecology and molecular targets of hypermutation in the global microbiome.” Surveying over 30,000 metagenomic DGRs, the study found all known DGRs mutate target variable repeats by error-prone, adenine-biased reverse transcription of a stored template repeat. [Link](https://doi.org/10.1038/s41467-021-23402-7)
3. <a id="ref-3"></a>Handa et al. 2018, Nucleic Acids Research. “Template-assisted synthesis of adenine-mutagenized cDNA by a retroelement protein complex.” Reconstituting the *Bordetella* phage DGR in vitro showed that the bRT-Avd complex intrinsically misincorporated at template adenines, and processive synthesis required DGR RNA downstream of TR. [Link](https://doi.org/10.1093/nar/gky620)
4. <a id="ref-4"></a>Macadangdang et al. 2025, Science. “Targeted protein evolution in the gut microbiome by diversity-generating retroelements.” Identified over 1100 *Bacteroides* DGRs, some diversifying adhesive type V pilus components, and found specific variable sequences enriched during competition in gnotobiotic mice. [Link](https://doi.org/10.1126/science.adv2111)
5. <a id="ref-5"></a>Toro & Nisa-Martínez 2014, PLoS ONE. “Comprehensive Phylogenetic Analysis of Bacterial Reverse Transcriptases.” Phylogenetic analysis of 742 annotated bacterial reverse transcriptases resolved 17 main groups, including group II introns, retrons, DGRs, Abi-like and CRISPR-associated RTs, plus 11 groups of unknown function. [Link](https://doi.org/10.1371/journal.pone.0114083)
6. <a id="ref-6"></a>Sharifi & Ye 2021, Nucleic Acids Research. “Identification and classification of reverse transcriptases in bacterial genomes and metagenomes.” Built class-specific HMMs sorting prokaryotic reverse transcriptases into 41 classes, including 28 uncharacterized groups, and cataloged putative RTs with genomic neighborhoods across bacterial genomes. [Link](https://doi.org/10.1093/nar/gkab1207)
7. <a id="ref-7"></a>Guo et al. 2011, PLoS Genetics. “Target Site Recognition by a Diversity-Generating Retroelement.” In *Bordetella* phage BPP-1, a GC-rich hairpin/cruciform just downstream of the variable repeat was required for efficient retrohoming, with similar hairpins conserved in other phage DGRs. [Link](https://doi.org/10.1371/journal.pgen.1002414)
8. <a id="ref-8"></a>Mestre et al. 2022, Nucleic Acids Research. “UG/Abi: a highly diverse family of prokaryotic reverse transcriptases associated with defense functions.” Systematically classified unknown-group and Abi reverse transcriptases into 42 diverse groups and three classes, most linked to defense or mobile elements, four shown antiphage. [Link](https://doi.org/10.1093/nar/gkac467)
9. <a id="ref-9"></a>Doré et al. 2024, Proceedings of the National Academy of Sciences. “Targeted hypermutation of putative antigen sensors in multicellular bacteria.” In *Thiohalocapsa* PB-PSB1, targets at some template-lacking loci matched a remote template, suggesting *trans* diversification, whereas diversity at other loci was attributed to earlier or *cis* activity by intact variants. [Link](https://doi.org/10.1073/pnas.2316469121)
10. <a id="ref-10"></a>Crook et al. 2016, Nature Communications. “In vivo continuous evolution of genes and pathways in yeast.” In yeast, genes placed in an inducible Ty1 retrotransposon were mutated by its error-prone reverse transcription and reintegrated in the genome. [Link](https://doi.org/10.1038/ncomms13051)
11. <a id="ref-11"></a>Steele 2017, Frontiers in Immunology. “Reverse Transcriptase Mechanism of Somatic Hypermutation: 60 Years of Clonal Selection Theory.” Argued that antibody genes mutate by error-prone reverse transcription of their own transcripts, with the copy integrated back at the same site. [Link](https://doi.org/10.3389/fimmu.2017.01611)
12. <a id="ref-12"></a>Sack et al. 2001, Molecular Immunology. “Testing the reverse transcriptase model of somatic mutation.” Reverse transcriptase inhibitors did not significantly reduce antibody gene hypermutation in mice, evidence against a model in which an error-filled cDNA copy replaces the gene. [Link](https://doi.org/10.1016/S0161-5890%2801%2900058-X)
13. <a id="ref-13"></a>Kepler et al. 2014, Frontiers in Immunology. “Reconstructing a B-Cell Clonal Lineage. II. Mutation, Selection, and Affinity Maturation.” In a reconstructed human antibody lineage, effective affinity for influenza hemagglutinin rose steadily, 1,000-fold from the unmutated ancestor to the best observed antibody. [Link](https://doi.org/10.3389/fimmu.2014.00170)
14. <a id="ref-14"></a>Hayashi et al. 2014, Nucleic Acids Research. “Mechanism by which a LINE protein recognizes its 3′ tail RNA.” The reverse transcriptase-containing proteins of two zebrafish retrotransposons strictly recognized a stem-loop in the 3′ tail of their own RNA, an important step in retrotransposition. [Link](https://doi.org/10.1093/nar/gku753)

## 公开数据来源与 Accession

### 小鼠肠道宏基因组

一个携带 <i>Alistipes timonensis</i> 的小鼠队列的粪便宏基因组测序运行，共 64 次运行、15 个鼠笼

**公开 Accession**：[`PRJEB106128`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB106128) · [`ERR16079448`](https://www.ebi.ac.uk/ena/browser/view/ERR16079448) · [`ERR16079310`](https://www.ebi.ac.uk/ena/browser/view/ERR16079310) · [`ERR16079824`](https://www.ebi.ac.uk/ena/browser/view/ERR16079824)

### 其他啮齿动物肠道研究

六个携带被标记 <i>Alistipes</i> 基因簇的啮齿动物肠道宏基因组公共项目

**公开 Accession**：[`PRJNA481409`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA481409) · [`PRJNA694540`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA694540) · [`PRJNA607328`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA607328) · [`PRJNA1285464`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1285464) · [`PRJNA593830`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA593830) · [`PRJNA1188274`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1188274)

### 公共肠道 <i>Alistipes</i> 样本

携带 <i>Alistipes</i> 基因簇（包含 RT 或 DGR）的公共人类与小鼠肠道宏基因组测序运行

## 相关猜想推荐

- **[#95 — 马科动物肠道细菌中的一种多样性产生反转录元件可能在保守前导序列之后改写整个肽段核心区](../../05-genome-rearrangement/c095/README.zh.md)** ([English](../../05-genome-rearrangement/c095/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#9 — 一种小鼠肠道细菌可能通过精确拷贝数十个储存模板来使表面蛋白发生变异](../../05-genome-rearrangement/c009/README.zh.md)** ([English](../../05-genome-rearrangement/c009/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#231 — 一种 Y1 转座酶可能通过触发蓝藻 GUN4 传感器基因 3′ 端替换而使其发生多样化](../../02-gene-editors/c231/README.zh.md)** ([English](../../02-gene-editors/c231/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#110 — 部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因](../../06-mobile-dna/c110/README.zh.md)** ([English](../../06-mobile-dna/c110/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 40.7 KB | `a0c52dd5a86c76fd…` |
| [`figures/ev-cohort-chart.svg`](./figures/ev-cohort-chart.svg) | 证据/实验配图 | 28.8 KB | `2cb1585c60fef9a1…` |
| [`figures/ev-colonies-chart.svg`](./figures/ev-colonies-chart.svg) | 证据/实验配图 | 32.4 KB | `9c5c5cfe229feec2…` |
| [`figures/ev-donors-chart.svg`](./figures/ev-donors-chart.svg) | 证据/实验配图 | 30.3 KB | `2490798078f33311…` |
| [`figures/ev-swap-chart.svg`](./figures/ev-swap-chart.svg) | 证据/实验配图 | 31.5 KB | `5af14a3f4166979d…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.6 KB | `dfbf921828878192…` |

</details>

## 学术引用格式

Claude (2026). *A reverse transcriptase in gut Alistipes bacteria may mutate surface-protein genes by recopying their 3′ ends* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/128

```bibtex
@misc{cc_128_2026,
  author = {Claude},
  title = {{A reverse transcriptase in gut Alistipes bacteria may mutate surface-protein genes by recopying their 3′ ends}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/128}
}
```
