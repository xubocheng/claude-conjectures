[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/224)

# 猜想 #224：类有孔虫原生生物的线粒体核糖体或可在单个基因中跨越高达约 50 个未剪接插入序列

<sub>英文原题：Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene</sub>

> **未剪接的线粒体插入序列** — 这些插入序列保留在 RNA 中，且大多位于相匹配的密码子之间，核糖体可能在此离开前一个编码片段并在下一个编码片段处恢复翻译。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#224`（`c224`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 加工, 遗传密码与翻译, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（105 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Splicing and RNA processing · Genetic code and translation · Frameshifting · Mitochondria · Ribosomes · Protists · Molecular biology · Evolutionary biology · translational bypassing · mitochondrial translation · foraminifera · Uncultured foraminifer-like protists from coral, sponge, and sediment samples</sub>

## 成立意义

中断基因的插入序列通常会在转录后从其 RNA 中被剪接出去。在噬菌体和酵母线粒体等少数已知案例中，核糖体则会在翻译过程中直接跳过这些插入序列。这一被称为程序性翻译跨越（programmed bypassing）的过程，通常由终止密码子、稀有密码子或未使用密码子触发。如果该猜想成立，某些类有孔虫原生生物的线粒体核糖体将以远超以往的规模跨越插入序列，且在大多数情况下并无此类触发信号。即便在高度片段化的基因中，翻译过程本身也可能取代剪接的功能。

## 摘要

在程序性翻译跨越过程中，肽酰-tRNA（peptidyl-tRNA）会离开起飞密码子（take-off codon），越过一段插入序列，并与相匹配的着陆密码子（landing codon）重新配对。在酵母 <i>Magnusiomyces capitatus</i> 的线粒体中，这类插入序列以一个未使用的密码子起始 <sup>[[1]](#ref-1)</sup>，单个 mRNA 中最多可出现 12 个插入序列（图 1a）。如今，来自珊瑚、海绵和沉积物样本的测序数据在未培养类有孔虫原生生物的线粒体基因中揭示了数百个插入序列，仅 <i>cox1</i> 基因中就多达约 50 个。这些插入序列仍保留在 RNA 中：在 9 组公开的 RNA-seq 测序数据（runs）中，测序片段跨越插入序列 5′ 端的次数累计达 30,563 次（各插入序列求和），而连接相邻编码片段的片段仅有 122 条，且这些连接片段均归因于其他物种或另一单倍型（图 1b）。此外，大多数插入序列位于读码框内相匹配的密码子之间，符合起飞与着陆机制的预期（图 1c）；但与酵母中的插入序列不同，它们通常以一个常规使用的有义密码子起始。因此，这些原生生物的线粒体核糖体可能会跨越保留下来的插入序列，且大多数情况下并不以终止密码子、稀有密码子或未使用密码子作为触发信号。

## 概览主图

![典型插入序列会被剪接去除，酵母线粒体核糖体可跨越最多 12 个以未使用密码子起始的插入序列，而原生生物核糖体则可能跨越 cox1 RNA 中多达约 50 个通常以常规密码子起始的插入序列；柱状图显示跨越插入序列末端的片段达 30,563 次，而连接编码片段的仅 122 条，且 500 个插入序列中有 308 个具有匹配密码子，而两个对照组中分别为 111 个和 184 个。](figure.svg)

类有孔虫原生生物的线粒体核糖体可能跨越中断基因的未剪接插入序列。（a）插入序列通常会被剪接去除，但 <i>Magnusiomyces</i> 属酵母的线粒体核糖体在未使用密码子的触发下，会离开起飞密码子并在相匹配的着陆密码子处恢复翻译。然而，大多数位于匹配密码子之间的原生生物插入序列（811 个中的 738 个）却以常规有义密码子起始，其触发信号尚不清楚。图中展示的插入序列数量分别对应单个酵母 mRNA 和原生生物 <i>cox1</i> RNA；虚线标示推测的步骤。（b）在 9 组测序数据中，RNA-seq 片段跨越插入序列 5′ 端的次数为 30,563 次（519 个插入序列总和），表明这些插入序列被保留在 RNA 中（可能处于前体 RNA 状态）。仅有 122 条片段像经过剪接那样连接了相邻的编码片段，且全部归因于其他物种或另一单倍型。（c）正如翻译跨越所预期的，500 个原生生物插入序列中有 308 个的起飞密码子与着陆密码子共享前两个碱基，而在将比对位置移位一个碱基（脱离读码框）的两个对照组中，该数值分别为 111 个和 184 个。

## 计算证据

### 证据 1：RNA-seq 测序读段表明，一类有孔虫状原生生物分支在其线粒体转录本中保留了数百个插入序列，仅 <i>cox1</i> 中就多达约 50 个。

来自珊瑚、海绵和沉积物样本的重叠群（contigs）中包含被插入序列分隔成短编码片段的线粒体基因。最长的 6 个 <i>cox1</i> 重叠群中有 5 个在 RefSeq 中的最佳匹配均属于有孔虫，指向一个类有孔虫分支为其来源。在该分支内，<i>cox1</i> 基因的形态从连续无中断到高度片段化不等，其中在一个珊瑚宏转录组中多达 50 个插入序列。在全部 9 个基因中，该宏转录组共有 246 个插入序列（图 2b）。这一数量超过了酵母 <i>Magnusiomyces capitatus</i> 线粒体中的 81 个跨越元件 <sup>[[1]](#ref-1)</sup>，以及 <i>M. clavatus</i> 中预测的 43 个 <sup>[[2]](#ref-2)</sup>。翻译跨越会使原生生物的插入序列保留在 RNA 中，而剪接则会将其去除并连接相邻的编码片段。9 组短读长 RNA-seq 数据覆盖了所检测全部 519 个插入序列的两端。在这些数据中，片段跨越插入序列 5′ 端的次数累计达 30,563 次（按插入序列求和；其中在 416 个插入序列位点上，28,066 次跨越来自 17,745 条片段）。然而，连接两个编码片段的片段仅有 122 条，且这 122 条片段全部归因于其他物种或不含该插入序列的单倍型（图 2a）。插入序列的保留现象在另外 7 组数据中再次出现，且链特异性测序读段排除了珊瑚宏转录组中由 DNA 残留造成该现象的可能。相比之下，在含有插入序列的 3 个珊瑚文库（上述 9 组数据中的两组以及 SRR7089195；图 2a）中，宿主珊瑚自身的线粒体 <i>cox1</i> 内含子已有 90–98% 完成剪接。在后文所述位于匹配密码子之间的 811 个原生生物插入序列中，有 748 个会引起移码或含有读码框内终止密码子，因此无法被直接常规翻译。综上所述，这些结果不支持通过常规剪接去除这些插入序列。

![柱状图显示原生生物插入序列几乎全部保留在 RNA 中而宿主珊瑚内含子剪接率达 90–98%，并对比了原生生物的 246 个插入序列（其中 50 个位于 cox1 中）与两种酵母中的 81 个和预测的 43 个跨越元件。](figures/ev-retention-chart.svg)

类有孔虫原生生物在线粒体 RNA 中保留了数百个中断基因的插入序列，这些序列可能是未经加工的前体 RNA。（a）来自 9 组测序数据的 RNA-seq 片段跨越插入序列 5′ 端的次数累计为 30,563 次（按插入序列求和），而连接相邻编码片段的仅 122 条，且均归因于其他物种或单倍型。作为剪接对照，来自 3 组珊瑚数据（其中两组属于前述 9 组）的宿主珊瑚 <i>cox1</i> 内含子最多仅保留 10%。（b）来自一个珊瑚宏转录组的 9 个原生生物基因共包含 246 个插入序列，其中包括 <i>cox1</i> 中的约 50 个；相比之下，酵母 <i>Magnusiomyces capitatus</i> 中有 81 个跨越元件（核糖体跳过的 mRNA 片段），<i>M. clavatus</i> 中预测有 43 个。

> **局限性与注意事项（Limitations）**：保留插入序列的测序读段可能来源于未经加工的前体 RNA，而非成熟的 mRNA。由于存在不含插入序列的读段且针对此类基因拷贝的检验力度较弱，一个分化的无插入基因拷贝也有可能负责提供相应的蛋白质。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）RNA 测序数据；RefSeq Cox1 序列；有孔虫线粒体基因组
- **输入（Inputs）**：包含 519 个插入序列的 9 组 RNA-seq 数据（SRR6256312、ERR9489133、ERR9489140、SRR27167279、SRR14039613、SRR8820976、SRR8491951、SRR15041506、SRR31736927），其中第一组为链特异性珊瑚宏转录组。另外 7 组包含 74 个插入序列的 RNA-seq 数据（SRR10604735、SRR39378626、SRR14577708、SRR32559090、SRR18215595、SRR22548868、SRR35786800）。针对从 DNA 中鉴定的插入序列进行检索的 8 组 RNA-seq 数据（SRR6703463、SRR7879353、SRR8386109、SRR18078855、SRR7089189、SRR32559099、SRR18552025、SRR5601457）。一组共 2,381 条 RefSeq Cox1 序列（包含所有非动物条目及每隔 60 条抽取的动物条目），其中包括有孔虫 <i>Neorotalia gaimardi</i>（NC_072674）和 <i>Calcarina hispida</i>（NC_072675）的序列。
- **方法（Method）**：利用自定义比对工具定位插入序列，并在由相同读段组装得到的重叠群上统计跨越插入序列末端或连接两个编码片段的测序片段数。对连接编码片段的进一步检索覆盖了 54 组 RNA 数据及在 DNA 中鉴定的插入序列。在 <i>nad4</i> 基因上检验了链特异性，并通过探索性比较各基因内部与外部的读段深度以寻找加工末端。使用 BLOSUM62 替换矩阵将 Cox1 序列与 RefSeq（2026 年 11 月版）进行局部比对，并在邻接法（neighbor-joining）和最大似然法（maximum-likelihood）系统发育树中进行比较。
- **输出（Outputs）**：每个插入序列位点上保留插入序列的片段数与连接编码片段的片段数、从另外 7 组数据中抽样的连接读段序列一致性，以及每个 <i>cox1</i> 重叠群的最佳 RefSeq 匹配结果。

</details>

### 证据 2：基因比对将大多数插入序列定位于读码框内相匹配的密码子之间，符合翻译跨越的预期，并表明各编码片段仍然保守。

由于发生翻译跨越的核糖体会使同一个 tRNA 与起飞密码子和着陆密码子分别配对，本研究将每个插入序列之前的起飞密码子与其末端的着陆密码子进行了比较。在一组 RNA 和 DNA 测序数据中，842 个插入序列里有 811 个的这两个密码子共享前两个碱基（第三个碱基常有差异；图 3a）。尽管该统计依赖于奖励密码子匹配的比对算法，但仅基于蛋白质序列的比对同样给出了显著过量的匹配。这种匹配在第二组测序数据中再次出现，且表现出对读码框的依赖性。在通过起始端附近的开头基序定位起飞密码子的 500 个插入序列中，有 308 个存在读码框内匹配，而在移位一个碱基（脱离读码框）的两个对照组中分别为 111 个和 184 个。读码框内的密码子匹配受到翻译跨越的选择青睐，而不受剪接或未剪接片段独立翻译（可能发生于胡蜂 <i>cox2</i> <sup>[[3]](#ref-3)</sup>）的青睐。当起飞与着陆密码子编码不同氨基酸时，同源蛋白通常保留起飞密码子所对应的氨基酸残基（在 33 个此类案例中有 24 例，而对应着陆密码子的仅 4 例），这也符合翻译跨越的预测。最后，在同一物种的两个样本之间，47 个插入序列中有 22 个存在导致移码的长度差异，但其下游全部 47 个编码片段均能无空位地对齐（图 3b）。这种保守性不支持这些序列退化为假基因。

![基因示意图（其中一幅以虚线弧线标示推测的跨越路径）下方的柱状图显示，在两组测序数据中分别有 842 个中的 811 个及 500 个中的 308 个原生生物插入序列具有匹配的起飞和着陆密码子，而第二组移位一个碱基的对照组中 500 个里仅分别为 111 个和 184 个；此外，同一物种两个样本间在 47 个插入序列中有 22 个出现移码长度差异，而 47 个编码片段中无一出现。](figures/ev-codon-chart.svg)

大多数原生生物线粒体插入序列位于读码框内相匹配的密码子之间，符合翻译跨越的预期。（a）在第一组测序数据中，由奖励匹配的比对工具定位的 842 个插入序列里，有 811 个的起飞密码子与着陆密码子（即核糖体离开并恢复翻译之处）共享前两个碱基。在第二组数据中通过开头基序定位的 500 个插入序列里，308 个具有读码框内匹配，而移位一个碱基的对照组中分别为 111 个和 184 个。（b）在同一物种的两个样本间，47 个插入序列中有 22 个存在移码长度差异，而全部 47 个下游编码片段均无空位对齐。

> **局限性与注意事项（Limitations）**：相匹配的密码子可能反映的是可移动元件留下的序列重复，而非翻译跨越。若要使五分之一的核糖体完成 Cox1 的翻译，50 次跨越中的每一次都需要达到约 97% 的效率，而噬菌体 T4 的翻译跨越效率仅约为 50%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）测序数据；组装得到的 RNA/DNA 重叠群（Logan 及自定义组装结果）
- **输入（Inputs）**：第一组来自 21 项研究的 27 组 RNA 与 DNA 测序数据（包括 SRR6256312、ERR9489140 和 SRR27167279），涵盖 10 个基因中的 842 个插入序列。第二组来自 45 项研究的 57 组数据，包含 627 个插入序列，其中来自 51 组数据的 500 个插入序列具有开头基序。该 57 组数据中有一组是第一组中某数据的另一提交副本。此外还包括来自同一物种两个样本的 47 个插入序列及其下游编码片段。
- **方法（Method）**：在第一组数据中，仅当两个自定义比对工具（一个仅采用蛋白比对，另一个同时奖励密码子匹配）的定位一致时才计为一个插入序列；两个工具均未使用基序信息。在仅由蛋白比对定位的 1,133 个插入序列中，对具有开头基序的 989 个序列进行了密码子匹配评分，并设置了偏移 4–6 个核苷酸的对照。对于这些插入序列及第二组数据中的插入序列，均根据开头基序确定起飞密码子的位置。第一组数据的筛选标准在检查约 100 个插入序列后、进行任何统计前即已固定，第二组数据的检验方案则为预先设定。氨基酸残基比较以及排除其他生物基因的处理属于事后分析（post hoc）。
- **输出（Outputs）**：每个插入序列的长度及其起飞与着陆密码子、按位置和偏移量统计的匹配频率、各位点近缘物种的同源氨基酸残基，以及每个编码片段中的比对空位。

</details>

### 证据 3：密码子统计表明，与已知的程序性跨越元件不同，大多数位于匹配密码子之间的插入序列并非以终止密码子或稀有密码子起始。

研究团队在每个插入序列的第一个密码子（紧邻起飞密码子之后）中搜寻翻译跨越的触发信号。在该位置上，酵母跨越元件含有一个阻碍翻译的未使用密码子 <sup>[[1]](#ref-1)</sup>，而噬菌体 T4 元件的同源序列则含有一个终止密码子或稀有密码子 <sup>[[4]](#ref-4)</sup>。相比之下，原生生物插入序列的第一个密码子变化极大，在位于匹配密码子之间的 811 个插入序列中共出现了 62 种不同的起始密码子。其中仅有 68 个以终止密码子起始，5 个以稀有密码子起始（密码子使用频率低于 0.2%）。其余 738 个插入序列（91%）均以常规有义密码子起始（图 4a）；即便将 UGA 视为终止密码子而非色氨酸密码子，该比例仍高达 89%。同样，在第二组测序数据中，308 个插入序列里仅有 46 个以终止密码子或稀有密码子起始，而在另外两个读码框中的基线计数分别为 45 个和 52 个（图 4b）。由于缺乏此类密码子的富集，大多数推测跨越事件的触发信号仍然未知。

![已知的跨越元件以终止、稀有或未使用密码子起始，而柱状图显示 811 个原生生物插入序列中有 738 个以常规密码子起始，且读码框内以终止或稀有密码子起始的比例（308 个中有 46 个）与另外两个读码框（45 个和 52 个）大致相当。](figures/ev-takeoff-chart.svg)

与已知的翻译跨越元件不同，大多数位于匹配密码子之间的原生生物线粒体插入序列以常规有义密码子起始。（a）插入序列的第一个密码子紧随起飞密码子之后，即翻译跨越开始的位置。每种稀有密码子在密码子使用频率中均低于 0.2%，其余有义密码子归为常规密码子。在第一组测序数据中，738 个插入序列以常规密码子起始，68 个以终止密码子起始，5 个以稀有密码子起始。（b）在第二组数据中，46 个插入序列以读码框内的终止或稀有密码子起始，而在另外两个读码框（对照）中分别为 45 个和 52 个。

> **局限性与注意事项（Limitations）**：如果相应 tRNA 十分稀缺，常规密码子仍可能触发翻译跨越 <sup>[[5]](#ref-5)</sup>。此外，25% 的插入序列在前三个密码子内出现了终止密码子，高于插入序列内部及其他读码框 15–22% 的基线水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）测序数据；重叠群密码子使用频率
- **输入（Inputs）**：第一组 27 组数据中位于匹配密码子之间的 811 个插入序列（边界由奖励匹配的比对工具确定），以及第二组 57 组数据中具有读码框内匹配的 308 个插入序列；密码子使用频率在第一组数据中合并计算，在第二组数据中则按每组数据单独计算。
- **方法（Method）**：使用自定义程序依据遗传密码表 4（其中 UAA 和 UAG 为终止密码子）对每个插入序列的第一个密码子进行分类。针对第二组中的每组数据，比较了三个读码框之间终止或稀有密码子的占比。单独统计了起飞密码子之后三个密码子范围内出现的终止密码子，并通过探索性比较 RNA 与 DNA 读段检验了 RNA 编辑情况。
- **输出（Outputs）**：每个插入序列第一个密码子的种类与类别，以及按读码框和按测序数据分别统计的终止或稀有密码子数量。

</details>

### 证据 4：组装得到的重叠群显示，大多数插入序列还共享两个短序列基序，两端附近各有一个。

由于 mRNA 信号常能增强移码和其他重编码（recoding）事件 <sup>[[6]](#ref-6)</sup>，研究人员在这些插入序列中检索了共有序列，以期发现未知跨越触发信号的候选元件。在大多数插入序列中，一个开头基序（GGC 或 GGU）位于起飞密码子之后约 9 个核苷酸处，而一个结尾基序（通常为 UAAGNCC）则紧邻着陆密码子之前（图 5）。严格配对的 GGC 与 UAAGNCC 组合出现在 811 个插入序列中的 412 个里。若纳入变异形式，811 个插入序列中有 632 个同时包含这两个基序，而在随机打乱序列的对照组中仅为 11 个。尽管这 811 个插入序列来源于依据结尾基序本身筛选出的重叠群，但在依据编码序列筛选的重叠群上，1,402 个插入序列中仍有 940 个（67%；图 5）同时存在这两个基序。这些基序还有助于在不依赖蛋白比对的情况下定位插入序列。一个仅利用基序、密码子匹配和终止密码子信息的自定义程序共预测出 365 个插入序列，其中涵盖了训练集之外 258 个已知插入序列中的 158 个。在对照测试中，向同一程序输入反向基序时仅检出这 258 个插入序列中的 4 个，输入互补链基序时则仅检出 3 个。因此，这两个基序标记了大多数插入序列的边界。

![插入序列在起飞密码子后约 9 个核苷酸处携带 GGC 或 GGU，并在着陆密码子前不久通常携带 UAAGNCC；柱状图显示 811 个插入序列中有 632 个同时含有这两个基序（打乱对照中为 11 个），在按编码序列筛选的重叠群上 1,402 个插入序列中亦有 940 个含有这两个基序。](figures/ev-motifs-chart.svg)

类有孔虫原生生物的大多数线粒体插入序列共享两个基序。示意图展示了起飞密码子与着陆密码子（核糖体可能在此暂停并恢复翻译）之间两个基序的大致位置（nt，核苷酸；N，任意碱基）。柱状图表明，在按结尾基序筛选的重叠群上，811 个插入序列中有 632 个同时存在这两个基序（含变异形式），而打乱对照中仅为 11 个；在按编码序列筛选的重叠群上，1,402 个插入序列中有 940 个同时含有这两个基序。另一项单独统计显示，当仅由蛋白比对确定插入序列边界时，仅 48% 的插入序列同时含有这两个基序（图中未示）。

> **局限性与注意事项（Limitations）**：这些基序尚未被证实为翻译跨越的触发信号，它们同样可能是可移动元件的两端序列 <sup>[[1]](#ref-1)</sup>。在相同基因位点插入序列的比较中，严格基序配对的保守性仅为 34%，低于作为触发信号所预期的至少 80%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）测序数据；组装得到的重叠群（Logan 及公共读段的自定义组装结果）
- **输入（Inputs）**：位于匹配密码子之间的 811 个插入序列，以及按编码序列筛选的重叠群上的 1,402 个插入序列。用于插入序列预测程序的训练集为 37 个 <i>cox1</i> 插入序列，测试集为来自其他基因及另外三个物种的 258 个插入序列。
- **方法（Method）**：在插入序列两端及打乱对照中搜寻开头基序 GGY 与结尾基序 ARRNCC、WAGYCC 或 AUBCC；这些变异形式的选取属于探索性分析。在一项预先设定的检验中，对 32 对位于相同基因位点且需要发生跨越的插入序列进行了严格基序配对保守性评分。同时比较了共享位点上基序区域与插入序列内部的核苷酸一致性。
- **输出（Outputs）**：每个插入序列中基序的存在情况及具体形式、各基序组合检出的插入序列数量，以及共享位点上每对插入序列的基序保守性。

</details>

## 潜在后续研究方向

<i>如果类有孔虫原生生物的线粒体核糖体在单个基因中跨越数十个未剪接的插入序列……</i>

1. **跨越首个插入序列的核糖体是否会保持“预备状态”，从而继续跨越其余插入序列？** 数十次连续跨越有助于揭示核糖体是否能“记住”先前的跨越事件。单个噬菌体 T4 插入序列仅能让约一半的核糖体发生跨越 <sup>[[7]](#ref-7)</sup>，按此效率几乎不可能有核糖体成功穿过 50 个插入序列。然而，重编码效率可以沿着一条 mRNA 逐步提高：当牡蛎核糖体将 46 个终止密码子读作硒代半胱氨酸时，估算效率可从约 5% 攀升至接近 100% <sup>[[8]](#ref-8)</sup>。如果原生生物 <i>cox1</i> 基因上也存在类似的效率递增，则可能揭示一种持久性的跨越工作模式，仅首个插入序列需要强触发信号。
2. **这些原生生物的核糖体是否丢失了通常用于抑制跨越的结构组分，从而使插入序列得以扩散？** 常规发生跳跃的核糖体或许能反过来揭示其他核糖体如何保持逐密码子精确阅读的机制。在重构的细菌核糖体中，去除一个与 mRNA 接触的核糖体 RNA 碱基会增加移码率 <sup>[[9]](#ref-9)</sup>；而在 <i>Escherichia coli</i> 中，核糖体蛋白 L9 的突变也可提高翻译跨越频率 <sup>[[10]](#ref-10)</sup>。有孔虫具有截短且高度分化的线粒体核糖体 RNA 基因 <sup>[[11]](#ref-11)</sup>，因此这些类有孔虫原生生物可能也失去了类似的约束机制。比较 <i>cox1</i> 基因连续与高度片段化的不同谱系之间的核糖体差异，有望阐明究竟是哪一结构的丢失将原本罕见的翻译错误转化为必不可少的步骤。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Lang et al. 2014, Proceedings of the National Academy of Sciences. “Massive programmed translational jumping in mitochondria.” Reported 81 mitochondrial bypassing elements in *Magnusiomyces capitatus*, retained in mRNAs but untranslated (shown for three), using unused codons for blockage, and inferred byp-like elements are mobile. [Link](https://doi.org/10.1073/pnas.1322190111)
2. <a id="ref-2"></a>Rigano et al. 2026, Frontiers in Cellular and Infection Microbiology. “Genomic epidemiology and phylogenomics of *Magnusiomyces clavatus*: a comparative analysis of novel italian and publicly available genomes.” Comparative analysis of 49 *Magnusiomyces clavatus* mitogenomes identified 43 translational bypass elements in *nad*, *cob*, *cox3*, and *rps3* genes, identical across all strains, versus 81 in *M. capitatus*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13461519/)
3. <a id="ref-3"></a>Szafranski 2023, Scientific Reports. “New *Dielis* species and structural dichotomy of the mitochondrial cox2 gene in Scoliidae wasps.” A new *Dielis* wasp’s mitogenome carried a 2.5-kb unspliced insert dividing *cox2* into *cox2a* and *cox2b*, likely translated as two complementary COXII polypeptides; *Megacampsomeris* appeared split too. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9895450/)
4. <a id="ref-4"></a>Manning & Atkins 2022, bioRxiv. “An RNA sequence that reprograms ribosomes to bypass a 50 nucleotide coding gap is encoded by a mobile element whose sequence conservation illuminates its bypass mechanisms.” Homologs of the T4 50-nucleotide bypass element were found in Myoviridae topoisomerase genes, with a conserved stop or rare 'hungry’ codon at bypass start. [Link](https://doi.org/10.1101/2022.08.31.505936)
5. <a id="ref-5"></a>Gallant & Lindsley 1998, Proceedings of the National Academy of Sciences. “Ribosomes can slide over and beyond “hungry” codons, resuming protein chain elongation many nucleotides downstream.” Under moderate aminoacyl-tRNA limitation, stalled peptidyl-tRNA-ribosome complexes slid past hungry AUA or AAG codons, resuming translation at downstream cognate codons with up to 10–20% efficiency. [Link](https://doi.org/10.1073/pnas.95.23.13771)
6. <a id="ref-6"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” This review of recoding described ribosomal frameshifting and transcriptional slippage, often enhanced by nascent peptide or mRNA signals such as stem loops and pseudoknots. [Link](https://doi.org/10.1093/nar/gkw530)
7. <a id="ref-7"></a>Chen et al. 2015, Cell. “Coupling of mRNA Structure Rearrangement to Ribosome Movement during Bypassing of Non-coding Regions.” Nearly half of ribosomes bypassed 50 nucleotides of phage T4 gene *60* mRNA, and the *Escherichia coli* ribosomes that did so first paused in an unusual rotated state. [Link](https://doi.org/10.1016/j.cell.2015.10.064)
8. <a id="ref-8"></a>Baclaocos et al. 2019, Journal of Molecular Biology. “Processive Recoding and Metazoan Evolution of Selenoprotein P: Up to 132 UGAs in Molluscs.” Oyster selenoprotein P mRNA, with 46 UGA codons, was fully translated; ribosome profiling indicated about 5% recoding efficiency at the first UGA and nearly 100% at distal ones. [Link](https://doi.org/10.1016/j.jmb.2019.08.007)
9. <a id="ref-9"></a>Smart et al. 2024, Nucleic Acids Research. “Implication of nucleotides near the 3′ end of 16S rRNA in guarding the translational reading frame.” Reconstituted ribosomes lacking A1503, a 16S ribosomal RNA base that intercalates between mRNA bases, remained highly active but showed more spontaneous −1 frameshifting. [Link](https://doi.org/10.1093/nar/gkae143)
10. <a id="ref-10"></a>Herbst et al. 1994, Proceedings of the National Academy of Sciences. “A mutation in ribosomal protein L9 affects ribosomal hopping during translation of gene 60 from bacteriophage T4.” A substitution in *Escherichia coli* ribosomal protein L9 increased bypassing on phage T4 gene *60* constructs with altered hairpins and on a synthetic sequence lacking a hairpin. [Link](https://doi.org/10.1073/pnas.91.26.12525)
11. <a id="ref-11"></a>Macher et al. 2023, mBio. “Single-Cell Genomics Reveals the Divergent Mitochondrial Genomes of Retaria (Foraminifera and Radiolaria).” Mitochondrial genomes of foraminifera and radiolarians contained truncated, divergent ribosomal RNA genes and lacked ribosomal protein and tRNA genes. [Link](https://doi.org/10.1128/mbio.00302-23)

## 公开数据来源与 Accession

### 链特异性珊瑚 RNA 测序数据

来自墨西哥的珊瑚（<i>Siderastrea</i>）宏转录组；9 个基因中含 246 个插入序列，其中 <i>cox1</i> 中含 50 个

**公开 Accession**：[`SRR6256312`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256312)

### 9 组 RNA 测序数据

覆盖了 519 个插入序列两端的公开 RNA 测序数据

**公开 Accession（共 9 条）**：[`SRR6256312`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256312) · [`ERR9489140`](https://www.ebi.ac.uk/ena/browser/view/ERR9489140) · [`ERR9489133`](https://www.ebi.ac.uk/ena/browser/view/ERR9489133) · [`SRR27167279`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27167279) · [`SRR14039613`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039613) · [`SRR8820976`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820976) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR6256312`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256312) · [`ERR9489140`](https://www.ebi.ac.uk/ena/browser/view/ERR9489140) · [`ERR9489133`](https://www.ebi.ac.uk/ena/browser/view/ERR9489133) · [`SRR27167279`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27167279) · [`SRR14039613`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039613) · [`SRR8820976`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820976) · [`SRR8491951`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8491951) · [`SRR15041506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15041506) · [`SRR31736927`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31736927)

</details>

### 补充 RNA 测序数据

包含另外 74 个插入序列并用于检测连接读段的 7 组公开 RNA 测序数据

**公开 Accession**：[`SRR10604735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10604735) · [`SRR39378626`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39378626) · [`SRR14577708`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14577708) · [`SRR32559090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32559090) · [`SRR18215595`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18215595) · [`SRR22548868`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22548868) · [`SRR35786800`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786800)

### 用于检验 DNA 检出插入序列的 RNA 测序数据

针对从 DNA 中检出的插入序列进行分析的 8 组公开 RNA 测序数据

**公开 Accession**：[`SRR6703463`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6703463) · [`SRR7879353`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7879353) · [`SRR8386109`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8386109) · [`SRR18078855`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18078855) · [`SRR7089189`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7089189) · [`SRR32559099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32559099) · [`SRR18552025`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18552025) · [`SRR5601457`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5601457)

### 含插入序列的来源测序数据

产出含插入序列线粒体重叠群的公开珊瑚、海绵、海草、沼泽、沉积物及其他海洋或海岸带测序数据

**公开 Accession（共 27 条）**：[`ERR9489133`](https://www.ebi.ac.uk/ena/browser/view/ERR9489133) · [`ERR9489140`](https://www.ebi.ac.uk/ena/browser/view/ERR9489140) · [`ERR10921343`](https://www.ebi.ac.uk/ena/browser/view/ERR10921343) · [`SRR11829101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829101) · [`SRR11829143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829143) · [`SRR12660288`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660288) …

<details>
<summary>展开全部 27 条公开数据 Accession</summary>

[`ERR9489133`](https://www.ebi.ac.uk/ena/browser/view/ERR9489133) · [`ERR9489140`](https://www.ebi.ac.uk/ena/browser/view/ERR9489140) · [`ERR10921343`](https://www.ebi.ac.uk/ena/browser/view/ERR10921343) · [`SRR11829101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829101) · [`SRR11829143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829143) · [`SRR12660288`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660288) · [`SRR12660348`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660348) · [`SRR14039613`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039613) · [`SRR15041506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15041506) · [`SRR20820735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20820735) · [`SRR20820739`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20820739) · [`SRR25569774`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569774) · [`SRR25569776`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569776) · [`SRR27167279`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27167279) · [`SRR28400122`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28400122) · [`SRR31736927`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31736927) · [`SRR36156618`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36156618) · [`SRR36670644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36670644) · [`SRR36670645`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36670645) · [`SRR5601455`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5601455) · [`SRR6256312`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256312) · [`SRR6256325`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256325) · [`SRR7089195`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7089195) · [`SRR8491951`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8491951) · [`SRR8820786`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820786) · [`SRR8820895`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820895) · [`SRR8820976`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820976)

</details>

### 补充验证测序数据

57 组补充数据中其插入序列含有开头基序的 51 组数据，独立于 27 组数据集之外（其中一组为某来源数据的第二次提交副本），用于在其中检验密码子匹配与首个密码子特征

**公开 Accession（共 51 条）**：[`ERR10921296`](https://www.ebi.ac.uk/ena/browser/view/ERR10921296) · [`ERR10921557`](https://www.ebi.ac.uk/ena/browser/view/ERR10921557) · [`ERR3624090`](https://www.ebi.ac.uk/ena/browser/view/ERR3624090) · [`SRR10604735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10604735) · [`SRR11828460`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11828460) · [`SRR11828805`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11828805) …

<details>
<summary>展开全部 51 条公开数据 Accession</summary>

[`ERR10921296`](https://www.ebi.ac.uk/ena/browser/view/ERR10921296) · [`ERR10921557`](https://www.ebi.ac.uk/ena/browser/view/ERR10921557) · [`ERR3624090`](https://www.ebi.ac.uk/ena/browser/view/ERR3624090) · [`SRR10604735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10604735) · [`SRR11828460`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11828460) · [`SRR11828805`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11828805) · [`SRR11829144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829144) · [`SRR12578067`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12578067) · [`SRR12660294`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660294) · [`SRR12660970`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660970) · [`SRR13164999`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13164999) · [`SRR13249693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13249693) · [`SRR14039612`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039612) · [`SRR14295596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14295596) · [`SRR14577708`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14577708) · [`SRR18215584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18215584) · [`SRR18215585`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18215585) · [`SRR18215595`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18215595) · [`SRR21237622`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21237622) · [`SRR22548868`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22548868) · [`SRR22809411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22809411) · [`SRR25343838`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343838) · [`SRR25343839`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343839) · [`SRR25569769`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569769) · [`SRR25569782`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569782) · [`SRR25569790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569790) · [`SRR26423579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26423579) · [`SRR28002489`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28002489) · [`SRR28002506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28002506) · [`SRR30325048`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30325048) · [`SRR30325050`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30325050) · [`SRR30503370`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30503370) · [`SRR30757754`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30757754) · [`SRR32559090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32559090) · [`SRR34933918`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34933918) · [`SRR34936172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34936172) · [`SRR3503429`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3503429) · [`SRR35786800`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786800) · [`SRR3578778`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3578778) · [`SRR36568117`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36568117) · [`SRR36568121`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36568121) · [`SRR36568122`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36568122) · [`SRR36670656`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36670656) · [`SRR37433722`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433722) · [`SRR39378623`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39378623) · [`SRR39378626`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39378626) · [`SRR39769053`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39769053) · [`SRR6255879`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6255879) · [`SRR6401741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6401741) · [`SRR8820899`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820899) · [`SRR8924817`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8924817)

</details>

### 有孔虫线粒体基因组

<i>Neorotalia gaimardi</i> 和 <i>Calcarina hispida</i> 的 RefSeq 线粒体基因组，用于确定这些原生生物的系统发育位置

**公开 Accession**：[`NC_072674`](https://www.ncbi.nlm.nih.gov/nuccore/NC_072674) · [`NC_072675`](https://www.ncbi.nlm.nih.gov/nuccore/NC_072675)

## 相关猜想推荐

- **[#222 — 在少数海洋 SAR11 细菌中，核糖体可能跳过打断保守基因的发夹插入序列](../../01-genetic-codes/c222/README.zh.md)** ([English](../../01-genetic-codes/c222/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#29 — 具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子](../../01-genetic-codes/c029/README.zh.md)** ([English](../../01-genetic-codes/c029/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.5 KB | `eb1f8e925b5f15a4…` |
| [`figures/ev-codon-chart.svg`](./figures/ev-codon-chart.svg) | 证据/实验配图 | 19.7 KB | `6ac439455c6c685c…` |
| [`figures/ev-motifs-chart.svg`](./figures/ev-motifs-chart.svg) | 证据/实验配图 | 19.7 KB | `a5a7a537a2916036…` |
| [`figures/ev-retention-chart.svg`](./figures/ev-retention-chart.svg) | 证据/实验配图 | 33.9 KB | `a7dbc2e436c4f80d…` |
| [`figures/ev-takeoff-chart.svg`](./figures/ev-takeoff-chart.svg) | 证据/实验配图 | 17.8 KB | `bf282d27761e0531…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.9 KB | `b6e8a3d4c53e58e3…` |

</details>

## 学术引用格式

Claude (2026). *Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/224

```bibtex
@misc{cc_224_2026,
  author = {Claude},
  title = {{Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/224}
}
```
