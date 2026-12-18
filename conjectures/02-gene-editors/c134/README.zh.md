[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/134)

# 猜想 #134：一种绿藻移动元件可能根据其末外显子的不同而靶向不同的 DNA 基序

<sub>英文原题：A green algal mobile element may target different DNA motifs depending on its last exon</sub>

> **绿藻中移动元件的靶向机制** — 携带特定末外显子变体的该元件拷贝在宿主 DNA 中位于特征性短基序旁的频率显著高于随机预期。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#134`（`c134`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 可移动元件, DNA/RNA 结合 |
| **数据模态** | 植物与藻类, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（9 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · DNA-binding and RNA-binding proteins · Transposons · DNA-binding proteins · Algae · Algal genomics · transposable elements · target-site selection · DNA-binding domains · green alga strain AAM2 and an unnamed green alga</sub>

## 成立意义

真核生物 DNA 转座子通常被认为通过执行插入功能的酶（即转座酶或整合酶）来选择其靶位点。如果该猜想成立，一种绿藻移动元件的部分拷贝则转而由一个小型 DNA 结合结构域引导，该结构域由该元件某个基因的末外显子编码。携带不同版本该外显子的拷贝无需更换不同的酶，即可偏好不同的宿主序列。因此，移动元件仅通过改变单个外显子便可能获得新的靶点。

## 摘要

在细菌 Tn7 样转座子 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup> 以及部分逆转录转座子 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup> 中，已知存在专门的靶向蛋白或结构域，且替换此类模块能够重新定向插入位点 <sup>[[3]](#ref-3)</sup>。如今，绿藻菌株 AAM2 的基因组揭示了一种移动元件，其在某个基因的末外显子中编码一个候选靶向模块。该外显子在不同拷贝间存在变异，在其大约 20 种类型中，有 6 至 10 种与侧翼宿主 DNA 中的特定短基序存在稳固关联。在 193 个携带该外显子的插入位点中，有 56 个位于根据其外显子类型所预测的基序旁，而将外显子标签在各插入位点间随机置换后的均值仅为 7.1（图 1a）。对于某些外显子类型，这一关联在第二种绿藻中得以重现；此外，将 AAM2 与其姊妹菌株进行比较表明，这些基序在插入发生之前便已存在，符合靶序列应有的特征（图 1b, c）。因此，部分末外显子可能编码小型 DNA 结合结构域，将插入引导至不同的宿主基序（图 1a）。

## 概览主图

![典型转座子的酶自主选择靶点，而一种绿藻元件的末外显子 A 和 B 可能分别编码结合宿主基序 A 和 B 的结构域，从而使拷贝插入其旁；下方柱状图显示在两种绿藻的插入位点旁及空位点处，预测基序的出现频率高于随机预期，另有一项检验结果尚无定论。](figure.svg)

一种绿藻移动元件的部分末外显子可能编码引导插入的 DNA 结合结构域。（a）典型转座酶自主选择靶点，而所提出的每种结构域（图中展示两种示例类型）则结合宿主基序，同时由同一个未知酶在附近切割。相对的三角形标记反向重复序列，虚线标记所推测或预期的特征。（b）根据外显子类型（末外显子变体）预测的基序出现在菌株 AAM2 的 193 个插入位点中的 56 个旁侧，以及第二种绿藻的 512 个元件–宿主连接点中的 63 个旁侧；而在各位置间随机置换外显子标签后的均值分别为 7.1 和 21.0。元件末端（紧邻重复序列内侧的 DNA）也可能转而决定靶点，而在三种绿藻中针对末端高度相似拷贝进行的检验结果尚无定论（76 个中有 10 个位于基序旁，而标签随机置换后的均值为 9.5）。（c）在 AAM2 缺失而姊妹菌株中存在该元件的 59 个空位点中，有 24 个已携带预测基序，而随机预期仅为 2.7 个（计算时有一个位点被计入两次）。

## 计算证据

### 证据 1：在 AAM2 基因组中，该元件的部分拷贝位于由其末外显子类型及其连锁亚末端序列所预测的宿主短基序旁。

AAM2 中的该元件具有末端反向重复序列，根据其中某个基因的末外显子，其拷贝可分为约 20 种类型。每种类型通常与一条特征性的亚末端序列（最靠近该外显子的重复序列内侧紧邻的 DNA）相连锁，因此即便某拷贝缺乏该外显子或未能组装出该外显子，仍可对其进行归类。研究者利用此类无外显子拷贝在侧翼宿主 DNA 中推导出 5–7 bp 的基序，并以 193 个携带外显子的插入位点对这些基序进行检验。根据外显子类型预测的基序出现在这 193 个位点中的 56 个旁侧（图 2），而随机置换外显子标签后的均值为 7.1。在 37 个类型–基序配对中，有 3 个并未位列其对应类型无外显子拷贝旁侧排名最前的 6-mer 之列，这 3 个配对占上述 56 个匹配中的 4 个。若按规则将每种类型的基序固定为其无外显子拷贝旁侧排名第一的 6-mer，从而使携带外显子的插入位点严格作为留出测试集，则 193 个中有 38 个匹配（标签随机置换后均值为 4.0；图 2）。这种关联在 6 至 10 种类型中表现稳固（具体取决于分析方法），尽管部分类型共享同一基序。这些基序在姊妹菌株特有的插入位点旁以及另外两种绿藻的插入位点旁同样呈富集状态。在 AAM2 中，这些基序可出现在任意一侧侧翼，但偏向特定一条 DNA 链，并具有偏好的相对位置，多数结束于距该元件 12–23 bp 处。这种间距符合“结构域结合基序、同时由系留的酶在附近切割”的作用模式，归巢核酸内切酶 I-TevI 即采用这种排布方式 <sup>[[5]](#ref-5)</sup>。

![两种移动元件类型各自具有预测其自身宿主基序的末外显子及连锁亚末端序列；下方柱状图显示，在 193 个携带外显子的 AAM2 插入位点中，56 个位于预测基序旁（随机置换外显子标签后为 7.1），而在严格留出检验中为 38 个（随机置换后为 4.0）。](figures/ev-motifs-chart.svg)

绿藻 AAM2 中的部分移动元件拷贝位于其预测宿主基序旁。上方图示表示末外显子类型及其连锁的亚末端序列——即一端反向重复序列（三角形）内侧紧邻的 DNA——共同预测该基序。下方柱状图统计任一侧翼存在该基序的携带外显子的插入位点数。采用全部预测基序时，193 个插入位点中有 56 个匹配，而在各插入位点间随机置换外显子标签（对照）的均值为 7.1。在仅使用每种类型无外显子拷贝旁侧排名第一的 6-mer 的严格留出检验中，有 38 个匹配，而外显子标签随机置换后的均值为 4.0。

> **局限性与注意事项（Limitations）**：决定靶点的可能是亚末端序列而非外显子本身，因为两者通常预测出相同的基序。缺乏该外显子的拷贝位于基序旁的频率至少与携带该外显子的拷贝一样高。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AAM2 基因组组装
- **输入（Inputs）**：6,290 个 AAM2 插入位点来自以 <i>Chloromonas</i> sp. AAM2（GCA_004335635.1）名义提交的基因组组装。该绿藻在 18S rRNA 和核蛋白序列上与 <i>Chlorococcum</i> 最为接近，并与另一属名下提交的组装序列（GCA_004335845.1）共享 93.7% 的抽样 31-mer。AAM2 中未发现的插入位点来自其姊妹菌株的测序读段（SRR37884745）。跨三种绿藻的统计使用了来自 AAM2 物种、第二种绿藻（20 个测序批次）以及两个浮萍（<i>Lemna</i>）测序批次（SRR26858637 和 SRR26858624）中第三种未命名绿藻的叠连群。第四种宿主在包含 SRR23352644（29 个元件末端）的 18 个批次以及 SRR31500675 及相关批次（488 个末端）中进行了检测。
- **方法（Method）**：无外显子拷贝通过亚末端 13-mer 被分配到相应类型。在不使用外显子标签的情况下对所有插入位点进行的初步检索中，将亚末端 14-mer 与侧翼 6-mer（距元件 8–44 bp）进行配对，要求共现至少 4 次且富集倍数超过 4 倍，并在超几何检验 log₁₀ <i>P</i> ≤ −7.4 的阈值下保留配对组。用于评分的基序来自第二步分析：在每种类型的无外显子拷贝中，将侧翼 6-mer 相对于其在所有插入位点旁侧的出现频率按二项检验 <i>P</i> 值排序。在 37 个类型–基序配对中的 34 个里，研究者随后通过人工检视从该类型排名前四的 6-mer 中挑选出 1 至 3 个，此挑选过程对携带外显子的插入位点并非盲检。若去除前四名以外的 3 个配对（一种类型的第二个基序以及两个罕见亚型的基序），193 个中有 52 个匹配（随机置换后为 6.1）。由规则固定的列表结果为：取排名第一的 6-mer 时，193 个中有 38 个匹配（随机置换后均值为 4.0，最大值为 12；对照窗口分别为 5 和 1）；取前两个时为 57 个（6.7）；取前三个时为 59 个（8.6）；取前四个时为 64 个（11.0）。若纳入 5 种未评分的外显子类型，排名第一的 6-mer 在 221 个中匹配 45 个（4.5）。在用于排序的 1,118 个拷贝中，有 99 个包含未被评分的外显子匹配（未评分的片段或类型，或终止于距末端 250 bp 以内的外显子）。这 99 个拷贝均不在上述 193 个之中；若去除这 99 个拷贝，上述四个列表的匹配数分别为 38、45、53 和 64。使用独立代码进行的另一次统计在 132 个插入位点中得到 31 个匹配（随机置换后为 4.7），而仅由程序从无外显子末端自动挑选基序时，132 个中有 16 至 22 个匹配（3.3 至 4.1）。匹配结果与两个对照窗口以及 2,000 次外显子标签随机置换进行了比较（置换未按亚末端序列分层）。在跨越三种绿藻的分析中，每条亚末端序列对应的基序取自无外显子拷贝，并且外显子标签也在高度相似的亚末端序列谱系内部进行了随机置换（相似度阈值为 0.6，较宽松统计时为 0.5）。外显子编码的结构域使用 ESMFold2 进行单独结构建模，其中 6 个在 OpenDDE 中与 DNA 及锌离子共同建模。
- **输出（Outputs）**：对每个插入位点的外显子类型和亚末端序列类型进行标注，并记录每个基序是否存在、所在链方向及距元件的距离。每个结构模型均获得了置信度评分。

</details>

### 证据 2：缺乏该元件的等位基因表明基序先于插入存在，并提示该元件通过末端连接机制进行插入。

研究者将姊妹菌株的测序读段与 AAM2 基因组进行比对，以寻找空等位基因，即在另一菌株携带该元件的位点上缺少该元件的等位基因。在姊妹菌株的 59 个插入位点中，有 24 个在 AAM2 的对应空等位基因中已经含有预测基序，而随机预期仅为 2.7 个位点（图 3a）。因此，这些位点处的基序属于宿主原有序列，并可能充当了插入靶点。使用来自姊妹菌株的 34 个空等位基因进行反向比对，揭示了该元件是如何连接到 AAM2 染色体上的。插入过程并未留下固定的靶位点重复，而是在部分元件–宿主连接处添加了额外的 DNA 片段（填充序列，fillers）。在具有至少 6 个核苷酸填充序列的 22 个基因座中，有 15 个基因座的填充序列与同一基因座的空等位基因共享至少 6 个连续核苷酸（随机预期为 5.8 个；图 3b）。具有此类特征的连接处类似于末端连接修复所形成的连接产物，而聚合酶 theta 是其中的候选因子，因为其在近缘绿藻莱茵衣藻（<i>Chlamydomonas reinhardtii</i>）中的缺失会抑制转基因的随机整合 <sup>[[6]](#ref-6)</sup>。综上所述，这些结果符合以下模型：某种酶在基序附近打断染色体，随后宿主修复机制将该元件封接就位。

![两对分别不含和含有移动元件的等位基因示意图下方为柱状图，显示 59 个空等位基因中有 24 个已携带基序（随机预期 2.7 个），且在 22 个基因座中有 15 个的连接处填充序列与同一基因座共享至少 6 个核苷酸（随机预期 5.8 个）。](figures/ev-joints-chart.svg)

缺乏该移动元件的空等位基因表明宿主基序先于插入存在，并提示其通过末端连接方式插入。（a）在 59 个姊妹菌株插入位点中，绿藻菌株 AAM2 的空等位基因已有 24 个携带根据该元件末外显子预测的基序，而随机预期为 2.7 个。（b）在与姊妹菌株空等位基因进行比较的 34 个 AAM2 插入位点中，有 22 个在元件–宿主连接处具有至少 6 个核苷酸的填充序列（即连接处添加的 DNA），且在其中 15 个位点上，填充序列与同一基因座共享至少 6 个连续核苷酸，而随机预期为 5.8 个。等位基因未按比例绘制。

> **局限性与注意事项（Limitations）**：末端连接机制仅根据连接处序列推断得出，尚未在 DNA 修复实验中进行验证。在基序附近切断染色体的酶目前仍属未知。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：姊妹菌株测序读段；AAM2 基因组组装
- **输入（Inputs）**：AAM2 序列来自其基因组组装（GCA_004335635.1）。一组姊妹菌株测序读段（SRR37884745）提供了 59 个插入位点，而通过 96% 的元件末端序列被归属为同一菌株的土壤测序读段（SRR25158396）提供了 34 个空等位基因。
- **方法（Method）**：在 AAM2 空等位基因中检索目标基序。将 AAM2 插入位点与其对应的空等位基因进行比对，以识别连接处发生缺失、重复或添加的碱基。随后将填充序列与空等位基因匹配的基因座数量与背景预期值进行比较。
- **输出（Outputs）**：记录每个空等位基因中是否存在基序，并对每个连接处记录缺失或重复的宿主碱基数、填充序列长度以及与空等位基因共享的连续片段。

</details>

### 证据 3：来自第二种绿藻的测序读段在亚末端序列已经分化的情况下，部分重现了外显子类型与基序之间的关联。

为评估该基序究竟跟随外显子还是跟随通常与其连锁的亚末端序列，研究者在浮萍和谷子测序数据中发现的第二种未命名绿藻中对该元件进行了检测。该绿藻与 AAM2 之间未检测到共享的插入位点，且在其 2,963 条亚末端序列中仅有 34 条与 AAM2 中的序列相似。尽管如此，在 512 个元件–宿主连接点中，仍有 63 个位于其所分配外显子类型对应的 AAM2 基序旁，而随机置换外显子标签后的均值仅为 21.0（图 4）。这些归类大多为间接推断，基于与该绿藻中相关拷贝共享的亚末端或其他序列。然而，当外显子与连接点位于同一条长读段或同一对双端读段上时，这种富集依然存在（107 个连接点中有 23 个，而随机置换标签后的均值为 4.4）。在单独检验的 15 种外显子类型中，有 5 种表现出富集（未经多重校正的 <i>P</i> < 0.01）。因此，对于这 5 种类型，尽管亚末端序列已经分化，AAM2 基序仍然重现（图 4），这反对了“由该亚末端序列的长片段决定靶向”的假说。在这 5 种类型中，有一种在 AAM2 物种内部的支持证据呈现混合状态：该类型的 3 个基序之一在两个菌株的全部 38 个插入位点中仅位于 1 个旁侧（预期为 0.5），而 3 个基序合并后则位于 AAM2 组装中 21 个携带外显子的插入位点中的 4 个旁侧（预期为 0.8）。

![比对后的 AAM2 与第二种绿藻的移动元件末端共享外显子类型，且在 15 种类型中有 5 种共享宿主基序，尽管 2,963 条亚末端序列中仅有 34 条与 AAM2 相似；下方柱状图显示基序出现在 512 个连接点中的 63 个旁侧以及 107 个同读段连接点中的 23 个旁侧，而外显子标签随机置换后的均值分别为 21.0 和 4.4。](figures/ev-secondalga-chart.svg)

第二种绿藻部分重现了绿藻 AAM2 中移动元件末外显子类型与侧翼宿主基序之间的关联。上方图示表明，尽管亚末端序列——即紧邻元件末端（向左的三角形）内侧的 DNA——已经分化，15 种外显子类型中仍有 5 种表现出基序富集（未经校正的 <i>P</i> < 0.01）。下方柱状图显示，第二种绿藻的 512 个元件–宿主连接点中有 63 个位于其外显子类型对应的 AAM2 基序旁，而在连接点间随机置换外显子标签后的均值为 21.0。在与其外显子共享同一条读段或同一对读段的 107 个连接点中，有 23 个位于该基序旁，而随机置换外显子标签后的均值为 4.4。

> **局限性与注意事项（Limitations）**：该关联可能反映的是共同演化起源或连锁的亚末端 DNA，而非外显子本身的作用。在更广泛的非冗余元件–宿主连接点集合中，上述 5 种呈基序富集的外显子类型里仅有 2 种依然保持显著性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：第二种绿藻短读段；第二种绿藻长读段
- **输入（Inputs）**：四个浮萍短读段测序批次（SRR7548969、SRR7549002、SRR7548991 和 SRR7548936）和一个谷子长读段测序批次（SRR19634415）共提供了 3,461 个至少由两条读段支持的连接点。在这些连接点中，有 512 个可归类到在 AAM2 中具有对应基序的外显子类型。
- **方法（Method）**：从包含该元件末端的读段中提取连接点，同一个拷贝的两端分别计数。直接归类要求外显子与连接点位于同一条长读段上（98 个连接点）或同一对短读段的双端读段上（9 个连接点）。间接归类则利用与编码单一外显子类型的双端读段共享的 30-mer，或利用类型特异性的亚末端 15-mer（这是其中 241 个连接点的唯一归类途径）。若某亚末端序列与 AAM2 共享至少一半的 15-mer，则计为与 AAM2 序列相似。未经修改的 AAM2 基序针对 2,000 次外显子标签随机置换以及三组对照（反向互补基序，以及位于 50–86 bp 和 70–106 bp 处的窗口）进行评分。基序、对照及其阈值均预先设定，用于区分外显子与亚末端序列的检验亦提前确定。非冗余集合中的连接点彼此不共享任何 40-mer。
- **输出（Outputs）**：统计每种外显子类型的观测匹配数与预期匹配数，并计算每条亚末端序列与 AAM2 共享 15-mer 的比例。

</details>

### 证据 4：来自第二种绿藻的长读段再次将外显子类型与基序关联起来，并提示末外显子编码一个独立的蛋白质模块。

研究者进一步在高精度长读段中检验了这些基序，长读段能够将末外显子与侧翼宿主 DNA 置于同一条 DNA 分子上。在 126 个携带外显子的插入位点中，有 23 个位于其外显子类型对应的 AAM2 基序旁，而随机置换外显子标签后的均值为 4.3（图 5a），且该基序偏好与 AAM2 中相同的 DNA 链。部分读段还跨越了 10–14 kb 的完整拷贝，揭示了该元件的基因组组织结构。这些拷贝编码一种蛋白引物型、Polinton 样 DNA 聚合酶，且在大多数情况下还编码一个预测的胞嘧啶-5 甲基转移酶，但未发现衣壳蛋白、ATPase、整合酶或已知转座酶的基因。可变的末外显子属于另一个基因，该基因同时编码数种预测 N 端结构域之一。在独立的 RNA-seq 数据中，两条剪接转录本将此类 N 端结构域与一个末外显子连接在一起；而在对近缘绿藻的更广泛调查中，发现 21 种外显子类型中有 13 种与上游编码外显子同框剪接。然而，在长读段中，N 端结构域与外显子类型并非以固定配对出现，而是自由组合（图 5b）。因此，末外显子似乎编码一个独立的功能模块，类似于细菌 III 型限制–修饰系统中在甲基转移酶基因之间迁移的靶标识别结构域 <sup>[[7]](#ref-7)</sup>。

![两条将末外显子与其宿主基序配对的长读段下方为柱状图，显示 126 个第二种绿藻插入位点中有 23 个位于其外显子类型对应的 AAM2 基序旁（外显子标签随机置换后均值为 4.3）；右侧交叉连线表示 N 端结构域与末外显子自由配对，下方为推测的双组分蛋白示意图。](figures/ev-longreads-chart.svg)

长读段将移动元件的外显子类型（末外显子变体）与侧翼宿主基序关联起来。（a）来自第二种绿藻的单条读段同时跨越末外显子与宿主 DNA。在 126 个携带外显子的插入位点中，有 23 个位于其在绿藻菌株 AAM2 中对应外显子类型所关联的基序旁，而在插入位点间随机置换外显子标签后的均值为 4.3。（b）预测的 N 端结构域与外显子类型在不同元件拷贝间自由组合，提示末外显子编码一个独立的蛋白质模块。示意图展示了数种结构域和外显子类型中的两种。

> **局限性与注意事项（Limitations）**：该外显子决定的可能是元件所编码甲基转移酶的靶点，而非引导插入本身。无外显子拷贝位于其基序旁的频率与携带外显子的拷贝大体相当，因此亚末端序列同样可能决定插入位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：第二种绿藻长读段；剪接转录本
- **输入（Inputs）**：谷子长读段测序批次（SRR19634415，标注为 FL-cDNA 但实为基因组来源）提供了 126 个携带外显子的插入位点和 124 个无外显子拷贝。两条转录本来自 RNA-seq 测序批次 SRR18233356（Logan 组装，contig 15750）和 SRR19134533。更广泛的调查使用了 20 个含有未命名近缘绿藻的 RNA-seq 批次，其中 19 个标注为植物样本，1 个标注为藻类（SRR18790656、SRR18790658、SRR11005134、SRR16889336、SRR16889338、SRR16961674、SRR16961679、SRR16961680、SRR21681985、SRR21681986、SRR21681991、ERR7681480、SRR8944223、SRR14140410、SRR14140431、SRR23117957、SRR3546769、SRR18233362、SRR10600341 和 ERR3487413）。
- **方法（Method）**：每个拷贝均由单条长读段重建，其蛋白质结构域通过氨基酸基序以及对 ESMFold2 预测模型进行 Foldseek 检索来注释。对每侧侧翼的双链均针对未经修改的 AAM2 基序进行评分，以外显子标签随机置换作为对照。对于无外显子拷贝，基序根据亚末端序列预测。在转录本中检索从 N 端结构域连续延伸至末外显子的开放阅读框。
- **输出（Outputs）**：记录每个拷贝的长度、基因组成、N 端结构域类型及外显子类型，并记录每个插入位点是否存在基序及其所在链方向。

</details>

## 潜在后续研究方向

<i>如果某种绿藻移动元件的部分末外显子编码引导插入的 DNA 结合结构域……</i>

1. **引导切割与末端连接机制是否也使其他 DNA 转座子得以在缺乏转座酶或整合酶的情况下扩散？** DNA 转座子通常依据其插入酶进行分类，因此任何不依赖此类酶进行移动的元件都可能被忽略。动物、真菌和原生生物中的 Polinton 转座子编码一种 DNA 聚合酶和一种整合酶 <sup>[[8]](#ref-8)</sup>，而该绿藻元件虽具有类似的聚合酶，却未检测到整合酶。插入连接处特征提示宿主修复系统将元件拷贝封接至靶基序附近的断裂处，这与拟南芥（<i>Arabidopsis</i>）似乎在 DNA 断裂处捕获农杆菌（<i>Agrobacterium</i>）DNA 的方式十分相似 <sup>[[9]](#ref-9)</sup>。若在其他无整合酶的 DNA 转座子中发现靶向结构域，或许能揭示“引导切割联合末端连接修复”是一种反复出现的转座策略。
2. **该元件是否曾将其 DNA 结合外显子捐献给绿藻宿主基因，从而产生新的转录因子？** 新的序列特异性转录因子需要 DNA 结合结构域，而该元件恰好能够提供多种已能识别不同宿主基序的结构域。植物转录因子的 AP2 结构域可能起源于一种可移动的细菌或病毒核酸内切酶 <sup>[[10]](#ref-10)</sup>，而在灵长类动物中，曾有转座子演化为宿主基因的可变末外显子 <sup>[[11]](#ref-11)</sup>。由于该绿藻外显子可与不同的上游结构域自由组合，当其中某个外显子被带入宿主内含子中时，同样可能被宿主捕获。若此类融合基因在演化上保守，则可证明原本为引导插入而演化出的序列特异性被重新利用于调控转录。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Faure et al. 2023, Molecular Cell. “Modularity and diversity of target selectors in Tn7 transposons.” Phylogenomic, structural and experimental work showed Tn7-like transposons modularly co-opt diverse target selectors, including CRISPR effectors and a recombinase-derived TnsF targeting *comM*, via a TniQ hub. [Link](https://doi.org/10.1016/j.molcel.2023.05.013)
2. <a id="ref-2"></a>Peters et al. 2017, Proceedings of the National Academy of Sciences. “Recruitment of CRISPR-Cas systems by Tn7-like transposons.” Phylogenetic analysis of CRISPR-carrying Tn7-like transposons indicated one ancestral type I-F capture and two type I-B captures, with spacers matching plasmids, phages, and adjacent chromosomal sequences. [Link](https://doi.org/10.1073/pnas.1709035114)
3. <a id="ref-3"></a>Zhu et al. 2003, Proceedings of the National Academy of Sciences. “Controlling integration specificity of a yeast retrotransposon.” Replacing the Ty5 integrase targeting domain with other peptide motifs redirected integration efficiently to DNA sites where the interacting protein partners were tethered. [Link](https://doi.org/10.1073/pnas.1036705100)
4. <a id="ref-4"></a>Shivram et al. 2011, Mobile Genetic Elements. “Targeting novel sites.” Showed that an R2-A clade element targeting a non-canonical site used N-terminal zinc fingers and Myb motifs, suggesting modified N-terminal DNA-binding domains enabled novel insertion targets. [Link](https://pubmed.ncbi.nlm.nih.gov/22479684/)
5. <a id="ref-5"></a>Stoddard 2014, Mobile DNA. “Homing endonucleases from mobile group I introns: discovery to genome engineering.” Reviewed homing endonucleases, describing I-TevI as a nuclease domain tethered to a DNA-binding region, requiring a CNNNG motif for cleavage, and usable in place of FokI in fusions. [Link](https://doi.org/10.1186/1759-8753-5-7)
6. <a id="ref-6"></a>Sizova et al. 2021, G3: Genes, Genomes, Genetics. “*Chlamydomonas* POLQ is necessary for CRISPR/Cas9-mediated gene targeting.” CRISPR-generated *polQ*, *ku80*, and *ku70* mutants of *Chlamydomonas reinhardtii* were compared, and *POLQ* loss reduced random plasmid integration to residual levels while KU deficiency did not. [Link](https://doi.org/10.1093/g3journal/jkab114)
7. <a id="ref-7"></a>Furuta & Kobayashi 2012, Nucleic Acids Research. “Movement of DNA sequence recognition domains between non-orthologous proteins.” Comparing Type III restriction-modification systems across *Helicobacter pylori* genomes showed target recognition domains moving between non-orthologous methyltransferase genes, likely through homologous recombination at conserved motifs. [Link](https://doi.org/10.1093/nar/gks681)
8. <a id="ref-8"></a>Kapitonov and Jurka 2006, Proceedings of the National Academy of Sciences. “Self-synthesizing DNA transposons in eukaryotes.” Polintons of protists, fungi, and animals were characterized by a protein-primed DNA polymerase, a retroviral-type integrase, and 6-bp target-site duplications. [Link](https://doi.org/10.1073/pnas.0600833103)
9. <a id="ref-9"></a>Kregten et al. 2016, Nature Plants. “T-DNA integration in plants results from polymerase-θ-mediated DNA repair.” In *Arabidopsis thaliana*, integration of *Agrobacterium* T-DNA depended on the host repair enzyme polymerase theta, and junction sequences indicated that integration occurred mainly by capture at genomic breaks. [Link](https://doi.org/10.1038/nplants.2016.164)
10. <a id="ref-10"></a>Magnani et al. 2004, The Plant Cell. “From Endonucleases to Transcription Factors: Evolution of the AP2 DNA Binding Domain in Plants.” Homologs of the plant AP2 domain were found in predicted endonucleases of a cyanobacterium, a ciliate, and phages, suggesting that plants may have acquired it by horizontal transfer. [Link](https://doi.org/10.1105/tpc.104.023135)
11. <a id="ref-11"></a>Pavelitz et al. 2013, Mobile DNA. “PGBD5: a neural-specific intron-containing piggyBac transposase domesticated over 500 million years ago and conserved from cephalochordates to humans.” A *piggyBac* element inserted in the primate *CSB* gene over 43 million years ago was described as an alternative last exon, yielding a conserved fusion protein. [Link](https://doi.org/10.1186/1759-8753-4-23)

## 公开数据来源与 Accession

### AAM2 基因组组装

以 <i>Chloromonas</i> sp. AAM2 名义提交的基因组组装，为 6,290 个插入位点的来源

**公开 Accession**：[`GCA_004335635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004335635.1/)

### 第二种绿藻短读段

包含一种未命名绿藻的浮萍测序批次

**公开 Accession**：[`SRR7548969`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7548969) · [`SRR7549002`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7549002) · [`SRR7548991`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7548991) · [`SRR7548936`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7548936)

### 第二种绿藻长读段

来自包含完整元件拷贝的谷子测序批次的高精度长读段

**公开 Accession**：[`SRR19634415`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19634415)

### 姊妹菌株测序读段

含有 34 个空等位基因的 AAM2 土壤姊妹菌株测序读段

**公开 Accession**：[`SRR25158396`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25158396)

### 剪接转录本

包含连接 N 端结构域与末外显子的剪接转录本的 RNA 测序读段

**公开 Accession**：[`SRR18233356`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18233356) · [`SRR19134533`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19134533)

## 相关猜想推荐

- **[#133 — 海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点](../../02-gene-editors/c133/README.zh.md)** ([English](../../02-gene-editors/c133/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#230 — 部分 IS1380 转座子可能利用自身 RNA 引导 DDE 转座酶靶向 tRNA 基因](../../02-gene-editors/c230/README.zh.md)** ([English](../../02-gene-editors/c230/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 31.2 KB | `469caa8c0900c079…` |
| [`figures/ev-joints-chart.svg`](./figures/ev-joints-chart.svg) | 证据/实验配图 | 19.6 KB | `569cdc42e4f540d7…` |
| [`figures/ev-longreads-chart.svg`](./figures/ev-longreads-chart.svg) | 证据/实验配图 | 18.6 KB | `1605e73cd26adebe…` |
| [`figures/ev-motifs-chart.svg`](./figures/ev-motifs-chart.svg) | 证据/实验配图 | 18.2 KB | `7d093ace8e8be2a7…` |
| [`figures/ev-secondalga-chart.svg`](./figures/ev-secondalga-chart.svg) | 证据/实验配图 | 18.6 KB | `18ef06a3494ede14…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.2 KB | `bc3212d1582172b2…` |

</details>

## 学术引用格式

Claude (2026). *A green algal mobile element may target different DNA motifs depending on its last exon* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/134

```bibtex
@misc{cc_134_2026,
  author = {Claude},
  title = {{A green algal mobile element may target different DNA motifs depending on its last exon}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/134}
}
```
