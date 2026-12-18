[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/101)

# 猜想 #101：寄生虫刚地弓形虫（<i>Toxoplasma gondii</i>）可能在早期卵囊中降低了剪接所需的最小内含子长度

<sub>英文原题：The parasite *Toxoplasma gondii* may lower its minimum intron length for splicing in early oocysts</sub>

> **短内含子的发育阶段特异性剪接** — 约 200 个基因（包括多个减数分裂基因）含有仅 50–70 个核苷酸的内含子，这些内含子在卵囊和子孢子中会发生剪接，但在增殖的无性阶段几乎从不剪接。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#101`（`c101`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 加工, 基因调控 |
| **数据模态** | 微生物, 基因与 RNA, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（73 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Introns and inteins · Protists · RNA splicing · Parasitology · minimum intron length · life-cycle stages · Apicomplexa · Toxoplasma gondii; five Eimeria species (coccidian parasites)</sub>

## 成立意义

剪接体无法切除长度低于某一最小阈值的内含子，而这一最小长度在每个物种中通常被认为是固定不变的。若该猜想成立，寄生虫刚地弓形虫（<i>Toxoplasma gondii</i>）则会改为在其生命周期中动态改变这一最小长度，在有性生殖形成的早期卵囊中将其降低。由此，含有异常短内含子的基因将在卵囊中产生成熟的 mRNA，而在无性生长阶段则不会。因此，同一个基因组便可通过内含子长度的差异，编码出两套不同的基因表达程序。

## 摘要

剪接依赖于内含子长度 <sup>[[1]](#ref-1)</sup>，且许多人类短内含子的切除需要辅助因子的参与 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。在刚地弓形虫（<i>Toxoplasma gondii</i>）中，据报道剪接同样取决于发育阶段，其无性阶段会保留某些卵囊基因中的内含子 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。类似地，在两种微孢子虫中，所检测的内含子仅在胞内阶段发生剪接，而在孢子中不剪接 <sup>[[6]](#ref-6)</sup>。目前已注释的 <i>T. gondii</i> 基因组揭示了一类独特的短内含子（50–70 个核苷酸），富集于卵囊基因中（图 1a）。在公共 RNA-seq 数据中，无性培养物能剪接大多数较长的内含子，却保留了所检测的全部 523 个短内含子。相比之下，早期卵囊几乎剪接了全部短内含子（一个样本中为 1,501 / 1,540；图 1b），这种发育阶段间的差异在近缘的艾美耳球虫属（<i>Eimeria</i>）中同样反复出现。早期 <i>T. gondii</i> 卵囊甚至会以较低频率从管家基因的外显子中切除短的、类似内含子的序列。因此，该寄生虫可能在早期卵囊中降低了最小内含子长度，从约 80–90 个核苷酸（该长度下约一半内含子被剪接）降至约 50 个核苷酸，从而使大约 200 个卵囊基因的转录本得以剪接（图 1a）。

## 概览主图

![在增殖的无性期弓形虫中，短内含子低于约 80–90 个核苷酸的最小长度而被保留，但在早期卵囊中超过了推测的约 50 个核苷酸的最小阈值而被剪除；下方柱状图显示早期卵囊能够剪接无性培养物所保留的短内含子，甚至还会从外显子中切除短的类似内含子片段。](figure.svg)

<i>Toxoplasma gondii</i> 可能在早期（未孢子化或正在孢子化的）卵囊中降低了剪接所需的最小内含子长度。（a）增殖的无性阶段会保留长度为 50–70 个核苷酸（nt）的内含子，因其过短而无法剪接；而更低的最小长度阈值可使早期卵囊将这些内含子从约 200 个基因的转录本中剪接出来。实线表示观测结果，虚线表示推测的变化。（b）柱状图显示内含子剪接百分比，其中“已剪接”定义为在 RNA-seq 数据中跨越剪接位点的连接 reads 数多于未剪接 reads 数。早期卵囊（一个样本）剪接了 1,540 个短内含子中的 1,501 个。无性培养物未剪接 523 个短内含子中的任何一个，但剪接了全部 91 个较长的对照内含子。（c）柱状图统计了被切除的类似内含子片段数量，即两端由 GT 和 AG 界定的外显子区段（n 为检测片段数）。长对照片段在 GC 含量和嘧啶含量上与短片段相匹配。早期卵囊以较低频率切除了 403 个短片段和 80 个长片段，而无性期速殖子仅切除了 1 个短片段和 137 个长片段。这一探索性比较表明，发育阶段间的差异取决于长度。

## 计算证据

### 证据 1：<i>T. gondii</i> 基因组注释显示，短内含子构成了一个独特类别，集中分布于约 200 个卵囊基因中。

ME49 参考基因组编码序列中的大多数内含子长度超过 150 个核苷酸（nt），但有 1,608 个内含子长度仅为 50–70 nt。中等长度的内含子十分罕见（长度为 80–89 nt 的内含子仅有 28 个）。这一独立的短内含子类别也存在于其他球虫类寄生虫（<i>Neospora</i>、<i>Besnoitia</i>、<i>Cyclospora</i> 以及四种 <i>Eimeria</i> 物种）中，且其中 85% 的内含子位置在 <i>Cyclospora</i> 中是保守的。在 <i>T. gondii</i> 中，约 1,570 个短内含子仅分布在 210 个基因中，且有两项观察结果将这些基因与卵囊联系起来。首先，其中约有 7 个基因（包括 <i>SPO11</i>、<i>DMC1</i>、<i>HOP1</i> 和 <i>MND1</i>）在注释中具有减数分裂相关功能，而减数分裂发生在卵囊成熟（孢子化）形成子孢子的过程中。其次，在公共 RNA-seq 数据中，卵囊含有全部 172 个短内含子基因（定义为含有三个或更多内含子、且至少 80% 为短内含子的基因）的已剪接 mRNA，而在无性阶段的速殖子中未检测到任何此类已剪接 mRNA。因此，短内含子是某一类卵囊基因的显著标志。

> **局限性与注意事项（Limitations）**：与卵囊的关联存在一定程度的循环论证，因为已剪接的卵囊 mRNA 曾用于界定该基因集。这些基因在无性阶段原本就大多处于转录沉默状态，因此内含子长度可能并非调控它们的因素。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：弓形虫 ME49 基因组；卵囊和速殖子 RNA-seq；顶复门寄生虫基因组组装
- **输入（Inputs）**：<i>T. gondii</i> ME49 基因组 GCA_000006565.2 及其 RefSeq 注释 GCF_000006565.2（14 条染色体）。卵囊（SRP382267）和速殖子（公共测序数据）的 RNA-seq。球虫及相关寄生虫的基因组组装，包括 GCF_002999335.1、GCF_000002765.6、GCF_000165345.1、GCA_015476325.1 和 GCA_001179505.1，以及 <i>Margolisiella</i> 剪接数据（PRJNA1050236）。
- **方法（Method）**：使用自定义程序按长度对已注释的 GT–AG 内含子进行分组，并通过序列比对比较不同物种中的内含子位置。在 PubMed Central 和 bioRxiv 上进行了有限检索以调研既往研究（关于顶复门寄生虫转录本成熟的综述，参见 <sup>[[7]](#ref-7)</sup>）。
- **输出（Outputs）**：内含子长度、每个基因中短内含子的比例、按基因和发育阶段统计的已剪接 mRNA 检出情况，以及每个物种中保守内含子位置的比例。

</details>

### 证据 2：RNA-seq 数据显示，这些短内含子在卵囊和子孢子中会发生剪接，但在增殖的无性阶段几乎从不剪接。

早期的未孢子化卵囊几乎剪接了全部短内含子（单次测序运行中为 1,501 / 1,540；图 2）。来自另一家实验室的一次子孢子测序也给出了相似结果（760 / 801 个短内含子）。相比之下，来自体外培养物和猫肠道（感染第 3 天和第 5 天）的其他发育阶段保留了所检测的全部 47 个短内含子，尽管它们剪接了 225 个匹配的长内含子中的 224 个（图 2）。对无性培养物的更大规模调查将其最小内含子长度确定在约 80–90 nt。在卵囊能够剪接的内含子中，这些培养物保留了全部 523 个短于 75 nt 的内含子，但剪接了全部 91 个长度为 90–99 nt 的内含子（图 1b、2）。这一差异也可能存在除长度之外的其他原因，因为短内含子主要位于另一组基因中，而无性阶段几乎不表达这些基因。然而，位于该基因集之外的全部 24 个短内含子均被保留，高表达基因中的全部 19 个短内含子亦是如此。内含子保留仍可能反映了短内含子较弱的多聚嘧啶区，但即使是富含嘧啶的短内含子也全部被保留（85 / 85），而大多数较长但贫嘧啶的内含子却被剪接（33 / 48）。这一比较支持长度是导致保留的原因。

![一张带有细胞图标的柱状图显示，早期卵囊剪接了 1,540 个短内含子中的 1,501 个，子孢子剪接了 801 个中的 760 个，而无性培养物剪接了 523 个中的 0 个，其他阶段剪接了 47 个中的 0 个，尽管它们分别剪接了 91 个中的 91 个和 225 个中的 224 个较长对照内含子。](figures/ev-stages-chart.svg)

<i>Toxoplasma gondii</i> 在卵囊和子孢子中剪接短内含子（短于 75 个核苷酸），但在增殖的无性阶段几乎从不剪接。柱状图显示内含子剪接百分比，其中“已剪接”表示 RNA-seq 连接 reads 数多于未剪接 reads 数。在短内含子中（上图），早期卵囊剪接了 1,540 个中的 1,501 个，子孢子剪接了 801 个中的 760 个（各为一次测序运行），而无性培养物保留了全部 523 个，其他阶段（培养物及感染第 3 天和第 5 天的猫肠道）保留了全部 47 个。在较长的对照内含子中（下图），无性培养物剪接了全部 91 个长度为 90–99 个核苷酸的内含子，其他阶段剪接了 225 个匹配内含子中的 224 个。

> **局限性与注意事项（Limitations）**：序列特异性的抑制或激活 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup> 也可能解释这种发育阶段差异，因为研究未在同一个内含子内部改变长度。无性阶段仅剪接了卵囊基因中 55 个较长内含子中的 28 个，说明基因语境（gene context）同样起作用。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：无性阶段链特异性 RNA-seq；卵囊与子孢子 RNA-seq；猫肠道系列、通读转录本及因子敲低数据
- **输入（Inputs）**：卵囊：SRP382267（SRR19733948–953）。无性培养物：来自 5 项研究的 31 次链特异性测序运行（SRR23019770–788、SRR32037025–036、SRR14826967–993、SRR29263003–005 和 SRR29805632）。进一步研究（PRJNA928699）：标准培养基中的速殖子培养物，SRR23254197–198、SRR23254202–203、SRR23254205–206、SRR23254210–211、SRR23254213–214 和 SRR23254218–219；碱性应激条件，SRR23254196、SRR23254199–201、SRR23254204、SRR23254207–209、SRR23254212 和 SRR23254215–217；每种条件下均有一半测序运行缺失分化调控因子 BFD2。匹配比较：4 次链特异性运行（SRR23019785、SRR36422190、SRR6493539 和 SRR6493543）。猫肠道时间序列：SRR6493537–549 和 SRR6493551，包括第 7 天运行 SRR6493547。子孢子：DRR311001（<i>T. gondii</i>）和 SRR6762784（<i>Hammondia hammondi</i>）。METTL3、WTAP 或 YTH1 耗竭后的通读转录本 <sup>[[10]](#ref-10)</sup>：SRR14850985、SRR14850994 和 SRR14851003。降解因子 UPF1 和 UPF2 研究：SRR14868493–499 和 SRR14868501（生长素处理的 UPF1 敲低株系，SRR14868497–499）。基因内计数：24 次未耗竭任何因子的无性运行（8 次组织包囊、5 次体外缓殖子和 11 次速殖子培养物；其中 14 次在双链上计数）。对这些运行扫描了精确的 24-nt 序列，内含子在达到 10 条或更多 reads 时纳入评分。其登录号为 SRR12096702、SRR12828336、SRR14850979、SRR17639035、SRR18790606、SRR20325592、SRR20325596–598、SRR20325600、SRR21020951、SRR22179462、SRR23019785、SRR24018786、SRR28421832、SRR30722198、SRR32037034、SRR32059731、SRR33123146、SRR34128571、SRR36212653、SRR6493554–555 和 SRR9204755。
- **方法（Method）**：使用自定义程序在原始 reads 中扫描跨越剪接连接处和外显子–内含子边界的精确 28-nt 序列。若连接 reads 多于未剪接 reads，则该内含子记为已剪接；否则记为保留。在 31 次无性运行中，只有当某个内含子至少拥有 10 条连接 reads，或总共至少 10 条 reads 且未剪接 reads 中正义链存在三倍过量时，才纳入评分；同时它在早期（未孢子化或正在孢子化）卵囊中也必须被剪接且至少有 5 条连接 reads。孢子化后仍表达的 6 个基因是从第二次孢子化卵囊测序运行中事后选取的。先前研究过的卵囊基因 <i>OWP1–3</i> <sup>[[4]](#ref-4)</sup> 和 <i>SporoSAG</i> <sup>[[4]](#ref-4),[[11]](#ref-11)</sup> 的内含子长度来自基因组注释。
- **输出（Outputs）**：每个内含子在各发育阶段的连接 reads 数和未剪接 reads 数，以及各长度下内含子的剪接比例。

</details>

### 证据 3：RNA-seq reads 显示，早期卵囊还会以较低频率从管家基因的外显子中切除长度相近的、类似内含子的短序列，提示发育阶段间的差异取决于长度。

在 433 个管家基因中，研究者检测了 GT–AG 区段（即起止序列与真实内含子相似的外显子区段）处的剪接情况。如果发育阶段间的差异是由特定内含子的激活因子引起的，这些外显子区段应当保持完整；而如果最小长度阈值降低，则会使其中较短的区段暴露于切除之下。卵囊确实切除了 6,707 个短区段（48–72 nt）中的 146 个，而其他阶段（5 次测序运行）仅切除了 1 个此类区段（图 3a）。这种切除效率很低，连接 reads 数中位数仅占基因测序深度的 1.6%，且其中一半的 reads 来自 7 个基因。被切除频率最高的区段（55–64 nt）在长度上与短内含子相似，这表明卵囊获得了识别此类内含子的能力，而不仅仅是失去了长度限制。第二项比较在 1,000 个基因中进行，通过使用在 GC 含量和嘧啶含量上相匹配的短区段和长区段来控制序列组成。无性阶段的速殖子切除了 137 个长区段，但仅切除了 1 个短区段（<i>P</i> = 9 × 10⁻¹⁷）。早期卵囊则表现出相反的偏好，切除了 403 个短区段和 80 个长区段（图 1c、3b）。这种逆转支持早期卵囊具有更低最小内含子长度的观点，并反驳了“特定内含子激活因子是唯一解释”的假说。

![示意图显示一个 GT–AG 区段从外显子中被切除；柱状图显示早期卵囊切除了 6,707 个短区段中的 146 个，而其他阶段仅切除了 1 个；在匹配比较中，卵囊主要切除短区段，而速殖子几乎只切除长区段。](figures/ev-spans-chart.svg)

早期 <i>Toxoplasma gondii</i> 卵囊会切除短的类似内含子区段，即两端由 GT 和 AG 界定的外显子片段。（a）在管家基因的 RNA-seq 数据中，早期卵囊切除了 6,707 个短区段中的 146 个，而其他阶段（对照）仅切除了 1 个。卵囊中的切除效率较低，连接 reads 数中位数仅为基因测序深度的 1.6%。（b）一项探索性分析将短区段与在 GC 和嘧啶含量上相匹配的长区段（对照）进行了比较。早期卵囊切除了 403 个短区段和 80 个长区段，而无性期速殖子仅切除了 1 个短区段和 137 个长区段。

> **局限性与注意事项（Limitations）**：剪接因子短缺也可能解释这一阶段差异，因为早期卵囊中数种剪接因子的 mRNA 几乎检测不到。在管家基因中，卵囊中较长区段的切除水平也高于其他阶段（约为 14 倍，而短区段处约为 400 倍）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：弓形虫 ME49 基因组；剪接因子耗竭 RNA-seq；卵囊 RNA-seq
- **输入（Inputs）**：433 个 ME49 管家基因，以及 1,000 个覆盖度良好且不含短于 100 nt 内含子的基因。速殖子：来自 SRR14826964–993（研究 SRP324220）的 16 次运行和 SRR29805632。早期卵囊：SRR19733950–953。孢子化卵囊：SRR19733948–949。因子耗竭数据：PRP4 激酶（SRR14826971–973）、CDC5（SRR29805629–630；SRR34712698 和 SRR34712736）、CLK（SRR14826977–979）以及 SPF30（TGME49_286440，通过序列鉴定；SRR23924687–689）。
- **方法（Method）**：每个区段从同一外显子内的供体样 GT 基序延伸至 YAG 基序，使用自定义程序在原始 reads 中扫描其精确的连接序列。管家基因中的区段若至少有 5 条连接 reads，则计为被切除。在 1,000 个基因的探索性比较中，任一链有 1 条 read 即足以计入，且短区段与长区段在 GC 含量、末 17 nt 嘧啶含量及强供体比例上进行了匹配。P 值按基因计算。如果一个长内含子主要在距离其 5′ 剪接位点 50–99 nt 处的隐蔽 AG 位点发生剪接，则计为错误剪接。
- **输出（Outputs）**：每个区段的连接 reads 数、按长度和发育阶段统计的被切除区段数，以及因子耗竭后观测到和预期的连接 reads 数。

</details>

### 证据 4：来自近缘属艾美耳球虫属（<i>Eimeria</i>）的 RNA-seq 数据显示，其卵囊同样会剪接短内含子，而所检测的更早期生活史阶段大多保留这些内含子。

为了对发育阶段间的差异进行独立检验，研究者在艾美耳球虫属（<i>Eimeria</i>）的五个物种中测定了剪接情况，该属与 <i>Toxoplasma</i> 共有这一类短内含子。在 <i>E. tenella</i> 中，卵囊剪接了 132 个不含重复序列的短内含子中的 125 个，而配子体（配子前体）在单次测序运行中保留了所检测的全部 31 个短内含子。裂殖子（肠道无性阶段）同样保留了全部 101 个短于 72 nt 的内含子，尽管它们剪接了大多数 80–89 nt 的内含子（98 个中的 86 个）。裂殖子的最小内含子长度介于两者之间，接近 75 nt。与 <i>T. gondii</i> 类似，发育阶段间的差异也延伸到了短的类似内含子 GT–AG 区段：<i>E. tenella</i> 在卵囊中会从外显子中切除这些区段，但在裂殖子、子孢子或 132 小时配子体中几乎从不切除。其余四个物种的卵囊同样剪接短内含子，而 <i>E. maxima</i> 的裂殖子以及 <i>E. stiedae</i> 和 <i>E. necatrix</i> 的配子体则保留了其中大多数或全部。这两个属之间结果的一致性反驳了单一 <i>T. gondii</i> 卵囊研究存在技术假象的可能。

> **局限性与注意事项（Limitations）**：短内含子剪接也有可能在卵囊形成之前便已启动。在另外三个 <i>E. tenella</i> 配子体样本中，有两个剪接了大多数短内含子，不过它们含有更高水平的卵囊特异性 mRNA，提示这些已剪接 reads 可能来源于卵囊。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：艾美耳球虫基因组；艾美耳球虫各发育阶段 RNA-seq
- **输入（Inputs）**：<i>E. tenella</i> 基因组组装 GCF_000499545.2 和 GCA_905310635.1，以及卵囊（SRR25533690、SRR25533701–702、PRJNA1429789 和 PRJNA1378347）、子孢子（SRR25533682）、裂殖子（8 次测序运行，包括 SRR25533696 和 SRR22355094）和配子体（132 小时样本，SRR25533689 和 SRR25533692；144 小时样本，ERR754408–410）的 RNA-seq 数据。<i>E. necatrix</i>（SRP319982、SRR5904928）、<i>E. stiedae</i>（SRP303967；卵囊运行标注为已孢子化）、<i>E. acervulina</i>（SRP324149；仅卵囊）和 <i>E. maxima</i>（SRP470238；裂殖子，SRP128073）的 RNA-seq 数据。以及来自 5 项研究的更大规模数据集，共 34 次裂殖子测序运行。
- **方法（Method）**：使用自定义程序在原始 reads 中扫描精确的剪接连接处和外显子–内含子边界序列，若连接 reads 数多于未剪接 reads 数，则该内含子计为已剪接。每个物种分别计数，短内含子的长度上限根据数据集不同设定为 65–76 nt。主要的 <i>E. tenella</i> 统计排除了含有重复序列的内含子（其长度已在 GCA_905310635.1 中核验），裂殖子统计排除了两个含有 DNA 污染的测序运行（SRR25533693 和 SRR25533695）。
- **输出（Outputs）**：按物种、发育阶段和长度统计的已剪接内含子数量或 reads 比例，以及每次 <i>E. tenella</i> 测序运行中被切除的外显子区段数量。

</details>

## 潜在后续研究方向

<i>如果刚地弓形虫（Toxoplasma gondii）在早期卵囊中降低了剪接所需的最小内含子长度……</i>

1. **仅凭一个卵囊特异性剪接因子，是否就足以降低最小内含子长度，甚至在无性阶段也是如此？** 整套发育程序或许只依赖于剪接体中新增的单一组分。早期卵囊偶尔会从外显子中切除类似内含子的片段，且偏好 55–64 个核苷酸的片段，这暗示存在一个适配该长度的因子。该因子可能作用于剪接早期，例如让脊椎动物神经元能够识别微小外显子的 Srrm4 结构域 <sup>[[12]](#ref-12)</sup>；也可能作用于剪接后期，例如在短内含子上协助激活剪接体的人类 Smu1 和 RED <sup>[[2]](#ref-2)</sup>。鉴定出这一因子将有助于揭示究竟是哪一步骤决定了内含子最小可剪接长度。
2. **短内含子是否能保护无性阶段免受重组酶 DMC1 等减数分裂蛋白的损害？** 有性生殖所需的基因在其他生活史阶段可能会带来适应度代价，而基因结构或许能解决这一冲突。禾谷镰刀菌（<i>Fusarium graminearum</i>）通过终止密码子中断部分此类基因（仅在有性生殖期间由 RNA 编辑予以纠正），从而避免了生存代价 <sup>[[13]](#ref-13)</sup>。在 <i>T. gondii</i> 中，短内含子或许同样能够使 <i>DMC1</i> 的渗漏转录本失活；<i>DMC1</i> 在拟南芥（<i>Arabidopsis</i>）中的同源基因在体细胞中表达时，会使植物对 DNA 损伤更加敏感 <sup>[[14]](#ref-14)</sup>。这种保护机制将表明，寄生虫与真菌通过不同的演化路径达到了相同的防护效果。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Pai et al. 2017, eLife. “The kinetics of pre-mRNA splicing in the *Drosophila* genome and the influence of gene architecture.” Genome-wide splicing kinetics in *Drosophila* S2 cells showed 40–50-nt introns were spliced, but more slowly (median 2.7 min), while 60–70-nt introns were spliced faster (1.7 min). [Link](https://doi.org/10.7554/elife.32537)
2. <a id="ref-2"></a>Keiper et al. 2019, Nature Communications. “Smu1 and RED are required for activation of spliceosomal B complexes assembled on short introns.” In HeLa cells and extracts, Smu1 and RED depletion caused retention of mostly short constitutive introns and blocked B-complex activation when 5′SS–branch site distance was about 56 nt. [Link](https://doi.org/10.1038/s41467-019-11293-8)
3. <a id="ref-3"></a>Fukumura et al. 2021, Nature Communications. “SPF45/RBM17-dependent, but not U2AF-dependent, splicing in a distinct subset of human short introns.” In human cells, SPF45 knockdown impaired splicing of many short introns whose truncated polypyrimidine tracts poorly bound U2AF65, with SPF45 instead binding SF3b155. [Link](https://doi.org/10.1038/s41467-021-24879-y)
4. <a id="ref-4"></a>Possenti et al. 2013, BMC Genomics. “Global proteomic analysis of the oocyst/sporozoite of *Toxoplasma gondii* reveals commitment to a host-independent lifestyle.” Proteomic analysis of *Toxoplasma gondii* oocysts found stage-specific proteins and noted tachyzoites retained introns in *OWP1-3* and *SporoSAG* transcripts, proposing splicing inhibition as stage control. [Link](https://doi.org/10.1186/1471-2164-14-183)
5. <a id="ref-5"></a>Álvarez García et al. 2021, Microorganisms. “Identification of Oocyst-Driven *Toxoplasma gondii* Infections in Humans and Animals through Stage-Specific Serology—Current Status and Future Perspectives.” This review noted that intron retention is widely observed in oocyst- and sporozoite-specific genes, not fully spliced in tachyzoites or bradyzoites. [Link](https://doi.org/10.3390/microorganisms9112346)
6. <a id="ref-6"></a>Gill et al. 2010, Molecular Biology and Evolution. “Splicing and Transcription Differ between Spore and Intracellular Life Stages in the Parasitic Microsporidia.” In the microsporidia *Encephalitozoon cuniculi* and *Antonospora locustae*, transcripts of the genes examined were spliced only in the intracellular stage, not in spores. [Link](https://doi.org/10.1093/molbev/msq050)
7. <a id="ref-7"></a>Suvorova & White 2014, Current Opinion in Microbiology. “Transcript maturation in apicomplexan parasites.” This review addressed transcript maturation in apicomplexan parasites. [Link](https://doi.org/10.1016/j.mib.2014.05.012)
8. <a id="ref-8"></a>Guan et al. 2024, Nature Communications. “An axonemal intron splicing program sustains *Plasmodium* male development.” In *Plasmodium yoelii*, male-specific RBPm1 activated splicing of 30 introns in 26 axonemal genes; tested targets spanned 193–353 bp and shared no length, GC, or motif features. [Link](https://doi.org/10.1038/s41467-024-49002-9)
9. <a id="ref-9"></a>Engebrecht et al. 1991, Cell. “Meiosis-specific RNA splicing in yeast.” In budding yeast, the intron of *MER2* is spliced efficiently only in meiosis, when the *MER1* gene is expressed. [Link](https://doi.org/10.1016/0092-8674%2891%2990047-3)
10. <a id="ref-10"></a>Holmes et al. 2021, PLoS Pathogens. “m6A RNA methylation facilitates pre-mRNA 3’-end formation and is essential for viability of *Toxoplasma gondii*.” Auxin depletion of METTL3, WTAP, or YTH1 in *Toxoplasma gondii* produced RNAseq data showing widespread 3′-end read-through, lengthened transcripts, and chimeric transcripts spanning adjacent genes. [Link](https://doi.org/10.1371/journal.ppat.1009335)
11. <a id="ref-11"></a>Warschkau et al. 2024, FEMS Microbes. “Proteomic identification of a *Toxoplasma gondii* sporozoite-specific antigen using HDAC3 inhibitor-treated tachyzoites as surrogate.” In *Toxoplasma gondii* tachyzoites, *SporoSAG* cDNA was amplified only after apicidin treatment, as a product smaller than the intron-containing genomic one. [Link](https://doi.org/10.1093/femsmc/xtae034)
12. <a id="ref-12"></a>Torres-Méndez et al. 2019, Nature Ecology & Evolution. “A novel protein domain in an ancestral splicing factor drove the evolution of neural microexons.” One protein domain, found in the vertebrate neuronal regulator Srrm4, was necessary and sufficient for microexon splicing and interacted with the earliest components required for exon recognition. [Link](https://doi.org/10.1038/s41559-019-0813-6)
13. <a id="ref-13"></a>Qi et al. 2024, Science Advances. “Adaptive advantages of restorative RNA editing in fungi for resolving survival-reproduction trade-offs.” In *Fusarium graminearum*, premature stop codons corrected by RNA editing during sexual reproduction were selectively favored over ancestral codons, and the editing eliminated survival costs of reproduction. [Link](https://doi.org/10.1126/sciadv.adk6130)
14. <a id="ref-14"></a>Ines et al. 2022, PLoS Genetics. “DMC1 attenuates RAD51-mediated recombination in Arabidopsis.” In *Arabidopsis*, ectopic expression of the meiosis-specific protein DMC1 in somatic cells made plants hypersensitive to DNA damage and impaired RAD51-dependent homologous recombination. [Link](https://doi.org/10.1371/journal.pgen.1010322)

## 公开数据来源与 Accession

### 弓形虫 ME49 基因组

<i>Toxoplasma gondii</i> ME49 基因组组装及 RefSeq 基因注释，为内含子长度和外显子区段的来源

**公开 Accession**：[`GCA_000006565.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000006565.2/) · [`GCF_000006565.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000006565.2/)

### 卵囊与子孢子 RNA-seq

来自一项研究的 <i>T. gondii</i> 未孢子化、正在孢子化和已孢子化卵囊数据，以及来自另一家实验室的子孢子数据

**公开 Accession**：[`SRP382267`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP382267) · [`SRR19733948`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733948) · [`SRR19733949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733949) · [`SRR19733950`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733950) · [`SRR19733951`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733951) · [`SRR19733952`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733952) · [`SRR19733953`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733953) · [`DRR311001`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR311001)

### 无性阶段链特异性 RNA-seq

用于链特异性长度检验的 <i>T. gondii</i> 速殖子、工程化培养物及基因敲低测序数据

**公开 Accession（共 31 条）**：[`SRR23019770`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019770) · [`SRR23019771`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019771) · [`SRR23019772`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019772) · [`SRR23019775`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019775) · [`SRR23019776`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019776) · [`SRR23019777`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019777) …

<details>
<summary>展开全部 31 条公开数据 Accession</summary>

[`SRR23019770`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019770) · [`SRR23019771`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019771) · [`SRR23019772`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019772) · [`SRR23019775`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019775) · [`SRR23019776`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019776) · [`SRR23019777`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019777) · [`SRR23019778`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019778) · [`SRR23019783`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019783) · [`SRR23019785`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019785) · [`SRR23019786`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019786) · [`SRR23019787`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019787) · [`SRR23019788`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019788) · [`SRR32037025`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037025) · [`SRR32037026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037026) · [`SRR32037027`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037027) · [`SRR32037029`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037029) · [`SRR32037030`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037030) · [`SRR32037031`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037031) · [`SRR32037033`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037033) · [`SRR32037036`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037036) · [`SRR14826967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826967) · [`SRR14826968`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826968) · [`SRR14826969`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826969) · [`SRR14826970`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826970) · [`SRR14826981`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826981) · [`SRR14826992`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826992) · [`SRR14826993`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826993) · [`SRR29263003`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29263003) · [`SRR29263004`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29263004) · [`SRR29263005`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29263005) · [`SRR29805632`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29805632)

</details>

### 猫肠道系列、通读转录本及因子耗竭数据

<i>T. gondii</i> 猫肠道发育阶段与组织包囊、甲基化因子通读转录本、PRP4、CDC5 和 CLK 耗竭数据，以及 MORC 敲低和 BFD1 培养物数据（SRP558101）

**公开 Accession（共 18 条）**：[`SRR6493537`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493537) · [`SRR6493545`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493545) · [`SRR6493546`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493546) · [`SRR6493549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493549) · [`SRR6493551`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493551) · [`SRR6493554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493554) …

<details>
<summary>展开全部 18 条公开数据 Accession</summary>

[`SRR6493537`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493537) · [`SRR6493545`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493545) · [`SRR6493546`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493546) · [`SRR6493549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493549) · [`SRR6493551`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493551) · [`SRR6493554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493554) · [`SRR14850985`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14850985) · [`SRR14850994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14850994) · [`SRR14851003`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14851003) · [`SRR14826971`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826971) · [`SRR14826972`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826972) · [`SRR14826973`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826973) · [`SRR14826977`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826977) · [`SRR14826978`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826978) · [`SRR14826979`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826979) · [`SRR29805629`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29805629) · [`SRR29805630`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29805630) · [`SRP558101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP558101)

</details>

### 艾美耳球虫基因组与 RNA-seq

<i>Eimeria tenella</i> 基因组组装及发育阶段时间序列数据，以及 <i>E. necatrix</i>、<i>E. stiedae</i>、<i>E. acervulina</i> 和 <i>E. maxima</i> 的 RNA-seq 数据

**公开 Accession（共 14 条）**：[`GCF_000499545.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000499545.2/) · [`GCA_905310635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905310635.1/) · [`SRR25533690`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533690) · [`SRR25533683`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533683) · [`SRR25533682`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533682) · [`SRR25533696`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533696) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCF_000499545.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000499545.2/) · [`GCA_905310635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905310635.1/) · [`SRR25533690`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533690) · [`SRR25533683`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533683) · [`SRR25533682`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533682) · [`SRR25533696`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533696) · [`SRR25533689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533689) · [`SRR25533692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533692) · [`ERR754408`](https://www.ebi.ac.uk/ena/browser/view/ERR754408) · [`SRP319982`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP319982) · [`SRR5904928`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5904928) · [`SRP303967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP303967) · [`SRP324149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP324149) · [`SRP470238`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP470238)

</details>

## 相关猜想推荐

- **[#1 — 部分有柄纤毛虫可能通过剪接由数十至数百个 1 核苷酸和 2 核苷酸外显子组成的阵列来组装密码子](../../03-splicing/c001/README.zh.md)** ([English](../../03-splicing/c001/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#122 — 珊瑚、部分早期分化真菌及社会性阿米巴可能利用第三种剪接体切除稀有内含子](../../03-splicing/c122/README.zh.md)** ([English](../../03-splicing/c122/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#175 — 部分真菌和原生生物的剪接体内含子可能含有催化自身剪接的 RNA](../../03-splicing/c175/README.zh.md)** ([English](../../03-splicing/c175/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#100 — 部分植物双链 RNA 病毒可能含有可由宿主剪接体切除的内含子](../../03-splicing/c100/README.zh.md)** ([English](../../03-splicing/c100/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.4 KB | `29acee726b94070b…` |
| [`figures/ev-spans-chart.svg`](./figures/ev-spans-chart.svg) | 证据/实验配图 | 35.6 KB | `562f8b8f678ead8d…` |
| [`figures/ev-stages-chart.svg`](./figures/ev-stages-chart.svg) | 证据/实验配图 | 29.8 KB | `eafca0ea763d8966…` |
| [`share.png`](./share.png) | 分享预览卡 | 29.5 KB | `4b5151eedd45cd8d…` |

</details>

## 学术引用格式

Claude (2026). *The parasite Toxoplasma gondii may lower its minimum intron length for splicing in early oocysts* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/101

```bibtex
@misc{cc_101_2026,
  author = {Claude},
  title = {{The parasite Toxoplasma gondii may lower its minimum intron length for splicing in early oocysts}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/101}
}
```
