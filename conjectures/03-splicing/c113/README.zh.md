[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/113)

# 猜想 #113：寄生虫 <i>Neoechinorhynchus agilis</i> 可能无需剪接体即可从其 mRNA 中去除形成发夹结构的内含子

<sub>英文原题：The parasitic worm *Neoechinorhynchus agilis* may remove hairpin-forming introns from its mRNAs without the spliceosome</sub>

> **寄生虫中的发夹内含子** — 在罕见的 mRNA 测序读段中，一段无关 RNA 精确取代了发夹内含子，提示在两个外显子连接之前，内含子的两端可同时被切割。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#113`（`c113`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工 |
| **数据模态** | 动物, 基因与 RNA, 进化, RNA 测序读段, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（81 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Introns and inteins · RNA biology · Evolutionary genomics · non-canonical splicing · RNA ligation · Acanthocephala · Thorny-headed worm Neoechinorhynchus agilis (Acanthocephala)</sub>

## 成立意义

在动物中，剪接体几乎负责从前体 mRNA（pre-mRNA）中去除所有内含子。另一条不同的途径——即先进行 RNA 切割再进行连接——已知可剪接 <i>XBP1</i> mRNA，并能将转座子从外显子中不精确地切除。如果该猜想成立，寄生性棘头虫中的这一途径还将去除部分折叠成发夹结构的内含子，这一大类内含子中包含了许多转座子残余序列。因此，不依赖剪接体的剪接方式可能曾帮助部分转座子演化成为内含子。

## 摘要

不依赖剪接体的剪接已在 <i>XBP1</i> mRNA 中得到证实<sup>[[1]](#ref-1)</sup>，并曾被提出存在于部分人类短内含子<sup>[[2]](#ref-2)</sup>以及末端可碱基配对的原生生物内含子中<sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。对 74 只野生棘头虫（<i>Neoechinorhynchus agilis</i>）进行的多聚腺苷酸化（poly(A)）RNA 测序（RNA-seq）<sup>[[5]](#ref-5)</sup>如今揭示了数千个缺乏 GT-AG 末端、却能被几乎精确切除的内含子。其中大多数为发夹内含子，其两端预计可发生碱基配对。在罕见的测序读段中，一段无关 RNA（一个完整的 tRNA 内含子）被插入到两个外显子之间，取代了原有的内含子（图 1a）。此类插入发生在 47 个非 GT-AG 内含子（无论是否具有发夹结构）处，而在 GT-AG 内含子处仅发生 1 例（图 1b），尽管 GT-AG 内含子产生的读段数量高出数倍。这些插入表明两个外显子同时具有游离末端，而剪接体通常不会产生这种状态。因此，该寄生虫可能无需剪接体，而是通过切割发夹内含子的两端并连接外显子，从而去除部分发夹内含子（图 1a）。

## 概览主图

![示意图显示剪接体在去除 GT-AG 内含子时仅释放一个外显子末端，而棘头虫的发夹内含子可能被从两端切割并将外显子连接（罕见情况下会围绕一个 tRNA 内含子进行连接）；柱状图显示 tRNA 内含子插入出现在 47 个非 GT-AG 内含子处对比 1 个 GT-AG 内含子，以及 78% 的非 GT-AG 内含子存在预测茎结构对比 2.7% 的 GT-AG 和 GC-AG 内含子。](figure.svg)

寄生虫 <i>Neoechinorhynchus agilis</i> 可能无需剪接体即可去除部分发夹内含子，这些内含子的两端预计可碱基配对形成茎结构。（a）当内含子形成套索结构时，剪接体通常仅释放上游外显子。相反，对发夹内含子两端的切割会同时释放两个外显子（灰色方框），使其彼此连接，或在罕见情况下与一段无关 RNA 连接。实线表示观测结果，虚线表示推测或预测。（b）柱状图统计了来自 74 只棘头虫的罕见 poly(A) RNA 读段中被完整 tRNA 内含子取代的内含子数量。此类插入取代了 47 个非 GT-AG 内含子（无论是否具有发夹结构），而作为对照的 GT-AG 内含子仅被取代 1 个，尽管 GT-AG 内含子产生的读段数高出数倍。（c）在缺乏经典末端（GT-AG、GC-AG 或 AT-AC）的 5,063 个非 GT-AG 内含子中，78% 预测存在茎结构；相比之下，作为对照的 23,614 个 GT-AG 和 GC-AG 内含子中仅 2.7% 存在茎结构。

## 计算证据

### 证据 1：RNA 与 DNA 测序读段显示，<i>N. agilis</i> mRNA 中数千个非 GT-AG 内含子（其中大多数为发夹结构）被几乎精确地切除。

在 74 只野生棘头虫的 poly(A) RNA-seq 数据中，28,814 个内含子中有 5,063 个缺乏经典末端（GT-AG、GC-AG 或 AT-AC）。在这些非 GT-AG 内含子中，78% 预测其两端可碱基配对形成茎结构，而在 GT-AG 和 GC-AG 内含子中这一比例为 2.7%（图 1c、2a）（136 个 AT-AC 内含子未纳入评分；在相同阈值下，其中 96 个具有此类茎结构）。经进一步过滤后，3,037 个非 GT-AG 内含子中有 2,447 个具有此类茎结构并被计为发夹内含子。它们的切除位置变异极小，约 95.5% 的剪接读段在同一个位置（即主要连接位点）将外显子连接起来。两项对照实验表明，这些发夹序列确实是从 RNA 中被去除的。首先，它们并非在基因组中原本缺失：在另一项独立计数中，DNA 测序读段仅在 3,345 个可形成茎结构的候选内含子中的 15 个处显示出已剪接的连接位点（图 2b）。其次，它们不太可能因逆转录酶跨越发夹结构发生模板转换而丢失<sup>[[6]](#ref-6)</sup>。这种假象理应同样影响外显子内部的发夹结构，但外显子发夹仅在 0.02% 的读段中缺失，而具有相似茎结构的内含子则在 94% 的读段中缺失（图 2b）。发夹内含子如何被去除尚不明确，但它们的起源提示了一种可能途径。其中许多是 hAT DNA 转座子的残余序列（在更宽泛的数据集中，明确鉴定出 205 个，估计总数约为 1,100 个）。因此，它们可能是 SOS 剪接（SOS splicing）的靶标——一种不依赖剪接体的途径，当外显子内 DNA 转座子的反向重复序列配对时，该途径会将其从 mRNA 中不精确地切除<sup>[[7]](#ref-7)</sup>。

![柱状图及其旁侧各情况示意图显示：5,063 个非 GT-AG 内含子中有 78% 存在预测茎结构，对比 GT-AG 和 GC-AG 内含子的 2.7%；发夹内含子在 94% 的 RNA 读段中缺失，对比外显子发夹的 0.02%；而 DNA 读段仅在 3,345 个候选内含子中的 15 个处显示已剪接连接位点。](figures/ev-census-chart.svg)

<i>Neoechinorhynchus agilis</i> 的大多数非 GT-AG 内含子为预测发夹结构，且能从 mRNA 中几乎精确地切除。（a）78% 的非 GT-AG 内含子预测其两端可配对形成茎结构，而 GT-AG 和 GC-AG 内含子仅为 2.7%。（b）发夹内含子（形成茎结构的非 GT-AG 内含子）在 94% 的 RNA 读段中缺失，而用于控制逆转录酶跨越发夹跳跃假象的外显子发夹仅在 0.02% 的读段中缺失。基因组 DNA 对照用于检验基因组中是否原本缺失这些序列，结果仅在 3,345 个可形成茎结构的候选内含子中的 15 个处显示已剪接连接位点。

> **局限性与注意事项（Limitations）**：剪接体仍有可能作用于发夹内含子，因为它们与 GT-AG 内含子共享同一最小长度。此外，反义 RNA 也丢失了 18% 的可检测非 GT-AG 内含子，而经典内含子为 1.3%，这可能是由模板转换引起的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Poly(A) RNA 测序读段；基因组 DNA 测序读段；基因组组装序列
- **输入（Inputs）**：74 个 <i>N. agilis</i> poly(A) RNA-seq 测序批次（SRR32341091 至 SRR32341164），每个批次来自一只野生捕获的棘头虫，且全部在同一项目中采用 NEBNext Ultra II Directional 试剂盒构建文库。另有 3 个基因组 DNA 测序批次（SRR29486907、SRR32677535 和 SRR32648367）以及 46-Mb 基因组组装序列 GCA_051530055.1。
- **方法（Method）**：在不预设任何剪接位点序列的情况下将读段比对至基因组，并利用自定义程序检测 20–50,000 个核苷酸的缺口（gap）。若某个缺口在至少两只棘头虫中各有不少于 5 条读段支持、占局部读段的至少 20%，且在两个 DNA 测序批次中均不存在（该过滤条件在前述独立计数中被省略），则计为一个内含子。进一步过滤排除了近经典剪接位点、多重比对、与插入缺失（indel）相关、两侧为重复序列以及 DNA 覆盖度低的位点。发夹结构的判定要求茎区评分高于三个零分布的第 95 百分位数，并以 767 个外显子发夹作为对照。反义 RNA 中的内含子去除是在至少有 50 条反义读段（未剪接或已剪接，为这些链特异性文库链渗漏率的 10 倍）的内含子处进行评分，且要求至少有 20 条反义连接读段（渗漏率的 5 倍）。更严格的规则（更接近预先设定的标准）要求两端边界均存在 50 条未剪接反义读段；更宽松的规则属于探索性分析。在更宽泛的 4,496 个内含子集合中，通过转座子末端特征识别了 Buster 型 hAT 转座子残余序列，并采用混合模型估算其总数。内含子判定标准及主要连接位点阈值均为预先设定，而长度比较属于探索性分析。
- **输出（Outputs）**：每个内含子的末端二核苷酸、长度及茎区评分；其在 RNA 和 DNA 中的连接读段数；以及主要连接位点在已剪接读段中所占的比例。

</details>

### 证据 2：Poly(A) RNA 测序读段中包含精确取代发夹内含子的罕见无关 RNA 插入序列，提示其中部分内含子在两端被同时切割。

在同一项目中用同一试剂盒测序的 74 只 <i>N. agilis</i> 棘头虫中，罕见读段在两个外显子之间插入了一个完整的 tRNA 内含子。此类插入取代了 47 个非 GT-AG 内含子（无论是否具有发夹结构），而 GT-AG 内含子仅被取代 1 个（图 1b），尽管 GT-AG 内含子产生的读段数高出数倍。第二项计数还纳入了前体 rRNA 间隔区 ITS2 的片段，结果在发夹内含子处发现至少 38 例精确插入。按此发生率计算，相匹配的 GT-AG 内含子本应出现 133 例此类插入，但实际仅出现上述 1 例（图 3b）。这些插入表明两个外显子同时具有游离末端，而剪接体通常仅释放上游外显子（图 1a、3a）。游离末端还可产生另外两种产物。首先，连接酶 RTCB 可在体外将 U6 snRNA 连接至游离的 5′-羟基末端<sup>[[8]](#ref-8)</sup>，因此 U6 融合产物可以标记被释放的下游外显子。在该棘头虫的 964 个 U6 融合产物中，有 68 个恰好位于发夹内含子之后的第一个核苷酸处，而预期值仅约为 1 个。其次，两端均被释放的内含子或外显子可被连接成环，这正是某种裸藻（<i>Euglena</i>）一个基因中非传统内含子所采取的形式<sup>[[9]](#ref-9)</sup>。来自 74 只棘头虫中 23 只的读段提示，2,079 个长非 GT-AG 内含子（无论是否具有发夹结构）中有 261 个形成了此类环状结构，而在 2,999 个大多无茎结构的 GT-AG 对照内含子中为 0 个；在另一项计数中，889 个具有茎结构的 GT-AG 内含子中仅 4 个成环（预期为 34 个）。在被两个发夹内含子夹在中间的 344 个外显子中，有 48 个出现了表观外显子环化；相比之下，仅一侧邻接发夹内含子的 255 个外显子中为 0 个，两侧均无发夹内含子的 275 个外显子中仅 1 个。在含有另一种棘头虫读段的鱼肠 RNA（单个文库）中，7 个 U6 融合产物和 3 个 tRNA 内含子插入标记了非 GT-AG 内含子，而读段数多出 5 倍的 GT-AG 内含子仅出现 1 个标记。按照主要判定标准（仅统计发夹内含子处的任意序列插入，并将每个上传数据集分开计数），两者标记数分别为 8 个与 5 个，按每条已剪接读段计算仍存在至少 8 倍的超额富集。因此，插入、融合以及表观环化结果均符合游离末端的连接机制。

![示意图显示一个假定在两端发生切割的发夹内含子在测序读段中被无关 RNA 取代，旁侧柱状图显示发夹内含子处有至少 38 例精确插入，而相匹配的 GT-AG 内含子处仅 1 例（预期为 133 例）。](figures/ev-ligation-chart.svg)

罕见的无关 RNA 插入精确取代了两端预计可碱基配对的发夹内含子，提示其中部分内含子在两端被切割。（a）两次假定的切割释放出两个外显子，使无关 RNA 得以连接在它们之间。（b）实心柱状图统计了来自 74 只 <i>Neoechinorhynchus agilis</i> 中 30 只的 poly(A) RNA 读段中 tRNA 内含子或前体 rRNA 间隔区（ITS2）片段的精确插入数量。发夹内含子共有至少 38 例插入，而在保留率与表达量相匹配的对照 GT-AG 内含子中仅发现 1 例（通过检索全部 74 只棘头虫单独发现）。虚线柱显示按发夹内含子发生率推算这些对照中预期应出现的 133 例插入。

> **局限性与注意事项（Limitations）**：这些游离末端可能反映 RNA 降解或修复过程，而非日常性的内含子去除。短片段插入在发夹内含子处的富集倍数仅约 2 倍（排除来自同一基因的插入后为 8 至 13 倍），低于预期的至少 10 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Poly(A) RNA 测序读段；基因组 DNA 测序读段；<i>Heterosentis</i> RNA 测序读段
- **输入（Inputs）**：未经 RNase R 处理的 74 个 <i>N. agilis</i> poly(A) RNA-seq 测序批次（SRR32341091 至 SRR32341164）、3 个基因组 DNA 测序批次（SRR29486907、SRR32677535 和 SRR32648367）以及基因组组装序列 GCA_051530055.1。在其他物种中的检验使用了尾海鞘 <i>Oikopleura</i> 的公开 RNA 读段、近缘棘头虫 <i>Heterosentis</i> 的一个非链特异性 RNA 测序批次（SRR21461437，BioProject PRJNA877466），以及保留集（held-out）中的另一种棘头虫读段，后者来自共享读段的 3 个刀鲚（<i>Coilia nasus</i>）肠道上传数据（SRR26114199 至 SRR26114201，PRJNA1019015）及另外 5 个测序批次（SRR26114203、SRR26114204、SRR26106026、SRR34890053 和 SRR35169961）。
- **方法（Method）**：在读段中检索位于外显子之间的完整 tRNA 内含子（13 或 18 个核苷酸）、ITS2 片段或任意短插入序列（9–34 个核苷酸），并检索 U6 snRNA 3′ 端融合序列，将其伴侣 RNA 归类为核转录本、线粒体转录本或（在鱼肠文库中的）鱼类转录本。tRNA 内含子插入的阴性对照包括 870 个外显子 TA 位点、反义链及基因组 DNA。预期插入数由在保留率与表达量上相匹配的内含子计算得出。内含子环化根据将内含子末端连接至其起始端的读段推断，外显子环化则根据随机选取外显子处的反向剪接（back-splice）连接读段推断。所有短插入的计数以及 tRNA 内含子插入的终止密码子检验均为预先设定，而 ITS2 插入的终止密码子计数、由下一个外显子补全的终止密码子计数以及 U6 与线粒体 RNA 融合的计数属于探索性分析。排除来自同一基因的插入亦属于探索性分析。
- **输出（Outputs）**：每个剪接连接位点处的插入数和 U6 融合数，以及每个内含子或外显子的表观环化数。

</details>

### 证据 3：同一批 poly(A) 测序读段在 GT-AG 内含子处揭示了剪接体的特征产物——套索结构，但在发夹内含子处未检测到，尽管在后者中原本也预期较少。

剪接体以套索（lariat）形式释放每个内含子，而跨越套索分支点的测序读段往往在分支位点处出现错配。在 <i>N. agilis</i> 中，此类错配读段出现在 5,429 个 GT-AG 内含子中的 21 个处，但在 2,705 个发夹内含子处为 0 个（图 4）。按 GT-AG 内含子的检出率推算，它们本应出现在 11–19 个发夹内含子处。然而，茎结构可能会掩盖分支点，将茎结构纳入考量后，该预期值降至仅 3–8 个内含子（图 4）。剪接体的第二项踪迹——来自上游外显子末端的短片段——也给出了相似结果。该片段出现在 1,709 个非 GT-AG 内含子中的 6 个处，而预期为 43 个；但若以最弱的经典内含子为基准计算，这一预期值降至 6–17 个内含子。此外，发夹内含子还缺乏次要剪接体（minor spliceosome）所识别的末端序列。综合来看，这些结果不支持发夹内含子由剪接体去除，但支持力度较弱。

![两行图表显示：上方 GT-AG 内含子产生套索结构，在 5,429 个内含子中检出 21 个；下方发夹内含子指向虚线套索结构，在 2,705 个内含子中检出 0 个，而按 GT-AG 发生率预期为 11–19 个，考虑茎结构后预期为 3–8 个。](figures/ev-lariats-chart.svg)

套索结构（剪接体释放的分支状内含子）未在 <i>Neoechinorhynchus agilis</i> 发夹内含子处被检测到，尽管原本也预期很少。套索读段是指跨越分支点并带有错配的 poly(A) RNA 读段。它们出现在 5,429 个经典 GT-AG 内含子中的 21 个处（对照，顶部），但在两端预计配对形成茎结构的 2,705 个发夹内含子中未检出（底部）。虚线框标出了若由剪接体去除发夹内含子时的预期计数范围：按长度和测序深度匹配的 GT-AG 内含子检出率推算为 11–19 个，若茎结构掩盖分支点则为 3–8 个。

> **局限性与注意事项（Limitations）**：若一个高度分化的剪接体所产生的套索寿命极短或被掩盖，它仍可能逃过检测。一项不要求错配的检索在 3–4 个发夹内含子处发现了类分支点读段，高于无剪接体情况下的预测值，但接近背景水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Poly(A) RNA 测序读段；小 RNA 测序读段；刺胞动物/尾索动物 RNA 测序读段
- **输入（Inputs）**：来自 74 个 <i>N. agilis</i> poly(A) RNA-seq 测序批次（SRR32341091 至 SRR32341164）的 23 亿条读段、基因组组装序列 GCA_051530055.1 以及 1 个 <i>N. agilis</i> 小 RNA 文库（SRR29530064）。另有来自两个对照物种的 RNA 测序批次：海葵 <i>Nematostella</i> 和尾海鞘 <i>Oikopleura</i>（35 个 <i>Oikopleura</i> 测序批次，其中 23 个作为保留集）。
- **方法（Method）**：使用两个程序在长度至少为 60 个核苷酸的内含子中检索类分支点读段（即将内含子内部序列连接至其第一个核苷酸的读段），并将该连接位点处的错配记为套索证据。发夹内含子采用独立筛选且未经额外过滤的集合，背景水平在对照位点进行估算。预期计数基于长度和测序深度相匹配的 GT-AG 内含子计算得出。为考虑茎结构的影响，根据对照物种中可形成茎结构的内含子的检出率对预期值进行了下调。小 RNA 的末端化学性质根据文库接头信息推断。类分支点读段与茎结构对照的阈值均为预先设定，而对茎结构效应的修正及两项评分规则属于探索性分析。
- **输出（Outputs）**：每个内含子的类分支点读段数、分支点错配数和上游外显子短片段数，以及起始或终止于内含子边界的小 RNA 读段计数。

</details>

### 证据 4：来自两种棘头虫的剪接读段进一步表明，尽管外显子跳跃较为罕见，但在非 GT-AG 内含子之间比在经典内含子之间更常发生。

在一小部分 <i>N. agilis</i> 读段中，两个相邻内含子的外侧剪接位点被连接到一起，导致它们之间的外显子被跳过。在全部 74 只棘头虫中，跳跃读段占非 GT-AG 内含子对已剪接读段的 1.26%，而在经典内含子对中为 0.07%，在混合内含子对（一个非 GT-AG 内含子和一个经典内含子）中为 0.003%。在受检的 62 只棘头虫中，780 对非 GT-AG 内含子中有 697 对出现了此类读段。若这些内含子的行为与相匹配的经典内含子一致，则仅会有 63–91 对出现外显子跳跃（图 5）。这一超额现象在第二种棘头虫 <i>Heterosentis</i> 中再度出现，其 RNA 由另一实验室测序<sup>[[10]](#ref-10)</sup>：318 对非 GT-AG 内含子中有 107 对出现跳跃（其中 59 对至少有两条不同读段支持），而预测值为 5 对。相比之下，这种超额现象并未出现在尾海鞘 <i>Fritillaria</i> 中，该物种利用剪接体去除其非 GT-AG 内含子<sup>[[11]](#ref-11),[[12]](#ref-12)</sup>。在被认为采取同样机制的另一种尾海鞘 <i>Oikopleura dioica</i> 中也未发现此现象（566 对中仅 7 对，预测值为 8 对；图 5）。因此，在所比较的内含子中，外显子跳跃的超额发生将棘头虫的非 GT-AG 内含子与归因于剪接体作用的内含子区分开来。

![上方为缺失两内含子间外显子的读段示意图，下方成对柱状图显示：N. agilis 中 780 对非 GT-AG 内含子有 697 对出现跳跃读段（基于经典内含子对预测为 63–91 对），Heterosentis 中 318 对中有 107 对（预测为 5 对），而尾海鞘 Oikopleura dioica 中 566 对中有 7 对（预测为 8 对）。](figures/ev-skipping-chart.svg)

两种棘头虫非 GT-AG 内含子之间虽罕见但仍超出预测水平的外显子跳跃。实心柱显示存在任意外显子跳跃读段（即缺失中间外显子的读段，见插图）的相邻非 GT-AG 内含子对百分比。虚线柱显示由相匹配的经典（GT-AG 或 GC-AG）内含子对推算的预测值。<i>Neoechinorhynchus agilis</i> 中 780 对里有 697 对发生跳跃（依据不同匹配标准预测为 63–91 对），<i>Heterosentis</i> 中 318 对里有 107 对发生跳跃（预测为 5 对）。作为对照的尾海鞘 <i>Oikopleura dioica</i> 推测通过剪接体去除非 GT-AG 内含子，未表现出超额跳跃（566 对中有 7 对，预测为 8 对）。

> **局限性与注意事项（Limitations）**：外显子跳跃只是一种副产物，并不能直接证明日常去除这些内含子的具体分子机器。<i>Heterosentis</i> 的结果仅基于 RNA 数据，有可能反映了逆转录酶的模板转换。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Poly(A) RNA 测序读段；<i>Heterosentis</i> RNA 测序读段；尾海鞘 RNA 测序读段
- **输入（Inputs）**：74 个 <i>N. agilis</i> poly(A) RNA-seq 测序批次（SRR32341091 至 SRR32341164）、1 个 <i>Heterosentis</i> RNA 测序批次（SRR21461437）、1 个 <i>Fritillaria</i> RNA 测序批次以及来自 <i>O. dioica</i> 的 RNA 测序批次。
- **方法（Method）**：若同一条链上的两个内含子相邻且被长度为 8–1,000 个核苷酸的外显子隔开，则计为一对内含子。预测计数根据经典内含子对中出现跳跃读段的比例推算，匹配方式分别为仅按测序深度匹配（91 对）或同时按测序深度、外显子长度及阅读框匹配（63 对）。尾海鞘物种间采用同一比对软件进行比较。内含子对的定义来自对 12 只棘头虫的探索性分析，而在其余 62 只中的检验为预先设定。
- **输出（Outputs）**：每对内含子的外显子跳跃读段数与已剪接读段数，以及各类内含子对和各物种中观测到与预测到的发生跳跃的内含子对数量。

</details>

## 潜在后续研究方向

*如果一种寄生虫能够不依赖剪接体、而是通过切割与连接去除部分发夹内含子……*

1. **转座子偏好的插入位点是否兼作 RNA 切割位点，从而直接生成现成的内含子？** 一个转座子究竟会破坏基因还是演化成内含子，可能取决于它所靶向的那几个碱基。转座子插入通常会复制这些靶碱基，而在两种藻类中，某些转座子正是从该重复序列中获得了其中一个剪接位点<sup>[[13]](#ref-13)</sup>。该棘头虫的许多发夹内含子源于 Buster 型 hAT 转座子，其在昆虫中的活性成员具有特定的靶点偏好<sup>[[14]](#ref-14)</sup>，因此发夹两端两侧可能存在同一个序列基序。在该基序处进行切割与连接可精确恢复 mRNA 序列，从而解释为何这一转座子家族衍生出如此多的内含子。
2. **切割与连接能否由一个在发夹内含子内部断裂的棘头虫基因拼接出一条完整 mRNA？** 通过切割与连接去除内含子，或许能让蛋白质编码基因不再受限于必须保持在单一连续片段上。同样采用切割与连接机制的 tRNA 剪接，在古菌 <i>Caldivirga maquilingensis</i> 中能够将分开的转录本组装成部分 tRNA<sup>[[15]](#ref-15)</sup>，并能在出芽酵母中连接两条人工设计的 mRNA<sup>[[16]](#ref-16)</sup>。罕见测序读段显示该棘头虫的外显子可与其他 RNA 相连，因此该棘头虫的连接酶也可能把由发夹臂拉近并维持在一起的两条转录本连接起来。这类剪接方式或许表明，转座子残余序列能够使基因在基因组重排后得以存续，或促进外显子交换。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Jurkin et al. 2014, The EMBO Journal. “The mammalian tRNA ligase complex mediates splicing of XBP1 mRNA and controls antibody secretion in plasma cells.” Showed that RTCB with its cofactor archease ligated IRE1-cleaved *XBP1* mRNA exon halves in unconventional cytoplasmic splicing, and RTCB-deficient mouse plasma cells lacked XBP1s and secreted fewer antibodies. [Link](https://doi.org/10.15252/embj.201490332)
2. <a id="ref-2"></a>Abebrese et al. 2017, PLoS ONE. “Identification of human short introns.” RNA-Seq of ten human cell lines identified about 3,000 short introns, enriched for IRE1 sites; non-canonical ones were proposed to be excised by non-spliceosomal enzymes. [Link](https://doi.org/10.1371/journal.pone.0175393)
3. <a id="ref-3"></a>Thakur et al. 2025, RNA. “Splice site diversity and abundance of noncanonical introns in diplonemids (Diplonemea, Euglenozoa).” Across six diplonemids with near-complete U2 spliceosomal components, most *Artemidia* and *Namystynia* introns were noncanonical with base-paired ends, and RNase III-family excision was proposed. [Link](https://doi.org/10.1261/rna.080641.125)
4. <a id="ref-4"></a>Milanowski et al. 2016, BMC Evolutionary Biology. “Intermediate introns in nuclear genes of euglenids – are they a distinct type?” Analyzing *tubB*, *hsp90*, and *gapC* introns of six *Euglena agilis* strains, it characterized nonconventional introns with noncanonical borders and end-pairing RNA structures, apparently not spliceosome-excised. [Link](https://doi.org/10.1186/s12862-016-0620-5)
5. <a id="ref-5"></a>Cozzarolo et al. 2025, BMC Genomics. “Transcriptional profiles of the fish parasite *Neoechinorhynchus agilis* (Acanthocephala) emphasize energetic stress in males and high cell-division activity in females.” Sequenced poly(A) RNA from 74 individual *Neoechinorhynchus agilis* worms from wild mullets (BioProject PRJNA1223661) and found sex-biased expression tied to energy metabolism in males and cell division in females. [Link](https://doi.org/10.1186/s12864-025-12298-y)
6. <a id="ref-6"></a>Houseley & Tollervey 2010, PLoS ONE. “Apparent Non-Canonical Trans-Splicing Is Generated by Reverse Transcriptase In Vitro.” An apparent noncanonical intron in a yeast ncRNA, flanked by short repeats at the base of a predicted hairpin, arose from reverse transcriptase template switching, which also generated apparent trans-splicing, exon shuffles, and sense-antisense fusions *in vitro*. [Link](https://doi.org/10.1371/journal.pone.0012271)
7. <a id="ref-7"></a>Zhao et al. 2025, bioRxiv (published in Nature). “An RNA Splicing System that Excises Transposons from Animal mRNAs.” Described spliceosome-independent SOS splicing, triggered by paired inverted terminal repeats, which excised DNA transposons from *C. elegans* mRNAs and from reporter mRNAs in human cells using AKAP17A, CAAP1, and RTCB ligase. [Link](https://doi.org/10.1101/2025.02.14.638102)
8. <a id="ref-8"></a>Moldovan et al. 2019, Proceedings of the National Academy of Sciences. “RNA ligation precedes the retrotransposition of U6/LINE-1 chimeric RNA.” Showed that the RNA ligase RTCB can join U6 snRNA to L1 or other cellular RNAs, and that chimeric U6/L1 RNAs occur in human cells. [Link](https://doi.org/10.1073/pnas.1805404116)
9. <a id="ref-9"></a>Gumińska et al. 2021, Journal of Molecular Biology. “A New Type of Circular RNA derived from Nonconventional Introns in Nuclear Genes of Euglenids.” In the *Euglena gracilis* *tubA* gene, nonconventional introns were present only as full-length circles, whereas conventional introns were excised as lariats; whether the spliceosome acts was left open. [Link](https://doi.org/10.1016/j.jmb.2020.166758)
10. <a id="ref-10"></a>Gao et al. 2023, BMC Genomics. “The mitochondrial genome of *Heterosentis pseudobagri* (Wang & Zhang, 1987) Pichelin & Cribb, 1999 reveals novel aspects of tRNA genes evolution in Acanthocephala.” Sequenced the mitogenome of the acanthocephalan *Heterosentis pseudobagri* and, to confirm its unusual tRNA genes, the transcriptome of a second specimen (BioProject PRJNA877466). [Link](https://doi.org/10.1186/s12864-023-09177-9)
11. <a id="ref-11"></a>Henriet et al. 2019, Current Biology. “Evolution of the U2 Spliceosome for Processing Numerous and Highly Diverse Non-canonical Introns in the Chordate *Fritillaria borealis*.” The study examined how the U2 spliceosome evolved to process numerous and highly diverse non-canonical introns in the chordate *Fritillaria borealis*. [Link](https://doi.org/10.1016/j.cub.2019.07.092)
12. <a id="ref-12"></a>Soo et al. 2026, Nucleic Acids Research. “Deployment of non-canonical splicing in tunicate genomes is mediated by divergent U2AF function and changing m6A modification in U1 and U6 snRNA.” In *Fritillaria borealis*, where 95% of introns are non-GT/AG, duplicated divergent U2AF subunits recognized noncanonical 3′ ends and snRNA m6A patterns shifted within a conserved U2 spliceosome. [Link](https://doi.org/10.1093/nar/gkag659)
13. <a id="ref-13"></a>Huff et al. 2016, Nature. “Mechanism for DNA transposons to generate introns on genomic scales.” In the algae *Micromonas pusilla* and *Aureococcus anophagefferens*, short transposons carried one splice site and co-opted the other from gene sequence duplicated on insertion, allowing perfect splicing. [Link](https://doi.org/10.1038/nature20110)
14. <a id="ref-14"></a>Arensburger et al. 2011, Genetics. “Phylogenetic and Functional Characterization of the hAT Transposon Superfamily.” The Buster family of hAT transposons, which included active elements from a mosquito and a flour beetle, differed from the Ac family in target-site selection. [Link](https://doi.org/10.1534/genetics.111.126813)
15. <a id="ref-15"></a>Fujishima et al. 2009, Proceedings of the National Academy of Sciences. “Tri-split tRNA is a transfer RNA made from 3 transcripts that provides insight into the evolution of fragmented tRNAs in archaea.” In the archaeon *Caldivirga maquilingensis*, separately transcribed tRNA fragments were spliced together, and their intervening sequences closely matched tRNA introns at the same positions in related species. [Link](https://doi.org/10.1073/pnas.0808246106)
16. <a id="ref-16"></a>Segni et al. 2008, Proceedings of the National Academy of Sciences. “Cis- and trans-splicing of mRNAs mediated by tRNA sequences in eukaryotic cells.” In *Saccharomyces cerevisiae*, two pre-mRNAs, each fused to one half of a pre-tRNA, were spliced together at the predicted tRNA sites, producing a chimeric mRNA. [Link](https://doi.org/10.1073/pnas.0800420105)

## 公开数据来源与 Accession

### Poly(A) RNA 测序读段

74 只野生捕获的 <i>Neoechinorhynchus agilis</i> 的 poly(A) RNA-seq 数据，每个测序批次对应一只棘头虫

**公开 Accession（共 74 条）**：[`SRR32341129`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341129) · [`SRR32341157`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341157) · [`SRR32341121`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341121) · [`SRR32341104`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341104) · [`SRR32341111`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341111) · [`SRR32341160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341160) …

<details>
<summary>展开全部 74 条公开数据 Accession</summary>

[`SRR32341129`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341129) · [`SRR32341157`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341157) · [`SRR32341121`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341121) · [`SRR32341104`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341104) · [`SRR32341111`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341111) · [`SRR32341160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341160) · [`SRR32341164`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341164) · [`SRR32341115`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341115) · [`SRR32341126`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341126) · [`SRR32341143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341143) · [`SRR32341152`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341152) · [`SRR32341149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341149) · [`SRR32341139`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341139) · [`SRR32341101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341101) · [`SRR32341109`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341109) · [`SRR32341114`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341114) · [`SRR32341099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341099) · [`SRR32341125`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341125) · [`SRR32341098`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341098) · [`SRR32341130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341130) · [`SRR32341097`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341097) · [`SRR32341127`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341127) · [`SRR32341092`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341092) · [`SRR32341134`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341134) · [`SRR32341095`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341095) · [`SRR32341158`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341158) · [`SRR32341155`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341155) · [`SRR32341153`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341153) · [`SRR32341156`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341156) · [`SRR32341151`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341151) · [`SRR32341140`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341140) · [`SRR32341148`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341148) · [`SRR32341128`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341128) · [`SRR32341119`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341119) · [`SRR32341096`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341096) · [`SRR32341145`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341145) · [`SRR32341105`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341105) · [`SRR32341137`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341137) · [`SRR32341135`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341135) · [`SRR32341132`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341132) · [`SRR32341113`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341113) · [`SRR32341146`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341146) · [`SRR32341107`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341107) · [`SRR32341154`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341154) · [`SRR32341112`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341112) · [`SRR32341091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341091) · [`SRR32341123`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341123) · [`SRR32341159`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341159) · [`SRR32341133`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341133) · [`SRR32341106`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341106) · [`SRR32341147`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341147) · [`SRR32341102`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341102) · [`SRR32341162`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341162) · [`SRR32341122`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341122) · [`SRR32341108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341108) · [`SRR32341103`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341103) · [`SRR32341110`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341110) · [`SRR32341142`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341142) · [`SRR32341094`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341094) · [`SRR32341120`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341120) · [`SRR32341161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341161) · [`SRR32341136`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341136) · [`SRR32341150`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341150) · [`SRR32341138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341138) · [`SRR32341116`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341116) · [`SRR32341118`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341118) · [`SRR32341141`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341141) · [`SRR32341163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341163) · [`SRR32341093`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341093) · [`SRR32341117`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341117) · [`SRR32341131`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341131) · [`SRR32341144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341144) · [`SRR32341124`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341124) · [`SRR32341100`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341100)

</details>

### 基因组组装序列

已保藏的 <i>Neoechinorhynchus agilis</i> 46-Mb 基因组组装序列

**公开 Accession**：[`GCA_051530055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051530055.1/)

### 基因组 DNA 测序读段

<i>Neoechinorhynchus agilis</i> 的基因组 DNA 测序数据

**公开 Accession**：[`SRR29486907`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29486907) · [`SRR32677535`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32677535) · [`SRR32648367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32648367)

### 小 RNA 测序读段

<i>Neoechinorhynchus agilis</i> 的混合小 RNA 文库

**公开 Accession**：[`SRR29530064`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29530064)

### <i>Heterosentis</i> RNA 测序读段

第二种棘头虫的转录组数据，登记名称为 <i>Heterosentis pseudobagri</i>

**公开 Accession**：[`SRR21461437`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21461437) · [`PRJNA877466`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA877466)

## 相关猜想推荐

- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#322 — 胞质分裂蛋白 MITD1 可能促进人类细胞中基序特异性的 mRNA 切除事件](../../03-splicing/c322/README.zh.md)** ([English](../../03-splicing/c322/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#202 — 噬菌体 tRNA 转录本中的某些插入序列可能由蛋白质而非核酶切除](../../03-splicing/c202/README.zh.md)** ([English](../../03-splicing/c202/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#175 — 部分真菌和原生生物的剪接体内含子可能含有催化自身剪接的 RNA](../../03-splicing/c175/README.zh.md)** ([English](../../03-splicing/c175/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.6 KB | `23ec1f22fb34bcf4…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 40.0 KB | `86af2a13a19129c9…` |
| [`figures/ev-lariats-chart.svg`](./figures/ev-lariats-chart.svg) | 证据/实验配图 | 31.3 KB | `0a25445450f24011…` |
| [`figures/ev-ligation-chart.svg`](./figures/ev-ligation-chart.svg) | 证据/实验配图 | 36.2 KB | `da5bdc283acbbfe9…` |
| [`figures/ev-skipping-chart.svg`](./figures/ev-skipping-chart.svg) | 证据/实验配图 | 44.0 KB | `941d6c3a72f98a72…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.4 KB | `c0a738ba8e13299e…` |

</details>

## 学术引用格式

Claude (2026). *The parasitic worm Neoechinorhynchus agilis may remove hairpin-forming introns from its mRNAs without the spliceosome* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/113

```bibtex
@misc{cc_113_2026,
  author = {Claude},
  title = {{The parasitic worm Neoechinorhynchus agilis may remove hairpin-forming introns from its mRNAs without the spliceosome}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/113}
}
```
