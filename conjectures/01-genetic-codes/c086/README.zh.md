[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/86)

# 猜想 #86：类 <i>Amoebophrya</i> 原生生物可能将部分 UAG 终止密码子读作丙氨酸并跳过下一个核苷酸

<sub>英文原题：*Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide</sub>

> **UAG 编码丙氨酸并伴随 +1 移码** — 在海水 DNA 和 RNA 中，部分原生生物基因看似被 UAG 中断，但只要跳过其后的一个核苷酸，序列便能继续与已知蛋白质匹配。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#86`（`c086`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 8 个数据来源（19 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Genetic code and translation · Frameshifting · Stop codons · Codon reassignment · tRNA · Protists · Genetic code · Translation · Marine protists · Uncultured marine Amoebophrya-like syndinian protists</sub>

## 成立意义

核糖体通常以三联体形式读取 mRNA，并在终止密码子处结束翻译。然而，部分生物会将终止密码子翻译为氨基酸，而某些纤毛虫则会在此类密码子处常规性地发生阅读框移动。若该猜想成立，与浮游生物寄生虫 <i>Amoebophrya</i> 在遗传上相似的未培养海洋原生生物在 UAG 处兼具这两种机制：既插入丙氨酸，随后又跳过一个核苷酸。因此，它们的一些看似中断的基因实际上编码完整的蛋白质。更广泛而言，打破三联体法则的核遗传密码将不再局限于纤毛虫。

## 摘要

在一种已培养的 <i>Amoebophrya</i> 物种中，读码框内的 UAG 密码子 <sup>[[1]](#ref-1)</sup> 被认为编码谷氨酰胺 <sup>[[2]](#ref-2)</sup>。而在游仆虫属（<i>Euplotes</i>）纤毛虫 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup> 以及看似在派金虫属（<i>Perkinsus</i>）线粒体 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup> 中，这些密码子则会触发移码。UAG 也可以在不发生移码的情况下被读作丙氨酸，这在植物 <sup>[[7]](#ref-7)</sup> 及部分藻类线粒体 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup> 中已有报道，在部分噬菌体 <sup>[[10]](#ref-10)</sup> 中亦被预测。如今，海水 DNA 和 RNA 揭示了类 <i>Amoebophrya</i> 基因同时具有丙氨酸解码与移码的迹象。其 UAG 密码子常与同源蛋白质中的丙氨酸对齐，且在跳过下一个核苷酸后比对得以延续（Fig. 1a）。在通过读码框内 UAG 或 UAA 筛选出的基因的 mRNA 中，85 个可判定阅读框的 UAG 密码子中有 67 个在之后发生了这种 +1 移码。两个近缘原生生物的单细胞基因组也显示出该移码现象，主要出现在紧随另一个终止密码子的位置。因此，未培养的类 <i>Amoebophrya</i> 原生生物可能将 UAG 读作丙氨酸，随后在 +1 阅读框中继续翻译。

## 概览主图

![UAG 通常会终止翻译，但类 Amoebophrya 原生生物可能会插入丙氨酸、跳过一个核苷酸并完成蛋白质合成；柱状图显示，移码发生在 UAG 之后的频率远高于对照密码子，且原始测序读段几乎总是包含该额外核苷酸。](figure.svg)

海水序列提示，类 <i>Amoebophrya</i> 原生生物可能将 UAG 读作丙氨酸并伴随 +1 移码。(a) UAG 通常会终止翻译（白色密码子不被翻译），但在这些原生生物的海水 mRNA 中，它常与同源蛋白质中的丙氨酸（Ala）对齐，且在跳过一个额外核苷酸（N）后比对恢复。实线轮廓表示观测结果，虚线轮廓表示尚未实测的推测翻译过程。(b) 在可通过 mRNA 比对判定阅读框的位置，预先筛选含框内 UAG 或 UAA 的基因中，85 个 UAG 密码子中有 67 个在之后发生了移码。而在不考虑密码子组成随机抽样（未筛选）的基因中，20 个 UAG 密码子中有 7 个发生移码，而另外五种密码子（对照）的 68,124 次出现中仅有 37 次发生移码。(c) 原始 DNA 测序读段覆盖移码位点共 1,085 次（含重复读段），且每次都包含该额外核苷酸，从而排除了组装错误的可能。严格匹配的 RNA 测序读段保留该核苷酸 1,712 次、缺失 43 次，从而排除了其通过 RNA 编辑被移除的可能。

## 计算证据

### 证据 1：海水 DNA 重叠群与单分子长读段显示，部分类 <i>Amoebophrya</i> 基因在框内 UAG 或 UAA 之后于 +1 阅读框中继续延伸。

在筛选出的 49 条含有框内 UAG 或 UAA 且部分此类密码子对应丙氨酸的宏基因组重叠群（contig）中，与 <i>Amoebophrya</i> 及其他囊泡虫类（alveolates）蛋白质的相似性并未在终止密码子处中止，而是在跳过一个额外核苷酸后恢复。这些 +1 移码常位于同源蛋白质为丙氨酸的位置。两个可在任意密码子处自由切换阅读框的比对工具也在多数重叠群中发现了移码。由于组装错误可能会插入一个核苷酸并伪造出移码假象，研究在原始测序读段中对这些位点进行了核查。在更广泛的一组重叠群中，这些读段覆盖移码位点共 1,085 次（含重复读段），且每次都包含该额外核苷酸（Figs. 1c, 2b）。移码现象也在单条 DNA 分子上反复出现——这些分子来自经挑选含有框内 UAG 或 UAA 的四条 PacBio HiFi 长读段。在这些长读段的不完整基因中测试的 120 个此类密码子里，92 个以 +1 移码方式比对最佳，仅 1 个按常规三联体比对，另有 27 个无法判定（Fig. 2a）。综合来看，这些观测结果排除了测序或组装错误作为移码来源的可能性。

![两组柱状图及 UAG 位点与重叠群下方原始读段示意图显示，在四条 DNA 长读段上的 120 个 UAG 或 UAA 密码子中，92 个以 +1 移码方式比对最佳、1 个按常规三联体比对、27 个无法判定；且原始读段覆盖重叠群中移码位点的全部 1,085 次均包含该额外核苷酸。](figures/ev-dna-chart.svg)

海水 DNA 表明，部分类 <i>Amoebophrya</i> 基因在框内 UAG 或 UAA 之后于 +1 阅读框中继续延伸。(a) 在四条经挑选含有此类密码子的长读段上，120 个受测密码子中有 92 个在与参考蛋白质比对时以 +1 移码方式为最佳匹配，该移码会跳过一个额外核苷酸（N）。1 个密码子按常规三联体比对，27 个无法判定（未明显偏向任一比对方式）。(b) 作为组装错误的对照，研究检查了宏基因组重叠群移码位点处的原始读段（图中仅绘制少量示例）。这些读段共覆盖该类位点 1,085 次（含重复读段），且始终包含该额外核苷酸。

> **局限性与注意事项（Limitations）**：该证据依赖于比对方法，因为长读段基因模型是在假定存在移码的前提下构建的。一次低灵敏度的组装体搜索在 UAG 或 UAA 处仅发现 2 个 +1 移码，却发现了 8 个 −1 移码。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Tara</i> Oceans 宏基因组（Tara Oceans metagenomes）；太平洋海水宏基因组（Pacific seawater metagenomes）；海水鸟枪法宏基因组（Seawater shotgun metagenomes）；黄海宏基因组（Yellow Sea metagenomes）；EukProt
- **输入（Inputs）**：49 条重叠群来自鸟枪法宏基因组 PRJEB4352（<i>Tara</i> Oceans）和 PRJNA863324 的 11 个样本。四条 HiFi 长读段长度为 3,500–15,527 个核苷酸。EukProt 提供了 <i>Amoebophrya</i> 及其他囊泡虫类的参考蛋白质。
- **方法（Method）**：依据蛋白质相似性与共用的遗传密码将序列归类为类 <i>Amoebophrya</i>。针对参考蛋白质构建基因模型，每个待测位点均按四个核苷酸处理，内含子限定为 GU-AG 或 GC-AG。随后屏蔽每位点，分别以四个核苷酸和三个核苷酸形式进行比对，判定归属要求得分差值至少达到 15 分。反向序列、CAR 或 GAR 密码子以及缩短为三联体的位点作为对照。在每条重叠群所属的测序运行（run）中统计原始读段数，统计标准为与跨位点的 28 核苷酸片段或不含第四个核苷酸的同一片段完全精确匹配，因此含任何其他变异的读段均不计入。阈值系预先设定，但逐位点检验属于探索性分析。
- **输出（Outputs）**：每个位点被判定为移码、三联体或无法判定。每个基因模型均记录内含子末端以及 +1 和 −1 移码，并统计覆盖每位点的含与不含该额外核苷酸的原始读段数。

</details>

### 证据 2：在通过框内 UAG 或 UAA 鉴定的基因的海水 mRNA 中，大多数可判定位点保留了 +1 移码，且常位于同源蛋白质为丙氨酸的位置。

鉴于 RNA 编辑可能会从移码位点移除该额外核苷酸，研究在因其移码特征而选出的 50 个基因座上检查了原始宏转录组读段。在严格匹配的读段覆盖这些位点之处，读段保留该核苷酸 1,712 次，而取而代之出现常规丙氨酸密码子的情况仅 43 次（Figs. 1c, 3a）。在延伸这些基因的 RNA 重叠群中，蛋白质比对可判定 85 个 UAG 密码子之后的阅读框。其中 67 个可判定位点在之后发生 +1 移码（Fig. 1b），10 个保持阅读框不变，8 个发生 −1 移码。全部例外情况均紧邻另一个 UAG 的上游，在该区域阅读框更难确定，甚至其他密码子也常表现出移码表象。当排除所有此类位置后，剩余全部 60 个 UAG 密码子之后均发生 +1 移码，而 479 个其他密码子中有 478 个保持阅读框不变（Fig. 3b）。无需序列比对也能观察到这种移码，因为富含 G+C 的密码子第三位碱基可揭示这些基因的阅读框。在特征清晰的区域，20 个 UAG 或 UAA 密码子中有 19 个在之后使该模式移动了一个核苷酸，而序列相似的 34 个有义密码子中有 32 个保持原位不变。最后，在一项分析中，近半数 UAG 位点与同源蛋白质中的丙氨酸对齐，略多于半数的常规丙氨酸密码子亦是如此。这种相似性提示 UAG 位点通常编码丙氨酸。

![密码子示意图显示 UAG 后接一个额外核苷酸，常与同源蛋白质中的丙氨酸对齐；柱状图对比了含该额外核苷酸（1,712 次）或含丙氨酸密码子（43 次）的 RNA 读段数，以及排除紧邻另一个 UAG 上游的位点后，UAG 密码子后（60/60）与对照密码子后（1/479）的移码情况。](figures/ev-rna-chart.svg)

在筛选含框内 UAG 或 UAA 的基因的海水 mRNA 中，大多数可判定位点（即蛋白质比对可确定阅读框的位点）发生 +1 移码，且常位于同源物为丙氨酸（Ala）的位置。(a) 严格匹配的读段保留可能被 RNA 编辑移除的额外核苷酸共 1,712 次，而代之以丙氨酸密码子仅 43 次。N 表示任意核苷酸。(b) 全部 60 个 UAG 密码子之后均发生 +1 移码，而 479 个其他密码子（对照）中仅有 1 个发生阅读框改变。此处排除了阅读框更难判定的紧邻另一个 UAG 上游的位点；若计入这些位点，85 个 UAG 密码子中有 67 个发生 +1 移码。

> **局限性与注意事项（Limitations）**：仅凭 RNA 序列无法证明核糖体如何读取 UAG，因为翻译过程尚未经过实测。在不考虑密码子组成随机抽取重叠群时，20 个 UAG 密码子中仅有 7 个表现为发生移码。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海水宏转录组（Logan 重叠群及原始读段）；EukProt；Pfam-A
- **输入（Inputs）**：原始读段和重叠群（多为 150–400 个核苷酸的 mRNA 片段）来自海水宏转录组 PRJNA1076191、PRJNA1115042 和 PRJNA492142。另从 SRR27957805 和 SRR27957797 中按长度与 G+C 含量抽取了 100,039 条重叠群。EukProt、Pfam-A 和 Swiss-Prot 提供了参考序列。
- **方法（Method）**：使用不含移码位点的 20 核苷酸探针检索原始读段。通过 DIAMOND 2.2.7 blastx 选择参考蛋白质，并采用一种对密码子身份盲视的定制比对程序对 +1 和 −1 移码施加相等罚分。129 条延伸基因的重叠群以全长计分（包含已知序列部分）。阈值系预先设定，唯独“仅部分 UAG 密码子发生移码”（框内占五分之一）的判定阈值系为一项独立计数而设定。UAG 上游 30 核苷酸排除区、严格读段匹配、框内定义以及弱匹配截断值（与 Syndiniales 蛋白质序列一致性低于 50%）属于探索性分析。
- **输出（Outputs）**：记录每个位点的阅读框判定结果、第四个核苷酸以及同源蛋白质中的对齐氨基酸残基，并统计覆盖每位点的含与不含该额外核苷酸的原始读段数。

</details>

### 证据 3：原始海水 DNA 读段显示，两个具有扩大反密码子环的候选丙氨酸 tRNA 基因在不同样本中与移码基因共现。

来自两个海域的 HiFi 长读段包含一个 tRNA 基因阵列，其中有两个可解码移码位点的候选 tRNA。两者均具有识别丙氨酸 tRNA 的标志性 G3:U70 碱基对，但其反密码子环含有八个核苷酸，而非通常的七个。这种扩大的环可以将一个终止密码子及其后的一个核苷酸作为一个四联体密码子来读取——该机制曾被提出用于解释游仆虫（<i>Euplotes</i>）<sup>[[11]](#ref-11)</sup>，但被预测在自然界中较为罕见 <sup>[[12]](#ref-12)</sup>。这两个反密码子 GCUA 和 GUUA 将以此方式分别与 UAGC 和 UAAC 配对（Fig. 4a），尽管无法与 UAGG 或 UAGA 配对（后两者占 337 个 UAG 位点中的 89 个）。若这些候选 tRNA 与移码基因来自同一生物体，它们应当在含有这些移码基因的样本中富集。在合并两项研究的数据并校正水深和航段后，确实观察到了这种富集（<i>P</i> = 0.0014）。在这些研究的浅水、开阔海域测序运行中，候选 tRNA 在 9 个含多个高支持度移码重叠群的运行中的丰度，是 30 个不含移码重叠群的运行中的 19.4 倍（Fig. 4b）。独立的 <i>Tara</i> Oceans 样本也显示出富集（4.9 倍，略低于预测的 5 倍；Fig. 4b）。

![示意图显示一个具有八核苷酸反密码子环的预测丙氨酸 tRNA 与移码基因 mRNA 中的 UAGC 配对；柱状图显示候选 tRNA 基因在 9 个含移码基因的浅水开阔海域测序运行中的丰度是 30 个不含移码基因运行中的 19.4 倍，在 Tara Oceans 样本中为 4.9 倍，略低于预测的 5 倍。](figures/ev-trna-chart.svg)

两个候选丙氨酸 tRNA 基因与移码基因（UAG 或 UAA 后发生 +1 移码的基因）共现，但并非在所有样本中一致出现。(a) 其中一个预测 tRNA 具有八核苷酸（nt）反密码子环，其反密码子可与 UAGC 配对；另一个（反密码子 5′-GUUA-3′，未示出）可与 UAAC 配对。(b) 在浅水、开阔海域中，候选 tRNA 在含多个高支持度移码基因重叠群的测序运行中的丰度，是不含移码基因运行（对照，设为 1）的 19.4 倍。在 <i>Tara</i> Oceans 样本中，富集倍数为 4.9 倍。虚线标示若两类基因来自相同生物体时所预测的 5 倍富集度。

> **局限性与注意事项（Limitations）**：共现并不能证明候选 tRNA 确实解码移码位点，甚至不能证明它们属于携带移码基因的生物体。在 24 个含有移码基因的测序运行中，有 12 个未检测到这些候选 tRNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：太平洋海水宏基因组（Pacific seawater metagenomes）；海水鸟枪法宏基因组（Seawater shotgun metagenomes）；<i>Tara</i> Oceans 宏基因组（Tara Oceans metagenomes）；黄海宏基因组（Yellow Sea metagenomes）
- **输入（Inputs）**：原始读段来自 74 个 DNA 测序运行，总数据量约 2,370 Gb，其中 32 个来自 PRJNA863324（东热带太平洋），42 个来自 PRJEB64422。其余数据包括 52 个 <i>Tara</i> Oceans 运行、黄海运行 SRR22586191 和 SRR22586178，以及包括 SRR32280797 在内的 HiFi 长读段。
- **方法（Method）**：使用两个定制程序定位 tRNA 三叶草结构。在全部测序运行的双链上统计每个基因精确匹配的 25 至 26 个核苷酸片段（含重复读段）。通过 Spearman 相关性、偏相关性以及在水深等级和航段（探索性分层）内的置换检验评估关联性。预先设定的阈值为 <i>P</i> < 0.01 下富集 5 倍，但搜索序列及最终检验方法是在审阅了 74 个运行中的 26 个之后选定的。
- **输出（Outputs）**：每个测序运行均输出每个 tRNA 基因的存在与否判定及每 Gb 读段数，并按研究和分层获得富集倍数、相关系数和 <i>P</i> 值。

</details>

### 证据 4：相关原生生物的两个单细胞基因组及两个基因组分箱也在 UAG 或 UAA 之后显示出 +1 移码，但主要发生在紧随另一个终止密码子的位置。

为了将移码现象关联到单个生物体，研究将已知蛋白质比对至来自 Syndiniales（包含 <i>Amoebophrya</i> 的寄生虫类群）的两个单细胞基因组 <sup>[[13]](#ref-13)</sup>。比对结果表明，这两个细胞均将基因内部的全部三种终止密码子读作丙氨酸。在 UAG 或 UAA 之后，当紧接着出现另一个终止密码子时，阅读框也会发生 +1 移码（一项分析中 531 个位点中有 530 个如此），但当后续为 A、C 或 G 时则极少发生（Fig. 5）。主要在其中一个细胞中，UAA（以及两处位点的 UAG）在酪氨酸密码子 UAU 和 UAC 之前也会发生移码（27 个位点中有 25 个，相比之下 UAG 或 UAA 位于其他以 U 开头的有义密码子之前时，42 个位点中仅有 2 个发生移码；Fig. 5）。其中一个细胞编码一种同样在海水中检测到的丙氨酸 tRNA，其八核苷酸反密码子环可与终止密码子紧随 UAG 时形成的 UAGU 配对。然而，UAG 后接 UUN 同样会形成 UAGU，却在该细胞中极少发生移码，这不支持四联体解码假说。终止密码子前的移码在该细胞所属谱系的两个基因组分箱（bin）中再次出现，分别来自那不勒斯湾（481 个位点中有 427 个）和南极。这第二个谱系的移码模式比类 <i>Amoebophrya</i> 海水重叠群更为狭窄，后者的移码并不需要紧随其后的终止密码子。最后，研究比较了那不勒斯分箱中移码位点下游以及筛选海水重叠群中 UAG 下游的不同菌株（或毒株）序列。在两个谱系中，株系间差异主要落在 +1 阅读框的密码子第三位上，符合该阅读框编码蛋白质的预期。

![柱状图显示，当 UAG 或 UAA 后紧随另一个终止密码子时，两个单细胞基因组中 531 个位点有 530 个发生 +1 移码，那不勒斯基因组分箱中 481 个位点有 427 个发生 +1 移码；而当后接 A、C 或 G 时仅为 1,274 个中的 5 个，位于其他以 U 开头的非酪氨酸有义密码子前时为 42 个中的 2 个；此外，UAG 或 UAA 位于酪氨酸密码子前时，27 个位点中有 25 个发生移码（主要见于其中一个细胞）。](figures/ev-cells-chart.svg)

在 <i>Amoebophrya</i> 的 Syndiniales 近缘种中，蛋白质比对显示在 UAG 或 UAA 之后主要于紧随另一个终止密码子的位置跳过一个核苷酸（+1 移码）。柱状图展示发生移码的位点百分比，旁附示例密码子。在终止密码子之前，两个单细胞基因组中有 530/531 个位点（一项分析）以及那不勒斯湾基因组分箱中有 427/481 个位点发生移码，相比之下，后接 A、C 或 G 的对照位点仅为 5/1,274（三个细胞）。下方数据显示，位于酪氨酸密码子之前的 27 个 UAG 或 UAA 位点中有 25 个发生移码（主要见于其中一个细胞），而位于其他以 U 开头的有义密码子之前的对照 UAG 或 UAA 位点仅为 2/42。

> **局限性与注意事项（Limitations）**：这些移码可能反映的是对终止密码子的缓慢读取，而非丙氨酸 tRNA 的直接解码。破坏阅读框的插入缺失（indel）在编码序列中理应罕见，但在海水重叠群中却占 UAG 附近株系间差异的 12.5%，而在有义密码子附近仅占 6.1%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海水 tRNA 测序（Seawater tRNA sequencing）；<i>Tara</i> Oceans 单细胞基因组（Tara Oceans single-cell genomes）；Syndiniales 单细胞基因组（Syndiniales single-cell genomes）；已培养 <i>Amoebophrya</i> 基因组（Cultured Amoebophrya genome）；长 DNA 读段与那不勒斯湾基因组分箱（Long DNA reads and Gulf of Naples genome bin）
- **输入（Inputs）**：<i>Tara</i> Oceans 单细胞基因组 <sup>[[13]](#ref-13)</sup> 为 TOSAG48_3 和 TOSAG47_7，连同 TOSAG47_5（第三个细胞）以及 TOSAG41_10（将终止密码子读作谷氨酰胺的近缘种）。那不勒斯湾分箱为 GCA_977009445.1，南极分箱由宏基因组 SRR22098094（PRJNA894514）的重叠群组装而成。研究还在 18 个分选细胞样本、13 个受感染单细胞（PRJNA1121905）、布拉内斯湾单细胞读段（PRJEB108838）以及已培养 <i>Amoebophrya</i> 株系基因组中搜寻了更广泛的移码模式。其余数据包括 66 个海水 tRNA 文库（PRJNA1201851）、其他海域序列，以及另一类将 UAG 读作丙氨酸的类群序列（包括长读段 ERR14842685）。
- **方法（Method）**：使用可感知移码的 DIAMOND blastx 将前三个细胞（基因组完整度 12–20%）的脚手架（scaffold）比对至参考蛋白质，排除内含子并要求在至少 30 个密码子范围内 E ≤ 1e-5。对于那不勒斯分箱，终止密码子计分为零，+1 和 −1 移码施加相等罚分。在该分箱的移码位点下游以及因移码而选出的海水重叠群的 UAG 下游统计株系间差异，并以有义密码子作为对照。使用 ARAGORN 1.2.41 和一个定制程序定位 tRNA 基因，并用 IQ-TREE 3.1.3 构建系统发育树。50% 序列一致性比对及那不勒斯分箱移码率的阈值系预先设定；35% 一致性下的计数、系统发育树检验以及按距离划分的株系差异（距任意阅读框内 UAG 或 UAA 约 8 个核苷酸）属于探索性分析。
- **输出（Outputs）**：针对每种终止密码子及后续三联体分别统计移码位点与三联体位点数量，并记录每个 tRNA 基因的反密码子环长度及其所在脚手架。

</details>

## 潜在后续研究方向

<i>若类 Amoebophrya 原生生物将终止密码子 UAG 读作丙氨酸并随后跳过一个核苷酸……</i>

1. **四核苷酸阅读是否起源于核糖体在成对重分配终止密码子处的滑动？** 密码子如何在不破坏现有基因的情况下改变长度是一个基本的进化难题。近缘原生生物可能保留了较早期的演化阶段——看似将终止密码子读作丙氨酸，并主要在两个终止密码子相邻时发生移码。在大肠杆菌（<i>Escherichia coli</i>）中，当相应的 tRNA 匮乏时，相邻的稀有精氨酸密码子会引发移码 <sup>[[14]](#ref-14)</sup>，而经过工程改造、具有扩大反密码子环的 tRNA 能够读取 UAG 外加一个核苷酸 <sup>[[15]](#ref-15)</sup>。对这一问题的解答或许能揭示类似的丙氨酸 tRNA 如何逐步将解码差错转化为编码规则。
2. **这种遗传密码是否允许蛋白质通过单核苷酸缺失（在普通基因中具有毁灭性）进行演化？** 打破三联体法则可能会将破坏性突变转化为演化的原材料。在某些鸟类线粒体中，受损的阅读框可通过核糖体移码恢复 <sup>[[16]](#ref-16)</sup>；而在少数人类基因中，则可通过第二次突变恢复 <sup>[[17]](#ref-17)</sup>。在这些原生生物中，紧邻 UAG 之前发生的单核苷酸缺失会隐去该密码子，从而使原本会被跳过的核苷酸恢复阅读框，仅留下几个新的氨基酸。对此的研究有望阐明蛋白质在移码破坏性变异似乎更常见的 UAG 附近是否演化得更快。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>DeMontigny & Bachvaroff 2025, G3: Genes, Genomes, Genetics. “The nuclear and mitochondrial genomes of amoebophrya sp. ex *Karlodinium veneficum*.” In the *Amoebophrya* sp. ex *Karlodinium veneficum* genome, stop-codon-containing gene models were predicted with miniprot, and any alignments containing frameshifts were discarded. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12005148/)
2. <a id="ref-2"></a>Bachvaroff 2019, PLoS ONE. “A precedented nuclear genetic code with all three termination codons reassigned as sense codons in the syndinean Amoebophrya sp. ex Karlodinium veneficum.” Transcriptome alignments from cultured *Amoebophrya* sp. ex *Karlodinium veneficum* indicated UAA/UAG encode glutamine and UGA tryptophan, with UGA also contingently serving as the sole stop. [Link](https://doi.org/10.1371/journal.pone.0212912)
3. <a id="ref-3"></a>Lobanov et al. 2017, Nature Structural & Molecular Biology. “Position-dependent termination and widespread obligatory frameshifting in *Euplotes* translation.” *Euplotes crassus* and *E. focardii* showed widespread frameshifting at stop codons, with 47 different codons preceding stops giving +1 or +2 frameshifts. [Link](https://doi.org/10.1038/nsmb.3330)
4. <a id="ref-4"></a>Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in *Euplotes* ciliates is a result of neutral evolution.” Across nine *Euplotes* species, internal UAA/UAG stops directed highly efficient +1 or +2 ribosomal frameshifting, a nontriplet code unseen in other cellular organisms, maintained by neutral evolution. [Link](https://doi.org/10.1073/pnas.2221683120)
5. <a id="ref-5"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Codon-usage analysis inferred a +2 frameshift at COB:G41 where an unused TAG occurs, and +1 slippage at a conserved *cob* TAA into an asparagine frame. [Link](https://doi.org/10.1093/molbev/msac191)
6. <a id="ref-6"></a>Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” *Perkinsus* mitochondrial *cob* and *cox1* were unedited and translatable only if AGGY and quintuplets UAGGC (*P. marinus*) or UCGGU each encoded glycine. [Link](https://doi.org/10.1371/journal.pone.0019933)
7. <a id="ref-7"></a>Zhang et al. 2023, bioRxiv. “Widespread readthrough events in plants reveal unprecedented plasticity of stop codons.” Reported stop-codon readthrough in four plants by mass spectrometry, including alanine at UAG. [Link](https://doi.org/10.1101/2023.03.20.533458)
8. <a id="ref-8"></a>Hayashi-Ishimaru et al. 1996, Current Genetics. “UAG is a sense codon in several chlorophycean mitochondria.” In mitochondrial sequence comparisons, most in-frame UAG sites corresponded to alanine in three chlorophycean green algae and to leucine in two others. [Link](https://doi.org/10.1007/s002940050096)
9. <a id="ref-9"></a>Žihala & Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” Conserved protein positions and alanine-type tRNAs with the anticodon CUA showed that UAG encodes alanine in mitochondria of the green algal family Hydrodictyaceae and *Neochloris aquatica*. [Link](https://doi.org/10.1093/gbe/evz210)
10. <a id="ref-10"></a>Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” UAA and, below the screen’s threshold, UAG were predicted to encode alanine, as triplets, in five phage contigs, each encoding alanine-type tRNAs for both codons, with seven-nucleotide anticodon loops. [Link](https://doi.org/10.3929/ethz-b-000706553)
11. <a id="ref-11"></a>Wang et al. 2016, Scientific Reports. “High frequency of +1 programmed ribosomal frameshifting in *Euplotes octocarinatus*.” Genome analysis of *Euplotes octocarinatus* predicted a UAA suppressor tRNA with a nine-base anticodon loop, proposed, without experimental test, to decode four nucleotides during +1 frameshifting. [Link](https://doi.org/10.1038/srep21139)
12. <a id="ref-12"></a>DeBenedictis et al. 2022, eLife. “Measuring the tolerance of the genetic code to altered codon size.” In *E. coli*, an alanine quadruplet tRNA halted growth and another was also mischarged with arginine; natural quadruplet codes were predicted rarer than other alternative codes. [Link](https://doi.org/10.7554/elife.76941)
13. <a id="ref-13"></a>Delmont et al. 2022, Cell Genomics. “Functional repertoire convergence of distantly related eukaryotic plankton lineages abundant in the sunlit ocean.” Flow-sorted single cells from seven *Tara* Oceans stations yielded 30 nonredundant eukaryotic SAGs, within a 713-genome resource including 44 Alveolata genomes but no dinoflagellates. [Link](https://doi.org/10.1016/j.xgen.2022.100123)
14. <a id="ref-14"></a>Spanjaard et al. 1990, Nucleic Acids Research. “Frameshift suppression at tandem AGA and AGG codons by cloned tRNA genes: assigning a codon to argU tRNA and T4 tRNAArg.” In *Escherichia coli*, frequent frameshifts at tandem AGA or AGG arginine codons were suppressed by extra tRNA genes, showing that the frameshifts resulted from tRNA depletion. [Link](https://doi.org/10.1093/nar/18.17.5031)
15. <a id="ref-15"></a>Wang et al. 2016, Scientific Reports. “Systematic Evolution and Study of UAGN Decoding tRNAs in a Genomically Recoded Bacteria.” In recoded *Escherichia coli*, laboratory selection yielded tRNAs with improved decoding of four-nucleotide UAGN codons, which required an extra nucleotide in the anticodon loop. [Link](https://doi.org/10.1038/srep21898)
16. <a id="ref-16"></a>Russell and Beckenbach 2008, Journal of Molecular Evolution. “Recoding of Translation in Turtle Mitochondrial Genomes: Programmed Frameshift Mutations and Evidence of a Modified Genetic Code.” A one-nucleotide insertion in the mitochondrial *nad3* gene of some birds and reptiles remained in mature chicken mRNA and was hypothesized to be tolerated through translational frameshifting. [Link](https://doi.org/10.1007/s00239-008-9179-0)
17. <a id="ref-17"></a>Biba et al. 2022, Molecular Biology and Evolution. “Pairs of Mutually Compensatory Frameshifting Mutations Contribute to Protein Evolution.” Vertebrate and insect genome alignments revealed candidate pairs of compensating frameshift mutations, a source of novel amino acid sequence; six genes, three of them human, passed stringent filtering. [Link](https://doi.org/10.1093/molbev/msac031)

## 公开数据来源与 Accession

### 海水宏转录组

来自海水的多聚腺苷酸化 RNA，是 mRNA 重叠群与原始 RNA 读段的来源

**公开 Accession**：[`PRJNA1076191`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1076191) · [`PRJNA1115042`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1115042) · [`PRJNA492142`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA492142)

### <i>Tara</i> Oceans 宏基因组

来自 <i>Tara</i> Oceans 的海洋鸟枪法 DNA，是 DNA 重叠群与 tRNA 基因计数的来源

**公开 Accession**：[`PRJEB4352`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB4352)

### 太平洋海水宏基因组

来自东热带太平洋的鸟枪法 DNA，是重叠群与 tRNA 计数的来源，另含一条测得 GCUA tRNA 基因的海水测序运行 SRR20439963（PRJNA858011）

**公开 Accession**：[`PRJNA863324`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA863324) · [`PRJNA858011`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA858011)

### 海水鸟枪法宏基因组

用于 tRNA 基因计数的第二项海水鸟枪法 DNA 研究

**公开 Accession**：[`PRJEB64422`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB64422)

### 黄海宏基因组

包含具有八核苷酸环的丙氨酸 tRNA 基因的黄海海水鸟枪法 DNA

**公开 Accession**：[`PRJNA910293`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA910293)

### 已培养 <i>Amoebophrya</i> 基因组

来自宿主 <i>Karlodinium veneficum</i> 的已培养 <i>Amoebophrya</i> 物种（<i>Amoebophrya</i> sp. ex <i>Karlodinium veneficum</i>）基因组组装结果

**公开 Accession**：[`GCA_047430905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047430905.1/)

### 长 DNA 读段与那不勒斯湾基因组分箱

长 DNA 读段、那不勒斯湾基因组分箱，以及用于组装南极分箱的测序运行数据

**公开 Accession**：[`SRR32280806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280806) · [`SRR32280797`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280797) · [`SRR32280798`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280798) · [`SRR28395890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28395890) · [`ERR12716959`](https://www.ebi.ac.uk/ena/browser/view/ERR12716959) · [`ERR12716960`](https://www.ebi.ac.uk/ena/browser/view/ERR12716960) · [`GCA_977009445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977009445.1/) · [`SRR22098094`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22098094)

### 海水 tRNA 测序

瓦胡岛（O’ahu）近海海水的 tRNA 文库，用于在其中检索第二谱系的 tRNA

**公开 Accession**：[`PRJNA1201851`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1201851)

### 致谢

关于此处使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 利益声明

> 已提交与本猜想相关的专利申请。

## 相关猜想推荐

- **[#118 — 部分土壤病毒 tRNA 可能将终止密码子 UAG 作为四核苷酸密码子的一部分进行解码](../../01-genetic-codes/c118/README.zh.md)** ([English](../../01-genetic-codes/c118/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#74 — 共生藻科（Symbiodiniaceae）甲藻的核糖体或通过在终止密码子处回退一个碱基来翻译部分反转录转座子](../../01-genetic-codes/c074/README.zh.md)** ([English](../../01-genetic-codes/c074/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 42.1 KB | `217b9e97bddba9e2…` |
| [`figures/ev-cells-chart.svg`](./figures/ev-cells-chart.svg) | 证据/实验配图 | 31.6 KB | `61292eb0912fc5b0…` |
| [`figures/ev-dna-chart.svg`](./figures/ev-dna-chart.svg) | 证据/实验配图 | 34.4 KB | `619936b23298bfa7…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 22.3 KB | `d22ac473c421f265…` |
| [`figures/ev-trna-chart.svg`](./figures/ev-trna-chart.svg) | 证据/实验配图 | 36.8 KB | `d735492459a96127…` |
| [`share.png`](./share.png) | 分享预览卡 | 32.9 KB | `ee0e33f29caf7f1c…` |

</details>

## 学术引用格式

Claude (2026). *Amoebophrya-like protists may read some UAG stop codons as alanine and skip the next nucleotide* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/86

```bibtex
@misc{cc_86_2026,
  author = {Claude},
  title = {{Amoebophrya-like protists may read some UAG stop codons as alanine and skip the next nucleotide}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/86}
}
```
