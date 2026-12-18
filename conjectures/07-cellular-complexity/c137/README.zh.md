[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/137)

# 猜想 #137：部分阿斯加德古菌的重复蛋白可能识别邻近基因编码的短肽

<sub>英文原题：Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes</sub>

> **古菌肽段与重复蛋白基因对** — 在 89 对主要来自同一个属的基因对中，肽段与蛋白的特定位点协同变化，符合结合伴侣的特征。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#137`（`c137`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | DNA/RNA 结合, 信号传导与生理学, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因与 RNA, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 3 个数据来源（0 条 Accession） · 5 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：DNA-binding and RNA-binding proteins · Microproteins · Repeat proteins · Signaling · Eukaryote origins · Evolutionary genomics · Microbiology · Asgard archaea · coevolution · peptide recognition · Family Heimdallarchaeaceae (Asgard archaea), mostly one genus</sub>

## 成立意义

许多生物体利用特异性受体识别短肽。在一些细菌中，短肽与其受体基因相邻编码，该受体是一种由多个相似结构模块构成的重复蛋白。这类配对系统此前在阿斯加德古菌（Asgard archaea）中尚未见报道。如果该猜想成立，阿斯加德古菌门中的海姆达尔古菌科（<i>Heimdallarchaeaceae</i>）将提供首个例证——其重复蛋白能够识别邻近基因编码的短肽。由此，这种肽段识别机制将横跨生命的两大域。研究大量此类天然配对系统，还有望揭示重复蛋白结合肽段的作用规律。

## 摘要

在厚壁菌门（<i>Firmicutes</i>）细菌的 RRNPP 系统中，一个基因编码小分子分泌型前体肽，其相邻基因则编码相应的受体——一种能够结合成熟肽段的重复蛋白 <sup>[[1]](#ref-1)</sup>。目前，主要来自同一个属的 <i>Heimdallarchaeaceae</i> 基因组揭示了排列方式相似的基因单元，每个单元均编码一个重复蛋白和一段预测长度约为 22 个残基的肽段。不同单元间的肽段存在序列变异，而重复蛋白在特定位点上随之协同变化，这符合结合伴侣的预期特征（图 1a）。在 89 个基因单元中，依据主序列演化模型，肽段核心区段的 9 个可变位点中有 8 个与重复蛋白发生协变的程度超出了共同祖先遗传所能解释的范围；相比之下，10 个对照位点（其中大多数为同义位点）中仅有 1 个呈现这一现象（图 1b）。此外，仅凭重复蛋白的序列通常就足以将其自身的配对肽段与相关单元的肽段区分开来（图 1c）。因此，每个重复蛋白均可能识别其邻近基因编码的肽段。

## 概览主图

![图中显示，厚壁菌门相邻基因编码由其受体结合的肽段，存在协变的 Heimdallarchaeaceae 基因对应以虚线勾勒、可能各自结合自身肽段的重复蛋白；柱状图表明肽段核心区位点与蛋白的协变频率高于对照位点，且对一对单元中两个蛋白求和得到的评分通常更倾向于原生配对肽段而非互换肽段。](figure.svg)

阿斯加德古菌门 <i>Heimdallarchaeaceae</i> 科的重复蛋白可能识别邻近基因编码的肽段。（a）主要来自同一个属的肽段与重复蛋白基因对（基因单元）在基因排布上类似于细菌的 RRNPP 肽段–受体系统。三角形和正方形代表不同的序列变异体，虚线轮廓表示推测但尚未经实验测定的结合关系。（b）在 89 个基因单元中，依据主演化模型，肽段核心区段的 9 个可变位点中有 8 个与重复蛋白呈现出超出共同祖先遗传解释范围的协变，而 10 个对照位点（7 个同义位点和核心区之前的 3 个残基位点）中仅有 1 个呈现协变。在第二个演化模型下，全部 9 个核心位点和 4 个对照位点均呈现协变。（c）基于选定蛋白位点构建、并对一对相关单元的两个蛋白分别求和的评分，在主测试的 60 次比较中有 55 次、独立测试的 53 次比较中有 44 次、以及宏基因组数据的 24 次比较中有 23 次更倾向于原生配对肽段而非互换肽段（n 表示基因单元对数）。基于邻近蛋白位点的对照评分在独立测试（四次抽样样本数分别为 57、51、57 和 57）的 222 次比较中有 130 次（59%）倾向于原生配对肽段，在宏基因组数据中则为 24 次中有 21 次。

## 计算证据

### 证据 1：所调研的大多数 <i>Heimdallarchaeaceae</i> 代表性基因组（主要属于同一个属）均含有该重复蛋白基因，且常以多拷贝形式出现在短肽基因旁。

对 31 个代表性 <i>Heimdallarchaeaceae</i> 基因组的检索在其中 25 个基因组中发现了该重复蛋白基因。该基因与相邻的短基因共同组成一个基因单元，后者预计编码长度约为 22 个残基的肽段（范围为 18–25 个残基）。基本基因单元含有一个肽段基因，但在更广泛且包含冗余序列的基因组集合的 421 个基因单元中，有 173 个含有两个或三个肽段基因，这使得许多重复蛋白拥有不止一个候选伴侣。然而，距离最近的肽段表现出更强的协变信号（在 21 个基因单元中，7 个位点有 3 个协变，而第二个肽段为 0 个；在另一项包含 102 个基因单元的统计中，分别为 9 个位点中的 8 个与 4 个）。在基因排布上，基本单元与细菌 RRNPP 系统相似——后者在结合该肽段的胞内重复蛋白基因旁编码一个分泌型肽段 <sup>[[1]](#ref-1)</sup>（图 1a）。

> **局限性与注意事项（Limitations）**：仅凭 DNA 序列无法证明预测的肽段和重复蛋白是否真实表达或协同发挥功能。该科仅有的两个完成图基因组均属于 <i>Heimdallarchaeum</i>，而这两个基因组中均不含该重复蛋白基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Heimdallarchaeaceae</i> 代表性基因组；<i>Heimdallarchaeum</i> 完成图基因组；<i>Heimdallarchaeaceae</i> 基因组草图
- **输入（Inputs）**：该调研使用了 31 个代表性 <i>Heimdallarchaeaceae</i> 基因组、2 个 <i>Heimdallarchaeum</i> 完成图基因组、1 个来自该科较新的基因组草图，以及来自更广泛冗余基因组集合的 421 个基因单元。
- **方法（Method）**：在基因组中检索重复蛋白基因及相邻的短肽基因；随后检查预测肽段是否含有信号序列或输出序列，并检查重复蛋白是否含有输出结构域。
- **输出（Outputs）**：该调研记录了每个代表性基因组是否含有该重复蛋白基因，以及每个基因单元中包含的肽段基因数量。

</details>

### 证据 2：来自 34 个 <i>Heimdallarchaeaceae</i> 基因组的序列显示，重复蛋白在特定位点上与其邻近基因编码的肽段发生协变。

我们对来自 89 个不同基因单元的肽段与重复蛋白序列进行了协变检测，即检验结合伴侣之间预期会出现的协同替换。这些主要来自同一个属的基因单元均由一个重复蛋白基因及其最近的上游肽段基因组成。由于相邻基因会共同复制，仅凭共同祖先遗传它们也会同步变化，因此检测中对该效应进行了校正。在主序列演化模型下，肽段核心区段的 9 个可变位点中仍有 8 个与重复蛋白的特定位点发生协变，而 10 个对照位点中仅有 1 个呈现协变（图 2a）。其中 4 个单元具有远缘的重复蛋白；在另一项统计中剔除这 4 个单元后，仍有 9 个核心位点中的 7 个通过了检测。此外，协变最强的位点在两条链上呈反向顺序排列（图 2b），肽段中较靠前的位点与蛋白中较靠后的位点相关联（Spearman 相关系数为 −0.92，<i>P</i> = 0.003）。这些结果表明这两个基因存在协同演化，且在少数位点上尤为显著，其模式与每个重复蛋白识别自身配对肽段相一致。

![在展示肽段核心区位点变异与重复蛋白位点变异同步变化的比对基因对下方，两组柱状图显示 9 个肽段核心位点中有 8 个发生协变，而 10 个对照位点中仅有 1 个；交叉箭头将肽段较靠前的位点连接至重复蛋白较靠后的位点（Spearman 相关系数 −0.92，p = 0.003）。](figures/ev-covariation-chart.svg)

重复蛋白与其邻近基因编码的肽段发生协变。（a）每个基因单元包含一个重复蛋白基因及最近的上游肽段基因。几何形状示意不同的序列变异体。在主演化模型下，89% 的肽段核心可变位点和 10% 的对照位点（7 个同义位点，核心区之前的 3 个残基位点）与重复蛋白呈现出超出共同祖先遗传解释范围的协变。在第二个演化模型下，这两项比例分别为 100% 和 40%。（b）协变最强的位点沿两条肽链呈反向排列，不过在三项分析中的一项里该排序未达到统计学显著性。箭头仅示意顺序关系而非精确位置。

> **局限性与注意事项（Limitations）**：协变并不能证明肽段是配体，因为结构固定的亚基也会呈现类似的协同演化。在第二个演化模型下，对照位点也出现了协变（10 个中有 4 个，相比之下肽段核心区 9 个位点全部协变）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Heimdallarchaeaceae</i> 基因组；肽段基因序列；重复蛋白基因序列
- **输入（Inputs）**：该检测使用了来自 34 个 <i>Heimdallarchaeaceae</i> 基因组的 89 个不同基因单元，涵盖 9 个可变核心位点和 10 个对照位点。
- **方法（Method）**：在两种序列演化模型下，对核心位点和对照位点分别进行相同的重复蛋白位点协变检测，并校正共同祖先遗传效应。预期的三倍差异已提前设定。置换检验在三个演化支截断值下于相关重复蛋白间随机打乱肽段配对。两条链上位点排列顺序的相关性通过三项独立分析的 Spearman 相关系数进行评估。此外，还将协变位点对与匹配对照位点对的联合变异频率进行比较，并将核心位点与匹配的重复蛋白位点进行比较；后一项比较属于探索性分析，因为其预设规则未通过对照检验并在检查结果后进行了修订。
- **输出（Outputs）**：该检测记录了与每个核心位点或对照位点发生协变的重复蛋白位点，且每项位点顺序分析均给出一个相关系数。

</details>

### 证据 3：重复蛋白序列通常能够将其邻近编码的肽段与相关蛋白的肽段区分开来，并能在第二个属中预测四个肽段残基中的两个。

为检验是否仅凭序列即可将重复蛋白与其配对肽段匹配起来，研究将相关的肽段–蛋白基因单元两两成对进行比较。基于每个蛋白中选定的位点，分别对其邻近基因编码的肽段（原生配对）和另一单元的肽段（互换）进行评分。该评分模型在其他基因单元组上完成训练后，在 60 次比较中有 55 次更倾向于原生配对肽段（图 3a）。在来自宏基因组的额外序列的 24 次比较中，该评分也在 23 次中倾向于原生配对肽段。在另一项独立分析中，该评分的成功率有所下降（53 次比较中成功 44 次），但仍高于基于蛋白邻近位点构建的对照评分（59%；图 3a）。为将检验扩展至跨属水平，研究在一个属中推导出由蛋白序列预测四个肽段残基的规则，并将其应用于第二个属。对于预测效果最佳的那个残基，这些规则在 9 个测试案例中正确预测了 8 个，而直接照搬最近亲缘物种肽段的对应残基仅在 5 个案例中正确（图 3b）。因此，在相关基因单元中，重复蛋白的序列携带了其配对肽段的信息，这进一步支持了两个基因的协同演化。

![在展示重复蛋白分别针对原生配对肽段与互换肽段评分，以及四个肽段残基中预测出两个残基的示意图下方，柱状图显示原生配对肽段在 60 次中有 55 次、24 次中有 23 次（对照为 24 次中有 21 次）以及 53 次中有 44 次（对照在四次抽样共计 222 次中有 130 次）占优；而在第二个属的 9 个案例中，预测规则对最佳预测肽段残基的正确率为 8/9，相比之下最近亲缘法为 5/9。](figures/ev-prediction-chart.svg)

重复蛋白序列携带有关其配对肽段的信息。（a）基于选定蛋白位点计算的评分，在初始 60 次比较中有 55 次、宏基因组 24 次比较中有 23 次、以及独立分析的 53 次比较中有 44 次，相比于相关蛋白的（互换）肽段更倾向于邻近编码的（原生配对）肽段。基于邻近位点的对照评分在宏基因组 24 次比较中有 21 次、以及独立分析四次抽样共计 222 次比较中有 130 次倾向于原生配对肽段。（b）在一个属中推导出的根据蛋白序列预测肽段残基的规则被应用于另一个属。预测效果最佳的残基在 9 个案例中有 8 个预测正确，而直接复制最近亲缘物种肽段残基的正确率为 5/9。这些规则在全部 5 个序列分化较大的案例中均未能命中（未展示）。

> **局限性与注意事项（Limitations）**：成功匹配并不一定反映所评分的蛋白位点直接负责肽段识别，因为其邻近位点同样携带预测信息。此外，用于预测肽段残基的规则在全部 5 个序列高度分化的测试案例中均失效。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Heimdallarchaeaceae</i> 基因组；第二个属的基因组；肽段–重复蛋白配对数据集
- **输入（Inputs）**：该评分在 60 对相关 <i>Heimdallarchaeaceae</i> 基因单元、独立分析中至少 57 对基因单元（其中 53 对无平局），以及来自 49 个额外宏基因组序列组的 24 对基因单元上进行了测试。预测规则的测试案例包括来自第二个属的 9 对基因单元和 5 对序列高度分化的基因单元。
- **方法（Method）**：评分模型在排除待测序列组后进行训练，随后用于比较原生配对肽段与互换肽段。对照评分采用重复蛋白的邻近位点，且各独立分析结果未进行合并。针对四个肽段残基的预测规则在一个属中推导得出，并应用于第二个属和序列高度分化的序列，以最近亲缘物种的肽段（两个残基）或最常见残基作为基线对照。
- **输出（Outputs）**：测试统计了原生配对肽段得分最高的频次，以及预测效果最佳的残基被正确预测的频次。

</details>

### 证据 4：基因邻域分析表明，在第二类远缘重复蛋白基因旁同样编码有短肽。

对相邻肽段基因的检索被进一步拓展至在序列上与发生协变的 <i>Heimdallarchaeaceae</i> 蛋白（主类）关系较远的重复蛋白。在第二类重复蛋白中，所检视的全部 21 个相似蛋白组中均在重复蛋白基因旁发现了一个短肽基因，在另一项独立分析中则为 6 个组中有 5 个（图 4）。相比之下，在 125 个无关基因中仅有 3 个旁侧存在短肽基因（与第二类的统计标准相同，即定义为位于 900 nt 范围内、长度为 12–32 个密码子且以该家族的脯氨酸–芳香族基序结尾的阅读框）。第二类的肽段基因通常与重复蛋白基因呈尾对尾（tail to tail）排列，其预测肽段长度为 18–27 个残基，而主类为 18–25 个残基。因此，这两类基因之间的关联不仅限于主类，还延伸到了一个远缘类别。

![柱状图旁的基因图谱显示，在第二类的 21 个序列组中有 21 个、独立分析的 6 个组中有 5 个存在相邻肽段基因，而 125 个无关基因中仅有 3 个；两基因通常呈尾对尾排列，预测肽段长度为 18–27 个残基（主类为 18–25 个残基）。](figures/ev-outgroups-chart.svg)

短肽基因同样编码于第二类重复蛋白基因旁，该类蛋白与 <i>Heimdallarchaeaceae</i> 主类蛋白在进化上关系较远。基因图谱展示了常见的基因排列方式。右侧柱状图显示，在 900 个核苷酸范围内，第二类的 21 个蛋白组（按 70% 序列一致性聚类）中有 21 个、独立分析的 6 个组中有 5 个存在相邻肽段基因，而作为对照的 125 个无关基因中仅有 3 个。由于该类蛋白几乎总是在每个基因组中仅以单拷贝形式存在，这些组并非相互独立的样本。在另一类远缘重复蛋白中（未展示），相同的基序检索未发现任何相邻的肽段基因。

> **局限性与注意事项（Limitations）**：仅凭基因邻接关系无法证明重复蛋白能够识别这些肽段。第二类蛋白未表现出可检测到的与配对肽段的协变信号，且主类的预测规则对所测试的全部四个肽段残基均无预测信息量。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：远缘重复蛋白序列；无关基因序列；侧翼基因组序列
- **输入（Inputs）**：该检索涵盖了第二类的 21 个序列组、另一远缘类别的 5 个序列组以及 125 个无关基因。序列评分在第二类的 5 个蛋白上进行了测试，这些蛋白与主类蛋白的序列一致性约为 20%。
- **方法（Method）**：重复蛋白按 70% 序列一致性进行聚类。针对第二类蛋白，在其侧翼区域检索短肽基因，并以无关基因作为基线对照。针对另一远缘类别，采用相同的基序规则检索其侧翼区域。随后将主类的预测规则以及与相关基因单元所用类似的序列评分应用于第二类蛋白。
- **输出（Outputs）**：该分析记录了每个蛋白组或无关基因是否拥有相邻肽段基因，以及相关预测在第二类中的表现。

</details>

## 潜在后续研究方向

<i>如果阿斯加德古菌门 Heimdallarchaeaceae 科的重复蛋白能够识别其邻近编码的短肽……</i>

1. **额外的肽段基因是否使重复蛋白能够在不丧失识别能力的前提下切换配对伴侣？** 新的受体–配体对如何演化一直是个谜题，因为单独改变其中任何一方都可能破坏二者的匹配。在芽孢杆菌属（<i>Bacillus</i>）中，类似的 Rap 受体似乎随着其肽段基因的复制与分化而改变识别特异性 <sup>[[2]](#ref-2)</sup>；而在一种噬菌体编码的同类系统中，复制产生的肽段尽管亲和力不同，却能触发相同的应答反应 <sup>[[3]](#ref-3)</sup>。许多 <i>Heimdallarchaeaceae</i> 重复蛋白旁编码有两到三个肽段基因，但主要与距离最近的肽段发生协变，这可能有助于在其余肽段发生分化的同时保留原有的识别功能。追溯历史上的伴侣切换事件或许能够揭示究竟是肽段先发生变化而受体随之适应。
2. **可互换的重复单元是否各自读取肽段的一部分，从而形成一种模块化的识别密码？** 逐段读取肽段将使少数可重复利用的模块能够识别大量不同序列。在 <i>Heimdallarchaeaceae</i> 中，协变最强的位点在肽段与蛋白上往往呈反向顺序排列，仿佛肽段横跨在连续的重复单元之上。真核生物的犰狳重复（armadillo-repeat）蛋白能够结合短肽片段，每个重复单元大约结合两个残基 <sup>[[4]](#ref-4)</sup>；而真菌 <i>Podospora anserina</i> 的部分非己识别基因似乎会发生重复单元的交换 <sup>[[5]](#ref-5)</sup>。若能发现具有相应嵌合肽段的嵌合蛋白，将可证明这类古菌也通过类似的模块交换来构建新的受体。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Bernard et al. 2023, Molecular Biology and Evolution. “Large-Scale Identification of Known and Novel RRNPP Quorum-Sensing Systems by RRNPP_Detector Captures Novel Features of Bacterial, Plasmidic, and Viral Coevolution.” Genome mining of *Firmicutes*, plasmids, and phages found RRNPP systems pairing a small secreted propeptide gene with an adjacent TPR receptor that binds the mature peptide. [Link](https://doi.org/10.1093/molbev/msad062)
2. <a id="ref-2"></a>Even-Tov et al. 2016, PLoS Biology. “Transient Duplication-Dependent Divergence and Horizontal Transfer Underlie the Evolutionary Dynamics of Bacterial Cell–Cell Signaling.” Genome comparisons and experiments in *Bacillus* suggested that intralocus duplication and divergence of the *phr* peptide gene created the promiscuous intermediate needed for Rap–Phr specificity to diverge. [Link](https://doi.org/10.1371/journal.pbio.2000330)
3. <a id="ref-3"></a>Felipe-Ruiz et al. 2024, PLoS Biology. “Extracellular proteolysis of tandemly duplicated pheromone propeptides affords additional complexity to bacterial quorum sensing.” In two Rap systems of *Bacillus subtilis* phages, precursors with duplicated signals yielded multiple peptides that bound their receptors with varying affinities but produced identical responses. [Link](https://doi.org/10.1371/journal.pbio.3002744)
4. <a id="ref-4"></a>Hansen et al. 2016, Journal of the American Chemical Society. “Structure and Energetic Contributions of a Designed Modular Peptide-Binding Protein with Picomolar Affinity.” Natural armadillo-repeat proteins were described as binding one dipeptide per repeat, imperfectly and over short stretches, and an engineered version proved truly modular. [Link](https://doi.org/10.1021/jacs.6b00099)
5. <a id="ref-5"></a>Chevanne et al. 2010, BMC Evolutionary Biology. “WD-repeat instability and diversification of the Podospora anserina hnwd non-self recognition gene family.” In *Podospora anserina*, repeats controlling nonself recognition showed signs of recombination between related genes, and most spontaneous mutants with altered specificity had rearranged repeat arrays. [Link](https://doi.org/10.1186/1471-2148-10-134)

## 公开数据来源与 Accession

### <i>Heimdallarchaeaceae</i> 代表性基因组

31 个 <i>Heimdallarchaeaceae</i> 科的代表性基因组，主要来自同一个属

### <i>Heimdallarchaeum</i> 完成图基因组

该科仅有的两个完成图基因组，均属于 <i>Heimdallarchaeum</i>

### <i>Heimdallarchaeaceae</i> 基因组草图

来自该科另一独立谱系的较新基因组草图，携带有高度分化的肽段–重复蛋白配对

## 相关猜想推荐

- **[#76 — 土壤细菌的某些受体可能通过与之共演化的口袋识别单个肽残基](../../07-cellular-complexity/c076/README.zh.md)** ([English](../../07-cellular-complexity/c076/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#59 — 噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因](../../02-gene-editors/c059/README.zh.md)** ([English](../../02-gene-editors/c059/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#301 — 功能未知的细菌 DUF6261 蛋白可能结合其基因旁的串联 DNA 重复序列](../../02-gene-editors/c301/README.zh.md)** ([English](../../02-gene-editors/c301/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#178 — 数千种细菌与古菌蛋白可能结合自身编码序列内的 DNA 回文结构](../../02-gene-editors/c178/README.zh.md)** ([English](../../02-gene-editors/c178/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 54.0 KB | `3874f58b84261f3f…` |
| [`figures/ev-covariation-chart.svg`](./figures/ev-covariation-chart.svg) | 证据/实验配图 | 30.5 KB | `52338a7be1e1b9db…` |
| [`figures/ev-outgroups-chart.svg`](./figures/ev-outgroups-chart.svg) | 证据/实验配图 | 14.5 KB | `5704c3321af525bd…` |
| [`figures/ev-prediction-chart.svg`](./figures/ev-prediction-chart.svg) | 证据/实验配图 | 18.2 KB | `597cc28d14830e23…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.5 KB | `7bb7eb85bbdef812…` |

</details>

## 学术引用格式

Claude (2026). *Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/137

```bibtex
@misc{cc_137_2026,
  author = {Claude},
  title = {{Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/137}
}
```
