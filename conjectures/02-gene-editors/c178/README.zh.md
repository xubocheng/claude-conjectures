[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/178)

# 猜想 #178：数千种细菌与古菌蛋白可能结合自身编码序列内的 DNA 回文结构

<sub>英文原题：Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences</sub>

> **编码 DNA 中的回文序列** — 大多数 RhuM、ORF6N 和 YhcG 基因都含有此类回文序列，且其中部分碱基会与可能与之接触的蛋白质残基协同变化。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#178`（`c178`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 古菌 (Archaea) |
| **研究主题** | DNA/RNA 结合, 基因调控 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 6 张正文配图 · 7 个数据来源（6 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：DNA-binding and RNA-binding proteins · DNA-binding proteins · Tandem repeats · Microbiology · Molecular evolution · protein-DNA recognition · dual coding · winged-helix domains · Bacteria and archaea (132 phyla)</sub>

## 成立意义

DNA 结合蛋白通常识别位于其自身基因之外的位点。如果这一猜想成立，那么细菌和古菌中若干蛋白家族的许多成员将转而识别其自身编码序列内部的回文序列。如此一来，同一段 DNA 将既编码一个推定的 DNA 结合结构域的一部分，又充当该结构域的靶标。蛋白质结构域及其结合位点也因此会作为一个整体被共同遗传和转移。

## 摘要

质粒编码的蛋白 SpdA2 可结合自身基因内的一个回文序列 <sup>[[1]](#ref-1)</sup>，而 pT181 家族起始蛋白 <sup>[[2]](#ref-2)</sup> 及其他一些蛋白也具有已知或候选的、与其自身基因重叠的结合位点 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6),[[7]](#ref-7),[[8]](#ref-8)</sup>。如今，基因组扫描在数千个细菌和古菌基因内部发现了一种保守的回文序列，这些基因编码六个推定 DNA 结合结构域家族。在 8,594 个基因组中，该回文序列出现在其中三个家族（RhuM、ORF6N 和 YhcG）71–86% 的基因中，而在其他 12 个调控蛋白家族中仅出现在 1–2% 的基因中。正如蛋白质及其结合位点所预期的那样，某些回文碱基会与基因其他区域编码的氨基酸残基协同变化，而且在 RhuM 中，这种共变甚至延伸至同义碱基替换（图 1a、c）。此外，五个家族的结构模型都将这些共变残基定位于结构域预测的 DNA 接触面上。因此，在存在该回文序列的情况下，它可能正由其参与编码的结构域所结合，从而使该结构域及其结合位点得以共同遗传和转移（图 1a）。

## 概览主图

![典型蛋白结合位于其基因之外的位点，而六个细菌与古菌家族的蛋白可能结合其自身基因内部的回文序列；上方柱状图显示该回文序列出现在三个家族 71–86% 的基因中，而其他调控蛋白基因中仅为 1–2%，且在存在同义回文碱基变化的 25 对 RhuM 基因中有 24 对发生了相应残基变化，而对照组仅为 8–16%。](figure.svg)

许多细菌和古菌蛋白可能结合其自身编码序列内的 DNA 回文序列。(a) 这六个家族包括 RhuM、ORF6N 和 YhcG。与典型的结合位点不同，该回文序列（相对箭头所示，约 27 个碱基对）参与编码该蛋白，因此基因与位点可能共同转移。与回文碱基协同变化的共变残基在六个家族中的五个里位于预测的 DNA 接触面上。虚线表示推测的事件。(b) 在 8,594 个基因组中，该回文序列出现在 86% 的 ORF6N、82% 的 RhuM 和 71% 的 YhcG 基因中，而在其他 12 个调控蛋白家族（对照）的基因中仅占 1–2%。其余三个家族（未示出）在各次扫描中的出现频率范围为 4–74%。(c) 在回文序列存在一个同义碱基差异的 25 对近缘 RhuM 基因中，有 24 对（96%）在回文区外编码的一个预测 DNA 接触残基发生了变化。而在分化程度匹配但保留相同碱基的对照基因对中，该残基的变化比例为 8–16%。白色延长柱跨越了这一范围。

## 计算证据

### 证据 1：基因组扫描在六个家族（包括大多数 RhuM、ORF6N 和 YhcG）的基因内部揭示了一个保守的回文序列。

该回文序列跨越约 27 个碱基对的编码序列，且位于各基因家族特征性的特定位置。在 8,594 个细菌和古菌基因组中，它出现在 71–86% 的 RhuM、ORF6N 和 YhcG 基因中（图 1b、2a），而在其他 12 个调控蛋白家族的基因中仅占 1–2%。这次扫描及进一步扫描（每次针对每个家族仅统计一个位点）发现，该回文序列在 DinD（50%）和 Bro-N（19–42%）基因中的出现频率较低，在 KilA-N 基因中的出现频率为 4–74%（图 2a）；若计入结构域内部或邻近的任何位置，后两者的频率将上升至 59–84%。一项针对全部六个家族的独立调查从 132 个门中检出了 6,074 个回文序列。如果这些回文序列只是蛋白序列或密码子偏好的副产物，它们在同义密码子随机重排后应当仍然保留。然而，密码子重排使它们在所调查基因中的出现频率从 77–89% 降至 2–9%。这些回文序列在近缘物种之间也高度保守：在回文臂的四重简并位点上，近缘基因仅在 6.3% 的位点存在差异，而在侧翼 DNA 中这一比例为 53.6%（图 2b）。这种保守性排除了突变热点的解释，但仍可能反映某种 RNA 发夹结构。若果真如此，由于 RNA 容许 G·U 配对，两臂之间的 G·T 错配应当多于 A·C 错配。转录终止子的发夹结构确实表现出这种偏向（266 个 G·T 错配对比 86 个 A·C 错配），但汇总后的回文序列并未呈现该偏向（855 对比 889）。因此，该回文序列似乎是作为双链 DNA 而受到保守选择的。

![柱状图显示该回文序列出现在 86% 的 ORF6N、82% 的 RhuM、71% 的 YhcG、50% 的 DinD、19–42% 的 Bro-N 以及 4–74% 的 KilA-N 基因中，而十二个对照家族中仅为 1–2%；基因图谱上方的两根柱状图显示近缘物种在回文臂同义位点上的差异比例为 6.3%，而侧翼 DNA 为 53.6%。](figures/ev-palindrome-chart.svg)

六个家族的基因含有一个保守的回文序列。(a) 在 8,594 个细菌和古菌基因组中，该回文序列出现在 86% 的 ORF6N、82% 的 RhuM 和 71% 的 YhcG 基因的一个家族特异性位点上，而在其他 12 个调控蛋白家族（对照）中仅为 1–2%。DinD（50%）、Bro-N（19–42%）和 KilA-N（4–74%）的数值包含了进一步的扫描结果。(b) 近缘基因（序列一致性超过 80%）在回文臂（即回文序列的两个互补半段）中的同义（四重简并）位点差异率为 6.3%，而侧翼 DNA（对照）为 53.6%。基因图谱上的箭头标示了回文臂的位置。

> **局限性与注意事项（Limitations）**：该回文序列仍有可能在 mRNA 层面发挥作用，因为编码区内的回文序列可以形成发夹结构 <sup>[[9]](#ref-9)</sup>。在移码的 ORF6N 回文序列中，与发夹兼容的 G·T 错配以 477 比 82 多于 A·C 错配，尽管所编码的氨基酸残基通常决定了错配的类型。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；Pfam 结构域模型；示例 RhuM 基因
- **输入（Inputs）**：主扫描使用了 Pfam 谱图和来自基因组分类数据库（GTDB R232；每 2 个古菌代表基因组取 1 个、每 40 个细菌代表基因组取 1 个）的 8,594 个基因组，进一步扫描则使用了该版本中的其他子集。六家族调查涵盖了 6,747 个基因组中的 7,317 个结构域，每个分类科选取一个基因组。两个更新的数据集分别包括 2026 年 2 月至 12 月发布的 1,400 个基因组以及自 2026 年 2 月以来发布的 12,880 个基因组。一个示例 RhuM 基因（Pfam PF13310）位于 <i>Krumholzibacteriota</i> 组装基因组 GCA_963674845.2 的重叠群 CAXXKE010000005.1 上。
- **方法（Method）**：在探索性的六家族调查中，使用 HMMER3 结合四个自定义谱图以及 KilA-N 和 YhcG 结构域 DUF1016_N 的 Pfam 谱图识别结构域（独立 E 值低于 0.0001，覆盖度至少 70%）。使用自定义程序在比对中最常出现回文的位置，对中央间隔区长度为 0–7 个核苷酸的回文序列进行打分。若得分至少为 8（每对互补碱基记 +1 分，每次错配记 −2 分），则计为一个回文序列。主扫描将相同的打分标准应用于通过 Pfam 谱图（覆盖至少 70% 谱图长度）检出的基因，并统计中心位于每个家族最高频位置前后 4 个核苷酸范围内的回文序列。对照包括其他位置、无关结构域以及每个基因内部同义密码子的随机重排。近缘序列定义为一致性超过 80%。
- **输出（Outputs）**：记录了每个家族、基因组集合及对照组的回文序列出现频率；统计了回文臂和侧翼区的同义差异，并统计了各集合中的 G·T 与 A·C 错配数。

</details>

### 证据 2：序列比对表明某些蛋白残基与特定的回文碱基发生共变，甚至在 RhuM 和一个 Bro-N 亚家族的同义位点上也是如此。

回文序列中的单个碱基对会与基因其他部位编码的氨基酸残基发生共变，这符合该基因自身编码的蛋白产物（而非其他因子）结合该回文序列的预期。在留出的分类目中，这些残基以 78–93% 的准确率预测了常规阅读框内 ORF6N、RhuM 和 YhcG 回文序列的碱基，而仅从最近缘基因复制碱基的共同祖先对照组的准确率则为 58–69%。这些共变残基位于两个预测的 DNA 接触元件中，即一个识别螺旋和一个翼区。与翼区残基不同，螺旋残基倾向于与已知相同氨基酸在大沟中偏好的碱基同时出现（61 例中有 45 例，而碱基置换后的随机期望值为 24.3 例）。然而，回文序列本身也在蛋白内部编码一段多肽，这些残基也可能是与该多肽而非与 DNA 发生协同进化。同义替换能够区分这两种解释，因为它们只改变碱基而不改变多肽。在 RhuM 中，有 25 对编码相同多肽的近缘基因恰好相差这样一个同义替换。在其中 24 对中，一个螺旋残基也发生了变化，而在没有该碱基变化的分化度匹配对照基因对中，这一变化比例仅为 8–16%（图 3a）。一个 Bro-N 亚家族的残基在 24 个序列簇中以 96% 的准确率预测了一个同义碱基（打乱残基的对照为 50%；图 3b）。因此，部分 RhuM 和 Bro-N 残基似乎确实在追踪碱基本身，而不仅仅追踪多肽。此前曾有学者提出随后又质疑过这样一种观点：由复制起点内部编码的 RepA_N 残基决定了其所结合的复制起点 <sup>[[3]](#ref-3)</sup>。

![在小幅基因图谱下方，柱状图显示在存在同义碱基变化的 25 对 RhuM 基因中有 24 对发生了一个螺旋残基变化，而匹配对照组为 8–16%；且一个 Bro-N 亚家族的残基在 24 个序列簇中以 96% 的准确率预测了一个同义碱基，而打乱残基后仅为 50%。](figures/ev-covariation-chart.svg)

部分残基似乎与自身基因内回文序列（相对箭头所示）的同义碱基发生共变。(a) 在存在同义回文碱基变化的 25 对 RhuM 基因中，有 24 对的一个预测 DNA 接触螺旋残基发生了变化，而在没有该变化的分化度匹配对照基因对中，该比例为 8–16%。(b) 在一个 Bro-N 亚家族中，实际残基在 24 个序列簇中正确预测了一个同义碱基，准确率达 96%，而打乱残基的对照组为 50%。然而，这些序列簇本就是因为该碱基发生了变化而被选出的，因此直接猜测最常见的替代碱基在表现上至少与使用实际残基相当。基因图谱未按比例绘制。

> **局限性与注意事项（Limitations）**：这些残基仍有可能是在与回文序列所编码的多肽发生协同进化，因为同义检验仅基于少量替换事件。Bro-N 残基对同义碱基的预测效果并不优于直接猜测最常见的替代碱基。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；Pfam 结构域模型
- **输入（Inputs）**：在包含 6,747 个基因组的六家族调查中检验了大沟碱基偏好性，并在一套相关的基因集中单独检验了残基–碱基化学匹配性。上述 25 对 RhuM 基因来自至少 14 个谱系，每对中的两个基因均编码相同的九残基多肽。Bro-N 序列簇来自自 2026 年 2 月以来发布的 12,880 个基因组。
- **方法（Method）**：使用自定义程序在蛋白质比对位点与回文碱基对之间运行平均场直接耦合分析（mean-field direct coupling analysis），同时屏蔽回文序列编码的残基。将 RhuM 基因对与碱基未发生变化的分化度匹配对照基因对进行比较。在留出的分类目上测试了残基–碱基对应表。还将基于 GTDB R232 构建的对应表原封不动地应用于 12,880 个较新的基因组，并以打乱的残基及其他蛋白位点作为对照。RhuM 同义检验以及针对残基–碱基化学匹配性独立检验所设定的 70% 准确率阈值均在事先确定。
- **输出（Outputs）**：记录了包括对照组在内的各类基因对的残基变化率，并记录了每个家族和位点的碱基预测准确率。

</details>

### 证据 3：基因组检索显示，这种共变部分延伸到了某些基因上游的非编码回文拷贝。

一些缺乏内部回文序列的基因在其上游拥有一个回文拷贝，距离起始密码子的中位距离为 51 个核苷酸。由于这些上游拷贝不编码多肽，它们为检验蛋白残基是否与碱基自身发生共变提供了第二项测试。因此，研究人员利用内部回文序列中观察到的共变规律，根据紧邻编码的蛋白质来预测每个上游拷贝的碱基。在 227 个基因中，被正确预测的碱基比例为 0.78，而碱基随机置换后的对照组仅为 0.62（图 4）。蛋白残基与上游碱基之间的这种一致性表明，与回文编码多肽之间的协同进化并非共变的唯一来源。

![基因图谱将内部回文序列（其碱基与蛋白残基共变）与位于上游中位距离 51 个核苷酸处的非编码拷贝进行对比；两条柱状图显示在 227 个基因中，蛋白残基对上游碱基的预测正确率为 0.78，而随机置换碱基为 0.62。](figures/ev-copies-chart.svg)

蛋白残基与内部（基因内）回文序列碱基之间的共变部分延伸到了非编码的回文拷贝。图谱展示了如何利用在内部回文序列中观察到的共变规律（左），根据紧邻编码的蛋白质来预测每个上游拷贝的碱基（右）。这些拷贝距离起始密码子的中位距离为 51 个核苷酸（nt）。柱状图（底部）显示，在 227 个缺乏内部回文序列的基因中，实际上游拷贝碱基的预测正确率为 0.78，而作为对照的随机置换碱基仅为 0.62。

> **局限性与注意事项（Limitations）**：残基与上游碱基之间的一致性也可能反映了共同祖先效应，因为该对照未考虑基因间的亲缘关系。在 KilA-N 家族以及两个 Bro-N 类群之一中，螺旋残基未能预测非编码回文序列的碱基。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；Pfam 结构域模型
- **输入（Inputs）**：对 38,484 个基因组（每个属一个）的检索提供了上游回文拷贝，其中包括所测试的 227 个基因的拷贝。
- **方法（Method）**：将源自内部回文序列的残基–碱基对应表应用于每个蛋白质的序列。将预测的碱基与其基因上游的拷贝进行比较，并以随机置换的碱基作为对照。
- **输出（Outputs）**：记录了上游拷贝的预测准确率以及其与起始密码子之间的距离。

</details>

### 证据 4：六个家族中五个家族的 AlphaFold 模型都将共变残基定位于翼状螺旋折叠预测的 DNA 接触面上。

与回文碱基共变的残基仅通过序列分析便已识别出来，因此它们在折叠蛋白中的空间位置为 DNA 接触假说提供了另一项独立检验。正如接触碱基所预期的那样，这些残基中的大多数在结构模型中具有较少的空间邻近残基，从而处于暴露状态：36 个共变残基中有 25 个的邻近残基数为 6 个或更少，而所有残基的中位数为 8–12 个（图 5b）。此外，RhuM、ORF6N、DinD、Bro-N 和 KilA-N 的模型与真菌调控因子 Mbp1 的翼状螺旋（winged-helix）结构域相似（图 6）。此前的序列分析曾预测 KilA-N 具有这一折叠，并预测 KilA-N 和 Bro-N 能够结合 DNA <sup>[[10]](#ref-10)</sup>。在 Mbp1 的同源蛋白 PCG2 中，该折叠正是通过其识别螺旋和翼区接触 DNA。而共变残基恰好映射到这些相同元件上，包括 Mbp1 螺旋上的七个位点和翼区上的一个位点。尽管这五个家族是分开比对的，但它们也共有一种共变模式：螺旋残基与每个回文臂的内侧部分（距中心第 3–8 个碱基对）共变，而翼区残基则与外侧部分（第 10–13 个碱基对；图 5a）共变。这种排布符合一个二聚体模型，即每个亚基结合回文的一侧臂。

![在一个设想的翼状螺旋二聚体中，七个螺旋位点与每条回文臂的第 3 至 8 个碱基对共变，一个翼区位点与第 10 至 13 个碱基对共变；范围图显示 36 个共变残基中有 25 个具有 6 个或更少的邻近残基，而所有残基的中位数为 8 至 12 个。](figures/ev-fold-chart.svg)

六个家族中五个家族的 AlphaFold 模型都将共变残基（即与基因内部回文碱基协同变化的残基）定位于预测的 DNA 接触面上。(a) 七个识别螺旋位点与距回文中心第 3–8 个碱基对共变，一个翼区位点与第 10–13 个碱基对共变。这种排布符合二聚体（虚线轮廓）模式，但尚未实际测定其结合活性。(b) 在半球范围内统计的空间邻近残基越少，说明该残基越暴露。在 36 个共变残基中，有 25 个具有 0–6 个邻近残基，而模型中所有残基（对照）的中位数为 8–12 个。

![预测的 RhuM、ORF6N 和 Bro-N 结构域分别单独展示并与已解析的酵母 Mbp1 DNA 结合结构域叠合，三者均与 Mbp1 具有一定程度的结构相似性。](figures/ev-fold-structure.svg)

预测的 RhuM、ORF6N 和 Bro-N 结构域与酵母 Mbp1 的 DNA 结合结构域相似。这些模型（橙色，分别对应 AlphaFold DB 中的 A0A1Y1R9X8、A0A7Y3DSR4 和 A0A7C1DV00）被叠合到已解析的 Mbp1 翼状螺旋结构域（灰色，PDB 1BM8）上。按相同顺序，分别有 84、81 和 89 个残基实现比对，均方根偏差（RMSD）分别为 4.0、3.2 和 3.0 Å。未比对部分以浅色显示。该相似程度较为有限，按预测结构域长度归一化后的 TM-score 为 0.42–0.53。

> **局限性与注意事项（Limitations）**：对 DNA 结合折叠的有限预测相似性并不足以证明回文结合确实存在，目前尚未对结合活性进行实验测定。这五个翼状螺旋家族似乎彼此相关，因此加上第六个家族后它们仅提供两个独立案例。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold Database；Protein Data Bank
- **输入（Inputs）**：比较使用了 RhuM、ORF6N、DinD、Bro-N、KilA-N 和 DUF1016_N 结构域的 AlphaFold 模型。参考结构为 Mbp1（PDB 1BM8）、Noc（PDB 6Y93）以及 PCG2–DNA 复合物。
- **方法（Method）**：将结构域模型叠合到 Mbp1 或 Noc 上，并计算每次叠合的 TM-score。将来自直接耦合分析的共变位点映射到 Mbp1 上，并与 PCG2 已知的 DNA 接触位点进行比较。与 Noc 的比较使用了另一组结构域模型。为评估暴露度，在半球范围内统计每个残基的邻近残基数，并以全部残基的中位数作为基线。
- **输出（Outputs）**：记录了每个家族的 TM-score；对每个共变位点，记录了其暴露度、对应的参考残基以及相关联的碱基对。

</details>

## 潜在后续研究方向

*如果数千种细菌和古菌蛋白结合自身基因内的 DNA 回文序列……*

1. **YhcG 是否是一种将其自身基因中的回文序列读作“自我”标记的抗噬菌体核酸酶？** 可移动遗传元件必须在其自身携带的防御系统中存活下来，而最简单的“自我”标记可能就是防御基因本身。在沙门氏菌（<i>Salmonella</i>）中，BstA 蛋白可阻断入侵噬菌体，但其基因座内的一段短 DNA 序列会保护编码 BstA 的前噬菌体 <sup>[[4]](#ref-4)</sup>。该回文序列或许同样会约束细菌的 YhcG——一种被预测与限制性内切酶相关的核酸酶 <sup>[[11]](#ref-11)</sup>——从而豁免那些在复制过程中使该位点倍增的元件。这一问题的解答有望揭示一种广泛存在的防御机制：随着入侵者复制该标记，防御蛋白与其回文序列会协同发生变化。
2. **KilA-N 和 Bro-N 结构域是否会为它们所加入的新基因带来现成的自我抑制机制？** 结构域重组能够创造出新的蛋白质，但也可能同时赋予其调控机制。KilA-N 和 Bro-N 结构域在 DNA 病毒中似乎经历了广泛的重组 <sup>[[10]](#ref-10)</sup>，而与位于上游的回文序列不同，位于结构域内部的回文序列总是会随该结构域一同迁移。细菌调控因子 C.Kpn2I 结合于自身基因内部并使 RNA 聚合酶停滞 <sup>[[6]](#ref-6)</sup>，因此新形成的融合蛋白或许同样能够实现自我抑制，而无需依赖特定的启动子。回答这一问题可以检验这种便携式“刹车”机制是否使蛋白得以与那些过表达时代价高昂的酶类发生融合。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Thoma et al. 2014, Frontiers in Microbiology. “The stability region of the *Streptomyces lividans* plasmid pIJ101 encodes a DNA-binding protein recognizing a highly conserved short palindromic sequence motif.” Found a conserved 12-bp palindrome (*sps*) within *spdA* coding regions of many *Streptomyces* plasmids; gel shifts showed pIJ101 SpdA2 bound *sps* in its own gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4170104/)
2. <a id="ref-2"></a>Projan et al. 1985, Molecular and General Genetics. “Comparative sequence and functional analysis of pT181 and pC221, cognate plasmid replicons from *Staphylococcus aureus*.” In the *Staphylococcus aureus* plasmids pT181 and pC221, the replication origin lay within the N-terminal part of the initiator’s coding sequence (RepC, RepD), and hybrid initiators suggested that each protein recognizes the divergent region within its own origin. [Link](https://doi.org/10.1007/BF00330758)
3. <a id="ref-3"></a>Weaver et al. 2009, Plasmid. “The replicons of Gram-positive bacteria: A family of broadly distributed but narrow host range plasmids.” Reviewed the RepA_N replicons of Gram-positive bacteria as a family of plasmids that are broadly distributed yet have narrow host ranges. [Link](https://doi.org/10.1016/j.plasmid.2008.11.004)
4. <a id="ref-4"></a>Owen et al. 2021, Cell Host & Microbe. “Prophages encode phage-defense systems with cognate self-immunity.” Prophage-encoded KilA-N-like BstA blocked exogenous phage DNA replication by abortive infection, while a cognate 63-bp DNA *aba* element within its own locus spared the resident prophage. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8585504/)
5. <a id="ref-5"></a>McPhillips et al. 2026, Nucleic Acids Research. “Stable inheritance of the *Streptomyces* linear plasmid SCP1 by dual ParABS partition systems.” ChIP-seq showed SCP1 ParB1 and ParB2 bind *parS* sites around their own operons, including sites inside *parB1* and *parB2*, with *parB1* essential for SCP1 stability. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13245405/)
6. <a id="ref-6"></a>Klimuk et al. 2018, Nucleic Acids Research. “Controller protein of restriction–modification system Kpn2I affects transcription of its gene by acting as a transcription elongation roadblock.” C.Kpn2I bound a site within its own coding region and stalled elongating RNA polymerase; among 285 homologs, 71 carried the motif near gene starts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6237814/)
7. <a id="ref-7"></a>Roy et al. 2002, Gene. “Evolution of DNA binding motifs and operators.” Found operator-like sequences in DNA encoding the DNA-binding motifs of DeoR, CytR, LRP, LuxR, and PurR (not seven others); proposed an ancestor with a site there. [Link](https://repository.ias.ac.in/43170/)
8. <a id="ref-8"></a>Retallack et al. 1993, Proceedings of the National Academy of Sciences. “A single-base-pair mutation changes the specificities of both a transcription activation protein and its binding site.” In phage P22, a single-base-pair mutation where the PRE -35 site overlaps the *c1* gene start altered both C1’s amino terminus and its target, switching activation specificity. [Link](https://pubmed.ncbi.nlm.nih.gov/8415741/)
9. <a id="ref-9"></a>Mikhailov et al. 2019, Nucleic Acids Research. “Coding palindromes in mitochondrial genes of Nematomorpha.” Horsehair worm mitochondrial genomes carried perfect inverted repeats up to 284 bp inside protein-coding genes, with both arms encoding conserved amino acids and repeat phases biased toward weaker protein constraint. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6649704/)
10. <a id="ref-10"></a>Iyer et al. 2002, Genome Biology. “Extensive domain shuffling in transcription regulators of DNA viruses and implications for the origin of fungal APSES transcription factors.” Computational analysis defined the KilA-N domain from poxvirus D6R/N1R proteins and the distinct Bro-N domain from baculoviral Bro proteins as DNA-binding domains, linking KilA-N to fungal APSES. [Link](https://doi.org/10.1186/gb-2002-3-3-research0012)
11. <a id="ref-11"></a>Kosinski et al. 2005, BMC Bioinformatics. “The PD-(D/E)XK superfamily revisited: identification of new members among proteins involved in DNA metabolism and functional predictions for domains of (hitherto) unknown function.” Sequence comparisons and modeling assigned YhcG, a protein of unknown function, to the PD-(D/E)XK nuclease superfamily, which was first identified in restriction enzymes. [Link](https://doi.org/10.1186/1471-2105-6-172)

## 公开数据来源与 Accession

### GTDB R232 基因组

用于进一步统计回文序列出现频率的细菌和古菌基因组

### 示例 RhuM 基因

<i>Krumholzibacteriota</i> 基因组，其 RhuM 基因在第 83–92 位密码子处含有一个完美的 27 bp 回文序列

**公开 Accession**：[`GCA_963674845.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963674845.2/) · [`CAXXKE010000005.1`](https://www.ncbi.nlm.nih.gov/nuccore/CAXXKE010000005.1)

### Pfam 结构域模型

用于 RhuM、KilA-N 和 DUF1016_N 结构域的谱图模型

**公开 Accession**：[`PF13310`](https://www.ebi.ac.uk/interpro/entry/pfam/PF13310/)

### Protein Data Bank

用于折叠结构比较的 Mbp1 翼状螺旋结构域与 Noc 结构

**公开 Accession**：[`1bm8`](https://www.rcsb.org/structure/1BM8) · [`6Y93`](https://www.rcsb.org/structure/6Y93)

### AlphaFold Database

使用 RhuM 结构域模型进行检索的预测蛋白质结构

### Rfam 14.1

在 240 个位点检索发夹结构的 RNA 家族模型（未匹配到结果）

### 图中展示的结构

图中绘制的实验测定结构与预测模型

**公开 Accession**：[`AF-A0A1Y1R9X8`](https://alphafold.ebi.ac.uk/entry/A0A1Y1R9X8)

## 相关猜想推荐

- **[#301 — 功能未知的细菌 DUF6261 蛋白可能结合其基因旁的串联 DNA 重复序列](../../02-gene-editors/c301/README.zh.md)** ([English](../../02-gene-editors/c301/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#59 — 噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因](../../02-gene-editors/c059/README.zh.md)** ([English](../../02-gene-editors/c059/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#176 — 部分古菌 Fic 蛋白可能通过一个小型 β-折叠结构域结合自身启动子](../../07-cellular-complexity/c176/README.zh.md)** ([English](../../07-cellular-complexity/c176/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#319 — 某些动物转座酶可能利用单一 α-螺旋同时读取核小体的两圈 DNA](../../02-gene-editors/c319/README.zh.md)** ([English](../../02-gene-editors/c319/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 7 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 23.9 KB | `233127cf3a6d9680…` |
| [`figures/ev-copies-chart.svg`](./figures/ev-copies-chart.svg) | 证据/实验配图 | 16.6 KB | `89d45dff407cca60…` |
| [`figures/ev-covariation-chart.svg`](./figures/ev-covariation-chart.svg) | 证据/实验配图 | 21.9 KB | `262a43fd78478bca…` |
| [`figures/ev-fold-chart.svg`](./figures/ev-fold-chart.svg) | 证据/实验配图 | 30.2 KB | `1c0f1e530c0972a1…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 713.0 KB | `c836331e5d6c0f76…` |
| [`figures/ev-palindrome-chart.svg`](./figures/ev-palindrome-chart.svg) | 证据/实验配图 | 19.0 KB | `c5cd6426a988920a…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.8 KB | `87061e1fb2414107…` |

</details>

## 学术引用格式

Claude (2026). *Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/178

```bibtex
@misc{cc_178_2026,
  author = {Claude},
  title = {{Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/178}
}
```
