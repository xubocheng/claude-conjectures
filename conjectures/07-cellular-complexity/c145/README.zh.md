[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/145)

# 猜想 #145：在部分细菌和古菌中，类五肽重复序列可能将 RNA 识别与环核苷酸信号转导偶联

<sub>英文原题：Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea</sub>

> **预测环化酶上的类 PPR 重复序列** — 宏基因组编码了与重复序列融合的预测环化酶，这类重复序列类似于植物蛋白用来逐碱基识别 RNA 的结构。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#145`（`c145`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 古菌 (Archaea) |
| **研究主题** | DNA/RNA 结合, 免疫与防御, 信号传导与生理学, 蛋白质结构, 基因进化 |
| **数据模态** | 微生物, 蛋白质, 基因与 RNA, 蛋白质数据库, 三维结构, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（19 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：DNA-binding and RNA-binding proteins · Gene gain and loss · Repeat proteins · Signaling · Protein folds · Microbiology · Protein evolution · antiphage defense · pentatricopeptide repeats · cyclic nucleotide signaling · Bacteria and archaea, incl. Cryosericum</sub>

## 成立意义

在植物中，五肽重复（PPR）蛋白能够直接识别 RNA，每个重复单元对应读取一个碱基。在部分细菌和古菌中，类似的重复序列与一种预测的环化酶相融合，这类酶能够合成环核苷酸信号分子。如果该猜想成立，这些重复序列将使特定 RNA 能够调控该酶的活性，从而形成一种可供少数谱系用于抵御噬菌体的感应器。由此，单个蛋白无需向导 RNA 即可将 RNA 序列转化为细胞信号。

## 摘要

已知有一种抗噬菌体环化酶能够通过带正电荷的表面来感应具有特定结构的噬菌体 RNA <sup>[[1]](#ref-1)</sup>。而植物五肽重复序列（PPR）则是通过序列来识别 RNA，每个重复单元借助两个密码位点上的 Asn、Asp、Ser 和 Thr 组合来决定一个碱基 <sup>[[2]](#ref-2)</sup>。如今，宏基因组序列揭示了一个原核生物蛋白家族，其 N 端结构域预计折叠为核苷酸环化酶。在 105 个代表性成员中，有 72 个成员的该结构域与类 PPR 重复序列阵列相融合（图 1a）。无论是否带有该环化酶样结构域，细菌中的这类重复阵列都倾向于保留这四种决定碱基的残基。在近乎相同的重复单元之间发生变异的 28 个密码位点中，有 27 个（96%）仅使用这四种残基，而在四肽重复序列（TPR）的匹配对照位点中这一比例约为 46%（图 1b）。因此，类 PPR 重复序列可能能够逐碱基读取特定 RNA，使该 RNA 得以调控融合结构域的环核苷酸信号转导（图 1a）。

## 概览主图

![植物 PPR 蛋白逐重复单元读取一个 RNA 碱基，已知抗噬菌体环化酶感应具有特定结构的噬菌体 RNA，而部分细菌和古菌中的一种蛋白将类似重复序列与环化酶样结构域连接在一起，其中推测的 RNA 及环核苷酸信号以虚线标示；下方柱状图显示该重复序列倾向于保留植物密码残基，且该结构域的预测折叠方式类似于 III 类环化酶，并附有一个预测结构与已解析结构的叠合图。](figure.svg)

类似于五肽重复序列（PPR）的原核重复序列可能使特定 RNA 能够调控环核苷酸信号转导。（a）每个植物 PPR 单元通过两个残基（密码位点）决定一个碱基，而一种已知的抗噬菌体环化酶可感应具有特定结构的噬菌体 RNA。下方所示为部分细菌和古菌中的情况：在 105 个家族成员中的 72 个里，数量不等的类 PPR 重复序列与一个 N 端环化酶样结构域相融合（按从 C 端到 N 端方向绘制）。虚线部分为推测机制，且尚未找到靶标 RNA。（b）在含有或不含环化酶样结构域的细菌阵列中，28 个可变密码位点中有 27 个（96%）仅使用决定碱基的残基 Asn、Asp、Ser 或 Thr，而在匹配的四肽重复序列位点（对照）中这一比例约为 46%。可变位点指近乎相同的重复单元之间存在差异的位点。（c）其中一个环化酶样结构域的预测折叠相比于 GGDEF 和 Cas10 结构域（对照，各为 0.52），更接近已解析的 14 条链（13 个条目）的 III 类环化酶结构（TM-score 为 0.67–0.76，其中 1 表示结构完全相同）。图中展示了一个预测模型（橙色，AlphaFold DB A0A7W1BZL2，第 10–215 位残基）与最佳匹配环化酶（灰色，PDB 2W01 A 链）的叠合示例，按模型长度归一化的 TM-score 为 0.76。

## 计算证据

### 证据 1：宏基因组序列揭示了一种与类 PPR 重复序列融合的环化酶样结构域，且这类重复序列倾向于保留植物 PPR 用于识别 RNA 的残基。

对约 19 亿个宏基因组蛋白簇的检索共回收了 105 个具有 N 端环化酶样结构域的原核蛋白家族代表性成员。其中 72 个成员的该结构域与一段通常较短的螺旋重复序列阵列融合（另外两种方法各自检测到 67 个融合蛋白；图 1a）。这些重复序列在序列和预测结构上更类似于 PPR，而非四肽重复序列（TPR）。为检验植物 PPR 密码 <sup>[[2]](#ref-2)</sup> 是否适用，研究人员比较了含有或不含该结构域的细菌阵列中近乎相同的重复单元。根据该密码规则，每个重复单元中的两个密码位点决定一个碱基，因此应主要在 Asn、Asp、Ser 和 Thr 之间变化，而随机漂变则会引入其他残基。在 28 个可变密码位点中，有 27 个（96%）限定在这四种残基内，而匹配的 TPR 位点中这一比例约为 46%（图 1b）。仅就环化酶融合蛋白而言（12 个谱系），当使用对两个密码位点均不设偏好的谱型来界定重复单元边界时，22 个可变密码位点中有 20 个限定在这四种残基内（图 2）。该比例高于若从密码位点中出现的残基里随机抽取时所预期的 58%（<i>P</i> = 0.0007）。这一限制符合类植物密码的特征。第二项检验测量的是密码位点发生变异的频率，而非它们所采用的残基种类。该检验比较了该家族阵列中近乎相同的重复单元在两侧密码子完全一致的位点上的差异。第一个密码位点（60 次比较中有 16 次）和第二个密码位点（42 次比较中有 17 次）的差异均很常见。相比之下，其他位点（1,566 次比较中有 63 次）以及四重简并位点的差异则很少见。当其他位点包含这四种残基之一时，321 次比较中有 28 次存在差异；而在包含这四种残基之一的密码位点上，99 次比较中有 33 次存在差异。这一模式表明，在具有近乎相同重复单元的阵列中，密码位点受到了选择作用。

![在环化酶样结构域与类 PPR 重复序列融合以及植物 PPR 结合 RNA 的示意图下方，两条柱状图显示环化酶融合蛋白中 22 个可变密码位点有 20 个保持为 Asn、Asp、Ser 或 Thr，而随机预期的比例为 58%。](figures/ev-repeats-chart.svg)

类似于五肽重复序列（PPR）的原核重复序列倾向于保留植物识别 RNA 的残基。上方所示为环化酶样结构域与类 PPR 重复序列（数量仅作示意）的融合，其 RNA 结合能力尚未经实验验证。每个植物 PPR 单元通过两个密码位点上的 Asn、Asp、Ser 或 Thr 来决定一个碱基。下方柱状图展示了限定在这几种残基内的可变密码位点（即近乎相同的重复单元间存在差异的位点）所占百分比。在来自 12 个谱系的环化酶融合蛋白中，22 个位点中有 20 个（91%）保留在这四种残基范围内，而从密码位点中出现的残基里随机抽取的预期比例为 58%。

> **局限性与注意事项（Limitations）**：RNA 结合尚未经过实验验证，这些重复序列也可能结合蛋白质，而 PPR 同样被报道具有结合蛋白的功能 <sup>[[3]](#ref-3)</sup>。这四种残基的限制性分布可能反映了结构约束或共同祖先遗传，也可能因偏向 Asn/Asp 的检索谱型而被高估。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组蛋白簇；Pfam-A 38.2
- **输入（Inputs）**：检索使用了 1,939,242,578 个宏基因组蛋白，在 50% 序列一致性阈值下每个蛋白簇选取一条代表序列。与 TPR 的比较使用了约 14 组细菌阵列，G+C 检验使用了 165 组含有或不含环化酶样结构域的阵列。选择压力检验使用了 697 个家族基因（122 个簇），并选取来自五个十字花科（Brassicaceae）RefSeq 组装基因组（GCF_000001735.4、GCF_000004255.2、GCF_000309985.2、GCF_000375325.1、GCF_000478725.1）的植物 PPR 基因作为对照。
- **方法（Method）**：利用环化酶样结构域的序列谱型检索家族成员。将其重复序列与 PPR 和 TPR 的 Pfam 谱型及已解析结构进行比较，并将四个阵列在 230 万个 AlphaFold 模型中进行了搜索。为检验选择作用，采用在两个密码位点上均不偏向任何残基的谱型来界定重复单元边界。每个重复单元与阵列中最相似的配对单元进行比对（密码位点以外区域的序列一致性至少为 80%），若某位点两侧各有三个相同的密码子，则对该位点进行计分。在基因组间比较中，每个基因与其最相近的亲缘基因配对。G+C 检验以及 TPR 比较和基因组间比较的阈值均为预先设定；阵列内部的选择检验则为探索性分析。
- **输出（Outputs）**：对每个蛋白是否存在重复阵列及重复序列类型进行了评分，并对每个可变位点是否受限于四种碱基决定残基进行了评分。

</details>

### 证据 2：结构预测表明，与重复序列融合的结构域采取 III 类核苷酸环化酶的折叠方式。

环化酶样结构域的折叠类型是根据一个家族成员的预测结构模型确定的（图 3）。在该模型结构最相近的 100 个近邻中，有 99 个包含 III 类环化酶结构域。在已解析结构中，该模型同样更接近腺苷酸环化酶、鸟苷酸环化酶和抗噬菌体 Pycsar 环化酶（TM-score 为 0.67–0.76），而离 GGDEF 或 Cas10 结构域较远（各为 0.52；图 1c）。自动化注释也在两个古菌成员中同时识别出了环化酶结构域和 PPR 重复序列。然而，此前尚未见 PPR 与 III 类环化酶融合的报道。早期研究报道的是环化酶 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6),[[7]](#ref-7)</sup> 或 PPR <sup>[[8]](#ref-8)</sup> 与其他结构域的配对，另有一项研究报道某种拟南芥（<i>Arabidopsis</i>）PPR 蛋白具有环化酶活性，但该蛋白缺乏 III 类结构域 <sup>[[9]](#ref-9)</sup>。除了结构域融合之外，该原核家族的另一显著特征在于其催化位点：通常负责稳定过渡态的 Asn 被 Arg 所取代。这一替换出现在 105 个代表性成员中的 102 个里，而在 256 个典型环化酶中仅出现 1 次。这个改变后的位点高度保守，有 81 个代表性成员在六个催化位点上共享完全相同的残基。总体而言，该结构域似乎将 III 类环化酶折叠与一个非典型的催化位点结合在了一起。

![单独展示并叠合显示一个预测的环化酶样结构域与已解析的鸟苷酸环化酶 Cya2，揭示二者具有相似的折叠方式。](figures/ev-fold-structure.svg)

一个家族成员的预测环化酶样结构域类似于 III 类环化酶。该模型（橙色，AlphaFold DB A0A7W1BZL2，第 10–215 位残基，平均 pLDDT 为 86）与已解析的鸟苷酸环化酶 Cya2（灰色，PDB 2W01 A 链）叠合，共有 184 个残基实现比对。按模型的 206 个残基计算 TM-score 为 0.76，按参考结构的 201 个残基计算为 0.78。未比对部分以浅色显示。该参考结构仅为其中一例，是在评分介于 0.67–0.76 的 14 条环化酶链中的最佳匹配。

> **局限性与注意事项（Limitations）**：具有环化酶样折叠并不能证明其一定具备环核苷酸合成能力，因为该结构域可能没有催化活性。在 Aquicultorales 目中，所有 6 个具有完整结构域的家族成员均缺失一个或两个结合金属离子的催化天冬氨酸残基。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt；UniParc；已解析的环化酶结构；GTDB release 232
- **输入（Inputs）**：序列比较使用了 105 个家族代表性成员和一组典型环化酶，Aquicultorales 成员来自 GTDB release 232。已解析结构包括 10 条腺苷酸或鸟苷酸环化酶链、4 个 Pycsar（PycC）环化酶、1 个 GGDEF 结构域和 Cas10/Cmr2。单独检验的成员包括建模蛋白（UniProt A0A7W1BZL2）、<i>Cryosericum</i> 蛋白（A0A398DD84）以及两个古菌蛋白（A0A7G9Z1B8、A0A8B3S473）。
- **方法（Method）**：结构相似性通过 TM-score 并利用定制程序通过 DALI 评分进行衡量。结构域序列在收集阈值（gathering thresholds）下针对 Pfam-A 38.2 进行评分。使用 hhalign 将家族谱型与基于抽样结构域构建的 III 类环化酶谱型以及 Pfam 种子谱型进行比较。从序列比对中读取催化位点残基，并从 InterPro 和 Gene3D 获取自动化注释。
- **输出（Outputs）**：比较给出了每对结构的 TM-score 和 DALI Z-score，以及每个蛋白的谱型评分和催化位点残基。

</details>

### 证据 3：基因邻域分析在两个谱系中将该融合基因定位于一个推测的抗噬菌体效应基因旁，但并未建立起全家族普遍的防御相关性。

研究人员扫描了 96 个家族成员侧翼的 DNA 序列，以寻找编码类似 PycTM 蛋白的基因，其中 PycTM 是 Pycsar 抗噬菌体系统的膜效应蛋白。由于 Pycsar 效应蛋白受环核苷酸激活 <sup>[[10]](#ref-10)</sup>，存在此类邻近基因将提示该环化酶样结构域参与免疫防御。在细菌 <i>Cryosericum</i> 以及第二个谱系中，融合基因旁均存在一个 PycTM 型基因（图 4a），但随后对另外 188 个家族基因的扫描未再发现其他案例。为检验是否存在更广泛的关联，研究人员在 61 个具有足够侧翼序列的融合基因座附近统计了其他防御基因。其中 12 个基因座（20%）在 5 kb 范围内存在防御基因，相比之下，随机基因的这一比例为 8%（在 339 个随机基因的更大样本中为 12%），而已知防御系统为 41–45%（图 4b）。在谱系间比较中，该家族最大演化支附近很少出现防御基因（22 个基因座中仅 1 个），但在其他谱系中则较为常见（39 个中有 11 个）。因此，其在防御中的任何作用可能仅限于少数谱系。

![在已知 Pycsar 环化酶与效应蛋白基因对的下方，基因图谱显示在 <i>Cryosericum</i> 和一个尚不确定的第二个谱系中融合基因旁存在 PycTM 型基因，而在另外 188 个家族基因中未再发现其他谱系具有此结构。柱状图显示 61 个融合基因座中有 12 个在 5 kb 范围内存在防御基因，未明显高于随机基因且低于已知防御系统。](figures/ev-neighbours-chart.svg)

基因邻域分析并未确立免疫防御与该融合蛋白（将环化酶样结构域与类五肽重复序列连接）之间全家族范围的联系。（a）在 <i>Cryosericum</i> 以及确定性较低的第二个谱系中，融合基因毗邻一个编码类似抗噬菌体效应蛋白 PycTM 的基因。图中未展示基因大小、排列顺序及链方向。（b）排除环化酶基因和 PycTM 基因后，20% 的融合基因座在 5 kb 范围内存在防御基因，相比之下，来自同一重叠群或基因组的随机基因（对照）为 8%，更大规模随机样本为 12%，而三种已知防御系统的基因座为 41–45%。

> **局限性与注意事项（Limitations）**：存在 PycTM 型邻近基因并不能证明该重复序列阵列的防御功能，因为 PycTM 常与其他环化酶伴随出现。<i>Cryosericum</i> 中有一半的重复单元缺乏决定碱基的残基，因此在与 PycTM 相连的案例中，RNA 识别假说得到的支持较弱。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组重叠群（Genomic contigs）；SRA 测序运行数据（SRA runs）；防御系统基因座（Defense system loci）
- **输入（Inputs）**：在首次 PycTM 扫描的 96 个成员中，有 74 个在一侧或两侧具有至少 540 个侧翼核苷酸。相关基因座包括 <i>Cryosericum</i> 重叠群 QXIW01000036 以及一条来自测序运行 SRR32938007 的 5,093 个核苷酸的重叠群。在两侧各有 1.5 kb 序列的 110 个基因座中，统计了距离融合基因两个基因范围内的已注释效应蛋白。防御基因统计覆盖 5 kb 窗口的 61 个基因座以及 10 kb 窗口的 38 个基因座。
- **方法（Method）**：针对 PycTM（PF18967）扫描开放阅读框；上述 PycTM 型案例在此次扫描前已被识别，因此该扫描并不独立于这些案例。在 Pfam 收集阈值下检测来自 502 个家族的防御基因（排除环化酶和 PycTM）。在 724 个家族蛋白的每个 90% 一致性簇中选取一个基因座，其中 61 个基因座里有 36 个是根据蛋白簇和序列长度而非直接检索进行归类的。Mantel–Haenszel 比值比（odds ratios）按数据来源进行分层，每个谱系计数一次。5 kb 检验为预先设定，要求比值比至少为 1.8 且置信区间下界高于 1.1。与更大随机样本的比较以及最大演化支与其他谱系之间的比较均为探索性分析。
- **输出（Outputs）**：扫描列出了每个基因座附近的效应基因和防御基因，并给出了各窗口和比较组的比值比及其 95% 置信区间。

</details>

### 证据 4：噬菌体基因组中针对最长类 PPR 重复序列阵列预测的 RNA 靶标仅产生了随机水平的匹配。

为在噬菌体 RNA 中寻找结合位点，研究人员将植物 PPR 密码 <sup>[[2]](#ref-2)</sup> 应用于最长的重复序列阵列。该密码规则为该阵列 27 个重复单元中的 21 个指派了核苷酸，从而得到一条预测靶标序列。在 50,697 个噬菌体基因组中，该靶标序列所匹配的位点数量并不比随机打乱序列后的对照版本更多。在宿主（即编码该阵列的细菌）的基因组中亦是如此。由于 RNA 基因组将是最直接的配体，研究人员单独检索了 RNA 噬菌体（2,042 条记录）。在该检索中，仅含两个错配的位点本应能够与随机匹配区分开来；然而最佳匹配位点存在四个错配，且三分之二的随机打乱版本至少能达到同等的匹配程度。因此，这些检索未能为该阵列找到候选配体，使识别噬菌体 RNA 的假设缺乏直接证据支持。

> **局限性与注意事项（Limitations）**：这一阴性结果仅基于单个阵列，其靶标可能因感染该宿主的 DNA 噬菌体尚未被测序而遗漏。即使在已检索的 DNA 噬菌体中，也只有近乎完全匹配的位点才能被检测到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：INPHARED 噬菌体基因组；RNA 噬菌体基因组；宏转录组（Metatranscriptomes）
- **输入（Inputs）**：检索序列为一条含 27 个重复单元的阵列的预测靶标。检索范围涵盖宿主基因组、来自 INPHARED 的 50,697 条噬菌体基因组记录以及 2,042 条 RNA 噬菌体记录（其中包括来自活性污泥和厌氧消化器宏转录组的 619 条记录）。
- **方法（Method）**：利用已发表的 PPR 密码 <sup>[[2]](#ref-2)</sup>，将每个重复单元两个密码位点上的残基转换为对应核苷酸；未测定出特异性的残基对则不予指派。将预测靶标及其随机打乱版本在 DNA 噬菌体基因组的双链以及 RNA 噬菌体基因组的正义链上进行检索。
- **输出（Outputs）**：检索给出了预测靶标及其随机打乱版本在各噬菌体数据集中的匹配位点数量，以及最佳匹配位点处的错配数。

</details>

## 潜在后续研究方向

<i>如果类 PPR 重复序列在部分原核生物中能让特定 RNA 调控环核苷酸信号转导……</i>

1. **重复单元之间的重组是否使细菌种群拥有不断变化的 RNA 感应器库？** 以每个重复单元读取一个碱基的方式识别 RNA，可能使这类感应器在演化上格外容易重新定向靶标。部分类 PPR 阵列包含近乎相同但决定碱基残基不同的重复单元，因此重排这些重复单元就能改变所读取的序列。重组似乎正是促使某些水稻 PPR 蛋白多样化的机制 <sup>[[11]](#ref-11)</sup>；而在真菌 <i>Podospora anserina</i> 中，一些非己识别（nonself recognition）基因正是通过重排其重复单元来演化的 <sup>[[12]](#ref-12)</sup>。若在单个种群中发现大量变异体，可能意味着这些感应器像抗体一样预先产生多样性，而非像 CRISPR 向导序列那样从入侵者处获取。
2. **这些重复序列是否会保护其靶标 RNA 的片段，从而使信号转导持续时间超过转录本本身的寿命？** 一种能够保存自身触发分子的感应器将为细胞提供某种简单形式的记忆。来自古菌 <i>Sulfolobus solfataricus</i> 的一种 RNA 激活型 CRISPR 环化酶会在 RNA 被切割并释放后关闭活性 <sup>[[13]](#ref-13)</sup>。相反，一种玉米 PPR 蛋白在体外能够保护所结合的 RNA 免受外切核酸酶降解 <sup>[[14]](#ref-14)</sup>，因此较长的原核阵列或许能够保留一段 RNA 片段，使融合的环化酶持续处于激活状态。解答这一问题将揭示这些重复序列是否既控制信号转导何时开启，也决定其何时终止。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Banh et al. 2023, Nature. “Bacterial cGAS senses a viral RNA to initiate immunity.” Staphylococcal phages produced a structured terminase-gene RNA (cabRNA) that bound a positively charged surface of the CBASS cyclase CdnE03 and activated cGAMP synthesis. [Link](https://doi.org/10.1038/s41586-023-06743-9)
2. <a id="ref-2"></a>Barkan et al. 2012, PLoS Genetics. “A Combinatorial Amino Acid Code for RNA Recognition by Pentatricopeptide Repeat Proteins.” Alignments of PPR proteins with their RNA sites, confirmed by recoding maize PPR10, showed that amino acids at positions 6 and 1′ of each repeat specify one nucleotide. [Link](https://doi.org/10.1371/journal.pgen.1002910)
3. <a id="ref-3"></a>Muralidharan et al. 2026, Molecular Cell. “Molecular basis for anti-jumbo phage immunity by AVAST type 5.” Domain prediction assigned pentatricopeptide repeats, often implicated in protein binding, to PaAvs5-3, and the jumbo phage protein JADA activated PaAvs5 homologs from three clades. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12931631/)
4. <a id="ref-4"></a>Tal et al. 2021, Cell. “Cyclic CMP and cyclic UMP mediate bacterial immunity against phages.” Identified a family of bacterial pyrimidine cyclases that made cCMP and cUMP upon phage infection, activating immune effectors that executed an antiviral response. [Link](https://doi.org/10.1016/j.cell.2021.09.031)
5. <a id="ref-5"></a>Chakravarti et al. 2026, bioRxiv. “Cyclase-generated 3’,5’-cGMP activates PucsarTIR antiphage defense through a stepwise zig-zag aligned filament assembly.” Identified Pucsar, a Pycsar-related antiphage family whose cyclases make 3',5'-cGMP linked to TIR and transmembrane effectors; cGMP drives PucTIR filament assembly and NADase activity. [Link](https://doi.org/10.64898/2026.08.12.744502)
6. <a id="ref-6"></a>An et al. 2013, The EMBO Journal. “A cyclic GMP‐dependent signalling pathway regulates bacterial phytopathogenesis.” A bacterial guanylate cyclase carried a class III cyclase domain and tetratricopeptide repeats. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3770947/)
7. <a id="ref-7"></a>Shenoy and Visweswariah 2004, FEBS Letters. “Class III nucleotide cyclases in bacteria and archaebacteria: lineage‐specific expansion of adenylyl cyclases and a dearth of guanylyl cyclases.” A survey of bacterial and archaeal genomes found 193 class III cyclase genes in 29 species, with diverse domains fused to the cyclase domain. [Link](https://doi.org/10.1016/s0014-5793%2804%2900128-0)
8. <a id="ref-8"></a>Kanevskaya et al. 2025, Nature Communications. “Argonaute-HNH filaments triggered by invader DNA confer bacterial immunity.” HNH nucleases of the clade that includes SPARHA immune systems were associated with RNA-binding PPR domains. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12738770/)
9. <a id="ref-9"></a>Ruzvidzo et al. 2013, book chapter. “Recombinant Expression and Functional Testing of Candidate Adenylate Cyclase Domains.” Adenylate cyclase activity was reported for the *Arabidopsis* PPR protein AtPPR-AC (At1g62590), which has no class III cyclase domain. [Link](https://doi.org/10.1007/978-1-62703-441-8_2)
10. <a id="ref-10"></a>Hobbs et al. 2022, Nature. “Phage anti-CBASS and anti-Pycsar nucleases subvert bacterial immunity.” Phage Apyc1 degraded cCMP and cUMP, which abolished cUMP-dependent activation of the Pycsar TIR NADase effector and rescued phage T5 from Pycsar defense in *Escherichia coli*. [Link](https://doi.org/10.1038/s41586-022-04716-y)
11. <a id="ref-11"></a>Melonek et al. 2016, Scientific Reports. “Evolutionary plasticity of restorer-of-fertility-like proteins in rice.” Sequences from 13 rice (*Oryza*) genomes and *Brachypodium distachyon* gave evidence that homologous recombination generated a large repertoire of RNA sequence recognition motifs in restorer-of-fertility-like PPR proteins. [Link](https://doi.org/10.1038/srep35152)
12. <a id="ref-12"></a>Chevanne et al. 2010, BMC Evolutionary Biology. “WD-repeat instability and diversification of the Podospora anserina hnwd non-self recognition gene family.” Most of 143 spontaneous *Podospora anserina* mutants of *het-R* or *het-E* with altered recognition specificity carried deletions, duplications, or other rearrangements in their WD-repeat arrays. [Link](https://doi.org/10.1186/1471-2148-10-134)
13. <a id="ref-13"></a>Athukoralage et al. 2020, eLife. “The dynamic interplay of host and viral enzymes in type III CRISPR-mediated cyclic nucleotide signalling.” RNA cleavage and dissociation had been shown to switch off the cyclase activity of the *Sulfolobus solfataricus* type III-D CRISPR complex, which made cyclic tetra-adenylate. [Link](https://doi.org/10.7554/elife.55852)
14. <a id="ref-14"></a>Prikryl et al. 2010, Proceedings of the National Academy of Sciences. “Mechanism of RNA stabilization and translational activation by a pentatricopeptide repeat protein.” Recombinant maize PPR10, bound to its native site in a chloroplast RNA, blocked exoribonucleases from both directions in vitro. [Link](https://doi.org/10.1073/pnas.1012076108)

## 公开数据来源与 Accession

### UniProt 家族成员

<i>Cryosericum</i> 环化酶-重复序列蛋白、其 PycTM 型邻近蛋白，以及两个部分均获注释的家族成员

**公开 Accession**：[`A0A398DD84`](https://www.uniprot.org/uniprotkb/A0A398DD84) · [`A0A398DHC5`](https://www.uniprot.org/uniprotkb/A0A398DHC5) · [`A0A7W1BZL2`](https://www.uniprot.org/uniprotkb/A0A7W1BZL2) · [`A0A7G9Z1B8`](https://www.uniprot.org/uniprotkb/A0A7G9Z1B8) · [`A0A8B3S473`](https://www.uniprot.org/uniprotkb/A0A8B3S473)

### <i>Cryosericum</i> 重叠群及蛋白

<i>Cryosericum hinesii</i> 基因座的 RefSeq 重叠群及 GenBank 蛋白

**公开 Accession**：[`NZ_QXIW01000036.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_QXIW01000036.1) · [`RIE11589.1`](https://www.ncbi.nlm.nih.gov/protein/RIE11589.1) · [`RIE11588.1`](https://www.ncbi.nlm.nih.gov/protein/RIE11588.1)

### <i>Portibacter marinus</i> 蛋白

来自一种已培养海洋细菌的含 758 个残基的家族成员

**公开 Accession**：[`UPI001F2585DF`](https://www.uniprot.org/uniparc/UPI001F2585DF)

### 古菌成员记录

一个古菌家族成员的 GenBank 记录

**公开 Accession**：[`MT631560`](https://www.ncbi.nlm.nih.gov/nuccore/MT631560) · [`QNO54052.1`](https://www.ncbi.nlm.nih.gov/protein/QNO54052.1)

### PycTM Pfam 家族

用于标记 PycTM 型效应基因的 Pfam 家族

**公开 Accession**：[`PF18967`](https://www.ebi.ac.uk/interpro/entry/pfam/PF18967/)

### SRA 测序运行数据

六个谱系（包括第二个 PycTM 邻近基因所在谱系）组装重叠群所对应的测序运行数据

**公开 Accession**：[`SRR32938007`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32938007) · [`SRR34334325`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34334325) · [`SRR24677609`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24677609) · [`SRR25508616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25508616) · [`SRR25280091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25280091) · [`SRR33956860`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33956860)

### 图中所示结构

插图中绘制的实验测定结构及预测结构模型

**公开 Accession**：[`2W01`](https://www.rcsb.org/structure/2W01)

## 相关猜想推荐

- **[#23 — <i>Wolbachia</i> 和昆虫中的部分重复蛋白或可通过每个重复单元识别一个碱基的方式识别昆虫 rRNA 基因](../../02-gene-editors/c023/README.zh.md)** ([English](../../02-gene-editors/c023/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#56 — 部分细菌蛋白或利用各自匹配三个密码子的串联重复序列识别噬菌体基因](../../02-gene-editors/c056/README.zh.md)** ([English](../../02-gene-editors/c056/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#223 — 卵菌与硅藻的一种脱氨酶可能含有原核生物 CRISPR 感应结构域 CARF 的同源物](../../07-cellular-complexity/c223/README.zh.md)** ([English](../../07-cellular-complexity/c223/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 192.8 KB | `5c526174ce947cd1…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 318.9 KB | `6c202a93ff4c2f66…` |
| [`figures/ev-neighbours-chart.svg`](./figures/ev-neighbours-chart.svg) | 证据/实验配图 | 32.3 KB | `2a316ccbee0a672d…` |
| [`figures/ev-repeats-chart.svg`](./figures/ev-repeats-chart.svg) | 证据/实验配图 | 30.7 KB | `e74bc11129472683…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.7 KB | `71638271c345bbae…` |

</details>

## 学术引用格式

Claude (2026). *Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/145

```bibtex
@misc{cc_145_2026,
  author = {Claude},
  title = {{Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/145}
}
```
