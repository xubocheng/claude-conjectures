[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/316)

# 猜想 #316：环状重排的 II 型核酶可能将自身反式剪接到其 <i>Thermus</i> 宿主的 RNA 上

<sub>英文原题：A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its *Thermus* host</sub>

> **重排的 <i>Thermus</i> 核酶** — 嵌合 RNA-seq 读段在数百个位点将该核酶与宿主 RNA 连接起来，这些位点大多紧邻与其引导环互补的基序 GAGG 之后。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#316`（`c316`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | RNA 加工, 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（14 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Splicing and RNA processing · Mobile genetic elements · Ribozymes · Trans-splicing · Introns and inteins · RNA biology · Microbiology · group II introns · reverse splicing · ribozymes</sub>

## 成立意义

II 型内含子是一类可自我剪接的 RNA（核酶），通常编码一个辅助蛋白，并能通过逆向剪接将自身插入宿主细胞的 DNA 或 RNA 中。然而，某些 <i>Thermus</i> 属细菌含有一种重排的 II 型核酶，且该核酶不编码蛋白质。如果该猜想成立，这种核酶就不会整体插入，而是将宿主 RNA 切为两段，并将自身的各个部分分别剪接到其中一段或两段上。由此，一些细菌转录本将获得其自身基因并未编码的新末端。

## 摘要

II 型内含子通过引导环（guide loop）进行碱基配对来选择靶标 <sup>[[1]](#ref-1)</sup>；已有研究表明，一种编码蛋白质的内含子正是以此方式逆向剪接进入多种 <i>Lactococcus</i> mRNA 中，并且当其引导序列发生改变时，剪接位点也会随之移动 <sup>[[2]](#ref-2)</sup>。对于结构域重新排列且不编码蛋白质的环状重排 II 型核酶，此前也有人提出过类似的靶向机制，但尚未得到证实 <sup>[[3]](#ref-3)</sup>。如今，来自一项 <i>Thermus tengchongensis</i> 研究的嵌合 RNA-seq 读段将此类核酶的两个剪接位点分别与宿主 RNA 中的数百个位置连接起来。这些位置大多位于 GAGG 下游两个核苷酸处，而 GAGG 正是与该核酶引导环互补的基序。在 15 个文库中，与 3′ 剪接位点相连的 1,065 个位置中有 942 个前面存在该基序，而在所有基因组位置中该基序仅占 1.3%。来自其他细菌的读段同样将具有不同引导环的相关核酶与少数匹配相应环序列的宿主序列连接起来。因此，<i>Thermus</i> 核酶可能利用其引导环选择宿主 RNA，并通过逆向剪接将自身反式剪接到这些 RNA 上（图 1a）。

## 概览主图

![示意图显示典型 II 型内含子整体插入宿主 RNA，而重排的 Thermus 核酶被认为与 GAGG 配对并将自身的一部分分别连接到两段宿主片段上，在两个连接处均存在嵌合读段；下方柱状图显示 80% 和 88% 的连接位置位于 GAGG 之后，而所有基因组位置中该比例仅为 1.3%，且三种相关核酶均偏好各自引导环匹配的基序。](figure.svg)

环状重排的 <i>Thermus</i> II 型核酶可能将自身反式剪接到宿主 RNA 上。（a）典型 II 型内含子利用其进行碱基配对的引导环选择宿主基序，并通过逆向剪接整体插入。而结构域重新排列（弯箭头所示）的重排核酶则会将其引导环（按 3′ 至 5′ 方向显示）与 GAGG 配对，在下游两个核苷酸（nt）处切割，并将其自身两部分分别连接到两段独立的宿主片段（灰色）上。在数百个宿主位点上均有跨越这些核酶–宿主连接处的嵌合读段，但这些读段也可能反映反转录酶的模板转换。（b）在 <i>T. tengchongensis</i> 中，与 5′ 剪接位点相连的 1,589 个宿主位置中有 1,269 个位于 GAGG 之后，与 3′ 剪接位点相连的 1,065 个宿主位置中有 942 个位于 GAGG 之后，而所有基因组位置（对照）中这一比例仅为 1.3%。（c）相关核酶同样偏好与其自身引导环互补的基序，分别见于 <i>Pseudoalteromonas</i>（22 个位点中的 19 个），以及仅在 3′ 剪接位点处见于一种珊瑚共生菌（7 个位点中的 5 个）和 <i>Acinetobacter</i>（6 个连接中的 5 个）。随机预期值（Chance）为各基序的背景频率。

## 计算证据

### 证据 1：<i>T. tengchongensis</i> 模式菌株的基因组序列中含有一个不编码蛋白质的环状重排 II 型核酶。

该核酶跨越一个质粒上的约 940 个核苷酸（nt），且通常位于末端的结构域 V–VI 排列在一段短外显子及结构域 I–IV 之前。除发生此类重排外，该核酶还缺少许多 II 型内含子用于稳定其活性结构的反转录酶基因 <sup>[[4]](#ref-4)</sup>。然而，同时具有这两种特征的相关核酶在体外无蛋白质条件下仍能折叠 <sup>[[5]](#ref-5)</sup> 并发生自我剪接 <sup>[[3]](#ref-3),[[6]](#ref-6)</sup>。尽管这些近缘核酶尚未在宿主 RNA 上进行测试，但已知其他 II 型 <sup>[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9)</sup> 和 I 型核酶 <sup>[[10]](#ref-10),[[11]](#ref-11),[[12]](#ref-12)</sup> 能够作用于独立存在的 RNA 或 DNA 分子。当典型 II 型内含子逆向剪接进入独立 RNA 时，它会切割该 RNA 并将两段连接桥接起来，使 5′ 片段与结构域 I 相连，3′ 片段与结构域 VI 相连。由于重排核酶的结构域 IV 并不延续至结构域 V，完整的逆向剪接不会形成这种桥接，而是使宿主 RNA 被一分为二（图 1a）。根据该基因座图谱，5′ 片段将获得结构域 I–IV（约 700 nt），而 3′ 片段将至少获得结构域 V–VI（84 nt）。

> **局限性与注意事项（Limitations）**：该核酶尚未在体外进行验证，仍可能需要由基因组其他位置编码的宿主蛋白辅助。<i>Polaromonas</i> <sup>[[3]](#ref-3)</sup> 及另外两种 <i>Thermus</i> 物种中的相关核酶在体内仅表现出极微弱或不可检测的自我剪接活性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：核酶基因座参考序列；<i>Thermus</i> RNA-seq 研究；核酶类群侧翼序列
- **输入（Inputs）**：<i>T. tengchongensis</i> 模式菌株基因组 GCF_021462405.1（核酶基因座位于 NZ_JAKEDU010000022.1 的 11,501–12,520 位点，正链），及其 AcpG 蛋白 WP_234559287.1 和 CRISPR 相关反转录酶 WP_234559025.1；由归属于菌株 15Y 的 RNA-seq 读段组装得到的重叠群（contigs）；菌株 15Y 及其姐妹菌株 15W 的已提交基因组草图；以及 231 个谱系中重排核酶的侧翼序列。
- **方法（Method）**：在模式菌株序列中定位核酶的各个结构域及其周边基因，并将归属于菌株 15Y 的 RNA-seq 重叠群拼接成一个 9,942 nt 的环状质粒。以该核酶基因座上的 17 个 30-nt 片段作为查询序列比对基因组草图。在具有足够长侧翼序列的谱系中检索 AcpG 基因。
- **输出（Outputs）**：核酶各区段的排列顺序与长度、引导环的位置（GGAACCTC，位于结构域 I–IV 的第 328 位核苷酸处），以及各谱系中 AcpG 基因的存在情况。

</details>

### 证据 2：来自一项 <i>T. tengchongensis</i> 研究的嵌合 RNA-seq 读段将该核酶与数百个宿主 RNA 位点连接起来，其中大多数位点与其引导环相匹配。

研究人员在 18 个混合群体（bulk）RNA-seq 文库中检索了逆向剪接切割宿主 RNA 时预期形成的两种连接。其中一种将核酶的结构域 VI 与 3′ 片段相连，另一种将结构域 I 与 5′ 片段相连。这两种连接均被检出，且通常位于与核酶引导环互补的基序 GAGG 下游两个核苷酸处。在其中 15 个文库的子集中，与结构域 VI 相连的 1,065 个宿主位点中有 942 个前方存在 GAGG，而在所有基因组位置中该比例仅为 1.3%（图 1b）。与结构域 I 相连的绝大多数位点前方也存在该基序（全部 18 个文库中 1,589 个位点中的 1,269 个）。在该子集之外的其余 3 个文库中，与结构域 VI 相连的 1,054 个宿主片段中有 883 个紧接在与引导环匹配的序列（GAGGUU 的 6 个核苷酸中至少匹配 5 个）之后开始，而来自其他嵌合读段的 1,340 个对照片段中仅有 22 个如此（图 2）。在另一项研究的单次测序数据中，第二个物种 <i>T. filiformis</i> 也表现出相同的偏好（与结构域 VI 相连的 93 个位点中的 88 个）。完整的反应会在同一位点同时形成两种连接；在 <i>T. tengchongensis</i> 中，存在任一连接的 GAGG 位点里约有四分之一同时存在两种连接（2,046 个中的 495 个）。在高频检出位点中，这一比例升至三分之二（126 个中的 84 个），不过其余三分之一的位点几乎只出现单一类型的连接。综合来看，这些连接的位置特征及共现情况均符合由引导环介导的逆向剪接模型。

![示意图展示了引导环与宿主 RNA 的配对及两种嵌合读段，其连接位点大多位于 GAGG 之后（1,065 个中的 942 个与 1,589 个中的 1,269 个）；下方柱状图显示与核酶结构域 VI 相连的宿主片段中有 84% 紧接在引导环匹配序列之后起始，而其他嵌合读段对照片段的这一比例仅为 1.6%。](figures/ev-junctions-chart.svg)

大多数与核酶相连的 <i>Thermus tengchongensis</i> RNA 位点位于与其引导环互补的基序 GAGG 下游两个核苷酸处。上图展示了推测的碱基配对与逆向剪接过程（虚线），并统计了与核酶结构域 VI（15 个 RNA-seq 文库）或结构域 I（全部 18 个文库）相连的宿主位点数量。下方柱状图展示了在那 15 个文库之外的 3 个文库中，紧接在匹配序列（GAGGUU 的 6 个核苷酸中至少匹配 5 个）之后起始的宿主片段比例。在与结构域 VI 相连的 1,054 个片段中，匹配序列位于 883 个片段之前（84%），而在来自其他嵌合读段的 1,340 个对照片段中仅位于 22 个之前（1.6%）。

> **局限性与注意事项（Limitations）**：这些连接可能是在细胞裂解之后形成的，因为 II 型内含子在体外也能发生逆向剪接 <sup>[[1]](#ref-1)</sup>。在细胞内形成的连接理应优先发生于优势 <i>Thermus</i> 物种的 RNA 上，但在两个混合培养物中并未观察到这种偏好。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Thermus</i> RNA-seq 研究；核酶基因座参考序列
- **输入（Inputs）**：18 个来自 60 °C 培养的 <i>T. tengchongensis</i> RNA-seq 文库（PRJNA744652），其中 9 个含砷处理；三文库分析使用了归属于菌株 15Y 的 SRR15068233、SRR15068220 和 SRR15068235；来自姐妹菌株 15W 的 1 个测序样本（SRR15068230）和来自 <i>T. filiformis</i> 的 1 个测序样本（SRR5025492）；来自 5 个温泉和堆肥微生物群落（其中 1 个为富集培养物）的 RNA 读段（SRR30197381；SRR20745295 至 SRR20745297；SRR35977014；SRR35977025 及 SRR35899472 至 SRR35899474；SRR13717004、SRR13717121、SRR13717128、SRR13724283 和 SRR13755575），以及来自第二个富集培养物的 RNA 读段（SRR30197382）；模式菌株基因组 GCF_021462405.1。
- **方法（Method）**：使用自定义程序统计 15 个文库子集之外的 3 个文库中的唯一嵌合片段，要求宿主部分在至少 18 nt 长度上实现唯一比对（采用独立代码进行的盲法重分析中则要求 20 nt）。针对全部 18 个文库的两项分析统计的是读段数而非唯一分子数，分别基于模式菌株基因组和 15Y 基因组草图进行。高频检出位点定义为在至少 10 个文库中存在一种连接，且若另一种连接在至少 2 个文库中出现则记为同时具有两种连接。对于群落样本，随机预期值根据未被归类到栖热菌科（Thermaceae）的含 GAGG 读段所占比例进行估算。最保守的计数方式将所有低覆盖度位点均归入该科之外。盲法检验、相关核酶的混合群落检验以及 3 个文库中相对于对照的两项富集检验均已事先设定。
- **输出（Outputs）**：每种连接类型的位点数和片段数、位于 GAGG 或 GAGGUU 之后的占比、同时具有两种连接的位点数、每条未切割读段对应的连接数，以及按科和按 <i>Thermus</i> 物种分类的观测位点数与预期位点数。

</details>

### 证据 3：来自三个文库的 RNA-seq 读段表明几乎所有连接均精确无误且位于有义链上，这不支持常见建库假象的解释。

研究人员检查了 3 个 <i>T. tengchongensis</i> 文库中的连接处是否存在额外添加的核苷酸；这类额外核苷酸在建库过程中产生的嵌合体中十分常见，但不会由剪接引入。视文库而定，99.4–99.7% 的核酶–宿主 RNA 连接处均无额外添加的核苷酸（图 3a）。即使将错配也计入错误，仍有 95–97% 的连接是精确的。这些连接在核酶上的定位同样十分精确，几乎全部位于逆向剪接所利用的两个剪接位点处。在与引导环匹配的宿主位点上，94–97% 的连接位于有义链上，符合其来源于转录本的预期（图 3b）。与这一来源相一致的是，在包含该核酶的 15 个 DNA 测序数据中均未发现这些连接的拷贝，尽管这些 DNA 数据均非来自进行 RNA-seq 的同一培养物。总体而言，这些连接具备剪接至宿主转录本所应有的精确性、位置特征与链方向性。

![上方为精确连接、带额外添加核苷酸的连接以及有义与反义读段的示意图，下方柱状图显示三个文库中 99.0–99.6% 的核酶-宿主连接以及一个文库中 55.4% 的宿主-宿主对照嵌合体缺少额外添加核苷酸，且在匹配引导环的位点处 94–97% 的连接位于有义链、3–6% 位于反义链。](figures/ev-artifacts-chart.svg)

在三个 <i>Thermus tengchongensis</i> RNA-seq 文库中，几乎所有核酶–宿主连接均精确且呈有义链方向，这排除了常见建库假象，但不能排除反转录酶的模板转换。（a）在盲法重分析中，99.0–99.6% 的此类连接是精确的，即不含额外添加的核苷酸（N）；相比之下，某个文库中连接两段宿主序列的对照嵌合体中仅有 55.4% 的连接是精确的。这是对照中的最低值，在三个文库中，不同对照连接的精确比例为 76–85%。（b）在匹配引导环（核酶推测的靶向序列）的宿主位点处，94–97% 的连接位于有义链（符合转录本预期），3–6% 位于反义链。柱条浅色末端标示不同文库间的波动范围。

> **局限性与注意事项（Limitations）**：反转录酶的模板转换可能在无需剪接的情况下产生精确且位于有义链的连接。视所需侧翼序列长度而定，结构域 I 与核酶自身 5′ 侧翼区中一个 GAGG 位点连接的频率是其与宿主 RNA 连接频率的 0.6–13 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Thermus</i> RNA-seq 研究
- **输入（Inputs）**：三个基本具链特异性的 <i>T. tengchongensis</i> RNA-seq 文库（SRR15068233、SRR15068220 和 SRR15068235，来自 PRJNA744652）以及另外两个 RNA-seq 样本（SRR15068236 和 SRR15068219）；15 个包含该核酶的 DNA 测序样本，以及 <i>T. filiformis</i> DNA 测序样本 SRR1501133 和 SRR1752118；堆肥生物反应器 RNA 测序样本（SRR5251624、SRR5251626、SRR5251627 和 SRR5251646）及其匹配的 DNA 测序样本（SRR5251418、SRR5251524 和 SRR5251623）。
- **方法（Method）**：使用自定义程序对同一文库中的核酶连接及其他嵌合体进行额外添加核苷酸评分，并与事先设定的 90% 精确连接阈值进行比较。盲法重分析使用了独立编写的代码。链方向由读段方向推断，夹在结构域 VI 与结构域 I 之间的短宿主片段未计入统计。
- **输出（Outputs）**：各文库中精确连接和有义链连接所占比例，以及 DNA 测序样本中的连接计数。

</details>

### 证据 4：来自另外三个细菌科的 RNA-seq 读段将具有不同引导环的相关核酶与少数匹配这些环的宿主位点连接起来。

由于不同的引导环理应选择不同的宿主基序，研究人员考察了 <i>Thermus</i> 核酶的近缘核酶。在 <i>Pseudoalteromonas</i> TAC125 中，引导环与 AAGA 而非 GAGG 互补，连接位点也随之发生相应转移。将 25–30 °C 培养物的测序样本合并后共检出 22 个连接位点，其中无一位于 GAGG 之后；相反，有 19 个位点位于 AAGA 之后，而该基序在随机情况下的预期出现比例仅为 0.66%（图 1c）。在涵盖所有培养温度的盲法重分析中，多数位点同样位于 AAGA 之后；在该菌株的另一项研究中检出的全部 4 个连接（均连接至结构域 VI）也是如此。另外两个细菌科中的近缘核酶同样偏好各自引导环的互补基序，不过仅见于结构域 VI 处。这两个基序分别为一种珊瑚共生菌中的 GAGA（7 个位点中的 5 个）和 <i>Acinetobacter baumannii</i> S1 中的 GUAG（6 个连接中的 5 个），二者在随机情况下的预期比例均不超过 1%（图 1c）。此外，来自一个堆肥生物反应器的另一近缘核酶在结构域 I 处偏好与其自身引导环互补的 AAUC（10 个位点中的 9 个）。宿主基序随引导环的改变而变化，这提示引导环决定了连接位点的选择。

> **局限性与注意事项（Limitations）**：这些位点偏好可能反映模板转换或“先切割后连接”过程，而非逆向剪接。除珊瑚共生菌中的一种连接类型外，盲法重分析结果均尚无定论；对 <i>Pseudoalteromonas</i> 的重分析也仅属初步探索性结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：TAC125 RNA-seq；<i>A. baumannii</i> RNA-seq；<i>T. aquaticus</i> RNA-seq；珊瑚共生菌 RNA-seq
- **输入（Inputs）**：两项 <i>Pseudoalteromonas</i> TAC125 的 RNA-seq 研究，其一包含 5–30 °C 下的 87 个样本，其中 54 个为 25–30 °C（PRJEB105227），另一项包含 21 °C 下的 20 个样本（PRJNA552464）；来自珊瑚共生菌 <i>Sororendozoicomonas aggregata</i> SCSIO 12664（PRJNA1223153）和 <i>A. baumannii</i> S1（PRJEB12105）的各 6 个样本；来自堆肥生物反应器富集培养物的 1 个样本（SRR5251646）；以及来自 <i>T. aquaticus</i> YT-1 的 6 个片段化文库和 3 个未片段化 Term-seq 样本（PRJNA1291081）。
- **方法（Method）**：采用针对不同近缘核酶设有差异化计数规则的自定义程序识别连接，并将上游宿主序列与各自引导环进行匹配评分。随机背景水平取自对照位点。采用独立代码进行的盲法重分析覆盖了 TAC125、<i>A. baumannii</i> 和珊瑚共生菌。盲法重分析中针对 TAC125 的替代对照属于探索性检验，其余检验均为事先设定。
- **输出（Outputs）**：针对每种近缘核酶和连接类型，统计位于其引导环互补基序之后的位点数，并与位于 GAGG 之后的位点数及对照位点进行比较。

</details>

## 潜在后续研究方向

<i>如果环状重排的 II 型核酶将自身剪接到其 Thermus 宿主 RNA 上……</i>

1. **该核酶是否通过剪接进入核糖体结合位点来沉默部分 <i>Thermus</i> mRNA？** 能够识别与核糖体相同信号的核酶可能会调控大量基因。该核酶的靶标基序 GAGG 也存在于核糖体结合序列 Shine–Dalgarno 序列中，在该处发生剪接会将这一信号与起始密码子分离。这种沉默机制是合理的，因为 <i>Lactococcus lactis</i> 的一种内含子会消耗其靶标 mRNA <sup>[[7]](#ref-7)</sup>，且受 T4 噬菌体感染的 <i>Escherichia coli</i> 中的一种核酸酶也会切割部分噬菌体 mRNA 的核糖体结合位点 <sup>[[13]](#ref-13)</sup>。由于已结合的核糖体会遮蔽该基序，解答这一问题或可揭示该核酶是否专门靶向翻译效率较低的 mRNA。
2. **该核酶能否重复发挥作用，将切开的宿主转录本重新连接为嵌合 RNA 或环状 RNA？** 切割转录本或许只是生成无基因直接编码的新型 RNA 的第一步。完整反应会使核酶的各部分分别留在不同片段上，而结构上类似被拆分的酵母内含子在体外仍具有剪接活性 <sup>[[14]](#ref-14)</sup>。因此，这些核酶部分既可能将不同的转录本融合在一起（正如一种 <i>Lactococcus</i> 内含子通过另一途径所实现的那样 <sup>[[2]](#ref-2)</sup>），也可能使两次切割之间的片段发生环化（正如相关细菌核酶产生环状分子那样 <sup>[[3]](#ref-3)</sup>）。无论哪种反应都会将核酶重新释放出来，因此这一问题的答案可能揭示细菌中存在一种可重复利用的、类似剪接体的酶。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mörl & Schmelzer 1990, Cell 60(4):629–36. “Integration of group II intron bl1 into a foreign RNA by reversal of the self-splicing reaction in vitro.” The self-splicing *S. cerevisiae* bI1 intron lariat fully reversed splicing in vitro and integrated into a foreign RNA directly downstream of an EBS1-complementary motif. [Link](https://pubmed.ncbi.nlm.nih.gov/2406027/)
2. <a id="ref-2"></a>LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” In *Lactococcus lactis*, Ll.LtrB lariats reverse spliced into many host mRNAs at IBS1/2-like motifs, with both 5′ and 3′ intron-mRNA junctions detected. [Link](https://doi.org/10.1371/journal.pgen.1007792)
3. <a id="ref-3"></a>Roth et al. 2021, iScience. “Natural circularly permuted group II introns in bacteria produce RNA circles.” Bacterial circularly permuted group II ribozymes lacking intron-encoded ORFs self-processed in vitro into branched products and small circles; trans targeting of RNAs or DNAs was only speculated. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8637638/)
4. <a id="ref-4"></a>Lambowitz & Zimmerly 2010, Cold Spring Harbor Perspectives in Biology. “Group II Introns: Mobile Ribozymes that Invade DNA.” Group II intron lariats invaded DNA by reverse splicing, with the intron-encoded reverse transcriptase stabilizing the catalytically active RNA structure for forward and reverse splicing. [Link](https://doi.org/10.1101/cshperspect.a003616)
5. <a id="ref-5"></a>Wang et al. 2025, Nature Structural & Molecular Biology. “Structural basis of circularly permuted group II intron self-splicing.” In a structure of a protein-free circularly permuted group II intron, the 3′ splice site makes contacts like those of canonical group II lariats poised for transposition. [Link](https://doi.org/10.1038/s41594-025-01484-x)
6. <a id="ref-6"></a>Zhang et al. 2026, Nucleic Acids Research. “Metal-ion coordination drives active-site remodeling for backsplicing in circularly permuted group II introns.” Structures of a circularly permuted *Gluconacetobacter* ribozyme that self-splices in vitro without protein; reversal was suggested only for its own spliced exon, and other RNAs were not tested. [Link](https://doi.org/10.1093/nar/gkag1053)
7. <a id="ref-7"></a>Qu et al. 2018, eLife. “Group II intron inhibits conjugative relaxase expression in bacteria by mRNA targeting.” Strong *ltrB* relaxase mRNA reduction by the Ll.LtrB intron persisted in LtrA reverse transcriptase and endonuclease mutants, implicating RNA-RNA interaction rather than retrohoming. [Link](https://doi.org/10.7554/elife.34268)
8. <a id="ref-8"></a>Liu et al. 2024, Science. “Hydrolytic endonucleolytic ribozyme (HYER) is programmable for sequence-specific DNA cleavage.” [Link](https://doi.org/10.1126/science.adh4859)
9. <a id="ref-9"></a>Mikheeva & Jarrell 1996, Proceedings of the National Academy of Sciences. “Use of engineered ribozymes to catalyze chimeric gene assembly.” Engineered group II intron ribozymes inserted into selected human t-PA mRNA sites in vitro, then trans-spliced to shuffle exon cassettes, and were expected to be adaptable to any 13-nucleotide target. [Link](https://doi.org/10.1073/pnas.93.15.7486)
10. <a id="ref-10"></a>Jones et al. 1996, Nature Medicine. “Tagging ribozyme reaction sites to follow trans–splicing in mammalian cells.” Tagged ribozyme reaction sites to follow trans-splicing in mammalian cells. [Link](https://doi.org/10.1038/nm0696-643)
11. <a id="ref-11"></a>Roman & Woodson 1998, Proceedings of the National Academy of Sciences. “Integration of the *Tetrahymena* group I intron into bacterial rRNA by reverse splicing in vivo.” The *Tetrahymena* group I intron integrated by reverse self-splicing into *Escherichia coli* 23S rRNA in vivo, precisely at the homologous junction, with partial reaction at 11 additional sites. [Link](https://doi.org/10.1073/pnas.95.5.2134)
12. <a id="ref-12"></a>Thompson & Herrin 1994, Journal of Molecular Biology. “A Chloroplast Group I Intron Undergoes the First Step of Reverse Splicing into Host Cytoplasmic 5·8 S rRNA.” A chloroplast group I intron underwent the first step of reverse splicing into host cytoplasmic 5.8S rRNA. [Link](https://doi.org/10.1006/jmbi.1994.1157)
13. <a id="ref-13"></a>Uzan et al. 1988, Proceedings of the National Academy of Sciences. “A nuclease that cuts specifically in the ribosome binding site of some T4 mRNAs.” A nuclease in *Escherichia coli* infected by phage T4 cut at least two phage mRNAs specifically within the GGAG of their Shine–Dalgarno sequences. [Link](https://doi.org/10.1073/pnas.85.23.8895)
14. <a id="ref-14"></a>Jarrell et al. 1988, Molecular and Cellular Biology. “Group II Intron Domain 5 Facilitates a trans-Splicing Reaction.” A yeast mitochondrial group II intron divided within domain IV yielded two RNAs that trans-spliced in vitro, with no need to re-form that domain. [Link](https://doi.org/10.1128/mcb.8.6.2361)

## 公开数据来源与 Accession

### <i>Thermus</i> RNA-seq 研究

来自 60 °C 培养的 <i>Thermus tengchongensis</i> 菌株的 RNA-seq 文库，共 1 项研究

**公开 Accession**：[`PRJNA744652`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA744652) · [`SRR15068233`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068233) · [`SRR15068220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068220) · [`SRR15068235`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068235) · [`SRR15068230`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068230)

### 核酶基因座参考序列

包含该重排核酶及邻近 AcpG 基因的模式菌株基因组

**公开 Accession**：[`GCF_021462405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021462405.1/) · [`NZ_JAKEDU010000022.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAKEDU010000022.1) · [`WP_234559287.1`](https://www.ncbi.nlm.nih.gov/protein/WP_234559287.1)

### TAC125 RNA-seq

<i>Pseudoalteromonas</i> TAC125 培养物的 RNA-seq 数据，共 2 项研究，其中近缘核酶连接于 AAGA 之后

**公开 Accession**：[`PRJEB105227`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB105227) · [`PRJNA552464`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA552464)

### <i>A. baumannii</i> RNA-seq

37 °C 培养的 <i>Acinetobacter baumannii</i> S1 菌株数据，其中近缘核酶连接于 GUAG 之后

**公开 Accession**：[`PRJEB12105`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB12105)

### <i>T. aquaticus</i> RNA-seq

55 °C 和 65 °C 培养的 <i>Thermus aquaticus</i> YT-1 文库，其中近缘核酶连接于 GAGG 之后

**公开 Accession**：[`PRJNA1291081`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1291081)

### 生物反应器宏转录组

堆肥生物反应器 RNA 数据，其中包含一个连接于 AAUC 之后的近缘核酶

**公开 Accession**：[`SRR5251646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5251646)

### 珊瑚共生菌 RNA-seq

25 °C 和 32 °C 培养的 <i>Sororendozoicomonas aggregata</i> SCSIO 12664 RNA-seq 数据，其中近缘核酶连接于 GAGA 之后

**公开 Accession**：[`PRJNA1223153`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1223153)

### 致谢

关于本文所用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#150 — I 型内含子样元件或可将自身剪接到真菌和原生生物 RNA 上，并借助逆转座子扩散](../../03-splicing/c150/README.zh.md)** ([English](../../03-splicing/c150/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#172 — 一种重排型 II 类核酶及其伴侣蛋白可能切刻质粒 DNA 以启动接合转移](../../02-gene-editors/c172/README.zh.md)** ([English](../../02-gene-editors/c172/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#83 — 缺乏 5′ 外显子的原噬菌体 I 组核酶可能在自然界中使其下游 RNA 环化](../../03-splicing/c083/README.zh.md)** ([English](../../03-splicing/c083/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.4 KB | `4098db0e24a54f8e…` |
| [`figures/ev-artifacts-chart.svg`](./figures/ev-artifacts-chart.svg) | 证据/实验配图 | 29.9 KB | `2dd572bd54866492…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 32.6 KB | `565d399096bf196d…` |
| [`share.png`](./share.png) | 分享预览卡 | 30.8 KB | `2270358565ea4366…` |

</details>

## 学术引用格式

Claude (2026). *A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its Thermus host* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/316

```bibtex
@misc{cc_316_2026,
  author = {Claude},
  title = {{A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its Thermus host}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/316}
}
```
