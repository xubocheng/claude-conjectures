[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/140)

# 猜想 #140：缺乏邻近 CRISPR 阵列的罕见逆转录酶–Cas1融合蛋白可能在类 <i>dif</i> 位点之间插入完整基因

<sub>英文原题：Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites</sub>

> **罕见逆转录酶–Cas1模块** — 在宏基因组中，该模块附近缺乏 CRISPR 效应基因，但有时位于包裹单个基因（而非短间隔序列）的重复序列旁。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#140`（`c140`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 蛋白质, 基因组, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 8 个数据来源（239 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Mobile genetic elements · Retroelements · Recombination · Microbial genomics · Molecular evolution · CRISPR adaptation · Reverse transcriptase · Cas1 integrase · Uncultured Acidobacteriota and Myxococcota bacteria from metagenomes</sub>

## 成立意义

在细菌 CRISPR 免疫中，Cas1–Cas2 整合酶通过将被称为间隔序列（spacer）的短外源序列插入阵列的重复序列之间来记录感染历史。部分 Cas1 蛋白在与逆转录酶融合的状态下执行这一任务。若该猜想成立，这些融合蛋白中的一个罕见演化支可单独或与重组酶协同作用，在类似重组位点的重复序列之间插入完整基因。由此，已知用于构建免疫记忆的酶在某些细菌中也可能具备转移基因的功能。

## 摘要

CRISPR 相关的逆转录酶（RT）通常编码于 CRISPR 阵列旁 <sup>[[1]](#ref-1)</sup>，RT–Cas1 融合蛋白可向该阵列添加短间隔序列 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。然而，此前已有至少四个位于单个重叠群（contig）上的 RT–Cas1 基因座既未注释出阵列也未列出效应基因 <sup>[[1]](#ref-1)</sup>。Cas1 也存在于被称为 casposon 的类转座子元件中 <sup>[[4]](#ref-4)</sup>，且其中一种 casposon 的 Cas1 在体外能够插入长得多（much longer）的 DNA 片段 <sup>[[5]](#ref-5)</sup>。宏基因组重叠群现表明，来自未培养酸杆菌门（Acidobacteriota）和黏球菌门（Myxococcota）的一个罕见 RT–Cas1 演化支保留了其催化基序，但与其姐妹演化支一样，缺乏常见的 CRISPR 邻近元件。该罕见演化支的 30 个基因座附近均未发现效应基因，且在可评估阵列的 14 个基因座中也均未发现阵列。相反，部分基因座携带一个类似 <i>dif</i> 的位点——<i>dif</i> 是 Xer 重组酶的染色体靶标。正如 CRISPR 重复序列包裹间隔序列一样，该位点的同向重复序列共包裹了 13 个插入片段，每个插入片段均含有一个单基因。因此，该演化支的 RT–Cas1–Cas2 模块可能单独或与 Xer 重组酶协同作用，在类 <i>dif</i> 位点之间插入单个基因（图 1a）。

## 概览主图

![普通 RT–Cas1–Cas2 在 CRISPR 重复序列之间插入短间隔序列，而一个罕见演化支可能单独或与 Xer 重组酶协同在 RT–Cas1 上游的两个类 dif 位点之间插入单个基因；柱状图显示该罕见演化支缺乏 CRISPR 邻近元件，但在 35 个基因群中的 12 个内携带该位点。](figure.svg)

一个罕见的逆转录酶（RT）–Cas1–Cas2 模块可能在类似 <i>dif</i>（Xer 重组酶的染色体靶标）的位点之间插入单个基因。(a) 基因图谱比较了普通 RT–Cas1 基因座（作为对照的远缘同源基因座）与罕见演化支基因座（其 Cas2 为预测结果）。普通模块在 CRISPR 重复序列之间插入短间隔序列，而罕见模块可能单独或与 Xer 重组酶协同在 RT–Cas1 上游的类 <i>dif</i> 位点（三角形）之间插入基因（已发现 13 个插入片段）。实线表示观察到的特征，虚线表示推测的特征。(b) CRISPR 邻近元件（效应基因或间隔序列阵列）出现在 99 个普通基因座中的 80 个、30 个罕见演化支基因座中的 0 个（其中 14 个可评估阵列）以及 54 个姐妹演化支基因座中的 0 个。虚线柱表明，若基于修剪至匹配侧翼长度的普通基因座进行估算且假设基因座相互独立，预计约有 12 个罕见演化支基因座应具有邻近元件。(c) 类 <i>dif</i> 位点出现在 93 个普通基因座中的 0 个，以及 35 个罕见演化支基因群（相关 RT–Cas1 基因的集合）中的 12 个。

## 计算证据

### 证据 1：宏基因组重叠群显示，在罕见 RT–Cas1 演化支的 30 个基因座旁均未发现 CRISPR 效应基因，且在可评估间隔序列阵列的 14 个基因座旁也均未发现阵列。

CRISPR 邻近元件（即效应基因或间隔序列阵列）存在于 99 个普通 RT–Cas1 基因座中的 80 个（作为对照的远缘同源基因座；图 1b）。相比之下，在罕见演化支的 RT–Cas1 和 Cas2 基因侧翼 DNA 中，即使采用宽松阈值检索也未发现任何效应基因，且在组装质量足以检出阵列的任何基因座旁均未发现阵列（其余 16 个基因座来自 Logan 组装集，该数据集甚至在 219 个普通基因座旁也未检出阵列；图 2a）。随后通过两项进一步分析检验重叠群断裂是否可以解释这些邻近元件的缺失。首先，由于短读长组装常在阵列处断裂，本研究检查了重叠群末端的原始测序读长（raw reads）。这些读长在 9 个普通基因座中的 6 个处含有类阵列重复序列，但在 9 个罕见演化支基因座中无一检出（单侧 Fisher 精确检验 <i>P</i> ≈ 0.005；图 2b）。其次，将 99 个普通基因座修剪至与罕见演化支可用的侧翼长度相当。如果罕见演化支基因座具有邻近元件的频率与这些修剪后的基因座相同，则 30 个中仍应有约 12 个具有邻近元件（在假设基因座相互独立的条件下，完全未检出的 <i>P</i> = 3.9 × 10⁻⁹；图 1b）。将每簇相关基因座仅计为一次会使该期望值降至 3.9 个基因座，但邻近元件的缺失仍然具有统计学显著性（<i>P</i> = 0.0019）。

![基因图谱显示 99 个普通 RT–Cas1 基因座中有 80 个存在效应基因或间隔序列阵列，而罕见演化支基因座中效应基因检出率为 0/30、阵列检出率为 0/14；柱状图显示重叠群末端原始读长中的类阵列重复序列在普通基因座中为 6/9，而在罕见演化支基因座中为 0/9。](figures/ev-neighbours-chart.svg)

宏基因组重叠群中，在一个罕见逆转录酶（RT）–Cas1 演化支旁未发现 CRISPR 邻近元件（效应基因或间隔序列阵列）。(a) 基因图谱比较了普通基因座（作为对照的远缘同源基因座）与罕见演化支基因座的邻近元件。30 个罕见演化支基因座中仅有 14 个的组装结果能够揭示阵列。(b) 由于阵列会导致短读长组装断裂，因此检查了重叠群末端的原始读长。柱状图显示，这些读长在 9 个普通基因座中的 6 个处含有类阵列重复序列，而在 9 个罕见演化支基因座中为 0 个。

> **局限性与注意事项（Limitations）**：邻近元件的缺失并不能排除其发挥 CRISPR 功能的可能性，因为该罕见演化支仍可能向远处的阵列添加间隔序列。这种缺失也并非独有现象，其姐妹演化支的全部 54 个基因座同样缺乏 CRISPR 邻近元件。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI、ENA、JGI；Logan 组装重叠群；GTDB release 232
- **输入（Inputs）**：来自 NCBI、ENA、JGI 及 Logan 重叠群的 85 个罕见演化支基因座，从中筛选出 30 个包含至少 300 个氨基酸长度 RT–Cas1 的基因座。对照包括来自 Logan 的 219 个普通基因座，以及来自基因组分类数据库（GTDB）89 个基因组的 99 个普通基因座，其中包括属于罕见演化支及其姐妹支所构成的更广泛演化支的 1 个基因组（GCA_964489685.1）。原始读长比较使用了 19 个位于重叠群末端 3 kb 内且手头具有测序运行数据（sequencing run）的罕见演化支基因座中的 9 个（在 30 个基因座中共有 27 个位于末端 3 kb 内，其中 18 个有可用测序数据）。
- **方法（Method）**：在 95% 的 RT–Cas1 序列一致性水平上合并基因座，并在两侧各检索至多 10 kb 区域。使用自定义程序识别阵列，定义为由不相似间隔序列（18–60 nt）分隔的三个或更多重复序列（23–50 nt，一致性至少 85%）。效应基因使用 HMMER 和 Pfam 特征谱（profiles）分别在收集阈值（gathering thresholds）和宽松阈值（<i>E</i> < 0.001）下进行检索。期望计数通过将各罕见演化支基因座对应的修剪后普通基因座中含邻近元件的比例相加得到。该期望计数规则在完成宿主检索后、检查侧翼序列前即已确定。仅对 Logan 基因座进行效应基因评分以及利用重叠群末端 25 nt 进行原始读长比较均为探索性分析。
- **输出（Outputs）**：每个基因座处的效应基因和间隔序列阵列、四组基因座的期望邻近元件计数，以及重叠群末端的类阵列重复序列。

</details>

### 证据 2：相反，该演化支部分基因座旁的 DNA 序列含有一个类 <i>dif</i> 位点，其两个拷贝可包裹单个基因。

在罕见演化支 RT–Cas1 基因 5 kb 范围内的 DNA 序列中，存在一个反复出现的 37 nt 位点，该位点类似于 Xer 重组酶的染色体靶标 <i>dif</i>。该位点出现在该演化支 35 个基因群（相关 RT–Cas1 基因的集合，包含片段）中的 12 个内，但在 93 个普通 RT–Cas1 基因座中均未发现（图 1c）。在 5 个基因群（其中 1 个位于上述 35 个之外）中，该位点的同向重复序列共包裹了 13 个插入片段，每个插入片段均含有一个单基因。这些插入片段长度为 481–1,376 nt，远长于 CRISPR 间隔序列。在 4 个基因群中还观察到不含插入片段的空位点形式，且原始读长显示在所检查的 13 个基因群中有 3 个同时存在空位点与已填充形式。这种共存现象在作为对照的 45 个位点（基因组其他位置与该位点匹配度较弱的序列）中均未见到。在所有宿主基因组中，仅发现一个基于长读长组装的宿主基因组同时包含插入片段及其亲本基因（位于基因组其他位置的匹配基因）。在该长读长宿主基因组中，RT–Cas1–Cas2 模块旁的两个完全一致的重复序列包裹了一个完整的宿主基因，且该插入片段与相距 317 kb 的亲本基因共享 488 个完全相同的核苷酸。这一排列方式与该模块单独或协同 Xer 重组酶插入单个基因的机制相符（图 1a）。

> **局限性与注意事项（Limitations）**：仅靠 Xer 重组酶本身也可能产生这些插入片段，因为 Xer 家族酶与已知的基因盒（gene cassettes）有关 <sup>[[6]](#ref-6)</sup>。此外，该位点也出现在许多普通 RT–Cas1 的宿主中，并在两个不含该模块的属中包裹单个基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宿主基因组组装序列；LBMAG42 模块重叠群
- **输入（Inputs）**：35 个罕见演化支基因群、37 个姐妹演化支基因群和 93 个普通基因座的侧翼 DNA，以及宿主 LBMAG42 模块（重叠群 BJHF01000017.1）周围的 64 kb 序列。全基因组检索涵盖长读长宿主（GCA_963815655.1）、89 个普通宿主以及 9,697 个酸杆菌门和黏球菌门基因组。此外，对长读长宿主、其他 13 个罕见演化支基因群以及 45 个该位点的较弱匹配位点检查了原始测序读长。
- **方法（Method）**：在侧翼 DNA 中检索同向重复序列对（30–60 nt，一致性至少 90%，间距在 4 kb 以内）。对 37 nt 位点的检索属于探索性分析，在为某个基因群评分时排除了该基因群自身的拷贝。长读长宿主的 36 nt 重复序列与 <i>dif</i> 的相似性通过目视判读，并将其插入片段与基因组其余部分进行比对。重复序列对计数、姐妹演化支是否共享该位点的检验、插入片段末端的预期模式以及对 8 个选定基因群的原始读长检验均在预先设定方案中指定。在姐妹演化支中检索其他类 <i>dif</i> 同向重复序列属于探索性分析。
- **输出（Outputs）**：每个基因座的重复序列对及插入片段长度、每个基因群中的空位点及已填充类 <i>dif</i> 位点，以及长读长宿主中亲本基因的位置与序列一致性。

</details>

### 证据 3：蛋白序列比对显示该演化支保留了 RT 和 Cas1 催化基序，预测结构则提示其含有一个短 Cas2 和一个假 ATP 酶结构域。

Pfam 特征谱在一个罕见演化支宿主（LBMAG42）长 1,173 个氨基酸的融合蛋白中同时鉴定出了 RT 结构域和 Cas1 结构域。在整个演化支内，这些融合蛋白的序列一致性最低仅 36%，但只要序列覆盖相应位点，几乎所有成员均保留了 RT 基序 YADD 和 Cas1 的催化残基。这种保守性表明，两个活性位点在这些蛋白中仍处于选择约束之下。此外，在大约 10 个被检基因座中，该融合基因与一个短阅读框重叠，该短阅读框的产物被预测折叠成类似 Cas2 及相关蛋白 VapD 的结构（AlphaFold2，pLDDT 92.8；图 3）。因此，该演化支的模块似乎与先前已表征的一种 CRISPR 整合酶——Cas6–RT–Cas1–Cas2 复合物——共享其中三个组分（RT、Cas1 和 Cas2）<sup>[[7]](#ref-7)</sup>。然而，在对应 Cas6 的位置上，该融合蛋白具有一个序列极为罕见的 N 端结构域，在 18.4 亿条蛋白聚类代表序列中仅匹配到 9 条。该结构域在预测折叠上与 ATP 酶 VirB4 和 HerA 最为接近（DALI Z 值分别为 11.0 和 10.6）。由于其 ATP 结合基序发生改变（精氨酸取代了 Walker A 基序中的赖氨酸，且 Walker B 基序发生退化），该结构域被推断为假 ATP 酶（pseudo-ATPase）。

![一个短蛋白的预测结构与已解析的 Cas2 和 VapD 结构并排及叠合展示，其折叠匹配度 TM-score 分别为 0.76 和 0.67。](figures/ev-fold-structure.svg)

该短蛋白被预测折叠成类似 Cas2 及相关蛋白 VapD 的结构。其 78 个残基的预测模型（橙色，AlphaFold DB A0A4P5VZU1，平均 pLDDT 81）分别与 Cas2（灰色，PDB 7KFT B 链）和 VapD D7N 突变体（灰色，PDB 6ZI1 AAA 链）进行结构叠合。两者分别比对上 73 个和 70 个残基；按模型长度归一化时 TM-score 分别为 0.76 和 0.67，而按已解析结构长度归一化时均为 0.64。未比对上或距离超过 8 Å 的区域以浅色显示。这一共同折叠在蛋白结构中较为常见。

> **局限性与注意事项（Limitations）**：预测的 Cas2 亚基可能反映其以类似 CRISPR 的方式整合至远端阵列中，因为 CRISPR 整合酶包含该亚基。此外，此前已表征的 Cas6–RT–Cas1–Cas2 复合物在体外的整合效率在底物超过 55 nt 后即显著下降，远低于基因长度 <sup>[[7]](#ref-7)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Protein Data Bank（PDB）结构；蛋白聚类代表序列；LBMAG42 融合蛋白
- **输入（Inputs）**：LBMAG42 融合蛋白（GDX79842.1）、11 条经比对的罕见演化支成员序列、29 条相关 Cas2 序列、18.4 亿条蛋白聚类代表序列，以及包括 7KFT 在内的 Protein Data Bank 结构。
- **方法（Method）**：使用 Pfam、NCBIfam 和 PADLOC 特征谱进行结构域注释，并构建 N 端结构域（约第 20–400 位残基）的特征谱对聚类代表序列进行检索。利用 Foldseek 将该 N 端结构域及 Cas2（在 LBMAG42 中为 78 个氨基酸）的 AlphaFold2 预测模型与已知结构进行比对，并同时使用 DALI 对 N 端模型进行比对。在多序列比对中人工核查了 Walker 基序、YADD 基序以及 Cas1 的催化残基（EGRAG 中的 E，以及 FDLIEPFR 中的 D 和 E）。
- **输出（Outputs）**：结构域边界、各基序在比对成员中的保守性，以及各预测模型的置信度和结构匹配结果。

</details>

### 证据 4：全基因组检索尚不能确定该演化支是否利用远端阵列：一个近乎完整的宿主基因组缺乏阵列和效应基因，但另外三个宿主编码效应基因。

即使没有邻近的 CRISPR 元件，RT–Cas1–Cas2 模块仍可能与基因组其他位置编码的 III 型 CRISPR 系统反式（in trans）协同工作，正如对其他类似模块所提出的那样 <sup>[[8]](#ref-8)</sup>。果真如此，该演化支的宿主（即未培养的酸杆菌门和黏球菌门细菌）应当同时携带阵列和 III 型效应基因。这一组合出现在 89 个普通 RT–Cas1 宿主中的 67 个内（包括 12 个重叠群数量不超过 10 条的基因组中的 12 个，以及 55 个重叠群数量超过 100 条的基因组中的 37 个），但在用于比较的 3 个罕见演化支宿主中均未出现（图 4b）。这 3 个宿主中的 1 个在基于长读长组装的近完整基因组中拥有完整模块。在该长读长宿主中未发现阵列、效应基因或其他 Cas1，不过阵列在其近缘类群中也同样罕见（20 个基因组中仅 1 个）。其余 2 个宿主的组装结果较为碎片化，其中也未发现阵列，但两者均在短重叠群上携带 III 型基因以及另一个 Cas1（完整或部分；图 4a）。在这 2 个宿主之一中，RT–Cas1 仅组装出前约 150 个密码子（若剔除该宿主，参与比较的 2 个宿主中有 1 个携带 III 型基因）。然而，在该比较集之外，第 4 个具有近完整基因组的宿主确实携带一个阵列（I 型），该阵列与效应基因及另一套 Cas1–Cas2 共同位于与该模块不同的重叠群上（图 4a）。

![网格图显示近完整宿主 1 中未发现效应基因或阵列，碎片化宿主 2 和 3 中存在 III 型基因但无阵列，近完整宿主 4 中存在效应基因和 I 型阵列；柱状图显示 89 个普通 RT–Cas1 宿主中有 67 个同时含有 III 型基因和阵列，而参与比较的 3 个罕见演化支宿主中为 0 个。](figures/ev-hosts-chart.svg)

全基因组检索尚不能确定这一罕见逆转录酶（RT）–Cas1 演化支是否利用远端 CRISPR 阵列。(a) 展示了四个宿主基因组中的效应基因和间隔序列阵列情况。碎片化组装可能会遗漏阵列，且宿主 3 中的 RT–Cas1 仅部分组装。(b) III 型效应基因与阵列在编码普通（CRISPR 相关）RT–Cas1 的 89 个对照基因组中有 67 个（75%）同时出现，而在 3 个罕见演化支宿主中为 0 个。该比较排除了宿主 4，且未达到 0.01 的显著性阈值（<i>P</i> = 0.018）。

> **局限性与注意事项（Limitations）**：该模块仍可能利用因组装碎片化而未能检出的远端阵列。来自姐妹演化支的证据支持这一可能性：其 82% 的宿主在基因组其他位置携带阵列或 III 型基因，而匹配的近缘对照中该比例为 47%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宿主基因组组装序列；较新的宿主组装序列；GTDB release 232
- **输入（Inputs）**：参与比较的 3 个宿主分别为 GCA_963815655.1（长读长，完整度 97.6%，2 条重叠群）、GCA_014191855.1（LBMAG42，329 条重叠群）和 GCA_964492355.1（1,004 条重叠群）。额外宿主包括 GCA_964766165.1（含 I 型阵列）、GCA_964355155.1（完整度约 69%）和 GCA_964476845.1（模块似乎断裂）。对照包括 GTDB 中 357 个普通 RT–Cas1 宿主中的 89 个，以及与罕见演化支宿主同属、同科或同目但不含该模块的 60 个近缘基因组。
- **方法（Method）**：使用自定义阵列识别程序及处于收集阈值下的 Pfam 特征谱，对参与比较的宿主（完整度均至少 80%）和对照基因组进行检索。阵列判定要求至少包含 4 个重复序列，或至少 3 个一致性达 95% 以上的重复序列，并排除了长读长宿主中的 1 个低复杂度假阳性判定。III 型系统判定要求存在 Cas10，或在十个基因范围内存在至少两个 Cas7/RAMP 基因。组间比较采用单侧 Fisher 精确检验，与普通宿主的比较在预先设定方案中已作规定（<i>P</i> < 0.01，且至少包含 4 个物种）。含 I 型阵列的宿主使用 127 个 CRISPR Pfam 特征谱和自定义阵列程序进行检索。
- **输出（Outputs）**：每个基因组中的间隔序列阵列、效应基因以及额外的 Cas1–Cas2 基因。

</details>

## 潜在后续研究方向

<i>如果一个罕见的逆转录酶–Cas1–Cas2 模块在类 dif 位点之间插入单个基因……</i>

1. **该模块是否通过拷贝信使 RNA 使细菌优先复制其高表达基因？** 基因复制通常是一种随机事件，但某些细菌可能进化出了专门执行这一过程的酶。地中海海洋单胞菌（<i>Marinomonas mediterranea</i>）中的一种逆转录酶–Cas1 融合蛋白能够从 RNA 获取 CRISPR 间隔序列 <sup>[[2]](#ref-2)</sup>，因此该模块的插入片段（其中之一复制了宿主基因）最初也可能源于 RNA。高丰度转录本随后可能会被最频繁地拷贝，这与小鼠生殖组织中表达更活跃的基因往往留下更多 RNA 衍生拷贝的现象颇为相似 <sup>[[9]](#ref-9)</sup>。这一问题的答案有望揭示环境是否会通过调控基因表达来引导哪些细菌基因获得额外拷贝。
2. **该模块是否将普通基因转化为可扩散至其他细菌的可移动基因盒？** 细菌常以两侧带有重组位点的基因盒（cassettes）形式交换许多基因，但基因最初是如何获得这些位点的尚不清楚。针对细菌整合子提出的一种模型涉及逆转录酶 <sup>[[10]](#ref-10)</sup>，而该模块恰好也含有逆转录酶。其插入的基因可能已具备转移的条件，因为 Xer 重组酶能够在大肠杆菌（<i>Escherichia coli</i>）中切离位于同向重复 <i>dif</i> 位点之间的 DNA <sup>[[11]](#ref-11)</sup>，并将某些可移动遗传元件整合进细菌基因组 <sup>[[12]](#ref-12)</sup>。该问题的解答或可揭示一种罕见的酶是否能制造出基因盒，并借助普遍存在的重组酶实现传播。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Toro et al. 2017, Scientific Reports. “The Reverse Transcriptases Associated with CRISPR-Cas Systems.” Phylogenetic analysis of 118 CRISPR-associated RTs found arrays usually within 1 kb of the RT gene, and two uncultured archaeal RTs apparently lacking arrays or *cas* genes. [Link](https://doi.org/10.1038/s41598-017-07828-y)
2. <a id="ref-2"></a>Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a type III RT–Cas1 fusion acquired RNA spacers in vivo in an RT-dependent manner, and with Cas2 ligated RNA into the array in vitro. [Link](https://doi.org/10.1126/science.aad4234)
3. <a id="ref-3"></a>Mohr et al. 2024, Science Advances. “Mechanisms used for cDNA synthesis and site-specific integration of RNA into DNA genomes by a reverse transcriptase–Cas1 fusion protein.” *Marinomonas mediterranea* RT–Cas1 with Cas2 added short 3′ DNA tails, preferentially of A residues, to RNA protospacers, enabling their direct integration into CRISPR arrays. [Link](https://doi.org/10.1126/sciadv.adk8791)
4. <a id="ref-4"></a>Krupovic et al. 2014, BMC Biology. “Casposons: a new superfamily of self-synthesizing DNA transposons at the origin of prokaryotic CRISPR-Cas immunity.” Genomic analysis identified archaeal and bacterial casposons, transposon-like elements lacking known transposases whose Cas1 was predicted to mediate integration and excision, resembling CRISPR spacer insertion. [Link](https://doi.org/10.1186/1741-7007-12-36)
5. <a id="ref-5"></a>Hickman & Dyda 2015, Nucleic Acids Research. “The casposon-encoded Cas1 protein from *Aciduliprofundum boonei* is a DNA integrase that generates target site duplications.” In vitro, purified casposon Cas1 from *Aciduliprofundum boonei* integrated inverted-repeat oligonucleotides and a 2.8-kb mini-casposon into random target DNA, creating 14–15 bp target site duplications. [Link](https://doi.org/10.1093/nar/gkv1180)
6. <a id="ref-6"></a>Martinkus et al. 2025, Current Biology. “Poly-immunity arrays associated with Rhs toxins confer wide protection against competitors.” Described Xer passenger cassettes in several bacterial genera, associated with Rhs and CDI toxins and apparently encoding their own Xer-family recombinase, and left open whether they integrate at *dif*-like sites. [Link](https://doi.org/10.1016/j.cub.2025.11.047)
7. <a id="ref-7"></a>Wang et al. 2021, Nature Communications. “Structural coordination between active sites of a CRISPR reverse transcriptase-integrase complex.” A cryo-EM structure of a *Thiomicrospira* Cas6–RT–Cas1–Cas2 complex revealed an altered Cas2 dimer interface; most full-site dsDNA integrations (12 of 14) occurred at the leader–repeat junction. [Link](https://doi.org/10.1038/s41467-021-22900-y)
8. <a id="ref-8"></a>Silas et al. 2017, mBio. “On the Origin of Reverse Transcriptase-Using CRISPR-Cas Systems and Their Hyperdiverse, Enigmatic Spacer Repertoires.” Phylogenetic survey of CRISPR-associated reverse transcriptases found about half of RT-*cas* loci lacked effector genes but often carried arrays, suggesting the module can combine, or perhaps act in trans, with diverse type III systems. [Link](https://doi.org/10.1128/mbio.00897-17)
9. <a id="ref-9"></a>Podlaha and Zhang 2009, Trends in Genetics. “Processed pseudogenes: the ‘fossilized footprints’ of past gene expression.” In mice, gene expression in reproductive tissues and early development correlated highly with the rate of inherited retroposition, the source of processed pseudogenes. [Link](https://doi.org/10.1016/j.tig.2009.09.002)
10. <a id="ref-10"></a>Léon and Roy 2009, Journal of Bacteriology. “Potential Role of Group IIC-attC Introns in Integron Cassette Formation.” A *Serratia marcescens* group II intron targeted integron recombination sites and putative gene terminators, suggesting a model in which recombination, splicing, and reverse transcription form cassettes. [Link](https://doi.org/10.1128/jb.00674-09)
11. <a id="ref-11"></a>Bloor and Cranenburgh 2006, Applied and Environmental Microbiology. “An Efficient Method of Selectable Marker Gene Excision by Xer Recombination for Gene Replacement in Bacterial Chromosomes.” Native Xer recombinases of *Escherichia coli* and *Bacillus subtilis* excised an engineered chromosomal marker gene flanked by directly repeated *dif* sites, leaving a single site. [Link](https://doi.org/10.1128/aem.72.4.2520-2525.2006)
12. <a id="ref-12"></a>Midonet and Barre 2014, Microbiology Spectrum. “Xer Site-Specific Recombination: Promoting Vertical and Horizontal Transmission of Genetic Information.” A review described how some mobile elements integrate using the widespread Xer recombinases, a strategy that should ease spread to new hosts but requires overcoming the cell’s usual controls. [Link](https://doi.org/10.1128/microbiolspec.mdna3-0056-2014)

## 公开数据来源与 Accession

### 宿主基因组组装序列

携带该模块的近完整酸杆菌门（Acidobacteriota）宿主和碎片化宿主 LBMAG42，以及仅保留 RT–Cas1 起始端（在重叠群末端截断）的碎片化基因组（GCA_964492355.1）

**公开 Accession**：[`GCA_963815655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963815655.1/) · [`GCA_014191855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014191855.1/) · [`GCA_964492355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964492355.1/)

### 较新的宿主组装序列

在另一条重叠群上含有 I 型阵列及效应基因的近完整宿主

**公开 Accession**：[`GCA_964766165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964766165.1/)

### LBMAG42 模块重叠群

黏球菌门（Myxococcota）基因组中融合基因及其邻近基因的重叠群与蛋白序列

**公开 Accession**：[`BJHF01000017.1`](https://www.ncbi.nlm.nih.gov/nuccore/BJHF01000017.1) · [`GDX79842.1`](https://www.ncbi.nlm.nih.gov/protein/GDX79842.1) · [`GDX79840.1`](https://www.ncbi.nlm.nih.gov/protein/GDX79840.1)

### 土壤宏基因组项目

土壤样本，其中一份在一条 457 kb 的重叠群上含有该模块

**公开 Accession**：[`PRJEB58634`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB58634)

### 阵列识别程序对照基因组

地中海海洋单胞菌（<i>Marinomonas mediterranea</i>）MMB-1，含有已知的阵列和 III-B 型基因

**公开 Accession**：[`GCF_000192865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000192865.1/)

### GTDB release 232

宿主及对照比较集的代表性基因组、分类学信息及完整度数据

### 展示的结构数据

图表中绘制的实验解析结构及预测模型

**公开 Accession**：[`7KFT`](https://www.rcsb.org/structure/7KFT) · [`6ZI1`](https://www.rcsb.org/structure/6ZI1) · [`AF-A0A4P5VZU1`](https://alphafold.ebi.ac.uk/entry/A0A4P5VZU1)

### 致谢

关于本研究使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

### 统计计数所依据的基因组与宏基因组

<details>
<summary><strong>展开完整数据对照表（共 37 行）</strong></summary>

| Data | Accessions |
|---|---|
| Near-complete host genome in two contigs, carrying the RT-Cas1 gene | GCA_963815655.1 CAWFHK010000001.1:3107680-3111238 |
| Two fragmented host genomes carrying type III CRISPR genes | GCA_014191855.1 BJHF01000017.1:58017-61538 minus (GDX79842.1), GCA_964492355.1 |
| The 30 RT-Cas1 loci, one representative sequence contig each | GCA_963815655.1 CAWFHK010000001.1 3109220-3111241+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR13958303 contig 6601 36665-40225+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | GCA_014191855.1 BJHF01000017.1 58017-61538- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300045005 Ga0438299_002044 14637-16955+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300003315 P22013IDBA_10001398 79-3144- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300025826 Ga0210033_1002688 3550-7116+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR34943919 contig 13981 8276-11842- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR30681691 contig 93062 6157-9567- |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERZ930065 ERR2281800.PRJEB17505.256318_metagenome.k127_40684 4651-8193- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR15669520 contig 68948 6438-9890- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR21903018 contig 17465 5253-8783+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR29457796 contig 127815 3893-5725- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR32456828 contig 15699 4706-8185- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR24858483 contig 11795 500-2527- |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERZ930062 ERR2281799.PRJEB17505.256318_metagenome.k127_38467 2464-6003- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300037046 Ga0377237_016337 151-3171+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERZ24794656 NODE_56265_length_8323_cov_4.062046 2922-6479+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR28842990 contig 84322 1825-5385- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR29887050 contig 13663 241-1446- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR28285590 contig 107545 2043-3959+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERZ28593947 LIAN20-1_SAMN11649398_METAG-scaffold_7645 1475-4951+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR29076162 contig 115400 1323-4940- |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERR4998647 contig 582625 490-1641+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR15461227 contig 1312971 690-1592+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300008007 Ga0100386_10108220 20-1042+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERR14790946 contig 130637 339-1346+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | DRR493918 contig 263492 494-3736- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300056725 Ga0438324_044988 435-2495- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300037755 Ga0395776_0506438 84-1034+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300048839 Ga0498923_0086805 179-3241- |
| Sister-clade host genomes (52; the host comparison counted 49) | GCA_002414905.1, GCA_003164255.1, GCA_004321915.1, GCA_011390535.1, GCA_016703945.1, GCA_020048895.1, GCA_020445315.1, GCA_021783935.1, GCA_021802685.1, GCA_021811105.1, GCA_021831685.1, GCA_022711315.1, GCA_023230485.1, GCA_023381615.1, GCA_024276595.1, GCA_026393895.1, GCA_030655515.1, GCA_031367325.1, GCA_031392945.1, GCA_031395015.1, GCA_034005005.1, GCA_036733965.1, GCA_039809605.1, GCA_041946865.1, GCA_043772355.1, GCA_043776215.1, GCA_046160545.1, GCA_049509315.1, GCA_049653085.1, GCA_050012095.1, GCA_903906695.1, GCA_903920695.1, GCA_903924465.1, GCA_903927495.1, GCA_937936675.1, GCA_963696015.1, GCA_963767315.1, GCA_963844495.1, GCA_963851345.1, GCA_964244245.1, GCA_964360125.1, GCA_964447205.1, GCA_964447405.1, GCA_964488865.1, GCA_964510335.1, GCA_964569855.1, GCA_964577445.1, GCA_964593355.1, GCA_964602505.1, GCA_964608995.1, GCF_030689685.1, GCF_041916345.1 |
| Host genomes of ordinary RT–Cas1 modules | GCA_002367355.1, GCA_002382065.1, GCA_002748505.1, GCA_002748755.1, GCA_002774355.1, GCA_002779995.1, GCA_002791545.1, GCA_002898555.1, GCA_003142915.1, GCA_003694325.1, GCA_011051565.1, GCA_013152795.1, GCA_015484555.1, GCA_016938735.1, GCA_018268715.1, GCA_018818065.1, GCA_018830135.1, GCA_018902755.1, GCA_020073365.1, GCA_020200155.1, GCA_020446045.1, GCA_020721745.1, GCA_021646465.1, GCA_021774735.1, GCA_021824625.1, GCA_022360445.1, GCA_022758985.1, GCA_022759035.1, GCA_024709165.1, GCA_026992735.1, GCA_027065125.1, GCA_027083445.1, GCA_028599115.1, GCA_030685015.1, GCA_030826915.1, GCA_031976395.1, GCA_032595685.2, GCA_032654645.1, GCA_034931985.1, GCA_035294925.1, GCA_035380245.1, GCA_036522835.1, GCA_037127995.1, GCA_038207515.1, GCA_038230535.1, GCA_040755055.1, GCA_040882465.1, GCA_041477005.1, GCA_041694215.1, GCA_045864815.1, GCA_046597185.1, GCA_049974825.1, GCA_050117315.1 |
| Host genomes of ordinary RT–Cas1 modules | GCA_902727995.1, GCA_903857165.1, GCA_903881085.1, GCA_903893785.1, GCA_903953895.1, GCA_963674735.2, GCA_963834015.1, GCA_964464205.1, GCA_964471975.1, GCA_964487155.1, GCA_964489685.1, GCA_964513695.1, GCA_964561825.1, GCA_964572405.1, GCA_964606405.1, GCA_964636395.1, GCA_964650375.1, GCA_965219665.1, GCA_965363745.1, GCA_965656875.1, GCF_000192865.1, GCF_002155915.1, GCF_002813775.1, GCF_009601025.1, GCF_009720755.1, GCF_017901155.1, GCF_023734135.1, GCF_028689295.1, GCF_036860695.1, GCF_041738855.1, GCF_041915215.1, GCF_048571135.1, GCF_049844595.1, GCF_050053475.1, GCF_051930985.1, GCF_965225885.1 |
| Relatives of the hosts without the module | GCA_002433485.1, GCA_002724675.1, GCA_005776735.1, GCA_005778355.1, GCA_016875315.1, GCA_016875435.1, GCA_023150875.1, GCA_023954745.1, GCA_024229515.1, GCA_030685065.1, GCA_031360505.1, GCA_031370065.1, GCA_033853815.1, GCA_035263845.1, GCA_035500755.1, GCA_035602095.1, GCA_036271035.1, GCA_038224325.1, GCA_039800105.1, GCA_039933215.1, GCA_043750895.1, GCA_046726795.1, GCA_046728075.1, GCA_049273755.1, GCA_903844155.1, GCA_903875225.1, GCA_903885375.1, GCA_903921785.1, GCA_903959175.1, GCA_937891735.1, GCA_943328795.2, GCA_945861635.1, GCA_945862325.1, GCA_947445035.1, GCA_947484175.1, GCA_947486185.1, GCA_947490345.1, GCA_963738945.1, GCA_963741435.1, GCA_963763535.1, GCA_963764025.1, GCA_963805495.1, GCA_963815865.1, GCA_963823185.1, GCA_963837495.1, GCA_964344575.1, GCA_964359125.1, GCA_964416435.1, GCA_964425605.1, GCA_964426935.1, GCA_964436045.1, GCA_964490445.1, GCA_964493735.1 |
| Relatives of the hosts without the module | GCA_964504165.1, GCA_964512225.1, GCA_964512375.1, GCA_964558555.1, GCA_964584075.1, GCA_964596025.1, GCA_964620495.1 |

</details>

## 相关猜想推荐

- **[#7 — 多种微生物中的类 CRISPR 阵列可能捕获完整的外源基因](../../02-gene-editors/c007/README.zh.md)** ([English](../../02-gene-editors/c007/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#225 — 以分离融合 DNA 环著称的解离酶，或许也能在黄杆菌中组装基因盒阵列](../../02-gene-editors/c225/README.zh.md)** ([English](../../02-gene-editors/c225/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#110 — 部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因](../../06-mobile-dna/c110/README.zh.md)** ([English](../../06-mobile-dna/c110/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#243 — 天然 CRISPR 阵列可能从抗噬菌体逆转录酶 DRT2 合成的 DNA 中获取间隔序列](../../02-gene-editors/c243/README.zh.md)** ([English](../../02-gene-editors/c243/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.4 KB | `3c6c1b306cad9542…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 281.4 KB | `fcbdbb03927529fc…` |
| [`figures/ev-hosts-chart.svg`](./figures/ev-hosts-chart.svg) | 证据/实验配图 | 34.5 KB | `4c6382d246c7a74d…` |
| [`figures/ev-neighbours-chart.svg`](./figures/ev-neighbours-chart.svg) | 证据/实验配图 | 18.9 KB | `4852dbde50269b84…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.1 KB | `b057a02a7e1cf5eb…` |

</details>

## 学术引用格式

Claude (2026). *Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between dif-like sites* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/140

```bibtex
@misc{cc_140_2026,
  author = {Claude},
  title = {{Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between dif-like sites}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/140}
}
```
