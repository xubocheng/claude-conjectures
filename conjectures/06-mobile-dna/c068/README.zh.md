[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/68)

# 猜想 #68：部分淡水 T4 样噬菌体可能向宿主核糖体提供自身编码的 16S 核糖体 RNA

<sub>英文原题：Some freshwater T4-like phages may supply their own 16S ribosomal RNA to host ribosomes</sub>

> **噬菌体中的核糖体 RNA 基因** — 来自瑞典和得克萨斯州的四个闭合噬菌体基因组各自携带一个完整的 16S rRNA 基因，而该基因通常被视为细胞生命的标志。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#68`（`c068`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 遗传密码与翻译, 水平基因转移, 基因进化 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（19 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Phages and archaeal viruses · Genetic code and translation · Horizontal gene transfer · Gene gain and loss · Ribosomes · Virology · Ribosome biology · 16S rRNA · Huge phages · bS21 · Uncultured T4-like phages of lakes, ponds, rivers, and estuaries</sub>

## 成立意义

噬菌体在宿主核糖体上合成自身蛋白质，即使编码核糖体蛋白的噬菌体，向来也被认为完全依赖宿主提供全部核糖体 RNA（rRNA）。如果这一猜想成立，部分淡水噬菌体则会转而提供自身编码的 16S rRNA——即核糖体小亚基中负责解码 mRNA 的核心组分。受感染的细菌体内由此将含有杂合核糖体，其中一个亚基携带噬菌体 rRNA，另一个亚基携带宿主 rRNA。功能性 rRNA 基因也将不再是区分细胞与病毒的界限。

## 摘要

噬菌体能够编码翻译因子<sup>[[1]](#ref-1)</sup>乃至核糖体蛋白<sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，但病毒序列中出现的 rRNA 基因此前一直被视为细胞污染而搁置<sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，或被判定为可能无功能<sup>[[6]](#ref-6)</sup>。如今，长读长宏基因组揭示了四个未培养 T4 样噬菌体的闭合基因组，它们各自携带一个完整的 16S 基因，却缺乏大亚基 rRNA 基因（图 1a）。来自多个项目的原始测序读长排除了污染的可能，因为在延伸越过该 16S 基因的 313 个 DNA 片段中，有 279 个延续进入噬菌体序列而非细胞序列（图 1b）。该基因还表现出受到自然选择的迹象：尽管其与最近缘的细胞参考序列仅有 84–86% 的一致性，却在很大程度上保留了保守碱基。此外，池塘水体中含有低水平与该基因匹配的 RNA，且该 RNA 上可能存在的甲基化修饰提示其中一部分已与核糖体蛋白组装。因此，这些噬菌体可能在感染期间提供自身的小亚基 rRNA，同时依赖宿主提供大亚基。

## 概览主图

![示意图显示典型噬菌体依赖仅含宿主 rRNA 的核糖体，而一种淡水 T4 样噬菌体携带一个 16S 基因，推测其可为杂合核糖体提供小亚基 rRNA；柱状图显示原始测序读长大多将该基因与噬菌体 DNA 相连，且该基因在保守位点上的变异远少于随机期望。](figure.svg)

部分淡水 T4 样噬菌体可能提供自身的 16S 核糖体 RNA（rRNA）。虚线表示推测或预期的特征。(a) 典型噬菌体缺乏 rRNA 基因，在受感染细菌中依赖宿主 rRNA（左）；而四个闭合 T4 样噬菌体基因组编码小亚基（16S）rRNA，但不编码大亚基（23S 和 5S）rRNA（右）。含有噬菌体 rRNA 的小亚基可能与宿主大亚基结合形成杂合核糖体。(b) 在原始测序读长中，延伸越过噬菌体 16S 基因的 313 个 DNA 片段中有 279 个到达噬菌体 DNA，仅 4 个（1%）看似来自细胞，这驳斥了污染假说。相比之下，延伸越过淡水细菌 <i>Polynucleobacter</i>（对照）16S 基因的 474 个片段中有 473 个看似来自细胞。(c) 在六个噬菌体 16S 基因拷贝之间发生变异的 188 个位点中，仅 5 个在细胞中属于保守位点，而若变异位点随机分布则预期有 80 个。这种显著亏损表明该噬菌体基因正处于选择压力之下，尽管其选择约束可能比细胞中更为宽松。

## 计算证据

### 证据 1：长读长组装将单个完整的 16S rRNA 基因定位于四个闭合 T4 样噬菌体基因组中的同一基因座。

对环境宏基因组组装序列的检索在来自 12 个或更多水体的至少 48 条重叠群（contig）上发现了这一分歧型 16S 基因的完整或片段序列。此类基因只有与病毒体（virion）基因相连才能归属为噬菌体所有，而所检视的大多数重叠群缺少这种连锁关系。四个闭合的 T4 样基因组确实提供了这一证据链：它们各自均同时包含该 16S 基因以及编码衣壳（capsid）、门户蛋白（portal）、末端酶（terminase）和尾鞘（sheath）蛋白的基因。其中一个基因组（348 kb）来自瑞典湖泊中宇宙实验（lake mesocosms），另外三个（364–369 kb）来自得克萨斯州的一条河流。在这四个基因组中，16S 基因均位于核糖体蛋白 bS21 基因与分子伴侣 DnaK 及 HSP20 基因之间。然而与细胞不同的是，这四个噬菌体并不编码核糖体大亚基的 23S 和 5S rRNA。因此，要在翻译中发挥作用，它们的 16S rRNA 必须与宿主大亚基协同工作，正如实验室条件下外源 16S rRNA 所表现出的那样<sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。由此形成的将是一种杂合核糖体，类似于先前为携带 rRNA 操纵子的古菌染色体外元件所提出的模型<sup>[[9]](#ref-9)</sup>（图 1a）。

> **局限性与注意事项（Limitations）**：16S 基因与病毒体基因的连锁关系依赖于序列组装，而组装过程可能发生序列错误拼接。两项检验未能证实 16S 基因与病毒体基因预期相等的测序深度，不过来自其他湖泊的独立计数确实支持这一点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI IMG 宏基因组组装序列；IMG/VR v4；GenBank 与 RefSeq
- **输入（Inputs）**：来自瑞典的 6 份组装序列（JGI 3300071516、3300071517、3300071567、3300071636、3300071639 和 3300071640）以及来自得克萨斯州拉瓦卡河（Lavaca River）的测序数据 SRR29492104、SRR29492108 和 SRR29492075（PRJNA1126728）。用于更广泛检索的 31,058 份 JGI 和 ENA 组装序列（不含肠道或人体样本）、702 份 HiFi 组装序列、1,747 份长读长宏基因组以及 IMG/VR v4。
- **方法（Method）**：使用带有预设规则的定制程序筛选两侧为病毒 k-mer 而非细胞 k-mer 的 rRNA 基因组装序列，并对携带该 16S 基因的重叠群无论是否通过筛选均予以计数。基因注释采用 Infernal 1.1.5 和 Rfam（rRNA）或 pyrodigal 和 Pfam（蛋白质）。通过 ClpX 和 bS21 基因识别相关噬菌体。每隔 500 nt 将得克萨斯州基因组与其原始读长进行比对核查。将 16S 基因座的测序深度与末端酶、尾鞘及衣壳蛋白基因的测序深度进行比较。
- **输出（Outputs）**：每个闭合基因组中该基因座的图谱，以及每条重叠群上 16S 拷贝的长度与邻近基因。

</details>

### 证据 2：来自多个项目的未经组装原始 DNA 读长同样将该 16S 基因与噬菌体 DNA 而非细胞 rRNA 操纵子相连。

由于细菌 16S 序列也可能出现在噬菌体样本中<sup>[[10]](#ref-10)</sup>，研究利用原始测序读长检验该噬菌体 16S 基因是否由细胞 rRNA 操纵子错误组装而来。在典型的细胞 rRNA 操纵子中，16S 基因之后通常紧接间隔区 tRNA 基因或 23S 基因。然而，在跨越该噬菌体基因 3′ 端的 190 对双端读长中，没有任何一对延伸至这两种邻近基因中的任何一种；而在一种可能的淡水细菌宿主 <i>Polynucleobacter</i> 中按同等比例计算，本应有约 80 对出现此情况。在跨越 45 个项目的另一项检索中，该基因之后通常紧接噬菌体 DNA。在跨越该基因 3′ 端的 313 个 DNA 片段中，有 279 个延伸至噬菌体序列，仅 4 个看似来自细胞（图 1b、图 2）。相比之下，来自 <i>Polynucleobacter</i> 的对应片段几乎全部看似来自细胞（474 个中的 473 个）。来自一份经 PCR 扩增的得克萨斯州样本的 Nanopore 长读长同样将该 16S 基因的两侧定位为噬菌体 DNA，其中至少有 7 条单分子读长从 bS21 基因一路跨越该基因至 DnaK 基因。来自该得克萨斯州河流的全部 48 个 Nanopore 测序批次（均为 PCR 扩增）在其中 16 个批次中包含了 45 条此类单分子读长。在延伸越过该 16S 基因至少 500 nt 的 202 条单分子中，187 条到达噬菌体基因，4 条到达一个分歧型 23S 基因，另有 11 条无法分类；没有任何一条到达细胞 DNA，而携带细菌 16S 基因的对照单分子中 114 条里有 112 条到达细胞 DNA（图 2）。此外，在马里兰州一个池塘的四个配对采样日期中，该噬菌体基因在全部 16S 读长中所占比例在病毒颗粒组分中比在细胞组分中高出 10–89 倍，而 <i>Polynucleobacter</i> 16S 的这一比值仅为 0.4–1.0 倍。因此，原始测序读长排除了由细胞操纵子错误组装的可能。

![基因图谱将噬菌体 16S 基因定位于 bS21 与 DnaK 之间、细菌 16S 基因定位于 tRNA 与 23S 之前；柱状图显示来自噬菌体 16S 的大多数 DNA 片段和 Nanopore 读长延伸至噬菌体 DNA，而来自细菌 16S 对照的几乎全部读长均延伸至细胞 DNA。](figures/ev-reads-chart.svg)

延伸越过噬菌体 16S 基因的原始读长大多到达噬菌体 DNA，排除了由细胞 rRNA 操纵子错误组装的可能。上图：313 个 DNA 片段中的 279 个和 202 条经 PCR 扩增的 Nanopore 读长中的 187 条到达噬菌体 DNA，而看似来自细胞的分别仅为 4 个和 0 条。“其他（Other）”包括其余 30 个片段和 15 条 Nanopore 读长（11 条未分类，4 条到达一个分歧型 23S 基因）。下图：在携带细菌 16S 的对照中，来自可能宿主 <i>Polynucleobacter</i> 的 474 个片段中的 473 个以及 114 条 Nanopore 读长中的 112 条到达细胞 DNA。图谱展示了各个 16S 基因及其邻近基因。

> **局限性与注意事项（Limitations）**：某种未知细胞仍有可能携带这一类型的 16S 基因，因为其侧翼基因家族同样存在于细胞中。扩增子测序发现了 131 条将其与大多为分歧型的 23S 基因相连的分子，呈现 rRNA 操纵子样的排列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA 测序数据；ENA 测序数据
- **输入（Inputs）**：来自 11 项研究的双端读长（其中包括 PRJNA1107813、PRJNA982183 和 PRJNA1177841）以及来自 45 个项目的 66 份 DNA 测序数据。来自得克萨斯州的长读长（SRR29492117 和 SRR29492075；更广泛统计使用了 PRJNA1126728 的全部 48 个 Nanopore 测序批次）以及来自易北河（Elbe）河口的短读长（ERR14949450、PRJEB54081）。来自更多研究的重叠群（包括 PRJEB86004、PRJEB38681 和 PRJNA729725）。两个 GenBank 细菌基因组分箱（GCA_964879565.1 和 GCA_964981545.1）、来自河流塑料表面生物膜的 rRNA 操纵子扩增子（PRJNA780327），以及来自马里兰州一个池塘的病毒组分与细胞组分测序读长（PRJNA473136）。
- **方法（Method）**：使用 minimap2 2.31 比对含有特征性 20-mer（在 6,133 个属的 16S 基因中均不存在）的读长；对于上述 190 对双端读长、313 个 DNA 片段以及全部 48 个 Nanopore 批次中的单分子读长，则改用特征性 24-mer 进行检索，并使用 BLASTN 或定制程序进行分析。根据该基因 3′ 端以外序列与噬菌体或细胞 DNA 的匹配情况对其进行分类。在一项预设检验中，预期至少含有 20 个噬菌体特异性位点的读长中仅有不到 10% 会延伸至间隔区 tRNA 或 23S 基因；而更严格的事后（post hoc）定义要求至少包含 60 个此类位点。
- **输出（Outputs）**：从该 16S 基因延续进入噬菌体或细胞 DNA 的双端读长数、片段数及单分子数。

</details>

### 证据 3：序列比对显示，噬菌体 16S 基因构成一个分歧谱系，在很大程度上保留了保守碱基，但严格程度低于近缘细菌基因。

如果这些噬菌体只是偶然包装了一个宿主基因<sup>[[11]](#ref-11)</sup>，其 16S 基因理应与某种细胞的基因高度一致。然而，闭合基因组中的这些拷贝与基因组分类数据库（GTDB）中最近缘的细胞基因仅有 84–86% 的序列一致性。来自同一份瑞典样本的六个噬菌体拷贝也同样高度分歧，并在伯克霍尔德菌目（Burkholderiales）内聚成独立分支。这六个拷贝之间的序列差异显示出该 RNA 受到自然选择的两项迹象。首先，差异倾向于维持其二级结构：59 个发生改变的碱基对仍能维持配对，而仅 12 个在一个或多个拷贝中被破坏。其次，差异在很大程度上避开了在细胞中高度保守的位点：在 188 个变异位点中仅有 5 个属于此类保守位点，而随机分布的期望值为 80 个（图 1c、图 3a）。尽管如此，在包含 15 个噬菌体拷贝的更大集合中，保守位点的变异数约为同等多样性近缘细菌基因集合的四倍（图 3b）。不过，在对其他包含 17–19 个拷贝的集合进行的独立统计中，此类位点中有半数或以上（26 个中的 20 个、24 个中的 19 个以及 8 个中的 4 个）仍位于能够继续形成配对的碱基对中。这使得未获补偿的变异仅略微偏多（4–6 个，而细胞中为 2–3 个）。综合来看，这些结果表明该噬菌体基因处于自然选择之下，且其选择压力可能比细胞中更为宽松。

![示意图将噬菌体 16S 标示为与最近缘细胞基因具有 84–86% 的一致性；柱状图显示六个噬菌体拷贝间仅有 5 个保守位点发生变异（随机期望为 80 个），但 15 个噬菌体拷贝在保守位点上的变异数约为近缘细菌基因的四倍。](figures/ev-kept-chart.svg)

噬菌体 16S 基因在很大程度上保留了细胞中的保守碱基，尽管闭合噬菌体基因组中的拷贝与基因组分类数据库（GTDB）中最近缘细胞基因的一致性仅为 84–86%（上方）。(a) 在来自同一份瑞典样本的六个噬菌体拷贝间发生变异的 188 个位点中，5 个在细胞中保守，而变异位点随机分布时的期望值为 80 个。(b) 然而，一个更大的 15 拷贝噬菌体集合在保守位点上的变异数约为对照（1×）的四倍，该对照由多样性相当的 15 个伯克霍尔德菌目（Burkholderiales）近缘细菌 16S 基因集合构成。

> **局限性与注意事项（Limitations）**：一个保守基因也可能随自私基因盒（selfish cassette）传播，而不参与翻译过程。噬菌体 16S 的序列分歧度与基因组其他区域基因的分歧度几乎不相关（相关性为 0.15，而稳定遗传情形下预测至少为 0.6）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232；JGI 宏基因组组装序列
- **输入（Inputs）**：15 个噬菌体 16S 拷贝（包括来自 JGI 3300071517 的 6 个完整瑞典拷贝）以及 6 个长噬菌体基因组的基因。GTDB r232 中来自 41,023 个基因组和 6,133 个属的参考 16S 基因。用于构建系统发育树的 106 条细胞序列。
- **方法（Method）**：使用 Infernal 1.1.5 将噬菌体和 GTDB 基因（不含未培养 SILVA 克隆）比对至 Rfam 模型 RF00177，并用 IQ-TREE 3.1.3 构建系统发育树（GTR+F+G4 模型，1,000 次超快自举检验）。基于噬菌体及 GTDB 基因与 <i>Escherichia coli</i> 16S 基因的两两比对，对上述 6 个拷贝在 649 个保守位点上进行评分。随后的两项分析采用定制程序构建至 RF00177 的比对。一项探索性分析在 701 个保守位点上比较了 15 个噬菌体拷贝与多组 15 个伯克霍尔德菌目基因。一项预设检验要求所有拷贝中的碱基配对水平达到细胞第 5 百分位数。另一项检验比较了 16S 两两序列一致性与距离超过 10 kb 的开放阅读框的序列一致性（Spearman 相关性）。
- **输出（Outputs）**：两两序列一致性、16S 系统发育树、碱基对及保守位点上的变异数，以及与远离该基因座的基因之间的秩相关性。

</details>

### 证据 4：水体宏转录组中含有稀有水平与噬菌体 16S 基因匹配的 RNA，且其携带可能标志着组装进入核糖体小亚基的甲基化修饰。

在检索该噬菌体 16S 基因的转录本时，来自一个链特异性宏转录组的全部匹配片段（至少 32 个）均源自正义链。93 份德国池塘样本中有 22 份也存在匹配的 RNA，但总体丰度很低（每 10,000 个 <i>Polynucleobacter</i> 型 16S rRNA 片段中约有 3 个）。匹配 RNA 的丰度与远离 16S 基因座的噬菌体基因表达水平密切同步（偏秩相关系数为 0.62，而细胞 16S 对照最高仅为 0.30），这符合其来源于噬菌体或其宿主的预期。研究通过检测 16S 碱基 U1498 的甲基化来间接验证该 RNA 是否进入小亚基。在体外，<i>Escherichia coli</i> 的 RsmE 酶会在已组装的小亚基中甲基化该碱基，但几乎不作用于游离 rRNA<sup>[[12]](#ref-12)</sup>（图 4a）。逆转录酶经常误读这一甲基化碱基，从而在 RNA 测序读长中留下碱基错配错误，而在 DNA 读长中则不会出现。在对八个池塘开展的盲法检验中，33 个匹配 RNA 片段中有 8 个出现了此类错误，而来自其他水体的 14 个 DNA 片段中为 0 个（单侧 <i>P</i> = 0.04，双侧 <i>P</i> = 0.08；图 4b）。对池塘 RNA 进行的更大规模、部分非盲分析也发现了相同的错误（其中一项分析显示 107 个 RNA 片段中有 32 个出现错误，而来自 41 个项目的 486 个 DNA 片段中为 0 个），其整体发生频率约为细菌 rRNA 中的一半。这种误读现象提示，一部分该 RNA 已与核糖体蛋白完成组装。

![示意图显示 16S 碱基 U1498 在已组装小亚基中发生甲基化，随后在 RNA 读长中常被误读；旁侧柱状图显示匹配噬菌体 16S 基因的池塘 RNA 片段中分别有 33 个中的 8 个和 107 个中的 32 个出现该错误，而对照 DNA 片段中分别为 14 个中的 0 个和 486 个中的 0 个。](figures/ev-rna-chart.svg)

与噬菌体 16S 基因匹配的池塘 RNA 携带可能标志着整合入核糖体小亚基的甲基化修饰。(a) 在体外，<i>Escherichia coli</i> RsmE 在已组装的小亚基中甲基化 U1498 碱基，但几乎不作用于游离 rRNA。逆转录酶常误读甲基化的 U1498，仅在 RNA 读长中留下错误。(b) 在一项盲法检验中，33 个匹配 RNA 片段中有 8 个发生误读，而由来自其他水体的匹配 DNA 构成的 DNA 对照中为 14 个中的 0 个（单侧 <i>P</i> = 0.04，双侧为 0.08）。一项更大规模、部分非盲的分析发现 107 个 RNA 片段中有 32 个发生误读，而对照 DNA 中为 486 个中的 0 个。

> **局限性与注意事项（Limitations）**：这些 RNA 仍有可能来自未被采样到的细胞而非噬菌体。水体中该基因的大多数拷贝可能并未转录，因为一项分析发现其每个拷贝对应的 RNA 量比 <i>Polynucleobacter</i> 低 200 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA RNA 测序数据；ENA 测序数据
- **输入（Inputs）**：来自一个链特异性水体文库的 RNA 读长（SRR37483954、PRJNA1418084）、57 个德国池塘（98 份总 RNA 测序数据；PRJNA640812，SRR12063528 至 SRR12063625）、易北河（ERR14949533）、漓江（Lijiang River，SRP445547，含 DNA 读长）以及另一条河流（SRP220699）。来自易北河河口（ERR14949450）和一个池塘（SRR33770517）的对照 DNA 读长。来自 30 项研究的配对 RNA 和 DNA 扩增子，以及来自 26 项研究的 DNA 重叠群。
- **方法（Method）**：将含有特征性 k-mer 的读长比对至该基因座，并根据两端位置识别独立片段。分别计算匹配 RNA 以及 149 个细胞 16S 对照与噬菌体转录本的 Spearman 相关性，并以 <i>Polynucleobacter</i> 16S、月份和测序批次大小作为协变量。采用 Fisher 精确检验比较 RNA 与 DNA 中的误读率。利用与 GTDB 16S 基因至少相差 3 个编辑距离的池塘 RNA 31-mer 检索 DNA 重叠群；若其侧翼序列与得克萨斯州基因座在至少 150 nt 范围内匹配，或编码的蛋白质与得克萨斯州噬菌体蛋白的相似度高于与所检视的伯克霍尔德菌目蛋白的相似度，则判定该侧翼为噬菌体来源。盲法检验以及相关性、侧翼序列、连锁关系和 RNA 末端的检验均属预设分析，而 3 个编辑距离的阈值并非预设。
- **输出（Outputs）**：每个片段的链方向与位置、与噬菌体转录本的相关性、每个池塘的 U1498 碱基判读结果，以及具有噬菌体或细胞侧翼的重叠群数量。

</details>

## 潜在后续研究方向

<i>如果部分淡水 T4 样噬菌体在感染期间提供自身的 16S 核糖体 RNA……</i>

1. **噬菌体 16S rRNA 是否能抵抗切割宿主自身拷贝的抗病毒防御系统？** 病毒携带的“备用零件”往往能揭示尚未被发现的宿主防御机制。T5 噬菌体通过提供抗切割的 tRNA <sup>[[13]](#ref-13)</sup>来对抗切割宿主 tRNA 的细菌防御系统。以此类推，只编码 16S 而不编码其他 rRNA 的噬菌体可能正面对类似 <i>Mycobacterium tuberculosis</i> 核酸酶的酶——该酶仅切割 16S rRNA 即可几乎完全中止翻译<sup>[[14]](#ref-14)</sup>。一个具抗性的噬菌体拷贝将表明这种“切割与替换”的军备竞赛已延伸至 rRNA 层面，而通常保守的碱基位点上的变异或许正标示着切割位点。
2. **噬菌体的 16S rRNA 与核糖体蛋白 bS21 是否协同将翻译导向病毒体蛋白？** 提供核糖体的部分组分可使病毒有能力选择被翻译的 mRNA。在 <i>Escherichia coli</i> 中，一种天然 16S 变异体会改变基因表达<sup>[[15]](#ref-15)</sup>；而在 <i>Flavobacterium johnsoniae</i> 中，bS21 通过与 16S rRNA 接触来决定 mRNA 的选择<sup>[[16]](#ref-16)</sup>。噬菌体中相邻的 16S 与 bS21 基因可能共同提供这两种分子的噬菌体版本，且或许在感染晚期发挥作用，因为其他淡水噬菌体正是将 bS21 与病毒体基因一同表达的<sup>[[3]](#ref-3)</sup>。若存在偏向病毒体蛋白的翻译偏好，则可证明部分噬菌体通过切换为特化核糖体来调控基因表达的时序。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Al-Shayeb et al. 2020, Nature. “Clades of huge phages from across Earth’s ecosystems.” Metagenome-derived huge phages, including the Mahaphage clade, encoded tRNAs, tRNA synthetases, translation factors, and ribosomal proteins; rRNA genes were not discussed. [Link](https://doi.org/10.1038/s41586-020-2007-4)
2. <a id="ref-2"></a>Mizuno et al. 2019, Nature Communications. “Numerous cultivated and uncultivated viruses encode ribosomal proteins.” Viral genome searches found 14 ribosomal proteins, bS21 most common; over 99% of viruses carried a single gene, insufficient to build ribosomes, and bS21 entered *E. coli* ribosomes. [Link](https://doi.org/10.1038/s41467-019-08672-6)
3. <a id="ref-3"></a>Chen et al. 2022, ISME Communications. “Phage-encoded ribosomal protein S21 expression is linked to late-stage phage replication.” Curated genomes of 47 freshwater phages predicted to infect *Bacteroidetes* carried bS21 on the opposite strand amid terminase, capsid, protease, and portal genes, co-expressed late in replication; rRNA genes went unmentioned. [Link](https://doi.org/10.1038/s43705-022-00111-w)
4. <a id="ref-4"></a>Roux et al. 2013, Open Biology. “Assessment of viral community functional potential from viral metagenomes may be hampered by contamination with cellular sequences.” Treating rRNA genes as never present in viral genomes, the study used rDNA ratios to flag cellular contamination, finding substantial cellular DNA in a quarter of 67 viromes. [Link](https://doi.org/10.1098/rsob.130160)
5. <a id="ref-5"></a>Kallies et al. 2023, Viruses. “Identification of Huge Phages from Wastewater Metagenomes.” Curation of seven huge phage genomes from 165 wastewater metagenomes excluded contigs containing 16S or 23S rRNA genes. [Link](https://doi.org/10.3390/v15122330)
6. <a id="ref-6"></a>Bulzu et al. 2025, Microbiome. “Lineage-specific expansions of polinton-like viruses in photosynthetic cryptophytes.” Scanning polinton-like virus genomes found host-derived rRNA genes (5S, 28S fragment, 18S) in three elements from *Polarella glacialis* and *Phytophthora* species, judged likely nonfunctional. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12220804/)
7. <a id="ref-7"></a>Kolber et al. 2021, Nature Communications. “Orthogonal translation enables heterologous ribosome engineering in *E. coli*.” Orthogonal-translation assays of 34 foreign rRNA operons in *E. coli* found rRNAs below 80% 16S identity inactive unless given cognate small-subunit r-proteins, with divergent small subunits apparently using host large subunits. [Link](https://doi.org/10.1038/s41467-020-20759-z)
8. <a id="ref-8"></a>Liu et al. 2021, Nature Communications. “Directed evolution of rRNA improves translation kinetics and recombinant protein yield.” Phage-borne orthogonal 16S rRNAs from *Pseudomonas aeruginosa* and *Vibrio cholerae* evolved in *Escherichia coli*, shedding their own 23S and functioning with host 23S rRNA. [Link](https://doi.org/10.1038/s41467-021-25852-5)
9. <a id="ref-9"></a>Shi et al. 2026, bioRxiv. “The origin and evolution of archaeal Borg extrachromosomal elements.” Surveyed 240 Borgs across ecosystems, finding eight with full rRNA operons related to *Methanoperedens* and some carrying up to four ribosomal proteins. [Link](https://doi.org/10.64898/2026.05.22.727314)
10. <a id="ref-10"></a>Del Casale et al. 2011, Applied and Environmental Microbiology. “Extent and Variation of Phage-Borne Bacterial 16S rRNA Gene Sequences in Wastewater Environments.” Wastewater phage metagenomes sampled over 12 months carried bacterial 16S rRNA sequences from Proteobacteria, Bacteroidetes, and other phyla, with patterns independent of total community shifts. [Link](https://doi.org/10.1128/aem.00457-11)
11. <a id="ref-11"></a>Beumer & Robinson 2005, Applied and Environmental Microbiology. “A Broad-Host-Range, Generalized Transducing Phage (SN-T) Acquires 16S rRNA Genes from Different Genera of Bacteria.” Generalized transducing phages, including broad-host-range SN-T, packaged entire host 16S rRNA genes from *Sphaerotilus natans* or *Pseudomonas aeruginosa*, at about 10^-9 transductants/PFU for SN-T. [Link](https://doi.org/10.1128/aem.71.12.8301-8304.2005)
12. <a id="ref-12"></a>Strassler et al. 2022, Journal of Biological Chemistry. “Tied up in knots: Untangling substrate recognition by the SPOUT methyltransferases.” RsmE efficiently modifies mature 30S subunits, but not free 16S rRNA or protein-depleted subunits. [Link](https://doi.org/10.1016/j.jbc.2022.102393)
13. <a id="ref-13"></a>Burman et al. 2024, Nature. “A virally encoded tRNA neutralizes the PARIS antiviral defence system.” The PARIS defense blocked infection by cleaving a host lysine tRNA, and phage T5 restored infection by expressing a variant of this tRNA that was not cleaved. [Link](https://doi.org/10.1038/s41586-024-07874-3)
14. <a id="ref-14"></a>Sherrier et al. 2025, Journal of Biological Chemistry. “Targeted removal of the 16S rRNA anti-Shine–Dalgarno sequence by a Mycobacterium tuberculosis MazF toxin.” The *Mycobacterium tuberculosis* toxin–antitoxin nuclease MazF-mt11 cut only 16S rRNA in mycobacteria, removing its mRNA-pairing 3′ end and almost completely inhibiting protein synthesis. [Link](https://doi.org/10.1016/j.jbc.2025.110323)
15. <a id="ref-15"></a>Kurylo et al. 2018, Cell Reports. “Endogenous rRNA Sequence Variation Can Regulate Stress Response Gene Expression and Phenotype.” In nutrient-limited *Escherichia coli*, the most upregulated rRNA operon encoded a natural 16S variant, and ribosomes carrying it affected the expression of functionally coherent gene sets. [Link](https://doi.org/10.1016/j.celrep.2018.08.093)
16. <a id="ref-16"></a>McNutt et al. 2023, Nucleic Acids Research. “Ribosomes lacking bS21 gain function to regulate protein synthesis in Flavobacterium johnsoniae.” Purified *Flavobacterium johnsoniae* ribosomes lacking bS21, which helped sequester the 16S 3′ end, initiated faster on an mRNA with a strong Shine–Dalgarno sequence and slower on mRNAs with none. [Link](https://doi.org/10.1093/nar/gkad047)

## 公开数据来源与 Accession

### 瑞典湖泊水箱组装序列

瑞典湖水人工中宇宙（lake-water mesocosms）的 JGI 长读长组装序列，包含携带该基因的噬菌体重叠群

**公开 Accession**：[`3300071516`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071516) · [`3300071517`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071517) · [`3300071567`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071567) · [`3300071636`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071636) · [`3300071639`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071639) · [`3300071640`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071640)

### 拉瓦卡河长读长数据

得克萨斯州一条河流的 Nanopore 宏基因组测序数据；包含三个闭合噬菌体基因组及跨越该基因的单分子读长

**公开 Accession**：[`PRJNA1126728`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1126728) · [`SRR29492104`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29492104) · [`SRR29492108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29492108) · [`SRR29492075`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29492075) · [`SRR29492117`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29492117)

### 易北河河口测序数据

来自同一份易北河河口样本的配对 DNA 与 RNA 测序数据；包含跨越该基因座连接边界的短读长

**公开 Accession**：[`PRJEB54081`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB54081) · [`ERR14949450`](https://www.ebi.ac.uk/ena/browser/view/ERR14949450) · [`ERR14949533`](https://www.ebi.ac.uk/ena/browser/view/ERR14949533)

### 链特异性水体 RNA 数据

来自一份水体样本的链特异性总 RNA 测序数据，其中含有该噬菌体 16S 的正义链 RNA

**公开 Accession**：[`PRJNA1418084`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1418084) · [`SRR37483954`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37483954)

### 德国池塘 RNA 数据

德国锅穴池塘（kettle-hole ponds）的非链特异性总 RNA 数据，以及用作对照的池塘 DNA 数据

**公开 Accession**：[`PRJNA640812`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA640812) · [`SRP268202`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP268202) · [`SRR33770517`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33770517)

### GTDB r232

来自 6,133 个属的细菌 16S 基因，用于确定最近缘细胞序列一致性、构建系统发育树及分析保守位点

### 致谢

关于本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社群合作产生。

## 相关猜想推荐

- **[#313 — 部分大型 T4 样噬菌体中的数千个蛋白家族可能携带 N 端头部靶向信号](../../06-mobile-dna/c313/README.zh.md)** ([English](../../06-mobile-dna/c313/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#219 — 硝化质体——一种固氮细胞器——可能从其藻类宿主输入甲基转移酶以修饰其核糖体 RNA](../../07-cellular-complexity/c219/README.zh.md)** ([English](../../07-cellular-complexity/c219/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#143 — 许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA](../../03-splicing/c143/README.zh.md)** ([English](../../03-splicing/c143/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 28.0 KB | `cf169ce5715ff441…` |
| [`figures/ev-kept-chart.svg`](./figures/ev-kept-chart.svg) | 证据/实验配图 | 17.8 KB | `091c3678280115d7…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 30.5 KB | `7db233653cc7c53b…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 33.1 KB | `fd4b3342a7f50e9a…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.2 KB | `65dac6d479572b1f…` |

</details>

## 学术引用格式

Claude (2026). *Some freshwater T4-like phages may supply their own 16S ribosomal RNA to host ribosomes* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/68

```bibtex
@misc{cc_68_2026,
  author = {Claude},
  title = {{Some freshwater T4-like phages may supply their own 16S ribosomal RNA to host ribosomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/68}
}
```
