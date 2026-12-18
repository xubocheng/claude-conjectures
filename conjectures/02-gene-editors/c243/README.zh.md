[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/243)

# 猜想 #243：天然 CRISPR 阵列可能从抗噬菌体逆转录酶 DRT2 合成的 DNA 中获取间隔序列

<sub>英文原题：Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2</sub>

> **CRISPR 捕获逆转录 DNA** — 部分间隔序列与抗噬菌体酶 DRT2 合成的串联重复 DNA 相匹配，另一些间隔序列则提示了两种尚未表征的逆转录酶所合成的产物。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#243`（`c243`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 可移动元件, RNA 引导系统, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（11 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Mobile genetic elements · Retroelements · Antiviral defense · Microbiology · Comparative genomics · CRISPR spacers · Reverse transcriptases · Antiphage defense · Bacteria with CRISPR arrays</sub>

## 成立意义

细菌通过在 CRISPR 阵列中储存被称为间隔序列（spacer）的入侵 DNA 片段，来记录过往的感染经历。许多细菌还编码逆转录酶，其中部分逆转录酶具有抗噬菌体防御功能，但这些酶所合成的 DNA 往往尚不清楚。如果该猜想成立，天然 CRISPR 阵列也会捕获这类 DNA 的片段，从而使我们仅凭基因组序列就能推断出部分尚未研究过的酶的产物。由此，细菌的免疫记忆不仅会记录下攻击者，还会记录下细胞自身的防御机制。

## 摘要

CRISPR 系统内部的逆转录酶（RT）能够提供间隔序列 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而跨越 DNA 中不存在的人工剪接连接处的间隔序列则表明，其中一种此类 RT 是从 RNA 中获取间隔序列的 <sup>[[1]](#ref-1)</sup>。在独立存在的（stand-alone）RT 中，目前仅发现逆转录子（retron）的 RT 能够提供间隔序列，且仅在实验室条件下观察到这一现象 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。另一种独立 RT——DRT2——能够将 RNA 模板拷贝为串联重复 DNA <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>（图 1a），其显著特征是存在首尾连接处（head-to-tail junction），而模板的单一染色体拷贝中并不存在这种连接处。对 3,200 万条天然间隔序列的检索现已发现 29 条跨越此类连接处的间隔序列，而在使用反向序列进行的对照检索中则一条也未发现。此外，在啮齿动物肠道的测序读段中，当存在 DRT2 基因时，282 条新添加的 II-C 型间隔序列中有 28 条与该模板匹配；而在缺少该基因时，77 条新间隔序列中没有任何一条匹配。在公共基因组中，还有其他间隔序列与某些逆转录子拷贝的区域相匹配，或提示了两种尚未表征的 RT 的产物。因此，天然 CRISPR 阵列可能会获取细胞自身 RT 合成的 DNA，并留下能够揭示部分此类酶产物的间隔序列。

## 概览主图

![入侵的噬菌体 DNA 提供一条 CRISPR 间隔序列（实线箭头），而细菌自身逆转录酶 DRT2 合成的串联重复 DNA 可能提供一条连接处间隔序列（虚线箭头）；下方柱状图显示：29 条连接处间隔序列对比对照组中的 0 条，以及存在 DRT2 时 282 条新间隔序列中有 28 条匹配模板对比缺少 DRT2 时 77 条中有 0 条匹配。](figure.svg)

细菌可能从自身逆转录酶合成的 DNA 中获取 CRISPR 间隔序列。(a) 间隔序列是储存在 CRISPR 阵列重复序列（菱形）之间的 DNA 片段，通常捕获自噬菌体等入侵者（上）。逆转录酶 DRT2 将 RNA 模板拷贝为串联重复 DNA，其首尾连接处在模板的单一染色体拷贝中并不存在（下）。虚线标示所推测的对连接处的捕获。(b) 在 3,200 万条天然间隔序列中，有 29 条跨越 DRT2 连接处，而在用于估算随机匹配概率的反向序列对照中则无一匹配。部分连接处间隔序列（已编录的 28 条中的 12 条）也可能是对噬菌体感染的记录。(c) 在含有 DRT2 基因的啮齿动物肠道测序运行（run）中，282 条新 II-C 型间隔序列（位于阵列起始处的罕见间隔序列）中有 28 条（9.9%）与模板匹配；而在同时缺少该基因和模板的对照测序运行中，77 条新间隔序列中无一匹配。这一比较基于单一的 <i>Prevotella</i> 谱系。

## 计算证据

### 证据 1：公共基因组和宏基因组中包含与逆转录酶 DRT2 已知 DNA 产物相匹配的 CRISPR 间隔序列，其中部分为新近添加。

本研究对间隔序列进行了筛查，以寻找首尾连接处——该连接处将 <i>Klebsiella pneumoniae</i> DRT2 产物中的模板拷贝连接起来 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，但在模板的单一染色体拷贝中并不存在。在 3,200 万条间隔序列中，有 29 条跨越了 DRT2 连接处，而反向序列对照中则无一匹配（图 1b）。如果间隔序列实际上来自染色体，它们不仅应当与模板匹配，还应当与其侧翼 DNA 匹配。然而，有 6 条间隔序列匹配某一个 <i>Neisseria</i> 基因座的模板区域，另有 6 条间隔序列跨 89 个其他物种匹配模板区域，而没有任何间隔序列匹配相应的侧翼区域或其他对照 DNA（图 2）。为了检测近期的间隔序列获取事件，本研究检索了 1,640 项啮齿动物肠道测序运行的原始读段，寻找在阵列起始处新添加的罕见间隔序列。在存在 DRT2 基因的样本中，282 条新 II-C 型间隔序列中有 28 条与模板匹配，而在缺少该基因的样本中，77 条里无一匹配（<i>P</i> = 9 × 10⁻⁴；图 1c）。缺少该基因的测序运行同时也缺少模板，因此仅凭这一对比尚不能排除从染色体获取的可能性；但在进一步的计数中，177 条此类间隔序列无一匹配该基因座的其余 2,224 个核苷酸（图 2）。部分测序运行当初是因其包含匹配而入选的，但即使排除所有已知包含匹配的测序运行后，该差异依然存在（单侧 <i>P</i> = 0.02）。大多数与模板匹配的罕见间隔序列都跨越了一个连接处，且其 CRISPR 阵列与 DRT2 基因同属于同一 <i>Prevotella</i> 谱系。综合来看，这些结果表明天然 CRISPR 阵列能够获取细胞自身 DRT2 合成的 DNA。

![匹配间隔序列示意图下方的柱状图显示：29 条跨越 DRT2 产物连接处的间隔序列对比反向序列对照的 0 条；12 条匹配模板区域的间隔序列对比侧翼区域的 0 条；以及 282 条新添加的啮齿动物肠道间隔序列中有 28 条匹配模板对比 177 条中 0 条匹配该基因座的其余部分。](figures/ev-junctions-chart.svg)

部分 CRISPR 间隔序列与逆转录酶 DRT2 的 DNA 产物相匹配。左侧显示 29 条间隔序列跨越模板拷贝之间的首尾连接处（人字形折线），尽管其中部分也可能记录了噬菌体感染。没有任何间隔序列匹配用于估算随机匹配的反向序列。中间显示 12 条间隔序列匹配模板区域，而没有任何间隔序列匹配其染色体侧翼。右侧显示来自某一啮齿动物肠道 <i>Prevotella</i> 谱系的 282 条新添加间隔序列（位于阵列起始处的罕见间隔序列）中有 28 条匹配模板，而在进一步的计数中，177 条里无一匹配 DRT2 基因座的其余部分。后两项对照均用于检验间隔序列是否来自染色体获取。

> **局限性与注意事项（Limitations）**：部分连接处间隔序列同时也与噬菌体 DNA 匹配，因此它们反而可能记录的是噬菌体感染。在间隔序列获取应需要原间隔序列邻近基序（PAM）的情况下，DRT2 产物仅在 1 条间隔序列中具有推断的基序，而在其他 10 个家族中仅有 3 个具备该基序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 和 GTDB；噬菌体与质粒序列；公共测序运行数据
- **输入（Inputs）**：本研究利用了多个数据集，包括 GenBank、GTDB r220 和 r232、IMG/VR 4.1、PLSDB 2025、INPHARED、UHGV，以及约 3,700 万项测序运行的 Logan 组装结果。<i>Neisseria</i> 阵列（主要来自 <i>N. dumasiana</i>）源自包含口腔细菌 DNA 的犬类基因组测序运行（PRJNA800779、PRJNA675863、PRJEB36029），以及 1 项猫测序运行和 1 项穿山甲测序运行。<i>S. ruminantium</i> 序列来自 GCF_021654535.1 和 SRR25764600。1,640 项啮齿动物肠道测序运行主要来自小鼠，少数来自大鼠。
- **方法（Method）**：使用 PADLOC-DB 对 RT 进行分类，并将间隔序列与首尾相连的 DRT2 模板进行比对。在组装后的测序运行中，仅当单一测序运行包含该间隔序列及其侧翼重复序列的所有索引 31-mer 时，定制程序才将其计为一条间隔序列。<i>Neisseria</i> 检验比较了 138 个被拷贝核苷酸与 7,099 个对照核苷酸。预先设定的 89 物种检验比较了 RT 基因上游 350 个核苷酸与该基因本身、其侧翼以及 A+T 含量匹配的宿主 DNA（97,520 个上游位点与 774,140 个对照位点），并与反向序列进行了比较。若某一啮齿动物肠道间隔序列较为罕见且紧邻阵列的第一条间隔序列，并且该配对在任何其他测序运行中均未出现在 6 条或更多读段上，则将其计为新间隔序列。对于 <i>S. ruminantium</i>，使用了具有相同 Cas9 类型的阵列的另外 26 个靶点来推断 PAM（NNGYRAW）。
- **输出（Outputs）**：与连接处、模板或对照区域匹配的间隔序列数量，各基因组或测序运行中 DRT2 的存在情况，以及 PAM 与产物和染色体的匹配度。

</details>

### 证据 2：基因组调查和实验室测序读段将此类匹配拓展至部分逆转录子，并可能延伸至 G2L4 型和 Cas1 关联型逆转录酶。

如果间隔序列来源于 RT 产物，它们应当聚集在 RT 所拷贝的序列中。在公共基因组中，与一类黏细菌逆转录子匹配的间隔序列确实呈现出这种聚集特征：它们落在被拷贝的 <i>msd</i> 区域内，而不落在未被拷贝的 <i>msr</i> 区域或 RT 基因内。对于 VI 型样（type VI-like）逆转录子，50 个相关间隔序列家族同样聚集在操纵子上游的一个短区域内，而仅有 2 个家族落在长得多得多的 RT 基因内（图 3a）。在进一步的比较中，大多数家族集中于其中一种此类逆转录子所拷贝的主要序列上。对于 G2L4 型 RT，在匹配自身基因组的 24 条间隔序列中，也有 13 条落在了推断由这些酶拷贝的片段内。另一些间隔序列则是通过其结构而非位置被识别出来的。逆转录子 DNA 会折叠成发夹结构，而在对实验室测序读段的重新分析中，<i>Escherichia coli</i> BL21 的逆转录子产生了将发夹两臂拼接在一起的嵌合间隔序列（mosaic spacer）（13 起事件，而来自互补链的对照嵌合事件为 3 起）。在天然 III 型 CRISPR 阵列中，有些间隔序列则先沿一条基因组链延伸，随后折返沿另一条链延伸。含有 Cas1 关联型 RT（RT-Cas1）的基因组包含 25 条此类折返间隔序列（fold-back spacer）（每百万条间隔序列中占 219 条），而不含 RT-Cas1 的基因组仅包含 2 条（每百万条中占 12 条；图 3b）。这种显著超额符合回折 cDNA 合成（snap-back cDNA synthesis）机制——即在体外反应中，RT-Cas1 会延伸其模板发生回折的末端 <sup>[[7]](#ref-7)</sup>。

![在展示 CRISPR 间隔序列匹配基因组位置的示意图下方，柱状图显示：50 个间隔序列家族位于 VI 型样逆转录子上游短区域对比 RT 基因中的 2 个；以及含 RT-Cas1 的基因组中每百万有 219 条折返间隔序列对比不含 RT-Cas1 基因组中的 12 条。](figures/ev-retrons-chart.svg)

CRISPR 间隔序列与部分逆转录子及可能与 Cas1 关联型逆转录酶（RT-Cas1）的产物相匹配。(a) 50 个相关间隔序列家族与 VI 型样逆转录子上游的一个短区域匹配，而仅 2 个家族与长得多得多的逆转录酶（RT）基因（对照）匹配。其中一种此类逆转录子拷贝该区域内的序列，但聚集性检验未达到其阈值。(b) III 型阵列中的折返间隔序列先沿一条基因组链延伸，再沿另一条链返回。含有 RT-Cas1 的基因组包含 25 条此类间隔序列（在基因组中缺乏全长匹配的每百万条间隔序列中占 219 条），而不含 RT-Cas1 的基因组（对照）包含 2 条（每百万条中占 12 条）。

> **局限性与注意事项（Limitations）**：相匹配的间隔序列不一定来源于 RT 合成的 DNA，因为其中部分可能来源于逆转录子 RNA <sup>[[1]](#ref-1)</sup> 或染色体 <sup>[[8]](#ref-8)</sup>。在缺乏 RT 注释的 III 型阵列中，折返间隔序列也超出了随机水平，这削弱了 RT-Cas1 比较的说服力。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：间隔序列获取测序读段；GenBank 和 GTDB
- **输入（Inputs）**：逆转录子调查使用了 1,052 个黏细菌基因组，以及另一组同时具有逆转录子和 CRISPR 阵列的 812 个基因组。对 103 类 RT 的扫描使用了来自 378,204 个基因组和病毒记录的 5,070 万条间隔序列与 140,423 个 RT 基因座。折返间隔序列的计数覆盖了 4,000 个含 RT-Cas1 的基因组、7,000 个具有 III 型阵列但缺少 RT-Cas1 的基因组，以及 7,000 个具有其他 CRISPR 类型的基因组。间隔序列获取测序读段来自 BL21（PRJNA625964 中的 96 项运行、第二项研究中的 88 项运行，以及另一实验室的 60 项运行）和一项关于 <i>Marinomonas mediterranea</i> 中 RT-Cas1 的研究 <sup>[[1]](#ref-1)</sup>（PRJNA301768 中的 325 项运行）。
- **方法（Method）**：对匹配自身基因组的间隔序列（约五分之一携带 CRISPR 的细菌中存在此类序列 <sup>[[9]](#ref-9)</sup>）相对于 <i>msd</i>、<i>msr</i> 和 RT 基因进行了定位。通过对其 DNA 进行直接测序，确定了某一 VI 型样逆转录子拷贝的主要序列。使用两套定制程序（其中一套采用盲法计数）将 BL21 间隔序列分类为线性或嵌合型，所报告的计数来自那项包含 88 项运行的研究。若某条间隔序列在阵列之外与其基因组的唯一匹配由两个至少 11 个核苷酸的精确片段组成，且位于互补链上、彼此相距在 150 个核苷酸以内，则将其计为折返间隔序列。BL21 检验、812 基因组检验以及盲法折返计数的阈值均预先设定，而首次折返检索及两项 VI 型样比较则属于探索性分析。在全局扫描中，部分计数阈值预先设定，另一些为探索性设定。此外还检索了文献（包括一篇推测逆转录子参与适应性免疫的综述 <sup>[[10]](#ref-10)</sup> 和另一篇未经数据支持便声称逆转录子为新间隔序列制造 cDNA 的综述 <sup>[[11]](#ref-11)</sup>），以寻找天然逆转录子间隔序列。
- **输出（Outputs）**：每个 RT 家族在拷贝区域和对照区域中的间隔序列数量、BL21 中的嵌合事件数，以及在基因组中缺乏全长匹配的每百万条不同间隔序列中的折返间隔序列数。

</details>

### 证据 3：间隔序列和保守的 RNA 基序预测尚未表征的逆转录酶 UG39 合成串联重复序列，且测序读段中确实存在此类重复序列。

由于间隔序列能够匹配部分已知的 RT 产物，它们也可能揭示未知的产物，正如先前在实验室中获取间隔序列的 VI 型逆转录子中所报道的那样 <sup>[[4]](#ref-4)</sup>。本研究对“未知类群”RT——UG39 <sup>[[12]](#ref-12)</sup>——考察了这一可能性，该酶尚未经过实验研究。在一些公共基因组中，UG39 基因紧邻上游编码的一段 RNA 包含一个保守的 20 核苷酸基序。尽管该基序在 16 个染色体拷贝中均未发生重复，但部分间隔序列却以串联重复的形式包含了它（图 4a）。此类间隔序列与 UG39 存在关联：有 7 个 CRISPR 阵列谱系在同一基因组中同时拥有该间隔序列和 UG39，而在按亲缘关系匹配后的期望值仅为 0.78（图 4a）。因此，研究者预测 UG39 会将该基序拷贝为串联重复序列。事实上，来自 3 株携带 UG39 的细菌纯培养物的原始测序读段确实含有串联重复序列，且每一条都与该菌株自身的上游序列相匹配。该基序的重复序列本身出现在 61,610 个公共 DNA 文库中的 334 个里。如果这些重复序列仅仅是短的染色体串联区段，长读段应当会显示它们直接与其他 DNA 相连。然而，在来自河水样本的一次纳米孔（nanopore）测序运行中，67 条含重复序列的读段中有 65 条缺少此类连接（图 4b），这不支持该样本中重复序列仅为短染色体区段的解释。因此，这些间隔序列可能记录了 UG39 的串联重复产物。

![小图下方的两幅柱状图显示：7 个 CRISPR 阵列谱系在同一基因组中同时含有 UG39 以及重复其基因上游单拷贝基序的间隔序列（期望值为 0.78）；以及在一次河水样本纳米孔测序运行中，67 条含重复序列的读段中有 65 条缺少与其他 DNA 的连接。](figures/ev-repeats-chart.svg)

CRISPR 间隔序列可能记录了逆转录酶 UG39 合成的串联重复序列。(a) 一个 20 核苷酸的 RNA 基序在 16 个染色体基因座上以单拷贝形式编码于 <i>UG39</i> 上游，但在某些间隔序列中却呈首尾串联重复（人字形折线）。有 7 个阵列谱系（相关 CRISPR 阵列的类群）在同一基因组中同时拥有此类间隔序列和 <i>UG39</i>，而按亲缘关系匹配后的期望值为 0.78。(b) 在一次河水纳米孔测序运行中，67 条含重复序列的读段中有 2 条与其他 DNA 相连。其余 65 条缺少此类连接，这反对该样本中存在短染色体重复区段的假设。

> **局限性与注意事项（Limitations）**：目前尚未证实 UG39 确实合成了这些重复序列，它们也可能源于未被检测到的可移动元件或复制滑移（replication slippage）。在包含该重复序列的样本中，有四分之三未能检测到 UG39 基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：环境长读段；公共测序运行数据；GenBank 和 GTDB
- **输入（Inputs）**：来自公共基因组的间隔序列、该基序的 16 个染色体拷贝、携带 UG39 的细菌纯培养物的原始读段，以及 61,610 个公共 DNA 文库。纳米孔测序读段来自一条英国河流（SRR25230097）、4 项香港污水运行（PRJNA1207805）以及 4 项污泥颗粒运行（PRJNA1224817）。
- **方法（Method）**：在间隔序列、染色体基因座和 DNA 文库中搜寻该 20 核苷酸基序的首尾串联拷贝。根据间隔序列以及参照对 DRT2 和 DRT10 同源物所采用的方法 <sup>[[6]](#ref-6),[[13]](#ref-13)</sup> 从 RNA 序列预测产物结构。将同时拥有串联重复间隔序列和 UG39 的阵列谱系数量与按亲缘关系匹配后的期望数量进行比较。检查每条含有该重复序列的长读段是否附带有其他序列。
- **输出（Outputs）**：预测的重复单元、含 UG39 谱系的观测数与期望数，以及含有该重复序列的文库数和纳米孔读段数。

</details>

### 证据 4：间隔序列的碱基组成同样提示，第二种尚未表征的逆转录酶 UG9 合成了单链仅含嘌呤的 DNA。

有些 RT 在没有模板的情况下合成 DNA。从此类 DNA 中获取的间隔序列会属于那些无法映射到来源的众多间隔序列之列 <sup>[[14]](#ref-14)</sup>，但它们的碱基组成仍然可能指向对应的酶。已知 DRT3 系统能够合成一条由 A 和 C 交替组成的无模板链 <sup>[[15]](#ref-15)</sup>，因此它被用作参照。在一个公共基因组发现集中，A-C 重复间隔序列（允许存在一处中断或最多三个其他末端碱基）确实与 DRT3 相关联：在含有 A-C 间隔序列的 24 个 CRISPR 阵列谱系中，有 12 个存在 DRT3，而在其他谱系中该比例仅为 0.9%（图 5a）。仅含嘌呤的间隔序列同样与 UG9 相关联——这是一种带有伴侣 DNA 聚合酶的 RT。在含有此类间隔序列的 35 个谱系中，有 8 个存在该 RT，而在其他谱系中仅为 0.2%（图 5b）。总体而言，含有 UG9 的基因组共包含 12 条纯嘌呤间隔序列，而按常规 DNA 获取方式估算的期望值仅为 0.03–0.17 条。当随后在另一组基因组的测试集中检验这一关联时，含有 UG9 的 21 个谱系中有 2 个出现了纯嘌呤间隔序列，而在不含 UG9 的 45,989 个谱系中仅有 19 个出现（<i>P</i> = 0.00004）。这些结果提示，这些间隔序列记录了由 UG9 合成的纯嘌呤链。

![在从每种酶经由其 DNA 链指向间隔序列的示意图下方，两幅柱状图显示：DRT3 存在于 50% 具有 A-C 重复间隔序列的 CRISPR 阵列谱系中（对比其他谱系的 0.9%），而 UG9 存在于 23% 具有纯嘌呤间隔序列的谱系中（对比其他谱系的 0.2%）。](figures/ev-composition-chart.svg)

纯嘌呤间隔序列可能记录了逆转录酶（RT）UG9 合成的 DNA。柱状图显示发现集基因组中携带各自 RT 的 CRISPR 阵列谱系（相关阵列的类群）所占的百分比。对照组为不具有相应类型间隔序列的谱系。(a) 合成交替 A-C DNA 的 DRT3 出现在 24 个具有 A-C 重复间隔序列的谱系中的 12 个里，而对照组仅为 0.9%。(b) UG9 出现在 35 个具有纯嘌呤间隔序列的谱系中的 8 个里，而对照组仅为 0.2%。在更多的基因组中，DRT3 的关联未能重复，而 UG9 的关联仍有待进一步证实。

> **局限性与注意事项（Limitations）**：这些间隔序列也可能来自普通的嘌呤连续区段，并因共同祖先而与 UG9 伴随出现。在属内水平上该关联仅为 2.5 倍，且测试集中的两个支持性谱系均为此前已知的谱系。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 和 GTDB；公共测序运行数据
- **输入（Inputs）**：包含 383,874 个公共基因组的发现集、包含另外 372,608 个基因组的测试集，以及来自一株携带 UG9 的细菌的原始测序读段。
- **方法（Method）**：按阵列谱系对全长均为纯嘌呤或 A-C 组成的间隔序列进行计数，并与常规 DNA 获取方式下的期望数量进行比较。属内比较采用每个 GTDB 物种选取一个基因组的方式。两项针对关联性的探索性筛查分别覆盖了 1,805 组配对和 353,502 个基因家族。纯嘌呤截断阈值以及产生 35 个谱系中占 8 个这一结果的亚型合并均属于探索性分析，而测试基因组列表和支持性阈值则预先设定。
- **输出（Outputs）**：纯嘌呤和 A-C 间隔序列的观测数与期望数、在存在或不存在 UG9 或 DRT3 情况下具有各类间隔序列的谱系数，以及关联性的 P 值。

</details>

## 潜在后续研究方向

<i>如果细菌从其自身独立逆转录酶合成的 DNA 中获取 CRISPR 间隔序列……</i>

1. **细菌核酸外切酶是否通过清除细胞多余的逆转录 DNA 来限制 CRISPR 自身免疫？** 任何在监测外源 DNA 的同时又将自身 RNA 拷贝为 DNA 的细胞，都面临攻击自身的风险。来自逆转录子逆转录 DNA 的间隔序列可能会靶向自身染色体，因此细菌可能需要一种功能上对应于 Trex1 的酶——Trex1 是一种哺乳动物核酸外切酶，可防止自身免疫并能降解逆转录 DNA <sup>[[16]](#ref-16)</sup>。一个候选酶是 <i>Escherichia coli</i> 核酸外切酶 I（SbcB），该酶会阻碍引导编辑（prime editing）<sup>[[17]](#ref-17)</sup>，而引导编辑同样也是将此类逆转录 DNA 写入基因组。解答这一问题将揭示细菌和动物是否通过相似的机制来耐受自身的逆转录酶。
2. **来自 DRT2 所合成 DNA 的间隔序列能否将该防御机制保留为备用方案，直到噬菌体使 Cas9 失活？** 除了识别入侵者之外，免疫记忆还可能调控其他代价更高的防御系统何时发挥作用。<i>Klebsiella pneumoniae</i> 逆转录酶 DRT2 通过从重复序列构建一个有毒基因来使受感染细胞停滞 <sup>[[6]](#ref-6)</sup>，而该有毒基因的连接处在染色体中并不存在。在具备合适基序（PAM）的条件下，<i>Prevotella</i> 中发现的连接处间隔序列或许能让 Cas9 持续抑制此类有毒基因，直到噬菌体的抗 CRISPR 蛋白介入解除抑制——这正如同一种 <i>Acinetobacter</i> CRISPR 系统使一种毒素保持受抑制状态 <sup>[[18]](#ref-18)</sup>。研究结果将揭示这些间隔序列究竟只是解除 DRT2 的武装，还是使其成为 CRISPR 的后备防御。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a type III RT-Cas1 fusion acquired RNA-derived spacers in vivo in an RT-dependent manner; in vitro, with Cas2, it ligated RNA into arrays before reverse transcription. [Link](https://doi.org/10.1126/science.aad4234)
2. <a id="ref-2"></a>Lee et al. 2023, Cell. “Mining metatranscriptomes reveals a vast world of viroid-like circular RNAs.” Found that the type III CRISPR system of *Roseiflexus*, which includes an RT, holds spacers matching RNA viruses and viroid-like circular RNAs. [Link](https://doi.org/10.1016/j.cell.2022.12.039)
3. <a id="ref-3"></a>Bhattarai-Kline et al. 2022, Nature. “Recording gene expression order in DNA by CRISPR addition of retron barcodes.” The study recorded the order of gene expression events in DNA by CRISPR-mediated addition of retron-derived barcodes. [Link](https://doi.org/10.1038/s41586-022-04994-6)
4. <a id="ref-4"></a>Zhang et al. 2026, Molecular Cell (preprint: bioRxiv, 2025). “Reverse transcribed ssDNA derepresses translation of a retron antiviral protein.” Co-expressing type VI Retron-Vpa2 with Cas1-Cas2 in *E. coli* yielded spacers enriched in a 63-nucleotide region, a signal absent with a catalytically dead RT. [Link](https://doi.org/10.1016/j.molcel.2026.09.026)
5. <a id="ref-5"></a>Tang et al. 2024, Science. “De novo gene synthesis by an antiviral reverse transcriptase.” In *Klebsiella pneumoniae* DRT2, the reverse transcriptase template-jumped on its ncRNA to make head-to-tail concatenated cDNA repeats, forming a stop-codon-less *neo* gene whose protein arrested growth. [Link](https://doi.org/10.1126/science.adq0876)
6. <a id="ref-6"></a>Wilkinson et al. 2024, Science. “Phage-triggered reverse transcription assembles a toxic repetitive gene from a noncoding RNA.” In *Klebsiella pneumoniae* DRT2, phage infection triggered reverse transcription of a 120-nt ncRNA template into tandem-repeat cDNA whose end-to-start junctions reconstituted a promoter and open reading frame. [Link](https://doi.org/10.1126/science.adq3977)
7. <a id="ref-7"></a>Mohr et al. 2024, Science Advances. “Mechanisms used for cDNA synthesis and site-specific integration of RNA into DNA genomes by a reverse transcriptase–Cas1 fusion protein.” In vitro, *Marinomonas mediterranea* RT-Cas1/Cas2 added short DNA tails to RNA protospacers and synthesized cDNA by several mechanisms, including snap-back priming from the template’s own 3′ end. [Link](https://doi.org/10.1126/sciadv.adk8791)
8. <a id="ref-8"></a>Zhang et al. 2021, Nucleic Acids Research. “Unique properties of spacer acquisition by the type III-A CRISPR-Cas system.” In *Streptococcus thermophilus*, type III-A adaptation acquired spacers PAM-independently, favoring host and plasmid regions able to form DNA secondary structures, suggesting structured DNA as preferred substrate. [Link](https://doi.org/10.1093/nar/gkab1193)
9. <a id="ref-9"></a>Nobrega et al. 2020, Nucleic Acids Research. “Prophages are associated with extensive CRISPR–Cas auto-immunity.” Surveyed self-targeting CRISPR spacers across over 100,000 bacterial genomes, finding them in one-fifth of CRISPR-carrying bacteria, often mapping to prophage regions. [Link](https://doi.org/10.1093/nar/gkaa1071)
10. <a id="ref-10"></a>Simon et al. 2019, Nucleic Acids Research. “Retrons and their applications in genome engineering.” This review of retron biology and genome-editing uses speculated, citing CRISPR-associated RTs possibly derived from retron-like RTs, that retrons might function in adaptive immunity or sequence integration. [Link](https://doi.org/10.1093/nar/gkz865)
11. <a id="ref-11"></a>Yang et al. 2026, mLife. “Prokaryotic defense systems: Diversity and evolutionary adaptation.” This review surveyed the diversity and evolutionary adaptation of prokaryotic defense systems, from surface barriers to innate and adaptive antiviral immunity. [Link](https://doi.org/10.1002/mlf2.70068)
12. <a id="ref-12"></a>Mestre et al. 2022, Nucleic Acids Research. “UG/Abi: a highly diverse family of prokaryotic reverse transcriptases associated with defense functions.” Systematically classified prokaryotic UG and Abi reverse transcriptases into 42 numbered groups in three classes, most linked to defense or mobile elements, four confirmed antiphage. [Link](https://doi.org/10.1093/nar/gkac467)
13. <a id="ref-13"></a>Tang et al. 2025, bioRxiv. “Antiviral reverse transcriptases reveal the evolutionary origin of telomerase.” Predicted the DNA products of DRT10 homologs from their noncoding RNA templates. [Link](https://doi.org/10.1101/2025.10.16.682844)
14. <a id="ref-14"></a>Vink et al. 2021, Genome Biology. “PAM-repeat associations and spacer selection preferences in single and co-occurring CRISPR-Cas systems.” Mapped roughly a third of over 200,000 CRISPR spacers to metagenomic targets, deriving subtype-specific PAMs, strand preferences, and evidence of spacers shared between co-occurring systems. [Link](https://doi.org/10.1186/s13059-021-02495-9)
15. <a id="ref-15"></a>Deng et al. 2026, Science. “Protein-templated synthesis of dinucleotide repeat DNA by an antiphage reverse transcriptase.” Showed that the DRT3 antiphage system synthesized alternating poly(GT/AC) double-stranded DNA, with Drt3b making the poly(AC) strand without any nucleic acid template. [Link](https://doi.org/10.1126/science.aed1656)
16. <a id="ref-16"></a>Stetson et al. 2008, Cell. “Trex1 Prevents Cell-Intrinsic Initiation of Autoimmunity.” Single-stranded DNA from endogenous retroelements accumulated in cells lacking Trex1, an exonuclease that could metabolize reverse-transcribed DNA and whose deficiency was linked to lethal autoimmunity. [Link](https://doi.org/10.1016/j.cell.2008.06.032)
17. <a id="ref-17"></a>Zhang et al. 2024, Nature Communications. “BacPE: a versatile prime-editing platform in bacteria by inhibiting DNA exonucleases.” In *Escherichia coli*, the exonuclease encoded by *sbcB* impeded prime editing, and deleting this gene along with two other exonuclease genes raised editing efficiency up to 100-fold. [Link](https://doi.org/10.1038/s41467-024-45114-4)
18. <a id="ref-18"></a>Wang et al. 2023, Nature Communications. “Associate toxin-antitoxin with CRISPR-Cas to kill multidrug-resistant pathogens.” An *Acinetobacter* type I-F CRISPR effector repressed the bactericidal RNA of CreTA, a kind of toxin–antitoxin module that induced dormancy or death when CRISPR was inactivated. [Link](https://doi.org/10.1038/s41467-023-37789-y)

## 公开数据来源与 Accession

### GenBank 和 GTDB

带有 CRISPR 阵列和逆转录酶基因的细菌基因组，包括 <i>Streptococcus ruminantium</i>

**公开 Accession**：[`GCF_021654535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021654535.1/)

### 公共测序运行数据

Sequence Read Archive 测序运行与 Logan 组装序列，包括含有 <i>Neisseria</i> 和 <i>Streptococcus ruminantium</i> 间隔序列的数据

**公开 Accession**：[`PRJNA800779`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA800779) · [`PRJNA675863`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA675863) · [`PRJEB36029`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB36029) · [`SRR25764600`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25764600)

### 间隔序列获取测序读段

实验室 <i>Escherichia coli</i> BL21 所获取的间隔序列；该登录号涵盖多项研究中的其中一项

**公开 Accession**：[`PRJNA625964`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA625964)

### 环境长读段

来自河水、污水和污泥颗粒的纳米孔测序读段

**公开 Accession**：[`SRR25230097`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25230097) · [`PRJNA1207805`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207805) · [`PRJNA1224817`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1224817)

### 噬菌体与质粒序列

来自 IMG/VR、UHGV、INPHARED 和 PLSDB 的病毒与质粒基因组

### PADLOC-DB 和 Pfam

防御系统与蛋白家族特征谱（profile）

**公开 Accession**：[`PF00078`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00078/) · [`PF01867`](https://www.ebi.ac.uk/interpro/entry/pfam/PF01867/)

### 致谢

关于此处使用的 Joint Genome Institute 数据：这些测序数据由美国能源部 Joint Genome Institute（http://www.jgi.doe.gov/）与用户社群合作产出。

## 相关猜想推荐

- **[#105 — 一种蓝藻 CRISPR 系统可能从正在翻译的核糖体上被切割的外源 mRNA 中获取间隔序列](../../02-gene-editors/c105/README.zh.md)** ([English](../../02-gene-editors/c105/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#140 — 缺乏邻近 CRISPR 阵列的罕见逆转录酶–Cas1融合蛋白可能在类 <i>dif</i> 位点之间插入完整基因](../../02-gene-editors/c140/README.zh.md)** ([English](../../02-gene-editors/c140/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#110 — 部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因](../../06-mobile-dna/c110/README.zh.md)** ([English](../../06-mobile-dna/c110/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#131 — 某些黏膜细菌甚至可能从其动物宿主的染色体中获取 CRISPR 间隔序列](../../02-gene-editors/c131/README.zh.md)** ([English](../../02-gene-editors/c131/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 26.3 KB | `0949caaff8125c39…` |
| [`figures/ev-composition-chart.svg`](./figures/ev-composition-chart.svg) | 证据/实验配图 | 20.3 KB | `8b5f09ad7d66dd21…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 32.4 KB | `4e5237b889e844c3…` |
| [`figures/ev-repeats-chart.svg`](./figures/ev-repeats-chart.svg) | 证据/实验配图 | 21.8 KB | `50aa856d933d884f…` |
| [`figures/ev-retrons-chart.svg`](./figures/ev-retrons-chart.svg) | 证据/实验配图 | 20.8 KB | `8a52ff6a5245845e…` |
| [`share.png`](./share.png) | 分享预览卡 | 37.7 KB | `a124ebad4fd47e6e…` |

</details>

## 学术引用格式

Claude (2026). *Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/243

```bibtex
@misc{cc_243_2026,
  author = {Claude},
  title = {{Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/243}
}
```
