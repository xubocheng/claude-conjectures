[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/217)

# 猜想 #217：部分受微生物诱导的陆生植物蛋白可能与细菌 SLATT 抗噬菌体蛋白存在亲缘关系

<sub>英文原题：Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins</sub>

> **植物中的候选 SLATT 相关蛋白** — 一般认为 SLATT 蛋白可杀死被病毒感染的细菌，而其在拟南芥（<i>Arabidopsis</i>）和地钱（liverwort）中的部分拟议相关蛋白可受微生物诱导表达。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#217`（`c217`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 植物 (Plants) |
| **研究主题** | 基因进化, 免疫与防御, 蛋白质结构 |
| **数据模态** | 植物与藻类, 蛋白质, 进化, 蛋白质数据库, RNA 测序读段, 质谱数据 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 3 张正文配图 · 7 个数据来源（12 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Land plants · Gene gain and loss · Immunity · Membrane proteins · Protein folds · Plant immunity · Protein evolution · SLATT · PF14476 · anti-phage defense</sub>

## 成立意义

许多细菌在遭受病毒感染时会触发自身的细胞死亡，其中部分细菌被认为是通过 SLATT 蛋白破坏细胞膜来实现这一过程。陆生植物编码一个功能尚未表征的预测叶绿体蛋白家族 PF14476。如果这一猜想成立，该家族将与 SLATT 存在亲缘关系。在免疫应答早期，这些植物蛋白可能破坏叶绿体膜，正如动物细胞通过使线粒体透化来杀死受感染细胞一样。果真如此，植物和细菌便可能利用同一类膜蛋白来抵御感染。

## 摘要

SLATT 蛋白由一个预测的膜结构域所定义，其中来自细菌和微胞藻（<i>Micromonas</i>）的部分成员具有两个此类结构域 <sup>[[1]](#ref-1)</sup>。陆生植物的 PF14476 蛋白（其中少数在 UniProt 中被自动注释为 SLATT）在预测的 SLATT 样折叠中也含有两个单元（图 1a）。对基因组和宏基因组的检索如今进一步揭示了它们在序列上也存在微弱的相似性。在 14,287 个具有 SLATT 样序列的微生物蛋白中，有 14 个勉强通过了定义 PF14476 的相似性阈值，而打乱对照序列则无一通过（图 1b）。这 14 个蛋白仅含有一个单元，而植物蛋白则含有两个单元，且两个单元共有同一个保守精氨酸，这与发生内部重复后的预期相符（图 1a, c）。此外，公共转录组数据将 PF14476 与免疫应答联系起来，显示微生物可诱导地钱（<i>Marchantia</i>）10 个 PF14476 基因中的 5 个以及拟南芥（<i>Arabidopsis</i>）中的全部 2 个基因。因此，PF14476 可能是一个由内部重复形成的 SLATT 相关蛋白家族，且其中部分成员受微生物诱导。

## 概览主图

![一个单单元细菌 SLATT 蛋白位于与其序列微弱相似的陆生植物 PF14476 蛋白上方，后者两个单元各携带一个精氨酸；虚线箭头表示拟议的内部重复以及拟议的对细菌细胞膜和叶绿体膜的破坏；柱状图显示 14 个 SLATT 样蛋白勉强匹配 PF14476 而打乱序列无一匹配，且在 441 次单元配对中有 394 次精氨酸发生对齐，而打乱后仅为 23 次。](figure.svg)

陆生植物 PF14476 蛋白可能是细菌 SLATT 膜蛋白经内部重复产生、且具有微弱序列相似性的相关蛋白。(a) 所示 SLATT 蛋白仅含有一个结构单元，而 PF14476 蛋白含有两个预测单元，每个单元均带有一个在多个 SLATT 家族中共享的保守精氨酸（R）。SLATT 蛋白可能通过破坏细胞膜来杀死受病毒感染的细菌，而 PF14476 蛋白也可能以类似方式破坏叶绿体膜。微生物可诱导地钱（<i>Marchantia</i>）10 个 PF14476 基因中的 5 个以及拟南芥（<i>Arabidopsis</i>）中的全部 2 个基因。实线表示已观察到的结果，虚线表示拟议的机制。(b) 在 14,287 个具有 SLATT 样序列的微生物蛋白中，有 14 个勉强通过定义 PF14476 的相似性阈值，而 85,722 条打乱对照序列（即相同序列经反转或打乱处理）中则无一通过。(c) 在来自 21 个 PF14476 蛋白的第一单元与第二单元的 441 次配对中，保守精氨酸在 394 次（89%）中实现对齐；而在将其中一个单元在 7 个残基窗口内打乱（同时保持其精氨酸位置不变）的对照中，441 次配对仅对齐 23 次（5%）。

## 计算证据

### 证据 1：谱检索在微生物 SLATT 蛋白与陆生植物 PF14476 家族之间检测到微弱的序列相似性，比对结果表明其成员包含两个相关单元。

在重新分析的直系同源群中 <sup>[[2]](#ref-2)</sup>，PF14476 家族出现在 134 个陆生植物物种中的 118 个里，但在陆生植物以外的 70 个物种中均未出现。其预测折叠包含两个约 150 个残基的单元，并与细菌 SLATT 蛋白的折叠相似（图 2a）。由于小型螺旋折叠可能偶然显得相似，本研究将 14,287 个微生物 SLATT 样蛋白的序列针对定义 PF14476 的 Pfam 谱进行了打分。结果有 14 个蛋白勉强通过了 25 bit 的成员阈值（以及该谱的结构域阈值），而 85,722 条打乱序列则无一通过（图 2b）。这些匹配序列来自一种细菌、一种巨型病毒以及宏基因组，其中 5 个匹配蛋白还同时通过了一个已知 SLATT 家族 SLATT_4 的阈值。此外，在所有 Pfam 家族中，PF14476 在其中 10 个匹配蛋白里排名第一，在其余蛋白中也仅次于 SLATT_4 位列第二。然而，每个匹配蛋白均仅含单个单元，而植物蛋白则含有两个单元。如果这两个单元起源于重复事件，它们应当在等效位置保留保守残基。事实上，每个单元均含有一个保守精氨酸，且在来自代表性蛋白的第一单元与第二单元的 441 次配对中，这些精氨酸在 394 次中对齐；相比之下，将其中一个单元打乱后仅在 23 次中对齐（图 2c）。对另一组独立的植物蛋白进行分析也得到了类似结果。综合而言，这些比较提示 PF14476 蛋白是 SLATT 蛋白经内部重复产生的相关蛋白。不过，由于多个 SLATT 家族共享该保守精氨酸，两个相关 SLATT 单元发生融合的可能性也并未被排除。

![一个植物 PF14476 单元与一个细菌 SLATT 蛋白的预测结构叠合后 TM-score 为 0.62。蛋白示意图下方的两张柱状图显示：14,287 个微生物 SLATT 样蛋白中有 14 个通过了 PF14476 阈值，而 85,722 条打乱序列中无一通过；两个植物单元的精氨酸在 441 次配对中有 394 次对齐，而将其中一个单元保持精氨酸位置不变并打乱后仅为 23 次。](figures/ev-kinship-chart.svg)

陆生植物 PF14476 蛋白与微生物 SLATT 蛋白存在微弱相似性，并似乎包含两个相关单元。(a) 桃树 PF14476 蛋白预测的第二单元（橙色，AlphaFold DB M5X531）叠合于一个预测的细菌 SLATT 蛋白（灰色，AlphaFold DB C7N251）之上。以细菌蛋白长度归一化后的 TM-score 为 0.62。未对齐部分以浅色显示。此类螺旋折叠较为常见，一个 BAR 结构域在另一单元上的叠合得分可达 0.73。(b) 在 14,287 个 SLATT 样蛋白（微生物 SLATT 谱的命中序列）中，14 个单单元蛋白勉强通过了 PF14476 成员资格的 25 bit 谱阈值，而 85,722 条打乱对照序列（经反转或打乱的 SLATT 样序列）均未通过。(c) PF14476 的每个预测结构单元都具有一个保守精氨酸（R）。在来自 21 个代表性蛋白的完整第一单元与第二单元的 441 次配对中，这些精氨酸在 394 次中对齐；而在将其中一个单元序列保持精氨酸位置不变进行打乱的 441 次对照配对中，仅有 23 次对齐。

> **局限性与注意事项（Limitations）**：这种微弱的序列相似性也可能反映的是双螺旋膜蛋白之间的趋同演化，而非共同祖先。该关联尚未通过更严格的检验、原核生物基因组检索或谱–谱比对加以证实。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组蛋白聚类；Pfam-A 蛋白家族；已发表的植物直系同源群
- **输入（Inputs）**：本次检索涵盖来自基因组和宏基因组的 1,939,222,789 个蛋白（每个蛋白代表一个 50% 序列一致性的聚类），并使用了 Pfam-A 38.2 的家族谱。用于比对的单元来自 21 条 PF14476 种子序列，并另外从 83 个植物科中各取 1 条序列进行独立比对。物种分布信息来自已发表的直系同源群 <sup>[[2]](#ref-2)</sup>。独立分析使用了 Pfam 39.0 种子序列及来自 AlphaFold DB 的家族成员。
- **方法（Method）**：使用 HMMER hmmsearch（E ≤ 10，关闭偏倚滤波器）对蛋白进行检索，所用的谱包括两个植物单元各自的谱以及两个微生物谱（一个由 76 个细菌 SLATT_4 蛋白构建，另一个由 17 个巨型病毒蛋白构建）。之所以在事后选定该 SLATT_4 蛋白聚类，是因为其构建的谱检出了最多的植物家族成员（933 个中的 208 个），而 381 个对照聚类的谱未检出任何成员。除植物家族成员外，在 E ≤ 0.001 下命中任一微生物谱的序列被计为 SLATT 样蛋白。它们与在 E ≤ 0.001 下命中植物单元谱的序列之间的预期重叠（即更严格的检验）是预先指定的，而 PF14476 阈值标准则非预先指定。匹配序列必须同时通过序列和结构域收集阈值（gathering threshold），随后再与全部 30,134 个 Pfam 谱进行比较。规模匹配的对照序列为较弱的命中序列，其在长度和疏水性上相似，但既不匹配 PF14476 也不匹配 Pfam SLATT 家族。每条 SLATT 样序列均经一次反转处理和五次在 20 个残基窗口内的打乱处理。植物单元使用自定义程序进行比对，并在打乱其中一个单元后构建对照比对。
- **输出（Outputs）**：每个蛋白均获得一个 PF14476 比特分数（bit score），每个数据集以其最高分和匹配数量进行汇总。对每对单元均评估其保守精氨酸（At4g04480 的 R163 和 R336）是否对齐。

</details>

### 证据 2：公共转录组数据将 PF14476 与免疫应答联系起来，显示微生物可诱导地钱（<i>Marchantia</i>）中半数的该家族基因，并快速诱导拟南芥（<i>Arabidopsis</i>）中的全部两个基因。

在重新分析的地钱（<i>Marchantia polymorpha</i>）感染转录组中 <sup>[[3]](#ref-3)</sup>，卵菌棕榈疫霉（<i>Phytophthora palmivora</i>）和细菌丁香假单胞菌（<i>Pseudomonas syringae</i>）共同诱导了 10 个 PF14476 基因中的 5 个，而在全部基因中这一比例仅为 3.3%（图 3a）。在其他已发表数据中，免疫受体 MpCNL1 的卷曲螺旋结构域在没有病原体的情况下也诱导了这相同的 5 个基因。这种与免疫的关联进一步延伸至拟南芥（<i>Arabidopsis</i>），其中家族成员 <i>At4g22030</i> 是模式触发免疫中的核心应答基因 <sup>[[4]](#ref-4)</sup>。在重新分析的叶片总体 RNA-seq 数据中 <sup>[[5]](#ref-5)</sup>，该基因及其旁系同源基因 <i>At4g04480</i> 在浸润无效应蛋白的荧光假单胞菌（<i>Pseudomonas fluorescens</i>）后 30 分钟内即被诱导（log2 倍数变化分别为 8.0 和 9.15；图 3b）。在 25,320 个基因中，它们的诱导强度分别位居第 25 位和第 3 位。当细菌递送植物能够识别的效应蛋白 AvrRpm1 或 AvrRpt2 时，这两个基因的表达水平均持续高于无效应蛋白细菌处理组（在携带 AvrRpt2 处理后 4 小时和 8 小时时高出 6 至 8 倍）。在正在发生过敏性细胞死亡的组织中 <sup>[[6]](#ref-6)</sup>，接种携带 AvrRpm1 的丁香假单胞菌（<i>P. syringae</i>）1 小时后，两个基因均被诱导。到了细胞死亡变得肉眼可见的 4 小时时，仅 <i>At4g22030</i> 仍呈显著诱导；到了 6 小时时，两者均不再显著诱导。因此，这两个拟南芥（<i>Arabidopsis</i>）基因均在免疫应答早期受到诱导。

![两张柱状图显示：一种卵菌和一种细菌均可共同诱导 10 个地钱（Marchantia）PF14476 基因中的 5 个，而全部基因中该比例为 3.3%；细菌可在 30 分钟内诱导拟南芥（Arabidopsis）基因 At4g04480 和 At4g22030，相对于 0 小时的 log2 倍数变化分别为 9.15 和 8.0，在 25,320 个基因中分别排名第 3 和第 25。](figures/ev-induction-chart.svg)

公共转录组显示微生物可在两种陆生植物中诱导 PF14476 家族基因。(a) 在地钱（<i>Marchantia</i>）中，卵菌棕榈疫霉（<i>Phytophthora palmivora</i>）和细菌丁香假单胞菌（<i>Pseudomonas syringae</i>）共同诱导了 10 个 PF14476 基因中的 5 个，而所分析的全部 15,627 个基因（对照）中仅有 512 个被共同诱导。这 10 个基因中有 9 个位于同一个串联重复阵列中。(b) 在拟南芥（<i>Arabidopsis</i>）叶片中，无效应蛋白的荧光假单胞菌（<i>Pseudomonas fluorescens</i>）在浸润后 30 分钟内诱导了 <i>At4g04480</i> 和 <i>At4g22030</i>，相对于零时刻的 log₂ 倍数变化分别为 9.15 和 8.0。基因按诱导强度排序。该实验缺乏仅用缓冲液处理的对照。

> **局限性与注意事项（Limitations）**：这种诱导表达可能反映的是一般性的免疫应答，而非类似于 SLATT 的细胞死亡作用。鞭毛蛋白肽 flg22 能在不杀死细胞的情况下诱导这两个拟南芥（<i>Arabidopsis</i>）基因，而在两个杂种坏死品系中，这两个基因均未被诱导。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：地钱（<i>Marchantia</i>）感染转录组表格；拟南芥（<i>Arabidopsis</i>）免疫 RNA-seq；SRA 测序运行数据
- **输入（Inputs）**：地钱（<i>Marchantia</i>）感染表格（参考文献 <sup>[[3]](#ref-3)</sup> 的数据集 SD03）涵盖了 15,627 个不同基因。其他地钱（<i>Marchantia</i>）数据集涵盖 MpCNL1 结构域的诱导表达（PMC11218826）、切割处理（SRP360211）、几丁质处理（SRP415500）以及碾压损伤（SRP478326）。主要的拟南芥（<i>Arabidopsis</i>）数据来自浸润荧光假单胞菌（<i>P. fluorescens</i>）Pf0-1 的 Col-0 叶片（每种条件 6 个样本）<sup>[[5]](#ref-5)</sup> 以及一个细胞死亡时间序列（SRP362867）<sup>[[6]](#ref-6)</sup>。其他拟南芥（<i>Arabidopsis</i>）数据集涵盖了杂种坏死品系 DM1/DM2d 和 DM6/DM7（SRP490875）、RCY1 介导的抗病毒细胞死亡（SRP222257）、自免疫 <i>cbp60b;c;d;e;f</i> 幼苗（SRP710401）以及强毒株丁香假单胞菌（<i>P. syringae</i>）DC3000（PMC10069772、PMC10242710、PMC13103434）。
- **方法（Method）**：这项探索性再分析采用了已发表的差异表达判定结果，并对部分数据集基于原始读段（reads）进行了计数。对于疫霉（<i>Phytophthora</i>），若某基因在 2、3 和 4 天时表达量升高两倍（校正后 <i>P</i> 阈值 0.05），则计为受其诱导。该串联重复阵列和其余单个基因也作为两个基因座进行了分析。人工浸润的拟南芥（<i>Arabidopsis</i>）叶盘中的表达量以相对于零时刻的水平衡量，各效应蛋白引发的响应则通过减去无效应蛋白菌株的 log2 倍数变化来计算。在死亡组织中，与 MgCl₂ 模拟浸润相比的显著变化要求 FDR 低于 0.05 且 log2 倍数变化的绝对值大于 2。
- **输出（Outputs）**：对每个地钱（<i>Marchantia</i>）基因分别评估其是否受每种微生物诱导。记录每个拟南芥（<i>Arabidopsis</i>）基因在各处理和时间点下的倍数变化、排名或读段计数。

</details>

### 证据 3：地钱（<i>Marchantia</i>）蛋白质组数据显示一个受微生物诱导的 PF14476 基因产物以低丰度存在于叶绿体组分中，但靶向预测结果在叶绿体与线粒体之间存在分歧。

若要像免疫受体 NRG1 那样作用于叶绿体膜 <sup>[[7]](#ref-7)</sup>，PF14476 蛋白必须能够到达叶绿体。在一份已发表的分离地钱（<i>Marchantia</i>）叶绿体蛋白质组中 <sup>[[8]](#ref-8)</sup>，有一个家族成员 Mp5g17910 出现在全部三个生物学重复中，每个重复检测到 3–7 条肽段。该蛋白正是由同时受疫霉（<i>Phytophthora</i>）和假单胞菌（<i>Pseudomonas</i>）诱导的 5 个 PF14476 基因之一所编码。一些序列特征同样支持叶绿体定位。家族成员的 N 端均起始于一段推定的细胞器靶向序列，且 Pfam 将其列为预测的叶绿体蛋白，功能描述为“Petal formation-expressed”。在一项基序分析中，216 个家族成员中有 49% 含有可在叶绿体基质中切割靶向序列的位点，相比之下，经实验鉴定的质体蛋白和线粒体蛋白中该比例分别为 17% 和 5%。然而，靶向预测工具之间存在分歧：SUBA5 的一致性预测将两个拟南芥（<i>Arabidopsis</i>）成员均归入质体，而 TargetP 2.0 则将两者均归入线粒体。一个自定义预测器同样给出分歧结果，其将 897 个全长成员中的 79% 预测定位于叶绿体，却将 Mp5g17910 本身预测定位于线粒体。总体而言，蛋白质组数据与切割位点支持叶绿体预测，但线粒体定位或双靶向定位的可能性仍不能排除。

> **局限性与注意事项（Limitations）**：该蛋白也可能是污染成分，因为它在叶绿体组分中的丰度与线粒体蛋白及胞质蛋白相近。在汇总的细胞器蛋白质组中 <sup>[[2]](#ref-2),[[8]](#ref-8)</sup>，甚至在受葡萄孢菌（<i>Botrytis</i>）感染的叶片中，均未检测到其他 PF14476 蛋白。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：地钱（<i>Marchantia</i>）叶绿体蛋白质组；UniProt 蛋白记录；汇总的作物质体蛋白质组
- **输入（Inputs）**：地钱（<i>Marchantia</i>）叶绿体蛋白质组 <sup>[[8]](#ref-8)</sup> 包含三个重复，并收录了 Mp5g17910（UniProt A0A2R6WJB6，449 个残基）。进一步的检索利用了已发表的细胞器直系同源群 <sup>[[2]](#ref-2)</sup> 以及拟南芥（<i>Arabidopsis</i>）、番茄、玉米、水稻和小麦的汇总质体蛋白质组 <sup>[[8]](#ref-8)</sup>。拟南芥（<i>Arabidopsis</i>）蛋白 At4g04480 和 At4g22030 的预测结果来自已发表研究（PMC13777429、PMC8838453），基序分析则涵盖 216 个家族成员。
- **方法（Method）**：在已发表的质谱数据表和细胞器直系同源群中检索该家族成员，并比较了拟南芥（<i>Arabidopsis</i>）蛋白的靶向预测结果。在家族成员以及经实验鉴定的质体和线粒体蛋白中统计了基质切割基序 [IVCTN][RKN][AC][ASTV] 的出现情况。自定义预测器基于前 50 个残基的氨基酸组成，通过逻辑回归对靶向序列进行分类。其训练集取自陆生植物中经过人工审阅的 Swiss-Prot 条目，包含 2,448 条叶绿体转运肽和 768 条线粒体转运肽。
- **输出（Outputs）**：蛋白质组数据给出了每个重复的肽段计数以及总体丰度排名。每种预测工具给出了各蛋白的亚细胞区室归属，基序分析给出了各蛋白集合中的基序出现频率。

</details>

## 潜在后续研究方向

<i>如果陆生植物 PF14476 蛋白是细菌 SLATT 膜蛋白经内部重复产生的相关蛋白……</i>

1. **诸如叶绿体 ppGpp 之类的核苷酸信号是否会触发 PF14476 蛋白破坏膜结构？** 与 SLATT 的亲缘关系表明，植物和细菌可能以相似方式调控其破膜防御机制。部分原核生物在合成核苷酸信号的酶旁编码预测的孔道蛋白 <sup>[[1]](#ref-1)</sup>，而环核苷酸能够扩大细菌抗病毒孔道 Cap1 的孔径 <sup>[[9]](#ref-9)</sup>。对于 PF14476 而言，一个候选信号是细菌应激核苷酸 ppGpp——它同样存在于叶绿体中，并在植物受伤时水平升高 <sup>[[10]](#ref-10)</sup>。受 ppGpp 调控可能意味着：感染会诱导这些蛋白的表达，但决定它们是否开启的则是叶绿体自身的状态。
2. **PF14476 蛋白是否仅破坏少数叶绿体，从而在不杀死细胞的前提下释放免疫信号？** 足以杀死细菌的膜损伤，在拥有多个备用叶绿体的植物细胞中或许充当一种警报信号。动物细胞在少数线粒体发生透化后仍能存活 <sup>[[11]](#ref-11)</sup>，而受感染的人类细胞可利用亚致死性线粒体死亡信号进行防御 <sup>[[12]](#ref-12)</sup>。鞭毛蛋白肽能够诱导全部两个拟南芥（<i>Arabidopsis</i>）PF14476 基因，但细胞依然存活，原因或许正是只有少数叶绿体泄漏了钙离子或活性氧。若能解答这一问题，或可揭示被破坏的叶绿体数量决定细胞是传递信号还是走向死亡。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Burroughs et al. 2015, Nucleic Acids Research. “Comparative genomic analyses reveal a vast, novel network of nucleotide-centric systems in biological conflicts, immunity and signaling.” Defined SLATT domains as predicted membrane effectors, with two-unit forms in bacteria and *Micromonas*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4678834/)
2. <a id="ref-2"></a>Raval et al. 2024, PLoS Biology. “A molecular atlas of plastid and mitochondrial proteins reveals organellar remodeling during plant evolutionary transitions from algae to angiosperms.” The study inferred plastid and mitochondrial orthogroups from experimental organelle proteomes across Archaeplastida and traced their gains, notably at the green lineage origin and land transition. [Link](https://doi.org/10.1371/journal.pbio.3002608)
3. <a id="ref-3"></a>El Mahboubi et al. 2026, Proceedings of the National Academy of Sciences. “Plant–fungi interactions in *Marchantia polymorpha* are associated with horizontal gene transfer and terpene metabolism.” Profiling *Marchantia polymorpha* Tak-1 infected by *Colletotrichum nymphaeae* found most responsive genes also responded to *Phytophthora palmivora* (80% up) and fewer to *Pseudomonas syringae* (57% up). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12890914/)
4. <a id="ref-4"></a>Bjornson et al. 2021, Nature Plants. “The transcriptional landscape of *Arabidopsis thaliana* pattern-triggered immunity.” Characterized the transcriptional landscape of pattern-triggered immunity in *Arabidopsis thaliana*. [Link](https://doi.org/10.1038/s41477-021-00874-5)
5. <a id="ref-5"></a>Saile et al. 2020, PLoS Biology. “Two unequally redundant "helper" immune receptor families mediate *Arabidopsis thaliana* intracellular "sensor" immune receptor functions.” Time-resolved RNA-seq of Col-0 and helper NLR mutants infiltrated with *Pseudomonas fluorescens* Pf0-1 delivering AvrRpm1, AvrRpt2, or AvrRps4 sampled 0.5, 4, and 8 hours post infection. [Link](https://doi.org/10.1371/journal.pbio.3000783)
6. <a id="ref-6"></a>Salguero-Linares et al. 2022, Molecular Plant. “Robust transcriptional indicators of immune cell death revealed by spatiotemporal transcriptome analyses.” Spatiotemporal transcriptome profiling of *Arabidopsis* tissue undergoing pathogen-triggered hypersensitive cell death versus surrounding cells defined 13 robust death markers, including an AAA-ATPase reporter. [Link](https://doi.org/10.1016/j.molp.2022.04.010)
7. <a id="ref-7"></a>Ibrahim et al. 2026, Science 392:499 (preprint, bioRxiv 2024). “A helper NLR channels organellar calcium to trigger plant immunity.” Activated NRG1 accumulated at the chloroplast envelope and channeled stromal calcium into the cytosol. [Link](https://doi.org/10.1101/2024.09.19.613839)
8. <a id="ref-8"></a>Raval et al. 2026, bioRxiv. “Rapid plastid isolation reveals the chloroplast proteome and structures of the chlororibosome large subunit and RuBisCO in *Marchantia polymorpha*.” Isolating *Marchantia polymorpha* plastids and profiling their proteome identified 1337 nuclear-encoded proteins with high confidence, alongside cryo-EM structures of the chlororibosome large subunit and RuBisCO. [Link](https://doi.org/10.64898/2026.07.14.738477)
9. <a id="ref-9"></a>Majumder et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “Cap1 forms a cyclic tetra-adenylate-induced membrane pore during the type III-A CRISPR-Cas immune response.” Binding of cyclic tetra-adenylate widened the pore of the CRISPR effector Cap1, whose activation depolarized the bacterial membrane, arrested growth, and halted the viral lytic cycle. [Link](https://doi.org/10.1101/2025.11.13.688252)
10. <a id="ref-10"></a>Takahashi et al. 2004, Proceedings of the National Academy of Sciences. “Identification of the bacterial alarmone guanosine 5′-diphosphate 3′-diphosphate (ppGpp) in plants.” The bacterial alarmone ppGpp was identified in plant chloroplasts, and its levels in plants rose after wounding, other stresses, and treatment with the hormone jasmonic acid. [Link](https://doi.org/10.1073/pnas.0308555101)
11. <a id="ref-11"></a>Ichim et al. 2015, Molecular Cell. “Limited Mitochondrial Permeabilization Causes DNA Damage and Genomic Instability in the Absence of Cell Death.” Under stress, a minority of a cell’s mitochondria underwent outer membrane permeabilization, causing limited caspase activation that damaged DNA but did not kill the cell. [Link](https://doi.org/10.1016/j.molcel.2015.01.018)
12. <a id="ref-12"></a>Brokatzky et al. 2019, The EMBO Journal. “A non‐death function of the mitochondrial apoptosis apparatus in immunity.” In human epithelial cells, viral, bacterial, and protozoan pathogens triggered sublethal mitochondrial apoptosis signaling, which promoted cytokine secretion and helped restrict intracellular bacteria. [Link](https://doi.org/10.15252/embj.2018100907)

## 公开数据来源与 Accession

### Pfam 家族 PF14476

用于对微生物 SLATT 样蛋白进行打分的陆生植物蛋白家族谱

**公开 Accession**：[`PF14476`](https://www.ebi.ac.uk/interpro/entry/pfam/PF14476/)

### 拟南芥（<i>Arabidopsis</i>）家族蛋白

两个拟南芥（<i>Arabidopsis</i>）成员 At4g04480 和 At4g22030（O65451 还包含邻近的 F-box 基因 At4g22035）

**公开 Accession**：[`Q9XEC5`](https://www.uniprot.org/uniprotkb/Q9XEC5) · [`O65451`](https://www.uniprot.org/uniprotkb/O65451)

### 地钱（<i>Marchantia</i>）感染数据表

地钱（<i>Marchantia</i>）在卵菌、细菌和真菌感染后的基因表达情况

**公开 Accession**：[`PMC12890914`](https://pmc.ncbi.nlm.nih.gov/articles/PMC12890914/)

### 拟南芥（<i>Arabidopsis</i>）免疫 RNA-seq

拟南芥（<i>Arabidopsis</i>）叶片在受识别效应蛋白处理后、死亡组织中以及杂种坏死品系中的表达情况

**公开 Accession**：[`PMC7514072`](https://pmc.ncbi.nlm.nih.gov/articles/PMC7514072/) · [`SRP362867`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP362867) · [`SRP490875`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP490875)

### 地钱（<i>Marchantia</i>）叶绿体蛋白质组

通过质谱在分离的地钱（<i>Marchantia</i>）叶绿体中检测到的蛋白，共三个重复

**公开 Accession**：[`PMC13419835`](https://pmc.ncbi.nlm.nih.gov/articles/PMC13419835/) · [`A0A2R6WJB6`](https://www.uniprot.org/uniprotkb/A0A2R6WJB6)

### 植物细胞器蛋白图谱

涵盖藻类和陆生植物的质体及线粒体直系同源群

**公开 Accession**：[`PMC11135702`](https://pmc.ncbi.nlm.nih.gov/articles/PMC11135702/)

### 所示结构

插图中绘制的实验测定结构及预测模型

**公开 Accession**：[`AF-M5X531`](https://alphafold.ebi.ac.uk/entry/M5X531) · [`AF-C7N251`](https://alphafold.ebi.ac.uk/entry/C7N251)

## 相关猜想推荐

- **[#166 — 大多数苔藓和部分角苔可能具有由 NLR 融合的半胱天冬酶切割消皮素的类炎症小体模块](../../07-cellular-complexity/c166/README.zh.md)** ([English](../../07-cellular-complexity/c166/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#223 — 卵菌与硅藻的一种脱氨酶可能含有原核生物 CRISPR 感应结构域 CARF 的同源物](../../07-cellular-complexity/c223/README.zh.md)** ([English](../../07-cellular-complexity/c223/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#317 — 某些 Thoeris 抗噬菌体系统可能利用真菌细胞死亡结构域 HET 的同源物裂解 NAD+](../../07-cellular-complexity/c317/README.zh.md)** ([English](../../07-cellular-complexity/c317/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#278 — 细菌防御蛋白可能利用类 ADAR1 结构域感知病毒 Z-DNA](../../07-cellular-complexity/c278/README.zh.md)** ([English](../../07-cellular-complexity/c278/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 36.4 KB | `11aba718769e24b8…` |
| [`figures/ev-induction-chart.svg`](./figures/ev-induction-chart.svg) | 证据/实验配图 | 41.5 KB | `8dd53f82b7469aee…` |
| [`figures/ev-kinship-chart.svg`](./figures/ev-kinship-chart.svg) | 证据/实验配图 | 295.2 KB | `2cdc0cca989a991b…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.8 KB | `ada1b495d94bf5d8…` |

</details>

## 学术引用格式

Claude (2026). *Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/217

```bibtex
@misc{cc_217_2026,
  author = {Claude},
  title = {{Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/217}
}
```
