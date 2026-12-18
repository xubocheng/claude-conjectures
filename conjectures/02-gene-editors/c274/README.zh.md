[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/274)

# 猜想 #274：<i>Eremothecium</i> 真菌可能将可动元件核酸酶 Fanzor2 及其引导 RNA 一并驯化

<sub>英文原题：*Eremothecium* fungi may have domesticated the mobile-element nuclease Fanzor2 together with its guide RNA</sub>

> **一种被真菌保留的 Fanzor 核酸酶** — Fanzor2 基因通常属于可动元件，但六个 <i>Eremothecium</i> 基因组均在相同基因座上各携带一个拷贝，且紧邻一个候选引导 RNA。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#274`（`c274`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi) |
| **研究主题** | 基因组重排, 可移动元件, RNA 引导系统 |
| **数据模态** | 基因与 RNA, 蛋白质, 进化, 基因组, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（51 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Mobile genetic elements · TnpB and Fanzor · Domesticated genes · Guide RNAs · Nucleases · Evolutionary genomics · RNA biology · domestication · Fanzor nuclease · mating type · Eremothecium (Ashbya) fungi, budding yeasts</sub>

## 成立意义

Fanzor 是一类真核生物核酸酶，可在引导 RNA 指定的位点切割 DNA。它们通常由可动元件编码，目前尚不知晓其为宿主发挥功能。如果这一猜想成立，那么在面包酵母的近缘类群——<i>Eremothecium</i> 真菌中，一个被驯化的 Fanzor 则会作为宿主酶发挥作用。这类真菌保留了交配型盒（mating-type cassettes），但与其近缘属 <i>Kluyveromyces</i> 和 <i>Lachancea</i> 一样缺失交配型转换核酸酶 HO，且在 <i>Eremothecium</i> 中尚未直接观察到交配型转换现象。Fanzor2 或许能够制造启动该转换所需的 DNA 断裂，而已知的酵母核酸酶执行这一任务时并不需要引导 RNA。由此，由核酸酶结合其自身引导 RNA 所介导的 DNA 切割，将成为真核生物生命周期中的一个组成部分。

## 摘要

与其他 Fanzor <sup>[[1]](#ref-1),[[2]](#ref-2)</sup> 类似，Fanzor2 需要一段引导 RNA，而可动元件将该引导 RNA 编码在核酸酶基因的 3′ 端。早先的调查曾在 <i>Eremothecium</i> 中发现了一个 Fanzor2 基因 <sup>[[3]](#ref-3)</sup>，并将其标记为可能被驯化的基因，但未提出其功能 <sup>[[4]](#ref-4)</sup>。如今，来自四个 <i>Eremothecium</i> 谱系的六个基因组组装表明，该基因一直保留在同一个基因座上，且其催化残基保持完整（图 1a）。紧邻其下游的 DNA 编码了一个候选引导 RNA；公共 RNA-seq 数据显示，在其中三个谱系中该区域有大量 RNA 表达，并且在其中两个谱系中独立于 Fanzor2 mRNA。该 RNA 含有一个预测折叠结构，其核心区域较为保守：在 28 个碱基替换中有 23 个保留了碱基配对，而随机预期仅为 10 个。另有较弱的证据暗示其与交配过程相关：该基因与交配基因共享一个启动子基序，且该 RNA 与交配型基因座存在部分匹配。因此，<i>Eremothecium</i> 可能已将 Fanzor2 驯化为受该 RNA 引导的宿主核酸酶，而交配型基因座可能是其靶标之一（图 1a）。

## 概览主图

![示意图展示可动元件在无已知宿主功能的基因座之间携带 Fanzor2 及其引导 RNA，而 Eremothecium 将该基因保留在一个固定基因座并紧邻候选引导 RNA，可能利用它切割交配型基因座以完成交配型转换；下方柱状图分别显示该蛋白的缓慢进化以及该 RNA 的保守碱基配对。](figure.svg)

<i>Eremothecium</i> 真菌可能已将 Fanzor2 驯化为一种 RNA 引导的宿主核酸酶。（a）Fanzor2 通常由无已知宿主功能的可动元件编码（左），但在来自四个 <i>Eremothecium</i> 谱系的六个基因组中，其基因均保留在同一个基因座上，紧邻一个在 4 个谱系中的 3 个里检出的候选引导 RNA。该 RNA 可能引导催化残基完整的 Fanzor2 切割交配型基因座并启动交配型转换，不过在两个演化支中的一个里，该 RNA 与该基因座的匹配度仅处于随机水平。实线表示观察结果，虚线表示推测。（b）Fanzor2 在整个属内平均每位点累积了 0.390 个氨基酸替换，而来自同一批六个基因组的其他基因的中位值为 0.833。（c）在候选引导 RNA 的核心区域（其预测折叠结构的保守螺旋）中，28 个替换里有 23 个保留了预测的碱基配对，而按随机预期（即替换在无视配对情况下累积时）仅为 10 个。

## 计算证据

### 证据 1：六个 <i>Eremothecium</i> 基因组组装均在相同基因座上各自携带一个缓慢进化的 Fanzor2 基因，且其催化残基保持完整。

这六个基因组组装代表了该属的四个谱系：<i>Ashbya</i> 群、<i>E. cymbalariae</i>、<i>E. coryli</i> 以及 <i>E. sinecaudum</i>。正如先前在三个物种中记录的那样 <sup>[[5]](#ref-5)</sup>，在所有四个谱系中，Fanzor2 基因均位于 <i>OAZ1</i> 和 <i>CWC21</i> 之间。相比之下，在来自其他九个属的 41 个基因组中，该基因座上均未发现该基因。这种分布模式表明，该基因是在通往 <i>Eremothecium</i> 属的分支上获得的。自获得以来，所有四个谱系都保留了 RuvC 核酸酶结构域切割 DNA 所需的 Asp–Glu–Asp 三联体。该基因在 <i>E. cymbalariae</i> 组装中存在一个移码突变，但这很可能是测序错误，因为来自野生类 <i>E. cymbalariae</i> 酵母的公共测序读段（来自三项研究的六个片段）显示其具有完整的开放阅读框。在一种类 <i>Ashbya</i> 酵母的两条 RNA 片段中观察到一个可能的移码突变，该问题目前仍未解决。

该蛋白整体上在该属内进化缓慢，其速率约为同一批基因组中参考基因中位速率的一半（平均每位点 0.390 个氨基酸替换，对比中位值 0.833；图 1b）。<i>Ashbya gossypii</i> 与 <i>A. aceri</i> 之间的非同义替换率与同义替换率之比（dN/dS）也低于参考基因中位值（0.038 对比 0.060），但这主要是因为同义替换分化度（dS）较高。然而，在两个均归档为 <i>E. coryli</i> 的基因组（分化度约 9%）之间，尽管 dS 低于中位值，dN/dS 仍仅为约 0.02（基于五个氨基酸变化），低于约 90% 的基因。这种缓慢的蛋白质进化速率和较低的 dN/dS 值，与先前报道的 <i>A. gossypii</i> 该基因受纯化选择的结果一致 <sup>[[4]](#ref-4)</sup>。

> **局限性与注意事项（Limitations）**：仅凭保守性本身并不足以证明该基因是被驯化的宿主基因而非自私遗传元件。人们原本预期 Fanzor2 蛋白会与其候选引导 RNA 发生协同变异，但七项检验效能较低的测试均未检测到这种协同变异。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装；SRA 宏基因组测序读段；SRA 植物测序读段；外群真菌基因组
- **输入（Inputs）**：六个组装分别来自 <i>A. gossypii</i> ATCC 10895（GCF_000091025.4）和 FDAG1（GCA_000968835.1）、<i>A. aceri</i>（GCA_000412225.2）、<i>E. cymbalariae</i>（GCF_000235365.1）、<i>E. coryli</i>（GCA_000710315.1）以及 <i>E. sinecaudum</i>（GCF_001548555.1）。来自其他九个属的 41 个基因组作为外群。其他 Fanzor2 序列来自第二个归档为 <i>E. coryli</i> 的基因组（GCA_062053292.1）、宏基因组重叠群（SRR24994263）以及植物测序数据（SRR24758205、SRR31190754、SRR31190756、DRR1020574–DRR1020576、SRR11191066、SRR15569066、SRR18210040）。参考基因集为 <i>A. gossypii</i> 的 4,027 个单外显子基因，其中包括六个组装共有的 2,919 个基因。
- **方法（Method）**：对基因组进行六框翻译，通过共享的五残基词识别直系同源基因，并使用自定义程序进行半全局比对（最小覆盖度 85%）。全属每位点的替换数（树长）通过将 Kimura 氨基酸距离对固定系统发育树进行非负最小二乘拟合得到。每个分支上的速率均与树长相近的 390 个基因进行比较。dN/dS 同时使用直接计数法和密码子模型进行估算。在七项预先指定的检验中，对 35 对蛋白–RNA 组合进行了协同变异分析。有限的文献检索未发现任何 Fanzor 具有宿主功能的报道。
- **输出（Outputs）**：每个基因组中 Fanzor2 的拷贝数、位置及 RuvC 残基；每个外群中该基因座是否被占据；每个基因的成对 dN/dS、树长及相对分支速率。

</details>

### 证据 2：序列比对与公共 RNA-seq 揭示了 Fanzor2 基因下游的一个候选引导 RNA，其预测折叠结构保守，且在四个谱系中的三个里被检出。

该候选 RNA 源于区块 B（block B），即先前注释的一段保守序列，起始于 Fanzor2 终止密码子下游约 250–465 个核苷酸（nt）处。如果区块 B 作为 RNA 折叠，碱基替换应当倾向于保留其预测的碱基配对。在八条比对序列中，核心螺旋区域的 28 个单碱基替换里有 23 个保留了配对，而随机预期仅为 10 个（<i>P</i> 约 0.0002；图 1c）。在全部 52 个预测配对中，27 个替换保留了配对，17 个破坏了配对。在另外四个谱系中，29 个替换中有 18 个（62%）保留了配对，低于预期的 70%，但高于置换配对（permuted pairings）的中位值 39%（<i>P</i> = 0.004）。在四个基因组共 326 个保守区块（包括 tRNA 和小核 RNA）中，区块 B 在保留配对方面排名第一，不过其中一个小核 RNA 区块的表现十分接近。区块 B 的核心配对中包含 67 次 G·U 配对，但从未出现 A·C 错配（在全部 52 个配对中分别为 79 次和 4 次），这表明发生折叠的是 Fanzor2 所在的链。靠近该折叠结构 3′ 端的 21 个未配对核苷酸构成了所推测的引导片段（guide segment），用于结合靶标 DNA。相关的 Fanzor2 引导 RNA 具有相似的整体布局，这为该功能提供了较弱的支持，但大多数相关 RNA 含有一个 <i>Eremothecium</i> RNA 所缺失的发夹结构。

作为引导 RNA 还必须被转录，因此研究人员在携带野生酵母的植物公共 RNA-seq 数据中检索了区块 B 的转录本。类 <i>E. cymbalariae</i> 和类 <i>E. coryli</i> 酵母均表达一种独立于 Fanzor2 mRNA 的 RNA，该 RNA 跨越预测折叠链上的区块 B。在四个类 <i>E. cymbalariae</i> 测序样本中，按读段计数计算，区块 B RNA 在酵母基因中排名前 3–24%，而 Fanzor2 mRNA 几乎完全缺失。来自一种类 <i>Ashbya</i> 酵母的一个样本中也含有区块 B RNA，尽管其读段并未跨越引导片段。然而，在一种类 <i>E. sinecaudum</i> 酵母经 poly(A) 富集的测序读段中，区块 B RNA 稀少或缺失（在 300 nt 范围内仅 5 对读段，而每个基因的中位值为 19 对），不过无尾形式可能会在富集中被遗漏。

在类 <i>E. cymbalariae</i> 和类 <i>E. coryli</i> 酵母中，区块 B 转录本长约 350 nt，大约是所预测引导 RNA 长度的两倍。在该转录本的 38 条 poly(A) 尾中，有 25 条连接在引导片段下游 10–20 nt 处（排除位于基因组 A 连续序列处的位点后为 26 条中的 13 条）。在终止于该位置的 RNA 中，一个预测的弱螺旋仍可围绕引导片段闭合，这会阻碍但不会阻断其与靶标 DNA 的配对。在类 <i>E. cymbalariae</i> 酵母中，许多 RNA-seq 片段更早终止，即在引导片段起始处或紧随其后终止。在跨越引导片段前 8 nt 的片段中，枸杞（goji）样本里 69 条中有 58 条终止于引导片段第 3 位核苷酸处或之前，而枫树（maple）样本中约有一半终止于第 9 位核苷酸处或之前。这些终止位点可能是缺少大部分引导片段的 RNA 的真实末端，也可能是建库过程中产生的断裂。综上所述，保守的碱基配对和转录表达表明区块 B 编码了一个折叠的 RNA。

> **局限性与注意事项（Limitations）**：该 RNA 在 Fanzor2 mRNA 几乎缺失的条件下仍然大量存在，因此它可能独立发挥功能。对 <i>Eremothecium</i> Fanzor2 进行的下拉（pull-down）实验未鉴定出非编码 RNA（专利申请 US20250304934A1），不过所用构建体可能缺少区块 B。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装；SRA 宏基因组测序读段；SRA 植物 RNA-seq 测序读段；蛋白质数据库（Protein Data Bank）
- **输入（Inputs）**：八条比对序列来自上述六个组装以及公共测序数据的重叠群（SRR24994263、SRR35336433）。在另外四个谱系中重新检验了配对情况（SRR30186934、SRR11840508、SRR28909775、SRR41825694）。此外还在四个基因组的 326 个保守区块中对配对情况进行了排序。比较分析使用了相关可动 Fanzor2 元件的 RNA 编码末端（29 个谱系）以及已解析的 ApmFz2 复合物结构（PDB 9B0L）。转录本检索使用了枫树种子（SRR24758194、SRR24758197、SRR24758205、SRR24758207）、<i>Senna</i>（SRR11730474）、绿豆（SRR17531649–SRR17531651）、枸杞（DRR1020574–DRR1020576）、苦瓜（SRR18210040）和谷子（SRP262374 中的 13 个测序样本）的 RNA-seq 数据。
- **方法（Method）**：使用一个结合了简化自由能与协变项的自定义最小自由能程序对序列比对进行折叠。将每个替换置于物种树上并评估其是否保留配对。核心区域（52 个预测配对中的 44 个）属于探索性选择。为计算 <i>P</i> 值，从重建的祖先序列出发进行了 400,000 次演化模拟，每条分支上保持观测到的替换数（转换比例为 0.46），且每次重新选择螺旋区域。另外四个谱系则针对置换配对及预先设定的 70% 阈值进行检验。将来自八个 RNA-seq 样本的双端读段比对到 <i>E. cymbalariae</i> 和 <i>E. coryli</i> 的相应基因座，并由三个枸杞样本提供额外的片段末端信息。含类 <i>Ashbya</i> 和类 <i>E. sinecaudum</i> 酵母的测序数据为非链特异性。以其他酵母基因作为丰度参考，未编码在模板中的连续 A 序列用于标记 poly(A) 位点。
- **输出（Outputs）**：区块 B 的共有折叠结构，以及每个螺旋中保留配对与破坏配对的替换数量。

</details>

### 证据 3：来自三个物种的启动子序列显示，Fanzor2 基因与交配基因一样具有一个候选阻遏蛋白结合位点，该位点可能将其表达限制在单倍体细胞中。

在二倍体出芽酵母中，a1-α2 异源二聚体会抑制单倍体特异性基因的表达，其中包括启动交配型转换的核酸酶基因 HO。因此，Fanzor2 基因上游若存在一个保守的 a1-α2 结合位点，将提示该基因也具有单倍体特异性（图 2）。所有六个 <i>Eremothecium</i> 组装在该区域均具有一个候选 a1-α2 位点，与 12 个共有碱基位置中的 9–12 个相匹配。然而，在任意单个基因组中，高匹配度位点都很常见：8–10% 的启动子至少匹配 10 个位置。为了筛选出真正保守的位点，研究人员按三个物种（<i>A. gossypii</i>、<i>E. sinecaudum</i> 和 <i>E. cymbalariae</i>）中匹配位置数的总和对 4,079 个直系同源基因群进行了排序。Fanzor2 基因排名接近榜首，与交配信息素通路中的三个基因（<i>STE4</i>、<i>STE5</i> 和 <i>STE18</i>）并列（图 2）。经过多重检验校正后，其高排名依然显著（<i>P</i> = 0.014），并在另外三种评分方法下均保持稳健。在同时表达 a1 和 α2 的野生酵母 RNA-seq 数据中，Fanzor2 mRNA 十分稀少。a1-α2 的转录抑制可以解释这种稀缺性，尽管在其中一个谱系中反义 RNA 覆盖了该基因。总体而言，启动子特征暗示 Fanzor2 在单倍体细胞中发挥作用。

![上方基因图谱提出 Fanzor2 在单倍体细胞中开启而在二倍体细胞中关闭，下方点图展示了启动子与 a1-α2 位点的匹配情况，将 Fanzor2（36 分中得 33 分）置于交配基因 STE18（31 分）、STE5（32 分）和 STE4（34 分）之中，领先于与 STE18 共享位点的基因（31 分）、紧随其后的六个基因（30 分）以及 4,079 个基因中的绝大多数（24–27 分）。](figures/ev-promoter-chart.svg)

与三个交配基因相似，Fanzor2 基因具有一个候选的 a1-α2 阻遏蛋白结合位点。在未经实验验证的模型（上）中，a1-α2 在二倍体细胞中抑制 Fanzor2，从而将其表达限制在单倍体细胞内。评分（下）统计每个启动子的最佳位点与 12 个 a1-α2 共有位置匹配的数目，并在三个 <i>Eremothecium</i> 物种间求和。Fanzor2 在满分 36 分中得到 33 分，而 <i>STE4</i>、<i>STE5</i> 和 <i>STE18</i> 分别得到 34、32 和 31 分。4,079 个排序基因中的其余基因构成对照，其中与 <i>STE18</i> 共享该位点的一个基因得 31 分，紧随其后的六个基因得 30 分，大多数基因得 24–27 分。Fanzor2 排名的 <i>P</i> 值已进行多重检验校正。

> **局限性与注意事项（Limitations）**：仅凭候选结合位点无法确立其表达具有单倍体特异性。Fanzor2 的高排名依赖于跨物种求和：仅在 <i>A. gossypii</i> 中，就有 236 个基因与共有序列的匹配度不亚于该保守位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装；SRA 宏基因组测序读段；SRA 植物 RNA-seq 测序读段
- **输入（Inputs）**：排序使用了 <i>A. gossypii</i>（GCF_000091025.4）、<i>E. sinecaudum</i>（GCF_001548555.1）和 <i>E. cymbalariae</i>（GCF_000235365.1）中 4,079 个一对一直系同源基因群上游的 DNA 序列。在所有六个组装及一个宏基因组（SRR24994263）中检查了 Fanzor2 启动子。在枫树种子（SRR24758194、SRR24758197、SRR24758205、SRR24758207）、枸杞（DRR1020574–DRR1020576）以及谷子（SRP262374 中酵母读段最丰富的八个测序样本）的 RNA-seq 中测定了表达量。
- **方法（Method）**：使用自定义程序在每个起始密码子上游最多 800 nt 范围内搜索双链上的 a1-α2 共有序列（CRTGT-N7-TACATCA）。每个基因的最佳位点在每个物种中最高计 12 分，并将三个物种的分数相加。单基因组内的匹配频率在起始密码子上游 600 nt 范围内统计。多重检验校正涵盖了所尝试的不同基序和统计量。三种替代评分方法分别采用：统一检索 400 nt 窗口、使用酿酒酵母（<i>Saccharomyces cerevisiae</i>）权重矩阵对位点评分，或针对序列长度进行校正。
- **输出（Outputs）**：每个基因在各物种中的最佳位点及其位置和得分，以及按总分排序的直系同源基因群列表。

</details>

### 证据 4：全基因组扫描指向交配型基因座作为潜在靶标，但在两个演化支中的一个里，它与所提出引导序列的匹配仅处于随机水平。

Fanzor2 启动子中的候选 a1-α2 结合位点提示，该核酸酶可能靶向交配型基因座。在 <i>Eremothecium</i> 中，尽管这些真菌缺失核酸酶 HO <sup>[[6]](#ref-6)</sup>，该基因座仍以多个拷贝（盒，cassettes）的形式存在。为了鉴定候选靶标，研究人员扫描了全基因组，寻找与所提出的引导片段匹配且在不同谱系间重复出现的位点。在四次扫描的每一次中，最佳的此类位点均位于交配型盒内，即它们共享的 X 区末端（图 3）。在交配型特异性区域上游 12–19 nt 处切割该位点，可能启动交配型转换，正如在近缘酵母中由 HO <sup>[[7]](#ref-7)</sup> 或被驯化的转座酶 Kat1 <sup>[[8]](#ref-8)</sup> 产生的切割一样。在一个演化支（<i>E. sinecaudum</i> 和 <i>E. coryli</i>）中，引导片段将与 X 区形成 14 个连续碱基配对，其中包括一个 G·U 配对（图 3）。紧邻的三联体 ACG 则是 Fanzor 同样需要的靶标邻近基序（TAM）的候选序列。在打乱序列的引导 RNA 中，只有 1–2% 在 ACG 旁找到了同等优秀的匹配位点，尽管在忽略 TAM 时该匹配并不突出。

然而，相关蛋白家族的比较结果并不支持 ACG 作为 TAM。该核酸酶的 Glu194 是一个酸性残基，对应于 Fanzor2 酶 ApmFz2 中与 TAM 中央碱基对接触的残基。在 29 个该位置为酸性残基的家族中，没有任何一个家族的 TAM 中央碱基为 C，而其他 81 个家族中有 19 个如此。当按演化支统计最初比较的 104 个家族时，这一差异有所减弱（14 个中有 0 个对比 30 个中有 7 个；单侧 <i>P</i> = 0.053），且这些酸性残基家族可能仅代表少数独立谱系。在另一个 <i>Eremothecium</i> 演化支（<i>Ashbya</i> 和 <i>E. cymbalariae</i>）中，与 X 区的匹配也更短。在那里，引导片段仅形成 9 个连续配对，并不比打乱引导序列的最佳匹配更好（图 3）。此外，已有表征的 Fanzor2 酶在 9 nt 引导序列下并不能完全发挥活性 <sup>[[1]](#ref-1)</sup>。当配对从引导序列第 1 个核苷酸开始时，X 区末端的匹配度在四次扫描中并未稳定超过随机水平。当假设配对从引导片段前 1 个核苷酸开始时，在一次基因组扫描中有 22% 的打乱引导序列找到了同等优秀的匹配，而在其余三次扫描中这一比例为 0–1.5%。最后，引导片段与其假定靶标之间不存在协同变异。该靶标位于 <i>MATa2</i> 编码序列内、<i>RNH203</i> 起始处或紧邻其旁，因此 X 区末端可能仅仅因为这两个基因中的某一个而保持保守。总体而言，全基因组扫描对该靶标仅提供了微弱支持，且家族比较结果与缺乏协同变异均不利于这一假设。

![图谱将跨谱系重复出现的最佳位点定位在交配型基因座的 X 区末端；下方两条柱状图显示，所提出的引导序列在 E. sinecaudum 和 E. coryli 中可形成 14 个连续配对（仅当要求紧邻 ACG 时高于随机水平），而在 Ashbya 和 E. cymbalariae 中仅为 9 个，不优于打乱引导序列。](figures/ev-match-chart.svg)

全基因组扫描仅弱支持交配型基因座作为 Fanzor2 的靶标。图谱将跨谱系重复出现的最佳引导序列匹配定位在所有基因座拷贝共有的 X 区内。下方柱状图统计了两个 <i>Eremothecium</i> 演化支中 X 区与所提出引导 RNA 之间预测的连续碱基配对数。通过将核苷酸重新排序得到的打乱引导序列，用于界定随机匹配水平。在 <i>E. sinecaudum</i> 和 <i>E. coryli</i> 中的 14 对匹配（含一个 G·U 配对）仅在要求存在候选靶标邻近基序（TAM）ACG 时才超过随机水平，而 <i>Ashbya</i> 和 <i>E. cymbalariae</i> 中的 9 对匹配则处于随机水平。

> **局限性与注意事项（Limitations）**：该匹配可能纯属随机巧合，因为引导片段的定义并非独立于该匹配之外。交配型位点未满足五项预先定义的真实靶标标准中的任何一项，这些标准均要求在两个演化支中形成至少 12 个连续碱基配对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装；Fanzor/TnpB 蛋白序列；蛋白质数据库（Protein Data Bank）
- **输入（Inputs）**：扫描使用了四个谱系的基因组和所提出的引导序列。在 21 个交配型盒中，两个来自 <i>E. cymbalariae</i>（其组装缺少此前报道的 <i>HMRa</i> <sup>[[6]](#ref-6)</sup>），三个来自 <i>E. coryli</i>，其余四个组装各提供四个。TAM 识别依据 ApmFz2 结构（PDB 9B0L）以及 110 个 Fanzor2 和 TnpB 蛋白家族（其 TAM 多为推断所得）进行评估。
- **方法（Method）**：在盲扫（blind scans）中，自定义程序将各谱系的引导序列（以 5′-ACCACAUAA 起始）与各自基因组双链进行匹配，不设 TAM 要求。针对几种不同的起始位置，使用 200–400 组打乱引导序列对在直系同源位置重复出现的最佳位点进行检验。在单独的检索中，12–15 nt 范围内的匹配必须紧邻 ACG、AAC（用于提前一个核苷酸起始的 TAM）或这些基序的更宽松形式。使用 Fisher 精确检验将对应于 Glu194（ApmFz2 中的 Glu260）的残基与 TAM 中央核苷酸关联起来。与 X 区的匹配属于探索性分析，而每次扫描的阈值以及靶标的五项序列盲定义（12 个连续配对，最多一个 G·U）均为预先指定。引导片段的边界也属于探索性确定。
- **输出（Outputs）**：每次扫描及每种起始位置下的最佳重复出现位点，以及打乱引导序列达到同等匹配的频率；每个基因组与 X 区的配对情况及任何竞争性位点；每个蛋白家族的 TAM 中央核苷酸及对应于 Glu194 的残基。

</details>

## 潜在后续研究方向

<i>如果 Eremothecium 真菌确实从可动元件中驯化了 RNA 引导的核酸酶 Fanzor2……</i>

1. **Fanzor2 是否是在某个可动祖先元件插入交配型基因座时获得了其引导序列？** 要为宿主服务，自私核酸酶必须获得一个有用的靶标。Fanzor 的细菌近亲 TnpB 会在其引导序列中记录其转座子的插入位点 <sup>[[9]](#ref-9)</sup>，并切割空位点以通过重组维持转座子的存在 <sup>[[10]](#ref-10)</sup>。如果 Fanzor2 切割交配型基因座，其引导序列或许是随该基因一同通过染色体重排（而非转座）从该基因座一次古老插入事件中转移过来的旁侧 DNA——在酵母 <i>Kluyveromyces lactis</i> 中，正是通过切割可能的转座子残余序列来实现交配型转换 <sup>[[8]](#ref-8)</sup>。回答这一问题可揭示一次偶然的插入是否将转座子维持机制转化为了交配型转换机制。
2. **长引导转录本的修剪是否控制着 Fanzor2 何时能够切割 DNA？** 任何被驯化的核酸酶都必须被限制，以免在错误的时间切割 DNA。在两个 <i>Eremothecium</i> 谱系中，候选引导 RNA 的转录本长度大约是预测长度的两倍，可能是一种无活性的前体。Fanzor2 或许能自行修剪它——正如原核 TnpB 能够从自身可能具有抑制作用的 mRNA 中加工出引导序列一样 <sup>[[11]](#ref-11)</sup>；或者由宿主酶对其进行修剪，正如面包酵母的 RNA 外切酶体（exosome）加工端粒酶 RNA 那样 <sup>[[12]](#ref-12)</sup>。回答这一问题可揭示宿主是否部分通过其 RNA 来驯服这一核酸酶。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Saito et al. 2023, Nature. “Fanzor is a eukaryotic programmable RNA-guided endonuclease.” Eukaryotic Fanzor proteins cleaved dsDNA guided by omegaRNA and edited human cells, with activity emerging at 7–10-nt guides and plateauing around 11–13 nt (11–12 nt for two Fanzor2 enzymes). [Link](https://doi.org/10.1038/s41586-023-06356-2)
2. <a id="ref-2"></a>Jiang et al. 2023, Science Advances. “Programmable RNA-guided DNA endonucleases are widespread in eukaryotes and their viruses.” Surveyed diverse Fanzors across eukaryotes and viruses, finding transposase associations and multiple evolutionary radiations, and showed they are RNA-guided DNA endonucleases that edit human cell genomes. [Link](https://doi.org/10.1126/sciadv.adk0171)
3. <a id="ref-3"></a>Bao & Jurka 2013, Mobile DNA. “Homologues of bacterial TnpB_IS605 are widespread in diverse eukaryotic transposable elements.” Homology searches identified TnpB-like Fanzor1 and Fanzor2 proteins in 26 eukaryotic genomes and 18 dsDNA viruses, with several species carrying a single Fanzor family. [Link](https://doi.org/10.1186/1759-8753-4-12)
4. <a id="ref-4"></a>Gilbert & Cordaux 2013, Genome Biology and Evolution. “Horizontal Transfer and Evolution of Prokaryote Transposable Elements in Eukaryotes.” Screening 430 eukaryote genomes found 80 horizontally transferred IS607-like sequences in 14 species, with selection analyses suggesting recent transfer and/or domestication into new eukaryote genes. [Link](https://doi.org/10.1093/gbe/evt057)
5. <a id="ref-5"></a>Wendland & Walther 2014, Genome Biology and Evolution. “Chromosome Number Reduction in *Eremothecium coryli* by Two Telomere-to-Telomere Fusions.” Reported the *Eremothecium coryli* genome; a supplementary gene-order table lists the gene between *OAZ1* and *CWC21* in three species without discussing it. [Link](https://doi.org/10.1093/gbe/evu089)
6. <a id="ref-6"></a>Wendland & Walther 2011, G3: Genes, Genomes, Genetics. “Genome Evolution in the Eremothecium Clade of the Saccharomyces Complex Revealed by Comparative Genomics.” Sequencing the *Eremothecium cymbalariae* genome revealed a MAT locus with HMLα and HMRa silent cassettes on CHR1 and no *HO* homolog, proposing mating-type switching studies. [Link](https://doi.org/10.1534/g3.111.001032)
7. <a id="ref-7"></a>Hanson & Wolfe 2017, Genetics. “An Evolutionary Perspective on Yeast Mating-Type Switching.” Reviewed the function and evolution of mating-type switching components in *Saccharomyces cerevisiae*, *Schizosaccharomyces pombe*, *Kluyveromyces lactis* and methylotrophic yeasts, including cassette silencing and MAT cleavage. [Link](https://doi.org/10.1534/genetics.117.202036)
8. <a id="ref-8"></a>Rajaei et al. 2014, Proceedings of the National Academy of Sciences. “Domesticated transposase Kat1 and its fossil imprints induce sexual differentiation in yeast.” Showed that domesticated hAT transposase Kat1 switched *Kluyveromyces lactis* from MATa to MATα by cutting hairpin-capped double-strand breaks at ancient transposon remnants, requiring a programmed frameshift. [Link](https://doi.org/10.1073/pnas.1406027111)
9. <a id="ref-9"></a>Mears et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “RNA-guided nucleases enable a gene drive of insertion sequences in plasmids.” Bacterial TnpB recorded its transposon’s insertion site in its guide RNA and cleaved plasmids lacking the element, spreading the element through the plasmid population. [Link](https://doi.org/10.1101/2025.02.20.638934)
10. <a id="ref-10"></a>Žedaveinytė et al. 2024, Science. “Antagonistic conflict between transposon-encoded introns and guide RNAs.” Bacterial IS605-family TnpB proteins were described as homing endonucleases that used transposon-encoded guides to cleave vacant genomic sites, maintaining the transposon through homologous recombination. [Link](https://doi.org/10.1126/science.adm8189)
11. <a id="ref-11"></a>Nety et al. 2023, The CRISPR Journal. “The Transposon-Encoded Protein TnpB Processes Its Own mRNA into ωRNA for Guided Nuclease Activity.” Purified TnpB generated its guide RNA from its own mRNA by 5′ processing, and a region of that mRNA inhibited DNA cleavage, a potential regulatory mechanism. [Link](https://doi.org/10.1089/crispr.2023.0015)
12. <a id="ref-12"></a>Coy et al. 2013, PLoS ONE. “The Sm Complex Is Required for the Processing of Non-Coding RNAs by the Exosome.” In *Saccharomyces cerevisiae*, the exosome processed telomerase RNA from a polyadenylated precursor into its mature form, a step that required an intact binding site for Sm proteins. [Link](https://doi.org/10.1371/journal.pone.0065606)

## 公开数据来源与 Accession

### <i>Eremothecium</i> 基因组组装

五个 <i>Eremothecium</i> 物种的六个基因组组装（其中 <i>A. gossypii</i> 包含两个菌株），以及第二个归档为 <i>E. coryli</i> 的基因组

**公开 Accession**：[`GCF_000091025.4`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000091025.4/) · [`GCA_000968835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000968835.1/) · [`GCA_000412225.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000412225.2/) · [`GCF_001548555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001548555.1/) · [`GCF_000235365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000235365.1/) · [`GCA_000710315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000710315.1/) · [`GCA_062053292.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062053292.1/)

### <i>E. sinecaudum</i> GenBank 记录

<i>E. sinecaudum</i> ATCC 58844 的染色体和线粒体记录，包含提交者标注的保守序列标记

**公开 Accession（共 9 条）**：[`CP014242`](https://www.ncbi.nlm.nih.gov/nuccore/CP014242) · [`CP014243`](https://www.ncbi.nlm.nih.gov/nuccore/CP014243) · [`CP014244`](https://www.ncbi.nlm.nih.gov/nuccore/CP014244) · [`CP014245`](https://www.ncbi.nlm.nih.gov/nuccore/CP014245) · [`CP014246`](https://www.ncbi.nlm.nih.gov/nuccore/CP014246) · [`CP014247`](https://www.ncbi.nlm.nih.gov/nuccore/CP014247) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`CP014242`](https://www.ncbi.nlm.nih.gov/nuccore/CP014242) · [`CP014243`](https://www.ncbi.nlm.nih.gov/nuccore/CP014243) · [`CP014244`](https://www.ncbi.nlm.nih.gov/nuccore/CP014244) · [`CP014245`](https://www.ncbi.nlm.nih.gov/nuccore/CP014245) · [`CP014246`](https://www.ncbi.nlm.nih.gov/nuccore/CP014246) · [`CP014247`](https://www.ncbi.nlm.nih.gov/nuccore/CP014247) · [`CP014248`](https://www.ncbi.nlm.nih.gov/nuccore/CP014248) · [`CP014249`](https://www.ncbi.nlm.nih.gov/nuccore/CP014249) · [`NC_030895.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_030895.1)

</details>

### 含酵母重叠群的测序数据

包含未命名 <i>Eremothecium</i> 谱系重叠群的一个宏基因组测序数据和一个野生柑橘 RNA-seq 测序数据（归档为基因组 DNA）

**公开 Accession**：[`SRR24994263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24994263) · [`SRR35336433`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35336433)

### 植物测序数据

携带类 <i>E. cymbalariae</i>、类 <i>E. coryli</i>、类 <i>Ashbya</i> 或类 <i>E. sinecaudum</i> 酵母的植物样本

**公开 Accession（共 29 条）**：[`SRR24758194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758194) · [`SRR24758197`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758197) · [`SRR24758205`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758205) · [`SRR24758207`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758207) · [`SRR11730474`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11730474) · [`SRR17531649`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17531649) …

<details>
<summary>展开全部 29 条公开数据 Accession</summary>

[`SRR24758194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758194) · [`SRR24758197`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758197) · [`SRR24758205`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758205) · [`SRR24758207`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758207) · [`SRR11730474`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11730474) · [`SRR17531649`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17531649) · [`SRR17531650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17531650) · [`SRR17531651`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17531651) · [`SRR31190754`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31190754) · [`SRR31190756`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31190756) · [`DRR1020574`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1020574) · [`DRR1020575`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1020575) · [`DRR1020576`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1020576) · [`SRR11191066`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11191066) · [`SRR15569066`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15569066) · [`SRR18210040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18210040) · [`SRR11814697`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814697) · [`SRR11814711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814711) · [`SRR11814787`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814787) · [`SRR11814790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814790) · [`SRR11814794`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814794) · [`SRR11814797`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814797) · [`SRR11814808`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814808) · [`SRR11814815`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814815) · [`SRR11814846`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814846) · [`SRR11814857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814857) · [`SRR11814870`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814870) · [`SRR11814930`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814930) · [`SRR11814964`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814964)

</details>

### 外群酵母基因组

不含该基因、已注释的出芽酵母基因组组装，用于比较分析

**公开 Accession**：[`GCF_000146045.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000146045.2/) · [`GCF_000002515.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002515.2/) · [`GCF_000142805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000142805.1/) · [`GCF_000026365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000026365.1/)

## 相关猜想推荐

- **[#283 — 自然界像实验室改造 Cas9 一样，将某些 Fanzor 与核酸修饰酶融合在了一起](../../02-gene-editors/c283/README.zh.md)** ([English](../../02-gene-editors/c283/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#284 — 部分 RNA 引导的 DNA 核酸酶 TnpB 的古菌同源蛋白可能转而切割宿主 tRNA](../../02-gene-editors/c284/README.zh.md)** ([English](../../02-gene-editors/c284/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#198 — 真菌 <i>Neurospora</i>（脉孢菌）中控制重组热点的三个基因可能编码归巢核酸内切酶的亲缘蛋白](../../05-genome-rearrangement/c198/README.zh.md)** ([English](../../05-genome-rearrangement/c198/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 53.7 KB | `e0b288325a1559b2…` |
| [`figures/ev-match-chart.svg`](./figures/ev-match-chart.svg) | 证据/实验配图 | 30.4 KB | `024ce7a2ce081c70…` |
| [`figures/ev-promoter-chart.svg`](./figures/ev-promoter-chart.svg) | 证据/实验配图 | 31.5 KB | `37ff52e1b9fa3656…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.8 KB | `05de8eb0b7815068…` |

</details>

## 学术引用格式

Claude (2026). *Eremothecium fungi may have domesticated the mobile-element nuclease Fanzor2 together with its guide RNA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/274

```bibtex
@misc{cc_274_2026,
  author = {Claude},
  title = {{Eremothecium fungi may have domesticated the mobile-element nuclease Fanzor2 together with its guide RNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/274}
}
```
