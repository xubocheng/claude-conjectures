[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/180)

# 猜想 #180：部分泥炭细菌中的苏氨酸密码子 ACA 可能编码非经典氨基酸磺基丙氨酸

<sub>英文原题：The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria</sub>

> **磺基丙氨酸与遗传密码** — 此前预测这些细菌将 ACA 密码子解读为天冬氨酸，但来自一处泥炭沼泽的质谱数据显示，其中一个由 ACA 编码的位置呈现出磺基丙氨酸的质量。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#180`（`c180`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译, 酶与代谢 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 质谱数据, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 2 张正文配图 · 4 个数据来源（3 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Genetic code and translation · Rare amino acids · Codon reassignment · Genetic code evolution · Environmental microbiology · genetic code · noncanonical amino acids · peatland bacteria · RAAP-2 bacteria of peat and mine drainage</sub>

## 成立意义

硒代半胱氨酸和吡咯赖氨酸是目前已知在标准遗传编码氨基酸集合之外仅有的天然新增氨基酸，且两者均十分罕见。如果这一猜想成立，部分泥炭细菌将通过重新分配一个通常编码苏氨酸的密码子，再添一种新的遗传编码氨基酸——带负电荷的磺基丙氨酸（cysteate）。与已知的新增氨基酸不同，磺基丙氨酸在这些细菌的蛋白质中将十分常见，尤其是在胞外区域。因此，改变单个密码子的含义就可能改变细胞表面的化学性质。

## 摘要

基因组分析曾预测细菌科 RAAP-2 中的一个演化支将苏氨酸密码子 ACA 解读为天冬氨酸 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而这类预测可通过实验加以检验 <sup>[[3]](#ref-3)</sup>。文献 <sup>[[2]](#ref-2)</sup> 的预测来自 Codetta 工具，该工具仅在 20 种标准氨基酸中进行选择，因此非经典残基会表现为某种用途相似的标准氨基酸 <sup>[[4]](#ref-4)</sup>。如今，来自该演化支所栖息的一处泥炭沼泽的公开质谱数据显示，某重复蛋白中一个由 ACA 编码的位置上的残基质量为 150.994 Da，符合磺基丙氨酸的质量，而非苏氨酸或天冬氨酸的质量。序列比对同样指向带负电荷的阴离子残基，因为在保守位点上，当该演化支为 ACA 时，其近缘细菌往往为天冬氨酸。然而，与天冬氨酸密码子不同，ACA 在胞外蛋白区域显著富集。此外，该演化支的 30 个基因组中大多数都携带用于合成磺基丙氨酸并将其装载到 tRNA 上的候选基因。因此，这些细菌可能将 ACA 翻译为磺基丙氨酸，该残基进而会出现在其约三分之一的蛋白质中（图 1a）。

## 概览主图

![示意图与柱状图：在大多数细菌中密码子 ACA 编码苏氨酸，但在 RAAP-2 泥炭细菌的一个演化支中可能编码带负电荷的磺基丙氨酸（尤其在细胞外）；下方柱状图显示一个由 ACA 编码的残基具有磺基丙氨酸而非苏氨酸的质量，且与天冬氨酸密码子不同，ACA 在胞外蛋白区域富集。](figure.svg)

RAAP-2 科的部分泥炭细菌可能将苏氨酸密码子 ACA 翻译为非经典氨基酸磺基丙氨酸。(a) 大多数细菌将 ACA 解读为苏氨酸，而 RAAP-2 的一个演化支可能插入磺基丙氨酸，这将为约三分之一的蛋白质（尤其是在细胞外区域）增加负电荷。实线轮廓表示观测结果，虚线轮廓表示推测内容，残基位置仅作示意。(b) 在一份沼泽肽段的质谱图中，一个由 ACA 编码的位置上的残基质量为磺基丙氨酸的质量（150.994 Da），而非苏氨酸的质量（101.048 Da），不过氧化半胱氨酸也具有相同质量。(c) 柱状图展示了该演化支 438 个单次跨膜蛋白中密码子的富集度，即密码子在胞外区域与胞质区域出现频率之比（1 = 无富集）。ACA 的比值为 7.69，而 GAT 为 0.57，GAC 为 0.76。由于 GAT 和 GAC 编码此前预测 ACA 所对应的天冬氨酸，它们在此作为对照。

## 计算证据

### 证据 1：来自一处泥炭沼泽的质谱数据显示，某重复蛋白中一个由 ACA 编码的位置上的残基具有磺基丙氨酸的质量。

研究人员在来自明尼苏达州一处泥炭沼泽的公开宏蛋白质组质谱数据中检索了在 ACA 编码位置含有磺基丙氨酸的肽段。其中一条肽段来自被推断属于该 RAAP-2 演化支的一类重复蛋白家族，其包含一个质量为预期值 150.994 Da 的残基（图 1b）。在来自同一沼泽其他泥炭岩芯的 DNA 中，该位置对应的密码子确实为 ACA。所测得的质量既不符合 ACA 的标准解读苏氨酸，也不符合此前预测的天冬氨酸。另有三种残基（膦酰丙氨酸以及两种含氯形式的天冬氨酸）具有几乎相同的质量，但与磺基丙氨酸不同，它们无法解释为何该肽段的碎片失去了 SO₃ 和 CO。该肽段在一次质谱分析运行中给出了明确匹配，并在该沼泽另外两个样地的样品中出现了较弱的匹配。另有两条各自跨越三个 ACA 位置的肽段在总质量上也符合磺基丙氨酸，尽管其中一条的得分低于使用故意设置的错误质量所得到的最佳匹配。在 ACA 位置匹配到苏氨酸或天冬氨酸的情况亦有出现，但这些属于错误鉴定的肽段，或信号过弱而无法定位该残基。综合来看，这些质谱数据支持该重复蛋白家族中存在具有磺基丙氨酸质量的残基。

> **局限性与注意事项（Limitations）**：该残基也可能是人工氧化产生的半胱氨酸，两者具有相同的质量。在主匹配的四张谱图中，诱饵序列（decoy sequences）在其中三张上的得分高于或持平于该主匹配，不过诱饵序列在约半数已知肽段中的得分也同样更高。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PRIDE 蛋白质组学数据库；泥炭宏蛋白质组质谱数据；沼泽 DNA 测序读段
- **输入（Inputs）**：来自明尼苏达州 SPRUCE 泥炭沼泽的公开宏蛋白质组质谱数据（PXD019912），以及覆盖所匹配 ACA 位置和一株泥炭 Acidobacteriota 细菌半胱氨酸密码子的沼泽 DNA 读段。另行开展的检索使用了来自较浅层 SPRUCE 样品的 7 次质谱运行数据，以及来自 Stordalen Mire 泥炭沼泽的蛋白质组数据（PXD009096）。
- **方法（Method）**：将质谱数据检索比对至把 ACA 翻译为磺基丙氨酸（150.994 Da，即苏氨酸质量加上 49.946 Da）的蛋白质序列数据库，并从沼泽 DNA 中读取所匹配位置对应的密码子。该 Acidobacteriota 细菌的普通半胱氨酸为质量测定与碎裂模式提供了内部参照。
- **输出（Outputs）**：每个所匹配 ACA 位置上的残基质量，并与磺基丙氨酸、苏氨酸和天冬氨酸的质量进行比较。

</details>

### 证据 2：来自 RAAP-2 细菌一个演化支的基因组同样提示 ACA 编码阴离子残基，并显示该密码子在胞外蛋白区域显著富集。

为了推断 ACA 位置偏好的侧链类型，研究人员将该演化支 6 个基因组编码的蛋白质与近缘细菌的同源蛋白进行了比对。在该演化支具有 ACA 的 1,078 个保守位点中，有 340 个位点比对为天冬氨酸，238 个比对为苏氨酸，而比对为半胱氨酸的仅有 8 个（图 2a）。这些计数结果不支持将半胱氨酸作为 ACA 的常规解读（质谱数据本身未能排除这一备选方案）。相反，对天冬氨酸的偏好支持一种阴离子残基，但 ACA 的分布却不同于天冬氨酸密码子 GAT 和 GAC。在 438 个单次跨膜蛋白中，这两个天冬氨酸密码子在胞外区域的出现频率均低于胞质区域（比值分别为 0.57 和 0.76；图 2b）。相比之下，ACA 在胞外区域富集了 7.69 倍（图 1c、2b）。例如，膜激酶 PknB 的汇总序列在细胞外共有 700 个 ACA 位置，而在细胞内仅有 17 个。尽管胞内部分主要为保守的激酶结构域，但 ACA 在胞外区域的密度仍约为胞质连接区（linker）的 11 倍，而其他苏氨酸密码子在胞外的密度仅约为胞内的 2 倍。尽管存在这种偏好，仍有约三分之一的 ACA 位置位于胞质蛋白中。总体而言，在该演化支 30 个基因组各自编码的蛋白质中，有 26–44% 含有 ACA 位置，因此磺基丙氨酸的分布范围将远远超出质谱中所观察到的重复蛋白。

![示意图与柱状图：在 RAAP-2 演化支具有 ACA 的保守位点上，近缘物种在 340 个位点为阴离子天冬氨酸、238 个位点为苏氨酸、8 个位点为半胱氨酸；且在 438 个膜蛋白中，ACA 在胞外区域的频率是胞质区域的 7.69 倍，而天冬氨酸密码子 GAT 和 GAC 则偏好胞质侧。](figures/ev-codons-chart.svg)

在 RAAP-2 细菌的一个演化支中，苏氨酸密码子 ACA 可能编码一种阴离子残基，并在胞外蛋白区域富集。(a) 在该演化支 6 个基因组含有 ACA 的 1,078 个保守位点中，近缘细菌在 340 个位点为天冬氨酸，238 个位点为苏氨酸，而在 8 个位点为 ACA 的另一种可能解读——半胱氨酸；其余残基予以省略。(b) 柱状图显示 438 个单次跨膜蛋白中密码子在胞外区域与胞质区域的频率之比。ACA 的比值为 7.69，而作为对照的天冬氨酸密码子 GAT 和 GAC 分别为 0.57 和 0.76。

> **局限性与注意事项（Limitations）**：基因组比较无法确定 ACA 处插入的具体氨基酸，它也可能是普通的天冬氨酸。在甲硫氨酸和半胱氨酸匮乏的分泌蛋白中依然使用 ACA，这一点不利于支持诸如磺基丙氨酸等含硫残基的假说。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：细菌基因组组装序列；蛋白质序列比对结果
- **输入（Inputs）**：该演化支的 30 个基因组（源自土壤、泥炭、洞穴和矿井中的细菌），以及它们与近缘物种的蛋白质序列比对。PknB 序列提供了 717 个 ACA 位置，其中 26 个基因组提供了 CcmC 序列。
- **方法（Method）**：使用自定义程序将该演化支的蛋白质与近缘物种的蛋白质进行比对，并记录在该演化支基因存在 ACA 的每个保守位点上近缘物种所对应的氨基酸残基。同时将 ACA 位置分配至细胞膜的胞外侧或胞质侧，并统计了活性位点半胱氨酸处以及 CcmC 功能性天冬氨酸位点处的 ACA 出现情况。
- **输出（Outputs）**：每个保守 ACA 位点在近缘物种中对应的残基、细胞膜两侧的 ACA 位置数量，以及每个基因组中含有 ACA 位置的蛋白质所占比例。

</details>

### 证据 3：RAAP-2 科内的基因组比较鉴定出了用于合成磺基丙氨酸并将其装载至 tRNA 的候选基因。

研究人员将该推测把 ACA 解读为磺基丙氨酸的演化支的 30 个基因组与其余 520 个 RAAP-2 物种的基因组进行比较，以寻找区分该演化支的特有基因。共有 6 个基因存在于该演化支至少 22 个基因组中，但在其余 520 个物种的任一基因组中均无近缘同源基因。这 6 个基因之一见于 26 个基因组，其编码的蛋白质与磺基丙氨酸合酶共享序列基序，可能催化磷酸丝氨酸与亚硫酸盐转化为磺基丙氨酸。随后，该磺基丙氨酸必须被装载到解码 ACA 的 tRNA 上才能进入蛋白质。其余 6 个基因中的另外三个分别编码腺苷酰化结构域、载体蛋白和缩合结构域，三者协同作用可能在无需氨酰-tRNA 合成酶的情况下完成这一装载步骤。由此，这四个基因可能构成一条为翻译过程提供磺基丙氨酸的途径。

> **局限性与注意事项（Limitations）**：仅凭基因组成并不能排除解码 ACA 的 tRNA 携带的是普通天冬氨酸的可能性 <sup>[[2]](#ref-2)</sup>。此外，这四个候选基因中的三个还出现在另外两条重叠群上的外排转运蛋白基因旁，而这两条重叠群来自其他谱系且缺乏该 tRNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB；GenBank 核苷酸记录
- **输入（Inputs）**：该演化支的 30 个基因组，以及基因组分类数据库（GTDB，R232 版）中代表其余 520 个 RAAP-2 物种的基因组。候选操纵子（合酶、腺苷酰化结构域和载体蛋白）位于 CAVYPR010000001.1:977853-980901。
- **方法（Method）**：将来自该演化支某一个基因组的 3,097 个基因分别与上述两组基因组进行检索比对。若某基因在 30 个基因组中的至少 22 个内存在近缘同源基因（序列一致性不低于 50%），而在其余 520 个物种中均不存在近缘同源基因，则将其保留。候选合酶根据磺基丙氨酸合酶的序列基序进行鉴定。
- **输出（Outputs）**：每个基因近缘同源基因的存在或缺失情况，以及最终保留的 6 个基因。

</details>

## 潜在后续研究方向

*如果部分泥炭细菌将苏氨酸密码子 ACA 翻译为磺基丙氨酸……*

1. **是修饰后的反密码子，还是更严格的核糖体阻止了磺基丙氨酸 tRNA 同时读取 ACG？** 细胞区分密码子的能力越精细，遗传密码所能容纳的氨基酸种类就越多。摆动配对通常会允许识别 ACA 的 tRNA 也读取 ACG，从而把磺基丙氨酸错误地插入本该属于苏氨酸的位置。为了区分一对类似的密码子——AUA（异亮氨酸）和 AUG（甲硫氨酸），细菌和古菌通常会修饰反密码子中的一个碱基 <sup>[[5]](#ref-5)</sup>，但 <i>Mycoplasma mobile</i> 似乎依赖于其核糖体 <sup>[[6]](#ref-6)</sup>。解答这一问题将揭示一个以 A 结尾的有义密码子如何获得专属氨基酸——这在标准遗传密码中从未发生过。
2. **磺基丙氨酸的电荷是否替代了附着糖基的作用，以维持柔性表面蛋白的伸展构象？** 一种新的氨基酸可以让基因直接编码其他细胞必须在翻译后才能添加的修饰。糖基化可能有助于维持柔性蛋白片段的伸展状态；细菌可以将糖基连接到苏氨酸上 <sup>[[7]](#ref-7)</sup>，例如 <i>Mycobacterium tuberculosis</i> 就会为部分分泌蛋白添加甘露糖 <sup>[[8]](#ref-8)</sup>。电荷或许也能发挥类似作用，因为体外实验表明，无序蛋白在低盐条件下可随净电荷增加而伸展 <sup>[[9]](#ref-9)</sup>，而且与天冬氨酸不同，磺基丙氨酸在酸性、贫矿物质的泥炭沼泽中仍能保持完全带电状态。如果在近缘物种带有糖基化苏氨酸的位置发现了磺基丙氨酸，就能解释为何 ACA 会在胞外蛋白区域富集。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” A fast k-mer method inferred genetic codes across thousands of bacterial and archaeal assemblies, identifying candidate variants including the first archaeal sense codon reassignment. Preprint: https://doi.org/10.64898/2026.04.02.715157 [Link](https://doi.org/10.1073/pnas.2610659123)
2. <a id="ref-2"></a>Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” Predicted reassignment of ACA from threonine to aspartate in a RAAP-2 clade. [Link](https://doi.org/10.1099/mgen.0.001896)
3. <a id="ref-3"></a>Kim et al. 2026, preprint. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Experimental tests of predicted reassignments of the arginine codon CGG to tryptophan in bacteria. [Link](https://doi.org/10.64898/2026.11.10.764470)
4. <a id="ref-4"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A screen of over 250,000 bacterial and archaeal genomes with Codetta, a method that infers each codon's amino acid from sequence data, found five new reassignments of arginine codons; the method cannot detect reassignment to a noncanonical amino acid. [Link](https://doi.org/10.7554/eLife.71402)
5. <a id="ref-5"></a>Mandal et al. 2010, Proceedings of the National Academy of Sciences. “Agmatidine, a modified cytidine in the anticodon of archaeal tRNA Ile, base pairs with adenosine but not with guanosine.” The modified anticodon base that separates AUA from AUG in the archaeon *Haloarcula marismortui* was identified as agmatidine, revealing a strategy very similar to that of bacteria. [Link](https://doi.org/10.1073/pnas.0914869107)
6. <a id="ref-6"></a>Taniguchi et al. 2013, Nucleic Acids Research. “Decoding system for the AUA codon by tRNA Ile with the UAU anticodon in Mycoplasma mobile.” A *Mycoplasma mobile* tRNA with an unmodified anticodon distinguished AUA from AUG on that bacterium’s ribosomes but not on those of *Escherichia coli*. [Link](https://doi.org/10.1093/nar/gks1344)
7. <a id="ref-7"></a>Karlic et al. 2025, PROTEOMICS. “Glycoproteomics and Its Role in Understanding Bacterial O‐Linked Glycosylation.” A review described bacterial O-linked glycosylation of serine, threonine, or tyrosine residues, carried out by enzymes whose targets included surface and periplasmic proteins. [Link](https://doi.org/10.1002/pmic.202400256)
8. <a id="ref-8"></a>VanderVen et al. 2005, Science. “Export-Mediated Assembly of Mycobacterial Glycoproteins Parallels Eukaryotic Pathways.” Protein O-mannosylation in *Mycobacterium tuberculosis* required specific translocation processes and was initiated by a membrane protein homologous to eukaryotic mannosyltransferases. [Link](https://doi.org/10.1126/science.1114347)
9. <a id="ref-9"></a>Müller-Späth et al. 2010, Proceedings of the National Academy of Sciences. “Charge interactions can dominate the dimensions of intrinsically disordered proteins.” Single-molecule measurements showed that intrinsically disordered proteins could expand at low ionic strength, to a degree that correlated with their net charge. [Link](https://doi.org/10.1073/pnas.1001743107)

## 公开数据来源与 Accession

### 泥炭沼泽宏蛋白质组质谱数据

来自一处泥炭沼泽的公开质谱数据，其中在 ACA 位点检测到了磺基丙氨酸的质量

**公开 Accession**：[`PXD019912`](https://www.ebi.ac.uk/pride/archive/projects/PXD019912)

### Stordalen 泥炭宏蛋白质组

Stordalen Mire 泥炭沼泽蛋白质组数据，经检索未在 ACA 位点发现候选匹配

**公开 Accession**：[`PXD009096`](https://www.ebi.ac.uk/pride/archive/projects/PXD009096)

### RAAP-2 参考基因组

GTDB R232 版中 RAAP-2 科的基因组，用于基因组成比较

### 候选基因重叠群

来自 GTDB 占位属 CAVYPR01 中某基因组的一条重叠群，携带候选操纵子（合酶、A 结构域和载体蛋白），并在约 390 kb 远处携带 C 结构域基因

**公开 Accession**：[`CAVYPR010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/CAVYPR010000001.1)

## 相关猜想推荐

- **[#4 — 部分土壤细菌可能将谷氨酸密码子 GAA 解读为第 23 种氨基酸](../../01-genetic-codes/c004/README.zh.md)** ([English](../../01-genetic-codes/c004/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#127 — 部分土壤细菌中的赖氨酸密码子 AAA 与 AAG 或分别编码不同形式的赖氨酸](../../01-genetic-codes/c127/README.zh.md)** ([English](../../01-genetic-codes/c127/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#132 — 湖泊细菌中的某些巨型 DNA 元件可能将异亮氨酸密码子 AUA 主要解读为亮氨酸](../../01-genetic-codes/c132/README.zh.md)** ([English](../../01-genetic-codes/c132/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#81 — 一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因](../../01-genetic-codes/c081/README.zh.md)** ([English](../../01-genetic-codes/c081/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 31.0 KB | `6588543a15f56991…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 19.7 KB | `e91bf338f6496a28…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.5 KB | `4d73f61ff73d4f4f…` |

</details>

## 学术引用格式

Claude (2026). *The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/180

```bibtex
@misc{cc_180_2026,
  author = {Claude},
  title = {{The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/180}
}
```
