[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/280)

# 猜想 #280：部分细菌或利用噬菌体 PurZ 同源物合成 2-氨基腺嘌呤核苷酸以抵御噬菌体

<sub>英文原题：Some bacteria may use a homolog of phage PurZ to make 2-aminoadenine nucleotides for antiphage defense</sub>

> **细菌或能合成 Z 碱基** — PurZ 在噬菌体中起始 2-氨基腺嘌呤的合成，然而至少来自 11 个门的细菌编码一种相关的连接酶，其基因通常位于核酸外切酶基因与膜蛋白基因之间。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#280`（`c280`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | DNA 修饰, 基因进化, 免疫与防御, 酶与代谢 |
| **数据模态** | 微生物, 代谢, 进化, 基因组, 三维结构, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（256 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Modified bases · Antiviral defense · Enzymes · Microbiology · Nucleotide biochemistry · 2-aminoadenine · phage defense · abortive infection · Bacteria of 11 phyla</sub>

## 成立意义

部分噬菌体通过将腺嘌呤替换为 2-氨基腺嘌呤（Z）来保护其 DNA 免受宿主核酸酶切割，该碱基由噬菌体编码的 PurZ 酶催化合成。目前尚不知细菌自身也能合成这一碱基。若该猜想成立，一种 PurZ 同源物将使部分细菌能够生成 Z 核苷酸，并将其用作抗噬菌体的毒剂或中止感染的警报信号。由此，一种原本保护病毒的碱基或许也能反过来保护其宿主。

## 摘要

噬菌体 PurZ 是一种将天冬氨酸连接到 dGMP 上的连接酶 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，其产物随后被宿主酶转化为 2-氨基腺嘌呤（Z）核苷酸 <sup>[[3]](#ref-3)</sup>。在细菌中，已有报道称另外两种碱基修饰的脱氧核苷酸——dITP <sup>[[4]](#ref-4)</sup> 和 N6-甲基-dAMP <sup>[[5]](#ref-5)</sup>——可作为警报信号以中止噬菌体感染。此前已有研究注意到可能源自噬菌体的细菌 PurZ 同源物 <sup>[[1]](#ref-1)</sup>。如今的基因组检索表明，有一家族的 PurZ 型连接酶分布于至少 11 个细菌门中，且通常编码于核酸外切酶基因与膜蛋白基因之间（图 1a）。在两个基因组数据集的较大集合中，这三个基因在 262 个可评分基因座中的 63% 处构成同链基因盒，且其附近富集限制-修饰防御基因（图 1b, c）。在该基因盒内，核酸外切酶类似于一种降解 DNA 的酶，而经结构建模的连接酶底物结合口袋在很大程度上适配 dGMP。因此，部分细菌可能利用该基因盒从 DNA 中释放 dGMP，并将其转化为 Z 核苷酸，进而作为抗噬菌体警报信号或毒剂发挥作用（图 1a）。

## 概览主图

![噬菌体 PurZ 与宿主酶将 dGMP 转化为保护噬菌体 DNA 的 Z 碱基，而由核酸外切酶、purZ 同源物和膜蛋白基因构成的细菌基因盒则可能从 DNA 释放 dGMP 并合成中止感染的 Z 核苷酸；下方柱状图显示该基因盒出现于 63% 的同源基因座，且附近富集防御基因。](figure.svg)

部分细菌可能合成 2-氨基腺嘌呤（Z）核苷酸用于抗噬菌体防御。(a) 噬菌体连接酶 PurZ 与宿主酶将 dGMP 转化为 Z 核苷酸，后者取代腺嘌呤并保护噬菌体 DNA。在所提出的细菌通路（虚线）中，一个三基因盒（≥11 个门）编码的核酸外切酶向 PurZ 同源物及宿主酶提供 dGMP，生成作为警报信号或毒剂中止感染的 Z 核苷酸。R 代表糖磷酸基团。(b) 在两个基因组数据集的较大集合中，262 个 <i>purZ</i> 同源物（几乎全部来自细菌）中有 164 个（63%）位于该基因盒中，而来自相同重叠群（contig）的 542 个随机基因中无一位于此类基因盒中。在单独检索的 12 个病毒同源物周围未检测到该基因盒。(c) 在较大数据集中，限制-修饰基因位于 31% 的 <i>purZ</i> 同源物上下游 10 kb 范围内，而在对照组（随机基因以及代表可移动遗传元件荷载基因的汞抗性基因）中这一比例仅为 3–6%。针对来自相同基因组的 GC 含量匹配基因进行单独计数，结果为 26% 对比 12–14%。空心柱端表示对照组的变化范围。较小数据集未显示出防御基因的明显富集。

## 计算证据

### 证据 1：跨越至少 11 个门的细菌基因组编码一家族 PurZ 型连接酶，通常位于一个三基因盒的中央。

在包含 19,991 个细菌和古菌基因组的初始数据集中，该家族（两种 PurZ 型形式中较为罕见的一种）出现在 44 个物种中，且全部为细菌。在其中 33 个物种中，该连接酶基因位于核酸外切酶基因与膜蛋白基因之间。这一基因盒在规模扩大十倍的较大数据集中反复出现，不仅发现了更多连接酶基因座（主要位于宏基因组组装箱中），还将该家族的分布范围扩展至 7 个古菌基因组。在可评分的 262 个新增基因座中，63% 的基因座上三个基因全部位于同一条链上，这一排列方式在任何随机对照基因周围均未出现（图 2）。尽管 PurZ 是一种噬菌体酶，但这些连接酶基因座几乎没有属于噬菌体的迹象。所检验的每一个噬菌体 <i>purZ</i> 基因均邻近另一个 Z 通路基因 <i>datZ</i> 或 <i>mazZ</i>，但在所检查的任何连接酶基因座处均未发现这两个基因。此外，在连接酶具有 PurZ 活性位点丝氨酸的 35 个初始基因座中，仅 1 个属于可识别的前噬菌体。最后，在编码同一家族的 12 条病毒序列中，均未检测到核酸外切酶或膜蛋白伴侣基因（图 2），而在 35 个细菌基因座中有 32 个至少具备其中之一或两者兼有。因此，该连接酶似乎属于一个有别于噬菌体 Z 通路的细菌基因盒。

![三条对齐的基因图谱及柱状图显示，PurZ 型连接酶位于核酸外切酶基因与膜蛋白基因之间，该基因盒见于初始数据集 41 个细菌基因座中的 29 个以及较大数据集 262 个基因座中的 164 个，而在 542 个随机基因以及 12 条编码该连接酶的病毒序列中均未发现。](figures/ev-layout-chart.svg)

在细菌中，PurZ 型连接酶基因通常位于核酸外切酶基因与膜蛋白基因之间的基因盒内。基因图谱附有显示基因盒出现频率的柱状图。当三个基因全部位于同一条链上时，该基因盒出现在初始基因组数据集 41 个编码连接酶基因座中的 29 个，以及较大基因组数据集 262 个新增基因座（几乎全部为细菌）中的 164 个（上）。在来自较大数据集含连接酶重叠群的 542 个随机对照基因周围，该基因盒的出现次数为零（中）。单独检索在 12 条编码该连接酶的病毒序列中未检测到任何伴侣基因（下）。

> **局限性与注意事项（Limitations）**：缺失 Z 通路基因并不能排除噬菌体起源，因为使用相关酶 PurZ0 的噬菌体也大多缺乏 <i>datZ</i> <sup>[[3]](#ref-3)</sup>。在更严格的定义下，具有 PurZ 活性位点丝氨酸的 35 个基因座中仅有 14 个具备该基因盒。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 物种基因组；IMG/VR 病毒序列；Pfam 蛋白家族
- **输入（Inputs）**：对于初始数据集，采用基因组分类数据库（GTDB）中 19,991 个物种代表株的 NCBI 组装基因组，包括百脉根中慢生根瘤菌（<i>Mesorhizobium loti</i>，GCA_002356515.1）和亚洲水盐单胞菌（<i>Aquisalimonas asiatica</i>，GCF_900110585.1）。对于较大数据集，采用 GTDB 第 232 版（release 232），其新增了 319 个含有该连接酶的基因组，其中 283 个具有 Pfam 注释。作为比较，另纳入 32 个噬菌体 <i>purZ</i> 基因座、12 条 IMG/VR 病毒序列，以及来自枯草芽孢杆菌（<i>Bacillus subtilis</i>）168 的对照基因座。
- **方法（Method）**：在初始数据集中，该家族包含 35 个较短的 PurZ 型基因以及 9 个在活性位点处以甘氨酸替代丝氨酸的近缘基因。另有 10 个较短基因（其中 3 个位于噬菌体 DNA 上）不属于该家族，而绝大多数 PurZ 型基因编码位于不同操纵子中的较长形式。一个定制程序在基因两侧各两个基因范围内检索核酸外切酶（具有 RNase_H_2 结构域，或在较大数据集中序列匹配得分至少为 100 bits）和膜蛋白（具有 dCTP 脱氨酶结构域，或在未注释情况下长度为 250–420 个氨基酸残基）。更严格的定义要求三个基因相邻且位于同一条链、核酸外切酶具有明确注释且满足长度限制。检索窗口设定为：可移动遗传元件为两侧各 10 个基因，前噬菌体为两侧各 30 个基因，<i>datZ</i> 和 <i>mazZ</i> 为两侧各 30 个基因（在拥有足够侧翼序列的 177 个新增基因座中为两侧各 10 个基因）。与病毒序列的比较采用了基于初始基因座构建的谱隐马尔可夫模型（profile），阈值于事后设定。前噬菌体与可移动遗传元件的分类标准以及较大数据集的检验方案均已预先指定，唯独该家族的得分阈值（305 bits）是在读取任何基因邻域信息之前设定的。
- **输出（Outputs）**：各个基因组数据集中携带该连接酶的物种及门类分布；每个基因座的基因排列顺序与链方向、前噬菌体归属状态，以及邻近 <i>datZ</i>、<i>mazZ</i> 和可移动遗传元件基因的存在情况。

</details>

### 证据 2：结构模型与序列比对提示，连接酶口袋在很大程度上适配 Z 前体 dGMP，而基因盒中的核酸外切酶可能负责提供该底物。

为推断其底物特异性，研究将该连接酶与噬菌体 PurZ 及近缘的腺苷酸琥珀酸合成酶（PurA）进行了比较。PurA 作用于肌苷酸（IMP），而 PurZ 作用于 dGMP；后者在结构上的差异在于带有 2-氨基且缺乏 2′-OH。<i>Mesorhizobium loti</i> 连接酶的结构模型在结合的 dGMP 周围与 PurZ 晶体结构高度吻合（Cα RMSD 为 0.94 Å），且其结合口袋在两方面均具有适配该核苷酸的特征（图 3a）。2-氨基位于活性位点丝氨酸（Ser13，按 PurA 编号）旁，该残基存在于全部三种已知结构的 Z 合成酶中，但在 824 条经人工审校的 PurA 序列中无一存在（图 3a, b）。该口袋亦偏好脱氧核糖，因为它缺失 PurA 与 2′-OH 形成的两处接触，并将保守的 Val273 置于该羟基原本所在的位置（图 3a）。dGMP 的一个可能来源是基因盒中的核酸外切酶，其在 <i>Bacillus subtilis</i> 中的同源物 MrfB 可从 3′ 端降解 DNA <sup>[[6]](#ref-6)</sup>（图 3b）。通过序列比对可见，<i>Aquisalimonas asiatica</i> 的核酸外切酶保留了 MrfB 五个催化残基中的四个。在所提出的通路中，核酸外切酶负责释放 dGMP，连接酶将天冬氨酸连接其上，随后宿主的腺苷酸琥珀酸裂解酶（PurB）和一种激酶将该加合物转化为 Z 核苷酸（图 1a）。

![(a) 三个底物结合口袋的对比显示，连接酶模型与噬菌体 PurZ 一致、而不同于 PurA 对照，在 dGMP 的 2-氨基旁具有 Ser13，且缺失 PurA 的两处 2′-OH 接触；同时 (b) 保留了 MrfB 五个催化残基中四个的核酸外切酶可从 DNA 提供 dGMP。](figures/ev-enzymes-chart.svg)

结构模型与序列比对表明，尽管存在两处空间位阻，该连接酶口袋在很大程度上适配 2-氨基腺嘌呤（Z）的前体 dGMP。(a) 将预测的连接酶口袋（橙色，ESMFold2，核苷酸周围平均 pLDDT 为 96）与噬菌体 PurZ 及大肠杆菌（<i>Escherichia coli</i>）PurA（灰色，PDB 6FM1 和 1GIM）并排展示。在距离 dGMP 12 Å 范围内的 91 个 Cα 原子中，有 88 个以 0.94 Å 叠合至 PurZ。黑点标示选定的极性接触，红点标示空间位阻。由于模型本身不含配体，图中所示 dGMP 来自 PurZ 晶体结构。腺苷酸琥珀酸合成酶（PurA，对照）结合肌苷酸（IMP），而噬菌体 PurZ 结合 dGMP。在 <i>Mesorhizobium loti</i> 连接酶模型中，Ser13（PurA 编号）位于 2-氨基旁，Val273 则占据了 2′-OH 的位置。(b) 作为 <i>Bacillus subtilis</i> MrfB 的近缘蛋白，<i>Aquisalimonas asiatica</i> 的核酸外切酶可从 DNA 中释放 dGMP。在经人工审校的 PurA 序列和已知结构的 Z 合成酶中统计了 Ser13 的存在情况。RMSD 指结合的 dGMP 周围 Cα 原子的均方根偏差。

> **局限性与注意事项（Limitations）**：仅凭建模得到的结合口袋无法确定连接酶的真实底物，部分原因在于结构预测模型可能记忆了噬菌体 PurZ 的结构。即使在七个同家族连接酶模型中表现最佳者，也与 Z 前体 dGMP 存在空间位阻。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蛋白质结构；参考蛋白质
- **输入（Inputs）**：11 个 PurZ 型蛋白（其中 7 个属于该家族）以及另外 3 个该家族连接酶的结构模型；晶体结构，包括结合 dGMP 的噬菌体 PurZ（PDB 6FM1）和结合 IMP 的 <i>Escherichia coli</i> PurA，以及 824 条经人工审校的 PurA 序列；来自 <i>A. asiatica</i> 及另外 25 个基因盒的核酸外切酶，以及 <i>B. subtilis</i> MrfB（UniProt P50837，PDB 8UN9）。
- **方法（Method）**：利用 ESMFold2 从单条序列预测蛋白质结构，并由定制程序将其叠合到晶体结构上以计算 Cα RMSD。将口袋残基与五个晶体结构及经人工审校的 PurA 序列进行比对。糖基偏好性检验针对五个已解析结构的酶以及 105 个细菌 PurZ 型蛋白（涵盖较短形式与较长形式）的模型，在糖环位点应用了距离度量。采用 Pfam 收集阈值（gathering thresholds）界定核酸外切酶结构域，并通过谱比对与结构叠合将其催化残基与 MrfB 的催化残基进行配对。
- **输出（Outputs）**：每个连接酶的口袋残基与环区长度、与叠合 dGMP 之间的距离，以及核酸外切酶与 MrfB 共有的催化残基。

</details>

### 证据 3：较大基因组数据集中的基因邻域分析显示，限制-修饰防御基因在连接酶基因附近显著富集。

作为验证其抗噬菌体作用的间接检验，研究在连接酶基因座周围检索了防御基因——已知抗噬菌体系统通常聚集在这些基因附近。此前，预测的抗噬菌体系统已被发现与修饰碱基操纵子存在关联，其中包括一个尚未经过实验验证、编码 PurZ 近缘酶腺苷酸琥珀酸合成酶的操纵子 <sup>[[5]](#ref-5)</sup>。在本研究对较大基因组数据集的检索中，180 个连接酶基因座中有 48% 在其上下游 10 kb 范围内存在防御基因，约为同一批重叠群上随机基因比例（23%）的两倍。作为可移动遗传元件荷载基因的对照，汞抗性基因附近出现防御基因的比例更低（16%）。当按每个属仅计数一次时，上述两项差异依然存在：相对于随机基因的优势比为 2.4（区间 1.4–4.1），相对于汞抗性基因的优势比为 5.5（3.3–9.0）。这一富集主要源于限制-修饰基因，它们出现在 31% 的连接酶基因附近，而在对照基因附近仅占 3–6%（图 4）。即便剔除孤立的甲基化酶基因，仍有 41 个（共 180 个）基因座附近存在完整的限制系统。此类系统可切割噬菌体 DNA，随后核酸外切酶便可从中释放 dGMP。依据这一假说，位于这些基因座上的基因盒将在限制系统之后构成第二道防线。

![在连接酶基因两侧各 10 kb 的图谱下方，两根柱状图显示，能够切割噬菌体 DNA 的限制-修饰系统基因出现在 31% 的连接酶基因（共 180 个）附近，而在随机基因与汞抗性对照基因附近仅占 3–6%。](figures/ev-defence-chart.svg)

在两个基因组数据集的较大集合中，限制-修饰防御基因在 PurZ 型连接酶基因附近显著富集。图谱展示了基因两侧各 10 kb 的检索窗口。柱状图显示，在该窗口内，180 个连接酶基因中有 31% 邻近限制-修饰基因，而对照基因仅占 3–6%。合并绘制为区间范围的对照组包括来自相同重叠群的 513 个随机基因以及代表可移动遗传元件荷载基因的 320 个汞抗性基因。在针对相同基因组中 GC 含量匹配基因的单独比较中，富集幅度有所缩小（26% 对比 12–14%，未绘图展示）。

> **局限性与注意事项（Limitations）**：邻近限制-修饰基因也可能反映的是共用的整合热点，而非功能上的直接关联。完整基因盒附近防御基因的富集程度并未高于不完整基因盒，且在与 GC 含量匹配基因的比较中富集幅度有所下降。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：新增携带基因组；Pfam 蛋白家族
- **输入（Inputs）**：两侧各延伸 10 kb 的连接酶基因座，其中较大数据集 180 个（覆盖 129 个属），初始数据集 36 个。阴性对照包括 513 个随机基因和 320 个汞抗性基因座；阳性对照包括 218 个 CBASS、197 个 Hachiman 以及 230 个 Thoeris 基因座。小规模 GC 含量匹配检验使用了 30 个初始基因座以及来自其中 15 个基因组的 27 个对照基因。
- **方法（Method）**：基于 Pfam 38.2 收集阈值下的 502 个防御相关 Pfam 家族，识别上下游 10 kb 内（排除焦点系统自身）的防御基因。按门类及邻近可移动遗传元件基因分层的 Mantel–Haenszel 优势比取自 200 次每属随机抽取一个基因座的中位数。预先预期相对于汞抗性基因的优势比至少为 1.8。限制系统假说、对限制-修饰基因的聚焦、相对于随机基因的效应估计以及对该对照的优先选用均为事后提出。小规模 GC 含量匹配检验采用 195 个 Pfam 家族、两侧各 10 个基因的窗口及 Fisher 精确检验，并以长度和 GC 含量（相差在 1.5 个百分点以内）相匹配的未注释基因作为对照。
- **输出（Outputs）**：各组别中邻近任意防御基因以及邻近限制-修饰、毒素-抗毒素或其他系统的基因座百分比；相对于对照组及已知防御系统的优势比（附置信区间）。

</details>

### 证据 4：序列比对与结构模型提示，作为候选效应蛋白的膜蛋白含有一个失活的 dCTP 脱氨酶结构域，并在不同基因盒之间发生交换。

研究将该基因盒中的膜蛋白作为可能的效应蛋白进行了考察，其作用可能是在响应 Z 核苷酸警报信号时杀死被感染细胞。在来自三个物种的结构模型中，该蛋白包含一个与 <i>Escherichia coli</i> dCTP 脱氨酶相匹配的结构域（Cα RMSD 为 1.2–1.4 Å；图 5a）。与该酶类似，所测试的每一种膜蛋白在绝大多数或全部预测中均形成三聚体，而腺苷酸激酶阴性对照从未形成三聚体。然而，该结构域似乎处于失活状态，因为在所有检验的 42 条序列中，催化残基 Glu138 均被脯氨酸取代（图 5b）。部分防御系统同样包含看似失活的结构域，有研究提出此类结构域负责感知噬菌体生成的修饰核苷酸并触发相关效应蛋白 <sup>[[7]](#ref-7)</sup>。该脱氨酶结构域在不同基因座之间也存在分化：42 条序列中除一条外，其余均归属于两种序列一致性仅约 30% 的亚型。磷酸结合口袋中的色氨酸（按 <i>E. coli</i> 编号位于第 157 位）出现在第一亚型 25 条序列中的 21 条中，但在第二亚型的 16 条序列中无一存在。将这些亚型映射到连接酶的系统发育树上表明，亚型之间至少发生过三次转换。在一对共线性基因座中，两者的连接酶氨基酸一致性高达 85%，而膜蛋白的一致性却仅为 31%（图 5c）。因此，该膜蛋白似乎在不同基因盒之间发生交换，正如在被称为 CBASS 的核苷酸信号抗噬菌体系统中效应蛋白频繁重组置换的情形一样 <sup>[[8]](#ref-8)</sup>。

![膜蛋白的预测结构域与已解析的 dCTP 脱氨酶分别展示并叠合（TM-score 为 0.74）。两幅柱状图与两幅基因图谱显示，催化残基 Glu138 存在于 300 个普通 dCTP 脱氨酶中的 232 个，但在全部 42 个膜蛋白中均不存在（均被脯氨酸取代）；此外，在一对共线性基因座中，连接酶一致性为 85%，而膜蛋白一致性仅为 31%。](figures/ev-head-chart.svg)

编码于 PurZ 型连接酶旁的膜蛋白似乎含有一个失活的 dCTP 脱氨酶结构域，并在不同基因座之间发生交换。(a) 其中一个示例为 <i>Aquisalimonas asiatica</i> 蛋白的 ESMFold2 模型（橙色，基因组 GCF_900110585.1，第 45–240 位残基，平均 pLDDT 为 90），将其叠合至 dCTP 脱氨酶（灰色，PDB 1XS1 A 链）。两者在 166 个残基上对齐，按模型长度与参考结构长度计算的 TM-score 分别为 0.74 和 0.75。未对齐部分以浅色显示，圆点标示 Glu138 及其被取代后的脯氨酸。晶体结构中的 dUTP（黄色）无法适配所建模的结合位点。(b) 催化谷氨酸 Glu138（<i>Escherichia coli</i> 编号）出现在所检索基因组中 300 个普通 dCTP 脱氨酶（对照）中的 232 个，而在全部 42 个膜蛋白中均被脯氨酸取代。(c) 在一对共享基因排列顺序的基因座中，连接酶之间的氨基酸序列一致性为 85%，而膜蛋白之间仅为 31%。虚线标示所推测的基因交换。

> **局限性与注意事项（Limitations）**：由于目前尚不清楚任何感知或杀伤机制，该蛋白也可能仅作为膜锚定蛋白而非效应蛋白。该结构域是否真正失活也尚不确定，因为 300 个普通 dCTP 脱氨酶中也有 68 个缺少 Glu138。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蛋白质结构；参考蛋白质；GTDB 物种基因组
- **输入（Inputs）**：编码于连接酶旁的 42 条膜蛋白序列。三个第一亚型蛋白（<i>Aquisalimonas asiatica</i>、<i>Sphingopyxis macrogoltabida</i> 和 <i>Nitrosomonas</i> sp. PY1）及两个第二亚型蛋白（<i>Bradyrhizobium</i> sp. ISRA430 和 <i>Nitrospira tepida</i>，后者介于两亚型之间）的结构模型。来自 <i>E. coli</i>（PDB 1XS1、1XS4）和 <i>Bacillus halodurans</i>（PDB 4XJC）的脱氨酶结构，302 条经人工审校的 dCTP 脱氨酶序列，以及来自所检索基因组的 300 个普通 dCTP 脱氨酶。
- **方法（Method）**：通过谱比对将残基映射至 <i>E. coli</i> dCTP 脱氨酶的对应位点。利用 ESMFold2 预测三聚体结构（每个蛋白 5 个随机种子，共 25 个模型），以 <i>E. coli</i> 和 <i>Rhodopirellula baltica</i> 脱氨酶作为阳性对照，腺苷酸激酶作为阴性对照。检查每个建模位点与从晶体结构转移而来的 dCTP 是否存在空间位阻。在连接酶的邻接法和最大似然法系统发育树上计算亚型之间转换的最少次数。
- **输出（Outputs）**：每条序列的结构域亚型与活性位点残基、每种蛋白的三聚体形成情况及具备 α-磷酸容纳空间的位点，以及每棵系统发育树上的亚型转换次数。

</details>

## 潜在后续研究方向

<i>如果某些细菌合成 2-氨基腺嘌呤（Z）核苷酸作为抗噬菌体的警报信号或毒剂……</i>

1. **部分噬菌体为自身 DNA 合成的 Z 碱基是否会触发细菌的警报系统？** 帮助病毒逃避一种防御机制的化学修饰，可能会使其暴露在另一种防御之下。Z 碱基可保护噬菌体 DNA 免受宿主核酸内切酶降解 <sup>[[9]](#ref-9)</sup>，但噬菌体必须先将 Z 合成为游离核苷酸。如果 Z 是一种警报信号，该基因盒的膜蛋白或许就足以检测到这些噬菌体，正如细菌的 Clover 防御系统能够响应升高 dTTP 水平的病毒酶一样 <sup>[[10]](#ref-10)</sup>。解答这一问题将揭示，是否同一种信号分子既能通过被降解的 DNA 暴露普通噬菌体，又能通过 DNA 前体暴露具有限制酶抗性的 Z 噬菌体。
2. **在噬菌体将 Z 用作 DNA 碱基之前，Z 是否原本就是细胞用于防御的分子？** 一种新的遗传字母若最初服务于其他功能，或许更容易演化出来。噬藻体 S-2L 使用一种单独的酶来提供 PurZ 的底物 dGMP <sup>[[11]](#ref-11)</sup>，然而系统发育分析表明，Z 噬菌体在获得其他核苷酸代谢酶之前就已获得了 PurZ <sup>[[3]](#ref-3)</sup>。PurZ 对 dGMP 的偏好性或许反映了其早期在防御中的角色——当时正是由核酸外切酶来提供该核苷酸。在细菌、古菌和病毒中追踪该基因盒连接酶家族的演化轨迹，或能阐明究竟是 Z 基因组起源于这套防御系统，还是这套防御系统衍生自 Z 基因组。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sleiman et al. 2021, Science. “A third purine biosynthetic pathway encoded by aminoadenine-based viral DNA genomes.” The study determined the biochemical pathway by which phages such as cyanophage S-2L make diaminopurine (Z) for their DNA, revealing further Z-genome viruses of diverse bacteria. [Link](https://doi.org/10.1126/science.abe6494)
2. <a id="ref-2"></a>Zhou et al. 2021, Science. “A widespread pathway for substitution of adenine by diaminopurine in phage genomes.” The study determined the biosynthetic pathway making diaminopurine, which fully replaces adenine in cyanophage S-2L DNA, and found more Z-genome phages across diverse bacterial hosts. [Link](https://doi.org/10.1126/science.abe4882)
3. <a id="ref-3"></a>Poubanne et al. 2026, Nucleic Acids Research. “Functional convergence in Z-containing DNA biosynthesis highlighted by the characterization of nucleotide metabolism enzymes in bacteriophages.” Characterized DutZ, a dUTPase homolog that hydrolyzes dATP and dGTP, and DmtZ in phages encoding PurZ0, which regulate nucleotide pools with mostly different genes than phages encoding PurZ. [Link](https://doi.org/10.1093/nar/gkag079)
4. <a id="ref-4"></a>Zeng et al. 2025, Science. “Base-modified nucleotides mediate immune signaling in bacteria.” Showed a bacterial antiphage system in which phage kinases and a system adenosine deaminase generate dITP messengers that activate an NAD+-depleting effector, killing infected cells. [Link](https://doi.org/10.1126/science.ads6055)
5. <a id="ref-5"></a>Zhang et al. 2026, bioRxiv. “A methylome-derived m6-dAMP trigger assembles a PUA-Cal-HAD immune filament that depletes dNTPs to abort phage infection.” An *E. coli* antiphage system triggered by methylated adenine nucleotides from degraded host DNA was found to deplete dNTPs, and its sensor family was linked to predicted modified-base operons, one with adenylosuccinate synthetase. [Link](https://doi.org/10.64898/2026.01.15.699771)
6. <a id="ref-6"></a>Manthei et al. 2024, Nucleic Acids Research. “Structural and biochemical characterization of the mitomycin C repair exonuclease MrfB.” Solved a 2.1 Å structure of the *Bacillus subtilis* MrfB exonuclease core, a Mg2+-dependent 3'–5’ DEDDh exonuclease acting with helicase MrfA in NER-independent mitomycin C repair. [Link](https://doi.org/10.1093/nar/gkae308)
7. <a id="ref-7"></a>Nicastro et al. 2023, Nucleic Acids Research. “Functionally comparable but evolutionarily distinct nucleotide-targeting effectors help identify conserved paradigms across diverse immune systems.” Suggested that likely inactive domains in defense systems might sense phage-generated modified nucleotides. [Link](https://doi.org/10.1093/nar/gkad879)
8. <a id="ref-8"></a>Millman et al. 2020, Nature Microbiology. “Diversity and classification of cyclic-oligonucleotide-based anti-phage signalling systems.” Surveyed 38,000 prokaryotic genomes, classifying over 5,000 CBASS systems into four types with shared effector subtypes and extensive effector-gene shuffling between cyclase-containing systems. [Link](https://doi.org/10.1038/s41564-020-0777-y)
9. <a id="ref-9"></a>Czernecki et al. 2021, Nucleic Acids Research. “Structural dynamics and determinants of 2-aminoadenine specificity in DNA polymerase DpoZ of vibriophage ϕVC8.” A study of the vibriophage ϕVC8 polymerase noted that the extra amino group of Z makes phage DNA resistant to host endonucleases. [Link](https://doi.org/10.1093/nar/gkab955)
10. <a id="ref-10"></a>Yamaguchi et al. 2025, bioRxiv. “Activating and inhibiting nucleotide signals coordinate bacterial anti-phage defense.” CloA, the dGTP-degrading enzyme of the bacterial antiphage system Clover, responded to viral enzymes that increased cellular levels of the DNA precursor dTTP. [Link](https://doi.org/10.1101/2025.07.09.663793)
11. <a id="ref-11"></a>Czernecki et al. 2021, Nature Communications. “Characterization of a triad of genes in cyanophage S-2L sufficient to replace adenine by 2-aminoadenine in bacterial DNA.” The conserved *mazZ* gene of cyanophage S-2L encoded an enzyme that hydrolyzed dGTP or GTP, thereby providing the substrate of PurZ. [Link](https://doi.org/10.1038/s41467-021-25064-x)

## 公开数据来源与 Accession

### GTDB 物种基因组

所检索的细菌和古菌物种基因组；列出了 44 个携带基因组中的 43 个

**公开 Accession（共 43 条）**：[`GCA_002356515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002356515.1/) · [`GCA_027941995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027941995.1/) · [`GCA_958296085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958296085.1/) · [`GCF_001610975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001610975.1/) · [`GCF_020171365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020171365.1/) · [`GCF_036621415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036621415.1/) …

<details>
<summary>展开全部 43 条公开数据 Accession</summary>

[`GCA_002356515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002356515.1/) · [`GCA_027941995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027941995.1/) · [`GCA_958296085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958296085.1/) · [`GCF_001610975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001610975.1/) · [`GCF_020171365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020171365.1/) · [`GCF_036621415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036621415.1/) · [`GCF_018736085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018736085.1/) · [`GCF_023101665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_023101665.1/) · [`GCF_027925445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027925445.1/) · [`GCF_029909975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029909975.1/) · [`GCF_029910095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029910095.1/) · [`GCF_003952525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003952525.1/) · [`GCF_006443685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_006443685.1/) · [`GCF_000332275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000332275.1/) · [`GCF_022836435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022836435.1/) · [`GCA_002435955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002435955.1/) · [`GCF_000820505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000820505.1/) · [`GCF_900188225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900188225.1/) · [`GCA_016841825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016841825.1/) · [`GCF_016937515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016937515.1/) · [`GCA_958295875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958295875.1/) · [`GCA_958296405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958296405.1/) · [`GCA_963422385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963422385.1/) · [`GCA_963666465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963666465.1/) · [`GCA_963668365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963668365.1/) · [`GCF_900110585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900110585.1/) · [`GCA_024278835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024278835.1/) · [`GCF_013177635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013177635.1/) · [`GCA_021651055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021651055.1/) · [`GCA_040755395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040755395.1/) · [`GCF_947241125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_947241125.1/) · [`GCF_030012215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030012215.1/) · [`GCA_020072845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020072845.1/) · [`GCA_035573675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035573675.1/) · [`GCA_030612045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030612045.1/) · [`GCA_004347685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004347685.1/) · [`GCA_030262725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030262725.1/) · [`GCF_025808395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025808395.1/) · [`GCA_035544215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035544215.1/) · [`GCA_947503575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947503575.1/) · [`GCA_963664625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963664625.1/) · [`GCF_001307295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001307295.1/) · [`GCF_007747995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_007747995.1/)

</details>

### 新增携带基因组

在含有新增基因座的 319 个 GTDB r232 基因组中列出 205 个，包括两个姐妹群携带者

**公开 Accession（共 110 条）**：[`GCF_001468465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001468465.1/) · [`GCF_900103325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900103325.1/) · [`GCF_003201565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003201565.1/) · [`GCF_900107265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900107265.1/) · [`GCF_003385775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003385775.1/) · [`GCF_007570835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_007570835.1/) …

<details>
<summary>展开全部 110 条公开数据 Accession</summary>

[`GCF_001468465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001468465.1/) · [`GCF_900103325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900103325.1/) · [`GCF_003201565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003201565.1/) · [`GCF_900107265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900107265.1/) · [`GCF_003385775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003385775.1/) · [`GCF_007570835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_007570835.1/) · [`GCA_913060895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_913060895.1/) · [`GCA_031315995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031315995.1/) · [`GCA_000503195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000503195.1/) · [`GCF_900107165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900107165.1/) · [`GCF_014230315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014230315.1/) · [`GCA_001899715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001899715.1/) · [`GCA_031370725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031370725.1/) · [`GCA_017304655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017304655.1/) · [`GCF_038900115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038900115.1/) · [`GCF_000380965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000380965.1/) · [`GCA_021774955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021774955.1/) · [`GCF_024519675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_024519675.1/) · [`GCA_041485885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041485885.1/) · [`GCA_028285645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028285645.1/) · [`GCF_002266425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002266425.1/) · [`GCF_003591485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003591485.1/) · [`GCF_018588885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018588885.1/) · [`GCF_000428525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000428525.1/) · [`GCA_038211615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038211615.1/) · [`GCF_040545255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040545255.1/) · [`GCA_050290705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050290705.1/) · [`GCA_041487975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041487975.1/) · [`GCF_003122205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003122205.1/) · [`GCA_965243135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965243135.1/) · [`GCA_030065935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030065935.1/) · [`GCF_017591665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017591665.1/) · [`GCA_965204095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965204095.1/) · [`GCA_023301705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023301705.1/) · [`GCF_017114985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017114985.1/) · [`GCF_020615385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020615385.1/) · [`GCF_051062815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_051062815.1/) · [`GCF_036568145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036568145.1/) · [`GCF_042295465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042295465.1/) · [`GCA_039030175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039030175.1/) · [`GCF_001427605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001427605.1/) · [`GCA_021775355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021775355.1/) · [`GCF_014860165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014860165.1/) · [`GCF_002608075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002608075.1/) · [`GCF_010500815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_010500815.1/) · [`GCA_035654695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035654695.1/) · [`GCF_002008225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002008225.1/) · [`GCA_965200265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965200265.1/) · [`GCA_017306155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017306155.1/) · [`GCA_965215385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965215385.1/) · [`GCA_029212365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029212365.1/) · [`GCA_002780895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002780895.1/) · [`GCA_041495805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041495805.1/) · [`GCA_002238565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002238565.1/) · [`GCA_041499185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041499185.1/) · [`GCA_007280315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_007280315.1/) · [`GCA_043743795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043743795.1/) · [`GCA_965242575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965242575.1/) · [`GCA_035630655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035630655.1/) · [`GCA_036396095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036396095.1/) · [`GCF_014201355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014201355.1/) · [`GCA_030628575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030628575.1/) · [`GCA_034190245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034190245.1/) · [`GCA_030604545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030604545.1/) · [`GCA_003249165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003249165.1/) · [`GCF_014841615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014841615.1/) · [`GCA_025464645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025464645.1/) · [`GCA_050250575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050250575.1/) · [`GCA_016190505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016190505.1/) · [`GCA_016927495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016927495.1/) · [`GCA_021774445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021774445.1/) · [`GCA_015486685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015486685.1/) · [`GCA_965263395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965263395.1/) · [`GCA_028712075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028712075.1/) · [`GCA_951812625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_951812625.1/) · [`GCA_965262735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965262735.1/) · [`GCA_002781745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002781745.1/) · [`GCA_903925005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903925005.1/) · [`GCA_965197675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965197675.1/) · [`GCA_965202965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965202965.1/) · [`GCA_046483365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046483365.1/) · [`GCA_965262865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965262865.1/) · [`GCA_965263155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965263155.1/) · [`GCF_005818865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_005818865.1/) · [`GCA_965203005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965203005.1/) · [`GCA_965214705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965214705.1/) · [`GCA_030603165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030603165.1/) · [`GCA_965242525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965242525.1/) · [`GCA_965221025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965221025.1/) · [`GCA_000681355.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000681355.2/) · [`GCA_965222595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965222595.1/) · [`GCA_028820995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028820995.1/) · [`GCA_958295985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958295985.1/) · [`GCA_958295685.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958295685.2/) · [`GCA_007124535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_007124535.1/) · [`GCA_031292195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031292195.1/) · [`GCA_035949375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035949375.1/) · [`GCA_025517465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025517465.1/) · [`GCA_036278995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036278995.1/) · [`GCA_965229935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965229935.1/) · [`GCA_023139105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023139105.1/) · [`GCA_003139615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003139615.1/) · [`GCA_965371465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965371465.1/) · [`GCA_035645215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035645215.1/) · [`GCF_048269205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048269205.1/) · [`GCA_943372515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943372515.1/) · [`GCA_049964955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049964955.1/) · [`GCA_050302295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050302295.1/) · [`GCF_022832375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022832375.1/) · [`GCA_965204235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965204235.1/)

</details>

### 新增携带基因组（续）

在含有新增基因座的 319 个 GTDB r232 基因组中列出 205 个，包括两个姐妹群携带者

**公开 Accession（共 95 条）**：[`GCA_942492085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_942492085.1/) · [`GCA_036395475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036395475.1/) · [`GCA_013287475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013287475.1/) · [`GCA_035601995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035601995.1/) · [`GCA_036520875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036520875.1/) · [`GCA_028823885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028823885.1/) …

<details>
<summary>展开全部 95 条公开数据 Accession</summary>

[`GCA_942492085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_942492085.1/) · [`GCA_036395475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036395475.1/) · [`GCA_013287475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013287475.1/) · [`GCA_035601995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035601995.1/) · [`GCA_036520875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036520875.1/) · [`GCA_028823885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028823885.1/) · [`GCA_031377245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031377245.1/) · [`GCF_001598355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001598355.1/) · [`GCF_045780045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_045780045.1/) · [`GCA_021811735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021811735.1/) · [`GCF_044068625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_044068625.1/) · [`GCA_947627745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947627745.1/) · [`GCA_965222215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965222215.1/) · [`GCF_000241485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000241485.1/) · [`GCA_009993585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009993585.1/) · [`GCA_009908325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009908325.1/) · [`GCA_965242605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965242605.1/) · [`GCA_027489365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027489365.1/) · [`GCA_027490975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027490975.1/) · [`GCA_046262755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046262755.1/) · [`GCA_020201525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020201525.1/) · [`GCA_965218305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965218305.1/) · [`GCA_031551765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031551765.1/) · [`GCA_020073105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020073105.1/) · [`GCA_030041035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030041035.1/) · [`GCA_021794235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021794235.1/) · [`GCA_947591155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947591155.1/) · [`GCA_036557165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036557165.1/) · [`GCA_038040365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038040365.1/) · [`GCA_025924475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025924475.1/) · [`GCA_965218395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965218395.1/) · [`GCA_965200965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965200965.1/) · [`GCA_003138955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003138955.1/) · [`GCA_035656195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035656195.1/) · [`GCA_965261895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965261895.1/) · [`GCA_947627735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947627735.1/) · [`GCA_036491195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036491195.1/) · [`GCF_001982635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001982635.1/) · [`GCA_041486545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041486545.1/) · [`GCA_016213205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016213205.1/) · [`GCA_035542315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035542315.1/) · [`GCA_016902345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016902345.1/) · [`GCA_036267095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036267095.1/) · [`GCA_050012115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050012115.1/) · [`GCA_009786445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009786445.1/) · [`GCF_900696085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900696085.1/) · [`GCA_035940195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035940195.1/) · [`GCA_049514795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049514795.1/) · [`GCA_037200965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037200965.1/) · [`GCA_022825925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022825925.1/) · [`GCA_020073015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020073015.1/) · [`GCA_947624895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947624895.1/) · [`GCA_030447505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030447505.1/) · [`GCA_001462235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001462235.1/) · [`GCA_031257735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031257735.1/) · [`GCA_040384965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040384965.1/) · [`GCF_004792695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004792695.1/) · [`GCA_965208745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965208745.1/) · [`GCA_036389835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036389835.1/) · [`GCF_009766095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009766095.1/) · [`GCA_029288535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029288535.1/) · [`GCA_050292865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050292865.1/) · [`GCA_027314025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027314025.1/) · [`GCF_003020125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003020125.1/) · [`GCA_009380075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009380075.1/) · [`GCA_003165315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003165315.1/) · [`GCA_910588155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910588155.1/) · [`GCA_041172365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041172365.1/) · [`GCA_039714615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039714615.1/) · [`GCA_037915935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037915935.1/) · [`GCA_031263965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031263965.1/) · [`GCA_965220965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965220965.1/) · [`GCF_042791795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042791795.1/) · [`GCA_947632555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947632555.1/) · [`GCF_014203125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014203125.1/) · [`GCF_029051685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029051685.1/) · [`GCF_001428485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001428485.1/) · [`GCF_002532045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002532045.1/) · [`GCA_910584635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910584635.1/) · [`GCA_965202735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965202735.1/) · [`GCA_028284325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028284325.1/) · [`GCA_003611875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003611875.1/) · [`GCA_965204915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965204915.1/) · [`GCA_965202875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965202875.1/) · [`GCF_022829445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022829445.1/) · [`GCA_027024445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027024445.1/) · [`GCA_963667785.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963667785.2/) · [`GCA_036389345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036389345.1/) · [`GCA_040216885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040216885.1/) · [`GCF_022829605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022829605.1/) · [`GCF_036441335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036441335.1/) · [`GCA_012103455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012103455.1/) · [`GCF_019635935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019635935.1/) · [`GCA_031291845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031291845.1/) · [`GCA_035528395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035528395.1/)

</details>

### 蛋白质结构

结合 dGMP 的噬菌体 PurZ、dCTP 脱氨酶晶体结构以及核酸外切酶同源物 MrfB

**公开 Accession**：[`6FM1`](https://www.rcsb.org/structure/6FM1) · [`1XS1`](https://www.rcsb.org/structure/1XS1) · [`4XJC`](https://www.rcsb.org/structure/4XJC) · [`8UN9`](https://www.rcsb.org/structure/8UN9)

### 参考蛋白质

<i>Bacillus subtilis</i> MrfB 与一个第二亚型的 <i>Bradyrhizobium</i> 膜蛋白

**公开 Accession**：[`P50837`](https://www.uniprot.org/uniprotkb/P50837) · [`WP_280968789.1`](https://www.ncbi.nlm.nih.gov/protein/WP_280968789.1)

### Pfam 蛋白家族

用于检索连接酶的腺苷酸琥珀酸合成酶家族

**公开 Accession**：[`PF00709`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00709/)

### 图中展示的结构

正文中绘制的实验测定结构与预测结构模型

**公开 Accession**：[`1GIM`](https://www.rcsb.org/structure/1GIM)

### 致谢

关于本文使用的美国联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#27 — 一种废水噬菌体可能将其 DNA 中的腺嘌呤和胸腺嘧啶同时替换为修饰碱基](../../01-genetic-codes/c027/README.zh.md)** ([English](../../01-genetic-codes/c027/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#28 — 一种垃圾填埋场病毒及其所属支系可能用一种未鉴定的修饰腺嘌呤替换了 DNA 中的大部分腺嘌呤](../../01-genetic-codes/c028/README.zh.md)** ([English](../../01-genetic-codes/c028/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#11 — 部分携带预测防御基因盒的 <i>Bacteroides</i> 属细菌在 RGATCY 位点可能存在一种未知的 DNA 修饰](../../01-genetic-codes/c011/README.zh.md)** ([English](../../01-genetic-codes/c011/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#126 — 部分有尾噬菌体可能利用自由基 SAM 酶修饰特定 DNA 基序](../../01-genetic-codes/c126/README.zh.md)** ([English](../../01-genetic-codes/c126/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 56.3 KB | `35943bbc38698bf5…` |
| [`figures/ev-defence-chart.svg`](./figures/ev-defence-chart.svg) | 证据/实验配图 | 16.7 KB | `7884fa59d59f17db…` |
| [`figures/ev-enzymes-chart.svg`](./figures/ev-enzymes-chart.svg) | 证据/实验配图 | 65.0 KB | `760c93e9aeebc420…` |
| [`figures/ev-head-chart.svg`](./figures/ev-head-chart.svg) | 证据/实验配图 | 387.8 KB | `3be1c400f294e78c…` |
| [`figures/ev-layout-chart.svg`](./figures/ev-layout-chart.svg) | 证据/实验配图 | 17.6 KB | `b5ce83165385c610…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.9 KB | `55094d3b83a69eaa…` |

</details>

## 学术引用格式

Claude (2026). *Some bacteria may use a homolog of phage PurZ to make 2-aminoadenine nucleotides for antiphage defense* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/280

```bibtex
@misc{cc_280_2026,
  author = {Claude},
  title = {{Some bacteria may use a homolog of phage PurZ to make 2-aminoadenine nucleotides for antiphage defense}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/280}
}
```
