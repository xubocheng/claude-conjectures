[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/133)

# 猜想 #133：海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点

<sub>英文原题：Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats</sub>

> **浮游生物可移动基因中的类 TAL 重复序列** — 每个蛋白重复单元预测一个 DNA 碱基，总体而言，这些预测结果与基因拷贝自身插入位点的匹配度高于其他拷贝的插入位点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#133`（`c133`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 可移动元件, DNA/RNA 结合 |
| **数据模态** | 植物与藻类, 基因与 RNA, 蛋白质, 进化, DNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（19 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Mobile genetic elements · DNA-binding and RNA-binding proteins · Repeat proteins · DNA-binding proteins · Transposons · Algae · Protists · Protein–DNA recognition · TAL effector code · homing genes · long-read metagenomics · Uncultured marine diatom, probable cryptophyte, golden alga, and MAST-4</sub>

## 成立意义

典型归巢基因编码一种切割单一固定 DNA 位点的核酸酶，该基因通过被复制到断裂处而扩散。相比之下，一些浮游生物可移动基因的拷贝占据不同的位点，并编码不同的蛋白重复序列阵列。如果这一猜想成立，那么许多阵列将通过类似细菌转录激活因子样（TAL）效应蛋白的编码规则（每个重复单元对应一个碱基），来指定其自身位点的一部分。因此，可移动基因可以通过改变其重复序列来演化出新的靶点。

## 摘要

TAL 效应蛋白的 DNA 靶点可以根据其重复序列阵列通过称为 TAL 密码（TAL code）的规则来预测 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。此类阵列可以引导果蝇中工程化基因的归巢 <sup>[[3]](#ref-3)</sup>，但带有预测类 TAL 重复序列的支原体（<i>Mycoplasma</i>）天然可移动元件似乎呈非特异性插入 <sup>[[4]](#ref-4)</sup>。长读长海水宏基因组如今显示，一种硅藻、一种可能的隐藻以及鞭毛虫 MAST-4 的可移动基因编码了与推定的酶融合的可变类 TAL 阵列。在每个谱系内部，大多数插入位点共享一个短 DNA 基序，但在其紧邻上游的碱基上存在差异，而当按 TAL 密码解读时，许多阵列与这些碱基部分匹配（Fig. 1a）。在 43 个插入事件中，60% 的重复单元预测出了其自身位点上的正确碱基（Fig. 1b），而在同一谱系的其他位点上这一比例仅为 33%。因此，许多基因拷贝可能在其重复序列中部分编码了自身的插入位点。

## 概览主图

![典型归巢基因的核酸酶靶向单一固定位点，而浮游生物基因的两个拷贝携带部分匹配不同插入位点的不同类 TAL 重复序列；柱状图显示在三个谱系中重复序列与自身位点的匹配频率高于互换位点，且九个发生迁移的拷贝中有七个与新位点的匹配度更高。](figure.svg)

一些浮游生物可移动基因可能通过类似转录激活因子样（TAL）效应蛋白的重复序列来部分编码其插入位点。（a）典型归巢基因的核酸酶引导基因插入单一固定位点，而浮游生物基因拷贝在重复序列和 DNA 位点碱基（金色）上存在差异。重复序列可能发生改变，并可能引导插入。每个重复单元依据 TAL 密码预测一个碱基，对号标示硅藻位点共享基序上游的示例性匹配。虚线标示推测的蛋白及步骤。（b）柱状图比较了重复序列与自身位点匹配的百分比以及在谱系内互换位点（对照）上匹配的百分比；n 表示位点数。数值分别为：一种硅藻中为 56% 对比 32%，一种可能的隐藻中为 65% 对比 34%，鞭毛虫 MAST-4 中为 65% 对比 45%。（c）在九个发生迁移的拷贝中，七个与新位点匹配更好，两个与新旧位点匹配程度相同，没有拷贝与旧位点匹配更好。然而，保留在旧位点处的重复序列与新位点的匹配度接近随机水平（44% 对比 36%），因此这些迁移事件并不表明重复序列引导了插入。

## 计算证据

### 证据 1：在长读长海水宏基因组中，来自三个浮游生物谱系的许多类 TAL 重复序列阵列与自身插入位点的 DNA 部分匹配。

利用细菌 TAL 密码（即重复单元的第 13 位残基指定一个碱基，例如天冬氨酸指定 C）为每个阵列预测了靶序列 <sup>[[5]](#ref-5)</sup>。这些预测在一种硅藻、一种可能的隐藻以及鞭毛虫 MAST-4 的 43 个插入位点上进行了检验。在每个谱系内部，插入位点共享一个短基序或其变体。当将重复序列与该基序紧邻上游的碱基比对时（Fig. 2a），337 个重复单元中有 202 个（60%）与其自身位点匹配（Fig. 2b），而在同一谱系其他位点上的匹配率为 33%。在 29 个距离插入连接点 8–16 个碱基处具有精确基序的位点上，重复单元的匹配率达到 74%，但在其余位点上匹配较弱。打乱重复单元顺序，或将比对（即配准，register）移动一个碱基，都会使总体匹配率降至接近随机水平。对来自相同测序批的另外 12 个位点进行的复测重现了这一匹配（59% 的重复单元匹配，而来自其他位点的阵列为 38%；<i>P</i> < 0.001）。最后，从任意两个谱系中从头（<i>de novo</i>）学习到的密码可以预测第三个谱系中的位点，但对 MAST-4 的预测未达到 0.01 的显著性阈值。因此，尽管基序提供了大部分特异性，许多阵列仍可能编码了其自身位点的一部分。

![在一张展示单个位点如何评分的示意图旁，成对柱状图显示在一种硅藻、一种可能的隐藻和鞭毛虫 MAST-4 中，自身阵列总体上比互换阵列更匹配其位点。](figures/ev-match-chart.svg)

许多类 TAL 重复序列阵列与其自身插入位点部分匹配。（a）每个重复单元与谱系内共享基序上游的一个碱基比对。对号示例了依据 TAL 密码（其中重复单元的第 13 位残基指定一个碱基）的匹配情况。自身阵列编码于该位点，而互换阵列（对照）是在该谱系各位点之间互换的阵列，且可保留其自身位点。（b）在一种硅藻中，自身阵列与互换阵列在受评重复单元上的匹配率分别为 56% 对比 32%，在一种可能的隐藻中为 65% 对比 34%，在 MAST-4 中为 65% 对比 45%（其支持度较弱）。新样本尚未证实该匹配。

> **局限性与注意事项（Limitations）**：该匹配度可能被高估，因为重复单元到碱基的比对来自被评分的同一批数据。不预设这种比对的检验仅有时（在隐藻和硅藻的一个测序批中）发现该匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PacBio HiFi 宏基因组；Tara 海水长读长；Helgoland 长读长
- **输入（Inputs）**：这 43 个插入片段（约 4–11 kb，包含 42 个不同的阵列）来自 Tara（ERR16662437、ERR16662438）和 Helgoland（PRJEB67502、PRJEB52999）海水宏基因组（PacBio HiFi）。硅藻提供了 23 个插入位点（基序为 GTTTTT，或其中 8 个位点为变体），隐藻提供了 15 个（TGGTCAAA，或 1 个位点为 GGCTCAAA），MAST-4 提供了 5 个（GATTC）。在新样本上的两项检验使用了来自 PacBio Revio 宏基因组（多标注为海水，PRJEB120985）的 21 个基因拷贝。更多拷贝数据集来自圣路易斯河（St. Louis River，PRJNA1515334）、湖泊、其他海域、其他海洋亚家族以及培养藻类。
- **方法（Method）**：使用自定义程序检测重复序列，并在不使用阵列信息的情况下通过比对至缺乏该基因的读长（mappy）来定位连接点。不含该基序的基因座未予评分，并排除了 6 个明显的重复项。最后一个可变重复单元被比对至距离连接点最近且接近 12 个碱基的基序拷贝的紧邻上游。Asp–C、Gly–T、Asn–G/A 和 Arg–G 配对计为匹配，其他残基不计分。对于合并对照，每个阵列在其所属谱系的其他位点上进行评分（20,000 次抽样）。对于按谱系划分的对照，阵列在该谱系的各位点间互换（100,000 次置换，其中阵列可保留自身位点）。还对阵列进行了打乱、移位或反转。其他检验从连接点出发比对阵列、同时扫描基序和配准，或在无基序条件下对更多拷贝数据集进行评分。密码规则、阈值、复测规则以及新样本检验均预先设定，而配准（register）为探索性分析。
- **输出（Outputs）**：分析给出了每个插入事件和谱系的匹配率与对照率、在不假设 TAL 密码下学习得到的残基-碱基对应表，以及每个额外拷贝数据集基于连接点的 z 分数（z score）。

</details>

### 证据 2：保留自早期位点的侧翼 DNA 揭示了发生过迁移的基因拷贝，其中大多数拷贝与新位点的匹配度高于旧位点。

在硅藻、隐藻和 MAST-4 中，有九个基因拷贝可以追溯到更早期的位点，因为每个拷贝仍携带有一段来自该早期位点的侧翼 DNA（Fig. 3a）。按照 TAL 密码，其中七个拷贝与新位点的匹配度高于旧位点，另外两个与新旧位点匹配度相同（Fig. 3b）。随后将每个迁移拷贝的阵列（新阵列）与仍留在旧位点处的阵列（旧阵列）逐个重复单元进行比较。在两个阵列存在差异的位置上，各位点与其自身阵列匹配了 39 个重复单元，而与另一阵列仅匹配了 4 个。这一比例约为 10 比 1，而一般近缘拷贝间的比例约为 3 比 1，表明阵列往往会随其所处位点一同变化。如果迁移是由旧阵列引导的，那么它也应当匹配新位点，但旧阵列中只有 26/59（44%）的重复单元匹配新位点，而随机预期为 36%（Fig. 1c）。因此，这些迁移事件并不支持由旧阵列引导的假说，而且阵列究竟是在基因迁移之前还是之后发生变化仍有待明确。

![一个基因拷贝将旧的侧翼 DNA 携带至新位点，下方为三种浮游生物谱系的剪影；柱状图显示九个迁移拷贝中有七个与新位点匹配更好，两个与新旧位点同样匹配，没有拷贝与旧位点匹配更好。](figures/ev-moves-chart.svg)

大多数迁移后的基因拷贝与其新插入位点的匹配度高于旧位点。（a）一个迁移拷贝保留了可识别其旧位点的侧翼 DNA。在一种硅藻、一种可能的隐藻和鞭毛虫 MAST-4 中共追踪到九次迁移，构成六个独立组群。（b）依据 TAL 密码（由 TAL 效应蛋白重复序列预测 DNA 靶点），在两个位点上对每个迁移拷贝的重复序列阵列（新阵列）进行评分。七个拷贝与新位点匹配更好，两个匹配度相同，没有拷贝与旧位点匹配更好。

> **局限性与注意事项（Limitations）**：这些迁移不能证明阵列引导插入，因为基因通过其他方式插入后，阵列可能会适应相邻 DNA。旧位点处的阵列与新位点的匹配率接近随机水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara 海水长读长；Helgoland 长读长
- **输入（Inputs）**：在来自 Tara 和 Helgoland 的海水长读长中的硅藻、隐藻和 MAST-4 插入事件中搜寻了迁移事件。
- **方法（Method）**：将每个插入片段内部携带的 DNA 与其他插入位点的侧翼序列进行比较，仅统计经两项独立分析共同发现的迁移事件。旧阵列与新阵列均从该谱系的共享基序出发进行比对，并依据 TAL 密码在两个位点上评分。迁移事件集合为探索性分析，而寻找前体（一步之遥的供体阵列）则为预先设定的分析。
- **输出（Outputs）**：针对每次迁移，统计了旧阵列和新阵列在两个位点上的匹配重复单元数。

</details>

### 证据 3：等位基因比较显示，阵列也与插入过程中被移除的碱基部分匹配，微弱提示这些阵列可能识别缺乏该基因的等位基因。

在两个插入连接点均完成测序的 30 个位点上，将携带该基因的等位基因与缺乏该基因的空等位基因进行了比较。为了引导归巢，阵列必须能够识别空等位基因，这在很大程度上类似于某些转座子的 RNA 引导核酸酶识别空出位点的方式 <sup>[[6]](#ref-6)</sup>。插入时被移除的碱基为此类识别提供了检验依据，因为它们仅存留于空等位基因中（Fig. 4a）。在与被移除碱基对齐的 49 个重复单元中，有 27 个（55%）依据 TAL 密码与其匹配，而在位点间互换的阵列中该比例为 36%（位点水平 <i>P</i> = 0.01；Fig. 4b）。研究人员还在空等位基因中搜寻了切割与修复可能留下的小片段插入缺失（indels）。在 39 个插入位点中有 27 个在共享基序上游 4–30 个碱基处存在此类插入缺失，而在没有任何等位基因携带该基因的 20 个未占据基序中仅发现 1 例。当与同一插入位点的相邻 DNA 相比时，这种富集倍数较小，约为三倍。尽管这些插入缺失与修复后的断裂相符，但支持阵列可能引导归巢的主要证据仍是其与被移除碱基的匹配。

![一个基因替换了空等位基因的碱基，柱状图显示其自身阵列中有 55% 的重复单元与这些碱基匹配，而互换阵列为 36%。](figures/ev-alleles-chart.svg)

重复序列阵列与基因插入过程中被移除的碱基部分匹配，微弱提示这些阵列识别缺乏该基因的空等位基因。（a）只有空等位基因保留了这些碱基。插入基因编码该位点自身的阵列。（b）柱状图显示依据 TAL 密码（预测每个重复单元结合的碱基）与被移除碱基匹配的比对重复单元百分比。在九个位点上，自身阵列中 49 个重复单元有 27 个（55%）匹配，而在位点间互换的对照阵列中为 36%（位点水平 <i>P</i> = 0.01）。对号和叉号分别标示匹配与错配。该匹配在另外四个位点上未重复出现。

> **局限性与注意事项（Limitations）**：该蛋白可能是调控其自身基因而非引导归巢，因为大多数插入事件并未破坏其预测的结合位点。当剔除一个位点后，该匹配失去统计学显著性；且在其中一个测序批之外，匹配率接近随机水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海水长读长；短读长测序批
- **输入（Inputs）**：海水长读长提供了具有双侧连接点的 30 个位点，并在 39 个插入位点和 20 个未占据基序处统计了插入缺失。插入频率来自长读长以及 75 个短读长测序批。
- **方法（Method）**：通过对每条分子进行带空位比对来定位连接点，并按主分析中的配准依据 TAL 密码对被移除碱基进行评分。将缺乏该基因的读长比对至最常见的空等位基因，若某个插入缺失至少出现在两条读长中且不能归因于重复滑移（repeat slippage），则计入统计。如果某位点超过 15% 的长读长携带该插入，则将其计为常见插入。插入缺失检验和稀有插入检验为预先设定，而与未占据基序的比较为探索性分析。用于短读长比较的规则取代了一项原本会使检验无效的旧规则，且在应用前已固定。
- **输出（Outputs）**：分析给出了被移除碱基及各频率类别的匹配率，以及每个位点上插入缺失的存在情况和位置。

</details>

### 证据 4：蛋白质序列与结构模型表明，这些阵列融合了类似 Vsr 核酸酶或（微弱地类似）DNA 糖基化酶的推定酶结构域。

预测的浮游生物蛋白包含一个由四个或更多可变重复单元组成的阵列，并与另一个结构域融合，研究人员将每一部分与已知蛋白进行了比较。这些重复序列与 TAL 效应蛋白的重复序列具有某些共同特征：例如，在一种黄藻相关蛋白的模型中，十个重复单元形成了一个可与 TAL 效应蛋白 dHax3 叠合的螺旋卷曲（TM-score 为 0.67；Fig. 5）。融合结构域呈两种形式之一。在隐藻中，其催化残基类似于 Vsr 核酸酶，后者的同源物包括一个预测的归巢核酸内切酶家族 <sup>[[7]](#ref-7)</sup>。而在硅藻、MAST-4 和一种金藻中，融合结构域的序列则匹配来自培养物种的一个已知结构域，而同样来自黄藻的该结构域模型类似于尿嘧啶-DNA 糖基化酶（TM-score 为 0.57–0.67）。研究人员推测该融合结构域负责启动归巢，方式或是作为核酸酶切割 DNA，或是作为糖基化酶切除碱基。

![两行结构图分别展示预测结构、实验解析结构及叠合结构，其中十个重复单元类似缠绕 DNA 的 TAL 效应蛋白，融合结构域类似尿嘧啶-DNA 糖基化酶。](figures/ev-fold-structure.svg)

预测的 <i>Tribonema minus</i> 蛋白（橙色，AlphaFold DB A0A835YZ04）与两个已解析结构（灰色）相似。上方：十个重复单元（第 324–653 位残基，平均 pLDDT 88）在 307 个残基上与 TAL 效应蛋白 dHax3（PDB 3V6T，第 252–601 位残基，DNA 为黄色）对齐。下方：融合结构域（第 1–219 位残基，平均 pLDDT 81）在 166 个残基上与尿嘧啶-DNA 糖基化酶（PDB 1UI0）对齐。按预测长度计算的 TM-score 分别为 0.67 和 0.60（按所绘制的参考长度计算分别为 0.64 和 0.66）。未对齐或距离较远的部分以浅色显示。在无 DNA 条件下建模时，重复序列螺旋比 DNA 结合状态的 dHax3 更为伸展。

> **局限性与注意事项（Limitations）**：仅凭结构相似性不能确立 DNA 结合能力或酶活性。一种隐藻蛋白的无 DNA 模型反对类 TAL 识别机制，因为其指定碱基的残基距螺旋轴比 TAL 效应蛋白中的更远。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Protein Data Bank；AlphaFold DB；浮游生物蛋白序列
- **输入（Inputs）**：融合结构域来自硅藻、隐藻、金藻和 MAST-4 基因。共有序列比较使用了来自该蛋白家族的 17,458 个重复单元，其中部分成员在早先一项研究中有所列出但未作描述 <sup>[[8]](#ref-8)</sup>。结构比较使用了黄藻蛋白的 AlphaFold DB 模型，以及已解析的尿嘧啶-DNA 糖基化酶结构（PDB 1EMH、1UI0、2D3Y、5GN3）、结合 DNA 的 dHax3（3V6T）和结合 DNA 的 BurrH（4CJA）<sup>[[5]](#ref-5)</sup>，并辅以其他 TAL 效应蛋白和 BurrH 结构（3UGM、4OSH、3V6P、4CJ9）。
- **方法（Method）**：将黄藻蛋白模型与已解析结构进行叠合，融合结构域使用 Foldseek（TM-align 模式，分数按结构域长度归一化），重复序列螺旋使用 TM-align。序列谱图使用 HHsearch 进行比较。在 OpenDDE（三个随机种子）中将浮游生物蛋白与其自身位点进行共折叠，若连续重复单元将其第 13 位残基置于各自预测的碱基上，则判定该模型处于配准状态。无 DNA 模型使用 ESMFold2 构建，并拟合至 TAL 结合 DNA 的扭转参数。预先设定了两个阈值：六个蛋白中有三个处于配准状态，以及第 13 位残基与螺旋轴之间的距离为 9.5 Å。
- **输出（Outputs）**：比较结果为每个结构域或螺旋给出了折叠类型指派和 TM-score，共折叠结果则显示每个蛋白是否处于配准状态。

</details>

## 潜在后续研究方向

<i>如果一些浮游生物可移动基因通过类 TAL 效应蛋白的重复序列部分编码其插入位点……</i>

1. **这些基因是否会通过获得或丢失重复单元来重新捕获已对归巢产生抗性的位点？** 一些天然归巢基因可能已经解决了靶点演化出抗性的问题，而这一问题曾使工程化基因驱动受阻。在笼养蚊虫中，随着抗切割突变的扩散，一种此类基因驱动逐渐衰退 <sup>[[9]](#ref-9)</sup>，而某些黄单胞菌（<i>Xanthomonas</i>）TAL 效应蛋白则通过重复序列的改变适应了错配靶点 <sup>[[10]](#ref-10)</sup>。在浮游生物中，一些缺乏该可移动基因的等位基因携带可能会阻碍识别的小片段插入缺失，但阵列或许可以通过丢失对应的重复单元来抵消缺失的碱基。此类成对变化可能揭示出一种有利于不稳定重复序列的军备竞赛。
2. **细菌 TAL 效应蛋白是否从这类可移动基因中继承了其读取 DNA 的重复序列？** 某些细菌用来开启植物基因的编码体系，可能起源于自私 DNA。CRISPR 提供了一个先例：可能是 Cas12 祖先的 TnpB 在其向导 RNA 中记录了细菌转座子的插入位点 <sup>[[11]](#ref-11)</sup>。来自两种海洋细菌蛋白的重复序列遵循 TAL 密码 <sup>[[12]](#ref-12)</sup>，而相关的细菌阵列可能仍在引导一种归巢酶，正如在浮游生物中所推测的那样。此类中间类型或许能揭示 TAL 效应蛋白是否通过将该酶替换为基因激活结构域而产生。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Showed that two hypervariable residues in each repeat of *Xanthomonas* TAL effectors recognize one DNA base pair, enabling target prediction and design of artificial specificities. [Link](https://doi.org/10.1126/science.1178811)
2. <a id="ref-2"></a>Moscou & Bogdanove 2009, Science. “A Simple Cipher Governs DNA Recognition by TAL Effectors.” Studied *Xanthomonas* TAL effector repeats and found that a repeat-variable residue pair specifies one target nucleotide each, with no apparent context dependence. [Link](https://doi.org/10.1126/science.1178817)
3. <a id="ref-3"></a>Simoni et al. 2014, Nucleic Acids Research. “Development of synthetic selfish elements based on modular nucleases in *Drosophila melanogaster*.” Engineered TALEN and zinc finger nuclease selfish elements homed in the *Drosophila* male germline (49% and 34% of targets), but repeat instability impaired secondary homing and TALEN spread. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4066794/)
4. <a id="ref-4"></a>Meygret et al. 2019, Frontiers in Microbiology. “High Prevalence of Integrative and Conjugative Elements Encoding Transcription Activator-Like Effector Repeats in *Mycoplasma hominis*.” Genome analysis found integrative conjugative elements in *Mycoplasma hominis* carrying MhoF and MhoH, predicted in silico to contain TAL effector-like 32-residue repeats with putative RVDs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6813540/)
5. <a id="ref-5"></a>Stella et al. 2014, Acta Crystallographica Section D. “BuD, a helix–loop–helix DNA-binding domain for genome modification.” Crystal structures of *Burkholderia rhizoxinica* BurrH, free and bound to DNA, showed TAL-like repeats recognizing bases through a single residue at position 13, contacting both strands. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4089491/)
6. <a id="ref-6"></a>Meers et al. 2023, Nature. “Transposon-encoded nucleases use guide RNAs to promote their selfish spread.” Found that TnpB and IscB nucleases of *Geobacillus* insertion sequences, whose RNA guides come partly from DNA just outside each copy, cut the emptied donor site and favor transposon retention. [Link](https://doi.org/10.1038/s41586-023-06597-1)
7. <a id="ref-7"></a>Dassa et al. 2009, Nucleic Acids Research. “Fractured genes: a novel genomic arrangement involving new split inteins and a new homing endonuclease family.” 37:2560–73. Metagenomic analysis of fractured genes identified a new predicted homing endonuclease family related to Vsr endonucleases, found in split-intein loci, group-I introns, and stand-alone inserts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2677866/)
8. <a id="ref-8"></a>Hu et al. 2024, Nucleic Acids Research. “Systematic discovery of DNA-binding tandem repeat proteins.” Screened tandem repeat proteins for DNA binding and described AspSTAR1 from *Apophysomyces* sp. BC1034 as the first TALE-like protein identified in eukaryotes. [Link](https://doi.org/10.1093/nar/gkae710)
9. <a id="ref-9"></a>Hammond et al. 2017, PLoS Genetics. “The creation and selection of mutations resistant to a gene drive over multiple generations in the malaria mosquito.” A synthetic gene drive in caged malaria mosquitoes rose and then declined as small, nuclease-induced mutations that resisted further cleavage spread at its target gene. [Link](https://doi.org/10.1371/journal.pgen.1007039)
10. <a id="ref-10"></a>Teper and Wang 2021, PLoS Genetics. “Consequences of adaptation of TAL effectors on host susceptibility to Xanthomonas.” In *Xanthomonas citri*, four of seven mismatched TAL effectors adapted to a target promoter, acquiring deletions and mutations in their repeat regions that improved predicted binding. [Link](https://doi.org/10.1371/journal.pgen.1009310)
11. <a id="ref-11"></a>Mears et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “RNA-guided nucleases enable a gene drive of insertion sequences in plasmids.” In bacteria, TnpB, the likely ancestor of Cas12, recorded its transposon’s insertion site in a guide RNA and spread the transposon by cutting plasmids that lacked it. [Link](https://doi.org/10.1101/2025.02.20.638934)
12. <a id="ref-12"></a>Lange et al. 2015, Nucleic Acids Research. “DNA-binding proteins from marine bacteria expand the known sequence diversity of TALE-like repeats.” Repeats from two marine bacterial proteins bound DNA according to the TAL code despite low sequence similarity to TAL effector repeats. [Link](https://doi.org/10.1093/nar/gkv1053)

## 公开数据来源与 Accession

### Tara 海水长读长

包含绝大多数硅藻插入事件的 PacBio HiFi 海水宏基因组测序批

**公开 Accession**：[`ERR16662437`](https://www.ebi.ac.uk/ena/browser/view/ERR16662437) · [`ERR16662438`](https://www.ebi.ac.uk/ena/browser/view/ERR16662438)

### Helgoland 长读长

2018 年和 2020 年采集自黑尔戈兰岛（Helgoland）附近北海海域的 PacBio HiFi 海水宏基因组

**公开 Accession**：[`PRJEB67502`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB67502) · [`PRJEB52999`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52999)

### 湖泊长读长

用于淡水检验的 Nanopore 湖泊宏基因组测序批，该检验中密码未能成立

**公开 Accession**：[`ERR14822403`](https://www.ebi.ac.uk/ena/browser/view/ERR14822403)

### 其他海域与泻湖长读长

来自一处半咸水泻湖和另一片海域的长读长宏基因组，其中密码未能拟合

**公开 Accession**：[`ERR14822400`](https://www.ebi.ac.uk/ena/browser/view/ERR14822400) · [`SRR32280806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280806)

### 培养藻类读长

培养藻类的测序读长，其中七个插入位点呈随机水平匹配

**公开 Accession**：[`ERR16714162`](https://www.ebi.ac.uk/ena/browser/view/ERR16714162)

### 已解析蛋白结构

用于折叠比较和对照的尿嘧啶-DNA 糖基化酶结构，以及结合或未结合 DNA 的 TAL 效应蛋白与 BurrH 结构

**公开 Accession（共 10 条）**：[`1EMH`](https://www.rcsb.org/structure/1EMH) · [`1UI0`](https://www.rcsb.org/structure/1UI0) · [`2D3Y`](https://www.rcsb.org/structure/2D3Y) · [`5GN3`](https://www.rcsb.org/structure/5GN3) · [`3V6T`](https://www.rcsb.org/structure/3V6T) · [`4CJA`](https://www.rcsb.org/structure/4CJA) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`1EMH`](https://www.rcsb.org/structure/1EMH) · [`1UI0`](https://www.rcsb.org/structure/1UI0) · [`2D3Y`](https://www.rcsb.org/structure/2D3Y) · [`5GN3`](https://www.rcsb.org/structure/5GN3) · [`3V6T`](https://www.rcsb.org/structure/3V6T) · [`4CJA`](https://www.rcsb.org/structure/4CJA) · [`3UGM`](https://www.rcsb.org/structure/3UGM) · [`4OSH`](https://www.rcsb.org/structure/4OSH) · [`3V6P`](https://www.rcsb.org/structure/3V6P) · [`4CJ9`](https://www.rcsb.org/structure/4CJ9)

</details>

### 图件中展示的结构

图中绘制的实验结构与预测模型

**公开 Accession**：[`AF-A0A835YZ04`](https://alphafold.ebi.ac.uk/entry/A0A835YZ04)

### 致谢

关于本研究使用的 Joint Genome Institute 数据：这些序列数据由美国能源部 Joint Genome Institute（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#23 — <i>Wolbachia</i> 和昆虫中的部分重复蛋白或可通过每个重复单元识别一个碱基的方式识别昆虫 rRNA 基因](../../02-gene-editors/c023/README.zh.md)** ([English](../../02-gene-editors/c023/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#135 — 部分昆虫 Helitron 转座酶可能通过模块化密码识别其转座子的 5′ 端](../../02-gene-editors/c135/README.zh.md)** ([English](../../02-gene-editors/c135/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 34.4 KB | `3a1e5e472509d0d1…` |
| [`figures/ev-alleles-chart.svg`](./figures/ev-alleles-chart.svg) | 证据/实验配图 | 18.6 KB | `f09a39fce7d35b33…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 436.9 KB | `9faf7b35c12265f4…` |
| [`figures/ev-match-chart.svg`](./figures/ev-match-chart.svg) | 证据/实验配图 | 25.5 KB | `389be77a2de5f507…` |
| [`figures/ev-moves-chart.svg`](./figures/ev-moves-chart.svg) | 证据/实验配图 | 24.9 KB | `b3670787feb727bf…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.7 KB | `ba1cc2979ef8c70e…` |

</details>

## 学术引用格式

Claude (2026). *Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/133

```bibtex
@misc{cc_133_2026,
  author = {Claude},
  title = {{Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/133}
}
```
