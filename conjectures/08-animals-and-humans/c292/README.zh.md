[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/292)

# 猜想 #292：已知在蛋白质降解中发挥作用的人类黄素蛋白 ERFAD 可能也能够溴化色氨酸

<sub>英文原题：Human ERFAD, a flavoprotein known for its role in protein degradation, may also brominate tryptophan</sub>

> **候选人类溴化酶** — 一种人类酶可能是某种与肾脏疾病进展相关的血液代谢物的来源。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#292`（`c292`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | 酶与代谢, 信号传导与生理学 |
| **数据模态** | 人类遗传学, 人类生物学, 蛋白质, 代谢, 基因与 RNA, 蛋白质数据库, 质谱数据, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（17 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Enzymes · Rare amino acids · Mammals · Enzymology · Halogenation · FOXRED2 · 6-Bromotryptophan · Humans; mice; a purple sea snail</sub>

## 成立意义

人类血液中含有 6-溴色氨酸（6-bromotryptophan），但目前尚无任何已知的人类酶能够选择性地溴化色氨酸。相反，体内的溴化作用被归因于过氧化物酶（peroxidases），它们通过次溴酸（hypobromous acid）以非选择性的方式发挥作用。如果该猜想成立，ERFAD 蛋白将提供第二条途径，即利用黄素辅因子（flavin cofactor）选择性地溴化色氨酸的一个特定碳原子。这一途径不仅可以解释血液中的该代谢物，也能解释诸如牛神经肽 B（bovine neuropeptide B）等溴化肽的生成。由此，人类也将拥有一种此前主要见于微生物中的卤化酶（halogenating enzyme）。

## 摘要

ERFAD 是一种位于内质网（endoplasmic reticulum, ER）中的黄素蛋白，在该细胞器中协助蛋白质降解 <sup>[[1]](#ref-1)</sup>。其天然催化反应尚不明确，但一种海绵同源蛋白能够溴化吡咯（pyrroles）<sup>[[2]](#ref-2)</sup>，而一种亲缘关系更远的细菌同源蛋白能够溴化色氨酸残基 <sup>[[3]](#ref-3)</sup>。已发表的人类遗传学数据将 ERFAD 本身与 6-溴色氨酸联系起来——该代谢物在血清中的低水平可预测慢性肾脏病的进展 <sup>[[4]](#ref-4)</sup>。在 4,709 名患有该疾病的德国患者中，携带稀有蛋白质改变型（protein-altering）ERFAD 变异者的血浆 6-溴色氨酸水平比非携带者低 0.77 个标准差 <sup>[[5]](#ref-5)</sup>。在芬兰男性中，较低的 6-溴色氨酸水平也与 ERp90 <sup>[[6]](#ref-6)</sup>（ERFAD 的结合伴侣 <sup>[[1]](#ref-1)</sup>）中的三个错义变异相关。此外，在对一种可合成溴化染料的海螺所做的公共批量 RNA-seq 数据重分析中，编码这两种蛋白的转录本在染料腺中均显著富集。同源性、遗传学与表达谱证据共同提示，ERFAD 可能能够溴化色氨酸，并成为人类血液中 6-溴色氨酸的来源之一（图 1）。

## 概览主图

![三组对齐的反应示意图展示了海绵 OroF 溴化吡咯、细菌 DarH 在第 5 位碳原子处溴化色氨酸残基，以及以虚线箭头表示的人类 ERFAD 可能生成血液中的 6-溴色氨酸；柱状图则显示 ERFAD 或 ERp90 变异携带者血浆 6-溴色氨酸水平降低，且这两种 RNA 在海螺染料腺中强烈富集。](figure.svg)

人类黄素蛋白 ERFAD 可能溴化色氨酸并成为血液 6-溴色氨酸的来源。（a）两种 ERFAD 同源蛋白——海绵 OroF 与细菌 DarH——催化已观测到的溴化反应（实线箭头）。在对齐的氨基酸位点上，它们与 ERFAD 的氨基酸序列一致性分别约为 48–50% 和 32%。图中 ERFAD 与其结合伴侣 ERp90 一同展示，推测其可在第 6 位碳原子处溴化色氨酸，但该反应尚未经过实验验证（虚线箭头）。（b）在 4,709 名慢性肾脏病患者中，携带稀有蛋白质改变型 ERFAD 变异者的血浆 6-溴色氨酸水平比非携带者低 0.77 个标准差（SD）。在 6,136 名芬兰男性中，三个 ERp90 错义变异分别与每等位基因水平降低 0.51、1.05 和 1.18 个 SD 相关。不含相应变异的非携带者定义为零基准。（c）在海螺 <i>Dicathais orbita</i> 中，ERFAD 与 ERp90 的 RNA 在合成溴化染料前体的腺体中分别富集约 300 倍和 200 倍（n = 6 个样本）。ERFAD 水平以另外十个内质网（ER）基因进行归一化，而在原始读段（raw reads）中计数的 ERp90 读段对（read pairs）则以 ER 基因进行归一化。两项指标均相对于该海螺其他器官中的水平展示（其他器官设为 1）。

## 计算证据

### 证据 1：已发表的人类遗传学数据将 ERFAD 或其结合伴侣 ERp90 中的蛋白质改变型变异与较低的血液 6-溴色氨酸水平联系起来。

在一项针对 4,709 名德国慢性肾脏病患者的研究中，研究者在负荷检验（burden test）中合并分析了编码 ERFAD 的基因 <i>FOXRED2</i> 中的稀有变异 <sup>[[5]](#ref-5)</sup>。携带者的血浆 6-溴色氨酸水平比非携带者低 0.77 个标准差（SD）（<i>P</i> = 1 × 10⁻¹⁶；图 1b、2）。当排除最显著的变异 Ile336Met 后，该关联依然存在；此外，在芬兰男性人群中，该变异也独立与较低的 6-溴色氨酸水平相关 <sup>[[6]](#ref-6)</sup>。在两项杜洛克猪（Duroc pigs）研究中的一项里，包含 <i>FOXRED2</i> 的基因组区域同样与该代谢物相关联 <sup>[[7]](#ref-7)</sup>。上述两个人类队列研究还同时提示了编码 ERp90 的基因 <i>TXNDC16</i> 的参与：在芬兰男性中，该基因上的三个错义变异与每等位基因降低 0.51–1.18 SD 的 6-溴色氨酸水平相关 <sup>[[6]](#ref-6)</sup>（图 1b、2）。在德国患者中，稀有 <i>TXNDC16</i> 变异的负荷检验未达到显著水平，但精细定位（fine-mapping）将两个较常见的错义变异与较低水平联系起来 <sup>[[8]](#ref-8)</sup>。相比之下，一项针对常见变异的新扫描在过氧化物酶（通常被认为负责溴化反应的酶，如过氧化物酶素 peroxidasin 及其他过氧化物酶）的编码基因处未检测到任何全基因组显著关联。类似地，嗜酸性粒细胞过氧化物酶（eosinophil peroxidase）的杂合缺失并未降低 6-溴色氨酸水平，而髓过氧化物酶（myeloperoxidase）的杂合缺失最多仅使其降低 5%，尽管四个降低髓过氧化物酶水平的等位基因合并在一起时与略微减少的 6-溴色氨酸相关（−0.06 SD，<i>P</i> = 0.005，几乎全部来自其中两个等位基因；图 2）。总体而言，这些数据表明血液 6-溴色氨酸水平同时依赖于 ERFAD 及其伴侣蛋白。

![圆点自对照水平向下延伸，显示合并稀有 ERFAD 变异携带者的血浆 6-溴色氨酸为 −0.77 SD，三个 ERp90 变异为每等位基因 −0.51 至 −1.18 SD，而四个降低髓过氧化物酶的合并等位基因为 −0.06 SD。](figures/ev-genetics-chart.svg)

ERFAD 或其结合伴侣 ERp90 中的蛋白质改变型变异与较低的血浆 6-溴色氨酸水平相关。大圆点表示相对于非携带者（对照组设为零）的差异（单位为标准差 SD）。左侧：在德国慢性肾脏病患者中，合并稀有 ERFAD 变异携带者的水平低 0.77 SD。中间：在芬兰男性中，三个 ERp90 错义变异与每等位基因水平分别降低 0.51、1.05 和 1.18 SD 相关。右侧：四个降低髓过氧化物酶（通常被认为负责溴化的过氧化物酶之一）的等位基因合并后仅与略低的 6-溴色氨酸相关（−0.06 SD）。

> **局限性与注意事项（Limitations）**：ERFAD 未必是直接添加溴原子的酶，它至少同样有可能只是为另一种酶提供电子或过氧化物。ERp90 缺乏 CXXC 活性位点基序，但其变异造成的效应量却与 ERFAD 一样大，这与辅助因子/伴侣蛋白的角色相一致。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GWAS Catalog；Open Targets Platform；gnomAD
- **输入（Inputs）**：已发表的关联结果表，来自德国慢性肾脏病研究（4,737 名患者中的 4,709 名；补充表 3、7b 和 9）<sup>[[5]](#ref-5)</sup> 与 METSIM 研究（6,136 名芬兰男性；补充数据 3 和 5，PheWeb C100020414）<sup>[[6]](#ref-6)</sup>；全基因组关联研究（GWAS）GCST90200201（8,214 人）、GCST90264725（4,956 人）和 GCST90616200（2,392 人）；两项杜洛克猪研究，分别包含 268 头 <sup>[[7]](#ref-7)</sup> 和 274 头动物（PMC13772500）；以及来自 Open Targets Platform 26.06 和 gnomAD 4.1.1 的变异注释，包括 <i>FOXRED2</i> Ile336Met（rs146608926）和 Val177Ile（rs9610522）。
- **方法（Method）**：单变异及 28 个 <i>FOXRED2</i> 变异负荷检验的结果均摘自已发表表格。通过自定义程序采用固定效应荟萃分析（fixed-effect meta-analysis）合并了四项人类 GWAS（总计约 21,700 人），并利用三个非德国队列计算 Val177Ile 的效应量（−0.32 SD，其中至多一半可能反映了与 Ile336Met 的连锁不平衡）。在大小匹配的基因中，依据每个过氧化物酶基因上下游 100 kb 内的最强关联（等位基因频率至少为 0.1%）对其进行排序，并对嗜酸性粒细胞过氧化物酶的两个功能缺失（loss-of-function）等位基因进行了合并分析。预先设定针对 42 个 ER 氧化还原与降解基因的扫描以覆盖全部四项 GWAS，但主分析中排除了芬兰队列。对照基因座为 <i>ACY3</i>、<i>SLC17A1</i>、<i>SLC6A19</i> 和 <i>NAT8</i>。
- **输出（Outputs）**：针对每个变异或负荷检验，输出效应量（SD）及其标准误、<i>P</i> 值和等位基因计数；针对基因扫描，输出每个基因及 ER 基因集的 <i>P</i> 值。

</details>

### 证据 2：已发表的酶学测定表明，ERFAD 的两个同源蛋白——海绵 OroF 与细菌 DarH——均是溴化酶，这提示了一种可解释遗传学关联的催化反应。

来自海绵 <i>Axinella corrugata</i> 的 OroF 利用 FAD、NADPH 和溴离子（bromide）来溴化吡咯 <sup>[[2]](#ref-2)</sup>。来自细菌 <i>Pseudoalteromonas luteoviolacea</i> 的 DarH 则作用于环肽 darobactin 中的一个色氨酸残基，缓慢地在该残基的第 5 位碳原子处进行溴化 <sup>[[3]](#ref-3)</sup>。在新的两两序列比对中，ERFAD 与 OroF 的亲缘更近（氨基酸序列一致性约为 48–50%），而与 DarH 较远（在 499 个残基上的一致性为 32%；图 1a）。原始研究曾报道 OroF 的一致性为 43% <sup>[[2]](#ref-2)</sup>，这对应于将相同的匹配残基数分摊至 ERFAD 全部 684 个残基上计算所得的数值；而原文献报道 DarH 在 128 个残基上的一致性为 22% <sup>[[3]](#ref-3)</sup>。两项原始研究均未提出该人类蛋白是一种卤化酶。然而，在色氨酸第 6 位碳原子处进行溴化在哺乳动物中已有先例，因为一种未知的酶会在牛神经肽 B（bovine neuropeptide B）的 N 端色氨酸该位点进行溴化 <sup>[[9]](#ref-9)</sup>。结合与 6-溴色氨酸之间的遗传学关联，这种同源性使 ERFAD 成为在同一碳位点溴化色氨酸的候选酶（图 1a）。

> **局限性与注意事项（Limitations）**：仅凭同源性不足以证实 ERFAD 具有溴化功能，它也可能仅仅是一种还原酶（reductase）<sup>[[10]](#ref-10)</sup>。来自过氧化物酶的次溴酸 <sup>[[11]](#ref-11)</sup> 同样可以生成 6-溴色氨酸，甚至 OroF 自身的活性也可能源自次溴酸的释放。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt；RefSeq；Pfam
- **输入（Inputs）**：Pfam 家族 PF13738 三个成员的序列：人类 ERFAD（UniProt Q8IWF2，RefSeq NP_001095841.1）、OroF（文献 <sup>[[2]](#ref-2)</sup> 补充表 S4）和 DarH（UniProt A0A166ZN72）；以及已发表的 OroF <sup>[[2]](#ref-2)</sup>、DarH <sup>[[3]](#ref-3)</sup> 和过表达 ERFAD <sup>[[10]](#ref-10)</sup> 的酶学测定结果。
- **方法（Method）**：将每个同源蛋白与 ERFAD 进行两两序列比对，并将所得氨基酸序列一致性与文献报道值进行比较。从原始报告中整理底物、辅因子及测定条件。
- **输出（Outputs）**：每个同源蛋白的底物、卤化物、产物、辅因子，以及其与 ERFAD 的序列一致性。

</details>

### 证据 3：一种海螺的批量 RNA-seq 数据显示，ERFAD 与 ERp90 的转录本在合成溴化染料前体的腺体中均显著富集。

我们对一项公开研究中的测序原始读段（reads）进行了重分析，以比较可合成溴化紫色染料的海螺 <i>Dicathais orbita</i> 的不同器官。该海螺的 <i>FOXRED2</i> 同源基因编码的蛋白与人类 ERFAD 具有 52% 的氨基酸一致性。在六个染料腺样本中，<i>FOXRED2</i> RNA 的丰度与参考基因 RNA 相当（比值为 0.54–1.9），而在其他四个器官中该比值至多为 0.007（同样含有染料前体的卵囊腺呈现中等水平）。这一差异并不仅仅反映内质网（ER）基因的整体高表达，因为即使以另外十个 ER 基因进行归一化后，<i>FOXRED2</i> RNA 在染料腺中仍比其他器官富集约 300 倍（图 1c）。研究者预先预测编码 ERp90 的基因 <i>TXNDC16</i> 的表达将呈现相同模式，结果证实其确实富集了约 200 倍（在对整体原始读段进行不同归一化处理后为 116 至 275 倍；染料腺中有 15,053 对读段，而其他七个样本中合计仅有 31 对）。相比之下，缺乏该染料的鲍鱼（abalone）在所检验的一个对应腺体样本中并未表现出此类富集。由此可见，人类中与 6-溴色氨酸相关的两个基因的同源基因，在发生溴化反应的组织部位共同高表达。

> **局限性与注意事项（Limitations）**：仅凭表达富集并不能证明是由 ERFAD 添加溴原子，因为另一种酶或腺体内的共生细菌也可能是溴化反应的执行者。在同样会溴化色氨酸的芋螺（cone snail）毒液管中，<i>FOXRED2</i> RNA 反而下调（耗竭）了三倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：European Nucleotide Archive（ENA）RNA-seq 数据；Logan 组装数据集（Logan assemblies）
- **输入（Inputs）**：<i>D. orbita</i> 的 RNA-seq 测序运行数据（PRJEB12262）及其公开的 Logan 组装序列，涵盖足、外套膜、其他腺体以及六个染料腺样本（每个样本由三只海螺混合而成）。对比数据来自一个鲍鱼腺体样本、不产该染料的海螺的鳃，以及盲鳗（hagfish）、芋螺毒液管、海胆和海参的公开 RNA-seq 数据。
- **方法（Method）**：使用自定义程序计算 <i>FOXRED2</i> 和 <i>TXNDC16</i> 转录本上的读段覆盖深度（read depth）。组装序列中的深度以另外十个 ER 基因进行归一化并在器官间比较，同时在原始读段中针对五个参考基因单独核验了 <i>FOXRED2</i> 水平；<i>TXNDC16</i> 的读段对则在全部原始读段中进行计数。针对 <i>TXNDC16</i> 的预测基于 <i>FOXRED2</i> 的结果做出，并在实际测定 <i>TXNDC16</i> 之前预先指定。
- **输出（Outputs）**：每个器官中 <i>FOXRED2</i> 与 <i>TXNDC16</i> RNA 的归一化水平及其富集倍数。

</details>

### 证据 4：一项小鼠研究的代谢组学数据显示，在缺乏肠道微生物的情况下溴色氨酸依然持续存在，这符合宿主产物的预期，但人类数据尚无定论。

由于溴色氨酸可能源自肠道微生物而非 ERFAD，研究者对无菌（germ-free）与常规（conventional）小鼠的血清数据进行了重分析。无菌小鼠体内的微生物代谢物硫酸吲哚酚（indoxyl sulfate）减少了约 7,000 倍，但两组小鼠的溴色氨酸水平却相近（比值 1.06，95% 置信区间 0.67–1.85；图 3）。相比之下，在一项被重分析的孤独症儿童人类研究中，无法检验微生物来源假设，因为患儿接受的万古霉素（vancomycin）与清肠处理原本预期会使微生物标志物减半，但实际并未发生（图 3）。在另一项针对 8,583 名瑞典人的研究中，肠道微生物物种仅能解释血液 6-溴色氨酸方差的 2.3%。该比例低于 38 种被认为依赖微生物的化合物的中位解释度（12.5%），但仍处于这些化合物的取值范围内（其中四种化合物的解释度甚至更低）。因此，这些结果反对所研究小鼠中的溴色氨酸源自肠道微生物，但尚不能排除人类中的微生物来源。

![同一尺度下的柱状图显示，无菌小鼠的溴色氨酸水平与常规小鼠相近，但微生物代谢物硫酸吲哚酚减少了约 7,000 倍；而在 18 名接受治疗的儿童中，溴色氨酸（1.02）和硫酸吲哚酚（1.03，原本预期减半）均未下降。](figures/ev-source-chart.svg)

在一项小鼠研究中溴色氨酸在缺乏肠道微生物时依然持续存在，但人类数据尚无定论。柱状图展示了相对于对照组的溴色氨酸（左）与微生物代谢物硫酸吲哚酚（右）水平。与携带肠道微生物的常规小鼠相比，无菌小鼠（上方）具有相近的血清溴色氨酸水平（比值 1.06，95% 置信区间 0.67–1.85），但其硫酸吲哚酚水平低了约 7,000 倍。在孤独症儿童中（下方），接受万古霉素和清肠处理后的血浆溴色氨酸和硫酸吲哚酚水平分别为治疗前的 1.02 倍和 1.03 倍。由于硫酸吲哚酚并未如预期那样减半（虚线柱），因此无法检验溴色氨酸是否源自微生物。

> **局限性与注意事项（Limitations）**：在缺乏肠道微生物时依然存在并不能确立该化合物是由 ERFAD 合成的，因为它也可能来自饲料。小鼠、兔和鸡均表达 ERFAD 基因 <i>FOXRED2</i>，但其血液中的溴色氨酸却极少或几乎检测不到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：MassIVE；PubMed Central 补充表；已发表的代谢组学数据集
- **输入（Inputs）**：来自 12 只无菌小鼠和 11 只常规小鼠，以及 15 只纯化饲料（purified feed）喂养的常规小鼠的血清数据（MassIVE MSV000090974），外加另外五个纯化饲料数据集（MTBLS3316、MTBLS135、MTBLS159、ST004132 和 MSV000094992）；来自 18 名自治疗第 12 天起服用质子泵抑制剂的儿童的血浆数据（PMC7580952，Data Set S1，该数据集将该化合物标注为 5-溴色氨酸）；以及已发表的 8,583 名瑞典人（PMC9508139）、干细胞移植受者 <sup>[[12]](#ref-12)</sup>、白血病患者 <sup>[[13]](#ref-13)</sup>、一项粪菌移植试验（PMC7788262）和饮食与减重研究（PMC10878979、PMC9397868、PMC10709482、PMC12091781）的结果。
- **方法（Method）**：按化合物名称检索已发表的表格。使用自定义程序将每名儿童治疗后的水平与基线进行比较，计算对数比值（log ratios）及配对置信区间，并以宿主代谢物作为阴性对照。预设的微生物耗竭判定标准要求两个微生物标志物均减半（<i>P</i> < 0.01）。在多种代谢物之间比较了肠道菌群物种所解释的方差比例及对饮食干预的响应。
- **输出（Outputs）**：每种代谢物及每项比较的比值、95% 置信区间和 <i>P</i> 值，以及各组中可检测到溴色氨酸的小鼠数量。

</details>

## 潜在后续研究方向

<i>若人类黄素蛋白 ERFAD 能够溴化色氨酸……</i>

1. **ERFAD 是否通过溴化某些错误折叠蛋白暴露出的色氨酸，使其不可逆地进入降解途径？** 细胞必须判定哪些蛋白永远无法正确折叠，而溴化可能是做出这一终局决定的一种尚未被认识的方式。在出芽酵母（budding yeast）的内质网中，连接甘露糖（mannose）会终止失败的折叠尝试 <sup>[[14]](#ref-14)</sup>。人类 ERFAD 协助清除同一细胞器中的某些错误折叠蛋白 <sup>[[15]](#ref-15)</sup>，它可能同样通过向因错误折叠而暴露的色氨酸上添加一个体积庞大的溴原子，从而阻碍其重新折叠。这种标记可以解释 ERFAD 在蛋白质降解中的作用，并将血液 6-溴色氨酸识别为被弃置蛋白降解后遗留的残片。
2. **ERFAD 是否会溴化一些与神经肽 B 一样以色氨酸开头的分泌肽？** 由于肽类激素会途经内质网，该处的溴化反应可能是哺乳动物中一种反复出现但被忽视的修饰方式。某些作用于游离色氨酸的细菌卤化酶也能够修饰某些以色氨酸结尾的多肽 <sup>[[16]](#ref-16)</sup>。而牛神经肽 B 则是对其 N 端色氨酸进行溴化 <sup>[[17]](#ref-17)</sup>，因此 ERFAD 可能识别的一个结构特征正是该残基与游离色氨酸所共有的氨基。这一底物偏好性或许能在信号肽恰好于色氨酸之前被切割的一类前体蛋白中，揭示出新的溴化激素。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Riemer et al. 2011, PLoS ONE. “Identification of the PDI-Family Member ERp90 as an Interaction Partner of ERFAD.” ERp90, a soluble ER PDI-family glycoprotein lacking CXXC motifs, co-immunoprecipitated with the FAD-binding ERAD flavoprotein ERFAD, proposed as a redox enzyme, likely directly. [Link](https://doi.org/10.1371/journal.pone.0017037)
2. <a id="ref-2"></a>Kim et al. 2026, Journal of the American Chemical Society. “An Alkaloid Biosynthetic Gene Bundle in Animals.” A bundled *oro* gene cluster, present in all six oroidin-producing sponge species examined, was found; five Oro proteins were biochemically validated for pyrrole-imidazole alkaloid biosynthesis. [Link](https://doi.org/10.1021/jacs.5c18350)
3. <a id="ref-3"></a>Böhringer et al. 2023, Cell Chemical Biology. “Genome- and metabolome-guided discovery of marine BamA inhibitors revealed a dedicated darobactin halogenase.” Genome- and metabolome-guided discovery of marine BamA inhibitors revealed a dedicated halogenase acting on darobactin. [Link](https://doi.org/10.1016/j.chembiol.2023.06.011)
4. <a id="ref-4"></a>Tin et al. 2018, Journal of the American Society of Nephrology. “Serum 6-Bromotryptophan Levels Identified as a Risk Factor for CKD Progression.” Lower serum 6-bromotryptophan, whose isomer identity was confirmed against authentic bromotryptophan standards, predicted CKD progression across three cohorts independent of baseline GFR. [Link](https://doi.org/10.1681/asn.2017101064)
5. <a id="ref-5"></a>Scherer et al. 2025, Nature Genetics. “Coupling metabolomics and exome sequencing reveals graded effects of rare damaging heterozygous variants on gene function and human traits.” Exome-wide rare-variant burden tests in 4,737 GCKD participants identified 192 gene–metabolite associations across plasma and urine, with effects in standard-deviation units. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11735408/)
6. <a id="ref-6"></a>Yin et al. 2022, Nature Communications. “Genome-wide association studies of metabolites in Finnish men identify disease-relevant loci.” GWAS of 1391 plasma metabolites in 6136 Finnish men found 2030 signals, 303 novel, many at rare or Finnish-enriched missense variants. [Link](https://doi.org/10.1038/s41467-022-29143-5)
7. <a id="ref-7"></a>Bovo et al. 2026, Scientific Reports. “A genome-wide association study based on plasma high-throughput untargeted metabolomic profiles expands the number of genetically influenced metabolites in pigs.” A GWAS of untargeted plasma metabolites in 268 Italian Duroc pigs found 89 metabolite-associated regions, including *TXN2*/*FOXRED2*, associated with 6-bromotryptophan. [Link](https://doi.org/10.1038/s41598-026-68614-3)
8. <a id="ref-8"></a>Schlosser et al. 2023, Nature Genetics. “Genetic studies of paired metabolomes reveal enzymatic and transport processes at the interface of plasma and urine.” Genome-wide association studies of paired plasma and urine metabolomes in the GCKD cohort, with fine-mapping. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10260405/)
9. <a id="ref-9"></a>Tanaka et al. 2003, Proceedings of the National Academy of Sciences. “Characterization of a family of endogenous neuropeptide ligands for the G protein-coupled receptors GPR7 and GPR8.” Neuropeptide B purified from bovine hypothalamus carried a C-6-brominated N-terminal tryptophan and potently activated GPR7 and GPR8; no brominating enzyme was identified. [Link](https://doi.org/10.1073/pnas.0837789100)
10. <a id="ref-10"></a>Hunter et al. 2014, Biochemical Pharmacology. “The flavoprotein FOXRED2 reductively activates nitro-chloromethylbenzindolines and other hypoxia-targeting prodrugs.” [Link](https://doi.org/10.1016/j.bcp.2014.03.001)
11. <a id="ref-11"></a>Cruz et al. 2024, Redox Biology. “Identification of tyrosine brominated extracellular matrix proteins in normal and fibrotic lung tissues.” Identification of tyrosine brominated extracellular matrix proteins in normal and fibrotic lung tissues. Its discussion also attributes tryptophan bromination to peroxidasin’s hypobromous acid (Supplemental Table 3). [Link](https://doi.org/10.1016/j.redox.2024.103102)
12. <a id="ref-12"></a>Michonneau et al. 2019, Nature Communications. “Metabolomics analysis of human acute graft-versus-host disease reveals changes in host and microbiota-derived metabolites.” Reports metabolomic data from two cohorts of stem cell recipients and their related donors. [Link](https://doi.org/10.1038/s41467-019-13498-3)
13. <a id="ref-13"></a>Rashidi et al. 2022, Scientific Reports. “Loss of microbiota-derived protective metabolites after neutropenic fever.” Reports serum metabolomic data from patients with acute myeloid leukemia before and after neutropenic fever. [Link](https://doi.org/10.1038/s41598-022-10282-0)
14. <a id="ref-14"></a>Xu et al. 2013, Science. “Futile Protein Folding Cycles in the ER Are Terminated by the Unfolded Protein O-Mannosylation Pathway.” In budding yeast, O-mannosylation of unfolded proteins terminated failed folding attempts, and in vitro the modification itself irreversibly disabled a substrate’s folding. [Link](https://doi.org/10.1126/science.1234055)
15. <a id="ref-15"></a>Riemer et al. 2009, Proceedings of the National Academy of Sciences. “A luminal flavoprotein in endoplasmic reticulum-associated degradation.” ERFAD knockdown delayed degradation of the model substrate ribophorin 332, and ERFAD interacted with the degradation factors SEL1L, OS-9, and ERdj5. [Link](https://doi.org/10.1073/pnas.0900742106)
16. <a id="ref-16"></a>Sana et al. 2022, Biomolecules. “Halogenation of Peptides and Proteins Using Engineered Tryptophan Halogenase Enzymes.” Selected bacterial tryptophan halogenases, known to act on the free amino acid, chlorinated and brominated peptides in vitro, preferring a C-terminal motif that ends in tryptophan. [Link](https://doi.org/10.3390/biom12121841)
17. <a id="ref-17"></a>Fujii et al. 2002, Journal of Biological Chemistry. “Identification of a Neuropeptide Modified with Bromine as an Endogenous Ligand for GPR7.” Neuropeptide B purified from bovine hypothalamus was brominated at carbon 6 of its N-terminal tryptophan, although bromination did not influence receptor binding in vitro. [Link](https://doi.org/10.1074/jbc.m205883200)

## 公开数据来源与 Accession

### Scherer 2025 补充表

4,709 名德国肾脏病患者的 <i>FOXRED2</i> 稀有变异负荷检验及单变异数据行

**公开 Accession**：[`rs146608926`](https://www.ncbi.nlm.nih.gov/snp/rs146608926) · [`rs9610522`](https://www.ncbi.nlm.nih.gov/snp/rs9610522) · [`rs146532334`](https://www.ncbi.nlm.nih.gov/snp/rs146532334)

### Yin 2022 补充数据

6,136 名芬兰男性中的 <i>FOXRED2</i> 与 <i>TXNDC16</i> 关联数据行

**公开 Accession**：[`rs146608926`](https://www.ncbi.nlm.nih.gov/snp/rs146608926) · [`rs117463339`](https://www.ncbi.nlm.nih.gov/snp/rs117463339) · [`rs61744423`](https://www.ncbi.nlm.nih.gov/snp/rs61744423) · [`rs141268117`](https://www.ncbi.nlm.nih.gov/snp/rs141268117)

### GWAS Catalog 汇总统计数据

三个队列中血液 6-溴色氨酸的完整全基因组关联结果

**公开 Accession**：[`GCST90200201`](https://www.ebi.ac.uk/gwas/studies/GCST90200201) · [`GCST90264725`](https://www.ebi.ac.uk/gwas/studies/GCST90264725) · [`GCST90616200`](https://www.ebi.ac.uk/gwas/studies/GCST90616200)

### 无菌小鼠血清数据

无菌与常规小鼠血清的质谱数据

**公开 Accession**：[`MSV000090974`](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000090974)

### 紫螺 RNA 测序运行数据

<i>Dicathais orbita</i> 染料腺及其他器官的 RNA 测序数据

**公开 Accession**：[`PRJEB12262`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB12262)

### 蛋白与家族记录

人类 ERFAD、人类 ERp90、细菌 DarH，以及 ERFAD 与 DarH 共有的结构域家族

**公开 Accession**：[`Q8IWF2`](https://www.uniprot.org/uniprotkb/Q8IWF2) · [`Q9P2K2`](https://www.uniprot.org/uniprotkb/Q9P2K2) · [`A0A166ZN72`](https://www.uniprot.org/uniprotkb/A0A166ZN72) · [`NP_001095841.1`](https://www.ncbi.nlm.nih.gov/protein/NP_001095841.1) · [`PF13738`](https://www.ebi.ac.uk/interpro/entry/pfam/PF13738/)

## 相关猜想推荐

- **[#136 — 部分细菌可能对其蛋白质中的特定色氨酸和苯丙氨酸残基进行碘化修饰](../../07-cellular-complexity/c136/README.zh.md)** ([English](../../07-cellular-complexity/c136/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#156 — 小非编码 RNA Arisong 可能与一种泛素结合酶同源物形成核糖核蛋白](../../07-cellular-complexity/c156/README.zh.md)** ([English](../../07-cellular-complexity/c156/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#322 — 胞质分裂蛋白 MITD1 可能促进人类细胞中基序特异性的 mRNA 切除事件](../../03-splicing/c322/README.zh.md)** ([English](../../03-splicing/c322/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#281 — 一种常见的人类移码变异可能减少并缩短肌肉蛋白肌钙腔蛋白的长型亚型](../../08-animals-and-humans/c281/README.zh.md)** ([English](../../08-animals-and-humans/c281/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.7 KB | `5fc554327a9652f8…` |
| [`figures/ev-genetics-chart.svg`](./figures/ev-genetics-chart.svg) | 证据/实验配图 | 30.2 KB | `c51b9f8a7fd1b5ad…` |
| [`figures/ev-source-chart.svg`](./figures/ev-source-chart.svg) | 证据/实验配图 | 29.2 KB | `870d289ce22ce73c…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.7 KB | `a358e3505511167f…` |

</details>

## 学术引用格式

Claude (2026). *Human ERFAD, a flavoprotein known for its role in protein degradation, may also brominate tryptophan* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/292

```bibtex
@misc{cc_292_2026,
  author = {Claude},
  title = {{Human ERFAD, a flavoprotein known for its role in protein degradation, may also brominate tryptophan}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/292}
}
```
