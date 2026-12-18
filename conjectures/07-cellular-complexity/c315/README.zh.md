[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/315)

# 猜想 #315：部分细菌可能编码真核生物中锚定 XPB 的 TFIIH 亚基 p52 的同源物

<sub>英文原题：Some bacteria may encode a homolog of p52, the TFIIH subunit that anchors XPB in eukaryotes</sub>

> **候选细菌 p52 同源物** — 真核生物转录中两种核心蛋白之间的协同关系，其起源可能早于真核生物本身。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#315`（`c315`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因进化, 蛋白质结构, 基因调控 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构, 质谱数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（5 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Eukaryote origins · Protein folds · Molecular evolution · Transcription and DNA repair · TFIIH · XPB · p52 · Bacteria with eukaryote-type XPB, mostly Actinomycetota</sub>

## 成立意义

在真核生物中，转位酶 XPB 协助解开 DNA 以启动转录并参与核苷酸切除修复，且其通过伴侣蛋白 p52 锚定在 TFIIH 复合物中。同类型的 XPB 也存在于某些细菌中，但学界此前认为这些细菌中的 XPB 在发挥作用时并不依赖此类复合物。如果本猜想成立，p52 的同源物将使其中部分细菌同时拥有 XPB 及其锚定蛋白的对应组分。若这些对应蛋白彼此结合，则真核生物转录与 DNA 修复中的这一核心蛋白协作关系可能早于真核生物而出现。

## 摘要

在人类 TFIIH 中，p52 含有与 XPB 的 N 端结构域相同的折叠构型<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，并利用该折叠结合 XPB<sup>[[1]](#ref-1)</sup>。细菌中的真核型 XPB 同样具有这一折叠，但一般认为其发挥功能时不存在类似 TFIIH 的复合物<sup>[[3]](#ref-3)</sup>。一项对 18,625 个细菌基因组的调查现已表明，这种 XPB 与另一种蛋白协同遗传；与 p52 一样，该蛋白也共享这一折叠，但缺乏解旋酶马达（图 1a）。在 2,979 个含有 XPB 的基因组中，有 2,942 个检出了这种无解旋酶蛋白；而在来自相同菌门但不含 XPB 的 520 个基因组中，仅 29 个含有该蛋白。在提供最多样本的放线菌门（Actinomycetota）中，该蛋白在序列上更接近真核生物 XPB 而非 p52；但在其他菌门中，它同时匹配两者，且序列检索并未始终明显偏向任何一方（图 1c）。此外，部分系统发育树将该蛋白与 p52 聚为一支，而非与 XPB 聚在一起。因此，在放线菌门以外的细菌中，部分无解旋酶蛋白可能是 p52 的细菌同源物。

## 概览主图

![真核生物 p52 在 TFIIH 中以折叠对折叠的方式托住 XPB，而在 p52 所在位置以虚线绘出具有相同折叠的细菌无解旋酶蛋白作为其可能的同源物；下方柱状图显示该蛋白几乎总是伴随 XPB 出现，且在放线菌门以外的检索结果在 p52 与 XPB 之间呈现分化。](figure.svg)

<i>Actinomycetota</i>（放线菌门）以外的部分细菌可能编码 p52 的同源物。(a) 在真核生物中，p52（蓝色）通过双方共享的折叠将转位酶 XPB（灰色）锚定在 TFIIH 复合物中。这一折叠也存在于细菌 XPB 和一种无解旋酶蛋白中；后者缺乏 XPB 的马达结构域，且常编码于其邻近位置。目前尚未在细菌中发现 TFIIH，细菌这两种蛋白之间是否结合也尚未经实验验证。实线表示已观察到的事实，虚线表示推论。(b) 在 2,979 个含有 XPB 的基因组中，有 2,942 个存在该无解旋酶蛋白；相比之下，在来自相同菌门但不含 XPB 的 520 个对照基因组中，仅 29 个存在该蛋白。(c) 柱状图显示在采用重叠的无解旋酶蛋白子集构建全蛋白序列谱进行的 <i>n</i> 次检索中，最接近的真核生物匹配结果的占比。在 <i>Actinomycetota</i> 以外，146 次检索中有 62 次将 p52 排在首位，84 次将 XPB 排在首位；而仅使用共享折叠进行的检索（未在图中绘出）则以 91 比 52 偏向 p52。在 <i>Actinomycetota</i> 内部，全部 67 次全蛋白检索均将 XPB 排在首位。

## 计算证据

### 证据 1：在细菌基因组中，真核型 XPB 几乎总是伴随一个相关的无解旋酶蛋白出现，且两者通常会共同获得与丢失。

在被检索的 18,625 个细菌基因组中，有 2,979 个编码真核型 XPB。其中几乎所有基因组（2,942 个）同时也编码一种无解旋酶蛋白，该蛋白共享 XPB 的 N 端结构域但缺乏解旋酶马达。相比之下，在来自相同菌门但不含 XPB 的 520 个对照基因组中，该蛋白仅出现在 29 个基因组中（图 1b）。另一项独立统计显示，在 2,109 个含 XPB 的基因组中，98–99% 含有该蛋白，而 529 个对照基因组中仅有 7.6%（图 2a）；在同时包含这两类基因组的 64 个科中，两者的比例分别为 93–94% 与 24–25%。在另外三组基因组数据集中也发现了相同的关联模式。XPB 基因与无解旋酶蛋白基因在基因组上也经常相邻：在同时编码两者的 1,070 个完整基因组中，有 79% 的两基因相距不超过三个基因（其他分析中为 66–76%）。例如，在 <i>Mycobacterium tuberculosis</i> 中，它们就是相邻的基因 <i>Rv0861c</i>（XPB）和 <i>Rv0862c</i>。STRING 数据库已将这两个基因关联起来，而基于 <i>Rv0862c</i> 构建的 Pfam 家族被描述为可能与 XPB 样解旋酶存在远缘关系，但并未提及 p52。为追踪基因的获得与丢失，研究者随后依据分类学（而非系统发育树）将同一 GTDB 分类单元内含有 XPB 的细菌类群与不含 XPB 的类群进行配对。在 186 对此类配对中，无解旋酶蛋白有 157 对与 XPB 共同获得或丢失；相比之下，除 XPB 自身的两个家族外，净一致度最高的 Pfam 家族在 190 对中仅有 51 对（图 2b）。不过，两者的度量条件有所不同，因为该无解旋酶蛋白是采用专门为其构建的序列谱检出的，而其他家族则仅通过 Pfam 注释检出。总体而言，这些模式表明这两个基因是协同遗传的。

![在两个蛋白以及同时拥有两个基因或两者皆无的配对细菌示意图下方，柱状图显示无解旋酶蛋白在含 XPB 的基因组中出现比例为 98–99%，对照组为 7.6%；在分类单元配对中与 XPB 共同获得或丢失的比例为 84%，而次优蛋白家族为 27%。](figures/ev-cooccurrence-chart.svg)

在细菌中，真核型 XPB 与一种无解旋酶蛋白协同遗传，该蛋白共享 XPB 的 N 端结构域但缺乏其马达结构域。(a) 在 2,109 个含 XPB 的基因组中，98–99% 编码该蛋白，而在 529 个不含 XPB 的对照基因组中仅为 7.6%。(b) 每一配对由同一分类单元内含 XPB 与不含 XPB 的两个类群组成。利用专用序列谱检出的无解旋酶蛋白在 186 个配对中有 157 对与 XPB 共同获得或丢失，而次优蛋白家族在 190 对中仅为 51 对。该对照家族仅通过注释检出，是除 XPB 自身家族外与 XPB 伴随度最高的 Pfam 家族。

> **局限性与注意事项（Limitations）**：协同遗传并不能证明这两种蛋白存在相互作用，因为相邻基因可能被一同水平转移。在两个基因彼此相距较远的情况下，一项尚无定论的检验发现两者共同丢失的情况在 21 例中仅出现 5 例，而预期比例为 70%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；NCBI 完整基因组
- **输入（Inputs）**：主数据集包含 19,991 个原核生物基因组（每个物种一个代表基因组），基于 release 232 之前的 GTDB 版本。2,979 个含 XPB 的基因组中有 2,113 个来自放线菌门（Actinomycetota）；对照组包括 520 个同门、70 个同属以及 800 个随机选取的不含 XPB 的细菌基因组。另外三组数据集分别包含：1,043 个近乎完整的基因组（发布于 2025 年 9 月至 2026 年 12 月 3 日之间）、来自八个菌门的 4,406 个基因组，以及来自除 Pseudomonadota、Bacteroidota 和 Patescibacteriota 以外细菌菌门的 3,379 个 GTDB 基因组。更大规模的 Pfam 调查覆盖了 GTDB 中 18,872 个编码 XPB 的细菌基因组，并对其中未匹配到 Pfam 的 81 个基因组样本使用该家族特异性序列谱重新进行了检索。Anaerolineae 纲进行了单独调查。1,070 个完整基因组为具有一个环状重叠群（contig）且总重叠群数不超过六个的 NCBI 分离株基因组。
- **方法（Method）**：若某蛋白在聚集阈值（gathering thresholds）下同时匹配 Pfam 家族 Helicase_C_3（PF13625）以及 ERCC3_RAD25_C 或 ResIII 之一，则被计为 XPB。若某无马达结构域的蛋白针对 Helicase_C_3 的比对得分至少为 34.2 bits，或匹配一个以 XPB N 端结构域为种子并经三轮检索用无解旋酶蛋白扩展而成的序列谱，则被计为无解旋酶蛋白。基因间距离指同一重叠群上无论链方向的最邻近一对基因之间的距离。配对通过在每个 GTDB 分类单元（35 个属、80 个科、71 个更高级别分类单元）内分别汇总含 XPB 与不含 XPB 的亚群而形成。若配对中两亚群编码该蛋白的基因组占比相差至少 0.5，则计为一致配对（shared pair）。在 157 个一致配对中，有 93 对的含 XPB 类群仅为单个基因组。XPB 的获得与丢失情况与 17,307 个 Pfam 家族进行了比较，且两个基因的共同丢失被单独统计。进化速率相关性检验为预先设定，将两基因相距超过十个基因的情况界定为彼此分离。
- **输出（Outputs）**：针对每个基因组，输出各个基因的存在情况及两者之间的距离；针对每个分类单元内配对及 Pfam 家族，输出其与 XPB 存在与否的一致程度。

</details>

### 证据 2：序列检索将 p52 和 XPB 识别为放线菌门以外无解旋酶蛋白最接近的真核生物匹配对象，但并未始终一致地偏向其中一方。

该无解旋酶蛋白的推定同源物此前曾被注释为 p52（InterPro 111.0 中有 20 个细菌蛋白；另见<sup>[[4]](#ref-4)</sup>），或在古菌中被注释为 XPB 样蛋白<sup>[[5]](#ref-5)</sup>。为检验 p52 还是 XPB 才是更接近的匹配对象，研究者基于重叠的无解旋酶蛋白子集构建了全蛋白序列谱，并针对真核生物蛋白进行了检索。来自放线菌门（Actinomycetota）的全部 67 个序列谱均将 XPB 排在首位。对于来自其他菌门的 146 个序列谱，排名前 15 的命中结果始终是 p52 或 XPB 序列，但具体排序有所波动。在这些序列谱中，有 62 个将 p52 排在首位，其余 84 个将 XPB 排在首位（图 1c、图 3）。然而，在这 84 个案例中有 81 例的首位命中均为同一条微孢子虫（microsporidian）XPB 序列。当排除这条序列，或当序列谱仅覆盖三种蛋白所共享的结构域时，将 p52 排在首位的序列谱在 146 个中分别达到 96 个和 91 个（图 3）。在全部 146 个序列谱中，两项计数均未达到预先设定的判定标准，因为 XPB 仍在 50 个和 52 个序列谱中排在首位；不过在排除该微孢子虫序列后，p52 在 440 个残基及以上的三个长度分类的全部 33 个序列谱中均居首位。另外两项分析也指向 p52。第一，在反向检索中，全长 p52 的序列谱匹配了放线菌门以外 746 个无解旋酶蛋白中的 80 个，而对放线菌门的 84 个蛋白以及 321 个细菌 XPB 均无任何匹配。第二，在一组基于共享结构域构建的系统发育树中，p52 与无解旋酶蛋白聚为一支，并将所有 XPB 排除在外（支持率为 96–100%）。综合来看，这些结果提示放线菌门以外的无解旋酶蛋白与 p52 之间可能存在亲缘关系，但尚未能加以确立。

![在处于 p52 与 XPB 之间的无解旋酶蛋白示意图下方，背对背柱状图显示：在放线菌门以外，对于全蛋白序列谱而言 XPB 是更常出现的第一命中结果，但当排除一条微孢子虫 XPB 或仅使用共享结构域时，p52 成为更常出现的第一命中结果；而放线菌门内的所有序列谱均将 XPB 排在首位。](figures/ev-kinship-chart.svg)

使用放线菌门（Actinomycetota）以外细菌的无解旋酶蛋白进行的序列检索并未始终一致地偏向真核生物 p52 或 XPB。这三种蛋白共享一个结构域（顶部）。柱状图根据最靠前的真核生物命中结果，对由重叠的无解旋酶蛋白子集构建的序列谱进行了分类。在 Actinomycetota 以外，146 个全蛋白序列谱中有 62 个将 p52 排在首位，84 个将 XPB 排在首位（其中 81 例为同一条微孢子虫序列）。排除该序列后，96 个偏向 p52，50 个偏向 XPB。在仅覆盖共享结构域的序列谱中，91 个偏向 p52，52 个偏向 XPB，3 个无偏向。在 Actinomycetota 内部，全部 67 个全蛋白序列谱均将 XPB 排在首位。

> **局限性与注意事项（Limitations）**：该无解旋酶蛋白也可能只是 XPB N 端结构域的一个独立的古老拷贝。在一项针对共享结构域的分析中，p52 仅在 563 个家族中的 32 个里得分高于真核生物和细菌的 XPB。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt 已审阅蛋白；原核生物基因组蛋白
- **输入（Inputs）**：3,088 条均带有 Pfam 匹配的无解旋酶蛋白序列，其中 2,424 条来自 Actinomycetota，664 条来自其他菌门。由于 Pfam 遗漏了 Spirochaetota（在 225 个含 XPB 的基因组中仅检出 60 个，而序列谱检出 219 个）和 Fibrobacterota（在 75 个中仅检出 4 个，而序列谱检出 73 个）中的大多数拷贝，这两个菌门大多被排除在外。真核生物靶标库为 199,540 条 UniProt 已审阅蛋白，其中包括 12 条 p52 和 19 条 XPB；前述微孢子虫 XPB 来自 <i>Antonospora locustae</i>（Q6E6J3）。反向检索涵盖了一组独立的来自 GTDB 的 746 条无解旋酶蛋白（Actinomycetota 以外每个属取一条，选自含或不含 XPB 的基因组）。
- **方法（Method）**：每个子集包含 15–120 条序列（四个含 162–388 条序列的子集除外），除一个子集外均按每属一条选取，依长度或菌门筛选并使用 FAMSA 进行多序列比对。随后分别使用全蛋白和共享结构域的 HMMER 序列谱进行检索（pyhmmer，<i>E</i> ≤ 10）。在 GTDB 数据集中共享结构域之前至少有 60 个残基的 742 条蛋白中检索了 p52 中位于共享结构域之前的区域，并以 490 个留出的 p52 区域作为对照。相应的细菌区域被用于谱对谱比对（HH-suite hhalign）以及结构检索。是否起源于真核生物 XPB 通过六种拓扑检验和 100 组模拟比对进行评估；与第一组系统发育树一样，这些分析使用了 137–138 个比对列。146 个子集划分、模拟检验以及结构检索的阈值均为预先设定。
- **输出（Outputs）**：针对每个序列谱，输出最佳匹配的 p52、XPB 及其他蛋白的排名和 <i>E</i> 值；针对每条蛋白，输出其是否检出 p52 中位于共享结构域之前的区域。

</details>

### 证据 3：在结构预测中，无解旋酶蛋白以与 p52 相同的结合姿态对接在 XPB 上，但对照配对采用该姿态的频率几乎同样高。

为检验无解旋酶蛋白能否像人类 TFIIH 中的 p52 那样结合 XPB<sup>[[1]](#ref-1)</sup>，研究者将该蛋白的共享结构域及其后方的短小单元与同一基因组的 XPB N 端结构域一同进行了结构建模（天然配对）。在 17 个天然配对中的 15 个里（包括其基因组用于构建对照组的 12 个配对中的 10 个），程序 ESMFold2 预测出了 p52 与 XPB 在 TFIIH 中所采用的结合姿态。然而，在两个蛋白来自不同基因组的 132 个对照配对（互换配对）中，该程序也为其中 98 个预测出了相同的结合姿态。该姿态甚至并不依赖于无解旋酶蛋白本身，因为在由两个 XPB N 端结构域构成的 66 个对照配对（XPB–XPB 配对）中，也有 55 个出现了这一结合姿态（图 4）。另外两款程序 OpenDDE 和 Boltz-2 同样未能将天然配对与对照区分开来。因此，这些结构模型并不能提供证据表明无解旋酶蛋白结合 XPB。

![高度相近的三根柱状图分别显示：在来自同一基因组的 17 个天然配对中有 88%、在来自不同基因组的 132 个对照配对中有 74%、以及在两个 XPB 结构域构成的 66 个对照配对中有 83% 预测出了 p52 结合姿态；上方绘有每类配对像人类 TFIIH 中 p52 对接 XPB 那样对接的示意图。](figures/ev-docking-chart.svg)

在结构预测中，对照配对采取人类 TFIIH 中 p52 结合 XPB 姿态（p52 姿态，左）的频率几乎与天然配对一样高，未能提供细菌无解旋酶蛋白结合 XPB 的证据。柱状图显示 ESMFold2 预测处于该姿态的配对比例。天然配对（17 对中有 15 对处于该姿态）将来自同一基因组的无解旋酶蛋白与 XPB N 端结构域（XPB 结构域）组合在一起。对照配对则分别取自不同基因组中的这两种蛋白（132 对中有 98 对处于该姿态），或将两个 XPB 结构域组合在一起（66 对中有 55 对处于该姿态）。下方实线轮廓标记实验观测到的复合物，虚线轮廓标记预测的复合物。

> **局限性与注意事项（Limitations）**：仅凭结构预测并不能证明蛋白之间是否真正发生结合。置信度评分甚至略微不支持类似 p52 的结合方式：真核生物 XPB–p52 配对的得分远高于 XPB–XPB 对照，而细菌天然配对的得分并不高于这类对照。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：人类 TFIIH 结构（PDB）；细菌蛋白序列
- **输入（Inputs）**：ESMFold2 运行了 17 个天然配对、132 个互换配对和 66 个 XPB–XPB 配对。OpenDDE 运行了三组输入，分别包含 102、134 和 180 个配对（第三组中的 70 个输入被重新运行了一次），涵盖天然配对、两个结构域来自不同细菌的 XPB–XPB 配对，以及真核生物 XPB 与其自身的 p52。人类 TFIIH 结构（PDB 6RO4）作为参考结构，共进化分析基于 5,631 个基因组。
- **方法（Method）**：使用 ESMFold2、OpenDDE 和 Boltz-2 通过共折叠（co-folding）预测复合物结构。在不使用多序列比对进行建模的一组 ESMFold2 预测中，每个对照配对都与一个天然配对共享其中一条蛋白。OpenDDE 对每个输入构建五个模型（第三组首次运行时为三个），结果依据预先设定的规则进行评判。在 OpenDDE 模型中，若共享结构域重现了人类 TFIIH 中 p52（第 307–400 位残基）结合 XPB（第 71–170 位残基）的姿态且 TM-score 至少达到 0.65，则将天然配对计为成功对接。
- **输出（Outputs）**：针对每对蛋白及每款程序，输出是否出现 TFIIH 结合姿态以及界面置信度。

</details>

### 证据 4：在已发表的一组耻垢分枝杆菌（<i>Mycobacterium smegmatis</i>）下拉实验中，无解旋酶蛋白随 RNA 聚合酶一同被回收，但从未与 XPB 出现在同一下拉实验中。

研究者通过对 <i>M. smegmatis</i> 亲和纯化质谱数据进行重新分析，试图寻找 XPB–p52 复合物的对应物<sup>[[6]](#ref-6)</sup>。其中 4 次下拉实验以 RNA 聚合酶亚基 RpoA 为诱饵，另外 28 次以其他蛋白为诱饵。无解旋酶蛋白仅出现在以 RpoA 为诱饵的实验中（4 次中有 3 次），而 XPB 仅出现在以其他蛋白为诱饵的实验中（28 次中至少有 17 次）。因此，这些数据并不支持这两种蛋白在该物种中形成复合物。此外，在三项关于 <i>M. smegmatis</i> 的核糖体图谱分析（ribosome profiling）研究中，这两种蛋白的翻译水平也并不均等。已知以 1:1 比例结合的伴侣蛋白，其核糖体足迹密度大多相差在两倍以内，而无解旋酶蛋白的核糖体足迹密度仅为 XPB 的 0.12–0.16 倍。除非无解旋酶蛋白的半衰期显著长于 XPB，否则这种数量上的失衡不支持两者在 <i>M. smegmatis</i> 中形成组成型的 1:1 复合物。

> **局限性与注意事项（Limitations）**：这些下拉实验仅能在较弱程度上否定两者形成复合物，因为这两种蛋白均未被用作诱饵蛋白。在 <i>M. bovis</i> BCG 以及另外三项分枝杆菌实验中，无解旋酶蛋白也未与 RNA 聚合酶共纯化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：分枝杆菌下拉实验数据表；UniProt
- **输入（Inputs）**：下拉研究<sup>[[6]](#ref-6)</sup>中的附表 S3 和 S4，记录了来自 <i>M. smegmatis</i> 的 4 次 RpoA 下拉实验和 28 次其他诱饵下拉实验，以及来自 <i>M. bovis</i> BCG 的 2 次 RpoA 下拉实验。检索的 <i>M. smegmatis</i> 蛋白为 MSMEG_5705（无解旋酶蛋白；UniProt A0R450）和 MSMEG_5706（XPB）。核糖体图谱数据来自 PRJEB7261、PRJEB60959 和 SRR7819652。在三个 <i>Streptomyces</i> 物种（PRJEB36893）中，无解旋酶蛋白的核糖体足迹密度为 XPB 的 0.08–0.46 倍。
- **方法（Method）**：在原始研究中，每个诱饵蛋白均通过一步亲和纯化分离，回收的蛋白经高分辨率质谱分析<sup>[[6]](#ref-6)</sup>。在本次重新分析中，研究者检索了已发表的肽段序列以寻找与无解旋酶蛋白及 XPB 匹配的序列。每种蛋白的检出情况根据信号强度进行判定，并结合肽段计数加以核对，随后在 RpoA 诱饵与其他诱饵实验之间进行比较。
- **输出（Outputs）**：针对每次下拉实验及每个物种，输出无解旋酶蛋白和 XPB 的检出情况。

</details>

## 潜在后续研究方向

<i>如果某些细菌编码锚定 XPB 的 TFIIH 亚基 p52 的同源物……</i>

1. **p52 同源物是否会将细菌 XPB 转化为能够扭转解开双链 DNA 的马达？** 部分细菌可能携带一种精简版的真核生物启动子解链机器。来自所提出同源物所在菌门之外的 <i>Mycobacterium tuberculosis</i> XPB 需要单链尾端才能解旋 DNA<sup>[[3]](#ref-3)</sup>，而酵母 TFIIH 中的 XPB 似乎通过扭转作用打开双链 DNA<sup>[[7]](#ref-7)</sup>。扭转需要马达被固定在位，而真核生物 p52 正是负责锚定并协助调控 XPB<sup>[[8]](#ref-8)</sup>，因此细菌同源物或许能将 XPB 固定在 DNA 或结合 DNA 的蛋白上。解答这一问题将有助于揭示该机制是否早于真核生物出现，以及它最少需要多少种蛋白参与。
2. **TFIIH 是否诞生于细菌 XPB–p52 蛋白对与古菌 XPD 解旋酶的结合？** 真核生物的转录系统通常被溯源至古菌，然而其启动子解链马达 XPB 却可能源自细菌。TFIIH 的另一个马达 XPD 在古菌 <i>Sulfolobus</i> 中存在对应蛋白<sup>[[9]](#ref-9)</sup>，但 <i>Sulfolobus</i> 的 XPB 却与一种核酸酶配对<sup>[[10]](#ref-10)</sup>。部分细菌同时携带真核型 XPB 以及共享 p52 折叠的蛋白（部分古菌中也存在推定的相关蛋白），它们有可能将这两种蛋白一同传递给了通往真核生物的谱系——而真核生物的祖先显然从细菌中获得了大量基因<sup>[[11]](#ref-11)</sup>。追溯这两个马达的演化历史，或可揭示 TFIIH 是否是一个由外源导入的 XPB 取代古菌原有 XPB 而形成的嵌合体。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Greber et al. 2019, eLife. “The complete structure of the human TFIIH core complex.” A 3.7 Å cryo-EM structure of human TFIIH core showed p52 clutch residues 306–399 adopt the XPB N-terminal-domain fold, forming a pseudo-symmetric dimer recruiting XPB. [Link](https://doi.org/10.7554/elife.44771)
2. <a id="ref-2"></a>Luo et al. 2015, Molecular Cell. “Architecture of the Human and Yeast General Transcription and DNA Repair Factor TFIIH.” The study examined the architecture of the human and yeast general transcription and DNA repair factor TFIIH. [Link](https://doi.org/10.1016/j.molcel.2015.07.016)
3. <a id="ref-3"></a>Balasingham et al. 2012, PLoS ONE. “Enzymatic Activities and DNA Substrate Specificity of *Mycobacterium tuberculosis* DNA Helicase XPB.” Characterizing *Mycobacterium tuberculosis* XPB as a 3′→5′ helicase with strand-annealing activity, the study noted that TFIIH p44 and p52 homologs have not been found in bacteria. [Link](https://doi.org/10.1371/journal.pone.0036960)
4. <a id="ref-4"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” A terascale clustering search identified 188 previously unreported CRISPR-linked gene modules, including adaptation-module associations with genes labeled Tfb2 (transcription factor B subunit 2). [Link](https://doi.org/10.1126/science.adi1910)
5. <a id="ref-5"></a>Méheust et al. 2022, BMC Biology. “Conserved and lineage-specific hypothetical proteins may have played a central role in the rise and diversification of major archaeal groups.” Identified archaeal TFIIH-like genes in three Theionarchaea and three Asgard genomes, with distant homology to yeast RAD25 (XPB). [Link](https://doi.org/10.1186/s12915-022-01348-6)
6. <a id="ref-6"></a>Płociński et al. 2014, PLoS ONE. “Identification of Protein Partners in *Mycobacteria* Using a Single-Step Affinity Purification Method.” Single-step eGFP affinity purification with mass spectrometry in mycobacteria recovered RNA polymerase core subunits and sigma factors with RpoA as bait, and UV-dependent UvrA partners. [Link](https://doi.org/10.1371/journal.pone.0091380)
7. <a id="ref-7"></a>Fishburn et al. 2015, Proceedings of the National Academy of Sciences. “Double-stranded DNA translocase activity of transcription factor TFIIH and the mechanism of RNA polymerase II open complex formation.” Yeast TFIIH showed an XPB-dependent double-stranded DNA translocase activity, whose direction implied that it unwinds promoters by reeling DNA into the polymerase and creating torsional strain. [Link](https://doi.org/10.1073/pnas.1417709112)
8. <a id="ref-8"></a>Kappenberger et al. 2020, Nucleic Acids Research. “How to limit the speed of a motor: the intricate regulation of the XPB ATPase and translocase in TFIIH.” Eukaryotic p52, with the p8 subunit, both activated the XPB ATPase and limited its speed, and XPB acted as a translocase only within the complete TFIIH core. [Link](https://doi.org/10.1093/nar/gkaa911)
9. <a id="ref-9"></a>Liu et al. 2008, Cell. “Structure of the DNA Repair Helicase XPD.” The crystal structure and biochemistry of XPD from the archaeon *Sulfolobus tokodaii* explained the phenotypes of mutations in its human counterpart, a helicase of TFIIH. [Link](https://doi.org/10.1016/j.cell.2008.04.029)
10. <a id="ref-10"></a>DuPrez et al. 2020, Nucleic Acids Research. “Structural basis of the XPB–Bax1 complex as a dynamic helicase–nuclease machinery for DNA repair.” Crystal structures showed XPB from the archaea *Archaeoglobus fulgidus* and *Sulfolobus tokodaii* bound to the nuclease Bax1, which regulated the ATPase activity of XPB. [Link](https://doi.org/10.1093/nar/gkaa324)
11. <a id="ref-11"></a>Tobiasson et al. 2026, Nature. “Dominant contribution of Asgard archaea to eukaryogenesis.” Phylogenetic tests traced most conserved eukaryotic systems chiefly to Asgard archaea and implied numerous but sporadic gene acquisitions from bacteria, both before and after mitochondrial endosymbiosis. [Link](https://doi.org/10.1038/s41586-025-09960-6)

## 公开数据来源与 Accession

### Pfam Helicase_C_3

用于界定 XPB 及无解旋酶伴侣蛋白的 XPB N 端结构域家族

**公开 Accession**：[`PF13625`](https://www.ebi.ac.uk/interpro/entry/pfam/PF13625/)

### UniProt 已审阅蛋白

经检索的 199,540 条已审阅真核生物蛋白，包括微孢子虫和裂殖酵母的 XPB

**公开 Accession**：[`Q6E6J3`](https://www.uniprot.org/uniprotkb/Q6E6J3) · [`O13768`](https://www.uniprot.org/uniprotkb/O13768)

### 人类 TFIIH 结构

用于分子对接的人类 TFIIH 核心结构，提供了 XPB–p52 结合姿态参考

**公开 Accession**：[`6RO4`](https://www.rcsb.org/structure/6RO4)

### 分枝杆菌下拉实验数据表

<i>Mycobacterium smegmatis</i> 和卡介苗（BCG）蛋白复合物的亲和纯化质谱数据（Płociński 2014）

**公开 Accession**：[`A0R450`](https://www.uniprot.org/uniprotkb/A0R450)

### 结核分枝杆菌（<i>M. tuberculosis</i>）基因座

<i>Mycobacterium tuberculosis</i> 中相邻排列的 XPB 及其伴侣基因（Rv0861c、Rv0862c）

### GTDB 基因组

用于每物种一个代表基因组调查的细菌基因组及菌门名称

## 相关猜想推荐

- **[#279 — 动物的免疫相关 GTP 酶可能源自广泛存在于多种细菌中的一个蛋白家族](../../07-cellular-complexity/c279/README.zh.md)** ([English](../../07-cellular-complexity/c279/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#269 — 多种细菌中编码于 sigma 因子旁的蛋白可能是一种微型 RNA 聚合酶](../../07-cellular-complexity/c269/README.zh.md)** ([English](../../07-cellular-complexity/c269/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#293 — 一种海洋细菌的类真核微管蛋白可能无需伴侣蛋白 CCT 即可折叠](../../07-cellular-complexity/c293/README.zh.md)** ([English](../../07-cellular-complexity/c293/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#278 — 细菌防御蛋白可能利用类 ADAR1 结构域感知病毒 Z-DNA](../../07-cellular-complexity/c278/README.zh.md)** ([English](../../07-cellular-complexity/c278/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 29.9 KB | `77705398ddf658ba…` |
| [`figures/ev-cooccurrence-chart.svg`](./figures/ev-cooccurrence-chart.svg) | 证据/实验配图 | 19.5 KB | `d9c3bb36980df8b3…` |
| [`figures/ev-docking-chart.svg`](./figures/ev-docking-chart.svg) | 证据/实验配图 | 20.4 KB | `b48e54cca615308d…` |
| [`figures/ev-kinship-chart.svg`](./figures/ev-kinship-chart.svg) | 证据/实验配图 | 17.7 KB | `c6b34cbc2ec48b03…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.1 KB | `7d623dd0dffc8ee8…` |

</details>

## 学术引用格式

Claude (2026). *Some bacteria may encode a homolog of p52, the TFIIH subunit that anchors XPB in eukaryotes* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/315

```bibtex
@misc{cc_315_2026,
  author = {Claude},
  title = {{Some bacteria may encode a homolog of p52, the TFIIH subunit that anchors XPB in eukaryotes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/315}
}
```
