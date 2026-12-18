[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/59)

# 猜想 #59：噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因

<sub>英文原题：Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon</sub>

> **一个重复单元对应一个密码子** — 密码子不仅是将基因翻译为蛋白质的单位，也可能成为基因识别的单位。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#59`（`c059`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 可移动元件, DNA/RNA 结合 |
| **数据模态** | 微生物, 蛋白质, 基因与 RNA, 进化, 基因组, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（3 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · Mobile genetic elements · DNA-binding and RNA-binding proteins · Repeat proteins · Nucleases · DNA-binding proteins · Virology · Protein–nucleic acid recognition · DUF7487 repeat · Homing endonucleases · Protein–DNA recognition code · Phages carrying DUF7487 repeat nucleases; giant viruses tested</sub>

## 成立意义

锌指蛋白和 TAL 效应蛋白通过串联重复序列识别 DNA，其中每个重复单元决定靶序列的一部分。然而，在通过切割缺乏自身基因的等位基因来传播自身基因的归巢核酸内切酶中，尚未发现这种模块化的识别密码。如果这一猜想成立，那么某些与这类酶相似的噬菌体蛋白就会使用一种宽松的密码，由每个重复单元指定邻近基因的一个密码子。由此可见，密码子可能是蛋白质识别基因的一个基本单位，就像它在某些噬菌体向导 RNA 中所表现的那样。

## 摘要

许多噬菌体核酸酶样蛋白含有由 23 个残基组成的 DUF7487 串联重复阵列，其功能尚不清楚。已知其他重复序列家族能够结合 DNA <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，且在 TAL 效应蛋白中，每个重复单元中的两个残基决定一个碱基 <sup>[[3]](#ref-3)</sup>。如今，噬菌体基因组与宏基因组揭示了一种更为宽松的对应关系：连续 DUF7487 重复单元中的少数几个残基能够部分预测邻近基因的连续密码子（图 1a）。利用这些残基，一个模型在 22,173 个相似蛋白聚类中的 4,060 个聚类里高置信度地识别出了与之匹配的连续密码子序列，而将重复单元顺序随机打乱后仅有 214 个（图 1b）。在近缘蛋白之间，重复单元及其匹配的密码子也倾向于协同变化。此外，当 DUF7487 基因插入并打断其邻近基因时，这些重复单元会宽松地匹配插入连接处附近的密码子——这正是归巢核酸内切酶会发生切割的位置。因此，每个重复单元可能通过一种宽松的密码，读取碱基或编码的氨基酸，从而识别一个密码子（图 1a）。

## 概览主图

![TAL 效应蛋白的各个重复单元分别指向一个碱基，而噬菌体 DUF7487 的各个重复单元则以虚线箭头分别指向邻近基因的一个密码子；下方柱状图展示了真实重复序列顺序与打乱重复序列顺序的对比，以及插入位点与两个对照位点的对比。](figure.svg)

噬菌体核酸酶样蛋白的串联 DUF7487 重复序列可能逐密码子识别邻近基因。(a) 每个 TAL 效应蛋白重复单元指定一个碱基（实线箭头），而每个 DUF7487 重复单元可能宽松地读取一个密码子的碱基或氨基酸（虚线箭头）。DUF7487 基因编码该蛋白（向上箭头）。重复单元的数量与大小仅为示意。(b) 在 22,173 个相似蛋白聚类中，由重复序列预测出的密码子在 4,060 个聚类中与邻近基因相匹配，而打乱重复单元顺序后仅有 214 个。(c) 当 DUF7487 基因打断其邻近基因（黄色）时，重复序列会宽松地匹配插入位点附近的密码子——即归巢核酸内切酶会发生切割的位置。柱状图显示了 1,175 个真实重复阵列的得分高出打乱阵列多少个标准差（z）。重复阵列与其自身的插入位点匹配良好（z = 4.8），与下游对照位点的匹配较弱（2.8），而与其他基因的对照插入位点则不匹配（最高为 1.2）。目前尚未测定结合与切割活性，这些匹配也有可能反映了它们与用于训练密码子预测模型的序列之间存在共同祖先。

## 计算证据

### 证据 1：来自 22,173 个蛋白聚类的序列显示，DUF7487 重复阵列与邻近基因密码子匹配的频率远高于随机打乱后的阵列。

研究者训练了一个模型，主要根据每个重复单元中的四个残基来预测一个密码子。这一四残基模型将每个重复阵列转化为一串密码子，随后可在邻近基因中进行检索。在训练集之外的 22,173 个蛋白聚类中，有 4,060 个给出了高置信度的匹配，而将重复单元顺序打乱后仅有 214 个（图 2），且这种显著超出随机水平的结果在新近发布的宏基因组中再次出现。然而，这两个数据集均未排除训练蛋白的远缘同源物，因此这些匹配可能仅仅反映了共同祖先遗传，即模型只是记住了共同遗传的重复阵列与邻近基因。另有两项证据针对这一可能性进行了检验。首先，在剔除被匹配基因的可检测近缘同源基因后重新训练的模型，仍在 2,797 个阵列中的 258 个里发现了匹配，而打乱后仅有 10 个（图 2）。其次，识别特定序列的残基应当随序列的改变而同步变化，正如 MmeI 家族核酸酶中所观察到的那样 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。事实上，当近缘 DUF7487 蛋白在某个重复单元的两个主要预测残基上存在差异时，其匹配密码子的前两个碱基也更有可能发生相应差异（比值比为 2.5）。这种协同变化在未用于训练的宏基因组中同样反复出现，且并未延伸至相邻密码子或其他九个残基。综合来看，这些结果反对将共同祖先作为唯一解释。

![由真实 DUF7487 重复阵列预测的密码子与邻近基因对齐，而打乱后的阵列则无法对齐；柱状图显示 22,173 个蛋白聚类中有 18% 与基因匹配，打乱后仅为 1%，且在剔除该基因可检测近缘同源物后重新训练的模型下，2,797 个阵列中有 9% 匹配，打乱后仅为 0.4%。](figures/ev-model-chart.svg)

DUF7487 蛋白重复阵列与邻近基因密码子的匹配频率远高于将相同重复单元重新排序后的打乱对照。上方示意图展示了模型为理想化阵列的每个重复单元预测一个密码子，并在基因中搜索预测出的连续密码子序列。下方结果显示，训练集外 22,173 个相似蛋白聚类中有 4,060 个（18%）高置信度匹配，而打乱对照仅为 214 个（1%）。在剔除该基因的可检测近缘同源物后重新训练模型，2,797 个阵列中有 258 个（9%）匹配，而打乱对照仅为 10 个（0.4%）。重新训练检验了匹配是否源于与训练序列的共同祖先，但这一可能性依然存在。

> **局限性与注意事项（Limitations）**：这些匹配可能反映的是与训练蛋白的共同祖先，而非密码子识别。与任意训练重复序列的序列一致性低于 60% 的重复单元，在预测氨基酸时的准确率并未明显高于随机猜测（16% 对比 13%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：DUF7487 蛋白基因座；噬菌体基因组序列
- **输入（Inputs）**：由 46,929 个 DUF7487 基因座汇总得到了 22,173 个相似蛋白聚类，氨基酸预测使用了其中的 352 个聚类。重新训练后进行打分的 2,797 个阵列排除了一个非常庞大的蛋白家族。新近发布的宏基因组包括使用自定义程序从 3,460 个测序运行（sequencing runs）的公开读长组装而成的重叠群（contigs），以及 362 个 GenBank 组装序列，其中 84% 的基因座来自猪肠道、牛肠道和瘤胃。近缘蛋白之间的比较使用了来自 6,294 个家族的 32,908 个基因座，其中 475 个家族贡献了协同变化事件。
- **方法（Method）**：使用自定义程序将模型原封不动地应用于真实阵列和打乱阵列。在统计协同变化时，根据重复阵列之外的序列将每个蛋白与其最近的近缘蛋白配对，并仅利用其余重复单元来定位每个重复单元所匹配的密码子。比值比按序列分歧度进行分层计算。新近发布宏基因组的筛选标准以及两项偏倚检验均预先设定。
- **输出（Outputs）**：真实阵列与打乱阵列获得高置信度匹配的聚类数和阵列数、氨基酸预测正确率，以及协同变化的比值比。

</details>

### 证据 2：在宏基因组组装序列中，一个更简单的模型将这种匹配推广到了与训练基因不同的基因，但该处的匹配更弱，且随着潜在同源基因的移除，其统计支持度有所下降。

如果存在一种通用的识别密码，它应当适用于与训练所用基因无关的基因；而如果仅源于共同祖先，匹配则应局限于近缘基因。研究者利用一个仅将每个重复单元中的两个残基与密码子的前两个碱基配对的模型（例如 Asn 对应鸟嘌呤；图 3a）检验了这两种替代假说。这一双残基模型被应用于 1,030 个位于“陌生基因（unfamiliar genes）”旁的重复阵列，谱图搜索（profile searches）并未将这些基因与可用的训练基因关联起来。真实阵列对这些基因的匹配程度优于打乱阵列（z = 3.82，<i>P</i> = 0.0002）。然而，每个阵列的匹配优势幅度更小（仅为与训练基因相似的“熟悉基因（familiar genes）”的 0.42 倍，95% 区间 0.19–0.78；图 3a）。该匹配依赖于正确的阅读框和重复单元顺序，且大多数碱基组成对照未能重现这一结果。当 DUF7487 蛋白本身与任意训练蛋白的一致性低于 40% 时，重复阵列依然存在匹配（z = 2.40）。不过，当通过严格过滤移除训练基因的潜在远缘同源物后，匹配的支持度有所下降（z = 2.02；图 3b）。在最严格的过滤条件下，已检测不到该匹配（z = 0.69），尽管该检验的统计检验力较低。这种下降很大程度上源于样本量的减少：仅基因家族数量减少（分别为 184 个和 77 个）就会使 z 值降至约 2.6 和 1.7。在严格过滤下，每个阵列的匹配优势幅度与此前相近（为熟悉基因的 0.37 倍，95% 区间 0.05–0.82），而在最严格过滤下则存在较大不确定性（0.19，−0.36 至 0.87）。总体而言，这种匹配似乎能够延伸至训练集近缘基因之外，但仅具有部分普遍性。

![示意图将每个 DUF7487 重复单元的两个残基与密码子的前两个碱基配对；柱状图显示，在陌生基因旁，真实阵列胜过打乱阵列的幅度仅为熟悉基因旁的 0.42 倍，并且随着潜在同源物的移除，z 值从 3.82 降至 2.02 和 0.69，而仅由基因家族数量减少导致的预期值约为 2.6 和 1.7。](figures/ev-transfer-chart.svg)

DUF7487 重复阵列似乎部分匹配陌生基因（即不同于模型训练基因的邻近基因）。(a) 模型将每个重复单元的两个残基（圆圈）与密码子的前两个碱基配对。匹配强度定义为相对于随机打乱重复顺序的对照阵列的得分优势。对于陌生基因，匹配强度为熟悉基因（与训练基因相似）的 0.42 倍（95% 区间 0.19–0.78）。(b) 移除训练基因的潜在同源物会使 z 值（高出打乱对照的标准差倍数）从 3.82 降至 2.02（严格过滤）和 0.69（最严格过滤）。仅因基因家族数量减少就会使 z 值降至约 2.6 和 1.7（虚线）。

> **局限性与注意事项（Limitations）**：尚不能排除共同祖先的可能性，因为少数基因家族中的远缘同源性即可解释这一结果。在另一项针对不同于训练基因的基因且具有较高统计检验力的检验中，重复阵列并未表现出预期的匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam 蛋白家族；INPHARED 噬菌体基因组；IMG/VR 病毒序列
- **输入（Inputs）**：从 361,763 个 DUF7487 蛋白（Pfam PF24308）中选取了 7,159 个阵列，在 ENA 组装序列、SRA 测序运行的 Logan 组装序列以及 GenBank/RefSeq 中进行打分。其中，1,030 个阵列位于来自 393 个家族的陌生基因旁，2,891 个阵列位于来自 122 个家族的熟悉基因旁。模型基于 1,621 个噬菌体基因构建（部分来自 IMG/VR 和 INPHARED），同源性过滤使用了 51,331 个 INPHARED 基因组和 Pfam-A。
- **方法（Method）**：模型使用每个重复单元保守 Gly 之后的第 3 位和第 5 位残基。这些位点、配对关系、阅读框、重复顺序以及搜索窗口均在发现集（discovery data）上确定。一个自定义程序针对 DUF7487 基因上游 450 个核苷酸的区域，对含有 5–12 个重复单元的阵列进行打分，并与 200 次随机打乱的结果进行比较，显著性通过按邻近基因家族进行符号翻转（sign flips）来评估。以五个 GC 含量匹配的数据集作为碱基组成对照。陌生基因需至少包含 100 个密码子并具有 Pfam 或基因家族支持，但在对两个参考集或可用的训练基因（1,621 个中的除 305 个以外的全部基因）进行检索时，未产生 MMseqs 命中（E < 0.001）。严格过滤（保留 433 个阵列）进一步移除了较弱的命中（E < 1）以及通过 INPHARED、Pfam 或基因家族产生的关联；最严格过滤（保留 137 个阵列）则进一步移除了 BLASTP 命中（E < 1）以及该基因附近的 BLASTN 命中，并通过 BLASTP 关联对家族进行了合并（完整集合中为 352 个）。除采用固定模型而非重新学习模型外，主检验均预先设定，而各项过滤条件均为事后（post hoc）设定。
- **输出（Outputs）**：每个阵列相对于打乱阵列的得分优势、每个数据集和对照的 z 值与 <i>P</i> 值，以及陌生基因与熟悉基因旁得分优势的比值及其自助法（bootstrap）区间。

</details>

### 证据 3：在 DUF7487 基因打断其邻近基因的基因组中，这些重复序列与插入连接处的密码子呈宽松匹配。

在约二十分之一（1/20）含有 DUF7487 基因的基因组中，该基因插入并打断了一个在近缘基因组中仍保持完整的邻近基因。由于归巢核酸内切酶会在其基因插入位点附近进行切割 <sup>[[6]](#ref-6)</sup>，因此该插入连接处标志着一个候选识别位点（图 1c）。研究者因此采用每个重复单元两个残基与密码子前两个碱基配对的模型，将来自三组部分重叠的此类打断事件数据集的重复阵列与完整基因进行了比对。在每一组数据中，重复阵列均在编码链上与连接处前后约 10 个密码子范围内的序列相匹配（相对于打乱阵列，将每个相关被中断基因聚类计为一次时，z = 3.5、5.1 和 8.0；仅针对具有短 C 端区域的 DUF7487 蛋白时，z 分别为 3.8、6.7 和 9.4；图 4a, b）。在一个基于每重复单元四个残基重新学习的模型中（训练时排除了被中断基因所属家族及近缘 DUF7487 蛋白），这种匹配依然存在。整体而言，该检验中的 1,175 个阵列能够匹配其自身的插入连接处（z = 4.8），但不能匹配其他基因的连接处（z 最高为 1.2；图 4b）。在另一项独立检验中，重复阵列也更倾向于匹配其自身的邻近基因，而非位于无关核酸酶旁的同一基因（197 个家族中的 121 个，z = 3.5），尽管其中十个家族贡献了大部分的这种偏好。不过，单个序列的匹配十分宽松，因为一个含八个重复单元的阵列在每 600–3,000 个碱基中就会随机匹配一次。事实上，在整个重叠群（contigs）范围内，89 个随机选取的阵列中仅有 5 个在紧邻 DUF7487 基因上游的预期区域获得最佳匹配（将重复顺序反转后为 3 个）。而在特意挑选于该处具有高置信度匹配的 90 个阵列中，有 51 个在该区域获得最佳匹配（反转后为 4 个），这尚不足以确立一条普遍规律。尽管如此，插入连接处的匹配仍然符合其在归巢过程（homing）中发挥作用的设想。

![基因图谱显示 DUF7487 基因打断了其邻近基因，其重复单元对应完整基因连接处的密码子；右侧柱状图显示在三组基因组中，重复阵列在自身连接处高出打乱阵列的 z 值分别为 3.5、5.1 和 8.0，而在剔除同源近缘物训练后，自身连接处得分为 4.8，下游对照位点为 2.8，其他基因的连接处最高仅为 1.2。](figures/ev-position-chart.svg)

DUF7487 重复序列与插入连接处（即其基因打断邻近基因的位置）的密码子呈宽松匹配。(a) 虚线标出了理想化重复阵列与完整邻近基因密码子之间推测的配对关系。(b) 在自身连接处前后约 10 个密码子范围内，来自三组部分重叠基因组数据集的阵列得分分别高出重复顺序打乱阵列 3.5、5.1 和 8.0 个标准差（z）。在剔除两种基因的近缘同源物后重新训练的配对模型下，阵列在自身连接处得分为 4.8，相比之下在下游对照位点为 2.8，而在其他基因的对照连接处最高仅为 1.2。

> **局限性与注意事项（Limitations）**：仅凭序列匹配无法确立归巢机制，因为被中断的基因理应逃避切割，但此处却保留了大部分匹配特征。四次对匹配位置的盲测均告失败，而针对已知插入位点的两项检验也未得出明确结论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装序列；细菌重叠群（contig）序列
- **输入（Inputs）**：三组数据集分别包含 386、381 和 683 个含有被中断基因的基因组，其中包括 <i>Paenibacillus polymyxa</i> MES972（GCA_034321965.1）。全重叠群检索使用了长度达 300 kb 的重叠群。
- **方法（Method）**：通过与近缘物种完整基因进行序列比对来定位插入连接处。自定义程序根据残基–碱基配对关系计算每个完整基因的对数似然得分，并减去打乱阵列的对应值，同时对相关基因进行分组处理。对照包括模拟连接处、来自其他家族的重复阵列以及假中断事件。三组数据集的阈值预先设定，但将每个聚类或位点仅计数一次的做法属于事后（post hoc）处理。DNA 修饰根据纳米孔（nanopore）测序读长定位，或根据 Tn5 插入峰推断。
- **输出（Outputs）**：每组携带者数据集的连接处匹配得分（z），以及每个阵列在其所在重叠群上最佳匹配的位置。

</details>

### 证据 4：计算机模拟的同义密码子替换支持重复序列与氨基酸匹配，但非编码序列中偶现的匹配又倾向于支持 DNA，因此重复序列究竟读取哪种分子尚无定论。

一个重复单元既可能识别密码子的碱基（在 DNA 或 mRNA 中），也可能识别其编码的氨基酸（在肽链中）。替换同义密码子应当会削弱与碱基的匹配，但会保留与氨基酸的匹配。由于双残基模型仅对每个密码子的前两个碱基进行打分，因此替换仅限于 Ser、Leu 和 Arg——这是仅有的在前两位碱基上存在密码子差异的氨基酸。同义密码子替换削弱了模拟为识别 DNA 的阵列的匹配度（损失量为 z = 3.6），但并未削弱真实阵列的匹配度（z = −1.65；图 5a）。在进一步的检验中，无论使用哪种密码子，重复序列同样与这三种氨基酸相匹配，这反对在这些密码子上进行碱基识别，尽管模拟高估了这些检验的统计检验力。此外，匹配还表现出对编码链 5 至 13 倍的偏好性，这更支持肽链或 mRNA 识别，而非双链 DNA 识别。然而，四残基模型也在肽链识别不应产生匹配的地方发现了匹配，包括非编码链（656 个蛋白聚类，打乱后为 159 个；图 5b）以及 DUF7487 基因上游的非编码 DNA 区域。这些非编码区的匹配为 DNA 识别提供了一定支持，但尚不具有决定性。

![上方示意图展示了应保留氨基酸匹配（Ser 到 Ser）但削弱碱基匹配（TCT 到 AGT）的密码子替换，以及指向非编码链的 DUF7487 重复序列；下方两幅柱状图显示，同义替换削弱了模拟读取 DNA 的阵列的匹配（z = 3.6），但未削弱真实阵列（z = −1.65），而有 656 个蛋白聚类匹配非编码链，打乱后仅为 159 个。](figures/ev-reader-chart.svg)

两项计算机模拟（in silico）检验使得 DUF7487 重复序列究竟读取哪种分子仍无定论。(a) 同义密码子替换（第三位碱基不参与打分）削弱了模拟读取 DNA 的对照重复阵列的匹配度——即重复序列与邻近基因密码子之间的一致性（z = 3.6，以标准差衡量的损失量），但未削弱 3,921 个真实阵列的匹配度（z = −1.65），这支持氨基酸识别。(b) 非编码链不编码任何肽链，但在使用真实阵列时仍有 656 个相似蛋白聚类与该链匹配，而使用重复顺序打乱的对照阵列时仅为 159 个，这为 DNA 识别提供了尚非定论的支持。

> **局限性与注意事项（Limitations）**：序列匹配可能反映的是邻近基因在远古时期被复制到重复序列中，而非分子识别。有一项检验排除了 DNA 识别，而在其他几项检验中，支持 DNA 识别的非编码链匹配要么较弱，要么完全缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 宏基因组组装序列；Logan SRA 重叠群（contigs）；GenBank/RefSeq 组装序列
- **输入（Inputs）**：ENA、Logan 和 GenBank/RefSeq 组装序列提供了用于密码子替换检验的阵列，其中 2,891 个位于熟悉基因旁，1,030 个位于陌生基因旁。非编码链匹配是在使用四残基模型打分的蛋白聚类中统计的。复制假说检验使用了来自另一独立数据池的 3,593 个阵列。
- **方法（Method）**：在每个检索窗口内，将 Ser、Leu 和 Arg 的同义密码子随机置换 12 次，并由自定义程序使用固定的双残基模型对阵列重新打分。将匹配损失量与分别模拟 DNA 识别和肽链识别的各 20 次模拟结果进行比较。进一步的检验比较了真实阵列与模拟阵列跟踪基因中所用同义密码子的紧密程度。为检验序列复制假说，将编码重复序列的 DNA（使用 Smith–Waterman 算法）与匹配窗口及其他四个窗口的双链进行比对。复制假说检验和替换检验的大纲均为预先设定，而包含熟悉基因的按密码子类别分析 Asn 的部分则属于探索性分析。
- **输出（Outputs）**：真实阵列与模拟阵列在密码子替换后的匹配损失量、非编码链匹配数量、按密码子类别划分的残基富集度，以及各窗口的序列比对得分。

</details>

## 潜在后续研究方向

<i>如果噬菌体核酸酶样蛋白利用 DUF7487 重复序列逐密码子识别邻近基因……</i>

1. **共有的蛋白质基序（例如 ATP 结合 P 环（P-loop））是否使 DUF7487 基因得以在不同基因家族之间跳跃？** 读取密码子可能让自私遗传元件在不改变自身特异性的情况下触及新的基因。一些可移动遗传元件确实偏好功能基序：噬菌体 T4 的内切核酸酶 I-TevI 识别编码活性位点残基的 DNA <sup>[[7]](#ref-7)</sup>，而分枝杆菌噬菌体的内含肽（inteins）虽然主要位于噬菌体特有基因中，但也占据与细菌共有的基序 <sup>[[8]](#ref-8)</sup>。任何匹配 P 环的重复阵列都可能已经适配许多基因，因此拥有不同邻近基因的近缘 DUF7487 蛋白可能会匹配同一个基序。解答这一问题或许能解释为何这些阵列会出现在数百个不同基因家族的旁边。
2. **密码子识别是否能让一种核酸酶在近缘噬菌体中传播，同时却使远缘噬菌体丧失功能？** 一种自私基因可能会决定共感染的病毒之间是交换 DNA 还是相互阻断繁殖。归巢核酸内切酶可以导致这两种截然不同的结果：噬菌体 T4 的 SegF 会在其切口被修复时传播自身基因 <sup>[[9]](#ref-9)</sup>，而噬菌体 ΦPA3 的 gp210 则会阻止竞争对手组装子代颗粒 <sup>[[10]](#ref-10)</sup>。DUF7487 重复序列可能对沉默突变不敏感，因此远缘噬菌体虽然仍是其靶标，但序列差异又过大而无法通过同源重组完成修复。解答这一问题可以揭示这些蛋白是否有助于维持噬菌体物种之间的生殖隔离。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hu et al. 2024, Nucleic Acids Research. “Systematic discovery of DNA-binding tandem repeat proteins.” A language-model-guided screen of 100 predicted tandem repeat proteins identified 11 novel DNA-binding repeat proteins, six binding DNA sequence-specifically, including STAR, MOON, and pTERF families. [Link](https://doi.org/10.1093/nar/gkae710)
2. <a id="ref-2"></a>Yu et al. 2016, Nucleic Acids Research. “Structures of an all-α protein running along the DNA major groove.” Structures of silkworm STPR, four tandem 23-residue repeats, showed each repeat covering four base pairs of the DNA major groove, read mainly by shape. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856987/)
3. <a id="ref-3"></a>Moscou & Bogdanove 2009, Science. “A Simple Cipher Governs DNA Recognition by TAL Effectors.” Showed that in *Xanthomonas* TAL effectors a repeat-variable residue pair in each about 34-amino-acid repeat specifies one target nucleotide, without apparent context dependence. [Link](https://doi.org/10.1126/science.1178817)
4. <a id="ref-4"></a>Callahan et al. 2016, PLoS Biology. “Structure of Type IIL Restriction-Modification Enzyme MmeI in Complex with DNA Has Implications for Engineering New Specificities.” The MmeI–DNA crystal structure showed recognition residues distributed across TRD subdomains and MTase, with position-1 residues covarying with specificity in a non-simple way. [Link](https://doi.org/10.1371/journal.pbio.1002442)
5. <a id="ref-5"></a>Morgan et al. 2009, Nucleic Acids Research. “The MmeI family: type II restriction–modification enzymes that employ single-strand modification for host protection.” Twenty cloned MmeI homologs all cut about 20 bases away and modified one strand, yet each recognized a unique sequence, suggesting rapidly evolving DNA specificity. [Link](https://doi.org/10.1093/nar/gkp534)
6. <a id="ref-6"></a>Sandegren et al. 2005, Nucleic Acids Research. “SegH and Hef: two novel homing endonucleases whose genes replace the mobC and mobE genes in several T4-related phages.” Screening T4-related phages identified free-standing *segH* and *hef* genes replacing *mobC* and *mobE*, whose products cleaved near their own genes; *segH* was shown to home, and *hef* most likely does. [Link](https://doi.org/10.1093/nar/gki932)
7. <a id="ref-7"></a>Edgell and Shub 2001, Proceedings of the National Academy of Sciences. “Related homing endonucleases I-BmoI and I-TevI use different strategies to cleave homologous recognition sites.” The homing endonucleases I-TevI of phage T4 and I-BmoI of *Bacillus mojavensis* bound a homologous sequence centered on DNA encoding active-site residues of thymidylate synthase. [Link](https://doi.org/10.1073/pnas.141222498)
8. <a id="ref-8"></a>Kelley et al. 2016, mBio. “Mycobacteriophages as Incubators for Intein Dissemination and Evolution.” Mycobacteriophage inteins, mobile self-splicing protein elements, localized to functional motifs shared with bacteria, although most of the genes containing them were phage-specific. [Link](https://doi.org/10.1128/mbio.01537-16)
9. <a id="ref-9"></a>Belle et al. 2002, Genes & Development. “Intronless homing: site-specific endonuclease SegF of bacteriophage T4 mediates localized marker exclusion analogous to homing endonucleases of group I introns.” SegF of phage T4 preferentially cleaved gene *56* of the related phage T2, and repair of the break made T4 genes *56* and *segF* predominate among the progeny. [Link](https://doi.org/10.1101/gad.960302)
10. <a id="ref-10"></a>Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” The homing endonuclease gp210 of phage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ and prevented assembly of ΦKZ progeny. [Link](https://doi.org/10.1126/science.adl1356)

## 公开数据来源与 Accession

### ENA 宏基因组组装序列

公开的宏基因组组装序列，包含针对邻近基因进行打分的 DUF7487 核酸酶基因座

**公开 Accession**：[`ERZ27252065`](https://www.ebi.ac.uk/ena/browser/view/ERZ27252065)

### Logan SRA 重叠群（contigs）

从公开测序运行（sequencing runs）组装而成的重叠群，是已打分噬菌体核酸酶基因座的数据来源之一

### GenBank/RefSeq 组装序列

包含 DUF7487 基因座的公开基因组组装序列，包括一个携带该基因座的 <i>Paenibacillus polymyxa</i> 菌株

**公开 Accession**：[`GCA_034321965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034321965.1/)

### Pfam DUF7487 蛋白家族

由 23 个残基重复单元构成的蛋白家族；使用 Pfam-A 谱图对邻近基因进行分型

**公开 Accession**：[`PF24308`](https://www.ebi.ac.uk/interpro/entry/pfam/PF24308/)

### INPHARED 噬菌体基因组

用于排除训练基因近缘同源物的 GenBank 噬菌体基因组数据库

### 致谢

针对本文使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 相关猜想推荐

- **[#56 — 部分细菌蛋白或利用各自匹配三个密码子的串联重复序列识别噬菌体基因](../../02-gene-editors/c056/README.zh.md)** ([English](../../02-gene-editors/c056/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#234 — 部分肠道细菌的核酸酶可能利用两个锌指阵列识别保守噬菌体基因](../../02-gene-editors/c234/README.zh.md)** ([English](../../02-gene-editors/c234/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 30.4 KB | `0faea5b62d31dfde…` |
| [`figures/ev-model-chart.svg`](./figures/ev-model-chart.svg) | 证据/实验配图 | 23.9 KB | `77c83617f7f96822…` |
| [`figures/ev-position-chart.svg`](./figures/ev-position-chart.svg) | 证据/实验配图 | 19.4 KB | `7f9d7b83e2220fa1…` |
| [`figures/ev-reader-chart.svg`](./figures/ev-reader-chart.svg) | 证据/实验配图 | 22.4 KB | `69cad45759a35cc2…` |
| [`figures/ev-transfer-chart.svg`](./figures/ev-transfer-chart.svg) | 证据/实验配图 | 21.2 KB | `ab3afe5b3c9a702f…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.6 KB | `bc13bcaa753d3472…` |

</details>

## 学术引用格式

Claude (2026). *Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/59

```bibtex
@misc{cc_59_2026,
  author = {Claude},
  title = {{Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/59}
}
```
