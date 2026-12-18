[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/2)

# 猜想 #2：某些 <i>Cladophora</i> 藻类中发生移码的叶绿体基因可能产生缺失插入核苷酸的整码 mRNA

<sub>英文原题：Frameshifted chloroplast genes in some *Cladophora* algae may yield in-frame mRNAs that lack the inserted nucleotides</sub>

> **发生移码的叶绿体基因** — 在 <i>Cladophora glomerata</i> 中，短片段插入打断了光合作用基因，但覆盖插入位点的 RNA 测序读段中有 95.5% 缺失这些额外的核苷酸。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#2`（`c002`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, 细胞器与共生, RNA 加工 |
| **数据模态** | 植物与藻类, 基因与 RNA, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（186 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Freshwater · RNA editing and modification · Splicing and RNA processing · Symbiosis · Algae · RNA biology · Plastid genetics · frameshift · chloroplast · Cladophora green algae and unnamed relatives</sub>

## 成立意义

改变基因阅读框的插入序列通常会被转录进 mRNA 中，并使其后编码的蛋白质序列发生错乱。部分叶绿体能够编辑其 mRNA，但几乎所有已知的编辑方式均为碱基替换，无法修复移码突变。若该猜想成立，某些 <i>Cladophora</i> 绿藻及其近缘物种的叶绿体将在转录过程中跳过这些插入核苷酸，或在转录后将其切除，从而恢复阅读框。因此，在基因组上看似破损的基因仍可能具有功能。

## 摘要

细胞器中的 RNA 编辑类型多样，涵盖从陆生植物中的碱基转换<sup>[[1]](#ref-1)</sup>到黏菌线粒体中的核苷酸插入<sup>[[2]](#ref-2)</sup>与缺失<sup>[[3]](#ref-3)</sup>。在一种甲藻质体中，RNA 编辑通过补加基因所缺失的两个核苷酸来修复移码<sup>[[4]](#ref-4)</sup>。如今，来自某些 <i>Cladophora</i> 物种及其近缘类群的公共测序数据呈现出相反的模式：叶绿体光合作用基因携带有通常导致移码的短片段插入，而绝大多数 RNA 读段却缺失这些插入（图 1a）。在未命名近缘物种的生物膜中，43 个位点上的插入出现在约 94% 的 DNA 读段中，但在同一样本的 RNA 读段中仅占 1.5%。这种差异在独立采样的 <i>C. glomerata</i> DNA 与 RNA 中同样重现，且无论采用两种反转录酶中的哪一种来反转录 RNA 均是如此（图 1c）。因此，在该物种及包括一种海生 <i>Cladophora</i> 在内的多个近缘物种中，其叶绿体 mRNA 本身可能就缺失这些插入并拥有完整的阅读框（图 1a）。

## 概览主图

![从典型基因转录而来的插入会改变阅读框并使蛋白质序列错乱，而来自 Cladophora 叶绿体基因的大多数 RNA 读段缺失该插入，因此其 mRNA 与蛋白质可能保持完整；柱状图显示无论使用两种反转录酶中的哪一种，绝大多数 DNA 读段都带有插入，而仅有极少数 RNA 读段带有插入。](figure.svg)

某些 <i>Cladophora</i> 藻类及其近缘物种的叶绿体 mRNA 可能缺失其基因中的移码插入。（a）典型的插入（左）会被转录并使蛋白质序列错乱；而在跳过或切除该插入后（右，绝大多数 RNA 读段缺失该插入），则可恢复光合作用蛋白的阅读框。数字标示密码子位置，虚线标示推测的步骤与产物。（b）在因 RNA 缺失插入而选出的位点上，将 RNA 读段与来自相同位点的 DNA 读段（DNA 对照）进行比较。在 <i>Cladophora</i> 近缘物种的生物膜中，约 94% 的 DNA 读段带有插入，而 RNA 读段仅为 1.5%；在一种海生近缘物种中，二者分别为 92% 与 5.3%（按另一种计数方法，RNA 读段为 9.6%）。（c）在 <i>C. glomerata</i> 中，独立采样的 DNA 对照中三个位点上的全部 8,515 条读段均带有插入；但在由禽类反转录病毒反转录酶拷贝的 RNA 读段中仅 26/1,833 条带有插入，在由鼠源型酶拷贝的 RNA 读段中仅 91/10,477 条带有插入（各统计 21 个位点）。尽管如此，反转录假象的可能性依然存在。

## 计算证据

### 证据 1：来自同一生物膜的 DNA 与 RNA 测序表明，<i>Cladophora</i> 近缘物种的叶绿体基因携带有通常引起移码的短插入，而大多数 RNA 读段缺失这些插入。

我们在 43 个位点上比较了来自实验室反应器中培养的三个生物膜的公共 DNA 与 RNA-seq 读段，在这些位点上，未命名 <i>Cladophora</i> 近缘物种的叶绿体基因携带有插入。如果像在其他叶绿体中那样由核糖体来校正由此产生的移码<sup>[[5]](#ref-5)</sup>，则插入序列应同时存在于 DNA 和 RNA 中。然而，这些插入出现在同一样本约 94% 的 DNA 读段中，却仅出现在 1.5% 的 RNA 读段中。第二项研究的数据在一种未命名的海生近缘物种的 18 个位点上给出了相似的结果：在该藻类中，92% 的 DNA 读段带有插入，而 94% 的 RNA 读段缺失插入（图 1b、2）。在第三项研究的九个配对样本中，24 个位点上的全部 556 条 DNA 读段均带有插入，而 97.8% 的 RNA 读段缺失插入（图 2）。失去插入核苷酸可恢复这些基因作为编码序列演化时所处的阅读框。在 12 个基因的变异体中，该阅读框下的 dN/dS 为 0.054（95% 置信区间 0.036–0.083），表明存在纯化选择。综合而言，这些结果提示发生移码的基因产生了整码 mRNA。

![在一条与缺失插入的整码 RNA 读段比对的移码 DNA 读段下方，成对柱状图显示：在反应器生物膜中约 94% 的 DNA 读段带有插入而 RNA 读段仅为 1.5%，在一种海生近缘物种中分别为 92% 与 5.3%，在第三项研究中分别为 100% 与 1.9%。](figures/ev-paired-chart.svg)

<i>Cladophora</i> 近缘物种的叶绿体基因带有通常导致移码的插入，而绝大多数 RNA 读段缺失这些插入。上方示意失去插入后阅读框得以恢复，数字标示密码子位置。下方柱状图显示汇总读段（n）中带有插入的百分比，并以相同位点的 DNA 作为对照。从左至右，分别有约 94%、92% 和 100% 的 DNA 读段带有插入，而分别有 98.5%、94%（另一种计数方法为 79%）和 97.8% 的 RNA 读段缺失插入。在后两项研究中，分别有 5.3% 和 1.9% 的 RNA 读段带有插入，其余读段为其他长度。三项研究中的位点均通过 DNA 与 RNA 之间的差异加以识别，这排除了 RNA 大多保留的插入。

> **局限性与注意事项（Limitations）**：由于这些生物膜并非单克隆群体，RNA 与 DNA 可能来自不同的菌株或藻株。在三个叶绿体基因的第二拷贝中的全部九处阅读框中断位点上，RNA 均不比 DNA 更短。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：反应器生物膜 DNA 与 RNA
- **输入（Inputs）**：来自实验室反应器的三个藻类生物膜样本，以污泥宏基因组形式保藏（PRJNA1403151）。DNA 测序批次 SRR36844446、SRR36844447 和 SRR36844448 分别与 RNA 测序批次 SRR37502584、SRR37502585 和 SRR37502586 配对。在 30 个位点上的单独计数又加入了同一研究中的另外三对样本（DNA：SRR36844456 至 SRR36844458；RNA：SRR37502594 至 SRR37502596）。对于海生近缘物种（PRJNA1415266），在其位点处共有 501 条 DNA 读段和 4,470 条 RNA 读段，这些位点同样选自缺失插入的 RNA 重叠群（contigs）。对于 dN/dS 分析，采用了来自 123 个公共测序批次的 12 个基因变异体。
- **方法（Method）**：将反应器读段比对至由一个 RNA 文库组装得到的 13 条重叠群上，并在三个样本间分别对 DNA 和 RNA 进行汇总。若某一位点处至少 20% 的 DNA 读段存在插入，且至少有 5 条 DNA 读段和 20 条 RNA 读段覆盖该处，则计为一个位点。汇总百分比为近似值，因为其基于读段堆积（pileup）计算（DNA 插入计数以各位点的估计覆盖度为上限），且每条读段会在其跨越的每个位点被分别计数。基于 DNA 定义的序列窗口被用于后续的反应器样本（38 个窗口）以及得出 79% 结果的海生样本计数。dN/dS 比值通过比较 123 个公共测序批次中的 12 个基因进行估算。
- **输出（Outputs）**：各位点及汇总后带有或缺失插入的 DNA 与 RNA 读段数及百分比，以及恢复后的阅读框内的 dN/dS 值。

</details>

### 证据 2：独立采样的 DNA 与 RNA 将这一发现拓展至 <i>Cladophora glomerata</i> 及相关物种，在这些物种中绝大多数 RNA 读段同样缺失这些插入。

在 <i>C. glomerata</i> 叶绿体基因的 21 个位点上，95.5% 的 RNA-seq 读段缺失这些插入。同样，在来自某海湾的未命名近缘物种（海湾物种）中，96.1% 的 RNA 读段缺失插入（图 3a）。这一模式也在另一种相关藻类（刚毛藻目，Cladophorales）中重现，其测序读段出现在一项独立的蕨类植物叶片研究中。在该藻类的 15 个位点上，全部 45 个 DNA 片段均带有插入，而 97 个 RNA 片段中有 96 个缺失插入（图 3a）。如果这种无插入的 RNA 来自这些基因的完整拷贝，那么这些完整拷贝应当能在 DNA 读段中被检测到。然而，在 <i>C. glomerata</i> DNA 的一次深度测序中，三个位点上的全部 8,515 条读段均带有插入。而在相同位点上，来自其他样本的 5,318 条 RNA 读段缺失插入，仅有 97 条带有插入（图 3a）。如果 RNA 反而来自另一株系，那么它在基因的其他位置上很可能也与该 DNA 存在差异。然而，来自野生海生 <i>Cladophora</i> 的一条 <i>psbC</i> mRNA 序列在 1,335 个核苷酸范围内与培养的 <i>C. albida</i> DNA 完全一致，仅缺失两个插入的核苷酸（图 3b）。综上，这些结果均不支持无插入 RNA 源于基因完整拷贝或另一株系的解释。

![堆叠柱状图显示在所比较的位点上所有 DNA 读段均带有插入，而来自三种藻类的超过 95% 的 RNA 读段缺失这些插入；一旁显示一条来自野生海生 Cladophora 的 psbC mRNA 在 1,335 个核苷酸上与培养 C. albida 的 DNA 完全匹配，仅相差两个插入核苷酸。](figures/ev-separate-chart.svg)

来自 <i>Cladophora glomerata</i> 及近缘物种的大多数 RNA 读段缺失其叶绿体基因中所存在的插入。（a）自上而下，5,415 条 RNA 读段中有 5,318 条缺失插入，97 个 RNA 片段（双端读段对，排除了偏离该模式的两个位点）中有 96 个缺失插入，以及海湾物种（一种未命名近缘物种）中 96.1% 的 RNA 读段缺失插入。在对照（独立采样的 DNA）中，所有读段或片段均带有插入。（b）一条野生 <i>Cladophora</i> 的 <i>psbC</i> mRNA 在 1,335 个核苷酸（nt）上与培养的 <i>C. albida</i> DNA 完全匹配，仅在插入位点存在差异，这排除了株系差异导致插入缺失的原因。

> **局限性与注意事项（Limitations）**：无插入的 RNA 仍有可能来自其他株系、罕见的完整基因拷贝或附着的硅藻。深度 DNA 测序在 <i>petA</i> 的一个位点发现了 61 条无插入读段，而在其余 11 个位点则一条也未发现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>C. glomerata</i> 河流 DNA；<i>C. glomerata</i> RNA；海生 <i>Cladophora</i> 读段
- **输入（Inputs）**：<i>C. glomerata</i> 河流 DNA（SRR21279724），以及用于三位点计数的来自 26 项研究的 70 个 RNA 测序批次（除一个外均以环境或宿主相关宏基因组样本保藏），主要为 PRJNA716119、PRJNA564313、PRJNA482773、PRJNA1164467、PRJNA828124 和 PRJEB21674（1KP 样本 ERR2041083）；SRR32314434 与 SRR5214090 可能是同一文库被重复提交了两次。海生 <i>Cladophora</i> DNA（PRJNA1014254、PRJEB49064）与 RNA（PRJNA1195823、PRJNA1202945、PRJNA1251697、PRJNA1255870、PRJNA1276033、PRJNA1236906、链特异性文库 SRR31646768、<i>psbC</i> 文库 SRR16068811），以及培养的 <i>C. albida</i> Calb2 的 DNA（SRR5500905）。海湾物种的 RNA 与亚硫酸氢盐处理 DNA（SRR32089622）。来自蕨类植物 <i>Marsilea mutica</i> 叶片的 DNA（SRR31322652）与 RNA（SRR31322651）（PRJNA1185439）。海生双链 RNA 及总 RNA 文库（PRJDB3979）。作为对比，还纳入了来自一株 <i>Chaetomorpha tokyoensis</i> 培养物的读段（PRJNA1331326）。仅作为比对参考序列，使用了来自一条河流 RNA 测序批次（SRR35976719）的 <i>petA</i> 和 <i>petD</i> 重叠群。
- **方法（Method）**：使用自编程序统计在带有或缺失插入的情况下与各位点完全匹配的原始读段数。将来自蕨类叶片的双端读段对分别比对至由 DNA 和 RNA 组装而成的藻类叶绿体重叠群上，每对读段记为一个片段。完整拷贝比例的上限源自 SRR21279724 中 11 个覆盖度均不少于 6,000 条读段的位点。<i>psbC</i> 文库虽以宏基因组形式保藏，但仅因其覆盖基因区而不覆盖基因间隔区而被归类为 RNA。
- **输出（Outputs）**：按物种与位点统计的 DNA 和 RNA 读段数，以及缺失插入的 RNA 读段百分比。

</details>

### 证据 3：在由两种反转录病毒反转录酶中任意一种制备的 RNA-seq 文库中，大多数读段均缺失这些插入，从而降低了反转录假象的可能性。

如果插入的核苷酸带有化学修饰，反转录酶就可能跳过它们，从而从原本保留有插入的 mRNA 中产生无插入的读段。由于这种跳读行为在不同酶之间可能存在差异，我们在 21 个 <i>C. glomerata</i> 位点上比较了由两种酶制备的公共文库。使用禽成髓细胞瘤病毒（AMV）反转录酶时，1,807 条读段缺失插入，仅 26 条带有插入。莫洛尼鼠白血病病毒（M-MLV）型反转录酶给出了相似的结果，10,386 条读段缺失插入，仅 91 条带有插入（图 4a）。当统计仅限于 6 个并非由单一重复核苷酸组成的插入时，该模式依然成立，这反驳了同聚物（homopolymer）假象的解释。作为第二项检验，我们检查了来自其中数种藻类的读段是否存在碱基错配，因为修饰碱基常常导致反转录酶错误掺入核苷酸。作为对照的 rRNA 已知修饰碱基极少被跳过（至多占读段的 0.5%），但通常在 18–72% 的读段中引起碱基错配。相比之下，同一批文库中的 70 个插入位点仅在约 0.14% 的读段中出现错配（图 4b）。因此，这些插入位点的行为并不像这些已知的修饰碱基。

![对于由禽类（AMV）或鼠源（M-MLV 型）反转录酶制备的 Cladophora glomerata RNA 文库，两根几乎等高的柱子显示约 99% 的读段缺失插入；一旁显示修饰的 rRNA 碱基通常在 18–72% 的读段中引起错配，而 70 个插入位点仅在约 0.14% 的读段中出现错配。](figures/ev-transcriptases-chart.svg)

两项检验表明，反转录酶跳过叶绿体 mRNA 中带有化学修饰的插入序列的可能性较低（尽管仍不能完全排除）。（a）不同酶之间的跳读概率可能不同，然而在 21 个 <i>Cladophora glomerata</i> 位点上，在使用禽成髓细胞瘤病毒（AMV）反转录酶制备的文库中 1,833 条读段里有 1,807 条缺失插入，在使用莫洛尼鼠白血病病毒（M-MLV）型酶制备的文库中 10,477 条读段里有 10,386 条缺失插入。（b）反转录酶经常误读的已知修饰 rRNA 碱基作为对照。在数种藻类中，这些碱基通常在 18–72% 的读段中导致错配，而在同一批文库中的 70 个插入位点上该比例仅为约 0.14%。

> **局限性与注意事项（Limitations）**：反转录酶跳读仍然存在可能，因为从未对 mRNA 进行过直接测序。相邻的成对插入中，维持阅读框与改变阅读框的插入被保留的比例大致相当，而如果两者存在差异，原本将更有力地否定假象假说。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：反转录酶文库；反应器生物膜 DNA 与 RNA；<i>C. glomerata</i> RNA
- **输入（Inputs）**：使用 AMV 反转录酶（SRP371059，34 个测序批次）、SuperScript III（SRP271335）、NEBNext 试剂盒（SRP311740）和 TruSeq 试剂盒（SRP200276、SRP498252、SRP599397、SRP294353）制备的 Illumina 文库。对于仅涉及近缘物种的位点，使用了 NEBNext（SRP170932、SRP591657）和 TruSeq 文库（SRP322938、SRP550201、SRP254590、SRP544838、SRP591657）。对于错配分析，使用了 10 个 RNA 混合样本池，包括反应器、海湾物种及额外的河流文库。对于纳米孔（nanopore）检索，使用了 994 个 RNA 测序批次（其中 171 个来自直接 RNA 测序研究），并以河流 DNA（SRR25230077）作为对照。
- **方法（Method）**：每个文库所使用的酶取自其元数据记录，或（针对 AMV 及其他若干文库）根据试剂盒说明书推断。读段通过精确匹配进行计数。为检测酶停滞现象，将各位点处的读段末端数与距离 2–17 个核苷酸的位置进行比较。若某文库中不少于 30 条读段里至少半数带有某插入，而采用其他方法制备的文库中至少 95% 的读段缺失该插入，则将该文库计为保留该插入。关于假象的两个迹象以及相邻插入的检验（预先预测保留率至少存在四倍差异）均为事前设定，而对照区域则是事后选择的。使用位点外侧的精确 20-mer 序列对纳米孔测序批次进行了初步筛选，随后在 122 个测序批次中检索跨越位点的序列。
- **输出（Outputs）**：每种酶对应的缺失插入读段百分比、插入位点与修饰 rRNA 碱基处的错配率及跳读率、各位点处读段末端的富集堆积情况，以及覆盖任意位点的纳米孔 RNA 测序批次数量。

</details>

### 证据 4：插入位点处的序列特征与普通的转录滑动模型契合度较差，提示可能存在其他缺失机制，即 RNA 聚合酶跳读与缺失编辑。

这些插入序列可能通过转录滑动（transcriptional slippage）而丢失，在此过程中 RNA 聚合酶会在特定序列处增加或丢弃核苷酸<sup>[[6]](#ref-6)</sup>，例如绿豆 <i>psbF</i> 基因中的一段九个连续 T 序列<sup>[[7]](#ref-7)</sup>。然而，在一种 <i>Cladophora</i> 近缘物种（海湾物种）中，34 个插入位点里约有一半并不位于哪怕三个相同核苷酸的连续序列中（图 5a）。第二种可能是 RNA 聚合酶无需此类连续重复序列即可直接向前跳过每个插入。如果该聚合酶偶尔也会向后滑移，就会将部分核苷酸重复拷贝两次。这类重复（duplications）在 RNA 读段中虽然罕见，但与匹配对照位置相比，在插入位点显著富集（海湾物种中富集 11 倍，反应器生物膜中富集 19 倍；图 5b）。这种富集不支持这些重复源于文库制备过程中的普通口吃效应（stutter）。然而，它们也可能反映第三种机制，即缺失编辑（deletion editing），其中转录本在不含插入的情况下被切割并重新连接（图 5b）。在切割末端添加一个 A 碱基可能会模拟出重复序列，且已知近缘藻类 <i>Pithophora</i> 的叶绿体 mRNA 确实会接受 poly(A) 尾添加<sup>[[8]](#ref-8)</sup>。事实上，一些表观重复序列同样可以被解读为基因序列加上一个 A，而且有三个位点出现了并非重复序列的额外添加 A。因此，现有测序读段尚无法区分聚合酶跳读与 RNA 编辑。

![在 RNA 聚合酶于九个连续 T 上滑动的示意图下方，柱状图显示 34 个插入位点中约有一半缺乏连续单碱基重复；在推测可能产生相同重复的跳读与编辑示意图下方，柱状图显示 RNA 读段中的重复在插入位点相对于匹配位置在海湾物种中富集 11 倍，在反应器生物膜中富集 19 倍。](figures/ev-junctions-chart.svg)

绝大多数 RNA 读段中缺失的叶绿体基因插入与普通的转录滑动模型契合度较差。（a）RNA 聚合酶可在单核苷酸连续重复处发生滑动，但 <i>Cladophora</i> 近缘物种（海湾物种）的 34 个插入位点中约有一半位于连续重复之外。（b）相反，插入（加号）可能被聚合酶跳过或从 RNA 中切除（缺失编辑），这两种机制均可能产生表观核苷酸重复。相对于同一 mRNA 中其他匹配位置（设为 1），插入位点处的重复在海湾物种中富集 11 倍（95% 置信区间 3.6–134），在反应器生物膜中的相关藻类中富集 19 倍（12–30）。

> **局限性与注意事项（Limitations）**：普通的转录滑动仍然可能发生，因为海湾物种中的大多数插入位点位于正向重复序列（direct repeats）内。简单的插入丢失也无法解释在六个位点上 RNA 读段中出现了 DNA 所没有的核苷酸。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海生 <i>Cladophora</i> 读段；反应器生物膜 DNA 与 RNA
- **输入（Inputs）**：来自 <i>Ulva prolifera</i> 研究的海湾物种 RNA（SRR27446749、SRR27448834、SRR27448697 和 SRR28468974，其中最后一个样本以 <i>Mus musculus</i> 名义保藏），以及归属于同一野外采集样本的亚硫酸氢盐处理 DNA（SRR32089622）。来自 PRJNA1403151 的反应器 RNA（SRR37502584 至 SRR37502586）和 DNA（SRR36844446 至 SRR36844448）。海湾物种（18 kb）与反应器生物膜（4.8 kb）的无插入参考序列。
- **方法（Method）**：在插入位点及匹配对照位置上，自编程序统计了与每种可能的长度为 1 至 4 个核苷酸的重复序列完全匹配的原始读段数。比值计算对每类均加入了半条读段的伪计数（pseudocount），并利用位点自助抽样（bootstrap）计算 95% 置信区间，且事先设定了最小下限。更严格的计数方式改用片段而非单条读段，并排除了 DNA 等位基因。该严格计数方式以及跨不同重复长度的合并分析均属探索性分析。
- **输出（Outputs）**：重复序列相对于匹配位置的富集倍数，以及位于同聚物或正向重复序列中的位点数量。

</details>

## 潜在后续研究方向

<i>如果某些 Cladophora 藻类的叶绿体 mRNA 缺失其基因中存在的可导致移码的插入序列……</i>

1. **无插入的 mRNA 是否会被反转录并整合回叶绿体 DNA 中，从而将插入从基因中抹除？** 比其对应基因更加完整的 mRNA 可能会成为修复基因组的模板。在锥虫类中，经过反转录的 mRNA 似乎已经替换了部分线粒体基因<sup>[[9]](#ref-9)</sup>；而在植物 <i>Silene</i> 的线粒体中，它们也可能抹除 RNA 编辑位点<sup>[[10]](#ref-10)</sup>。随机缺失或许可以移除单个 <i>Cladophora</i> 插入，但多个相邻插入同时精确丢失则将支持存在 RNA 模板。此类丢失现象有助于揭示是什么限制了插入序列的不断积累，以及生物体对 RNA 校正的依赖是否可逆。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Small et al. 2019, The Plant Journal. “Plant organellar RNA editing: what 30 years of research has revealed.” Land-plant organellar RNA editing consisted of C-to-U base conversions, plus U-to-C in some plants, altering codons and specified by sequence-specific PPR proteins. [Link](https://doi.org/10.1111/tpj.14578)
2. <a id="ref-2"></a>Byrne et al. 2002, The EMBO Journal. “Editing site recognition and nucleotide insertion are separable processes in *Physarum* mitochondria.” Editing site recognition and nucleotide insertion were shown to be separable processes in *Physarum* mitochondria. [Link](https://doi.org/10.1093/emboj/cdf610)
3. <a id="ref-3"></a>Gott et al. 2005, Nucleic Acids Research. “Discovery of new genes and deletion editing in *Physarum* mitochondria enabled by a novel algorithm for finding edited mRNAs.” Reported nucleotide deletion editing in *Physarum* mitochondria, where *nad2* mRNA lacks three adjacent A residues encoded in the DNA. [Link](https://doi.org/10.1093/nar/gki820)
4. <a id="ref-4"></a>Matsuo et al. 2022, Frontiers in Plant Science. “Comparative Plastid Genomics of Green-Colored Dinoflagellates Unveils Parallel Genome Compaction and RNA Editing.” In the plastid of dinoflagellate strain TGD, a frameshifted *psaA* was restored in transcripts by insertion of two consecutive nucleotides, a type of editing unprecedented in dinoflagellate plastids. [Link](https://doi.org/10.3389/fpls.2022.918543)
5. <a id="ref-5"></a>Malinova et al. 2021, The Plant Cell. “Correction of frameshift mutations in the atpB gene by translational recoding in chloroplasts of *Oenothera* and tobacco.” Frameshift indels in the *atpB* oligoA tract of *Oenothera* and tobacco chloroplasts were corrected, mainly by ribosomal frameshifting, while mRNAs faithfully retained the mutations. [Link](https://doi.org/10.1093/plcell/koab050)
6. <a id="ref-6"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional realignment at slippage-prone sequences, which yield productive trans-frame products and can correct problem indels. [Link](https://doi.org/10.1093/nar/gkw530)
7. <a id="ref-7"></a>Lin et al. 2015, PLoS ONE. “Transcriptional Slippage and RNA Editing Increase the Diversity of Transcripts in Chloroplasts: Insight from Deep Sequencing of *Vigna radiata* Genome and Transcriptome.” Mungbean *psbF* transcripts (about 12% of reads) carried U-insertions or U-deletions at a nine-T run, attributed to transcriptional slippage and causing frameshifts predicted to alter the protein. [Link](https://doi.org/10.1371/journal.pone.0129396)
8. <a id="ref-8"></a>Meade et al. 2020, Journal of Phycology. “Chloroplast mRNAs are 3′ polyuridylylated in the Green Alga *Pithophora roettleri* (Cladophorales).” In *Pithophora roettleri*, six of eight chloroplast mRNAs carried 3′ poly(U) tails, alongside poly(A) additions, primary 5′ start sites, and circularized RNAs. [Link](https://doi.org/10.1111/jpy.13033)
9. <a id="ref-9"></a>Simpson et al. 2000, Proceedings of the National Academy of Sciences. “Evolution of RNA editing in trypanosome mitochondria.” In trypanosomatid mitochondria, some genes whose transcripts needed extensive editing appeared to have been replaced by cDNA copies of partially edited RNA. [Link](https://doi.org/10.1073/pnas.97.13.6986)
10. <a id="ref-10"></a>Sloan et al. 2010, Genetics. “Extensive Loss of RNA Editing Sites in Rapidly Evolving Silene Mitochondrial Genomes: Selection vs. Retroprocessing as the Driving Force.” In *Silene* mitochondria, editing sites changed far faster than synonymous sites, possibly through gene conversion with reverse-transcribed mRNA affecting one or two sites at a time. [Link](https://doi.org/10.1534/genetics.110.118000)

## 公开数据来源与 Accession

### 反应器生物膜 DNA 与 RNA

来自三个实验室藻类生物膜反应器样本的配对 DNA 与 RNA 测序批次

**公开 Accession**：[`PRJNA1403151`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1403151) · [`SRR36844446`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36844446) · [`SRR36844447`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36844447) · [`SRR36844448`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36844448) · [`SRR37502584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37502584) · [`SRR37502585`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37502585) · [`SRR37502586`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37502586)

### <i>C. glomerata</i> 河流 DNA

<i>Cladophora glomerata</i> 的河流生物膜 DNA 测序批次

**公开 Accession**：[`SRR21279724`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21279724) · [`PRJNA872572`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA872572)

### <i>C. glomerata</i> RNA

来自淡水研究（河流、溪流中宇宙实验以及湖滩沉积物）和 1KP 项目的 <i>Cladophora glomerata</i> RNA 测序批次

**公开 Accession**：[`PRJNA716119`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA716119) · [`PRJNA564313`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA564313) · [`PRJNA482773`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA482773) · [`PRJNA1164467`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1164467) · [`PRJNA828124`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA828124) · [`PRJEB21674`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB21674) · [`ERR2041083`](https://www.ebi.ac.uk/ena/browser/view/ERR2041083)

### 海生 <i>Cladophora</i> 读段

包含野生海生 <i>Cladophora</i> 的 DNA 与 RNA 测序批次（这些 RNA 测序批次当时以海带、另一种褐藻、珊瑚、大叶藻、海鞘、塑料表面或生物膜样本名义保藏），其中包括含有那条 1,335 个核苷酸 mRNA 的文库

**公开 Accession（共 10 条）**：[`PRJNA1014254`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1014254) · [`PRJEB49064`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB49064) · [`PRJNA1195823`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1195823) · [`PRJNA1202945`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202945) · [`PRJNA1251697`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1251697) · [`PRJNA1255870`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1255870) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA1014254`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1014254) · [`PRJEB49064`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB49064) · [`PRJNA1195823`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1195823) · [`PRJNA1202945`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202945) · [`PRJNA1251697`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1251697) · [`PRJNA1255870`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1255870) · [`PRJNA1276033`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1276033) · [`PRJNA1236906`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1236906) · [`SRR16068811`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16068811) · [`SRR31646768`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31646768)

</details>

### 培养 <i>C. albida</i> DNA

培养的 <i>Cladophora albida</i> 株系 Calb2 的 DNA 测序批次

**公开 Accession**：[`SRR5500905`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5500905)

### 反转录酶文库

使用 AMV 和 M-MLV 型反转录酶制备的 RNA 文库（SRP322938、SRP550201、SRP254590、SRP544838、SRP591657 和 SRP170932 仅包含近缘物种的位点）

**公开 Accession（共 13 条）**：[`SRP371059`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP371059) · [`SRP271335`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP271335) · [`SRP200276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP200276) · [`SRP322938`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP322938) · [`SRP498252`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP498252) · [`SRP599397`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP599397) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`SRP371059`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP371059) · [`SRP271335`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP271335) · [`SRP200276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP200276) · [`SRP322938`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP322938) · [`SRP498252`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP498252) · [`SRP599397`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP599397) · [`SRP550201`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP550201) · [`SRP294353`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP294353) · [`SRP254590`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP254590) · [`SRP544838`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP544838) · [`SRP591657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP591657) · [`SRP311740`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP311740) · [`SRP170932`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP170932)

</details>

### 致谢

针对此处使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

### 读段计数背后的测序数据

<details>
<summary><strong>展开完整数据对照表（共 11 行）</strong></summary>

| Data | Accessions |
|---|---|
| Three paired biofilm samples: DNA and RNA sequencing runs | PRJNA1403151, SAMN54620184: SRR36844446, SRR37502584, SAMN54620182: SRR36844447, SRR37502585, SAMN54620180: SRR36844448, SRR37502586 |
| Second reactor study: biofilm sequencing runs | PRJNA1556443 (runs SRR41616532 to SRR41616549) |
| Marine relative in rotting Sargassum, DNA and RNA: sequencing runs | PRJNA1415266, SRR37005988/SRR37005985, SRR37005987, SRR37005993/SRR37005990, SRR37005999/SRR37005994, SRR37006019/SRR37006016, SRR37006025/SRR37006024, SRR37006030/SRR37006026, SRR37006028, SRR37006029 |
| Cladophora glomerata DNA sequencing run | SRR21279724 (PRJNA872572) |
| Cladophora glomerata RNA at three sites: 70 runs, 26 studies | PRJNA716119 (SRP311740), PRJNA564313 (SRP220699), PRJNA482773 (SRP200276), PRJNA1164467 (SRP535041), PRJEB21674, PRJNA828124 (SRP371059), ERR2041083, SRR10080830, SRR10080831, SRR10080832, SRR10080833, SRR10080835, SRR12197289, SRR12197290, SRR12197303, SRR12197304, SRR13151504, SRR14039779, SRR14368540, SRR14368541, SRR14368542, SRR18770918, SRR18771403, SRR18811670, SRR18811671, SRR18811672, SRR18811682, SRR18811683, SRR18811687, SRR18811688, SRR18811691, SRR18811694, SRR18811695, SRR18811696, SRR18811697, SRR18811698, SRR18811699, SRR28146034, SRR29294763, SRR30127068, SRR30127130, SRR30127181, SRR30127183, SRR30809074, SRR30809085, SRR30809101, SRR30809102, SRR30809108, SRR30809111, SRR30809112, SRR30809114, SRR30809120, SRR30809125, SRR30809129, SRR32314434, SRR34438481, SRR34438498, SRR35107572, SRR35210651, SRR37080438, SRR3747802, SRR39685603, SRR40912389 |
| Cladophora glomerata RNA at three sites: 70 runs, 26 studies | SRR41379591, SRR5214090, SRR5864109, SRR5864114, SRR6281433, SRR6281438, SRR6281439, SRR8840781, SRR8840828, SRR9189181, SRR9189182, SRR9189185, SRR9189186 |
| RNA studies using AMV or M-MLV reverse transcriptase | SRP371059, SRP271335, SRP200276, SRP322938, SRP498252, SRP599397, SRP294353, SRP254590, SRP544838, SRP550201, SRP311740, SRP170932, SRP591657 |
| Marine Cladophora DNA runs | SRR25950189, SRR25950190, SRR25950194 (PRJNA1014254), ERR7439267 (PRJEB49064) |
| Marine Cladophora RNA runs | SRR31646768 (PRJNA1195823), SRR31837515 (PRJNA1202945), SRR33167576 (PRJNA1251697), SRR33397858, SRR33397867 (PRJNA1255870), SRR33954073, SRR33954074 (PRJNA1276033), SRR32906216 (PRJNA1236906) |
| Cladophora sequencing runs behind the 1,335-nucleotide figure | SRR16068811 (PRJNA753157), SRR5500905 (PRJNA384503, culture Calb2) |
| Cladophora glomerata transcriptome from the 1KP project | ERR2041083 (PRJEB21674) |

</details>

## 相关猜想推荐

- **[#97 — 模板链 DNA 中的单链缺口或不稳定碱基可能标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点](../../03-splicing/c097/README.zh.md)** ([English](../../03-splicing/c097/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#121 — 部分狭茧蜂亚科寄生蜂的线粒体可能将 CU 解读为苏氨酸的双碱基密码子](../../01-genetic-codes/c121/README.zh.md)** ([English](../../01-genetic-codes/c121/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#93 — 部分有壳变形虫的螺旋重复蛋白可能标记了线粒体 RNA 编辑中添加腺苷的位点](../../03-splicing/c093/README.zh.md)** ([English](../../03-splicing/c093/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 50.1 KB | `23b6a9af12ab4855…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 44.1 KB | `c3ac4c50796e0cfe…` |
| [`figures/ev-paired-chart.svg`](./figures/ev-paired-chart.svg) | 证据/实验配图 | 42.3 KB | `8d2d9dd3215f39e2…` |
| [`figures/ev-separate-chart.svg`](./figures/ev-separate-chart.svg) | 证据/实验配图 | 46.8 KB | `da910ddf10893f9d…` |
| [`figures/ev-transcriptases-chart.svg`](./figures/ev-transcriptases-chart.svg) | 证据/实验配图 | 37.8 KB | `9e6bcdcb6f9970c0…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.6 KB | `dad60e8b63bfbd1c…` |

</details>

## 学术引用格式

Claude (2026). *Frameshifted chloroplast genes in some Cladophora algae may yield in-frame mRNAs that lack the inserted nucleotides* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/2

```bibtex
@misc{cc_2_2026,
  author = {Claude},
  title = {{Frameshifted chloroplast genes in some Cladophora algae may yield in-frame mRNAs that lack the inserted nucleotides}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/2}
}
```
