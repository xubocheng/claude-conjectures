[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/152)

# 猜想 #152：人类基因组热点区域中的新发 3–4 bp 重复突变可能主要源自母系，这与多数生殖系突变相反

<sub>英文原题：De novo 3–4-bp duplications in human genomic hotspots may be predominantly maternal, unlike most germline mutations</sub>

> **短重复热点区域** — 人类多数新发突变源自父系，然而在热点区域内的 78 个新发 3–4 bp 重复突变中，有 41 个可溯源至母亲，而溯源至父亲的至多仅有 4 个。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#152`（`c152`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | 染色体生物学 |
| **数据模态** | 人类遗传学, 人类生物学, 基因与 RNA, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 4 个数据来源（3 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mutation · Germline · Mammals · Germline mutation · de novo mutation · parent of origin · indel hot spots · Humans (Icelandic parent–child trios)</sub>

## 成立意义

人类绝大多数新发突变源自父系。在冰岛人群中，基因组大部分区域内数个碱基对的重复突变同样遵循这一规律。若该猜想成立，此类重复突变在小型热点区域中的发生频率会高出许多，且在可溯源至亲本的情况下主要呈母系来源。由于部分热点位于卵母细胞表达基因彼此相向转录的区域，卵母细胞或早期胚胎中的转录活动可能在此处诱发重复突变。由此，基因的排布方式及其转录活性便可能影响部分突变的产生位置。

## 摘要

短片段插入和缺失常呈簇状分布，以往研究将其归因于聚合酶滑移 <sup>[[1]](#ref-1)</sup> 或拓扑异构酶活性 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，而部分母系来源的点突变则与卵母细胞转录有关 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。人群数据库 gnomAD 中的基因组数据现已显示，罕见的 3–4 bp 重复突变聚集分布于数千个小型热点区域，且这些热点在卵母细胞表达基因的会聚区域中显著富集。在对冰岛家系数据 <sup>[[6]](#ref-6)</sup> 的重新分析中，即使排除 gnomAD 已收录的位点，新发 3–4 bp 重复在这些热点区域中的发生率仍较侧翼序列高出约 17 倍（Fig. 1a, b）。若将这些位点纳入统计，热点区域中共包含 78 个此类重复突变。其中，41 个可溯源至母亲，至多 4 个可溯源至父亲；相比之下，基因组其他区域内可溯源的重复突变则主要源自父系（Fig. 1c）。因此，在冰岛儿童中，这些热点区域可能易于发生可溯源时主要呈母系来源的新发 3–4 bp 重复突变，这或许体现了卵母细胞或早期胚胎中转录活动留下的印记。

## 概览主图

![图示显示新发重复突变主要零散分布于父系 DNA 上，但在热点区域内则大量堆积于母系 DNA 上，这可能由卵母细胞或早期胚胎中的转录所致；柱状图显示热点区域内的重复突变富集约 17 倍，且可溯源重复突变的父系占比在热点外为 70%，而在热点内至多为 9%。](figure.svg)

在冰岛儿童中，新发 3–4 bp 重复突变可能富集于热点区域——即人群数据库 gnomAD 中罕见重复突变聚集分布的区段。(a) 三角形示意汇总自多名儿童的重复突变（在热点区域中密集且主要为母系来源，在基因组大部分区域中稀疏且主要为父系来源），数字代表碱基。部分热点位于卵母细胞表达基因的会聚处，因此卵母细胞或早期胚胎中的转录被推测为潜在成因（虚线表示）。(b) 柱状图比较了经序列上下文校正并排除 gnomAD 收录位点后，热点区域与距其 20–100 kb 侧翼序列的新发突变率（灰线表示无富集）。重复突变富集约 17 倍（误差线表示 95% 置信区间 11–25），而作为对照的点突变仅富集 1.12 倍。(c) 柱状图展示了可溯源至亲本的新发重复突变（包括 gnomAD 已收录位点）中父母双方的占比。在作为对照的热点外可溯源重复突变中，244 个源自父系，107 个源自母系。在热点内的 78 个重复突变中，至多 4 个溯源至父亲，41 个溯源至母亲，其余未完成亲本溯源。

## 计算证据

### 证据 1：gnomAD 人群基因组显示罕见 3–4 bp 重复突变聚集于小型热点区域，其中部分位于卵母细胞表达基因的会聚处。

研究在未使用家系数据的情况下，对 gnomAD 基因组中复制相邻 3 或 4 bp 序列的罕见插入突变进行了定位分析。这些重复突变聚集分布于 2,785 个热点区域（中位长度为 1.9 kb），而在局部随机重排重复位点时，随机情况下至多仅产生 5 个热点。随后，研究利用专门留出的变异集合——即仅由东亚和南亚祖源群体携带的变异——对该热点图谱进行了检验。在这些留出变异中，热点区域内的重复突变较侧翼序列富集了 23.8 倍（95% CI 23.1–24.5），而单核苷酸变异（SNV）仅为 1.03 倍（Fig. 2a）。来自一个日本队列的初步统计也显示了相似结果：gnomAD 未收录的罕见重复突变在热点区域中富集了 22.8 倍。关于部分重复突变如何产生的一条线索来自 3′ 端彼此相对的会聚基因对。在 2,709 对此类基因中，有 20.6% 位于热点区域，而将图谱平移作为对照时该比例仅为 0.85%（Fig. 2b）。当两个基因在卵母细胞表达量中均位于前三分之一时，位于热点的基因对比例达 47%；而当两者均位于后三分之一时，该比例仅为 0.7%（Fig. 2b）。因此，卵母细胞中的转录活动可能产生了一部分此类重复突变，尤其是在会聚基因的 3′ 端处。

![两组柱状图（各自上方均附有小型热点示意图）显示：留出的 3–4 bp 重复突变在热点区域内较侧翼序列富集 23.8 倍，而单核苷酸变异仅为 1.03 倍；2,709 对会聚基因中有 20.6% 位于热点处，平移对照图谱仅为 0.85%；且当两个基因分别处于卵母细胞表达量前三分之一与后三分之一时，该比例分别为 47% 与 0.7%。](figures/ev-map-chart.svg)

gnomAD 中的罕见 3–4 bp 重复突变聚集于热点区域，其中部分热点位于卵母细胞表达基因的会聚处。(a) 在未参与热点图谱构建的留出变异中，热点内的重复突变较距其 20–100 kb 的侧翼序列富集 23.8 倍（95% CI 23.1–24.5），而作为对照的单核苷酸变异仅为 1.03 倍。(b) 在 3′ 端彼此相对的会聚基因对中，20.6% 位于热点处，而平移 1 Mb 的对照热点仅为 0.85%。当两个基因在卵母细胞表达量中均排名前三分之一时，该比例为 47%；均排名后三分之一时为 0.7%，不过基因长度对该重叠的预测能力与之相当。

> **局限性与注意事项（Limitations）**：该现象与卵母细胞转录之间的关联尚不确定，因为基因长度对热点重叠的预测效果与之相近。X 染色体变异未表现出母系来源所预期的分布模式，尽管该检验的统计功效不足，尚无法得出决定性结论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：gnomAD v4.1.1 基因组；人类参考基因组
- **输入（Inputs）**：基于 hg38（GCA_000001405.15）的 gnomAD v4.1.1 基因组数据提供了 713,011 个罕见 3–4 bp 重复常染色体位点（等位基因计数为 1–5），其中 605,354 个用于绘制图谱，107,657 个作为留出测试集。对照组使用了 56,121,970 个留出的 SNV 位点。其他输入包括日本 ToMMo 队列奇数号染色体上的罕见变异、86 套长读长（HiFi）单倍型组装序列、2,709 对会聚基因以及两套卵母细胞 RNA 数据集。
- **方法（Method）**：使用自定义程序在 1 Mb 区间内对这些位点在可发生相同重复的位置之间进行 20 次随机重排。将在随机重排下包含至少 5 个位点且泊松检验 <i>P</i> ≤ 10⁻⁶ 的 1 kb 窗口保留为热点，并将重叠窗口合并（总计 6.65 Mb）。将热点与 3′ 端的重叠比例和向两侧平移 1 Mb 的对照图谱进行比较。对于长读长组装序列中的重复，仅当其在组装序列中仅出现一次且在 gnomAD 中频率低于 0.1% 或未被收录时才予计数。随机重排与留出检验是在已知 gnomAD 存在聚集现象的前提下预先设定的，而对会聚基因对的检验并非盲法分析。
- **输出（Outputs）**：分析得出了热点的数量与长度、每次随机重排产生的热点数、带 95% 置信区间的发生率比值，以及热点与 3′ 端和会聚基因对的重叠情况。

</details>

### 证据 2：冰岛家系数据显示，gnomAD 未收录的新发 3–4 bp 重复突变在这些相同热点区域中富集约 17 倍。

研究重新分析了来自 9,651 名冰岛儿童的新发突变检出数据 <sup>[[6]](#ref-6)</sup>，以检验新近产生的重复突变是否同样富集于这些热点区域。这些检出结果共包含 818 个 3–4 bp 重复位点，其中 78 个位于热点区域内。然而，将全部 78 个位点纳入统计会在一定程度上造成循环论证，因为其中 40 个位点已收录于此前用于绘制热点图谱的 gnomAD 数据库中。因此，研究仅在 gnomAD 未收录的重复突变中测定了富集程度。经序列上下文校正后，此类重复突变在热点区域中的发生率约为侧翼序列的 17 倍（95% CI 11–25），而单核苷酸变异（SNV）仅富集 1.12 倍（Fig. 3）。屏蔽重复序列后，重复突变的富集倍数几乎保持不变，约为 16 倍（Fig. 3）。由此可见，基于人群罕见变异绘制出的区域在这些儿童中同样可能是新发重复突变的热点。

![流程图将 9,651 名冰岛儿童中的 818 个新发重复突变逐步筛选为热点内的 78 个及 gnomAD 未收录的 38 个；成对柱状图显示热点区域中重复突变的发生率约为侧翼序列的 17 倍，屏蔽重复序列后约为 16 倍，而作为对照的单核苷酸变异仅为 1.12 倍。](figures/ev-pileup-chart.svg)

冰岛儿童中的新发 3–4 bp 重复突变富集于热点区域，即人群数据库 gnomAD 中罕见重复突变聚集分布的区段。左侧显示，为避免循环论证而排除 gnomAD 已收录位点后，78 个热点重复突变中尚余 38 个。右侧柱状图展示了 gnomAD 未收录位点经序列上下文校正后相对于侧翼序列（距热点 20–100 kb 的序列，设定为 1）的突变率。重复突变富集约 17 倍（95% 置信区间 11–25），屏蔽重复序列后富集约 16 倍，而作为对照的单核苷酸变异仅富集 1.12 倍。

> **局限性与注意事项（Limitations）**：由于未核查原始测序读段，部分新发突变检出结果可能存在测序错误。在能够控制短读长测序误差的长读长组装序列中，可比的罕见重复突变在热点区域内仅富集 4.5 倍，而非 17 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：冰岛新发突变；gnomAD v4.1.1 基因组；人类参考基因组
- **输入（Inputs）**：冰岛新发表格 <sup>[[6]](#ref-6)</sup>（Zenodo 14025565, v1.0.0）提供了 677,239 个常染色体检出突变，其中包括可检出序列区域内的 818 个 3–4 bp 重复位点和 605,012 个 SNV 位点。这些检出结果与基于 hg38（GCA_000001405.15）的 gnomAD v4.1.1 基因组进行了比对。依据序列上下文预测，热点区域内应有 1,787 个罕见重复突变，侧翼序列中应有 83,536 个。
- **方法（Method）**：使用自定义程序识别复制相邻且此前未重复序列的 3–4 bp 插入突变，并对每个位点仅计数一次。将热点和侧翼序列中的实际计数分别除以根据每种序列上下文的全基因组 gnomAD 突变率所得到的预测数量。自定义重复序列屏蔽覆盖了 35.5% 的碱基。对 3–4 bp 重复突变和 SNV 的检验是在预先对包含这 78 个位点中绝大多数的数据进行初步审视之后才设定的；对其他插入缺失（indel）的分析则属于探索性分析。
- **输出（Outputs）**：获得了每类突变在包含和排除 gnomAD 已收录位点及重复序列情况下，热点与侧翼序列发生率比值及其 95% 置信区间。

</details>

### 证据 3：来自这些冰岛家系的亲本来源判定结果显示，在可溯源的 3–4 bp 重复突变（包括 gnomAD 已收录位点）中，热点区域内主要为母系来源，而其他区域则主要为父系来源。

研究按亲本来源对冰岛新发重复突变 <sup>[[6]](#ref-6)</sup> 进行了重新分析，家系测序可对其中部分突变完成亲本溯源 <sup>[[7]](#ref-7)</sup>。在热点区域之外，351 个可溯源重复突变中有 244 个（70%）位于父源染色体上，这与生殖系新发突变的一般规律一致 <sup>[[8]](#ref-8)</sup>。相比之下，在热点区域内部，78 个重复突变中有 41 个可溯源至母亲，而溯源至父亲的至多仅有 4 个（热点内与热点外比较，<i>P</i> ≤ 2.04 × 10⁻¹⁵；Fig. 4）。尽管其余 33–36 个突变未能溯源，但在突变溯源最为完整的儿童亚组中，母系占优的趋势依然存在（17 个母系重复突变，相比之下父系至多 4 个；Fig. 4）。已知偏离常见父系偏向的一个例外是 RNA 基因 <i>RNU4-2</i>：患者中可溯源的该基因新发变异几乎全部源自母系 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>，这可能与选择作用或基因组印记有关 <sup>[[9]](#ref-9)</sup>。在冰岛家系中，可溯源的热点重复突变构成了另一个例外。

![热点外可溯源重复突变的柱条偏向父系一侧（351 个中占 244 个），而热点内的柱条均偏向母系一侧：全部儿童中为 41 个母系来源，溯源最完整的儿童中为 17 个母系来源，两者对应的父系来源均至多为 4 个。](figures/ev-parents-chart.svg)

在冰岛儿童中，可溯源至亲本的新发 3–4 bp 重复突变在热点区域（即 gnomAD 数据库中罕见重复突变聚集处）内主要源自母系，而在其他区域则主要源自父系。柱状图展示了可溯源重复突变（包括 gnomAD 已收录位点）中父母双方的占比。在热点外（顶部，对照）重复突变有 70% 为父系来源（244/351），而在热点内（中部）父系来源至多占 9%（4/45），<i>P</i> 值表示这两组之间的比较结果（Fisher 精确检验）。在超过 80% 突变均已完成溯源的儿童中（底部），热点内重复突变的父系来源至多占 19%（4/21）。

> **局限性与注意事项（Limitations）**：这种母系偏向可能反映了影响多种插入缺失类型的区域性效应 <sup>[[6]](#ref-6)</sup>。该偏向尚未得到独立重复验证，且仅基于约 45 个溯源结果未经核实的重复突变，而未溯源的突变仍有可能主要为父系来源。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：冰岛新发突变
- **输入（Inputs）**：冰岛新发表格 <sup>[[6]](#ref-6)</sup>（Zenodo 14025565, v1.0.0）中的亲本来源判定结果涵盖了热点内的 78 个重复位点（来自至少 74 名儿童）和热点外的 740 个重复位点，以及 SNV 和 3–4 bp 缺失突变。溯源最完整的儿童是指在 9,651 名儿童中有超过 80% 突变完成亲本溯源的 2,037 名儿童，这一指标可作为三代家系的替代特征。
- **方法（Method）**：使用自定义程序对已发表的亲本来源判定结果直接计数，未重新进行定相（rephasing）。采用 Fisher 精确检验将热点内的重复突变分别与其他区域的重复突变以及全基因组 SNV 进行比较。对重复突变的检验是在先期审视数据之后预先设定的，而按 gnomAD 收录状态统计缺失突变、热点 SNV 以及母系位点则属于探索性分析。
- **输出（Outputs）**：获得了全部儿童及溯源最完整儿童中各类突变的母系计数、父系计数、未溯源计数、父系占比以及 <i>P</i> 值。

</details>

### 证据 4：韩国家系数据缺乏高置信度插入缺失检出结果，因此少数中等置信度新发重复突变在热点区域内的聚集尚不足以构成独立重复验证。

为检验这种新发突变富集现象是否不仅限于冰岛人群，研究采用相同的 gnomAD 热点图谱重新分析了韩国孤独症家系儿童的突变检出数据 <sup>[[11]](#ref-11)</sup>。然而，全部 56,837 个高置信度检出变异均为单核苷酸变异（SNV），因此必须纳入中等置信度检出结果才能对 3–4 bp 重复突变进行计数。该分析共发现 81 个重复位点，其中 9 个位于热点区域，10 个位于侧翼序列。由于侧翼序列的长度远大于热点区域，上述计数对应的富集倍数为 42.1 倍（95% CI 15.1–115）。排除 gnomAD 已收录位点后，热点区域余下 6 个重复突变，侧翼序列余下 8 个，对应 35.1 倍富集（95% CI 10–115）。相比之下，高置信度 SNV 在热点区域与侧翼序列中的发生率相近（发生率比值为 1.06）。

> **局限性与注意事项（Limitations）**：韩国队列中的富集现象尚未得到证实，因为它完全依赖于少数中等置信度的检出结果。此外，该数据集缺乏亲本来源信息，因此无法检验在冰岛可溯源重复突变中观察到的母系偏向。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：韩国新发表格；gnomAD v4.1.1 基因组
- **输入（Inputs）**：韩国孤独症家系新发表格 <sup>[[11]](#ref-11)</sup>（PMC11429951，Additional file 3，sheet 2A）提供了来自 919 名儿童的 62,303 个检出突变，其中包括 5,379 个插入缺失（indel）。将这些位点与 2,785 个 gnomAD 热点及其侧翼序列进行了比对。
- **方法（Method）**：自定义程序沿用了与冰岛数据分析相同的重复突变定义及序列上下文校正方法，并以 SNV 作为对照。针对高置信度检出结果的检验为预先设定，而纳入中等置信度检出结果的计数属于计划外分析。
- **输出（Outputs）**：获得了高置信度检出及全部检出结果中，在包含与排除 gnomAD 已收录位点条件下各类突变的位点计数及带 95% 置信区间的发生率比值。

</details>

## 潜在后续研究方向

*如果冰岛家系基因组中的热点区域确实会积累主要可溯源至母系的新发 3–4 bp 重复突变……*

1. **这些热点是否标记了卵母细胞转录导致黏连蛋白（cohesin）及拓扑异构酶 II 堆积的位点？** 将卵细胞染色体维系长达数十年的分子机器，也可能使其暴露于突变风险之中。在缺乏正常锚定与释放该复合体所需蛋白的小鼠成纤维细胞中，这一核心机器的体细胞形式——黏连蛋白（cohesin）——会聚集在活跃基因彼此会聚的区域 <sup>[[12]](#ref-12)</sup>。在人类细胞中，协助定位拓扑异构酶 II 的是黏连蛋白而非转录过程本身 <sup>[[13]](#ref-13)</sup>；而在酵母中，当这种切割 DNA 的酶被捕获阻滞时，便会引发 1–4 bp 重复突变 <sup>[[14]](#ref-14)</sup>。如果长寿命的卵母细胞黏连蛋白同样聚集在会聚基因之间，便可解释此处的突变热点与母系偏向，并使可遗传突变成为绘制人类卵细胞黏连蛋白分布的天然标记。
2. **这些热点是否是反复发生断裂并同样产生母系来源大型重排的位点？** 微小的重复突变或许指示着更具破坏性突变的起始位置。在细胞与小鼠研究中，药物诱导的拓扑异构酶 II 断裂可以无差错地重新连接 <sup>[[15]](#ref-15)</sup>，因此若该酶是导致重复突变的诱因，大量断裂事件可能并未被观测到。但其中少数断裂可能与错误的伴侣末端连接；在人类肿瘤中，突变的拓扑异构酶 II 与基因组重排相关 <sup>[[16]](#ref-16)</sup>。若在热点处发现以之为断点的新发母系缺失与倒位，则可能揭示出卵细胞或早期胚胎中的一类脆性位点。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Montgomery et al. 2013, Genome Research. “The origin, evolution, and functional impact of short insertion–deletion variants identified in 179 human genomes.” Among 1.6 million human indels from 179 genomes, 43–48% fell in 4.03% of the genome, largely explained by polymerase slippage. [Link](https://doi.org/10.1101/gr.148718.112)
2. <a id="ref-2"></a>Reijns et al. 2022, Nature. “Signatures of TOP1 transcription-associated mutagenesis in cancer and germline.” Deletions of 2–5 bp made up 33% of human de novo indels, were enriched at TOP1-associated TNT motifs, and tracked germ-cell transcription, implicating TOP1 mutagenesis. [Link](https://doi.org/10.1038/s41586-022-04403-y)
3. <a id="ref-3"></a>Nitiss et al. 2024, International Journal of Molecular Sciences. “Genome Instability Induced by Topoisomerase Misfunction.” Reviewed topoisomerase-induced genome instability, reporting that Top2-targeting drugs such as etoposide and hyper-cleavage Top2 mutants generated 2–4-nucleotide de novo duplications via NHEJ in yeast. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11477040/)
4. <a id="ref-4"></a>Seplyarskiy et al. 2021, Science. “Population sequencing data reveal a compendium of mutational processes in the human germ line.” Decomposing human germline mutation variation in TOPMed data identified nine processes, including an oocyte-specific mutagenic process that appeared transcriptionally asymmetric. [Link](https://doi.org/10.1126/science.aba7408)
5. <a id="ref-5"></a>Wyman et al. 2026, Genetics. “Sex differences in transcription-associated mutagenesis in the human germline.” In protein-coding genes, maternal single-nucleotide de novo mutation rates rose with expression in the fetal female germline, adult oocytes and adult ovary; paternal rates showed no link to fetal germline or whole-testis expression, with opposite links at single stages of spermatogenesis. [Link](https://doi.org/10.1093/genetics/iyag144)
6. <a id="ref-6"></a>Palsson et al. 2025, Nature. “Complete human recombination maps.” Family whole-genome data yielded sex-specific crossover and non-crossover maps; recombination explained 1.8% of paternal and 11.3% of maternal de novo mutations. [Link](https://doi.org/10.1038/s41586-024-08450-5)
7. <a id="ref-7"></a>Jónsson et al. 2017, Nature. “Parental influence on human germline de novo mutations in 1,548 trios from Iceland.” Identified 108,778 germline de novo mutations in 1,548 Icelandic trios and assigned parent of origin to 42,961, examining parental influence on mutation. [Link](https://doi.org/10.1038/nature24018)
8. <a id="ref-8"></a>Porubsky et al. 2025, Nature. “Human de novo mutation rates from a four-generation pedigree reference.” In a four-generation human pedigree, 81.4% of germline small de novo mutations and 75% of de novo tandem-repeat alleles were paternal, whereas postzygotic mutations showed no paternal bias. [Link](https://doi.org/10.1038/s41586-025-08922-2)
9. <a id="ref-9"></a>Chen et al. 2024, Nature. “De novo variants in the RNU4-2 snRNA cause a frequent neurodevelopmental syndrome.” Patients’ de novo *RNU4-2* variants, mostly one recurrent 1-bp insertion, were maternal in all 54 traced cases, with selection or imprinting suggested as explanations. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11338827/)
10. <a id="ref-10"></a>Nava et al. 2025, Nature Genetics. “Dominant variants in major spliceosome U4 and U5 small nuclear RNA genes cause neurodevelopmental disorders through splicing disruption.” Screening 50 snRNA genes in 23,649 individuals with rare disorders, plus cases from international collaborations, found 145 new *RNU4-2* probands, with pathogenic variants typically arising de novo on the maternal allele. [Link](https://doi.org/10.1038/s41588-025-02184-4)
11. <a id="ref-11"></a>Kim et al. 2024, Genome Medicine. “Whole genome sequencing analysis identifies sex differences of familial pattern contributing to phenotypic diversity in autism.” Whole-genome sequencing of 673 Korean autism families (2255 individuals, 696 autistic children) identified 47,269 de novo variants in cases, with nonsignificant female enrichment of de novo truncating variants. [Link](https://doi.org/10.1186/s13073-024-01385-6)
12. <a id="ref-12"></a>Busslinger et al. 2017, Nature. “Cohesin is positioned in mammalian genomes by transcription, CTCF and Wapl.” In mouse fibroblasts lacking both CTCF and the release factor Wapl, cohesin accumulated at the 3′ ends of active genes, particularly convergent ones, indicating relocation by transcription. [Link](https://doi.org/10.1038/nature22063)
13. <a id="ref-13"></a>Canela et al. 2019, Molecular Cell. “Topoisomerase II-Induced Chromosome Breakage and Translocation Is Determined by Chromosome Architecture and Transcriptional Activity.” Chromatin localization and drug-induced trapping of topoisomerase II required DNA-bound cohesin but not transcription, whereas conversion to irreversible breaks was twice as fast at transcribed loci. [Link](https://doi.org/10.1016/j.molcel.2019.04.030)
14. <a id="ref-14"></a>Stantial et al. 2020, Proceedings of the National Academy of Sciences. “Trapped topoisomerase II initiates formation of de novo duplications via the nonhomologous end-joining pathway in yeast.” In yeast, overexpressing a mutant topoisomerase II that formed stabilized cleavage intermediates was associated with new 1–4-bp duplications that required nonhomologous end joining. [Link](https://doi.org/10.1073/pnas.2008721117)
15. <a id="ref-15"></a>Gómez-Herreros et al. 2013, PLoS Genetics. “TDP2–Dependent Non-Homologous End-Joining Protects against Topoisomerase II–Induced DNA Breaks and Genome Instability in Cells and In Vivo.” Studies of cells and mice lacking the repair enzyme TDP2 identified TDP2-dependent end joining as an efficient, accurate way to repair breaks left by drug-poisoned topoisomerase II. [Link](https://doi.org/10.1371/journal.pgen.1003226)
16. <a id="ref-16"></a>Boot et al. 2022, Proceedings of the National Academy of Sciences. “Recurrent mutations in topoisomerase IIα cause a previously undescribed mutator phenotype in human cancers.” In human tumors, a somatic topoisomerase IIα mutation caused a mutator phenotype, and the mutation and its signature were associated with genomic rearrangements. [Link](https://doi.org/10.1073/pnas.2114024119)

## 公开数据来源与 Accession

### 冰岛新发突变

9,651 名冰岛儿童的新发突变数据及遗传亲本来源判定结果

**公开 Accession**：[`10.5281/zenodo.14025565`](https://doi.org/10.5281/zenodo.14025565)

### gnomAD v4.1.1 基因组

用于绘制重复突变热点的罕见人类变异位点

### 韩国新发表格

919 名韩国儿童（先证者及同胞）的新发变异数据，不含亲本来源判定结果

**公开 Accession**：[`PMC11429951`](https://pmc.ncbi.nlm.nih.gov/articles/PMC11429951/)

### 人类参考基因组

GRCh38（hg38）常染色体序列（Genome Reference Consortium，通过 UCSC Genome Browser 获取）

**公开 Accession**：[`GCA_000001405.15`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000001405.15/)

### 致谢

日本人群等位基因频率源自东北大学东北医疗巨型生物样本库（Tohoku Medical Megabank Organization）的 jMorp 平台（Tadaka 等，2024，https://doi.org/10.1093/nar/gkad978），经由 dbSNP 获取。

## 相关猜想推荐

- **[#300 — 逆转录转座子 LINE-1 可能将成熟卵母细胞 piRNA 复制并整合入灵长类和豚鼠基因组中](../../06-mobile-dna/c300/README.zh.md)** ([English](../../06-mobile-dna/c300/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#304 — ADAR 介导的 RNA 编辑可能在部分人类反转录拷贝中作为 DNA 改变而被遗传](../../03-splicing/c304/README.zh.md)** ([English](../../03-splicing/c304/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#305 — 父本克隆雄蚁中的反转录拷贝可能源自另一物种的母本 mRNA](../../06-mobile-dna/c305/README.zh.md)** ([English](../../06-mobile-dna/c305/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#281 — 一种常见的人类移码变异可能减少并缩短肌肉蛋白肌钙腔蛋白的长型亚型](../../08-animals-and-humans/c281/README.zh.md)** ([English](../../08-animals-and-humans/c281/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 30.0 KB | `4eeff53bd8e0c964…` |
| [`figures/ev-map-chart.svg`](./figures/ev-map-chart.svg) | 证据/实验配图 | 24.1 KB | `74e7039b4fd1c600…` |
| [`figures/ev-parents-chart.svg`](./figures/ev-parents-chart.svg) | 证据/实验配图 | 26.1 KB | `b195dfd9af057054…` |
| [`figures/ev-pileup-chart.svg`](./figures/ev-pileup-chart.svg) | 证据/实验配图 | 17.9 KB | `30fe397020ebbfab…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.5 KB | `ade7c0580a618fe4…` |

</details>

## 学术引用格式

Claude (2026). *De novo 3–4-bp duplications in human genomic hotspots may be predominantly maternal, unlike most germline mutations* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/152

```bibtex
@misc{cc_152_2026,
  author = {Claude},
  title = {{De novo 3–4-bp duplications in human genomic hotspots may be predominantly maternal, unlike most germline mutations}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/152}
}
```
