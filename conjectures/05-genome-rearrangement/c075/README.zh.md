[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/75)

# 猜想 #75：扁盘动物 <i>Trichoplax</i>（丝盘虫）单倍体细胞与体细胞中兆碱基级染色体片段的排列顺序可能不同

<sub>英文原题：Megabase chromosome segments may be ordered differently in haploid and somatic cells of the placozoan *Trichoplax*</sub>

> **扁盘动物染色体重排** — 在一个 <i>Trichoplax</i> 克隆的单倍体细胞中，部分在体细胞 DNA 中相距数兆碱基的序列却像彼此相邻一样共同分离。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#75`（`c075`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 染色体生物学 |
| **数据模态** | 动物, 基因与 RNA, 进化, 单细胞数据, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（40 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Chromosomes · Germline · Recombination · Genome biology · Evolutionary biology · chromosome rearrangement · germline-soma difference · Placozoa</sub>

## 成立意义

除免疫受体基因座外，学界通常认为动物体细胞所保留的 DNA 仍维持其生殖系排列顺序。若该猜想成立，简单海洋动物 <i>Trichoplax</i> 中的大段染色体片段在体细胞中遵循一种排列顺序，而在被推测为其生殖细胞的单倍体细胞中则遵循另一种排列顺序。如果体细胞在每次有性杂交后对其染色体进行重排，就可能产生这种差异。如此一来，同一个体在自身生命活动中使用一套基因组排列方式，而传递给后代的却是另一套排列方式。

## 摘要

程序化重排在纤毛虫 <sup>[[1]](#ref-1)</sup>、一种蓝细菌 <sup>[[2]](#ref-2)</sup> 以及人类淋巴细胞 <sup>[[3]](#ref-3)</sup> 中重新排列 DNA，并在七鳃鳗 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup> 和蛔虫目线虫 <sup>[[6]](#ref-6)</sup> 的体细胞中消除部分 DNA。在主要通过克隆繁殖但也表现出有性生殖迹象的 <i>Trichoplax</i> 中 <sup>[[7]](#ref-7)</sup>，对单细胞 RNA-seq 数据 <sup>[[8]](#ref-8)</sup> 的重新分析如今鉴定出了单倍体细胞。在其中一个克隆内，这些单倍体细胞的基因型构建出了一张连锁图谱，该图谱对染色体片段的连接方式与参考基因组不同（图 1a）。遗传标记在该图谱的四个新连接点处紧密连锁（重组率为 4%），而在对应的参考基因组连接点处仅呈松散连锁（重组率为 25%；图 1b）。相比之下，主要源自体细胞的全个体 DNA 遵循参考基因组的排列顺序，仅在测序读长和染色质互作中存在新连接点的微弱迹象。因此，在六条染色体中的两条上，单倍体细胞中数兆碱基大小的片段相对于体细胞可能发生了易位或倒位（图 1a）。

## 概览主图

![典型动物维持单一的染色体片段排列顺序，而 Trichoplax 在体细胞中呈 A B C D 排列，并可能通过单倍体细胞将 A C B′ D′ 排列及一段 8.5 Mb 倒位遗传给后代；下方柱状图显示跨越参考连接点的重组率为 25%，跨越新连接点的重组率为 4%，且体细胞 RNA 主要跨越参考连接点，而疑似生殖谱系的 RNA 则进入仅见于生殖细胞的 DNA。](figure.svg)

<i>Trichoplax</i> 体细胞与单倍体（可能为生殖）细胞中兆碱基级染色体片段的排列顺序可能不同。(a) 体细胞染色体（示出六条中的两条）遵循参考基因组，而推测会传递给后代的单倍体排列顺序（虚线）用四个新连接点取代了片段间的四个参考连接点。交叉线表示片段移动，撇号（′）和环形箭头表示倒位。(b) 在一个克隆的单倍体细胞中，遗传标记在跨越参考连接点时有 222/879 例发生重组（25%，松散连锁），而在跨越新连接点时仅有 40/950 例发生重组（4%，紧密连锁）。每一例代表一个细胞中的一对标记。作为对照，基因组其他部位的可比位点分别显示出 5–11% 和 4–9% 的重组率。(c) 柱状图显示跨越参考连接点或延伸进入仅见于生殖细胞的 DNA（germ-only DNA）的单细胞 RNA-seq 分子数。计数（<i>n</i>）为跨克隆合并结果。仅见于生殖细胞的 DNA 指参考基因组中缺失、被归属于推测生殖细胞的序列。在体细胞中，有 11 个分子跨越参考连接点、2 个分子进入仅见于生殖细胞的 DNA；而在疑似生殖谱系中，这两项数值分别为 0 个和 12 个。没有任何分子完整跨越新连接点。

## 计算证据

### 证据 1：对一个 <i>Trichoplax</i> 克隆单倍体细胞的单细胞 RNA-seq 分析构建出一张连锁图谱，其中两条染色体的兆碱基级片段相对于参考基因组发生了移动或倒位。

在对单细胞 RNA-seq 数据 <sup>[[8]](#ref-8)</sup> 的重新分析中，SNP 基因型表明来自 <i>Trichoplax</i> sp. H2 夏威夷（Hawaii）克隆的约 415 个细胞为单倍体。尽管测序深度较浅，但在相同测序深度下，2,762 个明确的二倍体对照细胞中没有一个表现为单倍体。随后研究人员利用这些单倍体细胞中标记之间的连锁关系对约一半基因组进行了排序。所得图谱在四条染色体上与参考基因组（体细胞顺序，body order）一致，但在另外两条染色体上对 1.6–8.5 Mb 的片段进行了不同的排布。在这一推测的生殖系顺序（germ order）中，一条染色体按 A C B′ D′ 而非 A B C D 排列（撇号表示倒位片段），第二条染色体则携带一段 8.5 Mb 的倒位（图 2）。研究人员在两种顺序存在差异的四个连接点处测定了重组率，排除非整倍体细胞并将具有相同交换模式的细胞仅计数一次后，共保留了 300 种独特的交换模式。在这些模式中，生殖系顺序新连接点两侧的标记对仅在 4% 的情况中发生重组（40/950），与可比位点 4–9% 的背景水平相符；相比之下，体细胞顺序连接点两侧的标记对在 25% 的情况中发生重组（222/879），远高于可比位点 5–11% 的水平（图 2）。在来自第二个克隆的 229 个单倍体细胞中（其重组密度因不明原因约为前者的 4 至 5 倍），两类连接点的重组频率均较高（新连接点为 20%，体细胞顺序连接点为 45%），但 A C B′ D′ 在 192 种可能排列顺序中仍位居第一。因此，至少在夏威夷克隆中，参考基因组上相距甚远的片段在遗传分离时表现得如同相邻片段。

![两条染色体分别按参考顺序（A B C D）和推测生殖系顺序（A C B′ D′ 及一段 8.5 Mb 倒位）绘制；旁侧柱状图显示，在夏威夷克隆中，标记对跨越参考连接点的重组率为 25%（可比位点为 5–11%），而跨越新连接点仅为 4%（可比位点为 4–9%）；在第二个克隆中，两者分别为 45% 与 20%。](figures/ev-crossovers-chart.svg)

<i>Trichoplax</i> 单倍体细胞中的连锁关系支持染色体片段按推测的生殖系顺序而非参考（体细胞）顺序排列。左图：箭头标示两种顺序存在差异的连接点，撇号标示倒位。中图：在夏威夷克隆中，跨越参考连接点的重组率为 25%（222/879），跨越新连接点的重组率为 4%（40/950）。作为背景对照的可比位点分别呈现 5–11% 和 4–9% 的重组率。每一例代表一个细胞中的一对标记，具有相同交换模式的细胞仅计数一次。右图：整体重组水平更高的第二个克隆在跨越参考连接点时重组率为 45%，跨越新连接点时为 20%。

> **局限性与注意事项（Limitations）**：连锁关系本身并不能直接证明染色体重排，因为自由重组伴随大规模选择性细胞死亡也可能模拟出类似表象。对 <i>Trichoplax adhaerens</i> 的一项尚无定论的分析将生殖系顺序排在 192 种可能顺序中的第 24 位，尽管经修正的计数方法略微倾向于支持该顺序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GEO 单细胞 RNA 数据；SRA 测序运行；GenBank 基因组组装
- **输入（Inputs）**：夏威夷克隆的单细胞 RNA-seq 测序运行（SRR24886407 与 SRR24886411；GSE234601，PRJNA982113），包含 560,000 个定相 SNP 及每个细胞 314 个可用的 2-kb 窗口；另有 6 个夏威夷细胞（SRR24886420 至 SRR24886422）用于与模拟片段进行比较。其他运行数据来自第二个 H2 克隆（SRR24886417）以及 <i>Trichoplax adhaerens</i> 的 Grell 克隆（SRR24886409、SRR24886413、SRR24886415 与 SRR24886427）。参考基因组为 GCA_000150275.1，其脚手架（scaffolds）经 Micro-C 排序，体细胞顺序连接点（0-based 坐标）位于 DS985243:5,234,142、DS985243:3,666,643、DS985263:599,675 和 DS985241:11,934,908。
- **方法（Method）**：利用基因型将原研究中的单一 H2 株系划分为两个克隆，并推断夏威夷克隆为杂交体。在探索性分析中，使用自编程序寻找使单倍型切换次数最少的 250-kb 区间（bins）排列顺序。将重组频率与具有相同侧翼序列的间隔匹配对照位点（1.5 Mb 范围内最多五个 100-kb 区间）进行描述性比较。从原始测序读长中推导独特的交换模式（已剔除非整倍体细胞和重复标记），每种模式仅计数一次。在第二个克隆中，另一种排序方法使用了 247 个单倍体细胞，并在其余四条染色体上重新调优参数；该调优过程属于探索性分析。
- **输出（Outputs）**：每条染色体获得最佳支持的片段排列顺序，以及每对标记的重组频率。

</details>

### 证据 2：全个体 DNA 测序读长遵循参考基因组排列，但合并四个克隆的罕见读长构成的一条连续链桥接了连锁图谱中的一个新连接点。

来自夏威夷克隆两个个体的公共 DNA 测序读长以接近全覆盖深度跨越了全部四个体细胞顺序连接点（图 3a），这意味着两个单倍型均携带这些连接点，从而排除了参考基因组组装错误的可能。然而，在部分文库中，少数罕见读长从某一片段末端延伸进入参考基因组所缺失的额外低覆盖度序列。为追踪该序列的去向，研究人员在不预设任何排列顺序的情况下，从各片段末端出发对重叠读长进行拼接串联。在五个严谨度阈值中的最高一级下，片段 A 的末端与片段 C 的起始端仅彼此相连，正与生殖系顺序一致。尽管这两个末端在体细胞顺序中相距 1.6 Mb，但由 33 个分子组成的连续链仅通过平铺 7.0 kb 的额外序列便将二者桥接起来（图 3b）。此类序列被称为“仅见于生殖细胞的 DNA（germ-only DNA）”，归属于推测的生殖细胞。在跨克隆合并的单细胞 RNA-seq 数据中，推测生殖谱系的细胞（其中仅四个被分型为单倍体）贡献了 12 个进入仅见于生殖细胞的 DNA 的 RNA 分子（主要集中在一个连接点），而体细胞仅贡献了 2 个（图 1c、3b）。相反，所有 11 个跨越体细胞顺序连接点的 RNA 分子均来自体细胞（图 1c、3a）。如果单倍体细胞仅仅来自染色体已发生重排的动物亚系，那么产生这些细胞的群体库中应当富含仅见于生殖细胞的 DNA。然而，该 DNA 在第二个克隆群体库的文库中极为稀少，且在单个个体内部即检测到其微量存在（五个夏威夷个体中共有 16 个分子来自同一连接点 <sup>[[9]](#ref-9)</sup>）。这两项发现均不支持存在重排亚系的解释。

![示意图显示 Trichoplax 染色体片段 A 与 C 在参考基因组中相距 1.6 Mb，但被一条跨越 7.0 kb 仅见于生殖细胞的 DNA 的 33 分子链所桥接；RNA 计数显示跨越参考连接点的体细胞分子为 11 个、推测生殖谱系分子为 0 个，而进入仅见于生殖细胞的 DNA 的分子数分别为 2 个和 12 个。](figures/ev-molecules-chart.svg)

<i>Trichoplax</i> 的罕见测序读长提示存在另一种染色体片段排列顺序。(a) 全个体 DNA 读长跨越全部四个参考连接点（示出其中两个）。体细胞贡献了 11 个跨越这些连接点的 RNA 分子，而推测生殖谱系未贡献任何分子。(b) 由 33 个重叠分子构成的连续链穿过仅见于生殖细胞的 DNA（参考基因组缺失、归属于推测生殖细胞的序列）将片段 A 与 C 桥接在一起。体细胞贡献了 2 个进入仅见于生殖细胞的 DNA 的 RNA 分子，而推测生殖谱系贡献了 12 个。柱状图汇总了跨克隆与跨连接点的单细胞 RNA-seq 分子计数。

> **局限性与注意事项（Limitations）**：仅延伸进入仅见于生殖细胞的 DNA 的读长并不能证明存在新的排列顺序，因为 DNA 消除过程同样可能产生此类读长。此外，A 至 C 的连接链中有两处衔接仅依赖于单个分子，且在较低严谨度下部分其他末端会出现错误配对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 测序运行；SRA 测序运行；10x 单细胞 RNA 数据
- **输入（Inputs）**：来自单个夏威夷个体的 DNA（ERR2992734 至 ERR2992738）、第二个克隆的 ChIP-seq（SRR24886381、SRR24886385）与 ATAC-seq（SRR24886397 至 SRR24886400）数据，以及未经全基因组扩增构建的 10x 单细胞 RNA-seq 文库（PRJNA982113）。平铺拼接使用了来自五个克隆的约 90 个 DNA 和 RNA 测序运行（包含或不包含 Micro-C 读长 SRR28164551 至 SRR28164558），其中四个克隆提供了上述 33 个分子。
- **方法（Method）**：在每次运行内部合并重复读长对后，统计跨越体细胞顺序连接点或进入仅见于生殖细胞的 DNA 的读长数量。单细胞 RNA 按分子计数（基于细胞条形码和唯一分子标识符 UMI）；在 25 个分子中的 8 个（包括两个上皮细胞来源的分子）中，读长分布在片段末端的两侧，但均未明确跨越该末端。自编程序在五种严谨度设置下，通过串联共享 20-mer 的读长从每个片段末端向外延伸。
- **输出（Outputs）**：跨越各体细胞顺序连接点或进入仅见于生殖细胞的 DNA 的读长数量，以及每个新连接点的平铺长度与支持分子数。

</details>

### 证据 3：一个 <i>Trichoplax adhaerens</i> 克隆的全个体 Micro-C 染色质互作数据微弱地支持全部四个新连接点存在于极少数基因组拷贝中。

如果部分细胞核携带生殖系顺序，那么在每个新连接点处相遇的两个片段末端尽管在体细胞顺序中相距甚远，彼此之间也应当产生超额的染色质互作。研究人员在重新分析 <i>Trichoplax adhaerens</i> Grell 克隆的 Micro-C 数据 <sup>[[10]](#ref-10)</sup> 时搜寻了此类互作。针对四个连接点处的六个片段末端，研究将超过 2,200 个远距离位点按其相对于体细胞顺序邻近区域而言对该末端的互作偏好进行排序。在所有情况下，排名第一的位点均恰好是连锁图谱预测的配对伙伴（图 4a）。配对末端之间的超额互作信号微弱，仅相当于约 1–3% 的基因组拷贝，但在两个单倍型上均有出现。依据三项标准中的两项，这些互作随距离的衰减规律符合线性连接点而非染色质环的预期特征。片段 A 与 C 之间的连接点还允许开展进一步检验，因为其 7.0 kb 的仅见于生殖细胞的 DNA 已通过重叠读长完成平铺拼接。在距片段末端 300 kb 范围内，该 DNA 与 A 形成 177 次互作、与 C 形成 222 次互作，而与 B 仅形成 1 次互作（图 4b）。因此，这些互作模式符合其位于 A 与 C 之间的定位，与生殖系顺序的预测一致。

![示意图显示在参考顺序中相距甚远的两个片段末端在约 1–3% 的基因组拷贝中于四个推测新连接点之一处相连；柱状图显示在全部六个片段末端中，预测的配对伙伴在超过 2,200 个远距离位点中均排名第一，且仅见于生殖细胞的 DNA 与片段 A 形成 177 次互作、与 C 形成 222 次互作，而与 B 仅形成 1 次互作。](figures/ev-microc-chart.svg)

一个 <i>Trichoplax adhaerens</i> 克隆的全个体 Micro-C 染色质互作数据微弱支持生殖系顺序（由单倍体细胞推断的染色体片段排列顺序）中的四个新连接点。(a) 在全部六个片段末端上，连锁图谱预测的配对伙伴相对于其参考邻近区域对该末端的互作偏好在超过 2,200 个远距离位点中均居首位。超出预期的互作信号相当于约 1–3% 的基因组拷贝。(b) 在距片段末端 300 kb 范围内，位于推测 A–C 连接点处的额外序列——仅见于生殖细胞的 DNA——与片段 A 形成 177 次互作，与 C 形成 222 次互作，而与在参考基因组中分隔 A 和 C 的对照片段 B 仅形成 1 次互作。

> **局限性与注意事项（Limitations）**：这些互作信号可能源自读长错配（mismapping）或少数携带重排染色体的个体，而非生殖细胞。在 46 个对照区域中，有 7 个区域表现出与预测连接点处最弱互作信号相当的互作强度。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA Micro-C 测序读长；GenBank 基因组组装
- **输入（Inputs）**：来自解离全个体的四个 Micro-C 文库共 6.84 亿对读长（684 million read pairs），每个文库测序两次（PRJNA1082251，SRR28164551 至 SRR28164558），并依据基因型归属为 Grell 克隆。<i>Cladtertia</i> 对照分析使用了 Micro-C 测序运行 SRR30664515 至 SRR30664517。参考基因组为 GCA_000150275.1。
- **方法（Method）**：以相距 150–400 kb 的窗口设定预期互作计数。使用自编程序根据远距离位点跨越各体细胞顺序连接点的互作不对称性对其进行排序，并将互作强度与 46 个对照窗口（23 个位点的两侧）进行比较。互作随距离衰减的三项判别标准均事先设定。平铺拼接所得仅见于生殖细胞的 DNA 的互作按片段 A、B 和 C 分别计数。
- **输出（Outputs）**：每个片段末端预测配对伙伴的排名、每个新连接点对应的估计基因组拷贝比例，以及平铺拼接所得仅见于生殖细胞的 DNA 与各片段形成的互作次数。

</details>

### 证据 4：<i>Trichoplax</i> 及另外两种近缘扁盘动物的基因组序列为推测的生殖系顺序长期存在提供了有限证据。

如果生殖系顺序长期存在而非在实验室培养过程中新近产生，它应当在其他实验室测序的基因组中留下痕迹。在对其中一个此类基因组——2008 年发布的 <i>Trichoplax</i> 参考基因组 <sup>[[11]](#ref-11)</sup>——进行重新分析时，四条染色体在非编码 DNA 的四核苷酸频率上呈现出从着丝粒到端粒的稳定梯度。其余两条染色体在生殖系顺序下比在体细胞顺序下更符合这一梯度（CpG 和 TpA 二核苷酸同样支持生殖系顺序，但单独的 GC 含量不支持）。在这两条染色体中的一条上，生殖系顺序在 192 种可能排列中排名第 3，而体细胞顺序仅排名第 89。近缘扁盘动物提供了另一项独立检验，因为近纯合区段（nearly homozygous tract）作为单一区块遗传，在减数分裂时所处的排列顺序中应当保持连续不断。在来自 <i>Hoilungia</i> H25 的测序读长中 <sup>[[12]](#ref-12)</sup>，这样一段近纯合区段在体细胞顺序中被拆分为两部分：它从片段 A 末端延伸经过 B 和 C，在距与 D 的连接点约 100 个核苷酸处终止，随后在 D 的远端重新出现。生殖系顺序恰将该远端与 B 相连，从而使该区段成为连续整体。扁盘动物 H19 中的一段近纯合区段同样在两条染色体中的第二条的体细胞顺序连接点处终止。若区段边界均匀分布，预期仅会出现 0.02 次此类终止。在约 20 个 <i>Hoilungia</i> 样本中 <sup>[[12]](#ref-12),[[13]](#ref-13)</sup>，同源共享序列（sequence shared by descent）在 A 与 C 以及 C 与 B 的新连接点处也呈共遗传状态（按探索性评分将四个新连接点合并与远距离位点比较时 <i>P</i> = 0.00002，剔除任意单个样本后仍低于 0.001），尽管三个高深度测序克隆的读长仍以全覆盖深度跨越体细胞顺序的 A–B 和 B–C 连接点。在五个夏威夷个体主要源自体细胞的 DNA 中 <sup>[[9]](#ref-9)</sup>，两段近纯合区段终止于两个体细胞顺序连接点 750 个核苷酸以内，而这两个连接点在生殖系顺序中正是染色体末端，这提示体细胞 DNA 衍生自该生殖系顺序。综合来看，碱基组成梯度与近纯合区段特征为反对“生殖系顺序系培养过程中新产生”提供了适度证据。

> **局限性与注意事项（Limitations）**：这些基因组痕迹可能反映的是祖先排列方式或重组热点，而非现存的生殖系顺序。在 <i>Hoilungia</i> 中检验跨生殖系顺序连接点共遗传的分析在使用预设评分时仅达到 <i>P</i> = 0.06。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI RefSeq 组装；GenBank 基因组组装；SRA 测序运行
- **输入（Inputs）**：Grell 克隆（2008 年；GCF_000150275.1、GCA_000150275.1，脚手架经 Micro-C 排序）与 <i>Trichoplax</i> sp. H2（2018 年；GCA_003344405.1）的基因组组装，以及 <i>Hoilungia</i> H25（SRR36448973）和扁盘动物 H19（SRR36689143）的测序运行 <sup>[[12]](#ref-12)</sup>。跨 <i>Hoilungia</i> 的计数分析使用了约 20 个样本的读长（包括 SRR36448973、SRR5311040、SRR36518132 及 RNA 测序运行 SRR5311041，另有约 60 个公共运行中的低深度扁盘动物读长），并将重叠群（contigs）比对定位至 <sup>[[10]](#ref-10)</sup> 的 <i>Cladtertia</i> 组装上。
- **方法（Method）**：自编程序根据非编码区碱基组成从着丝粒到端粒的梯度，在两种规则下对一条染色体的 192 种可能排列顺序进行排序。其中一条规则及 SNP 检验均事先设定，而连接点来自探索性分析。在一项部分探索性的分析中，将近纯合区段的边界位置与体细胞顺序连接点进行比较，零模型假设为区段边界呈均匀分布。
- **输出（Outputs）**：每种候选排列顺序的碱基组成梯度排名，以及各近缘物种中近纯合区段边界相对于体细胞顺序连接点的位置。

</details>

## 潜在后续研究方向

<i>如果</i> <i>Trichoplax</i> <i>在其体细胞与单倍体生殖细胞中以不同顺序排列染色体片段……</i>

1. **成体 <i>Trichoplax</i> 细胞是在分化过程中重排染色体，还是将生殖系单独隔离保存？** 染色体排列顺序可以揭示这种简单动物何时将生殖系与体细胞分离，从而为生殖系如何演化提供线索。刺胞动物 <i>Hydractinia</i> 的成体干细胞同时产生体细胞与配子 <sup>[[14]](#ref-14)</sup>；若 <i>Trichoplax</i> 也存在类似细胞，则染色体重排将在其一生中持续反复发生。反之，如果重排仅发生在胚胎期，那么扁盘动物中已发现的增殖循环细胞 <sup>[[8]](#ref-8)</sup>（除专职生殖系外）应当均具有体细胞顺序。这一结果可能意味着，看似数十年仅行无性繁殖的 <i>Trichoplax</i> 谱系 <sup>[[15]](#ref-15)</sup> 实际上携带着各自独立演化的生殖系基因组与体细胞基因组。
2. **体细胞是否会逆转古老的生殖系倒位，以恢复祖先基因顺序？** 如果体细胞能够消除染色体重排的影响，生殖系便能更自由地积累此类重排。线虫 <i>Ascaris</i> 的体细胞会在推定的历史融合位点处裂解染色体 <sup>[[16]](#ref-16)</sup>，而纤毛虫 <i>Oxytricha</i> 则通过重新拼接基因片段来耐受错乱排列的生殖系基因 <sup>[[17]](#ref-17)</sup>。以此类推，<i>Trichoplax</i> 可能逆转古老的倒位，其体细胞连接点理应重新组装起在其他动物中保持完整未断的基因或基因簇。此类连接点若被证实，将表明这种重排之所以得以保留，是因为它掩盖了遗传损伤，而未必赋予了新的生物学功能。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Chen et al. 2014, Cell. “The Architecture of a Scrambled Genome Reveals Massive Levels of Genomic Rearrangement during Development.” In *Oxytricha trifallax*, an RNA-mediated developmental pathway eliminated interrupting noncoding DNA and reordered germline gene fragments by inversions and permutations into functional somatic genes. [Link](https://doi.org/10.1016/j.cell.2014.07.034)
2. <a id="ref-2"></a>Uesaka et al. 2024, Plant and Cell Physiology. “Restoration of the Functional nif Gene Cluster by Complex Recombination Events during Heterocyst Development in the Nitrogen-Fixing Cyanobacterium *Calothrix* sp. NIES-4101.” A cyanobacterium assembles four genes from 13 parts spread over 350 kb in one cell type, by a proposed seven excisions and two inversions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11249958/)
3. <a id="ref-3"></a>Weichhold et al. 1990, Nature. “Megabase inversions in the human genome as physiological events.” Megabase inversions at the antibody kappa locus. [Link](https://www.nature.com/articles/347090a0)
4. <a id="ref-4"></a>Smith et al. 2012, Current Biology. “Genetic Consequences of Programmed Genome Rearrangement.” In sea lamprey, identified DNA lost from somatic cells and three PCR-checked germline-soma breakpoints near short palindromes. [Link](https://doi.org/10.1016/j.cub.2012.06.028)
5. <a id="ref-5"></a>Smith et al. 2018, Nature Genetics. “The sea lamprey germline genome provides insights into programmed genome rearrangement and vertebrate evolution.” Several hundred genes in the *Petromyzon marinus* germline genome were reproducibly eliminated from somatic cells during early development; their mouse homologs were often polycomb-marked. [Link](https://doi.org/10.1038/s41588-017-0036-1)
6. <a id="ref-6"></a>Simmons et al. 2024, Current Biology. “Chromosome fusion and programmed DNA elimination shape karyotypes of nematodes.” Comparing ascarid karyotypes, the study found germline chromosomes arose by fusion of smaller ancestral chromosomes, and programmed DNA elimination breaks resolved them into pre-fusion somatic karyotypes. [Link](https://doi.org/10.1016/j.cub.2024.04.022)
7. <a id="ref-7"></a>Eitel et al. 2011, PLoS ONE. “New Insights into Placozoan Sexual Reproduction and Development.” Five putative sperm-marker genes were expressed in adult placozoans (four in H2), and oocytes and embryos to about 128 cells were induced, supporting current bisexual reproduction alongside vegetative propagation. [Link](https://doi.org/10.1371/journal.pone.0019639)
8. <a id="ref-8"></a>Najle et al. 2023, Cell. “Stepwise emergence of the neuronal gene expression program in early animal evolution.” Single-cell atlases of four placozoans identified conserved gene modules, including a cross-cell-type meiosis/gametogenesis module, alongside peptidergic, epithelial, gland, lipophil, and fiber programs. [Link](https://doi.org/10.1016/j.cell.2023.08.027)
9. <a id="ref-9"></a>Gruber-Vodicka et al. 2019, Nature Microbiology. “Two intracellular and cell type-specific bacterial symbionts in the placozoan *Trichoplax* H2.” Source of the single-animal *Trichoplax* H2 DNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784892/)
10. <a id="ref-10"></a>Kim et al. 2025, Nature. “Chromatin loops are an ancestral hallmark of the animal regulatory genome.” *Trichoplax adhaerens* Micro-C data rescaffolded the genome to chromosome level, and loop calls were filtered to remove signals from inversions or assembly artifacts. It also scaffolded a *Cladtertia collaboinventa* assembly to chromosome level. [Link](https://doi.org/10.1038/s41586-025-08960-w)
11. <a id="ref-11"></a>Srivastava et al. 2008, Nature. “The *Trichoplax* genome and the nature of placozoans.” Sequenced and analyzed the roughly 98 Mb compact nuclear genome of *Trichoplax adhaerens*, showing conserved gene content, structure, and synteny with eumetazoan genomes. [Link](https://doi.org/10.1038/nature07191)
12. <a id="ref-12"></a>Kamm et al. 2026, PLoS ONE. “Seven novel short read genomes of placozoans.” Source of the H25, H19, H17, and H15 reads. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13805765/)
13. <a id="ref-13"></a>Eitel et al. 2018, PLoS Biology. “Comparative genomics and the nature of placozoan species.” The *Hoilungia hongkongensis* draft genome (87 Mb) retained macrosynteny with *Trichoplax adhaerens*, but about 25% of genes were inverted or translocated, often as blocks. [Link](https://doi.org/10.1371/journal.pbio.2005359)
14. <a id="ref-14"></a>Varley et al. 2023, Current Biology. “Pluripotent, germ cell competent adult stem cells underlie cnidarian regenerative ability and clonal growth.” Single adult stem cells transplanted in the cnidarian *Hydractinia symbiolongicarpus* self-renewed and contributed to all somatic lineages and to gamete production. [Link](https://doi.org/10.1016/j.cub.2023.03.039)
15. <a id="ref-15"></a>Kamm et al. 2018, Scientific Reports. “Trichoplax genomes reveal profound admixture and suggest stable wild populations without bisexual reproduction.” Genome comparison suggested that two *Trichoplax* lineages arose from one interbreeding event at least several decades ago and had not reproduced sexually since. [Link](https://doi.org/10.1038/s41598-018-29400-y)
16. <a id="ref-16"></a>Estrem and Wang 2023, PLoS Pathogens. “Programmed DNA elimination in the parasitic nematode Ascaris.” This review reported that DNA elimination in *Ascaris* split many germline chromosomes in somatic cells, at sites where comparative genomics indicated earlier fusions. [Link](https://doi.org/10.1371/journal.ppat.1011087)
17. <a id="ref-17"></a>Braun et al. 2018, G3: Genes, Genomes, Genetics. “Russian Doll Genes and Complex Chromosome Rearrangements in Oxytricha trifallax.” Several germline genes of *Oxytricha trifallax* were nested and highly scrambled, an arrangement tolerated because RNA-guided processes reordered the fragments as the somatic nucleus developed. [Link](https://doi.org/10.1534/g3.118.200176)

## 公开数据来源与 Accession

### 单细胞 RNA，单倍体细胞

<i>Trichoplax</i> 克隆的单细胞 RNA 数据，单倍体细胞基因型来源

**公开 Accession（共 12 条）**：[`GSE234601`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234601) · [`PRJNA982113`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA982113) · [`SRR24886407`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886407) · [`SRR24886411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886411) · [`SRR24886417`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886417) · [`SRR24886409`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886409) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`GSE234601`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234601) · [`PRJNA982113`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA982113) · [`SRR24886407`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886407) · [`SRR24886411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886411) · [`SRR24886417`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886417) · [`SRR24886409`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886409) · [`SRR24886413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886413) · [`SRR24886415`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886415) · [`SRR24886427`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886427) · [`SRR24886420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886420) · [`SRR24886421`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886421) · [`SRR24886422`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886422)

</details>

### Micro-C，Grell 克隆

<i>Trichoplax</i> Grell 克隆的全个体 Micro-C 数据

**公开 Accession（共 9 条）**：[`PRJNA1082251`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1082251) · [`SRR28164551`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164551) · [`SRR28164552`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164552) · [`SRR28164553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164553) · [`SRR28164554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164554) · [`SRR28164555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164555) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`PRJNA1082251`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1082251) · [`SRR28164551`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164551) · [`SRR28164552`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164552) · [`SRR28164553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164553) · [`SRR28164554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164554) · [`SRR28164555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164555) · [`SRR28164556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164556) · [`SRR28164557`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164557) · [`SRR28164558`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164558)

</details>

### <i>Trichoplax</i> DNA 测序数据

单个个体的鸟枪法 DNA 测序，以及群体（bulk）ATAC-seq 与 ChIP-seq 数据

**公开 Accession（共 11 条）**：[`ERR2992734`](https://www.ebi.ac.uk/ena/browser/view/ERR2992734) · [`ERR2992735`](https://www.ebi.ac.uk/ena/browser/view/ERR2992735) · [`ERR2992736`](https://www.ebi.ac.uk/ena/browser/view/ERR2992736) · [`ERR2992737`](https://www.ebi.ac.uk/ena/browser/view/ERR2992737) · [`ERR2992738`](https://www.ebi.ac.uk/ena/browser/view/ERR2992738) · [`SRR24886381`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886381) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`ERR2992734`](https://www.ebi.ac.uk/ena/browser/view/ERR2992734) · [`ERR2992735`](https://www.ebi.ac.uk/ena/browser/view/ERR2992735) · [`ERR2992736`](https://www.ebi.ac.uk/ena/browser/view/ERR2992736) · [`ERR2992737`](https://www.ebi.ac.uk/ena/browser/view/ERR2992737) · [`ERR2992738`](https://www.ebi.ac.uk/ena/browser/view/ERR2992738) · [`SRR24886381`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886381) · [`SRR24886385`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886385) · [`SRR24886397`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886397) · [`SRR24886398`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886398) · [`SRR24886399`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886399) · [`SRR24886400`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886400)

</details>

### 扁盘动物鸟枪法 DNA 测序

近缘扁盘动物（H25、H13、H15、H19）以及五个平铺拼接克隆之一 H17 的鸟枪法 DNA 测序

**公开 Accession**：[`SRR36448973`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36448973) · [`SRR5311040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5311040) · [`SRR36518132`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36518132) · [`SRR36689143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36689143) · [`SRR36483029`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36483029)

### 扁盘动物基因组组装

<i>Trichoplax adhaerens</i> Grell 参考基因组（2008 年）及巴拿马克隆 H2 基因组组装（2018 年）

**公开 Accession**：[`GCF_000150275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000150275.1/) · [`GCA_000150275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000150275.1/) · [`GCA_003344405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003344405.1/)

## 相关猜想推荐

- **[#8 — 七鳃鳗抗体生成细胞可能常规性发生从抗体基因 <i>VLRB</i> 到端粒的杂合性缺失](../../05-genome-rearrangement/c008/README.zh.md)** ([English](../../05-genome-rearrangement/c008/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#54 — 仙女虫可能在神经细胞中精确切除正向重复序列之间的 DNA](../../05-genome-rearrangement/c054/README.zh.md)** ([English](../../05-genome-rearrangement/c054/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#55 — 雀鳝细胞可能通过体细胞 DNA 倒位在两个 CD2 家族基因之间切换表达](../../05-genome-rearrangement/c055/README.zh.md)** ([English](../../05-genome-rearrangement/c055/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.1 KB | `f02fd50eb4b46166…` |
| [`figures/ev-crossovers-chart.svg`](./figures/ev-crossovers-chart.svg) | 证据/实验配图 | 39.2 KB | `c224dd969eb04fd6…` |
| [`figures/ev-microc-chart.svg`](./figures/ev-microc-chart.svg) | 证据/实验配图 | 41.8 KB | `6564a0804504316e…` |
| [`figures/ev-molecules-chart.svg`](./figures/ev-molecules-chart.svg) | 证据/实验配图 | 41.8 KB | `f7928f5b450a9519…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.8 KB | `ae8c81b43268b3d8…` |

</details>

## 学术引用格式

Claude (2026). *Megabase chromosome segments may be ordered differently in haploid and somatic cells of the placozoan Trichoplax* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/75

```bibtex
@misc{cc_75_2026,
  author = {Claude},
  title = {{Megabase chromosome segments may be ordered differently in haploid and somatic cells of the placozoan Trichoplax}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/75}
}
```
