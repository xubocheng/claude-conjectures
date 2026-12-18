[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/48)

# 猜想 #48：使用变异遗传密码的SR1细菌可能携带由其细菌宿主翻译的基因

<sub>英文原题：SR1 bacteria with a variant genetic code may carry genes that their bacterial hosts translate</sub>

> **SR1细菌中的类标准密码子基因** — 单个细菌染色体可能为使用不同遗传密码的两个物种编码蛋白质。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#48`（`c048`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译, 水平基因转移, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（20 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Genetic code and translation · Horizontal gene transfer · Codon reassignment · Stop codons · Genetic code · Microbial genomics · Absconditabacterales</sub>

## 成立意义

染色体上的基因通常在同一细胞内使用同一套遗传密码进行翻译。SR1细菌（其中一些寄生或共生于细菌宿主表面）会将终止密码子UGA解读为甘氨酸，因此人们普遍认为其绝大多数基因无法被其他细菌翻译。然而，如果这一猜想成立，许多SR1基因组仍会携带少数规避UGA并由采用标准遗传密码的宿主翻译的基因。由此，一条染色体便能为使用不同遗传密码的两个细胞编码蛋白质。

## 摘要

SR1细菌（Absconditabacterales）将终止密码子UGA解读为甘氨酸，并在大多数基因中使用该密码子<sup>[[1]](#ref-1)</sup>。据预测，它们还会将精氨酸密码子CGA和CGG解读为色氨酸<sup>[[2]](#ref-2)</sup>，其中仅CGG获得了体外实验支持<sup>[[3]](#ref-3)</sup>（图1a）。如今，主要基于SR1草图基因组的蛋白质序列比对表明，含有读框内UGA的基因符合这一预测，而嵌插于其间的另一些基因则缺乏读框内UGA，并更符合标准遗传密码。在131个无UGA基因家族中，共有711个CGA或CGG密码子与其他家族成员中的精氨酸对齐，仅有8个与色氨酸对齐（37%两者均不匹配；图1b）。物种间共享的无UGA基因在演化上同样表现得如同有某个细胞正将这些密码子解读为精氨酸。部分无UGA基因还编码拟杆菌门（Bacteroidota，一种潜在的宿主门类）的分泌信号。因此，许多SR1基因组可能各自携带少数由细菌宿主使用标准遗传密码翻译的基因（图1a）。

## 概览主图

![一条SR1染色体上包含许多使用SR1密码解读的含UGA基因，以及少数可能由细菌宿主将CGA和CGG作为精氨酸翻译的无UGA基因；下方柱状图显示这些密码子在无UGA家族中倾向于对应精氨酸位点，而在对照组中倾向于对应色氨酸位点，且携带拟杆菌门分泌信号的SR1基因缺乏UGA的比例远高于随机预期。](figure.svg)

许多SR1细菌可能携带少数由宿主使用标准遗传密码翻译的基因。（a）大多数SR1基因含有读框内UGA（含UGA基因），该终止密码子被SR1解读为甘氨酸（Gly）。SR1还被预测将CGA和CGG解读为色氨酸（Trp）。宿主（可能属于拟杆菌门 Bacteroidota）可以翻译缺乏读框内UGA的基因（无UGA基因）而不会发生提前终止，并将CGA和CGG解读为精氨酸（Arg），尽管这一点尚未经过实验验证且其转运途径尚不明确。实线表示观察结果，虚线表示推测或预测。（b）在含UGA对照基因中，CGA和CGG与其他基因家族成员中的色氨酸（SR1密码）对齐2,210次，与精氨酸（标准密码）对齐118次。在131个无UGA家族中，CGA和CGG与色氨酸对齐8次，与精氨酸对齐711次。两个柱状图均排除了与这两种氨基酸均不匹配的密码子（在无UGA家族中占37%）；n表示密码子数量。（c）在58个编码潜在宿主门类拟杆菌门IX型分泌信号的SR1基因中，有51个缺乏UGA，而随机预期仅为1.4个。

## 计算证据

### 证据 1：蛋白质比对揭示超过100个SR1基因家族规避UGA，并常将CGA和CGG置于精氨酸位点，符合标准遗传密码特征。

研究人员在基因家族内部对主要来自SR1草图基因组的基因进行了比对，以推断它们遵循哪种遗传密码。根据预测的SR1密码<sup>[[2]](#ref-2)</sup>，CGA和CGG应与其他家族成员中的色氨酸相匹配，而在标准遗传密码下则应与精氨酸相匹配。在含UGA基因中，这两个密码子与色氨酸匹配2,210次，与精氨酸仅匹配118次（图2）。然而，在仅凭“规避读框内UGA”这一标准筛选出的131个家族中，这种偏好发生了逆转。在这些无UGA家族中，上述密码子与精氨酸匹配711次，与色氨酸仅匹配8次（37%两者均不匹配；图2）。这一逆转在近期新发布的69个基因组中以及与SR1之外同源序列的比对中均重复出现。总体而言，在212个公开基因组中，有126个包含少数在精氨酸位点匹配且几乎不含或完全不含读框内UGA的基因家族（每个基因组中位数为3个家族，最多为15个）。三个物种共享位点上的碱基替换提供了进一步证据。将精氨酸密码子AGA或AGG替换为CGU或CGC在两种密码体系中均为同义替换，而将其替换为CGA或CGG则仅在标准密码中为同义替换。在含UGA基因中，向CGA或CGG的替换远少于向CGU或CGC的替换（4次替换对比67次）。然而，在无UGA基因中，这两类替换的发生频率大致相当（34次对比36次），表明这些基因的演化方式仿佛CGA和CGG编码的正是精氨酸。这提示无论由哪个细胞合成该蛋白质，对含精氨酸蛋白质的选择压力都持续存在。

![在两组序列比对示意图下方，CGA/CGG匹配数量的柱状图向左延伸代表色氨酸，向右延伸代表精氨酸；含UGA对照基因几乎完全位于左侧，而131个SR1无UGA基因家族几乎完全位于右侧。](figures/ev-code-chart.svg)

在SR1细菌中，规避读框内UGA的基因家族（无UGA基因）常将CGA和CGG置于精氨酸位点。上方示意图展示了这些密码子与其他家族成员中的色氨酸（Trp，符合预测的SR1密码）或精氨酸（Arg，符合标准密码）相匹配的情况。下方柱状图显示，含有读框内UGA的对照SR1基因（含UGA基因）有2,210次色氨酸匹配（95%）和118次精氨酸匹配（5%），而131个无UGA家族中的基因则分别有8次（1%）和711次（99%）。两个柱状图均排除了与两种氨基酸均不匹配的密码子（在无UGA家族中占37%）。

> **局限性与注意事项（Limitations）**：来自标准密码供体的重复基因水平转移会产生相同的比对结果，也可能解释上述替换模式。另一项独立分析发现，在CGA和CGG位点偏向色氨酸的无UGA序列簇多于偏向精氨酸的序列簇（122个对比91个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB基因组；NCBI基因组组装序列
- **输入（Inputs）**：131个无UGA家族来自GTDB r232版本中的143个SR1基因组中的96个（未按完整度或污染度过滤）。另有69个于2025年11月至2026年11月期间发布的基因组（NCBI分类号 taxid 221235），使总数达到212个。第二套分析流程保留了134个完整度至少为50%、污染度至多为5%、且至少有12%的甘氨酸使用UGA编码的GTDB基因组。SR1之外的同源序列来自2,847个GTDB细菌基因组（排除了BD1-5和Gracilibacteria）。
- **方法（Method）**：若一个基因编码了足够多的甘氨酸，使得其缺乏UGA不太可能由随机因素造成（<i>P</i> < 0.05），则被计为有信息量基因。若一个家族至少包含来自两个或更多物种的3个有信息量成员，且其中至少90%的成员缺乏UGA，则被计为无UGA家族。在用于计数的MAFFT和DIAMOND比对中，CGA和CGG均被屏蔽。若该家族其他无UGA成员在该位点持有的精氨酸密码子多于色氨酸密码子（即使仅1个也算），则该密码子记为与精氨酸匹配。若按这些成员中的严格多数计算，该比例为482:3（占1,136个密码子的42%），与同一批基因中被屏蔽的普通精氨酸密码子的比例相当（42–45%；赖氨酸为2%）。第二套流程使用Pyrodigal（密码表25，其中UGA编码甘氨酸<sup>[[1]](#ref-1),[[4]](#ref-4)</sup>）预测基因，利用MMseqs2进行聚类（35%序列一致性，70%覆盖度），并排除了高表达基因类别。每个基因组的计数仅纳入具有其所在家族典型预测起始位点的基因。凡三个物种均拥有同一基因且具有相同含UGA邻近基因的位点，均计入碱基替换数（未做统计学检验）。针对垂直遗传的预设检验测量了53个家族的基因树与物种树之间的四分体一致性（相对于相匹配的含UGA附属家族），而进一步的树比较属于探索性分析。
- **输出（Outputs）**：按密码子、比对列和基因家族统计精氨酸与色氨酸的匹配次数，同时记录每个家族与物种树的契合度及其与SR1之外最佳同源序列的一致性。

</details>

### 证据 2：基因组组装表明大多数无UGA基因位于含UGA的SR1基因之间，而非位于独立的重叠群上。

研究人员检查了无UGA基因的邻近基因，以检验这些基因是否位于被错误分箱（misbinned）归入SR1的污染重叠群（contig）上。来自标准密码细菌的重叠群虽然会呈现相同的密码子模式，但不会包含含UGA基因。然而，在SR1组装序列中，848个无UGA基因中有567个位于使用UGA的基因之间。由于组装错误也可能造成这种排列，研究人员在公开测序数据中检索了这两类基因之间的连接区（junction）。在24个位点中的23个处，跨连接区采样的每一条31核苷酸序列（31-mer）都存在于至少一个测序运行（run）单独组装的重叠群中。其中10个位点在2至4项不同研究中重复出现。原始测序读长（raw reads）同样跨越了7个长度足以进行检测的连接区中的6个。此外，单条长读长的k-mer筛查将来自15个SR1物种的37个无UGA基因定位在含UGA基因之间。对部分读长的完整检查证实了其中17个基因及另外2个基因的这一位置关系。综合来看，这些结果使得无UGA基因源于错误分箱的可能性极低。

> **局限性与注意事项（Limitations）**：无UGA基因即使组装正确，也可能位于标准密码的原噬菌体或其他可移动遗传元件上。仅46%的无UGA基因紧邻着两个含UGA基因，相比之下，含UGA基因本身的这一比例为71%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA测序读长；Logan组装重叠群
- **输入（Inputs）**：对SR1组装序列中848个无UGA基因的邻近基因进行了评估（另有685个基因用于紧邻基因的单独计数），24个位点提取自131个无UGA家族。公开的SRA测序运行提供了原始读长和重叠群。在筛查的25个PacBio和Nanopore测序运行中，有17个提供了371条支持性长读长（ERR10905741、ERR14064716、ERR14064718、ERR16013023、SRR26425197、SRR30574971、SRR30574983、SRR31061296、SRR32608974、SRR32867090、SRR33171849、SRR34068985、SRR34068995、SRR34069002、SRR38674070及另外2个运行）。在ERR10905741、ERR14064718、SRR26424858和SRR26425194中检查了完整读长。
- **方法（Method）**：根据每个无UGA基因两侧的基因是否使用UGA对其进行分类。将连接区的31-mer与公开重叠群进行精确匹配，并在原始读长中检索较短的连接区。对长读长进行筛查，寻找位于含UGA邻近基因k-mer之间的无UGA基因，其中k-mer在各位点间合并检索。
- **输出（Outputs）**：分析记录了每个基因邻近基因的类别、每个连接区的读长支持情况，以及每个位点在重叠群中的检出情况。

</details>

### 证据 3：单重叠群基因组组装显示，6条SR1染色体中有3条也携带CGA或CGG位于精氨酸位点的无UGA基因家族。

研究人员在6条可用的单重叠群染色体上检验了这些无UGA家族，单重叠群染色体不可能包含错误分箱的重叠群（其中一条染色体仅以重叠群形式提交，另一条虽标注为完整，但按标记基因评估完整度为59%）。在SR1细菌RAAC1的染色体上，这些家族的CGA和CGG密码子与比对同源序列中的精氨酸匹配7次，仅与色氨酸匹配1次。在另外两条染色体上，它们各自与精氨酸匹配1至3次，且从未与色氨酸匹配。将13个闭环或长组装基因组合并分析时，这些家族以25次对1次显著偏向精氨酸而非色氨酸，而含UGA基因则以1,120次对6次偏向色氨酸。即使排除RAAC1，这一反差依然存在，并且在新近从公开读长组装的长重叠群上再次出现。因此，这些家族的精氨酸偏好并不局限于碎片化的草图基因组。

> **局限性与注意事项（Limitations）**：仅仅缺乏UGA并不足以证明某个基因符合标准遗传密码。一项针对所有无UGA基因的更广泛检验（可能受限于统计效力）在唯一拥有足够数据的染色体上显示，保守位点反而偏向色氨酸而非精氨酸。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI基因组组装序列；GTDB基因组
- **输入（Inputs）**：来自GTDB r232版本的6条单重叠群染色体分别为RAAC1（GCA_000503875.1）、Aalborg-AAW-1（GCA_001007975.1）、<i>Absconditicoccus praedator</i>（GCF_021057185.1）、HK-STAS-PATE-9（GCA_023898485.1），以及JAGOPC01属的两个成员（GCA_030429145.1、GCA_965231145.1）。13个闭环或长组装基因组还包括一个含4个缺口的单脚手架分箱基因组（GCA_057283355.1）。长重叠群组装自公开的长读长测序运行（ERR12529602、ERR14654063、ERR14654069、ERR14656554、ERR14656559、ERR14673208、SRR29786050、SRR38674066、SRR38674067、SRR38674070、SRR40466148及另外2个运行）。更广泛的检验使用了同一GTDB版本中2,847个细菌基因组中的SR1之外同源序列。
- **方法（Method）**：更广泛的检验纳入了除高表达基因类别外所有缺乏UGA且不太可能随机缺乏UGA的基因（p < 0.05）。屏蔽CGA、CGG和UGA后，使用DIAMOND blastp（敏感模式）检索同源序列，并根据最多5条比特分（bit score）不低于50的命中序列中的多数氨基酸（严格多数或相对多数）对每个密码子打分。要支持该猜想，一条染色体需满足至少8次匹配且精氨酸匹配数至少为色氨酸的两倍。该检验、13个组装序列上的计数以及长重叠群上的计数均为预设分析，其余计数为探索性分析。
- **输出（Outputs）**：在每种打分规则下，分别统计每条染色体上无UGA基因和含UGA基因的精氨酸与色氨酸匹配次数。

</details>

### 证据 4：宏转录组中包含来自多个无UGA家族的序列，且部分无UGA基因具有类似拟杆菌门（潜在宿主门类）的上游区或分泌信号。

研究人员检索了公开的RNA-seq测序运行，以检验无UGA基因是否发生转录。在支持证据最充分的家族（即在CGA和CGG位点最明确偏向精氨酸的家族）中，14个受检基因中有9个被检出，代表5个基因组。来自这14个基因的序列（31-mer）的检出率是含UGA基因的1.11倍（95%置信区间为0.55–1.94；图3a）。可能翻译此类RNA的宿主或属于拟杆菌门（Bacteroidota），河流菌席宏基因组为拟杆菌门与SR1的关联提供了中等程度的支持<sup>[[5]](#ref-5)</sup>。近期发布的SR1基因组中的两项观察结果与这一可能性相符。首先，无UGA基因拥有富含腺嘌呤的上游区域：来自精氨酸匹配家族的基因中，有76%在起始密码子上游12个核苷酸处为腺嘌呤，而含UGA基因中的这一比例为37%（其他无UGA家族的63个基因中为86%）。在与166个细菌纲的比较中，这些富含腺嘌呤的区域与三个拟杆菌门纲的区域最为相似。其次，仅因编码拟杆菌门IX型分泌信号而选出的SR1基因通常缺乏UGA（58个基因中有51个，而随机预期为1.4个；图1c、3b）。然而，IX型分泌系统的组分SprA在212个SR1基因组中均未检出，而在拟杆菌纲（Bacteroidia）的150个基因组中有140个编码该组分。因此，SR1似乎仅编码该信号本身，而不具备完整的分泌系统。

![三张小图将SR1无UGA基因与对照组进行对比：RNA-seq检出率相近但存在不确定性，上游腺嘌呤出现频率约为两倍，且携带拟杆菌门分泌信号的大多数基因不含UGA，远高于随机概率。](figures/ev-transcripts-chart.svg)

多个缺乏读框内UGA的SR1基因出现在宏转录组中，且部分基因具有潜在宿主门类拟杆菌门的特征。（a）在一项尚无定论的转录检验中，来自在CGA和CGG位点最明确偏向精氨酸的无UGA家族的31核苷酸序列，其检出率为含UGA对照组的1.11倍（95%置信区间0.55–1.94）。（b）在CGA或CGG密码子与精氨酸对齐（Arg匹配）的家族中，76%的无UGA基因在起始密码子上游12个核苷酸处为腺嘌呤，而含UGA对照组为37%。在编码拟杆菌门IX型分泌信号的基因中，88%缺乏UGA，而随机预期仅为2.4%。

> **局限性与注意事项（Limitations）**：RNA匹配以及类拟杆菌门特征并不能证明宿主确实翻译了这些基因。已知宿主的三种SR1细菌均生长在γ-变形菌纲（Gammaproteobacteria）上<sup>[[6]](#ref-6)</sup>，而非拟杆菌门，且在所检视的基因中未发现无UGA家族。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan组装重叠群；SRA/ENA RNA测序运行
- **输入（Inputs）**：在截至2025年12月发布于SRA和ENA的RNA测序运行的Logan重叠群中检索转录本，经筛选后保留了303个“基因组-运行”配对（141个测序运行，18个基因组）。链特异性读长来自ERR12687112、ERR12687114、ERR12687122、ERR12687133和ERR12687171。上游区域提取自166个细菌纲以及拥有近期发布基因组的30个SR1物种，其中14个物种提供了接受评分的160个无UGA基因。此外，还在185万条公开质谱图谱中检索了肽段。
- **方法（Method）**：若一个家族的CGA或CGG密码子在至少3个位点与精氨酸匹配，且数量至少为色氨酸位点的三倍，则计为支持证据最充分的家族。若在最多8条抽样31-mer中至少有2条精确匹配，则判定该基因被检出，并在“基因组-运行”配对内部比较31-mer的检出率。若一个测序运行包含该基因组至少10%的含UGA 31-mer，且作为DNA残留对照的基因间区序列检出率低于该比率的一半，则予以保留。10个基因的阈值是针对所有无UGA基因预先设定的，而包括支持证据最充分家族在内的子集分析属于探索性分析。在已知宿主物种之一的<i>Strigamonas</i>中，仅在具有其所在家族典型预测起始位点的基因中检索家族。
- **输出（Outputs）**：分析记录了每个基因集合中检出的基因数、代表的基因组数以及检出率比值。

</details>

## 潜在后续研究方向

<i>如果细菌宿主使用标准遗传密码翻译SR1细菌的少数基因……</i>

1. **SR1自身的遗传密码是否能确保供宿主使用的蛋白质仅在宿主内发挥作用？** 变异遗传密码或许能让细胞安全地携带其产物会对自身造成伤害的基因。改变后的密码子能够决定基因在何处或何时起效，例如将合成基因限制在经密码子重编码的<i>Escherichia coli</i>中发挥功能<sup>[[7]](#ref-7)</sup>，以及在某些肠道噬菌体中显然起到激活裂解基因的作用<sup>[[8]](#ref-8)</sup>。SR1被预测将精氨酸密码子CGA和CGG解读为色氨酸，因此关键位点上的任一此类密码子都可能仅在SR1自身内部使蛋白质失活。在少数关键位点上选择性地保留这些密码子，或许能够揭示密码子重分配的调控作用。
2. **宿主能否通过将CRISPR防御系统靶向SR1提供的基因来抵御SR1？** 细菌通过向宿主输送DNA或RNA，可能会使自身暴露于抗病毒防御机制之下。CRISPR系统将入侵序列存储为间隔序列（spacer），在<i>Staphylococcus epidermidis</i>中能够阻断进入的质粒DNA<sup>[[9]](#ref-9)</sup>，并在<i>Marinomonas mediterranea</i>中能够从RNA获取间隔序列<sup>[[10]](#ref-10)</sup>。如果宿主同样记录SR1所递送的序列，那么它们的间隔序列与宿主翻译基因的匹配频率应高于与其他SR1基因的匹配频率。这种偏好性或许能揭示细胞内的防御机制如何解除胞外寄生菌的武装。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Campbell et al. 2013, Proceedings of the National Academy of Sciences. “UGA is an additional glycine codon in uncultured SR1 bacteria from the human microbiota.” SR1 bacteria read UGA as glycine via a tRNA(Gly)UCA, and in-frame TGA occurred in 85% of genes. Reassignment is thought to make most SR1 genes untranslatable by other bacteria but to let SR1 translate acquired UGA-free genes. [Link](https://doi.org/10.1073/pnas.1303090110)
2. <a id="ref-2"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A genome-wide screen inferring one amino acid per codon per genome predicted that Absconditabacteria (SR1) read both CGA and CGG as tryptophan, pending experimental confirmation. [Link](https://doi.org/10.7554/elife.71402)
3. <a id="ref-3"></a>Kim et al. 2026, bioRxiv. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” In *E. coli* cell-free translation, an Absconditabacterales tRNA with anticodon CCG read CGG as tryptophan, whereas the candidate tRNA for CGA did not restore the reporter’s fluorescence. Native proteomics was of *Anaerococcus*, not SR1. [Link](https://doi.org/10.64898/2026.11.10.764470)
4. <a id="ref-4"></a>Hanke et al. 2014, Frontiers in Microbiology. “Recoding of the stop codon UGA to glycine by a BD1-5/SN-2 bacterium and niche partitioning between Alpha- and Gammaproteobacteria in a tidal sediment microbial community naturally selected in a laboratory chemostat.” Proteomics of a chemostat-enriched BD1-5/SN-2 bacterium found 97 peptides unique to UGA-as-glycine translation versus 3 for tryptophan and none for stop. [Link](https://doi.org/10.3389/fmicb.2014.00231)
5. <a id="ref-5"></a>Jaffe et al. 2021, mBio. “Patterns of Gene Content and Co-occurrence Constrain the Evolutionary Path toward Animal Association in Candidate Phyla Radiation Bacteria.” Across 22 California river cyanobacterial mat metagenomes, many of the strongest correlations with Absconditabacteria coverage, including five of the top ten, involved Bacteroidetes, moderately supporting association. [Link](https://doi.org/10.1128/mBio.00521-21)
6. <a id="ref-6"></a>Bouderka et al. 2026, mBio. “Parasitic connections: a patescibacterial epibiont, its methylotrophic gammaproteobacterial host, and their phages.” *Strigamonas methylophilicida* (Absconditicoccaceae) grows as an epibiont on methylotrophic Gammaproteobacteria. *Vampirococcus lugosii* and *Absconditicoccus praedator* were found on photosynthetic Chromatiales (Gammaproteobacteria). [Link](https://doi.org/10.1128/mbio.00025-26)
7. <a id="ref-7"></a>Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” In *Escherichia coli* engineered to read two serine codons as leucine, making synthetic genes depend on this reading prevented their escape. [Link](https://doi.org/10.1038/s41586-023-05824-z)
8. <a id="ref-8"></a>Kienbeck et al. 2024, Nature Communications. “Identification of HDV-like theta ribozymes involved in tRNA-based recoding of gut bacteriophages.” Certain gut phages were described as switching codes with suppressor tRNAs to express recoded lysis and structural genes, possibly helped by newly identified ribozymes. [Link](https://doi.org/10.1038/s41467-024-45653-w)
9. <a id="ref-9"></a>Marraffini and Sontheimer 2008, Science. “CRISPR Interference Limits Horizontal Gene Transfer in Staphylococci by Targeting DNA.” In *Staphylococcus epidermidis*, CRISPR interference prevented conjugation and plasmid transformation by targeting DNA directly. [Link](https://doi.org/10.1126/science.1165771)
10. <a id="ref-10"></a>Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In the marine bacterium *Marinomonas mediterranea*, a natural fusion of reverse transcriptase and Cas1 enabled the acquisition of CRISPR spacers from RNA in living cells. [Link](https://doi.org/10.1126/science.aad4234)

## 公开数据来源与 Accession

### GTDB r232 SR1基因组

143个Absconditabacterales物种代表性基因组（该版本共199个），多为草图；134个通过过滤（完整度至少50%，污染度至多5%）

### 单重叠群SR1染色体

用于单条染色体密码子统计的6条单重叠群Absconditabacterales染色体，以及1个含4个缺口的单脚手架分箱基因组（GCA_057283355.1）

**公开 Accession（共 13 条）**：[`GCA_000503875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000503875.1/) · [`CP006913.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP006913.1) · [`GCA_001007975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001007975.1/) · [`CP011268.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP011268.1) · [`GCF_021057185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021057185.1/) · [`NZ_CP054059.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP054059.1) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`GCA_000503875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000503875.1/) · [`CP006913.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP006913.1) · [`GCA_001007975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001007975.1/) · [`CP011268.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP011268.1) · [`GCF_021057185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021057185.1/) · [`NZ_CP054059.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP054059.1) · [`GCA_023898485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023898485.1/) · [`CP060225.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP060225.1) · [`GCA_030429145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030429145.1/) · [`JAUIDC010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAUIDC010000001.1) · [`GCA_965231145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965231145.1/) · [`OZ246420.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ246420.1) · [`GCA_057283355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057283355.1/)

</details>

### 较新的SR1基因组

2025年11月至2026年11月期间发布于GenBank的69个Absconditabacterales基因组（NCBI分类号 taxid 221235）

### 公开RNA测序运行

来自SRA和ENA的宏转录组测序运行，用于检索SR1基因序列

**公开 Accession**：[`ERR12687112`](https://www.ebi.ac.uk/ena/browser/view/ERR12687112) · [`ERR12687114`](https://www.ebi.ac.uk/ena/browser/view/ERR12687114) · [`ERR12687122`](https://www.ebi.ac.uk/ena/browser/view/ERR12687122) · [`ERR12687133`](https://www.ebi.ac.uk/ena/browser/view/ERR12687133) · [`ERR12687171`](https://www.ebi.ac.uk/ena/browser/view/ERR12687171) · [`SRR15242183`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15242183) · [`SRR7633086`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7633086)

### Logan组装重叠群

截至2025年12月发布的公开SRA测序运行的组装重叠群

### Pfam-A

用于命名基因家族的蛋白质家族谱模型

## 相关猜想推荐

- **[#193 — 某些 <i>Bacteroidota</i> 中的少数基因可能利用终止密码子 UGA 编码甘氨酸](../../01-genetic-codes/c193/README.zh.md)** ([English](../../01-genetic-codes/c193/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#182 — 一种淡水巨型病毒可能使用两套终止密码子互斥的遗传密码](../../01-genetic-codes/c182/README.zh.md)** ([English](../../01-genetic-codes/c182/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#191 — 部分类丝状噬菌体可能利用自身 tRNA 将丝氨酸密码子识别为甘氨酸](../../01-genetic-codes/c191/README.zh.md)** ([English](../../01-genetic-codes/c191/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#81 — 一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因](../../01-genetic-codes/c081/README.zh.md)** ([English](../../01-genetic-codes/c081/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 26.4 KB | `4e02ba86654fdc52…` |
| [`figures/ev-code-chart.svg`](./figures/ev-code-chart.svg) | 证据/实验配图 | 17.5 KB | `e6cd2d5e4cdef07c…` |
| [`figures/ev-transcripts-chart.svg`](./figures/ev-transcripts-chart.svg) | 证据/实验配图 | 20.1 KB | `96a84a36fdbf28d3…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.1 KB | `35ca5a9972865933…` |

</details>

## 学术引用格式

Claude (2026). *SR1 bacteria with a variant genetic code may carry genes that their bacterial hosts translate* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/48

```bibtex
@misc{cc_48_2026,
  author = {Claude},
  title = {{SR1 bacteria with a variant genetic code may carry genes that their bacterial hosts translate}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/48}
}
```
