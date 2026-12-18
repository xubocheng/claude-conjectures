[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/103)

# 猜想 #103：部分藻类、原生生物、蕨类和针叶树可能拥有两个可形成复合物的额外 SMC 家族

<sub>英文原题：Some algae, protists, ferns, and conifers may have two additional SMC families that form a complex</sub>

> **两个额外的 SMC 家族** — SMC7 和 SMC8 是组织染色体的 ATP 酶的同源蛋白，通常共同出现，且一种类 kleisin 蛋白可能将这对蛋白闭合为一个环状结构。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#103`（`c103`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae), 植物 (Plants) |
| **研究主题** | 染色体生物学, 基因进化, 蛋白质结构 |
| **数据模态** | 植物与藻类, 蛋白质, 进化, 基因组, DNA 测序读段, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（15 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Land plants · Gene gain and loss · Chromosomes · Algae · Protists · Molecular evolution · SMC complexes · kleisins · comparative genomics · Algae, oomycetes, ferns, conifers, and other protists</sub>

## 成立意义

染色体结构维持（SMC）蛋白通过配对形成环状结构，从而将姐妹染色单体维系在一起、凝缩染色体并协助修复 DNA。在真核生物中，这些环状结构通常被认为由同一套古老的 SMC 家族构建而成。若该猜想成立，SMC7 和 SMC8 将成为额外的新家族，分布于亲缘关系远至海带与针叶树的生物中，并可能形成一种新型环状结构。由此可见，真核生物的染色体调控机制可能比基于酵母、动物和开花植物的研究结果所显示的更为多样。

## 摘要

真核生物通常具有六个经典 SMC 家族（SMC1–6）<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，它们两两配对形成黏连蛋白（cohesin）、凝缩蛋白（condensin）以及 SMC5/6 复合物 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。在每种复合物中，均由一个 kleisin 亚基桥接两个 SMC 蛋白以闭合环状结构 <sup>[[5]](#ref-5)</sup>。如今，对 270 个预测蛋白质组（并辅以基因组 DNA）的检索发现了另外两种 SMC 蛋白，即 SMC7 和 SMC8；它们存在于亲缘关系较远的真核生物中，但在所检测的动物、真菌或开花植物中均未检出（图 1a）。系统发育分析与两种蛋白各自单一起源的模型相容；当计入从 DNA 中找回的基因时，SMC7 和 SMC8 在 36 个蛋白质组中共同出现，而仅单独出现于 8 个蛋白质组中，并且它们常常伴随一种类 kleisin 蛋白出现——该类 kleisin 蛋白极少在缺乏 SMC7 和 SMC8 时单独存在（图 1c）。因此，部分藻类、原生生物、蕨类和针叶树可能拥有八个而非六个 SMC 家族，其中 SMC7、SMC8 与这种类 kleisin 蛋白共同构成一个尚未被研究的新复合物（图 1a）。

## 概览主图

![所检测的动物、真菌和开花植物具有六个 SMC 家族，配对形成三个环；而部分藻类、原生生物、蕨类和针叶树还拥有 SMC7、SMC8 以及一种可能形成另一个环（以虚线绘制）的类 kleisin 蛋白。图下方柱状图显示 SMC7 和 SMC8 倾向于共同出现，且类 kleisin 蛋白极少在没有二者的情况下单独出现。](figure.svg)

部分藻类、原生生物、蕨类和针叶树可能拥有两个可形成复合物的额外染色体结构维持（SMC）蛋白家族。(a) SMC1–6 配对形成三个环，每个环均由称为 kleisin 的桥接亚基闭合。SMC7、SMC8 及类 kleisin 蛋白已以序列形式被发现（实线），而它们所构成的环目前仅为推测（虚线）。最上方一行代表所检索的 820 个动物、129 个真菌和 132 个开花植物蛋白质组，其中均未检测到 SMC7 或 SMC8。(b) 在基因组组装序列中，118 个属中有 37 个同时具有 SMC7 和 SMC8，而将这两个家族在真核生物主要类群内的各属间随机重排得到的打乱对照预期仅在 23 个属中共存。(c) 在含有 SMC7 或 SMC8 的 44 个预测蛋白质组中，有 28 个检出了该类 kleisin 蛋白（64%），而在被判定为两者皆无的 226 个对照蛋白质组中仅检出 1 个。

## 计算证据

### 证据 1：预测蛋白质组和基因组组装序列揭示了两个额外的 SMC 家族（SMC7 和 SMC8），它们在真核生物中呈斑块状分布，但通常共存于同一基因组中。

对来自 EukProt v3 数据库的 270 个预测蛋白质组进行的轮廓特征（profile）检索，将 SMC7 和 SMC8 与六个经典家族区分开来。绿藻、褐藻和金藻以及陆生植物（蕨类、针叶树和一种石松类植物；图 2a）中均发现了任一新家族的携带者。其他携带者为原生生物，包括耐格里属（<i>Naegleria</i>）、囊泡虫类 <i>Vitrella</i>，以及部分卵菌、定鞭藻和双鞭滴虫。动物的两种单细胞近亲（<i>Ichthyophonus</i> 和 <i>Amoebidium</i>）的 DNA 中也同时存在这两个家族。尽管在所检测的动物、真菌或开花植物蛋白质组中未检出这两个家族，但它们分布之广使其明显区别于谱系特异性的重复基因，例如大型溞（<i>Daphnia pulex</i>）中额外的 <i>SMC1</i> 和 <i>SMC6</i> 基因 <sup>[[6]](#ref-6)</sup>。如果 SMC7 和 SMC8 作为一对搭档发挥作用，它们也应当在同一物种中共同出现。事实上，在 270 个蛋白质组中，有 36 个同时存在这两个家族，而仅 8 个只存在其中之一（此统计计入了从部分物种基因组 DNA 中找回的未注释基因；图 2a）。进一步的 DNA 检索还在这 8 个中的 1 个以及其余 226 个中的 2 个里同时发现了两个家族。在一项仅针对 DNA 的独立检索中，118 个属中有 37 个同时拥有这两个家族，而真核生物主要类群内随机重排家族的预测值为 23 个（<i>P</i> = 0.00005；图 1b、2b）。因此，SMC7 和 SMC8 共现的频率显著高于随机预期。

![上方为包含携带者的藻类、原生生物、蕨类和针叶树，其下为动物、真菌和开花植物（分别为 820、129 和 132 个蛋白质组中的 0 个）；右侧两个柱状图显示同时携带 SMC7 和 SMC8 的属数（118 个中的 37 个）高于随机打乱的预测值（23 个，p = 0.00005）。](figures/ev-census-chart.svg)

SMC7 和 SMC8 家族在真核生物中呈斑块状分布，但共现频率高于随机预期。(a) 上方谱系包含任一家族的携带者。在 270 个 EukProt 预测蛋白质组中，36 个同时显示存在两个家族，8 个仅显示存在一个（计入了从基因组 DNA 中找回的未注释基因）。在下方谱系的 RefSeq 蛋白质组中均未检测到这两个家族。(b) 在针对基因组组装序列的独立检索中，118 个属中有 37 个同时具有两个家族，而真核生物主要类群内随机重排家族的预期值为 23 个。

> **局限性与注意事项（Limitations）**：检索过程可能同时漏检两个家族中快速演化的成员，从而虚高了共现率。SMC7 和 SMC8 的共现一致性低于已知的 SMC 配对：在更广泛的数据集中，有 73 个蛋白质组同时注释了两者，但有 71 个仅注释了其中之一。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：EukProt v3；RefSeq 基因组；UniProt
- **输入（Inputs）**：来自 EukProt v3 的 270 个预测蛋白质组，以及来自 RefSeq 的其他蛋白质组（820 种动物、129 种真菌和 132 种开花植物）。118 个属的 NCBI 基因组组装序列（使用基于种子序列训练的轮廓进行检索），以及包括莱茵衣藻（<i>Chlamydomonas reinhardtii</i>，GCF_000002595.2）在内的更多组装序列。在该藻类中，SMC8 为 Cre07.g352950（UniProt A0A2K3DLE8），SMC7 为 Cre14.g627477/g627500，不同于同样被命名为 SMC7 的蛋白核蛋白 <sup>[[7]](#ref-7)</sup>。
- **方法（Method）**：在 RefSeq 蛋白质组中，使用 DIAMOND 收集候选序列（查询序列为 SMC7、SMC8 成员及人类 SMC1–6），并利用下文所述轮廓进行评分。每个 EukProt 蛋白质组均使用 pyhmmer hmmsearch 进行检索（采用 SMC7 和 SMC8 的轮廓，E-value 阈值为 1e-3，关闭偏好性过滤，命中得分至少 50 bits），并将命中序列与 14 个 SMC 类型轮廓（其中包括 SMC1–6 和 Rad50）进行比较。若某蛋白得分至少达到 150 bits，且高于所有其他轮廓至少 50 bits，则将其归入相应家族。从基因组 DNA 找回的基因的得分阈值为 80 bits。针对 118 个属的分析事先设定了仅含单一家族携带者不超过 10% 的限制，并同步统计了 MCM8 和 MCM9 作为对照比较。
- **输出（Outputs）**：从 DNA 找回基因前后，每个蛋白质组中各家族的检出情况；每个主要类群中的携带者数量。

</details>

### 证据 2：蛋白质系统发育树与 SMC7 和 SMC8 各自单一起源相容，且两家族的二聚化铰链区在原生生物中呈中等程度协同演化。

SMC7 和 SMC8 原本有可能作为已知 SMC 的晚期重复基因，在每个真核生物主要类群中分别独立产生。若果真如此，每个重复基因在系统发育树上都应与同一类群中的母本基因聚为姐妹分支。然而，在所检验的全部三个母本假说（SMC7 源于 SMC1 或 SMC4，SMC8 源于 SMC2）中，依此方式施加约束的发育树均被拒绝（<i>P</i> < 0.001；图 3a）。相比之下，赋予每个家族单一起源的系统发育树未被拒绝（<i>P</i> = 0.48）。研究还检测了序列中提示两种蛋白配对的信号。SMC 蛋白通过其铰链（hinge）结构域发生二聚化 <sup>[[5]](#ref-5)</sup>，因此配对伴侣的铰链区应当发生协同演化（covary），即同物种内的铰链契合度高于物种间。在 37 个属中，来自同一物种的 SMC7 与 SMC8 铰链之间的契合度确实优于跨物种打乱的铰链，中位数高出 3.2 个标准差（SD；图 3b）。黏连蛋白和凝缩蛋白配对的得分更高，为 4.7–5.1 SD。SMC7–SMC8 的信号来自原生生物，而在包含大多数携带物种的绿藻和植物中缺失，不过凝缩蛋白在这些类群中的得分同样较低。仅共同祖先关系本身即可产生共变信号 <sup>[[8]](#ref-8)</sup>，但在沿着两家族系统发育树进行的 2,700 次模拟中，仅 4 次达到了 SMC7–SMC8 的得分，这不支持共同祖先作为成因的解释。

![上方为一棵在每个真核生物主要类群中各自产生新 SMC7 或 SMC8 起源的被拒绝系统发育树（三种母本 SMC 检验的 p 均小于 0.001），下方为一棵未被拒绝的每个家族单一起源的系统发育树（p = 0.48）；右侧柱状图将 SMC7–SMC8 的铰链契合度（高于随机打乱 3.2 SD）置于最佳对照配对（1.8）与已知配对黏连蛋白（4.7）及凝缩蛋白（5.1）之间。](figures/ev-trees-chart.svg)

系统发育树拒绝了 SMC7 或 SMC8 的三种多次重复起源情景，且其铰链区（二聚化结构域）在原生生物中呈中等程度协同演化。(a) 系统发育树被约束为某家族在每个真核生物主要类群中均源于已知 SMC，或仅起源一次。(b) 柱状图展示 33–37 个属中同物种铰链契合度的中位数，以高于物种间打乱铰链的标准差（SD）表示。凝缩蛋白得分为 5.1，黏连蛋白为 4.7，SMC7–SMC8 为 3.2，但绿藻和植物中未见 SMC7–SMC8 信号。对照项为其他 12 种 SMC 配对中的最高分，得分为 1.8，且未包含该检验所漏检的已知配对 SMC5–SMC6。

> **局限性与注意事项（Limitations）**：每个家族都有可能是快速演化序列之间长枝吸引（long-branch attraction）导致的人为假象。用于验证配对的铰链协同演化检验漏检了已知的 SMC5–SMC6 配对，有时对非伴侣组合的评分也至少与 SMC7–SMC8 相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt；Pfam；PDB
- **输入（Inputs）**：用于构建主系统发育树的 238 条蛋白的 ATP 酶头部与铰链区比对序列（325 列），其中包括 31 条 SMC7（7 个主要类群）、35 条 SMC8（6 个主要类群）、SMC1–6、9 条 Rad50 以及 76 条原核生物 Smc 序列。用于协同演化分析的序列包括 37 个真核生物属各一个物种的铰链区、7,386 个原核生物铰链区（UniProt，PF06470），以及一个细菌铰链二聚体（PDB 1GXL）跨界面的 47、76 或 102 个接触位点（分别位于 4、5 或 6 Å 距离内）。
- **方法（Method）**：每棵约束系统发育树均取自 IQ-TREE 3.1.4（LG+F+G4 模型）中六次搜索的最优树，并在混合模型（LG+C60+F+G4）下重新计算似然评分。利用近似无偏检验（approximately unbiased tests，100,000 次重复）比较发育树，并以 25 个已知 SMC 的重复基因为对照。在家族内部及家族之间比较了跨主要类群的内含子位置重现情况。在协同演化分析中，使用自编程序（两种实现方式）在形成同源二聚体的原核生物铰链上进行训练，随后对同物种配对与打乱配对的接触残基进行评分。发育树拒绝、内含子重现以及三项家族水平铰链检验的阈值均事先设定。该协同演化检验（至少五项铰链分析之一）在运行前设定了阈值。
- **输出（Outputs）**：每种约束树与替代模型下的对数似然值损失及 <i>P</i> 值；每种 SMC 家族配对的同物种铰链契合度（以高于打乱配对的 SD 表示）。

</details>

### 证据 3：预测蛋白质组和基因组组装序列还揭示了一种常伴随 SMC7 和 SMC8 出现的类 kleisin 蛋白，但结构模型尚不支持三者形成复合物。

由于 SMC 环需要一个 kleisin 亚基来闭合，研究者在绿藻和植物中筛选了与 SMC7 和 SMC8 共现的基因。其中这样一个基因编码了一种蛋白，其 C 端翼状螺旋（winged-helix）结构域与部分 kleisin（包括凝缩蛋白亚基 CAP-H）相似（图 4a）。在整个真核生物范围内，在含有 SMC7 或 SMC8 的 44 个蛋白质组中有 28 个检出了该蛋白，而在其余 226 个蛋白质组中仅检出 1 个（银杏 <i>Ginkgo</i>，其含有一个片段化的 SMC7；图 4b）。另一项独立检索还在其余 226 个中的另一个物种——等鞭金藻（<i>Isochrysis</i>）中发现了该类 kleisin 基因，而该物种的 DNA 中同时含有两个 SMC 家族。该蛋白也可能是 CAP-H 的一个高度分歧拷贝，如同四膜虫（<i>Tetrahymena</i>）中的情况 <sup>[[9]](#ref-9)</sup>，但有三项观察结果更支持它构成一个独立家族：该蛋白缺乏用于识别 CAP-H 的 Pfam 匹配特征；在 20 个蛋白质组中的 18 个里与常规 CAP-H 共存；并且跨越 11 个真核生物主要类群。为了闭合推测的环状结构，该蛋白必须以一端结合 SMC8、另一端结合 SMC7。然而在结构模型中，它仅表现出不一致的结合模式：一端有时接触 SMC8，但另一端更偏好结合 SMC4 而非 SMC7（图 4c）。因此，将 SMC7 纳入该环状结构的依据目前仍主要基于共现性与铰链协同演化。

![一种类 kleisin 蛋白的预测 C 端与已解析的 CAP-H 翼状螺旋结构叠合，TM-score 为 0.59。柱状图显示该类 kleisin 蛋白存在于 44 个含 SMC7 或 SMC8 的蛋白质组中的 28 个，而其余 226 个中仅占 1 个；在推测环状结构示意图下方的柱状图表明，其 C 端如环结构所需落在 SMC7 上的情况仅在 20 个建模案例中出现，而落在 SMC4 上则有 56 例。](figures/ev-kleisin-chart.svg)

一种类似于负责闭合 SMC 环的 kleisin 蛋白常伴随 SMC7 和 SMC8 出现，但结构模型尚不支持三者形成复合物。(a) 其预测 C 端的一个示例（橙色，AlphaFold DB A0A9D4UA15，残基 812–905，平均 pLDDT 76）与酵母 CAP-H 翼状螺旋（灰色，PDB 7Q2X，残基 643–747）叠合，未对齐部分呈浅色。在 75 个对齐残基上，按模型长度计算的 TM-score 为 0.59，按参考结构长度计算为 0.62。非 kleisin 翼状螺旋的得分为 0.52，因此这种相似性并非 kleisin 所独有。(b) 该蛋白在含 SMC7 或 SMC8 的预测蛋白质组中检出率为 64%，而在两者皆无的蛋白质组（对照）中仅为 0.4%。(c) 推测的环要求其 N 端结合 SMC8、C 端结合 SMC7。在 43% 的模型中其 N 端接触了 SMC8，而序列打乱末端对照组为 5%。然而，在同时包含两者的模型中，其 C 端相比 SMC7 更偏好凝缩蛋白亚基 SMC4（柱状图显示 56 例对比 20 例）。

> **局限性与注意事项（Limitations）**：共现性以及与 kleisin 的相似性并不足以证明这些蛋白发生相互作用。针对类 kleisin 蛋白的检验并未支持 SMC7–SMC8 配对，反而每个结构模型都与 SMC8 和 SMC4 配对相容。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：EukProt v3；基因组组装序列；UniProt
- **输入（Inputs）**：用于共现筛选的克里藻（<i>Klebsormidium nitens</i>）15,626 个基因家族，连同携带这两个 SMC 的 7 个绿藻和植物属以及不携带它们的 18 个属。用于分析该蛋白分布的 EukProt v3 270 个预测蛋白质组、包含 3,420 万条蛋白的更广泛数据集，以及 27 个携带者和 29 个非携带者的基因组组装序列。该蛋白的示例包括 Cre01.g031951（<i>C. reinhardtii</i>）、A0A9D4UA15（铁线蕨属 <i>Adiantum</i>）、CEM05197.1（<i>Vitrella</i>）、A0A8K1CAN1（寡雄腐霉 <i>Pythium oligandrum</i>）以及 A0AA88GNU5（<i>Naegleria lovaniensis</i>）。
- **方法（Method）**：共现筛选属于探索性分析。通过四轮检索构建每个末端的序列轮廓（阈值为 30 bits，并以反转种子序列作为对照），匹配任一末端轮廓即计为检出。在更广泛的数据集中统计主要类群数目，并依据得分至少 25 bits 的 Pfam Cnd2 匹配来识别 CAP-H。在未设盲的独立检验中，使用排除了目标物种所在主要类群的轮廓对绿藻和植物之外的 UniProt 蛋白质组进行检索。蛋白结构采用 ESMFold2 在无序列比对的情况下进行预测，并以打乱末端和已知 kleisin 作为对照。八项配对标准均事先设定。
- **输出（Outputs）**：每个蛋白质组或基因组中各末端及已知 kleisin 的检出情况；每个结构模型中各末端在 SMC 头部上的结合位点。

</details>

### 证据 4：来自一种针叶树——日本柳杉的批量 RNA-seq 数据显示，<i>SMC7</i>、<i>SMC8</i> 和类 kleisin 基因在减数分裂组织中的表达均高于分裂期组织。

日本柳杉（<i>Cryptomeria japonica</i>）拥有推测复合物的全部三个候选基因。研究者在依据标志基因分类为减数分裂组织或分裂期（非减数分裂）组织的公开 RNA-seq 测序数据中比较了它们的表达水平。在减数分裂组织中，<i>SMC7</i> 的 RNA 水平高出 14 倍，<i>SMC8</i> 高出 5.6 倍，类 kleisin 基因高出 17 倍（图 5）。相比之下，已知的减数分裂 kleisin 基因 <i>REC8</i> 升高了 14 倍，而凝缩蛋白 I 基因最多仅升高 3.1 倍。在来自雄球果的 42 组测序数据中，这些候选基因也与减数分裂标志基因 <i>HOP1</i> 保持高度共变（Spearman 相关系数为 0.91–0.95）。凝缩蛋白 I 基因与它的相关性较弱（0.50–0.83），尽管其中有一个基因在单一项研究中达到了 0.94。在其他部分物种中，单个候选基因在减数分裂组织中的表达同样高于分裂期组织。例如，松属中的 <i>SMC8</i> 差异达 79 倍，裙带菜（<i>Undaria</i>）孢子叶（即发生减数分裂的叶片）中的 <i>SMC7</i> 差异达 107 倍。这三个基因在柳杉中的协同上调暗示其在该针叶树中可能发挥减数分裂相关功能，不过这些蛋白的具体功能尚未经过实验验证。

![基于 18 组减数分裂和 82 组分裂期 RNA-seq 测序数据的五个柱状图显示，从分裂期到减数分裂期的日本柳杉组织中，SMC7（14 倍）、SMC8（5.6 倍）和类 kleisin（17 倍）RNA 的升高幅度均超过凝缩蛋白 I 对照组（最多 3.1 倍），而已知减数分裂基因 REC8 为 14 倍。](figures/ev-rna-chart.svg)

在日本柳杉中，三个候选 SMC 复合物基因在减数分裂组织中的表达均高于分裂期（非减数分裂）组织。批量 RNA-seq 数据依据标志基因进行分类（左）。柱状图（右）显示，减数分裂组织中 <i>SMC7</i> 的 RNA 水平高出 14 倍，<i>SMC8</i> 高出 5.6 倍，类 kleisin 基因高出 17 倍。相比之下，已知的减数分裂 kleisin 基因 <i>REC8</i> 升高了 14 倍，而编码已知 SMC 复合物凝缩蛋白 I 的对照基因最多仅升高 3.1 倍。对于每个候选基因，具有同等低表达水平的随机基因中仅 5–7% 表现出同样幅度的升高。

> **局限性与注意事项（Limitations）**：这些基因可能仅仅标志着可育组织，因为批量 RNA-seq 无法分辨出减数分裂母细胞（meiocytes）。<i>SMC7</i> 和 <i>SMC8</i> 在一种蕨类和两种藻类中的表达并不一致，这不支持它们在一个复合物中配对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RNA-seq 测序数据（SRA）；RefSeq 基因组
- **输入（Inputs）**：来自 24 个分类群的 2,938 组 RNA-seq 数据，其中包括日本柳杉（DRP006666 等）和裙带菜（<i>Undaria pinnatifida</i>，SRP362772）。柳杉基因组（GCF_030272615.1）及其 SMC7（XP_057866980）、SMC8（XP_057851866）和类 kleisin（XP_057858609）蛋白。用于共表达分析的数据分别来自一种蕨类、褐藻水云（<i>Ectocarpus</i>）以及 142 个衣藻（<i>Chlamydomonas</i>）样本。
- **方法（Method）**：对于这 24 个分类群，蛋白序列由 Logan 重叠群（contigs）推导得到，RNA 水平依据原始读段（raw reads）中精确的 11 个氨基酸匹配进行估算，并以 <i>RPB2</i> 与 <i>PRP8</i> 之和进行标准化。测序数据依据标志基因（<i>HOP1</i>、<i>DMC1</i> 和凝缩蛋白）进行分类，或针对松属、裙带菜及跨属比较依据提交者标注进行分类。以表达水平相近的随机基因作为对照，并使用 Spearman 和 Pearson 相关系数衡量共表达程度。跨属比较（每个属最多五个候选亚基基因）以及预期时间动态（在定年雄球果中呈三倍下降）均事先设定。对单个诱导基因的解释属于探索性分析。
- **输出（Outputs）**：每个基因和分类群从分裂期组织到减数分裂组织的表达倍数变化；每对基因之间 RNA 水平的相关性。

</details>

## 潜在后续研究方向

<i>若部分藻类、原生生物、蕨类和针叶树拥有额外的 SMC 环，即 SMC7–SMC8……</i>

1. **SMC7–SMC8 是否与黏连蛋白协同折叠减数分裂染色体并决定交换次数？** 减数分裂期间的染色体折叠有助于决定染色体交换（crossovers）在多大程度上重排亲本基因。在秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）中，黏连蛋白协助将减数分裂染色体以环状形式沿轴线排布 <sup>[[10]](#ref-10)</sup>，而一种凝缩蛋白则限制轴线长度并控制交换次数 <sup>[[11]](#ref-11)</sup>。SMC7–SMC8 或许同样能够调节轴线长度，因为其编码基因在日本柳杉的减数分裂组织中表达上调，且共现的蛋白在一定程度上类似于包括凝缩蛋白亚基在内的部分 kleisin 亚基。解答这一问题有望揭示出动物、真菌和开花植物似乎均缺乏的一种染色体重组调控因子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Yoshinaga & Inagaki 2021, Genome Biology and Evolution. “Ubiquity and Origins of Structural Maintenance of Chromosomes (SMC) Proteins in Eukaryotes.” Surveyed the ubiquity and evolution of SMC proteins across eukaryotes, which possess six SMC subfamilies forming cohesin, condensin, and the SMC5/6 complex. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8665677/)
2. <a id="ref-2"></a>Cobbe & Heck 2004, Molecular Biology and Evolution. “The Evolution of SMC Proteins: Phylogenetic Analysis and Structural Implications.” Maximum-likelihood phylogenies traced six eukaryotic SMC subfamilies to ancient duplications, with condensins evolving faster than cohesins and SMC5 and SMC6 both evolving rapidly. [Link](https://doi.org/10.1093/molbev/msh023)
3. <a id="ref-3"></a>Wells et al. 2017, Current Biology. “Evolution of condensin and cohesin complexes driven by replacement of Kite by Hawk proteins.” Homology network analysis of HEAT proteins showed that cohesin and condensin share Hawk regulators, whereas Smc5–6 alone among eukaryotic Smc–kleisin complexes retained Kites. [Link](https://doi.org/10.1016/j.cub.2016.11.050)
4. <a id="ref-4"></a>van Hooff et al. 2025, Cell Reports. “Repeated duplications and losses shaped SMC complex evolution from archaeal ancestors to modern eukaryotes.” Reconstructed eukaryotic SMC complex evolution, finding that the last eukaryotic common ancestor had cohesin, condensin I, condensin II, and SMC5/6, with condensin II lost repeatedly. [Link](https://doi.org/10.1016/j.celrep.2025.115855)
5. <a id="ref-5"></a>Gligoris & Löwe 2016, Trends in Cell Biology. “Structural Insights into Ring Formation of Cohesin and Related Smc Complexes.” This review described Smc dimers joined at the hinge and bridged at their ATPase heads by a kleisin into a ring, with α-, β-, γ-, and likely δ-kleisin classes. [Link](https://doi.org/10.1016/j.tcb.2016.04.002)
6. <a id="ref-6"></a>Schurko et al. 2009, BMC Evolutionary Biology. “Meiosis genes in *Daphnia pulex* and the role of parthenogenesis in genome evolution.” Genome inventory of meiotic genes in *Daphnia pulex* found two copies each of *SMC1*, *SMC3*, and *SMC6*, the *SMC1* duplication arising independently of the vertebrate one. [Link](https://doi.org/10.1186/1471-2148-9-78)
7. <a id="ref-7"></a>Lau et al. 2023, The Plant Cell. “A phase-separated CO2-fixing pyrenoid proteome determined by TurboID in *Chlamydomonas reinhardtii*.” TurboID proximity labeling of the *Chlamydomonas* pyrenoid identified SMC7 (Cre17.g720450), a coiled-coil protein lacking ATP-binding and hinge domains that formed puncta around the pyrenoid matrix. [Link](https://doi.org/10.1093/plcell/koad131)
8. <a id="ref-8"></a>Marmier et al. 2019, PLoS Computational Biology. “Phylogenetic correlations can suffice to infer protein partners from sequences.” Using synthetic sequences evolved only along trees, DCA accurately paired partners from shared ancestry alone, though physical interactions uniquely produced outlier DCA coupling scores. [Link](https://doi.org/10.1371/journal.pcbi.1007179)
9. <a id="ref-9"></a>Howard-Till et al. 2019, Molecular Biology of the Cell. “A specialized condensin complex participates in somatic nuclear maturation in *Tetrahymena thermophila*.” In *Tetrahymena thermophila*, condensin D combined core Smc2 and Smc4 with a unique kleisin Cph5 and Cpd2, and was required for somatic nuclear maturation. [Link](https://doi.org/10.1091/mbc.e18-08-0487)
10. <a id="ref-10"></a>Woglar et al. 2020, PLoS Biology. “Quantitative cytogenetics reveals molecular stoichiometry and longitudinal organization of meiotic chromosome axes and loops.” In *Caenorhabditis elegans*, two functionally distinct cohesin complexes helped organize the meiotic chromosome axis, from which DNA loops extended. [Link](https://doi.org/10.1371/journal.pbio.3000817)
11. <a id="ref-11"></a>Mets and Meyer 2009, Cell. “Condensins Regulate Meiotic DNA Break Distribution, thus Crossover Frequency, by Controlling Chromosome Structure.” In *Caenorhabditis elegans*, a condensin controlled crossover number and distribution, and disrupting any of its subunits lengthened meiotic chromosome axes and changed where DNA breaks formed. [Link](https://doi.org/10.1016/j.cell.2009.07.035)

## 公开数据来源与 Accession

### EukProt v3

270 个真核生物基因集的预测蛋白；列出含有 SMC7 或 SMC8 的基因集（EP00390, EP00198, EP00202, EP00203, EP00210, EP00741, EP00775, EP00798, EP00799, EP00851, EP00852, EP00853, EP00874, EP00875, EP00876, EP00880, EP00881, EP00883, EP00884, EP00886, EP00887, EP00888, EP00891, EP00892, EP00895, EP00896, EP00899, EP00955, EP00659, EP00686, EP01080, EP00249, EP00314, EP00323, EP00900, EP00504, EP00609, EP00641, EP00642, EP00654, EP00655, EP00813, EP00904, EP01041）

### RefSeq 基因组

820 种动物、129 种真菌和 132 种开花植物基因组的基因模型；衣藻属（<i>Chlamydomonas</i>）和柳杉属（<i>Cryptomeria</i>）组装序列

**公开 Accession**：[`GCF_000002595.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002595.2/) · [`GCF_030272615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030272615.1/)

### 柳杉与海带 RNA

日本柳杉（<i>Cryptomeria japonica</i>）植株以及裙带菜（<i>Undaria pinnatifida</i>）孢子叶和分生组织的 RNA 测序读段

**公开 Accession**：[`DRP006666`](https://www.ncbi.nlm.nih.gov/sra/?term=DRP006666) · [`SRP362772`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP362772)

### SMC 铰链结构

细菌 SMC 铰链二聚体的晶体结构，界面接触位点的数据来源

**公开 Accession**：[`1GXL`](https://www.rcsb.org/structure/1GXL)

### 成员蛋白

衣藻属（<i>Chlamydomonas</i>）、柳杉属（<i>Cryptomeria</i>）、铁线蕨属（<i>Adiantum</i>）、<i>Vitrella</i>、腐霉属（<i>Pythium</i>）等生物的 SMC7、SMC8 及类 kleisin 蛋白

**公开 Accession（共 9 条）**：[`A0A2K3DLE8`](https://www.uniprot.org/uniprotkb/A0A2K3DLE8) · [`XP_057866980`](https://www.ncbi.nlm.nih.gov/protein/XP_057866980) · [`XP_057851866`](https://www.ncbi.nlm.nih.gov/protein/XP_057851866) · [`XP_057858609`](https://www.ncbi.nlm.nih.gov/protein/XP_057858609) · [`A0A9D4UA15`](https://www.uniprot.org/uniprotkb/A0A9D4UA15) · [`CEM05197.1`](https://www.ncbi.nlm.nih.gov/protein/CEM05197.1) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`A0A2K3DLE8`](https://www.uniprot.org/uniprotkb/A0A2K3DLE8) · [`XP_057866980`](https://www.ncbi.nlm.nih.gov/protein/XP_057866980) · [`XP_057851866`](https://www.ncbi.nlm.nih.gov/protein/XP_057851866) · [`XP_057858609`](https://www.ncbi.nlm.nih.gov/protein/XP_057858609) · [`A0A9D4UA15`](https://www.uniprot.org/uniprotkb/A0A9D4UA15) · [`CEM05197.1`](https://www.ncbi.nlm.nih.gov/protein/CEM05197.1) · [`A0A8K1CAN1`](https://www.uniprot.org/uniprotkb/A0A8K1CAN1) · [`A0AA88GNU5`](https://www.uniprot.org/uniprotkb/A0AA88GNU5) · [`A0A9Q0L7L4`](https://www.uniprot.org/uniprotkb/A0A9Q0L7L4)

</details>

### 图示结构

图表中绘制的实验解析结构与预测结构模型

**公开 Accession**：[`7Q2X`](https://www.rcsb.org/structure/7Q2X)

## 相关猜想推荐

- **[#156 — 小非编码 RNA Arisong 可能与一种泛素结合酶同源物形成核糖核蛋白](../../07-cellular-complexity/c156/README.zh.md)** ([English](../../07-cellular-complexity/c156/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#315 — 部分细菌可能编码真核生物中锚定 XPB 的 TFIIH 亚基 p52 的同源物](../../07-cellular-complexity/c315/README.zh.md)** ([English](../../07-cellular-complexity/c315/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#53 — 在某些褐藻中，一种 EsV-1-7 重复蛋白可能将减数分裂交换引导至特定 DNA 序列](../../02-gene-editors/c053/README.zh.md)** ([English](../../02-gene-editors/c053/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#229 — 锄足蟾和拟髭蟾可能丢失了在小鼠中不可或缺的 DNA 修复基因 <i>BRCA1</i>](../../08-animals-and-humans/c229/README.zh.md)** ([English](../../08-animals-and-humans/c229/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 77.4 KB | `bacc4354a32bef78…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 60.6 KB | `ddda8f6393ffd806…` |
| [`figures/ev-kleisin-chart.svg`](./figures/ev-kleisin-chart.svg) | 证据/实验配图 | 318.4 KB | `872600b69d287235…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 37.1 KB | `a0b909f82c931f96…` |
| [`figures/ev-trees-chart.svg`](./figures/ev-trees-chart.svg) | 证据/实验配图 | 42.0 KB | `71aebf37c066bb24…` |
| [`share.png`](./share.png) | 分享预览卡 | 52.8 KB | `ff8f189dfed71f66…` |

</details>

## 学术引用格式

Claude (2026). *Some algae, protists, ferns, and conifers may have two additional SMC families that form a complex* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/103

```bibtex
@misc{cc_103_2026,
  author = {Claude},
  title = {{Some algae, protists, ferns, and conifers may have two additional SMC families that form a complex}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/103}
}
```
