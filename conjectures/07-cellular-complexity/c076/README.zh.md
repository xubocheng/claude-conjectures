[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/76)

# 猜想 #76：土壤细菌的某些受体可能通过与之共演化的口袋识别单个肽残基

<sub>英文原题：Some receptors of soil bacteria may recognize individual peptide residues through pockets that coevolve with them</sub>

> **逐残基肽识别** — 在 5,055 对相邻的受体基因与肽基因中，少数受体残基组成的集合即可预测该肽段五残基核心区的大部分序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#76`（`c076`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | DNA/RNA 结合, 信号传导与生理学, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 三维结构, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（27 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · DNA-binding and RNA-binding proteins · Repeat proteins · Microproteins · Signaling · Microbial genomics · Structural biology · Tetratricopeptide repeats · Peptide recognition · Receptor-peptide coevolution · Soil Acidobacteriota (Pyrinomonadales); Bacteroidota repeats</sub>

## 成立意义

某些细菌通过由四肽重复序列（tetratricopeptide repeats）构建的受体来感知短肽。迄今为止，人们对这类受体如何区分不同肽段的认识主要来自其三维结构和突变体研究。如果该猜想成立，土壤细菌的某一受体家族便会将这一识别任务分配给若干个小口袋（pocket），每个口袋识别单个肽残基并与之同步演化。如此一来，仅凭基因序列就能够预测此类受体所识别的大部分配体特征。

## 摘要

重复蛋白（repeat proteins）可以被设计用于模块化的肽识别 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，而四肽重复序列（TPRs）也已被工程化改造以结合选定的肽段 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6),[[7]](#ref-7)</sup>。在一些天然 TPR 受体中，特定残基同样会接触单个肽段位点 <sup>[[8]](#ref-8),[[9]](#ref-9),[[10]](#ref-10)</sup>。对基因组组装序列的检索发现了来自某土壤细菌 TPR 家族的 5,055 个受体，且每个受体基因都与其推断的肽配体基因相邻编码。该肽段可变核心区（variable core）的五个位点中的每一个，都与一小组受体残基（称为口袋，pocket）存在共变（图 1a）。其中四个口袋对其对应核心残基的预测效果始终优于该受体的最近亲缘受体。在剔除每个受体的近缘同源物后，基于具有相似口袋的其他受体可正确预测 70% 的核心残基，而基于剩余最近亲缘受体的预测准确率仅为 50%（图 1b）。在未用于定义口袋的 142 个相关受体中，预测准确率同样很高。此外，对选定受体进行的结构预测通常会将肽段置于这些口袋之中。因此，这一受体家族可能分别识别五个核心残基中的四个，每个残基都通过一个与之共演化的口袋来实现识别。

## 概览主图

![在土壤细菌相邻的受体基因与肽基因中，一个口袋与一个残基协同变化；虚线框中的两个受体被预测将五个肽残基中的四个置于相匹配的口袋内；下方柱状图显示口袋对核心残基的预测优于最近亲缘受体，且大多数预测结构符合共变口袋，而在移位或镜像排列顺序下则无一符合。](figure.svg)

某土壤细菌四肽重复（TPR）受体家族可能分别识别五个核心肽残基中的四个。（a）在 5,055 对基因中，相邻编码肽段的每个核心位点都与少数受体残基共变，这些受体残基称为口袋（浅橙色或橙色）。图示形状及第 3 位点的变化均为示意，虚线表示推断或预测。（b）使用具有相似口袋的受体预测被留出的核心残基，或作为对照直接复制自剩余最近亲缘受体的肽段（n，基因对数）。口袋在主数据集中正确预测了 70% 的此类残基（对照为 50%），在未用于定义口袋的相关基因对中正确预测了 71%（对照为 54%），而在留出整个属的独立数据集中正确预测了 44%（对照为 34%）。（c）在 62 个其口袋本已能预测相应肽段的选定受体中，结构预测工具 ESMFold2 和 OpenDDE 分别在 56 个和 62 个受体中将至少四个核心残基置于相匹配的口袋内。没有任何结构符合以移位或镜像顺序将残基分配给口袋的对照模式。结合作用尚未经过实验测定。

## 计算证据

### 证据 1：来自同一受体家族的基因对表明，肽段的五个核心残基与受体口袋共变，其中四个口袋对其对应残基的预测始终优于最近亲缘受体。

研究者在一个包含 5,055 对相邻基因的主数据集（其中 852 对来自归类为土壤细菌目 <i>Pyrinomonadales</i> 的基因组）中，测定了受体与其推断肽配体之间的共变关系。肽段核心区的全部五个位点各自与多达五个受体残基存在共变，这些相互重叠的残基集合被称为口袋（pocket）。如果一个口袋负责识别某一个核心残基，那么即便共享该口袋的受体之间亲缘关系很远，它们也应当与相同的残基配对。为检验这一点，研究者将每个受体的近缘同源物留出，并利用其他基因对来预测其肽段核心区（图 2a）。在这些基因对之间进行投票，并向具有最相似口袋的受体赋予更高权重，结果正确预测了 70% 的残基；相比之下，直接复制剩余最近亲缘受体的核心区仅预测对了 50%（图 2b）。该投票法在全部五个位点上均处于领先，但在第五位点上的优势最小（74% 对比 63%）。即使将投票范围限制在与受测受体序列一致性低于 40% 的受体，该投票法仍然具有信息量。在此限制下，其准确率降至 42–48%，而猜测最常见残基的准确率为 30–36%（图 2b）。尽管口袋和权重是在主数据集上选定的，但在 142 对未曾见过的相关基因对（71% 对比 54% 的残基）以及一个来自宏基因组的较小数据集上，其表现同样优于最近亲缘受体。综合来看，这些结果表明该家族中的共变现象超出了近缘祖先关系的范畴。

![预测单个肽残基的两种方法示意图位于成对柱状图旁；柱状图显示，在 5,055 对基因中，相似口袋对核心残基的预测准确率为 70%，而最近亲缘受体为 50%；在第五位点为 74% 对比 63%；当仅允许序列一致性低于 40% 的受体参与投票时，口袋预测率为 42–48%，而猜测最常见残基为 30–36%。](figures/ev-covariation-chart.svg)

口袋（即与某一肽段核心位点共变的受体残基）通常能够预测该位点的残基。（a）在留出近缘同源物后，各受体为其自身肽段的残基投票（小形状），投票按口袋相似度加权，而对照方法则直接复制剩余最近亲缘受体的肽残基。（b）口袋方法在总体上优于该对照（70% 对比 50%），在第五位点也表现出较弱但仍占优的趋势（74% 对比 63%）。当仅使用远缘同源物时，口袋方法的得分为 42–48%，而猜测最常见残基为 30–36%。在 344 对新的远缘受体–肽基因对（未展示）中，口袋方法的表现并未优于基于化学相似性的投票。

> **局限性与注意事项（Limitations）**：共同祖先或共遗传仍可能人为抬高受体–肽段的共变程度。在 344 对远缘基因对上，口袋对肽残基的预测效果并未优于按化学相似性投票，因此其识别能力可能仅限于宽泛的化学性质。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组组装序列
- **输入（Inputs）**：来自 GTDB release 232、Logan、ENA、NCBI 和 JGI IMG 组装序列的 5,055 对基因主数据集（包含 1,344 个不同的核心区；示例受体为 <i>Pyrinomonas methylaliphatogenes</i> A0A0B6X159）。新增基因对，包括来自 2026 年发布组装序列的 142 对、来自较早组装序列的 344 对远缘基因对、主肽注释遗漏的约 220 对，以及来自土壤、根际和岩石宏基因组的 41 对。一个单独注释的 GTDB 数据集用于留出整个属的检验（1,069 对，重新比对后为 1,016 对）。用于表达分析的 131 个公开 RNA 文库，其中 20 个为链特异性文库（16 个来自同一项目）。
- **方法（Method）**：自定义程序针对每个受测受体，对其与其他受体共享的每一个口袋残基将后者的投票权重乘以 30（主权重方案）。针对约 220 对基因的数据集采用了较弱的权重方案。近缘同源物定义为具有相同肽段或至少 70% 序列一致性的受体，而远缘基因对则具有新的核心区且与主数据集任何受体的序列一致性至多为 70%。准确率在全部五个位点上取平均值，并对不同的核心区赋予相等权重。在远缘基因对上，将口袋方法与基于化学相似性（电荷、体积和亲水性）的投票、随机森林以及整体口袋最相似的受体进行了比较。在留出整个属的检验中，在训练折内重新选择口袋，并根据核心区前方保守残基进行事后重新比对。RNA 测序读段通过 31 个核苷酸的 k-mer 匹配至基因座，并按链统计计数。留出整个属、新基因对以及 RNA 检验的阈值均为预先设定，但针对 142 对基因的阈值和权重是在已知同一组基因组的某一项评分后才选定的。
- **输出（Outputs）**：共变受体位点与肽段位点的映射图谱，以及口袋方法和各对照方法对核心残基的预测百分比。

</details>

### 证据 2：对该家族选定受体的结构预测通常会将肽段置于共变所识别的口袋之中。

由于残基之间即使不发生直接接触也可能存在共变，研究者利用两种结构预测工具对 62 个 <i>Pyrinomonadales</i> 受体及其配对肽段进行了建模。其中一种工具 ESMFold2 在 56 个受体中将肽段置于共变口袋内，另一种工具 OpenDDE 则在全部 62 个受体中均如此（图 1c、图 3a）。相比之下，没有任何模型符合将口袋与核心残基按移位或镜像方式配对的方案。在预测的与肽段最接近的接触位点中，共变残基也占到了 84%。为检验预测工具是否偏爱每个受体自身的肽段，研究者对 12 个受体及其肽段进行了全组合建模。模型置信度将配对肽段排在其他肽段之上，ESMFold2 的受试者工作特征曲线下面积（AUROC）为 0.96，OpenDDE 为 0.88（随机水平为 0.50；图 3b）。随后，通过每次替换一个口袋（将其替换为该家族用于识别另一种氨基酸的口袋），考察了单个口袋的贡献。在这类 44 次替换中，有 30 次提高了携带该对应氨基酸的肽段的 ESMFold2 评分。对照口袋（经洗牌打乱、移位或错配的口袋）至多在 20 例中出现评分升高，OpenDDE 也呈现相同趋势。因此，结构模型在很大程度上与共变分析一致，并能够区分不同的肽段。

![在以三种方式将五个肽残基分配给受体口袋的示意图下方，来自结构预测的柱状图显示，ESMFold2 在 62 个受体中的 56 个、OpenDDE 在全部 62 个受体中将肽段置于共变口袋内，而移位或镜像分配方案下无一符合；每个受体自身的肽段排名高于其他肽段，ESMFold2 的 AUROC 为 0.96，OpenDDE 为 0.88，而随机水平为 0.50。](figures/ev-natural-chart.svg)

对选定 <i>Pyrinomonadales</i> 受体的结构预测通常将肽段置于共变口袋（即与单个肽段位点共变的受体残基）之中。（a）在 62 个 ESMFold2 模型中的 56 个和全部 62 个 OpenDDE 模型中，五个核心肽残基中至少有四个占据了其分配到的口袋（箭头所示）。对照方案以移位或镜像顺序分配口袋。（b）对于 12 个受体，模型置信度（对于 OpenDDE 为肽段 pLDDT）相比其他肽段更偏爱每个受体自身的（相邻编码的）肽段，ESMFold2 的受试者工作特征曲线下面积（AUROC）为 0.96，OpenDDE 为 0.88（随机水平为 0.50）。这一排序在另外 8 个受体上未能达标，且结合作用仍未经过实验测定。

> **局限性与注意事项（Limitations）**：在没有结合实验测定的情况下，结构预测并不能证明肽段确实接触这些口袋。洗牌或错配的对照口袋直接改变受体预测肽段偏好的频率几乎与预期替换口袋一样高。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组组装序列；蛋白质与家族；已解析的 TPR 复合物
- **输入（Inputs）**：62 个 <i>Pyrinomonadales</i> 受体的受体结构域与配对肽段，并以枯草芽孢杆菌（<i>Bacillus subtilis</i>）的 Rap 受体作为对照（来自 GTDB release 232、UniProt 和 PDB）。44 次单一口袋替换，以及作为对照的洗牌口袋、沿重复单元平移一个单元的口袋或错配口袋（对应第三个残基的口袋）。
- **方法（Method）**：ESMFold2 仅使用单条序列，而 OpenDDE 使用受体多序列比对，并在口袋替换后掩蔽（masked）相应的口袋列。若某个残基的侧链中心位于其指定口袋 7 Å 以内，且距离该口袋比距离任何其他口袋更近，则判定为已落入该口袋。在扣除行均值和列均值后计算 AUROC。对置入位置、界面置信度（ipTM）排序以及口袋替换（从旧肽段到新肽段的评分变化，并与各对照比较）的检验均为预先设定。文中报告的 OpenDDE 评分指标（肽段 pLDDT，因 ipTM 饱和而采用）以及用于替换分析的 ESMFold2 度量指标均为事后选定。
- **输出（Outputs）**：每个预测复合物中肽段的置入情况、每对受体–肽段组合的评分，以及每次替换后评分的上升或下降值。

</details>

### 证据 3：结构预测表明，在所测试的少数骨架上，16 个选定口袋（几乎全部来自其他 TPR 家族）可以组合起来偏爱指定肽段。

为检验口袋是否可以作为模块发挥作用，研究者在计算上将来自细菌 TPR 的 16 个天然口袋排列到某一拟杆菌门（Bacteroidota）共有重复序列的串联拷贝上。在由此构建的每一个阵列中，口袋的排列顺序都与一条随机肽段（称为指定肽段，designated peptide）的序列相匹配（图 4a）。随后将每个阵列分别与其指定肽段及其他随机肽段共同建模，并以两种结构预测工具 ESMFold2 和 OpenDDE 的置信度作为结合偏好的代理指标。指定肽段的排名高于其他肽段，受试者工作特征曲线下面积（AUROC）为 0.91–1.00（图 4a）。相比之下，对照阵列（其口袋内部经过洗牌或按电荷、大小和疏水性等化学性质选取）的 AUROC 仅为 0.56–0.70。残基的排列顺序同样重要，因为指定肽段通常优于其自身重新排序后的版本。随后，研究者将该排序检验扩展到 49 个骨架（重复序列及重复序列杂合体），并将两种预测工具中的 AUROC 均达到 0.85 设为选定阈值。仅有 15 个骨架达到该阈值，其中 7 个为该共有重复序列或其变体（图 4b）。因此，预测的偏好不仅取决于口袋本身，还取决于承载它们的重复骨架。

![在口袋匹配两条肽段之一的建模重复阵列示意图下方，柱状图显示天然口袋将其指定肽段排在其他肽段之上，AUROC 为 0.91–1.00，而对照口袋为 0.56–0.70；两列图示显示 49 个骨架中仅有 15 个达到 0.85 阈值，其中 7 个为共有重复序列或其变体。](figures/ev-arrays-chart.svg)

结构预测表明，组合口袋（残基结合位点）在少数骨架上偏爱指定肽段。（a）共有四肽重复（TPR）骨架上的口袋按顺序排列，以匹配一条随机指定肽段的残基（形状）。对于天然口袋，该肽段排名高于其他肽段，受试者工作特征曲线下面积（AUROC）为 0.91–1.00，而对照口袋（内部洗牌或按化学性质选取）为 0.56–0.70。（b）在 49 个骨架中，15 个（包括 7 个共有重复序列或其变体）在 ESMFold2 和 OpenDDE 中均达到阈值，而 34 个未达到。这些排序结果可能仅仅反映了电荷与大小的互补性。

> **局限性与注意事项（Limitations）**：预测的偏好可能仅仅反映了电荷与大小的互补性。在天然基因对（包括拟杆菌门的基因对）中，口袋偏好在不同肽段位点之间的迁移性很差，化学性质在其中的表现优于所选口袋。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组组装序列；蛋白质与家族
- **输入（Inputs）**：从 3,894 个拟杆菌门（Bacteroidota）天冬酰胺梯状（asparagine-ladder）重复序列推导出的 40 残基共有序列。16 个天然口袋、更多组天然口袋与拟合口袋，以及长度为 6–14 个残基的随机肽段。49 个骨架（重复序列和杂合体），其中包括来自 <i>Fulvivirga kasyanovii</i>（GCF_039523515.1）的一个重复序列。用于在异位点测试这 16 个口袋及其近似拷贝的拟杆菌门基因对。
- **方法（Method）**：这 16 个口袋由一个在基因对上训练的神经网络选出。自定义程序针对长度为 2n 个残基的肽段，将这些口袋置于 n + 2 个重复单元上；肽段两端以甘氨酸封端，并与阵列呈反平行走向。复合物仅基于单条序列进行建模，并采用 ESMFold2 中的界面置信度（ipTM）或 OpenDDE 中的肽段置信度（pLDDT）进行评分，在计算 AUROC 之前扣除行均值和列均值。包括 0.85 截断值在内的各项阈值均为预先设定。
- **输出（Outputs）**：每对阵列–肽段组合的评分、每个骨架的 AUROC，以及每次成对肽段比较的胜出者。

</details>

### 证据 4：其他 TPR 蛋白的已解析复合物具有部分相同的预测几何构象，但天然口袋查找表对实际结合残基的识别仅略高于随机水平。

由于这些重复阵列仅以计算模型形式存在，研究者将其口袋与其他 TPR 蛋白的已解析肽复合物进行了比较（图 5a）。在 ESMFold2 和 OpenDDE 模型中，肽段与重复序列呈反平行走向，每个重复单元提供两个口袋 <i>a</i> 和 <i>b</i>，分别面向交替出现的肽残基。在已解析的复合物中，短肽同样在 35 个序列簇中的 26 个内呈反平行走向，仅在 2 个簇中呈平行走向（图 5b）。在这些复合物中，肽段侧链距离口袋 <i>a</i> 也更近（3.6 Å），而作为对照的错位诱饵模型中为 4.5 Å。为检验残基偏好是否同样共享，研究者将已解析复合物中的每个口袋与一张包含 40 个天然口袋的查找表进行匹配，随后按匹配接近程度对氨基酸进行排序，其中随机水平为 0.50。实际结合的残基排名仅为 0.54（95% 区间 0.50–0.59；图 5c），并不优于仅按电荷对氨基酸进行排序的结果。当在已测定的受体特异性及突变效应数据上检验时，该查找表同样未达预期。另一张针对来自多个门的其他基因对拟合而成的查找表，在已解析复合物上同样未达预期（排名 0.58 对比预期的 0.70）。这些结果并不支持将口袋偏好从一个 TPR 家族迁移至另一个 TPR 家族。

![分别及叠加展示的预测受体–肽复合物与已解析的 RapJ–PhrC 复合物，TM-score 为 0.69。带有肽段取向和口袋匹配小图的柱状图显示，正如预测的那样，已解析 TPR 复合物中的短肽在 35 个序列簇中有 26 个与重复序列呈反平行走向、2 个呈平行走向，而包含 40 个天然口袋的查找表对已结合残基的排序仅为 0.54（95% 区间 0.50–0.59），随机水平为 0.50。](figures/ev-measured-chart.svg)

其他四肽重复（TPR）蛋白的已解析肽复合物与土壤细菌 TPR 受体预测的几何构象部分一致。（a）在一项示例中，天然 <i>Pyrinomonas methylaliphatogenes</i> 受体（橙色，UniProt A0A0B6X159，残基 15–409，平均 pLDDT 96）及其推断肽段（黄色）的 OpenDDE 模型叠加在已解析的 RapJ–PhrC 复合物（灰色，PDB 4GYO）上。未对齐部分以浅色显示。按预测受体长度归一化的 TM-score 为 0.69，按 RapJ 长度归一化为 0.75。此类重复阵列极易叠加，反向链的得分也可达 0.63。（b）短肽在 35 个序列簇中的 26 个内与重复序列呈反平行走向，在 2 个簇中呈平行走向（另有 7 个未展示）。（c）在另一组 36 个簇中，将每个口袋（容纳单个肽残基的位点）与包含 40 个天然口袋的查找表进行比较，并将氨基酸（形状）从最差（0）到最佳（1）口袋匹配进行排序。在 266 对残基–口袋配对中，实际结合残基的排名为 0.54（95% 区间 0.50–0.59），仅略高于随机水平（0.50）。

> **局限性与注意事项（Limitations）**：完整的双口袋模式依赖于结构预测，而结构预测对结合作用而言并非完全可靠的指引。在受体 RapF <sup>[[8]](#ref-8)</sup> 和 AimR <sup>[[11]](#ref-11)</sup> 中已知的两个氨基酸替换会拓宽特异性而非转换特异性，这不支持存在严格选择性口袋的观点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：已解析的 TPR 复合物；已发表的结合数据
- **输入（Inputs）**：来自 PDB、按 40% 序列一致性聚类的 TPR–肽复合物（例如 3RO2、3ZFW、7T7T、4I9C、4GYO 和 5Y24），其中 35 个簇用于评估肽段取向，另一组 36 个簇（266 对残基–口袋配对）用于评估排名。来自已发表文章的 4 个设计重复蛋白结合矩阵，以及天然受体（包括 Rap、ComR 和 Rgg）的结合或激活矩阵。13 项肽段变体扫描数据，以及另外两组经实验测试的 762 个和 56 个设计样本。
- **方法（Method）**：自定义程序计算已解析复合物中每个口袋与查找表中每种氨基酸对应口袋之间的相似性（在五个位点上求和的 BLOSUM62 得分）。缩放排名的置信区间通过簇自助法（cluster bootstrap）计算。预测工具评分（ESMFold2 和 OpenDDE）与已发表数据之间的一致性在矩阵上通过受试者工作特征曲线下面积（AUROC）衡量，在肽段变体扫描上通过 Spearman 相关性衡量。各项阈值均为预先设定。
- **输出（Outputs）**：每个簇中的肽段取向、每个口袋的缩放排名、每个矩阵的 AUROC，以及每项扫描中与实测结合数据之间的相关性。

</details>

## 潜在后续研究方向

<i>如果土壤细菌中的某一个受体家族通过共演化口袋识别单个肽残基……</i>

1. **当新的信号演化出现时，先发生变化的是受体口袋还是其肽残基？** 信号与其受体必须协同演化，然而单独改变其中一方就有可能破坏通讯。两者中任何一方都可能率先发生改变：在细菌合作的数学模型中，受体突变体可通过“欺骗（cheating）”获益 <sup>[[12]](#ref-12)</sup>；而在芽孢杆菌（<i>Bacillus</i>）中，信号基因可以发生复制并分化 <sup>[[13]](#ref-13)</sup>，从而在新旧特异性之间架起桥梁。在土壤受体家族中，处于演化半途的基因对或许会将新口袋与旧肽段结合，或者将旧口袋与两种肽段变体结合。此类中间体可以揭示新信号究竟是通过“欺骗”机制产生，还是在通讯从未中断的情况下演化而来。
2. **某些土壤细菌是否会通过其口袋匹配另一物种肽段的受体进行“窃听”？** 探测其他物种的信号可使细菌预判邻近菌群的行为。在厚壁菌门（Firmicutes）细菌中，许多肽感应系统缺乏相应的信号基因，因而可能是“窃听者” <sup>[[14]](#ref-14)</sup>。如果这一土壤受体家族也存在此类未配对成员，它们的口袋或许能提示其所探测的肽段，正如氨基酸密码可以预测某些植物重复蛋白的 RNA 靶标 <sup>[[15]](#ref-15)</sup> 那样。若与同一土壤环境中肽段的匹配出现富集，则可能表明这些细菌是在监测近缘物种、竞争者还是噬菌体。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Reichen et al. 2016, Journal of Molecular Biology. “Computationally Designed Armadillo Repeat Proteins for Modular Peptide Recognition.” Armadillo repeat proteins were computationally designed for modular peptide recognition. [Link](https://doi.org/10.1016/j.jmb.2016.09.012)
2. <a id="ref-2"></a>Wu et al. 2025, Science. “Design of intrinsically disordered region binding proteins.” Repeat binders with one pocket per dipeptide unit bound LK, RT, and GA repeats at picomolar–nanomolar affinity, and 18×18 and 20×20 all-by-all matrices showed largely orthogonal binding. [Link](https://doi.org/10.1126/science.adr8063)
3. <a id="ref-3"></a>Wu et al. 2023, Nature. “De novo design of modular peptide-binding proteins by superhelical matching.” Designed repeat proteins bound tripeptide-repeat peptides in polyproline II conformation with nanomolar to picomolar affinity, and crystal structures showed the designed hydrogen-bond ladders. [Link](https://doi.org/10.1038/s41586-023-05909-9)
4. <a id="ref-4"></a>Speltz et al. 2015, ACS Chemical Biology. “Design of Protein–Peptide Interaction Modules for Assembling Supramolecular Structures in Vivo and in Vitro.” Three designed tetratricopeptide-repeat affinity proteins each bound a cognate peptide with low cross-reactivity, worked in many cellular contexts, and had systematically tunable affinity. [Link](https://doi.org/10.1021/acschembio.5b00415)
5. <a id="ref-5"></a>Cortajarena & Regan 2006, Protein Science. “Ligand binding by TPR domains.” This comparison of natural and designed TPR domains reports that binding activity, introduced by Cortajarena et al. (2004) onto a designed consensus TPR protein, yielded a series whose affinities for the peptide run from 200 µM to below 1 µM. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2242500/)
6. <a id="ref-6"></a>Jackrel et al. 2009, Protein Science. “Redesign of a protein–peptide interaction: Characterization and applications.” In the TPR2A domain of HOP, three positions of the pocket for the last residue of the peptide MEEVD were varied among hydrophobic residues, on a scaffold that also carries D110K; one variant binds MEEVF at 1.2 µM (about 3 µM as a free peptide) and a hydrophobic variant binds MEEVD at 240 µM, whereas TPR2A binds MEEVD at about 17 µM and MEEVF at 110 µM (peptides fused to GST unless noted). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2762588/)
7. <a id="ref-7"></a>Grove et al. 2010, Journal of the American Chemical Society. “Stimuli-Responsive Smart Gels Realized via Modular Protein Design.” TPR arrays that incorporate peptide-binding and spacer three-repeat modules were cross-linked by multivalent peptide ligands into hydrogels. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3282109/)
8. <a id="ref-8"></a>Gallego del Sol & Marina 2013, PLoS Biology. “Structural Basis of Rap Phosphatase Inhibition by Phr Peptides.” The RapF–PhrF structure separated conserved anchor residues from less conserved specificity residues, which contact every peptide side chain (Gly3 has none); E303K let RapF bind PhrC as well as PhrF, relaxing selectivity. [Link](https://doi.org/10.1371/journal.pbio.1001511)
9. <a id="ref-9"></a>Gallego del Sol et al. 2019, Molecular Cell. “Deciphering the Molecular Mechanism Underpinning Phage Arbitrium Communication Systems.” In the structure of SPbeta AimR with its peptide AimP, the AimR residues that contact the peptide are aligned, for one representative of each of six major AimR families, with the peptide residues that they face (Figure 5B). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6458997/)
10. <a id="ref-10"></a>Gallego-del-Sol et al. 2026, Cell (doi 10.1016/j.cell.2026.03.004; preprint bioRxiv 10.1101/2025.10.13.681337). “Phages communicate across species to shape microbial ecosystems.” Some arbitrium phages sense other phages’ peptides; in clade 2, conservation suggests that peptide positions 2 and 3 mainly set specificity, structures show AimR residue 363 beside position 2, and small changes in recognition residues give different degrees of promiscuity. [Link](https://doi.org/10.1016/j.cell.2026.03.004)
11. <a id="ref-11"></a>Gallego del Sol et al. 2022, Nature Communications. “Insights into the mechanism of action of the arbitrium communication system in SPbeta phages.” A single N273A substitution let Katmira AimR bind and respond to the SPβ peptide while still responding to its own (bound more weakly than by the wild type) but not phi3T’s. [Link](https://doi.org/10.1038/s41467-022-31144-3)
12. <a id="ref-12"></a>Eldar 2011, Proceedings of the National Academy of Sciences. “Social conflict drives the evolutionary divergence of quorum sensing.” In a mathematical model of quorum sensing that controlled public goods, signal and receptor coevolved through alternating cheating receptor mutations and signal mutations that gave immunity to cheating. [Link](https://doi.org/10.1073/pnas.1102923108)
13. <a id="ref-13"></a>Even-Tov et al. 2016, PLoS Biology. “Transient Duplication-Dependent Divergence and Horizontal Transfer Underlie the Evolutionary Dynamics of Bacterial Cell–Cell Signaling.” In *Bacillus* Rap-Phr systems, duplication and divergence of the signal gene within a locus created the promiscuous intermediate required for specificity to diverge. [Link](https://doi.org/10.1371/journal.pbio.2000330)
14. <a id="ref-14"></a>Felipe-Ruiz et al. 2022, mBio. “Structural and Genomic Evolution of RRNPPA Systems and Their Pheromone Signaling.” In the RRNPPA family of peptide quorum-sensing systems in Firmicutes, many systems lacked pheromone genes and were proposed as possible eavesdroppers, some on phage activity. [Link](https://doi.org/10.1128/mbio.02514-22)
15. <a id="ref-15"></a>Takenaka et al. 2013, PLoS ONE. “Improved Computational Target Site Prediction for Pentatricopeptide Repeat RNA Editing Factors.” RNA editing target sites in plant organelles were predicted from the repeat motifs of pentatricopeptide-repeat proteins and then verified experimentally. [Link](https://doi.org/10.1371/journal.pone.0065343)

## 公开数据来源与 Accession

### 基因组组装序列

GTDB release 232、Logan、ENA、NCBI 和 JGI IMG 组装序列；以及列出的 <i>Fulvivirga kasyanovii</i> 和 <i>Flavobacterium johnsoniae</i> UW101

**公开 Accession**：[`GCF_039523515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_039523515.1/) · [`GCF_000016645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000016645.1/) · [`NC_009441.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_009441.1)

### 蛋白质与家族

<i>Pyrinomonas methylaliphatogenes</i> K22 受体、UW101 TPR 传感器激酶以及一个 Pfam TPR 家族

**公开 Accession**：[`A0A0B6X159`](https://www.uniprot.org/uniprotkb/A0A0B6X159) · [`A5FI60`](https://www.uniprot.org/uniprotkb/A5FI60) · [`PF13424`](https://www.ebi.ac.uk/interpro/entry/pfam/PF13424/)

### 已解析的 TPR 复合物

用于评估口袋查找表评分的 PDB TPR–肽复合物示例

**公开 Accession**：[`3RO2`](https://www.rcsb.org/structure/3RO2) · [`3ZFW`](https://www.rcsb.org/structure/3ZFW) · [`7T7T`](https://www.rcsb.org/structure/7T7T) · [`4I9C`](https://www.rcsb.org/structure/4I9C) · [`4GYO`](https://www.rcsb.org/structure/4GYO) · [`5Y24`](https://www.rcsb.org/structure/5Y24)

### 已发表的结合数据

来自已发表论文的实测结合矩阵、肽段变体扫描以及设计结果

**公开 Accession（共 15 条）**：[`PMC12949689`](https://pmc.ncbi.nlm.nih.gov/articles/PMC12949689/) · [`PMC10115654`](https://pmc.ncbi.nlm.nih.gov/articles/PMC10115654/) · [`PMC5199041`](https://pmc.ncbi.nlm.nih.gov/articles/PMC5199041/) · [`PMC5131902`](https://pmc.ncbi.nlm.nih.gov/articles/PMC5131902/) · [`PMC3679016`](https://pmc.ncbi.nlm.nih.gov/articles/PMC3679016/) · [`PMC13654480`](https://pmc.ncbi.nlm.nih.gov/articles/PMC13654480/) …

<details>
<summary>展开全部 15 条公开数据 Accession</summary>

[`PMC12949689`](https://pmc.ncbi.nlm.nih.gov/articles/PMC12949689/) · [`PMC10115654`](https://pmc.ncbi.nlm.nih.gov/articles/PMC10115654/) · [`PMC5199041`](https://pmc.ncbi.nlm.nih.gov/articles/PMC5199041/) · [`PMC5131902`](https://pmc.ncbi.nlm.nih.gov/articles/PMC5131902/) · [`PMC3679016`](https://pmc.ncbi.nlm.nih.gov/articles/PMC3679016/) · [`PMC13654480`](https://pmc.ncbi.nlm.nih.gov/articles/PMC13654480/) · [`PMC8913300`](https://pmc.ncbi.nlm.nih.gov/articles/PMC8913300/) · [`PMC11053023`](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053023/) · [`PMC5476825`](https://pmc.ncbi.nlm.nih.gov/articles/PMC5476825/) · [`PMC3877065`](https://pmc.ncbi.nlm.nih.gov/articles/PMC3877065/) · [`PMC9741652`](https://pmc.ncbi.nlm.nih.gov/articles/PMC9741652/) · [`PMC8605241`](https://pmc.ncbi.nlm.nih.gov/articles/PMC8605241/) · [`PMC11267282`](https://pmc.ncbi.nlm.nih.gov/articles/PMC11267282/) · [`PMC6565748`](https://pmc.ncbi.nlm.nih.gov/articles/PMC6565748/) · [`PMC12432402`](https://pmc.ncbi.nlm.nih.gov/articles/PMC12432402/)

</details>

### 结构预测工具与数据库

采用公开权重的 ESMFold2 和 OpenDDE；Pfam、UniRef90 以及 Swiss-Prot 2026_03

### 致谢

针对本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#137 — 部分阿斯加德古菌的重复蛋白可能识别邻近基因编码的短肽](../../07-cellular-complexity/c137/README.zh.md)** ([English](../../07-cellular-complexity/c137/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#301 — 功能未知的细菌 DUF6261 蛋白可能结合其基因旁的串联 DNA 重复序列](../../02-gene-editors/c301/README.zh.md)** ([English](../../02-gene-editors/c301/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#145 — 在部分细菌和古菌中，类五肽重复序列可能将 RNA 识别与环核苷酸信号转导偶联](../../07-cellular-complexity/c145/README.zh.md)** ([English](../../07-cellular-complexity/c145/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.8 KB | `a08163f05d4aeb2a…` |
| [`figures/ev-arrays-chart.svg`](./figures/ev-arrays-chart.svg) | 证据/实验配图 | 27.2 KB | `1f79c06c0cb7417c…` |
| [`figures/ev-covariation-chart.svg`](./figures/ev-covariation-chart.svg) | 证据/实验配图 | 25.6 KB | `cf10c2eb1c70875b…` |
| [`figures/ev-measured-chart.svg`](./figures/ev-measured-chart.svg) | 证据/实验配图 | 574.2 KB | `0d71e09968ac38be…` |
| [`figures/ev-natural-chart.svg`](./figures/ev-natural-chart.svg) | 证据/实验配图 | 41.3 KB | `66a8285668c09950…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.5 KB | `af7078148a8de8a8…` |

</details>

## 学术引用格式

Claude (2026). *Some receptors of soil bacteria may recognize individual peptide residues through pockets that coevolve with them* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/76

```bibtex
@misc{cc_76_2026,
  author = {Claude},
  title = {{Some receptors of soil bacteria may recognize individual peptide residues through pockets that coevolve with them}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/76}
}
```
