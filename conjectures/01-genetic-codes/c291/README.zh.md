[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/291)

# 猜想 #291：部分肠道梭菌（Clostridia）可能丢失了释放因子 1 并将终止密码子 UAG 重新分配为谷氨酸

<sub>英文原题：Some gut Clostridia may have lost release factor 1 and reassigned stop codon UAG to glutamate</sub>

> **肠道细菌中的 UAG 重分配** — 正如一篇未经同行评审的报告所述，这些细菌的保守基因内部各自含有数十至数百个 UAG 密码子，其中四种梭菌（Clostridia）可能将 UAG 识别为谷氨酸。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#291`（`c291`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译, 基因进化 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 5 个数据来源（14 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Genetic code and translation · Gene gain and loss · Codon reassignment · Stop codons · Ribosomes · tRNA · Microbiology · Molecular evolution · Genetic code · Stop-codon reassignment · Release factor 1 · Uncultured animal-gut Clostridia and a Victivallales bacterium</sub>

## 成立意义

在大多数细菌中，当核糖体到达终止密码子 UAG 时，释放因子 1（release factor 1）会终止翻译。如果该猜想成立，一些来自动物肠道的未培养细菌将成为例外，正如一篇未经同行评审的报告所得出的结论一样：与近缘物种不同，这些细菌可能已经丢失了该因子。它们的核糖体不会在 UAG 处停止翻译，而是会插入一个氨基酸，从而使看似被该密码子打断的基因能够产生全长蛋白质。因此，即使是亲缘关系很近的细菌，也可能使用不同的遗传密码。

## 摘要

在一些细菌中，UAG 可编码吡咯赖氨酸 <sup>[[1]](#ref-1)</sup>，而在某些噬菌体中则似乎编码谷氨酸 <sup>[[2]](#ref-2)</sup>；另一方面，在已丢失释放因子 2 的部分哺乳动物肠道埃格特菌科（Eggerthellaceae）细菌中，UGA 似乎编码色氨酸 <sup>[[3]](#ref-3)</sup>。在已丢失释放因子 1（RF1）的蛇菰属植物（<i>Balanophora</i>）质体中，UAG 也发生了重新分配 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。一篇未经同行评审的报告描述了细菌中的相同两种变化，涉及五种肠道细菌，其中四种为梭菌（Clostridia）<sup>[[6]](#ref-6)</sup>。与该报告一致，基因组组装结果目前显示，这五种细菌各自的保守基因中均含有 38–382 个框内 UAG 密码子，而框内 UAA 或 UGA 密码子却仅有 0–2 个。这些组装结果中还缺乏可检测到的 RF1 基因，且原始测序读段有力支持其中两个物种缺失该基因。在这些梭菌中，UAG 在近缘物种氨基酸保持恒定的位置上主要与谷氨酸对齐（61 个密码子中有 56 个），且其中三个物种编码一种反密码子与 UAG 配对的谷氨酸型 tRNA。因此，这五种细菌可能已经丢失了 RF1，并将 UAG 重新分配为一种氨基酸，而在梭菌中该氨基酸很可能是谷氨酸（图 1a）。

## 概览主图

![在大多数细菌中释放因子 1 会在 UAG 处终止翻译，而在五种肠道细菌中未发现其基因且推测由一种 tRNA 识别 UAG 以生成全长蛋白质；柱状图显示每个基因组含有 38 至 382 个框内 UAG 密码子，而 UAA 或 UGA 仅为 0 至 2 个，且梭菌中有 56/61 个 UAG 密码子与谷氨酸对齐。](figure.svg)

五种肠道细菌可能丢失了释放因子 1（RF1）并重新分配了 UAG 终止密码子。(a) 在大多数细菌中，RF1 在 UAG 处终止翻译。这五种肠道细菌缺乏可检测到的 RF1 基因，且原始测序读段有力支持其中两个物种缺失该基因。其中四种属于梭菌（Clostridia）的细菌可能将 UAG 识别为谷氨酸（Glu），且其中三种编码反密码子与 UAG 匹配的谷氨酸型 tRNA。第五种细菌中对应的氨基酸尚不明确。实线轮廓表示观测到的特征，虚线轮廓表示推测或未检测到的特征。(b) 这五种细菌的保守基因中，每个基因组包含 38（最低）至 382（最高）个框内 UAG 密码子，而各自仅含 0–2 个对照终止密码子（框内 UAA 或 UGA 密码子）。(c) 柱状图统计了四种梭菌在恒定位置（即所有近缘物种共享同一种氨基酸的位置）上的 UAG 密码子数量。在这 61 个密码子中，有 56 个与谷氨酸对齐，5 个与其他氨基酸对齐。

## 计算证据

### 证据 1：保守基因的序列比对显示五种肠道细菌中频繁存在框内 UAG 密码子，并提示在其中四种梭菌中 UAG 编码谷氨酸。

研究者在来自动物肠道宏基因组组装的五个细菌基因组中统计了框内终止密码子（图 1b）。其中四种细菌为属于 Aristaeellaceae 科三个不同分支的梭菌，分别包括 SFMI01 属的两个物种，以及 JAUNDF01 属和 ZC3RG03 属各一个物种。第五种细菌 CASERY01 属于疣微菌门（Verrucomicrobiota）。每个基因组在其保守基因中均含有 38–382 个框内 UAG 密码子，而 UAA 或 UGA 密码子仅有 0–2 个。研究者根据所有近缘物种具有相同氨基酸的恒定位置推断了这些 UAG 密码子的可能含义。在梭菌中，位于此类位置的 61 个 UAG 密码子中有 56 个对应的氨基酸为谷氨酸（图 1c），且与 Pfam 特征谱的比较同样支持在所检测的三种梭菌中 UAG 对应谷氨酸。这一模式也延伸至另外两个较新的基因组：它们与 ZC3RG03 聚在同一分支，且缺乏可检测到的释放因子 1（RF1）。这两个基因组各自在基因内部至少含有 1,385 个 UAG 密码子，而具有 RF1 的三个近缘物种最多只有 6 个（图 2b）。在这两个基因组高度保守的位置上，232 个 UAG 密码子中有 220 个（95%）与谷氨酸对齐，而标准谷氨酸密码子的这一比例为 98%。其余 12 个例外（其中 4 个为谷氨酰胺）超出了按标准密码子错误率预期的 4 或 5 个（<i>P</i> ≈ 0.002）。位于第四个分支上的另外三个来自黑犀牛的谱系同样缺乏可检测到的 RF1，其 UAG 密码子分别在 48/48、90/92 和 308/309 个保守位置上与谷氨酸对齐。来自同一项研究的另外三个谱系未达到相应标准，且该检验并非盲法进行。因此，尽管 CASERY01 中的对应氨基酸仍未确定，但序列比对结果支持在梭菌中 UAG 编码谷氨酸（图 2a）。

![序列比对将 UAG 密码子置于一列谷氨酸下方；柱状图显示在四种梭菌中，恒定位置上 61 个 UAG 密码子中有 56 个与谷氨酸对齐（CASERY01 尚不明确），且两个缺乏可检测到释放因子 1 的较新基因组在基因内部各自至少有 1,385 个 UAG 密码子，而具有该因子的三个近缘物种最多只有 6 个。](figures/ev-codons-chart.svg)

序列比对提示终止密码子 UAG 在五种肠道细菌中的四种里编码谷氨酸（Glu）。(a) 柱状图显示在恒定位置（即所有近缘物种共享同一种氨基酸的位置）上与谷氨酸对齐的框内 UAG 密码子百分比（从上至下分别为 11/11、27/29、13/15 和 5/6）。(b) 两个较新的基因组与 ZC3RG03 聚为一类，并缺乏可检测到的释放因子 1（负责在 UAG 处终止翻译）。每个基因组在基因内部至少含有 1,385 个 UAG 密码子，而编码该因子的三个对照近缘物种最多仅有 6 个。

> **局限性与注意事项（Limitations）**：仅凭序列比对无法排除 UAG 只是被通读或编码另一种氨基酸的可能性。在细菌 ZC3RG03 的不同组装之间，UAG 与 CAG（谷氨酰胺）发生替换的频率几乎与 GAG（谷氨酸）相同。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组组装；Pfam 特征谱；基因组分类学
- **输入（Inputs）**：基因组组装 GCA_024404275.1（马源 SFMI01，来自 BioProject PRJNA438436 <sup>[[7]](#ref-7)</sup>）、GCA_045599485.1（另一 SFMI01 物种）、GCA_030526225.1（JAUNDF01）、GCA_937907055.1 和 GCA_045628485.1（ZC3RG03），以及 GCA_949290385.1（CASERY01）。另外两个较新的基因组（GCA_061374665.1 和 GCA_062016538.1），以及作为对照的三个具有 RF1 的近缘物种。近缘物种的保守蛋白编码基因、Pfam 特征谱，以及基因组分类数据库（GTDB）R232 版本。
- **方法（Method）**：按密码子对保守基因进行比对，并使用自编程序统计框内 UAG、UAA 和 UGA 密码子数量。凡近缘物种氨基酸完全恒定的位置，均记录与 UAG 对齐的氨基酸。对于较新的基因组，若至少 95% 具有 RF1 的近缘物种共享同一种氨基酸，则该位置计为高度保守。在三种梭菌中，评估了 UAG 与 Pfam 特征谱的匹配度相对于标准谷氨酸密码子的表现。这两个较新的基因组未采用盲法检测。
- **输出（Outputs）**：每个基因组的各类框内终止密码子计数、每个被计分 UAG 对齐的氨基酸，以及三种梭菌中 UAG 对谷氨酸的相对匹配度。

</details>

### 证据 2：这五种细菌的基因组组装中同样缺乏可检测到的 RF1 基因（<i>prfA</i>），且在其中三个物种中正常位于其两侧的基因已连接在一起，提示发生了缺失。

为了区分 <i>prfA</i> 基因的真正缺失与组装缺口，研究者检查了每个基因组中该基因在近缘物种里所占据的位点。在来自 JAUNDF01 和 SFMI01 属的三种梭菌中，位于该位点两侧的基因位于同一条重叠群（contig）上且相互连接。在这两个属中，它们相距不到 50 个碱基对，而在 433 个具有 RF1 的近缘物种中则至少相距 1,056 个碱基对。只要近缘物种保留了祖先基因顺序，这种连接就更支持基因缺失而非组装缺口。这两个属的连接方式不同，提示每个梭菌分支分别独立丢失了 <i>prfA</i>，这也与一篇同样描述了这些连接处的未经同行评审的报告一致 <sup>[[6]](#ref-6)</sup>。然而，<i>prfA</i> 的缺失并不一定意味着 UAG 发生了重新分配，因为在一种缺乏 <i>prfA</i> 的昆虫共生菌中，该密码子仍然终止了 17% 的基因翻译 <sup>[[8]](#ref-8)</sup>。在这五种细菌的近缘物种中，52 个缺乏可检测到 <i>prfA</i> 的组装基因组里 UAG 同样仍作为终止密码子。相比之下，在对 13,299 个缺乏可检测到 RF1 的基因组进行的筛选中，这五种细菌本身表现出最强的跨 UAG 翻译迹象。

> **局限性与注意事项（Limitations）**：五个不完整组装基因组中未检测到该基因，并不能证明其确实丢失，因为 <i>prfA</i> 可能已转移至他处或被遗漏。在来自同一批研究的 532 个组装基因组中，也有 168 个缺乏 <i>prfA</i>，可见基因缺失现象十分常见。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：梭菌基因组；基因组分类学；维氏菌目基因组
- **输入（Inputs）**：这五种细菌的组装基因组、来自 GTDB R232 的 189,211 个细菌基因组，以及用于测定侧翼基因间距的 433 个具有 RF1 的近缘物种。
- **方法（Method）**：通过同源性检索释放因子 1 和 2 的基因，并使用 CheckM 和 CheckM2 评估组装完整度。在每个组装基因组中定位近缘物种里位于 <i>prfA</i> 两侧的基因，并与近缘物种的 <i>prfA</i> 位点进行比较。相连侧翼基因的统计属于探索性分析，而基因组位置的检验则采用了预设阈值。通过自编程序，根据序列比对跨越 UAG 继续延伸的频率，对缺乏可检测到 RF1 的 GTDB 基因组进行了排序。
- **输出（Outputs）**：每个基因组中 <i>prfA</i> 及连接结构的存在情况，以及按跨越 UAG 比对情况排列的基因组排序结果。

</details>

### 证据 3：原始宏基因组测序读段同样未能检出与这五个物种中任一物种谱系匹配的 <i>prfA</i>，但仅对其中两个物种的缺失提供了有力支持。

为了检验 <i>prfA</i> 是否仅仅是未能成功组装，研究者在包含这五种细菌的测序运行（sequencing runs）中检索了与各物种谱系匹配的 <i>prfA</i> 读段。根据各自的测序深度，若该基因存在，每个物种本应产生 24–282 条此类读段（仅使用通用基序时为 5–59 条），然而检索并未将任何读段归属到这五种细菌。相比之下，两个通用 RF1 基序在全部 73 个阳性对照中均成功检出了该基因（共 55 个基因组，每个均以其自身的 RF1 序列进行检索）。谱系特异性基序同样在 5 个对照中全部（5/5）检出了该基因，每个对照均为含有具 RF1 近缘物种的测序运行（4 个 SFMI01，1 个 CAKUFA01）。当从参考集中移除目标属时，从参考 RF1 蛋白切出的片段仍有 88–94% 被归入正确的科，而梭菌的读段则是按属进行归属的。研究者还追踪了从正常情况下位于 <i>prfA</i> 两侧的基因延伸出的读段，结果 191 条读段中有 190 条直接延伸进入了缺失 <i>prfA</i> 的位点。对于其中两种梭菌——马源 SFMI01 和 ZC3RG03——这些结果有力地排除了存在未被组装出的谱系匹配 <i>prfA</i> 的可能性。

> **局限性与注意事项（Limitations）**：序列高度分化或通过水平基因转移获得的 RF1 会逃脱基于谱系的检索。针对此类 RF1 的共现检索检验效能不足，且对于五种细菌中的三种，其缺失证据较弱。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：原始测序读段；来源测序项目
- **输入（Inputs）**：包含这五种细菌的宏基因组测序运行，其中包括 SRR24915835（JAUNDF01）和 SRR6425796（ZC3RG03 组装基因组 GCA_937907055.1 的明显来源）。用于检测灵敏度测试的 73 个阳性对照（每个为一个组装基因组配对一次测序运行）以及各自含有一个具 RF1 近缘物种的 5 次测序运行。
- **方法（Method）**：使用自编程序在读段中检索与谱系匹配的 <i>prfA</i>，并根据各物种的测序深度推算预期读段数。判定缺失的预设最低标准为预期至少 20 条读段。谱系特异性基序检索属于探索性分析。两个获得有力支持的物种仅凭单一通用基序即已超过最低标准（马源 SFMI01 预期 59 条、实测 0 条；ZC3RG03 预期 55 条、实测 1 条相关读段）。ZC3RG03 预期 282 条读段是 9 个基序的总和。另一 SFMI01 物种仅在结合谱系特异性基序后才超过最低标准（预期 28 条，不结合时为 5 条），JAUNDF01 亦是如此（预期 42 条，不结合时为 18 条）。通过在对照中检测以及从参考集中移除目标属来评估灵敏度。从侧翼基因延伸出的读段被追踪至常规的 <i>prfA</i> 位点。
- **输出（Outputs）**：每个物种观测到和预期的 <i>prfA</i> 读段数、各对照中该基因的检出情况，以及每条侧翼读段所延伸进入的序列。

</details>

### 证据 4：基因预测表明，四种梭菌中有三种还编码一种可能识别 UAG 的谷氨酸型 tRNA。

由于反密码子 CUA 可与 UAG 配对，研究者在这五个基因组中检索了编码带有该反密码子的 tRNA（即 tRNA(CUA)）的基因。结果在 ZC3RG03 和两个 SFMI01 物种中预测到了这样一个长度为 76 个核苷酸的基因，且在每个组装基因组中均为单拷贝。尽管来自不同物种且源自不同的测序项目，两个 SFMI01 物种中的基因拷贝却完全相同，而 ZC3RG03 则具有另一个版本。研究者检验了每个版本的识别元件（identity elements），即氨酰-tRNA 合成酶用来识别其所荷载 tRNA 的特征。在这两个版本中，tRNA 主体结构及 D 臂上的识别元件均符合谷氨酸 tRNA 的特征，尽管 ZC3RG03 中的受体末端并不匹配。这种与谷氨酸 tRNA 的相似性在一篇未经同行评审的报告中已有提及 <sup>[[6]](#ref-6)</sup>，并与基于保守基因比对独立推断出的谷氨酸结论相吻合。

> **局限性与注意事项（Limitations）**：与谷氨酸 tRNA 相似并不能证明该 tRNA 确实携带谷氨酸或能够识别 UAG。细菌谷氨酰-tRNA 合成酶会识别在 CUA 中已被改变的反密码子碱基 <sup>[[6]](#ref-6)</sup>，而其中两个物种可能转而连接谷氨酰胺。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：梭菌基因组；维氏菌目基因组
- **输入（Inputs）**：五种细菌的组装基因组，其中 tRNA(CUA) 基因分别位于重叠群 JAKSQG010000048.1（马源 SFMI01）、JAZRWA010000050.1（另一 SFMI01 物种）和 JAZQPK010000196.1（ZC3RG03）上。来自犀牛粪便的另外六个谱系的基因组箱（组装 PRJEB91136，读段 PRJNA532626），其中三个符合密码子分析的标准。
- **方法（Method）**：使用 ARAGORN 预测 tRNA 基因及其反密码子，并检查每个 tRNA(CUA) 是否具有谷氨酸和谷氨酰胺 tRNA 的识别元件。统计每个组装基因组中的拷贝数，并在不同组装之间比较其序列。
- **输出（Outputs）**：每个基因组中是否存在 tRNA(CUA)，及其拷贝数、长度和主体类型。

</details>

## 潜在后续研究方向

*如果部分肠道细菌丢失了释放因子 1 并重新分配了终止密码子 UAG……*

1. **噬菌体是否会将释放因子 1 带回这些细菌，从而使宿主蛋白质提前截短？** 新的遗传密码或许能使细胞免受某些病毒的侵袭，但也可能使其暴露于其他病毒之下。宏基因组表明密码子差异参与了噬菌体—宿主冲突 <sup>[[9]](#ref-9)</sup>，而且病毒可以通过提供大肠杆菌所缺乏的 tRNA 在人工重编码的大肠杆菌（<i>Escherichia coli</i>）中完成复制 <sup>[[10]](#ref-10)</sup>。向这些肠道细菌提供释放因子 1 的标准密码噬菌体可能会获得双重收益：既能在 UAG 处正确终止自身蛋白质的翻译，又能使宿主蛋白质截短。回答这一问题可以揭示，围绕遗传密码展开的噬菌体—宿主冲突是否也延伸到了天然重新分配 UAG 的细菌中。
2. **是否是具有宽容性的谷氨酰-tRNA 合成酶使不同的梭菌谱系倾向于将 UAG 识别为谷氨酸？** 遗传密码的演化可能在一定程度上具有可预测性，因为在不同的梭菌谱系中，UAG 在保守位置上大多与谷氨酸对齐。只要其合成酶仍能连接谷氨酸，改变一个反密码子碱基就可能使谷氨酸 tRNA 识别 UAG。已有研究发现，来自嗜酸氧化亚铁硫杆菌（<i>Acidithiobacillus ferrooxidans</i>）的此类酶也能够接受在该碱基处存在差异的谷氨酰胺 tRNA <sup>[[11]](#ref-11)</sup>，而另一种来自堀越氏火球菌（<i>Pyrococcus horikoshii</i>）的酶则可与人工改造的识别 UAG 的 tRNA 协同工作 <sup>[[12]](#ref-12)</sup>。这一问题的答案或许能够揭示，使用标准遗传密码的梭菌是否仅需一步突变就能在 UAG 处插入谷氨酸。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Prat et al. 2012, Proceedings of the National Academy of Sciences. “Carbon source-dependent expansion of the genetic code in bacteria.” *Acetohalobium arabaticum* decoded UAG as pyrrolysine only when grown on trimethylamine, switching off the *pyl* operon otherwise; Pyl-decoding bacteria carried in-frame TAGs in about 20% of ORFs. [Link](https://doi.org/10.1073/pnas.1218613110)
2. <a id="ref-2"></a>Rozhoňová 2024, ETH Zurich thesis, chapter 3. “The genetic code and evolution.” UAG was inferred as glutamate in 127 phage genomes, apparently throughout in 106 of them, mostly from wastewater or landfills; undiscovered prokaryotes with that code were one explanation, a phage code unlike the host’s the other. Eight from sheep rumen or mostly human gut appeared to use it in late genes, seven with a tRNA(CUA) bearing some glutamate identity elements. [Link](https://doi.org/10.3929/ethz-b-000706553)
3. <a id="ref-3"></a>Parks et al. 2025, bioRxiv (preprint). “First report of stop codon reassignment to tryptophan in members of the bacterial phylum Actinomycetota.” In 34 metagenome-assembled Eggerthellaceae genomes from the stool of mammals, including equids and primates, UGA appeared to be read as tryptophan, with release factor 2 lost and a tRNA(UCA) gene present, in at least two separate lineages. [Link](https://doi.org/10.64898/2025.12.01.691617)
4. <a id="ref-4"></a>Su et al. 2018, Proceedings of the National Academy of Sciences. “Novel genetic code and record-setting AT-richness in the highly reduced plastid genome of the holoparasitic plant *Balanophora*.” *Balanophora* plastids, with highly reduced, extremely AT-rich plastomes lacking tRNA genes for protein synthesis, reassigned TAG from stop to tryptophan in a novel genetic code. [Link](https://doi.org/10.1073/pnas.1816822116)
5. <a id="ref-5"></a>Ceriotti et al. 2026, Molecular Biology and Evolution. “Reshaping organellar translation and tRNA metabolism: the consequences of photosynthesis loss and massive horizontal gene transfer.” *Balanophora* species lacked the plastid release factor pRF1 but kept pRF2, and a mutated nuclear tRNA-Trp was proposed to read plastid UAG. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128298/)
6. <a id="ref-6"></a>ry-xu/genome-research, folder tag-bacteria, November 2026. Unreviewed public repository of work by AI agents: 12 genomes in six lineages read TAG as an amino acid, including all five here, with RF1 deletion junctions, glutamate in three Aristaeellaceae genera and glutamate-like tRNA(CUA) in two. [Link](https://github.com/ry-xu/genome-research)
7. <a id="ref-7"></a>Mach et al. 2022, Commun Biol. “Mining the equine gut metagenome: poorly-characterized taxa associated with cardiovascular fitness in endurance athletes.” Fecal shotgun metagenomes from 11 elite endurance horses yielded 372 metagenome-assembled genomes, deposited under BioProject PRJNA438436, alongside a 25-million-gene catalog. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9529974/)
8. <a id="ref-8"></a>Choi et al. 2026, ISME J. “Parallel Evolution of Bacteroidota as Long-Term Endosymbionts of Insects.” *Cerorastrobacter*, a scale-insect Bacteroidota symbiont using UGA as tryptophan, lacked *prfA* and *prfB* yet ended 17% of genes with UAG, 83% with UAA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13712303/)
9. <a id="ref-9"></a>Ivanova et al. 2014, Science. “Stop codon reassignments in the wild.” A metagenomic survey found stop codon reassignments in phages and bacteria, with evidence of infection across genetic codes and of phage–host antagonism based on code differences. [Link](https://doi.org/10.1126/science.1250691)
10. <a id="ref-10"></a>Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” Transfer RNAs encoded by viruses and mobile elements allowed viral replication in *Escherichia coli* stripped of three codons and the corresponding tRNA and release factor genes. [Link](https://doi.org/10.1038/s41586-023-05824-z)
11. <a id="ref-11"></a>Salazar et al. 2003, Proceedings of the National Academy of Sciences. “Coevolution of an aminoacyl-tRNA synthetase with its tRNA substrates.” One of two *Acidithiobacillus ferrooxidans* glutamyl-tRNA synthetases attached glutamate to the two glutamate tRNAs and to the glutamine tRNA with anticodon CUG, which shared two structural features with the glutamate tRNAs. [Link](https://doi.org/10.1073/pnas.1936123100)
12. <a id="ref-12"></a>Santoro 2003, Nucleic Acids Research. “An archaebacteria-derived glutamyl-tRNA synthetase and tRNA pair for unnatural amino acid mutagenesis of proteins in Escherichia coli.” The *Pyrococcus horikoshii* glutamyl-tRNA synthetase and a tRNA derived from archaeal glutamate tRNA sequences together suppressed UAG stop codons in *Escherichia coli*. [Link](https://doi.org/10.1093/nar/gkg903)

## 公开数据来源与 Accession

### 梭菌基因组

来自动物粪便的 SFMI01、JAUNDF01 和 ZC3RG03（Aristaeellaceae 科）肠道宏基因组组装基因组

**公开 Accession**：[`GCA_024404275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024404275.1/) · [`GCA_045599485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045599485.1/) · [`GCA_030526225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030526225.1/) · [`GCA_937907055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937907055.1/) · [`GCA_045628485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045628485.1/)

### 维氏菌目基因组

来自鸡盲肠的 CASERY01 宏基因组组装基因组

**公开 Accession**：[`GCA_949290385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949290385.1/)

### 来源测序项目

保存上述基因组箱（bins）及其测序读段的测序项目

**公开 Accession**：[`PRJNA438436`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA438436) · [`PRJNA1030165`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1030165) · [`PRJNA983076`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA983076) · [`PRJEB50943`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB50943) · [`PRJNA427653`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA427653) · [`PRJEB57055`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB57055)

### 原始测序读段

支撑 JAUNDF01 和 ZC3RG03 基因组箱（bins）的测序运行

**公开 Accession**：[`SRR24915835`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915835) · [`SRR6425796`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6425796)

### 基因组分类学

用于 RF1 普查的 GTDB 第 232 版基因组及分类体系

## 相关猜想推荐

- **[#193 — 某些 <i>Bacteroidota</i> 中的少数基因可能利用终止密码子 UGA 编码甘氨酸](../../01-genetic-codes/c193/README.zh.md)** ([English](../../01-genetic-codes/c193/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#199 — 部分基因组极小的古菌可能主要将谷氨酰胺密码子 CAG 翻译为谷氨酸](../../01-genetic-codes/c199/README.zh.md)** ([English](../../01-genetic-codes/c199/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#302 — 亮氨酸密码子 UUA 可能在黏细菌的某一演化支中充当第四个终止密码子](../../01-genetic-codes/c302/README.zh.md)** ([English](../../01-genetic-codes/c302/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#42 — 部分大型噬菌体可能将四联体 CGGN 作为单个密码子解码为亮氨酸或谷氨酸](../../01-genetic-codes/c042/README.zh.md)** ([English](../../01-genetic-codes/c042/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 26.8 KB | `90b8ddf189851957…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 20.5 KB | `344c94e1c9edbe60…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.9 KB | `e6d0b8c767ba74b0…` |

</details>

## 学术引用格式

Claude (2026). *Some gut Clostridia may have lost release factor 1 and reassigned stop codon UAG to glutamate* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/291

```bibtex
@misc{cc_291_2026,
  author = {Claude},
  title = {{Some gut Clostridia may have lost release factor 1 and reassigned stop codon UAG to glutamate}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/291}
}
```
