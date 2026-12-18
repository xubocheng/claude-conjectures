[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/323)

# 猜想 #323：<i>Desulfobulbales</i> 细菌中的部分可移动元件可能由 CRISPR 引导的酪氨酸重组酶介导插入

<sub>英文原题：Some mobile elements of Desulfobulbales bacteria may be inserted by CRISPR-guided tyrosine recombinases</sub>

> **潜在的 CRISPR 引导型重组酶** — 天然的 CRISPR 引导型 DNA 插入机制或将从转座酶延伸至一个毫无亲缘关系的酶家族。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#323`（`c323`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（28 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Mobile genetic elements · Guide RNAs · Transposons · Recombination · CRISPR biology · Type I-E Cascade · Type I-C Cascade · Tyrosine recombinases · Desulfobulbales bacteria; a type I-C clade with named Lachnospiraceae hosts</sub>

## 成立意义

某些转座子利用 CRISPR 引导 RNA（guide RNA）将其转座酶引导至特定插入位点。包括 Cre 重组酶和 λ 整合酶在内的酪氨酸重组酶同样能够插入可移动元件，但它们通过蛋白质–DNA 相互作用来选择插入位点。如果该猜想成立，<i>Desulfobulbales</i> 细菌中的部分酪氨酸重组酶则转而由引导 RNA 进行定位，从而使新的引导序列能够将可移动元件送往新的插入位点。天然的 CRISPR 引导型插入机制也将由此突破转座酶的范畴，拓展至一个毫无亲缘关系的酶家族。

## 摘要

某些 Tn7 样转座子编码 Cascade——一种利用间隔序列（spacer，即引导序列）结合靶标 DNA 但不对其进行切割的 CRISPR 复合物 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。这类转座子会插入到该靶标位点旁侧；在其中一个亚型中，通常位于其 CRISPR 阵列末端的间隔序列与侧翼宿主 DNA 相匹配 <sup>[[3]](#ref-3)</sup>（图 1a）。部分 Mu 转座子编码失活的 Cas12 或缺失 Cas3 的 I-A 型 Cascade，其中一个携带 Cas12 的转座子具有一个推定的归巢间隔序列，可匹配其右端之外 68 bp 处的 DNA <sup>[[4]](#ref-4)</sup>。先前的文献中也有研究者提出过编码 I-E 型 Cascade 但缺失 Cas3 核酸酶的引导型非 Tn7 元件 <sup>[[5]](#ref-5)</sup>。如今，宏基因组重叠群（contig）在携带缺失 Cas3 的 I-E 型 Cascade 的 <i>Desulfobulbales</i> 可移动元件旁侧揭示了间隔序列匹配现象。在发现数据集中，29 条重叠群中有 27 条的末端间隔序列与侧翼宿主 DNA 部分匹配，而来自经典 I-E 型系统的 223 条对照间隔序列中仅有 3 条存在此类匹配（图 1b）。间隔序列匹配在其他插入位点也有重复出现，尽管频率较低。然而，与 Tn7 样转座子不同的是，在所检索的 DNA 序列中，这些元件并未编码 Tn7 转座酶，相反，其中部分元件毗邻酪氨酸重组酶基因。这些重组酶可能取代了转座酶的功能，将该元件插入由其末端间隔序列所指定的位点（图 1a）。

## 概览主图

![一条 Tn7 样转座子和一条 Desulfobulbales 元件各自位于与其末端 CRISPR 间隔序列相匹配的宿主 DNA 旁侧；前者由 Cascade 及其引导 RNA 指导转座酶，后者以虚线示意其指导酪氨酸重组酶的推测；下方柱状图显示相比对照组，这些元件中出现间隔序列匹配及邻近重组酶基因的频率更高。](figure.svg)

CRISPR 引导的酪氨酸重组酶可能介导部分 <i>Desulfobulbales</i> 可移动元件的插入。(a) 在部分 Tn7 样转座子中，Cascade 复合物结合与间隔序列匹配的 DNA，并指导转座酶完成转座子的插入。在 <i>Desulfobulbales</i> 元件中未发现 Tn7 转座酶；Cascade 可能转而指导重组酶，尽管该重组酶基因可能位于元件外部。虚线表示推测的特征。(b) 在 29 条发现重叠群（最初检查的集合）中，有 27 条的末端间隔序列与侧翼宿主 DNA 部分匹配；而在来自经典 I-E 型系统（编码 Cas1 或 Cas3）的 223 条对照间隔序列中，仅有 3 条出现匹配。在另一项未定位元件末端的检验中，22 个位点中有 11 个存在间隔序列匹配（若受引导则预期至少达 80%），而将某一元件的位点与另一元件的末端间隔序列交叉配对的 460 组对照中仅匹配 4 组。(c) 在 34 个谱系（高度相关的元件群组）中，有 14 个谱系的 Cascade 基因附近存在与可移动 GMT 岛（GMT islands）重组酶相似的酪氨酸重组酶基因，其中包括 11 个拥有长重叠群（跨越整个元件或向上游延伸至少 15 kb）的谱系中的 8 个；相比之下，42 个经典 I-E 型系统中该比例为 0。

## 计算证据

### 证据 1：宏基因组重叠群显示，<i>Desulfobulbales</i> 中缺失 Cas3 的 I-E 型元件常位于与其末端间隔序列相匹配的宿主 DNA 50–59 个核苷酸处。

为寻找引导插入的迹象，研究者将每个元件的间隔序列与其右端（最靠近 CRISPR 阵列的一端）之外的宿主 DNA 进行了比对。首次比对使用了 29 条能够定位该右端的重叠群（发现重叠群）。在这 29 条重叠群中，有 27 条的阵列末端间隔序列与宿主 DNA 部分匹配，而来自经典 I-E 型系统的 223 条对照间隔序列中仅有 3 条出现此类匹配（图 2）。在第二组对照中，1,160 个其他 I-E 型阵列（位于这些元件之外）中仅有 2 个在邻近 DNA 中存在匹配。这 27 处匹配具有一致的方向，其前间区序列邻近基序（PAM）均位于远离该元件的一侧，且匹配位置与元件末端的距离几乎恒定。为检验这一距离是否具有可重复性，研究者随后检查了另外 16 个插入位点。其中 14 个位点的末端间隔序列与右端之外 50–59 个核苷酸（nt）处的宿主 DNA 相匹配，而来自其他间隔序列家族的元件末端间隔序列极少在此位置匹配（在位点与此类间隔序列的 451 组配对中仅出现 8 次匹配；图 2）。这一距离与 CRISPR 相关 Tn7 样转座子及其靶标之间的预测距离相近 <sup>[[6]](#ref-6)</sup>。此外，在同一个宿主基因 <i>comEC</i> 内部，三个近缘 I-E 型元件占据了不同的插入位点，但每个元件均位于与各自末端间隔序列相匹配的序列旁侧 54–56 nt 处。因此，插入位点随间隔序列的不同而变化，而匹配的距离和方向却保持一致，这一模式符合引导插入的特征。

![一条箭头将元件 CRISPR 阵列的末端间隔序列连接至其右端之外 50–59 个核苷酸处的匹配宿主 DNA；下方柱状图显示末端间隔序列的高匹配数（29 条发现重叠群中占 27 条，16 个额外位点中占 14 个），与接近零的对照组柱状图（223 条间隔序列中占 3 条，451 组配对中占 8 组）形成对比。](figures/ev-spacer-chart.svg)

<i>Desulfobulbales</i> 中缺失 Cas3 的 I-E 型元件常位于与其末端间隔序列相匹配的宿主 DNA 50–59 个核苷酸（nt）处。示意图展示了元件右端（最靠近 CRISPR 阵列的一端）之外的这一部分匹配及其前间区序列邻近基序（PAM）。柱状图显示，在 29 条发现重叠群（最初确定右端位置的集合）中，有 27 条的末端间隔序列发生匹配，而来自经典 I-E 型系统（编码 Cas1 或 Cas3）的 223 条对照间隔序列中仅有 3 条匹配。在另外 16 个插入位点中，也有 14 个位点的末端间隔序列发生匹配，而将这些位点与其他间隔序列家族的末端间隔序列配对的 451 组对照中仅匹配 8 组。

> **局限性与注意事项（Limitations）**：仅凭间隔序列匹配尚不足以确立引导插入机制，因为 Cascade 也可能在插入发生之后才结合靶标以阻止该元件再次进入。一个携带不同 Cascade 的近缘元件在没有任何匹配间隔序列的情况下也能完成插入。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 组装序列；ENA 组装序列；Logan 重叠群；JGI IMG/M 宏基因组
- **输入（Inputs）**：29 条发现重叠群（其中存在匹配的 27 条代表了 11 个谱系中的 20 个插入位点）筛选自 124 条缺失 <i>cas1</i> 和 <i>cas3</i> 的此类元件重叠群，且每条重叠群在已定位的右端之外均至少延伸 95 nt。上述另外 16 个位点位于该集合之外。NCBI、ENA 和 Logan 组装序列提供了用于未定位末端检验的 22 个位点，并从 3,490 个公共测序运行的重叠群中搜寻了新的间隔序列家族。
- **方法（Method）**：将间隔序列（约 30 nt）比对至每个右端之外的 DNA，并测量至匹配区域近端边缘的距离。在另外 16 个位点中，在比对任何间隔序列之前即先行定位了元件末端。在未定位末端的检验中，使用定制程序在双链上搜索无空位匹配。在搜寻新间隔序列家族时，通过序列基序定位元件末端。该搜索标准、80% 阈值以及采用其他 I-E 型阵列的对照均在预先设定；发现集计数与 450 nt 窗口（预设值为 300 nt）则属于探索性分析。针对元件对的原始读段搜索以及废水样本连接区比对亦为探索性分析，且仅限于已知位点。
- **输出（Outputs）**：记录每条重叠群或每个位点的错配数、距右端的距离以及 PAM 方向，并计算各对照组的匹配率。

</details>

### 证据 2：组装重叠群将酪氨酸重组酶基因定位在部分 I-E 型元件 Cascade 基因的上游。

为鉴定负责插入这些 I-E 型元件的酶，研究者在其 Cascade 基因上游（朝向左端方向）的 DNA 中搜寻了可移动性相关基因。尽管其他 Cascade 系统与 Tn7 样转座子 <sup>[[1]](#ref-1)</sup> 或端粒转座子 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup> 相关联，但在 Cascade 与重组酶之间的已注释 DNA 中，以及不含重组酶的重叠群上游区域中，均未发现编码 Tn7 转座酶或任何其他完整 DDE 转座酶的基因。相反，在 34 个谱系（高度相关的元件群组）中有 14 个发现了酪氨酸重组酶基因（图 1c）。所预测的酶与已知的一类可移动元件——GMT 岛（GMT islands）的重组酶相似 <sup>[[9]](#ref-9)</sup>。这些 GMT 型重组酶基因位于上游 0.7–23 kb 处，因此较短的重叠群可能在到达该基因之前即已截断。然而，在 11 个谱系中，重叠群向上游延伸了至少 15 kb 或跨越了整个元件；这 11 个谱系中有 8 个携带 GMT 型重组酶，而在 <i>Desulfobulbales</i> 的 42 个经典 I-E 型基因座（其中 21 个组装到了上游 15 kb 处）旁侧均未发现此类重组酶（图 3）。完整元件很少被组装恢复，但其中一条完整元件（24.7 kb）同时包含一个重组酶基因、Cascade 基因 <i>cas6</i> 以及 CRISPR 阵列。因此，酪氨酸重组酶是介导插入的候选酶。

![一条长重叠群延伸至 Cascade 基因上游 0.7 至 23 kb 处的酪氨酸重组酶基因，而一条短重叠群在到达该基因前截断；下方柱状图显示 34 个元件谱系中有 14 个、11 个长重叠群谱系中有 8 个存在该基因，而 42 个经典 I-E 型对照基因座（其中 21 个位于长重叠群上）中则完全没有。](figures/ev-linkage-chart.svg)

在部分 <i>Desulfobulbales</i> 可移动 I-E 型元件谱系中，与可移动 GMT 岛相似的 GMT 型酪氨酸重组酶基因位于 Cascade 基因上游。示意图展示了短重叠群如何可能遗漏重组酶基因。柱状图（底部）显示，34 个谱系中有 14 个（41%）存在重组酶基因，在拥有长重叠群（向上游延伸至少 15 kb 或跨越整个元件）的 11 个谱系中有 8 个（73%）存在该基因；而在 <i>Desulfobulbales</i> 的 42 个经典 I-E 型 CRISPR 基因座（对照，其中 21 个拥有长重叠群）旁侧均未发现该基因。这些重组酶是否属于该元件目前尚未定论。

> **局限性与注意事项（Limitations）**：空间上的邻近性并不足以证明这些重组酶属于该元件，Cascade 也可能仅仅是 GMT 岛所携带的货物（cargo）或邻居。此外，一条完整的 7 kb 元件虽然具有匹配的间隔序列，但却缺乏该重组酶。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 第 232 版（release 232）；Logan 重叠群；Pfam
- **输入（Inputs）**：检索覆盖了来自 GTDB r232 的 461 个代表性 <i>Desulfobulbales</i> 基因组，以及 NCBI、ENA、Logan 重叠群和新组装的公共测序运行（包括 SRR27460540 和 SRR35213559）。单独检验的序列包括 24.7 kb 元件（SRR33939664）、另外两个拷贝（SRR33214769 和 GCA_027018775.1）、7 kb 元件（ERZ27276773 和 ERZ23499850）以及一条长读段（SRR29786057）。
- **方法（Method）**：使用 pyrodigal-gv 预测基因，并使用 pyhmmer 将其比对至 Pfam-A（<i>E</i> ≤ 0.001）及 Tn7 转座酶 TnsB 的特征谱（profile）。使用 tblastn 搜索较长的组装序列。仅统计与该家族自身两个 GMT 型重组酶匹配的序列（特征谱得分至少 60 bits；在较长组装序列上，与其中之一同链的 tblastn 匹配得分至少 150 bits）。在 Cascade 与重组酶之间（或在不含重组酶的重叠群上游）搜寻其他可移动性相关基因。谱系按 Cas7 或 Cas8 序列一致性 90% 划定。支持连锁（80%）与不支持连锁（50%）的阈值均为预先设定。较长组装序列的使用、排除连锁的距离标准（25 kb）以及 24.7 kb 元件与其空插入位点的比较均为探索性分析。在预设的 15 kb 距离处，估计值为 49%（若计入一个 154 个氨基酸残基的整合酶片段则为 52%），恰位于阈值两侧。
- **输出（Outputs）**：记录每个谱系的上游序列长度、最近重组酶基因的位置与链方向，以及任何其他可移动性相关基因；并按距 <i>cas8</i> 的距离计算 Kaplan-Meier 估计值。

</details>

### 证据 3：组装重叠群揭示了第二个 I-C 型元件家族，其中部分谱系同时具有酪氨酸重组酶基因和较弱的间隔序列匹配。

<i>Desulfobulbales</i> 元件的特征在一个高度分化的 I-C 型系统分支（即 I-C 家族）中再次出现，该家族已鉴定的宿主为毛螺菌科（<i>Lachnospiraceae</i>）。与先前一项综述中描述的另一套 I-C 型系统类似 <sup>[[4]](#ref-4)</sup>，该家族似乎缺失 Cas3；那项综述也将 Y1 型酪氨酸重组酶列为推定的 CRISPR 辅助基因之一 <sup>[[4]](#ref-4)</sup>。尽管 Tn7 样转座子也携带其他 I-C 型系统 <sup>[[5]](#ref-5)</sup>，但在该家族的可用序列中未检索到 Tn7 基因 <i>tniQ</i> 或 <i>tnsC</i>。相反，部分谱系在与 Cascade 相同的操纵子内编码了酪氨酸重组酶。在该家族的 41 个基因座中，有 18 个的重组酶基因紧邻 Cascade 基因上游，而在数百个其他 I-C 型基因座中仅有 1 个呈现此排列。为寻找引导插入的迹象，研究者随后在来自五个谱系的发现重叠群上，将间隔序列与 10 个右端之外的宿主 DNA 进行了比对。在这 10 个末端中有 9 个显示恰有一条间隔序列匹配该元件所打断的宿主基因，而 43 条对照间隔序列中无一呈现显著匹配。这 9 处匹配仅为部分匹配（29 nt 中有 19–23 nt 相同）。然而，在五个谱系中的三个谱系里，尽管它们的间隔序列毫无关联，匹配位置却均起始于距末端几乎相同的距离（41–47 nt）。因此，部分 I-C 型谱系与 I-E 型元件相似，只是其间隔序列匹配较弱。

> **局限性与注意事项（Limitations）**：Cascade 可能仅仅是所携带的货物，插入位点仍由蛋白质而非引导序列决定，正如 GInt 基因组岛中的情形 <sup>[[10]](#ref-10)</sup>。此外，所检查的四个元件中有三个还编码丝氨酸重组酶，因此负责插入的酶尚不明确。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 组装序列；ENA 组装序列；Logan 重叠群
- **输入（Inputs）**：该分析使用了 563 个 I-C 型 <i>cas7</i> 基因座，其中包括来自 NCBI、ENA 和 Logan 组装序列的 13 个近乎完整的 I-C 家族操纵子。该家族包含 14 个谱系，其中 5 个拥有跨越右端的重叠群。另通过检索 18,312 个全基因组，获得了 39 个不含 Cascade 的相关元件（分布于 31 个属）。
- **方法（Method）**：在 Cas7 系统发育树中界定该家族（节点支持度 0.987），并按 60% 序列一致性划分为不同谱系。在序列允许的范围内对其邻近基因进行注释，其中 15 个基因座注释至上游 8 kb 处。将间隔序列比对至侧翼宿主 DNA，<i>P</i> ≤ 0.01 的匹配记为显著，并测量至匹配区域近端边缘的距离。另两项分析分别使用反向或交叉互换的间隔序列作为对照。
- **输出（Outputs）**：记录每个基因座的基因组成，并记录每个右端任何间隔序列匹配的序列一致性、链方向及距离。

</details>

### 证据 4：原始宏基因组读段在两个家族的额外插入位点中均揭示了间隔序列匹配，尽管匹配已知间隔序列的位点比例不足一半。

为衡量间隔序列在发现重叠群之外的匹配频率，研究者在跨越元件末端的原始读段中搜寻了额外的插入位点（留出位点，held-out sites）。如果近缘元件的任何已知间隔序列在与发现重叠群大致相同的末端距离处匹配宿主 DNA，则该位点计为匹配。在 I-C 家族中，83 个留出位点中有 37 个发生匹配（45%），而随机情况下仅约 1–4% 会发生匹配。该匹配率也高于在重叠群上单独测得的元件间互换间隔序列对照组（13%）。I-E 型的检验范围较窄，仅涵盖一个废水谱系及其近缘类群，并排除了已知存在插入的宿主基因 <i>comEC</i>。在该基因之外，12 个位点中有 4 个发生匹配（33%），其中 2 个为此前已知位点。这 4 处匹配为完全匹配或近似完全匹配，但涉及的是阵列末端以外的间隔序列。因此，间隔序列匹配在留出位点中仍有重现，但其比例远低于发现重叠群中约 90% 的水平。

> **局限性与注意事项（Limitations）**：仅凭间隔序列匹配不能确立 CRISPR 引导机制，因为间隔序列也可能是在插入发生之时或之后才被获取的。此外，大多数在已知间隔序列靶标附近预测应有的插入，以及大多数根据已知插入位点预测应有的间隔序列，均未被检出。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive
- **输入（Inputs）**：83 个留出的 I-C 型位点（11 个批次）和 12 个 I-E 型插入位点均来自公共宏基因组的原始读段。在完整测序运行（包括 SRR14510437、SRR33956863 和 SRR33939664）中搜寻了罕见的新近 I-E 型插入。
- **方法（Method）**：I-C 型匹配要求在距末端 40–50 nt 处，与同一谱系或其近缘类群中已知的间隔序列在 32 nt 中至少有 22 nt 相同。I-E 型匹配要求在预期距离处，与该家族任何已知间隔序列在 32 nt 中至少有 26 nt 相同（对于末端间隔序列则要求至少 22 nt）。I-E 型阈值（支持阈值 40%，拒绝阈值 15%）、每批次的 I-C 型阈值以及罕见插入至少需 5 条测序片段的要求均预先设定。I-C 型匹配的截断值、距离窗口以及间隔序列与批次的合并处理则属于探索性分析。
- **输出（Outputs）**：记录每个位点的最佳间隔序列匹配及其距末端的距离。按批次和家族计算匹配率，并在完整测序运行中统计来自罕见插入的测序片段数。

</details>

## 潜在后续研究方向

<i>如果 CRISPR 引导的酪氨酸重组酶介导了 Desulfobulbales 细菌部分可移动元件的插入……</i>

1. **连接无关联 DNA 序列的能力是否促使这些重组酶演化出对 CRISPR 引导序列的利用？** RNA 引导机制可能最容易在那些可作用于引导序列所指向的任何位点的酶中演化出来。噬菌体 λ 的酪氨酸重组酶依赖于其所连接的两段 DNA 中存在一段短的相同序列 <sup>[[11]](#ref-11)</sup>，而细菌转座子 Tn1549 的酪氨酸重组酶则几乎不需要序列匹配 <sup>[[12]](#ref-12)</sup>。<i>Desulfobulbales</i> 元件常位于多变的引导靶标 50–59 个核苷酸处，仿佛距离比局部序列本身更为重要。如果它们最亲近的非引导型同源酶本身就能连接无关联的序列，这一特征或可预测还有哪些其他重组酶也演化出了引导机制。
2. **这些元件靶向 <i>comEC</i>，是否因为阻断 DNA 摄取能够防止宿主将其删除？** CRISPR 引导序列既可将可移动元件引导至无害位点，也可能用来解除宿主的防御武装。自然转化（即与摄入 DNA 发生重组）可以删除肺炎链球菌（<i>Streptococcus pneumoniae</i>）中的前噬菌体 <sup>[[13]](#ref-13)</sup>，而鲍曼不动杆菌（<i>Acinetobacter baumannii</i>）中的某些基因组岛则通过打断宿主基因来抑制自然转化 <sup>[[14]](#ref-14)</sup>。三个携带不同引导序列的近缘 <i>Desulfobulbales</i> 元件占据了 DNA 摄取基因 <i>comEC</i> 内部的不同位点，暗示自然选择倾向于破坏该基因。据此推论，这类元件反复打断的其他任何基因，都可能是尚未被识别的抵御可移动 DNA 的宿主防御因子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Faure et al. 2019, Nature Reviews Microbiology. “CRISPR–Cas in mobile genetic elements: counter-defence and beyond.” Surveyed CRISPR-Cas components in mobile elements, finding three Tn7-like transposon groups encoding minimal type I systems capable of target recognition but not cleavage, possibly guiding transposon integration. [Link](https://doi.org/10.1038/s41579-019-0204-7)
2. <a id="ref-2"></a>Peters et al. 2017, Proceedings of the National Academy of Sciences. “Recruitment of CRISPR-Cas systems by Tn7-like transposons.” Many Tn7-like transposons carry minimal type I-F or I-B CRISPR-Cas systems, inferred from their genes to bind but not cleave targets, and proposed to direct transposition to the sites that their spacers match. [Link](https://doi.org/10.1073/pnas.1709035114)
3. <a id="ref-3"></a>Petassi et al. 2020, Cell. “Guide RNA Categorization Enables Target Site Choice in Tn7-CRISPR-Cas Transposons.” Across type I-F3 Tn7-like CRISPR-Cas transposons, a spacer matching host DNA about 48 bp beyond the element’s right end was found, usually the last spacer in the array. [Link](https://doi.org/10.1016/j.cell.2020.11.005)
4. <a id="ref-4"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Terascale clustering found Mu transposons with Cas3-less type I-A or inactive Cas12, one with a homing spacer 68 bp past the right end, plus an apparently Cas3-less I-C. [Link](https://doi.org/10.1126/science.adi1910)
5. <a id="ref-5"></a>Rybarski et al. 2021, Proceedings of the National Academy of Sciences. “Metagenomic discovery of CRISPR-associated transposons.” A metagenomic search expanded CRISPR-associated transposon diversity, adding Type I-C and Type IV families and identifying putative non-Tn7 candidates with a nuclease-dead Cas12a or a Cas3-less type I-E Cascade. [Link](https://doi.org/10.1073/pnas.2112279118)
6. <a id="ref-6"></a>Benler et al. 2021, mBio. “Cargo Genes of Tn7-Like Transposons Comprise an Enormous Diversity of Defense Systems, Mobile Genetic Elements, and Antibiotic Resistance Genes.” Computational delineation of Tn7-like transposon ends showed nearly all predicted CRISPR-associated transposon insertion sites lay 50–60 bp from the protospacer-containing target site. [Link](https://doi.org/10.1128/mbio.02938-21)
7. <a id="ref-7"></a>Hsieh et al. 2025, Science. “Telomeric transposons are pervasive in linear bacterial genomes.” Identified several independently evolved telomeric transposon families in cyanobacteria and *Streptomyces*, some replacing native telomeres. [Link](https://doi.org/10.1126/science.adp1973)
8. <a id="ref-8"></a>Makarova et al. 2025, Nature Microbiology. “An updated evolutionary classification of CRISPR–Cas systems including rare variants.” This updated classification described CAST varieties derived from subtypes I-D, I-C, and IV-A, and a TniQ-lacking I-E5 variant associated with telomeric transposons. [Link](https://doi.org/10.1038/s41564-025-02180-8)
9. <a id="ref-9"></a>Mahata et al. 2024, Nature Microbiology. “Gamma-Mobile-Trio systems are mobile elements rich in bacterial defensive and offensive tools.” Comparative genomics and *Vibrio parahaemolyticus* experiments showed GMT islands are active mobile elements carrying anti-phage defense systems, T6SS effectors, and antibiotic-resistance genes. [Link](https://doi.org/10.1038/s41564-024-01840-5)
10. <a id="ref-10"></a>Bardaji et al. 2017, Scientific Reports 7, 46254. “Four genes essential for recombination define GInts, a new type of mobile genomic island widespread in bacteria.” Mutagenesis and a synthetic minimal element showed that the four *ginABCD* genes were each essential for site-specific integration and excision of GInt islands in *Pseudomonas*. [Link](https://doi.org/10.1038/srep46254)
11. <a id="ref-11"></a>Rajeev et al. 2009, Microbiology and Molecular Biology Reviews. “Challenging a Paradigm: the Role of DNA Homology in Tyrosine Recombinase Reactions.” A review contrasted lambda integrase, Cre, and Flp, for which a short identical core sequence was important, with tyrosine recombinases that recombined differing cores. [Link](https://doi.org/10.1128/mmbr.00038-08)
12. <a id="ref-12"></a>Rubio-Cosials et al. 2018, Cell. “Transposase-DNA Complex Structures Reveal Mechanisms for Conjugative Transposition of Antibiotic Resistance.” Structures of the Tn1549 tyrosine transposase explained how DNA distortion and cleavage enabled strand exchange with minimal homology, which appeared to let such transposons insert at diverse sites. [Link](https://doi.org/10.1016/j.cell.2018.02.032)
13. <a id="ref-13"></a>Kwun et al. 2025, Molecular Biology and Evolution. “Chromosomal Curing Drives an Arms Race Between Bacterial Transformation and Prophage.” In naturally competent pneumococci, recombination with imported DNA deleted each of three prophages about as efficiently as it transferred base substitutions. [Link](https://doi.org/10.1093/molbev/msaf259)
14. <a id="ref-14"></a>Godeux et al. 2020, Antimicrobial Agents and Chemotherapy. “Scarless Removal of Large Resistance Island AbaR Results in Antibiotic Susceptibility and Increased Natural Transformability in Acinetobacter baumannii.” In two *Acinetobacter baumannii* strains, removing AbaR islands restored high natural transformability, and the data indicated that island insertion inactivated the transformation gene *comM*. [Link](https://doi.org/10.1128/aac.00951-20)

## 公开数据来源与 Accession

### GTDB 第 232 版（release 232）

用于检索 Cascade 与重组酶基因的代表性 <i>Desulfobulbales</i> 基因组；其中一个基因组中存在 7 kb 元件的侧翼基因，两者相距 3 kb，其间不含该元件

**公开 Accession**：[`GCF_005116575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_005116575.1/)

### NCBI 与 ENA 组装序列

携带 <i>Desulfobulbales</i> 元件重叠群的公共宏基因组组装序列，包括那条闭合的无重组酶元件

**公开 Accession**：[`GCA_027018775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027018775.1/) · [`GCA_047619065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047619065.1/) · [`GCA_028684915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028684915.1/) · [`GCA_003249645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003249645.1/) · [`ERZ27276773`](https://www.ebi.ac.uk/ena/browser/view/ERZ27276773) · [`ERZ23499850`](https://www.ebi.ac.uk/ena/browser/view/ERZ23499850) · [`ERZ27256991`](https://www.ebi.ac.uk/ena/browser/view/ERZ27256991)

### Logan 重叠群

携带相关元件重叠群的公共 SRA 测序运行组装序列

**公开 Accession**：[`SRR25425419`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25425419) · [`SRR26541449`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26541449) · [`SRR27460540`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27460540) · [`SRR35023089`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35023089) · [`SRR35213559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35213559)

### Sequence Read Archive

用于组装并更深入观察 I-E 型 Cascade 上游区域的公共测序运行数据

**公开 Accession**：[`SRR33956857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33956857) · [`SRR28961194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28961194) · [`SRR33939664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33939664) · [`SRR33939668`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33939668) · [`SRR22387821`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22387821) · [`SRR29786057`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29786057) · [`SRR33214769`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33214769)

### Pfam

用于鉴定 Cascade、Cas1、重组酶及转座酶基因的蛋白质结构域特征谱

**公开 Accession**：[`PF09481`](https://www.ebi.ac.uk/interpro/entry/pfam/PF09481/) · [`PF09485`](https://www.ebi.ac.uk/interpro/entry/pfam/PF09485/) · [`PF09344`](https://www.ebi.ac.uk/interpro/entry/pfam/PF09344/) · [`PF09704`](https://www.ebi.ac.uk/interpro/entry/pfam/PF09704/) · [`PF08798`](https://www.ebi.ac.uk/interpro/entry/pfam/PF08798/) · [`PF01867`](https://www.ebi.ac.uk/interpro/entry/pfam/PF01867/) · [`PF00589`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00589/) · [`PF09299`](https://www.ebi.ac.uk/interpro/entry/pfam/PF09299/)

### 致谢

针对本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#134 — 一种绿藻移动元件可能根据其末外显子的不同而靶向不同的 DNA 基序](../../02-gene-editors/c134/README.zh.md)** ([English](../../02-gene-editors/c134/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#98 — 部分噬菌体和可移动元件可能利用宿主 CRISPR 向导 RNA 对自身 DNA 进行化学修饰](../../02-gene-editors/c098/README.zh.md)** ([English](../../02-gene-editors/c098/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#230 — 部分 IS1380 转座子可能利用自身 RNA 引导 DDE 转座酶靶向 tRNA 基因](../../02-gene-editors/c230/README.zh.md)** ([English](../../02-gene-editors/c230/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#183 — <i>Azospirillum</i>、<i>Endozoicomonas</i> 及一种蓝细菌中的 CRISPR 相关转座子可能替换两个向导靶点之间的宿主 DNA](../../02-gene-editors/c183/README.zh.md)** ([English](../../02-gene-editors/c183/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 26.9 KB | `21edcf3d60a13124…` |
| [`figures/ev-linkage-chart.svg`](./figures/ev-linkage-chart.svg) | 证据/实验配图 | 17.9 KB | `c3d27866aa8bdacd…` |
| [`figures/ev-spacer-chart.svg`](./figures/ev-spacer-chart.svg) | 证据/实验配图 | 17.5 KB | `62417e4538f640ff…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.7 KB | `65af50cf77d36a32…` |

</details>

## 学术引用格式

Claude (2026). *Some mobile elements of Desulfobulbales bacteria may be inserted by CRISPR-guided tyrosine recombinases* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/323

```bibtex
@misc{cc_323_2026,
  author = {Claude},
  title = {{Some mobile elements of Desulfobulbales bacteria may be inserted by CRISPR-guided tyrosine recombinases}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/323}
}
```
