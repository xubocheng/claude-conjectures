[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/161)

# 猜想 #161：来自海岸泥沙的未培养谱系 X11 可能分支于阿斯加德古菌与真核生物之间

<sub>英文原题：X11, an uncultured lineage from coastal mud, may branch between Asgard archaea and eukaryotes</sub>

> **介于古菌与真核生物之间** — X11 的核糖体 RNA 在结构上属于古菌型，但在大多数分析中，其序列均以微弱优势将该谱系置于所有真核生物的姐妹群位置。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#161`（`c161`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea), 原生生物与藻类 (Protists and algae) |
| **研究主题** | 细胞器与共生 |
| **数据模态** | 微生物, 进化, 基因与 RNA, RNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 3 张正文配图 · 6 个数据来源（14 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Eukaryote origins · Ribosomes · Phylogenetics · Cell evolution · Origin of eukaryotes · Asgard archaea · Environmental RNA · X11, an uncultured lineage of warm coastal mud</sub>

## 验证进展与结果

**正在检验**（<i>由</i> Anthropic 进行）

## 成立意义

阿斯加德古菌是已知与真核生物亲缘关系最近的类群，但它们缺乏最后真核生物共同祖先（last eukaryotic common ancestor）业已具备的细胞核与线粒体。由于目前尚无已知现生谱系在这两类细胞之间的演化路径上分化出来，两者之间的演替步骤只能依赖推断。若本猜想成立，来自海岸泥沙的未培养谱系 X11 就将是这样一个演化分支。对其开展研究有望揭示复杂细胞的哪些特征最先出现。

## 摘要

在系统发育基因组学树中，通向真核生物的分支（即真核主干，eukaryote stem）连接于阿斯加德古菌 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup> 内部或紧邻海姆达尔古菌纲（Heimdallarchaeia）<sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。此类系统发育树依赖于基因组数据，而环境核糖体 RNA（rRNA）研究已经揭示了更多深层谱系，包括推定的阿斯加德古菌近缘类群 <sup>[[5]](#ref-5)</sup> 以及新型真核生物，其中两个谱系（NL5 和 NL11）在其所处调查的参考树中分支于所有真核生物序列之外 <sup>[[6]](#ref-6)</sup>。如今，基于海岸泥沙宏转录组中拼接的 16S 与 23S rRNA 构建的系统发育树将 X11 置于真核主干之上（图 1a）。即便采用允许位点特异性碱基偏好以及与真核生物发生趋同演化的模型，大多数分析仍倾向于该位置而非古菌内部的最佳位置。但这一优势十分微弱，仅为 11–22 个对数似然单位（在独立重分析的不同系统发育树与比对方案中为 −3 至 24；图 1b）。海岸泥沙中还存在丰度与 X11 rRNA 协同变化的 mRNA，且这些 mRNA 编码的膜蛋白同样支持真核主干位置。因此，X11 可能在真核谱系与阿斯加德古菌分歧之后、但早于最后真核生物共同祖先之前便已分化出来。

## 概览主图

![一棵在阿斯加德古菌与真核生物之间无侧枝的基因组树，并列一棵 rRNA 系统发育树，后者中一条虚线分支从真核主干伸向仅通过 16S 和 23S rRNA 获知的未知细胞 X11；下方柱状图显示 X11 的 rRNA 支持真核主干（在建模趋同演化后优势微弱），且共现的膜蛋白同样支持真核主干。](figure.svg)

来自海岸泥沙的未培养谱系 X11 可能分支于真核主干（即通向最后真核生物共同祖先的分支）。(a) 简化系统发育树区分了实际观测到的 X11 核糖体 RNA（rRNA，实线）与推测的细胞及分支（虚线）。常规基因组树在真核主干上没有已知侧枝。阿斯加德古菌不具有细胞核。(b) 柱状图展示真核主干相对于最佳古菌位置的对数似然优势（0 表示无偏好），柱端标示数值范围。在标准模型下，X11 rRNA 得分为 94–105 个单位，而已知阿斯加德古菌（对照）至多为 4.6（在第二套分类单元集合中为 21，而该集合中 X11 得分为 95）。一旦对与真核生物的趋同演化进行建模，优势便显著收窄：在均允许位点特异性碱基偏好的情况下，X11 在主分析中得分为 11–22，在独立重分析中为 −3 至 24；而在不包含此类碱基偏好的低检验效能测试中得分为 2–5。(c) 候选蛋白（16 个片段）由来源不明但与 X11 rRNA 协同变化的 mRNA 编码。在建模趋同演化后，这些蛋白得分为 54–68 个单位，而模拟古菌（对照）至多为 6。膜蛋白子集（来自 4 种蛋白的 6 个片段，包括 3 种膜蛋白和 1 个可溶性亚基）得分为 52–63，而核糖体蛋白子集（7 种蛋白）得分为缺乏定论的 6–7。

## 计算证据

### 证据 1：核糖体 RNA 系统发育树将 X11 置于真核主干上作为所有真核生物的姐妹群，但在对趋同演化建模后该优势十分微弱。

分别组装得到的 X11 16S 和 23S rRNA 在结构上属于古菌型，且其 23S 似乎呈环状，这与古菌一致而不同于真核生物 <sup>[[7]](#ref-7)</sup>。然而，在包含 58 个阿斯加德古菌的系统发育树中，拼接后的 rRNA 落在所有阿斯加德支系之外，并与真核生物聚为一支（自展支持率为 100%；图 2a）。标准通用时间可逆（GTR）模型支持真核主干而非最佳古菌位置的优势为 94–105 个对数似然单位；相比之下，在该分类单元集合中受试的已知阿斯加德古菌优势至多为 4.6 个单位（出现在其中一套比对方案中、一条污染序列被移除之前），而在下文所述的第二套集合中，古菌对照的优势最高为 21 个单位，X11 的优势则为 95 个单位（图 1b、2b）。然而，深层系统发育位置取决于模型拟合度 <sup>[[1]](#ref-1)</sup>，若某古菌的 rRNA 趋同演化至与真核生物相似，它就可能被吸引至真核主干。因此，研究人员在第二套分类单元集合中对这种趋同演化进行了显式建模。在 GTR 模型下，X11 的优势随后降至 2–5 个单位，但该检验缺乏统计效能，因为即便模拟的真核主干谱系也仅表现出微弱优势。在允许位点间碱基偏好发生变化的位点特征谱（site-profile）模型下，X11 仍保持 11–22 个单位的优势（图 2b）。在这些模型下的主分析中，没有任何模拟古菌能达到这一优势，60 个真实古菌的得分至多为 1.3 个单位。因此，位点特征谱模型仍然支持真核主干位置，尽管优势微弱。

![一棵展示 X11 连接于真核主干或古菌的系统发育树旁，柱状图显示在标准模型下 X11 对真核主干的支持度为 94–105 个对数似然单位（阿斯加德古菌至多为 4.6，或在第二套分类单元集合中为 21）；但在对趋同演化建模后，GTR 模型下为 2–5，位点特征谱模型下为 11–22（60 个古菌至多为 1.3）。](figures/ev-rrna-chart.svg)

谱系 X11 的核糖体 RNA 支持真核主干（即通向真核生物的分支），但在对与真核生物的趋同演化进行建模后，这种支持十分微弱。(a) 系统发育树展示了两个候选位置及通用时间可逆（GTR）模型的自展支持率。(b) 柱状图展示了以已知古菌为对照时，真核主干相对于最佳古菌位置的优势。X11 在标准 GTR 模型下得分为 94–105 个对数似然单位。在第二套分类单元集合中对趋同演化建模后，其在允许位点特异性碱基偏好的位点特征谱模型下得分为 11–22，在 GTR 模型下得分为 2–5。与 60 个真实古菌的比较在形式上无效，因为其阳性对照（较弱的人工趋同）未能被检出。

> **局限性与注意事项（Limitations）**：X11 可能是一种快速演化的古菌，其 rRNA 发生了系统发育定位错误，正如此前其他环境 rRNA 所出现过的情况 <sup>[[8]](#ref-8),[[9]](#ref-9),[[10]](#ref-10)</sup>。一项独立重分析发现其对真核主干的支持并不一致，且部分模拟古菌的得分与 X11 相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：香港海草床 RNA；GTDB release 232；Rfam 15 rRNA 模型
- **输入（Inputs）**：利用定制程序从 SRA 测序运行 SRR35786808 和 SRR35786807 的公开读段中组装得到的 X11 16S 与 23S 重叠群（contigs）。包含 127 和 128 条序列的比对数据集，其中含有来自 GTDB release 232 的 58 个阿斯加德古菌（含 4 个 Hodarchaeales）以及来自 PDB 和 PR2 v5 的真核生物序列。用于趋同演化模型的第二套数据集包含 126 个分类单元（43 个阿斯加德古菌）。作为对照，选取了具有长枝特征的 60 个真实古菌（24 个阿斯加德古菌和 36 个 DPANN 古菌；59 条不同 rRNA）。Rfam 15 协方差模型 RF01959、RF02540、RF01960 和 RF02543。
- **方法（Method）**：使用 Infernal 将序列比对至古菌和真核生物协方差模型，并使用 IQ-TREE 构建系统发育树（GTR+F+R5，1,000 次超快自展检验）。定制程序对系统发育放置位置进行评分，采用 12 特征谱混合模型替代 CAT-GTR，并拟合了允许 X11 与真核主干共享演化速率和碱基偏好变化的趋同演化模型。对照古菌在移除其近缘类群的情况下进行放置，DPANN 对照则在其中一种趋同演化模型下进行拟合。通过将真核生物碱基替换入阿斯加德古菌 rRNA（3,187 列中的 125–187 列）构建强人工趋同序列，并以一半的替换强度作为阳性对照。放置检验、模拟检验与片段检验的标准均预先设定，而参数最丰富的趋同演化模型属于探索性分析。
- **输出（Outputs）**：各模型与比对方案下 X11、对照及模拟序列的分支支持率与对数似然优势；单个 rRNA 片段的优势值以及组装连接位点的读段覆盖度。

</details>

### 证据 2：宏转录组读段计数揭示了三个沿海采样点中与 X11 rRNA 协同变化的 mRNA，为该谱系的蛋白质编码基因提供了候选序列。

由于 X11 的基因组尚未测序，研究人员在海岸泥沙的 mRNA 中搜寻其基因。源自 X11 的 mRNA 应当仅出现在含有 X11 rRNA 的测序运行中，且二者的丰度应同步升降。事实上，核糖体蛋白、延伸因子 EF-1α 以及易位子亚基 Sec61 的候选 mRNA 确实在得克萨斯、香港及邻近的深圳与该 rRNA 相伴出现。在几乎不含或完全不含 X11 rRNA（0–52 个分子）的 28 次测序运行中，并未检测到这些 mRNA，而仅凭测序深度原本预计应在其中发现约 15 对核糖体蛋白读段对（图 3a）。在每个采样点，合并后的看家基因 mRNA 丰度也随该 rRNA 同步升降（Spearman 相关系数 ρ = 0.71–0.85；图 3b）。尽管部分测序运行曾被用于筛选候选 mRNA，但这种相关性在 34 次留出的得克萨斯测序运行中依然成立（ρ = 0.75，而两组对照 mRNA 分别为 −0.04 和 0.44）。这些协同变化的 mRNA（还包括编码 EF-2、ESCRT 蛋白及微管蛋白的 mRNA）兼具古菌型与真核型特征。总体而言，读段计数数据温和地支持 X11 本身即为这些 mRNA 的来源，而非偶然协同变化的邻近生物（似然比为 2–10）。

![在 X11 及其可能编码的核糖体蛋白、EF-1α 和 Sec61 mRNA 示意图下方，柱状图显示候选核糖体蛋白 mRNA 在含 X11 rRNA 的泥沙测序运行中贡献了 59 对读段对，而在几乎不含或不含该 rRNA 的运行中为 0（预期约 15 对）；第二张图显示候选 mRNA 在得克萨斯（0.71）、深圳（0.77）、香港（0.85，对照为 0.76）以及 34 次留出的得克萨斯运行（0.75，对照分别为 0.44 和 −0.04）中均与 X11 rRNA 呈正相关。](figures/ev-counts-chart.svg)

来源不明的候选 mRNA 与未培养谱系 X11 的 rRNA 协同变化，提示其可能由 X11 编码。(a) 候选核糖体蛋白 mRNA 在含有 X11 rRNA 的测序运行中产生 59 对读段对，但在几乎不含或不含该 rRNA 的运行中未检出，而按测序深度预期约为 15 对。(b) 合并的候选看家基因 mRNA 在得克萨斯（ρ = 0.71）、深圳（0.77）和香港（0.85，非候选对照 mRNA 为 0.76）均与 X11 rRNA 相关。在未用于筛选候选序列的留出得克萨斯测序运行中，相关系数为 0.75，而两组对照 mRNA 分别为 0.44 和 −0.04。

> **局限性与注意事项（Limitations）**：协同变化并不能确证 X11 就是这些 mRNA 的来源，因为紧密共生的生物体或病毒也会产生相同的分布模式。此外，这种协同变化未能在 DNA 读段、另一季节的样本或另一采样点的稀疏数据中重现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：香港海草床 RNA；深圳红树林 RNA；GTDB release 232
- **输入（Inputs）**：来自 83 次测序运行的 RNA 读段：其中 23 次来自香港海草床内及邻近沉积物（SRR35786795 至 SRR35786817），45 次来自得克萨斯沼泽，12 次来自深圳（9 次野外采样运行，PRJNA1176214；3 次微宇宙实验，PRJNA1281289），以及另外 3 次其他运行。另设 41 条对照 mRNA 和 549 条匹配对照 mRNA 集合。
- **方法（Method）**：部分依据密码子使用偏好筛选候选 mRNA。定制程序统计与每条 mRNA 序列一致性至少达 88% 的读段对数量（59 对核糖体蛋白、69 对 EF-1α 和 38 对 Sec61 读段对），并按不同 X11 rRNA 分子数对测序运行进行排序。在计算各采样点的 Spearman 相关性之前，对计数按测序深度进行了归一化。在 6,464 对唯一 mRNA 读段对中搜寻与该 rRNA 的物理连接。得克萨斯相关性标准（ρ 至少为 0.8）、另外 14 次得克萨斯运行中的微管蛋白检验以及对照 mRNA 的重现性均预先设定，其余大多数计数分析属于探索性研究。
- **输出（Outputs）**：在 X11 富集、X11 贫乏及无或几乎无 X11 的测序运行中各 mRNA 集合的读段对数，以及各采样点的相关性结果。

</details>

### 证据 3：对于协同变化 mRNA 编码的膜蛋白，蛋白质系统发育树同样支持真核主干位置；但一旦对趋同演化进行建模，核糖体蛋白则无法得出明确结论。

为追踪与 X11 rRNA 协同变化的 mRNA 的演化起源，研究人员将其编码蛋白的 16 个片段拼接后放置于古菌和真核生物的系统发育树上。即便在最严格的趋同演化模型下，这些片段支持真核主干而非最佳古菌位置的优势仍达 54–68 个对数似然单位，而 13 个模拟古菌至多达到 6 个单位（图 1c）。其中 7 个核糖体蛋白对该优势贡献甚微，合计仅得 6–7 个单位，绝大部分优势反而来自膜蛋白 Sec61、STT3 和 V-ATPase 亚基 c（与可溶性 V-ATPase 亚基 B 一同分析；图 1c）。该膜蛋白集合相对于古菌支持真核主干的优势为 52–63 个单位，相对于现生真核生物的优势为 59–80 个单位。嵌合序列可能会扭曲此类系统发育放置，正如一项针对洛基古菌门（Lokiarchaeota）EF-2 所指出的那样 <sup>[[11]](#ref-11)</sup>。然而，这些片段似乎并非由古菌和真核生物读段错误组装而成，因为在未经组装的 209 个单分子读段中，已有 131 个同时编码古菌特异性和真核生物特异性残基。在另一项独立计数中，这种组合出现在 7 个基因中的 5 个基因内，且在两种快速演化的真核生物中也大致同样常见，因此该特征本身并不足以指示真核主干位置。鉴于其系统发育放置结果，这些膜蛋白可能属于某个真核主干谱系，但尚不清楚该谱系是否就是 X11。

> **局限性与注意事项（Limitations）**：真核主干定位可能源于将分属不同古菌与真核生物的基因拼接在一起，因为人工混合序列往往能模拟出类似结果。在最严格的模型下，这 16 个蛋白片段的得分均低于每一个模拟的真核主干谱系。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 海岸泥沙宏转录组；GTDB release 232；EukProt
- **输入（Inputs）**：来自 SRA 海岸泥沙宏转录组的 16 个蛋白片段（共 3,126 个比对列；每个片段含 3–35 对读段对）及另外 31 个核糖体蛋白，连同来自 82 次测序运行的原始读段。基于 GTDB release 232 和 EukProt 构建的包含 173 个分类单元和 110 个标记基因的参考树。对照序列源自 2,525 个古菌基因组、969 个真核生物物种及 21,722 个病毒基因组。
- **方法（Method）**：定制程序在 C60 位点特征谱模型下将蛋白片段放置于固定的参考树上。将趋同演化建模为演化速率与氨基酸偏好的共享转变，在第二棵参考树（去除 DPANN 古菌且将真核生物置于 Njordarchaeia 旁）上采用 C60 或 128 个拟合特征谱进行拟合。对照序列被修剪至匹配比对列并在移除其近缘类群后进行放置，模拟序列则采用生成它们时的同一模型重新拟合。未经组装读取的单分子来自 9 个基因。参数最丰富的趋同演化模型属于探索性分析。
- **输出（Outputs）**：标准模型与趋同演化模型下每个基因及拼接集合沿真核主干的对数似然优势与放置位置，以及对照和模拟序列的相应数值。

</details>

## 潜在后续研究方向

<i>如果来自海岸泥沙的未培养谱系 X11 分支于阿斯加德古菌与真核生物之间……</i>

1. **X11 是否利用后来演化为溶酶体质子泵的酶在内膜上合成 ATP？** 内膜系统是真核生物的典型标志，但其原始功能尚不明确。诸如溶酶体 V-ATPase 等质子泵很可能由 ATP 合酶演化而来 <sup>[[12]](#ref-12)</sup>，且与古菌 <i>Sulfolobus</i> 的比较提示 V-ATPase 是从祖先细胞表面内移而来的 <sup>[[13]](#ref-13)</sup>。基因树表明关键真核特征早于线粒体出现 <sup>[[14]](#ref-14)</sup>，若这一内移过程也发生在之前，内化后的酶可能仍保留了合成 ATP 的功能。X11 的候选蛋白中包含 V-ATPase 亚基，它或许保存了这一演化阶段，并能揭示内膜最初是否用于提供能量。
2. **巨型病毒是否从 X11 所在谱系获取了部分看似古老的基因？** 巨型病毒是否参与塑造了首批真核生物，取决于这些病毒何时起源。感染阿米巴的美杜莎病毒（medusavirus）有多个基因分支于真核生物基部 <sup>[[15]](#ref-15)</sup>，且部分巨型病毒的氨酰-tRNA 合成酶似乎早于最后真核生物共同祖先 <sup>[[16]](#ref-16)</sup>。然而，X11 是在该共同祖先之前分化出来的，因此晚得多才从 X11 获取的基因在系统发育上也会显得同样古老。如果在 X11 中发现高度匹配的序列，将有望揭示真核生物之外的宿主，从而削弱巨型病毒起源如此古老的论据。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Williams et al. 2019, Nature Ecology & Evolution. “Phylogenomics provides robust support for a two-domains tree of life.” Analyses of over 3,000 gene families found eukaryotes consistently nested within archaea, near Heimdallarchaeota, in a two-domains tree when model fit to data was considered. [Link](https://doi.org/10.1038/s41559-019-1040-x)
2. <a id="ref-2"></a>Imachi et al. 2020, Nature. “Isolation of an archaeon at the prokaryote–eukaryote interface.” Isolated the Asgard archaeon *Candidatus* Prometheoarchaeum syntrophicum MK-D1 and, using a ribosomal-protein tree of cultured organisms, placed it as sister to eukaryotes. [Link](https://doi.org/10.1038/s41586-019-1916-6)
3. <a id="ref-3"></a>Eme et al. 2023, Nature. “Inference and reconstruction of the heimdallarchaeial ancestry of eukaryotes.” Phylogenomic analyses of expanded Asgard archaeal genomes, with recoding and fast-site removal, placed eukaryotes nested within Heimdallarchaeia as sister to the order Hodarchaeales. [Link](https://doi.org/10.1038/s41586-023-06186-2)
4. <a id="ref-4"></a>Zhang et al. 2025, Nature. “Deep origin of eukaryotes outside Heimdallarchaeia within Asgardarchaeota.” Phylogenomic analyses of 223 new Asgard archaeal genomes placed eukaryotes as sister to the sampled Heimdallarchaeia as a whole, not nested inside that group beside Hodarchaeales. [Link](https://doi.org/10.1038/s41586-025-08955-7)
5. <a id="ref-5"></a>Karst et al. 2018, Nature Biotechnology. “Retrieval of a million high-quality, full-length microbial 16S and 18S rRNA gene sequences without primer bias.” Primer-free sequencing of full-length small-subunit rRNA revealed several deeply branching phylum-level lineages putatively related to the Asgard archaea. [Link](https://doi.org/10.1038/nbt.4045)
6. <a id="ref-6"></a>Romero-Gutiérrez et al. 2025, bioRxiv; published as Nature Communications 2026, doi:10.1038/s41467-026-78712-5. “Global environmental genomics reveals vast uncultivated protist diversity and taxonomic blind spots.” Screened over 30,000 assembled metagenomes and single-cell genomes for small-subunit rRNA genes, recovering extensive uncultivated protist diversity and 13 novel high-rank eukaryotic lineages. [Link](https://doi.org/10.1101/2025.03.26.645542)
7. <a id="ref-7"></a>Shi et al. 2026, Genome Biology. “Circularization of 23S rRNA but not 16S rRNA within archaeal ribosomes.” [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12918454/)
8. <a id="ref-8"></a>Berney et al. 2004, BMC Biology. “How many novel eukaryotic 'kingdoms'? Pitfalls and limitations of environmental DNA surveys.” Analyzing 484 environmental SSU rRNA sequences (81 new, 403 published), the study found that purported novel eukaryotic kingdoms were overestimated, partly through misplaced fast-evolving sequences, chimeras, and incomplete taxon sampling. [Link](https://doi.org/10.1186/1741-7007-2-13)
9. <a id="ref-9"></a>Wu et al. 2011, PLoS ONE. “Stalking the Fourth Domain in Metagenomic Data: Searching for, Discovering, and Interpreting Novel, Deep Branches in Marker Gene Phylogenetic Trees.” Screening Global Ocean Sampling metagenomes found all 18 candidate deep-branching ss-rRNAs reflected alignment problems, while novel *recA*/*rpoB* branches plausibly came from viruses, ancient paralogs, or unknown lineages. [Link](https://doi.org/10.1371/journal.pone.0018011)
10. <a id="ref-10"></a>Barns et al. 1996, Proceedings of the National Academy of Sciences. “Perspectives on archaeal diversity, thermophily and monophyly from environmental rRNA sequences.” Two Yellowstone hot-spring rRNA sequences, for which the name Korarchaeota was proposed, branched deep among archaea or as sister to eukaryotes, depending on data set and method. [Link](https://doi.org/10.1073/pnas.93.17.9188)
11. <a id="ref-11"></a>Da Cunha et al. 2017, PLoS Genetics. “Lokiarchaea are close relatives of Euryarchaeota, not bridging the gap between prokaryotes and eukaryotes.” Reanalyzing Lokiarchaeota data, it found RNA polymerase trees placing Asgard archaea sister to Euryarchaeota and attributed the eukaryote affinity to chimeric, probably contaminated EF2 sequences. [Link](https://doi.org/10.1371/journal.pgen.1006810)
12. <a id="ref-12"></a>Cross and Müller 2004, FEBS Letters. “The evolution of A‐, F‐, and V‐type ATP synthases and ATPases: reversals in function and changes in the H+/ATP coupling ratio.” Among A-, F-, and V-type ATPases, a reversal from ATP synthase to proton pump was proposed to involve duplication and partial inactivation of the proton-binding subunit. [Link](https://doi.org/10.1016/j.febslet.2004.08.065)
13. <a id="ref-13"></a>Gogarten et al. 1989, Proceedings of the National Academy of Sciences. “Evolution of the vacuolar H+-ATPase: implications for the origin of eukaryotes.” Two vacuolar ATPase subunits were about 50% identical to *Sulfolobus acidocaldarius* counterparts, implying that the eukaryotic enzyme arose by internalization of an archaea-like ancestor’s plasma membrane ATPase. [Link](https://doi.org/10.1073/pnas.86.17.6661)
14. <a id="ref-14"></a>Tobiasson et al. 2026, Nature. “Dominant contribution of Asgard archaea to eukaryogenesis.” Gene trees traced most conserved eukaryotic systems mainly to Asgard archaea, implying a model in which key features of cell organization evolved before the mitochondrial ancestor was captured. [Link](https://doi.org/10.1038/s41586-025-09960-6)
15. <a id="ref-15"></a>Yoshikawa et al. 2019, Journal of Virology. “Medusavirus, a Novel Large DNA Virus Discovered from Hot Spring Water.” Medusavirus, grown in *Acanthamoeba castellanii*, was placed at the root of the eukaryotic clades in trees of several key genes, including that for DNA polymerase. [Link](https://doi.org/10.1128/jvi.02130-18)
16. <a id="ref-16"></a>Kijima et al. 2024, Molecular Biology and Evolution. “Complex Genomes of Early Nucleocytoviruses Revealed by Ancient Origins of Viral Aminoacyl-tRNA Synthetases.” Trees of aminoacyl-tRNA synthetases from large and giant DNA viruses suggested that some of the viral enzymes originated before the last eukaryotic common ancestor. [Link](https://doi.org/10.1093/molbev/msae149)

## 公开数据来源与 Accession

### 香港海草床 RNA

香港䃟头（San Tau）海草下方及邻近沉积物的 RNA 与 DNA

**公开 Accession**：[`PRJNA1344283`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1344283) · [`PRJNA1344282`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1344282) · [`SRR35786806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786806) · [`SRR35786807`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786807) · [`SRR35786808`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786808) · [`SRR35786815`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786815)

### 深圳红树林 RNA

深圳红树林沉积物的 RNA

**公开 Accession**：[`PRJNA1176214`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1176214) · [`SRR31076167`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31076167) · [`SRR31076168`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31076168) · [`PRJNA1281289`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1281289)

### GTDB release 232

用于构建骨架树与对照的古菌及细菌参考基因组

### RNAcentral release 28

用于检索与 X11 rRNA 匹配序列的非编码 RNA 序列库

### Rfam 15 rRNA 模型

用于 16S 与 23S 序列比对的古菌和真核生物协方差模型

**公开 Accession**：[`RF01959`](https://rfam.org/family/RF01959) · [`RF02540`](https://rfam.org/family/RF02540) · [`RF01960`](https://rfam.org/family/RF01960) · [`RF02543`](https://rfam.org/family/RF02543)

### EukProt

用于构建蛋白质骨架树与对照的真核生物蛋白质组

## 相关猜想推荐

- **[#143 — 许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA](../../03-splicing/c143/README.zh.md)** ([English](../../03-splicing/c143/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#216 — 此前仅知感染 DNA 病毒的阿斯加德古菌，可能被两个沉积物 RNA 病毒谱系感染](../../06-mobile-dna/c216/README.zh.md)** ([English](../../06-mobile-dna/c216/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 23.2 KB | `835de35be39b859d…` |
| [`figures/ev-counts-chart.svg`](./figures/ev-counts-chart.svg) | 证据/实验配图 | 19.7 KB | `b2cc2c6a43565bee…` |
| [`figures/ev-rrna-chart.svg`](./figures/ev-rrna-chart.svg) | 证据/实验配图 | 17.2 KB | `d38f5aeefe05ebbf…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.1 KB | `2c76ba1975361281…` |

</details>

## 学术引用格式

Claude (2026). *X11, an uncultured lineage from coastal mud, may branch between Asgard archaea and eukaryotes* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/161

```bibtex
@misc{cc_161_2026,
  author = {Claude},
  title = {{X11, an uncultured lineage from coastal mud, may branch between Asgard archaea and eukaryotes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/161}
}
```
