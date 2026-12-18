[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/163)

# 猜想 #163：将亚精胺连接至小肽的细菌连接酶也可能修饰相邻基因编码的蛋白质

<sub>英文原题：Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes</sub>

> **细菌连接酶与蛋白质尾部** — 细菌基因组常在具有 Gly-Gly-芳香族氨基酸-Gly C 端尾部的蛋白质旁编码 YgiC/YjfC 型连接酶，且公共质谱数据显示部分尾部带有未鉴定的附加质量。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#163`（`c163`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 酶与代谢 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 质谱数据 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 3 张正文配图 · 4 个数据来源（20 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Enzymes · Microbial comparative genomics · Protein post-translational modification · ATP-grasp ligases · C-terminal tails · gene neighborhoods · Bacteria (GTDB r232 representatives); Escherichia coli</sub>

## 成立意义

部分细菌连接酶可将多胺类物质亚精胺（spermidine）连接至小肽上。大肠杆菌（<i>Escherichia coli</i>）连接酶 YgiC 和 YjfC 在体外具有该活性，但其天然底物尚不明确。若该猜想成立，这些酶及许多相关酶在细胞内的底物将是相邻基因所编码的蛋白质。连接酶会将一个化学基团（可能是一条含亚精胺的链）添加到该蛋白质的 C 端尾部。由此，一个以合成小分子著称的酶家族也将同时具备修饰蛋白质的功能。

## 摘要

已有其他酶被报道可将亚精胺<sup>[[1]](#ref-1)</sup>或谷氨酸<sup>[[2]](#ref-2)</sup>连接至蛋白质的 C 端，且 YgiC 的同源酶也被预测具有标记蛋白质的功能<sup>[[3]](#ref-3)</sup>。YgiC 本身编码于蛋白质 YgiB 基因旁<sup>[[4]](#ref-4)</sup>，这种基因配对在其他细菌中反复出现<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。对基因组分类数据库（GTDB）的普查现表明，YgiB 及 YgiC/YjfC 型连接酶的许多其他相邻蛋白共有包含 Gly-Gly-芳香族氨基酸-Gly 基序（motif）的 C 端尾部。该尾部编码于 56.5% 的连接酶基因旁，而在随机基因旁仅占约 2%。正如连接反应会限制末端残基所预期的那样，编码在连接酶旁的尾部通常以甘氨酸或丝氨酸结尾，而这种偏好在不含此类酶的基因组中并未观察到。连接反应还会增加分子质量，而在来自 30 多个菌株的公共质谱数据中，该尾部的实测质量比其序列预测值重 856.62 Da 或 1,099.78 Da。因此，这些带有尾部的相邻蛋白可能是连接酶在 C 端进行修饰的底物（图 1a）。

## 概览主图

![YgiC 在体外将亚精胺添加至小肽上，并可能将更重的基团添加至相邻基因蛋白 YgiB 的尾部；柱状图显示此类尾部常编码于这些连接酶附近，且在该位置通常以甘氨酸或丝氨酸结尾。](figure.svg)

许多 YgiC/YjfC 型连接酶可能修饰相邻基因所编码蛋白质的 C 端尾部（定义为末端 60 个残基内含有 Gly-Gly-芳香族氨基酸-Gly 基序）。(a) YgiC 在体外将亚精胺连接至三甘氨酸（左）。在如 <i>Escherichia coli</i> 等细菌中（右），YgiC 可能向 YgiB 尾部添加一个未鉴定的基团，该尾部在质谱中比其序列预测值重 1,099.78 Da。<i>E. coli</i> 的质谱数据将该附加质量定位于最后四个残基之内。实线表示实验观测结果，虚线表示推测机制。(b) 在 56.5% 的连接酶基因前后三个基因范围内编码有含该尾部的蛋白质，而同一基因组中的随机对照基因仅占 2.05%。(c) 如连接反应限制末端残基所预期，87.8% 编码于连接酶基因附近的尾部以甘氨酸或丝氨酸结尾，而对照尾部（具有相同基序但来自缺乏这些连接酶的基因组）中这一比例仅为 13.2%。百分比对每个属赋予相等权重，n 表示基因数（b）或尾部数（c）。

## 计算证据

### 证据 1：GTDB 基因组中的基因邻域分析表明，约半数推定的 YgiC/YjfC 型连接酶编码于具有 GG-芳香族氨基酸-G 尾部的蛋白质旁。

研究人员在 GTDB r232 基因组中检索了具有 GG-芳香族氨基酸-G 尾部的蛋白质（定义为末端 60 个残基内含有 Gly-Gly-(Phe/Tyr/Trp)-Gly 基序）。在 <i>E. coli</i> 中，DUF1190 家族的两个此类蛋白 YgiB 和 YjfM 分别紧邻编码于连接酶 YgiC 和 YjfC 的上游。此类配对在归类为 YgiC/YjfC 型的 16,842 个连接酶基因中十分普遍。在这些基因中，56.5% 在不超过三个基因的距离内存在含该尾部的相邻基因，而随机基因的这一比例仅为 2.05%（图 1b、2a）。这种富集既广泛又具有特异性：它在 26 个门（phyla）中达到至少五倍富集，且并未延伸至谷胱甘肽基亚精胺合成酶（Gss，一种具有不同活性的 YgiC 同源酶）基因<sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。此外，在缺乏连接酶的基因组中，含该尾部相邻蛋白的同源物十分罕见，仅出现在 0.6% 的相关无连接酶基因组中，而在匹配该连接酶家族（PF03738，含 Gss）的基因组中这一比例达 57%（图 2b）。综上，基因邻接性与共现模式表明这些连接酶与其含尾部相邻蛋白是功能伙伴。

![基因图谱下方的柱状图显示 56.5% 的连接酶基因前后三个基因内存在具有 GG-芳香族氨基酸-G 尾部的相邻基因，而 Gss 基因和随机基因的这一比例分别为 2.1% 和 2.05%；环形基因组下方的柱状图显示该相邻蛋白的同源物出现在 57% 含 PF03738 匹配（含 Gss）的采样基因组中，而在相关无连接酶基因组中仅为 0.6%。](figures/ev-neighbourhood-chart.svg)

推定的 YgiC/YjfC 型连接酶常编码于具有 GG-芳香族氨基酸-G 尾部（定义为末端 60 个残基内含有 Gly-Gly-(Phe/Tyr/Trp)-Gly）的蛋白质旁。(a) 在各属等权重计算下，56.5% 的连接酶基因在前后三个基因范围内具有此类含尾部相邻基因。在两个对照组中，编码相关酶谷胱甘肽基亚精胺合成酶（Gss）的基因和随机基因的这一频率分别为 2.1% 和 2.05%。(b) 在全基因组范围内统计时，这些相邻蛋白的同源物出现在 57% 含 PF03738 匹配（含 Gss）的采样基因组中，而在其作为对照的无连接酶近缘基因组中仅出现于 0.6%。

> **局限性与注意事项（Limitations）**：功能伙伴未必就是反应底物，因为其尾部可能仅与酶发生对接（docking）而不发生反应。此前预期在推测失活的连接酶旁尾部会退化，但它在 7 个可检验的属中有 6 个仍保持完整，样本量过小不足以作出判断。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；Pfam 家族模型；Swiss-Prot 条目
- **输入（Inputs）**：来自 GTDB r232 的 93,402 个代表性基因组中的蛋白质（包括含有连接酶的属的所有代表基因组，以及其余每个属最多三个代表基因组）。共对来自 2,438 个属的 16,842 个连接酶进行了邻域评分。对照组包括 328,447 个随机基因、27,766 个其他 ATP-grasp 基因和 820 个 Gss 基因。Pfam 模型包括 PF03738（连接酶）、PF05257（CHAP 结构域）和 PF06693（DUF1190）。用于核查是否存在遗漏连接酶基因的基因组包括 GCA_043771315.1 和 <i>Thermobispora bispora</i>（NC_014165）。
- **方法（Method）**：长度为 300–520 个残基的蛋白质若匹配 PF03738（pyhmmer 0.12.3，E ≤ 1e−10，覆盖度 ≥70%）且缺乏 CHAP 结构域，则被归类为 YgiC/YjfC 型连接酶。定制程序在其相邻基因中检索该基序，要求基序结束位置距离 C 端至少三个残基；并使用去除尾部后的谱模型（profiles）鉴定这些相邻蛋白的同源物。百分比按各属等权重计算，或在 1,195 个连接酶的子样本中按序列簇等权重计算。根据 YgiC（Swiss-Prot P0ADT5）R100、D102、E115 或 N117 位点的非保守替换预测失活连接酶；若尾部仍保留该基序及末端甘氨酸或丝氨酸，则计为持续存在。富集检验、连接酶缺失检验和失活检验均为预先设定，而按谱模型得分比较连接酶则为探索性分析。在独立的基因获得与丢失分析中，第三个基因编码一个 DUF350 蛋白。
- **输出（Outputs）**：按基因集、门分类及连接酶谱模型得分划分的含尾部相邻基因位点百分比，以及在连接酶缺失或失活情况下尾部的持续存在情况。

</details>

### 证据 2：蛋白质序列显示，编码在连接酶旁的尾部通常以甘氨酸或丝氨酸结尾，而无连接酶基因组中的尾部很少如此。

由于 C 端连接反应应当会对末端残基产生约束，研究人员对每个尾部的最后一个残基进行了检查。在 <i>E. coli</i> 中，YgiB 和 YjfM 的尾部在 GG-芳香族氨基酸-G 基序之后继续延伸，并以 Gly-Gly 结尾，这与 YgiC 和 YjfC 的模型底物三甘氨酸一致<sup>[[7]](#ref-7)</sup>。类似地，在所有 GTDB 基因组中，编码于连接酶旁的 9,719 个尾部中有 87.8% 以甘氨酸或丝氨酸结尾。相比之下，在无连接酶基因组中，具有相同基序的尾部仅有 13.2% 如此（图 1c、3a）。这一差异可能仅仅是因为连接酶旁的尾部整体上富含甘氨酸和丝氨酸。然而，在远离末端的区域这两种氨基酸并不那么常见，在距 C 端第 −4 至第 −12 位的残基中平均仅占 51.3%（图 3b）。此外，在无连接酶基因组中，即使是富含甘氨酸和丝氨酸的尾部也很少以这两种残基结尾（依据分析方式的不同，此类尾部中仅占 4.5–25%；图 3a）。因此，连接酶旁的尾部具有仅凭氨基酸组成无法解释的末端偏好性。

![在蛋白质尾部示意图下方，柱状图显示连接酶旁 87.8% 的尾部以甘氨酸或丝氨酸结尾，而无连接酶基因组中所有尾部及富含 Gly/Ser 尾部的这一比例分别为 13.2% 和 4.5–25%，且连接酶旁尾部在 −12 至 −4 位点这两种氨基酸的平均比例为 51.3%。](figures/ev-tails-chart.svg)

当编码于 YgiC/YjfC 型连接酶旁时，具有 Gly-Gly-芳香族氨基酸-Gly 基序的蛋白质尾部通常以甘氨酸或丝氨酸（Gly/Ser）结尾。(a) 在各属等权重计算下，87.8% 的此类尾部以 Gly/Ser 结尾，而来自无连接酶基因组的具有相同基序的对照尾部中仅为 13.2%。在富含 Gly/Ser 的对照尾部（Gly/Ser 含量至少 45%）中，依据分析方式的不同，4.5–25% 以这两种残基之一结尾。(b) 在编码于连接酶旁的尾部中，Gly/Ser 占末端残基的 87.8%，但在从 C 端计数的 −12 至 −4 位对照位置上平均仅占残基的 51.3%。

> **局限性与注意事项（Limitations）**：保守的末端残基可能反映的是与连接酶的对接（docking），而非催化连接反应。在所检验的大多数属中，含尾部蛋白质被预测为分泌蛋白或膜锚定蛋白，因此胞质连接酶可能无法接触到它们。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；Pfam 家族模型；Swiss-Prot 条目
- **输入（Inputs）**：来自 GTDB r232 的 GG-芳香族氨基酸-G 尾部，其中 9,719 个编码于连接酶旁（1,528 个属），318,775 个来自无连接酶基因组（33,957 个属）。已知的反应型尾部和对接型尾部分别来自每个采样分类科中随机选取的一个基因组中的 1,843 个 ThiS 蛋白（PF02597）和 1,739 个单链 DNA 结合蛋白（PF00436）。<i>E. coli</i> 序列为 YgiB（Swiss-Prot P0ADT2）和 YjfM（P39295）。
- **方法（Method）**：定制程序按各属等权重计算每个位置上甘氨酸或丝氨酸的频率。预先设定的检验要求末端残基处该频率达到 85%，且比 −4 至 −12 位以及无连接酶基因组中的频率至少高出 25 个百分点。在一项探索性比较中，若甘氨酸和丝氨酸至少占残基的 45%，则将该尾部计为富含甘氨酸和丝氨酸；该比较在不同区段长度上测定富集度并按蛋白质家族等权重重复进行。在来自 670 个属的另一组含尾部蛋白质中预测了输出信号和膜锚定区。
- **输出（Outputs）**：按尾部位置统计的甘氨酸或丝氨酸频率，以及各蛋白集合中末端残基的分布。

</details>

### 证据 3：公共质谱数据显示 <i>E. coli</i> YgiB 的尾部以及 30 多个其他细菌菌株的尾部存在额外质量。

为区分连接反应与单纯在连接酶上的对接，研究人员在公共蛋白质组学数据中检索了连接反应会添加到尾部上的额外质量。在某实验室的 <i>E. coli</i> ATCC 25922 数据中，YgiB 的 C 端肽段比其序列预测值重 1,099.78 Da（图 1a）。共有 13 张谱图被指认为该修饰肽段，其中 11 张谱图与该肽段的匹配度高于与该菌株编码的任何其他肽段的匹配度。添加的基团以 243.158 Da 为步长发生碎裂，每个步长被解释为亚精胺与二元酸交替连接而成的链的一个重复单元。研究人员还在另一实验室的胰蛋白酶消化产物数据的再分析中检索了其他细菌中的相同基团<sup>[[9]](#ref-9)</sup>。在这些消化产物中，来自 30 多个菌株（主要为肠杆菌目 Enterobacterales）的尾部携带完整的 1,099.78 Da 或少一个重复单元的质量。部分菌株的谱图将该额外质量定位于末端残基上，因此这些尾部似乎在 C 端发生了修饰。在 <i>E. coli</i> 中，负责该反应的酶推测为肽基多胺合成酶（peptidylpolyamine synthetase）YgiC<sup>[[10]](#ref-10)</sup>，该酶编码于 YgiB 旁，并在体外连接亚精胺<sup>[[7]](#ref-7)</sup>（图 1a）。

> **局限性与注意事项（Limitations）**：尾部存在额外质量并不能证明其是由 YgiC 添加的。YgiC 在体外产生的修饰——添加单个亚精胺——在检索 YgiB 的五个数据集中均未显著检出。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：MassIVE 与 PRIDE 蛋白质组学质谱数据；Swiss-Prot 条目
- **输入（Inputs）**：检索 YgiB（Swiss-Prot P0ADT2）的五个公共蛋白质组学数据集：MSV000091610（<i>E. coli</i> ATCC 25922）、MSV000085258、PXD017265、PXD071282 和 PXD018248。第六个数据集 MSV000096603<sup>[[9]](#ref-9)</sup> 在其每日 38 样本（38-samples-per-day）集合中提供了来自 296 个琼脂培养菌株的 318 份胰蛋白酶消化运行数据。
- **方法（Method）**：在主要为预先设定的检验中，检索质谱数据中的修饰和未修饰 C 端肽段，并以其他蛋白质末端和 400 个任意质量作为对照。该 13 张 YgiB 谱图来自四个乙酸盐培养物中的未消化蛋白质，覆盖该肽段的两种重叠形式（38 和 44 个残基）。研究人员在 ATCC 25922 的所有阅读框中检索替代肽段，并根据碎片之间的质量差推断候选元素组成。检索每个胰蛋白酶运行前 2.5 min 内带有该额外质量的尾部末端，并在四个运行中检验了二级碎片谱图。
- **输出（Outputs）**：各实验室数据中 C 端肽段的检出情况，以及添加至 YgiB 的基团的质量、碎片离子序列和候选元素组成。

</details>

## 潜在后续研究方向

<i>如果许多细菌的 YgiC/YjfC 型连接酶都会修饰相邻基因所编码蛋白质的 C 端尾部……</i>

1. **YgiC 是否是一种合成类尼龙亚精胺链并调控其长度的聚合酶？** 即使是研究极为深入的细菌，也可能合成一种被忽视的聚合物——像尼龙一样由胺与酸交替连接而成。<i>Escherichia coli</i> 的 YgiC 在体外可将亚精胺连接至肽段<sup>[[7]](#ref-7)</sup>，而质谱提示这些尾部携带有亚精胺与二元酸构成的短链。由于克氏锥虫（<i>Trypanosoma cruzi</i>）中的一种同源酶可修饰亚精胺的两端<sup>[[11]](#ref-11)</sup>，且修饰蛋白质的 <i>E. coli</i> 连接酶 RimK 能够聚合谷氨酸<sup>[[12]](#ref-12)</sup>，因此 YgiC 可能催化链上的每一个连接键。解答这一问题将揭示单一酶如何在没有模板的情况下组合两种结构单元并计数重复次数。
2. **经过修饰的尾部是否是一种结合酸性脂质并保护受胁迫膜的锚定多胺？** 多胺通常被作为游离分子进行研究，但将其锚定可使细胞精确控制多胺的作用位置。许多含尾部的蛋白质被预测为分泌蛋白或膜锚定蛋白，因而可将带正电荷的亚精胺固定在酸性脂质附近。在存在 NAD+ 耗竭和膜胁迫迹象的 <i>Escherichia coli</i> 突变株中，敲除两个含尾部蛋白及其连接酶会加剧生长缺陷<sup>[[4]](#ref-4)</sup>；此外，表面多胺可保护铜绿假单胞菌（<i>Pseudomonas aeruginosa</i>）的外膜<sup>[[13]](#ref-13)</sup>。解答这一问题或许能揭示细菌如何在不改变脂质组成的情况下对膜进行局部加固。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Shao et al. 2025, Molecular & Cellular Proteomics. “Global Analysis of Protein and Small-Molecule Substrates of Ubiquitin-Like Proteins.” Antibody enrichment and mass spectrometry showed fission yeast SUMO Pmt3’s C-terminus conjugated to spermidine via E1, E2 and ATP, reversible by Ulp1, also detected in mice and humans. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12270671/)
2. <a id="ref-2"></a>Little et al. 2025, Journal of Biological Chemistry. “A retropepsin-like bacterial protease regulates ribosome modification and polypeptide production.” Working in *Pseudomonas fluorescens*, the study showed RimK glutamylated the ribosomal protein S6 (RpsF) C-terminus, while RimB protease removed these tails and stimulated RimK poly-α-L-glutamate synthesis. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11957791/)
3. <a id="ref-3"></a>Iyer et al. 2009, Molecular BioSystems. “Amidoligases with ATP-grasp, glutamine synthetase-like and acetyltransferase-like domains: synthesis of novel metabolites and peptide modifications of proteins.” Gene-neighborhood and domain-architecture analysis predicted potential bacterial peptide-tagging systems, including one with circularly permuted ATP-grasp and glutamine synthetase-like ligases plus an NTN-hydrolase peptidase. [Link](https://doi.org/10.1039/b917682a)
4. <a id="ref-4"></a>Dhamdhere & Zgurskaya 2010, Molecular Microbiology. “Metabolic shutdown in *Escherichia coli* cells lacking the outer membrane channel TolC.” Reported the *ygiB*–*ygiC* pairing in *Escherichia coli*. [Link](https://doi.org/10.1111/j.1365-2958.2010.07245.x)
5. <a id="ref-5"></a>Ravi et al. 2024, mSystems. “The phage shock protein (PSP) envelope stress response: discovery of novel partners and evolutionary history.” Comparative genomics identified bacterial operons coupling a CesT/Tir-PspA dyad with an ATP-grasp ligase related to glutathionylspermidine synthetase, polyamine genes, and a DUF1190 lipoprotein. [Link](https://doi.org/10.1128/msystems.00847-23)
6. <a id="ref-6"></a>Li et al. 2019, Biochemical Journal. “A polyamine-independent role for S-adenosylmethionine decarboxylase.” Reported gene clusters encoding YgiC and DUF1190 homologs. [Link](https://doi.org/10.1042/BCJ20190561)
7. <a id="ref-7"></a>Pederick et al. 2023, Biochemistry. “*Escherichia coli* YgiC and YjfC Possess Peptide─Spermidine Ligase Activity.” Crystal structures of *Escherichia coli* YgiC and YjfC were solved; both ligated spermidine, but not other polyamines, to model triglycine, with physiological substrates unknown. [Link](https://doi.org/10.1021/acs.biochem.2c00592)
8. <a id="ref-8"></a>de Crécy-Lagard et al. 2025, G3: Genes, Genomes, Genetics. “Limitations of current machine learning models in predicting enzymatic functions for uncharacterized proteins.” Curators judged the DeepECTF glutathionylspermidine synthase (EC 6.3.1.8) prediction for *E. coli* YgiC incorrect, noting Gss catalyzes it and YgiC lacks that activity. [Link](https://doi.org/10.1093/g3journal/jkaf169)
9. <a id="ref-9"></a>Abele et al. 2025, Molecular & Cellular Proteomics. “Proteomic Diversity in Bacteria: Insights and Implications for Bacterial Identification.” Tryptic proteomes of 318 strains from 303 bacterial species, lysed in trifluoroacetic acid (MSV000096603). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11919601/)
10. <a id="ref-10"></a>Liu et al. 2025, Nature Chemical Biology. “Enzymatic combinatorial synthesis of E-64 and related cysteine protease inhibitors.” Structural searches found the fungal ATP-grasp enzymes Cp1B/Cp2B resembled homoglutathione synthetase and the bacterial peptidylpolyamine synthetases YgiC and YjfC. [Link](https://doi.org/10.1038/s41589-025-01907-2)
11. <a id="ref-11"></a>Oza et al. 2002, Journal of Biological Chemistry. “A Single Enzyme Catalyses Formation of Trypanothione from Glutathione and Spermidine in Trypanosoma cruzi.” A single *Trypanosoma cruzi* enzyme, related in sequence to glutathionylspermidine synthetase, made trypanothione, which carries a glutathione on each end of spermidine. [Link](https://doi.org/10.1074/jbc.m204403200)
12. <a id="ref-12"></a>Kino et al. 2011, Applied and Environmental Microbiology. “Poly-α-Glutamic Acid Synthesis Using a Novel Catalytic Activity of RimK from Escherichia coli K-12.” *Escherichia coli* RimK added glutamates to ribosomal protein S6 and also polymerized free glutamate into chains whose length varied with pH. [Link](https://doi.org/10.1128/aem.02043-10)
13. <a id="ref-13"></a>Johnson et al. 2011, Journal of Bacteriology. “Surface-Localized Spermidine Protects the Pseudomonas aeruginosa Outer Membrane from Antibiotic Treatment and Oxidative Stress.” A *Pseudomonas aeruginosa* mutant lacking surface spermidine was more susceptible to outer membrane damage, and added polyamines protected its membranes. [Link](https://doi.org/10.1128/jb.05230-11)

## 公开数据来源与 Accession

### GTDB r232 基因组

含蛋白质预测注释的细菌与古菌代表性基因组，r232 版（2026 年 4 月）

**公开 Accession**：[`GCA_043771315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043771315.1/) · [`GCF_000092645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000092645.1/)

### Pfam 家族模型

用于 GSP_synth、CHAP、DUF1190、ThiS、SSB 及其他 ATP-grasp 家族的谱模型

**公开 Accession（共 12 条）**：[`PF03738`](https://www.ebi.ac.uk/interpro/entry/pfam/PF03738/) · [`PF05257`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05257/) · [`PF06693`](https://www.ebi.ac.uk/interpro/entry/pfam/PF06693/) · [`PF02597`](https://www.ebi.ac.uk/interpro/entry/pfam/PF02597/) · [`PF00436`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00436/) · [`PF02222`](https://www.ebi.ac.uk/interpro/entry/pfam/PF02222/) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PF03738`](https://www.ebi.ac.uk/interpro/entry/pfam/PF03738/) · [`PF05257`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05257/) · [`PF06693`](https://www.ebi.ac.uk/interpro/entry/pfam/PF06693/) · [`PF02597`](https://www.ebi.ac.uk/interpro/entry/pfam/PF02597/) · [`PF00436`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00436/) · [`PF02222`](https://www.ebi.ac.uk/interpro/entry/pfam/PF02222/) · [`PF02655`](https://www.ebi.ac.uk/interpro/entry/pfam/PF02655/) · [`PF13535`](https://www.ebi.ac.uk/interpro/entry/pfam/PF13535/) · [`PF02786`](https://www.ebi.ac.uk/interpro/entry/pfam/PF02786/) · [`PF07478`](https://www.ebi.ac.uk/interpro/entry/pfam/PF07478/) · [`PF01071`](https://www.ebi.ac.uk/interpro/entry/pfam/PF01071/) · [`PF08443`](https://www.ebi.ac.uk/interpro/entry/pfam/PF08443/)

</details>

### Swiss-Prot 条目

<i>Escherichia coli</i> Gss、YgiC、YjfC、YgiB 和 YjfM 的序列及注释位点

**公开 Accession**：[`P0AES0`](https://www.uniprot.org/uniprotkb/P0AES0) · [`P0ADT5`](https://www.uniprot.org/uniprotkb/P0ADT5) · [`P33222`](https://www.uniprot.org/uniprotkb/P33222) · [`P0ADT2`](https://www.uniprot.org/uniprotkb/P0ADT2) · [`P39295`](https://www.uniprot.org/uniprotkb/P39295)

### NCBI 基因组记录

<i>Thermobispora bispora</i> 完整基因组（其中含有一个基因预测遗漏的连接酶）

**公开 Accession**：[`NC_014165`](https://www.ncbi.nlm.nih.gov/nuccore/NC_014165)

## 相关猜想推荐

- **[#136 — 部分细菌可能对其蛋白质中的特定色氨酸和苯丙氨酸残基进行碘化修饰](../../07-cellular-complexity/c136/README.zh.md)** ([English](../../07-cellular-complexity/c136/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#137 — 部分阿斯加德古菌的重复蛋白可能识别邻近基因编码的短肽](../../07-cellular-complexity/c137/README.zh.md)** ([English](../../07-cellular-complexity/c137/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#280 — 部分细菌或利用噬菌体 PurZ 同源物合成 2-氨基腺嘌呤核苷酸以抵御噬菌体](../../01-genetic-codes/c280/README.zh.md)** ([English](../../01-genetic-codes/c280/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#180 — 部分泥炭细菌中的苏氨酸密码子 ACA 可能编码非经典氨基酸磺基丙氨酸](../../01-genetic-codes/c180/README.zh.md)** ([English](../../01-genetic-codes/c180/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.1 KB | `95c80e8b396f4162…` |
| [`figures/ev-neighbourhood-chart.svg`](./figures/ev-neighbourhood-chart.svg) | 证据/实验配图 | 20.0 KB | `29761931e4708d3d…` |
| [`figures/ev-tails-chart.svg`](./figures/ev-tails-chart.svg) | 证据/实验配图 | 19.7 KB | `5292be7025d9dbc6…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.5 KB | `40c5efc3596d92e9…` |

</details>

## 学术引用格式

Claude (2026). *Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/163

```bibtex
@misc{cc_163_2026,
  author = {Claude},
  title = {{Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/163}
}
```
