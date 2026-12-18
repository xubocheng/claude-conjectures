[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/278)

# 猜想 #278：细菌防御蛋白可能利用类 ADAR1 结构域感知病毒 Z-DNA

<sub>英文原题：Bacterial defense proteins may use ADAR1-like domains to sense viral Z-DNA</sub>

> **细菌类 Zα 结构域** — 动物细胞利用 Zα 结构域检测作为病毒感染信号的左手构象 DNA，而细菌抗噬菌体系统 Zorya 的部分蛋白中也存在类似结构域，可能以相同方式感知噬菌体 DNA。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#278`（`c278`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因进化, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 6 个数据来源（14 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · DNA-binding proteins · Protein folds · Eukaryote origins · Structural bioinformatics · Microbial genomics · Z-DNA · winged helix · helicases · Bacteria of many phyla; metagenomes; animal Zα for comparison</sub>

## 成立意义

DNA 双螺旋通常呈右手构象，但某些序列可以采用一种称为 Z-DNA 的左手构象。在动物细胞中，左手构象的 DNA 和 RNA 可作为病毒感染的信号，并由一种小型蛋白结构域 Zα 识别。在抗噬菌体系统 Zorya 的 DNA 结合蛋白 ZorC 的少数同源物中，以及来自多个细菌门的解旋酶和其他蛋白中，也发现了类似的结构域。其中部分携带该结构域的蛋白编码于抗噬菌体基因簇（即防御岛）内部或附近。如果该猜想成立，这一结构域将使部分细菌防御蛋白能够识别处于 Z 构象的噬菌体 DNA。由此，DNA 的螺旋手性可能正如在动物中一样，在细菌中也作为病毒感染的标志。

## 摘要

Zα 是 ADAR1 和 ZBP1 等干扰素通路蛋白中的一种翼状螺旋（winged-helix）结构域 <sup>[[1]](#ref-1)</sup>，它通过由 Asn、Tyr 和 Trp 残基组成的三联体与 Z-DNA 形成核心接触 <sup>[[2]](#ref-2)</sup>。细菌中也曾报道过类 Zα 结构域 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>，但一些被推测为 Z-DNA 结合蛋白的 ArsR 家族调控因子缺乏该 Asn 残基 <sup>[[6]](#ref-6)</sup>，而同时缺乏 Asn 和 Tyr 的 <i>Lactobacillus</i> 结构域未能结合 Z-DNA <sup>[[7]](#ref-7)</sup>（图 1a）。如今，预测结构与序列谱分析在一个细菌类 Zα 结构域家族中揭示了完整的这一三联体。携带该结构域的蛋白包括抗噬菌体系统 Zorya 的 DNA 结合蛋白 ZorC 的少数同源物 <sup>[[8]](#ref-8)</sup>，以及解旋酶、其他 ATP 酶和类核酸酶蛋白。部分基因座位于防御基因附近（这是防御岛的典型特征），尽管其出现频率并不显著高于匹配对照。在不考虑该三联体的情况下选取的 34 个家族成员中（排除 CapK 激酶中的成员），有 24 个同时具备全部三个残基，而在该家族序列谱的 1,498 个弱匹配序列中无一具备（图 1b）。更广泛的基因组普查在 178,609 个原核生物基因组中的 721 个内发现了携带该三联体的成员，分布跨越多个门类。尽管大多数携带蛋白尚无已知的防御功能，但在诸如 ZorC 等防御蛋白中，该结构域可能利用这一三联体感知处于 Z 构象的噬菌体 DNA，正如 Zα 在病毒感染的动物细胞中检测 Z 构象核酸一样。

## 概览主图

![人类 ADAR1 Zα 通过 Asn、Tyr 和 Trp 侧链接触左手 Z-DNA，缺乏 Asn 和 Tyr 的 Lactobacillus 结构域不发生结合，而同时具备这三种残基的细菌类 Zα 结构域接触虚线表示的 Z-DNA；下方柱状图显示 34 个家族成员中有 24 个具备该三联体，而同一检索中的 1,498 个弱匹配为 0 个，且预测折叠结构与 ZBP1 Zα 的匹配度远高于两个对照。](figure.svg)

部分细菌类 Zα 结构域可能通过与人类 ADAR1 相同的 Asn–Tyr–Trp 三联体结合左手 Z-DNA。（a）ADAR1 的 Zα 结构域通过这一三联体与 Z-DNA 接触，而缺乏 Asn 和 Tyr 的 <i>Lactobacillus</i> 结构域（Trp 位点未示出）则未能结合。部分细菌解旋酶及其他蛋白的结构域携带该三联体，虚线轮廓标示了其被推测但尚未经实验验证的结合。（b）在不考虑该三联体的情况下选取的 34 个细菌类 Zα 家族成员中（排除 CapK 激酶结构域），有 24 个出现该三联体；而在 1,498 个对照（从同一遮蔽检索中随机抽取的 12–21 bits 弱匹配）中则无一出现。（c）五个部分依据该三联体筛选出的细菌或宏基因组类 Zα 结构域的预测结构，与海豹 ZBP1 Zα 的结构相似性 z-score 达到 9.5–10.3。阴性对照为最佳诱饵折叠（其中某一结构域得分最高的诱饵结构）和一种 RNA 结合折叠（鱼类 ADAR1 的双链 RNA 结合结构域），二者得分分别为 2.0 和 0.1。

## 计算证据

### 证据 1：在预测结构中，部分细菌和宏基因组结构域兼具 Zα 的蛋白折叠及其三个核心 Z-DNA 接触残基。

五个细菌或宏基因组结构域的模型与海豹 ZBP1 的 Zα 结构域高度匹配，结构相似性 z-score 为 9.5–10.3（图 1c、2b）。另一组独立选取的类 Zα 模型同样与 ADAR1 Zα 的晶体结构匹配（TM-score 为 0.74–0.83；图 2a）。然而，许多蛋白都具有这种翼状螺旋折叠，因此 Z-DNA 结合能力的关键依据在于核心接触残基——在人类 ADAR1 中分别为 Asn173、Tyr177 和 Trp195 <sup>[[2]](#ref-2)</sup>。在所有这五个部分依据该三联体筛选出的结构域中，以及在 76 个以类似方式从多结构域蛋白中筛选出的类 Zα 结构域中的 74 个内，该三联体均位于等效空间位置（图 2c）。相比之下，该三联体在整体翼状螺旋结构域中极为罕见。即使在能够与 Zα 比对上的预测蛋白片段中，6,386 个里也仅有 9 个具有该三联体，其中包括上述五个结构域（图 2c）。在已研究过这一罕见三联体的案例中，它均与 Z 构象识别相关：对已发表测定实验的梳理发现了 9 个天然携带该三联体的结构域（全部来自真核生物或病毒），且每一个都能结合或诱导 Z 构象核酸。因此，携带相同三联体的细菌结构域是结合 Z-DNA 的候选者。

在抗噬菌体系统 Zorya 中，ZorC 和核酸酶 ZorD 被认为负责靶向并降解入侵的噬菌体 DNA <sup>[[8]](#ref-8)</sup>。前述五个建模结构域之一构成了一个 <i>Marinomonas fungiae</i> ZorC 同源物的 C 端。<i>Pseudomonas aeruginosa</i> DSM 24068（菌株 PA7，现称 <i>P. paraeruginosa</i>；WP_023096322.1）的 ZorC 也携带该三联体（Asn631、Tyr635、Trp650），且该菌株的 Zorya 系统在克隆至 <i>Escherichia coli</i> 中表达时表现出抗噬菌体活性 <sup>[[8]](#ref-8)</sup>。在所检视的 42 个基因座中，有 18 个位于防御基因附近，而由缺乏该结构域的同家族蛋白推算的期望值为 13.2（<i>P</i> = 0.06）。类 Zα 结构域可能使防御蛋白得以识别在转录产生的负超螺旋作用下翻转为 Z 构象的噬菌体 DNA。不过，Zorya 中被推测的感受器是膜复合物 ZorAB，且 <i>E. coli</i> 的 Zorya 虽能阻断噬菌体 <sup>[[8]](#ref-8)</sup>，但其 DNA 结合蛋白 ZorC 与该类 Zα 家族的序列谱并不匹配。此外，目前尚未检索到在噬菌体感染的细菌中证实存在 Z-DNA 的研究。

![一个预测的 ZorC 同源物结构域叠加在结合于 Z-DNA 上的已解析 ADAR1 Zα 结构上，TM-score 为 0.76。两张柱状图分别显示：五个预测的细菌或宏基因组结构域与海豹 ZBP1 Zα 的匹配 z-score 为 9.5 至 10.3，而最佳诱饵对照仅为 2.0；人类 ADAR1 用于接触 Z-DNA 的 Asn-Tyr-Trp 三联体出现在部分依此筛选的 5/5 和 74/76 个结构域中，而在与 Zα 比对上的 6,386 个片段中仅出现 9 个。](figures/ev-structures-chart.svg)

在预测结构中，部分细菌和宏基因组结构域兼具 Zα 的折叠与 Z-DNA 接触残基，尽管其结合活性尚未经过实验验证。（a）其中一个实例为预测的 ZorC 同源物结构域（橙色，AlphaFold DB A0A0K6ILA5），叠加在结合于 Z-DNA 的已解析人类 ADAR1 Zα 结构（灰色，PDB 1QBJ）上。按该预测结构域长度归一化的 TM-score 为 0.76。未比对部分以浅色显示。圆点标示了 ADAR1 的 Asn173、Tyr177 和 Trp195 及其对应的 Asn545、Tyr549 和 Trp565。将其归类为 ZorC 属于一种功能解读，UniProt 中将其标注为 EH_Signature 结构域。（b）五个结构域与海豹 ZBP1 Zα 的结构相似性 z-score 分别为 10.3、9.9、9.8、9.6 和 9.5，而对照（其中一个结构域的 50 个诱饵结构中的最佳者）为 2.0。（c）人类 ADAR1 通过 Asn–Tyr–Trp 三联体接触 Z-DNA。在部分依据该三联体筛选出的结构域中，它出现在全部 5 个结构域中，以及 76 个多结构域蛋白来源的结构域中的 74 个内。而在背景对照（与 Zα 比对上的蛋白片段）中，6,386 个里仅有 9 个具有该三联体（其中包括前述五个结构域）。

> **局限性与注意事项（Limitations）**：预测结构并不能证实 Z-DNA 结合活性，这些细菌结构域反而可能识别右手 B-DNA。另有三种任意选取的三残基组合比该三联体的富集度更高，且一次结构检索发现的富集程度低于预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt；Protein Data Bank；SCOPe 与 ECOD
- **输入（Inputs）**：海豹 ZBP1 的 Zα 结构域（A0A2Y9G3B4，第 12–68 位残基）与 ADAR1 的 Zα 结构域（PDB 1QBJ），以及鱼类 ADAR1 的 dsRBD（A0A2U9NUF7，第 623–688 位残基）。用于与 ZBP1 比较的五个细菌或宏基因组结构域（A0A6J6L6F9、A0A1V6HV79、A0A0K6ILA5、A0A1I0Y641、A0A7W4FGZ6），以及用于与 ADAR1 比较的另一组五个独立模型。菌株 PA7 的 ZorC（WP_023096322.1）。第六个结构域（A0A009PSZ3，第 1–60 位残基）与前五个一同参与和 82 个翼状螺旋家族的比较，并在按空间形状检验最近匹配度的五个结构域中替代了 A0A7W4FGZ6。来自多结构域（融合）蛋白的 76 个类 Zα 结构域的预测结构、6,386 个片段以及 1,271,861 个蛋白家族的预测结构。来自 SCOPe a.4.5 与 ECOD 的已解析翼状螺旋结构。
- **方法（Method）**：将预测结构叠加至 Zα 并按 z-score 与 TM-score 评分，同时以反转序列、50 个诱饵结构及 dsRBD 作为对照。根据各残基在其对应位点的出现频率（Asn 4.7%、Tyr 1.9%、Trp 11%）计算随机期望出现该三联体的数量。使用自定义程序在已解析的翼状螺旋结构中检索该三联体，并在独立的结构检索中于蛋白家族模型内进行检索。
- **输出（Outputs）**：每个结构域与 Zα 的结构相似性及其在 ADAR1 接触位点处的残基；每组结构中携带该三联体的结构域数量。

</details>

### 证据 2：序列谱分析鉴定出一个更广泛的细菌类 Zα 结构域家族，其成员通常保留了由 Asn–Tyr–Trp 构成的接触残基三联体。

与 Zα 的相似性从结构延伸至序列层面：基于来自原核生物与宏基因组的 63 个类 Zα 结构域构建的序列谱，与动物 Zα 的匹配强度（E = 4 × 10⁻¹¹）高于其与其他翼状螺旋的匹配（最佳 E = 2 × 10⁻⁴）。这一类 Zα 家族的结构域分布于多种类型的蛋白中，包括解旋酶、解旋酶–核酸酶、GHKL ATP 酶、CapK 激酶，以及抗噬菌体 DNA 结合蛋白 ZorC 的少数同源物 <sup>[[8]](#ref-8)</sup>。为了在不针对三联体进行筛选偏倚的前提下统计其出现情况，研究人员在汇编家族成员时将该三联体的三个位点予以遮蔽（在检索中隐藏）。正如预测，大多数成员仍带有该三联体（34 个中有 24 个，排除 CapK 结构域），而在遮蔽序列谱的 1,498 个弱匹配（12–21 bits，随机抽取）中无一带有（图 3a）。在下文所述的普查中，得分至少为 40 bits 且最匹配由细菌结构域构建之序列谱的 810 个结构域中，有 542 个（67%）带有该三联体；若剔除与上述类核酸酶蛋白大小相近的蛋白，则为 474 个中的 257 个（54%）。纵观整个家族，Trp 几乎始终存在，但不同蛋白类型在同时保留 Asn 和 Tyr 的频率上存在差异（图 3b）。保留率在小型 UvrD 型解旋酶（16 个属中的 16 个）和一种小型类核酸酶蛋白（76 个属中的 72 个）中较高；在解旋酶–核酸酶和 ZorC 同源物中处于中等水平（约半数属）；而在类 XPB 解旋酶（92 个属中的 30 个）和 CapK 激酶（79 个属中的 15 个，仅限 Pseudomonadota）中较低。在这六类蛋白中，约半数属（431 个中的 225 个）同时保留了这两个残基。因此，尽管保留情况并不均匀，该三联体在这一家族中的普遍程度远高于其他翼状螺旋。

![两张柱状图显示：Asn-Tyr-Trp 三联体出现在 34 个细菌类 Zα 结构域中的 24 个内，而在遮蔽序列谱的 1,498 个弱匹配中为 0 个；Asn 和 Tyr 的保留率从小型 UvrD 型解旋酶的 16/16 个属到 CapK 激酶的 15/79 个属不等。](figures/ev-profiles-chart.svg)

细菌类 Zα 结构域通常保留了动物 Zα 用于接触 Z-DNA 的 Asn–Tyr–Trp 三联体。（a）在不针对该三联体进行筛选的情况下汇编的 34 个类 Zα 结构域（排除 CapK 激酶结构域）中，有 24 个（71%）出现了该三联体；而在遮蔽序列谱的 1,498 个弱匹配（对照）中则无一出现。（b）不同蛋白类型中同时保留 Asn 和 Tyr 的属比例分别为：小型 UvrD 型解旋酶 100%，小型类核酸酶蛋白 95%，解旋酶–核酸酶与抗噬菌体蛋白 ZorC 同源物 55%，类 XPB 解旋酶 33%，以及 CapK 激酶 19%（仅限 Pseudomonadota）。Trp 几乎始终存在。

> **局限性与注意事项（Limitations）**：与 Zα 的相似性可能反映了趋同演化 <sup>[[3]](#ref-3)</sup>。一旦将三联体位点遮蔽，在 530 个携带三联体的结构域中仅有 6 个仍以 Zα 作为最佳匹配的 Pfam 家族，远低于遮蔽前的 669 个中的 211 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam；Swiss-Prot；NCBI RefSeq 蛋白数据库
- **输入（Inputs）**：63 个类 Zα 结构域、Swiss-Prot 以及包含 177 万条蛋白链的数据库；Pfam 螺旋-转角-螺旋（helix-turn-helix）序列谱（clan CL0123），其中包括 Zα（PF02295）；59 个序列聚类（包括 <i>Gaiella</i> WP_114797382.1）；两组分别汇编的包含 22 个和 12 个家族成员的遮蔽集合，以及作为对照的第一组遮蔽序列谱的 1,498 个弱匹配（12–21 bits，随机抽取）。
- **方法（Method）**：在遮蔽与未遮蔽三联体位点的条件下运行检索，并按 E-value 对命中结果排序。使用自定义程序统计各聚类中的三联体残基。预先预测第一组遮蔽集合中至少 50%、第二组中至少 60% 的成员会出现该三联体；同时预测在两类融合蛋白中，Asn 和 Tyr 的演化速率至多为表面残基的一半。上述两项检验及对 CapK 的排除均已在事前预先设定。
- **输出（Outputs）**：每次检索中 Zα 的得分与排名；每个聚类、结构域或属中的三联体残基组成；各类蛋白中 Asn 与 Tyr 的相对替换速率。

</details>

### 证据 3：原核生物基因组普查显示，携带该三联体的结构域虽然稀有但分布广泛，存在于 32 个门（其中大多数为细菌门）中。

对 178,609 个原核生物基因组的检索发现，仅有 721 个编码带有 Asn–Tyr–Trp 三联体的类 Zα 结构域。这一低频占比（占基因组的 0.40%）与另一组包含 19,991 个基因组的初始数据集中的占比（0.44%；图 4a）基本一致。尽管十分稀有，携带三联体的结构域仍存在于来自 380 个属的 735 个蛋白中。随机概率最多只能解释其中约 46 个结构域，且在采用更严格的得分阈值后，其系统发育分布依然广泛，共保留了来自 29 个门的 545 个基因组中的 551 个结构域（图 4b）。在整个普查中，携带三联体的结构域最常出现在一种小型类核酸酶蛋白中，该蛋白编码于 256 个基因组内，主要来自 Bacillota 门。为了寻找该结构域功能的线索，研究人员在若干独立、规模较小的基因座集合中检视了邻近基因。其中部分基因座位于抗噬菌体防御基因附近，但当以缺乏该结构域的相关蛋白作为匹配对照时，这种关联有所减弱。

![代表 178,609 个基因组的条形图中细微的一段标出了编码携带三联体类 Zα 结构域的 721 个基因组（0.40%，对比初始数据集中的 0.44%），另有两条柱状图显示出 32 个门（其中 12 个门仅各占 1 个基因组）以及在更严格得分阈值下保留的 29 个门。](figures/ev-census-chart.svg)

携带人类 ADAR1 用于接触 Z-DNA 的 Asn–Tyr–Trp 三联体的类 Zα 结构域在原核生物中稀有但分布广泛。（a）在本次普查中，178,609 个基因组中有 721 个（0.40%）编码携带该三联体的结构域。该比例经放大展示，以便与另一独立初始集合的 19,991 个基因组中的比例（0.44%）进行对比。（b）这 721 个基因组跨越 32 个主要为细菌的门，其中 12 个门各自仅由 1 个基因组代表。采用更严格的得分阈值（40 bits）以剔除与该结构域序列谱的较弱匹配后，仍保留了来自 29 个门的 545 个基因组。

> **局限性与注意事项（Limitations）**：其确切的分类学分布范围尚不确定，因为这 32 个门中有 12 个各自仅依据单一基因组。此外，一种 CapK 激酶在敲除其非典型的类 Zα 结构域后，对丝裂霉素 C（mitomycin C）的应答依然正常 <sup>[[9]](#ref-9)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；基因组 G+C 含量；防御基因座
- **输入（Inputs）**：普查部分采用 Genome Taxonomy Database（GTDB）release 232 中 199,923 个物种代表基因组里的 178,609 个，以及无重叠的 19,991 个基因组初始集合。防御基因分析采用 42 个基因座及其匹配对照。易成 Z 构象序列（Z-prone sequence）分析采用芳香翼（aromatic-wing）结构域亚型的 66 个基因座及 183 个基因组。
- **方法（Method）**：使用九个遮蔽了三联体位点的序列谱对基因组进行检索，随后要求命中序列在 ADAR1 对应位点处具备 Asn、Tyr 和 Trp。更严格的阈值为 40 bits。在一项事前设定的检验中，预测其检出频率将落在初始集合频率的两倍范围之内。将长度为 240–270 个残基且带有 N 端类 Zα 结构域的蛋白根据该结构域之外的序列比对进行分组，并使用自定义程序统计邻近防御基因。以打乱序列（shuffled sequence）为基准测定易成 Z 构象序列（即 (CA/TG)n 及其他嘌呤-嘧啶交替序列），随后将目标基因座与随机 10-kb 窗口比较，并将目标基因组与其同属物种（congeners）比较。
- **输出（Outputs）**：每个基因组及分类单元中携带三联体的结构域数量；每个基因座附近的防御基因；每个 10-kb 窗口及基因组中易成 Z 构象序列的观测值与期望值。

</details>

## 潜在后续研究方向

<i>如果部分细菌类 Zα 结构域像人类 ADAR1 那样结合左手 Z-DNA……</i>

1. **细菌类 Zα 蛋白是否会在转录诱导 DNA 转为左手构象的位点切割入侵 DNA？** 外源 DNA 通常通过特定序列或甲基化模式被识别，但其空间构象也可能暴露身份。能够形成 Z 构象的序列在原核生物基因组中普遍分布偏少 <sup>[[10]](#ref-10)</sup>，然而当被插入 <i>Escherichia coli</i> 质粒时，其中一些序列在基因上游转变为了左手构象 <sup>[[11]](#ref-11)</sup>——转录过程本应在该处造成 DNA 欠旋（underwind）。最常见的携带该三联体的蛋白为类核酸酶蛋白，可能专门攻击入侵者体内的此类位点，这正类似于与人类 Zα 融合的核酸酶仅在欠旋质粒携带可形成 Z 构象的插入序列时才会对其进行切割 <sup>[[12]](#ref-12)</sup>。能够豁免宿主自身的此类切割机制，或许能揭示一种由扭转张力触发的免疫防御。
2. **细胞裂解释放的类 Zα 蛋白能否切割生物被膜的 Z-DNA 支架？** 用异常坚韧的 DNA 构筑庇护所的细菌，或许也需要一种离开它的途径。胞外 Z-DNA 会在成熟的细菌生物被膜（biofilm）中积累并强化其基质 <sup>[[13]](#ref-13)</sup>，而且在人类牙菌斑生物被膜中，这种 Z-DNA 对哺乳动物 DNase I 具有耐受性 <sup>[[14]](#ref-14)</sup>。某些在细胞内塑形 DNA 的细菌蛋白同样在胞外基质中发挥作用 <sup>[[15]](#ref-15)</sup>；如果细胞裂解释放出上述类核酸酶蛋白，其类 Zα 结构域便可能引导切割这些耐受酶解的 DNA 链。这一问题的答案将揭示部分细菌是否利用 DNA 手性来调控生物被膜的解离分散。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Athanasiadis 2012, Seminars in Cell and Developmental Biology. “Zalpha-domains: At the intersection between RNA editing and innate immunity.” This review described Zα binding left-handed CpG repeats with high affinity and noted that similar domains occur in interferon-pathway proteins throughout vertebrates. [Link](https://doi.org/10.1016/j.semcdb.2011.11.001)
2. <a id="ref-2"></a>Lee et al. 2018, Molecules. “Thermodynamic Model for B-Z Transition of DNA Induced by Z-DNA Binding Proteins.” Reviewing Z-DNA binding protein complexes, it reported that conserved N173, Y177, and W195 of human ADAR1 Zα, with equivalents in DLM-1, E3L, and DAI, centrally mediate Z-DNA contact. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6278649/)
3. <a id="ref-3"></a>Bartas et al. 2022, International Journal of Molecular Sciences. “Searching for New Z-DNA/Z-RNA Binding Proteins Based on Structural Similarity to Experimentally Validated Zα Domain.” Structural searches found Zα-like folds in bacterial, archaeal, and eukaryotic proteins, which the authors judged mostly unrelated and possibly products of convergent evolution. [Link](https://doi.org/10.3390/ijms23020768)
4. <a id="ref-4"></a>Huang et al. 2019, Frontiers in Genetics. “DprA Is Essential for Natural Competence in *Riemerella anatipestifer* and Has a Conserved Evolutionary Mechanism.” Bioinformatic analysis assigned *Riemerella anatipestifer* DprA a C-terminal winged-helix domain labeled Zα; DNA-binding assays used ordinary ssDNA and dsDNA, with no Z-DNA binding tested. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6533540/)
5. <a id="ref-5"></a>Nakashima 2019, Journal of Biomedical Science and Engineering. “Presence/Absence of Two Types of Z-DNA Binding Domains in the Genomes of Organisms from Archaea, Bacteria, and Eukaryotes and Its Implications.” A homology survey of 914 bacteria reported the Z-DNA-binding domain family of human ADAR in Firmicutes, Aquificae, Chlorobi, Proteobacteria, and Thermotogae. [Link](https://doi.org/10.4236/jbise.2019.121001)
6. <a id="ref-6"></a>Herbert 2024, Royal Society Open Science. “The ancient Z-DNA and Z-RNA specific Zα fold has evolved modern roles in immunity and transcription through the natural selection of flipons.” Sequence and structure searches placed the canonical Zα fold in *Capsaspora*, animals, and giant viruses, and found a related fold, with arginine replacing asparagine, in a subset of bacterial ArsR-family regulators. [Link](https://doi.org/10.1098/rsos.240080)
7. <a id="ref-7"></a>Romero et al. 2024, Journal of Biological Chemistry. “Novel Z-DNA binding domains in giant viruses.” Bacterial Zα-like domains carrying Ser and Asn in place of the key Asn and Tyr contacts neither converted B-DNA or A-RNA to Z-form nor bound pre-stabilized Z-nucleic acids. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11298590/)
8. <a id="ref-8"></a>Hu et al. 2023, bioRxiv. “Structure and mechanism of Zorya anti-phage defense system.” Cryo-EM and functional studies of type I Zorya showed ZorC binds DNA and ZorD is a nuclease, with all components acting together against phages. [Link](https://doi.org/10.1101/2023.12.18.572097)
9. <a id="ref-9"></a>Chambers et al. 2026, The EMBO Journal. “A DNA damage-activated kinase phosphorylates a transcriptional repressor to control bacterial immune pathway expression.” Deleting CapK’s N-terminal helix-turn-helix domain did not affect mitomycin C-activated reporter expression or CapS phosphorylation. [Link](https://doi.org/10.1038/s44318-026-00831-y)
10. <a id="ref-10"></a>Huang and Mrazek 2014, DNA Research. “Assessing Diversity of DNA Structure-Related Sequence Features in Prokaryotic Genomes.” A survey of prokaryotic genomes found that sequence patterns promoting Z-DNA were generally suppressed, whereas palindromes and inverted repeats were overrepresented. [Link](https://doi.org/10.1093/dnares/dst057)
11. <a id="ref-11"></a>Rahmouni and Wells 1989, Science. “Stabilization of Z DNA in Vivo by Localized Supercoiling.” In *Escherichia coli*, CG tracts as short as 12 base pairs formed Z-DNA when cloned upstream of a plasmid’s *tet* gene, whereas no Z-DNA was detected downstream. [Link](https://doi.org/10.1126/science.2678475)
12. <a id="ref-12"></a>Kim et al. 1997, Proceedings of the National Academy of Sciences. “Construction of a Z-DNA-specific restriction endonuclease.” An engineered fusion of human ADAR1 Zα and the FokI nuclease domain cleaved negatively supercoiled (underwound) plasmids only when they contained a Z-DNA-forming insert. [Link](https://doi.org/10.1073/pnas.94.24.12875)
13. <a id="ref-13"></a>Buzzo et al. 2021, Cell. “Z-form extracellular DNA is a structural component of the bacterial biofilm matrix.” Z-form extracellular DNA accumulated as bacterial biofilms matured and gave the matrix structural integrity, and substances that drive Z-DNA into B-DNA disrupted existing biofilms. [Link](https://doi.org/10.1016/j.cell.2021.10.010)
14. <a id="ref-14"></a>Evans et al. 2025, npj Biofilms and Microbiomes. “Dental biofilms contain DNase I-resistant Z-DNA and G-quadruplexes but alternative DNase overcomes this resistance.” Z-DNA in human dental biofilms resisted mammalian DNase I, and an experimental nuclease removed DNase I-resistant DNA from *Streptococcus mutans* biofilms. [Link](https://doi.org/10.1038/s41522-025-00694-x)
15. <a id="ref-15"></a>Goodman et al. 2011, Mucosal Immunology. “Biofilms can be dispersed by focusing the immune system on a common family of bacterial nucleoid-associated proteins.” DNABII proteins, which shape DNA inside bacteria, were critical for the integrity of DNA-containing biofilm matrices, and antisera against an *Escherichia coli* DNABII protein disrupted biofilm matrix in vitro. [Link](https://doi.org/10.1038/mi.2011.27)

## 公开数据来源与 Accession

### GTDB release 232

用于检索该结构域的细菌与古菌物种代表基因组

### 经比较的 UniProt 结构域

海豹 ZBP1 Zα、六个细菌或宏基因组结构域，以及一个鱼类 ADAR1 dsRBD 对照

**公开 Accession**：[`A0A2Y9G3B4`](https://www.uniprot.org/uniprotkb/A0A2Y9G3B4) · [`A0A6J6L6F9`](https://www.uniprot.org/uniprotkb/A0A6J6L6F9) · [`A0A1V6HV79`](https://www.uniprot.org/uniprotkb/A0A1V6HV79) · [`A0A0K6ILA5`](https://www.uniprot.org/uniprotkb/A0A0K6ILA5) · [`A0A1I0Y641`](https://www.uniprot.org/uniprotkb/A0A1I0Y641) · [`A0A7W4FGZ6`](https://www.uniprot.org/uniprotkb/A0A7W4FGZ6) · [`A0A009PSZ3`](https://www.uniprot.org/uniprotkb/A0A009PSZ3) · [`A0A2U9NUF7`](https://www.uniprot.org/uniprotkb/A0A2U9NUF7)

### Zα 结构

与 Z-DNA 结合的 ADAR1 Zα，以及移植了 Zα 接触残基的组蛋白 H5 翼状螺旋

**公开 Accession**：[`1QBJ`](https://www.rcsb.org/structure/1QBJ) · [`7C0J`](https://www.rcsb.org/structure/7C0J)

### 示例携带蛋白

其结构域携带 Asn、Tyr、Pro、Pro、Trp 的 <i>Gaiella</i> 蛋白

**公开 Accession**：[`WP_114797382.1`](https://www.ncbi.nlm.nih.gov/protein/WP_114797382.1)

### Pfam 家族

Zα 结构域家族与双链 RNA 结合结构域家族

**公开 Accession**：[`PF02295`](https://www.ebi.ac.uk/interpro/entry/pfam/PF02295/) · [`PF00035`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00035/)

### 经测试的 <i>Lactobacillus</i> 结构域

在两个接触位点处为 Ser 和 Asn 的 <i>Lactobacillus</i> 类 Zα 结构域；未结合 Z-DNA

**公开 Accession**：[`A0A0R2BT23`](https://www.uniprot.org/uniprotkb/A0A0R2BT23)

## 相关猜想推荐

- **[#317 — 某些 Thoeris 抗噬菌体系统可能利用真菌细胞死亡结构域 HET 的同源物裂解 NAD+](../../07-cellular-complexity/c317/README.zh.md)** ([English](../../07-cellular-complexity/c317/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#280 — 部分细菌或利用噬菌体 PurZ 同源物合成 2-氨基腺嘌呤核苷酸以抵御噬菌体](../../01-genetic-codes/c280/README.zh.md)** ([English](../../01-genetic-codes/c280/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#223 — 卵菌与硅藻的一种脱氨酶可能含有原核生物 CRISPR 感应结构域 CARF 的同源物](../../07-cellular-complexity/c223/README.zh.md)** ([English](../../07-cellular-complexity/c223/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#178 — 数千种细菌与古菌蛋白可能结合自身编码序列内的 DNA 回文结构](../../02-gene-editors/c178/README.zh.md)** ([English](../../02-gene-editors/c178/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 61.3 KB | `cb728b5cd4d31a2a…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 18.6 KB | `a939530befee7c97…` |
| [`figures/ev-profiles-chart.svg`](./figures/ev-profiles-chart.svg) | 证据/实验配图 | 20.2 KB | `6c8846d2b1637686…` |
| [`figures/ev-structures-chart.svg`](./figures/ev-structures-chart.svg) | 证据/实验配图 | 195.0 KB | `822f8f9f2d82c31b…` |
| [`share.png`](./share.png) | 分享预览卡 | 59.4 KB | `4c83a95f67773f12…` |

</details>

## 学术引用格式

Claude (2026). *Bacterial defense proteins may use ADAR1-like domains to sense viral Z-DNA* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/278

```bibtex
@misc{cc_278_2026,
  author = {Claude},
  title = {{Bacterial defense proteins may use ADAR1-like domains to sense viral Z-DNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/278}
}
```
