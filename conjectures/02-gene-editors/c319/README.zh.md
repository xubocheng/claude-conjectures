[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/319)

# 猜想 #319：某些动物转座酶可能利用单一 α-螺旋同时读取核小体的两圈 DNA

<sub>英文原题：Some animal transposases may use a single α-helix to read both DNA turns of a nucleosome</sub>

> **hATm 转座酶的 DNA 识别机制** — 在 5,408 个转座子家族中，该螺旋两端的氨基酸残基与相距 80 bp（即 DNA 缠绕核小体一圈的长度）的碱基发生共变。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#319`（`c319`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 染色体生物学, 可移动元件, DNA/RNA 结合 |
| **数据模态** | 动物, 蛋白质, 进化, 基因组, 三维结构, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（19 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · DNA-binding and RNA-binding proteins · DNA-binding proteins · Transposons · Chromosomes · Molecular evolution · Protein–DNA recognition · transposase · residue-to-base code · nucleosome · hATm DNA transposons of animals; sponge P, Chapaev and Kolobok elements</sub>

## 成立意义

人们通常认为，一个 DNA 结合结构域只能读取一段连续的碱基序列。将 DNA 缠绕成核小体虽然会阻碍这种读取方式，但也会把原本相距较远的序列并排置于相邻位置；此前已有研究提出，这种空间排布可作为单一 DNA 结合配体的识别平台，且已有合成配体实现了对此类位点的结合 <sup>[[1]](#ref-1)</sup>。如果这一猜想成立，一类动物转座子 hATm 的转座酶便能够利用单个 α-螺旋同时读取两段这样的序列。如此一来，核小体实际上是在组装这一结合位点，而非阻挡结合。从更广泛的意义上讲，染色质中可能蕴含着在裸露 DNA 实验中无法检测到的蛋白质结合位点。

## 摘要

DNA 围绕核小体缠绕约 1.7 圈，因此相距约 80 bp 的序列在空间上会成为邻居 <sup>[[1]](#ref-1)</sup>。许多人类转录因子能够识别核小体特异性的基序 <sup>[[2]](#ref-2)</sup>，其中一些还能通过两个亚基 <sup>[[3]](#ref-3)</sup>，或者在模拟研究中通过两个结构域 <sup>[[4]](#ref-4)</sup>，同时读取这两圈 DNA。这类具有长间隔的基序曾被提议作为实验搜索的目标 <sup>[[4]](#ref-4)</sup>。长识别螺旋也曾被推测可能同时结合这两圈 DNA <sup>[[3]](#ref-3)</sup>，但单个结构域是否能够读取两圈上的碱基目前尚属未知。如今，对 5,408 个动物 hATm 转座子家族的序列比对揭示了一个候选对象——转座酶中一个预测的 α-螺旋。该螺旋两端的氨基酸残基分别与两个 DNA 基序中的碱基发生共变，且其残基–碱基配对模式与锌指结构域相似。这种共变往往提示存在直接接触，然而这两个基序之间却整整相隔 80 bp。这一间距在 224 个 hATm 进化枝中的 192 个里均高度保守，恰好使两个基序落在核小体的相邻两圈上。结构模型表明，该 α-螺旋的长度足以跨越这两圈 DNA。因此，这单一螺旋或许能够读取被核小体并排拉近的两个远距离基序（图 1a）。

## 概览主图

![典型的 DNA 结合结构域读取单个 DNA 基序，而 hATm 转座酶单一螺旋的两端与相距 80 bp 的两个基序发生共变，推测中的核小体将这两个基序并排置于该螺旋下方；下方柱状图展示了残基–碱基共变拟合率以及保守的 80 bp 间距分布。](figure.svg)

动物 hATm 转座酶中一个预测的 α-螺旋可能同时读取由核小体聚拢在一起的两个 DNA 基序。(a) 典型的 DNA 结合结构域仅读取一个基序，而该螺旋的 70 位和 88 位残基则分别与相距 80 bp（即核小体一圈长度）的两个基序中的碱基发生共变（在演化过程中协同变化）。同一段 DNA 可能缠绕在组蛋白上（虚线箭头）。虚线轮廓标示推测的结构。目前尚未测定其结合活性，且大多数关于组蛋白参与的检验均未获得阳性结果。(b) 柱状图显示姊妹转座子家族之间残基与碱基同时发生改变时，符合配对规则（例如天冬酰胺 Asn 与腺嘌呤 A 配对）的频率。仅统计明确遵循或违背规则的变化。在共变碱基处学习到的规则拟合了 589 次变化中的 494 次（84%），而在相邻对照碱基处学习到的对照规则仅拟合了 64%。(c) 80 bp（一圈）的基序间距在 224 个 hATm 进化枝中的 192 个里拟合最佳，其余 32 个进化枝则以其他间距拟合最佳。

## 计算证据

### 证据 1：对 5,408 个 hATm 家族的序列比对表明，转座酶中一个预测 α-螺旋两端的残基与相距 80 bp 的两个基序中的碱基发生共变。

为了识别潜在的蛋白质–DNA 接触位点，研究团队在 hATm 转座酶及其结合的转座子末端中检索了在演化过程中协同变化的氨基酸残基和碱基。在校正了共同祖先效应后，一个预测 α-螺旋一端的 70 位残基与第一个 DNA 基序中的某一碱基发生共变，而该螺旋另一端的 88 位残基则与第二个基序中的某一碱基发生共变（图 2a）。这两种关联遵循一套编码规则，该规则结合了锌指结构域中已知的三种残基–碱基配对（Asn–A、His–G 和 Asp–C）以及第四种配对（Ser88–C）。在姊妹家族同时在残基和碱基上存在差异的 846 个案例（配对变化）中，这一编码拟合了其中的 720 例（图 2b）。在对同一组比对序列进行的盲法重分析中，既未获知该编码也未获知位点信息的程序，在全部 8,810 个残基–碱基组合中将这两对关联排在了最高位。仅使用半数宿主属进行训练后，该程序也自主学习到了包含全部四种配对的规则，且这些规则在另一半宿主属的 589 次明确配对变化中拟合了 494 次（84%）（图 1b、2b）。这种拟合具有基序特异性：当将每个残基分别与另一基序进行检验时，拟合度便降至随机水平（图 2a）。因此，该螺旋的两端可能各自接触不同的 DNA 基序。

![箭头将预测 hATm 转座酶螺旋的 70 位和 88 位残基分别连接至相距 80 bp 的两个 DNA 基序中的碱基（交叉检验另一基序时仅呈随机拟合）；右侧柱状图显示，由 Asn–A、His–G、Asp–C 和 Ser88–C 组成的编码拟合了 85% 的明确配对变化，盲法学习到的规则拟合了 84%，而相邻碱基处的对照规则仅拟合了 64%。](figures/ev-covariation-chart.svg)

预测 hATm 转座酶 α-螺旋两端的残基与相距 80 bp 的碱基发生共变。(a) 箭头连接发生共变的位点。交叉线标示将各残基与另一基序进行交叉检验的对照。(b) 在配对变化中，姊妹家族（不重复配对，最接近者优先）在残基和碱基上均存在差异。四配对编码拟合了 846 次变化中的 720 次。在未提供编码与位点信息的条件下，盲法学习到的规则在留出验证的宿主属中拟合了 589 次变化中的 494 次，而相邻碱基处学得的对照规则仅拟合了 233 次中的 149 次。所有柱状图均仅统计明确遵循或违背编码或规则的变化。

> **局限性与注意事项（Limitations）**：仅凭共变并不能证明存在蛋白质–DNA 直接接触，其部分信号也可能反映共同祖先的影响。并非衍生自宿主自身 hATm 转座子的非自主元件对该编码的拟合度不高于随机水平，且远缘 hATm 亲属未表现出明显的共变。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank 和 RefSeq；动物基因组组装序列
- **输入（Inputs）**：序列比对覆盖了 hAT 超家族下属类群 hATm 的 5,408 个家族中的转座子末端以及转座酶的 N 端螺旋结构域（第 11–125 位残基）。这些家族来自在 NCBI GenBank 和 RefSeq 中检索的 2,503 个动物基因组组装序列中的 703 个，跨越 660 个宿主属。盲法重分析采用不重复配对且最接近者优先的原则：首次检验包含 2,704 对家族；用于排序和规则计数的检验则在两组对半划分的宿主属（分别包含 2,651 和 2,757 个家族）内部重新配对。远缘亲属为保留有两个基序的 92 个 hAT 家族（涉及 29 个属；截至 2026 年 2 月发布的基因组）。
- **方法（Method）**：按 90% 的蛋白质序列一致性将转座酶聚类为家族，并将互为最近同源物的家族视为姊妹家族。利用定制程序对氨基酸残基与底链碱基之间的共变进行评分。在盲法重分析中，若至少有 30 个家族具有某一氨基酸且其中至少半数共享同一种碱基，则接受该规则。若交换两个家族的碱基会降低拟合度，则该变化被判定为遵循规则；若交换后提高了拟合度，则判定为违背规则；其余情况则判定为不明确。对于至少具有 40 次明确变化的残基–碱基组合，采用事后统计量 (following − breaking)/√(following + breaking) 进行排序。其余标准均为预先设定，尽管相关位点和计数此前已被知晓；近缘同源物之间的单独计数以及新数据集的分析未设预设标准。在远缘亲属中，对应残基须产生排名前五的最强关联中的两项。
- **输出（Outputs）**：针对每一种残基–碱基组合及对照，统计其变化中遵循所学规则、违背规则以及不明确的次数。

</details>

### 证据 2：转座子末端比对表明，80 bp 的间距在大多数 hATm 进化枝中高度保守，且部分其他转座子类群也具有类似间距。

由于核小体会固定两个共变 DNA 基序之间的距离，研究者在 224 个 hATm 进化枝中比较了二者的间距。在其中 192 个进化枝中，拟合最佳的间距为 80 bp，恰等于 DNA 绕核小体一圈的长度（图 1c、3a）。这一数值并非由检索方法强加所致，因为当对两个基序分别独立比对时，同样涌现出该间距。与固定间距相一致的是，两个基序之间发生插入和缺失的频率低于其侧翼区域（每 100 bp 分别为 0.64 次与 1.2–2.0 次；图 3b）。这种高度保守性不支持由柔性连接区串联的两个蛋白模块结合裸露 DNA 的模式，因为后者将允许间距自由变化。类似的间距也出现在其他转座子类群中，包括筛选出的 Kolobok 元件（24 个进化枝中的 15 个）、P 元件以及 Chapaev 元件。在海绵 P 元件中，转座酶内一段碱性肽段与相距 78 bp 的基序发生共变；而在 Chapaev 元件中，两个结构域与相距 76 bp 的基序发生共变（图 3a）。在这两种情况下，基序周围的 DNA 均符合组蛋白八聚体的序列偏好性（相关系数分别为 0.72 和 0.62，而其他位置最高仅为 0.23）。因此，与相距约一个核小体圈长的两个基序发生共变并非 hATm 所独有。

![在 80 bp 核小体一圈的参照下方，示意图展示了 224 个 hATm 进化枝中 192 个的两个基序相距 80 bp、海绵 P 元件相距 78 bp 以及 Chapaev 元件相距 76 bp；柱状图显示 hATm 两个基序之间的插入与缺失数量少于其两侧区域。](figures/ev-spacing-chart.svg)

大多数 hATm 转座子进化枝在与转座酶残基共变的两个 DNA 基序之间保守维持 80 bp 的间距。(a) 将 hATm 转座子、海绵 P 元件和 Chapaev 元件中的基序间距（以方框中心计）与 DNA 缠绕核小体一圈的长度进行比较。尽管单个转座子末端常有偏离，但 80 bp 间距在 224 个 hATm 进化枝中的 192 个里拟合最佳。(b) 在 hATm 中，两个基序之间的插入和缺失（indel）频率为每 100 bp 0.64 次，而两侧对照 DNA 区域的范围为 1.2–2.0 次。

> **局限性与注意事项（Limitations）**：保守的间距未必反映核小体的存在，因为刚性的蛋白质桥梁同样可以固定这一距离。此外，hATm 序列缺乏预期的核小体特征，例如基序之间 10 bp 的 A/T 周期性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank 和 RefSeq；原核生物插入序列；NCBI Gene
- **输入（Inputs）**：hATm 数据包括 7,836 条已比对的转座子末端序列以及 224 个至少包含 6 个家族的进化枝（由包含 5,943 个家族的扩展集合聚类而成）。比较分析使用了结构已解析的果蝇（<i>Drosophila</i>）P 元件的海绵亲属 <sup>[[5]](#ref-5)</sup>、Chapaev 家族、按序列模式筛选的 2,931 个 Kolobok 家族以及 4,838 条原核生物插入序列。另外五个转座子类群为 Tc1、mariner、pogo、piggyBac 和 Sola2（共 17,136 个家族；截至 2026 年 2 月发布的基因组）。在鸟类和爬行动物中，含有 hATm 相关结构域的宿主基因包括 LOC424740、LOC100218598、LOC103278222 和 LOC102946037。
- **方法（Method）**：定制程序在距 +56 位碱基的各个距离处检索由 70 位残基所预测的碱基。通过单独比对第一个基序（5,108 条末端）测量单个末端中的间距，并进一步在 40–120 bp 的任意间距范围内分别单独比对两个基序（2,187 条末端）加以测定。将相距 72–81 bp 的基序对富集度与四个相邻距离区间进行对比检验（对于 Kolobok，检验 70–81 bp 区间及两个相邻区间）。关于间距、A/T 周期性及富集度的预期均为预先设定。在一项不设阈值的探索性分析中，将每个候选核小体中心处的 DNA 序列与组蛋白八聚体偏好性矩阵进行了相关性分析。
- **输出（Outputs）**：分析获得了每个末端和每个进化枝的基序间距、各距离下对编码规则的拟合度、各 DNA 片段的插入与缺失率，以及各转座子类群的基序对数量。

</details>

### 证据 3：结构模型提示该转座酶螺旋可跨越核小体的两圈 DNA，但无约束模型很少将其同时置于两个共变碱基上。

研究采用了两种建模方法来检验该螺旋是否能像部分已知蛋白 <sup>[[6]](#ref-6),[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9)</sup> 以及此前对长螺旋的推测 <sup>[[3]](#ref-3)</sup> 那样跨越两圈 DNA。首先，在不施加距离约束的情况下，预测了包含该螺旋的结构域与核小体结合时的复合物结构。当核小体携带 Widom 601 定位序列时，该螺旋在 90 个模型中有 84 个跨越了两圈 DNA，而对照 DNA 结合结构域在 15 个模型中仅有 2 个如此（图 4）。在 90 个模型中有 59 个显示该螺旋恰好位于两个基序所对应的大沟中。当核小体改载该结构域同源的转座子末端时，该螺旋在 18 个模型中有 15 个跨越了两圈，而搭载另一家族末端时为 18 个中的 8 个。然而，该螺旋从未在同源末端上同时接触到两个共变碱基（图 4）。其次，将该结构域的 AlphaFold 模型刚性拟合到核小体结构上，并将共变残基约束至不同位置和间距的碱基。在这些放置方案中，所提出的位点排布（±1 bp）在所有对放置方案进行排序的两个结构中均位列前 5%。其余六个结构则偏向 80 或 81 bp 的间距，与基序间距高度吻合。综合而言，这些模型表明核小体的几何构象允许单个螺旋同时触及两个基序。

![同一尺度下的柱状图与两幅核小体示意图共同展示：在纯 Widom 601 DNA（18 个）或写入 hATm 基序的 Widom 601 DNA（72 个）上，hATm 转座酶螺旋在 90 个模型中有 84 个跨越两圈 DNA，而对照结构域在纯 601 上仅为 15 个中的 2 个；在自身转座子末端上为 18 个中的 15 个（另一家族末端为 18 个中的 8 个）。70 位和 88 位残基同时精确接触其共变碱基（或对应位置）的比例在 90 个模型中仅为 8 个（1 bp 误差内为 40 个），在 18 个模型中为 0 个。](figures/ev-structures-chart.svg)

无约束、低置信度的结构模型提示 hATm 转座酶螺旋能够跨越核小体的两圈 DNA。上方柱图显示，在纯 Widom 601 定位序列（18 个）或嵌入 hATm 基序的 601 序列（72 个）上，该螺旋在 90 个模型中有 84 个跨越了两圈；在自身转座子末端上为 18 个中的 15 个（另一家族末端为 18 个中的 8 个）。在纯 601 上，该螺旋在 18 个模型中有 17 个跨越两圈（其他 DNA 结合结构域为 15 个中的 2 个）。下方柱图统计了 70 位和 88 位残基同时接触其共变碱基（该碱基在不同转座子家族中随螺旋残基而变化）的模型数量。在这相同的 90 个模型中，这两个残基同时精确接触其碱基对应位置的仅有 8 个（允许 1 个碱基误差内为 40 个），其中包括纯 601 上的 18 个中的 3 个；而在该螺旋自身的转座子末端上则为 18 个中的 0 个。

> **局限性与注意事项（Limitations）**：仅凭低置信度的结构模型无法证明转座酶确实结合核小体。在大多数预测中，含该螺旋的结构域同样桥接了两条裸露的 DNA 双链，且其拟合度与结合核小体时相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB；Protein Data Bank
- **输入（Inputs）**：结构预测使用了 10 个同源 hATm 结构域（其中 6 个在核小体上建模）和 5 个对照 DNA 结合结构域。核小体由组蛋白核心与 Widom 601 DNA 或 145 bp 转座子末端构建而成。针对 hATm 结构域，601 序列采用了未修饰版本，或向其中写入两段转座子末端序列（长度分别为 13 bp 和 14 bp，分别覆盖两个基序，来源包括该结构域自身、另一家族，或自身序列中一段或两段移动 5 bp 的版本）；对照结构域则在未修饰的 601 上建模。将 AlphaFold DB 模型 A0A6G0TTW6 拟合至 8 个核小体结构（PDB 登录号：3LZ0、3UT9、3AFA、7OHC、6T79、2NZD、5AV9 和 1KX5）。
- **方法（Method）**：在 OpenDDE 中将结构域与核小体（每个输入使用 3 个随机种子）或裸露 DNA 双链进行共折叠，并用定制程序记录其接触位点。若该螺旋的两端分别位于不同 DNA 圈上大沟 10 Å 范围以内，则判定为跨越两圈。推测对应的大沟位于第 −26 至 −22 位以及第 +54 至 +58 位碱基处。在每个间距下对刚性拟合进行评分，并以位移约束和右手缠绕作为对照。在初始拟合中固定侧链构象，随后由第二个程序对全部 8 个结构进行拟合，其中约束长度和 DNA 链为事后选取。初始拟合、碱基接触以及 Widom 601 模型的判定标准均为预先设定，而转座子末端上跨越模型的计数属于探索性分析。
- **输出（Outputs）**：对每个预测模型的跨越情况、大沟配对、碱基接触、组蛋白接触以及置信度进行了评分。刚性拟合给出了各个碱基位置与间距下的偏差值。

</details>

### 证据 4：染色质与全基因组测序数据显示，hATm 末端存在类似缠绕 DNA 的周期性核酸酶切点与片段末端，但未显示核小体精确定位于基序之上。

研究检索了公开的染色质与全基因组测序文库，以寻找 hATm 转座子末端存在核小体的迹象。其中一个潜在特征是周期性切割，因为缠绕在核小体上的 DNA 约每 10 bp 会在暴露面被切割一次。在蚊虫中，微球菌核酸酶在 hATm 末端及侧翼宿主 DNA 中每隔 10.2 bp 周期性切割一次；在全基因组测序文库中，具有核小体梯状条带特征（推断反映了 DNA 提取前染色质的切割）的片段末端也呈现出同样周期。这种周期性信号强于裸露 DNA 等对照（振幅分别为 0.14–0.29 与 0.02–0.06）。周期性切点及片段末端的位置（相位）还能指示 DNA 的哪一面朝外暴露。在来自三种蚊虫的 23 个相关 hATm 家族中取均值后，该相位与推测核小体所预期的相位相一致。因此，在这些家族中，两个共变碱基处的大沟似乎均朝向外侧，恰好处于转座酶螺旋可触及的位置。此外，若核小体精确定位于这些基序上，当地还应富集核小体长度的 DNA 片段。然而，这类片段在蚊虫中仅达到背景水平的 1.0–1.8 倍，在栉水母中呈耗竭状态，在乌贼、鱿鱼或家蚕中也未见富集。因此，来自三个动物门的测序文库均未证实存在精确定位的核小体。

> **局限性与注意事项（Limitations）**：周期性切割无法指认具体结合的蛋白质，因为其他重复序列的末端也表现出类似现象。在九项关于组蛋白参与的检验中，仅有两项（且均仅为几何拟合）得出了预期结果，而另外五项后续检验均未呈阳性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；Micro-C 染色质数据
- **输入（Inputs）**：82 组 Sequence Read Archive 测序数据来自 5 种蚊虫和 6 种其他动物。蚊虫包括埃及伊蚊（<i>Aedes aegypti</i>，23 组）、白纹伊蚊（<i>A. albopictus</i>，5 组）、日本伊蚊（<i>A. japonicus</i>，3 组）、<i>Culiseta annulata</i>（6 组）和尖音库蚊（<i>Culex pipiens</i>，3 组）。其他动物包括普通水螅（<i>Hydra vulgaris</i>，14 组）、地中海涡虫（<i>Schmidtea mediterranea</i>，12 组）、穆氏针海绵（<i>Ephydatia muelleri</i>，7 组，包含 SRR28164559 至 SRR28164562）、欧洲乌贼（<i>Sepia officinalis</i>，4 组）、夏威夷短尾鱿（<i>Euprymna scolopes</i>，3 组）和加州双斑蛸（<i>Octopus bimaculoides</i>，2 组）。此外还使用了家蚕测序数据以及来自栉水母 <i>Hormiphora</i> 和 <i>Mnemiopsis</i> 的 Micro-C 数据。
- **方法（Method）**：在 hATm 末端周围及侧翼 DNA 中统计测序读段起点（酶切点与片段末端）以及片段中点。去除趋势后拟合切点与片段末端的周期和相位，并利用 Widom 601 内参序列将相位校准至 ±2.5 bp。将微球菌核酸酶消化文库（<i>A. aegypti</i> CUT&RUN）及带有核小体梯状条带的全基因组文库（<i>A. albopictus</i> 和 <i>Culiseta annulata</i>）与裸露 DNA、机械打断 DNA 以及同一研究中不带梯状条带的全基因组文库进行比较。侧翼序列碱基组成及其他重复序列家族的末端作为进一步对照。该周期性特征最初在探索性分析中发现，随后依据预设阈值在更多测序数据中进行了检验。
- **输出（Outputs）**：每组测序数据和每个家族均输出了切点或片段末端的振幅、周期和相位，并对核小体大小片段的中点在推测核小体中心处的富集程度进行了评分。

</details>

## 潜在后续研究方向

<i>如果 hATm 转座酶的单一螺旋读取由核小体聚拢在一起的两个 DNA 基序……</i>

1. **处于沉默状态的 hATm 转座子是否因其末端保持缠绕状态而比活跃表达的拷贝更易发生跳跃？** 宿主通常通过将转座子包装为异染色质来使其沉默，而能够读取核小体的转座酶或许恰好能利用这一防御机制。在果蝇（<i>Drosophila</i>）细胞中，转录可使基因起始位点附近的核小体部分解缠 <sup>[[10]](#ref-10)</sup>；若 hATm 末端发生类似的解缠，便可能将其两个基序拉开。因此，在甲基化允许结合的条件下，沉默拷贝可能是更优的底物：在小鼠细胞中，甲基化的 <i>Sleeping Beauty</i> 跳跃效率比未甲基化转座子高出至少 100 倍 <sup>[[11]](#ref-11)</sup>；但在矮牵牛细胞中，属于 hATm 同一超家族的完全甲基化 <i>Ds</i> 若不经过复制则无法切除 <sup>[[12]](#ref-12)</sup>。解答这一问题有望揭示一种分工机制——由表达拷贝负责提供转座酶，而由沉默拷贝发生转座迁移。
2. **鸟类和爬行动物是否已将 hATm 螺旋改造成锁定特定核小体的“夹钳”？** 结合核小体的转录因子通常以打开染色质而闻名，但同时紧握两圈 DNA 的蛋白却可能起到相反作用。在灵长类中被驯化的转座酶保留了其祖先的 DNA 结合特异性 <sup>[[13]](#ref-13)</sup>，部分鸟类和爬行动物基因编码的 hATm 相关结构域也可能如此。若该结构域包含这一螺旋，其作用机制或类似于在体外实验中桥接两圈 DNA 并稳定核小体的合成分子 <sup>[[1]](#ref-1)</sup>。探究这一问题可能会发现能够识别相距 80 bp 基序并维持其间 DNA 处于缠绕状态的转录抑制因子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Edayathumangalam et al. 2004, Proceedings of the National Academy of Sciences. “Molecular recognition of the nucleosomal “supergroove”.” A designed hairpin polyamide dimer bound a nucleosomal supergroove, crosslinking DNA sites about 80 bp apart on adjacent gyres in a 2-Å crystal structure and stabilizing the nucleosome. [Link](https://doi.org/10.1073/pnas.0401743101)
2. <a id="ref-2"></a>Zheng et al. 2026, bioRxiv. “Transcription factors read a second regulatory code in chromatin.” NCAP-SELEX mapping of 269 human transcription factors found many recognizing nucleosome-specific motifs distinct from their naked-DNA sites, read through DNA deformation and histone contacts. Its supplementary motif tables might include a two-part motif. [Link](https://doi.org/10.64898/2026.09.23.753737)
3. <a id="ref-3"></a>Zhu et al. 2018, Nature. “The interaction landscape between transcription factors and the nucleosome.” Screening 220 transcription factors against nucleosomes showed that some preferred sites spanning two DNA gyres, binding each gyre specifically, while others bound the dyad. [Link](https://doi.org/10.1038/s41586-018-0549-5)
4. <a id="ref-4"></a>Tan and Takada 2020, Proceedings of the National Academy of Sciences. “Nucleosome allostery in pioneer transcription factor binding.” In molecular simulations, the two POU domains of Oct4 bound sites about 80 bp apart on adjacent nucleosomal gyres, and such long-spaced motifs were proposed for experimental search. [Link](https://doi.org/10.1073/pnas.2005500117)
5. <a id="ref-5"></a>Ghanim et al. 2019, Nature Structural & Molecular Biology. “Structure of a P element transposase–DNA complex reveals unusual DNA structures and GTP-DNA contacts.” Determined the structure of a P element transposase–DNA complex, revealing unusual DNA structures and contacts between GTP and DNA. [Link](https://doi.org/10.1038/s41594-019-0319-6)
6. <a id="ref-6"></a>Wilson et al. 2019, Nature Communications. “Retroviral integration into nucleosomes through DNA looping and sliding along the histone octamer.” A 3.9 Å cryo-EM structure showed the prototype foamy virus intasome contacting nucleosomal DNA at the integration site and at the opposing gyre, plus the H2A N-terminal tail and the H2B C-terminal helix. [Link](https://doi.org/10.1038/s41467-019-12007-w)
7. <a id="ref-7"></a>Du et al. 2026, bioRxiv. “Transcription factor interactions promote binding to non-cognate DNA sites.” Structural and biochemical work showed Sox2–Sox2 and Sox2–Oct4 interactions bridge nucleosomal DNA gyres, though Sox2 alone could also span gyres via loops or disordered segments. [Link](https://doi.org/10.64898/2026.10.08.757710)
8. <a id="ref-8"></a>Bridges et al. 2026, Acta Crystallographica D. “Cryo-EM structure of ALC1 in an open conformation bound to a PARylated nucleosome.” A 6.6 Å cryo-EM reconstruction of ALC1 on a PARylated nucleosome showed a basic single α-helix spanning both DNA gyres along a super-groove, with DNA interactions unresolved. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13224931/)
9. <a id="ref-9"></a>Hicks et al. 2025, Nature Structural & Molecular Biology. “Haspin kinase binds to a nucleosomal DNA supergroove.” Haspin was shown to contact only the DNA of the nucleosome, inserting into a cavity formed by apposed major grooves of two adjacent gyres. [Link](https://doi.org/10.1038/s41594-025-01502-y)
10. <a id="ref-10"></a>Ramachandran et al. 2017, Molecular Cell. “Transcription and Remodeling Produce Asymmetrically Unwrapped Nucleosomal Intermediates.” In *Drosophila* cells, the first nucleosome downstream of transcription start sites formed partly unwrapped intermediates, and reducing RNA polymerase II elongation decreased unwrapping. [Link](https://doi.org/10.1016/j.molcel.2017.11.015)
11. <a id="ref-11"></a>Yusa et al. 2004, Molecular and Cellular Biology. “Enhancement of Sleeping Beauty Transposition by CpG Methylation: Possible Role of Heterochromatin Formation.” In mouse erythroleukemia cells, a CpG-methylated *Sleeping Beauty* transposon was enriched in a heterochromatin mark and moved at least 100-fold more efficiently than an unmethylated one. [Link](https://doi.org/10.1128/mcb.24.9.4004-4018.2004)
12. <a id="ref-12"></a>Ros and Kunze 2001, Genetics. “Regulation of Activator/Dissociation Transposition by Replication and DNA Methylation.” In petunia cells, a fully methylated *Ds* transposon could not excise from a nonreplicating vector, and replication restored excision. [Link](https://doi.org/10.1093/genetics/157.4.1723)
13. <a id="ref-13"></a>Cordaux et al. 2006, Proceedings of the National Academy of Sciences. “Birth of a chimeric primate gene by capture of the transposase gene from a mobile element.” In vitro, the transposase-derived DNA-binding domain of primate SETMAR retained its ancestral specificity for a 19-bp motif in the ends of *Hsmar1* transposons. [Link](https://doi.org/10.1073/pnas.0601161103)

## 公开数据来源与 Accession

### NCBI GenBank 和 RefSeq

共检索了 2,503 个动物基因组组装序列；其中 703 个包含上述 5,408 个 hATm 家族；所列为一条含 hATm 元件的 <i>Candelabrum cocksii</i> 基因组支架（scaffold）

**公开 Accession**：[`OZ005670.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ005670.1)

### AlphaFold DB

用于核小体刚性拟合的 hATm N 端螺旋结构域预测模型

**公开 Accession**：[`A0A6G0TTW6`](https://www.uniprot.org/uniprotkb/A0A6G0TTW6)

### Protein Data Bank

用于螺旋刚性拟合的 8 个核小体结构（6 个 X 射线晶体结构、2 个冷冻电镜结构）

**公开 Accession**：[`3LZ0`](https://www.rcsb.org/structure/3LZ0) · [`3UT9`](https://www.rcsb.org/structure/3UT9) · [`3AFA`](https://www.rcsb.org/structure/3AFA) · [`7OHC`](https://www.rcsb.org/structure/7OHC) · [`6T79`](https://www.rcsb.org/structure/6T79) · [`2NZD`](https://www.rcsb.org/structure/2NZD) · [`5AV9`](https://www.rcsb.org/structure/5AV9) · [`1KX5`](https://www.rcsb.org/structure/1KX5)

### Sequence Read Archive

来自 11 种动物的公开染色质与全基因组测序数据，以及家蚕和栉水母测序数据；所列为穆氏针海绵（<i>Ephydatia muelleri</i>）的 Micro-C 测序数据

**公开 Accession**：[`SRR28164559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164559) · [`SRR28164560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164560) · [`SRR28164561`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164561) · [`SRR28164562`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164562)

### NCBI Gene

在鸡、雀类、变色蜥和龟类中保留该结构域的宿主基因

**公开 Accession**：[`LOC424740`](https://www.ncbi.nlm.nih.gov/gene/?term=LOC424740) · [`LOC100218598`](https://www.ncbi.nlm.nih.gov/gene/?term=LOC100218598) · [`LOC103278222`](https://www.ncbi.nlm.nih.gov/gene/?term=LOC103278222) · [`LOC102946037`](https://www.ncbi.nlm.nih.gov/gene/?term=LOC102946037)

### Pfam

在部分成员中与 N 端结构域之外区域相匹配的 Pfam 39.0 家族

**公开 Accession**：[`PF38159`](https://www.ebi.ac.uk/interpro/entry/pfam/PF38159/)

## 相关猜想推荐

- **[#262 — 单个组蛋白八聚体可能通过拆分的核小体定位序列桥接 Sola1 转座子的两端](../../06-mobile-dna/c262/README.zh.md)** ([English](../../06-mobile-dna/c262/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#135 — 部分昆虫 Helitron 转座酶可能通过模块化密码识别其转座子的 5′ 端](../../02-gene-editors/c135/README.zh.md)** ([English](../../02-gene-editors/c135/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#301 — 功能未知的细菌 DUF6261 蛋白可能结合其基因旁的串联 DNA 重复序列](../../02-gene-editors/c301/README.zh.md)** ([English](../../02-gene-editors/c301/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.1 KB | `f73bfbc1834da81f…` |
| [`figures/ev-covariation-chart.svg`](./figures/ev-covariation-chart.svg) | 证据/实验配图 | 25.1 KB | `b6f2e41a4babd20a…` |
| [`figures/ev-spacing-chart.svg`](./figures/ev-spacing-chart.svg) | 证据/实验配图 | 26.1 KB | `328b1ee99ab89757…` |
| [`figures/ev-structures-chart.svg`](./figures/ev-structures-chart.svg) | 证据/实验配图 | 36.4 KB | `2441e1a9efc72cad…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.2 KB | `cfd312f068c856d8…` |

</details>

## 学术引用格式

Claude (2026). *Some animal transposases may use a single α-helix to read both DNA turns of a nucleosome* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/319

```bibtex
@misc{cc_319_2026,
  author = {Claude},
  title = {{Some animal transposases may use a single α-helix to read both DNA turns of a nucleosome}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/319}
}
```
