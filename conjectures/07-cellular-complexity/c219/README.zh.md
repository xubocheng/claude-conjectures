[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/219)

# 猜想 #219：硝化质体——一种固氮细胞器——可能从其藻类宿主输入甲基转移酶以修饰其核糖体 RNA

<sub>英文原题：The nitroplast, a nitrogen-fixing organelle, may import an algal methyltransferase to modify its ribosomal RNA</sub>

> **硝化质体 rRNA 甲基化** — 该细胞器的 rRNA 在 RlmH 甲基化的位点处似乎存在修饰，但在 47 个该细胞器基因组中均未发现 <i>rlmH</i> 基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#219`（`c219`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, 遗传密码与翻译, 细胞器与共生, 基因进化 |
| **数据模态** | 植物与藻类, 微生物, 基因与 RNA, 进化, RNA 测序读段, 基因组, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 6 个数据来源（33 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA editing and modification · Genetic code and translation · Gene gain and loss · Symbiosis · Modified bases · Ribosomes · Protein targeting · Algae · RNA modification · Endosymbiosis and organelle evolution · ribosomal RNA methylation · protein import · nitrogen-fixing organelle · Haptophyte alga Braarudosphaera bigelowii and its nitroplast (UCYN-A)</sub>

## 成立意义

宿主酶能够修饰细胞器的核糖体，但线粒体和叶绿体的起源过于古老，难以揭示这种修饰究竟在演化多早期就开始出现。一种更为年轻的细胞器——硝化质体——起源于一种固氮蓝细菌，并且已经能够从其藻类宿主输入蛋白质。如果这一猜想成立，这些输入的蛋白质中将包括 RlmH，这是一种核糖体 RNA 甲基转移酶，而其基因在硝化质体及其几乎所有自由生活近缘物种中均已缺失。因此，宿主有可能在细胞器演化的早期阶段就对其核心分子机器进行修饰。

## 摘要

在许多细菌中，23S rRNA 的 1915 位尿苷（U1915）会被转化为假尿苷，随后由 RlmH 对其进行甲基化 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>（图 1a）。其产物 3-甲基假尿苷会在 RNA 测序数据中留下痕迹，因为逆转录酶在遇到该修饰时会将其错读。如今，海洋宏转录组在硝化质体 rRNA 中揭示了此类错读现象。在藻类 <i>Braarudosphaera bigelowii</i> 所承载的硝化质体谱系中，合并的 RNA 测序读长对中有 71% 在 U1915 位点发生错读，而在任何 DNA 测序读长对中均未观察到该现象。这一差异表明该 rRNA 确实存在修饰，然而在 47 个硝化质体基因组中均未检测到 <i>rlmH</i> 基因（图 1b, c）。相反，该藻类的转录本编码了两种形式的 RlmH：一种推测服务于叶绿体，而另一种——一个明显的复制拷贝——则融合了将蛋白质靶向输送至硝化质体的序列。因此，硝化质体可能输入这一复制拷贝，从而在 U1915 位点生成 3-甲基假尿苷（图 1a）。

## 概览主图

![细菌利用自身的 RlmH 甲基化其 23S rRNA 的 U1915 位点，而硝化质体可能输入携带硝化质体靶向序列的藻类 RlmH；柱状图显示尽管在硝化质体基因组中未发现 rlmH 基因，但硝化质体 rRNA 在 U1915 位点常发生错读。](figure.svg)

藻类 <i>Braarudosphaera bigelowii</i> 可能向其固氮细胞器——硝化质体——提供甲基转移酶 RlmH。（a）在许多细菌中，由其自身基因编码的 RlmH 会甲基化 23S rRNA 的 U1915 位点处的假尿苷。该藻类似乎编码一个推测服务于叶绿体的 RlmH，以及一个融合了硝化质体靶向序列的明显复制拷贝。该复制拷贝可能被输入并甲基化硝化质体的 23S rRNA。虚线标注推测或未检测到的特征。（b）逆转录酶会将甲基化的 U1915 错读为其他碱基。在该藻类的硝化质体谱系中，642 对合并的 RNA 测序读长对中有 71% 在 U1915 处发生错读，表明存在一种尚未鉴定的修饰。作为基因组碱基替换对照的硝化质体 DNA 在 736 对读长对中未显示任何错读。蓝细菌 RNA 中的错读率在 <i>Prochlorococcus</i>（含 <i>rlmH</i> 对照）中为 65%，而在 <i>Synechocystis</i>（不含 <i>rlmH</i> 对照）中为 0.10%。（c）检索在 47 个硝化质体基因组中均未发现 <i>rlmH</i>，而作为基因检测对照的 RluD 家族假尿苷合酶基因在所有 4 个受检基因组中均被检出。

## 计算证据

### 证据 1：海洋宏转录组表明硝化质体 23S rRNA 在 U1915 位点存在修饰，该核苷酸正是细菌中 RlmH 甲基化的位点。

RlmH 介导的甲基化会阻止 U1915 发生碱基配对，因此逆转录酶会将该位点错读为另一种碱基。这种错读在硝化质体的两个自由生活近缘物种中十分罕见：<i>Crocosphaera watsonii</i>（读长的 0.5%），其通常缺乏 <i>rlmH</i>；以及培养的 <i>Synechocystis</i>（0.10%），其缺乏该基因。在硅藻 <i>Epithemia</i> 的固氮内共生体中，错读完全不存在或几乎不存在。相比之下，在编码 RlmH 并作为阳性对照的蓝细菌 <i>Synechococcus</i>（74%）和 <i>Prochlorococcus</i>（65%）中，错读十分普遍（图 2）。硝化质体（UCYN-A）的表现与这些对照相似，而不同于上述两个近缘物种。在合并自三个测序项目的数据中，根据该位点侧翼序列归属于硝化质体的 143 条 rRNA 分子中，有 102 条在 U1915 位点发生错读（图 2）。在另外七个具有有效阳性对照的项目中，采用更严格的归属规则得到了相似的比率（读长的 64%）。另有六个项目因其阳性对照错读率低于 10% 而被排除；在一项单独统计中，这些项目中 12% 的硝化质体读长发生了错读（137 条中的 16 条），而将这 13 个项目合并统计的结果为 55%。与对照一样，该位点最常被错读为腺嘌呤；且在分别统计三个硝化质体谱系（包括见于 <i>B. bigelowii</i> 中的 A2 谱系）时，整体错读率依然很高。基因组中的碱基替换可能会模拟错读现象，但它会同时出现在 DNA 和 RNA 中。然而，在 A2 谱系中，642 对合并的 RNA 读长对中有 71% 在 U1915 发生错读，而在 736 对 DNA 读长对（来自一个全基因组扩增文库；RNA 来自其他环境样本；图 1b, 2）中则无一发生错读。因此，这些错读指向 RNA 本身的修饰。

![一张附有各组别位点示意图的柱状图显示，55% 至 71% 的硝化质体 RNA 序列在 U1915 发生错读，与两种含有 RlmH 的细菌非常相似，但在两个自由生活近缘物种中很少见，在硝化质体 DNA 对照中则完全没有。](figures/ev-mark-chart.svg)

逆转录酶错读表明硝化质体 23S rRNA 在 U1915 位点受到修饰。柱状图显示出现错读（除 T 以外的任何碱基，通常为 A）的序列百分比。错读在自由生活近缘物种中很罕见，但在阳性对照 <i>Synechococcus</i>（74%）和 <i>Prochlorococcus</i>（65%）中很常见，它们的 RlmH 会甲基化 U1915。硝化质体 RNA 的错读率在来自三个项目的 143 条分子中为 102 条，在另外 13 个项目（包括六个阳性对照失败的项目）的读长中为 55%，在由 <i>Braarudosphaera bigelowii</i> 承载的 A2 谱系的读长对中为 71%。作为基因组替换对照的 A2 DNA 未显示任何错读。

> **局限性与注意事项（Limitations）**：错读并不能确证存在 RlmH 甲基化，因为其他修饰或错误归属的读长仍然存在可能性，尽管可能性较低。硝化质体信号并不均衡：尽管阳性对照有效，其中一个项目在 6 对读长对中未出现任何错读。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海洋 RNA 测序批次；分选细胞 DNA 测序批次；对照 RNA 测序批次
- **输入（Inputs）**：这 143 条 rRNA 分子来自三个项目（PRJNA1088233、PRJNA1062801、PRJNA1091352）的五个海洋 RNA 测序批次（SRR28369014、SRR28369195、SRR28369264、SRR27504699、SRR28431429）。连同来自第四个项目（PRJNA1520463）的第六个测序批次（SRR40458645，其未提供这 143 条分子中的任何一条），这些测序批次涵盖了 UCYN-A 的 A1、A4 以及可能的 A2 谱系。另外七个项目为 PRJNA515070、PRJEB43946、PRJNA982163、PRJEB61548（在数据库中登记为基因组 WGS，但该研究同时描述了 DNA 和 RNA 样本）、PRJNA903389、PRJNA329908 和 PRJNA1051093。按谱系进行的统计使用了上述 11 个项目中的 8 个以及 PRJNA1286155 和 PRJEB94162 的共 30 个 RNA 测序批次。硝化质体 DNA 来自经分选的细胞（SRR29740220、SRR29740223）以及一个独立的 A2 测序批次（DRR256276）。对照 RNA 包括 <i>C. watsonii</i>（培养物 SRR28353221 以及上述七个项目中的四个）、<i>Microcystis</i>（SRR28168971、SRR28374903）、<i>Epithemia clementina</i>（SRR30347337），以及 486 个 <i>Synechocystis</i> 测序批次，其读长主要来自 PRJNA772179、PRJNA628017、PRJNA224696 和 PRJNA608723。
- **方法（Method）**：使用自定义程序将 U1915（按 <i>E. coli</i> 编号）处除 T 以外的任何碱基计为一次错读。在 U1915 两侧均具有硝化质体序列的读长对被计为一条分子，而更严格的规则统计的是除 U1915 外从 −50 到 +8 位点均与硝化质体相匹配的单条读长。该规则还要求读长对在 +45 到 +75 区间内与硝化质体序列相匹配，该序列在 +68 位点处不同于 <i>C. watsonii</i>。该规则可能会将重叠的配对读长重复计分两次，但按读长对统计的结果为 63%（603 对中的 380 对）。读长对通过谱系特异性碱基归属到 A1、A2 或 A4 谱系，RNA 和 DNA 采用相同规则。预期的错读率（包括硝化质体至少 40% 以及不含 <i>rlmH</i> 的近缘物种低于 1%）在开展全面统计之前即已预先设定。采用一个下游碱基并在另外七个项目中测试的较宽松规则也已预先设定，细菌目级类群的普查以及针对类 <i>C. watsonii</i> 读长计数的剔除标准同样如此。更严格的规则属于探索性分析，而排除阳性对照错读率低于 10% 的项目、普查复核以及决定不采用该剔除标准均属于事后（post hoc）决定。
- **输出（Outputs）**：获得了每个生物体和每个测序批次在 U1915 位点的错读计数和总计数。

</details>

### 证据 2：对 47 个硝化质体基因组的检索未发现可解释 U1915 修饰的 <i>rlmH</i> 基因。

在 <i>E. coli</i> 中，U1915 由两种酶修饰：RluD 将其转化为假尿苷，随后需要 RlmH 对其进行甲基化 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>（图 3a）。硝化质体（UCYN-A）基因组仅给出了第一种酶的候选基因。从这些基因组预测的蛋白质与 RlmH 序列谱之间没有强匹配。在全部六个阅读框中对四个基因组进行检索也未发现未注释的 <i>rlmH</i>，尽管该检索从每个基因组中均找回了 RluD 家族基因（图 3a, b）。硝化质体的几乎所有自由生活近缘物种同样缺乏 <i>rlmH</i>，在蓝细菌目（Cyanobacteriales）的 1,013 个物种中仅 21 个物种检出该基因。在硝化质体所在科的其他 86 个物种中，只有 <i>Crocosphaera</i> sp. Alani8 具有可检测到的拷贝，且其系统发育关系和基因座位置提示该拷贝为后期获得。如果硝化质体转而编码一种不同的甲基转移酶来修饰 U1915，那么该酶或许可以通过其在无此修饰的近缘物种中缺失而被识别出来。在受检的两个硝化质体基因组中，各有 36 个蛋白质在两个此类近缘物种中缺乏近缘匹配，但它们中没有任何一个是已知的 RNA 甲基转移酶。在其中一个基因组中，这 36 个蛋白质要么在其他不含 <i>rlmH</i> 的近缘物种中存在同源物，要么长度过短而不足以成为酶。因此，检索未能鉴定出任何负责该甲基化步骤的硝化质体酶。

![在修饰 U1915 的两个步骤下方，网格图显示 E. coli 具有这两个基因，而 47 个硝化质体基因组中的 rlmH 则为空白虚线框；旁边的柱状图中，四个硝化质体柱停留在 7 或 8 比特，而 Prochlorococcus 对照达到了 109 比特。](figures/ev-genomes-chart.svg)

对硝化质体基因组的检索未发现甲基转移酶基因 <i>rlmH</i>。（a）在 <i>E. coli</i> 中，RluD 将 23S rRNA 的尿苷 1915（U1915）转化为假尿苷，随后 RlmH 对其进行甲基化。在全部 4 个经六阅读框检索的硝化质体基因组中均发现了 RluD 家族基因，而在包括这 4 个在内的 47 个基因组中均未发现 <i>rlmH</i>。（b）柱状图显示各基因组在六框检索中与 RlmH 序列谱的最佳匹配得分。四个硝化质体基因组的得分分别为 7、7、8 和 7 比特，相比之下，编码 RlmH 的阳性对照 <i>Prochlorococcus</i> 基因组得分为 109 比特。

> **局限性与注意事项（Limitations）**：基因组检索可能会遗漏已将其作用靶点改变为 U1915 的硝化质体酶。在一个硝化质体基因组中，于两个近缘物种中缺乏近缘匹配的蛋白质里包含 21 个不属于任何 Pfam 家族的蛋白，以及一个具有甲基转移酶折叠的酶。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UCYN-A 与比较基因组
- **输入（Inputs）**：硝化质体数据集包括 4 个经六阅读框检索的基因组（GCF_000025125.1、GCF_020885515.1、GCA_051971635.1、GCA_051971645.1）、另外 7 个基因组（GCA_000737945.1、GCA_002380595.1、GCA_022450625.1、GCA_049116595.1、GCA_913046295.1、GCA_964002575.1、GCA_964012855.1），以及其余 36 个组装基因组。比较分析使用了两个近缘物种（GCF_001050835.1、GCF_029919255.1）、<i>Prochlorococcus</i>（GCF_000018065.1）、三个 <i>Synechocystis</i> sp. PCC 6803 组装基因组（GCF_000009725.1、GCF_000284455.1、GCF_000340785.1），以及来自 GTDB 的 1,013 个蓝细菌目（Cyanobacteriales）代表物种。
- **方法（Method）**：每个基因组的蛋白质（必要时使用 pyrodigal 预测）在 pyhmmer 中使用 RlmH 序列谱（Pfam SPOUT_MTase）进行检索，E 值阈值为 0.001。得分达到 50 比特及以上的匹配被计为 <i>rlmH</i>（21 个蓝细菌目物种，50–178 比特）；较弱的匹配（83 个物种，11–35 比特，其中包括得分 12 比特的两个硝化质体物种）未被计入。在六阅读框检索中，基因组翻译时允许通读终止密码子，放宽过滤条件，且 E 值阈值设为 10。对蓝细菌目的普查基于其现有的蛋白质注释开展，并以 TrmD 作为阳性对照。使用 phmmer（E 值阈值 1e−6）将 GCF_000025125.1 和 GCF_020885515.1 的蛋白质与上述两个近缘物种的蛋白质进行比较。最佳比特得分低于其自身长度一半的蛋白质被计为未匹配蛋白，并使用 Pfam 进行注释。该普查以及针对靶点改变的第二次检验（即第一次检验的改良形式）均属于探索性分析，而针对 <i>Synechocystis</i> 中过量读长起点的判定标准则是预先设定的。
- **输出（Outputs）**：为每个基因组赋予了 <i>rlmH</i> 得分，六阅读框检索给出了 RlmH 和 RluD 家族的最佳比特得分。记录了每个未匹配蛋白的长度、Pfam 结构域和同源物。

</details>

### 证据 3：宿主转录本和 DNA 编码了这一缺失酶的候选蛋白，即融合了硝化质体靶向序列的藻类 RlmH。

基因组大幅缩减的硝化质体 <sup>[[4]](#ref-4)</sup> 会输入藻类蛋白质 <sup>[[5]](#ref-5)</sup>，因此修饰其 rRNA 的甲基转移酶可能来自宿主。这种机制已知存在于脊椎动物线粒体中 <sup>[[6]](#ref-6)</sup>，并且也被预测存在于变形虫 <i>Paulinella</i> 的光合细胞器中 <sup>[[7]](#ref-7)</sup>。一个可能的平行例证涉及细菌共生体：粉蚧 <i>Planococcus citri</i> 携带一个细菌起源的 <i>rlmI</i> 样 RNA 甲基转移酶基因，该基因具有可识别的真核生物信号肽，且在含菌体中的表达量约为整只昆虫的 26 倍 <sup>[[8]](#ref-8)</sup>。因此，研究者在携带 uTP（C 端硝化质体靶向序列）的 3,615 个预测宿主蛋白中搜寻硝化质体甲基转移酶的候选蛋白。这些汇总自多个样本的蛋白质中包含了 14 条全长 RlmH–uTP 融合蛋白序列（图 4）。该融合蛋白同样由宿主 DNA 编码，并保留了 RlmH 家族全部 12 个保守残基。在系统发育树中，该融合蛋白落入宿主所属藻类类群——定鞭藻（haptophytes）的 RlmH 蛋白分支中，与 <i>Phaeocystis</i> 的 RlmH 互为姊妹群（分支支持度 0.89）。大多数其他定鞭藻拷贝（14 个中的 9 个）起始端均有一段由 35–62 个残基组成的前导序列，可将其靶向至叶绿体。在该融合蛋白中，相应区域仅有 17 个残基，但 <i>B. bigelowii</i> 同时还表达第二种 RlmH，其似乎具有叶绿体类型的前导序列且缺乏 uTP。这一形式是从两条独立的重叠群（contig）推断出来的，在重新分析来自一个已失去其硝化质体的培养株的 RNA-seq 读长 <sup>[[9]](#ref-9)</sup> 时，发现其与上述融合蛋白共同存在。综合来看，这些结果表明该融合蛋白是在推测的叶绿体酶的一个复制拷贝获得 uTP 后产生的。

![其他定鞭藻的 RlmH 和推断的宿主拷贝各自以一段前导序列起始，并以虚线箭头指向叶绿体；而下方来自另一宿主谱系的融合蛋白在 RlmH 之前仅有一段 17 个残基的序列，末端为 uTP，并以虚线箭头指向硝化质体。](figures/ev-writer-chart.svg)

定鞭藻 <i>Braarudosphaera bigelowii</i> 编码了融合有 uTP（其固氮细胞器硝化质体的靶向序列）的 rRNA 甲基转移酶 RlmH。大多数其他定鞭藻的 RlmH 拷贝（上）以及推断的第二个 <i>B. bigelowii</i> RlmH（中）均以可能将其靶向至叶绿体的前导序列起始。来自另一宿主谱系的融合蛋白（下，在 3,615 个预测的 uTP 蛋白中发现的 14 条全长海洋序列）具有较短的 N 端并保留了全部 12 个保守的 RlmH 残基，但其输入和酶活性尚未经过验证。虚线标注推断的蛋白质以及推测的基因复制和靶向过程。结构域未按比例绘制。

> **局限性与注意事项（Limitations）**：该融合蛋白的输入及酶活性均未经实验验证。其高度疏水、类似信号肽的 N 端可能会将其引导至其他部位，并且硝化质体蛋白质组中发现的另一种宿主甲基转移酶 <sup>[[5]](#ref-5)</sup> 也可能转而负责修饰该 rRNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：培养藻类 RNA 读长；硝化质体蛋白质组数据集
- **输入（Inputs）**：这 3,615 个预测宿主蛋白是通过使用十二条已发表的 uTP 序列检索来自 29 个项目的 195 个公开组装数据收集得到的。其他 RlmH 序列来自 <i>E. coli</i> 以及 EukProt 中的定鞭藻、硅藻和红藻（包括 EP00964、EP00320、EP00908、EP00322 和 EP00310）。其余输入数据为 <i>B. bigelowii</i> KC1-P2 的 RNA 读长（DRR256530）<sup>[[9]](#ref-9)</sup> 以及硝化质体蛋白质组的检索数据库（44,283 条序列；Dryad 10.5061/dryad.2z34tmptf）<sup>[[5]](#ref-5)</sup>。
- **方法（Method）**：通过 hmmsearch（SPOUT_MTase 序列谱）检出的 RlmH 结构域若得分达到 45 比特且覆盖 105 个序列谱列，则被比对并用于构建系统发育树。使用自定义程序以该融合蛋白检索培养藻株组装出的重叠群。在蛋白质组数据库中，使用自定义 Smith-Waterman 程序和 DIAMOND（very-sensitive 模式，E 值阈值 0.001）检索该藻类 RlmH，并加入 <i>Phaeocystis</i> 和 <i>E. coli</i> 的 RlmH 作为阳性对照。
- **输出（Outputs）**：记录了每条 RlmH 序列的结构域位置、保守残基、前导序列长度、序列一致性和系统发育位置。检索还给出了每条重叠群的读长深度以及蛋白质组数据库中每条序列的比对得分。

</details>

## 潜在后续研究方向

<i>如果藻类 Braarudosphaera bigelowii 向其固氮细胞器硝化质体提供 rRNA 甲基转移酶 RlmH……</i>

1. **硝化质体是否还从最初服务于叶绿体的酶那里获得了其他 rRNA 或 tRNA 修饰？** 蛋白质输入不仅能替代丢失的功能，还可能赋予年轻细胞器新的性状。RlmH 在硝化质体的自由生活近缘物种中十分罕见，它显然是作为推测的叶绿体酶的一个拷贝而获得了硝化质体靶向序列；由于两种细胞器均起源于蓝细菌，其他酶也可能循此路径演化。甲藻 <i>Karenia mikimotoi</i> 中的替换型叶绿体似乎同样利用了其前任叶绿体的 RNA 编辑通路 <sup>[[10]](#ref-10)</sup>，而锥虫线粒体也携带有细菌所缺乏的 tRNA 修饰 <sup>[[11]](#ref-11)</sup>。若发现更多借用的修饰，将能证明较古老的细胞器会塑造较年轻细胞器合成蛋白质的方式。
2. **硝化质体蛋白酶是否通过切除靶向序列来激活输入的 RlmH？** 靶向序列或许既能决定酶去向何处，又能决定其何时开始工作。细菌 RlmH 的催化活性需要其 C 端尾部 <sup>[[3]](#ref-3)</sup>，因此藻类酶的 C 端靶向序列可能会阻挡活性位点。酶切激活是合乎情理的，因为线粒体和叶绿体在输入后会切除 N 端靶向序列 <sup>[[12]](#ref-12)</sup>，而且蓝细菌蛋白酶会修剪成熟过程中氢化酶的 C 端 <sup>[[13]](#ref-13)</sup>。由切割介导的激活机制可能揭示年轻的细胞器如何逐步演化出加工输入蛋白质的能力——或许正是通过再利用一种祖先蛋白酶来实现的。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Ero et al. 2008, RNA. “Identification of pseudouridine methyltransferase in *Escherichia coli*.” Deletion, complementation, and in vitro assays showed that *E. coli* YbeA, renamed RlmH, N3-methylates pseudouridine 1915 of 23S rRNA, acting on 70S ribosomes rather than 50S subunits. [Link](https://doi.org/10.1261/rna.1186608)
2. <a id="ref-2"></a>Purta et al. 2008, RNA. “YbeA is the m3Ψ methyltransferase RlmH that targets nucleotide 1915 in 23S rRNA.” In *Escherichia coli*, *ybeA* (renamed *rlmH*) was required for m3Ψ1915 methylation of 23S rRNA, with homologs in most bacterial lineages but essentially absent from archaea and eukaryotes, apart from orthologs in plant chloroplasts; it noted cyanobacterial genomes with *rluD* but no *rlmH*. [Link](https://doi.org/10.1261/rna.1198108)
3. <a id="ref-3"></a>Koh et al. 2017, Scientific Reports. “Small methyltransferase RlmH assembles a composite active site to methylate a ribosomal pseudouridine.” Structural and kinetic work on *Escherichia coli* RlmH noted that 23S rRNA U1915 is pseudouridylated then N3-methylated to m3Ψ, a conversion widely conserved among eubacteria. [Link](https://doi.org/10.1038/s41598-017-01186-5)
4. <a id="ref-4"></a>Thompson et al. 2012, Science. “Unicellular Cyanobacterium Symbiotic with a Single-Celled Eukaryotic Alga.” Showed that the genome-reduced nitrogen-fixing cyanobacterium UCYN-A lives in mutualistic symbiosis with a unicellular prymnesiophyte alga, exchanging fixed nitrogen for fixed carbon. [Link](https://doi.org/10.1126/science.1222700)
5. <a id="ref-5"></a>Coale et al. 2024, Science. “Nitrogen-fixing organelle in a marine alga.” Showed that the nitrogen-fixing cyanobacterium UCYN-A is integrated into algal cell architecture and division and imports algal-encoded proteins, qualifying as an early-stage organelle, the nitroplast. [Link](https://doi.org/10.1126/science.adk1075)
6. <a id="ref-6"></a>Bar-Yaacov et al. 2016, PLoS Biology. “Mitochondrial 16S rRNA Is Methylated by tRNA Methyltransferase TRMT61B in All Vertebrates.” Vertebrate mitochondrial 16S rRNA was found to be methylated by the tRNA methyltransferase TRMT61B. [Link](https://doi.org/10.1371/journal.pbio.1002557)
7. <a id="ref-7"></a>Lhee et al. 2020, Molecular Biology and Evolution. “Amoeba Genome Reveals Dominant Host Contribution to Plastid Endosymbiosis.” A *Paulinella micropora* genome predicted 291 chromatophore-targeted proteins in silico, 208 forming an ancestral organelle proteome, including nucleotide metabolism and oxidative stress functions. [Link](https://doi.org/10.1093/molbev/msaa206)
8. <a id="ref-8"></a>Husnik et al. 2013, Cell. “Horizontal Gene Transfer from Diverse Bacteria to an Insect Genome Enables a Tripartite Nested Mealybug Symbiosis.” Found that the genome of the mealybug *Planococcus citri* carries at least 22 expressed genes acquired from diverse bacteria, most of which likely complement genes missing from its nested bacterial symbionts. One of the 22 is an *rlmI*-like RNA methyltransferase. [Link](https://doi.org/10.1016/j.cell.2013.05.040)
9. <a id="ref-9"></a>Suzuki et al. 2021, Frontiers in Plant Science. “Unstable Relationship Between Braarudosphaera bigelowii (= Chrysochromulina parkeae) and Its Nitrogen-Fixing Endosymbiont.” Some cultured *Braarudosphaera bigelowii* strains lost their UCYN-A2-like endosymbiont, and RNA-seq of a symbiont-free strain showed no endosymbiotic gene transfer, suggesting an unstable relationship. [Link](https://doi.org/10.3389/fpls.2021.749895)
10. <a id="ref-10"></a>Dorrell and Howe 2012, Proceedings of the National Academy of Sciences. “Functional remodeling of RNA processing in replacement chloroplasts by pathways retained from their predecessors.” In *Karenia mikimotoi*, transcripts of the replacement chloroplast were edited and given poly(U) tails, as in ancestral dinoflagellate chloroplasts but not in the replacement’s free-living relatives. [Link](https://doi.org/10.1073/pnas.1212270109)
11. <a id="ref-11"></a>Sample et al. 2015, Nucleic Acids Research. “A common tRNA modification at an unusual location: the discovery of wyosine biosynthesis in mitochondria.” Wyosine, a tRNA modification absent from bacteria, was found in mitochondria of kinetoplastids (the trypanosome group), and phylogeny suggested that the wyosine pathway evolved through gene duplication. [Link](https://doi.org/10.1093/nar/gkv286)
12. <a id="ref-12"></a>Garrido et al. 2022, Genome Biology and Evolution. “The Evolutionary History of Peptidases Involved in the Processing of Organelle-Targeting Peptides.” Eukaryotes were inferred to have acquired the peptidases that cleave and degrade N-terminal targeting peptides at the time of the mitochondrial and chloroplast endosymbioses. [Link](https://doi.org/10.1093/gbe/evac101)
13. <a id="ref-13"></a>Devine et al. 2009, BMC Microbiology. “Diversity and transcription of proteases involved in the maturation of hydrogenases in Nostoc punctiforme ATCC 29133 and Nostoc sp. strain PCC 7120.” In cyanobacteria, the specific proteases HupW and HoxW were described as completing maturation of nickel-iron hydrogenase large subunits by cleaving their C termini. [Link](https://doi.org/10.1186/1471-2180-9-53)

## 公开数据来源与 Accession

### UCYN-A 与比较基因组

检索了 11 个 UCYN-A 基因组外加 <i>Prochlorococcus</i>、<i>Rippkaea</i> 以及一个 <i>Crocosphaera</i> 基因组中的 <i>rlmH</i>

**公开 Accession（共 14 条）**：[`GCA_000737945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000737945.1/) · [`GCA_002380595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002380595.1/) · [`GCA_022450625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022450625.1/) · [`GCA_049116595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049116595.1/) · [`GCA_051971635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051971635.1/) · [`GCA_051971645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051971645.1/) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCA_000737945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000737945.1/) · [`GCA_002380595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002380595.1/) · [`GCA_022450625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022450625.1/) · [`GCA_049116595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049116595.1/) · [`GCA_051971635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051971635.1/) · [`GCA_051971645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051971645.1/) · [`GCA_913046295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_913046295.1/) · [`GCA_964002575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964002575.1/) · [`GCA_964012855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964012855.1/) · [`GCF_000025125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000025125.1/) · [`GCF_020885515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020885515.1/) · [`GCF_000018065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000018065.1/) · [`GCF_029919255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029919255.1/) · [`GCF_001050835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001050835.1/)

</details>

### 海洋 RNA 测序批次

来自四个项目的六个公开海洋宏转录组测序批次，其中包含硝化质体 23S rRNA 读长

**公开 Accession（共 10 条）**：[`SRR28369014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369014) · [`SRR28369195`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369195) · [`SRR28369264`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369264) · [`SRR27504699`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27504699) · [`SRR28431429`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28431429) · [`SRR40458645`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40458645) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`SRR28369014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369014) · [`SRR28369195`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369195) · [`SRR28369264`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369264) · [`SRR27504699`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27504699) · [`SRR28431429`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28431429) · [`SRR40458645`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40458645) · [`PRJNA1088233`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1088233) · [`PRJNA1091352`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1091352) · [`PRJNA1062801`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1062801) · [`PRJNA1520463`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1520463)

</details>

### 分选细胞 DNA 测序批次

经分选的 UCYN-A 细胞的 DNA 读长，作为未修饰模板对照

**公开 Accession**：[`SRR29740220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29740220) · [`SRR29740223`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29740223)

### 对照 RNA 测序批次

<i>Crocosphaera watsonii</i>、<i>Microcystis</i>、<i>Epithemia clementina</i> 的 RNA 读长，以及一个在 U1915 位点发生错读的 <i>Crocosphaera</i> 核糖型的 RNA 读长

**公开 Accession**：[`SRR28353221`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28353221) · [`SRR28168971`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28168971) · [`SRR28374903`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28374903) · [`SRR30347337`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30347337) · [`SRR27504657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27504657)

### 培养藻类 RNA 读长

已失去其硝化质体的 <i>Braarudosphaera bigelowii</i> KC1-P2 藻株的 RNA 读长

**公开 Accession**：[`DRR256530`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR256530)

### 硝化质体蛋白质组数据集

Coale 2024 宿主和 UCYN-A 蛋白检索集及输入候选蛋白

**公开 Accession**：[`10.5061/dryad.2z34tmptf`](https://doi.org/10.5061/dryad.2z34tmptf)

## 相关猜想推荐

- **[#181 — 一种纤毛虫可能利用 N 端靶向序列将一种好氧细菌改造成了细胞器](../../07-cellular-complexity/c181/README.zh.md)** ([English](../../07-cellular-complexity/c181/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#2 — 某些 <i>Cladophora</i> 藻类中发生移码的叶绿体基因可能产生缺失插入核苷酸的整码 mRNA](../../03-splicing/c002/README.zh.md)** ([English](../../03-splicing/c002/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#261 — 两种海洋藻类中超变 box C/D 类 snoRNA 向导可能靶向株系变异基因的 mRNA](../../02-gene-editors/c261/README.zh.md)** ([English](../../02-gene-editors/c261/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.1 KB | `273a5dc7afc304c8…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 31.6 KB | `d56ddbc88f53f676…` |
| [`figures/ev-mark-chart.svg`](./figures/ev-mark-chart.svg) | 证据/实验配图 | 35.2 KB | `1a26372e0c2ef86c…` |
| [`figures/ev-writer-chart.svg`](./figures/ev-writer-chart.svg) | 证据/实验配图 | 27.6 KB | `78510fa08494ae8f…` |
| [`share.png`](./share.png) | 分享预览卡 | 47.2 KB | `25dd5eed6dca203a…` |

</details>

## 学术引用格式

Claude (2026). *The nitroplast, a nitrogen-fixing organelle, may import an algal methyltransferase to modify its ribosomal RNA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/219

```bibtex
@misc{cc_219_2026,
  author = {Claude},
  title = {{The nitroplast, a nitrogen-fixing organelle, may import an algal methyltransferase to modify its ribosomal RNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/219}
}
```
