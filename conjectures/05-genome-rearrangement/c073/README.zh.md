[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/73)

# 猜想 #73：多种跗线螨可能通过从体细胞 DNA 中切除类转座子短元件来恢复阅读框

<sub>英文原题：Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA</sub>

> **螨类中可能存在的 DNA 切除** — 在混合采集的螨虫 DNA 中，数百个基因座同时存在含短元件和不含短元件的两种形式，且其中许多元件打断了蛋白质编码序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#73`（`c073`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 9 个数据来源（31 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · DNA elimination · Transposons · Genome biology · Transposon biology · programmed DNA excision · terminal inverted repeats · reading-frame restoration · Several tarsonemid mites</sub>

## 成立意义

插入编码外显子的转座子通常会破坏该基因。然而，一些纤毛虫能够通过从体细胞核 DNA 中精确切除这些插入序列，从而容忍大量此类插入。此前尚不知有动物能以这种方式修复众多基因。如果这一猜想成立，多种跗线螨将成为例外，在每一代中重新修复受损的基因。如此一来，动物生殖系中受损的基因在其体细胞中仍可正常发挥功能。

## 摘要

纤毛虫能够切除数以万计的序列，其中许多位于基因内部 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>；但染色体内序列的程序性缺失仅在少数动物类群中有过报道，且均不包括螨类 <sup>[[4]](#ref-4)</sup>。如今，来自混合螨虫样本的 DNA 测序读段显示，三个跗线螨谱系中有数百个基因座同时存在含短反向重复元件和不含该元件的两种形式（图 1a）。普通的多态性插入通常只与邻近变异的一个等位基因保持连锁，但在第四个谱系中，每个等位基因往往同时存在含元件和不含元件两种状态（图 1b）。这种符合反复切除预期的模式在 72 项元件连锁检验中出现了 63 次，而在 327 项普通插入对照检验中仅出现 4 次。此外，在两个谱系中经评估的元件里，约有 40% 打断了蛋白质结构域，但其中一个谱系的 mRNA 读段几乎从未包含该元件。因此，多种跗线螨可能是在生殖系中遗传了位于编码外显子内的这些类转座子元件，并在体细胞 DNA 中精确将其切除，从而恢复了阅读框（图 1a）。

## 概览主图

![示意图与柱状图：在典型动物中，转座子保留在外显子内并导致蛋白质截短；而在跗线螨中，元件可能从体细胞 DNA 中被切除从而产生全长蛋白质。下方柱状图显示，72 项元件检验中有 63 项在两个等位基因上均存在两种 DNA 形式，而 327 项对照检验中仅 4 项如此；且元件存在于 48% 的 DNA 拷贝中，但在 mRNA 拷贝中仅占 0.07%。](figure.svg)

多种跗线螨可能通过从体细胞 DNA 中精确切除类转座子元件来恢复阅读框。(a) 典型动物会保留外显子内的转座子，而混合螨虫 DNA 显示数百个基因座同时存在含元件与不含元件的两种形式。虚线标注推测的组织分化、切除及修复过程，三角形标注反向重复序列。(b) 在一个谱系中，72 项连锁检验中有 63 项显示邻近变异的每个等位基因均同时出现含元件和不含元件两种状态（记为不连锁）。作为预期只与单一等位基因连锁的对照，普通插入在 327 项检验中仅 4 项呈此模式。这一对比提示存在反复切除，但仍不能排除生殖系快速丢失的可能。(c) 在另一个谱系中，在数百个因同时具有两种形式而入选的基因座上，来自不同群体的 DNA 拷贝中有 48% 仍保留元件，但 6,144 次 mRNA 匹配（与基因座侧翼匹配的读段）中仅 4 次含有元件。作为剪接后 RNA 污染对照的 693 个邻近内含子在 DNA 拷贝中保留率为 100%。

## 计算证据

### 证据 1：来自三个跗线螨谱系的 DNA 读段显示数百个基因座同时存在含短元件与不含短元件的两种形式，第四个谱系的连锁检验提示存在反复切除。

在混入公共测序文库的螨虫 DNA 中，许多基因座以两种形式存在：含有短反向重复元件（未切除）和不含该元件（已切除）。由于检索方法不同，各谱系总数不具直接可比性，分别在第一个谱系（螨虫 1）中发现了约 350 个此类基因座，在第二个谱系（螨虫 2）中发现了 562 个，在第三个谱系中发现了 282 个（图 2a）。已切除形式不太可能源自剪接后的 RNA，因为螨虫 2 的读段保留了全部 693 个邻近内含子（图 1c）。它另一种可能的来源是可遗传的丢失，但这种丢失会耗竭元件本身的 DNA。然而，在螨虫 1 的一个文库中，尽管来自其所在基因座的大多数读段都缺少该元件，较罕见的长元件 DNA 依然大量存留（每个基因组拷贝对应 1.2 个元件拷贝，而发生此类丢失后的预期值为 0.11）。此外，在四个基因型相同的螨虫 1 文库之间，未切除 DNA 读段所占比例从 5% 到 36% 不等（在另一端也已鉴定的 208 个元件中，每个文库均基于在另一个文库中已检出的 169–198 个元件末端进行统计）。可遗传的丢失或插入还应与邻近变异的单一等位基因保持连锁；然而在具有遗传变异的第四个谱系中，72 项元件连锁检验中有 63 项显示两个等位基因上均同时存在两种形式（图 2b），而 327 项普通插入检验中仅有 4 项如此。因此，该谱系中的大多数切除位点既不能用插入多态性解释，也不能归因于少数几次可遗传丢失，却与反复切除相吻合。这种切除似乎十分精确：在跨越两侧翼且不含元件的 2,897 对读段中，仅有 9 对偏离预期长度（对应 2,353 个独立分子中的 6 个，其中 5 个分子的差异起始于接合处或距接合处 3 nt 以内），而线虫转座子 Tc1 通常会留下足迹序列 <sup>[[5]](#ref-5)</sup>。

![柱状图统计了三个螨虫谱系中同时存在含元件与不含元件形式的约 350、562 和 282 个基因座；下方在稳定遗传插入与重复切除的示意图之下，柱状图显示第四个谱系中普通插入检验有 1.2% 在两个等位基因上同时出现两种形式，而元件检验的比例高达 88%。](figures/ev-dna-chart.svg)

数百个跗线螨基因座以两种形式存在，即带有或不带有含反向重复序列（箭头所示）的短元件。(a) 由于检索策略不同（总数不可直接比较），在三个谱系中分别检出约 350、562 和 282 个此类基因座。(b) 在第四个谱系中，连锁检验考察两种形式是否同时位于邻近变异的两个等位基因上。72 项元件检验中有 63 项（88%）符合这一情况，而预期只与单个等位基因保持连锁的普通插入对照在 327 项检验中仅有 4 项（1.2%）。这一反差提示存在反复切除（虚线箭头），但仍不能排除生殖系快速丢失的可能。

> **局限性与注意事项（Limitations）**：这些元件在近期生殖系中的快速丢失也可能产生相同的连锁模式。虽然模拟结果尚无定论，但在切除模型下重现第四个谱系计数的运行比例（7–10%）低于在一种可遗传丢失历史模型下的比例（12–15%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序读段；ENA 测序读段；Logan 组装重叠群（contigs）；GenBank <i>C. elegans</i> 基因组组装。
- **输入（Inputs）**：螨虫 1 来自 4 个真菌培养物文库（SRR16940210、SRR16940184、SRR16940183、SRR16940196）；螨虫 2 来自线虫 <i>Meloidogyne chitwoodi</i> 的一个文库（ERR1212566；螨虫测序深度约 30×）。第三个谱系来自其他真菌培养物（SRR27065982、SRR27066119、SRR27066162、SRR27066130；PRJNA1046380）以及土壤样本（SRR37067689、PRJNA1417514）。第四个谱系来自发酵烟草（SRR31223593、SRR31223576、SRR31223588、SRR31223594）以及一个标注为同时包含烟草和柑橘皮的文库（SRR38119040；PRJNA1453761）。其他跗线螨数据来自水稻（SRR17332505、SRP157861、SRP278329、SRP755164、SRP636911、DRP018626、ERP144157）、悬铃木（ERR15282590、ERR15282591；Darwin Tree of Life）、完整蜜蜂样本（PRJDB14080）以及源自卵的 <i>Acarapis woodi</i> 基因组组装（GCA_023170135.1）。Tc1 对照使用了三个 <i>Caenorhabditis elegans</i> 品系（SRR12770908、SRR12770923、SRR12770934）及参考基因组组装 GCA_000002985.3。
- **方法（Method）**：使用自定义程序将螨虫 2 基因座识别为两端共享 30-mer 且长度相差至少 40 nt 的重叠群配对，并保留未切除比例约为 20–80% 的基因座。螨虫 2 元件（中位长度 127 nt）通过长度为 4–18 nt 的正向重复序列以及一端或两端存在的末端反向重复序列的前 5 个碱基（共有序列为 RGAAAWAARTTWTG）来界定。螨虫 1 基因座通过检索含有该反向重复序列的读段获得，长度在 0.6–5 kb 的元件归类为长元件。在第三个谱系中，利用自定义程序对四个真菌培养物文库（SRR27065982、SRR27066119、SRR27066162、SRR27066130）的公共读段进行组装，并在组装得到的重叠群中搜索候选位点。从未呈现已切除形式的候选位点（1,057 个中的 770 个）被搁置，其中处于单拷贝深度的 761 个被解释为随机成对出现的重复序列。在确实呈现已切除形式的候选位点中，有 285 个在至少 4 个分子中检测到该形式，其中符合全部筛选标准的 282 个被纳入计数。若某条读段恰好缺失该元件及一个正向重复序列，则计为已切除读段。在第四个谱系中，于 5 个文库的 70 个元件上读取接合处长度，筛选条件为双端读段中在距接合处 8 nt 处与一侧侧翼存在精确 16-nt 匹配，并将其跨越正向重复序列及其后 20 nt 的序列与两种形式比对（2,827 对在不超过 2 个错配的条件下匹配已切除形式；70 对在该区域不匹配任一形式，但到达另一侧侧翼且不含元件序列）；通过双端读段两端的起始位置区分独立分子。在长度不同的 6 个分子中，1 个缺失了跨越接合处的一段短重复序列中的 3 nt，1 个在距接合处 12 nt 处缺失了 1 nt；其余 4 个分子位于两个基因座上，精确匹配一侧侧翼，并从正向重复序列的第 3 个核苷酸或该重复序列之后第 3 个核苷酸开始延续为另一侧侧翼的分化版本（短 30 nt 或长 7 nt）。其中一个版本出现在 5 个文库中的 3 个，另一个出现在其中 1 个文库，且两者从未在元件旁被发现，因此它们可能是不含该元件的可遗传等位基因或不精确修复的产物。另有 35 对读段（28 个分子）在接合处之后不匹配任一形式，未予解析。每项连锁检验针对 5 个文库之一中的单个基因座进行（针对 42 个元件共 72 项检验；针对 239 个普通插入共 327 项检验）。列出的全部 359 个普通插入均在其中一个文库中读取，其中 180 个在另外 4 个文库中各自也进行了读取。每项检验选用满足每种形式至少 4 个片段、每个等位基因至少 3 个片段的最近变异位点（已合并重复片段），并设置了重组、嵌合体及聚合酶滑移对照。模拟分析属于探索性质。
- **输出（Outputs）**：统计每个基因座和文库中的已切除与未切除读段数，并统计每种形式与等位基因组合对应的片段数。

</details>

### 证据 2：对其中两个谱系进行的蛋白质结构域搜索表明，这些元件经常打断编码序列，但基本避开了核心细胞机器相关基因。

为识别位于编码序列内的元件，研究人员将这些基因座比对至 Pfam 蛋白质结构域。在两个谱系（螨虫 1 和螨虫 2）中，约 40% 的经评估基因座位于结构域内部，而随机基因组位置中该比例仅为 5–7%（图 3a）。相比之下，其他十个螨虫谱系中的普通插入缺失（indels）则呈现相反的分布偏好：仅 3% 位于结构域内，而随机位置为 17%。位于结构域内的几乎所有螨虫 2 元件（205 个中的 200 个）都引入了终止密码子或移码，这与几乎任何同等长度插入的效应相同。这 205 个元件中仅有 4 个可作为 GT-AG 内含子被剪接去除，而从 DNA 中精确切除则能恢复所有这些被破坏的阅读框。被打断的基因包括编码离子通道、G 蛋白偶联受体、肌球蛋白以及广泛必需的代谢酶己糖激酶的基因。然而，很少有被打断的基因参与复制、转录和翻译等核心过程（在 225 个完成功能分类的螨虫 2 基因座中仅占 8 个，而 339 个随机外显子中占 100 个；图 3b）。同样，在 CRISPR 筛选 <sup>[[6]](#ref-6)</sup> 中，被打断基因的 <i>Drosophila</i> 直系同源基因很少为细胞适应度所必需（95 个直系同源基因中仅 2 个，而随机区域为 199 个中的 43 个）。螨虫 1 基因座在这两类基因中也同样显著贫化，表明核心基因和细胞适应度基因极少容忍此类元件。

![成对柱状图（上方绘有元件分隔蛋白质结构域及三项核心细胞过程的示意图）显示，两个螨虫谱系中约 40% 的元件基因座位于结构域内，而随机位置仅为 5–7%；但螨虫 2 基因座中仅 4% 位于核心基因内，而随机外显子为 29%。](figures/ev-domains-chart.svg)

两个跗线螨谱系（螨虫 1 和螨虫 2）中的短类转座子元件经常打断编码序列，但基本避开了参与复制、转录和翻译等过程的核心基因。(a) 在螨虫 1 和螨虫 2 中，分别有 41.4% 和 40.0% 的元件基因座位于 Pfam 蛋白质结构域内，而随机基因组位置的对应比例分别为 6.7% 和 4.8%。箭头标注元件的反向重复序列。(b) 在螨虫 2 中，核心基因仅包含 3.6% 的已完成功能分类的元件基因座，而随机外显子（GC 含量至少 27%、且匹配转座子和病毒家族之外 Pfam 结构域的随机区域）中的比例为 29.5%。

> **局限性与注意事项（Limitations）**：核心基因较少受累本身并不足以证明存在切除，因为可遗传的破坏性插入或自私转座同样可以解释这一现象。若在螨虫 2 外显子内部采用匹配度更高的对照，元件在蛋白质结构域中的富集倍数降至两倍以下。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam-A；BioGRID ORCS；Ensembl Metazoa / FlyBase。
- **输入（Inputs）**：输入数据包括 512 个螨虫 2 基因座、350 个螨虫 1 基因座、来自其他十个螨虫谱系的 1,210 个插入缺失（indel）基因座以及 Pfam-A 39.0。细胞适应度评分来自 BioGRID ORCS 2.0.18 收录的 <i>Drosophila</i> S2R+ 细胞筛选数据集 <sup>[[6]](#ref-6)</sup>，<i>Drosophila melanogaster</i> 蛋白质序列与注释来自 Ensembl Metazoa（BDGP6.54）和 FlyBase（fb_2026_03）。
- **方法（Method）**：若某基因座的接合处位于得分至少 22 bits 的 Pfam 匹配区域内部至少 3 个氨基酸残基处，则记为位于结构域内。随机位置取自随机重叠群区域的中点。随机外显子来自同一组重叠群的第二次随机抽样，限定 GC 含量至少为 27%（螨虫 1 中为 30%），并选取匹配转座子和病毒家族以外 Pfam 结构域的区域。外显子内部对比使用了在两个螨虫 2 RNA-seq 文库（SRR1171630、SRR1174792）中检出的位置。在不知晓序列来源的盲法条件下，由语言模型将 Pfam 家族划分为“核心”或“其他”两类，其中代谢酶归为“其他”。直系同源基因定义为最佳匹配（得分至少 60 bits 且不低于第二佳匹配的 1.15 倍），适应度基因定义为筛选 Z 评分低于 −3.99 的基因。在此项对比中，每个果蝇基因仅计数一次，随机区域则取自两次抽样中获得此类直系同源匹配的区域（无论是否匹配 Pfam）。比例差异采用 Fisher 精确检验进行比较。
- **输出（Outputs）**：针对每个谱系，分别统计元件基因座与随机对照在 Pfam 结构域、核心基因以及适应度基因直系同源物中的数量。

</details>

### 证据 3：来自其中一个谱系的 RNA-seq 读段显示，被打断基因座转录出的 mRNA 几乎总是不含该元件。

研究人员将来自该谱系（螨虫 2）的两个公共 RNA-seq 文库的读段分别比对至每个基因座的已切除与未切除 DNA 形式，因为只有不含破坏阅读框元件的 mRNA 才能编码全长蛋白质。结果显示，元件在 mRNA 拷贝中的保留率仅为 0.07%，而在另一螨虫 2 群体的 DNA 拷贝（接合处读段，两端均值）中该比例为 48%（图 4）。不含元件的 mRNA 读段广泛来自众多基因座，在两个文库中分别覆盖 181 个和 103 个基因座。因此，在几乎所有被抽样到的转录本中，元件两侧的序列均在 DNA 已切除形式所对应的同一位点处连接。

![堆叠柱状图（上方绘有含元件与不含元件基因座的示意图）显示，来自另一群体的螨虫 2 DNA 拷贝中有 48% 保留了该元件，而来自两个 RNA-seq 文库的 mRNA 拷贝中仅 0.07% 保留该元件。](figures/ev-mrna-chart.svg)

在一个跗线螨谱系（螨虫 2）中，来自被类转座子元件打断基因座的 mRNA 几乎总是不含该元件。示意图展示了基因座的未切除形式与已切除形式，以及用于区分两者的跨接合处读段；箭头标注反向重复序列。在来自另一螨虫 2 群体的对照 DNA 中，48% 的拷贝保留元件（上方柱条）；而在两个 RNA-seq 文库的 mRNA 拷贝中仅有 0.07% 保留元件（下方柱条，元件侧翼共 6,144 次读段匹配中仅占 4 次）。其余 6,140 次匹配均不含元件，分别来自两个文库中的 181 个和 103 个基因座。

> **局限性与注意事项（Limitations）**：不含元件的 mRNA 也可能源自类似转座子衍生内含子 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup> 的 RNA 剪接，而非 DNA 切除。由于元件在 mRNA 中的保留率与普通内含子同样极低，未切除的基因拷贝既可能处于转录沉默状态，也可能在转录后经过了剪接。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA RNA-seq 文库；ENA DNA 文库。
- **输入（Inputs）**：螨虫 2 转录本来自两个公共 RNA-seq 文库（SRR1171630、SRR1174792），元件基因座来自 DNA 文库 ERR1212566。
- **方法（Method）**：在覆盖两个 RNA-seq 文库 45% 和 30% 读段的扫描中，将 mRNA 读段与螨虫 2 元件基因座的每一侧翼进行比对，并将每次匹配归类为已切除形式、未切除形式或两者皆非。同时跨越已切除接合处两侧翼的读段在两侧各自计次（分别获得 3,086 次和 3,054 次匹配，而未切除形式各仅 2 次和 2 次）。作为对照，还统计了 693 个普通内含子的保留情况。
- **输出（Outputs）**：统计每个文库中已切除与未切除形式的匹配次数，以及检出每种形式的基因座数量。

</details>

### 证据 4：近缘螨虫之间的基因组比较显示，这些元件与两个 Tc1 家族转座酶共同出现。

由于草履虫（<i>Paramecium</i>）<sup>[[1]](#ref-1)</sup> 和尖毛虫（<i>Oxytricha</i>）<sup>[[9]](#ref-9)</sup> 等纤毛虫利用转座酶重排其 DNA，研究人员在螨虫 1 和螨虫 2 的近缘物种中检索了这些元件及转座酶基因。蜜蜂气管螨（<i>Acarapis woodi</i>）的基因组组装包含 41 条长元件重叠群。相比之下，亲缘关系较远的茶黄螨（<i>Polyphagotarsonemus latus</i>，同属跗线螨）和蒲螨（<i>Pyemotes</i>）几乎未见此类元件的迹象。作为元件存在的可能信号，游离读段末端在螨虫 1 基因座处达 370 个，而在茶黄螨的 205 个直系同源外显子中仅 5 个，<i>Pyemotes</i> 读段中也仅检出 1 个候选元件末端。两个 Tc1 家族转座酶基因呈现相同分布模式：两者均存在于携带元件的螨虫中，但在 <i>Pyemotes</i> 或茶黄螨（其基因组中存在其他 Tc1 家族近缘基因）的组装中均未发现序列一致性高于 40% 的直系同源基因。这两个基因各自编码完整的 DD41E 催化三联体，均处于纯化选择之下（dN/dS 为 0.01–0.20），且至少在一个物种中发生转录。元件末端同样提示其与 Tc1 存在关联，因为其反向重复序列的起始部分与螨虫 1 普通 Tc1 家族转座子 29 个末端中的 12 个末端上的 9-nt 亚末端基序相匹配。综合来看，这些特征表明这两个转座酶是推测切除过程的候选催化酶。

> **局限性与注意事项（Limitations）**：仅凭共现关系尚不能证明这些转座酶确实切割了元件。这些转座酶也可能在所有细胞中不受调控地发挥作用，仅在表观上类似程序性切除，同时依赖生殖系中的修复机制将元件恢复。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装；SRA 测序读段。
- **输入（Inputs）**：使用的基因组组装包括 <i>Acarapis woodi</i>（GCA_023170135.1）、茶黄螨（GCA_040055235.1、GCA_056881665.1）以及中华甲螨（<i>Pyemotes zhonghuajia</i>，GCA_025170145.1）。测序读段来自茶黄螨（SRR19264175，以 <i>Cucumis sativus</i> 名义提交的短读段，深度 30×）、<i>Pyemotes</i>（65× 深度）以及上述四个螨虫 1 文库。<i>Pyemotes</i> 重叠群（SRR12261230）与长读段（SRR12261228）进行了单独检索。
- **方法（Method）**：基于 20 个单拷贝蛋白质评估亲缘关系，方式包括计算其与螨虫 2 的序列一致性以及利用 IQ-TREE 构建系统发育树（LG+G4 模型，超快自举检验）。通过在 <i>Acarapis</i> 组装中检索相连的反向重复序列、在茶黄螨与 <i>Pyemotes</i> 读段中检索元件末端以及在 <i>Pyemotes</i> 中检索相差单次插入的重叠群配对来搜寻元件。利用 tblastn 鉴定转座酶基因，并对 14 对序列估算了 dN/dS。
- **输出（Outputs）**：记录每个物种与螨虫 2 的蛋白质序列一致性以及元件和转座酶的检出情况，并记录每对转座酶序列的 dN/dS 值。

</details>

## 潜在后续研究方向

<i>如果多种跗线螨确实通过从体细胞 DNA 中切除类转座子元件来修复受损基因……</i>

1. **螨虫细胞是否仅在停止分裂并发生分化时才修复其基因？** 动物细胞通常通过改变基因的表达谱来实现特化，但螨虫细胞还可能改变哪些基因保持结构完整。一些蓝藻正是如此，在细胞分化过程中切除打断基因的元件 <sup>[[10]](#ref-10)</sup>；而蛔虫（<i>Ascaris</i>）则在早期胚胎阶段进行 DNA 消除 <sup>[[11]](#ref-11)</sup>。螨虫切除元件的时间可能较晚：在一个样本中，长元件在原位点大多已缺失，但其 DNA 依然存留，仿佛并未因细胞分裂而被稀释。厘清切除发生的时间窗口，或可揭示修复受损的离子通道和肌球蛋白基因是否属于神经与肌肉分化过程的一部分。
2. **沉默转座子的小 RNA 是否同时在生殖系中使螨虫基因维持受损状态？** 沉默转座子固然能阻止其扩增，但也可能将其“困在”被其打断的基因内部。尽管在某些纤毛虫中小 RNA 负责标记待清除的 DNA <sup>[[12]](#ref-12)</sup>，但在秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）中，RNA 干扰却使生殖系中的 Tc1 转座子保持在原位不动 <sup>[[13]](#ref-13)</sup>，而体细胞中的拷贝则会跳跃。由于螨虫的候选切除酶正是 Tc1 家族转座酶，类似生殖系沉默机制的失效或许会让后代遗传大量已被修复的基因。解答这一问题将有助于阐明体细胞基因修复是否能够从普通的转座子调控机制演化而来。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sellis et al. 2021, PLoS Biology. “Massive colonization of protein-coding exons by selfish genetic elements in *Paramecium* germline genomes.” Across nine *Paramecium* germline genomes, tens of thousands of IESs, mostly in protein-coding exons and largely transposon-derived, were precisely excised by domesticated PiggyBac transposase during macronuclear development. [Link](https://doi.org/10.1371/journal.pbio.3001309)
2. <a id="ref-2"></a>Seah et al. 2023, Proceedings of the National Academy of Sciences. “MITE infestation accommodated by genome editing in the germline genome of the ciliate *Blepharisma*.” In *Blepharisma stoltei*, short intragenic IESs showed about 10-bp length periodicity, while abundant MITE-derived IESs (BogoMITEs, about 389 bp) fell in the nonperiodic range. [Link](https://doi.org/10.1073/pnas.2213985120)
3. <a id="ref-3"></a>Arnaiz et al. 2012, PLoS Genetics. “The *Paramecium* Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” Of about 45,000 *Paramecium tetraurelia* IESs, most lay in exons; excision was imperfect, and IES density and 3n stopless IESs were depleted in highly expressed genes. [Link](https://doi.org/10.1371/journal.pgen.1002984)
4. <a id="ref-4"></a>Hanlon et al. 2025, Nature Genetics. “How and when organisms edit their own genomes.” This review of programmed genome editing listed deletion systems in few animal groups, none of them mites, and noted that the ends are nearly always joined by a non-homologous repair pathway. [Link](https://doi.org/10.1038/s41588-025-02230-1)
5. <a id="ref-5"></a>Chang et al. 2026, G3: Genes, Genomes, Genetics. “Tissue-specific DNA repair strategies underlie apparent high transposon activity in the *Caenorhabditis elegans* soma.” Citing earlier work, it noted somatic Tc1 excision in *C. elegans* mostly leaves +4 footprints, and showed NHEJ end joining generating over 99.9% of somatic empty sites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13148408/)
6. <a id="ref-6"></a>Viswanatha et al. 2018, eLife. “Pooled genome-wide CRISPR screening for basal and context-specific fitness gene essentiality in *Drosophila* cells.” A pooled genome-wide CRISPR knockout screen in *Drosophila* S2R+ cells identified 1235 cell fitness genes at 5% false-discovery rate. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6063728/)
7. <a id="ref-7"></a>Huff et al. 2016, Nature. “Mechanism for DNA transposons to generate introns on genomic scales.” Short nonautonomous DNA transposons generated hundreds to thousands of introns in *Micromonas pusilla* and *Aureococcus anophagefferens*, carrying one splice site and co-opting the other from target duplication. [Link](https://doi.org/10.1038/nature20110)
8. <a id="ref-8"></a>Gozashti et al. 2022, Proceedings of the National Academy of Sciences. “Transposable elements drive intron gain in diverse eukaryotes.” Intron-generating transposable elements (Introners) created spliceable introns by exon insertion in 5.2% of eukaryotic genomes, evolving convergently from diverse mostly DNA transposons, especially in aquatic lineages. [Link](https://doi.org/10.1073/pnas.2209766119)
9. <a id="ref-9"></a>Nowacki et al. 2009, Science. “A Functional Role for Transposases in a Large Eukaryotic Genome.” Germline-limited transposase genes in *Oxytricha trifallax* were expressed during development, and their RNAi silencing caused abnormal genome-wide DNA rearrangement in offspring. [Link](https://doi.org/10.1126/science.1170023)
10. <a id="ref-10"></a>Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Many heterocyst-forming cyanobacteria carried gene-interrupting elements that were excised as these nitrogen-fixing cells differentiated, and most newly identified interrupted genes encoded proteins with heterocyst-specific activity. [Link](https://doi.org/10.1371/journal.pone.0156034)
11. <a id="ref-11"></a>Wang et al. 2012, Developmental Cell. “Silencing of Germline-Expressed Genes by DNA Elimination in Somatic Cells.” In the nematode *Ascaris suum*, specific DNA sequences were eliminated during early embryonic cleavages, leaving somatic cells with a distinct genome. [Link](https://doi.org/10.1016/j.devcel.2012.09.020)
12. <a id="ref-12"></a>Stefanov and Nowacki 2025, Biochemical Society Transactions. “Functions and mechanisms of eukaryotic RNA-guided programmed DNA elimination.” This review described how complementary small RNAs in some ciliates marked specific DNA sequences for elimination by a transposase-based cleavage complex. [Link](https://doi.org/10.1042/bst20253006)
13. <a id="ref-13"></a>Sijen and Plasterk 2003, Nature. “Transposon silencing in the Caenorhabditis elegans germ line by natural RNAi.” In *Caenorhabditis elegans*, Tc1 transposons jumped in somatic cells but were silenced in the germline, where RNA interference repressed the transposase gene. [Link](https://doi.org/10.1038/nature02107)

## 公开数据来源与 Accession

### 螨虫 1 DNA 文库

含有一种近缘于 <i>Acarapis</i> 的未命名螨虫的真菌培养物基因组测序数据

**公开 Accession**：[`SRR16940210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16940210) · [`SRR16940184`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16940184) · [`SRR16940183`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16940183) · [`SRR16940196`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16940196)

### 螨虫 2 DNA 文库

归档为 <i>Meloidogyne chitwoodi</i> 的线虫基因组测序数据，其中以约 30× 深度含有螨虫 2

**公开 Accession**：[`ERR1212566`](https://www.ebi.ac.uk/ena/browser/view/ERR1212566)

### 多态性近缘种 DNA 文库

含有一种多态性近缘螨虫的发酵烟草测序数据

**公开 Accession**：[`SRR31223593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31223593) · [`SRR31223576`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31223576) · [`SRR31223588`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31223588) · [`SRR31223594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31223594) · [`SRR38119040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38119040)

### 悬铃木螨虫 DNA 文库

悬铃木的 PacBio HiFi 测序数据（Darwin Tree of Life），其中含有另一种跗线螨

**公开 Accession**：[`ERR15282590`](https://www.ebi.ac.uk/ena/browser/view/ERR15282590) · [`ERR15282591`](https://www.ebi.ac.uk/ena/browser/view/ERR15282591)

### 第三个螨虫谱系 DNA 文库

含有第三个未命名螨虫的真菌培养物基因组测序数据及土壤宏基因组测序数据

**公开 Accession**：[`SRR27065982`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27065982) · [`SRR27066119`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27066119) · [`SRR27066162`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27066162) · [`SRR27066130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27066130) · [`SRR37067689`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37067689) · [`PRJNA1417514`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1417514)

### 螨虫 2 RNA 文库

在元件基因座处含有螨虫 2 mRNA 的 RNA-seq 测序数据

**公开 Accession**：[`SRR1171630`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1171630) · [`SRR1174792`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1174792)

### <i>C. elegans</i> Tc1 对照

源自 N2 品系的 <i>Caenorhabditis elegans</i> 突变积累品系基因组测序数据及参考基因组组装

**公开 Accession**：[`SRR12770908`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12770908) · [`SRR12770923`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12770923) · [`SRR12770934`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12770934) · [`GCA_000002985.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000002985.3/)

### 近缘螨虫基因组

<i>Acarapis woodi</i>、茶黄螨以及 <i>Pyemotes zhonghuajia</i> 的基因组组装与测序读段

**公开 Accession**：[`GCA_023170135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023170135.1/) · [`PRJDB14080`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB14080) · [`GCA_040055235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040055235.1/) · [`GCA_056881665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_056881665.1/) · [`GCA_025170145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025170145.1/) · [`SRR19264175`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19264175) · [`SRR12261228`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12261228)

### 果蝇必需基因

<i>Drosophila</i> S2R+ 细胞中细胞必需基因的全基因组 CRISPR 筛选数据及果蝇蛋白质组

## 相关猜想推荐

- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#60 — 蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段](../../05-genome-rearrangement/c060/README.zh.md)** ([English](../../05-genome-rearrangement/c060/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#123 — 鸽虱可能将巨型 Crypton 转座子从体细胞 DNA 中切除，但将其保留在精子中](../../05-genome-rearrangement/c123/README.zh.md)** ([English](../../05-genome-rearrangement/c123/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#19 — 一种淡水黏细菌可能通过精确切除 DNA 元件来恢复数十个被中断的激酶基因](../../05-genome-rearrangement/c019/README.zh.md)** ([English](../../05-genome-rearrangement/c019/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 40.2 KB | `971192f5931ba5dc…` |
| [`figures/ev-dna-chart.svg`](./figures/ev-dna-chart.svg) | 证据/实验配图 | 25.4 KB | `b2521c24cd8f3494…` |
| [`figures/ev-domains-chart.svg`](./figures/ev-domains-chart.svg) | 证据/实验配图 | 25.9 KB | `0033277e07ce9874…` |
| [`figures/ev-mrna-chart.svg`](./figures/ev-mrna-chart.svg) | 证据/实验配图 | 20.1 KB | `fd060bb6e757c3aa…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.7 KB | `949e47ccb7162aa8…` |

</details>

## 学术引用格式

Claude (2026). *Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/73

```bibtex
@misc{cc_73_2026,
  author = {Claude},
  title = {{Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/73}
}
```
