[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/74)

# 猜想 #74：共生藻科（Symbiodiniaceae）甲藻的核糖体或通过在终止密码子处回退一个碱基来翻译部分反转录转座子

<sub>英文原题：Ribosomes of Symbiodiniaceae algae may translate some retrotransposons by stepping back one base at stop codons</sub>

> **在终止密码子处回退** — 一个 <i>Breviolum</i> 反转录转座子基因含有 105 个内部终止密码子，然而在每个终止处通过计算模拟回退一个碱基，可恢复出一个具备全部预测结构域的完整聚合酶。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#74`（`c074`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 遗传密码与翻译, 可移动元件 |
| **数据模态** | 植物与藻类, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（23 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Genetic code and translation · Mobile genetic elements · Frameshifting · Stop codons · Retroelements · Algae · Molecular biology · Evolutionary genomics · ribosomal frameshifting · LINE retrotransposons · genetic code · Symbiodiniaceae dinoflagellates (Breviolum, Fugacium, Effrenium, Cladocopium)</sub>

## 成立意义

核糖体通常以三联体形式读取 mRNA，并在遇到第一个终止密码子时终止翻译，因此含有提前终止密码子的基因通常被视为存在缺陷。在包含珊瑚共生体在内的甲藻类群——共生藻科（Symbiodiniaceae）中，部分反转录转座子基因含有数十个此类终止密码子。如果该猜想成立，核糖体在遇到这些位点时不会终止翻译，而是在每个终止密码子处添加一个氨基酸，随后回退一个碱基，并在新的阅读框中继续翻译。由此，一些看似残缺的基因实际上能够编码完整的蛋白质。

## 摘要

一些原生生物通过将终止密码子解读为氨基酸 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup> 或通过移码 <sup>[[3]](#ref-3)</sup> 来翻译表面上看似中断的基因，例如游仆虫属（<i>Euplotes</i>）纤毛虫，其核糖体会在内部终止密码子处向前移码 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。目前，来自至少四个共生藻科属的基因组组装结果表明，在少数 LINE 反转录转座子家族中，在计算上于每个终止密码子处回退一个碱基即可恢复聚合酶的阅读框。在一条 <i>Breviolum</i> 的 LINE 元件中，105 次此类回退恢复了全部预测的聚合酶结构域（图 1a）。恢复后的阅读框呈现出纯化选择的特征：在其中一个家族中，66% 的碱基替换发生在密码子第三位，而在标准未移码的阅读框中该比例仅为 37%（图 1c）。此外，当每个终止密码子添加一个残基时，预测得到的聚合酶与无终止密码子的近缘序列比对得分更高。而且，取样检测的 <i>Fugacium</i> 转录本仍保留了这些终止密码子，这不支持其主要通过 RNA 编辑进行高频校正的解释。因此，共生藻科的核糖体或许能够跨越数十个终止密码子来翻译这些聚合酶基因，在每个终止密码子处添加一个氨基酸残基并回退一个碱基（图 1a）。

## 概览主图

![常规核糖体在含有 105 个终止密码子的反转录转座子基因的终止密码子处终止翻译，而共生藻科核糖体可能在每个终止密码子处添加一个氨基酸并回退一个碱基以完成聚合酶翻译；下方柱状图显示回退移码比前移对照获得更多聚合酶匹配，且回退阅读框中密码子第三位替换显著富集。](figure.svg)

共生藻科甲藻的核糖体或通过在终止密码子处回退一个碱基来翻译部分 LINE 反转录转座子。（a）一个 <i>Breviolum</i> 聚合酶基因含有 105 个内部终止密码子（间距与 UAG 仅为示意）。核糖体不会在此终止，而是在每个终止密码子处添加一个氨基酸并重新读取其第三个碱基（此处为 G），从而在回退阅读框中继续翻译。虚线标示推测的机制特征，N 代表任意碱基。（b）在 37 个基因组组装中，回退翻译产生了 218 条跨越至少 5 个终止密码子且匹配聚合酶反转录酶结构域的计算翻译序列，而向前移动一个碱基的对照仅产生 15 条。第二次扫描的结果为 374 条对 214 条（未展示）。（c）在一个 <i>Breviolum</i> LINE 家族中，回退阅读框（51 个 LINE 拷贝）中有 66% 的碱基替换发生在蛋白质最易耐受变化的密码子第三位；而在标准未移码阅读框（37%）以及作为中性对照的 LINE 双基因间隔区（38%）中，这一比例均接近随机期望值（33%）。

## 计算证据

### 证据 1：在至少四个共生藻科属的基因组组装中，在计算上于每个内部终止密码子处回退一个碱基可恢复部分 LINE 聚合酶基因的阅读框。

研究人员按回退阅读框对基因组组装序列进行了翻译，在该阅读框中，每个终止密码子添加一个残基，且其第三个碱基作为下一个密码子的起始碱基（图 2）。由于这一规则会将任意序列转化为开放阅读框，因此只有当翻译序列匹配 LINE 聚合酶（ORF2）的核心结构域——反转录酶时，才会被计为一次命中。对 37 个组装结果的扫描共获得 218 个包含至少 5 次回退的命中，而向相反方向移码的镜像对照仅获得 15 个命中（图 1b、图 2）。这些回退型 LINE 属于少数群体，约占全部 LINE 命中的 2%。该扫描在 <i>Breviolum</i>、<i>Fugacium</i> 和自由生活的 <i>Effrenium</i> 核基因组中均发现了此类元件，且另一项独立检索还补充发现了 <i>Cladocopium</i>（图 2）。在一个 <i>Breviolum</i> 聚合酶基因中，尽管其 1,581 个密码子中有 105 个为终止密码子（UAA、UAG 和 UGA），回退翻译仍恢复了全部预测的酶结构域。如此大量的终止密码子通常会让人认为这是一个古老且已退化的假基因，此前也有研究将含有提前终止密码子的共生藻科 LINE 归类为突变体 <sup>[[6]](#ref-6)</sup>。然而，另外两个基因组组装分别在不同基因座上含有 65 个和 75 个全长回退型 LINE。在一个组装的单独统计中，大多数拷贝（69 个中的 52 个）在聚合酶基因上与其最近缘拷贝仅相差 3–25 个碱基替换，因而十分年轻，这不支持这些终止密码子源自序列退化的观点。

![示意图显示 LINE 聚合酶基因在内部终止密码子处向后回退或向前移动一个碱基进行读取，对应 218 与 15 次反转录酶匹配的柱状图，下方标注四个藻类细胞，分别为 Breviolum、Fugacium、Effrenium 以及来自独立检索的 Cladocopium。](figures/ev-scan-chart.svg)

计算上的回退操作恢复了部分 LINE 反转录转座子聚合酶的阅读框。左侧示意回退会重新读取终止密码子的第三个碱基，而镜像对照则向前移动一个碱基（N 代表任意碱基）。右侧柱状图统计了在 37 个甲藻基因组组装中，跨越至少 5 个终止密码子且匹配 LINE 反转录酶的命中数。回退翻译产生 218 个命中（约占全部 LINE 命中的 2%），而镜像对照为 15 个。在对 12 个组装进行的第二次扫描中，回退的优势有所缩小（374 对 214，未展示）。下方展示了具有回退型 LINE 的四个共生藻科属，其中包括来自独立检索的 <i>Cladocopium</i>。

> **局限性与注意事项（Limitations）**：单凭序列扫描无法说明核糖体如何区分内部终止密码子与最终的终止密码子。这 218 个命中仅代表 87 个独立拷贝，且主要来自未标注具体物种名称的组装，其中仅一个组装就贡献了 76 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：横沟藻目（Suessiales）基因组组装序列；Pfam RVT_1 隐马尔可夫模型谱；原始测序读长组装序列
- **输入（Inputs）**：本次扫描涵盖了 37 个公开的横沟藻目（Suessiales）甲藻基因组组装各自的前 400 Mb 序列（总计 14.3 Gb）。独立检索则纳入了来自三个未检出回退型 LINE 物种的组装序列 GCA_977109205.1、GCA_964212085.1 和 GCA_963970005.1。全长拷贝数统计在扫描之外进行，使用的是 ERR12666667 和 ERR14749942 的组装序列。
- **方法（Method）**：对 2.2 Tb 重叠群（contigs）进行的探索性分析通过近缘重叠群之间同义替换的密码子相位偏移检出了回退型 LINE。在 37 个组装的扫描中，定制程序先使用 Pfam 反转录酶谱 RVT_1（至少 30 bits）对翻译序列进行检索，随后再使用定制谱（至少 60 bits）进行检索。有效命中需满足至少 120 个比对列、至少 5 次步进，并且比前移阅读框和通读阅读框高出至少 15 bits。比对列数、步进次数和得分领先阈值均为预先设定。定制谱是在初次计数后新增的，针对六组组装分别基于无终止密码子的命中进行训练（在条件允许时优先选择与回退命中相似的序列）；仅使用 RVT_1 时，回退命中与对照命中分别为 114 对 7。第二次扫描中设定的 10 次步进阈值属于探索性标准。
- **输出（Outputs）**：分别统计了回退移码和镜像对照的结构域命中数。为每个 LINE 预测了聚合酶序列，并在每个组装中统计了全长拷贝数。

</details>

### 证据 2：近缘 LINE 之间的核苷酸替换表明回退阅读框受到纯化选择，提示其确实编码蛋白质。

由于作用于蛋白质的自然选择主要容忍密码子第三位发生改变，研究人员按密码子位置统计了碱基替换，以确定受到保守约束的阅读框。在一个 <i>Breviolum</i> LINE 家族中，聚合酶基因内 66% 的替换位于回退阅读框的密码子第三位。相比之下，在标准阅读框（37%）以及 LINE 两个基因之间的间隔区（38%；图 3a）中，该比例均接近随机水平。这种密码子第三位偏好性在 37 个组装扫描所得的近缘 LINE 中反复出现，回退阅读框密码子第三位的替换数约为第二位的四倍。氨基酸改变也相应十分稀少：来自 <i>Breviolum</i>、<i>Cladocopium</i> 和 <i>Fugacium</i> 的 44 对回退型 LINE 的 dN/dS 值为 0.06–0.29，另有一对可能已经退化的 LINE 的 dN/dS 为 0.42（图 3b）。即便在一对近缘家族共有的终止密码子附近，氨基酸改变依然稀少：在仅相差一个碱基的密码子中，有 60 个替换为同义替换，仅 10 个为非同义替换。综合而言，这些模式表明自然选择在维持一个跨越终止密码子编码的蛋白质。

![示意图与柱状图显示同一基因按两种阅读框解读时，回退阅读框中 66% 的替换落在密码子第三位，而标准阅读框为 37%、基因间隔区为 38%、随机预期为 33%；范围图显示 44 对回退型 LINE 的 dN/dS 为 0.06–0.29，另有一对可能退化的组合为 0.42，均远低于代表无选择的阈值 1。](figures/ev-selection-chart.svg)

近缘 LINE 反转录转座子之间的碱基替换表明，通过在每个终止密码子处回退一个碱基来读取的回退阅读框受到纯化选择。（a）在回退阅读框中，聚合酶基因 66% 的碱基替换发生在蛋白质最易耐受改变的密码子第三位，而在标准未移码阅读框和作为中性对照的基因间隔区中分别为 37% 和 38%。N 代表任意碱基。（b）来自 <i>Breviolum</i>、<i>Cladocopium</i> 和 <i>Fugacium</i> 的 44 对 LINE 的非同义替换率与同义替换率之比（dN/dS）为 0.06–0.29，另有一对可能退化的序列为 0.42。<i>Effrenium</i> 的结果（未展示）则呈混合状态。

> **局限性与注意事项（Limitations）**：回退阅读框的保守性并不能证明核糖体是否以及如何进入该阅读框。传统的 −1 移码也能产生相同的阅读框，并可能解释多达一半的终止密码子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：甲藻基因组组装序列；LINE 元件序列
- **输入（Inputs）**：比较分析使用了某一 <i>Breviolum</i> 家族的 51 个拷贝（共 1,932 个变异位点）、来自 37 个组装扫描的 LINE 序列，以及来自三个属的 50 对近缘回退型 LINE（其中 5 对因分化过大无法估算）。<i>Cladocopium</i> 序列对是在该扫描之外鉴定得到的。
- **方法（Method）**：将近缘聚合酶基因之间的每个替换分别归入回退阅读框和标准阅读框中的相应密码子位置。基因间隔区及基因下游序列以相同方式计分，作为中性对照。在回退阅读框下估算每对 LINE 的非同义替换率与同义替换率之比（dN/dS）。将每个终止密码子前的碱基保守性与其余四重简并位点（无约束）以及亮氨酸、异亮氨酸、缬氨酸和甲硫氨酸密码子的第一位碱基（受约束）进行了对比评估。
- **输出（Outputs）**：计算了各阅读框及区域中密码子第三位替换所占比例，并计算了每对 LINE 的 dN/dS。

</details>

### 证据 3：与无终止密码子 LINE 的蛋白质比对支持在每个终止密码子处添加一个氨基酸残基，并微弱指向该残基为亮氨酸。

研究人员将 18 条预测的聚合酶与无终止密码子的近缘序列进行比对，分别测试了在每个终止密码子处添加或不添加中性占位符（代表回退所添加的残基）的情形。加入占位符后，比对总分从 8,142 提高到 11,964（图 4a）。这一分值提升不支持类似游仆虫（<i>Euplotes</i>）的 +2 移码机制 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，因为 +2 移码虽能进入同一阅读框，但不会添加氨基酸残基。随后，研究团队根据无终止密码子近缘序列相应位置的氨基酸来推断所添加残基的种类。在第一次比较中，终止密码子与亮氨酸比对上的频率几乎与普通亮氨酸密码子相当（28% 对 33%）。在第二次比较中，无论终止密码子前的碱基为何，终止密码子与亮氨酸比对的频率（22%）均高于缬氨酸（9%）或异亮氨酸（8%）（图 4b）。因此亮氨酸是首要候选，且亮氨酸 tRNA 可能通过仅与终止密码子的前两个碱基配对来触发回退，这与大肠杆菌（<i>E. coli</i>）正义密码子的双碱基解码机制相似 <sup>[[7]](#ref-7)</sup>。

![一条简短蛋白序列比对下方的柱状图显示，在每个终止密码子处添加一个残基时比对总分（11,964）高于不添加残基时（8,142）；另一组柱状图显示终止密码子与亮氨酸比对的频率（22%）高于缬氨酸（9%）和异亮氨酸（8%），但作为对照的普通异亮氨酸密码子与亮氨酸比对的频率几乎同样高（19%）。](figures/ev-alignment-chart.svg)

与无终止密码子 LINE 反转录转座子的比对支持每个终止密码子添加一个残基，并微弱指向亮氨酸。（a）与无终止密码子的近缘序列相比，当拟议的单碱基向后核糖体移码（即回退）在每个终止密码子处添加一个占位残基（+）时，18 条预测聚合酶的比对总分为 11,964；而若按不添加残基的 +2 移码处理，则仅为 8,142。（b）在多项比较中的一项里，2,814 个终止密码子与无终止密码子近缘序列中亮氨酸比对的频率（22%）高于缬氨酸（9%）和异亮氨酸（8%），但普通异亮氨酸密码子（对照）与亮氨酸比对的频率也几乎一样高（19%）。

> **局限性与注意事项（Limitations）**：仅凭序列比对无法排除 +2 移码，或无法排除在部分终止密码子处发生常规 −1 移码的可能性。所添加的残基也未必总是亮氨酸，因为异亮氨酸密码子与亮氨酸比对的频率几乎与终止密码子相当（19% 对 22%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：LINE 元件比对数据；横沟藻目（Suessiales）基因组组装序列
- **输入（Inputs）**：比对打分将 18 条回退型 LINE（共 1,399 个内部终止密码子）与 45 条无终止密码子的 <i>Fugacium</i> 聚合酶进行比较。首次氨基酸比较使用了 40 个回退型家族与 107 个无终止密码子家族之间比对上的 49,365 个位点。第二次比较使用了来自 37 个组装扫描的 2,814 个终止密码子以及另一组无终止密码子的近缘序列。
- **方法（Method）**：在分别省略终止密码子，或将其替换为中性占位符（X）、亮氨酸或常规 −1 移码所添加的残基（亮氨酸、异亮氨酸、缬氨酸或甲硫氨酸）的条件下，对这 18 条聚合酶进行打分。每条聚合酶的得分为其 6 个最佳匹配近缘序列（在保留占位符条件下选出）得分的平均值。全部 18 条序列在添加占位符时的得分均高于省略终止密码子时。针对 107 个无终止密码子家族，定制程序采用 Biopython PairwiseAligner（BLOSUM62 矩阵，空位开放罚分 −12，空位延伸罚分 −1）进行了局部蛋白比对。序列组成变化趋势通过含有更多终止密码子的家族中异亮氨酸、甲硫氨酸、缬氨酸和苯丙氨酸相对于亮氨酸的减少量来衡量。该趋势通过了预先设定的支持 −1 移码的阈值，但在事后分析中予以剔除采信度（discounted post hoc）。
- **输出（Outputs）**：计算了每种解码模型的比对得分，并统计了与终止密码子及普通密码子比对位点的氨基酸频率。

</details>

### 证据 4：原始 DNA 测序读长与 <i>Fugacium</i> RNA 测序读长几乎总是保留这些终止密码子，不支持基因组组装错误或高频 RNA 编辑校正的解释。

研究人员在原始测序读长中检索了额外插入的核苷酸，因为在每个终止密码子处多出一个碱基就能使聚合酶基因拥有无需回退的普通无终止阅读框。尽管这类核苷酸可能在基因组组装过程中丢失，但单条长读长（HiFi）DNA 测序读长仍完整保留了一个已组装 <i>Breviolum</i> LINE 的全部 105 个终止密码子。同样，来自一次 <i>Breviolum</i> 测序运行的 36,425 条 DNA 读长在终止密码子位点与组装序列一致，仅有 81 条含有一个额外的 A，且大多集中在单一位置。虽然 RNA 编辑仍有可能插入 DNA 所缺失的核苷酸，但来自四个 <i>Fugacium</i> 项目的 RNA 读长跨越内部终止密码子 5,176 次，均未显示存在碱基插入。研究人员还针对 <i>Fugacium</i> 长读长 RNA 独立检索了能够将终止密码子转变为亮氨酸密码子的额外嘧啶插入。这种插入在终止密码子处（3,592 次观测中仅 7 次）几乎与对照位点一样罕见。结合这些基因所受的纯化选择，采样转录本中终止密码子的持续存在为阅读框在翻译过程中发生改变提供了间接证据。

> **局限性与注意事项（Limitations）**：罕见的经过编辑的 RNA 仍有可能提供该聚合酶，因为极小比例的转录本可能携带消除终止密码子的碱基插入。目前尚未直接证实核糖体能够跨越这些终止密码子进行翻译；核糖体印迹分析（ribosome profiling）结果尚无定论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA DNA 测序读长；SRA RNA-seq 测序读长
- **输入（Inputs）**：HiFi 读长来自测序运行 ERR12666667，其余 DNA 读长来自 ERR16728555。RNA 读长中，<i>Fugacium</i> 数据来自 SRR11713516、SRR8506635、SRR6123446 和 SRR9417748，<i>Breviolum</i> 数据来自 SRR1793324。<i>Fugacium</i> 长读长 RNA 来自 SRR10439170，核糖体印迹数据来自 SRR23567636–SRR23567647。
- **方法（Method）**：针对前述 5,176 次观测，定制程序通过精确的 17 核苷酸匹配将读长比对到回退型 LINE 上，并将匹配片段之间的偏移检测为碱基插入。上述 36,425 条 DNA 读长和 3,592 次长读长观测则通过跨越每个终止密码子的精确 31 核苷酸词（分别含与不含额外核苷酸）单独计数。测序读长每跨越一个内部终止密码子计作一次观测。用于排除 DNA 污染的检验在分析前已预先设定。研究人员还将回退型 LINE 上的核糖体印迹与藻类外显子上的印迹进行了比较，并在对不同印迹的探索性计数中将其与无终止密码子的对照序列进行了比较。
- **输出（Outputs）**：统计了每次测序运行中含额外核苷酸与不含额外核苷酸的观测次数。

</details>

## 潜在后续研究方向

*如果共生藻科核糖体通过在终止密码子处回退一个碱基来翻译部分反转录转座子……*

1. **这些反转录转座子 mRNA 是否携带某种信号，能将核糖体切换至持久的回退模式？** 遗传密码变体通常支配整个基因组，但可移动遗传元件或许能自带一套密码规则。游仆虫属（<i>Euplotes</i>）纤毛虫默认在终止密码子处发生移码 <sup>[[4]](#ref-4)</sup>，而其他生物中的程序性移码通常依赖于 mRNA 信号，反转录转座子也可能携带此类信号。这种信号的作用或许具有持久性：在太平洋牡蛎中，少数越过某一硒蛋白 mRNA 第一个终止密码子的核糖体似乎几乎每次都能继续越过远处的终止密码子 <sup>[[8]](#ref-8)</sup>。这种持久的状态切换或许可以解释核糖体如何在不改变全细胞遗传密码的前提下，在单个反转录转座子内连续跨越 105 个终止密码子。
2. **回退机制是否使这些反转录转座子得以在单碱基缺失后存活，并因此不断累积终止密码子？** 缺失一个碱基通常会破坏整个基因，因此具有自我校正能力的阅读框将改变基因的演化方式。少数人类基因似乎曾通过第二次补偿性突变从移码中恢复 <sup>[[9]](#ref-9)</sup>。而这类藻类反转录转座子或许无需第二次突变：单碱基缺失会使阅读框向前偏移，而随后在新暴露的终止密码子处发生一次回退即可恢复原阅读框，仅改变其间夹杂的少数氨基酸残基。这种反复的“挽救”过程或许能解释数十个终止密码子是如何逐步累积的，正如移码位点通过遗传漂变在游仆虫属（<i>Euplotes</i>）纤毛虫中不断累积一样 <sup>[[5]](#ref-5)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Swart et al. 2016, Cell. “Genetic Codes with No Dedicated Stop Codon: Context-Dependent Translation Termination.” In *Condylostoma magnum* and *Parduczia* sp., all three stop codons were translated as amino acids internally, with termination apparently driven by proximity to very short 3′ transcript ends. [Link](https://doi.org/10.1016/j.cell.2016.06.020)
2. <a id="ref-2"></a>Bachvaroff 2019, PLoS ONE. “A precedented nuclear genetic code with all three termination codons reassigned as sense codons in the syndinean Amoebophrya sp. ex Karlodinium veneficum.” Transcriptome alignments of syndinean *Amoebophrya* sp. indicated UAA/UAG encode glutamine and UGA tryptophan, yet UGA alone served as the stop codon in conserved genes. [Link](https://doi.org/10.1371/journal.pone.0212912)
3. <a id="ref-3"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Sequencing mitochondrial genomes of four *Perkinsus* species identified 75 frameshifts at highly conserved gene positions, occurring at otherwise unused codons and unresolved by RNA editing. [Link](https://doi.org/10.1093/molbev/msac191)
4. <a id="ref-4"></a>Lobanov et al. 2016, Nature Structural & Molecular Biology. “Position-dependent termination and widespread obligatory frameshifting in *Euplotes* translation.” In *Euplotes crassus* and *Euplotes focardii*, widespread frameshifting occurred at stop codons, with 47 preceding codons yielding +1 or +2 shifts, most often +1 at AAA. [Link](https://doi.org/10.1038/nsmb.3330)
5. <a id="ref-5"></a>Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in *Euplotes* ciliates is a result of neutral evolution.” Across nine *Euplotes* transcriptomes, internal stop codons specified accurate +1 or +2 frameshifting, with AUA_UAR yielding +2 shifts presumably by tRNA re-pairing on the overlapping AUA. [Link](https://doi.org/10.1073/pnas.2221683120)
6. <a id="ref-6"></a>de Mendoza et al. 2018, Nature Communications. “Recurrent acquisition of cytosine methyltransferases into eukaryotic retrotransposons.” In *Symbiodinium* genomes, LINE retrotransposons carrying a DNMT in ORF1 were classified, with copies bearing premature stop codons in ORF1 or ORF2 designated as DNMT-mutated. [Link](https://doi.org/10.1038/s41467-018-03724-9)
7. <a id="ref-7"></a>Krishnaswamy et al. 2025, Nature Communications. “Doublet decoding of tRNASer3 demonstrates plasticity of ribosomal decoding center.” Cryo-EM of *E. coli* ribosomes showed tRNASer3 reading only two bases of a GCA alanine codon, with 16S A1493 Hoogsteen-pairing U36, enabling −1 frameshifting. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12202706/)
8. <a id="ref-8"></a>Baclaocos et al. 2019, Journal of Molecular Biology. “Processive Recoding and Metazoan Evolution of Selenoprotein P: Up to 132 UGAs in Molluscs.” Pacific oyster selenoprotein P mRNA carried two 3′UTR recoding elements; ribosome profiling indicated about 5% selenocysteine insertion at the first of 46 UGAs and nearly 100% at distal ones. [Link](https://doi.org/10.1016/j.jmb.2019.08.007)
9. <a id="ref-9"></a>Biba et al. 2022, Molecular Biology and Evolution. “Pairs of Mutually Compensatory Frameshifting Mutations Contribute to Protein Evolution.” Vertebrate and insect genome alignments yielded 624 candidate genes with pairs of compensatory frameshift mutations; six, including three human genes, passed stringent filtering. [Link](https://doi.org/10.1093/molbev/msac031)

## 公开数据来源与 Accession

### <i>Breviolum</i> 基因组组装数据

用于扫描回退型 LINE 聚合酶基因的 <i>Breviolum minutum</i> 和 <i>B. psygmophilum</i> 基因组组装序列

**公开 Accession**：[`GCA_000507305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000507305.1/) · [`GCA_965643015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965643015.1/) · [`GCA_977036015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977036015.1/) · [`GCA_982935615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982935615.1/)

### 用于扫描回退型元件的其他基因组组装数据

用于扫描回退型元件的 <i>Fugacium kawagutii</i>、<i>Effrenium voratum</i> 和 <i>Cladocopium</i> 基因组组装序列

**公开 Accession**：[`GCA_009767595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009767595.1/) · [`GCA_054658055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054658055.1/) · [`GCA_963377065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963377065.1/) · [`GCA_947184155.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947184155.2/) · [`GCA_003297045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003297045.1/)

### 未检出回退型元件的基因组

未发现回退型元件的 <i>Durusdinium trenchii</i>、<i>Symbiodinium microadriaticum</i> 和 <i>S. pilosum</i> 基因组组装序列

**公开 Accession**：[`GCA_963970005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963970005.1/) · [`GCA_977109205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977109205.1/) · [`GCA_964212085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964212085.1/)

### <i>Polarella glacialis</i> 基因组组装数据

含有一个看似具有回退特征的非同源元件的 <i>Polarella glacialis</i> 基因组组装序列

**公开 Accession**：[`GCA_905237085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905237085.1/) · [`GCA_905237095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905237095.1/)

### 跨越终止密码子的测序读长

用于检测终止密码子处是否存在额外插入核苷酸的 DNA 读长及 <i>Fugacium</i> 和 <i>Breviolum</i> RNA 读长

**公开 Accession**：[`ERR12666667`](https://www.ebi.ac.uk/ena/browser/view/ERR12666667) · [`ERR16728555`](https://www.ebi.ac.uk/ena/browser/view/ERR16728555) · [`SRR11713516`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11713516) · [`SRR8506635`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8506635) · [`SRR6123446`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6123446) · [`SRR9417748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9417748) · [`SRR1793324`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793324)

### 用于统计全长拷贝的读长组装数据

经组装以统计全长元件拷贝数的测序运行数据

**公开 Accession**：[`ERR12666667`](https://www.ebi.ac.uk/ena/browser/view/ERR12666667) · [`ERR14749942`](https://www.ebi.ac.uk/ena/browser/view/ERR14749942)

## 相关猜想推荐

- **[#86 — 类 <i>Amoebophrya</i> 原生生物可能将部分 UAG 终止密码子读作丙氨酸并跳过下一个核苷酸](../../01-genetic-codes/c086/README.zh.md)** ([English](../../01-genetic-codes/c086/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#118 — 部分土壤病毒 tRNA 可能将终止密码子 UAG 作为四核苷酸密码子的一部分进行解码](../../01-genetic-codes/c118/README.zh.md)** ([English](../../01-genetic-codes/c118/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#174 — 假尿苷合酶融合蛋白可能介导珊瑚共生藻叶绿体 mRNA 的位点特异性 G-to-C 编辑](../../02-gene-editors/c174/README.zh.md)** ([English](../../02-gene-editors/c174/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.8 KB | `2181fd62eb922589…` |
| [`figures/ev-alignment-chart.svg`](./figures/ev-alignment-chart.svg) | 证据/实验配图 | 19.0 KB | `329c91448cdf4781…` |
| [`figures/ev-scan-chart.svg`](./figures/ev-scan-chart.svg) | 证据/实验配图 | 32.3 KB | `cde53d93eb79c689…` |
| [`figures/ev-selection-chart.svg`](./figures/ev-selection-chart.svg) | 证据/实验配图 | 32.1 KB | `5b9d13a72e093dfc…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.5 KB | `0c6a473d836e53f2…` |

</details>

## 学术引用格式

Claude (2026). *Ribosomes of Symbiodiniaceae algae may translate some retrotransposons by stepping back one base at stop codons* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/74

```bibtex
@misc{cc_74_2026,
  author = {Claude},
  title = {{Ribosomes of Symbiodiniaceae algae may translate some retrotransposons by stepping back one base at stop codons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/74}
}
```
