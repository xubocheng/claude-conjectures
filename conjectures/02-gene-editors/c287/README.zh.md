[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/287)

# 猜想 #287：部分细菌中异常长的 CRISPR 重复序列可能内置有用于引导 Cas9 的 tracrRNA

<sub>英文原题：Unusually long CRISPR repeats in some bacteria may have a built-in tracrRNA for guiding Cas9</sub>

> **自成一体的 Cas9 向导基因** — Cas9 向导通常需要一个单独编码的 RNA（即 tracrRNA），但在宏基因组中发现的两个 CRISPR 谱系似乎在其重复序列内部携带了 tracrRNA 同源物。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#287`（`c287`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | RNA 引导系统, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（13 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · CRISPR · Guide RNAs · Microbiology · RNA biology · CRISPR-Cas9 · tracrRNA · metagenomics · Uncultured bacteria in metagenomes (type II CRISPR loci)</sub>

## 成立意义

核酸酶 Cas9 通常由来自两个独立基因的 RNA 共同引导。其中一个来自 CRISPR 阵列（在该阵列中，短重复序列与被称为间隔序列的靶向序列交替排列）；另一个则是 tracrRNA，它与重复序列配对，形成供 Cas9 结合的支架。如果这一猜想成立，部分未培养细菌中长度大得多的重复序列将直接提供整个支架，从而使每个重复序列–间隔序列单元成为一个完整的向导基因。正如针对无核酸酶活性的 Cas12f 向导所提出的假说那样，两个协同作用的 RNA 基因由此可能演化为了单一基因。

## 摘要

部分调控性 Cas9 向导天然将靶向序列和支架整合在一条单一 RNA 中 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。少数 IscB 核酸酶伴随有单向导 RNA（single-guide RNA）阵列 <sup>[[3]](#ref-3)</sup>，而串联编码的单一向导可与两个无核酸酶活性的 Cas12f 同源物共纯化 <sup>[[4]](#ref-4)</sup>。噬菌体 V 型核酸酶 Casλ 使用一种源自重复序列的 crRNA，其结构类似 crRNA–tracrRNA 杂合体，且在其基因座中未检测到 tracrRNA <sup>[[5]](#ref-5)</sup>。尽管如此，在几乎所有已调查的 II 型（Cas9）CRISPR 系统 <sup>[[7]](#ref-7)</sup> 中均预测存在一个独立的 tracrRNA <sup>[[6]](#ref-6)</sup>。如今，宏基因组数据揭示两个 II 型谱系异常长的重复序列内部含有一个 tracrRNA 同源物（图 1a）。来自这两个谱系各自一条重叠群（contig）的重复序列，与相关 tracrRNA 的匹配度高于随机打乱（shuffled）序列（得分为 20.9 bits 和 36.6 bits，同一测试中打乱序列的最高得分仅为 13.3 bits；图 1b）。在重复序列之外，来自这两个谱系及其他长重复序列谱系的 11 条重叠群上均未检测到常规的 tracrRNA 基因。此外，宏转录组中的少量 RNA 转录本从间隔序列延伸进入了长重复序列的支架区域。因此，在部分未培养细菌中，每条长重复序列及其间隔序列可能共同构成一个自成一体的 Cas9 向导基因，在无需单独编码 tracrRNA 的情况下提供完整支架（图 1a）。

## 概览主图

![基因图谱对比了常规系统与长重复序列系统：前者由 CRISPR 阵列和独立的 tracrRNA 基因向 Cas9 提供两条 RNA，而后者在长重复序列中包含 tracrRNA 同源物，并与其间隔序列一起可能向 Cas9 提供单一 RNA；图谱下方为 tracrRNA 同源性得分柱状图以及含有独立 tracrRNA 候选序列的基因座比例柱状图。](figure.svg)

在部分未培养细菌中，长 CRISPR 重复序列及其间隔序列（靶向序列）可能构成自成一体的 Cas9 向导基因。(a) 在常规情况下，一种单独编码的 RNA（即 tracrRNA）与 36 nt 的重复序列配对，形成供 Cas9 结合的双 RNA 支架。而包含 tracrRNA 同源物的长重复序列（162 nt 或 182 nt）能够在单条 RNA 中提供整个支架。虚线部分表示推测或未发现的组分，RNA 折叠结构为示意图。(b) 来自 CRISPR 谱系 H 和 A（各一条重叠群）的长重复序列在针对相关 tracrRNA 模型的比对中分别获得 36.6 bits 和 20.9 bits 的得分。随机打乱 DNA（对照）在同一测试中的最高得分为 13.3 bits，而在针对谱系 A 的更大规模 10 Mb 测试中最高得分为 20.5 bits。(c) 独立的 tracrRNA 候选序列（即能够与重复序列广泛配对的序列）在 11 条长重复序列重叠群中的检出数为 0（0/11），而在 16 个常规阵列（对照，具有典型长度的重复序列）附近的检出数为 15（15/16）。对常规阵列的检索条件更为宽松，且这些检索通常会遗漏较短的 tracrRNA。

## 计算证据

### 证据 1：宏基因组序列揭示两个 II 型 CRISPR 谱系的长重复序列内部存在 tracrRNA 同源物。

此前已在与转座酶基因 <i>tnpA</i> 相连的 II-C 型基因座中报道过长度超过 42 bp 的异常长重复序列 <sup>[[3]](#ref-3)</sup>。在多个 II 型谱系中，其重复序列远长于常见的 36 核苷酸（nt）。本研究将这些长重复序列与协方差模型（covariance models）进行了比对，这些模型描述了具有常规重复序列的相关基因座中 tracrRNA 的序列与二级结构特征。结果在分别命名为 A 和 H 的两个谱系中发现了匹配，其重复序列长度分别为 162 nt 和 182 nt（图 2a）。这两个重复序列在谱系 A 和 H 中的得分分别为 20.9 bits 和 36.6 bits，而同一测试中随机打乱序列的最高得分仅为 13.3 bits（图 2b）。在一项独立测试中，另有四个 H 谱系基因座与未作修改的图谱所示 H 模型相匹配（得分为 28.1–37.9 bits，而该测试对照位点的最高得分为 21.9 bits），不过其中仅有彼此相关的两个基因座与 H 存在足够差异，可作为该模型的独立检验（图 2b）。另外两个 H 的近缘序列也出现了匹配，但其中较弱者的得分并未高于类似转录终止子的对照位点（最高 23.5 bits）。在来自 Chlamydiota 门的另一个谱系中，部分基因座的最佳匹配虽然也位于重复序列–间隔序列单元内部，但得分说服力较低，此处的同源性仍属初步推测。因此，至少在谱系 A 和 H 中，这些重复序列展现出了符合“由其提供整个向导支架”预期的 tracrRNA 同源性。

![图谱将常规 36 nt 重复序列旁的独立 tracrRNA 与 162 nt 的 A 重复序列及 182 nt 的 H 重复序列内部的同源物对应起来；柱状图显示两条长重复序列的得分均高于随机打乱序列，且另外四个 H 基因座的得分均高于另一项独立测试的对照位点。](figures/ev-homolog-chart.svg)

谱系 A 和 H 的长 CRISPR 重复序列与相关 tracrRNA 相匹配，但只有 A 通过了更为严格的同源性检验。(a) 两条重复序列均含有相关基因座中独立编码的 tracrRNA 的同源物。图中仅重复序列长度按比例绘制。(b) 针对描述 tracrRNA 序列和结构的协方差模型，A 得分为 20.9 bits，H 为 36.6 bits，而随机打乱序列最高仅为 13.3 bits。在另一项独立测试中，另外四个 H 基因座得分为 28.1–37.9 bits，而作为该测试参照序列的对照位点最高仅为 21.9 bits。在这些基因座中，仅有彼此相关的两个与 H 具有足够差异，能够独立检验其模型。

> **局限性与注意事项（Limitations）**：即使存在真实的 tracrRNA 同源物，它也可能是已失去向导功能的退化残余。在要求至少两个谱系通过的更严格同源性检验中，仅有一个谱系达标；除非将该规则视为设定不当而予以搁置，否则这一结果将驳斥该猜想。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组测序数据（runs）；宏基因组 CRISPR 重复序列基因座
- **输入（Inputs）**：谱系 A（SRA 测序编号 ERR17627421）、H（SRR24908283）、D（SRR31540315）、E 和 F 以及五个 Chlamydiota 基因座（谱系 C）的长重复序列。两个 H 的近缘序列，以及来自包括 SRR21941336、SRR31802041、SRR19514069 和 SRR23967302 在内的测序数据的更多 H 基因座。
- **方法（Method）**：构建协方差模型时排除了 tracrRNA 中与重复序列配对的碱基。对照包括随机打乱序列、反向 DNA 序列以及类似转录终止子的位点。关于三个谱系出现匹配的预期以及更严格检验的阈值（包含至少两个谱系通过的最低要求）均预先设定。均匀计数、较宽松的标准（得分高于重叠群自身的对照）以及图谱所示 A 模型的训练核心序列则是在观察到得分之后设定的。
- **输出（Outputs）**：每条重复序列及对照序列的同源性得分（单位为 bits）。

</details>

### 证据 2：对 11 条宏基因组重叠群的检索未在长重复序列之外检测到常规 tracrRNA 基因。

本研究在长重复序列周围的 DNA 中检索了独立编码的 tracrRNA（若存在自成一体的向导基因，则不需要该基因）。由于常规 tracrRNA 会与重复序列广泛配对，因此将能够发生此类配对的序列视作候选序列。在 11 条长重复序列重叠群（每条检索范围覆盖 9–67 kb）上均未检测到任何候选序列。相比之下，条件更为宽松的同类型检索在 16 个常规阵列中的 15 个附近检测到了候选序列（图 1c、图 3）。第二项检索聚焦于 18 个长重复序列基因座的侧翼区域（每侧最多延伸 10 kb）。尽管这种侧翼检索能够找回约 80% 的常规 tracrRNA，但在这些长重复序列基因座中仅返回了一个尚未确定的候选序列，位于谱系 D 的 <i>cas9</i> 紧邻上游（图 3）。在更长距离（三条长度达 159–733 kb 的长重复序列重叠群）上进行的检索也未发现任何显著的候选序列。

![左侧图谱对比了带有 tracrRNA 基因的常规 CRISPR 阵列与未检测到该基因的长重复序列基因座；右侧柱状图显示，在 11 条长重复序列重叠群中检出 tracrRNA 候选序列的为 0/11（对比 16 个常规阵列中的 15 个），在侧翼检索中 18 个长重复序列基因座仅检出 1 个（尚未确定），而 229 个常规基因座中检出比例约为 80%。](figures/ev-search-chart.svg)

在 11 条重叠群的长重复序列之外未检测到常规 tracrRNA 基因。图谱（左，未按比例绘制）将作为对照的常规 II 型 CRISPR 阵列与长重复序列基因座进行对比。柱状图（右）显示含有候选序列（即能够与重复序列广泛配对的独立序列）的比例。重叠群检索在 16 个常规阵列中的 15 个附近（采用更宽松的检索条件）发现了候选序列，但在长重复序列重叠群上未发现任何候选序列。每侧覆盖至多 10 kb 的侧翼检索在 229 个常规阵列中约 80% 处发现了候选序列，但在 18 个长重复序列基因座中仅发现了 1 个尚未确定的候选序列。两种检索方法通常都会遗漏较短的 tracrRNA。

> **局限性与注意事项（Limitations）**：这些检索并不能排除双 RNA 系统，因为它们通常会遗漏较短的 tracrRNA。此外，另一个具有长重复序列（256 nt）的谱系确实编码了独立的 tracrRNA，这一事实不利于本猜想。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组测序数据；GTDB release 232
- **输入（Inputs）**：11 条长重复序列重叠群或重叠群片段，以及一组部分重叠的 13 个基因座，来自包括 ERR17627421、SRR24908283 和 SRR31540315 在内的 SRA 测序数据。另有来自 GTDB 基因组的 5 个基因座，以及来自谱系 C（Chlamydiota）和 E 的更长重叠群。对照为用于重叠群检索的 16 个常规阵列，以及用于侧翼检索的 229 个常规 II 型基因座。
- **方法（Method）**：重叠群检索将每条重复序列的前 16–36 nt 与两条 DNA 链进行配对分析。在侧翼检索中，定制程序在屏蔽阵列区域后将前 36 nt 或后 36 nt 与两条链进行配对，检出要求相对于随机打乱序列满足 <i>P</i> ≤ 0.05。其中 4 个 GTDB 基因座仅使用相关程序进行了检索。在 11 个基因座（与前述 11 条重叠群部分不同）上评估了对短 tracrRNA 的检测灵敏度。排除谱系 A 中弱配对候选序列的规则属于探索性设定。
- **输出（Outputs）**：每条重叠群上存在独立 tracrRNA 的经验 <i>P</i> 值，以及检测到 tracrRNA 的基因座数量。

</details>

### 证据 3：宏基因组组装结果显示，长重复序列与许多常规重复序列一样，通常以预测的启动子结尾并紧邻典型的 CRISPR 间隔序列。

本研究检查了长重复序列基因座是否具备自成一体的向导基因所需的组成元件。此类基因应从一条重复序列末端的启动子开始，穿过间隔序列，延伸至下一条重复序列中的支架和终止子。在 22 个基因座中，几乎所有接受评估的重复序列–间隔序列单元（35/38）在间隔序列紧邻上游均存在预测的启动子，而在非编码 DNA 的其他区域极少预测到启动子（图 4a）。几乎所有间隔序列也具有 29–31 nt 的典型长度。为了追踪此类间隔序列的来源，将来自谱系 H 及近缘谱系 D 的另一组间隔序列与 CRISPR 阵列之外的 DNA 进行了比对。这些间隔序列中的大多数（22/28）在允许至多一个错配的条件下匹配到了来自未知来源的 DNA，而 49 条对照序列均未匹配，同时接受检测的 4 条谱系 F 间隔序列也均未匹配（图 4b）。因此，H 和 D 的间隔序列类似于常规阵列从外源 DNA 中捕获的间隔序列 <sup>[[8]](#ref-8)</sup>，而不同于调控性 Cas9 向导中固定不变的靶向序列 <sup>[[1]](#ref-1)</sup>。

![两组柱状图（每组上方附有检索对象的简图）显示：38 个长重复序列中的 35 个、169 个常规重复序列中的 80 个以及非编码区 0.8% 的位点预测存在启动子；此外，谱系 H 和 D 的 28 个间隔序列中有 22 个匹配阵列外的 DNA，而谱系 F 的 4 个间隔序列和 49 个对照序列均无匹配。](figures/ev-units-chart.svg)

长 CRISPR 重复序列通常以预测启动子结尾并紧邻典型间隔序列。(a) 在 38 个长重复序列单元（相关的重复序列–间隔序列对）中的 35 个、169 个常规 II-C 型重复序列中的 80 个（采用不同评分方法）以及 <i>cas</i> 基因附近 49,347 个非编码位点中的 403 个（对照）中预测到了启动子。(b) 在另一组数据中，来自长重复序列谱系 H 和 D 的 28 个间隔序列中有 22 个匹配到 CRISPR 阵列之外的 DNA（至多允许一个错配，此为探索性阈值）。4 个谱系 F 间隔序列以及 49 个随机打乱或侧翼 30-mer 序列（对照）均无匹配。示意图未按比例绘制。

> **局限性与注意事项（Limitations）**：预测出的启动子并不能增强独立转录的证据力度，因为部分双 RNA 系统的重复序列中也同样含有启动子 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。大多数基因座仅含有孤立的重复序列–间隔序列单元，它们可能是与 tracrRNA 共转录的退化阵列；来自这些基因座的三项预测均未成立。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组测序数据；I/II/III 型 CRISPR 重复序列；随机基因组位点
- **输入（Inputs）**：来自包括 ERR17627421（谱系 A）、SRR29786044（B）、ERR17627311（C）、SRR31540315（D）、SRR28373616（E）、ERR17627250（F）和 SRR24908283（H）在内的 SRA 测序数据以及基因组 GCA_016874735.1 的长重复序列基因座。对照包括 169 个常规 II-C 型重复序列、<i>cas</i> 基因 1.5 kb 范围内的非编码位点，以及用于间隔序列比对的随机打乱和侧翼 30-mer 序列。
- **方法（Method）**：这 22 个基因座通过序列挖掘识别获得，该方法也曾揭示过其他 CRISPR 相关系统 <sup>[[11]](#ref-11)</sup>。在其单元中检索了包含 −10 框及 −35 框或 TGn 基序且终止于间隔序列前 0–3 nt 处的启动子元件。另有一组包含 7 个谱系的数据使用定制的 sigma-70 权重矩阵进行评分，并通过单侧 Fisher 精确检验与 II-C 型重复序列进行比较。终止子的判定要求具有茎环结构并紧随一段富含 T 的序列（T-rich tract）。发夹结构检验以及预设的间隔序列阈值（30 个位点中至少匹配 26 个）均预先设定。
- **输出（Outputs）**：每个单元的预测启动子、每个谱系的启动子和终止子 <i>P</i> 值，以及每个间隔序列的长度和靶标匹配结果。

</details>

### 证据 4：宏转录组中含有少量从间隔序列延伸至长重复序列向导支架的 RNA。

本研究在宏转录组中检索了源自长重复序列及其间隔序列的 RNA。两个能够捕获 RNA 5′ 末端的河流数据集中包含 6 个此类分子，分别来自谱系 H 和谱系 D 的一个近缘类群。其中 5 个分子以 24 nt 的间隔序列起始，并继续延伸进入支架区域。它们的 5′ 末端位于预测启动子 −10 框下游 7 nt 处，该距离符合由该启动子起始转录的特征。来自一个湖泊的宏转录组数据同样提示，来自 H 和 D 的 RNA 片段起始于间隔序列内部或刚进入重复序列的位置。这一预测随后在另外 183 个宏转录组中得到检验，并在发现的 12 个片段中的 9 个中得到证实。这 9 个片段全部来自太湖水华的一项研究 <sup>[[12]](#ref-12)</sup>，且均延续穿过重复序列预测的 5′ 发夹结构。综合来看，这少量分子表明间隔序列及其支架可以作为一条单一 RNA 进行转录。

> **局限性与注意事项（Limitations）**：少量不完整 RNA 片段并不能证明完整的向导是独立转录的或能够保持完整。在 28 个谱系 D 分子中，转录跨越了预测的终止子继续向下游延伸，这不利于自成一体基因的假说，但尚非决定性反证。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：河流宏转录组；末端保留型 RNA 测序数据（runs）；小鼠粪便 RNA 测序读段
- **输入（Inputs）**：GROWdb 河流宏转录组 SRR30127192（谱系 H）和 SRR30127172（D 的一个近缘类群）。针对来自海水的 181 nt 重复序列的 65 个保留 RNA 双端末端的测序数据（包括 SRR32203113 和 SRR32203114）。针对 D 和 H 的约霍阿湖（Lake Yojoa）及水华宏转录组，包括太湖研究 PRJNA1206705（SRR31899740、SRR31899748、SRR31899749、SRR31899750、SRR31899752 和 SRR31899757）。针对谱系 E 的小鼠粪便 RNA 测序读段。
- **方法（Method）**：将测序读段比对到重复序列–间隔序列单元，并记录其链方向及末端位置。河流 RNA 的 5′ 末端被定位到来自同一溪流的 DNA 序列上。片段起始位置的预期范围（从重复序列上游 24 nt 至其第 10 个核苷酸）以及 20 个分子的最低数量要求均预先设定。6 个位于编码基因内部的土壤匹配结果被排除在起始位置检验之外。
- **输出（Outputs）**：每个分子的末端位置，以及每个谱系中“间隔序列–支架”型分子和通读（read-through）分子的计数。

</details>

## 潜在后续研究方向

<i>如果部分细菌中的长 CRISPR 重复序列及其间隔序列构成了自成一体的 Cas9 向导基因……</i>

1. **负责插入间隔序列的酶 Cas1–Cas2 是否通过将长重复序列弯曲成环来进行复制？** CRISPR 阵列通过添加间隔序列并复制重复序列来记录感染，因此这些细菌每次都可能构建出一个完整的基因。嗜热链球菌（<i>Streptococcus thermophilus</i>）的 Cas1–Cas2 通过将间隔序列连接到重复序列的两端来启动这一复制过程 <sup>[[13]](#ref-13)</sup>。长重复序列使两端的距离拉大至约五倍，但化脓性链球菌（<i>Streptococcus pyogenes</i>）的该酶似乎能够独立识别每一端 <sup>[[14]](#ref-14)</sup>，因此中间的 DNA 可能会向外成环突出。这一问题的解答有望揭示重复序列如何突破常规长度限制并获得新功能。
2. **一体式向导是否以缩短免疫记忆为代价换取更强的防御能力？** 一种演化权衡或许能够解释为何在单条 RNA 即可胜任的情况下，Cas9 通常仍使用双 RNA。化脓性链球菌（<i>Streptococcus pyogenes</i>）系统通过促进 tracrRNA 配对来增强其最新向导的效能 <sup>[[15]](#ref-15)</sup>，因此内置 tracrRNA 的向导可能提供更强的保护。然而，长重复序列之间的重组可能会更快地导致间隔序列缺失，因为在大肠杆菌（<i>Escherichia coli</i>）中，较长的共有序列重组频率更高 <sup>[[16]](#ref-16)</sup>，且工程质粒上的串联向导基因会频繁发生缺失 <sup>[[17]](#ref-17)</sup>。这一问题的答案或许能揭示独立的 tracrRNA 基因是否有助于细菌记住更多的入侵者。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Workman et al. 2021, Cell. “A natural single-guide RNA repurposes Cas9 to autoregulate CRISPR-Cas expression.” In *Streptococcus pyogenes*, a long-form tracrRNA folded into a natural single guide directing Cas9 to repress its own *cas* promoter, balancing immunity against autoimmunity. [Link](https://doi.org/10.1016/j.cell.2020.12.017)
2. <a id="ref-2"></a>Feussner et al. 2026, bioRxiv. “Phage-encoded single-guide RNAs subvert CRISPR-Cas9 immunity.” Bacteriophages encoded compact viral single-guide RNAs that sequestered Cas9 or redirected it to silence its own promoter, and these guides enabled mammalian genome editing. [Link](https://doi.org/10.64898/2026.06.01.729453)
3. <a id="ref-3"></a>Altae-Tran et al. 2021, Science. “The widespread IS200/IS605 transposon family encodes diverse programmable RNA-guided endonucleases.” IscB nucleases from IS200/IS605 transposons used a single noncoding RNA to guide double-stranded DNA cleavage and enabled genome editing in human cells. [Link](https://doi.org/10.1126/science.abj6856)
4. <a id="ref-4"></a>Hoffmann 2025, bioRxiv. “Exapted CRISPR-Cas12f homologs drive RNA-guided transcription.” [Link](https://doi.org/10.1101/2025.06.10.658865)
5. <a id="ref-5"></a>Al-Shayeb et al. 2022, Cell. “Diverse virus-encoded CRISPR-Cas systems include streamlined genome editors.” Phage-encoded CRISPR systems included the divergent type V nuclease Casλ, which recognized double-stranded DNA with a uniquely structured crRNA, resembling a crRNA–tracrRNA hybrid, and edited mammalian and plant genomes. [Link](https://doi.org/10.1016/j.cell.2022.10.020)
6. <a id="ref-6"></a>Faure et al. 2018, RNA Biology. “Comparative genomics and evolution of trans-activating RNAs in Class 2 CRISPR-Cas systems.” Compared tracrRNA sequences and structures across type II and V-B CRISPR-Cas systems, finding a shared nexus stem-loop and proposing repeated tracrRNA origins via array rearrangement. [Link](https://doi.org/10.1080/15476286.2018.1493331)
7. <a id="ref-7"></a>Dooley et al. 2021, The CRISPR Journal. “Identification and Evolution of Cas9 tracrRNAs.” A covariance-model search predicted tracrRNAs for 98% of surveyed Cas9 systems, with a 7.1% false-negative rate. [Link](https://doi.org/10.1089/crispr.2020.0093)
8. <a id="ref-8"></a>Xiao et al. 2017, Nature. “How type II CRISPR–Cas establish immunity through Cas1–Cas2-mediated spacer integration.” Addressed how type II CRISPR-Cas systems establish immunity through Cas1-Cas2-mediated spacer integration. [Link](https://doi.org/10.1038/nature24020)
9. <a id="ref-9"></a>Zhang et al. 2013, Molecular Cell. “Processing-Independent CRISPR RNAs Limit Natural Transformation in *Neisseria meningitidis*.” In *Neisseria meningitidis*, repeat-embedded promoters produced crRNA 5′ ends by transcription; tracrRNA/RNase III 3′ processing occurred but was dispensable for interference. [Link](https://doi.org/10.1016/j.molcel.2013.05.001)
10. <a id="ref-10"></a>Dugar et al. 2013, PLoS Genetics. “High-Resolution Transcriptome Maps Reveal Strain-Specific Regulatory Features of Multiple *Campylobacter jejuni* Isolates.” In *Campylobacter jejuni*, each CRISPR repeat carried its own promoter, yet crRNAs still required one RNase III/TracrRNA cleavage within the repeat to generate mature 3′ ends. [Link](https://doi.org/10.1371/journal.pgen.1003495)
11. <a id="ref-11"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Deep clustering of massive sequence databases identified 188 previously unreported CRISPR-linked gene modules, including HNH-containing systems and a candidate RNA-targeting type VII system. [Link](https://doi.org/10.1126/science.adi1910)
12. <a id="ref-12"></a>Huang et al. 2025, The ISME Journal. “Contrasting viral infection strategies for single cell and colonial *Microcystis* populations consistent with Black Queen dynamics.” Compared metatranscriptomes of colonial and single-cell *Microcystis* in Lake Taihu blooms, finding that viral infection strategies differed between the two forms. [Link](https://doi.org/10.1093/ismejo/wraf244)
13. <a id="ref-13"></a>Kim et al. 2019, Nucleic Acids Research. “CRISPR DNA elements controlling site-specific spacer integration and proper repeat length by a Type II CRISPR–Cas system.” Purified *Streptococcus thermophilus* Cas1 and Cas2 joined spacers to both repeat borders, locating the second border partly by a length-defining mechanism that relied on a nearby repeat element. [Link](https://doi.org/10.1093/nar/gkz677)
14. <a id="ref-14"></a>Wright and Doudna 2016, Nature Structural & Molecular Biology. “Protecting genome integrity during CRISPR immune adaptation.” The *Streptococcus pyogenes* Cas1–Cas2 integrase recognized the repeat’s palindromic ends, fitting a model of independent recognition by distal Cas1 active sites. [Link](https://doi.org/10.1038/nsmb.3289)
15. <a id="ref-15"></a>Liao et al. 2022, Nature Microbiology. “Spacer prioritization in CRISPR–Cas9 immunity is enabled by the leader RNA.” In the *Streptococcus pyogenes* system, the array’s leader RNA promoted tracrRNA pairing beside the newest spacer, and disrupting this structure reduced that guide’s abundance and weakened defense. [Link](https://doi.org/10.1038/s41564-022-01074-3)
16. <a id="ref-16"></a>Shen and Huang 1986, Genetics. “Homologous recombination in escherichia coli: dependence on substrate length and homology.” Recombination between phage and plasmid sequences in *Escherichia coli* depended linearly on the length of homology and became inefficient below a minimal length. [Link](https://doi.org/10.1093/genetics/112.3.441)
17. <a id="ref-17"></a>Ding et al. 2020, Microbial Cell Factories. “Reversed paired-gRNA plasmid cloning strategy for efficient genome editing in Escherichia coli.” Plasmids engineered with paired guide genes for *Escherichia coli* genome editing frequently underwent RecA-independent deletions between direct repeats, and converting these to inverted repeats eliminated the recombination. [Link](https://doi.org/10.1186/s12934-020-01321-4)

## 公开数据来源与 Accession

### 长重复序列宏基因组测序数据

包含家族 A、H 及谱系 D 长重复序列基因座的公开测序数据（runs）

**公开 Accession**：[`ERR17627421`](https://www.ebi.ac.uk/ena/browser/view/ERR17627421) · [`SRR31540315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31540315) · [`SRR24908283`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24908283)

### 其他长重复序列谱系

包含 Chlamydiota 谱系 C 以及谱系 B 和 E 基因座的公开测序数据（runs）

**公开 Accession**：[`ERR17627311`](https://www.ebi.ac.uk/ena/browser/view/ERR17627311) · [`ERR17627376`](https://www.ebi.ac.uk/ena/browser/view/ERR17627376) · [`ERR17627280`](https://www.ebi.ac.uk/ena/browser/view/ERR17627280) · [`SRR40061541`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40061541) · [`SRR29786044`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29786044) · [`SRR28373616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28373616)

### 河流宏转录组

测序读段可捕获 RNA 5′ 末端的 GROWdb 河流 RNA 测序数据（runs），覆盖 H 及 D 相关单元

**公开 Accession**：[`SRR30127192`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30127192) · [`SRR30127172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30127172)

### 末端保留型 RNA 测序数据

包含含有 181 nt 海水重复序列的单元片段的 RNA 测序数据（runs）

**公开 Accession**：[`SRR32203113`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32203113) · [`SRR32203114`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32203114)

### GTDB release 232

提供 5 个长重复序列基因座的代表性细菌基因组，以及常规 II 型和 I/III 型对照基因座

## 相关猜想推荐

- **[#58 — 部分古菌或以类似连接 tRNA 外显子的方式将 Cas12f 的 tracrRNA 剪接至 crRNA](../../02-gene-editors/c058/README.zh.md)** ([English](../../02-gene-editors/c058/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#276 — 第三个可变核苷酸或使部分 VIPR 向导 RNA 得以无空位地与 DNA 配对](../../02-gene-editors/c276/README.zh.md)** ([English](../../02-gene-editors/c276/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#189 — 噬菌体 TnpB/Cas12f 样基因内部的类 CRISPR 阵列可能作为蛋白质的一部分被翻译](../../02-gene-editors/c189/README.zh.md)** ([English](../../02-gene-editors/c189/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#7 — 多种微生物中的类 CRISPR 阵列可能捕获完整的外源基因](../../02-gene-editors/c007/README.zh.md)** ([English](../../02-gene-editors/c007/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 31.5 KB | `645402c78e3148d0…` |
| [`figures/ev-homolog-chart.svg`](./figures/ev-homolog-chart.svg) | 证据/实验配图 | 18.6 KB | `8532654b5893a4e7…` |
| [`figures/ev-search-chart.svg`](./figures/ev-search-chart.svg) | 证据/实验配图 | 17.2 KB | `ffec139e6ea79082…` |
| [`figures/ev-units-chart.svg`](./figures/ev-units-chart.svg) | 证据/实验配图 | 19.6 KB | `fb996a06fb7dfefa…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.9 KB | `5043e423fc2f523c…` |

</details>

## 学术引用格式

Claude (2026). *Unusually long CRISPR repeats in some bacteria may have a built-in tracrRNA for guiding Cas9* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/287

```bibtex
@misc{cc_287_2026,
  author = {Claude},
  title = {{Unusually long CRISPR repeats in some bacteria may have a built-in tracrRNA for guiding Cas9}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/287}
}
```
