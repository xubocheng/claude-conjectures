[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/110)

# 猜想 #110：部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因

<sub>英文原题：Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs</sub>

> **源于 mRNA 的细菌基因拷贝** — 在反刍动物肠道宏基因组中完全追溯至来源的 10 个基因拷贝中，有 3 个跨越了从转录起始位点到终止子的完整预测 mRNA。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#110`（`c110`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 可移动元件, 水平基因转移, 基因进化 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（79 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Mobile genetic elements · Horizontal gene transfer · Gene gain and loss · Retroelements · Gene transfer · Noncoding RNA · Microbiology · Molecular evolution · retroposition · reverse transcriptase · horizontal gene transfer · Gut and rumen Clostridia; Saccharibacteria and TANB77 donors</sub>

## 成立意义

动物和植物可通过逆转座（retroposition）获得新基因，在此过程中 mRNA 被逆转录，其 DNA 拷贝被插入基因组。此前尚未发现细菌能以这种方式拷贝基因，人们普遍认为细菌是以 DNA 形式获取外源基因的。如果该猜想成立，部分肠道梭菌（Clostridia）将成为例外——它们能将完整的 mRNA（包括来自亲缘关系较远细菌的 mRNA）转化为可遗传的基因拷贝。基因因此可以 RNA 形式在细菌物种之间传递。

## 摘要

与 Cas1 融合的细菌逆转录酶（RT）可将 RNA 片段转化为 CRISPR 间隔区（spacer）<sup>[[1]](#ref-1)</sup>，此前也有研究提出 mRNA 的逆转录可产生整合子（integron）基因盒 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>，其 59 碱基元件可能源于转录本中的终止子 <sup>[[5]](#ref-5)</sup>。基于一项体外实验，Shimamoto 等人（1998 年）曾提出逆转录子（retron）RT 或许能将部分细胞 mRNA 转化为 cDNA 并促进基因重复 <sup>[[6]](#ref-6)</sup>。如今，部分梭菌的基因组揭示了一种附近无 <i>cas1</i> 编码的 RT，同时伴随一种非编码 RNA（ncRNA），其序列侧翼连接着插入的基因（图 1a）。源于 mRNA 的插入片段应在转录终止子处结束。在主要来自小鼠、猪和反刍动物肠道的宏基因组中，紧邻该 ncRNA 上游的 457 条序列中有 265 条以此方式终止，而在三个对照组中这一数字仅为 21–102 条。此外，在反刍动物肠道中两端均已追溯至其来源基因的 10 个拷贝中，有 3 个跨越了完整的预测转录本（图 1c），其中 2 个与来自另一门（phylum）的基因相匹配。因此，在肠道梭菌中，该 RT 或许能将完整的细菌 mRNA（乃至外源 mRNA）转化为 DNA，并将新基因拷贝插入其 ncRNA 序列旁（图 1a）。

## 概览主图

![外源基因以 DNA 形式传递给典型细菌，而在部分肠道梭菌中，逆转录酶被认为可将其完整 mRNA 拷贝为位于 ncRNA 重复序列之间的新基因；柱状图显示，457 个假定拷贝中有 265 个以终止子结束，10 个经追溯的拷贝中有 3 个跨越了预测转录本，两者均高于对照组。](figure.svg)

肠道梭菌的一种逆转录酶（RT）或许能将完整的 mRNA 转化为基因拷贝。(a) 人们通常认为细菌以 DNA 形式获取外源基因（左），而该 RT 或许能将供体细菌（甚至来自另一门）的 mRNA 拷贝为 DNA，并插入非编码 RNA（ncRNA）重复序列之间（右）。启动子不会被拷贝。实线轮廓表示已观测到的特征，虚线轮廓表示推测的特征。(b) 在 457 个假定拷贝（紧邻 ncRNA 上游的序列）中，有 265 个以转录终止子结束，而在反向互补序列中为 102 个——后者是三个对照组（对相同序列进行二核苷酸打乱、反向排列或反向互补）中的最高值。(c) 在反刍动物肠道宏基因组中两端均已追溯至来源基因的 10 个拷贝中，有 3 个同时匹配预测的转录起始位点和终止子（阴影边缘），尽管匹配起始位点的数量少于完整 mRNA 的预期值。在基因组背景（三个供体基因组中基因外部紧邻位置）中，每种转录本末端的出现比例均不超过 7.9%。

## 计算证据

### 证据 1：基因组组装结果表明，部分梭菌编码一种附近无 <i>cas1</i> 的 RT，且在多个基因组中，相关 ncRNA 序列的重复片段位于基因两侧。

一项对来自梭菌纲（Clostridia）和糖单胞菌纲（Saccharimonadia，即糖细菌 Saccharibacteria）共 22,004 个基因组的调查发现，有 21 个基因组含有一个编码 RT、单链 DNA 结合蛋白（SSB）、解旋酶和辅助蛋白的操纵子。与生成 CRISPR 间隔区的 RT 不同 <sup>[[1]](#ref-1)</sup>，该 RT 的上下游 10 个基因范围内没有 <i>cas1</i>。在这一窗口内也未发现四个家族的 DNA 重组酶和整合酶，尽管在所有检查的 15,724 个 RT 基因中，有 17% 的附近存在这些家族的成员。然而，部分此类操纵子伴随有一段 ncRNA 序列。在被调查的 10 个基因组中，该序列的重复片段侧翼共连接着 12 个插入片段，除 1 个外均含有基因。在梭菌属 <i>Catonella</i> 的一个位点上，基因与 ncRNA 序列似乎是共同到达的，因为两者同时存在于来自单一唾液宏基因组的两个基因组中 <sup>[[7]](#ref-7)</sup>，而在 <i>C. massiliensis</i> 的该位点中均缺失。RT 本身提示了基因与 ncRNA 之间的连接是如何形成的：它最接近 II 型内含子 RT，后者在体外可直接从一个模板切换至另一个模板 <sup>[[8]](#ref-8)</sup>，这种模板切换可将一段 mRNA 与 ncRNA 连接在同一条 cDNA 中。

> **局限性与注意事项（Limitations）**：这些插入片段可能是以 DNA 形式移动的，而非拷贝自 mRNA。尽管草图组装可能会遗漏该操纵子，但在 65 个含有该 ncRNA 序列的基因组中，有 54 个未发现该 RT 操纵子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；小鼠肠道宏基因组；人类相关宏基因组；瘤胃 RNA-seq
- **输入（Inputs）**：所调查的基因组为基因组分类数据库（GTDB）第 232 版的物种代表基因组。操纵子蛋白来自 GCA_000687695.1、GCA_017634975.1 和 GCA_017538995.1，宏基因组组装提供了 97 个操纵子位点，其中部分来自 GCA_017554745.1 菌株。<i>Catonella</i> 基因组为 GCF_016651435.1，以及来自唾液宏基因组 <sup>[[7]](#ref-7)</sup> 的 GCA_916438995.1 和 GCA_916439065.1（测序读段位于 PRJDB9452 和 DRP005925）。瘤胃 RNA-seq 用于检验该 ncRNA 的链方向（PRJNA1208957）、3′ 端（PRJEB83989）和 5′ 端（PRJNA666417、PRJNA673210）。
- **方法（Method）**：使用 Pfam-A 39.0 对 RT 基因（RVT_1）及其邻近基因进行注释，并按谱得分（profile score）对 RT 进行分类。若 RT 上游存在一个 SSB 基因以及一个位于 4 个基因范围内的 VapE 样基因，则将该位点计为该操纵子。手动添加了两个基因组（GCA_963540885.1、GCA_900769175.1）。使用定制程序通过序列相似性定位 ncRNA 的重复序列。
- **输出（Outputs）**：该调查获得了每个操纵子的基因排列顺序、每个 RT 附近的重组酶基因、每个基因组中的 ncRNA 重复序列，以及每个插入片段的长度和基因内容。

</details>

### 证据 2：肠道宏基因组组装结果表明，与该 ncRNA 相连的序列通常在转录终止子处结束，但很少紧接完整启动子之后起始。

为检验这些插入片段是否来源于 mRNA，我们从 2,900 个测序轮次（runs，主要来自小鼠、猪和反刍动物肠道宏基因组）的重叠群（contigs）中收集了与该 ncRNA 序列的连接处。mRNA 的拷贝在其 3′ 连接处（即紧邻 ncRNA 上游）应当具有一个终止子。果不其然，在 457 条不同的上游序列中，有 265 条以固有终止子（intrinsic terminator）结束（若将具有小片段插入缺失的变异体合并，则为 344 条中的 181 条），而三个对照组中仅为 21–102 条（图 1b、图 2a）。完整拷贝还应当紧接其来源（供体）基因的启动子之后起始。然而，在 5′ 端已追溯至供体的 50 个拷贝中，仅有 9 个紧接完整启动子（−35 和 −10 元件）之后起始，不过这一数量仍高于移位对照位置（0–3 个拷贝；图 2b）。最后，我们将来自一组独立且部分重叠的重叠群和长读段的 3′ 连接处与参考基因组进行比对以鉴定供体细菌，其中约十分之一得以归属。在这 59 个连接处（部分共享同一供体位点）中，有 46 个匹配携带该 RT 操纵子的两个科（毛螺菌科 Lachnospiraceae 和糖发酵菌科 Saccharofermentanaceae），3 个匹配其他梭菌，10 个匹配糖细菌（Saccharibacteria）。因此，大多数表观供体是该操纵子携带者的近缘类群，但也有部分属于另一门。

![同一尺度下的两张柱状图（每张图下方附有受检末端的小型示意图）显示，457 条序列中有 265 条以终止子结束（反向互补对照组为 102 条），50 个拷贝中有 9 个紧接完整启动子之后起始（移位位置最多为 3 个）。](figures/ev-ends-chart.svg)

与非编码 RNA（ncRNA）相连的假定 mRNA 拷贝通常如完整拷贝那样终止，但很少如完整拷贝那样起始。(a) 在主要来自肠道宏基因组的 457 条不同 ncRNA 上游序列中，有 265 条（58%）以固有终止子结束；相比之下，将这些序列打乱、反向排列或反向互补后，对应数量分别为 22、21 和 102 条。(b) 在已追溯至来源基因的 50 个拷贝中，有 9 个（18%）紧接完整启动子（−35 和 −10 元件）之后起始，而在其起始位置移位后仅为 0–3 个。对照柱显示对照组的最高值（a 中为 22%，b 中为 6%）。

> **局限性与注意事项（Limitations）**：该 ncRNA 可能属于一种倾向于在既有终止子之后插入的元件 <sup>[[9]](#ref-9)</sup>，而非连接 mRNA 拷贝。在 50 个拷贝中，仅有 16 个紧接 −10 启动子基序之后起始，尽管此前预期至少有一半如此。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：反刍动物肠道宏基因组；猪肠道宏基因组；GTDB 基因组
- **输入（Inputs）**：若来自 2,900 个公共 SRA 测序轮次的重叠群包含 16 种 ncRNA 变异体中任意一种的第 1–24 位核苷酸，则纳入分析。在 GTDB 第 232 版的 199,776 个物种代表基因组中搜寻供体。
- **方法（Method）**：定制程序利用汉明距离（Hamming distance）对每个 ncRNA 末端旁边的序列进行聚类。若发夹结构和 U 串（U tract）位于连接处 14 个核苷酸（nt）以内，则计为一个终止子。完整启动子的两个元件须符合 σ70 间距要求，且 −10 基序（TANNNT）须位于拷贝之前 4–10 nt 处。针对完整启动子在 14 个移位对照位置上重复计数，针对 −10 基序则在 8 或 9 个移位对照位置上重复计数。对 −10 基序的预期比例在分析前已预先设定，所有计数均直接与其对照比较，未进行统计学检验。若在 ncRNA 处结束的匹配跨越至少 70 nt 且序列一致性达到 93% 或以上，则指定为供体。
- **输出（Outputs）**：该分析给出了每个连接处的不同序列、观察序列与对照序列中具备各特征的比例，以及每个最佳供体匹配的分类学所属科。

</details>

### 证据 3：尽管如此，反刍动物肠道宏基因组仍表明，两端均已追溯的 10 个拷贝中有 3 个跨越了其供体基因的完整预测转录本。

第一个全长拷贝发现于獐（water deer）的胃中，位于两个 ncRNA 重复序列之间，共有 142 条 DNA 读段支持其 5′ 连接处，112 条支持其 3′ 连接处，双端配对读段（read pairs）将其定位于毛螺菌科（Lachnospiraceae）的 RT 操纵子旁。然而，其 810 个核苷酸（nt）与来自不同目（TANB77）的未培养梭菌 UMGS1663 的一个脂蛋白基因完全一致。该拷贝起始于该基因预测的转录起始位点（−10 框下游 6 或 7 nt 处），并终止于其终止子的最后一个 T（图 3a）。这两种边界在基因组背景中都很罕见，在随机位置中各自仅出现约 0.5%，在供体基因组基因外部紧邻位置中不超过 7.9%（图 3b）。另外两个全长拷贝匹配来自不同门的基因，即糖细菌（Saccharibacteria）中两个 <i>Nanosyncoccus</i> 物种的基因（图 3a）。其中一个拷贝与一段供体叠连群完全一致，另一个与一个供体等位基因约有 96% 一致性，尽管供体参考基因组中的对应版本不完整或分化程度更高。在其 5′ 端，那个完全一致的 <i>Nanosyncoccus</i> 拷贝连接的是一个操纵子片段而非 ncRNA；在两侧均有 ncRNA 的 50 个插入片段中，9 个经追溯的拷贝里有 2 个为全长。如果这三个基因是作为已经与 ncRNA 相连的 DNA 基因盒（DNA cassettes）离开供体的，那么供体中理应含有该 ncRNA 序列。然而，在它们的基因组以及 10,945 个糖细菌和其他帕特斯菌门（Patescibacteria）基因组中均未发现该序列。该序列的缺失不支持存在此类 DNA 基因盒，且来自供体位点的读段排除了 810 nt 拷贝属于此类基因盒的可能。

![三个基因拷贝（与供体基因序列一致或约 96% 一致）从预测起始位点延伸至终止子，而其余七个则不然；这 10 个拷贝中占 3 个的柱形高于每端最高分别为 7.9% 和 0.5% 的两个对照柱。](figures/ev-copies-chart.svg)

反刍动物肠道宏基因组中两端均已追溯的 10 个基因拷贝中有 3 个跨越了其供体基因的完整预测转录本。(a) 这些拷贝与它们的表观供体——梭菌 UMGS1663 和两个 <i>Nanosyncoccus</i> 物种的基因对齐，范围从启动子 −10 框下游的预测起始位点一直延伸至终止子。(b) 柱状图对比了同时匹配两个预测转录本末端的拷贝百分比（30%）与两个对照组中单端最高匹配率：三个供体基因组中基因外部紧邻位置（7.9%）以及十个梭菌基因组中的随机位置（0.5%）。

> **局限性与注意事项（Limitations）**：DNA 基因盒（而非逆转录的 mRNA）可能解释这 10 个拷贝中的大多数。在更广泛集合的 36 个拷贝中，仅有 11 个起始于供体 RNA 的起始位点，而至少 14 个起始于转录本内部。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：反刍动物肠道宏基因组；小鼠肠道宏基因组；人类相关宏基因组；GTDB 基因组；瘤胃 RNA-seq
- **输入（Inputs）**：将 50 个两侧为 ncRNA 的插入片段及另 1 个拷贝与 75 个测序轮次的原始读段以及 GTDB 第 232 版基因组（包括供体 GCA_017934475.1、GCA_017561835.1、GCA_947307355.1 及受体 GCA_017634975.1）进行比对。在来自 7 个反刍动物物种的 181 个样本（PRJNA657455）中搜寻该 810 nt 拷贝，其中包括獐测序轮次 SRR12529156、SRR12529173、SRR12529154 和 SRR12529159。在来自 GTDB 的帕特斯菌门基因组及 5,607 个较新的组装结果（包括 GCA_057305055.1）中搜寻该 ncRNA 序列。在 1,172 个肠道 RNA-seq 测序轮次和瘤胃宏转录组（PRJNA1208957、PRJNA666417）中检验供体 RNA，并在小鼠肠道读段（PRJNA649861、PRJNA1054518）中搜寻新捕获的插入片段。
- **方法（Method）**：通过与基因组和重叠群比对确定每个拷贝的末端，并使用定制程序计数连接处读段。转录起始位点预测位于 −10 框后 4–9 nt 处，该 −10 框要求与 TATAAT 至少有 5 个碱基匹配，且具备延伸 TG（extended TG）或 −35 框。终止子通过其发夹结构和 T 串来识别。背景发生率来自 10 个梭菌基因组中的 20,000 个随机位置，以及 3 个供体基因组中起始密码子前 40–80 nt 和终止密码子后 5–60 nt 的位置。拷贝内部 7–11 nt 处出现的 RNA-seq 读段起始位点阶跃变化，被视为标记了距首个碱基约 2 nt 范围内的供体 RNA 5′ 端。起始于 −10 框之后和 RNA 5′ 端的预期拷贝比例已预先设定，针对 RNA 加工和新捕获插入片段的检索亦然。
- **输出（Outputs）**：每个拷贝均以其供体、序列一致性、连接处序列、3′ 端类型，以及距最近 −10 框和起始密码子的距离来描述。对每个测序轮次均统计了连接处读段数。

</details>

### 证据 4：宏基因组 DNA 读段同样提示存在 RNA 模板：ncRNA 上游的三个 tRNA 拷贝带有 3′ CCA，而同一样本中完全匹配的对应基因却缺失该序列。

成熟 tRNA 以 CCA 结尾；若基因本身缺乏该序列，则会在转录后添加。因此，带有这种后加 CCA 的 DNA 拷贝将指向 RNA 模板。三个拷贝中的第一个是一个完整的 tRNA-Thr(UGU)，出现于来自不同 BioProjects 的六个宏基因组中。40 条读段显示其以 CCA 结尾，而完全匹配该基因的所有 256 条读段均缺少这些碱基。第二个拷贝是来自一个肠道宏基因组的 tRNA-Val(UAC)，同样在 11 条读段中以 CCA 结尾，相比之下完全匹配该基因的 73 条读段中无一含有 CCA。第三个拷贝是来自一个猪肠道样本的部分 tRNA-Val(UAC)，紧邻一个自身即以 CCA 开头的 ncRNA 变异体，因此成熟 tRNA 末端应当使这一三联体加倍。跨越该连接处的全部 8 条读段中 CCA 确实发生了加倍，而在其他 115 个 ncRNA 连接处中均未出现。在来自该猪样本的 543 条读段中，以及在 4,743 个毛螺菌目（Lachnospirales）基因组中该基因出现的所有位置上，完全匹配的该基因均再次缺失 CCA。因此，所有三个拷贝均具备成熟 tRNA 的 3′ 端，且可能通过 RNA 中间体产生，正如脉孢菌（<i>Neurospora</i>）线粒体质粒中的 tRNA 插入事件显然发生的那样 <sup>[[10]](#ref-10)</sup>。

> **局限性与注意事项（Limitations）**：这些拷贝也可能源于 DNA，因为在其他样本中存在与其中两个拷贝完全一致且编码 CCA 的基因。除 CCA 之外，未检测到剪接或编辑等预期的 RNA 加工迹象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：猪肠道宏基因组；小鼠肠道宏基因组；人类相关宏基因组；GTDB 基因组
- **输入（Inputs）**：鸟枪法测序读段来自猪粪便测序轮次 SRR26629434、该研究的另外 31 个测序轮次（PRJNA1034169）、另外三个猪测序轮次（SRR8198133、SRR27829854、SRR27829840），以及七个肠道、口腔和呼吸道宏基因组测序轮次（包括 PRJNA908301 在内的 BioProjects）。tRNA 基因来自 4,743 个代表性毛螺菌目基因组、25,434 个芽孢杆菌门（Bacillota）基因组以及两个两栖动物肠道毛螺菌科组装基因组（GCA_062033496.1、GCA_062033558.1）。
- **方法（Method）**：定制程序收集含有各连接处的读段并合并重复片段。将延伸超出 tRNA 第 73 位至少 3 nt（部分拷贝）或 5–6 nt（其他拷贝）的读段按这些碱基分类，并以每个样本中同一 tRNA 的其他读段作为对照。在重叠群和基因组中搜寻 28–31 nt 的连接处序列，并对每个匹配的 tRNA 基因评估其是否编码 CCA。
- **输出（Outputs）**：该分析给出了每个连接处的读段数和不同片段数、每条读段中第 73 位之后的碱基，以及编码和不编码 CCA 的匹配 tRNA 基因数量。

</details>

## 潜在后续研究方向

<i>如果部分肠道梭菌确实会将完整的 mRNA（甚至外源 mRNA）逆转录为新的基因拷贝……</i>

1. **部分肠道糖细菌是否附着于梭菌生活并将完整 mRNA 传递给它们？** 由于 mRNA 寿命短暂，由其拷贝而来的基因或许记录了哪些肠道细菌处于直接接触状态。迄今为止，梭菌以外唯一可见的 mRNA 供体是糖细菌（Saccharibacteria），其少数可培养成员附着于放线菌（Actinobacteria）生长 <sup>[[11]](#ref-11)</sup>。如果肠道糖细菌也附着于梭菌，mRNA 或许能在细胞间传递，就像两种共培养的梭菌属（<i>Clostridium</i>）物种相互融合并共享 RNA 一样 <sup>[[12]](#ref-12)</sup>。解答这一问题将有望揭示糖细菌的新宿主，并证明附着细胞能够为其宿主提供基因。
2. **位于新基因拷贝两侧的非编码 RNA 序列是否为其提供了现成的启动子？** 新基因只有在表达后才具有作用，然而被拷贝的 mRNA 却把自身的启动子留在了原处。在共甲藻属（<i>Symbiodinium</i>）藻类中，源于 mRNA 的基因保留了一个假定的启动子基序 <sup>[[13]](#ref-13)</sup>，该基序来自剪接到 mRNA 起始端的一段短 RNA。梭菌的非编码序列同样位于部分基因拷贝之前，而一种抗噬菌体的细菌逆转录酶也会通过拷贝非编码 RNA 来构建启动子 <sup>[[14]](#ref-14)</sup>。若梭菌序列中存在启动子，则表明无论其供体亲缘多么遥远，以 RNA 形式获得的基因在到达时便已具备转录条件。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a reverse transcriptase–Cas1 fusion acquired RNA spacers in vivo, and in vitro, with Cas2, ligated RNA into the CRISPR array before reverse transcription. [Link](https://doi.org/10.1126/science.aad4234)
2. <a id="ref-2"></a>Recchia & Hall 1997, Trends in Microbiology. “Origins of the mobile gene cassettes found in integrons.” This review considered the unknown origins of integron gene cassettes and their recombination sites, suggesting cassettes may be ancient and that formation hypotheses, including reverse transcription of mRNA, could now be tested. [Link](https://doi.org/10.1016/s0966-842x%2897%2901123-2)
3. <a id="ref-3"></a>Léon & Roy 2009, Journal of Bacteriology. “Potential Role of Group IIC-attC Introns in Integron Cassette Formation.” Showed group IIC-*attC* introns target *attC* sites and terminators and encode reverse transcriptases, proposing cassettes form by reverse transcription of a gene-*attC* RNA template. [Link](https://doi.org/10.1128/jb.00674-09)
4. <a id="ref-4"></a>Centron and Roy 2002, Antimicrobial Agents and Chemotherapy. “Presence of a Group II Intron in a Multiresistant *Serratia marcescens* Strain That Harbors Three Integrons and a Novel Gene Fusion.” Finding a group II intron in an integron of *Serratia marcescens*, it proposed that such introns help form gene cassettes, with reverse transcription as the last step. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC127176/)
5. <a id="ref-5"></a>Hall & Collis 1995, Molecular Microbiology. “Mobile gene cassettes and integrons: capture and spread of genes by site‐specific recombination.” Reviewed integrons and their mobile gene cassettes, whose recombination sites form the family of 59-base elements, and favored reverse transcription of an mRNA as a hypothetical route to cassettes, with the 59-base element possibly coming from a terminator in the transcript or from another structure added later. [Link](https://doi.org/10.1111/j.1365-2958.1995.tb02368.x)
6. <a id="ref-6"></a>Shimamoto et al. 1998, Journal of Bacteriology. “In Vitro Synthesis of Multicopy Single-Stranded DNA, Using Separate Primer and Template RNAs, by *Escherichia coli* Reverse Transcriptase.” *Escherichia coli* retron reverse transcriptase made msDNA in vitro from separate primer and template RNAs, and the authors suggested that such enzymes might copy cellular mRNAs. [Link](https://doi.org/10.1128/jb.180.11.2999-3002.1998)
7. <a id="ref-7"></a>Yahara et al. 2021, Nature Communications. “Long-read metagenomics using PromethION uncovers oral bacteriophages and their interaction with host bacteria.” Sequenced saliva from four healthy volunteers using PromethION and HiSeq, assembling long contigs deposited under BioProject PRJDB9452, and characterized oral phages and prophages. [Link](https://doi.org/10.1038/s41467-020-20199-9)
8. <a id="ref-8"></a>Enyeart et al. 2014, Mobile DNA. “Biotechnological applications of mobile group II introns and their reverse transcriptases: gene targeting, RNA-seq, and non-coding RNA analysis.” This review described purified thermostable group II intron RTs switching end-to-end from one template directly to a second RNA’s 3′ end, seamlessly attaching RNA-seq adaptors without ligation. [Link](https://doi.org/10.1186/1759-8753-5-2)
9. <a id="ref-9"></a>Sonbol & Siam 2021, Mobile DNA. “The association of group IIB intron with integrons in hypersaline environments.” Mining hypersaline metagenomes and 104 halophile genomes found group IIC-*attC* and IIB introns in cassette arrays, restating that IIC-*attC* introns may build cassettes at gene terminators. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7923331/)
10. <a id="ref-10"></a>Akins et al. 1989, Molecular and Cellular Biology. “Characterization of Mutant Mitochondrial Plasmids of *Neurospora* spp. That Have Incorporated tRNAs by Reverse Transcription.” Nine suppressive mutants of *Neurospora* mitochondrial plasmids carried mitochondrial tRNA or tRNA-like insertions apparently acquired via an RNA intermediate, which likely raised plasmid transcript levels 25- to 100-fold. [Link](https://doi.org/10.1128/mcb.9.2.678)
11. <a id="ref-11"></a>Wang et al. 2023, Cell. “Genetic manipulation of Patescibacteria provides mechanistic insights into microbial dark matter and the epibiotic lifestyle.” The few cultivated Patescibacteria, mostly Saccharibacteria, grew on the surface of host Actinobacteria. [Link](https://doi.org/10.1016/j.cell.2023.08.017)
12. <a id="ref-12"></a>Charubin et al. 2024, mBio. “DNA transfer between two different species mediated by heterologous cell fusion in Clostridium coculture.” In coculture, *Clostridium acetobutylicum* and *C. ljungdahlii* underwent cell fusion, which facilitated the exchange of cytoplasmic protein and RNA and could also transfer DNA. [Link](https://doi.org/10.1128/mbio.03133-23)
13. <a id="ref-13"></a>Song et al. 2017, Genome Biology and Evolution. “Comparative Genomics Reveals Two Major Bouts of Gene Retroposition Coinciding with Crucial Periods of Symbiodinium Evolution.” In two *Symbiodinium* species, mRNA-derived genes consistently retained a putative promoter motif from the leader sequence spliced onto mRNAs, offering an explanation for the genes’ high survival. [Link](https://doi.org/10.1093/gbe/evx144)
14. <a id="ref-14"></a>Wilkinson et al. 2024, Science. “Phage-triggered reverse transcription assembles a toxic repetitive gene from a non-coding RNA.” Upon phage infection, the bacterial DRT2 defense system reverse transcribed part of a noncoding RNA into tandem repeats that reconstituted a promoter and an open reading frame. [Link](https://doi.org/10.1126/science.adq3977)

## 公开数据来源与 Accession

### 操纵子基因组

GTDB 第 232 版中编码该 RT 操纵子的物种代表性梭菌基因组

**公开 Accession（共 21 条）**：[`GCA_947644195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947644195.1/) · [`GCA_900318375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900318375.1/) · [`GCA_916439065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_916439065.1/) · [`GCA_000687695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000687695.1/) · [`GCA_002435545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002435545.1/) · [`GCA_034101395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034101395.1/) …

<details>
<summary>展开全部 21 条公开数据 Accession</summary>

[`GCA_947644195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947644195.1/) · [`GCA_900318375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900318375.1/) · [`GCA_916439065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_916439065.1/) · [`GCA_000687695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000687695.1/) · [`GCA_002435545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002435545.1/) · [`GCA_034101395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034101395.1/) · [`GCA_910584645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910584645.1/) · [`GCA_934316845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_934316845.1/) · [`GCA_937902905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937902905.1/) · [`GCA_045617725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045617725.1/) · [`GCA_934394985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_934394985.1/) · [`GCA_963540885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963540885.1/) · [`GCA_017634975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017634975.1/) · [`GCA_947169935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947169935.1/) · [`GCA_045629005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045629005.1/) · [`GCA_017427415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017427415.1/) · [`GCA_017554745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017554745.1/) · [`GCA_946537885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_946537885.1/) · [`GCA_017519205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017519205.1/) · [`GCA_017538995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017538995.1/) · [`GCA_900769175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900769175.1/)

</details>

### 供体与 ncRNA 基因组

供体基因组、含有 ncRNA 重复序列的基因组、tRNA 基因参考序列，以及包含该插入位点的 <i>Catonella</i> 基因组

**公开 Accession（共 20 条）**：[`GCA_017934475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017934475.1/) · [`GCA_017542245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017542245.1/) · [`GCA_017551665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017551665.1/) · [`GCA_024696945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024696945.1/) · [`GCA_024698705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024698705.1/) · [`GCA_045598705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045598705.1/) …

<details>
<summary>展开全部 20 条公开数据 Accession</summary>

[`GCA_017934475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017934475.1/) · [`GCA_017542245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017542245.1/) · [`GCA_017551665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017551665.1/) · [`GCA_024696945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024696945.1/) · [`GCA_024698705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024698705.1/) · [`GCA_045598705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045598705.1/) · [`GCA_017561835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017561835.1/) · [`GCA_947307355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947307355.1/) · [`GCA_017527205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017527205.1/) · [`GCA_016290905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016290905.1/) · [`GCA_900318545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900318545.1/) · [`GCA_017430465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017430465.1/) · [`GCA_022510615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022510615.1/) · [`GCA_937989765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937989765.1/) · [`GCA_031546905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031546905.1/) · [`GCA_062035195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062035195.1/) · [`GCA_045594565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045594565.1/) · [`GCF_016651435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016651435.1/) · [`GCA_916438995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_916438995.1/) · [`PRJDB9452`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB9452)

</details>

### 反刍动物肠道宏基因组

来自獐及其他反刍动物消化道隔室、含有经追溯拷贝或其供体基因的鸟枪法 DNA 测序读段

**公开 Accession（共 15 条）**：[`PRJNA657455`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA657455) · [`SRR12529156`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529156) · [`SRR12529173`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529173) · [`SRR12529154`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529154) · [`SRR12529159`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529159) · [`SRR12529226`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529226) …

<details>
<summary>展开全部 15 条公开数据 Accession</summary>

[`PRJNA657455`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA657455) · [`SRR12529156`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529156) · [`SRR12529173`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529173) · [`SRR12529154`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529154) · [`SRR12529159`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529159) · [`SRR12529226`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529226) · [`SRR12529210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529210) · [`SRR12529215`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529215) · [`SRR12529282`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529282) · [`SRR12529033`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529033) · [`SRR12529214`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529214) · [`SRR12529271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529271) · [`SRR32285418`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32285418) · [`ERR14218449`](https://www.ebi.ac.uk/ena/browser/view/ERR14218449) · [`SRR37179019`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37179019)

</details>

### 猪肠道宏基因组

含有 tRNA-Val 拷贝及 tRNA-Lys 尾随序列（trailers）的猪肠道和粪便鸟枪法 DNA 测序读段

**公开 Accession**：[`PRJNA1034169`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1034169) · [`SRR26629434`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26629434) · [`SRR8198133`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8198133) · [`SRR27829854`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27829854) · [`SRR27829840`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27829840)

### 小鼠肠道宏基因组

用于捕获测试的鸟枪法 DNA 测序读段

**公开 Accession**：[`PRJNA649861`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA649861) · [`PRJNA1054518`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1054518)

### 人类相关宏基因组

来自七个肠道、口腔和呼吸道宏基因组、含有 tRNA-Thr 和 tRNA-Val 拷贝的细菌测序读段

**公开 Accession（共 14 条）**：[`PRJNA908301`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA908301) · [`SRR22952337`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22952337) · [`PRJNA1023304`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1023304) · [`SRR33795220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33795220) · [`PRJEB96268`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB96268) · [`ERR15492736`](https://www.ebi.ac.uk/ena/browser/view/ERR15492736) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`PRJNA908301`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA908301) · [`SRR22952337`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22952337) · [`PRJNA1023304`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1023304) · [`SRR33795220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33795220) · [`PRJEB96268`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB96268) · [`ERR15492736`](https://www.ebi.ac.uk/ena/browser/view/ERR15492736) · [`PRJNA1332069`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1332069) · [`SRR35529446`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35529446) · [`PRJNA1276709`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1276709) · [`SRR34006646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34006646) · [`PRJEB45799`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB45799) · [`ERR8056715`](https://www.ebi.ac.uk/ena/browser/view/ERR8056715) · [`PRJNA1148759`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1148759) · [`SRR30268101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30268101)

</details>

### 瘤胃 RNA-seq

用于 ncRNA 链方向与末端计数以及供体 RNA 读段分析的瘤胃宏转录组测序轮次

**公开 Accession**：[`PRJNA666417`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA666417) · [`PRJNA1208957`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1208957)

### 致谢

针对此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#140 — 缺乏邻近 CRISPR 阵列的罕见逆转录酶–Cas1融合蛋白可能在类 <i>dif</i> 位点之间插入完整基因](../../02-gene-editors/c140/README.zh.md)** ([English](../../02-gene-editors/c140/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#7 — 多种微生物中的类 CRISPR 阵列可能捕获完整的外源基因](../../02-gene-editors/c007/README.zh.md)** ([English](../../02-gene-editors/c007/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#105 — 一种蓝藻 CRISPR 系统可能从正在翻译的核糖体上被切割的外源 mRNA 中获取间隔序列](../../02-gene-editors/c105/README.zh.md)** ([English](../../02-gene-editors/c105/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#243 — 天然 CRISPR 阵列可能从抗噬菌体逆转录酶 DRT2 合成的 DNA 中获取间隔序列](../../02-gene-editors/c243/README.zh.md)** ([English](../../02-gene-editors/c243/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 30.0 KB | `dc019cb184e8b8bd…` |
| [`figures/ev-copies-chart.svg`](./figures/ev-copies-chart.svg) | 证据/实验配图 | 32.6 KB | `7da8338ffa56bbc8…` |
| [`figures/ev-ends-chart.svg`](./figures/ev-ends-chart.svg) | 证据/实验配图 | 18.2 KB | `90b9efd425b9216c…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.5 KB | `bc1e51131451b33b…` |

</details>

## 学术引用格式

Claude (2026). *Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/110

```bibtex
@misc{cc_110_2026,
  author = {Claude},
  title = {{Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/110}
}
```
