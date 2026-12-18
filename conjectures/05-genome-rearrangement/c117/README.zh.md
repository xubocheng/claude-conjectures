[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/117)

# 猜想 #117：真菌染色体末端附近编码的解旋酶可能同时具有酪氨酸重组酶的折叠结构

<sub>英文原题：Fungal helicases encoded near chromosome ends may also contain the fold of tyrosine recombinases</sub>

> **真菌解旋酶中的类重组酶结构域** — 位于真菌染色体末端附近的部分 DNA 重复序列或许能够自行迁移至基因组中的新位点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#117`（`c117`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi) |
| **研究主题** | 染色体生物学, 可移动元件, DNA/RNA 结合, 蛋白质结构 |
| **数据模态** | 蛋白质, 进化, 基因与 RNA, 三维结构, 蛋白质数据库, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（56 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · DNA-binding and RNA-binding proteins · Protein folds · Recombination · Chromosomes · Transposons · Structural biology · Fungal genomics · telomeres · tyrosine recombinase · subtelomeric helicase · Molds, mushrooms, fission yeast, and budding yeasts (Y')</sub>

## 成立意义

许多真菌在染色体末端附近的 DNA 重复序列中携带解旋酶基因，这些重复序列可通过同源重组被动扩散。若该猜想成立，这些解旋酶蛋白还将包含一个具有酪氨酸重组酶和拓扑异构酶 IB 折叠特征的结构域——这两类酶均能切割并重新连接 DNA。如果该结构域具有催化活性，这些重复序列便会在解旋酶之外额外拥有一种 DNA 重组酶。因此，位于染色体末端的部分重复序列或许能够自行迁移到新的基因组位点。

## 摘要

出芽酵母的亚端粒 Y′ 元件编码一种解旋酶<sup>[[1]](#ref-1)</sup>，此前有研究提出其可能源自可移动 DNA<sup>[[2]](#ref-2)</sup>。霉菌中的类似重复序列——在炭疽菌属（<i>Colletotrichum</i>）中被归类为端粒相关转座元件<sup>[[3]](#ref-3)</sup>——编码端粒连锁解旋酶（telomere-linked helicases, TLHs）<sup>[[4]](#ref-4)</sup>。一篇关于稻瘟病菌（<i>Magnaporthe oryzae</i>）的专著章节曾推测，TLH 基因或许是通过某种转座子活性被带到染色体末端的<sup>[[5]](#ref-5)</sup>。在 TLH 蛋白中，解旋酶区域上游存在一个此前仅有部分描述的未知功能结构域<sup>[[4]](#ref-4),[[6]](#ref-6)</sup>。如今，AlphaFold 模型表明，这一同样存在于长型 Y′ 蛋白中的 TLH 结构域与酪氨酸重组酶相似：在 34 个预测模型中，有 32 个在已知结构中的最佳匹配均为酪氨酸重组酶（图 1a、b）。这类酶与拓扑异构酶 IB 共用五个催化残基，而该结构域通常保留全部五个残基（在注释为解旋酶的蛋白中所评估的 602 个结构域拷贝中，有 551 个保留全部五个残基；图 1c）。在各类真菌基因组中，该结构域主要编码于染色体末端附近，且位于某些蘑菇品系中会与新 DNA 相连接的重复序列内。鉴于其预测结构及高度保守的残基，TLH 结构域可能采用酪氨酸重组酶与拓扑异构酶 IB 用于切割和重连 DNA 的折叠结构。

## 概览主图

![酪氨酸重组酶与拓扑异构酶 IB 的 DNA 切割折叠结构并列于虚线绘制的真菌端粒连锁解旋酶预测折叠结构旁，后者具有相同的五个催化残基并可能将其染色体末端重复序列连接至新 DNA；下方柱状图显示，34 个模型中有 32 个（对照组中为 0 个）最佳匹配为重组酶，602 个拷贝中有 551 个保留全部五个残基，但 30 个模型中无一将酪氨酸置于催化位点上，图中同时展示了一个预测结构与已解析结构的叠合图。](figure.svg)

真菌端粒连锁解旋酶（TLHs）可能含有酪氨酸重组酶和拓扑异构酶 IB 用于切割并重新连接 DNA 的折叠结构。(a) TLH 结构域位于解旋酶区域（灰色椭圆）上游，编码于主要分布在染色体末端附近的重复序列（黄色）中。预测显示该结构域与上述 DNA 切割酶的催化折叠（蓝色）相似，且通常保留其五个催化残基。若该结构域具有活性，它便可能切割并重连 DNA，从而解释这些重复序列在部分蘑菇品系中如何与新 DNA 相连接。实线表示已有观察结果，虚线表示推测机制。(b) 在 TLH 结构域的 34 个 AlphaFold 模型中，有 32 个在已知结构中的最佳匹配为酪氨酸重组酶，而来自无关蛋白的 240 个对照片段中为 0 个。例如，AlphaFold 模型 A0A0C3S111（橙色）与 Cre 重组酶（灰色，PDB 1CRX）叠合后显示出较弱的相似性（TM-score 为 0.51，按模型片段的 229 个残基长度归一化）。(c) 在所评估的 602 条 TLH 结构域序列中，有 551 条保留了全部五个催化残基。然而，在 30 个含解旋酶蛋白的三维模型中，没有任何一个能够以高置信度将酪氨酸（圆圈标示）定位在 Cre 重组酶催化酪氨酸的对应位置上。

## 计算证据

### 证据 1：TLH 结构域的 AlphaFold 模型与酪氨酸重组酶和拓扑异构酶 IB 共有的折叠结构相似。

在全蛋白质数据库（PDB）检索中，TLH 结构域的 34 个模型中有 32 个以酪氨酸重组酶为最佳匹配，而 240 个无关蛋白片段中则无一匹配（图 1b）。来自霉菌、担子菌和酵母的模型也被直接与重组酶及拓扑异构酶 IB 的结构进行了比对。与重组酶比对时，所选模型的结构相似性得分（TM-score）达到 0.45–0.58，而与一组无关蛋白链比对时最高仅为 0.39；与拓扑异构酶 IB 比对时，相同模型获得居中的得分（0.37–0.53）。为比较活性位点，研究人员将其中 8 个模型（均来自缺乏解旋酶的短蛋白）叠合到 Cre 重组酶上，结果在每一个模型中，两个催化精氨酸的位置均位于 Cre 对应残基 2.4 Å 以内（图 2a）。在包含 Y′ 蛋白及其他解旋酶在内的 37 个较长模型中也观察到了这种整体相似性，且 37 个模型中除 1 个外，其余全部对重组酶的得分均略高于对拓扑异构酶 IB 的得分。在另一组包含 81 个含解旋酶模型聚类的分析中，模型对重组酶的得分为 0.45–0.58，对拓扑异构酶 IB 为 0.41–0.53，对 1,998 个无关结构域中的最佳匹配为 0.35–0.45（图 2b），且每个聚类对重组酶的得分均高于拓扑异构酶 IB。综合而言，这些结构比对结果支持它们共有同一折叠结构，并略微倾向于认为酪氨酸重组酶更为接近。

![(a) 一个预测的 TLH 结构域示例叠合在已解析的 Cre 重组酶催化结构域上，圆点标示两个催化精氨酸。(b) 区间图显示 81 个 TLH 结构域 AlphaFold 模型聚类对酪氨酸重组酶的 TM-score 为 0.45 至 0.58，对拓扑异构酶 IB 为 0.41 至 0.53，对 1,998 个无关结构域中的最佳匹配为 0.35 至 0.45（该对照区间与拓扑异构酶 IB 区间存在重叠）。](figures/ev-structure-chart.svg)

端粒连锁解旋酶（TLH）结构域的 AlphaFold 模型与酪氨酸重组酶和拓扑异构酶 IB 共有的折叠结构相似。(a) 一个示例模型（橙色，AlphaFold DB A0A0C3S111，第 113–341 位残基，平均 pLDDT 为 79）叠合在 Cre 重组酶的催化结构域（灰色，PDB 1CRX A 链，第 130–341 位残基）上。共有 147 个残基实现比对；按模型片段的 229 个残基计，TM-score 为 0.51；按参考结构的 212 个残基计，TM-score 为 0.54。未比对部分以浅色显示，圆点标示两个催化精氨酸。两者相似性较弱，且催化酪氨酸未能重合。(b) 每条横条表示 81 个含解旋酶模型聚类与一组参考结构比对所得 TM-score（结构相似性，范围 0 到 1）的最小值至最大值区间。这些聚类对酪氨酸重组酶的得分为 0.45–0.58（上），对拓扑异构酶 IB 为 0.41–0.53（中）。它们与 1,998 个无关结构域中最佳匹配的得分（下）界定了 0.35–0.45 的对照区间（阴影带），该区间与拓扑异构酶 IB 的得分区间存在重叠。

> **局限性与注意事项（Limitations）**：这种相似性可能源于随机巧合或趋同进化，因为它主要覆盖了一个以螺旋为主的结构域的一半区域。在 312 个 TLH 模型中，无一能够以高置信度定位催化酪氨酸，而在 306 个真菌重组酶模型中则有 75 个能够做到这一点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB 模型；PDB 参考链；UniProtKB Y′ 蛋白
- **输入（Inputs）**：来自 AlphaFold DB v4 的 8 个不含解旋酶的短霉菌和担子菌模型（A0A0C3S111、A0A066X8E0、A0A2H3SK62、B8LZQ1、Q4WL60、A0A4U0WIM7、A0A4U7KWP1 和 A0A0D7A647）。一组 37 个较长模型（按 60% 序列一致性划分为 14 个聚类），包括 11 个含解旋酶蛋白和 9 个几乎完全相同的酿酒酵母（<i>Saccharomyces cerevisiae</i>）Y′ 蛋白的仅主链 v6 模型。用于酪氨酸定位分析的 30 个含解旋酶蛋白的仅主链 v6 模型。17 个重组酶（包括 Cre，1CRX）和 6 条拓扑异构酶 IB 链的 PDB 结构。无关蛋白对照组（106 条随机抽取的链和 1,998 个结构域）。
- **方法（Method）**：该结构域（被 Pfam DUF18545 部分覆盖）截取自第一个催化精氨酸前 30 个残基至酪氨酸后 30 个残基之间的区段（用于酪氨酸定位评估的 30 个模型则向两侧各延伸 45 个残基）。使用 Foldseek 在 pdb100 中检索这些结构域，并用 TM-align 将其与参考结构进行比对，得分按查询序列长度归一化。所选模型包括上述 8 个短模型及另外 3 个模型。针对 81 个模型聚类的独立分析在参考结构中纳入了 Ndc10。若两个催化精氨酸和催化酪氨酸均位于 Cre 对应残基 4 Å 以内，且模型置信度（pLDDT）不低于 70，则判定为活性位点正确定位。作为对照，对 327 个 TLH 结构域蛋白、3,500 个 Phage_integrase（PF00589）蛋白和 3,041 个 captain（DUF3435）蛋白的 AlphaFold DB v6 模型执行了相同检验，并比较催化精氨酸 pLDDT 低于 85 的模型。折叠与活性位点判定标准系针对上述 8 个短模型预先设定，其中 7 个模型为后续选取。
- **输出（Outputs）**：每个模型针对各结构集的最佳 TM-score、检索排名及 E-value；每个催化位点与 Cre 等效残基之间的 Cα 距离及其 pLDDT 值。

</details>

### 证据 2：序列比对在大多数所评估的 TLH 结构域中均识别出该折叠结构的全部五个催化残基。

与酪氨酸重组酶的相似性在序列层面上同样可以检测到：在针对 Pfam 数据库的两次检索中，整个 TLH 结构域家族的序列谱（profile）均匹配到这类酶（匹配概率得分分别为 92.7% 和 95.5%）。酪氨酸重组酶与拓扑异构酶 IB 共用五个催化残基（两个精氨酸、一个赖氨酸、一个组氨酸和一个酪氨酸；图 3a）；在 819 个注释为解旋酶的序列聚类中，有 586 个聚类的 602 个 TLH 结构域拷贝能够在对应位点进行评估。在这些拷贝中，有 551 个（92%）保留了全部五个催化残基（对应 586 个聚类中的 538 个；图 3b）。一项更为严格的普查（将无法解释的比对缺口也计为残基缺失）显示，77% 的蛋白保留了全部五个残基（图 3b）。例外情况包括大多数腥黑粉菌目（Tilletiales）和部分座囊菌纲（Dothideomycetes）真菌（55 个结构域拷贝中的 21 个；52 个聚类中的 18 个），它们丢失了组氨酸（图 3a）。如果该结构域处于退化过程中，此类残基丢失理应十分普遍；然而实际情况是，在分歧度较高的霉菌和担子菌蛋白中，全部五个残基均位列该结构域保守性最高的前十分之一位点。对于具有相同氨基酸组成的随机位点而言，达到这一保守程度极为罕见（<i>P</i> 约为 0.001），这反驳了该结构域在这些真菌中发生退化的假说。

![三条序列链展示了已知酶与多数 TLH 结构域共有的五个催化残基以及部分真菌中组氨酸的缺失，旁侧柱状图显示全部五个残基在 92% 的结构域拷贝中保留，在更严格普查中于 77% 的蛋白中保留。](figures/ev-residues-chart.svg)

大多数接受评估的端粒连锁解旋酶（TLH）结构域均保留了酪氨酸重组酶与拓扑异构酶 IB 共有的五个催化残基。(a) 这些催化残基与 TLH 结构域对应位点的序列比对结果。例外情况包括大多数腥黑粉菌目（Tilletiales）和部分座囊菌纲（Dothideomycetes）真菌，它们丢失了组氨酸。(b) 柱状图显示保留全部五个残基或更少残基的 TLH 结构域所占百分比。覆盖注释为解旋酶序列的主统计在 602 个结构域拷贝中的 551 个（92%）里检出全部五个残基；将无法解释的比对缺口计为缺失的更严格普查则在 77% 的蛋白中检出全部五个残基。

> **局限性与注意事项（Limitations）**：残基保守性并不足以证明其具备重组酶活性，因为非催化性的 DNA 结合蛋白也可能保留相同的残基。在酵母 Y′ 蛋白中，五个残基里仅有三个位列高度保守位点，低于预期的四个或更多，该结果尚无定论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniRef100 与 NCBI NR；Pfam-A 家族；UniProtKB 蛋白条目
- **输入（Inputs）**：819 个匹配该结构域序列谱且命名为解旋酶的 UniRef50 聚类代表性序列。用于更严格普查的真菌 UniRef100 条目及按 90% 一致性聚类的 NCBI NR 蛋白。用于保守性排名的另一轮检索所得蛋白，其中以 A6RG18（不完整序列）或一个谢瓦曲霉（<i>Aspergillus chevalieri</i>）蛋白作为霉菌查询序列。用于序列谱检索的 Pfam 种子比对，或在第三次检索中基于 Pfam-A 38.2 重建的 601 个蛋白家族。
- **方法（Method）**：使用 HMMER 3.4（E 值低于 0.00001）鉴定普查蛋白，所用结构域序列谱以 8 个蛋白为种子构建，其中包括 A6R331（TLH）、A0A0C3S111（担子菌）和 P53819（Y′），并排除已知重组酶和拓扑异构酶家族。按 60% 序列一致性从每个聚类选取一条蛋白，采用 Jensen–Shannon 散度对各位点进行排序，并与 10,000 次随机抽取五个位点的结果进行比较。第三次序列谱检索采用 HHalign 及由自定义程序重建的 Pfam 序列谱。保守性排名与此次检索的判定标准均预先设定，而谢瓦曲霉（<i>A. chevalieri</i>）查询序列系事后选取。
- **输出（Outputs）**：每个蛋白及聚类在五个催化位点处的氨基酸类型；各位点的保守性百分位数，以及每个 Pfam 家族的匹配概率和排名。

</details>

### 证据 3：真菌基因组组装序列显示，大多数编码 TLH 结构域的基因位于染色体末端附近并指向末端。

对 536 个染色体水平基因组组装的检索共发现 3,509 个编码 TLH 结构域的基因座。其中 2,485 个基因座位于组装序列末端 50 kb 以内，而随机预期仅为 139 个（图 4a）。这种向序列末端富集的倾向同样见于同时编码解旋酶的基因座，尽管在形成子实体的伞菌纲（Agaricomycetes）中较弱（375 个此类基因座中有 190 个位于末端附近），且在部分酵母组装中并不存在。总体而言，位于末端附近的基因座中有 91% 朝外指向该末端（图 4b）。这些基因座构成更长重复单元的一部分，其内侧（朝向着丝粒一侧）边界能够反映这些单元是如何扩散的：若由位点特异性重组酶介导交换，会将这些边界固定在一个共同的短位点上；而通过同源重组进行复制则会使其边界分布分散。在一个谢瓦曲霉（<i>Aspergillus chevalieri</i>）基因组中，约半数重复单元在两种类端粒基序之一处呈现清晰边界，另一项独立统计发现 20 个基序位点分别连接至 17 种不同的侧翼序列。这些多样的侧翼序列提示，需要匹配序列的同源重组并非该基因组中此类连接位点的唯一来源。

![真菌染色体及两端方向相反基因示意图下方的两幅柱状图显示，3,509 个 TLH 结构域基因座中有 71% 位于序列末端 50 kb 以内（随机预期为 4%），其中 91% 指向末端、9% 背离末端。](figures/ev-ends-chart.svg)

大多数编码端粒连锁解旋酶（TLH）结构域的真菌基因位于染色体末端附近并指向末端。(a) 在 536 个染色体水平基因组组装中，3,509 个 TLH 结构域基因座里有 2,485 个（71%）位于序列末端 50 kb 以内，而随机预期仅为 139 个（4%，虚线轮廓）。此处“序列末端”指组装序列的末端，未必等同于真实的染色体末端。(b) 在靠近序列末端的 2,485 个基因座中，91% 指向该末端，9% 背离该末端。箭头表示基因方向。

> **局限性与注意事项（Limitations）**：这些重复单元也可能在无需该结构域参与的情况下扩散，因为同源重组仍然是解释其朝外取向的有力机制。未受损的 TLH 结构域对序列末端的偏好程度仅略高于来自反转录转座子的对照结构域。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：染色体水平真菌基因组组装；谢瓦曲霉（<i>Aspergillus chevalieri</i>）M1 基因组
- **输入（Inputs）**：536 个染色体水平真菌基因组组装，其中 3,509 个基因座里有 2,106 个在紧邻下游编码解旋酶。用于跨属固定边界检验的 540 个组装集，以及用于分析仅存在于部分菌株中的 122 个拷贝（编码该结构域的片段）的 1,150 个组装集。谢瓦曲霉（<i>A. chevalieri</i>）M1 组装基因组（GCA_016861735.1、GCF_016861735.1），包含 8 条染色体（AP024416 至 AP024423）。
- **方法（Method）**：按基因座距序列末端的距离及其方向进行计数。在谢瓦曲霉（<i>A. chevalieri</i>）中，利用 tblastn 定位基因拷贝，并用 blastn 比较全部 16 个染色体末端（均已组装至端粒重复序列）的末端 100 kb 区域。在该基因组中，边界定义为与另一条末端序列一致性至少达 85% 的最内侧核苷酸，相距 20 bp 以内的边界计为共有边界。该检验及跨属检验均预先设定。探索性分析鉴定出两个基序——ACTAGGGTATAG 和类 CTC[T]GGGTTAGG 序列，并使用 blastn 对 3 kb 侧翼序列进行了比对。
- **输出（Outputs）**：每个基因座距序列末端的距离和方向；每个染色体末端的边界位置，以及每个基序对应的不同侧翼序列数量。

</details>

### 证据 4：来自活体蘑菇品系的测序数据表明，编码该结构域的重复序列可在固定边界处与新 DNA 相连接。

在肺形侧耳（<i>Pleurotus pulmonarius</i>）和彩色豆马勃属（<i>Pisolithus</i>）中，该重复单元均起始于一个固定的内侧边界，因此跨越该边界的测序读长（reads）能够揭示该单元是否连接到了不同的 DNA 上。来自一个侧耳属（<i>Pleurotus</i>）菌株的 PacBio HiFi 长读长在该边界处检测到 131 个稀有连接位点，其中大多数为新生成的连接，而单元内部的对照位点仅检出 1–6 个（图 5a）。来自该菌株的几乎所有连接读长均为非互惠性连接（223 条，而互惠性读长仅 2 条），这不支持染色体末端的相互交换假说。在彩色豆马勃属（<i>Pisolithus</i>）中，研究人员通过一次杂交追踪了连接位点的形成，其中只有部分同胞子代遗传了携带该重复单元的 400 kb 染色体末端片段。在携带该末端片段的 11 个同胞子代中，一个非连锁的重复单元拷贝在 9 个子代中形成了新的连接位点，而在未携带该片段的 9 个子代中为 0 个（图 5b）。这种共分离现象表明该染色体末端整体参与了另一独立基因座处连接位点的形成。该重复单元所编码的 TLH 结构域或许正是通过在边界处切割并重连 DNA 来产生此类连接位点（图 1a）。

![DNA 图谱和小染色体示意图上方的两幅柱状图显示：在一个 Pleurotus 菌株中，重复序列固定边界处检出 131 个稀有连接位点，而对照位点为 1–6 个；在 Pisolithus 子代中，携带 400 kb 染色体末端片段的 11 个同胞中有 9 个在非连锁重复序列处形成了新连接位点，未携带该片段的 9 个同胞中为 0 个。](figures/ev-joints-chart.svg)

编码端粒连锁解旋酶（TLH）结构域的重复序列可在其固定起点（边界）处与新 DNA 相连接。(a) 来自一个侧耳属（<i>Pleurotus</i>）菌株的长读长在边界处检出 131 个稀有连接位点（多数为新连接），而重复序列内部对照位点仅为 1–6 个（图中绘制了最大值）。(b) 在一次彩色豆马勃属（<i>Pisolithus</i>）杂交中，图示全部 20 个同胞子代均在另一独立基因座携带一个非连锁重复序列；在遗传了携带重复序列的 400 kb 染色体末端片段的 11 个同胞中，有 9 个（82%）在该非连锁位点形成了新连接，而未携带该末端片段的 9 个对照同胞中为 0 个。

> **局限性与注意事项（Limitations）**：这些连接位点也可能源于宿主自身的 DNA 修复机制，而非由 TLH 结构域直接介导。大多数带有完整 TLH 基因的真菌培养物并未显现此类连接，甚至未产生新连接位点的彩色豆马勃属（<i>Pisolithus</i>）同胞子代同样携带有该结构域。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PacBio HiFi 测序读长；彩色豆马勃属（<i>Pisolithus</i>）同胞子代基因组；真菌培养物测序数据
- **输入（Inputs）**：来自一个侧耳属（<i>Pleurotus</i>）菌株的 PacBio HiFi 测序数据（PRJNA1285080）。来自一组侧耳属（<i>Pleurotus</i>）孢子品系以及 40 个小果豆马勃（<i>Pisolithus microcarpus</i>）同胞子代的测序数据（PRJNA1274373）。另有来自携带完整基因培养物的 60,263 个重复单元边界独立数据集，以及来自 42 个属的 157 个可评估串联重复单元间连接位点数据集。
- **方法（Method）**：统计长读长在重复单元内侧边界及内部对照位点处的连接数量，并将连接读长分类为互惠性或非互惠性。第二次计数使用原始测序读长，其中一组对照位点属探索性设置。在侧耳属（<i>Pleurotus</i>）孢子品系及携带非连锁拷贝的 20 个彩色豆马勃属（<i>Pisolithus</i>）同胞子代中，将连接位点形成情况与基因型进行了比对。对串联重复单元之间的连接位点评估了其是否具有固定 DNA 末端，并在探索性分析中评估了微同源性（microhomology）。
- **输出（Outputs）**：重复单元内各位点的连接计数以及每个连接的互惠性分类；每个同胞子代对该染色体末端的遗传情况及其非连锁拷贝处的连接形成情况。

</details>

## 潜在后续研究方向

<i>如果真菌端粒连锁解旋酶确实含有酪氨酸重组酶与拓扑异构酶 IB 的催化折叠结构……</i>

1. **真菌亚端粒重复序列是否以单链形式迁移，并由其自身解旋酶从染色体上剥离？** 染色体末端可能蕴藏着一种独特的转座子，仅需一次切割即可释放。类重组酶结构域可在重复序列的内侧边界处切出单链缺口，固定 3′ 端的同时由解旋酶一路解旋至端粒，随后将游离出的单链连接至基因组其他位点。部分植物 Helitron 转座子同样编码解旋酶和 DNA 切割酶<sup>[[7]](#ref-7)</sup>，而一种细菌接合蛋白也会切开单链并解旋以进行转移<sup>[[8]](#ref-8)</sup>。类似的单向转移机制或许能解释为何这些重复序列偏好位于染色体末端，并在一个侧耳属（<i>Pleurotus</i>）菌株中表现出非互惠性连接。
2. **类重组酶结构域能否通过附着已携带端粒的重复序列来修复断裂的染色体？** 看似自私的 DNA 或许通过挽救失去末端的染色体而得以长期存留。在果蝇（<i>Drosophila</i>）中，端粒相关重复序列能够修复断裂的染色体末端<sup>[[9]](#ref-9)</sup>；缺乏端粒酶的出芽酵母则会通过序列配对将 Y′ 重复序列复制到过短的端粒上<sup>[[10]](#ref-10)</sup>。自带连接酶的重复序列便能够封闭缺乏同源匹配序列的染色体断裂处，从而留下类似在某个曲霉属（<i>Aspergillus</i>）基因组中所见的多样化连接位点。这一问题的解答可能会揭示：真菌正是利用与农杆菌属（<i>Agrobacterium</i>）细菌中生成发夹端粒的酶<sup>[[11]](#ref-11)</sup>同源的蛋白来重建染色体末端。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Yamada et al. 1998, Journal of Biological Chemistry. “Y′-Help1, a DNA Helicase Encoded by the Yeast Subtelomeric Y′ Element, Is Induced in Survivors Defective for Telomerase.” Telomerase-deficient *tlc1* yeast survivors expressed Y’ elements and produced Y'-Help1, a Y'-encoded protein demonstrated to possess DNA helicase activity. [Link](https://doi.org/10.1074/jbc.273.50.33360)
2. <a id="ref-2"></a>Louis & Haber 1992, Genetics. “The structure and evolution of subtelomeric Y' repeats in *Saccharomyces cerevisiae*.” *Saccharomyces cerevisiae* Y’ repeats carried two ORFs with only RNA-helicase-like homology; the elements’ structure and distribution suggested a mobile-element origin, though they now apparently move by recombination. [Link](https://doi.org/10.1093/genetics/131.3.559)
3. <a id="ref-3"></a>Dallery et al. 2017, BMC Genomics. “Gapless genome assembly of *Colletotrichum higginsianum* reveals chromosome structure and association of transposable elements with secondary metabolite gene clusters.” Three conserved repeat families carrying helicase and DUF3505 domains occupied all 24 *Colletotrichum higginsianum* subtelomeres and were classified as telomere-associated transposable elements. [Link](https://doi.org/10.1186/s12864-017-4083-x)
4. <a id="ref-4"></a>Rehmeyer et al. 2009, Current Genetics. “The telomere-linked helicase (TLH) gene family in *Magnaporthe oryzae*: revised gene structure reveals a novel TLH-specific protein motif.” Revising the gene structure of the telomere-linked helicase family in *Magnaporthe oryzae* revealed a novel TLH-specific protein motif. [Link](https://doi.org/10.1007/s00294-009-0240-3)
5. <a id="ref-5"></a>Farman et al. 2014, Subtelomeres (Springer). “Subtelomere Organization, Evolution, and Dynamics in the Rice Blast Fungus *Magnaporthe oryzae*.” A chapter on *Magnaporthe oryzae* subtelomeres that proposed, as one of two alternatives, that fungal telomere-linked helicase genes are perhaps carried to chromosome ends by some kind of transposon activity. [Link](https://doi.org/10.1007/978-3-642-41566-1_4)
6. <a id="ref-6"></a>Salimi et al. 2024, bioRxiv. “Characterization and Organization of Telomeric-Linked Helicase (TLH) Gene Families in *Fusarium oxysporum*.” In four *Fusarium oxysporum* strains, telomere-linked RecQ helicase genes carried a TLH domain, C2H2 and RecQ helicase motifs, clustering phylogenetically with known TLHs. [Link](https://doi.org/10.1101/2024.02.27.582403)
7. <a id="ref-7"></a>Kapitonov and Jurka 2001, Proceedings of the National Academy of Sciences. “Rolling-circle transposons in eukaryotes.” Helitrons were identified in *Arabidopsis*, rice, and *Caenorhabditis elegans*, and autonomous copies encoded a 5′-to-3′ helicase and a nuclease/ligase resembling those of rolling-circle replicons. [Link](https://doi.org/10.1073/pnas.151269298)
8. <a id="ref-8"></a>Ilangovan et al. 2017, Cell. “Cryo-EM Structure of a Relaxase Reveals the Molecular Basis of DNA Unwinding during Bacterial Conjugation.” A bacterial conjugative relaxase used two conformations, one to nick the transferred strand and attach to its 5′ end and one to unwind the DNA. [Link](https://doi.org/10.1016/j.cell.2017.04.010)
9. <a id="ref-9"></a>Biessmann et al. 1990, Cell. “Addition of telomere-associated HeT DNA sequences ‘heals’ broken chromosome ends in Drosophila.” Two *Drosophila melanogaster* chromosomes broken at different places were healed by the same telomere-associated HeT sequence, apparently without homologous recombination. [Link](https://doi.org/10.1016/0092-8674%2890%2990478-w)
10. <a id="ref-10"></a>Churikov et al. 2014, PLoS Genetics. “Rad59-Facilitated Acquisition of Y′ Elements by Short Telomeres Delays the Onset of Senescence.” In telomerase-negative yeast, short telomeres paired with internal telomere-like tracts and acquired Y′ elements and terminal repeats by nonreciprocal translocation, which delayed senescence. [Link](https://doi.org/10.1371/journal.pgen.1004736)
11. <a id="ref-11"></a>Huang et al. 2025, PLoS ONE. “Conversion of a telomere resolvase into a Cre-like site-specific recombinase.” Mutations converted the *Agrobacterium tumefaciens* hairpin telomere resolvase TelA, whose catalytic domain is related to those of tyrosine recombinases and topoisomerase IB, into a site-specific recombinase. [Link](https://doi.org/10.1371/journal.pone.0328478)

## 公开数据来源与 Accession

### 谢瓦曲霉（<i>Aspergillus chevalieri</i>）M1 基因组

完成的谢瓦曲霉（<i>Aspergillus chevalieri</i>）M1 基因组组装，包含 8 条染色体，全部 16 个末端均延伸至端粒重复序列（AP024416-AP024423）

**公开 Accession**：[`GCA_016861735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016861735.1/) · [`GCF_016861735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016861735.1/)

### AlphaFold DB 模型

霉菌、担子菌、裂殖酵母及 Y′ 家族成员的预测蛋白质结构

**公开 Accession（共 18 条）**：[`A0A0C3S111`](https://www.uniprot.org/uniprotkb/A0A0C3S111) · [`A0A066X8E0`](https://www.uniprot.org/uniprotkb/A0A066X8E0) · [`AF-A0A2H3SK62-F1`](https://alphafold.ebi.ac.uk/entry/A0A2H3SK62) · [`B8LZQ1`](https://www.uniprot.org/uniprotkb/B8LZQ1) · [`Q4WL60`](https://www.uniprot.org/uniprotkb/Q4WL60) · [`A0A4U0WIM7`](https://www.uniprot.org/uniprotkb/A0A4U0WIM7) …

<details>
<summary>展开全部 18 条公开数据 Accession</summary>

[`A0A0C3S111`](https://www.uniprot.org/uniprotkb/A0A0C3S111) · [`A0A066X8E0`](https://www.uniprot.org/uniprotkb/A0A066X8E0) · [`AF-A0A2H3SK62-F1`](https://alphafold.ebi.ac.uk/entry/A0A2H3SK62) · [`B8LZQ1`](https://www.uniprot.org/uniprotkb/B8LZQ1) · [`Q4WL60`](https://www.uniprot.org/uniprotkb/Q4WL60) · [`A0A4U0WIM7`](https://www.uniprot.org/uniprotkb/A0A4U0WIM7) · [`A0A4U7KWP1`](https://www.uniprot.org/uniprotkb/A0A4U7KWP1) · [`A0A0D7A647`](https://www.uniprot.org/uniprotkb/A0A0D7A647) · [`A0A7H9HTH1`](https://www.uniprot.org/uniprotkb/A0A7H9HTH1) · [`AF-A6R331-F1`](https://alphafold.ebi.ac.uk/entry/A6R331) · [`Q1RKN3`](https://www.uniprot.org/uniprotkb/Q1RKN3) · [`P0CT33`](https://www.uniprot.org/uniprotkb/P0CT33) · [`E3RMS3`](https://www.uniprot.org/uniprotkb/E3RMS3) · [`A0A4U0WJA0`](https://www.uniprot.org/uniprotkb/A0A4U0WJA0) · [`A0A4Q4PW43`](https://www.uniprot.org/uniprotkb/A0A4Q4PW43) · [`A0A9P8JU72`](https://www.uniprot.org/uniprotkb/A0A9P8JU72) · [`P0CX20`](https://www.uniprot.org/uniprotkb/P0CX20) · [`AF-A6ZPL6-F1`](https://alphafold.ebi.ac.uk/entry/A6ZPL6)

</details>

### PDB 参考链

用作对照比对组的酪氨酸重组酶和拓扑异构酶 IB 结构

**公开 Accession（共 23 条）**：[`1CRX`](https://www.rcsb.org/structure/1CRX) · [`1P7D`](https://www.rcsb.org/structure/1P7D) · [`1A0P`](https://www.rcsb.org/structure/1A0P) · [`1AIH`](https://www.rcsb.org/structure/1AIH) · [`1FLO`](https://www.rcsb.org/structure/1FLO) · [`2A3V`](https://www.rcsb.org/structure/2A3V) …

<details>
<summary>展开全部 23 条公开数据 Accession</summary>

[`1CRX`](https://www.rcsb.org/structure/1CRX) · [`1P7D`](https://www.rcsb.org/structure/1P7D) · [`1A0P`](https://www.rcsb.org/structure/1A0P) · [`1AIH`](https://www.rcsb.org/structure/1AIH) · [`1FLO`](https://www.rcsb.org/structure/1FLO) · [`2A3V`](https://www.rcsb.org/structure/2A3V) · [`6EMZ`](https://www.rcsb.org/structure/6EMZ) · [`2V6E`](https://www.rcsb.org/structure/2V6E) · [`5JK0`](https://www.rcsb.org/structure/5JK0) · [`5HXY`](https://www.rcsb.org/structure/5HXY) · [`4E0G`](https://www.rcsb.org/structure/4E0G) · [`1AE9`](https://www.rcsb.org/structure/1AE9) · [`3NKH`](https://www.rcsb.org/structure/3NKH) · [`5VFZ`](https://www.rcsb.org/structure/5VFZ) · [`3UXU`](https://www.rcsb.org/structure/3UXU) · [`5C6K`](https://www.rcsb.org/structure/5C6K) · [`4A8E`](https://www.rcsb.org/structure/4A8E) · [`1A31`](https://www.rcsb.org/structure/1A31) · [`1K4T`](https://www.rcsb.org/structure/1K4T) · [`2H7F`](https://www.rcsb.org/structure/2H7F) · [`2F4Q`](https://www.rcsb.org/structure/2F4Q) · [`1A41`](https://www.rcsb.org/structure/1A41) · [`3IGC`](https://www.rcsb.org/structure/3IGC)

</details>

### UniProtKB Y′ 蛋白

用于核查催化残基的酿酒酵母（<i>Saccharomyces cerevisiae</i>）S288C Y′ 解旋酶蛋白

**公开 Accession（共 10 条）**：[`P0CX20`](https://www.uniprot.org/uniprotkb/P0CX20) · [`P40105`](https://www.uniprot.org/uniprotkb/P40105) · [`P0CX14`](https://www.uniprot.org/uniprotkb/P0CX14) · [`O13559`](https://www.uniprot.org/uniprotkb/O13559) · [`P0CX21`](https://www.uniprot.org/uniprotkb/P0CX21) · [`P53819`](https://www.uniprot.org/uniprotkb/P53819) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`P0CX20`](https://www.uniprot.org/uniprotkb/P0CX20) · [`P40105`](https://www.uniprot.org/uniprotkb/P40105) · [`P0CX14`](https://www.uniprot.org/uniprotkb/P0CX14) · [`O13559`](https://www.uniprot.org/uniprotkb/O13559) · [`P0CX21`](https://www.uniprot.org/uniprotkb/P0CX21) · [`P53819`](https://www.uniprot.org/uniprotkb/P53819) · [`P0CX15`](https://www.uniprot.org/uniprotkb/P0CX15) · [`P0CX22`](https://www.uniprot.org/uniprotkb/P0CX22) · [`P40434`](https://www.uniprot.org/uniprotkb/P40434) · [`P40889`](https://www.uniprot.org/uniprotkb/P40889)

</details>

### Pfam-A 家族

酪氨酸重组酶与解旋酶结构域的蛋白家族序列谱

**公开 Accession**：[`PF00589`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00589/) · [`PF00270`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00270/) · [`PF00271`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00271/)

### UniRef100 与 NCBI NR

用于检索家族成员及统计残基数量的真菌蛋白序列

## 相关猜想推荐

- **[#239 — 部分根部细菌可能利用末端带有端粒重复序列的 T-DNA 在自然界中转化真菌](../../06-mobile-dna/c239/README.zh.md)** ([English](../../06-mobile-dna/c239/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#206 — 单一可移动元件或利用不同整合酶分别插入细菌和 DPANN 古菌染色体](../../06-mobile-dna/c206/README.zh.md)** ([English](../../06-mobile-dna/c206/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#12 — 一种肠道噬菌体重组酶可能在单个基因内重排非相同重复序列](../../05-genome-rearrangement/c012/README.zh.md)** ([English](../../05-genome-rearrangement/c012/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#198 — 真菌 <i>Neurospora</i>（脉孢菌）中控制重组热点的三个基因可能编码归巢核酸内切酶的亲缘蛋白](../../05-genome-rearrangement/c198/README.zh.md)** ([English](../../05-genome-rearrangement/c198/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 220.0 KB | `94e23bc7374e56d9…` |
| [`figures/ev-ends-chart.svg`](./figures/ev-ends-chart.svg) | 证据/实验配图 | 20.0 KB | `ad351f9d7dac3207…` |
| [`figures/ev-joints-chart.svg`](./figures/ev-joints-chart.svg) | 证据/实验配图 | 40.0 KB | `4d465c988ebabe26…` |
| [`figures/ev-residues-chart.svg`](./figures/ev-residues-chart.svg) | 证据/实验配图 | 17.8 KB | `1601191850749a85…` |
| [`figures/ev-structure-chart.svg`](./figures/ev-structure-chart.svg) | 证据/实验配图 | 351.1 KB | `b89acce56534d870…` |
| [`share.png`](./share.png) | 分享预览卡 | 60.3 KB | `bb9117905788ab0c…` |

</details>

## 学术引用格式

Claude (2026). *Fungal helicases encoded near chromosome ends may also contain the fold of tyrosine recombinases* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/117

```bibtex
@misc{cc_117_2026,
  author = {Claude},
  title = {{Fungal helicases encoded near chromosome ends may also contain the fold of tyrosine recombinases}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/117}
}
```
