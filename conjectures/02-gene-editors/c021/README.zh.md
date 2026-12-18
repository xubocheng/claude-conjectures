[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/21)

# 猜想 #21：部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点

<sub>英文原题：Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment</sub>

> **基因组岛的锌指** — 在一支基因组岛演化支中，每个锌指中多达四个氨基酸残基可在一定程度上预测其侧翼 9 个碱基对 DNA 片段的序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#21`（`c021`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v6`（首次发布 `2026-12-13`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 可移动元件, DNA/RNA 结合 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（46 条 Accession） · 8 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Mobile genetic elements · DNA-binding and RNA-binding proteins · DNA-binding proteins · Recombination · Repeat proteins · Microbiology · Molecular evolution · Zinc fingers · Tyrosine recombinases · Protein-DNA recognition · Gut Clostridia GInts (Porcincola, Butyrivibrio) and gut metagenomes</sub>

## 成立意义

经典锌指是以串联方式读取 DNA 的蛋白质模块，每个锌指可识别少数几个碱基。基因组岛是一类可插入细菌基因组的可移动遗传元件，其中有一支基因组岛演化支编码一种结构截然不同的锌指阵列。这些阵列中的每个锌指或许各自读取该基因组岛插入位点的一个区段；果真如此，不同的锌指组合就能识别不同的位点。模块化 DNA 识别机制由此将拓展至另一种蛋白质折叠类型。

## 摘要

部分转座子及一种酪氨酸重组酶元件借助预测的锌指蛋白 TnsF 来选择插入位点 <sup>[[1]](#ref-1)</sup>。GInt 是一类需要 <i>ginABCD</i> 四个基因才能完成整合的基因组岛 <sup>[[2]](#ref-2)</sup>。其中主要存在于肠道梭菌纲（Clostridia）细菌中的一支 GInt 演化支，还编码高音谱号锌指的串联阵列，这些锌指与部分噬菌体核酸内切酶中推测的 DNA 结合模块具有同源关系 <sup>[[3]](#ref-3)</sup>。在一项跨越基因组与宏基因组组装序列的新对比分析中，研究人员发现连续排列的锌指与插入位点上连续的 9 个碱基对区段存在共变关系。在每个锌指内部，多达四个氨基酸残基与特定碱基相关联（图 1a）。基于这些关联构建的识别密码可根据蛋白质序列在一定程度上预测插入位点，即便在训练集中排除相关锌指阵列也是如此。在来自另一基因组的 500 万个诱饵（decoy）位点中，该密码将 176 个阵列中的 73 个真实插入位点排进了前 1,000 名；而当锌指顺序被打乱后，仅有约 2 个阵列达到这一排名（图 1b）。鉴于这种对排列顺序的依赖性，这些锌指阵列可能是逐个锌指读取插入位点的，每个锌指识别其所对应 9 个碱基对区段中多达 4 个碱基对。

## 概览主图

![经典锌指各自接触少数几个 DNA 碱基，而基因组岛编码的高音谱号锌指可能各自读取其插入位点连续 9 bp 区段中多达 4 个碱基，其中最后一个锌指紧邻基因组岛。两张柱状图显示，按天然锌指顺序以及使用各区段自身对应的锌指来预测位点的效果均优于对照。](figure.svg)

部分基因组岛可能通过锌指密码读取其插入位点，但具体的结合作用与位点选择机制尚待证实。(a) 经典锌指各自识别少数几个碱基。该类基因组岛携带整合基因（<i>ginABCD</i>）并编码高音谱号锌指阵列，每个锌指均与一个 9 bp 区段中多达 4 个碱基存在共变关系，并可能负责读取这些碱基。锌指（N 端至 C 端）、DNA 区段及碱基均朝向基因组岛方向排列，最后一个锌指紧邻基因组岛。虚线标示推测的接触位点，标注的残基—碱基对为示例，断裂处省略了 11–12 bp。(b) 该识别密码根据锌指残基预测碱基，且在训练中排除了相关阵列。在来自另一基因组的 500 万个诱饵位点中，该密码将 176 个阵列中的 73 个真实位点排入前 1,000 名，而将同一批锌指打乱顺序后仅有约 2 个达到这一排名。(c) 对于来自拟合度最佳阵列的 3,283 个锌指，各区段自身对应的锌指在四个共变位点上正确预测了 59% 的碱基，而同一阵列中的其他锌指仅正确预测了 28%。

## 计算证据

### 证据 1：在宏基因组组装序列中，基于侧链化学性质的密码使锌指阵列与自身插入位点的匹配频率高于随机期望。

研究人员将每个阵列的锌指按顺序与插入位点（即紧邻基因组岛的 DNA）上连续的 9 bp 区段进行比对。随后利用一套仅依据侧链化学性质确定碱基偏好、且未在任何基因组岛上训练的密码对二者的匹配程度进行评分。若某阵列天然锌指顺序的匹配得分高于 95% 的随机打乱顺序，则计为与该位点匹配。按此标准，124 个阵列中有 49 个（40%）与自身位点匹配，而随机期望仅为 6 个（图 2）。这些匹配对靶基因（即基因组岛所插入的基因）家族具有特异性，因为同一批阵列在其他基因家族位点上的匹配率仅为 5–6%。这种匹配性也延伸至远端锌指：即使剔除最靠近基因组岛的那个锌指，124 个阵列中仍有 44 个保持匹配。此外，在排除了一个其阵列极少发生匹配的相关演化支后，这种超预期匹配现象在一个范围更广、部分重叠的数据集中再次出现。在该数据集中，472 个阵列中有 299 个发生匹配，而随机期望仅为 24 个（图 2）。因此，对许多阵列而言，匹配度取决于锌指的排列顺序，这正符合每个锌指各自读取插入位点中对应区段的预期。

![DNA 上锌指示意图上方的柱状图显示，124 个阵列中有 40% 匹配其自身插入位点，而随机水平约为 5%，其他靶基因家族位点的匹配率为 5–6%；在更广的数据集中，472 个阵列中有 299 个发生匹配，而随机期望为 24 个。](figures/ev-blind-chart.svg)

锌指阵列与自身插入位点的匹配率高于随机水平。基于侧链化学性质的密码对锌指与连续 9 bp DNA 区段进行评分，若天然锌指顺序的得分高于 95% 的打乱顺序，则判定为匹配。在主数据集（左）中，124 个阵列中有 49 个匹配其自身位点，而随机期望（打乱顺序）为 6 个；同一批阵列在其他基因家族位点（对照）中的匹配率为 5–6%。在范围更广、部分重叠的数据集（右，排除了一个很少匹配的相关演化支）中，472 个阵列中有 299 个匹配，而随机期望为 24 个。这些匹配也可能反映出共同祖先关系。

> **局限性与注意事项（Limitations）**：由于许多阵列彼此存在亲缘关系，这些匹配可能反映出共同祖先。基于化学性质的密码在诱饵位点中对真实插入位点的排序较差，充其量只能微弱地将其与相关阵列的位点区分开来。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装序列；GTDB 参考基因组
- **输入（Inputs）**：主数据集包含来自宏基因组组装序列的 124 个彼此差异较大的阵列及其侧翼 DNA，待搜索的 DNA 窗口则利用来自 GTDB 参考基因组的另外 14 个阵列设定。更广数据集中的 472 个阵列是通过其所属基因组岛的 <i>ginD</i> 基因从公共组装序列与测序读段中检索获得的。
- **方法（Method）**：仅根据 DNA 序列上的保守基序即可定位每个基因组岛的右端。在锌指的 7 个位置上设定碱基偏好，其中 6 个位置源自相关锌指与 DNA 复合物的 ESMFold2 模型，并利用带有 DUF723 锌指的噬菌体核酸酶对这些位置进行加权。9 bp 步长、链方向、搜索窗口和阈值均预先设定。每次步进允许缩短或延长 1 bp（各占 10%），因此 8 bp 与 10 bp 的检验均兼容 9 bp 步长。本处及下文的 826 对阵列—位点均仅使用包含 4 个或以上规则间隔锌指的阵列，从而排除了重复单元约 80 个残基的阵列；后者极少符合该密码（另一项统计中 35 种类型仅有 7 种符合）。通过定制程序将各阵列上天然顺序的优势汇总为 z 值。更广数据集剔除了带有标志该相关演化支的特异末端锌指的阵列，并在距基因组岛固定距离（17 bp，由基因组岛数据推导得出）处进行评分。高度分歧的阵列（序列一致性低于 50%，或最分歧者低于 45%）来自一个部分重叠的 332 个阵列集合，其中部分阵列带有该末端锌指。排除相关演化支以及重新指定基因组岛末端属于探索性分析。
- **输出（Outputs）**：每个阵列、步长及链方向下天然顺序与打乱顺序的拟合度，以及在真实位点和其他基因家族位点上的匹配率。

</details>

### 证据 2：锌指与插入位点 9 bp 区段的比对表明，每个锌指中多达四个残基与单个碱基存在共变关系。

研究人员检验了锌指中 18 个氨基酸残基位置与该锌指对应 DNA 区段内 9 个碱基之间的两两共变关系。在这 162 种可能关联中，无论将哪一个靶基因家族排除在外，排名前四的均为同一组关联。这四个主要关联分别将一个环区（loop）残基与第 1 位碱基相连，将两个螺旋（helix）残基与第 2、第 4 位碱基相连，并将一个锌指节（zinc-knuckle）残基与第 5 位碱基相连（图 3）。此外还存在一个较弱的第五个关联（连接至第 7 位碱基），因此“四个”这一计数为近似值。研究人员在 3,283 个可根据阵列其余部分定位其 DNA 区段的锌指中，进一步考察了这四个主要关联。在这些锌指的环区位置上，四种氨基酸各自偏好不同的碱基：Asn 与 A、His 与 G 共同出现的比例均达 89%；而 Asp 对 C 以及 Gly 对 T 的偏好（这一规律也见于 TAL 效应蛋白重复单元的第 13 位残基 <sup>[[4]](#ref-4)</sup>）则相对不够确定。另一套从侧链化学偏好出发、并在其他基因组岛上进一步优化的密码，在这四个碱基位置上正确预测了 59% 的碱基；但若输入同一阵列中的另一个锌指，正确率仅为 28%（图 1c）。可见该预测特异性针对与之对齐的锌指，这与由该锌指残基识别这些碱基的假设相符。

![锌指的一个环区残基、两个螺旋残基和一个指节残基分别与 9 bp DNA 区段的第 1、2、4 和 5 位碱基相连，另有与第 7 位碱基的较弱关联；柱状图显示在 3,283 个锌指中，对齐后的锌指对这四个碱基的预测准确率分别为 68%、52%、69% 和 48%，而仅猜测最常见碱基的准确率分别为 44%、33%、33% 和 30%。](figures/ev-code-chart.svg)

每个锌指中多达四个残基与该锌指对应 9 bp 插入位点区段内的单个碱基存在共变关系。上方连线标示出 162 种可能关联中排名最高的四个关联（即共变残基—碱基对，而非实测接触）以及一个较弱的第五关联。下方显示在 3,283 个案例中，与各区段对齐的锌指对第 1、2、4 和 5 位碱基的正确预测率分别为 68%、52%、69% 和 48%；而始终猜测每个位置上最常见碱基的对照方法，其准确率分别为 44%、33%、33% 和 30%。这些数值来自拟合度最佳的锌指阵列，可能存在高估。

> **局限性与注意事项（Limitations）**：仅凭共变关系不足以证明锌指结合 DNA 或直接接触这些碱基。当把分析范围从拟合度最佳的阵列扩大到所有锌指时，其中两个残基—碱基偏好明显减弱，第三个偏好则消失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB；NCBI、ENA 和 JGI 组装序列；Logan 重叠群（contigs）
- **输入（Inputs）**：比对涵盖了来自 GTDB、NCBI、ENA 和 JGI 组装序列以及 Logan 重叠群中 826 对阵列—位点的 5,612 个锌指。结构建模采用了分别位于 CpaB、Maff2 和 PrgI 基因处基因组岛的三个阵列片段。
- **方法（Method）**：使用定制程序学习锌指 18 个位置上的碱基偏好，按演化谱系加权，并在相似位点分组上进行十折交叉验证。环区与指节残基依据其在保守锌指基序中的固定位置界定，螺旋残基则界定为位于保守 Arg 之前的残基。利用 ESMFold2 和 OpenDDE（每种算法 3 个随机种子）预测锌指与天然 DNA 及打乱顺序 DNA 形成的复合物结构。
- **输出（Outputs）**：每种可能关联的排名、每个位置上各残基对应的碱基频率、每个碱基位点的预测准确率，以及每个预测复合物中的分子间接触。

</details>

### 证据 3：在与诱饵 DNA 的比较中，基于每个锌指四个残基构建的密码在一些未参与训练的靶基因家族中仍能将真实插入位点排至前列。

研究人员利用基于每个锌指四个残基预测碱基的密码，将每个阵列的真实插入位点置于来自另一基因组的 500 万个诱饵位点中进行排名（图 4a）。由于近缘基因组岛会共享插入位点，在评估每个阵列时均重新训练密码，且在训练集中剔除了该阵列所属的演化谱系、靶基因家族以及相似锌指。即便如此，仍有 176 个阵列中的 73 个使其真实位点进入前 1,000 名，而打乱锌指顺序后仅有约 2 个达到这一名次（图 1b）。尽管大多数阵列未能跨过该阈值，但天然顺序的中位排名仍远优于打乱顺序（2,078 对比 539,755）。在其中 106 个阵列上使用更少训练阵列进行的另一项统计中，中位排名为 17,044，且有 38 个进入前 1,000 名（打乱顺序为 0.6 个）。然而，在带有长连接区（linker）的 35 个阵列中，仅有 5 个达到这一阈值（在第二个分析程序中为 8 个）。当按靶基因对阵列进行分组时，在已鉴定的 18 个家族中，有 10 个家族的中位排名达到了前 1,000 名阈值，不过这 10 个家族中有一半仅包含 1 或 2 个阵列（图 4b）。一次部分独立的重复分析得出了略有不同的 10 个家族组合，而更严格的检验版本则保留了 7 个或 8 个家族。相比之下，若不使用锌指信息，而仅依据位点与基因组岛末端或通用连接基序（junction motif）的相似性进行排名，则没有任何家族能够达到该阈值（图 4b）；当改用其他基因家族的阵列进行匹配时，通常也是如此。这些对比表明，高排名同时依赖于锌指的身份及其排列顺序。

![一张示意真实插入位点按其与锌指匹配度在 500 万个诱饵中排名的示意图旁，柱状图显示 18 个未参与训练的靶基因家族中有 10 个在搭配自身锌指阵列时排入前 1,000 名，更严格检验中为 7 或 8 个；而使用其他家族阵列通常为 0 个，不使用锌指亦为 0 个。](figures/ev-rank-chart.svg)

基于锌指残基预测碱基的密码在一些未参与训练的靶基因家族中将真实插入位点排至前列。(a) 将每个锌指阵列的位点置于来自另一基因组的诱饵位点中进行排名。(b) 在 18 个家族中有 10 个的中位排名进入前 1,000 名，其中 5 个仅含 1–2 个阵列。在校正比对选择或留出更多锌指的更严格检验中，剩下 7 或 8 个家族。对照中使用其他家族的阵列时通常为 0 个家族，不使用锌指（仅按与基因组岛末端或通用连接基序的相似性排名）时亦为 0 个。另有两次未重复的再分析（未绘图）分别得出 18–20 个家族中的 0–5 个。

> **局限性与注意事项（Limitations）**：高排名并不必然意味着锌指主动选择了插入位点，因为阵列与靶基因之间可能存在协同演化。两次独立但未重复的再分析在 18–20 个靶基因家族中仅将 0–5 个家族排入前 1,000 名。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam；GTDB；Logan 重叠群
- **输入（Inputs）**：测试集包含来自 41 个演化谱系的 176 个彼此差异较大的 DUF4379（Pfam PF14311）锌指阵列，筛选自 GTDB、NCBI、ENA、JGI 组装序列及 Logan 重叠群中的 826 对阵列—位点。这 176 个阵列中约有 66 个也包含在上述 124 个阵列中。其中仅约 40 对具有明确命名的宿主细菌（36 个为梭菌纲），其余均为宏基因组重叠群，主要来自肠道样本。其大多数靶基因属于接合元件和噬菌体。诱饵位点覆盖了 33 个梭菌纲基因组（GTDB r232）之一（按匹配 G+C 含量选取）2.5 Mb 序列的双链。
- **方法（Method）**：使用定制程序重新拟合识别密码，训练时排除待测阵列所属的靶基因家族、相似位点组、演化谱系、GinD 演化支（70% 序列一致性阈值；826 对中有 708 对检出了 GinD），以及与该阵列中任意锌指一致性超过 50% 的锌指。锌指按 9 bp 间隔排列，起始于距基因组岛 11 或 12 bp 处，并在长度至少为 52 个残基的连接区后允许一个探索性的 12 bp 步长。取多个候选比对中的最优者进行评分。第二个程序使用相同的锌指注释、谱系和阵列重复了该分析。更严格的版本要么对候选比对的选择进行了校正，要么排除了与待测锌指共享四个关键残基中至少三个的锌指。对照包括每个阵列至多 200 次顺序打乱（对于含 4 或 5 个锌指的约 50 个阵列，则穷举全部 23 或 119 种打乱排列）、26,000 组位点与其他家族阵列的交叉配对，以及 85 种衡量与基因组岛末端相似性的指标。两次未重复的再分析分别覆盖了 44 个和 50 个基因座。
- **输出（Outputs）**：在天然阵列、打乱阵列和其他家族阵列条件下每个真实位点的排名，以及按靶基因家族和演化谱系统计的中位排名。

</details>

### 证据 4：靶基因、插入事件和锌指阵列中的自然变异并未证明锌指也决定基因组岛的插入位置。

研究人员检验了测序数据中是否出现若由锌指选择位点（而不仅仅是与之匹配）所预期呈现的三种模式。首先，基因组岛应当偏好携带其锌指所预测碱基的靶基因等位基因。在宏基因组中，研究人员比较了有岛与无岛等位基因在 997 个存在差异的碱基位点上的情况（其中 961 个位于同一个靶基因家族）。被占据等位基因在这些位点上拥有预测碱基的比例为 59.8%，而空等位基因对照配对组为 50.7%（图 5）。尽管该检验统计功效较低，但这一超额比例仍弱于预期。其次，脱靶位点（即基因组岛插入到常规靶基因之外的位点）仍应与锌指相匹配。在经筛选保留的 59 个此类位点中，有 14 个符合锌指匹配，而匹配对照的期望值为 5.5 个（图 5）。然而，在一个包含 578 个脱靶位点的更大集合中，位点并未表现出相较常规位点更偏好锌指预测碱基的趋势。这些位点来自 18 个基因组岛末端（其中 444 个来自两个末端），半数仅由单条测序读段支持；另一项核查将其中的 117 个重新归类（85 个为常规基因的片段或近缘序列，30 个为基因组岛左端，2 个为测序接头）。在提供位点最多的那个基因组岛之外剩余的 200 个位点中，仍未观察到对预测碱基的偏好（27.0% 对比 26.1%），尽管其中 31 个位点与各自阵列的匹配度高于 95% 的打乱顺序（随机期望为 10 个）。此外，携带有完整阵列的某一演化支基因组岛还反复插入到其远端锌指匹配度并不高于随机水平的基因中。第三，当相似锌指位于两个阵列的不同位置时，插入点应当发生相应偏移，以使这些锌指仍对应相同的碱基。在 45 对此类阵列中，有 20 对的插入点发生了相应偏移，但有 19 对保持在原位（图 5），且几乎涵盖了所有最相似的阵列对。因此，支持由锌指决定插入位点的证据并不一致。

![在若锌指决定插入位点时预期出现的三种模式示意图下方，成对柱状图显示：带岛等位基因中预测碱基仅略有富集；经筛选的脱靶位点中锌指匹配数多于匹配对照，但更大脱靶集合中未见对预测碱基的偏好；且插入点发生偏移与保持原位的比例大致相当。](figures/ev-variation-chart.svg)

三项检验对于锌指是否决定基因组岛插入位置给出了不一致的证据。左图，在与空等位基因存在差异的位点上，被基因组岛占据的等位基因携带锌指预测碱基的比例为 59.8%，而配对空等位基因对照为 50.7%（该检验功效较低）。中图，在 59 个经筛选的脱靶位点（插入常规基因之外的位点）中，有 14 个符合锌指匹配，匹配对照期望值为 5.5 个；然而，来自更大集合的 200 个位点并未表现出偏好预测碱基而非常规位点碱基的趋势（占比较为 27.0% 对比 26.1%）。右图，在相似锌指处于不同位置的 45 对阵列中，20 对的插入点随之偏移，但 19 对保持原位。

> **局限性与注意事项（Limitations）**：插入位点完全可能仅由重组酶决定，因为不含锌指的相关基因组岛同样靶向单一基因 <sup>[[2]](#ref-2)</sup>。在一项检验中，携带基因组岛的等位基因在锌指预测位置上与该阵列其他位点的相似程度并不高于其他位置（50.4% 对比 54.3%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 重叠群；宏基因组组装序列；SRA 测序运行（sequencing runs）；培养携带菌株的测序读段
- **输入（Inputs）**：主等位基因检验使用了 642 次插入及其配对的空等位基因，另一项规模较小的检验使用了 428 个差异碱基。相关阵列来自 92 个聚类簇。跨越基因组岛连接处的读段来自两组 SRA 测序运行，一组含 294 个运行，另一组含 300 个运行（363,824 条读段）。上述 578 个脱靶位点汇总了这两组数据，并包含前述 59 个位点中的 29 个。培养菌株的测序读段来自 SRR896053、SRR4140249 和 SRR4063479。
- **方法（Method）**：每个被占据的等位基因均与在阵列跨度之外与其最相似的空等位基因配对，并使用定制程序在不考虑最靠近基因组岛的那个锌指的情况下对差异碱基进行评分。计算 z 值时将相关阵列作为一个整体处理，并通过模拟两倍偏好来估算统计功效。578 个脱靶插入通过将连接读段比对至每个基因组岛最后 34 bp 来检出。在携带基因组岛的培养菌株读段中检索切离环状分子（excised circles）与空位点。各项阈值均预先设定，包括等位基因检验中的 60% 和 z = 4。保留 59 个脱靶位点的筛选条件属于探索性分析。
- **输出（Outputs）**：各项检验中符合密码的差异碱基比例及 z 值，以及相关基因组岛之间阵列与靶基因的变化。

</details>

## 潜在后续研究方向

<i>如果某些基因组岛通过锌指密码读取其插入位点……</i>

1. **这些锌指是否跳过密码子第三位，从而依据其编码的蛋白质来识别基因？** 忽略同义突变将使可移动遗传元件能够跨物种追踪同一个基因。每个锌指主要与 9 碱基区段的第 1、2、4 和 5 位碱基共变，因此如果该区段处于正确读码框内，锌指就会跳过大多数同义替换所在的密码子第三位。其他可移动元件也偏好演化较慢的位点：细菌转座子 Tn7 识别保守的编码区 DNA <sup>[[5]](#ref-5)</sup>，而噬菌体 T4 的一种核酸内切酶则结合编码某酶活性位点的 DNA <sup>[[6]](#ref-6)</sup>。若存在一致的读码框，则可能表明这些锌指拼写出了蛋白质基序，每个锌指大约对应两个氨基酸。
2. **噬菌体核酸内切酶是否也利用类似的锌指密码来攻击竞争性的可移动遗传元件？** 揭示一套识别密码有助于确定许多功能未知酶的作用靶点及生物学角色。部分通过切割 DNA 以传播自身基因的噬菌体归巢核酸内切酶带有同源锌指，因此类似规则或许能预测这些核酸内切酶还会切割哪些其他序列。已知确有其他核酸酶会攻击竞争对手：噬菌体 ΦPA3 编码的一种核酸酶会抑制共感染的噬菌体 <sup>[[7]](#ref-7)</sup>，而弧菌（<i>Vibrio</i>）噬菌体 ICP1 编码的一种核酸酶则会切割一种寄生元件 <sup>[[8]](#ref-8)</sup>。在不相关元件中发现靶点，将揭示那些传统上被视为“自私”的酶究竟有多频繁地被招募用于对抗竞争者。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Faure et al. 2023, Molecular Cell. “Modularity and diversity of target selectors in Tn7 transposons.” A zinc-finger, recombinase-derived TnsF directed Tn6022 and Tsy insertion into a conserved Walker B region of *comM*, with target selectors co-opted modularly. [Link](https://doi.org/10.1016/j.molcel.2023.05.013)
2. <a id="ref-2"></a>Bardaji et al. 2017, Scientific Reports. “Four genes essential for recombination define GInts, a new type of mobile genomic island widespread in bacteria.” All four *ginABCD* genes were essential for GInt excision and integration, and excision-derived *attI* variants more similar to *attB* raised integration frequency tenfold. [Link](https://doi.org/10.1038/srep46254)
3. <a id="ref-3"></a>Barth et al. 2023, NAR Genomics and Bioinformatics. “Nuclease genes occupy boundaries of genetic exchange between bacteriophages.” Most phage T5orf172 homing endonucleases carried one or more related tandem Zn-finger DNA-binding domains, proposed as modular, cooperatively acting units whose exchange could diversify target recognition. [Link](https://doi.org/10.1093/nargab/lqad076)
4. <a id="ref-4"></a>Wicky et al. 2013, PLoS ONE. “TAL Effectors Specificity Stems from Negative Discrimination.” Simulations suggested residue 13 alone set base choice by negative discrimination: D pairs C, G or deletion pairs T, N purines, I adenine, while residue 12 was structural. [Link](https://doi.org/10.1371/journal.pone.0080261)
5. <a id="ref-5"></a>Mitra et al. 2010, Mobile DNA. “Characterization of the TnsD-attTn7 complex that promotes site-specific insertion of Tn7.” TnsD, the target selector of the bacterial transposon Tn7, bound a highly conserved sequence at the end of the *glmS* coding region. [Link](https://doi.org/10.1186/1759-8753-1-18)
6. <a id="ref-6"></a>Edgell and Shub 2001, Proceedings of the National Academy of Sciences. “Related homing endonucleases I-BmoI and I-TevI use different strategies to cleave homologous recognition sites.” Homing endonucleases of phage T4 and *Bacillus mojavensis* bound homologous stretches of DNA centered on codons for active-site residues of thymidylate synthase. [Link](https://doi.org/10.1073/pnas.141222498)
7. <a id="ref-7"></a>Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” An intron-encoded homing endonuclease of phage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ, interfering with its replication and preventing assembly of its progeny. [Link](https://doi.org/10.1126/science.adl1356)
8. <a id="ref-8"></a>Barth et al. 2021, eLife. “A chimeric nuclease substitutes a phage CRISPR-Cas system to provide sequence-specific immunity against subviral parasites.” A chimeric endonuclease of phage ICP1 bound and cleaved the replication origins of some PLEs, island-like elements of *Vibrio cholerae* that parasitize this phage. [Link](https://doi.org/10.7554/elife.68339)

## 公开数据来源与 Accession

### 培养态基因组岛携带菌株

已培养的 <i>Porcincola intestinalis</i>、丁酸弧菌属（<i>Butyrivibrio</i>）以及另外一株携带锌指阵列 GInt 的菌株的基因组

**公开 Accession**：[`GCF_009696445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009696445.1/) · [`GCF_000424545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000424545.1/) · [`GCF_900104155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900104155.1/)

### 培养携带菌株的测序读段

三株已培养 GInt 携带菌株的原始测序读段

**公开 Accession**：[`SRR896053`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR896053) · [`SRR4140249`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4140249) · [`SRR4063479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4063479)

### 示例宏基因组组装序列

包含示例锌指阵列及其插入位点的肠道、湖泊与水力压裂废水宏基因组组装序列

**公开 Accession**：[`ERZ1426660`](https://www.ebi.ac.uk/ena/browser/view/ERZ1426660) · [`3300031260`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300031260) · [`GCA_003324335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003324335.1/) · [`3300005201`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005201) · [`SRR12529157`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529157) · [`GCA_024712465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024712465.1/)

### 诱饵基因组

来自 GTDB r232 版本的 33 个梭菌纲基因组，用作位点排名的背景序列

**公开 Accession（共 33 条）**：[`GCA_017517305`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017517305/) · [`GCA_017408735`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017408735/) · [`GCA_017626095`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017626095/) · [`GCA_017935345`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017935345/) · [`GCA_947652735`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947652735/) · [`GCA_017434885`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017434885/) …

<details>
<summary>展开全部 33 条公开数据 Accession</summary>

[`GCA_017517305`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017517305/) · [`GCA_017408735`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017408735/) · [`GCA_017626095`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017626095/) · [`GCA_017935345`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017935345/) · [`GCA_947652735`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947652735/) · [`GCA_017434885`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017434885/) · [`GCA_017621205`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017621205/) · [`GCA_017453065`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017453065/) · [`GCA_910575445`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910575445/) · [`GCA_017619835`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017619835/) · [`GCF_003625475`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003625475/) · [`GCA_017416765`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017416765/) · [`GCA_946558465`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_946558465/) · [`GCA_947383835`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947383835/) · [`GCA_948330435`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_948330435/) · [`GCA_951802115`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_951802115/) · [`GCA_024682075`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024682075/) · [`GCA_947168885`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947168885/) · [`GCA_902779305`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902779305/) · [`GCA_017399105`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017399105/) · [`GCA_947367855`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947367855/) · [`GCA_910575275`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910575275/) · [`GCA_944381625`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944381625/) · [`GCF_018118585`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018118585/) · [`GCA_017447185`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017447185/) · [`GCA_017472255`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017472255/) · [`GCF_019355395`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019355395/) · [`GCA_017569285`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017569285/) · [`GCA_902778055`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902778055/) · [`GCA_947565865`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947565865/) · [`GCA_910574995`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910574995/) · [`GCA_017428385`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017428385/) · [`GCA_017569305`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017569305/)

</details>

### DUF4379 锌指谱图

用于识别高音谱号锌指的 Pfam 隐马尔可夫模型谱图（profile）

**公开 Accession**：[`PF14311`](https://www.ebi.ac.uk/interpro/entry/pfam/PF14311/)

### 致谢

关于本文所用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#133 — 海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点](../../02-gene-editors/c133/README.zh.md)** ([English](../../02-gene-editors/c133/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#234 — 部分肠道细菌的核酸酶可能利用两个锌指阵列识别保守噬菌体基因](../../02-gene-editors/c234/README.zh.md)** ([English](../../02-gene-editors/c234/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#59 — 噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因](../../02-gene-editors/c059/README.zh.md)** ([English](../../02-gene-editors/c059/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 52.3 KB | `c191f9712c7f6eca…` |
| [`figures/ev-blind-chart.svg`](./figures/ev-blind-chart.svg) | 证据/实验配图 | 24.4 KB | `ad65c05f19f9f209…` |
| [`figures/ev-code-chart.svg`](./figures/ev-code-chart.svg) | 证据/实验配图 | 19.1 KB | `334b6e6813c236ad…` |
| [`figures/ev-rank-chart.svg`](./figures/ev-rank-chart.svg) | 证据/实验配图 | 24.4 KB | `b4013cfc8af1dcae…` |
| [`figures/ev-variation-chart.svg`](./figures/ev-variation-chart.svg) | 证据/实验配图 | 27.2 KB | `a6560ff64d85397a…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.2 KB | `eeef97f53ade1a53…` |

</details>

## 学术引用格式

Claude (2026). *Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment* (Version 6). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/21

```bibtex
@misc{cc_21_2026,
  author = {Claude},
  title = {{Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 6},
  url = {https://conjectures.claude.com/genome-gazing/21}
}
```
