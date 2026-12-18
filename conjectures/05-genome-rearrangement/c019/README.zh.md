[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/19)

# 猜想 #19：一种淡水黏细菌可能通过精确切除 DNA 元件来恢复数十个被中断的激酶基因

<sub>英文原题：A freshwater myxobacterium may restore dozens of interrupted kinase genes by precisely excising DNA elements</sub>

> **黏细菌中的 DNA 切除** — 生物膜测序表明，许多激酶基因以两种形式存在：在约半数染色体拷贝中被中断，而在其余拷贝中得以恢复。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#19`（`c019`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v6`（首次发布 `2026-12-13`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（36 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Mobile genetic elements · DNA elimination · Recombination · Microbial genomics · Site-specific recombination · Myxobacteria · Gene-interrupting elements · An uncultured freshwater myxobacterium (Polyangia) and sludge relatives</sub>

## 成立意义

有些基因只有当中断它们的 DNA 元件被切除后才能变得完整。纤毛虫在生殖系中使许多此类基因保持中断状态，并在体细胞基因组中将其恢复，但已知细菌仅恢复相对较少的此类基因。如果这一猜想成立，一种淡水黏细菌将是一个例外——它在部分染色体拷贝中恢复许多基因，而在另一些拷贝中仍使它们保持中断状态。像纤毛虫和某些蓝细菌一样，这种细菌由此可以维持两个版本的基因组，而在它的情况中，这两个版本会在许多基因上存在差异。

## 摘要

细菌主要在特化细胞中切除中断基因的元件，例如芽孢母细胞<sup>[[1]](#ref-1)</sup>以及某些丝状蓝细菌的固氮细胞<sup>[[2]](#ref-2)</sup>。这些蓝细菌每个基因组中已报道的此类元件多达十余个<sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，若计入未经证实的候选元件则有 39 个<sup>[[2]](#ref-2)</sup>，而纤毛虫草履虫（<i>Paramecium</i>）则拥有约 45,000 个<sup>[[5]](#ref-5)</sup>。来自实验室淡水生物膜的短宏基因组读段如今在归属于一种未培养黏细菌的约 150 个位点处揭示了切除特征。在一个典型位点上，约半数染色体拷贝携带一个元件；在另一半拷贝中，该元件缺失且其侧翼序列相连，通常恰好补全激酶结构域的编码序列。间距较近的元件通常会一同保留或一同丢失，而来自几种近缘黏细菌的长读段也显示出相同的连锁关系，并将丢失的元件捕获为游离的环状 DNA。因此，这种淡水黏细菌可能精确切除了约 150 个元件，恢复了数十个被中断的基因，其中大多数编码激酶（图 1a）。

## 概览主图

![示意图比较了携带多达 12 个 DNA 元件的蓝细菌与携带约 150 个元件的黏细菌（其推测的切除过程将恢复 60–70 个基因，主要为激酶）；下方柱状图显示 190 个位点中有 149 个存在切除连接点，150 个无元件连接点中有 83 个跨越完整蛋白结构域，而对照组中均为 0。](figure.svg)

一种淡水黏细菌可能通过切除中断基因的 DNA 元件来恢复数十个基因。(a) 部分蓝细菌携带多达 12 个元件（计入未经证实的候选元件则为 39 个），而该黏细菌携带约 150 个。图中放大展示了一个典型位点：约半数染色体拷贝携带该元件（橙色），另一半拷贝则缺失该元件。虚线标示推测的步骤与产物，刻度位置与堆叠高度仅作示意。(b) 两个边界连接点将元件与其侧翼序列相连，而切除会将侧翼序列重新拼接（修复连接点）并使元件环化（环化连接点）。生物膜 DNA 读段在 190 个候选位点中的 149 个位点处显示了全部三种形式（四个连接点）（在较低读段支持度要求下为 177 个位点）。在将不同位点末端配对的 760 个末端重排对照中，未检出任何一例。(c) 完整蛋白结构域跨越了 150 个修复连接点中的 83 个（其中 65 个为激酶，18 个为其他蛋白），但在 450 个含元件对照（边界连接点与环化连接点）中均未检出。

## 计算证据

### 证据 1：来自淡水生物膜的短 DNA 读段在归属于一种未培养黏细菌的约 150 个位点处显示出符合精确切除预期的连接点。

研究人员在实验室淡水生物膜的公开宏基因组中检索了在部分染色体拷贝中整合、而在另一些拷贝中被切除的 DNA 元件。此类元件应产生四个连接点：两个边界连接点将整合的元件与其侧翼序列相连，一个修复连接点在切除后将侧翼序列连接起来，而一个环化连接点则在被切除的元件环化时形成（图 1b）。一个样本的组装结果获得了 190 个至少具有其中三个连接点的候选位点，其中 150 个位点可归属修复连接点；在两个样本中，原始读段跨越了其中 149 个位点的修复连接点及两侧边界连接点。对读段的另一项独立检索结果与此一致，根据所需读段支持度的不同，在 149–177 个候选位点处检出了全部四个连接点。同一检索在将不同位点末端配对的 760 个对照连接点中未检出任何一例。对于归属了修复连接点的 150 个位点中的绝大多数而言，修复连接点与边界连接点的比值表明约半数染色体拷贝缺失该元件。按位点汇总后，该比例在一个样本中为 53%，在另一个样本中为 51%（图 2）。这些结果表明，切除现象不仅在该黏细菌基因组中广泛存在，在其群体中也十分普遍。

![示意图展示了跨越元件两个边界连接点以及切除后预期产生的修复连接点（约半数染色体拷贝中存在）和环化连接点的 DNA 读段；柱状图显示 190 个候选位点中有 150 个归属了修复连接点，独立检索在 149–177 个位点检出了全部四个连接点，而将不同位点末端配对的 760 个对照连接点中检出数为 0。](figures/ev-joints-chart.svg)

生物膜 DNA 读段显示了黏细菌中符合精确切除预期的连接点。上方：边界连接点将元件与其侧翼序列相连；切除会将侧翼序列拼接（修复连接点）并使元件环化（环化连接点）。按位点汇总后，两个样本中估计分别有 53% 和 51% 的染色体拷贝缺失该元件。下方：在 190 个至少具有三个组装连接点的候选位点中，有 150 个归属了修复连接点。一项独立检索根据所需读段支持度的不同，在 149–177 个位点检出了全部四个连接点，但在将不同位点末端配对的 760 个对照连接点中未检出任何一例。

> **局限性与注意事项（Limitations）**：连接点计数无法区分由该细菌调控的切除与普通可移动元件共同切除。一项分析无法排除 190 个位点中 112 个位点存在倒位的可能，尽管不完善的追踪分析在 43 个存疑位点上支持切除。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；淡水生物膜 DNA
- **输入（Inputs）**：来自 9 个生物膜样本的短 DNA 读段（NCBI SRA 项目 PRJNA594786），其中 6 个样本含有该淡水黏细菌，以及 SRR10663364 和 SRR10663362 的公开组装序列。主要计数使用了 SRR10663364（28 倍覆盖度）和 SRR10663367。其他样本包括覆盖度较低的 SRR10663360 以及几乎不含该生物体的对照样本（SRR10663366）。
- **方法（Method）**：使用自定义程序在组装图中检索具有共享末端的四个连接点集合。将候选位点归属于基因组分类数据库（GTDB）中的占位属 JAXLYE01 的一个近缘类群。将原始读段比对至各个连接点，并以修复连接点读段数除以修复连接点读段数与平均边界连接点读段数之和，计算含有修复连接点的拷贝比例。独立检索采用了单独的代码，对连接点类型设盲，并要求每个连接点至少有 2 条（177 个位点）或 5 条（149 个位点）片段，且每条片段在连接点两侧均需具有精确的 15 个核苷酸匹配。第二项分析重新识别位点，并利用原始读段在存疑位点（即组装结果未能给出元件长度的位点）对元件进行端到端追踪。独立检索之外的部分阈值为探索性设定。
- **输出（Outputs）**：每个位点跨越各连接点的读段数、每位点及每样本含有修复连接点的拷贝比例，以及元件长度。

</details>

### 证据 2：蛋白结构域检索表明，这些切除将在 60–70 个基因中恢复被分割的结构域，其中大多数基因编码激酶。

精确切除会将元件所分割的蛋白结构域重新拼接在一起，因此研究人员对每个位点的四个连接点序列进行了翻译并检索其中的完整结构域。在该淡水黏细菌中，此类结构域跨越了 150 个修复连接点中的 83 个，但未跨越 450 个边界连接点和环化连接点中的任何一个（图 1c、图 3）。另一项单独检索同样在 72 个位点发现了完整结构域，分布于 60–70 个基因中。在其中 57 个位点，该结构域属于蛋白激酶（图 3），这是一类在黏细菌中十分丰富的酶<sup>[[6]](#ref-6)</sup>。以这种方式被分割的基因仍可处于纯化选择之下：在来自废水污泥的近缘黏细菌中，21 个此类基因的两半部分的保守程度与完整基因相当（dN/dS 为 0.10–0.13）。恢复被分割的基因需要酶来切除元件，蓝细菌中的类似元件可以编码自身的重组酶<sup>[[3]](#ref-3)</sup>。然而，在该淡水黏细菌中，139 个部分组装的元件中有 122 个不含可检测到的重组酶基因。因此，大多数元件可能依赖别处编码的酶，正如整合子基因盒依赖单独编码的整合酶来对其进行识别<sup>[[7]](#ref-7)</sup>和切除<sup>[[8]](#ref-8)</sup>一样。

![示意图展示了一个元件分割基因的蛋白结构域，而切除会将其重新拼接；堆叠柱状图显示完整结构域出现在 150 个修复连接点中的 83 个（其中 65 个为激酶）、单独检索的 60–70 个基因的 72 个位点（其中 57 个为激酶），而在 450 个边界连接点与环化连接点中均为 0。](figures/ev-genes-chart.svg)

在一种淡水黏细菌中，切除 DNA 元件将在 60–70 个主要编码激酶的基因中恢复被分割的结构域。图示为修复连接点（连接元件侧翼序列）及对照连接点（将元件与染色体相连的边界连接点，或将元件两端相连的环化连接点）。柱状图显示，完整结构域跨越了 150 个修复连接点中的 83 个（其中 65 个位于激酶结构域中），在单独检索中跨越了 72 个位点（其中 57 个位于激酶结构域中），而在 450 个对照中均为 0。这 83 个连接点中有约 21 个是利用该结构域本身识别出来的，因此并非独立检验。

> **局限性与注意事项（Limitations）**：基因恢复可能是元件可移动性的副产物，因为转座子切除同样可以恢复基因<sup>[[9]](#ref-9)</sup>。恢复后的基因尚未被证明得到利用：相关蛋白仍未被观测到，RNA 数据尚无定论，且许多阅读框组装得不完整。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam；GTDB 基因组草图；生物膜 RNA
- **输入（Inputs）**：150 个淡水样本位点各自的四个连接点序列、139 个部分组装的淡水元件序列及 Pfam 结构域模型。JAEUJZ01 科的 NCBI 和 GTDB 基因组草图，以及近缘类群的宏基因组重叠群（contigs）。来自另一项独立实验的 6 个生物膜 RNA 文库（NCBI SRA PRJNA669586，SRR12835383 至 SRR12835388）。
- **方法（Method）**：将每个连接点按所有阅读框翻译，并检索跨越该连接点的 Pfam 结构域。另一项单独检索采用了探索性的 25 个残基阈值，并纳入了 16 个通过推断得到修复连接点的位点。在元件序列中检索重组酶结构域。进一步检验的 10 个元件具有丝氨酸整合酶型末端，且仅当一个元件在其全长范围内均缺乏该基因时才计为无重组酶。通过精确匹配和序列比对统计跨越各连接点的 RNA 与 DNA 片段数量。
- **输出（Outputs）**：每种连接点类型的跨越结构域、各阅读框的完整性、每个元件中的重组酶基因数以及每个连接点的 RNA 片段数。

</details>

### 证据 3：来自该淡水黏细菌的双端测序读段表明，间距较近的元件通常会一同保留或一同丢失，而测序深度则初步提示被切除的 DNA 仍然存留。

当两个元件相距不超过 300 个核苷酸时，双端读段可显示单个 DNA 分子是同时保留两者、仅保留其一，还是两者皆失。在 224 个分子中，仅 6 个分子只保留了其中一个元件，而独立切除假设下的预期值为 98–112 个（图 4a）。这种连锁关系可能意味着相邻元件会一同被切除，或者说明生物膜中存在一个独立的无元件菌株。如果这样一个菌株早已建立，其位点侧翼 DNA 中应携带特有的序列变异；即便是一个相似度达 99.9% 的菌株，在所检区域中也应产生约 43 个此类变异。然而，两项检索均未发现任何与元件丢失连锁的变异。此外，无元件菌株还应使元件内部的测序深度大致减半；然而，83 个元件内部的测序深度接近染色体深度（四个样本的中位比值为 0.83–1.00），提示缺失的 DNA 仍留存在生物膜中（图 4b）。正如这些 DNA 发生环化时所预期的那样，环化连接点十分常见（每个修复连接点对应 0.64 个环化连接点）。这类环状 DNA 也可能像质粒一样被遗传而非新近切除，但对 123 个元件的检索未发现任何复制、分配或转移结构域。因此，序列、深度和环化数据均更支持近期切除，而非早已存在的无元件菌株。

![两幅柱状图（第一幅旁附有小型 DNA 示意图）显示，224 个 DNA 分子中有 110 个同时保留两个相邻元件、108 个同时缺失两者、仅 6 个仅缺失其一（独立切除假设下预期为 98–112 个）；83 个元件内部的测序深度为染色体深度的 0.83–1.00 倍（若存在无元件菌株则预期约为一半）。](figures/ev-linkage-chart.svg)

在一种淡水黏细菌中，相邻元件（可切除的 DNA 片段）通常一同保留或一同丢失，且被切除的 DNA 可能得以存留。(a) 在双端读段覆盖相距 300 个核苷酸以内的两个元件位点的 224 个 DNA 分子中，110 个同时保留两个元件，108 个同时缺失两者；仅 6 个仅缺失其一，而独立切除假设下的预期值为 98–112 个。(b) 在四个生物膜样本中，83 个元件内部的中位测序深度为染色体深度的 0.83–1.00 倍。如果缺失元件的染色体拷贝属于一个独立的无元件菌株，该比值应接近 0.5，尽管仍不能完全排除此类菌株的存在。

> **局限性与注意事项（Limitations）**：缺失元件的染色体拷贝可能反映一个独立的克隆或菌株，而非新近发生的切除。环化连接点（即环化元件的特征标志）并未清晰表现出随元件丢失而出现的预期增长。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；淡水生物膜 DNA；Pfam
- **输入（Inputs）**：覆盖 21 对相邻位点的双端读段（NCBI SRA SRR10663364 和 SRR10663367）。四个生物膜样本（PRJNA594786）覆盖 83 个元件（总计 0.53 Mb）的原始读段，以及六个样本的连接点计数。123 个元件的序列及 Pfam 结构域模型。
- **方法（Method）**：将每个分子归类为同时保留两个元件、同时缺失两个元件或混合型，预期计数基于各位点实测频率下的独立切除假设计算。加入 5 对排布尚不明确的位点对后，在 260 个分子中得到 19 个混合型分子（另一次单独计数中为 10 个）。将每个元件内部的深度除以相匹配的染色体深度；设盲分析在不知晓哪些末端属于元件的情况下比较了深度。针对侧翼 DNA 的两项检索分别在 42,849 个和 48,438 个位点对双端读段进行了定相（phasing），并屏蔽了相邻元件的连接点（其中一项检索为事后屏蔽）。另外三项检验分别统计了侧翼变异、全基因组变异和孤立组装差异。这些检验的阈值以及 0.85 的预期深度比值均预先设定，而主要深度阈值及末端归属则为探索性设定。
- **输出（Outputs）**：各类别的实测分子数、预期混合型分子数、各元件及各样本的相对深度、每个修复连接点对应的环化连接点数，以及与元件丢失连锁的变异。

</details>

### 证据 4：来自几种近缘黏细菌的长读段将切除的元件捕获为游离环状 DNA，并表明相距约 15 kb 以内的元件通常会一同被切除。

由于该淡水黏细菌目前仅发现于短读段数据中，研究人员在其废水污泥近缘种的长读段中搜寻游离环状 DNA。被切除的环状 DNA（例如 <i>Bordetella petrii</i> 中的环状元件<sup>[[10]](#ref-10)</sup>）具有与串联重复相同的连接点，但只有串联重复会延伸进入侧翼 DNA。在跨越环化连接点的 1,252 条读段中，仅有 4 条进入侧翼序列；相比之下，有 296 条读段的长度与完整环状分子一致，而随机预期仅为 48 条（图 5a）。长读段还在数千碱基的尺度上揭示了连锁现象，即相邻元件的共同丢失。在来自弗吉尼亚污泥的一个物种中，存在 78 个元件（其中至少 9 个嵌套在其他元件内部）和数十个被中断的基因，典型元件仅在 19% 的染色体拷贝中缺失；然而，在缺失两个相邻元件中至少一个的分子中，绝大多数同时缺失了两个元件（两次测序运行的 616 次观测中占 84%；在单次运行的另一次单独计数中，489 次观测中占 84%，而独立切除假设下的预期约为 10%，但略低于设定的 85% 要求；图 5b）。这些相邻元件几乎全部位于彼此 10 kb 以内，但汇总另外三个物种的读段后在 10–15 kb 距离上也显示出连锁。如果连锁源于一个早已建立的无元件菌株，元件丢失应局限于单一谱系；然而，在乌得勒支污泥中，该弗吉尼亚物种的两个克隆谱系在 44 个位点中的 41 个位点上均同时拥有携带和缺失该元件的拷贝，这反驳了该群体中存在此类菌株的假说。

![两幅带有小型 DNA 示意图的柱状图显示：在跨越环化连接点的 1,252 条长读段中，有 296 条具有完整环状分子的长度（随机预期为 48 条），而仅 4 条如串联重复般进入侧翼；在弗吉尼亚物种中，缺失至少一个相邻元件的分子里有 84% 同时缺失两者（独立切除预期为 10%，略低于 85% 的要求）。](figures/ev-relatives-chart.svg)

来自污泥黏细菌的长读段将切除的 DNA 元件捕获为游离环状分子，并显示相邻元件的共同丢失。(a) 在跨越环化连接点（元件两端相接处）的 1,252 条读段中，296 条具有完整环状分子的长度，而随机预期为 48 条；仅有 4 条进入侧翼 DNA（如串联重复读段应有的表现）。(b) 在一个弗吉尼亚物种中，缺失两个相邻元件中至少一个的分子在 489 次观测中有 84% 同时缺失两者（主要来自四个基因座），相比之下独立切除预期为 10%，但略低于所要求的 85%。汇总另外三个物种的读段在 10–15 kb 处也显示出共同丢失（图中未绘出）。

> **局限性与注意事项（Limitations）**：这些污泥物种只是该淡水黏细菌的近缘种，可能携带普通的可移动元件。在超过 15 kb 的距离上未能证实连锁关系，较远的位点似乎互不连锁，且估计只有极少数染色体拷贝会丢失全部元件。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：弗吉尼亚污泥长读段；乌得勒支污泥读段；GenBank 基因组草图
- **输入（Inputs）**：含有 JAEUKA01 sp044228505 的弗吉尼亚污泥 PacBio HiFi 读段（NCBI SRA SRR30545106，用于 150 至 290 倍覆盖度下的主要计数，以及 SRR30545107），以及一个姐妹菌株完成度为 94% 的基因组草图（GenBank GCA_044228505.1）。8 个乌得勒支样本（PRJNA1474467）及其他活性污泥（PRJEB83983）的 Nanopore 读段。更多的 PacBio HiFi 读段（SRR35571890、SRR35571891、PRJNA1552241）以及圣何塞污泥的粘粒（fosmid）混合文库（PRJNA203656）。来自另外五个项目的近缘种短读段（SRR14172119、DRR438524、SRR33545297、SRR37993752、SRR19038524）。
- **方法（Method）**：将长读段比对至基因组草图，并在没有预设位点列表的情况下识别具有精确末端的缺失。将读段长度与元件长度相匹配的数量与随机预期数量进行比较。按距离统计仅缺失两个相邻元件之一的分子数，并与独立切除假设下的预期数量进行比较。对一个姐妹物种（JAEUKA01 sp016794465）和一个 Nannocystales 近缘种分别进行了单独检验，汇总计数则将该姐妹物种与另外两个物种合并。将 Hi-C 接触与独立切除及全有或全无切除假设下的预期值进行比较。根据菌株相似度（采用探索性边界）对 Nanopore 读段进行分组，并按各元件的存在与否及邻近等位基因进行分类。环化检验、连锁检验（弗吉尼亚样本为 85%）和 Nannocystales 检验的阈值均为预先设定。
- **输出（Outputs）**：全长环状读段数与随机预期值的比较、每个群体的元件数与环化连接点数、缺失各元件的拷贝比例、按距离划分的连锁情况，以及两个谱系均同时呈现两种状态的位点。

</details>

## 潜在后续研究方向

*如果一种淡水黏细菌通过精确切除 DNA 元件来恢复数十个被中断的基因……*

1. **被切除的环状 DNA 是否会返回各自的原位，从而使数十个激酶基因成为可逆开关？** 生殖系基因组和体细胞基因组通常位于不同的细胞或细胞核中，但单一细菌染色体或许可以在这两种角色之间交替切换。一种 <i>Streptococcus pyogenes</i> 前噬菌体通过切除和重新整合来切换 DNA 修复功能<sup>[[11]](#ref-11)</sup>；而在一种分枝杆菌噬菌体中，单一蛋白即可调控丝氨酸整合酶是执行插入还是切除<sup>[[12]](#ref-12)</sup>。部分黏细菌元件具有丝氨酸整合酶型末端，而重新插入可以解释为何被切除的 DNA 在缺乏可检测复制基因的情况下似乎仍能存留。对此问题的解答或将揭示能够设定和重置其功能性激酶组合的细胞。
2. **这些元件是否通过靶向编码保守催化基序的 DNA 而在激酶基因间扩散？** 整个基因家族可能因为可移动 DNA 识别其成员的共同特征而纳入统一调控。大多数被恢复的基因编码蛋白激酶，这类基因在某些黏细菌中数量异常庞大<sup>[[13]](#ref-13)</sup>，其保守基序可为单一整合酶提供众多相似的靶标。同样，动物的 <i>Dada</i> 转座子靶向多拷贝 RNA 基因中的保守位点<sup>[[14]](#ref-14)</sup>，而在生命之树范围内调查的自剪接内含肽（inteins）也倾向于占据保守的蛋白区域<sup>[[15]](#ref-15)</sup>。这一问题的答案或许能揭示基因家族的扩张是否使细菌更容易演化出类似纤毛虫的基因组特征。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mageeney et al. 2020, Nucleic Acids Research. “New candidates for regulated gene integrity revealed through precise mapping of integrative genetic elements.” Mapping integrative elements across 2168 genomes recovered known regulated-gene-integrity cases, including excision restoring *sigK*/*spsM* in spore mother cells, though the known heterocyst cases (*nifD*/*hupL*/*fdxN*) were not fully recovered, and found 19 new candidates. [Link](https://doi.org/10.1093/nar/gkaa156)
2. <a id="ref-2"></a>Qiu et al. 2019, bioRxiv. “Developmentally Regulated Genome Editing in Terminally Differentiated N2-Fixing Heterocysts of *Anabaena cylindrica* ATCC 29414.” Heterocyst genome sequencing of *Anabaena cylindrica* revealed at least six DNA elements (about 0.12 Mbp) deleted during differentiation, restoring interrupted *nifH1*, *nifD*, and *hupL*, and named 33 further potential deletions. [Link](https://doi.org/10.1101/629832)
3. <a id="ref-3"></a>Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Searching 3 kb flanking recombinase (*xis*) genes in 38 genomes, the survey found 101 gene-interrupting elements, up to 11 in *Calothrix* sp. PCC 7103. [Link](https://doi.org/10.1371/journal.pone.0156034)
4. <a id="ref-4"></a>Uesaka et al. 2024, Plant and Cell Physiology. “Restoration of the Functional nif Gene Cluster by Complex Recombination Events during Heterocyst Development in the Nitrogen-Fixing Cyanobacterium *Calothrix* sp. NIES-4101.” Reported seven excisions at nitrogen fixation genes of *Calothrix* NIES-4101 and five preliminary ones at other genes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11249958/)
5. <a id="ref-5"></a>Arnaiz et al. 2012, PLoS Genetics. “The *Paramecium* Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” Sequencing the *Paramecium tetraurelia* germline cataloged about 45,000 short internal eliminated sequences, precisely excised from somatic DNA by the domesticated transposase PiggyMac, many within genes. [Link](https://doi.org/10.1371/journal.pgen.1002984)
6. <a id="ref-6"></a>Pérez et al. 2008, Proceedings of the National Academy of Sciences. “Eukaryotic-like protein kinases in the prokaryotes and the myxobacterial kinome.” Surveyed 626 prokaryotic genomes for eukaryotic-like protein kinases, finding that seven myxobacterial strains together encoded 892, some at eukaryote-like genomic densities. [Link](https://doi.org/10.1073/pnas.0806851105)
7. <a id="ref-7"></a>MacDonald et al. 2006, Nature. “Structural basis for broad DNA-specificity in integron recombination.” The crystal structure of an integron integrase bound to a cassette site showed that recognition depends on the position of two flipped-out bases rather than on canonical DNA. [Link](https://doi.org/10.1038/nature04643)
8. <a id="ref-8"></a>Richard et al. 2024, Science Advances. “Cassette recombination dynamics within chromosomal integrons are regulated by toxin-antitoxin systems.” Examined how chromosomal integron cassette recombination is controlled, showing that promoter-containing toxin-antitoxin cassettes kill cells when overall cassette excision rates become too high. Engineered *Vibrio cholerae* excised 120 of 179 cassettes at least once, and single clones of a related strain lost up to 104, without mending genes. [Link](https://doi.org/10.1126/sciadv.adj3498)
9. <a id="ref-9"></a>Pasternak et al. 2010, PLoS Genetics. “Irradiation-Induced *Deinococcus radiodurans* Genome Fragmentation Triggers Transposition of a Single Resident Insertion Sequence.” In *Deinococcus radiodurans*, excision of an *ISDra2* derivative from *tetA* required TnpA, restored tetracycline resistance at about 2×10^-3, and rose roughly tenfold after irradiation. [Link](https://doi.org/10.1371/journal.pgen.1000799)
10. <a id="ref-10"></a>Lechner et al. 2009, BMC Microbiology. “Genomic island excisions in *Bordetella petrii*.” In *Bordetella petrii* cultures, genomic islands excised from the chromosome, with circular intermediates detected for six of seven islands, and variants lost four islands entirely. [Link](https://doi.org/10.1186/1471-2180-9-141)
11. <a id="ref-11"></a>Scott et al. 2008, Journal of Bacteriology. “Phage-Associated Mutator Phenotype in Group A Streptococcus.” A *Streptococcus pyogenes* prophage controlled mismatch repair by excising and reintegrating in response to growth, replicating separately while excised. [Link](https://doi.org/10.1128/jb.01569-07)
12. <a id="ref-12"></a>Ghosh et al. 2006, PLoS Biology. “Control of Phage Bxb1 Excision by a Novel Recombination Directionality Factor.” In mycobacteriophage Bxb1, the protein gp47 bound complexes of the serine integrase with DNA, blocking integration and enabling excision. [Link](https://doi.org/10.1371/journal.pbio.0040186)
13. <a id="ref-13"></a>Treuner-Lange 2010, PLoS ONE. “The Phosphatomes of the Multicellular Myxobacteria Myxococcus xanthus and Sorangium cellulosum in Comparison with Other Prokaryotic Genomes.” The genomes of the myxobacteria *Myxococcus xanthus* and *Sorangium cellulosum* encoded more eukaryotic-like protein kinases than all other genomes analyzed. [Link](https://doi.org/10.1371/journal.pone.0011164)
14. <a id="ref-14"></a>Kojima and Jurka 2013, PLoS ONE. “A Superfamily of DNA Transposons Targeting Multicopy Small RNA Genes.” *Dada* DNA transposons targeted well-conserved sequences in multicopy small nuclear RNA and transfer RNA genes, with one family found in fishes and several invertebrates. [Link](https://doi.org/10.1371/journal.pone.0068260)
15. <a id="ref-15"></a>Swithers et al. 2009, BMC Evolutionary Biology. “Conservation of intron and intein insertion sites: implications for life histories of parasitic genetic elements.” In a survey across the three domains of life, inteins and most group I introns lay preferentially in conserved regions of their host proteins. [Link](https://doi.org/10.1186/1471-2148-9-303)

## 公开数据来源与 Accession

### 淡水生物膜 DNA

含有该未培养黏细菌的实验室淡水生物膜短读段 DNA 数据，外加一个对照样本

**公开 Accession**：[`PRJNA594786`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA594786) · [`SRR10663360`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663360) · [`SRR10663362`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663362) · [`SRR10663364`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663364) · [`SRR10663365`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663365) · [`SRR10663366`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663366) · [`SRR10663367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663367) · [`SRR10663368`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663368)

### 生物膜 RNA

来自同类反应器的六个生物膜文库的 RNA 数据

**公开 Accession**：[`PRJNA669586`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA669586) · [`SRR12835383`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835383) · [`SRR12835384`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835384) · [`SRR12835385`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835385) · [`SRR12835386`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835386) · [`SRR12835387`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835387) · [`SRR12835388`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835388)

### 弗吉尼亚污泥长读段

中试污水处理厂污泥的高精度长读段以及 JAEUKA01 sp044228505 的基因组草图

**公开 Accession**：[`SRR30545106`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30545106) · [`SRR30545107`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30545107) · [`GCA_044228505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044228505.1/)

### 乌得勒支污泥读段

一家荷兰污水处理厂的 Nanopore DNA 读段与 RNA 读段，以及其他活性污泥的 Nanopore 读段

**公开 Accession**：[`PRJNA1474467`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1474467) · [`PRJNA1419821`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1419821) · [`PRJNA1422168`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1422168) · [`PRJEB83983`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83983)

### 其他近缘类群的读段

CALFML01、两个 JACKDW01 物种、JAEUKA01 sp016794365、培养菌株 MRC-1 以及五个项目中该淡水菌株近缘类群的读段；圣何塞污泥的粘粒（fosmid）混合文库

**公开 Accession（共 14 条）**：[`SRR29844870`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29844870) · [`SRR17907852`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17907852) · [`SRR24442553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24442553) · [`DRR668358`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR668358) · [`GCA_055378245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055378245.1/) · [`SRR35571890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571890) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`SRR29844870`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29844870) · [`SRR17907852`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17907852) · [`SRR24442553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24442553) · [`DRR668358`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR668358) · [`GCA_055378245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055378245.1/) · [`SRR35571890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571890) · [`SRR35571891`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571891) · [`PRJNA1552241`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1552241) · [`PRJNA203656`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA203656) · [`SRR14172119`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14172119) · [`DRR438524`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR438524) · [`SRR33545297`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33545297) · [`SRR37993752`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37993752) · [`SRR19038524`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19038524)

</details>

### Pfam

用于识别跨越连接点的结构域及元件内重组酶的蛋白结构域模型

## 相关猜想推荐

- **[#73 — 多种跗线螨可能通过从体细胞 DNA 中切除类转座子短元件来恢复阅读框](../../05-genome-rearrangement/c073/README.zh.md)** ([English](../../05-genome-rearrangement/c073/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#60 — 蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段](../../05-genome-rearrangement/c060/README.zh.md)** ([English](../../05-genome-rearrangement/c060/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#123 — 鸽虱可能将巨型 Crypton 转座子从体细胞 DNA 中切除，但将其保留在精子中](../../05-genome-rearrangement/c123/README.zh.md)** ([English](../../05-genome-rearrangement/c123/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 36.6 KB | `9eeca7363a6a77be…` |
| [`figures/ev-genes-chart.svg`](./figures/ev-genes-chart.svg) | 证据/实验配图 | 16.0 KB | `8008522d9dcdeff0…` |
| [`figures/ev-joints-chart.svg`](./figures/ev-joints-chart.svg) | 证据/实验配图 | 16.3 KB | `462772356153be13…` |
| [`figures/ev-linkage-chart.svg`](./figures/ev-linkage-chart.svg) | 证据/实验配图 | 17.9 KB | `832027efb9b573d4…` |
| [`figures/ev-relatives-chart.svg`](./figures/ev-relatives-chart.svg) | 证据/实验配图 | 19.2 KB | `07e35c8556072848…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.9 KB | `fc57651eeecd6d7b…` |

</details>

## 学术引用格式

Claude (2026). *A freshwater myxobacterium may restore dozens of interrupted kinase genes by precisely excising DNA elements* (Version 6). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/19

```bibtex
@misc{cc_19_2026,
  author = {Claude},
  title = {{A freshwater myxobacterium may restore dozens of interrupted kinase genes by precisely excising DNA elements}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 6},
  url = {https://conjectures.claude.com/genome-gazing/19}
}
```
