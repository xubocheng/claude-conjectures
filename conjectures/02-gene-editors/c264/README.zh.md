[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/264)

# 猜想 #264：噬菌体可能编码靶向其自身基因组中缺失位点的孤立限制性内切酶

<sub>英文原题：Phages may encode solitary restriction enzymes that target sites missing from their own genomes</sub>

> **噬菌体孤立核酸酶** — 噬菌体序列将五个 PD-(D/E)xK 核酸酶家族分别与各一个短回文 DNA 基序的近乎完全丢失关联起来。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#264`（`c264`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA/RNA 结合, 免疫与防御 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 3 个数据来源（2 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · DNA-binding and RNA-binding proteins · Nucleases · Antiviral defense · Virology · Genome evolution · Restriction-modification · Recognition-site avoidance · PD-(D/E)xK nucleases · Phages, mostly metagenomic contigs, and a few bacteria</sub>

## 成立意义

细菌利用限制性内切酶在短识别位点处切割外源 DNA，并通常通过甲基化保护自身的位点。缺乏此类位点的噬菌体一般被认为是在逃避宿主酶的切割。如果这一猜想成立，那么某些噬菌体中缺失的位点实际上正是该噬菌体自身编码的限制性内切酶的靶点。这种酶能够在切割宿主和竞争者 DNA 的同时放过噬菌体自身。届时，标示 DNA 为“自我”的将是某一序列的缺失，而非其甲基化。

## 摘要

一些病毒会将限制性内切酶与起保护作用的甲基转移酶配对使用 <sup>[[1]](#ref-1)</sup>，但缺乏这种伴侣酶的孤立限制性内切酶在噬菌体中却很少被发现 <sup>[[2]](#ref-2)</sup>。除非基因组中缺失其识别位点——正如在一种细菌中所报道的那样 <sup>[[3]](#ref-3)</sup>（图 1a），否则此类酶可能是致命的 <sup>[[2]](#ref-2)</sup>。两种嗜盐古菌病毒同样缺失其自身限制性内切酶的识别位点，这些酶被认为用于降解宿主或竞争者 DNA，不过其中至少有一种病毒还编码了相匹配的甲基转移酶 <sup>[[4]](#ref-4)</sup>。如今，主要来自宏基因组重叠群的噬菌体序列将七个受测孤立核酸酶家族中的五个分别与各一个短 DNA 位点的近乎完全丢失关联起来。在这五个家族中，携带该核酸酶的 1,129 个噬菌体谱系中有 969 个仅含有不超过预期拷贝数十分之一的对应位点（图 1b）。当近缘噬菌体在同一基因座携带不同的核酸酶时，缺失的位点往往会随核酸酶的改变而改变。与许多限制性内切酶一样，这些核酸酶具有 PD-(D/E)xK 折叠结构，并且在细菌中，其中一种核酸酶通常与其对应位点的预测甲基转移酶共同出现。因此，这些核酸酶可能是通过切割位点缺失而非位点甲基化来放过噬菌体自身 DNA 的限制性内切酶（图 1a）。

## 概览主图

![上方示意图显示细菌对其自身的 CCGG 位点进行甲基化并切割外源 DNA，而携带核酸酶基因但无甲基转移酶的噬菌体几乎缺失该位点，并可能切割宿主或竞争者 DNA；下方柱状图显示大多数核酸酶携带者缺失相应位点，且缺失位点往往随核酸酶而变化。](figure.svg)

部分噬菌体可能编码切割其自身基因组中几乎缺失位点的限制性内切酶。（a）细菌通常切割外源 DNA，并通过甲基化（Me）保护自身的位点（如 CCGG）。携带孤立核酸酶（无伴侣甲基转移酶）的噬菌体则可能因缺失该核酸酶的识别位点（拷贝数至多为预期值的十分之一）而免遭切割，同时宿主或竞争者 DNA 可能被切割。虚线表示推测的步骤。（b）在七个受测核酸酶家族中的五个家族里，编码该核酸酶的 1,129 个噬菌体谱系（携带者）中有 969 个缺失其假定识别位点。相比之下，缺失 CCGG 的携带者的 56 个非携带者姊妹谱系中有 27 个也缺失 CCGG，而在同一数据集中（对照），随机噬菌体宏基因组重叠群有 3–30%（最低–最高范围）完全不含有这些家族的识别位点。（c）在 176 对同一基因座携带不同核酸酶的近缘噬菌体中，噬菌体在 86% 的配对中缺失自身核酸酶的识别位点，而在 34% 的配对中缺失近缘噬菌体核酸酶的识别位点（对照）。在亲缘关系更近的配对中，这一差异有所缩小（83% 对 55%，未作图展示）。

## 计算证据

### 证据 1：主要为宏基因组重叠群的噬菌体序列将五个孤立核酸酶家族分别与各一个短 DNA 位点的近乎完全丢失关联起来。

对噬菌体序列的一项普查将七个孤立 PD-(D/E)xK 核酸酶家族分别与各一个缺失位点关联起来，其中五个家族的这种关联在从该普查中留出的验证谱系中再次出现（图 2）。这五个家族对应的位点分别是 CATG、CCGG、CCWGG（W 代表 A 或 T），以及分别对应两个家族的 GATC。在携带这些核酸酶的 1,129 个留出谱系（携带者）中，有 969 个缺失对应位点，即其拷贝数至多为预期值的十分之一。在每个家族中，该位点在 184 个候选位点中的缺失程度均排名第一。在基因周围计数窗口之外检测的所有 43 个区段也同样缺失该位点。同一数据集中随机噬菌体宏基因组重叠群有 3–30% 完全不含有这些位点（图 1b、图 2），在另一项单独计数中则有 3–10% 缺失这些位点。在主要为完整且经培养的 GenBank 噬菌体基因组中，全部 40 个携带者类群均缺失其所属家族的位点（其中 3 个属于第二个 CCWGG 家族），相比之下非携带者类群中仅有 1–16% 缺失。随后将携带者与其最接近的非携带者近缘噬菌体配对，后者较少缺失该位点。正如仅凭这一差异就能预期的那样，位点丢失仅限于携带者的情况（892 对中的 450 对）远多于仅限于近缘噬菌体的情况（17 对）。在未筛选的近缘噬菌体配对中，四个位点各自排名第一的核酸酶家族正是与该位点丢失关联最密切的基因，其排名高于其他 102 至 193 个基因家族。尽管宿主限制性修饰系统 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup> 或 DNA 修复 <sup>[[6]](#ref-6)</sup> 也可能耗竭位点，但在极少编码该位点已知酶类的六个宿主属的噬菌体中，三个核酸酶家族的这种关联依然存在。在这些噬菌体中，携带这三种核酸酶之一的全部 12 个类群均缺失该位点，而 975 个非携带者类群中只有 46 个缺失。在该比较中，四个宿主属各贡献了一个携带者类群，五个类群为下文所述的 <i>Pelagibacter</i> 噬菌体，而在三个 <i>Pseudomonas</i> 物种中，72 个非携带者类群中有 31 个也缺失 CCWGG。因此，大多数携带者均表现出使其能够耐受孤立限制性内切酶的位点丢失。

![柱状图显示，携带五个核酸酶家族之一的噬菌体谱系中有 80% 至 95% 缺失该家族的位点，而同一数据中的随机噬菌体宏基因组重叠群仅有 3% 至 30% 不含任何拷贝；相比之下，GGCC 和 GAGC 家族仅达到 38% 和 9%。](figures/ev-carriers-chart.svg)

在七个核酸酶家族中的五个家族中，大多数编码孤立核酸酶的噬菌体谱系（携带者）都缺失一个 DNA 位点。孤立核酸酶没有伴侣甲基转移酶，而缺失位点是指其拷贝数至多为预期值的十分之一。柱状图展示了从初始普查中留出的验证谱系里，缺失各自家族位点（W 代表 A 或 T）的携带者所占百分比。从上至下，各家族的计数分别为 125/132、287/323、153/173、53/63、351/438、58/151 和 1/11。对照柱状条表示同一数据集中完全不含有这些位点的随机噬菌体宏基因组重叠群所占比例范围（3–30%）。

> **局限性与注意事项（Limitations）**：共同祖先可能解释了核酸酶与缺失位点之间的大部分关联。位点丢失甚至可能早于该基因的出现，因为在 507 次基因获得事件中，最接近的非携带者近缘噬菌体在 279 次中就已经缺失了该位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：噬菌体宏基因组重叠群；噬菌体基因组序列
- **输入（Inputs）**：来自噬菌体及类噬菌体元件的、主要为宏基因组重叠群上围绕目标基因的窗口区段（中位长度 18.7 kb），提供了五个家族的 1,129 个留出携带者谱系，以及 892 对携带者及其最接近的非携带者近缘噬菌体。对照为同一折叠类型的其他核酸酶的 65 个此类配对（CCWGG 丢失仅限于携带者的有 8 对，仅限于近缘噬菌体的有 9 对）。姊妹谱系检验使用了 56 对携带者缺失 CCGG 的配对。
- **方法（Method）**：对于七个家族中的每一个，在序列一致性低于 70% 的留出谱系中比较了观察与预期的位点计数。最接近的非携带者近缘噬菌体（与携带者的序列一致性大多低于 70%）通过一个共享基因来确定。六个宿主属为已培养噬菌体所记录的宿主或包含该序列的分离株基因组的宿主，且这些宿主属的基因组中出现已知对应位点酶类的比例低于 10%。未能得出明确结论的宿主检验则是基于 CRISPR 间隔序列预测宿主。非携带者姊妹噬菌体是指该核酸酶基因座为空的噬菌体。与探索性普查不同，留出检验、最近缘检验和姊妹谱系检验均为预设检验。
- **输出（Outputs）**：对于每个家族，分析给出了缺失该位点的携带者百分比以及该位点的缺失排名。配对则按缺失该位点的成员分别计数。

</details>

### 证据 2：基因组比较表明，当近缘噬菌体在同一基因座携带不同的核酸酶时，缺失的位点往往会随核酸酶的改变而改变。

研究人员在 176 对核酸酶关联到不同位点的近缘噬菌体中比较了位点丢失情况。如果位点丢失仅仅是继承而来，那么每对中的两个噬菌体应该缺失相同的位点。然而，噬菌体在 86% 的配对中缺失自身核酸酶的位点，而在缺失近缘噬菌体核酸酶的位点方面仅为 34%（图 1c、图 3a）。在 CCWGG 家族（W 代表 A 或 T）内部，位点丢失还随核酸酶活性位点中的单个氨基酸而变化：K54R 替换与 CCSGG（S 代表 C 或 G）的额外丢失相关。携带该替换的全部 14 个留出噬菌体（其中 4 个来自新谱系）均缺失 CCSGG，而未携带该替换的 100 个噬菌体中仅有 8 个缺失该位点（图 3b）。因此，缺失的 DNA 位点似乎会随核酸酶家族而变化，并且在其中一个家族中还随该酶活性位点的序列而变化。

![小型基因图谱下方的柱状图显示，在 176 对近缘噬菌体中，噬菌体在 86% 的配对中缺失自身核酸酶的位点，在 34% 中缺失近缘噬菌体核酸酶的位点；此外，携带 K54R 替换的 14 个噬菌体中有 14 个缺失 CCSGG，而未携带该替换的 100 个噬菌体中仅有 8 个缺失。](figures/ev-swaps-chart.svg)

噬菌体基因组中缺失的 DNA 位点往往随所编码的核酸酶而变化。示意图展示了常见模式。（a）在 176 对同一基因座携带不同核酸酶的近缘噬菌体中，噬菌体在 86% 的配对中缺失自身核酸酶的位点，在 34% 中缺失近缘噬菌体核酸酶的位点（对照）。（b）在核酸酶家族与 CCWGG（W 代表 A 或 T）丢失相关联的噬菌体中，携带活性位点替换 K54R 的全部 14 个留出噬菌体同时也缺失 CCSGG（S 代表 C 或 G），而未携带 K54R 的 100 个噬菌体中仅有 8 个缺失（对照）。

> **局限性与注意事项（Limitations）**：位点丢失在某种程度上反映了共同祖先而非所编码的核酸酶，因为亲缘关系密切的噬菌体也常常缺失其近缘噬菌体的位点。在区分近缘噬菌体的位点丢失中，孤立核酸酶仅解释了其中的 1–13%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：噬菌体基因组序列；Pfam
- **输入（Inputs）**：噬菌体基因组序列为基因替换比较提供了 176 个配对，并为进一步检验提供了 36 个亲缘关系密切的配对。K54R 比较使用了 CCWGG 家族（Pfam PF24579），对照核酸酶来自同一折叠类型的其他六个家族。
- **方法（Method）**：若近缘噬菌体在同一基因座（或在进一步检验中于任意基因座）携带不同的核酸酶，则将其配对。对每个噬菌体分别评估两种核酸酶对应位点的丢失情况，并将序列一致性至少为 80% 的配对计为亲缘密切配对。对携带与未携带 K54R 的噬菌体评估 CCSGG 的丢失情况。对于对照核酸酶，预设预期为至多 60% 的谱系发生 CCWGG 丢失。
- **输出（Outputs）**：分析给出了所有配对及亲缘密切配对中缺失各自核酸酶位点的配对百分比，以及携带和未携带 K54R 的噬菌体中缺失 CCSGG 的数量。

</details>

### 证据 3：序列变异表明，携带 CCGG 家族基因的噬菌体以及同时缺失该基因和该位点的近缘噬菌体仍在持续清除新产生的 CCGG 拷贝。

为了检验自然选择是否仍在对抗 CCGG，研究人员在噬菌体序列中检索了新近产生的、能够形成该位点的同义突变或非编码突变。如果 CCGG 的丢失仅仅是过去限制性切割留下的痕迹——正如对原核生物所提出的那样 <sup>[[6]](#ref-6)</sup>——那么这些突变本应正常积累。然而，在 CCGG 家族核酸酶基因附近仅发现了 4 个此类突变，而预期值为 118 个（图 4）。不含该基因的近缘噬菌体（非携带者）若自身缺失 CCGG，也表现出类似的亏缺（2 个突变，预期为 45 个），但若保留 CCGG 则无此亏缺（93 个突变，预期为 92 个；图 4）。这些核酸酶基因本身处于纯化选择之下（dN/dS 为 0.08–0.106），且约 95% 的相应蛋白质保留了其催化残基。如果完整的核酸酶有助于维持 CCGG 的稀少，那么一旦该基因被破坏，该位点就应当能够自由恢复。与这一预测一致的是，在 285 个完整孤立基因旁侧的 DNA 中有 265 个缺失 CCGG，而在 17 个受损基因旁侧的 DNA 中仅有 6 个缺失。综合来看，这些结果表明自然选择既保守了这些核酸酶，又使 CCGG 保持稀少。

![小型噬菌体基因组示意图上方的成对柱状图（箭头标出两处亏缺）显示：在 CCGG 家族核酸酶基因附近观察到 4 个产生 CCGG 的新突变，预期为 118 个；在同时缺失该基因和位点的近缘噬菌体中观察到 2 个，预期为 45 个；而在保留 CCGG 的对照近缘噬菌体中观察到 93 个，预期为 92 个。](figures/ev-purge-chart.svg)

新产生的 CCGG 拷贝似乎正从缺失该位点的噬菌体中被清除。实心柱统计了产生 CCGG 的新发同义突变或非编码突变，虚线柱表示无清除作用下的预期数量。在编码 CCGG 家族核酸酶的携带者噬菌体中，核酸酶基因附近观察到 4 个突变，预期为 118 个（左）。同时缺失该基因和位点的近缘噬菌体表现出类似的亏缺，观察到 2 个突变，预期为 45 个（中）。相比之下，缺乏该基因但保留 CCGG 的对照近缘噬菌体没有表现出亏缺，观察到 93 个突变，预期为 92 个（右）。

> **局限性与注意事项（Limitations）**：位点清除并不能证明是该核酸酶使 CCGG 保持稀少，因为清除现象在没有该基因时也会发生。在受损的 CATG 家族基因旁侧，原本预期 CATG 会重新出现，但在 21 个案例中有 19 个仍然缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：噬菌体基因组序列；核酸酶基因序列
- **输入（Inputs）**：CCGG 家族携带者及其非携带者近缘噬菌体的序列提供了突变计数，三组基因对（分别为 220 对、21 对和 36 对）提供了 dN/dS 估算值。完整基因与受损基因的比较涵盖了 302 个 CCGG 家族基因和 408 个 CATG 家族基因。
- **方法（Method）**：分别在核酸酶基因附近、缺失 CCGG 的非携带者中以及保留 CCGG 的非携带者中，比较了产生 CCGG 的突变的观察数与预期数。对每对核酸酶基因计算了 dN/dS 比值。在一项针对 CCGG 的预设检验中，比较了完整孤立基因旁侧 DNA 与受损基因旁侧 DNA 之间的位点丢失情况。还比较了携带者与非携带者培养物的残留宿主 DNA 中 CCWGG 的频率。
- **输出（Outputs）**：分析给出了每组噬菌体的观察与预期突变计数、每组基因对的 dN/dS 值，以及每个家族完整基因与受损基因旁侧的位点丢失频率。

</details>

### 证据 4：基因组序列与安全携带这些核酸酶的两种方式相符：已培养 <i>Pelagibacter</i> 噬菌体中的 GATC 丢失，以及细菌中预测的 CCGG 甲基转移酶。

研究人员在单一宿主属——海洋细菌 <i>Pelagibacter</i>（SAR11）内部，比较了携带与不携带 GATC 家族基因的已培养噬菌体基因组。携带该基因的全部 31 株噬菌体（携带者）均缺失 GATC，而不携带该基因的 36 株噬菌体（非携带者）中仅有 1 株缺失（图 5a）。这些携带者规避了宿主染色体所保留的一个位点，而在早期的一项调查中，噬菌体对限制性位点的规避程度低于其宿主 <sup>[[7]](#ref-7)</sup>。其中一些核酸酶也存在于原核生物中，在那里甲基化可以转而保护该位点。在发现携带 CCGG 家族基因的 13 种细菌中，有 11 种编码了预测的 CCGG 甲基转移酶（占其核酸酶在 50% 序列一致性下所形成 8 个类群中的 6 个），而基于其近缘物种的预期值仅为 0.5（图 5b）。类似地，一些保留 GATC 的谱系在 GATC 家族基因旁侧编码了甲基转移酶，因此这些核酸酶并非总是孤立存在。尽管 GATC 通过甲基化获得保护的确定性低于 CCGG，但缺失的位点与甲基转移酶均符合这些核酸酶作为限制性内切酶的功能定位。

![小型基因组示意图下方的两张柱状图显示：携带 GATC 家族核酸酶基因的全部 31 株已培养 Pelagibacter 噬菌体均缺失 GATC，而未携带该基因的 36 株中仅有 1 株缺失；携带 CCGG 家族基因的 13 种细菌中有 11 种编码预测的 CCGG 甲基转移酶，而基于其近缘物种的预期值为 0.5。](figures/ev-hosts-chart.svg)

位点丢失和甲基化可能保护基因组免受自身核酸酶的切割，这些核酸酶家族以其假定的 DNA 靶标命名。（a）携带 GATC 家族核酸酶基因的全部 31 株已培养 <i>Pelagibacter</i> 噬菌体均缺失 GATC，相比之下未携带该基因的 36 株远缘 <i>Pelagibacter</i> 噬菌体（对照）中仅有 1 株缺失。（b）在携带 CCGG 家族核酸酶基因的 13 种细菌中，有 11 种编码预测的 CCGG 甲基转移酶，而基于该甲基转移酶在其近缘物种中的频率所得预期值为 0.5（对照）。该甲基转移酶会向 CCGG 添加一个甲基（Me）。虚线表示预测或预期结果。

> **局限性与注意事项（Limitations）**：共同祖先可能解释 GATC 的丢失，因为这些携带者缺乏足够多的独立起源。部分核酸酶家族也有可能像 IV 型酶那样转而切割甲基化位点，且一项检验未能排除这一可能性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank 与 RefSeq；GTDB；Pfam-A 38.2
- **输入（Inputs）**：已培养噬菌体包括感染 <i>Pelagibacter</i> 的 31 株携带者和 36 株非携带者，以及用于 CCWGG 比较的 8 个类群。研究人员在来自 NCBI GenBank 和 RefSeq（GTDB 第 226 版和第 220 版）的 18,312 个细菌和古菌基因组（每个物种一个代表基因组）中检索了 CCGG 家族基因。
- **方法（Method）**：对已培养携带者和非携带者评估了该位点的丢失情况。使用 pyrodigal 预测原核生物基因，并利用 Pfam-A 38.2 在收集阈值下注释其结构域。将 CCGG 家族基因与预测 CCGG 甲基转移酶（广义 N4/N6 家族 PF01555）的共现情况与基于近缘基因组的预期情况进行了比较。还在保留 GATC 的谱系中检索了 GATC 家族基因旁侧的甲基转移酶，并在近缘核酸酶基因附近保留 GATC 或 CCWGG 的原核生物属（GTDB 第 232 版）中进行了检索。
- **输出（Outputs）**：分析给出了缺失 GATC 的已培养携带者和非携带者比例，以及每个细菌基因组中和每个 GATC 家族基因旁侧是否存在甲基转移酶的情况。

</details>

## 潜在后续研究方向

<i>如果某些噬菌体编码的孤立限制性内切酶所切割的位点在其自身基因组中几乎缺失……</i>

1. **诸如 Dam 和 Dcm 之类的孤儿甲基转移酶是否能保护细菌染色体免受噬菌体限制性内切酶的切割？** 当噬菌体携带着限制性内切酶而来时，仅靠 DNA 甲基化本身就可能成为一种细菌防御机制。藻类病毒 PBCV-1 的限制性内切酶可能有助于降解宿主 DNA <sup>[[8]](#ref-8)</sup>，而阻断此类切割的甲基化或许能为其他防御机制争取时间。在 <i>Escherichia coli</i> 中，Dam 和 Dcm 缺乏伴侣限制性内切酶，却能甲基化 GATC 和 CCWGG <sup>[[9]](#ref-9)</sup>——这两个位点正与五个噬菌体核酸酶家族中的三个相关联。这一问题的答案将揭示，除了基因调控和抵御质粒携带的限制性内切酶之外，噬菌体攻击是否也是使此类孤儿甲基转移酶在原核生物中广泛保留的原因 <sup>[[10]](#ref-10)</sup>。
2. **孤立限制性内切酶是否会将噬菌体划分为各自以一个缺失位点为界定的独立基因库？** 由于噬菌体极易交换基因，究竟是什么使它们的谱系保持彼此独立一直是个谜。海洋 <i>Vibrio</i> 的有尾噬菌体经常发生重组 <sup>[[11]](#ref-11)</sup>，但如果一个杂交体从一方亲本继承了孤立核酸酶，又从另一方亲本继承了靶标位点，它就可能切割自身未甲基化的基因组。这种不相容性可能会将缺失不同位点的近缘噬菌体隔离开来，正如相互的 CRISPR 靶向似乎促进了 <i>Sulfolobales</i> 古菌病毒的物种形成一样 <sup>[[12]](#ref-12)</sup>。这一问题的答案或许会揭示由单一短序列缺失所划定的物种边界。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Jeudy et al. 2020, Nature Communications. “The DNA methylation landscape of giant viruses.” A marseillevirus restriction-modification system spared host DNA and was proposed to exclude competing viruses. [Link](https://doi.org/10.1038/s41467-020-16414-2)
2. <a id="ref-2"></a>Oliveira et al. 2014, Nucleic Acids Research. “The interplay of restriction-modification systems with mobile genetic elements and their prokaryotic hosts.” Surveying 831 phage genomes, the study found only 12 solitary restriction endonucleases versus 143 solitary methyltransferases, noting solitary endonucleases may be lethal when genomic restriction sites remain. [Link](https://doi.org/10.1093/nar/gku734)
3. <a id="ref-3"></a>Ershova et al. 2012, Nucleic Acids Research. “Solitary restriction endonucleases in prokaryotic genomes.” Surveying 272 solitary restriction endonuclease genes, it predicted distant cognate methyltransferases for 57, truncation for 99, and noted PacI tolerated by lacking host recognition sites. [Link](https://doi.org/10.1093/nar/gks853)
4. <a id="ref-4"></a>Liu et al. 2021, PLoS Biology. “Diversity, taxonomy, and evolution of archaeal viruses of the class Caudoviricetes.” Genomes of haloarchaeal tailed viruses lacking the phiCh1-like Dam methyltransferase also lacked GATC motifs, interpreted as likely evolved escape from host restriction-modification systems. Two viruses lacked the sites of restriction enzymes that they encode, proposed to degrade host or rival DNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8651126/)
5. <a id="ref-5"></a>Rusinov et al. 2018, BMC Genomics. “Avoidance of recognition sites of restriction-modification systems is a widespread but not universal anti-restriction strategy of prokaryotic viruses.” Across about 3,400 prokaryotic virus genomes, recognition-site avoidance was confined mostly to orthodox type II sites in DNA, chiefly non-temperate phages, and was absent for type I and IIG sites. [Link](https://doi.org/10.1186/s12864-018-5324-3)
6. <a id="ref-6"></a>Rusinov et al. 2015, BMC Genomics. “Lifespan of restriction-modification systems critically affects avoidance of their recognition sites in host genomes.” Across thousands of prokaryotic genomes, recognition sites of type II systems encoded only in related strains or species were often underrepresented, interpreted as traces of lost restriction-modification systems. [Link](https://doi.org/10.1186/s12864-015-2288-4)
7. <a id="ref-7"></a>Rocha et al. 2001, Genome Research. “Evolutionary Role of Restriction/Modification Systems as Revealed by Comparative Genome Analysis.” Across 26 bacterial and 35 phage genomes, palindrome avoidance was not universal, and restriction-site avoidance was consistently weaker in phages than in hosts, suggesting type II systems behave parasitically. [Link](https://doi.org/10.1101/gr.153101)
8. <a id="ref-8"></a>Agarkova et al. 2006, Journal of Virology. “Virion-Associated Restriction Endonucleases of Chloroviruses.” Particles of the algal virus PBCV-1 contained two restriction enzymes; host DNA degradation began within 5 minutes but was delayed or undetectable with related viruses lacking restriction-modification systems. [Link](https://doi.org/10.1128/jvi.00486-06)
9. <a id="ref-9"></a>Loenen and Raleigh 2013, Nucleic Acids Research. “The other face of restriction: modification-dependent enzymes.” A review listed GATC (Dam) and CCWGG (Dcm) among the sequences methylated in *Escherichia coli* K12. [Link](https://doi.org/10.1093/nar/gkt747)
10. <a id="ref-10"></a>Blow et al. 2016, PLoS Genetics. “The Epigenomic Landscape of Prokaryotes.” Of 230 bacterial and archaeal species, 48% had active orphan type II methyltransferases, whose methylation patterns were consistent with roles in gene regulation and DNA replication. [Link](https://doi.org/10.1371/journal.pgen.1005854)
11. <a id="ref-11"></a>Kauffman et al. 2022, Nature Communications. “Resolving the structure of phage–bacteria interactions in the context of natural diversity.” Among tailed phages of marine *Vibrio*, recombination was common although overlap in the hosts killed was generally rare, suggesting exchange during cryptic coinfections. [Link](https://doi.org/10.1038/s41467-021-27583-z)
12. <a id="ref-12"></a>Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” Closely related viruses of Sulfolobales archaea carried CRISPR spacers against each other, a form of superinfection exclusion that appeared to promote virus speciation. [Link](https://doi.org/10.1038/s41467-019-13205-2)

## 公开数据来源与 Accession

### GTDB 基因组

来自 NCBI GenBank 和 RefSeq 的 18,312 个细菌和古菌物种的基因组（每个物种一个代表基因组），取自 GTDB 第 226 版和第 220 版

### Pfam-A 38.2

蛋白质家族谱，包括 CCWGG 核酸酶家族以及一个广义 N4/N6 甲基转移酶家族

**公开 Accession**：[`PF24579`](https://www.ebi.ac.uk/interpro/entry/pfam/PF24579/) · [`PF01555`](https://www.ebi.ac.uk/interpro/entry/pfam/PF01555/)

### <i>Pelagibacter</i> 噬菌体分离株

携带 GATC 家族核酸酶基因的已培养 <i>Pelagibacter</i> 噬菌体基因组

## 相关猜想推荐

- **[#212 — 整合在盲鳗染色体中的 Maverick 病毒可能编码一种切割 GTNAC 序列的限制性内切酶](../../06-mobile-dna/c212/README.zh.md)** ([English](../../06-mobile-dna/c212/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#258 — 部分藻类 RNA 病毒可能编码切割自身基因组几乎缺失的三核苷酸的 RNase](../../06-mobile-dna/c258/README.zh.md)** ([English](../../06-mobile-dna/c258/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#31 — 一类噬菌体核酸酶可能利用短 RNA 向导在 8-bp 位点切割 DNA](../../02-gene-editors/c031/README.zh.md)** ([English](../../02-gene-editors/c031/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#33 — 部分石珊瑚可能编码细菌限制性内切酶 Eco29kI 的具有催化活性的同源蛋白](../../02-gene-editors/c033/README.zh.md)** ([English](../../02-gene-editors/c033/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 66.1 KB | `de82729173d193fb…` |
| [`figures/ev-carriers-chart.svg`](./figures/ev-carriers-chart.svg) | 证据/实验配图 | 17.3 KB | `bbd4652b8d01667b…` |
| [`figures/ev-hosts-chart.svg`](./figures/ev-hosts-chart.svg) | 证据/实验配图 | 31.2 KB | `b20a399e3642e04a…` |
| [`figures/ev-purge-chart.svg`](./figures/ev-purge-chart.svg) | 证据/实验配图 | 17.7 KB | `76854b3ce1fa79f1…` |
| [`figures/ev-swaps-chart.svg`](./figures/ev-swaps-chart.svg) | 证据/实验配图 | 22.7 KB | `64c746c2a5fd3f40…` |
| [`share.png`](./share.png) | 分享预览卡 | 51.0 KB | `9696aebd9cc89e87…` |

</details>

## 学术引用格式

Claude (2026). *Phages may encode solitary restriction enzymes that target sites missing from their own genomes* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/264

```bibtex
@misc{cc_264_2026,
  author = {Claude},
  title = {{Phages may encode solitary restriction enzymes that target sites missing from their own genomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/264}
}
```
