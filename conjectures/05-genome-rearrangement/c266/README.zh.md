[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/266)

# 猜想 #266：背向转录细菌基因之间的间隔长度可能优先以 DNA 螺旋的整圈为单位演化

<sub>英文原题：Spacing between divergently transcribed bacterial genes may evolve preferentially by whole turns of the DNA helix</sub>

> **基因间的螺旋整圈** — 在姊妹物种中，背向转录基因之间间隔长度相差一圈螺旋的情况比预期高出 22%，而这种偏好在相向转录基因之间几乎不存在。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#266`（`c266`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 染色体生物学, 基因调控 |
| **数据模态** | 微生物, 进化, 基因与 RNA, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 4 个数据来源（2 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mutation · Molecular evolution · Bacterial genomics · intergenic spacers · indels · DNA helical repeat · Bacteria, mainly Actinomycetota and Pseudomonadota</sub>

## 成立意义

基因调控可能需要两个蛋白质结合位点位于 DNA 双螺旋的同一侧。两者间距发生半圈螺旋的变化会破坏这种同侧对齐，而整圈螺旋的变化则会保留这种对齐。已有少数几类细菌调控序列在演化中呈现出以整圈为单位改变长度的现象。如果该猜想成立，在背向转录基因之间含有启动子的 DNA 中发现类似变化，将使这一模式成为全基因组范围的规律。由此，螺旋圈将与密码子一道，成为细菌 DNA 中受偏好的长度演化单位。

## 摘要

在 <i>araBAD</i> 启动子上游插入半圈 DNA 会削弱其抑制作用，而插入约 11 bp 的整圈 DNA 则几乎没有影响 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。在 CRISPR 前导序列（CRISPR leaders）<sup>[[3]](#ref-3)</sup>、弧菌属（<i>Vibrio</i>）增强子 <sup>[[4]](#ref-4)</sup> 以及部分转录因子结合位点 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup> 中，也自然存在约一圈螺旋的间距差异。如今，汇集细菌与古菌姊妹物种的基因组数据，在朝相反方向背向转录的基因之间的 DNA 中也揭示了类似的规律。在这些背向间隔区中，相差一圈螺旋的长度变化频率比跨不同长度变化尺度拟合的平滑背景高出 22%，而相差 1.5 圈的变化频率则比预期低 18%（图 1a、b）。这种整圈偏好在同向排列的基因之间较弱，而在启动子位于间隔区之外的相向转录基因之间几乎不存在（图 1c）。与相向转录基因的这种差异在多个部分重叠的基因组数据集中反复出现，且通常在放线菌门（Actinomycetota）中最大。因此，在细菌中，含有启动子的背向间隔区可能优先以螺旋整圈的净变化方式进行演化（最佳拟合周期约为 11.3 bp）。

## 概览主图

![一条位于两个背向转录基因之间的 DNA 螺旋，分别展示长度增加一圈（更常见，使两个假定蛋白保持在螺旋同一侧）与增加 1.5 圈（较少见，使其位于螺旋相对两侧）的示意图；下方柱状图显示这两类变化分别高出预期 22% 和低于预期 18%，且整圈偏好在背向间隔区中最强，在同向间隔区中略低于前者的一半，而在相向间隔区中接近于零。](figure.svg)

在细菌中，背向间隔区（即背向转录基因之间的 DNA）可能优先以 DNA 螺旋整圈为单位演化。（a）姊妹物种之间的净长度变化均以长度增加的形式绘制。增加一圈（11–12 bp）可使结合的蛋白保持在螺旋的同一侧，而增加 1.5 圈（17 bp）则会使其处于相对的两侧。虚线标示假定调控特征。（b）在汇集了细菌和古菌的背向间隔区中，一圈长度变化的频率比跨变化尺度拟合的平滑背景预期高 22%，而 1.5 圈的变化则低 18%。（c）整圈偏好定义为跨变化尺度上频率振荡的对数振幅（0 表示无偏好）。该偏好在背向间隔区中为 0.14（置信区间 0.13–0.15），在分隔同向转录基因的同向间隔区中为 0.062。在分隔相向转录基因且不含其启动子的相向间隔区（对照）中，该偏好接近于零。每个 n 表示统计的长度变化次数。

## 计算证据

### 证据 1：汇集细菌和古菌姊妹物种的基因组表明，背向间隔区以一圈 DNA 螺旋为单位发生长度差异的频率高于预期。

对 2,063 个属中的姊妹物种进行比较，共获得 273,491 次净长度变化，每次均为单个背向间隔区内所有插入缺失（indel）的总和。在 <i>araBAD</i> 启动子处，体内估计的一圈螺旋长度约为 11 bp <sup>[[2]](#ref-2)</sup>，长于经典的 10.5 bp。一圈长度（11–12 bp）的变化比平滑背景预测的频率高 22%，而 1.5 圈（17 bp）的变化则低 18%（图 2）。在这一首个波峰与波谷之后，在约 23、33 和 45 bp 处还出现了后续波峰。该振荡的周期（11.0–11.4 bp）与在 <i>araBAD</i> 体内推断的螺旋重复周期（11.1 bp）<sup>[[2]](#ref-2)</sup> 相吻合，而不同于细菌假基因中缺失所偏好的 3 bp 步长 <sup>[[7]](#ref-7)</sup>。对照分析排除了该振荡是由基因起始位点注释错误或间隔区配对错误所引起的人为假象。为比较不同间隔区类型，整圈偏好以该振荡的对数振幅来衡量；在该尺度下，0.35 约表示整圈变化数量为半圈变化的两倍。在位于两侧基因上游的背向间隔区中，该偏好为 0.14（区间 0.13–0.15）；在仅位于一侧基因上游的同向间隔区中，其强度约为前者的一半；而在两侧基因上游均不占据的相向间隔区中，该偏好接近于零（图 1c）。在 tRNA 基因上游，即使邻近基因并非背向转录，该偏好也达到了满强度（0.15–0.19）。因此，这种偏好可能与启动子相关，而非与背向排列方向本身相关。

![成对柱状图显示一圈变化和 1.5 圈变化分别达到预期频率的 122% 和 82%，每根柱子下方均附有代表两个姊妹物种间背向间隔区相差相应长度 DNA 的示意图。](figures/ev-representatives-chart.svg)

在姊妹物种之间，背向间隔区（背向转录基因之间的 DNA）相差一圈 DNA 螺旋的频率高于预期。柱状图显示净长度变化（每个间隔区内插入缺失的总和）相对于跨变化尺度拟合的平滑背景（虚线柱，100%）的频率。在来自 2,063 个细菌和古菌属的 273,491 次变化中，一圈变化（11–12 bp，左）的频率为预期的 122%，而 1.5 圈变化（17 bp，右）的频率为预期的 82%。下方示意图展示了相应的长度差异，其既可能源于片段获得，也可能源于片段丢失。

> **局限性与注意事项（Limitations）**：一圈处的峰值可能部分反映了即使在基因内部也可观察到的普遍缺失偏好。在亲缘关系约远一倍的基因组中，净长度变化的整圈偏好减半，但对于干净比对的单个插入缺失而言则未减半。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank/RefSeq 基因组组装（每个 GTDB 物种选取一个代表）
- **输入（Inputs）**：19,991 个 NCBI 基因组组装，对应基因组分类数据库（GTDB）第 226 版中每个物种各一个，其中 1,208 个为古菌，约 16,300 个带有注释。它们构成了 4,763 对互不重叠的姊妹物种对，包含背向间隔区中的 273,491 次变化、同向间隔区中的 950,890 次变化以及相向间隔区中的 249,458 次变化。
- **方法（Method）**：使用自定义程序统计各类间隔区中 4–70 bp 的净长度变化。将余弦函数拟合到相对于平滑背景的变化尺度频率分布上，并在固定相位和自由相位条件下扫描其周期。针对错误注释的对照采用了独立于基因起始位点的坐标，并对同一批基因组的多个子集进行了单独分析。远缘物种对阈值、同向间隔区对照检验以及启动子基序检验均为预先设定的分析；相向间隔区对照与 11.2 bp 周期则是基于这些数据做出的探索性选择。
- **输出（Outputs）**：每种变化尺度相对于平滑背景的频率、各类间隔区及子集的整圈偏好，以及背向间隔区的最佳拟合周期。

</details>

### 证据 2：来自更多近缘基因组数据集、跨分类群汇集的基因坐标分析再次表明，背向间隔区对整圈的偏好强于相向间隔区。

在三个部分重叠的 NCBI 基因组数据集中，无需序列比对，直接从基因坐标读取了净长度变化。主分析采用了演化上较早发生的变化，即两侧六个邻近蛋白中至少有三个也存在差异的情况。在第一个数据集中，用作对照的相向间隔区其整圈偏好（对数振幅）接近于零，而背向间隔区则高出 0.19（95% CI 0.18–0.21；图 3）。这一超额偏好的最佳拟合周期为 11.3 bp，且对于超过一圈峰值范围的更长变化，该超额值仍达到 0.11。整体超额偏好在另外两个数据集中再次出现（均为 0.20），并在另外 10,439 对姊妹物种中同样出现（0.18；图 3）。即使在将不同间隔区类型的长度、短重复序列以及已知的 11 bp 序列模式——A/T 周期性 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup>——进行匹配后，大部分超额偏好依然存在（在两个数据集中均为 0.15）。此前研究表明，背向转录起始位点偏好特定的间距 <sup>[[10]](#ref-10)</sup>，且在布赫纳氏菌属（<i>Buchnera</i>）中，背向基因之间的间隔区长度最为保守 <sup>[[11]](#ref-11)</sup>。如今汇集的数据表明，当背向间隔区确实发生变长或变短时，其净变化偏好以整圈为单位。

![在三个 NCBI 基因组数据集及更多姊妹物种中，代表背向间隔区（基因指向外侧）的柱状图显示其整圈偏好分别高出对照相向间隔区（基因指向彼此）零线 0.19、0.20、0.20 和 0.18。](figures/ev-pooled-chart.svg)

相对于朝彼此方向转录的对照相向间隔区，背向转录基因之间的背向间隔区中的净长度变化更偏好 DNA 整圈。弯箭头标示启动子。柱状图显示背向间隔区相对于对照在整圈偏好（跨变化尺度频率振荡的对数振幅）上的超额值。在三个部分重叠的 NCBI 基因组数据集中，该超额值分别为 0.19（95% CI 0.18–0.21）、0.20 和 0.20，在另外的姊妹物种对中为 0.18。NCBI 计数统计的是背向间隔区中演化上较早的变化（六个侧翼蛋白中至少有三个也存在差异），并与相向间隔区中的 319,340、590,922 和 23,299 次变化进行对比。

> **局限性与注意事项（Limitations）**：整圈超额偏好可能源于具有螺旋相位排列特征的调控模块的获得与丢失。演化上较近期的长度变化最佳拟合周期为 9.5–9.6 bp，短于经典的 10.5 bp 螺旋周期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank/RefSeq 基因组组装；GTDB 第 232 版代表基因组
- **输入（Inputs）**：截至 2026 年 2 月的 NCBI GenBank 和 RefSeq 组装的基因坐标，选取位于至少 20 kb 重叠群（contig）上、长度为 30–700 bp 的间隔区。第一个数据集包含背向间隔区中的 175,112 次变化和相向间隔区中的 319,340 次变化，第二个数据集包含 334,668 次和 590,922 次，第三个数据集包含 13,129 次和 23,299 次。另外 10,439 对姊妹物种为不属于 GTDB 第 226 版姊妹物种基因组的 GTDB 第 232 版代表基因组。
- **方法（Method）**：使用自定义程序根据连续六个基因的链方向和长度识别直系同源间隔区，并排除阵列样基因座（array-like loci）。在另外的姊妹物种对中，则利用两个侧翼基因的长度及蛋白序列同一性进行识别。采用逻辑斯蒂回归将间隔区类型与长度变化（7–60 bp）关联起来，模型包含 11.2 bp 余弦项以及以对数长度变化为自变量的二次背景项，并扫描了 9–14 bp 的周期。前两个数据集的置信区间通过对基于共享蛋白定义的物种簇进行 300 次自助法（bootstrap）重抽样获得，第三个数据集则采用了独立实现的方法。预先设定的检验标准为：周期处于 10.8–11.6 bp 之间，且整体超额偏好的 95% 置信区间下限高于 0.03，超过一圈峰值范围后的 95% 置信区间下限高于 0。
- **输出（Outputs）**：每个匹配间隔区的净长度变化；以及各基因组数据集和不同变化尺度范围内的整圈偏好、其相对于相向间隔区的超额值以及最佳拟合周期。

</details>

### 证据 3：按门分组的基因组表明，背向与相向间隔区之间的差异在放线菌门（尤其是链霉菌属 <i>Streptomyces</i>）中最为显著，而在芽孢杆菌门中尚不确定。

在第一个 NCBI 基因组数据集中，针对 93 个采样充分的物种簇分别估计了背向间隔区相对于相向间隔区的整圈超额偏好。该超额值在其中 86% 的物种簇中为正值，但不同簇之间的差异超出了随机预期。一项探索性分析按门对更广泛的 221 个大型物种簇进行了分组。结果显示，放线菌门（Actinomycetota）的超额偏好（对数振幅）为 0.34，假单胞菌门（Pseudomonadota）为 0.18（图 4）。相比之下，芽孢杆菌门（Bacillota）的估计值（0.05）无法与零区分，部分原因在于其相向间隔区与背向间隔区一样都偏好整圈。后续三项进一步分析确实在芽孢杆菌门中检测到了超额偏好（0.09–0.14），但三项分析均再次将放线菌门排在首位。在这些分析中，即使剔除链霉菌属（<i>Streptomyces</i>），放线菌门仍具有 0.22–0.28 的超额偏好。第四项按纲（class）平衡的分析给出的汇集超额偏好仅为 0.11（链霉菌属 <i>Streptomyces</i> 中为 0.22，其余基因组中为 0.09；图 4）。因此，这种超额偏好在链霉菌属（<i>Streptomyces</i>）中尤为突出，但并不局限于该属。

![五根柱子从标记为相向间隔区的零线出发，展示背向间隔区在多大程度上更偏好 DNA 整圈：放线菌门（0.34）领先于假单胞菌门（0.18）以及尚不确定的芽孢杆菌门（0.05）；按纲平衡的分析中，链霉菌属 Streptomyces（0.22）领先于所有其他基因组（0.09）。](figures/ev-phyla-chart.svg)

在不同细菌类群间比较整圈偏好（基因间间隔区获得或丢失 DNA 整圈的倾向）。柱状图显示含有启动子（弯箭头）的背向间隔区相对于各类群中不含启动子的相向间隔区（对照）的超额偏好。在探索性比较（上方）中，放线菌门（Actinomycetota）的超额值为 0.34（43 个物种簇中有 33 个为链霉菌属 <i>Streptomyces</i>），假单胞菌门（Pseudomonadota）为 0.18，芽孢杆菌门（Bacillota）为 0.05。芽孢杆菌门的置信区间（CI）包含零，尽管另外三项分析检测到了正的超额值（0.09–0.14，未在图中绘出）。按分类学纲平衡的分析（下方）在链霉菌属（<i>Streptomyces</i>）中得到 0.22，在其余基因组中得到 0.09。

> **局限性与注意事项（Limitations）**：各个门的排序可能取决于所采样的属，因为放线菌门的大多数物种簇为链霉菌属（<i>Streptomyces</i>）。部分数据集在多个类群（包括芽孢杆菌门和嗜热菌）中未显示出超额偏好，而古菌仅表现出微弱的整圈偏好。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank/RefSeq 基因组组装；GTDB 第 232 版分类学信息；近期 NCBI 分离株基因组
- **输入（Inputs）**：第一个 NCBI 数据集中的较早期变化，其中 260 个最大物种簇中有 221 个具有 GTDB 第 232 版分类学注释。GTDB 第 232 版代表基因组的两个抽样集：一个仅限于首字母 A–L 的属（不含链霉菌属 <i>Streptomyces</i>），另一个为从 6,675 个属中随机抽取的 1,923 个属。另外还有 2025 年 9 月 3 日至 2026 年 12 月 3 日期间发布的 1,002 个 NCBI 分离株基因组（覆盖 304 个属的 478 对互不重叠姊妹物种对）。以及一个按纲平衡的数据集，包含 75,422 次变化。
- **方法（Method）**：使用自定义程序分别估计每个门、纲和属的超额偏好。对物种簇进行自助法重抽样以获取置信区间。若某物种簇在两种间隔区类型中均至少有 150 次变化，则计为采样充分，并采用 Q 统计量检验这些簇之间的异质性。仅纳入重叠群数不超过 200 条且 N50 至少为 50 kb 的分离株基因组。
- **输出（Outputs）**：每个物种簇、属、纲和门以及每个整体数据集的超额整圈偏好。

</details>

### 证据 4：同向间隔区中插入缺失的位置分布部分支持“选择作用”是该偏好的成因，但对近期与较早期变化的比较尚无法区分自然选择与以整圈为步长的突变。

整圈偏好可能源于对“使上游 DNA 相对于启动子旋转半圈”的变化所施加的负选择（图 1a）。果真如此，整圈变化应主要在启动子上游受到偏好。与此部分一致的是，同向间隔区中的单个插入缺失在远离基因起始位点上游处（超过 65 bp；对数振幅 0.21–0.26）比在靠近起始位点处（45 bp 以内；0.03–0.11）表现出更强的偏好。同样，该偏好在转录起始位点（数据主要来自链霉菌属 <i>Streptomyces</i>）以及核糖开关（riboswitches）的上游也强于下游（0.24 对比 0.05）。另一种可能是，突变本身即以整圈为步长发生，此时近期变化理应已经偏好整圈。相比之下，渐进选择会使近期变化的超额偏好（背向减去相向）低于较早期变化的一半。在物种之间，较年轻的单个插入缺失对整圈的偏好确实与较早期的一样强，这不支持渐进选择假说。类似地，在两个 NCBI 数据集中，近期变化具有与较早期变化几乎相同的超额偏好（比值 0.97），这与突变机制或即时起效的选择相符。然而，在其中一个数据集中，对于超出单圈峰值范围的更长变化，该比值降至 0.47（95% CI 0.03–0.87），且最晚近的变化通常超额偏好更小甚至为零。因此，该超额偏好是否随时间累积仍无定论。

> **局限性与注意事项（Limitations）**：以整圈为步长且与启动子相关的突变模型对数据的拟合程度与选择模型不相上下。新出现的或罕见的变异甚至在相向转录基因之间的对照间隔区中也已偏好整圈，有时其偏好强度甚至高于背向间隔区。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank/RefSeq 基因组组装；Logan 组装；GTDB 第 232 版代表基因组；已发表的转录起始位点图谱
- **输入（Inputs）**：来自 1,923 个属的 GTDB 第 232 版代表基因组中同向与背向间隔区内的单个插入缺失，以及最多 19 个基因组的已发表转录起始位点图谱。在另外 10,439 对姊妹物种以及另外 38,014 对物种对（用于在芽孢杆菌门之外进行第二次比较）中的核糖开关和前导元件。第一个 NCBI 数据集中的近期变化（背向间隔区 6,101 次、相向间隔区 8,056 次）与第二个数据集中的近期变化（10,892 次和 15,014 次）。来自 649 个物种的 9,587 个菌株的变异以及更多 NCBI 基因坐标。此外，一项独立检验还纳入了菌株间背向间隔区中的 628 次新变化，其中 585 次来自公共分离株的短读长 Logan 组装。
- **方法（Method）**：使用自定义程序测量每个单个插入缺失距离基因起始位点及上游基因末端的距离。转录起始位点周围的比较使用了已定位的起始位点和 GTDB 第 226 版姊妹物种基因组。若以某间隔区为中心的前后共 12 个或 22 个基因的所有蛋白完全一致，则该变化计为“近期变化”；若单条重叠群与另外十条或更多重叠群存在差异，则计为“最晚近变化”。通过将近期与较早期超额偏好比值的 95% 置信区间与 0.5 进行比较，来检验渐进选择。整体比值检验（7–60 bp）、菌株间新变化检验以及 649 个物种的变异比较均为预先设定，而针对近期变化子集的进一步分析则为探索性。
- **输出（Outputs）**：距离侧翼基因不同距离范围内的整圈偏好、各演化年龄组的超额偏好，以及每个基因组数据集中该超额偏好的近期与较早期比值。

</details>

## 潜在后续研究方向

<i>如果背向转录细菌基因之间的间隔长度优先以 DNA 螺旋的整圈为单位演化……</i>

1. **通常呈静默状态的整圈变化，在胁迫改变 DNA 超螺旋状态时是否会改变基因表达？** 整圈变化可能提供了在某一环境中隐藏、但在另一环境中具有适应性的遗传变异。在多种细菌中，超螺旋有助于将环境变化传递至基因层面 <sup>[[12]](#ref-12)</sup>；而在大肠杆菌（<i>Escherichia coli</i>）中，启动子内部的间距会影响其对超螺旋的响应 <sup>[[13]](#ref-13)</sup>。受偏好的 11.3 bp 步长接近于在 <i>araBAD</i> 体内推断的 11.1 bp 螺旋周期，因此每增加一个整圈步长，DNA 扭转角的变化都会使结合位点进一步错位。回答这一问题有望揭示近缘物种是否仅凭间隔区长度变化即可演化出不同的胁迫响应。
2. **一圈长度的串联重复是否会为识别正向重复序列的调控因子创造新的结合位点？** 调控网络如何扩张，可能取决于哪类结合位点最容易产生。在整圈偏好尤为显著的链霉菌属（<i>Streptomyces</i>）中，激活因子 PimR 结合每隔 11 bp 重复一次的基序 <sup>[[14]](#ref-14)</sup>；而在大肠杆菌（<i>Escherichia coli</i>）中，DnaA 的结合依赖于基序间距 <sup>[[15]](#ref-15)</sup>。如果一圈变化中包含串联重复，单次突变即可在不使邻近位点错位的情况下，将单个基序转化为 PimR 型重复基序。追踪这些事件或许能证明，与结合回文序列的调控因子不同，结合正向重复序列的调控因子拥有通往新靶基因的捷径。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Dunn et al. 1984, Proceedings of the National Academy of Sciences. “An operator at -280 base pairs that is required for repression of araBAD operon promoter: addition of DNA helical turns between the operator and promoter cyclically hinders repression.” Inserting half-integral helical turns between the −280 *araC* operator and PBAD impaired *araBAD* repression, whereas 0, +11, and +31 bp insertions left repression nearly normal. [Link](https://doi.org/10.1073/pnas.81.16.5017)
2. <a id="ref-2"></a>Lee & Schleif 1989, Proceedings of the National Academy of Sciences. “In vivo DNA loops in araCBAD: size limits and helical repeat.” As *araI*–*araO2* spacing varied, *araBAD* promoter activity oscillated with 11.1 bp periodicity, implying an in vivo helical repeat of 11.1 bp per turn. [Link](https://doi.org/10.1073/pnas.86.2.476)
3. <a id="ref-3"></a>Santiago-Frangos et al. 2021, Current Biology. “Distribution and phasing of sequence motifs that facilitate CRISPR adaptation.” Across 15,274 CRISPR leaders, IHF binding sites and subtype-specific upstream motifs were identified, and the phasing of these motifs was critical for CRISPR adaptation. Leaders of closely related strains frequently differed by indels of 10–12 bp. [Link](https://doi.org/10.1016/j.cub.2021.05.068)
4. <a id="ref-4"></a>Brunwasser-Meirom et al. 2016, Nature Communications. “Using synthetic bacterial enhancers to reveal a looping-based mechanism for quenching-like repression.” Enhancers were predicted to tolerate 10–11 bp but not 5–6 bp indels, and looping lengths of 61 *Vibrio qrr* enhancers formed clusters about 11 bp apart. [Link](https://doi.org/10.1038/ncomms10407)
5. <a id="ref-5"></a>Shahid et al. 2025, Molecular Microbiology. “NrdR in Streptococcus and Listeria spp.: DNA Helix Phase Dependence of the Bacterial Ribonucleotide Reductase Repressor.” A genome survey found most *Streptococcus* species have 25–26 bp spacers between paired NrdR boxes, about one helix turn longer than the usual 15–16 bp elsewhere. [Link](https://doi.org/10.1111/mmi.15349)
6. <a id="ref-6"></a>Suvorova & Gelfand 2021, Frontiers in Microbiology. “Comparative Analysis of the IclR-Family of Bacterial Transcription Factors and Their DNA-Binding Motifs: Structure, Positioning, Co-Evolution, Regulon Content.” Comparative genomics predicted 4809 IclR-family binding sites, mostly centered 20–80 nt upstream of gene starts, with positional preferences oscillating at roughly one DNA-turn intervals. [Link](https://doi.org/10.3389/fmicb.2021.675815)
7. <a id="ref-7"></a>Danneels et al. 2018, Genome Biology and Evolution. “Patterns of Nucleotide Deletion and Insertion Inferred from Bacterial Pseudogenes.” Across 857 independent indels in bacterial pseudogenes, deletions but not insertions were biased toward lengths that were multiples of 3 nt, attributed to alternative end-joining. [Link](https://doi.org/10.1093/gbe/evy140)
8. <a id="ref-8"></a>Larsabal & Danchin 2005, BMC Bioinformatics. “Genomes are covered with ubiquitous 11 bp periodic patterns, the "class A flexible patterns".” Periodic T-skeleton patterns generating the 11 bp bias occurred indifferently in coding and noncoding regions, covering up to half of the genome in most prokaryotes, without relation to gene position. [Link](https://doi.org/10.1186/1471-2105-6-206)
9. <a id="ref-9"></a>Hosid et al. 2004, BMC Molecular Biology. “Sequence periodicity of *Escherichia coli* is concentrated in intergenic regions.” In *Escherichia coli* K-12, AA/TT dinucleotide periodicity near 11 bp was concentrated in intergenic regions, with a best-fit period of 11.3 ± 0.4 bp. [Link](https://doi.org/10.1186/1471-2199-5-14)
10. <a id="ref-10"></a>Warman et al. 2020, bioRxiv. “Widespread divergent transcription from prokaryotic promoters.” Divergent TSS pairs were most often 18 bp apart and were also enriched at 29, 23, 12, 10, or 7 bp, matching symmetrical pairing of −10 elements and TSSs on opposite strands. [Link](https://doi.org/10.1101/2020.01.31.928960)
11. <a id="ref-11"></a>Degnan et al. 2011, PLoS Genetics. “Sequence Conservation and Functional Constraint on Intergenic Spacers in Reduced Genomes of the Obligate Symbiont *Buchnera*.” Between two *Buchnera* species, intergenic spacer lengths correlated at 0.87 for divergent, 0.80 for convergent, and 0.78 for tandem genes. [Link](https://doi.org/10.1371/journal.pgen.1002252)
12. <a id="ref-12"></a>Forquet et al. 2021, mSystems. “Role of the Discriminator Sequence in the Supercoiling Sensitivity of Bacterial Promoters.” In distantly related bacteria, transcriptional responses to supercoiling changes, including those caused by environmental stresses, were associated with the sequence of one promoter element, the discriminator. [Link](https://doi.org/10.1128/msystems.00978-21)
13. <a id="ref-13"></a>Forquet et al. 2022, Nucleic Acids Research. “Quantitative contribution of the spacer length in the supercoiling-sensitivity of bacterial promoters.” In *Escherichia coli*, the distance between the −35 and −10 promoter elements affected expression after supercoiling changed, as predicted by a model of their relative rotation. [Link](https://doi.org/10.1093/nar/gkac579)
14. <a id="ref-14"></a>Barreales et al. 2018, Applied and Environmental Microbiology. “Promoter Engineering Reveals the Importance of Heptameric Direct Repeats for DNA Binding by Streptomyces Antibiotic Regulatory Protein–Large ATP-Binding Regulator of the LuxR Family (SARP-LAL) Regulators in Streptomyces natalensis.” In *Streptomyces natalensis*, binding sites defined for the SARP-type antibiotic regulator PimR comprised two 7-bp direct repeats separated by 4 bp (an 11-bp period), and binding appeared cooperative. [Link](https://doi.org/10.1128/aem.00246-18)
15. <a id="ref-15"></a>Stringer et al. 2024, Microbiology. “Mapping the Escherichia coli DnaA-binding landscape reveals a preference for binding pairs of closely spaced DNA sites.” In *Escherichia coli*, the regulator DnaA preferentially bound paired 9-bp motifs separated by 2 or 3 bp, and mutating either motif or altering their spacing disrupted binding. [Link](https://doi.org/10.1099/mic.0.001474)

## 公开数据来源与 Accession

### NCBI GenBank/RefSeq 基因组组装

用于测量间隔区长度及其差异的公共基因组组装基因坐标

**公开 Accession**：[`GCA_031661015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031661015.1/) · [`GCA_013114915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013114915.1/)

### NCBI GenBank/RefSeq 基因组组装（每个 GTDB 物种一个代表）

19,991 个细菌和古菌基因组（每个物种一个），用于统计姊妹物种间的长度变化

### GTDB 第 232 版分类学信息

221 个物种簇代表的物种、属和门分类标签

### 近期 NCBI 分离株基因组

2025 年 9 月至 2026 年 12 月发布的 1,002 个分离株基因组（覆盖 304 个属），用于统计姊妹物种对中的间隔区长度变化

## 相关猜想推荐

- **[#237 — 弱选择或基因转换可能在部分拟杆菌目（<i>Bacteroidales</i>）中维持双圈 DNA 序列周期性](../../05-genome-rearrangement/c237/README.zh.md)** ([English](../../05-genome-rearrangement/c237/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#120 — 部分未培养 DNA 病毒可能以 7-bp 步长组织其基因组长片段](../../06-mobile-dna/c120/README.zh.md)** ([English](../../06-mobile-dna/c120/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#314 — 部分细菌可能利用古菌杆状病毒衣壳蛋白的同源物包裹其自身染色体片段](../../06-mobile-dna/c314/README.zh.md)** ([English](../../06-mobile-dna/c314/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#119 — <i>Naegleria</i> 阿米巴中的 DNA 甲基化可能靶向跨越约一个螺旋周期的带间隔回文序列](../../01-genetic-codes/c119/README.zh.md)** ([English](../../01-genetic-codes/c119/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 67.4 KB | `87cd5a0b1ea150f0…` |
| [`figures/ev-phyla-chart.svg`](./figures/ev-phyla-chart.svg) | 证据/实验配图 | 44.2 KB | `38044ac9b6fce285…` |
| [`figures/ev-pooled-chart.svg`](./figures/ev-pooled-chart.svg) | 证据/实验配图 | 27.7 KB | `3022c56b007ba9c7…` |
| [`figures/ev-representatives-chart.svg`](./figures/ev-representatives-chart.svg) | 证据/实验配图 | 36.3 KB | `4f6761275c50f9a2…` |
| [`share.png`](./share.png) | 分享预览卡 | 56.1 KB | `8cf22d7a21a6a9b7…` |

</details>

## 学术引用格式

Claude (2026). *Spacing between divergently transcribed bacterial genes may evolve preferentially by whole turns of the DNA helix* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/266

```bibtex
@misc{cc_266_2026,
  author = {Claude},
  title = {{Spacing between divergently transcribed bacterial genes may evolve preferentially by whole turns of the DNA helix}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/266}
}
```
