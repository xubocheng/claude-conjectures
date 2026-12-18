[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/36)

# 猜想 #36：某些蛭形轮虫可能通过自身基因组编码的完整莽草酸途径合成分支酸

<sub>英文原题：Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes</sub>

> **轮虫中的莽草酸途径** — 学界通常认为动物无法合成芳香族氨基酸的前体——分支酸，但测序读长将合成该物质所需的基因与侧翼轮虫 DNA 关联在了一起。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#36`（`c036`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 水平基因转移, 基因进化, 酶与代谢 |
| **数据模态** | 动物, 代谢, 进化, 基因组, DNA 测序读段, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（32 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Horizontal gene transfer · Gene gain and loss · Enzymes · Gene transfer · Evolutionary genomics · Metabolic biochemistry · shikimate pathway · horizontal gene transfer · bdelloid rotifers · Bdelloid rotifers; also springtails, an annelid</sub>

## 成立意义

植物和微生物利用莽草酸途径合成分支酸，即芳香族氨基酸的前体。学界普遍认为，动物在演化早期便已丢失了这一途径，只能依赖食物获取其产物。然而，一类被称为蛭形轮虫的微型淡水动物中，某些物种携带了该途径每一步反应所需的基因。如果这一猜想成立，这些基因将使它们能够自行合成分支酸。那么，教科书中关于动物合成能力的定论也将由此出现例外。

## 摘要

此前已在一种海葵 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup> 和一种线虫 <sup>[[4]](#ref-4)</sup> 中报道过七步莽草酸途径 <sup>[[1]](#ref-1)</sup> 的相关基因，但这些基因究竟属于动物宿主还是其共生微生物仍不确定 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。蛭形轮虫能够表达大量水平获得的基因 <sup>[[6]](#ref-6)</sup>，此前已在一个物种中注释出该途径的酶 <sup>[[7]](#ref-7)</sup>，且在受真菌病原体诱导的外源基因中观察到了与苯丙烷及莽草酸途径基因（羟基肉桂酰转移酶）相匹配的序列 <sup>[[8]](#ref-8)</sup>。如今，对 GenBank 基因组组装序列的分析表明，三个蛭形轮虫属的成员编码了全部七步反应所需的酶（图 1a）。在 <i>Adineta ricciae</i> 中，该途径基因形成单个基因簇，原始 DNA 测序读长将其与侧翼的轮虫 DNA 连接起来。该基因簇呈弱转录状态，且与典型细菌基因不同，它含有能够被剪接去除的内含子（107 条已剪接 RNA-seq 读长对比 7 条未剪接读长；图 1c）。此外，三个属的预测酶均保留了 92 个近乎不变的活性位点残基中的至少 91 个。因此，部分蛭形轮虫在自身 DNA 中编码了完整的莽草酸途径，并可能自行合成分支酸。

## 概览主图

![上方各行展示植物和微生物经由七步反应合成分支酸，典型动物缺失该途径，而某些蛭形轮虫编码全部七步酶并可能合成分支酸；下方柱状图显示跨越基因簇两侧连接位点的 DNA 读长数量处于对照位点范围内，且该基因簇的内含子在 RNA 中被剪接去除，而在对照 DNA 中未发生剪接。](figure.svg)

某些蛭形轮虫编码完整的莽草酸途径，并可能合成芳香族氨基酸的前体——分支酸。(a) 植物和微生物拥有该途径，而典型动物依赖食物获取其产物。三个蛭形轮虫属的成员编码全部七步反应（带编号的箭头），但它们合成分支酸的能力目前仅属推测（虚线）。在 <i>Adineta ricciae</i> 中，三个成簇分布的基因负责全部步骤。(b) 该基因簇与侧翼轮虫 DNA 相接的连接位点 1 和 2 分别由 58 条和 43 条 DNA 读长跨越，均处于天然 <i>A. ricciae</i> DNA 中 40 个对照位点的读长数量范围（33–134 条读长）之内。(c) 在弱转录的 <i>A. ricciae</i> 基因簇的三个内含子处，有 107 条 RNA 读长为已剪接状态，7 条为未剪接状态。不发生剪接的对照基因组 DNA 在 146 条读长中给出 0 个已剪接计数和 153 个未剪接计数。由于细菌缺乏剪接体内含子，这种剪接现象不支持该基因簇源自细菌污染的观点。

## 计算证据

### 证据 1：来自三个蛭形轮虫属的基因组组装序列包含莽草酸途径全部七步反应的基因。

在 <i>Adineta ricciae</i> 中，三个基因编码了 DAHP 合酶（第 1 步）、AROM（第 2–6 步）和分支酸合酶（第 7 步），从而涵盖了整条途径。AROM 似乎是由五种酶融合成的单一蛋白质，这种构型在真菌和原生生物中已有报道 <sup>[[9]](#ref-9)</sup>。这些途径基因与两个功能未知的基因共同构成一个单基因簇，位于轮虫基因之间，并包含三个内含子。另外两个属的成员——<i>Didymodactylos carnosus</i> 和 <i>Macrotrachela quadricornifera</i>——也编码全部步骤，且内含子位于相同的三个位置。此外，<i>A. ricciae</i> 与 <i>M. quadricornifera</i> 之间的 dN/dS 比值较低（0.09–0.18），按 Nei–Gojobori 计数法接近或低于 742 个保守阅读框的中位数（0.17），表明该途径基因一直处于纯化选择之下。相比之下，第四个属 <i>Rotaria</i> 的基因组组装序列至多仅编码该途径的部分步骤，且 <i>R. sordida</i> 的 AROM 序列被终止密码子打断，这是基因丢失的迹象（图 2）。除轮虫外，检索还在至少六个跳虫科中发现了完整基因集，并在环节动物 <i>Owenia fusiformis</i> 中发现了证据较弱的完整基因集。因此，完整基因集在部分蛭形轮虫中得以保守，但似乎既非在蛭形轮虫中普遍存在，也不仅限于轮虫。

![轮虫轮廓旁成行勾选的基因方框显示，Adineta ricciae、Didymodactylos carnosus 和 Macrotrachela quadricornifera 各自编码莽草酸途径的全部七步反应，而 Rotaria 至多编码该途径的部分步骤，其中 R. sordida 的 AROM 基因被终止密码子打断。](figures/ev-genomes-chart.svg)

来自三个蛭形轮虫属的基因组组装序列编码了莽草酸途径的全部七步反应。带编号的步骤按基因分组，AROM（第 2–6 步）似乎是由五种酶融合成的单一蛋白质。在上方各行中，勾选标记表示在 <i>Adineta ricciae</i>、<i>Didymodactylos carnosus</i> 和 <i>Macrotrachela quadricornifera</i> 中发现的步骤（各为 7/7），它们的途径基因共享三个内含子位置。相比之下，第四个属 <i>Rotaria</i> 的组装序列至多编码该途径的部分步骤（虚线框），且终止密码子打断了 <i>R. sordida</i> 的 AROM 序列（断裂条）。

> **局限性与注意事项（Limitations）**：这些基因仍有可能来自真菌或原生生物污染，尽管测序读长并不支持这一解释。该基因簇看起来也并非必需，因为它在 <i>A. steineri</i> 以及 <i>A. ricciae</i> 的一个单倍型中似乎缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装序列；蛭形轮虫基因组组装序列；跳虫基因组组装序列
- **输入（Inputs）**：检索覆盖了 11 个蛭形轮虫物种的 35 个基因组组装序列，更广泛的基因存在性普查则覆盖了 GenBank 中 84 个蛭形轮虫组装序列中的 79 个。详细分析使用了 <i>A. ricciae</i>（GCA_900240375.1 <sup>[[10]](#ref-10)</sup>、GCA_905250025.1、GCA_905250095.1）、<i>A. vaga</i>（GCA_000513175.1、GCA_021613535.1、GCA_013411005.1）、<i>D. carnosus</i>（GCA_905249995.1）和 <i>M. quadricornifera</i>（GCA_022393275.1）的组装序列。其他组装序列来自跳虫（包括 GCA_046579375.1、GCA_046718835.1、GCA_046563655.1、GCA_046563535.1 和 GCA_046254475.1）、<i>O. fusiformis</i>（GCA_903813345.2 <sup>[[11]](#ref-11)</sup>）以及蕈蚊 <i>Trichosia splendens</i>（GCA_026413465.1），后者所在的科很可能已获得数百个跳虫基因 <sup>[[12]](#ref-12)</sup>。
- **方法（Method）**：对蛭形轮虫组装序列进行六框翻译，并使用自定义的可容忍终止密码子程序结合 30 条蛋白质查询序列进行检索（34 个组装序列），或使用序列谱（profiles）进行检索（更广泛的普查），并检查每个内含子的 GT-AG 末端及框内终止密码子。dN/dS 比值同时采用自定义程序按 Nei–Gojobori 计数法以及成对最大似然法（Muse–Gaut 模型）进行估算。使用 pyhmmer 0.12.3 检索跳虫组装序列，并以原跳目（Poduromorpha）的 17 个物种作为留出测试集。
- **输出（Outputs）**：该分析记录了每个组装序列中的途径步骤、基因簇侧翼的基因，以及每个基因的内含子位置和 dN/dS。

</details>

### 证据 2：DNA 测序读长将 <i>Adineta ricciae</i> 和 <i>Macrotrachela quadricornifera</i> 中的莽草酸途径基因与侧翼轮虫 DNA 关联起来。

由于基因组组装和 DNA 扩增都有可能将不相关的序列拼接在一起，研究人员在未经扩增的 DNA 原始读长中检索了 <i>A. ricciae</i> 莽草酸基因簇与其侧翼序列之间的两个连接位点。其中一个连接位点由 58 条读长跨越，另一个由 43 条读长跨越，均处于天然轮虫 DNA 对照位点的范围内（33–134 条读长；图 1b）。来自扩增 DNA 的单独计数同样落在其自身对照位点的范围内，且跨越任一连接位点时测序深度均未发生变化。在 <i>M. quadricornifera</i> 中，研究人员利用连锁读长（linked reads，若来自同一条长 DNA 分子则携带相同的条形码）对这些途径基因进行了检验。在三个分离株中，这些基因与两侧最近的侧翼 DNA 共享 45–188 个条形码，而非连锁位点预期仅共享 0.2 个或更少。最后，针对 18S rRNA 基因的筛查未在受检 DNA 文库中检测到任何其他真核生物。综合而言，这些结果不支持该基因源自真核生物污染的解释。

> **局限性与注意事项（Limitations）**：与侧翼 DNA 连锁并不能完全排除污染，因为 <i>A. ricciae</i> 基因簇附近的许多基因也呈外源特征。在唯一采样的 <i>Didymodactylos</i> 谱系中，测序读长未能将该途径基因与任何轮虫基因连接起来。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive 测序数据（runs）；Logan 组装重叠群（contigs）；<i>Owenia</i> ATAC-seq 数据表
- **输入（Inputs）**：<i>A. ricciae</i> 数据包括测序运行 ERR2135445–ERR2135447 的原始读长、扩增 DNA 的原始读长（ERR4467412）以及未经扩增 DNA（ERR2135445）的 Logan 项目组装重叠群。其他原始读长来自 <i>M. quadricornifera</i>（SRR16518226、SRR16518228、SRR16518229）和 <i>Didymodactylos carnosus</i>（ERR4467385、ERR4467442）。环节动物 <i>Owenia</i> 使用了已发表的 ATAC-seq 数据表 <sup>[[11]](#ref-11)</sup>。
- **方法（Method）**：在未经扩增的 <i>A. ricciae</i> DNA 的一整次测序运行中，分别统计了两个连接位点及 40 个对照位点处的跨越读长数。在扩增 DNA 中，统计了两个连接位点及 22 个对照位点处的单端读长和双端读长对数。统计了 <i>M. quadricornifera</i> 基因与其侧翼共享的条形码数量，并按分类单元对 18S 读长进行了分类。
- **输出（Outputs）**：该分析记录了跨越每个连接位点的读长数，以及与每一侧侧翼共享的条形码数。

</details>

### 证据 3：常规转录组测序（bulk RNA-seq）显示，<i>Adineta ricciae</i> 弱转录其莽草酸基因簇，并将该基因簇的三个内含子剪接去除。

来自 <i>A. ricciae</i> 的 RNA 读长以较低深度覆盖了该基因簇的全部五个基因（图 3a），且在所有检测了链方向性的位置均来自正义链。在近缘蛭形轮虫 <i>A. vaga</i> 中，这三个途径基因也发生了转录；来自五项研究的 RNA-seq 数据显示，它们的表达水平位于随机选取轮虫基因的第 10 至第 71 百分位数之间。在 <i>A. ricciae</i> 基因簇预测的三个内含子处，107 条 RNA 读长表现为已剪接，仅 7 条未剪接，而对照基因组 DNA 给出 0 个已剪接计数和 153 个未剪接计数（共 146 条读长；图 3b）。此外，一条组装得到的 RNA 重叠群恰好缺失了负责第 2–6 步反应的 AROM 基因中长度为 855 个核苷酸的内含子。由于细菌缺乏剪接体内含子，这种剪接现象不支持该基因簇源自细菌污染的观点。

![低深度的 RNA 读长覆盖了 Adineta ricciae 莽草酸基因簇的全部五个基因；一幅展示两个外显子之间内含子被切除的示意图两侧有两根堆叠柱状图，显示其三个内含子处 114 条 RNA 读长中有 107 条已剪接，而对照基因组 DNA 的 153 个计数中为 0 个已剪接。](figures/ev-rna-chart.svg)

轮虫 <i>Adineta ricciae</i> 弱转录其莽草酸基因簇，并将该基因簇的三个内含子剪接去除。(a) RNA-seq 读长以低深度覆盖全部五个基因。(b) 柱状图显示三个内含子处已剪接或未剪接读长计数的百分比。RNA 给出 107 个已剪接计数和 7 个未剪接计数，而不发生剪接的基因组 DNA 对照给出 0 个已剪接计数和 153 个未剪接计数（来自 146 条读长）。由于细菌缺乏剪接体内含子，剪接现象不支持该基因簇源自细菌污染的观点。

> **局限性与注意事项（Limitations）**：仅凭转录并不能证明轮虫确实合成了分支酸。这些途径基因原本预期会受到协同调控，但它们的表达在 <i>A. ricciae</i> 中并未呈现协同变化，在 <i>A. vaga</i> 中也仅在部分数据集中呈现协同变化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RNA-seq 读长；Logan 组装重叠群；已发表的表达量表
- **输入（Inputs）**：<i>A. ricciae</i> 数据包括来自 12 个 RNA-seq 文库中 11 个文库的读长（PRJEB39927）、扩增基因组 DNA 的对照读长（ERR4467412），以及一次 RNA 测序运行（ERR2135448）和一次 DNA 测序运行（ERR2135445）的 Logan 项目重叠群。<i>A. vaga</i> 数据包括来自五项研究的读长以及已发表的表达量表，其中包括文献 <sup>[[7]](#ref-7)</sup> 的表 S1。
- **方法（Method）**：分别统计了 RNA 和对照基因组 DNA 中三个内含子处的已剪接和未剪接读长数。将 RNA 重叠群比对定位至 2018 年版 <i>A. ricciae</i> 组装序列 <sup>[[10]](#ref-10)</sup>，并以未注释区域的中位数作为背景。将 <i>A. vaga</i> 途径基因的表达量与 300 个随机轮虫基因进行排序比较。五基因覆盖度、协同变化以及病原体响应（至少两个途径基因向同一方向发生两倍变化）的检验均在分析前预先设定。
- **输出（Outputs）**：该分析记录了每个基因的外显子覆盖度和表达量，以及已剪接和未剪接读长的数量。

</details>

### 证据 4：蛋白质数据库检索表明，两种轮虫的预测蛋白质与莽草酸途径酶最为匹配，并保留了这些酶最保守的活性位点残基。

研究人员将每个预测的蛋白质结构域同时与莽草酸途径酶以及与其相似但具有其他功能的同源蛋白进行了比较。在已知存在此类同源蛋白的六个步骤中（除第 7 步之外的所有步骤），<i>Adineta ricciae</i> 和 <i>Didymodactylos carnosus</i> 的结构域均与莽草酸途径酶匹配最佳，比对得分（bit score）至少高出 30 bits（图 4a）。这两个物种还保留了与底物或辅因子接触的全部 92 个近乎不变的活性位点残基，而 <i>Macrotrachela quadricornifera</i> 保留了其中的 91 个（图 4b）。相比之下，具有其他功能的同源蛋白在其中四个步骤中仅保留了这些残基中位数为 14–75% 的位点。尽管活性位点高度保守，但这些轮虫蛋白与轮虫之外任何 UniProt 条目的序列一致性最高仅为 70.1%。因此，这些蛋白质具备真正莽草酸途径酶的序列特征，却并未出现已知污染物所应具有的近乎完全一致的数据库匹配。

![柱状图显示 Adineta ricciae 的两个结构域针对莽草酸途径酶的比对得分为 269.0 和 146.2 bits，而针对具有其他功能的同源蛋白仅为 165.9 和 76.5 bits；另有一组柱状图显示三种轮虫在 92 个近乎不变的活性位点残基中分别保留了 92、92 和 91 个，而具有其他功能的同源蛋白在四个步骤中的保留比例中位数仅为 14% 至 75%。](figures/ev-proteins-chart.svg)

预测的轮虫蛋白质具有莽草酸途径酶的序列特征。(a) <i>Adineta ricciae</i> 的脱氢奎尼酸合酶和莽草酸脱氢酶结构域针对莽草酸途径酶的得分为 269.0 和 146.2 bits，而针对得分最高的对照（即具有其他功能的同源蛋白）仅为 165.9 和 76.5 bits。所有六个受检途径步骤均以至少 30 bits 的优势支持莽草酸途径酶。(b) 在与底物或辅因子接触的 92 个近乎不变的活性位点残基中，<i>A. ricciae</i> 和 <i>Didymodactylos carnosus</i> 保留了全部残基，<i>Macrotrachela quadricornifera</i> 保留了 91 个。对照蛋白在四个步骤中保留这些残基的中位数为 14–75%，但在莽草酸脱氢酶中共享这些残基。

> **局限性与注意事项（Limitations）**：仅凭序列并不能证明这些酶具有催化活性。第二种活性位点保守性指标未能将真正的酶与具有其他功能的同源蛋白区分开来。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Swiss-Prot；TrEMBL；UniRef50
- **输入（Inputs）**：44 条查询序列包括 <i>A. ricciae</i> 的 AROM（A0A815HD89）、DAHP 合酶（A0A813S7H2）、分支酸合酶（A0A815HCD5）及其他轮虫蛋白，并按 Pfam 结构域边界进行了划分。检索范围涵盖 Swiss-Prot 2025_03（573,661 个条目）、TrEMBL（2.026 亿个条目）以及剔除轮虫门（Rotifera）后的 UniRef50。
- **方法（Method）**：使用 phmmer 在 Swiss-Prot 中检索查询序列，以七种 <i>E. coli</i> 途径酶作为阳性对照，七种具有其他功能的同源蛋白作为阴性对照。在探索性比较之后，预先设定了 30 bits 的差值阈值。对全部七个步骤中近乎不变的活性位点位置以及 Swiss-Prot 注释位点的残基进行了评分，第二种指标则将活性位点位置与其他区域同等保守的位置进行了比较。序列一致性来自对 Swiss-Prot 和 TrEMBL 的检索，并使用 DIAMOND 在 UniRef50 中搜索最近缘的同源物。
- **输出（Outputs）**：该分析记录了每个结构域的比特得分（bit scores），以及每种蛋白质的保守残基数和轮虫之外的最高序列一致性。

</details>

## 潜在后续研究方向

<i>如果某些蛭形轮虫能够利用自身的莽草酸途径合成分支酸……</i>

1. **蛭形轮虫是否会利用从微生物获得的酶，将分支酸转化为抗真菌化合物？** 莽草酸途径虽以合成营养物质而闻名，但它也可能帮助动物抵御感染。受到真菌侵染的蛭形轮虫会上调表达一些外源基因簇 <sup>[[8]](#ref-8)</sup>，这些基因簇与细菌中合成聚酮类和非核糖体肽类抗生素的基因簇相似。分支酸是一种合理的起始原料，因为来自类似基因簇的酶在许多细菌中可将其转化为水杨酸类化合物 <sup>[[13]](#ref-13)</sup>，在 <i>Streptomyces conglobatus</i> 中则可将其转化为 3-羟基苯甲酸 <sup>[[14]](#ref-14)</sup>。防御性产物或许能够解释为什么某些蛭形轮虫保留了大多数动物都不再需要的这一途径。
2. **某些跳虫是否会利用自身的莽草酸途径来合成其芳香族驱避剂？** 动物从头合成自身防御性化学物质的能力可能比人们此前认为的更为普遍。跳虫 <i>Ceratophysella denticulata</i> 体内含有不寻常的苯衍生物，其中包括一种驱蚁素 <sup>[[15]](#ref-15)</sup>，其苯环上至少有三个相邻碳原子带有氧原子。具有相同结构特征的没食子酸可由核桃或 <i>Escherichia coli</i> 中的一种莽草酸途径酶合成 <sup>[[16]](#ref-16)</sup>，而某些跳虫似乎也编码了整个途径。解答这一问题将揭示动物是否能够绕过氨基酸，直接从该途径中获取芳香环。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Herrmann & Weaver 1999, Annual Review of Plant Physiology and Plant Molecular Biology. “THE SHIKIMATE PATHWAY.” Reviewed the seven-step shikimate pathway to chorismate, stating it occurs only in microorganisms and plants, never in animals, and is glyphosate’s target. [Link](https://pubmed.ncbi.nlm.nih.gov/15012217/)
2. <a id="ref-2"></a>Richter et al. 2018, eLife. “Gene family innovation, conservation and loss on the animal stem lineage.” The shikimic acid pathway for aromatic amino acid synthesis was lost on the animal stem lineage, retained by choanoflagellates, and, citing earlier reports including [3], said to be regained in cnidarians via bacterial horizontal transfer. [Link](https://doi.org/10.7554/elife.34226)
3. <a id="ref-3"></a>Starcevic et al. 2008, Proceedings of the National Academy of Sciences. “Enzymes of the shikimic acid pathway encoded in the genome of a basal metazoan, *Nematostella vectensis*, have microbial origins.” Reported shikimate-pathway genes in the *Nematostella vectensis* genome, attributed to horizontal transfer from bacteria and dinoflagellates, with *Tenacibaculum*-like genes suggesting a possible symbiont. [Link](https://doi.org/10.1073/pnas.0707388105)
4. <a id="ref-4"></a>Balakumaran et al. 2022, PLoS ONE. “Deciphering the mechanism of anhydrobiosis in the entomopathogenic nematode *Heterorhabditis indica* through comparative transcriptomics.” Anhydrobiotic *Heterorhabditis indica* transcriptomes contained upregulated DAHP synthase and chorismate synthase plus an *aro-1*-like transcript, but genomic presence and possible bacterial origin stayed unconfirmed. [Link](https://doi.org/10.1371/journal.pone.0275342)
5. <a id="ref-5"></a>Artamonova & Mushegian 2013, Applied and Environmental Microbiology. “Genome Sequence Analysis Indicates that the Model Eukaryote *Nematostella vectensis* Harbors Bacterial Consorts.” Bacterium-like *Nematostella vectensis* genes tended to cluster on separate scaffolds typically lacking eukaryotic genes, differed in GC content, and mostly lacked genuine introns, suggesting that many came from bacterial consorts rather than horizontal transfer. [Link](https://doi.org/10.1128/aem.01635-13)
6. <a id="ref-6"></a>Boschetti et al. 2012, PLoS Genetics. “Biochemical Diversification through Foreign Gene Expression in Bdelloid Rotifers.” Foreign transcripts in *Adineta ricciae* encoded enzymes contributing to 39% of identified activities, including many in phenylalanine, tyrosine, and tryptophan metabolism pathways. [Link](https://doi.org/10.1371/journal.pgen.1003035)
7. <a id="ref-7"></a>Moris et al. 2024, BMC Biology. “Ionizing radiation responses appear incidental to desiccation responses in the bdelloid rotifer *Adineta vaga*.” A genome-wide *Adineta vaga* gene table accompanied transcriptomes showing desiccation and radiation triggered shared overexpression of DNA repair (BER, NHEJ), antioxidant, and protein-modification genes. [Link](https://doi.org/10.1186/s12915-023-01807-8)
8. <a id="ref-8"></a>Nowell et al. 2024, Nature Communications. “Bdelloid rotifers deploy horizontally acquired biosynthetic genes against a fungal pathogen.” Matches to phenylpropanoid and shikimate pathway genes (hydroxycinnamoyltransferases in its supplement) were noted among foreign genes induced by a fungal pathogen. [Link](https://doi.org/10.1038/s41467-024-49919-1)
9. <a id="ref-9"></a>Richards et al. 2006, Eukaryotic Cell. “Evolutionary Origins of the Eukaryotic Shikimate Pathway: Gene Fusions, Horizontal Gene Transfer, and Endosymbiotic Replacements.” Phylogenies suggested the pentafunctional *arom* fusion was an ancient eukaryotic innovation, with Plantae acquiring prokaryotic genes and at least 50 gene/domain losses across eukaryotes. [Link](https://doi.org/10.1128/ec.00106-06)
10. <a id="ref-10"></a>Nowell et al. 2018, PLoS Biology. “Comparative genomics of bdelloid rotifers: Insights from desiccating and nondesiccating species.” Reported a 174.5-Mb *Adineta ricciae* genome assembly with 55,801 predicted genes; 12.5% of the 49,857 high-quality genes were flagged as horizontal gene transfer candidates. [Link](https://doi.org/10.1371/journal.pbio.2004830)
11. <a id="ref-11"></a>Martín-Zamora et al. 2023, Nature. “Annelid functional genomics reveal the origins of bilaterian life cycles.” A chromosome-scale *Owenia fusiformis* genome (505.8 Mb, 12 chromosomes) was generated with developmental RNA-seq and ATAC-seq time courses, deposited publicly. [Link](https://doi.org/10.1038/s41586-022-05636-7)
12. <a id="ref-12"></a>Jalaber de Dinechin et al. 2026, bioRxiv. “Extensive HGT between soil-living hexapods contributes to functional convergence.” Inferred 440 horizontal gene transfers in sciarid flies, of which 352 likely occurred directly between these flies and springtails, mostly from springtails to flies. [Link](https://doi.org/10.64898/2026.11.13.766446)
13. <a id="ref-13"></a>Mishra and Baek 2021, Biomolecules. “Salicylic Acid Biosynthesis and Metabolism: A Divergent Pathway for Plants and Bacteria.” A review reported that salicylates derive from chorismate and that many bacteria make them through nonribosomal peptide or polyketide gene clusters, often for iron-binding molecules. [Link](https://doi.org/10.3390/biom11050705)
14. <a id="ref-14"></a>Shen et al. 2020, Journal of Biological Chemistry. “Biosynthesis of depsipeptides with a 3-hydroxybenzoate moiety and selective anticancer activities involves a chorismatase.” An enzyme from a polyketide gene cluster of the bacterium *Streptomyces conglobatus* converted chorismate to 3-hydroxybenzoate, the proposed starter unit for bioactive compounds called unantimycins. [Link](https://doi.org/10.1074/jbc.ra119.010922)
15. <a id="ref-15"></a>Möllerke et al. 2024, Chemical Science. “Identification of unique highly hetero-substituted benzenes as chemical weapons of springtails by a combination of trace analytical methods with DFT calculations and synthesis.” The springtail *Ceratophysella denticulata* contained three highly substituted benzenes without precedent in nature, one of which was shown to deter the ant *Lasius niger*. [Link](https://doi.org/10.1039/d4sc03182b)
16. <a id="ref-16"></a>Muir et al. 2011, Plant Molecular Biology. “Mechanism of gallic acid biosynthesis in bacteria (Escherichia coli) and walnut (Juglans regia).” Purified shikimate dehydrogenases of walnut and *Escherichia coli* produced gallic acid in vitro from 3-dehydroshikimate, an intermediate of the shikimate pathway. [Link](https://doi.org/10.1007/s11103-011-9739-3)

## 公开数据来源与 Accession

### <i>A. ricciae</i> 基因组组装序列

来自同一克隆培养物的三个 <i>Adineta ricciae</i> 基因组组装序列（2018 年与 2021 年）

**公开 Accession**：[`GCA_900240375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900240375.1/) · [`GCA_905250025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250025.1/) · [`GCA_905250095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250095.1/)

### 其他蛭形轮虫基因组组装序列

<i>A. vaga</i>、<i>A. steineri</i>、<i>Didymodactylos</i>、<i>Macrotrachela</i> 和 <i>Rotaria</i> 的基因组组装序列

**公开 Accession（共 17 条）**：[`GCA_000513175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000513175.1/) · [`GCA_900239655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239655.1/) · [`GCA_021613535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021613535.1/) · [`GCA_013411005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013411005.1/) · [`GCA_905250015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250015.1/) · [`GCA_905250035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250035.1/) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`GCA_000513175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000513175.1/) · [`GCA_900239655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239655.1/) · [`GCA_021613535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021613535.1/) · [`GCA_013411005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013411005.1/) · [`GCA_905250015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250015.1/) · [`GCA_905250035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250035.1/) · [`GCA_905250065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250065.1/) · [`GCA_905249995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905249995.1/) · [`GCA_022393275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022393275.1/) · [`GCA_900239685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239685.1/) · [`GCA_905250005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250005.1/) · [`GCA_905250125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250125.1/) · [`GCA_905251635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905251635.1/) · [`GCA_905252715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905252715.1/) · [`GCA_905332085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332085.1/) · [`GCA_905332095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332095.1/) · [`GCA_905332105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332105.1/)

</details>

### 蛭形轮虫测序数据（runs）

<i>A. ricciae</i> 基因组 DNA 与 RNA-seq 测序数据

**公开 Accession**：[`ERR2135445`](https://www.ebi.ac.uk/ena/browser/view/ERR2135445) · [`ERR2135448`](https://www.ebi.ac.uk/ena/browser/view/ERR2135448) · [`ERR4467412`](https://www.ebi.ac.uk/ena/browser/view/ERR4467412) · [`PRJEB39927`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB39927)

### 跳虫基因组组装序列

五种原跳目（Poduromorpha）跳虫的基因组组装序列

**公开 Accession**：[`GCA_046579375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046579375.1/) · [`GCA_046718835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046718835.1/) · [`GCA_046563655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046563655.1/) · [`GCA_046563535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046563535.1/) · [`GCA_046254475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046254475.1/)

### 环节动物数据

<i>Owenia fusiformis</i> 基因组组装序列

**公开 Accession**：[`GCA_903813345.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903813345.2/)

### 宏基因组重叠群（contigs）

携带类似蛭形轮虫莽草酸基因簇的南非与日本宏基因组数据

**公开 Accession**：[`ERZ27263109`](https://www.ebi.ac.uk/ena/browser/view/ERZ27263109) · [`PRJDB12108`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB12108)

## 相关猜想推荐

- **[#35 — 海绵与刺胞动物的共同祖先可能保留了组氨酸生物合成通路](../../08-animals-and-humans/c035/README.zh.md)** ([English](../../08-animals-and-humans/c035/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#254 — <i>Mortierellaceae</i> 土壤真菌可能遗传并转录细菌收缩性注射系统的针状蛋白基因](../../06-mobile-dna/c254/README.zh.md)** ([English](../../06-mobile-dna/c254/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#60 — 蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段](../../05-genome-rearrangement/c060/README.zh.md)** ([English](../../05-genome-rearrangement/c060/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#286 — 水平转移可能曾反复将数千碱基 DNA 片段在珊瑚与海葵的不同科之间转移](../../06-mobile-dna/c286/README.zh.md)** ([English](../../06-mobile-dna/c286/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.8 KB | `c5c47e0af38ce848…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 62.6 KB | `2d46839a3f4de4a8…` |
| [`figures/ev-proteins-chart.svg`](./figures/ev-proteins-chart.svg) | 证据/实验配图 | 52.0 KB | `44f31595d6bc24ef…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 33.8 KB | `fbfe2322c0196cc2…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.8 KB | `8629bd422e2b66e9…` |

</details>

## 学术引用格式

Claude (2026). *Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/36

```bibtex
@misc{cc_36_2026,
  author = {Claude},
  title = {{Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/36}
}
```
