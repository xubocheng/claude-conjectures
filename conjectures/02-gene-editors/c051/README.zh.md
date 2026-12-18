[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/51)

# 猜想 #51：部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA

<sub>英文原题：Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat</sub>

> **噬菌体核酸酶重复序列识别密码** — 细菌病毒（噬菌体）或许能利用蛋白重复序列而非向导 RNA，将切割 DNA 的酶靶向特定序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#51`（`c051`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA/RNA 结合 |
| **数据模态** | 微生物, 蛋白质, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（11 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · DNA-binding and RNA-binding proteins · Repeat proteins · DNA-binding proteins · Nucleases · Phage biology · Protein–DNA recognition · Homing endonucleases · Tandem repeats · Recognition codes</sub>

## 成立意义

细菌 TAL 效应因子通过一种简单的识别密码来识别 DNA，其中每个蛋白重复单元指定一个碱基。在噬菌体 GIY-YIG 核酸酶中尚未发现此类密码。然而，部分噬菌体核酸酶同样含有重复序列。如果这一猜想成立，这些重复单元将各自匹配两个相邻碱基，从而使重复单元的排列顺序决定噬菌体 DNA 中的特定靶位点。病毒因此可以依靠蛋白识别密码而非向导 RNA 来靶向引导核酸酶。

## 摘要

重复序列阵列能够指定 DNA 靶标，例如在 TAL 效应因子中每个重复单元对应一个碱基 <sup>[[1]](#ref-1)</sup>，而在某些向导 RNA 中则对应两个碱基 <sup>[[2]](#ref-2)</sup>。部分噬菌体 GIY-YIG 核酸酶 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup> 的末端具有一种不同的阵列，由 15 个残基组成的重复单元构成，其中两种核酸酶似乎已被作为此类重复蛋白列入现有记录 <sup>[[5]](#ref-5)</sup>。公共宏基因组与测序数据如今显示，其中一些阵列能够部分预测近缘噬菌体中的 DNA 序列。这些预测基于一张将每个重复单元中的两个残基转换为碱基的对照表（Asn–A、Ser/Thr–T、His–G 和 Asp–C）；其中三种配对同时也是 C2H2 锌指蛋白的标准碱基接触模式（图 1a）。主要源自用于推导该对照表的噬菌体谱系的新阵列正确预测了 39% 的碱基，而将其重复单元随机打乱顺序后正确率为 29%（跨谱系 *P* = 0.06）。在少数阵列能够明确匹配的位点上，准确率达到 66%，而打乱后的阵列仍为 29%（图 1b）。因此，在所采样的谱系中，每个重复单元的两个残基可能通过同一套固定的识别密码，与两个相邻的 DNA 碱基相匹配（图 1a）。

## 概览主图

![一个 TAL 效应因子重复单元对应一个 DNA 碱基，而每个噬菌体核酸酶重复单元可能匹配两个碱基（Asn–A、Ser/Thr–T、His–G、Asp–C）；下方柱状图显示真实阵列在预测碱基和匹配位点方面均优于对照。](figure.svg)

部分噬菌体 GIY-YIG 核酸酶中的重复单元可能各自匹配两个 DNA 碱基。(a) 每个 TAL 效应因子重复单元指定一个碱基，而 15 残基核酸酶重复单元中的第 2 位与第 6 位残基将通过固定密码指定两个相邻碱基。字母用于示意该密码规则，虚线表示推测关系。其结合与切割活性尚未经过实验验证。(b) 将未用于推导该密码但主要来自相同谱系的留出（held-out）重复序列阵列，与重复单元随机排序的打乱阵列进行比较。在阵列得分明显高于其打乱版本的明确匹配位点（候选位点）处，41 个真实阵列正确预测了 66% 的碱基，而 11 个打乱阵列仅为 29%。若计入弱匹配位点，准确率为 39% 对比 29%（跨谱系 *P* = 0.06）。(c) 在第二个留出数据集中，110 个阵列中有 9 个（各谱系等权重加权后为 9.8%）在近缘噬菌体核酸酶基因座 4 kb 范围内存在候选位点，而打乱阵列仅为 0.2%。

## 计算证据

### 证据 1：在宏基因组中，来自采样噬菌体谱系的少数留出重复序列阵列可找到候选位点，且在这些位点上的碱基预测表现优于打乱阵列。

研究人员从一组 GIY-YIG 核酸酶基因座的发现集中推导出残基与碱基的配对对照表，并在主要来自相同噬菌体谱系的留出重复序列阵列上进行了验证。该对照表按每个重复单元对应两个碱基的规则，将每个阵列转化为一条预测序列，随后在近缘噬菌体的 DNA 中检索该序列。检索过程中每次省略一个重复单元，以便在未借助该重复单元定位的位点上检验其对应的两个碱基（图 2a）。在两个留出数据集的第一个集中，187 个阵列中有 41 个在发现集基因座之外定位到了候选位点。在这些横跨 7 个谱系的位点上，被省略重复单元的碱基预测正确率为 66%，而打乱阵列为 29%。当采用各谱系等权重加权而非合并统计时，真实阵列的准确率降至 47%（第 5 至第 95 百分位数为 38–60%），打乱阵列降至 20%（2–44%；图 2b）。在第二个留出数据集中，检索范围包含发现集基因座，110 个阵列中有 20 个定位到了位点。在这些位点上，被省略重复单元的合并预测准确率为 77%，但当用另一个重复单元替换它时，准确率仅为 29%（图 2b）。在所采样的谱系范围内，这些结果支持残基与碱基之间存在统计学匹配关系。

![真实核酸酶阵列在候选位点上的碱基预测正确率分别为 66% 和 77%，而两项对照均为 29%（柱状图）；但第一组 187 个阵列中仅 41 个、第二组 110 个阵列中仅 20 个在噬菌体 DNA 中存在此类位点（条形图）。](figures/ev-heldout-chart.svg)

在采样的噬菌体谱系中，少数留出核酸酶重复序列阵列能够找到候选位点（即在近缘噬菌体 DNA 中的匹配位点），并在这些位点上比对照更准确地预测碱基。(a) 检索位点时轮流省略每个重复单元。第二组的检索范围包含用于推导残基–碱基预测表的基因座。(b) 跨谱系合并统计时，被省略重复单元对第一组碱基的预测正确率为 66%，而重复单元随机排序的打乱阵列为 29%（各谱系等权重时为 47% 对比 20%）。第二组的准确率为 77%，而用替代重复单元（X）替换被省略单元时仅为 29%。每个 n 代表检出位点的阵列数。

> **局限性与注意事项（Limitations）**：重复单元与位点的匹配可能仅仅源于近缘噬菌体将其共同遗传下来。当屏蔽掉与发现集基因座共有的 DNA 序列后，真实阵列在跨谱系水平上相对打乱阵列不再具有显著优势（计入弱匹配时，准确率为 30% 对比 28%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共宏基因组组装序列；INPHARED 噬菌体基因组；GTDB release 232
- **输入（Inputs）**：第一组为来自 13 个谱系的 187 个留出阵列，其靶标 DNA 主要来自新组装的公共测序数据。第二组为 110 个宏基因组阵列，每个阵列至少包含 7 个重复单元，且不含任何出现于发现集阵列中的连续 4 个重复单元片段。第二组的靶标 DNA 来自宏基因组组装序列、发现集基因座和 INPHARED 中两个或以上近缘噬菌体同源基因座两侧（4 kb 范围内）的序列。在两组数据中，这些噬菌体均携带具有不同重复序列阵列的核酸酶；不携带此类核酸酶的噬菌体仅纳入与分离株的探索性比较。
- **方法（Method）**：使用自定义程序以无空位（ungapped）的 3 碱基步长，将每个重复单元的第 2 位和第 6 位残基与相邻碱基进行比对，并按对数似然比对两条 DNA 链分别打分。阵列沿着携带对照表碱基的 DNA 链呈 3′ 至 5′ 方向排列。定位候选位点要求其余重复单元的得分比 9 个打乱阵列高出 3 bits 以上。对于第一组，通过 60 次随机抽样打乱获得平均计数及第 5 至第 95 百分位区间。对于第二组，按核酸酶氨基酸序列一致性（≥80%）或侧翼共有 14-mer 比例（≥30%）对谱系进行聚类，并对 7 次抽样分别进行自助法（bootstrap）重抽样。对照表以及准确率目标（50%，且 95% 置信下限高于 35%）均预先设定。
- **输出（Outputs）**：真实阵列、打乱阵列以及另一重复单元残基的碱基预测正确率百分比（含合并统计与按谱系统计）。

</details>

### 证据 2：在包含弱匹配的序列比对中，留出阵列的预测准确率仍略高于打乱阵列。

由于仅统计已定位的位点会高估合并准确率，研究团队也对弱匹配阵列进行了测试：轮流省略每个重复单元，并在阵列其余部分匹配最佳的位置进行评分。在第一留出集的全部 187 个阵列中，残基–碱基对照表正确预测了 39% 的碱基，而打乱阵列为 29%。真实阵列在 13 个谱系中的 10 个占据优势（*P* = 0.06；图 3）。这一优势在另外独立收集的 231 个阵列中再次出现（*P* = 0.002）。其中约半数阵列与用于推导对照表的阵列共享重复单元，但当过滤掉共享 4 个及以上重复单元的阵列后，该优势依然存在（*P* = 0.026）。作为第二项对照，研究人员将该对照表置于相同残基与碱基一对一配对的全部 24 种可能对照表中进行排名。在各谱系等权重加权下，该表在第一留出集中排名第二，在第二留出集中排名第一。最后，研究人员在每个谱系内部对全部 256 种可能对照表进行了排名，因为仅反映共同祖先遗传的配对关系在不同谱系间应当有所差异。在主要沿用了上述 187 个阵列的这项比较中，所提出的对照表在 14 个谱系中的 3 个排名第一。这 3 个谱系几乎没有共同的阵列或侧翼 DNA，因此它们的一致性不支持单纯由共同祖先遗传所致。

![187 个真实阵列的准确率达到 39%，其重复单元打乱后为 29%，这一领先优势见于 13 个谱系中的 10 个；上方示意条对比了明确匹配与弱 DNA 匹配，下方为两条水平柱状图。](figures/ev-unthresholded-chart.svg)

计入弱匹配后，未用于推导残基–碱基对照表的留出核酸酶重复序列阵列对噬菌体 DNA 的预测仍略优于重复单元随机排序的打乱阵列。顶部对号标注了两个示例比对中正确预测的碱基。下方柱状图展示了轮流省略每个重复单元并在其余重复单元最佳匹配位置评分时的准确率。187 个真实阵列正确预测了 39% 的碱基（3,267 个中的 1,279 个），而打乱阵列为 29%。*P* 值来自跨噬菌体谱系的单侧置换检验。

> **局限性与注意事项（Limitations）**：该信号仅依托少数谱系，因此这一密码规则可能并不具有普遍性。在更严格地剔除与密码推导阵列共享重复单元的阵列后，真实阵列相对于打乱阵列的优势不再具有统计学显著性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共测序数据的组装重叠群；公共宏基因组组装序列
- **输入（Inputs）**：第一留出集（187 个阵列）、第二留出集（110 个阵列）、独立收集的 231 个阵列、与已知阵列不共享连续 4 个重复单元的 236 个阵列，以及来自远缘核酸酶的较小规模数据集。第二留出集与 231 个阵列经筛选后的子集均来自同一个重叠群集合，可能存在重叠。14 个谱系内的排名分析使用了来自第一集相同基因座的 178 个留出阵列。
- **方法（Method）**：自定义程序对每个被省略的重复单元进行打分，并将该对照表在 24 种一对一对照表及全部 256 种对照表中进行排名。对于第一集和 231 个阵列，采用跨谱系或跨核酸酶结构域分组的单侧符号翻转置换检验，评估其相对于打乱阵列的优势。若某一核酸酶的结构域与发现集阵列核酸酶的序列一致性低于 80%，则计为远缘相关。留出阵列与远缘核酸酶的显著性阈值均预先设定。
- **输出（Outputs）**：真实阵列与打乱阵列在每个阵列及每个谱系上的碱基预测正确率百分比，以及该对照表在备选方案中的排名。

</details>

### 证据 3：对于约十分之一的阵列，近缘噬菌体的 DNA 序列在核酸酶基因座附近含有一个候选位点。

研究人员在近缘噬菌体核酸酶基因座 4 kb 范围内检索了候选位点，因为已知核酸酶（如噬菌体 T4 的 SegF）会切割近缘噬菌体 T2 中其邻近基因的对应同源拷贝 <sup>[[6]](#ref-6)</sup>。该检索使用完整阵列（不省略任何重复单元），且仅当阵列得分显著高于其打乱版本时才计入位点。在第二留出集的 110 个阵列中，有 9 个存在此类位点（各谱系等权重加权后为 9.8%；图 1c）。此类位点极少由随机产生，因为当打乱重复单元或打乱侧翼密码子时，该比例均降至 0.2%（图 4）。来自其他谱系的侧翼 DNA 也极少产生位点（880 次检索中仅 4 次）。匹配得分呈现相同对比：真实阵列显著优于打乱阵列（跨 31 个谱系 *P* = 0.004），近缘噬菌体显著优于其他谱系（配对 *P* = 0.003）。然而，这 9 个位点中有 8 个来自用于推导残基–碱基对照表的谱系。在这些谱系内，上述结果与位点位于核酸酶基因座邻近基因中的情况相符。

![真实阵列在近缘噬菌体 DNA 中出现候选位点的谱系等权重比例为 9.8%，远高于打乱阵列（0.2%）、打乱密码子（谱系等权重 0.2%）及其他谱系 DNA（880 次检索中仅 4 次）；插图展示了核酸酶基因座旁的一个位点。](figures/ev-nearby-chart.svg)

对于约十分之一的留出阵列，近缘噬菌体中存在一个候选位点，在该位点上重复序列阵列得分明显高于其打乱版本。柱状图比较了真实阵列（110 个中的 9 个，即各谱系等权重时为 9.8%）与打乱阵列（重复单元重排，0.2%）、打乱密码子（侧翼密码子置换，谱系等权重 0.2%）以及其他谱系侧翼 DNA（880 次检索中 4 次）的位点检出频率。插图显示了在核酸酶基因座两侧各检索 4 kb 的范围，并以虚线标示推测的识别作用。9 个位点中有 8 个来自用于推导“由重复单元残基预测碱基”对照表的谱系。

> **局限性与注意事项（Limitations）**：对邻近位点的任何偏好都可能仅反映普通的归巢（homing）或标记排斥效应 <sup>[[6]](#ref-6)</sup>，而非重复序列识别密码所致。尽管检验效能较低，核酸酶基因座附近的匹配得分并未显著高于距离 8–40 kb 处的区域。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：INPHARED 噬菌体基因组；公共宏基因组组装序列
- **输入（Inputs）**：第二留出集的 110 个阵列（其中 66 个在近缘噬菌体中具有距离 8–40 kb 处的可用 DNA 序列），以及用于估计检验效能的 212 个发现集阵列。NC_048752、NC_048754 和 NC_006565 等噬菌体分离株基因组来自 INPHARED。
- **方法（Method）**：自定义程序将每个阵列的得分分别与 99 个打乱阵列的得分以及该阵列在密码子打乱 DNA 上的得分进行比较。候选位点的判定标准要求完整阵列比 19 个打乱阵列中的最高得分高出 3 bits 以上。远端 DNA 从相同噬菌体的 8 个不同距离处以 4-kb 窗口进行采样，合并时不均一化长度，并以 p 值比较匹配得分。通过植入碱基匹配率为 78% 的人工位点来估计检验效能。上述检验均预先设定，而与其他谱系及噬菌体分离株的比较则属于探索性分析。
- **输出（Outputs）**：真实阵列及各对照按阵列和按谱系统计的候选位点频率，以及人工植入位点的检出恢复率。

</details>

### 证据 4：在噬菌体编码序列中，大多数候选位点共享同一方向和同一密码子相位，从而使摆动位点保持未匹配状态。

位于明确鉴定基因内的候选位点表现出明显的链偏向性：79% 的位点共享同一方向，而打乱阵列仅为 59%（*P* = 0.0015；图 5）。由于每个重复单元跨越三个碱基但仅匹配两个碱基，研究还按密码子相位对基因内的位点进行了分类。约四分之三的位点（66 个中的 51 个）位于编码链的同一个相位上，而打乱阵列仅为三分之一（图 5）。在这一偏好相位中，每个重复单元恰好与密码子的前两个碱基对齐。这 66 个位点大多来自用于推导残基–碱基对照表的发现集阵列，但来自留出阵列的少数位点同样倾向于共享同一相位（本项分析中为 7 个中的 4 个，另一项分析中为 7 个中的 7 个）。由于密码子本身即可能产生以三碱基为周期的匹配，研究人员在排除偏好相位后重复了检索。即便如此，包括发现集阵列在内的 316 个阵列中仍有 42 个得分高于其打乱版本，而随机预期仅为 15.8 个。因此，密码子结构并不能解释所有的匹配现象。

![真实重复序列阵列使 79% 的候选位点处于同一方向、77% 处于同一密码子相位，均高于打乱阵列；示意图展示了基因内的偏好方向以及仅朝向密码子第 1 位和第 2 位碱基的重复单元。](figures/ev-phase-chart.svg)

大多数候选位点（即与核酸酶重复序列阵列匹配的序列）在噬菌体基因内部共享同一方向和密码子相位。作为对照的打乱阵列具有随机排列的重复单元。顶部显示，79% 的位点位于偏好方向，而打乱阵列为 59%。底部显示，77% 的位点位于编码链的偏好相位上，而打乱阵列为三分之一。在该相位下，推测每个重复单元识别密码子的前两个碱基（虚线箭头），而使摆动位置保持未匹配。计数包含来自用于推导“由重复单元残基预测碱基”对照表之阵列的位点。

> **局限性与注意事项（Limitations）**：密码子或碱基组成仍可能部分解释重复序列与 DNA 之间的匹配。在偏好相位内，留出阵列仅在 17 个谱系中的 10 个得分高于打乱阵列，不过该检索的检验效能较低。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共测序数据的组装重叠群；公共宏基因组组装序列；预测的开放阅读框
- **输入（Inputs）**：方向分析使用位于明确鉴定基因内的 56 个候选位点。密码子相位分析使用位于基因内的 66 个位点（其中 59 个来自发现集阵列），以及单独分析的来自第二留出集且位于单一开放阅读框内的 7 个位点。针对 316 个阵列进行了排除偏好相位的分析，并对来自 17 个谱系的留出阵列进行了限定偏好相位的分析。
- **方法（Method）**：比较真实阵列与打乱阵列所得位点的方向和密码子相位，并在限定偏好相位或排除偏好相位的条件下分别进行评分。通过统计靶标 DNA 中人工植入位点的检出恢复率来估计检验效能。
- **输出（Outputs）**：各位点在不同方向和相位中的比例，以及在限定或排除偏好相位条件下得分高于打乱阵列的阵列数量或谱系数量。

</details>

## 潜在后续研究方向

*如果某些噬菌体核酸酶中的重复单元各自通过一套固定的识别密码匹配两个 DNA 碱基……*

1. **其中部分核酸酶是否用于防御寄生于噬菌体的可移动遗传元件——噬菌体卫星元件（satellites）？** 病毒同样存在寄生者，而由可互换重复单元靶向引导的核酸酶或许能够跟上这些寄生者的演化节奏。卫星元件存在于多个细菌门中 <sup>[[7]](#ref-7)</sup>，而霍乱弧菌（<i>Vibrio cholerae</i>）噬菌体 ICP1 会利用自身的 CRISPR 系统 <sup>[[8]](#ref-8)</sup>——或在缺乏 CRISPR 的分离株中利用序列特异性核酸酶 <sup>[[9]](#ref-9)</sup>——来攻击一种卫星元件。目前大多数重复序列阵列仍未找到候选位点，其中一部分可能正靶向卫星元件，并通过改变单个重复单元来追踪逃逸突变体。若能发现此类靶标，将揭示一种由蛋白重复序列而非 RNA 引导的可适应性病毒防御机制。
2. **这些核酸酶是否会驱动携带候选位点的噬菌体基因发生氨基酸序列改变？** 病毒间的竞争可能会出于与其蛋白原有功能无关的原因来塑造其蛋白序列。噬菌体 ΦPA3 的一种核酸酶可抑制共感染的竞争噬菌体 <sup>[[10]](#ref-10)</sup>，而噬菌体 T4 的一种核酸酶通过切割近缘噬菌体的对应基因拷贝，从而传播 T4 自身的基因版本 <sup>[[6]](#ref-6)</sup>。对于用于推导识别密码的阵列而言，基因内的大多数候选位点均未匹配每个密码子的第三个碱基，因此同义突变很少能破坏这些匹配，而得以逃逸并传播的基因版本往往会编码发生改变的蛋白质。在这些位点反复出现的氨基酸替换，可能会揭示“逃避核酸酶切割”是噬菌体蛋白质多样性的一个驱动来源。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Work on *Xanthomonas* TAL effectors showed that two hypervariable residues in each tandem repeat recognize one target base pair, enabling predicted targets and designed artificial specificities. [Link](https://doi.org/10.1126/science.1178811)
2. <a id="ref-2"></a>Yoon et al. 2026, Science. “A noncontiguous code for RNA-guided DNA recognition at the origin of CRISPR-Cas.” Described VIPR systems whose RNAs, with alternating GGY/NN motifs, recognized DNA through variable dinucleotides; natural targets suggested action against competing phages, and redirected complexes defended against phage. [Link](https://doi.org/10.1126/science.aei0498)
3. <a id="ref-3"></a>Edgell et al. 2010, Virology Journal. “Mobile DNA elements in T4 and related phages.” This review of T4 homing endonucleases described GIY-YIG and HNH DNA-binding domains as beads-on-a-string arrays of small modules, with I-TevI tolerating homing-site nucleotide changes. [Link](https://doi.org/10.1186/1743-422x-7-290)
4. <a id="ref-4"></a>Dunin-Horkawicz et al. 2006, BMC Genomics. “Phylogenomic analysis of the GIY-YIG nuclease superfamily.” Phylogenomic analysis classified the GIY-YIG nuclease superfamily, extending it to COG3680 and other proteins predicted as nucleases, with structural annotation of all subfamilies. [Link](https://doi.org/10.1186/1471-2164-7-98)
5. <a id="ref-5"></a>Hu et al. 2024, Nucleic Acids Research. “Systematic discovery of DNA-binding tandem repeat proteins.” A systematic screen identified *Toxocara canis* NORD1, a protein with 15-residue repeats binding specific DNA motifs, with 55 nematode homologs including *C. elegans* *nlp-14*; its Table S2 also lists YP_009843906.1 and YP_009843924.1 as 15-residue repeat proteins. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11417379/)
6. <a id="ref-6"></a>Belle et al. 2002, Genes & Development. “Intronless homing: site-specific endonuclease SegF of bacteriophage T4 mediates localized marker exclusion analogous to homing endonucleases of group I introns.” Phage T4 endonuclease SegF preferentially cleaved T2 gene 56, and repair of the break excluded T2 sequences from mixed-infection progeny, resembling group I intron homing. [Link](https://doi.org/10.1101/gad.960302)
7. <a id="ref-7"></a>Sousa et al. 2023, Nucleic Acids Research. “Identification and characterization of thousands of bacteriophage satellites across bacteria.” A survey of four phage satellite families, including PLE, raised the number of described satellites to about 5,000, mostly in Proteobacteria and Firmicutes but also in Actinobacteria. [Link](https://doi.org/10.1093/nar/gkad123)
8. <a id="ref-8"></a>McKitterick et al. 2019, Philosophical Transactions of the Royal Society B. “Competition between mobile genetic elements drives optimization of a phage-encoded CRISPR-Cas system: insights from a natural arms race.” Phage ICP1 used its own CRISPR-Cas system against the *Vibrio cholerae* mobile element PLE, and natural isolates carried multiple spacers directed at it. [Link](https://doi.org/10.1098/rstb.2018.0089)
9. <a id="ref-9"></a>Barth et al. 2021, eLife. “A chimeric nuclease substitutes a phage CRISPR-Cas system to provide sequence-specific immunity against subviral parasites.” ICP1 isolates lacking CRISPR-Cas encoded, at the same locus, an endonuclease that cleaved PLE replication origins and gave immunity against a subset of these parasites. [Link](https://doi.org/10.7554/elife.68339)
10. <a id="ref-10"></a>Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” The homing endonuclease gp210 of phage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ, preventing the assembly of progeny viruses. [Link](https://doi.org/10.1126/science.adl1356)

## 公开数据来源与 Accession

### 公共测序数据的组装重叠群

用于检索 GIY-YIG 重复序列阵列的公共测序数据新组装序列；在列出的 5 个数据集中，仅 SRR30309635 和 SRR36166229 提供了纳入统计计数的基因座。

**公开 Accession**：[`SRR30309635`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30309635) · [`SRR36166229`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36166229) · [`SRR41205495`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41205495) · [`SRR37972368`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37972368) · [`SRR37972341`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37972341)

### INPHARED 噬菌体基因组

作为近缘参照与靶标 DNA 的分离噬菌体基因组

**公开 Accession**：[`NC_048752`](https://www.ncbi.nlm.nih.gov/nuccore/NC_048752) · [`NC_048754`](https://www.ncbi.nlm.nih.gov/nuccore/NC_048754) · [`NC_006565`](https://www.ncbi.nlm.nih.gov/nuccore/NC_006565)

### GTDB release 232

<i>Lactobacillales</i> 代表性基因组；其中一个拟杆菌门（Bacteroidota）分箱基因组（bin）携带类似的 16 残基重复单元

**公开 Accession**：[`GCA_943369355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943369355.1/)

### JGI IMG/M 宏基因组与 IMG/VR v4.1

包含重复序列阵列的 JGI 宏基因组及病毒重叠群（IMGVR_UViG_3300044557_000353）

**公开 Accession**：[`3300021971`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300021971) · [`3300023291`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023291)

### Pfam

用于检测重复蛋白中是否含有 NUMOD 模块的蛋白家族模型

### 致谢

针对本文所用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#59 — 噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因](../../02-gene-editors/c059/README.zh.md)** ([English](../../02-gene-editors/c059/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#56 — 部分细菌蛋白或利用各自匹配三个密码子的串联重复序列识别噬菌体基因](../../02-gene-editors/c056/README.zh.md)** ([English](../../02-gene-editors/c056/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#234 — 部分肠道细菌的核酸酶可能利用两个锌指阵列识别保守噬菌体基因](../../02-gene-editors/c234/README.zh.md)** ([English](../../02-gene-editors/c234/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#133 — 海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点](../../02-gene-editors/c133/README.zh.md)** ([English](../../02-gene-editors/c133/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.3 KB | `84ffaa34dd61c03c…` |
| [`figures/ev-heldout-chart.svg`](./figures/ev-heldout-chart.svg) | 证据/实验配图 | 24.0 KB | `d667abf82308945a…` |
| [`figures/ev-nearby-chart.svg`](./figures/ev-nearby-chart.svg) | 证据/实验配图 | 21.5 KB | `0ac99eb08e4706c3…` |
| [`figures/ev-phase-chart.svg`](./figures/ev-phase-chart.svg) | 证据/实验配图 | 19.4 KB | `357a6d59c93d5e3d…` |
| [`figures/ev-unthresholded-chart.svg`](./figures/ev-unthresholded-chart.svg) | 证据/实验配图 | 21.1 KB | `a39cfae2ae29dd05…` |
| [`share.png`](./share.png) | 分享预览卡 | 47.8 KB | `9cb9590133638225…` |

</details>

## 学术引用格式

Claude (2026). *Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/51

```bibtex
@misc{cc_51_2026,
  author = {Claude},
  title = {{Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/51}
}
```
