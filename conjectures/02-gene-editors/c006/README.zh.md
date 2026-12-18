[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/6)

# 猜想 #6：短蛋白重复序列可能决定部分有尾噬菌体中 Dam 相关甲基转移酶的 DNA 靶点

<sub>英文原题：Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages</sub>

> **噬菌体中的重复序列密码** — 单个重复单元中的四个氨基酸残基可预测一个四碱基基序；该基序在天然噬菌体 DNA 中呈现出修饰迹象，而在 PCR 扩增的 DNA 中则未见。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#6`（`c006`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA 修饰, DNA/RNA 结合 |
| **数据模态** | 微生物, 蛋白质, 基因与 RNA, DNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（86 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Phages and archaeal viruses · DNA-binding and RNA-binding proteins · Modified bases · Repeat proteins · DNA-binding proteins · Microbiology · Epigenetics · DNA methylation · bacteriophages · nanopore sequencing · Tailed phages and prophages in metagenomes</sub>

## 成立意义

DNA 甲基转移酶会将甲基基团添加到特定的靶序列上，而它们通常通过一个折叠结构域来识别这些靶序列。如果这一猜想成立，那么某些与细菌甲基转移酶 Dam 相关的噬菌体酶将改由一段短蛋白重复序列来决定其靶点，其中每个氨基酸对应一个碱基。这一编码规则将使酶的甲基化位点能够根据其基因序列实现部分预测。噬菌体也可以仅通过改变单个氨基酸来演化出新的甲基化靶点。

## 摘要

一些噬菌体甲基转移酶能够识别多条 DNA 序列，并分别为每一条序列使用一个完整的功能结构域 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。然而，识别特异性也可以仅取决于一两个氨基酸残基，例如 MmeI 类内切核酸酶 <sup>[[3]](#ref-3)</sup>、TAL 效应因子重复序列 <sup>[[4]](#ref-4)</sup> 以及噬菌体 T4 Dam <sup>[[5]](#ref-5)</sup>。如今，宏基因组序列揭示了一类噬菌体，其 Dam 相关甲基转移酶含有一个由 14 个氨基酸残基构成的重复序列阵列，且每个重复单元中的四个可变残基可预测一个四碱基 DNA 基序（图 1a）。在这些噬菌体的纳米孔测序（nanopore）读段中，被预测的基序表现出过多的不确定（低质量）碱基检出——这可能是甲基化的一种迹象，且在倒数第二个重复单元中表现得最为明显。在匹配读段质量的条件下，该重复单元预测基序在天然 DNA 中的不确定检出数量为预期值的 2.42 倍，而在缺乏甲基化的 PCR 扩增河流 DNA 中仅为 0.91 倍（图 1b）。对同一污泥反应器中近缘噬菌体的比较也将单个残基与单个碱基联系起来。因此，这些可变残基（主要是倒数第二个重复单元中的可变残基）可能决定了这类酶所甲基化的基序。

## 概览主图

![细菌 Dam 通过一个折叠结构域识别其 DNA 靶点，而噬菌体酶重复单元中的四个残基分别指向一个碱基，因此改变一个残基即可产生新的基序；下方柱状图显示，天然 DNA 中预测基序处存在过多的不确定纳米孔碱基检出，而 PCR 扩增 DNA 中则没有，且带有匹配重复单元的噬菌体比缺乏该重复单元的近缘噬菌体具有更多的不确定碱基检出。](figure.svg)

短重复序列可能决定部分噬菌体甲基转移酶所甲基化的 DNA 基序。（a）细菌甲基转移酶 Dam 通过一个折叠结构域识别其基序，而噬菌体重复单元中的四个可变残基各自预测一个碱基，因此单次氨基酸替换即可改变基序。虚线表示推测的特征。（b）对倒数第二个重复单元所预测基序处的不确定纳米孔碱基检出（可能存在甲基化的间接迹象）进行计数。在匹配读段质量的条件下，天然噬菌体 DNA 中的不确定检出数量是预期值的 2.42 倍，而来自单独样本、未甲基化的 PCR 扩增 DNA 中仅为 0.91 倍。误差线表示 95% 置信区间，n 表示分子数。（c）在同一污泥反应器中，将重复序列可预测某基序的噬菌体与缺乏此类重复序列的对照近缘噬菌体在共享位点上进行比较。在七组残基–碱基配对中的三组里，不确定检出的观测值与预期值之比分别为 1.32 对比 0.49（Asp 与 C）、1.32 对比 0.53（Leu 与 A）以及 1.58 对比 0.55（Arg 与 G），不过 Arg 配对在不同数据集间并不一致。

## 计算证据

### 证据 1：宏基因组与基因组序列揭示了一个主要存在于有尾噬菌体和前噬菌体中的 Dam 相关甲基转移酶家族，其 14 残基重复序列可预测四碱基 DNA 基序。

在来自约 150 个宏基因组的纳米孔测序数据中，共有 558 条重叠群（contigs）上发现了该家族的基因。在 GTDB 和 IMG/VR 基因组数据库中与该家族最佳匹配的 928 个结果里，有 839 个来自有尾噬菌体。这些检索也在多个细菌门的前噬菌体中发现了该家族，但未在巨型病毒或真核生物中检出。这些酶大多含有由 2 至 8 个重复单元构成的阵列（约三分之一的相关基因仅含 1 个），预测其位于 Dam 的 DNA 识别环所在位置。除少数可变残基（即共有序列 x-x-x-P-H-L-G-x-A-G-x-G-V-N 中的 x）外，各重复单元几乎完全相同。在 156 个噬菌体中，研究者将这些残基与纳米孔读段中显示出潜在甲基化迹象的四碱基 DNA 基序进行了比较。该比较得出一套重复序列密码，其中重复单元的第 8、11、3 和 2 位残基依次对应基序的第 1–4 位（图 1a）。因此，单个重复单元即可预测一个完整基序，而同一酶可拥有多个预测基序，例如细菌 <i>Rhodanobacter caeni</i> 中该酶对应的 GGAC 和 CCAC。早期研究曾将其他 Dam 相关酶与乳球菌噬菌体中的四碱基基序联系起来 <sup>[[6]](#ref-6)</sup>，并调查了肠道噬菌体中的甲基化情况 <sup>[[7]](#ref-7)</sup>，但均未描述此类密码。

> **局限性与注意事项（Limitations）**：仅凭序列无法确立 DNA 识别功能，因为据报道其他噬菌体甲基转移酶含有沉默的识别结构域 <sup>[[8]](#ref-8)</sup>。在后续更多的噬菌体中，该重复序列密码匹配到的基序碱基数少于预期，且另有五项预测未能成功。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：含重复序列的甲基化酶蛋白；GTDB；IMG/VR
- **输入（Inputs）**：来自约 150 个宏基因组天然 DNA 纳米孔测序的重叠群、通过单独检索获得的 496 个该家族基因、GTDB 和 IMG/VR 中的 928 个最佳匹配结果，以及 51,332 个 INPHARED 噬菌体基因组。示例蛋白分别来自培养细菌 <i>Rhodanobacter caeni</i>（GAA0260457）、<i>Corynebacterium urealyticum</i>（WOH94956）和 <i>M. abscessus</i>（EIU48433），以及一个福斯质粒（fosmid）克隆（AGC72750）。
- **方法（Method）**：在不依赖于任何基因的前提下，对纳米孔读段进行筛查以寻找具有过多不确定（低质量）碱基检出的基序，随后将这些基序与该甲基转移酶关联起来。通过同源性检索收集更多 Dam 相关基因，并利用自定义程序统计其中的重复单元和可变残基。根据数据库最佳匹配结果确定其分类学分布范围。
- **输出（Outputs）**：该家族的规模与分类学分布范围，以及每个基因中重复单元的数量和残基组成。

</details>

### 证据 2：这些噬菌体的纳米孔宏基因组读段在预测基序处存在过多的不确定碱基检出，尤以倒数第二个重复单元的预测基序为甚。

由于甲基化会干扰纳米孔碱基识别，研究者统计了每个噬菌体所预测基序处的不确定（低质量）碱基检出数量（图 2a）。在一个污泥反应器中，预测的腺嘌呤基序（即第 3 位——推测的甲基化位点——为 A 的基序）的不确定检出数量高于基于背景读段的预期值。倒数第二个重复单元处的超额最为显著，其预测基序的不确定检出数量是预期值的 1.59 倍，而未预测的对照基序仅为 0.93 倍（图 2b）。不过，可能不止一个重复单元具有活性，因为在编码至少三个重复单元的 268 个 DNA 分子中，有 80 个在倒数第二个和倒数第三个重复单元的基序处均表现出超额。该重复序列密码还在留出数据（held-out data，未用于推导该密码的数据）上进行了验证。在留出噬菌体中，由倒数第二个重复单元预测的 63 个腺嘌呤基序中有 31 个出现了超额，而 351 个未预测基序中仅有 17 个出现超额。同样，在 47 个留出测序运行（runs）中，预测基序的不确定检出数量为预期值的 1.47 倍，而未预测基序为 1.03 倍（图 2b）。将基序分配结果随机置换 2,000 次均未能重现这一结果。因此，重复序列与基序之间的关联超出了最初发现该关联的数据集范围。

![示意图将酶的重复单元与可能发生甲基化的 DNA 基序及不确定的纳米孔碱基检出联系起来；横向柱状图显示，在一个反应器和 47 个留出测序运行中，预测基序处的不确定检出数量高于预期（其中倒数第二个重复单元最高），而未预测基序则维持在预期水平附近。](figures/ev-positions-chart.svg)

噬菌体纳米孔读段在根据甲基转移酶重复序列预测的基序处存在过多的不确定碱基检出。（a）基序内的腺嘌呤甲基化可能导致不确定检出。N 表示其他被预测的碱基。（b）在一个污泥反应器中，倒数第三个、倒数第二个和最后一个重复单元对应的腺嘌呤基序，其不确定检出数量分别为缺乏该甲基转移酶基因的背景读段预期值的 1.32 倍、1.59 倍和 1.20 倍。与预测基序仅相差一个碱基的未预测对照基序为 0.93 倍。在未用于推导预测规则的 47 个留出测序运行中，预测基序为 1.47 倍，而未预测对照基序为 1.03 倍。

> **局限性与注意事项（Limitations）**：不确定检出也可能反映依赖于序列的碱基识别器（basecaller）误差，而非甲基化。在第一或第二预测位点被 A 替换的未预测基序中也存在超额（预期值的 1.23–1.47 倍），不过在共享位点上与近缘噬菌体比较时该超额有所减弱。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：污泥反应器纳米孔测序运行；其他纳米孔宏基因组测序运行；PacBio HiFi 测序运行
- **输入（Inputs）**：包含 38 个测序运行的主数据集，由来自该反应器的 3 个纳米孔运行（SRR38976556、SRR38976579、SRR38976599）、另外 2 个反应器运行（SRR38976589、SRR38976561）、2 个 HiFi 运行（ERR14064713、SRR40028261），以及来自至少十个其他项目（采样环境包括湖泊、河流和堆肥等）的 31 个纳米孔运行组成。该密码另外在 63 个留出噬菌体、47 个留出运行（包含 73 个噬菌体类群，其中 45 个来自同一项目）、来自较新 HiFi 运行的 201 个噬菌体，以及已知甲基化基序存在超额的 38 个 HiFi 运行中进行了测试。
- **方法（Method）**：基序发现过程具有探索性，每个基序均根据单个重复单元的四个残基进行预测。在主数据集中，将重复序列连同其两侧各 120–150 个核苷酸一起屏蔽。随后自定义程序根据 SRA 质量值识别不确定碱基检出，并在五个核苷酸的窗口内对其进行计数。预期数量由缺乏该基因的读段中的 7-mer 估算，并按每个分子进行缩放。所给出的第 1 或第 2 位存在未预测 A 的比值排除了对应残基为 Arg 或 Met 的重复单元。若分子具有相同的重复残基，且在重复序列之外的序列聚类中满足共享至少 45% 的抽样 15-mer，则被归为一个噬菌体类群。留出噬菌体、留出运行和较新的 HiFi 运行采用了不同的评分规则。
- **输出（Outputs）**：每个重复位置和基序的不确定检出观测值与预期值之比，以及表现出超额的基序和分子计数。

</details>

### 证据 3：纳米孔读段显示，这种不确定碱基检出的超额存在于天然噬菌体 DNA 中，而不存在于来自河流的未甲基化 PCR 扩增噬菌体 DNA 中。

研究者将天然噬菌体 DNA 与通过 PCR 扩增的 DNA 进行了比较，因为 PCR 只复制序列而不保留甲基化。因此，如果过多不确定碱基检出反映的是甲基化，它在扩增后应当消失；如果反映的是依赖于序列的碱基识别器误差，则仍会保留。在首次比较中，预测基序在来自湖泊、河流和堆肥样本的天然 DNA 中表现出超额，而在来自某条河流的扩增 DNA 中则没有（全部重复单元合并计算的观测值与预期值之比为 1.44 对比 1.01，仅计算倒数第二个重复单元时为 1.52 对比 0.93）。第二次比较在天然 DNA（63 个噬菌体谱系）与扩增河流 DNA（92 个谱系）之间匹配了读段质量。在天然 DNA 中，倒数第二个重复单元的基序具有预期值 2.42 倍的不确定检出（95% 置信区间 2.11–2.81；图 3）。相比之下，在扩增 DNA 中仅为预期值的 0.91 倍（0.81–1.02）。这种差异并未延伸至未预测基序，后者在天然和扩增 DNA 中均保持在预期水平（观测值与预期值之比分别为 1.00 和 0.98）。若不进行质量匹配，预测基序处的差异有所缩小但依然存在（比值分别为 1.82 和 0.98）。综合来看，这些比较结果支持碱基修饰是导致该超额的原因。

![柱状图显示，在天然噬菌体 DNA 中预测基序处的不确定检出为预期值的 2.42 倍，而在 PCR 扩增 DNA 中为 0.91 倍；与此同时，未预测对照基序的比值分别为 1.00（由归一化设定）和 0.98。](figures/ev-amplified-chart.svg)

天然噬菌体 DNA 中过多的不确定纳米孔碱基检出支持存在碱基修饰。将甲基化为推测状态而非直接测定的天然 DNA，与来自单独样本的未甲基化对照（PCR 扩增河流 DNA）进行比较。柱状图显示在匹配读段质量条件下，不确定检出相对于预期值的比值。在由噬菌体甲基转移酶倒数第二个重复单元预测的基序处，天然 DNA 的该比值为 2.42（95% 置信区间 2.11–2.81），而 PCR 扩增 DNA 为 0.91（0.81–1.02）。在未预测对照基序处，天然 DNA 的比值为 1.00（由归一化设定），PCR 扩增 DNA 为 0.98，且仅有后者在其基线中纳入了背景读段。

> **局限性与注意事项（Limitations）**：样本差异可能解释这一结果，因为没有任何噬菌体同时在扩增前和扩增后接受过检测。在 PacBio 测序中，该超额微弱或无法检出，且未随已知甲基化基序处的信号强度成比例变化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他纳米孔宏基因组测序运行；PCR 扩增纳米孔测序运行
- **输入（Inputs）**：第一次比较使用了来自 9 个湖泊、河流和堆肥运行（包括 SRR25230088）的 144 个天然分子，以及来自梅迪纳河（Medina River）项目 PRJNA1454989（SRR38169739、SRR38169738 及另外两个运行）的 161 个扩增分子。第二次比较使用了 480 个天然分子（来自 15 个项目的 22 个运行）和 165 个扩增分子（来自 PRJNA1454989 和拉瓦卡河（Lavaca River）项目 PRJNA1126728 的 14 个运行）。质量匹配保留了不确定检出比例在 4–16% 之间的 183 个天然分子和 101 个扩增分子。
- **方法（Method）**：自定义程序将 Phred 质量值为 15 或以下的碱基检出判定为不确定检出。将每个基序处的不确定检出率除以该分子的整体不确定检出率，随后按每个运行中的 400–600 条背景读段进行归一化，这一缩放方法不同于反应器分析中所用的方法。在第一次比较中，重复序列周围被屏蔽的区域长度为 150 个核苷酸（探索性选择），或针对倒数第二个重复单元的数值设为 600 个核苷酸。第二次比较的置信区间通过对噬菌体谱系重抽样获得。根据读段两端转座酶靶点模式以及两端均相同的读段对，确认了样品经过扩增。第一次比较的阈值（天然 DNA 中比值至少为 1.3，扩增 DNA 中为 0.9–1.1）系预先设定，但原本假设 Phred 截断值为 10。
- **输出（Outputs）**：天然 DNA 和扩增 DNA 在所有重复单元的基序以及倒数第二个重复单元的基序处的不确定检出观测值与预期值之比。

</details>

### 证据 4：同一污泥反应器中近缘噬菌体的纳米孔读段将重复单元的单个残基与其基序的单个碱基联系起来。

为控制序列上下文的影响，研究者在共享的 DNA 位点上比较了来自该反应器的近缘噬菌体。在该位点拥有可预测该基序的重复单元的噬菌体，比缺乏此类重复单元的近缘噬菌体具有更多的不确定碱基检出（图 1c）。这种对比在六组残基与碱基的配对中均被观察到，例如基序第 1 位上的 Asp 与 C 或 Asn 与 G。在这些配对中，当存在可预测该基序的重复单元时，不确定检出的观测值与预期值之比为 1.08–1.58，而缺乏此类重复单元的基线仅为 0.46–0.56（图 4）。该对比在重复单元仅相差单个残基的近缘噬菌体之间反复出现（一项统计中 29 次比较有 21 次符合，但在另一项统计中 19 次比较仅有 11 次符合，接近随机水平）。即使在亲缘关系最近的噬菌体之间也出现了这种对比（30 次比较中有 23 次），而宿主酶对这类近缘噬菌体理应施加相同的甲基化修饰，这反驳了由宿主甲基化导致的结果。在推测的甲基化位点本身（第 3 位）上，反应器中的 Leu 与 A 相关，而 Arg 在反应器和留出运行中均偏好 C。鉴于 Dam 及其他几种腺嘌呤甲基转移酶也能甲基化胞嘧啶 <sup>[[9]](#ref-9)</sup>，单个残基可能决定这两种碱基中的哪一种被甲基化。

![在每个重复残基及其四碱基 DNA 基序中的对应碱基旁，成对柱状图显示，对于 Asp 与 C、Arg 与 G 以及 Leu 与 A，在重复单元预测该基序的噬菌体中不确定检出分别为预期值的 1.32、1.58 和 1.32 倍，而在近缘对照中仅为 0.49、0.55 和 0.53 倍；七组配对的总体范围为 1.08–1.58 对比 0.46–0.56。](figures/ev-residues-chart.svg)

同一污泥反应器中噬菌体甲基转移酶的重复残基与 DNA 基序碱基相关联。虚线箭头表示推测的配对关系。柱状图显示共享 DNA 位点上不确定纳米孔检出（潜在甲基化迹象）的观测值与预期值之比。对于 Asp–C、Arg–G 和 Leu–A，拥有可预测该基序重复单元的噬菌体中的比值分别为 1.32、1.58 和 1.32，而缺乏此类重复单元的近缘噬菌体（对照）中分别为 0.49、0.55 和 0.53。最底行显示七组配对的总体范围（1.08–1.58 对比 0.46–0.56）。第 2 位存在歧义，因为 Arg 并未稳定地与单一碱基相关联。

> **局限性与注意事项（Limitations）**：这些关联也可能反映了共同祖先、宿主甲基化 <sup>[[10]](#ref-10)</sup> 或连锁的另一甲基转移酶，因为尚未对任何酶开展体外生化活性测定。尽管有探索性结果支持，Arg 与推测甲基化位点处 C 的配对仍在反应器外的两项检验中失败。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：污泥反应器纳米孔测序运行；其他纳米孔宏基因组测序运行
- **输入（Inputs）**：来自反应器运行 SRR38976556、SRR38976579 和 SRR38976599 的近缘噬菌体分子，以及来自其他项目的较小数据集（每个残基 6–17 个分子）。留出运行为第 2 位 Arg 提供了 22 个噬菌体类群，并为第 3 位 Arg 提供了按不同规则评分的 8 个类群。
- **方法（Method）**：自定义程序按残基对基序进行分组，并在共享位点上统计不确定检出，采用与反应器重复位置分析相同的屏蔽方式和预期检出率。分组依据该密码，该密码还将第 2 位的 Gln 与 C 配对，以及将第 4 位的 Lys 与 C、Gln 与 G 配对。反应器的每项比较均要求每一侧至少有 10 次预期检出。若噬菌体共享至少 70% 的 15-mer，则被归为最近缘噬菌体。相差一个残基的近缘噬菌体的统计涵盖了规模较大的比较。第 3 位的分析（其中反应器读段中的 CGCG 被屏蔽）以及 CGCG 处的计数均属于探索性分析。
- **输出（Outputs）**：重复单元可预测该基序的噬菌体及其近缘噬菌体中各残基对应的不确定检出观测值与预期值之比，以及受支持与未受支持的配对汇总表。

</details>

## 潜在后续研究方向

*如果短蛋白重复序列决定了部分噬菌体甲基转移酶的 DNA 靶点……*

1. **这些重复序列是否使噬菌体能够模仿细菌防御系统（如 BREX）的“自身”标记？** 宿主范围部分取决于噬菌体 DNA 能否伪装成细菌自身的 DNA。<i>Escherichia coli</i> 的 BREX 系统会放过携带该系统甲基化标记的 λ 噬菌体 <sup>[[11]](#ref-11)</sup>，而 <i>Bacillus cereus</i> 的 BREX 似乎将甲基化的 TAGGAG 识别为自身序列 <sup>[[12]](#ref-12)</sup>。与该位点类似，GGAC 等预测基序具有不对称性，且腺嘌呤位于倒数第二位，因此指定位点末端的重复单元便可以复制这种标记。回答这一问题或可揭示，单个四碱基基序是否能够对抗多种以该基序结尾的更长识别位点的防御系统。
2. **噬菌体是否通过将不同的重复单元移动到倒数第二个位置来切换甲基化靶点？** 在单个基因中保留现成的备选单元，可以让病毒无需等待点突变即可实现适应。倒数第二个重复单元似乎决定了主要靶点，而几乎完全相同的重复序列之间的重组可能会将其替换，从而同时改变多个靶点碱基。类似地，重复序列的更替可以重塑人类 PRDM9 的 DNA 结合结构域 <sup>[[13]](#ref-13)</sup>，而 <i>Streptococcus pneumoniae</i> 中的基因重排则会产生六种可替代的甲基化模式 <sup>[[14]](#ref-14)</sup>。发现此类切换事件将表明，单个噬菌体可以产生具有不同甲基化状态的后代，其中一些后代已经提前适应了新的宿主。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Balganesh et al. 1987, The EMBO Journal. “Construction and use of chimeric SPR/phi 3T DNA methyltransferases in the definition of sequence recognizing enzyme regions.” Chimeric methyltransferases were built from phages SPR and phi3T to define the enzyme regions that recognize DNA sequences. [Link](https://doi.org/10.1002/j.1460-2075.1987.tb02681.x)
2. <a id="ref-2"></a>Wilke et al. 1988, The EMBO Journal. “Sequential order of target‐recognizing domains in multispecific DNA‐methyltransferases.” Examined the sequential order of target-recognizing domains within multispecific DNA methyltransferases. [Link](https://doi.org/10.1002/j.1460-2075.1988.tb03110.x)
3. <a id="ref-3"></a>Morgan & Luyten 2009, Nucleic Acids Research. “Rational engineering of type II restriction endonuclease DNA binding and cleavage specificity.” In MmeI-like endonucleases, correlated amino-acid positions set base recognition at three sites; swapping them produced enzymes cutting predictable new sequences with wild-type-like activity. [Link](https://doi.org/10.1093/nar/gkp535)
4. <a id="ref-4"></a>Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Two hypervariable residues in each *Xanthomonas* TAL effector repeat specified one target base pair, enabling prediction of targets and design of artificial effectors. [Link](https://doi.org/10.1126/science.1178811)
5. <a id="ref-5"></a>Miner et al. 1989, Nucleic Acids Research. “Single amino acid changes that alter the DNA sequence specificity of the DNA-[N6-adenine] methyltransferase (Dam) of bacteriophage T4.” Single substitutions in T4 Dam region III, Pro126Ser (damh) and Phe127Val (damc), relaxed GATC specificity or blocked methylation of hydroxymethylcytosine DNA. [Link](https://doi.org/10.1093/nar/17.20.8149)
6. <a id="ref-6"></a>Murphy et al. 2014, BMC Genomics. “Methyltransferases acquired by lactococcal 936-type phage provide protection against restriction endonuclease activity.” Replication-module MTases of lactococcal 936-type phages aligned with T4 Dam as group alpha N6-adenine MTases, with removed stretches, and SMRT detected 6mA at CYAG motifs. [Link](https://doi.org/10.1186/1471-2164-15-831)
7. <a id="ref-7"></a>Sun et al. 2023, Advanced Science. “Long‐Read Sequencing Reveals Extensive DNA Methylations in Human Gut Phagenome Contributed by Prevalently Phage‐Encoded Methyltransferases.” In 8848 gut phages, 155 of 157 methylation motifs matched REBASE, and most phage methyltransferases clustered with bacterial homologs, 59% above 90% identity. [Link](https://doi.org/10.1002/advs.202302159)
8. <a id="ref-8"></a>Lange et al. 1991, Nature. “'Pseudo' domains in phage-encoded DNA methyltransferases.” Reported "pseudo" domains in phage-encoded DNA methyltransferases. [Link](https://doi.org/10.1038/352645a0)
9. <a id="ref-9"></a>Jeltsch et al. 1999, Journal of Biological Chemistry. “On the Substrate Specificity of DNA Methyltransferases.” Several adenine-N6 methyltransferases, including M.EcoRV, M.EcoRI, *E. coli* Dam, and M.FokI domains, also methylated cytosine-N4, with M.EcoRV and M.FokI only 10–100-fold slower than adenine. [Link](https://doi.org/10.1074/jbc.274.28.19538)
10. <a id="ref-10"></a>Seong et al. 2022, Microbiome. “Marine DNA methylation patterns are associated with microbial community composition and inform virus-host dynamics.” Marine viral genome methylation rarely matched predicted viral MTase motifs and varied between stations, suggesting it was mostly left by previous hosts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9516812/)
11. <a id="ref-11"></a>Gordeeva et al. 2018, Nucleic Acids Research. “BREX system of Escherichia coli distinguishes self from non-self by methylation of a specific DNA site.” Phage λ induced from *Escherichia coli* carrying BREX shared its host’s adenine methylation at a specific motif and overcame the defense. [Link](https://doi.org/10.1093/nar/gky1125)
12. <a id="ref-12"></a>Goldfarb et al. 2014, The EMBO Journal. “BREX is a novel phage resistance system widespread in microbial genomes.” A *Bacillus cereus* BREX (bacteriophage exclusion) system protected *Bacillus subtilis* from a broad range of phages, and methylation of nonpalindromic TAGGAG motifs appeared to distinguish self from nonself. [Link](https://doi.org/10.15252/embj.201489455)
13. <a id="ref-13"></a>Jeffreys et al. 2012, Proceedings of the National Academy of Sciences. “Recombination regulator PRDM9 influences the instability of its own coding sequence in humans.” In the human germ line, the tandem zinc-finger repeats through which PRDM9 recognizes recombination hotspots turned over, and meiotic mutations often remodeled them substantially. [Link](https://doi.org/10.1073/pnas.1220813110)
14. <a id="ref-14"></a>Manso et al. 2014, Nature Communications. “A random six-phase switch regulates pneumococcal virulence via global epigenetic changes.” Rearrangements in a type I restriction–modification system of *Streptococcus pneumoniae* generated six alternative specificities with distinct methylation patterns. [Link](https://doi.org/10.1038/ncomms6055)

## 公开数据来源与 Accession

### 污泥反应器纳米孔测序运行

来自同一个污泥反应器的天然纳米孔宏基因组读段，共 5 个测序运行

**公开 Accession**：[`SRR38976556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976556) · [`SRR38976579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976579) · [`SRR38976599`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976599) · [`SRR38976589`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976589) · [`SRR38976561`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976561)

### 其他纳米孔宏基因组测序运行

来自湖泊、河流、堆肥及其他项目的天然纳米孔宏基因组读段

**公开 Accession（共 31 条）**：[`SRR39960067`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39960067) · [`SRR32608975`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32608975) · [`SRR27730980`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27730980) · [`SRR23924734`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23924734) · [`DRR909095`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR909095) · [`SRR25822716`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25822716) …

<details>
<summary>展开全部 31 条公开数据 Accession</summary>

[`SRR39960067`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39960067) · [`SRR32608975`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32608975) · [`SRR27730980`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27730980) · [`SRR23924734`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23924734) · [`DRR909095`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR909095) · [`SRR25822716`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25822716) · [`SRR39916593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39916593) · [`SRR36876273`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36876273) · [`ERR12160882`](https://www.ebi.ac.uk/ena/browser/view/ERR12160882) · [`SRR28161541`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28161541) · [`ERR14672793`](https://www.ebi.ac.uk/ena/browser/view/ERR14672793) · [`SRR41178440`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41178440) · [`SRR24770528`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24770528) · [`ERR14822404`](https://www.ebi.ac.uk/ena/browser/view/ERR14822404) · [`SRR26387399`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26387399) · [`ERR14822423`](https://www.ebi.ac.uk/ena/browser/view/ERR14822423) · [`SRR25230088`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25230088) · [`SRR32609001`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32609001) · [`ERR14822396`](https://www.ebi.ac.uk/ena/browser/view/ERR14822396) · [`SRR32608987`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32608987) · [`ERR14822420`](https://www.ebi.ac.uk/ena/browser/view/ERR14822420) · [`SRR40571892`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40571892) · [`ERR14822421`](https://www.ebi.ac.uk/ena/browser/view/ERR14822421) · [`ERR14822387`](https://www.ebi.ac.uk/ena/browser/view/ERR14822387) · [`SRR39465748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39465748) · [`ERR10125026`](https://www.ebi.ac.uk/ena/browser/view/ERR10125026) · [`ERR14822393`](https://www.ebi.ac.uk/ena/browser/view/ERR14822393) · [`ERR9362713`](https://www.ebi.ac.uk/ena/browser/view/ERR9362713) · [`ERR12982444`](https://www.ebi.ac.uk/ena/browser/view/ERR12982444) · [`SRR40571887`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40571887) · [`DRR845831`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR845831)

</details>

### PCR 扩增纳米孔测序运行

PCR 扩增后的河流宏基因组 DNA 的纳米孔测序读段

**公开 Accession**：[`PRJNA1454989`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1454989) · [`PRJNA1126728`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1126728) · [`SRR38169739`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38169739) · [`SRR38169738`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38169738)

### PacBio HiFi 测序运行

用于检索含重复序列噬菌体的 PacBio HiFi 宏基因组读段

**公开 Accession（共 42 条）**：[`ERR14064714`](https://www.ebi.ac.uk/ena/browser/view/ERR14064714) · [`ERR14064715`](https://www.ebi.ac.uk/ena/browser/view/ERR14064715) · [`SRR40028261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028261) · [`ERR14064713`](https://www.ebi.ac.uk/ena/browser/view/ERR14064713) · [`SRR40028251`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028251) · [`SRR40028253`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028253) …

<details>
<summary>展开全部 42 条公开数据 Accession</summary>

[`ERR14064714`](https://www.ebi.ac.uk/ena/browser/view/ERR14064714) · [`ERR14064715`](https://www.ebi.ac.uk/ena/browser/view/ERR14064715) · [`SRR40028261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028261) · [`ERR14064713`](https://www.ebi.ac.uk/ena/browser/view/ERR14064713) · [`SRR40028251`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028251) · [`SRR40028253`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028253) · [`SRR41435743`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41435743) · [`SRR41435737`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41435737) · [`SRR26425195`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425195) · [`SRR35571890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571890) · [`SRR40028249`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028249) · [`SRR33145182`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33145182) · [`SRR35493841`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35493841) · [`SRR26425191`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425191) · [`SRR35571891`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571891) · [`SRR40028255`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028255) · [`SRR26425196`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425196) · [`SRR40532679`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40532679) · [`SRR40722378`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40722378) · [`SRR40722384`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40722384) · [`SRR41435739`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41435739) · [`SRR26871262`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26871262) · [`SRR26424693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424693) · [`SRR26425193`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425193) · [`SRR26424561`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424561) · [`SRR26424594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424594) · [`SRR26425194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425194) · [`SRR26424859`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424859) · [`SRR26425183`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425183) · [`ERR14064712`](https://www.ebi.ac.uk/ena/browser/view/ERR14064712) · [`SRR26424591`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424591) · [`SRR41435741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41435741) · [`SRR26424682`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424682) · [`SRR26425188`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425188) · [`SRR26424809`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424809) · [`SRR35984728`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984728) · [`SRR35571892`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571892) · [`SRR26424712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424712) · [`SRR35571893`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571893) · [`SRR26424709`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424709) · [`SRR26425187`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425187) · [`ERR9769279`](https://www.ebi.ac.uk/ena/browser/view/ERR9769279)

</details>

### 含重复序列的甲基化酶蛋白

来自培养菌株 <i>Rhodanobacter caeni</i>、<i>Corynebacterium urealyticum</i>、<i>Mycobacteroides abscessus</i> 以及一个福斯质粒的含重复序列 Dam 相关甲基化酶

**公开 Accession**：[`GAA0260457`](https://www.ncbi.nlm.nih.gov/protein/GAA0260457) · [`WOH94956`](https://www.ncbi.nlm.nih.gov/protein/WOH94956) · [`EIU48433`](https://www.ncbi.nlm.nih.gov/protein/EIU48433) · [`AGC72750`](https://www.ncbi.nlm.nih.gov/protein/AGC72750)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#98 — 部分噬菌体和可移动元件可能利用宿主 CRISPR 向导 RNA 对自身 DNA 进行化学修饰](../../02-gene-editors/c098/README.zh.md)** ([English](../../02-gene-editors/c098/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#126 — 部分有尾噬菌体可能利用自由基 SAM 酶修饰特定 DNA 基序](../../01-genetic-codes/c126/README.zh.md)** ([English](../../01-genetic-codes/c126/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#56 — 部分细菌蛋白或利用各自匹配三个密码子的串联重复序列识别噬菌体基因](../../02-gene-editors/c056/README.zh.md)** ([English](../../02-gene-editors/c056/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 52.9 KB | `c1bd808b71f300cf…` |
| [`figures/ev-amplified-chart.svg`](./figures/ev-amplified-chart.svg) | 证据/实验配图 | 13.9 KB | `6b5a78510543aa4c…` |
| [`figures/ev-positions-chart.svg`](./figures/ev-positions-chart.svg) | 证据/实验配图 | 20.7 KB | `e97078dd8abdf4b3…` |
| [`figures/ev-residues-chart.svg`](./figures/ev-residues-chart.svg) | 证据/实验配图 | 20.8 KB | `8cddb566a9825071…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.3 KB | `153c74c8274b53ce…` |

</details>

## 学术引用格式

Claude (2026). *Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/6

```bibtex
@misc{cc_6_2026,
  author = {Claude},
  title = {{Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/6}
}
```
