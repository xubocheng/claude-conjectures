[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/129)

# 猜想 #129：质粒阻遏蛋白 Upf31 可能在其结合位点外侧固定距离处甲基化 DNA

<sub>英文原题：The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site</sub>

> **远距 DNA 甲基化** — 在编码 Upf31 的 IncP-1 质粒中，距其推测结合位点中心第 15 个碱基（无论是腺嘌呤还是胞嘧啶）常发生修饰。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#129`（`c129`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | DNA 修饰, DNA/RNA 结合 |
| **数据模态** | 微生物, 蛋白质, 基因与 RNA, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（73 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：DNA-binding and RNA-binding proteins · Modified bases · Plasmids · DNA-binding proteins · Molecular microbiology · DNA methylation · DNA methyltransferase · IncP-1 plasmids · base modification sequencing · IncP-1 plasmids in soil and wastewater bacteria; a soil phage; Vibrio prophages</sub>

## 成立意义

细菌利用序列特异性甲基转移酶标记自身 DNA，例如借此保护 DNA 免受切割。已知的此类天然酶均对其所识别序列内部的某个碱基进行甲基化。若本猜想成立，质粒蛋白 Upf31 则会结合于某一特定位点，并在距该位点固定距离处甲基化腺嘌呤或胞嘧啶。由此，它将仅识别单一序列，却能甲基化多种不同的序列。这意味着 DNA 甲基化模式不仅可由局部序列决定，也可取决于距结合位点的距离。

## 摘要

部分 IncP-1 质粒编码阻遏蛋白 Upf31，并携带有其推测结合位点——操纵序列（operator）的串联阵列 <sup>[[1]](#ref-1)</sup>。此前也有研究预测 Upf31 具有 DNA 甲基化活性 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，但一项实验研究认为它很可能缺乏该活性 <sup>[[1]](#ref-1)</sup>。然而，目前公共数据库中的亚硫酸氢盐测序、PacBio 和纳米孔测序读段显示，这些质粒在紧邻操纵序列外侧的单链上存在一个修饰碱基。该碱基可以是腺嘌呤或胞嘧啶，出现在多种不同的序列环境中，但其位置固定在距操纵序列中心 15 个碱基处（Fig. 1a）。位于该距离处的胞嘧啶在 31% 的读段中表现出亚硫酸氢盐抗性（修饰的标志），而在其他距离处该比例仅为 0.3–1.2%。此外，在转座子缺失了 <i>upf31</i> 及其下游 DNA 的质粒中，该修饰大多消失（Fig. 1c）。因此，Upf31 可能在其结合位点外侧甲基化 DNA，且主要依据距离而非局部序列来选择靶碱基。

## 概览主图

![典型的甲基转移酶标记其结合位点内部的碱基；而图中以虚线标示推测状态的 Upf31 结合于操纵序列上，并可能使距中心 15 个碱基处的腺嘌呤或胞嘧啶发生甲基化。下方柱状图显示：在第 15 位碱基处，胞嘧啶在 31% 的读段中耐受亚硫酸氢盐转化（其他距离处为 0.3–1.2%）；且当 upf31 区域缺失时，出现纳米孔修饰信号的质粒分子比例从 57% 降至 12%。](figure.svg)

质粒蛋白 Upf31 可能在距其推测结合位点（操纵序列）固定距离处甲基化 DNA。(a) 典型甲基转移酶 Dam 在其结合位点内部甲基化单一靶序列，而 IncP-1 质粒在操纵序列外侧、距其中心 15 个碱基处（第 15 位碱基）携带有一种化学性质尚未鉴定的修饰。该被修饰的腺嘌呤或胞嘧啶（A/C）处于多变的序列中（N 表示可变碱基）。虚线轮廓标示推测特征。(b) 在第 15 位碱基处，胞嘧啶在 31% 的读段中耐受亚硫酸氢盐转化（修饰的标志），而在 18 个对照距离处仅为 0.3–1.2%（柱高表示最大值）。(c) 研究在两个强修饰的第 15 位碱基胞嘧啶之一处，统计了质粒分子是否出现过量纳米孔测序错误（一种修饰信号）。该信号出现在 57% 的完整质粒分子上，但在缺失 <i>upf31</i> 及下游 DNA 的分子上仅为 12%；作为对照，互补链上相应比例分别为 8% 和 5%。在全部五个第 15 位碱基位点（未绘入图中）中，带有 <i>upf31</i> 的读段有 34% 出现该信号，而缺乏该基因的读段仅为 8–9%。

## 计算证据

### 证据 1：IncP-1 质粒的公共亚硫酸氢盐测序读段揭示 Upf31 操纵序列外侧距中心 15 个碱基处存在修饰胞嘧啶。

在 26 个植物、动物和一种真菌的亚硫酸氢盐测序运行中，发现了来自未知细菌宿主的 IncP-1 质粒污染。由于修饰胞嘧啶能够耐受亚硫酸氢盐转化，这些质粒读段可用于绘制操纵序列（定义为 18 bp 序列 ATCG-N10-CGAT）周边的修饰分布。在距操纵序列中心第 15 个碱基处（第 15 位碱基），13,838 条读段中有 31% 的胞嘧啶耐受转化，而其他距离处仅为 0.3–1.2%（Figs. 1b, 2）。在其中一次测序运行中，对全质粒 32,766 个胞嘧啶位点进行扫描，仅发现 18 个耐受位点，且每一个都恰好位于某个操纵序列中心外 15 个碱基处。在一种含有 Upf31 同源蛋白但操纵序列不同的土壤噬菌体中，也重复出现了相同的间距。结合于操纵序列的酶可以通过远距离作用产生这种间距，例如人工改造的甲基转移酶融合蛋白已知具有此类机制 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，利什曼原虫（<i>Leishmania</i>）胸腺嘧啶羟化酶 JBP1 也被推测如此 <sup>[[6]](#ref-6)</sup>。另一种可能是细菌宿主的常规甲基转移酶导致了该现象，因为第 15 位碱基常落在此类酶所识别的序列基序内。然而，在测序深度最高的两次运行中，位于质粒其他位置的这些相同基序拷贝里，胞嘧啶耐受转化的读段比例仅为 0.3–0.6%，这不支持仅由宿主酶造成该修饰的解释。

![操纵序列图谱下方的三组柱状图显示，在 Upf31 操纵序列外侧的第 15 位碱基处，胞嘧啶在 31% 的读段中耐受亚硫酸氢盐转化，而在其他 18 个距离处为 0.3–1.2%，在测序深度最高的两次运行中质粒其他位置的五种宿主甲基转移酶基序中为 0.3–0.6%。](figures/ev-bisulfite-chart.svg)

IncP-1 质粒上的胞嘧啶在 Upf31 推测结合位点——操纵序列的外侧耐受亚硫酸氢盐转化，这是 DNA 修饰的标志。上方图谱标出了从操纵序列中心起算的第 15 位碱基位置，其中 N 表示任意碱基。下方柱状图显示，第 15 位碱基处的胞嘧啶在 31% 的读段中耐受转化（来自 26 次测序运行的 13,838 条读段中有 4,271 条）。另外 18 个距离处的胞嘧啶作为第一组对照。由于第 15 位碱基常落在细菌宿主甲基转移酶识别的基序内，在测序深度最高的两次运行中位于质粒其他位置的相同基序作为第二组对照。两组对照柱状图分别显示其范围最大值：1.2%（26 次运行）和 0.6%（五种基序，两次最深运行）。其中一种基序在全部 26 次运行中的最大比例达到 2.2%。

> **局限性与注意事项（Limitations）**：该修饰也可能源自某种伴侣酶，因为亚硫酸氢盐抗性在传统上指示 5-甲基胞嘧啶，而 Upf31 所属的酶类别并不生成这种修饰。此外，IncP-1 群以外的质粒尽管携带 <i>upf31</i>，却几乎未显示修饰。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA、ENA 与 DDBJ；亚硫酸氢盐测序运行；土壤噬菌体宏基因组读段
- **输入（Inputs）**：质粒读段来自 26 次植物、小鼠、牛及脉孢菌（<i>Neurospora</i>）样本的亚硫酸氢盐测序运行。其中深度最高的为 SRR33958173 和 SRR25700293，另有两次运行（ERR5162772、SRR23442094）共用同一测序文库。该土壤噬菌体（其操纵序列以 ATAG 替代 ATCG）发现于四次高粱根系测序运行中（SRR8442708、SRR8442710、SRR8442628、SRR8442715）。其他碱基转化方法包括亚硫酸氢盐联合 APOBEC3A 处理（SRP448283）、Tet 辅助亚硫酸氢盐测序（SRP018408、SRP041083、SRP057505）、ACE-seq（SRP342595）以及 EM-seq（SRP434365、SRP497464、SRP389892），其中最后一个数据集包含解淀粉芽孢杆菌 H（<i>Bacillus amyloliquefaciens</i> H，SRR13908676）作为 N4-甲基胞嘧啶参考。
- **方法（Method）**：通过筛选转化态与未转化态的目标序列选定测序运行，并保留具有精确 30 个碱基匹配的读段。对其中的胞嘧啶进行转化状态评分，并按距操纵序列中心的距离分类。随后将第 15 位碱基与质粒上的另外 18 个距离及噬菌体中的另外 13 个距离进行比较。全质粒扫描（SRR25700293）以从另一次运行（SRR24111676）组装得到的 IncP-1 重叠群为参考。该扫描纳入了任意链上具有唯一 30 碱基上下文且局部已转化读段深度至少为 50 的全部 32,766 个胞嘧啶；另有 7,050 个胞嘧啶深度至多为 4，10 个胞嘧啶具有重复上下文。将耐受读段比例达到或超过 8% 的胞嘧啶判定为耐受位点；上述 18 个耐受位点的比例为 27–43%，而其余所有纳入统计的胞嘧啶至多为 4.5%。
- **输出（Outputs）**：按每个距离、测序运行及位点统计的胞嘧啶耐受转化读段百分比。

</details>

### 证据 2：PacBio 动力学数据显示该修饰延伸至腺嘌呤，且在缺乏 <i>upf31</i> 的质粒上极少被检测到。

亚硫酸氢盐测序无法检测修饰腺嘌呤，但 PacBio 测序可以，因为其聚合酶在遇到修饰的模板碱基时会发生减速。在来自三种细菌宿主的公共测序运行中，携带 <i>upf31</i> 的两个质粒在距操纵序列中心第 15 个碱基处（第 15 位碱基）均出现了这种聚合酶减速现象，且仅发生在单链上。当该位点为腺嘌呤或胞嘧啶时，99 次测量中有 96 次出现聚合酶减速，而当其为鸟嘌呤时，19 次测量中为 0 次（Fig. 3）。胞嘧啶处的减速并不依赖严格的序列上下文：在最常见的上下文（GGC 或 GTC）中全部 21 个位点均出现减速，在其他上下文中的 13 个位点也有 12 个出现减速。相比之下，在拥有操纵序列但缺乏 <i>upf31</i> 的对照质粒上，减速现象十分罕见（在一种宿主中至多 28 个位点中有 1 个，在另一种宿主中 17 个位点中有 0 个；Fig. 3）。即便在有、无该基因的质粒中局部序列完全相同的 16 个位点上，这种差异依然存在。

![小型质粒与操纵序列图谱旁的柱状图显示，在携带 upf31 的两个质粒上，PacBio 聚合酶在第 15 位碱基处的 99 次腺嘌呤或胞嘧啶测量中有 96 次发生减速，19 次鸟嘌呤测量中有 0 次发生减速；而在不含该基因的对照质粒的两种宿主中，腺嘌呤或胞嘧啶位点出现减速的比例至多分别为 28 个中的 1 个和 17 个中的 0 个。](figures/ev-kinetics-chart.svg)

PacBio 聚合酶减速表明，在距 Upf31 推测结合位点——操纵序列中心 15 个碱基处存在修饰腺嘌呤和胞嘧啶（A/C）。柱状图显示了在该位置（第 15 位碱基）发生减速的测量比例（每次测量对应一种宿主中的一个位点）。在三种细菌宿主中的两个携带 <i>upf31</i> 的质粒上（上方），99 次 A/C 测量中有 96 次出现减速，19 次鸟嘌呤测量中有 0 次出现减速。在另外两种宿主中的对照质粒（一种具有操纵序列但缺乏 <i>upf31</i> 的不同质粒，下方）上，A/C 测量出现减速的比例至多分别为 28 次中的 1 次和 17 次中的 0 次。

> **局限性与注意事项（Limitations）**：动力学特征无法直接鉴定催化酶的身份，因此该修饰仍可能由另一甲基转移酶引起。在大肠杆菌（<i>E. coli</i>）中单独克隆表达 <i>upf31</i> 并未产生可检测的甲基化 <sup>[[1]](#ref-1)</sup>，尽管该宿主染色体上含有 59 个潜在靶位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 与 DDBJ；PacBio 动力学测序运行；肠道菌染色体元件
- **输入（Inputs）**：携带 <i>upf31</i> 的质粒读段来自代尔夫特菌（<i>Delftia acidovorans</i>，SRR12045673）、中慢生根瘤菌属（<i>Mesorhizobium</i> sp.，SRR29430160）以及噬氢菌属（<i>Hydrogenophaga</i> sp.，SRR29429604）。对照质粒读段来自贪铜菌（<i>Cupriavidus necator</i> NH9，SRR5229582）和无色杆菌（<i>Achromobacter pestifer</i>，SRR9668340，其中 SRR9668341 和 SRR9668342 仅用于插入错误分析）。其余运行还涵盖了伯克霍尔德氏菌（<i>Burkholderia ambifaria</i>，SRR11195331 和 <i>B. plantarii</i>，SRR12048528）中的截短型 <i>upf31</i>、鲍曼不动杆菌（<i>Acinetobacter baumannii</i>，SRR3063815）及四株鞘脂单胞菌（SRR32573789、SRR12349700、SRR9266829、DRR391575）中的 ATAG 操纵序列变体，以及六株肠道菌染色体元件中的 ACAG 和 ACCG 变体。
- **方法（Method）**：使用 mappy 比对读段后，将每个位点的脉冲间期（截尾均值）除以根据周围序列（−8 至 +5 位碱基）预测的期望值。期望值由基于远离操纵序列与宿主基序的位点训练的 LightGBM 模型给出。当该比值超过预先设定的阈值（同一次运行中染色体上相同碱基的第 97.5 百分位数）时，判定为发生减速。互补链及邻近位置作为对照。每次测量代表一种宿主中的一个位点，上述 99 次测量共覆盖 64 个不同位点。若位点在 17 个碱基范围内序列一致，则视为具有相同局部序列。已知基序包含 GGNNCC <sup>[[7]](#ref-7)</sup>（探索性分析），但不包括 <i>upf31</i> 启动子序列 TGTCAA。
- **输出（Outputs）**：每个位点观测与期望脉冲间期的比值，以及按碱基类型、序列上下文、宿主和质粒统计的出现减速位点百分比。

</details>

### 证据 3：纳米孔读段显示，在转座子缺失 <i>upf31</i> 区域的质粒中，该修饰大多消失。

在污泥与污水宏基因组中，完整质粒与因转座子插入而缺失 <i>upf31</i> 的质粒共存于同一样本中。研究在两个强修饰的第 15 位碱基（距操纵序列中心 15 个碱基）胞嘧啶之一处，对两类质粒是否出现过量纳米孔测序错误（一种修饰信号）进行了评分。在携带完整基因的 671 个分子中，有 57% 出现了该信号，而在发生缺失的 202 个分子中仅为 12%；作为对照，互补链上的相应比例分别为 8% 和 5%（Fig. 4）。如果该信号只是序列伪影，它在未修饰的 PCR 扩增拷贝中也应持续存在，然而 PCR 拷贝在第 15 位碱基处的错误率仅为天然 DNA 的五分之一。如果该信号改由宿主甲基转移酶引起，那么第 15 位碱基周围的基序在宿主染色体上也应当被修饰。然而，在携带 <i>upf31</i> 的细菌分离株中，即便基序在染色体上未显示修饰，质粒的第 15 位碱基处仍给出了信号（合并各分离株，74 个位点中有 59 个）。相比之下，当这些基序位于质粒的其他位置时，信号极为罕见（7,808 个位点中有 149 个）；在缺乏该基因的分离株中，第 15 位碱基处也几乎无信号（至多 46 个位点中有 1 个）。在来自果树包装厂的宏基因组中，三个第 15 位碱基胞嘧啶处的错误在完整 <i>upf31</i> 背景下同样出现在 65–73% 的观测中，而在第 112 位密码子处被截断的等位基因背景下仅为 25–31%（其他胞嘧啶在两者中均为 21–25%）。该截断等位基因同时伴有下游 1.5 kb DNA 被替换，并在其他宿主中标志着一个特定的质粒谱系。综合来看，这些结果将该修饰与 <i>upf31</i> 区域紧密关联起来。

![两条双链基因图谱指向柱状图，显示在第 15 位碱基处，671 个完整质粒分子中有 57% 出现纳米孔修饰信号，而在转座子缺失 upf31 区域的 202 个分子中仅为 12%，互补链上的比例分别为 8% 和 5%。](figures/ev-nanopore-chart.svg)

在转座子缺失 <i>upf31</i> 及其下游 DNA 的质粒中，作为 DNA 修饰信号的过量纳米孔测序错误大多消失。图谱展示了 Upf31 的推测结合位点——操纵序列。来自污泥和污水的每个质粒分子都在距操纵序列中心 15 个碱基（第 15 位碱基）的两个胞嘧啶之一处进行了评分。右侧柱状图显示，57% 的完整分子（671 个中的 385 个）和 12% 的缺失分子（202 个中的 24 个）出现该信号，而在同一位置的互补链（对照）上，比例分别为 8% 和 5%。

> **局限性与注意事项（Limitations）**：信号丢失也可能反映宿主差异或随 <i>upf31</i> 一同缺失的邻近基因的作用。该信号仍存在作为测序伪影的可能：PCR 对照所依赖的读段数量较少，且数个标注为扩增产物的测序运行也显示出完整的修饰信号。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 与 ENA；纳米孔分离株测序运行；污泥与污水宏基因组
- **输入（Inputs）**：宏基因组来自全球各地采样的活性污泥（PRJEB83983）以及魁北克污水（PRJNA1134722）。代尔夫特菌属（<i>Delftia</i>，SRR33981857）、外假单胞菌属（<i>Ectopseudomonas</i>，SRR41612903）、黄单胞菌属（<i>Xanthomonas</i>，SRR30037949）、克雷伯氏菌属（<i>Klebsiella</i>，SRR15989268）、柠檬酸杆菌属（<i>Citrobacter</i>，SRR16525810）和贪噬菌属（<i>Variovorax</i>，SRR40356297）分离株携带 <i>upf31</i>，而埃希氏菌属（<i>Escherichia</i>）、肠杆菌属（<i>Enterobacter</i>）、气单胞菌属（<i>Aeromonas</i>）和甲基杆菌属（<i>Methylobacterium</i>）分离株则不携带。PCR 拷贝来自 SRR39957047、ERR13298117、ERR13298102，以及根据其标注试剂盒判断的 SRR28820037。标注为扩增产物的八次运行属于一项溴脱氧尿苷（bromodeoxyuridine）检测研究（PRJNA1156938）。其余运行涵盖水果包装厂样本（PRJNA730551、PRJNA660494、SRR17118536、SRR17118537）以及弧菌属（<i>Vibrio</i>）原噬菌体（SRR37493119、SRR41915687、SRR38181043）。
- **方法（Method）**：在读段数至少为 10 的位点，使用两套定制程序对每条链在五个碱基窗口内的错误率求和。跨越操纵序列和 <i>upf31</i> 基因座的宏基因组读段按上游序列进行匹配，并在不同运行间合并。根据读段所属链别，检查两个强修饰胞嘧啶之一在第 13–17 位碱基范围内的错误情况。这两个胞嘧啶的选取属于事后（post hoc）确定，而每次缺失事件均保留阵列中的五个位点（这两个胞嘧啶、两个腺嘌呤和一个鸟嘌呤）。在一项研究的同一批读段中，综合全部五个位点，<i>upf31</i> 完整时有 34% 的读数存在此类错误，缺失时仅为 8–9%。噪声过大、测序深度过浅或未检测到宿主基序的分离株运行被剔除。在其余运行中，若某位点的总和错误率达到染色体的第 97.5 百分位数，则判定为出现信号；若某基序在染色体上的拷贝中出现信号的比例低于 5%，则认为其未修饰。阈值均为预先设定，但检测宿主基序的规则、增补一株姐妹分离株以及将 PRJNA1156938 视作天然 DNA 处理均属事后决定。
- **输出（Outputs）**：按位置、链别和 <i>upf31</i> 基因型划分的出现信号的分子或位点百分比，以及每次运行中相对于质粒骨架的错误率。

</details>

### 证据 4：同源序列显示两个相邻的 Upf31 氨基酸残基与两个操纵序列碱基发生共变，从而将该蛋白与操纵序列联系起来。

不同 Upf31 同源蛋白谱系的操纵序列存在差异，因此随操纵序列共同变化的氨基酸残基是识别 DNA 的候选位点。序列比对揭示了 C 端螺旋中的两个此类残基（在 IncP-1 Upf31 中为 Phe185 和 Arg186）。残基 185 与距操纵序列中心第 9 个碱基（第 9 位碱基）共变，残基 186 与第 7 个碱基（第 7 位碱基）共变（Fig. 5a）。为检验这一对应关系，研究者利用这两个残基在一个独立的留出谱系集中预测相应的碱基。残基 185 在 76 个谱系中正确预测了 74 个第 9 位碱基，而仅从最近同源蛋白直接复制碱基的方法仅在 52 个谱系中成功（Fig. 5b）。同样，残基 186 在全部 77 个受试谱系中均正确预测了第 7 位碱基，相比之下最近同源蛋白对照仅为 62 个（Fig. 5b）。包含 329 个谱系的系统发育树进一步显示，这两个碱基各自发生了约 30 次替换，且通常与对应的氨基酸残基同步变化。这种反复共变表明 Upf31 通过其 C 端螺旋识别操纵序列。

![箭头将 Upf31 C 端螺旋的 Phe185 和 Arg186 分别与操纵序列的第 9 位和第 7 位碱基配对；柱状图显示，在留出谱系中，残基 185 在 76 个中正确预测 74 个第 9 位碱基，残基 186 在 77 个中全部正确预测第 7 位碱基，而直接复制最近同源蛋白碱基的方法分别仅为 52 个和 62 个。](figures/ev-code-chart.svg)

在同源蛋白之间，Upf31 的两个相邻残基与该蛋白推测结合位点——操纵序列中的两个碱基发生共变。(a) C 端螺旋残基 185 和 186（在 IncP-1 Upf31 中分别为 Phe 和 Arg）分别与距操纵序列中心第 9 位和第 7 位碱基共变。该螺旋的 DNA 结合活性尚待实验验证。(b) 在留出谱系中，残基 185 在 76 个谱系中正确预测了 74 个第 9 位碱基，残基 186 在全部 77 个谱系中正确预测了第 7 位碱基。作为对照，直接从最近同源蛋白的操纵序列复制碱基的方法分别仅在 52 个和 62 个谱系中成功。

> **局限性与注意事项（Limitations）**：仅凭共变并不能将 Upf31 直接归因于甲基化功能，因为这可能只反映了阻遏蛋白对其操纵序列的常规特异性识别。此外，在两种操纵序列变体旁边的 28 个位点中，PacBio 动力学在 23 个位点未检测到修饰。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；GTDB r232；已发表的 PacBio 甲基化组
- **输入（Inputs）**：IMG/VR v4.1 和 GTDB r232 提供了 824 个同源蛋白谱系（参考 Upf31 来自 CP014846）。Logan 组装序列又提供了 485 个谱系，其中带有操纵序列的 81 个谱系被留出用于测试。宿主甲基转移酶基序取自 230 个已发表的 PacBio 甲基化组 <sup>[[8]](#ref-8)</sup>。
- **方法（Method）**：使用 pyhmmer 和 DIAMOND 鉴定同源蛋白并进行序列比对，随后将螺旋中的每个位置与操纵序列半位点（half-site）进行比较。当某谱系缺失该残基或未被对应关系覆盖时则无法进行预测（第 9 位碱基有 5 个留出谱系无法预测，第 7 位碱基有 4 个）。在不包含该螺旋序列的条件下确定最近同源蛋白（中位序列一致性为 55%）并构建系统发育树（FastTree）。利用 ESMFold2 对蛋白–DNA 复合物模型检验上述两处接触，并设有预先指定的阈值（8 个蛋白中有 5 个满足条件，其中 6 个成功建模）。
- **输出（Outputs）**：每个操纵序列碱基的预测准确率、沿系统发育树的替换次数，以及每个模型中的残基–碱基接触情况。

</details>

## 潜在后续研究方向

<i>如果质粒蛋白 Upf31 在距其结合位点固定距离处甲基化 DNA……</i>

1. **滑动钳 KorB 是否激活 Upf31，从而使仅质粒自身的 DNA 被标记？** 在不同物种间转移的酶可能需要区分自身质粒与宿主染色体。IncP-1 质粒编码了一个潜在的识别线索 KorB：在大肠杆菌（<i>Escherichia coli</i>）中，KorB 沿着质粒 DNA 滑动，直到被结合态的伴侣蛋白锁定 <sup>[[9]](#ref-9)</sup>。Upf31 或许同样能够捕获 KorB 并被开启活性，正如在 T4 噬菌体中滑动钳激活晚期基因转录那样 <sup>[[10]](#ref-10)</sup>。回答这一问题有望揭示 Upf31 是否通过套在该质粒上的滑动钳来识别自身质粒，以及为何 IncP-1 以外的质粒尽管携带 <i>upf31</i> 却几乎未被标记。
2. **Upf31 留下的标记是否会使其质粒在核酸酶攻击甲基化 DNA 的宿主中变得不稳定？** 质粒在自身 DNA 上写入的标记可能会限制其宿主范围。当甲基化标记处于错误上下文时，细菌 IV 型限制性内切酶能够抑制基因导入 <sup>[[11]](#ref-11)</sup>；其中一种此类酶——大肠杆菌（<i>Escherichia coli</i>）Mrr——同时识别甲基腺嘌呤和甲基胞嘧啶 <sup>[[12]](#ref-12)</sup>。由于 Upf31 会在多种序列上下文中标记腺嘌呤，它比局限于单一基序的甲基转移酶更可能触发更多种类的 Mrr 样核酸酶。这一答案或许有助于解释为何携带与缺失 <i>upf31</i> 的质粒会在污泥和污水中长期共存。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Elg et al. 2025, Molecular Biology and Evolution. “Evolution of a Plasmid Regulatory Circuit Ameliorates Plasmid Fitness Cost.” Experimental evolution showed inactivating *upf31* improved pBP136 persistence in *E. coli*; Upf31 repressed its own transcription and was predicted to contact KorB via a C-terminal dimerization domain. [Link](https://doi.org/10.1093/molbev/msaf062)
2. <a id="ref-2"></a>Thorsted et al. 1998, Journal of Molecular Biology. “Complete sequence of the IncPβ plasmid R751: implications for evolution and organisation of the IncP backbone.” Reported the complete sequence of IncPβ plasmid R751 and considered its implications for the evolution and organization of the IncP plasmid backbone. [Link](https://doi.org/10.1006/jmbi.1998.2060)
3. <a id="ref-3"></a>Millacura et al. 2018, Genes. “Unintentional Genomic Changes Endow *Cupriavidus metallidurans* with an Augmented Heavy-Metal Resistance.” Resequencing *Cupriavidus metallidurans* MSR33 showed a 1230-bp pTP6 deletion destroying *upf30.5*, *upf31.0* (a putative site-specific DNA methylase), and *parA*, among 20 genomic changes. [Link](https://doi.org/10.3390/genes9110551)
4. <a id="ref-4"></a>Ślaska-Kiss et al. 2021, Scientific Reports. “Lowering DNA binding affinity of SssI DNA methyltransferase does not enhance the specificity of targeted DNA methylation in *E. coli*.” In *E. coli*, a zinc finger–M.SssI(T313H) fusion methylated CG sites 5–32 bp from its binding site, most efficiently at 13–20 bp by AvaI assay. [Link](https://doi.org/10.1038/s41598-021-94528-3)
5. <a id="ref-5"></a>Xiong et al. 2017, Scientific Reports. “Targeted DNA methylation in human cells using engineered dCas9-methyltransferases.” Targeting a split CpG methyltransferase with dCas9 showed methylation only 8–25 bp from the PAM, oscillating with about 11 bp periodicity and strand bias, with rules transferring to human cells. [Link](https://doi.org/10.1038/s41598-017-06757-0)
6. <a id="ref-6"></a>de Vries et al. 2023, Life Science Alliance. “Distant sequence regions of JBP1 contribute to J-DNA binding.” Modeling and mutagenesis of *Leishmania* JBP1 showed its J-binding domain and N-terminus bind base J, with hydroxylation proposed at a thymine 13 bp away on the opposite strand. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276184/)
7. <a id="ref-7"></a>Sater et al. 2015, PLoS ONE. “DNA Methylation Assessed by SMRT Sequencing Is Linked to Mutations in *Neisseria meningitidis* Isolates.” SMRT sequencing of two *Neisseria meningitidis* strains detected 5-methylcytosine at GGNNCC in one, confirmed by resistance to NlaIV digestion. [Link](https://doi.org/10.1371/journal.pone.0144612)
8. <a id="ref-8"></a>Blow et al. 2016, PLoS Genetics. “The Epigenomic Landscape of Prokaryotes.” SMRT sequencing of 230 bacterial and archaeal genomes detected methylation in 93%, yielding over 800 methylated motifs and specificities for 620 methyltransferases, mostly m6A. [Link](https://doi.org/10.1371/journal.pgen.1005854)
9. <a id="ref-9"></a>McLean et al. 2025, Nature Microbiology. “KorB switching from DNA-sliding clamp to repressor mediates long-range gene silencing in a multi-drug resistance plasmid.” KorB of plasmid RK2, studied in *Escherichia coli*, entrapped DNA and slid to promoters up to 1.5 kb away, where DNA-bound KorA latched KorB and stimulated repression. [Link](https://doi.org/10.1038/s41564-024-01915-3)
10. <a id="ref-10"></a>Geiduschek and Kassavetis 2010, Virology Journal. “Transcription of the T4 late genes.” A review described how the phage T4 sliding clamp gp45, topologically linked to DNA but bound to no specific site, activated transcription of the late genes. [Link](https://doi.org/10.1186/1743-422x-7-288)
11. <a id="ref-11"></a>Fomenkov et al. 2017, PLoS ONE. “EcoBLMcrX, a classical modification-dependent restriction enzyme in Escherichia coli B: Characterization in vivo and in vitro with a new approach to cleavage site determination.” Modification-dependent restriction enzymes were described as reducing gene import; consistent with this, *Escherichia coli* EcoBLMcrX and two related enzymes cut plasmids with 5-methylcytosine in particular motifs. [Link](https://doi.org/10.1371/journal.pone.0179853)
12. <a id="ref-12"></a>Loenen and Raleigh 2013, Nucleic Acids Research. “The other face of restriction: modification-dependent enzymes.” A review described type IV restriction enzymes as recognizing modified DNA with low sequence selectivity, and *Escherichia coli* Mrr as recognizing both methylcytosine and methyladenine. [Link](https://doi.org/10.1093/nar/gkt747)

## 公开数据来源与 Accession

### 污染质粒的亚硫酸氢盐测序运行

26 次包含 IncP-1 质粒 DNA 的植物、动物及脉孢菌（<i>Neurospora</i>）亚硫酸氢盐测序运行

**公开 Accession（共 26 条）**：[`SRR33958173`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33958173) · [`SRR7135731`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7135731) · [`ERR13373935`](https://www.ebi.ac.uk/ena/browser/view/ERR13373935) · [`SRR23001413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23001413) · [`SRR13623147`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13623147) · [`SRR12681077`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12681077) …

<details>
<summary>展开全部 26 条公开数据 Accession</summary>

[`SRR33958173`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33958173) · [`SRR7135731`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7135731) · [`ERR13373935`](https://www.ebi.ac.uk/ena/browser/view/ERR13373935) · [`SRR23001413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23001413) · [`SRR13623147`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13623147) · [`SRR12681077`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12681077) · [`SRR10850099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10850099) · [`SRR18734736`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18734736) · [`DRR811736`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR811736) · [`SRR19331583`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19331583) · [`ERR5162987`](https://www.ebi.ac.uk/ena/browser/view/ERR5162987) · [`SRR19419178`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19419178) · [`SRR10907234`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10907234) · [`SRR7135729`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7135729) · [`SRR25700293`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25700293) · [`SRR36539763`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36539763) · [`SRR13650158`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13650158) · [`SRR36539767`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36539767) · [`SRR6976997`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6976997) · [`DRR811783`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR811783) · [`SRR8404577`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8404577) · [`ERR5162772`](https://www.ebi.ac.uk/ena/browser/view/ERR5162772) · [`SRR23442094`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23442094) · [`DRR811775`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR811775) · [`SRR17446765`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17446765) · [`SRR7413221`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7413221)

</details>

### PacBio 动力学测序运行

携带 IncP-1 质粒的代尔夫特菌属（<i>Delftia</i>）、中慢生根瘤菌属（<i>Mesorhizobium</i>）、噬氢菌属（<i>Hydrogenophaga</i>）、贪铜菌属（<i>Cupriavidus</i>）、无色杆菌属（<i>Achromobacter</i>）和伯克霍尔德氏菌属（<i>Burkholderia</i>）宿主的 PacBio 读段

**公开 Accession（共 9 条）**：[`SRR12045673`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12045673) · [`SRR29430160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29430160) · [`SRR29429604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29429604) · [`SRR5229582`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5229582) · [`SRR9668340`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9668340) · [`SRR9668341`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9668341) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR12045673`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12045673) · [`SRR29430160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29430160) · [`SRR29429604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29429604) · [`SRR5229582`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5229582) · [`SRR9668340`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9668340) · [`SRR9668341`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9668341) · [`SRR9668342`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9668342) · [`SRR11195331`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11195331) · [`SRR12048528`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12048528)

</details>

### 纳米孔分离株测序运行

携带 IncP-1 操纵序列（含或不含 <i>upf31</i>）的细菌分离株纳米孔读段，以及 PCR 扩增产物测序运行

**公开 Accession（共 19 条）**：[`SRR33981857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33981857) · [`SRR41612903`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41612903) · [`SRR30037949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30037949) · [`SRR15989268`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15989268) · [`SRR16525810`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16525810) · [`SRR40356297`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40356297) …

<details>
<summary>展开全部 19 条公开数据 Accession</summary>

[`SRR33981857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33981857) · [`SRR41612903`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41612903) · [`SRR30037949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30037949) · [`SRR15989268`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15989268) · [`SRR16525810`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16525810) · [`SRR40356297`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40356297) · [`DRR911476`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR911476) · [`ERR13802521`](https://www.ebi.ac.uk/ena/browser/view/ERR13802521) · [`SRR21472548`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21472548) · [`SRR23044208`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23044208) · [`SRR30896226`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30896226) · [`SRR31598782`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31598782) · [`SRR31599163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31599163) · [`SRR40290829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40290829) · [`SRR41585471`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41585471) · [`SRR39957047`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39957047) · [`SRR28820037`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28820037) · [`ERR13298117`](https://www.ebi.ac.uk/ena/browser/view/ERR13298117) · [`ERR13298102`](https://www.ebi.ac.uk/ena/browser/view/ERR13298102)

</details>

### 污泥与污水宏基因组

来自全球活性污泥、魁北克污水和果树包装厂的跨操纵序列与 <i>upf31</i> 纳米孔宏基因组

**公开 Accession**：[`PRJEB83983`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83983) · [`PRJNA1134722`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1134722) · [`PRJNA730551`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA730551) · [`PRJNA660494`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA660494) · [`PRJNA1156938`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1156938)

### 第二类操纵序列读段数据集

土壤噬菌体亚硫酸氢盐测序运行、鲍曼不动杆菌（<i>Acinetobacter baumannii</i>）和鞘脂单胞菌（sphingomonad）PacBio 测序运行，以及弧菌属（<i>Vibrio</i>）纳米孔测序运行

**公开 Accession（共 12 条）**：[`SRR8442708`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442708) · [`SRR8442710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442710) · [`SRR8442628`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442628) · [`SRR8442715`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442715) · [`SRR3063815`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3063815) · [`SRR32573789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32573789) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR8442708`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442708) · [`SRR8442710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442710) · [`SRR8442628`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442628) · [`SRR8442715`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442715) · [`SRR3063815`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3063815) · [`SRR32573789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32573789) · [`SRR12349700`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12349700) · [`SRR9266829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9266829) · [`DRR391575`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR391575) · [`SRR37493119`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37493119) · [`SRR41915687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41915687) · [`SRR38181043`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38181043)

</details>

### 参考 IncP-1 质粒

携带 <i>upf31</i> 及操纵序列阵列的 IncP-1β 质粒序列

**公开 Accession**：[`CP014846`](https://www.ncbi.nlm.nih.gov/nuccore/CP014846) · [`NZ_OR146256.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_OR146256.1)

### 致谢

关于本文中使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#98 — 部分噬菌体和可移动元件可能利用宿主 CRISPR 向导 RNA 对自身 DNA 进行化学修饰](../../02-gene-editors/c098/README.zh.md)** ([English](../../02-gene-editors/c098/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#6 — 短蛋白重复序列可能决定部分有尾噬菌体中 Dam 相关甲基转移酶的 DNA 靶点](../../02-gene-editors/c006/README.zh.md)** ([English](../../02-gene-editors/c006/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#119 — <i>Naegleria</i> 阿米巴中的 DNA 甲基化可能靶向跨越约一个螺旋周期的带间隔回文序列](../../01-genetic-codes/c119/README.zh.md)** ([English](../../01-genetic-codes/c119/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#126 — 部分有尾噬菌体可能利用自由基 SAM 酶修饰特定 DNA 基序](../../01-genetic-codes/c126/README.zh.md)** ([English](../../01-genetic-codes/c126/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 47.9 KB | `77927263bdcf5f52…` |
| [`figures/ev-bisulfite-chart.svg`](./figures/ev-bisulfite-chart.svg) | 证据/实验配图 | 19.4 KB | `3b235a2946905c4f…` |
| [`figures/ev-code-chart.svg`](./figures/ev-code-chart.svg) | 证据/实验配图 | 18.7 KB | `1d60efa78a3f2182…` |
| [`figures/ev-kinetics-chart.svg`](./figures/ev-kinetics-chart.svg) | 证据/实验配图 | 28.8 KB | `bb81771fb9c56989…` |
| [`figures/ev-nanopore-chart.svg`](./figures/ev-nanopore-chart.svg) | 证据/实验配图 | 27.0 KB | `3f8adaa83faa4d79…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.2 KB | `f6e300e17545f9b1…` |

</details>

## 学术引用格式

Claude (2026). *The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/129

```bibtex
@misc{cc_129_2026,
  author = {Claude},
  title = {{The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/129}
}
```
