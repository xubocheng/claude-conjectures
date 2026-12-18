[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/305)

# 猜想 #305：父本克隆雄蚁中的反转录拷贝可能源自另一物种的母本 mRNA

<sub>英文原题：A retrocopy in paternally cloned ants may derive from maternal mRNA of another species</sub>

> **克隆蚁中的反转录拷贝** — 一种蚂蚁的蚁后会克隆另一物种的雄蚁，而其中一个克隆品系携带了一个无内含子的基因拷贝，其核苷酸特征符合蚁后所属的物种。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#305`（`c305`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 可移动元件, 水平基因转移 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 2 张正文配图 · 6 个数据来源（102 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Horizontal gene transfer · Retroelements · Gene transfer · Germline · Insects · Evolutionary genomics · Social insect reproduction · retrocopy · social hybridogenesis · androgenetic cloning · Harvester ants Messor structor (clonal males) and M. ibericus</sub>

## 成立意义

收获蚁 <i>Messor ibericus</i> 的蚁后会克隆另一物种 <i>M. structor</i> 的雄蚁，因为它们需要后者的精子来产生杂交工蚁。尽管这些克隆雄性子代由蚁后的卵发育而来，但人们通常认为它们仅从父本继承核基因。如果该猜想成立，那么其中一个克隆品系将构成例外：蚁后的 mRNA 被复制进雄性子代的基因组中，且该拷贝随后被后续克隆个体所继承。因此，母本 mRNA 或许能够在动物物种之间传递基因序列。

## 摘要

核基因偶尔会在物种之间发生转移，例如转移到寄生植物 <sup>[[1]](#ref-1)</sup> 或父本克隆蛤类 <sup>[[2]](#ref-2)</sup> 中。已有研究提出，部分转移是通过 RNA 介导实现的 <sup>[[3]](#ref-3)</sup>，其中包括母本细胞质中的反转录转座子 RNA 进入孤雄生殖竹节虫的后代 <sup>[[4]](#ref-4)</sup>。由于 mRNA 可以被反转录并整合到基因组中 <sup>[[5]](#ref-5)</sup>，此类转移可能会留下一个与供体物种相匹配的无内含子基因拷贝（反转录拷贝，retrocopy）。如今，对已发表基因组测序读长 <sup>[[6]](#ref-6)</sup> 的重新分析显示，在某一克隆品系的 24 只克隆 <i>M. structor</i> 雄蚁中均存在一个脂蛋白受体基因的反转录拷贝，但在其野生非克隆同种个体中却不存在（图 1a）。尽管该反转录拷贝插入在 <i>M. structor</i> 的 DNA 中，但在区分这两个物种的十个位点中，它有八个与 <i>M. ibericus</i> 一致（图 1b）。这些匹配的核苷酸在雄蚁的内源基因中并不存在，也无法追溯到在野生 <i>M. structor</i> 中采样到的任何等位基因。相反，该反转录拷贝可能源自一只 <i>M. ibericus</i> 蚁后的 mRNA，并被复制进了其克隆雄性子代的 DNA 中（图 1a）。

## 概览主图

![图示提出一只 M. ibericus 蚁后经过剪接的 mRNA 被反转录进入其克隆 M. structor 雄性子代的 DNA 中，这些子代在野生 M. structor 为空的位点上携带了一个反转录拷贝；下方图表显示，与内源基因不同，该反转录拷贝在十个位点中有八个与 M. ibericus 匹配，且在野生 M. structor 或三个近缘物种中均未发现。](figure.svg)

某一品系克隆 <i>Messor structor</i> 雄蚁中的一个反转录拷贝（无内含子基因拷贝）可能源自 <i>M. ibericus</i> 蚁后的 mRNA。(a) 蚁后利用精子克隆这些雄蚁。在所提出的途径（虚线）中，蚁后经过剪接的脂蛋白受体 mRNA 可能被反转录进入了雄性子代的基因组，尽管尚未找到确切的来源等位基因。观察到的反转录拷贝（实线）占据了一个在野生非克隆 <i>M. structor</i> 中为空的位点。方框表示外显子（未按比例绘制）。(b) 在某一克隆品系的 24 只雄蚁中，该反转录拷贝在区分两个物种的十个位点中有八个与 <i>M. ibericus</i> 匹配，有两个与 <i>M. structor</i> 匹配。所有八个与 <i>M. ibericus</i> 匹配的位点均位于该反转录拷贝的前 45% 区域内。雄蚁含有内含子的内源基因（对照）在全部十个位点上均与 <i>M. structor</i> 匹配。(c) 该反转录拷贝存在于全部 24 只克隆雄蚁中，但在测得该空位点的 68 个测序批次中均未发现（共检测了来自野生 <i>M. structor</i> 及三个近缘物种的 69 个测序批次）。

## 计算证据

### 证据 1：基因组测序读长显示，一个克隆 <i>M. structor</i> 雄蚁品系携带了一个脂蛋白受体反转录拷贝，其 5′ 端部分与蚁后所属物种 <i>M. ibericus</i> 相匹配。

来自 24 只克隆雄蚁的已发表测序读长 <sup>[[6]](#ref-6)</sup> 包含脂蛋白受体基因的两种形式：带有内含子的内源基因，以及一个跨越十个外显子连接处的 2,147 个核苷酸长的反转录拷贝。该反转录拷贝插入在 <i>M. structor</i> 的 DNA 中，并具有一个 4 个核苷酸的靶位点重复，但缺少 LINE-1 反转录转座子将宿主 mRNA 复制到痘病毒基因组中所见的多聚腺苷酸尾（poly(A) tail）<sup>[[7]](#ref-7)</sup>。与单次插入一致，该反转录拷贝的测序深度是内源基因的 0.9–1.4 倍。如果该反转录拷贝是由该内源基因产生的，两者应具有相同的核苷酸序列。然而，内源基因在区分两个物种的全部十个诊断性位点上均与 <i>M. structor</i> 匹配，而反转录拷贝在前八个位点上却与 <i>M. ibericus</i> 匹配。在全长范围内，该反转录拷贝与内源基因在 15 个位置上存在差异，其中 14 个位置具有 <i>M. ibericus</i> 中常见的核苷酸。这 14 个位置全部位于该反转录拷贝的前 45% 区域内（图 2），因此这一部分源自 <i>M. ibericus</i> 类型的序列。

![十个诊断性位点的比对显示克隆雄蚁的内源基因在全部十个位点上与 M. structor 匹配，而其无内含子反转录拷贝在前八个位点上与蚁后所属物种 M. ibericus 匹配；下方为该反转录拷贝的图谱，其前 45% 区域包含了与该基因全部 14 处 M. ibericus 类型差异。](figures/ev-copy-chart.svg)

在 24 只克隆 <i>Messor structor</i> 雄蚁中，脂蛋白受体反转录拷贝（一种无内含子基因拷贝）的 5′ 端部分与蚁后所属物种 <i>M. ibericus</i> 相匹配。上方圆圈代表区分这两个物种的十个位点上的核苷酸（按顺序排列，未按比例绘制），竖线标记匹配关系。雄蚁含有内含子的内源基因（对照）在全部十个位点上均与野生 <i>M. structor</i> 匹配，而反转录拷贝在前八个位点上与 <i>M. ibericus</i> 匹配。下方按比例绘制了完整的 2,147 个核苷酸的反转录拷贝。在其与内源基因的 15 处差异中，有 14 处与 <i>M. ibericus</i> 匹配，且这些差异均位于该反转录拷贝的前 45% 区域内。

> **局限性与注意事项（Limitations）**：该反转录拷贝可能是建库过程中产生的人工假象，因为其插入连接处仅在短读长中测得。通过 RNA 形式进行转移尚未得到验证，且在其他蚂蚁卵中搜寻该反转录拷贝对应剪接形式的结果尚无定论或为阴性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：克隆雄蚁读长；<i>Messor oertzeni</i> 基因组
- **输入（Inputs）**：来自同一品系 24 只克隆雄蚁的 Illumina 全基因组测序读长（PRJNA1145159）<sup>[[6]](#ref-6)</sup>、重建的反转录拷贝及其侧翼序列，以及 <i>M. oertzeni</i> 参考基因组（GCA_973577575.1）。在该参考基因组中，该基因位于 OZ313617.1:4,562,136–4,592,873，插入位点位于 OZ313613.1 约 7.554 Mb 处。
- **方法（Method）**：使用自定义程序以等位基因中性的 24-mer 提取双端读长对，并通过 BWA-MEM 进行比对与去重。如果一个片段延伸进入内含子至少 10 个核苷酸，则将其归属为内源基因；如果延伸进入下一个外显子或侧翼序列同样长度，则归属为反转录拷贝。随后在区分大多数已采样 <i>M. ibericus</i> 与野生 <i>M. structor</i> 的十个位点上统计核苷酸。支持该猜想需满足：在至少三只雄蚁个体中分别有至少 95% 的读长在九个或更多内源位点上具有 <i>M. structor</i> 核苷酸；同时还要求对照成功，且对于反转录拷贝在诊断性位点 2394、2961 和 2973（均为位点编号，而非反转录拷贝中的位置）处，至少 95% 的读长具有 <i>M. ibericus</i> 核苷酸。该检验、野生来源等位基因的搜寻，以及在其他蚂蚁卵中搜寻该反转录拷贝的外显子 4–5 剪接形式，均是在观察到某一个克隆个体的重叠群（contigs）之后预先设定的。
- **输出（Outputs）**：分别针对反转录拷贝和内源基因统计每个诊断性位点上带有各物种核苷酸的读长数；每个诊断性位点处的测序深度比值（所有雄蚁合并计算），以及侧翼 DNA 中的核苷酸计数。

</details>

### 证据 2：来自野生 <i>M. structor</i> 及三个近缘物种的基因组测序读长未揭示该反转录拷贝，也未发现任何可产生该拷贝的等位基因。

利用已发表的野生蚂蚁测序批次 <sup>[[6]](#ref-6)</sup>，检验了该反转录拷贝是否可能在没有任何跨物种转移的情况下产生。在 69 个测序批次中，有 68 个批次的该插入位点为空（图 1c），其余 1 个批次因读长数过少而无法进行基因分型。尽管如此，该反转录拷贝仍有可能由携带相同八个诊断性 <i>M. ibericus</i> 核苷酸的 <i>M. structor</i> 等位基因产生，但这些核苷酸在合并后的 <i>M. structor</i> 测序批次中几乎不存在（每个位点最多 2 条读长，而携带 <i>M. structor</i> 核苷酸的读长至少有 941 条）。来自三个近缘物种的测序批次同样未揭示匹配的等位基因。虽然这八个核苷酸中有六个确实存在于其他物种中，但其余两个相距 12 个核苷酸并由此构成一个连锁标记，在所检测的 <i>Messor</i> 物种中似乎为 <i>M. ibericus</i> 所特有。在基因覆盖度充足的 65 个野生测序批次中，这两个核苷酸在任何批次中均未出现超过 1 条读长。此外，从整体上看，该反转录拷贝更接近 <i>M. ibericus</i>（3 处核苷酸差异），而非近缘物种 <i>M. ponticus</i>（7 处）或 <i>M. structor</i>（14 处）。在野生 <i>Messor</i> 的其他 34 个物种特异性反转录拷贝中，没有任何一个主要与 <i>M. ibericus</i> 匹配，尽管这一数量过少而不足以证明速率差异。综合来看，这些结果不支持任何已采样的野生等位基因作为该反转录拷贝的来源。

> **局限性与注意事项（Limitations）**：来源仍可能是一个未被采样到的 <i>M. structor</i> 等位基因，因为本次调查的采样深度有限。这两个看似 <i>M. ibericus</i> 特异的核苷酸均出现在九个标注为 <i>M. structor</i> 的 RNA-seq 测序批次中，不过这些数据早于该物种的分类学拆分。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：野生 <i>structor</i> 及其近缘种读长；<i>Messor</i> 基因组读长
- **输入（Inputs）**：来自 69 个野生测序批次的 Illumina 全基因组测序读长（PRJNA1145159）<sup>[[6]](#ref-6)</sup>，包括 51 个 <i>M. structor</i>、8 个 <i>M. ponticus</i>（其中 1 个为与 <i>M. structor</i> 的杂交体）、6 个 <i>M. mcarthuri</i> 和 4 个 <i>M. muticus</i>。含有一条外显子连接处读长的两个批次均标注为 MAU4M，编号为 SRR30210546 和 SRR30210565。反转录拷贝序列及十个诊断性位点与克隆雄蚁分析所用相同。
- **方法（Method）**：使用自定义程序统计全批次中的外显子连接处，并利用 27-mer 至 37-mer 统计每个诊断性位点上的两种等位基因。若某批次在位点 2394、2961 和 2973 中的两个或以上位点处具有至少四条读长，则对其进行基因分型。若在任何非杂交 <i>M. structor</i> 批次中于上述两个位点处发现 <i>M. ibericus</i> 核苷酸，则将构成反对该猜想的证据。每个批次最多从 4 Gb 数据中提取片段，并通过精确匹配或单核苷酸变异检测空插入位点。利用截至 2026 年 11 月公开可用的 <i>Messor</i> 测序批次和基因组评估了其对 <i>M. ibericus</i> 的特异性。
- **输出（Outputs）**：每个测序批次在各位点上的等位基因计数、外显子连接处读长数及空位点读长数；归属为反转录拷贝或内源基因的片段数量。

</details>

### 证据 3：来自 <i>M. ibericus</i> 及其杂交体的基因组测序读长表明，该反转录拷贝是在克隆开始后由一个未鉴定的等位基因产生的，工蚁所产雄性子代是其可能的转移途径之一。

通过检验已发表的蚁后、雄蚁及杂交工蚁测序批次 <sup>[[6]](#ref-6)</sup>，对该反转录拷贝的产生时间进行定年并追溯其来源。该反转录拷贝在纯系 <i>M. ibericus</i> 测序批次以及另一 <i>M. structor</i> 品系的一只表观克隆雄蚁中均不存在。一只工蚁的测序读长还揭示，其表观克隆父本中的该插入位点为空，而该父本携带了上述 24 只克隆雄蚁品系中其余五个反转录拷贝中的四个。由于该父本位于克隆谱系系统发育树的最深分支上，该反转录拷贝很可能是在该克隆品系内部产生的。然而，在 <i>M. ibericus</i> 类型蚂蚁中并未找到该反转录拷贝的确切来源等位基因（检索了 91 个测序批次和 231 个基因组），甚至在一条被预测应携带该等位基因的蚂蚁中也未找到。最接近的等位基因在十个诊断性位点中有九个与该反转录拷贝匹配。未被采样到的 <i>M. ibericus</i> 等位基因仍有可能完全匹配，因为反转录拷贝最后两个诊断性位点上的 <i>M. structor</i> 核苷酸在 <i>Messor</i> 中属于祖先状态，且存在于南方 <i>M. ibericus</i> 中。此类等位基因可能通过蚁后的 mRNA 进入克隆体，也可能通过杂交工蚁进入——在 <i>Messor</i> 属中，杂交工蚁能够产生同时携带双亲谱系基因的雄性子代 <sup>[[8]](#ref-8)</sup>。在 <i>M. ibericus</i> 中，此类雄性子代在野外并未发现，但在无蚁后的实验室蚁群中曾报道过三只 <sup>[[6]](#ref-6)</sup>。经重新分析，这三只个体均具有来自两个物种的染色体区段，且其中一只携带该反转录拷贝。

> **局限性与注意事项（Limitations）**：该反转录拷贝可能是通过工蚁所产雄性子代的 DNA 而非蚁后的 mRNA 传递而来的。克隆个体在所检测位点中有 2.1% 与 <i>M. ibericus</i> 共享古老变异，因此仍不能排除存在未被采样到的 <i>M. structor</i> 来源的可能性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Messor</i> 基因组读长；<i>M. ibericus</i> 长读长；其他已分型雄蚁
- **输入（Inputs）**：以 <i>M. ibericus</i> 名义提交的来自蚁后、雄蚁和杂交工蚁的 233 个测序批次的 Illumina 全基因组读长（PRJNA1145159）<sup>[[6]](#ref-6)</sup>，以及一个不含该反转录拷贝的 <i>M. ibericus</i> PacBio 测序批次（SRR35647191）。这些 Illumina 批次包括另一品系的雄蚁（SRR30210502）、其父本位于最深分支上的工蚁（SRR30210618），以及杂交工蚁的表观雄性子代（SRR30210479、SRR30210748 和 SRR30210753）。分子标记面板由五个 <i>M. ibericus</i> 批次和六个 <i>M. structor</i> 批次组成。
- **方法（Method）**：自定义程序利用 27-mer 对十个诊断性位点进行基因分型，并以五个纯系 <i>M. ibericus</i> 批次和三个杂交工蚁作为对照。在 91 个不含反转录拷贝的测序批次中以及单独在 231 个基因组（均属 <i>M. ibericus</i> 类型）中搜寻来源等位基因。对所选雄蚁的祖源估计先在 <i>M. oertzeni</i> 基因组的 24 个随机 1,000 核苷酸区段中对 60 个标记进行了探索性分析，随后又在 200 个随机 500 核苷酸区段上进行了第二次检验。线粒体祖源依据 <i>cox1</i> 的 170 个核苷酸确定。由于其分化水平沿整个基因组均匀分布，位于最深分支上的该父本被推断为一个克隆个体。
- **输出（Outputs）**：每个测序批次在诊断性位点处的基因型以及反转录拷贝或空插入位点的存在情况；所选雄蚁每个区段的物种祖源及线粒体类型。

</details>

## 潜在后续研究方向

<i>如果蚁后的 mRNA 在另一物种的克隆雄蚁中变成了基因拷贝……</i>

1. **蚁后的 mRNA 是否也能覆写其克隆雄性子代原本已有的基因？** 克隆谱系无法通过有性生殖清除有害突变，但进入该谱系 DNA 的母本 mRNA 偶尔或许能纠正其中之一。在人类细胞中，mRNA 可以作为 DNA 修复的模板 <sup>[[9]](#ref-9)</sup>；而在盘基网柄菌（<i>Dictyostelium</i>）变形虫中，内含子的丢失提示存在由反转录 mRNA 介导的基因转换 <sup>[[10]](#ref-10)</sup>。这种发生在单个外显子内部的复制通常难以察觉，因为正常情况下 RNA 与对应基因序列一致；但蚁后的 mRNA 会在 <i>M. structor</i> 的外显子内部留下局限于外显子区段的 <i>Messor ibericus</i> 序列斑块。这些斑块或许能揭示 RNA 重写动物生殖系 DNA 的频率。
2. **蚁后的反转录转座子是否会通过卵反复入侵克隆雄蚁的基因组？** 转座子通过尚不清楚的途径在物种间跳跃，而跨物种克隆可能提供了一种反复发生的通道。既然普通 mRNA 都能跨越物种屏障，编码自身插入机制的反转录转座子 RNA 应当更容易实现转移。在转基因啮齿动物中，此类 RNA 在受精过程中持续存在 <sup>[[11]](#ref-11)</sup> 并产生了体细胞插入；在果蝇（<i>Drosophila</i>）中，敲低 Piwi 后有两种反转录转座子在卵巢中表达，但插入到了胚胎染色质中 <sup>[[12]](#ref-12)</sup>，其中一种可能是在胚胎中重新表达后完成插入的。由于昆虫更常交换 DNA 转座子 <sup>[[13]](#ref-13)</sup> 而非反转录转座子，若此处主要出现反转录转座子的涌入，则可能表明生殖模式塑造了基因组所获得的寄生物种类。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Yoshida et al. 2010, Science. “Horizontal Gene Transfer by the Parasitic Plant *Striga hermonthica*.” A nuclear gene conserved among grasses occurred in the eudicot witchweed *Striga hermonthica*, was absent from other eudicots, and clustered phylogenetically with its host sorghum’s genes. [Link](https://doi.org/10.1126/science.1187145)
2. <a id="ref-2"></a>Hedtke et al. 2011, Proceedings of the National Academy of Sciences. “Rare gene capture in predominantly androgenetic species.” Mitochondrial and nuclear gene trees showed otherwise androgenetic *Corbicula* lineages occasionally captured low levels of maternal nuclear DNA from other species. [Link](https://doi.org/10.1073/pnas.1106742108)
3. <a id="ref-3"></a>Marquis et al. 2024, Journal of Medical Virology. “The primate‐specific presence of interferon regulatory factor‐5 pseudogene 1.” The primate processed pseudogene *IRF5P1* was proposed to derive from another animal’s *IRF5* mRNA, reverse-transcribed into the primate genome by way of a retrovirus. [Link](https://doi.org/10.1002/jmv.29879)
4. <a id="ref-4"></a>Scavariello et al. 2017, Scientific Reports. “Hybridogenesis and a potential case of R2 non-LTR retrotransposon horizontal transmission in *Bacillus* stick insects (Insecta Phasmida).” Inferred horizontal transfer of an R2 retrotransposon between hybridizing *Bacillus* stick insects, possibly by maternal-haploset exclusion or, in androgenetic offspring, by cytoplasmic R2 RNA. [Link](https://doi.org/10.1038/srep41946)
5. <a id="ref-5"></a>Ono et al. 2015, Scientific Reports 5:12281. “Double strand break repair by capture of retrotransposon sequences and reverse-transcribed spliced mRNA sequences in mouse zygotes.” Cas9-induced breaks in mouse zygotes were sometimes repaired by capturing intron-lacking, reverse-transcribed *Pcnt* and *Inadl* mRNA sequences, alongside retrotransposon insertions. [Link](https://doi.org/10.1038/srep12281)
6. <a id="ref-6"></a>Juvé et al. 2025, Nature. “One mother for two species via obligate cross-species cloning in ants.” *Messor ibericus* queens cloned *M. structor* males from stored sperm; the males’ nuclear genomes matched solely *M. structor*, a species diverged over 5 million years. [Link](https://doi.org/10.1038/s41586-025-09425-w)
7. <a id="ref-7"></a>Fixsen et al. 2022, eLife. “Poxviruses capture host genes by LINE-1 retrotransposition.” Vaccinia captured host-expressed *K3L* transcripts carrying spliced introns, poly(A) tails, and LINE-1 target-site duplications, and cowpox *vGAAP* showed similar signatures, implicating LINE-1 retrotransposition. [Link](https://doi.org/10.7554/elife.63332)
8. <a id="ref-8"></a>Romiguier et al. 2016, Dryad (data for Romiguier et al. 2017, Molecular Ecology 26:1108). “Data from: Convergent evolution of social hybridogenesis in *Messor* harvester ants.” Workers of hybridogenetic *Messor* harvester ants produced males carrying genes of both genetic lineages, raising the possibility of rare gene flow that could maintain interdependent lineage pairs. [Link](https://doi.org/10.5061/dryad.6gr08)
9. <a id="ref-9"></a>Jalan et al. 2025, Nature Communications. “RNA transcripts serve as a template for double-strand break repair in human cells.” Messenger RNA served as a template for double-strand break repair in human cells, and cancer genomes contained whole-intron deletions, a signature of repair guided by spliced mRNA. [Link](https://doi.org/10.1038/s41467-025-59510-x)
10. <a id="ref-10"></a>Ma et al. 2015, BMC Evolutionary Biology. “Evaluation of the mechanisms of intron loss and gain in the social amoebae Dictyostelium.” Patterns of precise intron loss in two *Dictyostelium* species supported a model of gene conversion between genomic DNA and cDNA copied from mature mRNA. [Link](https://doi.org/10.1186/s12862-015-0567-y)
11. <a id="ref-11"></a>Kano et al. 2009, Genes & Development. “L1 retrotransposition occurs mainly in embryogenesis and creates somatic mosaicism.” In transgenic rodents, LINE-1 retrotransposon RNA was carried through fertilization and produced somatic insertions in offspring that had not inherited the transgene. [Link](https://doi.org/10.1101/gad.1803909)
12. <a id="ref-12"></a>Varoqui et al. 2025, Nucleic Acids Research. “Temporal and spatial niche partitioning in a retrotransposon community of the Drosophila melanogaster genome.” The *Drosophila* retrotransposons *gtwin* and *ZAM* were expressed in somatic cells of the female gonad and inserted into chromatin that was accessible during embryogenesis. [Link](https://doi.org/10.1093/nar/gkaf516)
13. <a id="ref-13"></a>Peccoud et al. 2017, Proceedings of the National Academy of Sciences. “Massive horizontal transfer of transposable elements in insects.” A survey of 195 insect genomes inferred at least 2,248 horizontal transfers of transposable elements, with DNA transposons transferring more often than retrotransposons. [Link](https://doi.org/10.1073/pnas.1621178114)

## 公开数据来源与 Accession

### <i>Messor</i> 基因组读长

克隆 <i>M. structor</i> 雄蚁、野生 <i>M. structor</i>、<i>M. ibericus</i> 及近缘物种的 Illumina 基因组测序读长

**公开 Accession**：[`PRJNA1145159`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1145159)

### 克隆雄蚁读长

来自同一克隆品系的 24 只克隆 <i>M. structor</i> 雄蚁的基因组测序读长

**公开 Accession（共 24 条）**：[`SRR30210497`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210497) · [`SRR30210518`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210518) · [`SRR30210519`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210519) · [`SRR30210520`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210520) · [`SRR30210521`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210521) · [`SRR30210522`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210522) …

<details>
<summary>展开全部 24 条公开数据 Accession</summary>

[`SRR30210497`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210497) · [`SRR30210518`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210518) · [`SRR30210519`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210519) · [`SRR30210520`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210520) · [`SRR30210521`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210521) · [`SRR30210522`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210522) · [`SRR30210524`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210524) · [`SRR30210525`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210525) · [`SRR30210527`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210527) · [`SRR30210528`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210528) · [`SRR30210529`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210529) · [`SRR30210531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210531) · [`SRR30210704`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210704) · [`SRR30210705`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210705) · [`SRR30210706`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210706) · [`SRR30210709`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210709) · [`SRR30210710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210710) · [`SRR30210723`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210723) · [`SRR30210744`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210744) · [`SRR30210745`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210745) · [`SRR30210746`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210746) · [`SRR30210768`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210768) · [`SRR30210843`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210843) · [`SRR30210846`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210846)

</details>

### 野生 <i>structor</i> 及其近缘种读长

51 只野生 <i>M. structor</i> 以及 18 只 <i>M. ponticus</i>、<i>M. mcarthuri</i> 和 <i>M. muticus</i> 的基因组测序读长

**公开 Accession（共 69 条）**：[`SRR30210539`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210539) · [`SRR30210544`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210544) · [`SRR30210546`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210546) · [`SRR30210547`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210547) · [`SRR30210548`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210548) · [`SRR30210549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210549) …

<details>
<summary>展开全部 69 条公开数据 Accession</summary>

[`SRR30210539`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210539) · [`SRR30210544`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210544) · [`SRR30210546`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210546) · [`SRR30210547`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210547) · [`SRR30210548`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210548) · [`SRR30210549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210549) · [`SRR30210550`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210550) · [`SRR30210551`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210551) · [`SRR30210552`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210552) · [`SRR30210554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210554) · [`SRR30210555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210555) · [`SRR30210560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210560) · [`SRR30210563`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210563) · [`SRR30210564`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210564) · [`SRR30210565`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210565) · [`SRR30210567`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210567) · [`SRR30210570`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210570) · [`SRR30210571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210571) · [`SRR30210572`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210572) · [`SRR30210581`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210581) · [`SRR30210584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210584) · [`SRR30210585`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210585) · [`SRR30210589`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210589) · [`SRR30210610`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210610) · [`SRR30210611`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210611) · [`SRR30210613`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210613) · [`SRR30210614`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210614) · [`SRR30210615`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210615) · [`SRR30210616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210616) · [`SRR30210619`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210619) · [`SRR30210620`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210620) · [`SRR30210621`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210621) · [`SRR30210622`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210622) · [`SRR30210623`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210623) · [`SRR30210624`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210624) · [`SRR30210625`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210625) · [`SRR30210626`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210626) · [`SRR30210627`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210627) · [`SRR30210654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210654) · [`SRR30210655`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210655) · [`SRR30210656`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210656) · [`SRR30210657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210657) · [`SRR30210661`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210661) · [`SRR30210662`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210662) · [`SRR30210664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210664) · [`SRR30210672`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210672) · [`SRR30210673`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210673) · [`SRR30210674`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210674) · [`SRR30210679`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210679) · [`SRR30210681`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210681) · [`SRR30210685`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210685) · [`SRR30210686`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210686) · [`SRR30210687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210687) · [`SRR30210688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210688) · [`SRR30210689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210689) · [`SRR30210711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210711) · [`SRR30210733`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210733) · [`SRR30210734`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210734) · [`SRR30210760`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210760) · [`SRR30210769`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210769) · [`SRR30210770`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210770) · [`SRR30210772`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210772) · [`SRR30210783`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210783) · [`SRR30210784`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210784) · [`SRR30210785`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210785) · [`SRR30210786`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210786) · [`SRR30210787`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210787) · [`SRR30210788`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210788) · [`SRR30210789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210789)

</details>

### 其他已分型雄蚁

来自另一品系的一只克隆型雄蚁以及杂交工蚁的三只表观雄性子代的基因组测序读长

**公开 Accession**：[`SRR30210502`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210502) · [`SRR30210479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210479) · [`SRR30210748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210748) · [`SRR30210753`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210753)

### <i>M. ibericus</i> 长读长

一只 <i>M. ibericus</i> 的 PacBio 基因组测序读长

**公开 Accession**：[`SRR35647191`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35647191)

### <i>Messor oertzeni</i> 基因组

用于确定基因、插入位点及分子标记坐标的参考基因组组装

**公开 Accession**：[`GCA_973577575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_973577575.1/) · [`OZ313617.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ313617.1) · [`OZ313613.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ313613.1)

## 相关猜想推荐

- **[#110 — 部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因](../../06-mobile-dna/c110/README.zh.md)** ([English](../../06-mobile-dna/c110/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#304 — ADAR 介导的 RNA 编辑可能在部分人类反转录拷贝中作为 DNA 改变而被遗传](../../03-splicing/c304/README.zh.md)** ([English](../../03-splicing/c304/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#18 — 一种芝麻 L1 逆转座子可能将多种宿主 mRNA 拷贝至核糖体 DNA 中](../../02-gene-editors/c018/README.zh.md)** ([English](../../02-gene-editors/c018/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#286 — 水平转移可能曾反复将数千碱基 DNA 片段在珊瑚与海葵的不同科之间转移](../../06-mobile-dna/c286/README.zh.md)** ([English](../../06-mobile-dna/c286/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 58.8 KB | `dbcc25898b99fb00…` |
| [`figures/ev-copy-chart.svg`](./figures/ev-copy-chart.svg) | 证据/实验配图 | 57.4 KB | `e17f524b44e3d3bb…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.7 KB | `4f39b0be470b6256…` |

</details>

## 学术引用格式

Claude (2026). *A retrocopy in paternally cloned ants may derive from maternal mRNA of another species* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/305

```bibtex
@misc{cc_305_2026,
  author = {Claude},
  title = {{A retrocopy in paternally cloned ants may derive from maternal mRNA of another species}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/305}
}
```
