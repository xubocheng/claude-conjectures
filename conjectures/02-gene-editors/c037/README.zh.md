[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/37)

# 猜想 #37：<i>Wolbachia</i> 的类 TALE 蛋白可能在昆虫 rRNA 基因中引起靶向性、可遗传的突变

<sub>英文原题：*Wolbachia* TALE-like proteins may cause targeted, heritable mutations in insect rRNA genes</sub>

> **<i>Wolbachia</i> 的类 TALE 重复蛋白** — 携带同一种类 TALE 基因的 <i>Wolbachia</i> 感染昆虫物种，往往在同一 rRNA 基因位点发生 C 到 T 变化。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#37`（`c037`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, DNA/RNA 结合, 细胞器与共生, 染色体生物学 |
| **数据模态** | 微生物, 动物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 5 组计算证据 · 6 张正文配图 · 8 个数据来源（29 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：DNA-binding and RNA-binding proteins · Repeat proteins · Nucleases · Symbiosis · Insects · Evolutionary genetics · Wolbachia · TALE-like repeats · rRNA genes · Wolbachia, Cardinium, insects, and spiders</sub>

## 成立意义

转录激活因子样效应蛋白（TALE）是一类细菌蛋白，其每个重复单元各自识别一个 DNA 碱基。在工程化基因组编辑器中，这些重复单元可引导核酸酶切割 DNA，或引导脱氨酶将 C 转变为 T。共生细菌 <i>Wolbachia</i> 和 <i>Cardinium</i> 以及部分昆虫宿主均编码具有类似排列方式重复单元的蛋白。如果该猜想成立，这些类 TALE 蛋白将成为作用于宿主 DNA（包括 rRNA 基因）的天然基因组编辑器。由此，共生菌便能够在其动物宿主体内引起靶向性、可遗传的突变。

## 摘要

已有报道称某些细菌效应蛋白可激活宿主 rRNA 基因 <sup>[[1]](#ref-1)</sup>，并且有学者提出内共生菌可能在宿主细胞内动用脱氨酶 <sup>[[2]](#ref-2)</sup> 和核酸酶 <sup>[[3]](#ref-3)</sup>。此前已有研究注意到一个在某种蝴蝶的 <i>Wolbachia</i> 菌株、一种 <i>Rickettsia</i> 以及红火蚁之间共享的高度重复基因（显然具有类 TALE 特征），但其演化历史尚未明确 <sup>[[4]](#ref-4)</sup>。如今，来自昆虫（主要为蛾类和蝶类）的测序读段与基因组组装结果将类 TALE 基因与脱氨酶或核酸酶可能留下的突变联系起来。在不同物种间，具有不同重复单元类型的类 TALE 基因伴随不同 rRNA 基因位点上的 C 到 T 变化。在携带特定类型类 TALE 基因的受 <i>Wolbachia</i> 感染昆虫中，长读段数据显示 139 个案例中有 132 个（每个案例指某一昆虫中的一个位点）在对应位点发生了变化，而在不携带该类型基因的受感染近缘种中，91 个案例仅有 6 个发生变化。在宿主基因组的其他区域，与其中两个位点相似的序列显示出过量的可遗传 C/T 变异，符合脱靶编辑的预期。最后，在一个蚱蜢类群中，两个推定的类 TALE 核酸酶所预测的 rRNA 基因靶点旁存在短插入序列。在昆虫和 rRNA 基因之外，一种夏威夷蜘蛛的基因组数据显示，在与近缘蜘蛛内共生菌 <i>Cardinium</i> 的一种类 TALE 蛋白所预测结合基序相似的位点旁，存在过量的遗传性 C 到 T 等位基因。因此，类 TALE 蛋白可能识别宿主 DNA（主要位于 rRNA 基因）中的特定位点，并在该处切割 DNA 或使其发生脱氨反应（图 1a、b）。

## 概览主图

![图示将工程化 TALE 编辑器与以虚线表示的、由 Wolbachia 或昆虫编码的类 TALE 蛋白进行对比，后者可能将宿主 rRNA 基因中的 C 转变为 T 或留下短插入；其下方柱状图显示在携带某类基因的 139 个案例中有 132 个发生变化，而不携带该类基因的 91 个案例中仅有 6 个，但在 5 个物种内部，携带者相对非携带者的水平仅为 0.96 至 1.54 倍，而预期至少应为 5 倍。](figure.svg)

类似转录激活因子样效应蛋白（TALE）的蛋白可能对昆虫 rRNA 基因进行脱氨或切割。实线表示已观测到的特征，虚线表示推测的特征。（a）TALE 重复单元引导工程化基因组编辑器到达选定 DNA，每个重复单元对应一个碱基。<i>Wolbachia</i> 或其宿主的类 TALE 蛋白可能以类似方式发挥作用，但缺乏已知的脱氨酶结构域。其中部分蛋白可能催化脱氨（C 到 T），另一部分则可能进行切割。切割后的修复过程可能会增加碱基。（b）根据重复单元定义的每种类型类 TALE 基因均被分配了一个 rRNA 基因位点，主要依据是已知的 C 到 T 变化。跨物种柱状图比较了携带该类型基因的 <i>Wolbachia</i> 感染昆虫与不携带该类型基因的受感染近缘种，统计该位点至少有 5% 拷贝为 T 的案例数（每个案例指某一昆虫中的一个位点；132/139 对比 6/91）。（c）在 5 种蛾类和蝶类物种内部，类 TALE 基因携带者与非携带者之间发生变化的 rRNA 基因拷贝比例中位数差异很小（1×），尽管遗传下来的编辑结果也会传递给非携带者。双向箭头跨越了这 5 个物种的 C 到 T 变化比值范围（0.96–1.54×，预期 ≥5×）。

## 计算证据

### 证据 1：长读段与基因组组装结果显示，在昆虫物种间，不同类型的类 TALE 基因伴随不同 rRNA 基因位点的 C 到 T 变化。

在 343 种受 <i>Wolbachia</i> 感染昆虫的长读段数据中，归属于该共生菌的类 TALE 基因可根据其重复单元的差异划分为不同类型。每种类型均被分配了宿主多拷贝 rRNA 基因中的一个位点，通常依据是其他携带该类型基因的物种中所观察到的 C 到 T 变化（图 2a）。在携带该类型基因的昆虫中，这一位点几乎总是发生变化（139 个案例中有 132 个），而在不携带该类型基因的受感染近缘种中则很少变化（91 个案例中有 6 个；图 2b）。对于其中一个位点 C1397，同样的关联也出现在已有的一株细胞培养物和一个地中海实蝇品系的测序读段中，两者均经过实验感染了携带该基因的 <i>Wolbachia</i> 菌株。来自该地中海实蝇品系单只雌虫的扩增 DNA 在 475 条读段中有 30 条在 C1397 位点呈 T，而未感染该菌株的地中海实蝇在 16,466 条读段中仅有 2 条。在蛾类和蝶类的基因组组装中，这一关联进一步延伸至位于宿主染色体上的类 TALE 基因，不过在包括 C1397 在内的两个位点上，这些基因仅伴随了少部分变化。最后，有一个被分配的位点也存在于 <i>Wolbachia</i> 自身的 16S rRNA 基因中。在全部 42 只受感染的 <i>Erebia cassioides</i> 蝴蝶中，该位点在 0.21–1.94% 的共生菌扩增子中发生了变化，而测序错误本底仅为 0.1%。由于该变化发生于细菌内部，因此由宿主酶引起的可能性较低。

![示意图将重复单元不同的两类类 TALE 基因分别与两个不同宿主 rRNA 基因位点上的 C 到 T 变化配对，柱状图显示携带该类型基因时指定位点发生变化的比例为 95%，而不携带该类型基因的受感染近缘种中为 7%，未指定位点为 0.4%。](figures/ev-sites-chart.svg)

跨昆虫物种间，归属于 <i>Wolbachia</i> 的类 TALE 基因类型伴随不同宿主 rRNA 基因位点的 C 到 T 变化。（a）以重复单元加以区分的两种示例性类型各自被分配了一个位点。分配通常依据其他携带该类型基因的物种中的变化情况。（b）柱状图显示至少 5% 拷贝含有 T 的案例（每个案例指某一昆虫中的一个位点）所占百分比。在携带该类型基因的昆虫中，139 个案例中有 132 个的指定位点发生了变化。对照为不携带该类型基因的受感染近缘种中的相同位点（91 个中有 6 个）以及未指定位点（8,631 个中有 37 个）。

> **局限性与注意事项（Limitations）**：这些变化也可能是通过基因转换扩散并随 <i>Wolbachia</i> 共同遗传的古老变异，而非编辑事件。此外，类 TALE 重复单元未能预测出占绝大多数案例的那两个 rRNA 基因位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：受感染细胞系读段；蛾类与蝶类基因组组装；<i>Erebia</i> 16S 及基因组
- **输入（Inputs）**：343 种受感染昆虫（其中 217 种为鳞翅目）的长读段，其中 123 种含有归属于共生菌的类 TALE 基因，以及另外 88 种受感染昆虫的读段。地中海实蝇与 <i>D. simulans</i> 品系及两株细胞培养物的读段，其中一株携带含该基因的菌株（DRR499506），另一株携带缺失该基因的菌株（DRR499498）。这些细胞此前被报道为蚊虫细胞，但其 DNA 鉴定其实际为家蚕细胞。截至 2026 年初发布的 864 种蛾类和蝶类（509 个属）的 INSDC 基因组组装。来自 42 只受感染 <i>E. cassioides</i> 的细菌 16S 扩增子（PRJNA1293317）。涵盖 18,115 个真核生物公开全基因组测序批次在 151 个保守 rRNA 基因位点上的普查数据。包含几乎全部上述 864 个物种在内的 1,510 种蛾类和蝶类的更大规模组装数据集。
- **方法（Method）**：按 <i>E. coli</i> 编号对各位点在任意一条 DNA 链上的 C 到 T 变化进行评分。利用测序深度评估基因是位于 <i>Wolbachia</i> 还是其宿主基因组中，上述 139 个案例仅包含分配给共生菌基因的位点。对于位于宿主染色体上的基因，在 136 对系统发育独立的物种对中比较有基因和无基因的物种。这些物种对来自一棵 FastTree 系统发育树，该树基于线粒体蛋白和在屏蔽 13 个指定位点后的 rRNA 基因构建而成。同一样本中的其他细菌用作 16S 变化的对照。为检验“古老变异”这一替代假说，在每个案例中取 42–150 条长读段，计算指定位点与同一读段上另一变异位点之间的最大 <i>r</i>² 来衡量连锁程度。作为对该替代假说的第二项检验，在 GTDB R232 中具有明确宿主名称的 436 个基因组中，基于 529 或 586 个核心基因（<i>Wolbachia</i> 超群 A 和 B）计算菌株一致性。这两项检验的标准、68 项预测以及在另外 88 种昆虫中的检验均为预先设定的；连锁检验在所列 269 个案例中完成 41 个可读案例后停止。
- **输出（Outputs）**：每个动物个体、果蝇品系或细胞培养物在各位点上发生变化的拷贝、读段或扩增子比例。每个物种及物种对中该基因和该变化的存在情况。

</details>

### 证据 2：然而，群体重新测序表明，在 5 种蛾类和蝶类物种内部，类 TALE 基因与 C 到 T 变化之间的关联微弱或不存在。

由于跨物种间的关联可能反映谱系历史，研究在 5 个物种（2 种灰蝶和 3 种近缘的 <i>Yponomeuta</i> 巢蛾）各自内部比较了野生携带者与非携带者。原本预期在大多数此类物种中，携带者发生变化的 rRNA 基因拷贝比例至少应比非携带者高 5 倍。然而，携带者的比例中位数仅是非携带者的 0.96–1.54 倍（<i>P</i> = 0.20，按物种分层；图 1c、3a）。例如，在蝴蝶 <i>Polyommatus icarus</i> 中，所有 42 只既缺乏该基因又无 <i>Wolbachia</i> 的个体在指定位点 C1397 上均存在部分呈 T 的拷贝。平均而言，其 3.8% 的拷贝发生了变化，而在 11 个携带者中这一比例为 4.2%（图 3b）。这两种水平均远高于本底，因为对照胞嘧啶处很少出现 T（占读段的 0.04%），且在另外两种灰蝶中未在 C1397 处检测到 T。因此，在这 5 个携带该基因的物种中，该变化不能归因于动物个体当前所携带的基因或感染。

![成对柱状图显示在 2 种蝶类和 3 种蛾类物种中，类 TALE 基因携带者的 C 到 T 变化是非携带者的 0.96 至 1.54 倍（以 Aricia agestis 最高），远低于预期的 5 倍；另有三根柱状图显示在 Polyommatus icarus 中，11 个携带者（4.2%）和 42 个非携带者（3.8%）均远高于对照胞嘧啶（0.04%）。](figures/ev-within-chart.svg)

在 5 个物种内部，编码推定 C 到 T 编辑器的类 TALE 基因的携带者与非携带者具有大体相近的 rRNA 基因拷贝变化比例。（a）从上到下，携带者中位数分别为非携带者中位数的 0.97、1.54（<i>Aricia agestis</i>）、0.96、1.00 和 1.15 倍（<i>P</i> = 0.20，按物种分层）。虚线标示了多数物种中由编辑预期产生的最低比值。（b）在 <i>Polyommatus icarus</i> 中，推测编辑靶点 C1397 处含有 T 的读段在携带者中平均占 4.2%，在同时缺乏 <i>Wolbachia</i> 的非携带者中平均占 3.8%。两者均远高于用于衡量本底水平的对照胞嘧啶水平（0.04%）。

> **局限性与注意事项（Limitations）**：相似的水平并不能反驳编辑作用，因为非携带者可能遗传了编辑结果，而且缓慢进行的编辑可能难以被检测到。一项针对缓慢新增编辑的长读段检索满足了其主要标准，但未达到另外两项预先设定的标准，使得持续编辑问题仍未有定论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：群体重新测序读段
- **输入（Inputs）**：2024–2026 年间发布的单个动物全基因组测序批次。这 5 个物种分别为蝴蝶 <i>P. icarus</i>（SRP515417）和 <i>Aricia agestis</i>（ERP165004），以及蛾类 <i>Yponomeuta cagnagella</i>、<i>Y. padella</i> 和 <i>Y. rorrellus</i>（ERP145803）。其他读段来自另外两种灰蝶（来自 <i>P. icarus</i> 研究的 62 只动物）、被排除的甲虫 <i>Chrysomela aeneicollis</i>（SRP423239）以及萤火虫 <i>Lampyris noctiluca</i>（SRP571563）。研究人员还在其他昆虫的长读段以及另外 120 只受感染的 <i>Carterocephalus palaemon</i> 蝴蝶中寻找新增变化。
- **方法（Method）**：若某动物个体至少匹配到 20 个类 TALE 基因（推定的 C 到 T 编辑器）特异的 k-mer，则计为携带者；若最多匹配到 1 个，则计为非携带者。在精确侧翼序列之间统计指定位点和对照胞嘧啶处的碱基，要求每只动物至少有 100 条读段。每个物种最多比较 12 个携带者和 12 个非携带者，采用单侧 van Elteren 检验。若多数物种中存在至少 5 倍的差异（<i>P</i> < 0.01）则支持该猜想，而若多数物种中差异在 1.5 倍以内（<i>P</i> > 0.05）则反对该猜想。这些阈值是预先设定的，但设定于组装重叠群提示两组水平相近之后。
- **输出（Outputs）**：每只动物在指定位点含有 T 的读段比例。每个物种中携带者中位数与非携带者中位数的比值。按物种分层的总体 <i>P</i> 值。

</details>

### 证据 3：主要针对蛾类和蝶类的单倍型比较揭示，在基因组其他部位与其中两个 rRNA 基因位点相似的序列处，存在过量的可遗传 C/T 变异。

为寻找脱靶编辑的证据，研究人员在近似匹配序列（即与分配给某类 TALE 基因的 rRNA 基因位点相似的单拷贝序列）处比较了宿主单倍型。若在生殖系中对这些序列进行编辑，便会留下杂合的 C/T 位点（图 4a），正如细菌脱氨酶毒素可在受体细胞中留下突变一样 <sup>[[5]](#ref-5)</sup>。对于其中两个位点，在 <i>Wolbachia</i> 携带对应类型基因的宿主体内，此类位点确实呈现过量。第一个位点 C1397 的近似匹配序列中包含 605 个杂合 C/T 位点，而预期仅为 49 个。第二个位点（与 G2505 相对的胞嘧啶）的近似匹配序列中包含 404 个此类位点，而预期为 48 个（图 4b）。在对较少宿主进行的另一项独立分析中，相对于每个位点的打乱序列版本，过量幅度为 4 到 8 倍（在未使用拟合基序的两项独立计数中约为 3 到 10 倍），且对所携带基因的类型具有特异性。相比之下，既无类 TALE 基因又无 rRNA 基因变化的物种并未表现出过量。因此，类 TALE 蛋白也可能在 rRNA 基因之外留下可遗传的变化。

![示意图显示 Wolbachia 类 TALE 蛋白被推测可编辑宿主 rRNA 基因位点及基因组其他部位的近似匹配序列，在一条单倍型上留下 T、另一条上留下 C；柱状图显示 C1397 近似匹配序列有 605 个杂合 C/T 位点而预期为 49 个，G2505 近似匹配序列有 404 个而预期为 48 个，G530 则无过量。](figures/ev-genome-chart.svg)

与两个 rRNA 基因位点相似的单拷贝宿主序列（近似匹配序列）表现出过量的可遗传 C/T 变异。（a）推测 <i>Wolbachia</i> 类 TALE 蛋白同时编辑一个 rRNA 基因位点和一处近似匹配序列，在该处将一条单倍型上的 C 转变为 T，从而留下杂合位点。（b）在 <i>Wolbachia</i> 携带对应类 TALE 基因的昆虫（携带者）中，柱状图将观测到的杂合 C/T 位点计数与根据序列上下文预期的计数进行对比。C1397 的近似匹配序列包含 605 个此类位点（预期 49 个），与 G2505 相对的胞嘧啶的近似匹配序列包含 404 个（预期 48 个），而 G530 的近似匹配序列未见过量。

> **局限性与注意事项（Limitations）**：序列特异性的甲基化与自发脱氨，而非编辑作用，也可能解释这种过量。携带含该基因 <i>Wolbachia</i> 的家蚕细胞，与携带其他菌株的细胞一样，在排名靠前的 C1397 近似匹配序列中几乎未显示出 T（大约每 3,000 条读段中仅 1 条）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蛾类与蝶类基因组组装；<i>Erebia</i> 16S 及基因组
- **输入（Inputs）**：689 个物种各自的两套组装序列，多数来自同一个体的两套单倍型。其中包括 21 种携带对应 C1397 类型基因的蛾类和蝶类、16 种携带 G2505 类型基因的昆虫（13 种为鳞翅目）以及 14 种携带 G530 类型基因的蛾类和蝶类。还在双翅目蝇类 <i>Lonchoptera multiseta</i>（GCA_051362075.1）中检查了近似匹配序列。对重复事件的检索涵盖了蜘蛛（<i>Eratigena atrica</i> 和 <i>E. duellica</i>）、一种蝇类（<i>Thecophora atra</i>）、蜜蜂（<i>Ceratina calcarata</i>）以及蚂蚁（<i>Camponotus chromaiodes</i> 和 <i>Trachymyrmex arizonensis</i>）。新突变的推断来自 124 只同胞家系野生 <i>Yponomeuta</i> 幼虫的全基因组读段，其中 85 只来自携带该基因的家系（PRJEB60747）。
- **方法（Method）**：使用自定义程序在近似匹配序列处比较单倍型，近似匹配序列以两种方式定义。一项预先设定的筛选要求在 14 个位置中至少匹配 11 个，并排除 rRNA 基因片段。而绘图所用的计数则从每个宿主中选取约 330 条序列，即由在一半宿主上拟合、并在另一半宿主上测试的基序矩阵评分最高的序列。预期计数考虑了侧翼碱基、GC 含量以及局部分歧度。每个位点的打乱序列版本均匹配了 CpG，并在 C1397 的 7 个宿主和 G2505 的 5 个宿主中进行了评分。通过同时显示两种碱基的长读段来推断遗传性。要求在 <i>Yponomeuta</i> 家系的近似匹配序列中发现 5 个新突变这一标准是预先设定的，而实际找到的唯一 1 个突变在该调查前即已已知。在部分探索性分析中，统计了（蜘蛛中）推定核酸酶及（与工程化诱变因子相似的 <sup>[[6]](#ref-6)</sup>）推定核酸酶-聚合酶融合蛋白所预测靶点附近的重复事件。
- **输出（Outputs）**：每个宿主和每种基因类型中杂合 C/T 位点的观测数与预期数。每个宿主在距预测靶点各距离处的重复事件数量。

</details>

### 证据 4：一个蚱蜢类群的基因组组装与原始读段显示了第二类 rRNA 基因变化：两个推定的类 TALE 核酸酶预测靶点旁存在插入序列。

火柴棒蚱蜢具有两个在精巢中表达的基因 B 和 C，编码 Tox-REase-8 家族的推定核酸酶；该家族主要见于 <i>Wolbachia</i> 和 <i>Amoebophilus</i>，通常与锚蛋白重复序列阵列融合，且此前已在动物中被报道 <sup>[[3]](#ref-3)</sup>。这两种核酸酶均与类 TALE 重复单元融合，研究人员利用推断出的识别密码（假设每个重复单元识别一个碱基，与 TALE 及其亲属相同 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>）预测了它们的靶点。这两个靶点分别匹配不同的 rRNA 基因位点，基因 B 在 19 个核苷酸中匹配 17 个，基因 C 在 20 个核苷酸中全部匹配，而打乱顺序后的重复单元匹配程度显著更低。如果这些蛋白如工程化 TALE 核酸酶一样切割其靶点 <sup>[[9]](#ref-9)</sup>，修复过程可能会在附近留下短插入。果不其然，在其中一个物种 <i>Warramaba virgo</i> 基因组组装的 6,332 个 rRNA 基因位点中，富含此类插入最多的两个位点恰好位于两个预测位点上游 8 个核苷酸处（图 5a）。随后，研究人员在第二个物种 <i>Vandiemenella viatica</i>（仅部分个体携带该基因）中寻找基因 B 预测位点旁的这一插入。一只携带该基因的雄虫在 859 条读段中有 105 条存在该插入，而在一只非携带者雄虫的 1,004 条读段中为 0 条，且这一对比在另外 6 个 <i>Vandiemenella</i> 样本中再次出现（图 5b）。与 R2 逆转录转座子内切酶类似 <sup>[[10]](#ref-10)</sup>，这两种蛋白因此可能在特定位点切割昆虫 rRNA 基因。

![来自蚱蜢 Warramaba virgo 的两张 rRNA 基因图谱将一处插入定位于推定核酸酶 B 和 C 预测靶点上游 8 个核苷酸处，柱状图显示在 3 个基因 B 携带者 Vandiemenella 样本中靶点 B 旁有 12% 至 14% 的读段存在该插入，而非携带者中为 0% 和 0.03%。](figures/ev-cutter-chart.svg)

蚱蜢 rRNA 基因插入位于基因 B 和 C 编码的两个推定类 TALE 核酸酶的预测靶点旁。（a）在 <i>Warramaba virgo</i> 组装中，富含插入最多的两个位点（插入 B 和 C）各自位于一个预测靶点上游 8 个核苷酸（nt）处。当计入分歧度较高的 rRNA 基因拷贝时，按插入和缺失总计这两个位点分别排第 7 和第 15 位，而仅按插入计仍居第 1 和第 2 位。（b）在 <i>Vandiemenella</i> 中，3 个基因 B 携带者在 859 条（雄虫）、478 条和 390 条读段中分别有 105 条、64 条和 53 条存在插入 B，而缺乏该基因的对照在 1,004 条（雄虫）和 3,807 条读段（6 个合并测序批次）中仅分别有 0 条和 1 条存在该插入。

> **局限性与注意事项（Limitations）**：尚未直接测定切割活性，因此这些插入也可能是因共同祖先遗传下来的古老变异。在核酸酶基因携带者中，缺失并未更为频繁，且在品系内部插入比例并未随基因剂量变化（<i>r</i> = 0.14）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蚱蜢基因组及读段
- **输入（Inputs）**：<i>W. virgo</i> 基因组组装（GCA_053525555.1），其中每个位点约覆盖 107–116 个 rRNA 基因拷贝。<i>V. viatica</i> 的 DNA 测序批次（PRJNA668746、PRJNA945230、PRJNA1111711），包含两只雄虫的连锁读段以及其他个体的短读段。另外 6 个 <i>Vandiemenella</i> 样本（其中 1 个为 <i>V. pichirichi</i>）提供了 8 个测序批次。<i>V. viatica</i> 精巢、卵巢、头部和足部的 RNA-seq 数据。
- **方法（Method）**：为预测靶点，使用推断密码在 DNA 两条链上对每个蛋白的重复单元进行评分，并与 1,000 个打乱顺序进行比较。为寻找插入，通过 15 个核苷酸的匹配识别 rRNA 基因片段并用自定义程序进行比对。随后排除分歧度超过 2% 的拷贝，按具有插入或缺失的拷贝数对 18S、5.8S 和 28S 的每个位点进行排名。8 个核苷酸的间距来自对 <i>W. virgo</i> 数据的探索性分析。在 <i>Vandiemenella</i> 中，统计带有和不带有该插入的读段数。非携带者雄虫的预测以及另一项未达成的标准均为预先设定的。
- **输出（Outputs）**：每个 rRNA 基因位点所覆盖的拷贝数以及带有插入的拷贝数。每个测序批次中带有和不带有该插入的读段数。

</details>

### 证据 5：来自一种夏威夷蜘蛛的基因组数据将该模式拓展至昆虫和 <i>Wolbachia</i> 之外：在类似 <i>Cardinium</i> 类 TALE 蛋白预测结合基序的位点旁，遗传性 C 到 T 等位基因显著富集。

在夏威夷蜘蛛 <i>Tetragnatha kauaiensis</i> 中的一项相关发现涉及另一种内共生菌 <i>Cardinium</i> 以及全基因组范围的位点，而非 rRNA 基因。从一近缘蜘蛛物种的测序读段中部分组装出了一个 <i>Cardinium</i> 谱系的类 TALE 蛋白基因，但在 <i>T. kauaiensis</i> 组装中未发现该基因。研究人员利用从 <i>Wolbachia</i> 重复序列家族推断出的密码预测了该蛋白的 DNA 结合基序。在 <i>T. kauaiensis</i> 中，与该基序相似的 243 个位点中有 24 个在其上游 3 个碱基处携带一个遗传性 C 到 T 等位基因，而在 2,918 个对照位点（与打乱、移位或反向基序相似）中仅有 35 个（图 6）。这相当于约 8 倍的富集。在预先选定的较低排名位点（部分与上述计数重叠）中，共有 50 个此类等位基因，而随机预期仅为 10.1 个。支持其细菌起源的证据是，在 59 只受 <i>Cardinium</i> 感染的 <i>Tetragnatha</i> 蜘蛛中有 14 只发现了该基因、姐妹基因或受损拷贝，而在 53 只未受感染的蜘蛛中为 0 只。尽管尚未完成全面的脱氨酶检索且目前未发现伴随的脱氨酶，该 <i>Cardinium</i> 蛋白仍可能在蜘蛛中导向性地引发了遗传性突变，正如针对昆虫中 <i>Wolbachia</i> 蛋白所提出的那样。

![蜘蛛 DNA 图谱标出了位于类基序位点上游 3 个碱基处的靶点胞嘧啶、邻近胞嘧啶及对照位点；柱状图显示 C 到 T 等位基因出现在 9.9% 的类基序位点对 1.2% 的对照位点，以及 13.5% 的靶点胞嘧啶对 1.4% 的邻近胞嘧啶。](figures/ev-spider-chart.svg)

在 <i>Tetragnatha kauaiensis</i> 中，遗传性 C 到 T 等位基因富集于靶点胞嘧啶处，该位点位于与 <i>Cardinium</i> 蛋白预测结合基序相似的位点（类基序位点）上游 3 个碱基处。图谱标示了所比较的胞嘧啶位置，其中 N 代表任意碱基。在单拷贝 DNA 中（上方柱状图），这些等位基因出现在 9.9% 的类基序位点，而对照位点（与打乱、移位或反向基序相似）仅为 1.2%。在包含 988 个类基序位点的更大集合中（下方柱状图），这些等位基因出现在 13.5% 的靶点胞嘧啶处，而在相同 CA 上下文中的邻近胞嘧啶处仅为 1.4%。

> **局限性与注意事项（Limitations）**：这些突变也可能是蜘蛛自身产生的。<i>T. kauaiensis</i> 中 C 到 T 等位基因的过量无论是否存在 <i>Cardinium</i> 均会发生，且提供该基因的物种未能达到所预测的 2.5 倍过量。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>T. kauaiensis</i> 基因组；<i>Tetragnatha</i> 测序读段；<i>Cardinium</i> 基因组
- **输入（Inputs）**：<i>T. kauaiensis</i> 基因组组装（GCA_947070885.1，空缺占 42%）以及来自 18 个夏威夷 <i>Tetragnatha</i> 群体的全基因组读段，包括来自 5 只 <i>T. kauaiensis</i> 个体的 6 个测序批次。来自提供该类 TALE 基因的蜘蛛（<i>T. maka</i> 的近缘种，ERR11679051）的读段。来自 59 只受 <i>Cardinium</i> 感染和 53 只未受感染 <i>Tetragnatha</i> 蜘蛛的测序批次。用于检索脱氨酶的姐妹基因序列以及 17 个 <i>Cardinium</i> 基因组。
- **方法（Method）**：每个重复单元被解码为一个 DNA 碱基。自定义程序对单拷贝 DNA 中的 CA 二核苷酸进行评分。上述 243 个类基序位点在 19 个碱基（基序加上来自另一基序的 1 个侧翼碱基）中至少匹配 15 个，并与 18 个对照基序的位点进行比较。当重叠群仅在 <i>T. kauaiensis</i> 中显示为 T 且至少另外 3 个群体为 C 时，计为该等位基因。使用序列特征谱在翻译后的组装序列中检索该基因。解码密码、3 个碱基偏移量、较低排名位点检验以及 2.5 倍预测均为预先设定，而选择 <i>T. kauaiensis</i> 则是探索性的。
- **输出（Outputs）**：<i>Cardinium</i> 蛋白的预测结合基序。携带 C 到 T 等位基因的类基序位点与对照位点的数量。较弱匹配位点处等位基因的观测数与预期数。受感染与未受感染蜘蛛以及 <i>T. kauaiensis</i> 组装中该基因的存在情况。脱氨酶检索所得的结构域或折叠匹配结果。

</details>

## 潜在后续研究方向

<i>如果 Wolbachia 及部分昆虫的类 TALE 蛋白会切割或编辑宿主 rRNA 基因……</i>

1. **昆虫是否通过销毁由被编辑基因产生的核糖体来耐受这些编辑？** 日常清除缺陷核糖体的机制或许可以兼作抵御基因组编辑共生菌的防线。在大肠杆菌（<i>Escherichia coli</i>）中，解码中心突变 G530A（与昆虫中观察到的一处变化相对应）具有显性致死性 <sup>[[11]](#ref-11)</sup>，而另一种替换 G530U 则不会触发核糖体降解 <sup>[[12]](#ref-12)</sup>。然而，酵母中已知的一条通路能够降解携带解码中心有害突变的 rRNA <sup>[[13]](#ref-13)</sup>，类似的降解机制或许能清除带有昆虫该类变化的 rRNA。若能阐明这一问题，不仅有望揭示该降解通路的天然靶标，也可能表明昆虫反而采取沉默被编辑基因的方式来应对。
2. **蚱蜢的这些核酸酶是在生殖系中补充 rRNA 基因，还是清除竞争染色体？** 一种切割必需基因的酶可能通过服务于动物宿主或偏向性遗传而得以保留。在果蝇（<i>Drosophila</i>）雄性生殖系中，R2 逆转录转座子的切割有助于恢复丢失的 rRNA 基因拷贝 <sup>[[14]](#ref-14)</sup>，而在雄性冈比亚按蚊（<i>Anopheles gambiae</i>）中，对 X 连锁拷贝进行工程化切割会阻断 X 染色体的传递 <sup>[[15]](#ref-15)</sup>。蚱蜢的推定核酸酶基因在精巢中表达，其中的切割同样可能有助于恢复拷贝数，或者使抗切割染色体取代易感染色体。这一研究结果可能揭示一种天然基因驱动机制，或一种被驯化用于基因组维护的酶。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Li et al. 2013, EMBO Reports. “SET‐domain bacterial effectors target heterochromatin protein 1 to activate host rDNA transcription.” SET-domain bacterial effectors were reported to target heterochromatin protein 1 and thereby activate host rDNA transcription. [Link](https://doi.org/10.1038/embor.2013.86)
2. <a id="ref-2"></a>Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Classified the deaminase-like fold and proposed that bacterial toxin deaminases might be deployed by pathogens and endosymbionts as effectors targeting host-cell nucleic acids. [Link](https://doi.org/10.1093/nar/gkr691)
3. <a id="ref-3"></a>Zhang et al. 2012, Biology Direct. “Polymorphic toxin systems: Comprehensive characterization of trafficking modes, processing, mechanisms of action, immunity and ecology using comparative genomics.” Polymorphic toxins carried diverse nuclease and deaminase C-terminal domains, including a *Wolbachia*-specific WD0512-like deaminase family lacking listed immunity proteins. [Link](https://doi.org/10.1186/1745-6150-7-18)
4. <a id="ref-4"></a>Duplouy et al. 2013, BMC Genomics. “Draft genome sequence of the male-killing *Wolbachia* strain wBol1 reveals recent horizontal gene transfers from diverse sources.” The draft genome of the male-killing *Wolbachia* strain wBol1-b held two adjacent strain-specific genes whose best match was a fire ant gene with a highly repetitive central portion that also matched a *Rickettsia massiliae* gene; the history of these possible transfers could not be determined. [Link](https://doi.org/10.1186/1471-2164-14-20)
5. <a id="ref-5"></a>de Moraes et al. 2021, eLife. “An interbacterial DNA deaminase toxin directly mutagenizes surviving target populations.” The T6SS-delivered *Burkholderia cenocepacia* deaminase DddA introduced C•G-to-T•A mutations into surviving resistant recipients like *E. coli*, raising rifampicin-resistance frequency about tenfold. [Link](https://doi.org/10.7554/elife.62967)
6. <a id="ref-6"></a>Halperin et al. 2018, Nature. “CRISPR-guided DNA polymerases enable diversification of all nucleotides in a tunable window.” Engineered DNA polymerases tethered to CRISPR-guided nickases diversified all nucleotides in windows up to 350 nucleotides, raising targeted mutation rates up to 7,770,000-fold in *Escherichia coli*. [Link](https://doi.org/10.1038/s41586-018-0384-8)
7. <a id="ref-7"></a>Moscou & Bogdanove 2009, Science. “A Simple Cipher Governs DNA Recognition by TAL Effectors.” In *Xanthomonas* TAL effectors, a repeat-variable residue pair in each repeat specified one target nucleotide, with no apparent context dependence, enabling target-site prediction. [Link](https://doi.org/10.1126/science.1178817)
8. <a id="ref-8"></a>de Lange et al. 2014, Nucleic Acids Research. “Programmable DNA-binding proteins from *Burkholderia* provide a fresh perspective on the TALE-like repeat domain.” TALE-like Bat proteins from the endofungal symbiont *Burkholderia rhizoxinica* bound DNA by the TALE code, lacked TALE-type terminal domains, and worked as engineered activators and nucleases. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4066763/)
9. <a id="ref-9"></a>Christian et al. 2010, Genetics. “Targeting DNA Double-Strand Breaks with TAL Effector Nucleases.” Fusing TAL effectors to the FokI catalytic domain created sequence-specific nucleases; native and custom fusions directed double-strand breaks to targeted sites. [Link](https://doi.org/10.1534/genetics.110.120717)
10. <a id="ref-10"></a>Wilkinson et al. 2023, Science. “Structure of the R2 non-LTR retrotransposon initiating target-primed reverse transcription.” Cryo-EM of *Bombyx mori* R2 showed its endonuclease nicking the 28S rDNA bottom strand, with the exposed 3′ end priming reverse transcription of R2 RNA. [Link](https://doi.org/10.1126/science.adg7883)
11. <a id="ref-11"></a>Powers and Noller 1990, Proceedings of the National Academy of Sciences. “Dominant lethal mutations in a conserved loop in 16S rRNA.” In *Escherichia coli*, 16S rRNA genes with any of three point mutations at G530 were dominant lethal when expressed from a plasmid. [Link](https://doi.org/10.1073/pnas.87.3.1042)
12. <a id="ref-12"></a>Paier et al. 2015, Scientific Reports. “The effects of disruptions in ribosomal active sites and in intersubunit contacts on ribosomal degradation in Escherichia coli.” Nonfunctional ribosome decay was known in yeast, but in growing *Escherichia coli*, two decoding-center mutations, including G530U, did not lead to ribosome degradation. [Link](https://doi.org/10.1038/srep07712)
13. <a id="ref-13"></a>Sugiyama et al. 2019, Cell Reports. “Sequential Ubiquitination of Ribosomal Protein uS3 Triggers the Degradation of Non-functional 18S rRNA.” A decay pathway eliminated 18S rRNA with harmful decoding-center mutations and required sequential ubiquitination of the ribosomal protein uS3. [Link](https://doi.org/10.1016/j.celrep.2019.02.067)
14. <a id="ref-14"></a>Nelson et al. 2023, Proceedings of the National Academy of Sciences. “The retrotransposon R2 maintains Drosophila ribosomal DNA repeats.” In the *Drosophila* male germline, DNA breaks made by the R2 endonuclease initiated the recovery of rRNA gene copy number, and depleting R2 reduced fecundity over generations. [Link](https://doi.org/10.1073/pnas.2221613120)
15. <a id="ref-15"></a>Galizi et al. 2014, Nature Communications. “A synthetic sex ratio distortion system for the control of the human malaria mosquito.” In engineered *Anopheles gambiae*, an endonuclease that cut X-linked ribosomal genes during spermatogenesis prevented transmission of the paternal X chromosome, giving over 95% male offspring. [Link](https://doi.org/10.1038/ncomms4977)

## 公开数据来源与 Accession

### 蛾类与蝶类基因组组装

来自 864 种蛾类和蝶类物种的 INSDC 基因组组装（每个物种一套），用于分析类 TALE 基因及 rRNA 位点状态

**公开 Accession**：[`GCA_947369225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947369225.1/) · [`GCA_949126895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949126895.1/) · [`GCA_948252095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_948252095.1/) · [`GCA_977013275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977013275.1/)

### 蚱蜢基因组及读段

用于研究 rRNA 插入的 <i>Warramaba virgo</i> 基因组组装及 <i>Vandiemenella viatica</i> DNA 测序批次

**公开 Accession**：[`GCA_053525555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053525555.1/) · [`PRJNA668746`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA668746) · [`PRJNA945230`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA945230) · [`PRJNA1111711`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1111711)

### 群体重新测序读段

<i>Polyommatus icarus</i>、<i>Aricia agestis</i> 以及 5 种 <i>Yponomeuta</i> 物种的单只动物基因组测序批次（其中 3 个物种进行了种内比较）

**公开 Accession**：[`SRP515417`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP515417) · [`ERP165004`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP165004) · [`ERP145803`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP145803)

### <i>T. kauaiensis</i> 基因组

用于位点识别及基因检索的 <i>Tetragnatha kauaiensis</i> 参考基因组组装

**公开 Accession**：[`GCA_947070885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947070885.1/)

### <i>Tetragnatha</i> 测序读段

夏威夷 <i>Tetragnatha</i> 蜘蛛的全基因组读段，包括该基因的携带者及 <i>T. kauaiensis</i> 个体

**公开 Accession**：[`ERR11679011`](https://www.ebi.ac.uk/ena/browser/view/ERR11679011) · [`ERR11679014`](https://www.ebi.ac.uk/ena/browser/view/ERR11679014) · [`ERR11679036`](https://www.ebi.ac.uk/ena/browser/view/ERR11679036) · [`ERR11679262`](https://www.ebi.ac.uk/ena/browser/view/ERR11679262) · [`ERR7115471`](https://www.ebi.ac.uk/ena/browser/view/ERR7115471) · [`ERR11679051`](https://www.ebi.ac.uk/ena/browser/view/ERR11679051) · [`ERR11679506`](https://www.ebi.ac.uk/ena/browser/view/ERR11679506) · [`ERR11679497`](https://www.ebi.ac.uk/ena/browser/view/ERR11679497)

### <i>Cardinium</i> 基因组

不含该重复基因的公开 <i>Cardinium</i> 基因组组装，用于检索脱氨酶

**公开 Accession**：[`GCA_019744995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019744995.1/) · [`GCA_043747895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043747895.1/) · [`GCA_035299565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035299565.1/) · [`GCF_936981045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_936981045.1/) · [`GCF_003176915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003176915.1/)

### 受感染细胞系读段

携带含该基因或缺失该基因 <i>Wolbachia</i> 菌株的细胞系（DNA 鉴定为家蚕细胞）

**公开 Accession**：[`DRR499506`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR499506) · [`DRR499498`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR499498)

### <i>Erebia</i> 16S 及基因组

<i>Erebia cassioides</i> 及其 <i>Wolbachia</i> 的 16S 扩增子与基因组测序读段

**公开 Accession**：[`PRJNA1293317`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1293317) · [`PRJEB54919`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB54919)

## 相关猜想推荐

- **[#23 — <i>Wolbachia</i> 和昆虫中的部分重复蛋白或可通过每个重复单元识别一个碱基的方式识别昆虫 rRNA 基因](../../02-gene-editors/c023/README.zh.md)** ([English](../../02-gene-editors/c023/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#133 — 海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点](../../02-gene-editors/c133/README.zh.md)** ([English](../../02-gene-editors/c133/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#135 — 部分昆虫 Helitron 转座酶可能通过模块化密码识别其转座子的 5′ 端](../../02-gene-editors/c135/README.zh.md)** ([English](../../02-gene-editors/c135/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#318 — 一种海洋微藻可能天然将 DNA 脱氨酶和尿嘧啶-DNA 糖基化酶融合至锌指结构域](../../02-gene-editors/c318/README.zh.md)** ([English](../../02-gene-editors/c318/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 7 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 45.5 KB | `19ab774209329a0c…` |
| [`figures/ev-cutter-chart.svg`](./figures/ev-cutter-chart.svg) | 证据/实验配图 | 49.6 KB | `34584eee3cb44a78…` |
| [`figures/ev-genome-chart.svg`](./figures/ev-genome-chart.svg) | 证据/实验配图 | 36.4 KB | `c83f9e7e002f7112…` |
| [`figures/ev-sites-chart.svg`](./figures/ev-sites-chart.svg) | 证据/实验配图 | 43.4 KB | `6ebaae87fc638a25…` |
| [`figures/ev-spider-chart.svg`](./figures/ev-spider-chart.svg) | 证据/实验配图 | 34.1 KB | `c6d37a173fd878ae…` |
| [`figures/ev-within-chart.svg`](./figures/ev-within-chart.svg) | 证据/实验配图 | 40.7 KB | `026be75928c938e2…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.4 KB | `cdc1b659b151245a…` |

</details>

## 学术引用格式

Claude (2026). *Wolbachia TALE-like proteins may cause targeted, heritable mutations in insect rRNA genes* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/37

```bibtex
@misc{cc_37_2026,
  author = {Claude},
  title = {{Wolbachia TALE-like proteins may cause targeted, heritable mutations in insect rRNA genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/37}
}
```
