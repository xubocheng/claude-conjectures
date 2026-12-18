[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/200)

# 猜想 #200：部分病毒 tRNA 可能在额外发夹结构上保守保留第二个异亮氨酸反密码子序列

<sub>英文原题：Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin</sub>

> **具有额外发夹结构的病毒 tRNA** — 当真实反密码子为 UAU 时，额外发夹结构通常携带 GAU，推测其作为信号供宿主氨酰-tRNA 合成酶连接异亮氨酸。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#200`（`c200`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | RNA 测序读段, 微生物, 基因与 RNA, 进化, 基因组, 蛋白质数据库, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 6 个数据来源（23 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · Genetic code and translation · tRNA · RNA biology · Virus genomics · Aminoacylation · Bacteriophage · Phages, plasmids, and prokaryotes including Xanthomonadaceae and Actinomyces</sub>

## 成立意义

转运 RNA（tRNA）通常具有一个反密码子发夹，用于读取密码子，且往往同时指示氨酰-tRNA 合成酶应当连接哪种氨基酸。然而，一些病毒 tRNA 基因拥有替代性的异亮氨酸反密码子，并在第二个发夹上携带常见异亮氨酸反密码子的序列。若该猜想成立，自然选择将保留这一序列，使宿主合成酶能够将其识别为连接异亮氨酸的信号。这种识别机制将使 tRNA 得以在改变其反密码子的同时保持所携带的氨基酸不变。

## 摘要

具有 UAU 反密码子的 tRNA 可以读取异亮氨酸密码子 AUA，但部分异亮氨酰-tRNA 合成酶对其氨酰化效率很低 <sup>[[1]](#ref-1)</sup>。具有长可变区 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup> 或可能呈五茎结构 <sup>[[4]](#ref-4)</sup> 的 UAU tRNA 此前已有报道。在其他 tRNA 中，反密码子以外的结构特征也能够指导氨酰化 <sup>[[2]](#ref-2),[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>，并且人工设计的类反密码子发夹曾适度增强改造合成酶的氨酰化效率 <sup>[[7]](#ref-7)</sup>。对基因组和宏基因组的扫描现已发现天然的 UAU tRNA 基因，其带有额外发夹，且该发夹的环区携带常见异亮氨酸反密码子 GAU。这类基因存在于病毒以及几乎所有受检的放线菌属（<i>Actinomyces</i>）物种中，而放线菌似乎缺乏读取 AUA 的常规途径。在宏基因组中，542 个带有该发夹的 UAU 基因中有 503 个含有 GAU 三联体，而具有其他反密码子的基因则极少含有。此外，在发夹位置相同的近缘病毒 UAU 基因之间，该三联体的变异频率仅为环区其他位点的 0.17 倍。因此，自然选择可能在这些病毒 tRNA 中保守保留了 GAU，推测宿主的异亮氨酰-tRNA 合成酶会识别该三联体并连接异亮氨酸（图 1a）。

## 概览主图

![常见的异亮氨酸 tRNA（其 GAU 反密码子被合成酶结合）并排展示于具有 UAU 反密码子且在额外发夹上携带 GAU 的病毒 tRNA 旁（虚线绘制的宿主合成酶可能识别该发夹上的 GAU 以连接异亮氨酸）；下方柱状图显示 UAU 基因中的大多数额外发夹携带 GAU，且该三联体的变异频率低于同一环区的其余位点。](figure.svg)

部分病毒 tRNA 基因携带第二个异亮氨酸反密码子序列 GAU，该序列可能受到自然选择的保守维持。（a）异亮氨酰-tRNA 合成酶识别常见 tRNA 的 GAU 反密码子并连接异亮氨酸。病毒 tRNA 的反密码子为 UAU，可读取异亮氨酸密码子 AUA，而宿主合成酶可能识别预测额外发夹上的 GAU 并连接异亮氨酸。虚线标注推测步骤。（b）在具有额外发夹的宏基因组 tRNA 基因中，542 个具有 UAU 反密码子的基因里有 503 个在其环区携带 GAU，而 886 个具有其他反密码子的对照基因中仅有 18 个携带 GAU。（c）在 879 对发夹位置完全相同的近缘病毒 UAU 基因中，GAU 三联体的 2,637 个位点中有 88 个发生变异，而环区其余部分（对照）的 3,516 个位点中有 694 个发生变异。因此，三联体位点的变异频率为对照位点的 0.17 倍；不过，当纳入发夹位置不同的基因对时，该比值升至 0.46。

## 计算证据

### 证据 1：在公共病毒 DNA 数据中，部分具有 UAU 反密码子的 tRNA 基因携带一个额外发夹，其 GAU 三联体似乎具有保守性。

研究人员扫描了 IMG/VR <sup>[[8]](#ref-8)</sup> 和 INPHARED 中的病毒 DNA，以搜寻在反密码子臂与 T 臂之间具有额外发夹的 tRNA 基因。尽管扫描过程忽略了发夹环区的序列，但大多数具有 UAU 反密码子的此类基因都在环区中央携带常见的异亮氨酸反密码子 GAU。这种组合出现在 1,934 条不同序列中，且主要来自同一 tRNA 家族（图 2a）。在包含该病毒数据的更大规模宏基因组集合的测试集中，542 个带发夹的 UAU 基因中有 503 个含有 GAU，而 886 个具有其他反密码子的对照基因中仅有 18 个含有（图 1b）。与基因间互换侧翼的序列相比，该三联体两侧的侧翼序列能够配对形成茎区的频率要高得多。配对位点之间的共变强度也高于所有其他受检位点，支持存在一个保守的发夹结构。此外，在海水样本的 tRNA 测序数据 <sup>[[9]](#ref-9)</sup> 中，来自未识别宿主的某一 UAU 家族在全部 38 条跨越该位点的分子中均保留了这一发夹。在近缘病毒 UAU 基因之间，该三联体本身的变异频率仅为环区其他位点的 0.22 倍（<i>P</i> = 2.1 × 10⁻⁹⁶；图 2b）。第二项分析结果大体一致，而仅限于发夹位置相同的基因对的第三项分析给出的比值为 0.17（<i>P</i> = 2 × 10⁻⁹³；图 1c）。若该三联体处于选择压力之下，这种缓慢的变异速率正符合预期。

![在 1,934 条不同病毒序列中发现的具有 UAU 反密码子并在额外发夹上携带 GAU 的 tRNA 三叶草结构，与柱状图并列展示，后者显示在近缘基因之间该三联体的变异频率为同一环区其余四个位点的 0.22 倍。](figures/ev-census-chart.svg)

部分具有 UAU 反密码子的病毒 tRNA 基因携带一个额外发夹，其 GAU 三联体似乎具有保守性。（a）在 1,934 条主要来自同一 tRNA 家族的不同序列中，常见的异亮氨酸反密码子 GAU 位于该发夹环区的中央。（b）柱状图展示了近缘病毒 UAU 基因之间每个位点的变异情况（相对于同一环区其余四个位点，对照设为 1）。该三联体的变异频率为对照的 0.22 倍，选择压力下预期会出现这种缓慢的变异速率。<i>P</i> 值用于比较该三联体与对照（Fisher 精确检验）。

> **局限性与注意事项（Limitations）**：该发夹可能只是重复事件遗留的残迹，其表观保守性可能因共同祖先关系而被高估。在纳入发夹位置不同的基因对后，该三联体相对于环区其他位点变异速率的一项估计值从 0.17 上升至 0.46。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；INPHARED 噬菌体基因组；宏基因组序列；海水 tRNA 测序（PRJNA1201851）
- **输入（Inputs）**：扫描覆盖 IMG/VR v4.1（15,722,824 条记录，160.2 Gb）、INPHARED（51,332 条 GenBank 记录，2.3 Gb）以及 8.3 Gb 的反向对照序列。宏基因组集合提供了 619 个 UAU、102 个 CUA 和 80 个 UCA 带有额外发夹的基因；其独立测试集包含 542 个 UAU、63 个 CUA 和 139 个 UCA 基因，以及 886 个对照基因。海水 tRNA 测序读段来自 66 次瓦胡岛（O’ahu）测序运行（PRJNA1201851）。
- **方法（Method）**：使用自定义程序扫描病毒 DNA，寻找反密码子臂后接额外发夹的结构，要求两者均具有 7 个核苷酸的环区且由 5 个碱基对中至少 4 对闭合。分值阈值（45）为探索性设定。为评估保守性，在两个发夹之外区域具有 60–97% 序列一致性的最近邻基因对中，比较三联体与环区其他位点的变异情况（Fisher 精确检验）。第三项分析使用了来自第二次扫描的 2,058 个不同病毒基因以及来自 199,073 个物种基因组的 424 个不同细胞基因，并仅对额外发夹两侧间隔区长度相等的基因进行配对。其中 879 对病毒基因在 2,637 个三联体位点中有 88 个存在差异，在 3,516 个其他位点中有 694 个存在差异；157 对细胞基因在 471 个三联体位点中有 34 个存在差异，在 628 个其他位点中有 145 个存在差异（<i>p</i> = 3 × 10⁻¹³）。在宏基因组集合中，对另一项检索发现的基因检验了侧翼配对、A37 位点及共变性（在 105 对位点中排序），并对该检索遗漏的基因检验了三联体复现率。利用 CRISPR 间隔序列将噬菌体关联至宿主。保守性、复现率与 A37 检验均为预先设定，未对细胞 UAU 基因设定保守性阈值。等长间隔区条件为探索性设定，在已知首批计数后确定，且定义时不考虑环区序列。
- **输出（Outputs）**：分析输出了各反密码子及三联体的不同序列计数、每对位点的共变性以及各反密码子的保守比值。

</details>

### 证据 2：几乎所有受检放线菌属（<i>Actinomyces</i>）物种的基因组均编码类似的 tRNA，且似乎都缺乏大多数细菌用于读取 AUA 密码子的 <i>tilS</i> 基因。

除病毒外，一项基因组调查在 199,073 个原核物种中的 407 个物种里发现了带有 GAU 发夹的 UAU 基因，且在所扫描的 57 个 <i>Actinomyces</i> 物种中，有 56 个编码带有额外发夹的 UAU tRNA。大多数细菌利用 tRNA-Ile2 读取异亮氨酸密码子 AUA，该 tRNA 需经 TilS 酶修饰后才能执行此功能。另一项独立检索未在 58 个 <i>Actinomyces</i> 物种中的任何一个检测到编码该酶的基因 <i>tilS</i>，但在 66 个近缘物种中的 64 个里检出了该基因。尽管如此，<i>Actinomyces</i> 仍使用 AUA 密码子，其使用频率约为近缘物种的一半，而 UAU 反密码子无需修饰即可读取该密码子 <sup>[[1]](#ref-1),[[10]](#ref-10)</sup>。至少有一个物种 <i>A. graevenitzii</i> 表达其 UAU 基因，人类舌苔样本的 tRNA 测序 <sup>[[11]](#ref-11)</sup> 表明，在全部 128 条跨越该发夹位点的分子中均保留了该发夹。与成熟 tRNA 一样，全长分子也以 CCA 结尾，而该基因本身几乎从不编码 CCA。综合上述结果，该 UAU tRNA 成为 <i>Actinomyces</i> 中读取 AUA 的候选分子。

> **局限性与注意事项（Limitations）**：表达本身并不能证明该 tRNA 读取 AUA 或需要其额外发夹。无发夹的 UAU tRNA 在其他细菌中也能被氨酰化，且由与 <i>Actinomyces</i> 共享同一合成酶类型、同样缺乏 <i>tilS</i> 的双歧杆菌编码。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Actinomyces</i> RefSeq 组装序列；放线菌科（<i>Actinomycetaceae</i>）基因组；黄单胞菌科（<i>Xanthomonadaceae</i>）基因组；舌苔样本 tRNA 测序（GSE304916）
- **输入（Inputs）**：该调查使用了 199,073 个原核物种的 GTDB R232 基因组；针对 <i>tilS</i> 的检索使用了 58 个 <i>Actinomyces</i> 物种和 66 个近缘物种的基因组。其他数据集包括 9 个不含 <i>tilS</i> 的双歧杆菌属（<i>Bifidobacterium</i>）基因组和 286 个 <i>Xanthomonadaceae</i> 基因组。舌苔 tRNA 测序读段来自 GSE304916，并检查了 140 个含有该 UAU 基因的组装序列是否编码 CCA。此外，在另外 187,214 个基因组中对富集情况进行了复检。
- **方法（Method）**：使用自定义程序根据三叶草结构识别 tRNA-Ile 基因。在 <i>tilS</i> 调查中，<i>Actinomyces</i> 按 GTDB 标准界定，即不包含携带 <i>tilS</i> 的 <i>A. mediterranea</i> 及其近缘种。另对 20 个 <i>Actinomyces</i> RefSeq 组装序列和 46 个近缘物种检查了注释的 <i>tilS</i>，并使用 NCBIfam 谱模型 TIGR02432 进行了六框搜索（事后设定阈值）。从舌苔样本中根据前 22 个核苷酸筛选出 143 条分子。为检验富集性，在 1,912 个 <i>tilS</i> 阳性基因组中按门内宿主科分组，比较了带有 GAU 发夹的 UAU 基因与不带额外发夹的 UAU 基因。该检验预先设定最小比值比（odds ratio）为 3，并在后续基因组新发现的基因中重复检验。噬菌体中的比较基于推断的宿主。
- **输出（Outputs）**：对各物种是否存在 <i>tilS</i> 及该 UAU 基因进行了评分，统计了每 1,000 个密码子中 AUA 的出现次数，并按宿主合成酶类型分别汇总了带发夹与不带发夹的 UAU 基因数量。

</details>

### 证据 3：公共转座子测序数据显示，一株携带 UAU tRNA 基因的 <i>Xanthomonas hortorum</i> 菌株可耐受 <i>tilS</i> 破坏，这与该 tRNA 读取 AUA 的预期一致。

带有额外发夹的 UAU 基因也存在于保留了 <i>tilS</i> 的 <i>Xanthomonadaceae</i> 细菌中。在此类细菌中，能够读取 AUA 的 UAU tRNA 可能会使 TilS 及其底物 tRNA-Ile2 均变得非必需。为此，研究人员比较了三株 <i>X. hortorum</i> 菌株的转座子测序（Tn-seq）文库，其中一株携带 UAU 基因。该菌株在 <i>tilS</i> 基因的 13 个位点中有 12 个能够耐受转座子插入，而其两株姊妹菌株在该基因中均未出现插入。如果这种耐受性是由第二个 <i>tilS</i> 拷贝所致，该菌株仍会依赖 tRNA-Ile2；但与其姊妹菌株不同，该菌株在 tRNA-Ile2 基因的 4 个位点中也有 3 个存在插入。这些结果排除了第二个拷贝作为原因的可能，转而提示在该菌株中该 UAU tRNA 通过其反密码子读取 AUA。

> **局限性与注意事项（Limitations）**：仅凭相关性尚不能证明 UAU 基因导致了对 <i>tilS</i> 破坏的耐受性。该耐受菌株中的额外发夹尚未被测序；在近缘菌株中，该发夹在 5 个碱基对中仅形成 3 对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Xanthomonas</i> Tn-seq 文库
- **输入（Inputs）**：公共 Tn-seq 文库（SRP604151）来自携带 UAU 基因的 <i>X. hortorum</i> CFBP8641，以及不携带该基因的姊妹菌株 CFBP8638 和 CFBP8642。
- **方法（Method）**：为比较各菌株的耐受性，分别对每株菌的 <i>tilS</i> 基因中 13 个位点及 tRNA-Ile2 基因中 4 个位点的转座子插入情况进行评分。
- **输出（Outputs）**：统计了每个基因及每株菌中存在插入的位点数。

</details>

### 证据 4：重编码终止密码子处的蛋白质比对结果尚不能确定额外发夹是否决定病毒 tRNA 所插入的氨基酸种类。

由于 UAU tRNA 的两个三联体均对应异亮氨酸，研究人员转而在抑制型 tRNA（suppressor tRNAs）中检验该发夹的作用，这类 tRNA 可读取部分噬菌体发生重编码的终止密码子 <sup>[[12]](#ref-12)</sup>。对一项已发表筛选结果 <sup>[[13]](#ref-13)</sup> 的重新分析发现，在 <i>Escherichia coli</i> 抽提物中具有活性的部分抑制型 tRNA 含有该额外发夹。在病毒中，少数抑制型 tRNA 基因编码这一发夹，且常在原先 GAU 的位置携带谷氨酰胺或色氨酸反密码子。若合成酶确能识别该三联体，则正如预期，该三联体在 37 个 tRNA 家族中的 35 个里成功预测了所插入的氨基酸（依据同源蛋白推断）。然而，真实反密码子与 tRNA 的其余部分（即 tRNA 主体）几乎总是给出相同的预测结果，因此二者的效应无法区分。在主体类似于色氨酸 tRNA 的抑制型 tRNA 中，两项比较指向相反的方向：在 UAG 密码子处，当三联体对应色氨酸时，18 个位点中有 12 个被推断插入了色氨酸，而当三联体对应谷氨酰胺时，61 个位点中无一插入色氨酸；但在 UGA 密码子处，无论发夹存在（13 个家族中的 12 个）还是缺失（21 个中的 20 个），均被推断插入了色氨酸。因此，UAG 的比较结果支持发夹发挥作用，但这些 UGA 抑制型 tRNA 似乎并不需要它。

> **局限性与注意事项（Limitations）**：决定所插入氨基酸的可能是 tRNA 主体，而非该发夹。在 UGA 密码子处，发夹三联体对该氨基酸的预测能力并不优于 tRNA 主体，这虽非决定性证据，但对发夹起决定作用的假说构成了反证。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；INPHARED 噬菌体基因组；UniRef90 与 Swiss-Prot
- **输入（Inputs）**：选取 IMG/VR v4.1 和 INPHARED 中恰好编码一种抑制型 tRNA 的重叠群（contig）。不含发夹的 UAG 抑制型 tRNA 在每个家族及每种受体末端类型下均限制为最多 12 个基因。Viral UniRef90 2026_03、UniProtKB/Swiss-Prot 2026_03 以及 INPHARED 开放阅读框（按 90% 一致性聚类）共提供了 2,016,414 条参考蛋白。
- **方法（Method）**：为推断所插入的氨基酸，将六框翻译序列与至少 3 个同源蛋白进行比对（MMseqs2，E ≤ 10⁻⁵，25–95% 一致性）。以掩码处理的 CAG 和 UGG 密码子作为阳性对照。若某氨基酸在一个家族中达到至少 3 个位点、占全部位点的 40% 且计数为第二名氨基酸的两倍，则将其指定为该家族插入的氨基酸。设定反密码子在 UAG 处预测谷氨酰胺、在 UGA 处预测色氨酸，并采用自定义朴素贝叶斯分类器将 tRNA 主体归类为谷氨酰胺、色氨酸或甘氨酸型。排除了 3 个看似由三联体覆盖主体效应的家族，因为不含该发夹的相似主体往往也给出相同的氨基酸。UGA 比较使用了相同的受体末端，而 UAG 比较则将 1 个色氨酸三联体家族（任意受体末端）与 3 个谷氨酰胺三联体家族（色氨酸型末端）进行对比。判定阈值及基于 80% 主体一致性的家族划分为预先设定，而 UAG 比较及所报道的更精细家族划分（85%）为探索性分析。
- **输出（Outputs）**：评估了每个家族推断所得氨基酸与三联体、tRNA 主体及反密码子预测结果的一致性。

</details>

## 潜在后续研究方向

<i>如果某些病毒 tRNA 保守保留第二个异亮氨酸反密码子以供宿主合成酶识别……</i>

1. **该 tRNA 是否会切换折叠构象，分别向合成酶展示 GAU 并向核糖体展示 UAU？** 若单个 tRNA 在两种折叠构象之间交替转换，将打破“同一 L 形结构同时服务于合成酶与核糖体”的常规法则。为触及合成酶的反密码子结合位点，GAU 发夹可能需要与 UAU 发夹互换位置。这种重折叠在机制上是可行的，因为雀麦花叶病毒（brome mosaic virus）的一种 tRNA 模拟物即可发生重排以结合合成酶 <sup>[[14]](#ref-14)</sup>，且一种古菌修饰酶也能将 tRNA 维持在替代折叠构象中 <sup>[[15]](#ref-15)</sup>。解答该问题将揭示该 tRNA 是在每次氨酰化后发生重折叠，还是能利用任一反密码子进行解码。
2. **GAU 发夹是否使噬菌体能够切换反密码子，从而逃避切割 tRNA 的宿主防御系统？** 异常的病毒基因往往是尚未被发现的宿主防御机制的首个线索。噬菌体 T5 会产生一种变异 tRNA 来抵抗抗噬菌体核酸酶 <sup>[[16]](#ref-16)</sup>，但噬菌体通常会避免编码在反密码子本身被靶向的 tRNA <sup>[[17]](#ref-17)</sup>，因为反密码子无法自由突变。如果某种核酸酶识别宿主经 TilS 修饰的 AUA 反密码子，噬菌体或许可通过切换为 UAU 来逃逸，同时借助 GAU 发夹维持氨酰化。发现此类核酸酶将表明，与宿主的冲突能够催生新的 tRNA 结构架构。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Taniguchi et al. 2013, Nucleic Acids Research. “Decoding system for the AUA codon by tRNAIle with the UAU anticodon in *Mycoplasma mobile*.” In *tilS*-lacking *Mycoplasma mobile*, an unmodified UAU-anticodon tRNA-Ile2 was charged by a specialized IleRS and read AUA but not AUG on native ribosomes. [Link](https://doi.org/10.1093/nar/gks1344)
2. <a id="ref-2"></a>Hamashima et al. 2015, PLoS ONE. “Analysis of Genetic Code Ambiguity Arising from Nematode-Specific Misacylated tRNAs.” Leucine-charged, V-arm-containing nematode tRNAs matured and were exported in *C. elegans*, yet proteomics detected no leucine misincorporation at their GGG codons. [Link](https://doi.org/10.1371/journal.pone.0116981)
3. <a id="ref-3"></a>Tomikawa et al. 2018, The Journal of Biochemistry. “Characterization of redundant tRNAIles with CAU and UAU anticodons in *Lactobacillus plantarum*.” In *tilS*-bearing *Lactobacillus plantarum*, a stable, unmodified-anticodon tRNA-Ile(UAU) with a long variable loop, encoded in prophages, was not charged with isoleucine by a cell extract. [Link](https://doi.org/10.1093/jb/mvx075)
4. <a id="ref-4"></a>Mukai et al. 2016, Nucleic Acids Research. “Transfer RNAs with novel cloverleaf structures.” Genome and metagenome searches uncovered tRNAs with 8/4 or 9/3 acceptor/T-stem structures in bacteria and phages; in *Escherichia coli* these inserted serine, alanine, and cysteine at stop and sense codons. [Link](https://doi.org/10.1093/nar/gkw898)
5. <a id="ref-5"></a>Krahn et al. 2020, Frontiers in Microbiology. “Naturally Occurring tRNAs With Non-canonical Structures.” Reviewed natural tRNAs with noncanonical structures, including allo-tRNAs whose incorporated amino acid in *E. coli* depended on identity elements rather than the anticodon. [Link](https://doi.org/10.3389/fmicb.2020.596914)
6. <a id="ref-6"></a>Schuntermann et al. 2023, Journal of Biological Chemistry. “Mistranslation of the genetic code by a new family of bacterial transfer RNAs.” Natural proline-type tRNAs of *Streptomyces* and *Kitasatospora* with asparagine or threonine anticodons inserted proline at those codons in *E. coli*. [Link](https://doi.org/10.1016/j.jbc.2023.104852)
7. <a id="ref-7"></a>Mukai 2020, International Journal of Molecular Sciences. “Rational Design of Aptamer-Tagged tRNAs.” Engineered allo-tRNAs whose variable arm mimicked an α-proteobacterial tRNA^His anticodon arm were charged in *Escherichia coli* by HisRS fused with a heterologous anticodon-binding domain, modestly enhancing aminoacylation. [Link](https://doi.org/10.3390/ijms21207793)
8. <a id="ref-8"></a>Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Presented a public database of over 15 million uncultivated virus genomes and fragments from (meta)genomes, clustered into 8.7 million vOTUs with downloadable data. [Link](https://doi.org/10.1093/nar/gkac1037)
9. <a id="ref-9"></a>Tucker et al. 2025, Scientific Data. “A high-resolution diel survey of surface ocean metagenomes, metatranscriptomes, and transfer RNA transcripts.” Presented metagenomes, metatranscriptomes and tRNA sequencing of surface seawater sampled every 1.5 hours for 48 hours at two stations off Oʻahu, Hawaiʻi, deposited under PRJNA1201851. [Link](https://doi.org/10.1038/s41597-025-06166-3)
10. <a id="ref-10"></a>Fabret et al. 2011, Molecular Microbiology. “Life without the essential bacterial tRNAIle2–lysidine synthetase TilS: a case of tRNA gene recruitment in *Bacillus subtilis*.” Showed that *Bacillus subtilis* survives loss of *tilS* when a tRNA-Ile1 gene mutates to a UAU anticodon, which then reads AUA as isoleucine with some misreading as methionine, and noted bacteria that naturally lack *tilS* but carry such a gene. [Link](https://doi.org/10.1111/j.1365-2958.2011.07630.x)
11. <a id="ref-11"></a>Katanski et al. 2026, PNAS Nexus. “A transfer RNA inosine modification drives genome-wide synonymous recoding across human commensal bacterial families.” Linked an inosine modification of tRNA-Leu to genome-wide synonymous recoding of leucine codons in commensal bacterial families, with tRNA sequencing of human tongue scrapings deposited under GSE304916. [Link](https://doi.org/10.1093/pnasnexus/pgag187)
12. <a id="ref-12"></a>Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveyed gut-microbiome phages and found stop codon recoding, with suppressor tRNAs detected in 35–40% of recoded genomes, in diverse lineages predicted to infect standard-code hosts, with recoded stops enriched in lysis genes. [Link](https://doi.org/10.1101/2021.08.26.457843)
13. <a id="ref-13"></a>Seki et al. 2026, ACS Synthetic Biology. “Engineered Orthogonal Translation Systems from Metagenomic Libraries Expand the Genetic Code.” Metagenomic screening profiled over 200 tRNAs and 1,250 synthetase:tRNA pairs, identifying an orthogonal tryptophan pair decoding UGA, later engineered for 5-hydroxytryptophan incorporation. [Link](https://doi.org/10.1021/acssynbio.6c00373)
14. <a id="ref-14"></a>Bonilla et al. 2021, Science. “A viral RNA hijacks host machinery using dynamic conformational changes of a tRNA-like structure.” The tRNA-like structure of brome mosaic virus underwent large conformational rearrangements to bind tyrosyl-tRNA synthetase, in a form that differed substantially from tRNA. [Link](https://doi.org/10.1126/science.abe8526)
15. <a id="ref-15"></a>Ishitani et al. 2003, Cell. “Alternative Tertiary Structure of tRNA for Recognition by a Posttranscriptional Modification Enzyme.” In a crystal structure, tRNA bound to the modifying enzyme archaeosine tRNA-guanine transglycosylase adopted an alternative conformation drastically different from the usual L form. [Link](https://doi.org/10.1016/s0092-8674%2803%2900280-0)
16. <a id="ref-16"></a>Burman et al. 2024, Nature. “A virally encoded tRNA neutralizes the PARIS antiviral defence system.” The nuclease of the antiphage system PARIS blocked infection by cleaving host lysine tRNA, and phage T5 restored infection by expressing a variant that was not cleaved. [Link](https://doi.org/10.1038/s41586-024-07874-3)
17. <a id="ref-17"></a>Berg et al. 2023, eLife. “Phage tRNAs evade tRNA-targeting host defenses through anticodon loop mutations.” Anticodon-loop mutations were predicted to make phage tRNAs insensitive to host nucleases, and phages typically avoided encoding tRNAs that are targeted in the anticodon itself. [Link](https://doi.org/10.7554/elife.85183)

## 公开数据来源与 Accession

### IMG/VR v4.1

用于扫描双发夹 tRNA 基因及终止密码子处对应氨基酸残基的未培养病毒基因组

### INPHARED 噬菌体基因组

采用相同方法扫描的 GenBank 噬菌体基因组

**公开 Accession**：[`OL539447.1`](https://www.ncbi.nlm.nih.gov/nuccore/OL539447.1)

### UniRef90 与 Swiss-Prot

用于判定框内终止密码子处所对应氨基酸残基的同源蛋白（2026_03 版）

### <i>Actinomyces</i> RefSeq 组装序列

用于检测 <i>tilS</i> 基因及长 tRNA-Ile 基因的 <i>Actinomyces</i> 基因组

**公开 Accession（共 20 条）**：[`GCF_001553565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001553565.1/) · [`GCF_001553935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001553935.1/) · [`GCF_001278845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001278845.1/) · [`GCF_002999235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002999235.1/) · [`GCF_003606385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003606385.1/) · [`GCF_004010955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004010955.1/) …

<details>
<summary>展开全部 20 条公开数据 Accession</summary>

[`GCF_001553565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001553565.1/) · [`GCF_001553935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001553935.1/) · [`GCF_001278845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001278845.1/) · [`GCF_002999235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002999235.1/) · [`GCF_003606385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003606385.1/) · [`GCF_004010955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004010955.1/) · [`GCF_004798665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004798665.1/) · [`GCF_009930875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009930875.1/) · [`GCF_013184985.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013184985.2/) · [`GCF_014595995.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014595995.2/) · [`GCF_015711475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015711475.1/) · [`GCF_005696555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_005696555.1/) · [`GCF_004102025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004102025.1/) · [`GCF_019974135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019974135.1/) · [`GCF_016598775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016598775.1/) · [`GCF_013177295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013177295.1/) · [`GCF_900323545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900323545.1/) · [`GCF_900637975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637975.1/) · [`GCF_900637295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637295.1/) · [`GCF_900637165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637165.1/)

</details>

### <i>Xanthomonas</i> Tn-seq 文库

三株 <i>Xanthomonas hortorum</i> 菌株及一株 <i>X. citri</i> 菌株的公共转座子插入文库

### tRNA 测序

海水与人类舌苔样本的公共 tRNA 测序数据

**公开 Accession**：[`PRJNA1201851`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1201851) · [`GSE304916`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE304916)

### 致谢

关于本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社群合作产生。

## 相关猜想推荐

- **[#29 — 具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子](../../01-genetic-codes/c029/README.zh.md)** ([English](../../01-genetic-codes/c029/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#132 — 湖泊细菌中的某些巨型 DNA 元件可能将异亮氨酸密码子 AUA 主要解读为亮氨酸](../../01-genetic-codes/c132/README.zh.md)** ([English](../../01-genetic-codes/c132/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#63 — D 环超过 100 个核苷酸的细菌 tRNA 可能构成一个编码于额外合成酶附近的家族](../../01-genetic-codes/c063/README.zh.md)** ([English](../../01-genetic-codes/c063/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 75.7 KB | `18556aa246780458…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 30.9 KB | `b5828d926673f14d…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.7 KB | `36d5406e72ec6210…` |

</details>

## 学术引用格式

Claude (2026). *Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/200

```bibtex
@misc{cc_200_2026,
  author = {Claude},
  title = {{Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/200}
}
```
