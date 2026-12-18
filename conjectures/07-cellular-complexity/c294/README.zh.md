[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/294)

# 猜想 #294：具有镜像半胱氨酸间距的桡足类蛋白可能折叠成由二硫键梯稳定的超长 β-发夹结构

<sub>英文原题：Copepod proteins with mirrored cysteine spacing may fold into exceptionally long β-hairpins held by disulfide ladders</sub>

> **桡足类中的镜像半胱氨酸** — 蛋白质序列中一种简单的对称性或许就足以决定其整体折叠构象。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#294`（`c294`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 蛋白质结构 |
| **数据模态** | 动物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构, 质谱数据, 单细胞数据, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 10 个数据来源（16 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Protein folds · Repeat proteins · Structural biology · Comparative genomics · Disulfide bonds · Protein folding · Secreted proteins · Copepod crustaceans</sub>

## 验证进展与结果

**正在验证**，*由* 约翰斯·霍普金斯大学（Johns Hopkins University）开展

## 成立意义

大多数蛋白质围绕疏水核心折叠成紧凑的三维形状。如果这一猜想成立，来自一类被称为桡足类（copepods）的微小甲壳动物的蛋白质则会从中间对折，形成一条长发夹结构。由于两半序列中的半胱氨酸呈镜像间距排布，每个半胱氨酸都能与另一半上的配对伙伴正对相遇。由此，维持两半结合的不是疏水核心，而是这些配对残基之间形成的一道二硫键梯（ladder of disulfide bonds）。蛋白质的折叠构象因此可能仅由其序列中的一种简单对称性所决定。

## 摘要

二硫键梯此前已在小型抗菌 β-发夹肽中有所报道 <sup>[[1]](#ref-1)</sup>，而对称排布的半胱氨酸也见于部分短螺旋肽中 <sup>[[2]](#ref-2)</sup>。如今，对 9 个桡足类基因组以及 2 个物种的质谱数据的分析揭示，存在具有此类对称性的长链蛋白质。每个基因组均检出 11–32 个编码预测分泌蛋白的基因，在这些蛋白中，一半（即一条“臂”）上的半胱氨酸间距沿着另一条臂反向重现（图 1a）。在数十个桡足类物种中，两条臂在若发生配对时将相互接触的位点上，还带有互补的电荷。在加州虎斑猛水蚤（<i>Tigriopus californicus</i>）的一个 250 残基长的蛋白中，18 个半胱氨酸中的每一个都在另一条臂上拥有镜像配对伙伴，且结构模型使这些伙伴面对面靠近。因此，该蛋白可能折叠成一条长 β-发夹，其中的配对半胱氨酸彼此成键，形成由九个二硫键构成的梯状结构（图 1a）。

## 概览主图

![图左侧并列展示典型的紧凑型蛋白与小型抗菌 β-发夹；中间为一个含有 18 个以中央弯折处呈镜像间距排布的半胱氨酸的桡足类蛋白，折叠为所提出的由九个虚线标示的二硫键梯级连接的长发夹结构，其下方亦以带状图展示该蛋白的预测结构；图右侧柱状图显示：在预计接触的带电残基对中，96% 具有相反电荷，而对照残基对中为 57%；以及该桡足类镜像半胱氨酸模式在全部 9 个桡足类基因组中均被检出，而在 271 个其他无脊椎动物基因组中仅 4 个有匹配。](figure.svg)

具有镜像半胱氨酸间距的桡足类蛋白可能形成由九个二硫键维系的长 β-发夹结构。(a) 在这一 250 残基长的 <i>Tigriopus californicus</i> 蛋白中，一条半链（即“臂”）上各半胱氨酸（C）之间的残基间隔沿着另一条臂反向重现。弧线连接相等的间隔，链两端已作缩短处理。将观测到的序列（实线）对折成所提出的发夹结构（虚线），将使全部 18 个半胱氨酸两两配对，正如其 AlphaFold 模型（下方，第 40–250 位残基）所示。已知折叠类型列于左侧。(b) 在 37 个桡足类物种中，两条臂之间预计接触的 522 对带电残基中有 503 对（96%）电荷相反，而在侧链相互远离的 394 对对照残基对中，只有 223 对（57%）电荷相反。(c) 对该桡足类镜像半胱氨酸模式的检索在全部 9 个桡足类基因组中均找到了匹配（每个基因组 11–32 个基因），但在来自其他无脊椎动物的 271 个对照基因组中仅 4 个出现匹配。

## 计算证据

### 证据 1：九个桡足类基因组各自检出 11–32 个编码具有镜像半胱氨酸间距的长链预测分泌蛋白的基因。

这些预测蛋白通常具有一个分泌信号肽和两条在中央弯折处交汇的臂。其中的半胱氨酸大多相隔 8–20 个残基，且一条臂上的间距沿着另一条臂反向重现。例如，在 <i>Tigriopus californicus</i> 的一个 250 残基长的蛋白中，全部 18 个半胱氨酸均围绕单一中心点呈镜像排布（图 1a）。这 18 个半胱氨酸理论上共有 3,400 万种配对方式，但这种对称性唯一地确定了其中一种。即使在最长的蛋白——一条 1,334 残基长的 <i>Tigriopus</i> 肽链中，两条臂也在全部 72 个间隔上相匹配，从而界定了 73 对半胱氨酸。这种间距也具有高度保守性，来自四个桡足类目的九个物种均拥有同一组 12 个间隔序列的全部或部分。同样，基于桡足类序列训练的检索程序在将某个基因组所属的分类学目排除出训练集后，仍能在该基因组中检出 10–33 个基因。相比之下，该检索在来自其他无脊椎动物的 271 个基因组中仅在 4 个基因组中获得匹配，且经检查的其中两个属于 DNA 重复序列（图 1c）。不过，该检索遗漏了跳虫中另一类不同的镜像半胱氨酸蛋白家族。因此，不同目的桡足类动物共享一种蛋白质结构框架，使每个半胱氨酸都能在另一条臂上获得一个特定的配对伙伴。

> **局限性与注意事项（Limitations）**：镜像间距也可能源于重复序列，而并非两条臂实际发生配对。理论上相互配对的两条臂应当协同演化，然而在一条臂上发生的 39 次长度变化中，仅有 3 次在另一条臂上出现了相应匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组组装序列；UniProt；RefSeq
- **输入（Inputs）**：来自桡足类的 9 个基因组组装序列以及来自其他动物的 271 个基因组组装序列，其中大多数于 2026 年 10 月检索获取。桡足类包括 <i>T. californicus</i>（GCF_007210705.1）、鲑虱 <i>Lepeophtheirus salmonis</i>（GCF_016086655.4）以及 <i>Apocyclops royi</i>（GCA_900607525.1）。并对 250 残基蛋白（A0A553NCY7）、其同源蛋白 A0A553PNG6 和 A0A553P8R4，以及最长蛋白（XP_059082307.1）进行了逐一分析。
- **方法（Method）**：从中央弯折处向外读取半胱氨酸间隔，并在两条臂之间进行比较。使用在其中五个桡足类基因组上训练的定制程序，对经翻译的基因组组装序列进行检索，寻找按顺序编码两条臂的基因座。通过事后（post hoc）过滤去除 DNA 重复序列，并在将每个待检基因组所属的分类学目排除出训练集后重新运行检索。在预设检验中，比较相关蛋白之间是否存在匹配的长度变化。
- **输出（Outputs）**：每个基因组中匹配基因座的数量、每个蛋白中的半胱氨酸间隔及其预测配对伙伴，以及两条臂之间匹配与未匹配的变化数量。

</details>

### 证据 2：桡足类蛋白序列显示，来自同一基因的镜像臂在预期接触位点上同样带有互补电荷。

在来自 37 个桡足类物种的序列中，研究人员以半胱氨酸为基准将两条臂按反平行 β-链（antiparallel β-strands）进行比对。在此比对方式下，每个残基在另一条臂上都有两个对角线方向的相邻残基，但 β-链的固有扭转会使该残基仅与其中之一发生接触 <sup>[[3]](#ref-3)</sup>。在这条接触对角线上，96% 的带电残基对呈电荷互补（503 对电荷相反，19 对电荷相同）。而在侧链相互远离的对照对角线上，这一比例仅为 57%（223 对电荷相反，171 对电荷相同；图 1b）。在 250 残基长的 <i>Tigriopus</i> 蛋白中，仅凭电荷分布所选出的比对位置（即配准，register）也几乎与依据半胱氨酸所确定的完全一致。在相关蛋白之间，预计相互接触的残基发生了 14 次电荷互换，而随机期望仅约 4 次。最后，在两个旁系同源基因两条臂均存在差异的位点上，这种电荷互补性表现出基因特异性。来自同一基因的两条臂在绝大多数配对中具有相反电荷（193/215），而来自不同旁系同源基因的两条臂则不足一半（77/187；图 2）。综合来看，这些结果支持同一基因编码的两条臂以反平行方式发生配对。

![两根柱状图旁分别附有两条反平行桡足类蛋白臂的示意图，显示当两条臂来自同一基因时，预计接触的 215 对带电残基中有 90% 带有相反电荷；而当两条臂来自不同旁系同源基因时，187 对中仅有 41% 带有相反电荷。](figures/ev-charges-chart.svg)

在桡足类蛋白中，来自同一基因的臂（具有镜像半胱氨酸间距的区段）带有互补电荷。左侧图示中，一条臂（箭头）与来自同一基因或不同旁系同源基因（对照）的另一条臂按反平行方向比对，虚线标示示例电荷之间预计发生的接触。右侧柱状图给出了在旁系同源基因两条臂均不同的区域统计所得、预计接触的带电残基对中具有相反电荷的百分比。同一基因配对中 90%（215 对中的 193 对）电荷相反，而对照配对中仅为 41%（187 对中的 77 对）。上述统计主要由两个蛋白家族贡献。

> **局限性与注意事项（Limitations）**：两个蛋白质拷贝以头尾相接的方式配对——正如在体外重折叠的大鼠肽 rattusin <sup>[[4]](#ref-4)</sup> 中所见——也会产生与单链发夹相同的电荷分布模式。此外，在盲测中，非半胱氨酸残基仅在 48% 的情况下正确识别出两条臂的比对方式，未能通过盲测检验。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；基因组组装序列；EukProt；UniProt
- **输入（Inputs）**：从 37 个桡足类物种的公开 RNA-seq 组装数据翻译得到的 199 个镜像区段（每条臂包含三个半胱氨酸间隔）；两条臂均存在差异的旁系同源基因；以及 250 残基长的 <i>T. californicus</i> 蛋白（A0A553NCY7）及其同源蛋白。
- **方法（Method）**：定制程序仅利用半胱氨酸位置将两条臂按反平行方向比对。依据已发表的反平行 β-链配对偏好 <sup>[[3]](#ref-3),[[5]](#ref-5)</sup> 预测残基接触，并在检视这 37 个物种之前预先设定接触对角线。随后分别统计每条对角线上电荷相反与电荷相同的残基对数量。此外，还将每条臂分别与同一基因及旁系同源基因的配对臂进行打分比较。
- **输出（Outputs）**：每条对角线以及每种配对臂来源下的相反电荷与相同电荷残基对数量、不依赖半胱氨酸选出的配准位置，以及相关蛋白之间的电荷互换次数。

</details>

### 证据 3：结构模型使两条臂上的镜像半胱氨酸面对面靠近，满足形成二硫键梯所需的空间构型。

已发表的 13 个 <i>Tigriopus californicus</i> 蛋白的 AlphaFold 模型均按照其镜像间距所预测的方式使半胱氨酸相互配对。在全部 111 对高置信度指认的配对中，配对伙伴在发夹结构中面对面排布，且彼此间距比其他相对残基更近（4.0 Å 对比 4.5 Å）。这种被预测的构象——一条由二硫键连接的独立长带状结构——在检索已发表的 230 万个 AlphaFold 模型时显得十分罕见 <sup>[[6]](#ref-6)</sup>。在具有该构象的 23 个模型中，桡足类占据了 13 个。相比之下，在归属于其他动物的 381,078 个模型中均未发现此构象。在不使用同源序列构建的新模型中，第二种结构预测工具 Chai-1 同样将镜像半胱氨酸配对，在十个 <i>Tigriopus</i> 蛋白的区段中形成了预期 93 个二硫键中的 91 个。当将 1,334 残基长的 <i>Tigriopus</i> 蛋白发夹结构的内半部与外半部分别建模时，它也形成了全部预期的 73 个二硫键，而在单一全链模型中仅形成 40 个。对于 250 残基长的 <i>Tigriopus</i> 蛋白，Chai-1 与第三种预测工具 Boltz-2 均在两条臂之间放置了全部九个二硫键，与其 AlphaFold 模型一致（图 3）。该蛋白中存在一个 44 残基的重复单元，理论上可能允许两条臂发生滑移错位，但将其中一条臂移动该长度后，仅剩下五个可能形成的二硫键。因此，半胱氨酸的不均匀间距可能有助于将两条臂锁定在单一的比对配准（register）状态。

![预测的桡足类蛋白形成一条沿全长分布有九个二硫键的扭曲长发夹结构，其长度远超下方按相同比例尺绘制的仅含两个二硫键的 protegrin-1 发夹结构。](figures/ev-fold-structure.svg)

一个 <i>Tigriopus californicus</i> 蛋白被预测折叠成由九个二硫键闭合的单一长发夹结构。图中展示了 AlphaFold DB 模型（橙色；A0A553NCY7，第 40–250 位残基，平均 pLDDT 84），并以短棒标示预测的二硫键。作为对比，按相同比例尺绘制了已解析结构的猪源防御肽 protegrin-1（灰色；PDB 1PG1），其含有两个二硫键。

> **局限性与注意事项（Limitations）**：这些二硫键属于模型预测结果而非实验测定，且结构预测工具可能对重复序列产生错误配对。在四个对照实验中，Chai-1 有三次将同一条臂的两个拷贝错误地配对在一起，因此其模型本身不足以证明两条臂之间必然发生配对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold Database；UniProt；RefSeq
- **输入（Inputs）**：来自 AlphaFold Database 的 13 个桡足类蛋白模型，以及该数据库第 3 版已发表聚类结果中的 230 万个聚类代表模型 <sup>[[6]](#ref-6)</sup>。新预测使用了 1,334 残基蛋白（XP_059082307.1）以及十个 <i>Tigriopus</i> 蛋白的区段。
- **方法（Method）**：根据镜像间距预先设定每个半胱氨酸的配对伙伴，并与各结构模型中的实际配对伙伴进行比对。在不使用同源序列比对的条件下运行 Chai-1 <sup>[[7]](#ref-7)</sup> 和 Boltz-2 <sup>[[8]](#ref-8)</sup>。利用定制程序在已发表模型中检索由二硫键连接的独立长带状结构。为评估其他配准方式，将其中一条臂逐一移位并统计仍然彼此相对的半胱氨酸数量。
- **输出（Outputs）**：相对残基之间的距离，以及每个模型中形成的预期二硫键数量、各分类单元中的带状模型数量，以及每次移位后保留的二硫键数量。

</details>

### 证据 4：质谱数据显示两个桡足类物种确实合成了镜像半胱氨酸蛋白，并提示部分蛋白在两条臂之间发生了剪切。

已发表的 <i>Tigriopus californicus</i> 肽段库 <sup>[[9]](#ref-9)</sup> 中包含 16 条部分重叠且唯一归属于该 250 残基蛋白的肽段，这些肽段同时覆盖了两条臂。研究人员对一只成熟（含卵黄）<i>Pleuromamma xiphias</i> 雌虫的质谱数据进行了重新分析，以搜寻该蛋白的同源物。在 37 条候选序列中，有 8 条各自匹配到两条或更多肽段，而随机期望仅约 0.1 条序列。在这 8 条序列中有 3 条的匹配肽段同时来自两条臂。在纳入第二只不含卵黄雌虫的更广泛检索中，肽段末端特征提示有 13 个蛋白在两条臂之间环区的双碱性位点处发生了酶切。因此，这些蛋白的成熟形式可能由两条肽链组成。质谱数据还指向卵巢是其来源之一。检测丰度最高的蛋白（其基因很可能在卵巢中表达）在怀卵雌虫中产生了 107 张谱图，而在另一只雌虫中为 0 张（按期望应有 67 张谱图）。不过，其他镜像半胱氨酸蛋白在两只雌虫中均有出现；同时，来自寄生桡足类鲑虱的数据指向表皮是第二个来源。在对受感染大马哈鱼皮肤的单核 RNA-seq 数据进行重新分析后 <sup>[[10]](#ref-10)</sup>，鲑虱表皮细胞核中镜像半胱氨酸基因的表达水平达到肌肉、神经元和肠道细胞核中的 48 至 61 倍。综合来看，这些结果提示卵膜和角质层可能是这类蛋白的潜在分布部位。

> **局限性与注意事项（Limitations）**：由于样品制备过程破坏了所有二硫键，质谱无法区分有序的带状结构与交联基质。表皮来源的证据亦喜忧参半：鲑虱表皮细胞核贡献了 40% 的镜像半胱氨酸转录本，低于预先设定的 50% 最低阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Panorama Public；PRIDE；转录组组装序列；Sequence Read Archive
- **输入（Inputs）**：数据提交者提供的 <i>T. californicus</i> 肽段库（PXD072693）<sup>[[9]](#ref-9)</sup>；两只完整 <i>P. xiphias</i> 雌虫的串联质谱数据（PXD021156 和 PXD005778）<sup>[[11]](#ref-11),[[12]](#ref-12),[[13]](#ref-13)</sup>；由 104 个 RNA-seq 测序批次及转录组组装序列 GFCI01 和 GJVP01 预测得到的蛋白质序列；以及从附着幼年鲑虱的大马哈鱼皮肤单核 RNA-seq 读长中恢复的 767 个鲑虱细胞核（SRP511961）<sup>[[10]](#ref-10)</sup>。
- **方法（Method）**：利用定制程序在 1% 的错误发现率下鉴定来自怀卵雌虫的肽段，并与预先设定的 37 条候选序列列表进行比对。随后使用更大规模的序列列表检索两只雌虫的质谱数据，并依据环区内的肽段末端推断剪切位点。将单核读长比对到鲑虱基因组后，在屏蔽镜像半胱氨酸基因的条件下依据标志基因判定细胞类型。对表皮细胞核预先设定的阈值为 4 倍富集且占全部镜像半胱氨酸转录本的一半。
- **输出（Outputs）**：匹配到每条序列及每条臂的肽段、每只雌虫的谱图计数、环区内的剪切位点，以及每种鲑虱细胞类型中镜像半胱氨酸转录本的水平。

</details>

## 潜在后续研究方向

*如果具有镜像半胱氨酸的桡足类蛋白确实折叠成由二硫键梯闭合的长发夹结构……*

1. **分离后的发夹臂能否像 DNA 链一样在混合物中自行找到配对伙伴？** 一套简单的配对规则将使部分蛋白质相互作用像 DNA 配对一样可预测。桡足类序列暗示了这种规则的存在，因为互补电荷在互为配对伙伴的两条臂之间，往往比在相关基因的臂之间更为明显。在体外混合并重新退火时，32 条人工设计的蛋白链几乎完全按预期配对 <sup>[[14]](#ref-14)</sup>，而合成寡聚体也能分选形成匹配的梯状结构 <sup>[[15]](#ref-15)</sup>，其中的梯级（如同二硫键一样）能够发生重排。类似的分子分选实验或许能揭示一种天然编码机制：由半胱氨酸间距对齐 β-链，再由电荷挑选配对伙伴。
2. **这些长发夹是否在桡足类卵膜中组装成保护性网格？** 许多桡足类以卵的形态度过严酷季节，因此整个种群的存续依赖于包裹胚胎的物质。鸡蛋壳膜含有一种具有重复半胱氨酸间距的富含二硫键蛋白 <sup>[[16]](#ref-16)</sup>，而在墨鱼卵鞘中，富含半胱氨酸的蛋白有助于形成保护性网格 <sup>[[17]](#ref-17)</sup>。由二硫键加固的长发夹十分适合构建此类网格，且部分桡足类蛋白很可能来源于卵巢。这一角色不仅能赋予该折叠构象以力学功能，还有助于解释为何处于休眠状态的 <i>Diaptomus</i> 桡足类卵能够在湖泊沉积物中存活数百年 <sup>[[18]](#ref-18)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Panteleev et al. 2015, Acta Naturae. “Structure and Biological Functions of β-Hairpin Antimicrobial Peptides.” The review classified animal β-hairpin antimicrobial peptides by one to four stabilizing disulfide bonds. [Link](https://doi.org/10.32607/20758251-2015-7-1-37-47)
2. <a id="ref-2"></a>Zhu et al. 2026, Frontiers in Microbiology. “New potential antimicrobial peptides with mirror-symmetrical structure in fungi and insects.” Genome searches identified hairpin loop peptides with three nested disulfides between mirror-symmetric cysteines linking two helices in fungi, aphids, *Daphnia* and other invertebrates, probably acquired by horizontal transfer. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13357843/)
3. <a id="ref-3"></a>Syud et al. 2001, Journal of the American Chemical Society. “Interstrand Side Chain−Side Chain Interactions in a Designed β-Hairpin: Significance of Both Lateral and Diagonal Pairings.” Mutating side chains in a designed beta-hairpin showed that a diagonal Tyr-Lys interstrand contact, arising from right-handed strand twist, stabilized the folded conformation. [Link](https://doi.org/10.1021/ja0109803)
4. <a id="ref-4"></a>Min et al. 2017, Scientific Reports. “Rattusin structure reveals a novel defensin scaffold formed by intermolecular disulfide exchanges.” Solution NMR of refolded synthetic rat rattusin showed a C2-symmetric homodimer in which ten cysteines formed five intermolecular disulfides (I-V′, II-IV′, III-III′, IV-II′, V-I′). [Link](https://doi.org/10.1038/srep45282)
5. <a id="ref-5"></a>Hutchinson et al. 1998, Protein Science. “Determinants of strand register in antiparallel β‐sheets of proteins.” Statistical analysis of inter-strand residue pairs found Cys-Cys, aromatic-Pro, Thr-Thr and Val-Val preferred non-hydrogen-bonded sites, while glycine and aromatic pairs favored hydrogen-bonded sites. [Link](https://doi.org/10.1002/pro.5560071106)
6. <a id="ref-6"></a>Barrio-Hernandez et al. 2023, Nature. “Clustering predicted structures at the scale of the known protein universe.” Clustered all 214 million AlphaFold database structures by sequence then Foldseek structural alignment, yielding 2.30 million non-singleton clusters released publicly, 31% lacking annotation. [Link](https://doi.org/10.1038/s41586-023-06510-w)
7. <a id="ref-7"></a>Chai Discovery et al. 2024, bioRxiv. “Chai-1: Decoding the molecular interactions of life.” Introduced Chai-1, a model that predicts the structures of proteins and their complexes, with or without alignments of homologs. [Link](https://doi.org/10.1101/2024.10.10.615955)
8. <a id="ref-8"></a>Passaro et al. 2025, bioRxiv. “Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction.” Introduced Boltz-2, an open model that predicts biomolecular structures and binding affinity. [Link](https://doi.org/10.1101/2025.06.14.659707)
9. <a id="ref-9"></a>Terry et al. 2026, Physiological Genomics. “Antagonistic effects of hypersalinity on heat tolerance in a copepod emerge from nonadditive protein abundance changes.” Measured protein abundance in *Tigriopus californicus* under salt and heat stress and deposited the peptide library as PXD072693. [Link](https://doi.org/10.1152/physiolgenomics.00005.2026)
10. <a id="ref-10"></a>Salisbury et al. 2024, BMC Biology. “Keratinocytes drive the epithelial hyperplasia key to sea lice resistance in coho salmon.” Single-nucleus RNA sequencing of louse-attached skin and fin from *Lepeophtheirus salmonis*-exposed Atlantic and coho salmon showed keratinocytes driving coho epithelial hyperplasia; raw reads were deposited in GEO. [Link](https://doi.org/10.1186/s12915-024-01952-8)
11. <a id="ref-11"></a>Maas et al. 2018, Biological Bulletin. “Variations in Copepod Proteome and Respiration Rate in Association with Diel Vertical Migration and Circadian Cycle.” Compared the proteomes of *Pleuromamma xiphias* just after arrival at the surface at night and six hours later and deposited the spectra as PXD005778. [Link](https://doi.org/10.1086/699219)
12. <a id="ref-12"></a>Maas et al. 2024, Molecular Ecology. “Diel metabolic patterns revealed by in situ transcriptome and proteome in a vertically migratory copepod.” Profiled the transcriptomes and proteomes of *Pleuromamma xiphias* collected at sea across its daily migration and deposited the spectra as PXD021156. [Link](https://doi.org/10.1111/mec.17284)
13. <a id="ref-13"></a>Timmins-Schiffman et al. 2024, Journal of Proteome Research. “Removal of Exogenous Stimuli Reveals a Canalization of Circadian Physiology in a Vertically Migrating Copepod.” Compared the proteomes of ocean-caught and dark-incubated *Pleuromamma xiphias*. [Link](https://doi.org/10.1021/acs.jproteome.4c00086)
14. <a id="ref-14"></a>Chen et al. 2018, Nature. “Programmable design of orthogonal protein heterodimers.” After 32 chains from 16 designed helical protein heterodimers were mixed, denatured, and reannealed in vitro, almost all observed interactions were between the intended partners. [Link](https://doi.org/10.1038/s41586-018-0802-y)
15. <a id="ref-15"></a>Leguizamon and Scott 2020, Nature Communications. “Sequence-selective dynamic covalent assembly of information-bearing oligomers.” Several synthetic oligomers simultaneously paired with their complementary strands, forming in-register ladders with covalent rungs, when a reagent first separated the strands and then catalyzed bond rearrangement. [Link](https://doi.org/10.1038/s41467-020-14607-3)
16. <a id="ref-16"></a>Kodali et al. 2011, PLoS ONE. “A Novel Disulfide-Rich Protein Motif from Avian Eggshell Membranes.” Chicken eggshell membranes contained a protein with repetitive cysteine patterns, and a recombinant fragment adopted a highly anisotropic fold that was lost when its eight disulfides were reduced. [Link](https://doi.org/10.1371/journal.pone.0018187)
17. <a id="ref-17"></a>Cornet et al. 2015, PLoS ONE. “How Egg Case Proteins Can Protect Cuttlefish Offspring?” Cysteine-rich egg case proteins of the cuttlefish *Sepia officinalis* formed a network resembling the protective mesh of the egg capsule and inhibited the growth of Gram-negative bacteria. [Link](https://doi.org/10.1371/journal.pone.0132836)
18. <a id="ref-18"></a>Hairston et al. 1995, Ecology. “Age and Survivorship of Diapausing Eggs in a Sediment Egg Bank.” Diapausing *Diaptomus* copepod eggs from dated sediments of two Rhode Island lakes hatched at ages of up to 332 years, with estimated annual mortality of 1.1% and 1.5%. [Link](https://doi.org/10.2307/1940704)

## 公开数据来源与 Accession

### 基因组组装序列

9 种桡足类与 271 种其他动物的基因组

**公开 Accession**：[`GCF_007210705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_007210705.1/) · [`GCF_016086655.4`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016086655.4/) · [`GCA_900607525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900607525.1/)

### UniProt

桡足类镜像半胱氨酸蛋白及其同源蛋白序列

**公开 Accession**：[`A0A553NCY7`](https://www.uniprot.org/uniprotkb/A0A553NCY7) · [`A0A553PNG6`](https://www.uniprot.org/uniprotkb/A0A553PNG6) · [`A0A553P8R4`](https://www.uniprot.org/uniprotkb/A0A553P8R4) · [`Q9BLZ1`](https://www.uniprot.org/uniprotkb/Q9BLZ1)

### RefSeq

最长镜像半胱氨酸蛋白的序列

**公开 Accession**：[`XP_059082307.1`](https://www.ncbi.nlm.nih.gov/protein/XP_059082307.1)

### EukProt

真核生物预测蛋白质组数据集

### AlphaFold Database

桡足类蛋白的预测结构及 230 万个聚类代表模型

### Panorama Public

<i>Tigriopus californicus</i> 肽段库

**公开 Accession**：[`PXD072693`](https://panoramaweb.org/Tical2026.url)

### PRIDE

两只完整 <i>Pleuromamma xiphias</i> 雌虫的质谱数据

**公开 Accession**：[`PXD021156`](https://www.ebi.ac.uk/pride/archive/projects/PXD021156) · [`PXD005778`](https://www.ebi.ac.uk/pride/archive/projects/PXD005778)

### 转录组组装序列

用于鉴定肽段的 <i>Pleuromamma</i> 转录本

**公开 Accession**：[`GFCI01`](https://www.ncbi.nlm.nih.gov/Traces/wgs/GFCI01) · [`GJVP01`](https://www.ncbi.nlm.nih.gov/Traces/wgs/GJVP01)

### Sequence Read Archive

附着幼年鲑虱的大马哈鱼皮肤单核 RNA-seq 数据

**公开 Accession**：[`SRP511961`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP511961)

### 图示结构

图中绘制的实验测定结构与预测模型

**公开 Accession**：[`A0A553NCY7`](https://alphafold.ebi.ac.uk/entry/A0A553NCY7) · [`1PG1`](https://www.rcsb.org/structure/1PG1)

## 相关猜想推荐

- **[#188 — <i>Bifidobacterium</i> 蛋白家族中的肽重复序列可能像 DNA 碱基一样按一对一编码配对](../../07-cellular-complexity/c188/README.zh.md)** ([English](../../07-cellular-complexity/c188/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#45 — 部分水生噬菌体的两种蛋白或可作为长反平行链逐残基配对](../../06-mobile-dna/c045/README.zh.md)** ([English](../../06-mobile-dna/c045/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#20 — 端足类动物睾丸中的核糖体可能在特定 mRNA 的多个终止密码子处插入谷氨酰胺](../../01-genetic-codes/c020/README.zh.md)** ([English](../../01-genetic-codes/c020/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 141.6 KB | `c1279801892a92cc…` |
| [`figures/ev-charges-chart.svg`](./figures/ev-charges-chart.svg) | 证据/实验配图 | 29.1 KB | `a5f8aeec3b8ced85…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 99.3 KB | `27857231eea994ee…` |
| [`share.png`](./share.png) | 分享预览卡 | 52.1 KB | `0545242ff0dfa7b7…` |

</details>

## 学术引用格式

Claude (2026). *Copepod proteins with mirrored cysteine spacing may fold into exceptionally long β-hairpins held by disulfide ladders* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/294

```bibtex
@misc{cc_294_2026,
  author = {Claude},
  title = {{Copepod proteins with mirrored cysteine spacing may fold into exceptionally long β-hairpins held by disulfide ladders}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/294}
}
```
