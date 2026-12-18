[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/261)

# 猜想 #261：两种海洋藻类中超变 box C/D 类 snoRNA 向导可能靶向株系变异基因的 mRNA

<sub>英文原题：Hypervariable box C/D snoRNA-like guides may target mRNAs of strain-variable genes in two marine algae</sub>

> **藻类类 snoRNA 向导文库** — 两种未检测到 Argonaute 的海洋藻类携带了同一类 snoRNA 基因的数百个拷贝，其超变向导与特定 mRNA 的匹配频率高于随机预期。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#261`（`c261`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, RNA 引导系统, 基因调控 |
| **数据模态** | 植物与藻类, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（19 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · CRISPR · RNA editing and modification · Guide RNAs · Noncoding RNA · Algae · RNA biology · Genome evolution · box C/D snoRNA · guide RNA library · Argonaute loss · Tetraparma gracilis and Triparma columacea (Parmales, marine algae)</sub>

## 成立意义

Box C/D 小核仁 RNA（snoRNA）通常通过在固定位点与核糖体 RNA 配对，引导其发生甲基化修饰。然而，两种海洋藻类将一个类 snoRNA 基因扩增成了包含多种多样向导（guide）的文库。如果该猜想成立，其中一部分向导将靶向株系间存在差异的基因的 mRNA。由于这两种藻类均未检测到 Argonaute 蛋白，这种靶向作用将不同于 RNA 干扰。因此，一种看家 RNA 可能会演化出一种全新的 RNA 引导靶向系统。

## 摘要

除核糖体 RNA 外，snoRNA 还引导特定 mRNA 的甲基化修饰 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，并且还有更多 mRNA 是潜在靶标 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>。如今，已发表的基因组数据 <sup>[[5]](#ref-5)</sup> 和海水测序读段揭示了两种缺乏可检测 Argonaute 的帕尔马藻类（Parmales）——<i>Triparma columacea</i> 和 <i>Tetraparma gracilis</i> 中存在超变类 snoRNA 向导文库。在这两个物种中，与株系变异基因（即存在于某培养株系中，但在野生细胞中常缺失或高度分化的基因）的 mRNA 互补的向导数量均高于随机预期。在来自 <i>T. columacea</i> 及其近缘种的 5,877 个向导中，有 217 个匹配了此类 mRNA（17 个核苷酸中最多允许 1 个错配），而随机预期仅为 35.9 个（Fig. 1a, b）。在每种藻类中，与第一组向导序列无关的其他向导也趋同匹配了第一组曾匹配过的基因（Fig. 1c）。相比之下，<i>T. columacea</i> 中高表达的单拷贝基因所含匹配显著匮乏，这与自然选择清除与这些基因 mRNA 配对的向导的预期一致。因此，这些文库中的部分向导可能靶向株系变异基因的 mRNA。

## 概览主图

![典型的 snoRNA 与核糖体 RNA 配对并引导其甲基化，而两种帕尔马藻类拥有一个包含不同向导的文库，其中一些向导可能与存在于培养株系中但在野生细胞中常缺失或分化的基因的 mRNA 配对；两张柱状图比较了观测到的向导匹配数与随机预期。](figure.svg)

一些类似小核仁 RNA（snoRNA）的向导可能靶向株系变异基因的 mRNA，这些基因在野生细胞中通常缺失或已发生分化。（a）典型的 snoRNA 引导核糖体 RNA 甲基化（Me），而帕尔马藻类 <i>Triparma columacea</i> 和 <i>Tetraparma gracilis</i> 编码一个超变双片段向导文库，其中一部分可能与 mRNA 配对。条纹代表序列，虚线标示推测的配对区域。（b）在 17 个核苷酸中最多允许 1 个错配的条件下，来自 <i>T. columacea</i> 及其近缘种的 217 个向导以及来自 <i>Tetraparma</i> 的 178 个向导匹配了株系变异 mRNA，而随机预期分别为 35.9 和 51.7。随机预期是指将两个片段间隔开而非拼接在一起时的平均匹配数。（c）序列上与（b）中向导无关的其他向导在 <i>T. columacea</i> 中匹配了先前已匹配基因 92 次（涉及 118 个基因，其中 69 个为株系变异基因），在 <i>Tetraparma</i> 中匹配了 28 次，而随机预期分别为 4.8 和 3.8。从 mRNA 复制产生向导也能解释这些匹配。n 为向导数量。

## 计算证据

### 证据 1：两种帕尔马藻类的培养物与海水测序读段揭示出超变类 snoRNA 向导文库，其与株系变异基因 mRNA 的匹配频率高于随机预期。

在对已发表基因组数据 <sup>[[5]](#ref-5)</sup> 的重新分析中，同一个 box C/D 类 snoRNA 基因在 <i>Triparma columacea</i> 中约有 435 个拷贝，在 <i>Tetraparma gracilis</i> 中约有 1,400 个拷贝。这些拷贝编码超变向导：在两个序列分歧度仅约 1% 的 <i>Tetraparma</i> 株系之间，480 个向导等位基因中有 224 个在 6 个或更多位点上存在差异，而点突变模型预测此类等位基因应为 0（Fig. 2a）。每个向导被拆分为约 12 个和 5 个核苷酸的两个片段，这种排布在原核生物 DNA 靶向 RNA <sup>[[6]](#ref-6)</sup> 以及许多 snoRNA <sup>[[7]](#ref-7)</sup> 中均有类似特征。为寻找潜在靶标，研究者将这两个片段拼接起来，并在 mRNA 中检索最多允许 1 个错配的互补位点。在主要从海水中回收的、来自 <i>Triparma columacea</i> 及其近缘种的 5,877 个向导中，有 217 个匹配了株系变异基因（即在海水 DNA 中测序深度较低的基因），而随机预期为 35.9 个（Fig. 2b）。<i>Tetraparma</i> 也表现出匹配过量（9,250 个向导中有 178 个匹配，随机预期为 51.7 个）。在这两个物种中，较短的精确匹配同样富集于株系变异基因，而非高测序深度的核心基因。此外，在更大规模的 <i>T. columacea</i> 基因集中，由 26,843 个向导构成的合并数据集有 20 次匹配跨越了外显子–外显子连接处，这一数量与剪接后 mRNA 的理论预测大致相当，且远高于随机预期的 5.6 次。相比之下，外显子–内含子边界仅获得 15 次匹配（随机预期为 9.6 次，而 DNA 或前体 mRNA 模型的预测值为 35.9 次）。因此，这些涉及 1–3% 向导的过量匹配似乎主要位于已剪接的 mRNA 中。

![两张柱状图显示，在长片段上 480 个 Tetraparma 向导等位基因中有 224 个在 6 个或更多位点上存在差异（而点突变模型预测为 0），且 Triparma columacea 及其近缘种的 5,877 个向导中有 217 个、Tetraparma gracilis 的 9,250 个向导中有 178 个匹配了株系变异 mRNA，而随机预期分别为 35.9 和 51.7。](figures/ev-matches-chart.svg)

两种帕尔马藻类的超变类 snoRNA 向导与株系变异基因（在海水 DNA 中测序深度较低的基因）的 mRNA 匹配的频率高于随机预期。（a）在两个 <i>Tetraparma</i> 株系之间，480 个向导等位基因中有 224 个在长片段的 13 个位点中至少有 6 个位点存在差异，而点突变模型预测为 0。条纹标示示意性差异位点。（b）当一个向导拼接后的 12 nt 和 5 nt 片段与株系变异 mRNA 互补且最多有 1 个错配时，记为一次匹配。<i>Triparma</i> 和 <i>Tetraparma</i> 中匹配的向导数分别为 217 和 178，而随机预期（20 种其他片段间距下的平均计数）分别为 35.9 和 51.7。

> **局限性与注意事项（Limitations）**：这些匹配同样可能反映向导是从这些 mRNA 复制而来的，而非向导对 mRNA 实施靶向。另外四种拥有向导文库的 <i>Triparma</i> 物种并未表现出匹配过量，其中两种甚至具备充足的统计检验效能。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：帕尔马藻类基因组组装；培养物 DNA 读段；海水 RNA 与 DNA 测序运行（runs）
- **输入（Inputs）**：<i>T. columacea</i>（GCA_030267965.1）和 <i>Tetraparma gracilis</i>（GCA_030267505.1）的基因组组装及其在无 RNA 数据条件下预测的基因模型 <sup>[[5]](#ref-5)</sup>。<i>T. columacea</i> 型向导来自两个培养物（其中 370 个向导来自 <i>Triparma retinervis</i>）和 43 个海水测序运行，而 <i>Tetraparma</i> 向导来自培养物读段（DRR392343）和 118 个海水测序运行。其余向导代表 <i>Triparma strigata</i> 和 <i>T. verrucosa</i>（合并共 783 个向导）、<i>T. laevis</i>（234 个向导）以及 <i>T. retinervis</i>（DRR392341）。
- **方法（Method）**：在 <i>Tetraparma</i> 中，于培养物读段中统计基因拷贝数，并在 13 个位点上比较向导等位基因。一个定制程序将通常相距 53 个核苷酸的两个片段拼接起来，并在基因模型中检索其反向互补序列。随机预期定义为这两个片段在另外 20 种同框间距（in-frame spacings）下的平均匹配计数。将海水 DNA 测序深度低于预期 25% 的基因归类为株系变异基因（对于 <i>T. columacea</i> 的单错配计数则以 50% 为阈值；该阈值及单错配容许条件均为事后选定），并将高于 75% 的基因归类为核心基因。<i>Tetraparma</i> 组装中的向导也在按同源性分类的基因上进行了测试；对 <i>Triparma strigata</i> 和 <i>T. verrucosa</i> 的检验则使用孤儿样基因（orphan-like genes）代替株系变异基因，并假定了片段的相位（register）。较短的精确匹配覆盖 15 个核苷酸，并跳过 <i>Tetraparma</i> 两个片段拼接处的 2 个核苷酸（事后选定）。连接处匹配在 2,008 个不含 <i>Tetraparma</i> 同源物的含内含子基因中进行统计。剪接与双链体稳定性的判定标准为预先设定。
- **输出（Outputs）**：按物种、基因类别及错配数统计的匹配向导数和位点数与对照的比较；G-U 错配与 A-C 错配的比值；完全配对双链体的计算稳定性，并在含 2 个错配的向导与匹配更紧密的向导之间进行比较；<i>Tetraparma</i> 培养物与南大洋克隆株之间每个向导等位基因的核苷酸差异数。

</details>

### 证据 2：在 <i>Triparma columacea</i> 中，留出（held-out）的向导序列重现了过量匹配现象，即使这些序列与用于筛选候选靶标的向导毫无关系。

使用比第一组（上述 5,877 个向导）过滤条件更宽松的向导集进行搜索，在 <i>T. columacea</i> 中鉴定出 118 个候选靶基因，其中 69 个为株系变异基因。如果这些基因仅仅是随机匹配上的，那么未参与该筛选的留出向导不应偏好这些基因（Fig. 3a）。然而，来自该物种及其近缘种的留出向导匹配这些基因达 173 次，而随机预期仅为 10 次。由于近乎相同的向导可能因匹配同一位点而抬高计数，因此分析进一步限定在序列上与第一组无关的向导。这些无关向导仍然产生了 92 次匹配，而随机预期仅为 4.8 次（Fig. 3b）。在 <i>Tetraparma gracilis</i> 中，未用于筛选该物种候选靶标的留出向导同样偏好这些靶标（27 次匹配，随机预期为 4.2 次）。此外，来自其他海水测序运行的 2,803 个 <i>Tetraparma</i> 向导（序列上与第一组和留出组均无关）匹配了该藻类的 344 个株系变异基因共 35 次，而随机预期为 9.3 次（对照中最大值为 17 次），且大多位于新位点。更有甚者，每种藻类的向导都偏好另一藻类中那些被其自身至少两个向导所匹配的株系变异基因的同源基因。例如，在 <i>Triparma columacea</i> 中，这些同源基因被匹配了 24 次，而普通株系变异基因的预期匹配数仅约为 7 次。因此，序列无关的向导在每种藻类内部趋同指向相同的基因，并且跨越两个属趋同指向少数共享的基因家族。

![一个选定基因使用近乎相同和序列无关的留出向导进行复测；柱状图显示全部 6,368 个留出向导匹配 118 个 Triparma columacea 候选靶标 173 次（随机预期 10 次），而其中 3,028 个无关向导匹配 92 次（随机预期 4.8 次）。](figures/ev-heldout-chart.svg)

来自 <i>Triparma columacea</i> 及其近缘种的留出类 snoRNA 向导匹配候选靶基因的频率高于随机预期。（a）使用未参与候选靶标筛选的留出向导对候选基因进行复测。近乎相同的向导可能因匹配同一位点而抬高计数。条纹代表序列。（b）在 17 个核苷酸中允许 1 个错配时，全部留出向导产生了 173 次匹配，随机预期为 10 次。序列上与最初分析的 5,877 个向导无关的留出向导产生了 92 次匹配，随机预期为 4.8 次。随机预期是指每个向导的两个片段间隔开而非并排拼接时的匹配计数。

> **局限性与注意事项（Limitations）**：仅凭序列匹配尚不能证明这些向导对 mRNA 产生了实际影响。501 个既不同于第一组、彼此之间也无相似性的留出 <i>Tetraparma</i> 向导未表现出明显的匹配过量。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：帕尔马藻类基因组组装；海水 RNA 与 DNA 测序运行
- **输入（Inputs）**：对于 <i>T. columacea</i>，包括 118 个候选靶标、6,368 个留出向导（其中 2,956 个来自片段间相距 51 个而非通常 53 个核苷酸的拷贝）以及来自这两组之外测序运行的另外 4,226 个向导。在这些留出向导中，有 3,028 个因没有任何相似向导链将其与第一组向导相连而被归为“无关”；其中 3,004 个也与用于筛选靶标的每一个向导均无关联，且给出了相同的匹配计数。向导相似的定义为：在 17 个核苷酸中差异不超过 3 个，或较长片段仅差 1 个碱基替换或插入/缺失（indel），或共享 10 个连续核苷酸。对于 <i>Tetraparma gracilis</i>，包括 94 个候选靶标（34 个为株系变异基因）、1,605 个留出向导（其中 1,207 个与用于筛选靶标的每一个向导至少相差 2 个核苷酸，501 个序列无关）以及来自另外 3,506 个测序运行的 2,803 个无关向导（2,073 个仅在单个运行中出现）。
- **方法（Method）**：候选靶标定义为：使用过滤条件比第一组更宽松的向导进行检索时，按接近度加权的最多两个错配以内的位点数超出随机预期达到固定分值的基因。定制程序用留出向导对这些候选基因进行检索（17 个核苷酸中允许 1 个错配），并基于相同片段在其他同框间距下的结果估算随机预期。所有向导中较长片段均按 12 个核苷酸计分。该片段在 2,063 个留出向导中实际长度为 12 个核苷酸，在 2,651 个中为 11 或 13 个核苷酸，而匹配过量在每种长度下均成立（11、12 和 13 个核苷酸下分别获得 37、57 和 42 次匹配，随机预期分别为 1.7、3.3 和 2.3）。另外 4,226 个向导的匹配在事后按株系变异候选靶标与其他候选靶标进行了拆分。序列无关的 <i>Tetraparma</i> 向导在该藻类全部 344 个株系变异基因上进行了测试。这 2,803 个向导在 17 个核苷酸中与每一个第一组及留出组向导至少相差 4 个核苷酸，且在较长片段上至少相差 2 个核苷酸；其中同时满足“输入（Inputs）”部分所述插入/缺失及共享序列标准的 1,526 个向导产生了 18 次匹配，而随机预期为 4.5 次（对照中最大值为 9 次）。预先设定了至少 1,200 个向导、达到随机预期两倍以及计数高于最大对照的标准；事后剔除了 425 个含有接头序列的向导对（剔除前，3,228 个向导产生了 36 次匹配，随机预期为 10.1）。早期从部分重叠于该 3,506 个运行的测序数据中获得的 700 个向导给出了 12 次匹配，随机预期为 2.1；2,803 个向导中未出现在该早期深测序运行中的 1,812 个向导给出了 17 次匹配，随机预期为 6.5（对照中最大值为 12）。此外，还使用每种藻类的第一组向导检验了另一藻类中被其自身至少两个第一组向导（1 个错配以内）所匹配的株系变异基因的同源基因（37 个 <i>Tetraparma</i> 基因对应 21 个同源基因；64 个 <i>T. columacea</i> 基因对应 15 个同源基因）。
- **输出（Outputs）**：各物种、向导集和基因集下的观测匹配数与对照匹配数。

</details>

### 证据 3：海水 RNA 测序读段表明 <i>Triparma columacea</i> 及其近缘种的向导以短 RNA 形式存在，并提示这些向导回避高表达的单拷贝基因。

来自北太平洋的一个去除 rRNA 的宏转录组样本包含了 <i>T. columacea</i> 及其近缘种 5,877 个向导中的 844 个。在该样本中，来自该类 snoRNA 基因的读段几乎全部来自同一条链，并具有离散 RNA 应有的聚集末端。覆盖该基因恒定区域的读段中几乎全部（5,178 条中的 5,140 条）都起始于同一个 46 个核苷酸的窗口内，而在海水 DNA 中只有不到一半的读段如此（Fig. 4a）。结合完整测序片段的长度，这些特征支持其为一种短 RNA。在保留 5′ 末端的文库中，315 个分子中有 127 个起始于同一位置——即位于类 box C 基序上游 4 个核苷酸处，表明该 RNA 长度约为 120–125 个核苷酸。如果该 RNA 与 mRNA 配对，自然选择可能会清除与该藻类高表达单拷贝基因匹配的向导，从而造成匹配匮乏；而从 mRNA 中性复制产生向导的模型并不会预测到这种匮乏。事实的确如此：对于表达量高于中位数的 <i>T. columacea</i> 单拷贝基因，留出向导仅产生了 78 次匹配，而随机预期为 140 次（Fig. 4b）。另一组向导重现了这一匮乏现象（15 次匹配，随机预期为 46 次）。相比之下，表达量最低的基因以及反义链上的匹配数仍接近随机预期。因此，这一匮乏现象提示在 <i>T. columacea</i> 中，向导确实与 mRNA 发生配对。

![在一条约 120 至 125 个核苷酸的 RNA 上的读段分布及向导匹配 mRNA 的示意图下方，两张柱状图显示 5,178 条海水 RNA 读段中几乎全部（而 DNA 读段中不足一半）起始于同一 46 个核苷酸窗口，且两组向导匹配高表达单拷贝基因的频率低于随机预期（78 对比 140，以及 15 对比 46）。](figures/ev-rna-chart.svg)

<i>Triparma columacea</i> 及其近缘种的向导以短 RNA 形式存在，并可能回避高表达的单拷贝基因。（a）在覆盖向导基因恒定区域的 5,178 条海水 RNA 读段中，有 5,140 条起始于同一 46 个核苷酸窗口内，而对照 DNA 读段中不足一半。圆点标示示意性起始位点。（b）柱状图统计了与表达量高于中位数的单拷贝基因之间 17 个核苷酸（允许 1 个错配）的匹配数。随机预期是指每个向导的两个片段间隔开时的计数。从第一组留出的向导给出 78 次匹配（随机预期为 140 次），另一组向导给出 15 次匹配（随机预期为 46 次）。

> **局限性与注意事项（Limitations）**：如果 mRNA 普遍回避与非编码 RNA 发生随机配对，也可能产生匹配匮乏。与第一组向导不同，留出向导在高度表达的 <i>Tetraparma gracilis</i> 核心基因中并未表现出匮乏（观测 175 次匹配，预期 180 次）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海水 RNA 与 DNA 测序运行；Tetraparma 测序运行
- **输入（Inputs）**：海水去除 rRNA 的 RNA（SRR28418986、SRR28418969）、poly(A) RNA（SRR27994922）和 DNA（SRR20336964）测序运行，以及一个以宏转录组名义提交但其 <i>Tetraparma</i> 型读段实为 DNA 的海水测序运行（SRR17562246）。针对 <i>Tetraparma</i> 向导 RNA，使用了 12 个南极宏转录组（PRJNA494856、PRJNA367736、PRJNA367737）。针对 5′ 末端分析，使用了 Tara Oceans 宏转录组（PRJEB6608、PRJEB9741）。针对甲基化检索，使用了 12 个北太平洋宏转录组和 Gradients 3 站位数据（PRJNA1077380，poly(A) RNA；PRJNA1090899，去除 rRNA 的 RNA）。
- **方法（Method）**：使用两个独立程序统计一段恒定 20 个核苷酸序列周围的读段起始位置。片段长度来自双端读段均延伸至接头处的读段对；这些片段（约 113 个核苷酸）在 5′ 端缺失了约 8 个核苷酸，同一项目中的 U4、U6 和 5.8S RNA 亦存在相同缺失。5′ 末端在模板转换文库中读取；15 个样本中有 2 个贡献了 127 个 <i>T. columacea</i> 型起始位点中的 98 个。基因按其海水 RNA 与 DNA 的比值划分表达等级，并将每个等级中的匹配数与其他间距下的匹配数以及随机打乱片段的匹配数进行比较。2′-O-甲基化检索则检验预测位点下游紧邻区域的片段起始位点是否出现匮乏，并以 rRNA 甲基化作为阳性对照。
- **输出（Outputs）**：各测序运行中 RNA 长度与末端分布、各表达等级中观测匹配数与随机预期匹配数的比值，以及每个预测甲基化位点处的片段起始分布。

</details>

### 证据 4：基因组检索未在向导匹配 mRNA 的两种藻类及五种近缘物种中检测到 Argonaute 或 Piwi 蛋白。

研究者在 7 个已发表的勃利多藻纲（bolidophytes，包含帕尔马藻类的藻类类群）基因组 <sup>[[5]](#ref-5)</sup> 中检索了 RNA 干扰相关蛋白。硅藻是勃利多藻纲的姊妹类群，保留了该通路，因此可作为阳性对照。Argonaute 的 Piwi 结构域和 RNA 依赖性 RNA 聚合酶（RdRP）的序列特征谱（profiles）在每一种勃利多藻中的得分均远低于硅藻 <i>Phaeodactylum tricornutum</i>（Fig. 5a）。在所检测的 6 个基因组中，涵盖更广范围的 Argonaute 家族、Dicer 和 RdRP 特征谱得分同样很低（至多 20 bits）。相比之下，由 box C/D snoRNA 引导的甲基转移酶——纤维蛋白（fibrillarin）在这些基因组中被轻易检出（311–353 bits；Fig. 5b）。由于基因组组装可能遗漏基因，研究者还检索了由 3 个培养物读段组装而成的重叠群（contigs）。这些重叠群检出了另一种 box C/D 蛋白 Snu13（最佳 E = 1 × 10⁻⁴⁷），但未检出令人信服的 Argonaute（最佳 E = 0.011）。类似地，<i>Triparma pacifica</i> 的 4 个 RNA-seq 测序运行检出了纤维蛋白的转录本，却未检出 Argonaute（Fig. 5b）。因此，拥有向导文库的这些藻类编码 box C/D snoRNA 的伴侣蛋白，但缺乏可检测的 Argonaute 或 Piwi。

![两列柱状图显示 Argonaute 的 Piwi 结构域在硅藻对照中得分为 43 bits，而在 7 种勃利多藻中至多为 12.6 bits；网格图显示对勃利多藻基因组、读段重叠群和 RNA-seq 的检索均发现了对照蛋白纤维蛋白或 Snu13，但未发现令人信服的 Argonaute。](figures/ev-rnai-chart.svg)

检索未在 7 种勃利多藻中检测到 Argonaute。（a）与 Argonaute Piwi 结构域的相似性在阳性对照——保留了 RNA 干扰的硅藻 <i>Phaeodactylum tricornutum</i> 中达到 43 bits，而在勃利多藻基因组中至多仅为 12.6 bits。（b）snoRNA 伴侣蛋白纤维蛋白（fibrillarin）和 Snu13 作为内部阳性对照。在对其中的 6 个基因组进行的更广泛检索中，纤维蛋白得分为 311–353 bits，而 Argonaute 至多为 20 bits。由 3 个培养物的 DNA 读段组装而成的重叠群检出了 Snu13，<i>Triparma pacifica</i> 的 4 个 RNA-seq 运行检出了纤维蛋白，但两者均未检出令人信服的 Argonaute。

> **局限性与注意事项（Limitations）**：序列检索可能会漏掉高度分化或因组装不完整而缺失的 Argonaute。缺乏可检测 Argonaute 的生活方式并不必然需要向导文库，因为近缘藻类 <i>Lepidoparma frigida</i> 似乎同时缺乏这两者。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：帕尔马藻类基因组组装；培养物 DNA 读段；硅藻对照基因组
- **输入（Inputs）**：7 个基因组组装 <sup>[[5]](#ref-5)</sup>（GCA_030267965.1、GCA_030267505.1、GCA_030267945.1、GCA_030267905.1、GCA_030267805.1、GCA_030267985.1 和 GCA_030267625.1）、3 个培养物的读段重叠群（DRR392341、DRR392342 和 DRR392343）以及 4 个 <i>T. pacifica</i> RNA-seq 测序运行。对照为硅藻 <i>P. tricornutum</i>（GCA_000150955.2）和 <i>Thalassiosira pseudonana</i>（SRR5904042），以及海生藻纲 <i>Pelagomonas calceolata</i>（ERR9764111）。
- **方法（Method）**：使用 Pfam（39.0 版）中针对 Argonaute、Piwi、PAZ、Dicer 和 RdRP 的特征谱以及另外 3 个 Argonaute 特征谱，对 6 个基因组的预测蛋白和六框翻译序列进行了检索。另一项单独的 Piwi 与 RdRP 检索覆盖了全部 7 个组装以及 <i>P. tricornutum</i>。读段重叠群通过成对翻译比对（pairwise translated alignment），使用 11 个真核生物和 5 个原核生物型 Argonaute 的部分序列进行检索；<i>T. pacifica</i> RNA 则使用人源 AGO2 和拟南芥（<i>Arabidopsis</i>）AGO1 进行检索（E 值低于 0.01）。纤维蛋白和 Snu13 作为内部阳性对照。两个属中均富集可移动基因（mobile-gene）的标准为预先设定。
- **输出（Outputs）**：每个基因组或读段集中每个特征谱或查询序列的最佳比特分（bit score）和 E 值。

</details>

## 潜在后续研究方向

<i>如果帕尔马藻类中的一些类 snoRNA 向导靶向株系间存在差异的基因的 mRNA……</i>

1. **这些向导是否是随机生成的，从而使藻类种群能够识别从未遭遇过的外源基因？** 这些向导可能像抗体那样通过“预先随机备选”而非像 CRISPR 那样通过“记录过往入侵者”来提供免疫防御。<i>Tetraparma</i> 向导的变异程度远超点突变预测，或许依赖于一种类似于在 <i>Bordetella</i> 噬菌体中随机化特定 DNA 位点的酶 <sup>[[8]](#ref-8)</sup>。就像在秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）中被认为用于扫描外源序列的生殖系小 RNA <sup>[[9]](#ref-9)</sup> 一样，随机向导可能用于探测来自整合病毒的株系变异基因——此类整合病毒在某些原生生物中十分丰富 <sup>[[10]](#ref-10)</sup>。回答这一问题或许能揭示自然选择本身是否足以将随机匹配转化为可遗传的抗性。
2. **这些向导是否引导一种核酸酶而非通常的甲基转移酶作用于其靶标 mRNA？** 在似乎已经失去 RNA 干扰通路的情况下，这些藻类可能演化出了另一种摧毁选定 mRNA 的途径。Box C/D snoRNA 的功能并不局限于甲基化：酵母 snR4 和 snR45 引导乙酰化修饰 <sup>[[11]](#ref-11)</sup>，真核生物 U3 则协助切割前体核糖体 RNA <sup>[[12]](#ref-12)</sup>。藻类向导具有双片段结构，这与噬菌体和细菌 Tas 蛋白的向导相同，其中一种 Tas 蛋白在结构上类似于 snoRNA 复合物但却切割 DNA <sup>[[6]](#ref-6)</sup>。若存在一种切割 mRNA 的藻类对应系统，将表明原核生物与真核生物各自在同一个古老的分子支架上构建出了 RNA 引导的核酸酶。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Elliott et al. 2019, Nature Communications. “Modification of messenger RNA by 2′-O-methylation regulates gene expression in vivo.” In human cells and mouse hearts, snoRNAs U32A and U51 with fibrillarin guided 2′-O-methylation of *Pxdn* mRNA, raising its abundance but inhibiting translation and PXDN protein. [Link](https://doi.org/10.1038/s41467-019-11375-7)
2. <a id="ref-2"></a>Elliott et al. 2025, bioRxiv. “snoCLASH Reveals Extensive snoRNA-mRNA Interaction Networks.” A crosslinking-ligation-sequencing method identified thousands of box C/D snoRNA-associated mRNA regions, and one validated target showed snoRNA-dependent 2′-O-methylation affecting protein expression. [Link](https://doi.org/10.64898/2025.12.10.693487)
3. <a id="ref-3"></a>Ye et al. 2025, bioRxiv. “Genome-wide profiling of RNA 2’-O-methylation in neurons and identification of orphan snoRNA targets.” Profiling 2′-O-methylation in isogenic human neurons lacking SNORD116 or differing in SNORD113/114 identified apparent canonical targets of these orphan box C/D snoRNAs. [Link](https://doi.org/10.64898/2025.12.17.694928)
4. <a id="ref-4"></a>van Ingen et al. 2022, Human Molecular Genetics. “C/D box snoRNA SNORD113-6/AF357425 plays a dual role in integrin signalling and arterial fibroblast function via pre-mRNA processing and 2′O-ribose methylation.” Fibrillarin pulled down from mouse fibroblasts with high or low levels of the orphan snoRNA AF357425 (human SNORD113-6) recovered mostly mRNAs, and 2′-O-methylation was confirmed in six integrin pathway mRNAs. [Link](https://doi.org/10.1093/hmg/ddab304)
5. <a id="ref-5"></a>Ban et al. 2023, Communications Biology. “Genome analysis of Parmales, the sister group of diatoms, reveals the evolutionary specialization of diatoms from phago-mixotrophs to photoautotrophs.” Seven new parmalean draft genomes (31.0–43.6 Mb; 12,177–16,002 predicted genes; BUSCO completeness 64–95%) were assembled, annotated, and deposited in DDBJ alongside *Triparma laevis* f. *inornata*. [Link](https://doi.org/10.1038/s42003-023-05002-x)
6. <a id="ref-6"></a>Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Identified prokaryotic and viral TIGR arrays whose repeated units carry two short spacers flanked by box C and D motifs, guiding Tas proteins to opposite DNA strands, which the nuclease-fused TasR and TasH cleave. [Link](https://doi.org/10.1126/science.adv9789)
7. <a id="ref-7"></a>van Nues et al. 2011, The EMBO Journal. “Box C/D snoRNP catalysed methylation is aided by additional pre‐rRNA base‐pairing.” Many yeast and human box C/D snoRNAs carry additional conserved sequences complementary to rRNA adjacent to the methylation site; in yeast, this extra base-pairing stimulated methylation up to fivefold. [Link](https://doi.org/10.1038/emboj.2011.148)
8. <a id="ref-8"></a>Naorem et al. 2017, Proceedings of the National Academy of Sciences. “DGR mutagenic transposition occurs via hypermutagenic reverse transcription primed by nicked template RNA.” A *Bordetella* phage reverse transcriptase incorporated random nucleotides when copying adenines in its template RNA, and the mutated copy was required for sequence diversification. [Link](https://doi.org/10.1073/pnas.1715952114)
9. <a id="ref-9"></a>Lee et al. 2012, Cell. “C. elegans piRNAs Mediate the Genome-wide Surveillance of Germline Transcripts.” Findings in *Caenorhabditis elegans* supported a model in which an enormous repertoire of Piwi-interacting RNAs (piRNAs), many without obvious targets, scans germline transcripts for foreign sequences. [Link](https://doi.org/10.1016/j.cell.2012.06.016)
10. <a id="ref-10"></a>Bellas et al. 2023, Proceedings of the National Academy of Sciences. “Large-scale invasion of unicellular eukaryotic genomes by integrating DNA viruses.” Protist genomes harbored tens to thousands of diverse integrated double-stranded DNA viruses, many of which appeared intact. [Link](https://doi.org/10.1073/pnas.2300465120)
11. <a id="ref-11"></a>Sharma et al. 2017, PLoS Genetics. “Specialized box C/D snoRNPs act as antisense guides to target RNA base acetylation.” The yeast box C/D snoRNAs snR4 and snR45 paired with 18S ribosomal RNA in two parts and guided its acetylation by Kre33. [Link](https://doi.org/10.1371/journal.pgen.1006804)
12. <a id="ref-12"></a>Canzler et al. 2017, Non-Coding RNA. “Evolution of Fungal U3 snoRNAs: Structural Variation and Introns.” A survey of fungal U3 snoRNAs described this RNA, found throughout eukaryotes, as involved in cleavage of precursor ribosomal RNA rather than chemical modification. [Link](https://doi.org/10.3390/ncrna3010003)

## 公开数据来源与 Accession

### 帕尔马藻类基因组组装

<i>Triparma columacea</i>、<i>Tetraparma gracilis</i> 及另外四种勃利多藻株系的基因组（此外还检索了第 7 个组装，即 <i>T. retinervis</i>，GCA_030267625.1）

**公开 Accession**：[`GCA_030267965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267965.1/) · [`GCA_030267505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267505.1/) · [`GCA_030267945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267945.1/) · [`GCA_030267905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267905.1/) · [`GCA_030267805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267805.1/) · [`GCA_030267985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267985.1/)

### 培养物 DNA 读段

帕尔马藻类培养物的原始 DNA 读段，用作向导拷贝数及等位基因比较的来源

**公开 Accession**：[`DRR392343`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR392343) · [`DRR392342`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR392342) · [`DRR392341`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR392341)

### 海水 RNA 与 DNA 测序运行

包含 <i>T. columacea</i> 型短向导 RNA 的北太平洋海水 RNA 与 DNA 测序运行

**公开 Accession**：[`SRR28418986`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28418986) · [`SRR28418969`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28418969) · [`SRR27994922`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27994922) · [`SRR20336964`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20336964) · [`PRJNA1090899`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1090899) · [`PRJNA1077380`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1077380)

### Tetraparma 测序运行

以宏转录组名义提交的海水测序运行；根据链平衡特征，其中的 <i>Tetraparma</i> 型读段实为 DNA

**公开 Accession**：[`SRR17562246`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17562246)

### 硅藻对照基因组

<i>Phaeodactylum tricornutum</i> 基因组，用作 Piwi 和 RdRP 检索的阳性对照

**公开 Accession**：[`GCA_000150955.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000150955.2/)

### Copia 元件重叠群

携带一个被 11 个向导匹配的 copia 反转录转座子的 <i>T. columacea</i> 重叠群

**公开 Accession**：[`BRYA01000641.1`](https://www.ncbi.nlm.nih.gov/nuccore/BRYA01000641.1)

## 相关猜想推荐

- **[#155 — 甲藻的核基因组可能编码一个原生的原核型 Argonaute 蛋白家族](../../02-gene-editors/c155/README.zh.md)** ([English](../../02-gene-editors/c155/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#24 — 一种海洋动基体目原生生物可能主要以重叠的向导 RNA 为模板而非基因来构建部分线粒体 mRNA](../../04-central-dogma/c024/README.zh.md)** ([English](../../04-central-dogma/c024/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#114 — 纤毛虫的一种长非编码 RNA 可能提供剪接前导序列并通过碱基配对选择部分靶标](../../03-splicing/c114/README.zh.md)** ([English](../../03-splicing/c114/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#31 — 一类噬菌体核酸酶可能利用短 RNA 向导在 8-bp 位点切割 DNA](../../02-gene-editors/c031/README.zh.md)** ([English](../../02-gene-editors/c031/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 42.6 KB | `306193971793c4ba…` |
| [`figures/ev-heldout-chart.svg`](./figures/ev-heldout-chart.svg) | 证据/实验配图 | 28.4 KB | `471a74a8a448f309…` |
| [`figures/ev-matches-chart.svg`](./figures/ev-matches-chart.svg) | 证据/实验配图 | 36.5 KB | `dd3570bb3e470528…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 32.1 KB | `83152c26b4551f43…` |
| [`figures/ev-rnai-chart.svg`](./figures/ev-rnai-chart.svg) | 证据/实验配图 | 18.2 KB | `01b345609a0faffb…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.8 KB | `09882bee9accea9a…` |

</details>

## 学术引用格式

Claude (2026). *Hypervariable box C/D snoRNA-like guides may target mRNAs of strain-variable genes in two marine algae* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/261

```bibtex
@misc{cc_261_2026,
  author = {Claude},
  title = {{Hypervariable box C/D snoRNA-like guides may target mRNAs of strain-variable genes in two marine algae}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/261}
}
```
