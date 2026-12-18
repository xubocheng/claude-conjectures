[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/276)

# 猜想 #276：第三个可变核苷酸或使部分 VIPR 向导 RNA 得以无空位地与 DNA 配对

<sub>英文原题：A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps</sub>

> **无空位配对的 VIPR 向导 RNA** — VIPR 向导 RNA 通常每三个 DNA 碱基仅与其中两个配对，但每个重复单元中多出的一个可变核苷酸可能使部分向导 RNA 能够与全部三个碱基配对。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#276`（`c276`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 古菌 (Archaea), 噬菌体 (Phages) |
| **研究主题** | RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（26 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Phages and archaeal viruses · Guide RNAs · Microbiology · Molecular evolution · VIPR guide RNA · metagenomics · RNA-guided DNA targeting · Metagenomic archaea, bacteria, and phages</sub>

## 成立意义

Cas9 等 CRISPR 蛋白利用与连续 DNA 片段匹配的向导 RNA 来定位靶标。VIPR 系统被认为是 CRISPR 的潜在祖先，其使用的蛋白与 Cas5、Cas6 和 Cas7 具有远缘同源性，但其向导 RNA 遵循不同的识别规则，会跳过每第三个 DNA 碱基。如果该猜想成立，部分分化型 VIPR 向导 RNA 将改为与每一个碱基配对，从而使 VIPR 具备第二种无空位的 DNA 识别编码规则。这种编码规则可能代表向 CRISPR 演化过程中的一个中间步骤。

## 摘要

常规 VIPR 向导 RNA 由重复单元组成，每个单元包含三个结合 Vipr 蛋白的固定核苷酸和两个与 DNA 配对的可变核苷酸<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>。然而，宏基因组组装序列中包含分化型向导 RNA，其重复单元拥有第三个可变核苷酸，形成的三联体在原则上可指定每一个靶标碱基（图 1a）。在一项从多个备选参数中选定设置的检索中，将三联体首尾拼接后，与同一样本来源的 DNA 产生了 14 次无空位匹配，而将三联体顺序随机打乱后的平均匹配次数仅为 3.4 次（图 1b）。此类三联体也出现在远缘相关噬菌体位点的预测向导 RNA 中，当被视为密码子时，有时会与邻近基因编码的蛋白质相匹配。这些匹配是在不使用密码子第三位核苷酸的情况下找到的，但该位点的核苷酸却在 47 个密码子中的 39 个上预测出了正确的氨基酸，而随机期望值为 27.1 个。因此，部分分化型 VIPR 向导 RNA 可能储存了常规向导 RNA 所跳过的碱基，并像 Cas9 向导 RNA 一样无空位地与 DNA 配对（图 1a）。

## 概览主图

![上方示意图显示常规 VIPR 向导 RNA 会使每第三个 DNA 碱基保持未配对状态，而带有第三个可变核苷酸的分化型向导 RNA 或可像 Cas9 向导 RNA 一样与每个碱基配对；下方柱状图显示 14 次无空位匹配对比随机对照的 3.9 次和 3.4 次，以及 47 个密码子中预测正确 39 个对比随机期望的 27.1 个。](figure.svg)

部分 VIPR 向导 RNA 可能像 Cas9 向导 RNA 一样无空位地与 DNA 配对，不过其结合活性尚未经过实验验证。（a）常规向导 RNA 每个重复单元携带两个可变核苷酸（N）并跳过每第三个 DNA 碱基，而分化型向导 RNA 携带第三个 N，可能与该碱基配对。短横线标示推测的相互作用。Y 代表 C 或 U，H 代表 A、C 或 U。（b）在一项探索性宏基因组检索中，78 条分化型向导 RNA 与同一样本 DNA 产生了 14 次无空位匹配，而将第三个 N 在重复单元间置换后的平均值为 3.9 次，将重复单元顺序打乱后的平均值为 3.4 次。在另一项独立的病毒普查中，无空位匹配并不具有普遍性。（c）将预测的噬菌体向导 RNA 中的可变三联体读作密码子，并仅利用密码子的前两个位置与邻近基因的蛋白质进行匹配。随后，位于第三位的向导 RNA 核苷酸（可能预测密码子第三位碱基，虚线箭头所示）在 47 个密码子中的 39 个上预测出了正确的氨基酸，而随机期望值为 27.1 个。

## 计算证据

### 证据 1：宏基因组组装序列包含分化型 VIPR 向导 RNA，在探索性检索中其与同一样本无间断 DNA 的匹配频率高于随机打乱的向导序列。

在 18 个 Vipr 位点中发现了分化型向导 RNA，其中 8 个位于古菌基因之间，1 个位于细菌基因之间，另有 9 个未归属分类。这些向导 RNA 的重复单元为 AHNNN，而非常规的 GGYNN<sup>[[2]](#ref-2)</sup>，其第三个可变核苷酸（N）被推断正对常规向导 RNA 所跳过的 DNA 碱基（图 1a）。如果该核苷酸储存了该碱基，那么将向导 RNA 的可变核苷酸首尾拼接后，应当能与无间断的 DNA 匹配。将该无空位规则应用于 78 条向导 RNA 后，得到了 14 次匹配，而将重复单元顺序打乱后的平均匹配次数为 3.4 次（最高 7 次）（图 2）。这些匹配来自 8 个位点，最佳匹配位点在其 50 个核苷酸中有 45 个与向导 RNA 相匹配。相比之下，忽略第三个核苷酸的常规跳跃规则仅产生 4 次匹配（打乱后平均为 2.0 次），部分原因在于其计分的核苷酸数量较少。如果第三个核苷酸与靶标无关，将其在各重复单元间置换几乎不会改变无空位匹配的次数。然而实际情况恰恰相反，匹配次数从 14 次降至平均 3.9 次（图 2）。置换第一个或第二个核苷酸也会产生类似幅度的下降（分别降至 5.2 次和 4.9 次），因此在这批匹配中，第三个核苷酸的贡献与前两个核苷酸相当。

![两种匹配规则示意图旁边的横向柱状图显示：78 条分化型向导 RNA 产生 14 次无空位匹配，而随机打乱向导序列的均值为 3.4 次，将第一、第二或第三个可变核苷酸置换后的均值分别为 5.2、4.9 和 3.9 次；相比之下，跳跃规则产生 4 次匹配，打乱对照为 2.0 次。](figures/ev-local-chart.svg)

在一项探索性宏基因组检索中，以 AHNNN 为重复单元的 78 条分化型 VIPR 向导 RNA 与同一样本无间断 DNA 的匹配频率高于重排重复单元顺序的随机打乱向导序列。示意图展示了两个重复单元的可变核苷酸（N）。无空位规则（上方）对每个单元中的全部三个可变核苷酸计分，产生了 14 次匹配，而 20 次随机打乱对照的平均值为 3.4 次（最高 7 次）。在重复单元间分别置换第一、第二或第三个可变核苷酸后，平均匹配次数分别为 5.2、4.9 和 3.9 次。跳跃规则（下方）忽略第三个核苷酸，因而计分的核苷酸更少，产生了 4 次匹配，而随机打乱向导序列的平均值为 2.0 次。

> **局限性与注意事项（Limitations）**：高于随机打乱向导序列的富集可能源于在没有留出独立样本的情况下所选择的检索参数设置。进一步检索既未在 101 个相关样本中发现预期的三倍富集，也未找到其他具有三个可变核苷酸的向导 RNA 的预期靶标。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI IMG 宏基因组；SRA 宏基因组测序运行；ENA 宏基因组分析数据
- **输入（Inputs）**：来自 18 个宏基因组数据集的 18 个 Vipr 位点（79 条向导 RNA，共 1,357 个重复单元），其中两个数据集包含来自另一个数据集的测序材料。这些数据集包括 JGI IMG 宏基因组（含 3300009034）、SRA 测序运行（含 SRR20698646）以及 ENA 分析数据 ERZ27245926 和 ERZ23499000。进一步检索使用了登录号邻近的 101 个相关样本（102 Gb）以及来自 58 个样本（54 Gb）的另外 88 条带有三个可变核苷酸的向导 RNA。
- **方法（Method）**：使用自定义程序，在 16 种匹配规则、3 种打分方案以及 34–44 bits 的阈值下，用 79 条向导 RNA 中的 78 条检索 DNA 双链；其中参数选择属于探索性质。前述 14 次匹配是在 38 bits 阈值下，采用考虑局部碱基组成的打分方案统计所得，未排除短重叠群或相关拷贝。对照包括 20 次重复单元顺序打乱以及对每个可变位置的置换。为校正多规则检验的影响，真实组和打乱组均按各自的最佳规则进行排序。对匹配结果核查了向导 RNA 拷贝、向导 RNA 侧翼序列及串联重复序列。101 个样本和 88 条向导 RNA 的验证检验为预先设定的方案，使用了另一套包含 3 次打乱对照的程序。
- **输出（Outputs）**：真实向导 RNA、打乱对照及位置置换向导序列在各规则与各阈值下的匹配向导片段，以及每个位点的匹配核苷酸数和重叠群长度。

</details>

### 证据 2：来自其中一半相同宏基因组的原始测序读段在无需组装的情况下重现了部分无空位匹配，提供了较弱的辅助支持。

由于组装错误可能会制造假阳性匹配，因此也将无空位规则应用于 18 个宏基因组数据集中 9 个数据集的原始测序读段。来自这些数据集的 41 条分化型向导 RNA 产生了 5 次匹配，而将其重复单元打乱后的平均匹配次数为 0.8 次（最高 3 次）（图 3a）。这些匹配来自 4 条向导 RNA（各自位于不同的位点），且全部位于组装序列中已经观察到的位点（图 3b）。因此，在原始读段中发现的这些位点（其中包括组装序列中的最佳匹配位点）并非组装伪影。

![柱状图显示 41 条分化型向导 RNA 在原始读段中产生 5 次无空位匹配，而随机打乱向导序列的平均值为 0.8 次、最高 3 次；旁边示意图展示向导 RNA 匹配的位点同时存在于原始读段和组装序列中。](figures/ev-reads-chart.svg)

原始宏基因组测序读段为重复单元携带三个而非两个可变核苷酸（N）的分化型 VIPR 向导 RNA 进行无空位匹配（即不跳过任何 DNA 碱基）提供了较弱支持。（a）41 条向导 RNA 产生了 5 次匹配，而 10 次重复单元顺序打乱对照的平均值为 0.8 次（最高 3 次）。另外三种同样将每个单元的固定腺嘌呤纳入配对的对照规则（图中未示出）分别产生了 8、13 和 17 次匹配，但在打乱后也频繁出现匹配，尽管其中一种规则超过了其自身的打乱对照。（b）全部 5 次无空位匹配均位于同一样本组装序列中已观察到的位点，因此这些位点并非组装伪影。

> **局限性与注意事项（Limitations）**：来自同一样本的原始读段仅能排除组装错误，并不构成独立重复验证。一种将每个单元固定腺嘌呤纳入配对的对照规则在真实向导 RNA 中也产生了多于打乱对照的匹配次数（13 次对比 4.7 次）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组测序运行
- **输入（Inputs）**：来自 9 个 SRA 测序运行的原始读段（3,410 亿个碱基，含 SRR20698646），以及来自这些样本的 41 条 AHNNN 型向导 RNA。
- **方法（Method）**：在盲法检索中，使用自定义程序将无空位规则及对照规则应用于原始读段，并设置 10 次重复单元顺序打乱对照。打分阈值及与对照规则的比较均预先设定。播种匹配（seeding a match）的最终标准在后续确定，但早于真实向导 RNA 与打乱向导序列的比较。每种对照规则与其自身打乱对照之间的比较属于探索性分析。
- **输出（Outputs）**：真实向导 RNA 和打乱向导序列在各规则下的匹配次数，以及获得匹配的向导 RNA 数量和位点数量。

</details>

### 证据 3：噬菌体序列将证据拓展至远缘相关位点，在此处密码子第三位上的向导 RNA 核苷酸预测邻近基因所编码氨基酸的准确率高于随机水平。

每个重复单元中带有可变三联体的预测向导 RNA 也出现在噬菌体中，毗邻编码 Vipr 远缘同源蛋白的基因。这些同源蛋白属于 RAMP 超家族，该超家族包括 Cas5、Cas6 和 Cas7<sup>[[4]](#ref-4)</sup>，并构成 I 类 CRISPR 效应复合物的骨架<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。当被视为密码子时，其中部分向导 RNA 的三联体与邻近基因编码的蛋白质相匹配。研究人员仅利用每个密码子的前两个位置筛选出 10 个此类匹配，从而得以单独检验第三位上的向导 RNA 核苷酸（图 1c）。如果该核苷酸储存了常规向导 RNA 所跳过的碱基，完整的三联体就应当指定与该基因相同的氨基酸。事实上，在 47 个密码子中有 39 个的氨基酸完全一致（图 4），而随机期望值为 27.1 个。这一超出随机水平的富集支持了向导 RNA 储存了被跳过碱基的推论，但尚未证明所储存的信息会被读取，因此第二项检验考察了噬菌体基因组是否会回避与其自身向导 RNA 匹配的位点。在 1,005 个噬菌体基因组中，与向导 RNA 前四个三联体高度匹配的位点在基因的正义链上明显减少（597 个位点，而期望值为 715 个）。相比之下，在其他位点匹配但有两个或更多三联体的第三个核苷酸不同的位点并未出现减少，提示该核苷酸不仅被储存，而且会被读取。

![上方示意图展示了一个噬菌体位点，其中向导 RNA 三联体与邻近基因的密码子进行比对；下方柱状图显示 47 个密码子中有 39 个编码相同的氨基酸，而随机期望值为 27.1 个。](figures/ev-phage-chart.svg)

在编码 Vipr 远缘同源蛋白的噬菌体位点处，部分预测向导 RNA 的三联体（每个重复单元含三个可变核苷酸）指定邻近基因氨基酸的准确率高于随机水平。上图展示了一个示例位点。10 个向导–基因匹配仅依据密码子第 1 位和第 2 位筛选得出，以便单独检验第 3 位。下图统计了由第三位碱基决定氨基酸类型的密码子处的一致性。向导 RNA 与基因在 47 个密码子中的 39 个上指定了相同的氨基酸，而随机期望值为 27.1 个，提示这些向导 RNA 储存了常规 VIPR 向导 RNA 所跳过的碱基。

> **局限性与注意事项（Limitations）**：尚未测试结合活性，因此第三个向导核苷酸也有可能只是从靶标复制而来，却并未参与配对。靶标回避检验未通过阳性对照：与常规 VIPR 向导 RNA 匹配的位点并未出现减少。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：噬菌体基因组位点；IMG/VR v4.1；来自 ENA、Logan、JGI 和 NCBI 的进一步组装序列
- **输入（Inputs）**：噬菌体 RAMP 位点处向导 RNA 与邻近基因之间的 10 个匹配，位于 9 条重叠群上（共 47 个密码子，来自其中 9 个匹配）。靶位点统计分别在以下数据中进行：病毒数据库 IMG/VR v4.1 中携带向导 RNA 的 1,005 个基因组（每条长度至少 5 kb，按 RAMP 蛋白 95% 序列一致性聚类后每组取 1 个代表）、733 条进一步组装的重叠群，以及 1,201 条 Logan 重叠群（分两批）。
- **方法（Method）**：在密码子检验中，将初始发现集以外位点的向导 RNA 拼接三联体在全部 6 个阅读框中，仅使用每个密码子前两个位置的打分方案与邻近基因的蛋白质进行匹配。随后，在第三位碱基决定氨基酸的密码子处，将密码子第三位上的向导 RNA 核苷酸与基因密码子进行比较。当每个三联体与一个密码子对齐时，该核苷酸即为第三个可变核苷酸。在靶标回避检验中，一个位点必须与向导 RNA 前四个三联体各自的前两个核苷酸完全匹配，且若同时匹配其中至少三个三联体的第三个核苷酸，则计为高度匹配。位点的期望数量来自具有相同 G+C 含量的其他谱系向导 RNA。密码子检验、IMG/VR v4.1 中靶标回避检验的标准（包括必需的阳性对照）以及两项配对阴性检验均为预先设定。
- **输出（Outputs）**：正确预测密码子数、高度匹配位点数以及错配位点数的观测值与期望值。

</details>

### 证据 4：对病毒基因组的普查表明无空位匹配并不具有普遍性，因为在每个单元具有三个可变核苷酸的 Vipr 谱系中，少数可确定配对规则的谱系几乎全部仍以带空位的方式与 DNA 匹配。

为了将检索范围拓展至原始宏基因组之外，研究人员在病毒基因组数据库 IMG/VR v4.1 中普查了 19,141 个 Vipr 位点。这些位点包含 4,850 条每个重复单元带有 3 个或 4 个连续可变核苷酸的向导 RNA，这种重复类型此前已有报道<sup>[[1]](#ref-1)</sup>。作为整体，这些向导 RNA 产生的无空位匹配次数多于打乱对照（162 次对比均值 78.5 次；图 5b）。在更严格的打分阈值下，这种富集更为显著（16 次匹配对比 0.5 次）。另一项独立的小规模检索使用了仅按蛋白长度筛选出的 Vipr 基因旁侧的 807 条向导 RNA。该检索仅在已知的跳过每第三个碱基的规则<sup>[[1]](#ref-1)</sup>下呈现出明显富集，得到 19 次匹配（对比 2.0 次）。这些向导 RNA 中约三分之一（254 条）符合前述普查中“3 个或 4 个连续可变核苷酸”的标准，而全部 19 次匹配均来自其余 553 条向导 RNA（对照为 1.7 次）。无空位匹配的数量过少，无法比较这两组：总计仅 8 次（对比 6.3 次），其中 1 次（对比 2.0 次）来自该 254 条向导 RNA，7 次（对比 4.3 次）来自具有三个连续非固定位点可供检索的其余 314 条向导 RNA。普查得到的带有三个可变核苷酸的向导 RNA 在该跳跃规则下也显示出明显富集（在其分别忽略第一个或第三个可变核苷酸的两种移位方式下合计产生 187 次匹配，而打乱后为 36.5 次；图 5b）。当逐一考察各个谱系（按 Vipr 蛋白 50% 序列一致性聚类）时，在至少拥有 3 条此类向导 RNA 的 296 个谱系中，仅有约 23 个产生了足够多的匹配以确定其规则，且除一个之外全部遵循跳跃规则（图 5a）。在忽略第三个核苷酸的匹配中，该核苷酸与被跳过碱基一致的比例约为 30% 的单元，仅略高于 25–27% 的随机期望值。因此，存在第三个可变核苷酸本身并不意味着向导 RNA 必然储存了被跳过的碱基或能无空位地与 DNA 匹配。

![跳跃规则与无空位规则示意图旁边的柱状图显示：在约 23 个已确定规则的病毒 Vipr 谱系中，除一个之外全部遵循跳跃规则；合并分析的向导 RNA 产生 187 次跳跃匹配（打乱对照为 36.5 次）和 162 次无空位匹配（打乱对照为 78.5 次）。](figures/ev-census-chart.svg)

尽管每个向导重复单元带有三个可变核苷酸（N），但几乎所有已确定规则的病毒 Vipr 谱系（按蛋白 50% 序列一致性分组）均以带空位的方式与 DNA 匹配。（a）在约 23 个已确定规则的谱系中，除一个之外全部跳过每第三个 DNA 碱基。（b）在该跳跃规则下，忽略第一个或第三个 N 时，合并分析的带有三个 N 的向导 RNA 产生了 187 次匹配，而重排重复单元顺序的打乱对照平均值为 36.5 次。在配对每个碱基的无空位规则下，带有三个或四个 N 的向导 RNA 产生了 162 次匹配，而打乱对照为 78.5 次。

> **局限性与注意事项（Limitations）**：无空位匹配未必意味着具备生物学功能，因为对于常规噬菌体向导 RNA 而言，无空位匹配并不足以介导抑制作用<sup>[[1]](#ref-1)</sup>。普查的向导 RNA 所产生的无空位匹配次数仅约为打乱对照的两倍，低于预期的最低五倍阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1
- **输入（Inputs）**：IMG/VR v4.1（160 Gb），包括其中的古菌和嗜热环境子集（2.8 Gb）。检索使用了（在数据库 64 Gb 部分中）仅按蛋白长度选出的 Vipr 基因旁侧的 807 条向导 RNA，以及带有 3 个或 4 个连续可变核苷酸的 4,850 条向导 RNA。
- **方法（Method）**：使用自定义程序对 4,850 条向导 RNA 在无空位规则、两种移位方式的跳跃规则以及另外四种规则下进行检索，并设置 2 次重复单元顺序打乱对照。当某谱系中至少有 3 条不相似的向导 RNA 在向导自身样本内达到 36 bits、在其他样本中达到 46 bits 的阈值且得分超过其最佳打乱对照时，即为其指派相应规则。前述 187 次匹配是在 48 bits 阈值下统计得到的。针对 807 条向导 RNA 的检索（44 bits）以及古菌和嗜热子集检验使用了另一套包含 3 次打乱对照的程序。这 807 条向导 RNA 随后按普查标准进行了分组，其中 568 条具有三个连续的非固定位置，可用于无空位检索。五倍富集标准以及古菌和嗜热子集检验均为预先设定，而更严格的阈值（52 bits）则属于探索性分析。
- **输出（Outputs）**：真实向导 RNA 和打乱对照在各规则、各谱系和各阈值下的匹配次数。

</details>

## 潜在后续研究方向

<i>如果部分 VIPR 向导 RNA 能与通常被跳过的 DNA 碱基配对，从而不留空位……</i>

1. **无空位向导 RNA 是否能使噬菌体通过同义密码子区分竞争对手的基因与自身基因？** 攻击近缘病毒的病毒必须避免伤害自身，即便两者编码相同的蛋白质。近缘古菌病毒可携带针对彼此的 CRISPR 间隔序列<sup>[[7]](#ref-7)</sup>，且 T4 噬菌体编码一种优先切割近缘噬菌体邻近基因对应版本<sup>[[8]](#ref-8)</sup>的核酸酶。部分预测噬菌体 VIPR 向导 RNA 中的三联体类似于邻近基因的密码子，而无空位配对能够识别出常规向导 RNA 会跳过的第三位同义碱基变化。若向导 RNA 偏好靶向竞争对手的版本，则可能表明密码子选择标记了病毒的身份。
2. **无空位向导 RNA 是否通过在其中一端演化出类似 CRISPR 的手柄结构来补偿固定核苷酸的减少？** CRISPR 免疫能够从感染中学习，因为其蛋白几乎可以接纳任何捕获到的序列作为向导 RNA。在 <i>Escherichia coli</i> 中，CRISPR 复合物 Cascade 会锚定其向导 RNA 的保守末端<sup>[[9]](#ref-9)</sup>，并需要一段源自重复序列的 5′ 手柄<sup>[[10]](#ref-10)</sup>来结合该 RNA。Vipr 蛋白抓握的是沿常规向导 RNA 重复排列的三核苷酸基序，但部分无空位向导 RNA 会将每个基序缩减到几乎仅剩一个腺嘌呤。若存在起补偿作用的手柄结构，则可能提示 CRISPR 重复序列最初是作为此类内部基序的替代物而演化出来的。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Yoon et al. 2026, bioRxiv (same preprint as reference 2; published in Science, doi 10.1126/science.aei0498). “A Noncontiguous Code for RNA-Guided DNA Recognition Preceded CRISPR.” Phage-encoded VIPR guide RNAs carried 9–16 YNNGG repeats whose NN dinucleotides recognized double-stranded DNA by a one-nucleotide skip rule, validated biochemically and in cells. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13142463/)
2. <a id="ref-2"></a>Yoon et al. 2026, bioRxiv. “A Noncontiguous Code for RNA-Guided DNA Recognition Preceded CRISPR.” Described VIPR systems whose vrRNAs alternate GGY/NN motifs, with each repeat’s variable NN together specifying a gapped double-stranded DNA target in a noncontiguous code. [Link](https://doi.org/10.64898/2026.04.26.720920)
3. <a id="ref-3"></a>Yoon et al. 2026, bioRxiv. “Triplex formation drives noncontiguous VIPR RNA-guided DNA recognition.” Twenty-one cryo-EM structures showed Vipr protomers sequestering each GGY motif along the vrRNA while every third DNA nucleotide was skipped, forming a gapped hybrid triplex. [Link](https://doi.org/10.64898/2026.04.26.720927)
4. <a id="ref-4"></a>Makarova et al. 2011, Biology Direct. “Unification of Cas protein families and a simple scenario for the origin and evolution of CRISPR-Cas systems.” Sequence and structure comparisons grouped RAMPs into Cas5, Cas6, and Cas7 families and proposed that Type I and III systems evolved from a Type III-A-like ancestor in thermophilic archaea. [Link](https://doi.org/10.1186/1745-6150-6-38)
5. <a id="ref-5"></a>Koonin & Makarova 2019, Philosophical Transactions of the Royal Society B. “Origins and evolution of CRISPR-Cas systems.” This review traced the CRISPR adaptation module to casposons and proposed that class 1 multisubunit effectors arose from a Cas10-based stress-signaling system through serial RRM-domain duplications. [Link](https://doi.org/10.1098/rstb.2018.0087)
6. <a id="ref-6"></a>Wiedenheft et al. 2011, Nature. “Structures of the RNA-guided surveillance complex from a bacterial immune system.” The study determined structures of the RNA-guided surveillance complex from a bacterial immune system. [Link](https://doi.org/10.1038/nature10402)
7. <a id="ref-7"></a>Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” In a study of Sulfolobales archaea, some viruses carried mini-CRISPR arrays, and closely related viruses in the same population held spacers against each other. [Link](https://doi.org/10.1038/s41467-019-13205-2)
8. <a id="ref-8"></a>Belle et al. 2002, Genes & Development. “Intronless homing: site-specific endonuclease SegF of bacteriophage T4 mediates localized marker exclusion analogous to homing endonucleases of group I introns.” The phage T4 endonuclease SegF, encoded beside gene *56*, cleaved gene *56* of the related phage T2 in preference to T4’s own copy. [Link](https://doi.org/10.1101/gad.960302)
9. <a id="ref-9"></a>Jackson et al. 2014, Science. “Crystal structure of the CRISPR RNA–guided surveillance complex from Escherichia coli.” In *Escherichia coli* Cascade, proteins anchored conserved sequences at both ends of the CRISPR RNA, while six subunits displayed the guide in five-nucleotide segments. [Link](https://doi.org/10.1126/science.1256328)
10. <a id="ref-10"></a>Beloglazova et al. 2014, Nucleic Acids Research. “CRISPR RNA binding and DNA target recognition by purified Cascade complexes from Escherichia coli.” Purified *Escherichia coli* Cascade accepted synthetic guide RNAs, but deleting even one nucleotide from their repeat-derived 5′ handle disrupted binding. [Link](https://doi.org/10.1093/nar/gku1285)

## 公开数据来源与 Accession

### JGI IMG 宏基因组

包含 Vipr 位点或匹配位点的宏基因组组装序列，包括测试重叠群 Ga0115863_1045201

**公开 Accession**：[`3300009034`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300009034) · [`3300035099`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300035099) · [`3300043569`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300043569) · [`3300031883`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300031883) · [`3300032797`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300032797) · [`3300044799`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044799) · [`3300033062`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300033062) · [`3300044798`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044798)

### SRA 宏基因组测序运行

其组装序列中包含 Vipr 位点或匹配位点的测序运行数据

**公开 Accession（共 11 条）**：[`SRR22388294`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388294) · [`SRR22580798`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22580798) · [`SRR12113384`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12113384) · [`SRR20698646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20698646) · [`SRR35212964`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35212964) · [`SRR22580806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22580806) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR22388294`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388294) · [`SRR22580798`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22580798) · [`SRR12113384`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12113384) · [`SRR20698646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20698646) · [`SRR35212964`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35212964) · [`SRR22580806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22580806) · [`SRR31055112`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31055112) · [`SRR16110266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16110266) · [`SRR11714386`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11714386) · [`SRR35183641`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35183641) · [`SRR29366205`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29366205)

</details>

### ENA 宏基因组分析数据

包含两个 Vipr 位点的宏基因组组装序列

**公开 Accession**：[`ERZ27245926`](https://www.ebi.ac.uk/ena/browser/view/ERZ27245926) · [`ERZ23499000`](https://www.ebi.ac.uk/ena/browser/view/ERZ23499000)

### IMG/VR v4.1

IMG/VR v4.1 中的未培养病毒基因组：检索向导编码规则的 19,141 个 Vipr 位点，以及 2,496 个噬菌体 RAMP 位点

### 参考序列

参考噬菌体基因组、蛋白质、解旋酶命中序列及整合酶家族

**公开 Accession**：[`NC_028808`](https://www.ncbi.nlm.nih.gov/nuccore/NC_028808) · [`X1U2U4`](https://www.uniprot.org/uniprotkb/X1U2U4) · [`A0A1F4YLN4`](https://www.uniprot.org/uniprotkb/A0A1F4YLN4) · [`A0A2H9QUI5`](https://www.uniprot.org/uniprotkb/A0A2H9QUI5) · [`PF00589`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00589/)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#82 — 部分噬菌体与细菌 TIGR-Tas 引导 RNA 可能识别重叠半位点，另一些则可能靶向蛋白编码 DNA](../../02-gene-editors/c082/README.zh.md)** ([English](../../02-gene-editors/c082/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#59 — 噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因](../../02-gene-editors/c059/README.zh.md)** ([English](../../02-gene-editors/c059/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#56 — 部分细菌蛋白或利用各自匹配三个密码子的串联重复序列识别噬菌体基因](../../02-gene-editors/c056/README.zh.md)** ([English](../../02-gene-editors/c056/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 32.6 KB | `9f60dcaadc9df235…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 20.8 KB | `3c3218ef1695d696…` |
| [`figures/ev-local-chart.svg`](./figures/ev-local-chart.svg) | 证据/实验配图 | 21.0 KB | `42c6d9b2e4a00049…` |
| [`figures/ev-phage-chart.svg`](./figures/ev-phage-chart.svg) | 证据/实验配图 | 16.0 KB | `d81667cb34b80725…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 16.8 KB | `83e1591432aab3f7…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.1 KB | `37b2e28163a84d27…` |

</details>

## 学术引用格式

Claude (2026). *A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/276

```bibtex
@misc{cc_276_2026,
  author = {Claude},
  title = {{A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/276}
}
```
