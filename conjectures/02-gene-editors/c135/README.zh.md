[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/135)

# 猜想 #135：部分昆虫 Helitron 转座酶可能通过模块化密码识别其转座子的 5′ 端

<sub>英文原题：Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code</sub>

> **昆虫 Helitron 中一种可能的 DNA 识别密码** — 一种转座酶可能遵循简单规则读取 DNA，从而影响哪些转座子能够发生跳跃。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#135`（`c135`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 可移动元件, DNA/RNA 结合 |
| **数据模态** | 动物, 蛋白质, 进化, 基因组, DNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 4 个数据来源（39 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · DNA-binding and RNA-binding proteins · Transposons · DNA-binding proteins · Repeat proteins · Tandem repeats · Insects · Mobile DNA · Molecular evolution · Helitrons · Protein-DNA recognition · Helitrons of moths, true bugs, and a few spiders</sub>

## 成立意义

除锌指蛋白（zinc fingers）和 TAL 效应蛋白（TAL effectors）外，目前已知能通过模块化密码（modular code）读取 DNA 的蛋白质寥寥无几。若该猜想成立，部分昆虫 Helitron 转座酶便会采用此类密码，即利用连续排列的蛋白质单元去读取其转座子一端连续排列的 DNA 重复序列。由于这些蛋白单元和 DNA 重复序列在各个 Helitron 拷贝之间均存在变异，该密码可能会影响哪些拷贝发生移动。如此一来，酶与其 DNA 靶标就会遵循一条简单的规则协同演化。实质上，这些转座子相当于同时携带了 DNA 特征标记以及读取该标记的工具。

## 摘要

一种重构的蝙蝠 Helitron 需要其 5′ 端才能完成转座 <sup>[[1]](#ref-1)</sup>，而昆虫 Helitron 在该端附近可携带四碱基串联重复序列 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。现有基因组组装结果显示，转座酶中由 15 个氨基酸残基组成的单元阵列通常能够预测此类重复序列的碱基组成。在特定位点含有组氨酸（His）的单元可预测对应重复序列的第三个碱基为 G（CTGA），而含有天冬酰胺（Asn）的单元则预测为 C（CTCA；图 1a）。研究者在未用于推导该规则的 156 个 Helitron 家族中验证了这一规则，这些家族均同时包含两种单元类型，且单元数目与重复序列数目相近。结果在其中 90 个家族中全部预测均正确，而将单元顺序随机打乱作为对照时仅为 21 个。此外，当来自不同物种的近缘 Helitron 具有不同的单元阵列时，其重复序列的差异通常与该规则的预测一致（图 1b, c）。因此，部分昆虫 Helitron 转座酶可能正是通过这一阵列识别其转座子的 5′ 端，大约以一个单元对应一个重复序列的方式区分 G 与 C。

## 概览主图

![在转座酶结合其 5′ 端的蝙蝠 Helitron 旁，一种昆虫 Helitron 转座酶通过虚线标示的推测接触位点，将 His 与 Asn 单元分别与自身 CTGA 和 CTCA 重复序列中的 G 和 C 一一对应；柱状图显示，在 156 个家族中有 90 个全部预测正确（打乱对照为 21 个），且在 107 对近缘配对中有 88 对的重复序列随单元同向变化，仅有 2 对反向变化。](figure.svg)

部分昆虫 Helitron 转座酶可能通过 15 残基单元识别其转座子的 5′ 端。(a) 在一种蝙蝠转座酶的结构中，其他区域与转座所需的转座子 5′ 端碱基发生接触（该转座酶的单元区域尚未解析）。在昆虫中，组氨酸（His）单元预测连续四碱基 DNA 重复序列的第三个碱基为 G，而天冬酰胺（Asn）单元预测为 C。图中以一种蝴蝶的模式为例展示该规则，单元按从末位到首位的顺序排列于其共有序列下方；箭头表示编码转座酶的基因；虚线标示推测的结合关系。(b) 该规则在未用于规则推导的 156 个 Helitron 家族中接受了验证，这些家族均同时含有两种单元类型，且单元数目与重复序列数目相近。其中 90 个家族的所有预测均正确，而将相同单元随机打乱作为对照时仅为 21 个。(c) 在具有不同单元阵列的 107 对跨物种近缘 Helitron 中，有 88 对的重复序列主要按预测方向变化，仅有 2 对主要呈相反方向变化。

## 计算证据

### 证据 1：留出法测试的基因组组装表明，转座酶中单元的排列顺序可在超过半数的可检验 Helitron 家族中预测 5′ 端 DNA 重复序列。

部分节肢动物 Helitron 的转座酶在其核酸酶结构域的 N 端含有一段由 15 残基单元构成的阵列。这些单元主要分为两类，其第 4 位残基分别为 His 或 Asn；相应地，转座子 5′ 端的四碱基重复序列也主要分为两类，第 3 位碱基分别为 G 或 C。基于训练集基因组组装推导出的规则将单元与重复序列联系起来：将最后一个单元与第一个重复序列对齐时，His 预测 G，Asn 预测 C（图 2a）。在从该训练集中留出的 548 个 Helitron 家族中，有 156 个属于可检验家族，因为它们同时含有两种单元类型且长度匹配（单元数目与重复序列数目相近）。在这 156 个家族中，有 90 个家族的单元阵列与其自身的 5′ 端完全匹配，即每一项预测均正确。相比之下，当将单元随机打乱时仅有 21 个家族匹配，而将单元顺序反转时仅有 17 个匹配（图 2b）。这一结果在 2026 年新发布的基因组组装中得到重复验证：在另外 79 个可检验家族中有 52 个匹配（打乱后仅为 10 个）。该规则约每四个碱基对应一个单元的间距特征，与 STPR <sup>[[4]](#ref-4)</sup> 相似——STPR 是一种已在类 Helitron 元件中得到注释的 DNA 结合结构域 <sup>[[5]](#ref-5)</sup>。然而，家蚕 STPR 单元主要读取 DNA 构型（DNA shape）<sup>[[4]](#ref-4)</sup>，而每个 His 或 Asn 单元则像 TAL 效应蛋白密码 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup> 那样直接预测单个碱基。

![在展示 His 与 Asn 单元按天然顺序而非打乱顺序与 DNA 重复序列中的 G 和 C 对齐的示例旁，柱状图显示：在 156 个留出验证的 Helitron 家族中，按天然单元顺序有 90 个匹配，而打乱和反转对照分别为 21 个和 17 个；在来自 2026 年组装数据的 79 个家族中，有 52 个匹配，而打乱对照为 10 个。](figures/ev-blind-chart.svg)

在同时包含 His 与 Asn 单元且单元数目与重复序列数目相近的可检验 Helitron 家族中，转座酶单元排列顺序可在半数以上家族中预测 5′ 端 DNA 重复序列。(a) 从末位到首位读取时，每个 15 残基单元预测一个重复序列的第 3 位碱基；匹配指全部预测均正确。(b) 在从训练集中留出的 156 个可检验家族中，按天然顺序有 90 个匹配，而将相同单元随机打乱或反转顺序的对照分别仅有 21 个和 17 个匹配。在 2026 年发布的组装数据中，另外 79 个家族中有 52 个匹配，而打乱对照仅有 10 个匹配。

> **局限性与注意事项（Limitations）**：蛋白与 DNA 的结合尚未经过实验验证，因此这些单元也可能仅与重复序列存在相关性而并非真正识别它们。若将序列受损的拷贝以及不符合“每单元对应一重复序列”的拷贝也纳入统计，每个家族中仅有 32% 的 5′ 端符合预测。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank 基因组组装；NCBI RefSeq 基因组组装
- **输入（Inputs）**：来自 NCBI GenBank 和 RefSeq 的真核生物基因组组装，划分为训练集（3,899 个组装）和留出测试集（2,773 个组装）。留出家族（即在训练集中没有任何成员的家族）包含 4,914 个属于主类群 Helitron1 的元件。除少数蜗牛外，几乎所有含该单元的物种均为节肢动物（昆虫、蜘蛛以及一种水虱）。2026 年数据集发布于 2 月至 11 月之间，涵盖 2,073 种无脊椎动物（每种 1 个组装），其中除两个物种外均未出现在训练集和测试集中。另有 10 组天然单元阵列及其对应末端用于结构建模。
- **方法（Method）**：使用自定义程序在六框翻译序列中检索单元（共有序列为 PEV[H/N]RAAVKKYQQKH），并仅基于 DNA 序列独立识别重复序列。依据阵列下游紧邻的结构域（共享 50% 的氨基酸 4-mer）将元件聚为家族，每个家族仅计一次。在具有 5′ 端重复序列的 359 个留出家族中，有 237 个为长度匹配家族，即重复序列数目等于单元数目或比其多一个。单元与重复序列在无滑动的条件下对齐，从宽松识别的首个重复序列（NNSA）起始，且在其后第 3 个残基为 Thr 的 Asn 被设定为预测 G。在另一项独立计数中，采用该对齐方式可预测 51 个家族中的 34 个，而若从首个 CTSA 重复序列开始计数则仅预测 33 个家族中的 14 个（随机期望分别约为 5 个和约 4 个）。规则、程序和阈值均预先设定，且规则未经修改直接应用于 2026 年数据集。结构通过 ESMFold2 在无多序列比对（without alignments）条件下建模，对照包括序列反转和 G/C 互换的末端。
- **输出（Outputs）**：每个家族中各个单元的可变残基、每个重复序列的第 3 位碱基，以及被正确预测的碱基比例。

</details>

### 证据 2：节肢动物基因组组装表明，单元对长度匹配 5′ 端的预测能力优于最近缘同源体的末端，并提示单元与重复序列在物种间协同变化。

为检验单元与重复序列之间的匹配是否仅仅源于共同祖先（shared descent），研究者同时使用每条 Helitron 自身的单元阵列以及其近缘体的 5′ 端来预测其重复序列。在 109 个留出且长度匹配的家族（其中部分彼此存在亲缘关系）中，自身单元阵列在 70 个家族中正确预测了所有计分重复序列。相比之下，最近缘同源体的末端最多仅在 19 个家族中成功预测；甚至从三个近缘家族中专门挑选与观测重复序列最契合的最佳末端，最多也仅在 53 个家族中成功（图 3a）。在 2026 年发布组装数据的长度匹配家族中，自身单元阵列同样保持了这两项优势。由此可见，只要满足末端长度匹配且家族界定较窄，这些匹配程度便超出了单纯由共同祖先所能解释的范围。此外，预测能力高度集中于单一残基位点：His/Asn 位点可预测 88% 的重复序列第 3 位碱基，而单元中的其他位点最高仅达 55%。另一项旨在检验阵列改变时重复序列是否随之变化的测试，选取了在转座酶系统发育树上相邻但具有不同阵列的 107 对跨物种 Helitron。结果显示，在 88 对中重复序列按规则预测方向变化（His 对应 G，Asn 对应 C），而与规则相反的仅 2 对（图 3b）。这一结果提示单元与重复序列呈协同变化，正如植物 VANC 蛋白 <sup>[[8]](#ref-8)</sup> 和双生病毒 Rep 蛋白 <sup>[[9]](#ref-9)</sup> 被认为与其 DNA 靶标协同演化一样。

![两张柱状图（各自上方附有对应检验的示意图）显示：在 109 个长度匹配家族中，Helitron 自身的单元在 70 个家族中预测对了全部计分 5′ 端重复序列，而最近缘同源体的末端最多仅预测对 19 个，三个近缘家族中的最佳末端最多仅预测对 53 个；在 107 对跨物种配对中，有 88 对的重复序列随单元预测方向变化，仅有 2 对呈相反方向变化。](figures/ev-kin-chart.svg)

Helitron 转座酶单元（15 残基片段）可预测 5′ 端 DNA 重复序列，并可能与之协同变化。组氨酸预测重复序列的第 3 位碱基为 G，天冬酰胺则预测为 C。(a) 在 109 个界定较窄且长度匹配的家族（单元数目与重复序列数目相近）中，家族自身的单元在 70 个家族中正确预测了全部计分重复序列；而共同祖先对照（最近缘同源体的 5′ 端以及三个近缘家族中最匹配的末端）分别最多仅在 19 个和 53 个家族中成功。(b) 在具有不同单元的 107 对跨物种近缘 Helitron 中，有 88 对的重复序列主要按预测方向变化，仅有 2 对主要呈相反方向变化。

> **局限性与注意事项（Limitations）**：共遗传（coinheritance）无需蛋白识别也能解释这些匹配，因为重组过程可能会使单元与重复序列一起转移。即使在含有其他氨基酸的单元中，His/Asn 密码子的第一位核苷酸通常也能预测重复序列，这可能暗示起作用的是 DNA 本身而非蛋白质。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 节肢动物基因组组装
- **输入（Inputs）**：来自训练集（1,971 个）与测试集（2,418 个）共 4,389 个节肢动物组装以及 2026 年发布的 2,073 个组装中的 Helitron1 元件。转座酶系统发育树基于从 416 个组装中提取的 1,350 个不同的长度匹配元件构建。
- **方法（Method）**：在对训练集和测试集组装的另一项独立分析中，自定义程序根据阵列下游的结构域对近缘体进行排序，且每个家族仅计一次。同时还测试了单元中的其他残基位点及各个编码核苷酸对第 3 位碱基的预测能力。在基于氨基酸 3-mer 构建的平均连接（average-linkage）树上，在不知晓重复序列的情况下挑选具有等长但不同阵列且无共享分支的配对。若一对中符合规则的变化多于违背规则的变化，则计为遵循规则。主要检验项目与阈值均预先设定，而配对分析、打乱重复序列、异种近缘体以及其他氨基酸的分析属于探索性分析。
- **输出（Outputs）**：分别由单元阵列及各近缘体末端完全预测成功的家族数；重复序列按规则或违背规则发生变化的配对数。

</details>

### 证据 3：在基因组组装中，约半数完整 Helitron 拷贝的单元与重复序列相互匹配，且匹配现象在已发生扩增的拷贝中显著富集。

在 1,075 个具有完整转座酶基因的 Helitron 拷贝中，55% 编码的单元阵列能够正确预测自身 5′ 端的每一个计分重复序列从而实现匹配，而在家族间互换末端时匹配率仅为 9%（图 4a）。为检验匹配是否与拷贝扩增相关，研究者在每个基因组中按“单元阵列—末端”组合对年轻的完整拷贝进行分组。在已扩增至两个或更多基因座的组合中，匹配占比达 60%，而在仅存在于单一基因座的组合中仅占 35%（图 4b）。然而，自身匹配的组合并未表现出优于“其末端与同基因组中近缘拷贝的单元阵列相匹配”的组合的优势；因此，近缘拷贝之间可能互相利用彼此的转座酶，尽管这一点尚待检验。在自身缺乏转座酶的非自主拷贝（nonautonomous copies）中，5′ 端似乎同样重要。在 507,000 个此类拷贝中，破坏重复序列的突变扩散至其他基因座的频率低于位于重复序列下游的突变（比值比 odds ratio 为 0.30）；而在由宿主复制而非转座产生的重复拷贝中，这种缺失现象微弱或不存在（比值比为 0.84–1.05）。综合来看，这些结果提示匹配会在拷贝扩增过程中不断富集，且完整的重复序列（或总体而言的 5′ 端）为转座所必需。

![两张柱状图（每根柱子下方附有对应情形的示意图）显示：在 1,075 个完整 Helitron 拷贝中，有 55% 与自身 5′ 端匹配，而家族间互换末端的对照仅为 9%；在位于两个及以上基因座的“阵列—末端”组合中有 60% 匹配，而位于单一基因座的组合中仅为 35%。](figures/ev-copies-chart.svg)

约半数完整 Helitron 拷贝的转座酶单元与 5′ 端重复序列相匹配，且在已扩增拷贝中匹配更为常见。所谓匹配，是指 15 残基单元阵列正确预测了每一个计分重复序列的第 3 位碱基（以对勾标示），其中组氨酸预测 G，天冬酰胺预测 C。(a) 在 1,075 个具有完整转座酶基因的拷贝中，55% 与自身末端匹配，而与另一家族末端匹配的仅占 9%（互换对照）。(b) 将 59 个“基因组内单一家族”组（共 26 个家族）中的年轻完整拷贝（与同基因组近缘拷贝的序列分歧度不超过 1%）按单元阵列与末端分组；在这些组合中，位于多个基因座（已扩增）的组合有 60% 匹配，而位于单一基因座（对照）的组合仅有 35% 匹配。

> **局限性与注意事项（Limitations）**：匹配也可能仅反映转座酶基因与其 5′ 端之间的共同祖先关系，而非分子识别。在非自主拷贝中，并未观察到预期中会破坏匹配的 G/C 碱基替换的耗竭现象，尽管该检验的统计检验力有限。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank 基因组组装；NCBI RefSeq 基因组组装；鳞翅目基因组组装
- **输入（Inputs）**：来自 NCBI GenBank 和 RefSeq 的 6,672 个组装中的 Helitron 拷贝。在 215 个组（每组对应一个基因组中的一个家族，共涵盖 120 个家族）中比较了近缘拷贝，其中 59 个组（26 个家族、50 个物种）用于评估扩增情况。507,000 个非自主拷贝来源于 493 个物种，同时也在鳞翅目基因组中检验了非自主拷贝的末端。
- **方法（Method）**：若转座酶基因至少包含 300 个未中断密码子，则计为完整基因。这 1,075 个拷贝未按长度过滤，但判定匹配仍要求单元数与重复序列数相近，且互换对照的末端具有相同的长度与 G 碱基数。在每个基因组内比较同一家族的拷贝，并依据其侧翼 DNA 区分不同基因座。根据转座酶 DNA 序列识别最亲近的拷贝，并在其单元阵列存在差异处计分匹配情况。采用剔除各家族最常见组合后的 Mantel–Haenszel 估计评估匹配优势。若不同基因座上的近缘拷贝共享某一突变，则判定该突变已发生扩散。预期匹配率以及否定“逐单元识别”的判定标准均预先设定。
- **输出（Outputs）**：与自身末端匹配的完整拷贝比例，以及各家族中按基因座数量统计的匹配组合比例。

</details>

### 证据 4：长读长测序直接在一种蛾类中展示了相互匹配的单元与重复序列，并在一种蝴蝶中将近期 Helitron 活跃迹象与多种预测重复模式之一联系起来。

单条 PacBio HiFi 读长（read）即可同时跨越 Helitron 的 5′ 端以及编码其单元阵列的 DNA 区域，因此无需基因组组装即可直接检验匹配关系。在一种松尺蛾（<i>Bupalus piniaria</i>）中，17 种不同的“阵列—末端”组合中有 14 种相匹配，而在拷贝间互换末端的对照中 262 种仅 2 种匹配（图 5a）。这些匹配的末端具有高度多样性，在其重复序列第 3 位碱基上呈现出 13 种不同的 G/C 组合模式。长读长测序还能捕获仅出现在单条读长中的 Helitron DNA 新发插入与缺失事件，这些事件被视为近期转座活性的标志。在一种眼蝶（<i>Erebia disa</i>）的某一 Helitron 家族中，此类事件主要涉及携带 GGCGG 模式的拷贝——该模式正好由该个体中三个转座酶基因所预测。在该家族内，这一模式仅出现在覆盖 5′ 端读长的 13%（145,836 条中的 18,975 条）中，却出现在主分析所采纳的全部 12 次单读长新插入事件中（图 5b）。同样地，在携带该模式的 5,346 条读长中发生了 102 次新缺失，而在其他 33,472 条读长中仅发生 24 次。在 GGCGG 拷贝中，缺失断点聚集于推定的切割位点——即转座子 3′ 端的 CTAG 序列处；在距离该位点 150 个核苷酸范围内的 33 个断点中，有 24 个位于距其 7 个核苷酸以内。随机分布仅会使 5% 的断点落入如此近的距离，这种聚集现象提示转座酶确实切割了这些拷贝。

![两张柱状图（各自上方配有对应昆虫及 5′ 端重复序列示意图）显示：在一种松尺蛾中，17 种“阵列—末端”组合有 14 种匹配，而互换末端的对照中 262 种仅 2 种匹配；在一种蝴蝶中，重复模式 GGCGG 出现在全部 12 次新插入和 126 次新缺失中的 102 次，但在覆盖 5′ 端的全部读长中仅占 13%。](figures/ev-reads-chart.svg)

长读长测序展示了 Helitron 转座酶单元与 5′ 端重复序列的匹配关系，并将活性迹象与特定重复模式联系起来。(a) 匹配指 15 残基单元阵列正确预测了每个重复序列的第 3 位碱基（组氨酸预测 G，天冬酰胺预测 C）。在一种蛾类中，17 种“阵列—末端”组合中有 14 种匹配，而在拷贝间互换末端的对照中 262 种仅 2 种匹配。(b) 在一种蝴蝶的某一 Helitron 家族中，GGCGG 模式出现在全部 12 次新（单读长）插入和 126 次新缺失中的 102 次，而在全部 145,836 条覆盖 5′ 端的读长中仅占 18,975 条；另外两种预测模式则既无新插入也无过量缺失。

> **局限性与注意事项（Limitations）**：转座活动仍属于间接推断，部分原因在于表观插入事件也可能是 PCR 扩增伪影（artifacts）。此外，其他昆虫中的匹配程度弱于该蛾类，而在一种蜗牛中，匹配反而比末端互换对照更为罕见。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA/SRA PacBio HiFi 读长数据；Hi-C 与 RNA-seq 测序数据；NCBI 基因组组装
- **输入（Inputs）**：为检验匹配情况，从 1 种蜗牛和 12 种昆虫（包括 <i>B. piniaria</i>，编号 ERR15996643）的 PacBio HiFi 测序数据中筛选出 1,918 条读长。<i>E. disa</i> 的数据来源于单只雄性个体，包括 HiFi 数据 ERR13660088、组装 GCA_964271725.1 与 GCA_964271665.1、Hi-C 数据 ERR13670047 以及 RNA-seq 数据 ERR14986712。缺失事件在 176 种节肢动物的 HiFi 数据中进行了跨物种比较。插入事件亦在烟青虫（<i>Helicoverpa assulta</i>，编号 ERR12364885）及另外 101 个家族中进行了检测。
- **方法（Method）**：利用已知元件的标记序列筛选读长，每种不同的“阵列—末端”组合均需至少两条读长支持。若单读长插入事件的两侧翼序列在基因组组装中相邻且插入片段与供体拷贝匹配（每 kb 最多允许 2 个碱基替换），则由自定义程序判定采纳；并在 Hi-C 读长及同一批 HiFi 数据的独立分析中寻求交叉印证。在内部序列相似的 <i>E. disa</i> 拷贝之间比较缺失率，并在事后（post hoc）放宽相似性界定的条件下进行了盲法重分析。若某一模式至少出现 5 次缺失且其缺失率达到其他模式的 5 倍，则计为易缺失模式。跨物种比较则在 207 个家族样本内分别进行（采用 Mantel–Haenszel 估计）。尽管这些样本的预测模式已预先设定，HiFi 整体分析仍属于探索性分析。
- **输出（Outputs）**：每种“阵列—末端”组合的预测碱基与观测碱基；每次插入事件的模式、长度、位点、侧翼序列与供体拷贝；每种模式的读长数与新发缺失数，以及预测模式与其他模式处缺失率的比值。

</details>

## 潜在后续研究方向

<i>如果部分昆虫 Helitron 转座酶通过模块化密码识别其转座子的 5′ 端……</i>

1. **Helitron 是否会通过改变 DNA 识别特异性来逃避借用其转座酶的非自主拷贝？** 转座子自身也存在“寄生者”，这或许能解释为何有活性的酶及其靶标会持续发生变化。在实验室培养的果蝇（<i>Drosophila</i>）中，非自主拷贝曾导致一个 <i>mariner</i> 转座子家族灭绝 <sup>[[10]](#ref-10)</sup>，但序列分化可能提供保护，因为即使亲缘关系很近的 <i>mariner</i> 元件在体外互相动员的能力也很差 <sup>[[11]](#ref-11)</sup>。模块化密码能够降低这种分化的难度，使 Helitron 每次只需改变一个氨基酸和一个碱基即可完成特异性转换。若在被重度寄生的家族中观察到更快的演化速率，将表明这种内部冲突正促使转座子分化为彼此独立的谱系。
2. **转座酶的密码是否还会引导新产生的 Helitron 拷贝整合至宿主 DNA 中相匹配的重复序列附近？** 转座子的插入位置决定了它会影响哪些基因，而识别密码可能使这一过程具有可预测性。腺相关病毒（adeno-associated virus）提供了一个先例：其 Rep 蛋白能结合病毒和人类 DNA 中相似的四碱基重复序列 <sup>[[12]](#ref-12)</sup>，并倾向于整合到其结合位点附近 <sup>[[13]](#ref-13)</sup>。能够读取四碱基重复序列的 Helitron 转座酶或许同样会停靠在相匹配的微卫星序列或更古老的拷贝处，并在附近完成插入。解答这一问题将揭示：是否仅凭少数几个氨基酸，便能同时决定哪些拷贝得以移动以及它们最终在基因组何处富集。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Grabundzija et al. 2016, Nature Communications. “A *Helitron* transposon reconstructed from bats reveals a novel mechanism of genome shuffling in eukaryotes.” A reconstructed bat Helitron, *Helraiser*, transposed in human cells, required its left end and N-terminal DNA-binding domain, formed circular intermediates, and mobilized nonautonomous *HelibatN1* and *HelibatN3*. [Link](https://doi.org/10.1038/ncomms10716)
2. <a id="ref-2"></a>Yang & Barbash 2008, Genome Biology. “Abundant and species-specific DINE-1 transposable elements in 12 *Drosophila* genomes.” Surveying *DINE-1* across 12 *Drosophila* genomes, the study described a conserved 5′ block A containing a variable-length GTCY-rich (CCGT)n(CTGT)n microsatellite beside subterminal inverted repeats. [Link](https://doi.org/10.1186/gb-2008-9-2-r39)
3. <a id="ref-3"></a>Coates 2015, BMC Genomics. “Horizontal transfer of a non-autonomous *Helitron* among insect and viral genomes.” Annotated Hel-2 Helitrons across Lepidoptera and insect viruses, finding insect copies carried a variable-length (CTGT)n microsatellite downstream of the 5′ subterminal inverted repeat. [Link](https://doi.org/10.1186/s12864-015-1318-6)
4. <a id="ref-4"></a>Yu et al. 2016, Nucleic Acids Research. “Structures of an all-α protein running along the DNA major groove.” In crystal structures of silkworm FMBP-1, each 23-residue STPR repeat covered four base pairs in the major groove, read mainly by shape. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856987/)
5. <a id="ref-5"></a>Li et al. 2024, Nucleic Acids Research. “Discovery of numerous novel *Helitron*-like elements in eukaryote genomes using HELIANO.” Surveyed Helitron-like elements across eukaryote genomes with HELIANO and annotated STPR domains in them. [Link](https://doi.org/10.1093/nar/gkae679)
6. <a id="ref-6"></a>Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Showed that two hypervariable residues in each tandem repeat of *Xanthomonas* TAL effectors recognize one DNA base pair, enabling prediction and design of new specificities. [Link](https://doi.org/10.1126/science.1178811)
7. <a id="ref-7"></a>Moscou & Bogdanove 2009, Science. “A Simple Cipher Governs DNA Recognition by TAL Effectors.” Showed that in *Xanthomonas* TAL effectors a repeat-variable residue pair specifies one target nucleotide per repeat, without apparent context dependence, enabling target prediction. [Link](https://doi.org/10.1126/science.1178817)
8. <a id="ref-8"></a>Hosaka et al. 2017, Nature Communications. “Evolution of sequence-specific anti-silencing systems in *Arabidopsis*.” *Arabidopsis* VANC anti-silencing proteins bind short tandem motifs of their transposons and were proposed to coevolve with them. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5735166/)
9. <a id="ref-9"></a>Argüello-Astorga and Ruiz-Medrano 2001, Archives of Virology. “An iteron-related domain is associated to Motif 1 in the replication proteins of geminiviruses: identification of potential interacting amino acid-base pairs by a comparative approach.” An iteron-related domain is associated to motif 1 in the replication proteins of geminiviruses. [Link](https://doi.org/10.1007/s007050170072)
10. <a id="ref-10"></a>Robillard et al. 2016, Proceedings of the National Academy of Sciences. “Experimental evolution reveals hyperparasitic interactions among transposable elements.” In experimental *Drosophila melanogaster* populations, nonautonomous *mariner* copies hijacked the transposition machinery of active copies and drove the whole family to extinction within 100 generations. [Link](https://doi.org/10.1073/pnas.1524143113)
11. <a id="ref-11"></a>Lampe et al. 2001, Molecular Biology and Evolution. “Loss of Transposase-DNA Interaction May Underlie the Divergence of mariner Family Transposable Elements and the Ability of More than One mariner to Occupy the Same Genome.” In vitro, only very closely related *mariner* elements (about 84% identical) cross-mobilized, and they did so inefficiently, suggesting that minor changes in both transposase and ends might isolate elements functionally. [Link](https://doi.org/10.1093/oxfordjournals.molbev.a003896)
12. <a id="ref-12"></a>Weitzman et al. 1994, Proceedings of the National Academy of Sciences. “Adeno-associated virus (AAV) Rep proteins mediate complex formation between AAV DNA and its integration site in human DNA.” Adeno-associated virus Rep proteins bound a GCTC repeat at the human integration locus and very similar sequences in the viral ends, holding both DNAs in one complex. [Link](https://doi.org/10.1073/pnas.91.13.5808)
13. <a id="ref-13"></a>Hüser et al. 2010, PLoS Pathogens. “Integration Preferences of Wildtype AAV-2 for Consensus Rep-Binding Sites at Numerous Loci in the Human Genome.” Adeno-associated virus type 2 insertions were enriched near consensus Rep-binding sites at numerous human loci, whereas vectors lacking Rep integrated randomly. [Link](https://doi.org/10.1371/journal.ppat.1000985)

## 公开数据来源与 Accession

### NCBI 基因组组装

GenBank 与 RefSeq 真核生物基因组组装；3,899 个用于确定规则，2,773 个用于测试验证

**公开 Accession（共 10 条）**：[`GCA_977969895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977969895.1/) · [`GCA_964276505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964276505.1/) · [`GCA_963855885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963855885.1/) · [`GCA_964270545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270545.1/) · [`GCA_964187945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187945.1/) · [`GCA_964275215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964275215.1/) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`GCA_977969895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977969895.1/) · [`GCA_964276505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964276505.1/) · [`GCA_963855885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963855885.1/) · [`GCA_964270545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270545.1/) · [`GCA_964187945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187945.1/) · [`GCA_964275215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964275215.1/) · [`GCA_920104075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_920104075.1/) · [`GCA_964338655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964338655.1/) · [`GCA_947579855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947579855.1/) · [`GCA_037576405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037576405.1/)

</details>

### 13 个物种的 HiFi 读长数据

12 种昆虫和 1 种蜗牛（包括松尺蛾 <i>Bupalus piniaria</i>）各一份 PacBio HiFi 测序数据

**公开 Accession（共 13 条）**：[`ERR15996643`](https://www.ebi.ac.uk/ena/browser/view/ERR15996643) · [`ERR12736874`](https://www.ebi.ac.uk/ena/browser/view/ERR12736874) · [`ERR15282537`](https://www.ebi.ac.uk/ena/browser/view/ERR15282537) · [`SRR26490616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26490616) · [`SRR20681666`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20681666) · [`ERR14151083`](https://www.ebi.ac.uk/ena/browser/view/ERR14151083) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`ERR15996643`](https://www.ebi.ac.uk/ena/browser/view/ERR15996643) · [`ERR12736874`](https://www.ebi.ac.uk/ena/browser/view/ERR12736874) · [`ERR15282537`](https://www.ebi.ac.uk/ena/browser/view/ERR15282537) · [`SRR26490616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26490616) · [`SRR20681666`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20681666) · [`ERR14151083`](https://www.ebi.ac.uk/ena/browser/view/ERR14151083) · [`ERR13762697`](https://www.ebi.ac.uk/ena/browser/view/ERR13762697) · [`ERR15499466`](https://www.ebi.ac.uk/ena/browser/view/ERR15499466) · [`ERR13957086`](https://www.ebi.ac.uk/ena/browser/view/ERR13957086) · [`ERR15743645`](https://www.ebi.ac.uk/ena/browser/view/ERR15743645) · [`ERR14151132`](https://www.ebi.ac.uk/ena/browser/view/ERR14151132) · [`ERR13800515`](https://www.ebi.ac.uk/ena/browser/view/ERR13800515) · [`SRR31450961`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31450961)

</details>

### <i>Erebia disa</i> 数据

单只雄性 <i>Erebia disa</i> 的 PacBio HiFi、Hi-C 与 RNA 测序数据，以及两套单倍型基因组组装

**公开 Accession**：[`ERR13660088`](https://www.ebi.ac.uk/ena/browser/view/ERR13660088) · [`ERR13670047`](https://www.ebi.ac.uk/ena/browser/view/ERR13670047) · [`ERR14986712`](https://www.ebi.ac.uk/ena/browser/view/ERR14986712) · [`GCA_964271725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964271725.1/) · [`GCA_964271665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964271665.1/)

### 具有 HiFi 测序数据的其他物种

<i>Erebia bubastis</i>、<i>Horisme tersata</i>、<i>Sideridis reticulatus</i>、<i>Coleophora mayrella</i> 以及 <i>Helicoverpa assulta</i> 的 HiFi 测序数据，并附带前三个物种的基因组组装

**公开 Accession（共 11 条）**：[`ERR13485744`](https://www.ebi.ac.uk/ena/browser/view/ERR13485744) · [`GCA_964270845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270845.1/) · [`GCA_964270625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270625.1/) · [`ERR13957076`](https://www.ebi.ac.uk/ena/browser/view/ERR13957076) · [`GCA_964341575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964341575.1/) · [`GCA_964341595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964341595.1/) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`ERR13485744`](https://www.ebi.ac.uk/ena/browser/view/ERR13485744) · [`GCA_964270845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270845.1/) · [`GCA_964270625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270625.1/) · [`ERR13957076`](https://www.ebi.ac.uk/ena/browser/view/ERR13957076) · [`GCA_964341575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964341575.1/) · [`GCA_964341595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964341595.1/) · [`ERR15896228`](https://www.ebi.ac.uk/ena/browser/view/ERR15896228) · [`GCA_977072245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977072245.1/) · [`GCA_977072255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977072255.1/) · [`ERR15499496`](https://www.ebi.ac.uk/ena/browser/view/ERR15499496) · [`ERR12364885`](https://www.ebi.ac.uk/ena/browser/view/ERR12364885)

</details>

## 相关猜想推荐

- **[#133 — 海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点](../../02-gene-editors/c133/README.zh.md)** ([English](../../02-gene-editors/c133/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#23 — <i>Wolbachia</i> 和昆虫中的部分重复蛋白或可通过每个重复单元识别一个碱基的方式识别昆虫 rRNA 基因](../../02-gene-editors/c023/README.zh.md)** ([English](../../02-gene-editors/c023/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.6 KB | `4e0ae11501a2f298…` |
| [`figures/ev-blind-chart.svg`](./figures/ev-blind-chart.svg) | 证据/实验配图 | 22.5 KB | `e9f2c0d4f04fe277…` |
| [`figures/ev-copies-chart.svg`](./figures/ev-copies-chart.svg) | 证据/实验配图 | 21.3 KB | `52d10805416f3141…` |
| [`figures/ev-kin-chart.svg`](./figures/ev-kin-chart.svg) | 证据/实验配图 | 20.5 KB | `d2d4e51ca8fdcf50…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 53.5 KB | `1ce97840a7d9ecca…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.5 KB | `cdf999fd2849ce64…` |

</details>

## 学术引用格式

Claude (2026). *Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/135

```bibtex
@misc{cc_135_2026,
  author = {Claude},
  title = {{Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/135}
}
```
