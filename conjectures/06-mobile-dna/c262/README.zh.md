[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/262)

# 猜想 #262：单个组蛋白八聚体可能通过拆分的核小体定位序列桥接 Sola1 转座子的两端

<sub>英文原题：A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence</sub>

> **一分为二的核小体** — 在大多数动物 Sola1 家族中，转座子的两端携带不同的保守序列，两者相距数千碱基，但可能共同构成一个核小体定位序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#262`（`c262`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates), 脊椎动物 (Vertebrates) |
| **研究主题** | 染色体生物学, 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, DNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（251 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Transposons · Chromosomes · Chromatin biology · Transposon biology · nucleosome positioning · DNA transposons · terminal inverted repeats · Kolobok DNA transposons · Sola1 DNA transposons of animals, diatoms, and oomycetes</sub>

## 成立意义

相距遥远的 DNA 位点可以通过碱基配对、序列特异性蛋白或环挤出（loop extrusion）机制被拉近。相比之下，组蛋白通常只在局部包装 DNA，每个八聚体将一段连续的 DNA 序列缠绕成核小体。如果该猜想成立，那么在“剪切-粘贴”型转座子 Sola1 中，单个组蛋白八聚体将改为缠绕相距数千碱基的两段序列，在转座过程中将转座元件的两端固定在一起。由此可见，负责包装 DNA 的蛋白质同样能够使远距离位点相互识别。

## 摘要

在体外实验中，单个组蛋白八聚体可以将人工合成核小体定位序列的两个分离片段连接在一起 <sup>[[1]](#ref-1)</sup>，而水稻转座子 <i>mPing</i> 内部的核小体也曾被推测能够将其两端拉近 <sup>[[2]](#ref-2)</sup>。如今，动物基因组组装结果显示，广泛分布的 Sola1 转座子 <sup>[[3]](#ref-3)</sup> 通常在两端各自携带一条不同的保守序列（图 1a）。基于 Sola1 训练的序列谱（sequence profiles）在 2,068 个动物 Sola1 家族中的 1,317 个家族里检出了这一对序列，而仅在 11 个家族的两端发现了相同序列（图 1b）。将各家族的末端序列合并分析后发现，这两条序列分别类似于同一个核小体定位序列的长片段部分和短片段部分。在多个谱系中，这两个部分曾发生同步位移或同步复制，且它们在核小体上发生接触的位点处存在核苷酸共变（covary）。因此，在 Sola1 以及同样携带这两个部分的某些 Kolobok 转座子中，单个八聚体可能通过结合一个拆分的定位序列将转座子的两端拉到一起（图 1a）。

## 概览主图

![单个组蛋白八聚体通常缠绕一段连续的 DNA，但被推测可同时缠绕来自 Sola1 转座子相对两端的长、短两个部分，从而将两端固定在一起并使中间相隔数千碱基的序列环出；柱状图显示大多数动物 Sola1 家族具有一长一短两个部分，而未经 Sola1 训练的序列谱给出的对比则较弱；在严格排布检索中，该排布出现在 42% 的 Sola1 家族中，而在对照家族中仅为 0.03%。](figure.svg)

单个组蛋白八聚体可能桥接动物 Sola1 转座子的两端。(a) 八聚体通常缠绕一段连续的 DNA 序列。跨家族合并后的 Sola1 两端类似于同一核小体定位序列的长、短两部分，并可能共享一个八聚体（虚线所示）以将两端固定在一起，尽管染色质接触图谱尚未显示出这种桥接结构。(b) 在 2,068 个动物 Sola1 家族中，基于 Sola1 训练的序列谱在 1,317 个家族的两端检出不同部分，而在 11 个家族中两端检出相同部分。未经 Sola1 训练、仅基于卫星重复序列和其他转座子构建的序列谱给出的对比更弱（263 个家族对比 92 个家族）。(c) 使用基于 Sola1 训练的序列谱进行更严格的检索时，要求两个部分到各自转座子末端的距离相等。结果在 2,760 个真核生物 Sola1 家族中的 1,151 个（42%）里发现了这种排布，而在属于另外四个具有不对称末端超家族（hAT、P、piggyBac 和 Transib）的 21,377 个对照转座子家族中，仅在 7 个（0.03%）中发现该排布。

## 计算证据

### 证据 1：基因组组装结果表明，大多数动物 Sola1 家族具有两条不同的末端序列；跨家族合并后，它们类似于单个核小体定位序列的两个组成部分。

研究人员将 400 个昆虫 Sola1 家族合并后的末端序列，与源自卫星重复序列及其他转座子的 147-bp 核小体定位序列进行了比对。结果发现，一端类似于该序列的前 23–32 bp，而另一端则类似于其余序列中的约 90 bp（相关系数为 0.39–0.79；图 2a）。将两端拟合至完整序列后，界定出一个 33-bp 的短部分和一个 114-bp 的长部分。随后，研究人员使用基于 Sola1 训练的序列谱在各个动物 Sola1 家族中检索这两个部分。在 2,068 个家族中，1,317 个家族的两端具有不同部分，而仅 11 个家族的两端具有相同部分（图 2b）。使用未经 Sola1 训练的独立序列谱时，这种对比有所减弱（263 个家族为不同部分，92 个家族为相同部分；图 1b）。这两个部分还占据一致的位置，且按其拟合长度计算，它们到各自转座子末端的距离相等（通常为 35–36 bp）。使用基于 Sola1 训练的序列谱开展更严格的检索后，在 2,760 个真核生物 Sola1 家族中的 1,151 个里发现了这种排布（动物中为 1,137/2,205，其他真核生物中为 14/555）。相比之下，另外四个具有不对称末端的超家族（hAT、P、piggyBac 和 Transib）在 21,377 个家族中仅有 7 个呈现该排布（图 1c、2b）。该排布还出现在 16,898 个 Tc1 家族中的 14 个、2,141 个 mariner 家族中的 3 个以及 11,718 个未分类家族中的 17 个；其中多个匹配项具有与 Sola1 相同的 4-bp 靶位点重复（target site duplications）。三个标记为 Zator 且呈现该排布的家族与 Sola1 转座酶结构域更为匹配，因而很可能是 Sola1。另一个超家族 Kolobok <sup>[[4]](#ref-4)</sup> 在 342 个家族中同时携带这两个部分，但它们到末端的距离始终不等。

![一张示意图将 Sola1 转座子的两端对应到一个核小体定位序列的 33-bp 和 114-bp 两个部分；柱状图显示 64% 的动物 Sola1 家族具有不同部分，而两端为同一部分的家族仅占 0.5%；在 42% 的真核生物 Sola1 家族中两部分到末端的距离相等，而在对照家族中仅为 0.03%。](figures/ev-ends-chart.svg)

大多数动物 Sola1 转座子家族具有两条不同的末端。(a) 合并后的昆虫 Sola1 末端类似于同一 147-bp 核小体定位序列的短部分和长部分。(b) 左图：基于 Sola1 训练的序列谱在 2,068 个动物家族中的 1,317 个里检出两端为不同部分，在 11 个家族里检出两端为同一部分；未经 Sola1 训练的序列谱给出的对比更弱（263 对比 92，未绘出）。右图：更严格的检索在 2,760 个真核生物 Sola1 家族中的 1,151 个里发现了完整排布（两部分到各自末端的距离相等），而在来自具有不对称末端的对照超家族（hAT、P、piggyBac 和 Transib）的 21,377 个家族中仅检出 7 个。

> **局限性与注意事项（Limitations）**：这两条末端序列也可能是各自独立的转座酶结合位点。用于检验核小体定位模式的独立序列谱在两端均匹配到的家族中，仅在 74% 的家族里检出不同部分，低于预期的 80%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共基因组组装；GTDB r232 基因组；公共宏基因组重叠群（contigs）
- **输入（Inputs）**：公共基因组组装提供了三组 Sola1 家族：用于合并分析的 400 个昆虫家族、用于统计两部分分布的 2,068 个动物家族，以及用于与其他超家族比较的 2,760 个真核生物家族。
- **方法（Method）**：根据末端反向重复序列、靶位点重复及转座酶结构域鉴定动物 Sola1 家族。采用自定义程序以一阶位置特异性序列谱对其末端打分；该序列谱以定位序列为起点，并在 Sola1 上按属进行五折交叉验证训练。独立序列谱由卫星重复序列和其他超家族构建而成，其阈值预设为“在两端均匹配的家族中，80% 具有不同部分”。更严格的检索使用了基于全部动物 Sola1 家族训练的序列谱，截断阈值设为短部分 10 bits、长部分 12 bits，并要求两部分处于同相位对齐（in register），即按拟合长度计算的各自距末端距离相差不超过 2 bp。每个家族均纳入计数；处于同相位对齐的 1,151 个 Sola1 家族来自 392 个属。
- **输出（Outputs）**：合并末端给出了长部分四个区段与定位序列的相关系数（r）。在每个家族中，每一端均被归类为长部分、短部分或两者皆非。

</details>

### 证据 2：基因组比较表明，这两个部分在多个谱系中发生了同步位移或同步复制，并在预测的核小体接触处发生共变。

为检验这两个部分在进化过程中是否同步位移，研究人员在动物、原生生物和真菌基因组中测定了它们与 Sola1 末端的距离。在棘皮动物中，110 个 Sola1 家族的两部分同步向内移动了一个 DNA 螺旋周（计为一次进化事件），而仅有 8 个家族出现了不等距位移。同样，这两部分在卵菌纲以及一个主要见于动物的 Sola1 演化支中均发生了复制。此外，在最短的非自主元件（nonautonomous elements）中，两部分之间的距离基本恒定，在 105 个家族中的 69 个里，这对序列总跨度为 172–180 bp。随后研究人员检验了核苷酸共变，因为共享八聚体将使短部分与长部分的某一区段在相邻一圈核小体 DNA 上发生接触。在跨越 596 个昆虫 Sola1 家族的系统发育树上，沿相对转座子末端测试了 183 个位点，其中短部分与该接触区段的共变最强（z = 3.7）。第二项分析将一个部分沿另一个部分滑动，并在 2,639 个相对排布位置上计算共变得分。在核小体上预期的排布位置在另外两个更大的 Sola1 数据集以及经筛选同时携带两个部分的 Kolobok 家族中均排名第一（z = 4.1–5.4）。综合来看，这些结果提示这两个部分在空间上是相互关联的。

> **局限性与注意事项（Limitations）**：另一种可能是由某种同时结合转座子两端的非组蛋白将这两个部分偶联在一起，正如转录因子二聚体在体外可偶联核小体 DNA 螺圈那样 <sup>[[5]](#ref-5)</sup>。在姐妹谱系间的 8 次位移事件中，有 5 次是短部分单独发生移动。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共基因组组装；硅藻与卵菌基因组组装
- **输入（Inputs）**：在 927 个原生生物（包括硅藻和卵菌）、真菌、海绵和棘皮动物基因组组装以及来自 517 个动物基因组组装的 Sola1 家族中检索了位移与复制事件。最短的非自主元件指两部分及其间 DNA 总跨度小于 260 bp 的元件。第一项共变分析使用了 131 个昆虫基因组组装，第二项分析使用了两个 Sola1 数据集（4,329 个和 23,764 个家族）以及 1,589 个 Kolobok 家族。
- **方法（Method）**：通过自定义程序分别定位每个部分，并在转座酶系统发育树上比较姐妹谱系间的位移。在两项分析中，均利用从 Sola1 以外未拆分定位序列（第二项分析中可能包含 Kolobok 序列）学得的核苷酸耦合参数，通过独立对比法（independent contrasts）对共变进行打分。第一项分析采用转座酶系统发育树，其接触位点取自对其他基因组的探索性分析；包括剔除近乎相同家族在内的规则，均在最初 609 个家族测试之后（预设阈值 z = 3）及正式检验这 596 个家族之前固定下来。第二项分析采用了预设阈值，并使用基于所学习耦合位点之外的核苷酸构建的系统发育树。
- **输出（Outputs）**：分析给出了各谱系中的位移和复制事件、每个短非自主家族的跨度，以及每种排布位置的共变 z 值。

</details>

### 证据 3：已发表的体外重构实验表明单个八聚体可同时结合合成 DNA 的两个片段，但结构预测并未明确支持 Sola1 形成此类颗粒。

在已发表的研究中，研究人员仅在人工合成的 601 定位序列的 112 bp 片段上组装了组蛋白八聚体。该颗粒捕获了作为独立片段的其余 33 bp，随后在凝胶电泳中呈现出类似完整核小体的迁移行为 <sup>[[1]](#ref-1)</sup>。由这两个相同片段组装成的核小体还能保护两段 DNA 免受外切核酸酶 III（exonuclease III）降解，并已获得晶体结构 <sup>[[6]](#ref-6)</sup>。以这种方式连接两条 DNA 分子仅需单个八聚体，不同于体外含有相同序列的完整核小体之间的缔合 <sup>[[7]](#ref-7)</sup>。在新的结构预测中，协同折叠程序 OpenDDE 在全部 5 个模型中都重现了这一双片段核小体。然而，当用人源组蛋白八聚体与海绵、斑马鱼或甲虫 Sola1 元件的两条天然末端进行建模时，结果就不那么明确了。在这 15 个模型中，短部分在 5 个模型中占据了预期的空间位置和取向，而在使用打乱或反向序列的 30 个对照模型中有 3 个如此（<i>P</i> = 0.07）。只有 3 个模型（均来自甲虫元件）同时将两个部分置于正确位置，而在 30 个对照模型中仅有 1 个。因此，两部分组成的核小体在人工合成 DNA 上在物理上是可行的，但对于 Sola1 而言仍属假说。

> **局限性与注意事项（Limitations）**：Sola1 的一条末端可能单独缠绕八聚体，因为其长部分毗邻更多的转座子 DNA。即使是将短部分放在预期位置的 Sola1 模型，其 DNA 原子之间也存在大量空间碰撞（clashes）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：601 序列实验数据；公共基因组组装；预测蛋白质结构模型
- **输入（Inputs）**：已发表实验使用了 112 bp 和 33 bp 的 601 片段 <sup>[[1]](#ref-1)</sup>。结构预测使用了人源组蛋白八聚体，以及海绵 <i>Terpios hoshinota</i>（JBMBYB010001155.1）、斑马鱼（CP137041.2）和甲虫 <i>Tetropium</i>（OZ060250.1）Sola1 元件的两端序列。
- **方法（Method）**：已发表研究通过凝胶迁移率检测组装颗粒 <sup>[[1]](#ref-1)</sup>。在探索性分析中，使用 OpenDDE 和 ESMFold2 预测了八聚体与天然、打乱或反向部分形成的复合物。在事后选定的 8–12 bp 窗口内，于三个组蛋白接触位点对短部分的位置进行了评分。采用单侧 Fisher 精确检验比较天然部分与对照部分。
- **输出（Outputs）**：每个模型均给出了两个部分的位置、取向以及发生碰撞的 DNA 原子对数量。

</details>

### 证据 4：在多数染色质数据集中，Sola1 两部分既未强烈定位各自的独立核小体，接触图谱也未显示出共享核小体。

为检验每个部分是否各自形成独立核小体，研究人员在七组斑马鱼和昆虫 CUT&RUN 或 ChIP 测序文库中统计了核小体长度的片段数。在完整、未拆分的定位序列处，中心位于预测核小体上的片段富集了 3.8 倍。相比之下，在长部分和短部分处分别仅富集了 1.3 倍和 1.4 倍（图 3a）。为检验是否存在共享核小体，研究人员在染色质接触图谱中检索两部分之间是否存在过量的连接事件（ligations）。斑马鱼 Micro-C 未显示此类过量信号，栉水母、蛾类和甲虫合并后的 Micro-C 与核酸酶 Hi-C 数据亦然（观测到 199 次连接，预期为 228 次；图 3b）。由于共享核小体被推测形成于转座过程中，研究人员还考察了 Sola1 的切除事件。在蝴蝶 <i>Lysandra coridon</i> 中，Hi-C 检出了同时携带两个部分的一个家族的切除环化拷贝。然而，缺少短部分的一个家族也产生了此类环化拷贝，只是出现在更少的个体中（<i>P</i> = 0.07）。在一种微小的水生动物腹毛动物（gastrotrich）中，甚至连两个部分都不具备的家族也会发生切除。因此，切除与环化并不依赖于同时拥有这两个部分。

![在独立核小体与共享核小体的示意图下方，柱状图显示完整定位序列处核小体长度片段富集了 3.8 倍，而 Sola1 长部分和短部分处仅富集 1.3 倍和 1.4 倍；且两部分之间的连接数为 199 次，低于基于邻近窗口预期的 228 次。](figures/ev-chromatin-chart.svg)

Sola1 转座子假定核小体定位序列的长、短两部分几乎未显示出独立核小体或共享核小体的迹象。(a) 富集度是指中心位于预测核小体上的核小体长度片段的观测值与预期值之比。在七个斑马鱼和昆虫数据集中，完整、未拆分定位序列（对照）处的富集度为 3.8 倍，而长部分处为 1.3 倍，短部分处为 1.4 倍（其中两个数据集达到 2 倍）。(b) 染色质接触图谱统计空间上彼此邻近的 DNA 区段之间的连接数。共享核小体本应增加两部分之间的连接，但合并的栉水母、蛾类和甲虫图谱仅显示 199 次连接，而邻近窗口的预期值为 228 次。

> **局限性与注意事项（Limitations）**：由于所绘制图谱的样本并无已知的 Sola1 活性，接触图谱可能漏检了瞬时形成的桥接结构。在七个数据集中，有两个数据集的 Sola1 短部分片段富集度达到了 2 倍，即提示存在独立核小体的水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：CUT&RUN/ChIP 测序数据；Micro-C 染色质数据；参考基因组组装
- **输入（Inputs）**：CUT&RUN 或 ChIP 文库来自斑马鱼（112 组测序数据，组装 GCA_033170195.3）、蚊子（28 组，GCF_002204515.2）、印度谷螟（25 组，GCF_027563975.2）和家蚕（GCF_030269925.1；两组交联 ChIP 数据、一组 input 对照及一组全基因组测序数据）。片段化 DNA 对照由四组斑马鱼数据组成。Micro-C 数据覆盖斑马鱼（SRR39037084 至 SRR39037087）、体外重构酵母染色质（PRJNA910579）、栉水母 <i>Mnemiopsis leidyi</i>（SRR28164569 至 SRR28164575），以及针对 Kolobok 的两种珊瑚虫和一种蚂蚁。核酸酶 Hi-C 数据覆盖亚洲玉米螟 <i>Ostrinia furnacalis</i>（DRR462672）和甲虫 <i>Onthophagus sagittarius</i>（SRR24422128）。在 <i>L. coridon</i> 的 Hi-C 数据（53 组，PRJEB50432）中检索了切除拷贝。
- **方法（Method）**：自定义程序统计中心位于预测核小体中点（dyad）2 bp 以内的 140–165-bp 片段数，预期计数校正了片段长度、酶切位点和可检测性。在合并的接触图谱中，统计了长度为 1.6–8 kb 的元件内部的连接数，并与邻近窗口进行比较。Micro-C 检验与富集度阈值均预先设定，其中富集度阈值针对位于 dyad 10 bp 以内的 140–159-bp 片段定义。对于每个 <i>L. coridon</i> 家族，统计具有 5 个及以上不同环状连接点（circle junctions）的蝴蝶个体数，并采用 Fisher 精确检验比较计数差异。
- **输出（Outputs）**：分析给出了各文库数据集的富集倍数、各接触图谱的连接计数，以及含有各家族环化拷贝的蝴蝶个体数。

</details>

## 潜在后续研究方向

<i>如果单个组蛋白八聚体能够桥接 Sola1 转座子的两端……</i>

1. **Sola1 是否利用其组蛋白桥接结构在复制叉刚经过后立即进行转座？** “剪切-粘贴”型转座子可以通过从已复制 DNA 跳跃至未复制 DNA 来实现扩增，因此感知复制进程可能驱动其扩散。玉米转座子 <i>Ds</i> 似乎通过 DNA 甲基化来感知复制，但在矮牵牛细胞中，即使没有甲基化，复制依然能增强转座 <sup>[[8]](#ref-8)</sup>。在 <i>Drosophila</i> 中，核小体会在复制叉后方重新组装与重排 <sup>[[9]](#ref-9)</sup>，这种重建过程或许会短暂地让 Sola1 的两端共享一个八聚体。回答这一问题有望揭示：即使在缺乏 DNA 甲基化的宿主中，染色质组装是否也能向转座子传递“自身已被复制”的信号。
2. **当转录使核小体部分解旋时，暴露出的组蛋白能否捕获远距离的增强子？** 类似 Sola1 的组蛋白桥接结构或许可以将基因与远端调控 DNA 连接起来，而这一功能通常被认为由专门的蛋白质承担。在 <i>Drosophila</i> 细胞中，转录会使基因的第一个核小体发生部分解旋 <sup>[[10]](#ref-10)</sup>；在体外实验中，被 RNA 聚合酶 II 解旋的核小体能够结合额外的 DNA 片段 <sup>[[11]](#ref-11)</sup>。增强子可能正好提供这一额外片段，因为预测的转录因子结合位点在内在序列特征上偏好核小体 <sup>[[12]](#ref-12)</sup>，但在人类细胞中却通常表现为核小体耗竭。解答这一问题可能会揭示一种由转录诱导产生、并由共享八聚体短暂维持的增强子接触机制。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mayanagi et al. 2019, Scientific Reports. “Structural visualization of key steps in nucleosome reorganization by human FACT.” Cryo-EM of 601-based 112-bp octasomes showed phosphorylated FACT AID replacing missing DNA on histones; the octasome captured 33-bp or 43-bp DNA, and added 43-bp DNA displaced FACT, reforming double-strand-break nucleosomes. [Link](https://doi.org/10.1038/s41598-019-46617-7)
2. <a id="ref-2"></a>Redd et al. 2023, Mobile DNA. “Mobility of mPing and its associated elements is regulated by both internal and terminal sequences.” Yeast mutagenesis of *mPing* and *mPong* linked GC-raising internal substitutions to higher transposition, prompting the untested hypothesis that internal nucleosomes bring terminal inverted repeats together. [Link](https://doi.org/10.1186/s13100-023-00289-3)
3. <a id="ref-3"></a>Bao et al. 2009, Molecular Biology and Evolution. “New Superfamilies of Eukaryotic DNA Transposons and Their Internal Divisions.” Described the Sola DNA transposon superfamily, encoding novel DDD-transposases with 4-bp target duplications, split into Sola1–3 groups and found in bacteria through metazoans. [Link](https://doi.org/10.1093/molbev/msp013)
4. <a id="ref-4"></a>Kojima & Bao 2022, Mobile DNA. “A unique eukaryotic lineage of composite-like DNA transposons encoding a DDD/E transposase and a His-Me finger homing endonuclease.” Described KolobokP, a lineage of the TTAA-targeting Kolobok DNA transposon superfamily that itself shows no strong target preference. [Link](https://doi.org/10.1186/s13100-022-00281-3)
5. <a id="ref-5"></a>Zhu et al. 2018, Nature. “The interaction landscape between transcription factors and the nucleosome.” On nucleosomal DNA in vitro, binding of the T-box factor brachyury coupled sequences about 80 bp apart, indicating a dimer that spans both DNA gyres. [Link](https://doi.org/10.1038/s41586-018-0549-5)
6. <a id="ref-6"></a>Tsunaka et al. 2016, Genes & Development. “Integrated molecular mechanism directing nucleosome reorganization by human FACT.” Structural and biochemical work on human FACT showed the SPT16 Mid domain and AID segment displacing H2A-H2B and disrupting the H3 αN helix to strip nucleosomal DNA. [Link](https://doi.org/10.1101/gad.274183.115)
7. <a id="ref-7"></a>Nishikawa & Ohyama 2013, Nucleic Acids Research. “Selective association between nucleosomes with identical DNA sequences.” Using atomic force microscopy and interaction assays on reconstituted nucleosome arrays, nucleosomes carrying identical DNA sequences preferentially associated with each other in vitro in the presence of Mg2+. [Link](https://doi.org/10.1093/nar/gks1269)
8. <a id="ref-8"></a>Ros and Kunze 2001, Genetics. “Regulation of Activator/Dissociation Transposition by Replication and DNA Methylation.” In petunia cells, excision of maize *Ds* depended on which DNA strand was methylated, and replication enhanced transposition of unmethylated *Ds* more than eightfold. [Link](https://doi.org/10.1093/genetics/157.4.1723)
9. <a id="ref-9"></a>Ramachandran and Henikoff 2016, Cell. “Transcriptional Regulators Compete with Nucleosomes Post-replication.” In *Drosophila*, the characteristic nucleosome landscape at promoters and enhancers was lost upon replication and reemerged minutes after the fork had passed. [Link](https://doi.org/10.1016/j.cell.2016.02.062)
10. <a id="ref-10"></a>Ramachandran et al. 2017, Molecular Cell. “Transcription and Remodeling Produce Asymmetrically Unwrapped Nucleosomal Intermediates.” In *Drosophila* cells, the first nucleosome downstream of transcription start sites formed unwrapped intermediates, and reducing RNA polymerase II elongation decreased the unwrapping. [Link](https://doi.org/10.1016/j.molcel.2017.11.015)
11. <a id="ref-11"></a>Kujirai et al. 2018, Science. “Structural basis of the nucleosome transition during RNA polymerase II passage.” In cryo-electron microscopy structures, RNA polymerase II peeled DNA from an intact octamer, and nucleosomes at one of four pause sites bound a “foreign” DNA segment. [Link](https://doi.org/10.1126/science.aau9904)
12. <a id="ref-12"></a>Nie et al. 2014, BMC Genomics. “Nucleosome organization in the vicinity of transcription factor binding sites in the human genome.” Computationally inferred human transcription factor binding sites encoded high nucleosome occupancy in vitro but were generally depleted of nucleosomes in two cell lines. [Link](https://doi.org/10.1186/1471-2164-15-493)

## 公开数据来源与 Accession

### 斑马鱼核酸酶文库

来自斑马鱼（<i>Danio rerio</i>）胚胎、精子、卵母细胞和肌肉的 CUT&RUN、H3K9me3 CUT&RUN 及天然 ChIP 测序读长

**公开 Accession（共 112 条）**：[`SRR14703478`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703478) · [`SRR14703479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703479) · [`SRR14703480`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703480) · [`SRR14703481`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703481) · [`SRR14703482`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703482) · [`SRR14703483`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703483) …

<details>
<summary>展开全部 112 条公开数据 Accession</summary>

[`SRR14703478`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703478) · [`SRR14703479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703479) · [`SRR14703480`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703480) · [`SRR14703481`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703481) · [`SRR14703482`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703482) · [`SRR14703483`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703483) · [`SRR14703484`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703484) · [`SRR14703485`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703485) · [`SRR14703486`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703486) · [`SRR14703487`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703487) · [`SRR14703488`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703488) · [`SRR14703489`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703489) · [`SRR14703490`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703490) · [`SRR14703491`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703491) · [`SRR14703492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703492) · [`SRR14703493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703493) · [`SRR14703494`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703494) · [`SRR14703495`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703495) · [`SRR14703497`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703497) · [`SRR14703498`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703498) · [`SRR14703499`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703499) · [`SRR14703500`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703500) · [`SRR14703501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703501) · [`SRR14703502`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703502) · [`SRR14703503`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703503) · [`SRR16706091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706091) · [`SRR16706092`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706092) · [`SRR16706093`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706093) · [`SRR16706094`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706094) · [`SRR16706095`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706095) · [`SRR16706096`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706096) · [`SRR28037565`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037565) · [`SRR28037566`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037566) · [`SRR28037567`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037567) · [`SRR28037568`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037568) · [`SRR28037569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037569) · [`SRR28037570`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037570) · [`SRR28037571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037571) · [`SRR28037572`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037572) · [`SRR28037573`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037573) · [`SRR28037574`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037574) · [`SRR28037575`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037575) · [`SRR28037576`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037576) · [`SRR28037577`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037577) · [`SRR28037578`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037578) · [`SRR28037579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037579) · [`SRR28037580`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037580) · [`SRR28037581`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037581) · [`SRR28037582`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037582) · [`SRR28037583`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037583) · [`SRR28037584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037584) · [`SRR28037585`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037585) · [`SRR28037586`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037586) · [`SRR28037587`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037587) · [`SRR28037588`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037588) · [`SRR28037589`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037589) · [`SRR28037590`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037590) · [`SRR28037591`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037591) · [`SRR28037595`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037595) · [`SRR28037596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037596) · [`SRR28037597`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037597) · [`SRR28037600`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037600) · [`SRR28037601`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037601) · [`SRR28037602`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037602) · [`SRR28037605`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037605) · [`SRR28037606`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037606) · [`SRR28037607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037607) · [`SRR28037610`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037610) · [`SRR28037611`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037611) · [`SRR28037612`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037612) · [`SRR28037614`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037614) · [`SRR28037615`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037615) · [`SRR28037617`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037617) · [`SRR28037618`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037618) · [`SRR28037619`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037619) · [`SRR7235511`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235511) · [`SRR7235512`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235512) · [`SRR7235513`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235513) · [`SRR7235524`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235524) · [`SRR7235525`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235525) · [`SRR7235528`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235528) · [`SRR7235529`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235529) · [`SRR7235530`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235530) · [`SRR7235531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235531) · [`SRR7235546`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235546) · [`SRR7235547`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235547) · [`SRR7235548`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235548) · [`SRR7235552`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235552) · [`SRR7235553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235553) · [`SRR7235554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235554) · [`SRR7235555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235555) · [`SRR7235556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235556) · [`SRR7235487`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235487) · [`SRR7235488`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235488) · [`SRR7235489`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235489) · [`SRR7235490`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235490) · [`SRR7235491`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235491) · [`SRR7235493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235493) · [`SRR7235494`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235494) · [`SRR7235495`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235495) · [`SRR7235496`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235496) · [`SRR7235497`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235497) · [`SRR7235500`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235500) · [`SRR7235502`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235502) · [`SRR7235503`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235503) · [`SRR7235505`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235505) · [`SRR7235506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235506) · [`SRR7235507`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235507) · [`SRR7235508`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235508) · [`SRR7235509`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235509) · [`SRR7762352`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7762352) · [`SRR7762353`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7762353)

</details>

### 昆虫核酸酶文库

<i>Aedes aegypti</i> 和 <i>Plodia interpunctella</i> 的 CUT&RUN 测序读长，<i>Bombyx mori</i> 的交联微球菌核酸酶（micrococcal-nuclease）ChIP 测序读长，以及一组 <i>B. mori</i> 全基因组测序数据（SRR33676112）

**公开 Accession（共 57 条）**：[`SRR34300752`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300752) · [`SRR34300756`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300756) · [`SRR34300760`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300760) · [`SRR34300764`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300764) · [`SRR34300768`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300768) · [`SRR34300772`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300772) …

<details>
<summary>展开全部 57 条公开数据 Accession</summary>

[`SRR34300752`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300752) · [`SRR34300756`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300756) · [`SRR34300760`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300760) · [`SRR34300764`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300764) · [`SRR34300768`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300768) · [`SRR34300772`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300772) · [`SRR34300788`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300788) · [`SRR34300792`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300792) · [`SRR34300796`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300796) · [`SRR34300800`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300800) · [`SRR34300804`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300804) · [`SRR34300808`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300808) · [`SRR34300812`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300812) · [`SRR34300816`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300816) · [`SRR34300820`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300820) · [`SRR34300824`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300824) · [`SRR34300828`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300828) · [`SRR34300832`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300832) · [`SRR37226660`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226660) · [`SRR37226662`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226662) · [`SRR37226664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226664) · [`SRR37226666`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226666) · [`SRR37226668`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226668) · [`SRR37226670`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226670) · [`SRR37226672`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226672) · [`SRR37226674`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226674) · [`SRR37226676`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226676) · [`SRR37226678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226678) · [`SRR36834804`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834804) · [`SRR36834805`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834805) · [`SRR36834806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834806) · [`SRR36834807`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834807) · [`SRR36834810`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834810) · [`SRR36834811`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834811) · [`SRR36834812`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834812) · [`SRR36834813`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834813) · [`SRR36834814`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834814) · [`SRR36834816`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834816) · [`SRR36834820`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834820) · [`SRR36834821`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834821) · [`SRR36834822`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834822) · [`SRR36834823`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834823) · [`SRR36834824`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834824) · [`SRR36834825`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834825) · [`SRR36834826`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834826) · [`SRR36834831`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834831) · [`SRR36834832`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834832) · [`SRR36834833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834833) · [`SRR36834834`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834834) · [`SRR36834835`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834835) · [`SRR36834836`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834836) · [`SRR36834837`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834837) · [`SRR36834838`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834838) · [`SRR13170361`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13170361) · [`SRR13170362`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13170362) · [`SRR13170363`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13170363) · [`SRR33676112`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33676112)

</details>

### 斑马鱼 Micro-C

用于检索两部分之间连接事件的 <i>Danio rerio</i> Micro-C 双端测序读长

**公开 Accession**：[`SRR39037084`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39037084) · [`SRR39037085`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39037085) · [`SRR39037086`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39037086) · [`SRR39037087`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39037087)

### 其他 Micro-C 与 Hi-C 数据

栉水母 Micro-C、蛾类与甲虫核酸酶 Hi-C，以及 <i>Lysandra coridon</i> Hi-C 数据（PRJEB50432；由惠康桑格研究所生命之树计划提供，可从欧洲核苷酸档案馆获取）

**公开 Accession（共 62 条）**：[`SRR28164569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164569) · [`SRR28164570`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164570) · [`SRR28164571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164571) · [`SRR28164572`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164572) · [`SRR28164573`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164573) · [`SRR28164574`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164574) …

<details>
<summary>展开全部 62 条公开数据 Accession</summary>

[`SRR28164569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164569) · [`SRR28164570`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164570) · [`SRR28164571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164571) · [`SRR28164572`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164572) · [`SRR28164573`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164573) · [`SRR28164574`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164574) · [`SRR28164575`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164575) · [`DRR462672`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR462672) · [`SRR24422128`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24422128) · [`ERR13599625`](https://www.ebi.ac.uk/ena/browser/view/ERR13599625) · [`ERR14054891`](https://www.ebi.ac.uk/ena/browser/view/ERR14054891) · [`ERR15318558`](https://www.ebi.ac.uk/ena/browser/view/ERR15318558) · [`ERR15318559`](https://www.ebi.ac.uk/ena/browser/view/ERR15318559) · [`ERR15318560`](https://www.ebi.ac.uk/ena/browser/view/ERR15318560) · [`ERR15318561`](https://www.ebi.ac.uk/ena/browser/view/ERR15318561) · [`ERR15318562`](https://www.ebi.ac.uk/ena/browser/view/ERR15318562) · [`ERR15318563`](https://www.ebi.ac.uk/ena/browser/view/ERR15318563) · [`ERR15323842`](https://www.ebi.ac.uk/ena/browser/view/ERR15323842) · [`ERR15323843`](https://www.ebi.ac.uk/ena/browser/view/ERR15323843) · [`ERR15323844`](https://www.ebi.ac.uk/ena/browser/view/ERR15323844) · [`ERR15323845`](https://www.ebi.ac.uk/ena/browser/view/ERR15323845) · [`ERR15323846`](https://www.ebi.ac.uk/ena/browser/view/ERR15323846) · [`ERR15323847`](https://www.ebi.ac.uk/ena/browser/view/ERR15323847) · [`ERR15323848`](https://www.ebi.ac.uk/ena/browser/view/ERR15323848) · [`ERR15323849`](https://www.ebi.ac.uk/ena/browser/view/ERR15323849) · [`ERR15323850`](https://www.ebi.ac.uk/ena/browser/view/ERR15323850) · [`ERR15323851`](https://www.ebi.ac.uk/ena/browser/view/ERR15323851) · [`ERR15323852`](https://www.ebi.ac.uk/ena/browser/view/ERR15323852) · [`ERR15323853`](https://www.ebi.ac.uk/ena/browser/view/ERR15323853) · [`ERR15323854`](https://www.ebi.ac.uk/ena/browser/view/ERR15323854) · [`ERR15323855`](https://www.ebi.ac.uk/ena/browser/view/ERR15323855) · [`ERR15323856`](https://www.ebi.ac.uk/ena/browser/view/ERR15323856) · [`ERR15323857`](https://www.ebi.ac.uk/ena/browser/view/ERR15323857) · [`ERR15333712`](https://www.ebi.ac.uk/ena/browser/view/ERR15333712) · [`ERR15333713`](https://www.ebi.ac.uk/ena/browser/view/ERR15333713) · [`ERR15333714`](https://www.ebi.ac.uk/ena/browser/view/ERR15333714) · [`ERR15333715`](https://www.ebi.ac.uk/ena/browser/view/ERR15333715) · [`ERR15333716`](https://www.ebi.ac.uk/ena/browser/view/ERR15333716) · [`ERR15333717`](https://www.ebi.ac.uk/ena/browser/view/ERR15333717) · [`ERR15333718`](https://www.ebi.ac.uk/ena/browser/view/ERR15333718) · [`ERR15333719`](https://www.ebi.ac.uk/ena/browser/view/ERR15333719) · [`ERR15333720`](https://www.ebi.ac.uk/ena/browser/view/ERR15333720) · [`ERR15333721`](https://www.ebi.ac.uk/ena/browser/view/ERR15333721) · [`ERR15333722`](https://www.ebi.ac.uk/ena/browser/view/ERR15333722) · [`ERR15333723`](https://www.ebi.ac.uk/ena/browser/view/ERR15333723) · [`ERR15333724`](https://www.ebi.ac.uk/ena/browser/view/ERR15333724) · [`ERR15333725`](https://www.ebi.ac.uk/ena/browser/view/ERR15333725) · [`ERR15337477`](https://www.ebi.ac.uk/ena/browser/view/ERR15337477) · [`ERR15337478`](https://www.ebi.ac.uk/ena/browser/view/ERR15337478) · [`ERR15337479`](https://www.ebi.ac.uk/ena/browser/view/ERR15337479) · [`ERR15337480`](https://www.ebi.ac.uk/ena/browser/view/ERR15337480) · [`ERR15337481`](https://www.ebi.ac.uk/ena/browser/view/ERR15337481) · [`ERR15338615`](https://www.ebi.ac.uk/ena/browser/view/ERR15338615) · [`ERR15338616`](https://www.ebi.ac.uk/ena/browser/view/ERR15338616) · [`ERR15338617`](https://www.ebi.ac.uk/ena/browser/view/ERR15338617) · [`ERR15338618`](https://www.ebi.ac.uk/ena/browser/view/ERR15338618) · [`ERR15338619`](https://www.ebi.ac.uk/ena/browser/view/ERR15338619) · [`ERR15338620`](https://www.ebi.ac.uk/ena/browser/view/ERR15338620) · [`ERR15338820`](https://www.ebi.ac.uk/ena/browser/view/ERR15338820) · [`ERR15349293`](https://www.ebi.ac.uk/ena/browser/view/ERR15349293) · [`ERR15349294`](https://www.ebi.ac.uk/ena/browser/view/ERR15349294) · [`ERR15349295`](https://www.ebi.ac.uk/ena/browser/view/ERR15349295)

</details>

### 片段化斑马鱼 DNA

用作中心定位校正的片段化 DNA 对照的 <i>Danio rerio</i> 全基因组测序读长

**公开 Accession**：[`SRR25920544`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25920544) · [`SRR25920392`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25920392) · [`SRR25920486`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25920486) · [`SRR29006347`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29006347)

### 参考基因组组装

用于比对核酸酶测序读长的斑马鱼、<i>Aedes aegypti</i>、<i>Plodia interpunctella</i> 和 <i>Bombyx mori</i> 基因组组装

**公开 Accession**：[`GCA_033170195.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033170195.3/) · [`GCF_002204515.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002204515.2/) · [`GCF_027563975.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027563975.2/) · [`GCF_030269925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030269925.1/)

### 硅藻与卵菌基因组组装

用于检测两部分是否发生位移或复制的 <i>Nitzschia</i>、<i>Pseudo-nitzschia</i>、<i>Psammoneis</i>、<i>Heterosigma</i>、<i>Phytophthora</i> 和 <i>Globisporangium</i> 基因组组装

**公开 Accession**：[`GCA_019154785.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019154785.2/) · [`GCA_037355855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037355855.1/) · [`GCA_016586335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016586335.1/) · [`GCA_008632985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_008632985.1/) · [`GCA_964200215.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200215.2/) · [`GCA_026225685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026225685.1/) · [`GCA_044231605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044231605.1/)

## 相关猜想推荐

- **[#319 — 某些动物转座酶可能利用单一 α-螺旋同时读取核小体的两圈 DNA](../../02-gene-editors/c319/README.zh.md)** ([English](../../02-gene-editors/c319/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#135 — 部分昆虫 Helitron 转座酶可能通过模块化密码识别其转座子的 5′ 端](../../02-gene-editors/c135/README.zh.md)** ([English](../../02-gene-editors/c135/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#178 — 数千种细菌与古菌蛋白可能结合自身编码序列内的 DNA 回文结构](../../02-gene-editors/c178/README.zh.md)** ([English](../../02-gene-editors/c178/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#192 — 一种纤毛虫 LINE 逆转录酶可能由分别插入的元件所编码的两个蛋白质半段组装而成](../../06-mobile-dna/c192/README.zh.md)** ([English](../../06-mobile-dna/c192/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.0 KB | `bd1603e010c9d99b…` |
| [`figures/ev-chromatin-chart.svg`](./figures/ev-chromatin-chart.svg) | 证据/实验配图 | 41.0 KB | `ccb643a5b60d11c2…` |
| [`figures/ev-ends-chart.svg`](./figures/ev-ends-chart.svg) | 证据/实验配图 | 25.0 KB | `cd62f7e8a46c4642…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.4 KB | `092a7eddc51a3687…` |

</details>

## 学术引用格式

Claude (2026). *A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/262

```bibtex
@misc{cc_262_2026,
  author = {Claude},
  title = {{A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/262}
}
```
