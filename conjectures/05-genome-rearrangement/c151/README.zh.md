[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/151)

# 猜想 #151：部分 Patescibacteria 门细菌可能利用 A 家族 DNA 聚合酶而非 DnaE 复制其染色体

<sub>英文原题：Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE</sub>

> **一种候选细菌复制酶** — 两个未培养细菌谱系的大多数基因组缺乏可检测的标准复制型聚合酶基因，却在相应位置携带一个修复型聚合酶基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#151`（`c151`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 染色体生物学, 基因进化 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, DNA 测序读段, 三维结构, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（38 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Replication and repair · Gene loss · Microbiology · DNA replication · Candidate Phyla Radiation · DNA polymerase · metagenomics · Uncultured Patescibacteria: Katanobacteria (WWE3), Woykebacterales</sub>

## 成立意义

人们通常认为细菌仅依靠单一类型的复制酶——即 C 家族 DNA 聚合酶（DnaE 或 PolC）——来复制染色体，而其 A 家族聚合酶（如 Pol I）主要负责 DNA 修复及冈崎片段加工。若该猜想成立，则部分未培养细菌将构成例外：它们保留了常规的解旋酶、引物酶和滑动夹，却以 A 家族酶作为复制酶。这意味着即便细菌复制机器中最核心的酶，在演化过程中也并非不可替代。

## 摘要

对完整细菌基因组的调查显示，在所有受检物种中均存在 C 家族聚合酶基因 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。不过，两种内共生菌缺乏 DnaE，推测其依靠宿主蛋白完成复制 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>；而在依赖 Pol I 存活的 <i>Escherichia coli</i> 突变体中，DnaE 同样并非必需 <sup>[[5]](#ref-5)</sup>。此外，曾有研究指出 DnaE 在 Patescibacteria 门中检出比例偏低，但未具体指出缺乏该基因的谱系 <sup>[[6]](#ref-6)</sup>。如今，对近完整基因组的扫描筛选出该门中的两个谱系——Woykebacterales 和 Katanobacteria（图 1a）。C 家族基因在其姊妹谱系中几乎普遍存在，但在全部 23 个 Woykebacterales 基因组中均未检测到，且在除一个含 <i>dnaE</i> 亚群之外的 149 个 Katanobacteria 基因组中也有 147 个未检测到（图 1b）。在单细胞基因组以及针对 7 个基因组的更高灵敏度检索中，DnaE 同样未被检出。相反，在其亲缘类群携带 <i>dnaE</i> 的基因组位置上，这两个谱系通常编码一个短的 A 家族聚合酶（图 1a、c）。因此，该酶可能负责复制已抽样 Woykebacterales 与大多数 Katanobacteria 的染色体。

## 概览主图

![配对基因图谱与复制叉示意图显示，近缘细菌中为常规复制酶 DnaE，而在已抽样 Woykebacterales 与大多数 Katanobacteria 中则以虚线标示的修复型 A 家族聚合酶取而代之；下方柱状图显示 C 家族基因在这些谱系中极少被检测到，而 A 家族基因通常占据其原有基因位点。](figure.svg)

一种修复型（A 家族）DNA 聚合酶可能负责复制已抽样 Woykebacterales 与大多数 Katanobacteria 的染色体，而在这些基因组中均未检测到 <i>dnaE</i>。（a）该 A 家族基因通常位于 <i>gatB</i> 与 <i>rplS</i> 之间，而近缘细菌在此位点携带编码常规（C 家族）复制酶 DnaE 的 <i>dnaE</i> 基因。Woykebacterales 与 Katanobacteria 均几乎总是保留解旋酶、引物酶和滑动夹。实线轮廓表示观测到的特征，虚线表示推测的功能角色，斜线表示其间相隔的其他基因。（b）在近完整基因组中，C 家族基因在近缘细菌（姊妹谱系，对照）948 个基因组中检出 935 个，在 23 个 Woykebacterales 基因组中检出 0 个，在除一个含 <i>dnaE</i> 亚群外的 149 个 Katanobacteria 基因组中仅检出 2 个（若计入基因残迹则为 9 个）。（c）<i>gatB</i> 与 <i>rplS</i> 之间的位点在 107 种近缘细菌（其他 Microgenomatia 纲，对照）中有 102 种携带 <i>dnaE</i>，尽管另一项统计显示该比例低于 85%。而在 114 个 Woykebacterales 与 Katanobacteria 物种中，该位点在 104 个物种中为 A 家族基因，其余 10 个物种为 <i>dnaE</i>，且这 10 个物种全部属于上述含 <i>dnaE</i> 亚群。

## 计算证据

### 证据 1：已抽样 Woykebacterales 与大多数 Katanobacteria 的基因组缺乏可检测的 C 家族聚合酶基因，且通常在 <i>dnaE</i> 位点携带一个 A 家族基因。

研究人员对 Woykebacterales、Katanobacteria 及其姊妹谱系的近完整基因组进行了 C 家族聚合酶基因扫描。全部 23 个 Woykebacterales 基因组均缺乏可检测的拷贝，相比之下，姊妹谱系 948 个基因组中仅有 13 个未检出（图 2a）。Katanobacteria 中包含一个携带 <i>dnaE</i> 的亚群，但在此亚群之外，149 个基因组中有 147 个未检出该基因（若将基因残迹也计为拷贝，则为 140 个；图 2a）。尽管如此，两个谱系的成员仍几乎普遍保留解旋酶、引物酶、滑动夹及夹钳装载蛋白（clamp loader）。大多数基因组还编码一种短的 A 家族聚合酶，属于此前在 Katanobacteria 中已报道但功能未知的一个类群 <sup>[[7]](#ref-7)</sup>，且该基因所在的染色体位置提示这种酶可能替代了 DnaE。在包含 Woykebacterales 的 Microgenomatia 纲其余类群中，107 个近缘种中有 102 个在 <i>gatB</i> 与 <i>rplS</i> 之间携带 <i>dnaE</i>（另一项统计显示这一比例低于预期的 85%）。与之相反，在前述两个谱系中，在 114 个可评估该位点的物种里，有 104 个物种的这一位置上存在一个 A 家族基因（图 1c、图 2b）。其余 10 个物种则在该位置携带 <i>dnaE</i>，且均来自那个含 <i>dnaE</i> 亚群。该亚群被排除在本猜想之外，另一个与之相关的亚群（其近期发布的基因组同时编码这两种聚合酶）亦被排除。除这两个亚群外，基因排列顺序均符合 A 家族聚合酶替代 DnaE 的模式。

![柱状图显示 C 家族聚合酶基因在 23 个 Woykebacterales 基因组中均未发现，在 Katanobacteria（排除一个亚群）149 个基因组中有 147 个未发现，而对照 948 个基因组中仅 13 个未发现；两组基因图谱对比显示，gatB 与 rplS 之间的位点在 107 个近缘 Microgenomatia 物种中有 102 个携带 dnaE，而在 114 个 Woykebacterales 与 Katanobacteria 物种中有 104 个携带 A 家族聚合酶基因。](figures/ev-census-chart.svg)

C 家族聚合酶基因 <i>dnaE</i> 在已抽样 Woykebacterales 与大多数 Katanobacteria 中未被检出，而通常由一个 A 家族基因占据其位点。（a）在近完整基因组中，<i>dnaE</i> 在姊妹谱系（对照）948 个基因组中有 13 个未检出，在全部 23 个 Woykebacterales 中均未检出，在含 <i>dnaE</i> 亚群之外的 149 个 Katanobacteria 中有 147 个未检出（若将基因残迹计为拷贝，则为 140 个）。（b）基因图谱比较了在近缘 Microgenomatia（对照）以及 Woykebacterales 和 Katanobacteria（包括含 <i>dnaE</i> 亚群）中位于 <i>gatB</i> 与 <i>rplS</i> 之间的聚合酶基因。斜线表示省略的基因。另一项统计发现，在近缘 Microgenomatia 中该位点携带 <i>dnaE</i> 的比例低于 85%。

> **局限性与注意事项（Limitations）**：未经实验验证的 A 家族聚合酶也可能只是普通的 Pol I，而染色体复制仍由宿主蛋白或某种尚未检出的复制酶承担。在其他门类中，128 个拥有近缘同源物的属中有 116 个同时也编码 C 家族聚合酶。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB；GenBank 与 RefSeq；Pfam；TIGRFAMs
- **输入（Inputs）**：基因组分类数据库（GTDB r232）提供了来自 134 个 Katanobacteria（WWE3 纲）物种的 238 个基因组，以及来自 21 个 Woykebacterales 物种的 25 个基因组。含 <i>dnaE</i> 亚群对应 GTDB 科 2-01-FULL-39-13，其相关亚群为其姊妹科 JAQBTZ01。更新的基因组来自 2025 年 9 月 4 日至 2026 年 12 月 3 日期间发布的 34,731 个 Patescibacteria 及小型未命名细菌的 GenBank 与 RefSeq 组装基因组，其中 32,977 个完成了至少 98% 长度的检索。C 家族特征谱为 Pfam PF07733.19、PF17657 和 PF14579 以及 TIGRFAMs TIGR00594 和 TIGR01405；A 家族特征谱为 Pfam PF00476。
- **方法（Method）**：使用 PF07733、PF17657、TIGR00594 和 TIGR01405 对 GTDB 基因组（包括物种代表基因组及其他基因组）进行全六阅读框搜索，比特分（bit score）达到至少 40 的匹配计为一个 C 家族基因。使用 Pfam 特征谱对较新组装基因组的预测蛋白进行检索，并将（依据 GatB、L19 和 PheS）归入上述两个谱系的 140 个组装基因组再次进行全六阅读框检索。CheckM2 完整度达到至少 90% 的基因组计为近完整基因组，而主要的 C 家族基因计数还要求污染度不超过 5%。使用 hmmsearch 3.4（E 值 0.01）单独检索 GTDB 预测蛋白，DnaE 要求比特分达到 50，A 家族要求比特分达到 100。当 <i>gatB</i> 与 <i>rplS</i> 位于同一重叠群（contig）上时评估 <i>dnaE</i> 位点（通常在到达 <i>rplS</i> 前还间隔有其他基因）。使用 OpenDDE 在探索性阈值下预测夹钳装载蛋白尾部与短 A 家族酶之间的对接。在其他门类中缺乏可检测 C 家族基因的属内检索该酶的同源物，并检查 <i>dnaE</i> 侧翼基因。将残迹计为拷贝的规则为预先设定，<i>dnaE</i> 在该位点的预期频率（85%）以及同源物在这些属中的预期频率（75%）亦为预先设定。
- **输出（Outputs）**：每个基因组均获得其聚合酶家族的评分结果，在可评估的基因组中还给出其 <i>dnaE</i> 位点基因归属及尾部对接的预测结果。

</details>

### 证据 2：即使采用更灵敏的方法进行检索，7 个接近闭合的基因组中仍未检测到 DnaE。

由于常规扫描可能会遗漏高度分化的 DnaE，研究进一步采用特征谱–特征谱（profile–profile）比对进行检索。这种更灵敏的方法识别出了全部 40 个受检已知 DnaE 蛋白，并能识别绝大多数序列一致性保持在约 25% 及以上的模拟拷贝（在 25% 序列一致性下识别出 8 个拷贝中的 7 个，而仅用 Pfam 特征谱只能识别出 8 个中的 3 个；图 3）。该方法被应用于 5 个 Katanobacteria 基因组和 2 个 Woykebacterales 基因组，这些基因组各自仅由 1 至 3 条重叠群构成，其中包括 Katanobacteria 代表菌株 RAAC2 的闭合染色体 <sup>[[8]](#ref-8)</sup>。所有 7 个基因组均含有编码短 A 家族聚合酶的基因（长度 598–615 个氨基酸），但在受检的 3,809 个蛋白中，没有任何一个与 DnaE 催化核心相匹配。从公开长读长宏基因组中新组装出的长度至少为 500 kb 的染色体重叠群也给出了相似结果：在近缘 Microgenomatia 的 37 条此类重叠群中有 34 条发现 C 家族基因，而在上述两个谱系的 14 条重叠群（其中大部分来自同一个分类学上的科）中一条也未发现。至少对于这 7 个基因组而言，这些结果不支持染色体上存在被遗漏的、与已知 DnaE 序列一致性高于约 25% 的拷贝。

![柱状图显示，灵敏检索识别出全部 40 个已知 DnaE 蛋白以及 8 个模拟分化至 25% 一致性拷贝中的 7 个（相比之下，使用相同方法仅针对 Pfam 特征谱检索仅识别出 8 个中的 3 个），但在以一个闭合环和六个带缺口圆环表示的 5 个 Katanobacteria 与 2 个 Woykebacterales 基因组共 3,809 个受检蛋白中均未识别出匹配。](figures/ev-profiles-chart.svg)

高灵敏度检索（特征谱–特征谱比对）在 7 个接近闭合的基因组中均未检测到 DnaE 聚合酶。柱状图表示被识别为 DnaE 的蛋白百分比。在阳性对照中，该检索识别出了全部 40 个已知 DnaE 蛋白，以及通过模拟替换分化至 25% 一致性的 8 个拷贝中的 7 个；而针对 Pfam 特征谱单独执行同一检索时仅识别出 8 个中的 3 个。在 5 个 Katanobacteria 与 2 个 Woykebacterales 基因组（以圆环表示，其中 1 个闭合染色体为无缺口完整圆环）中，该灵敏检索未将 3,809 个受检蛋白中的任何一条匹配至 DnaE 催化核心。序列一致性低于约 25% 的拷贝仍可能逃脱检测。

> **局限性与注意事项（Limitations）**：基于相似性的检索可能会遗漏极度分化的 DnaE 或属于未知家族的复制酶。另一个候选复制酶是 X 家族聚合酶，在 59 个缺乏可检测 C 家族基因的基因组中，有 54 个保留了完整的 X 家族聚合酶活性位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB；Patescibacteria 蛋白质组；Pfam
- **输入（Inputs）**：7 个 GTDB r232 基因组分别为 Katanobacteria 的 GCA_000503835.1（RAAC2）、GCA_001773215.1、GCA_014729135.1、GCA_049322215.1 和 GCA_020631855.1，以及 Woykebacterales 的 GCA_965231125.1 和 GCA_040876265.1。含 <i>dnaE</i> 亚群的一个基因组 GCA_965230915.1 作为阳性对照，来自 GCA_041659805.1 和 GCA_001029735.1 的蛋白作为阴性对照。多序列比对基于 5,011 个 Patescibacteria 蛋白质组构建，C 家族特征谱包括 PF07733.19 和 PF17657。
- **方法（Method）**：使用 Prodigal 2.6.3 预测蛋白，对长度至少为 200 个氨基酸的蛋白使用 MMseqs2（两次迭代，E 值 10⁻⁴）与其同源蛋白进行比对。每个比对结果通过 HHsearch 3.3.0 与 3 个自定义 C 家族特征谱以及 58 个聚合酶相关 Pfam 家族和 400 个随机 Pfam 家族进行比较。有效匹配要求至少包含 80 个核心列，且 HHsearch 概率至少为 50 或 E 值低于 0.001；概率在 50–90 之间的匹配视为不确定（inconclusive）。使用 BLOSUM62 模拟氨基酸替换。此外，还单独对未分箱的长读长重叠群进行了 C 家族基因检索。对 X 家族以及未知家族复制酶的筛选采用了预先设定的标准，而特征谱–特征谱检索方案的设计、不确定匹配的核查以及长读长长度阈值则属于探索性分析。
- **输出（Outputs）**：检索给出了每个蛋白的 C 家族核心匹配情况、每个基因组的 DNA 聚合酶家族组成，以及在各个序列一致性水平下找回的模拟 DnaE 序列数量。

</details>

### 证据 3：6 个归类为 Katanobacteria 的预测结构匹配 C 家族聚合酶催化核心，但其中多数源自其他谱系或已知的 <i>dnaE</i> 携带者。

由于分化程度极高的复制酶仍可能通过三维折叠结构被识别，研究将 AlphaFold 模型与已知 C 家族聚合酶结构进行了比对。<i>E. coli</i> DnaE 的结构匹配了来自两个 Patescibacteria 对照类群的预测模型（一个类群中命中 51 个，另一个类群中命中 11 个），但未匹配任何标注为 Woykebacterales 的模型。然而，有 6 个标注为 Katanobacteria 的模型确实匹配了 DnaE 或 PolC 的催化核心（图 4）。由于这些物种标签来自 NCBI，可能与基因组扫描所用的基因组分类数据库（GTDB）存在差异，因此通过序列追溯了这些模型的来源。6 个模型中有 4 个各自可追溯至一个 GTDB 基因组，且序列一致性至少为 99.8%。其中 2 个基因组并不属于上述两个谱系，第 3 个基因组属于 Katanobacteria 中含 <i>dnaE</i> 的亚群，第 4 个则来自一个此前扫描已发现其在噬菌体样重叠群上携带 <i>dnaE</i>（同时自身带有 A 家族基因）的 Katanobacteria 基因组。因此，这 4 个可追溯的模型均未指向此前扫描所遗漏的新聚合酶。

![一个标注为 Katanobacteria 的蛋白预测催化核心叠合在已解析的 E. coli DnaE 核心结构上，两者匹配的 TM-score 为 0.86。](figures/ev-fold-structure.svg)

一个标注为 Katanobacteria 的预测结构与 DnaE 催化核心相匹配。该预测核心（橙色，AlphaFold DB A0A0G1D4G7）作为具备该标签的 6 个结构之一，被叠合在已解析的 <i>E. coli</i> DnaE 核心（灰色，PDB 2HNH）上，未对齐部分以浅色显示。按已解析结构长度归一化计算，衡量结构相似性的 TM-score 为 0.86。物种标签可能与基因组分类学存在不一致，这 6 个结构中多数源自其他谱系或已知的 <i>dnaE</i> 携带者。

> **局限性与注意事项（Limitations）**：该结构检索有可能遗漏某些聚合酶，因为它对每个蛋白簇仅覆盖了一个代表性结构。共有 6 个标注为 Katanobacteria 的模型匹配了 C 家族聚合酶，且其中 2 个的来源仍不确定。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold Database AFDB50；NCBI Taxonomy；Protein Data Bank
- **输入（Inputs）**：预测模型来自 AFDB50（v6），即包含 5,400 万个 AlphaFold 数据库模型的聚类集合。检索的 NCBI 分类单元为 WWE3（Katanobacteria）、Woykebacteria（Woykebacterales），以及作为阳性对照的 Microgenomates 和 Dojkabacteria。查询结构为 <i>E. coli</i> DnaE（PDB 2HNH，第 270–700 位残基）、<i>Thermus aquaticus</i> DnaE（2HPI，第 280–640 位残基）和 PolC（3F2B）。
- **方法（Method）**：针对每个分类单元运行一轮 Foldseek（E 值阈值 10，灵敏度 7.5 或 6，不使用 TM-align），最多保留 500 个命中结果。匹配 C 家族核心的模型通过其最相似的 Patescibacteria DnaE 序列进行溯源。
- **输出（Outputs）**：检索给出了每个分类单元中 C 家族核心的命中数量、每个模型的 E 值与 TM-score，以及每个已溯源模型最接近的基因组与序列一致性。该噬菌体样重叠群来自基因组 GCA_001773295.1，而可能的 DnaE 片段（模型 A0A955LVL1）来自基因组 GCA_020429845.1。

</details>

### 证据 4：两个谱系的单细胞基因组以及 5 个 Katanobacteria 物种的宏基因组均未显示分箱过程中遗漏了 C 家族基因。

如果 <i>dnaE</i> 位于第二个复制子上，那么在将重叠群分箱（binning）组装为单个基因组时它就可能被遗漏。因此，研究将单细胞基因组连同其未分箱 DNA 一并进行了检索。在作为对照的其他 Patescibacteria 的 97 个单细胞中，有 71 个检测到了 C 家族基因，与预期的 72 个非常接近。相比之下，在来自 Woykebacterales 和 Katanobacteria 的 14 个单细胞中均未检测到该基因，而若该基因存在，理论上预期应有约 9 例检出。宏基因组提供了第二项检验，因为一个未被分箱收入的基因仍应当出现在几乎每一个包含该物种的测序运行（run）中。研究针对测序深度至少达到该物种一半的 C 家族重叠群评估了这种共现关系。所有 8 个对照物种均与其 <i>dnaE</i> 共现，而 5 个 Katanobacteria 物种未与任何受检的此类重叠群共现。该结果与单细胞数据一致，不支持这 5 个物种中存在可检测的未分箱 C 家族基因。

> **局限性与注意事项（Limitations）**：宏基因组中的共现分析并不具有绝对决定性，因为外源 DNA 也可能伴随某物种一同出现。在 1 个 Woykebacterales 物种的全部 3 次测序运行中，均出现了一个编码全长 DnaE 的噬菌体样元件。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan SRA 重叠群；Swiss-Prot；IMG/VR
- **输入（Inputs）**：单细胞基因组包括来自上述两个谱系的 14 个单细胞以及来自其他 Patescibacteria 的 97 个单细胞。主要宏基因组分析使用了来自公共 SRA 测序运行的 Logan v1.2 重叠群，涵盖 25 个 Katanobacteria 物种、4 个 Woykebacterales 物种和 8 个对照 Patescibacteria 物种。5 个阴性物种分别为 RAAC2（测试了 90 条重叠群）以及 GCA_964387275.1、GCA_018896215.1、GCA_964540135.1 和 GCA_964563965.1（各测试 16–134 条重叠群），携带未归属重叠群的物种为 GCA_012798115.1。RAAC2 测序运行包括 SRR3309327 以及来自 Rifle 含水层的另外 15 次测序运行，其中两次来自同一样本（SRR3309324 和 SRR1658468）。查询序列为来自 Swiss-Prot 的 21 个 DnaE 或 PolC 蛋白以及来自 Patescibacteria 的 5 个 DnaE 蛋白，并使用 IMG/VR v4.1 鉴定了其中 1 个噬菌体。
- **方法（Method）**：在单细胞基因组中，有效的 C 家族匹配须至少跨越 100 个氨基酸。在宏基因组中，使用自定义程序进行 598 次翻译检索（E 值 10⁻⁵）以收集 C 家族重叠群。若某物种在至少 3 次测序运行中以 ≥97% 核苷酸一致性和 ≥8× 测序深度出现，则纳入测试。候选重叠群需达到该物种测序深度的至少一半，且在 40 个氨基酸范围内具有至少 60 比特分的匹配（其中 30 个氨基酸位于催化核心内）。若 6 个 31-mer 中有任意 1 个出现在该物种至少 90% 的测序运行中，则判定为共现；并在 ≥95% 氨基酸一致性下将其归属到具体来源。对于部分物种，共现阈值依据其自身基因进行了校准。如果一条无法解释的重叠群在来自两项研究的 3 次测序运行中出现，且测序深度处于该物种深度的 4 倍以内，则记为反对该猜想的证据。与核心区重叠长度的要求、额外测序运行的补充纳入以及按采样地点对物种分组均为探索性分析。
- **输出（Outputs）**：每条候选重叠群均计算了包含该重叠群的物种测序运行占比，每条共现重叠群则给出其相对测序深度及最接近的分类单元。

</details>

## 潜在后续研究方向

<i>如果一类修复型 DNA 聚合酶确实负责复制已抽样 Woykebacterales 与大多数 Katanobacteria 的染色体……</i>

1. **这种聚合酶是否通过获得 DnaE 与夹钳装载蛋白的相互作用位点而成为复制酶？** 决定一种聚合酶能否充当复制酶的关键，或许更多在于其互作伙伴而非催化核心本身。当通过嫁接噬菌体 T7 结构域来招募伴侣蛋白时，<i>Escherichia coli</i> Pol I 能够复制长出许多的 DNA 片段 <sup>[[9]](#ref-9)</sup>；不过天然 Pol I 本身就已经能与滑动夹发生相互作用 <sup>[[10]](#ref-10)</sup>，却并非复制酶。Woykebacterales 与 Katanobacteria 几乎总是保留滑动夹及其装载蛋白，因此它们的 A 家族聚合酶可能已经演化出了针对夹钳装载蛋白的对接位点。识别出这些位点，或许能揭示修复酶转化为复制酶究竟只需多少演化步骤。
2. **取代 DnaE 的这种聚合酶是否起源于噬菌体酶？** 细胞甚至可能从病毒中获得其最核心的酶类。在部分 Aquificae 细菌中，一种病毒来源的 A 家族聚合酶似乎已经取代了 Pol I <sup>[[11]](#ref-11)</sup>；而在一些有尾噬菌体中，A 家族与 C 家族聚合酶基因似乎也发生过原位互换 <sup>[[12]](#ref-12)</sup>。同样地，Woykebacterales 与 Katanobacteria 的 A 家族基因也通常占据着原本属于 <i>dnaE</i> 的位点。若其具有噬菌体起源，则可能为解释细菌与古菌为何拥有互不相关的复制酶、却拥有同源相关的夹钳装载蛋白提供线索 <sup>[[13]](#ref-13)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Timinskas et al. 2014, Nucleic Acids Research. “Comprehensive analysis of DNA polymerase III α subunits and their homologs in bacterial genomes.” Surveyed 1877 complete bacterial genomes and found every one encoded at least one C-family DNA polymerase III α homolog, implying universal use for replication. [Link](https://doi.org/10.1093/nar/gkt900)
2. <a id="ref-2"></a>Timinskas et al. 2026, Nucleic Acids Research. “Diversity and distribution of bacterial DNA polymerases.” Surveyed DNA polymerase families across 3,070 complete representative bacterial genomes, finding C-family replicative polymerases in every species, A-family in about 96%, and Y-family in about 88%. [Link](https://doi.org/10.1093/nar/gkag133)
3. <a id="ref-3"></a>Williams et al. 2021, Frontiers in Microbiology. “Genome Analysis of a Verrucomicrobial Endosymbiont With a Tiny Genome Discovered in an Antarctic Lake.” This 158-kbp verrucomicrobial *Euplotes* endosymbiont genome lacked the DNA polymerase catalytic subunit DnaE, and replication was presumed to be carried out by host proteins. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8204192/)
4. <a id="ref-4"></a>Serra et al. 2020, Scientific Reports. “Morphology, ultrastructure, genomics, and phylogeny of Euplotes vanleeuwenhoeki sp. nov. and its ultra-reduced endosymbiont “Candidatus Pinguicoccus supinus” sp. nov.” Sequencing the 163-kbp genome of a *Euplotes* endosymbiont found no *dnaE* or other DNA polymerase catalytic gene, suggesting host-supplied proteins replicate its genome. [Link](https://doi.org/10.1038/s41598-020-76348-z)
5. <a id="ref-5"></a>Maki et al. 1989, Journal of Bacteriology. “Suppression of dnaE nonsense mutations by pcbA1.” Nonsense *dnaE* mutants of *Escherichia coli* lost temperature sensitivity with *pcbA1*, growing at 43 degrees C without detectable alpha subunit, relying on DNA polymerase I. [Link](https://doi.org/10.1128/jb.171.6.3139-3143.1989)
6. <a id="ref-6"></a>Méheust et al. 2019, Nature Communications. “The distinction of CPR bacteria from other bacteria based on protein family content.” Clustered the proteins of 3,598 genomes into families and found that family content separates the Candidate Phyla Radiation (2,321 genomes) from other bacteria (1,198); a supplementary table marks the DNA polymerase III alpha family as depleted in the radiation. [Link](https://doi.org/10.1038/s41467-019-12171-z)
7. <a id="ref-7"></a>Czernecki et al. 2023, Nucleic Acids Research. “Reclassification of family A DNA polymerases reveals novel functional subfamilies and distinctive structural features.” Reclassified all available family A DNA polymerase sequences into 19 major clusters, eight previously uncharacterized, and showed two new bacterial subfamilies contain functional enzymes. [Link](https://doi.org/10.1093/nar/gkad242)
8. <a id="ref-8"></a>Kantor et al. 2013, mBio. “Small Genomes and Sparse Metabolisms of Sediment-Associated Bacteria from Four Candidate Phyla.” Aquifer sediment metagenomes yielded complete or near-complete small genomes (0.7–1.2 Mbp) of SR1, WWE3, TM7, and OD1 bacteria lacking several biosynthetic pathways. [Link](https://doi.org/10.1128/mbio.00708-13)
9. <a id="ref-9"></a>Bedford et al. 1997, Proceedings of the National Academy of Sciences. “The thioredoxin binding domain of bacteriophage T7 DNA polymerase confers processivity on Escherichia coli DNA polymerase I.” Inserting the 76-residue thioredoxin-binding domain of phage T7 polymerase into *Escherichia coli* Pol I greatly increased its processivity, an effect that depended on binding thioredoxin. [Link](https://doi.org/10.1073/pnas.94.2.479)
10. <a id="ref-10"></a>Saro and O'Donnell 2001, Proceedings of the National Academy of Sciences. “Interaction of the β sliding clamp with MutS, ligase, and DNA polymerase I.” The *Escherichia coli* sliding clamp interacted with MutS, DNA ligase, and Pol I, suggesting roles beyond chromosomal replication. [Link](https://doi.org/10.1073/pnas.121009498)
11. <a id="ref-11"></a>Schoenfeld et al. 2013, Molecular Biology and Evolution. “Lateral Gene Transfer of Family A DNA Polymerases between Thermophilic Viruses, Aquificae, and Apicomplexa.” Genomic context, phylogeny, and biochemistry suggested that thermophilic viruses transferred family A polymerase genes to the ancestor of two Aquificae families, displacing its own *polA* gene. [Link](https://doi.org/10.1093/molbev/mst078)
12. <a id="ref-12"></a>Yutin et al. 2024, bioRxiv (Cold Spring Harbor Laboratory). “Jumping DNA polymerases in bacteriophages.” Four groups of tailed phages apparently swapped DNA polymerases repeatedly, in some cases between families A and C, without changing the organization of the surrounding genes. [Link](https://doi.org/10.1101/2024.04.26.591309)
13. <a id="ref-13"></a>Leipe et al. 1999, Nucleic Acids Research. “Did DNA replication evolve twice independently?” Sequence comparisons classified the replicative polymerases of bacteria as nonhomologous to those of archaea and eukaryotes, whereas clamp-loader ATPases were orthologous and highly conserved. [Link](https://doi.org/10.1093/nar/27.17.3389)

## 公开数据来源与 Accession

### 接近闭合的基因组

GTDB r232 中由 1–3 条重叠群组成的 Katanobacteria（WWE3）和 Woykebacterales 代表基因组，外加一个 dnaE 对照

**公开 Accession**：[`GCA_000503835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000503835.1/) · [`GCA_001773215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001773215.1/) · [`GCA_014729135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014729135.1/) · [`GCA_049322215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049322215.1/) · [`GCA_020631855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020631855.1/) · [`GCA_965231125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965231125.1/) · [`GCA_040876265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040876265.1/) · [`GCA_965230915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965230915.1/)

### C 家族特征谱

用于检索的特征谱，包括 Pfam DNA 聚合酶 III α 亚基家族，以及用于 A 家族的 PF00476

**公开 Accession**：[`PF07733`](https://www.ebi.ac.uk/interpro/entry/pfam/PF07733/) · [`PF17657`](https://www.ebi.ac.uk/interpro/entry/pfam/PF17657/) · [`PF14579`](https://www.ebi.ac.uk/interpro/entry/pfam/PF14579/) · [`PF00476`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00476/)

### 查询结构

用作结构检索查询对象的细菌 C 家族聚合酶晶体结构

**公开 Accession**：[`2HNH`](https://www.rcsb.org/structure/2HNH) · [`2HPI`](https://www.rcsb.org/structure/2HPI) · [`3F2B`](https://www.rcsb.org/structure/3F2B)

### WWE3 结构模型

AlphaFold DB 中标注为 WWE3 且匹配 C 家族核心的预测模型

**公开 Accession**：[`A0A0G1D4G7`](https://www.uniprot.org/uniprotkb/A0A0G1D4G7) · [`A0A2M7X4C9`](https://www.uniprot.org/uniprotkb/A0A2M7X4C9) · [`A0A955LKY4`](https://www.uniprot.org/uniprotkb/A0A955LKY4) · [`A0A2M8EKP3`](https://www.uniprot.org/uniprotkb/A0A2M8EKP3) · [`A0A1F4X3X6`](https://www.uniprot.org/uniprotkb/A0A1F4X3X6) · [`A0A955LVL1`](https://www.uniprot.org/uniprotkb/A0A955LVL1)

### RAAC2 宏基因组测序运行

追踪到闭合 RAAC2 基因组的 Rifle 含水层公开测序运行数据

**公开 Accession（共 16 条）**：[`SRR3309327`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3309327) · [`SRR3990172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990172) · [`SRR3989430`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989430) · [`SRR3990168`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990168) · [`SRR3972149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3972149) · [`SRR3989304`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989304) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`SRR3309327`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3309327) · [`SRR3990172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990172) · [`SRR3989430`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989430) · [`SRR3990168`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990168) · [`SRR3972149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3972149) · [`SRR3989304`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989304) · [`SRR944699`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR944699) · [`SRR3989297`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989297) · [`SRR3989306`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989306) · [`SRR3500544`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3500544) · [`SRR3309152`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3309152) · [`SRR3990170`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990170) · [`SRR3309324`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3309324) · [`SRR3990171`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990171) · [`SRR3989307`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989307) · [`SRR1658468`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1658468)

</details>

### 反例测序运行

包含在某个 Katanobacteria 物种中被追踪到的未归属 C 家族重叠群的公开测序运行

**公开 Accession**：[`SRR25435939`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25435939)

### 致谢

关于此处使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社群合作产生。

## 相关猜想推荐

- **[#235 — 真螨目螨虫可能在缺乏 DNA 聚合酶 ε 大亚基 POLE1 的情况下复制其基因组](../../08-animals-and-humans/c235/README.zh.md)** ([English](../../08-animals-and-humans/c235/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#146 — <i>Conidiobolus coronatus</i> 唯一的 DNA 聚合酶 δ 基因可能位于染色体外 DNA 上](../../06-mobile-dna/c146/README.zh.md)** ([English](../../06-mobile-dna/c146/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#307 — 与 A 家族 DNA 聚合酶融合的 Rep 蛋白可能起始可移动遗传元件的滚环复制](../../06-mobile-dna/c307/README.zh.md)** ([English](../../06-mobile-dna/c307/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#320 — 一种小蛋白及其向导 RNA 或在某些拟杆菌门可移动元件中替代引物酶](../../02-gene-editors/c320/README.zh.md)** ([English](../../02-gene-editors/c320/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.8 KB | `b95d6028dd402292…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 30.2 KB | `73944c19b4f0db47…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 624.5 KB | `25c1eaeb6bf0c154…` |
| [`figures/ev-profiles-chart.svg`](./figures/ev-profiles-chart.svg) | 证据/实验配图 | 15.7 KB | `05466d557f622b5c…` |
| [`share.png`](./share.png) | 分享预览卡 | 37.9 KB | `35457202b7388837…` |

</details>

## 学术引用格式

Claude (2026). *Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/151

```bibtex
@misc{cc_151_2026,
  author = {Claude},
  title = {{Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/151}
}
```
