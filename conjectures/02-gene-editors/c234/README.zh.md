[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/234)

# 猜想 #234：部分肠道细菌的核酸酶可能利用两个锌指阵列识别保守噬菌体基因

<sub>英文原题：Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes</sub>

> **双臂锌指核酸酶** — 两个锌指臂位于核酸酶结构域两侧；在少数此类蛋白中，它们可能结合衣壳蛋白、末端酶或其他病毒基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#234`（`c234`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | DNA/RNA 结合, 免疫与防御 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（4 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · DNA-binding and RNA-binding proteins · Nucleases · DNA-binding proteins · Antiviral defense · Microbiology · Protein–DNA recognition · zinc-finger nucleases · homing nucleases · phage–bacteria conflict · Bacteria, mostly gut (Clostridia chief); tailed phages, microviruses</sub>

## 成立意义

已知细菌主要通过两种方式识别噬菌体 DNA 序列：限制性内切酶直接结合短位点，而 CRISPR–Cas 系统则借助向导 RNA 寻找长位点。若该猜想成立，部分细菌核酸酶将与两者均有所不同——它们无需向导即可结合保守噬菌体基因中的长位点，而是由每个核酸酶自身锌指中的氨基酸决定其靶标。通过改变这些锌指，单一蛋白家族便能识别多种不同的病毒基因。

## 摘要

某些噬菌体编码带有锌指的假定归巢内切酶<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，有时锌指排布为单个阵列（即“单臂”）<sup>[[1]](#ref-1)</sup>。如今，基因组与宏基因组数据揭示了一个主要存在于肠道细菌中的蛋白家族，其中两个这样的锌指臂位于一个核酸酶结构域的两侧（图 1a）。为鉴定其潜在靶标，研究者根据每个锌指臂的锌指残基预测其可能结合的 DNA 序列，随后在噬菌体基因中以六种不同间距检索这两种序列。匹配结果较为罕见，但在某一种间距处出现峰值：在 2,946 个非冗余核酸酶中，有 29 个在该间距下具有预测结合位点，而在其他任何间距下最多仅有 5 个（图 1b）。这一峰值在另一组独立的核酸酶中再次出现，从而排除了随机巧合的可能。所预测的靶标包括有尾噬菌体的末端酶及其他保守基因；在独立检索中，还包括亲缘关系无关的微小噬菌体（microviruses）的衣壳基因。因此，少数双臂核酸酶可能利用其锌指残基来靶向保守的噬菌体基因。

## 概览主图

![图中上方将主要存在于肠道细菌中、可能结合保守噬菌体基因内两个半位点的双臂锌指核酸酶与单臂噬菌体核酸酶进行对比；下方柱状图显示预测结合位点在 12 bp 臂间距处出现峰值，且出现在噬菌体基因中而不出现在匹配的细菌基因中。](figure.svg)

少数双臂锌指核酸酶可能靶向保守噬菌体基因。（a）部分假定噬菌体归巢内切酶含有一个锌指阵列（即一个臂）。在主要存在于肠道细菌中的双臂核酸酶中，每个臂可能结合（虚线箭头）一个半位点，即根据其锌指残基预测得到的 DNA 序列。间距（双箭头）指沿着 DNA 从一个臂的最后一个锌指到另一个臂的第一个锌指之间的步长。实线框标示已观察到的特征，虚线框标示推测的特征。锌指数量和位点位置仅为示意。（b）在 2,946 个非冗余核酸酶中，有 29 个在 12 bp 间距处具有预测的噬菌体基因结合位点，而在其他五个间距中每个最多仅有 5 个（图中展示最高计数），在打乱锌指顺序以估算随机匹配时仅有 3 个。（c）在 2,280 个变体（具有相似 DNA 读取残基的核酸酶分组）中，有 37 个在肠道噬菌体基因中具有预测位点，而在匹配的对照（一组具有相似保守性、GC 含量和大小的细菌染色体基因）中则一个也没有。

## 计算证据

### 证据 1：保守噬菌体基因序列中包含极少数双臂核酸酶的预测结合位点，且多位于两臂之间的同一特定间距处。

在每个蛋白中，两个 DUF4379 锌指臂位于一个 Vsr 型核酸酶结构域的两侧，且推测每个臂结合靶位点的一半。这些半位点是利用在具有已知靶标的基因组岛锌指蛋白上训练得到的识别密码，根据锌指残基预测而来的。随后在 IMG/VR 数据库的噬菌体基因中，以六种间距（9–24 bp）同时检索这两个半位点，并在检索中对保守位置赋予更高权重。随机匹配应当分散在这些间距中，但实际观察到的匹配在 12 bp 处形成峰值：在 2,946 个非冗余核酸酶中，有 29 个具有高分位点（图 2）。其他间距仅得到 2–5 个此类核酸酶，接近打乱锌指顺序后发现的 3 个。在 12 bp 处预测到的靶标包括保守的末端酶、门户蛋白、衣壳蛋白、卷尺蛋白、重组酶和整合酶基因。当在肠道噬菌体基因中检索 625 个留出验证（held-out）变体（具有相似 DNA 读取残基的核酸酶分组）的位点时，12 bp 处的峰值再次重现：有 11 个变体在 12 bp 处具有位点，而在其他间距处仅为 0–2 个。最后，由于锌指有可能匹配任意保守编码序列，研究者将肠道噬菌体基因与具有相似保守性、GC 含量和大小的细菌染色体基因进行了对比。在包含留出变体在内的 2,280 个变体中，有 37 个在噬菌体基因中具有位点，但在细菌基因中却无一具有位点（图 1c），这排除了此类非特异性匹配的可能。

![柱状图显示在 2,946 个非冗余核酸酶中，有 29 个在 12 bp 臂间距处具有预测的噬菌体基因位点，而其他五个间距仅各有 2 至 5 个，打乱锌指顺序后为 3 个；图中并附有示意图，展示两个锌指臂分别位于保守噬菌体基因中各自预测半位点的上方。](figures/ev-unrefitted-chart.svg)

双臂核酸酶在保守噬菌体基因中的预测结合位点较为罕见，且在 12 bp 臂间距处形成峰值。在 2,946 个非冗余核酸酶中，于 9、12、15、18、21 和 24 bp 间距处具有高分位点的数量分别为 5、29、5、2、3 和 3 个；相比之下，打乱锌指顺序以估算随机匹配时为 3 个。示意图展示了位于核酸酶结构域两侧的两个锌指臂（图中锌指数量仅为示意）。每个臂可能结合一个半位点，即根据其锌指残基预测得到的序列。臂间距为沿着 DNA 从一个臂的最后一个锌指到另一个臂的第一个锌指之间的距离。

> **局限性与注意事项（Limitations）**：预测位点可能是假阳性，因为该方法仅成功找回了 164 个蛋白中 1 个的已知靶标。12 bp 间距与评分阈值均是从部分数据中选定的，因此该峰值仍可能源于随机巧合。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；IMG/VR 病毒重叠群（contigs）；INPHARED 噬菌体基因组；UHGV 肠道病毒基因组
- **输入（Inputs）**：从 GTDB 基因组、Logan 组装结果及一个宏基因组蛋白集合中的 DUF4379–Vsr–DUF4379 蛋白（DUF4379 即 Pfam PF14311）提取的 2,946 个非冗余核酸酶；625 个留出验证变体及 2,280 个变体的完整集合；基于 79,756 条 IMG/VR 重叠群、培养的有尾噬菌体（INPHARED）及细菌基因构建的蛋白家族谱（profiles）；UHGV 肠道噬菌体基因及相匹配的肠道细菌染色体基因。
- **方法（Method）**：锌指螺旋残基对相似度达到 60% 的蛋白被合并计为一个非冗余核酸酶。自定义程序将在整合型基因组岛上训练得到的识别密码应用于按保守性和丰度加权的密码子水平基因谱，并以 3 bp 为步长对 9–24 bp 的臂间距进行评分。对打乱顺序的锌指以及具有已知靶标的基因组岛蛋白执行了相同流程。GTDB 检验为预先设定。在对留出验证变体进行评分之前，先依据 GTDB 核酸酶选定了间距，并依据 GTDB 和 Logan 核酸酶选定了评分阈值。
- **输出（Outputs）**：各间距、各对照及各数据集中具有位点的核酸酶或变体数量，以及每个位点所在的噬菌体基因。

</details>

### 证据 2：以肠道噬菌体基因为训练数据重新拟合识别密码后，具有预测位点的核酸酶变体比例提升至约十分之一。

研究者利用最初在基因组岛蛋白上训练的识别密码在肠道噬菌体基因中预测出的位点，对该密码进行了重新拟合（refitting）。随后，使用在剔除目标变体后拟合得到的密码版本，对 1,654 个核酸酶变体逐一在更广泛的基因集合中进行评分。匹配结果再次在 12 bp 臂间距处形成峰值：共有 225 个变体具有位点（主要位于有尾噬菌体中），而在其他间距处仅为 12–46 个。然而，即使不存在真实靶标，重新拟合也可能人为制造出匹配，因此研究者通过两种方式对结果进行了检验。首先，在 625 个留出验证变体（其锌指与用于训练的锌指不相似）上测试了重拟合密码。该密码在 12 bp 处为其中 47 个变体预测出了肠道噬菌体位点（重拟合前为 11 个），而在其他间距处仅为 3–8 个（图 3a）。其次，通过八组对照重拟合估算了随机匹配的背景水平——在这些对照中，锌指被重新排列或密码在其他间距下训练。仅在肠道噬菌体基因中，这些对照重拟合仅预测出 21–51 个具有位点的变体，而真实重拟合则预测出 163 个。若更广泛基因集合中的背景水平与之相近，扣除背景后在这 225 个变体中将剩下约 170–200 个，即大约占所评分 1,654 个变体的十分之一（图 3b）。

![两个柱状图分别显示：在不同评分阈值下，留出验证核酸酶变体中具有预测位点的数量在重拟合前为 626 个中的 11 个、重拟合后为 625 个中的 47 个；在更广泛基因集合中，1,654 个变体里有 225 个在 12 bp 臂间距处具有位点（其他间距最多 46 个），估算扣除随机匹配后仍剩余约 170–200 个，约占所评分总数的十分之一。](figures/ev-refit-chart.svg)

根据锌指残基预测 DNA 靶标的识别密码在肠道噬菌体基因上经过部分循环重拟合后，为约十分之一的核酸酶变体给出了预测位点。（a）在锌指与训练锌指不同的留出验证变体中，重拟合后 625 个变体里有 47 个在匹配其两个锌指阵列（臂）的序列之间以 12 bp 间距具有肠道噬菌体位点。重拟合前在另一评分阈值和基因谱集合下有 626 个中的 11 个具有位点，因此两者计数不可直接对比。（b）在更广泛的基因集合中，1,654 个变体里有 225 个在 12 bp 处具有位点，而其他间距最多仅有 46 个。扣除利用重排锌指或改变训练间距在肠道噬菌体基因中进行八组对照重拟合所估算的随机匹配（并假定在更广泛集合中背景相近）后，预计仍剩约 170–200 个变体。

> **局限性与注意事项（Limitations）**：部分预测位点可能是训练伪影（artifacts），因为重拟合过程具有部分循环性。尽管在留出整个基因家族的情况下 12 bp 峰值依然存在，但在固定阈值下重拟合未能胜过八组对照中的四组。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：INPHARED 噬菌体基因组；IMG/VR 病毒重叠群；GTDB 基因组；UHGV 肠道病毒基因组；PLSDB 与 IMG/PR 质粒
- **输入（Inputs）**：1,654 个变体（5,150 个蛋白）、625 个留出验证变体，以及用于对照重拟合的来自肠道训练集的 1,299 个变体；11 个基因集合（9 个来自病毒，1 个来自质粒，1 个来自梭菌染色体）；不含 IMG/VR 成员的 UHGV 有尾噬菌体。
- **方法（Method）**：自定义程序在肠道噬菌体基因谱上对识别密码进行自训练，并按亲缘组（kin group）进行五折交叉验证。具有长连接区（58–64 个残基）的锌指被设定为主要按 12 bp 而非 9 bp 步进。对照重拟合保留了蛋白间的亲缘关系，但反转了锌指顺序、互换了两臂、应用了三种固定打乱方案之一，或在 18、21 或 24 bp 间距下训练密码。研究者还在留出靶基因家族的情况下，以及在大小相近的染色体基因集和噬菌体基因集上重复了重拟合。在与对照重拟合的主比较中，阈值设为宽间距下分数的第 99 百分位数。预先设定的留出验证检验采用了 4.7 nats 的阈值。11 个基因集合的阈值及对 IMG/VR 中缺失家族的预期均属于探索性分析。
- **输出（Outputs）**：各间距及各对照重拟合下具有位点的变体计数，以及每个最高分位点所属的靶标类别。

</details>

### 证据 3：与有尾噬菌体亲缘无关的微小噬菌体（microviruses）序列中也含有预测结合位点，主要位于主衣壳基因中。

微小噬菌体是一类小型单链 DNA 噬菌体，其位点此前从未被用于重拟合识别密码。即便如此，在重拟合密码为其预测出位点的 225 个核酸酶变体中，仍有 36 个的最高分位点位于微小噬菌体中。其中 30 个位点落在主衣壳蛋白（VP1）基因内（图 4b），分布在九个不同的区域。将原始识别密码应用于来自所有生境的变体时，同样预测出了微小噬菌体位点。在动物肠道微小噬菌体的重叠群中，24 个变体在 12 bp 臂间距处具有位点，而在其他间距处仅为 0–4 个。同样，在 IMG/VR 数据库的微小噬菌体基因组中，17 个变体具有位点，而打乱锌指顺序后的均值仅为 3.4 个（图 4a）。这 17 个位点中有 15 个位于衣壳基因内（图 4b），因此两种密码都将绝大多数微小噬菌体位点定位到该基因中。

![柱状图显示 17 个核酸酶变体具有预测的微小噬菌体位点（打乱锌指顺序后均值为 3.4 个），且主衣壳基因在原始密码下包含 17 个位点中的 15 个，在重拟合密码下包含 36 个位点中的 30 个。](figures/ev-microviruses-chart.svg)

微小噬菌体含有锌指核酸酶的预测结合位点，主要集中在主衣壳基因中。（a）在根据锌指残基预测结合 DNA 的原始识别密码下，17 个核酸酶变体在 IMG/VR 微小噬菌体基因组中具有位点，而在 100 次打乱锌指顺序的对照中均值仅为 3.4 个。（b）主衣壳基因包含了这 17 个位点中的 15 个（88%），以及在不包含微小噬菌体位点的数据上重拟合得到的密码所预测的 36 个位点中的 30 个（83%）。检索过程偏重于保守位置，这在一定程度上解释了该聚集现象。

> **局限性与注意事项（Limitations）**：预测位点聚集在衣壳基因中，部分原因在于检索过程偏重保守位置。原始识别密码并未在 IMG/VR 微小噬菌体中为肠道核酸酶预测出超额位点，因此这些靶标结论依赖于重拟合密码。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR 病毒重叠群；INPHARED 噬菌体基因组；Logan 组装结果；UHGV 肠道病毒基因组
- **输入（Inputs）**：1,654 个核酸酶变体（重新分组后为 1,672 个，对应原始密码的 17 与 24 计数），其中之一包含来自 <i>Lawsonibacter aceti</i>（GTDB 中对 <i>Muriventricola aceti</i> 的命名；GCF_025567565.1）的蛋白；来自 IMG/VR 和 INPHARED 的微小噬菌体基因组、来自 319 个动物肠道测序样本的 2,296 条 Logan 重叠群（多为 2–4 kb），以及 7,138 个额外的肠道微小噬菌体。
- **方法（Method）**：自定义程序使用两种密码对按保守性加权的微小噬菌体基因谱进行评分。对照包括其他间距、30 次（动物肠道重叠群）或 100 次（IMG/VR）锌指顺序打乱，以及互换两臂。另一独立自定义程序在 3 和 5 nats 的阈值下将原始密码应用于动物肠道重叠群的原始未加权 DNA 序列。对于额外的肠道微小噬菌体，使用从重拟合中留出靶基因家族的密码进行检索，并将计数与对照重拟合结果比较。针对肠道来源核酸酶的三倍阈值以及原始密码在 IMG/VR 上的检验均属于预先设定的分析。
- **输出（Outputs）**：各数据集、密码、间距和生境下具有微小噬菌体位点的变体数量，以及这些位点在衣壳基因中的位置。

</details>

### 证据 4：在细菌基因组中，该核酸酶基因富集于肠道物种，且所检视基因座中约三分之一邻近可移动元件相关基因。

对 GTDB 基因组数据库的普查共发现 952 个双臂核酸酶基因，分布于 26 个门，但集中于梭菌纲（Clostridia，491 个基因）。当仅统计贡献了一个非冗余核酸酶的 491 个基因组时，携带者在肠道、粪肥及厌氧消化池基因组中的占比（26,534 个中的 216 个）是其他明确来源基因组（68,451 个中的 80 个）的数倍。靶向噬菌体 DNA 的核酸酶与其他核酸酶一样，可能用于宿主防御<sup>[[3]](#ref-3)</sup>、协助可移动元件对抗竞争者<sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>，或仅仅通过归巢（homing）传播自身基因<sup>[[7]](#ref-7)</sup>。因此，研究者检视了这些核酸酶基因的基因组上下文以寻找功能线索。归巢会使该基因位于其靶标旁边，但在 149 个具有预测靶标的核酸酶基因中，无一与该靶标的同源序列位于同一条重叠群上（按随机期望应有 1.1 例）。然而，这些核酸酶基因常邻近可移动元件相关基因（mobility genes），例如编码重组酶和转座酶的基因。在所检视的 667 个核酸酶基因座中，32.7% 位于可移动元件相关基因上下游十个基因范围内，而随机位置的该比例仅为 11.6%。这种邻近性符合可移动元件对它们的利用，但仍无法确定这些核酸酶究竟服务于此类元件、宿主，还是两者皆非。

> **局限性与注意事项（Limitations）**：邻近可移动元件相关基因并不能证明其为可移动元件所用，因为参与宿主防御的限制性内切酶基因以同样高的频率邻近可移动元件相关基因。目前尚未对 DNA 结合或切割活性进行实验测定，且初步的测序 reads 检索也未发现切割痕迹。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；IMG/VR 病毒重叠群；Logan 组装结果；UHGV 肠道病毒基因组
- **输入（Inputs）**：GTDB 物种代表基因组及其标明的来源；用于基因邻域分析的 644 个 GTDB 基因组（源自携带 1,654 个变体成员的 776 个基因组，共 667 个基因座）；来自 IMG/VR 和 UHGV 的病毒序列，以及来自 Logan 组装结果的核酸酶基因。
- **方法（Method）**：自定义程序将这 667 个基因座周围的十基因窗口与相似重叠群上 1,334 个随机位置周围的窗口进行比较。经 Pfam 注释的重组酶、转座酶和动员（mobilization）基因被计为可移动元件相关基因。在整条重叠群上检索每个预测靶标的同源序列。宿主防御检验考察了每个靶标噬菌体的推断宿主门、该位点在宿主所属科基因组中的出现频率，以及靶标密码子近期发生的氨基酸变化。同源序列检索与宿主门检验的随机期望通过在相同生境内部置换靶标获得。宿主门检验与科级频率检验的阈值（<i>P</i> = 0.001）为预先设定。
- **输出（Outputs）**：按分类群和生境统计的基因计数、邻近存在可移动元件相关基因的基因座比例、每条重叠群上的靶标同源序列数量，以及各项宿主防御检验的结果。

</details>

## 潜在后续研究方向

<i>如果主要存在于肠道细菌中的某些锌指核酸酶靶向保守噬菌体基因……</i>

1. **每个锌指是否会跳过密码子第三位碱基，从而实质上从 DNA 中读取蛋白质序列？** 无论编码方式如何变化都能识别基因所编码的蛋白质，这可能使单一核酸酶能够攻击甚至亲缘关系很远的噬菌体。归巢核酸酶可耐受其长靶位点中的序列变异<sup>[[8]](#ref-8)</sup>，而来自 T4 噬菌体的某一种此类核酸酶便结合编码另一种酶活性位点残基的 DNA<sup>[[9]](#ref-9)</sup>。推测相隔三个或四个密码子结合的锌指能够保持读码框对齐，因此每个锌指都可能耐受大部分沉默突变所在的密码子第三位碱基变异。这一问题的答案或许能揭示将锌指残基与病毒蛋白基序联系起来的模块化密码。
2. **内含子和内含肽是否通过打断这些细菌核酸酶结合的位点来保护噬菌体？** 长期被视为遗传寄生虫的元件或许能通过伪装必需基因而使噬菌体受益。噬菌体 T4 中的一段短插入序列即可抵御噬菌体编码的核酸酶<sup>[[10]](#ref-10)</sup>，而自剪接内含子和内含肽也能以类似方式中断基因同时保留蛋白质完整性。通过劈裂结合位点，它们或许能保护诸如末端酶基因之类的预测靶标——这在分枝杆菌噬菌体（mycobacteriophages）中正是内含肽频繁出现的位置<sup>[[11]](#ref-11)</sup>。这种屏蔽效应可能意味着，在沉默突变难以提供逃逸途径的地方，细菌核酸酶反过来正选择保留这些元件。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Merk et al. 2025, Nucleic Acids Research. “Presence of group II introns in phage genomes.” Surveying phage genomes for group II introns, it found four intron-encoded homing endonucleases with multiple CapR/DUF4379/DUF723-like domains plus a C-terminal EDxHD/Vsr-like nuclease domain. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12350094/)
2. <a id="ref-2"></a>Barth et al. 2023, NAR Genomics and Bioinformatics. “Nuclease genes occupy boundaries of genetic exchange between bacteriophages.” Surveyed phage homing endonucleases, finding putative T5orf172 (GIY-YIG subfamily) HEGs enriched in ICP1, T5-like, and other lineages, most carrying Zn-finger DNA-binding domains, often repeated. [Link](https://doi.org/10.1093/nargab/lqad076)
3. <a id="ref-3"></a>Hong & Bondy-Denomy 2026, PLoS Pathogens. “It’s not me, it’s you: Anti-phage nuclease specificity inside a bacterium.” This review grouped anti-phage DNA-targeting systems by specificity cue, describing Shedu and Ppl sensing DNA ends, Wadjet and Lamassu sensing topology, and Zorya sensing membrane perturbation. [Link](https://doi.org/10.1371/journal.ppat.1013959)
4. <a id="ref-4"></a>Barth et al. 2021, eLife. “A chimeric nuclease substitutes a phage CRISPR-Cas system to provide sequence-specific immunity against subviral parasites.” *Vibrio cholerae* phage ICP1 isolates lacking CRISPR–Cas used a chimeric nuclease, Odn, that cleaved replication origins of satellite PLEs 1, 4, and 5, restoring phage reproduction. [Link](https://doi.org/10.7554/elife.68339)
5. <a id="ref-5"></a>LeGault et al. 2022, Nucleic Acids Research. “A phage parasite deploys a nicking nuclease effector to inhibit viral host replication.” The PLE satellite nuclease NixI cleaved *Vibrio cholerae* phage ICP1 DNA at specific motif-containing sites, limiting phage replication and eliminating progeny, likely by nicking. [Link](https://doi.org/10.1093/nar/gkac002)
6. <a id="ref-6"></a>Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” In *Pseudomonas* jumbo phages, the intron-encoded homing endonuclease gp210 of ΦPA3 nicked rival ΦKZ’s RNA polymerase gene, blocking virion assembly and cutting ΦKZ progeny 3.7-fold during co-infection. [Link](https://doi.org/10.1126/science.adl1356)
7. <a id="ref-7"></a>Stoddard 2014, Mobile DNA. “Homing endonucleases from mobile group I introns: discovery to genome engineering.” This review described homing endonucleases as selfish elements driving their own mobility without obvious host benefit, noting secondary maturase and autorepressor functions but no antiviral role. [Link](https://doi.org/10.1186/1759-8753-5-7)
8. <a id="ref-8"></a>Stoddard 2005, Quarterly Reviews of Biophysics. “Homing endonuclease structure and function.” A review reported that homing endonucleases owed their high specificity to long target sites (14–40 bp) yet tolerated a variety of sequence variations within them. [Link](https://doi.org/10.1017/s0033583505004063)
9. <a id="ref-9"></a>Edgell and Shub 2001, Proceedings of the National Academy of Sciences. “Related homing endonucleases I-BmoI and I-TevI use different strategies to cleave homologous recognition sites.” Homing endonucleases from phage T4 and *Bacillus mojavensis* bound homologous sequences centered on DNA encoding active-site residues of thymidylate synthase. [Link](https://doi.org/10.1073/pnas.141222498)
10. <a id="ref-10"></a>Bonocora et al. 2011, Proceedings of the National Academy of Sciences. “A homing endonuclease and the 50-nt ribosomal bypass sequence of phage T4 constitute a mobile DNA cassette.” A 50-nucleotide ribosome-bypass sequence inserted in a phage T4 topoisomerase gene protected against self-cleavage by an associated homing endonuclease, a role frequently played by group I introns. [Link](https://doi.org/10.1073/pnas.1107633108)
11. <a id="ref-11"></a>Kelley et al. 2016, mBio. “Mycobacteriophages as Incubators for Intein Dissemination and Evolution.” Inteins occurred across multiple mycobacteriophage clusters and were pervasive in certain genes, including that of the large terminase subunit. [Link](https://doi.org/10.1128/mbio.01537-16)

## 公开数据来源与 Accession

### GTDB 基因组

用于检索该核酸酶的细菌与古菌物种代表基因组；其中载体蛋白文件使用 R232 版本

**公开 Accession**：[`GCF_025567565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025567565.1/) · [`GCF_018118585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018118585.1/) · [`GCA_947627675`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947627675/)

### Logan 组装结果

基于公共测序数据组装的重叠群（contigs），其中包括动物肠道微小噬菌体重叠群

### IMG/VR 病毒重叠群

用于构建靶标基因家族谱的未培养病毒重叠群

### INPHARED 噬菌体基因组

作为全新靶标集使用的已培养有尾噬菌体（Caudoviricetes）基因组与 GenBank 微小噬菌体基因组

### UHGV 肠道病毒基因组

用作靶标集与对照集的肠道病毒基因组

### PLSDB 与 IMG/PR 质粒

用作对照靶标集的质粒序列

### Pfam DUF4379

位于 Vsr 型核酸酶两侧的锌指臂结构域

**公开 Accession**：[`PF14311`](https://www.ebi.ac.uk/interpro/entry/pfam/PF14311/)

### 致谢

谨就本文所使用的联合基因组研究所（Joint Genome Institute）数据致谢：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#56 — 部分细菌蛋白或利用各自匹配三个密码子的串联重复序列识别噬菌体基因](../../02-gene-editors/c056/README.zh.md)** ([English](../../02-gene-editors/c056/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#44 — 部分巨型病毒中的长锌指阵列可能引导融合核酸酶靶向特定 DNA 序列](../../02-gene-editors/c044/README.zh.md)** ([English](../../02-gene-editors/c044/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.8 KB | `baec843175cef1a7…` |
| [`figures/ev-microviruses-chart.svg`](./figures/ev-microviruses-chart.svg) | 证据/实验配图 | 20.2 KB | `65075da806862fff…` |
| [`figures/ev-refit-chart.svg`](./figures/ev-refit-chart.svg) | 证据/实验配图 | 17.7 KB | `55fbf11ec7aa4971…` |
| [`figures/ev-unrefitted-chart.svg`](./figures/ev-unrefitted-chart.svg) | 证据/实验配图 | 18.0 KB | `10ac8358b19b78ac…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.6 KB | `472c774677939c8e…` |

</details>

## 学术引用格式

Claude (2026). *Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/234

```bibtex
@misc{cc_234_2026,
  author = {Claude},
  title = {{Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/234}
}
```
