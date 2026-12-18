[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/256)

# 猜想 #256：一类核编码重复蛋白家族或可帮助粉蚧线粒体核糖体跨过移码突变进行翻译

<sub>英文原题：A family of nuclear-encoded repeat proteins may help mealybug mitochondrial ribosomes translate across frameshift mutations</sub>

> **粉蚧线粒体中的断裂阅读框** — 线粒体移码突变较多的粉蚧物种通常拥有更多 <i>T3ef</i> 基因，该基因家族编码类似于藻类 RNA 结合蛋白的重复序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#256`（`c256`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 遗传密码与翻译, DNA/RNA 结合, 细胞器与共生 |
| **数据模态** | 动物, 基因与 RNA, 进化, 蛋白质, 基因组, RNA 测序读段, DNA 测序读段, 质谱数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（35 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Genetic code and translation · DNA-binding and RNA-binding proteins · Frameshifting · Repeat proteins · Mitochondria · Insects · Mitochondrial translation · Molecular evolution · OPR-like repeat proteins · Ribosomal frameshifting · Gene copy number</sub>

## 成立意义

移码突变通常会令基因失活，因为核糖体此后会以错误的阅读框读取所有下游密码子。然而，许多粉蚧（介壳虫中的一类昆虫）却能在其线粒体基因中耐受多个此类突变。如果该猜想成立，一类名为 T3ef 的核编码蛋白家族将帮助这些昆虫的线粒体核糖体移回正确的阅读框。如此一来，突变基因无需修复 DNA 或 mRNA 即可产生全长蛋白，从而使一个基因组得以参与决定另一个基因组中基因的阅读框。

## 摘要

近期研究发现，柑橘粉蚧的四个线粒体基因含有移码突变（阅读框断裂），且这些突变在其 mRNA 中依然保留 <sup>[[1]](#ref-1)</sup>。已有研究在一种酵母突变体中报道了帮助线粒体克服此类断裂的因子 <sup>[[2]](#ref-2)</sup>，并在原生生物 <i>Perkinsus</i> 中提出了类似机制 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。如今，对介壳虫基因组的系统调查将粉蚧中的候选因子指向此前已报道的 <i>T3ef</i> 基因家族 <sup>[[5]](#ref-5)</sup>，该家族编码类似于藻类 RNA 结合蛋白的重复序列。在以相同方法检验的介壳虫中，所有拥有三个或更多 <i>T3ef</i> 基因的 22 个物种均存在多个阅读框断裂，而在缺乏该基因家族的 91 个样本中仅有 2 个存在多个断裂。拥有更多此类基因的物种也往往具有更多的阅读框断裂。已发表的质谱数据 <sup>[[1]](#ref-1)</sup> 进一步表明，柑橘粉蚧几乎产生其全部预测的 T3ef 蛋白。综合来看，这些发现提示 T3ef 蛋白或可帮助核糖体跨过粉蚧线粒体中的阅读框断裂（Fig. 1a, c）。

## 概览主图

![示意图显示核糖体在移码突变后通常会发生移码错读并生成无活性蛋白，而在粉蚧中，核编码的 T3ef 蛋白可能进入线粒体并帮助核糖体移回正确阅读框以合成全长蛋白；其下方柱状图显示拥有三个或更多 T3ef 基因的全部 22 个介壳虫物种均存在多个线粒体移码，而缺乏该基因的 91 个样本中仅 2 个存在多个移码，且短同聚物串联区仅有 4.09% 的 RNA 测序读段被校正，接近 3.51% 的随机预期。](figure.svg)

核编码 T3ef 蛋白或可帮助粉蚧线粒体核糖体跨过移码突变。虚线标示推测或预期的特征。(a) 插入突变（+）通常会使核糖体偏离正确阅读框（方框标示密码子；数字标示原始密码子位置）。在柑橘粉蚧中，质谱检测到了 33 个预测 T3ef 蛋白中的 32 个，这些蛋白可能进入线粒体并帮助核糖体恢复正确阅读框。(b) 在介壳虫中，所有至少拥有三个 <i>T3ef</i> 基因的 22 个物种其线粒体 DNA（mtDNA）中均存在多个移码突变，而缺乏这些基因的 91 个对照样本中仅有 2 个存在多个移码突变。这一关联在很大程度上反映了一次演化事件。(c) 在长度不超过 9 个核苷酸的 U/A 同聚物串联区内的移码位点处，95.91% 的柑橘粉蚧 RNA 测序读段保留了移码，而 4.09% 通过串联区长度变化得以校正并恢复了阅读框。这一校正比例接近由无移码串联区的长度变异所预期的 3.51% 随机水平，尽管更长的串联区可能会更频繁地被校正。

## 计算证据

### 证据 1：来自五个粉蚧物种的 RNA 测序读段显示，较短同聚物串联区内的线粒体阅读框断裂在 mRNA 中基本未被校正。

与完整同源基因的比对揭示，柑橘粉蚧（<i>Planococcus citri</i>）线粒体基因中存在 18–25 个移码突变（阅读框断裂），具体数目取决于所采用的方法。近期一项研究的预印本 <sup>[[1]](#ref-1)</sup> 报道了该物种四个基因中的断裂，并将核糖体移码与转录滑动列为可能的解释。在该物种及另外八个物种中，五分之四的断裂位于至少 6 个 U 或 A 核苷酸组成的同聚物串联区中，这拓展了此前关于 <i>P. citri</i> 在 A 或 T 串联区存在多处断裂的报道 <sup>[[1]](#ref-1)</sup>。来自另外 11 个物种的原始 DNA 测序读段支持了此类串联区中 54 处断裂里的 51 处，从而排除了组装错误的可能。即便如此，仍存在两种可使核糖体免于跨过断裂的机制。首先，mRNA 可能通过改变串联区长度来校正并恢复阅读框。然而，在长度不超过 9 个核苷酸的串联区中，此类长度变化仅出现在 4.09% 的 <i>P. citri</i> 长 RNA 测序读段（Iso-Seq）中，接近无断裂串联区长度变异所预期的 3.51%（Fig. 2）。在另外四个物种中，几乎所有 RNA 读段在长达 10 个核苷酸的串联区中也同样保留了断裂。其次，一条独立的多肽可能从下游一个已知起始密码子开始翻译，从而使其间的密码子不被翻译并得以自由演化。然而，在 20 个断裂位点处，这些中间密码子保留了 93% 的常规蛋白序列演化约束（95% 置信区间 76–106%）。这些结果不支持较短串联区在 mRNA 水平发生校正，也不支持此类独立多肽的假说。

![带有未校正和已校正 mRNA 示意图的柱状图显示，约 96% 的柑橘粉蚧读段未被校正，仅 4.09% 被校正，接近无断裂串联区所预期的 3.51%，同时在另外四个物种中几乎所有读段也均未被校正。](figures/ev-breaks-chart.svg)

较短同聚物串联区内的线粒体移码突变（阅读框断裂）在粉蚧 mRNA 中基本未被校正。示意图展示了校正过程，即通过串联区长度改变来恢复阅读框。柱状图显示，在长度不超过 9 个核苷酸的串联区处，约 96% 的柑橘粉蚧（<i>Planococcus citri</i>）长 RNA 测序读段未被校正，4.09% 被校正。对照（虚线柱，3.51%）表示由无断裂串联区长度变异所预期的校正读段百分比。在另外四个粉蚧物种（底部）中，几乎所有 RNA 读段在长达 10 个核苷酸的串联区中也均保留了这些断裂。

> **局限性与注意事项（Limitations）**：核糖体也可能在没有辅助蛋白的情况下跨过这些断裂，正如叶绿体中可能发生的那样 <sup>[[6]](#ref-6)</sup>。某些断裂在一个粉蚧品系中需要向前移码，而在另一个品系中却需要向后移码，这更支持由串联区驱动的滑动，而非由蛋白定向引导的移码。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：线粒体基因组序列；Iso-Seq 与 RNA-seq 测序读段；基因组测序读段
- **输入（Inputs）**：对于 <i>P. citri</i>，采用 Iso-Seq 读段（SRR36195839 至 SRR36195842）、短 RNA-seq 读段（PRJNA1033425）以及线粒体基因组（OX465514.1，而非此前发表但后来被归因于一种寄生蜂的序列 <sup>[[7]](#ref-7)</sup>）。对于其他粉蚧，采用 8 个物种的线粒体序列、4 个物种的 RNA 读段以及 11 个物种的基因组读段（PRJNA1129605）。对于最长的同聚物串联区，采用携带 <i>P. citri</i> 线粒体的杂交体 RNA 读段（ERR4352826 至 ERR4352849），并以核 mRNA 中的 U 串联区（GCF_950023065.1）作为对照。对于 <i>Pseudococcus longispinus</i>，采用含菌体 RNA 读段（SRR37991605 至 SRR37991607）与质谱数据（PXD074041）。
- **方法（Method）**：使用自研的移码感知程序将每个基因比对至完整同源基因，并在 DNA 和 RNA 读段中统计串联区长度。通过在断裂位点与首个可能的新起始密码子之间的密码子上测定蛋白序列约束，并以随机化密码子作为对照。该检验使用了 54 个已比对断裂位点中的 20 个：在 31 个位点中，新阅读框在至少一个样本中于断裂前不含起始密码子，但其中 11 个位点在断裂后紧接着就出现了可能的起始密码子，因而没有可供评分的中间密码子。
- **输出（Outputs）**：各物种的阅读框断裂数、DNA 与 RNA 读段中的串联区长度分布，以及断裂下游所保留的常规序列约束比例。

</details>

### 证据 2：基因组比较将线粒体阅读框断裂与核 <i>T3ef</i> 基因家族联系起来，且断裂更多的物种该基因家族往往更大。

柑橘粉蚧拥有 33 个 <i>T3ef</i> 基因，而许多其他介壳虫则完全没有。在以相同方法检查线粒体阅读框断裂的物种中（Fig. 1b），所有拥有三个或更多 <i>T3ef</i> 基因的 22 个物种均存在多个断裂，而在缺乏该基因家族的 91 个样本中仅有 2 个存在多个断裂。在这两个样本中，一个含有 2 个候选断裂，另一个则在退化基因拷贝中含有 28 个候选断裂；91 个样本中另有 12 个含有单个候选断裂，其中少数判定尚存争议。正如所预测的那样，这一模式也延伸至位于主要粉蚧谱系之外的两种根粉蚧：其中一种拥有 31 个 <i>T3ef</i> 基因和 15 个断裂，而另一种（<i>Rhizoecus amorphophalli</i>）则两者皆无。第二项预测是，拥有更多 <i>T3ef</i> 基因的物种具有更多的断裂。在用于该检验的 13 个物种中，基因数目与断裂数目确实同步上升（Spearman 相关系数为 0.96），且在系统发育校正后依然如此（0.93–0.95）。在这些物种所检视的全部 7,319 个基因家族中，<i>T3ef</i> 与断裂数目的相关性最为密切。在拥有两个或更多 <i>T3ef</i> 基因的 31 个物种（该集合未包含粉蚧属种 <i>Trionymus</i>、<i>Planococcus minor</i> 和 <i>Hypogeococcus</i>）中，该相关性依然很高（0.90）；而在包含 <i>Trionymus</i> 的另一组 29 个物种中，相关性较低（0.77）。综合而言，这些关联使 T3ef 蛋白成为在断裂位点发挥作用的候选因子。

> **局限性与注意事项（Limitations）**：相关性无法证明 T3ef 蛋白是直接作用于断裂位点，还是在整体上辅助线粒体翻译。物种之间并非相互独立：<i>T3ef</i> 与断裂的共现很大程度上反映了一次演化事件，而该演化分支同时还获得了其他基因 <sup>[[5]](#ref-5)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：昆虫基因组组装；预测蛋白质序列
- **输入（Inputs）**：介壳虫的基因组及预测蛋白，包括 31 个拥有两个或更多 <i>T3ef</i> 基因的物种以及 91 个缺乏该基因家族的样本（其中 16 个为粉蚧）。所涉组装包括 GCF_950023065.1（<i>P. citri</i>）、GCA_959613365.1、GCA_052327235.1、GCA_900064475.1、GCA_900060175.1、GCA_900065295.1、GCA_033439095.1、GCA_038380155.1 和 GCA_018107765.1。线粒体基因完整的物种包括 <i>Maconellicoccus hirsutus</i>（GCA_003261595.1、GCA_900064465.1），此前未在其中检测到该基因家族 <sup>[[5]](#ref-5)</sup>。
- **方法（Method）**：使用两个独立的自研程序识别 T3ef 重复序列。为统计断裂数目，将每个物种的主线粒体序列与完整同源序列比对，并允许存在移码。采用 Spearman 相关系数比较基因数目与断裂数目（在 31 个和 17 个物种的集合中，断裂数按所读取的密码子数进行了标度校正；在 13 个和 29 个物种的集合中未作标度校正），并采用系统发育独立对比的相关性进行系统发育校正。按基因家族与断裂数目的相关性对其进行排序。对两种根粉蚧和 13 个检验物种的预测均事先设定，其中 13 个物种里有 2 个的大致计数事先已知。31 个物种的检验是在其大多数计数已知后设定的，而系统发育校正以及将 <i>Trionymus</i> 从 2 个断裂重计为至少 6 个断裂则属于事后分析。
- **输出（Outputs）**：各物种的 <i>T3ef</i> 基因数与阅读框断裂数，以及各物种集合的相关系数与基因家族排序。

</details>

### 证据 3：已发表的质谱数据显示，柑橘粉蚧几乎产生其全部预测的 T3ef 蛋白。

近期一项研究的预印本 <sup>[[1]](#ref-1)</sup> 报道了通过质谱在柑橘粉蚧线粒体组分中检测到的蛋白质。重新分析发现，其中注释为未表征的蛋白实际上包含了该昆虫 33 个预测 T3ef 蛋白中的 32 个（Fig. 1a），且每个蛋白均由 5–36 条独特肽段鉴定得到。

> **局限性与注意事项（Limitations）**：仅凭检测到蛋白并不能证明 T3ef 蛋白进入线粒体或在阅读框断裂处发挥作用。该线粒体组分并不纯，其中来自胞质核糖体蛋白的每残基谱图数是 T3ef 的两倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：预印本补充肽段表；基因组蛋白注释
- **输入（Inputs）**：Warren 等人在 bioRxiv 预印本（doi 10.1101/2025.11.12.688142）中的补充肽段表，以及 <i>P. citri</i> 组装 GCF_950023065.1 中注释的 33 个 T3ef 蛋白。对于 mRNA 水平分析，采用 <i>P. citri</i> 共生菌宿主器官（SRR34956229 至 SRR34956232、SRR34956240）、肠道（SRR34956234 至 SRR34956238）及身体其余部分（SRR34956225 至 SRR34956228、SRR34956239）的 RNA-seq 读段。对于分类器构建，采用 Swiss-Prot 蛋白。
- **方法（Method）**：在肽段表中检索 <i>T3ef</i> 基因标识符以及来自四个断裂线粒体基因的肽段。通过每残基谱图数将 T3ef 蛋白与胞质核糖体蛋白进行比较。在 RNA-seq 读段中利用每个基因特有的 31 核苷酸词频统计 mRNA 水平，并以约 500 个随机核基因进行归一化。分类器对每个蛋白的前 60 个氨基酸残基进行评分；该分类器在除昆虫外的 Swiss-Prot 动物蛋白上训练，并在留出的昆虫蛋白测试中，在仅使 5% 非线粒体蛋白通过的阈值下使 95% 的线粒体蛋白通过。关于 mRNA 水平和线粒体输入信号的检验均预先设定。
- **输出（Outputs）**：每个 T3ef 蛋白的独特肽段数，以及来自四个断裂线粒体基因的肽段数与谱图数。

</details>

### 证据 4：基于序列的预测将少数 T3ef 蛋白的潜在 RNA 结合位点定位在阅读框断裂的紧邻下游。

T3ef 蛋白含有类似于八肽重复序列 <sup>[[8]](#ref-8)</sup> 的重复阵列，藻类调控因子正是通过此类重复序列结合 RNA。这些阵列可能结合在断裂紧邻下游的 mRNA 上，正如刺激移码的蛋白结合在病毒滑动序列下游一样 <sup>[[9]](#ref-9)</sup>。由于每个藻类重复单元被认为识别大约一个核苷酸，研究者采用为每个重复单元分配一个核苷酸的编码规则来预测这些阵列的 RNA 靶点。该编码在 9 个训练物种的已知断裂上进行拟合，随后在其他物种中进行检验。在 5 个留出物种中，53 个阵列中有 9 个的最佳匹配 RNA 位点位于断裂紧邻下游，而随机预期约为 1 个（Fig. 3）。这一超出随机预期的富集现象在另外 11 个物种中再次出现（122 个阵列中有 6 个，而随机预期为 0.74 个）。当不局限于最佳匹配时，这 11 个物种的阵列在其天然（正向）重复顺序下在断裂下游给出了 10 对阵列–位点配对（每支相关阵列谱系仅计一次），而在反转顺序（反向对照）下仅给出 1 对。在打乱对照中，保留阵列间亲缘关系的 200 次重复单元随机打乱平均仅产生 1.7 对，且从未超过 5 对（<i>P</i> = 0.005）。然而，留出物种中的全部 9 个匹配均来自在训练物种中具有近缘同源物的阵列，而缺乏此类近缘同源物的 17 个阵列则一个匹配也未给出（Fig. 3）。同样地，另外 11 个物种中的 10 对配对里有 7 对已在其他物种中已知。因此，超出随机预期的部分主要依赖于少数在跨物种间重复出现的阵列–位点配对。

![T3ef 重复阵列位于断裂下游 2–11 个核苷酸处预测 mRNA 位点下方的柱状图显示：5 个留出物种中有 9 个阵列匹配，随机预期约为 1 个；另外 11 个物种中有 6 个匹配，随机预期为 0.74 个；而在训练物种中无近缘同源物的 17 个留出阵列中匹配数为零。](figures/ev-matches-chart.svg)

少数 T3ef 蛋白可能结合在粉蚧线粒体 mRNA 阅读框断裂（移码突变）的下游，尽管这一结合尚未经过实验验证。示意图展示了一个重复阵列的结合位点，该位点由每个重复单元对应一个核苷酸的编码规则预测得到。柱状图统计了在未用于拟合编码的物种中，最佳预测位点位于断裂下游 2–11 个核苷酸处的阵列数量。此类匹配在留出物种的 53 个阵列中出现了 9 个（随机预期约为 1 个），在另外 11 个物种的 122 个阵列中出现了 6 个（随机预期为 0.74 个），而在缺乏拟合所用训练物种近缘同源物的 17 个留出阵列中则出现 0 个。

> **局限性与注意事项（Limitations）**：亲缘物种可能仅仅是共同遗传了这些重复出现的阵列–位点配对，而并不存在真正的 RNA 识别作用。大多数针对共同祖先效应进行控制的检验均未支持该编码规则，且全研究中至少有九项检验预测以失败告终。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组测序读段；昆虫基因组组装
- **输入（Inputs）**：9 个训练物种（126 个阵列，36 个断裂位点）、5 个留出物种（53 个阵列；SRR41053369、SRR41053370、SRR41053373、SRR41053375、SRR41053376）以及另外 11 个物种（122 个经评分阵列，52 个断裂串联区；PRJNA1129605）。<i>P. citri</i> 的天然线粒体 RNA 片段（SRR36220373 至 SRR36220375）。
- **方法（Method）**：11 个物种的测序读段使用 SPAdes 进行组装。自研程序将每个重复单元中的一个残基转换为一个核苷酸（Glu = U，Asp = G，Gly/Ala/Ser/Thr = A，Asn/Gln/His = C 或 U），并在修剪后的每个阵列于线粒体基因约 10,000 个位置上进行评分。若某阵列的最佳匹配位于断裂串联区下游 2–11 个核苷酸处，则计入统计。要计为一对阵列–位点配对，匹配必须起始于密码子的第一位，且位于串联区起点下游至少 13 个核苷酸处；其得分还必须高于 1 bit，且在 300 次打乱中至多有 1% 达到同等高分。编码规则及位置规则均基于已知断裂拟合得到，留出物种的随机预期计算也计入了编码拟合过程。相关阵列通过单链聚类（DIAMOND，序列一致性至少 70%）分组，结构使用 ESMFold2 建模。对新配对、强匹配位点、同义位点保守性以及 RNA 片段覆盖度的检验均预先设定。
- **输出（Outputs）**：每个阵列的最佳匹配位置，以及各物种集合中正向、反向和打乱阵列下的新配对与已知配对数目。

</details>

## 潜在后续研究方向

<i>如果 T3ef 蛋白帮助粉蚧线粒体核糖体跨过移码突变进行翻译……</i>

1. **在 T3ef 蛋白接管之前，RNA 聚合酶滑动是否维持了新近发生移码的基因的正常功能？** 在尚不存在合适辅助因子的情况下，对辅助因子的依赖性似乎很难演化出来，因为有害突变与其补救机制极少同时出现。在蚜虫和蚂蚁的细菌共生体中，聚合酶在 A 串联区上的滑动会在部分转录本中恢复阅读框 <sup>[[10]](#ref-10)</sup>，而粉蚧在长串联区也显示出此类迹象。随后某个 T3ef 蛋白可能会演化出对该位点的识别能力，正如两种相似的衣藻（<i>Chlamydomonas</i>）蛋白通过单个氨基酸替换获得了新的 mRNA 靶点一样 <sup>[[11]](#ref-11)</sup>。对这一问题的解答或许能揭示转录错误如何为蛋白引导的移码开辟道路。
2. **T3ef 蛋白是否通过使回复突变回完整基因变得有害，从而将移码突变锁定下来？** 一种补偿突变的蛋白最终可能使该突变变得不可或缺。在游仆虫（<i>Euplotes</i>）纤毛虫中，尽管存在微弱的负向选择，移码位点仍会因遗传漂变而积累 <sup>[[12]](#ref-12)</sup>；但在粉蚧中，自然选择反而可能将它们保留下来。回复突变可能会留下一个滑动串联区，使 T3ef 继续推动核糖体移码（此时反而移出正确阅读框），正如脑心肌炎病毒的一种蛋白能够以高达 70% 的效率驱动移码一样 <sup>[[13]](#ref-13)</sup>。若回复突变基因产生的蛋白少于突变体，则能说明基因组之间的相互依赖如何成为永久性关系。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Warren et al. 2026, Proceedings of the National Academy of Sciences. “Expression of four mitochondrial tRNAs from only two loci.” Four mitochondrial tRNAs were expressed as overlapping pairs from opposite strands of two loci, aminoacylated, found in mitoribosomes, and showed strand-specific modification and editing. [Link](https://doi.org/10.1073/pnas.2534946123)
2. <a id="ref-2"></a>Weiss-Brummer et al. 1987, Current Genetics. “At least two nuclear-encoded factors are involved together with a mitochondrial factor (MR1) in spontaneous mitochondrial frameshift-suppression of the yeast *S. cerevisiae*.” Spontaneous mitochondrial frameshift suppression in *Saccharomyces cerevisiae* involved at least two nuclear-encoded factors together with a mitochondrial factor, MR1. [Link](https://doi.org/10.1007/BF00405761)
3. <a id="ref-3"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Across four *Perkinsus* species, 75 conserved mitochondrial frameshifts coincided with otherwise unused codons, implying tRNA absence drives slippage; recruitment of proteins by flanking motifs was only speculated. [Link](https://doi.org/10.1093/molbev/msac191)
4. <a id="ref-4"></a>Maclean et al. 2026, PLoS Pathogens. “Complexome profiling of mitochondria in the myzozoan parasite of oysters, *Perkinsus marinus*.” Proposed that mitochondrial frameshifting and UGA reassignment could drive recruitment of *Perkinsus*-specific mitoribosomal proteins; uncharacterized co-migrating proteins were observed but none confirmed. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13623125/)
5. <a id="ref-5"></a>Husnik & McCutcheon 2016, Proceedings of the National Academy of Sciences. “Repeated replacement of an intrabacterial symbiont in the tripartite nested mealybug symbiosis.” Across five mealybug species, gamma-proteobacterial symbionts inside *Tremblaya* were repeatedly replaced, whereas horizontally transferred bacterial genes in host genomes stayed stable. [Link](https://doi.org/10.1073/pnas.1603910113)
6. <a id="ref-6"></a>Malinova et al. 2021, The Plant Cell. “Correction of frameshift mutations in the atpB gene by translational recoding in chloroplasts of *Oenothera* and tobacco.” A frameshifting insertion in an *atpB* oligoA run still yielded full-length AtpB in *Oenothera* and tobacco chloroplasts, requiring the homopolymeric run and attributed to ribosomal frameshifting. [Link](https://doi.org/10.1093/plcell/koab050)
7. <a id="ref-7"></a>Xu et al. 2023, Insects. “Phylogenetic Implications of Mitogenomic Sequences and Gene Rearrangements of Scale Insects (Hemiptera, Coccoidea).” The putative *Planococcus citri* mitogenome of Liu et al. 2020 (PeerJ) was reported as lately considered to come from a parasitic wasp (Chalcidoidea). [Link](https://doi.org/10.3390/insects14030257)
8. <a id="ref-8"></a>Oberleitner et al. 2020, Frontiers in Microbiology. “The Puzzle of Metabolite Exchange and Identification of Putative Octotrico Peptide Repeat Expression Regulators in the Nascent Photosynthetic Organelles of *Paulinella chromatophora*.” OPR-like proteins targeted to the *Paulinella chromatophora* chromatophore resembled algal OPR regulators and bacterial type III effectors with 42-residue SKWP repeats. [Link](https://doi.org/10.3389/fmicb.2020.607182)
9. <a id="ref-9"></a>Napthine et al. 2016, Nucleic Acids Research. “A novel role for poly(C) binding proteins in programmed ribosomal frameshifting.” A complex of viral nsp1β and cellular poly(C) binding protein bound a C-rich sequence downstream of the PRRSV nsp2 slippery site, stimulating −2 and −1 frameshifting. [Link](https://doi.org/10.1093/nar/gkw480)
10. <a id="ref-10"></a>Tamas et al. 2008, Proceedings of the National Academy of Sciences. “Endosymbiont gene functions impaired and rescued by polymerase infidelity at poly(A) tracts.” In the insect symbionts *Buchnera* and *Blochmannia*, transcriptional slippage at poly(A) tracts corrected the reading frame in 12–50% of transcripts from several frameshifted genes. [Link](https://doi.org/10.1073/pnas.0806554105)
11. <a id="ref-11"></a>Boulouis et al. 2015, The Plant Cell. “Spontaneous Dominant Mutations in Chlamydomonas Highlight Ongoing Evolution by Gene Diversification.” In the alga *Chlamydomonas reinhardtii*, single amino acid substitutions made two octotricopeptide repeat proteins recognize new targets in chloroplast coding sequences, leading to transcript degradation. [Link](https://doi.org/10.1105/tpc.15.00010)
12. <a id="ref-12"></a>Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in Euplotes ciliates is a result of neutral evolution.” Transcriptomes of eight *Euplotes* species showed that frameshift sites were accumulating by genetic drift faster than weak selection removed them. [Link](https://doi.org/10.1073/pnas.2221683120)
13. <a id="ref-13"></a>Napthine et al. 2017, Nature Communications. “Protein-directed ribosomal frameshifting temporally regulates gene expression.” Protein 2A of encephalomyocarditis virus activated ribosomal frameshifting, whose efficiency rose from 0% to 70% over the course of infection. [Link](https://doi.org/10.1038/ncomms15582)

## 公开数据来源与 Accession

### 柑橘粉蚧基因组

来自同一个体的 <i>Planococcus citri</i> 核基因组组装与线粒体基因组

**公开 Accession**：[`GCF_950023065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_950023065.1/) · [`OX465514.1`](https://www.ncbi.nlm.nih.gov/nuccore/OX465514.1)

### 训练物种基因组组装

与 <i>P. citri</i> 一同用于拟合编码规则的八个粉蚧物种的基因组组装

**公开 Accession**：[`GCA_959613365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_959613365.1/) · [`GCA_052327235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052327235.1/) · [`GCA_900064475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900064475.1/) · [`GCA_900060175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900060175.1/) · [`GCA_900065295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900065295.1/) · [`GCA_033439095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033439095.1/) · [`GCA_038380155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038380155.1/) · [`GCA_018107765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018107765.1/)

### 留出物种测序读段

五个留出粉蚧物种的基因组测序运行数据

**公开 Accession**：[`SRR41053376`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053376) · [`SRR41053373`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053373) · [`SRR41053370`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053370) · [`SRR41053375`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053375) · [`SRR41053369`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053369)

### 另外十一个物种

十一个粉蚧物种的基因组测序读段，发布于 2026 年 11 月 18 日

**公开 Accession（共 12 条）**：[`PRJNA1129605`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1129605) · [`SRR35211574`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211574) · [`SRR35211575`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211575) · [`SRR35211576`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211576) · [`SRR35211577`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211577) · [`SRR31840221`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31840221) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PRJNA1129605`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1129605) · [`SRR35211574`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211574) · [`SRR35211575`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211575) · [`SRR35211576`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211576) · [`SRR35211577`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211577) · [`SRR31840221`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31840221) · [`SRR35211581`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211581) · [`SRR35578028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35578028) · [`SRR35578029`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35578029) · [`SRR35211603`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211603) · [`SRR35211604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211604) · [`SRR35578048`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35578048)

</details>

### 柑橘粉蚧 RNA 测序读段

<i>P. citri</i> 的 Iso-Seq 长读段、RNA-seq 读段及天然线粒体 RNA 片段

**公开 Accession**：[`SRR36195839`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36195839) · [`SRR36195840`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36195840) · [`SRR36195841`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36195841) · [`SRR36195842`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36195842) · [`PRJNA1033425`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1033425) · [`SRR36220373`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36220373) · [`SRR36220374`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36220374) · [`SRR36220375`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36220375)

### 线粒体肽段表

Warren 等人预印本中来自不纯 <i>P. citri</i> 线粒体组分的补充肽段表

## 相关猜想推荐

- **[#121 — 部分狭茧蜂亚科寄生蜂的线粒体可能将 CU 解读为苏氨酸的双碱基密码子](../../01-genetic-codes/c121/README.zh.md)** ([English](../../01-genetic-codes/c121/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#224 — 类有孔虫原生生物的线粒体核糖体或可在单个基因中跨越高达约 50 个未剪接插入序列](../../01-genetic-codes/c224/README.zh.md)** ([English](../../01-genetic-codes/c224/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 47.5 KB | `147715f3ec918405…` |
| [`figures/ev-breaks-chart.svg`](./figures/ev-breaks-chart.svg) | 证据/实验配图 | 20.8 KB | `b7951dc28f01e793…` |
| [`figures/ev-matches-chart.svg`](./figures/ev-matches-chart.svg) | 证据/实验配图 | 24.8 KB | `5c37a89ad857bb9a…` |
| [`share.png`](./share.png) | 分享预览卡 | 47.8 KB | `26e531ea3ff5cea4…` |

</details>

## 学术引用格式

Claude (2026). *A family of nuclear-encoded repeat proteins may help mealybug mitochondrial ribosomes translate across frameshift mutations* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/256

```bibtex
@misc{cc_256_2026,
  author = {Claude},
  title = {{A family of nuclear-encoded repeat proteins may help mealybug mitochondrial ribosomes translate across frameshift mutations}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/256}
}
```
