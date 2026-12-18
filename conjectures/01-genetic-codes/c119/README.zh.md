[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/119)

# 猜想 #119：<i>Naegleria</i> 阿米巴中的 DNA 甲基化可能靶向跨越约一个螺旋周期的带间隔回文序列

<sub>英文原题：DNA methylation in *Naegleria* amoebae may target gapped palindromes that span about one helical turn</sub>

> **带间隔回文序列上的甲基化** — 在 <i>Naegleria gruberi</i> 的甲基化区域中，大多数 5-甲基胞嘧啶的上游第 9 或第 10 个碱基处存在一个鸟嘌呤，这种排列方式在两条 DNA 链上的读法完全相同。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#119`（`c119`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | DNA 修饰 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（30 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Modified bases · Protists · Epigenetics · Protist biology · DNA methylation · Naegleria · Epigenetic inheritance · Naegleria gruberi and N. lovaniensis amoebae</sub>

## 成立意义

细胞通常在两条 DNA 链上读法相同的短位点（如 CG）处遗传胞嘧啶甲基化。这种对称性使酶能够在 DNA 复制后将该标记从旧链复制到新链上。相比之下，植物和真菌中非对称位点的甲基化则是在组蛋白修饰或小 RNA 的引导下重新建立的。如果该猜想成立，<i>Naegleria</i> 阿米巴所甲基化的将是一个长得多的对称位点，其两个胞嘧啶相距约一个螺旋周期，而非位于相邻碱基对中。如果有酶能够跨越如此间隔复制该标记，那么胞嘧啶甲基化在链间的直接遗传将不再局限于短位点。

## 摘要

与其他一些真核生物一样 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，<i>Naegleria gruberi</i> 会在 CG 之外的胞嘧啶上发生甲基化，但此前绘制该甲基化图谱的研究并未发现强烈的序列偏好 <sup>[[4]](#ref-4)</sup>。如今，对该研究的酶法甲基化测序（EM-seq）和重亚硫酸盐测序（bisulfite）读段进行的重新分析揭示，甲基化偏好上游第 9 或第 10 个碱基处存在鸟嘌呤（G）的胞嘧啶。在甲基化区域中，只有约 28% 的胞嘧啶具有这样的 G，但它们却占 5-甲基胞嘧啶总数的 72–93%。该偏好位点（5′-G…C-3′）与 CG 一样在两条链上的读法相同，且在 G 的互补位置存在第二个胞嘧啶（图 1a）。这两个胞嘧啶之间的平均甲基化水平比邻近的其他胞嘧啶更为接近。在第二个物种 <i>N. lovaniensis</i> 中，PacBio 聚合酶动力学信号（甲基化的一种间接读出指标）提示其存在类似位点，只是其中的 G 距离胞嘧啶更近一个碱基。因此，这两个物种都可能甲基化一类对称位点：其分别位于两条互补链上的两个胞嘧啶各自受自身上游的 G 决定，且彼此相距约一个螺旋周期。

## 概览主图

![DNA 双螺旋对比了在相邻碱基对中发生甲基化的哺乳动物 CG 位点与 Naegleria 的 G…C 位点（后者的两个胞嘧啶相距约一个螺旋周期，其甲基化标记可能被复制到新链上），下方柱状图显示甲基化水平随上游 G 而变化，且配对胞嘧啶的甲基化水平比其他邻近胞嘧啶更加一致。](figure.svg)

<i>Naegleria</i> 阿米巴可能甲基化一类对称 DNA 位点，其两个胞嘧啶（C）相距约一个螺旋周期。（a）哺乳动物在 DNA 复制后于 CG 位点在两条链之间复制甲基化标记（Me）。在 <i>N. gruberi</i> 的甲基化区域中，大多数甲基化 C 的上游第 9 或第 10 个碱基处存在一个鸟嘌呤（G）。与 CG 相同，该位点在两条链上的读法一致，且在 G 的对侧存在第二个 C（即配对胞嘧啶，partner）。虚线标示了所提出的同一分子上两个配对胞嘧啶的甲基化以及在没有 CG 情况下二者之间的甲基化复制。（b）在 13 次酶法甲基化测序和重亚硫酸盐测序运行中，甲基化区域内带有上游 G 的 C 的甲基化水平（甲基化读段所占比例）为 0.40–0.58，而不带该 G 的对照 C 仅为 0.01–0.08。（c）跨分子平均后的甲基化水平在配对胞嘧啶之间（r = 0.92–0.97）的相关性强于非配对的邻近 C 之间（对照，r = 0.72–0.74）。柱状图较浅的末端表示取值范围。

## 计算证据

### 证据 1：EM-seq 和重亚硫酸盐测序读段揭示，在 <i>N. gruberi</i> 甲基化区域的大多数 5-甲基胞嘧啶上游第 9 或第 10 个碱基处存在鸟嘌呤，暗示存在对称位点。

在对该项研究中 13 次测序运行数据的重新分析中 <sup>[[4]](#ref-4)</sup>，甲基化区域约占基因组的 1% <sup>[[5]](#ref-5)</sup>。在这些区域内，72–93% 的 5-甲基胞嘧啶存在该上游鸟嘌呤（G）（在根据其他测序运行所选区域进行的单独统计中为 68–91%），而在所有胞嘧啶中这一比例仅为约 28%。在各次测序运行中，具有该 G 的胞嘧啶甲基化水平（甲基化读段比例）为 0.40–0.58，而没有该 G 的仅为 0.01–0.08（图 1b、2b）。在其中两个文库中，未甲基化的 λ 噬菌体 DNA 无论是否具有该 G，其合并甲基化水平均约为 0.002，这排除了技术假象的可能（图 2b）。在 39 个部分等位基因或重复拷贝缺失该 G 的位点（其中 27 个属于同一重复序列家族）处，甲基化同样随该 G 的存在而变化。在其余部分均呈甲基化的分子中，缺失该 G 会使相应胞嘧啶的甲基化水平从 0.83 降至 0.06（图 2b），而其他距离上 G 的缺失则不会产生这一效应。除能够预测甲基化外，该 G 还使位点具有对称性，因为此时两条链的读法均为 5′-G…C-3′。因此，位于该 G 互补位置上的胞嘧啶（称为配对胞嘧啶，partner）在相同距离的上游也拥有自己的 G（图 2a）。这种带间隔的回文序列使人联想到 I 型限制性修饰酶的双分靶位点 <sup>[[6]](#ref-6)</sup>，以及相距约 10 个碱基且富含 C 的双峰 <i>Oxytricha</i> 甲基化基序 <sup>[[1]](#ref-1)</sup>；它将两个配对胞嘧啶置于相距约一个螺旋周期的位置。配对胞嘧啶之间的甲基化水平相关性（r = 0.92–0.97）强于邻近的非配对胞嘧啶（r = 0.72–0.74；图 1c），且在校正局部序列和基因组区域因素后仍保持相关。因此，该位点在序列和平均甲基化水平上均表现出对称性。

![对向箭头沿两条互补 DNA 链从 G 指向 C，柱状图显示 N. gruberi 在有该 G 时甲基化水平高、无该 G 时低，而 λ 噬菌体对照接近于零。](figures/ev-rule-chart.svg)

在 <i>Naegleria gruberi</i> 的甲基化区域中，胞嘧啶甲基化（Me）偏好上游第 9 或第 10 个碱基处存在鸟嘌呤（G）的位点。（a）位于该 G 对侧的配对胞嘧啶同样拥有自己上游的 G，从而使位点呈对称结构。（b）在这些区域中，带有该 G 的胞嘧啶的甲基化读段比例为 0.40–0.58，不带该 G 的为 0.01–0.08（13 次测序运行的范围）。在 39 个部分等位基因或重复拷贝缺失该 G 的位点中，原本甲基化的分子上的这一比例分别为 0.83 和 0.06。作为对照的未甲基化 λ 噬菌体 DNA 在两种情况下均约为 0.002（两次运行合并结果）。

> **局限性与注意事项（Limitations）**：跨分子平均的甲基化水平并不能证明两个配对胞嘧啶是在同一分子上协同甲基化的。此外，有一个没有任何胞嘧啶携带上游 G 的区域仍然发生了甲基化，说明该 G 并非在所有情况下都是必需的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>N. gruberi</i> EM-seq 测序运行；<i>N. gruberi</i> 重亚硫酸盐测序运行；<i>N. gruberi</i> 参考基因组；λ 噬菌体基因组
- **输入（Inputs）**：来自 BioProject PRJNA1214807 的 12 次 <i>N. gruberi</i> 酶法甲基化测序（EM-seq）运行 <sup>[[4]](#ref-4)</sup> 和 1 次重亚硫酸盐测序运行（SRR33639630），共代表两个 DNA 来源。其中 1 份 EM-seq 培养物未作处理（SRR32097000），另外 11 份接受了溶剂 DMSO 或甲基化抑制剂泽布拉林（zebularine）、地西他滨（decitabine）或 5-氮杂胞苷（5-azacytidine）处理（SRR32097012 至 SRR32097022）。参考基因组组装版本为 GCF_000004985.1，另有来自其中两次运行的未甲基化 λ 噬菌体加标对照（J02459）。
- **方法（Method）**：使用自定义的碱基转换感知程序对读段进行比对。甲基化区域定义为在至少 10 次 EM-seq 运行中、覆盖至少 100 个甲基化判读位点且甲基化率超过 4% 的 871 个 500 bp 窗口。按 G 的位置（偏移量 −40 至 +40）、侧翼及间隔碱基，以及常规测序深度和频率的序列变异对甲基化水平进行比较。对 λ 噬菌体对照中因上游 G 引起的任何甲基化升高幅度上限（1.5 倍）进行了预先设定；首次在双链均被测序的分子（通过完全相同的片段末端匹配）中进行的检索亦为预先设定，而第二次检索则是在已知计数结果后选定的。
- **输出（Outputs）**：每次测序运行中按上游 G 位置（第 9 位、第 10 位、两者皆有或两者皆无）分类的甲基化水平以及带有该 G 的 5-甲基胞嘧啶所占比例；各序列变异的甲基化水平、配对胞嘧啶之间甲基化水平的相关性，以及双链均被测序的分子数量。

</details>

### 证据 2：<i>N. gruberi</i> 单条测序读段显示，共享同一上游鸟嘌呤的相邻胞嘧啶倾向于共同发生甲基化，这符合两条链之间存在甲基化偶联的预期。

由于每条测序读段仅覆盖单条 DNA 链，研究者在 CC 二核苷酸处间接检验了链间偶联效应。当此类二核苷酸的两个胞嘧啶分别位于同一个 G 下游第 9 和第 10 个碱基处时，它们共享同一个配对胞嘧啶，即该 G 对侧的胞嘧啶（图 3）。如果这两个胞嘧啶均跟随该配对胞嘧啶的甲基化状态，那么单条读段上应当极少出现仅其中之一被甲基化的情况。在对溶剂处理培养物的 EM-seq 读段重新分析时发现 <sup>[[4]](#ref-4)</sup>，在共享配对胞嘧啶的甲基化二核苷酸中，这种不一致情况仅占 2.0%；而在两个胞嘧啶各自对应不同上游 G、因而拥有各自独立配对胞嘧啶的二核苷酸中，不一致比例高达 22%（图 3）。相邻胞嘧啶的甲基化状态一致也可能仅仅是因为整个区域处于甲基化状态，但这种区域效应只能解释部分差异。即便在区域效应较弱的部分甲基化位点，当两个胞嘧啶共享同一配对胞嘧啶时，二者的甲基化仍然高度相关（phi 系数为 0.964，而拥有独立配对胞嘧啶时为 0.571）。这种一致性可能反映了配对胞嘧啶之间的复制机制，类似于在 <i>Leishmania</i> 中针对修饰胸腺嘧啶碱基 J 所提出的机制 <sup>[[7]](#ref-7)</sup>。在此类复制过程中，旧链上的甲基化胞嘧啶会在 DNA 复制后指导新链上其配对胞嘧啶发生甲基化（图 1a），这与哺乳动物 <sup>[[8]](#ref-8)</sup> 及真菌 <i>Cryptococcus neoformans</i> <sup>[[9]](#ref-9)</sup> 中 CG 甲基化的维持机制十分相似。

![右侧柱状图显示共享 G 的仅单 C 甲基化 CC 对占比极短（2.0%），而对照柱较长（22%）；左侧 DNA 梯状示意图展示了两个 C 与同一配对 C 相连或各自对应独立配对 C 的情形。](figures/ev-linkage-chart.svg)

共享上游鸟嘌呤（G）的相邻 <i>Naegleria gruberi</i> 胞嘧啶（C）在甲基化状态上极少出现差异。左侧示相邻的 C 要么共享同一个配对胞嘧啶（即位于上游第 9 和第 10 个碱基处的同一 G 对侧的 C），要么各自对应不同 G 对侧的独立配对胞嘧啶（对照）。虚线箭头表示所提出的链间甲基化偶联，甲基基团（Me）标示了示例模式。右侧柱状图显示在来自溶剂处理培养物的单个酶法甲基化测序（EM-seq）读段上，仅有一个 C 发生甲基化的甲基化 CC 二核苷酸所占百分比。共享 G 时该比例为 2.0%，对照组中为 22%。

> **局限性与注意事项（Limitations）**：两个配对胞嘧啶同时发生甲基化并伴随未配对标记的清除，同样可以很好地解释这种一致性，而无需链间复制机制。此外，一项针对表观遗传记忆的弱检验未能通过：等位基因之间甲基化差异的相关性在配对胞嘧啶之间并不比邻近非配对胞嘧啶之间更高。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>N. gruberi</i> EM-seq 测序运行
- **输入（Inputs）**：来自经处理 <i>N. gruberi</i> 培养物的 11 次 EM-seq 运行（SRR32097012 至 SRR32097022）<sup>[[4]](#ref-4)</sup>，包括 3 次溶剂对照运行（SRR32097014 至 SRR32097016）和 3 次 5-氮杂胞苷处理运行（SRR32097020 至 SRR32097022）。未处理的 EM-seq 运行（SRR32097000）和重亚硫酸盐测序运行（SRR33639630）用作对比。
- **方法（Method）**：在单条读段上统计状态不一致的二核苷酸。在两个胞嘧啶的甲基化水平均处于 0.1–0.9 之间的位点（241 个共享配对胞嘧啶位点和 145 个独立配对胞嘧啶位点）分别计算 phi 系数。区域效应通过与相距 4–20 个碱基的非连锁胞嘧啶之间的 phi 系数来衡量，低于 0.7 记为区域效应较弱（共 64 个共享配对胞嘧啶位点）。将 5-氮杂胞苷处理下的不一致比例与假定甲基化独立丢失所预期的比例进行比较。单读段筛选标准是在已知计数结果后确定的，而仅使用甲基化分子的记忆检验则是预先设定的。
- **输出（Outputs）**：每类二核苷酸的不一致比例和 phi 系数，以及 5-氮杂胞苷处理下不一致比例的实测变化与预期变化。

</details>

### 证据 3：PacBio 聚合酶动力学数据提示第二种阿米巴 <i>N. lovaniensis</i> 中存在类似位点，其鸟嘌呤位于上游第 8 或第 9 个碱基处。

在来自同一份 <i>N. lovaniensis</i> 培养物的 10 次公开 PacBio 测序运行中，研究者通过聚合酶动力学间接评估了甲基化情况，因为修饰碱基会改变聚合酶掺入核苷酸所需的时间。其中 5 次运行用于搜寻该动力学信号依赖于上游 G 的基因组窗口（约覆盖基因组的 1%）。当在其余 5 次运行中检验这些窗口时，若上游第 8 或第 9 个碱基为 G，胞嘧啶处的动力学信号升高 0.25–0.27 个相对单位；而当 G 位于上游第 7 或第 10 个碱基处时，信号最多仅升高 0.07 个相对单位（图 4a）。因此，该信号同样在两个连续距离处达到峰值，正如 <i>N. gruberi</i> 中的甲基化一样，只不过每个距离都缩短了一个碱基（图 4b）。在这些距离下，胞嘧啶与其位于 G 对侧的配对胞嘧啶仍相距约一个螺旋周期。

![对于 N. lovaniensis，G 到 C 距离为 8 和 9 个碱基处的信号柱显著高于距离为 7 和 10 个碱基处的对照柱，其提出的 DNA 位点比 N. gruberi 位点短一个碱基。](figures/ev-kinetics-chart.svg)

PacBio 聚合酶动力学（甲基化 Me 的一种间接读出指标）提示 <i>Naegleria lovaniensis</i> 具有与 <i>N. gruberi</i> 类似的位点。（a）当上游第 8 和第 9 个碱基处存在鸟嘌呤时，胞嘧啶处的动力学信号分别升高 0.27 和 0.25 个相对单位；而在两侧第 7 和第 10 个碱基的对照距离处，信号仅分别升高 0.07 和 0.01。数值来自 5 次测序运行，所分析的基因组窗口是在另外 5 次运行中筛选出的具有鸟嘌呤依赖性信号的窗口。（b）两个位点（均按较长距离展示）的长度相差一个碱基。虚线轮廓标示所提出的甲基化。

> **局限性与注意事项（Limitations）**：该动力学信号未经标定，因此它反映的可能是 5-羟甲基胞嘧啶而非 5-甲基胞嘧啶。此外，邻近非配对胞嘧啶之间的信号跨分子协方差与配对胞嘧啶之间一样强，因此配对胞嘧啶是否同步发生甲基化仍有待确定。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>N. lovaniensis</i> PacBio 读段；纳米孔（Nanopore）读段
- **输入（Inputs）**：10 次 <i>N. lovaniensis</i> PacBio RS II 测序运行（SRR6921876 至 SRR6921885），比对至基因组组装 GCF_003324165.1。另一项对照比较使用了来自 <i>Willaertia</i> 和 <i>N. clarki</i> 的 31 个双链均被测序的纳米孔分子。
- **方法（Method）**：使用自定义程序按胞嘧啶与上游 G 的距离分析聚合酶脉冲间期（interpulse duration）。在双链均被测序的单个分子内测量配对胞嘧啶之间的协方差，并以邻近胞嘧啶和明显未甲基化的 DNA 作为基线。在明显甲基化区域中的协方差拟合属于探索性分析，而孤立位点对检验则是预先设定的。
- **输出（Outputs）**：每个上游 G 位置对应的动力学信号升高值，以及配对胞嘧啶和各对照类别的单分子协方差。

</details>

### 证据 4：基因组组装结果提示亲缘阿米巴 <i>Willaertia</i> 中可能存在类似甲基化，其最富含 AT 的 DNA 区域存在相距 8–22 个碱基的互补链胞嘧啶对亏缺现象。

研究者在一个 <i>Willaertia</i> 菌株的两个基因组组装版本中，按间隔距离统计了位于两条互补链上的胞嘧啶对（即潜在的配对胞嘧啶）。长期甲基化可能会造成此类胞嘧啶对的亏缺，因为甲基化胞嘧啶更容易发生 C 到 T 的突变。在最富含 AT 的前 1% 基因组窗口（推测其处于转录沉默状态）中，相距 8 至 22 个碱基的每一个间隔上，这类胞嘧啶对的出现频率确实仅为预期值的 0.2–0.4 倍。对天然 <i>Willaertia</i> DNA 进行的单次纳米孔（nanopore）测序运行也得出了类似范围——在该运行中，胞嘧啶位点的碱基判读不确定性被用作甲基化的替代指标：该信号在 9–22 个碱基的间隔处十分清晰，在 8 个碱基处则呈部分显现。因此，这一亏缺现象与配对胞嘧啶发生甲基化相一致，但其间隔范围比在 <i>N. gruberi</i> 中观察到的 9 或 10 个碱基更宽。

> **局限性与注意事项（Limitations）**：胞嘧啶对亏缺只是间接证据，并不能证明 <i>Willaertia</i> 与 <i>Naegleria</i> 共有同一套甲基化系统。即便在 <i>N. gruberi</i> 自身中，平均而言也不存在这种亏缺现象，甚至在甲基化随上游鸟嘌呤变化的位置亦是如此。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Willaertia</i> 基因组组装；<i>N. gruberi</i> 参考基因组；纳米孔（Nanopore）读段
- **输入（Inputs）**：两个 <i>Willaertia</i> 基因组组装（GCA_902984215.1 和 GCA_041937235.1）、天然 <i>Willaertia</i> 纳米孔读段，以及 <i>N. gruberi</i> 基因组组装（GCF_000004985.1）。比较分析还使用了来自 <i>N. clarki</i>、<i>N. fowleri</i> 和 <i>N. lovaniensis</i> 的序列数据，以及另外 1,070 个甲基化组。
- **方法（Method）**：使用自定义程序，按 GC 含量分组（最低 1%、1–3%、3–5% 和 5–10%）的 1-kb 窗口中，比较每个间隔距离下互补链胞嘧啶对的观测数量与预期数量，并同样按间隔距离分析了纳米孔信号。
- **输出（Outputs）**：每个组装版本中相距 8 至 22 个碱基的每一个间隔处胞嘧啶对观测值与预期值的比值。

</details>

## 潜在后续研究方向

<i>如果 Naegleria 确实甲基化两个胞嘧啶相距约一个螺旋周期的对称 DNA 位点……</i>

1. **甲基转移酶是否通过测量两个胞嘧啶之间的距离、而非识别上游鸟嘌呤来定位靶点？** 酶通常通过序列来识别甲基化位点，但仅靠距离或许也足以界定一个位点。哺乳动物的 DNMT3A–DNMT3L 甲基转移酶复合物可同时结合两个 CG 位点 <sup>[[10]](#ref-10)</sup>，并在结构上偏好两者之间的某一特定间隔 <sup>[[11]](#ref-11)</sup>。如果某种 <i>Naegleria</i> 酶同时夹持两个胞嘧啶，那么鸟嘌呤之所以重要，可能仅仅在于它与其中一个胞嘧啶配对。解答这一问题将揭示酶跨度的微小变化是否会使亲缘物种拥有不同的甲基化靶位点。
2. **编码蛋白质的需求是否会阻止转座子逃避这些位点上的甲基化？** 如果入侵元件无法承受丧失靶位点的代价，基因组防御机制便难以被逃避。在哺乳动物细胞中，去除转基因中的 CG 位点可使其在沉默后重新激活 <sup>[[12]](#ref-12)</sup>，而且任何蛋白质都可以在不使用 CG 的情况下完成编码。相比之下，数十种氨基酸组合——例如甘氨酸（GGN）位于脯氨酸（CCN）上游三个密码子处——必然会产生该阿米巴的 G…C 位点。<i>N. gruberi</i> 中处于甲基化状态的年轻转座子 <sup>[[4]](#ref-4)</sup> 或许能揭示这种编码约束是阻断了转座子的逃逸，还是重塑了其编码的蛋白质。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Bracht et al. 2012, Genome Biology. “Cytosine methylation and hydroxymethylation mark DNA for elimination in *Oxytricha trifallax*.” Methylation and hydroxymethylation mapping in developing *Oxytricha trifallax* identified an enriched 20 bp bipartite CC motif with C-rich peaks about 10 bp apart, proposed to recruit modification machinery. [Link](https://doi.org/10.1186/gb-2012-13-10-r99)
2. <a id="ref-2"></a>Grandjean et al. 2007, PLoS ONE. “Inheritance of an Epigenetic Mark: The CpG DNA Methyltransferase 1 Is Required for De Novo Establishment of a Complex Pattern of Non-CpG Methylation.” In mice, a heritable three-profile non-CpG methylation pattern at a mutant *Rxr*α locus was regenerated each generation and abolished without *Dnmt1*, suggesting CpG patterns serve as blueprints. [Link](https://doi.org/10.1371/journal.pone.0001136)
3. <a id="ref-3"></a>Selker et al. 2002, Proceedings of the National Academy of Sciences. “Induction and maintenance of nonsymmetrical DNA methylation in *Neurospora*.” The study examined *Neurospora* DNA methylation and found some repeat-induced point mutation relics propagated heterogeneous nonsymmetrical methylation, proposed to occur via DIM-2 guided by DIM-5 histone methylation. [Link](https://doi.org/10.1073/pnas.182427299)
4. <a id="ref-4"></a>Sarre et al. 2025, Molecular Biology and Evolution. “Repressive Cytosine Methylation is a Marker of Viral Gene Transfer Across Divergent Eukaryotes.” Enzymatic methyl-sequencing of *Naegleria gruberi* found sparse methylation in all dinucleotide contexts, modest CpG symmetry, inferred de novo activity, and no demethylation by cytidine analogs. [Link](https://doi.org/10.1093/molbev/msaf176)
5. <a id="ref-5"></a>Fritz-Laylin et al. 2010, Cell. “The Genome of *Naegleria gruberi* Illuminates Early Eukaryotic Versatility.” The study reported the genome of *Naegleria gruberi* and used it to illuminate the versatility of early eukaryotes. [Link](https://doi.org/10.1016/j.cell.2010.01.032)
6. <a id="ref-6"></a>Loenen et al. 2013, Nucleic Acids Research. “Type I restriction enzymes and their relatives.” This review described Type I restriction–modification enzymes as gamma-class MTases recognizing bipartite sequences, methylating one adenine to N6-methyladenine in each half-sequence on opposite strands. [Link](https://doi.org/10.1093/nar/gkt847)
7. <a id="ref-7"></a>Genest et al. 2015, Nucleic Acids Research. “Defining the sequence requirements for the positioning of base J in DNA using SMRT sequencing.” SMRT sequencing of plasmids grown in *Leishmania tarentolae* found base J usually at paired Ts on opposite strands, with JBP1 proposed to modify T 13 bp downstream. [Link](https://doi.org/10.1093/nar/gkv095)
8. <a id="ref-8"></a>Bird 2002, Genes & Development. “DNA methylation patterns and epigenetic memory.” This review examined how mammalian genomic methylation patterns are generated and inherited, arguing that heritable methylation states provide a cellular memory function during development. [Link](https://doi.org/10.1101/GAD.947102)
9. <a id="ref-9"></a>Catania et al. 2017, bioRxiv. “Evolutionary persistence of DNA methylation for millions of years after ancient loss of a de novo methyltransferase.” In *Cryptococcus neoformans*, CG methylation depended on the maintenance-specific Dnmt5 and persisted over 50 million years after losing the de novo methylase DnmtX. [Link](https://doi.org/10.1101/149385)
10. <a id="ref-10"></a>Zhang et al. 2018, Nature. “Structural basis for DNMT3A-mediated de novo DNA methylation.” In a crystal structure of the DNMT3A–DNMT3L complex, two DNMT3A subunits simultaneously attacked two CG sites 14 base pairs apart on one DNA duplex. [Link](https://doi.org/10.1038/nature25477)
11. <a id="ref-11"></a>Emperle et al. 2021, Nucleic Acids Research. “Structural and biochemical insight into the mechanism of dual CpG site binding and methylation by the DNMT3A DNA methyltransferase.” A single DNMT3A–DNMT3L complex could bind two CG sites at its structurally preferred spacing, whereas more closely spaced sites were bound by two complexes. [Link](https://doi.org/10.1093/nar/gkab600)
12. <a id="ref-12"></a>Feng et al. 2006, PLoS Genetics. “DNA Methylation Supports Intrinsic Epigenetic Memory in Mammalian Cells.” In mammalian cells, a CG-free transgene was silenced normally but resumed transcription in a reactivation test, whereas the unmodified transgene stayed silent. [Link](https://doi.org/10.1371/journal.pgen.0020065)

## 公开数据来源与 Accession

### <i>N. gruberi</i> EM-seq 测序运行

对未处理以及经药物或溶剂处理的 <i>Naegleria gruberi</i> 培养物进行的酶法甲基化测序

**公开 Accession（共 13 条）**：[`PRJNA1214807`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1214807) · [`SRR32097000`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097000) · [`SRR32097012`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097012) · [`SRR32097013`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097013) · [`SRR32097014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097014) · [`SRR32097015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097015) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`PRJNA1214807`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1214807) · [`SRR32097000`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097000) · [`SRR32097012`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097012) · [`SRR32097013`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097013) · [`SRR32097014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097014) · [`SRR32097015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097015) · [`SRR32097016`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097016) · [`SRR32097017`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097017) · [`SRR32097018`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097018) · [`SRR32097019`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097019) · [`SRR32097020`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097020) · [`SRR32097021`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097021) · [`SRR32097022`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097022)

</details>

### <i>N. gruberi</i> 重亚硫酸盐测序运行

<i>Naegleria gruberi</i> 全基因组重亚硫酸盐测序

**公开 Accession**：[`SRR33639630`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33639630)

### <i>N. gruberi</i> 参考基因组

<i>Naegleria gruberi</i> 基因组组装

**公开 Accession**：[`GCF_000004985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004985.1/)

### <i>N. lovaniensis</i> PacBio 读段

带有聚合酶时间动力学信息的 <i>Naegleria lovaniensis</i> PacBio RS II 测序读段

**公开 Accession（共 10 条）**：[`SRR6921876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921876) · [`SRR6921877`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921877) · [`SRR6921878`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921878) · [`SRR6921879`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921879) · [`SRR6921880`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921880) · [`SRR6921881`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921881) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`SRR6921876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921876) · [`SRR6921877`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921877) · [`SRR6921878`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921878) · [`SRR6921879`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921879) · [`SRR6921880`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921880) · [`SRR6921881`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921881) · [`SRR6921882`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921882) · [`SRR6921883`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921883) · [`SRR6921884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921884) · [`SRR6921885`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921885)

</details>

### <i>Willaertia</i> 基因组组装

两个 <i>Willaertia</i> 基因组组装

**公开 Accession**：[`GCA_902984215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902984215.1/) · [`GCA_041937235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041937235.1/)

### λ 噬菌体基因组

用作未甲基化加标对照的 λ 噬菌体序列

**公开 Accession**：[`J02459.1`](https://www.ncbi.nlm.nih.gov/nuccore/J02459.1)

### 纳米孔（Nanopore）读段

<i>Willaertia magna</i> 和 <i>Naegleria clarki</i> 的天然纳米孔测序读段

**公开 Accession**：[`SRR29622823`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29622823) · [`SRR29621670`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29621670)

## 相关猜想推荐

- **[#129 — 质粒阻遏蛋白 Upf31 可能在其结合位点外侧固定距离处甲基化 DNA](../../02-gene-editors/c129/README.zh.md)** ([English](../../02-gene-editors/c129/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#5 — 定鞭藻 <i>Emiliania huxleyi</i> 的基因可能主要在正义链上携带一种修饰碱基](../../01-genetic-codes/c005/README.zh.md)** ([English](../../01-genetic-codes/c005/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#11 — 部分携带预测防御基因盒的 <i>Bacteroides</i> 属细菌在 RGATCY 位点可能存在一种未知的 DNA 修饰](../../01-genetic-codes/c011/README.zh.md)** ([English](../../01-genetic-codes/c011/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#255 — 多个肠道古巴噬菌体（Gubaphage）分支可能携带高密度胞嘧啶修饰且基本避开 GCA 位点](../../01-genetic-codes/c255/README.zh.md)** ([English](../../01-genetic-codes/c255/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 64.7 KB | `e90ad3408f703811…` |
| [`figures/ev-kinetics-chart.svg`](./figures/ev-kinetics-chart.svg) | 证据/实验配图 | 40.1 KB | `bc438097181b0f80…` |
| [`figures/ev-linkage-chart.svg`](./figures/ev-linkage-chart.svg) | 证据/实验配图 | 35.1 KB | `d8dc3de932159e87…` |
| [`figures/ev-rule-chart.svg`](./figures/ev-rule-chart.svg) | 证据/实验配图 | 34.1 KB | `eb78565b24e6d10e…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.3 KB | `6c5844ffd74357c0…` |

</details>

## 学术引用格式

Claude (2026). *DNA methylation in Naegleria amoebae may target gapped palindromes that span about one helical turn* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/119

```bibtex
@misc{cc_119_2026,
  author = {Claude},
  title = {{DNA methylation in Naegleria amoebae may target gapped palindromes that span about one helical turn}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/119}
}
```
