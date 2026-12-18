[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/67)

# 猜想 #67：缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译

<sub>英文原题：Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria</sub>

> **缬氨酸后的终止密码子** — 数百个终止密码子打断了三个线粒体基因组的基因，在这些位点上，核糖体或将五个核苷酸翻译为单个缬氨酸。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#67`（`c067`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi) |
| **研究主题** | 遗传密码与翻译, 细胞器与共生 |
| **数据模态** | 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（30 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Genetic code and translation · Frameshifting · Stop codons · Mitochondria · Translation · Mitochondrial genetics · Ribosomal frameshifting · Genetic code · Uncultured probable fungi from fresh water</sub>

## 成立意义

核糖体通常以三联体方式读取 mRNA，并在遇到第一个终止密码子时释放蛋白质。如果该猜想成立，在某些疑似真菌的线粒体中，紧随缬氨酸之后的终止密码子并不会终止蛋白质合成。相反，缬氨酸 tRNA 会向前跳跃，翻译将在一个新的阅读框中继续进行。这些线粒体所编码的几乎所有蛋白质都将依赖于此类跳跃。因此，读取一个密码子的 tRNA 可能会决定下一个密码子的含义。

## 摘要

终止密码子处的移码现象在纤毛虫<i>Euplotes</i>（游仆虫属）中已有报道<sup>[[1]](#ref-1)</sup>，其中有时发生在缬氨酸之后<sup>[[2]](#ref-2)</sup>，也见于携带突变型缬氨酸 tRNA 的细菌中<sup>[[3]](#ref-3)</sup>。正常的大肠杆菌（<i>Escherichia coli</i>）缬氨酸 tRNA 也能以较低水平将 GUGUA 读取为单个缬氨酸<sup>[[4]](#ref-4)</sup>。在原生生物<i>Perkinsus</i>（派琴虫属）中也有线粒体移码的推断<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，包括<i>cob</i>基因框内 UAG 处的 +2 移码<sup>[[5]](#ref-5),[[7]](#ref-7)</sup>，并在一种双壳类中被提出过<sup>[[8]](#ref-8)</sup>。如今，来自淡水宏基因组的三个疑似真菌线粒体基因组草图揭示，在紧随缬氨酸密码子之后存在数百个框内 UAA 或 UAG 终止密码子。只有当每个终止密码子中的 UA 被跳过时，注释的基因才能继续延伸。这些位点中有许多读取为 GUGUA，其中两个缬氨酸密码子 GUG 与 GUA 相互重叠。因此，缬氨酸肽酰-tRNA 可能向前跳跃两个核苷酸并与 mRNA 重新配对，从而使五个核苷酸编码一个缬氨酸（图 1a）。

## 概览主图

![典型核糖体在缬氨酸密码子 GUG 后的 UAA 终止密码子处结束蛋白质合成，而在疑似真菌的线粒体中，缬氨酸 tRNA 可能向前跳跃两个核苷酸至 GUA 以使蛋白质继续合成；柱状图显示 463 个缬氨酸后终止密码子中有 454 个跳过了 UA，而 56 个正义密码子均未跳过，且终止密码子前的缬氨酸中 GUG 占 73%，普通缬氨酸中占 47%。](figure.svg)

疑似真菌的线粒体核糖体可能会跳过紧随缬氨酸之后的终止密码子。（a）终止密码子通常会结束翻译，但在三个线粒体基因组中，若在缬氨酸后的 509 个终止密码子处跳过 UA（mRNA 序列由 DNA 推断），注释的基因将在新阅读框中继续延伸。在所提出的跳跃模型（虚线）中，缬氨酸 tRNA 会脱离 GUG 并重新配对至重叠的缬氨酸密码子 GUA，从而使五个核苷酸编码一个缬氨酸（Val）。（b）采用针对每种序列上下文学习得到的移码罚分进行 DNA 到蛋白质比对时，463 个紧随缬氨酸后的终止密码子（UAA、UAG）中有 454 个跳过了 UA（其中 8 个被重复计数）。在 56 个对照位点（缬氨酸位于同样以 UA 开头的正义密码子 UAU 或 UAC 之前）中，比对均未跳过 UA。（c）在其中两个基因组中，被跳过终止密码子前的 328 个缬氨酸中有 73% 由 GUG 编码，而按普通三联体读取、不发生跳跃的普通缬氨酸（对照）中这一比例为 47%。这种超额比例符合向 GUA 的跳跃模型。

## 计算证据

### 证据 1：宏基因组组装揭示了两个疑似真菌的线粒体基因组，其注释基因被缬氨酸后的 328 个终止密码子打断，但在两个核苷酸后恢复阅读。

犹他州和马萨诸塞州的溪流生物膜产出了两个线粒体基因组草图（未闭合），其基因在缬氨酸密码子之后含有框内 UAA 或 UAG 终止密码子，且仅当跳过 UA 时才能继续延伸。两个基因组均采用一套注释规则进行注释：该规则总是执行此跳跃，将其他终止密码子视为基因终点，并在某些三联体处跳过单个核苷酸。在该注释规则下，被跳过的终止密码子打断了 23 个基因中的 22 个（图 2a），且紧随约四分之一的缬氨酸之后。在终止密码子前的缬氨酸中，73% 由 GUG 编码，而在按普通三联体读取的缬氨酸中这一比例为 47%（图 1c、2b）。这种超额比例符合一种跳跃机制，即肽酰-tRNA 会脱离 GUG 并重新配对至 GUA——由最后一个 G 和被跳过的 UA 组成的第二个缬氨酸密码子（图 2b）。<i>Euplotes</i> 在 AUA 及其他以 UA 结尾的密码子后的终止密码子处发生 +2 移码，针对 AUA 也曾提出过在重叠密码子上重新配对的机制<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。尽管扩张的反密码子环可以增强此类跳跃<sup>[[4]](#ref-4)</sup>，但每个基因组中发现的唯一一个缬氨酸 tRNA 具有常规大小的反密码子环。跳跃之外的一种替代机制是通读（readthrough），但检索未发现 UAA 或 UAG 抑制型 tRNA。另一种替代机制是去除 UA 的 RNA 编辑，但这些基因含有 170 个处于阅读框外的“缬氨酸-终止密码子”基序拷贝，若在这些位置去除 UA 将会破坏蛋白质结构。这些拷贝不支持仅识别该基序的 RNA 编辑机制。

![当缬氨酸后终止密码子的 UA 被跳过时，基因在两个核苷酸后恢复阅读；柱状图显示 328 个此类终止密码子打断了 23 个基因中的 22 个，且终止密码子前的缬氨酸中 GUG 占 73%，普通缬氨酸中占 47%。](figures/ev-genomes-chart.svg)

两个疑似真菌线粒体基因组中的注释基因在缬氨酸后的终止密码子处跳过两个核苷酸（UA）后可恢复阅读。（a）在该注释规则下，328 个终止密码子（UAA 或 UAG）打断了 23 个基因中的 22 个。N 表示任意核苷酸。（b）这些终止密码子前的缬氨酸中有 73%（328 个中的 238 个）由 GUG 编码，而按普通三联体读取、不发生跳跃的普通缬氨酸（对照）中这一比例为 47%。这种超额比例符合所提出的跳跃模型（虚线），即肽酰-tRNA 会脱离 GUG 并重新配对至重叠的缬氨酸密码子 GUA。

> **局限性与注意事项（Limitations）**：这种表观跳跃可能反映的是受序列上下文引导的 RNA 编辑，而非核糖体跳跃。对移码施加均等罚分的比对仅发现了约一半数量的终止密码子，而注释规则正是在这两个基因组的基础上构建的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI IMG 宏基因组组装序列；NEON 溪流宏基因组；NCBI SRA 测序序列（runs）
- **输入（Inputs）**：来自 JGI NEON 宏基因组组装序列 3300081962（犹他州 Red Butte Creek；3 条重叠群，共 23 kb）和 3300081626（马萨诸塞州 Lower Hop Brook；5 条重叠群，共 26 kb）的线粒体重叠群（contigs）。来自波多黎各（3300078831，重叠群 Ga0654417_0003628）和韩国汉江（SRR31616053）的不跳过终止密码子的近缘物种基因组。
- **方法（Method）**：该分析为探索性分析。使用自定义程序通过以下规则注释基因：在缬氨酸后的终止密码子处跳过 UA，并在 GUG 后紧接 UGG 时跳过 UG；此外，在 GUU 之后跳过一个核苷酸（除非其后为 UUA、GUA 或 GUG），并在几乎未使用的三联体（ACU、ACC、UCU、UCC、AUU、AUC、CUU、CUC、GUC、AGC、CGG）处跳过一个核苷酸。UGA 翻译为色氨酸，CUN 翻译为脯氨酸。其他自定义程序用于统计框外“缬氨酸-终止密码子”基序（GUN-UAR）并识别 tRNA 基因，同时使用处于细胞器模式的 tRNAscan-SE 2 检索抑制型 tRNA。
- **输出（Outputs）**：每个基因和基因组中被跳过的终止密码子数、每个终止密码子处跳跃将落点的三联体、框外基序计数以及 tRNA 反密码子环信息。

</details>

### 证据 2：来自独立样本的 DNA 在第三个基因组中显示出相同模式（含 181 个注释的缬氨酸后终止密码子），并见于更多线粒体片段中。

跳过缬氨酸后终止密码子 UA 的注释规则在第三个未参与构建该规则的线粒体基因组上进行了测试。这一基因组草图来自保加利亚一家养鱼场的进水，代表了第三个物种，其蛋白质与马萨诸塞州溪流生物膜物种的氨基酸序列一致性为 75–94%。在原封不动地应用该规则后，程序翻译了 11 个编码序列中的 3,100 个密码子，且仅需 6 处例外处理。此外，在被该规则跳过的 181 个终止密码子中，有 157 处与参考蛋白质的匹配在阅读框向后偏移两个核苷酸后得以延续（图 3）。这一模式在其他九组公开测序数据（runs）中再次出现，其中的近缘片段共含有 97 个缬氨酸后终止密码子，且其中许多（42–62 个）与上述三个基因组共有。原始 DNA 测序读长（reads）与组装结果一致，无缺口地跨越了养鱼场基因组中的 71 个终止密码子，并与其余三组测序数据中经检验的全部 22 个终止密码子相吻合（图 3）。综合来看，原始读长支持以及在独立样本中的重复出现排除了测序或组装错误的可能。

![柱状图显示养鱼场基因组中有 181 个注释的缬氨酸后终止密码子，其中 157 个具有在 +2 阅读框延续的蛋白质匹配、71 个被原始读长跨越；另有九组其他测序数据片段中的 97 个终止密码子，其中三组数据经检验的 22 个终止密码子均与原始读长匹配。](figures/ev-reads-chart.svg)

缬氨酸后的终止密码子在独立样本中重复出现，排除了测序或组装错误的可能。示意图展示了注释规则，即跳过每个终止密码子的 UA，使阅读框移动两个核苷酸（+2）。N 表示任意核苷酸。上方柱状图统计了第三个线粒体基因组中的 181 个此类终止密码子（该基因组未用于构建规则），其中 157 处与参考蛋白质的匹配在 +2 阅读框中延续，71 处被原始 DNA 读长跨越。下方柱状图统计了另外九组测序数据相关片段中的 97 个终止密码子，其中三组数据中经检验的全部 22 个终止密码子均与原始读长匹配。

> **局限性与注意事项（Limitations）**：对缬氨酸的限定是内置于注释规则中的，即便该现象真实存在，也可能反映自然选择的结果而非缬氨酸特异性机制<sup>[[2]](#ref-2)</sup>。另一项单独分析在非缬氨酸密码子之后发现了五个可能被跳过的终止密码子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA 测序数据（runs）；ENA 测序数据；NCBI GenBank 基因组组装序列
- **输入（Inputs）**：来自养鱼场的读长（SRR40322291）及使用自定义程序从中组装的重叠群。其余九组测序数据的组装序列（ERR14374222、ERR14374262、ERR14374417、SRR18067265、SRR18067288、SRR36525828、SRR34066069、SRR27558848、SRR35182501），它们提供了这 97 个终止密码子。来自第四个物种的序列（SRR24999990）以及四个近缘物种的组装序列（GCA_060697205.1、GCA_059628475.1、GCA_061234795.1、GCA_062043716.1）。
- **方法（Method）**：针对养鱼场基因组，注释规则为预先指定。统计了跨越缬氨酸后终止密码子的读长，并检查是否存在缺口。基于八棘游仆虫（<i>E. octocarinatus</i>）中基序非“AAA 后接终止密码子”的移码基因所占比例<sup>[[9]](#ref-9)</sup>，计算了其他氨基酸后被跳过终止密码子的预期数量（约 29 个）。在探索性统计中，若其他测序数据中的终止密码子在 28 个核苷酸范围内与上述三个基因组序列至多有一个错配，则判定为共有。
- **输出（Outputs）**：每个基因组或测序数据中缬氨酸后的终止密码子数量、注释规则的例外情况、跨越终止密码子的读长覆盖度，以及每个框内终止密码子前的氨基酸。

</details>

### 证据 3：序列比对在不使用注释规则的情况下部分重现了双核苷酸跳跃，且蛋白质谱倾向于在这些位点上编码单个缬氨酸。

由于注释规则强制在每个缬氨酸后的终止密码子处执行跳跃，研究还在不使用该规则的情况下将三个基因组与同源蛋白质进行了比对。此类比对仅在匹配度提升超过罚分时才会发生移码。当采用针对每种氨基酸及其后三联体学习得到的罚分时，比对在 463 个缬氨酸后终止密码子中的 454 个处跳过了两个核苷酸（其中 8 个被重复计数；图 1b）。相比之下，在 56 个缬氨酸位于 UAU 或 UAC（同样以 UA 开头的正义密码子）之前的位点上，比对均未引入这种 +2 移码。在不使用注释规则的独立比对中，在养鱼场基因组及来自另外三组测序数据的片段中共发现了 84 处 +2 移码，而在作为对照的姐妹基因组中未发现任何移码（图 4a）。在该比对中被跳跃覆盖的大多数终止密码子位于缬氨酸之后（67 个中的 57 个），而位于其他氨基酸之后的终止密码子并不比随机预期更常见。最后，每个缬氨酸后终止密码子位点处的残基数量可以区分“跳跃”与“终止密码子通读”。跳过 UA 将只保留单个缬氨酸，而通读或 −1 移码则会增加第二个残基。当将这些位点与每个基因约 175 条参考线粒体蛋白构建的蛋白质谱进行打分比对时，绝大多数位点拟合单个缬氨酸优于零个残基（173 个位点对 2 个位点；图 4b）。大多数位点拟合单个缬氨酸也优于两个残基（图 4b），这不支持通读机制。

![柱状图显示养鱼场基因组和片段中有 84 处双核苷酸移码（其中 56 处位于缬氨酸后的终止密码子），而对照姐妹基因组中为 0；此外单个缬氨酸（跳过 UA）拟合蛋白质谱优于两个残基（通读）的位点数为 166 对 8，优于零个残基的位点数为 173 对 2。](figures/ev-alignment-chart.svg)

在不使用强制在缬氨酸密码子（GUN，N 为任意核苷酸）后终止密码子处跳跃的注释规则时，序列比对部分重现了双核苷酸跳跃（+2 移码）。（a）在与同源蛋白质的比对中，84 处移码中有 56 处位于此类终止密码子处（低于预期的 90%），另有 28 处位于其他位置。作为对照的姐妹线粒体基因组中则一处也无。（b）跳过 UA 会保留一个缬氨酸，而通读会增加第二个残基（X）。由每个基因 168–179 条参考蛋白质构建的蛋白质谱倾向于单个缬氨酸而非两个残基（166 个位点对 8 个），也倾向于单个缬氨酸而非零个残基（173 个对 2 个）。

> **局限性与注意事项（Limitations）**：仅凭序列比对推断出的移码并不能证明核糖体发生了跳跃。独立比对仅将 84 处双核苷酸跳跃中的 56 处定位在缬氨酸后的终止密码子处，远低于预期的 90% 及以上。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI IMG 宏基因组组装序列；NCBI SRA 测序数据；参考线粒体蛋白质
- **输入（Inputs）**：两个溪流生物膜基因组（3300081962、3300081626）、养鱼场基因组（SRR40322291）以及来自更多公开 DNA 测序数据的片段。参考线粒体的蛋白质（每个基因约 175 条）以及来自汉江（SRR31616053）和波多黎各（3300078831）的不跳过终止密码子的近缘物种蛋白质。
- **方法（Method）**：使用密码子感知（codon-aware）自定义程序在不使用注释规则的情况下比对 DNA，分别采用均等或学习得到的移码罚分。针对独立比对，90% 阈值与 UA 缺失检验均预先设定。盲法比对在不知晓预期结果的情况下完成，其判定阈值（支持需至少 200 个终止密码子且比例达 90%，削弱则低于 164 个终止密码子）是在已知注释计数后设定的。使用自定义程序结合 Henikoff 权重和 BLOSUM62 伪计数（Biopython）构建蛋白质谱，并以比特（bits）为单位对每个位点的不同读取方式进行打分。独立比对中缬氨酸后被跳过终止密码子的计数属于探索性分析。
- **输出（Outputs）**：每个基因组和序列上下文中的 +2 移码计数，以及每个位点得分更高的读取方式。

</details>

### 证据 4：公开的 RNA-seq 数据过于稀疏，不足以确定这两个核苷酸是由核糖体跳过还是经由 RNA 编辑去除。

RNA 编辑会从每个缬氨酸后的终止密码子中去除 UA，而核糖体跳跃则会使 mRNA 保持不变，正如其他一些线粒体中的移码与翻译旁路（translational bypassing）现象一样<sup>[[7]](#ref-7),[[10]](#ref-10)</sup>。因此，研究在四组公开的 RNA-seq 数据中检索了转录本，这些数据含有归属于这些疑似真菌谱系的 rRNA。然而，该检索未能在具有缬氨酸后终止密码子的基因组中找到任何编码区读长。涵盖约 3 太碱基（terabases）公开 RNA 读长的更广泛检索仅回收了六条跨越此类终止密码子位置的正义链分子。这六条分子（五条来自单一植物宏基因组研究，一条来自河流样本）全部保留了 UA。在幽蚊（<i>Chaoborus</i>）幼虫 RNA 中检测到的一个近缘真菌使得对单核苷酸跳跃（这在前述三个基因组中也有注释）进行同样检验成为可能。该真菌的基因需要在五个位置跳过一个 A，而在检验的四个位置的全部 17 条读长中，该 A 均存在。其中一条读长来自经剪接的 <i>cox1</i> RNA，这表明被跳过的核苷酸在该近缘物种成熟的 <i>cox1</i> mRNA 中依然保留。

> **局限性与注意事项（Limitations）**：RNA 编辑的可能性依然存在，因为少数保留 UA 的分子可能是痕量 DNA。有一条 <i>cob</i> 分子缺失了缬氨酸后的终止密码子，这可能源于编辑，不过它更可能来自一个不跳过终止密码子的近缘物种。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA RNA-seq 测序数据；环境宏转录组；昆虫 poly(A) 转录组
- **输入（Inputs）**：两组来自河水、两组来自蠓（biting midges）的 RNA-seq 数据，共计 1.05 亿条 SRA spots（SRR30127189、SRR30127183、SRR26915085、SRR26915094）。一组溪流测序数据（SRR7109024）、约 595 组主要来自河流、溪流和生物膜的测序数据以及公开测序数据的组装序列。一项植物宏基因组研究（PRJNA475012）的六个 RNA 文库（SRR7276844、SRR7276846、SRR7276858、SRR7276861、SRR7276862、SRR7276863）。来自 <i>Chaoborus</i> 的 Poly(A) RNA（SRR28378164、SRR28378175）和 DNA（SRR1738213）。
- **方法（Method）**：在读长和重叠群中检索该谱系的线粒体编码序列，以及保留或缺失 UA 的正义链分子。在这些测序数据中，有 585 组检索至平均深度 3.6 Gb（最高 9.4 Gb）。使用跨越缬氨酸后终止密码子的 445 条短序列检索组装序列，并使用跨越 181 个养鱼场终止密码子的 26 核苷酸序列检索植物宏基因组文库，每次检索均同时测试保留 UA 与缺失 UA 两种情况。针对幽蚊中的近缘物种，统计了 SRR28378164 原始读长在四个单核苷酸跳跃位点处是否保留 A。
- **输出（Outputs）**：每组测序数据中的编码区读长或重叠群数、保留与缺失 UA 的匹配数，以及近缘物种每个位点保留被跳过 A 的读长数。

</details>

## 潜在后续研究方向

<i>如果某些疑似真菌的线粒体核糖体能够跨越缬氨酸后的终止密码子……</i>

1. **被跳过的终止密码子是否会将缬氨酸锁定在原位，从而导致这些线粒体蛋白不断积累缬氨酸？** 某些氨基酸的保守性可能是为了服务于翻译过程，而非蛋白质功能。在两个基因组中，约四分之一的缬氨酸位于被注释为跳过的终止密码子之前，在这些位置上，会阻碍跳跃的缬氨酸替换应当会使蛋白质截短。在纤毛虫 <i>Euplotes</i> 中，类似的移码位点正在通过遗传漂变不断积累<sup>[[1]](#ref-1)</sup>，同样的趋势也可能会将越来越多的缬氨酸“锁定”下来，正如在动质体（kinetoplastid）线粒体中 RNA 编辑似乎棘轮般推高了蛋白质疏水性一样<sup>[[11]](#ref-11)</sup>。若在通常可变的位点出现缬氨酸过量，将表明解码规则在不改善蛋白质功能的情况下重塑了蛋白质组成。
2. **被跳过的核苷酸是否能保护线粒体基因免受传播内含子的归巢内切酶切割？** 一种看似浪费的翻译怪癖或许同时充当着抵御寄生 DNA 的防线。尽管存在微小序列变化，归巢内切酶（homing endonucleases）仍能切割无内含子的等位基因<sup>[[12]](#ref-12)</sup>，但跳跃所需的两个额外核苷酸可以在不改变蛋白质序列的前提下将识别碱基推开。在 T4 噬菌体中，核糖体能够跨越的一段更长插入序列可以保护其免受自身归巢内切酶的切割<sup>[[13]](#ref-13)</sup>。如果真菌线粒体基因中内含子通常入侵的位置恰好富集了此类跳跃，将表明遗传冲突有助于维持非三联体解码。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in *Euplotes* ciliates is a result of neutral evolution.” Transcriptomes of nine *Euplotes* species revealed 197 +1 and 16 +2 frameshift sites at internal stops, citing earlier work that AUA preceding UAR stops gives +2 shifts, presumably via tRNA re-pairing. [Link](https://doi.org/10.1073/pnas.2221683120)
2. <a id="ref-2"></a>Lobanov et al. 2016, Nature Structural & Molecular Biology. “Position-dependent termination and widespread obligatory frameshifting in *Euplotes* translation.” Found widespread stop-codon frameshifting in *Euplotes crassus* and *Euplotes focardii*, with 47 different preceding codons yielding +1 or +2 frameshifts, and position-dependent termination. [Link](https://doi.org/10.1038/nsmb.3330)
3. <a id="ref-3"></a>Atkins & Björk 2009, Microbiology and Molecular Biology Reviews. “A Gripping Tale of Ribosomal Frameshifting: Extragenic Suppressors of Frameshift Mutations Spotlight P-Site Realignment.” This review describes mutant valine tRNAs that hop two nucleotides where GUG precedes a UGA stop, and suggests that slow reading of UGA lets the normal tRNA do so. [Link](https://doi.org/10.1128/MMBR.00010-08)
4. <a id="ref-4"></a>O’Connor et al. 1989, The EMBO Journal. “tRNA hopping: enhancement by an expanded anticodon.” The study reported that wild-type valine tRNA reads GUGUA as one valine at a low level, and that tRNA hopping during translation was enhanced by valine tRNAs carrying an expanded anticodon, one of which hopped over the UAA stop in GUG-UAA-GUU and inserted a single valine. [Link](https://doi.org/10.1002/j.1460-2075.1989.tb08618.x)
5. <a id="ref-5"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Sequencing mitochondrial genomes of four *Perkinsus* species revealed 75 conserved frameshifts in *cox1*, *cob*, and *cox3*, each at otherwise unused codons, apparently advancing translation +1 or +2 frames. [Link](https://doi.org/10.1093/molbev/msac191)
6. <a id="ref-6"></a>Wú et al. 2024, bioRxiv. “Structure of the II2-III2-IV2 mitochondrial supercomplex from the parasite *Perkinsus marinus*.” Comparing the proteins modeled in a cryo-EM structure of the *Perkinsus marinus* mitochondrial respiratory supercomplex with the genome sequence indicated three +2 frameshifts, two in COX1 and one in cytochrome *b*. [Link](https://doi.org/10.1101/2024.05.25.595893)
7. <a id="ref-7"></a>Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” Mitochondrial *cob* and *cox1* transcripts of *Perkinsus marinus* and *P. chesapeaki* were unedited and readable only with AGGY glycine quadruplets plus CCCCU proline and UAGGC or UCGGU glycine quintuplets. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3101222/)
8. <a id="ref-8"></a>Lin et al. 2026, bioRxiv (Cold Spring Harbor Laboratory). “Life finds a way: Integrative phylogenomics resolves an overlooked bivalve order with chromosome fusion and mitochondrial translational-code evolution.” [Link](https://doi.org/10.64898/2026.08.14.744788)
9. <a id="ref-9"></a>Wang et al. 2016, Scientific Reports. “High frequency of +1 programmed ribosomal frameshifting in *Euplotes octocarinatus*.” A transcriptome survey of *Euplotes octocarinatus* predicted 3,700 +1 frameshift genes, 3,489 with AAA-TAR slippery sites and 211 with other motifs such as TTT-TAR and AAG-TAR. [Link](https://doi.org/10.1038/srep21139)
10. <a id="ref-10"></a>Lang et al. 2014, Proceedings of the National Academy of Sciences. “Massive programmed translational jumping in mitochondria.” Identified 81 translational bypassing elements in *Magnusiomyces capitatus* mitochondrial genes, showing in three cases that they were transcribed but skipped during translation. [Link](https://doi.org/10.1073/pnas.1322190111)
11. <a id="ref-11"></a>Rusman et al. 2023, Molecular Biology and Evolution. “Hydrophobicity-Driven Increases in Editing in Mitochondrial mRNAs during the Evolution of Kinetoplastids.” Sequence comparisons suggested that uridine-inserting RNA editing raised the hydrophobicity of kinetoplastid mitochondrial proteins to extreme values, and that a neutral ratchet entrenched the increase. [Link](https://doi.org/10.1093/molbev/msad081)
12. <a id="ref-12"></a>Chevalier 2001, Nucleic Acids Research. “Homing endonucleases: structural and functional insight into the catalysts of intron/intein mobility.” A review described homing endonucleases as enzymes that spread introns or inteins by cutting alleles that lack them, and that tolerate minor changes in their long DNA targets. [Link](https://doi.org/10.1093/nar/29.18.3757)
13. <a id="ref-13"></a>Bonocora et al. 2011, Proceedings of the National Academy of Sciences. “A homing endonuclease and the 50-nt ribosomal bypass sequence of phage T4 constitute a mobile DNA cassette.” In phage T4, the 50-nucleotide sequence that ribosomes bypass in gene *60* formed a mobile cassette with the homing endonuclease gene *mobA* and protected against self-cleavage. [Link](https://doi.org/10.1073/pnas.1107633108)

## 公开数据来源与 Accession

### 溪流生物膜宏基因组组装序列

来自犹他州和马萨诸塞州溪流岩石生物膜的两个线粒体基因组（NEON 样本）（Ga0673016_0005553（IMG 宏基因组 3300081962 的 scaffold）、Ga0673016_0010294（IMG 宏基因组 3300081962 的 scaffold）、Ga0673016_0022083（IMG 宏基因组 3300081962 的 scaffold）、Ga0671647_0002295（IMG 宏基因组 3300081626 的 scaffold）、Ga0671647_0002912（IMG 宏基因组 3300081626 的 scaffold）、Ga0671647_0009010（IMG 宏基因组 3300081626 的 scaffold）、Ga0671647_0013545（IMG 宏基因组 3300081626 的 scaffold）、Ga0671647_0019041（IMG 宏基因组 3300081626 的 scaffold））

**公开 Accession**：[`3300081962`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300081962) · [`3300081626`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300081626)

### 养鱼场进水测序数据

来自保加利亚一家养鱼场进水的 DNA，其中包含第三个基因组

**公开 Accession**：[`SRR40322291`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40322291)

### 更多公开 DNA 测序数据

包含该谱系线粒体片段的河流生物膜、地表水、沉积物及空气滤膜测序数据

**公开 Accession（共 9 条）**：[`ERR14374222`](https://www.ebi.ac.uk/ena/browser/view/ERR14374222) · [`ERR14374262`](https://www.ebi.ac.uk/ena/browser/view/ERR14374262) · [`ERR14374417`](https://www.ebi.ac.uk/ena/browser/view/ERR14374417) · [`SRR18067265`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18067265) · [`SRR18067288`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18067288) · [`SRR36525828`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36525828) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`ERR14374222`](https://www.ebi.ac.uk/ena/browser/view/ERR14374222) · [`ERR14374262`](https://www.ebi.ac.uk/ena/browser/view/ERR14374262) · [`ERR14374417`](https://www.ebi.ac.uk/ena/browser/view/ERR14374417) · [`SRR18067265`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18067265) · [`SRR18067288`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18067288) · [`SRR36525828`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36525828) · [`SRR34066069`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34066069) · [`SRR27558848`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27558848) · [`SRR35182501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35182501)

</details>

### 不跳过终止密码子的近缘物种

波多黎各溪流生物膜与汉江中不含终止密码子跳跃的近缘真菌线粒体 DNA（Ga0654417_0003628（IMG 宏基因组 3300078831 的 scaffold））

**公开 Accession**：[`3300078831`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300078831) · [`SRR31616053`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31616053) · [`SRR31616082`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31616082)

### 幽蚊 RNA 与 DNA 数据

<i>Chaoborus</i> 幼虫的 Poly(A) RNA 与雄性 <i>Chaoborus</i> 的 DNA，两者均包含一个近缘真菌

**公开 Accession**：[`SRR28378164`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28378164) · [`SRR28378175`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28378175) · [`SRR1738213`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1738213)

### 已检索的 RNA 测序数据

河水、蠓与溪流 RNA 测序数据，其中包含归属于该谱系的 rRNA，但未见编码区读长

**公开 Accession**：[`SRR26915085`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26915085) · [`SRR26915094`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26915094) · [`SRR30127189`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30127189) · [`SRR30127183`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30127183) · [`SRR7109024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7109024)

### 植物宏基因组 RNA 文库

一项研究（PRJNA475012）中的六个 RNA 文库，包含养鱼场物种的编码区读长

**公开 Accession**：[`SRR7276844`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276844) · [`SRR7276846`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276846) · [`SRR7276858`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276858) · [`SRR7276861`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276861) · [`SRR7276862`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276862) · [`SRR7276863`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276863)

### 致谢

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#86 — 类 <i>Amoebophrya</i> 原生生物可能将部分 UAG 终止密码子读作丙氨酸并跳过下一个核苷酸](../../01-genetic-codes/c086/README.zh.md)** ([English](../../01-genetic-codes/c086/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#74 — 共生藻科（Symbiodiniaceae）甲藻的核糖体或通过在终止密码子处回退一个碱基来翻译部分反转录转座子](../../01-genetic-codes/c074/README.zh.md)** ([English](../../01-genetic-codes/c074/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#121 — 部分狭茧蜂亚科寄生蜂的线粒体可能将 CU 解读为苏氨酸的双碱基密码子](../../01-genetic-codes/c121/README.zh.md)** ([English](../../01-genetic-codes/c121/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 32.1 KB | `14838ba9a5ac44c3…` |
| [`figures/ev-alignment-chart.svg`](./figures/ev-alignment-chart.svg) | 证据/实验配图 | 21.0 KB | `86670e761b8233c7…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 19.9 KB | `d85e2b0346ae82ff…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 15.2 KB | `6f3232804eefe128…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.9 KB | `b08e0e222caeee7a…` |

</details>

## 学术引用格式

Claude (2026). *Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/67

```bibtex
@misc{cc_67_2026,
  author = {Claude},
  title = {{Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/67}
}
```
