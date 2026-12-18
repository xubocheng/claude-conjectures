[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/156)

# 猜想 #156：小非编码 RNA Arisong 可能与一种泛素结合酶同源物形成核糖核蛋白

<sub>英文原题：The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog</sub>

> **Arisong RNA 的候选伴侣蛋白** — 寻常海绵曾多次将这一蛋白与非编码 RNA Arisong 一同丢失，且海绵基因组很少仅编码其中之一而缺失另一者。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#156`（`c156`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因进化, 酶与代谢 |
| **数据模态** | 动物, 进化, 基因与 RNA, 蛋白质, 基因组, DNA 测序读段, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（27 条 Accession） · 8 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Freshwater · Gene gain and loss · Noncoding RNA · Gene loss · Evolutionary genomics · RNA biology · ubiquitin pathway · small nuclear RNA · gene co-loss · Demosponges, glass sponges, and protists (ciliates, amoebae)</sub>

## 成立意义

泛素结合（E2）酶在负责选择靶蛋白的连接酶协助下，用泛素标记蛋白质。此前尚未发现此类连接酶包含一个专门的小非编码 RNA 家族作为亚基。若该猜想成立，许多海绵和原生生物中的 Arisong 家族 RNA 将与一种同时包含 E2 结构域和预测类连接酶折叠的蛋白质形成复合物。由此，一种负责标记蛋白质的酶便可能部分由 RNA 构建而成。

## 摘要

一些泛素连接酶能够结合 RNA <sup>[[1]](#ref-1)</sup>，其中两种连接酶可从人类非编码 RNA HOTAIR 接收底物 <sup>[[2]](#ref-2)</sup>。果蝇连接酶 MSL2 与长链非编码 roX RNA 协同发挥作用 <sup>[[3]](#ref-3)</sup>。另一种非编码 RNA Arisong 发现于纤毛虫中，形态与核内小 RNA 相似 <sup>[[4]](#ref-4)</sup>，但其蛋白伴侣一直未知。如今，在海绵基因组组装中对 Arisong 开展的广泛检索，将该 RNA 与一种被称为 E2 融合蛋白（E2-fusion protein）的候选伴侣联系起来。在该蛋白中，一个泛素结合（E2）结构域与一个预测的类连接酶折叠以及一个 RNA 识别基序相融合（Fig. 1a）。在 107 个基因组组装中，有 104 个同时存在或同时缺失该蛋白和该 RNA 的基因，且这种配对关系在原生生物中也通常成立。此外，寻常海绵曾多次同时丢失这两个基因；在 55,551 个海绵蛋白中，仅有 E2 融合蛋白在所有 7 个被判定为丢失了 Arisong 的谱系中均发生丢失（Fig. 1c）。因此，该蛋白与该 RNA 可能作为同一核糖核蛋白的组成部分而共同承担某种功能。

## 概览主图

![不同于通常不含已知 RNA 亚基的 E2 酶和连接酶，E2 融合蛋白可能与 Arisong RNA 结合形成核糖核蛋白（以虚线绘制）；柱状图显示这两个基因在海绵和原生生物中极少单独出现，且在所有 7 个被判定丢失 Arisong 的海绵谱系中仅该蛋白全部丢失。](figure.svg)

泛素结合（E2）酶的同源蛋白 E2 融合蛋白可能与非编码 RNA Arisong 形成核糖核蛋白。（a）通常的 E2 酶没有已知的 RNA 亚基，并借助独立的连接酶以泛素（Ub）标记靶蛋白；而该蛋白将一个 E2 结构域与预测的类连接酶折叠、一个 RNA 识别基序以及富含亮氨酸重复序列（未示出）连接在一起。Arisong 基因与 E2 融合基因通常同时保留或同时丢失。虚线表示推测或预测的特征。靶蛋白标记和 Arisong 结合尚未经过实验验证，且共折叠未能预测出复合物。（b）在 107 个海绵基因组组装中，55 个同时包含 Arisong 和 E2 融合基因，49 个两者皆无，3 个仅含其中之一。在 167 个原生生物基因组组装中，对应的计数分别为 90、70 和 7。（c）所有 7 个被判定丢失 Arisong 的海绵谱系也同时丢失了 E2 融合蛋白。在按与 Arisong 共同丢失次数排序的 55,551 个海绵蛋白中，排名次之的对照蛋白仅在其中 4 个谱系中丢失。在另一项对 5,513 个基因的排序中，排名次之者仅在 5 个谱系中丢失。

## 计算证据

### 证据 1：海绵基因组组装表明，E2 融合基因与 Arisong 极少彼此独立存在，且在寻常海绵中曾多次共同丢失。

研究者在 107 个海绵物种的基因组组装中检索了编码 E2 融合蛋白及 Arisong（一种预测长度约 100 个核苷酸的 RNA）的基因。其中 55 个组装同时存在这两个基因，49 个同时缺失，仅剩 3 个组装只含有其中一个基因（Fig. 2a）。这种配对关系在原生生物中也通常成立：一项调查发现 90 个组装同时拥有两个基因，70 个两者皆无，7 个仅含其中之一（Fig. 1b）。当将这些海绵置于物种树上时，未受原始测序读段推翻的寻常海绵缺失事件对应于 9 次共同丢失（Fig. 2a）。为检验如此多次的丢失是否可能出于偶然重合，研究者根据海绵蛋白与 Arisong 一同丢失的频率，对 55,551 个海绵蛋白进行了排序。该排序采用了一套部分不同的 78 个基因组组装集合，其中 7 个谱系被判定为丢失了该 RNA。所有这 7 个谱系也都丢失了 E2 融合蛋白（Fig. 2b），而其他蛋白在其中丢失的谱系均不超过 4 个（来自 7 个蛋白质组的直系同源蛋白分别进行了排序）。在另一项同样可对含旁系同源基因的基因进行评分的独立排序中，E2 融合蛋白再次以 7 次独占鳌头，5,513 个基因中排名第二的基因仅在 5 个谱系中丢失（Fig. 2b）。具有该 E2 结构域和类连接酶折叠、但缺少富含亮氨酸重复序列或 RNA 识别基序的相关蛋白，在包括 <i>Tetrahymena</i> 在内的约 18 个属中独立于 Arisong 而存在。由于 E2 融合基因与 Arisong 基因并不共线性，它们在海绵中的反复共同丢失提示两者具有共同功能。

![柱状图显示 107 个海绵组装中有 55 个同时拥有 E2 融合基因与 Arisong 基因、49 个两者皆无、3 个仅含其一，经测序读段核查后寻常海绵中存在 9 次共同丢失；条形图显示 E2 融合蛋白在所有 7 个被判定丢失 Arisong 的谱系中均发生丢失，而在 55,551 个蛋白中排名次之者仅丢失 4 次，在 5,513 个基因中排名次之者仅丢失 5 次。](figures/ev-genomes-chart.svg)

在海绵中，编码 Arisong RNA 与泛素结合酶同源物 E2 融合蛋白的基因极少彼此分离出现。（a）在 107 个基因组组装中，55 个同时包含两个基因，49 个两者皆无，2 个仅含 Arisong，1 个仅含 E2 融合基因（若采用更窄的 Arisong 检索条件，则有 19 个仅含 E2 融合基因）。箭头标示了在核查原始测序读段后推断出的寻常海绵中的 9 次共同丢失事件。（b）在一个部分不同的 78 个组装集合中，所有 7 个被判定丢失 Arisong 的谱系均丢失了 E2 融合蛋白。作为对照，在两项按与 Arisong 共同丢失次数排序的独立分析中（基因排序基于 31 个基因组），排名次之的蛋白与基因分别仅在 4 个和 5 个谱系中丢失。

> **局限性与注意事项（Limitations）**：共同丢失可能反映的是共同的代谢通路或生活方式，而非直接结合。更窄条件的 Arisong 检索使得仅含 E2 融合基因的组装从 1 个增至 19 个，因此两者的共现程度可能被高估。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海绵基因组组装；参考蛋白序列
- **输入（Inputs）**：所选 126 个海绵物种中 107 个物种的 NCBI 组装序列（GenBank 截至 2026 年 11 月）。用于排序的数据包括汇集自 7 个海绵蛋白质组的 55,551 个蛋白，以及 78 个基因组组装（其中至少 13 个不在上述 107 个组装之内）。另有来自 179 个和 196 个集合的原生生物组装，以及用于单独比较的 38 个蛋白质组。参考蛋白包括 XP_001428959.1（<i>Paramecium</i>）、XP_019849909.1（<i>Amphimedon</i>）和 KAI6655121.1（<i>Oopsacas</i>），以及来自 133 个物种的 1,255 个 Arisong 基因区域。
- **方法（Method）**：利用协方差模型（covariance model）在 1 次较窄检索和 2 次较宽泛检索中识别 Arisong 基因。在经短序列匹配预选的窗口中，判定存在的分值至少为 58.2 bits，判定缺失的分值至多为 27.6 bits（对应蛋白分值分别为 55.5 bits 和 48.1 bits）。在 77 个完整组装中，同一模型在被判定缺失 Arisong 的物种中最高分值为 <i>Sycon ciliatum</i> 的 34.6 bits 与 <i>Agelas tubulata</i> 的 34.3 bits。阈值设为 35 bits，而反向序列的得分至多为 26.4 bits。获得 55.5 bits 的蛋白匹配（<i>Spongilla lacustris</i>）位于 C 端附近，且该组装缺乏类连接酶区域。一个定制程序通过六框搜索（以每个蛋白作为独立查询序列）对丢失事件进行评分，并对在至少 85% 含有 Arisong 的寻常海绵组装中保留下来的蛋白进行排序。在该排序中，Arisong 状态按分类单元名称指派，排除了 6 个寻常海绵，并有 5 个钙质海绵或同骨海绵未予评分。
- **输出（Outputs）**：每个组装中各个基因的存在情况、按谱系统计的共同丢失事件，以及每个蛋白与 Arisong 共同丢失的次数。

</details>

### 证据 2：原始基因组测序读段提示，海绵中大多数经过检验的共同缺失并非基因组组装不完整所致。

由于不完整的基因组组装可能造成基因丢失的假象，研究者还在 18 个海绵物种的原始基因组测序读段中检索了 E2 融合基因与 Arisong。在基因组组装同时缺失这两个基因的 11 个物种中，有 10 个物种的匹配读段极少或完全缺失。这 10 个物种各自最多仅检出 1 条 E2 融合基因读段和最多 17 条 Arisong 读段，而单拷贝对照基因 <i>RPB1</i> 的读段数则高达 110–1,432 条。第二轮针对 DNA 与 RNA 测序批次的检索，在组装结果均缺失这对基因的另外 35 个物种中，发现有 33 个物种同样均未检出这两个基因。这一统计是在将其中 10 个物种中对一个或两个基因的匹配判定为弱命中或其他生物污染痕迹并予以排除后得出的。仅有的 3 个例外（第 1 轮检索中 1 个，第 2 轮检索中 2 个）经证实均同时拥有这两个基因，而非仅含其中一个。在此前组装结果仅含其中之一的全部 3 个不一致物种中，测序读段同样检出了缺失的另一基因。因此，在将原始测序读段纳入考量后，107 个海绵物种中没有任何一个物种仅含单个基因而缺失另一个（61 个同时拥有两者，46 个两者皆无，其中 43 个可在读段中得到检验）。

> **局限性与注意事项（Limitations）**：在测序读段中未检出并不必然意味着基因丢失，因为这两个基因可能已发生高度分歧而超出检测限。一项独立的测序深度检验在主阈值下支持 7 次共同丢失，但在更严格阈值下仅支持 1 次。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海绵原始基因组测序读段
- **输入（Inputs）**：来自 18 个海绵物种的基因组测序读段，包含 17 个长读长测序批次和 1 个短读长测序批次（SRR28476278）。其中包括不一致物种 <i>Eunapius fragilis</i>（ERR14749922）、<i>Haliclona vansoesti</i>（ERR15606417）和 <i>H.</i> cf. <i>arcuarius</i>（ERR14835534），以及 <i>Thenea schmidti</i>（ERR15170344）和 <i>Geodia barretti</i>（ERR15495292）。此外还检索了 1 个 <i>G. barretti</i> 深度测序文库（ERR10857169）、由另外 35 个物种的 RNA 和 DNA 测序批次组装的重叠群（contig），以及 1 个 <i>Aphrocallistes vastus</i> 测序批次（ERR11436237）的重叠群。
- **方法（Method）**：使用定制程序统计每个测序批次最多 15 Gb 数据中与来自其他属的 k-mer 相匹配的读段数。E2 融合基因的计数采用最佳匹配 k-mer 的结果，并在事后（post hoc）排除了微卫星 k-mer。测序深度检验使用完整测序批次和来自组装命中区域的较短 k-mer，并以人类 RPB1 和 RPB2 作为对照查询序列。其预先设定的主阈值要求：判定存在需基因与对照的测序深度比至少为 0.2，判定缺失则需深度比低于 0.02（且对照深度至少为 10）。此外还进行了更宽松和更严格阈值的探索性分析。
- **输出（Outputs）**：每个物种中 E2 融合基因、Arisong 及 <i>RPB1</i> 的读段计数，以及每个测序批次的判定结果（同时存在、仅存其一、两者皆无或未定）。

</details>

### 证据 3：结构域检索与结构模型表明，E2 融合蛋白将 RNA 识别基序、E2 结构域与预测的类连接酶折叠结合在一起。

为探究 E2 融合蛋白的功能，研究者将其结构域与已知的蛋白家族及结构进行了比对。泛素结合（E2）结构域在纤毛虫和部分变形虫中保留了常规的催化半胱氨酸，但在所检验的全部 7 个海绵属中，该结构域则在其上游 7 个残基处含有一个半胱氨酸。紧邻该结构域的区域未匹配到任何 Pfam 家族，然而其预测结构与一种泛素连接酶相似（Fig. 3）。来自两种海绵、一种变形虫和一种纤毛虫的该区域结构模型，均与 UBR4 的连接酶模块最为匹配，优于在 Protein Data Bank 中检索到的任何其他条目。这种相似性体现在三维折叠上（覆盖 354 个残基的 TM-score 为 0.64–0.67），而非序列水平（序列一致性仅为 11–13%）。这一类连接酶折叠又进而与富含亮氨酸重复序列和一个 RNA 识别基序（RRM）相连。U2 核内小核糖核蛋白（snRNP）也使用相同的两种元件来结合其 RNA，尽管其重复序列属于不同类型。因此，该结构域架构符合一种既能识别 RNA 又能修饰其他蛋白的蛋白质特征。

![图中分别及叠加展示了 Amphimedon E2 融合蛋白的预测中间区域与已解析的 UBR4 连接酶模块，揭示两者具有相似的折叠结构。](figures/ev-fold-structure.svg)

<i>Amphimedon</i> E2 融合蛋白的中间区域与 UBR4 的连接酶模块相似。XP_019849909.1 的 ESMFold2 预测模型（第 233–596 位残基，橙色，平均 pLDDT 为 81）与已解析模块（PDB 8BTL A 链，灰色）叠加展示，未比对部分以浅色显示。在 306 个比对残基上，按模型长度 364 个残基计算的 TM-score 为 0.65，按参考结构长度 354 个残基计算为 0.67。图示模型在 4 个模型中得分最高（TM-score 为 0.64–0.67）。

> **局限性与注意事项（Limitations）**：仅凭预测的结构域尚不能证明该蛋白能够结合 RNA 或转移泛素。共折叠未能预测出其与 Arisong 形成复合物，得分并未高于对照 RNA，不过空间位阻冲突使这一结果仅能作为反对结合的弱证据。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UBR4 连接酶模块结构；Pfam-A 蛋白家族
- **输入（Inputs）**：来自两种海绵、<i>Acrasis</i> 和 <i>Stylonychia</i> 的 E2 融合蛋白；UBR4 的 hemi-RING 和 UZI 连接酶模块（PDB 8BTL）；Pfam-A 39.0；以及 47 个 E2 区域的序列比对（不含 <i>Paramecium</i>）。用于 48 个全长蛋白共折叠模型的序列包括每个蛋白各自对应的 Arisong RNA，并以反义 RNA、随机打乱序列及 U5 RNA 作为对照。
- **方法（Method）**：使用 hmmscan 对结构域和重复序列进行分类。使用 ESMFold2 预测蛋白质结构，通过 Foldseek 在 Protein Data Bank 子集中进行检索，并以其 TM-align 模式进行比较。在 ESMFold2 中构建共折叠模型，全长以 ipTM 评分，孤立结构域则以 ipSAE 评分。针对“向导（guide）”功能的检验探究了 Arisong 的可变 5′ 臂是否模拟管家 RNA 的蛋白结合位点（380 个臂家族；预设检验）、是否匹配直系同源 mRNA（19 个组装），或是否在恒定 3′ 发夹区域之间发生交换（28 个属）。
- **输出（Outputs）**：每个模型的最佳结构匹配及 TM-score、每个蛋白的重复序列类型及半胱氨酸位置、每个共折叠模型的界面评分及空间位阻冲突情况，以及每个臂家族的匹配结果。

</details>

### 证据 4：小 RNA 测序读段初步表明 Arisong 在细胞内发生切割，产生一个出现在 <i>Paramecium</i> Piwi pull-down 样本中、但尚未与 RNA 沉默关联的片段。

研究者检索了公共小 RNA 和 tRNA 测序文库，以了解 Arisong 在细胞内的存在形式。来自一种海绵、一种变形虫和多种纤毛虫的测序读段表明，该 RNA 在其 3′ 发夹区的一个保守环（UAUUCC）内发生切割（Fig. 4a）。随后，研究者在同样编码 E2 融合蛋白的纤毛虫 <i>Paramecium</i> 中对产生的 3′ 片段进行了进一步分析。在该物种中，该片段在 Ptiwi13（介导 RNA 沉默的 Piwi 蛋白之一）的 pull-down 样本中有所富集（Fig. 4b），而其他 3 种 Piwi 蛋白对其几乎没有或完全没有偏好性。Ptiwi13 并非无差别地捕获所有 RNA：来自核内小 RNA（snRNA）的对照片段富集程度更低，而汇集的 tRNA 片段则未见富集。然而，Arisong 片段的富集倍数取决于所选用的基线对照。相对于来自 Ptiwi13 过表达株系的输入样本（input），在 19–22 个核苷酸长度的读段中，其富集倍数为 26 至 31 倍（Fig. 4b）。相比之下，相对于野生型培养物，其富集倍数仅为约 2 至 3 倍，具体数值随所统计的读段长度而异。总体而言，这些数据提示 Arisong 在细胞内经过加工处理，但尚未将其与 E2 融合蛋白关联起来。

![海绵、变形虫和纤毛虫的测序读段显示 Arisong RNA 的 UAUUCC 环中存在明显切割并产生 3′ 片段；柱状图表明该片段在三个 Paramecium Ptiwi13 pull-down 样本中达到每百万 2,811 至 3,314 条读段，相对于输入样本（108）富集 26 至 31 倍，但相对于野生型（960）仅约 3 倍。](figures/ev-pulldowns-chart.svg)

测序读段初步表明 Arisong RNA 发生切割，产生一个出现在 Piwi pull-down 样本中、但尚未与 RNA 沉默建立联系的 3′ 片段。（a）海绵、变形虫和纤毛虫的测序读段将大致切割位点定位于一个保守的发夹环中。（b）柱状图统计了 <i>Paramecium</i> 小 RNA 文库中长度为 19–22 个核苷酸的该片段读段数。Piwi 蛋白 Ptiwi13 的 3 个 pull-down 样本分别含有每百万 2,811、3,314 和 3,285 条读段，而输入样本（来自 pull-down 前的 Ptiwi13 过表达株系 RNA）为 108，野生型（来自无过表达细胞的两个文库中较大者）为 960。

> **局限性与注意事项（Limitations）**：这种看似存在的切割可能是实验假象，因为收获样本过程中的降解也会留下相同的片段。该片段与 Ptiwi13 的结合也可能是非特异性的，因为在其中一项分析中，其富集程度仅略高于某个 tRNA 片段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Paramecium</i> Piwi pull-down 数据；<i>Acanthamoeba</i> tRNA-seq 文库
- **输入（Inputs）**：<i>Paramecium</i> 小 RNA 文库（PRJEB38766、PRJEB33364），包括两个野生型文库（其中较大者作为基线），以及 Ptiwi13 和 Ptiwi14 各自的 3 个 pull-down 样本 <sup>[[5]](#ref-5)</sup> 和 1 个过表达输入样本。另有 Ptiwi08 和 Ptiwi09 的 pull-down 样本，以及 Dicer 酶 Dcr1 和 Dcl4 的敲低样本（两种血清型，各设 2 个重复）。此外还包含 1 个来自海绵 <i>Amphimedon</i> 的文库和 3 个来自变形虫 <i>Acanthamoeba</i> 的 tRNA-seq 文库（PRJNA1154650）。
- **方法（Method）**：若某条读段的前 15 个核苷酸匹配发夹区自 TCCGG 或 TTCCGG 起的序列，定制程序即将其计为 3′ 片段。丰度水平按每百万扫描读段数进行归一化。19–22 个核苷酸的窗口为事后（post hoc）选定，而与 U2、U5 和 U6 snRNA 片段的比较则使用了全部读段长度。Dicer 检验为预先设定的分析。
- **输出（Outputs）**：每个文库中 Arisong 及对照片段的丰度水平，以及它们相对于输入样本和野生型的富集倍数。

</details>

## 潜在后续研究方向

*如果 Arisong RNA 与泛素结合酶同源物 E2 融合蛋白形成复合物……*

1. **Arisong 的可变臂是否充当“诱饵”，筛选结合 RNA 的蛋白以进行泛素标记？** 泛素连接酶通常通过蛋白质表面识别靶标，但 RNA 亚基可以通过靶蛋白所结合的 RNA 来选择靶标。人类 HOTAIR RNA 可将两种蛋白带给各自的泛素连接酶 <sup>[[2]](#ref-2)</sup>，而细菌 <i>Deinococcus</i> 的一种非编码 RNA 则通过拴系蛋白辅因子来改变酶的特异性 <sup>[[6]](#ref-6)</sup>。如果 E2 融合蛋白结合 Arisong 恒定的 3′ 发夹区，那么每个可变的 5′ 臂都可能捕获不同的靶蛋白。臂特异性的靶蛋白或许能揭示，一种酶如何随着 RNA 基因的复制与分化而不断获得新底物。
2. **细胞是否通过切割 Arisong 的保守环来关闭 E2 融合蛋白的活性？** 若泛素标记依赖于 RNA，核糖核酸酶便可能直接调控蛋白质命运。结合的 RNA 似乎能够激活人类泛素连接酶 TRIM25 <sup>[[7]](#ref-7)</sup>，Arisong 或许也以类似方式激活 E2 融合蛋白。该蛋白同时具有 RNA 识别基序和富含亮氨酸重复序列，而类似的组合可在人类剪接体中结合发夹环 <sup>[[8]](#ref-8)</sup>，因此切割 Arisong 的环可能会阻碍这种结合。由于海绵、变形虫和纤毛虫均显示出这种切割的初步迹象，解答这一问题或将揭示一种古老的真核生物调控开关。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hildebrandt et al. 2017, Scientific Reports. “Interaction profiling of RNA-binding ubiquitin ligases reveals a link between posttranscriptional regulation and the ubiquitin system.” Mapped stable interactors of six human RNA-binding ubiquitin ligases, noting at least 26 putative RING-type ligases grouped by RNA-binding domain, revealing links between RNA processing and ubiquitin machinery. [Link](https://doi.org/10.1038/s41598-017-16695-6)
2. <a id="ref-2"></a>Yoon et al. 2013, Nature Communications. “Scaffold function of long non-coding RNA HOTAIR in protein ubiquitination.” In human cells, HOTAIR bound E3 ligases Dzip3 and Mex3b and their substrates Ataxin-1 and Snurportin-1, promoting their ubiquitination and degradation. [Link](https://doi.org/10.1038/ncomms3939)
3. <a id="ref-3"></a>Valsecchi et al. 2021, Nature. “RNA nucleation by MSL2 induces selective X chromosome compartmentalization.” [Link](https://doi.org/10.1038/s41586-020-2935-z)
4. <a id="ref-4"></a>Jung et al. 2011, Nucleic Acids Research. “Exploiting *Oxytricha trifallax* nanochromosomes to screen for non-coding RNA genes.” Screening *Oxytricha trifallax* nanochromosomes lacking protein-coding genes found few novel ncRNA genes but identified a new small RNA family, Arisong RNAs, resembling snRNAs. [Link](https://doi.org/10.1093/nar/gkr501)
5. <a id="ref-5"></a>Drews et al. 2021, RNA Biology. “Two Piwis with Ago-like functions silence somatic genes at the chromatin level.” Produced the *Paramecium* Ptiwi13 and Ptiwi14 pull-downs and reported that Ptiwi13 also enriches rRNA and snRNA fragments. [Link](https://doi.org/10.1080/15476286.2021.1991114)
6. <a id="ref-6"></a>Chen et al. 2013, Cell. “An RNA Degradation Machine Sculpted by Ro Autoantigen and Noncoding RNA.” In *Deinococcus radiodurans*, a noncoding Y RNA tethered the RNA-binding protein Rsr to a ribonuclease, adapting the enzyme to degrade structured RNAs. [Link](https://doi.org/10.1016/j.cell.2013.02.037)
7. <a id="ref-7"></a>Sanchez et al. 2018, Journal of Molecular Biology. “TRIM25 Binds RNA to Modulate Cellular Anti-viral Defense.” RNA binding modulated the ubiquitination activity of human TRIM25 in vitro, and the results, taken with other studies, indicated enhancement through allosteric effects or clustering. [Link](https://doi.org/10.1016/j.jmb.2018.10.003)
8. <a id="ref-8"></a>Price et al. 1998, Nature. “Crystal structure of the spliceosomal U2B″–U2A′ protein complex bound to a fragment of U2 small nuclear RNA.” The human spliceosomal protein U2B″ bound a hairpin loop of U2 RNA only together with U2A′, whose leucine-rich repeats contacted the RNA-binding domain of U2B″. [Link](https://doi.org/10.1038/29234)

## 公开数据来源与 Accession

### 参考蛋白序列

<i>Paramecium</i>、<i>Amphimedon</i> 和 <i>Oopsacas</i> 的 E2 融合蛋白

**公开 Accession**：[`XP_001428959.1`](https://www.ncbi.nlm.nih.gov/protein/XP_001428959.1) · [`A0BSP4`](https://www.uniprot.org/uniprotkb/A0BSP4) · [`XP_019849909.1`](https://www.ncbi.nlm.nih.gov/protein/XP_019849909.1) · [`KAI6655121.1`](https://www.ncbi.nlm.nih.gov/protein/KAI6655121.1)

### 海绵原始基因组测序读段

用于存在与缺失检验的 18 个海绵物种的全基因组测序读段批次

**公开 Accession（共 18 条）**：[`ERR14749974`](https://www.ebi.ac.uk/ena/browser/view/ERR14749974) · [`ERR16680695`](https://www.ebi.ac.uk/ena/browser/view/ERR16680695) · [`ERR15606417`](https://www.ebi.ac.uk/ena/browser/view/ERR15606417) · [`SRR37881881`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37881881) · [`ERR15170344`](https://www.ebi.ac.uk/ena/browser/view/ERR15170344) · [`ERR13510315`](https://www.ebi.ac.uk/ena/browser/view/ERR13510315) …

<details>
<summary>展开全部 18 条公开数据 Accession</summary>

[`ERR14749974`](https://www.ebi.ac.uk/ena/browser/view/ERR14749974) · [`ERR16680695`](https://www.ebi.ac.uk/ena/browser/view/ERR16680695) · [`ERR15606417`](https://www.ebi.ac.uk/ena/browser/view/ERR15606417) · [`SRR37881881`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37881881) · [`ERR15170344`](https://www.ebi.ac.uk/ena/browser/view/ERR15170344) · [`ERR13510315`](https://www.ebi.ac.uk/ena/browser/view/ERR13510315) · [`ERR15495292`](https://www.ebi.ac.uk/ena/browser/view/ERR15495292) · [`ERR12015695`](https://www.ebi.ac.uk/ena/browser/view/ERR12015695) · [`ERR14835534`](https://www.ebi.ac.uk/ena/browser/view/ERR14835534) · [`ERR15677628`](https://www.ebi.ac.uk/ena/browser/view/ERR15677628) · [`ERR12666651`](https://www.ebi.ac.uk/ena/browser/view/ERR12666651) · [`SRR28476278`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28476278) · [`ERR15170360`](https://www.ebi.ac.uk/ena/browser/view/ERR15170360) · [`ERR14708143`](https://www.ebi.ac.uk/ena/browser/view/ERR14708143) · [`ERR14749922`](https://www.ebi.ac.uk/ena/browser/view/ERR14749922) · [`ERR14842676`](https://www.ebi.ac.uk/ena/browser/view/ERR14842676) · [`ERR13605529`](https://www.ebi.ac.uk/ena/browser/view/ERR13605529) · [`ERR13382532`](https://www.ebi.ac.uk/ena/browser/view/ERR13382532)

</details>

### 海绵基因组组装

归档名为 <i>Pleroma turbinatum</i> 的基因组组装，按序列归类于六放海绵

**公开 Accession**：[`GCA_965278805.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965278805.2/)

### <i>Acanthamoeba</i> tRNA-seq 文库

用于统计 Arisong 读段起始位置的 3 个 <i>Acanthamoeba</i> tRNA-seq 文库

**公开 Accession**：[`PRJNA1154650`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1154650)

### <i>Paramecium</i> Piwi pull-down 数据

<i>Paramecium</i> Ptiwi13 和 Ptiwi14 的 pull-down 样本、输入样本、野生型及 Dicer 敲低样本

**公开 Accession**：[`PRJEB38766`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38766) · [`PRJEB33364`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB33364)

### UBR4 连接酶模块结构

人类 UBR4 的 hemi-RING 和 UZI 模块，为预测折叠在 Protein Data Bank 中的最佳匹配

**公开 Accession**：[`8BTL`](https://www.rcsb.org/structure/8BTL)

## 相关猜想推荐

- **[#175 — 部分真菌和原生生物的剪接体内含子可能含有催化自身剪接的 RNA](../../03-splicing/c175/README.zh.md)** ([English](../../03-splicing/c175/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#273 — 人类缺失的五个内耳毛细胞基因可能在其他哺乳动物中反复共同丢失](../../08-animals-and-humans/c273/README.zh.md)** ([English](../../08-animals-and-humans/c273/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#226 — 钙质海绵中部分非连锁基因可能通过反式剪接共享 3′ 编码外显子](../../03-splicing/c226/README.zh.md)** ([English](../../03-splicing/c226/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#35 — 海绵与刺胞动物的共同祖先可能保留了组氨酸生物合成通路](../../08-animals-and-humans/c035/README.zh.md)** ([English](../../08-animals-and-humans/c035/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.1 KB | `4adb3573335578a6…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 554.0 KB | `28b19fa0607e3731…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 22.8 KB | `ca5a22e6a649009a…` |
| [`figures/ev-pulldowns-chart.svg`](./figures/ev-pulldowns-chart.svg) | 证据/实验配图 | 55.6 KB | `8379513f3b8c8618…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.1 KB | `cb23e2952fc8a422…` |

</details>

## 学术引用格式

Claude (2026). *The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/156

```bibtex
@misc{cc_156_2026,
  author = {Claude},
  title = {{The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/156}
}
```
