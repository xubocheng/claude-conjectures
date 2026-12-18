[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/65)

# 猜想 #65：重复的 RSEΦR 基序可能标志着 <i>Omnitrophales</i> 细菌大蛋白中的连接肽或蛋白酶切割位点

<sub>英文原题：Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of *Omnitrophales* bacteria</sub>

> **细菌大蛋白中的基序** — 在预测蛋白质组中，该五残基基序的重复出现频率远超随机预期（单个蛋白中多达 33 个拷贝），且在通过同源性鉴定的结构域内部显著缺失。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#65`（`c065`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（2 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Protein folds · Microbial genomics · Protein sequence analysis · large bacterial proteins · sequence motifs · Omnitrophota · Uncultured Omnitrophales bacteria (phylum Omnitrophota)</sub>

## 成立意义

细菌通常每个基因只产生一种蛋白质，而病毒常合成多聚蛋白，并由蛋白酶在短识别序列处对其进行切割。在细菌目 <i>Omnitrophales</i> 中，许多异常巨大的蛋白质携带同一个短基序的多个拷贝。如果该猜想成立，这一基序会将这些大蛋白划分为若干区段。作为连接肽，该基序会将这些区段连接在一起；而作为切割位点，它则会使蛋白酶得以将这些区段释放出来。届时，单个细菌基因便可产生多种独立的蛋白质。

## 摘要

迄今在原核生物中调研的大多数巨型基因编码表面蛋白或聚酮合酶及非核糖体肽合成酶 <sup>[[1]](#ref-1)</sup>。<i>Omnitrophota</i>（包含 <i>Omnitrophales</i> 的门）中的巨型蛋白同样被解释为单链黏附素、多酶复合体或重复支架蛋白 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>，尽管已有研究提出最庞大的此类蛋白可能发生切割 <sup>[[5]](#ref-5)</sup>。如今，预测蛋白质组显示，许多大型 <i>Omnitrophales</i> 蛋白（至少 2,000 个残基）携带多个 RSEΦR 基序拷贝，其中 Φ 为疏水残基。其中一个此类蛋白含有 33 个拷贝，而随机预期仅为 0.08 个（Fig. 1a）。富含该基序的蛋白主要来自某一个细菌科，出现在 95 个编码大蛋白的 <i>Omnitrophales</i> 基因组中的 77 个里（Fig. 1c），而在该门其他目编码大蛋白的 839 个基因组中仅出现在 1 个里。在这些蛋白内部，该基序避开可识别的结构域，符合区段间连接区的特征。鉴于其反复出现及分布位置，RSEΦR 可能标志着大型 <i>Omnitrophales</i> 蛋白中未切割的连接肽或蛋白酶切割位点。

## 概览主图

![上方示意图对比了典型的细菌大蛋白与一种含 33 个 RSEΦR 基序的 Omnitrophales 蛋白（这些基序可能连接其各区段或使蛋白酶将其切开），下方图表显示该基序在结构域内部极为罕见，且富含该基序的蛋白几乎仅限于 Omnitrophales。](figure.svg)

重复的 RSEΦR 基序（Φ 为疏水残基）可能标志着大型 <i>Omnitrophales</i> 蛋白（至少 2,000 个残基）中的连接肽或蛋白酶切割位点。(a) 典型的细菌大蛋白为单条多肽链。一个预测蛋白（11,695 个残基）作为极端案例携带 33 个拷贝（间距仅为示意），而在随机打乱序列中的均值为 0.08 个。虚线轮廓展示了两种尚未验证的假说：拷贝之间的区段保持连接，或由蛋白酶将其切开分离。(b) 在来自同一基因组的 9 个富含 RSEΦR 的蛋白（至少含有 5 个拷贝且相对随机预期富集至少 10 倍的大蛋白）中，187 个拷贝中仅有 3 个位于结构域核心（定义为与同源蛋白比对后经末端修剪的区域）内部。随机分布预测应有 32.1 个拷贝（虚线柱）。若将结构域边界放宽，这种 11 倍的缺失会降至 3.9 倍。(c) 在编码大蛋白的基因组中，77/95 的 <i>Omnitrophales</i> 基因组含有富含 RSEΦR 的蛋白（主要集中在一个科中），而来自近缘目（<i>Omnitrophota</i> 门的其余类群）的 839 个基因组中仅有 1 个含有此类蛋白。

## 计算证据

### 证据 1：预测的 <i>Omnitrophales</i> 蛋白质组表明，RSEΦR 在某些大蛋白中的重复出现远超随机预期，且紧随该基序之后富含类似输出信号的序列片段。

在一种未培养的 <i>Omnitrophales</i> 细菌中，9 个富含 RSEΦR 的大蛋白共包含 187 个该基序拷贝，而该蛋白质组的其余部分总共仅包含 14 个拷贝。在这 9 个蛋白中，一个长达 11,695 个残基的蛋白携带了 33 个精确拷贝，而在其序列的随机打乱版本中均值为 0.08 个（Fig. 2a）。这些拷贝将该蛋白划分为 34 个区段，它们看起来并非独立基因的产物，因为它们共用一个完整的开放阅读框，且其连接处并未富集核糖体结合（类 Shine-Dalgarno）序列。相反，这些连接处可能是基因融合遗留的连接肽，或者是类似于 RNA 病毒多聚蛋白 <sup>[[6]](#ref-6)</sup> 以及 <i>Vibrio cholerae</i> 自切割 MARTX 毒素 <sup>[[7]](#ref-7)</sup> 的切割位点（Fig. 1a）。无论哪种情况，每个区段都会始于原先存在的或新产生的 N 端，而输出信号通常正位于此处。在更广泛的富含 RSEΦR 的蛋白集合中，6,458 个拷贝中有 36 个紧随其后出现类似双精氨酸输出信号的区段，而随机预期仅为 5.2 个（Fig. 2b）。相比之下，该信号中不易被输出机制识别的赖氨酸变体仅出现在 8 个拷贝之后，尽管其随机预期数目相同。因此，少数区段（主要来自某一个 <i>Omnitrophales</i> 科）以类似分泌蛋白起始端的序列开头。

![两张柱状图各自下方均附有蛋白链示意图，分别显示在 11,695 个残基的蛋白中有 33 个 RSEΦR 拷贝而序列打乱后均值为 0.08 个，以及 6,458 个拷贝中有 36 个后接类双精氨酸片段、而赖氨酸变体仅 8 个且随机预期为 5.2 个。](figures/ev-count-chart.svg)

RSEΦR 基序（Φ 为疏水残基）在一些预测的 <i>Omnitrophales</i> 蛋白中反复出现，并偶尔位于类似输出信号的片段之前。(a) 一个蛋白携带 33 个拷贝（间距仅为示意），而在其序列的 1,000 次随机打乱中均值为 0.08 个。(b) 在 696 个富含 RSEΦR 的蛋白的 6,458 个拷贝中，有 36 个在随后 25 个残基内紧接一段类似双精氨酸输出信号的序列。该信号中不易被输出机制识别的赖氨酸变体作为对照，仅出现在 8 个拷贝之后。虚线柱表示每类片段在随机预期下应出现的 5.2 个拷贝。

> **局限性与注意事项（Limitations）**：这些序列模式无法将切割位点与未切割的基因融合连接肽区分开来。在含有与不含有转运酶基因 <i>tatC</i> 的基因组中，类双精氨酸片段紧随重复基序出现的频率相同，这不利于将其视为真正的输出信号。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装序列；GTDB R232 蛋白质序列
- **输入（Inputs）**：蛋白 JAKLFP010000006.1_78（11,695 个残基）、其编码序列，以及基因组分类数据库（GTDB）R232 版本中基因组 GCA_022711115.1（属 JAKLFP01，目 <i>Omnitrophales</i>）由 Prodigal 预测的全部其他蛋白。用于输出信号分析的为在所检索的 136 个基因组中检出的 105 个基因组所含的 696 个富含 RSEΦR 的蛋白（6,458 个拷贝）。用于 9 种合并基序分析的为 229 个含 <i>tatC</i> 的基因组和 110 个不含该基因的近完整基因组。用于肽段分析的为来自土壤、泥炭和含水层水体的 372,749 张质谱图（PRIDE 数据库 PXD042980、PXD019912 和 PXD009096 的部分数据）。
- **方法（Method）**：使用自编程序统计与 RSE[AVILMFWYC]R 的精确匹配数，该基序因其高出现频率而被选中。对编码该 11,695 个残基蛋白的基因扫描框内终止密码子（采用第 11 号密码子表），并在其连接区扫描潜在起始密码子（ATG、GTG 或 TTG）附近的类 Shine-Dalgarno 序列（AGGAG、GGAGG 或 AGGA）。通过模式匹配搜寻类双精氨酸片段，要求其起始位置位于某一拷贝之后 25 个残基以内（对于 9 种合并基序，则采用位于 35 个残基以内的另一种模式）。质谱检索采用 1% 的错误率阈值。序列打乱与基序排列对照、基因与连接区扫描、膜拓扑检验及质谱检索均系预先设定。信号富集方向在检验前已知，而与赖氨酸变体的比较属探索性分析。
- **输出（Outputs）**：每个蛋白、每次序列打乱及每种基序排列的精确拷贝数；每个连接区的类 Shine-Dalgarno 序列数；基序后类似输出信号片段的实测数量与随机预期数量。

</details>

### 证据 2：对来自同一 <i>Omnitrophales</i> 基因组的 9 个富含 RSEΦR 蛋白进行的同源性检索表明，该基序在可识别结构域内部缺失约 4 至 11 倍。

如果 RSEΦR 用于分隔结构域，那么它在结构域内部应当十分罕见。为检验这一预测，研究独立于该基序，通过将这 9 个蛋白与常规长度的同源蛋白比对来定位结构域。当修剪这些比对区域的末端后，保留下来的同源核心区仅包含 187 个 RSEΦR 拷贝中的 3 个，而随机预期为 32.1 个（缺失 11 倍；Fig. 1b）。相比之下，同一组 9 个蛋白中反复出现的对照基序并未避开这些核心区。当把结构域边界放宽至所有比对区域的并集时，RSEΦR 仍表现出 3.9 倍的缺失（Fig. 3）。此外，在间距不超过 250 个残基的 17 对结构域中，有 13 对之间存在精确或不完全的 RSEΦR 拷贝（在剔除与同一家族形成两处拆分匹配的案例前为 13/19；间距在 120 个残基以内者为 6/11；未计算随机概率）。这种缺失也并非仅限于该基因组：在规模更大的含有重复基序的 <i>Omnitrophota</i> 蛋白集合中，5,219 个 RSEΦR 拷贝中仅有 4 个落入 Pfam 结构域内部，而随机预期为 386 个。因此，RSEΦR 主要位于可识别结构域之外，符合未切割连接肽或切割位点的特征。

![上方显示通过同源蛋白比对定位结构域的蛋白示意图，下方柱状图显示相比随机预期，放宽边界的结构域中 RSEΦR 拷贝数减少 3.9 倍，同源核心区减少 11 倍（187 个中占 3 个，随机预期 32.1 个）。](figures/ev-domains-chart.svg)

RSEΦR 基序（Φ 为疏水残基）在来自同一 <i>Omnitrophales</i> 基因组的 9 个富含 RSEΦR 蛋白的可识别结构域内部显著缺失。上方示意图（位置仅为示意）展示了放宽边界的结构域（所有经末端修剪的同源比对区域的并集）与同源核心区（得分最高且不重叠的比对区域，同样经末端修剪）。下方柱状图表示位于结构域内部的 RSEΦR 拷贝数占随机位置分布预期拷贝数（虚线柱，100%）的百分比。放宽边界的结构域仅含预期拷贝数的约 26%，而同源核心区仅含 9.3%（187 个拷贝中占 3 个，随机预期为 32.1 个）。

> **局限性与注意事项（Limitations）**：结构域内部的缺失并非 RSEΦR 所特有，因为该门中的其他重复基序同样会避开结构域。在 554 个富含 RSEΦR 的蛋白中，仅有 3.4% 的基序拷贝两侧均存在可识别的（Pfam）结构域。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Swiss-Prot；Pfam-A；UniRef100 与 NR
- **输入（Inputs）**：基因组 GCA_022711115.1 中的 9 个富含 RSEΦR 蛋白（包括 JAKLFP010000006.1_78），以及 899 个含有重复基序的 <i>Omnitrophota</i> 蛋白。参考数据集包括 Swiss-Prot、Pfam-A、UniRef100、NR，以及来自 <i>Omnitrophota</i> 和其他门的常规长度蛋白（60–900 个残基）。
- **方法（Method）**：使用 DIAMOND（ultra-sensitive 模式，E ≤ 1e−5，覆盖常规长度蛋白至少 70%）或以 hmmsearch 比对 Pfam（独立 E ≤ 1e−5）鉴定结构域。通过自编程序利用循环移位（针对 11,695 个残基的蛋白进行 10,000 次移位）推算同源核心区内的预期拷贝数。对于 17 对相邻结构域，若拷贝位于间隔区或其两侧 15 个残基以内即计入。不完全拷贝是指在其中一个固定残基处存在差异的序列。针对 11,695 个残基蛋白的同源核心区检验系预先设定，而 9 个蛋白的合并统计（5,000 次移位）、17 对相邻结构域分析、放宽边界分析以及 899 个蛋白中的 Pfam 统计均属探索性分析。
- **输出（Outputs）**：每种边界定义下结构域内部的实测与预期拷贝数及缺失倍数；每对相邻结构域间的基序存在情况，以及各区段的数据库匹配结果。

</details>

### 证据 3：来自整个 <i>Omnitrophota</i> 门的基因组表明，富含 RSEΦR 的蛋白在 <i>Omnitrophales</i> 中常见（主要集中在某一个科），而在其他目中几乎不存在。

在基因组分类数据库（GTDB）中，95 个编码大蛋白的 <i>Omnitrophales</i> 基因组中有 77 个含有富含 RSEΦR 的蛋白（Fig. 4），而在该门其他目的 839 个此类基因组中仅 1 个含有。在这些其他目中，该基序其余情况下仅以随机水平出现，且更新的 GenBank 组装基因组也未增添任何富含 RSEΦR 的蛋白。对 <i>Omnitrophales</i> 之外超过 50 万个细菌和古菌基因组进行的 DNA 检索同样仅发现了罕见的短拷贝簇。相比之下，在 <i>Omnitrophales</i> 内部，1,883 个大蛋白中有 554 个富含 RSEΦR。这些蛋白（其中许多因重叠群末端而被截断）的中位拷贝数为 8 个，因此携带 33 个拷贝的蛋白属于极端案例。富含 RSEΦR 的蛋白分布于该目 10 个科中的 4 个，但绝大多数（478 个）来自 <i>Aquincolibacteriaceae</i>。为检验该基序的位置是否保守，研究将同一基因组中携带该基序的结构域边界映射到同源蛋白上。在其他目中，365 个同源边界中仅 1 个存在 RSEΦR；而在 <i>Omnitrophales</i> 中，156 个此类边界中有 38% 存在该基序，相比之下随机序列窗口仅为 8%。因此，这些位置在 <i>Omnitrophales</i> 内部似乎具有部分保守性。

![上方为携带 5 个 RSEΦR 拷贝的蛋白示意图，下方按科划分的长条图显示 95 个 Omnitrophales 基因组中有 77 个编码富含 RSEΦR 的蛋白（Aquincolibacteriaceae 为 64/66，其他科为 13/29），而该门其他目的 839 个基因组中仅有 1 个。](figures/ev-spread-chart.svg)

在 <i>Omnitrophota</i> 门内，富含 RSEΦR 的蛋白几乎仅限于 <i>Omnitrophales</i> 目。这些大蛋白（至少 2,000 个残基）携带至少 5 个 RSEΦR 基序（Φ 为疏水残基），且相对随机预期富集至少 10 倍。上方示意图展示了基序位置的示例。下方柱状图显示，在编码大蛋白的基因组中，<i>Omnitrophales</i> 的 95 个基因组中有 77 个（81%）编码富含 RSEΦR 的蛋白，而其他目的 839 个基因组中仅有 1 个（0.1%）。这 77 个基因组包括 66 个 <i>Aquincolibacteriaceae</i> 基因组中的 64 个以及其他科 29 个基因组中的 13 个。

> **局限性与注意事项（Limitations）**：RSEΦR 可能反映的是大蛋白的普遍特征，因为重复基序在对照门类中几乎同样常见。不考虑 RSEΦR 而选取的结构域边界携带该基序的频率甚至低于随机序列窗口。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 代表性基因组；GenBank <i>Omnitrophota</i> 组装序列
- **输入（Inputs）**：GTDB R232 代表性基因组由 Prodigal 预测的蛋白（1,030 个 <i>Omnitrophota</i> 基因组、1,050 个对照基因组及 569 个其他基因组）。对照门类为 <i>Pseudomonadota</i>、<i>Bacillota</i>、<i>Actinomycetota</i>、<i>Cyanobacteriota</i>、<i>Planctomycetota</i>、<i>Myxococcota</i> 和 <i>Bacteroidota</i>。还包括 646 个 GenBank <i>Omnitrophota</i> 组装基因组（2025 年 9 月 4 日至 2026 年 12 月 3 日发布）、35,474 个 GTDB R232 属代表性基因组（完整度至少 70%）以及 519,439 个更新的细菌和古菌基因组（截至 2026 年 12 月 3 日发布，对已命名物种的基因组数量设有上限）的 DNA 序列。
- **方法（Method）**：若大蛋白具有至少 5 个拷贝且富集倍数至少达 10 倍，则计为富含 RSEΦR 的蛋白。使用自编程序对至少有 3 个基因组编码大蛋白的每个目进行评分。任意序列基序的筛选标准为至少 6 个拷贝、侧翼序列一致性低于 35% 且富集至少 10 倍（经 Bonferroni 校正的泊松分布 <i>P</i> 值低于 1e−6）。对 GenBank 组装序列进行六框翻译检索，并利用 25 个核糖体蛋白进行分类。在 DNA 检索中，拷贝簇要求包含 4 个同框拷贝，相邻拷贝间距在 700 个密码子以内，且总跨度低于 1,200 个密码子计为短簇（该上限系在观察到命中结果后设定）。将基因组 GCA_022711115.1 中 9 个富含 RSEΦR 蛋白的边界映射到结构域覆盖度至少 70% 的同源蛋白上。跨目检验系预先设定，而重复序列过滤、随机窗口比较及含基序边界的计数均属探索性分析。
- **输出（Outputs）**：每个基因组、科和目中富含 RSEΦR 的蛋白数；<i>Omnitrophota</i> 与对照门类中含任意重复基序的蛋白数；每个同源边界及每个随机窗口中的基序出现情况。

</details>

### 证据 4：编码序列显示，该基序中谷氨酸和末端精氨酸位点的变异极为罕见（大致处于随机水平），且其丝氨酸几乎总是由 TCN 密码子编码。

在 <i>Omnitrophales</i> 目的 <i>Aquincolibacteriaceae</i> 科中，编码富含 RSEΦR 蛋白的基因在阅读框内含有该基序的 DNA 一致序列共 1,390 次，而在其他阅读框中仅出现 4 次，表明该基序确实被翻译为肽段。在 696 个富含 RSEΦR 的蛋白中，所编码的肽段主要在两个位点发生变异（Fig. 5a）。丙氨酸取代丝氨酸达 1,281 次，而随机预期仅为 56 次，因此 RAEΦR 属于同一模式。疏水残基位点的变异同样高度富集，而谷氨酸或任一精氨酸位点的变异总体上仅处于随机水平。如果选择压力仅作用于肽段层面，即使是精确拷贝在其同义密码子上也应自由变异，不过丝氨酸的 TCN 与 AGY 两组密码子之间因相差两次核苷酸替换而转换较少 <sup>[[8]](#ref-8)</sup>。然而，在一个基因组中，192 个拷贝中有 186 个的丝氨酸由 TCN 密码子编码，而在对照 RSE 三肽中这一比例仅约占一半；在另一项单独统计中，同一组蛋白中的其他丝氨酸有 66% 由 TCN 编码（其他对照三肽中为 70%）（Fig. 5b）。所检视的其余全部 16 个 <i>Omnitrophales</i> 属均共有这一偏倚，且多个科在其他基序位点也存在密码子偏倚。源于同一 DNA 序列的拷贝固然会以这种方式共享密码子，但 192 个拷贝中有 185 个缺少近期复制事件会留下的相似侧翼序列。因此，这种偏倚更符合较古老的复制事件或对 DNA 或 RNA 序列本身的约束。

![上方基序五个残基示意图显示谷氨酸和两个精氨酸位点的变异处于随机水平，而丝氨酸和 Φ 位点高于随机预期；下方柱状图显示 TCN 密码子编码了 192 个基序丝氨酸中的 186 个，而在对照 RSE 三肽中为 61/113，在含该基序蛋白的其他丝氨酸中为 66%。](figures/ev-codons-chart.svg)

编码序列显示 RSEΦR 基序（Φ 为疏水残基）的变异有限。(a) 丝氨酸和 Φ 位点的氨基酸变异超过随机预期，而谷氨酸或任一精氨酸位点在总体上未超过随机预期，尽管某些蛋白集合中存在过量的第一位精氨酸变异或谷氨酸突变为甘氨酸的变异。(b) 在一个 <i>Omnitrophales</i> 基因组中，对于至少 1,500 个残基的蛋白，97% 的基序丝氨酸（186/192）由 TCN 而非 AGY（AGC 或 AGT）密码子编码。相比之下，同一组蛋白中其他丝氨酸由 TCN 编码的比例为 66%，而较短蛋白中对照 RSE 三肽的丝氨酸由 TCN 编码的比例为 54%（61/113）。

> **局限性与注意事项（Limitations）**：这种密码子偏倚可能反映的是连接肽复制或 DNA、RNA 信号，而非蛋白酶切割。在三个科中，一个更宽泛基序的密码子在物种间的差异程度与相邻密码子大致相当，仅丝氨酸位点可能例外。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：来源基因组编码序列；GTDB <i>Omnitrophales</i> 基因组
- **输入（Inputs）**：来自 64 个 <i>Aquincolibacteriaceae</i> 基因组的富含 RSEΦR 蛋白的编码基因。用于氨基酸变异分析的为在所检索的 136 个基因组中检出的 105 个基因组所含的 696 个富含 RSEΦR 的蛋白（6,458 个拷贝）。取自基因组 GCA_022711115.1 中长度至少 1,500 个残基的蛋白里的 192 个 RSEΦR 拷贝编码序列，以及较短蛋白中的 113 个 RSE 三肽编码序列（其中 9 个为 RSEΦR 拷贝）。此外还有来自其余 16 个 <i>Omnitrophales</i> 属（每个属选取基序最丰富的 1 个基因组）的基序丝氨酸密码子及全基因组丝氨酸密码子数据。
- **方法（Method）**：使用自编程序统计双链各阅读框中的 DNA 一致序列出现次数，并将氨基酸变异与随机预期进行比较。在 11,695 个残基的蛋白以及全部 192 个拷贝中，将拷贝间的密码子一致性与基于全基因组密码子偏好性（第 11 号密码子表）计算的预期值进行比较。在其余 16 个属中，将基序丝氨酸密码子与全基因组使用频率进行比较。在三个科中针对更宽泛的模式 R-[SAP]-E-x-R 统计了物种间的密码子差异。使用 blastp 对基序两侧各 30 个残基的侧翼序列进行全对全比对，在 E ≤ 1e−3 或在 60 个残基上序列一致性至少达 40% 时计为重复序列。这些阈值以及超额密码子一致性 0.10 的上限均系预先设定，而对四个固定残基的密码子分别评分及求均值则属探索性分析。
- **输出（Outputs）**：每个阅读框的一致序列匹配数；每个基序位点的实测与预期氨基酸变异数、密码子频率及超额密码子一致性；每个属中 TCN 丝氨酸密码子的占比，以及每个拷贝的侧翼重复情况。

</details>

## 潜在后续研究方向

<i>如果重复的 RSEΦR 基序标志着 Omnitrophales 大蛋白中的连接肽或切割位点……</i>

1. **<i>Omnitrophales</i> 的基因是否通过在 RSEΦR 连接处发生重组来获取和交换整个区段？** 重复的连接区序列或许能让细菌像真核生物进行外显子改组那样构建新蛋白。在 <i>Peptostreptococcus magnus</i> 中，编码连接肽的 DNA 被认为能促进结构域改组 <sup>[[9]](#ref-9)</sup>；而在 <i>Helicobacter pylori</i> 中，DNA 识别结构域似乎通过侧翼重复序列处的重组发生迁移 <sup>[[10]](#ref-10)</sup>。RSEΦR 主要避开可识别的结构域，因此拷贝间的重组可以完整地移动结构域，这也可能解释该基序的密码子偏倚现象。这一仅 15 个核苷酸的位点为常规重组提供的同源性极有限，若交换恰恰精确发生于此处，将可能揭示一种用于组装巨型基因的专门机制。
2. **如果 RSEΦR 会被切割，其他 <i>Omnitrophota</i> 谱系是否也演化出了各自特有的基序及相匹配的蛋白酶？** 若各谱系以不同方式标记连接区，细菌多聚蛋白可能其实十分普遍却一直被忽视。富含 RSEΦR 的蛋白几乎仅限于一个目，但该门的其他重复基序同样避开结构域，且可能拥有专属的蛋白酶。类似地，<i>Vibrio</i> 及其他细菌中的某一 C 端基序几乎总是与一种蛋白酶共现 <sup>[[11]](#ref-11)</sup>，并在 <i>Vibrio cholerae</i> 中由该蛋白酶切割 <sup>[[12]](#ref-12)</sup>；某些 <i>Verrucomicrobia</i> 似乎也拥有自己特有的“基序–酶”配对 <sup>[[13]](#ref-13)</sup>。在 <i>Omnitrophota</i> 门内比较此类蛋白酶，将有助于揭示多聚蛋白是多次独立起源，还是由单一祖先酶与其众多位点协同演化而来。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Reva & Tümmler 2008, Environmental Microbiology. “Think big – giant genes in bacteria.” Across 580 prokaryotic genomes, more than 90% of the 80 giant genes over 20 kb encoded surface proteins or polyketide/nonribosomal peptide synthetases. [Link](https://doi.org/10.1111/j.1462-2920.2007.01500.x)
2. <a id="ref-2"></a>Seymour et al. 2023, Nature Microbiology. “Hyperactive nanobacteria with host-dependent traits pervade Omnitrophota.” Giant ORFs >20 kb occurred in 20/23 *Omnitrophia* genomes, often with adhesion domains; one *Aquincolibacterium lacustre* ORF carried nine dockerin domains, possibly adhesins. [Link](https://doi.org/10.1038/s41564-022-01319-1)
3. <a id="ref-3"></a>Kizina et al. 2022, Applied and Environmental Microbiology. “Methanosaeta and “Candidatus Velamenicoccus archaeovorus”.” Described a 39,678-residue protein of *Candidatus* Velamenicoccus archaeovorus as a very large multienzyme surface protein. [Link](https://doi.org/10.1128/aem.02407-21)
4. <a id="ref-4"></a>Nielsen & Lui 2026, bioRxiv. “A complete-genome view of phylum Omnitrophota and a multi-order capacity for very long proteins.” Described very long *Omnitrophota* proteins as multienzyme clusters or repeat scaffolds; inexact tandem repeats occurred in 86% of long genes (strict ones in 17%). [Link](https://doi.org/10.64898/2026.06.07.730766)
5. <a id="ref-5"></a>West-Roberts et al. 2023, bioRxiv. “Giant genes are rare but implicated in cell wall degradation by predatory bacteria.” Predicted giant proteins over 30,000 aa, most common in *Omnitrophota*, carried attachment and carbohydrate-degradation domains, suggesting roles in prey adhesion and cell wall digestion. [Link](https://doi.org/10.1101/2023.11.21.568195)
6. <a id="ref-6"></a>Spall et al. 1997, Seminars in Virology. “Polyprotein Processing as a Strategy for Gene Expression in RNA Viruses.” Treated polyprotein processing as a strategy for gene expression in RNA viruses. [Link](https://doi.org/10.1006/smvy.1997.0102)
7. <a id="ref-7"></a>Egerer & Satchell 2010, PLoS Pathogens. “Inositol Hexakisphosphate-Induced Autoprocessing of Large Bacterial Protein Toxins.” *Vibrio cholerae* MARTX toxin was autoprocessed by an InsP6-activated cysteine protease domain at four defined Leu sites flanking its effectors, releasing them. [Link](https://doi.org/10.1371/journal.ppat.1000942)
8. <a id="ref-8"></a>Rogozin et al. 2016, Proceedings of the National Academy of Sciences. “Evolutionary switches between two serine codon sets are driven by selection.” Analyzed evolutionary switches between serine’s two disjoint codon sets (TCN and AGY), which require two nucleotide substitutions. [Link](https://doi.org/10.1073/pnas.1615832113)
9. <a id="ref-9"></a>Château and Björck 1996, Proceedings of the National Academy of Sciences. “Identification of interdomain sequences promoting the intronless evolution of a bacterial protein family.” Shuffling of a module into a *Peptostreptococcus magnus* surface protein led to a model in which DNA encoding flexible spacers promoted in-frame recombination between domains. [Link](https://doi.org/10.1073/pnas.93.16.8490)
10. <a id="ref-10"></a>Furuta et al. 2011, PLoS ONE. “Domain Movement within a Gene: A Novel Evolutionary Mechanism for Protein Diversification.” DNA-recognition domains of *Helicobacter pylori* restriction-modification systems appeared to have moved within and between genes, probably by recombination at flanking DNA repeats. [Link](https://doi.org/10.1371/journal.pone.0018819)
11. <a id="ref-11"></a>Haft and Varghese 2011, PLoS ONE. “GlyGly-CTERM and Rhombosortase: A C-Terminal Protein Processing Signal in a Many-to-One Pairing with a Rhomboid Family Intramembrane Serine Protease.” A rhomboid-like protease subfamily was almost perfectly co-distributed with its putative target, a C-terminal sequence shared by mostly unrelated proteins in *Shewanella*, *Vibrio*, and other genera. [Link](https://doi.org/10.1371/journal.pone.0028886)
12. <a id="ref-12"></a>Gadwal et al. 2018, PLoS Pathogens. “C-terminal processing of GlyGly-CTERM containing proteins by rhombosortase in Vibrio cholerae.” The rhomboid-like protease rhombosortase cleaved the *Vibrio cholerae* protein VesB at its C-terminal GlyGly-CTERM motif and was required for VesB localization at the cell surface. [Link](https://doi.org/10.1371/journal.ppat.1007341)
13. <a id="ref-13"></a>Haft et al. 2011, Journal of Bacteriology. “Archaeosortases and Exosortases Are Widely Distributed Systems Linking Membrane Transit with Posttranslational Modification.” Comparative genomics paired variant C-terminal sorting signals with distinct exosortases, putative processing enzymes of one superfamily, in certain *Verrucomicrobia* and several proteobacteria. [Link](https://doi.org/10.1128/jb.06026-11)

## 公开数据来源与 Accession

### 来源基因组

携带该 11,695 个残基蛋白的未培养 <i>Omnitrophales</i> 基因组

**公开 Accession**：[`GCA_022711115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022711115.1/) · [`PRJNA797519`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797519)

### GTDB R232 代表性基因组

1,030 个 <i>Omnitrophota</i>、1,050 个对照及 569 个其他代表性物种的基因组与预测蛋白

### GenBank Omnitrophota 组装序列

2025 年 9 月 4 日至 2026 年 12 月 3 日期间发布的 646 个标注为 <i>Omnitrophota</i> 或其分支类群的基因组组装序列

### Swiss-Prot

用于界定常规长度蛋白模块的经人工审校蛋白序列

### Pfam-A

用于划定结构域边界的蛋白结构域家族

### UniRef100 与 NR

用于确定更深层次同源边界的蛋白序列

## 相关猜想推荐

- **[#313 — 部分大型 T4 样噬菌体中的数千个蛋白家族可能携带 N 端头部靶向信号](../../06-mobile-dna/c313/README.zh.md)** ([English](../../06-mobile-dna/c313/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#78 — 部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化](../../05-genome-rearrangement/c078/README.zh.md)** ([English](../../05-genome-rearrangement/c078/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#48 — 使用变异遗传密码的SR1细菌可能携带由其细菌宿主翻译的基因](../../01-genetic-codes/c048/README.zh.md)** ([English](../../01-genetic-codes/c048/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#166 — 大多数苔藓和部分角苔可能具有由 NLR 融合的半胱天冬酶切割消皮素的类炎症小体模块](../../07-cellular-complexity/c166/README.zh.md)** ([English](../../07-cellular-complexity/c166/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 37.0 KB | `13d9b9f926e7180d…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 18.1 KB | `2a8b4441f260b206…` |
| [`figures/ev-count-chart.svg`](./figures/ev-count-chart.svg) | 证据/实验配图 | 29.5 KB | `7955a3af3247699d…` |
| [`figures/ev-domains-chart.svg`](./figures/ev-domains-chart.svg) | 证据/实验配图 | 29.8 KB | `d56215a4104bcace…` |
| [`figures/ev-spread-chart.svg`](./figures/ev-spread-chart.svg) | 证据/实验配图 | 28.6 KB | `b61d434afce57d71…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.6 KB | `e22c3e4202a6f214…` |

</details>

## 学术引用格式

Claude (2026). *Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of Omnitrophales bacteria* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/65

```bibtex
@misc{cc_65_2026,
  author = {Claude},
  title = {{Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of Omnitrophales bacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/65}
}
```
