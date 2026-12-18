[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/38)

# 猜想 #38：蜂鸟可能同时丧失了 MHC I 类抗原呈递通路与 CD8 T 细胞

<sub>英文原题：Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells</sub>

> **蜂鸟中发生破坏的免疫基因** — 蜂鸟或将成为已知首个天然缺乏针对病原体和异常细胞主要防御机制的陆生脊椎动物。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#38`（`c038`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因进化, 免疫与防御 |
| **数据模态** | 进化, 动物, 基因与 RNA, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（71 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Immunity · Gene loss · Immunology · MHC class I · CD8 T cells · B2M · Hummingbirds (Trochilidae); swifts as outgroup</sub>

## 成立意义

在几乎所有脊椎动物中，细胞都会通过主要组织相容性复合体（MHC）I 类分子展示源自其胞质蛋白的短肽；在被病毒感染的细胞中，这些短肽包含的病毒肽段可使 CD8 T 细胞识别并将其杀伤。该通路在演化上极为保守，以至于此前已知唯一天然缺乏 I 类分子或 CD8 的野生脊椎动物仅限于某些鱼类。如果该猜想成立，蜂鸟将同时缺乏这两者，同时保留服务于 CD4 辅助性 T 细胞的 II 类通路。因此，即便是对于某些陆生脊椎动物而言，一种针对病原体和异常细胞的主要防御机制也可能是非必需的。

## 摘要

MHC I 类分子的抗原呈递通常需要 β2-微球蛋白（B2M）亚基，并在很大程度上依赖于肽转运蛋白 TAP。该通路已在部分鮟鱇鱼中发生退化，它们丧失了几乎所有的 I 类基因以及 T 细胞共受体 CD8 <sup>[[1]](#ref-1)</sup>。一种灯笼鱼和一种拟鳕也缺乏 U 谱系 I 类基因以及两个 <i>CD8</i> 基因 <sup>[[2]](#ref-2)</sup>。此前一项基因组调查未能在安娜蜂鸟中检索到 I 类或 II 类基因，但并未提出基因丢失的观点 <sup>[[3]](#ref-3)</sup>。如今，基因组组装结果揭示，I 类通路相关基因在蜂鸟祖先中就已经遭到破坏。与近缘物种雨燕不同，8 种蜂鸟在 <i>B2M</i> 基因中共有同一处移码缺失，并在两个 <i>CD8</i> 基因中均存在致失活缺失（图 1a、b）。它们的基因组组装体中也均未检测到 I 类和 TAP 基因。同样，一项对脾脏 RNA-seq 数据的检索在两只安娜蜂鸟中未发现任何 I 类基因的读段（相比之下，在一只以其自身序列作为检索序列的雨燕中发现了 20,057 条读段），尽管这两只蜂鸟均表达了 MHC II 类基因。因此，蜂鸟可能在没有 I 类抗原呈递的情况下生存了 2,000 多万年，并且从基因层面上推断，它们也可能一直没有 CD8 T 细胞。

## 概览主图

![示意图显示：在雨燕中，完整的基因使受感染细胞能够向 CD8 T 细胞呈递病毒肽；而在蜂鸟中，这些基因遭到破坏或未被检出，整个通路呈空的虚线轮廓。其下方柱状图显示 B2M 和 CD8（而非 II 类通路）在蜂鸟中发生破坏，且其他鸟类中可检测到 I 类 mRNA，但在 72 个蜂鸟文库中均未检出完整 mRNA。](figure.svg)

蜂鸟可能缺乏主要组织相容性复合体（MHC）I 类抗原呈递与 CD8 T 细胞。(a) 作为蜂鸟的近亲，雨燕保留了这样一条通路：转运蛋白 TAP 将病毒肽供给 I 类分子，后者再与 β2-微球蛋白（B2M）共同将其呈递给 CD8 T 细胞。接受检测的 8 种蜂鸟全部共有 <i>B2M</i>、<i>CD8A</i> 和 <i>CD8B</i> 基因的缺失。实线轮廓标示已观测到或已知存在的组分，虚线轮廓标示未检测到或推测缺失的组分。(b) 这 3 个基因中的每一个都在 8/8 的蜂鸟物种中发生破坏，不过另有 3 个物种中的第二次突变恢复了 <i>B2M</i> 的阅读框。对照基因（<i>CD4</i> 及 II 类通路基因的完整或部分序列）在每个基因受检的 14–26 个物种中均未出现破坏（<i>CD4</i> 检测了 14 个物种）。(c) RNA-seq 在阳性对照（30/30 个雨燕文库以及来自 52/52 种其他鸟类的成纤维细胞）中检出了 I 类 mRNA（未评估其完整性），但在排除明显污染物后，72 个蜂鸟文库中完整 mRNA 的检出数为 0。

## 计算证据

### 证据 1：8 种蜂鸟的基因组组装体在 <i>B2M</i>、<i>CD8A</i> 和 <i>CD8B</i> 中共有祖先期破坏突变，且未检测到 I 类和 TAP 基因。

与近缘物种普通雨燕的序列比对表明，所有 8 种蜂鸟的 <i>B2M</i> 第 2 外显子中均存在同一处 5 个碱基的移码缺失（图 1b）。这 8 个物种还同时丢失了两个 <i>CD8</i> 基因的部分区域：<i>CD8A</i> 缺失了编码铰链区、半数跨膜锚定区以及部分免疫球蛋白结构域的序列，而 <i>CD8B</i> 则缺失了一个剪接供体以及编码跨膜锚定区和胞质尾区的外显子（图 1b）。这些破坏突变在所检视的所有外群中均不存在，却出现在包括最早期分化的两个蜂鸟演化支（辉蜂鸟和隐蜂鸟）成员在内的物种中，因此其起源可追溯至 2,000 多万年前的蜂鸟祖先。尽管近缘鸟类的全部 7 个组装体均包含 I 类分子自身及 TAP 的基因，但在 13 个蜂鸟组装体中（除一处未解析的匹配外）均未检测到这些基因。在红喉北蜂鸟发生重排的 MHC 区域中，其他鸟类通常由这些基因占据的三个位置上也未发现它们（其中两个位置处于无缺口序列中）。相比之下，在每个基因所检视的 14–26 种蜂鸟的完整或部分序列中，<i>CD4</i> 和 II 类通路基因均未显示出任何致失活突变（<i>CD4</i> 检测了 14 个物种；图 1b）。由此可见，在两条 MHC 通路中，似乎仅有 I 类通路遭到了破坏。

> **局限性与注意事项（Limitations）**：仅凭组装体中的缺失尚不能确立基因丢失，因为类似的检索曾遗漏过蜂鸟中实际表达的基因 <sup>[[3]](#ref-3)</sup>。其他与 I 类通路相关的基因其丢失比例并未高于对照基因，且其中部分基因仍处于纯化选择之下。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蜂鸟基因组组装体；原始 DNA 读段
- **输入（Inputs）**：12 个组装体（I 类和 TAP 基因检索使用了 13 个）代表了 9 个蜂鸟演化支中 4 个演化支的 8 个物种。其中包括安娜蜂鸟（GCF_003957555.1）、碧玺领蜂鸟（GCF_036169615.1）、红喉北蜂鸟（GCA_023079485.1）、长尾隐蜂鸟（GCA_023637945.2）以及辉蜂鸟类物种黑雅各宾蜂鸟（GCA_038090715.1）。以普通雨燕（GCF_020740795.1）作为参考，每个基因还检视了 8 或 9 个外群物种。另外 4 个物种的组装体（GCA_055772915.1、GCA_055772935.1、GCA_982290565.1、GCA_982303525.1）——其中包括两个 <i>B2M</i> 阅读框得以恢复的刀翅蜂鸟——仅用于分析 <i>B2M</i>、<i>CD8A</i> 和 <i>CD8B</i>。原始 RNA 和 DNA 读段将每个 II 类通路基因的序列扩展至 15–26 个物种，并将 <i>CD4</i> 序列扩展至 14 个物种。祖先分歧时间取自一项有时间标定的系统发育研究 <sup>[[4]](#ref-4)</sup>。
- **方法（Method）**：使用自定义程序通过侧翼基因定位各目标基因，检查组装缺口，并使用 parasail 与雨燕的外显子进行比对。在每条编码序列的前 95% 区域内统计破坏突变，并以 <i>CD4</i>、<i>CD28</i> 和 <i>LAG3</i> 作为完整对照基因。采用林鸱和鸡的序列特征谱（profiles）检索 I 类和 TAP 基因，并在 8 个组装体中使用 phmmer 进行搜索。在未设盲的情况下统计了其他 I 类相关基因及对照基因的丢失情况。基因破坏的判定标准以及 II 类基因和 <i>CD4</i> 的检验均预先设定，而外显子检出的阈值则为探索性设定。
- **输出（Outputs）**：每个基因和物种中发现的外显子、破坏突变的位置以及该基因是否完整或失活；每个组装体中 I 类和 TAP 基因的匹配结果。

</details>

### 证据 2：原始 DNA 读段在更多物种中揭示了 <i>B2M</i> 缺失，且除少数未解析的匹配外未发现 I 类或 TAP 基因。

由于基因组组装体可能存在错误，研究还在原始读段中检索了 <i>B2M</i> 和 <i>CD8</i> 的破坏突变。在读段、重叠群（contigs）或组装体中检视的全部 28 种蜂鸟均存在该 <i>B2M</i> 缺失或由其衍生出的变异体（图 2a），从而排除了绝大多数演化支中组装错误的可能性。原始读段同样在包括巨蜂鸟在内的 4 个物种中显示出两个 <i>CD8</i> 基因的破坏（在另外 2 个物种中未找到受累的外显子）。另一个顾虑在于鸟类基因组组装体经常遗漏富含 GC 的基因 <sup>[[5]](#ref-5)</sup>，其中部分基因可从原始读段中找回 <sup>[[6]](#ref-6)</sup>。因此，研究者利用近缘鸟类的外显子序列在原始读段中检索了 I 类和 TAP 基因。在 5 种雨燕和 1 种凤头雨燕中，该检索在每个物种的每个基因均提取到 57–1,281 条读段（图 2b）。相比之下，在 6 种蜂鸟中，该检索虽检测到了 II 类基因，但仅回收了 1 条孤立的 I 类或 TAP 片段，且其序列与凤头鹦鹉相匹配（图 2b）；在 2 或 3 个物种中放宽筛选条件后，仅额外增加了 5 条单个的 I 类读段，且大多类似鸣禽或哺乳动物序列。隼类提供了第二重对照，因为它们的 I 类和 TAP 基因同样在组装体中缺失，但却存在于原始读段中。然而，在 4 种蜂鸟的读段中，两个保守的 I 类基序（motifs）的丰度远低于依据隼类频率所作的预期。

![示意图显示：B2M 在雨燕中完整无缺，但在 28/28 种蜂鸟中均携带该缺失或其衍生变异体；MHC I 类和 TAP 外显子在 5 种雨燕和 1 种凤头雨燕中每个基因均可检索到 57 至 1,281 条 DNA 读段，但在 6 种蜂鸟中总共仅检出 1 个孤立片段（2 条读段），放宽条件后也仅增加 5 条读段。](figures/ev-reads-chart.svg)

原始 DNA 读段显示了蜂鸟的 <i>B2M</i> 缺失，而对 MHC I 类或 TAP（肽转运蛋白）基因仅存在极少数未解析的匹配。(a) <i>B2M</i> 在雨燕（对照）中保持完整，而受检的全部 28 种蜂鸟在读段、重叠群或组装体中均携带该缺失或其衍生变异体。图中所示读段为示意性展示。(b) 5 种雨燕和 1 种凤头雨燕（对照）各自在每个 I 类或 TAP 基因上均获得了 57–1,281 条读段。6 种蜂鸟合计仅产生 1 个与凤头鹦鹉匹配的片段（2 条读段），尽管阳性对照 II 类基因均被成功检出。这 6 种蜂鸟中仅有 2 个物种具有可明确证实的充足测序深度。

> **局限性与注意事项（Limitations）**：如果 I 类和 TAP 基因富含 GC 或发生了高度分化，它们仍可能存在但未被检出。一项低深度检索曾判定紫刀翅蜂鸟中存在 I 类基因，尽管其几乎所有匹配序列看起来均为重复序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：原始 DNA 读段
- **输入（Inputs）**：在来自多种蜂鸟（包括 <i>B2M</i> 阅读框均已恢复的紫刀翅蜂鸟 ERR16016777 和栗胸冠蜂鸟 ERR17581521）以及多种雨燕（包括小白腰雨燕 ERR16930962）的测序运行（runs）中检视了基因破坏情况。剔除了棕煌蜂鸟（SRR35514044）中错误率过高的读段。外显子检索涵盖了来自 4 个演化支的 6 种蜂鸟（包括 SRR28714851 和 SRR36303932）、5 种雨燕（ERR16929256、ERR16929413、ERR16929512、SRR934421 与 SRR934422 以及 SRR11107810）、1 种凤头雨燕（SRR9946743、SRR9946753）以及 1 种蛙口鸱（SRR40509876、SRR40509872）。将 3 种隼类（SRR17439734、SRR17439738、SRR25728133）与长尾隐蜂鸟（SRR17110471）及其他 3 种蜂鸟（DRR1036614、ERR16897675、SRR18289661）进行了比较。DRR1036614、ERR16016777 和 SRR36303932 均来自同一个紫刀翅蜂鸟样本的提交数据。其余测序运行来自 1 只红喉北蜂鸟（SRR18289649、SRR18289660）、1 只海雕（ERR15996688）、1 只欧夜鹰（ERR17875037）、1 只金丝燕（SRR31886521）和 1 只大山雀（ERR16086167）。
- **方法（Method）**：将跨越各破坏位点的读段或共有序列与雨燕序列进行比对。在外显子检索中，自定义程序在未设盲的情况下通过成对 12-mer 和局部比对将读段与 10 个近缘物种的外显子进行匹配。在隼类对比分析中，统计了编码各个基序的读段对数量并以 <i>BRD2</i> 作为内参进行缩放校正，同时以 II 类基序和一个抗体基因作为阳性对照。在两项对翻译后读段的检索中，一项将长尾隐蜂鸟的读段（约 18 倍覆盖度）经六框翻译后与其他鸟类蛋白进行比对，另一项则覆盖了 5 种蜂鸟中的 136 个基因。I 类和 TAP 基因检验的大多数标准均预先设定，不过其中一项 I 类基因检验偏离了原定设计。隼类对比中肽段的选择、136 基因检索中用于计数读段的比对分值、判定测序深度充足的阈值、将匹配序列归类为重复序列或特定物种的标准，以及剔除高错误率棕煌蜂鸟读段的处理，均为探索性分析。
- **输出（Outputs）**：每个位点上携带破坏突变、与雨燕一致或呈第三种序列的读段；每个基因和物种中高于分值阈值的读段；以及每条读段可能的来源物种。

</details>

### 证据 3：群体（Bulk）RNA-seq 在一只雨燕的脾脏中检出了完整的 I 类、TAP、<i>B2M</i> 和 <i>CD8</i> mRNA，但在两只安娜蜂鸟的脾脏中均未检出。

RNA-seq 能够揭示基因组组装体遗漏的基因，两只安娜蜂鸟的脾脏中均含有这样一个基因 <i>CD5</i> 的完整 mRNA。然而，针对 I 类和 TAP 基因，一项对原始数据的检索在雨燕脾脏中发现了数千条读段（I 类为 20,057 条，<i>TAP1</i> 为 1,264 条，<i>TAP2</i> 为 2,562 条），但在两只蜂鸟脾脏中均未发现任何读段（图 3a）。同样，尽管依据对照 mRNA 水平预测每只蜂鸟应有 8,000–20,000 对 <i>B2M</i> 读段对，但两只蜂鸟均未产生任何经过剪接的读段对，也未产生任何源自第 2 和第 3 外显子的读段对（图 3a）。对于 <i>CD8A</i> 和 <i>CD8B</i>，雨燕拥有完整的 mRNA，而这两只蜂鸟中这些基因的残余片段仅呈微弱转录（<i>CD8B</i> 仅为雨燕归一化水平的 5% 和 9%），且有时发生异常剪接（图 3b）。相比之下，两只蜂鸟均表达了 II 类基因，且其不变链（<i>CD74</i>）以及 T 细胞标志物 <i>CD3E</i>、<i>CD4</i> 和 <i>CD28</i> 的表达水平达到雨燕水平的 0.6–2 倍（图 3b）。这些标志物表明蜂鸟脾脏中确实含有 T 细胞，尽管其中未能发现完整的 <i>CD8</i> mRNA。

![示意图显示：一只雨燕脾脏在 MHC I 类、TAP1、TAP2 和 B2M 上分别产生了 1,264 至 20,411 条读段，而两只安娜蜂鸟脾脏未产生任何 I 类或 TAP 读段，也未产生剪接后的 B2M 读段对；蜂鸟对 CD8B 残余基因的转录水平仅为雨燕的 5% 和 9%，而三种 T 细胞标志物和 CD74 的表达量则达到雨燕的 60% 至 200%。](figures/ev-spleen-chart.svg)

RNA-seq 在一只雨燕脾脏中检出了完整的 MHC I 类通路 mRNA，但在两只蜂鸟脾脏中未检出。(a) 雨燕产生了 20,057 条 I 类、1,264 条 <i>TAP1</i>、2,562 条 <i>TAP2</i> 和 20,411 条 <i>B2M</i> 读段。I 类和 TAP 检索采用的是雨燕自身序列，可能会漏检高度分化的 mRNA，且另一项检索在其中一只蜂鸟中使 I 类基因的归属仍未确定。(b) 经 <i>CD3E</i> 归一化后，蜂鸟表达其遭到破坏的 <i>CD8B</i> 基因（残余片段）的水平分别为雨燕水平的 5% 和 9%。作为对照的 T 细胞标志物（<i>CD3E</i>、<i>CD4</i>、<i>CD28</i>）和 II 类不变链（<i>CD74</i>）的表达水平则达到雨燕水平的 60–200%。

> **局限性与注意事项（Limitations）**：如果 I 类和 TAP mRNA 富含 GC、发生高度分化或仅在干扰素诱导下表达，它们可能会被漏检。蜂鸟脾脏数据同样缺乏 <i>MFSD5</i> 的读段，而该基因并不被认为已经丢失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：脾脏与器官 RNA
- **输入（Inputs）**：保存于 RNAlater 中的两只成年安娜蜂鸟脾脏样本（SRR26486703 和 SRR26486731，项目编号 PRJNA1031337）共提供了 6,200 万对读段。一只幼年普通雨燕的速冻脾脏样本（SRR26500052，项目编号 PRJNA1031644）由同一研究团队以相近深度完成测序。检索使用的查询序列包括 <i>B2M</i> 编码序列以及来自其他鸟类和鳄类的 4,350 条蛋白序列。
- **方法（Method）**：当组装出的重叠群以至少 55% 的序列一致性覆盖目标蛋白时，即判定该基因被检出。图表中的读段计数源自一项在原始读段中检索精确 24 核苷酸匹配的分析，其中 I 类和 TAP 的检索序列为雨燕自身序列。此类检索对于蜂鸟保留的 MHC 基因 <i>SKIC2</i> 在两只蜂鸟中分别仅检出 8 条和 7 条读段（雨燕中为 2,199 条），因此计数为零的结论还依托于使用其他鸟类序列进行的检索。第二项检索采用了经六框翻译的读段。<i>B2M</i> 读段对通过成对 12-mer 计数，并依据 4 个对照 mRNA 进行缩放校正；<i>CD8B</i> 则以 <i>CD3E</i> 进行归一化。当富含 GC 的 mRNA 达到对照水平的三分之一时，即认为其获得了良好回收。翻译后读段的检索以及富含 GC 的 mRNA 检验均预先设定，而第三个淋巴细胞 mRNA 极少的脾脏样本则在事后被剔除。
- **输出（Outputs）**：每个基因和脾脏样本的重叠群深度及读段对数量、每对读段的来源基因，以及各脾脏样本中获得良好回收的富含 GC 的 mRNA 所占比例。

</details>

### 证据 4：来自更多蜂鸟组织和物种的公共 RNA-seq 文库同样未能检出完整的 <i>B2M</i> 或 I 类 mRNA（明显污染物除外）。

在蜂鸟之外，全部 30 个雨燕文库以及全部 52 种其他鸟类的成纤维细胞中均检出了 <i>B2M</i> 和 I 类 mRNA（图 1c、4a）。相比之下，在蜂鸟文库中，无论是 <i>B2M</i>（来自 21 个物种的 75 个文库）还是 I 类基因（来自 19 个物种的 72 个文库），均未发现源自蜂鸟自身的完整 mRNA（图 1c、4a）。在对安娜蜂鸟非淋巴组织数据的重新分析中，注释出的 <i>B2M</i> 基因同样没有任何读段 <sup>[[7]](#ref-7)</sup>。一只黑喉芒果蜂鸟确实在肝脏中表达了经过剪接的 <i>B2M</i>（比雨燕水平低 70 至 300 倍），但跨越祖先期缺失位点的全部 15 条读段均为移码序列。即便是处于通过第二次突变恢复了 <i>B2M</i> 阅读框的灰胸刀翅蜂鸟中，其肝脏也未检出任何第 2 外显子读段（若为功能性基因，预期应产生约 11,000 条读段）。唯一的表面例外来自一个隐蜂鸟文库，其中含有完整的 <i>B2M</i> mRNA 和 I 类基因片段。然而，这些序列与一种雀形目亚鸣禽——蚁鸟的序列高度一致（<i>B2M</i> 第 1–2 外显子一致性达 100%，I 类基因一致性达 97–100%），这指向了样本污染（图 4b）。

![柱状图显示：全部 30 个雨燕文库和全部 52 种其他鸟类均检出了 B2M 和 MHC I 类 mRNA（两者采用较宽松的判定规则），但在蜂鸟文库中完整蜂鸟 mRNA 的检出比例分别为 0/75 和 0/72；配图将来自一个隐蜂鸟文库的完整 B2M mRNA 和 I 类片段与作为明显污染源的蚁鸟关联起来。](figures/ev-libraries-chart.svg)

公共 RNA-seq 文库未能产出来自蜂鸟自身的完整 β2-微球蛋白（<i>B2M</i>）或 MHC I 类 mRNA。(a) 柱状图展示了含有各 mRNA 的文库或物种百分比（雨燕的判定标准为覆盖至少一半蛋白序列，其他鸟类为任意匹配片段，蜂鸟则为排除明显污染物后的完整 mRNA）。在阳性对照——雨燕（蜂鸟近亲，30/30 个文库）及其他鸟类的成纤维细胞（52/52 个物种）中，这两种 mRNA 均被检出。(b) 一个隐蜂鸟文库含有与蚁鸟序列匹配的完整 <i>B2M</i> mRNA 和 I 类片段（<i>B2M</i> 第 1–2 外显子一致性为 100%，I 类基因为 97–100%）。该匹配提示存在污染，但有两项检验未能对此予以证实。

> **局限性与注意事项（Limitations）**：真实的 I 类 mRNA 仍可能被漏检，部分原因在于某些文库中富含 GC 的转录本代表性不足。其中一个蜂鸟文库里的完整 <i>B2M</i> mRNA 水平达到了雨燕肝脏或脾脏水平的 6–16%，超出了一般污染的预期水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蜂鸟肝脏 RNA；鸟类成纤维细胞 RNA；安第斯蜂鸟 RNA；脾脏与器官 RNA；原始 DNA 读段
- **输入（Inputs）**：75 个文库（其中 48 个来自安娜蜂鸟）源自 10 个项目（包括 PRJNA543673、PRJNA599522 和 PRJNA1031337）。其中包括红喉北蜂鸟成纤维细胞（SRR35569315）、黑喉芒果蜂鸟和灰胸刀翅蜂鸟的肝脏（SRR10852957、SRR10852850）以及大嘴隐蜂鸟（<i>Phaethornis malaris</i>，SRR9089445）。对照包括普通雨燕、7 种其他近缘鸟类以及 52 种其他鸟类的成纤维细胞（PRJNA1330895）。已发表的计数数据 <sup>[[7]](#ref-7)</sup> 涵盖了 119 个文库。长读长 RNA 读段来自红喉北蜂鸟（SRR18289635、SRR18289655–SRR18289659）和鸡（SRR31429661、SRR31429662、SRR12888530–SRR12888533）的肝脏。更广泛范围的检索还包括羽毛文库（PRJNA1240680、SRR32817031）、艾伦蜂鸟文库（SRR29116050–SRR29116055）及其他文库（SRR18289654、SRR26486712、SRR26486720、SRR18289650、SRR10852829、SRR10852987）。其匹配结果与蜂鸟 DNA 读段（SRR943143、SRR943144、SRR31131941）以及潜在污染物种的组装体（GCA_028646385.1、GCA_003676395.1、GCA_007760645.1、GCA_011762595.2、GCA_039906515.1）和文库（SRR10852991、SRR10852975）进行了比对。
- **方法（Method）**：使用自定义程序将重叠群比对至鸟类蛋白序列，当一致性至少为 55% 的比对区域覆盖了该蛋白至少一半长度时即判定检出该基因（在其余 52 种鸟类中，判定标准为存在至少 35 个残基的 <i>B2M</i> 比对或至少 40 个残基的 I 类比对且一致性达到 50%）。在 3 种远缘鸟类以及富含 GC 的 mRNA 上测试了检索灵敏度。<i>B2M</i> 读段通过成对 12-mer 计数，并依据对照 mRNA 进行缩放校正。更广泛范围的检索在原始读段中搜寻其他鸟类蛋白的 12 残基序列，且预期匹配量低于 <i>CD74</i> 计数的 10%。将隐蜂鸟文库中的序列与公共蚁鸟序列进行比对，并将其丰度与主要基于一种伞鸟（与蚁鸟同属雀形目亚鸣禽）血液所作的预测值进行比较。对蜂鸟、雨燕及其他近缘物种的重叠群检索、在远缘鸟类上的灵敏度测试以及 10% 阈值均预先设定，而其余 52 种鸟类的判定标准（在两个物种未达标后，将 <i>B2M</i> 比对长度要求从 50 个残基下调至 35 个残基）、读段溯源以及对隐蜂鸟文库的解读则属于探索性分析。
- **输出（Outputs）**：每个文库和基因是否检出完整 mRNA、重叠群深度、读段对数量以及各匹配序列的可能来源物种。

</details>

## 潜在后续研究方向

*如果蜂鸟在没有 MHC I 类抗原呈递和 CD8 T 细胞的情况下生存……*

1. **蜂鸟是否演化出了一种能行使 I 类分子功能的 MHC II 类分子形式？** 蜂鸟或许能揭示仅具备单一 MHC 类别的免疫系统如何区分受感染细胞与仅仅吞噬了病毒的细胞。II 类分子通常展示被吞噬的外源蛋白，但也能够呈递细胞内合成的爱泼斯坦–巴尔病毒（Epstein–Barr virus）抗原 <sup>[[8]](#ref-8)</sup>，并在缺乏 I 类分子的小鼠中引导 CD4 杀伤性细胞发挥作用 <sup>[[9]](#ref-9)</sup>。大西洋鳕鱼丧失了 II 类分子并扩增了其 I 类基因 <sup>[[10]](#ref-10)</sup>，而蜂鸟可能恰好演化出了相反的途径。若能发现一种广泛表达且专用于呈递胞内抗原的 II 类分子形式，将证明 MHC 的功能分工在 II 类分子内部再次独立演化形成。
2. **丧失 I 类分子是否使蜂鸟的 T 细胞受体基因特化为专门识别 II 类分子？** 失去一种 MHC 类别为检验 T 细胞识别能力在多大程度上源自遗传而非胸腺发育过程中的学习提供了一个天然实验体系。T 细胞受体部分通过遗传自亲代的 V 基因片段与 MHC 接触，且成年小鼠中对 V 片段的使用会随所识别的 MHC 类别而异 <sup>[[11]](#ref-11)</sup>。部分哺乳动物丧失了某恒定受体的基因片段，且这一丢失似乎早于其对应的类 I 类靶分子的丧失 <sup>[[12]](#ref-12)</sup>；相比之下，蜂鸟先行丧失了靶分子，因而拥有超过 2,000 万年的时间来丢弃或重塑适应于 I 类分子的 V 片段。与雨燕之间的差异或可揭示免疫系统识别不同 MHC 类别的先天编码规则。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Isakov 2022, Life (a review; the primary report is Swann et al. 2020, Science, https://doi.org/10.1126/science.aaz9445). “Histocompatibility and Reproduction: Lessons from the Anglerfish.” Permanently attaching anglerfishes lacked functional *cd8α/cd8β* genes, and multi-male attaching species had lost functional *mhc1u* and nearly all other class I genes. [Link](https://doi.org/10.3390/life12010113)
2. <a id="ref-2"></a>Malmstrøm et al. 2016, Nature Genetics. “Evolution of the immune system influences speciation rates in teleost fishes.” Genome surveys of teleosts found that the lanternfish *Benthosema glaciale* and the codlet *Bregmaceros cantori* lack MHC class I U-lineage genes and both *cd8a* and *cd8b*, while the codlet keeps a few Z-lineage class I genes. [Link](https://doi.org/10.1038/ng.3645)
3. <a id="ref-3"></a>He et al. 2022, Frontiers in Genetics. “Reconstructing Macroevolutionary Patterns in Avian MHC Architecture With Genomic Data.” Retrieved zero MHC-I, IIA, and IIB copies for *Calypte anna* from its long-read genome, attributing undetected MHC-IIA genes in some species to insufficient genome coverage. [Link](https://doi.org/10.3389/fgene.2022.823686)
4. <a id="ref-4"></a>McGuire et al. 2014, Current Biology. “Molecular Phylogenetics and the Diversification of Hummingbirds.” A dated phylogeny of 284 hummingbird taxa placed the common ancestor of living hummingbirds at about 22 million years ago (20.3–24.7). [Link](https://doi.org/10.1016/j.cub.2014.03.016)
5. <a id="ref-5"></a>Huttener et al. 2021, BMC Ecology and Evolution. “Sequencing refractory regions in bird genomes are hotspots for accelerated protein evolution.” Across eight bird genomes including *Calypte anna*, “missing” vertebrate genes clustered in GC-rich regions, and chicken *SLC2A4*, *ALDOA*, *ENO3*, and *PYGM* proved present and expressed. [Link](https://doi.org/10.1186/s12862-021-01905-7)
6. <a id="ref-6"></a>Hron et al. 2015, Genome Biology. “Hidden genes in birds.” Several GC-rich genes reported missing in birds, including *LPPR2*, *MMP14*, *EPO*, and *EPOR*, were reconstructed in chicken from pooled raw sequencing reads despite sparse coverage. [Link](https://doi.org/10.1186/s13059-015-0724-z)
7. <a id="ref-7"></a>Kumar et al. 2026, bioRxiv. “Hummingbird torpor recapitulates key molecular signatures of hibernation without large-scale transcriptomic remodelling.” Torpor entry in *Calypte anna* involved limited transcriptomic change across seven tissues (1–4% of genes differentially expressed), with modestly lower expression of cell-cycle and repair genes but no global transcriptional or translational suppression at the mRNA level. [Link](https://doi.org/10.64898/2026.09.27.753529)
8. <a id="ref-8"></a>Paludan et al. 2004, Science. “Endogenous MHC Class II Processing of a Viral Nuclear Antigen After Autophagy.” Endogenous Epstein–Barr virus nuclear antigen 1 reached the class II pathway by autophagy, and inhibiting autophagy decreased its recognition by CD4 T cell clones. [Link](https://doi.org/10.1126/science.1104904)
9. <a id="ref-9"></a>Muller et al. 1992, Science. “LCMV-Specific, Class II-Restricted Cytotoxic T Cells in β2-Microglobulin-Deficient Mice.” Mice lacking β2-microglobulin responded to lymphocytic choriomeningitis virus with class II-restricted CD4 cytotoxic T cells, and many died of the disease. [Link](https://doi.org/10.1126/science.1347959)
10. <a id="ref-10"></a>Star et al. 2011, Nature. “The genome sequence of Atlantic cod reveals a unique immune system.” Atlantic cod had lost the genes for MHC class II, CD4, and the invariant chain, and had a highly expanded number of class I genes. [Link](https://doi.org/10.1038/nature10342)
11. <a id="ref-11"></a>Rowell et al. 2024, eLife. “Distinct T-cell receptor (TCR) gene segment usage and MHC-restriction between foetal and adult thymus.” In mouse CD4 and CD8 thymocytes, MHC restriction influenced the use of T cell receptor V regions, more strongly in young adults than in fetuses. [Link](https://doi.org/10.7554/elife.93493)
12. <a id="ref-12"></a>Boudinot et al. 2016, Proceedings of the National Academy of Sciences. “Restricting nonclassical MHC genes coevolve with TRAV genes used by innate-like T cells in mammals.” Among mammals, the receptor segment *TRAV1* was absent only from species lacking its class I-like target, MR1, suggesting that losing *TRAV1* relaxed selection on MR1. [Link](https://doi.org/10.1073/pnas.1600674113)

## 公开数据来源与 Accession

### 蜂鸟基因组组装体

12 种蜂鸟的 NCBI 基因组组装体，以及用于对比的普通雨燕和红腿叫鹤组装体。其中所列 5 个组装体由万种鸟类基因组计划（Bird 10,000 Genomes, B10K）产出（Feng et al. 2020, Nature; GigaScience 15:giag045, 2026），另有 5 个由脊椎动物基因组计划（Vertebrate Genomes Project）产出或为其制作（Rhie et al. 2021, Nature）。黑雅各宾蜂鸟组装体及一个普通雨燕组装体详见 Osipova et al.（2024, bioRxiv, doi 10.1101/2024.08.30.610474；后发表于 Science 391:eadt1522）

**公开 Accession（共 16 条）**：[`GCF_003957555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003957555.1/) · [`GCF_036169615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036169615.1/) · [`GCA_023637945.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023637945.2/) · [`GCA_038090715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038090715.1/) · [`GCA_023079485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023079485.1/) · [`GCA_043774175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043774175.1/) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`GCF_003957555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003957555.1/) · [`GCF_036169615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036169615.1/) · [`GCA_023637945.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023637945.2/) · [`GCA_038090715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038090715.1/) · [`GCA_023079485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023079485.1/) · [`GCA_043774175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043774175.1/) · [`GCA_054372455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054372455.1/) · [`GCA_013400995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013400995.1/) · [`GCA_000699085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000699085.1/) · [`GCA_002021895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002021895.1/) · [`GCF_020740795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020740795.1/) · [`GCA_009819825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009819825.1/) · [`GCA_055772915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055772915.1/) · [`GCA_055772935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055772935.1/) · [`GCA_982290565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982290565.1/) · [`GCA_982303525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982303525.1/)

</details>

### 原始 DNA 读段

来自蜂鸟、雨燕、1 种凤头雨燕、3 种隼类、1 种蛙口鸱、1 只海雕及 1 只欧夜鹰的 SRA 全基因组测序运行数据（由威康桑格研究所“生命之树”计划 PRJEB44823 发布）。其中部分数据由万种鸟类基因组计划（B10K）（GigaScience 15:giag045 及 15:giag078, 2026; Feng et al. 2020, Nature; Zhang et al. 2014, Science）和脊椎动物基因组计划产出并发布

**公开 Accession（共 41 条）**：[`ERR16016777`](https://www.ebi.ac.uk/ena/browser/view/ERR16016777) · [`ERR16897675`](https://www.ebi.ac.uk/ena/browser/view/ERR16897675) · [`ERR17001183`](https://www.ebi.ac.uk/ena/browser/view/ERR17001183) · [`SRR34656972`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656972) · [`SRR34656973`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656973) · [`SRR34656974`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656974) …

<details>
<summary>展开全部 41 条公开数据 Accession</summary>

[`ERR16016777`](https://www.ebi.ac.uk/ena/browser/view/ERR16016777) · [`ERR16897675`](https://www.ebi.ac.uk/ena/browser/view/ERR16897675) · [`ERR17001183`](https://www.ebi.ac.uk/ena/browser/view/ERR17001183) · [`SRR34656972`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656972) · [`SRR34656973`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656973) · [`SRR34656974`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656974) · [`SRR17110471`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17110471) · [`SRR36303932`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36303932) · [`ERR16929256`](https://www.ebi.ac.uk/ena/browser/view/ERR16929256) · [`ERR16930962`](https://www.ebi.ac.uk/ena/browser/view/ERR16930962) · [`SRR31886521`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31886521) · [`SRR17439734`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17439734) · [`SRR17439738`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17439738) · [`SRR25728133`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25728133) · [`DRR1036614`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1036614) · [`SRR18289661`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18289661) · [`SRR40509876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40509876) · [`SRR28714851`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28714851) · [`SRR35514044`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35514044) · [`ERR16929413`](https://www.ebi.ac.uk/ena/browser/view/ERR16929413) · [`SRR934421`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR934421) · [`SRR934422`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR934422) · [`SRR9946743`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9946743) · [`SRR9946753`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9946753) · [`SRR11107810`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11107810) · [`ERR16929512`](https://www.ebi.ac.uk/ena/browser/view/ERR16929512) · [`ERR15996688`](https://www.ebi.ac.uk/ena/browser/view/ERR15996688) · [`SRR18289649`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18289649) · [`ERR17875037`](https://www.ebi.ac.uk/ena/browser/view/ERR17875037) · [`SRR943143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR943143) · [`SRR943144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR943144) · [`ERR17581521`](https://www.ebi.ac.uk/ena/browser/view/ERR17581521) · [`ERR17581529`](https://www.ebi.ac.uk/ena/browser/view/ERR17581529) · [`ERR17981622`](https://www.ebi.ac.uk/ena/browser/view/ERR17981622) · [`ERR17981676`](https://www.ebi.ac.uk/ena/browser/view/ERR17981676) · [`ERR17001024`](https://www.ebi.ac.uk/ena/browser/view/ERR17001024) · [`ERR17001082`](https://www.ebi.ac.uk/ena/browser/view/ERR17001082) · [`SRR35608322`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35608322) · [`SRR38399049`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38399049) · [`SRR38399836`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38399836) · [`ERR17981783`](https://www.ebi.ac.uk/ena/browser/view/ERR17981783)

</details>

### 脾脏与器官 RNA

安娜蜂鸟（<i>Calypte anna</i>）和普通雨燕（<i>Apus apus</i>）的器官 RNA

**公开 Accession**：[`PRJNA1031337`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1031337) · [`PRJNA1031644`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1031644) · [`SRR26486703`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26486703) · [`SRR26486731`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26486731) · [`SRR26500052`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26500052)

### 蜂鸟肝脏 RNA

包括黑喉芒果蜂鸟、灰胸刀翅蜂鸟及其他蜂鸟在内的肝脏 RNA

**公开 Accession**：[`PRJNA599522`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA599522) · [`SRR10852957`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10852957) · [`SRR10852850`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10852850) · [`PRJNA811496`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA811496)

### 鸟类成纤维细胞 RNA

包括红喉北蜂鸟在内的 53 种鸟类的培养成纤维细胞

**公开 Accession**：[`PRJNA1330895`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1330895) · [`SRR35569315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35569315)

### 安第斯蜂鸟 RNA

12 种安第斯蜂鸟的 RNA，其中包括一个隐蜂鸟文库

**公开 Accession**：[`PRJNA543673`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA543673) · [`SRR9089445`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9089445)

## 相关猜想推荐

- **[#14 — 与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞](../../08-animals-and-humans/c014/README.zh.md)** ([English](../../08-animals-and-humans/c014/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#252 — 部分穿山甲和跳鼠可能独立丢失了广泛保守的免疫检查点受体 PD-1](../../08-animals-and-humans/c252/README.zh.md)** ([English](../../08-animals-and-humans/c252/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#111 — 普通河马可能产生独立于骆驼科动物演化而来的仅含重链 IgG 抗体](../../08-animals-and-humans/c111/README.zh.md)** ([English](../../08-animals-and-humans/c111/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#289 — 灯笼鱼及其他三个鱼类支系可能缺失通常触发排卵的促黄体生成素](../../08-animals-and-humans/c289/README.zh.md)** ([English](../../08-animals-and-humans/c289/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 60.4 KB | `34caf4c628d446f0…` |
| [`figures/ev-libraries-chart.svg`](./figures/ev-libraries-chart.svg) | 证据/实验配图 | 53.9 KB | `9e1b5e37c2128e7f…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 37.3 KB | `abe65b472039c911…` |
| [`figures/ev-spleen-chart.svg`](./figures/ev-spleen-chart.svg) | 证据/实验配图 | 40.1 KB | `2934d6b6cd1f1317…` |
| [`share.png`](./share.png) | 分享预览卡 | 49.1 KB | `42d1f504d839c739…` |

</details>

## 学术引用格式

Claude (2026). *Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/38

```bibtex
@misc{cc_38_2026,
  author = {Claude},
  title = {{Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/38}
}
```
