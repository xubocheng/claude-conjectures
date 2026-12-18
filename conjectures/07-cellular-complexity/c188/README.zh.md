[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/188)

# 猜想 #188：<i>Bifidobacterium</i> 蛋白家族中的肽重复序列可能像 DNA 碱基一样按一对一编码配对

<sub>英文原题：Peptide repeats in a *Bifidobacterium* protein family may pair by a one-to-one code, like DNA bases</sub>

> **蛋白发夹中的互补重复序列** — 在一个细菌蛋白家族中，由无规律排列的重复序列构建的预测 β-发夹双臂呈现出类似反向互补的特征，使得几乎每个重复单元都与其配对类型相对。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#188`（`c188`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（22 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Repeat proteins · Protein folds · Protein evolution · Structural bioinformatics · beta-hairpin · tandem repeats · sequence complementarity · Bifidobacterium species and other bacteria</sub>

## 成立意义

DNA 和 RNA 链主要通过一种简单的编码方式配对：无论序列如何排列，每种碱基都只对应一个配对伙伴。某些蛋白质中也含有成对的重复序列链，但这些重复单元仅以单一固定顺序出现。如果该猜想成立，那么 <i>Bifidobacterium</i> 的一个蛋白家族将遵循类似的编码规则——即使在排列顺序不规则的情况下，每种类型的重复单元仍各自与唯一一种配对类型相结合。因此，序列互补性可能是蛋白质与核酸共有的一项基本原则。

## 摘要

单个氨基酸是否存在配对编码尚存争议 <sup>[[1]](#ref-1)</sup>，但完整的结构域和重复序列确实能够成对结合，无论是在自然界中 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup> 还是在人工设计中 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。例如，分子伴侣钙联蛋白（calnexin）<sup>[[7]](#ref-7)</sup> 和钙网蛋白（calreticulin）<sup>[[8]](#ref-8)</sup> 均含有一个发夹结构，其配对双臂各自仅包含单一类型的重复单元。如今，三个 <i>Bifidobacterium</i> 物种的基因组揭示了一个预测的 β-发夹蛋白家族，其双臂却以无规律的顺序混合了多种重复类型。然而，基于该家族所定义的每种重复类型几乎总是面向相同的配对类型，使得一条臂类似于另一条臂的反向互补序列（图 1a）。在 <i>B. stellenboschense</i> 中，所有 23 对由 8 残基与 7 残基重复单元组成的配对均以这种方式匹配，而将类型随机置换后的平均匹配数仅为 8.6（图 1b）。此类配对也出现在其他数十个蛋白家族中，主要位于发夹转角附近，并在预测结构中形成主链氢键。因此，<i>Bifidobacterium</i> 的这些重复序列可能像核酸中的碱基一样，按类型实现一对一配对。

## 概览主图

![钙网蛋白发夹的每条臂仅含单一重复类型，而预测的 Bifidobacterium 发夹混合了多种类型且每种均面向唯一配对伙伴（犹如 DNA 碱基）；下方柱状图显示 23 对中全部 23 对匹配，而置换对照平均为 8.6、复制模型为 19–21，且所有无错配或单错配设计均被预测配对，而置换对照中配对极少。](figure.svg)

<i>Bifidobacterium</i> 蛋白中的肽重复序列可能按一对一方式配对。虚线表示推测或建模的特征，叉号表示错配。(a) 与钙网蛋白发夹双臂（每条臂各含一种重复类型）不同，预测的 <i>Bifidobacterium</i> β-发夹每条臂以不规则顺序混合多种重复类型，并类似于另一条臂的反向互补序列，每种类型各对应一个配对伙伴，如同 DNA 一般。图中顺序仅为示意，X 代表另一种类型。(b) 在 <i>B. stellenboschense</i> 中，所有 23 对 8 残基与 7 残基重复单元均匹配，即每个重复单元都面向其指定的配对类型。在这些配对中随机置换类型时，平均匹配数为 8.6；而在竞争性的复制模型（即无论类型如何，通过串联复制从匹配配对生长形成双臂）中，匹配数为 19–21（范围以空心线段表示）。(c) 结构预测工具 ESMFold2 将所有 24 个建模为两条独立肽链的完全匹配设计、另一独立系列中全部 18 个含单个错配重复单元的发夹设计均预测为双臂配对，而在一条臂的重复顺序被置换的 24 个双链对照中仅预测 5 个配对（且这 5 个均发生对齐移位）。第二种预测工具在该独立系列中预测配对的设计数量较少（未展示）。

## 计算证据

### 证据 1：三个 <i>Bifidobacterium</i> 物种的基因组组装揭示了预测的 β-发夹结构，其由无规律排列的重复序列组成的双臂类似于一条序列及其反向互补序列。

一种 <i>B. stellenboschense</i> 蛋白含有两个串联的肽重复序列阵列，预测其形成一个长发夹的双臂。这些重复单元按序列被分类为不同类型，每种类型均被指定了唯一的配对伙伴。例如，8 残基的长重复单元 W（VKIKDAWD）的配对伙伴是 7 残基的短重复单元 H（VHHDAEY）。第一条臂上的重复单元呈不规则排列，而第二条臂则对其形成镜像，以相反顺序携带所有相应的配对伙伴（图 2）。当双臂反向平行对齐时，所有 23 对长-短重复单元均相互匹配，而对类型进行置换时平均仅匹配 8.6 对。在合并近乎相同类型后的更严格置换检验中，平均匹配数为 17.9 对，但在所有试验中仅有 0.3% 达到全部 23 对匹配（图 2）。<i>B. aerophilum</i> 和 <i>B. jacchi</i> 中的同源蛋白保留了距离发夹转角最远的 11 对重复单元；在更靠近转角的区域，其重复单元遵循不同的排列顺序，但第二条臂仍然镜像对应第一条臂。在由两个重叠群（contig）拼接而成的 <i>B. jacchi</i> 蛋白序列中，可定位到 20 对重复单元，其中 19 对匹配，1 对仍未归类（图 2）。因此，即使物种间的排列顺序存在差异，几乎所有重复单元仍保持着各自的配对伙伴。

![相互嵌合的色块代表预测蛋白发夹上相互配对的重复单元，叉号标出置换后的错配；柱状图显示 B. stellenboschense 和 B. jacchi 中的匹配对比例分别达到 100% 和 95%，而两种置换对照分别为 37% 和 78%。](figures/ev-bifido-chart.svg)

预测的 <i>Bifidobacterium</i> β-发夹双臂类似于反向互补序列。在示例（左）中，当为序列类型指定配对伙伴（如 W 与 H）后，相对的肽重复单元即相互匹配。柱状图（右）显示，8 残基与 7 残基重复单元的配对在 <i>B. stellenboschense</i>（23/23）和 <i>B. jacchi</i>（19/20，1 对未归类）中高度匹配。类型置换对照在 <i>B. stellenboschense</i> 的全部 23 对中随机打乱类型，平均匹配 8.6 对；更严格的置换对照合并近乎相同的类型并在每条臂及每种重复长度内部打乱类型，平均匹配 17.9 对，仅在 0.3% 的试验中达到 23 对。

> **局限性与注意事项（Limitations）**：如果双臂是通过少数匹配配对的串联复制而共同延伸的，那么这种镜像对称性也可能在不存在按类型配对机制的情况下产生。对此类复制过程的模拟在高达 23% 的试验中匹配了 <i>B. stellenboschense</i> 的全部 23 对重复单元。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：双歧杆菌科（Bifidobacteriaceae）基因组组装；GTDB release 232
- **输入（Inputs）**：分析使用了 <i>B. stellenboschense</i>（GCF_000741785.1，基因位于 NZ_JGZP01000014.1 的 56,213–58,519 位）、<i>B. aerophilum</i>（GCF_010667685.1）和 <i>B. jacchi</i>（GCF_009078285.1）的基因组组装，第四个物种为 <i>B. pseudolongum</i>（GCA_059728725.1）。同时在 236 个 GTDB r232 基因组和 2,240 个更新的 NCBI 双歧杆菌科（Bifidobacteriaceae）组装中检索了同源序列，其中包括 <i>Bombiscardovia nodaiensis</i>（GCA_033127725.1）。
- **方法（Method）**：使用定制程序基于序列模式独立检测每条臂上的重复单元。随后在无空位且按残基位置对齐的恒定反向平行对齐框架（antiparallel register）下统计相对的重复单元。对齐框架与重复类型均在探索性分析中确定；这些类型包含两个变体（分别与 W 或 H 相差一个残基）以及第三组长-短配对。主置换检验在所有长-短位置之间随机打乱类型，而更严格的置换检验将这些变体分别并入 W 和 H，并在每条臂及每种重复长度内部打乱类型。复制模型以 3 对或 5 对匹配的初始配对（对应 <i>B. jacchi</i> 数值时采用 3 对）为起点，通过每次串联复制 1 至 3 个重复单元来延伸发夹；仅当另一条臂上同步发生的等长复制仍使长重复单元与短重复单元相对时，该次复制才被保留。
- **输出（Outputs）**：各物种中按类型和按长度匹配的相对重复单元数量，以及相应的对照数值。

</details>

### 证据 2：结构预测在配对重复单元之间形成了主链氢键，但预测工具能够容忍单个错配，并在天然发夹片段及分离双臂是否配对上存在分歧。

研究者在天然发夹的 AlphaFold2 模型中检验了物理配对情况；这些发夹由 W 和 H（同样存在于 <i>Bifidobacterium</i> 中的一对配对重复单元）以及另一对更短的配对重复单元构成。在 6 个高置信度模型中，主链氢键连接了从序列推断出的全部 26 对重复单元（其中 16 对为 W–H，10 对为更短的配对；图 3a）。当两条人工设计的臂呈镜像关系（即一条臂以相反顺序携带另一条臂重复单元的配对伙伴）时，同样被预测能够配对。在一个设计系列中，预测工具 ESMFold2 未使单个重复单元配对，但使每条臂含 4 至 8 个重复单元的全部 24 个镜像设计实现了配对。相比之下，当打乱其中一条臂的重复顺序后，在每条臂含 4 至 8 个重复单元的 24 个对照中仅有 5 个配对，且这 5 个均发生对齐移位（图 1c）。在另一个系列中，即使将 W 和 H（在 18 个设计中有 5 个还包含更短的配对）以随机顺序置于一条臂上，并在另一条臂上镜像排布，模型仍预测其能够配对。ESMFold2 在全部 18 个此类发夹中均形成了预设配对（图 3b），而第二种预测工具 OpenDDE 在其中 12 个设计中形成了配对（当末端和转角带有色氨酸拉链帽结构时为 7 个）。然而，预测工具对错配具有一定容忍度。在另外 18 个采用同一固定五重复序列顺序、且中心含有一对错配的加帽发夹中，ESMFold2 在全部 18 个设计中仍形成了其余 4 对配对，OpenDDE 则在 14 个设计中形成（图 3b）。当将上述 18 个随机顺序设计的双臂拆分为两条独立多肽时，ESMFold2 依然使全部 18 个设计配对，而 OpenDDE 仅使其中的 1 个配对（图 3b）。

![预测发夹的局部放大图展示了重复单元 W 与 H 之间的氢键；柱状图显示 ESMFold2 和 OpenDDE 均使大多数或全部镜像设计以及另一系列含单个错配的设计实现配对，但只有 ESMFold2 使大多数分离双臂和天然片段配对。](figures/ev-predictions-chart.svg)

结构预测使 W 和 H 等配对重复单元发生配对。(a) 在 6 个高置信度的天然发夹 AlphaFold2 模型中，主链氢键连接了全部 26 对基于序列推断的配对（其中 16 对为 W–H）。(b) 柱状图显示预测发生配对的序列百分比。在镜像设计中，一条臂以相反顺序携带另一条臂重复单元的配对伙伴。ESMFold2 和 OpenDDE 分别使 18 个镜像设计中的 18 个和 12 个配对；在另一个含 5 个重复单元的加帽骨架系列中，对于含 1 个错配对（叉号）的 18 个设计，两者分别使 18 个和 14 个配对，而当完全匹配时两者均为 3/3。对于拆分为两条多肽的设计（分离双臂），两者分别使 18 个中的 18 个和 1 个配对；对于 17 个天然发夹片段，两者分别使 15 个和 2 个配对。

> **局限性与注意事项（Limitations）**：这种配对可能是预测假象，因为结构预测工具在处理重复序列时可能会给出高置信度的错误结果。当重复长度无法引导配对时，ESMFold2 在 112 个错配双臂组合中使 60 个完全配对（相比之下，16 个匹配组合中有 15 个完全配对）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB 模型；人工设计的蛋白序列
- **输入（Inputs）**：天然发夹来自 6 个高置信度 AlphaFold DB 模型（A0A1C6C0J9、E9RWT0、A0A1Y4GEL6、A0A6N3FQS4、A0A412J3F5 和 A0A7X2PAC5；发夹区 pLDDT 为 91–97）以及 2 个低置信度模型（A0A1H0SEF0 和 A0A662J6C2；pLDDT 为 68 和 57）。人工设计包括 18 个随机重复顺序序列、21 个改变中心配对的五重复发夹，以及另外 404 条长度为 27–218 个残基的序列。其他输入还包括 <i>B. stellenboschense</i>（A0A087DMX0）和 <i>B. aerophilum</i>（A0A6N9Z4N3）的完整发夹，以及包含这两者在内的 17 个天然发夹片段。
- **方法（Method）**：在 AlphaFold DB 模型中，使用定制程序统计跨链配对——当双向主链 N 原子与 O 原子之间的距离均在 3.5 Å 以内时计为一对。采用 ESMFold2 和 OpenDDE 从单条序列预测结构，并以相同类型链及重复顺序置换的双臂作为对照。另有一组 21 个带色氨酸拉链帽结构的五重复发夹（其中 18 个中心对错配、3 个中心对匹配），仅对其余保持匹配的配对位置进行评分。在每条臂含 1 至 8 个重复单元的设计系列中，若两个重复单元之间至少有 2 个 N–O 距离小于 3.5 Å，则记为配对；若一个设计在其两个预测模型中均有 80% 的重复单元按预期配对且 pLDDT 至少为 70，则判定该设计配对成功。该系列的判定标准为预先设定。
- **输出（Outputs）**：每个模型中通过氢键连接的重复单元配对数，以及各预测工具和条件下形成预设配对的设计比例。

</details>

### 证据 3：宏基因组蛋白序列显示，发夹双臂在其他数十个蛋白家族中也存在匹配，但主要局限于紧邻转角的单一连续同类型重复片段内。

对宏基因组和基因组蛋白序列的检索发现了一批含有类 <i>Bifidobacterium</i> 重复单元的预测发夹；研究中从发夹转角处向外计数配对重复单元，直至出现首个错配。在 25 个重复排列顺序混合的家族中，119 对中有 108 对（91%）匹配，而置换其中一条臂的顺序后仅匹配 52 对（<i>P</i> = 0.0001；图 4）。由于所统计的 4 种重复类型各自具有独特长度，这些匹配同时也是按长度匹配的。然而，紧邻转角的连续同类型重复区段（近转角区段，turn-proximal tract）无需任何顺序镜像即可实现匹配。事实上，在保持该区段固定不变的置换检验中仍有 101 对匹配，因此该区段之外的镜像匹配虽然微弱但仍可检出（<i>P</i> = 0.03；图 4）。重复验证集呈现相同模式，尽管其中仅 60% 的配对发生匹配。对 90 个家族的另一项独立分析同样发现了该区段之外的镜像匹配，但剔除 <i>Bifidobacterium</i> 及仅呈简单交替排列类型的双臂后该信号消失（匹配 129 对，而固定近转角区段时为 128 对）。最后，在另外 40 个含长发夹的家族中，配对类型规则正确预测了 410 个相对重复单元中的 345 个；该预测优于在等长重复单元间置换类型的结果（正确 314 个），但并未优于始终选取每个发夹中最常见类型的策略（349 个，基于同一数据集拟合）。因此，在这些家族中，重复单元长度以及每个发夹中的单一常见类型即可解释大部分匹配。

![匹配重复单元数依次递减的示例发夹配以柱状图：在 25 个蛋白家族中 119 对中有 108 对匹配，保留转角旁同类型连续区段的置换对照达到 101 对，而完全置换对照仅为 52 对。](figures/ev-metagenomes-chart.svg)

在 25 个蛋白家族中，预测的发夹双臂主要在紧邻转角的同类型连续重复区段内匹配。示意发夹（左）表明当一个重复单元面向其配对类型时即构成匹配。柱状图（右）统计从转角处到首个错配之间的匹配对数。在 119 对中共有 108 对匹配（顶部）；相比之下，在保持转角旁同类型连续重复区段不动而置换第 2 条臂其余顺序的对照中期望匹配数为 101（中部，<i>P</i> = 0.03），而在完全置换该臂顺序时仅为 52（底部，<i>P</i> = 0.0001）。柱形旁的箭头标出了由该连续区段以及其外侧区域各自增加的匹配数。

> **局限性与注意事项（Limitations）**：发夹双臂的匹配可能反映的是串联复制以及按重复长度对齐，而非按类型配对。在 <i>Bifidobacterium</i> 家族之外的近缘同源蛋白之间，50 次重复类型变化中仅有 1 次在另一条臂上出现了镜像变化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组与基因组蛋白序列；UniRef50；GTDB release 232
- **输入（Inputs）**：主分析检索了 43.6 亿条宏基因组和基因组蛋白序列，重复验证检索了另外 114 亿条蛋白序列，90 个家族的分析基于 UniRef50 和 7,693 个基因组。另一项调查涵盖了 199,923 个 GTDB r232 代表性基因组。
- **方法（Method）**：定制程序在每个家族或 20% 序列一致性聚类中的一条代表蛋白上独立注释每条臂。重复验证使用了相同的程序和阈值，而 90 家族分析与 GTDB 调查采用了不同的注释方法和重复谱（repeat profile）。在剔除 <i>Bifidobacterium</i> 及简单交替臂的统计中，合并了近缘序列，并使用了在不包含被剔除序列亲缘序列的数据上学习得到的重复谱。与最常见类型的比较排除了包含双歧杆菌科（Bifidobacteriaceae）基因的两个蛋白家族以及来自绵羊和牛肠道的一个镜像家族。在那个第一条臂仅含短重复单元的家族中，采用未更改的 <i>Bifidobacterium</i> 类型时，25 个位置中有 24 或 25 个匹配（置换连续区段后为 12.5）；然而，该基因是因匹配度高而被挑选出来的，且仅考察其外侧 22 个位置时未达到显著性标准（<i>P</i> = 0.01–0.02，而阈值为 0.01）。在 1,041 个发夹中统计了重复类型的变化，比较对象为序列一致性至少 70% 且重复单元数量相等的同源蛋白。两个独立程序分别对主数据集和重复验证集中的每个发夹模拟了复制模型。模拟方案、预期结果、显著性阈值以及重复验证和同源统计的标准均预先设定。
- **输出（Outputs）**：各数据集中连续无间断的匹配对数量，以及每个对照的期望匹配数和 <i>P</i> 值。

</details>

### 证据 4：细菌和噬菌体柄部蛋白的序列表明，其他类型的重复序列同样可以形成相互匹配的发夹双臂。

捕食性细菌 <i>Vampirovibrio chlorellavorus</i> 的未培养近缘物种编码一种蛋白，其预测的柄部（stalk）结构与 <i>Bifidobacterium</i> 发夹类似，由两条重复序列臂组成，一条臂的重复单元长 7 个残基，另一条臂长 6 个残基。在每个重复单元的特定位点（主残基对）上，第一条臂上的芳香族残基倾向于面向第二条臂上的甘氨酸或丝氨酸，这与已知的 β-折叠接触模式一致 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。若芳香族残基与甘氨酸或丝氨酸同时存在或同时缺失，则将相对的两个重复单元计为匹配。在未参与定义该规则的 13 个留出验证（held-out）柄部结构中，反向平行对齐下有 295/329 对（90%）匹配（图 5a）。相比之下，始终预测最常见残基类型的策略仅获得 218 对匹配；在另外 21 个柄部结构中也观察到了类似差异。当纳入第二个残基对后，在 22 个长柄部结构中有 18 个在反向平行对齐下的得分高于所有其他双臂对齐方式。在另一个柄部蛋白家族中，匹配呈现出更简单的形式：该家族由 650 株已培养的 <i>Microbacterium</i> 噬菌体中的 122 株编码，其双臂均由相同的 25 残基重复单元构建，在反向平行对齐时与自身的拷贝相对（图 5b）。

![在匹配规则示意图下方，柱状图显示 Vampirovibrio 近缘物种反向平行柄部双臂中有 90% 的重复单元对匹配，最佳平行对齐的匹配数相近，而始终猜测最常见残基的匹配数较少；旁侧为一个由 650 株已培养 Microbacterium 噬菌体中 122 株编码的柄部结构，其 25 残基重复单元与自身相对。](figures/ev-stalks-chart.svg)

重复序列可在预测的蛋白柄部结构中形成相互匹配的双臂。(a) 在 <i>Vampirovibrio</i> 近缘物种中，如果在特定位点上芳香族残基与相对的甘氨酸或丝氨酸同时存在或同时缺失，则相对的重复单元匹配。在未用于定义该规则的 13 个留出柄部结构中，反向平行双臂间 329 对中有 295 对匹配。最佳平行对齐方式产生相近的匹配数（277 对），而始终猜测最常见残基类型的策略仅得 218 对。(b) 在 650 株已培养的 <i>Microbacterium</i> 噬菌体中，有 122 株编码一种柄部蛋白，其 25 残基重复单元与自身的反向平行拷贝相对。

> **局限性与注意事项（Limitations）**：细菌柄部中的匹配可能仅仅反映了串联复制加上自然选择清除错配对的结果。其双臂在最佳平行对齐（84%–91% 的配对）中的匹配程度与在预测的反向平行对齐（90%）中大致相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Vampirovibrionales 基因组组装；公共测序运行（sequencing runs）数据；INPHARED 噬菌体基因组
- **输入（Inputs）**：细菌柄部序列来自 7 个 Vampirovibrionales 基因组组装（GCA_001858525.1、GCA_964390635.1、GCA_036703295.1、GCA_038745945.1、GCA_021323475.1、GCF_041737375.1、GCA_902168245.1），留出验证集则来自组装的公共测序运行数据。噬菌体检索使用了来自 50,730 条 INPHARED 基因组记录（2025 年 8 月 31 日发布版）的 282 万条不同蛋白序列，其中包括 <i>Microbacterium</i> 噬菌体 Hendrix 的柄部蛋白（AWN07793.1，基因组 MH183162）。
- **方法（Method）**：匹配规则从发现集中推导得出，随后应用于留出验证柄部结构，并以多数类预测（majority class）、移位对齐及平行对齐作为对照。为筛选 22 个长柄部结构，将位于双臂之间的头部结构域按 85% 序列一致性进行聚类，若每个聚类中最长的未截断柄部至少含有 20 对重复单元，则予以保留。使用定制程序将每条噬菌体蛋白（来自注释基因以及长度至少为 100 个残基的六框开放阅读框 ORF）围绕每个可能的转角位置与自身进行反向平行对齐，并计算相对残基之间的互信息得分。
- **输出（Outputs）**：每个细菌柄部结构在各对齐方式下的匹配对数量，以及每条噬菌体蛋白的家族归属。

</details>

## 潜在后续研究方向

<i>如果 Bifidobacterium 肽重复序列像 DNA 碱基一样按一对一编码配对……</i>

1. **某些天然蛋白质是否会利用这种编码折叠成类似 RNA 的分支状结构？** 配对编码可能使进化仅通过重排重复单元就能构建出新的蛋白质三维形态。成对的卷曲螺旋（coiled-coil）片段可将人工设计蛋白折叠成四面体 <sup>[[11]](#ref-11)</sup>，而酵母和动物核糖体 RNA 则提示了一条演化出复杂构型的自然途径：在现有茎干上添加分支 <sup>[[12]](#ref-12)</sup>。一个 <i>Bifidobacterium</i> 发夹可能只需一步即可变成 Y 形，因为跨越其转角的片段复制会连同配对伙伴一起复制重复单元，从而形成第二个发夹顶端。发现此类分支结构有望揭示仅凭重复顺序即可推断整体架构的蛋白质。
2. **重复顺序能否被复制，即由发夹的一条臂作为模板来合成其互补臂？** 互补性使核酸能够被复制，因此它也可能赋予肽类某种形式的遗传能力。已有部分肽在体外展现出模板功能：一种基于酵母蛋白的肽能从片段中实现自我复制 <sup>[[13]](#ref-13)</sup>，而某些淀粉样纤维能够指导具有序列选择性的肽合成 <sup>[[14]](#ref-14)</sup>。在一对一编码规则下，任意重复顺序的发夹臂或许都能排布互补片段以进行化学连接，从而使突变体也能被复制。这一问题的答案将揭示肽配对是否具有足够的精确性与可逆性，以支持基于选择作用的演化。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Biro 2007, Theoretical Biology and Medical Modelling. “The Proteomic Code: a molecular recognition code for proteins.” Reviewed the proteomic code, the proposal that amino acids encoded by complementary codons pair with each other in folding and binding, and the controversies about it. [Link](https://doi.org/10.1186/1742-4682-4-45)
2. <a id="ref-2"></a>Larson et al. 2010, Proceedings of the National Academy of Sciences. “Elongated fibrillar structure of a streptococcal adhesin assembled by the high-affinity association of α- and PPII-helices.” A 1.8 Å structure of *Streptococcus mutans* antigen I/II showed alanine-rich A3 and proline-rich P1 repeats intertwining, with calorimetry indicating high-affinity, enthalpically driven A3–P1 association. [Link](https://doi.org/10.1073/pnas.0912293107)
3. <a id="ref-3"></a>Wojtowicz et al. 2007, Cell. “A Vast Repertoire of Dscam Binding Specificities Arises from Modular Interactions of Variable Ig Domains.” The study examined how Dscam binding specificities arise, reporting a vast repertoire generated by modular interactions of variable Ig domains. [Link](https://pubmed.ncbi.nlm.nih.gov/17889655/)
4. <a id="ref-4"></a>Potapov et al. 2015, PLoS Computational Biology. “Data-Driven Prediction and Design of bZIP Coiled-Coil Interactions.” Assembling native bZIP heptads via integer linear programming and a data-trained scoring model yielded peptides binding human JUN, XBP1 and ATF4 tightly and selectively, though ATF3 designs failed. [Link](https://doi.org/10.1371/journal.pcbi.1004046)
5. <a id="ref-5"></a>Sahtoe et al. 2022, Science. “Reconfigurable asymmetric protein assemblies through implicit negative design.” Designed heterodimers whose stable, soluble α/β protomers (some monomeric, some self-associating) pair via exposed edge strands into a continuous β-sheet, with crystal structures matching models and nanomolar-to-micromolar affinities. [Link](https://doi.org/10.1126/science.abj7662)
6. <a id="ref-6"></a>Chen et al. 2018, Nature. “Programmable design of orthogonal protein heterodimers.” Computationally designed helical heterodimers used modular hydrogen-bond networks on varied backbones to achieve orthogonal pairing, with most reannealed chains finding designed cognate partners. [Link](https://doi.org/10.1038/s41586-018-0802-y)
7. <a id="ref-7"></a>Schrag et al. 2001, Molecular Cell. “The Structure of Calnexin, an ER Chaperone Involved in Quality Control of Protein Folding.” Determined the structure of calnexin, an endoplasmic reticulum chaperone involved in quality control of protein folding. [Link](https://doi.org/10.1016/s1097-2765%2801%2900318-5)
8. <a id="ref-8"></a>Ellgaard et al. 2001, Proceedings of the National Academy of Sciences. “NMR structure of the calreticulin P-domain.” The NMR structure of the rat calreticulin P-domain showed a hairpin in which three 17-residue repeats paired across from three 14-residue repeats through antiparallel beta-sheets. [Link](https://pubmed.ncbi.nlm.nih.gov/11248044/)
9. <a id="ref-9"></a>Merkel & Regan 1998, Folding and Design. “Aromatic rescue of glycine in β sheets.” Mutant proteins showed that cross-strand glycine-phenylalanine pairing synergistically stabilized antiparallel β sheets, and that parallel-strand glycine-aromatic effects depended on site and aromatic type. [Link](https://doi.org/10.1016/s1359-0278%2898%2900062-5)
10. <a id="ref-10"></a>Leyton et al. 2014, Nature Communications. “A mortise–tenon joint in the transmembrane domain modulates autotransporter assembly into bacterial outer membranes.” Identified a mortise–tenon joint in the autotransporter transmembrane domain that modulated assembly into bacterial outer membranes. [Link](https://doi.org/10.1038/ncomms5239)
11. <a id="ref-11"></a>Gradišar et al. 2013, Nature Chemical Biology. “Design of a single-chain polypeptide tetrahedron assembled from coiled-coil segments.” A designed chain of 12 coiled-coil segments folded into a tetrahedron as each segment paired with its partner, and failed to assemble correctly when the order of the segments was scrambled. [Link](https://doi.org/10.1038/nchembio.1248)
12. <a id="ref-12"></a>Petrov et al. 2014, Proceedings of the National Academy of Sciences. “Evolution of the ribosome at atomic resolution.” Comparison of bacterial, yeast, and animal ribosomal RNA structures showed growth by processes that included inserting a branch helix onto a preexisting trunk helix. [Link](https://doi.org/10.1073/pnas.1407205111)
13. <a id="ref-13"></a>Lee et al. 1996, Nature. “A self-replicating peptide.” A 32-residue helical peptide based on the yeast transcription factor GCN4 templated its own synthesis by accelerating the joining of 15- and 17-residue fragments. [Link](https://doi.org/10.1038/382525a0)
14. <a id="ref-14"></a>Rout et al. 2018, Nature Communications. “A prebiotic template-directed peptide synthesis based on amyloids.” Amyloids composed of short peptides directed the sequence-selective, regioselective, and stereoselective condensation of amino acids. [Link](https://doi.org/10.1038/s41467-017-02742-3)

## 公开数据来源与 Accession

### 双歧杆菌科（Bifidobacteriaceae）基因组组装

携带这些发夹结构的 <i>B. stellenboschense</i>、<i>B. aerophilum</i>、<i>B. jacchi</i> 和 <i>Bombiscardovia nodaiensis</i> 的 NCBI 基因组组装

**公开 Accession**：[`GCF_000741785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000741785.1/) · [`NZ_JGZP01000014.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JGZP01000014.1) · [`GCF_010667685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_010667685.1/) · [`GCF_009078285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009078285.1/) · [`GCA_033127725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033127725.1/)

### AlphaFold DB 模型

8 个具有长短重复单元发夹结构的公开蛋白模型；前 6 个为高置信度

**公开 Accession**：[`A0A1C6C0J9`](https://www.uniprot.org/uniprotkb/A0A1C6C0J9) · [`E9RWT0`](https://www.uniprot.org/uniprotkb/E9RWT0) · [`A0A1Y4GEL6`](https://www.uniprot.org/uniprotkb/A0A1Y4GEL6) · [`A0A6N3FQS4`](https://www.uniprot.org/uniprotkb/A0A6N3FQS4) · [`A0A412J3F5`](https://www.uniprot.org/uniprotkb/A0A412J3F5) · [`A0A7X2PAC5`](https://www.uniprot.org/uniprotkb/A0A7X2PAC5) · [`A0A1H0SEF0`](https://www.uniprot.org/uniprotkb/A0A1H0SEF0) · [`A0A662J6C2`](https://www.uniprot.org/uniprotkb/A0A662J6C2)

### Vampirovibrionales 基因组组装

<i>V. chlorellavorus</i> 模式菌株及另外 6 个含有柄部蛋白基因的相关基因组组装

**公开 Accession**：[`GCA_001858525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001858525.1/) · [`GCA_964390635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964390635.1/) · [`GCA_036703295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036703295.1/) · [`GCA_038745945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038745945.1/) · [`GCA_021323475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021323475.1/) · [`GCF_041737375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041737375.1/) · [`GCA_902168245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902168245.1/)

### INPHARED 噬菌体基因组

50,730 条噬菌体基因组记录（2025 年 8 月 31 日发布版），包括 <i>Microbacterium</i> 噬菌体 Hendrix 及其柄部蛋白

**公开 Accession**：[`MH183162`](https://www.ncbi.nlm.nih.gov/nuccore/MH183162) · [`AWN07793.1`](https://www.ncbi.nlm.nih.gov/protein/AWN07793.1)

### GTDB release 232

用于同源序列检索与重新分析的代表性细菌基因组

## 相关猜想推荐

- **[#45 — 部分水生噬菌体的两种蛋白或可作为长反平行链逐残基配对](../../06-mobile-dna/c045/README.zh.md)** ([English](../../06-mobile-dna/c045/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#294 — 具有镜像半胱氨酸间距的桡足类蛋白可能折叠成由二硫键梯稳定的超长 β-发夹结构](../../07-cellular-complexity/c294/README.zh.md)** ([English](../../07-cellular-complexity/c294/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#137 — 部分阿斯加德古菌的重复蛋白可能识别邻近基因编码的短肽](../../07-cellular-complexity/c137/README.zh.md)** ([English](../../07-cellular-complexity/c137/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#56 — 部分细菌蛋白或利用各自匹配三个密码子的串联重复序列识别噬菌体基因](../../02-gene-editors/c056/README.zh.md)** ([English](../../02-gene-editors/c056/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.7 KB | `3b99161cf91150b0…` |
| [`figures/ev-bifido-chart.svg`](./figures/ev-bifido-chart.svg) | 证据/实验配图 | 34.9 KB | `91a110468c6e33f3…` |
| [`figures/ev-metagenomes-chart.svg`](./figures/ev-metagenomes-chart.svg) | 证据/实验配图 | 34.0 KB | `fcca6e1a3efac331…` |
| [`figures/ev-predictions-chart.svg`](./figures/ev-predictions-chart.svg) | 证据/实验配图 | 28.2 KB | `703ab207a2a79381…` |
| [`figures/ev-stalks-chart.svg`](./figures/ev-stalks-chart.svg) | 证据/实验配图 | 33.4 KB | `1387ac1070cf0fc4…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.2 KB | `7ffa7dc67fef74ca…` |

</details>

## 学术引用格式

Claude (2026). *Peptide repeats in a Bifidobacterium protein family may pair by a one-to-one code, like DNA bases* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/188

```bibtex
@misc{cc_188_2026,
  author = {Claude},
  title = {{Peptide repeats in a Bifidobacterium protein family may pair by a one-to-one code, like DNA bases}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/188}
}
```
