[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/153)

# 猜想 #153：非转录 DNA 的超突变可能已导致一种硅藻基因组约五分之二区域内的 TA 二核苷酸耗竭

<sub>英文原题：Hypermutation of untranscribed DNA may have depleted TA dinucleotides across two-fifths of a diatom genome</sub>

> **一种硅藻基因组中的 TA 缺失** — <i>Psammoneis japonica</i> 基因组组装中的重复序列拷贝表明存在 TA 向 TG 或 TA 向 CA 的突变，且 TA 耗竭序列在某一培养物的 RNA-seq 测序读段中几乎完全缺失。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#153`（`c153`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 基因组重排, 染色体生物学, 可移动元件 |
| **数据模态** | 植物与藻类, 进化, 基因与 RNA, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（8 条 Accession） · 7 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Mobile genetic elements · Mutation · Transposons · Algae · Genome evolution · Protist genomics · hypermutation · transposable elements · diatoms · Araphid pennate diatoms (Psammoneis, Asterionellopsis)</sub>

## 成立意义

部分真菌通过重复序列诱导点突变（repeat-induced point mutation，RIP）使转座子失活，这是一种在整个重复 DNA 中将 C 转化为 T 的超突变形式。在藻类 <i>Bigelowiella</i> 中报道的另一种超突变形式可将二核苷酸 TA 转化为 TG 或 CA，但仅影响极小部分的基因组。如果该猜想成立，在硅藻 <i>Psammoneis japonica</i> 中主要作用于非转录 DNA 的类似过程将可以解释为何 TA 在其基因组的大部分区域中如此稀缺。因此，超突变可能也在与真菌亲缘关系甚远的真核生物中重塑基因组。

## 摘要

在藻类 <i>Bigelowiella natans</i> 中，TA 超突变曾被观察到发生于两段整合的病毒序列中，并被提出是一种类 RIP 的基因组防御机制<sup>[[1]](#ref-1)</sup>。如今，硅藻 <i>Psammoneis japonica</i> 的基因组组装<sup>[[2]](#ref-2)</sup>揭示了规模大得多的 TA 缺失（图 1a）。被称为“疤痕”（scar）的 TA 耗竭 DNA 覆盖了该基因组约五分之二的区域，但在其他 98 个硅藻基因组组装中几乎不存在（图 1b）。重复序列拷贝之间的比对表明，该“疤痕”源于与 <i>Bigelowiella</i> 中相同的碱基变化：在耗竭最严重的拷贝中，86% 的 TA 位点转化为了 TG 或 CA。然而，“疤痕”通常会延伸至转座子末端之外，这一现象不利于“类 RIP 靶向重复序列”的假说。相反，“疤痕”的形成与缺乏转录密切相关，因为在来自某一培养物的 mRNA 测序读段中几乎检测不到带有“疤痕”的序列。因此，类似于 <i>Bigelowiella</i> 中的超突变机制，可能主要通过作用于非转录 DNA 而产生了 <i>P. japonica</i> 的“疤痕”（图 1a）。

## 概览主图

![两张比对的 DNA 图谱显示典型硅藻中全序列保留 TA，而在 Psammoneis japonica 的非转录 DNA 中则被推测的超突变转化为 TG 或 CA；其下方柱状图显示这一 TA 耗竭“疤痕”分布广泛且几乎不被转录。](figure.svg)

主要针对非转录 DNA 的超突变可能解释了硅藻 <i>Psammoneis japonica</i> 中的 TA 二核苷酸缺失。（a）典型硅藻保留 TA，而 <i>P. japonica</i> 携带称为“疤痕”的 TA 耗竭 DNA，该区域通常会延伸越过转座子末端，并在很大程度上避开表达基因。在耗竭最严重的重复序列拷贝中，86% 的 TA 位点转变为 TG 或 CA，这与藻类 <i>Bigelowiella</i> 中报道的碱基变化相同。实线框标示观察结果，虚线框标示推测过程，位点仅为示意。（b）在 <i>P. japonica</i> 中，“疤痕”覆盖了 36% 的 2-kb 基因组窗口，相比之下，在 <i>Bigelowiella</i> 中为 1.6–2.9% 的 1-kb 窗口，而在典型硅藻（98 个对照基因组）中至多占 2-kb 窗口的 0.4%。其他存在“疤痕”的硅藻未纳入比较。（c）在某一 <i>P. japonica</i> 培养物中，19,244 个“疤痕”窗口（DNA 片段）中仅有 29 个（0.15%）出现在 mRNA 读段中，而同一基因组中 30,012 个非“疤痕”对照 DNA 窗口中有 22,358 个（74%）出现在 mRNA 读段中。

## 计算证据

### 证据 1：<i>P. japonica</i> 基因组组装揭示了一个覆盖约五分之二基因组的 TA 耗竭“疤痕”，似乎由 TA 向 TG 或 CA 突变所遗留。

研究者以 2-kb 为窗口对硅藻基因组进行了扫描，若窗口中 TA 二核苷酸的实际含量低于基于碱基组成预期值的 15%，则将其计为“疤痕”窗口。按此标准，<i>P. japonica</i> 基因组组装<sup>[[2]](#ref-2)</sup>中有 36% 的窗口为“疤痕”窗口，而其他 98 个硅藻组装中至多为 0.4%（图 2a）。当调整阈值或窗口大小时，“疤痕”覆盖了 <i>P. japonica</i> 基因组的 26–48%，不过在最严格阈值下的 10-kb 窗口中该估计值降至 19%。对 8,971 个真核生物基因组组装的更广泛调查还在第二种硅藻 <i>Asterionellopsis</i> sp. RCC1712（占基因组的 13–17%）以及藻类 <i>Bigelowiella</i>（1.6–2.9%）中检测到了规模较小的“疤痕”。未包含在这两个数据集中的羽纹硅藻 <i>Gomphonema</i> sp. RCC431 基因组组装（GCA_988277055.1）同样显示出该“疤痕”，一些其他羽纹硅藻和中心硅藻的测序读段中亦是如此。在 <i>Bigelowiella</i> 中，全基因组范围内 TA 耗竭且 TG/CA 富集的簇群以及转座子结构域富集的 TA 耗竭基因此前已有报道<sup>[[1]](#ref-1)</sup>。为检验 <i>P. japonica</i> 的“疤痕”究竟反映突变还是古老的碱基组成偏好，研究者比较了同一重复序列的“疤痕”拷贝与非“疤痕”拷贝。在耗竭最严重的拷贝中，86% 的 TA 位点变成了 TG 或 CA，而 AA 对照位点中仅有 3% 变成了 AG（图 2b）。向 TA 方向发生的反向变化十分罕见（不到 1% 的位点）。与外群物种同源编码序列的比对同样指向远离 TA 的突变：外群中的酪氨酸密码子（TAT 和 TAC）在“疤痕”内仅有 1–3% 得以保守，而在“疤痕”外则有 80% 得以保守。因此，<i>P. japonica</i> 表现出与 <i>Bigelowiella</i> 中报道相同的碱基变化<sup>[[1]](#ref-1)</sup>，但规模大得多。

![两根全基因组柱状图显示 Psammoneis japonica 基因组窗口中有 36% 为“疤痕”窗口，而其他 98 个硅藻组装中至多为 0.4%；两条比对重复序列拷贝下方的三根柱状图显示，在耗竭最严重的重复序列拷贝中，86% 的 TA 位点变成了 TG 或 CA，而 AA 对照位点仅有 3% 变成 AG，且向 TA 方向变化的位点不足 1%。](figures/ev-scar-chart.svg)

一段显然由突变留下的 TA 耗竭“疤痕”覆盖了 <i>Psammoneis japonica</i> 基因组约五分之二的区域。（a）“疤痕”2-kb 窗口（其 TA 二核苷酸含量低于基于碱基组成预期值的 15%）占 <i>P. japonica</i> 窗口的 36%，而在其他 98 个硅藻组装（对照）中至多占 0.4%。（b）对同一重复序列的“疤痕”拷贝与非“疤痕”拷贝进行比较，如示例所示。在耗竭最严重的拷贝中，86% 的 TA 位点变成 TG 或 CA，而 AA 对照位点仅有 3% 变成 AG。向 TA 方向发生的反向变化影响不到 1% 的位点。

> **局限性与注意事项（Limitations）**：该“疤痕”也可能反映非转录染色质中存在偏倚的 DNA 修复或复制过程，而非存在专门的诱变因子。另外两项与外群的比对给出的远离 TA 突变的信号弱于预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装；硅藻基因组组装；真核生物基因组组装
- **输入（Inputs）**：<i>P. japonica</i> 菌株 UTEX LB 3220 的 91.4-Mb 基因组组装（GCA_008632985.1）<sup>[[2]](#ref-2)</sup>、<i>Asterionellopsis</i> sp. RCC1712 的 78.2-Mb 基因组组装（GCA_977969985.1），以及其近缘种 <i>Asterionellopsis glacialis</i> 的 66.9-Mb 基因组组装（GCA_014885115.2）。用于对比的还有其他 98 个硅藻基因组组装和 8,971 个真核生物基因组组装（每个取前 100 Mb）。
- **方法（Method）**：使用自定义程序，当某一窗口的观测 TA 与预期 TA 之比低于阈值（2-kb 窗口为 0.15，1-kb 窗口为 0.15–0.3）时，将其归类为“疤痕”窗口，并在后续统计中改变窗口大小。同样用于 RCC1712 和 <i>Bigelowiella</i> 的 1-kb 窗口要求至少包含 95% 的明确碱基和至少 90% 的不重复 10-mer，后者用于排除串联重复序列。将成对重复序列拷贝按颠换率分箱，并统计 TA 和 AA 位点上的变化。在另外两项外群检验中，一项统计了 <i>P. japonica</i> 中发生变化的位点，另一项将 RCC1712 与 <i>A. glacialis</i> 进行比对。在对重复序列拷贝进行成簇突变扫描时，以 <i>Neurospora</i> 作为对照。该对照的阈值（80% 的 C 向 T 变化）为事先设定，而扫描本身则使用了基于转换的事后阈值。
- **输出（Outputs）**：按组装、阈值和窗口大小划分的“疤痕”窗口百分比；每对重复序列拷贝中 TA 位点的去向；以及“疤痕”内外酪氨酸密码子的保留率。

</details>

### 证据 2：来自 <i>P. japonica</i> 及第二种带有“疤痕”的硅藻的原始 DNA 测序读段同样包含 TA 耗竭序列，这不支持组装伪影的解释。

从 <i>P. japonica</i> 组装的 TA 耗竭“疤痕”中抽样的 19,089 条短序列中，有 97.8% 在 Illumina 读段中被找回，这一比例与非“疤痕”DNA（98.2%）大致相当。来自第二种硅藻 <i>Asterionellopsis</i> sp. RCC1712 的测序读段同样包含其大部分“疤痕”序列（8,389 条中的 7,157 条）。研究者进一步检查了这两组读段中的近期突变，这些突变会表现为仍同时存在原始 TA 和新 TG 两个等位基因的位点。在 <i>P. japonica</i> 的“疤痕”中，所抽样的 810 个 TA 位点中有 12 个以 TG 作为第二等位基因。而在“疤痕”内的对照位点上统计的其他碱基替换则稀少得多（在测试的 2,430 个位点中仅 2 个）。RCC1712 的“疤痕”中也存在 TG 等位基因过量的现象，且在两种硅藻中，这些等位基因在“疤痕”外抽样的 TA 位点中均几乎不存在。TG 等位基因的这种分布表明，“疤痕”中的部分突变发生于近期。

> **局限性与注意事项（Limitations）**：部分看似 TG 等位基因的位点可能反映的是被折叠合并的重复序列拷贝之间的差异，而非近期突变。在“疤痕”内部，CG 位点与 TA 位点上的第二等位基因出现频率相同，因此这种过量并非 TA 特异性的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive 测序数据；European Nucleotide Archive 测序数据；GenBank 基因组组装
- **输入（Inputs）**：<i>P. japonica</i> 的 Illumina 测序数据 SRR7411522 和基因组组装 GCA_008632985.1<sup>[[2]](#ref-2)</sup>。<i>Asterionellopsis</i> sp. RCC1712 的 Illumina 测序数据 ERR16041158、HiFi 测序数据 ERR16041157（41 Gb）和基因组组装 GCA_977969985.1。
- **方法（Method）**：在原始测序读段中检索来自“疤痕”和非“疤痕”DNA 的短序列，每条 <i>P. japonica</i> 序列要求至少有 10 条读段支持。在每个物种中，分别在“疤痕”内剩余的 810 个 TA 位点、“疤痕”内对照位点以及“疤痕”外 TA 位点上统计第二等位基因。在一项事先设定的检验中，将 RCC1712 在“疤痕”中和基因中的等位基因与来自近缘菌株的祖先碱基进行了比较。在 SRR7411522 中，通过事先设定的检验和探索性比值两种方式，将单倍型之间的差异数量与无诱变因子情况下的预期数量进行了比较。
- **输出（Outputs）**：从各测序数据中找回的序列数量；按位点类别划分的第二等位基因数量；以及按 DNA 类别划分的观测与预期单倍型差异比值。

</details>

### 证据 3：<i>P. japonica</i> 和 RCC1712 的基因组组装表明，“疤痕”通常会继续延伸至转座子末端之外，这不利于“类 RIP 靶向重复序列”的假说。

研究者检查了转座子末端附近的 TA 耗竭“疤痕”；如果重复序列如真菌重复序列诱导点突变（RIP）那样依据同源性被靶向，“疤痕”往往会在转座子末端停止。然而，在 <i>P. japonica</i> 基因组组装<sup>[[2]](#ref-2)</sup>的少数几个转座子家族中，361 个带有“疤痕”的转座子末端里仅有 4 个出现了“疤痕”终止。在更广泛的 100 个重复序列家族集合中，这一比例依然很低（1,052 个带有“疤痕”的末端中有 43 个终止）。在第二种硅藻 <i>Asterionellopsis</i> sp. RCC1712 中，“疤痕”终止的频率约为随机预期的两倍，但仍会继续穿过大多数带有“疤痕”的末端（686 个中的 510 个）。宿主基因的“疤痕”形成似乎也不依赖于同源性，因为一些单拷贝基因带有“疤痕”，而一些多拷贝重复基因却免受影响。结合“疤痕”序列在 <i>P. japonica</i> mRNA 中几乎缺失的现象，这些结果表明该突变过程主要作用于非转录区域，而非专门针对其中的转座子（图 1a）。

> **局限性与注意事项（Limitations）**：如果突变像有时在 RIP 中发生的那样向侧翼 DNA 扩散，那么重复序列仍可能是最初靶标。在 100 个重复序列家族中，非“疤痕”转座子位于“疤痕”DNA 内部的情况仅大致处于随机期望水平，这削弱了区域性成“疤”的证据。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装；转座子末端注释
- **输入（Inputs）**：来自 <i>P. japonica</i> 组装（GCA_008632985.1）<sup>[[2]](#ref-2)</sup>的 597 条重叠群（contig）中的 523 条（占 91.4 Mb 中的 64.8 Mb），包含来自六组最常见末端序列对（一个长末端重复序列家族和五个约 390 个核苷酸的短元件）的 361 个带“疤痕”转座子末端和 113 个非“疤痕”转座子。来自 <i>Asterionellopsis</i> sp. RCC1712 组装（GCA_977969985.1）的 78.2 Mb 中的 54.2 Mb，包含 686 个带“疤痕”转座子末端。
- **方法（Method）**：根据观测 TA 与预期 TA 之比，将每个转座子及其侧翼 DNA 归类为“疤痕”或非“疤痕”。随后在每个物种的独立分析中，统计“疤痕”在带“疤痕”转座子末端处停止或继续延伸的数量。非“疤痕”转座子则依据其周围 DNA 的状态进行评分。
- **输出（Outputs）**：各物种中“疤痕”在转座子末端停止或继续延伸的计数，以及位于“疤痕”DNA 内部的非“疤痕”转座子计数。

</details>

### 证据 4：群体 RNA-seq 显示，在所检测的单一 <i>P. japonica</i> 培养物中，“疤痕”几乎完全未被转录。

TA 耗竭“疤痕”中仅有 0.15% 的唯一基因组窗口出现在 mRNA 读段中，而非“疤痕”DNA 中这一比例为 74%（图 1c、图 3a）。因此，表达基因似乎免于受损，原因要么是它们逃避了突变，要么是自然选择清除了其发生突变的等位基因。如果仅由自然选择负责，那么这些基因的内含子中仍应失去 TA，因为内含子中的许多此类碱基变化是可以被耐受的。然而，这些内含子中保留 TA 的频率几乎与无“疤痕”硅藻 <i>Asterionellopsis glacialis</i> 中的水平相当（观测/预期比值为 0.64，对比 0.67；图 3b）。内含子中 TA 的这种保留现象与一个主要使非转录 DNA 发生突变的过程相一致。

![小幅 DNA 示意图下方的两张柱状图显示，在 Psammoneis japonica mRNA 读段中仅发现 0.15% 的“疤痕”窗口，对比非“疤痕”窗口为 74%；且表达 P. japonica 基因内含子的观测/预期 TA 比值为 0.64，对比无“疤痕”硅藻 Asterionellopsis glacialis 为 0.67。](figures/ev-rna-chart.svg)

在硅藻 <i>Psammoneis japonica</i> 的某一培养物中，“疤痕”（即 TA 二核苷酸耗竭的 DNA）几乎完全未被转录。（a）在“疤痕”的 19,244 个唯一基因组窗口中，mRNA 读段中仅发现 29 个（0.15%），而同一基因组中 30,012 个非“疤痕”对照 DNA 窗口中有 22,358 个（74%）被发现。（b）表达的 <i>P. japonica</i> 基因的内含子保留 TA 的频率几乎与缺乏“疤痕”的对照硅藻 <i>Asterionellopsis glacialis</i> 内含子中的频率相当（0.64 对比 0.67）。频率指观测 TA 计数与预期 TA 计数的比值。

> **局限性与注意事项（Limitations）**：自然选择仍然可以解释为何基因看似幸免，因为其同义位点上的 TA 也存在部分耗竭。仅靠缺乏转录本身并不能预测“疤痕”的存在，因为“疤痕”之外有 460 个未表达的基因仍然保留着 TA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RNA-seq 测序读段（SRA）；GenBank 基因组组装
- **输入（Inputs）**：来自某一 <i>P. japonica</i> 培养物的一组 mRNA 测序数据（SRR7411524），以及 <i>P. japonica</i>（GCA_008632985.1）<sup>[[2]](#ref-2)</sup> 和 <i>A. glacialis</i>（GCA_014885115.2）的基因组组装。
- **方法（Method）**：若某个唯一基因组窗口的序列出现在 mRNA 读段中，则将其计为已转录。在表达基因的内含子以及两类同义位点（TA 向 CA 和 TA 向 TG）中，将 TA 水平与 <i>A. glacialis</i> 进行比较。同义位点的 80% 阈值系事先设定。还比较了距离转录 DNA 超过 10 kb 的非转录窗口与距离在 1 kb 以内的非转录窗口之间的“疤痕”形成情况。
- **输出（Outputs）**：mRNA 中发现的“疤痕”窗口与非“疤痕”窗口百分比，以及内含子、同义位点和未表达基因中的 TA 保留情况。

</details>

## 潜在后续研究方向

<i>如果超突变主要从硅藻 Psammoneis japonica 的非转录 DNA 中清除 TA 二核苷酸……</i>

1. **终止密码子的缺失是否使 TA 耗竭 DNA 成为新的、贫酪氨酸蛋白质的来源？** 一个损伤基因的过程也可能有助于创造新基因。所有以 TA 开头的密码子都编码终止密码子或酪氨酸，因此失去 TA 应当会使“疤痕”拥有更长的、贫酪氨酸的开放阅读框以及更高的 GC 含量。在酵母中，由非编码 DNA 诞生的新基因优先出现在富含 GC 区域中的双向启动子旁<sup>[[3]](#ref-3)</sup>；而在 <i>Drosophila melanogaster</i> 睾丸中表达的新基因似乎主要源自先前沉默的阅读框<sup>[[4]](#ref-4)</sup>。从“疤痕”中涌现出的年轻、贫酪氨酸基因将可以表明，突变偏倚能够塑造哪些新蛋白质得以演化。
2. **这种硅藻是否拥有一种能够在双链 DNA 中使腺嘌呤脱氨的酶？** 避开活跃基因的超突变可能指向 DNA 编辑酶的一种新功能。在任一 DNA 链上使腺嘌呤脱氨都会将 TA 转变为 TG 或 CA，而 <i>Escherichia coli</i> 的 TadA 在某些 mRNA 中便能催化等价的变化<sup>[[5]](#ref-5)</sup>。两种单链胞嘧啶脱氨酶在酵母中表达时偏好作用于转录中的基因<sup>[[6]](#ref-6)</sup>，因此“疤痕”所呈现的相反偏倚暗示存在一种像细菌胞嘧啶脱氨酶 DddA 那样作用于双链 DNA 的酶<sup>[[7]](#ref-7)</sup>。鉴定出这种酶或可揭示 RNA 编辑酶是否已演化为在其自身基因组中改写双链 DNA。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mettrop et al. 2026, Proceedings of the National Academy of Sciences. “Hypermutability of integrated sequences of viral origin in a chlorarachniophyte.” Mutation-accumulation lines of *Bigelowiella natans* showed TA-to-TG or CA hypermutation in two integrated viral sequences. The authors compared the process with RIP and proposed a defense role and an ADAT2 homolog as a candidate mutator. [Link](https://doi.org/10.1073/pnas.2612999123)
2. <a id="ref-2"></a>Roberts et al. 2025, Journal of Phycology. “Reference genome for the benthic marine diatom *Psammoneis japonica*: Bacterial associations and repeat‐driven genome size evolution in diatoms.” Sequencing of *Psammoneis japonica* strain UTEX LB 3220 yielded a 91.4-Mb nuclear assembly with 32.5% repetitive DNA and 11,047 protein-coding genes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12718438/)
3. <a id="ref-3"></a>Vakirlis et al. 2017, Molecular Biology and Evolution. “A Molecular Portrait of De Novo Genes in Yeasts.” Across 15 yeast species, de novo gene candidates emerged preferentially beside divergent promoters in GC-rich intergenic regions, where a transcribed open reading frame was most likely to occur by chance. [Link](https://doi.org/10.1093/molbev/msx315)
4. <a id="ref-4"></a>Zhao et al. 2014, Science. “Origin and Spread of de Novo Genes in Drosophila melanogaster Populations.” Testis-expressed de novo genes in a *Drosophila melanogaster* population appeared to derive primarily from ancestral intergenic, unexpressed open reading frames. [Link](https://doi.org/10.1126/science.1248286)
5. <a id="ref-5"></a>Bar-Yaacov et al. 2017, Genome Research. “RNA editing in bacteria recodes multiple proteins and regulates an evolutionarily conserved toxin-antitoxin system.” In *Escherichia coli*, the tRNA adenosine deaminase TadA also edited 12 sites in known protein-coding transcripts, always recoding a tyrosine codon (TAC) to a cysteine codon (TGC). [Link](https://doi.org/10.1101/gr.222760.117)
6. <a id="ref-6"></a>Taylor et al. 2014, eLife. “Active RNAP pre-initiation sites are highly mutated by cytidine deaminases in yeast, with AID targeting small RNA genes.” In yeast, the cytidine deaminases AID and APOBEC3G (catalytic domain) preferentially mutated active genes and had high affinity for single-stranded DNA exposed by initiating RNA polymerases. [Link](https://doi.org/10.7554/elife.03553)
7. <a id="ref-7"></a>Mok et al. 2020, Nature. “A bacterial cytidine deaminase toxin enables CRISPR-free mitochondrial base editing.” The bacterial enzyme DddA deaminated cytidines within double-stranded DNA, whereas previously described cytidine deaminases acted on single-stranded nucleic acids. [Link](https://doi.org/10.1038/s41586-020-2477-4)

## 公开数据来源与 Accession

### <i>Psammoneis japonica</i> 基因组

<i>Psammoneis japonica</i>（培养株 UTEX LB 3220）的基因组组装

**公开 Accession**：[`GCA_008632985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_008632985.1/)

### RCC1712 基因组

<i>Asterionellopsis</i> sp. RCC1712 的染色体水平基因组组装

**公开 Accession**：[`GCA_977969985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977969985.1/)

### <i>A. glacialis</i> 基因组

无“疤痕”硅藻 <i>Asterionellopsis glacialis</i> 的基因组组装

**公开 Accession**：[`GCA_014885115.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014885115.2/)

### <i>Gomphonema</i> 基因组

<i>Gomphonema</i> sp. RCC431 的基因组组装（该组装未包含在两组对比数据集中）

**公开 Accession**：[`GCA_988277055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_988277055.1/)

### <i>Psammoneis</i> 测序读段

<i>Psammoneis japonica</i> 的 Illumina DNA 测序读段及一组 mRNA 测序数据

**公开 Accession**：[`SRR7411522`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7411522) · [`SRR7411524`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7411524)

### RCC1712 测序读段

<i>Asterionellopsis</i> sp. RCC1712 的 Illumina 与 HiFi DNA 测序读段

**公开 Accession**：[`ERR16041158`](https://www.ebi.ac.uk/ena/browser/view/ERR16041158) · [`ERR16041157`](https://www.ebi.ac.uk/ena/browser/view/ERR16041157)

## 相关猜想推荐

- **[#318 — 一种海洋微藻可能天然将 DNA 脱氨酶和尿嘧啶-DNA 糖基化酶融合至锌指结构域](../../02-gene-editors/c318/README.zh.md)** ([English](../../02-gene-editors/c318/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#184 — 沼泽孔雀鱼可能在其 SINE 逆转录转座子 DNA 中产生可遗传的 A-to-G 编辑](../../02-gene-editors/c184/README.zh.md)** ([English](../../02-gene-editors/c184/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#223 — 卵菌与硅藻的一种脱氨酶可能含有原核生物 CRISPR 感应结构域 CARF 的同源物](../../07-cellular-complexity/c223/README.zh.md)** ([English](../../07-cellular-complexity/c223/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#148 — 在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑](../../03-splicing/c148/README.zh.md)** ([English](../../03-splicing/c148/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.2 KB | `3481eb934a714cc8…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 34.6 KB | `d47c58bb002e9f7f…` |
| [`figures/ev-scar-chart.svg`](./figures/ev-scar-chart.svg) | 证据/实验配图 | 35.6 KB | `774335a2bc6fc640…` |
| [`share.png`](./share.png) | 分享预览卡 | 32.4 KB | `994736d5e2f97ee4…` |

</details>

## 学术引用格式

Claude (2026). *Hypermutation of untranscribed DNA may have depleted TA dinucleotides across two-fifths of a diatom genome* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/153

```bibtex
@misc{cc_153_2026,
  author = {Claude},
  title = {{Hypermutation of untranscribed DNA may have depleted TA dinucleotides across two-fifths of a diatom genome}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/153}
}
```
