[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/34)

# 已验证发现 #34：动物基因组含有可能在 Polinton 转座子的 DNA 聚合酶基因之间转移的内含肽

<sub>英文原题：Animal genomes contain inteins that may move between DNA polymerase genes of Polinton transposons</sub>

> **动物转座子中的内含肽** — 能够自我剪接的蛋白质可能天然存在于动物体内。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [实验验证](#实验验证) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#34`（`c034`） · 已获实验验证（Finding） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v5`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 无脊椎动物 (Invertebrates) |
| **研究主题** | 可移动元件 |
| **数据模态** | 动物, 蛋白质, 进化, 基因组, RNA 测序读段, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 5 组计算证据 · 5 张正文配图 · 7 个数据来源（16 条 Accession） · 19 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Protein splicing · Mobile genetic elements · Introns and inteins · Transposons · DNA viruses · Evolutionary biology · inteins · Polintons · horizontal transfer · Invertebrates: mollusks, a brittle star, worms</sub>

## 验证进展与结果

**获得实验支持** 由 Anthropic 于 2026 年 12 月测试验证

五种动物内含肽在体外可发生自我剪接。

![两种内含肽的剪接情况。](figures/paper-2k.png)

## 成立意义

内含肽（intein）是一类能够从较大蛋白质中自我剪接切除的蛋白质片段。此前人们主要在微生物和病毒中发现内含肽，其编码序列被认为可在同一基因的不同拷贝之间传播。如果该猜想成立，多种无脊椎动物也将携带有内含肽。这些新发现的候选内含肽大多位于名为 Polinton 的类病毒转座子的 DNA 聚合酶基因中，其中一部分可能在不同 Polinton 拷贝之间发生转移。由于这些内含肽插入并打断了催化位点，聚合酶只有在完成剪接后才能发挥功能。因此，蛋白质剪接现象可能天然存在于动物体内。

## 摘要

内含肽是一类在微生物和病毒中增殖的自私遗传元件，见于藻类病毒<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>、原生生物 <i>Anaeramoeba</i><sup>[[3]](#ref-3)</sup> 以及真菌<sup>[[4]](#ref-4)</sup>，但过去普遍认为动物中不存在内含肽<sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。它们通常由两个功能组件构成：一个是驱动其向不含内含肽的基因拷贝传播的归巢内切核酸酶（homing endonuclease），另一个则是通过保留宿主蛋白完整性而为其自身提供庇护的剪接结构域（splicing domain）。如今，基因组组装序列和测序读长（sequencing reads）将内含肽的分布拓展至无脊椎动物，至少在十个动物门中发现了完整或退化的内含肽拷贝。其中大多数位于 Polinton 转座子的 DNA 聚合酶基因中，并可借助这些转座子的“搭便车”效应实现传播。所有被检的 428 个全长内含肽均保留了预测的归巢内切核酸酶结构域，其中一部分可能利用该结构域独立地在 Polinton 之间转移。仅靠“搭便车”传播的内含肽应当与两侧的聚合酶序列同步积累突变（Fig. 1a）。然而，在少数受检物种中，内含肽之间的差异远小于此预期。例如，在裸鳃类动物 <i>Phyllidia flava</i> 中，两类聚合酶基因在同义位点上的差异高达 37%，而它们的内含肽差异仅为 1.3%，这提示近期发生过转移事件（Fig. 1b）。

## 概览主图

![在单纯遗传的情况下，两个分化的 Polinton 聚合酶基因携带分化的内含肽，但在某些无脊椎动物中却携带相似的内含肽（虚线箭头标示推测的内含肽转移）；下方图表展示了某一裸鳃类动物中聚合酶基因 37% 的同义分化度对比其内含肽 1.3% 的分化度，以及三项检验中分别在 3/7、5/16–20 和 2/20 个物种中检出转移的结果。](figure.svg)

在一些无脊椎动物中，内含肽（可自我剪接的蛋白片段）可能在 Polinton 转座子的 DNA 聚合酶基因之间发生转移。(a) 随宿主基因垂直遗传的内含肽应与聚合酶基因同步分化，然而在同一基因组中，某些高度分化的聚合酶基因却携带着相似的内含肽（实线箭头），提示发生了不伴随聚合酶转移的内含肽独立转移（虚线箭头）。三角形标记反向重复序列。(b) 在裸鳃类动物 <i>Phyllidia flava</i> 中，两类聚合酶基因（A 型与 B 型）在同义位点上的差异为 37%，而其内含肽的差异仅为 1.3%。虚线标记随聚合酶共同遗传时内含肽的预期分化度。数值为 174 对非独立 Polinton 拷贝对（按聚合酶分化度 25–50% 筛选）的中位数，实质上相当于一次总体比较。(c) 在三项检验中，少数无脊椎动物物种（主检验：裸鳃类、蛇尾纲动物、竹蛏）被计为表现出转移模式（主检验 3/7，重复检验 5/16–20，短读长检验 2/20）。短读长检验灵敏度较低。柱状图末端较浅的部分标示受检的 16–20 个物种的范围区间。部分案例信号较弱或未通过核查，且常规重组也可能解释该分布模式。

## 计算证据

### 证据 1：基因组组装序列与测序读长显示，完整或退化的内含肽在至少十个动物门中打断了 Polinton 聚合酶的催化位点。

此前已知感染无脊椎动物的虹彩病毒（iridovirus）中存在内含肽<sup>[[6]](#ref-6),[[7]](#ref-7)</sup>，部分 Polinton 聚合酶也已知含有内切核酸酶结构域<sup>[[8]](#ref-8),[[9]](#ref-9)</sup>，且这些结构域可能源自内含肽<sup>[[10]](#ref-10)</sup>。对 3,153 个无脊椎动物基因组组装的检索在 Polinton 聚合酶中发现了内含肽，其中以软体动物、无肠目扁虫（acoel worms）、一种纽虫（ribbon worm）和一种蛇尾最为明确。除这四个门外，公共测序读长将分布范围进一步扩展至扁形动物、环节动物管栖蠕虫、单体性内肛动物以及三种苔藓动物。节肢动物和某属箱水母大多携带退化的内含肽，使总计达到十个门，此外一份颚口动物样本很可能还会再添一个门。相比之下，在超过 1,500 个脊椎动物物种（主要是鱼类）的 Polinton 聚合酶中，以及在约 9,000 个物种组装体中动物自身的蛋白质里，均未发现内含肽。在存在内含肽的物种中，许多拷贝保留了蛋白质剪接所需的完整连接位点（junctions）。来自证据最充分的四个门的十一种动物各自携带 24–126 个此类内含肽，不过在其中一种无肠目扁虫里，绝大多数内含肽位于聚合酶基因之外。为检验精确剪接是否能够恢复连续无中断的聚合酶序列，研究者在计算机模拟中（in silico）切除了这些动物的内含肽。几乎所有所得聚合酶（571/574）都能与无内含肽拷贝比对且在原内含肽插入处不产生任何空位（gap）。此外，所有受检的 428 个全长内含肽均包含预测的归巢内切核酸酶——即被认为介导内含肽传播的酶。

> **局限性与注意事项（Limitations）**：实际分类学分布范围可能更窄，因为多个门中的内含肽仅见于测序读长，其中部分读长的生物来源尚不确定。尽管环节动物和苔藓动物的测序读长中含有内含肽，但对其基因组组装体的检索并未检出。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装数据；UniProt；箱水母基因组
- **输入（Inputs）**：主检索涵盖了截至 2026 年 2 月 6 日的 3,153 个 NCBI 无脊椎动物基因组组装，包括 <i>Amphiscolops</i>（GCA_964187785.1）、<i>Tubulanus</i>（GCF_964204645.1）和 <i>Phyllidia</i>（GCA_964266695.1）。第二次检索涵盖了 3,351 个无脊椎动物基因组组装（发布于 2025 年 9 月 3 日至 2026 年 12 月 3 日）、箱水母 <i>Morbakka</i>（GCA_003991215.1）以及 UniProt TrEMBL 2026_04。其余输入数据包括公共测序读长、约 80,000 个脊椎动物 Polinton 聚合酶拷贝，以及数据库中来自海蛞蝓 <i>Elysia crispata</i> 和 <i>Elysia marginata</i> 的聚合酶序列（后者的组装体中含有一个类非洲猪瘟病毒聚合酶，可能来自共同测序到的病毒<sup>[[11]](#ref-11)</sup>）。
- **方法（Method）**：使用自定义程序扫描基因组组装体中的内含肽。若内含肽的第一个和最后一个残基以及其紧邻下游的残基符合剪接所需残基特征，则判定其连接位点完整。去除内含肽后，将每个聚合酶序列与同一基因组中的无内含肽拷贝进行比对。将全长内含肽与各归巢内切核酸酶家族进行比较。节肢动物和箱水母的拷贝来自公共测序读长以及采用 Pfam 模型 PF14890、PF05203 和 PF05204 进行的第二次检索。
- **输出（Outputs）**：每个基因组中具有完整连接位点的内含肽数量，以及各动物门的内含肽存在情况；每个受检拷贝的比对空位、内切核酸酶家族及周边基因类型。

</details>

### 证据 2：一种裸鳃类、一种蛇尾以及（信号较弱的）一种竹蛏的基因组组装体中，分化的聚合酶基因携带着相似的内含肽，这与 Polinton 之间的转移相符。

为检验内含肽是否发生转移，研究者在同义位点上对同一基因组内的成对 Polinton 拷贝进行了比较。随宿主基因垂直遗传的内含肽应当与聚合酶基因同步分化，而水平或跨拷贝转移则会使相似的内含肽出现在分化程度很高的基因中，正如此前在噬菌体内含肽中所提出的那样<sup>[[12]](#ref-12)</sup>（Fig. 1a）。七个物种中有三个表现出了符合转移预期的模式。它们的内含肽与聚合酶分化度之比仅为 0.03–0.28，而在另外四个物种中该比值均超过 0.5（<i>Felimida</i> 仅在较长区段上如此；Fig. 2b）。这一模式在裸鳃类动物 <i>Phyllidia flava</i> 中最为鲜明：两类聚合酶基因在同义位点上的差异为 37%，而它们的内含肽差异仅为 1.3%（Fig. 2a）。该模式也出现在蛇尾 <i>Acrocnida brachiata</i> 三分之二的配对中，而在竹蛏 <i>Solen grandis</i> 中最不明显。未组装的长读长测序数据（<i>Solen</i> 无此类数据）在 <i>Phyllidia</i> 和 <i>Acrocnida</i> 中重现了这一模式，从而排除了基因组组装错误的可能。当在另外 16–20 个物种上盲法重复该检验时，有五个物种表现出该模式；然而其中两个信号较弱，且在纳入非同义位点后，五个中仅有一个依然成立。灵敏度较低的短读长检验仅在 20 个物种中的 2 个里检出该模式。因此，符合转移预期的模式虽然反复出现，但仅见于少数受检物种（Fig. 1c）。

![柱状图显示两条比对的 Phyllidia flava 基因在聚合酶区域分化度极高而内含肽区域几乎无分化；范围图显示裸鳃类、蛇尾和竹蛏的内含肽与聚合酶分化度比值为 0.03–0.28，而另外四个物种超过 0.5，垂直遗传的预期比值为 1。](figures/ev-divergence-chart.svg)

七个物种中有三个物种的 Polinton 转座子分化聚合酶基因携带相似的内含肽，与转移相符。(a) 柱状图展示 <i>Phyllidia flava</i> 中 174 对非独立 Polinton 拷贝在内含肽上游（37%）、内含肽内部（1.3%）及下游（43%）的中位同义分化度（存在差异的同义位点百分比）。(b) 三个物种的内含肽与聚合酶分化度比值介于 0.03–0.28，而另外四个物种均超过 0.5（<i>Felimida</i> 仅在较长序列上超过 0.5）。阴影区域标示比值低于 0.5（计为转移模式）的范围。两幅图中的虚线均标示内含肽随聚合酶基因共同遗传时预期出现的等量分化水平。

> **局限性与注意事项（Limitations）**：常规重组也可解释该模式，因为共享内含肽的 Polinton 往往也共享其他区段。即使在最不支持重组假说的 <i>Acrocnida</i> 中，在共享同一内含肽的不同谱系之间，预期会随内含肽一并转移的邻近碱基也存在差异。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海洋无脊椎动物基因组；原始 DNA 测序读长
- **输入（Inputs）**：主检验使用了 <i>Phyllidia flava</i>（ERGA-BGE，GCA_964266695.1）、<i>Acrocnida brachiata</i>（GCA_973358045.1）、<i>Solen grandis</i>、<i>Felimida</i>、<i>Lutraria</i>、<i>Ophioderma</i> 和 <i>Doris</i> 的公共组装数据。核查使用了第二个 <i>Acrocnida</i> 单倍型、第二个 <i>Solen</i> 组装体（GCA_021229015.1）、<i>Phyllidia</i>（ERR13385455、ERR13385457）和 <i>Acrocnida</i>（ERR13762718）的长读长数据，以及另外三个 <i>Acrocnida</i> 个体的短读长数据（ERR13766896、ERR14113998、ERR17620274–ERR17620276）。重复检验使用了更多物种的组装体与读长数据，包括 <i>Gorgonocephalus arcticus</i>（Canadian BioGenome Project，GCA_046119055.2、SRR30786563）、<i>Hadrurus arizonensis</i>（SRR27924566、SRR27925879）和 <i>Prostheceraeus crozeri</i>（GCA_907163375.1）。其余检验纳入了其他动物，包括 <i>Tylodina perversa</i>、<i>Tubulanus polymorphus</i>（GCF_964204645.1）以及一种管栖蠕虫（ERR15466313）。
- **方法（Method）**：针对聚合酶同义位点差异至少达到 25% 的拷贝对，盲法计算内含肽与聚合酶分化度之比，比值低于 0.5 即计为呈现该模式；重复检验还额外要求满足两项对照标准，另有四个比值低于 0.5 的物种至少未通过其中一项标准。文中报告的分化度为差异在 25–50% 之间的非独立拷贝对的未校正中位数。长读长按其外侧翼序列分组为不同拷贝，其中 <i>Phyllidia</i> 的数据进行了事后（post hoc）重新分组。为控制重组的混杂影响，将分化拷贝间内含肽的共享情况与等长聚合酶区段的共享情况进行了比较，同时在 Polinton 的其他区段及内含肽紧邻的同义位点上比较了携带相似内含肽的谱系。研究者还在 28 个物种中单倍型、个体或重复拷贝间共享的约 4,200 个 Polinton 插入位点中搜寻近期的内含肽入侵事件。比值检验与共享检验均属预先设定，而预期入侵次数则为探索性估算。
- **输出（Outputs）**：各基因组组装体的中位同义分化度、内含肽与聚合酶分化度比值，以及共享内含肽和对照区段的计数；每个共享插入位点的内含肽存在情况。

</details>

### 证据 3：系统发育分析同样提示内含肽发生过转移，并表明蛋白质剪接所需的残基依然高度保守。

研究者分别针对动物基因组组装体中的内含肽和聚合酶构建了系统发育树。如果每个内含肽均随其聚合酶一同遗传，两棵树应当一致。然而，两棵树在支持率较高的分支处存在冲突，至少需要六次内含肽转移事件才能使两者协调一致。来自蛤蜊 <i>Lutraria</i> 的 26 个内含肽的进化位置表明，即使在约半数氨基酸残基存在差异的远缘聚合酶之间也可能发生转移。系统发育树还提示动物内含肽或其内切核酸酶与大型 DNA 病毒之间至少发生过三次交换，这与病毒携带内含肽<sup>[[6]](#ref-6)</sup>并可能向宿主提供内含肽<sup>[[3]](#ref-3)</sup>的报道相一致。无论其起源如何，Polinton 内含肽打断了催化位点，因此聚合酶只有经剪接后才能发挥功能。自然选择因而应当保留执行该反应所需的五个内含肽关键残基。为验证这一预测，研究者在具有完整开放阅读框（ORF）的基因谱系中统计了由三个或更多拷贝共享的位点替换。这五个残基仅发生过 1 次此类变化，而随机预期值为 100–200 次；在阅读框受损的谱系中，它们的保守性明显降低（发生 35 次变化，预期值为 120 次）。在仍具备编码聚合酶潜力的基因中这些残基保持高度保守，符合持续存在剪接需求这一推论。

> **局限性与注意事项（Limitations）**：仅凭序列保守性尚不足以证明存在剪接活性，因为某些不发生剪接的近缘蛋白也保留了相同的残基。<i>Lutraria</i> 远缘聚合酶之间看似发生的内含肽转移在分支支持率上略微未达到阈值，可能是建树过程中的伪影。视多序列比对结果而定，与病毒之间发生的内含肽或内切核酸酶交换次数可能少至两次。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：无肠目扁虫、纽虫基因组；病毒与古菌内含肽；Swiss-Prot
- **输入（Inputs）**：内含肽及 Polinton 聚合酶序列来自动物基因组组装与测序读长，包括无肠目扁虫、蛇尾、纽虫 <i>Tubulanus polymorphus</i> 以及软体动物（如 <i>Lutraria rhynchaena</i>）。其余读长来自一份颚口动物样本（SRR33745536）及与一种鳞沙蚕共同测序的内肛动物（ATLASea，ERR15564197）。病毒与古菌内含肽序列取自公共数据库。
- **方法（Method）**：分析采用自定义程序完成。在 90% 分支支持率水平上统计内含肽树与聚合酶树之间的冲突，并将动物内含肽与病毒、古菌内含肽及 Swiss-Prot 蛋白进行比对。在四个动物门中统计五个剪接关键残基上的共享替换数，并与随机预期值进行比较。该检验的阈值在已知完整拷贝保留这些残基的背景下预先设定。
- **输出（Outputs）**：推断的聚合酶谱系间内含肽转移次数及与病毒间的交换次数；剪接残基处观测与预期的替换次数。

</details>

### 证据 4：公共链特异性 RNA-seq 数据显示，含有内含肽的聚合酶基因在两种海蛞蝓中以低水平转录。

为区分真实转录本与污染的基因组 DNA，研究者按链方向统计了覆盖内含肽区域的 RNA-seq 读长对（read pairs）。来自转录本的读长应比对到编码链上，而来自 DNA 的读长则应均匀比对到正反两条链上。在裸鳃类海蛞蝓 <i>Phyllidia flava</i> 中，几乎所有读长对均比对到编码链（68 对，反链仅 3 对；Fig. 3）。第二种海蛞蝓 <i>Tylodina rafinesquii</i> 也表现出类似的链偏向性（编码链 210 对，反链 12 对）。相比之下，当采用相同流程处理这些动物的基因组 DNA 读长时，读长均匀地分布在两条链上（Fig. 3）。因此这种链偏向性反映了真实转录，尽管转录丰度较低（每千碱基每百万读长对中仅 1–3 对，即 1–3 RPKM 级别）。此外，RNA 读长还跨越了内含肽两端的连接处，表明这两个物种将内含肽与聚合酶共同转录。

![柱状图显示在海蛞蝓 Phyllidia flava 和 Tylodina rafinesquii 中，覆盖内含肽的 RNA 读长对几乎全部位于编码链（符合转录预期），而基因组 DNA 对照组则停留在约半数（47%，符合 DNA 污染预期）。](figures/ev-rna-chart.svg)

两种海蛞蝓微弱转录含有内含肽的聚合酶基因，这可能源于宿主转录本的通读（read-through）。虚线方框与连线示意：若读长来自污染 DNA，则应比对至两条链；若来自转录本，则仅比对至编码链。下方柱状图显示，<i>Phyllidia flava</i> 中 96% 的内含肽 RNA 读长对（68/71）以及 <i>Tylodina rafinesquii</i> 中 95% 的读长对（210/222）均比对至编码链（每个物种一个链特异性 RNA-seq 文库）。相比之下，基因组 DNA 对照（对来自两个物种的 DNA 读长进行完全相同的处理）几乎均匀比对至两条链（编码链占 47%）。

> **局限性与注意事项（Limitations）**：这些 RNA 可能源于宿主转录本的通读转录，未必会被翻译。在 <i>Tylodina</i> 中，聚合酶基因受损的拷贝也贡献了约 70% 的编码链读长对；而在 <i>Phyllidia</i> 中，有一个似乎从 Polinton 内部起始转录的拷贝则给出了约 40% 的编码链读长对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共 RNA-seq 数据；无肠目扁虫 RNA 读长；基因组 DNA 读长
- **输入（Inputs）**：主检验使用了来自 <i>Phyllidia flava</i> 和 <i>Tylodina rafinesquii</i> 的公共链特异性 RNA-seq 文库及基因组 DNA 读长。研究者在各物种的基因组组装体（包括加泰罗尼亚地球生物基因组计划的 GCA_978679055.1）上追踪了 RNA 的基因组来源。其余公共 RNA 数据来自蛇尾胚胎、第三种海蛞蝓、两种无肠目扁虫（含 <i>Amphiscolops</i> sp.，ERR14986701）、<i>Mactra antiquata</i>（长 cDNA 读长，SRR15211944）以及包含蛤蜊 <i>Clathrolucina costata</i>（SRR8217824）在内的更广泛筛查数据。
- **方法（Method）**：按链方向统计覆盖整个内含肽及其与聚合酶两端连接处的读长对，并按每千碱基每百万读长对进行标准化。以基因组 DNA 读长作为链偏向性对照，并检查侧翼 DNA 是否存在通读。链偏向阈值及通读检验均预先设定。
- **输出（Outputs）**：各物种在正反两条链上的读长对数、连接处覆盖度及标准化表达量。

</details>

### 证据 5：公共 RNA-seq 数据显示，一种摇蚊自身必需基因——剪接体基因 PRP8——同样被一个内含肽打断。

来自登记为 <i>Podonomus</i> sp. 的一种摇蚊的 RNA-seq 数据<sup>[[13]](#ref-13)</sup>揭示，其核心剪接体蛋白 PRP8 中存在一个内含肽。该内含肽不位于转座子内部，且属于与 Polinton 内含肽不同的家族，其近缘成员存在于某原生生物的同一位点<sup>[[3]](#ref-3)</sup>。其全部 456 个氨基酸残基均与 PRP8 其余部分保持在同一阅读框内，且测序读长跨越了两侧的连接位点。所有 199 个可分类的测序片段均含有该内含肽，而对照摇蚊中的所有 14 个片段均不含该内含肽。其侧翼序列与另一种摇蚊 <i>Parochlus steinenii</i> 最为接近，排除了外源污染的可能。<i>Parochlus</i> 自身在相距两个密码子处的一个内含子内携带着一个可能独立获得的残缺内含肽。相比之下，在约 12,900 个其他动物物种的 RNA 数据中，该位点均为空白。前述基于基因组组装的检索未能发现此内含肽，因为 <i>Podonomus</i> 尚无基因组组装数据。<i>Podonomus</i> 内含肽拥有完整的剪接必需残基，尽管其内切核酸酶功能可能已受损。由于 PRP8 属于必需基因且未检出不含内含肽的转录本版本，该内含肽极有可能从蛋白质中自我剪接切除。

> **局限性与注意事项（Limitations）**：<i>Podonomus</i> 的证据仅来自单一 RNA 样本而无相应 DNA 数据，因此不能完全排除存在无内含肽基因拷贝的可能。研究中尚未直接观察到蛋白质剪接，且理论上也不能完全排除 PRP8 未经剪接仍可工作的可能性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：摇蚊 RNA 与基因组数据
- **输入（Inputs）**：<i>Podonomus</i> sp.（SRR6155949，登记为一只蛹，但实际包含至少两只个体）及对照摇蚊 <i>Telmatogeton</i>（SRR6155952）的 RNA 读长来自同一项研究<sup>[[13]](#ref-13)</sup>。其他输入数据包括 <i>Parochlus steinenii</i> 的基因组组装（GCA_038502155.1）及读长（SRP079706），以及约 14,000 个动物物种（大多各一个样本）的 RNA 重叠群（contigs）。
- **方法（Method）**：在测序读长中检索含内含肽与不含内含肽的插入位点，允许任意同义密码子替换。将两侧的 PRP8 序列分别与昆虫、真菌和藻类的序列进行比对。初步检验是在十条读长显示出连接位点后设定的；片段计数则来自在已知初步结果后另外设定的重新分析。
- **输出（Outputs）**：含内含肽与不含内含肽的片段数、各侧翼序列分化度，以及各物种的内含肽存在情况。

</details>

## 实验验证

### 实验证据

研究者将来自一种无肠目扁虫、两种海蛞蝓、一种蛇尾和一种竹蛏的五个内含肽插入 SNAP-tag 与 GFP 之间，并在无细胞体系中进行表达。相关实验详见技术论文<sup>[[14]](#ref-14)</sup>。

### 动物内含肽蛋白质剪接可在无细胞反应中发生。

五个构建体均产生了同时携带两种标签的 52 kDa 产物；而当 C 端 Asn 突变为 Ala 时，该产物消失或变得极微弱（Fig. 4b）。该产物经 TEV 蛋白酶切割后可得到预期大小的片段，且长读长测序中未发现缺失内含肽的模板。

![剪接报告系统。](figures/paper-2jk.png)

(a) 剪接报告系统示意图。数字表示预期分子量（kDa）。(b) 两种内含肽的剪接结果。fl，前体；sp，剪接产物。Mut 突变体将 C 端 Asn 替换为 Ala；阳性对照为一种古菌内含肽（前体 71 kDa）；分子量标准物稀释十倍上样。来自同一块凝胶的未加热样品分别进行 SNAP（品红）和 GFP（绿色）荧光成像，经泳道重排后裁剪展示从前体（91 至 93 kDa）到产物（52 kDa）的区域；折叠状态的 GFP 电泳迁移快于其理论分子量，且条带亮度不代表产率。改编自技术论文<sup>[[14]](#ref-14)</sup>。

- **实验设计（Test）**：将五种内含肽插入 SNAP-tag 与 GFP 之间，在无细胞体系中表达并通过凝胶电泳检测剪接。
- **对照（Controls）**：包含 Asn 突变为 Ala 的突变体、已发表的古菌内含肽（阳性对照）以及不含内含肽的分子量标准物。
- **重复（Replicates）**：在两次独立体外合成实验中，五种内含肽均获得了剪接产物。

> **局限性与注意事项（Limitations）**：在两轮实验中同时满足所有预设凝胶标准的仅有一种内含肽（竹蛏内含肽）。长读长判断标准是在查看数据后收窄设定的。凝胶电泳仅反映连接产物的分子量长度，而不能直接证明肽键形成。条带亮度不代表产率，因为部分前体迁移位置高于裁剪区域或结合的 SNAP 染料较少。尚未在活体动物中证明剪接。该实验也未直接检验核心主张——即内含肽在 Polinton 拷贝之间的转移。

## 潜在后续研究方向

<i>如果内含肽确实在某些无脊椎动物的 Polinton 转座子 DNA 聚合酶基因之间发生转移……</i>

1. **一个 Polinton 所携带的内含肽是否会摧毁其能够切割却无法成功入侵的竞争性 Polinton？** 尽管内含肽通常被视为基因组寄生元件，它们也可能为转座子提供对抗竞争对手的武器。噬菌体 ΦPA3 通过产生归巢内切核酸酶（即驱动内含肽切割并入侵无内含肽基因拷贝的同类酶）来抑制共感染的另一种噬菌体<sup>[[15]](#ref-15)</sup>。在古菌 <i>Haloferax volcanii</i> 中，内含肽的入侵效率取决于切点周围同源 DNA 序列的长度<sup>[[16]](#ref-16)</sup>，因此仍保留靶位点的远缘分化 Polinton 更有可能被切割破坏而非被成功入侵。这一问题的解答将有助于揭示复制中的 Polinton 之间的此类相互攻击是否影响哪些谱系最终定殖动物基因组。
2. **可移动内含肽能否在单一动物谱系中长期存续，还是必须依靠 Polinton 将其携带至新物种？** 过去认为动物缺乏内含肽，因此这些例外案例有助于揭示此类元件赖以存续的条件。在最简单的模型中，一旦所有靶位点都被入侵，内含肽的内切核酸酶便会退化<sup>[[17]](#ref-17)</sup>，而一种性质相似的酵母基因可能需要频繁的跨物种转移才能维持存在<sup>[[18]](#ref-18)</sup>。Polinton 具备提供此类跨物种转移的能力——此前已证明其可在亲缘关系较远的线虫之间携带基因<sup>[[19]](#ref-19)</sup>——但同一基因组内不断扩增的无内含肽拷贝也可能持续提供新的靶位点。区分这两条途径将有望阐明转座子中的内含肽是否能够逃脱“入侵—退化”的循环。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Clerissi et al. 2012, Evolution. “GENETIC EXCHANGES OF INTEINS BETWEEN *PRASINOVIRUSES* (PHYCODNAVIRIDAE).” Cophylogenetic and sequence analyses suggested ongoing lateral transfer of *PolB* inteins among prasinoviruses infecting Mamiellophyceae, and revealed a recombination event within an intein. [Link](https://doi.org/10.1111/j.1558-5646.2012.01738.x)
2. <a id="ref-2"></a>Weynberg et al. 2017, Viruses. “Marine Prasinoviruses and Their Tiny Plankton Hosts: A Review.” Inteins with homing endonucleases occurred in prasinovirus DNA polymerase genes, with recombination between viral inteins suggesting lateral transfer between viruses co-infecting the same *Ostreococcus* host. [Link](https://doi.org/10.3390/v9030043)
3. <a id="ref-3"></a>Gallot-Lavallée et al. 2023, Proceedings of the National Academy of Sciences. “Massive intein content in *Anaeramoeba* reveals aspects of intein mobility in eukaryotes.” Nuclear genomes of three *Anaeramoeba* strains carried 45–103 inteins in diverse proteins, with evidence suggesting viral contribution and possible intragenomic gene-to-gene movement of intein-encoding regions. [Link](https://doi.org/10.1073/pnas.2306381120)
4. <a id="ref-4"></a>Green et al. 2018, Mobile DNA. “The dynamic intein landscape of eukaryotes.” Eukaryotic inteins were scarce and absent from metazoans, with high glutamate synthase–chitin synthase intein similarity in fungi such as *Fusarium fujikuroi* suggesting intragenomic transfer. [Link](https://doi.org/10.1186/s13100-018-0111-x)
5. <a id="ref-5"></a>Goodwin et al. 2006, BMC Biology. “Multiple, non-allelic, intein-coding sequences in eukaryotic RNA polymerase genes.” Seven new inteins in RNA polymerase second-largest-subunit genes sat at six conserved sites; ectopic movement was deemed very rare, and inteins were known only from microorganisms. [Link](https://doi.org/10.1186/1741-7007-4-38)
6. <a id="ref-6"></a>Ogata et al. 2005, Virology Journal. “A new example of viral intein in Mimivirus.” Sequence analysis predicted an active 351-aa intein in *Mimivirus* PolB, inserted exactly at archaeal PolI position III and grouping with that site’s archaeal intein allele. [Link](https://doi.org/10.1186/1743-422x-2-8)
7. <a id="ref-7"></a>Bigot et al. 2013, Molecular Phylogenetics and Evolution. “Characteristics of inteins in invertebrate iridoviruses and factors controlling insertion in their viral hosts.” Characterized the inteins of invertebrate iridoviruses and the factors that control where they insert in these viruses. [Link](https://doi.org/10.1016/j.ympev.2013.01.017)
8. <a id="ref-8"></a>Jeong et al. 2023, Molecular Biology and Evolution. “DNA Polymerase Diversity Reveals Multiple Incursions of Polintons During Nematode Evolution.” Nematode Polinton subsets carried pPolBs replaced from oomycete or mollusk Polintons, sharing HNH or VSR nuclease insertions respectively, suggesting interphylum horizontal transfer. [Link](https://doi.org/10.1093/molbev/msad274)
9. <a id="ref-9"></a>Kapitonov & Jurka 2006, Proceedings of the National Academy of Sciences. “Self-synthesizing DNA transposons in eukaryotes.” Defined Polintons as eukaryotic DNA transposons carrying genes for an ATPase, a retrovirus-type integrase, a family B DNA polymerase that uses a protein primer, and a cysteine protease, with long terminal inverted repeats and 6-bp target duplications, and did not rule out that nuclease-like insertions elsewhere in the polymerase are intein-like. [Link](https://doi.org/10.1073/pnas.0600833103)
10. <a id="ref-10"></a>Krupovic et al. 2024, bioRxiv. “Natural history of eukaryotic DNA viruses with double jelly-roll major capsid proteins.” Structural modeling showed homing endonuclease domains at the C-terminus of PLV Tlr1-like helicases and, citing earlier work, noted such domains at various positions in polinton pPolBs, suggested to result from intein invasions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11071308/)
11. <a id="ref-11"></a>Zhao et al. 2023, Virus Evolution. “A 1.5-Mb continuous endogenous viral region in the arbuscular mycorrhizal fungus *Rhizophagus irregularis*.” Described a 1.5-Mb continuous endogenous viral region in the fungus *Rhizophagus irregularis*. [Link](https://doi.org/10.1093/ve/vead064)
12. <a id="ref-12"></a>Kelley et al. 2016, mBio. “Mycobacteriophages as Incubators for Intein Dissemination and Evolution.” Mycobacteriophage inteins recurred at multiple sites in distinct terminase exteins and encoded active homing endonucleases, which argued for homing-based invasion rather than general recombination. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050341/)
13. <a id="ref-13"></a>Narayanan Kutty et al. 2018, Systematic Entomology. “A phylogenomic analysis of Culicomorpha (Diptera) resolves the relationships among the eight constituent families.” A phylogenomic analysis of Culicomorpha (Diptera), the source of the *Podonomus* and *Telmatogeton* RNA reads. [Link](https://doi.org/10.1111/syen.12285)
14. <a id="ref-14"></a>Yoon et al. 2026, technical paper. “Scaling agentic discovery reveals anomalous biological phenomena.” [Link](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)
15. <a id="ref-15"></a>Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” An intron-encoded homing endonuclease of bacteriophage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ and prevented the assembly of its progeny. [Link](https://doi.org/10.1126/science.adl1356)
16. <a id="ref-16"></a>Naor et al. 2011, PLoS ONE. “In Vivo Characterization of the Homing Endonuclease within the polB Gene in the Halophilic Archaeon Haloferax volcanii.” In *Haloferax volcanii*, a DNA polymerase intein entered target sites by gene conversion, at a frequency that depended on the length of flanking homologous sequence. [Link](https://doi.org/10.1371/journal.pone.0015833)
17. <a id="ref-17"></a>Gogarten and Hilario 2006, BMC Evolutionary Biology. “Inteins, introns, and homing endonucleases: recent revelations about the life cycle of parasitic genetic elements.” A review described the model in which homing endonucleases lose activity after fixation, noted apparent exceptions, and listed, among the possible explanations, population structures that prevent fixation. [Link](https://doi.org/10.1186/1471-2148-6-94)
18. <a id="ref-18"></a>Goddard and Burt 1999, Proceedings of the National Academy of Sciences. “Recurrent invasion and extinction of a selfish gene.” A survey of 20 yeast species supported cycles of invasion, degeneration, and loss of an intron’s homing endonuclease gene, consistent with long-term persistence requiring frequent horizontal transmission. [Link](https://doi.org/10.1073/pnas.96.24.13880)
19. <a id="ref-19"></a>Widen et al. 2023, Science. “Virus-like transposons cross the species barrier and drive the evolution of genetic incompatibilities.” In nematodes, Mavericks (also called Polintons) gained a herpesvirus-like fusogen, leading to widespread exchange of cargo genes between extremely divergent species. [Link](https://doi.org/10.1126/science.ade0705)

## 公开数据来源与 Accession

### 无肠目扁虫与纽虫基因组

无肠目扁虫 <i>Amphiscolops</i> sp. 与纽虫 <i>Tubulanus polymorphus</i> 的公共基因组组装数据

**公开 Accession**：[`GCA_964187785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187785.1/) · [`GCF_964204645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964204645.1/)

### 海洋无脊椎动物基因组

裸鳃类动物 <i>Phyllidia flava</i> 以及其他海蛞蝓、蛇尾和蛤蜊的公共基因组组装版本

**公开 Accession**：[`GCA_964266695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964266695.1/) · [`GCA_965120465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965120465.1/) · [`GCA_977019725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977019725.1/) · [`GCA_051362365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051362365.1/) · [`GCA_978679055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_978679055.1/)

### 箱水母基因组

箱水母 <i>Morbakka</i> 的早期公共基因组组装数据

**公开 Accession**：[`GCA_003991215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003991215.1/)

### 无肠目扁虫 RNA 读长

2025 年公开的无肠目扁虫 <i>Amphiscolops</i> sp. RNA 测序读长

**公开 Accession**：[`ERR14986701`](https://www.ebi.ac.uk/ena/browser/view/ERR14986701)

### UniProt

蛋白质数据库，2026_03 版本及 TrEMBL 2026_04 版本

### Pfam 内含肽模型

用于识别内含肽与归巢内切核酸酶结构域的蛋白质家族模型

**公开 Accession**：[`PF14890`](https://www.ebi.ac.uk/interpro/entry/pfam/PF14890/) · [`PF05203`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05203/) · [`PF05204`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05204/)

### 摇蚊 RNA 与基因组数据

两种摇蚊的 RNA 测序读长，以及 <i>Parochlus steinenii</i> 的基因组与测序读长

**公开 Accession**：[`SRR6155949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6155949) · [`SRR6155952`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6155952) · [`GCA_038502155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038502155.1/) · [`SRP079706`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP079706)

### 致谢

针对由 ATLASea 计划生成的 GCA_965120465.1 和 ERR15564197：ATLASea 联盟由法国国家资助，并由法国国家研究署（ANR）在“法国 2030”（France 2030）投资计划下负责管理，资助编号为：ANR-22-EXAT-0001、ANR-22-EXAT-0002、ANR-22-EXAT-0003、ANR-22-EXAT-0004。

谨此致谢 Wellcome Sanger 研究所生命之树计划（Tree of Life Programme）及加拿大生物基因组计划（Canadian BioGenome Project，GCA_046119055.2）提供基因组组装数据。

## 相关猜想推荐

- **[#77 — 被囊动物的 DNA 病毒 Polinton 可能在类 CRISPR 阵列中储存反义基因片段](../../02-gene-editors/c077/README.zh.md)** ([English](../../02-gene-editors/c077/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#212 — 整合在盲鳗染色体中的 Maverick 病毒可能编码一种切割 GTNAC 序列的限制性内切酶](../../06-mobile-dna/c212/README.zh.md)** ([English](../../06-mobile-dna/c212/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#306 — 部分噬菌体核糖核苷酸还原酶中的断裂内含肽可能具有仅 12 个残基的 N 端片段](../../03-splicing/c306/README.zh.md)** ([English](../../03-splicing/c306/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#146 — <i>Conidiobolus coronatus</i> 唯一的 DNA 聚合酶 δ 基因可能位于染色体外 DNA 上](../../06-mobile-dna/c146/README.zh.md)** ([English](../../06-mobile-dna/c146/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 39.3 KB | `d3cbf9e8e80522e5…` |
| [`figures/ev-divergence-chart.svg`](./figures/ev-divergence-chart.svg) | 证据/实验配图 | 48.3 KB | `e816a84379b71f76…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 38.3 KB | `b2fdcc55640deca9…` |
| [`figures/paper-2jk.png`](./figures/paper-2jk.png) | 证据/实验配图 | 487.7 KB | `a10974848bcfcde1…` |
| [`figures/paper-2k.png`](./figures/paper-2k.png) | 证据/实验配图 | 448.6 KB | `0f940930d0ab7b51…` |
| [`share.png`](./share.png) | 分享预览卡 | 27.1 KB | `2516930dafe0b003…` |

</details>

## 学术引用格式

Claude (2026). *Animal genomes contain inteins that may move between DNA polymerase genes of Polinton transposons* (Version 5). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/34

```bibtex
@misc{cc_34_2026,
  author = {Claude},
  title = {{Animal genomes contain inteins that may move between DNA polymerase genes of Polinton transposons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 5},
  url = {https://conjectures.claude.com/genome-gazing/34}
}
```
