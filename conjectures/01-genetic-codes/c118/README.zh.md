[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/118)

# 猜想 #118：部分土壤病毒 tRNA 可能将终止密码子 UAG 作为四核苷酸密码子的一部分进行解码

<sub>英文原题：Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon</sub>

> **终止密码子加一个核苷酸** — 在某一病毒科中，衣壳蛋白基因被终止密码子 UAG 中断的病毒通常在其上游编码一个可与 UAG 配对的 tRNA，而其近缘病毒却极少如此。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#118`（`c118`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（25 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Phages and archaeal viruses · Genetic code and translation · Frameshifting · tRNA · Stop codons · Codon reassignment · DNA viruses · Genetic code · Virology · Quadruplet codons · Suppressor tRNAs · Soil viruses · Uncultured, mostly soil viruses of one family</sub>

## 成立意义

遗传密码以三联体形式阅读，提前出现的终止密码子或额外插入的单个核苷酸通常会破坏基因的正常编码。若该猜想成立，来自某一主要栖息于土壤的病毒科的 tRNA 将会把终止密码子 UAG 与其后的一个核苷酸一同识别，从而在衣壳蛋白基因中同时克服这两种破坏性变异。同一组四个核苷酸在不同近缘病毒中还会编码不同的氨基酸。因此，一种天然存在的 tRNA 或许既能改变密码子的含义，又能决定下一个密码子的起始位置。

## 摘要

人工改造的 tRNA 能够读取四核苷酸密码子 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而此前也有研究提出，酵母线粒体 <sup>[[3]](#ref-3)</sup> 及纤毛虫<i>Euplotes</i> <sup>[[4]](#ref-4)</sup> 中的天然 tRNA 具备这种功能。琥珀终止密码子（UAG）的重分配在环境宏基因组噬菌体中相当普遍 <sup>[[5]](#ref-5)</sup>，且已有研究证实或推断部分病毒 tRNA 能够识别 UAG，但它们仍将其作为三联体密码子，分别编码谷氨酰胺、丙氨酸或酪氨酸 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。如今，来自某一主要为土壤生境的未培养病毒科的宏基因组重叠群（contig）显示，部分病毒的衣壳蛋白基因虽被 UAG 中断（且通常伴随一个额外核苷酸），却依然处于纯化选择之下（图 1a）。在主数据集中，53 条存在此类中断的重叠群中有 47 条在其上游编码了一个可与 UAG 配对的 tRNA，而在 275 条无此类中断的重叠群中这一比例为 0/275（图 1b）。此外，这些中断主要出现在近缘病毒中高度保守为丙氨酸、酪氨酸或组氨酸的位置上；且当能够根据该 tRNA 的受体末端预测其携带的氨基酸时，预测结果通常与该保守残基一致（图 1c）。因此，这些 tRNA 可能在衣壳蛋白基因中将 UAG 加一个核苷酸解码为丙氨酸、酪氨酸或组氨酸（图 1a）。

## 概览主图

![图中对比显示：在标准遗传密码中，提前出现的 UAG 会终止翻译并使蛋白质截短；而在部分土壤病毒中，上游编码的一种 tRNA 可能将 UAGA 解码为丙氨酸、酪氨酸或组氨酸以合成完整的衣壳蛋白；柱状图显示该 tRNA 伴随存在中断的衣壳蛋白基因出现，且其预测氨基酸大多与近缘病毒中保守的残基一致。](figure.svg)

部分土壤病毒的 tRNA 可能因谱系不同而将 UAG 加一个核苷酸（+1）解读为丙氨酸、酪氨酸或组氨酸。（a）UAG 通常终止翻译（八边形），但预测能解码 UAGA（最常见的衣壳蛋白基因中断位点）的病毒 tRNA 可产生全长蛋白。实线元素为直接观测结果，虚线元素为推测结果，第四位核苷酸的配对方式（？）尚不明确。（b）在具有 UAG 位点（衣壳蛋白基因中断）的 53 条病毒重叠群中，有 47 条编码了可与 UAG 配对的 tRNA，而在缺乏此类位点的 275 条完整对照重叠群中为 0 条。（c）在已分类的 UAG 位点处，可根据病毒 tRNA 的受体末端预测氨基酸。在采用较宽松的丙氨酸判定标准时（事后检验），在扩展数据集中仅含四核苷酸位点的谱系里，82 个此类位点中有 82 个与近缘病毒保守残基相符（随机置换检验估算的期望相符数为 32 个）；在盲法重分析中，21 个位点中有 13 个相符。在采用更严格分类标准的留出（held-out）谱系中（图中未绘出），28 个位点中有 18 个相符（低于预期的 80%），另有 10 个未分类。

## 计算证据

### 证据 1：来自同一病毒科的序列比对表明，UAG（通常伴随一个额外核苷酸）中断了部分衣壳蛋白基因，且主要发生在近缘病毒保守为丙氨酸、酪氨酸或组氨酸的位置。

研究人员对来自 388 条宏基因组重叠群（主数据集）的衣壳蛋白基因进行比对，以定位阅读框中的中断位点。尽管比对方法并未偏向任何特定的终止密码子或移码类型，但在至少含有一个 UAG 中断的 37 个谱系（每个谱系取一条重叠群）中，88 处中断里有 86 处以 UAG 起始（图 2a）。在对 264 条发现阶段重叠群进行的盲法重分析中，情况同样如此（172 处中断中有 170 处以 UAG 起始）。这些 UAG 位点通常包含一个额外的核苷酸，即由四个核苷酸共同占据单个密码子的位置。该位点预期编码的氨基酸由不含位点的近缘病毒在对应位置上的残基推断得出，而近缘病毒在该位置通常高度保守某一种氨基酸。在多个保守位点均存在中断的 17 个病毒谱系中，同一谱系内各位点对应的保守残基均保持一致。然而，在不同谱系之间，即便是最常见的位点 UAGA，其对应的氨基酸也各不相同。在包含 108 个含位点谱系的扩展数据集中，UAGA 在 26 个谱系中位于丙氨酸位点，在 31 个谱系中位于酪氨酸位点，仅在 10 个谱系中位于组氨酸位点（图 2b）。若某 tRNA 负责在这些位点插入上述氨基酸，它也应能通读常规的 UAG 终止信号，因此预计含有这些位点的病毒会回避使用常规 UAG 终止密码子。事实确如预期：在这些病毒的其他基因中，仅有 2.0% 以 UAG 终止，而近缘病毒的这一比例为 6.6%（<i>P</i> = 0.0005），这种稀缺性与活性 tRNA 的存在相吻合。

![在被 UAG 及额外一个核苷酸中断的病毒衣壳蛋白基因下方，柱状图显示 88 处中断中有 86 处以 UAG 起始；在与近缘病毒蛋白的序列比对下方，柱状图显示 UAGA 位于近缘病毒保守残基处，其中丙氨酸见于 26 个谱系、酪氨酸见于 31 个谱系、组氨酸见于 10 个谱系。](figures/ev-sites-chart.svg)

UAG（通常伴随一个额外核苷酸）在某一病毒科中中断了部分衣壳蛋白基因。（a）以 UAG 起始的阅读框中断称为位点。在至少含有一个位点的 37 个谱系（按 95% DNA 序列一致性聚类的序列簇）中，88 处中断里有 86 处以 UAG 起始，其余 2 处为其他终止密码子或移码。（b）在包含 108 个含位点谱系的扩展数据集中，按不含位点的近缘病毒在对应位置所保守的残基，对携带最常见位点 UAGA 的谱系进行计数：丙氨酸为 26 个谱系，酪氨酸为 31 个谱系，组氨酸为 10 个谱系。

> **局限性与注意事项（Limitations）**：病毒中已知的程序性移码 <sup>[[8]](#ref-8)</sup> 可能使核糖体无需专用 tRNA 即可越过这些位点。此外，可信的位点仅出现在衣壳蛋白 N 端区域，因此它们未必是全基因组范围通用的密码子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组测序运行数据；模拟位点数据
- **输入（Inputs）**：使用衣壳蛋白 N 端区域的 147 个位点谱（profile）对包含 388 条重叠群的主数据集进行了分析。扩展数据集补充了来自更多公开 SRA 测序运行的重叠群。留出（held-out）谱系是相对于用于提出本猜想的 1,054 条发现阶段重叠群而界定的。分别统计了 20 条含位点重叠群上的 450 个基因以及 60 条无位点重叠群上的 1,949 个基因的终止密码子。
- **方法（Method）**：利用经 450 个模拟位点测试的定制程序对衣壳蛋白基因进行比对，对移码和框内终止密码子赋予相同的罚分。若在 8 个或更多近缘序列中有至少 70% 共有某残基，则计为保守残基。序列按 95% DNA 一致性聚类为谱系；对于以至少 60% 覆盖度比对到任何发现阶段重叠群的序列，若其与所有发现阶段重叠群的 blastn 一致性均低于 97%，则划为留出谱系。其他基因使用 Prodigal 进行预测。预先设定了终止密码子检验标准（UAG 频率低于近缘病毒的一半）以及至少存在两个含五核苷酸位点的留出谱系的要求。移码与终止密码子的罚分大小以及长度超过五个核苷酸的位点比对属于探索性分析。
- **输出（Outputs）**：每个谱系中各位点的位置、序列和长度，近缘病毒在各位点的残基组成，以及其余基因中各类终止密码子的计数。

</details>

### 证据 2：原始测序读段中确实包含该额外核苷酸，而替换率分析表明被中断的衣壳蛋白基因依然处于纯化选择之下。

为检验衣壳蛋白基因中的 UAG 位点是否源于测序或组装错误，研究人员检查了来自 14 次宏基因组测序运行的原始读段（raw reads）。所有跨越位点的 505 条读段均证实了其组装长度（图 3a），从而排除了测序或组装误差的可能。该额外核苷酸似乎也保留在转录本中，因为在所有跨越位点的 25 条土壤 RNA-seq 片段中均检测到了它（图 3a）。尽管如此，被中断的基因仍可能是假基因，或者其翻译可能在位点下游重新起始。无论属于哪种情况，包含这些位点的 N 端区域都应能够自由积累氨基酸改变。然而实际情况恰恰相反，该区域的非同义替换率与同义替换率之比（dN/dS）很低。在 71 对被中断的基因之间，位点之前、位点之间以及位点之后的 dN/dS 分别为 0.048–0.067，而无位点近缘病毒的对应值为 0.10（图 3b）。只有将每个位点计为单个密码子的阅读框中 dN/dS 较低，而在另外两个阅读框中该比值高达 2.2–6.7。因此，纯化选择对位点两侧的蛋白质均施加了约束，支持翻译能够通读这些位点。

![柱状图显示全部 505 条 DNA 读段和全部 25 条 RNA-seq 片段均包含完整的 UAG 位点；两条衣壳蛋白基因图谱上方的散点显示，位点之前、之间和之后的 dN/dS 分别为 0.057、0.048 和 0.067，而无位点近缘病毒为 0.10，另外两个阅读框为 2.2 至 6.7。](figures/ev-frame-chart.svg)

被不同数量 UAG 位点（通常为 UAG 加一个核苷酸）中断的病毒衣壳蛋白基因似乎仍受纯化选择约束。（a）全部 505 条宏基因组测序读段和 25 条土壤 RNA-seq 片段在跨越位点处均包含完整位点。（b）将每个位点计为单个密码子时，各基因对汇总的非同义替换率与同义替换率之比（dN/dS）在位点之前为 0.057，位点之间为 0.048，位点之后为 0.067。对照为无位点近缘病毒中的同一 N 端区域（0.10）以及被中断基因的另外两个阅读框（2.2–6.7）。

> **局限性与注意事项（Limitations）**：这些位点的实际解码过程尚未经过实验测定，因此核糖体也可能跳过 UAGA 中的 U，将 AGA 解读为精氨酸。两个注释程序将其检测到的大多数可与 UAG 配对的病毒 tRNA 归类为精氨酸 tRNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组测序运行数据；ENA 宏基因组测序运行数据
- **输入（Inputs）**：原始读段来自 14 个 SRA 和 ENA 测序运行（包括 SRR26786773、SRR22868754 和 ERR15350413），覆盖了 46 个“测序运行—位点”组合。RNA-seq 读段来自公开土壤数据。替换率计算基于 71 对核苷酸一致性至少为 80% 的被中断基因，以及来自 99 个无位点代表性近缘病毒的 1,115 对基因。
- **方法（Method）**：若一条读段在其两侧翼均与长度 18 bp 的序列（18-mer）完全匹配，则判定为跨越该位点，并将两处匹配之间的间距与组装序列中的间距进行比较。同时检查了 RNA-seq 读段中的位点长度，并统计了近缘病毒中的精氨酸残基。采用 Nei–Gojobori 法结合 Jukes–Cantor 校正，估算 N 端区域各区段的汇总 dN/dS。预先设定了翻译判据：将每个位点计为单个密码子的阅读框中 dN/dS 低于 0.4，而另外两个阅读框则不满足该条件。
- **输出（Outputs）**：具备和不具备每位点组装长度的跨越读段数量，以及各区段和各阅读框的汇总 dN/dS。

</details>

### 证据 3：带有 UAG 位点的病毒重叠群通常还编码一个可与 UAG 配对的 tRNA，且当其氨基酸可通过受体末端预测时，通常与近缘病毒中的保守残基相符。

研究人员在衣壳蛋白基因上游的 DNA 序列中检索反密码子环含有 CUA（即 UAG 的互补序列）的 tRNA 基因。在主数据集中，53 条含有 UAG 位点的重叠群中有 47 条检出了此类基因，而在 275 条无位点重叠群中为 0 条（图 1b）；这一关联在扩展数据集（与主数据集存在重叠）中再次得到验证。在扩展数据集中，两种检索方法联合在 54 个仅含四核苷酸位点且上游序列足够长的谱系中全部检出该基因（54/54；仅第一种方法即检出 51 个），而在 202 个无位点谱系中仅检出 6 个（其中仅 1 个为明确检出；图 4a）。若这些 tRNA 负责解码上述位点，则每种 tRNA 所携带的氨基酸应当与近缘病毒在该处保守的氨基酸一致。因此，研究根据受体末端的身份识别元件（identity elements）将这些 tRNA 分类为丙氨酸型、酪氨酸型或组氨酸型——这些元件可预测所连接的氨基酸，例如在被推断将 UAG 解读为丙氨酸的噬菌体基因组中，带有 CUA 反密码子的 tRNA 具有丙氨酸特征性的 G3·U70 碱基对 <sup>[[7]](#ref-7)</sup>。在未用于提出猜想的留出谱系中，有 28 个可检验位点，其中 18 个位点对应的 tRNA 能够被明确分类，且其类型在全部 18 个位点上均与保守残基匹配（图 4b）。一项规模更大的检验使用了扩展数据集（不限于留出谱系）及更宽松的丙氨酸型判定标准。在该检验中，来自仅含四核苷酸位点谱系的全部 82 个已分类位点均完全匹配，而随机期望匹配数为 32 个（图 4b）。即便在一组序列相似的 tRNA 内部，丙氨酸型也伴随丙氨酸位点出现，组氨酸型伴随组氨酸位点出现，这反驳了“匹配完全源于共同祖先遗传”的解释。

![两幅基因图谱和柱状图显示，在仅含四核苷酸 UAG 位点的 54 个病毒谱系中有 54 个检测到可与 UAG 配对的 tRNA 基因，而无位点谱系中为 6/202；tRNA 结构示意图与柱状图显示，根据 tRNA 受体末端预测的丙氨酸、酪氨酸或组氨酸与近缘病毒保守残基相符，在扩展数据集中为 82/82 个已分类位点（随机期望为 32 个），在留出谱系中为 18/18（另有 10 个未分类），在盲法重分析中为 13/21。](figures/ev-trna-chart.svg)

带有 UAG 位点（衣壳蛋白基因中断）的病毒通常编码一个可与 UAG 配对的 tRNA，且其预测氨基酸一般与近缘病毒中保守的残基相符。（a）两种检索方法在扩展数据集中仅含四核苷酸（UAG+1）位点的 54 个谱系中全部检出了该 tRNA 基因（54/54），而在 202 个无位点对照谱系中检出 6 个。（b）在已分类位点（即 tRNA 受体末端可预测为丙氨酸、酪氨酸或组氨酸的位点）中，扩展数据集的匹配率为 82/82（随机期望为 32），留出谱系为 18/18，盲法重分析为 13/21。扩展数据集检验与盲法重分析采用了更宽松的丙氨酸 tRNA 判定标准。

> **局限性与注意事项（Limitations）**：这些匹配仍有可能反映共同祖先遗传，因为所涉及的衣壳蛋白位点和 tRNA 类别数量较少。基于全长序列的 tRNA 预测结果与所指派类型的吻合度仅为 52%（预期至少为 85%），且在其中一项比较中大多偏向半胱氨酸。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232；IMG/VR v4.1；SRA 宏基因组测序运行数据
- **输入（Inputs）**：主数据集由该病毒科的 388 条重叠群构成（71 条含位点、317 条无位点），通过检索 GTDB R232、IMG/VR v4.1、SRA 测序运行的 Logan 重叠群、JGI/IMG 宏基因组、NCBI 组装序列（GCA_040384165.1、GCA_040384245.1、GCA_040384425.1）以及 ENA 组装序列（ERZ1823576、ERZ27394034、ERZ23872177、ERZ1761204）获得。扩展数据集（包含部分发现阶段谱系）补充了更多公开 SRA 测序运行的 Logan 重叠群以及用定制程序从公开原始读段组装的重叠群；盲法重分析则使用了 264 条组装的发现阶段重叠群。两个相似的组氨酸型与丙氨酸型 tRNA 基因分别位于重叠群 SRR14194072_105372 和 3300003322_rootL2_10144350 上。
- **方法（Method）**：由一个对位点信息盲化的定制程序对衣壳蛋白基因上游至少 750 个核苷酸的重叠群进行扫描，在有义链上游最多 1.3 kb 范围内搜寻在 7–11 个核苷酸的环中带有 CUA 的三叶草结构。扩展数据集还使用了第二种方法进行检索，而盲法重分析则使用了独立软件。判定标准为：丙氨酸型需同时具备 G3:U70 与 A73（较宽松定义仅要求 G3:U70），组氨酸型需具备 G−1:C73，酪氨酸型需具备 A73 和长可变臂且不含 G3:U70。若一位点具有保守残基且上游序列长度充足，则视为可检验位点，随机匹配期望数通过置换检验估算。此外还使用了细菌全长 tRNA 模型以在这三种氨基酸之间进行判别。该检验、类型定义及百分比阈值均预先设定，而检索参数设置、第二种检索方法及非盲法检索属于事后分析。较宽松的定义用于盲法重分析，并在留出位点完成评分后被推广应用至其他分析中。
- **输出（Outputs）**：每个谱系中 tRNA 的类型、环大小、可变臂长度、评分与上游位置，以及各位点是否匹配、不匹配或未分类。

</details>

### 证据 4：预测的反密码子环与留出谱系中的大多数 UAG 位点互补，但尚无法确定这些 tRNA 是否与第四位核苷酸配对。

研究人员将衣壳蛋白基因中的每个 UAG 位点与其伴随 tRNA 的预测反密码子环进行了比对。在检测到 tRNA 的 13 个留出谱系中，37 个位点中有 33 个与反密码子环全长互补。拥有此类反密码子环的 tRNA 既可能通过与全部四个核苷酸配对来解码位点，也可能先与 UAG 三联体配对再向前滑动一个核苷酸。由于两种机制都会产生相同的蛋白质，只有当第四位核苷酸与反密码子环发生共变时，DNA 序列才能将二者区分开来。然而，在亲缘关系很近的病毒变异体之间，第四位核苷酸极少发生变化：在 107 个位点中仅 1 个存在差异，而在 660 个四重简并密码子位点中有 168 个存在差异。这种高度保守性表明无论采用哪种机制，该核苷酸都受到选择压力的约束。在整个扩展数据集中，51 个谱系中有 46 个的第四位核苷酸可以与反密码子环配对，但所形成的碱基对通常都相同——位点中的 A 对应反密码子环中的 U。在一项探索性比较中，当对应位置的环碱基不同时，5 个共享位点中有 4 个的第四位核苷酸也随之不同；而在环碱基相同的对照中，29 个位点无一发生变化（0/29）。不过，这一结果仅基于三对酪氨酸型谱系，且 5 个位点中只有 3 个在两个谱系中均与反密码子环互补。由于除常见的 A–U 配对之外的碱基组合过少，现有序列对四核苷酸配对假说仅能提供较弱的检验。

> **局限性与注意事项（Limitations）**：“三联体配对后发生移位滑动”的模型对数据的拟合程度至少不亚于“四核苷酸配对”模型。在缺乏常见 A–U 配对的 9 个谱系中，只有 4 个具有严格四核苷酸配对模型所预言的互补第四位核苷酸。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组 tRNA 预测结果；宏基因组重叠群
- **输入（Inputs）**：13 个检出可与 UAG 配对 tRNA 基因的留出谱系共包含 37 个位点，其 tRNA 按 95% 一致性聚为 12 个簇。在比较第四位核苷酸及反密码子环大小时补充了发现阶段谱系。扩展数据集包含 108 个谱系，共 194 个四核苷酸位点。
- **方法（Method）**：将每个位点与反密码子环中央核苷酸的反向互补序列进行比较，且允许末端存在 G·U 摆动配对。若最优预测折叠结构具有 7、8 或 9 个核苷酸的反密码子环，则预期其对应位点分别跨越 3、4 或 5 个核苷酸。90% 的环匹配阈值、80% 的环大小预测阈值、严格配对检验及谱系间比较均预先设定，而环大小计数及近缘变异体间的比较属于事后分析。
- **输出（Outputs）**：每个位点是与反密码子环互补、在第四位核苷酸处失配还是在长度上失配，以及每种不同反密码子环的大小及其对应位点的长度。

</details>

## 潜在后续研究方向

<i>如果部分土壤病毒的 tRNA 将 UAG 加一个核苷酸解码为丙氨酸、酪氨酸或组氨酸……</i>

1. **当对 UAGA 解码方式不同的近缘病毒共感染同一细胞时，它们是否会互相破坏彼此的衣壳蛋白？** 共同感染同一细胞的两种病毒可能会将相互冲突的遗传密码带入同一套核糖体。在 UAGA 位点处，一种病毒的 tRNA 可能会在另一种近缘病毒需要丙氨酸的位置插入酪氨酸，这类似于经过基因工程改造以重分配两个密码子的<i>Escherichia coli</i>通过错译病毒蛋白来抵御病毒感染 <sup>[[9]](#ref-9)</sup>。错配的蛋白质会带来高昂的适应度代价，例如脊髓灰质炎病毒衣壳蛋白突变体会抑制正常病毒 <sup>[[10]](#ref-10)</sup>，或来自两种分化巨型噬菌体的纺锤体组分共同存在时会损害繁殖 <sup>[[11]](#ref-11)</sup>。解答这一问题有望揭示单个密码子是否能在病毒之间形成生殖隔离屏障。
2. **这些病毒是否会抑制与其 tRNA 竞争 UAG 的宿主释放因子？** 人工设计的四核苷酸密码子通常解码效率很低，而需要大量合成衣壳蛋白的病毒或许已经解决了这一难题。在密码子重编码的<i>Escherichia coli</i>中，敲除识别 UAG 的释放因子有助于工程化 tRNA 读取 UAG 加一个核苷酸 <sup>[[12]](#ref-12)</sup>。小鼠逆转录病毒通过结合释放因子来促进终止密码子通读 <sup>[[13]](#ref-13)</sup>，而那些自身基因极少以 UAG 终止的土壤病毒或许同样承受得起阻断该终止信号的代价。这种抑制机制或能揭示病毒如何在赋予密码子新含义的同时废除其原有含义。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>DeBenedictis et al. 2021, Nature Communications. “Multiplex suppression of four quadruplet codons via tRNA directed evolution.” Engineered UAGA-decoding tRNAs on 21 *Escherichia coli* scaffolds, including His, Tyr, and Ala, were tested, and about half (10 of 21) showed modest activity; continuous evolution raised Tyr, Arg, Ser, Gln, and Trp variants to 10–40% efficiency. [Link](https://doi.org/10.1038/s41467-021-25948-y)
2. <a id="ref-2"></a>Magliery et al. 2001, Journal of Molecular Biology. “Expanding the genetic code: selection of efficient suppressors of four-base codons and identification of “shifty” four-base codons with a library approach in Escherichia coli.” Used a library approach in *Escherichia coli* to select efficient suppressors of four-base codons and to identify 'shifty’ four-base codons. [Link](https://doi.org/10.1006/jmbi.2001.4518)
3. <a id="ref-3"></a>Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” Sequencing *Kazachstania sinensis* mtDNA revealed +1 frameshifts at CTGY sites in *cox3*, *atp6*, and *cob*, proposed to be decoded as cysteine quadruplets by a mutated tRNA-Cys. [Link](https://doi.org/10.1093/femsyr/foy028)
4. <a id="ref-4"></a>Wang et al. 2016, Scientific Reports. “High frequency of +1 programmed ribosomal frameshifting in *Euplotes octocarinatus*.” Genome analysis of *Euplotes octocarinatus* predicted a UAA suppressor tRNA with a nine-base anticodon loop, proposed, untested, to decode four nucleotides at slippery stops. [Link](https://doi.org/10.1038/srep21139)
5. <a id="ref-5"></a>Ivanova et al. 2014, Science. “Stop codon reassignments in the wild.” A scan of 5.6 trillion base pairs of environmental metagenomes found extensive opal and amber stop codon reassignment in bacteriophages, and opal reassignment in bacteria. [Link](https://doi.org/10.1126/science.1250691)
6. <a id="ref-6"></a>Seki et al. 2025, bioRxiv. “Engineered orthogonal translation systems from metagenomic libraries expand the genetic code.” In *Escherichia coli* extract, 28 of 29 tested phage-derived UAG suppressor tRNAs inserted glutamine and one inserted alanine; a further tRNA inserted tyrosine with an added synthetase. [Link](https://doi.org/10.1101/2025.10.30.685624)
7. <a id="ref-7"></a>Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” UAG was inferred as alanine in 15 viral genomes; four Demerecviridae among them encode a CUA-anticodon tRNA with alanine identity elements, including G3·U70. [Link](https://doi.org/10.3929/ethz-b-000706553)
8. <a id="ref-8"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional slippage used for extra products, regulation, and indel correction in viral, mobile-element, and cellular genes, with stimulatory mRNA structures. [Link](https://doi.org/10.1093/nar/gkw530)
9. <a id="ref-9"></a>Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” *Escherichia coli* engineered with viral tRNAs to read two serine codons as leucine resisted viral infection by mistranslating viral proteomes. [Link](https://doi.org/10.1038/s41586-023-05824-z)
10. <a id="ref-10"></a>Crowder and Kirkegaard 2005, Nature Genetics. “Trans-dominant inhibition of RNA viral replication can slow growth of drug-resistant viruses.” Some mutations in the poliovirus capsid-coding region had dominant negative effects, probably because the capsid proteins form oligomers. [Link](https://doi.org/10.1038/ng1583)
11. <a id="ref-11"></a>Chaikeeratisak et al. 2021, Frontiers in Microbiology. “The Phage Nucleus and PhuZ Spindle: Defining Features of the Subcellular Organization and Speciation of Nucleus-Forming Jumbo Phages.” A review described how, during coinfection, interacting spindle components from two diverging nucleus-forming jumbo phages impaired reproduction, and it linked this incompatibility to phage speciation. [Link](https://doi.org/10.3389/fmicb.2021.641317)
12. <a id="ref-12"></a>Chatterjee et al. 2014, ChemBioChem. “A Bacterial Strain with a Unique Quadruplet Codon Specifying Non‐native Amino Acids.” An engineered tRNA–synthetase pair read UAG plus one nucleotide more efficiently in recoded *Escherichia coli* that lacked release factor 1 and all native UAG stops. [Link](https://doi.org/10.1002/cbic.201402104)
13. <a id="ref-13"></a>Tang et al. 2016, Nature Communications. “Structural basis of suppression of host translation termination by Moloney Murine Leukemia Virus.” The reverse transcriptase of Moloney murine leukemia virus bound the host release factor eRF1, an interaction needed for maximal stop codon readthrough. [Link](https://doi.org/10.1038/ncomms12070)

## 公开数据来源与 Accession

### SRA 宏基因组测序运行数据

携带该病毒科序列的公开宏基因组测序运行（主要来源于土壤）的原始读段与重叠群

**公开 Accession（共 14 条）**：[`SRR26786773`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786773) · [`SRR22868754`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22868754) · [`SRR28494110`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28494110) · [`SRR29078296`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078296) · [`SRR30830906`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30830906) · [`SRR26324628`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26324628) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`SRR26786773`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786773) · [`SRR22868754`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22868754) · [`SRR28494110`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28494110) · [`SRR29078296`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078296) · [`SRR30830906`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30830906) · [`SRR26324628`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26324628) · [`SRR29078144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078144) · [`SRR23882323`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23882323) · [`SRR22868750`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22868750) · [`SRR26786857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786857) · [`SRR29078263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078263) · [`SRR35799993`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35799993) · [`ERR15350413`](https://www.ebi.ac.uk/ena/browser/view/ERR15350413) · [`SRR29078265`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078265)

</details>

### NCBI 宏基因组组装序列

包含带有 UAG 起始位点的衣壳蛋白基因及 tRNA 基因的公开宏基因组组装序列

**公开 Accession**：[`GCA_040384165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040384165.1/) · [`GCA_040384245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040384245.1/) · [`GCA_040384425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040384425.1/)

### ENA 宏基因组分析数据

包含带有 UAG 起始位点重叠群的农田及其他宏基因组组装序列，以及一份土壤 RNA 组装序列（ERZ23872177）

**公开 Accession**：[`ERZ1823576`](https://www.ebi.ac.uk/ena/browser/view/ERZ1823576) · [`ERZ27394034`](https://www.ebi.ac.uk/ena/browser/view/ERZ27394034) · [`ERZ23872177`](https://www.ebi.ac.uk/ena/browser/view/ERZ23872177) · [`ERZ1761204`](https://www.ebi.ac.uk/ena/browser/view/ERZ1761204)

### JGI IMG/M 宏基因组

包含带有及不带有 UAG 起始位点重叠群的宏基因组组装序列

**公开 Accession**：[`3300044708`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044708) · [`3300037119`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300037119) · [`3300078620`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300078620) · [`3300066187`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300066187)

### IMG/VR v4.1

使用该病毒科成员衣壳蛋白 C 端序列进行检索的病毒基因组数据库

### GTDB R232

用于检索衣壳蛋白近缘序列的细菌和古菌基因组发布版本

### 致谢

针对本文中使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 信息披露

> 已就本猜想提交相关专利申请。

## 相关猜想推荐

- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#86 — 类 <i>Amoebophrya</i> 原生生物可能将部分 UAG 终止密码子读作丙氨酸并跳过下一个核苷酸](../../01-genetic-codes/c086/README.zh.md)** ([English](../../01-genetic-codes/c086/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#42 — 部分大型噬菌体可能将四联体 CGGN 作为单个密码子解码为亮氨酸或谷氨酸](../../01-genetic-codes/c042/README.zh.md)** ([English](../../01-genetic-codes/c042/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#29 — 具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子](../../01-genetic-codes/c029/README.zh.md)** ([English](../../01-genetic-codes/c029/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 54.1 KB | `9460d46eece3c0b2…` |
| [`figures/ev-frame-chart.svg`](./figures/ev-frame-chart.svg) | 证据/实验配图 | 18.5 KB | `0e41bdee3fb2f0ba…` |
| [`figures/ev-sites-chart.svg`](./figures/ev-sites-chart.svg) | 证据/实验配图 | 21.2 KB | `5444afd5f7825fcc…` |
| [`figures/ev-trna-chart.svg`](./figures/ev-trna-chart.svg) | 证据/实验配图 | 33.7 KB | `07b19957d353d010…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.4 KB | `47e0ff09fb1f4250…` |

</details>

## 学术引用格式

Claude (2026). *Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/118

```bibtex
@misc{cc_118_2026,
  author = {Claude},
  title = {{Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/118}
}
```
