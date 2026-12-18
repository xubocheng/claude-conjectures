[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/13)

# 猜想 #13：部分细菌可能直接摄取而非自行合成其 [FeFe]-氢化酶的双铁辅因子

<sub>英文原题：Some bacteria may import the di-iron cofactor of their [FeFe]-hydrogenase instead of building it</sub>

> **缺乏成熟酶的氢化酶** — 微生物之间可能共享氢代谢所需的辅因子，正如它们共享维生素 B₁₂ 一样。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#13`（`c013`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因进化, 酶与代谢 |
| **数据模态** | 微生物, 代谢, 蛋白质, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（4 条 Accession） · 20 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Enzymes · Membrane proteins · Gene loss · Microbial genomics · Bioinorganic chemistry · [FeFe]-hydrogenase · H-cluster maturation · ABC transporters · Bacteria with [FeFe]-hydrogenase HydA</sub>

## 成立意义

微生物利用 [FeFe]-氢化酶产生或消耗氢气。该酶的功能依赖于一个双铁单元——传统观点认为，这一辅因子必须由每个细胞利用被称为成熟酶（maturase）的蛋白质自行合成。然而，许多细菌虽然保留了该酶，却缺乏任何可检测到的成熟酶，且这些细菌往往编码一种推测的输入蛋白。如果这一猜想成立，那么摄取该双铁单元或其前体将为它们提供自行合成之外的替代途径。如此一来，微生物之间便能够共享这种辅因子，正如它们共享维生素 B₁₂ 一样。

## 摘要

在实验室中，缺乏成熟酶的细胞可以通过摄取人工合成的双铁单元来激活 [FeFe]-氢化酶（HydA）<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。在自然界中，一些古菌和细菌编码 HydA，但似乎缺少一种或多种成熟酶 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>，此前的一项调查也在部分 <i>hydA</i> 基因邻近区域发现了 ATP 结合盒（ABC）转运蛋白基因 <sup>[[6]](#ref-6)</sup>。如今，公共基因组组装数据揭示了数以千计保留了 HydA 却没有任何可检测成熟酶的细菌，数量之多已无法用组装缺口来解释。这些缺乏成熟酶的细菌常常编码一种转运底物未知的推测输入蛋白，通常是一种特定的 ABC 系统，极少数情况下则是 TonB 依赖性受体（图 1a）。在所有编码 HydA 的细菌中，此类输入蛋白出现在 56% 的无成熟酶基因组中，而在编码成熟酶的基因组中这一比例仅为 13%（图 1b）。这一差异在近缘物种之间依然存在（63% 对比 29%），并且对于该 ABC 系统而言，这一规律在新发布的具有高度分化 HydA 的基因组中再次得到印证。因此，在细菌中，无成熟酶条件下 HydA 的保留可能与这些推测的输入蛋白有关，它们或许能够摄取双铁单元或其前体（图 1a）。

## 概览主图

![左图展示拥有成熟酶并自行合成 FeFe-氢化酶双铁单元的细菌，右图展示可能通过推测的 ABC 输入蛋白摄取该单元的无成熟酶细菌；下方柱状图显示推测输入蛋白在 56% 的无成熟酶基因组与 13% 的有成熟酶基因组中存在，以及实测 9,106 个无成熟酶基因组对比最多 770 个由组装缺口导致的预期基因组。](figure.svg)

缺乏成熟酶（即未检测到 HydE、HydF 和 HydG）的细菌保留 [FeFe]-氢化酶（HydA），这可能与一种推测的输入蛋白有关。(a) 成熟酶负责合成 HydA 的双铁单元（左），而无成熟酶细菌可能通过一种底物未知的 ATP 结合盒（ABC）系统摄取该单元或其前体（淡黄色）（右）。虚线表示推测、预期或未发现的成分，基因位置为示意排列。(b) 在编码 HydA 的细菌中，推测的输入蛋白（上述 ABC 系统，或极少见的 TonB 依赖性受体）出现在 9,581 个无成熟酶基因组中的 56%，以及 11,119 个有成熟酶基因组中的 13%。在用于控制谱系背景的 1,377 对最近亲缘基因组（每对中一个无成熟酶、一个有成熟酶）中，相应比例分别为 63% 和 29%。(c) 另一项针对 120,182 个基因组的独立检索发现，有 9,106 个无成熟酶基因组编码具有完整活性位点的 HydA，而由组装缺口导致的假性无成熟酶基因组预期最多不超过 770 个。

## 计算证据

### 证据 1：基因组组装数据揭示数千种细菌编码 [FeFe]-氢化酶（HydA）却无任何可检测的成熟酶，其数量远超组装缺口所能解释的范围。

对基因组分类数据库（GTDB）的检索鉴定出 9,106 个代表性细菌基因组编码具有完整活性位点的 HydA，却同时缺乏全部三种成熟酶 HydE、HydF 和 HydG（图 1c）。这些缺失可能是组装不完整或检索灵敏度不足导致的假象。然而，即使按最宽松的估计，基于基因组完整度建立的模型也认为其中最多只有 770 个可归因于组装缺口（图 2）。此外，落入此类缺口中的基因理应在新发布的近缘物种组装基因组中重新出现，但在接受检验的 1,269 个基因组中，仅有 28 个在近缘基因组中稳定重现了成熟酶。检索方法也具有足够的灵敏度，即使在未纳入检索谱构建的门类中，仍能检出 99.3% 的 HydG 序列和 98.5% 的 HydE 序列。为了排查任何未被注释的基因，研究人员随后对 683 个无成熟酶基因组进行了全部六个阅读框的检索。该检索仅发现 1 个 HydE 片段，未发现 HydG，而在全部 200 个编码成熟酶的对照基因组中均检出了成熟酶。综上所述，这些检验表明绝大多数缺失并非源于组装缺口或被遗漏的近源同源物。

![两条柱状图对比：上方虚线框内为预计因组装缺口而缺失成熟酶基因的最多 770 个基因组（配以断裂基因图谱示意），下方为实际观测到的 9,106 个编码 HydA 却无任何可检测成熟酶的细菌基因组。](figures/ev-absence-chart.svg)

编码 [FeFe]-氢化酶（HydA）却无任何可检测成熟酶的细菌基因组数量，远超由组装缺口所预期的数量。柱状图统计了在所检索的 120,182 个基因组中，编码具完整活性位点 HydA 但未检测到成熟酶（HydE、HydF 或 HydG）的基因组数目。上方柱条显示，根据基因组完整度模型的最宽松估计，组装缺口最多只能解释 770 个基因组；下方柱条显示实际观测到的 9,106 个基因组，括号标出了超出部分。右侧示意图分别描绘了落入组装缺口的成熟酶基因（上）与未被检出成熟酶的情况（下）。基因位置为示意排列。

> **局限性与注意事项（Limitations）**：这些成熟酶可能确实存在，但序列分化程度过高，以致现有检索无法检出 <sup>[[4]](#ref-4)</sup>。真正缺乏成熟酶的细胞也可能通过其他途径（例如 ISC 铁硫簇组装系统）合成双铁单元 <sup>[[3]](#ref-3)</sup>，或者其编码的 HydA 本身处于失活状态 <sup>[[5]](#ref-5)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 代表性基因组；新发布的公共基因组
- **输入（Inputs）**：主数据集包含来自 GTDB R232 版本的 120,182 个代表性细菌基因组，每个基因组完整度至少为 90% 且污染度不超过 5%。具有近乎相同 HydA 的近缘基因组则提取自 2025 年 9 月 4 日至 2026 年 12 月 2 日期间发布的 519,439 个细菌和古菌基因组。
- **方法（Method）**：使用自定义谱隐马尔可夫模型（profile HMM）识别 HydA 及成熟酶，该统计独立于输入蛋白普查。通过留一门法检出率评估检索灵敏度，并依据基因组完整度建模估算由组装缺口引起的预期缺失数。若某基因组在新发布的近完整近缘基因组中，至少有一半编码其中两种或三种成熟酶，则计为成熟酶重现。
- **输出（Outputs）**：记录观测到和预期的无成熟酶基因组数量，以及 HydG 和 HydE 的检出率和各基因组近缘物种的成熟酶编码情况。

</details>

### 证据 2：来自 96 株无成熟酶分离菌株的原始测序读段独立于基因组组装过程，同样支持两种成熟酶 HydG 和 HydE 的缺失。

研究人员直接在那些组装基因组编码 HydA 但无任何可检测成熟酶的细菌分离株原始测序读段中检索 HydG 和 HydE。如果这两个基因仅仅是在组装过程中遗漏，它们仍会按测序深度成比例地保留在原始读段中。在此情形下，这些分离株合计应当产生约 27,800 次 HydG 匹配，但实际仅检出 45 次（图 3）。HydE 的匹配同样稀少，预期约为 33,700 次，实际仅找到 121 次。在这 96 株分离株中，均未检出这两个成熟酶基因中的任何一个；相比之下，HydA 在其中 95 株中被检出，而在全部 49 株编码成熟酶的对照分离株中均检出了这两个成熟酶基因。如此悬殊的落差表明，这些分离株看似缺少上述两个基因并非组装缺陷所致。

![左侧分别示意组装缺口处覆盖两个成熟酶基因的大量原始测序读段，以及几乎不含此类读段的组装基因组；右侧长虚线柱显示 96 株无成熟酶分离株预期约 27,800 次 HydG 匹配和 33,700 次 HydE 匹配，远超实际观测到的 45 次和 121 次。](figures/ev-reads-chart.svg)

原始测序读段支持 96 株无成熟酶细菌分离株中成熟酶 HydG 和 HydE 的缺失，这些分离株的组装基因组均编码 [FeFe]-氢化酶（<i>hydA</i>）但无任何可检测成熟酶。柱状图显示这批分离株的读段匹配总数。若组装过程遗漏了这两个基因，测序深度预测 HydG 应有约 27,800 次匹配、HydE 应有约 33,700 次匹配（上方虚线轮廓柱）；然而实际观测到的匹配数分别仅为 45 次和 121 次（下方）。在全部 49 株编码成熟酶的对照分离株中均检出了两种成熟酶（图中未示出）。左侧的测序读段与基因位置均为示意。

> **局限性与注意事项（Limitations）**：大多数无成熟酶基因组来源于宏基因组，且未经过此项检验，因此组装或分箱（binning）假象仍可能解释部分表面上的缺失。即便在分离株中，基于原始读段的检索也无法检出序列高度分化的成熟酶基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：原始测序读段
- **输入（Inputs）**：原始基因组测序读段来自 96 株组装结果呈无成熟酶特征的细菌分离株。
- **方法（Method）**：使用自定义程序直接在未组装的读段中检索 HydG 和 HydE 序列，并根据测序深度估算若基因存在时各自应产生的预期匹配数。
- **输出（Outputs）**：分别对 96 株分离株中每种成熟酶的观测匹配数与预期匹配数进行求和统计。

</details>

### 证据 3：基因组普查表明，无成熟酶基因组显著富集底物未知的推测输入蛋白，即便在与其近缘物种比较时亦是如此。

在编码 HydA 的细菌中，研究人员将 9,581 个未检测到成熟酶的基因组与 11,119 个编码成熟酶的基因组进行了比较。在这项普查中，推测的输入蛋白（一种特定的 ABC 系统，或极少数情况下的 TonB 依赖性受体）出现在 56% 的无成熟酶基因组中，而在其余基因组中仅占 13%（图 4）。另一项补充纳入了第三个信号较弱的候选蛋白（HymD）的独立统计显示，在 100,143 个不含 HydA 的基因组中，仅在 211 个基因组中发现了推测的输入蛋白。为控制进化谱系背景，研究人员在物种树上的 1,377 对最近亲缘基因组（其中 1,199 对属于同科、753 对属于同属，每对包含一个无成熟酶基因组和一个有成熟酶基因组）中重复了这一比较。输入蛋白出现在 63% 的配对无成熟酶基因组中，而在其编码成熟酶的近缘对照中仅为 29%（图 4）。在这些配对中，有 517 对仅在无成熟酶基因组中存在输入蛋白，而呈现相反情况的仅有 47 对（同属内部为 266 对对比 20 对）。然而，这些输入蛋白最初正是因其在普查中的富集特征而被挑选出来的，这可能会人为放大二者之间的差异。因此，研究人员通过两种方式对该 ABC 系统进行了重新检验。首先，利用半数分类科独立选取了一个狭窄的 ABC 结合蛋白分支。在留出的另一半科中，有 108 对仅在无成熟酶基因组中拥有该分支，而相反情况仅有 16 对。其次，在具有高度分化 HydA 的新发布基因组中，即便对进化谱系、基因组大小以及 ABC ATP 酶数量进行匹配后，该 ABC 系统依然呈现出相同的分布模式（42 对对比 8 对）。相比之下，在相同的匹配基因组中，72 个对照基因家族中的绝大多数均未表现出此类富集（少数例外包括一个编码于 <i>hydA</i> 邻近区域的基因家族）。因此，与该 ABC 系统的关联在这些较新的基因组中依然成立。

![分组柱状图显示，在全量普查中 56% 的无成熟酶基因组存在推测的输入蛋白，而有成熟酶基因组为 13%；在配对最近亲缘基因组中，二者分别为 63% 和 29%。](figures/ev-census-chart.svg)

无成熟酶基因组（编码 [FeFe]-氢化酶 HydA 但无任何可检测成熟酶，叉号标记）相较于同时编码 HydA 和成熟酶的对照基因组（圆点标记）显著富集推测的输入蛋白。柱状图表示编码推测输入蛋白（定义为一种特定的 ATP 结合盒系统，或极少数情况下的 TonB 依赖性受体）的基因组百分比。在全量普查（上）中，输入蛋白出现在 56% 的无成熟酶基因组和 13% 的对照基因组中；在 1,377 对最近亲缘基因组（下）中，输入蛋白出现在 63% 的无成熟酶基因组和 29% 的对照基因组中。由于这些输入蛋白是根据其在普查中的富集度挑选的，这种筛选方式可能会放大对比差异。

> **局限性与注意事项（Limitations）**：这些推测的输入蛋白可能转运其他配体，或仅仅是与 <i>hydA</i> 发生遗传连锁（搭便车），而非直接供应双铁单元。在无成熟酶基因组中，未携带输入蛋白的基因组其 HydA 序列并未呈现出比携带输入蛋白者更明显的退化迹象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 细菌和古菌基因组；Pfam 家族；PDB 3HN0
- **输入（Inputs）**：普查基于基因组分类数据库（GTDB），狭窄的 ABC 分支则在 6,772 个基因组中进行分析。独立统计覆盖了 10,418 个无成熟酶基因组、10,943 个有成熟酶基因组以及 100,143 个不含 HydA 的基因组。新发布的基因组指 2025 年 9 月 3 日之后公开的基因组。利用 PDB 3HN0 结构检视了一个相关 ABC 结合蛋白的配体结合口袋。
- **方法（Method）**：在探索性分析中从氢化酶操纵子提取包括 NMT1 样 ABC 系统在内的候选输入蛋白，并使用谱隐马尔可夫模型进行打分。仅当无成熟酶基因组的 HydA 结构完整时，才对其进行配对或退化检验。狭窄 ABC 分支从 106 个 NMT1 折叠结合蛋白分支中选出，未依赖普查所用的检索谱。新发布基因组则用该检索谱按每个分类科一对的方式进行打分，且将与早期序列一致性低于 95% 的 HydA 记为分化型 HydA。在 HydA 系统发育树和物种树上对成熟酶丢失进行建模，并在近缘物种间通过包含 dN/dS 在内的三项预设阈值指标比较基因退化程度。
- **输出（Outputs）**：分析提供了每类基因组中输入蛋白的出现频率、仅一方拥有输入蛋白的配对数目，以及成熟酶丢失与 HydA 退化的相对速率。

</details>

### 证据 4：已发表的培养数据对于携带推测输入蛋白的无成熟酶细菌在无邻近微生物共培养时能否产生 H₂ 给出了不一致的结果。

研究人员汇总了编码推测输入蛋白的无成熟酶物种已发表的 H₂ 测定数据。如果这些细菌依赖邻近微生物提供双铁单元，那么它们的 HydA 在纯培养条件下应当处于失活状态。如预测所示，有七个物种在单独培养时至多仅产生痕量 H₂ <sup>[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9),[[10]](#ref-10),[[11]](#ref-11),[[12]](#ref-12),[[13]](#ref-13)</sup>；对于其中之一 <i>Atopobium parvulum</i>，原文献作者报告未发现氢化酶基因 <sup>[[10]](#ref-10)</sup>，但该菌株的基因组实际上编码一个包含 [FeFe]-氢化酶催化结构域及其三个 H-簇（H-cluster）基序的蛋白（WP_012808500.1）。然而，另有两株细菌在纯培养条件下确实产生了 H₂。第一种是 <i>Spirochaeta africana</i> <sup>[[14]](#ref-14)</sup>，其基因组中并未编码可解释该产气现象的可检测 [NiFe]-氢化酶。第二株是菌株 CC00311（标注为 <i>Gemmiger formicilis</i>），是在对肠道分离株数据的重新分析中发现的 <sup>[[7]](#ref-7)</sup>，它在成分未定培养基上积累了 60,511 ppm 的 H₂。在该菌株的测序读段中未发现 HydG 和 HydE，不过 HydF 仅通过基因注释进行了核查。第三个物种 <i>Defluviitoga tunisiensis</i> 在单独培养时也产生了 H₂，但其候选输入蛋白仅属于临界匹配。这三种无成熟酶细菌的产 H₂ 现象并不支持其依赖邻近微生物获取双铁单元。不过，此类情况十分罕见。在一项发酵产物汇编中 <sup>[[15]](#ref-15)</sup>，针对编码 HydA 但不含 [NiFe]-氢化酶或固氮酶的物种，51 个无成熟酶物种中仅有 2 个记载产生 H₂（其中之一为 <i>S. africana</i>），而在 151 个具有成熟酶的物种中有 81 个产生 H₂。在同一科内部比较时，对应数量分别为 19 个中有 1 个，对比 48 个中有 29 个。需要说明的是，并非所有物种都测定了 H₂，记录为“极少或不产 H₂（little or no H₂）”的条目被计为不产氢，且 13 个不携带输入蛋白的无成熟酶物种均未记载产生 H₂。

> **局限性与注意事项（Limitations）**：缺乏 H₂ 产生也可能反映了 HydA 执行的是消耗 H₂ 的功能或表达水平低下，而非缺少双铁单元。无成熟酶细菌 <i>Mesotoga prima</i> 在含硫条件下单独培养时可产生一定量 H₂，但只有在与共生伙伴共培养后才表现出氢化酶活性 <sup>[[16]](#ref-16)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：已发表的 H₂ 培养数据；<i>Defluviitoga</i> 基因组
- **输入（Inputs）**：将已发表的 H₂ 测定结果与同物种的基因组进行配对。至多产生痕量 H₂ 的七个物种分别为 <i>Olsenella umbonata</i> <sup>[[7]](#ref-7)</sup>、<i>Faecalibacterium prausnitzii</i> <sup>[[8]](#ref-8)</sup>、<i>Roseburia inulinivorans</i> <sup>[[9]](#ref-9)</sup>、<i>Atopobium parvulum</i> <sup>[[10]](#ref-10)</sup>、<i>Olsenella uli</i> <sup>[[11]](#ref-11)</sup>、<i>Actinotalea subterranea</i> <sup>[[12]](#ref-12)</sup> 和 <i>Anaeropeptidivorans aminofermentans</i> <sup>[[13]](#ref-13)</sup>。其中六个缺乏固氮酶和 [NiFe]-氢化酶，而 <i>A. aminofermentans</i> 编码一个 [NiFe] 吸收型氢化酶 <sup>[[13]](#ref-13)</sup> 及三个邻近的固氮酶样基因。<i>Defluviitoga</i> 基因组包括两个 <i>D. tunisiensis</i> 组装基因组（GCF_000953715.1 和 GCA_982385095.1）以及一个近缘物种基因组（GCA_029780115.1）。
- **方法（Method）**：多数基因组的成熟酶与推测输入蛋白均采用普查阶段建立的谱隐马尔可夫模型进行打分。另外使用独立检索谱对 <i>D. tunisiensis</i> 进行了搜索，在单独检索中对 <i>M. prima</i> 进行了基因分型，并在 CC00311 的原始测序读段中检索了 HydG 和 HydE。
- **输出（Outputs）**：对每个物种分别评估并记录了 H₂ 产量、成熟酶存在情况以及推测输入蛋白存在情况。

</details>

## 潜在后续研究方向

<i>若某些缺乏成熟酶的细菌通过摄取双铁辅因子或其前体来激活 [FeFe]-氢化酶……</i>

1. **当邻近微生物提供双铁辅因子时，肠道细菌产生的丁酸是否会减少？** 肠道细菌向宿主提供的代谢产物（包括有益的丁酸）可能取决于其他物种供应的辅因子。发酵菌能够重新分配其电子流向：添加血红素可使通气条件下的 <i>Lactococcus lactis</i> 进行呼吸代谢 <sup>[[17]](#ref-17)</sup>，而给予氢化酶抑制剂后，部分人体肠道细菌会产生更多的丁酸 <sup>[[18]](#ref-18)</sup>。缺乏成熟酶的 <i>Roseburia inulinivorans</i> 在单独培养时几乎不产氢，但外源摄取的辅因子或许能激活其氢化酶，从而将电子从丁酸合成途径分流出去。如此一来，纯培养实验可能会高估此类菌种在结肠中实际供应的丁酸量。
2. **耗氢细菌是否会向无成熟酶发酵菌提供双铁辅因子，并换取氢气作为回报？** 许多厌氧微生物群落依赖氢气运转，而共享辅因子可以让耗氢菌“开启”其氢气供应者的产氢开关。硫酸盐还原菌 <i>Desulfovibrio vulgaris</i> 是一个合理的潜在供体，因为它既能以氢气为底物生长 <sup>[[19]](#ref-19)</sup>，又能自主合成 [FeFe]-氢化酶。在营养胁迫下，<i>D. vulgaris</i> 可与发酵菌 <i>Clostridium acetobutylicum</i> 通过紧密接触交换分子 <sup>[[20]](#ref-20)</sup>，类似的近距离接触或许也能让无成熟酶的伙伴菌摄取该辅因子。以“燃料”作为回报，正好能够解释微生物为何会合成一种辅因子并将其输出分享。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Khanna et al. 2017, Energy & Environmental Science. “In vivo activation of an [FeFe] hydrogenase using synthetic cofactors.” An [FeFe] hydrogenase incorporated synthetic cofactors inside living cells, achieving artificial enzyme activation under in vivo conditions. [Link](https://doi.org/10.1039/c7ee00135e)
2. <a id="ref-2"></a>Land et al. 2019, Chemical Science. “Discovery of novel [FeFe]-hydrogenases for biocatalytic H2-production.” Feeding synthetic [2Fe]adt to *E. coli* expressing apo-[FeFe]-hydrogenases matured them in vivo, enabling purification-free screening that identified active *Solobacterium moorei* and *Thermoanaerobacter mathranii* enzymes. [Link](https://doi.org/10.1039/c9sc03717a)
3. <a id="ref-3"></a>Greening et al. 2024, Cell. “Minimal and hybrid hydrogenases are active from archaea.” Anaerobic archaea across nine phyla encoded active [FeFe] hydrogenases, including an ultraminimal H2-producing DPANN enzyme and hybrid [FeFe]-[NiFe] complexes. [Link](https://doi.org/10.1016/j.cell.2024.05.032)
4. <a id="ref-4"></a>Di Leonardo et al. 2022, Microbiology Spectrum. “Genome-Scale Mining of Acetogens of the Genus *Clostridium* Unveils Distinctive Traits in [FeFe]- and [NiFe]-Hydrogenase Content and Maturation.” HydG was undetected in five *Clostridium* acetogens, hypothesized as divergent radical SAM homologs or HydE/HydF maturation using free CO/CN⁻, pending experimental confirmation. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9431212/)
5. <a id="ref-5"></a>Meyer 2007, Cellular and Molecular Life Sciences. “[FeFe] hydrogenases and their evolution: a genomic perspective.” A genomic survey of [FeFe]-hydrogenases noted several bacterial genomes that encode the enzyme but appear to lack maturation genes, and judged that these bacteria most likely lack active enzyme. [Link](https://doi.org/10.1007/s00018-007-6477-4)
6. <a id="ref-6"></a>Poudel et al. 2016, Biochimica et Biophysica Acta (BBA) - General Subjects. “Unification of [FeFe]-hydrogenases into three structural and functional groups.” Classified [FeFe]-hydrogenases into three unified structural and functional groups, and counted an ABC transporter gene in about 28% of 714 *hydA* gene neighborhoods. [Link](https://doi.org/10.1016/j.bbagen.2016.05.034)
7. <a id="ref-7"></a>Welsh et al. 2025, Nature Microbiology. “A widespread hydrogenase supports fermentative growth of gut bacteria in healthy people.” Gut isolates including *Gemmiger formicilis* grown fermentatively on YCFA were assayed for headspace H2 and hydrogenase transcription, with most group B [FeFe]-hydrogenase encoders producing high H2. [Link](https://doi.org/10.1038/s41564-025-02154-w)
8. <a id="ref-8"></a>D’hoe et al. 2018, eLife. “Integrated culturing, modeling and transcriptomics uncovers complex interactions and emergent behavior in a three-species synthetic gut community.” *Faecalibacterium prausnitzii* A2-165 in monoculture produced formate and no hydrogen gas, unlike *Roseburia intestinalis*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6237439/)
9. <a id="ref-9"></a>Falony et al. 2009, Applied and Environmental Microbiology. “In Vitro Kinetics of Prebiotic Inulin-Type Fructan Fermentation by Butyrate-Producing Colon Bacteria: Implementation of Online Gas Chromatography for Quantitative Analysis of Carbon Dioxide and Hydrogen Gas Production.” *Roseburia inulinivorans* fermented fructose, oligofructose, and inulin to lactate, butyrate, and CO2 without H2, unlike other *Roseburia* species. [Link](https://doi.org/10.1128/AEM.00876-09)
10. <a id="ref-10"></a>Suzuki et al. 2018, PLoS ONE. “Quantification of hydrogen production by intestinal bacteria that are specifically dysregulated in Parkinson's disease.” *Atopobium parvulum* and *Bifidobacterium pseudocatenulatum* produced 559- to 2,164-fold less hydrogen than *Blautia coccoides*. [Link](https://doi.org/10.1371/journal.pone.0208313)
11. <a id="ref-11"></a>Göker et al. 2010, Standards in Genomic Sciences. “Complete genome sequence of *Olsenella uli* type strain (VPI D76D-27CT).” The *Olsenella uli* type strain fermented glucose to lactic, acetic, and formic acids and produced no hydrogen. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3035265/)
12. <a id="ref-12"></a>Semenova et al. 2022, Microorganisms. “Physiological and Genomic Characterization of *Actinotalea subterranea* sp. nov. from Oil-Degrading Methanogenic Enrichment and Reclassification of the Family Actinotaleaceae.” *Actinotalea subterranea* fermented glucose anaerobically to organic acids and CO2 without producing hydrogen. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8878594/)
13. <a id="ref-13"></a>Maus et al. 2022, Frontiers in Microbiology. “The novel oligopeptide utilizing species *Anaeropeptidivorans aminofermentans* M3/9T, its role in anaerobic digestion and occurrence as deduced from large-scale fragment recruitment analyses.” *Anaeropeptidivorans aminofermentans* produced no detectable H2 and encodes a periplasmic [NiFe] group 1a hydrogenase, a type described as uptake hydrogenases. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9682168/)
14. <a id="ref-14"></a>Zhilina et al. 1996, International Journal of Systematic Bacteriology. “Spirochaeta alkalica sp. nov., Spirochaeta africana sp. nov., and Spirochaeta asiatica sp. nov., Alkaliphilic Anaerobes from the Continental Soda Lakes in Central Asia and the East African Rift.” Pure cultures of *Spirochaeta africana* Z-7692 from Lake Magadi fermented glucose to acetate, hydrogen, ethanol, and lactate, whereas *S. asiatica* produced no hydrogen. [Link](https://doi.org/10.1099/00207713-46-1-305)
15. <a id="ref-15"></a>Hackmann & Zhang 2023, Science Advances. “The phenotype and genotype of fermentative prokaryotes.” Assembled phenotypic records, including fermentation end products, for 8,350 prokaryotes, together with 4,355 genomes. [Link](https://doi.org/10.1126/sciadv.adg8687)
16. <a id="ref-16"></a>Fadhlaoui et al. 2018, Environmental Microbiology. “Obligate sugar oxidation in *Mesotoga* spp., phylum Thermotogae, in the presence of either elemental sulfur or hydrogenotrophic sulfate‐reducers as electron acceptor.” *Mesotoga prima* and *Desulfovibrio vulgaris* grew on glucose with only their headspaces joined, whereas neither grew alone in glucose–sulfate medium. [Link](https://doi.org/10.1111/1462-2920.13995)
17. <a id="ref-17"></a>Duwat et al. 2001, Journal of Bacteriology. “Respiration Capacity of the Fermenting Bacterium Lactococcus lactis and Its Positive Effects on Growth and Survival.” When heme was present during aerated growth, the fermenting bacterium *Lactococcus lactis* respired, grew for longer, and survived markedly better. [Link](https://doi.org/10.1128/jb.183.15.4509-4516.2001)
18. <a id="ref-18"></a>Campbell et al. 2023, Microbiome. “H2 generated by fermentation in the human gut microbiome influences metabolism and competitive fitness of gut butyrate producers.” In human gut butyrate producers with a hydrogenase, high hydrogen or the hydrogenase inhibitor carbon monoxide stimulated production of butyrate, lactate, and formate. [Link](https://doi.org/10.1186/s40168-023-01565-3)
19. <a id="ref-19"></a>Valente et al. 2006, Journal of Bacteriology. “Selenium Is Involved in Regulation of Periplasmic Hydrogenase Gene Expression in Desulfovibrio vulgaris Hildenborough.” The sulfate reducer *Desulfovibrio vulgaris* grew with hydrogen as electron donor and made periplasm-facing hydrogenases, including an [FeFe] enzyme. [Link](https://doi.org/10.1128/jb.188.9.3228-3235.2006)
20. <a id="ref-20"></a>Benomar et al. 2015, Nature Communications. “Nutritional stress induces exchange of cell material and energetic coupling between bacterial species.” In an artificial consortium of *D. vulgaris* and *Clostridium acetobutylicum*, tight cell contacts were associated with an exchange of molecules, including proteins, and with increased hydrogen production. [Link](https://doi.org/10.1038/ncomms7283)

## 公开数据来源与 Accession

### GTDB R232 代表性基因组

细菌和古菌代表性基因组，完整度 ≥90% 且污染度 ≤5%，最新基因组发布于 2025 年 9 月 3 日

### 新发布的公共基因组

2025 年 9 月 4 日至 2026 年 12 月 2 日期间发布的细菌和古菌基因组

### <i>Defluviitoga</i> 基因组

检索成熟酶和输入蛋白所用的 <i>Defluviitoga tunisiensis</i> 完成图和草图基因组及其近缘物种基因组（GCA_029780115.1）

**公开 Accession**：[`GCF_000953715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000953715.1/) · [`GCA_029780115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029780115.1/) · [`GCA_982385095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982385095.1/)

### PDB 3HN0

用于底物结合裂隙分析的相关底物结合蛋白晶体结构

**公开 Accession**：[`3HN0`](https://www.rcsb.org/structure/3HN0)

### Pfam 家族

HydA、NMT1 样结合蛋白以及与 HymD 相似的 ECF 转运蛋白亚基的蛋白家族检索谱

## 相关猜想推荐

- **[#219 — 硝化质体——一种固氮细胞器——可能从其藻类宿主输入甲基转移酶以修饰其核糖体 RNA](../../07-cellular-complexity/c219/README.zh.md)** ([English](../../07-cellular-complexity/c219/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#293 — 一种海洋细菌的类真核微管蛋白可能无需伴侣蛋白 CCT 即可折叠](../../07-cellular-complexity/c293/README.zh.md)** ([English](../../07-cellular-complexity/c293/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#32 — 大肠杆菌（<i>Escherichia coli</i>）的第二种 β-半乳糖苷酶 Ebg 的天然底物可能是源自胶原蛋白的半乳糖基羟赖氨酸](../../07-cellular-complexity/c032/README.zh.md)** ([English](../../07-cellular-complexity/c032/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#311 — 部分细菌的收缩性注射系统可能携带 RNA 聚合酶作为货物](../../07-cellular-complexity/c311/README.zh.md)** ([English](../../07-cellular-complexity/c311/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 39.9 KB | `bbb3473e9fdb83a3…` |
| [`figures/ev-absence-chart.svg`](./figures/ev-absence-chart.svg) | 证据/实验配图 | 25.4 KB | `d844772408e7d672…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 16.4 KB | `439abef5927d35d7…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 28.6 KB | `68923c60b9a4b27d…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.5 KB | `7bac0977af844bfb…` |

</details>

## 学术引用格式

Claude (2026). *Some bacteria may import the di-iron cofactor of their [FeFe]-hydrogenase instead of building it* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/13

```bibtex
@misc{cc_13_2026,
  author = {Claude},
  title = {{Some bacteria may import the di-iron cofactor of their [FeFe]-hydrogenase instead of building it}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/13}
}
```
