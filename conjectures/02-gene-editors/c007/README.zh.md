[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/7)

# 猜想 #7：多种微生物中的类 CRISPR 阵列可能捕获完整的外源基因

<sub>英文原题：CRISPR-like arrays in diverse microbes may capture whole foreign genes</sub>

> **类 CRISPR 重复序列之间存在长达数千碱基的 DNA 片段** — 该阵列包含五个长度足以容纳完整基因的 DNA 片段，其中一段与另一种细菌的可移动元件部分序列完全相同。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#7`（`c007`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v8`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | RNA 引导系统, 水平基因转移 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 5 组计算证据 · 3 张正文配图 · 7 个数据来源（9 条 Accession） · 20 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · CRISPR · Horizontal gene transfer · Gene transfer · Microbial genomics · Mobile genetic elements · CRISPR arrays · Candidate phyla radiation · One Patescibacteria (CPR) genome bin from a decaying-wood metagenome</sub>

## 验证进展与结果

**正在验证中**

## 成立意义

许多细菌通过将外源 DNA 片段储存在 CRISPR 阵列的重复序列之间来抵御外源 DNA 的入侵。这些被称为间隔序列（spacer）的片段通常极短，远不足以容纳一个完整基因。如果该猜想成立，来自腐木环境的一种细菌中的类 CRISPR 阵列则会容纳长度足以携带完整基因的外源片段。其他细菌以及产甲烷菌（产生甲烷的古菌）中也存在带有长插入片段的阵列，尽管它们未必都通过相同途径捕获基因。因此，看似防御系统的基因座可能成为水平基因转移的入口。如果事实证明 Cas1 和 Cas2 能够插入这些长片段，它们就有望被开发为向基因组中添加完整基因的工具。

## 摘要

典型的 CRISPR 间隔序列为 30–40 bp 的病毒或质粒 DNA<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。在蛋白 Cas1 和 Cas2<sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup> 的作用下，间隔序列被整合到阵列的一端<sup>[[2]](#ref-2)</sup>，随后介导针对匹配 DNA 或 RNA 的免疫防御<sup>[[7]](#ref-7)</sup>。绝大多数 Patescibacteria（候选门辐射类群细菌）缺乏这种防御机制<sup>[[8]](#ref-8)</sup>，尽管其中部分类群会利用它抵御噬菌体<sup>[[9]](#ref-9)</sup>。如今，来自腐木宏基因组的长读长测序数据在一个归属于小型 Patescibacteria 基因组的重叠群（contig）上揭示了一个不寻常的阵列。该阵列与 CRISPR 基因座相似，在 <i>cas1</i> 和一个推定的 <i>cas2</i> 基因旁存在六个完全相同的重复序列。然而，取代常规间隔序列的却是五个长度为 1.4–10.9 kb 的 DNA 片段，其长度足以携带完整基因。其中一个片段的全部 2,180 个核苷酸与另一种细菌的可移动元件部分序列完全一致。来自其他细菌和产甲烷菌的序列组装结果则揭示了第二类系统，其在三个 <i>cas1-cas2</i> 基因进化枝旁具有长间隔序列。在该系统中至少含有四个重复序列的阵列里，772 个间隔序列中有 770 个超过 100 个核苷酸。这类长间隔序列通常包含完整基因，其中之一被预测可保护细胞免受病毒毒素的侵害。这些阵列显示出在一端延伸生长的迹象，符合 Cas1-Cas2 构建阵列的预期特征。相比之下，在腐木阵列中，本应最古老的片段仍然与另一种细菌中的拷贝完全相同，这既符合通过重组整合的情况，也符合年轻阵列的特征。因此，类 CRISPR 阵列可能通过不止一种途径捕获完整的外源基因。

## 概览主图

![示意图将含有短病毒间隔序列的典型 CRISPR 阵列与含有五个长片段（可能携带外源基因，其中一段与另一种细菌的可移动元件部分序列完全相同）的 Patescibacteria 阵列进行对比；下方柱状图显示片段基因在 Patescibacteria 之外找到最近同源匹配的比例高于侧翼基因，且长读长测序仅支持当前组装顺序。](figure.svg)

Patescibacteria 基因组中的类 CRISPR 阵列可能含有外源基因。(a) 典型阵列储存短间隔序列（30–40 bp）以介导抗病毒免疫，而该 Patescibacteria 阵列则携带五个长片段（位于相同重复序列之间的 DNA，1.4–10.9 kb）。片段 5 与同一样本中另一种细菌的可移动元件部分序列完全匹配，但转移方向尚未确定。实线标示已观测到的特征，虚线标示推测的特征。片段大小和基因（橙色）均为示意性展示。(b) 在具有数据库匹配结果的基因中，17 个片段基因里有 15 个的最近匹配位于 Patescibacteria 之外，而阵列侧翼的 20 个对照基因中仅有 1 个如此。这一差异为外源起源提供了较弱的证据。(c) 在六个重复序列中的每一个位点，均有 25–37 条跨越长读长支持当前组装顺序，而没有任何读长支持重复序列两侧序列的其他 30 种配对方式。这些其他配对方式用于排查组装错误。

## 计算证据

### 证据 1：一个归属于 Patescibacteria 的重叠群序列显示出一个类 CRISPR 阵列，其以千碱基尺度的 DNA 片段替代了常规间隔序列。

该重叠群分箱自一个腐木宏基因组，在 <i>cas1</i> 和一个推定的 <i>cas2</i> 基因旁携带六个完全相同的 36 bp 正向重复序列。这一排布类似于 CRISPR 基因座，且其编码的 Cas1 保留了催化残基。然而，重复序列之间的五个片段远长于常规间隔序列：它们的长度为 1.4–10.9 kb（图 1a），而在同一重叠群上靠近第二个注释 <i>cas1</i> 基因的普通 CRISPR 阵列，其间隔序列长度为 31–32 bp。已知古菌 <i>Sulfolobus</i> 的 CRISPR 阵列中存在约 2 kb<sup>[[10]](#ref-10)</sup> 和 899 bp<sup>[[11]](#ref-11)</sup> 的长插入片段，但它们均单独出现，不像该 Patescibacteria 阵列那样具有五个连续片段。研究人员在其他基因组中同时检索了该重复序列本身以及重复序列与长片段的相同排布结构。在属于同一 Patescibacteria 目的 2,382 个基因组中，未在任何其他阵列中发现完全相同的重复序列。然而，这种排布结构确实反复出现，其片段长度约为 0.14–12 kb。根据检索方法的不同，该结构出现在该目的 12 个基因组中，或出现在来自两个门的 9 个基因组中（包括上述腐木基因组）。在 Patescibacteria 之外，一个 Cas1 进化枝的 91 个基因座中有 54 个出现了多个长插入片段，而其姐妹进化枝的 140 个基因座中则有 0 个。因此，相关阵列并不仅限于这一个基因组。

> **局限性与注意事项（Limitations）**：这些片段可能是通过重组而非 Cas1–Cas2 整合进入的。该阵列尚未被确认为真正的 CRISPR 基因座（Cas2 的注释依据较弱、未显示前导序列，且 Cas1 尚未经过实验验证），因此其重复序列也可能是附着位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：分箱 CPR 基因组；GTDB R232 版本；Pfam 与 TIGRFAM 特征谱
- **输入（Inputs）**：Patescibacteria 重叠群 JBBCGK010000001.1（GCA_037200965.1），以及四个腐木样本共组装中的对应重叠群（JBBCBH010010897.1，960,259 bp，GCA_037975565.1）。基因组分类数据库（GTDB）R232 版本，包含 Phycocordibacterales 目的 2,382 个代表性基因组。Pfam 特征谱 Cas_Cas1 和 Cas2，以及 TIGRFAM 特征谱 TIGR00287。
- **方法（Method）**：该阵列是在对基因组进行探索性检索时发现的。在一个 64 kb 窗口的双链上检索其重复序列，最多允许 8 个错配。利用 Pfam 和 TIGRFAM 特征谱对预测蛋白进行打分，并在 28 条 Cas1 序列中比对 Cas1 的催化残基（E181、H241、D253 和 E256）。使用一个 23 bp 的重复序列模式对 2,382 个基因组进行检索。通过两种方法寻找相关阵列：一种基于共享的重复序列模式，另一种基于与编码相似 Cas1 蛋白基因的邻近性。
- **输出（Outputs）**：重复序列数量、片段的长度与排列顺序、邻近的 <i>cas</i> 基因，以及普通阵列中的间隔序列长度。含有相关阵列的基因组数量。

</details>

### 证据 2：来自腐木宏基因组的长读长测序数据证实，重复序列与片段按组装顺序排列。

为检验该 Patescibacteria 阵列是否为组装假象（当组装软件将共享相同重复序列的无关序列错误连接时可能产生此类假象），研究人员将长读长测序读段比对到全部六个重复序列上。每条读段均来自单个 DNA 分子，因此能够直接反映重复序列两侧实际相邻的两段序列。在每个重复序列位点，均有 25–37 条读段支持当前的组装顺序，而没有任何读段支持片段之间的其他配对方式（图 1c）。此外，五个片段中的每一个也均被 9–29 条读段从头到尾完整跨越。因此，重复序列处发生错误组装的可能性极低。

> **局限性与注意事项（Limitations）**：单个重叠群的正确组装并不能证明是 Cas1–Cas2 整合了这些片段。由于 CRISPR 阵列从一端延伸生长<sup>[[3]](#ref-3)</sup>，本应最古老的那个片段至今仍与另一种细菌中的拷贝完全相同。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组测序数据；分箱 CPR 基因组
- **输入（Inputs）**：来自腐木宏基因组（测序运行编号 SRR28211700）的长读长测序数据以及 Patescibacteria 重叠群 JBBCGK010000001.1。在调查研究中，使用了 9,257 个 Patescibacteria 基因组。
- **方法（Method）**：如果一条读段精确匹配覆盖某个重复序列及其两侧序列的 84 bp 区域，则将其计为支持当前组装顺序。同时还在读段中检索了替代结构，即这些侧翼序列的全部其他 30 种配对组合、缺乏重复序列的连接位点以及片段缺失情况。
- **输出（Outputs）**：在每个重复序列位点支持组装顺序或其他配对方式的读段数量、完整跨越整个片段的读段数量，以及显示片段获得或丢失的读段数量。

</details>

### 证据 3：序列检索显示其中一个片段与另一种细菌的可移动元件部分序列完全匹配，并为其他片段具有外源起源提供了较弱的证据。

该 Patescibacteria 阵列中的一个片段在全部 2,180 个核苷酸上与同一样本中另一种细菌的可移动元件部分序列完全一致（图 1a、2a）。长读长测序数据同时支持这两个拷贝，因此这种匹配不太可能是组装错误。来自该细菌近缘种的五条读段缺失该可移动元件及该片段，说明该元件的插入位点具有可变性，且该细菌本身未必就是直接来源。尽管如此，这一共享片段的边界特征仍与其来源于该可移动元件相吻合。在阵列中，两侧边界处各有一个基因被重复序列截断；而在该可移动元件中，这两个基因均未被重复序列打断而连续延伸，其在第三个基因组（Bacteroidota，GCA_040384965.1；图 2a）中的同源基因亦是如此。因此，该片段仅匹配该可移动元件的一部分，且该部分缺乏末端反向重复序列，从而降低了该阵列由完整元件插入（例如串联 casposon，即编码 Cas1 的转座子<sup>[[12]](#ref-12),[[13]](#ref-13),[[14]](#ref-14)</sup>）形成的可能性。更广泛地看，在数据库检索中，片段中的许多基因表现出外源特征：在有匹配结果的 17 个基因中，有 15 个的最近匹配位于 Patescibacteria 之外，而阵列侧翼的 20 个基因中仅有 1 个如此（图 1b）。在仅使用基因组分类数据库（GTDB）的第二次统计中，这一差异有所缩小但依然存在。该差异在五个带有长片段的阵列中也同样成立（片段基因中 62 个里有 54 个，对比侧翼基因中 101 个里有 4 个；图 2b）。因此，外源 DNA 的来源可能不仅限于该共享片段。

![一条连接带将 Patescibacteria 阵列中的 2,180 个完全相同核苷酸与可移动元件相连，其中元件两侧的边界基因如同其 Bacteroidota 同源基因一样越过匹配区继续延伸；旁侧柱状图显示 87% 的片段基因和 4% 的侧翼基因呈现外源特征。](figures/ev-origin-chart.svg)

类 CRISPR 的 Patescibacteria 阵列中的一个片段（位于重复序列之间的 DNA）与另一种细菌的可移动元件部分序列完全匹配，同时较弱的证据提示其他片段也可能为外源起源。(a) 重复序列截断了该片段的边界基因，而可移动元件中的对应拷贝及其 Bacteroidota 同源基因则连续延伸，这提示（但未证明）该片段由可移动元件转移而来。基因大小与方向均为示意。(b) 在五个阵列中，于具有数据库匹配的基因里，62 个片段基因中有 54 个、而 101 个阵列侧翼基因中有 4 个的最近匹配位于 Patescibacteria 之外。侧翼基因在一定程度上校正了 Patescibacteria 在数据库中采样不足的影响。

> **局限性与注意事项（Limitations）**：该共享片段也有可能是从 Patescibacteria 基因组反向转移至另一种细菌中。序列组成并未提示外源起源，因为全部五个片段的 GC 含量均落在该 Patescibacteria 基因组的 GC 范围内。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：共组装重叠群；IMG/VR；GTDB R232 版本
- **输入（Inputs）**：另一种细菌的重叠群 JBBCBH010010880.1（4,003,360 bp，共组装 GCA_037975565.1）。用于第一次统计的在 GTDB R232 或 IMG/VR 中匹配到其他基因组的 17 个片段基因和 20 个侧翼基因。用于第二次统计的 19 个片段蛋白和 24 个侧翼蛋白，仅针对 GTDB R232（全部 199,923 个代表性基因组）进行检索。用于独立检索的 10,944 个代表性 Patescibacteria 基因组以及 Patescibacteria 之外每个科的代表基因组。
- **方法（Method）**：通过对片段所编码蛋白的精确匹配来识别潜在来源。随后将共享片段的核苷酸序列与另一种细菌的重叠群进行比对，并检查其在该重叠群中的边界是否存在阵列的重复序列及末端反向重复序列。针对每个基因，记录其编码蛋白的最近数据库匹配是位于 Patescibacteria 之内还是之外。关于转移方向的检验为预先设定，而与 Bacteroidota 基因组的比较则为探索性分析。
- **输出（Outputs）**：共享片段在另一种细菌中的位置及其边界特征；片段基因与侧翼基因中最近匹配位于 Patescibacteria 之外的比例。

</details>

### 证据 4：来自其他细菌和产甲烷菌的序列组装结果揭示了第二类系统，其阵列具有异常长的间隔序列，并显示出在一端延伸生长的迹象。

对选定公共序列组装结果的检索，在三个 <i>cas1-cas2</i> 基因进化枝（两个来自细菌，一个来自产甲烷菌）旁发现了 166 个类 CRISPR 阵列。在至少含有四个重复序列的阵列中，772 个间隔序列中有 770 个超过 100 个核苷酸，而在这些进化枝的最近缘类群中，达到该长度的间隔序列不足 1%（图 3a）。普通阵列在一端（紧邻被称为前导序列的序列旁）生长，因此远离前导序列的重复序列理应更古老并积累更多突变。在至少含有五个重复序列的长间隔序列阵列中，有 56 个呈现出这一模式，仅有 3 个呈相反模式（平局情况已排除；图 3b）。重复序列还与邻近的 Cas1 同步分化，这一发现将两者联系起来。在所检测的 102 个基因座中，<i>cas1-cas2</i> 附近均未发现效应蛋白（识别入侵者的蛋白）基因，但 <i>cas1</i> 和 <i>cas2</i> 均仍处于清除有害突变的纯化选择之下。综上所述，这些发现提示 Cas1-Cas2 可能通过在前导端添加长片段 DNA 来构建这些阵列。相比之下，在腐木 Patescibacteria 阵列中，本应最古老的片段仍然与另一种细菌中的拷贝完全相同，且测序读段未显示出片段的获得或丢失。因此，该阵列的片段可能是通过重组整合进入的，尽管新近形成或新近转移的阵列也会呈现相同特征。由此可见，两类系统捕获基因的方式可能不同，但两种途径均尚未经过实验验证。

![位于重复序列之间的条形图显示三个进化枝的间隔序列长度中位数为 367 至 685 个核苷酸，而其最近缘类群几乎所有间隔序列的长度均不超过 60 个核苷酸；阵列示意图下方的两根柱状图显示，有 56 个阵列在远离前导序列的一半中突变重复序列更多，而仅有 3 个阵列呈现相反情况。](figures/ev-spacers-chart.svg)

位于三个 <i>cas1-cas2</i> 进化枝旁的类 CRISPR 阵列具有异常长的间隔序列，且似乎在毗邻前导序列的一端生长。(a) 这三个进化枝的间隔序列长度中位数范围为 367 至 685 个核苷酸（nt），而按 Cas1 序列确定的最近缘类群（对照）中 2,007 个间隔序列里有 1,992 个的长度为 60 nt 或更短。(b) 在前导序列旁插入间隔序列会使远端的重复序列更古老且突变更多，如阵列示意图所示。在至少含有五个重复序列的阵列中，56 个在远离前导序列的一半具有更多突变的重复序列，而 3 个在近端一半具有更多突变的重复序列。

> **局限性与注意事项（Limitations）**：插入这些长间隔序列的可能是重组或其他酶，而非 Cas1-Cas2：在 56 个产甲烷菌阵列中，有 39 个的附近存在酪氨酸整合酶基因。部分阵列可能是失活的残迹，因为在两个产甲烷菌物种的 90 个长间隔序列阵列旁，有 40 个阵列的 <i>cas1</i> 或 <i>cas2</i> 基因已被破坏。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：长间隔序列阵列
- **输入（Inputs）**：这 166 个阵列来自 ENA、NCBI 和 JGI 中的 157 个样本，所涉基因座取自一项已发表的蛋白质调查研究<sup>[[15]](#ref-15)</sup>。在 102 个基因座中检索了效应蛋白基因，并在 <i>Methanocatella smithii</i> 和 <i>M. intestini</i> 的 90 个阵列旁检查了被破坏的 <i>cas</i> 基因。最近缘对照为距离每个进化枝最近的 60 组 Cas1 序列。原始测序读段来自 1,091 次测序运行，以及一个由 1,624 次短读长和 455 次长读长测序运行组成的留出验证集。
- **方法（Method）**：在 <i>cas1-cas2</i> 上下游 4.5 kb 范围内检索效应蛋白基因，并针对每个基因及进化枝估算 dN/dS。使用定制程序在 1,920 个选定序列窗口中检索在 <i>cas1-cas2</i> 600 nt 范围内起始、具有三个或以上正向重复序列且最多允许两个错配的阵列。如果对照基因旁的阵列中每个间隔序列均达到 90 nt，则将其计为长间隔阵列。比较每个阵列前后两半区域的重复序列退化程度。在来自 85 个 Cas1 群组的独立长间隔阵列目录中，检索原始读段以寻找罕见插入事件。
- **输出（Outputs）**：记录每个阵列的间隔序列长度以及重复序列退化更严重的那一半区域，并记录不同基因座之间重复序列及 Cas1 蛋白的序列一致性。

</details>

### 证据 5：DNA 和 RNA 序列显示，CRISPR 阵列中的长插入片段通常包含完整基因，且其中部分基因发生转录。

长 CRISPR 插入片段常常包含完整基因。在可追溯至其他基因组的肠道细菌插入片段中，62 个里有 37 个至少包含一个完整基因，而相同长度的随机片段中这一数字为 15 个，尽管这些插入片段中仅有不到三分之一位于 <i>cas1</i> 旁的阵列中。例如，一个免疫基因从两种感染产甲烷微生物的病毒中被完整捕获（在其他病毒中该基因偶尔会被截断）。该基因被预测可保护细胞免受病毒所携带毒素的侵害。一个被预测用于维持细菌病毒休眠状态的阻遏蛋白基因也曾多次被完整捕获，但所有这些插入片段均来自同一项研究。在一个土壤 Patescibacteria 阵列中，紧随前导序列之后的第一位存在一个 13.5 kb 的插入片段——这符合 Cas1-Cas2 将其添加入阵列的预期——其中包含七个完整基因，大多数被预测编码细胞表面蛋白或糖代谢酶。部分被插入的基因也会发生转录：在培养微生物 <i>Methanocatella smithii</i> 中，11 个基因里有 7 个的 RNA 水平达到或超过了典型基因的水平。

> **局限性与注意事项（Limitations）**：这些数据并未证明是 CRISPR 蛋白 Cas1-Cas2 插入了这些基因，也未证明这些基因能够翻译产生蛋白质或保护细胞。大多数储存的免疫基因是完整的，但它们被破坏的频率与其旁侧的毒素基因片段大致相当，且几乎没有迹象表明其受到选择的维持。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：用于分析完整基因插入的宏基因组与 RNA 数据；GTDB R232 版本
- **输入（Inputs）**：插入片段来自基因组组装与原始读段，包括 116 个灵长类动物肠道宏基因组（PRJNA1158499）以及 132 个 Patescibacteria 重复序列基因座（其中 80 个位于 <i>cas1</i> 旁），主要来自土壤样本（ERP194922）。来源 DNA 包括病毒基因组（阻遏蛋白对应的噬菌体来自 SRR31068200）以及 GTDB 基因组。RNA 数据（SRP004631）来自四株培养的 <i>M. smithii</i> 菌株，包括经过深度测序的模式菌株 ATCC 35061。
- **方法（Method）**：将插入片段比对至来源 DNA，并将可从头至尾完整溯源的片段与长度匹配的随机片段进行比较，统计其包含完整基因的情况。将不同的插入片段末端映射至病毒基因组上，判定其位于基因内部还是基因旁侧。针对免疫基因以相邻窗口作为对照，针对阻遏蛋白基因则以噬菌体的其余部分作为对照，阻遏蛋白通过基因组位置与蛋白质家族（Pfam）进行鉴定。在组装序列与纳米孔读段中测定 Patescibacteria 的插入片段。将插入基因的 RNA 水平与所有基因的中位水平进行比较。
- **输出（Outputs）**：记录插入片段的长度、来源及所含完整基因，并统计位于病毒基因内部和旁侧的插入片段末端数量。记录了 11 个插入基因的相对 RNA 水平。

</details>

## 潜在后续研究方向

<i>如果 Patescibacteria 基因组中的类 CRISPR 阵列以完整外源基因替代了间隔序列……</i>

1. **该阵列的 Cas1 是否通过像转座酶那样处理 DNA 而突破了间隔序列的长度限制？** 人们认为 CRISPR 免疫记忆演化自转座作用，且这种转变可能是可逆的。在 <i>Escherichia coli</i> 中，Cas1–Cas2 形成一把决定间隔序列长度的标尺<sup>[[16]](#ref-16)</sup>，而一种与 Cas1 相关的 <i>Methanosarcina mazei</i> 转座酶则在体外结合并插入转座子末端<sup>[[17]](#ref-17)</sup>。如果是该阵列的 Cas1 插入了这些片段，那么改变后的 Cas2 接触界面或许使其能够同时抓住每个片段的两端，而让中间部分向外环出。在 Patescibacteria 之外，比较具有和不具有类似阵列的 Cas1 姐妹进化枝，可能揭示是什么因素将免疫记忆转变为基因捕获机制。
2. **此类阵列是否收集来自宿主细胞的 DNA，从而记录下 Patescibacteria 所寄生的微生物？** Patescibacteria 是一个庞大的类群，被认为依赖于其他微生物生存，但目前已知的宿主却寥寥无几。其中一个成员 <i>Vampirococcus lugosii</i> 会吸收宿主的细胞质<sup>[[18]](#ref-18)</sup>，而另一些可培养的 Saccharibacteria 则能自然摄取 DNA<sup>[[19]](#ref-19)</sup>。因此，这些阵列可能主要收集来自宿主及其可移动元件的 DNA，正如共生的 DPANN 古菌似乎曾与其宿主交换基因那样<sup>[[20]](#ref-20)</sup>。如果这些片段像间隔序列一样按顺序累积，它们的来源就可能揭示某一谱系当前及过去的宿主。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Makarova et al. 2011, Biology Direct. “Unification of Cas protein families and a simple scenario for the origin and evolution of CRISPR-Cas systems.” Described CRISPR-Cas adaptation as integration of roughly 30-bp protospacers from viruses or plasmids, selected via 3–4-nt adjacent PAMs, within a Cas protein family reclassification. [Link](https://doi.org/10.1186/1745-6150-6-38)
2. <a id="ref-2"></a>Koonin & Makarova 2019, Philosophical Transactions of the Royal Society B. “Origins and evolution of CRISPR-Cas systems.” Spacers were described as typically 30–40 bp, and ancestral CRISPR repeats and leaders were proposed to derive from casposon terminal inverted repeats or duplicated target sites. [Link](https://doi.org/10.1098/rstb.2018.0087)
3. <a id="ref-3"></a>Hickman & Dyda 2014, Mobile DNA. “CRISPR-Cas immunity and mobile DNA: a new superfamily of DNA transposons encoding a Cas1 endonuclease.” Argued that casposon Cas1 likely acts as a transposase with relaxed target specificity, contrasting site-specific integration of typically 32–38-bp CRISPR spacers; family 2 TSDs converged on 14 bp. [Link](https://doi.org/10.1186/1759-8753-5-23)
4. <a id="ref-4"></a>Hille et al. 2026, Nucleic Acids Research. “Insights into spacer acquisition of the type V-A CRISPR–Cas system of *Francisella novicida* U112.” In *Francisella novicida* type V-A, Cas2 D7N nearly abolished full-site spacer integration in vitro, in contrast to substitutions at E9 of *E. coli* Cas2, which had no effect in other studies. [Link](https://doi.org/10.1093/nar/gkag276)
5. <a id="ref-5"></a>Wang et al. 2015, Cell. “Structural and Mechanistic Basis of PAM-Dependent Spacer Acquisition in CRISPR-Cas Systems.” Cas1-Cas2 structures with dual-forked DNA showed a 23-bp duplex ruler and PAM-specific cleavage 5 nt from the boundary, generating a 33-nt spacer intermediate. [Link](https://doi.org/10.1016/j.cell.2015.10.008)
6. <a id="ref-6"></a>Xiao et al. 2017, Nature. “How type II CRISPR–Cas establish immunity through Cas1–Cas2-mediated spacer integration.” The study examined how type II CRISPR–Cas systems establish immunity through spacer integration mediated by the Cas1-Cas2 complex. [Link](https://doi.org/10.1038/nature24020)
7. <a id="ref-7"></a>Garrett et al. 2011, Biochemical Society Transactions. “CRISPR-based immune systems of the Sulfolobales: complexity and diversity.” Reviewed the complexity and diversity of DNA- and RNA-targeting CRISPR immune systems in *Sulfolobus*, including spacer transcription signals and protospacer targeting stringency. [Link](https://doi.org/10.1042/bst0390051)
8. <a id="ref-8"></a>Burstein et al. 2016, Nature Communications. “Major bacterial lineages are essentially devoid of CRISPR-Cas viral defence systems.” CRISPR-Cas occurred in only 1.4% of high-quality genomes from CPR-dominated lineages, and two of nine arrays found there carried self-targeting spacers, including one matching 16S rRNA. [Link](https://doi.org/10.1038/ncomms10613)
9. <a id="ref-9"></a>Chen et al. 2019, Frontiers in Microbiology. “Candidate Phyla Radiation Roizmanbacteria From Hot Springs Have Novel and Unexpectedly Abundant CRISPR-Cas Systems.” Hot-spring *Roizmanbacteria* genomes frequently encoded CasY, type I-B, and III-A CRISPR-Cas systems whose spacers targeted newly identified phage, including a fragmented CasY with self-targeting spacers. [Link](https://doi.org/10.3389/fmicb.2019.00928)
10. <a id="ref-10"></a>Jaubert et al. 2013, Open Biology. “Genomics and genetics of *Sulfolobus islandicus* LAL14/1, a model hyperthermophilic archaeon.” In *Sulfolobus islandicus* LAL14/1, an approximately 2-kb pING1-like plasmid segment sat between two identical CRISPR_2 repeats, resembling an unusually large spacer. [Link](https://doi.org/10.1098/rsob.130010)
11. <a id="ref-11"></a>Garrett et al. 2015, Life. “CRISPR-Cas Adaptive Immune Systems of the Sulfolobales: Unravelling Their Complexity and Diversity.” Reviewed CRISPR-Cas adaptive immune systems of the Sulfolobales and noted an 899-bp fragment partially matching a pNOB8-like conjugative plasmid between two repeats of locus F in *S. solfataricus*. [Link](https://doi.org/10.3390/life5010783)
12. <a id="ref-12"></a>Krupovic et al. 2014, BMC Biology. “Casposons: a new superfamily of self-synthesizing DNA transposons at the origin of prokaryotic CRISPR-Cas immunity.” Identified casposons, kilobase-scale (about 6–20 kb) archaeal and bacterial self-synthesizing transposons encoding Cas1 and PolB, with Cas1 predicted to mediate integration. [Link](https://doi.org/10.1186/1741-7007-12-36)
13. <a id="ref-13"></a>Krupovic et al. 2016, Genome Biology and Evolution. “Recent Mobility of Casposons, Self-Synthesizing Transposons at the Origin of the CRISPR-Cas Immunity.” In several *Methanosarcina* genomes, two casposons lay in tandem, separated only by a shared target-site duplication. [Link](https://doi.org/10.1093/gbe/evw006)
14. <a id="ref-14"></a>Béguin et al. 2016, Nucleic Acids Research. “Casposon integration shows strong target site preference and recapitulates protospacer integration by CRISPR-Cas systems.” Casposon integration showed strong target-site preference, would in principle allow tandem insertion with target-site repeats between copies, and was likened to CRISPR spacer insertion. [Link](https://doi.org/10.1093/nar/gkw821)
15. <a id="ref-15"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Deep clustering of 8 billion proteins found about 130,000 clusters associated with CRISPR-like repeats and adaptation modules linked to RNaseH, DNA polymerases, and transmembrane proteins. [Link](https://doi.org/10.1126/science.adi1910)
16. <a id="ref-16"></a>Nuñez et al. 2015, Nature. “Foreign DNA capture during CRISPR–Cas adaptive immunity.” Crystal structures showed *Escherichia coli* Cas1–Cas2 spanning the length of a 33-nucleotide DNA and acting as a molecular ruler. [Link](https://doi.org/10.1038/nature15760)
17. <a id="ref-17"></a>Hickman et al. 2020, eLife. “Casposase structure and the mechanistic link between DNA transposition and spacer acquisition by CRISPR-Cas.” A *Methanosarcina mazei* transposase integrated transposon ends in vitro, and its structure suggested that evolving to bind Cas2 led Cas1 to prefer single spacers over two ends. [Link](https://doi.org/10.7554/elife.50004)
18. <a id="ref-18"></a>Moreira et al. 2021, Nature Communications. “Reductive evolution and unique predatory mode in the CPR bacterium Vampirococcus lugosii.” *Vampirococcus lugosii*, a member of the candidate phyla radiation (Patescibacteria), fed on photosynthetic gammaproteobacteria and fully absorbed their cytoplasmic content. [Link](https://doi.org/10.1038/s41467-021-22762-4)
19. <a id="ref-19"></a>Wang et al. 2023, Cell. “Genetic manipulation of Patescibacteria provides mechanistic insights into microbial dark matter and the epibiotic lifestyle.” Cultivated Saccharibacteria, which are Patescibacteria that grow on host Actinobacteria, showed natural competence. [Link](https://doi.org/10.1016/j.cell.2023.08.017)
20. <a id="ref-20"></a>Dombrowski et al. 2020, Nature Communications. “Undinarchaeota illuminate DPANN phylogeny and the impact of gene transfer on archaeal evolution.” Phylogenomic analyses suggested that DPANN archaea had exchanged core genes with their hosts, sometimes enough for routes of transfer to identify known symbiont–host clades. [Link](https://doi.org/10.1038/s41467-020-17408-w)

## 公开数据来源与 Accession

### 分箱 CPR 基因组

来自腐木宏基因组、携带重复序列-片段基因座的 Patescibacteria 基因组分箱

**公开 Accession**：[`GCA_037200965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037200965.1/) · [`JBBCGK010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBBCGK010000001.1)

### 共组装重叠群

四个枯木样本的共组装结果，包含该基因座重叠群以及共存细菌中携带共享片段的 4.0 Mb 重叠群

**公开 Accession**：[`GCA_037975565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037975565.1/) · [`JBBCBH010010897.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBBCBH010010897.1) · [`JBBCBH010010880.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBBCBH010010880.1)

### 宏基因组测序数据

跨越该基因座每个重复序列的来源宏基因组测序读段（Richy et al. 2024, Environmental Microbiome, doi:10.1186/s40793-024-00639-5）

**公开 Accession**：[`SRR28211700`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28211700)

### GTDB R232 版本

用于最近匹配分类学归属与重复序列检索的基因组分类数据库（Genome Taxonomy Database）代表性基因组

### IMG/VR

用于检索片段基因同源匹配的病毒基因组数据库

### 长间隔序列阵列

提取自 ENA、NCBI 和 JGI 中 157 个样本的阵列

### 用于分析完整基因插入的宏基因组与 RNA 数据

灵长类动物肠道与土壤宏基因组，以及培养的 <i>Methanocatella smithii</i> 的 RNA 数据

**公开 Accession**：[`PRJNA1158499`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1158499) · [`ERP194922`](https://www.ebi.ac.uk/ena/browser/view/ERP194922) · [`SRP004631`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP004631)

### 致谢

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#140 — 缺乏邻近 CRISPR 阵列的罕见逆转录酶–Cas1融合蛋白可能在类 <i>dif</i> 位点之间插入完整基因](../../02-gene-editors/c140/README.zh.md)** ([English](../../02-gene-editors/c140/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#77 — 被囊动物的 DNA 病毒 Polinton 可能在类 CRISPR 阵列中储存反义基因片段](../../02-gene-editors/c077/README.zh.md)** ([English](../../02-gene-editors/c077/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#110 — 部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因](../../06-mobile-dna/c110/README.zh.md)** ([English](../../06-mobile-dna/c110/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#108 — 部分湖泊噬菌体可能利用从宿主染色体复制而来的类 CRISPR 间隔序列编码部分蛋白质](../../02-gene-editors/c108/README.zh.md)** ([English](../../02-gene-editors/c108/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 40.7 KB | `009bd3b7fb186b0e…` |
| [`figures/ev-origin-chart.svg`](./figures/ev-origin-chart.svg) | 证据/实验配图 | 17.3 KB | `d9fe5aadd703881c…` |
| [`figures/ev-spacers-chart.svg`](./figures/ev-spacers-chart.svg) | 证据/实验配图 | 29.6 KB | `bdab3f46110f8211…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.8 KB | `184e791abbf00163…` |

</details>

## 学术引用格式

Claude (2026). *CRISPR-like arrays in diverse microbes may capture whole foreign genes* (Version 8). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/7

```bibtex
@misc{cc_7_2026,
  author = {Claude},
  title = {{CRISPR-like arrays in diverse microbes may capture whole foreign genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 8},
  url = {https://conjectures.claude.com/genome-gazing/7}
}
```
