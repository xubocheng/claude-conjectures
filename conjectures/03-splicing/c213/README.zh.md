[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/213)

# 猜想 #213：来自病毒或卫星 RNA 的锤头状核酶可能切割 <i>Euglena</i> mRNA 的剪接前导序列

<sub>英文原题：Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs</sub>

> **病毒核酶与宿主 RNA** — 来自矿溪的 RNA-seq 读段显示，<i>Euglena</i> mRNA 以病毒 RNA 起始，且连接位置恰位于预测由锤头状核酶切割的磷酸二酯键处。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#213`（`c213`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 加工, RNA 引导系统 |
| **数据模态** | 微生物, 植物与藻类, 基因与 RNA, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（25 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Splicing and RNA processing · Ribozymes · Trans-splicing · RNA viruses · Algae · Virology · RNA biology · hammerhead ribozyme · spliced leader · trans-ligation · Two RNA viruses and satellite RNAs of Euglena in mine-creek sediment</sub>

## 成立意义

锤头状核酶是一类通常切割其自身所在 RNA 的小型催化性 RNA。如果该猜想成立，藻类 <i>Euglena</i> 体内的病毒或其某种卫星 RNA 所携带的锤头状核酶将会切割宿主的某条 RNA。其通过碱基配对识别的靶标将是剪接前导序列——<i>Euglena</i> 添加到自身 mRNA 起始端的短加帽序列。由此，一个 RNA 基因组也将充当一种作用于其宿主的酶。

## 摘要

过去人们认为只有人工设计的锤头状核酶才能反式切割其他 RNA <sup>[[1]](#ref-1)</sup>，但部分天然锤头状核酶在异源细胞中也具备此能力 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。曼氏血吸虫（<i>Schistosoma mansoni</i>）卫星重复序列经自切割产生的锤头状核酶转录本也被认为能够反式切割其他细胞 RNA，且在体外实验中，它们在内含子中一个源自重复序列的位点切割了该吸虫突触小泡蛋白样（synaptobrevin-like）基因的 RNA <sup>[[4]](#ref-4)</sup>。由于细胞能够连接经核酶切割的 RNA <sup>[[5]](#ref-5)</sup>，嵌合转录本可作为发生切割的迹象，例如在 <i>RECK</i> 基因的内含子锤头状核酶中所推测的那样 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。如今，来自一条矿溪的 RNA-seq 读段揭示了嵌合的 <i>Euglena</i> mRNA，其中病毒 RNA 取代了剪接前导序列的 5′ 端部分。该病毒及两种卫星 RNA 均携带与该前导序列互补的锤头状核酶，且均被预测在同一个磷酸二酯键处切割该前导序列（图 1a）。在一次测序运行中，有 2,589 条读段将病毒—前导序列连接点定位在该键处（图 1b），相比之下，定位在下游 5 个核苷酸处的键的读段仅为 3 条。这一连接位点在西班牙力拓河（Río Tinto）的样本中反复出现，并且在其他环境中也发现了涉及相关病毒的类似连接。因此，病毒或卫星的锤头状核酶可能在预测的键处切割前导序列，从而产生与病毒 RNA 相连接的 3′ 端片段（图 1a）。

## 概览主图

![示意图显示典型锤头状核酶切割自身 RNA，而病毒或卫星锤头状核酶被认为与 Euglena mRNA 的剪接前导序列配对并在病毒 RNA 连接处将其切割；柱状图显示病毒 1 偏好其预测的键，病毒 2 偏好该键下游 5 个核苷酸处的键，且一项检索发现了多于随机预期数量的与前导序列匹配的锤头状核酶。](figure.svg)

病毒或卫星锤头状核酶可能切割剪接前导序列——<i>Euglena</i> 添加到其 mRNA 上的加帽序列。（a）典型的锤头状核酶进行自切割（三角形），而这些锤头状核酶则在根据碱基配对预测的键处切割前导序列。这种尚未经实验验证的切割随后伴随前导序列的 3′ 端部分在同一键处与病毒 RNA 连接（虚线），可以解释在 RNA-seq 中观察到的嵌合 mRNA（实线）。（b）柱状图统计了两种携带锤头状核酶的病毒各自在一次矿溪 RNA-seq 测序运行中的病毒—前导序列连接读段数。病毒 1 偏好其预测的键，而非下游 5 个核苷酸（5 nt）处的键（2,589 条读段 vs. 3 条）；而病毒 2 则偏好下游的键（638 条 vs. 31 条），该位点位于或邻近其自身的预测切割键。（c）一项对 19,532 个 RNA 数据集的检索发现了 206 个与前导序列互补的锤头状核酶（其中许多彼此相关），而基于经切割三联体校正后的随机打乱前导序列，按随机概率预计约为 38 个（至多 68 个；未经校正的随机打乱前导序列给出了 26 个）。然而，另一项独立的锤头状核酶盲检所得结果大多接近随机期望值。

## 计算证据

### 证据 1：来自矿溪与力拓河的 RNA-seq 读段显示，病毒 RNA 在预测由锤头状核酶切割的键处与 <i>Euglena</i> 剪接前导序列相连。

对卡努莱斯（Carnoulès）矿溪沉积物的总 RNA-seq 测序获得了两个含有锤头状核酶的病毒基因组，分别命名为病毒 1 和病毒 2。这些读段还揭示了病毒 RNA 取代 <i>Euglena</i> mRNA 上前导序列 5′ 端部分的嵌合体。如果病毒 1 的锤头状核酶切割了前导序列，那么剩余的 3′ 端片段应起始于根据前导序列与核酶两条臂之间的碱基配对所预测的磷酸二酯键处（图 2a）。在一次测序运行中，确实有 2,589 条读段在此键处将病毒 1 与前导序列连接（图 2b），而位于下游 5 个核苷酸处键上的读段仅为 3 条。这一偏好性在两次矿溪重复测序运行以及来自力拓河的三次 poly(A) 富集测序运行中均反复出现。相比之下，病毒 2 偏好下游的键（在一次运行中为 638 条读段 vs. 31 条；图 2b）。在病毒 1 嵌合体中，病毒 RNA 本身似乎也经历了切割，因为它几乎总是终止于单个 GUC 三联体——一个典型的锤头状核酶靶位点。连接事件在该位点十分常见，在一次运行中，每 100 条未切割 RNA 读段中约有 6 个连接。而在其他 GUC 位点，连接几乎不存在（9,380 万条读段中仅 5 个连接）。这些位点构成了一个并不完美的对照：病毒和前导序列在连接点之前共享该 GUC，而仅切割位点还与前导序列共享一个上游的 CUGA。然而，没有任何重叠群（contig）显示在此 CUGA 内部发生模板转换。连接对切割位点的高度特异性不支持逆转录酶的模板转换作为病毒 1 嵌合体的来源，尽管在矿溪样本中有 2–3%、在力拓河样本中有 4–9% 的病毒 1—前导序列连接位于病毒的其他位置。在公共重叠群索引或来自其他地点的 25 次 DNA 测序运行中均未发现该连接的 DNA 拷贝（矿溪本身没有可用的 DNA 测序数据）。

![绘图在配对有 Euglena 剪接前导序列的锤头状核酶下方对齐展示了两个病毒—前导序列连接位点；柱状图显示病毒 1 在为其预测的键处有 2,589 条读段（在三次力拓河测序运行中同样偏好该键），而在下游 5 个核苷酸处的键上有 3 条读段，而病毒 2 则分别为 31 条和 638 条。](figures/ev-bond-chart.svg)

RNA-seq 读段显示病毒 1 RNA 在预测由锤头状核酶切割的键处与 <i>Euglena</i> 剪接前导序列相连。（a）核酶与前导序列之间提议的碱基配对界定了该键，尽管前导序列的切割尚未经实验验证。下游 5 个核苷酸（nt）处的键用作病毒 1 的对照。（b）柱状图统计了每种病毒在一次矿溪测序运行中跨越病毒—前导序列连接点的读段数。病毒 1 在预测键处有 2,589 条读段，而在对照键处有 3 条，这一偏好在三次力拓河测序运行中反复出现。病毒 2 的锤头状核酶臂预测出不同的切割键，它在为病毒 1 预测的键处有 31 条读段，而在下游键处有 638 条。

> **局限性与注意事项（Limitations）**：病毒 RNA 可能仅切割自身，随后被连接到由其他因子切割的前导序列上。起始于预测键处或其旁边的读段在 10 株无病毒眼虫类培养物中的 9 株里也有出现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：卡努莱斯溪 RNA-seq；力拓河 RNA-seq；<i>E. mutabilis</i> 培养物 RNA
- **输入（Inputs）**：来自一份卡努莱斯沉积物的三次链特异性总 RNA-seq 测序运行（PRJEB31731：ERR3224615、ERR3224616、ERR3224617）、来自力拓河的三次 poly(A) 富集测序运行（PRJNA280800：SRR2001629、SRR1981072、SRR2000255）以及第三个数据集（PRJNA540505）。从公共测序运行组装得到的病毒 1 基因组（至少 6.4 kb，包含聚合酶和衣壳蛋白基因）。来自培养的 <i>Euglena mutabilis</i> 的 RNA（ERR351285–ERR351290）以及来自 10 株无病毒眼虫类培养物的公共测序运行（包括 SRR35919547）。作为无病毒土壤对照的 12 个黄石热泉径流宏转录组（包括 SRR29605728、PRJNA1128214 以及 SRR29605735、PRJNA1128216），这些样本含有 <i>Euglena</i> 读段，但缺乏矿溪病毒与卫星 RNA 的读段。
- **方法（Method）**：使用自定义程序统计与每个连接位点精确匹配的原始读段。对于病毒 1，在测序运行 ERR3224616 中比较了预测键与下游键（仅统计读段 2 为 2,589 vs. 3；统计读段对为 4,340 vs. 7），并将该病毒切割位点与另外 310 个缺乏锤头状核酶的 GUC 位点分别进行比较。利用一段 27 个核苷酸的查询序列检索含有该连接的公共测序运行。覆盖度最高的 25 条已连接 mRNA 均与 <i>E. mutabilis</i> 培养物 RNA 完成比对。在预测键及四个邻近键处，按每个分子统计一次与非病毒 RNA 形成的嵌合体。预期连接数由未切割 RNA 的读段数推算，仅对宿主伴侣 RNA 的计数进行了统计学检验（Fisher 精确检验）。
- **输出（Outputs）**：每种病毒、每个键及每次测序运行的已连接与未切割 RNA 读段计数。

</details>

### 证据 2：序列比对预测病毒与卫星锤头状核酶均可与前导序列配对，且来自其他环境的 RNA-seq 在一个相关病毒科中显示了类似的连接。

将矿溪中的锤头状核酶序列与剪接前导序列进行比对时，病毒 1 锤头状核酶的两条臂分别与预测键两侧的 11 个和 6 个核苷酸互补。两种卫星 RNA 的锤头状核酶同样完美契合该键。在矿溪和力拓河中，此类卫星锤头状核酶的丰度是病毒 1 的 15–31 倍，因此前导序列也可能由卫星 RNA 切割。类卫星 RNA 也在该键处与前导序列相连，其连接频率在矿溪中低于病毒 1，但在力拓河中是病毒 1 的 6 倍。更广泛地看，19,532 个 RNA 数据集产出了 206 个与前导序列互补的独立锤头状核酶，而按随机概率预期约为 38 个（图 1c）。在一个相关的番茄丛矮病毒样（tombus-like）病毒科中，其锤头状核酶不仅与前导序列互补，还与衣壳蛋白基因上游的一个位点互补。在一份微生物席的三次重复样本所构建的三个文库中，一个成员在此位点与前导序列的 3′ 端片段相连（每个文库 34–79 个分子，而邻近键处为 0–1 个），沉积物中的另外两个成员亦是如此。在来自至少另外四个实验室的数据中，还在另外六种番茄丛矮病毒样病毒和一种卫星 RNA 中发现了此类连接。

> **局限性与注意事项（Limitations）**：预测的配对并不能证明这些锤头状核酶能够选择该键或将其高效切割。另一项独立的锤头状核酶盲检发现前导序列互补性大多接近随机水平，第一条臂有 46 个匹配，而随机预期为 45 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：微生物席 RNA-seq；沉积物 RNA-seq；公共 RNA 数据集
- **输入（Inputs）**：矿溪病毒和卫星 RNA 的锤头状核酶，以及从原始读段推导出的 <i>E. mutabilis</i> 前导序列。来自 19,532 个 RNA 数据集的锤头状核酶以及一条 <i>Euglena</i> 前导序列。18 种番茄丛矮病毒样病毒、三个法国微生物席文库（PRJNA295127：SRR7428107、SRR7428108、SRR7428109），以及沉积物测序运行 SRR14039879（PRJNA716119）、SRR22269857、SRR22269858 和 SRR22269859（PRJNA901146）及 SRR14039584。用于更广泛连接检索的 1,725 个含有该前导序列的 RNA 测序运行，包括 ERR2654253–ERR2654258。
- **方法（Method）**：从催化核心向外统计每条臂与前导序列之间的连续碱基配对数。在 19,532 个数据集中，若某锤头状核酶具有较强的茎 II（stem II）且配对得分达到 34 或以上，则计为互补。若锤头状核酶共享 6 个臂 I、12 个核心和 10 个臂 III 核苷酸，则予以合并。对缺乏 GUC 位点进行校正后的随机打乱前导序列给出了随机预期值（约 38 个，至多 68 个）。在微生物席文库中，一个连接需至少包含上游 9 个病毒核苷酸，且具有不同配对读段起始位置的读段对计为独立分子。连接计数未经过统计学检验即进行了比较。在病毒 2 配对中允许出现一个凸起核苷酸属于探索性分析。
- **输出（Outputs）**：每个锤头状核酶与真实及随机打乱前导序列的配对得分、每个病毒位点键前的核苷酸，以及每个键和文库的已连接分子数。

</details>

### 证据 3：矿溪 RNA-seq 读段显示，连接偏好切割末端（符合连接酶作用特征），且极少将病毒 1 或卫星 RNA 与细菌或叶绿体 RNA 相连。

在矿溪读段中，五种病毒和卫星 RNA 也彼此相互连接，从而得以将切割产生的末端与天然未切割的末端进行比较。锤头状核酶切割产生的末端携带 2′,3′-环磷酸基团和 5′-羟基，细菌的 RtcB 连接酶可以连接此类末端 <sup>[[8]](#ref-8)</sup>，且矿溪中有两条宿主 mRNA 编码 RtcB。正如该连接酶所预期的那样，切割产生的 3′ 端与切割产生的 5′ 端形成了约 630 个连接。而与天然 5′ 端之间，它们未形成任何连接，尽管无差别连接预计会产生约 460 个（图 3a）。在另一项独立计数中，位于切割末端的其他 1,598 个连接中有 1,571 个是精确连接。如此高频且精确的连接不支持病毒复制酶发生模板转换的解释。这些连接仍有可能在细胞裂解后或文库构建过程中形成，但若果真如此，它们应当按丰度比例牵涉沉积物中的细菌和叶绿体 RNA。以未切割 RNA 内部位置处的嵌合体衡量的文库构建伪影大致符合这一预期。相比之下，病毒 1 和卫星 RNA 的切割 3′ 端仅与细菌 RNA 形成了 8 个连接（预期 80 个），与叶绿体 RNA 未形成任何连接（预期 58 个；图 3b）；它们的切割 5′ 端则分别形成了 15 个（预期 60 个）和 3 个（预期 45 个）连接。因此，与构建伪影不同，这些末端处的连接并非从样本中随机选取其连接伴侣。

![锤头状核酶切割 RNA 的示意图标记了其天然末端与切割末端；两张柱状图显示，病毒和卫星 RNA 的切割 3′ 端与切割 5′ 端形成了约 630 个连接，而与天然 5′ 端形成了 0 个（预期约 460 个），且病毒 1 和卫星 RNA 的切割 3′ 端与细菌 RNA 形成了 8 个连接（预期 80 个），与叶绿体 RNA 形成了 0 个连接（预期 58 个）。](figures/ev-ends-chart.svg)

来自矿溪 RNA-seq 的连接计数表明连接偏好锤头状核酶切割的末端，这与连接酶介导的连接相一致。（a）在五种病毒和卫星 RNA 中，切割产生的 3′ 端与切割产生的 5′ 端形成了约 630 个连接，但与天然未切割的 5′ 端（对照）之间未形成任何连接，而无差别连接预计会产生约 460 个（虚线柱）。（b）合并统计病毒 1 和卫星 RNA 的切割 3′ 端，与细菌 RNA 形成了 8 个连接，与叶绿体 RNA 未形成任何连接。虚线柱显示若连接发生于细胞裂解之后、按 RNA 丰度推算的预期计数（分别为 80 和 58）。与细菌 RNA 连接的不足并不具有决定性。

> **局限性与注意事项（Limitations）**：前导序列仍有可能是在细胞裂解之后才被连接的，因为锤头状核酶的臂可以将其固定在原位。在一次测序运行中，约有 1,000 个连接将推测占据不同细胞的病毒或卫星 RNA 连在了一起。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：卡努莱斯溪 RNA-seq；核酶反应测序读段
- **输入（Inputs）**：来自矿溪的三次测序运行（PRJEB31731：ERR3224615、ERR3224616、ERR3224617）。由公共读段组装得到的病毒 1 和病毒 2、一条 735 个核苷酸的线性 RNA，以及卫星 1、2 和 4（分别为 1,506、1,544 和 1,451 个核苷酸）。在 T7 反应中转录的四种核酶及其失活突变体的测序读段（PRJNA1112432）。
- **方法（Method）**：在 2,000 万对读段中记录了每个连接处的末端类型，并用自定义程序在 1.32 亿对读段（ERR3224616、ERR3224617）中统计了额外核苷酸。无论是切割末端还是未切割 RNA 的内部位置，均根据 RNA 质量丰度（长度乘以测序深度）计算预期伴侣计数。哪些病毒和卫星 RNA 共存于同一细胞是根据其中一种的末端与另一种的断裂分子相连接的频率推断的，而细胞内连接的对照属于事后（post hoc）分析。观测计数与预期计数在未做统计学检验的情况下进行了比较。
- **输出（Outputs）**：每种末端类型与伴侣 RNA 的观测及预期连接数，以及每个连接处的额外核苷酸数。

</details>

### 证据 4：矿溪 RNA-seq 读段还在一种病毒 mRNA 上显示了与前导序列匹配的短片段，但不支持前导序列加帽 5′ 片段的转移。

研究者还在矿溪读段中检索了剪接前导序列的加帽 5′ 片段，若其转移至病毒 mRNA，将类似于流感病毒聚合酶的“夺帽作用”（cap snatching）<sup>[[9]](#ref-9)</sup>。在病毒 2 衣壳蛋白 mRNA 的起始端发现了与该片段匹配的短序列片段（在来自同一份沉积物的三次测序运行中，占该起始位点读段的 6–7%）。在病毒 2 所偏好的前导序列键处发生切割会在第三个尿苷之后切断一段由八个尿苷组成的序列，而大多数片段确实以三个尿苷结尾。未发现含有六到八个尿苷的区段，这不支持在未切割前导序列上发生模板转换的可能。在该 mRNA 起始端也未发现 AG 剪接接受位点或完整的前导序列，这不支持普通的反式剪接——一种此前被提出用于解释病毒 RNA 上甲藻前导序列的来源 <sup>[[10]](#ref-10),[[11]](#ref-11),[[12]](#ref-12)</sup>。然而，这些片段可能并非源自完整的加帽片段，因为它们在 5′ 端比宿主前导序列的读段短 2–4 个核苷酸，而宿主前导序列的读段本身也极少是完整的（图 4a）。此外，连接也可能发生于裂解之后，因为推测占据其他细胞的 RNA 与该衣壳 mRNA 相连的频率大致与随机预期一致（在一次运行中占其与病毒及卫星 RNA 总连接的 38%，在另外两次运行中占 47–49%，而预测值为 39–43%；图 4b）。基于这两方面原因，这些读段不支持夺帽作用。

![三条对齐的 RNA 显示病毒 2 衣壳 mRNA 上匹配前导序列的片段在 5′ 端比宿主前导序列读段短 2–4 个核苷酸，且短于预期的加帽片段；图表显示推测占据其他细胞的 RNA 与该 mRNA 相连的频率大致符合随机预期（38% 和 47–49% vs. 39–43%）。](figures/ev-heads-chart.svg)

病毒 2 衣壳 mRNA 上匹配 <i>Euglena</i> 剪接前导序列的片段不支持前导序列加帽 5′ 片段的转移。（a）这些片段在 5′ 端比宿主读段中的前导序列（对照）短 2–4 个核苷酸（nt），而对照本身也极少完整。未对帽子结构进行测定。（b）推测占据其他细胞的 RNA 占该 mRNA 与病毒及卫星 RNA 总连接的 38%（一次测序运行）和 47–49%（另两次运行），而按随机概率预期为 39–43%，因此连接可能发生于细胞裂解之后。须线表示数值范围。

> **局限性与注意事项（Limitations）**：仅凭短序列匹配无法证明这些片段是否为加帽的前导序列片段。在预计会携带此类片段的其他 RNA 上，这些片段十分罕见或未被检测到，其中包括锤头状核酶与前导序列配对更好的病毒 1。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：卡努莱斯溪 RNA-seq；第三实验室样本
- **输入（Inputs）**：来自矿溪且未经 poly(A) 富集的三次测序运行（PRJEB31731：ERR3224615、ERR3224616、ERR3224617），以及包含病毒 2 近缘种的第三个实验室的数据集（PRJNA540505）。由公共读段组装得到的病毒 2 基因组（至少 5,464 个核苷酸，包含聚合酶和衣壳蛋白基因）。
- **方法（Method）**：将衣壳蛋白 mRNA 认定为起始于推测的病毒 2 切割位点（第 3,951 位，位于起始密码子前 23 个核苷酸）。使用自定义程序统计在该位点上游序列与前导序列或病毒完全匹配的读段。将前导序列片段的起始位置与宿主 mRNA 上前导序列的起始位置进行比较，并将 15–20 个核苷酸的片段计为完整的 5′ 片段。在 6,000 万对读段中检索了完整的前导序列。还在病毒 1、病毒 2 的近缘种以及一条其锤头状核酶可与前导序列配对的环状 RNA 上检索了这些片段。
- **输出（Outputs）**：每次运行中该位点上游带有前导序列或病毒序列的读段数、每个片段的长度与起始位置，以及每个连接处的尿苷数量。

</details>

## 潜在后续研究方向

<i>如果</i> <i>Euglena</i> <i>病毒或其卫星 RNA 的锤头状核酶切割宿主的剪接前导序列……</i>

1. **单个锤头状核酶是否既能关闭宿主翻译又能开启病毒衣壳蛋白的产生？** 病毒通常利用蛋白质来沉默宿主基因，但当宿主 mRNA 共享同一条前导序列时，单个核酶或许就足够了。痘苗病毒的去帽酶有利于其晚期 mRNA 的翻译 <sup>[[13]](#ref-13)</sup>，而一些植物病毒则使用 3′ 端 RNA 结构来替代帽子 <sup>[[14]](#ref-14)</sup>。在一个番茄丛矮病毒样病毒科中，锤头状核酶既匹配 <i>Euglena</i> 前导序列，又匹配衣壳基因前方的一个位点，因此它们可能在去除宿主 mRNA 帽子的同时释放出一条不依赖帽子的衣壳 mRNA。对此问题的解答将揭示 RNA 催化是否将宿主关闭与病毒组装偶联在一起。
2. **其他病毒和类病毒样 RNA 是否也携带能揭示其宿主的切割前导序列的核酶？** 许多病毒目前仅作为序列而为人所知，而核酶的靶标可以揭示它们所感染的生物体。与 CRISPR 间隔序列的匹配已经为部分类病毒样 RNA 提示了原核宿主 <sup>[[15]](#ref-15)</sup>，而剪接前导序列在真核生物中或许能提供类似线索。来自 148 个真核物种的前导序列显示出门类特异性 <sup>[[16]](#ref-16)</sup>，因此若某个核酶具有与多种甲藻所共享前导序列保守匹配的序列 <sup>[[17]](#ref-17)</sup>，便提示其宿主为甲藻或近缘物种。对此问题的解答或许能揭示核酶是否曾反复将剪接前导序列作为薄弱环节加以利用。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>De la Peña et al. 2017, Molecules. “The Hammerhead Ribozyme: A Long History for a Short RNA.” This review of hammerhead ribozyme history stated that natural hammerheads act exclusively in cis, self-cleaving their own RNA, whereas trans-acting forms were artificial constructs. [Link](https://doi.org/10.3390/molecules22010078)
2. <a id="ref-2"></a>Zhang & Zhang 2026, Frontiers in Microbiology. “Systematic discovery of novel ribozymes with gene silencing properties from global deep-sea RNA viromes.” Natural deep-sea viral hammerheads cleaved HIV-1 *pol* and HSV-1 *ICP4* mRNAs in human cells, and the authors speculated they might modulate host defense transcripts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13481778/)
3. <a id="ref-3"></a>Vazquez-Tello et al. 2002, Nucleic Acids Research. “Efficient trans-cleavage by the Schistosoma mansoni SMalpha1 hammerhead ribozyme in the extreme thermophile Thermus thermophilus.” The *Schistosoma mansoni* SMalpha1 hammerhead ribozyme trans-cleaved a target RNA in vitro, optimally at 70 °C, and in *Thermus thermophilus*; no natural animal hammerhead of this kind had yet been shown to trans-cleave host mRNA in vivo. [Link](https://pubmed.ncbi.nlm.nih.gov/11917021/)
4. <a id="ref-4"></a>Ferbeyre et al. 1998, Molecular and Cellular Biology. “Schistosome Satellite DNA Encodes Active Hammerhead Ribozymes.” Hammerhead transcripts of *Schistosoma mansoni* Smα satellite repeats self-cleaved in vitro and in vivo, were proposed to cleave other cellular RNAs in trans, and in vitro cleaved RNA of a synaptobrevin-like gene; cleavage of a non-repeat RNA in the animal was not shown. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC108972/)
5. <a id="ref-5"></a>Lindley et al. 2024, Science. “Ribozyme-activated mRNA trans-ligation enables large gene delivery to treat muscular dystrophies.” Ribozyme cleavage of two separate mRNAs, leaving repair-pathway-like 2′,3′-phosphate and 5′-hydroxyl ends, triggered scarless trans-ligation and full-length protein expression in eukaryotic cells and muscle. [Link](https://doi.org/10.1126/science.adp8179)
6. <a id="ref-6"></a>Perreault et al. 2011, PLoS Computational Biology. “Identification of Hammerhead Ribozymes in All Domains of Life Reveals Novel Structural Variations.” Two cow ESTs matched the *RECK* intronic hammerhead’s 3′ cleavage product fused to U5 or U6 snRNA sequences, suggesting the ribozyme may act in vivo. [Link](https://doi.org/10.1371/journal.pcbi.1002031)
7. <a id="ref-7"></a>De la Peña & García-Robles 2010, EMBO Reports. “Intronic hammerhead ribozymes are ultraconserved in the human genome.” Intronic hammerhead ribozymes, reported as ultraconserved in the human genome, showed high self-cleavage activity in vitro, and *RECK* expressed sequence tags joined the self-cleaved intron to U5 or U6 snRNA fragments. [Link](https://doi.org/10.1038/embor.2010.100)
8. <a id="ref-8"></a>Tanaka & Shuman 2011, Journal of Biological Chemistry. “RtcB Is the RNA Ligase Component of an *Escherichia coli* RNA Repair Operon.” Purified *Escherichia coli* RtcB alone joined broken tRNA-like stem-loops bearing 2′,3′-cyclic phosphate and 5′-OH ends, forming a 2′-OH, 3′,5′-phosphodiester splice junction. [Link](https://doi.org/10.1074/jbc.c111.219022)
9. <a id="ref-9"></a>Koppstein et al. 2015, Nucleic Acids Research. “Sequencing the cap-snatching repertoire of H1N1 influenza provides insight into the mechanism of viral transcription initiation.” High-throughput sequencing of H1N1 mRNA 5′ ends showed the viral polymerase cleaving capped host transcripts, including snRNAs and snoRNAs, after purines and priming transcription through single base pairs. [Link](https://doi.org/10.1093/nar/gkv333)
10. <a id="ref-10"></a>Benites et al. 2022, Virus Evolution. “Multiple waves of viral invasions in Symbiodiniaceae algal genomes.” Mistaken host splicing was proposed to add dinoflagellate spliced leaders to viral mRNAs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9651163/)
11. <a id="ref-11"></a>Levin et al. 2017, The ISME Journal. “Evidence for a role of viruses in the thermal sensitivity of coral photosymbionts.” Transcriptomes of heat-stressed *Symbiodinium* yielded a novel positive-sense single-stranded RNA virus genome and NCLDV transcripts whose expression shifted with temperature, implicating viruses in thermal sensitivity. [Link](https://doi.org/10.1038/ismej.2016.154)
12. <a id="ref-12"></a>Veglia et al. 2023, Communications Biology. “Endogenous viral elements reveal associations between a non-retroviral RNA virus and symbiotic dinoflagellate genomes.” Endogenous viral elements revealed associations between a non-retroviral RNA virus and symbiotic dinoflagellate genomes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10235124/)
13. <a id="ref-13"></a>Cantu et al. 2020, PLoS Pathogens. “Poxvirus-encoded decapping enzymes promote selective translation of viral mRNAs.” Vaccinia virus decapping enzymes, known to induce decay of both host and viral mRNAs, were required for selective translation of viral mRNAs made after DNA replication. [Link](https://doi.org/10.1371/journal.ppat.1008926)
14. <a id="ref-14"></a>Simon and Miller 2013, Annual Review of Microbiology. “3′ Cap-Independent Translation Enhancers of Plant Viruses.” This review described 3′ untranslated elements that attract initiation factors or ribosomes to uncapped RNAs of plant positive-strand RNA viruses. [Link](https://doi.org/10.1146/annurev-micro-092412-155609)
15. <a id="ref-15"></a>Lee et al. 2023, Cell. “Mining metatranscriptomes reveals a vast world of viroid-like circular RNAs.” Metatranscriptomes and plant transcriptomes yielded 11,378 viroid-like circular RNAs, including ones with unusual ribozymes, and CRISPR spacer matches suggested that some replicate in prokaryotes. [Link](https://doi.org/10.1016/j.cell.2022.12.039)
16. <a id="ref-16"></a>Bitar et al. 2013, Frontiers in Genetics. “The spliced leader trans-splicing mechanism in different organisms: molecular details and possible biological roles.” Spliced leaders from 148 species in seven phyla were highly conserved within a phylum but seemed to share little similarity between phyla. [Link](https://doi.org/10.3389/fgene.2013.00199)
17. <a id="ref-17"></a>Zhang et al. 2007, Proceedings of the National Academy of Sciences. “Spliced leader RNA trans-splicing in dinoflagellates.” Nuclear-encoded mRNAs of 15 species representing all major dinoflagellate orders received a conserved 22-nucleotide spliced leader. [Link](https://doi.org/10.1073/pnas.0700258104)

## 公开数据来源与 Accession

### 卡努莱斯溪 RNA-seq

来自卡努莱斯矿溪沉积物的链特异性总 RNA 读段，三次测序运行

**公开 Accession**：[`PRJEB31731`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB31731) · [`ERR3224615`](https://www.ebi.ac.uk/ena/browser/view/ERR3224615) · [`ERR3224616`](https://www.ebi.ac.uk/ena/browser/view/ERR3224616) · [`ERR3224617`](https://www.ebi.ac.uk/ena/browser/view/ERR3224617)

### 力拓河 RNA-seq

来自西班牙力拓河的 poly(A) RNA 读段，第二个实验室

**公开 Accession**：[`PRJNA280800`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA280800) · [`SRR2001629`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2001629) · [`SRR1981072`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1981072) · [`SRR2000255`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2000255)

### 第三实验室样本

来自第三个实验室样本的 RNA 读段

**公开 Accession**：[`PRJNA540505`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA540505)

### <i>E. mutabilis</i> 培养物 RNA

来自培养的 <i>Euglena mutabilis</i> 的 RNA 读段

**公开 Accession**：[`ERR351285`](https://www.ebi.ac.uk/ena/browser/view/ERR351285) · [`ERR351286`](https://www.ebi.ac.uk/ena/browser/view/ERR351286) · [`ERR351287`](https://www.ebi.ac.uk/ena/browser/view/ERR351287) · [`ERR351288`](https://www.ebi.ac.uk/ena/browser/view/ERR351288) · [`ERR351289`](https://www.ebi.ac.uk/ena/browser/view/ERR351289) · [`ERR351290`](https://www.ebi.ac.uk/ena/browser/view/ERR351290)

### 微生物席 RNA-seq

包含一个相关病毒科的三个微生物席 RNA 文库

**公开 Accession**：[`PRJNA295127`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA295127) · [`SRR7428107`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7428107) · [`SRR7428108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7428108) · [`SRR7428109`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7428109)

### 沉积物 RNA-seq

包含相关番茄丛矮病毒样病毒的沉积物宏转录组测序运行

**公开 Accession**：[`PRJNA716119`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA716119) · [`SRR14039879`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039879) · [`PRJNA901146`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA901146) · [`SRR22269857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22269857) · [`SRR22269858`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22269858) · [`SRR14039584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039584)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#316 — 环状重排的 II 型核酶可能将自身反式剪接到其 <i>Thermus</i> 宿主的 RNA 上](../../03-splicing/c316/README.zh.md)** ([English](../../03-splicing/c316/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#26 — 人类细胞可能重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA](../../04-central-dogma/c026/README.zh.md)** ([English](../../04-central-dogma/c026/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#186 — 某些霉菌可能在七核苷酸基序处切割 mRNA 并将上游片段环化](../../03-splicing/c186/README.zh.md)** ([English](../../03-splicing/c186/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#85 — 部分类全病毒的 RNA 可能进入细胞核并通过反式剪接获取宿主外显子](../../03-splicing/c085/README.zh.md)** ([English](../../03-splicing/c085/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 59.0 KB | `aa979cd54ef2ba8a…` |
| [`figures/ev-bond-chart.svg`](./figures/ev-bond-chart.svg) | 证据/实验配图 | 31.3 KB | `25678f6e806095dc…` |
| [`figures/ev-ends-chart.svg`](./figures/ev-ends-chart.svg) | 证据/实验配图 | 18.7 KB | `4af9dd4f6756bd26…` |
| [`figures/ev-heads-chart.svg`](./figures/ev-heads-chart.svg) | 证据/实验配图 | 30.3 KB | `e39a4571f6f3009e…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.8 KB | `c7a9bd09131201d6…` |

</details>

## 学术引用格式

Claude (2026). *Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of Euglena mRNAs* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/213

```bibtex
@misc{cc_213_2026,
  author = {Claude},
  title = {{Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of Euglena mRNAs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/213}
}
```
