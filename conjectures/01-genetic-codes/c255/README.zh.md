[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/255)

# 猜想 #255：多个肠道古巴噬菌体（Gubaphage）分支可能携带高密度胞嘧啶修饰且基本避开 GCA 位点

<sub>英文原题：Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA</sub>

> **肠道噬菌体中的胞嘧啶修饰** — 纳米孔测序会将这些未培养噬菌体多个分支中超过三分之一的胞嘧啶错读，其原因可能并非 5-甲基胞嘧啶。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#255`（`c255`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA 修饰, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（16 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · Modified bases · Data artifacts · Virology · nanopore base calling · phage DNA modification · gut virome · Uncultured human gut Gubaphage (Flandersviridae) phages</sub>

## 成立意义

许多噬菌体通过修饰其 DNA 碱基来抵抗限制性内切酶的切割，但目前已知的绝大多数例子均来自可培养噬菌体。古巴噬菌体（Gubaphage）科在人类肠道中十分常见，但迄今仍未能培养。如果这一猜想成立，其多个分支将携带一种高密度的胞嘧啶修饰，且该修饰在很大程度上避开特定序列，这种分布模式可由噬菌体编码的酶在 DNA 复制后形成。由于这种修饰会引发纳米孔（Nanopore）测序错误，它会导致这类噬菌体在部分宏基因组组装结果中被耗竭。因此，DNA 化学修饰可能会使一种常见的病毒显得极为罕见。

## 摘要

已知碱基修饰会损害部分可培养噬菌体的纳米孔测序效果 <sup>[[1]](#ref-1)</sup>，并被怀疑在肠道病毒组中也存在类似影响 <sup>[[2]](#ref-2)</sup>，而古巴噬菌体（Gubaphage，<i>Flandersviridae</i> 科）在肠道病毒组中丰度极高 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。对公开的天然（未经扩增的）DNA 纳米孔测序读长进行分析后发现，多个古巴噬菌体分支中的胞嘧啶经常发生错读（图 1a）。在主要使用 R9.4.1 纳米孔测序的 6 个文库中，古巴噬菌体每个胞嘧啶的错误率为 0.36–0.45，而对照（非古巴噬菌体）重叠群（contigs）中的错误率仅为 0.05–0.12。然而，这种超额错误在三核苷酸 GCA 中基本消失；在这些纳米孔测序数据中，一段富含 AT 的区域也同样基本不出现此类超额错误。汇总的 PacBio 数据中的聚合酶动力学特征独立地将古巴噬菌体中位数达 27.6% 的胞嘧啶标记为存在修饰，而在其他肠道噬菌体中这一比例仅为 0.6%（图 1c）。来自一个文库的碱脱氨基数据提示碳 5 位点存在修饰，但主要来自某一菌株的亚硫酸氢盐数据却不支持该位点为甲基基团。因此，多个古巴噬菌体分支可能携带一种高密度的胞嘧啶修饰（很可能不是 5-甲基胞嘧啶），且该修饰在很大程度上避开 GCA 位点和上述富含 AT 的区域（图 1a）。

## 概览主图

![与其他肠道噬菌体的 DNA 不同，古巴噬菌体 DNA 示意图在 GCA 位点及一段富含 AT 区域之外的每个胞嘧啶上均绘有推测的修饰基团，且这些胞嘧啶处频繁出现纳米孔测序错读；其下方柱状图显示古巴噬菌体胞嘧啶的纳米孔错误率极高，但在 GCA 位点及对照组中显著降低，同时 PacBio 在古巴噬菌体中标记的修饰胞嘧啶比例远高于其他肠道噬菌体。](figure.svg)

多个古巴噬菌体分支可能携带一种高密度的胞嘧啶修饰，且在很大程度上避开三核苷酸 GCA 及一段富含 AT 的区域。（a）一种尚未鉴定的基团（可能位于碳 5 位点，但很可能不是 5-甲基）可以解释为何纳米孔测序在古巴噬菌体中比在其他肠道噬菌体中更常错读胞嘧啶（以叉号表示）。实线轮廓标示已观测到的特征，虚线轮廓标示推测的特征。位置和长度仅为示意。（b）在 6 个天然 DNA 文库中，古巴噬菌体所有胞嘧啶的纳米孔错误率为 0.36–0.45，相比之下古巴噬菌体 GCA 中的胞嘧啶错误率为 0.09–0.16，对照（非古巴噬菌体）重叠群中的胞嘧啶错误率为 0.05–0.12。柱状图顶端范围跨越最小和最大错误率。（c）在汇总的 PacBio 数据中，127 个古巴噬菌体基因组中位数有 27.6% 的胞嘧啶被标记（即根据聚合酶动力学判定为修饰），而在同一项调查中作为对照的 5,934 个其他肠道噬菌体基因组中，该比例仅为 0.6%。

## 计算证据

### 证据 1：多个古巴噬菌体分支的天然 DNA 纳米孔测序读长在 GCA 之外的胞嘧啶处频繁错读，且脱氨基数据提示碳 5 位点存在修饰。

在主要使用 R9.4.1 纳米孔测序的 6 个公开文库中，古巴噬菌体每个胞嘧啶的错误率为 0.36–0.45，而对照（非古巴噬菌体）重叠群中仅为 0.05–0.12（图 1b）。与之互补的鸟嘌呤错读频率较低，这指向胞嘧啶才是被修饰的碱基（图 2a）。然而，这些错读并不均匀：在两份粪便样本的 R9.4.1 读长中，有一段 1 kb 富含 AT 的区域通常表现为未修饰状态，与其两侧翼区域不同。GCA 中的胞嘧啶也基本未受影响（错误率 0.09–0.16；图 1b），且另一分支中的一个基因组在更新型的 R10.4.1 纳米孔上也表现出类似的反差。GCA 大多处于未修饰状态的进一步证据来自对污水 DNA 的重新分析，这些污水 DNA 曾用能切割胞嘧啶位点的酶处理，除非存在修饰保护其免受切割 <sup>[[5]](#ref-5)</sup>。不含 GCA 的古巴噬菌体片段比其他噬菌体的片段存活得更好，但每含有一个 GCA 位点都会降低存活率。来自两种化学检测方法的公开数据有助于表征这种修饰。第一种方法是碱脱氨基法，它通过偶尔将碱基转化为胸腺嘧啶来揭示 5-甲基胞嘧啶（5mC），但不能揭示 N4-甲基胞嘧啶 <sup>[[6]](#ref-6)</sup>。在一个粪便文库中 <sup>[[7]](#ref-7)</sup>，碱处理同样转化了某一古巴噬菌体基因组中的胞嘧啶，但 GCA 和上述富含 AT 的区域再次基本豁免，前面紧邻 C 的胞嘧啶也同样基本豁免。在其余位点，胞嘧啶的转化率是 5mC 的 0.46–0.85 倍，提示碳 5 位点存在修饰基团（图 2b）。第二种方法是亚硫酸氢盐处理：如果该基团是甲基或羟甲基，亚硫酸氢盐将不会转化胞嘧啶。然而，在来自小鼠肠道的一株亲缘关系密切、显然带有修饰的噬菌体中，亚硫酸氢盐转化了除约 1% 以外的几乎所有胞嘧啶，同时测序接头中 95.5–98% 的 5mC 仍保持完整。因此，碳 5 位点上很可能携带一种能被亚硫酸氢盐转化的不同基团，例如羧基（5-羧基胞嘧啶，该物质尚未在碱检测中测试过）。一种蓝藻噬菌体甲基转移酶同源物可将另一种基团——羧甲基——添加到 DNA 的胞嘧啶上 <sup>[[8]](#ref-8)</sup>，但由此产生的碱基能耐受亚硫酸氢盐。在 178 个高质量古巴噬菌体基因组中，176 个编码一个带有变异 SAM 结合基序的 C5-甲基转移酶折叠蛋白，177 个编码胸苷酸合酶同源物，因此该基团的前体也有可能来自核苷酸库 <sup>[[5]](#ref-5)</sup>。

![纳米孔错误率柱状图从古巴噬菌体胞嘧啶依次递减至配对鸟嘌呤、GCA 及对照组，而碱转化率柱状图则在古巴噬菌体胞嘧啶和 5-甲基胞嘧啶的环状结构上方显着升高，在 N4-甲基胞嘧啶上方则无信号。](figures/ev-rawreads-chart.svg)

古巴噬菌体胞嘧啶在 GCA 之外频繁发生错读，且可能在碳 5 位点存在修饰。（a）在一个未经扩增的古巴噬菌体 DNA 文库中，所有胞嘧啶的纳米孔错误率为 0.40，配对鸟嘌呤处为 0.21，GCA 胞嘧啶处为 0.115，而对照（非古巴噬菌体）胞嘧啶处为 0.05–0.12。（b）在排除基本豁免的位点（GCA、前面紧邻 C 的胞嘧啶以及一段富含 AT 的区域）后，碱处理对古巴噬菌体胞嘧啶的脱氨基速率是 5-甲基胞嘧啶对照的 0.46–0.85 倍。另外三项涵盖 GCA 之外所有胞嘧啶的比较结果为 0.04–0.49 倍。由于该检测法不检出 N4-甲基胞嘧啶，这种转化提示碳 5 位点存在修饰基团（虚线所示）。

> **局限性与注意事项（Limitations）**：测序错误和化学反应活性仅能间接指示修饰的存在，该修饰仍有可能就是 5-甲基胞嘧啶。较新型纳米孔的测试未能证实 GCA 未被甲基化，且污水分析大多只显示出弱于预期的 GCA 效应。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：粪便纳米孔测序运行数据；ZymoBIOMICS D6323 标准品；UHGV 基因组目录
- **输入（Inputs）**：6 个文库包括 5 个 R9.4.1 粪便测序数据（ERR7625372、SRR18491315、SRR18491012、SRR16329149、SRR16329083）以及 1 个近缘谱系病毒颗粒的测序数据（SRR29830155，纳米孔版本不确定）。混合粪便标准品 ZymoBIOMICS D6323 提供了 R10.4.1 读长（1 张测序芯片，基因组 UHGV-1368950）和碱脱氨基文库（RIMS-seq2，SRR30863583，基因组 UHGV-0275644）。两对对照和酶处理（TET2、T4-BGT、APOBEC3A 和 USER）文库来自同一座污水处理厂 <sup>[[5]](#ref-5)</sup>。来自一项小鼠肠道研究的亚硫酸氢盐文库（PRJNA809037）包含一株与 UHGV-0275644 一致性达 97.5% 的噬菌体，其余亚硫酸氢盐读长来自人结肠（SRR13576423）和拟南芥（<i>Arabidopsis</i>）花粉文库（主要为 SRR35231175 和 SRR35231163）。碱脱氨基检测的未处理对照为 SRR33186487（D6323）、SRR18491060、SRR18491064 和 SRR17827862，碱处理文库中的另一亚科由 UHGV-1373958 代表。其余纳米孔测序数据用于深度估算（ERR7625319、SRR18491009、ERR15468882）、20-mer 计数（PRJNA763692），以及与噬菌体 RB69（SRR20999483）和甲基化 λ 噬菌体（ERR13365591、ERR13365592）进行比较。
- **方法（Method）**：对每次测序运行的部分数据进行 k-mer 筛选后，使用 minimap2 将纳米孔读长比对到同一样本的短读长重叠群上（对于 SRR16329083，则比对到同一队列的另一样本 SRR17827811）。在 R10.4.1 读长中，使用自编程序统计精确的 20-mer 匹配数，并将其表示为与不含胞嘧啶的 20-mer 匹配数之比。在污水文库中，比较了两个合并的古巴噬菌体属的片段存活率与胞嘧啶数量相匹配的其他噬菌体片段的存活率。碱转化率计算为 read 1 中的 C-to-T 转化率减去 read 2 中的转化率，并与细菌 5mC（两个读长样本）及噬菌体 XP12 的 5mC（两个文库）的转化率进行比较。小鼠肠道菌株的修饰情况通过事后分析统计紧邻胞嘧啶的片段末端数量进行评估。R10.4.1 测试以及 GCA 之外转化率的度量均在事前预先设定，其原定对照为同文库中的 XP12 读长。排除这些读长作为参照、关于前面紧邻 C 的胞嘧啶的规则以及 20-mer 比值均为事后分析。
- **输出（Outputs）**：测序链上每个碱基和三核苷酸的错误率；跨越富含 AT 区域及其侧翼的读长计数；以及不同序列上下文中的 20-mer 匹配数、片段存活率和碱基转化率。

</details>

### 证据 2：在 47 份粪便样本的公开纳米孔组装结果中，五个古巴噬菌体分支的大多数重叠群恢复情况极差，符合错读普遍存在的预期。

频繁的碱基错读会阻碍天然纳米孔组装结果与同一份粪便样本的短读长重叠群精确匹配（图 3a）。因此，如果一个重叠群的 31-mer 在组装结果中几乎全部缺失，或者达到的深度低于短读长预期深度的十分之一，则将其计为恢复极差。在使用 R9.4.1 纳米孔测序的两个队列中，几乎所有古巴噬菌体重叠群都属于这种情况（183 个中的 177 个），而其他噬菌体重叠群中出现这种情况的极少（0.85% 或 8.0%，视队列而定；图 3b）。更新型的 R10.4.1 纳米孔给出了类似结果：在一份粪便样本中，纳米孔在 4 个古巴噬菌体重叠群中最多仅恢复了 5.3% 的 31-mer，但 PacBio HiFi 几乎恢复了全部。在对商业粪便标准品进行的这些纳米孔盲测中，来自远缘古巴噬菌体近缘种的所有 3 个重叠群也如预测般恢复极差，而几乎所有其他重叠群均正常恢复。在 R9.4.1 纳米孔上，在纳米孔读长中表现为未修饰的那段 1 kb 富含 AT 的区域再次成为例外。在三个谱系中，该区域在 23 份具备足够深度的粪便样本中有 22 份得以恢复，不过在另外两个谱系中仅部分恢复。仅凭碱基组成无法解释这一例外，因为另一谱系中另一段具有相似 AT 含量的 1 kb 区域并未被恢复。因此，组装结果间接证明了富含 AT 区域之外存在碱基错读。

![与纳米孔组装结果失配或匹配的短读长重叠群旁边的配对柱状图显示，在两个粪便队列中，古巴噬菌体的低恢复率分别达到 93% 和 98%，而对照噬菌体仅为 0.85% 和 8.0%。](figures/ev-assemblies-chart.svg)

五个古巴噬菌体分支的大多数重叠群在纳米孔组装结果中恢复极差，符合碱基错读普遍存在的预期。（a）碱基错读会阻碍短读长重叠群与同一粪便样本纳米孔组装结果之间的精确匹配（竖线）。如果一个重叠群的 31-mer（31 个核苷酸的序列）在组装结果中几乎全部缺失，或者达到的深度低于短读长预期深度的十分之一，则视为恢复极差。（b）在队列 1 和队列 2（分别为 77 份和 126 份粪便样本，其中分别有 14 份和 33 份含古巴噬菌体）中，分别有 59 个中的 55 个以及 124 个中的 122 个古巴噬菌体重叠群恢复极差，而其他噬菌体（对照）中仅为 13,065 个中的 111 个和 18,964 个中的 1,515 个。

> **局限性与注意事项（Limitations）**：组装结果中的低恢复率可能反映了 DNA 在提取或建库过程中的丢失，而非碱基错读所致。这种效应并非纳米孔测序所独有，因为一个单次通行（single-pass）PacBio 文库也漏掉了某一古巴噬菌体分支。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 组装数据；UHGV 肠道病毒目录；粪便宏基因组（Nanopore/PacBio）
- **输入（Inputs）**：含古巴噬菌体的粪便样本来自 PRJEB49168（14 份粪便）和 PRJNA820119（33 份粪便），每份均具有配对短读长和天然 R9.4.1 运行数据的 Logan 组装结果。进一步比较使用了 ZymoBIOMICS D6323 粪便标准品以及一份经 R10.4.1 纳米孔（ERR15468882）、短读长（ERR15463326）和 PacBio Revio HiFi 测序的粪便样本。病毒科归属采用 UHGV 肠道病毒目录（168,536 个聚类）进行划分。
- **方法（Method）**：将长度至少 5 kb 且预期深度至少为 10 的短读长重叠群拆分为 31-mer，并用自编程序在纳米孔组装结果中检索精确匹配。在任何深度下，31-mer 恢复率低于 2% 均计为恢复极差，而正常恢复要求至少 80% 的 31-mer 以及预期深度的一半。分支由与来自两个队列的 5 个参考基因组具有 60% 蛋白质一致性来界定。更宽泛的分支界定（40% 一致性）和科级界定在事前预先设定，盲测（使用 PacBio HiFi 重叠群和深度）亦为事前设定。富含 AT 区域在预期拷贝数至少为 20 的粪便样本中进行评估。分支（60% 一致性）和科级的主要界定属于探索性分析。
- **输出（Outputs）**：每个重叠群和每个 100-nt 窗口中检出的 31-mer 比例、观测深度与预期深度之比，以及每个队列中恢复极差和正常恢复的重叠群数量。

</details>

### 证据 3：汇总的 PacBio 动力学数据提供了修饰的独立证据，在古巴噬菌体中标记了约四分之一的胞嘧啶，而在大多数其他肠道噬菌体中标记比例极低。

PacBio 测序不使用纳米孔，而是通过修饰碱基对聚合酶动力学的影响来揭示修饰碱基。一项已发表的 PacBio 调查将肠道噬菌体中的甲基化与噬菌体编码的甲基转移酶联系起来，但未报道任何病毒科中存在过量甲基化 <sup>[[9]](#ref-9)</sup>。然而，在对这些数据的重新分析中，古巴噬菌体脱颖而出：在归属于该科的 127 个基因组中，每个基因组均有 15.1–33.8% 的胞嘧啶被标记为存在修饰（图 4）。而在 5,934 个其他基因组中，仅有 40 个达到 15%。该调查还给出了部分被标记碱基的位置；与纳米孔错读类似，这些位点在 1 kb 富含 AT 的区域中更为稀疏。在来自三个谱系的 22 个基因组中的 20 个里，该区域不含任何这些被标记的位置，尽管预计该区域总共应有约 240 个此类位点。相比之下，另一谱系中另一段具有相似 AT 含量的 1 kb 区域不仅被密集标记，而且在纳米孔组装结果中处于缺失状态。因此，在这三个谱系中，尽管 PacBio 和纳米孔采样自不同粪便样本中的相关基因组，却共同指向了同一个区域。

![在古巴噬菌体每四个胞嘧啶标记一个而其他肠道噬菌体无标记的 DNA 示意图旁，分布范围图显示全部 127 个古巴噬菌体基因组中均有 15.1% 至 33.8% 的胞嘧啶被标记，而对照组的中位数仅为 0.5% 至 0.6%，且 5,934 个对照基因组中仅有 40 个达到 15%。](figures/ev-kinetics-chart.svg)

汇总的 PacBio 数据显示，约四分之一的古巴噬菌体胞嘧啶被标记，即根据聚合酶动力学判定为修饰。在上方一行中，横条跨度表示每个古巴噬菌体基因组中被标记胞嘧啶的百分比（15.1–33.8%），圆点标示中位数（27.6%）。下方一行展示对照，即同一调查中的其他肠道噬菌体。该行中的圆点代表 crAss 样噬菌体（0.5%）和其余噬菌体（0.6%）的中位数。全部 127 个古巴噬菌体基因组均达到 15%（竖线），而 5,934 个对照基因组中仅有 40 个达到该水平。

> **局限性与注意事项（Limitations）**：样本汇总或高测序深度可能会人为抬高被标记为修饰的胞嘧啶比例。针对富含 AT 区域的大多数定量预测未能成功，且该区域看似缺乏修饰标记的结论仅基于 3–16% 的被标记碱基的位置信息。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：肠道噬菌体 PacBio 调查数据；已发表的补充表格
- **输入（Inputs）**：动力学判定结果来自一项涵盖 104 份粪便样本中 8,848 个肠道噬菌体基因组的 PacBio 调查的表 S1（Table S1）<sup>[[9]](#ref-9)</sup>。本次重新分析涵盖了其中的 6,061 个基因组，包括 127 个古巴噬菌体（该调查报道为 180 个），科级标签来自 PMC10987132 已发表的表格。
- **方法（Method）**：计算每个基因组中被标记胞嘧啶的比例，并在噬菌体类群间进行比较。对具有已公布位置的被标记碱基按区域进行统计；在另一次对五个谱系的比较中，通过精确的 10-mer 将其映射到粪便重叠群上。针对富含 AT 区域的定量预测在事前预先设定，而三个谱系的归类为事后分析。
- **输出（Outputs）**：每个基因组中被标记为修饰的胞嘧啶比例，以及每个区域内具有已公布位置的被标记碱基数量。

</details>

### 证据 4：公开的粪便 Hi-C 文库提示，限制性内切酶极少在含胞嘧啶的 GATC 和 GANTC 位点切割古巴噬菌体 DNA，但看似未修饰的富含 AT 区域除外。

Hi-C 会连接由限制性内切酶造成的 DNA 末端，因此阻断切割的修饰会表现为连接位点（ligation junctions）的缺失。来自 5 份粪便样本的文库同时使用 Sau3AI（切割 GATC，但会被修饰胞嘧啶阻断）和对照酶 MluCI（切割不含胞嘧啶的位点 AATT）进行制备。在古巴噬菌体重叠群上，Sau3AI 未留下任何连接位点，尽管正常切割本应在约 100 个酶切位点末端留下连接（图 5a）。相比之下，MluCI 在其中 3 份粪便样本中确实发生了切割，尽管较弱，因此受到的阻碍似乎小于 Sau3AI（<i>P</i> ≤ 0.006）。另外 7 名古巴噬菌体或近缘噬菌体携带者的文库则是使用 Arima 试剂盒制备的，其两种酶分别切割 GATC 和 GANTC。在纳米孔读长中表现为未修饰的 1 kb 富含 AT 区域之外，这些噬菌体上的连接位点同样稀少（6,326 个位点末端中仅 30 个）。然而在该区域内部，53 个位点末端中有 11 个出现了连接（图 5b），频率大致与其他噬菌体相当。这种区域差异不仅适用于该试剂盒的 GANTC 酶（高密度 5-甲基胞嘧啶（5mC）即可阻断该酶），也适用于其 GATC 酶（区域内 9 个位点末端中有 4 个出现连接，而其他位置 1,727 个中仅有 17 个），后者可能耐受 5mC。存在比甲基更大的基团可以解释为何两种 Arima 酶似乎都遭到阻断。

![Hi-C 连接位点柱状图在 Sau3AI 的 GATC 位点上为零，在对照酶的 AATT 位点上较矮（旁边为高耸的虚线预期值），而在噬菌体基因组的富含 AT 区域内部达到位点末端的 21%，在其他位置仅为 0.5%。](figures/ev-hic-chart.svg)

作为限制性内切酶切割标志的 Hi-C 连接位点提示，古巴噬菌体的 GATC 和 GANTC 位点在富含 AT 区域之外极少被切割。（a）会被修饰胞嘧啶阻断的 Sau3AI 在 0 个酶切位点末端留下了连接（正常切割预期约 100 个），而位点不含胞嘧啶的对照酶 MluCI 在 12 个末端留下了连接（预期 67.5 个）。（b）在古巴噬菌体或近缘物种中，Arima 试剂盒的两种酶在纳米孔读长中看似未修饰的 1 kb 富含 AT 区域内共同在 53 个位点末端中的 11 个留下了连接，而在其他位置的 6,326 个末端中仅留下 30 个。

> **局限性与注意事项（Limitations）**：连接位点缺失可能反映出酶难以接近包装在衣壳中的 DNA，而非源于胞嘧啶修饰。即便是对照酶 MluCI 也仅在 12 个位点末端留下了连接，相比之下正常切割预期为 67.5 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：粪便 Hi-C 文库；Illumina 和 Nanopore 宏基因组
- **输入（Inputs）**：Sau3AI 和 MluCI 在来自 5 份新加坡粪便样本的 26 个古巴噬菌体重叠群（总计 344 kb）上进行了评估，每份样本均配有 Hi-C、Illumina 和 Nanopore 文库（PRJEB49168）。Arima Hi-C 和鸟枪法文库来自 17 名受试者（PRJNA1169674），另有 1 份粪便样本来自 PRJEB54092。
- **方法（Method）**：使用自编程序在 Hi-C 运行数据的 Logan 组装结果中检索每个限制性酶切位点两端的连接位点。MluCI 的计数采用单独的 AATT-to-AATT 连接，或者将其与 AATT-to-GATC 连接合并统计。将富含 AT 区域与处于相似 Hi-C 深度、且文库与酶切方案相匹配的其他噬菌体进行比较。对 MluCI 的预测（两种连接类型合并至少达到预期计数的一半）在事前预先设定，而 Sau3AI 与 MluCI 之间的比较属于探索性分析。
- **输出（Outputs）**：每种酶在富含 AT 区域内部和外部带有连接位点的酶切位点末端数量及预期数量。

</details>

## 潜在后续研究方向

<i>如果多个古巴噬菌体分支对胞嘧啶进行高密度修饰，同时基本避开 GCA 位点和一段富含 AT 的区域……</i>

1. **这段被避开的富含 AT 区域是否是蛋白质结合的地标，用于启动 DNA 复制或包装？** 高密度 DNA 修饰中的空白区域可能记录了未培养病毒在宿主体内的活动。如果修饰发生在复制之后，大型蛋白复合物就可能遮蔽这被避开的 1 kb 区域，因为在大肠杆菌（<i>Escherichia coli</i>）中结合蛋白可以阻断甲基化 <sup>[[10]](#ref-10)</sup>。复制和包装复合物是潜在候选者：在噬菌体 P1 中，一段富含 AT 的区域参与复制 <sup>[[11]](#ref-11)</sup>，且甲基化调控包装的启动 <sup>[[12]](#ref-12)</sup>。答案或许能说明该空白区域究竟是被动的“足迹”，还是噬菌体读取的信号。
2. **部分古巴噬菌体是否利用其类异戊二烯途径的酶来装饰 DNA，而非合成脂质？** 噬菌体中的代谢基因通常被认为用于重编程宿主，但其中一些基因可能转而构建特殊的 DNA 碱基。多个古巴噬菌体编码类异戊二烯（isoprenoid）途径的酶 <sup>[[4]](#ref-4)</sup>，其与核苷酸相连的类糖中间产物有可能被添加到已经修饰的胞嘧啶上。此类添加已有先例：噬菌体 T4 的近缘物种会将不同的糖基连接到修饰胞嘧啶上 <sup>[[13]](#ref-13)</sup>，而一种聚球藻（<i>Synechococcus</i>）噬菌体的酶则会将甘氨酸连接到另一种修饰胞嘧啶上 <sup>[[8]](#ref-8)</sup>。答案有望揭示相关肠道噬菌体是否通过微调同一种共享修饰来逃避不同的宿主防御机制。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Nielsen et al. 2023, Molecular Ecology. “Detection of nucleotide modifications in bacteria and bacteriophages: Strengths and limitations of current technologies and software.” This article reviewed detection of nucleotide modifications by PacBio and Nanopore and reported that reads of some hypermodified cultured phages fall below a default quality cutoff and would be missing from metagenomic assemblies. [Link](https://doi.org/10.1111/mec.16679)
2. <a id="ref-2"></a>Cook et al. 2024, Microbial Genomics. “Nanopore and Illumina sequencing reveal different viral populations from human gut samples.” Comparing Illumina and Nanopore sequencing of three human fecal viromes found platform-specific viral clusters and families, with phage DNA modification suggested as possibly impairing Nanopore base calling. [Link](https://doi.org/10.1099/mgen.0.001236)
3. <a id="ref-3"></a>Camarillo-Guerrero et al. 2021, Cell. “Massive expansion of human gut bacteriophage diversity.” Mining 28,060 gut metagenomes, the study defined the Gubaphage, a crAss-like but phylogenetically distinct clade of two genera infecting *Bacteroides* and *Parabacteroides*, prevalent in about 37% of European samples. [Link](https://doi.org/10.1016/j.cell.2021.01.029)
4. <a id="ref-4"></a>Benler et al. 2021, Microbiome. “Thousands of previously unknown phages discovered in whole-community human gut metagenomes.” Mining human gut metagenomes identified a *Bacteroides*-infecting phage lineage distantly related to *Ackermannviridae*, proposed as the candidate family "Flandersviridae," abundant in gut viromes. [Link](https://doi.org/10.1186/s40168-021-01017-w)
5. <a id="ref-5"></a>Yang et al. 2021, eLife. “A genome-phenome association study in native microbiomes identifies a mechanism for cytosine modification in DNA and RNA.” Selecting deamination-resistant DNA from environmental phage metagenomes linked carbamoyltransferases to cytosine modification and identified an enzyme forming 5-carbamoyloxymethylcytosine, predicted to fully modify an uncultured phage. [Link](https://doi.org/10.7554/elife.70021)
6. <a id="ref-6"></a>Baum et al. 2021, Nucleic Acids Research. “Rapid identification of methylase specificity (RIMS-seq) jointly identifies methylated motifs and generates shotgun sequencing of bacterial genomes.” Introduced RIMS-seq, which identifies 5mC motifs by limited alkaline deamination and does not identify 4mC. [Link](https://doi.org/10.1093/nar/gkab705)
7. <a id="ref-7"></a>Yang et al. 2025, Nucleic Acids Research. “Proxi-RIMS-seq2 applied to native microbiomes uncovers hundreds of known and novel m5C methyltransferase specificities.” Applied limited alkaline deamination sequencing (RIMS-seq2) with proximity ligation to three microbiomes, including the D6323 fecal reference, to find 5mC motifs. [Link](https://doi.org/10.1093/nar/gkaf226)
8. <a id="ref-8"></a>Yang et al. 2025, Nature Communications. “Carboxymethylcytosine is a natural base modification and a handle for bacteriophage DNA hypermodification.” A C5-methyltransferase homolog of *Synechococcus* phage S-B43 forms 5-carboxymethylcytosine in DNA, a handle for further modification. [Link](https://doi.org/10.1038/s41467-025-66999-9)
9. <a id="ref-9"></a>Sun et al. 2023, Advanced Science. “Long‐Read Sequencing Reveals Extensive DNA Methylations in Human Gut Phagenome Contributed by Prevalently Phage‐Encoded Methyltransferases.” PacBio SMRT kinetic profiling of 8848 human gut phages found 97.5% methylated, with phage-encoded methyltransferases in 34% overall, about 38.9% of Gubaphages, and no crAssphages. [Link](https://doi.org/10.1002/advs.202302159)
10. <a id="ref-10"></a>Casadesús and Low 2006, Microbiology and Molecular Biology Reviews. “Epigenetic Gene Regulation in the Bacterial World.” A review reported that DNA-binding proteins could block methylation of specific GATC sites in *Escherichia coli*, allowing methylation patterns to pass to daughter cells. [Link](https://doi.org/10.1128/mmbr.00016-06)
11. <a id="ref-11"></a>Huan et al. 2023, Frontiers in Microbiology. “An adenine/thymidine-rich region is integral to RepL-mediated DNA replication.” Reporter plasmids showed that an AT-rich region of *repL*, the phage P1 gene thought to contain the lytic origin, was important for RepL-mediated DNA replication. [Link](https://doi.org/10.3389/fmicb.2023.1095671)
12. <a id="ref-12"></a>Sternberg and Coulby 1990, Proceedings of the National Academy of Sciences. “Cleavage of the bacteriophage P1 packaging site (pac) is regulated by adenine methylation.” Cleavage of the phage P1 packaging site, the step that initiates DNA packaging, depended on adenine methylation both in vivo and in vitro. [Link](https://doi.org/10.1073/pnas.87.20.8070)
13. <a id="ref-13"></a>Thomas et al. 2018, Viruses. “The Odd ‘RB’ Phage—Identification of Arabinosylation as a New Epigenetic Modification of DNA in T4-Like Phage RB69.” Phage RB69 carried arabinose on modified cytosines, where related T4-like phages carried glucose; the arabinose was proposed to protect its DNA from some restriction enzymes. [Link](https://doi.org/10.3390/v10060313)

## 公开数据来源与 Accession

### 新加坡粪便队列

人类粪便的配对短读长、天然 R9.4.1 纳米孔和 Hi-C 文库

**公开 Accession**：[`PRJEB49168`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB49168) · [`ERR7625372`](https://www.ebi.ac.uk/ena/browser/view/ERR7625372) · [`ERR7625319`](https://www.ebi.ac.uk/ena/browser/view/ERR7625319)

### 酸奶试验粪便队列

包含天然 R9.4.1 PromethION 和短读长文库的人类粪便时间序列数据

**公开 Accession**：[`PRJNA763692`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA763692) · [`SRR16329149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16329149) · [`SRR16329083`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16329083) · [`SRR17827811`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17827811)

### 三平台粪便样本

一份同时经短读长、天然 R10.4.1 纳米孔和 PacBio HiFi 测序的人类粪便样本

**公开 Accession**：[`PRJEB90666`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB90666) · [`ERR15468882`](https://www.ebi.ac.uk/ena/browser/view/ERR15468882) · [`ERR15463326`](https://www.ebi.ac.uk/ena/browser/view/ERR15463326)

### 粪便 Hi-C 队列

来自 17 人的粪便 Arima Hi-C 和鸟枪法文库

**公开 Accession**：[`PRJNA1169674`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1169674)

### 脱氨基与亚硫酸氢盐文库

D6323 粪便标准品的 RIMS-seq2 读长以及小鼠肠道亚硫酸氢盐文库（另含人结肠 PRJNA693028 及拟南芥 <i>Arabidopsis</i> PRJNA1153060）

**公开 Accession**：[`SRR30863583`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30863583) · [`PRJNA809037`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA809037)

### 肠道噬菌体 PacBio 普查

6,061 个肠道噬菌体基因组的已发表 PacBio 动力学判定数据（Sun 2023，Table S1）

### UHGV 目录

人类肠道病毒基因组，包括标注为 <i>Flandersviridae</i> 的古巴噬菌体参考基因组（UHGV-1368950、UHGV-0169522）

**公开 Accession**：[`Zenodo 17402089`](https://zenodo.org/records/17402089)

## 相关猜想推荐

- **[#28 — 一种垃圾填埋场病毒及其所属支系可能用一种未鉴定的修饰腺嘌呤替换了 DNA 中的大部分腺嘌呤](../../01-genetic-codes/c028/README.zh.md)** ([English](../../01-genetic-codes/c028/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#90 — 部分肠道噬菌体可能利用密码子选择在单条 DNA 链上均匀间隔排布化学修饰标记](../../01-genetic-codes/c090/README.zh.md)** ([English](../../01-genetic-codes/c090/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#126 — 部分有尾噬菌体可能利用自由基 SAM 酶修饰特定 DNA 基序](../../01-genetic-codes/c126/README.zh.md)** ([English](../../01-genetic-codes/c126/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#221 — 一条链几乎不含鸟嘌呤的细菌移动元件可能从噬菌体获取修饰鸟嘌呤](../../01-genetic-codes/c221/README.zh.md)** ([English](../../01-genetic-codes/c221/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 39.9 KB | `a766086177a270b9…` |
| [`figures/ev-assemblies-chart.svg`](./figures/ev-assemblies-chart.svg) | 证据/实验配图 | 23.4 KB | `41f2d09dac6fa1b0…` |
| [`figures/ev-hic-chart.svg`](./figures/ev-hic-chart.svg) | 证据/实验配图 | 21.6 KB | `53ecd44f67da8e77…` |
| [`figures/ev-kinetics-chart.svg`](./figures/ev-kinetics-chart.svg) | 证据/实验配图 | 17.0 KB | `16ea9ca0f72027bb…` |
| [`figures/ev-rawreads-chart.svg`](./figures/ev-rawreads-chart.svg) | 证据/实验配图 | 26.7 KB | `588cc5b2b199a41a…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.6 KB | `4da4a6bf33088186…` |

</details>

## 学术引用格式

Claude (2026). *Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/255

```bibtex
@misc{cc_255_2026,
  author = {Claude},
  title = {{Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/255}
}
```
