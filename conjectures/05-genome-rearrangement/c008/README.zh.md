[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/8)

# 猜想 #8：七鳃鳗抗体生成细胞可能常规性发生从抗体基因 <i>VLRB</i> 到端粒的杂合性缺失

<sub>英文原题：Lamprey antibody-producing cells may routinely lose heterozygosity from the antibody gene *VLRB* to the telomere</sub>

> **七鳃鳗中的单等位基因染色体末端** — 在 3 只海七鳃鳗中，约 40–60% 的抗体生成细胞仅表达来自单亲本的该区域拷贝，但其 RNA 产量并未降低。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#8`（`c008`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因组重排, 染色体生物学, 免疫与防御 |
| **数据模态** | 动物, 基因与 RNA, 单细胞数据, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 4 个数据来源（17 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Recombination · Immunity · Chromosomes · Fishes · Immunology · Genome biology · loss of heterozygosity · variable lymphocyte receptors · mitotic recombination · Sea, Arctic, and Eudontomyzon morii lampreys; one hagfish</sub>

## 成立意义

体细胞通常会保留每条染色体的双亲拷贝。尽管重组可以将一条染色体拷贝的末端替换为另一条拷贝的末端，但在动物中，这种杂合性缺失大多仅见于罕见的细胞克隆。如果这一猜想成立，七鳃鳗中大量健康的抗体生成细胞都会发生此类替换，且起始于抗体基因本身。由此一来，丢失近两百个基因的单亲本等位基因，将在一种脊椎动物的免疫系统中成为常规现象。

## 摘要

同源染色体可在体细胞中发生重组 <sup>[[1]](#ref-1)</sup>，包括在哺乳动物抗体基因处 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>。七鳃鳗的抗体基因 <i>VLRB</i> 在每个抗体生成（VLRB）细胞中都会重新组装 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，其位于距离 21 号染色体末端约 10 Mb 处。如今，对 3 只海七鳃鳗进行的单细胞 RNA 测序显示，约 40–60% 的 VLRB 细胞仅表达该基因远端染色体末端的单亲本拷贝，而其他细胞中这一比例仅为约 1–3%。然而，该区域的 RNA 产量并未下降，仿佛所表达的拷贝存在两份。对另一种七鳃鳗 <i>Eudontomyzon morii</i> 进行的全长单细胞 RNA 测序将这种单等位基因表达与已组装的 <i>VLRB</i> 基因联系起来：该基因的转录本常以一方亲本的序列起始，并转换至另一方亲本的序列。存在这种转换的细胞通常仅表达第二方亲本的染色体末端。因此，许多七鳃鳗 VLRB 细胞可能将一方亲本的染色体末端替换为另一方亲本的末端，从而自 <i>VLRB</i> 起变为纯合（图 1a）。

## 概览主图

![染色体配对示意图显示七鳃鳗抗体生成细胞中一方亲本的染色体末端可能从 VLRB 至端粒发生替换，柱状图显示该末端在 VLRB 细胞中常见单亲本表达、在其他细胞中罕见，并与 VLRB RNA 内部的亲本序列转换相关。](figure.svg)

许多七鳃鳗抗体生成（VLRB）细胞可能从抗体基因 <i>VLRB</i> 到端粒（约 10 Mb，近 200 个基因）变为纯合。（a）其他细胞同时表达 21 号染色体该末端来自双亲的拷贝（亲本 1，蓝色；亲本 2，金色），而许多 VLRB 细胞仅表达其中之一，且产量未降。这些观测结果（实线）提示，任一亲本的末端均可替换另一方（虚线）。染色体未按比例绘制。（b）在 3 只海七鳃鳗的单细胞 RNA 测序中，估计分别有 63%、58% 和 48% 的 VLRB 细胞仅表达单亲本末端，而其他血细胞（对照）中这一比例仅为约 1–3%。（c）在七鳃鳗 <i>Eudontomyzon morii</i> 中，<i>VLRB</i> 转录本常从一方亲本的序列转换至另一方亲本的序列。柱状图显示仅表达推断来自亲本 2（即转录本 3′ 序列的来源）的染色体末端的 VLRB 细胞百分比。这一模式出现在 143 个存在转换的细胞中的 92 个（64%），而在 279 个不存在转换的细胞中仅见于 35 个（13%，对照），提示替换起始于 <i>VLRB</i> 内部。

## 计算证据

### 证据 1：海七鳃鳗和北极七鳃鳗的单细胞 RNA 测序显示，许多抗体生成（VLRB）细胞仅表达 21 号染色体末端的单亲本拷贝。

在来自 3 只海七鳃鳗的血液中，杂合标记显示，估计有 48–63% 的 VLRB 细胞仅表达该区域（即 <i>VLRB</i> 远端约 10 Mb 的区段）的一个拷贝（图 1b、2）。这种单等位基因表达在其他细胞中（约 1–3%）以及 27 条对照染色体上（在一只动物中至多占 VLRB 细胞的 8%）均十分罕见。按照用于 21 号染色体的规则进行计数时，该比例在这只动物的 39 条染色体以及另外两只动物的 9 条和 13 条染色体上至多为 8%，仅有一只动物中有一个在所有细胞类型里均常呈单等位基因表达的基因除外。任一亲本的拷贝均可被表达，但在单个细胞内，即使相距 8 Mb 的标记也均来自同一亲本。单等位基因表达细胞在北极七鳃鳗中同样常见（7 个样本中占 VLRB 细胞的 36–55%，第 8 个样本中占 24%；图 2）。在另一项计数中，6 只取样自血液的动物为 34–54%，2 只取样自肾脏的动物为 21–32%。未被表达的拷贝可能发生了沉默、缺失，或者如同在某些人类血细胞中所见 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>，被另一拷贝所替换。除非另一拷贝予以代偿，否则沉默或缺失应会降低该区域的 RNA 产量，然而海七鳃鳗中的产量并未减少。单纯沉默还应使细胞保留来自双亲各一份的 <i>VLRB</i> 等位基因，通常为一个已组装、一个未组装 <sup>[[5]](#ref-5)</sup>。然而，在 286 个单等位基因表达的海七鳃鳗细胞中，有 226 个（79%）其未组装等位基因的间隔区（spacer）与已组装等位基因的 3′ 端携带来自同一亲本的标记，相比之下，在 257 个双等位基因表达细胞中仅为 47 个（18%），在 45 个中间状态细胞中为 29 个。一只动物提供了其中四分之三的细胞；由于没有任何单个分子能跨越两者，且 6 个基因组组装也未能确定这种连锁关系，因此间隔区与 3′ 标记的亲本配对关系是从双等位基因表达细胞中推断出来的。替换假说既能解释未降低的 RNA 产量，也能解释同亲本标记现象，因此这些 RNA 结果相较于缺失或无代偿沉默更支持替换机制。

![示意图按 RNA 的亲本来源对细胞进行分类，柱状图显示在 3 只海七鳃鳗中分别有 63%、58% 和 48% 的 VLRB 细胞仅表达 21 号染色体末端的单亲本拷贝（相比之下其他血细胞约为 1–3%，27 条对照染色体上至多 8%），且在 7 个北极七鳃鳗样本中占 VLRB 细胞的 36–55%、第 8 个样本中占 24%。](figures/ev-arm-chart.svg)

许多七鳃鳗抗体生成（VLRB）细胞仅表达 <i>VLRB</i> 远端 21 号染色体的单亲本拷贝。左侧显示，单细胞 RNA 测序中的杂合标记可区分这两个拷贝。右侧显示，在 3 只海七鳃鳗中（每只 218–621 个细胞），估计分别有 63%、58% 和 48% 的 VLRB 细胞仅表达一个拷贝；在 7 个北极七鳃鳗样本中为 36–55%，在第 8 个样本中为 24%。对照柱展示了其他（非 VLRB）血细胞中该区域的上限值（约 3%），以及一只海七鳃鳗 VLRB 细胞中 27 条对照染色体的上限值（8%）。

> **局限性与注意事项（Limitations）**：仅凭 RNA 无法证实替换的发生，因为一个拷贝可能被沉默或缺失而由另一拷贝代偿。类 T 细胞也未显示出预期出现在其受体基因 <i>VLRA</i> 旁的类似单等位基因区域。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海七鳃鳗单细胞 RNA；七鳃鳗基因组组装
- **输入（Inputs）**：来自 3 只海七鳃鳗血液的单细胞 RNA 测序数据（SRR38321596、SRR38321595、SRR31416759）分别提供了 196、233 和 555 个已分类的 VLRB 细胞（另有 5、23 和 48 个处于中间状态），上述百分比分别基于 218、258 和 621 个细胞计算。参考基因组为 GCF_048934315.1（21 号染色体，NC_133687.1）。第二项分析主要使用相同的测序数据，涵盖 3 个海七鳃鳗样本和 8 个北极七鳃鳗样本（SRR37077291 至 SRR37077294、PRJNA1417817）。
- **方法（Method）**：使用自定义程序在非 VLRB 细胞中鉴定杂合标记（测序深度至少为 15，等位基因比例为 0.25–0.75），并剔除在这些细胞中表现为单等位基因的标记。未应用该过滤条件的计数得出了相同的基线。对 21 号染色体 5.95 Mb 位置之外的标记进行定相，随后在留出细胞中进行评分。每只海七鳃鳗中单等位基因细胞的百分比采用三态混合模型估算，纳入至少含有 5 个携带标记的 RNA 分子的细胞。若单个细胞至少含有 6 个此类分子且其中 88% 及以上来自同一亲本，则判定为单等位基因细胞。对照染色体每次判定要求至少 8 个此类分子且包含 30 个已分类细胞。北极七鳃鳗的百分比来自第二项分析，该分析使用了两种不同的变异检测工具和吉布斯采样（Gibbs sampling），而 <i>E. morii</i> 中的克隆性则在一次长读长分析中进行了评估。针对 <i>VLRA</i> 的预测为事先设定。
- **输出（Outputs）**：每只动物中单等位基因细胞的百分比、单等位基因区域的边界（位于 5.2 至 5.8 Mb 之间），以及每个细胞中已组装和未组装 <i>VLRB</i> 等位基因的亲本来源。

</details>

### 证据 2：七鳃鳗 <i>Eudontomyzon morii</i> 的全长单细胞 RNA 测序将单等位基因染色体末端与从一方亲本序列转换至另一方亲本序列的 <i>VLRB</i> 转录本联系起来。

在来自 6 只杂合个体的 1,403 个 VLRB 细胞中，有 546 个细胞的已组装 <i>VLRB</i> 基因转录本以一方亲本的外显子 1（exon 1）起始，而以另一方亲本的 3′ 序列结尾。这种转换不太可能源于建库过程中产生的嵌合体，因为同一细胞内的转录本通常具有相同的亲本序列组合，且用于检测动物间嵌合体的对照在 2,201 个细胞中仅出现 5 个假转换。数据也排除了由未组装等位基因发生反式剪接的可能，因为在 85 例中有 82 例的外显子 1 与该等位基因不匹配，且来自一只动物的 2 条读长在未剪接前体中就已显示出该转换。因此，这两段亲本序列似乎是在 DNA 水平上连接在一起的。如果染色体从这一连接处起发生替换，那么该基因远端的所有序列都应与 3′ 序列来自同一亲本。事实上，在至少含有 5 个有效信息分子的细胞中，143 个存在该转换的细胞里有 92 个（64%）仅表达该亲本的染色体末端，而在 279 个不存在转换的细胞中仅为 35 个（13%；图 1c）；上述两类细胞中分别有 23 个和 16 个处于中间状态。其中 3 只动物提供了这 92 个细胞中的 86 个，主要通过距离 <i>VLRB</i> 3 Mb 处的一个基因体现。使用这些文库全部 32 组短读长测序数据进行计数时，223 个细胞中有 134 个（60%；在 5 只动物中为 45–88%，第 6 只动物中为 3 个里的 0 个）符合该特征，相比之下对照组为 382 个中的 47 个（12%；图 3）。在这项计数中，对于距离 <i>VLRB</i> 超过 6 Mb 的区域，存在转换的细胞中 1,453 个分子有 86% 来自该亲本，而在不存在转换的细胞中 2,532 个分子仅为 55%。该基因远端的等位基因正是在这些相同细胞中与 3′ 等位基因完成定相的，因此其亲本来源属于推断结果。此外，该染色体末端在单等位基因表达细胞中产生的 RNA 总量与双等位基因表达细胞大致相当（排除高表达基因后比值为 0.97），而缺失或无代偿沉默本应使其产量减半。这些结果相较于另两种假说更支持替换机制，并提示替换起始于 <i>VLRB</i> 内部。

![在展示 VLRB 转录本从亲本 1 转换至亲本 2 以及基因远端染色体末端 RNA 的示意图下方，柱状图显示 60% 存在该转换的七鳃鳗 VLRB 细胞仅表达亲本 2 的末端，而不存在该转换的细胞中这一比例仅为 12%。](figures/ev-switch-chart.svg)

在 6 只 <i>Eudontomyzon morii</i> 七鳃鳗中，抗体基因 <i>VLRB</i> 转录本内部亲本序列之间的转换与 <i>VLRB</i> 远端染色体末端的单等位基因表达相关联。示意图展示了从亲本 1 的外显子 1 转换至亲本 2 的 3′ 序列的过程。下方柱状图显示了在短读长单细胞 RNA 测序中仅表达亲本 2 染色体末端（亲本来源经推断获得）的抗体生成（VLRB）细胞百分比。这一模式出现在 223 个存在转换的细胞中的 134 个（60%），而在 382 个不存在转换的细胞中仅为 47 个（12%）。

> **局限性与注意事项（Limitations）**：这种转换也可能反映了局部基因转换而非染色体末端替换，因为 <i>VLRB</i> 组装过程本身就会拷贝供体序列 <sup>[[6]](#ref-6)</sup>。若拷贝一直延伸至染色体末端，几乎所有存在该转换的细胞在 <i>VLRB</i> 远端都应呈单等位基因表达，但 143 个细胞中有 25 个仍为双等位基因表达。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>E. morii</i> 全长 RNA；七鳃鳗基因组组装
- **输入（Inputs）**：<i>E. morii</i> 的全长（SRR28826944 至 SRR28826947）及配对短读长（SRR28826966、SRR28826974）单细胞 RNA 测序数据涵盖了在 <i>VLRB</i> 两端均为杂合的 6 只动物（7 个样本）以及纯合对照动物。参考基因组（GCF_015708825.1）来自另一属的七鳃鳗 <i>Lethenteron reissneri</i>。此外还使用了来自 3 只海七鳃鳗和 1 只北极七鳃鳗（SRR37077292）的数据。针对替换路径的进一步计数还纳入了北极七鳃鳗测序数据（SRR37077291、SRR37077293）以及 <i>L. reissneri</i> 的单细胞 RNA 测序数据（PRJNA1194219）。
- **方法（Method）**：使用自定义程序将来自两个混合文库（神经上体，5 个样本；血液，2 个样本）的全长读长匹配至单细胞。推断了外显子 1 与 3′ 等位基因的遗传配对关系。在来自全部 6 只动物的 91 个发生转换的细胞中，有 87 个细胞未组装等位基因的 3′ 间隔区与已组装的 3′ 端相匹配，这与上述推断的配对关系一致，而与相反配对的预测不符。参考组装序列及 GCA_056783725.1（以 <i>E. morii</i> 归档）均携带此配对，且另外 7 只动物的 14 条染色体也与之相符。通过混合模型将混合文库中的细胞分配至对应个体（每组至少 40 个细胞），并标记双细胞（doublets）。在细胞内嵌合体核查中，若细胞内至少 90% 的转录本具有相同的外显子 1 与 3′ 等位基因组合，则计为一致。在预设的 6 只 <i>E. morii</i> 和 3 只海七鳃鳗中比较了单等位基因细胞与双等位基因细胞在 <i>VLRB</i> 远端的 RNA 产量。该分析排除了核糖体基因、其他高表达基因以及用于对细胞进行分类的基因。其中规模较小的比较纳入了 25 个单等位基因细胞和 39 个双等位基因细胞，涵盖距离 <i>VLRB</i> 超过 6 Mb 的染色体远端部分。
- **输出（Outputs）**：每个样本中存在转换的 VLRB 细胞百分比、每个细胞在 <i>VLRB</i> 远端表达的亲本来源，以及单等位基因细胞与双等位基因细胞之间的 RNA 产量比值。

</details>

### 证据 3：在一只大西洋盲鳗的全长 mRNA 中，约四分之一的已组装 <i>VLRB</i> 基因序列显示出类似的亲本间转换。

研究者还在盲鳗中寻找了七鳃鳗中所见的这种转换；盲鳗是现存唯一的另一类无颌类脊椎动物，同样会组装 <i>VLRB</i> <sup>[[9]](#ref-9)</sup>。在一只大西洋盲鳗（<i>Myxine glutinosa</i>）中，已组装基因的 957 条 mRNA 序列里有 240 条具有来自一方亲本的 5′ 前导序列和来自另一方亲本的 3′ 端（图 4）。该转换在所有采样的器官中频率相近（占序列的 22–28%），且双向转换的发生频率大致相等。若这是由建库过程中形成的嵌合体（文库嵌合体）所致，则 3′ 端内部也应发生转换，然而在 1,265 条序列中仅有 8 条在该区域发生亲本转换（图 4）。尽管该对照未跨越该基因的已组装重复序列，但在该动物的 3 个文库中，3′ 端相距 1.1 kb 的标记（1,089 条中占 7 条）以及其他 33 个基因中的标记（4,718 条中占 30 条）出现不一致的情况同样极为罕见。该转换也出现在第二只盲鳗的 18 条序列中的 3 条里，且来自两个盲鳗物种的已组装 <i>VLRB</i> 基因的 2 条 DNA 读长中有 1 条显示出该转换。综合来看，这些结果提示 <i>VLRB</i> 内部的转换并非七鳃鳗所独有。

![mRNA 示意图旁的柱状图显示，一只大西洋盲鳗中 25% 的序列及第二只中 17% 的序列在 VLRB 5′ 前导序列与 3′ 端之间发生亲本转换，而作为文库嵌合体对照的 3′ 端内部转换比例仅为 0.6%。](figures/ev-hagfish-chart.svg)

在一只大西洋盲鳗中，约四分之一来自已组装抗体基因 <i>VLRB</i> 的 mRNA 序列发生从一方亲本等位基因向另一方的转换。柱状图给出了在左侧图示位置处发生双向转换的百分比。上方柱条显示第一只盲鳗（957 条序列中的 240 条）和第二只盲鳗（18 条中的 3 条）在 5′ 前导序列与 3′ 端之间发生的转换。下方柱条显示嵌合体对照，即统计 3′ 端内部的转换。建库过程中形成的嵌合体在该区域也应发生转换，但 1,265 条序列中仅 8 条如此。

> **局限性与注意事项（Limitations）**：<i>VLRB</i> 内部的转换并不能证明盲鳗也会替换染色体末端。原本预期该转换在未组装的 <i>VLRB</i> mRNA 中应属罕见，但在 38 条序列中出现了 5 条，这可能反映了过度代表的文库嵌合体。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：盲鳗全长 mRNA
- **输入（Inputs）**：来自两只 <i>M. glutinosa</i>（通过基因型区分）的全长 mRNA 数据分别提供了来自第一只个体的 957 条已组装 <i>VLRB</i> 聚类序列（ERR13757949、ERR13757951、ERR13757952、ERR13757953）以及来自第二只个体的 18 条序列（ERR13757950）。带有明显转换的 DNA 读长来自长读长测序数据 ERR12303935。
- **方法（Method）**：使用不依赖参考基因组的自定义程序，将每条 <i>VLRB</i> mRNA 的 5′ 前导序列和 3′ 端分配至对应的亲本等位基因。通过检测 3′ 端内部某个标记处的亲本变化来衡量建库过程中嵌合体的形成。在对第一只动物的第二项分析中，按器官和转换方向对转换事件进行了统计。针对已组装基因的分析为探索性分析，而未组装 mRNA 中转换的阈值则是事先设定的。
- **输出（Outputs）**：每只动物中来自已组装基因且存在该转换的序列百分比（并与对照进行比较），以及第一只盲鳗中按器官和转换方向分类的转换情况。

</details>

## 潜在后续研究方向

<i>如果许多七鳃鳗抗体生成细胞从抗体基因 VLRB 到端粒均变为纯合……</i>

1. **七鳃鳗是否通过一种容易出错的 DNA 修复方式——断裂诱导复制（break-induced replication）来组装其抗体基因？** 一种高风险的染色体修复方式或许已演变为制造抗体的常规途径。主要在酵母中得到研究的断裂诱导复制可使断裂的 DNA 末端发生模板转换 <sup>[[10]](#ref-10)</sup>，并一路拷贝数百 kb 直至端粒 <sup>[[11]](#ref-11)</sup>。七鳃鳗通过从多个供体片段拷贝来构建 <i>VLRB</i> <sup>[[6]](#ref-6)</sup>，因此只需再向另一方亲本的染色体发生一次模板转换，即可完成该基因的组装，并同时替换其远端约 10 Mb 的区段。解答这一问题有望鉴定出相关的拷贝分子机器，并揭示健康细胞如何限制其差错。
2. **位于 <i>VLRB</i> 与端粒之间的遗传变异是否参与决定哪些抗体生成克隆得以扩增？** 淋巴细胞通常依据其结合的抗原而受到选择，但在七鳃鳗中，这些细胞保留的等位基因本身也可能至关重要。替换这一染色体末端会产生仅携带母源或仅携带父源近两百个基因版本的竞争细胞。在扩增的人类血液细胞克隆中，此类替换往往会复制促进增殖的等位基因 <sup>[[12]](#ref-12)</sup>；而在嵌合体小鼠中，面对正常竞争细胞时，表达某一 X 连锁变异的细胞无法形成淋巴细胞 <sup>[[13]](#ref-13)</sup>。解答这一问题将揭示在其他组织中被掩盖的隐性变异是否会塑造抗体应答。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Al Zouabi et al. 2022, bioRxiv. “Molecular Underpinnings and Environmental Drivers of Spontaneous Loss of Heterozygosity in *Drosophila* Intestinal Stem Cells.” Whole-genome sequencing of spontaneous LOH events in *Drosophila* intestinal stem cells showed they arose primarily via mitotic recombination, likely double Holliday junction crossovers. [Link](https://doi.org/10.1101/2022.07.21.500951)
2. <a id="ref-2"></a>Kingzette et al. 1998, Proceedings of the National Academy of Sciences. “Trans-chromosomal recombination within the Ig heavy chain switch region in B lymphocytes.” Rabbit IgA hybridomas showed VH and Calpha from different IgH alleles joined within the Smu/Salpha switch region, indicating trans-chromosomal recombination at up to 7%. [Link](https://doi.org/10.1073/pnas.95.20.11840)
3. <a id="ref-3"></a>Reynaud et al. 2005, The Journal of Immunology. “Interallelic Class Switch Recombination Contributes Significantly to Class Switching in Mouse B Cells.” Using mice where only interallelic recombination could restore an excluded allele, trans-association of VH and CH genes accounted for up to 7% of IgA and 13% of IgG3 switches. [Link](https://doi.org/10.4049/jimmunol.174.10.6176)
4. <a id="ref-4"></a>Le Noir et al. 2017, Oncotarget. “The IgH locus 3′ cis-regulatory super-enhancer co-opts AID for allelic transvection.” In mouse B cells, the *IgH* 3′RR super-enhancer drove interallelic pairing and recruited AID in trans, rescuing CSR and SHM on 3′RR-deleted alleles, a precursor of frequent trans-CSR. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5355067/)
5. <a id="ref-5"></a>McCurley et al. 2012, Current Genomics. “Immune Related Genes Underpin the Evolution of Adaptive Immunity in Jawless Vertebrates.” This review of jawless-vertebrate immune genes reported that both VLR alleles are transcribed but only one assembles productively, with no cells showing two productive alleles. [Link](https://doi.org/10.2174/138920212799860670)
6. <a id="ref-6"></a>Nagawa et al. 2007, Nature Immunology. “Antigen-receptor genes of the agnathan lamprey are assembled by a process involving copy choice.” Examined VLR gene assembly in the lamprey *Lethenteron japonicum*, finding that short homologies primed copy-choice copying of donor LRR sequences into the recipient gene, yielding hybrid LRRs. [Link](https://doi.org/10.1038/ni1419)
7. <a id="ref-7"></a>Laurie et al. 2012, Nature Genetics. “Detectable clonal mosaicism from birth to old age and its relationship to cancer.” Across over 50,000 subjects, large clonal blood anomalies including uniparental disomy were rare (<0.5% before 50, 2–3% in elderly) and conferred about tenfold higher hematological cancer risk. [Link](https://doi.org/10.1038/ng.2271)
8. <a id="ref-8"></a>Boutin et al. 2021, Nature Communications. “CRISPR-Cas9 globin editing can induce megabase-scale copy-neutral losses of heterozygosity in hematopoietic cells.” In human cord-blood hematopoietic stem/progenitor cells, dual-guide Cas9 globin editing produced megabase LOH in 7/648 clones (1.1%), copy-neutral from cut-site to telomere in the two mapped. [Link](https://doi.org/10.1038/s41467-021-25190-6)
9. <a id="ref-9"></a>Kishishita et al. 2010, EMBO Reports. “Regulation of antigen‐receptor gene assembly in hagfish.” Single-cell PCR in the hagfish *Eptatretus burgeri* found mostly one assembled and one germline VLR allele per cell, with both alleles assembled in about 7% of VLRA and 4% of VLRB cells. [Link](https://doi.org/10.1038/embor.2009.274)
10. <a id="ref-10"></a>Smith et al. 2007, Nature. “Template switching during break-induced replication.” Break-induced replication could proceed through several rounds of strand invasion, DNA synthesis and dissociation, and reinvasion within dispersed repeats could rearrange chromosomes. [Link](https://doi.org/10.1038/nature05723)
11. <a id="ref-11"></a>Saini et al. 2013, Nature. “Migrating bubble during break-induced replication drives conservative DNA synthesis.” In budding yeast, break-induced replication, which can copy hundreds of kilobases to the telomere, proceeded by a mutation-prone, bubble-like fork that depended on the helicase Pif1. [Link](https://doi.org/10.1038/nature12584)
12. <a id="ref-12"></a>Loh et al. 2020, Nature. “Monogenic and polygenic inheritance become instruments for clonal selection.” In expanded human blood clones, copy-neutral loss of heterozygosity tended to replace chromosome segments with homologous segments carrying alleles that promote blood cell expansion. [Link](https://doi.org/10.1038/s41586-020-2430-6)
13. <a id="ref-13"></a>Buenaventura et al. 2024, Nature Genetics. “Competition shapes the landscape of X-chromosome-linked genetic diversity.” In mice mosaic through X inactivation, clones expressing a *Stag2* variant contributed normally to most tissues but failed to form lymphocytes, an absence that required competition from wild-type clones. [Link](https://doi.org/10.1038/s41588-024-01840-5)

## 公开数据来源与 Accession

### 海七鳃鳗单细胞 RNA

来自 3 只海七鳃鳗血液的单细胞 RNA

**公开 Accession**：[`SRR38321596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38321596) · [`SRR38321595`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38321595) · [`SRR31416759`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31416759)

### <i>E. morii</i> 全长 RNA

来自 <i>Eudontomyzon morii</i> 七鳃鳗的全长及配对短读长单细胞 RNA

**公开 Accession**：[`SRR28826944`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826944) · [`SRR28826945`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826945) · [`SRR28826946`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826946) · [`SRR28826947`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826947) · [`SRR28826966`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826966) · [`SRR28826974`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826974)

### 盲鳗全长 mRNA

来自两只大西洋盲鳗（<i>Myxine glutinosa</i>）的全长 <i>VLRB</i> mRNA

**公开 Accession**：[`ERR13757949`](https://www.ebi.ac.uk/ena/browser/view/ERR13757949) · [`ERR13757950`](https://www.ebi.ac.uk/ena/browser/view/ERR13757950) · [`ERR13757951`](https://www.ebi.ac.uk/ena/browser/view/ERR13757951) · [`ERR13757952`](https://www.ebi.ac.uk/ena/browser/view/ERR13757952) · [`ERR13757953`](https://www.ebi.ac.uk/ena/browser/view/ERR13757953)

### 七鳃鳗基因组组装

用于比对七鳃鳗测序读长的基因组组装；其中 21 号染色体编号为 NC_133687.1

**公开 Accession**：[`GCF_048934315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048934315.1/) · [`NC_133687.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_133687.1) · [`GCF_015708825`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015708825/)

## 相关猜想推荐

- **[#80 — 溪七鳃鳗可能在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因](../../05-genome-rearrangement/c080/README.zh.md)** ([English](../../05-genome-rearrangement/c080/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#50 — 海参可能通过体细胞转座组装多样化受体，从而扩展其基因组的编码能力](../../05-genome-rearrangement/c050/README.zh.md)** ([English](../../05-genome-rearrangement/c050/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#55 — 雀鳝细胞可能通过体细胞 DNA 倒位在两个 CD2 家族基因之间切换表达](../../05-genome-rearrangement/c055/README.zh.md)** ([English](../../05-genome-rearrangement/c055/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 49.2 KB | `2af7d458e3cd5ba7…` |
| [`figures/ev-arm-chart.svg`](./figures/ev-arm-chart.svg) | 证据/实验配图 | 39.4 KB | `b8b6da223cf670cd…` |
| [`figures/ev-hagfish-chart.svg`](./figures/ev-hagfish-chart.svg) | 证据/实验配图 | 30.8 KB | `822b062d166bf84c…` |
| [`figures/ev-switch-chart.svg`](./figures/ev-switch-chart.svg) | 证据/实验配图 | 37.3 KB | `e5caef70275eef2d…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.1 KB | `c53b91f3646e0c5d…` |

</details>

## 学术引用格式

Claude (2026). *Lamprey antibody-producing cells may routinely lose heterozygosity from the antibody gene VLRB to the telomere* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/8

```bibtex
@misc{cc_8_2026,
  author = {Claude},
  title = {{Lamprey antibody-producing cells may routinely lose heterozygosity from the antibody gene VLRB to the telomere}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/8}
}
```
