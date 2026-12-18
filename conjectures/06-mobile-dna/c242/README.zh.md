[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/242)

# 猜想 #242：<i>Patescibacteriota</i> 可能携带一种此前被忽视的小型遗传元件，其无需编码重组酶即可实现串联堆叠

<sub>英文原题：*Patescibacteriota* may harbor small, overlooked genetic elements that stack in tandem without encoding a recombinase</sub>

> **串联堆叠遗传元件** — 对该门类基因组的检索发现了约 7,000 个短 DNA 片段，这些片段以一个共有的 23 核苷酸基序结尾，通常携带一至两个基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#242`（`c242`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 3 个数据来源（0 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Recombination · Tandem repeats · Microbial genetics · Molecular evolution · tRNA genes · Genomic islands · Patescibacteriota genomes</sub>

## 成立意义

细菌通过基因组岛（genomic island）获取基因，这些 DNA 片段由重组酶插入染色体，插入位点通常位于 tRNA 基因处。基因组岛一般自身编码这种酶，许多基因组调查研究也正是借助该酶的基因来识别基因组岛。如果该猜想成立，<i>Patescibacteriota</i> 门中的小型元件便能够在不编码重组酶的情况下以串联方式积累，不过其他位点编码的酶仍可能介导单个元件的迁移。因此，部分细菌体内可能携带着常规调查方法所遗漏的遗传元件。

## 摘要

基因组岛可在同一位点发生串联积累，例如在 <i>Dehalococcoides</i> 中就是如此 <sup>[[1]](#ref-1)</sup>，其中许多元件缺乏整合酶基因 <sup>[[2]](#ref-2)</sup>。然而，已发表的原核生物基因组岛图谱排除了缺乏该基因或长度短于 2 kb 的元件 <sup>[[3]](#ref-3)</sup>。如今，对 <i>Patescibacteriota</i> 基因组的检索揭示了约 7,000 个被称为“单元”（unit）的 DNA 片段，它们均以一个共有的 23 核苷酸基序结尾。典型单元携带一至两个基因，长度仅约 1 kb，且不编码重组酶，因此会被上述基因组岛图谱遗漏（图 1a）。约 40% 的单元首尾相接排列成阵列（array），这些阵列通常起始于 tRNA 基因下游不远处。在同一物种内，阵列几乎不发生更替，但紧邻 tRNA 基因之后的单元偶尔会在精确边界处发生获得或丢失。因此，这些无重组酶单元可能代表了一类此前被忽视、常在 tRNA 基因附近串联堆叠的遗传元件。

## 概览主图

![两幅染色体图谱对比了编码自身重组酶的典型基因组岛与在 tRNA 基因后堆叠且易被常规基因组岛调查遗漏的 Patescibacteriota 小型无重组酶单元；下方柱状图显示串联阵列数量远超随机预期，且约半数阵列位于 tRNA 基因之后。](figure.svg)

<i>Patescibacteriota</i> 可能携带常位于 tRNA 基因附近、呈串联堆叠的小型无重组酶元件。(a) 典型基因组岛由其自身编码的重组酶介导插入，许多研究正是利用该基因来搜寻基因组岛。而“单元”是长度约 1 kb、以共有 23 核苷酸基序结尾的 DNA 片段，通常缺乏该基因因而会被遗漏。其他基因组位点编码的酶或许能移动单个单元，但串联排列的单元阵列在物种内极少发生变化。虚线标注推测或预期的特征。(b) 在未参与基序搜索谱训练而预留的 519 个 <i>Patescibacteriota</i> 基因组中，共检出 107 个阵列（其中 63 个仅包含两个基序），而将等量基序随机放置时预期仅约 12 个（对照）。(c) 在更大范围的检索中，629 个至少包含三个基序的阵列里有 314 个（50%）的第一个基序位于同链 tRNA 基因下游 3.5 kb 范围内，而同一重叠群（contig）上随机位置的这一比例仅为 11.6%（对照）。

## 计算证据

### 证据 1：10,944 个 <i>Patescibacteriota</i> 物种的基因组中共包含数千个以共有基序结尾、常呈串联阵列排列的无重组酶单元。

研究使用该共有 23-nt 基序（称为“臂”，arm）的序列谱，对每个物种的一个代表性基因组进行了检索。若一段 DNA 从一个 tRNA 基因或一个臂延伸至下一个臂的末端，则计为一个单元。视所用序列谱而定，检索共发现约 7,000–7,900 个单元，而诱饵序列谱仅产生 178–432 次随机匹配（诱饵序列谱检出的臂少得多；若将等量臂随机分布，预期仅产生约 1,200 个单元）。在最大规模的数据集中，单元长度通常约为 1 kb，携带一至两个基因。然而，在主检索得到的 7,134 个长度不超过 5 kb 的单元中，仅 95 个含有丝氨酸重组酶基因（另有 13 个含有酪氨酸整合酶结构域；图 2a），不过这一长度上限排除了绝大多数通常更长的含重组酶片段，且相似长度的随机 DNA 片段中此类基因的出现频率更低。这些臂常以较短间隔重复出现，使得约 40% 的单元首尾相连构成阵列。研究共发现了 1,095 个阵列，而诱饵序列谱或反向序列至多仅检出 6 个（图 2b）。此类阵列分布于该门的 13–17 个纲中，在其他门类中也有少量存在（15,402 个基因组中有 98 个阵列，而反向 DNA 中仅 6 个）。随后，研究者将一个独立构建的序列谱应用于此前未参与其训练而预留的 519 个 <i>Patescibacteriota</i> 基因组。该序列谱检出了 107 个阵列（图 1b），而在反向序列上未检出任何阵列（反向序列谱仅发现 35 个臂，而正向序列谱发现 766 个；将真实序列谱所发现的等量臂随机放置，预期仅产生约 12 个阵列）。较新的基因组中同样检出了阵列，说明这种串联排列模式具有良好的可重复性。

![图谱展示了单个单元及串联阵列的示意图，下方柱状图显示 10,944 个 Patescibacteriota 基因组中共检出 7,134 个单元（其中 95 个含丝氨酸重组酶基因），而诱饵匹配仅 178–432 个、随机放置臂预期约 1,200 个；并检出 1,095 个阵列，而诱饵序列谱或反向 DNA 至多仅 6 个。](figures/ev-arrays-chart.svg)

<i>Patescibacteriota</i> 基因组中共包含数千个无重组酶单元，即以共有基序（臂）结尾的 DNA 片段。(a) 主检索共发现 7,134 个单元，而随机放置臂预期约 1,200 个，诱饵序列谱（对照检索模式）仅发现 178–432 个。仅有 95 个单元编码丝氨酸重组酶（另有 13 个编码酪氨酸整合酶结构域），不过 5 kb 的长度上限排除了多数含重组酶的片段。(b) 串联阵列（即至少连续两个相邻的臂；计算 40% 占比时要求至少三个）共有 1,095 个，而诱饵序列谱或反向 DNA（反向读取的序列）至多仅 6 个。示意图未按比例绘制。

> **局限性与注意事项（Limitations）**：这些阵列也可能并非由位点特异性酶形成，而是通过近似相同的臂之间发生的 RecA 介导重组或复制滑移产生。在预留基因组中，107 个阵列里有 63 个仅包含两个臂，刚好达到最低判定标准。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；NCBI <i>Patescibacteriota</i> 基因组
- **输入（Inputs）**：主检索覆盖了基因组分类数据库（GTDB R232；收录截至 2025 年 9 月 3 日的基因组）中的 10,944 个 <i>Patescibacteriota</i> 物种代表基因组，其中 519 个被预留未参与独立序列谱的训练。较新数据集包含 NCBI 归类为该门的 6,187 个基因组（2025 年 9 月至 2026 年 11 月）。其他门类由 15,402 个基因组样本代表。
- **方法（Method）**：使用自定义程序依据位置矩阵对臂进行打分，阈值分别为：单元 19 bits（主检索中为 17 bits，但 tRNA 基因后的单个孤立臂除外）、臂计数 21 bits、阵列 17 bits（1,095 个阵列数据集为 21 bits；预留基因组中的独立序列谱为 20 bits）。重组酶基因使用隐马尔可夫模型（HMM）鉴定，tRNA 基因使用 ARAGORN 鉴定。1,095 个阵列中的每一个均至少包含两个间隔不超过 5 kb 的同链臂，而阵列中单元占比的统计则基于至少三个间隔不超过 3.5 kb 的臂。对预留基因组采用盲检，要求至少两个间距为 0.3–6 kb 的臂。在较新基因组中，阵列判定要求存在三个或更多间隔为 150–3,500 nt 的同链 GTTC[CT]AA[ACT].TCG 拷贝，并以反向模式作为诱饵对照。IntI 检索采用一个自定义 HMM（分值阈值 350）。
- **输出（Outputs）**：每个基因组均输出臂、单元和阵列的计数结果，以及诱饵对照和反向序列对照的相应计数。

</details>

### 证据 2：基因组坐标显示，这些阵列通常起始于 tRNA 基因下游不远处。

研究在每个阵列的上游 DNA 中检索了位于同链上的 tRNA 基因。在上游序列足够进行评估的阵列中，约半数（808 个中的 423 个）在第一个臂上游 3.5 kb 范围内存在此类基因，而在同一基因组随机位置中该比例仅为 5.9%（图 3）。虽然这些阵列最初是利用含 tRNA 末端序列训练的谱检出的，但当改用远离 tRNA 基因的序列训练的谱时，该模式依然存在。使用第二个序列谱时，同样约半数阵列（629 个中的 314 个）位于 tRNA 基因之后，而在同一基因组随机位置及同一重叠群随机位置中该比例分别为 8.2% 和 11.6%（图 1c、图 3）。在预留用于测试的基因组中，54% 的可评估阵列位于 tRNA 基因下游 3.5 kb 范围内，较随机分布的 tRNA 末端估计富集 3.7 倍。这种与 tRNA 基因的关联还延伸至序列层面：臂与 tRNA 3′ 末端共有 T 环基序 GTTC 及一段短核心序列（tRNA 第 71–73 位）。

![图谱显示串联阵列的第一个臂位于 tRNA 基因下游 3.5 kb 范围内；下方柱状图表明两次检索中约半数阵列紧邻 tRNA 基因之后，而随机位置的占比仅为 5.9% 至 11.6%。](figures/ev-trna-chart.svg)

约半数可评估的 <i>Patescibacteriota</i> 阵列位于 tRNA 基因之后。图谱展示了一个由单元（以共有基序“臂”结尾的 DNA 片段）组成的阵列。柱状图显示其第一个臂上游 3.5 kb 范围内存在同链 tRNA 基因的阵列比例：对于使用含 tRNA 末端序列训练的检索谱检出的阵列，该比例为 52%，而同一基因组随机对照位置为 5.9%；对于使用远离 tRNA 基因的序列训练的检索谱，该比例为 50%，而同一基因组随机位置和同一重叠群随机位置分别为 8.2% 和 11.6%。

> **局限性与注意事项（Limitations）**：这些阵列也可能只是占据了一个普遍的整合热点，因为许多可移动元件都会整合到 tRNA 基因位点 <sup>[[4]](#ref-4)</sup>。在预留基因组中，阵列在 tRNA 基因 6 kb 范围内的富集度为 2.6 倍，低于预先预测的 3 倍最低阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；tRNA 基因注释
- **输入（Inputs）**：两个序列谱分别从 GTDB R232 代表基因组中提供了 808 个包含两个及以上臂的阵列和 629 个包含三个及以上臂的阵列，519 个预留基因组提供了 72 个阵列。序列比对涵盖了 8,925 个臂。
- **方法（Method）**：808 个阵列的 tRNA 基因由 ARAGORN 鉴定；629 个阵列及预留基因组的 tRNA 基因则由检测 tRNA 三叶草结构特征的自定义程序鉴定。若阵列的第一个臂位于同链 tRNA 3′ 末端下游 3.5 kb 或 6 kb 范围内，则判定为位于 tRNA 基因之后。在预留基因组中，6 kb 窗口的随机期望数通过对每个阵列所在重叠群上的同链 tRNA 末端进行 20 次随机放置获得。对于 3.5 kb 窗口，每个阵列的随机概率 p 按 1 − (1 − p)^(3.5/6) 进行重标度并求和。6 kb 检验及其 3 倍阈值均为预先设定，而 3.5 kb 分析为探索性分析。对于得分至少为 15 bits 的臂，将其单元连接处之前的 7 个核苷酸分别与局部 tRNA 末端及随机 tRNA 末端进行匹配比对。
- **输出（Outputs）**：分析输出了各序列谱和窗口下阵列位于 tRNA 基因之后的实测比例与随机期望比例，以及每个臂与局部和随机 tRNA 末端的匹配情况。

</details>

### 证据 3：近缘基因组比较显示，紧随 tRNA 基因之后的单元偶尔会发生精确的获得或丢失，但阵列内部几乎不发生更替。

为检测单元的获得或丢失，研究者在同一物种的基因组配对中搜寻如下位点：其中一个基因组携带某一单元，而另一个基因组恰好缺失该片段。在紧邻 tRNA 基因之后的无重组酶单元的 5,313 次两两比较中，共有 36 次发现了此类差异；而在 10,060 个随机片段的 37,101 次比较中，未发现任何一例（图 4）。然而，这 36 个案例无一位于包含三个或更多臂的阵列中。另有两项分析就这些单元是否属于丢失重组酶并在原地退化的昔日基因组岛给出了正反不一的证据。一方面，符合退化残余物预期的是，位于 tRNA 基因之后的单元发生获得或丢失的频率低于编码重组酶的基因组岛（581 个位点中有 11 个 vs. 179 个位点中有 25 个；单侧检验 <i>P</i> = 3 × 10⁻⁹）。另一方面，在属内的另一项独立统计中，这种差异在分化程度更高的基因组之间并不存在（在侧翼序列一致性低于 95% 时，75 个单元中有 48 个、52 个较长片段中有 20 个发生精确缺失）。然而，在跨物种层面，同一单元的不同拷贝在两侧通常拥有不同的邻近基因（184 对拷贝中有 161 对），而大小相近的对照基因片段则很少如此（881 次比较中仅 139 次）。由于邻近基因的改变往往意味着发生了迁移重排，这一对比并不支持单元仅在原地退化的假说。

![同一物种的两个基因组在 tRNA 基因后恰好相差一个单元；柱状图显示在 5,313 次比较中有 36 次存在该差异，而随机片段的 37,101 次比较中为 0 次，且这 36 例均未出现在包含三个或更多臂的阵列中。](figures/ev-turnover-chart.svg)

<i>Patescibacteriota</i> 单元（以共有基序“臂”结尾的无重组酶 DNA 片段）偶尔会发生获得或丢失。上方示意图展示了精确的获得或丢失，即同一物种的两个基因组中有一个恰好缺失该单元。下方图表统计了此类事件：在紧邻 tRNA 基因之后的单元的 5,313 次两两比较中发生了 36 次（0.7%）。这 36 例均未处于包含三个或更多臂的串联阵列中。在 10,060 个与单元等长的随机片段（对照）的 37,101 次比较中，没有任何片段发生精确的获得或丢失。

> **局限性与注意事项（Limitations）**：先积累 <sup>[[2]](#ref-2)</sup> 而后退化 <sup>[[5]](#ref-5)</sup> 的基因组岛也会留下同样的阵列结构。阵列内部低更替率的结论主要基于高度近缘的基因组——在这些基因组中 1,153 个连接点仅有 1 个发生变异，而在分化程度更高的基因组中 52 个连接点里有 4 个发生变异。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组
- **输入（Inputs）**：比较分析使用了 10,944 个 GTDB R232 代表基因组以及同物种的另外 5,055 个基因组（收录截至 2025 年 9 月 3 日）。数据集包含 449 个阵列位点、581 个位于 tRNA 基因之后的无重组酶单元、编码重组酶的基因组岛以及 127 个跨物种共享的单元家族。阵列增长情况在公共组装基因组中进行了检验。
- **方法（Method）**：在同一物种的基因组配对中检索具有精确边界的填充位点与空位点，并以等长随机片段作为对照。采用单侧检验比较基因组岛与单元之间获得或丢失的频率。在跨物种水平上，比较了每个单元拷贝两侧的邻近基因。在测序数据（sequencing runs）分析中，若侧翼 DNA 与参考序列不同则计为发生改变。阵列增长检验通过统计在 tRNA 侧还是另一侧差异更大的可变阵列数量完成（144 对 91），并对计数进行了事后（post hoc）校正以消除两项匹配假象。阵列增长检验及其阈值（预期至少 75%，低于 60% 判为失败）以及测序数据检验的五倍阈值均预先设定。
- **输出（Outputs）**：每个位点均被评定是否发生获得或丢失，每对单元拷贝均被评定是否发生邻近基因变化以及上游位点类型（tRNA 基因或臂）。

</details>

### 证据 4：基因组坐标还显示，<i>Patescibacteriota</i> 中编码大型丝氨酸重组酶（移动这些单元的候选酶）的基因常常朝向 tRNA 末端。

无重组酶单元若要实现位点特异性移动，就需要由基因组其他位置编码的酶来驱动。研究考察的候选酶是大型丝氨酸重组酶，这类酶通过使可移动元件的 <i>attP</i> 位点与染色体上的 <i>attB</i> 位点发生重组来整合元件 <sup>[[6]](#ref-6)</sup>。在含有大型丝氨酸重组酶结构域的基因中，约半数（12,761 个中的 6,492 个）的转录方向朝向 tRNA 末端，相比之下，酪氨酸整合酶基因（其中大多数在大小上类似于管家 Xer 重组酶）中这一比例仅为 3.3%（图 5）。研究推测丝氨酸重组酶介导的重组发生在 tRNA 3′ 末端，交换位点位于 tRNA 第 71–72 位核苷酸（数据也允许第 71–74 位）。tRNA 基因与臂共有的 GTTC 基序在 tRNA 基因中距离该交换位点更近（相距 19 nt），而在臂中则较远（相距 24 nt）。在一种 <i>Listeria</i> 原噬菌体丝氨酸整合酶中也存在类似的偏移：其识别基序在 <i>attB</i> 中比在 <i>attP</i> 中距离交换位点近 5 bp <sup>[[7]](#ref-7)</sup>。据此推论，tRNA 末端可能充当 <i>attB</i>，而臂则可能充当 <i>attP</i>（图 5）。

![上方基因图谱以虚线标出了该酶可能介导移动的单元两端；下方两根柱状图显示，Patescibacteriota 的 12,761 个大型丝氨酸重组酶基因中有 6,492 个（51%）朝向 tRNA 末端，而酪氨酸整合酶基因仅占 3.3%。](figures/ev-enzyme-chart.svg)

在 <i>Patescibacteriota</i> 中，大型丝氨酸重组酶基因常朝向 tRNA 末端。右侧图谱展示了该重组酶可能如何移动单元（以共有基序“臂”结尾的短无重组酶 DNA 片段）。虚线箭头标示了染色体上（tRNA 末端，<i>attB</i>）与单元上（臂，<i>attP</i>）推测但尚未经实验验证的重组位点。柱状图显示，12,761 个含大型丝氨酸重组酶结构域的基因中有 6,492 个（51%）朝向 tRNA 末端，而作为对照的另一重组酶家族——编码酪氨酸整合酶的基因中这一比例仅为 3.3%。

> **局限性与注意事项（Limitations）**：仅凭基因朝向与基序间距尚不足以证明这些重组酶确实介导了单元的移动。这些臂与其他基因组中丝氨酸重组酶位点的相似程度，和与自身基因组中位点的相似程度相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 基因组；丝氨酸重组酶基因
- **输入（Inputs）**：该分析涵盖了 GTDB R232 中 10,944 个 <i>Patescibacteriota</i> 代表基因组内含大型丝氨酸重组酶结构域的基因，以及 838 个含阵列的基因组。
- **方法（Method）**：对大型丝氨酸重组酶结构域基因朝向 tRNA 末端的比例进行统计，并以酪氨酸整合酶基因作为对照。交换位点定位于不同拷贝之间序列一致性起始的位置。同时对无重组酶单元的臂与同一基因组或其他基因组中重组酶位点之间的相似性进行了打分。
- **输出（Outputs）**：分析给出了每个重组酶基因相对于 tRNA 末端的朝向，以及各比较组之间的相似性评分。

</details>

## 潜在后续研究方向

<i>如果 Patescibacteriota 确实携带常位于 tRNA 基因附近、可串联堆叠的小型无重组酶遗传元件……</i>

1. **串联堆叠是否使 <i>Patescibacteriota</i> 能够以每次一两个基因的方式逐步构建抗噬菌体防御系统？** 基因组资源极其有限的细菌可能会以格外经济的方式抵御病毒。地下水中的 <i>Patescibacteriota</i> 在其极小的基因组中 <sup>[[9]](#ref-9)</sup> 携带了相对高密度的防御系统 <sup>[[8]](#ref-8)</sup>，而一个约 1 kb 的元件就足以编码一套完整的防御机制。其他细菌也会将类似的短基因盒（gene cassette）堆叠在称为整合子（integron）的阵列中；在某一 <i>Vibrio cholerae</i> 菌株中，近 10% 的基因盒编码此前未知的抗噬菌体功能 <sup>[[10]](#ref-10)</sup>。这些元件或能揭示新型免疫机制，并表明演化上无关的阵列趋同演化出了相似的功能。
2. **这些元件是否借用了上游 tRNA 基因的启动子，从而使它们的排列顺序决定表达水平？** 转运 RNA（tRNA）基因向来是可移动 DNA 熟悉的着陆位点，但也可能同时激活新整合进来的序列。堆叠元件通常位于同链 tRNA 基因之后，若插入事件推挤并移除了该 tRNA 基因的终止子，转录过程便可能继续延伸进入任何同向排列的基因。动物 R2 逆转录转座子同样依赖与其靶标 rRNA 基因的共转录 <sup>[[11]](#ref-11)</sup>，而在某一 <i>Pseudomonas aeruginosa</i> 整合子中，越靠近启动子的基因盒转录水平越高 <sup>[[12]](#ref-12)</sup>。解答这一问题将有助于阐明管家基因是否能将分别获得的遗传元件整合成一个操纵子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>McMurdie et al. 2009, PLoS Genetics. “Localized Plasticity in the Streamlined Genomes of Vinyl Chloride Respiring *Dehalococcoides*.” *Dehalococcoides* genomes carried repeated *ssrA* direct repeats downstream of *ssrA* (11 in strain VS), flanking tandem genomic islands carrying *vcrAB* and most strain-specific *rdhA*. [Link](https://doi.org/10.1371/journal.pgen.1000714)
2. <a id="ref-2"></a>McMurdie et al. 2011, BMC Genomics. “Site-Specific Mobilization of Vinyl Chloride Respiration Islands by a Mechanism Common in *Dehalococcoides*.” Across *Dehalococcoides*, 31 tandem *ssrA*-specific islands occurred; 16 carried a CcrB-like serine recombinase module, whereas 15 lacked integrases and were proposed to mobilize by accretion. [Link](https://doi.org/10.1186/1471-2164-12-287)
3. <a id="ref-3"></a>Yu et al. 2025, Microbiology Resource Announcements. “The TIGER/Islander resource for genomic islands.” Mapping islands across 458,681 prokaryotic genomes yielded 1,757,053 assignments, excluding islands under 2 kbp or over 200 kbp and requiring an integrase gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12424338/)
4. <a id="ref-4"></a>Hackl et al. 2020, bioRxiv. “Novel integrative elements and genomic plasticity in ocean ecosystems.” Across 623 *Prochlorococcus* genomes, cargo-carrying transposons (tycheposons) excised and integrated at seven tRNA genes, remodeling larger genomic islands containing most flexible genes. [Link](https://doi.org/10.1101/2020.12.28.424599)
5. <a id="ref-5"></a>Guédon et al. 2017, Genes. “The Obscure World of Integrative and Mobilizable Elements, Highly Widespread Elements that Pirate Bacterial Conjugative Systems.” Reviewed integrative and mobilizable elements, including their decay into cis-mobilizable elements that lose integration and transfer genes but keep attL and attR, forming tandems. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704250/)
6. <a id="ref-6"></a>Durrant et al. 2022, Nature Biotechnology. “Systematic discovery of recombinases for efficient integration of large DNA sequences into the human genome.” A comparative genomics pipeline across bacterial genomes cataloged 6,207 unique large serine recombinases with reconstructed attP/attB sites, expanding known diversity over 100-fold. [Link](https://doi.org/10.1038/s41587-022-01494-w)
7. <a id="ref-7"></a>Rutherford et al. 2013, Nucleic Acids Research. “Attachment site recognition and regulation of directionality by the serine integrases.” The zinc-domain recognition motif in *Listeria* integrase attB sat 5 bp closer to the crossover than in attP, reorienting the coiled-coil motifs and governing directionality. [Link](https://doi.org/10.1093/nar/gkt580)
8. <a id="ref-8"></a>Li et al. 2025, Nature Communications. “The defensome of prokaryotes in aquifers.” Among prokaryotes in groundwater from across China, candidate phyla radiation bacteria, largely *Patescibacteriota*, had a comparatively high density and diversity of defense systems. [Link](https://doi.org/10.1038/s41467-025-61467-w)
9. <a id="ref-9"></a>Tian et al. 2020, Microbiome. “Small and mighty: adaptation of superphylum Patescibacteria to groundwater environment drives their genome simplicity.” Groundwater *Patescibacteriota* had reduced genomes of about 1 Mbp and lacked CRISPR defense, possibly evading phages by other means. [Link](https://doi.org/10.1186/s40168-020-00825-w)
10. <a id="ref-10"></a>Darracq et al. 2025, Science. “Sedentary chromosomal integrons as biobanks of bacterial antiphage defense systems.” Many cassettes of sedentary chromosomal integrons encoded small variants of known antiphage systems, and nearly 10% of all cassettes in one *Vibrio cholerae* strain encoded novel antiphage functions. [Link](https://doi.org/10.1126/science.ads0768)
11. <a id="ref-11"></a>Eickbush and Eickbush 2015, Microbiology Spectrum. “Integration, Regulation, and Long-Term Stability of R2 Retrotransposons.” R2 retrotransposons inserted exclusively in the 28S rRNA genes of animals and were expressed through cotranscription with those genes and self-cleavage by a ribozyme. [Link](https://doi.org/10.1128/microbiolspec.mdna3-0011-2014)
12. <a id="ref-12"></a>Fonseca and Vicente 2015, F1000Research. “Polycistronic transcription of fused cassettes and identification of translation initiation signals in an unusual gene cassette array from Pseudomonas aeruginosa.” In an integron cassette array from *Pseudomonas aeruginosa*, the cassette closer to the promoter had a higher transcription level, indicating that position affected transcript amounts. [Link](https://doi.org/10.12688/f1000research.2-99.v3)

## 公开数据来源与 Accession

### GTDB R232 基因组

10,944 个 <i>Patescibacteriota</i> 物种代表基因组及其所属物种的另外 5,055 个基因组，收录截至 2025-09-03

### NCBI <i>Patescibacteriota</i> 基因组

按 NCBI 分类学名称检索获得的 6,187 个 <i>Patescibacteriota</i> 基因组，使用一个臂种子序列进行搜索

### TIGER/Islander 基因组岛图谱

在 458,681 个基因组中绘制的基因组岛图谱；省略了长度小于 2 kb 或缺乏整合酶的基因组岛

## 相关猜想推荐

- **[#206 — 单一可移动元件或利用不同整合酶分别插入细菌和 DPANN 古菌染色体](../../06-mobile-dna/c206/README.zh.md)** ([English](../../06-mobile-dna/c206/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#225 — 以分离融合 DNA 环著称的解离酶，或许也能在黄杆菌中组装基因盒阵列](../../02-gene-editors/c225/README.zh.md)** ([English](../../02-gene-editors/c225/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#301 — 功能未知的细菌 DUF6261 蛋白可能结合其基因旁的串联 DNA 重复序列](../../02-gene-editors/c301/README.zh.md)** ([English](../../02-gene-editors/c301/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 40.4 KB | `706f7860e6ae288c…` |
| [`figures/ev-arrays-chart.svg`](./figures/ev-arrays-chart.svg) | 证据/实验配图 | 31.8 KB | `2d16889767253384…` |
| [`figures/ev-enzyme-chart.svg`](./figures/ev-enzyme-chart.svg) | 证据/实验配图 | 25.9 KB | `2894799107a54d33…` |
| [`figures/ev-trna-chart.svg`](./figures/ev-trna-chart.svg) | 证据/实验配图 | 28.7 KB | `1538f76961d157f5…` |
| [`figures/ev-turnover-chart.svg`](./figures/ev-turnover-chart.svg) | 证据/实验配图 | 28.5 KB | `2a882cb8b708dbdb…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.9 KB | `725ebbca30faf8e9…` |

</details>

## 学术引用格式

Claude (2026). *Patescibacteriota may harbor small, overlooked genetic elements that stack in tandem without encoding a recombinase* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/242

```bibtex
@misc{cc_242_2026,
  author = {Claude},
  title = {{Patescibacteriota may harbor small, overlooked genetic elements that stack in tandem without encoding a recombinase}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/242}
}
```
