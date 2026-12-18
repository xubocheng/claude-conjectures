[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/269)

# 猜想 #269：多种细菌中编码于 sigma 因子旁的蛋白可能是一种微型 RNA 聚合酶

<sub>英文原题：A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase</sub>

> **紧凑型 RNA 聚合酶同源物** — 约 240 种细菌中存在由 RNA 聚合酶两个最大亚基精简融合而成的蛋白，它可能合成短链 RNA 或主要在无模板条件下合成 RNA。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#269`（`c269`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因进化, 蛋白质结构, 基因调控 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（26 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Protein folds · Microbial genomics · Transcription biology · RNA polymerase · ECF sigma factor · metagenome-assembled genomes · Mostly uncultured bacteria of at least nine phyla</sub>

## 成立意义

细菌利用多亚基 RNA 聚合酶转录其基因，该酶的催化核心由两个大亚基 β 和 β′ 构成。除了这种常规聚合酶外，一些物种还将该催化核心的一个小得多的版本编码为单一蛋白。如果这一猜想成立，该蛋白将是一种微型聚合酶，它并不转录基因，而是合成短链 RNA 或主要在无模板条件下构建 RNA。无论哪种功能，都将拓展聚合酶核心在基因转录之外（例如 RNA 沉默）的已知用途。

## 摘要

多亚基聚合酶的单蛋白近缘物已被报道 <sup>[[1]](#ref-1)</sup>，其中之一——前噬菌体酶 YonO——负责转录噬菌体基因 <sup>[[2]](#ref-2)</sup>。如今基因组检索发现，约 240 种细菌（其中大多数尚未培养）除常规亚基外，还编码一个紧凑且融合的 β 与 β′ 同源物（图 1a）。该同源物通常紧邻编码在一个胞外功能（ECF）家族 sigma 因子的下游。在对八个完整细菌门的扫描中，167 个全长同源物中有 161 个在其上游三个基因范围内存在 ECF sigma 基因，而同等大小的对照基因中这一比例仅为 0.8%（图 1b）。蛋白序列比对显示，该同源物自身几乎总是保留催化天冬氨酸残基，并且在多亚基聚合酶接触 RNA 的位点上高度保守。然而，与 YonO 不同的是，该同源物在接触 DNA 模板的位点上的保守性并不高于随机期望水平。因此，该同源物可能是一种合成短链 RNA 或主要进行无模板 RNA 合成的微型 RNA 聚合酶。

## 概览主图

![上方示意两个大基因编码负责转录 DNA 的常规 RNA 聚合酶，而 sigma 基因旁的一个额外融合基因编码推测的微型聚合酶——其具有保守的催化天冬氨酸和 RNA 接触位点，但模板接触位点保守性较差，可能合成短链 RNA 或主要在无模板条件下合成 RNA；下方为 sigma 配对情况和接触位点保守性的柱状图。](figure.svg)

RNA 聚合酶亚基 β 和 β′ 的融合同源物可能是一种合成短链 RNA 或主要进行无模板合成的微型聚合酶。（a）约 240 种细菌在常规聚合酶（在 <i>E. coli</i> 中 β 与 β′ 共计 2,749 个残基）之外，还编码该同源物（约 1,040 个残基）。三角形标记常规聚合酶接触 RNA 或模板 DNA 的位点，D 标记催化天冬氨酸。虚线表示推测，因 RNA 合成尚未经过实验验证。（b）167 个同源物基因中有 161 个在其上游三个基因范围内存在胞外功能（ECF）sigma 因子基因，而同等大小的对照基因中仅为 0.8%。（c）柱状图表示在随机抽取的同等包埋程度残基集合中，保守性低于接触位点的集合所占百分比（50% 为随机水平）。该同源物的 RNA 接触位点保守性高于 100% 的随机集合，而其模板接触位点（19 个位点）仅高于 23% 的随机集合，但仍不能排除模板利用的可能性。作为阳性对照的噬菌体聚合酶 YonO（用于转录噬菌体基因）其模板接触位点保守性高于 99.8% 的随机集合。

## 计算证据

### 证据 1：241 种细菌的基因组编码一个融合的 RNA 聚合酶 β 与 β′ 同源物，且几乎总是位于一类独特 ECF sigma 基因的下游。

在基因组分类数据库（GTDB）中，该同源物出现在至少九个细菌门中，主要来自宏基因组组装基因组。全长蛋白约含 1,040 个残基，而 <i>Escherichia coli</i> 的 β 与 β′ 亚基合计有 2,749 个残基（图 1a）。它并未取代常规亚基——在所有检视的 53 个单重叠群（single-contig）基因组中，常规亚基也均有编码。在该同源物上游，在组装出该区域的 212 个物种中有 207 个存在胞外功能（ECF）sigma 基因，且通常即为紧邻基因（图 2a）。反之，当以其中一种 sigma 因子作为检索序列时，全部 146 个匹配结果均编码于该同源物旁；以第二个检索序列进行检索时，大多数匹配结果亦是如此。与该同源物配对的 sigma 基因在两方面不同于其最相近的未配对近缘基因。第一，一个候选启动子基序（GAAC-N15–17-GTGTC）出现在 22 个配对基因中的 21 个之前，但在 57 个未配对基因中一个也未出现（图 2b）。第二，在检视的大多数未配对基因（47 个中的 39 个）下游紧接的并非该同源物，而是一个已知或推断的抑制性抗 sigma 因子基因（图 2b）。综上所述，这些结果指向一个专一性的 ECF 类群：该类群极少在没有该同源物的情况下出现，而该同源物基因恰好占据了通常由抗 sigma 基因所处的位置。

![基因图谱与柱状图显示：212 个物种中有 207 个在 RNA 聚合酶同源物上游存在 ECF sigma 基因；47 个未配对 sigma 基因中有 39 个下游存在抗 sigma 基因；一个候选启动子基序出现在 22 个配对 sigma 基因中的 21 个之前，而在 57 个未配对 sigma 基因之前均未出现。](figures/ev-pairing-chart.svg)

RNA 聚合酶 β 和 β′ 的融合同源物几乎总是编码在一个独特类型胞外功能（ECF）sigma 基因的下游。（a）在组装出该区域的 212 个物种中，有 207 个在同源物上游存在 ECF sigma 基因。（b）配对 sigma 基因位于该同源物上游，而其最相近的未配对近缘基因（对照）通常位于已知或推断的抗 sigma 基因上游。一个候选启动子基序（N 代表任意核苷酸）位于 22 个配对基因中的 21 个上游以及 57 个未配对基因中的 0 个上游，但在另一组同源物中严格匹配的基序较为罕见。基因未按比例绘制。

> **局限性与注意事项（Limitations）**：配对关系并不能确立聚合酶功能，因为该同源物所处的位置也同样符合类抗 sigma 蛋白的特征。在另一组数据中，169 个同源物中有 160 个缺乏对该候选启动子基序的严格匹配（其中 90 个具有变体基序）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组；原核生物基因组组装序列
- **输入（Inputs）**：来自 199,923 个 GTDB r232 代表性基因组中 241 个基因组的 257 个同源物；用于八个完整门扫描的 12,182 个基因组；以及来自 19,976 个原核生物基因组的 180,630 个 ECF 大小的 sigma 基因。
- **方法（Method）**：使用 pyhmmer 搜索同源物和 sigma 因子，检索策略为谱隐马尔可夫模型（profile HMM）或单一 sigma 因子作为查询序列（后者 E 值阈值为 1e−10）。同源物检索结果上限设为 250 或 500 个匹配，且八门扫描仅统计位于同一条链上的 sigma 基因。未配对 sigma 因子按与由 206 个配对 sigma 因子构建的谱模型之间的相似度进行排序。在 16 个（预先指定的）谱系以及 105 个属中按基序检索靶基因，并以 SigL、sigma-W 和 sigma-E 作为阳性对照。无基序检索则以 SigL、YonO 和 T7 作为阳性对照。
- **输出（Outputs）**：每个同源物上游是否存在 ECF sigma 基因；每个 sigma 基因的谱模型得分、启动子基序及其下游邻近基因。

</details>

### 证据 2：蛋白序列比对显示，该同源物几乎总是保留催化天冬氨酸，且在 RNA 接触位点保守性高于随机水平，但在模板接触位点不然。

来自 GTDB 的同源物缺失了 flap 结构域、lobe 2 以及触发环（trigger loop），但保留了桥螺旋（bridge helix）以及聚合酶活性位点的两个双 psi β 桶（double-psi β-barrel）结构域。几乎所有全长同源物都含有三个催化天冬氨酸，包括结合金属离子的 D462 和 D464——在更广泛数据集的 2,072 个同源物中，有 2,054 个同时存在这两个残基（图 3a）。在保留这些残基方面，该同源物类似于分化程度较高的双桶聚合酶 <sup>[[3]](#ref-3)</sup>，而不同于 <i>Beggiatoaceae</i> 中可能无功能的 β′ 样蛋白 <sup>[[4]](#ref-4)</sup>。在所检测的五个门中，该同源物也受到纯化选择作用（18 个属中 dN/dS 为 0.12–0.23，另有一个属为 0.53），这不支持基因退化假说。随后，将多亚基聚合酶中接触 RNA 或 DNA 模板的位点按保守性相对于同等包埋程度的随机残基集合进行排序。在该同源物中，RNA 接触位点的保守性高于每一个随机集合（图 1c、3b）。沿 DNA 行进的聚合酶也应当使其模板接触位点保持保守，前噬菌体聚合酶 YonO 的模板接触位点保守性就高于 99.8% 的随机集合。然而，该同源物的模板接触位点保守性仅高于 23% 的集合，且在六个比对集中均未表现出高于随机水平的保守性（图 1c、3b）。RNA 接触位点与模板接触位点之间的这种反差，更符合生成短链产物或主要无模板产物的功能特征，而非转录完整基因。

![一小段比对图下方的柱状图显示 2,072 个同源物中有 2,054 个保留了两个结合金属离子的天冬氨酸；两个接触位点示意图下方的柱状图则显示，该同源物的 RNA 接触位点保守性高于所有随机残基集合，而其模板接触位点仅高于 23%，对比随机水平 50% 以及噬菌体聚合酶 YonO 模板接触位点的 99.8%。](figures/ev-conservation-chart.svg)

RNA 聚合酶 β 和 β′ 的紧凑同源物几乎总是保留催化天冬氨酸（D），且在 RNA 接触位点保守性高于随机水平，但在模板接触位点则不然，不过仍存在利用模板的可能。（a）在 2,072 个同源物中，有 2,054 个（99.1%）保留了两个结合金属离子的天冬氨酸（按 <i>E. coli</i> 编号）。（b）接触位点指多亚基聚合酶接触 RNA 或模板 DNA 的位置。该同源物的 RNA 与模板接触位点保守性分别高于 100% 和 23% 的同等包埋程度随机残基集合（随机期望为 50%）。阳性对照 YonO（一种转录噬菌体基因的聚合酶）的模板接触位点保守性高于 99.8% 的此类集合。

> **局限性与注意事项（Limitations）**：保守性并不能确立 RNA 合成活性，因为即使缺失催化天冬氨酸的演化支也表现出纯化选择。不足一半的同源物保留了全部活性位点残基，且缺失触发环，因此其催化活性可能较慢。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组；PDB 与 UniProt 参考序列；SRA RNA-seq 文库
- **输入（Inputs）**：来自 GTDB r232 的 192 个全长同源物（900–1,200 个残基），以及用于天冬氨酸计数的来自公共基因组与宏基因组的最多 2,072 个同源物。以 <i>E. coli</i> β 与 β′（PDB 6ALH）和 YonO（UniProt O31945）作为参考。RNA-seq 文库包括来自项目 PRJNA743546 的四个文库。
- **方法（Method）**：对经比对的同源物评估结构元件以及 12 个活性位点残基（β E813、D814、K1065、K1073、R1106 和 H1237；β′ R425、N458、D460、D462、D464 和 R780；按 <i>E. coli</i> 编号）。将每类接触位点与包埋程度相匹配的随机残基集合进行比较。在近缘演化支内将接触位点的替换速率与同等包埋残基进行比较，并在不使用密码子模型的情况下跨另外 168 个谱系进行比较。在各属内以 dN/dS 估计选择压力。
- **输出（Outputs）**：每个同源物的活性位点残基与结构元件；每类接触位点及聚合酶家族的保守性百分位数；每个属的 dN/dS 值。

</details>

### 证据 3：该同源物的结构模型重现了 <i>E. coli</i> RNA 聚合酶中催化天冬氨酸的排布，但未能高置信度预测其与 sigma 因子的结合。

AlphaFold DB 中一个同源物的结构模型与 <i>E. coli</i> 的 β 和 β′ 亚基高度吻合（TM-score 为 0.94），且三个催化位点上均存在天冬氨酸。相比之下，这两个亚基用来结合 sigma 因子的两个表面却保存较差。其中一个表面——β flap——在序列覆盖该区域的每一个同源物中均缺失。另一个表面——β′ 卷曲螺旋（coiled coil）——在所有检视的 191 个同源物中均缺失朝向 sigma 的残基 R275 和 E295，尽管其通常保留了 R278。随后，使用预测程序 OpenDDE 对三个配对 sigma 因子分别与其两个潜在伴侣（该同源物或多亚基聚合酶）进行复合物建模。在与该同源物结合的全部 45 个模型中，sigma 因子均对接到卷曲螺旋上，但置信度低于其与多亚基聚合酶的对接（预测误差为 8.3–15.7 Å，而多亚基聚合酶为 3.5–4.8 Å）。结合结合面的改变，这些模型提示该 sigma 因子更可能与多亚基聚合酶协同工作，而非与该同源物结合。

> **局限性与注意事项（Limitations）**：与 <i>E. coli</i> 结构的吻合并不构成独立证据，因为 AlphaFold 可能正是基于相关聚合酶亚基建立的模型。预测的 sigma 对接缺乏特异性，因为 9 个阴性对照中也有 3 个发生了对接。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB 模型；PDB RNA 聚合酶结构；GTDB sigma 序列
- **输入（Inputs）**：AlphaFold DB 模型 A0A1F6CQV8；<i>E. coli</i> RNA 聚合酶（PDB 6ALH）；sigma–同源物配对及其各自基因组中的多亚基聚合酶与其他 ECF sigma 因子；以及两个天然存在的 sigma–同源物融合蛋白。
- **方法（Method）**：使用 TM-align 进行结构叠合，并以模型长度对得分进行归一化。结合序列比对运行 OpenDDE 0.17.1。在无序列比对条件下使用 ESMFold2（公开权重）对三组配对进行预测，并在第二项测试中对每个融合蛋白运行五次。对接判定标准预先设定。阴性对照为其他 ECF sigma 因子，在 OpenDDE 中还包含一个古菌卷曲螺旋。共变分析在两个各含 1,651 对序列的比对中进行。
- **输出（Outputs）**：结构叠合的 TM-score 与匹配残基数；每个预测复合物的 sigma 位置、预测误差以及界面得分（ipSAE）。

</details>

### 证据 4：53 个物种的单重叠群基因组将该同源物基因定位于染色体上，其中 51 个物种在其上游存在 sigma 基因，但该基因对是否具有可移动性仍无定论。

重组酶和接合转移基因可标记整合元件（例如编码聚合酶 YonO 的前噬菌体 <sup>[[2]](#ref-2)</sup>），但在所分析的 53 个基因座中的任何一个周围 DNA 中均未发现此类基因（图 4a）。数据库检索同样未在质粒或病毒中发现该同源物。例如，在对 GTDB 与病毒数据库 IMG/VR <sup>[[5]](#ref-5)</sup> 的联合检索中，255 个高分同源物无一来自病毒，而 YonO 的 500 个匹配结果中有 428 个来自病毒（图 4a）。在属内，该基因对通常占据相同的基因组位置，且在所有 20 个可评估的属中，同义替换分歧度均提示该同源物呈垂直遗传。然而在细菌科之间，该同源物的系统发育树显示出水平转移迹象，且至少有一次是与 sigma 基因共同转移。在 13 个属中的 11 个属内，该基因对周围的基因排列顺序保守性也低于其他 ECF sigma 基因周围（<i>P</i> = 0.022），这不支持其在染色体上的稳定驻留。按这一指标衡量，该同源物（共享基因的第 36 百分位中位数）甚至低于重组酶、接合转移和噬菌体基因（第 46 百分位），但高于整体可移动元件基因（第 14 百分位；图 4b）。因此，该基因对表现出移动迹象，但尚未找到携带它的可移动元件。

![放大的细菌染色体片段显示 53 个物种的 ECF sigma 和同源物基因周围 20 kb 内未发现重组酶或接合转移基因；柱状图显示 255 个同源物中 0 个为病毒来源，对比噬菌体 YonO 的 500 个匹配中有 428 个为病毒来源；第二张柱状图将该同源物周围的基因排列保守性置于第 36 百分位，低于其他 ECF sigma 基因（第 50 百分位）以及重组酶、接合转移和噬菌体基因（第 46 百分位），但高于整体可移动元件基因（第 14 百分位）。](figures/ev-residence-chart.svg)

RNA 聚合酶 β–β′ 同源物与胞外功能（ECF）sigma 基因位于染色体上，但其可移动性仍未解决。（a）在上下游 20 kb 范围内未发现重组酶或接合转移基因（未按比例绘制），这一结果与随机情况相容。255 个同源物中无一为病毒来源，而噬菌体聚合酶 YonO 的 500 个匹配中有 428 个来自病毒。（b）在近缘基因组共享的基因中，该同源物周围基因排列保守性的中位百分位数为 36，相比之下其他 ECF sigma 基因的为 50（符号检验，<i>P</i> = 0.022），重组酶、噬菌体及接合转移基因为 46，全部可移动元件基因为 14。

> **局限性与注意事项（Limitations）**：附近未发现重组酶或接合转移基因并不能排除可移动性，因为该扫描会漏检大多数已知的可移动元件。在其中一个细菌门中，富含转座酶的基因组邻域（一种可能的可移动性标志）在该基因对周围显著富集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 与 NCBI 基因组；IMG/VR v4.1；PLSDB 与 IMG/PR 质粒数据库
- **输入（Inputs）**：来自 15 个属的 53 个单重叠群 GTDB r232 基因组，连同同属近缘基因组及 6 个更新的基因组（包括 GCA_977926405.1）；用于可移动区域评分的 134 个基因组；用于防御系统扫描的来自 47 个属的 119 个基因座；以来自 13 个门的 17 个同源物检索 IMG/VR v4.1；以及来自 PLSDB 和部分 IMG/PR 的质粒序列。以 YonO（O31945）、<i>E. coli</i> K-12（GCF_000005845.2）和 <i>Bacillus subtilis</i> 168（GCF_000009045.1）作为对照。
- **方法（Method）**：扫描每对基因上下游 20 kb 范围内的序列以识别防御系统和 Pfam 可移动元件结构域，并将结构域计数与基因组背景速率进行检验（泊松-二项检验）。对 IMG/VR 和 GTDB 的联合检索上限设为 500 个匹配，并统计得分至少为 300 bits 的同源物。同线性（synteny）得分基于前后 15 个基因范围内的双向最佳命中（DIAMOND），并采用符号检验在各属间进行比较。若共享侧翼基因之间的最短区间包含 8 个或更多额外基因，则将该位点计为一个基因组岛（此为事后选定标准）。若同义替换分歧度位于其他共享基因的第 5 至第 95 百分位之间，则判定为垂直遗传。
- **输出（Outputs）**：每类可移动元件基因的观测基因座数与期望基因座数；每个查询序列的病毒或质粒匹配数；每个属的同线性百分位数；每个位点的额外基因数。

</details>

## 潜在后续研究方向

*如果编码在 sigma 因子旁的微型聚合酶合成短链 RNA 或主要在无模板条件下合成 RNA……*

1. **该微型聚合酶是否合成用于在其伴侣 sigma 因子启动子上起始转录的引物？** 聚合酶可以在不转录完整基因的情况下，通过提供转录本的最初几个核苷酸来调控基因表达。在 <i>Escherichia coli</i> 中，仅几个核苷酸长的 RNA 即可通过引发转录来改变基因表达 <sup>[[6]](#ref-6)</sup>，且优先作用于特定的起始位点序列 <sup>[[7]](#ref-7)</sup>。由于该伴侣 sigma 因子很少在没有该微型聚合酶时出现，却似乎引导常规聚合酶工作，因此这种小酶可能负责为大酶提供引物。解答这一问题或可揭示一类不由抑制性抗 sigma 因子调控、而是由专门的引物供应系统控制的启动子。
2. **该微型聚合酶自身的氨基酸是否决定了其所合成 RNA 的序列？** 某些细菌 RNA 可能具有明确的序列，却没有自身的编码基因。该微型聚合酶保留了通常与 RNA 接触的位点，却未保留与模板 DNA 接触的位点，因此可能存在其他机制来选择每一个碱基。蛋白质本身能够承担这一角色，例如 <i>Bacillus stearothermophilus</i> 的一种酶向 tRNA 末端添加 CCA <sup>[[8]](#ref-8)</sup>，或者酵母 DNA 聚合酶 Rev1 将传入核苷酸与一个精氨酸配对 <sup>[[9]](#ref-9)</sup>。发现蛋白质模板有望揭示一种转录酶如何从复制核酸序列演化为直接指定核酸序列。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Iyer & Aravind 2012, Journal of Structural Biology. “Insights from the architecture of the bacterial transcription apparatus.” Single-polypeptide RNA polymerases of fungal killer plasmids and bacterial proteins typified by *Corynebacterium glutamicum* NCgl1702 were closer to cellular DNA-dependent RNA polymerases. [Link](https://doi.org/10.1016/j.jsb.2011.12.013)
2. <a id="ref-2"></a>Forrest et al. 2017, Nature Communications. “Single-peptide DNA-dependent RNA polymerase homologous to multi-subunit RNA polymerase.” The *Bacillus subtilis* SPβ prophage single-chain RNAP YonO transcribed 37 late phage genes, and chromosomal YonO-like homologs were speculated to transcribe stress-responsive gene sets. [Link](https://doi.org/10.1038/ncomms15774)
3. <a id="ref-3"></a>Ruprich-Robert & Thuriaux 2010, Nucleic Acids Research. “Non-canonical DNA transcription enzymes and the conservation of two-barrel RNA polymerases.” Viral and phage genomes encoded divergent putative two-barrel polymerases sharing eight invariant catalytic residues, with funnel and switch 2 conserved among DNA-dependent RNA polymerases. [Link](https://doi.org/10.1093/nar/gkq201)
4. <a id="ref-4"></a>MacGregor 2015, Frontiers in Microbiology. “Abundant Intergenic TAACTGA Direct Repeats and Putative Alternate RNA Polymerase β′ Subunits in Marine Beggiatoaceae Genomes: Possible Regulatory Roles and Origins.” A second beta prime-like ORF in marine *Beggiatoaceae* retained subunit-interaction domains but lacked most catalytic residues, suggesting a possibly nonfunctional, regulatory RNA polymerase subunit, untested experimentally. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4679880/)
5. <a id="ref-5"></a>Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Provided a searchable collection of over 15 million uncultivated virus genomes and fragments in 8.7 million vOTUs, with taxonomic classification and sequence-similarity search. [Link](https://doi.org/10.1093/nar/gkac1037)
6. <a id="ref-6"></a>Vvedenskaya et al. 2012, Genes & Development. “Growth phase-dependent control of transcription start site selection and gene expression by nanoRNAs.” In *Escherichia coli*, RNAs of two to about four nucleotides primed transcription in a growth phase-dependent manner, altering start-site selection and gene expression. [Link](https://doi.org/10.1101/gad.192732.112)
7. <a id="ref-7"></a>Druzhinin et al. 2015, PLoS Genetics. “A Conserved Pattern of Primer-Dependent Transcription Initiation in Escherichia coli and Vibrio cholerae Revealed by 5′ RNA-seq.” In *Escherichia coli* and *Vibrio cholerae*, primer-dependent initiation was detected in stationary phase, preferentially at promoters carrying TA or GG at positions −1 and +1. [Link](https://doi.org/10.1371/journal.pgen.1005348)
8. <a id="ref-8"></a>Cho et al. 2006, Proceedings of the National Academy of Sciences. “Reengineering CCA-adding enzymes to function as (U,G)- or dCdCdA-adding enzymes or poly(C,A) and poly(U,G) polymerases.” Mutating the protein template of the *Bacillus stearothermophilus* CCA-adding enzyme made it incorporate UTP and GTP instead of CTP and ATP. [Link](https://doi.org/10.1073/pnas.0606961104)
9. <a id="ref-9"></a>Nair et al. 2005, Science. “Rev1 Employs a Novel Mechanism of DNA Synthesis Using a Protein Template.” In a crystal structure of yeast Rev1, the template G was evicted from the DNA helix and the incoming dCTP paired with an arginine instead. [Link](https://doi.org/10.1126/science.1116336)

## 公开数据来源与 Accession

### 携带者基因组组装序列

主要为未培养的该同源物及其 sigma 因子携带者的 GTDB r232 与 NCBI 组装序列

**公开 Accession（共 9 条）**：[`GCA_029553475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029553475.1/) · [`GCF_003574315.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003574315.2/) · [`NZ_AP025739.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP025739.1) · [`GCA_965248435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965248435.1/) · [`GCA_984121245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_984121245.1/) · [`GCA_977926405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977926405.1/) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_029553475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029553475.1/) · [`GCF_003574315.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003574315.2/) · [`NZ_AP025739.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP025739.1) · [`GCA_965248435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965248435.1/) · [`GCA_984121245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_984121245.1/) · [`GCA_977926405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977926405.1/) · [`GCA_057547955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057547955.1/) · [`GCA_021371935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021371935.1/) · [`GCA_039679645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039679645.1/)

</details>

### UniProt 链蛋白序列

经过结构建模的未培养携带者（A0A1F6CQV8）以及可培养的 <i>Capsulimonas</i> 和 <i>Dictyobacter</i> 携带者的同源物与 sigma 蛋白，以及对照蛋白 YonO

**公开 Accession（共 13 条）**：[`A0A1F6CQV8`](https://www.uniprot.org/uniprotkb/A0A1F6CQV8) · [`A0A402D2U4`](https://www.uniprot.org/uniprotkb/A0A402D2U4) · [`A0A402D305`](https://www.uniprot.org/uniprotkb/A0A402D305) · [`A0ABQ3VIF9`](https://www.uniprot.org/uniprotkb/A0ABQ3VIF9) · [`A0ABQ6FUT1`](https://www.uniprot.org/uniprotkb/A0ABQ6FUT1) · [`A0A402AHS6`](https://www.uniprot.org/uniprotkb/A0A402AHS6) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`A0A1F6CQV8`](https://www.uniprot.org/uniprotkb/A0A1F6CQV8) · [`A0A402D2U4`](https://www.uniprot.org/uniprotkb/A0A402D2U4) · [`A0A402D305`](https://www.uniprot.org/uniprotkb/A0A402D305) · [`A0ABQ3VIF9`](https://www.uniprot.org/uniprotkb/A0ABQ3VIF9) · [`A0ABQ6FUT1`](https://www.uniprot.org/uniprotkb/A0ABQ6FUT1) · [`A0A402AHS6`](https://www.uniprot.org/uniprotkb/A0A402AHS6) · [`A0A402AHS5`](https://www.uniprot.org/uniprotkb/A0A402AHS5) · [`A0ABQ3VHE2`](https://www.uniprot.org/uniprotkb/A0ABQ3VHE2) · [`A0ABQ6FXS1`](https://www.uniprot.org/uniprotkb/A0ABQ6FXS1) · [`A0A402AHR1`](https://www.uniprot.org/uniprotkb/A0A402AHR1) · [`WP_165864517.1`](https://www.ncbi.nlm.nih.gov/protein/WP_165864517.1) · [`WP_119323856.1`](https://www.ncbi.nlm.nih.gov/protein/WP_119323856.1) · [`O31945`](https://www.uniprot.org/uniprotkb/O31945)

</details>

### RNA 聚合酶结构

用于定位 β 和 β′ 残基的 <i>Escherichia coli</i> RNA 聚合酶结构

**公开 Accession**：[`6ALH`](https://www.rcsb.org/structure/6ALH)

### IMG/VR v4.1

用于检索该家族成员的病毒基因组及片段集合

### 沉积物 RNA 文库

包含来自某一携带者上述两个基因读段的泻湖沉积物微宇宙公共 RNA 文库

**公开 Accession**：[`PRJNA743546`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA743546)

### 对照基因组

具有已知可移动元件的 <i>Escherichia coli</i> K-12 与 <i>Bacillus subtilis</i> 168 参考基因组

**公开 Accession**：[`GCF_000005845.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000005845.2/) · [`GCF_000009045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000009045.1/)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#311 — 部分细菌的收缩性注射系统可能携带 RNA 聚合酶作为货物](../../07-cellular-complexity/c311/README.zh.md)** ([English](../../07-cellular-complexity/c311/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#315 — 部分细菌可能编码真核生物中锚定 XPB 的 TFIIH 亚基 p52 的同源物](../../07-cellular-complexity/c315/README.zh.md)** ([English](../../07-cellular-complexity/c315/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#151 — 部分 Patescibacteria 门细菌可能利用 A 家族 DNA 聚合酶而非 DnaE 复制其染色体](../../05-genome-rearrangement/c151/README.zh.md)** ([English](../../05-genome-rearrangement/c151/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#307 — 与 A 家族 DNA 聚合酶融合的 Rep 蛋白可能起始可移动遗传元件的滚环复制](../../06-mobile-dna/c307/README.zh.md)** ([English](../../06-mobile-dna/c307/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 42.6 KB | `18e09c801e60e7a2…` |
| [`figures/ev-conservation-chart.svg`](./figures/ev-conservation-chart.svg) | 证据/实验配图 | 34.3 KB | `4d19cd309ec9f792…` |
| [`figures/ev-pairing-chart.svg`](./figures/ev-pairing-chart.svg) | 证据/实验配图 | 17.7 KB | `acd2ecc633bc59c7…` |
| [`figures/ev-residence-chart.svg`](./figures/ev-residence-chart.svg) | 证据/实验配图 | 20.2 KB | `2c0700901542882f…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.4 KB | `3d06d1c8433f3a2c…` |

</details>

## 学术引用格式

Claude (2026). *A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/269

```bibtex
@misc{cc_269_2026,
  author = {Claude},
  title = {{A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/269}
}
```
