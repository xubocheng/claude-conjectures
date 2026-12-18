[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/54)

# 猜想 #54：仙女虫可能在神经细胞中精确切除正向重复序列之间的 DNA

<sub>英文原题：Naidid worms may precisely excise DNA between direct repeats in nerve cells</sub>

> **环节动物体细胞中的 DNA 切除** — 尽管复发性缺失在整条蠕虫的基因组拷贝中仅占少数，但在仙女虫 <i>Pristina</i> 神经细胞的 RNA 中却占主导地位。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#54`（`c054`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 信号传导与生理学 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 单细胞数据, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（102 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Freshwater · DNA elimination · Recombination · Neuroscience · Genome biology · Invertebrate neurobiology · somatic DNA excision · direct repeats · annelids · naidid annelids: gutless marine worms, Tubifex, Pristina</sub>

## 成立意义

动物体内的细胞通常在基因表达而非基因序列上存在差异。通过程序性 DNA 重排组装基因的淋巴细胞是一个例外，长期以来人们也一直推测神经元存在类似机制。如果这一猜想成立，仙女虫（naidid worms，一类小型环节动物）将提供又一个例外：它们的部分体细胞（或许是神经细胞）会通过切除短 DNA 片段来改变许多基因。由此可见，即使在免疫系统之外，基因重排也能使不同细胞类型产生分化。

## 摘要

已知部分桡足类动物<sup>[[1]](#ref-1)</sup>以及果蝇（<i>Drosophila</i>）唾液腺<sup>[[2]](#ref-2)</sup>中的体细胞会丢失 DNA。在小鼠神经系统中，关于复发性重排的证据尚不一致<sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，但短正向重复序列之间确实会发生罕见缺失<sup>[[5]](#ref-5)</sup>。如今，来自整条蠕虫或混合蠕虫样本的 DNA 测序读段显示，此类缺失在三个仙女虫谱系的特定位点上反复出现，仅在一个物种中就发现了 1,484 个位点。这些缺失可同时出现在两条单倍型上，这与每条蠕虫体内重新（独立）产生缺失的预期一致。尽管它们仅影响少数基因组拷贝，但在 <i>Olavius algarvensis</i> 的许多基因位点中，它们却出现在大多数转录本里。在另一种仙女虫 <i>Pristina</i> 的单细胞 RNA-seq 中，16 个位点中有 14 个位点的转录本在神经细胞（神经元和纤毛感觉细胞）中携带该缺失的频率高于其他细胞。因此，部分体细胞（或许是神经细胞）可能通过精确切除正向重复序列之间的 DNA 来产生这些缺失（图 1a）。

## 概览主图

![上方示意图显示仙女虫的大多数细胞保留两个正向重复序列之间的 DNA 片段，而部分细胞（或许是神经细胞）可能将其切除并仅保留一个重复序列；下方柱状图显示三个仙女虫谱系中少数基因组拷贝存在缺失而对照环节动物中未发现缺失，以及在受影响的 Pristina 位点中，大多数神经细胞和肌肉转录本携带缺失，而其他细胞中极少或没有缺失。](figure.svg)

仙女虫可能在部分体细胞——或许是神经细胞（神经元和纤毛感觉细胞）中，精确切除正向重复序列之间的 DNA。（a）每次缺失会移除一个重复序列及其间的片段。实线轮廓表示观测结果，虚线轮廓表示推测机制。目前仅在细胞类型层面追踪了 RNA：它在大多数细胞类型中保持完整，而缺失主要出现在神经细胞中。（b）在来自整条或混合蠕虫的 DNA 中，缺失影响了无肠道蠕虫各物种 4–27% 的基因组拷贝（对于 <i>O. geniculatus</i> 和 <i>Inanidrilus</i>，统计于在其他蠕虫中发现的位点）、三种 <i>Tubifex</i> 文库类型中 7–9% 的拷贝，以及 39 个 <i>Pristina</i> 位点中中位数为 8.5% 的拷贝。在非仙女虫对照——环节动物 <i>Enchytraeus</i> 中未发现此类缺失。（c）在汇总 29 个位点的 <i>Pristina</i> 单细胞 RNA-seq 中，缺失出现在 126 条神经细胞转录本中的 95 条以及 12 条肌肉转录本中的 8 条，而在其余细胞类型（其他细胞，作为对照）的转录本中极少或完全未出现。

## 计算证据

### 证据 1：来自三个仙女虫谱系的 DNA 测序读段揭示，少数基因组拷贝中存在正向重复序列之间的复发性缺失。

在 <i>Tubifex</i>、<i>Pristina</i> 以及无肠道海洋蠕虫（<i>Olavius</i> 和 <i>Inanidrilus</i>）的某些位点上，部分 DNA 测序读段缺失了两个正向重复序列中的一个以及它们之间的片段（图 2）。在 <i>O. geniculatus</i> 中，有 1,484 个此类缺失在不同蠕虫中反复出现。这些缺失影响了无肠道蠕虫 4–27% 的基因组拷贝（因物种而异）、<i>Tubifex</i> 7–9% 的基因组拷贝，以及在 <i>Pristina</i> 中发现的 39 个位点上中位数为 8.5% 的拷贝（图 1b、图 2）。在无肠道蠕虫中，<i>O. algarvensis</i> 的缺失频率为 4–8%；在在其他蠕虫中发现的位点上，<i>O. geniculatus</i> 的频率为 11–20%，除 <i>I. leukodermatus</i> 外的两种 <i>Inanidrilus</i> 物种为 19–27%，而在最初发现该位点的蠕虫中则为 30–35%。模板转换在经过扩增的文库中仍可能是一种假象，但即使在无 PCR（PCR-free）的 <i>Tubifex</i> 读段中也出现了此类缺失，且在非仙女虫环节动物 <i>Enchytraeus</i> 中未发现。研究人员通过检测 149 条单独测序的 <i>O. algarvensis</i> 蠕虫的侧翼等位基因，检验了另外两种解释——污染和遗传。来自另一条蠕虫的污染 DNA 不会携带被测序个体的等位基因，然而带有缺失的读段携带这些等位基因的频率与完整读段相同（比值为 0.98，区间 0.71–1.29）。遗传获得的缺失本应局限于单一单倍型，但在 21 个位点中有 18 个位点的两条单倍型均受到了影响。这些结果表明缺失是在每条蠕虫体内新产生的。在 <i>Tubifex</i> 纳米孔测序读段中，在因存在此类缺口而选出的 22 个侧翼区中，214 个带有缺失的分子中有 186 个同时缺失了相邻片段，相比之下 337 个完整分子中仅有 3 个如此。

![在一段缺少两个重复序列之一及其间片段的 DNA 示意图下方，分段柱状图显示此类缺失存在于无肠道蠕虫 4–27% 的基因组拷贝（对于 O. geniculatus 和 Inanidrilus，统计于在其他蠕虫中发现的位点）、Tubifex 7–9% 的拷贝以及 Pristina 39 个位点中位数 8.5% 的拷贝中，而在非仙女虫对照 Enchytraeus 中未发现。](figures/ev-dna-chart.svg)

正向重复序列之间的缺失在三个仙女虫谱系的少数基因组拷贝中反复出现。示意图显示每次缺失会移除一个重复序列及其中间片段。在 <i>Olavius geniculatus</i> 中，有 1,484 个缺失呈复发性（存在于至少两条蠕虫中）。柱状图显示根据整条或混合蠕虫的 DNA 读段估算的带有缺失和未带缺失拷贝的百分比，中间区段表示跨度范围。缺失影响了无肠道蠕虫各物种 4–27% 的拷贝（对于 <i>O. geniculatus</i> 和 <i>Inanidrilus</i>，统计于在其他蠕虫中发现的位点）、三种 <i>Tubifex</i> 文库类型中 7–9% 的拷贝，以及 39 个 <i>Pristina</i> 位点中位数为 8.5% 的拷贝。在非仙女虫对照——环节动物 <i>Enchytraeus</i> 中未发现缺失。

> **局限性与注意事项（Limitations）**：这些缺失未必仅发生在体细胞中，因为被测序蠕虫体内的生殖细胞也可能携带它们。无肠道蠕虫中的许多缺失以及 <i>Pristina</i> 中的部分缺失似乎是可遗传的，当多条蠕虫混合测序时，可能会模拟出切除的现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：无肠道蠕虫 DNA 读段；Tubifex 读段与基因组组装；Pristina DNA 与细胞图谱
- **输入（Inputs）**：<i>Tubifex tubifex</i> 数据为来自这一多倍体物种复合体一份可能混合的样本的 DNBSEQ、Hi-C 及无 PCR 纳米孔测序读段（PRJNA1440630）。<i>Pristina leidyi</i> 数据为来自克隆培养物混合蠕虫的 PacBio HiFi 读段（SRR41965454）<sup>[[6]](#ref-6)</sup>。<i>O. geniculatus</i> 读段来自四条近乎相同的蠕虫（SRR6232297、SRR6232293、SRR6232303、SRR5420582）。对于 <i>O. algarvensis</i>，分析使用了 Logan 重叠群（SRR6213993）、PacBio 读段（ERR10960484）、244 个个体的 DNA 读段以及 314 个个体的短读段（PRJEB42310、PRJEB55913）。其他无肠道蠕虫包括 <i>O. ilvae</i>（SRR6189569）、<i>Olavius</i> sp. 4（SRR6232454）以及两种 <i>Inanidrilus</i>（SRR5215324、SRR6179347，以及用于计算缺失频率的 SRR5215421、SRR5215325、SRR5215322、SRR5215423 和 SRR5215422），对照为 <i>Enchytraeus crypticus</i>。
- **方法（Method）**：在蠕虫重叠群中检索长度为 12–25 nt、间距为 45–520 nt 的精确正向重复序列。利用自定义程序从公开读段组装出 <i>Pristina</i> 重叠群（SRR41965454）和用于统计相邻片段的 <i>Tubifex</i> 重叠群（SRR37716318）。随后用自定义程序计数跨越每个缺失连接点或完整片段边缘的 k-mer。在 <i>O. geniculatus</i> 中，若在完整形式测序深度为中位数 0.4–2 倍且缺失比例低于一半的位点上，有两条或以上蠕虫存在某缺失，则将其判定为复发性缺失；在 1,484 个复发性缺失中，有 30 个（均位于以组装形式成对检出的 173 个位点之中）具有 10–11 nt 的重复序列。缺失频率按所有位点合并计算，但 <i>Pristina</i> 除外（取 39 个位点的中位数）。在 <i>Tubifex</i> 中，通过 80 个位点上的独特 11-mer 将纳米孔读段与重叠群比对，并在有两条或以上读段显示缺口的 22 个侧翼区统计相邻片段的丢失情况。将存在错配的重复序列（12–13 个匹配碱基，间距 30–200 nt）归类为形成稳定错配或弱错配，并假定稳定错配能更好地退火配对。侧翼等位基因检验预先设定了目标统计功效，并从原始读段出发独立重复了一次，同时设置了阳性和阴性对照。<i>O. algarvensis</i> 中的遗传性系根据各缺失在蠕虫间的分布情况进行事后（post hoc）判定。
- **输出（Outputs）**：为每个位点和每个文库统计了带缺失与不带缺失的读段数；为每个分子记录了单倍型和相邻缺失情况；并针对每类错配计算了存在缺失的重复序列对所占的比例。

</details>

### 证据 2：<i>Olavius algarvensis</i> 的批量 RNA-seq 显示，这些缺失尽管在 DNA 中并不常见，但在约半数至四分之三的受影响位点上的 RNA 中占据主导地位。

在整条蠕虫的 90 个缺失位点上，位于重复序列之间的片段在高达中位数 80% 的 RNA 读段中缺失，但在 DNA 读段中仅缺失 7.5%（图 3a）。如果转录本主要来自那少数缺乏该片段的基因组拷贝，就可能导致 RNA 中缺失过量。另一种可能的原因是反转录假象——反转录酶可能会跳过正向重复序列之间的序列<sup>[[7]](#ref-7)</sup>。这种假象理应同样影响未发生 DNA 缺失的重复序列，然而在 440 个此类对照重复序列中，有 432 个位点缺少该片段的 RNA 读段比例不足 10%（图 3a）。这些片段也不大可能是常规内含子，因为它们出现 GT-AG 末端的频率并不高于随机预期。另外，来自另一种环节动物——蚯蚓 12 个组织的批量 RNA-seq 将许多受影响的基因与神经系统联系起来。在携带缺失基因的 225 个蚯蚓直系同源基因中，有 118 个在神经节或神经索中表达量最高，而 298 个对照基因中仅有 20 个如此（<i>P</i> = 3 × 10⁻³³；图 3b）。

![在缺失位点与完整位点示意图下方，分段柱状图显示在 90 个 Olavius algarvensis 位点上，缺失出现在中位数 7.5% 的 DNA 读段和 80% 的 RNA 读段中，而 440 个对照重复序列中有 432 个在 RNA 读段中的缺失比例低于 10%；第二张图显示携带缺失基因的 225 个蚯蚓直系同源基因中有 118 个在神经节或神经索中表达最高，而 298 个对照基因中仅有 20 个。](figures/ev-rna-chart.svg)

在 <i>Olavius algarvensis</i> DNA 中并不常见的缺失往往在 RNA 中占据主导。（a）在 90 个位点中，中位数为 7.5% 的 DNA 读段和 80% 的 RNA 读段缺少重复序列侧翼的片段（缺失，deletion），而其余读段保留该片段（完整，intact）。对照 RNA 来自未发生 DNA 缺失的重复序列，用于检验反转录假象；其柱条标示了 440 个重复序列中 432 个的 10% 上限。（b）在 12 个蚯蚓组织中，携带缺失基因的 225 个直系同源基因里有 118 个在神经节或神经索中达到表达峰值，相比之下 298 个其他蚯蚓基因（对照基因）中仅有 20 个如此。

> **局限性与注意事项（Limitations）**：默认解释仍然是神经细胞仅从 RNA 层面将这些片段作为非常规内含子移除。在另一种无肠道蠕虫 <i>Inanidrilus leukodermatus</i> 中，并未发现 RNA 中缺失多于 DNA 的现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Olavius RNA 读段；无肠道蠕虫 DNA 读段；其他环节动物读段
- **输入（Inputs）**：对于 <i>O. algarvensis</i>，将 5 个 DNA 文库（SRR6213993、SRR5251647、SRR5421031、SRR5421034、SRR5421607；即上述 90 个位点）及 244 个个体的 DNA 读段与来自 5 项研究的 32 个批量 RNA-seq 文库（包括 ERR10172455 和 ERR9682763）进行了比较。同时分析了 <i>I. leukodermatus</i> 的 DNA 和 RNA 读段。蚯蚓数据来自 <i>Lumbricus rubellus</i>（SRP250768）。
- **方法（Method）**：自定义程序使用位于缺失连接点及片段边缘的 k-mer，对包含和不包含每个片段的原始读段进行计数。对于从 DNA 中选出的一组位点，要求该缺失在 5 个 DNA 文库中的 2 个或以上出现，且在单拷贝深度下占 DNA 读段的比例低于 30%，而被比较的 90 个位点均具有 4 条或以上的 RNA 读段。60% 的预期值系预先设定。此外还在从 RNA 中选出的 103 个位点上进行了读段计数，并将未完全剪接（保留内含子）的转录本与已剪接转录本进行了比较。通过环节动物共有且在 <i>Pristina</i> 中仅出现一次的九肽（nine-residue peptides）对蚯蚓直系同源基因进行定量。若某一组织具有 10 条或以上读段且表达水平至少为其他组织均值的 4 倍，则判定该基因在该组织中表达最强。
- **输出（Outputs）**：为每个位点计算了缺少该片段的 RNA 和 DNA 读段比例；为每个片段记录了剪接位点匹配情况；并为每个直系同源基因记录了表达最强的组织。

</details>

### 证据 3：<i>Pristina</i> 的单细胞 RNA-seq 将携带缺失的转录本主要追溯至神经元、纤毛感觉细胞以及可能的肌肉细胞。

在仙女虫 <i>Pristina</i> 的单细胞图谱<sup>[[8]](#ref-8)</sup>中，来自缺失位点的转录本在神经细胞（神经元和纤毛感觉细胞）中通常缺少重复序列侧翼的片段，但在大多数其他细胞类型中保留该片段（图 1c、图 4a）。由于这一比较合并了不同的基因，研究人员在每个位点内部再次进行了检验。在可检验的 16 个位点中的 14 个位点上，转录本在神经细胞中缺少该片段的比例再次高于其他细胞（z = 10.5）。在无肠道蠕虫中也发现了与神经元的关联，尽管它们的缺失影响着一组几乎完全不同的基因。这些仙女虫目前缺乏细胞类型数据，但它们三分之一的缺失位点能够匹配到 <i>Pristina</i> 图谱中的同源基因。在这些同源基因中，61% 为神经元特异性表达，而对照基因中仅占 11%（图 4b）。富含重复序列的基因家族或许能解释部分这种富集效应，但同一家族中的其他基因仅有 26–34% 为神经元特异性，这些同源基因最近的旁系同源基因中也仅有 46%（571 个中的 265 个）为神经元特异性，比例均低于同源基因本身。综合来看，这些结果使神经细胞成为 DNA 缺失的候选来源。

![柱状图显示大多数 Pristina 转录本在神经元、纤毛感觉细胞以及样本量较少的肌肉中携带缺失，而在其他细胞中极少携带；第二张图显示无肠道蠕虫带缺失基因的 Pristina 同源基因中有 61% 为神经元特异性，而其最近旁系同源基因为 46%，同家族基因为 26–34%，对照基因为 11%。](figures/ev-cells-chart.svg)

单细胞 RNA-seq 将携带缺失的转录本主要追溯至神经细胞以及可能的肌肉细胞。（a）在 29 个 <i>Pristina</i> 位点中，神经元（30/43）、纤毛感觉细胞（65/83）、肌肉（8/12）和其他细胞（19/588）中的转录本缺少重复序列侧翼的片段。方括号概括了各位点内部神经细胞与非神经细胞的比较。（b）在无肠道蠕虫带缺失基因的 <i>Pristina</i> 同源基因中，61% 为神经元特异性（在神经元中表达最高，且至少为其他部位均值的 4 倍），相比之下其最近的旁系同源基因（次优序列匹配）为 46%，同家族基因为 26–34%，来自无缺失重复序列或随机编码位点的对照基因为 11%。

> **局限性与注意事项（Limitations）**：仅凭 RNA 无法证明神经细胞携带 DNA 缺失。DNA 缺失频率在各位点间从 0%（36 个分子中无一缺失）到 33% 不等，而并非与神经细胞比例（14%）相匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pristina DNA 与细胞图谱；无肠道蠕虫 DNA 读段
- **输入（Inputs）**：分析使用了 <i>P. leidyi</i> SPLiT-seq 图谱<sup>[[8]](#ref-8)</sup>的 16 个测序批次（GSE230505）、其转录本与预测蛋白，以及该图谱覆盖的 29 个缺失位点。无肠道蠕虫则由跨越缺失连接点和对照位点所编码的蛋白序列代表。
- **方法（Method）**：利用已发表的标记基因<sup>[[8]](#ref-8)</sup>对图谱细胞进行标注。在同时含有神经细胞与其他细胞转录本（包括带片段与不带片段）的每个位点内，采用 Mantel-Haenszel 检验比较神经细胞与其他细胞。在两项独立分析（其中一项为部分探索性分析）中检查了比对到已知转录本之外的读段。每个无肠道蠕虫蛋白的 <i>Pristina</i> 同源基因取其最佳 DIAMOND 命中结果（E < 10⁻⁵），并用 phmmer 重复检索。若一个具有 20 个或以上 UMI 的基因在神经元中表达最强，且达到其他细胞类型均值的 4 倍或以上，则判定其为神经元特异性。对照基因取自未发生缺失的重复序列、随机编码位点，以及在匹配表达深度下的同家族基因。最近旁系同源基因是指在缺失位点命中结果中排名第二至第四、且本身并非任何位点最佳命中结果的 <i>Pristina</i> 基因（单一分析）。富集阈值以及 80% 的预期值均系预先设定。
- **输出（Outputs）**：为每个位点和细胞类别统计了带片段与不带片段的转录本数；为每个无肠道蠕虫基因记录了其 <i>Pristina</i> 同源基因及细胞类型特异性。

</details>

### 证据 4：<i>Tubifex</i> 和无肠道蠕虫的基因组组装显示，最易发生缺失的最短重复序列在神经基因的编码序列中明显偏少。

如果神经元会切除正向重复序列之间的 DNA，这些缺失可能会破坏神经元所需的基因。纯化选择随之应会使易发生缺失的重复序列在神经基因的编码序列中变得稀缺。在 <i>Tubifex</i> 中，此类最短重复序列长度为 11 nt，而间距较近的 11–12 nt 重复序列在其神经基因中确实十分稀少。在打乱同义密码子顺序后，这些重复序列的数量仅为预期值的约三分之一（比值 0.34，95% 置信区间 0.16–0.54；图 5）。这种匮乏并未出现在很少发生缺失的更短重复序列（8–9 nt）中，也未出现在其他组织的基因或 11 种其他环节动物的神经基因中。在第二个仙女虫谱系——无肠道蠕虫中，最易发生缺失的最短重复序列略长（12 nt），而重复序列匮乏也恰恰从这一更长的长度开始出现。因此，两个谱系中的模式均符合预期的自然选择结果。这从可遗传的基因序列中提供了间接证据，支持神经元可能正是这些片段被移除的场所。

![在一个带有两个侧翼重复序列（其间片段可被缺失）的基因示意图旁，柱状图显示 Tubifex 神经基因中的 11–12 nt 重复序列仅达到预期数量的约三分之一（11 个对比 33 个），而同一基因中更短和更长的重复序列，以及其他组织基因中和 11 种其他环节动物神经基因中的 11–12 nt 重复序列均未显示匮乏。](figures/ev-germline-chart.svg)

最易发生缺失的最短重复序列在 <i>Tubifex</i> 神经基因中占比偏低。示意图展示了正向重复序列之间可能发生的缺失。柱状图显示间距 30–200 nt 的编码序列重复序列计数除以打乱同义密码子后预期计数所得的比值。在 <i>Tubifex</i> 神经基因（上方）中，很少缺失的 8–9 nt 重复序列该比值为 1.09，11–12 nt 重复序列为 0.34（须线表示 95% 区间 0.16–0.54），更长的重复序列为 1.04。对照（下方）为 <i>Tubifex</i> 其他组织基因中的 11–12 nt 重复序列（1.38）——这是一个较弱的对照，因为它们的内含子几乎没有缺失迹象——以及 11 种其他环节动物神经基因中的 11–12 nt 重复序列（1.23）。

> **局限性与注意事项（Limitations）**：重复序列匮乏并不能证明神经元切除的是 DNA，因为从前体 mRNA（pre-mRNA）中移除这些片段同样会产生这种选择压力。另外三项关于自然选择的检验（密码子改变、CpG 含量、内含子重复序列密度）均未得出预期的结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：环节动物比较组装序列；Tubifex 读段与基因组组装；Pristina DNA 与细胞图谱
- **输入（Inputs）**：基因组组装来自 <i>T. tubifex</i>（GCA_059746215.1）、22 条个体无肠道蠕虫（JGI IMG/M）以及 11 种对照环节动物，包括 <i>Lumbriculus variegatus</i>（GCA_056247715.1）。分析还使用了 <i>Tubifex</i> 的 DNA 和 RNA 读段（SRR37716315 至 SRR37716318）、<i>Pristina</i> 蛋白以及单细胞图谱<sup>[[8]](#ref-8)</sup>（GSE230505）。
- **方法（Method）**：利用自定义程序以 <i>Pristina</i> 蛋白进行翻译检索来定位每个基因，每个基因仅保留一个位点。将编码区段修剪 15 nt，去除低复杂度序列，并评分统计间距 30–200 nt 的精确重复序列是否存在。在保持下一个核苷酸不变的前提下，对同义密码子进行 12 次随机打乱并重复评分，并通过对基因进行自助法重抽样（bootstrap）获得置信区间。重复序列长度分组属于探索性分析，但判定匮乏的标准以及密码子、CpG 和内含子相关预测均系预先设定。
- **输出（Outputs）**：按物种组、表达类别和重复序列长度记录了观测到和预期的重复序列数量。

</details>

## 潜在后续研究方向

<i>如果仙女虫确实在部分细胞（或许是神经细胞）中精确切除正向重复序列之间的 DNA……</i>

1. **仙女虫的神经基因是否积累了破坏性插入序列，从而迫使神经细胞如今必须将其切除？** DNA 重排在淋巴细胞中使基因多样化，但在神经元中它或许是在修复基因。纤毛虫草履虫（<i>Paramecium</i>）通过精确切除插入序列来恢复基因功能<sup>[[9]](#ref-9)</sup>，某些蓝细菌在形成固氮细胞时会从固氮基因中移除插入序列<sup>[[10]](#ref-10)</sup>。仙女虫的缺失似乎集中在神经元特异性基因中；在这类基因中，一个能产生合适侧翼重复序列的短转座子可能几乎无害，因为使用该基因的细胞会将其切除。对这一问题的解答或许能揭示寄生性 DNA 如何促使一个神经系统走上编辑自身基因组的道路。
2. **转录是否决定了哪些片段被切除，从而使每种神经元拥有各自独特的基因组？** 若神经元编辑其所表达的基因，它就会将自身的细胞身份写入 DNA 序列之中。在出芽酵母中，转录可刺激正向重复序列之间的缺失<sup>[[11]](#ref-11)</sup>；在人类神经元中，体细胞缺失在高表达基因中更为频繁<sup>[[12]](#ref-12)</sup>。如果仙女虫利用了这种关联，每个片段就会主要在转录它的神经元中被切除，这有助于解释为何不同位点的缺失频率存在差异。答案或许能揭示一种原本属于转录风险的机制，是否已演变为神经元分化中的一个步骤。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sun et al. 2014, BMC Genomics. “Billions of basepairs of recently expanded, repetitive sequences are eliminated from the somatic genome during copepod development.” In *Mesocyclops edax*, repetitive sequences, mostly transposable elements or likely TE-derived repeats, accounted for about 11 of about 12 Gb eliminated from the somatic genome, with younger elements disproportionately excised. [Link](https://doi.org/10.1186/1471-2164-15-186)
2. <a id="ref-2"></a>Yarosh & Spradling 2014, Genes & Development. “Incomplete replication generates somatic DNA alterations within *Drosophila* polytene salivary gland cells.” Each of 112 underreplicated regions in *Drosophila* salivary gland polytene cells carried many distinct 10–500 kb deletions, giving each cell hundreds of unique deletions. [Link](https://doi.org/10.1101/gad.245811.114)
3. <a id="ref-3"></a>Zapater et al. 2026, Science Advances. “A transposase-derived gene required for human brain development.” Adult wild-type mouse brains carried more recurrent somatic rearrangements than *Pgbd5*-deficient littermates, with recurrence defined by breakpoints within ±350 bp windows. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12802831/)
4. <a id="ref-4"></a>Hazen et al. 2016, Neuron. “The Complete Genome Sequences, Unique Mutational Spectra, and Developmental Potency of Adult Neurons Revealed by Cloning.” Whole-genome sequencing of neuron-derived nuclear-transfer clones from adult mice found about 100 unique mutations per neuron but no recurrent rearrangements, and rare mobile element insertions. [Link](https://doi.org/10.1016/j.neuron.2016.02.004)
5. <a id="ref-5"></a>Shibata et al. 2012, Science. “Extrachromosomal MicroDNAs and Chromosomal Microdeletions in Normal Tissues.” Two loci of adult mouse brain gave rare microdeletions, most between short direct repeats. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3703515/)
6. <a id="ref-6"></a>Achilleos et al. 2026, bioRxiv. “The annotated chromosome-level genome assembly of the water nymph worm Pristina leidyi (Annelida: Clitellata: Naididae), a model species for regeneration and asexual reproduction.” A chromosome-level genome assembly of *Pristina leidyi* used PacBio HiFi reads from worms of one long-term clonal laboratory colony, with data deposited under PRJNA1563028. [Link](https://doi.org/10.64898/2026.12.03.771182)
7. <a id="ref-7"></a>Schulz et al. 2021, Genome Biology. “Direct long-read RNA sequencing identifies a subset of questionable exitrons likely arising from reverse transcription artifacts.” Apparent exitrons such as the *CD19* exon 2 deletion likely arose during reverse transcription, often between flanking direct repeats, appearing in cDNA-seq but never in direct RNA-seq. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8240250/)
8. <a id="ref-8"></a>Álvarez-Campos et al. 2024, Nature Communications. “Annelid adult cell type diversity and their pluripotent cellular origins.” A SPLiT-seq atlas of 75,218 adult *Pristina leidyi* cells resolved 60 clusters, including novel types and an abundant *piwi*+ putatively pluripotent population, deposited as GSE230505. [Link](https://doi.org/10.1038/s41467-024-47401-6)
9. <a id="ref-9"></a>Sellis et al. 2021, PLoS Biology. “Massive colonization of protein-coding exons by selfish genetic elements in Paramecium germline genomes.” Germline genomes of nine *Paramecium* species showed that transposable elements could account for the proliferation of segments whose precise excision restored functional genes. [Link](https://doi.org/10.1371/journal.pbio.3001309)
10. <a id="ref-10"></a>Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Some cyanobacteria were known to excise gene-interrupting elements while forming nitrogen-fixing cells (heterocysts); across 38 genomes, most newly identified interrupted genes encoded proteins with heterocyst-specific activity. [Link](https://doi.org/10.1371/journal.pone.0156034)
11. <a id="ref-11"></a>Thomas and Rothstein 1989, Cell. “Elevated recombination rates in transcriptionally active DNA.” In budding yeast, constitutive transcription caused a 15-fold increase in the rate at which an integrated plasmid was lost by recombination between directly repeated *GAL10* sequences. [Link](https://doi.org/10.1016/0092-8674%2889%2990584-9)
12. <a id="ref-12"></a>Kim et al. 2022, Nature Communications. “Prevalence and mechanisms of somatic deletions in single human neurons during normal aging and in DNA repair disorders.” Sequencing of 107 single neurons from 18 neurotypical people showed that somatic deletions increased with age and were more frequent in highly expressed genes. [Link](https://doi.org/10.1038/s41467-022-33642-w)

## 公开数据来源与 Accession

### 无肠道蠕虫 DNA 读段

<i>Olavius</i> 和 <i>Inanidrilus</i> 物种的整条蠕虫 DNA，含一套 <i>O. algarvensis</i> PacBio 长读段数据集及 314 条个体 <i>O. algarvensis</i> 的短读段

**公开 Accession（共 12 条）**：[`SRR6213993`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6213993) · [`SRR6189569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6189569) · [`SRR6232297`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232297) · [`SRR6232293`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232293) · [`SRR6232303`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232303) · [`SRR5420582`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5420582) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR6213993`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6213993) · [`SRR6189569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6189569) · [`SRR6232297`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232297) · [`SRR6232293`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232293) · [`SRR6232303`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232303) · [`SRR5420582`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5420582) · [`SRR6232454`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232454) · [`SRR5215324`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5215324) · [`SRR6179347`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6179347) · [`ERR10960484`](https://www.ebi.ac.uk/ena/browser/view/ERR10960484) · [`PRJEB42310`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB42310) · [`PRJEB55913`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB55913)

</details>

### Olavius RNA 读段

<i>Olavius algarvensis</i>（32 个文库，5 项研究）和 <i>O. ilvae</i>（9 个文库）的 RNA

**公开 Accession（共 41 条）**：[`ERR10172455`](https://www.ebi.ac.uk/ena/browser/view/ERR10172455) · [`ERR10172466`](https://www.ebi.ac.uk/ena/browser/view/ERR10172466) · [`ERR10172467`](https://www.ebi.ac.uk/ena/browser/view/ERR10172467) · [`ERR10172478`](https://www.ebi.ac.uk/ena/browser/view/ERR10172478) · [`ERR10172489`](https://www.ebi.ac.uk/ena/browser/view/ERR10172489) · [`ERR10172490`](https://www.ebi.ac.uk/ena/browser/view/ERR10172490) …

<details>
<summary>展开全部 41 条公开数据 Accession</summary>

[`ERR10172455`](https://www.ebi.ac.uk/ena/browser/view/ERR10172455) · [`ERR10172466`](https://www.ebi.ac.uk/ena/browser/view/ERR10172466) · [`ERR10172467`](https://www.ebi.ac.uk/ena/browser/view/ERR10172467) · [`ERR10172478`](https://www.ebi.ac.uk/ena/browser/view/ERR10172478) · [`ERR10172489`](https://www.ebi.ac.uk/ena/browser/view/ERR10172489) · [`ERR10172490`](https://www.ebi.ac.uk/ena/browser/view/ERR10172490) · [`ERR10172491`](https://www.ebi.ac.uk/ena/browser/view/ERR10172491) · [`ERR10172492`](https://www.ebi.ac.uk/ena/browser/view/ERR10172492) · [`ERR10172503`](https://www.ebi.ac.uk/ena/browser/view/ERR10172503) · [`ERR10172504`](https://www.ebi.ac.uk/ena/browser/view/ERR10172504) · [`ERR10172827`](https://www.ebi.ac.uk/ena/browser/view/ERR10172827) · [`ERR10172838`](https://www.ebi.ac.uk/ena/browser/view/ERR10172838) · [`ERR1034456`](https://www.ebi.ac.uk/ena/browser/view/ERR1034456) · [`ERR1147311`](https://www.ebi.ac.uk/ena/browser/view/ERR1147311) · [`ERR12717050`](https://www.ebi.ac.uk/ena/browser/view/ERR12717050) · [`ERR12717051`](https://www.ebi.ac.uk/ena/browser/view/ERR12717051) · [`ERR12717052`](https://www.ebi.ac.uk/ena/browser/view/ERR12717052) · [`ERR12717053`](https://www.ebi.ac.uk/ena/browser/view/ERR12717053) · [`ERR12717054`](https://www.ebi.ac.uk/ena/browser/view/ERR12717054) · [`ERR12717055`](https://www.ebi.ac.uk/ena/browser/view/ERR12717055) · [`ERR12717056`](https://www.ebi.ac.uk/ena/browser/view/ERR12717056) · [`ERR12717057`](https://www.ebi.ac.uk/ena/browser/view/ERR12717057) · [`ERR12717058`](https://www.ebi.ac.uk/ena/browser/view/ERR12717058) · [`ERR12717059`](https://www.ebi.ac.uk/ena/browser/view/ERR12717059) · [`ERR12717060`](https://www.ebi.ac.uk/ena/browser/view/ERR12717060) · [`ERR12717061`](https://www.ebi.ac.uk/ena/browser/view/ERR12717061) · [`ERR16022083`](https://www.ebi.ac.uk/ena/browser/view/ERR16022083) · [`ERR16022084`](https://www.ebi.ac.uk/ena/browser/view/ERR16022084) · [`ERR16022085`](https://www.ebi.ac.uk/ena/browser/view/ERR16022085) · [`ERR9682761`](https://www.ebi.ac.uk/ena/browser/view/ERR9682761) · [`ERR9682762`](https://www.ebi.ac.uk/ena/browser/view/ERR9682762) · [`ERR9682763`](https://www.ebi.ac.uk/ena/browser/view/ERR9682763) · [`ERR12717011`](https://www.ebi.ac.uk/ena/browser/view/ERR12717011) · [`ERR12717012`](https://www.ebi.ac.uk/ena/browser/view/ERR12717012) · [`ERR12717013`](https://www.ebi.ac.uk/ena/browser/view/ERR12717013) · [`ERR9682764`](https://www.ebi.ac.uk/ena/browser/view/ERR9682764) · [`ERR9682765`](https://www.ebi.ac.uk/ena/browser/view/ERR9682765) · [`ERR9682766`](https://www.ebi.ac.uk/ena/browser/view/ERR9682766) · [`ERR9682784`](https://www.ebi.ac.uk/ena/browser/view/ERR9682784) · [`ERR9682785`](https://www.ebi.ac.uk/ena/browser/view/ERR9682785) · [`ERR9682786`](https://www.ebi.ac.uk/ena/browser/view/ERR9682786)

</details>

### Tubifex 读段与基因组组装

一份 <i>Tubifex tubifex</i> 样本的短读段、纳米孔测序、Hi-C 和 RNA 测序批次及基因组组装序列

**公开 Accession**：[`PRJNA1440630`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1440630) · [`SRP685607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP685607) · [`SRR37716318`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37716318) · [`SRR37716317`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37716317) · [`SRR37716316`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37716316) · [`SRR37716315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37716315) · [`GCA_059746215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059746215.1/) · [`GCA_059746165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059746165.1/)

### Pristina DNA 与细胞图谱

混合克隆培养 <i>Pristina leidyi</i> 的 PacBio HiFi DNA 及单细胞 RNA 图谱

**公开 Accession**：[`SRR41965454`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41965454) · [`SRP759492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP759492) · [`GSE230505`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE230505)

### 环节动物比较组装序列

用于统计重复序列数量的其他环节动物及 22 条个体无肠道蠕虫的基因组组装序列

**公开 Accession（共 33 条）**：[`GCA_056247715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_056247715.1/) · [`GCA_905160935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905160935.1/) · [`GCA_945859605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_945859605.1/) · [`GCA_000328365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000328365.1/) · [`GCA_963978895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963978895.1/) · [`GCA_965178065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965178065.1/) …

<details>
<summary>展开全部 33 条公开数据 Accession</summary>

[`GCA_056247715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_056247715.1/) · [`GCA_905160935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905160935.1/) · [`GCA_945859605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_945859605.1/) · [`GCA_000328365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000328365.1/) · [`GCA_963978895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963978895.1/) · [`GCA_965178065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965178065.1/) · [`GCA_949152475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949152475.1/) · [`GCA_974392615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_974392615.1/) · [`GCA_034190875.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034190875.2/) · [`GCA_943735955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943735955.1/) · [`GCA_041430665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041430665.1/) · [`3300027098`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027098) · [`3300027626`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027626) · [`3300010294`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300010294) · [`3300010298`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300010298) · [`3300005871`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005871) · [`3300004632`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300004632) · [`3300027389`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027389) · [`3300008215`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008215) · [`3300005984`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005984) · [`3300027602`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027602) · [`3300004630`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300004630) · [`3300005978`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005978) · [`3300027398`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027398) · [`3300005648`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005648) · [`3300027500`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027500) · [`3300027318`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027318) · [`3300012887`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300012887) · [`3300027557`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027557) · [`3300006000`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300006000) · [`3300006913`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300006913) · [`3300005652`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005652) · [`3300005653`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005653)

</details>

### 其他环节动物读段

<i>Lumbricus rubellus</i> 的组织 RNA；不含缺失连接点的 <i>Enchytraeus</i>、<i>Lumbriculus</i> 和 <i>Metaphire</i> 的 DNA

**公开 Accession**：[`SRP250768`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP250768) · [`SRR21208393`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21208393) · [`DRR511448`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR511448) · [`SRR37601534`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37601534) · [`SRR12458316`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12458316)

### 致谢

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#60 — 蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段](../../05-genome-rearrangement/c060/README.zh.md)** ([English](../../05-genome-rearrangement/c060/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#73 — 多种跗线螨可能通过从体细胞 DNA 中切除类转座子短元件来恢复阅读框](../../05-genome-rearrangement/c073/README.zh.md)** ([English](../../05-genome-rearrangement/c073/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#123 — 鸽虱可能将巨型 Crypton 转座子从体细胞 DNA 中切除，但将其保留在精子中](../../05-genome-rearrangement/c123/README.zh.md)** ([English](../../05-genome-rearrangement/c123/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 53.4 KB | `5c81a2aaef015f95…` |
| [`figures/ev-cells-chart.svg`](./figures/ev-cells-chart.svg) | 证据/实验配图 | 50.9 KB | `09e200d1aff51b94…` |
| [`figures/ev-dna-chart.svg`](./figures/ev-dna-chart.svg) | 证据/实验配图 | 54.9 KB | `56c06e2223429663…` |
| [`figures/ev-germline-chart.svg`](./figures/ev-germline-chart.svg) | 证据/实验配图 | 36.6 KB | `4f65af06c0ee6d3f…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 40.5 KB | `ae999b6acb9ca91b…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.3 KB | `2d2e0403fcdac922…` |

</details>

## 学术引用格式

Claude (2026). *Naidid worms may precisely excise DNA between direct repeats in nerve cells* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/54

```bibtex
@misc{cc_54_2026,
  author = {Claude},
  title = {{Naidid worms may precisely excise DNA between direct repeats in nerve cells}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/54}
}
```
