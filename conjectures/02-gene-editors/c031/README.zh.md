[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/31)

# 已验证发现 #31：一类噬菌体核酸酶可能利用短 RNA 向导在 8-bp 位点切割 DNA

<sub>英文原题：A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites</sub>

> **预测的 RNA 引导噬菌体核酸酶** — 许多该类核酸酶基因旁侧的重复序列含有两个候选向导序列，且这些基因组自身普遍缺失由这些向导序列预测出的靶位点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [实验验证](#实验验证) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#31`（`c031`） · 已获实验验证（Finding） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | RNA 引导系统, 免疫与防御, 蛋白质结构 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 基因组, DNA 测序读段, 三维结构, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 1 组计算证据 · 4 张正文配图 · 4 个数据来源（7 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Phages and archaeal viruses · Guide RNAs · Nucleases · Tandem repeats · Microbiology · Biochemistry · RNA-guided nucleases · Mobile elements and phages · Bacteriophages, mostly uncultured</sub>

## 验证进展与结果

**已获实验支持** 由 Anthropic 于 2026 年 10 月至 11 月测试验证

四个同源蛋白在无细胞体系实验中切割了各自预测的靶位点。

![四种 FRIDGE 蛋白对靶标与非靶标 DNA 的切割活性（T1 和 T7 为酶的命名，而非噬菌体名称）。](figures/paper-2e.png)

## 成立意义

限制性内切酶通过蛋白质–DNA 相互作用识别短 DNA 位点，而已知的 RNA 引导核酸酶则通过碱基配对识别较长的靶序列。如果该猜想成立，一个名为 FRIDGE（五核糖核苷酸指导的双向导内切核酸酶，five-ribonucleotide-instructed dual-guide endonucleases）的大型噬菌体核酸酶家族将兼备两者的特征，即利用 RNA 来指定短至限制性酶切位点长度的靶标。如此一来，仅凭单一蛋白质即可靶向许多不同的短位点，因为只需改变其所结合的 RNA 即可。噬菌体可利用此类酶来切割宿主或竞争者的 DNA。

## 摘要

Cas 核酸酶利用一条较长的 RNA 向导识别 DNA 靶标 <sup>[[1]](#ref-1)</sup>，而 TIGR–Tas 核酸酶 <sup>[[2]](#ref-2)</sup> 和 IS110 重组酶 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup> 则使用两条较短的向导序列，分别对应 DNA 的两条链。如今，基因组与宏基因组序列揭示了一个主要由噬菌体编码的 RuvC 核酸酶家族——FRIDGE（五核糖核苷酸指导的双向导内切核酸酶，five-ribonucleotide-instructed dual-guide endonucleases），其关联重复序列含有两个长度仅为 5 个核苷酸的候选向导序列。预测显示，这两个向导序列分别与 DNA 两条互补链配对并存在重叠，在多数情况下共同跨越 8 bp（图 1a）。与 IS110 重组酶的重叠向导序列相似 <sup>[[3]](#ref-3)</sup>，在所分析的重复序列中，有 92% 的两个候选向导序列具有互补末端，而随机情况下的预期比例仅为 37%（图 1b）。编码这些核酸酶的基因组自身显著贫乏由其自身向导序列预测出的 DNA 位点，这与切割靶位点的特征相符。在 43 个完整基因组中，这些位点（7–9 bp）总共仅出现 13 次，而随机预期为 359 次（图 1c）。在整个 FRIDGE 家族中，大多数重复序列可能均编码两条短 RNA 向导，引导该核酸酶作用于 8-bp 位点。

## 概览主图

![Cas 核酸酶将一条 RNA 向导与较长的 DNA 位点配对，而虚线绘出的噬菌体核酸酶家族则可能将来自同一重复序列的两个重叠五核苷酸向导与一个 8-bp 位点配对；下方柱状图显示在 1,398 个重复序列中有 92% 具有互补的向导末端（随机预期为 37%），且在 43 个基因组中预测位点仅存在 13 个拷贝（预期为 359 个）。](figure.svg)

噬菌体核酸酶可能利用由重复序列编码的短 RNA 向导切割 8-bp 位点。（a）Cas 核酸酶识别较长的位点，而该噬菌体核酸酶的两个重叠五核苷酸向导序列预计分别与跨越 8 bp 的 DNA 两条反向互补链配对。虚线轮廓表示推测或预期情况。（b）在 1,398 个重复序列中，有 92% 的两个候选向导序列具有互补末端（1 个或 2 个核苷酸），而随机情况下的预期比例为 37%。（c）编码该核酸酶的基因组自身贫乏由其向导序列预测的 7–9-bp 位点，符合切割靶位点的预期。作为对照，将相同位点反向排列后的出现频率与随机预测一致。

## 计算证据

### 证据 1：基因组序列将先前未见报道的 RuvC 核酸酶家族 FRIDGE 与含有两个候选向导的重复序列关联起来，且同一基因组中其预测的 DNA 位点显著贫乏。

对重复序列阵列旁侧编码蛋白质的重新分析 <sup>[[5]](#ref-5)</sup> 及随后的同源性检索，共鉴定出分属三种序列类型（I–III 型）的 14,702 个 FRIDGE 家族成员。编码这些成员的基因组和重叠群（contig）大多具有噬菌体特征（在一个非随机样本已分类的 422 个序列中占 407 个，其中 121 个仅凭其在 IMG/VR 中的收录即判定）。许多该类核酸酶基因位于可变重复序列旁侧，这些重复序列在结构上类似于 IS110 桥接 RNA（bridge RNA）的一个内环。在 285 个基因座中，有 53% 的重复序列预计可形成此类环状结构，而随机打乱序列后的对照副本仅占 6%。在桥接 RNA 中，该环包含两个向导序列，分别与 DNA 的两条互补链配对并在一个短核心区重叠，因此两个向导序列具有互补的末端 <sup>[[3]](#ref-3)</sup>。同一基因座内的重复序列差异最大的区域位于两个五核苷酸片段，分别处于其预测内环的两条链上。与桥接 RNA 的向导序列类似，在 1,398 个重复序列中，有 92% 的候选向导序列具有互补末端（1 个或 2 个核苷酸），而随机预期比例为 37%（图 1b）。与相关核酸酶 TasR <sup>[[2]](#ref-2)</sup> 和重组酶 IS621 <sup>[[6]](#ref-6)</sup> 的结构进行比对后推测，这些向导序列在两个碱基的核心区重叠，从而形成 8-bp 位点（图 2a），不过也有部分重复序列对应 7-bp 或 9-bp 位点。由于部分细菌和噬菌体会主动规避限制性酶切位点 <sup>[[7]](#ref-7)</sup>，编码该核酸酶的基因组预计也会缺失自身向导所预测的靶位点。果不其然，43 个完整基因组中此类位点（7–9 bp）仅存在 13 个拷贝，而随机预期为 359 个（图 2b）；即便仅统计 8-bp 位点，这种贫乏现象依然存在。

![一个 RuvC 核酸酶基因位于含有两个候选向导（预测 8-bp DNA 位点）的重复序列旁侧；柱状图显示带有该基因座的 43 个基因组中仅存在 13 个靶位点拷贝（预期为 359 个）及 523 个反向对照位点（预期为 526 个），而缺乏该基因座的相关基因组中则保留了预期拷贝数的 35%。](figures/ev-genomes-chart.svg)

编码 RuvC 核酸酶的基因组贫乏其自身预测的 DNA 位点。（a）许多核酸酶基因位于重复序列旁侧，其两个候选 RNA 向导可分别与 DNA 两条反向互补链配对并重叠，从而界定出一个预测靶位点。（b）在 43 个完整基因组中，预测位点（7–9 bp）仅出现 13 次，而基于单个基因组马尔可夫模型（Markov model）计算的随机预期为 359 次。作为对照的反向位点（将相同序列反向读取）出现 523 次，与 526 次的预期值相近。不含该核酸酶基因座的相关基因组同样存在预测位点贫乏，仅含有预期拷贝数的 35%。

> **局限性与注意事项（Limitations）**：位点贫乏未必一定反映 DNA 切割，因为仅靠蛋白–DNA 结合也可能造成这一现象 <sup>[[8]](#ref-8)</sup>。在探索性原始测序读段计数中，能够补全基因组自身靶位点的次要等位基因并未表现出贫乏（为对照水平的 1.3 倍，而预期至多为 0.4 倍）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：重复序列关联蛋白簇；噬菌体基因组与重叠群；蛋白质数据库（Protein Data Bank）
- **输入（Inputs）**：检索使用了约 128,000 个重复序列关联蛋白簇 <sup>[[5]](#ref-5)</sup>（其中对 3,196 个进行了结构建模），以及来自 ENA、NCBI、Logan、IMG/M 和 IMG/VR 重叠群的约 19.4 亿个蛋白簇代表序列。位点计数分别在 43 个完整基因组、来自 33 个谱系（总计 1.55 Mb）的重叠群，以及包含 1,442 个长度不小于 20 kb 的基因组与重叠群（其中 354 个谱系含有预测位点）的更广泛数据集中进行。双碱基核心区的出现频率在另一组独立组装序列中测定。参考结构采用 TIGR–Tas 核酸酶 TasR（PDB 9MTY）和 IS110 重组酶 IS621（PDB 8WT6）。
- **方法（Method）**：利用 Foldseek 和 DALI 将 AlphaFold2 预测模型与已知结构进行比对，并使用 DIAMOND（E ≤ 0.001）和 HMMER 收集同源序列。用于分类统计的基因组和重叠群抽样自 1,050 个代表性序列。通过 blastn 自比对以及独立使用 54 个 Infernal 协方差模型检测重复序列。屏蔽重复序列区域后，使用定制程序在双链上统计每个位点的精确拷贝数。预期拷贝数由基于单个基因组的马尔可夫模型计算得出；对于上述 33 个谱系，则来自六种零模型（null model）。针对相关基因组的检验以及允许 1 至 3 个碱基核心区的 43 个基因组计数均在分析前预先设定，其中后者是在已知相关基因组总数的情况下设定的。向导序列互补性与核心区长度的分析，以及对 140 种向导排布和 180 种间隔配置的扫描均属于探索性分析。
- **输出（Outputs）**：分析给出了每个蛋白质的序列类型、每个基因组或重叠群的分类类别，以及每个重复序列的折叠构象、可变位点和预测靶位点。按重叠群、基因组和谱系分别制表汇总了预测位点与对照位点的观测拷贝数及预期拷贝数。

</details>

## 实验验证

### 实验证据

在 24 个 FRIDGE 同源蛋白中，有 4 个切割了其预测靶位点的双链；活性位点突变或使用不含该靶位点的双链 DNA 均会使切割效率降至约 4% 或更低。这些实验已在技术论文中报道 <sup>[[9]](#ref-9)</sup>。

### 新的体外切割实验表明，24 个同源蛋白中有 4 个能够切割其预测的靶位点。

为直接验证所预测的靶位点，研究人员在无细胞体系中对 24 个同源蛋白进行了筛选：将每个蛋白与其对应的一条天然重复序列共表达，并与含有相应靶位点的 DNA 双链体共同孵育（图 3a）。其中 4 个同源蛋白表现出明显的切割活性，每条链的切割比例在 11% 至 90% 以上不等（图 3b）。该切割活性同时依赖于与向导 RNA 相匹配的 DNA 序列以及完整的 RuvC 核酸酶结构域。

![切割实验示意图及预期结果。](figures/paper-2de.png)

（a）切割实验流程及预期结果。（b）四种 FRIDGE 蛋白对靶标与非靶标 DNA 的切割活性（T1 和 T7 为酶的命名，而非噬菌体名称）。图中数值为两次重复反应的均值。靶标与非靶标 DNA 分别在不同的尿素变性聚丙烯酰胺凝胶上电泳，图中展示了两次反应中的一次；各泳道系从更大的凝胶图片中裁剪拼合而成。改编自技术论文 <sup>[[9]](#ref-9)</sup>。

> **局限性与注意事项（Limitations）**：少数几个同源蛋白具有切割活性并不足以证明整个家族均具备该活性。该初筛对每个同源蛋白仅进行了单次反应并使用单一重复序列，且未测定蛋白质产量和 RNA 装载量，因此其余同源蛋白未能显现活性可能是由于折叠或组装失败所致。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：噬菌体基因组与重叠群
- **输入（Inputs）**：实验使用了 24 个同源蛋白（其中包括噬菌体 PauloDiaboli 的 gp138，蛋白登录号 QIG57856.1，基因组登录号 MN908685.1）以及 5 个活性位点突变体（Asp 突变为 Ala）。反应底物为双链两端均标记的 60-bp DNA 双链体，分别带有或不带有预测靶位点。
- **方法（Method）**：在 PURExpress 体系中表达后，将每个同源蛋白与其对应的 DNA 双链体在 30 °C 下孵育 2 h，并在尿素凝胶上测定每条链被切割的比例。此外，对 5 个同源蛋白连同对照进行了独立的双重复验证实验。
- **输出（Outputs）**：实验获得了每个同源蛋白、突变体及底物双链体上两条链各自的切割百分比。

</details>

## 潜在后续研究方向

<i>如果一类噬菌体核酸酶利用短 RNA 向导切割 8-bp DNA 位点……</i>

1. **噬菌体是否通过随机突变产生新的向导序列，并保留那些不切割自身基因组的向导？** 随机产生的向导序列将使噬菌体能够靶向其从未遇到过的 DNA。<i>Escherichia coli</i> 中的 CRISPR 阵列从外源 DNA 中捕获向导序列 <sup>[[10]](#ref-10)</sup>，而人类的 T 细胞受体则是随机生成后再经过选择 <sup>[[11]](#ref-11)</sup>。短靶位点非常契合这种随机策略：按随机概率计算，大约每十个 8-bp 序列中就有一个既不存在于 75-kb 大小的噬菌体基因组中，又存在于该噬菌体的宿主及众多竞争者的基因组中。解答这一问题有望揭示，极短的靶位点是否使主动捕获向导序列变得不再必要。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Collias & Beisel 2021, Nature Communications. “CRISPR technologies and the search for the PAM-free nuclease.” This review explained that Cas nucleases use a guide of about 20–30 nt and require a flanking PAM for DNA targeting, and surveyed efforts toward relaxed-PAM nucleases. [Link](https://doi.org/10.1038/s41467-020-20633-y)
2. <a id="ref-2"></a>Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Nop-domain Tas proteins used 36-nt tigRNAs whose two spacers paired with opposite strands of a 16–18-bp target without a PAM; cryo-EM showed TasR bending DNA about 180°. [Link](https://doi.org/10.1126/science.adv9789)
3. <a id="ref-3"></a>Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” Covariation and recombination assays showed IS621 bridge RNA loop guides pairing with bottom-strand left and top-strand right DNA, each including the core dinucleotide, so pairings overlapped. [Link](https://doi.org/10.1038/s41586-024-07552-4)
4. <a id="ref-4"></a>Siddiquee et al. 2024, Nature Communications. “A programmable seekRNA guides target selection by IS1111 and IS110 type insertion sequences.” IS1111 and IS110 transposases used seeker RNAs with short segments matching both target strands; changing the RNA and the donor’s flanks redirected insertion. [Link](https://doi.org/10.1038/s41467-024-49474-9)
5. <a id="ref-5"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Clustered 8 billion prokaryotic proteins at 30% identity and identified about 130,000 CRISPR-associated clusters, including 188 previously unreported CRISPR-linked gene modules, with cluster sequences supplied. [Link](https://doi.org/10.1126/science.adi1910)
6. <a id="ref-6"></a>Hiraizumi et al. 2024, Nature. “Structural mechanism of bridge RNA-guided recombination.” Cryo-EM structures of *Escherichia coli* IS621 recombinase–bridge RNA–DNA complexes mapped the target and donor guide segments within the RNA loops and their base pairing with DNA. [Link](https://doi.org/10.1038/s41586-024-07570-2)
7. <a id="ref-7"></a>Rocha et al. 2001, Genome Research. “Evolutionary Role of Restriction/Modification Systems as Revealed by Comparative Genome Analysis.” Across 26 bacterial and 35 phage genomes, palindrome and restriction-site avoidance occurred in some but not all species, and was consistently weaker in phages than in their hosts. [Link](https://doi.org/10.1101/gr.153101)
8. <a id="ref-8"></a>Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” Catalytically dead TasR proteins, which bind DNA through inactive RuvC domains, and the nuclease-lacking TasA acted as RNA-guided transcriptional repressors rather than cleaving DNA. [Link](https://doi.org/10.64898/2026.09.09.750476)
9. <a id="ref-9"></a>Yoon et al. 2026, technical paper. “Scaling agentic discovery reveals anomalous biological phenomena.” [Link](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)
10. <a id="ref-10"></a>Levy et al. 2015, Nature. “CRISPR adaptation biases explain preference for acquisition of foreign DNA.” In *Escherichia coli*, CRISPR spacers were acquired preferentially from foreign DNA, in a process promoted by DNA breaks at stalled replication forks. [Link](https://doi.org/10.1038/nature14302)
11. <a id="ref-11"></a>Elhanati et al. 2014, Proceedings of the National Academy of Sciences. “Quantifying selection in immune receptor repertoires.” Sequences of human T-cell receptor β chains were used to quantify the selection that follows random receptor generation, and diversity fell during this selection. [Link](https://doi.org/10.1073/pnas.1409572111)

## 公开数据来源与 Accession

### 重复序列关联蛋白簇

编码于重复序列阵列旁侧的蛋白质，数据源自 Altae-Tran 等人（2023）的补充附表

### 噬菌体基因组与重叠群

来自 IMG/VR、IMG/M、ENA、NCBI 和 Logan 的序列，包括 <i>Microbacterium</i> 噬菌体 PauloDiaboli

**公开 Accession**：[`MN908685.1`](https://www.ncbi.nlm.nih.gov/nuccore/MN908685.1)

### 蛋白质数据库（Protein Data Bank）

已发表的 IS621 重组酶与 TasR 核酸酶结构

**公开 Accession**：[`8WT6`](https://www.rcsb.org/structure/8WT6) · [`9MTY`](https://www.rcsb.org/structure/9MTY)

### 环境 RNA 测序读段

比对至该核酸酶基因及其重复序列的公开宏转录组数据

**公开 Accession**：[`PRJNA957733`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA957733) · [`PRJEB59221`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB59221) · [`PRJNA364805`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA364805) · [`PRJNA1115801`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1115801)

### 致谢

关于本文所用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 利益披露

> 已提交与本猜想相关的专利申请。

## 相关猜想推荐

- **[#82 — 部分噬菌体与细菌 TIGR-Tas 引导 RNA 可能识别重叠半位点，另一些则可能靶向蛋白编码 DNA](../../02-gene-editors/c082/README.zh.md)** ([English](../../02-gene-editors/c082/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#264 — 噬菌体可能编码靶向其自身基因组中缺失位点的孤立限制性内切酶](../../02-gene-editors/c264/README.zh.md)** ([English](../../02-gene-editors/c264/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#189 — 噬菌体 TnpB/Cas12f 样基因内部的类 CRISPR 阵列可能作为蛋白质的一部分被翻译](../../02-gene-editors/c189/README.zh.md)** ([English](../../02-gene-editors/c189/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 26.8 KB | `387b07f78f51b199…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 25.2 KB | `56f5af9b592083d6…` |
| [`figures/paper-2de.png`](./figures/paper-2de.png) | 证据/实验配图 | 471.0 KB | `6d111be2c40ce387…` |
| [`figures/paper-2e.png`](./figures/paper-2e.png) | 证据/实验配图 | 421.2 KB | `4e239ea33d3e79a1…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.7 KB | `a95f0aa4d73bbb4f…` |

</details>

## 学术引用格式

Claude (2026). *A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/31

```bibtex
@misc{cc_31_2026,
  author = {Claude},
  title = {{A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/31}
}
```
