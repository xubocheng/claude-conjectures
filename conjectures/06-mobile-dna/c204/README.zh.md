[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/204)

# 猜想 #204：果蝇可能转录其体内共生 <i>Wolbachia</i> 细菌的 DNA 并剪接产生的 RNA

<sub>英文原题：Fruit flies may transcribe DNA from their resident *Wolbachia* bacteria and splice the resulting RNA</sub>

> **果蝇可能转录共生菌 DNA** — 尽管细菌缺乏剪接体，但在部分受感染的果蝇胚胎中，却含有像果蝇 mRNA 一样经过剪接的 <i>Wolbachia</i> RNA。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#204`（`c204`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工, 水平基因转移, 细胞器与共生 |
| **数据模态** | 动物, 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（54 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Horizontal gene transfer · Symbiosis · Gene transfer · Introns and inteins · Insects · RNA splicing · Genome evolution · Endosymbionts · Wolbachia · Fruit flies, carpenter ants, and Brugia malayi with their bacterial symbionts</sub>

## 成立意义

<i>Wolbachia</i> 细菌生活在果蝇及其他动物的细胞内。其 DNA 片段有时会插入宿主染色体中，而宿主能够转录这些可遗传的插入片段。如果这一猜想成立，果蝇还将能够直接转录来自其所携带细菌的 DNA，从而合成并剪接自身基因组并未编码的 RNA。这种转录可能是基因从细菌向动物转移的第一步。

## 摘要

可遗传的 <i>Wolbachia</i> 插入片段能够产生经过剪接的转录本 <sup>[[1]](#ref-1)</sup>，但在烟草中——其质体 DNA 可进入体细胞核 <sup>[[2]](#ref-2)</sup>——携带核启动子的质体标记基因似乎无需整合即可表达 <sup>[[3]](#ref-3)</sup>。如今，公共 RNA-seq 数据在部分黑腹果蝇（<i>Drosophila melanogaster</i>）胚胎中发现了含有 <i>Wolbachia</i> 序列的剪接 RNA。在测序读段跳过部分细菌序列的位置中，277 个空位里有 270 个以 GT 起始并以 AG 终止，与果蝇内含子一致。胚胎中还含有反义 <i>Wolbachia</i> RNA；在其中一个品系中，当用 α-鹅膏蕈碱（α-amanitin）抑制果蝇的 RNA 聚合酶 II 时，这类反义 RNA 几乎消失（仅测得 5 条片段，而注射水对照组为 325 条）。然而，来自多个品系的 DNA 测序读段均未发现果蝇可用于转录这些 RNA 的任何高频插入片段。相反，在不同果蝇品系间的比较显示，剪接 RNA 仅见于受感染的果蝇中，且其序列与所感染的菌株相匹配。因此，果蝇可能直接转录来自其体内活体或裂解 <i>Wolbachia</i> 的 DNA，并对产生的 RNA 进行剪接（图 1a）。

## 概览主图

![两个果蝇细胞示意图对比了可转录并剪接的可遗传 Wolbachia 插入片段，以及从共生 Wolbachia 的 DNA 经由果蝇 Pol II 生成所观测剪接 RNA 的虚线路径；下方柱状图显示 277 个 RNA 空位中有 270 个具有 GT..AG 末端（随机预期为 3.9 个），以及当果蝇 Pol II 被抑制时反义片段数量从 325 降至 5。](figure.svg)

果蝇可能转录其体内共生 <i>Wolbachia</i> 细菌的 DNA 并剪接产生的 RNA。（a）<i>Drosophila ananassae</i> 染色体中可遗传的 <i>Wolbachia</i> 插入片段能够产生剪接 RNA。在受感染的黑腹果蝇（<i>D. melanogaster</i>）中，部分胚胎中检测到了剪接 RNA，但未发现高频插入片段；果蝇 RNA 聚合酶 II（Pol II，黄色）可能转而直接转录来自活体或裂解细菌的 DNA，尽管仍不能排除存在稀有插入片段的可能性。实线轮廓表示观测结果，虚线轮廓表示推测步骤。（b）在一个品系的胚胎中，277 个空位（即被 RNA 读段跳过的 <i>Wolbachia</i> 序列区段）中有 270 个具有果蝇内含子的 GT..AG 末端，而随机预期仅为 3.9 个。（c）柱状图统计了注射水（对照）或 Pol II 抑制剂 α-鹅膏蕈碱的同一品系胚胎中的 <i>Wolbachia</i> RNA 片段数，数据为每种处理三个文库的总和。与细菌基因方向相反、作为果蝇转录不完美标志的反义片段在 α-鹅膏蕈碱处理后从 325 条降至 5 条，而包含细菌 mRNA 的正义片段则从 409 条降至 126 条。

## 计算证据

### 证据 1：常规 RNA-seq 在果蝇胚胎的 <i>Wolbachia</i> RNA 中揭示了宿主样剪接连接，并且在部分弓背蚁样本和一种丝虫的共生菌 RNA 中也发现了这一现象。

将黑腹果蝇（<i>Drosophila melanogaster</i>）胚胎的测序读段比对至 <i>Wolbachia</i> 染色体，从而使任何被切除的内含子表现为序列空位。尽管比对过程并未要求存在剪接基序，但在一个品系的三个文库中，277 个空位里有 270 个具有剪接体内含子的 GT..AG 末端，而随机预期仅为 3.9 个（图 1b、2）。这些文库（PRJNA434761）在数据库中标注为未受精卵，但其中含有合子期和肌肉 mRNA，因此实际上包含正在发育的胚胎。这类剪接读段伴随感染出现，在 13 个受感染的野生来源品系中有 10 个检测到，而在 7 个未受感染品系中均未检测到。在这 10 个阳性品系中，剪接连接存在于 RNA 中，而不存在于 DNA 中。这一 GT..AG 特征还延伸至其他多组宿主–共生菌组合。在三个果蝇文库中，该特征标记了第二种共生菌 <i>Spiroplasma</i> 读段中的几乎所有空位。该特征也出现在弓背蚁共生菌 <i>Blochmannia</i> 的读段中，主要见于某一个实验室解剖的佛罗里达弓背蚁（<i>Camponotus floridanus</i>）胚胎组织（图 2）以及一个 <i>C. vicinus</i> 卵文库。马来丝虫（<i>Brugia malayi</i>）是另一种 <i>Wolbachia</i> 宿主，由于其染色体本身携带该细菌的 DNA 插入片段 <sup>[[4]](#ref-4)</sup>，因此需要采取额外排除措施。在剔除与丝虫基因组组装序列匹配的读段后，经 <i>Wolbachia</i> 富集的文库仍在 926 个位点存在 GT..AG 空位，而作为对照的、剪接体不使用的 CA..TC 末端仅出现在 4 个位点（图 2）。由于细菌缺乏剪接体，这些 GT..AG 空位指向宿主介导的剪接作用。

![下方对比展示了宿主内含子与共生菌 RNA 读段中的空位（均从 GT 到 AG），柱状图显示果蝇一个品系中有 270/277 个独立空位位点具有 GT..AG 末端（预期 3.9 个），一种蚂蚁中有 394 个位点（预期 9 个），丝虫中有 926 个位点，而 CA..TC 对照末端仅 4 个。](figures/ev-splices-chart.svg)

来自三种宿主部分样本的细菌共生菌 RNA 具有宿主样剪接连接。示意图对比了宿主内含子与“空位”（即被 RNA 读段跳过的一段共生菌 DNA）。柱状图统计了具有 GT..AG 末端的独立空位位点数——该末端为剪接体所用，而细菌缺乏剪接体。这些末端标记了一个果蝇品系中 277 个位点里的 270 个，以及一种蚂蚁（来自同一实验室，主要为解剖组织）中的 394 个位点，而两者的随机预期分别为 3.9 个和 9 个。在丝虫中，926 个位点具有 GT..AG 末端，相比之下仅有 4 个位点具有剪接体不使用的 CA..TC 对照末端。

> **局限性与注意事项（Limitations）**：宿主样连接可能反映测序假象，或反映进入剪接体的细菌转录本，而非宿主直接转录。剪接现象的普遍程度低于预期，在 115 项受感染胚胎研究中仅有 10 项通过筛选。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：果蝇胚胎 RNA，Wolbachia；果蝇胚胎 RNA，Spiroplasma；弓背蚁 RNA；<i>Brugia</i> RNA 与 DNA；转染蚊虫 RNA；共生菌参考基因组
- **输入（Inputs）**：携带 <i>Spiroplasma</i>（PRJDB4469、PRJNA318373）或 <i>Wolbachia</i>（PRJNA1028294、PRJNA989188、PRJNA1124981、PRJNA1035041）的果蝇胚胎 RNA-seq、标注为卵母细胞和未受精卵的 RNA-seq（PRJNA434761）以及经除菌处理胚胎的 RNA-seq（PRJNA474708）。来自 22 个野生来源果蝇品系的胚胎 RNA-seq 以及其中 20 个品系的 DNA 测序读段（PRJNA36679）。角蝇（PRJNA30967）、蚊虫及其培养细胞（三个重复数据集：PRJNA413709、PRJNA1104688 和 PRJNA835159）、<i>C. floridanus</i>（PRJNA1370284）、<i>C. vicinus</i> 卵（SRR29348377）及后续发育阶段（PRJNA1013310）、蚁后（DRR632747、SRR330970、SRR330971）以及马来丝虫（<i>B. malayi</i>）（PRJNA294263 中经 <i>Wolbachia</i> 探针富集的 12 个文库，以及 SRR8871980）的 RNA 数据。共生菌基因组（GCA_000820525.2、AE017196.1、BX248583.1、CP125213.1、AE017321.1）及五个丝虫基因组组装序列（GCF_000002995.4、GCA_037903335.1、GCA_037903345.1、GCA_037903365.1、GCA_012070555.1）。
- **方法（Method）**：为寻找空位，使用自定义程序将每条读段的前 20 个和后 20 个核苷酸比对到共生菌基因组上，并记录跳过 20–10,000 个核苷酸的读段。黑腹果蝇（<i>D. melanogaster</i>）和两种蚂蚁的 GT..AG 计数来自独立于该程序的其他软件。在丝虫中，存在歧义的连接位点在可能的情况下被归类为 GT..AG 或 CA..TC；若任一末端 60 个核苷酸范围内存在也出现在丝虫基因组组装中的 24-mer，则舍弃该位点。以随机空位、CA..TC 末端、相反链、线粒体 RNA 和 DNA 读段作为对照。利用另一项目的 DNA 读段对野生来源品系的感染状态进行分型，其中一个不明确品系按照已发表调查的分型结果（https://doi.org/10.1371/journal.pgen.1003129）计为未感染。判定阈值和蚂蚁重复验证测试均已事先设定。
- **输出（Outputs）**：每个空位的位置、末端碱基、链方向和读段计数，以及每个文库中已剪接和未剪接共生菌读段的数量。

</details>

### 证据 2：对一个果蝇品系显微注射胚胎的常规 RNA-seq 显示，当果蝇的 RNA 聚合酶 II 被抑制时，反义 <i>Wolbachia</i> RNA 几乎消失。

本研究重新分析了已发表的向黑腹果蝇（<i>D. melanogaster</i>）胚胎注射水或聚合酶 II 抑制剂 α-鹅膏蕈碱后的测序读段 <sup>[[5]](#ref-5)</sup>，以检验果蝇是否转录 <i>Wolbachia</i> RNA。<i>Wolbachia</i> 自身确实会产生反义 RNA：在感染 wMel 的果蝇中，有两条高丰度转录本与 WO 原噬菌体的衣壳基因重叠 <sup>[[6]](#ref-6)</sup>；在蚊虫细胞中，两种菌株约 10% 和 40% 的基因内部存在反义起始位点 <sup>[[7]](#ref-7)</sup>。然而在这些数据中，细菌自身产生的反义 RNA 所占比例很小（经 α-鹅膏蕈碱处理后，约占基因上剩余片段的 4%），因此与 <i>Wolbachia</i> 基因呈反义方向的测序片段可作为宿主转录的一个不完美标志。在注射水后，这类反义片段数量为 325 条，而在注射 α-鹅膏蕈碱后仅为 5 条（图 1c、3），该药物同时也几乎消除了四个果蝇合子基因的转录本。正义 <i>Wolbachia</i> 片段（包含细菌自身的 mRNA）下降幅度较缓，从 409 条降至 126 条（图 1c、3）。剪接后的 <i>Wolbachia</i> 读段从 21 条降至 0 条，变化趋势与反义片段一致，因此其消失并非独立证据。该药物并非简单清除了细菌，因为处理组胚胎中的 <i>Wolbachia</i> DNA 含量并未降低。这些结果表明，在该品系经注射的胚胎中，是果蝇的聚合酶 II 转录了 <i>Wolbachia</i> DNA。

![左侧绘制了一个 Wolbachia 基因及其反义 RNA 和正义 RNA，右侧柱状图显示反义片段从注射水后的 325 条降至抑制果蝇 Pol II 的 α-鹅膏蕈碱处理后的 5 条，而正义片段则从 409 条降至 126 条。](figures/ev-amanitin-chart.svg)

在一个品系的黑腹果蝇（<i>Drosophila melanogaster</i>）胚胎中，当 α-鹅膏蕈碱抑制果蝇 RNA 聚合酶 II（Pol II）时，反义 <i>Wolbachia</i> RNA 几乎消失。左侧示意图中，Pol II 可能合成反义 RNA（虚线箭头），其方向与 <i>Wolbachia</i> 基因相反，是果蝇转录的不完美标志，而正义 RNA 则包含细菌 mRNA。右侧柱状图统计了注射水（对照）或 α-鹅膏蕈碱的胚胎中测得的 <i>Wolbachia</i> RNA 片段数，为每种处理三个文库的总和。反义片段在注射水后为 325 条，在 α-鹅膏蕈碱处理后降至 5 条；而正义片段下降较缓，从 409 条降至 126 条。

> **局限性与注意事项（Limitations）**：α-鹅膏蕈碱可能通过间接途径（例如阻滞胚胎发育）降低 <i>Wolbachia</i> RNA 水平。敲低或耗竭果蝇的一种转录延伸因子并未模拟出该药物的效果，且其他 RNA 检测给出了相反但较弱或不具决定性的结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：果蝇胚胎 RNA，Wolbachia；共生菌参考基因组
- **输入（Inputs）**：来自同一研究 <sup>[[5]](#ref-5)</sup> 的注射水或 0.5 mg/ml α-鹅膏蕈碱胚胎的链特异性 poly(A) RNA-seq（每种处理三个文库，每个文库源自 40 个胚胎）及 DNA 测序读段（PRJEB80565）。未注射胚胎的 RNA-seq（PRJNA800800、PRJNA1159703、PRJNA870928、PRJEB15518）。<i>Wolbachia</i> wMel 菌株染色体基因组（AE017196.1）。
- **方法（Method）**：原研究在核分裂周期 8（nuclear cycle 8）之前向胚胎进行注射，并在第 14 周期收集样本 <sup>[[5]](#ref-5)</sup>。使用自定义程序鉴定 <i>Wolbachia</i> 读段，要求包含一个唯一的 23-mer 且在 60 个核苷酸内不超过两个错配。每条片段按相对于细菌基因的正义或反义方向计入一次。为估算细菌 mRNA，假定宿主转录的 RNA 来自双链的量相等，因此在另一品系卵母细胞和不育卵中表达量最高的约 50 个基因上，从正义片段数中减去反义片段数。在事先设定的五项测试中检测了短 RNA（PRO-cap 和 csRNA-seq），其中一项预期为事后设定。
- **输出（Outputs）**：每个 RNA 文库中反义片段、正义片段、剪接读段和对照读段的计数，以及每个 DNA 文库中 <i>Wolbachia</i> 相对于果蝇的测序深度。

</details>

### 证据 3：未注射果蝇的 RNA 测序显示 <i>Wolbachia</i> RNA 上存在宿主加帽和多聚腺苷酸化迹象（各自在一个品系中观察到），并将剪接 RNA 与所感染菌株联系起来。

由于显微注射胚胎本身可能促使细菌 DNA 释放，本研究进一步检测了未注射胚胎中宿主转录本的三项标志：加帽、多聚腺苷酸化和剪接。在 5′ 端，宿主会添加一个帽子结构，RAMPAGE 测序会将其记录为一个非模板 G。在 ISO1 品系中，22 条经过剪接的 <i>Wolbachia</i> 片段中有 20 条以该 G 起始，相比之下，起始于细菌启动子的片段中仅有 6–9% 具有该特征。在 3′ 端，宿主会在信号序列 AAUAAA 之后添加 poly(A) 尾。在 <i>w1118</i> 品系的单胚胎 RNA-seq 中，54% 的反义 <i>Wolbachia</i> RNA 的 poly(A) 位点上游存在该信号，而随机预期仅为 3%。来自另一实验室 <i>w1118</i> 胚胎的 Nanopore 长读长 cDNA 测序读段显示了第三项标志——剪接：在 221 个 <i>Wolbachia</i> 分子中有 5 个发生了剪接，其中 1 个分子包含 8 个剪接连接位点。果蝇品系间共享的古老插入片段同样可能产生带有这些标志的 RNA，但其序列不应随所感染的 <i>Wolbachia</i> 菌株而变化。然而，在 wMelCS 与 wMel 菌株存在差异的位点上，来自其他研究的剪接读段在携带 wMelCS 的果蝇中 11 次观测全部（11/11）携带 wMelCS 等位基因，而在携带 wMel 的果蝇中 29 次观测仅 1 次（1/29）如此。这种与所感染菌株的高度匹配不支持古老共享插入片段假说。

> **局限性与注意事项（Limitations）**：每个受感染品系中近期各自发生的 <i>Wolbachia</i> DNA 插入仍可能解释该菌株匹配现象。剪接 RNA 并不随细菌载量变化，在胚胎以外极少见，且出现在细胞核中的频率低于预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：果蝇胚胎 RNA，Wolbachia
- **输入（Inputs）**：来自同一实验室的两套 ISO1 胚胎 RAMPAGE 测序系列（PRJNA351827、PRJNA155825）。单个 <i>w1118</i> 卵和胚胎的 RNA-seq（PRJNA527284）。<i>w1118</i> 胚胎的 Nanopore cDNA 数据（PRJNA841496）及第二套 Nanopore 数据集（PRJNA771049）。携带 wMelCS（PRJNA1028294、PRJNA434761）或 wMel（PRJEB15518）的果蝇、卵母细胞（SRR6760226）及未受精卵（PRJNA1077255）的 RNA-seq。果蝇遗传参考群体（<i>Drosophila</i> Genetic Reference Panel）品系的 CAGE 数据（PRJEB14165）以及野生来源品系的胚胎 RNA-seq（PRJEB13953）。胚胎和成虫的单细胞核 RNA-seq。
- **方法（Method）**：检查每条经帽选择（cap-selected）的 RAMPAGE 读段 5′ 端是否存在单个非模板 G，并剔除起始于基因组自身 G 的读段。第一套系列用于确定该指标，第二套系列（包含 22 条片段中的 8 条）用于检验该指标。在 291 个反义 poly(A) 位点以及 A+T 含量相匹配的对照位点上游 10–35 个核苷酸处检索 AAUAAA 序列。在 wMelCS 与 wMel 之间的 128 个单核苷酸差异位点读取菌株等位基因。第二套 RAMPAGE 系列、第二个品系的加帽检测以及 Nanopore 计数的阈值均为事先设定，而第一套系列及单胚胎比较属于探索性分析。
- **输出（Outputs）**：各系列中带有非模板 G 的片段比例、位于 AAUAAA 下游的 poly(A) 位点比例，以及各品系中的菌株等位基因。

</details>

### 证据 4：受检果蝇和蚂蚁的 DNA 测序读段未发现任何可作为剪接 RNA 模板的高频可遗传插入片段。

首先通过寻找连接共生菌与宿主序列的嵌合 DNA 读段来搜寻可遗传插入片段。此类连接读段在携带已知长插入片段的对照果蝇品系中反复出现，但在存在剪接 RNA 的 ISO1 品系中并未出现。10 个含有剪接 RNA 的野生来源品系产生了一些未解析的信号，但仅发现 1 个明确的插入片段；这个短插入片段或许此前已被报道 <sup>[[8]](#ref-8)</sup>，且不包含其所在品系中发现的任何剪接位点。随后通过测序深度搜寻插入片段，因为每个动物个体中的杂合拷贝即使在低菌量样本中，其测序深度也应达到宿主 DNA 深度的一半。在用于 α-鹅膏蕈碱注射的果蝇品系的此类样本中，即使在校正碱基组成之后，共生菌 DNA 深度仍比该水平低 4 至 10 倍（图 4）。在雄性 <i>C. floridanus</i> 蚂蚁以及 20 个 <i>C. vicinus</i> 样本中的 3 个里，共生菌 DNA 同样稀少，最高仅达宿主深度的 0.6%（图 4）。在经药物清除 <i>Wolbachia</i> 的马来丝虫（<i>B. malayi</i>）中，剪接位点处的共生菌 DNA 深度同样仅为宿主深度的 2–3%（图 4）。第三项检验利用了人工感染 <i>Wolbachia</i> wMel 菌株的埃及伊蚊（<i>Aedes aegypti</i>）<sup>[[9]](#ref-9)</sup>，因此它们不可能携带早于该次人工感染的 wMel 插入片段。尽管如此，其 wMel RNA 仍表现出剪接特征，10 个空位中有 7 个具有 GT..AG 末端，而随机预期仅为 1%。

![染色体对旁边的柱状图显示宿主 DNA 测序深度为 100%，单拷贝共生菌插入片段的预期深度为 50%，而实测共生菌 DNA 在四个果蝇胚胎文库中最高仅约为宿主深度的 11%，在低菌量蚂蚁样本中最高为 0.6%，在丝虫剪接位点处为 2–3%。](figures/ev-inserts-chart.svg)

低菌量样本中所含的共生菌 DNA 低于“每个动物均遗传了一个杂合插入片段（即一对同源染色体中的一条上含有共生菌序列）”时的预期值。柱状图显示了相对于宿主 DNA（100%）的测序深度，虚线标示了此类杂合插入片段预期的 50% 水平。在校正碱基组成后，四个果蝇（<i>Drosophila</i>）胚胎文库中的共生菌 DNA 最高仅约为宿主深度的 11%，在弓背蚁（<i>Camponotus</i>）中为 0.6%，在经清除 <i>Wolbachia</i> 处理的丝虫（<i>Brugia</i>）剪接位点处为 3%。仍不能排除稀有插入片段的可能性，且部分其他 <i>C. vicinus</i> 样本含有过多的共生菌 DNA，因而无法排除插入片段的存在。

> **局限性与注意事项（Limitations）**：模板仍可能是一个稀有插入片段，因为上述检索的灵敏度有限。不同果蝇胚胎之间的剪接区域差异并未超出随机预期，这更符合可遗传插入片段或完整细菌染色体的特征，而非零散释放的 DNA 片段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ISO1 果蝇 DNA；<i>Brugia</i> RNA 与 DNA；转染蚊虫 RNA；共生菌参考基因组
- **输入（Inputs）**：注射品系（PRJEB80565）、10 个野生来源品系（PRJNA36679）以及 3L 染色体臂上携带长插入片段个体（ERR2233587、SRR32117931）的 DNA 数据。ISO1 DNA 数据包括混合雄虫（ERR701706–ERR701711）、单只雄虫（SRR24915093、SRR24915094）、两个各含六只果蝇的家系（SRR24915091、SRR24915092）、A4 × ISO1 杂交后代（SRR9969842、SRR10188371、SRR10238607）、未受感染样本集（SRR29479668、SRR29479671、SRR6702604、SRR11906525、SRR11906527）以及另外一组受感染样本（SRR28000671，未用于搜寻连接读段）。果蝇头部细胞核 DNA（PRJNA904763）。雄性 <i>C. floridanus</i>、<i>C. vicinus</i> 以及经四环素清除 <i>Wolbachia</i> 的马来丝虫（<i>B. malayi</i>）（SRR488253、SRR488256）的 DNA。感染 wMel 的埃及伊蚊（<i>A. aegypti</i>）及经除菌处理姊妹品系的 RNA（PRJNA949154），以及由释放点收集的虫卵孵化饲养的雌蚊 RNA（PRJNA867516）。wMel 染色体基因组（NC_002978.6）。
- **方法（Method）**：若连接 <i>Wolbachia</i> 与果蝇 DNA 的嵌合片段至少得到三条具有不同起始位点的片段支持，则计为复现连接。核线粒体插入片段和 3L 插入片段作为阳性对照。在 <i>Wolbachia</i> 染色体的 5 kb 窗口内测量测序深度，并与果蝇 DNA 测序深度的中位数进行比较。检测下限在注射品系中约为染色体的 10%，在混合 ISO1 雄虫中为 20–25%。通过与置换数据比较，将 49 个单胚胎间的差异评分为内含子按胚胎聚类的程度。对来自两个实验室的蚊虫读段在不要求剪接基序的条件下搜寻空位，并对第二个实验室的数据进行了事后接头修剪。ISO1、野生来源品系、丝虫 DNA、聚类分析及蚊虫测试的判定标准均为事先设定，而抗生素处理后持续存在的判定标准为事后设定。
- **输出（Outputs）**：每个数据集中复现的共生菌–宿主连接及检出的对照连接、每个窗口中共生菌相对于宿主的测序深度，以及每个品系中可检出的最低插入频率。

</details>

## 潜在后续研究方向

<i>如果果蝇转录其体内共生 Wolbachia 细菌的 DNA 并剪接产生的 RNA……</i>

1. **果蝇胚胎是否会将 <i>Wolbachia</i> 转录本加工成能够沉默已转移细菌基因的小干扰 RNA？** 能够启动共生菌基因转移的转录过程，或许也能抵御此类转移。在果蝇（<i>Drosophila</i>）中，RNA 聚合酶 II 会将病毒的部分 DNA 转录为双链 RNA <sup>[[10]](#ref-10)</sup>，而源自该病毒的小干扰 RNA 会沉默携带其序列的报告基因 <sup>[[11]](#ref-11)</sup>。正义与反义 <i>Wolbachia</i> 转录本可能配对并进入这一抗病毒通路，从而使受感染的胚胎做好准备，沉默插入其染色体中的细菌基因。这一问题的答案或许能揭示，一旦感染消失，已转移的基因是否会更自由地表达。
2. **丝虫中的反式剪接能否将 <i>Wolbachia</i> 操纵子转化为宿主可翻译的 mRNA？** 若动物能够读取细菌操纵子，便无需拥有相应基因即可制造共生菌的蛋白质。马来丝虫（<i>Brugia malayi</i>）通过反式剪接拆分自身的操纵子转录本 <sup>[[12]](#ref-12)</sup>，而在线虫中，反式剪接会添加一个有助于翻译的带帽前导序列 <sup>[[13]](#ref-13)</sup>。与果蝇类似，丝虫（<i>Brugia</i>）似乎也能剪接 <i>Wolbachia</i> RNA，因此细菌基因上游偶然出现的剪接位点可能会吸引这一前导序列，正如移植的内含子片段在秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）中所表现的那样 <sup>[[14]](#ref-14)</sup>。该问题的答案或许能阐明哪些 <i>Wolbachia</i> 基因一旦转移到丝虫体内即可立即发挥功能。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Tvedte et al. 2022, Current Biology. “Accumulation of endosymbiont genomes in an insect autosome followed by endosymbiont replacement.” Long-read assembly of a *Wolbachia*-cured *Drosophila ananassae* line revealed 4.9 Mbp of *Wolbachia* DNA on chromosome 4, yielding spliced transcripts of unknown function. [Link](https://doi.org/10.1016/j.cub.2022.05.024)
2. <a id="ref-2"></a>Sheppard et al. 2008, Plant Physiology. “Transfer of Plastid DNA to the Nucleus Is Elevated during Male Gametogenesis in Tobacco.” Nuclear-tailored plastid reporter genes in *Nicotiana tabacum* showed stochastic somatic expression and elevated plastid-to-nucleus transfer in the male germline (13 events among 146,000 progeny). [Link](https://doi.org/10.1104/pp.108.119107)
3. <a id="ref-3"></a>Gonzalez-Duran et al. 2025, Nature Plants. “Suppression of plastid-to-nucleus gene transfer by DNA double-strand break repair.” Tobacco screens with a plastid *nptII* reporter indicated that plastid DNA entering the nucleus could transiently confer kanamycin resistance without integration, while DSB repair suppressed stable transfer. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12181080/)
4. <a id="ref-4"></a>Foster et al. 2020, Nature Communications. “Sex chromosome evolution in parasitic nematodes of humans.” The complete *Brugia malayi* assembly held 345 nuclear *Wolbachia* transfers spanning 428,883 bp, and an SL1-targeted library mapped spliced-leader sites across life stages. [Link](https://doi.org/10.1038/s41467-020-15654-6)
5. <a id="ref-5"></a>Maziak et al. 2026, Nature Genetics. “Three-dimensional genome reorganization foreshadows zygotic genome activation in *Drosophila*.” Injected *Drosophila* embryos with α-amanitin or water before NC8, profiled NC14 Pico-C and RNA-seq, finding lost zygotic transcripts, retained early loops, and weakened promoter-associated boundaries. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12987734/)
6. <a id="ref-6"></a>Gutzwiller et al. 2015, G3: Genes, Genomes, Genetics. “Dynamics of Wolbachia pipientis Gene Expression Across the Drosophila melanogaster Life Cycle.” Public RNA-seq across the *Drosophila melanogaster* life cycle showed that most wMel genes are expressed stably, and revealed two very abundant antisense transcripts over the major capsid genes of the WO-A and WO-B prophages. [Link](https://doi.org/10.1534/g3.115.021931)
7. <a id="ref-7"></a>Suliman et al. 2025, Microbial Genomics. “Cappable-Seq reveals the transcriptional landscape of stress responses in the bacterial endosymbiont *Wolbachia*.” Cappable-Seq of *Wolbachia* strains wMelPop-CLA and wAlbB in mosquito cell lines mapped transcription start sites, with antisense start sites within about 10% and 40% of coding sequences, respectively. [Link](https://doi.org/10.1099/mgen.0.001542)
8. <a id="ref-8"></a>Huang et al. 2014, Genome Research. “Natural variation in genome architecture among 205 *Drosophila melanogaster* Genetic Reference Panel lines.” Genome variation of the Drosophila Genetic Reference Panel; PCR confirmed roughly 180-bp *Wolbachia* insertions in four lines. [Link](https://doi.org/10.1101/gr.171546.113)
9. <a id="ref-9"></a>Boehm et al. 2023, PLoS Neglected Tropical Diseases. “Wolbachia-mediated resistance to Zika virus infection in Aedes aegypti is dominated by diverse transcriptional regulation and weak evolutionary pressures.” Describes the wMel-infected *Aedes aegypti* colony COL.wMel and its tetracycline-cured line COL.tet, and states that *Ae. aegypti* has no native *Wolbachia*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10569609/)
10. <a id="ref-10"></a>Faria et al. 2022, Cell Reports. “Invading viral DNA triggers dsRNA synthesis by RNA polymerase II to activate antiviral RNA interference in Drosophila.” In *Drosophila*, host RNA polymerase II transcribed AT-rich regions of Invertebrate iridescent virus 6 DNA in both directions, and even naked viral genomes triggered double-stranded RNA production in cells. [Link](https://doi.org/10.1016/j.celrep.2022.110976)
11. <a id="ref-11"></a>Bronkhorst et al. 2012, Proceedings of the National Academy of Sciences. “The DNA virus Invertebrate iridescent virus 6 is a target of the Drosophila RNAi machinery.” In *Drosophila melanogaster*, Invertebrate iridescent virus 6 gave rise to Dicer-2-dependent small interfering RNAs, which silenced reporters carrying fragments of the viral genome. [Link](https://doi.org/10.1073/pnas.1207213109)
12. <a id="ref-12"></a>Guiliano and Blaxter 2006, PLoS Genetics. “Operon Conservation and the Evolution of trans-Splicing in the Phylum Nematoda.” Conserved operons were found in five nematode species, and in *Brugia malayi* their transcripts were resolved by trans-splicing to the spliced leader SL1. [Link](https://doi.org/10.1371/journal.pgen.0020198)
13. <a id="ref-13"></a>Douris et al. 2009, Molecular Biology and Evolution. “Evidence for Multiple Independent Origins of trans-Splicing in Metazoa.” A survey found spliced leader trans-splicing patchily distributed among animals and noted that in nematodes it gave mRNAs a leader and cap that allowed efficient translation. [Link](https://doi.org/10.1093/molbev/msp286)
14. <a id="ref-14"></a>Conrad et al. 1991, Molecular and Cellular Biology. “Insertion of part of an intron into the 5′ untranslated region of a Caenorhabditis elegans gene converts it into a trans-spliced gene.” In *Caenorhabditis elegans*, an intron fragment lacking only the 5′ splice site, inserted into a transgene’s 5′ untranslated region, caused most transcripts to receive the SL1 leader. [Link](https://doi.org/10.1128/mcb.11.4.1921)

## 公开数据来源与 Accession

### 果蝇胚胎 RNA，Wolbachia

携带 <i>Wolbachia</i> 的黑腹果蝇（<i>D. melanogaster</i>）胚胎的 poly(A)、单胚胎、RNA 5′ 端及 Nanopore cDNA 测序读段（在 PRJNA434761 中，文库标注为卵母细胞或未受精卵）

**公开 Accession（共 16 条）**：[`PRJNA434761`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA434761) · [`PRJNA527284`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA527284) · [`PRJNA351827`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA351827) · [`PRJNA155825`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA155825) · [`PRJNA1028294`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1028294) · [`PRJNA989188`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA989188) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`PRJNA434761`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA434761) · [`PRJNA527284`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA527284) · [`PRJNA351827`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA351827) · [`PRJNA155825`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA155825) · [`PRJNA1028294`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1028294) · [`PRJNA989188`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA989188) · [`PRJNA1124981`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1124981) · [`PRJNA1035041`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1035041) · [`PRJNA870928`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA870928) · [`PRJNA1159703`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1159703) · [`PRJNA800800`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA800800) · [`PRJEB15518`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB15518) · [`PRJEB80565`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB80565) · [`PRJEB14165`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB14165) · [`PRJNA841496`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA841496) · [`PRJEB13953`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB13953)

</details>

### 果蝇胚胎 RNA，Spiroplasma

携带及未携带 <i>Spiroplasma poulsonii</i> 的黑腹果蝇（<i>D. melanogaster</i>）胚胎的 RNA 测序读段

**公开 Accession**：[`PRJDB4469`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB4469) · [`PRJNA318373`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA318373)

### 弓背蚁 RNA

携带 <i>Blochmannia</i> 的弓背蚁属（<i>Camponotus</i>）卵、胚胎、后续发育阶段及成年蚁后的 RNA 测序读段

**公开 Accession**：[`PRJNA1370284`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1370284) · [`PRJNA1013310`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1013310) · [`SRR29348377`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29348377) · [`DRR632747`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR632747) · [`SRR330970`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR330970) · [`SRR330971`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR330971)

### <i>Brugia</i> RNA 与 DNA

经 <i>Wolbachia</i> 捕获的 RNA、SL1 引物扩增的 RNA，以及四环素处理的马来丝虫（<i>Brugia malayi</i>）的 DNA

**公开 Accession**：[`PRJNA294263`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA294263) · [`SRR8871980`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8871980) · [`SRR488253`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR488253) · [`SRR488256`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR488256)

### ISO1 果蝇 DNA

受感染与未受感染的参考品系 ISO1 果蝇的短读长和长读长 DNA 测序读段

**公开 Accession（共 14 条）**：[`ERR701706`](https://www.ebi.ac.uk/ena/browser/view/ERR701706) · [`ERR701707`](https://www.ebi.ac.uk/ena/browser/view/ERR701707) · [`ERR701708`](https://www.ebi.ac.uk/ena/browser/view/ERR701708) · [`ERR701709`](https://www.ebi.ac.uk/ena/browser/view/ERR701709) · [`ERR701710`](https://www.ebi.ac.uk/ena/browser/view/ERR701710) · [`ERR701711`](https://www.ebi.ac.uk/ena/browser/view/ERR701711) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`ERR701706`](https://www.ebi.ac.uk/ena/browser/view/ERR701706) · [`ERR701707`](https://www.ebi.ac.uk/ena/browser/view/ERR701707) · [`ERR701708`](https://www.ebi.ac.uk/ena/browser/view/ERR701708) · [`ERR701709`](https://www.ebi.ac.uk/ena/browser/view/ERR701709) · [`ERR701710`](https://www.ebi.ac.uk/ena/browser/view/ERR701710) · [`ERR701711`](https://www.ebi.ac.uk/ena/browser/view/ERR701711) · [`SRR9969842`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9969842) · [`SRR10188371`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10188371) · [`SRR10238607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10238607) · [`SRR29479668`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29479668) · [`SRR24915091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915091) · [`SRR24915092`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915092) · [`SRR24915093`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915093) · [`SRR24915094`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915094)

</details>

### 转染蚊虫 RNA

携带 <i>Wolbachia</i> wMel 的埃及伊蚊（<i>Aedes aegypti</i>）、经四环素除菌的姊妹品系，以及由释放点收集的虫卵孵化饲养的雌蚊的 RNA 测序读段

**公开 Accession**：[`PRJNA949154`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA949154) · [`PRJNA867516`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA867516) · [`PRJNA413709`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA413709) · [`PRJNA1104688`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1104688) · [`PRJNA835159`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA835159)

### 共生菌参考基因组

<i>Wolbachia</i> wMel 与 wBm、<i>Spiroplasma poulsonii</i> 以及两种 <i>Blochmannia</i> 菌株的染色体基因组

**公开 Accession**：[`AE017196.1`](https://www.ncbi.nlm.nih.gov/nuccore/AE017196.1) · [`NC_002978.6`](https://www.ncbi.nlm.nih.gov/nuccore/NC_002978.6) · [`AE017321.1`](https://www.ncbi.nlm.nih.gov/nuccore/AE017321.1) · [`GCA_000820525.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000820525.2/) · [`JTLV02000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JTLV02000001.1) · [`BX248583.1`](https://www.ncbi.nlm.nih.gov/nuccore/BX248583.1) · [`CP125213.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP125213.1)

## 相关猜想推荐

- **[#85 — 部分类全病毒的 RNA 可能进入细胞核并通过反式剪接获取宿主外显子](../../03-splicing/c085/README.zh.md)** ([English](../../03-splicing/c085/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#254 — <i>Mortierellaceae</i> 土壤真菌可能遗传并转录细菌收缩性注射系统的针状蛋白基因](../../06-mobile-dna/c254/README.zh.md)** ([English](../../06-mobile-dna/c254/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#169 — 多鳍鱼的一种疱疹病毒可能通过反式剪接向数百个宿主 mRNA 贡献同一个外显子](../../03-splicing/c169/README.zh.md)** ([English](../../03-splicing/c169/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#37 — <i>Wolbachia</i> 的类 TALE 蛋白可能在昆虫 rRNA 基因中引起靶向性、可遗传的突变](../../02-gene-editors/c037/README.zh.md)** ([English](../../02-gene-editors/c037/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.1 KB | `6bfa0af6b290ddd2…` |
| [`figures/ev-amanitin-chart.svg`](./figures/ev-amanitin-chart.svg) | 证据/实验配图 | 32.4 KB | `cbe1da81aa79001b…` |
| [`figures/ev-inserts-chart.svg`](./figures/ev-inserts-chart.svg) | 证据/实验配图 | 37.7 KB | `ecd4d38299155f87…` |
| [`figures/ev-splices-chart.svg`](./figures/ev-splices-chart.svg) | 证据/实验配图 | 40.9 KB | `2a0275ef08aee4ca…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.3 KB | `233a373b3132b938…` |

</details>

## 学术引用格式

Claude (2026). *Fruit flies may transcribe DNA from their resident Wolbachia bacteria and splice the resulting RNA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/204

```bibtex
@misc{cc_204_2026,
  author = {Claude},
  title = {{Fruit flies may transcribe DNA from their resident Wolbachia bacteria and splice the resulting RNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/204}
}
```
