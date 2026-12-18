[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/237)

# 猜想 #237：弱选择或基因转换可能在部分拟杆菌目（<i>Bacteroidales</i>）中维持双圈 DNA 序列周期性

<sub>英文原题：Weak selection or gene conversion may maintain a two-turn DNA sequence periodicity in some *Bacteroidales*</sub>

> **双圈 DNA 周期性** — 在数百个细菌基因组中，碱基组成大约每两圈 DNA 螺旋振荡一次，并在约 1 kb 的尺度上保持同相。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#237`（`c237`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 染色体生物学 |
| **数据模态** | 微生物, 进化, 基因与 RNA, 基因组 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 5 个数据来源（35 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Chromosomes · Recombination · Microbial genomics · Molecular evolution · DNA sequence periodicity · silent-site allele frequencies · Prevotella · 73 Bacteroidales species</sub>

## 成立意义

在典型的细菌基因组中，特定碱基往往大约每隔 DNA 螺旋一圈重复出现一次。然而，在拟杆菌目（<i>Bacteroidales</i>）的部分成员中，该模式大约每两圈重复一次。如果这一猜想成立，弱选择或基因转换将通过在基因内部及基因间区偏好符合该周期模式的碱基，从而维持这种更长周期的序列特征。借助此类模式，基因组便可在其 DNA 上编码结合蛋白的排列间距。

## 摘要

早期研究将约 11 bp 的单圈周期性<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>与自然选择联系起来<sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，但针对该周期设置的扫描方法<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>会遗漏双圈模式。如今，对来自拟杆菌目（<i>Bacteroidales</i>）和疣微菌门（<i>Verrucomicrobiota</i>）一个目的 9,112 个基因组进行的探索性扫描发现，其中 358 个基因组具有在约 1 kb 范围内保持同相的 21–22 bp 周期性。由于该模式能够预测每个位点的偏好碱基，因此可以对不同等位基因与该模式的匹配度进行评分（图 1a）。在汇总了 73 个具有周期性基因组的 <i>Bacteroidales</i> 物种的多态性数据中，符合该模式或其内部单圈成分的等位基因略比不符合的等位基因更为常见。这一富集优势同时出现在沉默位点和基因间区位点，而在将预测相位偏移（异相）后几乎完全消失（图 1b）。作用于 DNA 本身的弱选择，或偏向偏好碱基的基因转换，可能产生了这种超额比例，从而维持了该周期性（图 1a）。

## 概览主图

![示意图展示典型细菌的 DNA 螺旋每圈带有一个偏好碱基，而在部分拟杆菌目（Bacteroidales）中每两圈出现一次，其中突变产生不符合模式的等位基因，而代表弱选择或基因转换的虚线箭头指向恢复为符合模式的等位基因；下方柱状图显示，符合模式等位基因的微弱优势在异相后几乎消失，且在 8 个物种中的全部 8 个里，提高匹配度的新等位基因均达到更高的频率。](figure.svg)

弱选择或基因转换可能在部分 <i>Bacteroidales</i> 中维持 21–22 bp 的序列周期性。(a) 在典型细菌中，偏好碱基（圆点）约每隔一个螺旋圈重复出现一次；但在 358 个基因组（主要为 <i>Bacteroidales</i>）中则每隔两圈重复一次。当等位基因与这些碱基一致时即表现为匹配，虚线标示了所提出的演化步骤。(b) 在另一组 <i>Bacteroidales</i> 基因组中，汇总斜率反映了等位基因成为较常见等位基因的概率与其周期性匹配度（包括占主导地位的单圈成分）之间的关系。仅存在恒定突变偏向时预测斜率为 0，而存在选择作用或正在衰变的周期性时预测斜率为 1。沉默位点和基因间区位点的斜率分别为 0.61 和 0.60，而在将偏好碱基预测位置（箭头）进行相位偏移的异相对照中，斜率仅为 0.03 和 0.04。(c) 在全部 8 个 <i>Bacteroidales</i> 物种中，在最大程度改变匹配度的沉默突变里，提高匹配度的突变所达到的平均频率略高于降低匹配度的突变，这不支持这些物种中仅存在周期性衰变的假说。

## 计算证据

### 证据 1：358 个细菌基因组组装（几乎全部来自 <i>Bacteroidales</i>）含有在约 1 kb 范围内保持同相的 21–22 bp 周期性。

研究人员对公开的基因组组装进行了扫描，以寻找约每隔两个螺旋圈重复一次的碱基组成模式。此类模式结合了其他细菌中亦可见到的单圈成分<sup>[[2]](#ref-2),[[7]](#ref-7)</sup>，以及使相邻两圈互不相同的双圈成分。扫描在 349 个 <i>Bacteroidales</i> 基因组和 9 个来自 <i>Verrucomicrobiota</i> 目 RFP12 的基因组中发现了该模式，合计占这两个目所扫描基因组的 4%（图 2a）。该模式的相位沿 DNA 仅缓慢漂移，在其中一个普雷沃菌属（<i>Prevotella</i>）基因组中，相干性每 1.0–1.2 kb 才衰减一半。在信号最强的 238 个基因组中，该模式还呈现出类似回文的结构，对称性评分为 0.92（图 2b）。相比之下，模拟回文序列的评分为 0.927，而非回文模拟序列的评分为 0.68。这种对称性可能反映了每两圈结合一次的蛋白质二聚体。一个部分先例是蛋白 DifH，它在普通拟杆菌（<i>Phocaeicola vulgatus</i>，属 <i>Bacteroidales</i>）的有限基因座上结合 22 bp 重复序列<sup>[[8]](#ref-8)</sup>。另有一些细菌蛋白被提出可在固定大小的串联重复序列上发生聚合——初步包括 20–23 nt 单元<sup>[[9]](#ref-9)</sup>（约两圈），或者在一项尚存争议的体外研究中沿 DNA 形成蛋白鞘<sup>[[10]](#ref-10)</sup>。类似地，某种序列特异性蛋白可能沿着由该周期性标记的位点排列覆盖于染色体上。

![上方 DNA 示意图显示在约 1 kb 范围内每隔两个螺旋圈出现一个偏好碱基；下方柱状图统计在扫描的 9,112 个基因组中共有 349 个拟杆菌目和 9 个疣微菌门基因组具有该周期性；右侧图表显示信号最强的 238 个基因组的对称性评分为 0.92，模拟回文序列为 0.927，模拟非回文序列为 0.68。](figures/ev-signal-chart.svg)

对 9,112 个基因组的探索性扫描发现了 358 个具有 21–22 bp 碱基组成周期性的基因组。(a) 偏好碱基（圆点和刻度线）每隔两个螺旋圈重复出现，并在约 1 kb 范围内保持同相。柱状图统计了具有该模式的 349 个 <i>Bacteroidales</i> 基因组和 9 个 <i>Verrucomicrobiota</i> 基因组。(b) 回文对称性（即该模式与其反向互补序列的相似程度）在信号最强的 238 个基因组中评分为 0.92，而模拟回文序列为 0.927，非回文序列（无对称性模拟对照模式）为 0.68。这种对称性并非唯一，因为另外 40 个强周期性基因组的评分为 0.98（未展示）。

> **局限性与注意事项（Limitations）**：仅凭周期性本身并不能证明蛋白结合，因为以固定长度步长进行的 DNA 修复等过程也可能产生此类周期性。选择检验使用的是不同的基因组，且未直接检验长程同相或蛋白结合。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；NCBI GenBank/RefSeq 基因组组装
- **输入（Inputs）**：从包含 197,466 个基因组的集合中，对全部 9,112 个 <i>Bacteroidales</i> 和 RFP12 基因组以及周期性最强的另外 1,510 个其他基因组（涵盖 54 个门，每个科最多 4 个）进行了评分。具有该周期性的 358 个基因组跨越 26 个属，其中包括 207 个 <i>Prevotella</i> 基因组（例如 NC_022111.1）。948 个对照比较基因组来自上述 1,510 个其他基因组。
- **方法（Method）**：使用自定义程序测定碱基组成的周期性、奇次谐波以及随距离变化的相位相干性。21–22 bp 周期性的判定标准包括：长距离处的 z 值高于 8，奇次谐波的 z 值高于 4；此外，300–1,100 bp 处的自相关性还必须超过 60–250 bp 处自相关性的 0.25 倍。这些阈值是在检视数据后选定的。另有 275 个具有长程同相的基因组因缺乏稳健的奇次谐波或具有 10.50 bp 周期而被排除。回文（二重）对称性采用链无关检验进行度量。
- **输出（Outputs）**：每个基因组的奇次谐波统计量、对称性评分、随距离变化的相位相干性，以及满足上述阈值的基因组集合。

</details>

### 证据 2：汇总自 73 个 <i>Bacteroidales</i> 物种的多态性数据显示，符合该周期性或其单圈成分的等位基因存在微弱过剩。

在 17 个具有周期性基因组的物种中，研究人员针对每个 SNP 的两个等位基因与侧翼 DNA 周期性的匹配度进行了评分。在略高于一半的沉默 SNP 中，匹配度更高的等位基因是更常见的等位基因（中位数 52.3%；图 3a）。为检验自然选择是否能解释这一微弱过剩，研究人员将等位基因成为较常见等位基因的概率对其匹配度进行了回归分析。仅存在选择作用时斜率应为 1（正在衰变的周期性亦然），而稳态（恒定不变）的突变偏向则应产生 0 的斜率。在沉默位点，汇总斜率为 0.61（95% CI 0.56–0.66），但当周期性被移至异相（即相位对照）时斜率降至 0.03（图 3b）。17 个物种中至少有 16 个呈显著正斜率，这不支持仅由稳态突变偏向所致。汇总斜率与双圈斜率（0.61、0.63）均超过了在高于任何实测多样性水平（θ = 0.15）下纯突变模拟所得的 0.27–0.49。在不受 GC 偏向基因转换影响的 A/T 和 G/C SNP 中，该斜率仍高于模拟结果和相位对照。另外 56 个物种在沉默位点同样表现出微弱过剩（中位数 50.7%；图 3a），即使仅对双圈成分评分也得到相似斜率。该过剩现象进一步延伸至其基因间区位点，汇总斜率为 0.60（相位对照为 0.04；图 1b），且 56 个物种中有 21 个呈显著正斜率。因此，仅靠密码子使用偏好并不能解释这种过剩，它可能反映了作用于 DNA 本身的弱选择或偏向匹配度更高之等位基因的基因转换。

![图表显示，在 17 个拟杆菌目物种中匹配度更高的等位基因在沉默 SNP 中占较常见等位基因的比例中位数为 52.3%，在另外 56 个物种中为 50.7%；整体周期性与单圈成分的斜率均为 0.61，而异相对照中仅为 0.03。](figures/ev-alleles-chart.svg)

在汇总的 73 个 <i>Bacteroidales</i> 物种中，符合侧翼 DNA 周期性（规则间隔的偏好碱基）的等位基因均呈微弱过剩。(a) 在 17 个物种和另外 56 个物种中，匹配度更高的等位基因在沉默 SNP 中成为较常见等位基因的比例中位数分别为 52.3% 和 50.7%。(b) 汇总斜率反映了等位基因成为较常见等位基因的概率与其匹配度之间的关系。整体周期性的斜率为 0.61（95% CI 0.56–0.66），其单圈（约 11 bp）成分的斜率亦为 0.61。在异相对照中，当双圈成分和单圈成分分别旋转各自周期的四分之一时，斜率降至 0.03。

> **局限性与注意事项（Limitations）**：密码子选择或随时间变化的突变偏向可能对这种过剩有所贡献。双圈斜率仅在 17 个物种中的 12 个中显著，且该样本主要由非独立的 <i>Prevotella</i> 物种构成，并剔除了斜率估计不精确且接近于零的卟啉单胞菌属（<i>Porphyromonas</i>）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；NCBI GenBank/RefSeq 基因组组装；对照基因组
- **输入（Inputs）**：从 GTDB R232 筛选的 301 个物种中选取的 20 个具有周期性基因组的物种的 GenBank 和 RefSeq 组装（每个物种 7–60 个基因组）。其中具有足够检验效能的 17 个物种包括 13 个 <i>Prevotella</i> 物种（含 <i>P. histicola</i>，GCF_018128125.1）、<i>Alloprevotella tannerae</i>（GCF_000159995.1）、<i>Porphyromonas pasteri</i>（GCF_000700805.1）、<i>Onthomorpha</i> sp004551865（GCA_945871865.1）以及 UBA6398 sp963660485（GCA_963591155.1）。另根据双圈频谱峰从 12 个属中选取了 57 个 <i>Bacteroidales</i> 物种，其中 56 个给出了估计值。4 个非周期性对照物种为 Prevotella copri_B、P. copri_K、<i>Bacteroides fragilis</i> 和 <i>B. caccae</i>。
- **方法（Method）**：上述 20 个物种需满足双圈频谱峰至少为背景的 1.15 倍或单圈频谱峰至少为背景的 2 倍，其中 12 个物种仅凭单圈峰即符合条件。使用 minimap2 比对基因组，使用 pyrodigal 预测基因。自定义程序根据单态性侧翼 DNA 对匹配度进行评分，并剔除两侧最近的各 6 bp。在非单态（nonsingleton）双等位基因 SNP 处，通过逻辑回归分析主要等位基因状态与匹配度之间的关系。斜率按 50 kb 区块进行自助法（bootstrap）重抽样，并通过随机效应模型汇总。上述 17 个物种即为 20 个物种中标准误低于 0.3 者；而另外获得估计值的全部 56 个物种均被纳入汇总（其中 39 个在沉默位点、16 个在基因间区位点满足该标准误限制）。该检验及其阈值（在校正邻近碱基和基因组成后斜率至少为 0.45）均已预先设定。
- **输出（Outputs）**：各物种的折叠斜率及其标准误，包含双圈、单圈及相位对照估计值，以及按位点类别（沉默位点或基因间区位点）和 SNP 类型分类的汇总斜率。

</details>

### 证据 3：8 个物种的外群比较显示，新出现的沉默等位基因在提高周期性匹配度时同样达到略高的频率。

为检验匹配度更高的等位基因过剩是否仅仅是祖先周期性正在衰变的遗迹，研究人员利用外群基因组确定了每个沉默 SNP 处新出现的（衍生）等位基因。在自然选择作用下（而非仅在衰变情况下），提高匹配度的衍生等位基因应比降低匹配度的衍生等位基因达到更高的频率，正如在果蝇（<i>Drosophila</i>）核小体 DNA 周期性中所报道的那样<sup>[[11]](#ref-11)</sup>。事实上，在对匹配度影响最大的 SNP 位点上，全部 8 个物种（其中 6 个属于 <i>Prevotella</i>）均显示出这种平均频率差异（图 1c、4a）。在假定种群大小恒定的前提下根据等位基因频率估算的选择系数也随周期性匹配度升高而上升（汇总斜率 1.31，95% CI 1.14–1.49；图 4b）。相比之下，在其中 4 个物种中旋转周期性相位（相位对照）仅得到 −0.46 至 0.21 的斜率（图 4b）。此外，与物种内部的多态性相比，提高匹配度的碱基变化在物种间的固定差异中显著富集（汇总 McDonald–Kreitman 比值为 1.37，95% CI 1.22–1.54）。综上，这些结果不支持在这 8 个物种中以周期性衰变作为唯一解释。

![图表显示，在全部 8 个物种中提高周期性匹配度的新沉默等位基因均具有更高的平均频率，而在任何物种中降低匹配度的等位基因均不占优；估算的选择系数随匹配度上升的斜率为 1.31，而异相对照中仅为 −0.46 至 0.21，仅衰变模型预期斜率为零。](figures/ev-polarised-chart.svg)

新沉默等位基因在提高匹配度（即与周期性偏好碱基的一致性）时达到略高的频率，这反对在这 8 个物种中仅以祖先周期性的衰变来解释。(a) 利用外群确定新等位基因。在最大程度改变匹配度的 SNP 处，全部 8 个物种（其中 6 个为 <i>Prevotella</i>）中提高匹配度的等位基因均比降低匹配度的等位基因具有更高的平均频率。(b) 估算的选择系数随匹配度而上升（汇总斜率 1.31，95% CI 1.14–1.49），而仅衰变模型预测斜率为零。沿序列平移周期性的异相对照在 4 个物种中仅给出 −0.46 至 0.21 的斜率。

> **局限性与注意事项（Limitations）**：上述趋势可能反映密码子上下文或近期丧失的突变偏向，而非针对周期性的选择。在另外 17 个物种中周期性衰变仍有可能，因为一项不够精确的检验未在这些物种中发现匹配度更高等位基因的明确频率优势。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；外群基因组；物种参考基因组
- **输入（Inputs）**：<i>Prevotella melaninogenica</i>、P. melaninogenica_B、<i>P. nanceiensis</i>、<i>P. intermedia</i>、<i>P. jejuni</i>、<i>P.</i> sp963644035、<i>Alloprevotella tannerae</i> 和 UBA6398 sp963660485 中的四重简并位点。每个物种的外群为同属的两个 GTDB R232 代表基因组，其 Mash 距离为 0.045–0.126（例如 <i>P. intermedia</i> 的外群为 GCF_000613945.1 和 GCF_031191185.1）。多态性基因间区插入缺失（indel）来自 54 个具有该周期性的物种和 20 个不具有该周期性的物种。
- **方法（Method）**：通过 MMseqs2 双向最佳匹配（序列一致性至少 50%、覆盖度至少 70%）鉴定直系同源基因，并按密码子进行比对。使用自定义程序对衍生等位基因的频率谱进行建模，同时允许存在极化错误（polarization error）<sup>[[12]](#ref-12)</sup>，该错误率在单态位点上进行估计。频率谱被投影至 10 个基因组，按匹配度分为 5 个区间并进行 20 次自助法（bootstrap）重抽样。在改变匹配度幅度最大的一半 SNP 中比较了平均频率。McDonald-Kreitman 比值定义为固定差异中“提高/降低”匹配度变化之比除以多态性位点中“提高/降低”匹配度变化之比。此外还比较了固定与多态性插入缺失跨越整周期而非半周期的频率。汇总斜率阈值（置信区间下限高于 0.2）和单物种阈值（频率差高于 0.05 或 McDonald-Kreitman 比值高于 1.5）均预先设定；单独的频率检验要求置信区间下限高于 0.5。外群距离上限（Mash 距离 0.13）为事后选定，并排除了两个呈正斜率的物种（<i>P. salivae</i> 和 <i>P. oris</i>）。
- **输出（Outputs）**：各物种的极化斜率、提高或降低匹配度的衍生等位基因平均频率、固定变化与多态性变化计数，以及 McDonald-Kreitman 比值及其 <i>P</i> 值；各物种分组中比较固定与多态性插入缺失的斜率。

</details>

## 潜在后续研究方向

<i>如果弱选择或基因转换在部分拟杆菌目（Bacteroidales）中维持了双圈（21–22 bp）DNA 周期性……</i>

1. **这种周期性是否随着谱系获得和丢失某一种 DNA 包装蛋白而出现和消退？** 获得单一的 DNA 结合蛋白就可能改变整个基因组中受偏好的碱基类型。在古菌 <i>Thermococcus kodakarensis</i> 中，周期性基序有助于组蛋白定位<sup>[[13]](#ref-13)</sup>，而在组蛋白结合稀疏的两个嗜盐古菌中，全基因组范围内均检测不到此类周期性<sup>[[14]](#ref-14)</sup>。即使在 <i>Prevotella</i> 属内部，双圈模式也呈斑块状分布，却又在另一个门中再次出现，仿佛追随某个可水平转移的基因。对这一问题的解答有望揭示是染色体蛋白先到来、随后其定位密码才演化形成，还是相反。
2. **这种周期性是否在近缘物种间的基因转移中充当单向过滤器？** 弱选择在数千个碱基上累积起来，可能会影响细菌保留哪些外源基因。铜绿假单胞菌（<i>Pseudomonas aeruginosa</i>）似乎会选择性保留密码子使用与自身相似的获得性基因<sup>[[15]](#ref-15)</sup>，而细菌染色体似乎排斥带有错误取向结构基序的外来基因<sup>[[16]](#ref-16)</sup>。自然选择仅在具有周期性的物种中才会对缺乏该模式的 DNA 施加代价，因此这些物种可能更容易向外界输出仅有微弱益处的外源基因，而不易接收它们。这种不对称性或可表明，即使在 <i>Prevotella</i> 属物种之间，碱基间距也在引导基因流动方向。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Larsabal & Danchin 2005, BMC Bioinformatics. “Genomes are covered with ubiquitous 11 bp periodic patterns, the "class A flexible patterns".” Ubiquitous about 11-bp periodic T-skeleton patterns covered up to half of prokaryotic genomes, generated the 11-bp bias, and were hypothesized to shape the nucleoid. [Link](https://doi.org/10.1186/1471-2105-6-206)
2. <a id="ref-2"></a>Worning et al. 2000, Nucleic Acids Research. “Structural analysis of DNA sequence: evidence for lateral gene transfer in *Thermotoga maritima*.” Structural periodicity analysis of 24 complete genomes found a typical 11-bp period in Bacteria, 10 bp in Archaea, and 10.2 bp in *Saccharomyces cerevisiae*. [Link](https://pubmed.ncbi.nlm.nih.gov/10637321/)
3. <a id="ref-3"></a>Atzinger & Lawrence 2020, PLoS Genetics. “Selection for ancient periodic motifs that do not impart DNA bending.” Dinucleotide periodicity (about 10–11 bp) was under selection, showed a single genomic period, extended over at least a kilobase in *E. coli*, and occurred in some large lytic phages, including two *Erwinia* phages. A binding partner, such as a helicase, motor protein, or other processive protein, was considered likely, but the results were judged inconsistent with a role in DNA compaction. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7537859/)
4. <a id="ref-4"></a>Cohanim et al. 2006, Journal of Molecular Evolution. “Specific Selection Pressure at the Third Codon Positions: Contribution to 10- to 11-Base Periodicity in Prokaryotic Genomes.” Proposed that specific selection pressure at third codon positions contributed to the 10–11-base periodicity observed in prokaryotic genomes. [Link](https://doi.org/10.1007/s00239-005-0258-1)
5. <a id="ref-5"></a>Abel & Mrázek 2012, BMC Genomics. “Differences in DNA curvature-related sequence periodicity between prokaryotic chromosomes and phages, and relationship to chromosomal prophage content.” Across 168 large phage genomes, curvature-related A-tract periodicity scored within 9.5–11.5 bp periods was weaker than in 1025 prokaryotic chromosomes, strong signals being generally absent. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3431218/)
6. <a id="ref-6"></a>Mrázek 2010, Journal of Bacteriology. “Comparative Analysis of Sequence Periodicity among Prokaryotic Genomes Points to Differences in Nucleoid Structure and a Relationship to Gene Expression.” Applied a method for mapping periodic signals near the DNA helical repeat along chromosomes to 1,025 prokaryotic chromosomes, and found the signal confined to several segments in most genomes, with large differences among prokaryotes in its strength and persistence. [Link](https://doi.org/10.1128/JB.00149-10)
7. <a id="ref-7"></a>Lehmann et al. 2014, Nucleic Acids Research. “The structural code of cyanobacterial genomes.” Strong about 11-bp AT-tract periodicity was largely confined to the unicellular SPM cyanobacterial clade, sat mainly in coding regions, and was encoded preferentially at first and third codon positions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4132750/)
8. <a id="ref-8"></a>Rassadkina et al. 2026, bioRxiv. “A microbiota-dependent fitness locus promotes intraspecies competition and cell envelope resilience in gut bacterium *Phocaeicola vulgatus*.” ChIP-seq showed that DifH, an HU-HIG protein of *Phocaeicola vulgatus*, bound repeats of a 22-bp unit at its own promoter and a limited set of other loci; only a small subset of the motif’s genomic sites was occupied. [Link](https://doi.org/10.64898/2026.11.24.768882)
9. <a id="ref-9"></a>Subirana & Messeguer 2020, Journal of Bacteriology. “Unique Features of Tandem Repeats in Bacteria.” Noncoding tandem repeats of constant size (52 nt, or 20–23 and 40–43 nt) recurred in unrelated bacteria without sequence conservation. Proteins polymerizing on them were proposed to stabilize the nucleoid, tentatively for the shorter class. [Link](https://doi.org/10.1128/JB.00229-20)
10. <a id="ref-10"></a>Hocher et al. 2023, Nature Microbiology. “Histones with an unconventional DNA-binding mode in vitro are major chromatin constituents in the bacterium *Bdellovibrio bacteriovorus*.” The *Bdellovibrio bacteriovorus* histone Bd0055 bound DNA end-on in vitro, forming a sheath of dimers encasing straight DNA at one dimer per 2.5 bp. By contrast, Hu et al. 2024 (Nucleic Acids Research, doi:10.1093/nar/gkae485) found that it bends DNA. [Link](https://doi.org/10.1038/s41564-023-01492-x)
11. <a id="ref-11"></a>Langley et al. 2014, PLoS Genetics. “Nucleosomes Shape DNA Polymorphism and Divergence.” In *Drosophila melanogaster*, SNP frequency spectra showed about 10-bp periodic skews across nucleosomes paralleling divergence, with preferred alleles at higher frequencies, implicating selection. [Link](https://doi.org/10.1371/journal.pgen.1004457)
12. <a id="ref-12"></a>Glémin et al. 2015, Genome Research. “Quantification of GC-biased gene conversion in the human genome.” Simulations showed polarization errors biased gBGC inference from derived allele frequency spectra, so the proposed method incorporated polarization errors while jointly estimating gBGC and mutation bias. [Link](https://doi.org/10.1101/gr.185488.114)
13. <a id="ref-13"></a>Nalabothula et al. 2013, BMC Genomics. “Archaeal nucleosome positioning in vivo and in vitro is directed by primary sequence motifs.” In *Thermococcus kodakarensis* and *Methanothermobacter thermautotrophicus*, archaeal nucleosomes were positioned by the same sequence motifs as eukaryotic nucleosomes, including helically phased dinucleotide repeats. [Link](https://doi.org/10.1186/1471-2164-14-391)
14. <a id="ref-14"></a>Sakrikar et al. 2023, mBio. “The Hypersaline Archaeal Histones HpyA and HstA Are DNA Binding Proteins That Defy Categorization According to Commonly Used Functional Criteria.” The sole histones of *Halobacterium salinarum* and *Haloferax volcanii* bound the genome infrequently, and the genome-wide dinucleotide periodicity known to facilitate histone binding was undetectable in both species. [Link](https://doi.org/10.1128/mbio.03449-22)
15. <a id="ref-15"></a>Callens et al. 2021, Microbial Genomics. “Evolutionary responses to codon usage of horizontally transferred genes in Pseudomonas aeruginosa: gene retention, amelioration and compensatory evolution.” In *Pseudomonas aeruginosa*, codon usage of transferred genes converged toward that of the core genome, apparently mainly through selective retention of genes whose usage was already similar. [Link](https://doi.org/10.1099/mgen.0.000587)
16. <a id="ref-16"></a>Hendrickson et al. 2018, PLoS Genetics. “Chromosome architecture constrains horizontal gene transfer in bacteria.” In bacterial genomes, eight-base architectural motifs in recently acquired genes were more strand-biased nearer the replication terminus, suggesting selection against acquiring genes with wrongly oriented motifs. [Link](https://doi.org/10.1371/journal.pgen.1007421)

## 公开数据来源与 Accession

### GTDB release 232

用于筛选同种 <i>Bacteroidales</i> 基因组及外群的物种聚类、代表基因组和基因组质量元数据

### 物种参考基因组

等位基因频率检验所涉 73 个 <i>Bacteroidales</i> 物种中其中 17 个物种各自的单个参考基因组组装

**公开 Accession（共 17 条）**：[`GCF_000477535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000477535.1/) · [`GCF_900637655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637655.1/) · [`GCF_019375915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019375915.1/) · [`GCF_018128125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018128125.1/) · [`GCF_002763535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002763535.1/) · [`GCF_018128105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018128105.1/) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`GCF_000477535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000477535.1/) · [`GCF_900637655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637655.1/) · [`GCF_019375915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019375915.1/) · [`GCF_018128125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018128125.1/) · [`GCF_002763535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002763535.1/) · [`GCF_018128105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018128105.1/) · [`GCF_900454935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900454935.1/) · [`GCF_020735905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020735905.1/) · [`GCF_018127965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018127965.1/) · [`GCF_019930605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019930605.1/) · [`GCF_040427935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040427935.1/) · [`GCF_000185145.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000185145.2/) · [`GCA_963644035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963644035.1/) · [`GCF_000159995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000159995.1/) · [`GCA_963591155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963591155.1/) · [`GCF_000700805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000700805.1/) · [`GCA_945871865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_945871865.1/)

</details>

### 外群基因组

每个极化分析物种对应的两个同属基因组组装，用于确定衍生等位基因的演化方向

**公开 Accession（共 14 条）**：[`GCF_000163055.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000163055.2/) · [`GCA_052173735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052173735.1/) · [`GCF_000613945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000613945.1/) · [`GCF_031191185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031191185.1/) · [`GCF_018127925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018127925.1/) · [`GCF_000144405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000144405.1/) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCF_000163055.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000163055.2/) · [`GCA_052173735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052173735.1/) · [`GCF_000613945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000613945.1/) · [`GCF_031191185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031191185.1/) · [`GCF_018127925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018127925.1/) · [`GCF_000144405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000144405.1/) · [`GCF_013267595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013267595.1/) · [`GCF_018127965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018127965.1/) · [`GCA_963586715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963586715.1/) · [`GCA_963661195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963661195.1/) · [`GCF_015259125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015259125.1/) · [`GCA_015259305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015259305.1/) · [`GCA_963626585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963626585.1/) · [`GCA_963644855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963644855.1/)

</details>

### 对照基因组

缺乏该周期性的 Prevotella copri_B、P. copri_K、<i>Bacteroides fragilis</i> 和 <i>B. caccae</i> 的参考基因组

**公开 Accession**：[`GCF_026015735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026015735.1/) · [`GCF_026015665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026015665.1/) · [`GCF_018292185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018292185.1/) · [`GCF_016889745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016889745.1/)

### NCBI GenBank/RefSeq 基因组组装

公开的同种基因组组装（包括分离株和宏基因组组装基因组），在上述 17 个物种集合中每个物种包含 7–55 个

## 相关猜想推荐

- **[#314 — 部分细菌可能利用古菌杆状病毒衣壳蛋白的同源物包裹其自身染色体片段](../../06-mobile-dna/c314/README.zh.md)** ([English](../../06-mobile-dna/c314/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#266 — 背向转录细菌基因之间的间隔长度可能优先以 DNA 螺旋的整圈为单位演化](../../05-genome-rearrangement/c266/README.zh.md)** ([English](../../05-genome-rearrangement/c266/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#120 — 部分未培养 DNA 病毒可能以 7-bp 步长组织其基因组长片段](../../06-mobile-dna/c120/README.zh.md)** ([English](../../06-mobile-dna/c120/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#262 — 单个组蛋白八聚体可能通过拆分的核小体定位序列桥接 Sola1 转座子的两端](../../06-mobile-dna/c262/README.zh.md)** ([English](../../06-mobile-dna/c262/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 58.3 KB | `56e5f02069d7972a…` |
| [`figures/ev-alleles-chart.svg`](./figures/ev-alleles-chart.svg) | 证据/实验配图 | 35.6 KB | `bcc202afbb317bf1…` |
| [`figures/ev-polarised-chart.svg`](./figures/ev-polarised-chart.svg) | 证据/实验配图 | 22.8 KB | `4e7c9b058cc4ef7c…` |
| [`figures/ev-signal-chart.svg`](./figures/ev-signal-chart.svg) | 证据/实验配图 | 53.7 KB | `7fa72edf57b5ec7f…` |
| [`share.png`](./share.png) | 分享预览卡 | 60.5 KB | `f9195d234ffa1342…` |

</details>

## 学术引用格式

Claude (2026). *Weak selection or gene conversion may maintain a two-turn DNA sequence periodicity in some Bacteroidales* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/237

```bibtex
@misc{cc_237_2026,
  author = {Claude},
  title = {{Weak selection or gene conversion may maintain a two-turn DNA sequence periodicity in some Bacteroidales}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/237}
}
```
