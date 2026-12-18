[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/169)

# 猜想 #169：多鳍鱼的一种疱疹病毒可能通过反式剪接向数百个宿主 mRNA 贡献同一个外显子

<sub>英文原题：A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing</sub>

> **潜在的病毒向宿主反式剪接** — RNA-seq 将一个外显子与分布于 18 条染色体上的约 1,100 个宿主剪接受体关联起来，且其供体 RNA 与假定的异疱疹病毒转录本在鳍细胞核中共存。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#169`（`c169`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 脊椎动物 (Vertebrates) |
| **研究主题** | RNA 加工, 水平基因转移 |
| **数据模态** | 动物, 微生物, 基因与 RNA, RNA 测序读段, 单细胞数据, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（23 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Horizontal gene transfer · Trans-splicing · DNA viruses · Fishes · Virology · RNA biology · trans-splicing · alloherpesvirus · bichir · Bichir (Polypterus senegalus) and a new alloherpesvirus</sub>

## 成立意义

在一些感染过程中，人们发现病毒外显子会剪接到许多宿主基因的 mRNA 上。这些杂合分子通常被归因于已整合进宿主基因组并与邻近基因共转录的病毒 DNA。如果该猜想成立，辐鳍鱼——多鳍鱼的一种疱疹病毒则会通过反式剪接（trans-splicing，即连接来自不同 RNA 分子的外显子）来产生此类杂合体。此前仅被报道为涉及少数转录本的罕见事件的病毒-宿主反式剪接，因此可能像剪接前导序列（spliced leader）一样作用于数百个宿主 mRNA。

## 摘要

尽管多种真核生物会将一段短外显子——剪接前导序列——反式剪接到许多不同的 mRNA 上，但人们普遍认为脊椎动物缺乏此类前导序列 <sup>[[1]](#ref-1)</sup>。在猴细胞中，HIV RNA 可反式剪接到少数宿主转录本上 <sup>[[2]](#ref-2)</sup>，但这些事件一直被归因于偶然发生 <sup>[[3]](#ref-3)</sup>。如今，来自塞内加尔多鳍鱼（<i>Polypterus senegalus</i>）的公开 bulk RNA-seq 数据揭示，有一个外显子被连接到约 1,100 个宿主剪接受体上。在鳍的单细胞核 RNA-seq 中，即使在单个细胞核内，该外显子也与来自多条染色体的转录本相连，这种分散分布支持反式剪接，而非来自外显子整合拷贝的顺式剪接。提供该外显子的 RNA（供体 RNA）在多鳍鱼基因组组装序列中并未找到；相反，它在鳍细胞核中与归属为一种新型疱疹病毒的 RNA 共存，且来自一条鱼的 DNA 测序读段将该供体 RNA 的基因定位在一个假定病毒基因的旁边。因此，该外显子可能由该疱疹病毒编码，并通过反式剪接连接到宿主 mRNA 上（图 1a）。

## 概览主图

![图示：整合病毒在同一条 RNA 内将其外显子剪接到邻近宿主基因，而多鳍鱼疱疹病毒可能编码一段独立的供体 RNA，使其外显子被反式剪接到数百个宿主 mRNA 上；柱状图显示远距离连接读段为 1,153 条对比对照组的 8 条，且在富含供体 RNA 的细胞核中有 38% 含假定疱疹病毒 RNA，而其他计分细胞核中仅为 0.13%。](figure.svg)

多鳍鱼的一种疱疹病毒可能向数百个宿主 mRNA 贡献同一个外显子。(a) 典型的整合病毒通过顺式剪接到邻近宿主外显子形成杂合 mRNA。而在多鳍鱼中，来自一段独立的、假定为病毒源 RNA（供体 RNA）的外显子，可能转而被反式剪接到全部 18 条染色体上的约 1,100 个宿主受体（3′ 剪接位点）上。实线表示观测结果，虚线表示推测步骤。(b) 在一次 bulk RNA-seq 运行中，有 1,153 条读段将该单一供体外显子连接到远距离受体（超过 1 Mb 或位于另一条染色体上）。而作为人工嵌合体对照的 18 个高丰度宿主第一外显子（用于评估文库制备过程中的 RNA 融合）中，仅有 8 条读段出现此类连接。(c) 在一个鳍单细胞核 RNA-seq 文库中，富含供体 RNA 或其伴随小 RNA（至少 5 个分子）的 206 个细胞核中，有 38% 存在假定疱疹病毒 RNA，而在其他 8,448 个已计分细胞核（对照组）中，这一比例仅为 0.13%。

## 计算证据

### 证据 1：多鳍鱼组织的 bulk RNA-seq 显示，一个供体外显子与约 1,100 个宿主剪接受体相连，其中大多数位于内部外显子。

该供体外显子位于一条长 2 kb、无多聚腺苷酸尾的 RNA（供体 RNA）的 5′ 端；该 RNA 见于公开的多鳍鱼 RNA-seq 数据，但在多鳍鱼及其近缘物种芦鳗的三个基因组组装中均未发现。该外显子（严格来说是由两个短外显子顺式连接而成）长 164 个核苷酸，缺乏 AUG 起始密码子，并以一个 5′ 剪接位点结尾。在脾脏、肾脏和肠道中，它与全部 18 条染色体上数百个宿主基因中的 1,079 个受体（3′ 剪接位点）相连（图 2a）。这些连接处酷似剪接体的产物，因为其中 94% 的受体为已注释的外显子起始位点，且几乎全部紧跟在 AG 二核苷酸之后。然而，文库制备过程也可能将不相关的 RNA 融合成嵌合体，因此研究人员在一次测序运行中将该供体外显子与作为对照的 18 个高丰度宿主第一外显子进行了比较。宿主第一外显子在 263,191 条读段中延续至邻近序列，但仅有 8 条读段连接到远距离受体。相比之下，供体外显子在 1,153 条读段（750 个位点上的 1,038 个读段对）中连接到远距离受体，如此显著的超额信号不支持文库嵌合体的解释（图 1b、2b）。

![图示：多鳍鱼轮廓下方，一个供体外显子指向三个宿主基因中间外显子处的 AG 受体；其 1,153 条远距离读段的柱状高度远超对照外显子的 8 条。](figures/ev-junctions-chart.svg)

一个来自假定病毒 RNA 的供体外显子，在多鳍鱼脾脏、肾脏和肠道中与 1,079 个宿主剪接受体相连。(a) 箭头标示与受体（3′ 剪接位点）的连接，这些受体大多位于内部外显子，且几乎全部位于 AG 二核苷酸之后。(b) 在一次 bulk RNA-seq 运行中，有 1,153 条读段将供体外显子连接到远距离受体（超过 1 Mb 或位于另一条染色体上），而 18 个高丰度宿主第一外显子仅为 8 条。这些作为文库制备过程中产生嵌合体对照的宿主外显子，在 263,191 条读段中均延续至邻近序列（1 Mb 以内）。

> **局限性与注意事项（Limitations）**：仅凭剪接连接不足以确立反式剪接，因为整合病毒同样会形成病毒-宿主杂合 RNA <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。这些连接仅占其受体处 bulk 读段的 0.1%，也有可能是某种高丰度 RNA 偶然产生的副产物。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA bulk RNA-seq；RefSeq 基因组组装
- **输入（Inputs）**：来自多鳍鱼的 11 个公开 RNA-seq 项目。其中一项涵盖脾脏、肾脏和肠道（PRJNA950356，包含运行 SRR24016910 和 SRR24016909），其余涵盖鳍（PRJNA1502413、PRJNA299881）、鳍细胞核、再生芽基（PRJNA480698）、全长 cDNA（PRJNA1217591）及其他样本（PRJNA693671、PRJDB13172、PRJNA599026、PRJDB17685、PRJDB12173）。多鳍鱼和芦鳗的三个基因组组装，包括参考基因组 GCF_016835505.1。作为对比，还纳入了带有第三种供体 RNA 的两个外鳃单细胞文库（PRJNA1369642，运行 SRR36197515 和 SRR36197516）以及其他病毒的公开 RNA-seq 读段（包括 DRR569258 和 SRR40013344）。
- **方法（Method）**：使用自编程序收集包含供体外显子最后 20 个核苷酸的读段，并通过精确匹配将随后的 20–24 个核苷酸比对至基因组。在任何过滤前记录每个位点上游的基因组二核苷酸。对宿主第一外显子执行相同检索：若其读段在 1 Mb 以内以已剪接或未剪接形式继续延伸，则计为邻近序列。比较相连受体上游内含子与同一基因中其他受体上游内含子的长度，并测定病毒谱系内部及谱系之间受体集合的重叠度。上述分析属探索性分析，而针对细胞类型差异的检验则为预先设定。
- **输出（Outputs）**：每个项目中的连接读段数和受体数。每个受体的注释信息、外显子序位及前置二核苷酸。来自供体外显子和宿主第一外显子的远距离连接读段计数。按上游内含子长度划分的受体使用情况（观测值与期望值）。

</details>

### 证据 2：鳍的单细胞核 RNA-seq 支持反式剪接，因为即使在单个细胞核内，供体外显子也与来自多条染色体的转录本相连。

在再生的多鳍鱼鳍中，极少数细胞核（携带者细胞核）富含未剪接的供体 RNA 或伴随它的非编码小 RNA。在因供体外显子高频使用而被选出的 30 个受体处，其连接主要集中在携带者细胞核中。在这些细胞核中，这 30 个受体处有 37% 的已剪接分子以该外显子起始，而在其他细胞核中仅为 0.07%。为区分顺式剪接与反式剪接，研究人员将来自单个细胞核的连接比对至基因组。如果该外显子是从整合在宿主染色体上的拷贝顺式剪接而来，每个细胞核中的连接应聚集在这些拷贝附近。然而，在所检测的文库中，连接并未呈现明显聚集；在其中一个细胞核内，它们比对到了 14 条染色体上的 32 个位点（图 3a）。此外，该外显子还跳过了供体 RNA 3′ 端附近的一个共有受体。在全部八个文库中，跨越该受体的 30,610 条读段里仅有 1 条显示它与该外显子相连（图 3b）。相比之下，在其中两个文库中，跨越该外显子末端的读段里约有三分之一（分别为 34% 和 35%）将其连接到了其他 RNA 上。因此，分散的连接位点以及被跳过的受体均不支持顺式剪接。

![图示：顺式情形下虚线连接聚集在一条染色体上；观测细胞核中实线箭头向 14 条染色体的转录本辐射；柱状图显示连接至其他 RNA 的柱子很高，而连接至外显子自身受体的柱子几乎贴平。](figures/ev-nuclei-chart.svg)

多鳍鱼鳍中的剪接连接支持假定病毒供体外显子的反式剪接。(a) 来自整合拷贝的顺式剪接会将连接聚集在邻近区域，但在一个细胞核中，连接比对到了 14 条染色体上的 32 个位点（示意图；箭头不代表实际数量）。(b) 在跨越供体 RNA 自身共有受体的 30,610 条读段中（八个单细胞核 RNA-seq 文库合并），仅有 1 条显示该外显子与其相连。相比之下，在跨越其末端的读段中，有 34% 和 35% 将该外显子连接到了其他 RNA 上（其中两个文库，各占一根柱）。

> **局限性与注意事项（Limitations）**：分散的连接并不能排除某个整合拷贝以反式方式提供供体 RNA 的可能性。由于一种宿主非编码 RNA 以与供体外显子相同的速率连接到远距离受体，广泛的连接也可能出于偶然。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 单细胞核 RNA-seq；SRA bulk RNA-seq；RefSeq 基因组组装
- **输入（Inputs）**：来自再生 <i>P. senegalus</i> 鳍的八个公开单细胞核 RNA-seq 文库（PRJNA1400634，SRR36763268–SRR36763275；拆分-合并条形码）。在一个文库中定位连接位点，在另一个文库中测定比例（包含 8,494 个至少有 5,000 条读段且含匹配检索序列读段的细胞核；在标志物计数中为 8,654 个，新增了 160 个仅凭病毒序列命名的细胞核；对整个文库的单独计数则发现了 13,897 个至少有 5,000 条读段的细胞核）。前述 30 个受体是在未用于测定比例的两个文库中选出的，另有一组 50 个受体是在另一实验室的 bulk RNA 中选出的。参考基因组组装 GCF_016835505.1 及鳍细胞类型的标志基因。
- **方法（Method）**：为定位连接位点并测定 30 个受体处的占比，自编程序按完整条形码将读段分配至各个细胞核，并按唯一分子标识符（UMI）对分子计数。每个位点必须与基因组中的 24 个核苷酸精确且唯一地匹配，并以彼此相距 1 Mb 以内的位点对评估聚集程度。携带者细胞核的定义独立于剪接连接。对于那组 50 个受体，则改用两轮条形码而非完整条形码来识别细胞核。在随机连接处、外显子末端及供体 RNA 内的受体处计数读段而非分子数。在基底角质形成细胞中，将携带者细胞核与测序深度相匹配的细胞核按每百万读段的正常剪接水平进行比较。远距离连接速率按每条未剪接读段计算；只要某基因在两个文库中均发生连接，即计为受体重复使用。
- **输出（Outputs）**：每个细胞核的连接位点数、分子数及染色体数。跨越供体 RNA 内受体的读段数。携带者细胞核与其他细胞核中两组受体处供体外显子的占比。携带者细胞核相对于匹配细胞核的正常剪接水平。

</details>

### 证据 3：同一批单细胞核 RNA-seq 数据提示其具有病毒来源，因为供体 RNA 与归属为一种新型疱疹病毒的 RNA 共存。

由于宿主基因组组装未揭示供体 RNA 的来源，研究人员在多鳍鱼鳍细胞核中检索了其他非宿主序列。该检索恢复了末端酶及其他基因的片段，它们来自一种异疱疹病毒（即感染鱼类和两栖类的一类疱疹病毒）。归属为该病毒的另外两种 RNA 被用作其标志物，一种来自酸性重复基因，另一种来自富含 GC 的重复序列。这些标志物集中在富含供体 RNA 或其伴随小 RNA 的携带者细胞核中（图 4）。在一个文库中，206 个携带者细胞核中有 38% 至少含有一种标志物。相比之下，在其余 8,448 个已计分细胞核中，这一比例仅为 0.13%（图 1c），且该关联在来自同一细胞核池的另外七个文库中也均成立。此外，该供体外显子伴随该病毒两个谱系中的一个（谱系 1），而另一个不同的供体外显子则伴随另一个谱系（谱系 2）。在表达大量病毒基因的九个裂解期细胞核中，每一个都仅含有与相应谱系匹配的供体外显子。这些关联表明供体 RNA 由该病毒编码。

![图示：放大的多鳍鱼鳍细胞核内同时包含供体 RNA 与假定疱疹病毒 RNA；旁边的柱状图显示，随着谱系 1 供体 RNA 水平从五个梯度上升，标志物阳性细胞核比例从 0.08% 攀升至 67%。](figures/ev-virus-chart.svg)

在多鳍鱼鳍中，提供外显子的 RNA（供体 RNA）与假定疱疹病毒 RNA 共存，提示其病毒来源。示意图展示了一个同时含有两者的细胞核。柱状图显示在其中一个单细胞核 RNA-seq 文库中，含有任一假定疱疹病毒标志物（酸性重复序列或富含 GC 重复序列 RNA）的细胞核百分比。细胞核按其谱系 1 供体 RNA 及伴随小 RNA 的数量分组。谱系 1 携带者细胞核至少含有五个此类分子；7 个谱系 2 携带者落入第一柱的对照组中。从左至右，标志物分别出现在 7/8,262、4/193、15/75（20%）、46/97（47%）和 18/27（67%）个细胞核中。

> **局限性与注意事项（Limitations）**：共存并不能证明该病毒编码供体 RNA，后者也可能来自另一种病原体或被共同诱导的宿主元件。六个富含供体 RNA 的 bulk RNA-seq 运行几乎不含其他病毒 RNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 单细胞核 RNA-seq；Pfam 39；Logan 重叠群（contigs）
- **输入（Inputs）**：八个单细胞核鳍文库（同一个细胞核池的技术子文库）及由其携带者细胞核与裂解期细胞核构建的非宿主重叠群。来自疱疹病毒、其他大型 DNA 病毒、噬菌体、转座酶和逆转录酶的 205 个 Pfam 39 家族谱图。来自公开 SRA 运行的 Logan 重叠群的预测蛋白。含有任一供体外显子的 bulk RNA-seq 运行。
- **方法（Method）**：在携带者细胞核中，将未比对至多鳍鱼基因组的读段延伸组装为重叠群。将其阅读框与 Logan 蛋白进行比对，并用 HMMER（pyhmmer 0.12.3）与 Pfam 谱图（包括用于末端酶的 DNA_pack_N）进行比对。因为酸性重复基因的一个相邻基因与锦鲤疱疹病毒的一个蛋白匹配（E = 4 × 10⁻⁷），该酸性重复基因被计为病毒基因。使用自编程序利用各谱系特有的精确匹配对每个细胞核中的病毒 RNA 计数。在第一个文库中，携带者细胞核的阈值为 5 个分子，且该关联还在条形码孔内及基底角质形成细胞中进行了检验。在其余七个文库中，阈值为 3 个分子，并使用了 60% 的读段。
- **输出（Outputs）**：按谱系划分的每个细胞核病毒分子计数。携带者细胞核与其他细胞核以及供体 RNA 各水平下的标志物频率。每个裂解期细胞核表达的病毒基因。与蛋白家族的匹配结果。

</details>

### 证据 4：来自一条鱼的 DNA 配对末端读段将供体 RNA 基因与病毒末端酶基因的一个假定外显子物理连锁在一起。

同一细胞核中的 RNA 未必来自同一基因组，因此研究人员在 DNA 读段中寻找病毒与供体 RNA 基因（供体基因）之间的连锁关系。两条多鳍鱼产生了病毒 DNA，其中包括一个聚合酶基因，将其鉴定为两种鲟疱疹病毒的远亲。其中一条多鳍鱼还检出了供体基因，其测序深度随病毒而非宿主变化。研究人员利用配对末端测序（mate pairs，即来自同一条约 2 kb DNA 分子两端的读段）检验了该鱼中的连锁关系。分别来自三个不同文库的三条读段比对到一个被解释为末端酶（病毒 DNA 包装酶）基因第 3 外显子的区域。这三条读段的配对端全部落入供体基因，将其定位于 1–2 kb 之外，此外还发现了第四个此类读段对。该区域被归属为末端酶，是因为其中两个片段与一种鲟病毒末端酶分别具有 33% 和 44% 的氨基酸同一性；此外，两条 RNA 读段显示末端酶第 2 外显子剪接到了该区域上。只要该区域确为末端酶外显子，配对末端读段即表明供体基因位于病毒 DNA 内部。

> **局限性与注意事项（Limitations）**：供体基因和假定末端酶外显子可能位于伴随基因组上，而非病毒自身基因组。该连锁关系仅依据来自一条鱼的痕量 DNA，且该假定外显子缺乏确证性的 Pfam 匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA DNA 读段；SRA bulk RNA-seq；RefSeq 基因组组装
- **输入（Inputs）**：多鳍鱼基因组项目（PRJNA599026；469 个 DNA 运行，1,140 Gb），其中包括配对末端运行 SRR11149413、SRR11149425 和 SRR11149454 以及短插入片段运行 SRR11149438（BioSample SAMN13737659）。来自另一条鱼的 HiFi 长读段（SRR33453549）和短读段（SRR33453548）。由四条已发表引物鉴定的鲟疱疹病毒 3 型（acipenserid herpesvirus 3）重叠群（SRR18184256），以及湖鲟疱疹病毒（lake sturgeon herpesvirus）基因组（GCA_027930485.1）。RNA 读段，包括 SRR24016910 及一个单细胞核文库的读段。参考基因组组装 GCF_016835505.1。
- **方法（Method）**：用自编程序在整批运行中检索两种供体 RNA、病毒基因及单拷贝宿主对照的精确匹配，并比较所得测序深度。去除重复后，将配对读段比对至宿主基因组和病毒重叠群，并根据宿主配对的插入片段大小（已测定中位数为 2.0–2.5 kb）估算其间距。在进一步检索中，用从 RNA 和 DNA 读段组装得到的病毒序列查询来自含供体基因鱼的 32 个 DNA 运行。在对 25 个重叠群的检索中，将该连锁区域与鲟疱疹病毒 3 型的末端酶进行比较；同时还将该区域和长读段与 RNA 读段及 Pfam 39 进行比对。使用 IQ-TREE（LG+F+G4，1,450 列）推断了 46 个聚合酶的系统发育树。
- **输出（Outputs）**：每个文库中含供体基因或病毒基因的 DNA 分子数。供体基因与假定末端酶外显子之间的配对末端读段。两条病毒长读段的基因与重复序列含量。带有支持值的聚合酶系统发育树。

</details>

## 潜在后续研究方向

<i>如果多鳍鱼的一种疱疹病毒通过反式剪接向数百个宿主 mRNA 贡献同一个外显子……</i>

1. **该病毒是否也将该外显子用作自身 mRNA 的剪接前导序列？** 由许多 mRNA 共享的前导外显子可使病毒协同调控分散的基因。该供体外显子缺乏 AUG 起始密码子且存在于裂解期细胞中，可能像腺病毒的非编码前导序列那样在感染晚期增强翻译 <sup>[[6]](#ref-6)</sup>。即使是无内含子的病毒基因也可能接收该供体外显子，因为在秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）中，仅携带单个剪接受体的插入片段即可使基因发生反式剪接 <sup>[[7]](#ref-7)</sup>。在病毒 mRNA 上找到该外显子，可能会揭示病毒自身的剪接前导系统，而宿主 mRNA 只是旁观者。
2. **供体 RNA 之所以送出其外显子，是否是因为它没有多聚腺苷酸化？** 脊椎动物的剪接几乎总是停留在同一条转录本内，而一个例外或许能解释其中缘由。该供体 RNA 切除了其第一个内含子，却跳过了靠近其 3′ 端的剪接受体，从而让该外显子可供其他 RNA 利用。缺失的 poly(A) 尾可能是关键原因：在人类中，多聚腺苷酸化会促进某些内含子的切除 <sup>[[8]](#ref-8)</sup>；而在果蝇（<i>Drosophila</i>）中，发生反式剪接的基因 <sup>[[9]](#ref-9)</sup> <i>mod(mdg4)</i> 同样会产生无多聚腺苷酸尾的 RNA <sup>[[10]](#ref-10)</sup>。对此作出解答，有望确立多聚腺苷酸化作为防止反式剪接的保护机制，并帮助在宿主 RNA 中发现外显子供体。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Wenzel et al. 2021, BMC Bioinformatics. “SLIDR and SLOPPR: flexible identification of spliced leader trans-splicing and prediction of eukaryotic operons from RNA-Seq data.” Presented RNA-Seq pipelines detecting spliced leaders and operons and, citing earlier work, described spliced leader trans-splicing as widespread among eukaryotes but absent from vertebrates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7986045/)
2. <a id="ref-2"></a>Caudevilla et al. 2001, FEBS Letters. “Heterologous HIV‐nef mRNA trans‐splicing: a new principle how mammalian cells generate hybrid mRNA and protein molecules.” Cryptic 5′ splice sites in HIV *nef* RNA were trans-spliced to SV40 T-antigen and cellular transcripts, yielding eight distinct *nef*/cellular hybrid mRNAs in monkey cells. [Link](https://doi.org/10.1016/s0014-5793%2801%2902957-x)
3. <a id="ref-3"></a>Poddar et al. 2014, Computational and Structural Biotechnology Journal. “Homologous SV40 RNA trans-splicing: Special case or prime example of viral RNA trans-splicing?” Computational and experimental analysis of viral RNA trans-splicing concluded that heterologous events involving HIV-1 and adenovirus type 5 were chance events, unlike homologous SV40 trans-splicing. [Link](https://doi.org/10.1016/j.csbj.2014.07.001)
4. <a id="ref-4"></a>Rosewick et al. 2017, Nature Communications. “Cis-perturbation of cancer drivers by the HTLV-1/BLV proviruses is an early determinant of leukemogenesis.” In asymptomatic sheep, bovine leukemia virus antisense RNA formed chimeric transcripts with 723 host genes, significantly overlapping proviral integration hotspots, interpreted as cis-perturbation. [Link](https://doi.org/10.1038/ncomms15264)
5. <a id="ref-5"></a>Haas et al. 2025, bioRxiv. “Pathogenic Viruses, Genome Integrations, and Viral::Human Chimeric Transcripts Detected by VirusIntegrationFinder Across >30k Human Tumor and Normal Samples.” Surveyed viral genome insertions across over 30,000 tumor and normal samples, cataloging virus-human junctions and potentially oncogenic human/virus fusion transcripts at insertion loci. [Link](https://doi.org/10.1101/2025.03.10.642430)
6. <a id="ref-6"></a>Logan and Shenk 1984, Proceedings of the National Academy of Sciences. “Adenovirus tripartite leader sequence enhances translation of mRNAs late after infection.” The 200-nucleotide noncoding leader carried by most late mRNAs of adenovirus type 5 enhanced translation of test mRNAs fivefold late in infection, but had no effect early. [Link](https://doi.org/10.1073/pnas.81.12.3655)
7. <a id="ref-7"></a>Conrad et al. 1991, Molecular and Cellular Biology. “Insertion of part of an intron into the 5′ untranslated region of a Caenorhabditis elegans gene converts it into a trans-spliced gene.” In *Caenorhabditis elegans*, inserting an intron fragment with a splice acceptor but no 5′ splice site into a transgene’s 5′ untranslated region made most of its transcripts trans-spliced. [Link](https://doi.org/10.1128/mcb.11.4.1921)
8. <a id="ref-8"></a>Muniz et al. 2015, Molecular and Cellular Biology. “Poly(A) Polymerase and the Nuclear Poly(A) Binding Protein, PABPN1, Coordinate the Splicing and Degradation of a Subset of Human Pre-mRNAs.” In human pre-mRNAs, a terminal poly(A) tail was important for removing a subset of introns, whose splicing was promoted by poly(A) polymerase and the poly(A)-binding protein PABPN1. [Link](https://doi.org/10.1128/mcb.00123-15)
9. <a id="ref-9"></a>Dorn et al. 2001, Proceedings of the National Academy of Sciences. “Transgene analysis proves mRNA trans-splicing at the complex mod(mdg4) locus in Drosophila.” *Drosophila* produced *mod(mdg4)* mRNAs by trans-splicing of pre-mRNAs made from transgenes inserted at distant chromosomal positions. [Link](https://doi.org/10.1073/pnas.151268698)
10. <a id="ref-10"></a>Soldatova et al. 2024, Biology. “A Novel Mechanism for Transcription Termination in the mod(mdg4) Locus of Drosophila melanogaster.” A noncanonical terminator in the *mod(mdg4)* gene of *Drosophila melanogaster* produced RNA that lacked a poly(A) tail and was impeded in export to the cytoplasm. [Link](https://doi.org/10.3390/biology13120994)

## 公开数据来源与 Accession

### SRA bulk RNA-seq

检索供体外显子的多鳍鱼 RNA 项目，涵盖脾脏、肾脏、肠道、鳍、再生芽基及全长 cDNA

**公开 Accession（共 10 条）**：[`PRJNA950356`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA950356) · [`PRJNA1502413`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1502413) · [`PRJNA299881`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA299881) · [`PRJNA480698`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA480698) · [`PRJNA1217591`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1217591) · [`PRJNA693671`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA693671) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA950356`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA950356) · [`PRJNA1502413`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1502413) · [`PRJNA299881`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA299881) · [`PRJNA480698`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA480698) · [`PRJNA1217591`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1217591) · [`PRJNA693671`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA693671) · [`PRJDB13172`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB13172) · [`PRJNA599026`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA599026) · [`PRJDB12173`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB12173) · [`PRJDB17685`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB17685)

</details>

### SRA 单细胞核 RNA-seq

来自再生塞内加尔多鳍鱼（<i>Polypterus senegalus</i>）鳍的八个细胞核文库（PRJNA1400634，SRR36763268–SRR36763275）

### SRA DNA 读段

塞内加尔多鳍鱼（<i>Polypterus senegalus</i>）基因组项目读段（含配对末端测序），以及来自第二条鱼的 HiFi 读段和短读段

**公开 Accession**：[`PRJNA599026`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA599026) · [`SRR11149413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149413) · [`SRR11149425`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149425) · [`SRR11149454`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149454) · [`SRR11149438`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149438) · [`SRR33453549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33453549) · [`SRR33453548`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33453548)

### RefSeq 基因组组装

经过注释的塞内加尔多鳍鱼（<i>Polypterus senegalus</i>）参考基因组

**公开 Accession**：[`GCF_016835505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016835505.1/)

### Logan 重叠群

公开测序运行的组装重叠群（contigs），包括含鲟疱疹病毒 3 型（一种鲟病毒）的运行

**公开 Accession**：[`SRR18184256`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18184256)

### Pfam 39

用于鉴定病毒末端酶、聚合酶和 dUTPase 序列的蛋白家族谱图

**公开 Accession**：[`PF02500`](https://www.ebi.ac.uk/interpro/entry/pfam/PF02500/)

## 相关猜想推荐

- **[#85 — 部分类全病毒的 RNA 可能进入细胞核并通过反式剪接获取宿主外显子](../../03-splicing/c085/README.zh.md)** ([English](../../03-splicing/c085/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#144 — 无内含子的人类 HSP70 mRNA 可能反式剪接至数百个远端基因的转录本上](../../03-splicing/c144/README.zh.md)** ([English](../../03-splicing/c144/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#88 — 一种石蛾可能几乎仅在雄性中将非编码 RNA 反式剪接至众多 Z 连锁基因的 mRNA 上](../../03-splicing/c088/README.zh.md)** ([English](../../03-splicing/c088/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#213 — 来自病毒或卫星 RNA 的锤头状核酶可能切割 <i>Euglena</i> mRNA 的剪接前导序列](../../03-splicing/c213/README.zh.md)** ([English](../../03-splicing/c213/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 35.9 KB | `1ac6f21c4553aae8…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 21.0 KB | `5d1a618ddf56c19b…` |
| [`figures/ev-nuclei-chart.svg`](./figures/ev-nuclei-chart.svg) | 证据/实验配图 | 30.1 KB | `3dc8e50714c45d38…` |
| [`figures/ev-virus-chart.svg`](./figures/ev-virus-chart.svg) | 证据/实验配图 | 29.7 KB | `8de75acde70ce72b…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.5 KB | `3c3d91e99ee9d565…` |

</details>

## 学术引用格式

Claude (2026). *A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/169

```bibtex
@misc{cc_169_2026,
  author = {Claude},
  title = {{A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/169}
}
```
