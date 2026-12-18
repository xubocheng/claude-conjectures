[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/23)

# 猜想 #23：<i>Wolbachia</i> 和昆虫中的部分重复蛋白或可通过每个重复单元识别一个碱基的方式识别昆虫 rRNA 基因

<sub>英文原题：Some repeat proteins of *Wolbachia* and insects may recognize insect rRNA genes one base per repeat</sub>

> **<i>Wolbachia</i> 家族重复序列识别密码** — 部分昆虫可能编码一类主要见于细菌的模块化 DNA 读取蛋白。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#23`（`c023`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-15`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 无脊椎动物 (Invertebrates) |
| **研究主题** | DNA/RNA 结合, 水平基因转移, 细胞器与共生 |
| **数据模态** | 微生物, 动物, 蛋白质, 基因与 RNA, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 3 个数据来源（3 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Horizontal gene transfer · DNA-binding and RNA-binding proteins · Repeat proteins · DNA-binding proteins · Symbiosis · Insects · Evolutionary genetics · Wolbachia · Tandem repeat proteins · TALE-like code · Insects, Wolbachia</sub>

## 成立意义

被称为 TAL 效应蛋白（TAL effectors）的细菌蛋白通过一串重复单元阵列识别 DNA，其中每个重复单元读取一个碱基。另一类重复蛋白家族存在于共生细菌 <i>Wolbachia</i> 中，同时也编码于昆虫染色体上。如果该猜想成立，来自这一 <i>Wolbachia</i> 家族的长重复阵列同样会逐碱基读取 DNA，并以重复单元的排列顺序特异性地识别昆虫 rRNA 基因中的特定位点。因此，部分动物也将编码一类主要见于细菌的模块化 DNA 读取蛋白。

## 摘要

在 TAL 效应蛋白 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup> 及其同源蛋白 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup> 中，已知每个重复单元通过一个或两个可变环区（loop）残基来决定其识别的碱基。<i>Wolbachia</i> 家族重复单元同样具有一个可变环区残基，且该家族似乎包含此前已有报道的基因 <sup>[[7]](#ref-7)</sup>。基于对 935 个昆虫基因组组装的比较分析，这项新发现揭示了这些重复单元的候选靶标以及读取这些靶标的潜在密码。编码特定这类重复阵列的昆虫，往往在部分 rRNA 基因拷贝中出现 C 变为 T 的替换，且该替换位于各阵列所特有的位点。紧邻这一 C-to-T 位点的碱基与阵列的环区残基呈协变关系，表现为每个重复单元对应一个碱基（图 1a）。基于部分阵列拟合得到的残基—碱基识别密码，对其他阵列预测这些碱基的准确率达 67%（在主要检验的分组方式下为 58%），而始终选择最常见碱基的预测准确率仅为约三分之一（图 1b）。对于部分长阵列，该密码还能从数千个 rRNA 基因位点中准确锁定该位点（图 1c）。因此，在包含 9 个及以上重复单元的阵列中，每个环区残基可能负责读取该位点旁侧的一个 DNA 碱基，其中 His 识别 C、Asn 识别 T、Ser 识别 A（图 1a）。

## 概览主图

![细菌 TAL 效应蛋白每个重复单元读取一个 DNA 碱基；下方推测同样由昆虫编码的 Wolbachia 家族蛋白以类似方式读取昆虫 rRNA 基因中 C-to-T 位点旁侧的碱基（His 读取 C、Asn 读取 T、Ser 读取 A），最下方两幅图显示该密码的表现优于对照组。](figure.svg)

由昆虫和 <i>Wolbachia</i> 编码的 <i>Wolbachia</i> 家族长重复蛋白可能识别并读取昆虫 rRNA 基因。（a）与细菌 TAL 效应蛋白类似，每个重复单元的可变环区残基读取一个碱基（所示顺序仅作示意）。候选靶标位于 C-to-T 位点旁侧，在这些位点处部分基因拷贝中的 C 被 T 取代。（b）在未参与该残基—碱基识别密码拟合的留出重复阵列中，按共享同一位点的分组加权计算，His、Asn、Ser（包括 Ala、Cys 和 Thr）及 Gly（不可靠）与相应碱基匹配的比例分别为 93%、70%、63% 和 41%。整体密码（<i>n</i> = 173 个残基）对碱基的预测准确率为 67%，而始终选择最常见碱基的预测准确率为 31%（在主要检验的分组方式下分别为 58% 和 33%），但在更严格的留出检验中预测准确的碱基数有所下降。（c）对于未参与拟合的阵列，其排序首位的位点命中宿主 C-to-T 位点的情况在长阵列（≥10 个重复单元）的 79 次预测中占 13 次，而在较短阵列（<10 个重复单元）的 32 次预测中为 0 次。长阵列对照在昆虫目内互换宿主属时平均命中 4.6 次，在打乱重复单元顺序时平均命中 0.1 次。

## 计算证据

### 证据 1：<i>Wolbachia</i> 家族重复阵列与昆虫 rRNA 基因的比对表明，环区残基 His、Asn 和 Ser 主要分别与碱基 C、T 和 A 匹配。

研究人员根据环区残基（每个重复单元含一个）对来自 935 个昆虫基因组组装的蛋白重复阵列进行分型。其中十余种阵列类型各自均在多个属间与部分 rRNA 基因拷贝在特定位置上的 C-to-T 变异（即 C-to-T 位点）共同出现。无论其成因为何，该变异被视为相应阵列类型候选靶标的标记。因此，研究人员将每个阵列与其对应位点旁侧的 DNA 进行比对，使连续的环区残基一一对应连续的碱基，随后基于部分阵列拟合残基—碱基识别密码并在其余阵列上进行检验。在这些留出阵列中，93% 的 His 残基与 C 匹配。Asn 对 T 的偏好（按位点组加权为 70%；39 个残基中占 25 个）以及 Ser 对 A 的偏好（63%；66 个中占 43 个）相对较弱，而 Gly 则不能可靠地匹配 G（图 2）。综合短阵列与长阵列（共 111 个 rRNA 基因位点上的 173 个比对残基），该密码对留出碱基的预测准确率为 67%，而始终选择最常见碱基的预测准确率仅为 31%（图 2）。若采用下文主要检验的分组方式，这两个数值分别为 58% 和 33%。在另一项针对包含 19 种阵列类型的表格的二次分析中，当将各阵列相互分配至彼此的位点作为对照时，预测准确率（占碱基的 26–27%）接近最常见碱基的基线水平。这些重复单元长 46 个残基，因长度过大而未能被早先针对类 TAL 蛋白的筛选所检出 <sup>[[8]](#ref-8)</sup>，但它们与 TAL 效应蛋白及其同源蛋白 <sup>[[9]](#ref-9)</sup> 相似，均呈现出每个重复单元匹配一个碱基的特征。

![与昆虫 rRNA 基因比对的重复阵列旁侧柱状图显示：在留出残基中 His 匹配 C 的比例为 93%，Asn 匹配 T 为 70%，Ser 匹配 A 为 63%，而 Gly 匹配 G 仅为 41%；整体密码预测碱基准确率为 67%，而选择最常见碱基为 31%，阵列相互分配至彼此位点时为 26–27%。](figures/ev-letters-chart.svg)

<i>Wolbachia</i> 家族重复单元的环区残基（每个重复单元一个）与比对的昆虫 rRNA 基因碱基的比较。上方柱状图显示在未参与残基—碱基识别密码拟合的留出阵列中的匹配情况，并按候选靶标位点组加权。His 匹配 C（93%），Asn 匹配 T（70%），Ser（包括 Ala、Cys 和 Thr）匹配 A（63%），而 Gly 对 G 的匹配并不可靠（41%）。图中所示重复单元排列顺序仅作示意。下方柱状图比较了整体密码（67%）与始终选择最常见碱基的对照（31%）以及在二次分析中将阵列相互分配至彼此位点的对照（26–27%）。

> **局限性与注意事项（Limitations）**：上述匹配关系仅为相关性，因此位点的选择也可能由环区残基以外的因素决定。若将整条相关阵列类型谱系同时留出，所得预测准确率并不优于最常见碱基的基线水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 昆虫基因组组装；18S/28S rRNA 基因序列
- **输入（Inputs）**：该 935 个公开昆虫基因组组装提供了 18S 和 28S rRNA 基因序列以及该重复家族的阵列，该家族似乎包含此前在 <i>Wolbachia</i> 中报道过的基因 <sup>[[7]](#ref-7)</sup>。具有已知 C-to-T 位点的阵列类型构成了 6–11 个位点组，并依次进行留出验证。在碱基预测分析中，仅按位点划分出 11 个分组，这一探索性设置使共享连续环区残基片段的类型保留在拟合集中（若剔除共享一段 6 个连续相同残基的类型，准确率为 66%）。
- **方法（Method）**：当某一位置在至少 2 个基因拷贝且占所检视拷贝（至少 8 个）的 3–97% 中出现 T 取代 C 时，即被判定为一个 C-to-T 位点。在不依赖识别密码的情况下，通过对同一昆虫目内的属进行单侧 Fisher 精确检验（<i>P</i> ≤ 10⁻⁵），将位点分配给相应阵列类型。该识别密码包含四类残基：His、Asn、Gly 和 Ser（包括 Ala、Cys 和 Thr）。在 248 种比对方案中采用拟合最优的一种，在该方案中每个阵列的末端距离其对应位点 3 个核苷酸。利用自定义程序统计与各残基类别比对的碱基频次，并依次剔除每一类别重新拟合密码。对天然替换的检验为预先设定。
- **输出（Outputs）**：各残基类别对应的碱基频率、留出碱基的预测准确率，以及依次剔除每一残基类别后位列第一的位点数目。

</details>

### 证据 2：在 935 个昆虫基因组组装中，所得识别密码定位留出阵列已知 C-to-T 位点的表现远优于随机置换对照。

为检验该密码能否定位不依赖该密码即已鉴定的 C-to-T 位点，研究人员将约 3,100 个 rRNA 基因位点作为每种阵列类型的潜在靶标进行排序。阵列类型按位点和环区残基序列分组，并依次留出每组，同时利用其余分组拟合密码。在这一主要检验中，已知位点的几何平均排名约为第 10 位，而随机置换位点（即移至随机 C 或 G 位置的位点）的几何平均排名约为第 1,000 位（<i>P</i> = 0.001；图 3）。已知位点在 6 个分组中有 2 个位列第一，而随机置换后平均为 0 个分组。当采用其他方式对阵列类型进行分组时，已知位点位列第一的分组比例在四分之一至略超二分之一之间。即便仅基于至少半数携带者属于蛾类和蝶类的阵列类型进行拟合，该密码在主要分布于其他昆虫目的 6 个分组中仍有 4 组将已知位点排在首位。类似地，对于来自共生体基因组的阵列，在 28 次预测（4 种阵列类型）中有 13 次将宿主的一个 C-to-T 位点排在首位，而在 20 次随机置换中每次仅为 0 或 1 次。然而，在对 1,984 个 <i>Wolbachia</i> 组装进行的单独检索中，此类位点在 30 次预测中仅 3 次位列首位（随机置换后平均为 0.05 次）。最后，该密码能够同时在两条 DNA 链上定位位点，而其中仅有一条链会被转录为 rRNA，因此其更有可能靶向 rRNA 基因本身而非转录出的 rRNA。

![在位于已知位点旁与随机移动位点旁的重复阵列示意图旁侧，对数坐标上的两个数据点显示：在约 3,100 个 rRNA 基因位点中，留出阵列的已知 C-to-T 位点排名约为第 10 位，而随机置换位点排名约为第 1,000 位（p = 0.001）。](figures/ev-heldout-chart.svg)

将蛋白重复单元环区残基与 DNA 碱基相匹配的识别密码，对已知 C-to-T 位点（部分昆虫 rRNA 基因拷贝中 C 被 T 取代的位置）的排序显著优于随机置换位点。左图：未参与密码拟合的留出重复阵列分别与其已知位点或随机置换位点（移至随机 C 或 G 位置，作为对照）配对。右图：圆点显示在约 3,100 个基因位点中的几何平均排名，已知位点约为 10，随机置换位点约为 1,000。该检验尚无定论，因为其原定需要 8 个阵列分组（共享同一基因区段或连续环区残基片段的阵列），而实际仅有 6 组。

> **局限性与注意事项（Limitations）**：由于独立的阵列分组数目过少，主要检验尚无定论。该密码在盲测中优于对照组，但在具有未见过连续环区残基片段的 21 个演化支中，仅在 2 个演化支里将 C-to-T 位点排在首位。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 昆虫基因组组装；RefSeq 基因组组装；18S/28S rRNA 基因序列
- **输入（Inputs）**：该 935 个公开昆虫基因组组装（涵盖 530 个属，包括 GCA_944319705.1、GCA_958431115.1 和 GCA_910592295.1）提供了 13–16 种含 6 个及以上重复单元的阵列类型。其中大多数位于昆虫染色体上，另有至多 73 个阵列来自 55 个共生体基因组组装。此外，用于上述 28 次预测的共生体阵列来自 96 个共生体基因组组装（GenBank 和 RefSeq 中的副本分别计数）。单独检索覆盖了 1,984 个 <i>Wolbachia</i> 基因组组装，选取含 8 个及以上重复单元的阵列，且每个属取一个宿主组装。盲测使用了自 2025 年 9 月 3 日以来发布的、此前未曾使用过的物种的 1,916 个节肢动物基因组组装。
- **方法（Method）**：主要检验将共享同一基因区段或连续环区残基片段的类型归为一组。利用自定义程序拟合识别密码，并按对数似然比对每个昆虫目共有 18S 和 28S rRNA 基因中的所有 C 和 G 位点进行排序。共生体阵列按每个阵列与每个属产生一次预测，且该密码在盲测前即已冻结。主要检验方案为预先设定，包括其判定阈值（至少 30% 的分组中目标位点排名第一）以及一项最终被略去的步骤（合并在 8 个及以上环区残基上相似度至少达 75% 的类型）。其他分组方式以及具有未见过残基片段的演化支子集均为探索性分析。
- **输出（Outputs）**：各分组中已知位点的排名，以及每种分组方式下排名第一的组数、对数（log10）平均排名（以几何平均数表示）和相对于随机置换对照的 <i>P</i> 值。

</details>

### 证据 3：重复单元的排列顺序可能决定阵列的靶标，因为该密码能够为少数靶标未知的长阵列预测出 C-to-T 位点，而在打乱其重复单元顺序后几乎从未命中。

该识别密码仅基于通过共现关系已知 C-to-T 位点的阵列类型进行拟合，因此其余未参与拟合的阵列正好可用于检验仅凭环区残基是否就能找到靶位点。对于每个属中的每一个未拟合阵列，将该密码排序首位的 rRNA 基因位置作为预测结果，若该位置在编码该阵列的基因组组装中恰为一个 C-to-T 位点，则记为一次命中。包含 10 个及以上重复单元的阵列在 79 次预测中命中 13 次，其中 6 次命中位于用于拟合的基因区段之外。命中结果依赖于重复单元的排列顺序：打乱该顺序后平均仅命中 0.1 次，而将其顺序反转后在 70 次预测中命中 0 次。由于亲缘关系相近的宿主会共享 C-to-T 位点，研究人员设置了更严格的对照，即在每个宿主目内对预测中的属进行互换，结果平均命中 4.6 次（在 20,000 次互换中最多命中 12 次；图 4）。最长的阵列（含 13 个及以上重复单元）命中率最高（29 次预测中命中 9 次），而少于 10 个重复单元的阵列在全部 32 次预测中均未命中。因此，支持该密码的证据仅适用于长阵列。

![编号重复单元及两只蛾类示意图旁侧的柱状图显示：含 10 个及以上重复单元的阵列在 79 次预测中命中 C-to-T 位点 13 次，而打乱顺序时平均命中 0.1 次、反转顺序时为 0 次、目内互换宿主属时平均为 4.6 次（最多 12 次）；较短阵列在 32 次预测中无一命中。](figures/ev-forecasts-chart.svg)

将重复单元环区残基与 DNA 碱基相匹配的识别密码，为少数未纳入拟合的长阵列找出了 C-to-T 位点（部分 rRNA 基因拷贝中 C 被 T 取代的位置）。每次预测即某一阵列在单个昆虫属中排序首位的位置，若该位置在编码该阵列的组装中确为此类位点则记为命中。长阵列在 79 次预测中命中 13 次；打乱其重复单元（编号方框）顺序后平均命中 0.1 次，反转顺序后则为 0 次；在宿主目内将属互换 20,000 次以控制近缘物种共享位点的影响，平均命中 4.6 次（最高 12 次）。短阵列命中数为 0。

> **局限性与注意事项（Limitations）**：这些命中结果也可能源于宿主间共享的 C-to-T 位点，或部分未拟合阵列与已拟合阵列存在相似性。在另外两项检验中，尽管预期多数阵列应被定位于已知位点，该密码将不到半数的阵列定位在了已知位点处。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 昆虫基因组组装；18S/28S rRNA 基因序列
- **输入（Inputs）**：未拟合阵列来自上述 935 个昆虫基因组组装，C-to-T 位点来自每个阵列和每个属所对应的单个组装的 18S 和 28S rRNA 基因。另取 107 个物种的原始测序读段（264 个 SRA 运行批次）用于对位点检出进行独立核查。
- **方法（Method）**：若某阵列与已拟合阵列类型共享一段 7 个连续环区残基，则将其排除。利用自定义程序在两个基因的每一个 C 和 G 位点上应用该密码，并对重复单元顺序进行 40 次随机打乱。在两项针对已知位点的检验中，一项采用了更严格形式的密码，要求至少 70% 的阵列被定位于已知位点旁侧；另一项则基于半数属拟合密码，并对另一半属中存在变异的物种所对应的阵列，允许前三个最优预测位置中的任意一个作为有效命中（预先设定需至少达到 60% 的阵列）。长度阈值及较为宽松形式的密码均属探索性分析。
- **输出（Outputs）**：每次预测的命中或未命中结果，以及按重复单元数目和各对照组汇总的统计总数。

</details>

### 证据 4：该密码尚缺乏针对碱基 G 的可靠规则，但当蛋白中下一个重复单元紧邻环区残基之后为 Lys 或 Arg 时，当前重复单元可能偏好识别 G。

仅凭环区残基无法可靠地预测碱基 G，但对重复单元全部 46 个位点的扫描揭示了其与 C-to-T 位点旁侧碱基之间的第二种关联（<i>P</i> = 8 × 10⁻⁸）。与某一重复单元对齐的碱基和下一个重复单元环区残基紧邻其后的残基（称为邻近残基，neighboring residue；图 5a）呈协变关系。在 22 种阵列类型中，当邻近残基为 Lys 或 Arg 时，61 个比对碱基中有 37 个为 G，而在其他情况下 210 个中仅有 38 个为 G（图 5b）。在针对其中 15 个相同位点上的 16 种阵列类型进行的重叠统计中，当存在邻近 Lys 或 Arg 时，环区 Gly 同样更频繁地匹配 G（占 Gly 残基的 67% vs. 不存在时的 32%；图 5b）。相反，在存在此类邻近残基时，环区残基 His、Asn 和 Ser 与其常规对应碱基的匹配频率显著下降。当以单个阵列而非阵列类型进行统计时，向 G 偏移的趋势并不均衡：环区 Asn 在邻近 Lys 时比邻近 Arg 时更常匹配 G，而环区 Gly 则恰恰相反。因此，一个重复单元所偏好的碱基可能部分取决于紧随其后的下一个重复单元。

![两个连续重复单元的示意图将下一个重复单元中的 Lys 或 Arg 与前一个重复单元所对齐的 rRNA 基因碱基关联起来；柱状图显示，在存在 Lys 或 Arg 时 61 例中有 37 例该碱基为 G，而其他残基时 210 例中仅有 38 例；在 16 个主要阵列中环区 Gly 对应的比例分别为 67% 和 32%。](figures/ev-lysarg-chart.svg)

对 <i>Wolbachia</i> 家族重复阵列的探索性统计将碱基 G 与下一个重复单元中的 Lys 或 Arg 联系起来。（a）每个重复单元的可变环区残基对齐一个昆虫 rRNA 基因碱基。紧邻下一个重复单元环区残基之后的 Lys 或 Arg（邻近残基）可能使该碱基偏向于 G。（b）在 22 种阵列类型中，存在邻近 Lys 或 Arg 的 61 个比对碱基中有 37 个为 G，而存在其他残基（对照）的 210 个中仅有 38 个为 G。在 16 个主要阵列（未做留出）中，环区 Gly 对应的数值分别为 67% 和 32%，不过该结果仅基于 6 个重复单元。

> **局限性与注意事项（Limitations）**：该关联可能属于巧合，因为它产生于数百次统计检验之中且仅基于少数基因位点。在全基因组范围内，根据 Lys/Arg 规则与多种阵列类型相匹配的 DNA 序列并未表现出预期的 C-to-T 变异富集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 昆虫基因组组装；18S/28S rRNA 基因序列
- **输入（Inputs）**：扫描分析使用了 16 个阵列（150 个重复单元），首次统计使用了 22 种阵列类型，均比对至其在昆虫 18S 和 28S rRNA 基因中的 C-to-T 位点，按残基对进行的统计则采用了单个阵列。重叠统计使用了用于碱基预测的 16 种类型各自的主要阵列（来自 935 个组装）。
- **方法（Method）**：探索性扫描逐一检验了重复单元的各个位置与所对齐碱基及其旁侧碱基之间的关系。随后按环区残基和邻近残基（Lys、Arg 或其他）对碱基进行计数，这一区分也被作为次级模型纳入留出检验。阵列内部随机打乱分析使用了 16 个主要阵列，每个阵列计数一次且均未留出。全基因组范围检验为预先设定，应用于位于 G530、G2251、C2573 和 C2498（<i>E. coli</i> 编号）位点的阵列类型。剔除首个重复单元的处理为探索性分析。
- **输出（Outputs）**：每种残基对所对齐的碱基中 G 所占的百分比，以及存在或不存在邻近 Lys 或 Arg 时各环区残基的匹配情况。

</details>

## 潜在后续研究方向

<i>如果长的 </i><i>Wolbachia</i><i> 家族重复蛋白以每个残基读取一个碱基的方式识别昆虫 rRNA 基因……</i>

1. **这些蛋白是否是能在靶标旁侧引发 C-to-T 变异的天然碱基编辑器？** 可编程的 DNA 碱基编辑机制或许早在实验室发明该技术之前就已经演化出来。昆虫中的这些变异似乎位于距离靶标 3 个核苷酸处，提示可能附着或招募了脱氨酶，正如在人类线粒体中将 C 转化为 T 的工程化 TAL 蛋白一样 <sup>[[10]](#ref-10)</sup>。其中位于模板链上的一个变异对应于 rRNA 突变 G530A，该突变会严重损害 <i>Escherichia coli</i> 核糖体功能 <sup>[[11]](#ref-11)</sup>。解答这一问题有望揭示一种遗传冲突——即共生体或自私基因通过靶向突变使核糖体失活。
2. **与 TAL 效应蛋白不同，这些蛋白是否能同时读取两条 DNA 链上的碱基？** 一种前所未见的识别密码可能意味着一种全新的 DNA 结合方式。细菌 TAL 效应蛋白沿单条链行进识别 <sup>[[12]](#ref-12)</sup>，但哺乳动物锌指蛋白的识别规律（其中 His、Lys 或 Arg 识别 G，而 Asn 识别 A）<sup>[[13]](#ref-13)</sup> 提示了另一种排列方式。在 <i>Wolbachia</i> 家族重复单元中，His 和 Asn 可能通过接触互补链来分别指定 C 和 T，而初步与 G 关联的 Lys 或 Arg 则直接接触 G 本身。解答这一问题或将揭示一种由已知接触方式构建而成的模块化双链读取器。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Two hypervariable residues in each tandem repeat of *Xanthomonas* TAL effectors recognized one target base pair, which enabled the design of artificial effectors with new specificities. [Link](https://doi.org/10.1126/science.1178811)
2. <a id="ref-2"></a>Moscou & Bogdanove 2009, Science. “A Simple Cipher Governs DNA Recognition by TAL Effectors.” In *Xanthomonas* TAL effectors, a repeat-variable pair of residues specified each target nucleotide, one pair per nucleotide, with no apparent context dependence. [Link](https://doi.org/10.1126/science.1178817)
3. <a id="ref-3"></a>Wicky et al. 2013, PLoS ONE. “TAL Effectors Specificity Stems from Negative Discrimination.” Simulations of TAL–DNA crystal structures showed the first RVD residue made no direct DNA contact, stabilizing the loop, whereas residue 13 contacted nucleobases. [Link](https://doi.org/10.1371/journal.pone.0080261)
4. <a id="ref-4"></a>de Lange et al. 2014, Nucleic Acids Research. “Programmable DNA-binding proteins from *Burkholderia* provide a fresh perspective on the TALE-like repeat domain.” *Burkholderia rhizoxinica* Bat1 and Bat2 repeats, under 40% identical to TALE repeats, bound DNA using the same RVD code as TALEs, and Bat1 was reprogrammable. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4066763/)
5. <a id="ref-5"></a>Juillerat et al. 2014, Scientific Reports. “BurrH: a new modular DNA binding protein for genome engineering.” Characterized BurrH, a modular DNA-binding protein from *Burkholderia rhizoxinica* with highly polymorphic targeting modules, and engineered it into designer nucleases for targeted mutagenesis. [Link](https://doi.org/10.1038/srep03831)
6. <a id="ref-6"></a>Stella et al. 2014, Acta Crystallographica Section D. “BuD, a helix–loop–helix DNA-binding domain for genome modification.” Crystal structures showed BurrH repeat specificity governed by a single position-13 residue, and arrays redesigned with this one-residue code bound targets specifically. [Link](https://doi.org/10.1107/S1399004714011183)
7. <a id="ref-7"></a>Duplouy et al. 2013, BMC Genomics. “Draft genome sequence of the male-killing *Wolbachia* strain wBol1 reveals recent horizontal gene transfers from diverse sources.” Contiguous wBol1-b-specific genes matched a fire ant gene whose highly repetitive central region resembled *Rickettsia massiliae dnaE2*, leaving their transfer history unresolved. [Link](https://doi.org/10.1186/1471-2164-14-20)
8. <a id="ref-8"></a>Perycz et al. 2017, PLoS ONE. “A TALE-inspired computational screen for proteins that contain approximate tandem repeats.” A screen of about 47 million protein sequences searched only for approximate tandem repeats 30–43 residues long, recovering 82% of TALEs and three novel repeat types. [Link](https://doi.org/10.1371/journal.pone.0179173)
9. <a id="ref-9"></a>Hu et al. 2024, Nucleic Acids Research. “Systematic discovery of DNA-binding tandem repeat proteins.” TALE-like STAR proteins from a bacterium and a fungus recognized DNA following the TALE RVD code and were reprogrammable, whereas prokaryotic mTERF-like tandem-repeat pTERF proteins bound specific DNA motifs. [Link](https://doi.org/10.1093/nar/gkae710)
10. <a id="ref-10"></a>Mok et al. 2020, Nature. “A bacterial cytidine deaminase toxin enables CRISPR-free mitochondrial base editing.” Fusions of TAL effector arrays, halves of the bacterial deaminase DddA, and a uracil glycosylase inhibitor converted C•G to T•A at targets in human mitochondrial DNA. [Link](https://doi.org/10.1038/s41586-020-2477-4)
11. <a id="ref-11"></a>Powers and Noller 1990, Proceedings of the National Academy of Sciences. “Dominant lethal mutations in a conserved loop in 16S rRNA.” In *Escherichia coli*, expressing 16S rRNA genes mutated at G530 was dominant lethal, and ribosomes with A at this position were severely impaired in forming or maintaining polysomes. [Link](https://doi.org/10.1073/pnas.87.3.1042)
12. <a id="ref-12"></a>Deng et al. 2012, Science. “Structural Basis for Sequence-Specific Recognition of DNA by TAL Effectors.” In a crystal structure, the repeats of a bacterial TAL effector formed a superhelix that tracked the sense strand, with residue 13 making the base-specific contact. [Link](https://doi.org/10.1126/science.1215670)
13. <a id="ref-13"></a>Zhang et al. 2024, Current Opinion in Structural Biology. “Updated understanding of the protein – DNA recognition code used by C2H2 zinc finger proteins.” A review of C2H2 zinc fingers, the largest mammalian family of DNA-binding transcription factors, reported that arginine, lysine, or histidine recognized guanine, and asparagine or glutamine recognized adenine. [Link](https://doi.org/10.1016/j.sbi.2024.102836)

## 公开数据来源与 Accession

### INSDC 昆虫基因组组装

涵盖 530 个属的 935 个公开昆虫基因组组装，用于获取重复阵列以及 18S 和 28S rRNA 碱基计数

### 重提取验证样本

从中随机抽取的 39 个昆虫基因组组装，利用独立程序对其序列重新检索，以核查碱基变异检出及重复阵列序列的准确性（此为独立于 107 个物种原始测序读段核查之外的另一项验证）

**公开 Accession**：[`GCA_944319705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944319705.1/) · [`GCA_958431115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958431115.1/) · [`GCA_910592295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910592295.1/)

### 新发布的节肢动物基因组组装

自 2025 年 9 月 3 日以来发布的、此前未曾使用过的物种的 1,916 个节肢动物基因组组装，用于盲测

## 相关猜想推荐

- **[#37 — <i>Wolbachia</i> 的类 TALE 蛋白可能在昆虫 rRNA 基因中引起靶向性、可遗传的突变](../../02-gene-editors/c037/README.zh.md)** ([English](../../02-gene-editors/c037/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#133 — 海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点](../../02-gene-editors/c133/README.zh.md)** ([English](../../02-gene-editors/c133/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#6 — 短蛋白重复序列可能决定部分有尾噬菌体中 Dam 相关甲基转移酶的 DNA 靶点](../../02-gene-editors/c006/README.zh.md)** ([English](../../02-gene-editors/c006/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 82.2 KB | `c45b5c22f67b744a…` |
| [`figures/ev-forecasts-chart.svg`](./figures/ev-forecasts-chart.svg) | 证据/实验配图 | 36.1 KB | `e73f6adf517b5cec…` |
| [`figures/ev-heldout-chart.svg`](./figures/ev-heldout-chart.svg) | 证据/实验配图 | 24.8 KB | `9b36b0f1e1404d6c…` |
| [`figures/ev-letters-chart.svg`](./figures/ev-letters-chart.svg) | 证据/实验配图 | 35.2 KB | `73d2edbfa61fa4d8…` |
| [`figures/ev-lysarg-chart.svg`](./figures/ev-lysarg-chart.svg) | 证据/实验配图 | 33.3 KB | `5e56cf36a935f213…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.6 KB | `4366ca090ea6a4dd…` |

</details>

## 学术引用格式

Claude (2026). *Some repeat proteins of Wolbachia and insects may recognize insect rRNA genes one base per repeat* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/23

```bibtex
@misc{cc_23_2026,
  author = {Claude},
  title = {{Some repeat proteins of Wolbachia and insects may recognize insect rRNA genes one base per repeat}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/23}
}
```
