[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/10)

# 猜想 #10：某些土壤原生生物可能在其线粒体 RNA 的数百个位点上将 U 重编码为 G

<sub>英文原题：Some soil protists may recode their mitochondrial RNA from U to G at hundreds of sites</sub>

> **原生生物线粒体中的 U-to-G 重编码** — 细胞或拥有一种此前未知的机制，用以改变基因所编码的蛋白质。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#10`（`c010`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, DNA 修饰, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（19 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · RNA editing and modification · Mitochondria · Modified bases · Protists · Mitochondrial genomes · U-to-G differences · Template strand · Cercozoa · Uncultured soil and peat-bog protists; cercozoan amoeba Kraken</sub>

## 成立意义

RNA 编辑能够通过将一种碱基转换为另一种碱基来对 mRNA 进行重编码。大多数已知的碱基转换通过添加或去除氨基实现，而这类反应无法将 U 转变为 G。如果这一猜想成立，U-to-G 替换将在某些土壤和泥炭沼泽原生生物的线粒体中占据主导地位，其中的 G 可能由一种新型编辑酶生成，或由一种非标准 DNA 碱基所指定。无论属于哪种情况，细胞都将拥有一种此前未知的手段来改变基因所编码的产物。

## 摘要

部分原生生物会通过将 A 转换为肌苷（inosine）以及将 C 转换为 U 的方式，对其线粒体 RNA 进行高强度的编辑 <sup>[[1]](#ref-1)</sup>。U-to-G 转换则罕见得多，仅见于棘阿米巴属（<i>Acanthamoeba</i>）线粒体 tRNA 的 5′ 端 <sup>[[2]](#ref-2)</sup>、绒泡菌属（<i>Physarum</i>）的一个位点 <sup>[[3]](#ref-3)</sup>，以及甲藻中偶发的位点 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。然而，对公共土壤和泥炭测序数据的一项新分析揭示了若干未培养原生生物：在其线粒体 DNA 为 T 的数百个位点上，对应的线粒体 RNA 显示为 G 而非 U（图 1a）。在一个土壤样本中，387 处 RNA–DNA 差异中有 386 处属于此类。在对非标准碱基敏感的纳米孔测序（nanopore sequencing）中，这些位点中有许多在 DNA 层面同样表现出异常。在丹麦土壤 DNA 的一次测序运行（run）中，与 T 相对的模板链碱基在 170 次读数中有 73 次被错判（miscalled），而 T 本身却极少被错判（图 1c）。因此，这些原生生物可能通过某种尚未鉴定的编辑酶，或在许多位点上采用非标准模板碱基，从而将其 RNA 从 U 重编码为 G。

## 概览主图

![线粒体 DNA 中的 T 在典型细胞的 RNA 中转录为 U，但在某些土壤和泥炭原生生物中通过假设的编辑酶或非标准模板碱基产生 G；下方柱状图显示在一个土壤样本中 T-to-G 远多于其他 RNA-DNA 差异，且纳米孔测序读段经常错判模板链碱基。](figure.svg)

某些土壤和泥炭沼泽原生生物可能将线粒体 RNA 从 U 重编码为 G。（a）在 DNA 编码链为 T 的位置，转录通常产生 U，但这些原生生物的 RNA 在数百个此类位置（T-to-G 位点）显示为 G，这将改变蛋白质序列。这可能由一种尚未鉴定的编辑酶或非标准模板碱基（A*）所致。实线表示直接观测结果，虚线表示推测机制，包括未经确认的模板碱基 A（A?）。（b）在一个森林土壤样本中，387 处 RNA–DNA 差异中有 386 处为 T-to-G。（c）纳米孔测序会错判非标准碱基。在丹麦土壤 DNA 的一次测序运行中，T-to-G 位点在模板链的 170 次读数中有 73 次被错判（43%，共 10 个分子），而在编码链的 436 次读数中仅有 2 次被错判（0.5%），其中每次读数代表一个位点上的一次碱基判读（base call）。来自近缘原生生物且仅含标准碱基的对照 PCR 拷贝在相应位置的 76 次读数中仅有 2 次被错判（2.6%）。

## 计算证据

### 证据 1：来自土壤和泥炭沼泽原生生物的公共序列揭示了数百个线粒体 T-to-G 位点，这些位点在 DNA 中为 T，而在 RNA 中显示为 G。

将泥炭样本中的 RNA 重叠群（contigs）比对到某未培养原生生物谱系的线粒体 DNA 上时，在序列一致性（identity）至少为 95% 的重叠群中，449 处错配里有 432 处为 T-to-G。由于不同样本可能含有不同株系，随后研究人员在来自哈佛森林（Harvard Forest）的同一个土壤样本内部比较了原始 RNA 与 DNA 测序读段（reads），结果再次显示几乎所有差异（387 处中的 386 处）均为 T-to-G（图 1b）。在这些位点上，正向和反向 RNA 读段中 G 的出现比例均至少达到 98%，而在 DNA 读段中仅为 0.9%。在一个泥炭样本中，来自近缘原生生物的 RNA 同样在其自身的 T-to-G 位点处显示为 G，而在作为对照的其他 T 位点处则不然，这排除了测序假象的可能。稀疏的 RNA 数据将该模式进一步拓展至丝足虫阿米巴 <i>Kraken</i>，其 RNA 与 DNA 组装结果之间的 21 处差异中有 18 处为 T-to-G。此类位点分布于 rRNA、tRNA 和 mRNA 中，且开放阅读框（open reading frames）中的几乎所有替换均为非同义替换（泥炭数据中 174 处占 172 处）。在另一项单独统计中，被 RNA 覆盖的全部 64 个内部终止密码子均读作谷氨酸密码子。因此，这些替换会改变蛋白质序列，并且与变异遗传密码（variant genetic code）<sup>[[6]](#ref-6)</sup> 不同，它们是通过改变 RNA 序列本身实现的。

> **局限性与注意事项（Limitations）**：由于土壤 RNA 和 DNA 是分别提取的，不排除由姊妹株系或未采样到的基因拷贝编码 G 的可能。当将近缘株系纳入统计时，瑞典泥炭数据中 T-to-G 在 RNA–DNA 差异中所占比例降至 43–49%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：瑞典泥炭组装序列；哈佛森林（Harvard Forest）土壤测序读段；藻类培养物测序读段
- **输入（Inputs）**：177 个泥炭 RNA 文库和某单一谱系 25 kb 的线粒体 DNA。在第二次泥炭比较中使用了 372 个瑞典泥炭组装序列中的 342 个。来自同一哈佛森林土壤培养物的原始 DNA（SRR7093796）和 RNA（SRR7540366）读段，按样本名称配对。来自斯托达伦沼泽（Stordalen Mire）泥炭的 DNA（SRR23247664）和 RNA（SRR30280426）读段。在藻类培养物 RCC7137（PRJEB72149）中检测到的 <i>Kraken</i> 读段，其 RNA 来自第二个样本。
- **方法（Method）**：使用自定义程序将 RNA 重叠群比对至线粒体 DNA，每处错配均会降低序列一致性百分比，并采用独立程序统计原始读段中的差异。第二次泥炭比较采用了预先设定的 95% 序列一致性阈值。开放阅读框内的位点统计来自一项不对 T-to-G 错配进行罚分的平行计数分析。另一项分析采用了 93% 的读段一致性阈值，从而允许纳入近缘株系。在 18 个公共样本的每一个中，均在携带该样本 DNA 株系等位基因的 RNA 和 DNA 片段上统计了这些位点的碱基。此外，利用 k-mer 在 DNA 文库中检索可能编码 G 的序列。
- **输出（Outputs）**：按替换类型和序列一致性阈值分类的 RNA-DNA 差异数。按测序方向划分的 RNA 和 DNA 读段在这些位点上出现 G 的比例。开放阅读框中每个位点的密码子变化。

</details>

### 证据 2：来自两个实验室的纳米孔测序读段在 T-to-G 位点上经常错判模板链，这指向提取的 DNA 本身存在异常。

在现有的天然 DNA 纳米孔测序读段中，研究人员比较了两条链在 T-to-G 位点上的碱基判读结果，因为非标准碱基会导致携带该碱基的那条链出现判读错误。在丹麦土壤 DNA 的一次测序运行中，模板链上的 170 次碱基判读（来自 10 个分子）中有 73 次与预期的 A 不符。而在编码链上，436 次判读中仅有 2 次与预期的 T 不符（图 2）。这种不对称性在其他丹麦土壤样本以及第二个实验室使用不同纳米孔型号测序的矿山酸性排水（mine-drainage）DNA 中反复出现。在矿山排水 DNA 中（其 T-to-G 位点由近缘物种推断），195 次模板链判读中有 138 次出错，远高于基于序列上下文预期出现的 7.4 次错误（图 2）。相比之下，来自近缘原生生物、仅含标准碱基的对照 PCR 拷贝在相应位置极少出现错判（约 8 个分子的 76 次判读中仅 2 次出错）。尽管这些结果尚未直接鉴定出该模板碱基的化学结构，但它们提示在提取出的 DNA 中，许多位点上的该碱基并非标准的 A。

![五根柱状图显示纳米孔错判率：丹麦土壤中模板链判读错判率为 43%，编码链为 0.5%；第二个实验室的矿山排水 DNA 中为 71%，而基于序列上下文的预期错判率为 3.8%；对照 PCR 拷贝中为 2.6%。](figures/ev-nanopore-chart.svg)

天然原生生物 DNA 的纳米孔测序读段在 T-to-G 位点（DNA 中为 T，RNA 中为 G）处经常错判模板链。假设存在的非标准模板碱基可能引发此类错判。在丹麦土壤的一次测序运行中，170 次模板链判读（10 个分子）中有 73 次出错，而 436 次编码链判读中仅有 2 次出错。在矿山排水 DNA（其位点由近缘物种推断）中，195 次模板链判读中有 138 次出错，而根据序列上下文预期的错误数为 7.4 次。在来自近缘原生生物、仅含标准碱基的对照 PCR 拷贝中，相应位置的 76 次判读中仅有 2 次出错。

> **局限性与注意事项（Limitations）**：这些错判可能反映的是提取过程中或提取后发生的 DNA 损伤。此外，在一次丹麦测序运行中（尽管在其他土壤样本中未见此现象），20 个模板分子中有 5 个在其他样本几乎总是发生重编码的位点上表现得近乎正常。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：丹麦土壤纳米孔读段；第二个实验室的纳米孔测序运行数据；PCR 扩增的原生生物 DNA
- **输入（Inputs）**：第一次丹麦土壤测序运行（ERR11630394）、第二次丹麦测序运行（ERR11523675）以及由首次运行所属实验室测序的另外八个丹麦土壤和高位沼泽（raised-bog）样本（包括 ERR17627314）的纳米孔读段。来自第二个实验室的矿山排水测序运行（SRR33906692，R9.4.1 纳米孔）。近缘原生生物的 PCR 扩增 DNA。作为核糖核苷酸错判的参照，还使用了含单个核糖核苷酸的 M13 DNA 数据（PRJNA928310；运行编号 SRR23241242、SRR23241243、SRR27195610 和 SRR27195614；对照为 SRR23241244 和 SRR27195613）。
- **方法（Method）**：跨越某一位点的每条读段提供一次碱基判读，并将错判结果与序列上下文错误模型进行比较。与第二次丹麦测序运行不同，第一次丹麦测序运行的主分析是预先设定的。该主分析采用了与参考序列一致性至少达 93% 的分子，以及 259 个指定位点中的 233 个，并在多数编码链读段为 T 的位置进行评分。对该次运行的更广泛分析则使用了另一份位点清单以及具有 8 次或更多判读的模板分子。对于矿山排水测序运行，采用了 85% 的序列一致性阈值，所展示的计数来源于读段堆积（read pileups）。PCR 拷贝则在编码义链（coding-sense）读段为 T 的位置进行评分。
- **输出（Outputs）**：每条链及每次测序运行的错判数与总碱基判读数。基于序列上下文预期的错判数。

</details>

### 证据 3：短读长 DNA 数据同样凸显了模板链的特殊性：部分文库在 T-to-G 位点处出现模板链丢失或偶发错抄。

研究人员按来源链对短读段进行了分选，因为文库制备过程中使用的聚合酶在遇到非标准碱基时可能发生停滞或出错。在一个文库中，T-to-G 位点密集区域的模板链严重丢失，在该区域仅贡献了 2% 的读段，而在远离这些位点的区域则贡献了 47%（图 3a）。在哈佛森林土壤的一个文库中，模板链则表现为被错误复制（miscopied）：在 T-to-G 位点处，2,187 次碱基判读中有 59 次出错，而编码链在 2,461 次判读中仅有 5 次出错（图 3b）。与 RNA 中的碱基改变不同，这些复制错误将 T 替换为 A 的频率至少与替换为 G 的频率相当。模板链的丢失和错抄均符合这样一种发生修饰的模板 A——它通常仍能与 T 配对。尽管如此，这种碱基仍可能通过两种途径导致 RNA 中出现 G：第一，它可以引导某种编辑酶，这与在绒泡菌属（<i>Physarum</i>）中所提出的 DNA 标记机制十分相似 <sup>[[7]](#ref-7)</sup>，后者的插入式编辑（insertional editing）需要天然模板及其相关因子 <sup>[[8]](#ref-8)</sup>；第二，线粒体 RNA 聚合酶可能将该碱基识别为 C 并直接掺入 G，这可类比人类 DNA 聚合酶在面对氧化态 A（8-氧代腺嘌呤，8-oxoadenine）时能够相对其掺入 G 或 C 的现象 <sup>[[9]](#ref-9)</sup>。

![两条 DNA 链示意图上方的柱状图显示：在一个文库中，模板链在远离 T-to-G 位点的区域贡献了 47% 的读段，但在位点密集区仅贡献 2%；在哈佛森林土壤文库中，模板链的 2,187 次碱基判读中有 59 次出错，而编码链的 2,461 次判读中仅有 5 次出错。](figures/ev-copies-chart.svg)

在原生生物线粒体 DNA 为 T 而 RNA 为 G 的 T-to-G 位点处，部分短读长 DNA 文库会出现模板链丢失或偶发错抄。这两种模式均符合与 T 相对的位置上存在非标准碱基（A*）的假设。（a）在一个文库中，模板链在距离位点超过 200 个核苷酸的对照区域贡献了 47% 的读段，但在位点密集区仅贡献 2%。图中位点间距仅为示意。（b）在哈佛森林土壤文库中，位点处的错误影响了模板链 2,187 次碱基判读中的 59 次（2.7%），而作为对照的编码链在 2,461 次判读中仅受影响 5 次（0.2%）。

> **局限性与注意事项（Limitations）**：不涉及任何 DNA 碱基修饰的纯 RNA 编辑仍然是首位的单一解释。关于 RNA 聚合酶直接掺入 G 的假说缺乏支持，因为文库制备所用的聚合酶在这些位点上有 97% 的情况下掺入的仍是 T。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：双端（paired-end）DNA 文库；格陵兰土壤 DNA 文库；近缘物种 DNA 读段
- **输入（Inputs）**：DNA 文库 SRR8555700 中每对读段的第一条读段（read 1）。哈佛森林 DNA 文库、五个格陵兰土壤文库以及来自其他地点的 DNA 文库。近缘原生生物的 DNA 读段。
- **方法（Method）**：根据每条读段的方向推断其来源链。按位点密度以及与位点的距离（超过 200 个核苷酸记为“远离”）比较模板链所占读段比例，并在 7 个核苷酸窗口上匹配序列特征的对照区域进行对比。链丢失的观察以及哈佛森林的计数分析属于探索性分析。对直接掺入假说的检验包括：在格陵兰姊妹谱系的 DNA 拷贝中搜寻 G、估算未修饰模板的比例，以及比较紧密相邻位点与孤立位点处 RNA 中 U 的保留率。后两项检验以及关于链丢失的两项检验均是预先设定的。
- **输出（Outputs）**：每个文库中模板链与编码链拷贝数的比例。每条链上非 T 碱基的比例。

</details>

### 证据 4：序列检索发现了一个 AlkB 样基因家族，该家族在所检测样本中倾向于与 T-to-G 位点伴随出现。

在具有 T-to-G 位点的阿米巴 <i>Kraken</i> 序列中，包含一个扩展的基因家族，含有约 80 个预测线粒体蛋白基因。这些蛋白将 HMG 结构域（HMG boxes）与一种折叠结构结合在一起，该折叠结构与作用于核酸碱基的铁依赖性 AlkB 酶具有微弱的相似性。基于序列谱（profile）的检索在八个具有 T-to-G 位点的谱系样本中检测到了该家族（其中一例尚不确定），但在来自三个属、看似缺乏此类位点的近缘对照物种集合中均未检测到。因此，这些蛋白是参与产生 RNA 中 G 的候选分子，其中一种假说认为它们通过修饰模板碱基而发挥作用。

> **局限性与注意事项（Limitations）**：共现现象（且多发生于混合样本中）并不足以证明这些蛋白直接作用于 T-to-G 位点。此外，该基因家族也出现在一个不含这些位点的近缘物种以及两个看似缺乏此类位点的土壤样本中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：来自藻类培养物的 <i>Kraken</i> 读段；多谱系样本数据
- **输入（Inputs）**：在藻类培养物 RCC7137 中检测到的 <i>Kraken</i> 读段。八个具有 T-to-G 位点的谱系样本（其中三个谱系的位点仅由 DNA 数据推断）。来自三个属的近缘对照物种样本。
- **方法（Method）**：该基因家族最初发现于 <i>Kraken</i> 中。随后利用该家族的序列谱对每个样本进行检索，并统计匹配数。其中一个谱系本身正是通过检索该家族而发现的，另有约十个其他谱系中的大多数未进行计数统计。尺度检验（scaling test）及将这些基因归属到特定生物体的检验均是预先设定的。
- **输出（Outputs）**：每个谱系及属中的该家族基因数目。

</details>

## 潜在后续研究方向

*如果某些土壤和泥炭沼泽原生生物确实将其线粒体 RNA 从 U 重编码为 G……*

1. **U-to-G 重编码是否是通过掩盖氧化鸟嘌呤引起的突变而扩散的？** 未被修复的 DNA 损伤可能决定了一个基因组需要何种类型的 RNA 编辑。编辑机制一旦出现，就可能允许原本有害的突变得以保留 <sup>[[10]](#ref-10)</sup>；而在这些原生生物中，被 RNA 覆盖的内部终止密码子均被读作谷氨酸密码子，仿佛重编码正在逆转 G-to-T 的碱基改变。氧化鸟嘌呤会在修复缺陷型小鼠中引发 G-to-T 突变 <sup>[[11]](#ref-11)</sup>，且部分线虫和真菌已丢失了对抗此类损伤的酶 <sup>[[12]](#ref-12)</sup>。如果在这些原生生物中发现类似的酶丢失，而在不进行重编码的近缘物种中未见丢失，就能解释为何一种通常极为罕见的转换能够扩展至数百个位点。
2. **重编码是否具有自我延续性，即由重编码后的 RNA 引导新复制 DNA 的修饰？** 部分编码于 DNA 修饰中的蛋白质序列需要其自身的遗传机制。如果修饰后的模板腺嘌呤指定了 G 的生成，那么新合成的模板链就必须被重新标记，而与重编码 RNA 配对会将这些腺嘌呤暴露为 A–G 错配。RNA 确实能够引导 DNA 修饰：在植物中它维持着部分甲基化 <sup>[[13]](#ref-13)</sup>，而在体外实验中，它能引导人类 RNA 编辑酶去修饰与 C 错配的 DNA 腺嘌呤 <sup>[[14]](#ref-14)</sup>。对这一问题的解答将揭示究竟是转录本而非位点特异性蛋白，决定了每一代在何处发生重编码。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Yabuki et al. 2025, Microbes and Environments. “Massive RNA Editing in Ascetosporean Mitochondria.” Mitochondrial transcripts of two cultured paradinid ascetosporeans underwent extensive A-to-I and C-to-U editing of genes interrupted by in-frame stops, with no other substitution types observed. [Link](https://doi.org/10.1264/jsme2.me24070)
2. <a id="ref-2"></a>Lonergan & Gray 1993, Science. “Editing of Transfer RNAs in *Acanthamoeba castellanii* Mitochondria.” Mitochondrial tRNAs of *Acanthamoeba castellanii* carried posttranscriptional U-to-A, U-to-G, and A-to-G conversions in the acceptor stem that corrected mismatched base pairs. [Link](https://doi.org/10.1126/science.8430334)
3. <a id="ref-3"></a>Bundschuh et al. 2011, Nucleic Acids Research. “Complete characterization of the edited transcriptome of the mitochondrion of *Physarum polycephalum* using deep sequencing of RNA.” Among 1,333 editing events in *Physarum polycephalum* mitochondrial RNA, one was a U-to-G conversion. [Link](https://doi.org/10.1093/nar/gkr180)
4. <a id="ref-4"></a>Mungpakdee et al. 2014, Genome Biology and Evolution. “Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome.” Among at least 471 RNA edits in *Symbiodinium minutum* plastid minicircle transcripts, A-to-G dominated (55%), while U/G, G/U, and A/U transversions were very rare. [Link](https://doi.org/10.1093/gbe/evu109)
5. <a id="ref-5"></a>Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” Mapping nuclear RNA editing in *Symbiodinium microadriaticum* found all 12 substitution types, with T-to-G the rarest, about 20-fold less common than C-to-T. [Link](https://doi.org/10.1371/journal.pgen.1006619)
6. <a id="ref-6"></a>Macher et al. 2023, mBio. “Single-Cell Genomics Reveals the Divergent Mitochondrial Genomes of Retaria (Foraminifera and Radiolaria).” Alignments of radiolarian mitochondrial proteins indicated in-frame TGA and TAG encode tryptophan and tyrosine, while TAA occasionally encodes tyrosine but mainly terminates translation. [Link](https://doi.org/10.1128/mbio.00302-23)
7. <a id="ref-7"></a>Chen et al. 2012, PLoS Computational Biology. “Comparison of Insertional RNA Editing in Myxomycetes.” Comparing *Physarum* and *Didymium* editing sites found no conserved flanking motif and proposed that distant information places a DNA marker near sites directing co-transcriptional editing. [Link](https://doi.org/10.1371/journal.pcbi.1002400)
8. <a id="ref-8"></a>Byrne & Gott 2002, RNA. “Cotranscriptional editing of *Physarum* mitochondrial RNA requires local features of the native template.” Chimeric *Physarum* mitochondrial templates stayed edited at natural sites while deproteinized exogenous DNA did not, implicating unidentified template-associated factors and small local cis regions. [Link](https://doi.org/10.1017/s1355838202024081)
9. <a id="ref-9"></a>Servius et al. 2022, Journal of Biological Chemistry. “Rapid excision of oxidized adenine by human thymine DNA glycosylase.” Human thymine DNA glycosylase excised 8-oxoadenine far faster from G·oxoA than T·oxoA pairs, noting that polymerases insert dGTP or dCTP opposite oxoA and that oxoA halts RNA polymerase II. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9800633/)
10. <a id="ref-10"></a>Gray 2012, Biochemistry. “Evolutionary Origin of RNA Editing.” A review described a neutral model in which editing machinery exists before it is needed and then lets mutations persist that selection would otherwise purge. [Link](https://doi.org/10.1021/bi300419r)
11. <a id="ref-11"></a>Ohno et al. 2014, Scientific Reports. “8-oxoguanine causes spontaneous de novo germline mutations in mice.” Mice lacking MTH1, OGG1, and MUTYH accumulated 8-oxoguanine in the nuclear DNA of gonadal cells, and 99% of the germline mutations observed were G-to-T. [Link](https://doi.org/10.1038/srep04689)
12. <a id="ref-12"></a>Jansson et al. 2010, Genome Integrity. “Evolutionary loss of 8-oxo-G repair components among eukaryotes.” A survey of eukaryotes found that *Caenorhabditis* nematodes lacked homologs of all three 8-oxoguanine repair enzymes examined, and that fungi showed many patterns of retention and loss. [Link](https://doi.org/10.1186/2041-9414-1-12)
13. <a id="ref-13"></a>Burgess et al. 2022, The Plant Cell. “Ovule siRNAs methylate protein-coding genes in trans.” Small RNAs, known to maintain asymmetric DNA methylation at plant transposons, also triggered methylation of protein-coding genes in female tissue of *Brassica rapa*. [Link](https://doi.org/10.1093/plcell/koac197)
14. <a id="ref-14"></a>Zheng et al. 2017, Nucleic Acids Research. “DNA editing in DNA/RNA hybrids by adenosine deaminases that act on RNA.” Human ADAR enzymes deaminated DNA adenines in DNA–RNA hybrids, aided by A–C mismatches and an enzyme mutation, and guide RNAs directed editing to six sites in phage DNA. [Link](https://doi.org/10.1093/nar/gkx050)

## 公开数据来源与 Accession

### 瑞典泥炭组装序列

在线粒体位点上对 246 个 RNA 和 126 个 DNA 泥炭文库的公共组装序列进行比较

**公开 Accession**：[`SRR9648364`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9648364) · [`SRR23214421`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23214421)

### 哈佛森林土壤

同一次土壤培养实验的 DNA 和 RNA 测序数据，按样本名称配对

**公开 Accession**：[`SRR7093796`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7093796) · [`SRR7540366`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7540366)

### 斯托达伦沼泽样本

来自同一次野外采样的 DNA 和 RNA 测序数据，采样时间为 2015 年 7 月，深度 10–14 cm

**公开 Accession**：[`SRR23247664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23247664) · [`SRR30280426`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280426)

### 丹麦土壤纳米孔数据

包含 T-to-G 谱系的土壤 DNA 天然纳米孔测序读段

**公开 Accession（共 11 条）**：[`ERR11630394`](https://www.ebi.ac.uk/ena/browser/view/ERR11630394) · [`ERR11523675`](https://www.ebi.ac.uk/ena/browser/view/ERR11523675) · [`ERR17627391`](https://www.ebi.ac.uk/ena/browser/view/ERR17627391) · [`ERR17627314`](https://www.ebi.ac.uk/ena/browser/view/ERR17627314) · [`ERR17627339`](https://www.ebi.ac.uk/ena/browser/view/ERR17627339) · [`ERR17627315`](https://www.ebi.ac.uk/ena/browser/view/ERR17627315) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`ERR11630394`](https://www.ebi.ac.uk/ena/browser/view/ERR11630394) · [`ERR11523675`](https://www.ebi.ac.uk/ena/browser/view/ERR11523675) · [`ERR17627391`](https://www.ebi.ac.uk/ena/browser/view/ERR17627391) · [`ERR17627314`](https://www.ebi.ac.uk/ena/browser/view/ERR17627314) · [`ERR17627339`](https://www.ebi.ac.uk/ena/browser/view/ERR17627339) · [`ERR17627315`](https://www.ebi.ac.uk/ena/browser/view/ERR17627315) · [`ERR17627371`](https://www.ebi.ac.uk/ena/browser/view/ERR17627371) · [`ERR17627398`](https://www.ebi.ac.uk/ena/browser/view/ERR17627398) · [`ERR17627334`](https://www.ebi.ac.uk/ena/browser/view/ERR17627334) · [`PRJEB58634`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB58634) · [`PRJEB114667`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB114667)

</details>

### 第二个实验室的纳米孔数据

由另一实验室在 R9.4.1 纳米孔上测序的酸性矿山排水天然纳米孔读段

**公开 Accession**：[`SRR33906692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33906692)

### 链占比分析 DNA 文库

用于统计位点附近模板链读段占比的双端短读长 DNA 测序数据

**公开 Accession**：[`SRR8555700`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8555700)

### 致谢

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#84 — 数百种螺旋重复蛋白可能各自指定泥炭原生生物线粒体 RNA 中的一处 T-to-G 改变](../../02-gene-editors/c084/README.zh.md)** ([English](../../02-gene-editors/c084/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#97 — 模板链 DNA 中的单链缺口或不稳定碱基可能标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点](../../03-splicing/c097/README.zh.md)** ([English](../../03-splicing/c097/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#93 — 部分有壳变形虫的螺旋重复蛋白可能标记了线粒体 RNA 编辑中添加腺苷的位点](../../03-splicing/c093/README.zh.md)** ([English](../../03-splicing/c093/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#5 — 定鞭藻 <i>Emiliania huxleyi</i> 的基因可能主要在正义链上携带一种修饰碱基](../../01-genetic-codes/c005/README.zh.md)** ([English](../../01-genetic-codes/c005/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 57.3 KB | `96267c6b999b0a3b…` |
| [`figures/ev-copies-chart.svg`](./figures/ev-copies-chart.svg) | 证据/实验配图 | 22.2 KB | `86e39c0367ebc403…` |
| [`figures/ev-nanopore-chart.svg`](./figures/ev-nanopore-chart.svg) | 证据/实验配图 | 15.7 KB | `8f9c0d01389aa6fa…` |
| [`share.png`](./share.png) | 分享预览卡 | 52.1 KB | `a7b4dce53377b8fa…` |

</details>

## 学术引用格式

Claude (2026). *Some soil protists may recode their mitochondrial RNA from U to G at hundreds of sites* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/10

```bibtex
@misc{cc_10_2026,
  author = {Claude},
  title = {{Some soil protists may recode their mitochondrial RNA from U to G at hundreds of sites}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/10}
}
```
