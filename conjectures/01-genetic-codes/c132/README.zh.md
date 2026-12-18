[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/132)

# 猜想 #132：湖泊细菌中的某些巨型 DNA 元件可能将异亮氨酸密码子 AUA 主要解读为亮氨酸

<sub>英文原题：Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine</sub>

> **位于亮氨酸位点的异亮氨酸密码子** — 门多塔湖的一个 DNA 元件在同源蛋白为亮氨酸的位点主要使用 AUA，并编码一个具有亮氨酸 tRNA 特征的匹配 tRNA。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#132`（`c132`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（17 条 Accession） · 20 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Genetic code and translation · Mobile genetic elements · Codon reassignment · tRNA · Plasmids · Genetic code evolution · Microbial genomics · codon reassignment · tRNA identity · extrachromosomal elements · Giant freshwater DNA elements of uncultured bacteria</sub>

## 成立意义

遗传密码几乎是通用的，细菌极少将密码子从一种氨基酸重分配为另一种氨基酸。如果该猜想成立，湖泊细菌所携带的某些巨型 DNA 元件将成为例外，它们会将异亮氨酸密码子 AUA 主要解读为亮氨酸。通过为该密码子提供对应的 tRNA，这类元件可将这一新含义引入其基因仍将 AUA 用作异亮氨酸的宿主中。届时，两套遗传密码将在同一个细胞中共存。

## 摘要

当某个密码子对应的 tRNA 被氨酰化加载了不同的氨基酸时，该密码子即可获得新的含义 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>。已有研究报道噬菌体中存在终止密码子的重分配 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，其中一些噬菌体编码自身用于新密码的 tRNA <sup>[[4]](#ref-4),[[6]](#ref-6)</sup>，并被预测可感染使用标准遗传密码的细菌 <sup>[[4]](#ref-4)</sup>。此外，细菌中的精氨酸密码子也已报道存在重分配 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>，某细菌苏氨酸密码子亦被预测发生了重分配 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。如今，来自门多塔湖（Lake Mendota）的宏基因组揭示了另一个候选密码子——位于一个约 500 kb 的环状（可能为染色体外）DNA 元件中的异亮氨酸密码子 AUA（图 1a）。该元件主要在同源蛋白（包括细菌同源蛋白）为亮氨酸的位置使用 AUA。在保守区域中的 96 个 AUA 密码子中，与一个几乎不使用 AUA 的近缘元件比对时，有 82 个对应亮氨酸，仅 4 个对应异亮氨酸（图 1b）。来自其他湖泊的四个近缘谱系也具有相同的偏好性。此外，该门多塔湖元件的转录基因编码一种 tRNA，其反密码子与 AUA 匹配，但结构却具有亮氨酸 tRNA 的特征。因此，该元件及其使用 AUA 的湖泊近缘元件可能将这一密码子主要解读为亮氨酸（图 1a、c）。

## 概览主图

![宿主 tRNA 将密码子 AUA 解读为异亮氨酸，而来自巨型环状 DNA 元件的类亮氨酸 tRNA 被推测在同一湖泊细菌中将其主要解读为亮氨酸；柱状图显示，与对照密码子 AUU 不同，该元件的 AUA 在近缘元件中主要与亮氨酸对齐，且其 tRNA 与大多数短臂亮氨酸 tRNA 共有四个特定碱基，但在另外 54 个 tRNA(UAU) 中均不存在。](figure.svg)

某些巨型 DNA 元件可能将异亮氨酸密码子 AUA 主要解读为亮氨酸。（a）来自门多塔湖的一个可能为染色体外的约 500 kb 元件编码一种 tRNA(UAU)，其反密码子与 AUA 匹配，并具有四个亮氨酸型碱基（A15、G21、U48 和 A73；圆点所示），而该元件尚未确定的宿主推测仍将 AUA 解读为异亮氨酸。因此，单个细菌可能同时使用两套遗传密码（左为宿主 mRNA；右为元件 mRNA）。除宿主推测的异亮氨酸解读外，实线标示已知或观测到的特征，虚线标示推测的特征。（b）在保守区域中，一个几乎不含 AUA 的近缘元件在该元件 96 个 AUA 位点中有 82 个为亮氨酸、4 个为异亮氨酸；而在该元件使用对照异亮氨酸密码子 AUU 的 51 个位点中，该近缘元件有 6 个为亮氨酸、30 个为异亮氨酸。（c）上述全部四个亮氨酸型碱基同时出现在该元件的两个 tRNA(UAU) 基因以及 37 个短臂亮氨酸 tRNA（缺乏长可变臂）基因中的 31 个里，但在来自其他基因组的 54 个对照 AUA 匹配 tRNA(UAU) 基因中无一出现。目前尚未对氨酰化加载或解码过程进行实验测定。

## 计算证据

### 证据 1：密码子比对表明，门多塔湖元件及其四个近缘谱系主要在几乎不含 AUA 密码子的近缘元件为亮氨酸的位点使用 AUA。

门多塔湖元件的一个来自洛克拉湖（Lake Loclat）的远缘近亲几乎从不使用 AUA，因此其蛋白质序列不依赖于该密码子的解读方式。在保守区域中，该元件具有 AUA 的 96 个位点中，此近缘元件在 82 个位点上为亮氨酸，仅在 4 个位点上为异亮氨酸（图 2）。来自其他湖泊的四个近缘谱系表现出相同的偏好性。然而，约 95% 的 AUA 密码子后紧跟 G，这提示了重分配之外的另一种解释：这些元件回避 DNA 序列 CTAG（每当亮氨酸密码子 CUA 后跟随 G 时便会产生该序列），即使 AUA 仍然编码异亮氨酸，CTAG 向 ATAG 的突变也会使 AUA 出现在亮氨酸位点上。三项对照证据不支持这一解释。首先，在最保守的亮氨酸位点（异亮氨酸最难被耐受的位置）上，AUA 并未变得更罕见。其次，仅靠突变应当在所有阅读框内以及基因间区都产生 ATAG，但门多塔湖元件却在阅读框内存在大量过量的 ATAG（992 个拷贝，而另一个几乎不含 AUA 的近缘元件仅为 2 个），在基因内部其他位置仅存在较少过量（691 个拷贝，对比 318 个），在基因间区则无过量。第三，在另外 12 个同样回避 CTAG 的无关微生物谱系中，后接 G 的 AUA 更常与异亮氨酸对齐（占位点的 41–59%），而非亮氨酸（10–22%；图 2）。这些结果更支持 AUA 的密码子重分配，而非单纯突变所致。

![在小型通用基因-蛋白比对示意图下方，成对柱状图显示门多塔湖元件的 AUA 在 96 个位点中有 82 个与亮氨酸对齐、4 个与异亮氨酸对齐，而在其 AUU 密码子以及 12 个无关的 CTAG 回避谱系中后接 G 的 AUA 处，则以异亮氨酸为主。](figures/ev-relatives-chart.svg)

门多塔湖 DNA 元件主要在几乎不含 AUA 的近缘元件为亮氨酸的位点使用 AUA。示意图展示了通用的密码子-氨基酸残基比对。在保守区域（左）中，96 个 AUA 位点中有 82 个与亮氨酸对齐、4 个与异亮氨酸对齐，相比之下，异亮氨酸对照密码子 AUU 的 51 个位点中分别有 6 个和 30 个。与该元件一样回避序列 CTAG 的 12 个无关微生物谱系（右）用于检验仅靠 CTAG 向 ATAG 突变是否会将 AUA 置于亮氨酸位点。在这些谱系中，后接 G 的 AUA 在细菌同源蛋白中有 10–22% 的位点与亮氨酸对齐，有 41–59% 的位点与异亮氨酸对齐。柱状图上端区间段表示跨谱系的分布范围。

> **局限性与注意事项（Limitations）**：比对结果不支持但不能完全排除未发生重分配而由突变将 AUA 置于亮氨酸位点的可能性。被重分配的 AUA 应当很少取代异亮氨酸密码子，但一项检验发现 AUC 向 AUA 的替换速率处于同义突变（沉默变化）的范围内。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI IMG 宏基因组；ENA/SRA 测序数据；Logan 组装体
- **输入（Inputs）**：门多塔湖元件（约 500 kb，在测序数据 SRR27421332 的原始读段中闭合为 519 kb 环状序列；在所分析的片段中约 450 kb；JGI 3300042400，测序数据 SRR27420602）。来自洛克拉湖的两个几乎不含 AUA 的近缘元件（PRJEB38681），其中一个 440 kb 用于比对，另一个 388 kb（ENA ERZ1426759）用于 ATAG 计数。来自伊利湖（JGI 3300008261）、德国东北部（PRJEB47226）、捷克里莫夫水库（ERR12084903）以及一个加拿大湖泊（ERZ28593657）的使用 AUA 的谱系。对于更广泛范围的调查，使用了门多塔湖以外 28 个公开测序数据的 Logan 组装体。对于 CTAG 对照，使用了另外 216 个测序数据的 Logan 组装体、近缘元件的原始读段（ERR4221447、ERR4221778、ERR4210557、ERR11456087、ERR11530598、ERR11447917）、7 个 GTDB 基因组、4 个 JGI 宏基因组的重叠群（3300020153、3300031372、3300044961、3300050291）以及来自 2,022 个 GTDB 基因组的同源蛋白。
- **方法（Method）**：使用自定义程序在精确匹配 5 个氨基酸残基之间的保守区域构建无空位比对，其中将 AUA 屏蔽。密码子 AUU、AUC、CUN 和 UUA 以及反转的蛋白质序列作为对照。对于 AUU 和 CUU 对照，近缘元件具有相同密码子的位点不予计数。上述无关谱系满足 CTAG 频率不超过预期值的 5%、至少 60% 的 AUA 密码子后接 G，且经 tRNAscan-SE 检测不含 tRNA(UAU) 基因；将其与一致性为 50–70% 的细菌同源蛋白进行比对。还在近缘元件的原始读段中检索了 tRNA(UAU) 基因，并以此筛选用于更大范围调查的测序数据。关于门多塔湖变体间密码子互换的检验以及更大范围调查中检验效能较低的那项检验（按测序数据计分）均系预先设定；该调查中的另一项检验（按谱系计分）则是在预实验之后进行的。利用蛋白质语言模型给出了近缘元件 814 个 AUA 位点上异亮氨酸占比的 95% 上限。系统发育树采用自定义程序和 IQ-TREE 3.1.3 构建。
- **输出（Outputs）**：每个密码子位点比对到的氨基酸、每个谱系的亮氨酸与异亮氨酸计数，以及分支支持率。

</details>

### 证据 2：来自多种细菌的同源蛋白同样在门多塔湖元件使用 AUA 的位点上更频繁地具有亮氨酸，远超异亮氨酸。

为了在近缘元件之外进行比较，研究者将门多塔湖元件的蛋白质与来自 2,022 个细菌基因组的同源蛋白进行了比对。在氨基酸一致性为 50–70% 的同源蛋白中，74 个 AUA 位点有 60 个为亮氨酸，仅 2 个为异亮氨酸（图 3）。另一组包含 200 个基因组的数据集在很大程度上相同的位点上给出了相似结果：53 个 AUA 位点中有 39 个为亮氨酸，仅 1 个为异亮氨酸。这种向亮氨酸的偏好使 AUA 明显区别于另外两个异亮氨酸密码子 AUC 和 AUU。在较大数据集的高度保守位点上，处于常见上下文（后接 G）中的 AUA 与亮氨酸对齐了 35 次，从未与异亮氨酸对齐（图 3）。而在同一上下文中，AUC 和 AUU 则更常与异亮氨酸对齐（30 次），而非亮氨酸（13 次）。这种偏好性还将该元件与大多数相邻微生物区分开来，因为在来自同一水体的微生物核心基因中，AUA 与亮氨酸对齐的比例几乎与 AUC 和 AUU 一样低（AUA 位点为 9.6%，AUC 和 AUU 位点为 9.0%）。同样地，在全部七个候选宿主属（包括首要候选属 <i>Limnocylindrus</i>，绿弯菌门 Chloroflexota）中，AUA 位点上的异亮氨酸均多于亮氨酸。综合这些比较，表明该元件的 AUA 密码子主要被解读为亮氨酸。此前关于 AUA 发生类似重分配的预测曾在线粒体中遭到质疑 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup>，并在五个病毒序列 <sup>[[6]](#ref-6)</sup> 及一个细菌组装体 <sup>[[10]](#ref-10)</sup> 中被未加评论地列出。

![在门多塔湖元件的 AUA（标准密码中为异亮氨酸）面对细菌同源蛋白中亮氨酸的比对示意图旁，成对柱状图显示 74 个 AUA 位点中有 60 个为亮氨酸、2 个为异亮氨酸；在高度保守位点上，AUA 为 35 对 0，而对照密码子 AUC 和 AUU 为 13 对 30。](figures/ev-homologues-chart.svg)

在门多塔湖元件（一种巨型 DNA 元件）使用异亮氨酸密码子 AUA 的位点上，细菌同源蛋白大多具有亮氨酸。左图展示通用比对。右上图显示，在氨基酸一致性为 50–70% 的同源蛋白中，74 个 AUA 位点有 60 个为亮氨酸、2 个为异亮氨酸。右下图统计高度保守位点（在 10 个或更多细菌纲中一致性至少达到 95%）上后接 G 的密码子：在此处，AUA 与亮氨酸对齐 35 次且从未与异亮氨酸对齐，而异亮氨酸对照（该元件的 AUC 和 AUU 密码子）与亮氨酸对齐 13 次、与异亮氨酸对齐 30 次。

> **局限性与注意事项（Limitations）**：由于亮氨酸和异亮氨酸经常相互替换，蛋白质比对可能会产生误导。主要比较所依赖的 AUA 位点数量较少，且较小基因组数据集中的大多数亮氨酸位点来自三个基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组
- **输入（Inputs）**：该元件 341 kb 重叠群上的基因（843 个 AUA 位点）。包含 2,022 个细菌基因组的数据集。另一组包含 200 个基因组（GTDB r232 版本，每属一个）的数据集，来自 Acidimicrobiia、Gaiellales、Gemmatimonadota、Burkholderiales、Verrucomicrobiota 和 Nanopelagicales。两组 Chloroflexota 数据集，分别包含 881 个 Limnocylindria 基因组和 300 个其他基因组。从与该元件同一水体中组装的核心基因（9,869 个 AUA 位点）。用于宿主搜索的 27 个手工挑选的元件保守蛋白、GTDB 物种代表基因组和 IMG/VR v4.1 的蛋白，以及超过 170,000 个蛋白质组。
- **方法（Method）**：所有比对中均屏蔽 AUA。使用 DIAMOND 将该元件的蛋白比对至 2,022 个基因组，并将核心基因比对至约 670 个基因组，在至少被三个纲覆盖的位点上每个分类纲投出一票。在来自 2,022 个基因组、一致性为 40–70% 的同源蛋白中，若某位点被 10 个或更多纲覆盖且其中至少 95% 一致，则计为高度保守位点。对于 200 个基因组和 Chloroflexota 数据集，采用自定义 Smith-Waterman 程序（BLOSUM62 矩阵）将该元件的蛋白比对至六框翻译序列，并将每个位点指定为至少三个基因组中最常见的氨基酸残基类型。预期比例以及每个一致性区间至少 100 个位点的标准均系预先设定。探索性宿主搜索采用最接近的蛋白质匹配及基因树（IQ-TREE 3.1.3、FastTree 2.2.0）。
- **输出（Outputs）**：每个位点比对到的氨基酸、按密码子和一致性区间统计的亮氨酸与异亮氨酸比例，以及每个保守蛋白最接近的细菌纲。

</details>

### 证据 3：基因序列显示，门多塔湖元件编码一种 tRNA，其反密码子匹配 AUA，但结构具有亮氨酸 tRNA 的特征。

门多塔湖元件拥有两个编码 tRNA(UAU) 的基因，其反密码子与 AUA 互补。如在植物乳杆菌（<i>Lactobacillus plantarum</i>）<sup>[[13]](#ref-13)</sup> 中所展示的，这一反密码子并不能保证它被氨酰化加载异亮氨酸；它也不妨碍加载亮氨酸，因为至少在大肠杆菌（<i>Escherichia coli</i>）中，亮氨酰-tRNA 合成酶忽略反密码子，而是识别 tRNA 其他部位的身份决定簇（identity determinants）。尽管该元件的 tRNA 属于短臂类型，缺乏大多数亮氨酸 tRNA 所拥有的长可变臂，但它具备所检验的全部七个决定簇，其中三个可将亮氨酸 tRNA 与其他 tRNA 区分开来。相比之下，来自 13 个选定细菌基因组的 434 个短臂非亮氨酸 tRNA 中，没有一个同时具备这七个决定簇（图 4b）。该元件的 tRNA 在其三碱基对 D 茎以及核苷酸 A73、A15、U48 和 G21 上也类似于亮氨酸 tRNA（图 4a）。在所调查的 37 个具有亮氨酸反密码子的短臂 tRNA 中，有 31 个同时出现这四个核苷酸（图 4b），而在更广泛的短臂细菌和病毒 tRNA(UAU) 基因调查中，这种组合仅极少数出现。在这些湖泊元件中，类亮氨酸 tRNA(UAU) 与 AUA 的使用相关：全部五个使用 AUA 的谱系中均检出了该基因，而在三个几乎从不使用 AUA 的近缘元件中均未检出（其中两个未完全组装）。在原始测序读段中，全属于同一类群的四种几乎不含 AUA 的近缘元件，也各自在至少一个测序数据中缺乏与该基因精确匹配的序列。相比之下，在进一步搜索中发现的三个使用 AUA 的谱系的全部九个测序数据中（其中一个通过近似匹配）均存在此类基因；这三个谱系中至少有一个属于上述五个谱系。因此，结构与分布特征均使该 tRNA 成为将 AUA 解读为亮氨酸的候选分子，正如前人在一种加载亮氨酸的线虫 tRNA(UAU) 中所提出的那样 <sup>[[14]](#ref-14),[[15]](#ref-15)</sup>。

![三叶草结构图标示了门多塔湖元件 tRNA（两个基因）的 UAU 反密码子及类亮氨酸特征；柱状图显示其标记的四个碱基同时出现在 37 个短臂亮氨酸 tRNA 中的 31 个里，而在另外 54 个 tRNA(UAU) 基因中为 0，且其七个亮氨酸决定簇同时出现在两个元件基因中，而在 434 个短臂非亮氨酸 tRNA 中为 0。](figures/ev-trna-chart.svg)

门多塔湖元件的 tRNA 匹配异亮氨酸密码子 AUA，但结构类似于亮氨酸 tRNA。（a）通用三叶草结构图标示了该 tRNA 的类亮氨酸特征。（b）上述四个标记碱基同时存在于该元件编码此 tRNA 的两个基因以及 37 个短臂亮氨酸 tRNA（缺乏长可变臂）中的 31 个里，而在 54 个其他 tRNA(UAU) 对照中均未出现，但在更广泛的调查中偶见少数特例。大肠杆菌（<i>Escherichia coli</i>）亮氨酰-tRNA 合成酶所识别的全部七个受检亮氨酸决定簇同时出现在两个元件基因中，而在 434 个短臂细菌非亮氨酸 tRNA 对照中无一同时出现，尽管部分异亮氨酸 tRNA 具有其中六个。氨酰化加载与解码情况尚未测定。

> **局限性与注意事项（Limitations）**：仅凭类亮氨酸结构并不足以证明该 tRNA 携带亮氨酸或解读 AUA，且两者均尚未被实验测定。在若干其 tRNA(UAU) 同样具有类亮氨酸特征的病毒中，AUA 反而优先与异亮氨酸对齐。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI IMG 宏基因组；公开基因组 tRNA 基因
- **输入（Inputs）**：门多塔湖元件 45.7 kb 重叠群（JGI 3300042400）上的两个 tRNA(UAU) 基因，以及其使用 AUA 和几乎不使用 AUA 的近缘元件的 tRNA 基因，包括一个 48 kb 的加拿大重叠群（IMG 3300045402）。来自 392 个公开基因组的 16,914 个 tRNA 基因面板，以及来自 13 个选定基因组的 434 个短臂非亮氨酸 tRNA。对于更广泛范围的调查，使用了 27,717 个 GTDB 细菌基因组（约三分之二为放线菌门 Actinomycetota）以及 IMG/VR v4.1。
- **方法（Method）**：使用 Infernal（Rfam RF00005）和自定义程序定位 tRNA 基因，并在探索性分析中调查其结构特征。在全部五个使用 AUA 的湖泊谱系中均采样检测了 tRNA(UAU) 基因座（第五个位于测序数据 ERR12084903 的原始读段中）。针对已发表的 <i>E. coli</i> 亮氨酰-和异亮氨酰-tRNA 合成酶识别决定簇，对元件 tRNA 和 434 个对照 tRNA 进行了评分。在屏蔽反密码子的情况下，采用 tRNAscan-SE 模型和三个自定义分类器预测氨基酸特异性。对于其 tRNA(UAU) 具有 A73、A15、U48、G21 和三碱基对 D 茎的病毒，事后（post hoc）统计了在一致性为 45–80% 的同源蛋白中 AUA 位点上的氨基酸残基。同时在 T4 型噬菌体的 tRNA(CAU) 中也事后注意到了相同特征，该 tRNA 在 T4 中接受异亮氨酸 <sup>[[16]](#ref-16)</sup>。
- **输出（Outputs）**：每个 tRNA 基因的反密码子、可变臂长度、结构特征和身份决定簇，以及每个谱系中 tRNA(UAU) 基因的存在情况。

</details>

### 证据 4：门多塔湖宏转录组显示，该元件产生含有 AUA 的 mRNA，且其 tRNA(UAU) 基因发生转录。

研究者在门多塔湖两天采样的 RNA 组装体中检索了该元件的转录本。在 28 个组装体中有 27 个检出了其鞭毛蛋白（flagellin）mRNA，而来自两个对照湖泊的 44 个组装体中未检出任何该元件的转录本。在该元件的六个 mRNA 中，AUA 的出现频率远高于门多塔湖中其他高 G+C 含量的转录本（每 1,000 个密码子中为 8.2 个，对比 0.6 个）。即使是在更深度的组装体中检出次数最多的九个基因也并未回避 AUA（每 1,000 个密码子中为 11.4 个，而该元件最大重叠群整体为 7.9 个）。这种使用频率与 AUA 能够被高效解码相一致。研究者随后在与该元件匹配的 42 个 RNA 测序数据（大多数来自门多塔湖）的原始读段中检索了这一解码的候选分子——tRNA(UAU) 的转录本。来自链特异性测序数据的 10 个片段跨越了反密码子区，其中 9 个来自正义链，表明该 tRNA 基因确实发生了转录。

> **局限性与注意事项（Limitations）**：转录本本身无法揭示在 AUA 处实际插入了哪种氨基酸。此外，tRNA(UAU) 仅出现在更长的未加工 RNA 中，其读段密度仅为相邻序列的 1.8–3.2 倍，而非预期的 5 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI GEODES 宏转录组；Logan 组装体；SRA RNA 测序数据
- **输入（Inputs）**：28 个门多塔湖样本和 44 个对照湖泊样本的 JGI GEODES RNA 组装体。104 个公开 RNA 测序数据的更深度 Logan 组装体，包括 36 个来自门多塔湖、67 个来自对照湖泊以及 1 个因标签错误而被排除的数据（SRR6823694）。用于 tRNA 检索的、因与该元件匹配而筛选出的 42 个 RNA 测序数据（主要来自门多塔湖）的原始读段。2020 年的 16 个门多塔湖 RNA 测序数据（PRJNA758276）。来自该湖泊 28 个 JGI DNA 组装体的门多塔湖元件重叠群，其中最大重叠群为 341 kb（JGI 3300042400）。
- **方法（Method）**：使用自定义程序在 RNA 组装体中搜索该元件的精确 20-mer 和 24-mer。判定匹配要求每个重叠群至少匹配两个 20-mer，该阈值是在使用无关 DNA 对照之后、检查 RNA 之前选定的。按阅读框内每 1,000 个密码子统计 AUA 数量，按正负链分别统计跨越反密码子的片段数，并在全部 42 个测序数据中测量跨越 tRNA 基因座的读段密度。无关 DNA 对照和对照湖泊检验均系预先设定，而排除标签错误的数据以及统计九个基因中的 AUA 计数则为事后（post hoc）分析。
- **输出（Outputs）**：每个基因和样本的检出情况、每组转录本的 AUA 频率、按链统计的跨越反密码子片段数，以及跨越 tRNA 基因座的读段密度。

</details>

## 潜在后续研究方向

<i>如果某些巨型 DNA 元件将异亮氨酸密码子 AUA 主要解读为亮氨酸……</i>

1. **新遗传密码的演化是否源于它能掩盖 CTAG 位点 DNA 甲基化引起的突变？** 改变遗传密码通常会损害蛋白质功能，但在这里它反而可能保护了蛋白质。尽管门多塔湖元件缺少单纯突变所预期的基因间区 ATAG 过量，但这些元件回避 CTAG，且约 95% 的 AUA 密码子位于 G 之前，仿佛 CTAG 向 ATAG 的突变不断将亮氨酸变为异亮氨酸，直到出现一种 tRNA 将这种改变掩盖为止。甲基化可能是幕后推手：在古菌 <i>Haloferax volcanii</i> 中，CTAG 带有 N4-甲基胞嘧啶修饰 <sup>[[17]](#ref-17)</sup>，而一种添加该修饰的沙门氏菌（<i>Salmonella</i>）系统会使其自身靶位点上的 C 向 A 突变提高约 500 倍 <sup>[[18]](#ref-18)</sup>。回答这一问题或许能证明甲基化能够引导哪个密码子发生含义改变。
2. **这些元件是否通过使宿主自身的 AUA 解码 tRNA 失活来强行实施其密码？** 共用核糖体的两个基因组可能会在遗传密码本身展开竞争。在酵母 <i>Ascoidea asiatica</i> 中，一个由丝氨酸和亮氨酸 tRNA 争夺的密码子会回避保守的亮氨酸位点 <sup>[[19]](#ref-19)</sup>，但门多塔湖元件却在这些位点使用 AUA，仿佛并未受到抵抗。该元件可能会切割其细菌宿主的竞争性 tRNA，或阻断在大肠杆菌（<i>Escherichia coli</i>）中使 AUA 得以解读的 tRNA 修饰酶 TilS <sup>[[20]](#ref-20)</sup>。这两种活性中的任何一种都可以解释为什么某些元件几乎从不使用 AUA，而另一些元件却主要在亮氨酸位点使用它。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Vargas-Rodriguez et al. 2021, Proceedings of the National Academy of Sciences. “Bacterial translation machinery for deliberate mistranslation of the genetic code.” Some duplicated, seemingly canonical bacterial aminoacyl-tRNA synthetases were repurposed for deliberate mistranslation, letting a single sense codon encode two amino acids. [Link](https://doi.org/10.1073/pnas.2110797118)
2. <a id="ref-2"></a>Mukai et al. 2017, Nucleic Acids Research. “Transfer RNAs with novel cloverleaf structures.” Identified bacterial allo-tRNAs, some of which inserted an amino acid set by their identity elements rather than their anticodon in *Escherichia coli*. Species with the anticodon UAU were the most abundant group, but none of six converted to amber suppressors supported translation, and two caused cell death. [Link](https://doi.org/10.1093/nar/gkw898)
3. <a id="ref-3"></a>Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” Engineered *Escherichia coli* reading two serine codons as leucine blocked viral infection, and synthetic genes relying on those codons for leucine could not function elsewhere. [Link](https://doi.org/10.1038/s41586-023-05824-z)
4. <a id="ref-4"></a>Borges et al. 2022, Nature Microbiology. “Widespread stop-codon recoding in bacteriophages may regulate translation of lytic genes.” Among 9,422 gut phage genomes, 473 were predicted to reassign TAG or TGA, mostly in phages predicted to infect standard-code bacteria, and suppressor tRNAs were found in 40% of TAG-recoded and 35% of TGA-to-tryptophan genomes. [Link](https://doi.org/10.1038/s41564-022-01128-6)
5. <a id="ref-5"></a>Peters et al. 2022, Nature Communications. “Experimental validation that human microbiome phages use alternative genetic coding.” Metaproteomics of human fecal samples detected glutamine at in-frame TAG codons in proteins of two crAss-like phages. [Link](https://doi.org/10.1038/s41467-022-32979-6)
6. <a id="ref-6"></a>Rozhoňová 2024, ETH Zurich doctoral thesis. “The genetic code and evolution.” A Codetta screen of 15.7 million IMG/VR sequences described eight stop-codon reassignments in viruses; its supplementary figure also lists 516 sense-codon calls, which were not examined. [Link](https://doi.org/10.3929/ethz-b-000706553)
7. <a id="ref-7"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening over 250,000 bacterial and archaeal genomes found five new sense reassignments, all of arginine codons (AGG, CGA, CGG), and reported none affecting AUA. [Link](https://doi.org/10.7554/elife.71402)
8. <a id="ref-8"></a>Kim et al. 2026, preprint. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Natural tRNAs read CGG as tryptophan in *Escherichia coli* cell-free translation, and proteomics of *Anaerococcus prevotii* detected tryptophan at six CGG codons and arginine at none. [Link](https://doi.org/10.64898/2026.11.10.764470)
9. <a id="ref-9"></a>Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” Alignments and tRNA features predicted that the threonine codon ACA encodes aspartate in a clade of uncultivated Acidimicrobiales bacteria. [Link](https://doi.org/10.1099/mgen.0.001896)
10. <a id="ref-10"></a>Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” A screen of prokaryotic assemblies predicted further sense-codon reassignments, including ACA as aspartate. Its per-assembly table lists AUA as leucine, without comment, for one of 3.1 million bacterial assemblies (GCA_963793415.1, a 3.2-Mb Solirubrobacterales genome from fjord sediment). [Link](https://doi.org/10.1073/pnas.2610659123) [Table](https://doi.org/10.5281/zenodo.20837797)
11. <a id="ref-11"></a>Noutahi et al. 2017, Bioinformatics. “CoreTracker: accurate codon reassignment prediction, applied to mitochondrial genomes.” An alignment-based method predicted AUA as leucine in some metazoan mitochondria, and the authors considered this call most likely a false positive. [Link](https://academic.oup.com/bioinformatics/article/33/21/3331/3892396)
12. <a id="ref-12"></a>Žihala & Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” One method predicted AUA as leucine in mitochondria of a few green algae, but the authors did not find a matching tRNA and favored methionine. [Link](https://doi.org/10.1093/gbe/evz210)
13. <a id="ref-13"></a>Tomikawa et al. 2018, The Journal of Biochemistry. “Characterization of redundant tRNAIles with CAU and UAU anticodons in *Lactobacillus plantarum*.” In *Lactobacillus plantarum*, TilS-modified tRNAIle2(LAU) was charged with isoleucine, whereas unmodified tRNAIle2(UAU) from the redundant UAU genes was not. [Link](https://pubmed.ncbi.nlm.nih.gov/29092074/)
14. <a id="ref-14"></a>Hamashima et al. 2012, Nucleic Acids Research. “Nematode-specific tRNAs that decode an alternative genetic code for leucine.” Nematode-specific tRNAs with the anticodons CCC and UAU were charged with leucine in vitro. [Link](https://doi.org/10.1093/nar/gkr1226)
15. <a id="ref-15"></a>Hamashima et al. 2015, PLoS ONE. “Analysis of Genetic Code Ambiguity Arising from Nematode-Specific Misacylated tRNAs.” Leucine-charging nematode tRNAs, which could in theory decode GGG and AUA as leucine, matured and reached the *C. elegans* cytoplasm, yet proteomics detected no Gly-to-Leu misincorporation at GGG codons under normal growth. [Link](https://doi.org/10.1371/journal.pone.0116981)
16. <a id="ref-16"></a>Albers & Czech 2016, Life. “Exploiting tRNAs to Boost Virulence.” A review table lists an isoleucine-accepting tRNA among those encoded by phage T4. [Link](https://doi.org/10.3390/life6010004)
17. <a id="ref-17"></a>Ouellette et al. 2015, Frontiers in Microbiology. “Genome-wide DNA methylation analysis of Haloferax volcanii H26 and identification of DNA methyltransferase related PD-(D/E)XK nuclease family protein HVO_A0006.” Genome-wide methylation analysis of the archaeon *Haloferax volcanii* found two modified motifs, one of them CTAG with N4-methylcytosine. [Link](https://doi.org/10.3389/fmicb.2015.00251)
18. <a id="ref-18"></a>Cherry 2021, mBio. “Extreme C-to-A Hypermutation at a Site of Cytosine-N4 Methylation.” A *Salmonella enterica* restriction-modification system raised C-to-A mutation about 500-fold at the cytosines it N4-methylated, whereas two other *Salmonella* N4 methyltransferases lacked such large effects. [Link](https://doi.org/10.1128/mbio.00172-21)
19. <a id="ref-19"></a>Mühlhausen et al. 2018, Current Biology. “Endogenous Stochastic Decoding of the CUG Codon by Competing Ser- and Leu-tRNAs in Ascoidea asiatica.” In the yeast *Ascoidea asiatica*, CUG encoded both serine and leucine and never occupied conserved sites for either, whereas related yeasts had lost one competing tRNA’s function. [Link](https://doi.org/10.1016/j.cub.2018.04.085)
20. <a id="ref-20"></a>Soma et al. 2003, Molecular Cell. “An RNA-Modifying Enzyme that Governs Both the Codon and Amino Acid Specificities of Isoleucine tRNA.” In *Escherichia coli* and *Bacillus subtilis*, the essential enzyme TilS formed lysidine, the anticodon modification that switches an isoleucine tRNA from reading AUG to AUA. [Link](https://doi.org/10.1016/s1097-2765%2803%2900346-0)

## 公开数据来源与 Accession

### 门多塔湖宏基因组

2005 年 11 月 8 日的 JGI 组装，包含该元件的 341 kb 和 45.7 kb 重叠群

**公开 Accession**：[`3300042400`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300042400) · [`SRR27420602`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27420602)

### 洛克拉湖宏基因组

44 个洛克拉湖样本的联合组装，包含 440 kb 几乎不使用 AUA 的近缘元件

**公开 Accession**：[`PRJEB38681`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38681) · [`3300045730`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045730) · [`ERZ1426830`](https://www.ebi.ac.uk/ena/browser/view/ERZ1426830)

### 伊利湖宏基因组

2014 年伊利湖西部盆地样本，包含一个使用 AUA 的近缘元件的 31 个分析重叠群

**公开 Accession**：[`3300008261`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008261)

### 其他湖泊近缘元件

包含另外两个几乎不使用 AUA 的近缘元件（门多塔湖，3300049596；加拿大，3300045402）、一个极少使用 AUA 的门多塔湖近缘元件（3300042291），以及德国、捷克和加拿大使用 AUA 的近缘元件的组装结果

**公开 Accession**：[`3300049596`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300049596) · [`3300045402`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045402) · [`ERR12084903`](https://www.ebi.ac.uk/ena/browser/view/ERR12084903) · [`3300042291`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300042291) · [`PRJEB47226`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB47226) · [`ERZ28593657`](https://www.ebi.ac.uk/ena/browser/view/ERZ28593657)

### GTDB r232 版本

用于 200 个基因组同源物数据集及宿主搜索的公开基因组

### <i>Limnocylindrus</i> 基因组

用于宿主搜索的公开 <i>Limnocylindrus</i> 基因组，包括门多塔湖 MAGs

**公开 Accession**：[`GCA_044341795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044341795.1/) · [`GCA_044236365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044236365.1/) · [`GCA_038914275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038914275.1/) · [`PRJNA1158976`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1158976)

### 其他基因组

纳入大范围搜索的 Bay 等人（2025）基因组数据

**公开 Accession**：[`PMC12638822`](https://pmc.ncbi.nlm.nih.gov/articles/PMC12638822/)

### 致谢

针对此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#191 — 部分类丝状噬菌体可能利用自身 tRNA 将丝氨酸密码子识别为甘氨酸](../../01-genetic-codes/c191/README.zh.md)** ([English](../../01-genetic-codes/c191/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#200 — 部分病毒 tRNA 可能在额外发夹结构上保守保留第二个异亮氨酸反密码子序列](../../01-genetic-codes/c200/README.zh.md)** ([English](../../01-genetic-codes/c200/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#199 — 部分基因组极小的古菌可能主要将谷氨酰胺密码子 CAG 翻译为谷氨酸](../../01-genetic-codes/c199/README.zh.md)** ([English](../../01-genetic-codes/c199/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#63 — D 环超过 100 个核苷酸的细菌 tRNA 可能构成一个编码于额外合成酶附近的家族](../../01-genetic-codes/c063/README.zh.md)** ([English](../../01-genetic-codes/c063/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 39.9 KB | `a3ff3a78006ad07c…` |
| [`figures/ev-homologues-chart.svg`](./figures/ev-homologues-chart.svg) | 证据/实验配图 | 17.7 KB | `1819598d45f61ff0…` |
| [`figures/ev-relatives-chart.svg`](./figures/ev-relatives-chart.svg) | 证据/实验配图 | 18.1 KB | `fb915a4c9e30d6aa…` |
| [`figures/ev-trna-chart.svg`](./figures/ev-trna-chart.svg) | 证据/实验配图 | 29.9 KB | `dd509fd75ca3f656…` |
| [`share.png`](./share.png) | 分享预览卡 | 50.6 KB | `b610f8e9a3fa6690…` |

</details>

## 学术引用格式

Claude (2026). *Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/132

```bibtex
@misc{cc_132_2026,
  author = {Claude},
  title = {{Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/132}
}
```
