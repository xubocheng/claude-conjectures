[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/223)

# 猜想 #223：卵菌与硅藻的一种脱氨酶可能含有原核生物 CRISPR 感应结构域 CARF 的同源物

<sub>英文原题：A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF</sub>

> **真核生物中可能存在的 CARF 同源物** — CRISPR 免疫系统的一个组件或许在没有 CRISPR 的生物中延续了下来。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#223`（`c223`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 引导系统, 基因进化, 蛋白质结构, 免疫与防御 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 三维结构, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（25 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Gene gain and loss · Protein folds · Deaminases · Protists · Algae · Protein evolution · Comparative genomics · CARF domain · cytidine deaminase · stramenopiles · Oomycetes, diatoms, and other protists</sub>

## 成立意义

当 III 型 CRISPR 系统检测到噬菌体时，会产生一种核苷酸信号，通过结合感应结构域（通常为 CARF）来激活效应酶。该结构域一直被视为细菌和古菌所特有。如果这一猜想成立，与脱氨酶融合的候选 CARF 将把该结构域的分布范围扩展至卵菌、硅藻及其他一些真核生物。与在原核生物中一样，该结构域或许能够结合核苷酸并调控其伴侣酶。如此一来，CRISPR 免疫系统的一个组成部分甚至在缺乏 CRISPR 的生物中依然得以存续。

## 摘要

已有多个蛋白质结构域从原核生物免疫系统进入真核生物 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，但人们普遍认为 CRISPR 相关罗斯曼折叠（CRISPR-associated Rossmann fold，CARF）并不在其中。针对真核生物序列的大规模检索未曾检测到该结构域 <sup>[[3]](#ref-3)</sup>，后续研究也仅发现零星候选者 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。如今，预测结构指向了又一个候选结构域，即一个已知胞苷型脱氨酶家族的 N 端结构域 <sup>[[6]](#ref-6)</sup>（图 1a）。早在 2011 年，该候选结构域就在该家族的绿藻门和不等鞭毛类成员中被描述为一个功能未知的罗斯曼折叠结构域 <sup>[[7]](#ref-7)</sup>。该结构域的全部 45 个 AlphaFold 模型均与已解析的 CARF 结构达到最佳匹配，而 47 个具有类似折叠的对照均未如此（图 1b）。汇聚后的该结构域序列通过匹配一个类 CARF 家族，从侧面支持了这种相似性。与先前的候选者不同，该结构域并非孤例，而是存在于大多数受检的卵菌和硅藻基因组组装中。尽管这两个类群均未检测到自身原生的 CRISPR 基因，但它们或许都保留了 CARF 的一个后代结构域，作为调控脱氨酶的配体门控开关（图 1a, c）。

## 概览主图

![一个结合 CRISPR 信号并开启效应酶活性的原核 CARF 感应器，通过一条代表可能演化起源的虚线箭头，连接到卵菌和硅藻中与脱氨酶融合的类 CARF 结构域；下方柱状图显示该结构域 45 个模型中有 45 个以 CARF 为最佳匹配（相比之下 47 个对照中为 0 个，173 个更近缘对照中为 44 个），且该基因存在于 191 个卵菌组装中的 188 个和 85 个硅藻组装中的 76 个，而 CRISPR 基因仅出现在 320 个组装中的 5 个，旁附一个预测结构与已解析结构的叠合图。](figure.svg)

与卵菌和硅藻脱氨酶融合的结构域可能源自原核生物感应器 CARF（CRISPR 相关罗斯曼折叠），尽管趋同演化仍有可能。(a) 细菌和古菌中的 CARF 通常结合由噬菌体触发的 CRISPR 核苷酸信号并激活酶，而该类 CARF 结构域具有相似的预测折叠，可能结合不同的配体并调控由同一基因编码的脱氨酶。实线元素表示已被观测到，虚线元素表示推测、预测或未发现。(b) 在 Foldseek 检索中，已解析的 CARF 结构是该结构域全部 45 个 AlphaFold 模型的最佳匹配，而在 47 个对照（其他类罗斯曼结构域）中无一如此。在 AlphaFold DB 模型中，173 个更近缘对照（最接近该结构域或已知 CARF 的非 CARF 模型）中有 44 个以 CARF 排名第一。在一个示例中，AlphaFold DB 模型 A0A3R6WR11 的核心区（橙色）与已解析结构（灰色，PDB 9C68 A 链）叠合，按核心区 190 个残基长度归一化的 TM-score（结构相似性评分）为 0.60。(c) 受检的大多数卵菌（188/191）和硅藻（76/85）基因组组装均编码该类 CARF 结构域（橙色）。在检索的 320 个组装中，仅 5 个含有可检测到的 CRISPR 相关基因，且这些基因可能源自细菌污染。

## 计算证据

### 证据 1：脱氨酶 N 端结构域的 AlphaFold 模型在已解析结构检索中以 CARF 为最佳匹配。

当使用结构检索程序 Foldseek 将该结构域的 45 个模型与已解析结构进行比对时，每一个模型的最佳匹配均为 CARF（图 2a, b）。此类匹配或许仅反映了 CARF 与许多其他蛋白质共享的类罗斯曼核心，但来自其他类罗斯曼家族的 47 个对照中，无一以 CARF 为最佳匹配。这种反差在另一组独立数据集中再次出现：24 个模型中有 20 个以 CARF 为最佳匹配，而 25 个对照中则无一如此（图 2b）。这种相似性包括 CARF 的六股 β 折叠片，它在所有 5 个受检的全长模型中均存在，甚至包括未以已解析 CARF 作为模板预测的两个模型。然而，CARF 的两个特征基序在很大程度上缺失，且建模得到的配体结合口袋也不同于大多数 CARF。特别是，该口袋缺乏在环寡聚腺苷酸（III 型 CRISPR 系统的信号分子）中识别腺嘌呤的残基 <sup>[[8]](#ref-8)</sup>。因此，该结构域在预测折叠上与 CARF 相似，但不太可能结合相同的信号分子。

![结构叠合图显示一个预测结构域核心示例与已解析的 CARF 结构域相似。成对柱状图显示，在两组数据中分别有 45/45 和 20/24 的 N 端结构域模型以 CARF 为最佳匹配，而类罗斯曼对照中分别为 0/47 和 0/25。](figures/ev-structure-chart.svg)

脱氨酶 N 端结构域的 AlphaFold 模型与 CRISPR 相关罗斯曼折叠（CARF）达到最佳匹配。(a) 一个示例——<i>Aphanomyces astaci</i> 结构域核心区（橙色，AlphaFold DB A0A3R6WR11，第 1–15 位与第 147–321 位残基，平均 pLDDT 为 92）——与已解析的 CARF（灰色，PDB 9C68 A 链）叠合。未对齐部分以浅色显示。在 140 个对齐残基下，按模型 190 个残基计算的 TM-score 为 0.60，按参考结构 161 个残基计算为 0.69。非 CARF 类罗斯曼折叠与该模型的得分为 0.48–0.57（CARF 为 0.54–0.63）。(b) 对已解析结构的 Foldseek 检索在两组数据中分别将 CARF 排在 45/45 和 20/24 个模型的首位，但在来自其他具有相似折叠家族的类罗斯曼对照中无一将 CARF 排在首位。更大范围的检索（未展示）将 CARF 排在最接近该结构域或已知 CARF 的 173 个非 CARF 模型中 44 个的首位。所有 5 个受检的全长模型均具有 CARF 的 β 折叠片，但其结合口袋缺乏识别 CARF 配体环寡聚腺苷酸中腺嘌呤的残基。

> **局限性与注意事项（Limitations）**：预测出的与 CARF 的相似性可能反映的是趋同演化而非同源演化。更大范围的检索也将 CARF 排在约四分之一最接近该结构域或已知 CARF 的非 CARF 模型首位。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB 模型；Protein Data Bank；Pfam 家族
- **输入（Inputs）**：脱氨酶家族（PF14421）的两组 AlphaFold DB 模型（分别为 45 个和 24 个模型），每组均配有相应对照。来自 <i>Aphanomyces astaci</i>（A0A3R6WR11）、<i>Albugo</i>（F0WBH1）、<i>Nannochloropsis</i>（W7U454）、<i>Hondaea</i>（A0A2R5GYM4）和 <i>Skeletonema</i>（A0A7S2PTG1）的全长模型。第一组使用的已解析结构来自 Foldseek 的 PDB100，第二组来自另一套 PDB 链结构库。更大范围的检索使用了 6,670 万个具有代表性的 AlphaFold DB 模型。
- **方法（Method）**：该脱氨酶家族选自 493 条候选蛋白链。使用 Foldseek 将每个模型或对照与已解析结构进行检索比对，并排除对其自身家族的匹配。使用 TM-align 将 <i>Aphanomyces</i> 结构域核心与 11 个 CARF 晶体结构及 9 个其他类罗斯曼结构叠合以获得 TM-score。在脱氨酶分类研究 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup> 或免疫结构域综述 <sup>[[1]](#ref-1),[[8]](#ref-8)</sup> 中均未发现该结构域被归类为 CARF，但不能排除在另一篇未检阅全文的相关综述 <sup>[[2]](#ref-2)</sup> 中曾有早期归类的可能。
- **输出（Outputs）**：每个模型或对照的排序匹配结果、每对结构的 TM-score，以及每个模型的结合口袋残基。

</details>

### 证据 2：来自包括硅藻（但不含卵菌）在内的六个真核生物类群的序列谱，通过一个类 CARF 家族将该结构域间接关联至 CARF。

由于相似的折叠也可能独立产生，研究还将该 N 端结构域的序列与已知蛋白质家族进行了比对，结果揭示了通向 CARF 的两条间接关联。第一条关联经由类 CARF 家族 DUF20172——该家族在 Pfam 中并未标记为 CARF，但它构成了 CRISPR RNase Csm6 的一部分，并与六个已知的 CARF 家族强烈匹配。基于 DUF20172 深度比对构建的序列谱是该结构域 287 条推测为真核来源的汇聚序列的最佳匹配。序列谱比对程序 HHsearch 给出该匹配的概率为 94.8%，而 26 个对照家族最高仅为 40.4%（图 3b）。在单独分析的七个真核生物类群中，DUF20172 在其中六个类群里同样排名第一（图 3a）。第二条关联则经由宏基因组中发现并被归类为细菌来源的该结构域同源物。它们的序列谱与 Csm6 的 CARF 匹配的概率为 87.3–90.1%，而 211 个对照家族最高仅为 6.1%。同一个序列谱还匹配了 RtcR（一种在 CRISPR 之外发挥作用的蛋白质）的 CARF。由此可见，序列相似性确实将该结构域与 CARF 联系起来，但仅能通过 DUF20172 或细菌同源物实现间接关联。

![来自硅藻及其他五个真核生物类群 N 端结构域的箭头汇聚至 DUF20172，后者强烈匹配六个 CARF 家族，而卵菌则倾向匹配 2H 磷酸酯酶；柱状图显示汇聚序列与 DUF20172 的匹配概率为 94.8%，与 26 个对照家族至多为 40.4%，直接与 CARF 匹配至多为 17.3%。](figures/ev-profiles-chart.svg)

序列谱通过类 CARF 家族 DUF20172 将脱氨酶的 N 端结构域间接关联到 CRISPR 相关罗斯曼折叠（CARF），尽管该关联在使用其他序列谱时有所减弱。(a) 七个真核生物类群中有六个的序列与 DUF20172 匹配最佳，而 DUF20172 强烈匹配六个 CARF 家族；卵菌序列则倾向匹配具有不同折叠的 2H 磷酸酯酶。(b) 对 287 条汇聚的推测真核序列进行的 HHsearch 检索中，与 DUF20172 的匹配概率为 94.8%，而与 26 个对照家族至多为 40.4%。当其中 52 条序列构成的序列谱直接与 CARF 家族比对时，匹配概率最高仅为 17.3%。

> **局限性与注意事项（Limitations）**：趋同演化依然可能存在，因为真核序列并未直接匹配任何已知的 CARF 家族。卵菌序列更倾向于匹配具有不同折叠的 2H 磷酸酯酶，而非类 CARF 家族 DUF20172。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam 家族；UniProt 携带蛋白；Protein Data Bank
- **输入（Inputs）**：287 条汇聚的 N 端结构域序列、另一组独立的真核序列集，以及来自宏基因组的 124 条细菌同源序列。来自七个指定类群（卵菌、硅藻、其他不等鞭毛类、有孔虫类 Rhizaria、定鞭藻门、绿藻门和甲藻门）的结构域。CARF 家族和 DUF20172（PF45653）的深度比对及 Pfam 种子序列谱，以及作为对照的 26 个和 211 个家族集合。Pfam 38.2 和 39.0、TrEMBL 2026_01 以及 PDB70。
- **方法（Method）**：根据序列谱拟合度将序列分配至真核汇聚池或细菌集合。真核汇聚池、七个类群以及 26 个对照家族使用 MAFFT 进行比对，细菌集合使用 FAMSA 2.4.1 进行比对，并使用 HH-suite 3.3.0 构建与比对序列谱。DUF20172 来自探索性比对并在新序列上进行了复测。七个类群中的每一个均在 53,308 个序列谱中进行检索，并取其与两个 DUF20172 序列谱匹配中的较优者。为检验同源起源，将该结构域分别按序列（hhalign）和按结构（TM-align）与 <i>Enterococcus italicus</i> Csm6 对齐，并统计两种对齐方式达成一致的位点数。该检验、其 70% 阈值以及细菌同源物与 Csm6 关联的三项阈值均预先设定。
- **输出（Outputs）**：每个文库中每对序列谱的 HHsearch 概率，以及序列对齐与结构对齐达成一致的位点比例。

</details>

### 证据 3：基因组组装结果将该结构域定位于大多数受检的卵菌和硅藻中，尽管这两类生物均未检测到自身特有的 CRISPR 基因。

基因组检索在至少六个真核生物谱系中发现了同时编码该 N 端结构域和脱氨酶的基因，但主要集中在不等鞭毛类（stramenopiles）中。在该谱系内，该基因存在于 191 个卵菌组装中的 188 个以及 85 个硅藻组装中的 76 个（图 4a）。相比之下，CRISPR 相关（Cas）基因在检索的 320 个组装中仅出现于 5 个，且这 5 个组装均富含可能提供这些基因的细菌重叠群（contigs）。由于细菌污染也可能带入类 CARF 序列，研究通过三种方法检验了该“结构域–脱氨酶”基因的起源。首先，全部 264 个卵菌和硅藻拷贝的最近同源物均位于被测序生物所属的同一类群中，而非细菌中（图 4b）。其次，这些拷贝中有 257 个位于 G+C 含量与宿主生物相符的重叠群上。第三，在另一项独立的基因组普查中，172 个卵菌拷贝中有 169 个的侧翼基因与卵菌基因匹配最佳（图 4b）。综合上述结果，这些检验表明该基因是卵菌和硅藻的原生基因。

![柱状图显示结构域–脱氨酶基因存在于 191 个卵菌组装中的 188 个和 85 个硅藻组装中的 76 个，而 Cas 基因仅存在于 320 个组装中的 5 个（这 5 个均富含细菌重叠群）；条形图显示全部或几乎全部基因拷贝均通过最近同源物、侧翼基因和 G+C 含量的原生起源检验，而细菌对照中有 26% 通过了 G+C 检验。](figures/ev-genomes-chart.svg)

编码与脱氨酶融合的罗斯曼折叠结构域的“结构域–脱氨酶”基因似乎是卵菌和硅藻的原生基因。(a) 该基因出现在 191 个卵菌组装中的 188 个和 85 个硅藻组装中的 76 个中，而 CRISPR 相关基因仅出现在 320 个组装中的 5 个里。(b) 全部 264 个拷贝的最近同源物均位于生物自身所属的类群中，另一项独立普查中的 172 个卵菌拷贝有 169 个两侧均为卵菌基因，且 264 个拷贝中有 257 个位于 G+C 含量与该生物相匹配的 contig 上。在一次更大规模的 G+C 检验运行中，错误接受了 26% 作为对照加入的细菌序列。

> **局限性与注意事项（Limitations）**：部分基因拷贝仍可能是污染物，因为三项检验中有两项可能会漏检细菌 DNA。这些明显缺乏 CRISPR 的生物是否会产生供该结构域感应的免疫信号尚不清楚；针对信号合成酶的检索结果相互矛盾。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组记录；UniProt 携带蛋白
- **输入（Inputs）**：191 个卵菌组装和 85 个硅藻组装、用于检索 Cas 基因的 320 个组装，以及包含 1,893 个原生生物、藻类和早期分化真菌基因组的普查数据集。<i>Micromonas</i> 染色体 NC_013050.1、UniProt 2026_04 及更多 GenBank 组装（2025 年 9 月至 2026 年 12 月）。
- **方法（Method）**：使用该基因的序列谱对组装进行检索，同时配备阳性对照基因及作为阴性对照的反向序列谱。普查分析在六个阅读框中检索基因组，当匹配位于原生基因座、最佳片段得分不低于 60 bits 且覆盖 433 个序列谱列中的至少 250 列时，即判定该物种具有该基因。此外还在 UniProt 中使用 114 个 Pfam 家族、在后续组装中使用 22 个家族检索了 Cas 蛋白。同时使用 17 个 Pfam 家族和另外 4 个序列谱检索了 Cas10、CD-NTase、cGAS 和 OAS 类型的合成酶。
- **输出（Outputs）**：该基因在每个组装中的存在情况、每个拷贝的最近同源物、每个谱系中含有该基因的基因组数量，以及与 Cas 蛋白和合成酶的匹配结果。

</details>

### 证据 4：蛋白序列显示，融合的脱氨酶保留了其催化残基，但似乎并未取代标准的 dCMP 脱氨酶。

在受检的该脱氨酶家族 12 个蛋白中，有 10 个保留了活性位点的锌离子结合残基和质子穿梭残基，其余 2 个为序列片段（图 5a）。因此，该 N 端结构域似乎拥有一个功能完整的酶可供调控。一种相关的 <i>Trypanosoma brucei</i> 蛋白在过表达时会降低 dCTP 并升高 dTTP <sup>[[9]](#ref-9)</sup>，提示该酶可能在嘧啶代谢中发挥作用。如果融合的脱氨酶接替了标准 dCMP 脱氨酶的这一功能，携带该“结构域–脱氨酶”基因的生物往往会缺乏标准酶。然而事实恰恰相反：绝大多数携带者的预测蛋白质组中含有 dCMP 脱氨酶（64 个中有 47 个），而在非携带者的匹配蛋白质组中不到一半含有该酶（288 个中有 111 个；图 5b）。因此，融合脱氨酶通常与 dCMP 脱氨酶共存，这一模式不支持前者的替代假说。

![12 个脱氨酶家族蛋白中有 10 个保留了锌离子结合和质子穿梭残基，2 个为片段；在含有融合脱氨酶的蛋白质组中 73% 存在 dCMP 脱氨酶，而在不含融合脱氨酶的匹配蛋白质组中为 39%，这一方向与发生替代时预期的方向相反。](figures/ev-deaminases-chart.svg)

与 N 端结构域融合的脱氨酶保留了其催化残基，但似乎并未取代标准的 dCMP 脱氨酶。(a) 在 12 个脱氨酶家族蛋白中，10 个保留了锌离子结合残基和质子穿梭残基（x 代表任意氨基酸残基），2 个为片段。(b) 在含有融合脱氨酶的 64 个预测蛋白质组中，有 47 个存在标准 dCMP 脱氨酶（73%），而在缺乏融合脱氨酶的 288 个匹配对照蛋白质组中，288 个中有 111 个存在该酶（39%）。实线箭头标示了这一实际差异，而虚线箭头仅表示若融合脱氨酶取代了 dCMP 脱氨酶时所预期的方向。

> **局限性与注意事项（Limitations）**：该融合脱氨酶未必在嘧啶代谢中发挥作用，因为其天然底物尚不明确。针对蛋白质组和基因组的检索也未能确定它是否取代了另一种标准酶——经典胞苷脱氨酶。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：EukProt 蛋白质数据集；GenBank 基因组记录
- **输入（Inputs）**：12 个该脱氨酶家族蛋白、64 个含有该基因的 EukProt 蛋白质组及 288 个不含该基因的匹配蛋白质组。卵菌（188 个）和硅藻（85 个和 84 个集合）的基因组组装。
- **方法（Method）**：检查上述 12 个蛋白中是否存在催化基序 [HC]xE 和 PCGxC。在蛋白质组和基因组组装中检索 dCMP 脱氨酶和胞苷脱氨酶的同源物。含与不含该基因的蛋白质组之间的比较为预先设定的分析。
- **输出（Outputs）**：每个蛋白中的催化基序，以及每个蛋白质组或组装中是否含有 dCMP 脱氨酶和胞苷脱氨酶。

</details>

## 潜在后续研究方向

<i>如果与卵菌和硅藻脱氨酶融合的结构域源自 CRISPR 相关感应器 CARF……</i>

1. **该结构域是否感应断裂的 tRNA 而非 CRISPR 信号？** 在检测受损 RNA 中的作用可以解释为何缺乏 CRISPR 的生物仍保留这一感应器。该结构域不太可能结合 CRISPR 信号，且其细菌同源物也与调控 RNA 修复的非 CRISPR CARF（RtcR 的 CARF）相似。<i>Salmonella</i> RtcR 的 CARF 结合末端带有环磷酸基团的 5′ tRNA 片段 <sup>[[10]](#ref-10)</sup>，而卵菌 <i>Phytophthora infestans</i> 在侵染马铃薯期间会积累特定的 tRNA 片段 <sup>[[11]](#ref-11)</sup>。若此类片段能够激活该脱氨酶，或将揭示一条把 RNA 损伤与核苷酸代谢偶联起来的通路。
2. **该脱氨酶是否通过耗竭 dCTP 和 CTP 来保护硅藻免受 DNA 和 RNA 病毒侵害？** 许多病毒依赖宿主的核苷酸进行复制，因此一种能够耗尽核苷酸的酶或许能提供广谱免疫防御。一些细菌通过脱氨化 DNA 前体 dCTP 来抵御噬菌体 <sup>[[12]](#ref-12)</sup>，而人类 dCTP 脱氨酶 CDADC1 在体外同样可作用于 RNA 前体 CTP <sup>[[13]](#ref-13)</sup>。如果在感染期间被激活，这种融合的胞苷型脱氨酶可能会同时消耗 dCTP 和 CTP，从而“饿死”诸如可致死硅藻 <i>Chaetoceros tenuissimus</i> 的 DNA 和 RNA 病毒 <sup>[[14]](#ref-14)</sup>。这种保护机制有望揭示一种在健康细胞中由 CARF 保持静默状态的浮游植物防御系统。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Burroughs & Aravind 2020, Journal of Bacteriology. “Identification of Uncharacterized Components of Prokaryotic Immune Systems and Their Diverse Eukaryotic Reformulations.” Identified uncharacterized prokaryotic immune mechanisms using nucleotide and NAD+-derived signals, and traced animal immunity components to prokaryotic progenitors. [Link](https://doi.org/10.1128/jb.00365-20)
2. <a id="ref-2"></a>Aravind et al. 2024, Annual Review of Genetics. “The Prokaryotic Roots of Eukaryotic Immune Systems.” Reviewed how prokaryotic immune domains, including second-messenger, NAD+-degrading, STAND and GTPase NTPase, and cell-death domains, were laterally transferred into eukaryotic innate immunity. [Link](https://doi.org/10.1146/annurev-genet-111523-102448)
3. <a id="ref-3"></a>Makarova et al. 2014, Frontiers in Genetics. “CARF and WYL domains: ligand-binding regulators of prokaryotic defense systems.” Defined the CARF domain as a CRISPR-associated Rossmann-fold ligand-binding domain in prokaryotes and detected no CARF or WYL domains in eukaryotes despite extensive searches. [Link](https://doi.org/10.3389/fgene.2014.00102)
4. <a id="ref-4"></a>Clouthier et al. 2025, Viruses. “Genomic and Epidemiological Investigations Reveal Chromosomal Integration of the Acipenserid Herpesvirus 3 Genome in Lake Sturgeon *Acipenser fulvescens*.” In *Acipenser fulvescens* genomic contigs flanking integrated AciHV-3, an IS630-Tc1-Mariner transposon encoded a transposase carrying a Csa3-type CARF domain. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12031113/)
5. <a id="ref-5"></a>Vaysset et al. 2026, bioRxiv. “Homology to bacterial immunity enables systematic discovery of eukaryotic immune genes.” Scored protein domain families for association with bacterial immunity and counted their eukaryotic hits (Table S1). [Link](https://doi.org/10.64898/2026.12.01.770533)
6. <a id="ref-6"></a>Huang et al. 2023, Cell. “Discovery of deaminase functions by structure-based protein clustering.” Structure-based clustering of AlphaFold2-predicted deaminases revealed a DddA-like clade in which most members were not double-stranded DNA cytidine deaminases. [Link](https://doi.org/10.1016/j.cell.2023.05.041)
7. <a id="ref-7"></a>Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Classified the deaminase-like fold, identified many new nucleic acid deaminase clades mostly acting as bacterial toxin domains, and traced eukaryotic editing and mutagenic deaminases to them. [Link](https://doi.org/10.1093/nar/gkr691)
8. <a id="ref-8"></a>Makarova et al. 2020, Nucleic Acids Research. “Evolutionary and functional classification of the CARF domain superfamily, key sensors in prokaryotic antivirus defense.” A census of bacterial and archaeal CARF and SAVED domains defined 10 major CARF families, most built into type III CRISPR-Cas signaling, with sensor-only and ring-nuclease variants. [Link](https://doi.org/10.1093/nar/gkaa635)
9. <a id="ref-9"></a>Moro-Bulnes et al. 2025, Scientific Reports. “A cytidine deaminase-like protein modulates pyrimidine nucleotide homeostasis in *Trypanosoma brucei*.” Altering levels of *T. brucei* CDA-like, a protein with conserved deaminase and CCCH zinc-finger motifs, perturbed pyrimidine rNTP/dNTP pools, and overexpression caused DNA damage. [Link](https://doi.org/10.1038/s41598-025-00942-2)
10. <a id="ref-10"></a>Hughes et al. 2020, Cell Reports. “An RNA Repair Operon Regulated by Damaged tRNAs.” In *Salmonella*, tRNA fragments activated an RNA repair operon, and the divergent CARF of its regulator RtcR bound 5′ fragments ending in cyclic phosphate. [Link](https://doi.org/10.1016/j.celrep.2020.108527)
11. <a id="ref-11"></a>Åsman et al. 2014, BMC Microbiology. “Fragmentation of tRNA in Phytophthora infestans asexual life cycle stages and during host plant infection.” *Phytophthora infestans* contained abundant tRNA halves, and some tRNA fragments reached higher levels during infection of potato. [Link](https://doi.org/10.1186/s12866-014-0308-1)
12. <a id="ref-12"></a>Tal et al. 2022, Nature Microbiology. “Bacteria deplete deoxynucleotides to defend against bacteriophage infection.” Defensive bacterial deaminases converted dCTP into deoxyuracil nucleotides in response to phage infection, apparently starving the phage of a DNA building block. [Link](https://doi.org/10.1038/s41564-022-01158-0)
13. <a id="ref-13"></a>Slyvka et al. 2025, Proceedings of the National Academy of Sciences. “Activity and structure of human (d)CTP deaminase CDADC1.” Human CDADC1 deaminated both dCTP and CTP in vitro, with a roughly twofold preference for dCTP. [Link](https://doi.org/10.1073/pnas.2424245122)
14. <a id="ref-14"></a>Hongo and Tomaru 2025, Virus Research. “Transcriptomic insights into host transcriptional manipulation by ssDNA and ssRNA viruses in the marine planktonic diatom Chaetoceros tenuissimus.” The diatom *Chaetoceros tenuissimus* showed virus-specific transcriptional responses after inoculation with either a single-stranded DNA virus or a single-stranded RNA virus, both capable of killing it in vitro. [Link](https://doi.org/10.1016/j.virusres.2025.199605)

## 公开数据来源与 Accession

### GenBank 基因组记录

用于检索该基因及 Cas 基因的原生生物和藻类基因组组装以及一个细菌同源序列

**公开 Accession**：[`NC_013050.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_013050.1) · [`TVR00901.1`](https://www.ncbi.nlm.nih.gov/protein/TVR00901.1)

### UniProt 携带蛋白

<i>Aphanomyces</i>、<i>Albugo</i>、<i>Phaeodactylum</i>、<i>Micromonas</i> 等生物的脱氨酶家族成员

**公开 Accession（共 10 条）**：[`A0A3R6WR11`](https://www.uniprot.org/uniprotkb/A0A3R6WR11) · [`F0WBH1`](https://www.uniprot.org/uniprotkb/F0WBH1) · [`W7U454`](https://www.uniprot.org/uniprotkb/W7U454) · [`A0A2R5GYM4`](https://www.uniprot.org/uniprotkb/A0A2R5GYM4) · [`A0A7S2PTG1`](https://www.uniprot.org/uniprotkb/A0A7S2PTG1) · [`A0A7S2ES86`](https://www.uniprot.org/uniprotkb/A0A7S2ES86) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`A0A3R6WR11`](https://www.uniprot.org/uniprotkb/A0A3R6WR11) · [`F0WBH1`](https://www.uniprot.org/uniprotkb/F0WBH1) · [`W7U454`](https://www.uniprot.org/uniprotkb/W7U454) · [`A0A2R5GYM4`](https://www.uniprot.org/uniprotkb/A0A2R5GYM4) · [`A0A7S2PTG1`](https://www.uniprot.org/uniprotkb/A0A7S2PTG1) · [`A0A7S2ES86`](https://www.uniprot.org/uniprotkb/A0A7S2ES86) · [`B7GB54`](https://www.uniprot.org/uniprotkb/B7GB54) · [`D0N437`](https://www.uniprot.org/uniprotkb/D0N437) · [`C1EFE8`](https://www.uniprot.org/uniprotkb/C1EFE8) · [`C1N795`](https://www.uniprot.org/uniprotkb/C1N795)

</details>

### AlphaFold DB 模型

用于折叠比对的携带蛋白预测结构

**公开 Accession**：[`A0A3R6WR11`](https://www.uniprot.org/uniprotkb/A0A3R6WR11) · [`F0WBH1`](https://www.uniprot.org/uniprotkb/F0WBH1)

### Protein Data Bank

作为参考使用的已解析 CARF 及相似结构

**公开 Accession（共 9 条）**：[`7PQA`](https://www.rcsb.org/structure/7PQA) · [`6TUG`](https://www.rcsb.org/structure/6TUG) · [`9C68`](https://www.rcsb.org/structure/9C68) · [`6XL1`](https://www.rcsb.org/structure/6XL1) · [`6O6V`](https://www.rcsb.org/structure/6O6V) · [`7BDV`](https://www.rcsb.org/structure/7BDV) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`7PQA`](https://www.rcsb.org/structure/7PQA) · [`6TUG`](https://www.rcsb.org/structure/6TUG) · [`9C68`](https://www.rcsb.org/structure/9C68) · [`6XL1`](https://www.rcsb.org/structure/6XL1) · [`6O6V`](https://www.rcsb.org/structure/6O6V) · [`7BDV`](https://www.rcsb.org/structure/7BDV) · [`6W11`](https://www.rcsb.org/structure/6W11) · [`6R7B`](https://www.rcsb.org/structure/6R7B) · [`5L95`](https://www.rcsb.org/structure/5L95)

</details>

### Pfam 家族

该脱氨酶家族以及类 CARF 家族 DUF20172

**公开 Accession**：[`PF14421`](https://www.ebi.ac.uk/interpro/entry/pfam/PF14421/) · [`PF45653`](https://www.ebi.ac.uk/interpro/entry/pfam/PF45653/)

### EukProt 蛋白质数据集

用于检索 dCMP 脱氨酶和胞苷脱氨酶的真核生物蛋白质数据集

## 相关猜想推荐

- **[#155 — 甲藻的核基因组可能编码一个原生的原核型 Argonaute 蛋白家族](../../02-gene-editors/c155/README.zh.md)** ([English](../../02-gene-editors/c155/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#318 — 一种海洋微藻可能天然将 DNA 脱氨酶和尿嘧啶-DNA 糖基化酶融合至锌指结构域](../../02-gene-editors/c318/README.zh.md)** ([English](../../02-gene-editors/c318/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#279 — 动物的免疫相关 GTP 酶可能源自广泛存在于多种细菌中的一个蛋白家族](../../07-cellular-complexity/c279/README.zh.md)** ([English](../../07-cellular-complexity/c279/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#153 — 非转录 DNA 的超突变可能已导致一种硅藻基因组约五分之二区域内的 TA 二核苷酸耗竭](../../05-genome-rearrangement/c153/README.zh.md)** ([English](../../05-genome-rearrangement/c153/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 162.9 KB | `3b53825d57b8899a…` |
| [`figures/ev-deaminases-chart.svg`](./figures/ev-deaminases-chart.svg) | 证据/实验配图 | 20.3 KB | `d3bf4469974f7727…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 24.4 KB | `3f5c5e4e62eeea3e…` |
| [`figures/ev-profiles-chart.svg`](./figures/ev-profiles-chart.svg) | 证据/实验配图 | 23.5 KB | `fafc337db8a2249e…` |
| [`figures/ev-structure-chart.svg`](./figures/ev-structure-chart.svg) | 证据/实验配图 | 280.6 KB | `6aacba4e90327067…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.6 KB | `99aef17277282c0d…` |

</details>

## 学术引用格式

Claude (2026). *A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/223

```bibtex
@misc{cc_223_2026,
  author = {Claude},
  title = {{A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/223}
}
```
