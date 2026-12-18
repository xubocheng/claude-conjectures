[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/78)

# 猜想 #78：部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化

<sub>英文原题：Some giant phages may diversify a protein by copying stored DNA cassettes into its gene</sub>

> **巨型噬菌体中的盒式序列阵列** — 五个完整噬菌体基因组各自携带约 110–130 个盒式序列，且一个大型基因的可变区通常与其中某个储存的盒式序列几乎完全匹配。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#78`（`c078`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 基因组重排 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 5 个数据来源（18 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · Recombination · Tandem repeats · Retroelements · Virology · Comparative genomics · jumbo phage · variable loop · cassette array</sub>

## 成立意义

许多噬菌体通过对单个模板进行易错复制来修改对应基因，从而依靠突变产生新的蛋白变体。如果该猜想成立，那么某一演化支的巨型噬菌体则会改用另一套机制：将大量现成的变体作为被称为“盒式序列（cassettes）”的 DNA 片段储存起来形成序列库。将一整个盒式序列复制到基因中，即可用储存的版本替换蛋白质中的相应区段。由此，部分病毒将与某些细菌用以改变自身抗原的策略不谋而合。

## 摘要

储存的 DNA 片段（即盒式序列，cassettes）能够使莱姆病和梅毒病原菌的基因发生多样化 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而部分前噬菌体也被认为能够通过倒位在储存片段之间进行切换 <sup>[[3]](#ref-3)</sup>。相比之下，许多噬菌体则通过对单个模板进行易错逆转录来使基因多样化 <sup>[[4]](#ref-4)</sup>（图 1a）。包括基因组大于 200 kb 的巨型噬菌体在内的其他噬菌体 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，其逆转录酶基因旁也可能携带由非编码片段组成的阵列 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。如今，来自反刍动物和骆驼的宏基因组组装结果揭示了巨型噬菌体的一个演化支，其序列阵列反而具备编码潜力。在所检视的每个完整基因组中，这些阵列均包含约 100–130 个盒式序列，其中几乎所有序列在某一阅读框内均不含终止密码子。这些盒式序列同样出现在一个大型基因的可变区中：在该可变区的 17 个变体中，有 13 个与同一样本中某个盒式序列的序列一致性达到至少 95%（图 1b）。因此，该演化支的噬菌体可能通过重组或邻近逆转录酶的作用，将现成的变体完整地从阵列复制到该基因中，从而使所编码的蛋白质实现多样化（图 1a）。

## 概览主图

![许多噬菌体将一个模板连同复制错误一起拷入基因，而某一巨型噬菌体演化支则储存约 110–130 个盒式序列并可能将其完整复制到单个基因中以产生现成的蛋白变体；柱状图显示 17 个基因变体中有 13 个（而随机打乱变体为 0 个）与盒式序列匹配，且所分析的 102 个盒式序列中有 96 个不含终止密码子，而打乱后仅 2–10 个。](figure.svg)

来自反刍动物和骆驼的某一巨型噬菌体演化支可能通过复制储存的 DNA 片段（盒式序列）使蛋白质实现多样化。(a) 许多噬菌体通过对单个模板进行易错逆转录来产生基因变体。该演化支则可能通过重组或逆转录，将整个盒式序列复制到某个大型基因的可变区中。符号代表不同的序列，实线标示观测到的特征，虚线标示推测的步骤与产物。(b) 在该巨型噬菌体可变区的 17 个变体中，有 13 个与同一样本中某个盒式序列的核苷酸一致性至少达到 95%，而随机打乱的变体（对照）最高仅达到 66%。这些匹配尚不足以确定复制的方向。(c) 在该巨型噬菌体参考基因组中，所分析的 102 个盒式序列中有 96 个在某一阅读框内不含终止密码子，而在五个基因组各自随机打乱的盒式序列（对照）中仅有 2–10 个不含终止密码子。对照柱显示其中的最高计数。

## 计算证据

### 证据 1：来自某一巨型噬菌体演化支的五个完整基因组各自储存约 110–130 个盒式序列，其中几乎所有序列在某一阅读框内均不含终止密码子。

这些基因组代表来自山羊和鹿宏基因组的四个谱系，每个基因组均包含 8–10 个串联盒式序列阵列。在参考基因组中，102 个盒式序列中有 96 个在某一阅读框内不含终止密码子（图 1c），其余基因组也呈现出相近的比例。相比之下，每个基因组中在其他阅读框内不含终止密码子的盒式序列仅有 1–11 个，而在序列被随机打乱后也仅有 2–10 个不含终止密码子。相邻的盒式序列彼此并不处于同一阅读框内，因此单个阵列并不编码一条连续的重复蛋白质。然而，就单个盒式序列而言，大多数都能够填入一个大型基因的可变区而不致截断其编码的蛋白质。在所有检视的六条长重叠群（contigs）中，该可变区均位于一个完整逆转录酶基因 5 kb 范围内——该酶正具备复制这些盒式序列的潜能。尽管各阵列距离较远，存在因组装错误而与该大型基因连接在一起的可能性，但在所有四个谱系中，距离最近的阵列均位于该可变区约 13 kb 处，且除了存在一处倒位外，各阵列的排列顺序完全一致。鉴于组装错误不应在同一位置反复出现，这种保守的基因组排布支持该基因与这些阵列同属于同一个基因组。

> **局限性与注意事项（Limitations）**：不含终止密码子的盒式序列也可能是从该基因反向复制到阵列中，而非从阵列复制进入基因。组装错误仍有可能存在：错误拼接也可能保留这种排布特征，且在 6 个基因变体中，有 2 个的位置缺乏测序读长（reads）支持。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4 噬菌体基因组；ENA 宏基因组组装序列；SPIRE 宏基因组组装序列
- **输入（Inputs）**：来自包含 77 条重叠群的同一数据集中的五个完整基因组（长度至少 230 kb），由两种组装器生成并代表四个谱系（k-mer 相似度为 0.959–0.968）。五个基因组之一为参考噬菌体的第二次组装结果，该参考噬菌体的基因组编号为 IMGVR_UViG_3300018494_000083。
- **方法（Method）**：使用自定义程序识别盒式序列，并统计其在三个阅读框及序列打乱后的终止密码子数量。随后在基因组之间比较可变区与阵列的顺序及间距，该检验是在观察到变体与盒式序列匹配之后才设定的。如果在三个或以上相似度低于 97% 的谱系中，可变区至最近阵列的距离偏差在 10% 以内，则判定该排布为保守。
- **输出（Outputs）**：每个基因组中除每个阵列最后一个之外的盒式序列计数，按基因组和阅读框统计的不含终止密码子的盒式序列计数，以及各谱系中可变区至各阵列的距离。

</details>

### 证据 2：短读长组装结果表明，一个大型基因的可变区通常与某个储存的盒式序列几乎完全匹配，这与盒式序列作为供体的预期相符。

研究人员将该区域的不同序列变体逐一与该巨型噬菌体演化支的盒式序列进行了比对。在 17 个变体中，有 13 个与同一样本中某个盒式序列的核苷酸一致性至少达到 95%，而随机打乱的变体最高仅达到 66%（图 2a）。另一项针对该演化支全长重叠群的独立检索使用了 15 个不同变体，其中有 3 个仅在该大型基因之外出现。在这 15 个变体中，有 12 个与某个储存序列的匹配一致性达到至少 95%，其中 9 个位于其自身的重叠群上，另外 3 个则仅存在于另一谱系中。在五个完整基因组（其中部分还含有第二个可变区）中，8 次基因组内比对中有 7 次变体匹配了自身基因组的某个盒式序列，而 32 次跨基因组比对中仅有 6 次匹配了其他基因组的盒式序列（图 2b）。即便是几乎完全相同的基因组，有时也会携带不同的变体：在两只山羊体内，尽管主导噬菌体在可变区和阵列之外的 231,112 个位点中仅存在 7 处差异，却携带着截然不同的变体；然而，这两个样本中都储存有这两种变体的拷贝，且来自另外两只山羊的噬菌体也表现出同样的模式。同样地，在反刍动物肠道的原始读长中，115 个低频变体中有 85 个在同一测序批次（run）中存在末端 22 个碱基完全一致的储存拷贝（另外两项统计中的比例分别为 62% 和 51%，而在同一项目或研究组的其他测序批次中则分别为 12% 和 19%）。如果变体是从该基因捕获进入阵列，或从带有相同盒式序列的菌株中引入，也可能产生此类匹配。然而，低频变体在一个五碱基基序（five-base motif）处接入可变区的频率高于预期，且需要该基序来完成拼接的盒式序列均保守保留了这一基序。在这些盒式序列的 64 个类群中，该基序内的一个同义位点仅在 6 个类群中发生变异，而在其他两类盒式序列中，该位点发生变异的类群分别达到 57 个中的 31 个和 189 个中的 71 个。无论是“捕获”还是“引入”假说，均无法解释这种保守性。

![在巨型噬菌体大型基因与盒式序列的示意图下方，柱状图显示 17 个变体中有 13 个与某个储存的盒式序列具有至少 95% 的一致性，而打乱的变体最高仅为 66%；且在自身基因组内 8 次比对中有 7 次匹配盒式序列，而在另一基因组间 32 次比对中仅有 6 次匹配。](figures/ev-matches-chart.svg)

在巨型噬菌体中，一个大型基因的可变区通常与某个储存的 DNA 片段（盒式序列）相匹配，这与盒式序列作为供体的预期一致，尽管复制方向仍未最终确定。符号代表不同的序列。(a) 在该区域的 17 个变体中，有 13 个（76%）与同一样本中某个盒式序列的核苷酸一致性达到至少 95%，而打乱的变体（对照）最高仅达 66% 的一致性。(b) 在五个完整基因组中，变体在 8 次比对中有 7 次（88%）匹配自身基因组的某个盒式序列，而在 32 次比对中有 6 次（19%）匹配其他基因组的盒式序列（对照）。

> **局限性与注意事项（Limitations）**：序列匹配并不能确定复制的方向，因为盒式序列也有可能是从该基因中被捕获而来。在另一种瘤胃噬菌体中，20 个变体中仅有 2 个匹配储存序列，而预期约为 8 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4 噬菌体基因组；ENA 宏基因组组装序列；SPIRE 宏基因组组装序列
- **输入（Inputs）**：来自 IMG/VR v4、ENA（PRJEB103316、PRJEB103709）、SPIRE（PRJEB94183、PRJEB91800、PRJEB91474）以及 Logan 的短读长组装序列。15 个变体的统计使用了来自山羊、绵羊和鹿宏基因组的一个包含 77 条重叠群的数据集（其中 61 条为互异序列，主要属于同一种噬菌体）。来自四个谱系的五个完整基因组贡献了八个可变区。同时还检验了另外 10 个变体（来自山羊、绵羊、骆驼和动物园样本）、用于捕获检验的 23 个基因组、四对几乎完全相同的噬菌体（一对来自牛，三对来自山羊，包括 SRR39703830 和 SRR39703837），以及来自 97 个项目的最多 533 个公开反刍动物肠道测序批次的原始读长。
- **方法（Method）**：依据两侧恒定侧翼序列界定变体，并将其与自定义程序识别出的盒式序列进行比对；针对上述 17 个变体，则与屏蔽了可变区后的同一样本重叠群进行比对。这 17 个变体汇总了对更多公开测序批次组装结果的两项统计。第一项统计在组装出至少 215 kb 该噬菌体序列的测序批次（SRR34967000、SRR39703805、SRR39703832、SRR39703947、SRR39704138、SRR39704169、SRR39704189）中，为 7 个不同变体中的 6 个找到了匹配。第二项统计为另外 10 个变体（SRR24653631、SRR24653645、SRR24653676、SRR24653831、SRR24653835、SRR29277948、SRR29277958、SRR29277959、SRR29277971、ERR11635919）中的 7 个找到了匹配，该项统计预设了 70% 的阈值。使用 edlib 将 15 个变体检索比对至所有可变区均被屏蔽的完整重叠群。针对与可变区末端最多共享两个碱基的盒式序列所产生的变体，将其数量与“假定已观测到的变体必须补全该五碱基基序中四到五个碱基”时的预期数量进行比较；该基序与逆转录酶基因旁的一段序列相匹配。为检验捕获假说，将新获得及保留的盒式序列与近缘物种的变体进行了比对。关于同一重叠群上存在拷贝的检验为预先设定，但评分标准为事后确定。
- **输出（Outputs）**：每个不同变体在自身重叠群及整个演化支上的最佳一致性、各可变区在基因组内和基因组间的匹配数，以及随机打乱变体的最大一致性。

</details>

### 证据 3：原始宏基因组短读长数据显示，出现在可变区中的盒式序列大多储存在同一样本内，且可变区在样本内的多样性高于阵列。

为鉴定每个样本中的变体，研究人员将从恒定侧翼进入可变区的读长与整个巨型噬菌体演化支的盒式序列进行了比对。五个山羊测序批次中有三个产生了至少 10 次匹配，在这些批次中几乎每一次匹配都指向样本自身的某个盒式序列（分别为 60 条中的 59 条、17 条中的 17 条以及 30 条中的 30 条读长）。而将侧翼与反向盒式序列或盒式序列内部片段拼接而成的对照序列未匹配到任何读长。这些读长还揭示了单一样本内部的多样性：在可变区中，19% 的观测序列（149 条中的 28 条）不同于该样本中最常见的序列，而在阵列起始处这一比例仅为 6%（1,153 条中的 69 条）。如果每个变体分别属于不同的噬菌体株系，那么附近用于区分株系的单核苷酸多态性（SNPs）就应当能够预测对应的变体。在六个肠道样本中，这些 SNPs 相互之间的预测准确率达到 98%。然而，它们预测变体的准确率仅为 59%，略高于随机打乱后的水平（53%）。因此，可变区附近存在差异的株系并不能解释其大部分多样性。

> **局限性与注意事项（Limitations）**：具有共享阵列和相似可变区侧翼的混合株系仍有可能解释这种多样性。在九个山羊和鹿的测序批次中，可变区相对于阵列所呈现出的额外多样性主要取决于测序深度最高的那个样本。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：山羊和鹿测序读长
- **输入（Inputs）**：读长匹配数统计自 PRJNA723432 中的五个山羊测序批次（SRR14556454、SRR14556460、SRR14556495、SRR14556505、SRR14556516）、检验之外的第六个山羊批次（SRR14556491）以及一个鹿测序批次（SRR12529367）。多样性则在包含约 70 个短读长测序批次的数据中单独进行了检验。使用山羊结肠样本 SRR34966999 开展了单株系检验。
- **方法（Method）**：利用将左侧翼最后 15 个核苷酸与每个盒式序列前 30 个核苷酸相连接的 45-mers 来识别读长。该检验是在计数读长之前预先设定的，但发生在观察到组装序列中的匹配之后。采用自定义程序以相同方式统计每个可变区以及阵列起始处的序列。针对每一个区分株系的 SNP 等位基因，将其旁最常见变体所占的比例与随机打乱后的数据进行比较（共计 154 次观测）。
- **输出（Outputs）**：每个测序批次中匹配样本自身或其他样本盒式序列的读长数，以及不同于最常见序列的观测序列所占比例。

</details>

### 证据 4：来自牛的纳米孔（Nanopore）长读长将盒式序列阵列定位于噬菌体 DNA 内部，并定位于该大型基因之外的第二个可变区旁。

由于短读长组装可能会将来自不同株系的 DNA 拼接在一起，研究人员利用各自源自单个 DNA 分子的纳米孔（nanopore）长读长对基因组排布进行了核查。韩牛（Hanwoo cattle）混合粪便样本产生了 80 条长度至少为 3 kb、且能够比对到该巨型噬菌体演化支重叠群的读长，其中没有任何读长与组装顺序相冲突。其中一条 15.8 kb 的 DNA 分子同时携带该大型基因、其可变区及相邻序列，排列方式与组装结果完全一致。在 38 个 DNA 分子上，一个由四个或更多盒式序列组成的阵列位于噬菌体序列内部。有 5 个分子在第二个可变区旁携带了这样的阵列，且每个分子上的该可变区都包含不同的变体。因此，这些读长支持了组装所得的基因组排布，并在牛样本中将第二个可变区与某个阵列在物理上连接起来。

> **局限性与注意事项（Limitations）**：这些读长仍过短，无法将该大型基因与某个阵列直接连接起来。12 个牛变体中没有一个能与同一条读长上的盒式序列相匹配，不过每条读长仅携带了单个基因组 100 多个盒式序列中的 5–10 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：韩牛纳米孔长读长
- **输入（Inputs）**：韩牛混合粪便的五个纳米孔测序批次（PRJNA1522089，SRR40466148 至 SRR40466152；总数据量 367 Gb，平均读长 0.6–2.0 kb），从中检索到 187 条长度至少为 3 kb 的读长。此外还检索了 Logan 索引的 14,901 个非人源长读长宏基因组测序批次、安格斯牛（Angus cattle）纳米孔长读长，以及约 660 Gb 的其他长读长和 Hi-C 数据。短读长覆盖度在山羊测序批次 SRR14556454 中测定。
- **方法（Method）**：将读长比对至该演化支的重叠群，若同一条读长的不同区段在重叠群上的距离偏差超过 3 kb，则判定该读长存在冲突。一条有效连接读长需要在可变区之外至少包含三个串联盒式序列，同时包含该大型基因位于可变区左侧的至少 300 个核苷酸或右侧的至少 200 个核苷酸。为容许纳米孔测序误差，同一条读长上的变体与盒式序列在一致性达到 90% 或以上时即判定为匹配。
- **输出（Outputs）**：比对上的读长数与冲突读长数、携带阵列或可变区的分子数，以及每个变体与同一条读长上盒式序列的最佳一致性。

</details>

## 潜在后续研究方向

*如果某一支巨型噬菌体通过复制储存的 DNA 盒式序列来实现蛋白质多样化……*

1. **储存的盒式序列能否帮助噬菌体追踪在多种周期性表面类型之间切换的细菌宿主？** 噬菌体与宿主的协同进化对“重新启用旧变体”的依赖程度，或许不亚于“发明新变体”。在肠道细菌 <i>Bacteroides thetaiotaomicron</i> 中，可切换的荚膜决定了哪些噬菌体能够感染宿主 <sup>[[9]](#ref-9)</sup>，而某些 <i>Campylobacter</i> 噬菌体则通过开启和关闭受体结合蛋白来应对宿主的受体切换 <sup>[[10]](#ref-10)</sup>。如果这种可变蛋白负责结合细菌，那么每当其靶标细菌表面重新出现时，对应的变体就会随之扩散——这或许可以解释为何两只山羊体内几乎完全相同的巨型噬菌体却携带着不同的变体。回答这一问题，将有助于揭示盒式序列是否记录了噬菌体祖先曾经遭遇过的细菌表面类型。
2. **该噬菌体的逆转录酶是否从一条 RNA 读取盒式序列，并从另一条 RNA 读取其目标插入位点？** 将“复制什么内容”与“插入到哪里”相分离，将为病毒提供一种模块化的基因改写方式。一种细菌逆转录酶通过在单条 RNA 内部跳跃来构建抗病毒基因 <sup>[[11]](#ref-11)</sup>，而一种逆转录病毒的逆转录酶则能够在短匹配序列处实现不同 RNA 之间的跳跃 <sup>[[12]](#ref-12)</sup>。如果该噬菌体的酶负责复制盒式序列，它或许会先从与可变基因匹配的 RNA 上起始合成，随后在部分盒式序列拼接处所用的那个五碱基基序处跳跃至盒式序列 RNA。这一答案有望揭示由独立靶向 RNA 引导的基因转换机制。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Zhang et al. 1997, Cell. “Antigenic Variation in Lyme Disease *Borreliae* by Promiscuous Recombination of VMP-like Sequence Cassettes.” Lyme disease borreliae underwent antigenic variation through promiscuous recombination of VMP-like sequence cassettes. [Link](https://doi.org/10.1016/s0092-8674%2800%2980206-8)
2. <a id="ref-2"></a>Addetia et al. 2020, mBio. “Estimation of Full-Length TprK Diversity in *Treponema pallidum subsp. pallidum*.” Deep sequencing of clinical *Treponema pallidum* identified 53 *tprD*-flanking donor sites combining up to three segments per *tprK* variable region, implying 10^13–10^18 potential variants. [Link](https://doi.org/10.1128/mbio.02726-20)
3. <a id="ref-3"></a>Mavrich et al. 2018, Scientific Reports. “Characterization and induction of prophages in human gut-associated *Bifidobacterium* hosts.” Some *Bifidobacterium* prophages carry a putative inversion system that varies the end of a receptor-binding protein among stored sequences. [Link](https://doi.org/10.1038/s41598-018-31181-3)
4. <a id="ref-4"></a>Roux et al. 2021, Nature Communications. “Ecology and molecular targets of hypermutation in the global microbiome.” Across >30,000 metagenomic elements, error-prone, adenine-biased reverse transcription of a single template region diversified C-terminal C-type lectin-fold variable regions in phage and cellular target proteins. [Link](https://doi.org/10.1038/s41467-021-23402-7)
5. <a id="ref-5"></a>Al-Shayeb et al. 2020, Nature. “Clades of huge phages from across Earth’s ecosystems.” Hundreds of phage genomes over 200 kb, up to 735 kb, were reconstructed from diverse ecosystems, 35 curated to completion, forming ten phylogenetic clades. [Link](https://doi.org/10.1038/s41586-020-2007-4)
6. <a id="ref-6"></a>Devoto et al. 2019, Nature Microbiology. “Megaphages infect *Prevotella* and variants are widespread in gut microbiomes.” Complete >540 kb *Prevotella* megaphage genomes differed by insertions/deletions of sequence blocks within gene central regions, alongside whole-gene and intergenic indels and recombination. [Link](https://doi.org/10.1038/s41564-018-0338-9)
7. <a id="ref-7"></a>Yoon et al. 2026, bioRxiv. “Autonomous AI agents discover reverse transcriptases with tandem repeat arrays.” It described jumbo-phage reverse transcriptases beside arrays of about 200-nucleotide noncoding units, whose role as templates is untested. [Link](https://doi.org/10.64898/2026.10.05.755809)
8. <a id="ref-8"></a>Li et al. 2026, bioRxiv. “Coevolutionary mining of prokaryotic non-coding elements with a genome language model.” In prophages, UG27 reverse transcriptase systems encode arrays of varied noncoding RNAs that template short DNA hairpins. [Link](https://doi.org/10.64898/2026.09.22.753630)
9. <a id="ref-9"></a>Porter et al. 2020, Nature Microbiology. “Phase-variable capsular polysaccharides and lipoproteins modify bacteriophage susceptibility in Bacteroides thetaiotaomicron.” Phase-variable capsular polysaccharides of *Bacteroides thetaiotaomicron* dictated phage tropism, and phage predation selected for expression of nonpermissive capsules. [Link](https://doi.org/10.1038/s41564-020-0746-5)
10. <a id="ref-10"></a>Sørensen et al. 2021, Cell Reports. “Campylobacter phages use hypermutable polyG tracts to create phenotypic diversity and evade bacterial resistance.” *Fletchervirus* phages of *Campylobacter* switched expression of two of four receptor-binding proteins through hypermutable tracts, creating a subpopulation that infected hosts when the phase-variable receptor was not expressed. [Link](https://doi.org/10.1016/j.celrep.2021.109214)
11. <a id="ref-11"></a>Tang et al. 2024, bioRxiv. “De novo gene synthesis by an antiviral reverse transcriptase.” Bacterial DRT2 antiviral systems built a protein-coding gene by reverse transcription, with programmed template jumping on a noncoding RNA. [Link](https://doi.org/10.1101/2024.05.08.593200)
12. <a id="ref-12"></a>Zhang and Temin 1993, Science. “Rate and Mechanism of Nonhomologous Recombination During a Single Cycle of Retroviral Replication.” In retrovirus vectors, reverse transcription switched at a low rate from the viral RNA to a chimeric viral-cellular RNA, frequently at a short region of sequence identity. [Link](https://doi.org/10.1126/science.8421784)

## 公开数据来源与 Accession

### IMG/VR v4 噬菌体基因组

来自反刍动物肠道宏基因组的参考巨型噬菌体基因组（IMGVR_UViG_3300018494_000083）

### ENA 宏基因组组装序列

包含该演化支重叠群的山羊、绵羊和鹿肠道宏基因组公开短读长组装序列

**公开 Accession**：[`PRJEB103316`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB103316) · [`PRJEB103709`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB103709)

### SPIRE 宏基因组组装序列

包含该噬菌体演化支更多重叠群的公开宏基因组组装序列

**公开 Accession**：[`PRJEB94183`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB94183) · [`PRJEB91800`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91800) · [`PRJEB91474`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91474)

### 山羊和鹿测序读长

用于覆盖度测定和可变区读长计数的山羊与鹿肠道宏基因组原始短读长

**公开 Accession**：[`SRR14556454`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556454) · [`SRR14556460`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556460) · [`SRR14556491`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556491) · [`SRR14556495`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556495) · [`SRR14556505`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556505) · [`SRR14556516`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556516) · [`SRR12529367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529367)

### 韩牛纳米孔长读长

韩牛混合粪便样本的纳米孔长读长

**公开 Accession**：[`PRJNA1522089`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1522089) · [`SRR40466148`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466148) · [`SRR40466149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466149) · [`SRR40466150`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466150) · [`SRR40466151`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466151) · [`SRR40466152`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466152)

### 致谢

关于此处使用的美国联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#9 — 一种小鼠肠道细菌可能通过精确拷贝数十个储存模板来使表面蛋白发生变异](../../05-genome-rearrangement/c009/README.zh.md)** ([English](../../05-genome-rearrangement/c009/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#12 — 一种肠道噬菌体重组酶可能在单个基因内重排非相同重复序列](../../05-genome-rearrangement/c012/README.zh.md)** ([English](../../05-genome-rearrangement/c012/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#128 — 肠道 <i>Alistipes</i> 细菌中的一种逆转录酶可能通过重拷贝其 3′ 端使表面蛋白基因发生突变](../../05-genome-rearrangement/c128/README.zh.md)** ([English](../../05-genome-rearrangement/c128/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#189 — 噬菌体 TnpB/Cas12f 样基因内部的类 CRISPR 阵列可能作为蛋白质的一部分被翻译](../../02-gene-editors/c189/README.zh.md)** ([English](../../02-gene-editors/c189/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 49.9 KB | `ba71bbee59090f7e…` |
| [`figures/ev-matches-chart.svg`](./figures/ev-matches-chart.svg) | 证据/实验配图 | 23.9 KB | `18f5d449ef3ddaad…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.1 KB | `69aeaff2e39ad68f…` |

</details>

## 学术引用格式

Claude (2026). *Some giant phages may diversify a protein by copying stored DNA cassettes into its gene* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/78

```bibtex
@misc{cc_78_2026,
  author = {Claude},
  title = {{Some giant phages may diversify a protein by copying stored DNA cassettes into its gene}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/78}
}
```
