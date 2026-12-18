[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/46)

# 猜想 #46：反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽

<sub>英文原题：Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts</sub>

> **源自共享前导序列的信号肽** — 海洋浮游生物中互不相关的 mRNA 均以同一编码序列的变体起始，但该序列却很少出现在其基因的正上游。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#46`（`c046`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 加工, 蛋白质结构 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, RNA 测序读段, DNA 测序读段, 单细胞数据, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（23 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Splicing and RNA processing · Trans-splicing · Protein targeting · Protists · spliced-leader trans-splicing · signal peptide · marine protists · Acantharian radiolarians (Rhizaria); paddle worms (Phyllodoce)</sub>

## 成立意义

分泌蛋白及其引导输出的信号肽通常由同一基因编码。如果这一猜想成立，部分等辐骨虫（单细胞海洋浮游生物）或其体内的共生体中，许多互不相关的蛋白反而会从独立的基因中获得其信号肽。反式剪接（即连接来自不同 RNA 分子的外显子）会系统性地、而非孤立地添加这一预测肽段的编码序列。该序列存在于数百种不同的 mRNA 上，且与对照序列不同，几乎总是处于同一阅读框内。因此，单个剪接位点的获得或丧失就可能改变某个蛋白是否被分泌。

## 摘要

在若干生物谱系中，反式剪接会向 mRNA 添加一段较短的非编码 5′ 外显子——即剪接前导序列 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，有时也能提供起始密码子 <sup>[[4]](#ref-4)</sup> 或编码外显子 <sup>[[5]](#ref-5)</sup>。具体而言，已有研究通过工程化反式剪接提供信号肽 <sup>[[6]](#ref-6)</sup>，并在人类嵌合 RNA 中预测到了这种机制 <sup>[[7]](#ref-7)</sup>；而在<i>Pneumocystis</i>中，DNA 重组很可能为许多 <i>msg</i> 基因提供了信号肽 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup>。如今，Tara Oceans 海水宏转录组以及等辐骨虫的单细胞 RNA-seq 数据揭示了一类更长的前导序列家族，它们编码一个预测信号肽。这些前导序列与数百种互不相关的 mRNA 相连，且几乎总是处于同一阅读框内（图 1a）。在 3,717 条海水 mRNA 中，有 97% 在该前导序列之后的阅读框保持开放达 50 个密码子，相比之下，诱饵（对照）序列之后仅占 27%（图 1b）。然而在 DNA 水平上，这些前导序列却很少出现在相应 mRNA 基因的正上游（图 1c）。因此，部分等辐骨虫或其体内的某种共生体可能通过反式剪接从独立的供体基因引入这些前导序列，从而为数百种互不相关的蛋白提供起始密码子和预测信号肽（图 1a）。

## 概览主图

![典型基因自行编码其信号肽，而在等辐骨虫或其共生体中，来自独立供体基因的前导序列与许多互不相关的 mRNA 相连，其中反式剪接、信号肽及分泌过程以虚线标示为推测步骤；下方柱状图显示这些前导序列在 RNA 中几乎总是处于同框状态，但在 DNA 中很少位于受体基因的正上游。](figure.svg)

部分等辐骨虫（单细胞海洋浮游生物）或其某种共生体可能将前导序列（编码预测信号肽的 5′ 序列）反式剪接到数百种互不相关的 mRNA 上。(a) 通常情况下，单个基因同时编码分泌蛋白及其信号肽（蓝色）。而反式剪接则会将来自独立供体基因的前导序列（橙色）连接到受体基因（A–C）的 mRNA 上。实线表示直接观测结果，虚线表示推测的步骤与产物。(b) 在 3,717 条海水 mRNA 中，有 97% 在前导序列之后阅读框保持开放达 50 个密码子；而诱饵序列（来自同一轮扫描的对照序列，但计数标准更宽松：末端附近允许最多 3 个错配，或重叠群任意位置允许 1 个错配）之后仅为 27%。(c) 在海水 DNA 中，具有超过 2.4 kb 上游序列的 60 个候选受体基因里，仅在 1 个基因的上游发现了前导外显子。在阳性对照中，根据邻近供体序列筛选出的 16 条测序读段中，有 15 条检测到了该外显子。不过，其他已知外显子的检出稳定性较低，因此部分前导外显子可能被遗漏。

## 计算证据

### 证据 1：海水宏转录组揭示了一类编码预测信号肽的前导序列家族，其与数百种互不相关的 mRNA 同框连接。

对 Tara Oceans 组装序列的检索发现，一段长约 140 个核苷酸的前导序列的多种变体出现在不同受体 mRNA 的 5′ 端。单个混合样本中含有约 500 种受体，而 9 个等辐骨虫单细胞中每个细胞含有 90–251 种受体。该前导序列本身可追溯至含内含子基因（称为供体）的 5′ 端。正如编码序列所预期的那样，其变体展现了绝大多数可能的同义突变（37 个中的 30 个），但仅展现了四分之一的非同义突变（116 个中的 29 个）。此外，该前导序列的阅读框会延续至受体中，在 3,717 条海水 mRNA 中有 97% 保持开放达 50 个密码子，而诱饵序列之后仅为 27%（图 2a）。因此，从该前导序列的起始密码子开始翻译，会在受体蛋白的 N 端加上一个 17 个残基的肽段。定制权重矩阵将这一肽段所有 10 个受检变体均判定为信号肽。与该预测一致，在 204 个有注释的受体中，有 59% 属于在其他真核生物中被分泌的蛋白家族（图 2b）。相比之下，来自其他生物的 4 种对照前导序列的受体中，对应比例为 9–39%，其中最高值来自一个小样本。因此，许多互不相关的蛋白可能均以同一个预测信号肽的变体起始。

![在同框连接至互不相关 mRNA 的前导序列及其预测信号肽示意图旁，两根柱状图显示 204 个有注释受体中有 59% 属于分泌蛋白家族，而 4 种对照前导序列的对应比例为 9–39%。](figures/ev-rna-chart.svg)

在海水宏转录组中，编码预测信号肽的 5′ 前导序列与互不相关的 mRNA（称为受体）相连。(a) 前导序列之后阅读框保持开放达 50 个密码子的频率高于诱饵序列（诱饵序列为同一轮扫描中在更宽松匹配规则下计数的对照序列）。虚线标示推测的翻译过程。(b) 在 204 个有注释的受体中，59% 属于在其他真核生物中被分泌的蛋白家族（若每个家族仅计数一次，则为 42%）。来自其他生物的 4 种对照前导序列的受体对应比例为 9–39%，其中最高值来自一个小样本。

> **局限性与注意事项（Limitations）**：仅凭序列预测无法证明该肽段确实发生翻译或能够引导蛋白输出。若每个蛋白家族仅计数一次，受体中分泌蛋白的比例降至 42%，而 4 种对照序列最高为 19%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara Oceans 宏转录组；Pfam-A；Swiss-Prot
- **输入（Inputs）**：236 个公开 Tara Oceans 宏转录组测序运行（计算分泌蛋白比例时为 986 个）的组装结果，其中包括受体最丰富的样本（ERR1719483 和 ERR1719196），以及 9 个等辐骨虫单细胞的深度 RNA-seq 数据。用于核查前导序列–受体连接位点的 169 个 TruSeq 测序运行和长读长（Nanopore）cDNA 读段。Pfam-A 特征谱及真核生物 Swiss-Prot 条目，其中 378 个已知信号肽用于训练权重矩阵，379 个留作验证。
- **方法（Method）**：在探索性分析中，定制程序在组装序列中定位 16 个核苷酸的前导序列或诱饵序列，并检查下游阅读框是否存在终止密码子。前导序列在靠近重叠群 5′ 端处允许最多 1 个错配（排除供体序列）进行计数，诱饵序列则在靠近末端处允许最多 3 个错配或在任意位置允许 1 个错配（三个阅读框中的开放比例为 27–35%；对于位于重叠群更内部的前导序列，753 条中占 83%）。另外，在 240 个测序运行中沿着组装图向上游延伸前导序列，以读取其编码的肽段。在计算分泌蛋白比例时，将 986 个测序运行中携带前导序列或对照前导序列的重叠群向下游延伸，将从距前导序列约 70 个密码子范围内的甲硫氨酸起始的最长蛋白进行聚类（MMseqs2，90% 序列一致性）并注释（pyhmmer；528,518 个聚类中有 180,000 个获注释）。更严格的单细胞计数要求每个受体至少有 5 条读段支持。肽段采用 von Heijne 型权重矩阵打分（−13 至 +2 位，阈值为 6.5）。若某个 Pfam 家族中至少有一半的真核生物 Swiss-Prot 成员（至少 5 个）带有信号肽，则将该家族计为分泌蛋白家族。
- **输出（Outputs）**：每个细胞和样本的受体数量（168 个 Tara Oceans 测序运行中共 8,338 个重叠群）、开放阅读框百分比，以及每种前导序列的受体属于分泌蛋白家族的比例。每个前导序列变体的替换情况及其信号肽得分。

</details>

### 证据 2：单细胞 RNA-seq 和内含子结构支持等辐骨虫作为前导序列来源，但密码子使用偏好及最近同源序列仍不能排除共生体起源。

在来自三项等辐骨虫研究的单细胞 RNA-seq 数据中，103 个分离细胞的文库中有 86 个检测到了该前导序列，不过并非所有谱系中都存在。相比之下，培养的藻类（包括已知的等辐骨虫共生体）中最多仅含痕量。由于分离细胞的 RNA 仍可能来自共生体，研究者将受体基因与假定的宿主基因组（即扩增的等辐骨虫 DNA 中丰度最高的基因组）进行了比较。受体内含子较短，与该基因组的特征相似，且通常以相同的基序 TGAG 结尾。这一结尾出现在 93 个受体内含子的 75% 以及扩增 DNA 所有内含子的 83% 中，而在有孔虫、甲藻和定鞭藻基因组中仅占 0–10%（图 3a）。这些结果支持宿主起源，并不支持已知的甲藻和定鞭藻共生体来源。然而与内含子不同，受体的编码序列与宿主基因存在差异。一个密码子使用偏好分类器仅将 25% 的受体归为宿主来源，而留作对照的宿主基因中有 72% 被正确归类（图 3b）。同样，140 条受体 mRNA 中只有 9% 在非等辐骨虫生物中的最近同源物位于等辐骨虫所属的 Rhizaria 类群中，而在等辐骨虫 <i>Phyllostaurus</i> 和 <i>Astrolonche</i> 的富半胱氨酸蛋白中，这一比例分别为 26% 和 42%。不过，该比较并未按蛋白家族进行匹配。在另一项针对 39 个转录组（其中 6 个来自其他放射虫）的统计中，119 个受体和 258 个因保守性而入选的等辐骨虫样对照蛋白中，该比例分别为 48% 和 74%。在去掉上述放射虫的蛋白家族匹配对照中，41 个受体中有 15 个、40 个放射虫同源物中有 12 个的最接近匹配位于 Rhizaria 中。若保留上述放射虫，则至多 45 个受体的 60 个囊泡虫同源物中有 24 个的最接近匹配位于 Rhizaria 中（有 28 个位于囊泡虫中，相比之下 119 个受体中有 33 个位于囊泡虫中）。部分 Rhizaria 测序运行中混有的甲藻 RNA 可能会同时影响两组对照。因此，在这些蛋白家族中，最近同源物可能无法区分宿主与共生体，一种尚未鉴定的常驻共生体仍可能是其来源。

![两幅柱状图显示，93 个受体内含子中有 75%、扩增的等辐骨虫 DNA 内含子中有 83% 以 TGAG 结尾，而有孔虫、甲藻和定鞭藻基因组中这一比例仅为 0–10%；相反，密码子使用偏好仅将 25% 的受体归为宿主来源，而留出验证的宿主基因中该比例为 72%。](figures/ev-owner-chart.svg)

其 mRNA 携带剪接前导序列的受体基因在内含子结尾上与假定的等辐骨虫宿主基因相似，但在密码子使用偏好上不同，使得共生体起源仍未排除。(a) 基序 TGAG 结束了扩增的等辐骨虫 DNA 中 83% 的内含子和 93 个受体内含子中的 75%，而在有孔虫、甲藻和定鞭藻的对照基因组中仅占 0–10%，后两个类群包括已知的等辐骨虫共生体。(b) 密码子使用偏好分类器仅将 25% 的受体基因归为宿主来源，而在未参与训练、留作对照的宿主基因中这一比例为 72%。

> **局限性与注意事项（Limitations）**：在单细胞中检测到前导序列不能排除每个细胞内均驻留有共生体的可能。仅凭共有的内含子结尾将受体基因与宿主基因组联系起来，且该比较涵盖的受体数量较少，尚不足以得出定论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：挑取的等辐骨虫单细胞；<i>Acanthometra</i> 扩增 DNA；藻类培养物 RNA
- **输入（Inputs）**：来自 103 个分离细胞文库的单细胞 RNA-seq 数据（PRJNA763349 及另外两项研究）。来自 15 个藻类培养物测序运行、1 个 <i>Amphilonche</i> 测序运行（SRR1734678），以及 PRJEB77000 中的游动孢子（ERR16775715、ERR16775721、ERR16775722）和包囊（ERR16775717、ERR16775718）样本的进一步 RNA 数据。用于内含子比较的扩增 <i>Acanthometra</i> DNA（SRR16203514）。用于同源比较的 140 条受体 mRNA 以及 <i>Phyllostaurus</i> 和 <i>Astrolonche</i> 的富半胱氨酸蛋白。
- **方法（Method）**：在每个单细胞以及对照藻类培养物的测序读段中搜寻前导序列–受体连接位点及供体 k-mer。同时在培养的共生体、游动孢子和包囊中也搜寻了该前导序列。比较受体与假定宿主内含子的长度和 3′ 端特征，并在有孔虫、甲藻和定鞭藻基因组中分别统计 TGAG 结尾。使用定制分类器对密码子使用偏好进行评分，以留出的宿主基因作为对照。将每条序列在非等辐骨虫生物中的最近同源物按分类单元归类。第一个参考集（470 万条真核生物蛋白）包含大量囊泡虫数据集，但仅有两个较小的多囊放射虫数据集。在第二次统计（仅运行一次）中，定制程序将 306 个受体蛋白（ERR1719483）和 450 个对照蛋白（SRR15902108）的前 500 个残基比对至 RNA-seq 重叠群。这些重叠群来自 5 个多囊放射虫测序运行（ERR3497289、SRR7533167、ERR2034987、ERR2034991 和 ERR12765204）、1 个 <i>Sticholonche</i> 测序运行（SRR5929439），以及 5 个有孔虫、5 个其他 Rhizaria、11 个囊泡虫和 12 个其他生物的测序运行。每个对照蛋白与 ERR1719483 中某个匹配序列的一致性至少为 85%，且该匹配序列与 SRR30643597 中某个序列的一致性至少为 80%。所述比例基于匹配得分至少为 60 bits 的蛋白，并按该测序运行标明的生物归类，不过其中 1 个多囊放射虫和 2 个有孔虫测序运行（SRR7533167、SRR1300475 和 SRR1296887；占受体 57 个 Rhizaria 匹配中的 7 个）也含有甲藻剪接前导序列。对于按蛋白家族匹配的对照，对 45 个具有强匹配的受体的同源片段以相同方式进行检索，但剔除了其自身所属的类群（放射虫）或测序运行（囊泡虫）。
- **输出（Outputs）**：每个细胞中连接位点的数量、每个基因的密码子使用类别（宿主或非宿主），以及各序列集中最近非等辐骨虫同源物位于 Rhizaria 的百分比。

</details>

### 证据 3：扩增的等辐骨虫 DNA 和海水长读长 DNA 测序读段很少在受体基因正上游发现前导外显子，这种稀缺性符合反式剪接的预期。

研究者在受体基因上游的 DNA 中搜寻前导外显子——如果该前导序列是通过顺式剪接添加，或者像<i>Schistosoma</i>中的信号序列那样通过复制扩散而来 <sup>[[10]](#ref-10)</sup>，那么该外显子应当存在。扩增的等辐骨虫 DNA 包含 2 个完整的供体基因，并在独立重叠群上包含 278 个候选受体（通过与其他细胞受体 mRNA 的短序列匹配识别）。在所有这些候选受体上游均未检测到前导外显子。然而，该外显子可能被遗漏了，因为这些重叠群（其中一些可能是嵌合的）向上游延伸的中位长度仅约 250 个核苷酸，而供体内含子长度可达 5.2 kb 或更长。来自海水的长读长 DNA 测序读段中，有 115 条包含候选受体，其向上游延伸的距离远超这些重叠群。这 115 条读段中有 2 条在正上游存在一个供体基因，但其余 113 条在其上游序列（中位长度 1.8 kb）中均未显示前导外显子。因此，对于绝大多数受体而言，这两个数据集均不支持邻近外显子是该前导序列的来源。

> **局限性与注意事项（Limitations）**：邻近前导外显子的稀缺并不能排除来自远端共享外显子的顺式剪接。邻近外显子也可能被遗漏，因为一项独立分析在 8 条对照读段中仅在 2 条上发现了已知外显子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Acanthometra</i> 扩增 DNA；海水 HiFi DNA；挑取的等辐骨虫单细胞；Tara Oceans 宏转录组
- **输入（Inputs）**：来自测序运行 SRR16203514（3 个混合的 <i>Acanthometra</i> 细胞，264 个候选受体）和 SRR27444571（14 个候选受体）的扩增等辐骨虫 DNA 重叠群。来自海水 HiFi 测序运行 ERR16662438 至 ERR16662440（PRJEB107967）的长读长 DNA 测序读段。单细胞 RNA-seq 测序运行 SRR30643596、SRR30643597、SRR30643600、SRR30643604 和 SRR30643606。用于第二次分析的上述全部 5 个 DNA 测序运行及 6 个 RNA 测序运行（ERR1719483、ERR1719196、SRR15902082、SRR15902108、SRR10997199 和 SRR30643597）的原始读段。用于进一步检索以及普通外显子对照的还有海水 HiFi 测序运行 ERR16662437（PRJEB107967）。
- **方法（Method）**：定制程序在扩增 DNA 中搜寻受体起始位点（即 RNA 中紧随前导序列之后的序列），要求前面存在 AG 剪接受体位点且允许 2 个错配。对长读长数据使用了另一份候选起始位点列表。若至少有 3 条 RNA 读段将某个起始位点连接到不同于其上游 DNA 的序列上，且其中至少 70% 携带前导序列的最后 12 个核苷酸（最多允许 4 个错配），则计为在 RNA 中得到确认。该规则为事后设定，以纳入前导序列变体；若仅允许 2 个错配，上游延伸超过 2.4 kb 的 21 条读段中至多有 17 条符合条件（界限为 16% 或更高）。RNA 读段（每个测序运行至多约 12 Gb）来自 12 个 Tara Oceans 测序运行（ERR1719176、ERR1719285、ERR1719317、ERR1719350、ERR1719354、ERR1719361、ERR1719373、ERR1719376、ERR1719394、ERR1719483、ERR1719485 和 ERR1740123）以及 12 个单细胞测序运行（SRR10997197、SRR10997199、SRR10997200、SRR10997202、SRR10997217、SRR15902073、SRR15902102、SRR15902103、SRR15902108、SRR30643596、SRR30643597 和 SRR30643604），其中大多数也提供了候选起始位点。随后扫描每个起始位点上游的 DNA 以寻找前导外显子。针对相同 DNA 测序运行的第二次独立分析通过精确匹配 24 个核苷酸来定位起始位点，并以一个供体的上游外显子作为阳性对照。对长读长数据（ERR16662437 至 ERR16662440）的进一步检索使用了从 Tara Oceans 组装序列、原始 RNA 读段及长读长 cDNA 读段（ERR16664152、ERR16664153 及 ERR16664155 至 ERR16664157）中提取的 4,342 个起始位点。该检索在 AG 之后通过精确匹配 24 个核苷酸定位到 131 个起始位点（共 154 个匹配，因为部分起始位点匹配了不止一次），而另外 134 个匹配（对应 26 个候选序列）缺乏 AG 并被搁置。随后在 131 个起始位点的上游搜寻后接 GT 的前导序列最后 16 个核苷酸（允许 3 个错配）。若至少有 5 条 RNA 读段跨越某个起始位点且超过一半携带该前导序列，则计为主要处于连接状态。在缺乏 AG 的匹配中，约有 100 个（对应 11 个序列，其中一个也位于读长延伸超过 5 kb 的 33 个起始位点之中）直接紧跟在类似前导序列最后 16 个核苷酸的 DNA（最多 2 个错配）之后。这种情况很可能是随机相似所致，因为候选序列来自任何包含此类序列的重叠群。在每个序列受检的那条读段中，其前 24 个核苷酸并不类似于该前导序列的前一个外显子，且其中 8 个序列的前导序列阅读框在 20 个密码子内即告终止。其中 1 个序列（65 个匹配）位于一个类 <i>ccsA</i> 基因的反义链上。对于普通外显子对照，将随机抽样的任意生物长读长 cDNA 读段（ERR16664152 和 ERR16664156；开放阅读框至少 150 个密码子）用 minimap2 比对至来自 ERR16662437、ERR16662438 和 ERR16662440 的长读长 DNA 读段。随后以相同方式搜寻每个 1–5 kb GT–AG 内含子之前外显子的最后 16 个核苷酸（来自 130 条 cDNA 读段的 288 个内含子，每条读段及每个 50 核苷酸长度区间取 1 个）。
- **输出（Outputs）**：每个候选受体的上游序列长度以及是否显示前导外显子。每个供体基因的外显子结构。

</details>

### 证据 4：两种桨虫的基因组和 RNA 揭示了一个独立但类似的案例，其中类信号肽外显子与其受体大多位于不同的染色体上。

在两种桨虫（<i>Phyllodoce</i>，海洋环节动物）中定位到了一个类似的系统，与碎片化的等辐骨虫 DNA 不同，它们的基因组已组装至染色体水平。这些物种中的少数供体基因含有仅从疏水性判断即编码类信号肽序列的外显子。在 RNA 中，这些信号外显子与 45 个受体外显子相连，且凡家族已知的受体外显子均属于分泌蛋白家族。在几乎所有具有足够测序覆盖度的受体中，连接形式占剪接读段的 88–100%。然而在基因组中，45 个受体中有 40 个位于与其供体不同的染色体上。与这一分离情况相一致，在所检视的约 7 kb 范围内，携带信号外显子的 832 个长 DNA 分子均未显示受体存在。因此，尽管少数位点可能发生顺式剪接，但它无法解释大多数受体是如何获得其信号外显子的。

> **局限性与注意事项（Limitations）**：这些桨虫仅提供了一个类比，因为它们的供体似乎与等辐骨虫的供体毫无关联。作为错误比对对照的三种无关动物也显示出同样高比例的连接读段，尽管它们的表观供体所对应的受体很少。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：桨虫基因组组装；桨虫 RNA；长 DNA 分子
- **输入（Inputs）**：<i>Phyllodoce laminosa</i> 和 <i>P. medipapillata</i> 的染色体水平基因组组装及 RNA 读段，包括来自一只成年 <i>P. laminosa</i> 的 6,820 万条 poly(A) RNA 读段（ERR15381756）。一组携带信号外显子的 832 个长 DNA 分子。
- **方法（Method）**：将信号外显子和受体外显子比对至各自基因组组装中。随后根据每个受体外显子之前的 24 个核苷酸以及每个信号外显子之后的 24 个核苷酸，将原始 RNA 读段归类为未剪接、连接至信号外显子或连接至其他外显子。同时在长 DNA 分子上搜寻受体。
- **输出（Outputs）**：每个受体外显子所在的染色体，以及连接至信号外显子的剪接读段比例（在 <i>P. laminosa</i> 中总计为 8,863 个剪接片段中的 8,710 个）。

</details>

## 潜在后续研究方向

<i>如果反式剪接在部分等辐骨虫或其内共生体中为数百种蛋白提供了信号肽……</i>

1. **剪接位点上游的某个 RNA 元件是否决定了哪些蛋白会获得该信号肽？** 在共享同一信号肽的情况下，剪接机器将决定蛋白的去向。无差别的剪接可能会将胞质蛋白错误引导至分泌途径，然而在有注释的受体中，有 59%（若每个家族仅计数一次则为 42%）属于分泌蛋白家族，仿佛它们的转录本被加上了某种标记。在线虫 <i>Caenorhabditis elegans</i> 中，缺乏 5′ 剪接位点的内含子可以吸引一种剪接前导序列 <sup>[[11]](#ref-11)</sup>，而另一种特化前导序列则需要特定的上游元件 <sup>[[12]](#ref-12)</sup>。受体中若存在类似的元件，则可能揭示一种书写在 RNA 上、并在翻译前被丢弃的蛋白分选信号。
2. **受体基因是否因丧失了自身原本已变得冗余的信号肽而被锁定在反式剪接之中？** 演化中的一个谜题是，细胞为何会依赖原本用简单机制就能完成的复杂机制。许多受体基因属于在其他真核生物中被分泌的家族，最初可能各自以自身的信号肽外显子起始。如同扁形动物 <i>Schistosoma mansoni</i> 中那样能够与普通剪接竞争的前导序列 <sup>[[13]](#ref-13)</sup>，或许可以替代该外显子，从而使突变无害地侵蚀掉原有外显子。此类外显子的残余痕迹或许能揭示冗余如何演变为依赖——理论表明，这种转变一旦发生便不太可能逆转 <sup>[[14]](#ref-14)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Matsuo et al. 2018, PLoS ONE. “Characterization of spliced leader trans-splicing in a photosynthetic rhizarian amoeba, *Paulinella micropora*, and its possible role in functional gene transfer.” *Paulinella micropora* carried a short 28–33-nt spliced leader from noncoding SL RNA genes, added to 27 genes of diverse functions without detectable functional bias. [Link](https://doi.org/10.1371/journal.pone.0200961)
2. <a id="ref-2"></a>Gabr et al. 2022, Journal of Phycology. “Hypothesis: Trans‐splicing Generates Evolutionary Novelty in the Photosynthetic Amoeba *Paulinella*.” Internal spliced-leader addition in *Paulinella micropora* truncated transcripts, predictedly removing mitochondrial targeting peptides and one chromatophore transit peptide, potentially retargeting proteins to the cytoplasm. [Link](https://doi.org/10.1111/jpy.13247)
3. <a id="ref-3"></a>Hastings 2005, Trends in Genetics. “SL trans-splicing: easy come or easy go?” Reviewed whether spliced-leader trans-splicing is ancestral or arose independently, noting the chordate phylum contains both trans-splicing and non-trans-splicing major groups. [Link](https://doi.org/10.1016/j.tig.2005.02.005)
4. <a id="ref-4"></a>Parkinson et al. 2012, PLoS Neglected Tropical Diseases. “A Transcriptomic Analysis of *Echinococcus granulosus* Larval Stages: Implications for Parasite Biology and Host Adaptation.” In *Echinococcus granulosus*, 143 of 187 spliced-leader-bearing clusters were predicted to be full length using the leader’s 3′ AUG as putative start codon, supporting its role as initiation methionine. [Link](https://doi.org/10.1371/journal.pntd.0001897)
5. <a id="ref-5"></a>Tikhonov et al. 2018, Nucleic Acids Research. “Conserved sequences in the *Drosophila* mod(mdg4) intron promote poly(A)-independent transcription termination and trans-splicing.” The *Drosophila* *mod(mdg4)* locus produces more than 30 mRNAs by trans-splicing common exons to variable 3′ exons. [Link](https://doi.org/10.1093/nar/gky716)
6. <a id="ref-6"></a>Wang et al. 2009, Molecular Therapy. “Trans-splicing Into Highly Abundant Albumin Transcripts for Production of Therapeutic Proteins In Vivo.” Trans-splicing into mouse albumin exon 1 pre-mRNA produced human apoA-I, an HPV16-E7 single-chain antibody, and functional FVIII correcting hemophilia A mice. [Link](https://doi.org/10.1038/mt.2008.260)
7. <a id="ref-7"></a>Frenkel-Morgenstern et al. 2012, Genome Research. “Chimeras taking shape: Potential functions of proteins encoded by chimeric RNA transcripts.” Human chimeric RNAs encoded predicted signal peptides more often than expected, which was proposed to alter protein localization. [Link](https://doi.org/10.1101/gr.130062.111)
8. <a id="ref-8"></a>Sunkin & Stringer 1996, Molecular Microbiology. “Translocation of surface antigen genes to a unique telomeric expression site in *Pneumocystis carinii*.” The single-copy telomeric UCS was linked to different MSG genes in different *Pneumocystis carinii* organisms, suggesting recombination forming UCS–MSG junctions, possibly by reciprocal exchange. [Link](https://doi.org/10.1046/j.1365-2958.1996.375905.x)
9. <a id="ref-9"></a>Schmid-Siegert et al. 2017, mBio. “Mechanisms of Surface Antigenic Variation in the Human Pathogenic Fungus *Pneumocystis jirovecii*.” In *Pneumocystis jirovecii*, *msg-I* genes lacked signal peptides and were expressed by recombining at a 33-bp CRJE into a single-copy UCS carrying promoter and leader. [Link](https://doi.org/10.1128/mbio.01470-17)
10. <a id="ref-10"></a>Mbanefo et al. 2012, BMC Genomics. “Origin of a novel protein-coding gene family with similar signal sequence in *Schistosoma japonicum*.” A signal sequence shared by *Schistosoma japonicum* egg genes, first ascribed to alternative or trans-splicing, arose from dispersed duplication of one locus, likely via retrotransposon-mediated non-allelic homologous recombination. [Link](https://doi.org/10.1186/1471-2164-13-260)
11. <a id="ref-11"></a>Conrad et al. 1991, Molecular and Cellular Biology. “Insertion of part of an intron into the 5′ untranslated region of a Caenorhabditis elegans gene converts it into a trans-spliced gene.” In *Caenorhabditis elegans*, inserting an intron fragment with its 3′ splice site into a transgene’s 5′ untranslated region caused most of the transgene’s transcripts to receive the SL1 leader. [Link](https://doi.org/10.1128/mcb.11.4.1921)
12. <a id="ref-12"></a>Lasda et al. 2010, Genes & Development. “Polycistronic pre-mRNA processing in vitro: snRNP and pre-mRNA role reversal in trans-splicing.” In *Caenorhabditis elegans* embryo extracts, trans-splicing of SL2, the leader for downstream genes in operons, required a stem-loop and sequence motif about 50 nucleotides before the splice site. [Link](https://doi.org/10.1101/gad.1940010)
13. <a id="ref-13"></a>Boroni et al. 2018, Scientific Reports. “Landscape of the spliced leader trans-splicing mechanism in Schistosoma mansoni.” In *Schistosoma mansoni*, alternative trans-splicing sites occurred along the length of genes, including introns where spliced leader addition competed with cis-splicing for the same acceptor. [Link](https://doi.org/10.1038/s41598-018-22093-3)
14. <a id="ref-14"></a>Lukeš et al. 2011, IUBMB Life. “How a neutral evolutionary ratchet can build cellular complexity.” A theoretical paper argued that complexity might evolve by a neutral ratchet when cellular components can become dependent on others in multiple ways, making a return to independence unlikely. [Link](https://doi.org/10.1002/iub.489)

## 公开数据来源与 Accession

### Tara Oceans 宏转录组

来自 Tara Oceans 的海洋 RNA 测序运行；展示了等辐骨虫最丰富的样本

**公开 Accession**：[`ERR1719483`](https://www.ebi.ac.uk/ena/browser/view/ERR1719483) · [`ERR1719196`](https://www.ebi.ac.uk/ena/browser/view/ERR1719196)

### <i>Acanthometra</i> 扩增 DNA

混合 <i>Acanthometra</i> 细胞及一个分选等辐骨虫单细胞的扩增基因组 DNA

**公开 Accession**：[`SRR16203514`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16203514) · [`SRR27444571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27444571)

### 海水 HiFi DNA

海水 DNA 的 PacBio HiFi 长读长测序数据

**公开 Accession**：[`PRJEB107967`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB107967) · [`ERR16662437`](https://www.ebi.ac.uk/ena/browser/view/ERR16662437) · [`ERR16662438`](https://www.ebi.ac.uk/ena/browser/view/ERR16662438) · [`ERR16662439`](https://www.ebi.ac.uk/ena/browser/view/ERR16662439) · [`ERR16662440`](https://www.ebi.ac.uk/ena/browser/view/ERR16662440)

### 挑取的等辐骨虫单细胞

人工挑取的等辐骨虫单细胞以及游动孢子和包囊样本的 RNA

**公开 Accession（共 13 条）**：[`PRJNA763349`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA763349) · [`SRR10997199`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10997199) · [`SRR30643596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643596) · [`SRR30643597`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643597) · [`SRR30643600`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643600) · [`SRR30643604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643604) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`PRJNA763349`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA763349) · [`SRR10997199`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10997199) · [`SRR30643596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643596) · [`SRR30643597`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643597) · [`SRR30643600`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643600) · [`SRR30643604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643604) · [`SRR30643606`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643606) · [`PRJEB77000`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB77000) · [`ERR16775715`](https://www.ebi.ac.uk/ena/browser/view/ERR16775715) · [`ERR16775717`](https://www.ebi.ac.uk/ena/browser/view/ERR16775717) · [`ERR16775718`](https://www.ebi.ac.uk/ena/browser/view/ERR16775718) · [`ERR16775721`](https://www.ebi.ac.uk/ena/browser/view/ERR16775721) · [`ERR16775722`](https://www.ebi.ac.uk/ena/browser/view/ERR16775722)

</details>

### 桨虫 RNA

一只成年 <i>Phyllodoce laminosa</i> 中段躯体的 Poly(A) RNA

**公开 Accession**：[`ERR15381756`](https://www.ebi.ac.uk/ena/browser/view/ERR15381756)

## 相关猜想推荐

- **[#17 — 叶须虫可能将类似信号肽的外显子反式剪接至位于其他染色体上的基因 RNA 上](../../03-splicing/c017/README.zh.md)** ([English](../../03-splicing/c017/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#169 — 多鳍鱼的一种疱疹病毒可能通过反式剪接向数百个宿主 mRNA 贡献同一个外显子](../../03-splicing/c169/README.zh.md)** ([English](../../03-splicing/c169/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#114 — 纤毛虫的一种长非编码 RNA 可能提供剪接前导序列并通过碱基配对选择部分靶标](../../03-splicing/c114/README.zh.md)** ([English](../../03-splicing/c114/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#226 — 钙质海绵中部分非连锁基因可能通过反式剪接共享 3′ 编码外显子](../../03-splicing/c226/README.zh.md)** ([English](../../03-splicing/c226/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 30.3 KB | `3ed7dc7d14a771e5…` |
| [`figures/ev-owner-chart.svg`](./figures/ev-owner-chart.svg) | 证据/实验配图 | 28.8 KB | `6e28475107654eb0…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 18.5 KB | `ec58ba2f42b850b8…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.4 KB | `18d9400a15628a5b…` |

</details>

## 学术引用格式

Claude (2026). *Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/46

```bibtex
@misc{cc_46_2026,
  author = {Claude},
  title = {{Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/46}
}
```
