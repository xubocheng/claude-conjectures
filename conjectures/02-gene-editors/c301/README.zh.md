[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/301)

# 猜想 #301：功能未知的细菌 DUF6261 蛋白可能结合其基因旁的串联 DNA 重复序列

<sub>英文原题：Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes</sub>

> **细菌中的候选重复序列结合蛋白** — 在所检测的 DUF6261 基因谱系中，有四分之三在其紧邻上游存在重复序列阵列，且重复单元中的碱基与蛋白中的氨基酸残基存在弱共变。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#301`（`c301`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | DNA/RNA 结合, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 5 个数据来源（3 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：DNA-binding and RNA-binding proteins · DNA-binding proteins · Tandem repeats · Microbial genomics · Protein-DNA recognition · DUF6261 · Tandem repeat arrays · Residue-base co-variation · Bacteroidota (Porphyromonas, Parabacteroides) and other bacteria</sub>

## 成立意义

细菌基因组中可能含有非编码序列阵列，其中一段短 DNA 序列呈串联重复。许多此类阵列缺乏已知的结合伴侣，但包括质粒着丝粒在内的另一些阵列则会与在其旁侧编码的蛋白结合。如果这一猜想成立，功能未知家族 DUF6261 的小型螺旋蛋白及其同源蛋白同样会结合各自基因旁的重复序列阵列。如此一来，一些原本被视为复制滑移产物的重复序列实际上将是蛋白结合位点。

## 摘要

某些原核生物串联重复阵列 <sup>[[1]](#ref-1)</sup> 尽管序列存在变异，却仍保持恒定的重复单元长度（20–23、40–43 或 52 nt）<sup>[[2]](#ref-2)</sup>，这促使人们推测有蛋白沿这些阵列聚合 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。另一些阵列则被其基因旁侧编码的蛋白所结合，例如质粒蛋白 ParR <sup>[[4]](#ref-4),[[5]](#ref-5)</sup> 或毒素 StaN（其同源蛋白的基因也富集于串联重复序列旁）<sup>[[6]](#ref-6)</sup>。目前的基因组调查表明，DUF6261（未知功能结构域 6261）蛋白也普遍编码于重复序列阵列旁。在 489 个基因谱系中，75% 在其紧邻上游拥有一个阵列，而在对照侧翼区中这一比例仅为 3%。重复序列阵列同样富集于相关蛋白基因的旁侧，这些相关蛋白含有一个或两个螺旋单元。在这些同源蛋白中，位于双单元基因旁的 20–22 bp 重复序列呈回文结构的比例低于单单元基因旁。此外，DUF6261 基因旁阵列中的碱基与该蛋白的 6 个氨基酸残基存在弱共变。综合上述关联，DUF6261 蛋白及其同源蛋白可能结合位于其基因旁的阵列的双链 DNA（图 1a）。

## 概览主图

![上方示意图显示质粒 ParR 蛋白结合于其基因旁的 DNA 重复序列上，虚线轮廓的 DUF6261 蛋白同样位于其基因旁的重复序列上；下方柱状图显示 75% 的 DUF6261 基因谱系旁存在重复序列（对照组为 3%），以及利用候选残基将 68% 的旁系同源蛋白对正确分配到各自对应的重复序列（对照残基为 59%）。](figure.svg)

细菌 DUF6261（未知功能结构域 6261）蛋白及其同源蛋白可能结合其基因旁的串联 DNA 重复序列。（a）质粒蛋白 ParR 结合其基因（实线轮廓）旁的重复序列（金色），而所提出的 DUF6261 蛋白（虚线轮廓）的结合尚未经过实验验证。拷贝数仅为示意。（b）在 489 个 DUF6261 基因谱系（蛋白序列一致性至少为 70% 的类群）中，75% 在上游 600 bp 内存在重复序列（单个重复单元多为 41–42 bp），而在同一重叠群（contig）其他位置的 415 个对照基因中该比例仅为 3%。（c）DUF6261 蛋白的 6 个残基（其中 1 个位于蛋白中部）与重复序列中的碱基存在弱共变。圆形和三角形表示不同的替代残基或碱基。柱状图显示 1,828 对远缘旁系同源蛋白被分配至各自重复序列的频率：使用这 6 个候选残基（其中 1 个位于蛋白中部）时分配正确率为 68%，使用蛋白其他位置匹配的对照残基时为 59%，而随机预期正确率为 50%。

## 计算证据

### 证据 1：基因组调查显示串联重复序列阵列富集于 DUF6261 及另外四个蛋白家族基因的旁侧。

在留作验证的 489 个 DUF6261 基因谱系中，75% 在紧邻上游存在一个串联重复序列阵列，而在对照侧翼区中这一比例仅为 3%（在按上游非编码 DNA 长度匹配对照的其他计数中为 4–8%；图 1b、图 2）。视阵列判定标准的严格程度不同，独立计数显示 31–72% 的基因旁存在阵列，而对照基因旁的比例低于 3%。这些非编码、非 CRISPR 阵列的重复单元长度多为 41 或 42 bp，与此前报道的一个家族成员——<i>Porphyromonas gingivalis</i> 的 <i>hagB</i> 基因上游重复序列长度一致 <sup>[[7]](#ref-7)</sup>。由 20–22 bp 或 40–44 bp 重复单元构成的阵列同样富集于另外五个蛋白家族中四个家族基因的旁侧，其中包括 DUF6261 的同源家族以及一个表面上不相关的家族。在这四个家族中，10–24% 的基因紧邻此类阵列，而在相同大小的对照基因中这一比例仅为 0.5–1.4%。这种邻近性使 DUF6261 蛋白及其同源蛋白成为结合这些阵列的候选蛋白。在同源蛋白中，20–22 bp 重复序列的对称性在编码单个螺旋单元的基因与编码两个螺旋单元的基因之间也存在差异。按照较为宽松的定义，这些重复序列在单单元基因旁（52% 的阵列）以及远离这两类基因的位置（38%；或在分别携带单单元基因与双单元基因的基因组中各占 35% 与 21%）均常呈回文结构。然而，在双单元基因旁，它们仅在 6% 的阵列中呈回文结构。单单元基因与双单元基因之间的这种反差在第二项调查中再次出现，并在两个蛋白家族内部均成立（双单元基因旁的 330 个阵列中 94% 为非回文结构，而单单元基因旁的 622 个阵列中为 56%）。在这两个家族中，这一差异符合如下推测：单单元蛋白以同源二聚体形式结合回文序列，而双单元蛋白以单体形式结合非回文重复序列。

![上方示意图展示了 DUF6261 基因上游检索区域及其对照区域；下方柱状图显示 75% 的 DUF6261 基因谱系旁存在串联重复序列阵列（对照区域为 3%），以及另外四个家族中 10–24% 的基因旁存在阵列（相同大小对照基因为 0.5–1.4%）。](figures/ev-neighbours-chart.svg)

串联重复序列阵列富集于 DUF6261（未知功能结构域 6261）及另外四个蛋白家族基因的旁侧。该示意图（基因大小和重复次数仅为示意）展示了一个 DUF6261 基因、其旁侧阵列以及另一基因上游的对照区域。上方柱状图显示 75% 的 DUF6261 基因谱系（蛋白序列一致性至少为 70% 的类群）上游 600 bp 内存在阵列，而对照区域中仅为 3%。下方柱状图显示其他家族中 10–24% 的基因旁以及相同大小对照基因中 0.5–1.4% 的基因旁存在阵列，浅色线段表示这些比例区间。

> **局限性与注意事项（Limitations）**：位置邻近并不证明存在结合，因为这些阵列可能只是与相应基因共同遗传。已发表的研究将一个家族成员与细胞表面及黏附功能联系起来；仅凭缺失信号肽这一点才推测这些蛋白位于细胞质中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam DUF6261 家族
- **输入（Inputs）**：对 DUF6261（Pfam PF19775）的调查使用了 656 个留出验证的基因谱系（其中 489 个纳入评分）以及 40,892 个拟杆菌门（Bacteroidota）的 40–44 bp 非编码重复序列阵列。其他几个家族对应 Pfam 39.0 条目，包括 DUF15557、DUF15140 和 DUF13862，其中最后一个与 DUF6261 没有可检测到的同源关系。第一项回文调查覆盖了 111,654 个基因组，第二项覆盖了另外 87,195 个基因组以及宏基因组重叠群。
- **方法（Method）**：在每个 DUF6261 基因上游 600 bp 范围内检索阵列（两个相邻、序列一致性至少为 60% 的 40–43 bp 单元），同时在同一重叠群上距离超过 2 kb 的另一基因上游区域（415 个对照）进行相同检索。每个谱系（序列一致性至少为 70% 的双单元蛋白）由一个两侧各组装有 600 bp 序列的基因代表。这些蛋白与用于发现该模式的蛋白之间的序列一致性均低于 70%，且在一致性低于 50% 的 233 个谱系中，有 64% 存在阵列。其他家族按单基因（800 bp 窗口）或单属（1 kb 窗口）与相同大小的对照基因进行比较。在宽松定义下，若 20–22 bp 重复序列的自互补性高于随机打乱后的重复序列（<i>P</i> ≤ 0.05），则判定为回文序列；更严格的定义仅基于共有序列。排除了长度超过 175 个残基的单单元蛋白，且第一项调查中的频率在序列一致性至少为 50% 的基因类群上取均值（267 个单单元类群和 428 个双单元类群）。留出验证检验和第二项调查均为预先设定的分析，而两个家族内部的比较属于探索性分析。
- **输出（Outputs）**：对每个基因、谱系或属评估其是否具有邻近阵列，并对每个阵列评估重复单元长度、重复序列对称性及附近是否存在 DUF6261 或相关基因。

</details>

### 证据 2：序列比对进一步表明，DUF6261 蛋白及部分同源蛋白的氨基酸残基与邻近阵列中的碱基存在弱共变。

为寻找可能识别 DNA 的氨基酸残基，研究者在 DUF6261 蛋白中检索与邻近阵列碱基协同变化的位点。该检索鉴定出 6 个候选残基：3 个位于 N 端附近，1 个位于蛋白中部，2 个位于约四分之三处。排名最前的 N 端候选残基在留作检验的基因组中得到复现，在 242 个比对位点中其共变程度位居第一。由于此类共变仅靠共同祖先遗传即可产生，研究者将这些候选残基与来自蛋白其他部位的匹配对照残基进行了比较。在姊妹谱系之间，候选残基处的替换有 59% 与阵列中的碱基变化方向一致，而对照残基处为 51%（图 3a）。研究者还分别利用这两组残基将远缘旁系同源蛋白对分配至各自对应的阵列。利用候选残基对 1,828 对旁系同源蛋白进行分配时，正确率为 68%，而对照残基为 59%（图 1c）。类似地，在 8 个表现出共变的同源家族中，旁系同源蛋白被正确分配 911 次、错误分配 265 次（图 3b）。综合来看，这些结果仅提供了单个残基识别单个碱基的微弱证据。不过，在针对 DUF6261 的进一步分析中，两个螺旋单元中各有 1 个残基随重复序列内某一回文结构中的一个碱基协同变化（第二个单元的残基关联较弱）；该模式先在 1,466 个蛋白中观察到，随后在另外 791 个蛋白中得到验证，另一组 461 个蛋白的独立统计也结果一致。

![上方蛋白及其邻近阵列的示意图下方，柱状图显示姊妹谱系间 DUF6261 候选残基替换与碱基变化一致的比例为 59%（对照残基为 51%），以及 8 个同源家族中旁系同源蛋白被正确分配至自身阵列 911 次、错误分配 265 次。](figures/ev-residues-chart.svg)

DUF6261 蛋白及部分同源蛋白的氨基酸残基与邻近重复序列阵列中的碱基存在弱共变。圆形和三角形标记示例位点处的变异。（a）在姊妹谱系之间，候选 DNA 识别残基处的替换有 59% 与碱基变化一致（符合经训练规则预测的方向，随机预期为 50%），而来自蛋白其他部位的匹配对照残基仅为 51%。（b）在 8 个表现出共变的同源家族中，利用残基将旁系同源蛋白分配至阵列，其中 911 次分配至该旁系同源蛋白自身的阵列（正确），265 次分配至另一旁系同源蛋白的阵列（错误）。然而，在同源家族中进行的 4 项盲法检验（其中 3 项统计效力不足）未能证实共变关系。

> **局限性与注意事项（Limitations）**：残基与碱基之间的共变可能反映共同祖先遗传，而非 DNA 识别。同源家族中的盲法检验未能证实共变，且在 DUF6261 及其同源蛋白中有若干预测未能通过验证。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组
- **输入（Inputs）**：DUF6261 检验涵盖了 242 个比对位点、585 个留出验证基因组以及 1,828 对远缘旁系同源蛋白。所有均具有 21 bp 重复阵列的同源家族来自 GTDB r232 基因组，包括最初发现共变的 3 个家族以及另外 11 个家族。进一步分析使用了来自 GTDB r232 基因组且旁侧具有 41 或 42 bp 阵列的 1,466 个 DUF6261 蛋白，以及来自公开基因组和宏基因组组装序列且与前者序列一致性低于 60% 的另外 791 个蛋白。
- **方法（Method）**：使用自定义程序对共变进行评分，部分 DUF6261 分析在训练集中排除了测试进化枝。在成对姊妹谱系中统计残基与碱基的协同变化。在进行阵列分配时，将每一对中的两个旁系同源蛋白分别针对该对的两个阵列进行评分。候选残基是在探索性分析中选定的，而盲法检验（4 个家族）及进一步预测均属于预先设定的分析。在进一步分析中，位点、碱基及 DNA 链方向均依据第一组数据集固定。
- **输出（Outputs）**：每对旁系同源蛋白获得一个阵列分配结果，每对姊妹谱系获得替换与碱基变化之间的一致性评分。

</details>

### 证据 3：肠道病毒组分测序读段显示，<i>Parabacteroides goldsteinii</i> 某 DUF6261 位点的等位基因可预测两个远端阵列中哪一个出现覆盖度峰值。

研究者检测了动物肠道样本病毒组分（滤液）的测序读段覆盖度峰值，这类峰值标志着可能结合有蛋白并存留于细胞外的染色体 DNA。研究者在远离任何 DUF6261 基因、且几乎所有 <i>P. goldsteinii</i> 菌株共有的两个阵列 X 和 Y 处评估了峰值。然而，不同菌株在其中一个 DUF6261 位点存在差异，其等位基因 <i>a</i> 和 <i>b</i> 在邻近阵列以及该蛋白 N 端臂的 6 个残基处均有所不同。阵列 X 更接近等位基因 <i>a</i> 的阵列，而阵列 Y 更接近等位基因 <i>b</i> 的阵列。相应地，在携带等位基因 <i>a</i> 的 30 个测序运行（runs）中，有 27 个在 X 处出现峰值，而在 Y 处均无峰值；相反，在携带等位基因 <i>b</i> 的 16 个测序运行中，有 14 个在 Y 处出现峰值，仅 1 个在 X 处出现峰值（图 4）。宏基因组组装序列也呈现相同模式。在这些测序运行中，X 处的峰值在不止一个菌株谱系中伴随等位基因 <i>a</i> 出现，从而排除了菌株背景效应的解释。此外，来自其他动物的 19 个未过滤粪便测序运行虽含有等位基因 <i>a</i>，却缺少该峰值，这反对了 X 在大多数细胞内发生额外复制是其成因的解释。综合而言，这些结果符合如下假设：每种形式的蛋白都会选择性结合与其基因旁阵列相似的远端阵列。

![一个以等位基因示意图为行、以其相似的远端阵列为列的柱状图网格显示：在携带 DUF6261 等位基因 a 的 30 个病毒组分测序运行中，有 27 个在阵列 X 处存在覆盖度峰值且 Y 处无峰值；在携带等位基因 b 的 16 个运行中，有 14 个在 Y 处存在峰值且 1 个在 X 处存在峰值；在 19 个未过滤粪便运行（其中 13 个判定为等位基因 a）中，X 处均无峰值。](figures/ev-versions-chart.svg)

在肠道病毒组分（滤液）中，<i>Parabacteroides goldsteinii</i> 某 DUF6261 位点的等位基因可预测哪一个远端串联阵列出现读段覆盖度峰值，从而标志着存留于细胞外的 DNA。阵列 X（左）在 30 个等位基因 <i>a</i> 运行中有 27 个出现峰值，阵列 Y（右）在 16 个等位基因 <i>b</i> 运行中有 14 个出现峰值。X 与 <i>a</i> 旁侧阵列略为相似，而 Y 更类似于 <i>b</i> 旁侧阵列。用于检验细胞内 X 是否发生额外复制的未过滤粪便对照（底行）缺少该峰值，尽管少数其他未过滤运行中存在峰值。

> **局限性与注意事项（Limitations）**：覆盖度峰值可能反映颗粒中包裹的 DNA 或极少数细胞内的复制，而非蛋白结合。在另一项独立分析中，仅凭蛋白的 N 端臂残基无法预测远端阵列处的峰值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组；NCBI 分离株基因组；SRA 肠道测序运行数据
- **输入（Inputs）**：测序读段来自 232 份动物病毒组分样本（13 项研究），其中 46 份（9 项研究）仅含单一等位基因；此外还有来自一项小鼠研究（PRJEB73455）的 23 个未过滤（全）粪便测序运行。进一步输入的数据包括公开 SRA 测序运行的组装序列，以及 111 个 <i>P. goldsteinii</i> 基因组（包含 40 个分离株和 71 个完整度至少为 90% 的基因组分箱）。
- **方法（Method）**：X 和 Y 距离最近的 DUF6261 基因至少 8 kb，阵列间的相似性通过核苷酸谱相关性进行度量。通过精确 k-mer 匹配比对读段，当至少有 5 条读段覆盖 N 端臂且其中 85% 一致时，即判定该运行的等位基因型。当阵列两侧翼区（距离 0.15–1.5 kb）的平均读段深度至少为 8，且至少达到背景深度及 13–16 kb 处 DNA 读段深度的 4 倍时，判定为存在峰值。在组装序列中，与等位基因的关联要求 <i>P</i> < 0.01，且匹配等位基因的峰值出现频率至少有 3 倍超额。峰值及关联阈值均预先设定。菌株谱系（31-mer 距离在 0.002 以内的基因组）通过其特征性 k-mer 进行识别。对 N 端臂与邻近阵列之间重组事件的分析覆盖了来自 5 个 <i>Parabacteroides</i> 位点的 2,881 个基因拷贝以及来自 <i>P. goldsteinii</i> 的另外 34 个拷贝。
- **输出（Outputs）**：对每个测序运行判定其等位基因型及各阵列处是否存在覆盖度峰值，并为每对阵列计算核苷酸谱相关性。

</details>

## 潜在后续研究方向

<i>如果 DUF6261 蛋白及其同源蛋白确实结合其基因旁的串联 DNA 重复序列……</i>

1. **阵列内的变异重复单元是否能使 DUF6261 蛋白演化出识别新 DNA 序列的能力？** 蛋白与其结合位点如何协同演化一直令人困惑，因为单独改变其中任何一方都可能破坏两者的结合。串联重复阵列或许能缓解这一约束：旧的重复单元可使 DUF6261 蛋白保持结合状态，同时新的变异单元得以扩散。类似地，信号基因的分化拷贝促使 <i>Bacillus</i> 演化出新的信号–受体配对 <sup>[[8]](#ref-8)</sup>，而不断变化的重复序列则可能驱动 <i>Drosophila</i> 着丝粒蛋白的演化 <sup>[[9]](#ref-9)</sup>。追溯 <i>Parabacteroides goldsteinii</i> 的不同等位基因如何在蛋白与阵列两方面产生差异，或许能揭示是否是重复序列率先发生改变。
2. **DUF6261 等位基因是否会影响细菌将哪些染色体片段传递给其他细胞？** 若细菌仅保护其释放的 DNA 中的特定片段，就可能使某些基因更容易扩散。在 <i>Parabacteroides goldsteinii</i> 中，菌株在某 DUF6261 位点的等位基因型可预测两个远端阵列中哪一个的侧翼 DNA 在肠道滤液中过度富集。结合态的蛋白可能会保护这段 DNA，或将其引导进入囊泡——在 <i>Pseudomonas aeruginosa</i> 中，囊泡会优先包裹特定的染色体区域 <sup>[[10]](#ref-10)</sup>。如果近缘细菌会摄取这些 DNA，那么在这些阵列附近发现过量的重组事件将表明这些等位基因在引导基因交换，正如小鼠 PRDM9 的不同变体会激活不同的重组热点一样 <sup>[[11]](#ref-11)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Subirana & Messeguer 2019, BMC Evolutionary Biology. “Satellites in the prokaryote world.” A survey of 261 prokaryotic genomes found satellites unevenly distributed, abundant in *Methanosarcina*, with transposed noncoding long-repeat satellite families only in *Leptospira interrogans* and *Methanocella conradii*. [Link](https://doi.org/10.1186/s12862-019-1504-2)
2. <a id="ref-2"></a>Subirana & Messeguer 2020, Journal of Bacteriology. “Unique Features of Tandem Repeats in Bacteria.” Surveyed tandem repeats across 12,233 bacterial genomes and found noncoding satellites in 85 genomes sharing a constant repeat size despite variable sequence, suggesting selective constraint. [Link](https://doi.org/10.1128/jb.00229-20)
3. <a id="ref-3"></a>Subirana & Messeguer 2021, International Journal of Molecular Sciences. “Tandem Repeats in *Bacillus*: Unique Features and Taxonomic Distribution.” Across 176 *Bacillus* genomes, most tandem repeats had constant 20–21- or 52-nt units of variable sequence, attributed speculatively to a protein that polymerizes along the DNA or small-RNA transcription. [Link](https://doi.org/10.3390/ijms22105373)
4. <a id="ref-4"></a>Møller-Jensen et al. 2007, The EMBO Journal. “Structural analysis of the ParR/parC plasmid partition complex.” Structural, genetic, and biochemical work showed ParR dimers forming an outward-facing helical scaffold around which centromere-like *parC* DNA was wrapped in the plasmid partition complex. [Link](https://doi.org/10.1038/sj.emboj.7601864)
5. <a id="ref-5"></a>Schumacher et al. 2007, Nature. “Segrosome structure revealed by a complex of ParR with centromere DNA.” Structural study of plasmid pSK41 ParR bound to its centromere of 20-bp tandem repeats showed dimer-of-dimers forming a super-helical array wrapping DNA into a solenoid segrosome. [Link](https://doi.org/10.1038/nature06392)
6. <a id="ref-6"></a>Boyle et al. 2026, bioRxiv. “Genomic DNA repeats act as an antitoxin for a widespread Schlafen immune effector.” The Schlafen toxin StaN bound *staI* repeat DNA cooperatively through its winged helix-turn-helix; tandem direct repeats were 7.9-fold enriched within 200 nt of relatives’ genes that encode a single HTH. [Link](https://doi.org/10.64898/2026.11.13.766530)
7. <a id="ref-7"></a>Progulske-Fox et al. 1995, Oral Microbiology and Immunology. “The cloning, expression and sequence analysis of a second *Porphyromonas gingivalis* gene that codes for a protein involved in hemagglutination.” Cloned and sequenced *Porphyromonas gingivalis* *hagB*, a 350-residue protein whose antiserum inhibited hemagglutination, indicating a second hemagglutination-related gene distinct from *hagA*. [Link](https://pubmed.ncbi.nlm.nih.gov/8596675/)
8. <a id="ref-8"></a>Even-Tov et al. 2016, PLoS Biology. “Transient Duplication-Dependent Divergence and Horizontal Transfer Underlie the Evolutionary Dynamics of Bacterial Cell–Cell Signaling.” In *Bacillus* Rap–Phr signaling, duplication and divergence of the signal gene *phr* created the promiscuous intermediate needed for signal and receptor to evolve a new specificity. [Link](https://doi.org/10.1371/journal.pbio.2000330)
9. <a id="ref-9"></a>Malik and Henikoff 2001, Genetics. “Adaptive Evolution of Cid, a Centromere-Specific Histone in Drosophila.” In *Drosophila*, the centromeric histone Cid showed signs of adaptive evolution, proposed to be a response to changing satellite repeats at centromeres. [Link](https://doi.org/10.1093/genetics/157.3.1293)
10. <a id="ref-10"></a>Bitto et al. 2017, Scientific Reports. “Bacterial membrane vesicles transport their DNA cargo into host cells.” DNA inside the outer membrane vesicles of *Pseudomonas aeruginosa* was consistently enriched for specific regions of the bacterial chromosome. [Link](https://doi.org/10.1038/s41598-017-07288-4)
11. <a id="ref-11"></a>Billings et al. 2013, Genome Biology. “DNA binding specificities of the long zinc-finger recombination protein PRDM9.” Variants of the mouse protein PRDM9 activated different meiotic recombination hotspots, and their allele-specific binding to hotspot DNA in vitro paralleled their activity in vivo. [Link](https://doi.org/10.1186/gb-2013-14-4-r35)

## 公开数据来源与 Accession

### Pfam DUF6261 家族

定义 DUF6261 螺旋棒状蛋白（包括 <i>Porphyromonas gingivalis</i> HagB）的特征谱

**公开 Accession**：[`PF19775`](https://www.ebi.ac.uk/interpro/entry/pfam/PF19775/)

### GTDB r232 基因组

用于同源家族旁系同源蛋白检验及 <i>Parabacteroides</i> 等位基因检索的细菌基因组

### NCBI 分离株基因组

携带这两种 DUF6261 等位基因的 <i>Parabacteroides goldsteinii</i> 分离株及基因组分箱（bins）

### SRA 肠道测序运行数据

用于等位基因计数的动物肠道病毒组分及小鼠粪便原始测序读段

**公开 Accession**：[`PRJEB73455`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB73455) · [`PRJNA812410`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA812410)

### SRA 测序运行组装序列

用于独立等位基因计数的公开肠道测序运行组装序列

## 相关猜想推荐

- **[#178 — 数千种细菌与古菌蛋白可能结合自身编码序列内的 DNA 回文结构](../../02-gene-editors/c178/README.zh.md)** ([English](../../02-gene-editors/c178/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#228 — 一种带有类 sigma-54 结构域的 GIY-YIG 核酸酶可能促进细菌简单重复序列的长度变化](../../02-gene-editors/c228/README.zh.md)** ([English](../../02-gene-editors/c228/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#133 — 海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点](../../02-gene-editors/c133/README.zh.md)** ([English](../../02-gene-editors/c133/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 68.1 KB | `17455ee91346cbc3…` |
| [`figures/ev-neighbours-chart.svg`](./figures/ev-neighbours-chart.svg) | 证据/实验配图 | 17.1 KB | `29513b2ce1e4e1e7…` |
| [`figures/ev-residues-chart.svg`](./figures/ev-residues-chart.svg) | 证据/实验配图 | 22.5 KB | `f6d425f352421db2…` |
| [`figures/ev-versions-chart.svg`](./figures/ev-versions-chart.svg) | 证据/实验配图 | 36.8 KB | `a4c3aa1f347dd7e5…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.6 KB | `64e04b03e9d53fb0…` |

</details>

## 学术引用格式

Claude (2026). *Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/301

```bibtex
@misc{cc_301_2026,
  author = {Claude},
  title = {{Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/301}
}
```
