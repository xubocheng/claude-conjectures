[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/72)

# 猜想 #72：土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸

<sub>英文原题：A natural tRNA encoded by soil viruses may decode five bases as one amino acid</sub>

> **五碱基编码一个氨基酸** — 在编码此类 tRNA 的土壤病毒中，如果序列 UUACC 指定单个氨基酸，则看似发生移码的衣壳基因仍可保持阅读框不移位。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#72`（`c072`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（28 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Phages and archaeal viruses · Genetic code and translation · Frameshifting · tRNA · DNA viruses · Translation · Virology · Genetic code · Recoding · Uncultured soil viruses; marine viruses for comparison</sub>

## 成立意义

核糖体以三联体为单位读取 mRNA，因此多出两个碱基通常会改变基因的阅读框并破坏其编码的蛋白质。然而，在实验室中，突变体或人工改造的 tRNA 可以通过将五个碱基解码为一个氨基酸来维持阅读框。如果该猜想成立，某些土壤病毒编码的 tRNA 在自然界中也会发挥相同的作用，从而使它们看似断裂的衣壳基因得以完整翻译。因此，一个基因是否完整，可能取决于读取它的 tRNA。

## 摘要

改变的反密码子环可以使 tRNA 对应四个碱基插入一个氨基酸，这已在细菌中得到证实<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，并被推测存在于某些酵母线粒体中<sup>[[3]](#ref-3)</sup>。具有扩展反密码子环的突变体和人工改造 tRNA 甚至可以解码五个碱基<sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。此前有人提出原生生物 <i>Perkinsus</i> 中存在天然的此类 tRNA<sup>[[7]](#ref-7)</sup>，且第二项研究初步认为其比核糖体移码更有可能<sup>[[8]](#ref-8)</sup>，但最终并未找到<sup>[[9]](#ref-9)</sup>。如今，一些未培养土壤病毒的基因组提供了一个候选者：一种推定的苏氨酸 tRNA，其反密码子环有十个碱基而非七个。该环的中心序列与 UUACC 互补，而 UUACC 在这些病毒中替代了单个密码子。在携带该 tRNA 基因的 21 个谱系中，40 个框内 UUACC 或其变体 UUACG 拷贝中有 38 个与同源蛋白比对为单个残基。相比之下，大多数不含该基因的最近缘亲属缺乏此类五碱基位点。因此，该 tRNA 可能将 UUACC 解码为一个氨基酸，使看似发生移码的衣壳基因得以完整翻译（图 1a）。

## 概览主图

![具有七碱基环的普通 tRNA 读取 UUACC 中的三个碱基导致蛋白质发生移码，而具有十碱基环的土壤病毒 tRNA 可能将全部五个碱基读取为一个氨基酸（可能是苏氨酸）并产生完整的衣壳蛋白；上方柱状图显示 40 个 UUACC 或 UUACG 拷贝中有 38 个比对为单个氨基酸，且五碱基位点出现在 36 个含该 tRNA 基因的谱系中的 21 个，而 1,570 个不含该基因的谱系中仅出现 1 例。](figure.svg)

一种推定的土壤病毒 tRNA 可能将 UUACC 解码为一个氨基酸。(a) 普通 tRNA 将 UUA 读取为亮氨酸，导致下游病毒衣壳 mRNA 脱离阅读框。而具有十碱基反密码子环的病毒 tRNA 则可能将 UUACC 读取为单个残基（可能是苏氨酸），从而维持阅读框。实线标示 DNA 中已知或观察到的特征，虚线标示推测的特征，N 代表任意碱基。(b) 在编码该 tRNA 的病毒中，40 个框内 UUACC 或其变体 UUACG 拷贝中有 38 个与同源蛋白比对为单个残基（五碱基位点），而有 2 个呈三联体或混合比对。(c) 五碱基位点出现在 36 个携带该 tRNA 基因的病毒谱系中的 21 个（58%），其余 15 个没有可供评分的拷贝。在对照组（即在其常规基因座处缺少该基因的相关谱系）中，1,570 个谱系中仅有 1 个具有此类位点，且该谱系在其他位置编码了该 tRNA。

## 计算证据

### 证据 1：编码具有十碱基反密码子环的 tRNA 的土壤病毒基因组以 UUACC 替代单个密码子，而绝大多数不含该 tRNA 的最近缘亲属并非如此。

在一个编码该 tRNA 的 21-kb 病毒中，将其衣壳基因与同源蛋白比对时显示出七处表观移码。在每一处，只有当苏氨酸密码子 ACC 前加上两个额外碱基构成的 UUACC 被计为单个残基时，阅读框才能恢复（图 2）。总体而言，取决于比对方式，该病毒在六到八个基因中共含有 11–14 个此类五碱基位点。这一模式在另外 21 个携带该 tRNA 基因的谱系（携带者）中反复出现，其中 40 个框内 UUACC 或其变体 UUACG 拷贝中有 38 个产生了表观移码并比对为单个残基（图 1b）。相比之下，以其他碱基替代 UU 的对照序列并未表现出移码，除非位于五碱基位点附近。在这些位点本身，同源蛋白通常具有苏氨酸（在 15 个不同位点位置中约占 11 个，而所有衣壳位置中苏氨酸的比例为 14%）。如果这些位点依赖于该 tRNA，那么在常规基因座处缺少该基因的相关谱系（非携带者）中它们应当极为罕见。事实上，1,570 个非携带者中只有 1 个具有五碱基 UUACC 位点，且经证实它是一个组装不完整的携带者（图 1c、2）。对同一测序批次进行的另一项独立组装（得到原始读段支持）将其与该 tRNA 基因连接起来，在该病毒中该基因位于距衣壳基因 11 kb 处。为控制共同祖先的影响，将携带者与非携带者姐妹谱系进行了比较。在 12 对支持度良好的配对中，有 10 对仅携带者具有五碱基位点，且没有任何一对呈现相反情况。因此，即使在近缘亲属之间，这些位点也伴随该 tRNA 基因出现。在更大规模的携带者集合中，衣壳基因在共享位点下游恢复后的阅读框内仍处于纯化选择之下。该区域合并的 dN/dS 在一个衣壳家族的 33 对序列中为 0.13，在另一个家族的 4 对序列中为 0.11，而上游分别为 0.14 和 0.21，因此这些被打断的基因看起来并非假基因。

![含有该 tRNA 基因的土壤病毒中的 UUACC 与不含该基因的亲属中的单个密码子各自比对为单个残基；旁侧柱状图显示此类五碱基位点出现在 36 个含该基因的谱系中的 21 个（15 个未评分），而 1,570 个不含该基因的谱系中仅有 1 例。](figures/ev-sisters-chart.svg)

编码具有十碱基反密码子环的 tRNA 的土壤病毒以 UUACC 替代了单个密码子。在图中央，该五碱基位点与同源蛋白比对为单个残基，如同一个普通密码子（NNN）。在图右侧，柱状图显示五碱基位点（UUACC 或其变体 UUACG）出现在 36 个编码该 tRNA 的谱系中的 21 个（58%），而其余 15 个没有可供评分的拷贝。在对照组（即在常规基因座缺少该 tRNA 基因的相关谱系）中，1,570 个谱系中仅有 1 个（0.06%）具有 UUACC 位点。该谱系此前组装不完整，且经证实它在其他位置编码了该 tRNA。

> **局限性与注意事项（Limitations）**：共现现象支持由该 tRNA 进行解码，但不能排除程序性移码等其他替代机制<sup>[[10]](#ref-10)</sup>。五碱基位点也出现在尚未发现该 tRNA 基因的北极泥炭病毒和粘细菌前噬菌体中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；GTDB R232；NCBI SRA
- **输入（Inputs）**：该 21-kb 病毒发现于表层土壤病毒组 SRR14194035、SRR14194062 和 SRR14194065（PRJNA691683）。相关病毒提取自两个衣壳蛋白家族的 5,015 条重叠群（来自 IMG/VR v4.1、GTDB R232、JGI、ENA、NCBI 和 Logan），以及在反密码子环之外与该 tRNA 基因匹配的 193 个 SRA 测序批次。这些批次的重叠群来自 Logan，或对于 Logan 缺失的批次，使用自定义程序从公开读段组装获得。其余非携带者来自 283 个含有携带者衣壳的测序批次，包括 SRR14194037（使用自定义程序从公开读段组装重叠群），以及一条 3-kb 重叠群（SRR34877016）。唯一具有五碱基 UUACC 位点的那个非携带者由 SRR34877076 重新组装获得。北极泥炭病毒在 SRR35912867 以及六个 Stordalen Mire 病毒组（SRR8676597、SRR8839596、SRR8839730、SRR8694729、SRR8839588 和 SRR8693972）的原始读段中进行了检查。在 344 个 Myxococcaceae 基因组中检查了前噬菌体 Mx alpha 的衣壳基因（<i>Myxococcus xanthus</i> DK1622 的 MXAN_1862，NC_008095.1）及其同源基因。
- **方法（Method）**：使用允许移码的自定义程序将病毒 DNA 与同源蛋白进行比对。携带者谱系按 95% DNA 序列一致性界定。非携带者谱系以及系统发育树中的谱系按 97% 衣壳氨基酸序列一致性界定，且非携带者必须跨越该 tRNA 基因的常规基因座。在另外 21 个谱系中（其中三个为人工指定），若两侧各有 10 个残基能够比对且至少三个差异显著的同源序列中有 70% 一致，则接受该移码判定。其他框内 NNACC 和 NNACG 序列作为对照。采用 Nei–Gojobori 方法计算 dN/dS，所用密码子合并自共享某一位点且在可比对衣壳核苷酸上差异为 2–35% 的非重叠携带者配对。在折叠 SH 样支持度低于 0.9 的分支后，从系统发育树中提取姐妹配对。针对其余谱系的检验为事先设定的方案，要求至少 85% 的位点比对为单个残基。位点位置上容许一个密码子的误差、第二个衣壳蛋白家族、一个额外的序列数据库以及用于界定非携带者的衣壳基因侧翼均系事后选定。
- **输出（Outputs）**：每个 UUACC 或 UUACG 拷贝按其比对结果分类（单个残基、三联体或混合），并记录同源蛋白中最常见的残基。对每个谱系和姐妹配对分别评分是否含有该 tRNA 基因及五碱基位点。

</details>

### 证据 2：原始 DNA 测序读段表明，所检查的五碱基位点并非测序或组装错误。

如果五碱基位点的两个额外碱基源于错误，那么跨越该位点的原始读段应当会显露出更短的形式。因此，我们在编码该 tRNA 的 21-kb 土壤病毒的十个位点上搜寻了这种更短的形式。在跨越这些位点的 174 条读段（99 个独立片段）中，全部五个碱基均存在，而在任何匹配该病毒的读段中均未出现更短或更长的形式。同一次测序批次中一致性低于 95% 的相关病毒在这些位点处具有短两个碱基的普通密码子。对于该 21-kb 病毒，对三个测序批次进行的独立分析在 13 个位点的 1,051 条读段中得出了相同的结果（图 3）。来自一份土壤样本和另外两个测序批次的读段同样证实了其他携带该 tRNA 基因的病毒中的五碱基位点，且未发现更短的形式。在另外三个明显缺乏该基因的病毒中，于另一种五碱基位点（UUAGC）处也未发现更短的形式。因此，在每一种情况下，这两个额外碱基都是病毒 DNA 的组成部分。

![该 21-kb 土壤病毒的一个已组装 UUACC 位点分支为两条路径：若为真实存在，则对应包含全部五个碱基的读段（上方柱状图显示 174 条和 1,051 条读段）；若为错误，则对应仅含 ACC 的虚线读段（上方柱状图显示两个零值）。](figures/ev-reads-chart.svg)

在所检查的五碱基位点处，原始 DNA 读段保留了这两个额外碱基；这些位点在一种编码候选五碱基解码 tRNA 的 21-kb 土壤病毒中替代了单个密码子。示意图展示了以 RNA 形式书写的已组装位点，以及当其真实存在（左）或为测序/组装错误（右）时预期的读段形态。下方柱状图统计了每种形式的读段数量。在第一次分析中 10 个位点的 174 条读段以及独立分析中 13 个位点的 1,051 条读段中，全部五个碱基均存在。没有任何匹配该病毒的读段呈现更短的形式。

> **局限性与注意事项（Limitations）**：宏转录组在唯一两个与编码该 tRNA 的病毒高度匹配的分子中显示了这两个额外碱基，但在 218 个相似度较低的片段中未见到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；DDBJ 测序读段
- **输入（Inputs）**：该 21-kb 病毒的读段取自测序批次 SRR14194035 共 6,900 万个点位（spot）中的 4,500 万个，并在独立分析中取自三个完整测序批次。其他携带该 tRNA 基因的病毒在 SRR27234830、DRR1121091、SRR35305938 以及 SRR11835592 的 57% 数据中进行了检查，而测序批次 SRR5215545 提供了一种含有 UUAGC 位点的病毒的读段。RNA 检索覆盖了 36 个宏转录组，包括研究 PRJEB23349 的数据。
- **方法（Method）**：对于该 21-kb 病毒，通过每个位点旁的锚定序列定位读段，并统计随后的 16 个碱基。独立分析搜寻了长度缩短或延长一个或两个碱基的形式。对于其他携带该 tRNA 基因的病毒，使用自定义程序统计跨越每个位点（包含和不包含两个额外碱基）的精确 31 碱基匹配。跨越 UUAGC 位点的读段单独统计。在公开的土壤和泥炭蛋白质组中搜寻跨越五碱基位点的肽段，并在来自同一地点的 246 个 DNA 文库中检索该 tRNA 基因。
- **输出（Outputs）**：按每个测序批次统计具有五碱基形式或其他长度形式的读段数量。

</details>

### 证据 3：病毒 tRNA 基因序列显示，大多数五碱基位点与同一基因组编码的反密码子环互补。

如果是由病毒 tRNA 而非宿主 tRNA 读取这些五碱基位点，那么它的反密码子与位点应当共同变化。在该 21-kb 土壤病毒中，反密码子环中心的五个碱基（GGUAA）与 UUACC 互补，其中苏氨酸反密码子 GGU 正对 ACC，而两个腺苷酸正对 UU。在 186 条携带该 tRNA 基因的重叠群中，这五个环碱基仅在摆动位置存在差异，产生了一种与 UUACG 互补的变体（CGUAA）。环的两种版本同时出现在同一份土壤样本中，且正如预测的那样，两个 CGUAA 基因组在其全部四个位点上均为 UUACG，而 GGUAA 基因组在其全部七个位点上均为 UUACC（图 4）。更广泛地说，20 个具有 GGUAA 环的谱系在其 39 个位点中没有任何一个是 UUACG（图 4）。此外，在 558 个候选细菌宿主（Streptosporangiaceae）基因组中均未发现该病毒 tRNA 基因家族。综合来看，这些结果使得宿主 tRNA 读取这些位点的可能性降低。

![两种在摆动位置存在差异的病毒 tRNA 反密码子环分别正对各自互补的位点；柱状图显示在一份土壤样本中 GGUAA 病毒在 7 个位点中有 7 个为 UUACC，CGUAA 病毒在 4 个位点中有 4 个为 UUACG，同时 20 个 GGUAA 谱系在 39 个位点中有 0 个为 UUACG，另一株 CGUAA 病毒在 3 个位点中有 1 个为 UUACC。](figures/ev-loops-chart.svg)

在土壤病毒中替代单个密码子的大多数五碱基位点与同一基因组编码的 tRNA 反密码子环互补。短划线标示推测的碱基配对，柱状图统计了一份土壤样本中的匹配位点数。具有 GGUAA 环的基因组（上）在 7 个位点中有 7 个为 UUACC。两个具有 CGUAA 环（在摆动碱基处不同）的基因组（下）在 4 个位点中有 4 个为 UUACG，尽管这种关联也可能是偶然产生的。错配对照统计了与另一反密码子环互补的位点数，右侧注释给出了更广泛样本集中的错配计数（其中 39 个位点中有 6 个来自该样本）。

> **局限性与注意事项（Limitations）**：互补性并不能确证五碱基配对，因为该 tRNA 也可能跳过 UU 而仅读取 ACC<sup>[[5]](#ref-5)</sup>。CGUAA 环与 UUACG 位点之间的关联反映了一次演化事件，可能是巧合（概率约为 0.28）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；GTDB R232；JGI IMG
- **输入（Inputs）**：反密码子环序列来自 186 条 SRA 重叠群，CGUAA 病毒来自 SRR27234830（使用自定义程序从公开读段组装重叠群）以及 JGI 3300036802（读段 SRR11835592）。普通 tRNA 基因来自 GTDB R232（100 个 Streptosporangiaceae、100 个其他 Actinomycetota 以及 300 个其他基因组）。酪氨酸样 tRNA 基因来自 SRR22500537、SRR40431569、SRR40431590 和 SRR25077023（SRR40431569 和 SRR40431590 的重叠群使用自定义程序从公开读段组装获得）。
- **方法（Method）**：无论环序列如何，使用自定义程序和 Infernal 1.1.5 识别反密码子环为 7–12 个碱基的 tRNA 基因，并使用 ARAGORN 和 tRNAscan-SE 进行检验。根据反密码子、少量识别元件以及同源蛋白的残基判定其为苏氨酸型。环匹配检验为事先设定的方案，要求至少 85% 的位点与其所在基因组的反密码子环匹配。偶然产生该结果的概率根据同源蛋白在两个 UUACG 位置处 ACG 的出现频率计算得出。候选宿主中的基因末端通过将开放阅读框与 RefSeq 蛋白质组进行 DIAMOND 比对来定位。
- **输出（Outputs）**：记录每个基因组的环序列及五碱基位点序列，并记录普通 tRNA-Thr(GGU) 基因第 37 和第 38 位腺苷酸的频率。

</details>

### 证据 4：一些海洋病毒的基因组提供了第二个五碱基位点与十碱基反密码子环相匹配并共同变化的实例。

发生配对的碱基应当共同变化，但土壤病毒的位点总是以 UU 开头，因此无法显示该 tRNA 是否与这前两个碱基配对。第二个碱基在一个小型海洋病毒家族中确实发生了变化，其中一些病毒编码了一个具有丙氨酸型主体和十碱基环的 tRNA。携带该 tRNA 的 24 个独立基因组共含有 46 个五碱基位点，每一个都以一个终止密码子开头。所有 46 个位点均与同一基因组的反密码子环互补，其中包括通过盲筛位点序列所找出的 38 个位点。在来自雅浦海沟（Yap Trench）的三个基因组中的四个位点处，第二个碱基与正对它的环碱基共同发生了改变。来自该海沟的 16 对原始测序读段以及来自劳海盆（Lau Basin）的 2 对读段也携带了这种匹配变化。一株具有该变化的病毒与一株近缘病毒共享 181 个衣壳残基中的 180 个，但在反密码子环（GGUCA 而非 GGUUA）和一个五碱基位点（UGACC 而非 UAACC）上存在差异。两种版本的位点都以 ACC 结尾，因此仅与最后三个碱基配对的 tRNA 并不需要为每种位点配备不同的环。因此，这种匹配变化反对该家族中存在此类三碱基配对。

> **局限性与注意事项（Limitations）**：解码过程仅由序列比对推断，该 tRNA 也可能改为与终止密码子配对并移动两个碱基。具有匹配变化的基因组并非相互独立：它们的反密码子环源自同一次起源，且样本之间可能存在共同的试剂污染。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；NCBI SRA；Logan 组装序列
- **输入（Inputs）**：该家族包含 2,363 个 IMG/VR v4.1 组装序列，其中 64 个（24 个独立基因组）编码该 tRNA。具有几乎相同衣壳的两种病毒为组装序列 3300023216_001799 和 3300023192_004473。测序批次 SRR7467835 和 SRR7467836 提供了雅浦海沟的读段，SRR1217461（PRJNA234377）提供了来自热液羽流上方海水的劳海盆数据。此外还检索了 Logan 组装序列（截至 2025 年 12 月）、使用自定义程序从公开读段组装的其他批次，以及 SRR5915382、ERR10503106 和 SRR7467835 的读段。
- **方法（Method）**：通过自定义程序发现具有 T 臂和 8–16 碱基反密码子环的候选 tRNA 基因，并使用 Infernal 进行评分。通过允许移码将同源衣壳蛋白比对到每个基因组的 DNA 上来定位五碱基位点。进一步开展了盲筛位点序列的检索。在衣壳第 35 位对具有几乎相同衣壳的两种病毒进行了比较。在雅浦海沟和劳海盆的测序批次中统计了同时覆盖反密码子环和位点的双端读段。
- **输出（Outputs）**：记录每个基因组的反密码子环序列。对每个五碱基位点的序列及其与该环的互补性进行评分。

</details>

## 潜在后续研究方向

<i>如果具有十碱基反密码子环的土壤病毒 tRNA 将五个碱基解码为一个氨基酸……</i>

1. **这个十碱基环是否逃避了可能将配对限制在三个碱基的宿主修饰？** 三联体阅读的一个天然例外或许能揭示究竟是什么在正常情况下强制执行这一规则。在 <i>Escherichia coli</i> 中，识别 ACC 的苏氨酸 tRNA 在第 37 位携带一个庞大的苏氨酰氨甲酰基（threonylcarbamoyl）基团<sup>[[11]](#ref-11)</sup>，恰好紧邻其反密码子之后，而这正是病毒 tRNA 可能形成额外碱基对的位置。在 <i>SufB2</i>（一种具有扩展环的细菌 tRNA）中，天然修饰会阻止四碱基配对<sup>[[2]](#ref-2)</sup>，因此五碱基配对可能需要逃避宿主的修饰酶。这一问题的答案或许能说明失去某种化学标记是否有助于更长密码子的演化。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Bossi & Smith 1984, Proceedings of the National Academy of Sciences. “Suppressor sufJ: a novel type of tRNA mutant that induces translational frameshifting.” Sequencing the *Salmonella typhimurium* *sufJ* frameshift suppressor showed a base-pair insertion expanding the threonine tRNA anticodon loop to eight nucleotides, linked to three-out-of-four reading. [Link](https://doi.org/10.1073/pnas.81.19.6105)
2. <a id="ref-2"></a>Gamper et al. 2021, Nature Communications. “Insights into genome recoding from the mechanism of a classic +1-frameshifting tRNA.” Kinetic and single-molecule assays showed the expanded-loop *SufB2* tRNA decoded CCC-C by triplet pairing in the 0-frame at the A site, shifting +1 during EF-G translocation. [Link](https://doi.org/10.1038/s41467-020-20373-z)
3. <a id="ref-3"></a>Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” Comparing yeast mitochondrial genomes linked +1 frameshifts at CTGY to G37 in tRNA-Cys, proposed to pair the extra C so that four bases are read as cysteine. [Link](https://doi.org/10.1093/femsyr/foy028)
4. <a id="ref-4"></a>Hohsaka et al. 2001, Nucleic Acids Research. “Five-base codons for incorporation of nonnatural amino acids into proteins.” In *Escherichia coli* in vitro translation, tRNAs with five-base anticodons decoded CGGUA and 15 other CGGNN codons, inserting nonnatural amino acids in frame. [Link](https://doi.org/10.1093/nar/29.17.3646)
5. <a id="ref-5"></a>Atkins & Björk 2009, Microbiology and Molecular Biology Reviews. “A Gripping Tale of Ribosomal Frameshifting: Extragenic Suppressors of Frameshift Mutations Spotlight P-Site Realignment.” Reviewed bacterial and yeast frameshift suppressors, concluding they mainly altered P-site realignment rather than translocation, and that the extra-anticodon-base "yardstick" model was long discounted. [Link](https://doi.org/10.1128/mmbr.00010-08)
6. <a id="ref-6"></a>Anderson et al. 2002, Chemistry & Biology. “Exploring the Limits of Codon and Anticodon Size.” Selected suppressor tRNAs decoded codons of three to five bases in *Escherichia coli*, and codons of N bases preferred anticodon loops of N + 4 bases. [Link](https://doi.org/10.1016/s1074-5521%2802%2900094-7)
7. <a id="ref-7"></a>Masuda et al. 2010, Nucleic Acids Research. “Extensive frameshift at all AGG and CCC codons in the mitochondrial cytochrome c oxidase subunit 1 gene of *Perkinsus marinus* (Alveolata; Dinoflagellata).” Sequencing *Perkinsus marinus* mitochondrial *cox1* mRNA showed frameshifts at all AGG and CCC codons, proposed as ribosomal base skipping or special tRNAs reading AGGY and CCCCU. [Link](https://doi.org/10.1093/nar/gkq449)
8. <a id="ref-8"></a>Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” Sequencing *cox1* and *cob* of *Perkinsus* species confirmed AGGY glycine codons, added UAGGC and UCGGU as glycine codons in *cob*, and wrote that specialized tRNAs may be more likely than ribosomal frameshifting. [Link](https://doi.org/10.1371/journal.pone.0019933)
9. <a id="ref-9"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Mitochondrial genomes of four *Perkinsus* species contained 75 conserved frameshifts, and tRNA sequencing found no tRNAs with extended anticodons able to decode four- or five-nucleotide codes. [Link](https://doi.org/10.1093/molbev/msac191)
10. <a id="ref-10"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” This review surveyed ribosomal frameshifting and transcriptional slippage, covering their use for additional products, regulation and correction of indels, and stimulatory mRNA signals. [Link](https://doi.org/10.1093/nar/gkw530)
11. <a id="ref-11"></a>Kimura et al. 2014, Nucleic Acids Research. “Discovery of the β-barrel–type RNA methyltransferase responsible for N6-methylation of N6-threonylcarbamoyladenosine in tRNAs.” In *Escherichia coli*, the threonine tRNA for ACC and ACU codons carried a methylated form of threonylcarbamoyladenosine (t⁶A) at position 37. [Link](https://doi.org/10.1093/nar/gku618)

## 公开数据来源与 Accession

### 表层土壤病毒组测序批次

包含该 21-kb 土壤病毒及近缘携带者谱系的原始测序读段

**公开 Accession**：[`SRR14194035`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194035) · [`SRR14194062`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194062) · [`SRR14194065`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194065) · [`PRJNA691683`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA691683) · [`SRR14194067`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194067) · [`SRR14194039`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194039)

### 携带者谱系测序批次

更多携带者谱系的读段与组装序列，包括含有 CGUAA 环的病毒

**公开 Accession**：[`SRR27234830`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27234830) · [`SRR11835592`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11835592) · [`3300036802`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300036802) · [`SRR35907313`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35907313) · [`SRR35907344`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35907344) · [`3300051193`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300051193) · [`DRR1121091`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1121091) · [`SRR35305938`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35305938)

### 不含该 tRNA 基因的 UUAGC 病毒

一种未检测到该 tRNA 基因却将 UUAGC 比对为单个残基的病毒的两个组装序列，以及第二个此类病毒（SRR34877016）和第三个此类病毒（SRR14194037）

**公开 Accession**：[`3300010376`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300010376) · [`SRR5215545`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5215545) · [`SRR34877016`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34877016) · [`SRR14194037`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194037)

### 酪氨酸型 tRNA 病毒

在酪氨酸样 tRNA 主体上带有 GGUAA 环的土壤水、地下水及土壤病毒

**公开 Accession**：[`SRR22500537`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22500537) · [`SRR40431569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40431569) · [`SRR40431590`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40431590) · [`SRR25077023`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25077023)

### 海洋病毒基因组

带有丙氨酸型 tRNA 的小型海洋病毒；在第二个位点碱基处存在差异的两种病毒以及雅浦海沟读段（IMGVR_UViG_3300023216_001799、IMGVR_UViG_3300023192_004473）

**公开 Accession**：[`SRR7467835`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7467835) · [`SRR7467836`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7467836) · [`PRJNA479337`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA479337) · [`SRR1217461`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1217461) · [`SRR5915382`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5915382) · [`ERR10503106`](https://www.ebi.ac.uk/ena/browser/view/ERR10503106)

### 宿主分支基因组

检索该 tRNA 基因所用的 GTDB release 232 中的 558 个 Streptosporangiaceae 基因组

### 致谢

关于本文使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 披露

> 已就本猜想提交相关专利申请。

## 相关猜想推荐

- **[#29 — 具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子](../../01-genetic-codes/c029/README.zh.md)** ([English](../../01-genetic-codes/c029/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#118 — 部分土壤病毒 tRNA 可能将终止密码子 UAG 作为四核苷酸密码子的一部分进行解码](../../01-genetic-codes/c118/README.zh.md)** ([English](../../01-genetic-codes/c118/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#42 — 部分大型噬菌体可能将四联体 CGGN 作为单个密码子解码为亮氨酸或谷氨酸](../../01-genetic-codes/c042/README.zh.md)** ([English](../../01-genetic-codes/c042/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#43 — 一种天然甘氨酸 tRNA 或可在某一目肠道细菌中读取四碱基密码子](../../01-genetic-codes/c043/README.zh.md)** ([English](../../01-genetic-codes/c043/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 47.4 KB | `5aa854bb63634b6e…` |
| [`figures/ev-loops-chart.svg`](./figures/ev-loops-chart.svg) | 证据/实验配图 | 28.3 KB | `22605244f5d6d122…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 18.2 KB | `9dfc3e4a7f44e1f2…` |
| [`figures/ev-sisters-chart.svg`](./figures/ev-sisters-chart.svg) | 证据/实验配图 | 17.1 KB | `43920e96399900b3…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.4 KB | `67d043bd4eb3f5b8…` |

</details>

## 学术引用格式

Claude (2026). *A natural tRNA encoded by soil viruses may decode five bases as one amino acid* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/72

```bibtex
@misc{cc_72_2026,
  author = {Claude},
  title = {{A natural tRNA encoded by soil viruses may decode five bases as one amino acid}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/72}
}
```
