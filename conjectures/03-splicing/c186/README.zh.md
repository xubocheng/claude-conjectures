[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/186)

# 猜想 #186：某些霉菌可能在七核苷酸基序处切割 mRNA 并将上游片段环化

<sub>英文原题：Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments</sub>

> **霉菌中的环状 RNA** — 四种霉菌的 RNA-seq 数据显示，在基序 AUACGUU 的同一键位处存在数百个环状 RNA 接头，而在邻近对照位点几乎没有。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#186`（`c186`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi) |
| **研究主题** | RNA 加工, DNA/RNA 结合 |
| **数据模态** | 基因与 RNA, 蛋白质, 进化, RNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（128 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · DNA-binding and RNA-binding proteins · Nucleases · RNA biology · Fungal genomics · circular RNA · endoribonuclease cleavage site · MazF fold · Filamentous fungi (Fusarium, Trichoderma, Neurospora, Clonostachys)</sub>

## 成立意义

细胞通过在特定位点切割部分 mRNA 来对其进行加工或降解。已知执行此类功能的几种真菌酶主要识别 RNA 茎环结构或较短序列。如果该猜想成立，在部分霉菌中所推测的另一种核酸酶则会像某些原核毒素那样倾向于识别更长的序列，并释放出随后闭合成环的 mRNA 片段。因此，部分环状 RNA 将是 mRNA 切割事件的记录，而非剪接产物。

## 摘要

真核生物核酸酶 Ire1 可在仅两三个核苷酸的序列处切割 mRNA <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而一种古菌 MazF 毒素则识别七个核苷酸 <sup>[[3]](#ref-3)</sup>。当 mRNA 片段发生环化时，由于其两端相连形成的接头标记了被切割的磷酸二酯键，因此可以据此定位切割位点（图 1a）。目前，公共 RNA-seq 文库（其中部分经 RNase R 处理以去除线性 RNA）在七核苷酸基序 AUACGUU 的第二个键位（记作 AU|ACGUU）处揭示了此类接头。镰刀菌属（<i>Fusarium</i>）、木霉属（<i>Trichoderma</i>）和脉孢菌属（<i>Neurospora</i>）的四种霉菌各自在该键位处具有 246–1,181 个不同的接头，而在相距九个核苷酸的对照位点处仅有 1 或 2 个（图 1b）。在另一种霉菌粘帚霉属（<i>Clonostachys</i>）中，起始于同一键位的 RNA 片段显著富集，且该基序在跨越三个真菌纲的少数基因中得以保留。由此可见，这四种霉菌可能在 AU|ACGUU 处切割部分 mRNA，留下闭合成环的上游片段（图 1a）。

## 概览主图

![酵母 Ire1 在三核苷酸位点切割 mRNA，而推测的霉菌核酸酶在 AU|ACGUU 处切割并使上游片段闭合成环；下方柱状图显示四种霉菌的环化接头聚集于该基序，且 Clonostachys 的切割末端在此处富集。](figure.svg)

四种霉菌可能在 AU|ACGUU 的标记键位处切割部分 mRNA，从而产生环状 RNA。(a) 裂殖酵母 Ire1 核酸酶切割一个三核苷酸位点，线性片段随后被降解。在霉菌（<i>Fusarium</i>、<i>Trichoderma</i>、<i>Neurospora</i>）中，一种未知核酸酶会切割该七核苷酸基序，上游片段的 3′ 端与其可变的 5′ 端相连，形成环化接头。实线轮廓表示已观察到的特征（下游片段见于 <i>Clonostachys</i>），虚线轮廓表示推测的特征。(b) 在 RNA-seq 数据中，该基序处的不同环化接头数量在禾谷镰刀菌（<i>Fusarium graminearum</i>，来自经 RNase R 处理以去除线性分子的 RNA）中为 1,181 个，在粗糙脉孢菌（<i>Neurospora crassa</i>）中为 406 个，在里氏木霉（<i>Trichoderma reesei</i>）中为 278 个，在亚洲镰刀菌（<i>F. asiaticum</i>）中为 246 个，而在相距九个核苷酸的对照位点处每个物种仅为 1 或 2 个。(c) 在另一种霉菌 <i>Clonostachys</i> 中，切割末端（无帽 RNA 5′ 端，符合下游片段的预期特征）在 204 个基序位点中有 87 个（43%）达到至少本底水平的 4 倍，相比之下，不区分序列的所有位点（对照）中这一比例仅为 1.2%。

## 计算证据

### 证据 1：公共常规转录组测序（bulk RNA-seq）在 <i>Fusarium</i>、<i>Trichoderma</i> 和 <i>Neurospora</i> 的四种菌株中均将数百个环化接头定位于基序 AU|ACGUU 的同一个键位处。

跨越环化接头的测序读段从 RNA 片段的 3′ 端回接至其 5′ 端，因此能够将切割事件精确定位至单个键位。在 <i>Fusarium graminearum</i> 中，此类读段在 221 个 AU|ACGUU 位点处揭示了 1,181 个不同的接头，其 3′ 末端 AU 与多个上游位置相连（图 2）。此类接头在 <i>Neurospora crassa</i> 中有 406 个，在 <i>Trichoderma reesei</i> 中有 278 个，在 <i>F. asiaticum</i> 中有 246 个。相比之下，偏移九个核苷酸的对照位点在每个物种中仅有 1 或 2 个接头（图 2）。在所有基因中，按带有接头的位点比例计算，该基序在 16,384 种可能的 7-mer 中排名第一。按接头读段与跨过完整键位读段的比值计算，该基序在三个物种中排名第一，但在 <i>N. crassa</i> 中排名第三。如果这些接头是建库过程中产生的人工假象，它们也应当出现在其他真菌中；然而，四个亲缘关系较远的物种（其中一种的建库方式与 <i>T. reesei</i> 相同）并未表现出类似的接头过量。反之，如果它们是在逆转录酶于线性 RNA 分子间发生模板转换时产生的，那么接头读段的双端配对读段应当经常落在表观环状区域之外。然而，实际上只有 33 条配对读段落在环外，远低于此类模板转换所预期的 683 条。这些结果均不支持上述两种人工假象。

![下方 mRNA 的 AU|ACGUU 键位通过弧线与上游 5′ 端相连，柱状图显示该键位在 Fusarium graminearum 中有 1,181 个不同环化接头、在 Neurospora crassa 中有 406 个、在 Trichoderma reesei 中有 278 个、在 Fusarium asiaticum 中有 246 个，而相距九个核苷酸的对照位点各自仅有 1 或 2 个。](figures/ev-junctions-chart.svg)

将 RNA 片段的 3′ 端与其 5′ 端相连的环化接头，在四种霉菌中均定位于 AU|ACGUU 基序的标记键位处。弧线将该键位连接至示例性的上游 5′ 端。柱状图统计了 RNA-seq 中不同接头的数量，分别对基序位点或向两侧偏移九个核苷酸的对照位点进行求和。基序位点在 <i>Fusarium graminearum</i> 中有 1,181 个接头，在 <i>Neurospora crassa</i> 中有 406 个，在 <i>Trichoderma reesei</i> 中有 278 个，在 <i>F. asiaticum</i> 中有 246 个，而对照位点在每个物种中仅有 1 或 2 个。其中 <i>F. graminearum</i> 样本经 RNase R 处理以去除线性 RNA。

> **局限性与注意事项（Limitations）**：仅凭接头本身无法判断其是在细胞内形成还是在样本处理过程中形成。仅存在该基序并不足以确保发生切割，因为在测序覆盖度良好的 <i>F. graminearum</i> 基因中，28 个基序位点中有 18 个未检测到接头。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Fusarium</i> RNA-seq 测序数据；<i>Trichoderma</i> 与 <i>Neurospora</i> RNA-seq 数据；缺失 DUF6590 的真菌 RNA-seq 数据
- **输入（Inputs）**：<i>F. graminearum</i>（物种间比较使用 SRR17344583 和 SRR17344588；全基因分析使用 SRR17344588、SRR17344584 和 SRR17344587）、<i>F. asiaticum</i>（SRR27452104）、<i>T. reesei</i>（项目 SRP417176，全基因分析使用 SRP405530）以及 <i>N. crassa</i>（SRR5621551 和 SRR5621553，项目 SRP108153）的 RNA-seq 数据。时间进程实验为 <i>F. graminearum</i> 的总 RNA-seq 数据，包括未处理及使用药物依德因（edeine）处理 1、2 和 4 小时后的样本，每组三个生物学重复（SRR21729517–SRR21729528，项目 SRP399889）<sup>[[4]](#ref-4)</sup>。亲缘关系较远且均缺失 DUF6590 的物种包括毕赤酵母（<i>Komagataella phaffii</i>，其文库在测序机构与试剂盒类型上与 <i>T. reesei</i> 相匹配）、玉米黑粉菌（<i>Mycosarcoma maydis</i>）、裂殖酵母（<i>Schizosaccharomyces pombe</i>）以及酿酒酵母（<i>Saccharomyces cerevisiae</i>，包含一个基因组 DNA 测序批次和两个与光滑念珠菌 <i>Candida glabrata</i> 混合的测序批次）。
- **方法（Method）**：使用自定义程序查找位于注释基因内部或附近、且紧随一段唯一 20-mer 之后的正义链位点。若一条读段在该键位之后至少有 14 个核苷酸与上游 30–6,000 个核苷酸处的同一链序列完全匹配，则计为一条接头读段。连接两个基序拷贝的接头被排除在总计之外。对照包括偏移 ±9 个核苷酸的位点、21 种单核苷酸变异体以及其他 U|A 键位。根据预设标准，阳性物种需在三个或以上位点具有至少十个不同的接头，且接头发生率至少为单核苷酸变异体的三倍及其他对照的五倍。全基因分析对每一种 7-mer 进行排序，并将配对读段的位置与模板转换所预期的位置进行比较。在时间进程分析中，在 150 个位点内将接头读段对跨过该键位的读段进行回归分析，并基于相同计数模拟固定比例下的斜率。
- **输出（Outputs）**：每个物种的接头读段数、不同接头数、带有接头的位点数，以及该基序和各类对照处的接头发生率。

</details>

### 证据 2：来自 <i>Clonostachys</i> 和部分 <i>Fusarium</i> 样本的 RNA 5′ 端测序读段显示，在 AU|ACGUU 处切割所预期的下游片段显著过量。

释放上游片段以形成环状 RNA 的切割事件，理论上还应留下以 ACGUU 起始的下游片段（图 1a）。研究人员在已发表的 <i>Clonostachys</i>（一种捕食其他真菌的霉菌）无帽 RNA 5′ 端（切割末端）文库 <sup>[[5]](#ref-5)</sup> 中检索了此类片段。在 204 个 AU|ACGUU 位点中有 87 个位点的切割末端达到了本底水平的 4 倍，而在所有位置中该比例仅为 1.2%（图 1c）。在全部四个测序批次中，按被切割位点所占比例排序，该基序在所有 7-mer 中均位居第一。该信号十分精准，峰宽仅为一个核苷酸，且该基序的 21 种单核苷酸变异体均未超过本底水平的两倍。在一组含有 <i>Fusarium</i> 的提取物中，产生环状 RNA 的基因在该基序处的切割末端水平也达到了预期值的 4.0 倍。最后，同时含有 <i>Clonostachys</i> 及其猎物葡萄孢属（<i>Botrytis</i>）的八份提取物为检测提取后发生的切割提供了对照——提取后的切割理应同时影响两种真菌的 mRNA。然而在这些提取物中，该基序处的切割末端仅在 <i>Clonostachys</i> 的 mRNA 上富集（为预期水平的 5.6–9.2 倍），而在 <i>Botrytis</i> 的 mRNA 上未见富集（0.4–1.1 倍）。这一差异表明，<i>Clonostachys</i> 的 mRNA 是在两种 RNA 混合之前就被切割的。

> **局限性与注意事项（Limitations）**：这些切割末端也可能是样本解冻过程中菌丝体内部发生切割所产生的人工假象。在来自 <i>Fusarium</i> 和壳囊孢属（<i>Cytospora</i>）的其他 5′ 端数据或 <i>Neurospora crassa</i> 的小 RNA 中，均未明显观察到预期的下游片段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Clonostachys</i> 5′ 端测序数据
- **输入（Inputs）**：已公开的接头连接型无帽 poly(A) RNA 5′ 端文库，来自四个 <i>Clonostachys</i> 测序批次、八份同时含有 <i>Clonostachys</i> 与 <i>Botrytis</i> 的提取物，以及八份含有 <i>Fusarium</i> 的提取物。此外，更多 5′ 端数据来自 <i>Fusarium</i> 子实体（另一独立数据集）、尖孢镰刀菌（<i>F. oxysporum</i>）和 <i>Cytospora</i>。
- **方法（Method）**：使用自定义程序统计每个 7-mer 处的读段 5′ 端数量，并在每个测序批次内按被切割位点的比例对所有 7-mer（每个批次 15,113 至 16,201 个）进行排序。以该基序的单核苷酸变异体作为序列特异性对照。当提取物中同时含有 <i>Clonostachys</i> 和 <i>Botrytis</i> 时，分别对两者的 mRNA 进行独立打分。
- **输出（Outputs）**：每个测序批次中各 7-mer 的排名，以及每个位点和提取物内每个物种的切割末端富集度。

</details>

### 证据 3：来自三个真菌纲的编码序列显示，少数基因保留 AU|ACGUU 的频率高于根据编码蛋白和密码子偏好性所预期的水平。

为检验推测的切割基序是否在进化过程中得以保留，研究人员在包含 <i>Fusarium</i> 和 <i>Trichoderma</i> 的肉座菌目（Hypocreales，隶属粪壳菌纲 Sordariomycetes）中选取了十个富含 AU|ACGUU 位点的基因。它们在另外两个纲——座囊菌纲（Dothideomycetes）和锤舌菌纲（Leotiomycetes）共 88 个属中的直系同源基因，在编码序列中共含有 248 个该基序位点（图 3a）。这一计数远高于同义密码子洗牌后所得的结果（平均 52.8 个位点，最大 75 个），该对照在保留所编码蛋白质和密码子偏好性的同时打乱序列（图 3a, b）。相比之下，该基序的反向互补序列或外类群真菌中均未观察到此类富集。当对几乎所有 7-mer 以相同方式选取基因并检验时，按 z 分数排序，该基序在 16,380 种 7-mer 的编码序列富集度中排名第七。然而，这十个基因中只有部分基因（每个纲约两个至六个）在 Sordariomycetes 之外保留了该基序。在 Dothideomycetes 中，这种富集主要由 <i>FGSG_09412</i> 和激酶基因 <i>RAN1</i> 贡献。因此，其 mRNA 在 <i>Trichoderma reesei</i> 中产生环化接头的 <i>RAN1</i> 正是最广泛保留该基序的基因之一。

![柱状图显示 Dothideomycetes 和 Leotiomycetes 中观察到 248 个 AU|ACGUU 位点（预期 52.8 个），在其他 Sordariomycetes 中观察到 254 个（预期 52 个）；右侧展示两条编码相同蛋白质但分别含与不含该基序的序列。](figures/ev-kept-chart.svg)

在三个真菌纲中，少数基因保留推测切割基序 AU|ACGUU 的频率高于预期。(a) 柱状图对比了编码序列中的基序位点数量与同义密码子洗牌后的均值，该对照保留了蛋白质序列与密码子偏好性。在肉座菌目（Hypocreales）中选取的十个富含该基序基因的直系同源基因，在 Dothideomycetes 和 Leotiomycetes 中含有 248 个位点（预期 52.8 个，须线标记最大值为 75），在 Hypocreales 之外的 Sordariomycetes 中含有 254 个位点（预期 52 个）。这些基因中只有一部分在 Sordariomycetes 之外保留了该基序。(b) 一组精氨酸密码子的示例性替换在不改变蛋白质序列的情况下破坏了该基序。

> **局限性与注意事项（Limitations）**：属间的共同祖先关系可能会夸大编码序列中的基序计数。在去除富集度最高的两个基因后，该基序依然呈现富集，但其在 7-mer 中的排名从第 7 位降至第 366 位。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：真菌基因组组装数据
- **输入（Inputs）**：包含 241 个 RefSeq 和 GenBank 真菌基因组组装的数据集（每个属一个），以 <i>F. graminearum</i>（GCF_000240135.3）作为参考基因组。基因在 24 个 Hypocreales 属中选取，并在 62 个 Dothideomycete 属和 26 个 Leotiomycete 属中进行检验。进一步比较还使用了其他 Sordariomycetes、Chaetothyriales、Eurotiales 以及 20 个外类群属。
- **方法（Method）**：通过与 <i>F. graminearum</i> 的 DIAMOND 双向最佳命中（reciprocal best hits）定义直系同源基因。自定义程序根据编码序列及侧翼区（上游 200 个核苷酸和下游 400 个核苷酸）中基序位点计数的泊松 <i>P</i> 值选取了这十个基因。编码序列的对照采用 1,000 次同义密码子洗牌以及 200 次保留密码子边界二核苷酸的洗牌。编码序列中的排名以及去除两个最强基因后的计数则采用十次洗牌。侧翼区的对照取全基因组侧翼区的预期值或单核苷酸变异体均值中的较大者。针对编码序列、侧翼区以及侧翼区排名的检验为预先设定，而编码序列中的排名及按基因和位点的分析则为探索性分析。
- **输出（Outputs）**：每个基因及真菌类群中观察到和预期的位点数、比对后的位点位置，以及在所有 7-mer 中的排名。

</details>

### 证据 4：来自三个真菌纲的基因组常在 DUF6590 终止密码子后不久含有 AU|ACGUU，这弱提示该类 MazF 蛋白可能即为该核酸酶。

在 Sordariomycetes（包含 <i>Fusarium</i>、<i>Trichoderma</i> 和 <i>Neurospora</i> 的纲）中，下游最常紧随 AU|ACGUU 的基因编码 DUF6590——一种功能未知、但预测其折叠结构类似于序列特异性核糖核酸内切酶 MazF 的蛋白。在 54 个属中有 31 个属在 DUF6590 终止密码子后 400 个核苷酸以内存在该基序，而随机预期仅为 1.6 个属。相比之下，排名第二的基因（为单拷贝基因）在 53 个属中有 14 个属具有此类位点。然而，按单个基因拷贝计算，DUF6590 的领先优势较小，因为在这些属的 103 个 DUF6590 拷贝中只有 33 个含有该位点。在另外两个真菌纲中，该基序同样出现在 DUF6590 之后。此外，在霉菌 <i>Clonostachys</i> 的无帽 RNA 5′ 端文库中，DUF6590 mRNA 本身在该基序处也出现了此类末端的峰值（756 条读段，而八个上游位置仅为 0–5 条）。综上所述，预测的蛋白折叠结构与反复出现的下游位点为一个模型提供了较弱的支持，即 DUF6590 在该基序处切割其自身及其他 mRNA；在此模型中，tRNA 连接酶随后可能将上游片段闭合成环。

> **局限性与注意事项（Limitations）**：DUF6590 尚未作为核酸酶经过实验验证，其 mRNA 也可能只是另一种酶的靶标。环状 RNA 接头并未与 DUF6590 的存在或 mRNA 水平显著相关，且在缺失该基因的白粉寄生孢属（<i>Ampelomyces</i>）中靶位点依然存在。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam DUF6590 蛋白家族；真菌基因组组装数据；携带 DUF6590 真菌的 RNA-seq 数据
- **输入（Inputs）**：Pfam 特征谱 PF20233、241 个 RefSeq 和 GenBank 基因组组装、54 个 Sordariomycete 属（每个属一个）的注释基因组，以及 12 个 <i>Clonostachys</i> 5′ 端文库。RNA-seq 数据来自接头分析中的八个物种、缺失 DUF6590 的霉菌大麦白粉病菌（<i>Blumeria hordei</i>；SRR19091567、SRR19091568 和 SRR19091571），以及另外六个编码 DUF6590 的物种（<i>F. oxysporum</i>、核盘菌 <i>Sclerotinia sclerotiorum</i>、灰葡萄孢菌 <i>Botrytis cinerea</i>、构巢曲霉 <i>Aspergillus nidulans</i>、烟曲霉 <i>A. fumigatus</i> 和马尔尼菲篮状菌 <i>Talaromyces marneffei</i>）。
- **方法（Method）**：使用 hmmsearch 在注释蛋白（采用 PF20233 收集阈值）以及至少 60 个氨基酸的六框开放阅读框（E 值低于 1e−5）中检索 DUF6590。统计终止密码子后 400 个核苷酸内的位点数，并在 <i>Clonostachys</i> DUF6590 mRNA 的该键位及八个上游位置处统计读段 5′ 端数量。采用单侧 Fisher 精确检验比较十个含有 DUF6590 的物种与四个未检测到该基因的远缘物种之间的接头富集情况。预期接头读段数根据 <i>T. reesei</i> 的接头发生率计算。文献检索涵盖了关于一种结合基序的利什曼原虫（<i>Leishmania</i>）核酸酶 <sup>[[6]](#ref-6)</sup>、小鼠 <sup>[[7]](#ref-7)</sup> 与酿酒酵母 <sup>[[8]](#ref-8)</sup> mRNA 片段末端的共有基序，以及 <i>F. oxysporum</i> 中未明原因的 mRNA 末端峰 <sup>[[9]](#ref-9)</sup> 的报道。
- **输出（Outputs）**：每个基因组中 DUF6590 的存在情况、每个属中下游位点的存在情况，以及每个物种中观察到和预期的接头读段数。

</details>

## 潜在后续研究方向

<i>如果某些霉菌在七核苷酸基序处切割部分 mRNA 并产生环状 RNA……</i>

1. **停滞在被切割基序处的核糖体是否会触发第二次切割，从而使环状结构得以闭合？** 环状 RNA 或许保存了通常会被 mRNA 降解途径抹除的翻译停滞记录。mRNA 的 5′ 帽会阻碍成环闭合，但在编码序列内部发生的切割会使核糖体排队滞留，而这种核糖体队列可在无进展降解（no-go decay）过程中触发上游切割，其产生的无帽 5′ 端可由 Trl1 进行磷酸化 <sup>[[10]](#ref-10)</sup>。Trl1 是酵母的 tRNA 连接酶 <sup>[[11]](#ref-11)</sup>，霉菌中的同源蛋白随后可能将这些片段闭合成环，其环长由核糖体间距决定。解答该问题有望揭示 mRNA 质量控制机制会封闭某些片段而非将其彻底销毁。
2. **在两个基序拷贝处的切割能否在不依赖剪接体的情况下完成 mRNA 剪接？** 能够切割并重新连接 mRNA 的通路不仅能改变基因产物的表达量，还能改变所合成蛋白质的种类。在出芽酵母中，核酸酶 Ire1 进行两次切割后，tRNA 连接酶会连接 <i>HAC1</i> mRNA 碱基配对的外显子 <sup>[[12]](#ref-12)</sup>。RNA 二级结构有助于决定哪些酵母 Ire1 靶标被剪接 <sup>[[13]](#ref-13)</sup>；因此，如果折叠能使序列片段对位排列并防止再次切割，富含该基序的霉菌 mRNA 也可能发生剪接。这种剪接机制或许能解释为何某些基因保留了该基序。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Kimmig et al. 2012, eLife. “The unfolded protein response in fission yeast modulates stability of select mRNAs to maintain protein homeostasis.” Mapping Ire1-dependent cleavage sites in *Schizosaccharomyces pombe* mRNAs revealed a UG/C consensus, with 34 of 39 sites lying within open reading frames. [Link](https://doi.org/10.7554/elife.00048)
2. <a id="ref-2"></a>Le Thomas et al. 2021, Nature Communications. “Decoding non-canonical mRNA decay by the endoplasmic-reticulum stress sensor IRE1α.” Mapping endomotif-independent cleavage of two RNAs by phosphorylated oligomeric human IRE1α showed less restricted but reproducible processing, mostly at GC sites (60/69 TNFAIP8L1 reads). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8674358/)
3. <a id="ref-3"></a>Masuda & Inouye 2017, Toxins. “Toxins of Prokaryotic Toxin-Antitoxin Systems with Sequence-Specific Endoribonuclease Activity.” This review of sequence-specific endoribonuclease toxins reported that archaeal *Haloquadratum walsbyi* MazF-hw cleaves the seven-base site UU^ACUCA, present in only 183 of 2610 ORFs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5408214/)
4. <a id="ref-4"></a>Kim et al. 2024, mBio. “Edeine B1 produced by *Brevibacillus brevis* reduces the virulence of a plant pathogenic fungus by inhibiting mitochondrial respiration.” Edeine B1 from *Brevibacillus brevis* inhibited growth and protein synthesis of *Fusarium graminearum*, whose transcriptome was sequenced without edeine and 1, 2, and 4 hours after treatment. [Link](https://doi.org/10.1128/mbio.01351-24)
5. <a id="ref-5"></a>Piombo et al. 2022, Applied and Environmental Microbiology. “Comparative Small RNA and Degradome Sequencing Provides Insights into Antagonistic Interactions in the Biocontrol Fungus *Clonostachys rosea*.” Small RNA and degradome sequencing of *Clonostachys rosea*, confronted with itself or with *Botrytis cinerea* or *Fusarium graminearum*, identified 201 potential gene targets of 282 differentially expressed small RNAs. [Link](https://doi.org/10.1128/aem.00643-22)
6. <a id="ref-6"></a>Bhandari et al. 2011, FEBS Letters. “Ubiquitination of mRNA cycling sequence binding protein from *Leishmania donovani* (LdCSBP) modulates the RNA endonuclease activity of its Smr domain.” *Leishmania donovani* LdCSBP bound an octanucleotide-containing S-phase mRNA UTR via CCCH zinc fingers, and its Smr domain cleaved RNA, an activity reduced by ubiquitination. [Link](https://doi.org/10.1016/j.febslet.2011.02.007)
7. <a id="ref-7"></a>Bracken et al. 2011, Nucleic Acids Research. “Global analysis of the mammalian RNA degradome reveals widespread miRNA-dependent and miRNA-independent endonucleolytic cleavage.” Degradome sequencing of mouse tissues found widespread miRNA-independent endonucleolytic cleavage, including cleavage of a group of mRNAs within a CA-repeat consensus sequence. [Link](https://doi.org/10.1093/nar/gkr110)
8. <a id="ref-8"></a>Peach et al. 2015, Nucleic Acids Research. “Global analysis of RNA cleavage by 5′-hydroxyl RNA sequencing.” Sequencing 5′-hydroxyl RNA ends in budding yeast found several mRNA fragments accumulating during the unfolded protein response, some sharing a sequence motif possibly directing cleavage. [Link](https://doi.org/10.1093/nar/gkv536)
9. <a id="ref-9"></a>Chen et al. 2014, PLoS ONE. “Exploring MicroRNA-Like Small RNAs in the Filamentous Fungus *Fusarium oxysporum*.” Degradome sequencing of *Fusarium oxysporum* showed the 16 strongest high peak-to-total cleavage signals, mostly in 3′ UTRs, had no complementary small RNAs. [Link](https://doi.org/10.1371/journal.pone.0104956)
10. <a id="ref-10"></a>Navickas et al. 2020, Nature Communications. “No-Go Decay mRNA cleavage in the ribosome exit tunnel produces 5′-OH ends phosphorylated by Trl1.” On mRNAs truncated in vivo by a ribozyme, cleavage started at the third collided ribosome and released 5′-hydroxyl fragments, which Trl1 phosphorylated before their degradation. [Link](https://doi.org/10.1038/s41467-019-13991-9)
11. <a id="ref-11"></a>Peschek and Walter 2019, eLife. “tRNA ligase structure reveals kinetic competition between non-conventional mRNA splicing and mRNA decay.” Mutational analyses of Trl1, the yeast tRNA ligase, uncovered kinetic competition between RNA ligation and degradation during *HAC1* mRNA splicing. [Link](https://doi.org/10.7554/elife.44199)
12. <a id="ref-12"></a>Gonzalez et al. 1999, The EMBO Journal. “Mechanism of non‐spliceosomal mRNA splicing in the unfolded protein response pathway.” In reconstituted splicing of *Saccharomyces cerevisiae* *HAC1* mRNA, the exons stayed base-paired after cleavage by Ire1 and were joined by tRNA ligase. [Link](https://doi.org/10.1093/emboj/18.11.3119)
13. <a id="ref-13"></a>Li et al. 2018, eLife. “Engineering ER-stress dependent non-conventional mRNA splicing.” RNA structural features separated Ire1 splicing substrates from decay substrates, and a *Schizosaccharomyces pombe* cleavage substrate was engineered into a splicing substrate. [Link](https://doi.org/10.7554/elife.35388)

## 公开数据来源与 Accession

### <i>Fusarium</i> RNA-seq 测序数据

经 RNase R 处理、总 RNA 及 poly(A) 富集的 <i>Fusarium graminearum</i> RNA-seq 数据；<i>F. asiaticum</i> 的总 RNA-seq 数据

**公开 Accession（共 10 条）**：[`SRR17344588`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344588) · [`SRR17344583`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344583) · [`SRR17344584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344584) · [`SRR17344587`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344587) · [`SRR17344577`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344577) · [`SRR17344578`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344578) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`SRR17344588`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344588) · [`SRR17344583`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344583) · [`SRR17344584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344584) · [`SRR17344587`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344587) · [`SRR17344577`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344577) · [`SRR17344578`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344578) · [`SRR17344579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344579) · [`SRR17344580`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344580) · [`SRR27452104`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27452104) · [`SRP399889`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP399889)

</details>

### <i>Trichoderma</i> 与 <i>Neurospora</i> RNA-seq 数据

去除 rRNA 或总 RNA 的 <i>Trichoderma reesei</i> 与 <i>Neurospora crassa</i> RNA-seq 数据

**公开 Accession（共 17 条）**：[`SRR22114140`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114140) · [`SRR22114144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114144) · [`SRR22114148`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114148) · [`SRR22966123`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966123) · [`SRR22966127`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966127) · [`SRR22966131`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966131) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`SRR22114140`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114140) · [`SRR22114144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114144) · [`SRR22114148`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114148) · [`SRR22966123`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966123) · [`SRR22966127`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966127) · [`SRR22966131`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966131) · [`SRR23061220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23061220) · [`SRR23061228`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23061228) · [`SRR23061236`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23061236) · [`SRR5621551`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5621551) · [`SRR5621553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5621553) · [`SRR8065394`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065394) · [`SRR8065398`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065398) · [`SRR8065402`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065402) · [`SRR8065406`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065406) · [`SRR8065410`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065410) · [`SRR8065414`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065414)

</details>

### 缺失 DUF6590 的真菌 RNA-seq 数据

<i>S. cerevisiae</i>、<i>Komagataella phaffii</i>、<i>Mycosarcoma maydis</i> 与 <i>S. pombe</i> 的 RNA-seq 数据

**公开 Accession（共 43 条）**：[`SRR22682038`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682038) · [`SRR22682039`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682039) · [`SRR22682040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682040) · [`SRR24605046`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605046) · [`SRR24605054`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605054) · [`SRR24605062`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605062) …

<details>
<summary>展开全部 43 条公开数据 Accession</summary>

[`SRR22682038`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682038) · [`SRR22682039`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682039) · [`SRR22682040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682040) · [`SRR24605046`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605046) · [`SRR24605054`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605054) · [`SRR24605062`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605062) · [`SRR26225320`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26225320) · [`SRR26225326`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26225326) · [`SRR26225332`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26225332) · [`SRR38202813`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38202813) · [`SRR38202831`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38202831) · [`SRR38202849`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38202849) · [`SRR25915865`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25915865) · [`SRR25915871`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25915871) · [`SRR25915877`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25915877) · [`SRR25915883`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25915883) · [`SRR29363921`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29363921) · [`SRR29363927`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29363927) · [`SRR29363933`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29363933) · [`SRR31657991`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31657991) · [`SRR30711781`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30711781) · [`SRR30711785`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30711785) · [`SRR30711789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30711789) · [`SRR30711793`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30711793) · [`SRR15880976`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880976) · [`SRR15880979`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880979) · [`SRR15880982`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880982) · [`SRR15880983`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880983) · [`SRR15880984`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880984) · [`SRR15880985`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880985) · [`SRR32138002`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138002) · [`SRR32138007`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138007) · [`SRR32138012`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138012) · [`SRR32138017`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138017) · [`SRR32138022`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138022) · [`SRR18673711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18673711) · [`SRR18673735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18673735) · [`SRR18673759`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18673759) · [`SRR36853343`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853343) · [`SRR36853357`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853357) · [`SRR36853371`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853371) · [`SRR36853385`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853385) · [`SRR36853399`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853399)

</details>

### 携带 DUF6590 真菌的 RNA-seq 数据

携带 DUF6590 的 <i>Botrytis</i>、核盘菌属（<i>Sclerotinia</i>）、<i>F. oxysporum</i>、曲霉属（<i>Aspergillus</i>）及篮状菌属（<i>Talaromyces</i>）的 RNA-seq 数据，每个物种含 0–4 条接头读段（仅分析了所列测序批次中的一部分；SRR3482281 混合了 <i>Sclerotinia sclerotiorum</i> 与菜豆壳球孢菌 <i>Macrophomina phaseolina</i> 分离株，且其样本信息中还列出了平头炭疽菌 <i>Colletotrichum truncatum</i>）

**公开 Accession（共 39 条）**：[`SRR35865558`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35865558) · [`SRR31594097`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31594097) · [`SRR38797795`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38797795) · [`SRR38797796`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38797796) · [`SRR3482281`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3482281) · [`SRR3485026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3485026) …

<details>
<summary>展开全部 39 条公开数据 Accession</summary>

[`SRR35865558`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35865558) · [`SRR31594097`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31594097) · [`SRR38797795`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38797795) · [`SRR38797796`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38797796) · [`SRR3482281`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3482281) · [`SRR3485026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3485026) · [`SRR3485027`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3485027) · [`SRR32931039`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931039) · [`SRR32931040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931040) · [`SRR32931041`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931041) · [`SRR32931042`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931042) · [`SRR32931043`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931043) · [`SRR32931044`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931044) · [`SRR22271590`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271590) · [`SRR22271591`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271591) · [`SRR22271592`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271592) · [`SRR22271593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271593) · [`SRR22271594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271594) · [`SRR22271595`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271595) · [`SRR26419428`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26419428) · [`SRR26419429`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26419429) · [`SRR26419430`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26419430) · [`SRR26419431`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26419431) · [`SRR19811737`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19811737) · [`SRR19811738`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19811738) · [`SRR19811739`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19811739) · [`SRR40427446`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40427446) · [`SRR40427447`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40427447) · [`SRR40427448`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40427448) · [`SRR36721402`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36721402) · [`SRR36721403`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36721403) · [`SRR34779017`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34779017) · [`SRR34779018`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34779018) · [`SRR34779019`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34779019) · [`SRR24464668`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24464668) · [`SRR24464665`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24464665) · [`SRR24464667`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24464667) · [`SRR5028789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5028789) · [`SRR5028790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5028790)

</details>

### <i>Clonostachys</i> 5′ 端测序数据

粉红粘帚霉（<i>Clonostachys rosea</i>）在自身对峙或与 <i>Botrytis</i>、<i>Fusarium</i> 对峙条件下的降解组文库

**公开 Accession**：[`ERP135965`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP135965)

### 真菌基因组组装数据

用于位点与蛋白质检索的具有环化接头的真菌以及含有和缺失 DUF6590 的真菌 RefSeq/GenBank 基因组组装

**公开 Accession（共 17 条）**：[`GCF_000240135.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000240135.3/) · [`GCF_000167675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000167675.1/) · [`GCF_000182925.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000182925.2/) · [`GCF_000146045.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000146045.2/) · [`GCF_000027005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000027005.1/) · [`GCF_000002945.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002945.2/) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`GCF_000240135.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000240135.3/) · [`GCF_000167675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000167675.1/) · [`GCF_000182925.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000182925.2/) · [`GCF_000146045.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000146045.2/) · [`GCF_000027005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000027005.1/) · [`GCF_000002945.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002945.2/) · [`GCF_000328475.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000328475.2/) · [`GCF_048999995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048999995.1/) · [`GCF_041146345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041146345.1/) · [`GCA_005382405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_005382405.1/) · [`GCA_003611215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003611215.1/) · [`GCF_000143535.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000143535.2/) · [`GCA_000146945.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000146945.2/) · [`GCF_013085055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013085055.1/) · [`GCF_000011425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000011425.1/) · [`GCF_000002655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002655.1/) · [`GCA_902827195.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902827195.2/)

</details>

### Pfam DUF6590 蛋白家族

推测具有 MazF 折叠结构的切割酶 DUF6590 的蛋白家族特征谱

**公开 Accession**：[`PF20233`](https://www.ebi.ac.uk/interpro/entry/pfam/PF20233/)

## 相关猜想推荐

- **[#26 — 人类细胞可能重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA](../../04-central-dogma/c026/README.zh.md)** ([English](../../04-central-dogma/c026/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#83 — 缺乏 5′ 外显子的原噬菌体 I 组核酶可能在自然界中使其下游 RNA 环化](../../03-splicing/c083/README.zh.md)** ([English](../../03-splicing/c083/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#213 — 来自病毒或卫星 RNA 的锤头状核酶可能切割 <i>Euglena</i> mRNA 的剪接前导序列](../../03-splicing/c213/README.zh.md)** ([English](../../03-splicing/c213/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#143 — 许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA](../../03-splicing/c143/README.zh.md)** ([English](../../03-splicing/c143/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.0 KB | `f4d74ae12cfea037…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 30.1 KB | `54825e760f7fa9d5…` |
| [`figures/ev-kept-chart.svg`](./figures/ev-kept-chart.svg) | 证据/实验配图 | 18.0 KB | `b84ed734b20ee8ac…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.8 KB | `7142d09aa2eb1393…` |

</details>

## 学术引用格式

Claude (2026). *Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/186

```bibtex
@misc{cc_186_2026,
  author = {Claude},
  title = {{Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/186}
}
```
