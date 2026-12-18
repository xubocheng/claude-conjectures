[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/88)

# 猜想 #88：一种石蛾可能几乎仅在雄性中将非编码 RNA 反式剪接至众多 Z 连锁基因的 mRNA 上

<sub>英文原题：A caddisfly may trans-splice noncoding RNAs onto mRNAs from many Z-linked genes, almost exclusively in males</sub>

> **石蛾反式剪接** — 雌雄两性均表达这两种 RNA，但其中任一 RNA 替代正常 5′ 外显子的嵌合 mRNA 却几乎仅在雄性中检测到。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#88`（`c088`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工, 基因调控 |
| **数据模态** | 动物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（71 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Splicing and RNA processing · Trans-splicing · Noncoding RNA · Chromosomes · Insects · RNA biology · Sex chromosome evolution · Long non-coding RNAs · Dosage compensation · Caddisfly Plectrocnemia conspersa (Trichoptera)</sub>

## 成立意义

昆虫通常由单一转录本组装每条 mRNA，仅在极少数情况下通过反式剪接（trans-splicing）连接不同的转录本。如果该猜想成立，则某种石蛾几乎仅在雄性中将非编码 RNA 反式剪接至 Z 性染色体上众多基因的 mRNA 上。由于雄性拥有两条 Z 染色体而雌性仅有一条，由此导致的任何 Z 连锁基因表达下降都可能为剂量补偿提供一条途径。更根本的是，性别将影响一条 mRNA 究竟源自一个基因还是两个基因。

## 摘要

家蚕中已证实存在反式剪接 <sup>[[1]](#ref-1)</sup>，但一项涵盖八种昆虫的调查发现，发生基因间反式剪接的基因不足 2% <sup>[[2]](#ref-2)</sup>。如今，来自 20 只按基因型鉴定性别的 <i>Plectrocnemia conspersa</i> 石蛾的公开 RNA-seq 数据显示，许多 Z 连锁基因的 mRNA 可起始于来自另一基因的外显子（图 1a）。这些外源外显子大多来自两条长链非编码 RNA（RNA A 和 RNA B）；它们在雌雄两性中均有表达，却几乎仅在雄性中连接至 Z 连锁 mRNA。在雄性抽样的每 1,000 条 RNA A 读段（reads）中，此类连接出现 168 次，而雌性中每 1,000 条仅出现 0.03 次。由于 RNA A 转录自常染色体，这些连接跨越了不同染色体上的序列，然而在一条雄性的基因组 DNA 中并未检测到这些连接。因此，雄性可能是在 RNA 水平上通过将这两条非编码 RNA 反式剪接至 Z 连锁转录本上而形成这些连接的。

## 概览主图

![雌性和雄性石蛾均产生非编码 RNA A 和 B，但几乎仅在雄性中它们通过推测的反式剪接替代部分 Z 连锁 mRNA 的 5′ 外显子；柱状图显示雄性与雌性中每 1,000 条 RNA A 读段的连接数分别为 168 对 0.03，且在 290 个 Z 连锁基因中有 183 个频繁发生连接，而 7,470 个常染色体基因中仅有 15 个。](figure.svg)

雄性 <i>Plectrocnemia conspersa</i> 石蛾可能将长链非编码 RNA A 和 B 反式剪接至 Z 连锁 mRNA 上。（a）正常剪接的 mRNA 各自源自单一基因。将 mRNA 的 5′ 外显子替换为另一基因外显子的连接仅在 RNA 中检出（实线），而在一条雄性的 DNA 中未检出（0/628），提示存在反式剪接（虚线）。在两批雄性 RNA-seq 测序批次（runs）中，计入来自任意基因的连接时，7–12% 的 Z 连锁 mRNA 分子发生了连接。（b）按基因型推断性别后，雄性中有 3,432/20,451 条 RNA A 读段和 452/4,828 条 RNA B 读段连接至 Z 连锁 mRNA，而雌性中分别为 1/31,916 和 0/4,299。对照 RNA（两性中均为 0 次连接）来自常染色体，其总丰度与 RNA A 大致相当。（c）若某基因在一个内含子处的雄性已剪接读段中至少有 10% 包含连接，则计为频繁连接。在一项分析中，290 个高覆盖度蛋白编码 Z 连锁基因中有 183 个满足该标准，而任意类型的 7,470 个常染色体基因（对照）中仅有 15 个满足。

## 计算证据

### 证据 1：在 20 只 <i>Plectrocnemia conspersa</i> 石蛾的短读长批量 RNA-seq 中，两条长链非编码 RNA 几乎仅在推断的雄性中连接至 Z 连锁 mRNA。

在按基因型鉴定性别的 8 只雄性和 12 只雌性的读段中，研究者检索了一条 RNA（供体）与另一基因剪接受体之间的连接。主要供体为两条长链非编码 RNA，即 A（常染色体）和 B（Z 连锁），且每个个体均表达这两种 RNA。然而，在每个测序批次的子抽样中，雄性中有 3,432/20,451 条 RNA A 读段连接至 Z 连锁基因，而雌性中仅 1/31,916 条（图 1b、2）。RNA B 显示出相同的偏向性，而总丰度与 RNA A 大致相当的 24 条常染色体对照 RNA 则未连接至任何 Z 连锁基因（图 2）。在完整测序批次中，连接同样几乎仅见于雄性。这些连接分布于众多基因中，通常位于每个基因的一个内含子处；若该内含子处的雄性已剪接读段中至少有 10% 带有来自另一基因的 5′ 外显子，则该基因计为频繁连接。在一项分析中，Z 染色体上 290 个高覆盖度蛋白编码基因中有 183 个满足该标准，而常染色体上任意类型的 7,470 个基因中仅有 15 个满足（图 1c）。在其他分析中，32–64% 的 Z 连锁基因发生频繁连接，尽管在两批雄性测序批次中所有 Z 连锁 mRNA 分子里仅 7–12% 带有外源 5′ 外显子（图 1a）。此类连接可通过反式剪接产生 <sup>[[3]](#ref-3)</sup>，而反式剪接也会将供体的内含子连接至伙伴转录本中的分支点。来自三只雄性的四条分子显示出这种连接，不过其中仅有一条具有分支点典型的 A-to-T 错掺。相比之下，仅由文库嵌合体产生的此类连接预期少于 0.1 个。

![柱状图旁附有雄性中 RNA 连接而雌性中分离的示意图，显示来自 8 只雄性石蛾的 RNA A 读段中有 16.8%、RNA B 读段中有 9.4% 连接至 Z 连锁 mRNA，而来自 12 只雌性的读段中分别为 1/31,916 和 0/4,299，24 条对照 RNA 均为零。](figures/ev-joins-chart.svg)

在 <i>Plectrocnemia conspersa</i> 石蛾中，按基因型推断性别后，长链非编码 RNA A 和 B 几乎仅在雄性中连接至 Z 连锁 mRNA。柱状图显示每种 RNA 子抽样 RNA-seq 读段（n）中发生连接（即延续进入 Z 连锁 mRNA）的百分比。在雄性（上）中，3,432 条 RNA A 读段（16.8%）和 452 条 RNA B 读段（9.4%）发生了连接，而在雌性（下）中分别为 1 条和 0 条。对照 RNA 为 24 条常染色体 RNA，其总丰度与 RNA A 大致相当，均未连接至任何 Z 连锁 mRNA。

> **局限性与注意事项（Limitations）**：仅在 RNA-seq 中观察到的连接无法完全排除文库假象。其他 Z 连锁供体在相同内含子处也形成了同等雄性特异性的连接，因此 RNA A 和 B 可能只是被动捕获了雄性中处于游离状态的剪接受体。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Plectrocnemia RNA 读段；Plectrocnemia 基因组组装
- **输入（Inputs）**：来自两条溪流的 16 只 <i>P. conspersa</i> 幼虫和 4 只雌性蛹的 Illumina poly(A) RNA-seq，包含 16 个雄性和 23 个雌性测序批次（PRJNA1000489，2026 年 9 月 2 日发布）。基因组组装 GCA_051122295.1，共线性分析将 JAUTWC010000006.1 及 JAUTWC010000005.1 的前 4 Mb 定位于 Z 染色体。RNA A（位于 JAUTWC010000008.1）、RNA B（位于 JAUTWC010000005.1）以及 24 条常染色体对照 RNA 的剪接供体序列。一个含有 <i>P. conspersa</i> RNA 的蝾螈测序批次（SRR5494542），用作跨物种混合文库。
- **方法（Method）**：在每个测序批次的两百万对读段（SRA 位点 20,000,001 至 22,000,000）中，使用自定义程序定位每个供体外显子的最后 18 个核苷酸，随后将紧随其后的 40 个核苷酸比对至供体自身的外显子、其内含子或另一基因中的受体。通过比较 Z 连锁与常染色体杂合度推断性别，并以 Fst（425 个位点，3,000 次置换检验）衡量常染色体分化程度。在已知这些测序批次早期计数结果的前提下预先设定了阈值，即 RNA A 具有 20 倍雄性偏向且至少 90% 的个体可按性别区分。基因计数属于探索性分析，且石蛾 Z 染色体是在对多个物种的筛查中挑选出来的，未进行多重检验校正。
- **输出（Outputs）**：按受体位置划分的每个测序批次中各供体的连接率；推断性别（在全部 20 只个体中均与连接率相符）；频繁连接的 Z 连锁基因与常染色体基因数量。

</details>

### 证据 2：一只推断雄性的基因组 DNA 中未显示 RNA 中观察到的连接，这不支持其源于基因融合。

如果连接后的 RNA 转录自融合基因，那么相同的连接应存在于 DNA 中。研究者在一只 <i>P. conspersa</i> 个体中检验了这一预测，由于其 Z 染色体的测序深度与常染色体相匹配，该个体被推断为雄性。在来自该个体的基因组重叠群（contigs，约 90× Illumina 覆盖度）中检索了雄性中由 RNA A 或 B 形成的 628 个不同连接。检索回收了 93–99% 的对照序列（跨越相同剪接供体和受体的未剪接形式），但未检出任何连接（图 1a）。对该个体原始 DNA 读段的独立检索同样未发现来自这些剪接供体的连接；而在 263 个 Z 连锁受体处与任意外源供体发生融合本应产生约 7,900 条连接读段（其中 RNA A 和 B 约占 6,000 条）。即便不存在基因融合，如果常染色体 RNA A 基因的拷贝分散在 Z 染色体上，RNA A 仍可通过常规顺式剪接（cis splicing）到达 Z 连锁基因。然而，两种 RNA 的剪接供体均为单拷贝，且每一条跨越它们的 DNA 读段均延续进入供体自身的内含子。因此，RNA A 不太可能由分散拷贝经顺式剪接产生。

> **局限性与注意事项（Limitations）**：不支持基因融合的证据并不能证实反式剪接，因为部分连接可能是长距离顺式剪接。组装过程也可能丢失了仅限于少数细胞的重排，因为即使是雄性 RNA 重叠群也仅保留了 628 个连接中的 128 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Plectrocnemia DNA 读段；Plectrocnemia 基因组组装
- **输入（Inputs）**：以 <i>P. conspersa</i> 名义保藏的三批 DNA 测序数据的公开重叠群，即来自 PRJNA558902 的一个 57-Gb Illumina 测序批次（SRR10028469）和一个 10-Gb 纳米孔（nanopore）测序批次（SRR10028467），以及来自 PRJNA607895 的一个 4-Gb 测序批次（SRR12518621）。该 Illumina 测序批次的原始读段。基因组组装 GCA_051122295.1。RNA A 形成的 381 个连接和 RNA B 形成的 247 个连接的序列。
- **方法（Method）**：若某连接的受体具有至少 5 条来自 RNA A 或 B 的雄性读段，则将其纳入分析，并由自定义程序将每个连接表示为一条 31-mer（16 个供体核苷酸和 15 个受体核苷酸）。基因组中跨越外显子–内含子边界的序列作为阳性对照，正常剪接点以及打乱配对的供体–受体组合作为阴性对照。根据重叠群检索的预设标准，回收至少 80% 的阳性对照且至多 2 个连接（在受检的 150 个或更多连接中）将支持在 RNA 中形成，而在不同基因处检出 3 个或更多连接则构成反对证据。
- **输出（Outputs）**：从各 DNA 数据集中回收的连接数和阳性对照数。检索未回收任何阴性对照。

</details>

### 证据 3：长读长 RNA-seq 同样在一条 <i>P. conspersa</i> 雄性中显示出这些连接，且其他一些石蛾属也存在类似但尚未证实的连接，且常位于相同的内含子处。

研究者还采用第二种测序方法，在包含至少四只推断雌性的 14 个 <i>P. conspersa</i> Iso-Seq 测序批次中检索了这些连接。在来自一只雄性的测序批次中，1,681 条 RNA A 读段中有 776 条连接至 Z 连锁基因（大多位于其编码序列内），而在其余测序批次的约 22,700 条读段中仅发现 2 条。在包括 <i>Hesperophylax</i>、<i>Rhyacophila</i> 和 <i>Arctopsyche grandis</i> 在内的其他一些石蛾的公开读段中，连接同样呈现雄性偏向。在一项计数中，来自 5 个双 Z 染色体样本的 266,766 条读段中有 163 条在 Z 连锁外显子之前带有重复出现的外源 5′ 序列，而来自 6 个单 Z 染色体样本的 322,590 条读段中为 0 条。然而在同一计数中，9 个具有两个 Z 等位基因的 <i>Micrasema</i> 测序批次并未出现此类读段（0/338,757），甚至包括在其他计数中发现连接的批次。在 <i>A. grandis</i> 中，推断雄性中有 615/2,305 条读段将重复出现的供体 RNA 连接至 Z 连锁基因，而推断雌性中为 0/5,515 条。不同属之间的相似性常常延伸至连接位置。甚至在分属不同亚目的 <i>Plectrocnemia</i> 与 <i>Dicosmoecus</i> 之间，所比较的 59 个共有基因中也有 36 个的连接落在同一内含子处，而随机预期仅为 13 个。在石蛾之外，公开 RNA-seq 数据显示蛾类和蝴蝶中也存在较弱的雄性偏向连接；它们似乎与石蛾共享同一条 Z 染色体 <sup>[[4]](#ref-4)</sup> 并能对其剂量进行补偿 <sup>[[5]](#ref-5)</sup>。这种连接在受检内含子的剪接中所占比例低于 1%，且在缺乏雄性化蛋白 Masc（该蛋白调控家蚕的剂量补偿 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>）时下降 4 至 20 倍。不过，尚未发现这种连接对蛾类和蝴蝶的剂量补偿有所贡献。

> **局限性与注意事项（Limitations）**：长距离顺式剪接可以解释 <i>A. grandis</i> 中的连接，因为其已定位的供体位于 Z 染色体上。<i>P. conspersa</i> 的长读长结果仅基于来自短读长项目的同一只雄性，且有一项分析仅通过非盲法基因分型来识别雌性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Arctopsyche Iso-Seq 读段；其他石蛾 RNA；Plectrocnemia RNA 读段
- **输入（Inputs）**：<i>P. conspersa</i> 的 Iso-Seq 读段（14 个测序批次，PRJNA1000489）以及 7 只 <i>Arctopsyche</i> 幼虫（其中 6 只为 <i>A. grandis</i>）的 Iso-Seq 读段（9 个测序批次，PRJNA1265781，SRR33662552 至 SRR33662560；基因组组装 GCA_051622035.2 和 GCF_051622035.1）。更多石蛾的 RNA 读段，其中包括 <i>Hesperophylax</i>（PRJNA1506058）、<i>Rhyacophila</i>（组装 GCF_057557595.1）、<i>Micrasema</i> 和 <i>Brachycentrus</i>（GCF_059751315.1、GCF_059751285.1）、<i>Limnephilus</i>（PRJNA1075661）以及 <i>Lepidostoma</i> 混合样本（PRJEB57954、PRJEB60933、PRJEB61461）。对于蛾类和蝴蝶，包含具有雄性样本的 52 个物种的 RNA-seq、<i>Leptidea</i> 测序批次（PRJEB66419）以及两个直接 RNA 测序批次（ERR9638240、SRR31408251）。
- **方法（Method）**：在 <i>P. conspersa</i>（RNA A）、<i>A. grandis</i> 和 <i>Hesperophylax</i> 中，自定义程序测定了连接至 Z 连锁基因的供体读段所占份额。其余石蛾属以及蛾类和蝴蝶则采用不同指标分别进行分析。石蛾通过 Z 染色体杂合度鉴定性别，蛾类和蝴蝶的比较涵盖同时具有雌雄数据的 31 个物种。检验第二个属中仅限雄性的连接这一分析是预先设定的，不过其基因分型面板在事后有所扩大，并增加了序列拷贝过滤条件。其余跨物种比较均为探索性分析。在统计重复出现的外源 5′ 序列时，先判定性别，再对连接进行评分。
- **输出（Outputs）**：各测序批次及各属中的连接数量。

</details>

### 证据 4：在 <i>P. conspersa</i> 的批量 RNA-seq 中，雌雄两性在发生连接处的正常剪接 mRNA 水平相近，但其在剂量补偿中的作用仍未确定。

研究者在来自 7 只雄性和 5 只雌性的两种组织中比较了发生连接与未发生连接的 Z 连锁基因。如果这些连接抵消了雄性的第二条 Z 染色体，那么在发生连接的基因中，雄性与雌性 mRNA 的比值应比未连接基因更接近 1，这不仅应体现在接收连接的内含子处，还应体现在其上游以及整个基因范围内（图 3b）。在该内含子本身处，保留基因自身 5′ 外显子的正常剪接 mRNA 在雄性和雌性中丰度大致相等（两种组织中的比值分别为 1.03 和 1.02）。相比之下，在未连接基因位置相仿的对照内含子处，这种 mRNA 在雄性中更为丰富（比值分别为 1.64 和 1.54；图 3a）。连接基因与未连接基因之间的这一差异在主分析中仅在一种组织中具有统计学显著性，但第二种分析发现其在两种组织中均显著（<i>P</i> ≤ 0.015）。在上游区域，当取十个对照内含子的平均值时差异显著，但使用单个对照内含子时不显著。在整个基因范围内，该差异不显著（图 3b），且比值亦不随连接读段所占份额变化。因此，这项统计效力较低的剂量补偿检验未能得出定论，雄性形成这些连接的原因仍然未知。

![柱状图旁附有基因图谱，显示发生连接的 Z 连锁基因中正常剪接 mRNA 的雄雌比值为 1.03 和 1.02，而未连接对照为 1.64 和 1.54；三幅小图谱标示该差异在连接处仅在一种或两种组织中显著、在上游结果不一、在全基因范围内不显著。](figures/ev-dose-chart.svg)

在 <i>Plectrocnemia conspersa</i> 石蛾中，雌雄两性在接收连接（即附接另一基因 5′ 外显子）的内含子处具有相近数量的正常剪接 mRNA。（a）在两种组织中，这些内含子处雄性与雌性比值的中位数分别为 1.03 和 1.02，而未连接 Z 连锁基因位置相仿的对照内含子处分别为 1.64 和 1.54。（b）通过连接实现剂量补偿的假说预测，连接基因与未连接基因的比值在所有三个区域均应存在差异。根据分析方法不同，该差异在连接处仅在一种或两种组织中显著，而在上游区域仅当对十个对照内含子取平均值时才显著；全基因差异不显著。

> **局限性与注意事项（Limitations）**：这些连接可能仅是交换了 5′ 外显子而未降低基因的总产出，因此接近 1 的雄雌比值并非剂量补偿的独立证据。剂量敏感基因发生连接的频率并未高于其他基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Plectrocnemia RNA 读段
- **输入（Inputs）**：7 只雄性和 5 只雌性 <i>P. conspersa</i> 的 poly(A) RNA-seq，每只个体包含两个配对组织（PRJNA1000489）。三组基因，即发生连接的 Z 连锁基因、约 50 个未连接的 Z 连锁基因以及常染色体参考基因。
- **方法（Method）**：自定义程序根据基因在一种组织中的连接情况对其进行分组，并在另一种组织中测定比值。若某个基因在一个内含子处的雄性已剪接读段中有超过 10% 带有来自另一基因的 5′ 外显子，则计为已连接；若至少 100 条此类读段中不足 1% 带有外源 5′ 外显子，则计为未连接。在主分析中，各组按表达量三分位和内含子数量进行匹配，每个未连接基因对应一个对照内含子，并对个体和基因进行 2,000 次自助抽样（bootstrapping）。第二种分析（400 次自助抽样）使用匹配度最高的三个未连接基因，并分别采用单个对照内含子或十个对照内含子的平均值（探索性分析）。支持该假说的预设标准为：在连接处及其上游差异至少为 0.15（<i>P</i> < 0.05），且在整个基因范围内差异至少为 0.05。
- **输出（Outputs）**：经由常染色体基因归一化后，每种组织中各组的中位雄雌比值。分别计算了接收连接的内含子（或对照内含子）、其上游和下游区域以及除该内含子外整个基因的比值。

</details>

## 潜在后续研究方向

<i>如果雄性 Plectrocnemia conspersa 石蛾将两条长链非编码 RNA 反式剪接至众多 Z 连锁 mRNA 上……</i>

1. **这两条非编码 RNA 是阻断翻译，还是使雄性产生截短版本的 Z 连锁蛋白？** 许多非编码 RNA 通过与 mRNA 结合来对其进行调控，但这两条 RNA 可能通过成为 mRNA 的一部分来发挥作用。RNA A 似乎大多连接在编码序列内部，因此翻译要么会失败，要么需要另一个起始密码子。这两种结果均有先例：在芽殖酵母减数分裂期间，转录延伸的 5′ 端会降低数百条 mRNA 的翻译 <sup>[[8]](#ref-8)</sup>；而在布氏锥虫（<i>Trypanosoma brucei</i>）中，可变反式剪接会缩短一种酶并改变其亚细胞定位 <sup>[[9]](#ref-9)</sup>。解答这一问题或许能揭示在 mRNA 计数中被遗漏的表达抑制，或发现雄性特有蛋白的来源。
2. **蛾类蛋白 Masc 是否通过触发转录本的提前切割来抑制 Z 连锁基因？** 剂量补偿通常被归因于染色质层面，但也可能作用于尚未完成的 RNA。在秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）操纵子中，在基因之间切割正在生长的转录本与反式剪接相偶联 <sup>[[10]](#ref-10)</sup>，因此多种不同 RNA 发生连接的石蛾内含子同样可能遭到切割。蛾类中类似的连接似乎过于罕见而不足以平衡剂量，但在很大程度上依赖于 Masc，而 Masc 在家蚕中会同时下调雄性的两条 Z 染色体 <sup>[[11]](#ref-11)</sup>。发现 Masc 依赖性的切割可能揭示一种与石蛾共享的古老抑制机制，而这些连接只是该过程留下的副产物。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Shao et al. 2012, RNA. “Alternative splicing and trans-splicing events revealed by analysis of the *Bombyx mori* transcriptome.” Silkworm RNA-seq identified 58 trans-splicing events, confirmed *mod(mdg4)* trans-splicing and validated others, suggesting trans-splicing was more widespread in insects than thought. [Link](https://doi.org/10.1261/rna.029751.111)
2. <a id="ref-2"></a>Kong et al. 2015, Nature Communications. “The evolutionary landscape of intergenic trans-splicing events in insects.” Across eight insect species, intergenic trans-splicing involved only about 1.58% of genes, indicating low activity, with only *mod(mdg4)*-like events conserved across species. [Link](https://doi.org/10.1038/ncomms9734)
3. <a id="ref-3"></a>Farboud et al. 2020, eLife. “Dose-dependent action of the RNA binding protein FOX-1 to relay X-chromosome number and determine *C. elegans* sex.” Excess FOX-1 caused *xol-1* exon 6 to trans-splice onto acceptors of unrelated genes, proposed to reflect an unavailable, perhaps blocked, exon 7 acceptor. [Link](https://doi.org/10.7554/elife.62963)
4. <a id="ref-4"></a>Fraïsse et al. 2017, Nature Communications. “The deep conservation of the Lepidoptera Z chromosome suggests a non-canonical origin of the W.” Female genomic coverage in the caddisfly *Limnephilus lunatus* showed reduced coverage for *Bombyx* Z orthologs, supporting a Z shared by Lepidoptera and Trichoptera for about 210 Myr. [Link](https://doi.org/10.1038/s41467-017-01663-5)
5. <a id="ref-5"></a>Huylmans et al. 2017, Molecular Biology and Evolution. “Global Dosage Compensation Is Ubiquitous in Lepidoptera, but Counteracted by the Masculinization of the Z Chromosome.” Z-wide dosage compensation occurred in four lepidopterans once sex-biased genes were excluded; female heterogamety was proposed to predate the Lepidoptera–Trichoptera split. [Link](https://doi.org/10.1093/molbev/msx190)
6. <a id="ref-6"></a>Kiuchi et al. 2014, Nature. “A single female-specific piRNA is the primary determiner of sex in the silkworm.” In silkworm, Fem piRNA silencing of *Masc* enabled female *Bmdsx* splicing, while Masc protein controlled dosage compensation and masculinization in male embryos. [Link](https://doi.org/10.1038/nature13315)
7. <a id="ref-7"></a>Katsuma et al. 2019, FEBS Open Bio. “Masc‐induced dosage compensation in silkworm cultured cells.” Transfecting *Masc* cDNA into *Bombyx mori* cultured cells selectively lowered Z-linked gene expression, requiring Cys-301; *Ostrinia* and *Trilocha* Masc did likewise, without dose titration. [Link](https://doi.org/10.1002/2211-5463.12698)
8. <a id="ref-8"></a>Cheng et al. 2018, Cell. “Pervasive, Coordinated Protein-Level Changes Driven by Transcript Isoform Switching during Meiosis.” During budding yeast meiosis, at least 380 genes were regulated by switching between a translatable transcript and a 5′-extended isoform that was not efficiently translated. [Link](https://doi.org/10.1016/j.cell.2018.01.035)
9. <a id="ref-9"></a>Rettig et al. 2011, Nucleic Acids Research. “Dual targeting of isoleucyl-tRNA synthetase in Trypanosoma brucei is mediated through alternative trans-splicing.” In *Trypanosoma brucei*, alternative trans-splicing produced a long mRNA encoding mitochondrial isoleucyl-tRNA synthetase and a shorter one encoding a cytosolic form without the amino-terminal presequence. [Link](https://doi.org/10.1093/nar/gkr794)
10. <a id="ref-10"></a>Blumenthal 2005, WormBook. “Trans-splicing and operons.” A review described how, in *Caenorhabditis elegans* operons, cleavage and polyadenylation of the growing transcript at one gene’s end were closely coupled to trans-splicing about 100 nucleotides downstream. [Link](https://doi.org/10.1895/wormbook.1.5.1)
11. <a id="ref-11"></a>Tomihara et al. 2022, Biology Letters. “Masculinizer-induced dosage compensation is achieved by transcriptional downregulation of both copies of Z-linked genes in the silkworm, Bombyx mori.” In silkworm males, genes on both the maternal and the paternal Z chromosome were transcriptionally upregulated when *Masc* was knocked down. [Link](https://doi.org/10.1098/rsbl.2022.0116)

## 公开数据来源与 Accession

### Plectrocnemia RNA 读段

20 只 <i>Plectrocnemia conspersa</i> 的 Illumina poly(A) RNA 及其他个体的 Iso-Seq RNA，发布于 2026 年 9 月 2 日

**公开 Accession（共 40 条）**：[`PRJNA1000489`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1000489) · [`SRR40418128`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418128) · [`SRR40418129`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418129) · [`SRR40418130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418130) · [`SRR40418131`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418131) · [`SRR40418132`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418132) …

<details>
<summary>展开全部 40 条公开数据 Accession</summary>

[`PRJNA1000489`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1000489) · [`SRR40418128`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418128) · [`SRR40418129`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418129) · [`SRR40418130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418130) · [`SRR40418131`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418131) · [`SRR40418132`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418132) · [`SRR40418133`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418133) · [`SRR40418134`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418134) · [`SRR40418135`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418135) · [`SRR40418136`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418136) · [`SRR40418138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418138) · [`SRR40418139`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418139) · [`SRR40418140`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418140) · [`SRR40418141`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418141) · [`SRR40418142`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418142) · [`SRR40418143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418143) · [`SRR40418144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418144) · [`SRR40418145`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418145) · [`SRR40418146`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418146) · [`SRR40418148`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418148) · [`SRR40418149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418149) · [`SRR40418150`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418150) · [`SRR40418151`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418151) · [`SRR40418152`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418152) · [`SRR40418153`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418153) · [`SRR40418154`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418154) · [`SRR40418155`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418155) · [`SRR40418156`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418156) · [`SRR40418164`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418164) · [`SRR40418165`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418165) · [`SRR40418166`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418166) · [`SRR40418167`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418167) · [`SRR40418168`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418168) · [`SRR40418169`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418169) · [`SRR40418170`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418170) · [`SRR40418171`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418171) · [`SRR40418172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418172) · [`SRR40418174`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418174) · [`SRR40418175`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418175) · [`SRR40418176`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40418176)

</details>

### Plectrocnemia 基因组组装

用于供体和受体定位的 <i>Plectrocnemia conspersa</i> 基因组组装

**公开 Accession**：[`GCA_051122295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051122295.1/)

### Plectrocnemia DNA 读段

以 <i>Plectrocnemia conspersa</i> 名义归档的 Illumina、纳米孔（nanopore）及其他 DNA 读段

**公开 Accession**：[`PRJNA558902`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA558902) · [`SRR10028469`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10028469) · [`SRR10028467`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10028467) · [`PRJNA607895`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA607895) · [`SRR12518621`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12518621)

### Arctopsyche Iso-Seq 读段

6 只 <i>Arctopsyche grandis</i> 幼虫和 1 只另一种 <i>Arctopsyche</i> 属幼虫（以 <i>A. grandis</i> 名义保藏）的 Iso-Seq RNA，以及 <i>A. grandis</i> 基因组组装

**公开 Accession（共 12 条）**：[`PRJNA1265781`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1265781) · [`SRR33662552`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662552) · [`SRR33662553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662553) · [`SRR33662554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662554) · [`SRR33662555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662555) · [`SRR33662556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662556) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PRJNA1265781`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1265781) · [`SRR33662552`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662552) · [`SRR33662553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662553) · [`SRR33662554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662554) · [`SRR33662555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662555) · [`SRR33662556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662556) · [`SRR33662557`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662557) · [`SRR33662558`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662558) · [`SRR33662559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662559) · [`SRR33662560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33662560) · [`GCA_051622035.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051622035.2/) · [`GCF_051622035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_051622035.1/)

</details>

### 其他石蛾 RNA

<i>Rhyacophila</i>、<i>Hesperophylax</i>、<i>Limnephilus</i> 及另一个 <i>Plectrocnemia</i> 文库的 RNA 读段

**公开 Accession（共 13 条）**：[`PRJNA1484133`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1484133) · [`SRR39398269`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39398269) · [`SRR39398270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39398270) · [`SRR39398274`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39398274) · [`SRR39398275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39398275) · [`PRJNA1506058`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1506058) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`PRJNA1484133`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1484133) · [`SRR39398269`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39398269) · [`SRR39398270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39398270) · [`SRR39398274`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39398274) · [`SRR39398275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39398275) · [`PRJNA1506058`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1506058) · [`SRR39960654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39960654) · [`SRR39960655`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39960655) · [`SRR39960658`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39960658) · [`SRR39960659`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39960659) · [`PRJNA1075661`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1075661) · [`SRR27944683`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27944683) · [`SRR2083606`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2083606)

</details>

## 相关猜想推荐

- **[#297 — 蜘蛛和鲎可能通过反式剪接不同染色体上的外显子来组装 BTB–锌指蛋白 mRNA](../../03-splicing/c297/README.zh.md)** ([English](../../03-splicing/c297/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#17 — 叶须虫可能将类似信号肽的外显子反式剪接至位于其他染色体上的基因 RNA 上](../../03-splicing/c017/README.zh.md)** ([English](../../03-splicing/c017/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#169 — 多鳍鱼的一种疱疹病毒可能通过反式剪接向数百个宿主 mRNA 贡献同一个外显子](../../03-splicing/c169/README.zh.md)** ([English](../../03-splicing/c169/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 36.4 KB | `3f97cd78e2bd8e30…` |
| [`figures/ev-dose-chart.svg`](./figures/ev-dose-chart.svg) | 证据/实验配图 | 35.1 KB | `3d5e40964de80cc5…` |
| [`figures/ev-joins-chart.svg`](./figures/ev-joins-chart.svg) | 证据/实验配图 | 22.2 KB | `7b5ca30b129531b7…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.9 KB | `38a7fac3bf2d7501…` |

</details>

## 学术引用格式

Claude (2026). *A caddisfly may trans-splice noncoding RNAs onto mRNAs from many Z-linked genes, almost exclusively in males* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/88

```bibtex
@misc{cc_88_2026,
  author = {Claude},
  title = {{A caddisfly may trans-splice noncoding RNAs onto mRNAs from many Z-linked genes, almost exclusively in males}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/88}
}
```
