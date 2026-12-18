[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/84)

# 猜想 #84：数百种螺旋重复蛋白可能各自指定泥炭原生生物线粒体 RNA 中的一处 T-to-G 改变

<sub>英文原题：Hundreds of helical-repeat proteins may each specify one T-to-G change in a peat protist’s mitochondrial RNA</sub>

> **重复蛋白与 RNA–DNA 差异** — 一种泥炭原生生物的线粒体 RNA 在 DNA 为 T 的 636 个位点处显示为 G，而其核基因组编码了数量大致相当的螺旋重复蛋白。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#84`（`c084`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, DNA/RNA 结合, 细胞器与共生 |
| **数据模态** | 微生物, 蛋白质, 基因与 RNA, DNA 测序读段, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（33 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · RNA editing and modification · DNA-binding and RNA-binding proteins · Repeat proteins · Mitochondria · Protists · RNA biology · Protist genomics · helical-repeat proteins · mitochondrial RNA-DNA differences · protein-nucleic acid recognition code · one uncultured cercozoan peat protist (unnamed)</sub>

## 成立意义

在植物线粒体中，RNA 编辑会导致转录本在特定位点上与其编码基因存在差异。这些位点由五肽重复（pentatricopeptide repeat, PPR）蛋白选择，其螺旋重复序列通过氨基酸密码识别邻近核苷酸。如果该猜想成立，一种来自泥炭的原生生物就会利用另一类螺旋重复序列来选择线粒体 DNA 中为 T、而在 RNA 中呈现为 G 的位点。这一系统将丰富目前已发现的少数蛋白质读取核酸的密码体系。这数百处 T-to-G 差异本身也属于一种罕见类型，因为已知的 RNA 编辑仅在极少数情况下才会将 U 转化为 G <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>。

## 摘要

PPR 编辑因子可识别距被编辑碱基固定距离处的一段序列 <sup>[[4]](#ref-4)</sup>，且部分因子仅服务于一两个位点 <sup>[[5]](#ref-5)</sup>（图 1a）。此前也有研究提出，原生生物 <i>Diplonema</i> 中的编辑位点由螺旋重复蛋白选择 <sup>[[6]](#ref-6)</sup>。如今，在一种来自泥炭的未培养丝足虫（cercozoan）原生生物中，测序读段揭示了 636 个线粒体位点——其 DNA 为 T，而 RNA 显示为 G，且其核基因组似乎编码了数量大致相当的螺旋重复蛋白。在一条将氨基酸与核苷酸关联起来的拟合密码规则下，其中许多蛋白与距位点固定距离处的序列呈松散匹配。即便是未参与拟合的留出（held-out）蛋白家族，也匹配了 193 个不同位点，而以其他 T 作为诱饵（decoy）位点时至多仅匹配 35 个位点（图 1b）。自然选择似乎还在三个近缘物种中保留了这些匹配序列。因此，这数百种蛋白可能各自通过识别邻近序列来指导一处 T-to-G 改变，正如 PPR 因子指导 RNA 编辑一样（图 1a）。

## 概览主图

![图中展示了一种植物 PPR 蛋白选择将被编辑为 U 的 C 位点，其旁为一种泥炭原生生物约 600 种螺旋重复蛋白中的三种，每种蛋白各自契合其邻近 636 个 DNA 为 T 而 RNA 为 G 的位点之一的虚线靶标序列；下方柱状图显示，在真实位点上的匹配数多于两种对照，且会削弱匹配的同义替换数低于随机预期。](figure.svg)

数百种螺旋重复蛋白可能各自指定一个 T-to-G 位点，即泥炭原生生物的线粒体 DNA 为 T 而其 RNA 显示为 G 的位置。（a）植物五肽重复（PPR）蛋白通过识别邻近靶标序列来选择编辑位点。由核基因推断出的每种原生生物蛋白也会以类似方式识别其位点下游 5 个核苷酸（nt）处 DNA 或 RNA 中的预测靶标序列。这些蛋白究竟作用于 DNA 还是 RNA 尚不明确。虚线标记拟议的元件。（b）在将氨基酸与核苷酸关联起来的拟合密码下，352 个未参与拟合的留出蛋白家族匹配了 193 个真实位点，而诱饵位点（其他 T）至多仅匹配 35 个。将螺旋重排后的随机置换（shuffled）蛋白至多仅匹配 43 个真实位点。其他多项检验结果较弱或未通过。（c）将可能的同义替换按其对蛋白–靶标匹配度的预测影响分为三等分。三个近缘物种在最有利的三分之一区间内携带 119 个替换，中间三分之一为 83 个，最不利的三分之一为 49 个（箭头所示，少于随机预期），而仅凭随机概率在各区间应呈现相近的计数（虚线）。

## 计算证据

### 证据 1：泥炭宏基因组与宏转录组揭示了一种未培养的原生生物，其线粒体 RNA 在 DNA 为 T 的数百个位点处显示为 G。

将 RNA 读段与线粒体基因组比对后，鉴定出 636 个此类 T-to-G 位点，而发生反向改变的位点仅有 1 个。一个近缘谱系也表现出同样的偏好性，在其 387 处 RNA–DNA 差异中，T-to-G 改变占了 386 处。为检验该原生生物是否存在另一种直接编码 G 的基因组形式，研究人员检查了跨越多个位点的 DNA 和 RNA 片段是否在连续三个相邻位点处均表现为 G。这一模式出现在几乎所有 RNA 片段中（22,399 条中的 22,246 条），而在与基因组高度匹配的 11,492 条 DNA 片段中则一条也未出现；这一反差不支持存在携带相邻 G 的第二种 DNA 形式。RNA 中的 G 也可能源于 RNA 编辑——该现象存在于其他原生生物中 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>，且偶可将 U 转化为 G <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>——或者源于模板链上受损或经修饰的 A 的转录。Nanopore DNA 测序对此类异常碱基十分敏感，且其在该位点处模板链上的碱基误判率（来自 10 个分子的 170 次碱基判读中误判 73 次）远高于编码链（436 次碱基判读中误判 2 次）。这种链不对称性在第二次测序运行中再次出现，与存在 DNA 修饰的特征一致。

> **局限性与注意事项（Limitations）**：这些 RNA–DNA 差异也可能反映了技术误差、线粒体 DNA 的核拷贝，或共存的不同株系。RNA 其他位置的稀有 G 位点并不遵循这些蛋白的识别密码，提示可能另有其他因子（或许由 RNA 引导）负责产生这些 T-to-G 改变。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；泥炭宏转录组测序数据；Nanopore 长读段
- **输入（Inputs）**：Sequence Read Archive 数据，主要来自泥炭、土壤与苔藓，包含 34 个泥炭 DNA 测序运行和 49 个 RNA 测序运行（片段检验使用 58 个）；以及来自其他样本的 Nanopore 读段。
- **方法（Method）**：利用 DNA 测序数据组装出全长 25,586 个核苷酸的线粒体基因组，并使用自定义程序在 RNA 测序数据中检出差异位点，以反向改变作为对照。若 DNA 与 RNA 片段跨越至少三个位点，且每条比对读段与基因组的序列一致性至少达到 97%（将 T 位点处的 G 计为一致），则纳入片段检验；该阈值过滤掉了主要来自保守 rRNA 基因的分化读段。将模板链上的 Nanopore 误判率与编码链及 1.4% 的背景误判率进行比较。T7 聚合酶（T7 polymerase）检验及稀有 G 位点检验均为预先设定，而 97% 一致性阈值属于探索性分析。
- **输出（Outputs）**：DNA 与 RNA 中每个位点的碱基计数、各链上的 Nanopore 误判数，以及稀有 G 与识别密码之间的一致性。

</details>

### 证据 2：宏基因组组装表明该原生生物编码数百种螺旋重复蛋白，且拟合密码使其中许多蛋白与 T-to-G 位点旁的靶标序列呈松散匹配。

据估计约有 600 个核基因编码附带螺旋重复序列的预测酶结构域。如果这些重复序列负责选择 T-to-G 位点，其氨基酸应能预测每位点邻近的核苷酸。一条按每个螺旋圈约对应一个核苷酸拟合的密码正确预测了其中 54–55% 的核苷酸，而始终猜测为 T 的正确率为 42%。尽管该密码较为松散，仍有三项结果将这些蛋白与位点联系起来。第一，在未参与拟合的 121 个留出蛋白中，有 27 个匹配到了某一位点——即它们在线粒体基因组中得分最高的靶标恰好起始于该位点下游 5 个核苷酸处（图 2a）；而将其螺旋打乱重排后，匹配数量仅为原来的约三分之一（图 2b）。第二，蛋白匹配的真实位点远多于诱饵位点（其他 T）。当将完整拟合流程同时应用于两者时，留出蛋白家族匹配了 193 个不同的真实位点，而在 20 份诱饵位点列表中的任意一份上至多仅匹配 35 个位点；使用螺旋打乱后的蛋白时，这些家族仅匹配 36–43 个真实位点。第三，当评分限定于 T-to-G 位点时，不同基因倾向于拟合不同位点。合并近乎相同的基因后，重新拟合的密码将 398 个基因分配至各位点，其中仅有 27 对基因共享同一位点，而随机分配下的预期为 124 对。观测到的分布与约“一位点一蛋白”的模式相一致。

![示意图从一种泥炭原生生物的约 600 种螺旋重复蛋白出发，经由拟合密码指向距 T-to-G 位点 5 个核苷酸处的预测靶标；柱状图显示 121 个留出蛋白中有 27 个匹配位点，而螺旋打乱对照为 8.9 个，随机预期为 3.8 个。](figures/ev-match-chart.svg)

一种泥炭原生生物的螺旋重复蛋白与线粒体 T-to-G 位点（DNA 为 T 而 RNA 显示为 G）呈松散匹配。（a）拟合密码根据每个蛋白的氨基酸预测靶标核苷酸。当某蛋白在线粒体基因组中得分最高的靶标起始于一位点下游 5 个核苷酸（nt）处时，即判定为匹配。（b）在一项探索性检验中，121 个未参与拟合的留出蛋白中有 27 个匹配位点，而相同蛋白在内部螺旋重排（shuffled helices）后仅为 8.9 个，随机预期为 3.8 个。然而，仅靠拟合本身也可能产生匹配。

> **局限性与注意事项（Limitations）**：仅凭拟合过程就可能通过将多个蛋白聚挤到同一批位点上而产生匹配。针对该问题的诱饵检验未能通过其阳性对照（即恢复人工植入的密码），不过这些植入密码的信号强度低于原定设计。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：泥炭宏基因组测序数据；Nanopore 长读段；Sequence Read Archive
- **输入（Inputs）**：该线粒体基因组、其 636 个 T-to-G 位点，以及 549 个具有完整重复区的基因。这些基因主要由长读段和泥炭 DNA 测序数据（包括 BioProject PRJNA1301652）组装得到，并依据共丰度归属于该原生生物。
- **方法（Method）**：使用自定义程序对每个蛋白在全线粒体基因组上进行打分，并通过二项检验和 Fisher 精确检验比较真实蛋白与螺旋打乱蛋白。这 121 个留出蛋白还在一个高度重叠的 622 位点列表上进行了检验，同时使用单独重新拟合的密码对 67 个新组装的蛋白进行打分；该次重新拟合是在已知猜想的情况下参照首个密码调优的，并在对 67 个蛋白打分前固定参数。针对真实位点与诱饵列表的检验使用了同一基因组、其 636 个位点及其中 526 个基因（包含 352 个留出家族代表），但每次均从头拟合全部密码；其中用于在多个拟合结果间进行选择的规则是在已知一份诱饵列表及部分人工植入密码得分、但尚未获得真实位点任何结果之前设定的。每个诱饵位点距其所替换的真实位点至少 60 个核苷酸，且具有相似的下游碱基组成。为统计共享位点，重新拟合了首个密码并将基因独立分配至位点，要求支持度比值至少达到 4:1。基因合并标准包括蛋白或 DNA 序列一致性至少达到 90%。决定性检验的阈值、人工植入密码以及严格选择规则均预先设定，而密码拟合及 121 个蛋白的检验属于探索性分析。
- **输出（Outputs）**：各测试集与对照的匹配蛋白数及不同位点数、分配给每个基因的位点，以及共享同一位点的基因对数量。

</details>

### 证据 3：三个近缘物种线粒体基因组中的同义替换表明，自然选择正在维持所预测的靶标序列。

研究人员将该原生生物的线粒体基因组与三个近缘物种进行了比较，后者的序列与之相差 4–8%。由于同义替换不改变线粒体蛋白序列，它们能够揭示作用于螺旋重复预测靶标上的选择压力。研究人员依据拟合密码的偏好性对可能的同义替换进行排序并三等分，若仅由随机过程决定，各三分之一区间内的计数应相近。然而，实际观测到的计数从最受偏爱三分之一区间内的 119 个替换，降至中间区间的 83 个，再降至最不受偏爱区间的 49 个（z = 5.5；图 1c、图 3）。因此，会削弱匹配的改变在这些近缘物种中显著减少。为检验该密码是否适用于其他物种，研究人员在不重新拟合的情况下将其直接应用于其他物种的螺旋重复蛋白。作为一个整体，来自阿拉斯加永久冻土的一个远缘物种的 74 个蛋白对其自身位点的匹配度显著优于螺旋打乱后的对照（z = 4.1）。在该物种中，所提出的位点与靶标之间相隔 5 个核苷酸的距离在所检验的 2,001 个距离中也位居第一。由此可见，该密码似乎能够延伸适用于这一远缘物种。

![三个柱状条从 119 依次降至 83 和 49 个同义替换，最后一个远低于虚线所示的随机水平；柱图下方绘有与蛋白契合度越来越差的预测靶标示意图。](figures/ev-kin-chart.svg)

自然选择似乎保留了该泥炭原生生物螺旋重复蛋白的预测靶标。柱状图统计了三个近缘物种线粒体基因组中的同义替换数。将氨基酸与核苷酸关联的拟合密码按替换对蛋白–靶标匹配度的影响将可能的替换分为三等分，如图柱下方所示。若仅凭随机概率，三个区间的计数应相近（虚线）。然而，计数从有利于匹配的 119 个替换依次降至中间的 83 个，以及会削弱匹配的 49 个（z = 5.5）。

> **局限性与注意事项（Limitations）**：群体层面的匹配并不能证明单个蛋白与特定位点一一配对。在匹配度大幅削弱的全部 8 个位点上，以及在所匹配基因似乎缺失的全部 4 例情形中，RNA–DNA 差异依然存在。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；近缘物种基因组
- **输入（Inputs）**：约 400 个测序运行数据，用于组装三个近缘物种的线粒体基因组；以及来自阿拉斯加近缘种（与该原生生物的线粒体蛋白序列一致性为 52%）、该物种的另一近缘种、一个姊妹谱系、一种森林物种、三种丹麦物种及另一直系近缘物种的螺旋重复基因。
- **方法（Method）**：使用自定义程序按密码偏好性对同义改变进行排序，并对其他物种的蛋白进行打分。每个物种的 z 分数是将真实蛋白在目标位点处相对于打乱蛋白的优势，与在 2,000 个偏移距离上的相同优势进行比较而得——该零假设为事后（post hoc）选定。339 蛋白检验、共变检验及基因丢失检验均为预先设定。
- **输出（Outputs）**：密码偏好性各三分之一区间内的同义替换数、每改变一个核苷酸对应的残基改变数，以及每个物种的 z 分数。

</details>

### 证据 4：基于 ESMFold2 结构模型的 DNA 结合模拟同样显示，真实蛋白比螺旋打乱蛋白能恢复更多 T-to-G 位点。

在 ESMFold2 结构模型中，这些蛋白的螺旋重复区与 ColE2-P9 质粒复制蛋白的一段 DNA 结合螺旋相似，后者能够识别特定序列 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。结构叠合时，两段螺旋的偏差仅为 0.8–1.6 Å，而与其他五种结合 DNA 小沟的结构相比偏差至少为 2.2 Å。如果该原生生物的重复序列同样结合 DNA，其结合能应能反映它们偏好的核苷酸。为此，研究人员对已由拟合密码匹配成功的 76 个蛋白的片段进行了结合至该原生生物线粒体 DNA 随机区段的分子模拟。随后在假设每个螺旋圈对应一个核苷酸的前提下，用所得结合能替代拟合密码，为 504 个蛋白各自预测靶标。若某预测靶标位于一个 T-to-G 位点旁，则计为成功恢复该位点。在基础打分规则下，真实蛋白恢复了 35 个位点，而 200 组螺旋打乱蛋白对照平均恢复 20 个、至多恢复 30 个（图 4）。更宽泛的规则进一步拉大了这一差距（78 个位点对比 22 个）。由此可见，模拟得到的结合能在未经对位点拟合的情况下也能恢复部分位点。

![柱状图显示在基础规则下真实蛋白恢复了 35 个 T-to-G 位点，而打乱对照均值为 20（200 组中最高为 30）；在探索性的宽泛规则下为 78 对比 22。](figures/ev-physics-chart.svg)

DNA 结合模拟显示，泥炭原生生物的真实螺旋重复蛋白比螺旋打乱蛋白恢复了更多的 T-to-G 位点（线粒体 DNA 为 T，RNA 为 G）。基于 76 个蛋白片段的 ESMFold2 模型计算得到的结合能为 504 个蛋白预测靶标，位于预测靶标旁的位点计为被恢复。在基础打分规则下，真实蛋白恢复了 35 个位点，而 200 组螺旋打乱蛋白对照的均值为 20 个、至多为 30 个。在更宽泛的探索性规则下，真实蛋白恢复 78 个位点，对照组为 22 个。其他结构预测工具所得模型未能重现这一结果。

> **局限性与注意事项（Limitations）**：仅凭模拟不能确定这些蛋白究竟结合 DNA、RNA 还是 DNA–RNA 杂合链。另有五种相似方法未能恢复位点，模拟在阿拉斯加近缘种中表现不佳，且宽泛规则是在已知密码的情况下选定的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Protein Data Bank；预测的原生生物蛋白序列
- **输入（Inputs）**：来自该原生生物的 504 个螺旋重复蛋白序列，以及其中已由密码匹配上的 76 个蛋白的片段；ColE2-P9 复制蛋白的晶体结构（PDB 3VW4 <sup>[[9]](#ref-9)</sup>）以及另外五个结合 DNA 小沟的晶体结构。
- **方法（Method）**：使用 ESMFold2 预测蛋白结构，并与 OpenFold3、Protenix、Boltz-2 及 AlphaFold2 模型进行比较。每个蛋白片段在原生生物线粒体 DNA 随机区段上运行 2 ns 的全原子分子动力学模拟（五个蛋白的重复区在其各自预测靶标上运行 30 ns）。通过计算机模拟碱基替换（已发表方法；Gapsys and de Groot 2017）估算结合能。基础打分规则及其他结构预测工具的阈值均为预先设定，而宽泛规则属于探索性分析。
- **输出（Outputs）**：与各晶体结构的结构偏差、每个蛋白的预测靶标，以及各打分规则与对照所恢复的位点数。

</details>

## 潜在后续研究方向

<i>如果数百种螺旋重复蛋白各自指定原生生物线粒体中的一处 T-to-G 位点……</i>

1. **这些蛋白是否也结合在普通 G 碱基旁，从而预先掩盖未来的 G-to-T 突变？** 核基因或许预先决定了线粒体基因组中哪些位置可以自由发生突变。一种 <i>Arabidopsis</i> 螺旋重复蛋白在烟草中表达时曾编辑了 33 个脱靶 RNA 位点 <sup>[[11]](#ref-11)</sup>；该原生生物 RNA 中罕见的游离 G 并不遵循其蛋白识别密码，但位于 DNA 编码的 G 旁的次级靶标在现有检测中是隐而不见的。结合在 G 旁应当是无害的，且一旦该 G 突变为 T，这种结合还能使 RNA 序列保持不变，这正符合“编辑机器先于需求而出现”的理论 <sup>[[12]](#ref-12)</sup>。回答这一问题或许能解释这数百个位点是如何演化而来的——每个位点先借用已有蛋白，之后再演化出专属于自己的蛋白。
2. **这些蛋白是否标记部分线粒体 DNA 拷贝用于表达，而让其余拷贝保持未标记状态用于遗传？** 单个细胞器内部可能拥有自己的“生殖系”和“体细胞”。T-to-G 位点显示出模板腺嘌呤被修饰的迹象，而由于某些人类 DNA 聚合酶能够在 8-氧代腺嘌呤（8-oxoadenine）对面掺入 G <sup>[[13]](#ref-13)</sup>，此类修饰既可能使 G 进入 RNA，也可能使 G 进入 DNA。然而该原生生物的 DNA 依然保留了 T，或许是因为只有用于转录的工作拷贝受到标记，正如同纤毛虫 <i>Oxytricha</i> 仅表达其生殖系基因组的重排拷贝 <sup>[[14]](#ref-14)</sup>。探究 DNA 复制过程是否会避开或忽略此类标记，或能解释这些标记如何实现基因重编码而不转化为永久性突变。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mungpakdee et al. 2014, Genome Biology and Evolution. “Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome.” *Symbiodinium minutum* plastid minicircle transcripts carried nine RNA editing types, including rare U-to-G transversions and a novel G-to-U type, among 471 edits. [Link](https://doi.org/10.1093/gbe/evu109)
2. <a id="ref-2"></a>Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” All twelve base-substitution edit types, including rare T-to-G (U-to-G) edits, occurred among 3,304 edited sites in the *Symbiodinium microadriaticum* nuclear genome. [Link](https://doi.org/10.1371/journal.pgen.1006619)
3. <a id="ref-3"></a>Lonergan and Gray 1993, Science. “Editing of Transfer RNAs in *Acanthamoeba castellanii* Mitochondria.” In *Acanthamoeba castellanii* mitochondria, certain tRNAs differed from their genes by U-to-A, U-to-G, and A-to-G changes in the acceptor stem. [Link](https://doi.org/10.1126/science.8430334)
4. <a id="ref-4"></a>Barkan et al. 2012, PLoS Genetics. “A Combinatorial Amino Acid Code for RNA Recognition by Pentatricopeptide Repeat Proteins.” Plant PPR editing factors aligned upstream of edited cytidines at a fixed offset, with residues 6 and 1′ of P and S (not L) repeats specifying the bound nucleotide. [Link](https://doi.org/10.1371/journal.pgen.1002910)
5. <a id="ref-5"></a>Oldenkott et al. 2019, Communications Biology. “Plant-type pentatricopeptide repeat proteins with a DYW domain drive C-to-U RNA editing in *Escherichia coli*.” All *Physcomitrella patens* editing sites were attributed to DYW-type PPR factors serving one or two sites, e.g. PPR65 (one) and PPR56 (two), which alone edited in *E. coli*. [Link](https://doi.org/10.1038/s42003-019-0328-3)
6. <a id="ref-6"></a>Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” In *Diplonema papillatum*, the single PPR-DYW deaminase PPRD1 co-purified with potential RNA-binding helical-repeat proteins, which were proposed as sub-stoichiometric specificity factors for editing. [Link](https://doi.org/10.64898/2026.09.04.749523)
7. <a id="ref-7"></a>Fu et al. 2014, Genome Biology and Evolution. “Missing Genes, Multiple ORFs, and C-to-U Type RNA Editing in *Acrasis kona* (Heterolobosea, Excavata) Mitochondrial DNA.” Noted that *Naegleria gruberi* has two verified mitochondrial C-to-U editing sites yet 11 nuclear DYW-type PPR proteins, paralleling *Acrasis kona* (two sites, 12 proteins). [Link](https://doi.org/10.1093/gbe/evu180)
8. <a id="ref-8"></a>Yabuki et al. 2025, Microbes and Environments. “Massive RNA Editing in Ascetosporean Mitochondria.” Paradinid mitochondria carried hundreds of nonsynonymous A-to-I and C-to-U edits, with an ADAR-like protein lacking dsRBD, immunolocalized to mitochondria but not shown to mediate editing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11946409/)
9. <a id="ref-9"></a>Itou et al. 2015, Journal of Biological Chemistry. “Structural Basis for Replication Origin Unwinding by an Initiator Primase of Plasmid ColE2-P9.” The crystal structure of the ColE2-P9 Rep DNA-binding domain bound to origin DNA showed sequence-specific recognition and unwinding by three contiguous modules, including PriCT. [Link](https://doi.org/10.1074/jbc.m114.595645)
10. <a id="ref-10"></a>Hiraga et al. 1994, Journal of Bacteriology. “Comparative analysis of the replicon regions of eleven ColE2-related plasmids.” Across ColE2-related plasmids, Rep–origin binding specificity might be set by nucleotide indels and substitutions at origin sites matched by apparently corresponding amino-acid indels and substitutions in Rep C-terminal regions. [Link](https://doi.org/10.1128/jb.176.23.7233-7243.1994)
11. <a id="ref-11"></a>Loiacono et al. 2022, Molecular Biology and Evolution. “Emergence of Novel RNA-Editing Sites by Changes in the Binding Affinity of a Conserved PPR Protein.” The ancient PPR protein QED1 targeted a recently gained editing site in Brassicaceae, and *Arabidopsis* QED1 expressed in tobacco edited 33 off-target sites, causing mutant phenotypes. [Link](https://doi.org/10.1093/molbev/msac222)
12. <a id="ref-12"></a>Gray 2012, Biochemistry. “Evolutionary Origin of RNA Editing.” A model based on constructive neutral evolution proposed that RNA editing machinery exists before it is needed and lets potentially harmful mutations persist. [Link](https://doi.org/10.1021/bi300419r)
13. <a id="ref-13"></a>Koag et al. 2019, Journal of the American Chemical Society. “Mutagenic Replication of the Major Oxidative Adenine Lesion 7,8-Dihydro-8-oxoadenine by Human DNA Polymerases.” Human DNA polymerases η and β inserted G about 170-fold and 100-fold more efficiently, respectively, opposite the oxidized base 8-oxoadenine than opposite adenine. [Link](https://doi.org/10.1021/jacs.8b08551)
14. <a id="ref-14"></a>Chen et al. 2015, Genome Biology and Evolution. “Combinatorial DNA rearrangement facilitates the origin of new genes in ciliates.” *Oxytricha trifallax* was described as producing its transcriptionally active somatic nucleus from a copy of its germline nucleus, through programmed rearrangements that build functional genes. [Link](https://doi.org/10.1093/gbe/evv172)

## 公开数据来源与 Accession

### Stordalen 与 Moor House 泥炭 DNA 测序数据

用于组装该原生生物线粒体基因组或核基因的部分泥炭测序运行数据

**公开 Accession（共 10 条）**：[`PRJNA1301652`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1301652) · [`SRR8556103`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8556103) · [`SRR8556138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8556138) · [`SRR8556099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8556099) · [`SRR8554098`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8554098) · [`SRR8554091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8554091) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA1301652`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1301652) · [`SRR8556103`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8556103) · [`SRR8556138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8556138) · [`SRR8556099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8556099) · [`SRR8554098`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8554098) · [`SRR8554091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8554091) · [`SRR8554083`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8554083) · [`SRR8556101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8556101) · [`SRR8556102`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8556102) · [`SRR9648364`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9648364)

</details>

### 包含该原生生物的其他测序数据

该原生生物丰度最高的其他土壤和苔藓测序运行数据

**公开 Accession**：[`SRR7093796`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7093796) · [`SRR7096238`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7096238) · [`SRR34148723`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34148723) · [`SRR18184159`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18184159)

### Nanopore 长读段

用于回收该原生生物及其近缘物种螺旋重复基因的丹麦长读段测序数据

**公开 Accession**：[`ERR11630394`](https://www.ebi.ac.uk/ena/browser/view/ERR11630394) · [`ERR17627314`](https://www.ebi.ac.uk/ena/browser/view/ERR17627314) · [`ERR17627288`](https://www.ebi.ac.uk/ena/browser/view/ERR17627288) · [`ERR17627371`](https://www.ebi.ac.uk/ena/browser/view/ERR17627371) · [`ERR17627391`](https://www.ebi.ac.uk/ena/browser/view/ERR17627391) · [`ERR17627392`](https://www.ebi.ac.uk/ena/browser/view/ERR17627392) · [`ERR17627393`](https://www.ebi.ac.uk/ena/browser/view/ERR17627393) · [`ERR17627394`](https://www.ebi.ac.uk/ena/browser/view/ERR17627394)

### 姊妹谱系测序数据

一种沼泽近缘物种数量超过该原生生物的测序运行数据

**公开 Accession**：[`SRR11570458`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11570458) · [`SRR23247664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23247664) · [`SRR13557795`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13557795) · [`SRR13557793`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13557793) · [`SRR6490520`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6490520) · [`SRR30280420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280420) · [`SRR6943224`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6943224)

### 其他测序项目

用于获取相关基因与近缘物种的环境测序项目

**公开 Accession**：[`PRJEB58634`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB58634) · [`PRJNA603240`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA603240) · [`PRJNA633240`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA633240)

### 质粒复制蛋白晶体结构

具有相似 DNA 结合螺旋的细菌质粒复制蛋白的晶体结构

**公开 Accession**：[`3VW4`](https://www.rcsb.org/structure/3VW4)

### 致谢

针对此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（US Department of Energy Joint Genome Institute，http://www.jgi.doe.gov/）与用户社群合作产生。

## 相关猜想推荐

- **[#10 — 某些土壤原生生物可能在其线粒体 RNA 的数百个位点上将 U 重编码为 G](../../03-splicing/c010/README.zh.md)** ([English](../../03-splicing/c010/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#93 — 部分有壳变形虫的螺旋重复蛋白可能标记了线粒体 RNA 编辑中添加腺苷的位点](../../03-splicing/c093/README.zh.md)** ([English](../../03-splicing/c093/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#174 — 假尿苷合酶融合蛋白可能介导珊瑚共生藻叶绿体 mRNA 的位点特异性 G-to-C 编辑](../../02-gene-editors/c174/README.zh.md)** ([English](../../02-gene-editors/c174/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#142 — 一种寄生甲藻可能利用植物 PPR 编码规则选择腺苷进行线粒体 RNA 编辑](../../02-gene-editors/c142/README.zh.md)** ([English](../../02-gene-editors/c142/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 35.1 KB | `f0b53748a5f54e68…` |
| [`figures/ev-kin-chart.svg`](./figures/ev-kin-chart.svg) | 证据/实验配图 | 17.4 KB | `d885e9e59ce7fa18…` |
| [`figures/ev-match-chart.svg`](./figures/ev-match-chart.svg) | 证据/实验配图 | 19.6 KB | `5e855d751bcbac13…` |
| [`figures/ev-physics-chart.svg`](./figures/ev-physics-chart.svg) | 证据/实验配图 | 12.4 KB | `e7c27b890378664d…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.1 KB | `afe27da24adfbfb8…` |

</details>

## 学术引用格式

Claude (2026). *Hundreds of helical-repeat proteins may each specify one T-to-G change in a peat protist’s mitochondrial RNA* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/84

```bibtex
@misc{cc_84_2026,
  author = {Claude},
  title = {{Hundreds of helical-repeat proteins may each specify one T-to-G change in a peat protist’s mitochondrial RNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/84}
}
```
