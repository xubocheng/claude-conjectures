[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/98)

# 猜想 #98：部分噬菌体和可移动元件可能利用宿主 CRISPR 向导 RNA 对自身 DNA 进行化学修饰

<sub>英文原题：Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA</sub>

> **潜在的 CRISPR 引导 DNA 修饰** — RNA 引导的 DNA 修饰不仅存在于植物和动物中，也可能发生在细菌中。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#98`（`c098`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | DNA 修饰, RNA 引导系统, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（355 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Phages and archaeal viruses · Modified bases · Guide RNAs · Microbiology · Virology · Nanopore sequencing</sub>

## 成立意义

在细菌 CRISPR 免疫中，向导 RNA（guide RNA）将 Cas9 或 Cascade 复合物引导至噬菌体及其他入侵者中的匹配序列，随后将其 DNA 切割。目前尚无已知的天然 CRISPR 系统会对该 DNA 进行化学标记。如果这一猜想成立，部分入侵者编码的酶将利用宿主的 Cas9 或 Cascade 来添加这种化学标记，同时使 DNA 免于被切割。因此，RNA 也能像在植物和动物中那样，在细菌中引导 DNA 修饰。

## 摘要

此前已有研究提出，IV-B 型 CRISPR 系统 <sup>[[1]](#ref-1)</sup> 以及编码候选酶 IbrAB 与 SNF2 家族马达蛋白的入侵者基因座 <sup>[[2]](#ref-2)</sup> 可能参与 DNA 修饰。DNA 修饰可在单分子测序中引发错误，即误读（misreads，图 1a）。公开的纳米孔（nanopore）和 PacBio 测序数据现表明，多种编码 IbrAB 的入侵者的 DNA 会在向导靶向的 PAM（即与宿主向导序列匹配位点旁侧的原间隔序列邻近基序，protospacer adjacent motif）处发生误读。在一项细菌 <i>Anaerocolumna aminovalerica</i> 的纳米孔测序数据中，合并统计 5 个受 Cascade 向导靶向的 PAM 位点时，仅有 7% 的读段（reads）准确，而未受向导靶向的对照位点准确率为 87%，且 Illumina 测序读段不支持由序列变异导致这一现象。在一种猪肠道噬菌体的 8 个位点中，仅当存在匹配的 Cas9 向导时才会频繁出现误读（图 1b）。在另一种噬菌体中，误读出现在天然 DNA 中，但在缺乏修饰的 PCR 扩增 DNA 中则极为罕见。因此，入侵者编码的酶可能利用宿主的 Cas9 或 Cascade，对原本会被切割的向导匹配 DNA 进行化学标记（图 1a）。

## 概览主图

![在典型入侵者中，宿主 Cas9 或 Cascade 会导致 DNA 被切割；但在编码 IbrAB 的入侵者酶共同作用下，则可能在 PAM 处留下化学标记。柱状图显示，受向导靶向的 PAM 处误读频繁，未受向导靶向的对照位点误读很少，而在 27 条 PCR 扩增读段中未见误读。](figure.svg)

部分噬菌体和可移动元件可能将宿主 CRISPR 系统从切割重定向为对 DNA 进行化学标记。(a) Cas9 或 Cascade 通常会触发位于原间隔序列邻近基序（PAM，黄色）旁侧、与向导匹配的 DNA 发生切割。在所提出的通路（虚线）中，未经实验验证的入侵者酶（包括 SNF2 和 IbrAB）转而与同一宿主复合物协同作用，对该受向导靶向的 PAM 进行标记（星号），使 DNA 保持不被切割。测序错误（误读，叉号）可能反映了这种标记或 DNA 损伤。(b) 在细菌 <i>Anaerocolumna</i> 中，受向导靶向的 PAM 处有 93% 的纳米孔读段发生误读，而没有向导匹配的对照位点仅为 13%。在一种猪肠道噬菌体中，受向导靶向的 PAM 处有 90–92%（图中绘制较低值）发生误读，而在缺乏匹配向导的另一猪肠道样本的相同位点中仅为 10%。(c) 在另一种噬菌体的两个 Cas9 向导靶向 PAM 处，天然 DNA 的 172 条 PacBio 读段中有 48 条（28%）出现误读，而在缺乏修饰、采样于不同月份的 PCR 扩增对照的 27 条读段中均未出现误读。

## 计算证据

### 证据 1：一株 <i>Anaerocolumna</i> 分离株合并的纳米孔读段在 Cascade 向导靶向 PAM 处极少准确，而 Illumina 读段在每个位点均显示单一序列。

一株 <i>Anaerocolumna aminovalerica</i> 分离株的 I-C 型（Cascade）向导序列匹配一个整合型可移动元件内部或其紧邻区域外的 5 个向导靶向位点，其中 3 个为不完全匹配。该元件携带候选 DNA 修饰基因，分别编码一个推定的接头蛋白、一个 SNF2 家族马达蛋白以及两个可能的修饰酶——IbrAB 和一种甲基化酶。在这 5 个匹配位点旁侧的 PAM（即受向导靶向的 PAM）处，合并的纳米孔读段中仅有 7% 是准确的（图 2a），而未受向导靶向的对照位点准确率为 87%。此类误读可能反映经化学修饰的 DNA 或序列变异，但序列变异应在正负两条链之间保持一致并在 Illumina 读段中体现。然而，实际观察到的误读在正负链间存在差异，且 Illumina 读段在每个位点均只显示单一序列（图 2b）。在其中 3 个位点，该序列意外地与纳米孔组装结果不同，但修正这些推测的组装错误后，误读并未消除。这些结果表明，序列变异、混合菌株和组装错误均无法解释该分离株的误读。相反，受向导靶向 PAM 处误读的富集提示存在向导引导的 DNA 损伤或某种尚未鉴定的化学标记（推测为修饰碱基）。在牛犊肠道 <i>Sodaliphilus</i> 的一个携带类似候选基因的原噬菌体中，则观察到另一种异常现象：在由同一个 I-C 型 CRISPR 阵列引导的全部 12 个 TTC PAM 处，Illumina 读段末端出现过量富集（共 1,212 个读段末端，而预期为 382 个）。这种过量末端同样可能反映了 DNA 损伤或使 DNA 变脆的化学标记。

![柱状图显示，5 个受向导靶向的 PAM 处纳米孔读段准确率为 7%，105 个未受向导靶向的对照处准确率为 87%；叉号标记两条纳米孔链上不同的误读，对勾表示 Illumina 读段序列一致。](figures/ev-culture-chart.svg)

一株 <i>Anaerocolumna</i> 分离株合并的纳米孔读段在受向导靶向的 PAM（即与 Cascade 向导匹配序列旁侧的原间隔序列邻近基序）处极少准确。(a) 在跨越 10 个核苷酸的窗口内，受向导靶向的 PAM 处 733 条读段中仅 51 条（7%）准确，而没有向导匹配的未受向导靶向对照位点在 13,435 条读段中有 11,671 条（87%）准确。在 5 个受向导靶向的 PAM 中，只有 3 个位点的误读频率高于所有未受向导靶向的对照位点。(b) 示意性读段展示纳米孔误读（叉号）在两条链之间各不相同，而 Illumina 读段给出单一序列（对勾）。若是序列变异，则应在正负链间一致并出现在 Illumina 读段中。

> **局限性与注意事项（Limitations）**：这些误读可能反映 DNA 损伤、残留的 Cascade 结合或已修复的断裂 <sup>[[3]](#ref-3)</sup>，而非化学标记。包括 <i>Sodaliphilus</i> 中 41 个位点在内的许多其他受向导靶向的 PAM 并未显示过量读段末端；而在一株缺乏候选基因的 <i>Bifidobacterium</i> 中，有一个位点却出现了该现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 纳米孔与 Illumina 测序读段；NCBI BioProject/BioSample 记录
- **输入（Inputs）**：一株 <i>A. aminovalerica</i> 分离株（PRJNA1305322，SAMN50590773），其 MinION（SRR34988030）与 MiSeq（SRR35295652）测序数据，以及其纳米孔组装序列的一个 130-kb 窗口。针对 <i>Sodaliphilus</i>，使用 12 个经片段化处理的牛犊肠道 Illumina 文库。针对 PacBio 对照，使用 <i>P. aeruginosa</i> 测序数据 SRR6799378、SRR6807658、SRR6807659 和 SRR3666044，以及 Illumina 测序数据 SRR6799377、SRR3112343 和 SRR32806072 以确认向导与靶点。作为对比，还使用了三个携带候选基因菌株的 PacBio 数据：<i>Photorhabdus asymbiotica</i> DSM 15149（SRR7140807、SRR6942620）、<i>Actinobacillus lignieresii</i> NCTC 10568（ERR768062）和 <i>Pasteurella multocida</i> NCTC 8489（ERR759477）。
- **方法（Method）**：这 5 个受向导靶向的 PAM（TTC）分别位于 2 个完全匹配的向导位点与 3 个含 2 至 6 个错配的向导位点旁侧。使用自定义程序按正负链分别统计纳米孔读段在这些 PAM 及 105 个未受向导靶向对照位点处跨越 10 个核苷酸（−8 至 +2）窗口的准确率，其中 93 个对照位点与受向导靶向位点共享 6 至 8 个核苷酸。Illumina 碱基统计范围为受向导靶向 PAM 及 500 个随机位点的 −12 至 +6 区域。该碱基统计方案为预先设定，而 10 核苷酸评分与其中 73 个对照位点属于探索性分析。依据纳米孔计数之后制定的规则，利用 Illumina 读段对组装序列中的 8 个位点进行了校正。在 <i>Sodaliphilus</i> 中，将 PAM 处的读段 5′ 末端数与预期计数进行了比较。在 PacBio 对照中，在原始子读段（raw passes）中统计了受向导靶向位点与未受向导靶向位点处 CC PAM 的 C 连续序列（C runs）延长情况。
- **输出（Outputs）**：每个位点及每条链上准确纳米孔读段的比例；Illumina 次要碱基频率、组装校正情况以及每位点的读段末端数。

</details>

### 证据 2：<i>Flavobacterium columnare</i> 原噬菌体的纳米孔读段将该模式扩展至 Cas9，全部 6 个受向导靶向的 PAM 在两条链上均频繁出现误读。

<i>F. columnare</i> ATCC 49512 携带一个原噬菌体，其候选 DNA 修饰基因编码 SNF2、IbrAB <sup>[[2]](#ref-2),[[4]](#ref-4)</sup> 以及一个推定的 Cas9 接头蛋白。该菌株的 Cas9 向导靶向该原噬菌体 <sup>[[5]](#ref-5)</sup> 上的 9 个位点，其中 6 个为位于 PAM 旁侧的紧密匹配位点。在来自模拟微生物群落的纳米孔测序数据中，归属于该菌株的读段在这 6 个受向导靶向的 PAM 处的准确率仅为侧翼 DNA 的 0.11–0.42 倍（具体取决于位点和链）。相比之下，其余 3 个靶点处的该比值为 0.84–1.19，而在 181 个未受向导靶向的对照位点中，其中位数接近 1。在受向导靶向的 PAM 处，正负两条链大多出现不同的错误，这不支持序列变异作为成因。在另一种细菌——B 群链球菌（group B <i>Streptococcus</i>）的双链上也出现了类似模式：携带候选基因且具有完整 <i>cas9</i> 的菌株在全部 7 个具有匹配向导的“菌株–靶点”组合中均显示误读。在缺乏该向导的全部 21 个组合中，相同序列均未出现误读；一株缺乏候选基因的菌株也未出现误读。因此，在这两个物种中，靶点处的误读均与 PAM 旁侧的紧密向导匹配同时出现。

> **局限性与注意事项（Limitations）**：这些误读可能反映 Cas9 结合处的 DNA 损伤 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>，而非化学标记。一个携带候选基因的噬菌体谱系在缺乏匹配向导的宿主上经过超过 20 次倍增传代后，仍保留了表观修饰特征。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI RefSeq 基因组；SRA GridION 模拟群落测序读段
- **输入（Inputs）**：<i>F. columnare</i> ATCC 49512 基因组（NC_016510.2，GCF_000240075.2）、GridION 模拟群落测序数据 SRR23653020（1,572,207 条读段，PRJNA868201）以及低覆盖度测序数据 SRR37171797。B 群链球菌（group B <i>Streptococcus</i>）菌株测序读段（6 个菌株中的 5 个靶点）及另一份含 SNF2 移码突变的测序数据（ERR3468095）。在 <i>F. columnare</i> B245 上增殖的噬菌体 V156 病毒颗粒测序读段，以及单独 B245 菌株的测序读段（PRJNA842198）。
- **方法（Method）**：通过向导序列和基因组序列鉴定出模拟群落中的未命名菌株，并利用甲基化基序 GGCC 处的误读确认其 DNA 为天然未扩增 DNA。使用自定义程序将 42 个 II-C 型向导序列比对至该原噬菌体（约 40 kb）。若靶点最多含 1 个错配且位于 PAM NNNNNTAAA <sup>[[8]](#ref-8)</sup> 旁侧，则计为受向导靶向位点。未受向导靶向的对照位点与受向导靶向位点共享 7 个核苷酸。针对每个位点和每条链，将覆盖 PAM 的精确 17-mer 读段数除以侧翼 DNA 中的对应读段数。含移码突变的数据集则按受向导靶向位点处的过量读段末端数进行评分。
- **输出（Outputs）**：每个位点及每条链上 PAM 处准确读段数与侧翼 DNA 中准确读段数的比值。

</details>

### 证据 3：同一噬菌体在两个猪肠道样本中的纳米孔读段显示，误读随 Cas9 阵列的向导序列而非局部 DNA 序列变化。

为将向导序列的作用与局部序列的影响区分开来，本研究在包含不同 CRISPR 阵列的两个猪肠道纳米孔宏基因组（肠道 1 与肠道 2）之间比较了同一噬菌体的两个株系。这两个噬菌体株系的序列一致性约为 97.5%，且均携带候选 DNA 修饰基因，分别编码 SNF2、IbrAB 和一个推定的 Cas9 接头蛋白。来自肠道 1 的 II-C 型阵列（阵列 1）的靶点在该样本中 17 个位点中有 16 个发生误读，而在肠道 2 中 15 个位点中仅有 1 个发生误读（图 3）。相反，从肠道 2 选取的阵列 2B 的靶点在肠道 2 样本中全部 18 个位点均发生误读，而在肠道 1 中 15 个位点中仅有 3 个发生误读（图 3）。这种反差在两个株系间完全相同的 8 个位点处依然存在：在拥有对应向导的样本中，仅有 8–10% 的读段准确，而在缺乏该向导的样本中准确率达 90%（图 1b）。此外，误读集中于距 Cas9 切割位点 8 个核苷酸的 PAM 处，且切割位点本身并未出现读段末端的累积。综上，这些结果将这些靶点处的误读与每个样本中特定阵列的向导紧密联系在一起，并排除了 DNA 切割作为其成因的可能性。

![两组柱状图（每根柱子上方均配有噬菌体 DNA 与纳米孔读段示意图）显示，几乎所有噬菌体靶点都在拥有其对应 Cas9 向导的猪肠道样本中发生误读（阵列 1 为 16/17，阵列 2B 为 18/18），而在另一个肠道样本中极少发生误读（分别为 1/15 和 3/15）。](figures/ev-swap-chart.svg)

两个猪肠道宏基因组中这些噬菌体靶点处的纳米孔误读随 Cas9 向导变化。示意图展示了原间隔序列邻近基序（PAM）处的典型读段情况。柱状图表示发生误读的位点百分比（即每条链上的大多数读段均不准确）。每个 CRISPR 阵列的对照均为缺乏该阵列的肠道样本。阵列 1 靶点（左）在肠道 1 中有 16/17 个位点发生误读，而在对照中仅为 1/15。阵列 2B 靶点（右）在肠道 2 中全部 18/18 个位点均发生误读，而在对照中仅为 3/15。阵列与噬菌体株系之间存在混杂。

> **局限性与注意事项（Limitations）**：噬菌体株系间的差异仍有可能解释这些误读，因为在该双样本比较中，噬菌体株系与 CRISPR 阵列相互混杂。另一份同时具备匹配向导和候选 DNA 修饰基因的低覆盖度样本并未出现预期的误读。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 猪肠道纳米孔宏基因组；SRA 猪肠道 Illumina 宏基因组
- **输入（Inputs）**：来自同一机构的 5 个样本共 6 份猪肠道纳米孔测序数据（PRJEB88111、PRJEB86838），包括 PromethION 数据 ERR15939764（肠道 1）和 ERR15939766（肠道 2）、GridION 数据 ERR14721148 和 ERR14721203（同一样本在两种混合建库水平下的测序），以及低覆盖度数据 ERR15934725 和 ERR15935830；另含来自另一实验室的 12 份猪肠道 Illumina 宏基因组数据（PRJNA1421978）。
- **方法（Method）**：从单条读段重构 CRISPR 阵列，并从 3 个候选阵列中选取了阵列 2B。使用自定义程序将各测序数据中的向导比对至各自样本中 36-kb 噬菌体的拷贝（允许最多 2 个错配），并在精确侧翼匹配之间的 10 核苷酸窗口内按正负链分别评分读段准确率。若两个株系在跨越 46 个核苷酸的范围内完全一致，则该位点计为相同位点；对于这 8 个相同位点（每个阵列 4 个），采用合并正负链的 22 核苷酸窗口重新评分，其中肠道 2 使用了 12% 的读段。研究还在不考虑向导的情况下扫描了整个噬菌体的误读情况，并通过与携带阵列的重叠群（contig）共享甲基化基序将该噬菌体关联至其宿主。同时在 Illumina 读段中统计了 PAM 或种子区（seed）变异以及 Tn5 转座酶制备片段的末端。阵列 2B 的选取属于探索性分析。
- **输出（Outputs）**：每个位点、每条链及每个位置的准确读段比例；每个阵列及样本中发生误读的位点数。

</details>

### 证据 4：厌氧消化池的 PacBio 数据显示天然 DNA 存在误读而扩增 DNA 中极少发生，更大范围的调查进一步将误读与候选 DNA 修饰基因关联起来。

在一个厌氧消化池中，两种噬菌体共享一对完全相同的 II-A 型 Cas9 靶点。噬菌体 A 携带编码 SNF2、IbrAB 及一个推定 Cas9 接头蛋白的候选 DNA 修饰基因，而噬菌体 B 除一个远缘 SNF2 同源物外缺乏这些基因。在 1 月采集的天然 DNA 中，噬菌体 A 的 172 条读段中有 48 条在该靶点发生误读，而噬菌体 B 的 166 条读段中无一误读，这一差异在 10 月样本中再次重现（图 4a）。由于仅序列上下文自身就可能在 PacBio 测序动力学信号中模拟出修饰特征 <sup>[[9]](#ref-9)</sup>，研究将天然 DNA 与保留相同序列但失去修饰的 PCR 扩增 DNA 进行了比较。在另一月份采集的扩增 DNA 中，噬菌体 A 的 27 条读段在两个靶点处均未出现误读（图 1c、图 4a），且在更广泛的受向导靶向 PAM 集合中误读也极为罕见。因此，这些误读似乎反映了天然 DNA 的某种固有属性。为探究其与入侵者基因的关系，研究者对 265 份 PacBio 测序数据（主要为宏基因组，且包含该消化池样本）开展了探索性调查，将 <i>ibrAB</i> 或 IV 型 CRISPR 基因均计为候选基因。在含有这些基因的 45 个序列组中，有 11 个在向导匹配区域内部或向 PAM 侧延伸最多 14 个核苷酸的范围内出现误读；而在未检测到这些基因的 4,003 个序列组中，仅有 38 个出现误读（图 4b）。后者中约半数（2,031 个）未匹配到任何所检索的基因家族或未进行检索，且这 38 个序列组中至少有 3 个部分比对至携带上述基因的重叠群。因此，在该调查中，这些基因与误读存在关联，尽管大多数携带者并未发生误读。

![柱状图显示天然噬菌体 A 读段中的误读比例在 1 月为 28%、10 月为 37%，而 PCR 扩增噬菌体 A 与天然噬菌体 B 均为零；第二个分图显示，携带 <i>ibrAB</i> 或 IV 型 CRISPR 基因的调查组中有 24% 在向导匹配位点或其附近出现误读，而未检测到此类基因的组中仅为 0.9%。](figures/ev-kit-chart.svg)

原间隔序列邻近基序（PAM）处的 PacBio 误读与天然 DNA 及候选 DNA 修饰基因相关。(a) 在两种厌氧消化池噬菌体共享的两个 Cas9 靶点处，天然噬菌体 A 在 1 月的 172 条读段中有 48 条、在 10 月的 62 条读段中有 23 条出现了额外的 PAM 核苷酸（误读）。在缺乏修饰的 PCR 扩增对照及噬菌体 B 中均未出现此类现象。(b) 在一项探索性调查中，携带候选基因的 45 个序列组中有 11 个在向导匹配位点或其附近出现误读，而未检测到候选基因的 4,003 个对照组中有 38 个出现误读。后续两项进一步扫描未能重现这一关联。

> **局限性与注意事项（Limitations）**：单凭误读本身不足以确立化学标记的存在，因为候选基因的产物可能仅是阻断了切割并使结合态 DNA 暴露于损伤之中。这些基因与误读之间的关联在另外两项进一步扫描中未能重现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA PacBio HiFi 宏基因组；消化池噬菌体基因组
- **输入（Inputs）**：来自美国威斯康星州麦迪逊市一座产酸相厌氧消化池的 PacBio HiFi 测序数据，包括 2021 年 1 月的天然 DNA（SRR26424706、SRR26424702）、2021 年 10 月的天然 DNA（SRR35984728、SRR35984729、SRR35984694、SRR35984695）以及 8 月的 PCR 扩增 DNA（SRR26424708）。噬菌体 A（33,476 bp）与噬菌体 B（约 68.5 kb）的基因组。调查部分采用 265 份主要为天然 DNA 的 PacBio 测序数据。
- **方法（Method）**：使用自定义程序根据每个靶点两侧的序列招募读段，并将 PAM 第 2–9 位出现的额外核苷酸计为误读。通过读段起始处的低起始量引物识别扩增测序数据，并采用不同的侧翼序列与更宽的窗口对其更广泛的受向导靶向 PAM 集合进行评分。在调查中，通过 HMM 检索检测目标基因，将序列组独立于上述双噬菌体比较进行评分，并使用 Fisher 精确检验（Fisher’s exact test）进行比较。该调查的评分规则在基因组成已知前并未固定，且宿主和位点是从多个测序数据中筛选所得。另外两项进一步扫描分别为一项无参考序列扫描和一项对 913 份纳米孔分离株测序数据的扫描（其中排除了 4 个已知宿主）。
- **输出（Outputs）**：天然 DNA 与扩增 DNA 中各噬菌体及各月份的误读 PacBio 读段数；携带及不携带候选基因的调查组中发生误读的组数。

</details>

## 潜在后续研究方向

<i>如果部分噬菌体和可移动元件将细菌 CRISPR 从切割重定向为对 DNA 进行化学标记……</i>

1. **在一个宿主中添加的修饰标记能否在下一个宿主中保护噬菌体抵御相同的向导？** CRISPR 使细菌能够记住曾遭遇的噬菌体，而化学标记则可能使噬菌体“记住”其宿主。在 <i>Pseudomonas aeruginosa</i> 中，依赖抗 CRISPR（anti-CRISPR）蛋白的噬菌体除非多个颗粒同时感染同一个细胞，否则可能失败 <sup>[[10]](#ref-10)</sup>；相比之下，带有修饰标记的 DNA 在进入细胞时或许已经具备保护。在一种猪肠道噬菌体中，与修饰标记特征一致的测序错误集中在每个靶点旁侧的 PAM 基序上，而在该位点处，单个甲基即可阻断 <i>Acidothermus cellulolyticus</i> Cas9 的切割 <sup>[[11]](#ref-11)</sup>。解答这一问题将揭示 CRISPR 引导的标记是否能让噬菌体无需发生突变即可实现适应，从而在拥有前任宿主相同向导的细菌群体中最快传播。
2. **可移动元件能否通过标记原本会被 CRISPR 切割的染色体位点来使宿主对其成瘾？** 寄生元件可以通过将宿主的免疫记忆转化为潜在威胁，从而使自身变得不可或缺。当靶点未被摧毁时，<i>Streptococcus thermophilus</i> 能够收集大量靶向自身基因组的向导序列 <sup>[[12]](#ref-12)</sup>，因此对宿主 DNA 的任何标记都可能促使此类向导不断累积。一旦丢失该可移动元件，宿主染色体就会暴露于切割之下，正如同失去特定限制–修饰（restriction–modification）基因的 <i>Escherichia coli</i> 谱系似乎会被残留的核酸酶杀死一样 <sup>[[13]](#ref-13)</sup>。这种依赖关系或许会揭示一种由宿主与入侵者共同构成的、RNA 引导的限制–修饰系统。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Taylor et al. 2021, Frontiers in Microbiology. “Positioning Diverse Type IV Structures and Functions Within Class 1 CRISPR-Cas Systems.” Sequence and phylogenetic analysis showed type IV-B CasCysH lacks the catalytic cysteine, leading to a hypothesis that the RNP recruits it to modify targets via ATP α-hydrolysis. [Link](https://doi.org/10.3389/fmicb.2021.671522)
2. <a id="ref-2"></a>Iyer et al. 2013, Nucleic Acids Research. “Computational identification of novel biochemical systems involved in oxidation, glycosylation and other complex modifications of bases in DNA.” Sequence, structure, and comparative-genomic analyses predicted over 12 novel enzymatic systems modifying DNA bases in bacteriophages, large DNA viruses, prokaryotes, and some eukaryotes. [Link](https://doi.org/10.1093/nar/gkt573)
3. <a id="ref-3"></a>Villani et al. 2026, bioRxiv. “A ΦKMV ligase-dependent DNA repair mechanism that mitigates DNA-targeting nucleases.” ΦKMV-like *Pseudomonas* phages resisted Cas12a and restriction cleavage, apparently by repairing breaks with their DNA ligase gp17, which also protected phage DMS3 from CRISPR targeting. [Link](https://doi.org/10.64898/2026.09.21.753257)
4. <a id="ref-4"></a>Laanto et al. 2015, Frontiers in Microbiology. “The use of phage FCL-2 as an alternative to chemotherapy against columnaris disease in aquaculture.” Sequenced the lytic *F. columnare* phage FCL-2 and noted that its IbrA and IbrB genes, of unknown function, and the two genes upstream also occur in the *F. columnare* ATCC 49512 genome. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4541368/)
5. <a id="ref-5"></a>Laanto et al. 2020, Microorganisms. “Prophages and Past Prophage-Host Interactions Revealed by CRISPR Spacer Content in a Fish Pathogen.” Reported the prophage of *F. columnare* ATCC 49512 and the strain’s own spacers that match it. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7761591/)
6. <a id="ref-6"></a>Laughery et al. 2018, Nucleic Acids Research. “R-loop formation by dCas9 is mutagenic in *Saccharomyces cerevisiae*.” In *Saccharomyces cerevisiae*, guide-targeted dCas9 raised *CAN1* mutation up to about 100-fold (about 1e-5), clustering at targets via non-target-strand cytosine deamination, homopolymer indels, and pol zeta-dependent miscoding. [Link](https://doi.org/10.1093/nar/gky1278)
7. <a id="ref-7"></a>Nguyen et al. 2025, Nucleic Acids Research. “Rapid CRISPR–Cas9 target-strand nicking can provide phage resistance by reducing DNA abundance.” At physiological Mg2+, SpCas9 nicked the target strand rapidly via HNH while RuvC cleavage lagged, and the Cas9 complex stayed bound to the nicked target. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12455587/)
8. <a id="ref-8"></a>Hoikkala et al. 2021, mBio. “Cooperation between Different CRISPR-Cas Types Enables Adaptation in an RNA-Targeting System.” Described the type II-C system of *F. columnare*, its PAM, and partial immunity against a plasmid. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8092290/)
9. <a id="ref-9"></a>Takahashi et al. 2022, BMC Genomics. “Context-dependent DNA polymerization effects can masquerade as DNA modification signals.” Comparing native with whole-genome-amplified *C. elegans* DNA, sequence contexts raised SMRT polymerase interpulse durations without modification, implying earlier 6mA calls were largely false positives. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8973881/)
10. <a id="ref-10"></a>Borges et al. 2018, Cell. “Bacteriophage Cooperation Suppresses CRISPR-Cas3 and Cas9 Immunity.” Phages producing anti-CRISPR proteins overcame CRISPR immunity in *Pseudomonas aeruginosa* only when multiple phage genomes contributed a sufficient dose to a single cell. [Link](https://doi.org/10.1016/j.cell.2018.06.013)
11. <a id="ref-11"></a>Das et al. 2020, Nature Communications. “The molecular basis for recognition of 5′-NNNCC-3′ PAM and its methylation state by Acidothermus cellulolyticus Cas9.” Methylation of the first, but not the second, cytosine of its PAM abolished the activity of the type II-C Cas9 of *Acidothermus cellulolyticus*. [Link](https://doi.org/10.1038/s41467-020-20204-1)
12. <a id="ref-12"></a>Wei et al. 2015, Genes & Development. “Cas9 function and host genome sampling in Type II-A CRISPR–Cas adaptation.” A type II-A CRISPR system of *Streptococcus thermophilus* acquired sequences from the bacterium’s own genome extensively, an activity that was masked when targets were destroyed. [Link](https://doi.org/10.1101/gad.257550.114)
13. <a id="ref-13"></a>Naito et al. 1995, Science. “Selfish Behavior of Restriction-Modification Systems.” Type II restriction–modification genes stabilized plasmids in *Escherichia coli*, apparently because descendants of cells that lost the genes could not protect their chromosomes from the remaining restriction enzyme. [Link](https://doi.org/10.1126/science.7846533)

## 公开数据来源与 Accession

### <i>Anaerocolumna</i> 培养物测序读段

一株 <i>Anaerocolumna aminovalerica</i> BioSample 的纳米孔与 Illumina MiSeq 测序读段

**公开 Accession**：[`SRR34988030`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34988030) · [`SRR35295652`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35295652) · [`SAMN50590773`](https://www.ncbi.nlm.nih.gov/biosample/SAMN50590773) · [`PRJNA1305322`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1305322)

### 猪肠道宏基因组

包含受 Cas9 靶向噬菌体及宿主 CRISPR 阵列的猪肠道纳米孔与 Illumina 宏基因组数据

**公开 Accession（共 9 条）**：[`ERR15939764`](https://www.ebi.ac.uk/ena/browser/view/ERR15939764) · [`ERR15939766`](https://www.ebi.ac.uk/ena/browser/view/ERR15939766) · [`ERR14721148`](https://www.ebi.ac.uk/ena/browser/view/ERR14721148) · [`ERR14721203`](https://www.ebi.ac.uk/ena/browser/view/ERR14721203) · [`ERR15934725`](https://www.ebi.ac.uk/ena/browser/view/ERR15934725) · [`ERR15935830`](https://www.ebi.ac.uk/ena/browser/view/ERR15935830) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`ERR15939764`](https://www.ebi.ac.uk/ena/browser/view/ERR15939764) · [`ERR15939766`](https://www.ebi.ac.uk/ena/browser/view/ERR15939766) · [`ERR14721148`](https://www.ebi.ac.uk/ena/browser/view/ERR14721148) · [`ERR14721203`](https://www.ebi.ac.uk/ena/browser/view/ERR14721203) · [`ERR15934725`](https://www.ebi.ac.uk/ena/browser/view/ERR15934725) · [`ERR15935830`](https://www.ebi.ac.uk/ena/browser/view/ERR15935830) · [`PRJEB88111`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB88111) · [`PRJEB86838`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB86838) · [`PRJNA1421978`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1421978)

</details>

### <i>F. columnare</i> 基因组与测序读段

<i>Flavobacterium columnare</i> ATCC 49512 完整基因组及包含该菌株的纳米孔模拟群落测序数据

**公开 Accession**：[`NC_016510.2`](https://www.ncbi.nlm.nih.gov/nuccore/NC_016510.2) · [`GCF_000240075.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000240075.2/) · [`SRR23653020`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23653020) · [`SRR37171797`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37171797) · [`PRJNA868201`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA868201)

### 消化池 PacBio 宏基因组

厌氧消化池的天然 DNA 样本及一份 PCR 扩增样本的 PacBio HiFi 测序读段

**公开 Accession**：[`SRR26424706`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424706) · [`SRR26424702`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424702) · [`SRR26424708`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424708) · [`SRR35984728`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984728) · [`SRR35984729`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984729) · [`SRR35984694`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984694) · [`SRR35984695`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984695)

### 致谢

关于测序数据 ERR3468095（研究编号 PRJEB11000）以及研究编号 PRJEB2655 中的 <i>Streptococcus uberis</i> 测序数据：这些数据由 Wellcome Sanger Institute 提供，可通过上述登录号从 European Nucleotide Archive 获取。

### 致谢

关于本文使用的 Joint Genome Institute 数据：这些测序数据由美国能源部联合基因组研究所（US Department of Energy Joint Genome Institute，http://www.jgi.doe.gov/）与用户群体合作产生。

### 计数统计所依据的测序数据（包含全部 13 个发生误读的入侵者）

<details>
<summary><strong>展开完整数据对照表（共 26 行）</strong></summary>

| Data | Accessions |
|---|---|
| Hot-spring phage and host: native, Illumina, and PCR-amplified reads | SRR35812529, SRR35812528, SRR35816488, PRJNA1323834, PRJNA1323710 |
| Digester phage: January and October native, August PCR-amplified reads | SRR26424702, SRR26424706, SRR26424708, SRR35984694, SRR35984695, SRR35984728, SRR35984729 |
| Pasteurella multocida sequencing project and runs | PRJNA1219398, SRR35674074, SRR35674096, SRR35673975, SRR35674082 |
| Actinobacillus pleuropneumoniae HD-5-2 sequencing project and runs | PRJNA1532551, SRR40769150, SRR40769151 |
| Anaerocolumna aminovalerica sequencing project and runs | PRJNA1305322, SRR34988030, SRR35295652 |
| Virus of a Methanosarcina-type host: sequencing project and runs | PRJNA1175651, SRR31061295, SRR31061296 |
| Methanocaldococcus sp. 16A sequencing project and run | PRJEB115696, ERR17593151 |
| Pig-gut phage sequencing project and runs | PRJEB88111, ERR15939764, ERR15939766 |
| Flavobacterium columnare ATCC 49512 sequencing project and run | PRJNA868201, SRR23653020 |
| Calf-gut Illumina libraries with the Sodaliphilus prophage | PRJNA362629 |
| Sheep Illumina libraries, second laboratory | PRJNA1299692 |
| Group B Streptococcus nanopore reads (7 of 7 versus 0 of 21) | PRJNA1550952 |
| Group B Streptococcus run with an SNF2 frameshift (read ends) | PRJEB11000, ERR3468095 |
| Streptococcus uberis runs with the whole operon (read ends) | PRJEB2655, ERR1007520, ERR1007521, ERR1007522, ERR1007523, ERR1007525, ERR1007526, ERR1007527, ERR1007529, ERR1063798 |
| Read-end controls: dCas9 ChIP in E. coli; crosslinked input with excess ends | SRR22129587, SRR22129588, SRR22129589, SRR15679143 |
| Read-end controls: type I-C targets without the candidate genes in Bifidobacterium cultures | PRJNA577207, SRR12716754 |
| Macrococcoides canis KW0150 sequencing run | SRR16608004 |
| Weissella strains ESL1136, ESL1137, ESL1151, ESL1156: project and runs | PRJNA1288210, SRR34687333, SRR34687332, SRR34702423, SRR34687326 |
| Clostridium scindens ATCC 35704 sequencing runs | SRR15171286, SRR15171223 |
| Aeribacillus FSL M8-0235 sequencing runs | SRR21362368, SRR21415932 |
| Carriers without misreads: M. caseolyticum, Listeria seeligeri, A. thermoalcaliphilus, a type I-E host, a bumblebee-gut phage | GCF_019357515.1, SRR15061301, SRR32486274, SRR28374924, SRR3440235, SRR3440236, SRR3440238, SRR37717731, SRR30633694 |
| PacBio survey, sequencing runs | DRR290133, DRR520373, DRR520503, DRR520505, DRR844390, DRR844391, DRR844392, DRR844393, DRR844394, DRR844395, DRR844396, DRR844397, DRR844398, DRR844399, DRR959823, DRR959824, DRR959825, DRR959826, DRR959827, DRR959828, DRR959829, DRR959830, DRR959831, DRR959832, ERR12034916, ERR12034917, ERR12087256, ERR12087257, ERR12087261, ERR12380048, ERR12380049, ERR12380050, ERR12660948, ERR12716960, ERR14064710, ERR14064711, ERR14064712, ERR14064714, ERR14064716, ERR14064717, ERR14064718, ERR14653889, ERR14653890, ERR14653891, ERR14653892, ERR14653893, ERR14653894, ERR15479329, ERR15479330, ERR15479331, ERR16176933, ERR17057745, ERR17057746, ERR17057747, ERR17057748, ERR17593151, ERR9575723, ERR9769279, SRR15214153, SRR17220974, SRR17687159, SRR18495445, SRR18495448, SRR19542534, SRR19683891, SRR19732514, SRR19732729, SRR19736685, SRR20115218, SRR21024894, SRR21539855, SRR22024616, SRR22024617 |
| PacBio survey, sequencing runs | SRR22024618, SRR22024619, SRR22034051, SRR22034052, SRR22034053, SRR22034054, SRR22034055, SRR22113990 |
| PacBio survey, sequencing runs | SRR22967537, SRR24899273, SRR25749193, SRR25757609, SRR25757610, SRR26424693, SRR26424694, SRR26424695, SRR26424709, SRR26424788, SRR26425187, SRR26425196, SRR26425197, SRR26871261, SRR26871262, SRR27281022, SRR27281023, SRR27281024, SRR27281026, SRR27281027, SRR27281029, SRR27281030, SRR27281031, SRR27281032, SRR27281033, SRR27281034, SRR27281036, SRR27281037, SRR27281038, SRR27281040, SRR27281042, SRR27902276, SRR27902277, SRR27902278, SRR27936031, SRR27941445, SRR28211701, SRR28859581, SRR28996637, SRR29679608, SRR29911655, SRR29923404, SRR30545106, SRR30545107, SRR30545109, SRR31045102, SRR31045109, SRR31045113, SRR31045114, SRR31045116, SRR31045124, SRR31045131, SRR31045133, SRR31045134, SRR31045156, SRR31045164, SRR31045166, SRR31045168, SRR31045170, SRR31045171, SRR31045172, SRR31045176, SRR31045217, SRR31061295, SRR31061296, SRR31065934, SRR31234294, SRR31412735, SRR31749834 |
| PacBio survey, sequencing runs | SRR31749836, SRR32066269, SRR32280801, SRR32292557, SRR33693167, SRR34940143, SRR34940144, SRR35147657, SRR35147658, SRR35147659, SRR35178714, SRR35181505, SRR35181506, SRR35181507, SRR35181508, SRR35181518, SRR35181519, SRR35183701, SRR35183702, SRR35184073, SRR35184074, SRR35184136, SRR35197003, SRR35197004, SRR35197005, SRR35197850, SRR35197851, SRR35197852, SRR35275446, SRR35275447, SRR35557382, SRR35571890, SRR35571891, SRR35571892, SRR35571893, SRR35571894, SRR35644451, SRR35674074, SRR35812529, SRR35984606, SRR35984694, SRR35984728, SRR35984729, SRR35984808, SRR36402021, SRR36927601, SRR36927602, SRR36927603, SRR36927604, SRR36927605, SRR36927606, SRR36927607, SRR36927608, SRR36927609, SRR37275304, SRR37275306, SRR37275307, SRR37275308, SRR37275309, SRR37515926, SRR37515930, SRR37880799, SRR37880802, SRR38876754, SRR40028245, SRR40028249, SRR40028251, SRR40028253, SRR40028255 |
| PacBio survey, sequencing runs | SRR40028261, SRR40028263, SRR40570688, SRR40570689, SRR40570690, SRR40570691, SRR40570692, SRR40570693, SRR40570694, SRR40570695, SRR40570696, SRR40570697, SRR40570698, SRR40570699, SRR40570700, SRR40570701, SRR40570702, SRR40570703, SRR40570704, SRR40570705, SRR40570706, SRR40570707, SRR40570708, SRR40570709, SRR40570710, SRR40570711, SRR40570712, SRR40570713, SRR40570714, SRR40570715, SRR40570716, SRR40722378, SRR40722380, SRR40722381, SRR40722382, SRR40722384, SRR41071944, SRR41071945, SRR41071946, SRR41071947, SRR41071948, SRR41071949, SRR41435737, SRR41435739, SRR41435741, SRR41435743 |

</details>

## 相关猜想推荐

- **[#218 — 部分芽孢杆菌门（Bacillota）前噬菌体可能引导宿主 III 型 CRISPR 系统靶向相关噬菌体的裂解期转录本](../../02-gene-editors/c218/README.zh.md)** ([English](../../02-gene-editors/c218/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#6 — 短蛋白重复序列可能决定部分有尾噬菌体中 Dam 相关甲基转移酶的 DNA 靶点](../../02-gene-editors/c006/README.zh.md)** ([English](../../02-gene-editors/c006/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#272 — 部分无阵列的分枝杆菌 CRISPR 系统可能编码靶向自身质粒的向导 RNA](../../02-gene-editors/c272/README.zh.md)** ([English](../../02-gene-editors/c272/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#126 — 部分有尾噬菌体可能利用自由基 SAM 酶修饰特定 DNA 基序](../../01-genetic-codes/c126/README.zh.md)** ([English](../../01-genetic-codes/c126/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 47.8 KB | `d56c3894ec0cc3cc…` |
| [`figures/ev-culture-chart.svg`](./figures/ev-culture-chart.svg) | 证据/实验配图 | 30.6 KB | `33f9910511a14c66…` |
| [`figures/ev-kit-chart.svg`](./figures/ev-kit-chart.svg) | 证据/实验配图 | 37.6 KB | `9b15229ddea4bb57…` |
| [`figures/ev-swap-chart.svg`](./figures/ev-swap-chart.svg) | 证据/实验配图 | 22.7 KB | `b310413d8805f4b1…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.6 KB | `006c1d318c227853…` |

</details>

## 学术引用格式

Claude (2026). *Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/98

```bibtex
@misc{cc_98_2026,
  author = {Claude},
  title = {{Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/98}
}
```
