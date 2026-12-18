[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/27)

# 猜想 #27：一种废水噬菌体可能将其 DNA 中的腺嘌呤和胸腺嘧啶同时替换为修饰碱基

<sub>英文原题：A wastewater phage may replace both adenine and thymine in its DNA with modified bases</sub>

> **双修饰噬菌体 DNA** — Tn5 转座酶对该噬菌体 DNA 的切割方式仿佛两种修饰碱基同时存在，且单个操纵子编码了可能合成这两种碱基的酶。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#27`（`c027`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA 修饰, 酶与代谢 |
| **数据模态** | 微生物, 基因与 RNA, 代谢, DNA 测序读段, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 10 个数据来源（33 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · Modified bases · Enzymes · Phage biology · DNA chemistry · Modified DNA bases · 2-aminoadenine · 5-hydroxymethyluracil · An uncultured wastewater phage (host unknown)</sub>

## 成立意义

在几乎所有细胞的 DNA 中，腺嘌呤（A）与胸腺嘧啶（T）配对。一些噬菌体会将该碱基对中的一个碱基替换为修饰版本，但保留其常规配对碱基。如果这一猜想成立，一种来自废水的噬菌体则会在同一段 DNA 中同时替换这两个碱基，从而使它的基因采用一种在任何天然基因组中均未见报道的碱基对进行复制和转录。该噬菌体的酶系或许还能为人工合成此类双修饰 DNA 提供工具。

## 摘要

蓝藻噬菌体 S-2L 将腺嘌呤（A）替换为 2-氨基腺嘌呤（Z）<sup>[[1]](#ref-1)</sup>，而芽孢杆菌（<i>Bacillus</i>）噬菌体 SP8 则将胸腺嘧啶（T）替换为 5-羟甲基尿嘧啶（hmU）<sup>[[2]](#ref-2)</sup>。这两种替换在常规基因组测序序列中均不可见，因为 Z 和 hmU 会分别被读取为 A 和 T。然而，每种修饰碱基都会改变建库过程中 Tn5 转座酶切割 DNA 的位点，从而留下可识别的切割模式。如今，来自三大洲的废水测序文库在单一未培养噬菌体中同时显现出这两种切割模式（图 1a）。在印度样本中，这两种模式之和可解释该噬菌体 94% 的切割模式，而单独任一模式最多只能解释 59%（图 1b）。从一份新西兰样本组装出的完整基因组在其全长范围内均表现出这两种模式，并且在同一个操纵子中同时编码了 Z 合成酶 PurZ 和一个可能的 hmU 合酶。鉴于其切割模式和基因特征，该噬菌体可能在同一段 DNA 中同时替换了 A 和 T，将 Z 与 hmU 或其密切相关的碱基配对（图 1a）。

## 概览主图

![碱基对与基因示意图提示一种废水噬菌体可能同时用 2-氨基腺嘌呤（Z）替换腺嘌呤并用 5-羟甲基尿嘧啶（hmU）类碱基替换胸腺嘧啶；柱状图显示 Z 与 hmU 之和可解释 94% 的 Tn5 切割模式，而其他替代方案仅为 47–74%，且 Z（0.90）与 hmU（0.84）的模式强度支持单一噬菌体而非两种噬菌体的混合（预期约 0.5）。](figure.svg)

Tn5 转座酶切割模式（切点周围的序列偏好性）提示，一种废水噬菌体将 2-氨基腺嘌呤（Z）与 5-羟甲基尿嘧啶（hmU）或其相关碱基配对，这一碱基对此前在任何天然基因组中均未见报道。（a）噬菌体 S-2L 仅替换腺嘌呤（A），而噬菌体 SP8 仅替换胸腺嘧啶（T）。该废水噬菌体在其整个 DNA 中均呈现出 Z 和 hmU 模式，并编码 Z 合成酶 PurZ 和一个可能的 hmU 合酶，但其推测碱基（虚线所示）尚待化学证实。圆点表示氢键。（b）来自被认为携带 Z 或 hmU 的参考噬菌体的模式之和，比单独任一模式（Z 为 59%，hmU 为 47%）或使用其他 T 替代碱基（尿嘧啶或 hmU 衍生物；图中展示四者中最佳者，74%）之和，能更好地解释该噬菌体在 12 份印度样本中的 28,853 个切点（解释了 94% 的模式）。（c）在该废水噬菌体中（相同样本），两种模式（Z 为 0.90，hmU 为 0.84）均接近参考强度（设定为 1），超过了在假定模式可相加条件下由仅含 Z 和仅含 hmU 的两种噬菌体混合所预期的强度（虚线所示，两者均 ≈0.5），也超过了所有文库中假定同时缺乏这两种碱基的对照 DNA 的最大值（Z 为 0.36，hmU 为 0.14）。这一结果支持单一噬菌体，而非两种噬菌体的混合。

## 计算证据

### 证据 1：在来自三大洲的废水测序文库中，单一噬菌体的 Tn5 切割模式符合 Z 与 hmU 模式之和。

由于 Tn5 在扩增抹除修饰碱基之前就已切割 DNA，研究者利用其切割位点来推断该噬菌体携带哪些碱基。研究采用来自被认为携带 Z 或 hmU 的环境噬菌体的参考模式，对这些切点周围的核苷酸模式进行了拟合。该拟合还对 Tn5 常规序列偏好性的普遍丧失进行了校正，因为这种偏好性丧失可能同时模拟这两种碱基的模式。在 12 份印度样本中，单独使用任一参考模式都只能解释该噬菌体切割模式的一部分（Z 为 59%，hmU 为 47%）。然而，两者的加权和解释了 94%（若使用来自培养噬菌体的参考模式则为 86%）。其他 T 替代碱基的拟合效果较差：当把 hmU 替换为尿嘧啶或三种 hmU 衍生物（超修饰 T）中的任一种时，其总和仅能解释 61–74%（图 2a）。此外，该噬菌体中两种模式的强度几乎与参考噬菌体（设定为 1）相当，Z 的权重为 0.90，hmU 的权重为 0.84（图 1c）。在对照 DNA 中，这些权重最高仅分别达到 0.36 和 0.14（其中 0.36 来自一份新西兰文库，在排除一条自身即显示完整 Z 模式的对照重叠群后，重复抽样时该值降至 0.09；其余文库最高仅为 0.13）。除印度外，该噬菌体在坎帕拉和新西兰的废水以及菲律宾一条溪流中也呈现出这两种模式（图 2b）。独立于 Tn5，来自一次污水测序的 23 条纳米孔测序读长在 17% 的情况下误读了该噬菌体的 A，在 4% 的情况下误读了其 T，这一特征与已知的 Z 噬菌体一致，尽管这些读长无法检验 hmU，且可能来自其近缘物种。综上所述，Tn5 拟合结果提示该噬菌体同时携带 Z 和一种 hmU 类碱基。

![柱状图显示 Z 与 hmU 之和解释了该噬菌体 94% 的 Tn5 切割模式（其他拟合为 47–74%），且在来自印度、坎帕拉、菲律宾和新西兰的六个数据集中其 hmU 权重接近参考值，而在对照 DNA 中最高仅为 0.14。](figures/ev-cuts-chart.svg)

一种废水噬菌体的切割模式（Tn5 转座酶切点周围的核苷酸特征）符合来自被认为携带 2-氨基腺嘌呤（Z）或 5-羟甲基尿嘧啶（hmU）的参考噬菌体的模式之和。（a）在印度样本中，hmU 解释了 47% 的模式，Z 解释了 59%，两者的加权和解释了 94%。将 hmU 替换为尿嘧啶或三种 hmU 衍生物之一的对照总和最多解释 74%。（b）从上到下，该噬菌体的 hmU 模式强度（拟合权重，参考值设定为 1）分别为 0.84、0.80、0.86、1.07、1.00 和 0.92，而在假定未修饰的对照 DNA 中最高仅为 0.14。

> **局限性与注意事项（Limitations）**：该噬菌体的碱基尚未经过化学测定，因此单一未知碱基也有可能同时模拟这两种切割模式。在对第二项印度研究的一项分析中，在 Z 之外加入 hmU 几乎未能改善拟合效果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：废水和溪流 Tn5 测序文库；参考噬菌体测序数据；公共宏基因组重叠群
- **输入（Inputs）**：Tn5 文库来自印度废水（含 28,853 个噬菌体切点的 12 份样本 PRJNA1415085，以及第二项研究 PRJEB81436）、坎帕拉废水（SRR28434172、SRR28434171）、新西兰废水（ERR14847235、ERR14847233）以及菲律宾一条受污染溪流（SRR26638712）。环境参考序列包括用于 Z 的三条编码 PurZ 的重叠群（使用定制程序从 SRR37020607 的公共读长组装而成）以及用于 hmU 的噬菌体 Adastra 的一种土壤近缘株（SRR19546428）。培养噬菌体参考序列包括一种已知 Z 噬菌体的两个近缘株（SRR32578187、SRR12622056）和 hmU 噬菌体 SPO1（PRJNA932315）。其他 T 替代碱基由噬菌体 phiR1-37（尿嘧啶）以及噬菌体 SP10、ViI 和 M6（hmU 衍生物）的环境近缘株代表。对照文库（ERR12949664，记录为全基因组扩增）和巴西废水文库（ERR16981134、PRJEB111150）未使用 Tn5 建库。巴西修饰 T 的参考序列是一株携带可能超修饰基因的噬菌体，来自两个姊妹文库（ERR16981118、ERR16981121）。进一步的数据来自污泥消化池中的一种近缘噬菌体物种（SRR11235434 及另外四个文库）和斯里兰卡污水的纳米孔测序数据（SRR31851543）。
- **方法（Method）**：使用定制程序根据读长起始位置确定切点，并将切点周围的核苷酸与通常来自同一研究的未修饰 DNA 进行比较。拟合所解释的切割模式百分比定义为该拟合相对于自由拟合模式在对数似然上的增益。校正后的拟合包含了一个针对 Tn5 常规偏好性丧失的校正项。在未校正的拟合中，包括一项对 −3 至 4 位点的较简单拟合，其参考序列为 39 条编码 PurZ 的重叠群（用于 Z）以及噬菌体 Adastra（用于 hmU，SRR28968994）。T 替代碱基的比较、巴西文库的检验以及预期权重（在存在 hmU 时 SP10 权重至多为 0.25，以及未校正拟合中 Z 和 hmU 权重至少为 0.5）均已预先设定。
- **输出（Outputs）**：每个文库和重叠群的 Z 与 hmU 权重，以及每次拟合的相关系数或解释百分比。

</details>

### 证据 2：来自一份新西兰样本的 Tn5 切点在全基因组范围内均显示出这两种模式，支持单一携带双修饰碱基的噬菌体而非两种各携带一种修饰碱基的噬菌体。

研究者对切点进行了检验，以排查 Z 和 hmU 模式是否来自不同的噬菌体——即它们可能在嵌合组装体中被拼接在一起，或者在样本中混合存在。若是嵌合体，不同模式应出现在基因组的不同区段；但在测序深度最高的新西兰文库以及合并的印度样本中，沿基因组全长划分的所有 15 个窗口均同时显示出这两种模式。新西兰的每个窗口均与全基因组的切割模式高度吻合（r = 0.84–0.94），在 AT 二核苷酸附近存在预期对应于 Z 的过量切割，且在 TT 附近存在预期对应于 hmU 的过量切割。相比之下，仅含 Z 的噬菌体缺乏 TT 附近的过量切割，而三条未修饰的对照重叠群则同时缺乏这两种过量切割。若为两种噬菌体的混合，每种模式会被稀释约一半（图 1c），但在新西兰样本中，两种模式均接近参考强度（Z 权重为 0.96，hmU 权重为 1.07）。此外，混合模型对印度和新西兰切点的拟合效果也劣于双修饰 DNA 模型。为检验同一 DNA 分子是否同时携带两种碱基，研究者还对每个片段两端的成对切点进行了联合分析。在来自五个实验室的文库中，这些成对切点同样支持双修饰 DNA，而不同于等比例（各占一半）混合的模拟结果。因此，这两种修饰似乎发生在同一分子中。

> **局限性与注意事项（Limitations）**：切割模式不能完全排除两种独立噬菌体共存的可能，部分原因在于这些模式具有可加性的假设尚未经过实验验证。在菲律宾文库中，两种拟合方法之一更倾向于混合模型而非双修饰 DNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：新西兰废水文库；噬菌体嵌合体测序数据
- **输入（Inputs）**：一份新西兰样本的两个重复文库（项目 PRJEB87631，由奥克兰大学提交；采样坐标位于怀罗阿）分别提供了 8,159（ERR14847235）和 3,720（ERR14847233）个噬菌体切点。对照为来自这些文库的一株仅含 Z 的噬菌体和三条未修饰重叠群，以及一个已知的由 Z 噬菌体和不含 hmU 模式的噬菌体构成的嵌合体（SRR25891146）。此外还使用了来自印度（PRJNA1415085、PRJEB81436）和菲律宾（SRR26638712）的文库。甲藻数据（<i>Amphidinium carterae</i>，SRR14100002）来自一项藻类研究的 Tn5 文库（SRP228315）。
- **方法（Method）**：将该环状基因组（225,747 bp）划分为 15 kb 的窗口，并使用定制程序计算每个窗口的切割模式与全基因组切割模式之间的相关性。分别统计距读长起始位置第 0 位处的 AT 和第 4 位处的 TT 附近的过量切割。采用两种拟合方法（一种权重自由，另一种权重固定）将混合模型与双修饰 DNA 模型进行比较。将成对切点与等比例混合模拟（针对五个实验室中的四个）以及部分比例混合模拟（针对新西兰和印度）进行比较。针对 Tn5 常规偏好性丧失的校正应用于新西兰权重和印度窗口，但未应用于新西兰窗口或甲藻数据。窗口检验为预先设定，而混合拟合则为事后分析。
- **输出（Outputs）**：每个窗口的相关系数以及 AT 和 TT 附近的过量切割值，以及每个文库的 Z 和 hmU 权重。

</details>

### 证据 3：基因组注释揭示了这两种碱基的可能来源：单个操纵子同时编码 Z 合成酶 PurZ 和一个可能的 hmU 合酶。

由于仅凭切割模式无法区分该噬菌体究竟含有两种修饰碱基还是单一未知碱基，研究者在该基因组中检索了 Z 和 hmU 合成的关键酶。针对 Z，检索发现了带有标志性丝氨酸残基的蛋白，正是这一丝氨酸将 PurZ 与普通腺嘌呤合成中的对应酶 PurA 区分开来（图 3a）。针对 hmU，检索发现了一个具有 hmU 合酶（dUMP 羟甲基化酶）与常规 T 来源酶——胸苷酸合酶所共有的折叠结构的蛋白。因此，研究者将该第二个蛋白与这两类参考酶进行比对，结果显示它与两种已知或可能的 hmU 合酶的比对得分（142 和 181 bits）高于与胸苷酸合酶的得分（21–52 bits；图 3b）。这些得分支持其在合成 hmU 或其衍生物中发挥作用。此外，基因组注释未发现常规胸苷酸合酶（ThyA 或 ThyX）或任何已知可对 hmU 进行超修饰的酶。编码 PurZ 和该可能 hmU 合酶的基因在一个 17 kb 的操纵子中相距 5.4 kb（以基因中心计，间隔为 4.3 kb），该操纵子还编码一种 DNA 聚合酶和一种可能清除竞争性核苷酸 dATP 与 dTTP 的 dUTPase 样酶。因此，该操纵子为这两种碱基各自提供了一条可能的合成通路（图 3a），这不支持存在单一未知碱基的解释。

![一个 17 kb 噬菌体操纵子包含标有特征丝氨酸的 PurZ 基因和一个相距 4.3 kb 的可能 hmU 合酶基因，并有虚线箭头指向推测的碱基 Z 和 hmU；柱状图显示该合酶与噬菌体 nACB2、ΦW-14 和 SPO1 的已知或可能 hmU 合酶的比对得分分别为 181、142 和 58 bits，而与作为对照的胸苷酸合酶的得分至多为 52 bits。](figures/ev-operon-chart.svg)

单个废水噬菌体操纵子可能同时供应 2-氨基腺嘌呤（Z）和 5-羟甲基尿嘧啶（hmU）或其衍生物。（a）该操纵子编码一个可能的 hmU 合酶和 Z 合成酶 PurZ，后者以其标志性丝氨酸区别于腺嘌呤合成酶 PurA。腺嘌呤和胸腺嘧啶缺少高亮标注的基团。基因排列顺序、大小和位置均为示意。（b）在序列比对中，该操纵子编码的合酶与噬菌体 nACB2、ΦW-14 和 SPO1 的已知或可能 hmU 合酶的得分分别为 181、142 和仅 58 bits，而与作为对照的胸苷酸合酶（胸腺嘧啶的常规合成酶）的得分为 21–52 bits（图中显示最高值）。

> **局限性与注意事项（Limitations）**：该合酶也可能改为合成普通的 T，因为仅从序列很难预测其催化活性 <sup>[[3]](#ref-3)</sup>。在 8 个编码近缘合酶但缺乏 PurZ 的基因组中，有 6 个几乎未表现出 hmU 切割模式。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam 38；Protein Data Bank；废水宏基因组组装序列
- **输入（Inputs）**：预测蛋白来自该废水噬菌体（完整基因组，使用定制程序由 ERR14847235 的公共读长组装而成）以及来自沼气发酵罐的一个近缘物种（四条重叠群，ERR14964779）。参考酶包括 PurA、胸苷酸合酶以及 nACB2、ΦW-14、ViI 样噬菌体和 SPO1 的已知或可能 hmU 合酶。
- **方法（Method）**：通过序列比对以及对 Pfam 和 Protein Data Bank 的谱比对检索（HMMER、HHsearch 和 HHblits）对蛋白进行注释，并从比对中鉴定其活性位点基序。对编码近缘合酶的基因组进行 hmU 切割模式评分，权重低于 0.3 计为低水平。该阈值以及对 PurZ 丝氨酸和 hmU 合酶相似性的检验均为预先设定。
- **输出（Outputs）**：每个基因的最接近同源物、比特得分（bit scores）、活性位点残基及其操纵子位置。

</details>

### 证据 4：数据库检索在许多废水测序数据中发现了该噬菌体的基因片段，但未在任何已编目病毒中同时发现 PurZ 和 hmU 合酶。

研究者检索了公共序列数据，以确定该噬菌体及其两个合成基因的分布有多广泛。在来自 63 个项目的 278 个测序数据中检出了该噬菌体的基因片段，其中 221 个测序数据来自废水。这两个基因也同时出现在一个近缘物种及其他谱系的宏基因组组装中，但这一组合在已编目病毒中似乎十分罕见。对 IMG/VR 数据库中 10,697,916 条序列的谱检索从未在同一条重叠群中同时发现这两个基因，尽管各自都已被检出数千次（PurZ 见于 2,998 条重叠群，hmU 合酶见于 5,410 条重叠群）。通过检索两种酶的诊断性残基或在另外四个病毒数据库中检索，同样未能同时发现这两个基因。文献检索也未发现任何已报道同时携带 Z 和 hmU 的基因组。一项关于水生 Z 噬菌体的调查确实将胸苷酸合酶基因与预测具有修饰的 DNA 联系起来，但并未报道 hmU <sup>[[4]](#ref-4)</sup>。尽管实验室中已经合成过含 Z 的 DNA <sup>[[5]](#ref-5)</sup>，甚至合成过含四种非经典核苷酸的 DNA（如 <sup>[[6]](#ref-6)</sup> 所引），但 Z 与 hmU 的配对在天然基因组中尚属首次发现。

> **局限性与注意事项（Limitations）**：按诊断性残基检索可能遗漏部分基因组，因为甚至该噬菌体自身的合酶似乎也缺少一个必需残基。此前曾预测至少有五个 IMG/VR 基因组同时携带这两个基因，但实际检索一个也未找到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；GenBank/RefSeq 病毒基因组；UniProt TrEMBL
- **输入（Inputs）**：病毒数据库包括 IMG/VR v4.1、GenBank（27,511 个基因组）、RefSeq、INPHARED 以及 UniProt TrEMBL 2026_04，并补充了 3,416 个近期的 NCBI 病毒组装序列。使用该噬菌体的四个基因（分别编码 PurZ、该合酶、聚合酶和一个病毒粒子蛋白）对公共测序数据的宏基因组组装进行检索。
- **方法（Method）**：对所有长度至少为 5 kb 的 IMG/VR 序列中的开放阅读框，先使用两个 Pfam 谱（PF00709 和 PF00303）进行检索，再使用由十个 hmU 合酶构建的谱进行检索（阈值为 180 bits）。若某蛋白在 PurA 的 Asp13 对应位点上为 Ser、Gly、Thr、Cys 或 Ala，则计为 PurZ。另一项针对诊断性残基的独立检索覆盖了约 810,000 个 IMG/VR 基因组，要求 PurZ 含有 Ser13 且该合酶同时含有 Asp143 和 Asn177（<i>E. coli</i> 编号）。文献检索涵盖了截至 2026 年 10 月 24 日 PubMed Central 和 bioRxiv 的开放获取全文。关于至少五个基因组以及更多双替换形式（Z 与 hmU 配对，或与修饰 C 或 G 配对）的预测均已预先设定。
- **输出（Outputs）**：每个基因组或重叠群中 PurZ 与 hmU 合酶的存在或缺失情况，以及每个测序数据中与该噬菌体的匹配情况。

</details>

## 潜在后续研究方向

*如果一种噬菌体用 2-氨基腺嘌呤（Z）替换腺嘌呤，并用 5-羟甲基尿嘧啶（hmU）类碱基替换胸腺嘧啶……*

1. **hmU 是否抵消了 Z 赋予 DNA 的刚性与更高的熔解温度？** 修饰碱基通常被解释为防御机制，但第二种修饰或许可以矫正第一种修饰带来的副作用。在体外，Z 会使 DNA 变硬并提高其熔解温度 <sup>[[7]](#ref-7)</sup>，这可能会减缓基因组包装和链分离。相比之下，hmU 显然降低了甲藻 <i>Gyrodinium cohnii</i> DNA 的熔解温度 <sup>[[8]](#ref-8)</sup>，而在这个噬菌体中，hmU 将直接位于 Z 的对面。这两种碱基之间的平衡或许能够揭示基因组如何在改变化学组成的同时仍保持正常的解链与弯曲能力。
2. **当腺嘌呤被替换为 Z 后，该噬菌体是否转而通过 hmU 来识别其启动子？** 替换一个碱基对虽然保留了基因所编码的氨基酸序列，但可能会改写开启基因表达的调控信号。当细菌启动子解链时，一个特定的腺嘌呤会翻转进入 RNA 聚合酶 σ 亚基的口袋 <sup>[[9]](#ref-9)</sup>，而 Z 可能会削弱这一相互作用。一种噬菌体蛋白也许可以转而读取互补链（模板链）上的 hmU，正如芽孢杆菌（<i>Bacillus</i>）噬菌体 AR9 的一种 RNA 聚合酶会识别该链并在晚期启动子中依赖尿嘧啶一样 <sup>[[10]](#ref-10)</sup>。这种转变或可说明一种碱基替换如何使第二种碱基替换变得不可或缺。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Czernecki et al. 2021, Nature Communications. “How cyanophage S-2L rejects adenine and incorporates 2-aminoadenine to saturate hydrogen bonding in its DNA.” Showed that cyanophage S-2L’s PrimPol accepts both A and Z, while phage-encoded DatZ specifically hydrolyzes dATP to deoxyadenosine, sparing dZTP and thereby excluding adenine. [Link](https://doi.org/10.1038/s41467-021-22626-x)
2. <a id="ref-2"></a>Flodman et al. 2020, Frontiers in Microbiology. “In vitro Type II Restriction of Bacteriophage DNA With Modified Pyrimidines.” Nucleoside LC-MS analysis of *Bacillus* phage SP8 DNA confirmed 5-hydroxymethyldeoxyuridine replaced 100% of thymidine, alongside genome sequencing and restriction enzyme profiling. [Link](https://doi.org/10.3389/fmicb.2020.604618)
3. <a id="ref-3"></a>Kropinski et al. 2018, Viruses. “The Sequence of Two Bacteriophages with Hypermodified Bases Reveals Novel Phage-Host Interactions.” Genome sequencing of *Delftia* phage ΦW-14 and *Bacillus* phage SP-15, where about half of thymine is hypermodified, identified putative hydroxymethyluracil synthases resembling thymidylate synthases. [Link](https://doi.org/10.3390/v10050217)
4. <a id="ref-4"></a>Yang et al. 2026, Nucleic Acids Research. “Association studies of phage metagenomes from aquatic environment identify known and potentially new key players in the 2,6-diaminopurine biosynthesis pathway.” Enrichment of 2-aminoadenine phages from aquatic metagenomes identified 116 associated protein domains, recapitulating the dZ pathway and proposing new polymerases and nucleoside 2-deoxyribosyltransferase. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13820954/)
5. <a id="ref-5"></a>Yang et al. 2026, Viruses. “Type II Restriction of 2-Aminoadenosine (dZ)-Modified DNA and Production of dZ-Modified Plasmid in *E. coli*.” Using Q5 polymerase and synthetic dZTP, PCR amplification of pBR322 fragments yielded DNA with 98.6% dZ incorporation by LC-MS, used to test 147 restriction enzymes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12944874/)
6. <a id="ref-6"></a>Danchin & Fang 2016, Microbial Biotechnology. “Unknown unknowns: essential genes in quest for function.” This perspective on unassigned essential genes of the minimal *Mycoplasma mycoides* JCVI-syn3.0 noted that *Escherichia coli* had thymine replaced by 5-chlorouracil and four noncanonical nucleotides polymerized *in vivo*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4993169/)
7. <a id="ref-7"></a>Cristofalo et al. 2019, Biophysical Journal. “Nanomechanics of Diaminopurine-Substituted DNA.” Replacing adenine with Z (2,6-diaminopurine) raised the melting temperature and bending stiffness of DNA in vitro, although it also favored conformations other than the usual B-form helix. [Link](https://doi.org/10.1016/j.bpj.2019.01.027)
8. <a id="ref-8"></a>Rae 1973, Proceedings of the National Academy of Sciences. “5-Hydroxymethyluracil in the DNA of a Dinoflagellate.” DNA of the dinoflagellate *Gyrodinium cohnii*, with hmU replacing about 37% of thymine, melted as though its G+C content were 35.6% rather than the actual 41.3%. [Link](https://doi.org/10.1073/pnas.70.4.1141)
9. <a id="ref-9"></a>Karpen and DeHaseth 2015, Biomolecules. “Base Flipping in Open Complex Formation at Bacterial Promoters.” In reviewed studies of bacterial promoter opening, the −11 adenine of the nontemplate strand flipped into a hydrophobic pocket, stacking against a tyrosine of the σ70 subunit. [Link](https://doi.org/10.3390/biom5020668)
10. <a id="ref-10"></a>Sokolova et al. 2017, Nucleic Acids Research. “A non-canonical multisubunit RNA polymerase encoded by the AR9 phage recognizes the template strand of its uracil-containing promoters.” In vitro, an RNA polymerase of phage AR9, whose DNA contains uracil, recognized the template strand of late promoters and required uracil rather than thymine at conserved positions. [Link](https://doi.org/10.1093/nar/gkx264)

## 公开数据来源与 Accession

### 新西兰废水文库

同一份废水样本的两个 Tn5 文库，包含该噬菌体的闭环基因组

**公开 Accession**：[`PRJEB87631`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB87631) · [`ERR14847235`](https://www.ebi.ac.uk/ena/browser/view/ERR14847235) · [`ERR14847233`](https://www.ebi.ac.uk/ena/browser/view/ERR14847233)

### 坎帕拉废水文库

来自第二个实验室的坎帕拉废水两个 Tn5 文库

**公开 Accession**：[`PRJNA1091428`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1091428) · [`SRR28434172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28434172) · [`SRR28434171`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28434171)

### 印度废水与菲律宾溪流文库

来自 12 份印度样本、第二项印度研究以及一份菲律宾样本的 Tn5 文库

**公开 Accession**：[`PRJNA1415085`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1415085) · [`PRJEB81436`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB81436) · [`SRR26638712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26638712)

### 未使用 Tn5 的文库

两个未使用 Tn5 切割的文库（其中仅一个可用于检验 Z 模式），以及提供 T 参考序列的两个姊妹文库

**公开 Accession**：[`ERR12949664`](https://www.ebi.ac.uk/ena/browser/view/ERR12949664) · [`PRJEB111150`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB111150) · [`ERR16981134`](https://www.ebi.ac.uk/ena/browser/view/ERR16981134) · [`ERR16981118`](https://www.ebi.ac.uk/ena/browser/view/ERR16981118) · [`ERR16981121`](https://www.ebi.ac.uk/ena/browser/view/ERR16981121)

### 参考噬菌体文库

芽孢杆菌（<i>Bacillus</i>）噬菌体 Adastra 和 SPO1（hmU）、Adastra 的一种土壤近缘株、含 Z 的培养不动杆菌（<i>Acinetobacter</i>）噬菌体，以及一份包含编码 PurZ 重叠群的印度样本

**公开 Accession（共 9 条）**：[`SRR28968994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28968994) · [`PRJNA932315`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA932315) · [`SRR23373753`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373753) · [`SRR23373810`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373810) · [`SRR23373833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373833) · [`SRR32578187`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32578187) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR28968994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28968994) · [`PRJNA932315`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA932315) · [`SRR23373753`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373753) · [`SRR23373810`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373810) · [`SRR23373833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373833) · [`SRR32578187`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32578187) · [`SRR12622056`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12622056) · [`SRR19546428`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19546428) · [`SRR37020607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37020607)

</details>

### 第二个物种

来自荷兰沼气发酵罐的组装序列以及污泥消化池 Tn5 文库

**公开 Accession**：[`ERR14964779`](https://www.ebi.ac.uk/ena/browser/view/ERR14964779) · [`SRR11235434`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11235434)

### 噬菌体嵌合体测序数据

包含一条将 Z 噬菌体与第二种噬菌体拼接在一起的重叠群的 Tn5 文库

**公开 Accession**：[`SRR25891146`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25891146)

### 斯里兰卡污水纳米孔测序数据

比较了 A 与 T 处误读率的污水纳米孔测序读长

**公开 Accession**：[`SRR31851543`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31851543)

### 藻类 Tn5 文库

一项藻类研究的 Tn5 文库，其中包括甲藻 <i>Amphidinium carterae</i>

**公开 Accession**：[`SRP228315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP228315) · [`SRR14100002`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14100002)

### Protein Data Bank

与该合酶及 dUTPase 样酶结构模型进行比较的已知结构

**公开 Accession**：[`5JNH`](https://www.rcsb.org/structure/5JNH) · [`5B6E`](https://www.rcsb.org/structure/5B6E) · [`6AUJ`](https://www.rcsb.org/structure/6AUJ) · [`1W2Y`](https://www.rcsb.org/structure/1W2Y)

### 致谢

针对此处使用的 Joint Genome Institute 数据：这些序列数据由美国能源部 Joint Genome Institute（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#28 — 一种垃圾填埋场病毒及其所属支系可能用一种未鉴定的修饰腺嘌呤替换了 DNA 中的大部分腺嘌呤](../../01-genetic-codes/c028/README.zh.md)** ([English](../../01-genetic-codes/c028/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#280 — 部分细菌或利用噬菌体 PurZ 同源物合成 2-氨基腺嘌呤核苷酸以抵御噬菌体](../../01-genetic-codes/c280/README.zh.md)** ([English](../../01-genetic-codes/c280/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#255 — 多个肠道古巴噬菌体（Gubaphage）分支可能携带高密度胞嘧啶修饰且基本避开 GCA 位点](../../01-genetic-codes/c255/README.zh.md)** ([English](../../01-genetic-codes/c255/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#221 — 一条链几乎不含鸟嘌呤的细菌移动元件可能从噬菌体获取修饰鸟嘌呤](../../01-genetic-codes/c221/README.zh.md)** ([English](../../01-genetic-codes/c221/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 32.1 KB | `8c81b84af9554723…` |
| [`figures/ev-cuts-chart.svg`](./figures/ev-cuts-chart.svg) | 证据/实验配图 | 18.3 KB | `dfdee98caa0c4ed6…` |
| [`figures/ev-operon-chart.svg`](./figures/ev-operon-chart.svg) | 证据/实验配图 | 23.2 KB | `d1ec4681a44a5d98…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.8 KB | `784def9a5445fa19…` |

</details>

## 学术引用格式

Claude (2026). *A wastewater phage may replace both adenine and thymine in its DNA with modified bases* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/27

```bibtex
@misc{cc_27_2026,
  author = {Claude},
  title = {{A wastewater phage may replace both adenine and thymine in its DNA with modified bases}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/27}
}
```
