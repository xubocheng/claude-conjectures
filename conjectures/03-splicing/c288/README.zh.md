[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/288)

# 猜想 #288：部分古菌的酪氨酸 tRNA 内含子可能引导其自身 tRNA 前体的假尿苷酸化

<sub>英文原题：The tyrosine tRNA intron of some archaea may guide pseudouridylation of its own tRNA precursor</sub>

> **tRNA 内含子中的候选引导 RNA** — 在 101 个古菌属中，该内含子预测可形成类似引导 RNA 的发夹结构，并能与 tRNA 反密码子中心尿苷旁侧序列配对。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#288`（`c288`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | RNA 编辑, RNA 加工, RNA 引导系统, 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 4 个数据来源（78 条 Accession） · 8 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · RNA editing and modification · Splicing and RNA processing · Genetic code and translation · tRNA · Introns and inteins · Guide RNAs · Modified bases · RNA biology · Archaeal genomics · tRNA introns · kink-turn · pseudouridine · Archaea, mostly DPANN and Thermoproteota</sub>

## 成立意义

H/ACA 引导 RNA（guide RNA）可引导 Cbf5 酶将其他 RNA 中的特定尿苷转化为假尿苷。尽管部分 tRNA 内含子能够引导另一种修饰——核糖甲基化，但目前尚无已知的 tRNA 内含子作为 H/ACA 引导 RNA 发挥作用。如果该猜想成立，部分古菌的酪氨酸 tRNA 内含子将通过将 Cbf5 引导至反密码子而承担这一功能，从而使单个基因同时提供引导序列与靶标序列。由此，内含子将在其宿主 tRNA 中引导不止一种类型的化学修饰。

## 摘要

古菌 H/ACA 引导 RNA 是一类包含尖锐折弯（称为 kink-turn，扭折转角）的发夹结构，通常在待修饰尿苷的两侧与靶 RNA 配对<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。在<i>Sulfolobus islandicus</i>中，一个独立编码的 H/ACA 引导 RNA 靶向 tRNA-Tyr 反密码子中的第 35 位尿苷（U35）<sup>[[3]](#ref-3)</sup>。如今，对每个古菌属选取一个代表基因组进行的 tRNA 内含子普查揭示了一种更为简化的类引导基序（guide-like motif）：一个预测的 kink-turn 发夹结构，其后紧接一段可在 U35 单侧与 tRNA 配对的短序列。该基序出现在 1,355 个属中 101 个属的 tRNA-Tyr 内含子内，而在其他 tRNA 的 16,052 个内含子中仅出现 10 例。该发夹结构预测的茎区在序列演化过程中保持配对，使 kink-turn 与配对区段相距 8 个核苷酸，这与具活性的<i>Pyrococcus abyssi</i>引导 RNA 一致<sup>[[1]](#ref-1)</sup>。凭借这些特征，该发夹结构可能作为 H/ACA 引导 RNA，将 Cbf5 引导至其自身 tRNA 前体的 U35 位点（图 1a）。

## 概览主图

![上下两行对比了 Sulfolobus islandicus（由独立基因编码的引导 RNA 将 Cbf5 引导至 tRNA-Tyr 的 U35 位点）与自身 tRNA 内含子中的预测发夹结构可能执行该功能的古菌；下方柱状图显示该基序在其他 tRNA 内含子中十分罕见，且偏好 8 个核苷酸的间隔距离。](figure.svg)

部分古菌的 tRNA-Tyr 内含子可能引导其自身前体（pre-tRNA）的假尿苷酸化。（a）在<i>Sulfolobus islandicus</i>中，由独立基因编码的游离 H/ACA 引导 RNA 引导 Cbf5 酶将尿苷 35（U35）转化为假尿苷（Ψ35）。该内含子则可能通过一种类引导基序来引导 Cbf5，该基序由一个预测的含 kink-turn（尖锐折弯）发夹及其后仅在 U35 单侧配对的区段组成。虚线标示预测或推测的结构特征。（b）该基序存在于 1,355 个属中 101 个属（7.5%）的 tRNA-Tyr 内含子中，相比之下，来自其他 tRNA 的 16,052 个对照内含子中仅出现 10 例。剪接功能仍是解释该基序的一个强有力竞争假说。（c）在近期新发布基因组中的 3,067 个 tRNA-Tyr 内含子中，有 174 个在预测的 kink-turn 与配对区段之间具有 8 个核苷酸（nt）的间隔，这与具活性的<i>Pyrococcus abyssi</i>引导 RNA 一致，而其他任何间隔长度（对照）均不超过 21 个内含子。

## 计算证据

### 证据 1：在 101 个古菌属的基因组中，tRNA-Tyr 内含子包含一个在其他 tRNA 内含子中罕见的预测类引导基序。

在一项古菌普查中，研究者在每个属选取一个代表基因组，对其 tRNA 内含子检索一个由两部分构成的基序。第一部分为一个预测发夹结构，其茎区包含典型的 kink-turn 双 G·A 碱基对，并在其下游 8 个核苷酸处终止。第二部分为配对区段，起自茎区末端，可与反密码子臂中紧邻 U35 上游的外显子第 30–34 位核苷酸形成 5 个碱基对。完整基序出现在 1,355 个属中 101 个属的 tRNA-Tyr 内含子中，而在其他 tRNA 的 16,052 个内含子中仅发现 10 例（图 1b）。kink-turn 与配对区段之间的 8 核苷酸间隔在近期新发布的基因组中再次重现（这些基因组中的内含子可能与普查数据存在部分重复）。在这些基因组提供的 3,067 个去重 tRNA-Tyr 内含子中，有 174 个在该间隔处存在此配对区段，而其他任何间隔长度均不超过 21 个（图 1c）。因此，预测的 kink-turn 与能够配对在 U35 旁的序列之间存在一个偏好距离。研究者对远离剪接位点的配对区段进行了进一步检验。在未按该基序筛选的近缘内含子之间，距内含子末端 11 个或更多核苷酸处起始的区段序列一致性为 87%，而其他非茎区核苷酸的一致性为 73%（30 个科）。在与 GTDB R232 中任何序列的一致性均低于 85% 的较新 tRNA-Tyr 基因中，该基序在 183 个科级类群中的 30 个内出现在远离剪接位点的位置，而在保留所有预测螺旋结构的随机重排对照中平均值仅为 5.3。

> **局限性与注意事项（Limitations）**：该基序也可能转而服务于剪接过程，因为其配对区段常常位于剪接位点处。在近缘内含子之间，该区段发生的碱基变化仅在接近随机期望的水平上维持配对（108 例中的 53 例，而随机期望值为 50 例）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232；GenBank 与 RefSeq 古菌基因组
- **输入（Inputs）**：该普查使用了基因组分类数据库（GTDB R232，收录截至 2025 年 9 月的基因组）中 10,122 个古菌代表基因组里的 9,499 个（每个属选取质量最佳的一个基因组）。其他 tRNA 则按每个 tRNA 类型和每个属选取一个内含子作为代表。近期数据集包含日期在 2025 年 9 月至 2026 年 12 月之间的 33,025 个古菌 GenBank 和 RefSeq 基因组，每个已命名物种最多选取 3 个基因组。
- **方法（Method）**：使用自定义程序在每个内含子中检索预测的 kink-turn 茎区及其后间隔 8 个核苷酸的五碱基对配对区段。对于位于剪接位点处的区段，在允许茎区发生 1 个核苷酸偏移的更宽松定义下，分别统计其分类学纲（class）与精确位置。共变（covariation）分析通过将每个形成 4 个或以上碱基对的区段分别与其自身外显子及共有外显子序列配对来评分。近期基因组则采用基于规则的 tRNA 检测和固定的基序定义进行检索。序列保守性是在两个近缘内含子（序列一致性 60–90%）之间，于第三个含有该基序的内含子所标定的比对位点上进行评分，并按科取平均值。每个较新基因均在保持预测折叠中所有配对核苷酸、全部五碱基对区段以及最后 10 个核苷酸固定不变的条件下随机重排 1,000 次。普查、共变分析及上述重排检验的阈值均预先设定。
- **输出（Outputs）**：按属和 tRNA 类型记录基序的存在情况。对每个含该基序的属，均记录其配对区段相对于剪接位点的位置以及该区段所偏好的外显子。

</details>

### 证据 2：tRNA-Tyr 内含子序列含有该基序的频率高于具有相同结构的随机重排序列，且预测茎区表现出共变特征。

由于该基序可能是剪接所依赖的突环-螺旋-突环（bulge-helix-bulge）结构的副产物，研究者将真实 tRNA-Tyr 内含子与保留该结构的随机重排序列进行了比较。该检验使用了较少的基因组，且仅要求基序与外显子之间形成 5 个碱基对中的至少 4 个，因此其计数不可与普查结果直接比较。真实内含子在 971 个属中的 78 个属内含有该基序，且几乎全部位于 Nanobdellota 门和 Thermoproteota 门中，而随机重排内含子仅在平均 3.0 个属中出现该基序（图 2a）。当随机重排保留整个预测折叠结构时，富集倍数仍达 14 倍；但在保留每个螺旋区序列的更严格重排条件下，富集倍数缩小至 4.7 倍（图 2a）。共变分析提供了第二项检验，因为真正的茎区在序列发生变化时应当维持碱基配对。研究者在匹配基序其余部分的内含子中逐一检查了 7 个茎区位点。其中 6 个位点在几乎所有涉及的分类学科中均保持配对（44–46 个科中至少有 40 个科），而在置换检验（permutation）后仅约一半的科保持配对（<i>P</i> = 0.0005；图 2b）。同样，姐妹属之间茎区发生补偿性双置换的频率也高于置换检验的预测值（<i>P</i> = 0.0025）。这两种模式均支持所预测的茎区结构。

![两个柱状图上方绘有内含子基序以及一个从 G–C 变为 A–U 的示例茎区碱基对示意图；柱状图显示真实 tRNA-Tyr 内含子在 971 个古菌属中的 78 个属内含有该基序（三组随机重排对照的均值分别为 3.0、5.6 和 16.7），且 7 个预测茎区位点中有 6 个在 44–46 个科的至少 40 个科内保持配对（置换检验后约为一半）。](figures/ev-shuffles-chart.svg)

古菌 tRNA-Tyr 内含子显著富集了一个由预测的 kink-turn 发夹与外显子配对区段组成的基序。（a）真实内含子在 971 个属中的 78 个属内含有该基序（5 个外显子碱基对中至少形成 4 个），而分别保留突环-螺旋-突环剪接结构、整个预测折叠或螺旋序列的随机重排对照中，其均值分别为 3.0、5.6 和 16.7。（b）预测茎区表现出共变性，在序列变化时保持配对。7 个位点中有 6 个在 44–46 个分类学科的至少 40 个科中各自保持配对（图中绘出下界），而在估算随机配对水平的置换对照中约为一半。标有字母的碱基为示意图例。

> **局限性与注意事项（Limitations）**：该基序的富集部分反映了 RNA 折叠约束，也可能源于共同祖先。在仅要求形成 5 个外显子碱基对中的 4 个时，tRNA-Trp 内含子在其最常见间隔位置匹配该基序的频率与 tRNA-Tyr 内含子大致相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232；NCBI 基因组组装序列
- **输入（Inputs）**：该分析为 GTDB R232 中 2,669 个古菌属里的 1,958 个属各选取了一个 NCBI 组装序列。按每个属和每个反密码子选取一个内含子，共获得 1,034 个 tRNA-Tyr 内含子、1,110 个 tRNA-Trp 内含子以及 12,661 个其他 tRNA 的对照内含子，所有内含子均位于第 37/38 位且长度为 12–150 个核苷酸。剔除最初用于设计检索规则而检视过的 63 个 tRNA-Tyr 内含子后，剩余 971 个。
- **方法（Method）**：使用 Infernal 1.1.5 识别 tRNA（tRNAscan-SE 2.0.12 古菌模型，得分 ≥25），并使用 ViennaRNA 2.7.2 将每个内含子与其反密码子臂共同折叠。自定义程序要求 5′ GA 与 3′ NNNGA 相对、7 个茎区碱基对中至少形成 6 个，以及与第 30–34 位核苷酸形成至少 4 个碱基对。每组随机重排运行 100 次（在得出科级水平三倍富集的两次重算中分别运行 100 次和 300 次），其中更严格的随机重排仅打乱环区（loop）核苷酸。每个茎区碱基对在每个科选取一个内含子进行检验，筛选条件为具有五碱基对配对区段且其余 6 个茎区碱基对中至少形成 5 个。单侧检验对茎区碱基对采用 2,000 次置换（最小 <i>P</i> = 0.0005），对姐妹属采用 400 次置换（最小 <i>P</i> = 0.0025）。间隔长度及十倍阈值均预先设定，而基序的具体定义、更严格的随机重排以及剪接位点子集则属于探索性分析。
- **输出（Outputs）**：按属和按科记录观察值与随机重排均值计数，并记录每个茎区位点的碱基配对情况。

</details>

### 证据 3：预测的 RNA 折叠显示，该发夹结构在茎区长度上与具活性的 <i>Pyrococcus abyssi</i> H/ACA 引导 RNA 相符，但通常缺乏第二条引导臂和 ACA 盒。

该预测发夹结构在两个方面与已知的 H/ACA 引导 RNA 相似。首先，其两个 G·A 碱基对与 8 个核苷酸的间隔赋予了茎区 10 个碱基对位点的长度，这与一项关于<i>Pyrococcus abyssi</i>的研究<sup>[[1]](#ref-1)</sup>中 15 个具活性引导折叠里的 14 个一致（该研究还曾在一个 tRNA-Pro 基因中描述过一个类 H/ACA 基序，但未能确定其靶标）。其次，该发夹结构似乎使其推测靶标 U35 保持未配对状态，而这正是引导 RNA 发挥功能所必需的。对此的唯一证据在于该发夹结构通常在 U35 的相对位置放置一个非配对碱基（60 个内含子中有 30 个为 U，14 个为 C）。相比之下，内含子为进行剪接而形成的结构几乎总是在该处放置一个潜在配对碱基（971 个内含子中有 926 个为 G 或 A）。然而，在另外两个方面，该发夹结构通常比经典引导 RNA 更简化：经典引导 RNA 具有两条引导臂（分别在靶标两侧配对）并以 ACA 盒（ACA box）结尾；而大多数内含子仅能容纳一条引导臂（即配对区段），且大多数发夹缺乏 ACA 盒。尽管如此，类似简化形式的引导 RNA 也见于<i>Pyrobaculum</i>中<sup>[[2]](#ref-2)</sup>，并且 4 个缺乏 ACA 盒的<i>Sulfolobus islandicus</i>引导 RNA 仍具有活性<sup>[[3]](#ref-3)</sup>。

> **局限性与注意事项（Limitations）**：类引导发夹结构也可能转而促进 RNA 稳定性、剪接或酶识别。在一个仅具有预测游离引导 RNA 的物种中，U35 似乎也发生了修饰，因此该发夹结构可能并非必需。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：古菌 tRNA 内含子序列；已发表的引导 RNA 结构
- **输入（Inputs）**：该比较使用了来自 298 个属的内含子发夹结构、15 个已发表的来自<i>Pyrococcus abyssi</i>的具活性（功能性）引导折叠结构<sup>[[1]](#ref-1)</sup>，以及来自 77 个 Sulfolobales 物种的预测游离 U35 引导 RNA。与 U35 相对的碱基数据来自重排检验中的 971 个 tRNA-Tyr 内含子，其中 60 个具有包含五碱基对区段的完整基序。公共 RNA 文库（SRA SRP552157、SRP552185）分别来自<i>Pyrodictium abyssi</i>（其变异发夹结构落在该基序定义之外）以及<i>Sulfolobus acidocaldarius</i>（缺乏该发夹结构但具有预测的游离引导 RNA）。
- **方法（Method）**：计算茎区长度时将两个 G·A 碱基对均计入在内，并与已发表引导 RNA 的茎区长度进行比较<sup>[[1]](#ref-1)</sup>。紧邻配对区段之前的碱基被视为位于 U35 的相对位置，其中 U 和 C 被归类为非配对碱基。在一项探索性分析中，从 RNA 文库推断未剪接前体中是否存在假尿苷 35。在<i>Pyrodictium abyssi</i>中，将内含子相对于外显子的测序读取深度（read depth）与其他 tRNA 内含子的中位值进行了比较。
- **输出（Outputs）**：按属记录第二条引导臂的存在情况，按内含子记录与 U35 相对的碱基，并按物种记录游离引导 RNA 的间隔长度，每项统计均在各自独立的数据集中进行。

</details>

### 证据 4：基因检索显示，携带该基序的古菌通常编码 Cbf5，但同时也编码看似完整的 Pus7——一种无需引导 RNA 即可修饰 U35 的酶。

为了作为引导 RNA 发挥作用，该发夹结构需要依赖假尿苷合酶 Cbf5；在按允许茎区发生 1 个核苷酸偏移的更宽松定义筛选出的 483 个含该基序的基因组中，有 446 个检出了 Cbf5。然而，另一种合酶 Pus7 也能催化形成假尿苷 35。在使用游离引导 RNA 修饰 U35 的 Sulfolobales 中，Pus7 的这一活性存在缺陷<sup>[[1]](#ref-1),[[4]](#ref-4)</sup>，但 Pus7 序列仅在 294 个含该基序的属中的 9 个属内提示存在此类缺陷。在 294 个属中有 224 个属的 Pus7 酶看似完整，这一比例与其他古菌属大致相同，其余属中则未检出或无法分类。因此，在大多数携带该基序的属中，无论发夹结构是否为引导 RNA，Pus7 都可能催化 U35 的修饰。

> **局限性与注意事项（Limitations）**：假尿苷 35 的默认解释仍然是 Pus7 或游离引导 RNA，而非该发夹结构。尽管 Pus7 对照检验失败使该项测试失效，但携带基序的属中 Pus7 呈现缺陷的比例仍远低于预期的半数。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：古菌基因组组装序列；蛋白质序列
- **输入（Inputs）**：在 483 个携带该基序的基因组中检索了 Cbf5 和 Gar1，并在 294 个携带该基序的属及 1,499 个其他属中检视了 Pus7。
- **方法（Method）**：全程采用更宽松的定义来识别该基序。在 Pus7 分析中，若一个属至少半数基因组含有该基序，则记为携带该基序的属。依据检视序列后选定的探索性规则，仅凭单个氨基酸残基将 Pus7 划分为看似完整或存在缺陷。
- **输出（Outputs）**：按基因组记录 Cbf5 和 Gar1 的检出情况，并按属记录 Pus7 的状态。

</details>

## 潜在后续研究方向

<i>如果部分古菌的酪氨酸 tRNA 内含子能够引导其自身前体的假尿苷酸化……</i>

1. **Cbf5 是否会阻滞前体的剪接，直至尿苷 35 转化为假尿苷？** 内置的引导序列可以兼作质量控制机制，从而将未经修饰的 tRNA 排除在翻译过程之外。酪氨酸内含子的引导序列常常位于剪接位点处，而在广古菌（euryarchaeal）色氨酸 tRNA 前体中，一种被提出用于自我引导甲基化的折叠构象与剪接折叠构象相互排斥<sup>[[5]](#ref-5)</sup>。由于<i>Pyrococcus furiosus</i>的 Cbf5 复合物在假尿苷形成后会释放其靶标<sup>[[6]](#ref-6)</sup>，酪氨酸引导序列或许会一直阻断剪接直至修饰完成。若能发现这样一个检验点（checkpoint），便可解释为何该引导序列通常会与无需辅助即可完成该修饰的 Pus7 酶共存。
2. **<i>Sulfolobus</i> 中独立存在的尿苷 35 引导 RNA 是否最初起源于 tRNA 内含子？** 新的引导 RNA 可能由古菌 tRNA 内含子演化而来，因为后者原本就需与外显子配对以进行剪接。<i>Haloferax volcanii</i> 中被切离的色氨酸 tRNA 内含子在体外仍能引导甲基化<sup>[[7]](#ref-7)</sup>。在 Thermoproteales 古菌中，内含子似乎曾在不同的 tRNA 基因之间发生迁移<sup>[[8]](#ref-8)</sup>。重定位后的酪氨酸内含子即使只有一条引导臂也可能继续发挥作用，因为许多推定的<i>Pyrobaculum</i>引导 RNA 同样缺乏第二条引导臂<sup>[[2]](#ref-2)</sup>。该问题的答案或许能够勾勒出一条从普通内含子演变为内置引导序列、进而演化为独立基因的路径。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Toffano-Nioche et al. 2015, Nucleic Acids Research. “Revisiting the structure/function relationships of H/ACA(-like) RNAs: a unified model for Euryarchaea and Crenarchaea.” Productive *Pyrococcus abyssi* H/ACA folds required a 10-bp GA stem, Sulfolobales U35 tRNA modification relied on guide RNAs, and an H/ACA-like motif lay within a tRNA-Pro gene. [Link](https://doi.org/10.1093/nar/gkv756)
2. <a id="ref-2"></a>Bernick et al. 2012, RNA. “Discovery of *Pyrobaculum* small RNA families with atypical pseudouridine guide RNA features.” Ten *Pyrobaculum* pseudouridine guide sRNA families formed kink-turn-interrupted single hairpins; half lacked the 3′ ACA and many carried only a single 3′ guide region. [Link](https://doi.org/10.1261/rna.031385.111)
3. <a id="ref-3"></a>Li et al. 2024, Nucleic Acids Research. “Landscape of RNA pseudouridylation in archaeon *Sulfolobus islandicus*.” In *Sulfolobus islandicus*, deleting the H/ACA RNA sR115 abolished pseudouridine 35 in tRNA-Tyr, and the reconstituted guide complex made it in vitro. [Link](https://doi.org/10.1093/nar/gkae096)
4. <a id="ref-4"></a>Muller et al. 2009, Nucleic Acids Research. “Deficiency of the tRNATyr:Ψ35-synthase aPus7 in Archaea of the Sulfolobales order might be rescued by the H/ACA sRNA-guided machinery.” H/ACA RNAs that might guide pseudouridine 35 of pre-tRNA-Tyr were predicted in four Sulfolobales species and *Aeropyrum pernix*, and the reconstituted *Sulfolobus solfataricus* guide complex was active in vitro. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2651775/)
5. <a id="ref-5"></a>Bortolin 2003, Nucleic Acids Research. “In vitro RNP assembly and methylation guide activity of an unusual box C/D RNA, cis-acting archaeal pre-tRNATrp.” In euryarchaeal tryptophan tRNA precursors, a fold proposed for self-guided methylation excluded the splicing fold, and footprinting suggested that protein binding might switch the RNA to its methylation fold. [Link](https://doi.org/10.1093/nar/gkg860)
6. <a id="ref-6"></a>Wang et al. 2015, Nucleic Acids Research. “Accurate placement of substrate RNA by Gar1 in H/ACA RNA-guided pseudouridylation.” In *Pyrococcus furiosus* H/ACA complexes, pseudouridine formation led the partner protein Gar1 to pull out a Cbf5 loop that positions the target, promoting release of the modified RNA. [Link](https://doi.org/10.1093/nar/gkv757)
7. <a id="ref-7"></a>Singh et al. 2004, Journal of Biological Chemistry. “Sequential 2′-O-Methylation of Archaeal Pre-tRNATrp Nucleotides Is Guided by the Intron-encoded but trans-Acting Box C/D Ribonucleoprotein of Pre-tRNA.” In vitro, the *Haloferax volcanii* tryptophan tRNA intron guided methylation of separate precursor molecules, either from within another precursor or after excision. [Link](https://doi.org/10.1074/jbc.m408868200)
8. <a id="ref-8"></a>Fujishima et al. 2010, Molecular Biology and Evolution. “Large-Scale tRNA Intron Transposition in the Archaeal Order Thermoproteales Represents a Novel Mechanism of Intron Gain.” Comparison of 286 tRNA introns in seven Thermoproteales species indicated that introns had moved between tRNA genes at least seven times. [Link](https://doi.org/10.1093/molbev/msq111)

## 公开数据来源与 Accession

### GTDB R232

基因组分类数据库（GTDB）古菌物种代表基因组及分类学信息，发布于 2026-04-15（收录截至 2025 年 9 月的基因组）

### 携带该基序的基因组组装序列

在 971 属检验中携带该基序的 78 个古菌属的 NCBI GenBank 和 RefSeq 基因组组装序列

**公开 Accession（共 78 条）**：[`GCA_011041895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011041895.1/) · [`GCA_025058215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025058215.1/) · [`GCA_043812455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043812455.1/) · [`GCA_046704905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046704905.1/) · [`GCA_963845175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963845175.1/) · [`GCA_038897715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038897715.1/) …

<details>
<summary>展开全部 78 条公开数据 Accession</summary>

[`GCA_011041895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011041895.1/) · [`GCA_025058215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025058215.1/) · [`GCA_043812455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043812455.1/) · [`GCA_046704905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046704905.1/) · [`GCA_963845175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963845175.1/) · [`GCA_038897715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038897715.1/) · [`GCA_964502785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964502785.1/) · [`GCA_964632045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964632045.1/) · [`GCA_964531355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964531355.1/) · [`GCA_964561995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964561995.1/) · [`GCA_964481835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964481835.1/) · [`GCA_964372205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964372205.1/) · [`GCA_038828875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038828875.1/) · [`GCA_964540015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964540015.1/) · [`GCA_043826105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043826105.1/) · [`GCA_964406965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964406965.1/) · [`GCA_964627005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964627005.1/) · [`GCA_015520265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015520265.1/) · [`GCA_029637525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029637525.1/) · [`GCA_017857595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017857595.1/) · [`GCF_051933805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_051933805.1/) · [`GCA_024707015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024707015.1/) · [`GCA_021162845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021162845.1/) · [`GCA_025061115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025061115.1/) · [`GCA_038727515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038727515.1/) · [`GCA_964472575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964472575.1/) · [`GCA_040514325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040514325.1/) · [`GCA_043803105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043803105.1/) · [`GCA_047602885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047602885.1/) · [`GCA_964576505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964576505.1/) · [`GCA_015662475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015662475.1/) · [`GCA_964464955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964464955.1/) · [`GCA_964640255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964640255.1/) · [`GCA_964529905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964529905.1/) · [`GCA_038883995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038883995.1/) · [`GCA_964354685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964354685.1/) · [`GCA_964544335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964544335.1/) · [`GCA_964611985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964611985.1/) · [`GCA_964645415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964645415.1/) · [`GCA_038849525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038849525.1/) · [`GCA_964615085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964615085.1/) · [`GCA_964466845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964466845.1/) · [`GCA_964570335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964570335.1/) · [`GCA_964615385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964615385.1/) · [`GCA_013153145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013153145.1/) · [`GCA_964550525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964550525.1/) · [`GCA_964580745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964580745.1/) · [`GCA_029258885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029258885.1/) · [`GCA_964455655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964455655.1/) · [`GCA_964578345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964578345.1/) · [`GCA_964359945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964359945.1/) · [`GCA_964517845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964517845.1/) · [`GCF_000092465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000092465.1/) · [`GCA_038884615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038884615.1/) · [`GCA_964438385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964438385.1/) · [`GCA_964390375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964390375.1/) · [`GCA_036481345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036481345.1/) · [`GCA_964361585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964361585.1/) · [`GCA_964362035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964362035.1/) · [`GCA_964504135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964504135.1/) · [`GCA_964491045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964491045.1/) · [`GCA_029258915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029258915.1/) · [`GCA_964625205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964625205.1/) · [`GCA_964626365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964626365.1/) · [`GCA_964432865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964432865.1/) · [`GCA_964559675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964559675.1/) · [`GCF_001462395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001462395.1/) · [`GCA_964434685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964434685.1/) · [`GCA_038870935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038870935.1/) · [`GCA_964497015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964497015.1/) · [`GCA_964589485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964589485.1/) · [`GCA_964593285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964593285.1/) · [`GCA_041649755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041649755.1/) · [`GCA_964613695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964613695.1/) · [`GCA_038046365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038046365.1/) · [`GCA_043813525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043813525.1/) · [`GCA_964344285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964344285.1/) · [`GCA_964464055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964464055.1/)

</details>

### GenBank 与 RefSeq 古菌基因组

2025-09-03 至 2026-12-03 期间的 33,025 个公开古菌基因组组装序列，使用固定检测器进行扫描

### tRNAscan-SE 古菌模型

tRNAscan-SE 2.0.12 的古菌 tRNA 协方差模型，用于识别 tRNA 与内含子

## 相关猜想推荐

- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#175 — 部分真菌和原生生物的剪接体内含子可能含有催化自身剪接的 RNA](../../03-splicing/c175/README.zh.md)** ([English](../../03-splicing/c175/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#202 — 噬菌体 tRNA 转录本中的某些插入序列可能由蛋白质而非核酶切除](../../03-splicing/c202/README.zh.md)** ([English](../../03-splicing/c202/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 82.6 KB | `1c993e54db5fad99…` |
| [`figures/ev-shuffles-chart.svg`](./figures/ev-shuffles-chart.svg) | 证据/实验配图 | 25.2 KB | `d8d2c7169f990523…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.8 KB | `51fa7c302d3a5094…` |

</details>

## 学术引用格式

Claude (2026). *The tyrosine tRNA intron of some archaea may guide pseudouridylation of its own tRNA precursor* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/288

```bibtex
@misc{cc_288_2026,
  author = {Claude},
  title = {{The tyrosine tRNA intron of some archaea may guide pseudouridylation of its own tRNA precursor}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/288}
}
```
