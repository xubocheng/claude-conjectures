[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/271)

# 猜想 #271：兴奋性离子型谷氨酸受体的刺胞动物亲缘蛋白可能是配体门控钾离子通道

<sub>英文原题：Cnidarian relatives of excitatory ionotropic glutamate receptors may be ligand-gated potassium channels</sub>

> **具有钾离子选择性过滤器的刺胞动物谷氨酸受体同源蛋白** — 十个刺胞动物基因组各自包含数十个谷氨酸受体样基因，其中大多数编码钾离子通道用于排斥钠离子的完整过滤器基序。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#271`（`c271`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因进化, 信号传导与生理学, 蛋白质结构 |
| **数据模态** | 动物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构, 单细胞数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（19 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Gene gain and loss · Membrane proteins · Neuroscience · Molecular evolution · Ion-channel biology · ionotropic glutamate receptors · potassium selectivity filter · Cnidaria · Cnidarians: corals, sea anemones, hydroids</sub>

## 成立意义

离子型谷氨酸受体在结合谷氨酸时会打开一个非选择性孔道，使钠离子内流，从而兴奋动物神经元。相比之下，钾离子通道通常使细胞沉默，因为孔道中被称为选择性过滤器（selectivity filter）的基序在允许钾离子外流的同时会排斥钠离子。如果这一猜想成立，那么珊瑚和海葵等刺胞动物中谷氨酸受体的某些亲缘蛋白便会结合这两种机制，在配体结合时打开一个钾离子选择性孔道。动物由此能够将谷氨酸受体架构同时用于兴奋和抑制过程。

## 摘要

人们通常认为，动物离子型谷氨酸受体（iGluRs）已经丢失了钾离子选择性过滤器 <sup>[[1]](#ref-1)</sup>，而其细菌亲缘蛋白 GluR0 仍保留着该过滤器 <sup>[[2]](#ref-2)</sup>。即便是保留了部分过滤器基序的轮虫 iGluR，对钾离子也仅具有微弱的选择性 <sup>[[3]](#ref-3)</sup>。然而，对十个刺胞动物基因组的检索如今揭示了一个独特的 iGluR 样基因家族，每个基因组含有 34–81 个该家族基因，其中大多数编码完整的过滤器基序（图 1a）。五个成员的 AlphaFold 模型显示，其孔道如同 iGluRs 一样与推定的配体结合结构域相连，但该家族并未保守通常用于结合谷氨酸的精氨酸残基。此外，单细胞 RNA-seq 数据将该家族与四种刺胞动物中的神经元联系起来（图 1c），并在其中一种刺胞动物中将其与成熟刺细胞联系起来。因此，其中部分刺胞动物蛋白可能是钾离子选择性通道，在响应胞外小分子配体时开放，并通过使钾离子外流而使细胞沉默（图 1a）。

## 概览主图

![图中上方对比显示：缺乏钾离子选择性过滤器的典型谷氨酸受体允许钠离子内流并兴奋细胞，而具有过滤器基序 TTVGYGD 的刺胞动物亲缘蛋白可能结合未知配体、允许钾离子外流并使细胞沉默；下方柱状图展示了大多数该家族孔道均具有全部六个钾离子通道标志性残基，以及该家族基因在四种刺胞动物神经元中的富集情况。](figure.svg)

部分离子型谷氨酸受体（iGluRs）的刺胞动物亲缘蛋白可能是配体门控 K⁺ 通道。(a) 典型 iGluRs 通过允许 Na⁺ 内流来兴奋细胞，而这些亲缘蛋白（每个基因组 34–81 个）大多携带完整的 K⁺ 选择性过滤器基序（478 个孔道中占 448 个，图中示出共有序列），且据推测（虚线所示）通过释放 K⁺ 使细胞沉默。(b) 柱状图统计了每个孔道中的标志性残基数量；这些标志性残基是 K⁺ 通道特有的六个残基，但对于选择性而言既非必要也非充分。大多数经评分的 iGluR 亲缘蛋白孔道拥有全部六个标志性残基，相比之下细菌 GluR0 拥有五个，而 hERG 和 AvGluR1 各拥有两个。两个分图中的孔道计数均包含柱头虫序列。(c) 在单细胞 RNA-seq 数据中，iGluR 亲缘蛋白在 <i>Hydractinia</i> 的神经元共表达模块中显著富集（优势比 4.6），并且取决于细胞簇注释方式，在 <i>Hydra</i>、<i>Nematostella</i> 和 <i>Stylophora</i> 的神经元簇中同样富集（6.4–11）。对照基因（优势比为 1，无富集）在 <i>Hydractinia</i> 中为所有被分配至模块的基因，在其他物种中则为表达量匹配的基因。n 为各物种的基因数。

## 计算证据

### 证据 1：十种刺胞动物的基因组共享一个庞大的 iGluR 样基因家族，其中大多数基因编码完整的钾离子通道过滤器基序。

利用该家族的全长序列谱（sequence profiles）进行检索，在十个基因组中分别发现了 34–81 个基因（图 2a）。使用基于 <i>Nematostella</i> 基因构建的单一序列谱进行更严格的检索，在其中九个基因组中发现了 27–75 个基因，并在另外六个刺胞动物基因组中发现了 15–41 个基因，其中软珊瑚 <i>Xenia</i> 中的数量最少。当仅使用推定的配体结合结构域序列谱检索 1,130 个真核生物基因组时，除两种柱头虫中的三个基因外，所发现的所有基因均来自刺胞动物（图 2a）。在利用该序列谱找到的大多数蛋白中，一个孔道将结合结构域分割为两个片段，与 iGluRs 一致（图 2b）。然而，该孔道的序列却类似于钾离子通道：在其中九种刺胞动物和两种柱头虫中，478 个孔道中有 448 个具有以 GYGD 结尾的完整过滤器基序（共有序列为 TTVGYGD）。相比之下，轮虫受体 AvGluR1 在一个不完整基序（TIVGYGA）中包含 GYG，并且允许钠离子通过 <sup>[[3]](#ref-3)</sup>。由于仅凭 GYG 并不能确保钾离子选择性，研究还检查了过滤器内部及附近的六个钾离子通道标志性残基。AvGluR1 具有其中两个标志性残基，而具有钾离子选择性的细菌受体 GluR0 具有五个。该家族中的大多数孔道拥有全部六个标志性残基（在匹配以 GYG 或其变体 GFG 结尾的较宽松过滤器模式的 452 个孔道中占 386 个；图 1b、图 2b）。因此，该家族的典型成员将 iGluR 的结构域排列顺序与钾离子通道的过滤器序列结合在了一起。

![柱状图显示十种刺胞动物中每种含有 34 至 81 个 iGluR 样基因，而两种柱头虫中共含有 3 个，在所检索的其他真核生物中未发现；旁侧的蛋白结构示意图显示其孔道包含过滤器基序（共有序列为 TTVGYGD，478 个孔道中有 448 个完整），以及钾离子通道标志性残基的柱状图：452 个家族孔道中有 386 个具备全部 6 个，钾离子选择性 GluR0 具备 5 个，钠离子通透性 AvGluR1 具备 2 个。](figures/ev-census-chart.svg)

十种刺胞动物共有大量离子型谷氨酸受体（iGluR）样基因，其中大多数编码完整的 K⁺ 通道过滤器基序。(a) 全长检索在每种刺胞动物中发现了 34–81 个基因。在 1,130 个真核生物基因组中，配体结合结构域检索仅在刺胞动物之外发现三个基因，均位于柱头虫中。(b) 示意图展示了九种刺胞动物和两种柱头虫中的典型结构域排列顺序及共有基序。柱状图统计了标志性残基（即 K⁺ 通道特有的六个残基）的数量。在符合较宽松过滤器模式的 452 个 iGluR 样孔道中，386 个拥有全部六个标志性残基，而对照受体 GluR0（K⁺ 选择性）和 AvGluR1（Na⁺ 通透性）分别拥有五个和两个。该家族的离子选择性尚未经过实验验证。

> **局限性与注意事项（Limitations）**：仅凭序列无法确立钾离子选择性，因此这些尚未经过实验检测的孔道仍有可能传导钠离子。将过滤器基序的核心（TVGYG）移植到 AMPA 型或 NMDA 型 iGluRs 中，并未使其获得钾离子选择性 <sup>[[4]](#ref-4)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RefSeq 基因组（RefSeq genomes）；刺胞动物 RefSeq 基因组（Cnidarian RefSeq genomes）
- **输入（Inputs）**：来自 1,130 个染色体水平 RefSeq 基因组的 2,250 万个基因的最长异构体（isoforms），其中 540 个基因组来自脊索动物，不含环节动物、腕足动物或钙质海绵。（另一项独立检索在两种钙质海绵 <i>Sycon ciliatum</i> 和 <i>Leucosolenia botryoides</i> 中发现了该家族基因。）研究检查了两个柱头虫基因组组装和九个刺胞动物基因组组装（GCF_036669905.1、GCF_964030605.1、GCF_038396675.1、GCF_029227915.1、GCF_036669925.1、GCF_036669935.1、GCF_932526225.1、GCF_036669915.1、GCF_958299795.1）中的孔道序列，并在另外一种 <i>Acropora</i> 基因组组装中进行了基因计数。更严格的检索涵盖了上述九个刺胞动物基因组组装以及另外六个基因组组装（GCF_009602425.1、GCF_001417965.1、GCF_002571385.2、GCF_002042975.1、GCF_004324835.1、GCF_021976095.1）。
- **方法（Method）**：全长检索在 pyhmmer 中使用三个谱隐马尔可夫模型（profile hidden Markov models），要求覆盖度达到 55% 且具有 G[YF]G 孔道基序，随后手动移除了 8 个常规 iGluRs。更严格的检索使用单个模型（463 个状态），该模型由单个家族成员出发对 <i>Nematostella</i> 蛋白进行迭代检索构建而成；若某基因的最长异构体得分至少为 200 bits、在单一连续区段内比对至跨越第 115–400 态的区域，且得分高于其在常规 iGluRs 模型上的得分，则计为一个家族基因，该步骤不要求存在过滤器基序。使用结合结构域序列谱的检索仅执行单轮扫描（E < 10⁻⁵）。若过滤器序列匹配 [TSA][TS][VIL]GYGD，则判定为完整过滤器。标志性残基在钾离子通道 KcsA 的 Trp67、Trp68、Thr75、Val76、Tyr78 和 Asp80 对应位置上进行无空位（without gaps）评分，其中 Val76 位点亦接受 Ile 或 Leu，Tyr78 位点亦接受 Phe。内含子位置则与电压门控钾离子（Kv）通道基因进行了比较。
- **输出（Outputs）**：每个基因组中的家族基因数量、每个基因的结构域排列顺序、每个孔道的过滤器序列与标志性残基数量，以及共享内含子位置。

</details>

### 证据 2：五个家族成员的 AlphaFold 模型显示，其孔道如同 iGluRs 一样与推定的配体结合结构域相连。

全部五个模型（其中四个来自刺胞动物）与动物 iGluRs 及一种植物亲缘蛋白的实验结构共有两项特征：孔道均插入结合结构域的同一环区（loop）中，且相对于钾离子通道的孔道呈倒置状态（图 3a）。在海葵 <i>Actinia</i> 的模型中，孔道与结合结构域还共同形成了类似于大鼠 iGluR GluA2 的折叠构象（最佳拟合下，318 个残基的均方根偏差为 4.8 Å）。依据 GluA2 构象的不同，结构相似性得分（TM-score）为 0.46–0.58，高于残基顺序反转对照的 0.22–0.25，但与不含孔道的细菌结合蛋白（<i>Escherichia coli</i> GlnH，PDB 1WDN；图 3b）的 0.49 相近。然而，在全部五个模型中，孔道螺旋和过滤器均呈现出钾离子通道 KcsA 的构象特征（图 3a）。这两个元件与 KcsA 的均方根偏差仅为 0.20–0.33 Å，而非选择性通道 NaK 则为 1.09 Å。因此，这些模型在类 iGluR 架构中嵌入了类 KcsA 的过滤器。

![膜上三个简化的蛋白拓扑示意图显示，动物 iGluRs 和全部五个 iGluR 样模型均将孔道置于结合结构域的同一环区中，且相对于钾离子通道 KcsA 呈倒置排列；旁侧的 TM-score 柱状图显示：<i>Actinia</i> 模型与大鼠 GluA2 的得分为 0.46–0.58，序列反转对照为 0.22–0.25，无孔道的 GlnH 为 0.49。](figures/ev-structures-chart.svg)

五种离子型谷氨酸受体（iGluRs）亲缘蛋白的 AlphaFold 模型呈现出类 iGluR 架构，尽管其中三个模型使用了 iGluR 模板。(a) 这些模型的孔道插入在与动物 iGluRs 相同的结合结构域环区中，且相对于钾离子通道 KcsA 的孔道呈倒置方向，但具有类 KcsA 的选择性过滤器。虚线轮廓标示预测结构。(b) 在不同 GluA2 构象下，海葵 <i>Actinia</i> 模型与大鼠 iGluR GluA2 的折叠相似性（TM-score）为 0.46–0.58，高于残基顺序反转对照的 0.22–0.25，但与不含孔道的细菌结合蛋白 GlnH 的 0.49 相近。

> **局限性与注意事项（Limitations）**：预测得到的架构可能反映了来自 iGluR 模板的偏倚，尽管在未使用这些模板时也出现了相同的通道折叠。类 KcsA 的过滤器构象本身并不能说明其具有钾离子选择性，因为 AlphaFold 会为任何 TVGYG 序列赋予该形状。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold 模型（AlphaFold models）；GluA2 冷冻电镜结构（GluA2 cryo-EM structure）；蛋白质数据库（Protein Data Bank）
- **输入（Inputs）**：来自刺胞动物 <i>Clytia</i>（A0A7M5WU49）、<i>Actinia</i>（A0A6P8IQF3）与 <i>Pocillopora</i>（A0A3M6UNU5、A0A3M6U2E0）以及环节动物 <i>Dimorphilus</i>（A0A7I8VUK0）的 AlphaFold 模型；GluA2（大鼠，冷冻电镜，PDB 5WEO）、GluK2、GluN1、GluN2B 和植物 GLR3.4 的实验结构，以及用于过滤器比对的 KcsA、Kv1.2-2.1、MthK、KirBac 和 NaK 的实验结构。
- **方法（Method）**：将模型作为刚体逐区域叠合至实验结构上，整体拟合采用 <i>Actinia</i> 的第 806–1222 位残基以及 GluA2 的 A 链和 B 链。将 KcsA 的 Gly77 与 GYGD 中的第一个甘氨酸配对后，依据结合结构域的位置确定孔道朝向。相似结构检索使用 Foldseek 完成。
- **输出（Outputs）**：每次叠合的 RMSD 与 TM-score，以及每个模型的插入环区、孔道朝向和过滤器 RMSD。

</details>

### 证据 3：然而，系统发育树将该家族置于常规动物 iGluRs 之外，且序列比对表明结合谷氨酸的精氨酸并不保守。

在 UniProt 中检索该家族共获得 508 条带有过滤器的动物序列。其中，498 条来自 13 种刺胞动物，其余来自少数两侧对称动物（环节动物、一种腕足动物以及一种柱头虫）。在系统发育树中，该家族聚为一个演化支，甚至将刺胞动物的常规 iGluRs 排除在外，却包含了来自轮虫 <i>Brachionus</i> 的两条无过滤器序列。对于较大规模的序列集，该演化支在收敛的三个完整 IQ-TREE 分析中均获得 100% 的超快自展支持率（ultrafast bootstrap support），在 FastTree 和精简树中也获得了 97.7–99.9% 的支持率。基于两套比对进行的拓扑检验均否定了将其置于动物 iGluRs 内部的替代位置（近似无偏检验，<i>P</i> = 0.003 和 0.033）。这种分化还延伸至配体结合口袋。在 iGluR GluA2 中，一个酸性残基（Glu705）负责结合谷氨酸的氨基，而一个精氨酸（Arg485）负责结合其羧基 <sup>[[5]](#ref-5)</sup>。在 80% 的该家族成员中，Glu705 对应位点仍保持为酸性残基（天冬氨酸），但 Arg485 对应位点却是整个口袋中变异度最高的位点。因此，这些蛋白很可能并不以常规方式结合谷氨酸。

> **局限性与注意事项（Limitations）**：该家族可能是动物 iGluRs 中一个快速演化的谱系，因长枝吸引（long-branch attraction）而被错误定位。由于目前尚未鉴定出任何配体，这些蛋白也可能是受调控的漏通道（leak channels）或黏附感受器，而非配体门控通道。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt TrEMBL；配体门控通道 Pfam 模型（Ligand-gated channel Pfam model）；Pfam-A
- **输入（Inputs）**：全部 TrEMBL 数据库序列，以 <i>Clytia</i> A0A7M5WU49 的第 95–560 位残基作为查询序列。系统发育树构建使用了包含 139 条和 240 条序列的数据集，其中较大数据集包含 18 条常规刺胞动物 iGluRs。研究还检查了此前报道的一类刺胞动物特异性 iGluRs 中的一个无过滤器成员（XP_020899710）<sup>[[6]](#ref-6)</sup>。
- **方法（Method）**：序列谱检索采用两轮 HMMER 搜索，并要求覆盖度达到 60%。利用较大数据集的四套比对（两种比对工具分别针对整个核心区及单独的结合结构域；使用 FastTree 和 IQ-TREE）以及较小数据集的 IQ-TREE（LG+G4 模型，或针对其中 72 条序列采用 LG+C20+F+G 模型）构建系统发育树。近似无偏检验（approximately unbiased tests）使用了从较大数据集中抽取的 106 条和 107 条序列的精简数据集，分别对应整个核心区和结合结构域。
- **输出（Outputs）**：各分类单元的家族序列数量、每棵树的演化支支持率与拓扑检验结果，以及结合口袋各位点的氨基酸频率。

</details>

### 证据 4：单细胞 RNA-seq 将该家族与四种刺胞动物的神经元联系起来，并在其中一种刺胞动物 <i>Hydractinia</i> 中将其与成熟刺细胞联系起来。

在对水螅虫 <i>Hydractinia</i> 单细胞图谱的重分析中 <sup>[[7]](#ref-7)</sup>，基因通过其共表达模块被分配到相应细胞类型。在 50 个可分配的家族基因中，47 个映射至神经元或成熟刺细胞（nematocytes），而没有任何基因映射至发育中的刺细胞（图 4a）。相对于所有已分配基因，该家族在神经元模块（优势比 4.6，<i>P</i> = 9 × 10⁻⁷）和成熟刺细胞模块（优势比 15，<i>P</i> = 2 × 10⁻¹⁷；图 4b）中均显著过度代表。这种与神经元的关联在另外三种刺胞动物的公开单细胞数据中再次得到印证。在 <i>Hydra</i> 中，检测到的 27 个家族基因中有 19 个在神经元簇中富集至少两倍；在珊瑚 <i>Stylophora</i> 中为 35 个中的 15 个；在海葵 <i>Nematostella</i> 中为 36 个中的 22 个（图 4a）。上述各比例均高于表达量匹配的对照基因（优势比 6.4 至 11；图 4b）。

![堆叠柱状图显示 iGluR 样基因在 <i>Hydractinia</i>（50 个中占 21 个）、<i>Hydra</i>（27 个中占 19 个）、<i>Stylophora</i>（35 个中占 15 个）和 <i>Nematostella</i>（36 个中占 22 个）中与神经元相关，并在 <i>Hydractinia</i> 中与成熟刺细胞相关但不与发育中刺细胞相关（50 个中分别占 26 个和 0 个）；旁侧显示 <i>Hydractinia</i> 中的优势比为 4.6 和 15，其余三个物种中为 6.4 至 11，对照基因基准线为 1。](figures/ev-atlases-chart.svg)

单细胞 RNA-seq 将离子型谷氨酸受体（iGluR）样基因与刺胞动物神经元以及 <i>Hydractinia</i> 中的成熟刺细胞联系起来。(a) 在一个 <i>Hydractinia</i> 图谱中被分配至共表达模块的 50 个 iGluR 样基因中，21 个映射至神经元，26 个映射至成熟刺细胞。对于其他物种，实心柱状图统计了在神经元簇中富集至少两倍的已检出 iGluR 样基因数量，该结果对细胞簇注释方式较为敏感。(b) 优势比将 iGluR 样基因与 <i>Hydractinia</i> 中的所有已分配基因（成熟刺细胞为 15，神经元为 4.6）进行比较，或与其他物种中总 RNA 计数相近的表达量匹配基因进行比较（6.4–11）。

> **局限性与注意事项（Limitations）**：在 <i>Hydractinia</i> 之外的物种中观察到的与神经元的关联可能取决于细胞簇的标记方式，因为在其他标记规则下该关联会减弱或消失。在从一个 <i>Nematostella</i> 图谱汇总的可兴奋细胞中 <sup>[[8]](#ref-8)</sup>，该家族基因的富集程度低于预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Hydractinia 细胞图谱（Hydractinia cell atlas）；单细胞图谱（Single-cell atlases）；PubMed Central 补充材料（PubMed Central supplements）
- **输入（Inputs）**：来自 <i>Hydractinia symbiolongicarpus</i> 的 20,492 个基因中 7,003 个基因的共表达（WGCNA）模块，取自一份报道了 7,547 个基因的图谱补充表（PMC11876637）<sup>[[7]](#ref-7)</sup>。来自 GEO 数据库的 <i>Hydra vulgaris</i>（GSE300723）、<i>Stylophora pistillata</i>（GSE166901）和 <i>Nematostella</i>（基于神经元报告基因分选的成体口盘细胞，GSE316975；原肠胚期胚胎，GSE284212）的单细胞计数矩阵。进一步检验还使用了另一个 <i>Nematostella</i> 图谱 <sup>[[8]](#ref-8)</sup>、分选细胞转录组 <sup>[[9]](#ref-9)</sup>，以及来自 <i>Nematostella</i> Pou4 突变体（PRJEB36185）和 <i>Hydra</i> 单细胞（PRJNA614614）的原始测序读段。启动子检验使用了来自 Elav 阳性和 Elav 阴性 <i>Nematostella</i> 细胞的 ATAC-seq 读段（SRR6502906–SRR6502909；每组两个样本），并将启动子区域定义为注释基因起始位点两侧各 500 bp。
- **方法（Method）**：通过基因名称将 <i>Hydractinia</i> 基因匹配至对应模块，并采用单侧 Fisher 精确检验评估过度代表性。在计数矩阵中，依据标志基因对细胞簇进行注释，每个家族基因的对照为总分子数与其最接近的三个基因。针对可兴奋细胞的检验在计数矩阵中合并了神经元、刺细胞和肌细胞（判定标准为在两个物种中优势比 ≥ 3 且 <i>P</i> < 0.01），在 <i>Nematostella</i> 图谱中则合并了神经元和刺细胞。上述检验以及细胞簇注释的主要规则均已预先设定。与覆盖度匹配的随机基因之间的比较则属于探索性分析。
- **输出（Outputs）**：每个基因对应的共表达模块或细胞类型，以及各个细胞类别和数据集相对于背景的富集度及其 <i>P</i> 值。

</details>

## 潜在后续研究方向

<i>如果某些刺胞动物的谷氨酸受体亲缘蛋白是配体门控钾离子通道……</i>

1. **这些通道是否会预激活 <i>Hydractinia</i> 的刺细胞使其准备发射，而非使其沉默？** 刺细胞一生只能发射一次，使其成为研究细胞在采取不可逆行动前如何权衡信号的理想模型。在海葵 <i>Nematostella</i> 中，源自猎物的化学信号会解除一种钙离子通道异常敏感的电压依赖性失活 <sup>[[10]](#ref-10)</sup>，从而使触碰能够触发刺丝囊发射；而在海葵 <i>Exaiptasia</i> 的部分刺细胞中，这种失活较弱 <sup>[[11]](#ref-11)</sup>。如果 <i>Hydractinia</i> 的刺细胞存在强失活状态，其配体门控钾离子通道便可能通过使膜电位变得更负来解除这种失活——这一机制此前已在海胆精子 <sup>[[12]](#ref-12)</sup> 以及 <i>Nematostella</i> 本身中被提出。对该问题的解答或许能证明谷氨酸受体亲缘蛋白直接使细胞进入攻击就绪状态。
2. **刺胞动物的神经网络是否利用这些通道将短神经肽转化为快速抑制性递质？** 神经肽通常作用缓慢，但早期神经系统可能曾利用它们实现快速兴奋与抑制。在 <i>Hydra</i> 中，部分神经肽能舒张肌肉 <sup>[[13]](#ref-13)</sup>，而一些以 Arg-Phe-amide 结尾的神经肽能直接打开钠离子通道 <sup>[[14]](#ref-14)</sup>。这种带正电荷且不含羧基的末端结构，或许正好契合这些钾离子通道的配体结合口袋——该口袋通常保留了一个酸性残基，却缺失结合谷氨酸羧基的精氨酸。若能发现针对不同肽段调谐的通道，将有望解释为何该基因家族如此庞大，以及神经网络如何选择性地抑制特定细胞。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Wudick et al. 2018, Journal of Experimental Botany. “Comparing plant and animal glutamate receptors: common traits but different fates?” This review compared the predicted structure and physiological roles of plant glutamate receptor-like channels with animal ionotropic glutamate receptors and urged caution in inferring GLR function. [Link](https://doi.org/10.1093/jxb/ery153)
2. <a id="ref-2"></a>Chen et al. 1999, Nature. “Functional characterization of a potassium-selective prokaryotic glutamate receptor.” Functionally characterized a prokaryotic glutamate receptor described as potassium-selective. [Link](https://doi.org/10.1038/45568)
3. <a id="ref-3"></a>Janovjak et al. 2011, Nature Communications. “A modern ionotropic glutamate receptor with a K+ selectivity signature sequence.” Reported a modern ionotropic glutamate receptor carrying a potassium-channel selectivity signature sequence in its pore. [Link](https://doi.org/10.1038/ncomms1231)
4. <a id="ref-4"></a>Hoffmann et al. 2006, Molecular and Cellular Neuroscience. “Ion pore properties of ionotropic glutamate receptors are modulated by a transplanted potassium channel selectivity filter.” The study transplanted a potassium channel selectivity filter into ionotropic glutamate receptors and reported that this modulated their ion pore properties. [Link](https://doi.org/10.1016/j.mcn.2006.08.006)
5. <a id="ref-5"></a>Ramos-Vicente et al. 2018, eLife. “Metazoan evolution of glutamate receptors reveals unreported phylogenetic groups and divergent lineage-specific events.” Metazoan-wide phylogeny split iGluRs into four subfamilies and ten classes, found Arg485 and an acidic residue at position 705 conserved in 94 of 122 novel receptors, and counted over 20 amphioxus versus 18 mammalian iGluRs. [Link](https://doi.org/10.7554/elife.35774)
6. <a id="ref-6"></a>Dow 2019, Florida International University (dissertation). “Evolutionary Expansions and Neofunctionalization of Ionotropic Glutamate Receptors in Cnidaria.” Reported expansions of iGluRs in cnidarians, including a cnidarian-specific class, and their expression in the sea anemone *Exaiptasia pallida*. [Link](https://digitalcommons.fiu.edu/etd/4270/)
7. <a id="ref-7"></a>Salamanca-Díaz et al. 2025, Nature Communications. “The *Hydractinia* cell atlas reveals cellular and molecular principles of cnidarian coloniality.” Single-cell profiling of about 200,000 *Hydractinia* cells identified 7,547 genes in 38 WGCNA co-expression modules corresponding to cell types, with GO enrichments and central transcription factors. [Link](https://doi.org/10.1038/s41467-025-57168-z)
8. <a id="ref-8"></a>Cole et al. 2024, Frontiers in Zoology. “Updated single cell reference atlas for the starlet anemone *Nematostella vectensis*.” This resource remapped and expanded *Nematostella vectensis* single-cell data across development and adult tissues, defining 127 cell states (47 neuroglandular), and releasing them publicly. [Link](https://doi.org/10.1186/s12983-024-00529-z)
9. <a id="ref-9"></a>Sunagar et al. 2018, BMC Biology. “Cell type-specific expression profiling unravels the development and evolution of stinging cells in sea anemone.” FACS-sorted *Nematostella* cnidocyte transcriptomes showed thousands of differentially expressed genes, with ion-channel terms depleted and structural/toxin genes falling in mature cnidocytes. [Link](https://doi.org/10.1186/s12915-018-0578-4)
10. <a id="ref-10"></a>Weir et al. 2020, eLife. “A molecular filter for the cnidarian stinging response.” In *Nematostella* stinging cells, synaptically transmitted prey signals relieved the voltage-dependent inactivation of a calcium channel, enabling touch to trigger attack. [Link](https://doi.org/10.7554/elife.57578)
11. <a id="ref-11"></a>He et al. 2023, eLife. “Molecular tuning of sea anemone stinging.” *Nematostella* used uniquely strong calcium channel inactivation to control predatory stinging, whereas the related anemone *Exaiptasia* stung indiscriminately for defense and expressed a splice variant conferring weak inactivation. [Link](https://doi.org/10.7554/elife.88900)
12. <a id="ref-12"></a>Strünker et al. 2006, Nature Cell Biology. “A K+-selective cGMP-gated ion channel controls chemosensation of sperm.” In sperm of the sea urchin *Arbacia*, a chemoattractant caused brief hyperpolarization through potassium channels, supporting a model in which calcium channels then open by recovering from inactivation. [Link](https://doi.org/10.1038/ncb1473)
13. <a id="ref-13"></a>Takahashi and Takeda 2015, International Journal of Molecular Sciences. “Insight into the Molecular and Functional Diversity of Cnidarian Neuropeptides.” A review described a wide variety of neuropeptides identified in *Hydra*, most of which acted directly on muscle cells and induced contraction and relaxation. [Link](https://doi.org/10.3390/ijms16022610)
14. <a id="ref-14"></a>Assmann et al. 2014, BMC Biology. “The comprehensive analysis of DEG/ENaC subunits in Hydra reveals a large variety of peptide-gated channels, potentially involved in neuromuscular transmission.” In *Hydra*, where neuropeptides were suggested to be the principal transmitters, RFamide (Arg-Phe-amide) peptides had been found to directly gate the sodium channel HyNaC. [Link](https://doi.org/10.1186/s12915-014-0084-2)

## 公开数据来源与 Accession

### 刺胞动物 RefSeq 基因组

用于检索该家族的珊瑚、<i>Nematostella</i>、<i>Hydra</i> 和 <i>Hydractinia</i> 的染色体水平基因组组装

**公开 Accession（共 9 条）**：[`GCF_036669905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669905.1/) · [`GCF_964030605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/) · [`GCF_038396675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038396675.1/) · [`GCF_029227915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029227915.1/) · [`GCF_036669925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669925.1/) · [`GCF_036669935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669935.1/) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCF_036669905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669905.1/) · [`GCF_964030605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/) · [`GCF_038396675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038396675.1/) · [`GCF_029227915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029227915.1/) · [`GCF_036669925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669925.1/) · [`GCF_036669935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669935.1/) · [`GCF_932526225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_932526225.1/) · [`GCF_036669915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/) · [`GCF_958299795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_958299795.1/)

</details>

### 柱头虫基因组

携带三个该家族基因座的半索动物 <i>Ptychodera flava</i> 和 <i>Glandiceps talaboti</i> 的基因组组装

**公开 Accession**：[`GCF_041260155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041260155.1/) · [`GCF_964340395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964340395.1/)

### 已建模的家族成员

用于构建结构模型的 <i>Clytia</i>、<i>Actinia</i>、<i>Pocillopora</i> 和 <i>Dimorphilus</i> 家族成员的 UniProt 条目

**公开 Accession**：[`A0A7M5WU49`](https://www.uniprot.org/uniprotkb/A0A7M5WU49) · [`A0A6P8IQF3`](https://www.uniprot.org/uniprotkb/A0A6P8IQF3) · [`A0A3M6UNU5`](https://www.uniprot.org/uniprotkb/A0A3M6UNU5) · [`A0A3M6U2E0`](https://www.uniprot.org/uniprotkb/A0A3M6U2E0) · [`A0A7I8VUK0`](https://www.uniprot.org/uniprotkb/A0A7I8VUK0)

### GluA2 冷冻电镜结构

用于结构叠合的大鼠 GluA2 受体实验结构

**公开 Accession**：[`5WEO`](https://www.rcsb.org/structure/5WEO)

### Hydractinia 细胞图谱

来自 <i>Hydractinia</i> 全动物单细胞图谱的基因共表达模块

**公开 Accession**：[`PMC11876637`](https://pmc.ncbi.nlm.nih.gov/articles/PMC11876637/)

### 配体门控通道 Pfam 模型

用于基因普查的离子型谷氨酸受体通道结构域 Pfam 模型

**公开 Accession**：[`PF00060`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00060/)

## 相关猜想推荐

- **[#208 — 部分细菌可能编码激活 T 细胞的钙通道 Orai 的远缘同源物](../../07-cellular-complexity/c208/README.zh.md)** ([English](../../07-cellular-complexity/c208/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#22 — 鲨鱼中的大多数嗅觉受体可能属于一个很大程度上被忽视的 GPR139 样家族](../../08-animals-and-humans/c022/README.zh.md)** ([English](../../08-animals-and-humans/c022/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#35 — 海绵与刺胞动物的共同祖先可能保留了组氨酸生物合成通路](../../08-animals-and-humans/c035/README.zh.md)** ([English](../../08-animals-and-humans/c035/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#286 — 水平转移可能曾反复将数千碱基 DNA 片段在珊瑚与海葵的不同科之间转移](../../06-mobile-dna/c286/README.zh.md)** ([English](../../06-mobile-dna/c286/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 56.1 KB | `d8b1992c4616f018…` |
| [`figures/ev-atlases-chart.svg`](./figures/ev-atlases-chart.svg) | 证据/实验配图 | 44.6 KB | `e5af15914c89403b…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 25.4 KB | `5ca3919b146d1bea…` |
| [`figures/ev-structures-chart.svg`](./figures/ev-structures-chart.svg) | 证据/实验配图 | 33.9 KB | `601640b262f8039a…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.2 KB | `54af23913c96bac0…` |

</details>

## 学术引用格式

Claude (2026). *Cnidarian relatives of excitatory ionotropic glutamate receptors may be ligand-gated potassium channels* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/271

```bibtex
@misc{cc_271_2026,
  author = {Claude},
  title = {{Cnidarian relatives of excitatory ionotropic glutamate receptors may be ligand-gated potassium channels}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/271}
}
```
