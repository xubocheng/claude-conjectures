[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/172)

# 猜想 #172：一种重排型 II 类核酶及其伴侣蛋白可能切刻质粒 DNA 以启动接合转移

<sub>英文原题：A permuted group II ribozyme and its partner protein may nick plasmid DNA to initiate conjugation</sub>

> **核酶与质粒转移** — 部分质粒在亲缘质粒通常编码切刻酶的位置编码一种核酶，且提取自这些质粒的 DNA 有时会在与该 RNA 互补的位点处出现切刻。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#172`（`c172`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | RNA 加工, 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 5 组计算证据 · 3 张正文配图 · 9 个数据来源（52 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Splicing and RNA processing · Mobile genetic elements · Ribozymes · Plasmids · Gene transfer · RNA biology · Microbial genomics · group II introns · Nanopore read ends · plasmid conjugation · Plasmids of Escherichia coli, Thermus, Acinetobacter, Ralstonia, and relatives</sub>

## 成立意义

许多质粒通过 IV 型分泌系统经由接合（conjugation）在细菌之间传播。转移起始于一种被称为松弛酶（relaxase）的酶在单链 DNA 上产生切刻（nick），而目前已知能产生这种切刻的酶全都是蛋白质。然而，部分质粒并非编码常规的松弛酶，而是编码一种核酶及其伴侣蛋白。如果这一猜想成立，这两者将协同作用，在由该 RNA 通过碱基配对选定的位点处产生切刻。由此，催化性 RNA 便可能参与推动基因在细胞间的转移。

## 摘要

II 类内含子是一类能够自我剪接且也可切割 DNA 的核酶 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。部分细菌编码其重排形式（permuted forms），这类核酶的结构域顺序发生了重排 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>。这些重排形式的生物学功能尚不明确，不过此前已有研究提出它们可能切割 RNA 或 DNA，而与之关联的可移动遗传元件或可利用这一活性 <sup>[[6]](#ref-6)</sup>。如今，基因组序列显示，在其大多数谱系中，这种重排型核酶均能与位于其基因上游的一段短序列位点发生碱基配对。公共测序读段（reads）进一步表明，提取出的 DNA 有时会在该配对位点内部、即预测由该核酶切割的磷酸二酯键处发生断裂（图 1a）。在因具有该信号而选出的四株培养物中，覆盖该断裂键的一条链上 69–96% 的 Illumina 读段恰好起始于此处，这与 DNA 末端的特征一致（图 1b）。来自一项 <i>Thermus</i> 研究的 RNA-seq 读段也将这些质粒核酶的一类近缘核酶与数百个宿主 RNA 位点关联起来，其中大多数位点遵循一个与其靶标结合环（target-binding loop）互补的基序。在某一质粒家族中，一些在亲缘质粒编码松弛酶的位置改编码该核酶及其伴侣蛋白 AcpG 的成员，也出现了同样的 DNA 断裂。在这些质粒中，该核酶与 AcpG 可能在该配对位点处切刻一条 DNA 链，从而启动接合转移（图 1a、c）。

## 概览主图

![常规质粒编码一种松弛酶蛋白，通过切刻一条 DNA 链实现向另一细胞的转移；而核酶质粒编码一种 RNA，推测其与特定位点配对并在 AcpG 协同下将其切刻以启动转移；图下方柱状图显示许多测序读段起始于该位点或终止于其附近，且在亲缘质粒中常见的松弛酶基因在 acpG 附近未被检出。](figure.svg)

一种 II 类核酶 RNA 及其伴侣蛋白 AcpG 可能切刻部分质粒以启动接合转移。(a) 在某一质粒家族中，核酶与 AcpG 的基因位于其亲缘质粒编码松弛酶（即常规切刻酶）的位置。在所提出的步骤（虚线所示）中，核酶与 AcpG 会在配对位点（与核酶互补的一段上游序列）处切刻一条 DNA 链。部分提取出的 DNA 在该处可见断裂。(b) 在因具有该信号而选出的四株培养物中，覆盖含该位点链上预测切刻处的 Illumina 读段中有 69–96% 起始于此处。在 <i>E. coli</i> 中，该链上 33% 的 Nanopore 读段终止于该位点附近，而另一条链（对照）为 6%，尽管这一差异强烈依赖于建库试剂盒或具体研究（连接法试剂盒中位数为 12% 对比 9%）。(c) 质粒基因座涵盖偶联蛋白（coupling protein，负责递送待转移的 DNA）基因两侧各 10 kb 的区域。在 17 个含 <i>acpG</i> 的基因座中，MOBC 型松弛酶基因的出现次数为 0/17，而在其最近缘亲属中为 13/38，在更广泛的质粒家族（对照）中为 165/203。

## 计算证据

### 证据 1：基因组序列显示大多数核酶谱系具有上游配对位点，且 cDNA 组装体中包含该核酶与该位点相连接的序列。

II 类内含子通过外显子结合环（exon-binding loop）经碱基配对来识别其靶标，因此研究者在每个重排型核酶基因周围搜寻了该环的互补序列。在 341 个核酶谱系中，有 271 个在其上游存在一个精确的 8 核苷酸互补序列，即配对位点。相比之下，来自该 RNA 其他区域的最佳匹配对照片段仅在 186 个谱系中的 8 个中存在此类互补序列。四种位点序列占这 271 个匹配中的 233 个。由于亲缘谱系可能只是共同继承了相同的匹配序列，该环在演化过程中的变化提供了更具信息量的检验。在此类演化变化中，46 次变化里有 33 次伴随位点发生改变以匹配新的环序列，而随机情况下预期仅有 0.7 次匹配，这种共变（covariation）表明存在维持碱基配对的选择压力。类比剪接过程，配对后的核酶预计会在该位点第 6 个核苷酸之后进行切割，并可能与切口末端连接 <sup>[[2]](#ref-2)</sup>。公共 cDNA 组装体在 117 个基因座中的 41 个（其中 34 个来自 <i>Acinetobacter</i>，1 个来自携带分泌系统的质粒）中检出了核酶与该位点之间预期的连接接头（junction），而在作为对照的 749 个诱饵位点中无一检出。综上所述，共变现象与连接接头表明该环能够识别该位点，且这一过程很可能发生在该位点被转录为 RNA 之后。

> **局限性与注意事项（Limitations）**：仅凭 RNA 剪接即可解释这些结果，因此它们既不能证明也不能排除 DNA 切割。在两项检验中，核酶环与其配对位点之间的共变也弱于预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：OpenGenome2 宏基因组数据集；IMG/PR 质粒数据库；PLSDB 2025；SRA cDNA 组装体；温泉 DNA 测序运行（runs）；<i>E. coli</i> RNA-seq
- **输入（Inputs）**：在 341 个核酶谱系及 19 个完整 PLSDB 2025 质粒中搜寻配对位点。在来自 OpenGenome2 宏基因组数据集的 269 个谱系以及 8 个 IMG/PR 质粒骨架中检验共变。连接接头计数基于至少来自 10 项研究的 20 个 SRA 运行的 cDNA 组装体。此外还检视了温泉 DNA 测序运行（SRR32675017 和 SRR32625312）以及 <i>E. coli</i> RNA-seq 运行（包括 ERR14088132 和 SRR12779466）。
- **方法（Method）**：利用自定义特征谱（profile）识别核酶，并在同一链的上游搜寻每个环的精确反向互补序列（共变分析限定在 800 核苷酸范围内）。在邻接法（neighbor-joining）系统发育树上统计环的变化次数，排除自举支持率（bootstrap support）低于 70% 的分支，并通过随机分配位点估算随机匹配率。两项共变检验的阈值均为预先设定。在 cDNA 组装体中搜寻连接接头（位点第 6 个核苷酸与核酶主体第 1 个核苷酸相连），并以诱饵位点作为对照。
- **输出（Outputs）**：记录每个谱系是否具有精确上游位点、每次环变化是否伴随匹配位点，以及每个基因座是否检出连接接头。

</details>

### 证据 2：公共 Illumina 与 Nanopore 测序读段指向部分核酶质粒提取 DNA 中配对位点处或附近的断裂。

在一些 Illumina 文库中，来自其中一条 DNA 链的大量读段起始于预测核酶切割其配对位点（即其基因上游的互补序列）的化学键处。如果在打断和接头连接之前，该链在该化学键处就已经发生断裂，便会出现这种读段起始堆积。在因具有该信号而选出的四株细菌培养物中，覆盖含该位点链上该化学键的读段有 69–96% 恰好起始于此处（图 1b）。在被认为利用核酶进行转移的质粒家族中，177 个测序运行里有 31 个出现了相同的断裂，且主要见于 <i>Ralstonia</i> 质粒（这些运行未包含 <i>E. coli</i>）。另外两项更广泛的调查分别在 14 个核酶谱系中的 7 个和 51 个核酶谱系中的 8 个中发现了该断裂。第三项调查覆盖了 573 个谱系：47 个存在该断裂，10–23 个缺乏该断裂，而大多数无法判定。在配对位点附近出现读段起始峰值的 51 个谱系中，有 46 个的峰值正位于该化学键处，涵盖了 15 种位点序列，另有 1 个谱系偏离 1 个核苷酸（图 2b）。在至少 5 个谱系中，断裂处的部分读段起始端带有 2–4 个与核酶 3′ 端匹配的额外核苷酸（在专门筛选该特征的 7 个文库中占起始读段的 2.1%），这可能是连接 RNA 的残留痕迹。可在断裂处终止的 Nanopore 读段也指向同一区域。在携带核酶及其伴侣基因 <i>acpG</i> 的 <i>E. coli</i> 中，来自含该位点链的读段有 33% 终止于该化学键附近，而来自另一条链的读段仅为 6%（图 2a）。因此，两种测序方法均提示提取出的 DNA 有时会在配对位点处或附近发生切刻。

![Nanopore 读段在配对位点断裂处之前即刻终止，而 Illumina 读段紧接其后起始；上方柱状图显示含位点链上有 33% 的 Nanopore 读段终止，而另一条链为 6%；Illumina 读段起始峰值在 51 个谱系中有 46 个位于预测切割处，另外 5 个位于他处（1 个相距 1 nt，4 个相距 108 至 257 nt）。](figures/ev-starts-chart.svg)

测序读段（箭头所示）表明提取出的质粒 DNA 有时会在配对位点（即核酶的互补上游序列）处或其附近发生断裂。(a) 在 47 个 <i>E. coli</i> 测序运行中，来自含位点链的 Nanopore 读段有 33% 在预测核酶切割位点之前 40 个核苷酸内终止，而来自另一条链（对照）的读段仅为 6%。这一差异取决于建库试剂盒或具体研究，且在其他数据集中很少重复出现。(b) 在所调查的 573 个核酶谱系中，有 51 个在配对位点 300 nt 范围内出现 Illumina 读段起始峰值。其中 46 个的峰值位于预测切割处，5 个位于其他位置（1 个偏离 1 nt，4 个偏离 108–257 nt）。

> **局限性与注意事项（Limitations）**：该断裂可能由蛋白质切刻酶或 DNA 提取过程而非核酶引起。<i>E. coli</i> 中的 Nanopore 结果依赖于试剂盒或研究：使用快速建库试剂盒（rapid kits）时通常有 54% 的读段终止，而使用连接法试剂盒（ligation kits）时为 12%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA Illumina 测序运行；ENA Illumina 测序运行；SRA Nanopore 测序运行；ENA Nanopore 测序运行；DDBJ 测序运行
- **输入（Inputs）**：四株培养物（SRR6994166、SRR8902871、SRR1798194 和 SRR3659420）分别为 <i>Agitococcus</i>、<i>Photobacterium</i>、<i>Synechococcus</i>（含一个来自类 <i>Thermus</i> 物种的基因座）以及 <i>Acinetobacter</i>。进一步的 Illumina 数据包括一项 238 个运行的调查、一组来自该质粒家族（<i>E. coli</i> 之外）的 177 个运行，以及包含由三类松弛酶产生的 12 个对照切刻的 11 个运行。Nanopore 数据包括来自 19 项研究的 47 个 <i>E. coli</i> 运行（其中包括 ERR14041809 和 DRR932742），以及 SRR37292761、SRR37292886 和 SRR37292690。
- **方法（Method）**：按链和双端配对方向（mate）统计配对位点第 6 个核苷酸之后化学键周围的 Illumina 读段起始数，并与对照切刻处的结果进行比较。对 14 个谱系的调查采用了连接法文库。使用自定义程序按链统计该化学键之前 40 个核苷酸范围内的 Nanopore 3′ 末端和停滞（stalls），并以在质粒 R64 <sup>[[7]](#ref-7)</sup> 中定位的 IncI1 质粒切刻位点作为阳性对照。40 核苷酸窗口、四株培养物的判定阈值以及未能证实该质粒家族中断裂的检验均为预先设定。238 个运行的调查以及对照切刻和试剂盒之间的比较属于探索性分析。
- **输出（Outputs）**：记录每个运行和基因座中覆盖该化学键的 Illumina 读段里起始于该化学键的比例。记录每个运行和每条链中终止或停滞的 Nanopore 读段比例。

</details>

### 证据 3：Illumina 读段显示仅凭短基序不足以定位断裂，且该断裂可发生在既不编码该核酶也不编码可识别切刻酶的质粒上。

蛋白质本身可能通过识别 TTCC（该配对位点通常以此基序结尾）而在配对位点处产生断裂。然而，在两个因天然多出一个 T 而使该基序偏移一个碱基的核酶谱系中，断裂位置并未随之偏移。例如，在一株 <i>Thermus igniterrae</i> 培养物中，有 1,249 条读段起始于预测核酶切割的化学键处，而偏移后的基序处仅有 24 条。此外，9 个存在该断裂的完整质粒均缺乏已知的松弛酶，其中 6 个也缺乏可识别的滚环复制起始蛋白（rolling-circle initiator，另一类切刻酶）。一些小型质粒携带该位点及其上游序列，但既不编码该核酶、<i>acpG</i>，也不编码任何可识别的切刻酶基因。即便这些质粒在 5 个混合微生物样本中也显示出该断裂，不过这 5 个样本的其余部分均含有 <i>acpG</i>。研究者在 <i>Deinococcus radiodurans</i>（其含有一个带有不同伴侣基因的近缘核酶）中检验了该断裂是否依赖于核酶基因座。公共测序读段显示，39 个实验室品系中均存在该断裂，而在该基因座发生插入突变的另外 3 个品系中几乎完全不存在（5% 或更少的读段）。不过，在其他文库中测序的 1 个基因座完整突变体品系和 1 个库存品系也缺乏该断裂。尽管如此，在该物种中，该断裂似乎仍依赖于这一基因座。对于带有 <i>acpG</i> 的核酶，天然破损突变也指向相同结论。在混合果蝇样本（PRJNA1518903）中，部分质粒拷贝在核酶结构域 V 内部插有一个转座子，而 <i>acpG</i> 和配对位点保持不变。与完整拷贝相比，这些拷贝产生跨越该化学键的片段的频率要高得多（每 271 个起始于该键之后的片段对应 119 个起始于该键之前的片段，而完整拷贝中为每 97 个对应 7 个）。5 个天然 <i>acpG</i> 破坏突变未显示断裂，仅保留 <i>acpG</i> 而缺少核酶的位点也同样未见断裂。

> **局限性与注意事项（Limitations）**：蛋白质本身也可能通过识别上游序列产生断裂。在核酶的外显子结合环与靶标共同发生改变的情况下，17 个数据集中有 16 个未检出预期的断裂（其中大多数数据集的检测灵敏度未经验证）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA Illumina 测序运行；ENA Illumina 测序运行；SRA RNA-seq 运行
- **输入（Inputs）**：公共运行包括 SRR3951453、SRR960191、ERR12115582、SRR15221277 和 SRR32892802，以及来自 <i>Deinococcus radiodurans</i> 实验室品系和混合果蝇样本（PRJNA1518903）的运行。9 个完整质粒跨越 5 个谱系，而无核酶的小型质粒在完整时大小约为 1.9 kb。
- **方法（Method）**：在配对位点第 6 个核苷酸之后的预测化学键处按链统计 Illumina 读段起始数。大多数比较属于探索性分析。
- **输出（Outputs）**：记录每个运行和基因座中覆盖该化学键的读段里起始于该化学键的比例。

</details>

### 证据 4：某一质粒家族的基因组比较显示，部分成员在另一些成员拥有松弛酶基因的位置携带该核酶和 <i>acpG</i>，暗示其在转移中发挥作用。

该质粒家族由一种 VirD4/TraG 型偶联蛋白定义，该蛋白负责将 DNA 递送至 IV 型分泌系统（T4SS）。在富含该核酶的该家族 121 个谱系样本中，72 个在偶联蛋白基因旁具有一个 MOBC 型松弛酶基因。另外 48 个则改为拥有该核酶和 <i>acpG</i>，其中 <i>acpG</i> 编码一种预测无活性的逆转录酶。无论是在该样本中还是在另外两个基因组集合中，这两种排布都很少同时出现。在对单个偶联蛋白基因的计数中，邻近 <i>acpG</i> 的 34 个基因在 10 kb 范围内均无 MOBC 型基因。相比之下，此类基因在最近缘亲属中伴随 53 个偶联蛋白基因中的 26 个出现，在更广泛的家族中伴随 400 个中的 336 个出现（在两侧 10 kb 均完整可读的区域中，<i>acpG</i> 附近为 0/17，而更广泛家族为 184/247）。松弛酶也可能编码在质粒更远处，但在数据库 PLSDB 中该家族的 19 个核酶质粒（4 个谱系）上均未识别出任何松弛酶。然而，这些质粒中有 16 个编码完整的 T4SS。早先一项针对 <i>Ralstonia</i> 的调查同样注意到了缺少可识别松弛酶的 T4SS 基因簇，但未描述其关联的 RNA <sup>[[8]](#ref-8)</sup>。综合来看，这些观察结果提出了一种推测性的可能性：在该家族中，核酶与 AcpG 启动了编码它们的质粒的转移（图 1a）。

> **局限性与注意事项（Limitations）**：仅凭基因排布并不能确立其在转移中的作用，这可能仅反映共同祖先。在携带该家族核酶质粒的 95 个分离株中，有 85 个在基因组的其他位置编码了可替代发挥作用的松弛酶 <sup>[[9]](#ref-9)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI、ENA、JGI 序列；PLSDB 2025；GTDB R232 代表基因组
- **输入（Inputs）**：121 个谱系来自公共 NCBI、ENA、JGI 和 Logan 序列中的 837 个基因座，并对大型偶联蛋白簇进行了子采样。两个基因组集合分别为 199,923 个 GTDB R232 代表基因组和 13,645 个更新的基因组。其他输入包括 PLSDB 2025 中该家族的 1,380 个质粒、21,054 个 T4SS 质粒以及 257 个宿主基因组草图。
- **方法（Method）**：利用隐马尔可夫模型（profile hidden Markov models）搜索每个偶联蛋白基因 10 kb 范围内的基因，并在 PLSDB 中统计 5 kb 范围内完整的 <i>mobC</i>。同时使用 Pfam、MOB-suite、自定义程序以及对预测结构进行折叠搜索来搜寻松弛酶。基于 AlphaFold 模型和相关序列对 AcpG 进行分类。按 70% 一致性（identity）对谱系进行聚类，并在最大似然树上统计松弛酶与核酶之间的转换次数。关于携带 T4SS 但缺乏松弛酶的谱系数量的检验为预先设定。
- **输出（Outputs）**：记录每个谱系在偶联蛋白基因旁的基因类型、记录每个质粒和宿主是否具有可识别的松弛酶基因，并统计每棵系统发育树上的转换次数。

</details>

### 证据 5：来自 <i>Thermus</i> 的 RNA-seq 读段将一种近缘重排型核酶与数百个宿主 RNA 位点关联起来，其中大多数位点与其外显子结合环匹配。

<i>Thermus tengchongensis</i> 在 <i>acpG</i> 附近编码一种属于同一类别的核酶，即结构域重排（permuted）的 II 类核酶。在一项批量（bulk）RNA-seq 研究中，嵌合读段（chimeric reads）将该核酶的两个剪接位点均连接到了宿主 RNA 上，且通常位于 GAGG 下游两个核苷酸处（图 3）。这一基序与该核酶的外显子结合环互补，而外显子结合环正是 II 类内含子用来与靶标发生碱基配对的结构部分。在 15 个文库中，与 3′ 剪接位点相连的 1,065 个宿主位点里有 942 个前面带有 GAGG，而全基因组所有位置中仅有 1.3% 符合该特征。<i>Pseudoalteromonas</i> TAC125 中的一种近缘核酶则具有一个与 AAGA 而非 GAGG 互补的环。在 25–30 °C 培养的菌体中，其 22 个连接位点里有 19 个位于 AAGA 之后（随机预期仅占 0.66%），而无一位于 GAGG 之后。这些连接接头符合逆剪接（reverse splicing）的特征，其他 II 类内含子在体外正是通过该机制将自身插入 RNA 中 <sup>[[10]](#ref-10)</sup>，在体内则插入 <i>Lactococcus</i> 的 mRNA 中 <sup>[[11]](#ref-11)</sup>。对于重排型核酶而言，此类对独立 RNA 分子的靶向此前仅处于理论猜想阶段 <sup>[[6]](#ref-6)</sup>。这些连接接头支持了本猜想的一部分——即由外显子结合环选择靶标，但它们涉及的是 RNA，并不能证明 DNA 切刻。

![示意图展示了引导环与宿主 RNA 的配对及两种嵌合读段，其位点大多紧随 GAGG 之后（分别为 1,065 个中的 942 个和 1,589 个中的 1,269 个）；下方柱状图显示连接至核酶结构域 VI 的宿主片段中有 84% 紧接在引导环匹配序列之后起始，而来自其他嵌合读段的对照片段仅为 1.6%。](figures/ev-thermus-chart.svg)

大多数与核酶连接的 <i>Thermus tengchongensis</i> RNA 位点位于 GAGG（与其引导环互补的基序）下游两个核苷酸处。上方展示所提出的碱基配对和逆剪接过程（虚线），并统计了连接至核酶结构域 VI（15 个 RNA-seq 文库）或结构域 I（全部 18 个文库）的宿主位点数量。下方柱状图显示在其余 3 个文库中紧接在匹配序列（GAGGUU 6 个核苷酸中至少匹配 5 个）之后起始的宿主片段占比。连接至结构域 VI 的 1,054 个片段中有 883 个位于匹配序列之后（84%），而来自其他嵌合读段的 1,340 个对照片段中仅有 22 个（1.6%）。

> **局限性与注意事项（Limitations）**：逆转录过程中的模板转换（template switching）或细胞裂解后的连接反应也可能产生这些罕见的连接接头（在匹配位点处每 1,000 条未切割读段中约出现 1 次）。它们也符合另一种竞争性解释，即该核酶作用于 RNA，而 DNA 断裂只是一种副作用。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Thermus RNA-seq 研究；核酶基因座参考序列；TAC125 RNA-seq
- **输入（Inputs）**：18 个 <i>T. tengchongensis</i> 批量 RNA-seq 文库（PRJNA744652），包括其中的 15 个子集。模式菌株基因组（GCF_021462405.1），其核酶基因座位于 NZ_JAKEDU010000022.1。对于 <i>Pseudoalteromonas</i> TAC125，采用了一项研究（PRJEB105227）中 87 个运行里来自 25–30 °C 培养条件的 54 个 RNA-seq 运行。
- **方法（Method）**：在模式菌株序列中定位核酶的各个结构域及邻近基因。采用针对不同核酶计数规则各异的自定义程序，识别将核酶连接至宿主 RNA 的读段，并将上游宿主序列与相应的外显子结合环进行比对打分。随机背景水平来自 <i>T. tengchongensis</i> 的所有基因组位点以及 TAC125 中的对照位点。对合并 TAC125 运行进行的基序检验为预先设定。
- **输出（Outputs）**：每种核酶对应的宿主连接位点数量，以及位于其环互补基序之后的位点占比，并与随机预期占比进行比较。

</details>

## 潜在后续研究方向

<i>如果核酶与 AcpG 蛋白确实切刻部分质粒以启动接合转移……</i>

1. **核酶是否会进入受体细胞并将转移后的 DNA 重新拼接成环？** 接合转移在细胞间递送 DNA 和蛋白质，但它也可能同时递送具有活性的 RNA 酶。大多数细菌松弛酶会保持与被转移链相连 <sup>[[12]](#ref-12)</sup>，而在 <i>Escherichia coli</i> 中，有一种松弛酶在受体细胞内发挥作用 <sup>[[13]](#ref-13)</sup>，被转移的 DNA 链必须在那里重新封口。部分断裂处的核苷酸序列与核酶相匹配，暗示该核酶同样保持附着状态；而且由于此类重排型细菌核酶能够生成环状 RNA <sup>[[6]](#ref-6)</sup>，这种核酶也可能使 DNA 环化。对该问题的解答或许能将核酶重排的结构域顺序解释为适应质粒开环与闭环的演化特征。
2. **该核酶能否作为 DNA 重组酶，将共享同一配对位点的质粒融合？** 一种既能引导识别又能催化 DNA 重组的 RNA 可能会以目前归功于蛋白质的方式重塑基因组。细菌质粒 R388 的松弛酶能够重组其靶位点的两个拷贝 <sup>[[14]](#ref-14)</sup>，而体外实验表明酵母 II 类内含子可以重组与其配对的 RNA <sup>[[15]](#ref-15)</sup>。该核酶也可能切刻携带其配对位点但不编码其基因的质粒，从而使两个被切割的质粒交换末端。对该问题的解答可能会揭示配对位点是质粒合并与交换基因的热点区域。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Liu et al. 2024, Science. “Hydrolytic endonucleolytic ribozyme (HYER) is programmable for sequence-specific DNA cleavage.” Bacterial group II-C introns lacking intron-encoded proteins hydrolytically cleaved RNA, single-stranded DNA, bubbled dsDNA, and plasmids in vitro via a Mg2+-dependent pocket. [Link](https://doi.org/10.1126/science.adh4859)
2. <a id="ref-2"></a>Mastroianni et al. 2008, PLoS ONE. “Group II Intron-Based Gene Targeting Reactions in Eukaryotes.” Ribonucleoproteins carrying linear Ll.LtrB intron RNA attached its 3′ end to the 3′ exon, leaving a DNA strand break, and with protein cleavage made recombinogenic double-strand breaks. [Link](https://doi.org/10.1371/journal.pone.0003121)
3. <a id="ref-3"></a>Ling et al. 2025, bioRxiv. “Structural basis for hydrolytic splicing of a circularly permuted group II intron.” Cryo-EM and biochemistry of a circularly permuted group II intron from *Comamonas testosteroni* showed it back-splices by branching but switches to hydrolytic splicing when branch point or splice sites are mutated. [Link](https://doi.org/10.64898/2025.12.30.696962)
4. <a id="ref-4"></a>Zhang et al. 2026, Nucleic Acids Research. “Metal-ion coordination drives active-site remodeling for backsplicing in circularly permuted group II introns.” Cryo-EM and in vitro splicing of the permuted ribozyme on *Gluconacetobacter diazotrophicus* sequence NC_010124.1 traced branching and back-splicing of RNA under different metal ions, with no protein or DNA target reported. [Link](https://doi.org/10.1093/nar/gkag1053)
5. <a id="ref-5"></a>Wang et al. 2025, Nature Structural & Molecular Biology. “Structural basis of circularly permuted group II intron self-splicing.” Cryo-EM of a natural circularly permuted group II intron (Cte 1) self-splicing in vitro likened contacts at its 3′ splice site to those of group II lariats poised for transposition. [Link](https://doi.org/10.1038/s41594-025-01484-x)
6. <a id="ref-6"></a>Roth et al. 2021, iScience. “Natural circularly permuted group II introns in bacteria produce RNA circles.” Circularly permuted group II ribozymes from five bacterial species back-spliced in vitro into RNA circles and branched products, but no in-cell processing or biological role was demonstrated. [Link](https://doi.org/10.1016/j.isci.2021.103431)
7. <a id="ref-7"></a>Furuya and Komano 1991, Journal of Bacteriology. “Determination of the nick site at oriT of IncI1 plasmid R64: global similarity of oriT structures of IncI1 and IncP plasmids.” Determined the nick site at the transfer origin (oriT) of IncI1 plasmid R64 and found oriT structures broadly similar to those of IncP plasmids. [Link](https://doi.org/10.1128/jb.173.20.6612-6617.1991)
8. <a id="ref-8"></a>Cowell et al. 2026, Microbial Genomics. “Lifestyle-associated variation in type IV secretion systems between phytopathogenic and environmental *Ralstonia*.” Surveying 16 *Ralstonia* T4SS clusters, MOBscan detected no relaxase near clusters e (7/7), m (2/2), and one d member, mostly on accessory plasmids. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13046425/)
9. <a id="ref-9"></a>Ares-Arroyo et al. 2023, Nucleic Acids Research. “Origins of transfer establish networks of functional dependencies for plasmid transfer by conjugation.” Examined plasmid transfer networks and proposed that relaxase-lacking plasmids may be mobilized via an *oriT* using relaxases encoded in trans by conjugative or mobilizable plasmids, or via rolling-circle replication proteins. [Link](https://doi.org/10.1093/nar/gkac1079)
10. <a id="ref-10"></a>Mörl & Schmelzer 1990, Cell. “Integration of group II intron bl1 into a foreign RNA by reversal of the self-splicing reaction in vitro.” The self-splicing *S. cerevisiae* bI1 intron lariat fully reversed splicing in vitro and integrated into a foreign RNA directly downstream of an EBS1-complementary motif. [Link](https://pubmed.ncbi.nlm.nih.gov/2406027/)
11. <a id="ref-11"></a>LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” In *Lactococcus lactis*, Ll.LtrB lariats reverse spliced into many host mRNAs at IBS1/2-like motifs, with both 5′ and 3′ intron-mRNA junctions detected. [Link](https://doi.org/10.1371/journal.pgen.1007792)
12. <a id="ref-12"></a>Trokter and Waksman 2018, Journal of Bacteriology. “Translocation through the Conjugative Type IV Secretion System Requires Unfolding of Its Protein Substrate.” In bacterial conjugation, the relaxase, which travels covalently attached to single-stranded plasmid DNA, had to unfold to pass efficiently through the type IV secretion system. [Link](https://doi.org/10.1128/jb.00615-17)
13. <a id="ref-13"></a>Garcillán‐Barcia et al. 2006, Molecular Microbiology. “Conjugative transfer can be inhibited by blocking relaxase activity within recipient cells with intrabodies.” Several antibody fragments against the relaxase of plasmid R388 inhibited conjugation when expressed in recipient *Escherichia coli*, and one bound a region involved in terminating DNA processing. [Link](https://doi.org/10.1111/j.1365-2958.2006.05523.x)
14. <a id="ref-14"></a>Draper et al. 2005, Proceedings of the National Academy of Sciences. “Site-specific recombinase and integrase activities of a conjugative relaxase in recipient cells.” The relaxase TrwC of bacterial plasmid R388 catalyzed site-specific recombination between two copies of its transfer origin and integrated transferred DNA into a copy resident in the recipient. [Link](https://doi.org/10.1073/pnas.0506081102)
15. <a id="ref-15"></a>Mörl and Schmelzer 1990, Nucleic Acids Research. “Group II intron RNA-catalyzed recombination of RNA in vitro.” In vitro, a yeast mitochondrial group II intron exchanged segments between two RNAs, joining them just after a short sequence complementary to its exon-binding site. [Link](https://doi.org/10.1093/nar/18.22.6545)

## 公开数据来源与 Accession

### <i>E. coli</i> Nanopore 运行

携带该核酶质粒的 <i>E. coli</i> 分离株的公共 Nanopore 测序运行

**公开 Accession（共 10 条）**：[`ERR14041809`](https://www.ebi.ac.uk/ena/browser/view/ERR14041809) · [`SRR37292761`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292761) · [`SRR37292886`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292886) · [`SRR37292690`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292690) · [`DRR932742`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR932742) · [`DRR275266`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR275266) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`ERR14041809`](https://www.ebi.ac.uk/ena/browser/view/ERR14041809) · [`SRR37292761`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292761) · [`SRR37292886`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292886) · [`SRR37292690`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292690) · [`DRR932742`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR932742) · [`DRR275266`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR275266) · [`PRJEB83217`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83217) · [`PRJNA658369`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA658369) · [`PRJDB40793`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB40793) · [`PRJDB10561`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB10561)

</details>

### Illumina 读段起始数据

携带该核酶和 <i>acpG</i> 的四株培养物的打断法 Illumina 文库、果蝇睾丸 Hi-C（PRJNA658352）以及混合果蝇样本（PRJNA1518903）

**公开 Accession**：[`SRR6994166`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6994166) · [`SRR8902871`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8902871) · [`SRR1798194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1798194) · [`SRR3659420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3659420) · [`PRJNA658352`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA658352) · [`PRJNA1518903`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1518903)

### IncI1 切刻阳性对照

<i>Salmonella</i> 中 IncI1 质粒的 Nanopore 读段，终止于其已定位的切刻位点

**公开 Accession**：[`SRP413090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP413090) · [`SRR23803329`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23803329) · [`SRR23803330`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23803330) · [`SRR23803331`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23803331)

### 完整核酶质粒

同时含有核酶、<i>acpG</i> 和 T4SS 偶联基因的 19 个完整质粒

**公开 Accession（共 19 条）**：[`CP061000.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP061000.1) · [`CP088440.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP088440.1) · [`CP088743.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP088743.1) · [`CP088859.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP088859.1) · [`NC_010124.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_010124.1) · [`NZ_AP024960.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP024960.1) …

<details>
<summary>展开全部 19 条公开数据 Accession</summary>

[`CP061000.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP061000.1) · [`CP088440.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP088440.1) · [`CP088743.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP088743.1) · [`CP088859.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP088859.1) · [`NC_010124.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_010124.1) · [`NZ_AP024960.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP024960.1) · [`NZ_AP025261.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP025261.1) · [`NZ_CP011521.2`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP011521.2) · [`NZ_CP012607.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP012607.1) · [`NZ_CP016025.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP016025.1) · [`NZ_CP022995.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP022995.1) · [`NZ_CP040266.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP040266.1) · [`NZ_CP045281.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP045281.1) · [`NZ_CP045715.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP045715.1) · [`NZ_CP054365.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP054365.1) · [`NZ_CP066773.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP066773.1) · [`NZ_CP093537.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP093537.1) · [`NZ_CP124463.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP124463.1) · [`NZ_LR890201.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_LR890201.1)

</details>

### 温泉 DNA 连接接头

在双链 DNA 中包含配对位点与核酶之间连接接头的温泉 DNA 文库

**公开 Accession**：[`SRR32675017`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32675017) · [`SRR32625312`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32625312)

### E. coli RNA-seq

针对核酶转录本读取的 <i>E. coli</i> 携带株公共 RNA-seq 运行

**公开 Accession**：[`ERR14088132`](https://www.ebi.ac.uk/ena/browser/view/ERR14088132) · [`SRR12779466`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12779466)

### Thermus RNA-seq 研究

60 °C 培养的 <i>Thermus tengchongensis</i> 培养物的 RNA-seq 文库，来自一项研究

**公开 Accession**：[`PRJNA744652`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA744652) · [`SRR15068233`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068233) · [`SRR15068220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068220) · [`SRR15068235`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068235) · [`SRR15068230`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068230)

### 核酶基因座参考序列

包含重排型核酶及邻近 AcpG 基因的模式菌株基因组

**公开 Accession**：[`GCF_021462405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021462405.1/) · [`NZ_JAKEDU010000022.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAKEDU010000022.1) · [`WP_234559287.1`](https://www.ncbi.nlm.nih.gov/protein/WP_234559287.1)

### TAC125 RNA-seq

<i>Pseudoalteromonas</i> TAC125 培养物的 RNA-seq，来自两项研究，其近缘核酶连接于 AAGA 之后

**公开 Accession**：[`PRJEB105227`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB105227)

### 致谢

关于本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#316 — 环状重排的 II 型核酶可能将自身反式剪接到其 <i>Thermus</i> 宿主的 RNA 上](../../03-splicing/c316/README.zh.md)** ([English](../../03-splicing/c316/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#97 — 模板链 DNA 中的单链缺口或不稳定碱基可能标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点](../../03-splicing/c097/README.zh.md)** ([English](../../03-splicing/c097/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#307 — 与 A 家族 DNA 聚合酶融合的 Rep 蛋白可能起始可移动遗传元件的滚环复制](../../06-mobile-dna/c307/README.zh.md)** ([English](../../06-mobile-dna/c307/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#303 — 部分细菌可移动元件可能编码多个分别识别不同插入位点的 RNA 环](../../02-gene-editors/c303/README.zh.md)** ([English](../../02-gene-editors/c303/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 62.8 KB | `a973a62f8ddb809d…` |
| [`figures/ev-starts-chart.svg`](./figures/ev-starts-chart.svg) | 证据/实验配图 | 29.1 KB | `cc878f06aa1dec0c…` |
| [`figures/ev-thermus-chart.svg`](./figures/ev-thermus-chart.svg) | 证据/实验配图 | 32.6 KB | `565d399096bf196d…` |
| [`share.png`](./share.png) | 分享预览卡 | 53.1 KB | `864668c2b4aec57e…` |

</details>

## 学术引用格式

Claude (2026). *A permuted group II ribozyme and its partner protein may nick plasmid DNA to initiate conjugation* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/172

```bibtex
@misc{cc_172_2026,
  author = {Claude},
  title = {{A permuted group II ribozyme and its partner protein may nick plasmid DNA to initiate conjugation}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/172}
}
```
