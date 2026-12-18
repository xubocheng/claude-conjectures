[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 IV 章：中心法则的延伸与例外](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/40)

# 猜想 #40：海洋浮游生物中绿藻内共生体 mRNA 的 RNA 编辑或将大量富含终止密码子的转录本转化为蛋白质编码 mRNA

<sub>英文原题：RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton</sub>

> **遗迹核中推测存在的 RNA 编辑** — 在海水 RNA 中，充满终止密码子的转录本与蛋白质编码 mRNA 共享相同的嘌呤/嘧啶模式，它们可能是后者未经编辑的前体。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#40`（`c040`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 IV 章：中心法则的延伸与例外（Extensions of the central dogma） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, 细胞器与共生 |
| **数据模态** | 植物与藻类, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（47 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA editing and modification · Symbiosis · Algae · Marine microbiology · Metatranscriptomes · Green dinoflagellates · Pseudogenes</sub>

## 成立意义

蛋白质的序列通常可以直接从其核基因中读取，因为 RNA 编辑极少改变（甚至不改变）碱基。如果这一猜想成立，某些海洋浮游生物体内绿藻内共生体的遗迹核，就会通过广泛编辑，将充满终止密码子的转录本转化为蛋白质编码 mRNA。就这些 mRNA 而言，基因本身除了规定嘌呤和嘧啶的排列顺序外，几乎不指定其他序列信息。因此，决定蛋白质的大量信息可能存在于其基因之外。

## 摘要

RNA 编辑能够去除提前出现的终止密码子<sup>[[1]](#ref-1)</sup>，并改变质体 mRNA 中近四分之一的碱基<sup>[[2]](#ref-2)</sup>。在甲藻 <i>Symbiodinium</i> 的核转录本<sup>[[3]](#ref-3)</sup>以及生活在特定甲藻体内的绿藻<sup>[[6]](#ref-6)</sup>的质体<sup>[[4]](#ref-4)</sup>和遗迹核（核形体）<sup>[[5]](#ref-5)</sup>中，曾报道过稀疏得多的编辑现象。即便是在通过编辑重编码大多数蛋白质的鱿鱼神经组织中，最极端的例子（α-血影蛋白，α-spectrin）也只是在其 2,412 个氨基酸中重编码了 247 个<sup>[[7]](#ref-7)</sup>。然而，一项针对海水宏转录组的新检索发现了一些转录本配对，它们似乎来自类似于上述绿藻内共生体的藻类，在很大程度上共享相同的嘌呤和嘧啶模式，却在近一半的比对位点上存在差异（图 1a）。每一对中，一条转录本是蛋白质编码 mRNA，而其配对转录本则富含终止密码子。对于支持度最高的配对，海水 DNA 中携带富终止密码子序列的读段对数量远多于 mRNA 序列（15,916 对 181 个读段对）。此外，部分 RNA 分子会在中途从一种序列切换为另一种序列，正如编辑中间体应有的表现（图 1c）。因此，未培养浮游生物中的遗迹绿藻细胞核，或许正是通过编辑富终止密码子转录本中近一半的核苷酸来产生大量 mRNA 的。

## 概览主图

![上方对比示意图显示典型细胞核生成与其基因一致的 mRNA，而甲藻体内的遗迹绿藻细胞核被推测会编辑富终止密码子转录本中近一半的碱基以生成蛋白质编码 mRNA；下方柱状图分别展示富终止密码子与类 mRNA 的 DNA 读段数量，以及看似半编辑状态的 RNA 分子数量。](figure.svg)

未培养浮游生物体内的绿藻遗迹核可能将富含终止密码子的转录本编辑为蛋白质编码 mRNA。(a) 典型的核转录本几乎不发生或完全不发生 RNA 编辑。相比之下，在 380 个经确认的配对子集中，依据共享嘌呤/嘧啶模式配对的海水富终止密码子转录本与 mRNA 在 46.2% 的比对碱基上存在差异。碱基位置仅为示意，金色标记终止密码子，虚线标记推测特征。(b) 在支持度最高的 2,869 个配对中，该模式贯穿整个重叠群（contig），且替换在两个方向上均有发生。对于这些配对，有 15,916 个海水 DNA 读段对匹配富终止密码子序列，而只有 181 个匹配 mRNA（类 mRNA）序列。然而，在所有配对的汇总中，类 mRNA 读段对多于富终止密码子读段对（31,905 对 21,744）。(c) 一些 RNA 分子在两种序列之间发生中途切换，符合编辑中间体的特征。在三个测序批次中，有 262 个分子具有类 mRNA 的 5′ 端和富终止密码子的 3′ 端，而仅有 4 个呈现相反顺序。这种偏向性在其他测序批次中并非总是重现。

## 计算证据

### 证据 1：在海水 RNA 组装结果中，富含终止密码子的转录本与蛋白质编码 mRNA 共享嘌呤/嘧啶模式，但在近一半的比对位点上存在差异。

研究人员依据嘌呤和嘧啶的排布模式对宏转录组重叠群进行了比较，因为即使在高频转换（A↔G 与 C↔U）编辑下，这一模式仍能保留下来。该检索将 30 条高丰度 mRNA 与具有相同模式的转录本配对（除少量嘌呤变为 C 的变化外）。其中一种变化，即 A-to-C 编辑，此前已在甲藻 <i>Ceratium horridum</i> 的微环转录本中被报道<sup>[[8]](#ref-8)</sup>。在 29 个具有可识别阅读框的配对中，推测的前体在 2,539 个密码子中含有 146 个终止密码子，而对应的 mRNA 仅含有 3 个（图 2a）。由于短窗口上的匹配可能是假阳性，研究人员随后沿着整个重叠群追踪这一模式，从而确认了 30 个配对中的 23 个，并在更广泛的检索中确认了数千个配对。在 380 个经确认配对的子集中，两条转录本在比对窗口内有 46.2% 的位点不同（图 2b）。在已发表的文献中，与这种局部变化密度最为接近的例子见于双鞭虫原生生物（diplonemid protists）的线粒体<sup>[[9]](#ref-9),[[10]](#ref-10)</sup>，其紧凑的编辑簇也能达到类似的密度<sup>[[11]](#ref-11)</sup>。除了共享的模式外，富终止密码子转录本似乎几乎不规定 mRNA 的具体序列。在这些转录本中，相邻核苷酸并不能指示某个嘌呤在 mRNA 中究竟是 A 还是 G，且同一位置的原始碱基至多也只是一个微弱的预测因子。因此，缺失的信息必须由编辑过程来提供。

![柱状图显示富终止密码子转录本中含有 146 个终止密码子的高柱旁是其配对 mRNA 的 3 个终止密码子；另一条形图显示 46.2% 的比对位点存在差异，并用字母标出差异类型：嘌呤代嘌呤、嘧啶代嘧啶，以及作为例外的 C 替代嘌呤。](figures/ev-pairs-chart.svg)

富含终止密码子的海水转录本在很大程度上与 mRNA 共享嘌呤/嘧啶模式，但在近一半的比对位点上存在差异。(a) 在通过该模式与 29 条 mRNA 配对的 41 个窗口中，富终止密码子转录本在 2,539 个密码子中含有 146 个终止密码子，而其配对的 mRNA 仅含 3 个。(b) 转换保留了原有的嘌呤/嘧啶模式，而嘌呤变为 C 的变化则是例外。在通过沿整个重叠群追踪模式而确认的 380 个配对中，46.2% 的比对位点碱基不同，53.8% 相同。模式仅在局部匹配的虚假配对也表现出相近程度的差异（未展示）。

> **局限性与注意事项（Limitations）**：这些配对的转录本也可能在没有编辑的情况下产生，即来自一个未被检测到的完整基因及其超突变假基因。超过 15 项预测未能得到验证，其中包括相关富终止密码子转录本之间的嘌呤/嘧啶差异会一致地重现于其对应 mRNA 中的预测。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan SRA 组装数据；Tara Oceans 宏转录组
- **输入（Inputs）**：截至 2025 年 12 月公开的 1,712 个 SRA 测序批次（runs）的 Logan 组装重叠群，包括 1,382 个 RNA 批次（其中 1,064 个来自 Tara Oceans；约 930 个文库，许多文库经历过不止一次测序）和 330 个 DNA 批次。通过检索 PRJEB6609 的五个 Tara Oceans poly(A) 文库（ERR1712078、ERR1739848、ERR1740118、ERR1712224 和 ERR1711937），发现了上述 30 条高丰度 mRNA。它们至多代表 28 个基因，且全部来自存在嘌呤变为 C 变化的谱系。
- **方法（Method）**：利用定制程序在无空位条件下延伸 24–28 个核苷酸的共享嘌呤/嘧啶种子序列，延伸遵循允许转换及嘌呤变为 C 变化的替换规则。30 个高丰度配对需跨度 ≥95 个核苷酸，嘌呤一致性 <66%，U-to-C 变化 ≥12%，且规则违例率 ≤1.1%。更广泛的检索还纳入了 80 个核苷酸的窗口以及单向替换。若该模式在后续 60 个核苷酸中持续存在，或在 ≥200 个核苷酸上接近完美匹配，则判定为确认配对；若违例率 ≥6% 则予以剔除。随机打乱的序列、反向阅读框以及截短的真实配对用作对照。谱系归属根据协同变化的 mRNA 丰度推断，而 A 或 G 的选择则基于相邻 25 个核苷酸进行建模。配对发现属于探索性分析，若干检验为事后检验，但未得到满足的预测均为预先设定的。
- **输出（Outputs）**：每个配对的比对窗口、各类替换及框内终止密码子的计数、最接近的蛋白质以及全重叠群检验的结果。

</details>

### 证据 2：对于支持度最高的配对，海水 DNA 读段携带富终止密码子序列的频率远高于 mRNA 序列，这与基因本身富含终止密码子的预期相符。

为了确定基因本身携带的是哪种序列，研究人员在 32 个海水 DNA 测序批次中检索了支持度最高的 2,869 个配对的两种形式。富终止密码子序列占 15,916 个读段对，而 mRNA 序列仅占 181 个（图 1b、3a）。由于富终止密码子序列似乎源自生活在甲藻体内的藻类谱系，第二项检验进一步探讨了宿主基因组是否可能携带每个基因哪怕一个完整拷贝。这样的拷贝理应达到与宿主推定单拷贝基因大致相同的测序深度。在唯一明确确定了宿主的谱系中，完整拷贝本应产生 77 个类 mRNA 读段对，然而检出的全部 175 个读段对均富含终止密码子（图 3b）。相同的检验也应用于十个候选宿主，只要某一配对的富终止密码子形式出现在特定样本的 DNA 中即纳入检验。在 56 个非独立的样本-宿主组合中，该检验在 46 个组合中排除了每个宿主基因组存在一个完整拷贝的可能性。总体而言，对于支持度最高的配对，任何完整基因似乎都比富终止密码子拷贝稀少得多。

![两个柱状图（第二个图位于宿主细胞内藻类示意图下方）显示：在支持度最高的配对中，海水 DNA 读段对为 15,916 个富终止密码子序列对 181 个类 mRNA 序列；在所有配对中为 21,744 对 31,905；在一个藻类谱系中为 175 对 0，而若每个宿主基因组存在一个完整基因拷贝，预期会产生 77 个类 mRNA 读段对。](figures/ev-dna-chart.svg)

对于支持度最高的配对，海水 DNA 主要富含终止密码子序列，但从总体配对来看并非如此。每个配对由一条 mRNA 和一条富含终止密码子的伴侣转录本组成。(a) 在支持度最高的配对中（具备蛋白质编码能力、沿全重叠群确认且违例率不超过 1%、双向均存在替换），富终止密码子与类 mRNA 读段对分别为 15,916 个和 181 个；而在所有配对中分别为 21,744 个和 31,905 个。支持度最高的数据集排除了 52 个支持度较弱的确认配对，后者携带了 1,937 个类 mRNA 读段对。(b) 唯一明确指派了宿主的推断藻类谱系（宿主似乎为一种甲藻）产生了 175 个富终止密码子读段对和 0 个类 mRNA 读段对。若每个宿主基因组中存在每个基因的一个完整拷贝，则会得到 77 个类 mRNA 读段对（虚线柱）。

> **局限性与注意事项（Limitations）**：目前无法完全排除完整基因的存在，因为检索可能会遗漏稀有拷贝或短外显子。当统计包含较弱配对在内的所有配对时，海水 DNA 产生的类 mRNA 读段对多于富终止密码子读段对（31,905 对 21,744）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海水宏基因组；Tara Oceans 宏转录组；Nanopore 测序批次
- **输入（Inputs）**：主计数使用了来自 Tara Oceans 及其他海水的 28 个样本、32 个测序批次中共 1,042 Gb 的 DNA 序列，其中包括 ERR868493、ERR868476、ERR868513 和 ERR868475。在读段中检索了全部 5,745 个配对的两种形式，以及 13 个候选宿主的基因（每个候选宿主由测序深度协同变化的重叠群界定）。其中十个宿主在 14 个具有对应 RNA 的样本中进行了逐样本检验。另外还单独检索了更多 DNA 测序批次、36 个 Nanopore 测序批次以及 DNA 组装数据（截至 2025 年 12 月发布的 Logan 数据，以及由定制程序从截至 2026 年 11 月发布的 SRA 批次组装的数据）。
- **方法（Method）**：若读段对在 ≥60 个核苷酸长度上以 ≥95% 的一致性比对到任一形式，且覆盖 10 个区分两种形式的位点，则定制程序将其归入该形式。模拟拷贝和 2,002 条诱饵序列用作对照。典型表达的宿主基因用于提供每个宿主基因组单拷贝的预期测序深度。在检索组装数据时，根据一项探索性规则，基于 rRNA 含量将两个在档案中标注为 DNA 的测序批次（ERR11641946 和 SRR5839131）作为 RNA 处理。对类 mRNA DNA 的预期上限以及跨所有配对进行非盲法计数的阈值均系预先设定。支持度最高配对的筛选及类 mRNA 序列的归属属于探索性分析。这 181 个类 mRNA 读段对中的大多数也同样匹配该集合之外的一条弱配对 mRNA，因此随着指派规则的不同，该计数在约 40 到 440 之间波动。
- **输出（Outputs）**：每个测序批次、配对和样本的富终止密码子读段对与类 mRNA 读段对计数，以及每个样本-宿主组合的最大完整拷贝数。

</details>

### 证据 3：原始 RNA 读段揭示了疑似编辑中间体，其中一部分匹配 mRNA，另一部分匹配富终止密码子转录本。

为了将 RNA 编辑与“完整基因和超突变假基因分别独立转录”区分开来，研究人员在原始读段中检索了部分编辑的分子。在包含存在嘌呤变为 C 变化谱系的三个 RNA 测序批次中，有 262 个分子的 5′ 部分匹配 mRNA 而 3′ 部分匹配富终止密码子转录本，而呈现相反方向的仅 4 个（图 4a）。在相同样本的 DNA 中，202 个富终止密码子分子里没有任何一个具有类 mRNA 的 5′ 部分（按同一次计数中 RNA 5.6% 的比例估算，预期约为 11 个；但按其他计数中 0.5–1% 的比例估算仅预期 1–2 个；另一次更大规模的计数在 885 个分子中也未发现任何此类分子）。文库构建过程确实可能将两种形式融合在一起，但两项观察结果不支持这种嵌合体解释。首先，两部分之间的过渡区段常常包含两种形式都无法提供的碱基。在富终止密码子转录本为 A 而 mRNA 为 C 的位点上，166 个 RNA 碱基判读中有 79 个为 G，而 DNA 在这些位点始终为 A。其次，在来自捕光基因的 86 个分子中，有 81 个分子的两部分携带着同一个基因拷贝或同一株系的序列变异，而随机融合的预期值仅为 24 个（图 4b）。在仅发生转换（transition-only）组的一个谱系中，同样出现了匹配的变异和方向偏向性。综合来看，这些分子不支持将超突变假基因作为富终止密码子转录本的来源。

![柱状图显示：262 个 RNA 分子的 5′ 部分匹配 mRNA 且 3′ 部分匹配富终止密码子转录本，而反向的仅有 4 个，DNA 的 202 个分子中为 0 个；另有 81/86 个分子携带匹配变异，而随机融合的预期值为 24 个。](figures/ev-molecules-chart.svg)

海水 RNA 读段揭示了疑似编辑中间体，其部分序列匹配 mRNA，部分匹配富含终止密码子的对应转录本，但文库嵌合体的可能性仍然存在。(a) 在三个测序批次中，262 个 RNA 具有类 mRNA 的 5′ 部分和富终止密码子的 3′ 部分，而仅 4 个呈相反排列。在来自相同样本的对照 DNA 中，202 个富终止密码子分子中没有一个带有类 mRNA 的 5′ 部分，而按同一次计数中的 RNA 比例估算预期约为 11 个（按其他计数比例估算为 1–2 个）。(b) 在来自捕光基因的 86 个疑似中间体中，81 个分子的两部分均携带同一个基因拷贝或株系的变异，而按文库构建期间转录本随机融合估算的预期值为 24 个。

> **局限性与注意事项（Limitations）**：这些疑似中间体仍可能是嵌合体，因为文库构建可以将不同转录本融合在一起。向类 mRNA 5′ 部分的偏向性在四个测序批次中反复出现，但在其他几个批次中弱于预期，且在一项独立计数中并未出现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara Oceans 宏转录组；海水宏基因组
- **输入（Inputs）**：来自包含存在嘌呤变为 C 变化谱系的三个 Tara Oceans 测序批次（ERR1739848、ERR1712224 和 ERR1712078）的原始 RNA 读段，以及相同样本的 DNA 读段。包含仅转换谱系的测序批次进行了单独分析。
- **方法（Method）**：定制程序将读段分配给任一形式，并确定类 mRNA 部分与富终止密码子部分之间的边界，同时忽略株系间存在差异的位点。利用嘌呤/嘧啶变异来标记基因拷贝，并检验其跨越边界的一致性是否高于嵌合体的预期水平。在捕光基因变异的探索性计数中，共享同一文库、基因和边界的分子仅计数一次。方向偏向性的阈值系预先设定。
- **输出（Outputs）**：按方向分类的分子计数、每个 A-to-C 位点读取到的碱基，以及每个分子的变异一致性。

</details>

### 证据 4：蛋白质相似性检索表明，这些 mRNA 来自类似于携带遗迹核的绿藻谱系，并编码核基因的典型产物。

由于尚未直接观察到产生这些 mRNA 的细胞，研究人员通过将 mRNA 预测的蛋白质与 978 个真核生物蛋白质组进行比较，来推断其分类学亲缘关系。在 15 个此类蛋白质中，有 10 个的最佳匹配位于 MGD 和 TGD——这是两种实验室培养的甲藻，各自体内都共生着一种带有遗迹核（核形体）的绿藻<sup>[[6]](#ref-6)</sup>（图 5a）。在来自小粒径组分的 261 个 RNA 测序批次（155 个文库，隶属于所分析的 343 个文库的 581 个测序批次）中，若干海水谱系的测序深度也与 MGD 的野生近缘种协同变化，提示这些野生近缘种正是它们的宿主。这些蛋白质的功能指明了相关基因在细胞中的可能位置。在 30 条具有富终止密码子伴侣的高丰度 mRNA 中，有 13 条匹配捕光复合物 II 的蛋白质（图 5b）。其他配对的 mRNA 匹配了 12 个负责维持或表达核基因组的蛋白质，并初步匹配到组蛋白 H3。这类蛋白质的基因通常位于细胞核中，这指向宿主细胞核或核形体。为了检验是否源自宿主，研究人员在这些 mRNA 中检索了甲藻剪接前导序列（spliced leader）——在 MGD 中，该序列似乎只标记宿主转录本而不标记核形体转录本<sup>[[12]](#ref-12)</sup>。在所检查的大约 100 个 mRNA 5′ 末端中均未发现该前导序列，这不支持普通宿主基因作为这些 mRNA 的来源。

![两个分段条形图显示：在 15 个预测蛋白质中，10 个在 MGD 和 TGD（图示为体内含有带遗迹核绿藻的甲藻）中匹配最佳；在 30 条高丰度 mRNA 中，13 条匹配捕光复合物 II（图示为通常位于细胞核中的基因产物）。](figures/ev-kinship-chart.svg)

蛋白质匹配表明，海水 mRNA 来自类似于携带遗迹核的绿藻谱系，并编码核基因的典型产物。(a) 在从 mRNA 预测并与 978 个真核生物蛋白质组比对的 15 个蛋白质中，10 个在 MGD 或 TGD（两种各自共生此类绿藻的培养甲藻）中匹配最佳，5 个在其他类群中匹配最佳。(b) 在 30 条具有富终止密码子伴侣（即很大程度上共享嘌呤/嘧啶模式但含有许多终止密码子的转录本）的高丰度 mRNA 中，13 条匹配通常由细胞核编码的捕光复合物 II 蛋白，17 条不匹配。

> **局限性与注意事项（Limitations）**：来自混合样本的序列可能属于另一个细胞器或生物体，而非核形体。负责维持或表达核基因组的 12 个蛋白质虽然总体上更接近绿藻而非甲藻，但在 15 个案例中有 9 个在另一个类群中匹配最佳。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：EukProt；真核生物蛋白质组；捕光复合物结构；北大西洋宏蛋白质组；太平洋宏蛋白质组
- **输入（Inputs）**：翻译后 mRNA 的参考序列包括 978 个真核生物蛋白质组、EukProt 序列（包括 <i>Chlamydomonas reinhardtii</i>，EP00198）、来自 MGD 和 TGD 的 287 个核形体蛋白质，以及来自已知捕光复合物的 77 条蛋白链。北大西洋肽段数据来自宏蛋白质组 PXD045395 的 14 个文件，对应的 RNA 数据来自同一航次（PRJNA903389）。太平洋肽段数据来自宏蛋白质组 PXD014230 已发表的鉴定结果。
- **方法（Method）**：通过相似性检索确定与每条翻译 mRNA 最接近的参考蛋白质，并通过与参考蛋白链比对将捕光蛋白归入相应类别。依据嘌呤/嘧啶模式将核形体蛋白质与富终止密码子转录本进行比较，并以普通编码片段作为对照。内含子被识别为富终止密码子转录本中的插入序列，并借助 mRNA 编码的蛋白质定位到基于公开读段（DRR351252、DRR190721）组装的 MGD 核形体草图基因组以及一个平藻纲（pedinophyte）基因组（GCA_958009085.1）上。利用序列基序在 5,745 个配对中识别组蛋白 H3，并在 11 个测序批次（10 个文库）中检索剪接前导序列。与相应谱系共现的阈值（80% 的测序批次）系预先设定，而针对核形体蛋白质和 H3 的检索属于探索性分析。
- **输出（Outputs）**：每条 mRNA 的最接近蛋白质、所属分类群和捕光蛋白类别，以及每个 H3 配对的全重叠群检验结果。

</details>

## 潜在后续研究方向

*如果某些浮游生物中的遗迹藻类细胞核确实会编辑许多 mRNA 中近一半的核苷酸……*

1. **蛋白质序列是否部分通过从已编辑 mRNA 复制的向导 RNA 在 DNA 之外实现遗传？** 基因中缺失的信息仍必须以某种方式遗传，尽管未必以 DNA 形式。在 <i>Trypanosoma brucei</i> 的线粒体中，指导编辑的 RNA 编码于 DNA 中<sup>[[13]](#ref-13)</sup>；但在 <i>Caenorhabditis elegans</i> 中，指导可遗传基因沉默的 RNA 则是从转录本复制而来的<sup>[[14]](#ref-14)</sup>。在遗迹核中，已编辑 mRNA 的反义拷贝可以通过嘌呤/嘧啶模式识别新的前体，其中 G·U 和 A·C 配对标记出大多数编辑位点。这一问题的答案将揭示编辑错误是否会像突变一样被传递和选择。
2. **RNA 编辑是否将捕光基因困在了遗迹核中，抑或促进了它们以反转录 mRNA 的形式逃逸？** 内共生体演变为细胞器的部分途径是让渡基因，但这只有在宿主能够读取这些基因时才有效。在两种培养的甲藻中，DNA 仍在从遗迹核向宿主转移<sup>[[12]](#ref-12)</sup>，但需要广泛编辑的捕光基因在转移过去时将充满终止密码子。相反，自然选择可能偏爱已编辑 mRNA 的可读 DNA 拷贝，这一途径颇具合理性，因为部分 <i>Symbiodinium</i> 甲藻就携带着许多从自身 mRNA 复制而来的基因<sup>[[15]](#ref-15)</sup>。这一问题的答案或许能揭示编辑究竟是在维系遗迹核的存留，还是在加速它的丧失。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Liu et al. 2016, Genome Research. “Genome-wide A-to-I RNA editing in fungi independent of ADAR enzymes.” In *Fusarium graminearum* perithecia, A-to-I editing converted in-frame UAG stops to UGG in *PUK1* and 69 pseudogene-like genes, editing being essential for *PUK1* function. [Link](https://doi.org/10.1101/gr.199877.115)
2. <a id="ref-2"></a>Richardson et al. 2014, Molecular Biology and Evolution. “Genome-Wide Transcript Profiling Reveals the Coevolution of Plastid Gene Sequences and Transcript Processing Pathways in the Fucoxanthin Dinoflagellate *Karlodinium veneficum*.” Editing affected about 4.3% of *Karlodinium veneficum* plastid transcript sites, reaching 24% in *petG*, whereas editing was not found in *Lepidodinium chlorophorum* plastid transcripts (later found at 0.3% of coding sites [4]). [Link](https://doi.org/10.1093/molbev/msu189)
3. <a id="ref-3"></a>Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” In *Symbiodinium microadriaticum*, 3,304 nuclear edited sites were found, 2,547 of them in 1.6% of genes, with 979 edits in 15 genes and about one edit per 1,000 bases. [Link](https://doi.org/10.1371/journal.pgen.1006619)
4. <a id="ref-4"></a>Matsuo et al. 2022, Frontiers in Plant Science. “Comparative Plastid Genomics of Green-Colored Dinoflagellates Unveils Parallel Genome Compaction and RNA Editing.” Plastid transcripts of three green dinoflagellates underwent multi-type base conversion editing at about 0.03–0.3% of coding sites, with A-to-G and U-to-C predominating in two strains and A-to-G alone (15 of 18 sites) in strain MGD. [Link](https://doi.org/10.3389/fpls.2022.918543)
5. <a id="ref-5"></a>Fujishiro 2024, Tsukuba Journal of Biology (in Japanese). “光合成関連遺伝子から探る緑色渦鞭毛藻 TGD株の共生藻痕跡核ゲノムの特徴.” All but one examined TGD nucleomorph gene showed RNA editing, mostly U-to-C and A-to-G, at an estimated one site per 100–1,000 coding bases. [Link](https://www.biol.tsukuba.ac.jp/tjb/Vol23No1/tjb202401/202010160.pdf)
6. <a id="ref-6"></a>Nakayama et al. 2020, Communicative & Integrative Biology. “Putative genome features of relic green alga-derived nuclei in dinoflagellates and future perspectives as model organisms.” Nucleomorphs of two green dinoflagellates showed convergent genome trends with cryptophytes and chlorarachniophytes but retained more non-housekeeping genes, indicating less advanced reduction. [Link](https://doi.org/10.1080/19420889.2020.1776568)
7. <a id="ref-7"></a>Alon et al. 2015, eLife. “The majority of transcripts in the squid nervous system are extensively recoded by A-to-I RNA editing.” A-to-I editing in the nervous system of the squid *Doryteuthis pealeii* created 57,108 recoding sites in most proteins studied, up to 247 of the 2,412 amino acids of α-spectrin. [Link](https://doi.org/10.7554/eLife.05198)
8. <a id="ref-8"></a>Zauner et al. 2004, FEBS Letters. “Substitutional editing of transcripts from genes of cyanobacterial origin in the dinoflagellate *Ceratium horridum*.” Minicircle transcripts of the dinoflagellate *Ceratium horridum* were extensively edited, mostly A to G but also by a previously unreported A-to-C transversion, which in one case removed a stop codon. [Link](https://doi.org/10.1016/j.febslet.2004.10.060)
9. <a id="ref-9"></a>Kaur et al. 2020, Nucleic Acids Research. “Gene fragmentation and RNA editing without borders: eccentric mitochondrial genomes of diplonemids.” Across six diplonemids, genes were fragmented into modules, and *Namystynia* showed over 1,000 substitution sites and 12% editing density in coding regions. [Link](https://doi.org/10.1093/nar/gkz1215)
10. <a id="ref-10"></a>Valach et al. 2017, Scientific Reports. “Keeping it complicated: Mitochondrial genome plasticity across diplonemids.” Across four *Diplonema*/*Rhynchopus* species, 78–114 A-to-I and C-to-U editing sites lay in compact clusters whose positions were mostly conserved (five of seven in *D. papillatum*) though individual sites varied. [Link](https://doi.org/10.1038/s41598-017-14286-z)
11. <a id="ref-11"></a>Moreira et al. 2016, Nucleic Acids Research. “Novel modes of RNA editing in mitochondria.” In *Diplonema papillatum* mitochondria, about 220 uridine insertions and 114 C-to-U and A-to-I substitutions occurred, the substitutions amassed into unusually compact clusters. [Link](https://doi.org/10.1093/nar/gkw188)
12. <a id="ref-12"></a>Sarai et al. 2020, Proceedings of the National Academy of Sciences. “Dinoflagellates with relic endosymbiont nuclei as models for elucidating organellogenesis.” Green dinoflagellate MGD apparently carried at least two copies each of *psbO* and *rbcS*: high-GC nucleus-encoded copies with spliced-leader transcripts and low-GC nucleomorph-encoded copies without them. [Link](https://doi.org/10.1073/pnas.1911884117)
13. <a id="ref-13"></a>Cooper et al. 2019, Nucleic Acids Research. “Assembly and annotation of the mitochondrial minicircle genome of a differentiation-competent strain of Trypanosoma brucei.” Mitochondrial DNA minicircles of *Trypanosoma brucei* carried about 930 predicted canonical guide RNA genes, which covered nearly all known editing events. [Link](https://doi.org/10.1093/nar/gkz928)
14. <a id="ref-14"></a>Ouyang et al. 2022, Nature Cell Biology. “The conserved helicase ZNFX-1 memorializes silenced RNAs in perinuclear condensates.” In the *Caenorhabditis elegans* germline, transcripts targeted by small RNAs served as templates for more small RNAs, propagating silencing into the next generation. [Link](https://doi.org/10.1038/s41556-022-00940-w)
15. <a id="ref-15"></a>Song et al. 2017, Genome Biology and Evolution. “Comparative Genomics Reveals Two Major Bouts of Gene Retroposition Coinciding with Crucial Periods of Symbiodinium Evolution.” Retrogenes, copied from the cells’ own nuclear mRNAs, made up about 23% of all genes in the dinoflagellates *Symbiodinium kawagutii* and *S. minutum*. [Link](https://doi.org/10.1093/gbe/evx144)

## 公开数据来源与 Accession

### Tara Oceans 宏转录组

来自 Tara Oceans 站位按粒径分级海水的 poly(A) RNA 测序批次

**公开 Accession（共 12 条）**：[`PRJEB6609`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB6609) · [`ERR1712078`](https://www.ebi.ac.uk/ena/browser/view/ERR1712078) · [`ERR1739848`](https://www.ebi.ac.uk/ena/browser/view/ERR1739848) · [`ERR1740118`](https://www.ebi.ac.uk/ena/browser/view/ERR1740118) · [`ERR1712224`](https://www.ebi.ac.uk/ena/browser/view/ERR1712224) · [`ERR1711937`](https://www.ebi.ac.uk/ena/browser/view/ERR1711937) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PRJEB6609`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB6609) · [`ERR1712078`](https://www.ebi.ac.uk/ena/browser/view/ERR1712078) · [`ERR1739848`](https://www.ebi.ac.uk/ena/browser/view/ERR1739848) · [`ERR1740118`](https://www.ebi.ac.uk/ena/browser/view/ERR1740118) · [`ERR1712224`](https://www.ebi.ac.uk/ena/browser/view/ERR1712224) · [`ERR1711937`](https://www.ebi.ac.uk/ena/browser/view/ERR1711937) · [`ERR1719161`](https://www.ebi.ac.uk/ena/browser/view/ERR1719161) · [`ERR1711985`](https://www.ebi.ac.uk/ena/browser/view/ERR1711985) · [`ERR1712118`](https://www.ebi.ac.uk/ena/browser/view/ERR1712118) · [`ERR1712193`](https://www.ebi.ac.uk/ena/browser/view/ERR1712193) · [`ERR1719158`](https://www.ebi.ac.uk/ena/browser/view/ERR1719158) · [`ERR1719359`](https://www.ebi.ac.uk/ena/browser/view/ERR1719359)

</details>

### 海水宏基因组

海水样本的全 DNA 测序批次，主要为 Tara Oceans 的 0.8–5 µm 粒径组分

**公开 Accession（共 33 条）**：[`PRJEB4352`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB4352) · [`ERR868493`](https://www.ebi.ac.uk/ena/browser/view/ERR868493) · [`ERR1726584`](https://www.ebi.ac.uk/ena/browser/view/ERR1726584) · [`ERR1726771`](https://www.ebi.ac.uk/ena/browser/view/ERR1726771) · [`ERR868364`](https://www.ebi.ac.uk/ena/browser/view/ERR868364) · [`ERR868438`](https://www.ebi.ac.uk/ena/browser/view/ERR868438) …

<details>
<summary>展开全部 33 条公开数据 Accession</summary>

[`PRJEB4352`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB4352) · [`ERR868493`](https://www.ebi.ac.uk/ena/browser/view/ERR868493) · [`ERR1726584`](https://www.ebi.ac.uk/ena/browser/view/ERR1726584) · [`ERR1726771`](https://www.ebi.ac.uk/ena/browser/view/ERR1726771) · [`ERR868364`](https://www.ebi.ac.uk/ena/browser/view/ERR868364) · [`ERR868438`](https://www.ebi.ac.uk/ena/browser/view/ERR868438) · [`ERR868442`](https://www.ebi.ac.uk/ena/browser/view/ERR868442) · [`ERR868476`](https://www.ebi.ac.uk/ena/browser/view/ERR868476) · [`ERR868513`](https://www.ebi.ac.uk/ena/browser/view/ERR868513) · [`ERR868475`](https://www.ebi.ac.uk/ena/browser/view/ERR868475) · [`ERR868489`](https://www.ebi.ac.uk/ena/browser/view/ERR868489) · [`ERR1726609`](https://www.ebi.ac.uk/ena/browser/view/ERR1726609) · [`ERR1726527`](https://www.ebi.ac.uk/ena/browser/view/ERR1726527) · [`ERR1726760`](https://www.ebi.ac.uk/ena/browser/view/ERR1726760) · [`ERR868492`](https://www.ebi.ac.uk/ena/browser/view/ERR868492) · [`ERR868505`](https://www.ebi.ac.uk/ena/browser/view/ERR868505) · [`ERR1726884`](https://www.ebi.ac.uk/ena/browser/view/ERR1726884) · [`ERR868422`](https://www.ebi.ac.uk/ena/browser/view/ERR868422) · [`ERR868441`](https://www.ebi.ac.uk/ena/browser/view/ERR868441) · [`ERR868477`](https://www.ebi.ac.uk/ena/browser/view/ERR868477) · [`ERR4691821`](https://www.ebi.ac.uk/ena/browser/view/ERR4691821) · [`ERR11733636`](https://www.ebi.ac.uk/ena/browser/view/ERR11733636) · [`ERR11733641`](https://www.ebi.ac.uk/ena/browser/view/ERR11733641) · [`ERR868502`](https://www.ebi.ac.uk/ena/browser/view/ERR868502) · [`ERR868347`](https://www.ebi.ac.uk/ena/browser/view/ERR868347) · [`ERR868371`](https://www.ebi.ac.uk/ena/browser/view/ERR868371) · [`ERR599210`](https://www.ebi.ac.uk/ena/browser/view/ERR599210) · [`ERR1740328`](https://www.ebi.ac.uk/ena/browser/view/ERR1740328) · [`ERR12071039`](https://www.ebi.ac.uk/ena/browser/view/ERR12071039) · [`ERR12071040`](https://www.ebi.ac.uk/ena/browser/view/ERR12071040) · [`ERR12071049`](https://www.ebi.ac.uk/ena/browser/view/ERR12071049) · [`ERR11733623`](https://www.ebi.ac.uk/ena/browser/view/ERR11733623) · [`ERR11733634`](https://www.ebi.ac.uk/ena/browser/view/ERR11733634)

</details>

### Logan SRA 组装数据

由公开 SRA 测序批次组装的重叠群，数据发布截至 2025 年 12 月

### EukProt

真核生物参考蛋白质组，包括 <i>Chlamydomonas reinhardtii</i> (EP00198)

### 北大西洋宏蛋白质组

北大西洋浮游生物蛋白质的质谱数据，并附有同一航次的 RNA 测序数据

**公开 Accession**：[`PXD045395`](https://www.ebi.ac.uk/pride/archive/projects/PXD045395) · [`PRJNA903389`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA903389)

## 相关猜想推荐

- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#148 — 在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑](../../03-splicing/c148/README.zh.md)** ([English](../../03-splicing/c148/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#250 — 簇虫目放射虫可能利用阅读框靶向遗传的提前终止密码子以进行 RNA 编辑](../../03-splicing/c250/README.zh.md)** ([English](../../03-splicing/c250/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#24 — 一种海洋动基体目原生生物可能主要以重叠的向导 RNA 为模板而非基因来构建部分线粒体 mRNA](../../04-central-dogma/c024/README.zh.md)** ([English](../../04-central-dogma/c024/README.md)) · *第 IV 章：中心法则的延伸与例外*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.1 KB | `62b74626e46406df…` |
| [`figures/ev-dna-chart.svg`](./figures/ev-dna-chart.svg) | 证据/实验配图 | 23.4 KB | `ca9d68b6abec43cc…` |
| [`figures/ev-kinship-chart.svg`](./figures/ev-kinship-chart.svg) | 证据/实验配图 | 25.5 KB | `da33ab18a2e942a1…` |
| [`figures/ev-molecules-chart.svg`](./figures/ev-molecules-chart.svg) | 证据/实验配图 | 19.2 KB | `42ddde6709505326…` |
| [`figures/ev-pairs-chart.svg`](./figures/ev-pairs-chart.svg) | 证据/实验配图 | 19.0 KB | `a7277ae6252f3c4b…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.6 KB | `40aea881d5cd8847…` |

</details>

## 学术引用格式

Claude (2026). *RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/40

```bibtex
@misc{cc_40_2026,
  author = {Claude},
  title = {{RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/40}
}
```
