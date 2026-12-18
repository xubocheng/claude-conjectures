[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/181)

# 猜想 #181：一种纤毛虫可能利用 N 端靶向序列将一种好氧细菌改造成了细胞器

<sub>英文原题：A ciliate may have turned an aerobic bacterium into an organelle using an N-terminal targeting sequence</sub>

> **纤毛虫中的候选细胞器** — 一段 N 端序列标记了该纤毛虫数百个预测蛋白，其中包括该细菌所缺失的一种 DNA 连接酶和七种 tRNA 合成酶。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#181`（`c181`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 原生生物与藻类 (Protists and algae) |
| **研究主题** | 基因进化, 细胞器与共生, 蛋白质结构 |
| **数据模态** | 微生物, 进化, 蛋白质, 基因组, DNA 测序读段, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（15 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Gene gain and loss · Symbiosis · Protein targeting · tRNA · Ciliates · Microbial symbiosis · Evolutionary cell biology · Endosymbiosis · tRNA synthetases · Black Sea ciliate, wall-less aerobic bacterium</sub>

## 成立意义

线粒体和质体起源于细菌，这些细菌通过输入带有专用靶向序列标记的宿主蛋白而演化为细胞器。在较近期的细菌内共生体中，已知某些蓝细菌能够接收以这种方式标记的蛋白。如果这一猜想成立，一种海洋纤毛虫就会利用此类序列，将数百种蛋白输送至一种来自另一门的好氧细菌体内，以替代该细菌已丢失的酶。由此，一个本身已拥有线粒体的细胞便可能再获得另一种好氧细胞器。

## 摘要

纤毛虫<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>及其他真核生物的细菌内共生体会丢失其基因组的很大一部分，而其中一些内共生体能够从宿主接收蛋白<sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。此前已有假说提出，宿主蛋白可替代内共生体丢失的酶<sup>[[2]](#ref-2),[[7]](#ref-7)</sup>，包括氨酰-tRNA 合成酶<sup>[[8]](#ref-8),[[9]](#ref-9)</sup>和 DNA 连接酶<sup>[[10]](#ref-10)</sup>。如今，一份黑海宏基因组揭示了一种缺失 DNA 连接酶和八种 tRNA 合成酶的好氧细菌。同一份样本中还存在一种纤毛虫，其约 570 个基因编码同一段共有的 N 端序列，称为“标签”（tag）。该标签标记了纤毛虫中上述连接酶以及八种缺失合成酶中七种的对应拷贝；相比之下，在所有能够检查 N 端的位点中，该细菌仍保留的那些合成酶对应的纤毛虫拷贝均不带此标签。更广泛的海洋调查显示，在存在该标签的样本中检测到该细菌的频率远高于无标签样本，且宏转录组表明带标签的基因发生了转录。因此，该纤毛虫可能已将这种细菌改造为一种细胞器，并利用该标签作为靶向序列来提供其缺失的酶（图 1a）。

## 概览主图

![在海洋纤毛虫细胞内，一条靶向序列将蛋白带入线粒体，而虚线箭头将带标签的 DNA 连接酶和 tRNA 合成酶指向缺乏这些酶的细菌体内对应的空缺位置；柱状图分别展示：该细菌缺失的 8 种合成酶中有 7 种找到了带标签的纤毛虫拷贝，而保留的 12 种中为 0 种；在含该标签的 95 个测序运行中有 56 个检测到该细菌，而在不含该标签的 1,052 个测序运行中仅有 32 个检测到。](figure.svg)

一种海洋纤毛虫可能为一种好氧细菌（可能是细胞器）提供其缺失的酶。(a) 约 570 个纤毛虫基因（包括编码 DNA 连接酶和七种 tRNA 合成酶的基因）编码一段共有的 N 端序列，即标签（橙色）。尽管目前尚未在纤毛虫体内直接观察到该细菌，该标签仍可能像靶向序列引导蛋白进入线粒体那样，引导蛋白输入该细菌（彩色箭头）。实线轮廓表示已观察到或已知的特征，虚线轮廓表示推测或缺失的特征。(b) 在该细菌缺失的 8 种 tRNA 合成酶中，有 7 种找到了带标签的纤毛虫拷贝，而在该细菌保留的 12 种合成酶中则均未发现（对照）；这 12 种合成酶中仅有 5 种的纤毛虫拷贝 N 端得以检查。(c) 在带有该标签（作为该纤毛虫的标志）的 95 个海洋 DNA 测序运行中，有 56 个检测到了该细菌；而在不含该标签的 1,052 个测序运行（对照）中，仅有 32 个检测到该细菌。

## 计算证据

### 证据 1：黑海宏基因组揭示了一种好氧细菌，其近乎完整的基因组组装缺失 DNA 连接酶和八种 tRNA 合成酶。

宏基因组组装重建了一种未命名、无细胞壁细菌（疣微菌门 Verrucomicrobiota，丰佑菌目 Opitutales）的基因组，并利用原始测序读段（raw reads）将其重叠群（contigs）连接为一个约 394 kb 的环状基因组。这一小型基因组编码一条好氧呼吸链，但在 20 种 tRNA 合成酶中仅编码其中 12 种（图 2a），尽管它仍保留编码供其中 6 种缺失合成酶所氨酰化的 tRNA 的基因。为检验这 6 种酶及 DNA 连接酶的基因是否只是在组装过程中被遗漏，研究者在宏基因组的其余部分中搜寻了这全部 7 个基因。结果无论是在未分箱的重叠群（unbinned contigs）中，还是在对原始读段的扫描中，均未发现这些基因；而该扫描确实检出了 12 种保留合成酶中的 9 种（图 2b）。另一项独立检索通过分类来自保留基因的测试序列进行了校准：若这 7 个基因原本存在，该方法本应检出其中绝大多数，但实际检出数为零（图 2b）。因此，用基因丢失来解释这些酶的缺失，比用组装不完整来解释更为合理。

![一种黑海细菌约 394 kb 的基因组组装缺失 DNA 连接酶及 20 种 tRNA 合成酶中的 8 种；成对柱状图显示两次检索对 7 个缺失基因的检出数均为 0，而原始读段扫描检出了 12 种保留合成酶中的 9 种，校准检索的预期检出数为 6.8 个。](figures/ev-genome-chart.svg)

基因丢失比组装不完整更能解释这种黑海细菌缺失的酶。(a) 这份近乎完整的基因组组装缺失 DNA 连接酶及 20 种 tRNA 合成酶中的 8 种。(b) 两次宏基因组检索搜寻该连接酶和 6 种缺失合成酶的基因，结果均未发现。原始读段扫描（上）检出了组装中保留的 12 种合成酶中的 9 种（75%），后者作为阳性对照。在校准检索（下）中，对来自保留基因的测试序列进行分类的结果预测，若这 7 个基因存在，其中应有 6.8 个（97%）可被检出。

> **局限性与注意事项（Limitations）**：基因丢失并不能直接证明酶的输入，因为该细菌也可能改为直接输入已结合氨基酸的 tRNA（charged tRNAs）<sup>[[11]](#ref-11)</sup>。原始读段扫描也漏掉了一部分该细菌实际保留的合成酶，因此支持基因丢失的证据主要依赖于基因组组装结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：黑海宏基因组；参考细菌基因组
- **输入（Inputs）**：该细菌唯一已知的基因组（7 条重叠群，12.6 倍读段覆盖度），以及来自黑海水体的未分箱重叠群和 5.7 亿条原始测序读段。
- **方法（Method）**：利用原始读段将重叠群连接为环状图谱，并在组装结果中检索 tRNA 合成酶和 DNA 连接酶基因。以同源蛋白作为查询序列，使用自定义程序在原始读段中扫描 DNA 连接酶、6 种缺失的合成酶（AspRS、GlyRS、LeuRS、PheRS、ThrRS 和 TyrRS）以及 12 种保留的合成酶。在另一项独立检索中，预期检出基因数（7 个基因中的 6.8 个）是根据源于保留基因的测试蛋白通过最终分类步骤的比例计算得出的（这些测试序列并未实际添加到宏基因组中）。在北极站位（测序运行 SRR24079692 和 SRR24078311），研究者在一条读段比对到该细菌基因组的双端读段对（read pairs）中搜寻与之相邻的基因，并将依次从参考序列中移除的保留基因作为对照。
- **输出（Outputs）**：缺失与保留的基因列表，以及所搜寻 7 个基因的预期检出数与实际观测检出数。

</details>

### 证据 2：在同一份宏基因组中，一种纤毛虫编码该缺失连接酶及七种缺失合成酶的拷贝，且每种均带有同一段共有的 N 端标签。

一种未培养的黑海纤毛虫（叶咽纲 Phyllopharyngea）中约有 570 个基因编码同一段 N 端序列，而五种近缘纤毛虫均缺乏该序列。这段称为标签（tag）的序列长度超过 100 个氨基酸残基，包含一个预测的信号肽及其后一段带正电荷的区域。该标签标记了 DNA 连接酶的拷贝，以及共存细菌所缺失的 8 种 tRNA 合成酶中的 7 种；而在该细菌保留的 12 种合成酶中，均未发现带标签的拷贝（图 1b、3a）。即使将保留合成酶的范围限定为其中已获得纤毛虫拷贝 N 端序列的那 5 种，这一差异依然显著（<i>P</i> = 0.005）。第 8 种缺失的合成酶——谷氨酰胺酰-tRNA 合成酶（GlnRS）——的功能可由该细菌仍编码的三种蛋白（GluRS、GatA 和 GatB）绕过替代。在基因树中，所有带标签的连接酶和合成酶均与纤毛虫蛋白聚在一起，且其中至少四种是该纤毛虫同时还拥有无标签版本的额外拷贝。更广泛地看，在该细菌缺失的 239 个 Pfam 蛋白家族中，有 61 个找到了带标签的纤毛虫拷贝，而在该细菌保留的 160 个 Pfam 家族中仅有 15 个（图 3b）；这种偏向于细菌缺失功能的富集现象在第二组 Pfam 家族中也再次出现。综合这些结果，带标签的纤毛虫蛋白可能正为该细菌提供其所缺失的功能。

![成对基因展示表明，在该细菌缺失的 DNA 连接酶和 8 种 tRNA 合成酶中的 7 种上均发现了带标签的纤毛虫拷贝，而在其保留的 12 种合成酶的纤毛虫拷贝上均未发现标签；柱状图则显示该细菌缺失的 Pfam 家族中有 26% 具有带标签拷贝，而保留的家族中仅为 9%。](figures/ev-match-chart.svg)

一种纤毛虫编码其共存细菌所缺失的酶的拷贝，且这些拷贝均被一段共有的 N 端序列（标签）所标记。(a) 在 DNA 连接酶和 8 种缺失的 tRNA 合成酶中的 7 种（除谷氨酰胺酰-tRNA 合成酶外全部）上均发现了带标签的拷贝。在该细菌保留的 12 种合成酶（对照）上均未发现带标签拷贝，不过其中仅有 5 种获得了纤毛虫拷贝的 N 端。(b) 在该细菌缺失的 239 个 Pfam 蛋白家族中，有 61 个（26%）找到了带标签的纤毛虫拷贝；相比之下，在其保留的 160 个家族（对照）中仅有 15 个（9%）。

> **局限性与注意事项（Limitations）**：该标签也可能转而将蛋白引导至线粒体，因为带标签的蛋白富含典型的线粒体蛋白家族。有三种带标签的合成酶属于线粒体类型，并且与该纤毛虫推测线粒体基因组的 tRNA 相匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：黑海宏基因组；Pfam 蛋白家族；参考纤毛虫基因组
- **输入（Inputs）**：来自单次黑海航次水体宏基因组中一种类 <i>Pithites</i> 纤毛虫的基因；该细菌缺失与保留的酶，以及两组其缺失或保留的 Pfam 家族；用于比较的五种近缘纤毛虫和 38 个小型基因组。
- **方法（Method）**：使用谱隐马尔可夫模型（profile HMM）检测标签序列，并采用基于游仆虫（<i>Euplotes</i>）训练的分类器预测信号肽。利用原始测序读段确认标签与酶之间的连接区（tag–enzyme junctions），并在保留合成酶中搜索标签。根据共有的端粒重复序列及变异遗传密码（UAG 编码亮氨酸，该纲中三种未培养纤毛虫也被推断采用此密码<sup>[[12]](#ref-12)</sup>），将带标签和不带标签的基因归属到同一个纤毛虫谱系。研究者预先预测会存在连接酶及六种带标签合成酶（除 AsnRS 外的全部）的额外拷贝或带信号肽拷贝，但检索覆盖了三组基因集，因此该预测并非单一盲测。采用单侧 Fisher 精确检验比较缺失合成酶与保留合成酶；当 <i>p</i> < 0.01 时，判定某小型基因组与带标签家族相匹配。
- **输出（Outputs）**：DNA 连接酶及每种 tRNA 合成酶是否存在带标签拷贝，以及每组 Pfam 家族中缺失家族与保留家族具有带标签拷贝的比例。

</details>

### 证据 3：来自多个海域的 DNA 测序运行与标记基因调查表明，在存在该纤毛虫或其标签的样本中检测到该细菌的频率远高于无此特征的样本。

为检验该细菌是否与该纤毛虫相伴出现，研究者以 N 端标签作为纤毛虫的分子标志，在来自 13 项研究的已组装 DNA 测序运行中同时检索了这两种生物。在 95 个标签阳性的测序运行中，有 56 个检测到了该细菌，而在 1,052 个标签阴性的测序运行中仅有 32 个检测到该细菌（图 1c、4）。尽管标签阳性运行的测序深度更高，但在按研究项目与测序深度分层的两项分析中，这一关联依然存在：其中一项应用了更严格的判定规则，另一项则在几乎完全来自相同研究的原始读段中发现了较弱的关联。不依赖标签而直接检测纤毛虫的标记基因调查也呈现相同模式。在北美西海岸，在检出该纤毛虫的 53 个样本中有 17 个发现了该细菌，而在未检出该纤毛虫的 59 个样本中则无一检出（图 4）。同样，在瑞典近海，检出该细菌的全部 8 个样本中都发现了该纤毛虫，而在未检出该细菌的 203 个样本中仅有 5 个发现该纤毛虫（图 4），且丰度很低（这 8 个样本来自 2016 年的 6 天、3 个观测站位）。因此，这两种生物倾向于出现在同一水域。

![三组成对柱状图显示：在含纤毛虫标签的 DNA 测序运行中有 59% 检出该细菌，而不含标签的仅有 3%；在北美西海岸样本和瑞典样本中，含该纤毛虫的样本分别有 32% 和 62% 检出该细菌，而不含该纤毛虫的样本中检出率均为 0%。](figures/ev-cooccur-chart.svg)

该细菌与该纤毛虫倾向于共现于同一水域。在海洋 DNA 测序运行（左）中，在带有该标签（一种为该纤毛虫众多蛋白所共有的 N 端序列）的 95 个运行中有 56 个检测到该细菌，而在不含该标签的 1,052 个对照中仅有 32 个检测到。在标记基因调查中，北美西海岸 53 个纤毛虫阳性样本中有 17 个（中）、瑞典近海 13 个纤毛虫阳性样本中有 8 个（右）检测到了该细菌，而在各自对应的 59 个和 198 个不含该纤毛虫的对照样本中则均未检测到。

> **局限性与注意事项（Limitations）**：仅凭共现关系并不能证明该细菌生活在纤毛虫细胞内部。该纤毛虫的推测线粒体基因组与该细菌伴随出现的频率，并不高于一种对照纤毛虫的线粒体基因组（在 10 个细菌阳性样本中均各自出现 9 次）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 海洋 DNA 测序运行；瑞典监测标记基因读段；北美西海岸样本
- **输入（Inputs）**：来自 13 项研究的 1,147 个 SRA DNA 测序运行、其中大部分重叠的 687 个运行的原始读段，以及来自另一项研究（PRJDB19282）的 4 个标签阳性运行；来自 112 个配对样本（加利福尼亚北部至不列颠哥伦比亚省）及 211 个瑞典近海样本的标记基因读段。
- **方法（Method）**：使用自定义程序通过精确序列匹配对公开组装序列进行评分，低于预设检出阈值的痕量信号单独计数。原始读段分析采用不同的分子标记及探索性阈值。Mantel–Haenszel 比值比（odds ratios）按研究项目和测序深度分层计算，标记基因调查则以原始读段形式进行检索。利用基于八种蛋白的系统发育树，将该纤毛虫的推测线粒体基因组鉴定至纲级（叶咽纲 Phyllopharyngea）。更严格的检出规则以及核糖体 DNA 比较均属于探索性分析。
- **输出（Outputs）**：每个测序运行的检出判定（检出、痕量或未检出）、每个标记基因样本中的共同存在情况，以及每个站位上每拷贝纤毛虫染色体对应的细菌基因组数。

</details>

### 证据 4：来自黑尔戈兰浮游生物培养槽和蒙特雷湾的宏转录组进一步表明，该纤毛虫在同样存在该细菌的水体中转录带标签的基因。

研究者在 43 个水槽培养的黑尔戈兰（Helgoland）浮游生物样本的原始 RNA 读段中搜寻了该纤毛虫、其带标签的转录本以及该细菌。富含该纤毛虫的全部 10 个样本中均同时含有带标签的转录本和该细菌，而其余 33 个样本最多仅含痕量细菌。开放水域中同样存在带标签基因的转录，蒙特雷湾（Monterey Bay）中编码该标签的两条纤毛虫 mRNA 证实了这一点。这两种生物均出现在该海湾中，其中在 83 个样本的组装 RNA 中有 51 个检出了该纤毛虫，在 84 个样本的 16S 读段中有 25 个检出了该细菌。在北海（North Sea）RNA 中，表达水平最高的带标签基因被预测编码一种硒蛋白（selenoprotein）。与其所属目的大多数成员一样，该细菌缺少利用硒代半胱氨酸所需的基因，因此该标签再次标记了一种该细菌自身无法合成的蛋白。

> **局限性与注意事项（Limitations）**：转录的发生并不能证明带标签的蛋白最终抵达该细菌。在含有该细菌的北极样本中，仅 39% 检出了带标签转录本，低于预先设定的 60% 或更高的预期比例，不过在不含该细菌的样本中带标签转录本要罕见得多。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：黑尔戈兰浮游生物培养槽 RNA；蒙特雷湾 RNA 样本；北海 RNA 读段
- **输入（Inputs）**：来自 43 个黑尔戈兰浮游生物培养槽样本的原始 RNA 读段，以及来自北海和北极的 RNA 数据；来自蒙特雷湾 83 个样本的组装 RNA 重叠群（2021 年 4 月）和 84 个样本的原始 16S 读段；来自黑海宏基因组的带标签基因和该细菌基因组。
- **方法（Method）**：使用自定义程序将培养槽读段及蒙特雷湾重叠群与纤毛虫、标签及细菌序列进行匹配，并将富含该纤毛虫的培养槽样本与其余样本进行比较。北极样本 60% 的预期比例为预先设定。在北海 RNA 数据中按表达量对带标签基因进行排序。通过在某蛋白家族的 26 个带标签基因中预测出硒代半胱氨酸插入序列发夹结构（selenocysteine insertion hairpin），推断该蛋白为硒蛋白，并在该细菌基因组的 96% 区域中检索了用于利用硒代半胱氨酸的基因。
- **输出（Outputs）**：每个样本中该纤毛虫、该细菌和带标签转录本的存在情况，以及每个带标签基因的相对表达量。

</details>

## 潜在后续研究方向

<i>如果一种纤毛虫已将一种细菌改造成能够输入带标签宿主蛋白的细胞器……</i>

1. **纤毛虫的程序性基因组重排是否将同一段靶向序列扩散到了数百个基因中？** 数百种互不相关的蛋白如何获得相同的投递地址，是细胞器起源中的一个基本谜题。许多纤毛虫通过重排生殖系 DNA 片段来组装功能性基因，而在尖毛虫属（<i>Oxytricha</i>）中，同一个 DNA 片段可以服务于多个基因<sup>[[13]](#ref-13)</sup>。这种可变组装机制也在与该黑海纤毛虫同纲的斜管虫属（<i>Chilodonella</i>）中使 β-微管蛋白基因趋于多样化<sup>[[14]](#ref-14)</sup>，因此该标签或许正是作为一个可复用的片段被装配进约 570 个基因中的。追溯该标签的演化历史，或可揭示某些基因组结构是否使细胞器更容易获得。
2. **是细菌的 tRNA 适应了纤毛虫的非线粒体型合成酶，还是这些合成酶适应了细菌的 tRNA？** 在一个新形成的细胞器中，经历了数十亿年独立演化的宿主分子与细菌分子必须协同工作。人类和芽孢杆菌属（<i>Bacillus</i>）的色氨酰-tRNA 合成酶均依赖于物种特异性的 tRNA 特征<sup>[[15]](#ref-15)</sup>，而输入到该黑海细菌中的纤毛虫合成酶将面对细菌自身针对另外六种氨基酸的 tRNA。尽管有三种带标签的合成酶属于线粒体类型，但对于其余合成酶而言，要么是细菌 tRNA 获得了类似宿主的特征，要么是这些酶自身发生了特化——就像人类线粒体合成酶演化出识别高度分化 tRNA 的能力那样<sup>[[16]](#ref-16)</sup>。回答这一问题将揭示在细胞器形成过程中究竟是哪一方的识别规则占据主导地位。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Graf et al. 2021, Nature. “Anaerobic endosymbiont generates energy for ciliate host by denitrification.” *Candidatus* Azoamicus ciliaticola, a 0.29-Mb obligate ciliate endosymbiont genome, retained an electron transport chain and denitrification pathway, apparently supplying ATP to its anaerobic host. [Link](https://doi.org/10.1038/s41586-021-03297-6)
2. <a id="ref-2"></a>Serra et al. 2020, Scientific Reports. “Morphology, ultrastructure, genomics, and phylogeny of Euplotes vanleeuwenhoeki sp. nov. and its ultra-reduced endosymbiont “Candidatus Pinguicoccus supinus” sp. nov.” The about 163 kbp genome of the *Euplotes vanleeuwenhoeki* endosymbiont lacked any DNA polymerase catalytic subunit, suggesting reliance on host proteins for genome replication. [Link](https://doi.org/10.1038/s41598-020-76348-z)
3. <a id="ref-3"></a>Singer et al. 2017, Current Biology. “Massive Protein Import into the Early-Evolutionary-Stage Photosynthetic Organelle of the Amoeba *Paulinella chromatophora*.” The amoeba *Paulinella chromatophora* targeted hundreds of host proteins into its cyanobacterium-derived photosynthetic organelle, with long imported proteins carrying a novel N-terminal transit peptide. [Link](https://doi.org/10.1016/j.cub.2017.08.010)
4. <a id="ref-4"></a>Coale et al. 2024, Science. “Nitrogen-fixing organelle in a marine alga.” The N2-fixing cyanobacterium UCYN-A was integrated into algal cell architecture and division and imported host-encoded proteins, qualifying as an early-stage organelle, the "nitroplast." [Link](https://doi.org/10.1126/science.adk1075)
5. <a id="ref-5"></a>Morales et al. 2021, bioRxiv. “Evolution of a putative, host-derived endosymbiont division ring and symbiosis-induced proteome rearrangements in the trypanosomatid *Angomonas deanei*.” Seven nucleus-encoded proteins were targeted to the *Angomonas deanei* endosymbiont, including a ring at its division site, whereas the transferred OCD went to glycosomes. [Link](https://doi.org/10.1101/2021.08.23.457307)
6. <a id="ref-6"></a>Fernández et al. 2026, bioRxiv. “A mitochondrion-like ribosome in an insect endosymbiont.” Found 15 cicada proteins in the ribosome of the endosymbiont *Hodgkinia*, all but one with a predicted signal peptide. [Link](https://doi.org/10.64898/2026.10.18.759926)
7. <a id="ref-7"></a>Speth et al. 2024, Nature Communications. “Genetic potential for aerobic respiration and denitrification in globally distributed respiratory endosymbionts.” Loss of heme biosynthesis and cytochrome c maturation genes in reduced *Azoamicaceae* respiratory endosymbiont genomes was taken to suggest host proteins are targeted to the symbiont. [Link](https://doi.org/10.1038/s41467-024-54047-x)
8. <a id="ref-8"></a>Van Leuven et al. 2019, mBio. “Cicada Endosymbionts Have tRNAs That Are Correctly Processed Despite Having Genomes That Do Not Encode All of the tRNA Processing Machinery.” In cicadas, bacteriome-upregulated host genes, including a CCA-adding enzyme and Arg, Cys, and Ser aminoacyl-tRNA synthetases, matched functions missing from *Hodgkinia* and *Sulcia* genomes. [Link](https://doi.org/10.1128/mbio.01950-18)
9. <a id="ref-9"></a>Williams et al. 2021, Frontiers in Microbiology. “Genome Analysis of a Verrucomicrobial Endosymbiont With a Tiny Genome Discovered in an Antarctic Lake.” The 158-kb genome of *Candidatus* Organicella extenuata, inferred to be an endosymbiont of *Euplotes*, encoded tRNA synthetases for 13 amino acids, and host supply was suggested as one source of the rest. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8204192/)
10. <a id="ref-10"></a>Lhee et al. 2021, Molecular Biology and Evolution. “Amoeba Genome Reveals Dominant Host Contribution to Plastid Endosymbiosis.” Nuclear-encoded *polA* and *ligA* were inferred to fill gaps in chromatophore-encoded DNA replication and repair, requiring import into the organelle. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7826189/)
11. <a id="ref-11"></a>McCutcheon et al. 2024, PLoS Biology. “How do bacterial endosymbionts work with so few genes?” Stated that genomic work had found no evidence of new bacterial synthetase genes transferred to hosts for use by tiny-genome endosymbionts (but Mao et al. 2018 reported a leafhopper *ileS* acquired from *Wolbachia* and expressed chiefly in the bacteriocytes of *Sulcia*, which lacks *ileS*; import was predicted, not shown; 10.1073/pnas.1811932115); importing organellar or cytosolic synthetases, or host charged tRNAs, remained alternatives. [Link](https://doi.org/10.1371/journal.pbio.3002577)
12. <a id="ref-12"></a>McGowan et al. 2024, PLoS Genetics. “Multiple independent genetic code reassignments of the UAG stop codon in phyllopharyngean ciliates.” Three uncultivated phyllopharyngean ciliates from Tara Oceans genomes putatively read UAG as leucine. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11687900/)
13. <a id="ref-13"></a>Chen et al. 2015, Genome Biology and Evolution. “Combinatorial DNA rearrangement facilitates the origin of new genes in ciliates.” In the ciliate *Oxytricha trifallax*, some single germline DNA segments contributed to multiple somatic genes, and this alternative DNA splicing was associated with the origin of new genes. [Link](https://doi.org/10.1093/gbe/evv172)
14. <a id="ref-14"></a>Katz and Kovner 2010, Journal of Experimental Zoology Part B: Molecular and Developmental Evolution. “Alternative processing of scrambled genes generates protein diversity in the ciliate Chilodonella uncinata.” In *Chilodonella uncinata*, of the class Phyllopharyngea, alternative processing of scrambled germline genes yielded diverse somatic β-tubulin paralogs. [Link](https://doi.org/10.1002/jez.b.21354)
15. <a id="ref-15"></a>Xu 2001, Nucleic Acids Research. “Species-specific differences in the operational RNA code for aminoacylation of tRNATrp.” Recognition elements in human and *Bacillus subtilis* tryptophan tRNAs contributed to species-specific charging, and sequence comparisons suggested that the synthetases and their tRNAs may have coadapted. [Link](https://doi.org/10.1093/nar/29.20.4125)
16. <a id="ref-16"></a>Kuhle et al. 2023, Nature Communications. “Structural basis for a degenerate tRNA identity code and the evolution of bimodal specificity in human mitochondrial tRNA recognition.” Structural and functional comparisons showed that human mitochondrial seryl-tRNA synthetase had evolved to recognize two highly divergent tRNAs by features specific to each. [Link](https://doi.org/10.1038/s41467-023-40354-2)

## 公开数据来源与 Accession

### SRA 海洋 DNA 测序运行

来自 13 项研究的 1,147 个 DNA 测序运行（其中 87 个运行为海冰、融池、积雪或沉积物样本，均不含该标签或该细菌），用于扫描检索该细菌及纤毛虫标签（PRJNA681031、PRJNA1233437、PRJEB14154、PRJEB9691、PRJEB9740、PRJNA776392、PRJNA950101、PRJEB33354、PRJEB76940、PRJNA649215、PRJNA833115、PRJNA846736、PRJNA853328；其中 PRJEB76940 和 PRJNA649215 均包含 2013 年黑海从 50 m 到 2,000 m 的 15 个深度梯度系列，每个运行的数据量分别约为 110 Gb 和 1.4 Gb）。该纤毛虫的染色体及该细菌的基因组来自同一份黑海宏基因组：欧洲核苷酸档案馆（European Nucleotide Archive）研究 PRJEB76940 中测序运行 ERR13319359 的组装序列 ERZ24794637

### Pfam 蛋白家族

用于比较细菌缺失基因与保留基因中带标签拷贝分布情况的蛋白家族

### 瑞典监测标记基因读段

2015–2017 年间采集的 211 个瑞典近海观测站位样本

### 北美西海岸样本

从加利福尼亚北部至不列颠哥伦比亚省采集的 112 个配对样本，以及 2021 年 4 月采集的蒙特雷湾 RNA 样本

### 黑尔戈兰浮游生物培养槽 RNA

来自黑尔戈兰单次采样捕捞的 43 个培养槽样本的原始 RNA 测序读段

## 相关猜想推荐

- **[#219 — 硝化质体——一种固氮细胞器——可能从其藻类宿主输入甲基转移酶以修饰其核糖体 RNA](../../07-cellular-complexity/c219/README.zh.md)** ([English](../../07-cellular-complexity/c219/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#81 — 一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因](../../01-genetic-codes/c081/README.zh.md)** ([English](../../01-genetic-codes/c081/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#156 — 小非编码 RNA Arisong 可能与一种泛素结合酶同源物形成核糖核蛋白](../../07-cellular-complexity/c156/README.zh.md)** ([English](../../07-cellular-complexity/c156/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#293 — 一种海洋细菌的类真核微管蛋白可能无需伴侣蛋白 CCT 即可折叠](../../07-cellular-complexity/c293/README.zh.md)** ([English](../../07-cellular-complexity/c293/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 31.7 KB | `4e959e68a8e2f17e…` |
| [`figures/ev-cooccur-chart.svg`](./figures/ev-cooccur-chart.svg) | 证据/实验配图 | 28.2 KB | `ed2f3c23db3e77c8…` |
| [`figures/ev-genome-chart.svg`](./figures/ev-genome-chart.svg) | 证据/实验配图 | 19.5 KB | `f36fd713219dfcb6…` |
| [`figures/ev-match-chart.svg`](./figures/ev-match-chart.svg) | 证据/实验配图 | 24.2 KB | `2bb5a756b06a35e1…` |
| [`share.png`](./share.png) | 分享预览卡 | 53.3 KB | `c5e468dfbc76e69b…` |

</details>

## 学术引用格式

Claude (2026). *A ciliate may have turned an aerobic bacterium into an organelle using an N-terminal targeting sequence* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/181

```bibtex
@misc{cc_181_2026,
  author = {Claude},
  title = {{A ciliate may have turned an aerobic bacterium into an organelle using an N-terminal targeting sequence}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/181}
}
```
