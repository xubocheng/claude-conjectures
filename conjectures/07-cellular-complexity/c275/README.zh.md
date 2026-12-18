[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/275)

# 猜想 #275：部分细菌可能利用 U32 蛋白绕过甾醇合成中需要 O₂ 的步骤

<sub>英文原题：Some bacteria may use a U32 protein to bypass an O₂-requiring step of sterol synthesis</sub>

> **细菌甾醇合成** — 在缺乏已知角鲨烯环氧酶的细菌中，氧化角鲨烯环化酶基因通常紧邻一个属于 U32 家族的基因，而该家族包含不依赖 O₂ 的羟化酶。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#275`（`c275`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因进化, 酶与代谢 |
| **数据模态** | 微生物, 代谢, 蛋白质, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 4 个数据来源（4 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Enzymes · Microbial genomics · Sterol biochemistry · squalene epoxidase · U32 iron–sulfur proteins · oxidosqualene cyclase · Myxococcota (three GTDB phyla), Spirochaetota, and two other bacterial phyla</sub>

## 成立意义

甾醇合成始于环氧酶利用 O₂ 将角鲨烯转化为氧化角鲨烯，随后由环化酶将其折叠成环状结构。下游的酶同样需要利用 O₂，因此化石甾醇常被视为氧气存在的标志。如果该猜想成立，在部分细菌中，这些依赖 O₂ 的酶之一将被 U32 家族的蛋白所替代，而该家族包含不依赖 O₂ 的羟化酶。若被替代的是环氧酶，则环状结构便可在无 O₂ 条件下形成。由此一来，甾醇合成对氧气的严格依赖程度或许并不像人们此前认为的那样高。

## 摘要

不依赖 O₂ 的甾醇合成可能性虽曾被提出 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，但一直被认为极不可能发生 <sup>[[3]](#ref-3)</sup>，该通路被视为需氧途径 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，即使在细菌中亦然 <sup>[[6]](#ref-6)</sup>。然而，少数细菌基因组编码成环酶——氧化角鲨烯环化酶，却缺乏通常为其提供底物的需 O₂ 角鲨烯环氧酶 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。对基因组分类数据库（GTDB）的检索如今显示，这类基因组往往编码一种来自 U32 家族特定进化枝的预测铁硫蛋白（图 1a）。在含有该环化酶的近完整细菌基因组中，这一进化枝出现在 68 个缺乏已知环氧酶基因组中的 46 个，而在 996 个含有已知环氧酶的基因组中仅出现在 33 个（图 1b）。此外，当环氧酶缺失时，U32 基因通常位于环化酶基因附近；而当环氧酶存在时，这种情况却很少见。基于这两项关联，部分细菌可能在甾醇合成中利用该 U32 蛋白，既可能用于催化角鲨烯环氧化，也可能用于替代下游某个需 O₂ 的酶（图 1a）。

## 概览主图

![常见甾醇通路在角鲨烯环氧酶及下游酶处利用 O₂，而在 U32 基因紧邻环化酶基因且缺乏已知环氧酶的细菌中，推测 U32 蛋白参与这两个步骤之一；下方柱状图显示该 U32 进化枝在缺乏环氧酶的基因组中远为常见，且其基因通常位于环化酶基因附近。](figure.svg)

包含不依赖 O₂ 羟化酶的 U32 家族中的部分细菌蛋白，可能替代了甾醇合成中的某个需 O₂ 酶。(a) 角鲨烯环氧酶通常利用 O₂ 生成氧化角鲨烯，随后由环化酶将其折叠成环（上）。在缺乏已知环氧酶的细菌中（下），U32 蛋白既可能催化角鲨烯环氧化，也可能替代下游的某个酶。这两种功能均未经实验验证；前者会降低甾醇合成对 O₂ 的依赖，而后者仍需要一种尚未识别的环氧酶。块状箭头表示基因。实线轮廓表示已观察到的特征，虚线轮廓表示推测或未检出的特征。(b) 在编码环化酶的近完整细菌基因组中，某一 U32 进化枝出现在 68 个缺乏已知环氧酶基因组中的 46 个，而在 996 个编码环氧酶的对照基因组中仅出现 33 个。共同祖先或许能解释这种富集。(c) 在含有该进化枝的基因组中，U32 基因位于环化酶基因 6 个基因范围内的比例，在缺乏已知环氧酶的基因组中为 38/46，而在对照基因组中仅为 4/33。

## 计算证据

### 证据 1：基因组检索显示，某一 U32 进化枝在编码氧化角鲨烯环化酶但缺乏已知角鲨烯环氧酶的细菌中显著富集。

在 68 个含有甾醇型（氧化角鲨烯）环化酶但缺乏已知环氧酶的近完整细菌基因组中，有 46 个编码了该 U32 进化枝的成员。相比之下，在 996 个同时含有环化酶和环氧酶的基因组中，该进化枝仅出现在其中 33 个。另一项独立检索在 86 个编码环化酶但缺乏已知环氧酶的基因组中发现了 49 个含有该进化枝的基因组（巧合的是，这两个数字与下文较新基因组中的数量相同，但二者并无重叠基因组）。这种富集现象在 GTDB r232 之后发布的基因组中再次重现：在 86 个编码环化酶但缺乏已知环氧酶的近完整基因组中，该进化枝出现在 49 个基因组中（分布在 25 个属，其中 19 个为新发现的属），而在 1,233 个含有已知环氧酶的基因组中仅出现在 16 个（图 2）。含有该进化枝但缺乏已知环氧酶的基因组（仅含 U32 基因组，U32-only genomes）属于黏球菌门（Myxococcota）、螺旋体门（Spirochaetota）及其他少数几个门。两种简单的解释或许能说明环氧酶缺失的原因，但数据均不支持这两种假设。首先，环氧酶基因可能在组装过程中被遗漏，因为所有仅含 U32 的基因组均来自宏基因组。然而，来自这些物种中 11 个物种的另外 33 个基因组同样缺乏该基因，而在保留该基因的物种中，所有 7 个基因组均成功检出了该基因。其次，这些环化酶可能直接作用于角鲨烯，从而无需环氧酶。但其他甾醇型环化酶在酶活测定中并不接受角鲨烯作为底物 <sup>[[9]](#ref-9)</sup>，而且在来自更大范围仅含 U32 基因组的 66 个环化酶中，此类酶的四个活性位点残基保守性高达 95–100%。这 66 个环化酶是根据与甾醇环化酶的序列相似性识别的，而仅凭其位于 U32 基因附近的位置所筛选出的 91 个环化酶中，也有 90 个属于氧化角鲨烯型。因此，这些细菌似乎拥有一种利用氧化角鲨烯的酶，却没有已知的合成氧化角鲨烯的酶。该 U32 蛋白可能是缺失的酶，或者同样可能接管了下游某个需 O₂ 的步骤，同时由一种尚未识别的环氧酶合成氧化角鲨烯（图 1a）。

![四条横向柱状图对比了编码环化酶的细菌：在含有角鲨烯环氧酶的早期和较新基因组中，该 U32 进化枝仅分别占 3% 和 1%；而在缺乏已知环氧酶的基因组中，占比则分别高达 68% 和 57%。](figures/ev-cooccurrence-chart.svg)

U32 家族蛋白的一个进化枝在编码氧化角鲨烯环化酶但缺乏已知角鲨烯环氧酶的细菌中显著富集。对照细菌（上）同时编码该环化酶和为其提供底物的环氧酶。虚线标记未检出的酶与反应步骤。柱状图表示编码该进化枝成员的近完整基因组所占百分比。在对照组中，该进化枝在早期基因组（GTDB r232）中占 3.3%，在较新基因组（此后发布）中占 1.3%。在缺乏已知环氧酶的细菌中（下），该进化枝在早期基因组中占 67.6%，在较新基因组中占 57.0%。共同祖先或许能解释这一富集现象。

> **局限性与注意事项（Limitations）**：共同祖先或许能解释该 U32 进化枝在缺乏已知环氧酶的细菌中的富集现象。一项预先设定的检验发现，在表观上编码环化酶但缺乏环氧酶和血红素-铜氧化酶的属中，该进化枝仅存在于其中的 58%，低于否决该猜想的 65% 阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组；Pfam-A；Swiss-Prot
- **输入（Inputs）**：来自基因组分类数据库（GTDB r232）的细菌基因组，完整度至少达 90% 即计为近完整基因组。六门检索覆盖了来自黏球菌门（Myxococcota）、Myxococcota_A、Myxococcota_C、螺旋体门（Spirochaetota）、UBP6 和纤维杆菌门（Fibrobacterota）的 2,836 个近完整基因组，其中 339 个含有该环化酶。另一项独立检索覆盖了 199,214 个基因组，其中包括 1,103 个含有该环化酶的近完整基因组。较新的基因组指 NCBI 于 2025 年 9 月至 2026 年 12 月期间发布的约 519,000 个细菌基因组，其中约 250,000 个为近完整基因组，且其中 1,319 个含有该环化酶。95 个仅含 U32 的基因组集合由来自 GTDB r232 的 46 个基因组和 49 个较新基因组组成。Pfam-A 和 Swiss-Prot 提供了参考谱图和序列。
- **方法（Method）**：在六门检索中，环化酶必须包含 DCTAE 基序，且与氧化角鲨烯环化酶的相似性高于与角鲨烯-藿烯环化酶的相似性；环氧酶在 Pfam SE 谱图上的得分必须至少为 30 bits。在全基因组检索中，进化枝成员在自定义谱图上的得分必须至少为 500 bits。在较新基因组中，“近完整”定义为至少含有 25 个核糖体标记中的 23 个，且进化枝成员在单序列谱图上的得分必须至少为 450 bits。在 86 个缺乏已知环氧酶的基因组中，携带该进化枝的基因组得分至少为 463 bits，其余基因组最高为 62 bits。环氧酶的缺失在全蛋白质组、六框翻译以及同一物种的其他基因组中均进行了核查。谱系数量依据物种树进行统计。四个活性位点残基分别对应于人羊毛甾醇合酶的 H232、D455、C456 和 C533。较宽松环化酶定义的拒绝阈值系预先设定，而得到 46/68 这一结果的更严格定义则属于事后选定。
- **输出（Outputs）**：每个编码环化酶的基因组中该 U32 进化枝和角鲨烯环氧酶的存在情况。在六门检索中，43 个基因组（来自四个门）仅含该进化枝，267 个仅含该环氧酶，25 个两者兼有，4 个两者皆无。

</details>

### 证据 2：基因邻域分析显示，当已知环氧酶缺失时，U32 基因通常位于环化酶基因附近。

在同时含有 U32 和氧化角鲨烯环化酶基因但缺乏已知角鲨烯环氧酶的 46 个近完整细菌基因组（仅含 U32 基因组）中，有 38 个基因组的 U32 基因位于环化酶基因的 6 个基因范围内。相比之下，在同样含有环氧酶的 33 个基因组中，这两个基因相距如此之近的仅占 4 个（图 1c、图 3）。在一条闭合染色体上，U32 基因与环化酶基因组成一个紧凑的基因簇，紧随在角鲨烯合成基因之后。U32 基因的第二个常见邻居是一个同时编码分支酸变位酶和 DAHP 合酶的基因。在另一项覆盖全部基因组的检索中，在 121 个 U32 基因位点中，有 76 个位点在 U32 基因的 2 个基因范围内编码了这两种酶之一或两者兼有。相比之下，它们几乎从未如此靠近环氧酶基因编码（1,374 个位点中仅 1 个）。这种与 U32 基因的关联提示了氧化角鲨烯中氧原子的可能来源。分支酸变位酶生成预苯酸，而预苯酸在一种不依赖 O₂ 的泛醌羟化反应中提供氧原子 <sup>[[10]](#ref-10)</sup>，该反应需要另外两个 U32 蛋白 <sup>[[11]](#ref-11)</sup>。预苯酸同样参与一种涉及第三个 U32 蛋白的 tRNA 羟化反应 <sup>[[12]](#ref-12)</sup>。因此，同一代谢物也可能为角鲨烯环氧化提供氧原子。

![分两行展示，每行各含一张基因图谱与一根柱状图：在 46 个缺乏已知环氧酶的细菌基因组中，有 83% 的 U32 与环化酶基因相距很近；而在 33 个含有环氧酶的基因组中，这一比例仅为 12%。](figures/ev-neighbourhood-chart.svg)

在缺乏已知角鲨烯环氧酶的细菌中，U32 基因通常位于氧化角鲨烯环化酶基因附近。同时携带这两个基因的近完整基因组被分为含有环氧酶组（对照，上）和无已知环氧酶组（下）。基因图谱（左）以示例顺序展示了各组的常见基因排列，虚线轮廓标记未检出的基因。柱状图（右）显示，U32 基因位于环化酶基因 6 个基因范围内的比例，在 33 个对照基因组中为 4 个（12%），而在 46 个缺乏已知环氧酶的基因组中为 38 个（83%）。

> **局限性与注意事项（Limitations）**：基因连锁并不能确定 U32 蛋白所催化的具体反应。在编码环化酶的基因组中，分支酸变位酶或 DAHP 合酶基因紧邻 U32 出现的频率，在缺乏环氧酶的基因组中并不高于含有环氧酶的基因组，这使 U32 更多地与预苯酸而非环氧化反应关联在一起。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组；闭合细菌染色体
- **输入（Inputs）**：含有该环化酶及该 U32 进化枝的近完整细菌基因组（GTDB r232）。在六门检索中，此类基因组中有 43 个仅含 U32，25 个同时含有环氧酶。另一项覆盖全部基因组的独立检索涵盖了 121 个 U32 进化枝位点（每个基因组取一个，不限完整度；其中 69 个位于缺乏已知环氧酶的编码环化酶基因组中，且其中 1 个未进行邻域评分；另有 45 个位于含有已知环氧酶的编码环化酶基因组中）以及 1,374 个角鲨烯环氧酶位点。该闭合染色体为 OY782497.1（5.18 Mb），来自基因组 GCA_963677705.1（污染度 0.03%）。
- **方法（Method）**：使用自定义程序沿同一重叠群（contig）以相隔的基因数量衡量基因距离。在较新基因组中，若 U32 基因与环化酶基因相距在 8 kb 以内，则计为连锁。在每个 U32 进化枝基因和每个角鲨烯环氧酶基因附近检索了分支酸变位酶和 DAHP 合酶基因。基因邻域计数属于探索性分析。
- **输出（Outputs）**：每个位点的基因排列顺序，以及各组基因组中 U32 基因位于环化酶基因 6 个基因范围内的比例。

</details>

### 证据 3：基因库清单显示，含有该 U32 进化枝但缺乏已知环氧酶的细菌所编码的需 O₂ 酶家族也相对较少。

为评估这些细菌是否为厌氧菌，研究者在六个门的编码环化酶基因组中检索了 31 个需 O₂ 酶家族。含有角鲨烯环氧酶但不含该 U32 进化枝的基因组，编码这些家族的数量中位数为 16 个（图 4）。在同时含有两者的基因组中，中位数降至 9 个；而在含有该进化枝但缺乏已知环氧酶的基因组（仅含 U32 基因组）中，则进一步降至 5 个。这种差异也延伸到了甾醇通路本身——在环状结构形成后，去甲基化酶 CYP51 和 SdmA 会利用 O₂。另一项针对全部门中编码环化酶细菌的独立检索，在 49 个仅含 U32 的基因组中均未发现这两种去甲基化酶中的任何一种。相比之下，在 983 个仅含环氧酶的基因组中，每种去甲基化酶都在超过半数的基因组中出现；而在 37 个既不含环氧酶也不含该进化枝的基因组中，也有 9 个检出了去甲基化酶。因此，在仅含 U32 的基因组中，环氧酶的缺失属于需 O₂ 酶普遍匮乏的一部分。

![柱状图显示，在 31 个需 O₂ 酶家族中，各组细菌编码家族数的中位数从仅含环氧酶细菌的 16 个降至同时含有环氧酶与 U32 细菌的 9 个，并进一步降至仅含 U32 细菌的 5 个；每行附带的单元格标记了检出的相应基因。](figures/ev-oxygen-chart.svg)

编码该预测铁硫蛋白 U32 进化枝但缺乏已知角鲨烯环氧酶的细菌（仅含 U32）所拥有的需 O₂ 酶家族相对较少，尽管它们未必都是厌氧菌。示意图展示了界定各组的基因，虚线轮廓标记未检出的基因。柱状图显示，在检索的 31 个家族中，每个基因组编码家族数的中位数分别为：含有环氧酶而不含该进化枝（仅含环氧酶）为 16 个，两者兼有为 9 个，仅含 U32 为 5 个。该检索覆盖了所检索六个门中五个门的 339 个基因组，且所有这些基因组均编码甾醇合成的成环酶——氧化角鲨烯环化酶。

> **局限性与注意事项（Limitations）**：基因库清单并不能证明生物可在无 O₂ 条件下生存，因为厌氧菌和微需氧菌对照组的计数结果存在重叠。此外，仍有可能存在被遗漏的需 O₂ 环氧酶，因为在盲法对照中，针对此类酶的检索也常常漏检已知的环氧酶。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组
- **输入（Inputs）**：来自六个门的 339 个编码环化酶的基因组（GTDB r232），其中包括 GCA_036504155 和 GCA_036504295——这是两个同时携带血红素-铜氧化酶、HemF 和去饱和酶基因的仅含 U32 基因组。每个对照组由来自单个分类科的 30 个基因组组成，分别代表专性厌氧菌（毛螺菌科 Lachnospiraceae、甲烷杆菌科 Methanobacteriaceae 或互营杆菌科 Syntrophobacteraceae）、微需氧菌（弯曲菌科 Campylobacteraceae 或硫单胞菌科 Sulfurimonadaceae）或需氧菌（黏球菌科 Myxococcaceae）。此外，在来自全部细菌的 1,103 个近完整编码环化酶基因组中单独统计了去甲基化酶。
- **方法（Method）**：这 31 个 Pfam 家族、其判定标准以及属水平的 80% 阈值均预先设定。若厌氧菌与微需氧菌对照组出现重叠，则厌氧菌检验视为无判别信息。血红素-铜氧化酶（COX1，至少 250 bits）的得分截断值为事后选定。得出 9/15 个属这一结果的检验未纳入细胞色素 <i>bd</i>，且覆盖了全细菌某次检索中发现的 48 个仅含 U32 基因组中的 21 个。AltSQE 及未知需 O₂ 环氧酶则在单独的检索中搜寻。
- **输出（Outputs）**：每个基因组中需 O₂ 酶家族的数量、各组的中位数，以及每个基因组中呼吸氧化酶和甾醇去甲基化酶的存在情况。

</details>

### 证据 4：对基因家族的盲法排序显示，环氧酶的缺失与该 U32 进化枝及一个邻近的 DAHP 合酶关联程度相当。

为检验这种关联是否特异于该 U32 进化枝，研究者将来自六个门的 6,657 个基因家族作为“编码氧化角鲨烯环化酶但缺乏已知角鲨烯环氧酶”这一基因组特征的标志物进行了排序。每个基因家族均获得一个 F1 分数——当该家族出现在绝大多数此类目标基因组中且很少出现在其他基因组（无论是否含有环化酶）中时，其 F1 分数较高。在各属等权重加权的情况下，原预期该 U32 进化枝会位居第一，但结果名列第二，得分为 0.662（图 5）。排名第一的家族得分为 0.673，是一种通常编码于环化酶附近的 DAHP 合酶。然而，在属水平上进行自助抽样（bootstrapping）未能区分二者的先后顺序，而按基因组而非按属加权则使该 U32 进化枝位居第一。因此，该排序结果尚无定论，既不支持也不反驳该猜想。

![上方基因图谱显示无已知环氧酶、且 U32 与 DAHP 合酶均位于环化酶附近；下方五条排序柱状图显示 DAHP 合酶以 0.673 的得分微弱领先于 U32 的 0.662，而环化酶邻域之外表现最好的基因家族得分为 0.536。](figures/ev-ranking-chart.svg)

编码氧化角鲨烯环化酶但缺乏已知角鲨烯环氧酶的基因组，在相当程度上同时被该 U32 进化枝和一种 DAHP 合酶所标记。上图以示例位置展示了这两个通常位于环化酶附近的基因。下图按属加权 F1 分数对基因家族进行排序，该分数在主要见于此类目标基因组而罕见于其他基因组的家族中较高。DAHP 合酶得分为 0.673，该 U32 进化枝为 0.662，紧随其后的两个家族分别为 0.636 和 0.615。作为参照的环化酶十基因邻域以外表现最佳的家族得分为 0.536。在属水平上的自助抽样未能明确区分前两名的排序。

> **局限性与注意事项（Limitations）**：任何与 U32 基因共同遗传的基因，也同样可能标记缺乏环氧酶的基因组。当仅在编码环化酶的基因组之间进行比较时，该 U32 进化枝的排名跌至第 43 位，排在首位的是厌氧菌的典型基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组
- **输入（Inputs）**：该排序涵盖来自六个门的 1,242 个基因组（GTDB r232），包括所有含有该环化酶的基因组以及每个不含该环化酶的属各取 1 个基因组。6,657 个基因家族（每个家族取三个代表序列）提取自 47 个含有环化酶但缺乏已知环氧酶的基因组（目标组）以及 60 个含有环氧酶但不含该进化枝的基因组。
- **方法（Method）**：蛋白按 30% 序列一致性聚类，并使用 DIAMOND 进行检索（每次查询最多返回 25 个命中），为每个家族选取使其属加权 F1 最大化的比特分数（bit-score）阈值。按预先设定，支持该猜想需满足：在除环化酶以外的家族中排名第一、F1 至少为 0.5，且领先十基因邻域之外家族至少 0.15。反驳该猜想则需满足：排名低于第 20 位、F1 低于 0.3，或存在同等或更优的家族能同时覆盖含与不含该进化枝的目标基因组。作为阳性对照，在排除环化酶本身的前提下，将角鲨烯环氧酶作为不含该进化枝的编码环化酶基因组的标志物进行排序。其他加权方式与子集分析均属探索性分析。
- **输出（Outputs）**：每个基因家族的 F1 分数与排名，以及该 U32 进化枝与排名第一的 DAHP 合酶家族之间 F1 差值的自助抽样（bootstrap）区间。

</details>

## 潜在后续研究方向

<i>如果部分细菌的 U32 蛋白取代了角鲨烯环氧酶或下游需 O₂ 的甾醇合成酶……</i>

1. **厌氧细菌是否曾在中元古代海洋中合成最简单的甾醇——原甾醇（protosterols）？** 化石甾醇被用来示踪氧气与早期真核生物，因此厌氧菌能够合成哪些甾醇至关重要。拥有这类 U32 蛋白但缺乏已知环氧酶的细菌似乎缺失两种需 O₂ 的甾醇去甲基化酶，这可能与 <i>Gemmata obscuriglobus</i> 相似，后者的通路止步于羊毛甾醇及其一种异构体 <sup>[[13]](#ref-13)</sup>，二者均属于原甾醇。如果 U32 替代了环氧酶，这样一条较短的合成路径便可能在 16.4 亿年前海洋的缺氧深水中运转 <sup>[[14]](#ref-14)</sup>。该通路的起源年代及其现生细菌产物或许能揭示，是否只有去甲基化甾醇才能可靠地记录氧气的存在。
2. **在保留角鲨烯环氧酶的细菌中，该 U32 蛋白是否是氧气下降时诱导表达的备用系统？** 同时拥有两条甾醇合成路径的细菌，或许能揭示一条代谢通路是如何摆脱对氧气依赖的。<i>Escherichia coli</i> 同时通过依赖 O₂ 的途径和依赖 U32 的途径对 tRNA 进行羟化 <sup>[[12]](#ref-12)</sup>，而且其不依赖 O₂ 的泛醌合成途径受氧气感受器调控 <sup>[[15]](#ref-15)</sup>。同时编码环氧酶和候选 U32 蛋白的基因组很少将后者编码在甾醇环化酶附近，但通常比仅含环氧酶的基因组编码更少的需 O₂ 酶家族，这暗示其栖息于低氧生境。若该基因受低氧诱导，可能意味着 U32 途径最初作为备用途径演化而来，随后才取代了其需 O₂ 的对应途径。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Raymond & Blankenship 2004, Geobiology. “Biosynthetic pathways, gene replacement and the antiquity of life.” Identified convergent cases where O2-requiring biosynthetic reactions have oxygen-independent enzymatic counterparts, cautioning that Archean biomarkers need not imply an aerobic biochemistry. [Link](https://doi.org/10.1111/j.1472-4677.2004.00037.x)
2. <a id="ref-2"></a>Kopp et al. 2005, Proceedings of the National Academy of Sciences. “The Paleoproterozoic snowball Earth: A climate disaster triggered by the evolution of oxygenic photosynthesis.” Questioned biomarker evidence for oxygenic photosynthesis before 2.8 Ga, arguing that the four O2-dependent steps of cholesterol synthesis, squalene epoxidation among them, could feasibly occur without O2. [Link](https://doi.org/10.1073/pnas.0504878102)
3. <a id="ref-3"></a>Summons et al. 2006, Philosophical Transactions of the Royal Society B. “Steroids, triterpenoids and molecular oxygen.” Reviewed the oxygen requirement of sterol biosynthesis, noting eleven O2 molecules per cholesterol, and concluded that an ancestral anaerobic pathway was highly unlikely. [Link](https://doi.org/10.1098/rstb.2006.1837)
4. <a id="ref-4"></a>Fischer & Pearson 2007, Geobiology. “Hypotheses for the origin and early evolution of triterpenoid cyclases.” Phylogenetic-biochemical analysis treated 2,3-oxidosqualene as the aerobic substrate and argued its adoption was independent of the CCC-to-CBC fold transition in triterpenoid cyclases. [Link](https://doi.org/10.1111/j.1472-4669.2007.00096.x)
5. <a id="ref-5"></a>Gold et al. 2017, Nature. “Paleoproterozoic sterol biosynthesis and the rise of oxygen.” Molecular clocks placed the divergence of bacterial and eukaryotic sterol biosynthesis genes near 2.31 Gyr ago, tying oxygen-intensive sterol synthesis to the Great Oxidation Event. [Link](https://doi.org/10.1038/nature21412)
6. <a id="ref-6"></a>Wei et al. 2016, Frontiers in Microbiology. “Sterol Synthesis in Diverse Bacteria.” Oxidosqualene cyclase homologs occurred in 34 bacterial genomes, none from anaerobes, which was taken as strong evidence that bacterial sterol synthesis is aerobic; epoxidase homologs were listed only for surveyed strains. [Link](https://doi.org/10.3389/fmicb.2016.00990)
7. <a id="ref-7"></a>Hoshino & Gaucher 2021, Proceedings of the National Academy of Sciences. “Evolution of bacterial steroid biosynthesis and its impact on eukaryogenesis.” Ancestral reconstruction and phylogenetics of steroid biosynthesis genes inferred mostly bacterial, myxobacterial origins for eukaryotic steroid synthesis, with resurrected enzymes showing oxygen was required. [Link](https://doi.org/10.1073/pnas.2101276118)
8. <a id="ref-8"></a>Santana-Molina et al. 2020, Molecular Biology and Evolution. “Origin and Evolution of Polycyclic Triterpene Synthesis.” A survey that showed, in a figure, bacterial cyclase genomes lacking squalene epoxidase. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7306690/)
9. <a id="ref-9"></a>McShea et al. 2024, bioRxiv. “The evolutionary history and modern diversity of triterpenoid cyclases.” [Link](https://doi.org/10.1101/2024.10.28.620730)
10. <a id="ref-10"></a>Kazemzadeh Ferizhendi et al. 2024, Proceedings of the National Academy of Sciences. “An organic O donor for biological hydroxylation reactions.” Genetics and ¹⁸O labeling identified prephenate as the oxygen donor in O₂-independent ubiquinone biosynthesis in *E. coli*, a chemistry proposed to be shared by U32 proteins. [Link](https://doi.org/10.1073/pnas.2321242121)
11. <a id="ref-11"></a>Pelosi et al. 2019, mBio. “Ubiquinone Biosynthesis over the Entire O2 Range: Characterization of a Conserved O2-Independent Pathway.” *E. coli* U32-family UbiU and UbiV, each binding a [4Fe-4S] cluster, were required for O2-independent C6-hydroxylation in anaerobic ubiquinone biosynthesis. [Link](https://doi.org/10.1128/mbio.01319-19)
12. <a id="ref-12"></a>Sakai et al. 2019, Nature Communications. “Dual pathways of tRNA hydroxylation ensure efficient translation by expanding decoding capability.” Peptidase U32 protein TrhP (YegQ), and *B. subtilis* paralogs TrhP1/TrhP2, contributed to ho5U34 tRNA hydroxylation, shown to be prephenate-dependent in *E. coli*, though direct catalysis remained unshown. [Link](https://doi.org/10.1038/s41467-019-10750-8)
13. <a id="ref-13"></a>Pearson et al. 2003, Proceedings of the National Academy of Sciences. “Phylogenetic and biochemical evidence for sterol synthesis in the bacterium Gemmata obscuriglobus.” The bacterium *Gemmata obscuriglobus* made lanosterol and its isomer parkeol as its major sterols and did not modify them further. [Link](https://doi.org/10.1073/pnas.2536559100)
14. <a id="ref-14"></a>Brocks et al. 2005, Nature. “Biomarker evidence for green and purple sulphur bacteria in a stratified Palaeoproterozoic sea.” Molecular fossils from a 1.64-billion-year-old marine basin in Australia indicated purple sulfur bacteria and anoxic, sulfidic deep waters hostile to eukaryotic algae. [Link](https://doi.org/10.1038/nature04068)
15. <a id="ref-15"></a>Arias-Cartin et al. 2023, mBio. “Role of the Escherichia coli ubiquinone-synthesizing UbiUVT pathway in adaptation to changing respiratory conditions.” The *Escherichia coli* genes for O₂-independent ubiquinone synthesis, *ubiT*, *ubiU*, and *ubiV*, formed two operons controlled by the O₂-sensing regulator Fnr. [Link](https://doi.org/10.1128/mbio.03298-22)

## 公开数据来源与 Accession

### GTDB release 232

来自六个细菌门的完整度 ≥90% 的基因组：共 2,836 个基因组，其中 339 个含有氧化角鲨烯环化酶

### 闭合细菌染色体

完整基因组，其中分支酸变位酶–DAHP 合酶、U32 及环化酶基因紧邻排列

**公开 Accession**：[`GCA_963677705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963677705.1/) · [`OY782497.1`](https://www.ncbi.nlm.nih.gov/nuccore/OY782497.1)

### 含氧化酶的仅含 U32 基因组

两个带有该 U32 进化枝的环化酶基因组，同时携带血红素-铜氧化酶、HemF 及去饱和酶基因

**公开 Accession**：[`GCA_036504155`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036504155/) · [`GCA_036504295`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036504295/)

### Pfam 蛋白家族

用于检索角鲨烯环氧酶及竞争性基因家族的谱图数据库

## 相关猜想推荐

- **[#139 — 仅在动物中描述过的 EGF 重复序列木糖延伸型 O-葡萄糖基化可能也存在于酸杆菌中](../../07-cellular-complexity/c139/README.zh.md)** ([English](../../07-cellular-complexity/c139/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#32 — 大肠杆菌（<i>Escherichia coli</i>）的第二种 β-半乳糖苷酶 Ebg 的天然底物可能是源自胶原蛋白的半乳糖基羟赖氨酸](../../07-cellular-complexity/c032/README.zh.md)** ([English](../../07-cellular-complexity/c032/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#163 — 将亚精胺连接至小肽的细菌连接酶也可能修饰相邻基因编码的蛋白质](../../07-cellular-complexity/c163/README.zh.md)** ([English](../../07-cellular-complexity/c163/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#280 — 部分细菌或利用噬菌体 PurZ 同源物合成 2-氨基腺嘌呤核苷酸以抵御噬菌体](../../01-genetic-codes/c280/README.zh.md)** ([English](../../01-genetic-codes/c280/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 29.5 KB | `d73bb3d37204e2c6…` |
| [`figures/ev-cooccurrence-chart.svg`](./figures/ev-cooccurrence-chart.svg) | 证据/实验配图 | 15.1 KB | `4e4c7097eecffb90…` |
| [`figures/ev-neighbourhood-chart.svg`](./figures/ev-neighbourhood-chart.svg) | 证据/实验配图 | 15.7 KB | `1d8449de819c905e…` |
| [`figures/ev-oxygen-chart.svg`](./figures/ev-oxygen-chart.svg) | 证据/实验配图 | 16.3 KB | `d309f4f6d59d118b…` |
| [`figures/ev-ranking-chart.svg`](./figures/ev-ranking-chart.svg) | 证据/实验配图 | 16.6 KB | `7571c5bd3cfddbba…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.8 KB | `764289ff5b497838…` |

</details>

## 学术引用格式

Claude (2026). *Some bacteria may use a U32 protein to bypass an O₂-requiring step of sterol synthesis* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/275

```bibtex
@misc{cc_275_2026,
  author = {Claude},
  title = {{Some bacteria may use a U32 protein to bypass an O₂-requiring step of sterol synthesis}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/275}
}
```
