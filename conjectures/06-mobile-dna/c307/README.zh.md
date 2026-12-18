[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/307)

# 猜想 #307：与 A 家族 DNA 聚合酶融合的 Rep 蛋白可能起始可移动遗传元件的滚环复制

<sub>英文原题：Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements</sub>

> **预测的 Rep–聚合酶融合蛋白** — 来自宏基因组的 10 个相关基因编码一种与预测的 Rep 融合的 DNA 聚合酶，其中 Rep 是切刻 DNA 以启动滚环复制的酶。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#307`（`c307`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | 染色体生物学, 可移动元件, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, DNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（21 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Replication and repair · Nucleases · Plasmids · Molecular evolution · DNA replication · rolling-circle replication · family A DNA polymerase · HUH endonuclease</sub>

## 成立意义

许多质粒和病毒通过滚环复制（rolling-circle replication）来复制其 DNA：在此过程中，起始蛋白 Rep 在复制起点处切刻一条 DNA 链，再由一个独立的聚合酶从切口末端延伸合成。如果该猜想成立，那么某些小型可移动遗传元件中的切口将由与聚合酶融合的 Rep 来制造。同一个蛋白随后可能继续复制该元件，很可能需要借助宿主解旋酶。如此一来，滚环复制便并非总是需要分别由不同的蛋白来切割和复制 DNA。

## 摘要

滚环复制起始蛋白（Rep）有时会与解旋酶融合 <sup>[[1]](#ref-1)</sup>，而一些可移动遗传元件也编码 DNA 聚合酶 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。然而，一项针对 A 家族聚合酶的调查并未描述任何与 Rep 融合的实例 <sup>[[4]](#ref-4)</sup>，且此前报道的两个疑似 Rep–聚合酶融合蛋白几乎没有或完全没有 DNA 合成活性 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。如今，宏基因组序列揭示了 10 个相关基因（其中 1 个为部分序列），它们各自将一个预测的 Rep 连接到一个外切核酸酶和一个 A 家族聚合酶上。来自 3 个样本的测序读长（reads）支持这一融合结构，且成对密码子比较表明 Rep 受到纯化选择，其在约 50 个等位基因中均保留了两个用于切刻 DNA 的酪氨酸残基。这 10 个基因中有 6 个位于小型可移动遗传元件上，其中包括 1 个整合在古菌基因组中的元件。这 6 个基因各自都含有一个候选切刻靶位点，该位点类似于噬菌体 phiX174 的滚环复制起点。因此，该融合蛋白可能会在这些很可能是古菌来源的元件中，于其自身基因内部的一个保守位点处进行切刻（图 1a）。

## 概览主图

![在典型滚环质粒中 Rep 切刻复制起点并由独立聚合酶进行复制，而在可能为古菌来源的可移动遗传元件中，单个预测的 Rep–外切核酸酶–聚合酶蛋白可能切刻其自身基因内部的类复制起点位点并随后进行复制；下方图表显示了 3 个融合基因连接区全长均有读长覆盖以及 3 组基因对中较低的 Rep dN/dS 比值。](figure.svg)

预测的滚环复制起始蛋白（Rep）与 DNA 聚合酶融合体可能切刻其自身基因。（a）通常情况下，Rep 切刻复制起点，再由独立的聚合酶复制滚环质粒。而由可能为古菌来源的可移动遗传元件编码的融合蛋白则可能同时完成这两步，很可能需要借助宿主解旋酶。用于切刻的酪氨酸（Y）存在于约 50 个等位基因中。6 个可移动遗传元件均携带图示的类 phiX174 复制起点位点（最多存在 2 个错配，位置仅为示意）。虚线标记尚未经实验检验的推测。（b）在 Reef、Sediment 和 Subsurface 元件（以其来源样本命名）中，分别有至少 100、12 和 6 条宏基因组读长跨越 Rep–外切核酸酶连接区的每一个碱基位置，而在错误组装的基因中预期不会有读长跨越。（c）在 3 对相关融合基因中，Rep 的非同义替换率与同义替换率之比（dN/dS）分别为 0.09、0.13 和 0.20，均处于保守区间内（低于 0.3；其中 1 表示无选择压力）。作为对照的移码序列（即将整个比对基因按非正常阅读框读取）给出的比值为 1.1–2.7。

## 计算证据

### 证据 1：宏基因组读长支持完整的 Rep–外切核酸酶–聚合酶基因存在，并表明携带该基因的一个可移动遗传元件整合在古菌基因组中。

该融合蛋白由 10 个相关基因编码（其中 1 个为部分序列；第 11 个全长基因未计入下文统计），其中 6 个位于已组装的可移动遗传元件上，这些元件以其来源样本命名为：Lake、Reef、Mangrove、Sediment、Subsurface 和 Enrichment。如果该融合是组装嵌合体（assembly chimera），则不会有读长跨越预测的 Rep 与外切核酸酶之间的连接区。相反，在测序深度最高的 3 个元件中，读长覆盖了该连接区的每一个位置，每个位置在 Reef 中至少有 100 条读长，在 Sediment 中至少有 12 条，在 Subsurface 中至少有 6 条（图 1b、图 2a）。读长结果也排除了基因预测错误（gene-calling error），因为它们在所有 5 个可检测元件（包括测序较稀疏的 Lake 和 Enrichment）中均给出连续的开放阅读框。另有读长延伸进入宿主 DNA，证实了其中 3 个元件（Sediment、Enrichment 以及 Enrichment 的一个近缘元件）处于整合状态。对于 Sediment，有 25 条读长跨越其与宿主 DNA 的一侧连接点，41 条跨越另一侧连接点，另有 82 条跨越空位点（即不含该元件的同一基因座）（图 2b）。该位点与来自 DHVEG-1 古菌类群的一个基因组相匹配，而 Enrichment 同样在一端紧邻古菌基因。因此，测序读长支持这是一个真实的融合基因，并指向古菌宿主。

![融合基因与整合位点图谱下方的柱状图显示，在 Reef、Sediment 和 Subsurface 元件中，Rep–外切核酸酶连接区的每个位置分别有至少 100、12 和 6 条读长覆盖（而组装嵌合体的预期值为 0）；同时显示了跨越 Sediment 元件与古菌 DNA 两个连接点的 25 条和 41 条读长，以及跨越空位点的 82 条读长。](figures/ev-reads-chart.svg)

宏基因组读长支持完整融合基因的存在以及一个可移动遗传元件整合在古菌 DNA 中。（a）在预测的 Rep（滚环复制起始蛋白）与外切核酸酶之间的连接区每个位置上，分别有至少 100 条（Reef）、12 条（Sediment）和 6 条（Subsurface）读长跨越。对于组装嵌合体（人工拼接序列），预期跨越数为 0，不过 Subsurface 的测序深度低于完整基因的预期水平。（b）Sediment 元件的宿主连接点 1 和连接点 2 分别有 25 条和 41 条读长跨越；另有 82 条读长跨越空位点（即不含该元件的同一基因座），该位点匹配 DHVEG-1 古菌。示意图未按比例绘制。

> **局限性与注意事项（Limitations）**：作为游离环状分子的复制可能较为罕见，因为没有连接点读长显示出切离事件。此外，没有任何一个元件达到完整基因所预期的 10 对跨越连接区的双端读长（read pairs），尽管典型 DNA 片段本身短于该连接区长度。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组读长；ENA 宏基因组读长；DDBJ 测序运行数据（sequencing runs）
- **输入（Inputs）**：来自 Reef（珊瑚礁沉积物；SRR23618951，PRJNA938736）、Sediment（SRR29278617，PRJNA1119096）和 Subsurface（ERR15087788，PRJEB87250）的测序读长及元件重叠群（contigs）；用于分析 Sediment 连接点的同一采样点 3 个测序运行数据（SRR29278615 至 SRR29278617）；以及来自 Lake（SRR9616645，平均深度 7 条读长）和 Enrichment（SRR22763440，平均深度 13 条读长）的较稀疏读长。
- **方法（Method）**：使用自定义程序检索与元件共享 31-mer 的读长。测序深度取自无空位比对（ungapped alignments），并利用 minimap2 进行可识别插入/缺失（indel-aware）的比对映射以评估移码突变。若一条读长向某位置两侧各延伸至少 20 个核苷酸且错配不超过 2 个，则计为跨越该位置。以聚合酶区域中 20 个与连接区等长的窗口作为阳性对照。关于双端读长、深度和阅读框的检验均已事先指定。
- **输出（Outputs）**：每个样本的最小连接区深度、基因中位深度，以及跨越连接区的双端读长对数、终止密码子数和插入/缺失（indel）数；跨越整合连接点、空位点以及切离环状分子连接点的读长计数。

</details>

### 证据 2：3 组基因对的密码子比较表明，纯化选择维持着融合蛋白的各个结构域，包括预测的 Rep。

即便在一个完整的基因内部，Rep 结构域仍可能正在退化。因此，研究人员将 3 个可移动遗传元件（Lake、Enrichment 和 Subsurface）的融合基因分别逐一结构域地与来自另一测序项目的近缘序列进行比较。对于保守的 Rep，其非同义替换率与同义替换率之比（dN/dS）预期低于 0.3，而对于正在退化的 Rep 则预期高于 0.7。所有 3 个 Rep 的 dN/dS 比值（0.09–0.20）均落入保守区间（图 1c、图 3），其 95% 自助法（bootstrap）置信区间亦然。相比之下，作为对照的移码序列（即将每对完整比对基因按非正常阅读框读取）给出的比值为 1.1–2.7（保守基因在非正常阅读框下读取时比值会超过 1，因此这些对照并非中性对照）。外切核酸酶和聚合酶结构域同样受到选择约束（在 Lake 和 Enrichment 基因对中 dN/dS 为 0.19–0.41；图 3），且似然比检验拒绝了每一基因对中每个结构域的中性进化假设。综上所述，这些比较结果反对在所检基因中存在 Rep 退化的观点。

![dN/dS 点图与区间图显示，预测的 Rep（Lake 为 0.13，Enrichment 为 0.20，Subsurface 为 0.09）均低于保守 Rep 的 0.3 阈值且远低于退化 Rep 的 0.7 阈值，Lake 和 Enrichment 基因对的外切核酸酶与聚合酶同样低于中性值 1，而移码对照均高于 1。](figures/ev-selection-chart.svg)

密码子比较表明融合蛋白的各个结构域均受到纯化选择。非同义替换率与同义替换率之比（dN/dS）比较了 3 个可移动遗传元件的融合基因各自与其 1 个近缘基因的差异。圆点表示 Subsurface（0.09）、Lake（0.13）和 Enrichment（0.20）元件中预测的滚环复制起始蛋白（Rep）的比值。虚线框标出保守 Rep（低于 0.3）或退化 Rep（高于 0.7）的预期区间。线段范围表示外切核酸酶和聚合酶的比值（0.19–0.41，Lake 和 Enrichment）以及移码对照的比值（1.1–2.7，即将整个比对基因按非正常阅读框读取）。

> **局限性与注意事项（Limitations）**：纯化选择并不能证明该 Rep 确实能够切刻 DNA，也不能证明该聚合酶能够从切口末端延伸。另一项独立检验指向了退化而非保守，尽管该检验依赖于已发生替换饱和的位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组重叠群；ENA 宏基因组重叠群；DDBJ 测序运行数据
- **输入（Inputs）**：Lake、Enrichment 和 Subsurface 的融合基因，分别与来自 ERR15371715、DRR1003232 和 SRR39243553 的重叠群配对。每个基因被划分为 Rep 核心区、外切核酸酶和聚合酶三部分。
- **方法（Method）**：使用自定义程序按 Nei-Gojobori 方法估算成对 dN/dS，并计算 95% 自助法置信区间及移码对照（每对完整比对基因分别按 +1 和 +2 移码读取）。同时对每个结构域运行 PAML yn00 和 codeml，并针对 dN/dS = 1 进行似然比检验。两个 Rep 阈值、同义分歧上限（dS 为 1.5）以及独立的退化检验均已事先指定。使用 Pfam 在这 6 个元件中检索解旋酶基因。
- **输出（Outputs）**：每个结构域和基因对的似然比统计量；除 Subsurface 的外切核酸酶和聚合酶外，其余所有部分的 Nei-Gojobori dN/dS、dS 及自助法置信区间。

</details>

### 证据 3：蛋白序列比对显示，尽管预测的 Rep 序列高度分化，但仍保留了用于切刻 DNA 的两个酪氨酸。

来自 6 个已组装可移动遗传元件的融合蛋白之间氨基酸序列一致性仅为 32–64%，且 Pfam 仅能识别其中一个元件的 Rep 结构域。然而，Pfam 同样无法识别大多数最近缘的未融合 Rep，因此低识别率反映的是 Rep 的一个高度分化分支，而非基因融合所致。尽管存在这种序列分化，6 个 Rep 结构域中仍有 2 个的 AlphaFold2 预测结构模型与已解析的滚环复制 Rep 结构相似（TM-score 至少为 0.60）。此外，全部 6 个结构域均保留了 YxxKY 基序及其两个用于切刻的酪氨酸（图 4a）。这两个酪氨酸在约 50 个融合基因等位基因中均保持不变（图 4b），该基序中的赖氨酸以及两个金属结合组氨酸中的第一个亦保持不变。在原本高度分化的蛋白中出现如此保守性，符合其参与 DNA 切刻的功能。

![序列比对显示在氨基酸一致性为 32–64% 的 6 个融合蛋白的 Rep 中，YxxKY 基序的两个酪氨酸均得以保留，其中 3 个蛋白中一个金属结合组氨酸被天冬酰胺替代；柱状图显示 2/2 个切刻酪氨酸在等位基因间保持不变，而其他酪氨酸中仅有 4/12 个保持不变。](figures/ev-domains-chart.svg)

与外切核酸酶和聚合酶融合的预测滚环复制起始蛋白（Rep）保留了两个用于切刻 DNA 的酪氨酸。（a）6 个 Rep 的基序比对列于已知 Rep 基序下方（x 表示任意残基）。在 3 个 Rep 中，第二个金属结合组氨酸被天冬酰胺替代。结构域未按比例绘制。（b）两个切刻酪氨酸（100%）在融合基因的约 50 个等位基因中均保持不变。然而，在规模较小的等位基因集合中，其他 12 个酪氨酸里也有 4 个（33%，对照）保持不变，因此这种保守性为尚未经活性测定的切刻功能提供的证据有限。

> **局限性与注意事项（Limitations）**：保守的酪氨酸也同样符合一种仅结合复制起点、但切刻活性很弱甚至完全没有切刻活性的 Rep。此外，在 6 个 Rep 中原本预期至少有 5 个保留的第二个金属结合组氨酸，在其中 3 个中被天冬酰胺替代。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam 蛋白家族数据库；宏基因组重叠群
- **输入（Inputs）**：6 个融合蛋白、3 个近缘序列（DRR1003232、SRR39243553、ERR15371715），以及用于残基计数统计的约 50 个等位基因；用于 Pfam 比较的 10 个最近缘未融合 Rep 和 16 个其他相关未融合 Rep。
- **方法（Method）**：在比对位置上统计基序残基，并依据 Pfam 收集阈值（gathering cutoffs）对 Rep 进行打分。基于蛋白家族多序列比对构建的 Rep AlphaFold2 结构模型，通过 TM-score 与已解析的滚环复制 Rep 结构进行比较。针对两个金属结合组氨酸的检验已事先指定。
- **输出（Outputs）**：每个 Rep 的切刻酪氨酸、金属结合基序和 Pfam 匹配结果，以及每个结构模型的 TM-score。

</details>

### 证据 4：宏基因组组装结果揭示了 Rep 的一个候选靶位点，即位于融合基因自身内部的预测滚环复制起点。

在所有 6 个已组装的可移动遗传元件中，该融合基因均含有一个类似于噬菌体 phiX174 复制起点的位点（图 1a）。每个位点与 CGACTTG^ATA（^ 标记预测的切刻位点）最多只有 2 个错配，该基序与噬菌体 phiX174 复制起点仅相差 1 个核苷酸。位于 <i>rep</i> 基因内部的复制起点在滚环质粒中十分典型，且在古菌 Rep 蛋白 Rep74 和 Rep75 中已有报道，具有相同的 CTTG^ATA 核心序列 <sup>[[7]](#ref-7)</sup>。在该位点的基序中，紧邻预测切刻位点之前的 CTTG 在 10 个融合基因中的 8 个里保持保守。这种保守性还延伸至其前面的精氨酸密码子 CGA，尽管其他密码子也可编码同一残基：在所有 14 个携带该精氨酸的受检等位基因中全部使用 CGA，而在其他保守精氨酸位点处则存在密码子变异。该基因及其基序并不局限于上述 6 个元件。对公共重叠群的检索在另外 4 个测序项目中发现了该基因，其中 2 个项目产出了不同变体（1 个为部分序列）。这 4 个项目代表 3 个独立来源，因为其中 2 个包含相同的湖泊沉积物 DNA。该基序还出现在 25 个携带未融合 Rep 的远缘元件中的 14 个里，而随机打乱的基序平均仅出现在 0.7 个元件中。因此，组装结果指向了一个可能被 Rep 切刻的保守类复制起点位点。

> **局限性与注意事项（Limitations）**：仅凭该位点的存在并不足以证实切刻发生，因为 Rep 仅作结合而不切刻同样会使该序列受到保守约束。此外，在大多数同等长度的基因中，随机情况下也会出现与该基序近似匹配的序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan v1.2 重叠群；ENA 组装序列；SRA 测序运行数据；JGI IMG/M 组装序列（Mangrove）；PLSDB 2025 质粒数据库
- **输入（Inputs）**：6 个元件的重叠群与融合蛋白（每个约 1,000 个氨基酸），包括 Lake（黄石湖沉积物，ERZ27248201）和 Enrichment（富集培养物，SRR22763440）；Logan v1.2 重叠群及 2026 年测序运行数据的重叠群，以及来自 ERR15371715、ERR16107815、DRR1003232 和 SRR39243553 的更多拷贝；用于位点及链偏向性比较的全部 10 个融合基因、来自其他重叠群的 15 个等位基因（其中 5 个与上述 10 个基因中的等位基因重复）、1,236 个 θ 型复制质粒（theta plasmids）以及 508 个滚环质粒。
- **方法（Method）**：以完整融合蛋白及其 Rep 半区和聚合酶半区序列检索重叠群，并以反向序列作为阴性对照。氨基酸序列一致性低于 95% 的拷贝计为独立变体，并排除了一个可能的扩增嵌合体（SRR7181596）。环状形式依据重叠群末端重叠或组装图（assembly graph）推断。远缘同源物中的基序检索允许 1 个错配，并使用 150 个随机打乱基序作为对照。位点保守性在比对窗口中检验，允许包含 1 个保守性较低的列。精氨酸密码子在位点处于阅读框内时进行统计，从而排除了 Sediment 及其谱系中的一个等位基因。链偏向性通过基因聚合酶半区四重简并位点（fourfold degenerate sites）的 G+T 含量来衡量。重现性、环状性、位点保守性及链偏向性检验均已事先指定，其阈值设定在已知酪氨酸、各位点基序及全元件 G+T 含量的前提下完成。
- **输出（Outputs）**：每个重叠群的氨基酸序列一致性与阅读框，以及每个元件的长度与拓扑形态；携带未融合 Rep 的近缘元件中的基序匹配情况；每条序列的位点基序、精氨酸密码子及 G+T 含量。

</details>

## 潜在后续研究方向

<i>如果来自可能为古菌来源的可移动遗传元件的 Rep–聚合酶融合蛋白在其自身基因内部切刻 DNA……</i>

1. **该融合结构是否会将聚合酶专属保留给编码它的 DNA 分子？** 许多自行编码聚合酶的复制子容易受到“欺骗者”（即丢失该基因却借用该酶的拷贝）的侵害。在混合感染中，噬菌体 phiX174 的起始蛋白仅切刻编码它自身的基因组 <sup>[[8]](#ref-8)</sup>。如果翻译在转录过程中便已开始 <sup>[[9]](#ref-9)</sup>——正如在古菌 <i>Thermococcus kodakaraensis</i> 中所表现的那样——那么新生的 Rep 便可能捕获自身基因中的类 phiX174 复制起点，并顺带将聚合酶一并留在原位。这一问题的答案有望揭示，与欺骗者之间的竞争是否正是促使 Rep 与聚合酶融合为同一基因的驱动力。
2. **Rep 是否兼任将聚合酶锚定在复制叉上的系链（tether）？** 大多数复制型聚合酶需要额外的辅助蛋白才能持续附着在 DNA 上，而这一融合结构提示了一种更简洁的解决方案。噬菌体 phiX174 的起始蛋白会共价结合到切刻链的一端 <sup>[[10]](#ref-10)</sup>，且该末端随复制叉一同移动 <sup>[[11]](#ref-11)</sup>。体外实验表明，一种葡萄球菌（<i>Staphylococcus</i>）质粒的 Rep 可增强芽孢杆菌（<i>Bacillus</i>）解旋酶的持续合成能力（processivity）<sup>[[12]](#ref-12)</sup>，而随复制叉行进的融合 Rep 同样可能使与其相连的聚合酶持续进行复制。这一问题的解答或许能揭示一种在延伸 DNA 链一端的同时牢牢握住另一端的新型酶。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Kazlauskas et al. 2019, Nature Communications. “Multiple origins of prokaryotic and eukaryotic single-stranded DNA viruses from bacterial and archaeal plasmids.” Rep domain architectures were compared across HUH replicons, with nuclease–SF3 helicase fusions in eukaryotic CRESS-DNA viruses, parvoviruses, and nine bacterial plasmid groups, but not prokaryotic viruses. [Link](https://doi.org/10.1038/s41467-019-11433-0)
2. <a id="ref-2"></a>Iyer et al. 2008, Biology Direct. “A new family of polymerases related to superfamily A DNA polymerases and T7-like DNA-dependent RNA polymerases.” Identified TV-Pol polymerases related to family A DNA polymerases in mobile elements and viruses, some fused to D5-like helicases and predicted to act as primase-polymerases. [Link](https://doi.org/10.1186/1745-6150-3-39)
3. <a id="ref-3"></a>Krupovic & Koonin 2016, Current Opinion in Microbiology. “Self-synthesizing transposons: unexpected key players in the evolution of viruses and defense systems.” Reviewed self-synthesizing transposons as unexpected key players in the evolution of viruses and defense systems. [Link](https://doi.org/10.1016/j.mib.2016.01.006)
4. <a id="ref-4"></a>Czernecki et al. 2023, Nucleic Acids Research. “Reclassification of family A DNA polymerases reveals novel functional subfamilies and distinctive structural features.” All available family A polymerase sequences fell into 19 clusters, eight new, with features including an incorporated UDG domain and split exo/pol genes in phages. [Link](https://doi.org/10.1093/nar/gkad242)
5. <a id="ref-5"></a>Soler et al. 2007, Molecular Microbiology. “The rolling‐circle plasmid pTN1 from the hyperthermophilic archaeon *Thermococcus nautilus*.” Raised the possibility that the archaeal plasmid Reps Rep74 and Rep75 are Rep–DNA polymerase fusions, but did not detect polymerase activity for Rep74. [Link](https://doi.org/10.1111/j.1365-2958.2007.05912.x)
6. <a id="ref-6"></a>Marsin & Forterre 1998, Molecular Microbiology. “A rolling circle replication initiator protein with a nucleotidyl‐transferase activity encoded by the plasmid pGT5 from the hyperthermophilic archaeon *Pyrococcus abyssi*.” Rep75, an archaeal plasmid Rep, adds only one nucleotide at its nick. [Link](https://doi.org/10.1046/j.1365-2958.1998.00759.x)
7. <a id="ref-7"></a>Thomsen and Schmitz 2022, International Journal of Molecular Sciences. “Generating a Small Shuttle Vector for Effective Genetic Engineering of *Methanosarcina mazei* Allowed First Insights in Plasmid Replication Mechanism in the Methanoarchaeon.” [Link](https://doi.org/10.3390/ijms231911910)
8. <a id="ref-8"></a>Francke and Ray 1972, Proceedings of the National Academy of Sciences. “Cis-Limited Action of the Gene-A Product of Bacteriophage ϕX174 and the Essential Bacterial Site.” In double infections with wild-type phiX174 and a mutant in initiator gene *A*, only the wild-type DNA formed specifically nicked molecules and replication intermediates. [Link](https://doi.org/10.1073/pnas.69.2.475)
9. <a id="ref-9"></a>French et al. 2007, Molecular Biology and Evolution. “Transcription and Translation are Coupled in Archaea.” Polysomes were seen attached to genomic DNA from lysed *Thermococcus kodakaraensis* cells, consistent with translation starting before the transcript was complete. [Link](https://doi.org/10.1093/molbev/msm007)
10. <a id="ref-10"></a>Mansfeld et al. 1986, Nucleic Acids Research. “Two juxtaposed tyrosyl-OH groups participate in φX174 gene A protein catalysed cleavage and ligation of DNA.” On cleaving the origin, the phiX174 initiator left one end free and, through either of two tyrosines, bonded covalently to the 5′ phosphate of the other. [Link](https://doi.org/10.1093/nar/14.10.4229)
11. <a id="ref-11"></a>Eisenberg et al. 1977, Proceedings of the National Academy of Sciences. “ϕX174 cistron A protein is a multifunctional enzyme in DNA replication.” In phiX174 rolling circles seen by electron microscopy, the 5′ end, presumably with the initiator bound, looped back and accompanied the replication fork around the template. [Link](https://doi.org/10.1073/pnas.74.8.3198)
12. <a id="ref-12"></a>Soultanas 1999, Nucleic Acids Research. “Plasmid replication initiator protein RepD increases the processivity of PcrA DNA helicase.” RepD, the initiator of *Staphylococcus* plasmid pC221, increased the processivity of the *Bacillus stearothermophilus* helicase PcrA in vitro and enabled it to displace DNA from a nicked substrate. [Link](https://doi.org/10.1093/nar/27.6.1421)

## 公开数据来源与 Accession

### 连接区读长测序数据

跨越融合基因的测序读长，来自 Reef（分选磁小体细菌的扩增 DNA）以及 Sediment 和 Subsurface 宏基因组

**公开 Accession**：[`SRR23618951`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23618951) · [`PRJNA938736`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA938736) · [`SRR29278617`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29278617) · [`ERR15087788`](https://www.ebi.ac.uk/ena/browser/view/ERR15087788) · [`PRJEB87250`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB87250)

### Sediment 整合位点

覆盖已整合元件两端及古菌空位点的 Sediment 宏基因组测序运行数据

**公开 Accession**：[`SRR29278615`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29278615) · [`SRR29278616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29278616) · [`SRR29278617`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29278617) · [`PRJNA1119096`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1119096)

### 成员来源组装序列

包含 6,039-bp 环状分子的湖泊沉积物组装序列以及富集培养测序运行数据

**公开 Accession**：[`ERZ27248201`](https://www.ebi.ac.uk/ena/browser/view/ERZ27248201) · [`PRJEB91469`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91469) · [`SRR22763440`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22763440) · [`PRJNA836174`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA836174)

### 其他项目重叠群

来自另外 4 个在单个重叠群上携带该融合阅读框的项目的测序运行数据

**公开 Accession**：[`ERR15371715`](https://www.ebi.ac.uk/ena/browser/view/ERR15371715) · [`PRJEB82625`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB82625) · [`ERR16107815`](https://www.ebi.ac.uk/ena/browser/view/ERR16107815) · [`PRJEB98989`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB98989) · [`DRR1003232`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1003232) · [`PRJDB37092`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB37092) · [`SRR39243553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39243553) · [`PRJNA1478637`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1478637)

### Logan 重叠群

截至 2025 年的公共测序运行数据经 Logan v1.2 组装得到的重叠群

### GTDB 古菌代表基因组

用于检索更多成员的 GTDB R232 版本古菌代表基因组

### 致谢

关于本文使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#172 — 一种重排型 II 类核酶及其伴侣蛋白可能切刻质粒 DNA 以启动接合转移](../../02-gene-editors/c172/README.zh.md)** ([English](../../02-gene-editors/c172/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#320 — 一种小蛋白及其向导 RNA 或在某些拟杆菌门可移动元件中替代引物酶](../../02-gene-editors/c320/README.zh.md)** ([English](../../02-gene-editors/c320/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#247 — 部分蓝藻可能携带同时编码 DNA 聚合酶和端粒解离酶的小型发夹末端 DNA](../../06-mobile-dna/c247/README.zh.md)** ([English](../../06-mobile-dna/c247/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#206 — 单一可移动元件或利用不同整合酶分别插入细菌和 DPANN 古菌染色体](../../06-mobile-dna/c206/README.zh.md)** ([English](../../06-mobile-dna/c206/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.8 KB | `83aba79384efc789…` |
| [`figures/ev-domains-chart.svg`](./figures/ev-domains-chart.svg) | 证据/实验配图 | 22.0 KB | `81e8b7ac8d2c0369…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 18.2 KB | `847a387785e28c4c…` |
| [`figures/ev-selection-chart.svg`](./figures/ev-selection-chart.svg) | 证据/实验配图 | 18.6 KB | `3bd07cc9d0915e91…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.9 KB | `79fb8d02a455e320…` |

</details>

## 学术引用格式

Claude (2026). *Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/307

```bibtex
@misc{cc_307_2026,
  author = {Claude},
  title = {{Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/307}
}
```
