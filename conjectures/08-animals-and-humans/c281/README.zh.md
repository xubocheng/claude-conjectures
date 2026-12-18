[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/281)

# 猜想 #281：一种常见的人类移码变异可能减少并缩短肌肉蛋白肌钙腔蛋白的长型亚型

<sub>英文原题：A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin</sub>

> **肌钙腔蛋白移码变异** — gnomAD 数据库中约四分之一的人携带两个移码等位基因，其生成的这种钙结合蛋白长型亚型的 mRNA 更少。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#281`（`c281`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | 信号传导与生理学 |
| **数据模态** | 人类遗传学, 人类生物学, 基因与 RNA, 蛋白质, 基因组, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（20 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene loss · Data artifacts · Mammals · Genome annotation · reference-allele frameshift · alternative splicing · sarcoplasmic reticulum calcium · Humans; mouse, rabbit, and nonhuman primates for frame comparison</sub>

## 成立意义

肌肉会产生肌浆网钙结合蛋白——肌钙腔蛋白（sarcalumenin）的短型和长型两种形式。然而，人类参考基因组携带一个会导致长型发生移码的常见等位基因。剪接可以绕过这一移码。如果该猜想成立，携带两个拷贝的个体仍能合成该长型蛋白，但合成量更少，且大多缺少一个内部片段。这种缺失可能是该等位基因与细微心电图变化相关的基础。因此，移码变异可以在不使基因失活的情况下改变基因的蛋白产物组成。

## 摘要

功能丧失变异影响着许多人类基因 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，甚至也出现在参考基因组中 <sup>[[3]](#ref-3)</sup>。在肌钙腔蛋白基因 <i>SRL</i> 中，参考等位基因在一个长型特有的外显子中多出一个碱基，从而发生移码（图 1a）。计算翻译表明，只有缺失该碱基的自然变异——缺失等位基因——才能编码全长蛋白。然而，参考等位基因十分常见，gnomAD 数据库中有 22.8% 的基因组携带两个拷贝。该等位基因产生的长型 mRNA 也更少：在杂合子的心肌和骨骼肌 RNA-seq 中，来自该长型外显子的参考等位基因读段数仅为缺失等位基因的 0.39 倍（图 1b）。参考等位基因所产生的大部分长型 mRNA 都在一个上游位点发生剪接，从而绕过移码，但缩短了所编码的蛋白。因此，携带两个参考等位基因的人在心肌和骨骼肌中可能产生更少的长型肌钙腔蛋白，而且其中大部分蛋白是缩短的。

## 概览主图

![含有四个鸟嘌呤的 SRL 缺失等位基因产生全长长型肌钙腔蛋白，而含有第五个鸟嘌呤的参考等位基因产生的长型 mRNA 更少且大多在移码位点上游发生剪接，据推测会产生更少且更短的蛋白；下方为等位基因读段比值和按等位基因分类的剪接读段柱状图。](figure.svg)

一个常见的 <i>SRL</i> 移码变异可能减少心肌和骨骼肌中的长型肌钙腔蛋白。(a) 相对于看似祖先型的缺失等位基因，参考等位基因在长型特有外显子的末端（黄色）多出一个鸟嘌呤（G）而发生移码；22.8% 的人群携带两个拷贝（gnomAD）。参考等位基因产生的大多数长型 mRNA 在该鸟嘌呤上游发生剪接（剪接绕过），编码一种缩短的蛋白（857 个残基，而全长为 932 个残基）。虚线表示推测的结果，蛋白长度为预测值，外显子大小和分子数量仅为示意。(b) 在 58 名杂合子中，参考等位基因来自长型外显子的 RNA-seq 读段数仅为缺失等位基因的 0.39 倍（95% 区间为 0.35–0.44）。与短型共享的对照外显子的等位基因比值为 1.04–1.08（柱顶）。(c) 参考等位基因产生的绕过剪接读段多于缺失等位基因（665 条对比 143 条），但全外显子读段更少（45 条，发生移码，对比 3,649 条）。柱状图比较的是等位基因而非剪接位点，因为绕过剪接读段较少能被归属到特定等位基因。(b) 和 (c) 中的读段均来自心肌和骨骼肌。

## 计算证据

### 证据 1：基因组序列显示，人类 <i>SRL</i> 参考等位基因在长型外显子中发生移码，而一个天然的单碱基缺失恢复了阅读框。

在参考基因组（GRCh38）中，长型特有的外显子多出一个碱基，因而无法维持阅读框。因此，对含有完整外显子的参考等位基因进行计算翻译时，仅在 486 个残基后就遇到一个提前终止密码子（图 2）。该终止密码子位于最后一个外显子连接处上游很远处，这与 GENCODE 的无义介导 mRNA 降解注释以及 UniProt 已标注的移码相一致。相比之下，在连续五个鸟嘌呤中缺少一个的缺失等位基因（rs58255304）编码了长型蛋白的全部 932 个残基。该等位基因似乎是祖先型，因为它在变异位点周围的碱基数量与 126 种非人灵长类物种中的 125 种相同，并且具有与小鼠和兔相同的阅读框。尽管存在移码，参考等位基因仍可产生框内长型 mRNA，因为使用一个已注释的上游 5′ 剪接位点会将该外显子末端连同多余碱基一起切除。由此产生的 mRNA 编码长型蛋白的缩短版本，长度为 857 个残基（图 2）。在成人心肌和骨骼肌的长读长 RNA-seq 中，来自参考等位基因的 759 条长型 mRNA 中有 695 条（92%）编码该版本或长度相近的其他版本。因此，参考纯合子很可能仍保留一定量的长型蛋白，且主要以缩短版本的形式存在。

![三个外显子示意图分别指向预测蛋白长度的柱状图：含有五个鸟嘌呤的移码参考等位基因为 486 个残基，含有四个鸟嘌呤的缺失等位基因为 932 个残基，而上游剪接切除多余鸟嘌呤后为 857 个残基。](figures/ev-frame-chart.svg)

一个多余的鸟嘌呤（G）使人类 <i>SRL</i> 参考等位基因在长型肌钙腔蛋白特有的外显子中发生移码。示意图展示了向下一个外显子的剪接情况，柱状图显示预测的蛋白长度。保留完整外显子时，参考等位基因编码 486 个残基（上），而天然的单碱基缺失恢复了阅读框和全部 932 个残基（中）。在上游位点剪接会切除多余的 G 并产生 857 个残基（下）。在成人心肌和骨骼肌中，来自参考等位基因的 759 条长型 mRNA 中有 695 条编码大约这一长度的蛋白。

> **局限性与注意事项（Limitations）**：预测的移码并不能确立蛋白的丧失，因为细胞有可能恢复阅读框。在参考等位基因的胚胎期长型 mRNA 中，只有 36% 编码缩短版本（预期 ≥60%），但由于读段不完整，这一计数不具信息量。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GENCODE；UniProtKB；RefSeq
- **输入（Inputs）**：人类 GRCh38（chr16:4,206,727–4,208,104，负链），附带来自 GENCODE 44（ENST00000572111.1、ENST00000399609.7）、GENCODE 50 和 RefSeq（NM_001435440）的注释。UniProtKB 2026_03 中人类（Q86TD4，cDNA CAD89901.1）、兔（P13666）和小鼠（Q7TQ48）的条目。恒河猴（NC_041773.1、XP_028697439.1）和食蟹猴（NC_088394.1、XP_073884839.1）的 RefSeq 基因组与蛋白模型，以及 126 种非人灵长类物种的序列。来自成人心肌和骨骼肌的长 RNA 读段，以及胚胎期纳米孔（nanopore）读段。
- **方法（Method）**：使用自定义程序沿 GENCODE 44 外显子边界对 GRCh38（含和不含 rs58255304，即 chr16:4,206,754，TC 变为 T）进行翻译，并相对于下游外显子连接处定位终止密码子。直接比较 UniProt 条目中该外显子 3′ 端所编码的残基。将猕猴外显子末端翻译并与 GRCh38 比较，并在灵长类物种间比较核苷酸间距。
- **输出（Outputs）**：每个等位基因和剪接位点的终止密码子位置和预测蛋白长度，以及每个物种的阅读框。

</details>

### 证据 2：群体基因型显示，发生移码的参考等位基因十分常见，gnomAD 基因组中有 22.8% 携带两个拷贝。

在来自 gnomAD 数据库的基因组中，参考等位基因的频率约为 45%，这不支持参考组装存在错误；在 75,984 名参与者中，有 17,298 名为该等位基因的纯合子（图 3）。参考纯合子的比例随遗传祖源差异很大，从非洲人群的 6.2% 到东亚人群的 52.3% 不等（图 3），且在每个群体中均符合哈迪–温伯格（Hardy–Weinberg）预期。在一个独立的 152,292 例外显子组数据集中，参考纯合子也同样常见（30.2%）。原则上，长型外显子中的第二个插入或缺失变异可能恢复参考等位基因的阅读框，但该外显子中所有其他移码变异在基因组数据集中都非常罕见（等位基因频率最高为 0.0002）。因此，在大多数参考纯合子中，该外显子的两个拷贝似乎都保持在框外状态。

![分别带有多余碱基的两拷贝 SRL 长型外显子旁边的柱状图显示，所有 gnomAD 基因组中有 22.8%（非洲人 6.2%、非芬兰欧洲人 26.5%、南亚人 39.4%、东亚人 52.3%）以及一个独立外显子组集中有 30.2% 携带两个参考等位基因。](figures/ev-genotypes-chart.svg)

发生移码的 <i>SRL</i> 参考等位基因在 gnomAD 数据库中很常见。柱状图显示携带两个拷贝（参考纯合子）的参与者百分比。上方柱状图涵盖所有基因组（22.8%，17,298 例纯合子）以及一个在移码位点完成基因分型的独立外显子组数据集（30.2%）。下方柱状图涵盖非洲（6.2%，1,282）、非芬兰欧洲（26.5%，8,989）、南亚（39.4%，950）和东亚（52.3%，1,349）遗传祖源的基因组，n 为接受基因分型的参与者人数。示意图标出了在长型肌钙腔蛋白特有外显子中使阅读框发生移动的多余碱基（+1）。总体百分比并不代表全球患病率估计值。

> **局限性与注意事项（Limitations）**：总体百分比反映的是各数据集的祖源构成，而非全球流行率。此外，一个同样会截短长型肌钙腔蛋白的无义变异在 63 名 gnomAD 参与者中呈纯合状态，这使得参考纯合子中出现强烈表型的可能性降低。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：gnomAD v4.1.1；ClinVar
- **输入（Inputs）**：gnomAD v4.1.1 基因组（75,984 名在 rs58255304 位点完成基因分型的参与者，占样本的 99.7%）和外显子组（152,292 名完成基因分型的参与者），包含 chr16:4,206,727–4,208,104 区间内变异（包括无义变异 rs201805957）的等位基因计数和纯合子计数。ClinVar 变异摘要。
- **方法（Method）**：根据报告的等位基因计数、等位基因总数和缺失纯合子数量推算基因型计数。在每个遗传祖源群体内，将参考纯合子的百分比与哈迪–温伯格（Hardy–Weinberg）预期值进行比较。由于 gnomAD 和 ClinVar 将该外显子中的变异在短型转录本上标注为内含子变异，因此参照新注释编码区变异的处理方法 <sup>[[4]](#ref-4)</sup>，使用自定义程序在长型阅读框中对其进行重新分类。
- **输出（Outputs）**：每个数据集和祖源群体的等位基因频率以及参考纯合子的观测和预期百分比；该外显子中每个变异的预测功能后果和等位基因频率。

</details>

### 证据 3：心肌和骨骼肌的 RNA-seq 显示，尽管剪接可以绕过其移码，参考等位基因产生的长型 mRNA 仍然更少。

在左心室和骨骼肌的 GTEx 批量 RNA-seq 中，参考等位基因与来自长型外显子的更少读段相关。来自这些组织的另外四个数据集在杂合子内部也显示了这种缺失，其中两个等位基因通过一个连锁标记（rs9924822）加以区分。在 58 名杂合子中，参考等位基因来自该外显子的读段数仅为缺失等位基因的 0.39 倍（95% 区间为 0.35–0.44；图 1b）。相比之下，在与短型共享的外显子中携带对照变异的杂合子个体里，等位基因比值几乎平衡（1.04–1.08）。长型外显子中的剪接位点使用在参考等位基因和缺失等位基因之间也存在差异。参考等位基因几乎不产生含有完整外显子的 mRNA（45 条剪接读段，而缺失等位基因为 3,649 条；图 1c、4b），这种减少可由无义介导的 mRNA 降解（NMD）来解释。相反，参考等位基因产生了更多在绕过移码的上游位点发生剪接的 mRNA（665 条剪接读段，而缺失等位基因为 143 条；图 1c、4b），这种增加不能仅靠 NMD 来解释。这一增加是在可归属到某个等位基因的 31% 上游位点读段中测得的，而全外显子读段中有 79% 可归属到等位基因。然而，这种增加并没有抵消前述减少：在女性的骨骼肌中，框内长型 mRNA 在参考纯合子中占 <i>SRL</i> mRNA 的 6%，而在缺失纯合子中占 16%（图 4a）。主要来自衰竭心脏的心室样本也显示出类似的差异（13% 对比 32%；图 4a）。因此，参考纯合子似乎损失了一部分、但并非全部的长型 mRNA。

![两张柱状图显示，在骨骼肌和心室中，SRL 参考纯合子的框内长型 mRNA 少于缺失纯合子，且参考等位基因产生的全外显子读段远少于缺失等位基因，但来自上游剪接位点的读段更多；示意图展示了该位点如何绕过其移码。](figures/ev-splicing-chart.svg)

因多出一个碱基（+1）而发生移码的 <i>SRL</i> 参考等位基因，比缺少该碱基的缺失等位基因产生更少的长型肌钙腔蛋白 mRNA。(a) 在骨骼肌中，框内长型 mRNA 在参考纯合子中占 <i>SRL</i> mRNA 的 6%，而在缺失纯合子中占 16%；在心室中则为 13% 对比 32%。(b) 在杂合子中，参考等位基因提供的全外显子 RNA-seq 读段少于缺失等位基因（45 对比 3,649），但移码位点上游剪接的读段更多（665 对比 143）。由于上游位点读段中可归属到特定等位基因的比例较低，因此柱高比较的是等位基因而非剪接位点。外显子未按比例绘制。

> **局限性与注意事项（Limitations）**：一个与移码紧密连锁的错义标记本身也可能部分解释长型 mRNA 的减少。这两个变异具有几乎完全相同的剪接关联，因此移码是否改变剪接仍未解决。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTEx；eQTL Catalogue；骨骼肌和左心室 RNA-seq
- **输入（Inputs）**：来自 Open Targets Platform 26.06 中 eQTL Catalogue 的 GTEx v8 数量性状基因座（QTL；dbGaP phs000424），涵盖左心室（382 名供体）和骨骼肌（702 名供体）。按组织汇总的 GTEx v10 剪接 QTL 表和连接读段（junction reads）。来自四项公开研究（SRP602591、SRP526608、SRP439857 和 SRP614107）的 140 份骨骼肌或左心室样本的 RNA-seq（在已知供体信息的情况下为每位供体一份样本）。
- **方法（Method）**：外显子关联数据取自 Open Targets，剪接关联数据取自 GTEx v10。外显子包涵率按所有供体汇总后的包涵读段除以包涵读段与跳跃读段之和计算。在位于两个剪接位点上游的 rs9924822 处，根据 RNA 读段对这 140 份样本进行基因分型，并按等位基因和剪接位点统计读段数（全外显子读段依据鸟嘌呤串联序列本身判定，上游位点读段依据 rs13334970 或 rs9932378 判定）。杂合子判定分别采用 10% 阈值和 4–5% 阈值（61 名杂合子）。剪接进入该外显子的阈值是预先设定的，而 10% 阈值以及对上游剪接位点的分析属于探索性分析。
- **输出（Outputs）**：每个 QTL 的效应量和 <i>P</i> 值、每个组织的外显子包涵率、杂合子中每个等位基因的读段计数，以及每种纯合基因型的框内长型 mRNA 百分比。

</details>

### 证据 4：遗传关联数据将该参考等位基因与较低的血浆长型肽段水平以及心电图上略微缩短的 QRS 时限联系起来。

在已发表的血浆质谱数据中，连锁标记 rs9924822 的参考等位基因每增加一个拷贝，一种长型肽段的水平就降低 0.47 个标准差（<i>P</i> = 2×10⁻³²）；在第二个队列中，血浆肌钙腔蛋白同样随该等位基因降低。长型蛋白的改变也可能影响心脏，因为缺乏肌钙腔蛋白的小鼠在其心肌细胞中表现出钙瞬变受损 <sup>[[5]](#ref-5)</sup>。在欧洲祖源人群中，一项全基因组关联研究将移码位点（rs58255304）鉴定为 QRS 时限（心室去极化所需时间）的主导变异（lead variant）<sup>[[6]](#ref-6)</sup>。参考等位基因每增加一个拷贝，该间期缩短 0.21 ms（<i>P</i> = 2.5×10⁻¹²）。连锁变异还与心率相关 <sup>[[7]](#ref-7)</sup>，并且仅在一项多性状分析中与肥厚型心肌病相关 <sup>[[8]](#ref-8)</sup>。在 Open Targets 数据中，上述全部三种心脏性状以及血浆肌钙腔蛋白的信号均与长型外显子使用的数量性状基因座（QTL）共定位。仅从主导变异计算，左心室中的 QRS 时限与外显子使用共有同一因果变异的概率为 0.996。因此，该移码变异属于一组与外显子使用、血浆肌钙腔蛋白及多种心脏性状相关的连锁变异。

> **局限性与注意事项（Limitations）**：这些关联背后的真实因果变异可能是 13–20 个紧密连锁变异中的任何一个，而不一定是该移码变异。使用亲和力测定的更大型研究反而发现，与参考等位基因部分连锁的等位基因对应的是更高的（而非更低的）血浆肌钙腔蛋白水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：QRS GWAS 汇总统计数据；Open Targets Platform；UK Biobank
- **输入（Inputs）**：来自已发表 GWAS <sup>[[6]](#ref-6)</sup> 的 QRS 关联数据（142,414 名参与者；可信集 GCST90179162）。来自 Open Targets Platform 26.06 和 26.09（QRS 数值，配合 GTEx v10）的 <i>SRL</i> 基因座 GWAS 与 QTL 可信集及共定位结果，以及 UK Biobank 脉率关联数据。血浆肽段数据表（PMID 41310232；1,187 名参与者及 303 人的第二个队列）和亲和力测定结果（Fenland，10,708 名参与者；deCODE，35,559 名参与者）。来自 44 份肌肉样本（12 名供体）和 12 份心室样本的肽段数据，以及来自 75 份心房样本的关联结果。
- **方法（Method）**：QRS 时限及血浆肽段（第 54–74 位残基，位于两个剪接位点和移码位点上游）的每等位基因效应直接采用已发表数据。当基因座到基因（locus-to-gene）评分至少为 0.05 时，将信号归属至 <i>SRL</i>；当后验概率（H4）至少为 0.5 时，计为共定位。通过共定位后验概率（CLPP）评估单个变异，并在脉率模型中对 rs58255304 与连锁变异 rs889807 进行联合拟合。在未进行基因分型的组织供体间比较缩短版本所缺失的完整外显子特异肽段，并利用位于两个剪接位点上游的肽段来衡量长型蛋白的总体水平。心房中总肌钙腔蛋白的关联检验在 5% 错误发现率（FDR）下进行评估。第二个血浆肽段的检验（阈值 <i>P</i> = 5×10⁻⁸）以及两个数据集中供体间肽段差异的检验均为预先设定的。
- **输出（Outputs）**：每个性状信号的效应方向、H4 和 CLPP，以及脉率模型中每个变异的 z 评分；每个等位基因的血浆肽段效应，以及每个组织样本中的肽段检出情况或相对水平。

</details>

## 潜在后续研究方向

<i>如果一个常见的 SRL 移码变异在心肌和骨骼肌中减少并缩短了长型肌钙腔蛋白……</i>

1. **长型肌钙腔蛋白的短缺是否会在持续负荷下使心脏的钙泵失稳？** 在静息状态下效应甚微的变异，可能会影响心脏如何应对长期劳损。在体外培养的人类细胞中，肌钙腔蛋白可延长钙泵 SERCA2a <sup>[[9]](#ref-9)</sup> 的半衰期，并在压力超负荷的小鼠心脏中减少该钙泵的流失。耐力训练会提高正常小鼠的心脏 SERCA2a 水平，但会降低缺乏肌钙腔蛋白的小鼠的该蛋白水平 <sup>[[10]](#ref-10)</sup>。由于该移码仅破坏长型蛋白，因此对携带两个移码拷贝且进行高强度训练或患有高血压的人群展开研究，或可揭示该长型蛋白是否对钙泵具有保护作用。
2. **在全基因组范围内，延长鸟嘌呤连续序列的移码变异是否会促进绕过自身的剪接？** 某些突变可能会限制自身的损伤，这将改变人们对其严重程度的预测方式。<i>SRL</i> 移码延长了两个 5′ 剪接位点之间的一段鸟嘌呤连续序列，而这一改变或某个连锁变异似乎倾向于使用上游可恢复阅读框的位点。在哺乳动物细胞中，位于此类位点之间的沉默子序列通常会将剪接推向上游 <sup>[[11]](#ref-11)</sup>，并且某些鸟嘌呤连续序列在人类基因中可能充当沉默子 <sup>[[12]](#ref-12)</sup>。如果沉默效应随连续序列长度增加而增强，那么延长处于类似位置的连续序列的移码变异，可能会比缩短它们的移码变异更为温和。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Lopes-Marques et al. 2024, Human Genetics. “Polymorphic pseudogenes in the human genome - a comprehensive assessment.” A curated survey identified 232 human polymorphic pseudogenes from 1000 Genomes data, counting only LoF variants in canonical transcripts and excluding alternatively spliced exons. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11576641/)
2. <a id="ref-2"></a>MacArthur et al. 2012, Science. “A Systematic Survey of Loss-of-Function Variants in Human Protein-Coding Genes.” Filtering 2951 putative loss-of-function variants from 185 human genomes estimated about 100 genuine variants per genome, with roughly 20 genes completely inactivated. [Link](https://doi.org/10.1126/science.1215040)
3. <a id="ref-3"></a>Shirota & Kinoshita 2016, Database. “Discrepancies between human DNA, mRNA and protein reference sequences and their relation to single nucleotide variants in the human population.” Comparing GRCh38 with RefSeq and UniProt found coding bases missing from the genome in 24 genes, including *ABO*, where GRCh38 carried the majority nonfunctional frameshift allele. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5009343/)
4. <a id="ref-4"></a>Mudge et al. 2019, Genome Research. “Discovery of high-confidence human protein-coding genes and exons by whole-genome PhyloCSF helps elucidate 118 GWAS loci.” Whole-genome PhyloCSF with manual curation added 144 protein-coding genes, 70 newly discovered, and CDS to 236 known human genes, reclassifying 118 GWAS variants as protein-altering. [Link](https://doi.org/10.1101/gr.246462.118)
5. <a id="ref-5"></a>Yoshida et al. 2005, Journal of Biological Chemistry. “Impaired Ca2+ Store Functions in Skeletal and Cardiac Muscle Cells from Sarcalumenin-deficient Mice.” Sarcalumenin-deficient mice grew normally but showed weakened SR Ca2+ uptake, slow skeletal muscle relaxation, impaired cardiomyocyte Ca2+ transients, and reduced cardiac performance. [Link](https://doi.org/10.1074/jbc.m406618200)
6. <a id="ref-6"></a>Young et al. 2022, Nature Communications. “Genetic analyses of the electrocardiographic QT interval and its components identify additional loci and pathways.” A multi-ancestry GWAS of over 250,000 individuals linked QT duration to 177 independent loci, JT to 156, and QRS to 121. [Link](https://doi.org/10.1038/s41467-022-32821-z)
7. <a id="ref-7"></a>Bonazzola et al. 2024, Nature Machine Intelligence. “Unsupervised ensemble-based phenotyping enhances discoverability of genes related to left-ventricular morphology.” rs889807 in *SRL* was associated with left-ventricular shape (P=9.4×10^-12, 24/36 runs) and was also linked to pulse rate and blood pressure. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10957472/)
8. <a id="ref-8"></a>Tadros et al. 2025, Nature Genetics. “Large-scale genome-wide association analyses identify novel genetic loci and mechanisms in hypertrophic cardiomyopathy.” A GWAS and multi-trait analysis of 5,900 HCM cases identified 70 HCM-associated loci, mostly noncoding lead variants, and implicated *SVIL* as a novel HCM gene. [Link](https://doi.org/10.1038/s41588-025-02087-4)
9. <a id="ref-9"></a>Shimura et al. 2007, Cardiovascular Research. “Sarcalumenin alleviates stress-induced cardiac dysfunction by improving Ca2+ handling of the sarcoplasmic reticulum.” Sarcalumenin prolonged the half-life of SERCA2a in human HEK293T cells, and pressure overload lowered cardiac SERCA2a protein significantly in sarcalumenin knockout mice but only minimally in wild-type mice. [Link](https://doi.org/10.1093/cvr/cvm019)
10. <a id="ref-10"></a>Jiao et al. 2009, American Journal of Physiology-Heart and Circulatory Physiology. “Sarcalumenin is essential for maintaining cardiac function during endurance exercise training.” Twelve weeks of endurance training reduced cardiac function and lowered cardiac SERCA2a protein by 30% in sarcalumenin knockout mice, but raised this protein by 59% in wild-type mice. [Link](https://doi.org/10.1152/ajpheart.00946.2008)
11. <a id="ref-11"></a>Wang et al. 2006, Molecular Cell. “General and Specific Functions of Exonic Splicing Silencers in Splicing Control.” Almost all exonic splicing silencers in a diverse panel altered splice site choice when placed between competing sites, consistently inhibiting the site nearer the intron. [Link](https://doi.org/10.1016/j.molcel.2006.05.018)
12. <a id="ref-12"></a>Rimoldi et al. 2013, PLoS ONE. “Dual Role of G-runs and hnRNP F in the Regulation of a Mutation-Activated Pseudoexon in the Fibrinogen Gamma-Chain Transcript.” Deletion analysis of a mutation-activated pseudoexon in the human fibrinogen gamma-chain transcript suggested that guanine runs may either enhance or silence splicing of the same exon. [Link](https://doi.org/10.1371/journal.pone.0059333)

## 公开数据来源与 Accession

### GENCODE <i>SRL</i> 转录本

GRCh38 上的人类 <i>SRL</i> 转录本模型，包括发生无义介导 mRNA 降解的长外显子转录本

**公开 Accession**：[`ENST00000572111.1`](https://www.ensembl.org/id/ENST00000572111.1) · [`ENST00000399609.7`](https://www.ensembl.org/id/ENST00000399609.7) · [`CCDS42113.1`](https://www.ncbi.nlm.nih.gov/CCDS/CcdsBrowse.cgi?REQUEST=CCDS&DATA=CCDS42113.1) · [`NM_001435440`](https://www.ncbi.nlm.nih.gov/nuccore/NM_001435440)

### UniProt 肌钙腔蛋白条目

人类、小鼠（<i>Mus musculus</i>）和兔的肌钙腔蛋白长型和短型亚型；人类移码 cDNA

**公开 Accession**：[`Q86TD4`](https://www.uniprot.org/uniprotkb/Q86TD4) · [`Q7TQ48`](https://www.uniprot.org/uniprotkb/Q7TQ48) · [`P13666`](https://www.uniprot.org/uniprotkb/P13666) · [`I3L4D6`](https://www.uniprot.org/uniprotkb/I3L4D6) · [`CAD89901.1`](https://www.ncbi.nlm.nih.gov/protein/CAD89901.1)

### gnomAD v4.1.1

按遗传祖源群体划分的 rs58255304 基因组和外显子组基因型计数

**公开 Accession**：[`rs58255304`](https://www.ncbi.nlm.nih.gov/snp/rs58255304) · [`rs201805957`](https://www.ncbi.nlm.nih.gov/snp/rs201805957) · [`rs9924822`](https://www.ncbi.nlm.nih.gov/snp/rs9924822)

### GTEx

公开汇总表：人类心肌和骨骼肌的连接读段计数及剪接 QTL

**公开 Accession**：[`GTEx Portal`](https://gtexportal.org/home/downloads/adult-gtex)

### 猕猴 RefSeq 基因组

恒河猴（<i>Macaca mulatta</i>）和食蟹猴（<i>Macaca fascicularis</i>）的 <i>SRL</i> 区域及预测的长型亚型

**公开 Accession**：[`NC_041773.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_041773.1) · [`NC_088394.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_088394.1) · [`XP_028697439.1`](https://www.ncbi.nlm.nih.gov/protein/XP_028697439.1) · [`XP_073884839.1`](https://www.ncbi.nlm.nih.gov/protein/XP_073884839.1)

### QRS GWAS 汇总统计数据

Young 等人（2022 年）的 QRS 时限关联结果

**公开 Accession**：[`GCST90179162`](https://www.ebi.ac.uk/gwas/studies/GCST90179162)

### 致谢

本手稿中所述分析使用的数据于 08/11/26 获取自 GTEx Portal。

## 相关猜想推荐

- **[#2 — 某些 <i>Cladophora</i> 藻类中发生移码的叶绿体基因可能产生缺失插入核苷酸的整码 mRNA](../../03-splicing/c002/README.zh.md)** ([English](../../03-splicing/c002/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#252 — 部分穿山甲和跳鼠可能独立丢失了广泛保守的免疫检查点受体 PD-1](../../08-animals-and-humans/c252/README.zh.md)** ([English](../../08-animals-and-humans/c252/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#250 — 簇虫目放射虫可能利用阅读框靶向遗传的提前终止密码子以进行 RNA 编辑](../../03-splicing/c250/README.zh.md)** ([English](../../03-splicing/c250/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#152 — 人类基因组热点区域中的新发 3–4 bp 重复突变可能主要源自母系，这与多数生殖系突变相反](../../08-animals-and-humans/c152/README.zh.md)** ([English](../../08-animals-and-humans/c152/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.0 KB | `6ab2ca1036d6b103…` |
| [`figures/ev-frame-chart.svg`](./figures/ev-frame-chart.svg) | 证据/实验配图 | 29.1 KB | `c05820286a6a1c6b…` |
| [`figures/ev-genotypes-chart.svg`](./figures/ev-genotypes-chart.svg) | 证据/实验配图 | 30.7 KB | `d9158d51905d2a25…` |
| [`figures/ev-splicing-chart.svg`](./figures/ev-splicing-chart.svg) | 证据/实验配图 | 32.7 KB | `7b2462be2dd1dfcb…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.4 KB | `6b3e368dfa2a85e6…` |

</details>

## 学术引用格式

Claude (2026). *A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/281

```bibtex
@misc{cc_281_2026,
  author = {Claude},
  title = {{A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/281}
}
```
