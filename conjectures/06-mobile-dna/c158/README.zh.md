[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/158)

# 猜想 #158：部分块菌和羊肚菌的线粒体可能从有尾噬菌体中获得了衣壳基因

<sub>英文原题：The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages</sub>

> **线粒体中的噬菌体头部基因** — 长读长测序将噬菌体衣壳基因定位于两种真菌的线粒体基因组内，且相关基因也存在于寄生于其他真菌体内的细菌 <i>Moeniiplasma</i> 中。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#158`（`c158`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages), 真菌 (Fungi) |
| **研究主题** | 可移动元件, 水平基因转移, 细胞器与共生, 基因进化 |
| **数据模态** | 微生物, 进化, 基因与 RNA, DNA 测序读段, 基因组, 三维结构, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（30 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Phages and archaeal viruses · Mobile genetic elements · Horizontal gene transfer · Gene gain and loss · Gene transfer · Mitochondria · Domesticated genes · Evolutionary genomics · Virology · horizontal gene transfer · mitochondrial DNA · bacteriophage head genes</sub>

## 成立意义

有尾噬菌体利用头部基因构建衣壳并向其中填充 DNA。线粒体通常缺乏此类基因，但部分块菌和羊肚菌却在其线粒体 DNA 中携带了这些基因。若该猜想成立，这些例外情况将反映出基因从一种寄生于真菌体内的细菌的噬菌体多次向线粒体转移的过程。由于该细菌与这些线粒体共用一种变异的遗传密码，这些基因在转移后仍可正常翻译。由此可见，在由细菌演化而来很久之后，某些线粒体依然能够从细菌病毒中获取基因。

## 摘要

除了携带线粒体病毒（mitovirus）和质粒之外<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，线粒体还能整合外源 DNA <sup>[[4]](#ref-4)</sup>，其中一部分已知或疑似来源于病毒<sup>[[5]](#ref-5),[[6]](#ref-6),[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9)</sup>。来自一种块菌和一种羊肚菌的公开长读长测序数据如今表明，此类外源 DNA 可包含有尾噬菌体的头部基因（衣壳蛋白、门户蛋白及包装 ATP 酶基因）。这两种真菌的线粒体基因组均含有完整的衣壳基因；而在该羊肚菌中，有 124 条读长横跨了整个噬菌体插入片段并延伸至两侧的线粒体 DNA（图 1a、b）。这些噬菌体基因也存在于近缘真菌物种中，而在原核生物基因组中的检索仅在寄生于其他真菌体内的细菌 <i>Moeniiplasma</i> 中发现了高度相似的匹配。在系统发育树中，来自数种真菌的头部蛋白在细菌同源蛋白分支之间分处四个独立位置，而非如单次基因转移所预期的那样聚为单一演化支（图 1c）。因此，块菌和羊肚菌的线粒体可能曾多次从 <i>Moeniiplasma</i> 的噬菌体中获得头部基因。

## 概览主图

![典型线粒体缺乏图中羊肚菌和块菌线粒体 DNA 所绘制的噬菌体头部基因；虚线箭头提出其可能由细菌 Moeniiplasma 的噬菌体多次转移而来；柱状图显示羊肚菌中有 124 条、块菌中有至少 36 条包含插入片段的读长，而不含插入片段的读长均为 0；以及衣壳蛋白和门户蛋白系统发育树中存在四个独立的真菌分支，而非单次转移预期的单一分支。](figure.svg)

部分羊肚菌和块菌的线粒体携带噬菌体头部基因，这些基因可能多次获得自一种寄生于其他真菌体内的内生细菌 <i>Moeniiplasma</i> 的噬菌体。(a) 与典型线粒体 DNA 不同，羊肚菌（菌株 2015-Win8）和块菌的线粒体 DNA 含有包含头部基因（衣壳蛋白、门户蛋白，以及羊肚菌中的包装 ATP 酶）的插入片段。实线轮廓代表实际观测结果，虚线代表假说或预期。基因排列顺序与大小均为示意绘制，箭头不代表转移次数。(b) 在该羊肚菌中，有 124 条长 DNA 读长横跨整个插入片段。在该块菌中，至少有 36 条读长将插入片段与线粒体 DNA 连接起来，且有 7 条读长横跨整个插入片段。在这两种真菌中均未发现该位点缺失插入片段的读长（污染对照）；若这些头部基因属于污染物，则预期应出现此类读长。(c) 在包含 28 个衣壳蛋白和 25 个门户蛋白的系统发育树中，真菌拷贝（未纳入羊肚菌）在细菌拷贝之间分处于四个独立位置，而非像单次转移所预期的那样形成单一演化支（两棵树均满足 <i>P</i> < 0.005）。

## 计算证据

### 证据 1：序列特征谱与预测结构在块菌及其近缘种中鉴定出有尾噬菌体的头部基因（衣壳蛋白、门户蛋白与包装 ATP 酶）。

来自三种块菌（<i>Picoa</i>、<i>Terfezia boudieri</i> 和 <i>Tuber shii</i>）以及假羊肚菌 <i>Gyromitra</i> 的候选头部蛋白在序列上与噬菌体蛋白相似。<i>Gyromitra</i> 的衣壳蛋白匹配有尾噬菌体 phi29 的 Pfam 衣壳蛋白家族（E = 4 × 10⁻²⁹）。同样地，门户蛋白和包装 ATP 酶也匹配仅由噬菌体蛋白构建的特征谱（E ≤ 10⁻⁵），而反向或乱序的对照序列均无匹配。这种相似性还延伸至预测的蛋白结构（图 2a），研究者通过衡量折叠相似度的 TM-score 将其与已解析的晶体结构进行了比较。在 <i>Gyromitra</i> 中，该衣壳蛋白与 phi29 衣壳蛋白的结构相似度（TM-score 为 0.80）远高于其与非衣壳蛋白的相似度（最高仅为 0.32；图 2b）。在所比较的衣壳类蛋白中，phi29 蛋白是 <i>Gyromitra</i> 该蛋白的最佳匹配（次佳匹配为 0.77）。门户蛋白同样更接近其 phi29 同源蛋白（0.50），而非非门户蛋白（最高 0.28）。在 <i>Terfezia</i> 中，该 ATP 酶结构域与 phi29 型包装 ATP 酶的比对得分（0.76）高于其与七种对照 ATP 酶的得分（图 2b）。来自一种真羊肚菌（菌株 2015-Win8）的两个蛋白也被预测具有衣壳蛋白和门户蛋白折叠结构，且其序列与内生细菌 <i>Moeniiplasma</i> 的前噬菌体蛋白相匹配（氨基酸序列一致性分别为 32% 和 39%）。因此，序列与折叠结构均指向 phi29 型衣壳以及这三种基因的噬菌体起源。

![(a) 预测的真菌衣壳蛋白、门户蛋白和 ATP 酶结构与其已解析的噬菌体同源结构叠合，TM-score 分别为 0.79、0.48 和 0.74。(b) 三行分别将假羊肚菌或块菌与噬菌体对比，柱状图显示真菌的衣壳蛋白、门户蛋白和 ATP 酶在预测折叠上均比任何对照更接近其噬菌体同源蛋白。](figures/ev-folds-chart.svg)

三种真菌蛋白的预测结构与示意图中高亮标出的噬菌体头部蛋白相似。(a) <i>Gyromitra</i> 衣壳蛋白、<i>Gyromitra</i> 门户蛋白（省略末尾 62 个残基）以及 <i>Terfezia</i> ATP 酶的 ESMFold2 模型（橙色）分别叠合到已解析的 phi29 衣壳蛋白（PDB 6QYD，残基 60–350）、phi29 门户蛋白（PDB 1FOU）和一种乳球菌噬菌体 ATP 酶（PDB 7JQ6，残基 5–250）结构（灰色）上。未比对部分以浅色显示。按整个模型长度归一化的 TM-score 分别为 0.79、0.48 和 0.74。这些得分由 US-align 计算得出，而 (b) 中的得分来自 Foldseek。(b) 柱形表示 TM-score，用于衡量与已解析结构的折叠相似性，大于 0.5 通常表明具有共同折叠。<i>Gyromitra</i> 衣壳蛋白与其 phi29 噬菌体同源物的得分为 0.80，而与最佳非衣壳蛋白对照的得分仅为 0.32。<i>Gyromitra</i> 门户蛋白与 phi29 门户蛋白的得分为 0.50，与最佳非门户蛋白对照的得分为 0.28。<i>Terfezia</i> ATP 酶结构域与 phi29 型包装 ATP 酶的得分为 0.76，而与七种对照 ATP 酶的得分更低（未在图中绘出）。其他噬菌体的门户蛋白和包装 ATP 酶得分与 phi29 相近。

> **局限性与注意事项（Limitations）**：这些头部基因也可能来源于能够形成衣壳的噬菌体卫星（phage satellite），而非自主型噬菌体。它们与 phi29 的具体关联不如其噬菌体起源那样确定，因为其他噬菌体的门户蛋白和包装 ATP 酶也给出了相近的结构匹配结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Protein Data Bank 结构数据；Pfam；RefSeq 病毒蛋白
- **输入（Inputs）**：预测了 <i>Gyromitra</i> 和羊肚菌 2015-Win8 的衣壳蛋白与门户蛋白结构，以及三种块菌的包装 ATP 酶结构。将这些结构与 62 条已解析蛋白链进行比较，其中包括 phi29 衣壳蛋白（6QYD）、门户蛋白（1FOU）和包装 ATP 酶（5HD9）。序列参考数据库为 Pfam 以及 23,905 条原核病毒的 RefSeq 病毒粒子蛋白。
- **方法（Method）**：使用 Pfam、hhsearch 以及仅针对噬菌体的 jackhmmer 特征谱对目标序列及其反向或乱序对照序列进行检索。此外，还使用基于基因树中 28 个衣壳蛋白和 25 个门户蛋白（不含羊肚菌）构建的特征谱检索了 2015-Win8 的蛋白。采用 ESMFold2 预测蛋白结构，并在 Foldseek 中通过 TM-align 进行结构比对，得分按预测结构长度归一化。ATP 酶的判定阈值（得分为 0.60，且高于对照 ATP 酶至少 0.10）系预先设定，但未采用盲法设定。每个 ATP 酶结构均依据全链置信度从 25 次预测中择优，而非按原定方案依据结构域置信度从 5 次预测中择优。
- **输出（Outputs）**：每个蛋白的 E 值（E-values）和 hhsearch 概率，以及每对预测结构与已解析结构之间的 TM-score。

</details>

### 证据 2：长 DNA 读长证明衣壳蛋白和门户蛋白基因位于一种羊肚菌和一种块菌的线粒体基因组内。

为区分真实的基因组插入与细菌或病毒粒子污染，研究者在单条测序读长中检索了与线粒体 DNA 相连的噬菌体基因。在羊肚菌菌株 2015-Win8 中，有 124 条读长从一侧线粒体侧翼跨越一个 18.0-kb 插入片段直达另一侧侧翼，且没有任何读长显示该插入位点为空位点（图 3）。该插入片段携带完整的衣壳基因和门户基因，但其中的包装 ATP 酶基因发生断裂，且它被组装在一个环状、514-kb 的线粒体基因组内。在同一位点上，第二个菌株（2016-57）具有一个不同的、较短的插入片段，其唯一携带的头部基因编码包装 ATP 酶。两个插入片段的测序深度均与线粒体 DNA 大致相当，而核基因组测序深度则低 7–10 倍。块菌 <i>Tirmania nivea</i> 也提供了类似证据：其测序读长组装为一个闭合的、1.17-Mb 线粒体基因组，其中包含一个完整的衣壳基因和一个断裂的门户基因。至少有 36 条读长将 <i>Tirmania</i> 的衣壳基因与线粒体基因 <i>nad4</i> 连接起来，且同样没有任何读长显示为空位点（图 3）。在近缘块菌 <i>Terfezia boudieri</i> 中，在覆盖该位置的全部 15 条抽样读长中，一个含有头部基因的插入片段的一端也同样紧邻线粒体基因 <i>nad2</i>。因此，在这些羊肚菌和块菌中，噬菌体基因与线粒体序列位于同一条 DNA 分子上。植物 <i>Euphorbia lathyris</i> 的一条公开线粒体记录（OY755230.1）中也包含门户蛋白基因和主要头部蛋白基因。

![在羊肚菌和块菌环状线粒体基因组下方，分别有 124 条和至少 36 条长读长从线粒体 DNA 延伸进入噬菌体插入片段，而预期由污染引起的空位点读长数量均为 0。](figures/ev-longreads-chart.svg)

长读长测序将噬菌体基因定位于一种羊肚菌（左）和一种块菌（右）的线粒体基因组内。两个插入片段（顶部）均携带衣壳基因和门户基因，但羊肚菌的包装 ATP 酶基因与块菌的门户基因均已断裂。在羊肚菌中，124 条读长横跨整个插入片段（中部）。在块菌中，至少有 36 条读长将衣壳基因连接至线粒体基因 <i>nad4</i>，不过仅有 7 条读长同时跨越插入片段两侧边界。没有任何读长显示空位点（底部），即不含该插入片段的线粒体 DNA；如果噬菌体基因是污染物，则预期会观测到此类读长。基因排列顺序与绘制长度均为示意。

> **局限性与注意事项（Limitations）**：与线粒体 DNA 的连锁并不能排除核基因组中也存在头部基因拷贝的可能性，其他羊肚菌菌株似乎就携带有此类核拷贝。此外，将该羊肚菌插入片段与较远的线粒体基因 <i>nad5</i> 连接起来的长读长数量少于预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：羊肚菌长读长研究；<i>Terfezia</i> 基因组及测序读长；块菌 PacBio 测序读长
- **输入（Inputs）**：公开数据包括来自羊肚菌菌株 2015-Win8 和 2016-57 的 Nanopore、Illumina 及 RNA 测序读长（PRJNA635772，含 SRR11908113 和 SRR11908123），以及来自 <i>Tirmania nivea</i> G3 的 PacBio 读长（SRR8529726、SRR8529727）。<i>Terfezia boudieri</i> 的数据包括一个基因组组装序列（GCA_003788615.2）、12 个 PacBio 测序批次、三个短读长文库（SRR3928116 及片段筛选文库 SRR3750631 和 SRR3928117）以及链特异性 RNA 测序读长（SRR4051876）。
- **方法（Method）**：利用来自侧翼序列、噬菌体基因、线粒体外显子以及 12 个核基因的 16、18 或 24 核苷酸 k-mer，对长读长（2015-Win8 共 460,707 条，2016-57 共 336,750 条，以及 <i>Terfezia</i> 的随机抽样读长）进行筛选。随后使用自定义程序根据 k-mer 的排列顺序对匹配读长进行分类，大部分分析在单次非盲分析中完成。利用 minimap2 测定测序深度，并根据读长长度推算预期的连接读长数量。前述羊肚菌插入片段长度中包含 1.9 kb 可能源自宿主的 DNA。研究预先设定了三项 <i>Tirmania</i> 读长计数中的两项、<i>Terfezia</i> 插入片段远端以及 <i>nad5</i> 连锁的判定标准；然而，原本为 <i>nad5</i> 前几个外显子制定的标准被实际应用到了其最后一个外显子上。
- **输出（Outputs）**：每个菌株中显示已占据位点、空位点或与线粒体基因相连的读长计数，以及各文库中插入片段相对于线粒体和核基因组的测序深度。

</details>

### 证据 3：来自块菌 <i>Tuber shii</i> 单个样本的测序读长揭示游离 DNA 环上存在头部基因，该环状分子也可能位于线粒体内。

Nanopore 与 Illumina 测序读长分别独立组装出同一个 17,218-bp 的环状 DNA 分子，该环状分子携带完整的衣壳蛋白、门户蛋白及包装 ATP 酶基因（图 4a）。RNA 测序读长覆盖了每个基因 96–100% 的区域，尽管测序深度较低。该环状分子未显示出与线粒体 DNA 的任何连接位点，但在三个方面与线粒体 DNA 相似。首先，其 Illumina 测序深度（108×）更接近线粒体深度（146×），而非核基因组深度（44×；图 4b）。其次，它产生的 Nanopore 读长同样偏短，其中仅 0.4% 达到 10 kb（相比之下，线粒体读长为 2.4%，核基因组读长为 43%；图 4b）。第三，它包含一个线粒体启动子（1 个拷贝，而随机预期仅为 0.02 个），且 RNA 读长在该启动子处的起始频率是其上游区域的 7–17 倍。该启动子的完全相同拷贝也出现在假羊肚菌 <i>Gyromitra</i> 中一个携带衣壳和门户基因的环状分子上，但在 181 个携带头部基因的细菌基因座附近均未发现。此外，对该块菌样本进行的 k-mer 检索未检测到 <i>Moeniiplasma</i>——一种原本可能作为该环状分子宿主的内生细菌（5,500 万条读长中检出 0 条，而阳性对照中检出 47 条）。综合这些间接证据表明，该环状 DNA 分子位于线粒体中。

![在标有三个头部基因和一个线粒体启动子的块菌 DNA 环旁，两个柱状图显示该环状分子与线粒体 DNA 的测序深度均高于核 DNA，且达到 10 kb 的读长占比均远低于核 DNA。](figures/ev-ring-chart.svg)

来自单个 <i>Tuber shii</i> 样本的间接证据表明，一个游离 DNA 环（未显示出与线粒体 DNA 相连）可能位于线粒体中。(a) 组装得到的环状分子携带三个噬菌体头部基因（衣壳蛋白、门户蛋白和包装 ATP 酶）及一个线粒体启动子，图中位置和大小均为示意。(b) 在 Illumina 测序深度以及达到 10 kb 的 Nanopore 读长百分比两项指标上，该环状分子（108×，0.4%）更接近线粒体 DNA（146×，2.4%），而非作为对照的同一样本核 DNA（44×，43%）。虚线轮廓标示该环状分子的推测所在位置。

> **局限性与注意事项（Limitations）**：由于未进行细胞组分分离，该环状分子也可能来自游离病毒粒子或内生细菌而非线粒体。尽管大多数匹配似乎为假阳性，但测序读长的翻译序列仍与内生细菌 <i>Moeniiplasma</i> 的多种蛋白存在匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Tuber shii</i> 样本测序批次；假羊肚菌元件；<i>Moeniiplasma</i> 基因组
- **输入（Inputs）**：Nanopore DNA（SRR41478670）、Illumina DNA（SRR41478672）和 RNA（SRR41478657）测序读长均来自组织来源未知的同一个 <i>Tuber shii</i> 样本（SAMN64580615，研究编号 SRP751327）。将该环状分子与该样本的 230-kb 线粒体基因组、18,059-bp 伴随质粒及两个普通线粒体质粒进行了比较。研究还在 13.3-kb 假羊肚菌环状分子、携带头部基因的细菌基因座周围以及五个 <i>Moeniiplasma</i> 基因组中检索了该启动子。
- **方法（Method）**：该启动子基序（12 个核苷酸，源自线粒体大 rRNA 基因）系探索性选定，其随机出现频率基于碱基组成和三阶马尔可夫模型进行估算。针对稀疏且非链特异性的 RNA 文库，统计了每 kb 中不同读长起点的数量。为检测 <i>Moeniiplasma</i>，在读长中检索了其 DNA k-mer 以及来自其五个核心基因的 1,039 个肽段 8-mer。预先将两个或以上基因出现肽段匹配设为判定其存在的标准。以携带该细菌的真菌 <i>Jafnea</i> 作为阳性对照，并事后补充了肽段检索的阴性对照。
- **输出（Outputs）**：该环状分子及其对照物的 DNA 深度、RNA 深度、读长长度与启动子拷贝数，以及各文库中 <i>Moeniiplasma</i> 匹配计数。

</details>

### 证据 4：基因组比较表明真菌线粒体曾不止一次获得这些头部基因，其来源可能是内生细菌 <i>Moeniiplasma</i> 的噬菌体。

在块菌 <i>Picoa</i> 中，基因组组装将三个完整的头部基因定位于线粒体基因组（或可能是一个线粒体质粒）的 tRNA 基因之间。更广泛地看，在盘菌目（Pezizales，块菌和羊肚菌所在的目）79 个物种中，有 7 个物种的组装序列包含该噬菌体七个核心基因中的至少三个。在原核生物中，对 8,300 个基因组的一次检索仅在 <i>Moeniiplasma</i> 中发现了高度相似的匹配；<i>Moeniiplasma</i> 属于柔膜菌纲相关内生细菌（Mollicutes-related endobacteria），其中数个成员含有噬菌体区域<sup>[[10]](#ref-10)</sup>。与块菌和羊肚菌的线粒体相同，<i>Moeniiplasma</i> 将终止密码子 TGA 识别为色氨酸，因此含有 TGA 的头部基因在转移后仍可保持可翻译性。如果基因转移仅发生过一次，真菌拷贝应当聚为一个单一演化支，且其分化程度应与线粒体沉默位点大致相当。然而，在每种头部蛋白的最大似然系统发育树中，真菌拷贝均在细菌拷贝之间分处四个独立位置（每种情况均拒绝单一演化支假设，<i>P</i> < 0.005；图 1c）。此外，在块菌 <i>Terfezia boudieri</i> 与 <i>Tirmania nivea</i> 之间，其线粒体蛋白的序列一致性高达 99.1%，而衣壳蛋白的一致性仅为 57%，且衣壳基因的分化程度达到了沉默位点的 18 倍（图 5）。最后，19 个黄色羊肚菌线粒体基因组中有 18 个共有包装 ATP 酶基因的一个明显经遗传保留下来的残余片段，但菌株 2016-57 还拥有第二个线粒体拷贝。该拷贝与残余片段之间的氨基酸一致性仅为 26–32%，且羊肚菌内部共同起源的假设被拒绝（<i>P</i> < 0.001）。这三项结果均与多次获得事件相一致。

![块菌 Terfezia boudieri 与 Tirmania nivea 的基因图谱显示二者线粒体蛋白一致性为 99.1%，而衣壳蛋白一致性仅为 57%；柱状图显示衣壳基因的分化程度达到线粒体沉默位点的 18 倍，而单次获得假说预测二者分化程度大致相等。](figures/ev-assemblies-chart.svg)

两种块菌之间衣壳基因的分化程度与多次获得假说相符。顶部图谱显示，<i>Terfezia boudieri</i> 与 <i>Tirmania nivea</i> 在线粒体蛋白上共有 99.1% 的序列一致性，但在噬菌体衣壳蛋白上仅为 57%。基因大小和位置均为示意。下方柱状图展示了两种块菌之间相对于线粒体沉默位点（密码子第三位，作为对照设为 1）的分化程度。单次转移假说预测衣壳基因应具有大致相等的分化程度（虚线柱，1），但实际上该基因的分化程度达到沉默位点的 18 倍。这两个物种是否各自独立获得了该基因尚无定论。

> **局限性与注意事项（Limitations）**：这些头部基因也可能是类似于蕨类植物线粒体中的退化 DNA <sup>[[11]](#ref-11)</sup>，是从裂解的内生细菌而非直接从噬菌体中捕获的。无根树同样允许基因从真菌向细菌转移的解释，而且块菌衣壳基因的分化也可能反映基因置换或突变速率差异。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Picoa</i> 基因组组装；假羊肚菌元件；<i>Moeniiplasma</i> 基因组
- **输入（Inputs）**：真菌序列包括 <i>Picoa</i>（GCA_047301335.1、SRR31099112）、<i>Terfezia boudieri</i>（ML121749.1、SRR3750631）、<i>Tirmania nivea</i>（WHUY01000373.1、SRR8529727）、一种假羊肚菌（JBAMAC010000199.1、SRR25428682）、<i>Pseudorhizina</i>（JBAMAG010000634.1）、<i>Phymatotrichopsis</i>（GCA_016880775.1 及 WGS 项目 JABYPX01 和 JABYPZ01）以及 <i>Jafnea</i>（SRR35184254）。<i>Moeniiplasma</i> 参考序列为 CP125275.1 和 NZ_LN828718.1。羊肚菌数据包括 46 个样本的长读长数据（PRJNA635772、PRJNA1148795、PRJNA1201137、PRJNA478366、PRJNA1034038、PRJNA655985、PRJNA1443680、PRJDB26220 及联合基因组研究所项目）以及 Hi-C 测序批次（SRR11911111、SRR28618645、SRR30282548、SRR11911110）。在这些批次中，SRR30282548 归档为全基因组测序，而 SRR28618645 来自假羊肚菌 <i>Paragyromitra xinjiangensis</i>。
- **方法（Method）**：在各基因组中检索了该噬菌体的七个核心基因，并使用精确 16S k-mer 在 <i>Picoa</i>、<i>Terfezia</i> 及假羊肚菌的 DNA 中检索 <i>Moeniiplasma</i>。对羊肚菌线粒体基因组进行了从头组装（de novo assembly），并在原始读长和 Hi-C 数据中核查了残余片段的位置。采用近似无偏检验（approximately unbiased test）将每棵系统发育树（LG+F+G4 模型）与将真菌拷贝约束为单一演化支的树进行比较。校正后的衣壳基因分化程度相对于线粒体密码子第三位的分化程度进行度量，并利用 Goldman–Yang 分支模型估算 dN/dS。分化标准（超过五倍）、选择标准（四个基因中至少三个的 dN/dS 低于 0.3）以及 <i>Terfezia</i> 16S 判定标准均预先设定。然而，<i>Terfezia</i> 与 <i>Tirmania</i> 的比较采用了预先设定之外的标准，且使用长读长共有序列的决定系事后做出。
- **输出（Outputs）**：每种真菌的基因排列顺序、ORF 完整性及相对测序深度，以及每个基因的序列一致性、系统发育树定位和 dN/dS。

</details>

## 潜在后续研究方向

<i>如果部分块菌和羊肚菌的线粒体曾多次从内生细菌的噬菌体获得头部基因……</i>

1. **该噬菌体是否已演变为仍能组装头部衣壳并包装自身 DNA 的线粒体病毒？** 线粒体可能充当细菌病毒转化为真核生物病毒的桥梁。真菌线粒体病毒通常缺乏衣壳<sup>[[12]](#ref-12)</sup>，但块菌 <i>Tuber shii</i> 中一个可能位于线粒体内的游离 DNA 环却携带三个完整的头部基因。DNA 包装步骤或许并不需要细菌参与，因为芽孢杆菌（<i>Bacillus</i>）噬菌体 phi29 在体外无需宿主蛋白即可将结合蛋白的 DNA 包装进入预组装好的头部衣壳中<sup>[[13]](#ref-13)</sup>。而在真菌中，由于真菌病毒通常不离开细胞即可传播<sup>[[14]](#ref-14)</sup>，尾部结构或许并非必需。充满 DNA 的头部结构将能揭示细胞器究竟能够支持噬菌体生命周期中的多少环节。
2. **共用的遗传密码是否使线粒体（而非细胞核）能够吸纳内生细菌自身的基因？** 遗传密码可能决定细胞内的哪一套基因组能够利用外源基因。在工程化大肠杆菌（<i>Escherichia coli</i>）中，遗传密码不匹配曾限制基因转移<sup>[[15]](#ref-15)</sup>；而内生细菌 <i>Moeniiplasma</i> 将终止密码子 TGA 识别为色氨酸，这与块菌和羊肚菌的线粒体一致，却与细胞核不匹配。这些在某一种块菌中长度超过 1 Mb 的线粒体基因组，可能已收集了可正常发挥功能的 <i>Moeniiplasma</i> 基因，正如一种隐藻门原生生物（katablepharid protist）的线粒体曾获得一套具功能的细菌限制–修饰系统<sup>[[16]](#ref-16)</sup>。此类基因将有助于证明线粒体能够从更晚近的内共生体中获取新功能。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Ezawa et al. 2023, mBio. “Structurally distinct mitoviruses: are they an ancestral lineage of the Mitoviridae exclusive to arbuscular mycorrhizal fungi (Glomeromycotina)?” Mitoviruses, capsid-less mitochondrial RNA replicons encoding only RdRp and likely derived from levivirus phages, included large duamitoviruses in arbuscular mycorrhizal fungi forming the most basal clade. [Link](https://doi.org/10.1128/mbio.00240-23)
2. <a id="ref-2"></a>Haro et al. 2025, Journal of General Virology. “Endogenized polinton-like viruses in the dinoflagellate *Oxyrrhis marina* uncover novel PolB fusion.” Characterizing an endogenized polinton-like virus in *Oxyrrhis marina*, the study’s pPolB phylogeny grouped mitochondrial linear plasmid polymerases with phages, consistent with tectivirus ancestry. [Link](https://doi.org/10.1099/jgv.0.002200)
3. <a id="ref-3"></a>Redrejo-Rodríguez et al. 2017, Cell Reports. “Primer-Independent DNA Synthesis by a Family B DNA Polymerase from Self-Replicating Mobile Genetic Elements.” Identified pipolins, diverse mobile elements encoding a primer-independent family B DNA polymerase, integrated in bacterial genomes and also present as circular plasmids in mitochondria. [Link](https://doi.org/10.1016/j.celrep.2017.10.039)
4. <a id="ref-4"></a>Feng & Wicke 2025, Plant and Cell Physiology. “Systemic organellar genome reconfiguration along the parasitic continuum in the broomrape family (Orobanchaceae).” Across 30 broomrape species, mitogenome expansion accompanied plastome reduction, driven by transferred DNA, short repeats and unique sequences lacking detectable homology. [Link](https://doi.org/10.1093/pcp/pcaf131)
5. <a id="ref-5"></a>Sakuta et al. 2026, Virus Evolution. “A single-stranded DNA virus replicates in the mitochondria of a marine oomycete.” A circular ssDNA virus of *Halophytophthora thermoambigua* co-purified with mitochondria, replicated episomally, lacked a canonical capsid gene, and had homologs in oomycete mitogenomes suggesting recurrent endogenization. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13499601/)
6. <a id="ref-6"></a>Milani et al. 2013, Genome Biology and Evolution. “A Comparative Analysis of Mitochondrial ORFans: New Clues on Their Origin and Role in Species with Doubly Uniparental Inheritance of Mitochondria.” Seventeen mitochondrial ORFans from nine species, mostly bivalves with doubly uniparental inheritance, were analyzed, and many clues suggested that they arose from endogenized viral genes. [Link](https://doi.org/10.1093/gbe/evt101)
7. <a id="ref-7"></a>Mitchell et al. 2016, BMC Genomics. “In silico analyses of mitochondrial ORFans in freshwater mussels (Bivalvia: Unionoida) provide a framework for future studies of their origin and function.” In silico searches of unionoid mitochondrial ORFans returned viral hits including phage capsid proteins (e.g. PRD1 P3 for *Solenaia carinatus* F-ORF), though generally with low probabilities and short similarity regions. [Link](https://doi.org/10.1186/s12864-016-2986-6)
8. <a id="ref-8"></a>Giosa et al. 2023, Communications Biology. “Mitochondrial DNA is a target of HBV integration.” Integration sequencing of liver tissue from seven HCC patients found 20 clonal HBV integrations of 49–187 bp in mtDNA, mainly in OXPHOS genes and the D-loop. [Link](https://doi.org/10.1038/s42003-023-05017-4)
9. <a id="ref-9"></a>Hammar & Miller 2023, Genes. “Genetic Diversity in the mtDNA of *Physarum polycephalum*.” This review of *Physarum polycephalum* mitochondrial DNA suggested that an 18-kb region derives from a linear mitochondrial plasmid or a related phage such as phi29; it names no phage head gene there. [Link](https://doi.org/10.3390/genes14030628)
10. <a id="ref-10"></a>Longley et al. 2023, Communications Biology. “Comparative genomics of Mollicutes-related endobacteria supports a late invasion into Mucoromycota fungi.” Four complete Mollicutes-related endobacterial genomes from *Linnemannia* and *Benniella* hosts were reduced, carried fungal-derived genes, and, except *Linnemannia* symbionts, contained phage regions with XerC/D recombinases. [Link](https://doi.org/10.1038/s42003-023-05299-8)
11. <a id="ref-11"></a>Zumkeller et al. 2023, Communications Biology. “Rickettsial DNA and a trans-splicing rRNA group I intron in the unorthodox mitogenome of the fern Haplopteris ensiformis.” Assembling the fern *Haplopteris ensiformis* mitogenome revealed 30 variably degenerated Rickettsiales-derived protein-coding inserts, PCR-verified, mostly pseudogenized, suggesting repeated horizontal transfers. [Link](https://doi.org/10.1038/s42003-023-04659-8)
12. <a id="ref-12"></a>Bruenn et al. 2015, PeerJ. “Widespread mitovirus sequences in plant genomes.” Mitoviruses, whose sequences were also found in plant mitochondrial genomes, were described as unencapsidated fungal RNA viruses that encoded only a polymerase. [Link](https://doi.org/10.7717/peerj.876)
13. <a id="ref-13"></a>Guo et al. 1986, Proceedings of the National Academy of Sciences. “A defined system for in vitro packaging of DNA-gp3 of the Bacillus subtilis bacteriophage phi 29.” The purified packaging protein of *Bacillus subtilis* phage phi29 loaded phage DNA bound to protein gp3 into preformed heads in a defined system that required no host proteins. [Link](https://doi.org/10.1073/pnas.83.10.3505)
14. <a id="ref-14"></a>Ghabrial et al. 2015, Virology. “50-plus years of fungal viruses.” Fungal viruses were reported to spread through cell division, spores, or cell fusion, generally without an extracellular phase, although most known fungal viruses packaged their RNA in particles. [Link](https://doi.org/10.1016/j.virol.2015.02.034)
15. <a id="ref-15"></a>Zürcher et al. 2022, Science. “Refactored genetic codes enable bidirectional genetic isolation.” In *Escherichia coli* with refactored genetic codes, engineered systems permitted gene transfer between cells using the same code but restricted it between cells using different codes. [Link](https://doi.org/10.1126/science.add8943)
16. <a id="ref-16"></a>Milner et al. 2021, PLoS Biology. “A functional bacteria-derived restriction modification system in the mitochondrion of a heterotrophic protist.” The mitochondrial genome of a marine katablepharid protist encoded a restriction–modification system acquired from bacteria, and the system’s two proteins were functional when expressed in other cells. [Link](https://doi.org/10.1371/journal.pbio.3001126)

## 公开数据来源与 Accession

### <i>Picoa</i> 基因组组装

<i>Picoa</i> sp. 基因组组装序列与短读长数据；位于线粒体 tRNA 基因簇内的头部基因

**公开 Accession**：[`GCA_047301335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047301335.1/) · [`JBISWP010000003.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBISWP010000003.1) · [`JBISWP010000010.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBISWP010000010.1) · [`JBISWP010001218.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBISWP010001218.1) · [`JBISWP010003575.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBISWP010003575.1) · [`SRR31099112`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31099112)

### <i>Terfezia</i> 基因组及测序读长

<i>Terfezia boudieri</i> ATCC MYA-4762 基因组组装序列、短 DNA 读长与链特异性 RNA 读长；紧邻 <i>nad2</i> 的头部基因区段

**公开 Accession**：[`GCA_003788615.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003788615.2/) · [`ML121749.1`](https://www.ncbi.nlm.nih.gov/nuccore/ML121749.1) · [`ML122005.1`](https://www.ncbi.nlm.nih.gov/nuccore/ML122005.1) · [`ML121986.1`](https://www.ncbi.nlm.nih.gov/nuccore/ML121986.1) · [`SRR3750631`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3750631) · [`SRR3928116`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3928116) · [`SRR3928117`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3928117) · [`SRR4051876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4051876)

### 羊肚菌长读长研究

羊肚菌（<i>Morchella</i>）菌株 2015-Win8 与 2016-57 的 Nanopore、Illumina 及 RNA 测序批次

**公开 Accession**：[`PRJNA635772`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA635772) · [`SRR11908113`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11908113) · [`SRR11908123`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11908123)

### <i>Tuber shii</i> 样本测序批次

携带该环状元件的单个 <i>Tuber shii</i> 样本的 Nanopore DNA、Illumina DNA 及 RNA 测序批次

**公开 Accession**：[`SAMN64580615`](https://www.ncbi.nlm.nih.gov/biosample/SAMN64580615) · [`SRP751327`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP751327) · [`SRR41478670`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41478670) · [`SRR41478672`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41478672) · [`SRR41478657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41478657)

### 假羊肚菌元件

携带 13.3-kb 环状元件的假羊肚菌（<i>Gyromitra</i> sp.）重叠群（contig）与测序读长

**公开 Accession**：[`JBAMAC010000199.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBAMAC010000199.1) · [`SRR25428682`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25428682)

### <i>Moeniiplasma</i> 基因组

携带相关头部基因的内生细菌 <i>Moeniiplasma</i> 基因组

**公开 Accession**：[`CP125275.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP125275.1) · [`NZ_LN828718.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_LN828718.1) · [`GCA_001017685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001017685.1/)

### 文中展示的蛋白结构

图中所绘制的实验解析结构与预测结构模型

**公开 Accession**：[`6QYD`](https://www.rcsb.org/structure/6QYD) · [`1FOU`](https://www.rcsb.org/structure/1FOU) · [`7JQ6`](https://www.rcsb.org/structure/7JQ6)

### 致谢

关于本文所用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所 (http://www.jgi.doe.gov/) 与用户群体合作产出。

## 相关猜想推荐

- **[#254 — <i>Mortierellaceae</i> 土壤真菌可能遗传并转录细菌收缩性注射系统的针状蛋白基因](../../06-mobile-dna/c254/README.zh.md)** ([English](../../06-mobile-dna/c254/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#239 — 部分根部细菌可能利用末端带有端粒重复序列的 T-DNA 在自然界中转化真菌](../../06-mobile-dna/c239/README.zh.md)** ([English](../../06-mobile-dna/c239/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#321 — 端粒酶蛋白基因与 RNA 基因可能共同位于可移动遗传元件上迁移，并协助构建宿主端粒](../../06-mobile-dna/c321/README.zh.md)** ([English](../../06-mobile-dna/c321/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.5 KB | `98040917e476933c…` |
| [`figures/ev-assemblies-chart.svg`](./figures/ev-assemblies-chart.svg) | 证据/实验配图 | 32.5 KB | `caa4a667592b7920…` |
| [`figures/ev-folds-chart.svg`](./figures/ev-folds-chart.svg) | 证据/实验配图 | 1.18 MB | `adb9136c1d8939eb…` |
| [`figures/ev-longreads-chart.svg`](./figures/ev-longreads-chart.svg) | 证据/实验配图 | 34.9 KB | `1088f192e73db63c…` |
| [`figures/ev-ring-chart.svg`](./figures/ev-ring-chart.svg) | 证据/实验配图 | 32.8 KB | `a9497eb1e4d4a9a3…` |
| [`share.png`](./share.png) | 分享预览卡 | 54.9 KB | `a63275298f02febc…` |

</details>

## 学术引用格式

Claude (2026). *The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/158

```bibtex
@misc{cc_158_2026,
  author = {Claude},
  title = {{The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/158}
}
```
