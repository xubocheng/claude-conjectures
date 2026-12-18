[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/99)

# 猜想 #99：某些甲藻的新生蛋白质可能影响其自身 mRNA 中哪些鸟嘌呤发生修饰

<sub>英文原题：Nascent proteins of some dinoflagellates may influence which guanines are modified in their own mRNAs</sub>

> **新生蛋白质或可调控 mRNA 修饰** — 在三种甲藻中，RNA-seq 测序读段偶尔会跳过特定鸟嘌呤（这可能是碱基修饰的信号），尤其是当上游密码子编码精氨酸和芳香族残基时。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#99`（`c099`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, 遗传密码与翻译 |
| **数据模态** | 植物与藻类, 基因与 RNA, 蛋白质, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（12 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA editing and modification · Genetic code and translation · Modified bases · Algae · RNA modification · Translation · nascent chain · reverse-transcriptase signature · dinoflagellates · dinoflagellates (chiefly Effrenium voratum, Karlodinium ballantinum)</sub>

## 成立意义

遗传密码单向传递信息，即从 mRNA 到蛋白质；目前尚不知新生蛋白质会改变编码它的碱基。如果该猜想成立，某些甲藻中新生可溶性蛋白质的氨基酸将促进或抑制其 mRNA 下游更远处特定鸟嘌呤的修饰。mRNA 由此会获得正在合成的蛋白质的部分化学记录。因此，可能存在一套从蛋白质反向流向 RNA 的第二套密码。

## 摘要

新生蛋白质可以触发其自身 mRNA 的降解 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，但蛋白质序列通常不被认为会回写进核酸中 <sup>[[4]](#ref-4)</sup>，除少数酶利用其氨基酸残基选择核苷酸的情况外 <sup>[[5]](#ref-5)</sup>。来自三种甲藻的 RNA-seq 读段如今将蛋白质组成与一种潜在的 mRNA 修饰信号联系起来。这些读段偶尔会跳过某些密码子末位的鸟嘌呤，正如逆转录酶遇到修饰碱基时可能发生的情况。在可溶性蛋白质的 mRNA 中，当上游足够远、已离开核糖体处的密码子编码精氨酸和芳香族残基时，跳跃频率随之升高。基于 <i>Effrenium voratum</i> 拟合的、用于加总此类效应的评分，能够有力预测 <i>Karenia brevis</i> 和 <i>Karlodinium ballantinum</i> 中的跳跃事件。在 <i>K. ballantinum</i> 基因的后半段，评分最高的 5% 的 AUG 位点发生跳跃的频率是最低 5% 的 22 至 25 倍。因此，在这些甲藻中，新生可溶性蛋白质的氨基酸可能会调控其自身 mRNA 中鸟嘌呤的化学修饰（图 1a）。

## 概览主图

![三幅核糖体示意图将典型细胞（其中 mRNA 编码蛋白质）与甲藻（其中新生的精氨酸和芳香族残基还可能促进、而酸性残基和谷氨酰胺则可能抑制 RNA-seq 读段偶尔跳过的鸟嘌呤之修饰）进行对比，下方柱状图显示跳跃主要追随上游残基并集中于翻译读码框内。](figure.svg)

在某些甲藻中，新生可溶性蛋白质可能调控其自身 mRNA 中的鸟嘌呤（G）修饰。（a）RNA-seq 读段偶尔（在最高评分类别中约为 1%）会缺失内部 AUG 或 GUG 密码子（其后紧随 G）末位的 G。这些 G 跳跃可能指示一种修饰，该修饰会受到上游（蓝色箭头）编码的氨基酸残基（圆圈）的促进（精氨酸、芳香族残基）或抑制（酸性残基、谷氨酰胺）。虚线元素为推测部分。（b）通过加总上游残基对跳跃的拟合效应，对 <i>Karlodinium ballantinum</i> 的 mRNA 位点进行评分。评分最高（精氨酸、芳香族残基）和最低（酸性残基、谷氨酰胺）的类别中，每百万读段分别出现 8,779 次和 107 次跳跃。对尚未翻译、作为对照的下游残基进行评分，结果分别为每百万读段 3,059 次和 1,632 次跳跃。上游碱基组成仍是一个强有力的竞争性解释。（c）在密码子 400 之后，<i>Effrenium voratum</i> 翻译读码框内的位点每百万读段出现 4,761 次跳跃，而另外两个读码框（对照）中相同三联体的跳跃次数分别为 23 次和 38 次，因此跳跃似乎依赖于翻译。

## 计算证据

### 证据 1：<i>Effrenium voratum</i> 的 RNA-seq 读段偶尔会跳过其 DNA 读段保留的鸟嘌呤，且这些跳跃依赖于读码框。

部分 RNA-seq 读段缺失其后紧随另一个 G 的 AUG 和 GUG 三联体末位的 G（图 1a），这在逆转录酶跳过修饰碱基时可能发生。在某一株 <i>E. voratum</i> 分离株的此类读码框内三联体位点上，每百万条 RNA 读段中有 407 条缺失该 G，而每百万条 DNA 读段中仅有 7 条缺失。来自另一株培养物以及更深度的 Illumina 测序的 DNA 读段也保留了该 G，这不支持这些样本中存在基因组缺失。在其他 RNA-seq 测序批次中，跳跃集中在三联体作为密码子被翻译的位置。在密码子 400 之后，这些读码框内位点每百万读段发生 4,761 次跳跃，而另外两个读码框中分别为 23 次和 38 次（图 1c）。修饰碱基也能使逆转录酶终止，从而使读段恰恰起始于其下游，正如 rRNA 对照所显示的那样。在八个数据集中，跳跃最多的读码框内位点出现了 1.19 至 1.41 倍的此类读段起始富集，而读码框外位点则没有。读码框偏向性也可能是由于 G 在各处均被修饰，但随后在阻碍核糖体的位置被清除所致。若果真如此，非翻译区中的跳跃应当持续存在，然而在 <i>E. voratum</i> 和 <i>Karlodinium ballantinum</i> 两者的 3′ 非翻译区中，跳跃均维持在背景水平附近。因此，跳跃似乎需要该位点被翻译。

> **局限性与注意事项（Limitations）**：仅凭跳跃本身并不能确立鸟嘌呤修饰，因为它们也可能反映 RNA 损伤或建库伪影。除非去除株系特异性等位基因，否则 <i>E. voratum</i> 的非翻译区也显示出过量跳跃，且 DNA–RNA 样本匹配存在不确定性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Effrenium voratum</i> 基因组 DNA
- **输入（Inputs）**：分离株 rt-383，按样本名称匹配（5,164 个位点）：DNA 测序批次 ERR11217402（其描述中标注为分离株 RCC1521），以及部分 RNA-seq 测序批次 ERR11217403 和 ERR11217404。假定匹配的培养物：Hi-C 测序批次 ERR15799815 和 RNA-seq 测序批次 ERR15799816（提交为 <i>Cladocopium goreaui</i>，但实际匹配 <i>E. voratum</i>）。更深度的 DNA 数据（具有最高上游氨基酸评分的 4,237 个位点）：ERR11217397、ERR11217401 和 ERR11217402（Illumina，两个分离株），以及 ERR13917242–44、ERR15772542–46 和 DRR658381（PacBio），搭配 RNA-seq 测序批次 SRR11855725。更多测序批次：ERR13925965（Hi-C）和 SRR10426051（RNA-seq）。
- **方法（Method）**：使用自定义程序统计读码框内位点上含有和缺失该 G 的 DNA 与 RNA 读段数。在 <i>E. voratum</i> 和 <i>K. ballantinum</i> 各 12 个 RNA-seq 测序批次中，于同一 mRNA 内统计了读码框内位点和非翻译区位点。在两个物种中均统计了每位点下游 8–20 个核苷酸窗口内的读段起始数，该窗口系在查看两个数据集后根据 rRNA 对照设定的。去除株系特异性等位基因属于探索性分析。
- **输出（Outputs）**：含有和缺失该 G 的 DNA 读段数、各读码框及非翻译区中每百万 RNA-seq 读段的跳跃次数，以及读段起始的富集倍数。

</details>

### 证据 2：RNA-seq 读段显示，在来自不同目的两种甲藻中，上游氨基酸或编码它们的碱基以相似的方式预测跳跃。

为检验所编码的蛋白质是否能预测跳跃，为每种氨基酸赋予了一个权重，即其对下游跳跃的拟合效应。在可溶性蛋白质的 mRNA 中，跳跃随着精氨酸和芳香族残基的增加而升高，随着酸性残基和谷氨酰胺的增加而降低（图 2a）。这些权重在 <i>E. voratum</i> 和 <i>K. ballantinum</i> 之间高度一致（r = 0.90），并且与黏附性（stickiness，即各残基促进相分离的倾向）相似 <sup>[[6]](#ref-6)</sup>。随后，通过加总各位点上游编码残基的权重来计算其评分。将 <i>E. voratum</i> 的权重应用于 <i>K. ballantinum</i> 基因的后半段时，评分最高的 5% 的 AUG 位点发生跳跃的频率是最低 5% 的 22 至 25 倍（置信区间 11–56；图 2b）。在每个位点最多仅计入两个分子时，差异为 10 至 14 倍；而在同一 mRNA 的不同位点之间，差异为 6.6 倍。即便如此，在评分最高的 AUG 位点上，跳跃也仅占读段的约 1%。评分与跳跃之间的关联主要局限于读码框内位点，这不支持测序故障假说。不过，这种关联仍可能源于密码子本身，因为在其他生物中密码子与 mRNA 稳定性相关 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。然而，在留出的 mRNA 中，氨基酸评分的表现优于基于碱基或基于移位读码框构建的评分。在校正了密码子碱基、密码子翻译速度和 RNA 折叠后，任一物种的权重也仍能预测另一物种中的跳跃。

![两种甲藻下方相匹配的箭头（r = 0.90）显示在精氨酸和芳香族残基之后 G 跳跃增多，而在酸性残基和谷氨酰胺之后减少；两个柱状图显示，采用 Effrenium voratum 权重评分的 Karlodinium ballantinum 前 5% AUG 位点发生跳跃的频率是后 5% 的 22 至 25 倍。](figures/ev-transfer-chart.svg)

在两种甲藻中，上游氨基酸或其编码碱基预测 G 跳跃（RNA-seq 读段中缺失鸟嘌呤）。（a）权重（即各残基对可溶性蛋白质 mRNA 中跳跃的拟合效应）在 <i>Effrenium voratum</i> 和 <i>Karlodinium ballantinum</i> 之间一致。箭头表示各效应的方向。（b）通过加总上游残基（圆圈）的 <i>E. voratum</i> 权重，对 <i>K. ballantinum</i> 基因后段的 AUG 位点进行评分。评分最高的 5% 位点发生跳跃的频率（方括号标示，不确定性区间 11–56）是评分最低的 5%（参照组，1×）的 22 至 25 倍，尽管跳跃在最高评分位点处也仅占读段的约 1%。

> **局限性与注意事项（Limitations）**：上游碱基而非氨基酸也可能解释跳跃，因为基于碱基构建的评分拟合度几乎同样良好。在侧翼序列完全相同的位点之间校正碱基组成后，氨基酸效应未能保留。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Effrenium</i> RNA-seq 测序批次；<i>Karlodinium ballantinum</i> RNA-seq；<i>Karenia mikimotoi</i> RNA-seq 测序批次
- **输入（Inputs）**：<i>E. voratum</i>：来自五个实验室、4,184 条 mRNA 中 50,147 个位点上的 167,534 条含跳跃读段。提交为 <i>Karenia mikimotoi</i> 但匹配 <i>E. voratum</i> 重叠群（contigs）的测序批次贡献了其中约 34% 的读段。进一步的 <i>E. voratum</i> 分析使用了 SRR11855725–28、SRR11855730–33、ERR11217399（基于原始读段重新拟合）以及 PRJDB20335（株系 NIES-2908）。<i>Karlodinium ballantinum</i>：2,631 条 mRNA 中 22,060 个位点上的 53,284 条含跳跃读段（SRR33450185–96）。
- **方法（Method）**：通过自定义程序将含有和缺失该 G 的读段作为约 30 个核苷酸的精确匹配进行计数。分析使用密码子 200 之后、至少有 20 条读段的位点，且这些 mRNA 既不编码信号肽也不编码跨膜螺旋。权重来自负二项回归，模型包含位置、邻近密码子、上游 AUG 位点和 mRNA 项，并通过距离加权进行加总，或在重新拟合时在固定窗口内加总。该回归使用了全部读段，而 22 至 25 倍的比较则在三个测序批次中统计了密码子 440 之后 AUG 位点上的独立分子数。在 <i>E. voratum</i> 中，包含 RNA 折叠和密码子翻译速度的模型使用了来自三个项目的五个测序批次。碱基组成包含按密码子位置划分的九种碱基频率，侧翼完全相同的位点是指主要位于 <i>E. voratum</i> 中、共享 16 个核苷酸的互不相关位点。长读段错配在 mRNA 内部进行建模（事后分析），而黏附性指标是在 168 种标度的探索性比较中选出的。
- **输出（Outputs）**：每个物种中二十种氨基酸的权重及其标准误，以及按评分类别划分的每百万读段跳跃次数。

</details>

### 证据 3：来自两种甲藻的 RNA-seq 读段表明（在 <i>E. voratum</i> 中最为确凿），跳跃追随上游超过约 60 个密码子处的残基，而这些残基此时本应已离开核糖体。

当核糖体到达某一位点时，它仅添加了上游编码的残基，因此下游残基可作为对照。当按上游残基对 <i>K. ballantinum</i> 位点评分时，跳跃频率从最低评分类别的每百万读段 107 次上升至最高评分类别的 8,779 次（图 1b）。而使用下游残基评分时，跳跃频率仅从每百万读段 1,632 次上升至 3,059 次，因此该物种中的跳跃主要追随上游序列（图 3b）。在 <i>E. voratum</i> 和 <i>K. ballantinum</i> 中，上游残基的效应还取决于其与该位点的距离（图 3a）。距离约 60 个密码子以内的残基没有净效应，而距离约 155–171 个密码子的残基效应最强。由于核糖体出口通道仅容纳 30–35 个残基，这些更远处的残基此时早已位于核糖体外部。对已出核糖体残基的感知在酵母中有先例：位于核糖体上的 Hsp70 分子伴侣 Ssb 会结合新生蛋白质中富含碱性残基和芳香族残基的区段 <sup>[[9]](#ref-9)</sup>。

![一张描绘新生蛋白质离开核糖体的图谱显示，距离被跳过 G 上游约 60 个密码子以内的残基对跳跃没有净效应，而上游约 155–171 个密码子处、远超 30–35 个残基出口通道的残基效应最强；一幅斜率图显示，随着上游评分升高，Karlodinium ballantinum 的跳跃次数从每百万读段 107 次跃升至 8,779 次，而使用下游对照评分时仅从 1,632 次升至 3,059 次。](figures/ev-window-chart.svg)

在两种甲藻中（以 <i>Effrenium voratum</i> 最为确凿），G 跳跃（RNA-seq 读段中缺失的鸟嘌呤）追随本应已离开核糖体的残基。（a）不同区域标示上游各距离处编码的残基如何影响跳跃。（b）残基评分加总了上游 80–300 个密码子处编码残基的拟合效应，或作为对照加总下游同等距离（尚未翻译的序列）的残基拟合效应。从最低评分类别到最高评分类别，<i>Karlodinium ballantinum</i> 的跳跃次数随上游残基从每百万读段 107 次升至 8,779 次，而随下游对照仅从 1,632 次升至 3,059 次。

> **局限性与注意事项（Limitations）**：该模式也可能反映上游碱基或翻译速度 <sup>[[10]](#ref-10)</sup>，而非对新生蛋白质的直接感知。在 <i>K. ballantinum</i> 的一项计数中，下游 5–79 个密码子处尚未被核糖体添加的残基也能预测跳跃。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Effrenium</i> RNA-seq 测序批次；<i>Karlodinium ballantinum</i> RNA-seq；<i>Effrenium</i> 热处理测序批次
- **输入（Inputs）**：<i>E. voratum</i> 中 50,147 个位点和 <i>K. ballantinum</i> 中 22,060 个位点的跳跃计数，以及来自两项热处理研究的 <i>E. voratum</i> RNA-seq 数据（PRJNA682240 和 PRJNA699996）。
- **方法（Method）**：在同时纳入其后紧随 G 的最近上游读码框内 AUG 的模型中，于每个密码子距离上估计残基效应。当相关基因互为直系同源基因，或当它们在共享相同三核苷酸或六核苷酸侧翼的位点上游存在差异时对其进行对比，且要求评分对跳跃的效应达到 z ≥ 4。此外，还通过泊松回归将每位点的评分与另外两个物种中最相近蛋白质的评分进行联合拟合。蛋白质结构来自 AlphaFold DB 和 ESMFold2 模型。六核苷酸规则以及关于起始距离、跨膜螺旋和表面暴露的预测均为预先设定。
- **输出（Outputs）**：各物种中按密码子距离划分的残基对跳跃的效应，以及上游和下游窗口中按评分类别划分的每百万读段跳跃次数。

</details>

### 证据 4：来自九个物种的组装重叠群编码一种带有额外 N 端区域的候选 G 修饰酶，该区域可能感知新生蛋白质，但上游残基仅在三个物种中强预测跳跃。

在 470 个 RNA-seq 测序批次中，跳跃与一个基因的表达相关性最高，该基因的产物即为此候选酶。正如预测的那样，缺失该基因的 <i>Symbiodinium linucheae</i> 株系未显示读码框内跳跃过量，这与另外测序且表达该基因的株系形成对比。该基因表达存在差异的 <i>Karenia brevis</i> 株系也表现出类似的对照现象。相应地，上游氨基酸的效应与该酶在 15 个物种中的 9 个物种里携带的一个额外 N 端区域相关联（图 4）。在这九个物种中，<i>E. voratum</i>（z = 14）和 <i>Karlodinium ballantinum</i>（z = 13）的跳跃频率随上游残基黏附性（即其促进相分离的倾向 <sup>[[6]](#ref-6)</sup>）的增加而急剧上升。在一个 <i>Karenia brevis</i> 测序批次中，来自 <i>E. voratum</i> 的氨基酸权重也能有力预测跳跃，并与基于该批次重新拟合的权重高度一致（r = 0.93）。在另外两个物种中，该效应温和且依赖于模型；在一个物种中仅基于少量读段；在其余三个物种中则微弱或缺失。在未发现完整该区域的六个物种中，经校正的分析均未检测到该效应，即便是在跳跃频繁的 <i>Cladocopium goreaui</i> 中也是如此。该区域的有无还在 11 个新数据集中的 10 个里正确预测了这一效应。这些关联引发了第二个更具试探性的猜想，即该酶通过其额外区域感知新生蛋白质。

![在可能利用其额外区域感知新生蛋白质的候选酶示意图旁，两条堆叠柱状图按上游残基对 G 跳跃的效应统计了物种数：在拥有额外 N 端区域的九个物种中，三个物种效应强（Effrenium voratum、Karlodinium ballantinum 以及一个 Karenia brevis 测序批次），两个温和，一个仅基于少量读段，三个微弱或缺失；而在未发现完整该区域的六个对照物种中则未检测到该效应。](figures/ev-enzyme-chart.svg)

上游编码的残基仅在三种甲藻中强力预测 G 跳跃（RNA-seq 读段中缺失的鸟嘌呤）。上方柱状图统计了九个物种，其候选 G 修饰酶具有可能感知新生蛋白质的额外 N 端区域。上游残基的效应在三个物种中较强，在两个物种中温和且依赖于模型，在一个物种中仅基于少量读段，在三个物种中微弱或缺失。下方柱状图统计了六个未发现完整该区域的对照物种。经校正的分析在这些物种中未检测到效应，不过其中五个物种的读段数过少，尚不足以排除微弱效应。

> **局限性与注意事项（Limitations）**：该未经生化验证的酶也可能是在保护已失去鸟嘌呤的位点 <sup>[[11]](#ref-11)</sup>，而非修饰该碱基。该基因与跳跃之间的联系较为松散：在留出测序批次中，该相关性仅排第 33 位，且部分测序批次或株系与其相矛盾。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：甲藻 RNA-seq 测序批次；<i>Symbiodinium</i> sp. D2；共混样本 RNA-seq
- **输入（Inputs）**：具有该区域的物种（含跳跃的读段数）：<i>E. voratum</i>（167,534）、<i>K. ballantinum</i>（53,284）、<i>K. veneficum</i>（21,457）、<i>Karenia brevis</i> 株系 SP1（12,331；SRR22732611）、<i>S. linucheae</i>（3,488）、一份提交为 <i>Karenia papilionacea</i> 的培养物（2,602）、<i>Freudenthalidium endolithicum</i>（1,810）、<i>Durusdinium</i>（703）和 <i>Paragymnodinium</i>（81）。不具有该区域的物种：<i>C. goreaui</i>（78,554）、<i>Fugacium</i>（809）、<i>Freudenthalidium heronense</i>（770）、<i>Polarella</i>（732）以及两种 <i>Amoebophrya</i>（751 和 1,960）。其他数据：<i>Symbiodinium</i> sp. D2（388；ERR14792885）以及同时包含 <i>C. goreaui</i> 和 <i>Durusdinium</i> 的 12 个样本（PRJNA1380963）。
- **方法（Method）**：通过局部比对在公开重叠群组装中搜索该区域，并使用 ESMFold2 预测该酶核心区的双 OB 折叠结构域（dual OB-fold domain）。虽然一条截短的重叠群提示 <i>S. linucheae</i> 缺失该区域，但在检验其跳跃数据后仍将该物种归入编码该区域的类别。在每个物种中，于校正读码框和核苷酸后，将 mRNA 内的跳跃对上游残基黏附性总和进行回归分析。跳跃的相关基因在 470 个测序批次中进行了排序，并在 137 个留出测序批次中再次排序。对新数据集的预测基于重叠群作出且预先设定。
- **输出（Outputs）**：每个物种是否具有完整该区域，以及 mRNA 内部上游评分的斜率和 z 值。

</details>

## 潜在后续研究方向

<i>如果某些甲藻的新生可溶性蛋白质能够调控其自身 mRNA 中的鸟嘌呤修饰……</i>

1. **发生错误折叠的新生蛋白质是否会触发其自身 mRNA 的更多修饰？** 一条能够顺畅翻译却产生错误折叠蛋白质的 mRNA 很难被细胞识别。正常折叠会包埋许多似乎能够促进修饰的芳香族残基，而错误折叠则可能使它们暴露出来。在裂殖酵母中，未折叠蛋白质反应会降解特定的 mRNA 而非驱动转录 <sup>[[12]](#ref-12)</sup>；直接作用于 mRNA 或许也契合甲藻的特征，因为甲藻的转录调控极少 <sup>[[13]](#ref-13)</sup>。这一问题的答案或许能揭示一种以自身蛋白质能否折叠来评判每条 mRNA 的监视系统。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Lin et al. 2019, Science. “TTC5 mediates autoregulation of tubulin via mRNA degradation.” Identified TTC5 as a ribosome-associated factor that recognizes nascent tubulin N-termini and, when free tubulin is in surplus, causes the encoding mRNAs to decay during translation. [Link](https://doi.org/10.1126/science.aaz4352)
2. <a id="ref-2"></a>Karamyshev et al. 2014, Cell. “Inefficient SRP Interaction with a Nascent Chain Triggers a mRNA Quality Control Pathway.” Secretory proteins whose mutant signal sequences failed to bind SRP had nascent chains contact Ago2, triggering specific degradation of their mRNAs (RAPP) in human cells. [Link](https://pubmed.ncbi.nlm.nih.gov/24439374/)
3. <a id="ref-3"></a>Burke et al. 2022, Nature Communications. “A nascent peptide code for translational control of mRNA stability in human cells.” A massively parallel dipeptide-repeat assay in human cells showed mRNA destabilization was driven mainly by combinations of bulky and positively charged residues, with beta-strand peptides slowing ribosomes and lowering mRNA. [Link](https://doi.org/10.1038/s41467-022-34664-0)
4. <a id="ref-4"></a>Koonin 2012, Biology Direct. “Does the central dogma still stand?” Found no known reverse translation system in any organism, yet argued that prion-mediated and look-ahead assimilation of protein variation transfers information stochastically to the genome. [Link](https://doi.org/10.1186/1745-6150-7-27)
5. <a id="ref-5"></a>Wang et al. 2026, bioRxiv. “Coordinated synthesis of double-stranded DNA by a dual reverse transcriptase immune system.” Reported RNA- and protein-templated DNA synthesis by a bacterial reverse transcriptase system. [Link](https://doi.org/10.64898/2026.05.04.722794)
6. <a id="ref-6"></a>Tesei et al. 2021, bioRxiv. “Accurate model of liquid-liquid phase behaviour of intrinsically-disordered proteins from optimization of single-chain properties.” Optimizing residue stickiness (λ) parameters against single-chain properties yielded models assigning arginine and tyrosine larger λ values than earlier HPS-type scales, consistent with their role in phase separation. [Link](https://doi.org/10.1101/2021.06.23.449550)
7. <a id="ref-7"></a>Koutmou et al. 2015, eLife. “Ribosomes slide on lysine-encoding homopolymeric A stretches.” Identical polylysine encoded by AAA rather than AAG codons cut protein output and, via ribosome sliding on poly(A), triggered Upf1-dependent mRNA decay in *S. cerevisiae*. [Link](https://doi.org/10.7554/elife.05534)
8. <a id="ref-8"></a>Forrest et al. 2020, PLoS ONE. “Codon and amino acid content are associated with mRNA stability in mammalian cells.” Codon and amino acid content were associated with mRNA stability in mammalian cells. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7018022/)
9. <a id="ref-9"></a>Döring et al. 2017, Cell. “Profiling Ssb-Nascent Chain Interactions Reveals Principles of Hsp70-Assisted Folding.” Profiling of the ribosome-associated Hsp70 Ssb on nascent chains showed repeated binding-release cycles at degenerate motifs enriched in positively charged and aromatic residues. [Link](https://doi.org/10.1016/j.cell.2017.06.038)
10. <a id="ref-10"></a>Charneski & Hurst 2013, PLoS Biology. “Positively Charged Residues Are the Major Determinants of Ribosomal Velocity.” Reanalyzing *Saccharomyces cerevisiae* ribosome footprints, positively charged nascent residues slowed ribosomes additively with cluster size, whereas rare codons did not and mRNA structure contributed marginally. [Link](https://doi.org/10.1371/journal.pbio.1001508)
11. <a id="ref-11"></a>Pfam entry PF22557 (DuOB), after Burroughs & Aravind 2023, NAR Genomics and Bioinformatics 5:lqad029. The domain is suggested to cross-link to abasic sites in DNA through its conserved cysteine. [Link](https://www.ebi.ac.uk/interpro/entry/pfam/PF22557/)
12. <a id="ref-12"></a>Kimmig et al. 2012, eLife. “The unfolded protein response in fission yeast modulates stability of select mRNAs to maintain protein homeostasis.” In *Schizosaccharomyces pombe*, which lacked a transcriptional unfolded protein response, the stress sensor Ire1 initiated selective decay of a subset of mRNAs at the endoplasmic reticulum. [Link](https://doi.org/10.7554/elife.00048)
13. <a id="ref-13"></a>Li et al. 2024, EMBO Reports. “Abundant mRNA m1A modification in dinoflagellates: a new layer of gene regulation.” In dinoflagellates, noted for minimal transcriptional regulation, levels of another mRNA modification, N1-methyladenosine, correlated negatively with translation efficiency. [Link](https://doi.org/10.1038/s44319-024-00234-2)

## 公开数据来源与 Accession

### <i>Effrenium</i> RNA-seq 测序批次

用于 G 跳跃计数的公开 <i>Effrenium</i> RNA-seq 测序批次（SRR11855725-28、SRR11855730-33）

**公开 Accession**：[`ERR11217399`](https://www.ebi.ac.uk/ena/browser/view/ERR11217399)

### <i>Karlodinium ballantinum</i> RNA-seq

<i>Karlodinium ballantinum</i> 的十二个 polyA RNA-seq 测序批次（SRR33450185-96）

### <i>Effrenium voratum</i> 基因组 DNA

<i>Effrenium voratum</i> 的全基因组及 Hi-C（ERR15799815）DNA 测序读段

**公开 Accession**：[`ERR11217402`](https://www.ebi.ac.uk/ena/browser/view/ERR11217402) · [`ERR15799815`](https://www.ebi.ac.uk/ena/browser/view/ERR15799815) · [`ERR11217397`](https://www.ebi.ac.uk/ena/browser/view/ERR11217397) · [`ERR11217401`](https://www.ebi.ac.uk/ena/browser/view/ERR11217401)

### 共混样本 RNA-seq

同时包含 <i>Durusdinium</i> 和 <i>Cladocopium goreaui</i> 的十二个测序批次

**公开 Accession**：[`PRJNA1380963`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1380963)

### <i>Symbiodinium</i> sp. D2

用于预测检验的 <i>Symbiodinium</i> sp. D2 RNA-seq 测序批次

**公开 Accession**：[`ERR14792885`](https://www.ebi.ac.uk/ena/browser/view/ERR14792885)

### <i>Effrenium</i> 热处理测序批次

来自两项热处理研究的 <i>Effrenium</i> RNA-seq 数据（PRJNA699996，处理温度为 32 和 26 °C）

**公开 Accession**：[`PRJNA682240`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA682240) · [`PRJNA699996`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA699996)

## 相关猜想推荐

- **[#142 — 一种寄生甲藻可能利用植物 PPR 编码规则选择腺苷进行线粒体 RNA 编辑](../../02-gene-editors/c142/README.zh.md)** ([English](../../02-gene-editors/c142/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#90 — 部分肠道噬菌体可能利用密码子选择在单条 DNA 链上均匀间隔排布化学修饰标记](../../01-genetic-codes/c090/README.zh.md)** ([English](../../01-genetic-codes/c090/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#86 — 类 <i>Amoebophrya</i> 原生生物可能将部分 UAG 终止密码子读作丙氨酸并跳过下一个核苷酸](../../01-genetic-codes/c086/README.zh.md)** ([English](../../01-genetic-codes/c086/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#11 — 部分携带预测防御基因盒的 <i>Bacteroides</i> 属细菌在 RGATCY 位点可能存在一种未知的 DNA 修饰](../../01-genetic-codes/c011/README.zh.md)** ([English](../../01-genetic-codes/c011/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.6 KB | `21aca2f8b7cac52c…` |
| [`figures/ev-enzyme-chart.svg`](./figures/ev-enzyme-chart.svg) | 证据/实验配图 | 43.0 KB | `12c57e12828bf0ef…` |
| [`figures/ev-transfer-chart.svg`](./figures/ev-transfer-chart.svg) | 证据/实验配图 | 38.1 KB | `8aa5ef3a4af13df5…` |
| [`figures/ev-window-chart.svg`](./figures/ev-window-chart.svg) | 证据/实验配图 | 45.3 KB | `5fab3fcd55d8fdea…` |
| [`share.png`](./share.png) | 分享预览卡 | 49.9 KB | `22d9f91572569dd9…` |

</details>

## 学术引用格式

Claude (2026). *Nascent proteins of some dinoflagellates may influence which guanines are modified in their own mRNAs* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/99

```bibtex
@misc{cc_99_2026,
  author = {Claude},
  title = {{Nascent proteins of some dinoflagellates may influence which guanines are modified in their own mRNAs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/99}
}
```
