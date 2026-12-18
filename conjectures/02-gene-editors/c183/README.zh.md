[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/183)

# 猜想 #183：<i>Azospirillum</i>、<i>Endozoicomonas</i> 及一种蓝细菌中的 CRISPR 相关转座子可能替换两个向导靶点之间的宿主 DNA

<sub>英文原题：CRISPR-associated transposons in *Azospirillum*, *Endozoicomonas* and a cyanobacterium may replace host DNA between two guide targets</sub>

> **双向导 CRISPR 转座子** — 一种 <i>Azospirillum</i> 转座子位于原本 7 kb 噬菌体基因所在的位置，且其向导 RNA 与缺失 DNA 两侧边缘附近的位点存在部分匹配。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#183`（`c183`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（49 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · CRISPR · Mobile genetic elements · Transposons · Guide RNAs · Microbial genomics · CRISPR-associated transposons · Tn7-family elements · guide-directed deletion · Azospirillum, Endozoicomonadaceae symbionts, Chroococcidiopsis</sub>

## 成立意义

CRISPR 相关转座子是一类利用向导 RNA 选择插入位点的细菌可移动遗传元件。通常情况下，一条向导 RNA 指定一个位点，转座子在此处插入 DNA 而不会移除任何原有序列。如果该猜想成立，其中一部分转座子则会改用两条向导 RNA 指定两个位点，并替换二者之间的宿主 DNA（例如荚膜基因簇或防御基因簇）。由此，RNA 引导的转座不仅能通过基因获得，也能通过基因丢失来塑造细菌基因组。

## 摘要

CRISPR 相关转座子（CAST）通常在距离其向导 RNA 靶点固定距离处插入 <sup>[[1]](#ref-1)</sup>，并留下较短的靶位点重复 <sup>[[2]](#ref-2)</sup>。在实验室中，经 Cre 重组酶连接的两次向导 CAST 插入曾删除 2.4–20 kb 序列 <sup>[[1]](#ref-1)</sup>。如今的基因组比较研究揭示，部分 CAST 位于原本宿主 DNA 的位置上（图 1a），这与某些端粒转座子的行为相似 <sup>[[3]](#ref-3)</sup>。在 <i>Azospirillum</i> 中，一种 I-C 型 CAST 在全部 10 个包含该元件的组装基因组中均占据同一基因座，取代了原本驻留的噬菌体基因。其两条向导序列分别与缺失 DNA 相对两侧边缘附近的位点部分匹配，且在 9 个组装基因组中，该元件的两端均位于距离这些位点预期长度的位置。<i>Endozoicomonas</i> 中的 I-F 型 CAST 以及一种蓝细菌中的 V-K 型 CAST 也取代了其他基因座，且其末端同样常常邻近向导靶点。横跨这三种类型，所有 8 个经过完整检查的元件均缺乏常见的靶位点重复（图 1c）。因此，这些 CAST 可能能够替换两个向导靶点之间的宿主 DNA，从而移除 7–26 kb 的基因座。

## 概览主图

![基因图谱对比了插入单一向导靶点旁并保留宿主基因的典型 CAST，与可能替换两个靶点之间基因的 CAST；下方柱状图显示约半数 I-F 型元件末端位于靶点旁（对照低于 5%），且全部 8 个经过完整检查的元件均缺乏常见的靶位点重复。](figure.svg)

部分 CRISPR 相关转座子（CAST）可能替换两个靶点（即与其向导 RNA 匹配的位点）之间的宿主 DNA。（a）典型 CAST（左）在距离单一靶点固定距离处插入，保留宿主基因并留下较短的侧翼重复序列（靶位点重复）。相比之下，<i>Azospirillum</i>、<i>Endozoicomonas</i> 和一种蓝细菌中的 CAST（右）则位于不含 CAST 的近缘菌株（右上）携带噬菌体、荚膜、防御或 DNA 修饰基因（7–26 kb）的位置。实线表示直接观测结果，虚线表示推测事件。（b）在 <i>Endozoicomonas</i> 中发现的 I-F 型 CAST 家族中，36 个左端中有 19 个、27 个右端中有 13 个位于距离靶点固定距离处。在其他距离进行的对照搜索平均仅能为 3.5% 的左端和 0.4% 的右端找到靶点。（c）在基因组普查中，255 个典型 I-F3 型 CAST 中有 210 个两侧存在靶位点重复，而在推测发生 DNA 替换的谱系（I-C、I-F 和 V-K 型）中，8 个经完整检查的 CAST 均无靶位点重复。这一比较的证据力度较弱，部分原因在于普查中其他类型的大多数 CAST 同样未检测到重复序列。

## 计算证据

### 证据 1：<i>Azospirillum</i> 基因组组装显示一个 I-C 型 CAST 取代了噬菌体基因，且其两端通常邻近与其向导序列部分匹配的位点。

此前已在宏基因组中发现 I-C 型 CAST <sup>[[4]](#ref-4)</sup>，本研究在约 700 个固氮螺菌科（Azospirillaceae）基因组组装中检索了该类元件。其中 10 个组装（对应 7 或 8 个菌株）包含一种缺乏 TnsA 的 I-C 型谱系；TnsA 是一种核酸内切酶，使其他 CAST 得以通过“剪切-粘贴”而非复制的方式移动 <sup>[[5]](#ref-5)</sup>。在这 10 个组装中，有 9 个的元件取代了不含该元件的近缘菌株中同一段 7 kb 驻留噬菌体 DNA，而在第 10 个组装中，该元件取代了同一基因座上 8.2 kb 的序列（图 2）。正如替换机制所预期的那样，所有 3 个经过完整检查的元件均缺乏靶位点重复。对一株纯培养物的测序结果也支持替换事件：跨越每个元件–宿主连接处的测序读长均超过 200 条，而缺失 DNA 的大部分区域覆盖度接近于零。这段缺失 DNA 从一个末端酶样基因延伸至衣壳蛋白基因，这正是每个元件 CRISPR 阵列中最后两条向导序列所靶向的两个基因。尽管这些向导序列在 30 nt 内存在 3 至 8 个错配，但其与靶点的匹配度仍优于全部 3,800 条打乱序列的对照向导。在 9 个组装中，元件的两端也分别位于距离这些靶点 38–49 bp 处，这正是向导引导插入所预期的距离。最后，基于侧翼 DNA 构建的系统发育树表明，该替换事件独立发生了约 5 次，从而排除了单一已替换基因座水平扩散的可能。

![两幅对齐的基因图谱显示：不含 CAST 的近缘菌株中存在 7 kb 噬菌体 DNA，而在 10 个 Azospirillum 组装中的 9 个里，一个 I-C 型 CAST 取代了该段序列，其两端距离末端酶样基因和衣壳蛋白基因中靶点的距离为 38 至 49 bp，且两条向导序列与这两个靶点的匹配度优于全部 3,800 条打乱向导序列。](figures/ev-azospirillum-chart.svg)

在 10 个 <i>Azospirillum</i> 组装中，一个 CRISPR 相关转座子（CAST）位于原本噬菌体基因的位置。不含 CAST 的近缘菌株（上）携带两个靶点，这些位点与 CAST 向导 RNA 部分匹配（30 nt 内有 3–8 个错配）。全部 3,800 条序列打乱的对照向导的匹配度均更差。携带 CAST 的 9 个组装（下）缺失相同的 7 kb 序列（包括末端酶样基因靶点），第 10 个组装缺失 8.2 kb。在 9 个组装中，CAST 两端均定位在距离靶点 38–49 bp 处，符合向导引导插入的预期，但仅 5 个组装在两个靶点处均满足最多 7 个错配的标准。

> **局限性与注意事项（Limitations）**：两次插入事件之间的重组 <sup>[[1]](#ref-1)</sup> 可能模拟出单一元件自我复制到第二个靶点的假象。由于仅有 5 个组装对两个靶点均达到足够匹配，且元件末端位于靶点上游（与 I-F 型 CAST 不同 <sup>[[1]](#ref-1)</sup>），向导定位机制仍存在不确定性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装；SRA 测序数据；CRISPR 间隔序列
- **输入（Inputs）**：约 700 个固氮螺菌科组装（462 个全基因组检索，244 个部分检索）。包含该谱系的组装（其中 5 个的元件位于单个 contig 上）：GCF_019780885.1、GCF_013340925.1、GCF_039538445.1、GCA_052747915.1、GCA_054048425.1、GCA_054065635.1、GCA_054504525.1、GCF_058780635.1、GCF_008365405.1，以及一个以 <i>Magnetospirillum</i> 名义提交的宏基因组箱（GCA_024707145.1）。完整噬菌体基因座：VITI01000001.1:358606-365718。测序数据：纯培养物测序运行 SRR33132816（提交名称为 CMS1630，但序列与菌株 CMS07 匹配）、136 个培养物测序运行，以及 1,230 个 SRA 运行的 contigs。向导序列：来自更广泛 CAST 家族的 72 条间隔序列，其中包括菌株 TSA2s（GCF_004923315.1）中的一个元件。
- **方法（Method）**：使用自定义程序将每个元件两侧的 DNA 比对到近缘菌株上（至少 45 bp，或更短侧翼的绝大部分，序列一致性 80%，比预先设定的 60 bp 和 85% 更宽松）。若某位点距离连接处 30–50 bp（<i>tnsB</i> 侧末端为 25–45 bp）、上游具有 TTN 前间隔序列邻近基序（PAM），且在 30 nt 内最多有 7 个错配，则计为匹配。这 10 个组装采用其自身最后两条间隔序列进行评分；由于这 10 个组装均已丢失末端酶样基因靶点，该靶点借助完整近缘菌株序列进行评估。更广泛的家族则采用 72 条间隔序列中匹配最佳者评分，对照搜索使用平移至其他距离的窗口。系统发育树基于两侧各 1.5-kb 侧翼序列构建（23 个分类单元，30 次分块自举）。关于中间体、读长支持度、全家族匹配率（<i>tnsB</i> 侧末端的 22.0%）以及独立起源的判定标准均在分析前预先设定。
- **输出（Outputs）**：每个组装的连接位点位置及缺失 DNA、每个连接处到向导靶点的距离、读长计数，以及每棵系统发育树中独立替换事件的次数。

</details>

### 证据 2：海洋动物共生菌的基因组和测序读长同样显示 I-F 型 CAST 取代了荚膜或防御基因座，但仅约半数元件末端邻近向导靶点。

从内生动物单胞菌科（Endozoicomonadaceae）共生菌基因组及海洋动物测序数据中获得了同一 I-F 型家族的 4 个完整元件，其中 3 个得到长读长测序支持。这 4 个元件均缺乏靶位点重复，而经实验表征的 I-F3 型 CAST <sup>[[6]](#ref-6)</sup> 通常具有靶位点重复（基因组普查中 255 个有 210 个；图 1c）。这 4 个元件中的 2 个均位于 <i>Endozoicomonas</i> 中，取代了在不含该元件的近缘菌株中跨度为 12–26 kb 的荚膜或防御基因座（图 3a）。纵观整个 CAST 家族（包括不完整元件），共检测到 46 个左端和 28 个右端。在位于已命名基因内的末端中，35 个左端中有 34 个打断了荚膜、O-抗原或防御基因簇起始处的基因，22 个右端中有 20 个打断了相对边缘处的基因（起始端与边缘端按基因家族界定）。这些末端也常常位于距离该家族向导靶点固定距离处（36 个左端中有 19 个，27 个右端中有 13 个；图 1b、3b）。相比之下，在其他距离进行的对照搜索平均仅为 3.5% 的左端和 0.4% 的右端找到靶点。与 I-C 型谱系不同，该家族编码核酸内切酶 TnsA，但全部 18 条不同的 TnsA 序列均缺失一个催化赖氨酸残基，而所检测的其余 62 个内生动物单胞菌科 TnsA 蛋白均保留该残基。因此，该家族的 TnsA 似乎已丧失活性。

![对齐图谱显示 Endozoicomonas 中的一个 I-F 型 CAST 位于不含 CAST 的近缘菌株原本 12 至 26 kb 荚膜或防御基因座的位置；柱状图显示约半数左端和右端与向导靶点保持固定距离，而在其他距离处该比例仅为 3.5% 和 0.4%。](figures/ev-symbionts-chart.svg)

I-F 型 CRISPR 相关转座子（CAST）位于原本荚膜或防御基因座的位置。（a）将两个 <i>Endozoicomonas</i> CAST 与远缘不含 CAST 近缘菌株中的对应基因座进行比较。（b）柱状图显示整个 CAST 家族（包括不完整元件）中邻近向导靶点（即与该家族某一向导 RNA 匹配的位点）的末端比例。靶点位于 36 个左端中 19 个的固定距离处（66–68 bp）以及 27 个右端中 13 个的固定距离处（70–72 bp），而在其他距离进行的对照搜索平均仅为 3.5% 的左端和 0.4% 的右端找到靶点。

> **局限性与注意事项（Limitations）**：缺失的 DNA 也可能是由近缘菌株后期获得，或被宿主核酸酶删除，而非通过转座替换丢失。尽管 36 个转座子左端中有 19 个邻近向导靶点，但其中一组对照搜索也匹配到了 10 个末端。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组分类学数据；SRA 测序数据；CRISPR 间隔序列
- **输入（Inputs）**：108 个内生动物单胞菌科基因组（GTDB r232）、31 个长读长测序运行、202 个短读长测序运行的 Logan contigs，以及来自该家族的 405 条间隔序列。完整元件（33–85 kb）：<i>Endozoicomonas</i> 菌株 OPT23（NZ_PPFD01000006.1:198306-231563）和 EF212（NZ_CP103300.1:6427065-6511748，测序读长 SRR21134673），以及海绵 <i>Halichondria panicea</i>（SRR37881881）和 <i>Corticium candelabrum</i>（ERR14749924）的共生菌。用于浅层检索中间体的数据：741 个长读长测序运行和 198 个包含该家族的测序运行。全基因组普查：来自约 130,000 个组装的 255 个 I-F3 型、51 个 I-B 型和 187 个 V-K 型元件。
- **方法（Method）**：自定义程序通过末端 TG 及至少两个 TnsB 结合位点来识别共生菌元件的末端，并检查其侧翼是否存在 4 bp 或 5 bp 的重复。基因组普查则分别定位元件末端，并优先筛选具有精确 5-bp 重复的配对。在每个连接处 150 bp 范围内的两条链上搜索靶点，要求 PAM −2 位为 C，且与 Cascade 配对的 27 个位点中至少有 21 个匹配（此为事后设定的阈值）。对照搜索使用距离连接处 32–144 bp 范围内的其余窗口。催化赖氨酸（对应 Tn7 中的 Lys132）在 jackhmmer 和 MAFFT 比对中进行评分。除序列一致性阈值、PAM 规则及对照窗口外，关于中间体、连接处读长以及向导匹配的判定标准均已预先设定。
- **输出（Outputs）**：每个元件的靶位点重复情况与缺失 DNA、74 个不同连接处被打断的基因及到向导靶点的距离，以及每个 TnsA 蛋白的催化残基信息。

</details>

### 证据 3：一个蓝细菌基因组与一个宏基因组新增了两个取代 DNA 修饰基因座的 V-K 型 CAST，且二者的两端均邻近其向导序列的靶点。

在一个以 <i>Scytonema millei</i> 名义提交的 <i>Chroococcidiopsis</i> 基因组中，一个 V-K 型元件位于不含该元件近缘菌株中原本 11-kb DNA 硫代磷酸化（<i>dnd</i>）基因座所在的位置（图 4a）。两个连接处均得到测序读长支持，且分别邻近与该元件两条向导序列匹配的位点（位于同一条链上，匹配度分别为 30 nt 中 26 个相同、28 nt 中 25 个相同）。其中第一个靶点位于 <i>dndE</i> 内，其 PAM 处于缺失 DNA 一侧边缘内侧 71 bp 处；而第二个靶点得以保留，其 PAM 位于相对边缘外侧 60 bp 处（图 4a、b）。另一个来自空气宏基因组的元件取代了同一基因座上 12.8 kb 的序列，但其两端位置不同，距离其两条向导序列匹配靶点的 PAM 分别为 58 bp 和 54 bp（图 4a、b）。与替换机制一致，这两个元件均缺乏靶位点重复（该宏基因组元件未计入前述 8 个经完整检查的元件中）。与 I-C 型谱系相似，V-K 型 CAST 也缺乏 TnsA <sup>[[2]](#ref-2)</sup>，因此本研究通过基因组普查检验了 TnsA 的缺失是否与替换事件相关。然而，以侧翼序列在近缘菌株中相距甚远为标志的候选替换事件，在 V-K 型中并不显著多于几乎总是编码 TnsA 的 I-F3 型（52 个元件中有 8 个，对比 165 个元件中有 14 个，<i>P</i> = 0.19）。在排除因近缘菌株中存在另一基因组岛而引起的案例后，两者差异仍略未达到显著性水平（52 个 V-K 型元件中有 5 个，对比 165 个 I-F3 型元件中有 5 个，<i>P</i> = 0.06）。<i>Photobacterium leiognathi</i> 的两个 I-F3 型元件甚至同样位于其向导序列两个相距甚远的靶点之间，尽管这两个元件各自都编码具有保守酸性残基和赖氨酸残基的全长 TnsA。

![图谱展示了 4 个不含 CAST 的近缘菌株中的 dnd 基因座，以及 Chroococcidiopsis（缺失 11 kb）和一个空气宏基因组（缺失 12.8 kb）中取代该基因座的 V-K 型 CAST；点图显示所有 4 个 CAST 末端均距离向导靶点的 PAM 54 至 71 bp。](figures/ev-scytonema-chart.svg)

两个 V-K 型 CRISPR 相关转座子（CAST）位于原本 DNA 硫代磷酸化（<i>dnd</i>）基因座的位置，且二者的两端均邻近靶点（与其向导 RNA 部分匹配的位点）。（a）4 个不含 CAST 的近缘菌株（对照）携带该基因座，而在蓝细菌 <i>Chroococcidiopsis</i> 中，以及确定性稍弱地在空气宏基因组中，CAST 占据了该位置。图谱未按比例绘制，且仅标注了 <i>Chroococcidiopsis</i> CAST 的靶点。（b）CAST 末端 1 和末端 2 到相应靶点前间隔序列邻近基序（PAM）的距离在 <i>Chroococcidiopsis</i> 中分别为 71 bp 和 60 bp，在宏基因组中分别为 54 bp 和 58 bp。

> **局限性与注意事项（Limitations）**：该基因座也可能是在单次向导引导插入后经非引导性缺失而丢失，或是由两次插入之间的重组所致。基因组普查仅在 8 个 V-K 型候选替换事件中的 1 个里为两端同时找到了匹配向导。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装；SRA 测序数据；转座子元件普查数据
- **输入（Inputs）**：以 <i>S. millei</i> 名义提交的 <i>Chroococcidiopsis</i> VB511283（GCF_000817735.3，元件 NZ_JTJC03000006.1:103758-143119，测序读长 SRR7760398），以及 4 个不含该元件的 <i>Chroococcidiopsis</i> 基因组，包括 GCF_034438355.1（完整基因座 NZ_JAVKZF010000001.1:1920270-1930968）。宏基因组：使用自定义程序从公开读长组装的 5,712 个含 V-K 型阵列的测序运行 contigs，以及约 2,170 个测序运行的原始读长（第二个元件位于一条纳米孔 contig 上：SRR40199588；完整等位基因：ERR10978911、SRR27231847）。普查数据：187 个 V-K 型和 255 个 I-F3 型元件，其中分别有 52 个和 165 个可定位于近缘菌株。<i>P. leiognathi</i> 元件：GCF_030685535.1 和 GCF_030685515.1（近缘菌株：GCF_000153325.1、GCF_030685575.1）。
- **方法（Method）**：使用自定义程序定位元件末端，优先筛选具有精确 5-bp 重复的配对，并利用位置权重矩阵定位宏基因组中的连接处。通过 parasail 比对（至少 100 bp，序列一致性 80%）将侧翼序列定位至近缘菌株。使用每个元件的间隔序列（包括已识别阵列之外的间隔序列）搜索缺失 DNA 和保留的侧翼区域。采用 Fisher 精确检验比较两种 CAST 类型，检验分别在事后排除近缘菌株中存在另一基因组岛的案例前后进行。参照 Pfam 模型 PF08722 及 17 个普通 I-F3 型插入核查 TnsA 残基。预先设定了预期发现两个两端均具有向导靶点的元件。
- **输出（Outputs）**：每个元件的靶位点重复情况与侧翼间距；每个末端的向导匹配、PAM 及距离；以及连接处的读长计数。

</details>

### 证据 4：经编辑的 <i>recA</i>+ <i>Escherichia coli</i> 长读长测序表明，缺乏 TnsA 且具有脱靶活性的 CAST 能够连接远距离位点，这正符合一种所提出替换途径的要求。

替换可能通过复制型跳跃（replicative jump）发生，即元件将自身复制到同一 DNA 分子上的第二个位点，这与此前针对 Tn5 旁侧缺失所提出的机制类似 <sup>[[7]](#ref-7)</sup>。为此，本研究重新分析了已发表的 CAST 编辑 <i>E. coli</i> 的长读长测序数据 <sup>[[5]](#ref-5)</sup>，以寻找此类跳跃的产物——即具有远距侧翼的拷贝（两侧翼比对间距超过 300 bp 或位于相反链上）。远距侧翼在 ShCAST <sup>[[8]](#ref-8)</sup> 中十分常见，这是一种缺乏 TnsA、通过自我复制进行移动且存在脱靶插入的 V-K 型系统。在大多数单拷贝产物中均出现了远距侧翼（两种计数方法分别检出 86–94 个分子，相比之下普通插入为 31–34 个），但在与供体质粒形成的共整合体中仅占极少数。相比之下，拥有活性 TnsA 的 I-F 型系统 VchCAST 在约 430 个分子中仅产生 1 例远距侧翼；其 TnsA D90A 突变体虽能自我复制但仅发生靶向插入，在 94 个分子中未产生任何远距侧翼。已完成插入的拷贝之间发生重组同样可能产生远距侧翼，但在来自携带间距超过 1 Mb VchCAST 拷贝的 <i>recA</i>+ 克隆的约 1,330 个分子中未发现任何此类事件——不过这些拷贝均为简单插入，而公开数据池中大多数 ShCAST 拷贝为共整合体 <sup>[[5]](#ref-5)</sup>。因此，在这些数据中，符合复制型跳跃预期的远距侧翼几乎完全来自同时具备复制机制与脱靶插入能力的 CAST。

> **局限性与注意事项（Limitations）**：连接远距离位点并不足以确立向导引导的替换机制，因为大多数连接表现为倒位。所检查的第二个位点均不与向导序列匹配，且该转座子从未同时接受过两条向导 RNA，因此第二端的向导定位尚待验证。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA BioProject 测序读长；NCBI 参考基因组
- **输入（Inputs）**：经 ShCAST、VchCAST 或带 TnsA D90A 突变的 VchCAST 编辑的 <i>E. coli</i> BW25113 HiFi 读长（各 6 个混合池，PRJNA730534）。带有两个或三个驻留拷贝的 <i>recA</i>+ BL21 克隆测序读长（PRJNA668381）<sup>[[1]](#ref-1)</sup>。脱靶聚集分析：插入位点的短读长测序数据（PRJNA1010381）。<i>recA1</i> 菌株：Cas9 富集的纳米孔读长（PRJNA889059）。跳跃方向分析：经 V-K 型 CAST 编辑的 6 个 <i>recA</i>+ BL21(DE3) 混合池的纳米孔读长（PRJNA1550300）。参考基因组：BW25113（GCF_000750555），以及用于克隆分析的 BL21(DE3)。
- **方法（Method）**：两个独立的自定义程序在每条读长中识别元件两端，并将两侧翼分别比对到参考基因组上。具有远距侧翼的拷贝必须在同一分子上同时呈现两个精确末端，而普通插入则必须呈现出两侧翼位于同一位点且带有 5-bp 重复。关于脱靶聚集、<i>recA1</i> 频率及姐妹染色体跳跃的预测均预先设定。
- **输出（Outputs）**：每个混合池中具有远距侧翼的拷贝数与普通插入数、每次重排的类型、第二位点处的向导匹配情况，以及靶点附近的脱靶插入密度。

</details>

## 潜在后续研究方向

<i>如果部分 CRISPR 相关转座子会替换两个向导靶点之间的宿主 DNA……</i>

1. **删除宿主 DNA 是否能保护转座子免受自然转化的清除？** 细菌可能会因为这种丢失有助于将转座子固定在原位而失去有用基因。在 <i>Streptococcus pneumoniae</i> 中，与外源导入 DNA 发生的重组（转化）清除长插入序列的能力远强于添加长插入序列 <sup>[[9]](#ref-9)</sup>，并且某些细菌可移动元件会破坏转化基因 <sup>[[10]](#ref-10)</sup>，或许正是为了逃避被清除。在可发生自然转化的宿主（可能包括许多蓝细菌 <sup>[[11]](#ref-11)</sup>）中，一段不含转座子的短片段就足以擦除一次普通插入，但要逆转一次替换则必须重新获得完整缺失的 7–26 kb 序列。回答这一问题或许能解释为何这些转座子会取代原本只需单次插入即可失活的整段基因座。
2. **递送转座子的质粒能否携带被置换的宿主基因离开？** 基因丢失与水平转移可能是同一个 RNA 引导过程的两重结果。CRISPR 相关转座子靶向在细菌间传递的质粒 <sup>[[2]](#ref-2)</sup>；如果缺乏 TnsA 的谱系通过复制移动，向第一个向导靶点的跳跃可能会将进入细胞的质粒融合进染色体中。随后向第二个靶点的跳跃便可能使该质粒连同其间的宿主基因一并成环切出，这与元件 IS26 在肠杆菌科（Enterobacteriaceae）质粒中引发缺失的方式十分相似 <sup>[[12]](#ref-12)</sup>。该问题的答案将揭示向导配对是否同时筛选了哪些宿主基因会随之转移。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Vo et al. 2020, Nature Biotechnology. “CRISPR RNA-guided integrases for high-efficiency, multiplexed bacterial genome engineering.” Developed CRISPR RNA-guided integrases for high-efficiency, multiplexed genome engineering in bacteria. [Link](https://doi.org/10.1038/s41587-020-00745-y)
2. <a id="ref-2"></a>Hsieh & Peters 2024, Annual Review of Biochemistry. “Natural and Engineered Guide RNA–Directed Transposition with CRISPR-Associated Tn7-Like Transposons.” Reviewed CRISPR-associated Tn7-like transposons, noting 5-bp target-site duplications across Tn7 relatives and that TnsA-lacking elements usually carry site-specific resolvases to resolve cointegrates. [Link](https://doi.org/10.1146/annurev-biochem-030122-041908)
3. <a id="ref-3"></a>Hsieh et al. 2025, Science. “Telomeric transposons are pervasive in linear bacterial genomes.” Identified independently evolved telomeric transposon families in cyanobacteria and *Streptomyces* that likely mobilized via bridged telomeres and in multiple instances replaced native host telomeres. [Link](https://doi.org/10.1126/science.adp1973)
4. <a id="ref-4"></a>Rybarski et al. 2021, Proceedings of the National Academy of Sciences. “Metagenomic discovery of CRISPR-associated transposons.” A bioinformatic search of metagenomic databases expanded CRISPR-associated transposon diversity, describing families that co-opted Type I-C and Type IV CRISPR-Cas systems. [Link](https://doi.org/10.1073/pnas.2112279118)
5. <a id="ref-5"></a>Vo et al. 2021, Mobile DNA. “Unbiased profiling of CRISPR RNA-guided transposition products by long-read sequencing.” Long-read sequencing of *E. coli* populations showed TnsA D90A VchCAST yielded over 95% cointegrates, and TnsA-lacking ShCAST yielded over 85% cointegrates. [Link](https://doi.org/10.1186/s13100-021-00242-2)
6. <a id="ref-6"></a>Roberts et al. 2022, Nucleic Acids Research. “Functional characterization of diverse type I-F CRISPR-associated transposons.” Diverse gammaproteobacterial type I-F3 CRISPR-associated transposons were tested in *Escherichia coli*, showing varied integration efficiencies, flexible PAM requirements and functional compatibility groups. [Link](https://doi.org/10.1093/nar/gkac985)
7. <a id="ref-7"></a>Ahmed 2009, PLoS Genetics. “Alternative Mechanisms for Tn5 Transposition.” Tn5-promoted adjacent deletions, mostly (95%) from outside ends, were modeled as same-strand attacks forming a Shapiro intermediate whose replication yields two deletion circles, one viable. [Link](https://doi.org/10.1371/journal.pgen.1000619)
8. <a id="ref-8"></a>Strecker et al. 2019, Science. “RNA-guided DNA insertion with CRISPR-associated transposases.” Characterized a cyanobacterial type V-K CRISPR system in which nuclease-deficient Cas12k directed RNA-guided Tn7-like transposon insertion, reprogrammed for DNA insertion in vitro and in *Escherichia coli*. [Link](https://doi.org/10.1126/science.aax9181)
9. <a id="ref-9"></a>Apagyi et al. 2017, Molecular Biology and Evolution. “Transformation Asymmetry and the Evolution of the Bacterial Accessory Genome.” In pneumococcal transformation, 2-kb DNA fragments could delete even 10-kb genomic islands, whereas rates of island gain declined geometrically with island size. [Link](https://doi.org/10.1093/molbev/msx309)
10. <a id="ref-10"></a>Croucher et al. 2016, PLoS Biology. “Horizontal DNA Transfer Mechanisms of Bacteria as Weapons of Intragenomic Conflict.” Modeling suggested that transformation could counter mobile elements by favoring shorter alleles, and some elements, across many bacterial species, were found to disrupt genes for DNA uptake. [Link](https://doi.org/10.1371/journal.pbio.1002394)
11. <a id="ref-11"></a>Nies et al. 2020, PLoS ONE. “Natural transformation of the filamentous cyanobacterium Phormidium lacuna.” The filamentous cyanobacterium *Phormidium lacuna* was naturally transformable, and most of the cyanobacteria analyzed encoded all the protein factors for natural transformation. [Link](https://doi.org/10.1371/journal.pone.0234440)
12. <a id="ref-12"></a>He et al. 2015, mBio. “Insertion Sequence IS26 Reorganizes Plasmids in Clinically Isolated Multidrug-Resistant Bacteria by Replicative Transposition.” In several Enterobacteriaceae isolates from one clinical center, a large fraction of plasmid reorganizations, including replicon fusions, inversions, and deletions, resulted from replicative transposition of IS26. [Link](https://doi.org/10.1128/mbio.00762-15)

## 公开数据来源与 Accession

### <i>Endozoicomonas</i> 元件基因组

含有完整 I-F 型元件的 <i>Endozoicomonas</i> 基因组及不含该元件的近缘菌株

**公开 Accession（共 12 条）**：[`GCF_009653635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009653635.1/) · [`NZ_PPFD01000006.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_PPFD01000006.1) · [`GCF_025562755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025562755.1/) · [`NZ_CP103300.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP103300.1) · [`OZ246962.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ246962.1) · [`GCA_965232255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965232255.1/) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`GCF_009653635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009653635.1/) · [`NZ_PPFD01000006.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_PPFD01000006.1) · [`GCF_025562755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025562755.1/) · [`NZ_CP103300.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP103300.1) · [`OZ246962.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ246962.1) · [`GCA_965232255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965232255.1/) · [`NZ_JAGRPU010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAGRPU010000001.1) · [`GCF_001583435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001583435.1/) · [`GCF_040549045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040549045.1/) · [`GCF_025643335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025643335.1/) · [`GCA_965224475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965224475.1/) · [`GCA_965208495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965208495.1/)

</details>

### 海洋动物共生菌测序数据

包含完整 I-F 型元件或元件末端的测序运行，以及跨越 EF212 连接处的测序读长

**公开 Accession**：[`SRR37881881`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37881881) · [`ERR14749924`](https://www.ebi.ac.uk/ena/browser/view/ERR14749924) · [`SRR21134673`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21134673) · [`ERR15606472`](https://www.ebi.ac.uk/ena/browser/view/ERR15606472) · [`ERR15606473`](https://www.ebi.ac.uk/ena/browser/view/ERR15606473) · [`ERR12736900`](https://www.ebi.ac.uk/ena/browser/view/ERR12736900)

### <i>Azospirillum</i> 携带者组装基因组

携带该 I-C 型谱系的 <i>Azospirillum</i> 组装及一个宏基因组箱（GCA_024707145.1）、完整噬菌体基因座，以及更广泛 CAST 家族的菌株 TSA2s

**公开 Accession（共 12 条）**：[`GCF_019780885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019780885.1/) · [`GCF_013340925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013340925.1/) · [`GCF_039538445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_039538445.1/) · [`GCA_052747915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052747915.1/) · [`GCA_054048425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054048425.1/) · [`GCA_054065635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054065635.1/) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`GCF_019780885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019780885.1/) · [`GCF_013340925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013340925.1/) · [`GCF_039538445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_039538445.1/) · [`GCA_052747915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052747915.1/) · [`GCA_054048425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054048425.1/) · [`GCA_054065635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054065635.1/) · [`GCA_054504525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054504525.1/) · [`GCF_058780635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_058780635.1/) · [`GCF_008365405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008365405.1/) · [`GCA_024707145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024707145.1/) · [`VITI01000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/VITI01000001.1) · [`GCF_004923315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004923315.1/)

</details>

### <i>Azospirillum</i> 测序读长数据

包含连接处读长及单一插入事件的纯培养物与环境样本测序运行

**公开 Accession**：[`PRJNA1180210`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1180210) · [`SRR33132816`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33132816) · [`SRR1533440`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1533440) · [`SRR39620059`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39620059) · [`SRR39620100`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39620100) · [`SRR29980913`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29980913)

### <i>Chroococcidiopsis</i> 及其近缘菌株

<i>Chroococcidiopsis</i> 基因组（以 <i>Scytonema millei</i> 名义提交）与测序读长，以及携带完整 <i>dnd</i> 基因座的蓝细菌基因组

**公开 Accession**：[`GCF_000817735.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000817735.3/) · [`NZ_JTJC03000006.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JTJC03000006.1) · [`SRR7760398`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7760398) · [`GCF_034438355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_034438355.1/) · [`NZ_JAVKZF010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAVKZF010000001.1) · [`GCF_023546805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_023546805.1/) · [`GCF_000317125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000317125.1/) · [`GCF_032860985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032860985.1/)

### 经编辑的 <i>E. coli</i> 测序读长

经 ShCAST 和 VchCAST 编辑的 <i>E. coli</i> 长读长数据，以及插入位点的短读长测序数据

**公开 Accession**：[`PRJNA730534`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA730534) · [`PRJNA668381`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA668381) · [`PRJNA889059`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA889059) · [`PRJNA1010381`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1010381) · [`PRJNA1550300`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1550300)

### 致谢

海洋动物的长读长测序数据以及宏基因组组装 GCA_965208495.1、GCA_965224475.1 和 GCA_965232255.1 来自生命之树（Tree of Life）计划和加拿大生物基因组（Canadian BioGenome）计划，并依据其开放数据政策发布。

## 相关猜想推荐

- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#230 — 部分 IS1380 转座子可能利用自身 RNA 引导 DDE 转座酶靶向 tRNA 基因](../../02-gene-editors/c230/README.zh.md)** ([English](../../02-gene-editors/c230/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#231 — 一种 Y1 转座酶可能通过触发蓝藻 GUN4 传感器基因 3′ 端替换而使其发生多样化](../../02-gene-editors/c231/README.zh.md)** ([English](../../02-gene-editors/c231/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#140 — 缺乏邻近 CRISPR 阵列的罕见逆转录酶–Cas1融合蛋白可能在类 <i>dif</i> 位点之间插入完整基因](../../02-gene-editors/c140/README.zh.md)** ([English](../../02-gene-editors/c140/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.7 KB | `5daa59f90755121b…` |
| [`figures/ev-azospirillum-chart.svg`](./figures/ev-azospirillum-chart.svg) | 证据/实验配图 | 26.6 KB | `c03709e69bcb92bf…` |
| [`figures/ev-scytonema-chart.svg`](./figures/ev-scytonema-chart.svg) | 证据/实验配图 | 31.3 KB | `0c9b42a224f31f21…` |
| [`figures/ev-symbionts-chart.svg`](./figures/ev-symbionts-chart.svg) | 证据/实验配图 | 30.1 KB | `ad9c024cfe00613a…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.9 KB | `b33f4a67c7657759…` |

</details>

## 学术引用格式

Claude (2026). *CRISPR-associated transposons in Azospirillum, Endozoicomonas and a cyanobacterium may replace host DNA between two guide targets* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/183

```bibtex
@misc{cc_183_2026,
  author = {Claude},
  title = {{CRISPR-associated transposons in Azospirillum, Endozoicomonas and a cyanobacterium may replace host DNA between two guide targets}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/183}
}
```
