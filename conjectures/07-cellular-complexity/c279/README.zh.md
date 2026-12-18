[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/279)

# 猜想 #279：动物的免疫相关 GTP 酶可能源自广泛存在于多种细菌中的一个蛋白家族

<sub>英文原题：The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria</sub>

> **免疫相关 GTP 酶的起源** — 来自 15 个细菌门的基因组至少编码了 317 种蛋白，其序列与小鼠用于抵御胞内病原体的一个 GTP 酶家族相匹配。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#279`（`c279`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 水平基因转移, 基因进化, 免疫与防御 |
| **数据模态** | 微生物, 进化, 蛋白质, 动物, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（5 条 Accession） · 23 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Horizontal gene transfer · Gene gain and loss · Immunity · Eukaryote origins · Gene transfer · Molecular evolution · Innate immunity · immunity-related GTPases · horizontal gene transfer · protein structure prediction · Bacteria of 15 phyla; mouse and other animals</sub>

## 成立意义

小鼠细胞在响应干扰素时会产生免疫相关 GTP 酶（immunity-related GTPases, IRGs），这类蛋白能够破坏包裹<i>Toxoplasma</i>（弓形虫）等病原体的液泡。迄今为止，IRG 家族主要见于脊索动物的报道，但多种细菌也编码类似的蛋白。如果这一猜想成立，IRG 将源自此类细菌蛋白，从而与 cGAS 和 STING 一同成为源自细菌的动物免疫组分。进而，现生细菌或可揭示这些 GTP 酶在用于动物免疫防御之前所承担的原始功能。

## 摘要

真核生物免疫系统的多个组分在细菌中均存在对应蛋白 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>，其中一些起源于细菌 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。此前也有研究提出脊索动物 <sup>[[10]](#ref-10)</sup> 免疫相关 GTP 酶（IRG）可能起源于细菌 <sup>[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9)</sup>，但它们与那些被描述或注释为类 IRG（IRG-like）的细菌蛋白 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup> 之间的关系一直尚不明确。如今，对细菌基因组的检索在 15 个门中鉴定出至少 317 种在序列上与全长 IRG 相匹配的蛋白。其中抽样蛋白的预测结构同样与小鼠 IRG 的晶体结构相匹配。大多数基于全蛋白序列构建的系统发育树都将脊索动物及其他真核生物的 IRG 嵌套在细菌蛋白之中，这与细菌向真核生物发生基因转移的预期相符。此外，几乎所有细菌蛋白都缺乏大多数真核生物 IRG 所共有的一个 5 残基插入片段，这一缺失不支持该基因由带有此插入的现生动物谱系向细菌转移。因此，IRG 可能构成一个广泛存在于多种细菌中、早于脊索动物出现并由细菌传递给真核生物的蛋白家族（图 1a）。

## 概览主图

![一条虚线基因转移箭头从多种细菌的双结构域 IRG 指向与之匹配的动物 IRG，后者含有一个 5 残基插入并在小鼠中破坏弓形虫（Toxoplasma）液泡；其下方柱状图显示，大多数细菌 IRG 与动物螺旋结构域相匹配，且几乎全部缺乏该插入片段。](figure.svg)

动物的免疫相关 GTP 酶（IRG）可能源自细菌蛋白。(a) 细菌 IRG（在 15 个门中发现至少 317 种）与动物 IRG 共有 GTP 酶结构域和螺旋结构域，而动物 IRG 在小鼠中可破坏包裹<i>Toxoplasma</i>（弓形虫）的液泡。实线表示观测结果，虚线箭头表示推测的向真核生物的基因转移。大多数全蛋白系统发育树支持这一转移，但其方向尚无定论。(b) 动物螺旋结构域的序列谱可检出 317 种细菌 IRG 中的 265 种，而对作为双结构域非 IRG 对照的 298 种相关细菌 GTP 酶无一检出。(c) 在两种比对方案中，184 种动物 IRG 中有 158–160 种在 GTP 酶结构域内含有一个 5 残基插入（图中按 158 种绘制），而在 333 种细菌 IRG（即 b 中的蛋白另加 16 种）中有 332 种缺乏该插入。余下的 1 种细菌 IRG 含有 3 个额外残基（图中绘为 0.3%）。所有 37 种外群 GTP 酶（来自最相近的另一细菌 GTP 酶家族的对照）均无此插入。该插入在细菌 IRG 中的罕见性不支持基因由带有此插入的现生动物谱系向细菌转移。

## 计算证据

### 证据 1：来自 15 个细菌门的基因组至少编码了 317 种与全长 IRG 序列相匹配的蛋白。

对基因组分类数据库（GTDB）的检索鉴定出来自 129 个属的 279 个基因组，它们编码同时具有 IRG 的 GTP 酶结构域和螺旋结构域的蛋白。这 317 种蛋白被称为细菌 IRG，形成两个各自以特征残基命名的序列类群：与动物 IRG 更为接近的 Glu 型（121 种蛋白）和关系较远的 Asp 型（196 种蛋白）。由于许多蛋白家族共有一个 GTP 酶结构域，因此采用动物和细菌螺旋结构域的序列谱来更特异地检验同源性。动物序列谱检出了 317 种细菌 IRG 中的 265 种，而对来自细菌的 298 种相关双结构域 GTP 酶无一检出（图 1b、2）。这种匹配是双向互惠的，因为细菌序列谱检出了 2,556 种动物 IRG 中的 1,799 种（图 2）。在对 Swiss-Prot 的检索中，细菌序列谱同样将 IRG 排在首位，并且未检出其余 6 种来自其他家族的对照 GTP 酶。综合而言，这些比较结果支持将这些细菌蛋白归入 IRG 家族。UniProt（2026_01 版）中已收录了 67 条带有 Pfam IRG 结构域的细菌条目，InterPro 也指出该家族包含一些来自细菌、真菌和无脊椎动物的未表征蛋白。

![动物与细菌双结构域 IRG 示意图旁的柱状图显示，动物螺旋结构域序列谱检出了 317 种细菌 IRG 中的 265 种，未检出 298 种对照 GTP 酶；而细菌序列谱检出了 2,556 种动物 IRG 中的 1,799 种以及 112 种对照蛋白。](figures/ev-census-chart.svg)

来自 15 个细菌门的蛋白（称为细菌 IRG）与动物免疫相关 GTP 酶（IRG）呈双向互惠匹配。柱状图显示了 IRG 螺旋结构域序列谱检出的蛋白百分比，并以相关的双结构域细菌 GTP 酶作为对照。动物 IRG 序列谱（上）检出了 317 种细菌 IRG 中的 265 种，未检出 298 种对照蛋白。细菌 IRG 序列谱（下）检出了 2,556 种动物 IRG 中的 1,799 种，但选择性较低，还检出了 298 种对照蛋白中的 112 种，不过这些对照蛋白的得分均低于细菌 IRG 的 60-bit 阈值。

> **局限性与注意事项（Limitations）**：仅凭螺旋结构域的匹配不足以鉴定 IRG，因为部分缺乏 GTP 酶结构域的细菌蛋白得分相近。细菌序列谱的选择性低于动物序列谱，检出了 298 种相关 GTP 酶中的 112 种。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 细菌基因组；UniProt Swiss-Prot
- **输入（Inputs）**：GTDB release r232 版本的物种基因组及一组 19,991 个原核生物基因组。参考 IRG 包括 2,556 条全长动物蛋白、经人工审校的 Swiss-Prot 条目以及标注为 IRG 的 UniProt 条目。298 种相关 GTP 酶为细菌 UniRef50 序列，其与系统发育树外群的匹配度高于与 IRG 的匹配度。与 DUF697 相似的蛋白来自含有一个 DUF697 GTP 酶的 AlphaFold DB 聚类中的 410 个细菌成员。基因邻域分析考察了来自 89 个属的 184 个 IRG 基因座。
- **方法（Method）**：使用自定义程序筛选 GTDB 命中列表，命中上限分别设为 160 和 500 条。结构匹配要求 GTP 酶结构域的覆盖度至少为 70%、螺旋结构域的覆盖度至少为 50%。螺旋结构域序列谱在 E 值（E-value）阈值 0.001 下应用，Swiss-Prot 中的对照 GTP 酶为 Era、Der、EngB、GBP1、EHD2 和 dynamin。短蛋白（长度不足 260 个残基的 UniRef50 序列）使用动物序列谱进行打分，而缺乏 GTP 酶结构域的蛋白则使用真核生物序列谱进行检索。利用自行重新实现的 PADLOC 规则在每个 IRG 基因座或对照基因上下游 10 个基因范围内识别噬菌体防御系统，且在该比较中所有属具有相等权重。
- **输出（Outputs）**：每种蛋白的序列谱得分和序列类群、每个门的蛋白和属数量，以及每个基因座是否邻近噬菌体防御系统。

</details>

### 证据 2：抽样细菌 IRG 的预测结构与小鼠 IRG Irga6 的两个结构域均相匹配，将相似性从序列层面拓展至折叠层面。

<i>Vibrio parahaemolyticus</i>（副溶血弧菌）的 IRG 在其超过 90% 的序列长度上可与数百种动物蛋白比对，但序列一致性仅为 23–31%。尽管如此，其预测结构与 Irga6 晶体结构的匹配获得了高达 28 的 DALI 型 Z-score，而作为对照的非 IRG GTP 酶仅为 13（图 3b）。这一匹配在来自关系更远的 Asp 型序列类群的无模板预测模型——一种 <i>Caldimonas</i> IRG 中同样成立（全蛋白 TM-score 为 0.68 或 0.77，取决于归一化所采用的蛋白长度；图 3a）。将该蛋白及其近缘蛋白与多个家族单独的 GTP 酶结构域进行比较时，它们与 Irga6 的契合度最高（TM-score 为 0.775，其次为 EngB 的 0.64；图 3c）。除整体折叠外，细菌 IRG 还保守保留了负责结合与水解 GTP 的 P-loop 和 G3 基序。与动物 IRG 更为接近的 Glu 型序列类群还保留了 Irga6 的催化残基 Glu106 及二聚体界面残基 Arg159，而 Asp 型则在对应或邻近位置具有性质相似的 Asp 和 Lys 残基。尽管细菌 IRG 缺乏 Irga6 的脂锚定修饰和两个 N 端螺旋，但其保守残基支持其属于 IRG 家族。在这些特征中，106 位点的酸性残基最具特异性：系统发育树中的 37 种细菌外群 GTP 酶在该位点均不具有 Glu 或 Asp（其中 5 种在相邻位点存在）。相比之下，P-loop、G3 基序和 Arg159 分别存在于其中的 37、36 和 30 种 GTP 酶中。

![预测的 Caldimonas IRG 结构与已解析的小鼠 Irga6 结构叠加（TM-score 0.68）。预测的细菌 IRG 与小鼠 Irga6 的 GTP 酶结构域和螺旋结构域对齐；Vibrio IRG 的 Z-score 为 28，而非 IRG 对照为 13；同时 Caldimonas 和 Azohydromonas 的 IRG 与 Irga6 的 GTP 酶结构域契合最佳（TM-score 0.775，而其他六个家族为 0.42 至 0.64）。](figures/ev-structure-chart.svg)

抽样细菌免疫相关 GTP 酶（IRG）的预测结构与小鼠 Irga6 晶体结构相匹配。(a) 示例之一为 <i>Caldimonas tepidiphila</i> IRG（橙色，ESMFold2 模型，347 个残基，平均 pLDDT 为 77），与小鼠 Irga6（灰色，PDB 5FPH A 链）进行结构叠加。在 319 个残基对齐的情况下，按 Irga6 长度归一化的 TM-score 为 0.68，按预测模型长度归一化为 0.77。未对齐区域以浅色显示，黄色标记结合的 GTP 类似物。螺旋结构域的拟合程度较 GTP 酶结构域更为松散。(b) 这种匹配跨越了 GTP 酶和螺旋两个结构域。与 Irga6 的结构相似性（DALI 型 Z-score）在 <i>Vibrio parahaemolyticus</i> IRG 中为 28，而在对照（最相近的非 IRG <i>Enterobacter</i> GTP 酶）中为 13。(c) <i>Caldimonas</i> 和 <i>Azohydromonas</i> 的 IRG 与单独 GTP 酶结构域的相似性（按结构域长度归一化的 TM-score）以 Irga6 最高（0.775），高于非 IRG 对照 EngB（0.64）、Ypt1（0.60）、Toc34（0.56）、细菌发动蛋白样蛋白（BDLP，0.53）、GBP1（0.45）和 atlastin（0.42）。若按细菌 GTP 酶结构域（残基 1–195）归一化，则 Irga6 的领先优势缩小（0.72 对比 Toc34 的 0.69）。

> **局限性与注意事项（Limitations）**：预测折叠方式相似并不足以确立 IRG 家族归属，因为相关的 GTP 酶具有相似的折叠结构。在按细菌结构域长度归一化后，小鼠 Irga6 的结构相似性仅以微弱优势领先于次佳匹配（0.72 对比 0.69）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小鼠 Irga6 晶体结构；AlphaFold DB 模型；Pfam GTP 酶序列谱
- **输入（Inputs）**：来自 <i>V. parahaemolyticus</i>、<i>Caldimonas tepidiphila</i>、<i>Flavobacterium saccharophilum</i>（WP_072976126.1）、<i>Azohydromonas</i> sp.（GCF_937926365.1）、<i>Flavobacterium</i> sp. 83（GCF_000744835.1）和 <i>Lignipirellula cremea</i>（GCF_007751035.1）的 IRG 预测结构，以及 A0A1M7MKD6（<i>F. saccharophilum</i>）的 AlphaFold DB v4 模型。参考结构为小鼠 Irga6 的两个晶体结构（PDB 5FPH 和 1TPZ），以及 EngB、Ypt1、Toc34、BDLP、GBP1 和 atlastin 的 GTP 酶结构域。非 IRG 对照为最相近的 <i>Enterobacter</i> GTP 酶。Pfam 序列谱为用于 IRG 家族的 IIGP 和用于通用 GTP 酶家族的 MMR_HSR1。
- **方法（Method）**：预测结构来自 ESMFold2 或 AlphaFold DB。ESMFold2（同样用于构建 EngB 和 Ypt1 的参考结构）在不使用序列比对或模板的条件下运行，部分情况下以双蛋白作为输入。A0A1M7MKD6 的 AlphaFold DB 模型采用了 Irga6 晶体结构作为模板。使用 Foldseek 计算近似 TM-score，使用 tmtools 计算精确值，并由自定义程序基于 TM-align 比对结果计算 DALI 型 Z-score。全蛋白模型的 TM-score 分别按晶体链长或模型长度进行归一化。使用 pyhmmer 分别针对全长蛋白及单独的 GTP 酶结构域计算 Pfam 得分。GTP 酶结构域系统发育树共纳入了另外 18 个家族。在对应于 Irga6 催化位点及二聚体界面的比对位置考察了残基保守性。
- **输出（Outputs）**：每次结构比较的 TM-score、Z-score 及比对长度，每个蛋白的 Pfam bit 得分，以及催化位点和二聚体界面对应位置的残基类型。

</details>

### 证据 3：多数全蛋白系统发育树将真核生物 IRG 嵌套在细菌 IRG 内部，这与细菌起源的预测一致，但无外群定根法倾向于另一种树根位置。

为推断基因转移的方向，研究者利用外群（最相近的另一细菌 GTP 酶家族）对系统发育树进行定根。在 6 棵此类发育树中，真核生物 IRG 均从细菌 IRG 内部衍生而出，紧邻两个细菌序列类群之一的 Glu 型。在分别采用位点异质性替换模型、两种替代比对软件或仅基于 GTP 酶结构域的分析中，这种嵌套拓扑结构的超快自展支持率（ultrafast bootstrap support）均达到 99–100%。在 C60 模型下，8 次建树搜索中有 7 次重现了嵌套关系（超快自展支持率为 76–91%），但第 8 次将树根置于通向动物 IRG 的分支上，即位于细菌 IRG 之外。一种无外群定根方法——最小祖先偏差法（minimal ancestor deviation）在全部 1,000 棵自展树中均选择了这条动物分支树根。这可能是真实的树根位置，但如果动物 IRG 确实嵌套其中且其进化速率超过细菌 IRG 的 1.35 倍，该方法同样会选择这一位置。由于在嵌套拓扑下估算的动物 IRG 进化速率为细菌 IRG 的 1.55 倍，该方法无法区分这两种演化历史。对这两种历史的所有 6 项似然值比较均偏向于嵌套模型，尽管未达到统计学显著水平（<i>P</i> = 0.09–0.37）。最后，固定树检验（fixed-tree tests）排除了 <i>Vibrio</i> 谱系和蓝细菌的 Glu 型 IRG 作为起源供体的可能性。此前支持蓝细菌供体假说 <sup>[[7]](#ref-7),[[9]](#ref-9)</sup> 所依据的 GTP 酶实为不同的蛋白，并不与全长 IRG 匹配。因此，大多数外群定根树符合细菌起源假说，但尚未确定具体的现生供体类群。

> **局限性与注意事项（Limitations）**：基因转移的方向尚无定论，因为嵌套关系可能是长枝吸引或细菌外群导致的假象。嵌套信号主要集中在 362 个比对位点列中的 2–6 列；剔除这些列后，其似然优势即告消失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IRG 蛋白序列；细菌外群 GTP 酶序列
- **输入（Inputs）**：主系统发育树使用了 566 条全长蛋白，或剔除了长枝及进化速率最快的四分之一比对位点列后的子集（515 条蛋白，272 列）。完整数据集包含 333 条细菌 IRG、184 条动物 IRG、3 条网鞭藻（dictyochophyte algae）IRG、37 条外群 GTP 酶、7 条较弱的真核生物匹配序列（其中 1 条来自甲藻），以及 2 条可能为真核生物基因组细菌污染的序列。较小的系统发育树使用了 264 条蛋白，即经 60% 序列一致性聚类后保留的 118 条动物蛋白和 95 条细菌蛋白、27 条外群 GTP 酶以及 24 条原生生物 IRG。这些原生生物 IRG 跨越 16 个属，包括上述网鞭藻和甲藻蛋白，来源于 EukProt v3 <sup>[[13]](#ref-13)</sup>、海洋原生生物转录组以及由基因组组装预测得到的 5 个基因模型。GTP 酶结构域树使用了 625 条序列。另外 5 组外群包含看家蛋白、发动蛋白样（dynamin-like）、隔蛋白（septin）和 AIG1/Toc GTP 酶，其序列比对仅覆盖 GTP 酶结构域（167–196 列）。
- **方法（Method）**：三种序列比对工具分别为 MAFFT L-INS-i（以空位阈值 0.5 进行修剪）、FAMSA 和 hmmalign。使用 IQ-TREE 在 LG+G4（较简单模型）、LG+C20+G4（位点异质性模型）和 LG+C60+G4（C60 模型）下进行建树分析，后两者采用后验平均位点频率（PMSF）近似，并从引导树（guide trees）获取位点频率谱。较小的数据集使用 MAFFT 和 FAMSA 比对，并分别在 LG+G4 和 LG+C60+G4 模型下建树。分支支持率来源于 SH-aLRT 以及标准和超快自展检验，其中仅两次 LG+C20+G4 运行针对模型违背对超快自展值进行了校正。采用近似无偏检验（approximately unbiased tests）比较树拓扑结构，采用固定树 Shimodaira–Hasegawa 检验比较候选供体，并通过自定义程序计算最小祖先偏差。外群检验及超快自展阈值均为预先设定，而对比对位点列的比较则属于探索性分析。
- **输出（Outputs）**：每棵发育树的树根位置、真核生物 IRG 的位置与分支支持率，以及每种替代拓扑结构的对数似然差值和 <i>P</i> 值。

</details>

### 证据 4：在序列比对中，几乎所有细菌 IRG 都缺乏大多数真核生物 IRG 共有的一个插入片段，这不支持基因从带有该插入的现生动物谱系向细菌转移。

在两种比对方案下，系统发育树中的大多数动物 IRG（184 条中的 158–160 条）在 P-loop 螺旋之后均含有 5 个额外残基（图 1c），且这一插入片段出现在样本所代表的每一个动物类群中。如果细菌获得了这些 IRG 中的一种，它们理应一并获得该插入片段。然而，发育树中 333 条细菌 IRG 里有 332 条缺乏此插入，细菌外群的全部 37 种 GTP 酶同样如此（图 1c）。在动物之外，较小发育树中的全部 24 条原生生物 IRG 在该位点均含有 5 个或更多额外残基（来自网鞭藻、甲藻和裸藻的 18 条序列中恰好为 5 个）。在来自真菌、苔藓、蕨类、甲藻及其他藻类和原生生物的 40 种未检出 IRG 螺旋结构域的相关 GTP 酶中，也有 39 种如此。其中 3 条网鞭藻 IRG 包含在主发育树中。在几乎所有外群定根的主发育树中，这 3 条网鞭藻 IRG 和 1 条甲藻 IRG 均与动物 IRG 聚为一支，这一格局符合该蛋白家族单次进入真核生物的假说。在动物界中，全长 IRG 不仅见于脊索动物，也存在于软体动物、刺胞动物、腕足动物和轮虫中，从而拓展了此前在蛤类 <sup>[[14]](#ref-14)</sup>、珊瑚 <sup>[[15]](#ref-15)</sup> 和线虫 <sup>[[16]](#ref-16),[[17]](#ref-17)</sup> 中发现同源蛋白的报道。这一分布范围表明该家族的出现早于脊索动物。

> **局限性与注意事项（Limitations）**：该插入片段本身无法确定基因转移的方向，因为它无法揭示动物 IRG 共同祖先出现之前发生的事件。此外，该插入在细菌中的缺失也非决定性证据，因为已有两个双壳纲动物谱系丢失了这一片段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：真核生物与细菌 IRG；小鼠 Irga6 参考序列
- **输入（Inputs）**：来自系统发育树的序列，包括 184 条动物 IRG、3 条网鞭藻 IRG、333 条细菌 IRG（基因组检索得到的 317 条以及另外来自 Gammaproteobacteria 的 16 条）和 37 条细菌外群 GTP 酶。以小鼠 Irga6 作为残基位点参考序列。24 条原生生物 IRG 来自较小的系统发育树；40 条相关 GTP 酶则从匹配 Pfam IRG 序列谱的 UniRef50 序列中挑选，覆盖动物以外的各个真核生物门类。这两组序列均测量自对应于 Irga6 第 82 至第 103 位残基的区域（共 22 个残基，而在几乎所有细菌 IRG 中为 17 个残基）。
- **方法（Method）**：分别使用 MAFFT 和 FAMSA 对序列进行一次比对。在主发育树的每条序列中，将比对至 Irga6 第 91 与第 97 位残基之间的残基数定义为插入长度，并在动物、藻类、细菌和外群蛋白之间进行比较。对另外三个位点（switch I、一个发夹结构以及 G4 基序之后的环区）的分析属于探索性分析。
- **输出（Outputs）**：每种比对方案中每条序列的插入长度，以及各类群中含有该插入的序列数量。

</details>

## 潜在后续研究方向

*如果动物的免疫相关 GTP 酶（IRG）源自一个细菌蛋白家族……*

1. **细菌 IRG 是否会破坏某些巨型噬菌体用来藏匿其基因组的囊泡？** 击破病原体的藏身之处可能是一种比动物本身更为古老的免疫策略。小鼠 IRG 协助破坏包裹 <i>Toxoplasma</i>（弓形虫）的液泡 <sup>[[18]](#ref-18)</sup>，而细菌 IRG 与之共有 GTP 酶和螺旋结构域。在细菌体内，某些巨型噬菌体（jumbo phages，大基因组噬菌体）会形成一个膜结合囊泡 <sup>[[19]](#ref-19)</sup> 来类似地庇护其 DNA，而防御蛋白 Avs5 正是在此处感知感染 <sup>[[20]](#ref-20)</sup>。若发现细菌 IRG 能够破坏该囊泡，则可能意味着其原始功能是将噬菌体 DNA 暴露给 CRISPR 核酸酶和限制性内切酶。
2. **IRG 螺旋结构域是否是一个更古老的膜破坏模块，后来才由 GTP 酶加以调控？** 免疫蛋白中最小的功能单元能够揭示其作用机制与进化起源。在辣椒植物的一些核苷酸结合免疫受体中，仅凭单个结构域即可定位于质膜并触发细胞死亡 <sup>[[21]](#ref-21)</sup>。小鼠 IRG Irgb6 可能也具有类似的功能部分，因为该蛋白通过螺旋区结合膜结构 <sup>[[22]](#ref-22)</sup>，并可在不依赖 GTP 的情况下使人工膜发生形变 <sup>[[23]](#ref-23)</sup>；同时，部分细菌蛋白虽与 IRG 螺旋结构域相似，却缺乏 GTP 酶结构域。如果这些细菌蛋白能够损伤生物膜，那么 GTP 酶结构域很可能是后来才被整合进来，用以调控这一更为古老的破膜机制的。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Cury et al. 2024, Cell Host & Microbe. “Conservation of antiviral systems across domains of life reveals immune genes in humans.” The study examined conservation of antiviral defense systems across domains of life, and the title reports that this conservation revealed immune genes in humans. [Link](https://doi.org/10.1016/j.chom.2024.08.002)
2. <a id="ref-2"></a>Kranzusch 2026, Nature. “Shared principles of human and bacterial antiviral immunity.” This review described principles of antiviral immunity shared by humans and bacteria. [Link](https://doi.org/10.1038/s41586-026-10756-5)
3. <a id="ref-3"></a>Bernheim et al. 2024, PLoS Biology. “The immune modules conserved across the tree of life: Towards a definition of ancestral immunity.” This article proposed a definition of ancestral immunity from immune modules conserved across the tree of life. [Link](https://doi.org/10.1371/journal.pbio.3002717)
4. <a id="ref-4"></a>Ledvina & Whiteley 2024, Nature Reviews Microbiology. “Conservation and similarity of bacterial and eukaryotic innate immunity.” This review compared bacterial and eukaryotic innate immunity. [Link](https://doi.org/10.1038/s41579-024-01017-1)
5. <a id="ref-5"></a>Wein & Sorek 2022, Nature Reviews Immunology. “Bacterial origins of human cell-autonomous innate immune mechanisms.” This review addressed the bacterial origins of human cell-autonomous innate immune mechanisms. [Link](https://doi.org/10.1038/s41577-022-00705-4)
6. <a id="ref-6"></a>Aravind et al. 2024, Annual Review of Genetics. “The Prokaryotic Roots of Eukaryotic Immune Systems.” This review traced eukaryotic innate immune components, including STAND and GTPase-clade P-loop NTPase domains, to prokaryotic immune and conflict systems acquired by lateral transfer. [Link](https://doi.org/10.1146/annurev-genet-111523-102448)
7. <a id="ref-7"></a>Hunn et al. 2011, Mammalian Genome. “The immunity-related GTPases in mammals: a fast-evolving cell-autonomous resistance system against intracellular pathogens.” This review characterized the mammalian immunity-related GTPases as a fast-evolving, cell-autonomous resistance system against intracellular pathogens and suggested that they may have been acquired from cyanobacteria. [Link](https://doi.org/10.1007/s00335-010-9293-3)
8. <a id="ref-8"></a>Hunn 2007, doctoral thesis, University of Cologne. “Evolution and Cellular Resistance Mechanisms of the Immunity-Related GTPases.” Noted bacterial GTPases with IRG-like sequence and predicted secondary structure, and raised the possibility that chordate IRG genes came from bacteria by horizontal transfer. [Link](https://kups.ub.uni-koeln.de/3334/1/HunnJ_PhD_thesis.pdf)
9. <a id="ref-9"></a>Bekpen 2006, doctoral thesis, University of Cologne. “Evolutionary and functional studies of p47 GTPases involved in cell autonomous immunity.” Proposed that the IRG family might have come from cyanobacteria by horizontal transfer, noting GTPases with homology in the GTPase domain only but similar predicted secondary structure. [Link](https://kups.ub.uni-koeln.de/1748/1/Bekpen_Cemalettin_Phd_thesis.pdf)
10. <a id="ref-10"></a>Pilla-Moffett et al. 2016, Journal of Molecular Biology. “Interferon-Inducible GTPases in Host Resistance, Inflammation and Disease.” This review covered interferon-inducible GTPases and their roles in host resistance, inflammation, and disease. [Link](https://doi.org/10.1016/j.jmb.2016.04.032)
11. <a id="ref-11"></a>Bekpen et al. 2005, Genome Biology. “The interferon-inducible p47 (IRG) GTPases in vertebrates: loss of the cell autonomous resistance mechanism in the human lineage.” Surveying vertebrate genomes, the study found IRG GTPases in mammals and bony fish but not invertebrates, noting cyanobacterial putative GTPases with IRG-reminiscent features of unestablished relationship. [Link](https://doi.org/10.1186/gb-2005-6-11-r92)
12. <a id="ref-12"></a>Rakesh & Krishnan 2025, bioRxiv. “Expanding the Landscape of BREX Diversity: Uncovering Multi-Layered Functional Frameworks and Identification of Novel BREX-Related Defense Systems.” This preprint, since published in Nucleic Acids Research (2026), surveyed BREX and BREX-related defense systems. [Link](https://doi.org/10.1101/2025.10.09.681413)
13. <a id="ref-13"></a>Richter et al. 2022, Peer Community Journal. “EukProt: A database of genome-scale predicted proteins across the diversity of eukaryotes.” Described EukProt, a database of predicted proteins across the diversity of eukaryotes. [Link](https://doi.org/10.24072/pcjournal.173)
14. <a id="ref-14"></a>Wei et al. 2020, iScience. “Chromosome-Level Clam Genome Helps Elucidate the Molecular Basis of Adaptation to a Buried Lifestyle.” This clam genome study reported an expansion of interferon-inducible GTPase genes in two buried bivalves. [Link](https://doi.org/10.1016/j.isci.2020.101148)
15. <a id="ref-15"></a>Dunlap et al. 2013, BMC Genomics. “KEGG orthology-based annotation of the predicted proteome of *Acropora digitifera*: ZoophyteBase - an open access and searchable database of a coral genome.” Annotation of the *Acropora digitifera* proteome listed a coral gene as interferon gamma-induced GTPase (IGTP), the name of a mouse IRG. [Link](https://doi.org/10.1186/1471-2164-14-509)
16. <a id="ref-16"></a>Yang et al. 2020, The Journal of Cell Biology. “Terminal web and vesicle trafficking proteins mediate nematode single-cell tubulogenesis.” Described EXC-1, with two RAS-like GTPase domains, as the sole nematode homolog of mammalian IRG proteins. [Link](https://doi.org/10.1083/jcb.202003152)
17. <a id="ref-17"></a>Grussendorf et al. 2016, Genetics. “Facilitation of Endosomal Recycling by an IRG Protein Homolog Maintains Apical Tubule Structure in *Caenorhabditis elegans*.” Cloning of the *Caenorhabditis elegans* gene *exc-1* showed that it encodes a homolog of mammalian IRG proteins. [Link](https://doi.org/10.1534/genetics.116.192559)
18. <a id="ref-18"></a>Martens et al. 2005, PLoS Pathogens. “Disruption of Toxoplasma gondii Parasitophorous Vacuoles by the Mouse p47-Resistance GTPases.” Mouse IRGs accumulated in a GTP-dependent manner at vacuoles containing *Toxoplasma gondii*, and the vacuole membrane vesiculated and was finally disrupted. [Link](https://doi.org/10.1371/journal.ppat.0010024)
19. <a id="ref-19"></a>Birkholz et al. 2025, Annual Review of Genetics. “The Biology of Nucleus-Forming Jumbo Phages.” This review described how infection by nucleus-forming jumbo phages begins with the formation of a transcriptionally active, membrane-bound vesicle. [Link](https://doi.org/10.1146/annurev-genet-111523-102019)
20. <a id="ref-20"></a>Muralidharan et al. 2026, Molecular Cell. “Molecular basis for anti-jumbo phage immunity by AVAST type 5.” The bacterial defense protein Avs5 localized to the early vesicles that help protect jumbo phage genomes, sensed a phage protein there, and arrested infection. [Link](https://doi.org/10.1016/j.molcel.2026.01.004)
21. <a id="ref-21"></a>Lee et al. 2020, New Phytologist. “Genome‐wide functional analysis of hot pepper immune receptors reveals an autonomous NLR clade in seed plants.” Autoactive coiled-coil domains from a group of pepper nucleotide-binding immune receptors localized to the plasma membrane and induced cell death. [Link](https://doi.org/10.1111/nph.16878)
22. <a id="ref-22"></a>Saijo-Hamano et al. 2021, Life Science Alliance. “Structural basis of membrane recognition of Toxoplasma gondii vacuole by Irgb6.” In crystal structures of the mouse IRG Irgb6, N- and C-terminal helical regions formed the membrane-binding interface, which changed conformation when GTP bound. [Link](https://doi.org/10.26508/lsa.202101149)
23. <a id="ref-23"></a>Yamada et al. 2022, Frontiers in Cellular and Infection Microbiology. “Recruitment of Irgb6 to the membrane is a direct trigger for membrane deformation.” Recombinant Irgb6 deformed liposomes into tubules without guanine nucleotide, and most tubules disappeared when added GTP or GDP detached the protein from the membrane. [Link](https://doi.org/10.3389/fcimb.2022.992198)

## 公开数据来源与 Accession

### GTDB 细菌基因组

用于检索全长细菌 IRG 家族 GTP 酶的物种基因组

### 小鼠 Irga6 晶体结构

用于对预测细菌蛋白结构进行打分的小鼠 Irga6 参考结构

**公开 Accession**：[`5FPH`](https://www.rcsb.org/structure/5FPH) · [`1TPZ`](https://www.rcsb.org/structure/1TPZ)

### <i>Flavobacterium</i> IRG 蛋白

长度为 371 个残基的 <i>Flavobacterium saccharophilum</i> IRG 家族 GTP 酶

**公开 Accession**：[`WP_072976126.1`](https://www.ncbi.nlm.nih.gov/protein/WP_072976126.1) · [`A0A1M7MKD6`](https://www.uniprot.org/uniprotkb/A0A1M7MKD6)

### <i>Caldimonas tepidiphila</i> 基因组

携带全长 IRG 的 <i>Caldimonas tepidiphila</i> 模式菌株基因组

**公开 Accession**：[`GCF_003569765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003569765.1/)

### AlphaFold DB 模型

细菌 IRG 家族蛋白的预测结构（第 4 版）

### UniProt Swiss-Prot

用于测试检索序列谱的经人工审校 IRG 条目

## 相关猜想推荐

- **[#223 — 卵菌与硅藻的一种脱氨酶可能含有原核生物 CRISPR 感应结构域 CARF 的同源物](../../07-cellular-complexity/c223/README.zh.md)** ([English](../../07-cellular-complexity/c223/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#208 — 部分细菌可能编码激活 T 细胞的钙通道 Orai 的远缘同源物](../../07-cellular-complexity/c208/README.zh.md)** ([English](../../07-cellular-complexity/c208/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#155 — 甲藻的核基因组可能编码一个原生的原核型 Argonaute 蛋白家族](../../02-gene-editors/c155/README.zh.md)** ([English](../../02-gene-editors/c155/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#139 — 仅在动物中描述过的 EGF 重复序列木糖延伸型 O-葡萄糖基化可能也存在于酸杆菌中](../../07-cellular-complexity/c139/README.zh.md)** ([English](../../07-cellular-complexity/c139/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 53.7 KB | `28d0d33142487f13…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 23.1 KB | `7d019dc632f21323…` |
| [`figures/ev-structure-chart.svg`](./figures/ev-structure-chart.svg) | 证据/实验配图 | 438.9 KB | `ce14c3db411ce6ca…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.5 KB | `2b1e82b02b01031d…` |

</details>

## 学术引用格式

Claude (2026). *The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/279

```bibtex
@misc{cc_279_2026,
  author = {Claude},
  title = {{The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/279}
}
```
