[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/120)

# 猜想 #120：部分未培养 DNA 病毒可能以 7-bp 步长组织其基因组长片段

<sub>英文原题：Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps</sub>

> **病毒 DNA 中的七碱基对步长** — 在四种病毒中，表观 DNA 断裂轻微偏向每第七个碱基，且其海洋近缘病毒中的大多数短基因盒长度均可被 7 整除。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#120`（`c120`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 基因组重排, 染色体生物学 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, DNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（24 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Freshwater · Soil · Phages and archaeal viruses · Chromosomes · Recombination · Virology · Genomics · DNA periodicity · metagenomic viruses · recombination cassettes · Uncultured peat, lake-, and marine-sediment DNA viruses</sub>

## 成立意义

编码序列以整密码子为单位改变长度，而其他序列通常被认为可以自由改变长度。麻疹病毒（Measles virus）是一个例外，因为一种蛋白质会以固定步长包被其 RNA，基因组必须跨越整数个步长。如果这一猜想成立，部分 DNA 病毒同样会以固定步长组织其基因组的长片段。在这里，一种包被蛋白同样可能设定这些步长，从而引导 DNA 发生断裂和重组的位置。此类基因组将在阅读框之外携带第二种“框架”。

## 摘要

DNA 可以按规则间隔被切割 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，且部分病毒基因组会以规则步长改变长度 <sup>[[3]](#ref-3)</sup> 或含有周期性序列基序 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。来自未培养病毒的宏基因组数据如今揭示了上述三种模式的迹象，且每种模式均呈现 7-bp 周期。在来自泥炭和湖泊沉积物的四种病毒中，被解读为 DNA 断裂的测序读段（read）末端轻微偏向每第七个碱基，并在长片段上保持单一相位（register/phase）。在这些病毒的海洋近缘种中，950 个基因盒（gene cassette，即选定重组位点之间的区段）中有 89% 的长度可被 7 整除，而随机预期仅为 14%。在这些近缘病毒的一个分支中，基因盒之外的部分基因组倾向于以 7 bp 的倍数改变净长度，且在其中一条链的每第七个碱基处出现胞嘧啶耗竭。综合来看，这些模式表明部分 DNA 病毒可能以 7-bp 步长组织其基因组，且这种步长在数十千碱基（kb）范围内保持同相（Fig. 1a）。

## 概览主图

![与典型 DNA 不同，泥炭和湖泊病毒在每第七个碱基处存在轻微过量的断裂，而其海洋近缘种的基因盒长度大多为 7-bp 的整数倍，这提示基因组每 7 bp 被一种蛋白质（虚线）包被；柱状图显示该周期出现在全部四种病毒中，而在 82 条对照序列中均未出现，且 89% 的病毒基因盒长度可被 7 整除，而细胞 DNA 区段仅为 11%。](figure.svg)

部分 DNA 病毒可能以 7-bp 步长组织其基因组。（a）在泥炭和湖泊病毒中，被解读为断裂的测序读段末端（箭头所示）轻微偏向每第七个碱基。在海洋近缘病毒中，大多数基因盒（选定重组位点之间的区段）的长度可被 7 整除。这两种模式均提示存在跨数十千碱基保持同相的步长，且可能由一种尚未证实的包被蛋白（虚线）所设定。（b）7-bp 断裂周期出现在最初用于定义该周期的全部四种病毒中，而在来自显示该病毒周期的文库中的 8 条无关病毒区段和 74 条细菌及古菌重叠群（contig）中均为 0 条。在两种泥炭病毒中，偏好碱基在周期性更强的那条链上占读段末端的 19–24%，而随机预期为 14%。（c）在 950 个以短片段为主的海洋病毒基因盒中，有 845 个（89%）的长度可被 7 整除，而在细胞 DNA 中重组位点之间的 282 个对照区段中仅有 30 个（11%），随机预期为 14%。

## 计算证据

### 证据 1：四种泥炭和湖泊沉积物病毒的宏基因组读段末端显示出在长达数十千碱基范围内保持同相的轻微 7-bp 周期。

测序读段的 5′ 末端标志着 DNA 片段的末端，因此被解读为 DNA 断裂并用于周期性扫描。来自同一片泥炭地的三种病毒在每第七个碱基处均出现了读段末端过量（即读段末端周期），来自黄石湖（Yellowstone Lake）的第四种病毒也在一个样本的其中一条链上表现出该周期。对其中三个原始文库进行的盲法重分析再次在全部四种病毒中发现了这一周期，并表明其在长达 25–35 kb 的区段上保持同一相位（Fig. 2a, b）。相比之下，该盲法重分析中的 8 条无关病毒区段均未出现该周期（Figs. 1b, 2b）。在原始泥炭扫描的 29 条对照重叠群（其中包括这 8 条区段）中，有 1 条呈周期性（即 46.5-kb 病毒，属于上述四种病毒之一）；在其余 28 条中（其中 5 条具有 10–12 bp 的读段末端周期），均不存在 7-bp 周期。此外，在三种病毒表现出该周期的三个文库中，74 条细菌和古菌重叠群也均未出现该周期（Fig. 2b），从而排除了文库制备过程中对所有 DNA 产生同等影响的人为假象。在一项验证性测试中，研究者预测其中两种泥炭病毒将在其他文库中的相同位置表现出末端过量，结果两种病毒均符合预测。这些在随机情况下占七分之一末端（14%）的位置，在周期性更强的那条链上占到了读段末端的 19–24%（Figs. 1b, 2a）。在未对其位置作出预测的另一条链上，出现频率最高的位置占 16–19%；在四个区域中的三个区域，该位置与原始文库一致。在另外 16 个文库中的 8 个文库里，其他重叠群的 6 个对照区段在该周期上的得分为 z = −1.3 至 1.7，而这两种病毒长度匹配的区段得分为 10–26。最后，来自第二个湖泊的古 DNA 文库中，另外两个病毒谱系也出现了该周期。

![一段放大的病毒 DNA 显示，在长达 25–35 kb 范围内读段末端以同一相位轻微偏向每第七个碱基；旁侧柱状图显示该周期出现在 4/4 的泥炭和湖泊病毒中，而在 8 条无关病毒区段和 74 条细菌及古菌重叠群中均为 0。](figures/ev-readends-chart.svg)

四种泥炭和湖泊沉积物病毒表现出 5′ 读段末端在每第七个碱基处的轻微过量（7-bp 周期）。（a）该周期沿病毒 DNA 保持单一相位。在两种经重新检测的泥炭病毒中，偏好碱基占据了 16–19% 或 19–24% 的末端（取决于链），而随机预期为 14%。（b）盲法重分析在 4/4 的病毒（其中两种最初作为对照）中发现了该周期，而在 8 条无关病毒区段中为 0/8。在病毒显示出该周期的文库中，该周期在 74 条细菌和古菌重叠群中的出现率为 0/74。

> **局限性与注意事项（Limitations）**：读段末端周期性可能反映了序列特异性的文库化学反应，而非基因组组织方式。四种呈周期性的病毒中有两种原本被设为阴性对照，而一种预期会表现出该周期的病毒却表现微弱，甚至根本没有表现出该周期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；NCBI SRA 测序读段；Illumina 宏基因组重叠群
- **输入（Inputs）**：来自 IMG/VR v4.1 的四条病毒重叠群，其中三条来自泥炭（81.8、55.7 和 46.5 kb；IMGVR_UViG_3300038424_000592、IMGVR_UViG_3300038416_000459、IMGVR_UViG_3300038424_000539），一条来自黄石湖（41.3 kb；IMGVR_UViG_3300031862_000631）。来自马塞尔实验森林（Marcell Experimental Forest）泥炭打断文库（SRR12951266、SRR12951261、SRR13021941、SRR12951270、SRR13021904）和黄石湖沉积物文库（SRR9617644、SRR9617863、SRR9651086、SRR11722086）的双端 151 碱基读段。其他文库包括验证性测试的 16 个文库、来自第二处泥炭地的 6 个文库、另一个项目于 2014 年发布的一个文库（SRA run SRR1157607，BioProject PRJNA221719），以及来自另外两个湖泊沉积物岩芯的单链古 DNA 文库（ENA PRJEB82625、PRJEB80877）。对照为其他病毒重叠群的区段以及 SRR12951266、SRR12951261 和 SRR9617644 中 74 条高丰度细菌和古菌重叠群。
- **方法（Method）**：使用自定义程序统计原始文库中去重后的不同 5′ 读段末端（屏蔽重复序列），并按其前一个碱基进行拆分。对于从 2 到 30 碱基的每一个周期，将末端位置的卡方统计量相对于按周围 4 个或 6 个碱基匹配的零分布转化为 z 分数；对 29 条对照重叠群的评分未采用此碱基匹配。盲法重分析将原始读段比对至 16 条未标记的重叠群，另外两个谱系则通过候选 DNA 包被蛋白的序列谱（sequence profile）检出。对于 55.7-kb 病毒，在一个原始文库（SRR12951261；位置 20–55.5 kb）中发现的相位下，将周期性更强链上的 7-bp 周期振幅与紧接在嘌呤之后的末端比例进行比较。该比较在至少具有 1,500 个该链不同末端的文库中采用 Spearman 相关性检验，且是在 46.5-kb 病毒中观察到类似趋势后预先设定的。验证性测试要求在一种病毒的两个区域中，预测位置处的合并 z ≥ 5，且原始文库中无关周期的 z 低于 4。对阴性对照（81.8 kb）的扫描、对另一对照（46.5 kb）的重分类、相位图谱绘制以及对 17-bp 周期的排除均为探索性分析。对其余病毒的预期以及验证性测试的标准均预先设定，但在设定时已知原始结果。
- **输出（Outputs）**：每条重叠群、每条链、每个文库和每个周期的 z 分数；7 个位置各自所占的读段末端比例；以及沿每条基因组的相位。

</details>

### 证据 2：相关海洋病毒的宏基因组组装揭示了第二种 7-bp 模式，其中大多数短基因盒的长度可被 7 整除。

这四种泥炭和湖泊病毒的海洋近缘种携带重组位点阵列，相邻位点之间的 DNA 被计为一个基因盒。在选定病毒位点之间的 950 个基因盒中，有 845 个（89%）的长度可被 7 整除（Fig. 1c），而随机预期仅为 14%。相比之下，在细胞染色体位点之间的 282 个对照区段中，仅有 30 个区段具有此类长度（在长度不超过 1 kb 的 80 个区段中有 10 个，而 900 个病毒基因盒处于该长度范围内；Figs. 1c, 3）。这一差异可能被高估，因为病毒位点是根据其中央序列从最初揭示该长度模式的数据中筛选出来的。然而，该模式在独立的测试数据中再次出现（在 207 个基因盒中有 169 个，这些已包含在前述 950 个之中；而在发现运行中为 743 个中有 676 个），并且在统计所有病毒和染色体位点时仍有 69% 的区段符合该规律，因此位点的选择本身并未人为制造这一模式。该模式在看似无关的基因盒中也同样成立（在与其他任何基因盒均不共享 16 碱基序列的 241 个基因盒中有 219 个），这排除了共同起源作为其成因的可能。在相关基因盒之间，大多数净长度差异为 7 bp 的倍数（125 例中有 89 例），而单个插入缺失（indel）为 7 bp 倍数的比例仅处于随机水平。因此，这种约束似乎作用于基因盒的总长度，而非单个插入缺失。

![图旁展示以 7-bp 步长测量的基因盒示意图；柱状图显示在长度不超过 1 kb 的海洋病毒基因盒中有 91% 可被 7 整除，1 至 2 kb 为 79%，2 至 5 kb 为 32%，超过 5 kb 的 3 个中为 0，而不超过 1 kb 的细胞对照区段接近随机预期的 14%。](figures/ev-cassettes-chart.svg)

大多数海洋病毒短基因盒的长度可被 7 整除。一个基因盒从前一个重组位点的起始延伸至下一个重组位点的起始（插图）。在位于细胞染色体位点之间、长度不超过 1 kb 的对照区段中，80 个里有 10 个具有此类长度。在按中央序列选定的病毒位点之间的基因盒中，符合该规律的数量分别为：不超过 1 kb 为 817/900，1–2 kb 为 22/28，2–5 kb 为 6/19，超过 5 kb 为 0/3。虚线标示了随机预期的 14%。

> **局限性与注意事项（Limitations）**：重组本身而非所提出的 DNA 包被蛋白，可能解释这一模式，因为该模式在转而编码另一种蛋白的病毒中依然存在。与基于组装的长度不同，长读段（long-read）基因盒长度中仅有 5/17 遵循 7-bp 模式。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA 和 ENA；JGI IMG/M 组装；IMG/VR v4.1
- **输入（Inputs）**：来自 39 个 BioProject 的 66 个沉积物测序运行的组装图（NCBI SRA 和 ENA）。独立测试数据为 957 个 JGI IMG/M 和 ENA 组装、IMG/VR v4.1 以及随机抽取的另外 35 个测序运行。
- **方法（Method）**：使用自定义程序定位匹配 CGTRTAA-N6-TTAYACG（围绕可变 6-bp 间隔区的两个反向 7-bp 半位点）的位点，并从前一个位点的起始到下一个位点的起始测量每个不重复的基因盒。主要计数要求两个位点均具有 15 个选定病毒间隔区之一。将 2 到 24 每个整数的整除性与随机预期进行比较，并以细胞染色体中的位点作为对照。对 66 个测序运行的分析为探索性分析，而针对测试数据的“可被 7 整除”检验则是预先设定的。
- **输出（Outputs）**：每个不重复基因盒的长度、其除以 7 的余数，以及每个数据集、间隔区组别和长度类别中长度可被 7 整除的比例。

</details>

### 证据 3：一个海洋分支中的基因组比较也在基因盒之外的部分基因组中揭示了净长度变化和碱基组成上的 7-bp 模式。

为检验 7-bp 模式是否仅由作用于重组位点的重组酶所施加，研究者在一条 76.9-kb 海洋参考基因组与 8 条相关重叠群之间比较了基因盒之外的 DNA。这些基因组在一条臂上携带复制基因，在另一条臂上携带衣壳基因。在复制臂上，保守区块之间 111 次净长度变化中有 62 次（56%）为 7 bp 的倍数，而在衣壳臂上 50 次中仅有 11 次（22%），随机预期为 14%（两臂之间单侧 <i>P</i> = 5 × 10⁻⁵）。若每个位点仅计一次变化，则计数为复制臂 27/51，而衣壳臂为 9/43。8 条重叠群中有 2 条属于缺乏该模式的姐妹分支（在两条臂共 46 次变化中占 7 次；仅在该分支中发现的 40 次变化中占 2 次）。在其余 6 条重叠群（连同参考基因组共 7 个基因组）中，复制臂的计数为 61/82（74%），而衣壳臂为 10/39（26%）。这 10 次 7 bp 倍数的变化中有 5 次（全部位于同一条重叠群中）是这 6 条重叠群在参考基因组最后 4.4 kb 中展示的全部变化。该区段起始于一个 AAA ATPase 基因，且在 3 条相关重叠群中与复制臂的起点连续相连。将该区段计入复制臂后，数据变为 66/87（76%）对 5/34（15%），而在四种区块定义中最严格的一种下为 53/59（90%）对 3/19。第二个既未排除基因盒也未排除姐妹分支、且仅在一条重叠群中追踪衣壳臂的程序给出了 74/107 对 4/24 的结果。以 7 bp 为倍数的变化（其中很少涉及串联 7-bp 重复）能够保持下游序列处于同一相位，正如三联体插入缺失能够维持阅读框一样。碱基组成在 6 个海洋基因组（5 条完整重叠群和参考基因组的前 17 kb）中也呈现 7-bp 周期，而在 743 条其他病毒重叠群中仅出现于 2 条。在这 6 个基因组中，有一条链在每第七个碱基处出现胞嘧啶耗竭（在每个基因组周期性最强的区段——其中 3 个为全长序列，另 3 个为检视后选取的部分区域——中，该位置胞嘧啶频率为 0.17–0.21，而其他位置为 0.23–0.26），并且这种耗竭在 14–26 kb 范围内保持单一相位。一种完全缺乏重组位点的相关泥炭病毒尽管如此仍与这些海洋基因组共享同一相位，但仅限于其复制臂的两个部分之内。在该臂中，23 个基因连接处中有 15 个保留了该相位，而另一条臂中 4 个连接处均未保留（0/4）。因此，重组位点似乎并非在这些基因组中设定相位的因素。

> **局限性与注意事项（Limitations）**：7-bp 长度模式可能不具有普遍性，因为同一海洋分支之外的近缘种缺乏该模式。来自同一分支的更多基因组表现出比预期更弱的模式，且在另外两种基因组臂定义下，两条臂之间的对比消失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；IMG/M；有尾噬菌体（Tailed phage）基因组
- **输入（Inputs）**：来自 5 个项目的 7 个相关海洋基因组及姐妹分支的 2 条重叠群，来自 IMG/VR v4.1 和 IMG/M 的 9 条海洋重叠群和 1 种泥炭病毒（IMGVR_UViG_3300038429_000542），并以 76.9-kb 骨架 Ga0209977_10000006 作为海洋参考基因组。另有同一分支的 17 个基因组（BioProject PRJNA1162170）和 9 条相关重叠群，以及该分支在 18 个文库中的读段末端。对照为 293 个类似古菌病毒 SPV1 的基因组和 450 个有尾噬菌体。
- **方法（Method）**：使用自定义程序将 8 条重叠群比对到参考基因组。保守区块定义为至少 40 bp 的无空位比对（在另外三种定义中分别为 25、60 和 100 bp）；在相距不超过 1 kb 的连续区块之间测量净长度变化，且多条重叠群共享的变化仅计数一次。排除相距不超过 3 kb 的重组位点之间的区段以及距位点 40 bp 以内的变化。这些规则以及参考基因组 38.5 kb 处两臂之间的单一边界均在该计数之前固定。该边界的位置、姐妹分支的分离以及将最后 4.4 kb 划归复制臂均属探索性分析。这三项均是在观察到这些基因组中的长度变化之后设定的，且后两项是在计数之后应用的。通过卡方检验评估 7 个位置上的碱基组成并表示为 z 分数。z > 4 的重叠群被计为呈周期性，并在 4-kb 窗口中追踪其相位。对 743 个病毒对照的预期预先设定，而泥炭病毒复制臂两部分区域的界定为探索性分析。
- **输出（Outputs）**：每次净长度变化和基因连接处除以 7 的余数、每条重叠群的碱基组成 z 分数，以及每个窗口中胞嘧啶匮乏的位置。

</details>

### 证据 4：基因含量指向一种可能包被 DNA 的小分子碱性蛋白，但两项比较均未将该候选蛋白与读段末端周期显著关联起来。

具有 7-bp 读段末端周期的四种泥炭和湖泊病毒共享编码两种蛋白质的基因，即一种约 77 个残基的碱性蛋白和一种 MCM 样 ATPase（MCM-like ATPase）。仅携带该 ATPase 的 5 条对照重叠群并未表现出该周期，从而使海洋近缘种同样编码的碱性蛋白成为候选蛋白（Fig. 4a）。一种假说是，该蛋白从固定位点沿 DNA 聚合，每亚基占据 7 bp，形成引导断裂和重组的包被（Figs. 1a, 4a）。此类包被在覆盖病毒 DNA <sup>[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9)</sup> 或以 7 个碱基为步长结合 DNA <sup>[[10]](#ref-10),[[11]](#ref-11)</sup> 的蛋白质中有先例可循，并且在副黏病毒（paramyxovirus）RNA 基因组的六核苷酸相位（six-nucleotide phase）中存在平行现象 <sup>[[12]](#ref-12)</sup>。如果该候选蛋白确实形成这种包被，那么编码它的病毒应比其他病毒更常表现出该周期。在第一项比较中，被计为编码该候选蛋白的 43 种病毒中有 4 种呈周期性（其中 38 条检出了该基因，其余 5 条为海洋近缘种的部分重叠群），而缺乏该蛋白的 23 种病毒中为 0/23（Fig. 4b）。在未用于筛选该候选蛋白的第二项比较中，编码该蛋白的另外 42 个物种中有 2 种呈周期性，而 93 条对照重叠群中为 0/93（Fig. 4b）。然而，两项差异均未达到统计学显著性（单侧 <i>P</i> = 0.17 和 0.10）。将采用不同标准的两项比较合并后，仅当纳入最初用于定义该周期的四种病毒时才得到显著差异（<i>P</i> = 0.005）。因此，该候选蛋白与该周期之间的关联仍未得到证实。

![具有 7-bp 读段末端周期的四种病毒编码一种 ATPase 和一种可能包被 DNA 的碱性蛋白，而无该周期的五条对照重叠群仅编码 ATPase；柱状图显示该周期出现在被计为具有该蛋白的 43 种病毒中的 4 种（38 种中检出该基因）对比缺乏该蛋白的 23 种中的 0 种，以及另外 42 个物种中的 2 种对比 93 条对照重叠群中的 0 种，两项差异均不显著。](figures/ev-protein-chart.svg)

一种小分子碱性蛋白可能包被病毒 DNA，但其与 7-bp 周期（测序读段末端偏向每第七个碱基）之间的关联尚未证实。（a）四种呈周期性的病毒同时编码该蛋白和一种 ATPase，而五条非周期性对照重叠群仅编码该 ATPase。虚线轮廓标示了推测的包被亚基。（b）该周期出现在被计为编码该蛋白的 43 种病毒的 9.3% 中（38 种中检出该基因），而缺乏该蛋白的 23 个对照中为 0%；在编码该蛋白的另外 42 个物种中占 4.8%，而在 93 条独立对照重叠群中为 0%。在单侧检验中，两项差异均不显著。

> **局限性与注意事项（Limitations）**：该周期也可能在没有蛋白包被的情况下由基因组包装或修饰碱基产生。一项独立分析险些否定了该候选蛋白作为成因的可能，因为编码它的另外 13 种病毒均未表现出该周期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；已解析的包被蛋白结构；Pfam-A 39
- **输入（Inputs）**：IMG/VR v4.1 中携带候选蛋白的病毒重叠群（43 条，包括未在其上直接检出该基因的 5 条海洋近缘种部分重叠群）和不含该蛋白的病毒重叠群（23 条，其中 1 条每条链的读段末端少于 300 个）、仅含 ATPase 的 5 条重叠群，以及第二组携带候选蛋白的 42 个物种和 93 条对照重叠群。一个温泉沉积物文库（SRR12226569）及 Pfam-A 39。
- **方法（Method）**：使用 phmmer（E < 1e-3）识别共享基因，并用 hmmscan 针对 Pfam-A（E < 50）进行注释；除按谱系纳入的 5 条部分重叠群外，使用 hmmsearch 进行序列谱搜索以发现编码候选蛋白的基因组。43 种病毒和 23 个对照的读段末端采用原始扫描中的卡方统计量（不采用其序列匹配零分布）进行评分（具有该蛋白者 z > 5 计为周期性，对照 z > 6 计为周期性），并采用 Fisher 精确检验比较两组。对 13 种病毒的独立分析仅使用紧接在嘌呤之后的末端。对候选蛋白的选择以及在一个对照（46.5-kb 泥炭病毒；E = 8e-12）中检出其远缘同源物均属探索性分析。
- **输出（Outputs）**：每条重叠群中候选基因的存在情况以及读段末端周期的存在情况。

</details>

## 潜在后续研究方向

<i>如果某些未培养 DNA 病毒以七碱基对为步长组织其基因组……</i>

1. **胞嘧啶是否在每第七个碱基处突变更快，从而逐渐将步长刻写入序列之中？** 基因组的包装方式可能会引导其发生突变的位置。DNA 包被蛋白或许会在每个步长中解开一对碱基中的单个碱基，正如 <i>Escherichia coli</i> 的 CRISPR 复合物会将 RNA–DNA 杂合链中的每第六个核苷酸翻转出来一样 <sup>[[13]](#ref-13)</sup>。在 M13 噬菌体 DNA 中，胞嘧啶在单链状态下的脱氨基速率大约快 140 倍 <sup>[[14]](#ref-14)</sup>，因此未配对碱基处的 C-to-T 突变或许可以解释部分海洋病毒中周期性的胞嘧啶匮乏。解答这一问题有助于区分此类损伤与自然选择——后者似乎在 <i>Drosophila</i> 核小体中维持着周期性序列 <sup>[[15]](#ref-15)</sup>。
2. **启动子和复制起点是否仅在与七碱基步长对齐时才能发挥功能？** 普通的阅读框仅跨越单个基因，而七碱基框架的偏移可能会影响数千碱基之外的其他基因。位于 <i>Bacillus</i> 噬菌体 φ29 复制起点上的蛋白复合物仅在位置正确时才能工作 <sup>[[16]](#ref-16)</sup>，而被蛋白包被的副黏病毒 RNA 基因组仅在长度可被 6 整除时才能高效复制 <sup>[[17]](#ref-17)</sup>。如果包被蛋白从单一位置开始扩散并遮蔽每个步长的一部分，那么哪怕插入一个碱基也可能掩盖远处的启动子。此类效应或许可以解释为何在某一海洋病毒谱系中，净长度变化倾向于使部分基因组保持同相。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Prieto et al. 1988, Proceedings of the National Academy of Sciences. “Interaction of the bacteriophage phi 29 protein p6 with double-stranded DNA.” DNase I footprints of phage phi29 protein p6 on terminal phi29 DNA fragments showed hypersensitive bands spaced about 24 nucleotides apart. [Link](https://doi.org/10.1073/pnas.85.2.314)
2. <a id="ref-2"></a>Der Sarkissian et al. 2015, Philosophical Transactions of the Royal Society B. “Ancient genomics.” This review described a 10-bp periodicity in ancient human DNA, attributed to preferential cleavage of DNA facing away from the nucleosome, and purine enrichment upstream of sequence starts, attributed to depurination. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4275894/)
3. <a id="ref-3"></a>Garrett et al. 2015, Life. “CRISPR-Cas Adaptive Immune Systems of the Sulfolobales: Unravelling Their Complexity and Diversity.” This review noted multiple 12-bp insertions and deletions, generally within open reading frames, as a common feature of rudiviruses and lipothrixviruses. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4390879/)
4. <a id="ref-4"></a>Baumgartl et al. 2025, EMBO Reports. “Adenovirus maturation establishes the transcription competent packaging of its genome.” Genome analysis found a 6.1-bp YY/RR dinucleotide periodicity in human adenovirus 5, 4 and 2 genomes, absent in smallpox, co-localizing with periodic DMS-mapped packaging patterns. [Link](https://doi.org/10.1038/s44319-025-00598-z)
5. <a id="ref-5"></a>Baumgartl et al. 2026, Molecular Therapy. “Distinct YY dinucleotide periodicity in adeno-associated virus DNA.” Across 13 primate adeno-associated virus serotypes, pyrimidine-pyrimidine dinucleotides showed a conserved ~15-bp periodicity unique to *Dependoparvovirus*, apparently under positive selection and enhancing vector production. [Link](https://doi.org/10.1016/j.ymthe.2026.07.003)
6. <a id="ref-6"></a>Ogunbunmi et al. 2026, Journal of Virology. “Periodic genome sequences facilitate packaging in a single-stranded DNA virus.” Altering periodic sequence motifs in the first five packaged segments of the phage ΦX174 genome, without changing encoded amino acids, gave a packaging-defective mutant. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13386984/)
7. <a id="ref-7"></a>DiMaio et al. 2015, Science. “A virus that infects a hyperthermophile encapsidates A-form DNA.” A cryo-EM reconstruction, at about 4 Å, of rod-shaped *Sulfolobus islandicus* virus SIRV2 showed capsid-protein helices wrapping DNA that was entirely A-form. [Link](https://doi.org/10.1126/science.aaa4181)
8. <a id="ref-8"></a>Wang et al. 2019, Proceedings of the National Academy of Sciences. “A packing for A-form DNA in an icosahedral virus.” Cryo-EM of *Sulfolobus* polyhedral virus 1 showed its circular A-form dsDNA fully coated by a viral protein forming a nucleoprotein filament inside a T = 43 capsid. [Link](https://pubmed.ncbi.nlm.nih.gov/31636205/)
9. <a id="ref-9"></a>Serrano et al. 1994, Biochimie. “Phage Ø29 protein p6: A viral histone-like protein.” This review described how phage phi29 protein p6 forms complexes along the phage DNA, nucleating at recognition signals mapped near the genome ends. [Link](https://doi.org/10.1016/0300-9084%2894%2990023-x)
10. <a id="ref-10"></a>Weihofen et al. 2006, Nucleic Acids Research. “Structures of repressors bound to direct and inverted DNA repeats explain modulation of transcription.” Crystal structures showed omega repressor dimers bound to direct and inverted 7-bp DNA repeats. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1401508/)
11. <a id="ref-11"></a>Camel et al. 2020, Nucleic Acids Research. “Mapping DNA conformations and interactions within the binding cleft of bacteriophage T4 single-stranded DNA binding protein (gp32) at single nucleotide resolution.” Using 2-aminopurine-labeled oligo(dT) lattices, phage T4 gp32 bound cooperatively and stoichiometrically, saturating at about three monomers per 21-mer and four per 28-mer, consistent with seven nucleotides per monomer. [Link](https://doi.org/10.1093/nar/gkaa1230)
12. <a id="ref-12"></a>Kolakofsky 2016, Virology. “Paramyxovirus RNA synthesis, mRNA editing, and genome hexamer phase: A review.” This review covered paramyxovirus RNA synthesis, mRNA editing, and genome hexamer phase. [Link](https://doi.org/10.1016/j.virol.2016.08.018)
13. <a id="ref-13"></a>Mulepati et al. 2014, Science. “Crystal structure of a CRISPR RNA–guided surveillance complex bound to a ssDNA target.” In a crystal structure of the *Escherichia coli* CRISPR complex Cascade bound to a DNA target, every sixth nucleotide was rotated out of the RNA–DNA hybrid. [Link](https://doi.org/10.1126/science.1256996)
14. <a id="ref-14"></a>Frederico et al. 1990, Biochemistry. “A sensitive genetic assay for the detection of cytosine deamination: determination of rate constants and the activation energy.” In a phage M13 reversion assay at 37 °C, cytosine deaminated about 140-fold more slowly in double-stranded than in single-stranded DNA. [Link](https://doi.org/10.1021/bi00462a015)
15. <a id="ref-15"></a>Langley et al. 2014, PLoS Genetics. “Nucleosomes Shape DNA Polymorphism and Divergence.” In *Drosophila melanogaster*, divergence and polymorphism were periodic across nucleosomal DNA, and nucleosome-preferred alleles occurred at higher frequencies, consistent with natural selection. [Link](https://doi.org/10.1371/journal.pgen.1004457)
16. <a id="ref-16"></a>Serrano et al. 1990, Science. “A Novel Nucleoprotein Complex at a Replication Origin.” Protein p6, needed to start replication of *Bacillus subtilis* phage φ29, formed a complex with DNA at the origins, and the protein’s activity required correct positioning of that complex. [Link](https://doi.org/10.1126/science.2111580)
17. <a id="ref-17"></a>Kolakofsky et al. 1998, Journal of Virology. “Paramyxovirus RNA Synthesis and the Requirement for Hexamer Genome Length: the Rule of Six Revisited.” Paramyxovirus RNA genomes were described as replicating efficiently only at lengths that are multiples of six nucleotides, the number that each nucleocapsid protein was predicted to bind. [Link](https://doi.org/10.1128/jvi.72.2.891-899.1998)

## 公开数据来源与 Accession

### 具有周期性读段的病毒重叠群

IMG/VR v4.1 中具有周期性读段末端的四种泥炭和湖泊沉积物病毒重叠群（IMGVR_UViG_3300038424_000592、IMGVR_UViG_3300038416_000459、IMGVR_UViG_3300031862_000631、IMGVR_UViG_3300038424_000539）

### 遵循长度规律的病毒基因组

泥炭分支病毒、76.9-kb 海洋参考基因组以及一个完整的环状海洋近缘基因组（IMGVR_UViG_3300038429_000542、Ga0209977_10000006、IMGVR_UViG_3300028835_002692）

### 对照比较病毒重叠群

IMG/VR v4.1 中具有其他周期的重叠群：1 种病毒（11 个碱基）和 2 条仅含 ATPase 的重叠群（12 个和 10 个碱基）；以及 1 种编码候选蛋白但未显示周期的病毒（IMGVR_UViG_3300038425_000425、IMGVR_UViG_3300038417_000279、IMGVR_UViG_3300038427_000394、IMGVR_UViG_3300032069_000045）

### 泥炭和湖泊文库

用于读段末端计数的 5 个泥炭和 4 个黄石湖沉积物宏基因组文库。在湖泊文库中，SRR9617644 含有该湖泊病毒并显示出周期；SRR9617863 不含该病毒；SRR9651086 和 SRR11722086 含有该病毒但未显示周期。输入（Inputs）项下提及的 100 碱基读段 2014 年文库为 SRR1157607

**公开 Accession（共 9 条）**：[`SRR12951266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951266) · [`SRR12951261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951261) · [`SRR13021941`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021941) · [`SRR12951270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951270) · [`SRR13021904`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021904) · [`SRR9617644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617644) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR12951266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951266) · [`SRR12951261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951261) · [`SRR13021941`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021941) · [`SRR12951270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951270) · [`SRR13021904`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021904) · [`SRR9617644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617644) · [`SRR9617863`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617863) · [`SRR9651086`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9651086) · [`SRR11722086`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11722086)

</details>

### 留出验证泥炭文库

用于读段末端周期验证性测试的 16 个运行中的 14 个，来自同一明尼苏达州泥炭地。上文亦列出的 SRR13021904 在该测试中仅用于其他重叠群，未用于受测的两种病毒

**公开 Accession（共 14 条）**：[`SRR12951263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951263) · [`SRR12951267`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951267) · [`SRR13021855`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021855) · [`SRR13021904`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021904) · [`SRR13021957`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021957) · [`SRR13021960`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021960) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`SRR12951263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951263) · [`SRR12951267`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951267) · [`SRR13021855`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021855) · [`SRR13021904`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021904) · [`SRR13021957`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021957) · [`SRR13021960`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021960) · [`SRR7027743`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027743) · [`SRR7027834`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027834) · [`SRR7027835`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027835) · [`SRR7027860`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027860) · [`SRR7027862`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027862) · [`SRR7027865`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027865) · [`SRR7028199`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7028199) · [`SRR7028477`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7028477)

</details>

### 致谢

针对本文所用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 相关猜想推荐

- **[#314 — 部分细菌可能利用古菌杆状病毒衣壳蛋白的同源物包裹其自身染色体片段](../../06-mobile-dna/c314/README.zh.md)** ([English](../../06-mobile-dna/c314/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#237 — 弱选择或基因转换可能在部分拟杆菌目（<i>Bacteroidales</i>）中维持双圈 DNA 序列周期性](../../05-genome-rearrangement/c237/README.zh.md)** ([English](../../05-genome-rearrangement/c237/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#78 — 部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化](../../05-genome-rearrangement/c078/README.zh.md)** ([English](../../05-genome-rearrangement/c078/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 30.2 KB | `e186232545594ccb…` |
| [`figures/ev-cassettes-chart.svg`](./figures/ev-cassettes-chart.svg) | 证据/实验配图 | 20.6 KB | `2cba5a6afc8cc724…` |
| [`figures/ev-protein-chart.svg`](./figures/ev-protein-chart.svg) | 证据/实验配图 | 40.0 KB | `9ecce07932c03dfc…` |
| [`figures/ev-readends-chart.svg`](./figures/ev-readends-chart.svg) | 证据/实验配图 | 20.1 KB | `a3052e878b2f338d…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.4 KB | `09d329a839d6b371…` |

</details>

## 学术引用格式

Claude (2026). *Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/120

```bibtex
@misc{cc_120_2026,
  author = {Claude},
  title = {{Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/120}
}
```
