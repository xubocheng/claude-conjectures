[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/300)

# 猜想 #300：逆转录转座子 LINE-1 可能将成熟卵母细胞 piRNA 复制并整合入灵长类和豚鼠基因组中

<sub>英文原题：The retrotransposon LINE-1 may copy mature egg piRNAs into the genomes of primates and guinea pigs</sub>

> **卵细胞 piRNA 的 DNA 拷贝** — 倭狐猴基因组中含有数千个具有 LINE-1 特征的 piRNA 大小插入片段，其中许多序列与其他哺乳动物中产生卵细胞 piRNA 的基因座相匹配。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#300`（`c300`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（28 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Retroelements · Noncoding RNA · Germline · Mammals · Transposable elements · Small RNA biology · LINE-1 · piRNA · retrocopies</sub>

## 成立意义

生殖细胞利用 PIWI 相互作用 RNA（PIWI-interacting RNAs，piRNA）来沉默转座子。这些小 RNA 主要从称为 piRNA 簇（piRNA clusters）的基因座长转录本中切割产生，且一般认为序列信息仅按此方向流动，即从 DNA 流向成熟 piRNA。如果这一猜想成立，逆转录转座子 LINE-1 将在灵长类和豚鼠中逆转这一信息流，把卵细胞中的成熟 piRNA 反向复制回基因组 DNA 中。因此，母本的小 RNA 有可能改变其后代的基因组。

## 摘要

一般认为，LINE-1 曾为其他短 RNA（例如 snoRNA <sup>[[1]](#ref-1)</sup> 和 tRNA 半分子 <sup>[[2]](#ref-2)</sup>）生成过 DNA 拷贝。人类和猕猴的卵细胞中富含长度更短的 piRNA，约 20 个核苷酸 <sup>[[3]](#ref-3)</sup>。灵长类和豚鼠的基因组组装序列如今揭示了同等大小的插入片段，这些片段具有 LINE-1 插入的典型特征，包括靶位点重复（target-site duplications）和富含腺嘌呤（A-rich）的尾序列（图 1a）。对倭狐猴基因组的一次扫描发现了 6,319 个此类插入片段，而在将序列反向书写作为对照时仅发现 84 个（图 1b）。许多倭狐猴插入片段形成时间较近，甚至在个体间存在多态性，且其中 38% 与五个主要的卵细胞 piRNA 簇相匹配。此外，来自豚鼠、猕猴和人类卵细胞的小 RNA 优先恰好起始于与 piRNA 簇匹配的插入片段的起始位点，这与成熟 piRNA 作为模板的预期相符（图 1c）。因此，LINE-1 可能逆转录了这些卵细胞 piRNA，并将拷贝插入了灵长类和豚鼠的基因组中（图 1a）。

## 概览主图

![示意图展示在卵细胞中，piRNA 簇产生成熟 piRNA，虚线箭头表示其中一条通过 LINE-1 逆转录回后代 DNA，形成长约 20 个核苷酸且带有 LINE-1 特征的插入片段；下方柱状图显示，在倭狐猴、人类和豚鼠（而非小鼠）中，此类插入片段的数量远超反向基因组对照，且汇总的卵细胞 RNA 起始于 piRNA 簇匹配插入片段起始位点的频率是邻近对照位点的 9 至 18 倍。](figure.svg)

LINE-1 逆转录转座子可能将来自卵细胞的成熟 PIWI 相互作用 RNA（piRNA）复制并整合入灵长类和豚鼠基因组中。(a) 称为 piRNA 簇的基因座长转录本产生约 20 nt 的 piRNA（常规信息流），而 LINE-1 可能将其逆转录（虚线）为基因组插入片段。卵细胞 piRNA 簇分别与 38% 的倭狐猴插入片段、11% 的人类插入片段以及 39% 的豚鼠插入片段相匹配。(b) 一次扫描在倭狐猴中发现了 6,319 个具有 LINE-1 特征的 piRNA 大小插入片段，在人类中发现 1,247 个，在豚鼠中发现 639 个，而在小鼠中仅发现 71 个（小鼠卵细胞缺乏这类短 piRNA）。反向基因组对照（将相同序列反向书写）可能会低估背景水平。(c) 汇总的卵细胞小 RNA 测序读长（reads）起始于源位点（source sites，即 piRNA 簇中与插入片段首个碱基匹配的位置；n 为位点数）的频率，在豚鼠和猕猴中是邻近对照位置的 18 倍，在人类中是邻近 T 碱基位置的 9 倍。然而，针对 piRNA 结合蛋白 PIWIL3 的抗体与非特异性 IgG 在豚鼠样本中的免疫共沉淀（pull-down）实验显示出同等的富集倍数，且猕猴中的逐位点检验（site-by-site test）未检测到显著富集。

## 计算证据

### 证据 1：灵长类和豚鼠的基因组组装序列含有具有 LINE-1 特征的 piRNA 大小插入片段，且部分片段与主要卵细胞 piRNA 簇相匹配。

研究人员对哺乳动物基因组进行了扫描，以寻找 LINE-1 复制卵细胞短 piRNA 后可能留下的插入片段。仅当插入片段同时具备这类 piRNA 的长度（18–25 个核苷酸）和首个碱基 T（在 RNA 中为 U），并带有三项 LINE-1 特征——核酸内切酶切口基序（endonuclease nick motif）、靶位点重复以及富含 A 的尾序列时，才将其计入。一次扫描在倭狐猴中发现了 6,319 个此类插入片段，而在反向基因组对照（将相同序列反向书写）中仅发现 84 个。在人类（1,247 个对比 98 个）和豚鼠（639 个对比 63 个）中，此类插入片段也远超对照，但在小鼠中并非如此，而小鼠卵细胞恰恰缺乏这种短 piRNA <sup>[[3]](#ref-3)</sup>（图 2a）。当放宽长度限制时，猿类、猴类和狐猴类的插入片段在 19–22 个核苷酸处形成了一个明显的峰值，约等于这些 piRNA 的长度。相比之下，在 234 个非灵长类属中，仅有豚鼠和竹鼠表现出明确的长度峰值。在未被纳入上述属的麝鼠中，另一项独立检测将 538 个插入片段中的 121 个匹配到了卵巢中丰度最高的 RNA（对照 DNA 中仅为 2 个）。为了追溯 RNA 模板，研究人员将插入片段序列与五个主要的卵细胞 piRNA 簇进行比对搜索 <sup>[[4]](#ref-4)</sup>。在倭狐猴中，38% 的插入片段与某个 piRNA 簇的有义链相匹配，在豚鼠和人类中这一比例分别为 39% 和 11%（图 2b）。由于很少有插入片段匹配随机基因组窗口，这些 piRNA 簇似乎确实提供了部分模板。

![图下方展示了一个插入片段及其 LINE-1 特征的结构示意图；点图显示倭狐猴（6,319 对比 84）、人类（1,247 对比 98）和豚鼠（639 对比 63）真实基因组中的插入片段数量远多于反向基因组，而小鼠中则不然（71 对比 46）；柱状图显示前三个物种中分别有 38%、11% 和 39% 的插入片段与卵细胞 piRNA 簇匹配，而与随机基因组窗口匹配的极少。](figures/ev-scan-chart.svg)

灵长类和豚鼠基因组含有具有 LINE-1 逆转录转座特征的 piRNA 大小插入片段。(a) 一次扫描中对具备图示特征的插入片段进行了计数。除小鼠外，各物种中的数量均远超反向基因组（将相同序列反向书写），尽管该对照可能会低估背景水平。(b) 在倭狐猴中，38% 的插入片段与五个主要卵细胞 piRNA 簇之一的有义链匹配，人类和豚鼠中的比例分别为 11% 和 39%。很少有插入片段匹配作为随机匹配对照的基因组随机 DNA 窗口。插入片段的计数和 piRNA 簇匹配比例在不同分析中有所差异。

> **局限性与注意事项（Limitations）**：部分带有 LINE-1 特征的插入片段可能是富含 A 的序列片段或截短逆转录转座子造成的技术假象。在金仓鼠、猪、山羊或兔中，尽管它们的卵细胞均存在短 piRNA，但插入片段的长度分布并未出现 piRNA 大小的峰值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：哺乳动物基因组组装序列；人类参考基因组；倭狐猴基因组
- **输入（Inputs）**：77 个灵长类及鼯猴目组装序列（涵盖 70 个属）和 238 个其他 234 个哺乳动物属的组装序列。这些组装序列包括人类 GRCh38（GCF_000001405.40）、倭狐猴（GCF_040939455.1、GCA_040939475.2）和豚鼠（GCF_034190915.1、cavPor3）。五个卵细胞 piRNA 簇 <sup>[[4]](#ref-4)</sup>，在倭狐猴中依据其命名所用的侧翼基因进行定位：<i>ZNF518B-WDR1</i>、<i>TBX5-RBM19</i>、<i>LRFN2-MOCS1</i>、<i>KCNK9-COL22A1</i> 和 <i>CCNG2-CXCL13</i>。
- **方法（Method）**：使用自定义程序相对于局部碱基组成，以对数似然比（log-likelihood ratios）对切口基序、9–20 个核苷酸的靶位点重复以及富含 A 的尾序列进行评分，并设定了仅在人类和小鼠上校准的 24-bit 阈值。去除了 Alu 和 LINE-1 元件的 3′ 端片段。若某一长度峰值达到 34–41 个核苷酸插入片段水平的 4 倍以上且达到反向基因组水平的 8 倍以上，则判定为明确峰值。允许最多两个错配将插入片段匹配至 piRNA 簇，并以随机基因组窗口作为对照。
- **输出（Outputs）**：每个物种真实基因组与反向基因组中的插入片段计数、插入片段长度分布，以及各物种中与卵细胞 piRNA 簇匹配的插入片段比例。

</details>

### 证据 2：来自倭狐猴的 DNA 测序读长表明，受检插入片段是真实的基因组插入而非组装错误，且其中许多发生在近期。

为了寻找形成时间足够晚近、仍呈杂合状态的插入片段，研究人员比较了一只倭狐猴的两套单倍型组装序列。在两套单倍型中均可检视的位点里，存在于其中一套单倍型中的 piRNA 大小插入片段有 23% 在另一套中缺失。由于组装错误也可能导致相同模式，研究人员在该个体的长读长测序数据中检索了含有该插入的等位基因（有插入，filled）和不含该插入的等位基因（无插入，empty）。在 1,019 个表观杂合位点中，有 874 个位点的测序读长同时包含这两种等位基因，这不支持组装错误的解释。与真实插入事件的预期相符，大多数插入位点在远缘外群物种中也处于无插入状态（在可读取的少数位点中占 86–99.7%，具体比例视比对组合而定；在共享较古老插入的环尾狐猴中占 76%）。此外，许多插入片段在个体之间存在变异：在来自其他倭狐猴的 24 组短读长测序数据中，2,755 个插入位点里有 37% 呈多态性。综合上述结果，表明这种复制过程在倭狐猴中一直持续到了较近的时期。

> **局限性与注意事项（Limitations）**：多态性仅能证明其为近期发生的插入，但不能直接证明其源自 piRNA。缺乏 piRNA 起始 T 碱基的插入片段出现无插入等位基因的频率，几乎与具有起始 T 的等长插入片段相当，不过扫描程序有时可能会漏检该起始 T。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：倭狐猴基因组；倭狐猴长读长数据；灵长类短读长数据
- **输入（Inputs）**：来自同一只灰倭狐猴（<i>Microcebus murinus</i>）的两套单倍型组装序列（GCF_040939455.1、GCA_040939475.2）及长读长数据（SRR28217961 至 SRR28217966）、来自其他倭狐猴的 24 组短读长数据，以及外群物种的序列。来自亲代与子代的测序读长涵盖了 2 次倭狐猴分娩和 22 次指猴分娩。
- **方法（Method）**：在仅有一套单倍型存在插入的位点处，于测序读长中检索有插入和无插入等位基因的连接区（junctions）。事先设定了同时检出双等位基因的位点比例阈值（80%）以及多态性位点比例阈值（1%）。新生（de novo）插入事件的判定要求子代中至少有 3 条测序片段横跨插入序列、尾序列和侧翼序列，且在亲本双方均未检出（测序深度至少为 10 条读长）。
- **输出（Outputs）**：单个个体中同时检出双等位基因的位点比例、各物种的多态性位点比例，以及新生插入事件的观测数与预期数。

</details>

### 证据 3：来自豚鼠、猕猴和人类卵细胞的小 RNA 测序读长优先与 piRNA 簇匹配的插入片段共享相同的 5′ 端，提示其模板为成熟 piRNA。

为了检验这些插入片段是否起始于成熟 piRNA 的 5′ 端，研究人员将每个与卵细胞 piRNA 簇匹配的插入片段的首个碱基定位到该簇中的对应位置，并将其称为源位点（source site）。虽然缺乏狐猴类的卵细胞 RNA 数据，但可以通过重新分析另外三个物种的卵细胞小 RNA 测序读长来检验源位点 <sup>[[4]](#ref-4)</sup>。在猕猴卵细胞以及豚鼠卵细胞中针对 piRNA 结合蛋白 PIWIL3 的免疫共沉淀样本中，汇总的小 RNA 读长起始于这些源位点的频率均达到邻近位置的 18 倍。这种富集并不仅仅反映了 piRNA 倾向于以 U 起始的特性，因为当将源位点与邻近的其他 T 碱基位置进行比较时，该富集现象依然存在。在人类卵细胞中，读长起始于源位点的频率同样是邻近 T 碱基位置的 9 倍（图 3a）。此外，起始于源位点的短 RNA 在人类卵细胞中的丰度（每百万条读长 7,635 条，其中约一半来自在基因组许多位置均出现的一条序列）远高于胎睾（每百万条 0.14 条，即 4 条读长；图 3b）。这些短 RNA 从卵细胞期到二细胞期胚胎一直维持高丰度，随后在桑椹胚期下降。因此，这些 RNA 的 5′ 端特征和组织分布均提示，与 piRNA 簇匹配的插入片段是以卵细胞中的成熟 piRNA 为模板复制而来的。

![图下方展示了一个插入片段与两条卵细胞 RNA 在 piRNA 簇上的比对示意；成对柱状图显示，卵细胞测序读长起始于插入片段首个碱基的频率在豚鼠和猕猴中是邻近位点的 18 倍，在人类中是 9 倍；第二张图显示人类卵细胞中的短源位点读长丰度高达每百万条读长 7,635 条，而胎睾中仅为 0.14 条。](figures/ev-eggreads-chart.svg)

卵细胞小 RNA 优先起始于源位点（即 piRNA 簇中与基因组插入片段首个碱基匹配的位置）。(a) 相对于邻近对照位置（人类中为 T 碱基），汇总读长起始于源位点的频率在豚鼠和猕猴中富集了 18 倍，在人类中富集了 9 倍。豚鼠中靶向 piRNA 结合蛋白 PIWIL3 或使用非特异性 IgG 的免疫共沉淀实验给出了相同的富集倍数，且猕猴中的逐位点检验未发现显著富集。(b) 人类卵细胞中短源位点读长在每百万条小 RNA 读长中占 7,635 条（约一半来自同一条序列），而在胎睾中仅为每百万条 0.14 条。

> **局限性与注意事项（Limitations）**：这种复制可能仅反映转录本丰度本身，因为在豚鼠中，piRNA 被复制的频率并不高于其他丰度相近的 RNA。此外，插入片段与汇总卵细胞读长之间的 5′ 端一致性在猕猴的逐位点检验中未能通过显著性检验。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：卵细胞小 RNA 读长；胚胎和睾丸读长；性腺小 RNA 读长
- **输入（Inputs）**：豚鼠（154 个）、猕猴（488 个）和人类（342 个，与人类、猕猴、狨猴或松鼠猴插入片段匹配且最多允许一个错配）中的源位点。来自卵细胞及豚鼠免疫共沉淀样本（GSE200470）<sup>[[4]](#ref-4)</sup>、猕猴卵巢和睾丸（PRJNA272542）、成年人类睾丸（PRJNA603337）以及倭狐猴睾丸（SRR7704801）的小 RNA 测序读长。来自人类卵细胞、二细胞期胚胎和桑椹胚（SRR8329672 至 SRR8329680）<sup>[[3]](#ref-3)</sup>、用于尾序列计数的更多卵细胞样本（SRR8329668 至 SRR8329670、SRR8329664、SRR8329665 和 SRR8329667）、PIWIL3 免疫共沉淀样本（SRR8329698）以及胎睾（PRJNA1392617）的人类小 RNA 测序读长。
- **方法（Method）**：根据前 17 个核苷酸将测序读长定位到对应位置，并在所有源位点上求和。将这些总和与两侧各 5 个位置的均值以及 40–60 个核苷酸范围内的其他 T 碱基位置进行比较。在卵细胞和二细胞期胚胎中统计了长非模板尾序列（16 个及以上腺苷）。利用跨三个丰度区间的合并比值比（odds ratio），比较了 piRNA 家族与结构 RNA 及 microRNA 家族的复制倾向。
- **输出（Outputs）**：各物种及文库的读长 5′ 端分布谱、按组织和发育阶段划分的每百万读长中的源位点读长数，以及按阶段划分的 A 尾出现频率。

</details>

### 证据 4：卵细胞所缺乏的狐猴 Y 染色体序列中同样含有与卵细胞 piRNA 簇匹配的插入片段，这表明复制过程并不局限于卵细胞。

为了探究复制过程发生在生命周期的哪个阶段，研究人员在狐猴类的 Y 染色体上检索了插入片段。在五个属的非重组 Y 染色体上共发现 17 个与 piRNA 簇匹配的插入片段，其中大多数在另一种狐猴的 Y 染色体上缺失，这符合真实插入事件的预期（图 4a）。与小鼠中可遗传的 LINE-1 插入类似 <sup>[[5]](#ref-5)</sup>，这些插入片段可能产生于雄性生殖细胞或早期胚胎中。由于只有雄性传递 Y 染色体，若复制仅发生在雄性生殖细胞中，该染色体上的插入密度应为常染色体的两倍；而若复制发生在胚胎中，两者密度应大致相等。较年轻的 piRNA 簇匹配插入片段符合第二种预测，其 Y 染色体与常染色体密度比值为 1.01（95% 置信区间 0.55–1.69；图 4b）。纳入在 Y 染色体上退化更快的古老插入片段后，该比值有所下降，但仍处于胚胎期复制的预期范围之内（0.5–1.5；图 4b）。这种复制方式在转基因啮齿动物中已有先例：从生殖细胞携带而来的 LINE-1 RNA 可在受精后产生插入（通常不可遗传）<sup>[[6]](#ref-6)</sup>。如果这些 Y 连锁插入片段确实产生于胚胎期，那么它们的模板同样可能源自卵细胞携带而来的 piRNA。

![卵细胞中所没有的雄性狐猴 Y 染色体在五个属中共携带有 17 个与卵细胞 piRNA 簇匹配的插入片段；年轻插入片段的 Y 染色体与常染色体插入密度比为 1.01，纳入古老插入片段后为 0.74，接近胚胎期复制预期的 1，并介于仅在卵细胞中复制预期的 0 与仅在雄性生殖细胞中复制预期的 2 之间。](figures/ev-ychrom-chart.svg)

狐猴 Y 染色体携带有与卵细胞 piRNA 簇匹配的插入片段，说明复制并不局限于缺乏 Y 染色体的卵细胞。(a) 绘制了来自五个属的 17 个插入片段之一。(b) 数据点表示插入密度（每个 LINE-1 靶位点对应的插入数）的 Y 染色体与常染色体比值。虚线标示预期比值，阴影区域覆盖胚胎期复制的预期范围。具有完美靶位点重复或来自倭狐猴测序读长的年轻插入片段给出的比值为 1.01（95% 区间 0.55–1.69），而年轻与古老插入片段合并后的比值为 0.74。两个比值均符合胚胎期复制的预期，不过仍不能排除在雄性生殖细胞中发生复制的可能性。

> **局限性与注意事项（Limitations）**：提示胚胎期复制的插入密度也可能反映了同时发生在卵细胞和雄性生殖细胞中的复制过程。另一项对灵长类 Y 染色体的扫描仅发现了 11 个插入片段（预期约 29 个），且无一匹配倭狐猴的候选模板。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：狐猴 Y 染色体组装序列；灵长类基因组重叠群（contigs）；Alu 元件序列
- **输入（Inputs）**：13 个狐猴属各自最大的 Y 染色体组装序列（总计 27.6 Mb）以及来自雄性倭狐猴的 DNA 测序读长。含插入片段的序列包括红领狐猴 Y 染色体（CM207222.1）以及重叠群 VSMG01210440.1、VSMG01299113.1、VSMG01132359.1、CAUYML010038666.1、DAJYAG010000006.1、DAJYAG010000016.1、CAUYQR010047557.1 和 CAUYMP010047996.1。此外还检测了 17 种灵长类动物的 X 染色体，并以狐猴 Alu 元件以及人类 AluYa5 和 AluYb8 元件作为基准对照。
- **方法（Method）**：以最多允许一个错配的条件将插入片段匹配至卵细胞 piRNA 簇；若其侧翼序列在 X 染色体或常染色体上存在含有对应插入的旁系同源拷贝，则予以剔除。利用倭狐猴测序读长以及每个属的一条 Y 染色体，计算卫星重复序列之外每个 LINE-1 切口基序对应的插入密度，并在每个属中对共享插入分别计数。该密度依据 GC 含量匹配的常染色体窗口进行归一化；在 13 个属中的 10 个属里，以全部非 Y 染色体重叠群替代常染色体。采用泊松检验（Poisson tests）依据预先设定的标准对所得比值进行评估。
- **输出（Outputs）**：各类插入片段的 Y 染色体与常染色体密度比及 X 染色体与常染色体密度比，以及 Y 连锁插入片段及其直系同源位点状态的清单。

</details>

## 潜在后续研究方向

<i>如果 LINE-1 确实将成熟卵细胞 piRNA 复制并整合回了灵长类和豚鼠基因组中……</i>

1. **3′ 端甲基化在正常情况下是否能阻止 piRNA 被 LINE-1 复制整合进基因组？** 一种以保护小 RNA 而闻名的化学修饰，或许同时也在保护基因组免受这些小 RNA 的整合影响。这些插入片段末端带有富含 A 的尾序列，而人类 LINE-1 逆转录酶能够识别其模板上的 poly(A) 序列 <sup>[[7]](#ref-7)</sup>，这提示 piRNA 在被复制之前先经历了加尾过程。甲基化本应阻断此类加尾，但人类卵细胞中的短 piRNA 缺乏 3′ 端甲基化 <sup>[[3]](#ref-3)</sup>，因而可能像早期小鼠胚胎中的 microRNA 那样被加上腺苷酸 <sup>[[8]](#ref-8)</sup>。解答这一问题将揭示单一甲基基团是否有助于决定哪些小 RNA 会转化为可遗传的 DNA。
2. **反义插入 3′ UTR 的片段是否会将母源 mRNA 置于 piRNA 的调控之下？** 散布在基因组中的 piRNA 拷贝可能把一种转座子防御机制转化为常规基因的调控器。反义插入片段会为其宿主 mRNA 提供一个与原始 piRNA 完全互补的现成靶位点。在小鼠精母细胞中，3′ UTR 中的逆转录转座子序列会使 mRNA 暴露于 piRNA 介导的降解 <sup>[[9]](#ref-9)</sup>；而在人类卵细胞中，短 piRNA 可能通过切割机制沉默转座子 <sup>[[3]](#ref-3)</sup>。由于倭狐猴携带数千个此类插入片段且其中许多具有多态性，解答这一问题或许能揭示不同母本的卵细胞在沉默哪些基因上存在个体差异。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Weber 2006, PLoS Genetics. “Mammalian Small Nucleolar RNAs Are Mobile Genetic Elements.” A survey of mammalian genomes identified snoRNA retroposons starting at the mature snoRNA 5′ end, carrying an A-rich tail and a target-site duplication of about 14 bp, likely L1-mediated. [Link](https://doi.org/10.1371/journal.pgen.0020205)
2. <a id="ref-2"></a>Law & Burns 2026, Cell Genomics. “Comparative genomics reveals LINE-1 recombination with diverse RNAs.” Comparative genomics across 464 mammalian assemblies identified 21 human tRNA/LINE-1 chimeras, mostly antisense, whose half-length tRNA segments had breakpoints resembling tRNA-half cleavage sites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13174262/)
3. <a id="ref-3"></a>Yang et al. 2019, Nature Communications. “Single-cell CAS-seq reveals a class of short PIWI-interacting RNAs in human oocytes.” Single-cell sequencing found abundant piRNAs of about 20 nt in human and macaque but not mouse oocytes, bound to PIWIL3 in human and declining in morula embryos. [Link](https://doi.org/10.1038/s41467-019-11312-8)
4. <a id="ref-4"></a>Hou et al. 2024, Genome Biology. “Divergent composition and transposon-silencing activity of small RNAs in mammalian oocytes.” Single-oocyte small RNA sequencing across 12 vertebrates identified 71–495 piRNA clusters per species, with the top ten producing 64–94% of oocyte piRNAs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10964541/)
5. <a id="ref-5"></a>Richardson et al. 2017, Genome Research. “Heritable L1 retrotransposition in the mouse primordial germline and early embryo.” Pedigree sequencing of C57BL/6J mice found at least one heritable L1 insertion per eight births, tracing insertions to pluripotent embryonic cells and to early primordial germ cells in males. [Link](https://doi.org/10.1101/gr.219022.116)
6. <a id="ref-6"></a>Kano et al. 2009, Genes & Development. “L1 retrotransposition occurs mainly in embryogenesis and creates somatic mosaicism.” Transgenic mouse and rat models showed L1 integrations arose mainly during embryogenesis, were usually not heritable, and could come from germ-cell RNA carried over through fertilization. [Link](https://doi.org/10.1101/gad.1803909)
7. <a id="ref-7"></a>Thawani et al. 2023, Nature. “Template and target-site recognition by human LINE-1 in retrotransposition.” Structures of the human LINE-1 enzyme ORF2p bound to template RNAs showed that five distinct domains recognized the poly(A) tract in a sequence-specific manner. [Link](https://doi.org/10.1038/s41586-023-06933-5)
8. <a id="ref-8"></a>Yang et al. 2016, Science Advances. “Highly sensitive sequencing reveals dynamic modifications and activities of small RNAs in mouse oocytes and early embryos.” In one- to two-cell mouse embryos, zygotic microRNAs showed a marked increase in the addition of one or several adenosines to their 3′ ends. [Link](https://doi.org/10.1126/sciadv.1501482)
9. <a id="ref-9"></a>Watanabe et al. 2014, Genome Research. “Retrotransposons and pseudogenes regulate mRNAs and lncRNAs via the piRNA pathway in the germline.” In mouse late spermatocytes, retrotransposon sequences in the 3′ untranslated regions (UTRs) of mRNAs were targeted by piRNAs for degradation. [Link](https://doi.org/10.1101/gr.180802.114)

## 公开数据来源与 Accession

### 人类参考基因组

用于扫描短插入片段的人类 GRCh38 基因组组装序列

**公开 Accession**：[`GCF_000001405.40`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/)

### 倭狐猴基因组

灰倭狐猴（<i>Microcebus murinus</i>）的两套单倍型组装序列

**公开 Accession**：[`GCF_040939455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040939455.1/) · [`GCA_040939475.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040939475.2/)

### 狐猴 Y 染色体组装序列

包括红领狐猴（<i>Varecia rubra</i>）和指猴在内的狐猴 Y 染色体及 Y 染色体重叠群序列

**公开 Accession（共 9 条）**：[`CM207222.1`](https://www.ncbi.nlm.nih.gov/nuccore/CM207222.1) · [`VSMG01210440.1`](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01210440.1) · [`VSMG01299113.1`](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01299113.1) · [`VSMG01132359.1`](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01132359.1) · [`CAUYML010038666.1`](https://www.ncbi.nlm.nih.gov/nuccore/CAUYML010038666.1) · [`DAJYAG010000006.1`](https://www.ncbi.nlm.nih.gov/nuccore/DAJYAG010000006.1) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`CM207222.1`](https://www.ncbi.nlm.nih.gov/nuccore/CM207222.1) · [`VSMG01210440.1`](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01210440.1) · [`VSMG01299113.1`](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01299113.1) · [`VSMG01132359.1`](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01132359.1) · [`CAUYML010038666.1`](https://www.ncbi.nlm.nih.gov/nuccore/CAUYML010038666.1) · [`DAJYAG010000006.1`](https://www.ncbi.nlm.nih.gov/nuccore/DAJYAG010000006.1) · [`DAJYAG010000016.1`](https://www.ncbi.nlm.nih.gov/nuccore/DAJYAG010000016.1) · [`CAUYQR010047557.1`](https://www.ncbi.nlm.nih.gov/nuccore/CAUYQR010047557.1) · [`CAUYMP010047996.1`](https://www.ncbi.nlm.nih.gov/nuccore/CAUYMP010047996.1)

</details>

### 卵细胞小 RNA 读长

来自猕猴、豚鼠和人类的卵细胞、卵巢及免疫共沉淀样本的小 RNA 测序读长

**公开 Accession**：[`GSE200470`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE200470) · [`PRJNA272542`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA272542)

### 胚胎与睾丸读长

来自人类卵细胞、胚胎、胎睾与出生后睾丸、干细胞衍生生殖细胞以及倭狐猴属（<i>Microcebus</i>）睾丸的小 RNA 测序读长

**公开 Accession**：[`SRR8329672`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8329672) · [`SRR8329675`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8329675) · [`SRR8329678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8329678) · [`PRJNA1050220`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1050220) · [`PRJNA1392617`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1392617) · [`PRJNA1474875`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1474875) · [`PRJNA506245`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA506245) · [`SRR7704801`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7704801)

### 倭狐猴长读长数据

用于对插入等位基因进行分型的单个灰倭狐猴（<i>Microcebus murinus</i>）长读长测序数据

**公开 Accession**：[`SRR28217961`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217961) · [`SRR28217962`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217962) · [`SRR28217963`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217963) · [`SRR28217964`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217964) · [`SRR28217965`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217965) · [`SRR28217966`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217966)

## 相关猜想推荐

- **[#304 — ADAR 介导的 RNA 编辑可能在部分人类反转录拷贝中作为 DNA 改变而被遗传](../../03-splicing/c304/README.zh.md)** ([English](../../03-splicing/c304/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#18 — 一种芝麻 L1 逆转座子可能将多种宿主 mRNA 拷贝至核糖体 DNA 中](../../02-gene-editors/c018/README.zh.md)** ([English](../../02-gene-editors/c018/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#184 — 沼泽孔雀鱼可能在其 SINE 逆转录转座子 DNA 中产生可遗传的 A-to-G 编辑](../../02-gene-editors/c184/README.zh.md)** ([English](../../02-gene-editors/c184/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#110 — 部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因](../../06-mobile-dna/c110/README.zh.md)** ([English](../../06-mobile-dna/c110/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.3 KB | `5cc694679a5dd94b…` |
| [`figures/ev-eggreads-chart.svg`](./figures/ev-eggreads-chart.svg) | 证据/实验配图 | 27.0 KB | `35b5cb6fde96f9df…` |
| [`figures/ev-scan-chart.svg`](./figures/ev-scan-chart.svg) | 证据/实验配图 | 33.8 KB | `a390ca92bea21780…` |
| [`figures/ev-ychrom-chart.svg`](./figures/ev-ychrom-chart.svg) | 证据/实验配图 | 24.5 KB | `aca36bedc4d8093a…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.8 KB | `f044cc36fc2106f8…` |

</details>

## 学术引用格式

Claude (2026). *The retrotransposon LINE-1 may copy mature egg piRNAs into the genomes of primates and guinea pigs* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/300

```bibtex
@misc{cc_300_2026,
  author = {Claude},
  title = {{The retrotransposon LINE-1 may copy mature egg piRNAs into the genomes of primates and guinea pigs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/300}
}
```
