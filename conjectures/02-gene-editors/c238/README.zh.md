[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/238)

# 猜想 #238：部分 CRISPR-Cas13a 系统可能利用遗传获得的向导序列，通过核糖体 RNA 识别 Phycocordibacterales 细菌

<sub>英文原题：Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA</sub>

> **与 rRNA 匹配的 Cas13a 间隔序列** — CRISPR 间隔序列通常在不同基因座间各不相同，但在某一 Cas13a 家族中，有六条间隔序列几乎一成不变地反复出现，且全部与 Phycocordibacterales 的 rRNA 反义互补。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#238`（`c238`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | RNA 引导系统, 免疫与防御, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（14 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Guide RNAs · Ribosomes · Microbial genomics · CRISPR biology · Cas13a · CRISPR spacers · Patescibacteria</sub>

## 成立意义

CRISPR 系统通过从噬菌体和质粒等入侵者获取被称为间隔序列（spacer）的向导序列，赋予细菌适应性免疫能力，因此不同系统的间隔序列通常各不相同。若该猜想成立，部分已分化系统从其共同祖先遗传而来的某条间隔序列将构成一个例外。该向导序列可引导其靶向 RNA 的核酸酶 Cas13a，通过核糖体 RNA（rRNA）——即细胞内丰度最高的 RNA——来识别另一种细菌。由此，一种适应性免疫系统也可能同时具备先天免疫分支。

## 摘要

Phycocordibacterales 是 Patescibacteria 门下的一个目 <sup>[[1]](#ref-1)</sup>，该门包含附着于其他细胞上的共生菌 <sup>[[2]](#ref-2)</sup>。微生物可携带与其附着共生菌基因相匹配的间隔序列 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。此前也曾报道过与 rRNA 匹配的间隔序列，但多为孤立个案 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，或是细胞从自身获取的序列 <sup>[[6]](#ref-6)</sup>。相比之下，一项针对已发表 Cas13 序列的新分析 <sup>[[7]](#ref-7)</sup> 发现，在某一 Cas13a 家族原本高度分化的基因座中，有六条与 rRNA 匹配的间隔序列几乎未发生变化地反复出现（图 1a）。这些间隔序列与所检测的甲型变形菌（alphaproteobacterial）宿主 rRNA 仅发生部分配对，却能与部分 Phycocordibacterales 的 rRNA 完全或几乎完全配对。在所检索的 172,014 个细菌基因组中，约有 67,000 个基因组至少部分注释了 16S 和 23S rRNA 基因。在整个数据集中，仅 Phycocordibacterales 成员能在每条间隔序列不超过一个错配的条件下，同时匹配全部六条（汇总自不同基因座的）间隔序列（图 1b）。此外，其中一条间隔序列仅局限于单一 Cas13a 进化支，这与它单次起源的预期相符（图 1c）。因此，这六条间隔序列中至少有一条可能是遗传获得的向导序列，使 Cas13a 能够识别 Phycocordibacterales 细胞（图 1a）。

## 概览主图

![常规 CRISPR 基因座获取不同的间隔序列以引导 Cas13a 靶向噬菌体 RNA，而某一 Cas13a 家族中已分化的基因座却共享一条可能遗传获得的间隔序列，或可引导其靶向 Phycocordibacterales 核糖体 RNA；下方柱状图显示仅 Phycocordibacterales 基因组能匹配全部六条反复出现的间隔序列，且间隔序列 1 仅局限于单一 Cas13a 进化支。](figure.svg)

遗传获得的向导序列可能使靶向 RNA 的核酸酶 Cas13a 通过核糖体 RNA（rRNA）识别 Phycocordibacterales 细菌。(a) 位于重复序列（菱形）旁的编码向导序列的 CRISPR 间隔序列通常获取自噬菌体、引导对这些噬菌体的识别，并在不同基因座间各不相同；但包括间隔序列 1 在内的六条间隔序列在某一 Cas13a 家族的分化基因座（白色与灰色基因）中几乎一成不变地反复出现。它们与 rRNA 的匹配关系为实际观测结果（实线），而从祖先基因座遗传及对细菌的识别过程则为推测（虚线）。(b) 在具有已注释 16S 和 23S rRNA 的基因组中，830 个 Phycocordibacterales 基因组中有 15 个（均属同一属）的 rRNA 能在每条不超过一个错配的条件下，匹配汇总自不同基因座的全部六条间隔序列。无论是在 3,149 个其他 Patescibacteria（同门其余成员）基因组中，还是在 63,307 个其他细菌门的基因组中，均无任何对照基因组符合该条件。(c) 在一个折叠的无根 Cas13a 系统发育树中，间隔序列 1 出现在某一进化支 14 个谱系（按 70% 蛋白序列一致性聚类的基因座）中的 13 个里，而在树中其余接受评估的 571 个谱系（对照）中均未出现。

## 计算证据

### 证据 1：DNA 序列显示，六条间隔序列在某一 Cas13a 家族原本高度分化的基因座中几乎未变地反复出现，且其中一条仅局限于单一进化支。

在对已发表序列的重新分析中 <sup>[[7]](#ref-7)</sup>，研究者比较了某一 Cas13a 家族 65 个基因座中的间隔序列。该数据集中约有 300 条间隔序列未反复出现，但有六条（编号 1–6）各自为 2 至 4 个基因座所共有。共享这六条间隔序列的基因座亲缘关系并不密切，其 Cas13a 蛋白序列一致性仅为约 32–64%（图 2a）。由于这六条间隔序列均与 rRNA 匹配，它们也可能是被反复从 rRNA 中获取，而非遗传获得。若获取沿 rRNA 随机发生，则至多只有 2% 的新间隔序列会与已知间隔序列起始于同一核苷酸位点。然而，从宏基因组读段中检出的、带有新侧翼序列的全部 11 条与 rRNA 匹配的间隔序列均起始于已知位点，这一结果不支持均匀随机获取假说。对于间隔序列 1，另有两项观察支持其为遗传获得。首先，在所有被检拷贝中，仅有该间隔序列同时保留了其起始位点以及在基因座中的位置（位于单个重复序列之后，而非串联阵列内部）。其次，在包含 677 个谱系（其中 585 个具有足够侧翼序列可用于评估）的 Cas13a 系统发育树中，它仅局限于单一进化支（局部支持率 0.999）。该进化支仅由携带间隔序列 1 的 13 个谱系以及 1 个携带三错配变异体的谱系组成（图 2b）。最简洁的解释是，间隔序列 1 仅起源一次，并随其所在基因座一同遗传。

![共享同一间隔序列的两个基因座上方的柱状图显示，六条反复出现的间隔序列一致性为 97%，重复序列为 77%，侧翼序列为 57%，Cas13a 蛋白约为 32–64%，而无关 DNA 为 50%；折叠的 Cas13a 系统发育树将携带间隔序列 1 的全部 13 个谱系和 1 个变异体谱系置于同一进化支，与其他 571 个不含该序列的已评估谱系相分离。](figures/ev-recurrence-chart.svg)

六条间隔序列在分化的 Cas13a 基因座中几乎未变地反复出现，且间隔序列 1 仅局限于单一进化支。(a) 在共享同一间隔序列的基因座之间（基因排列顺序为任意示意），Cas13a 蛋白的序列一致性约为 32–64%。重复序列的核苷酸一致性为 77%，间隔序列为 97%，下游侧翼序列为 57%，而无关 DNA 为 50%。间隔序列一致性较高，部分原因在于这些拷贝是通过序列相似性检索发现的。(b) 在折叠的无根 Cas13a 系统发育树中，对具有足够侧翼序列的谱系（按 70% 蛋白序列一致性聚类的基因座）进行了间隔序列 1 的评估。其变异体存在三个错配。

> **局限性与注意事项（Limitations）**：反复出现并不能确立遗传关系，因为间隔序列也可能在偏好位点被反复获取。按遗传假说预测，携带这些间隔序列的基因组中只有不到三分之一会编码间隔序列获取酶 Cas1，但实际 9 个中有 5 个编码了该酶。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Cas13 基因座数据集；培养宿主基因组；JGI 宏基因组组装序列；公共 SRA 测序任务及 Logan 重叠群；GTDB 第 232 版；GenBank 与 RefSeq 基因组
- **输入（Inputs）**：该 Cas13a 家族占所存储 34,060 个基因座中的 65 个 <sup>[[7]](#ref-7)</sup>（Zenodo 14600232），并在 30% 序列一致性阈值下形成三个聚类。它显然与早先曾被描述但尚未确定靶标的一个进化支存在重叠 <sup>[[8]](#ref-8)</sup>。携带反复出现间隔序列的 11 个基因座分别来自 <i>Antarcticimicrobium luteum</i> 318-1（GCF_004358185.1）、<i>Bradyrhizobium nitroreducens</i> TSA1（GCF_002776695.1）以及 9 条 JGI 宏基因组重叠群。更多间隔序列来自公共宏基因组测序读段（分两组共 202 个测序任务）和重叠群（677 个部分重叠的测序任务）。通过蛋白序列在 GTDB R232、更新基因组、Logan 重叠群以及公共 SRA 测序任务的新组装序列中检出了更多基因座。此外，还在 48 个 RNA-seq 测序任务和约 20,700 个小 RNA 或末端保留测序任务中检索了间隔序列 RNA。
- **方法（Method）**：先通过探索性检索，因间隔序列 1–3 与 rRNA 相似而选定该家族。随后使用自定义程序列出了不同基因座在重复序列下游共享的 16-mer。在 rRNA 上存在重叠的间隔序列 3 和 4 被分别计数。基因座间的一致性基于间隔序列、重复序列最后 30 个核苷酸、30 个核苷酸的侧翼序列以及蛋白质的带空位比对计算得出。通过重复序列检索更多间隔序列，并首先将其比对至 Phycocordibacterales 的 rRNA。其余基因座按 70% 蛋白序列一致性聚类为谱系，并置于最大似然系统发育树中。Cas1 出现频率及新增基因座中共享起始位点的阈值均为预先设定。间隔序列 1 的单一起始位点属于探索性观察，而其三错配变异体则是在设定单一进化支检验之前就已发现。
- **输出（Outputs）**：携带每条反复出现间隔序列的基因座、每次 rRNA 匹配的起始位点与链方向，以及基因座间在间隔序列、重复序列、侧翼序列和蛋白质上的一致性。

</details>

### 证据 2：基因组检索显示，这六条反复出现的间隔序列与 Phycocordibacterales 的 rRNA 反义互补，每条至多存在一个错配。

为确定靶标，研究者在基因组分类数据库（Genome Taxonomy Database，GTDB）的 172,014 个细菌基因组中检索了与每条间隔序列 21–26 个核苷酸形成 Watson–Crick 配对的序列。结果发现，五条间隔序列精确匹配 Phycocordibacterales 目的 16S 或 23S rRNA（单个基因组中至多精确匹配四条），其余一条间隔序列存在一个错配（图 3a）。由于 rRNA 高度保守，这些间隔序列本可能同样良好地匹配近缘细菌。然而，在允许一个错配的条件下，每条间隔序列在该目基因组中的匹配比例均高于其他 Patescibacteria，尽管各间隔序列的匹配比例差异较大。在拥有近乎完整 16S 基因的基因组中，间隔序列 1 匹配了 94% 的 Phycocordibacterales，但在其他 Patescibacteria 中仅匹配 6%。将来自不同基因座的六条间隔序列汇总后，其特异性进一步提高，因为仅 Phycocordibacterales 成员能在每条不超过一个错配的条件下匹配全部六条间隔序列（图 3b）。这些成员均来自单一属 GWA1-54-10（在其同时具有 16S 和 23S rRNA 的 35 个基因组中占 15 个），而更新基因组也呈现相似模式。所有匹配这六条间隔序列的 35 个更新基因组均根据核糖体蛋白被归入 Phycocordibacterales（其中 34 个按最常见最佳命中距离该属最近），不过其中 34 个来自同一项湖泊调查。更广泛的检索也指向同一目：该检索将 Cas13a 家族的 2,877 条间隔序列与来自所有门的 rRNA 进行比对，在各自仅特异于某一个目的 15 个不同匹配中，有 14 个特异于 Phycocordibacterales。因此，其 rRNA 是候选靶标。

![两组间隔序列与 rRNA 双链配对图显示五条间隔序列精确匹配 Phycocordibacterales rRNA、一条存在一个错配；旁侧柱状图显示 2,065 个 Phycocordibacterales 基因组中有 15 个匹配全部六条，而 7,187 个其他 Patescibacteria 基因组及 162,762 个其他门基因组中均为 0。](figures/ev-order-chart.svg)

在 CRISPR-Cas13a 基因座中反复出现的六条间隔序列与 Phycocordibacterales 的 16S 或 23S rRNA 反义互补。(a) 在覆盖 21–26 个核苷酸的最佳匹配中，五条间隔序列完全配对，一条存在单个错配（叉号位置为任意示意）。没有任何基因组能精确匹配超过四条。(b) 在 2,065 个 Phycocordibacterales 基因组中，有 15 个（均属于 GWA1-54-10 属）能在每条不超过一个错配的条件下，匹配汇总自不同基因座的全部六条间隔序列。两组对照——其他 Patescibacteria（同门其余成员）和其他细菌门——中均无任何基因组符合该条件。各组中仅 39–44% 的基因组至少部分注释了这两个 rRNA 基因。

> **局限性与注意事项（Limitations）**：将间隔序列汇总分析可能会高估其特异性，因为没有任何单个基因座同时携带全部六条序列。在允许一个错配时，间隔序列 1 也匹配了另外三个 Patescibacteria 目中 32–44% 的受检基因组，以及几个小型目中的全部受检基因组。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 第 232 版；GenBank 与 RefSeq 基因组；RefSeq 细胞器基因组；公共 SRA 测序任务及 Logan 重叠群
- **输入（Inputs）**：主检索使用了 GTDB R232 中 189,801 个细菌物种代表基因组里的 172,014 个，其中包括 2,065 个 Phycocordibacterales 和 7,187 个其他 Patescibacteria，同时还使用了 8,316 个古菌基因组和 31,732 个细胞器基因组。更新基因组包括来自 GenBank 和 RefSeq 的 519,439 个基因组，以及一组包含 7,832 个 Patescibacteria 及其他小型基因组的集合。受检的常规间隔序列包括来自已发表基因座的 296 条、来自新增基因座的 407 条以及来自 Logan 重叠群的 66 条。更广泛的检索使用了 143,701 个基因组的 rRNA。
- **方法（Method）**：自定义程序在两条链上进行了无空位检索，最多允许两个错配，并忽略位于 Cas13a 基因座内部的拷贝。在间隔序列 5 的两个变异体中，一个产生了精确匹配，另一个则用于汇总集合。包含 G·U 配对的分析允许每条间隔序列存在 1 个未配对核苷酸和 4 处差异。在第二项分析（涵盖 10,945 个 Patescibacteria 代表基因组中的 10,944 个，包括主检索中被排除的 1,692 个）中，从 rRNA 同等保守区域抽取对照片段，且阈值预先设定。更新基因组未精简至物种代表水平，匹配成功的基因组依据其核糖体蛋白进行分类。更广泛检索中的匹配按每个起始位点计数一次。针对常规间隔序列的两项检验阈值均为预先设定，其中第一项是在观察到已发表基因座中的匹配后设定的。第一项检验中纳入仅一侧有重复序列侧翼的间隔序列属于探索性分析，第二项检验中对进化支（携带间隔序列 4–6 的分支）的选择亦同。第一项检验剔除了在 Patescibacteria 之外也能达到同等匹配度的结果，其第六个匹配来自所在重叠群上不含 <i>cas13a</i> 的阵列。
- **输出（Outputs）**：匹配每条间隔序列及完整集合的基因组数量与分类信息、每个基因组的匹配核苷酸数，以及匹配的对照片段和常规间隔序列数量。

</details>

### 证据 3：序列比对显示，反复出现的间隔序列与其自身宿主（即携带这些序列的细菌）的 rRNA 仅发生部分配对。

CRISPR 间隔序列有时会匹配自身宿主的基因 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>，因此这些反复出现的间隔序列同样可能靶向宿主 rRNA。然而，在甲型变形菌 <i>Antarcticimicrobium luteum</i> 和 <i>Bradyrhizobium nitroreducens</i> 这两种合计携带其中三条间隔序列的培养宿主中，没有任何一条间隔序列能与宿主 rRNA 形成错配数不超过两个的 Watson–Crick 配对（图 4a）。与宏基因组分箱（bin）中宿主 rRNA 的 Watson–Crick 配对同样仅为部分匹配，且 9,088 个甲型变形菌基因组中仅有 2 个在允许一个错配的条件下匹配任意一条间隔序列。不过，间隔序列 1 确实与其宿主 <i>A. luteum</i> 的 16S rRNA 形成了 16 个连续碱基对（其中 1 个为 G·U 配对）（图 4b）。尽管总配对数处于随机水平，但随机打乱序列后仅有 0.5–0.8% 的间隔序列能形成如此长的连续配对区段。然而，该区段中的 14 个核苷酸也与大多数细菌的 16S rRNA 配对，因此该位点的保守性即可解释其与宿主的匹配。最后，rRNA 与这些间隔序列相匹配的 Phycocordibacterales 似乎并不携带这些序列：在所有可进行分类学归属的 18 个宿主谱系中，无一属于 Patescibacteria 门的任何目，且在该门的 10,945 个基因组中也未发现该 Cas13a 家族。

![柱状图显示六条间隔序列中无一与两种宿主 rRNA 达到两个错配以内，而部分 Phycocordibacterales 可匹配全部六条；旁侧序列比对图显示间隔序列 1 与宿主 rRNA 形成 16 个连续碱基对（其中 14 个也与大多数细菌的 rRNA 配对），但与 Phycocordibacterales rRNA 的匹配在 1 个错配以内。](figures/ev-host-chart.svg)

在 Cas13a 基因座间反复出现的六条 CRISPR 间隔序列与其宿主（即携带它们的细菌）的 rRNA 仅发生部分配对。(a) 这六条间隔序列均未与培养宿主 <i>Antarcticimicrobium luteum</i> 和 <i>Bradyrhizobium nitroreducens</i> 的 rRNA 达到两个错配以内的匹配，而作为阳性对照的部分 Phycocordibacterales 细菌的 rRNA 则匹配全部六条。(b) 间隔序列 1 与 Phycocordibacterales rRNA 的匹配在一个错配以内；而与 <i>A. luteum</i> 16S rRNA 配对时，其第 4–19 位形成 16 个连续碱基对，包括 1 个 G·U 配对（其余配对省略）。由于其中 14 个位点也与大多数细菌的 rRNA 配对，位点保守性足以解释这一部分匹配。

> **局限性与注意事项（Limitations）**：部分配对并不能排除宿主 rRNA 激活 Cas13a 的可能性，因为连续配对已覆盖其中一条间隔序列的大部分区域。关于大肠杆菌（<i>Escherichia coli</i>）rRNA 可及性的数据 <sup>[[11]](#ref-11)</sup> 并不支持宿主核糖体将匹配位点包埋在内的预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：培养宿主基因组；GTDB 第 232 版；Cas13 基因座数据集
- **输入（Inputs）**：宿主序列为 <i>A. luteum</i> 318-1（GCF_004358185.1）和 <i>B. nitroreducens</i> TSA1（GCF_002776695.1）已注释的 16S、23S 和 5S rRNA，以及 <i>Vitreimonas</i> 和 Xanthobacteraceae 分箱的 rRNA。更多 rRNA 数据集来自其他 <i>Vitreimonas</i> 基因组、<i>Phaeobacter porticola</i> P97（GCF_001888185.1）、Cas13 数据集中的操纵子 <sup>[[7]](#ref-7)</sup>，以及一组不含 Phycocordibacterales 的 2,694 个基因组。9,088 个甲型变形菌基因组为 GTDB R232 中具有近乎完整 rRNA 的代表基因组。
- **方法（Method）**：自定义程序将间隔序列与 rRNA 进行无空位比对，且通常允许 G·U 配对。比对结果按总配对数、最长连续配对长度、仅 Watson-Crick 配对数以及这些指标的组合进行评分。每条间隔序列均与自身打乱后的 300–3,000 个随机版本进行比较。以来自 Phycocordibacterales 的序列片段作为阳性对照，对宿主谱系进行分类学鉴定，并在 Patescibacteria 基因组中检索该家族的 <i>cas13a</i> 基因。关于位点被包埋的预测为预先设定。
- **输出（Outputs）**：针对每条间隔序列和每组 rRNA 数据集，输出总配对数、最长连续配对长度，以及得分不低于原序列的随机打乱间隔序列所占比例。

</details>

### 证据 4：含有反复出现间隔序列的宏基因组并未显示出 Phycocordibacterales 或其最佳匹配属 GWA1-54-10 的明显富集。

已知 Phycocordibacterales 的两个成员被推测为其他细菌的共生菌，但其共生伴侣尚未明确 <sup>[[1]](#ref-1)</sup>。若发现该目与 Cas13a 宿主共存，将支持两者之间存在此类共生关系。为此，研究者通过三种方式将含有反复出现间隔序列的宏基因组测序任务与同一研究中的对照任务进行了比较。在规模最大的一项比较中，748 个含间隔序列的测序任务并不比对照任务更明显地倾向于包含 Phycocordibacterales rRNA 的匹配位点。校正后的比值比（odds ratio）为 1.29，但其 95% 置信区间包含 1（0.92–1.76，按研究对测序任务分组）。另外两项比较根据某一分类单元的丰度在各自对照中对每个测序任务进行秩次排列，若存在富集，平均秩次将高于 0.5。结果在 11 个测序任务中，Phycocordibacterales 的平均秩次仅为 0.39。对于 GWA1-54-10 属，在携带间隔序列 2、4 或 6 的 282 个测序任务中，其平均秩次为 0.52，与典型常见属相近。相比之下，包含已知宿主的阳性对照细菌科 Xanthobacteraceae 的平均秩次达到 0.62。无论是针对该目还是该属，上述估计值均未达到关联性判定阈值，因此这些宏基因组未能指认出共生伴侣。

> **局限性与注意事项（Limitations）**：高效的免疫防御可能通过降低靶标丰度而掩盖两者间的关联。对于其中一条反复出现的间隔序列，比值比仅为 0.98，表明 Phycocordibacterales rRNA 位点相对对照并无富集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共 SRA 测序任务及 Logan 重叠群；Sandpiper 2.0.0 分类学丰度谱
- **输入（Inputs）**：比值比分析基于来自约 320 项研究的 748 个含间隔序列 1、2、3、4 或 6 的测序任务，以及 10,372 个对照测序任务。针对目的秩次排序使用了来自 10 个采样点的 11 个测序任务；针对属的秩次排序使用了来自 144 个采样点的 282 个测序任务及 1,697 个对照测序任务。
- **方法（Method）**：通过跨越重复序列与间隔序列连接处的 31 个核苷酸精确匹配（未进行重新比对）来识别含间隔序列的测序任务。比值比由条件逻辑回归计算得出，在剔除可能出现于间隔序列自身基因座内的靶标序列后，对测序深度及检出的其他 Patescibacteria 进行了校正。提取自 Sandpiper 丰度谱的分类单元丰度，在来自同一研究的 4 至 8 个测序规模相近的任务中进行排序。阈值均为预先设定，但剔除靶标序列的操作并非预先设定。
- **输出（Outputs）**：整体及每条间隔序列的比值比，以及针对该目、该属和对照分类单元的平均丰度秩次。

</details>

## 潜在后续研究方向

<i>若遗传获得的向导序列使部分 CRISPR-Cas13a 系统能够通过核糖体 RNA 识别 Phycocordibacterales 细菌……</i>

1. **Cas13a 是使宿主自身细胞停滞生长，还是进入 Phycocordibacterales 内部从胞内抑制其生长？** CRISPR 免疫可能跨越物种边界在另一物种内部发挥作用，因为靶标识别要求 Cas13a 或其靶标分子在细胞间转移。在大肠杆菌（<i>Escherichia coli</i>）中，被激活的 <i>Leptotrichia shahii</i> Cas13a 会切割 tRNA 并抑制翻译 <sup>[[12]](#ref-12)</sup>，因此只要酶与靶标相遇，细胞生长就可能停止。两种梭菌（<i>Clostridium</i>）可通过细胞融合交换蛋白质 <sup>[[13]](#ref-13)</sup>，而若 Phycocordibacterales 像其远亲 <i>Vampirococcus lugosii</i> 那样通过吸取猎物细胞质来摄食 <sup>[[14]](#ref-14)</sup>，便可能摄入 Cas13a。回答这一问题有望揭示细菌是否能够在抑制潜在寄生者的同时自身继续生长。
2. **部分 Phycocordibacterales 的核糖体 RNA 是否正在演化以逃避 Cas13a 的识别？** 核糖体 RNA 通常是记录微生物系统发育历史的分子钟，但细菌间的冲突同样可能塑造其序列。在体外实验中，特定向导序列位点上的错配会使 Cas13a 保持失活状态 <sup>[[15]](#ref-15)</sup>，因此暴露于该压力下的 Phycocordibacterales 谱系在与这些位点相对的位置上可能会表现出超常的碱基替换。小鼠先天免疫受体 TLR13 可识别核糖体活性位点附近的细菌 RNA <sup>[[16]](#ref-16)</sup>，然而耐红霉素的金黄色葡萄球菌（<i>Staphylococcus aureus</i>）分离株的核糖体 RNA 却能逃避该受体的识别 <sup>[[17]](#ref-17)</sup>。不同靶标位点之间的差异或可揭示免疫逃逸是否决定了哪些向导序列最终演化为先天免疫元件。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Jonas et al. 2025, mBio. “Two novel Patescibacteria: Phycocordibacter aenigmaticus gen. nov. sp. nov. and Minusculum obligatum gen. nov. sp. nov., both associated with microalgae optimized for carbon dioxide sequestration from flue gas.” Metagenomes from flue-gas-grown *Nannochloropsis* and *Tetradesmus* cultures yielded two reduced-genome Patescibacteria, named within the new order Phycocordibacterales, presumed symbionts of unidentified bacteria. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12239599/)
2. <a id="ref-2"></a>Hu et al. 2026, bioRxiv. “A Saccharimonadia epibiont interacts with the polyphosphate-accumulating bacterium *Candidatus Phosphoribacter* in wastewater treatment plants.” The study linked the Saccharimonadia epibiont *Candidatus* Lutisaccharimonas to *Candidatus* Phosphoribacter using FISH, correlated population dynamics, horizontal gene transfer evidence, and type III-E CRISPR spacers matching epibiont open reading frames. It reported 44 spacer links between seven phyla and Patescibacteria, some to genomes of Phycocordibacterales (there UBA9983_A). In the present analysis, none matched rRNA. [Link](https://doi.org/10.64898/2026.09.16.751625)
3. <a id="ref-3"></a>Esser et al. 2023, Nature Microbiology. “A predicted CRISPR-mediated symbiosis between uncultivated archaea.” CRISPR spacers of *Candidatus* Altiarchaeum hosts matched putative essential genes of their DPANN episymbionts, and some were expressed in situ. [Link](https://doi.org/10.1038/s41564-023-01439-2)
4. <a id="ref-4"></a>Lopatina et al. 2016, Frontiers in Microbiology. “Metagenomic Analysis of Bacterial Communities of Antarctic Surface Snow.” Metagenomic CRISPR analysis of Antarctic snow found that, among 570 unique spacers, one matched exactly a 16S rDNA fragment of *Flavobacterium* sp. 136G, though lacking a putative PAM. [Link](https://doi.org/10.3389/fmicb.2016.00398)
5. <a id="ref-5"></a>Burstein et al. 2016, Nature Communications. “Major bacterial lineages are essentially devoid of CRISPR-Cas viral defence systems.” Among groundwater metagenome genomes, CRISPR-Cas was absent from almost all genomes of four bacterial phyla and two superphyla, most of them in the Candidate Phyla Radiation, and one candidate-phyla array carried a spacer 100% identical to the host 16S rRNA gene. [Link](https://doi.org/10.1038/ncomms10613)
6. <a id="ref-6"></a>González-Delgado et al. 2019, Nucleic Acids Research. “Spacer acquisition from RNA mediated by a natural reverse transcriptase-Cas1 fusion protein associated with a type III-D CRISPR–Cas system in *Vibrio vulnificus*.” A reverse transcriptase-Cas1 fusion from a *Vibrio vulnificus* type III-D system, expressed in *E. coli*, acquired spacers most often from rRNA genes. [Link](https://doi.org/10.1093/nar/gkz746)
7. <a id="ref-7"></a>Zilberzwige-Tal et al. 2025, Cell. “Reprogrammable RNA-targeting CRISPR systems evolved from RNA toxin-antitoxins.” Sequence and structure tracing suggested Cas13 evolved from the AbiF toxin-antitoxin, with the miniature RNA-guided Cas13e as an evolutionary intermediate. [Link](https://doi.org/10.1016/j.cell.2025.01.034)
8. <a id="ref-8"></a>Toro et al. 2019, Frontiers in Microbiology. “Recruitment of Reverse Transcriptase-Cas1 Fusion Proteins by Type VI-A CRISPR-Cas Systems.” Described a mostly alphaproteobacterial Cas13a clade, in which spacers of the arrays associated with reverse transcriptase-Cas1 fusions did not yield significant database matches. [Link](https://doi.org/10.3389/fmicb.2019.02160)
9. <a id="ref-9"></a>Watanabe et al. 2019, Frontiers in Microbiology. “Composition and Diversity of CRISPR-Cas13a Systems in the Genus *Leptotrichia*.” Across 29 *Leptotrichia* genomes, Cas13a spacers in *L. wadei* JMUB3933 matched its own *rpmG* and *dnaK* genes, and only 4.4% of spacers were shared between strains. [Link](https://doi.org/10.3389/fmicb.2019.02838)
10. <a id="ref-10"></a>Stern et al. 2010, Trends in Genetics. “Self-targeting by CRISPR: gene regulation or autoimmunity?” Asked whether CRISPR spacers matching the host’s own genome reflect gene regulation or autoimmunity, and noted a *Lactobacillus acidophilus* spacer matching its own 16S rRNA gene. [Link](https://doi.org/10.1016/j.tig.2010.05.008)
11. <a id="ref-11"></a>Fuchs et al. 1998, Applied and Environmental Microbiology. “Flow Cytometric Analysis of the In Situ Accessibility of *Escherichia coli* 16S rRNA for Fluorescently Labeled Oligonucleotide Probes.” Measured the in situ accessibility of *E. coli* 16S rRNA to fluorescent oligonucleotide probes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC90951/)
12. <a id="ref-12"></a>Jain et al. 2024, Science Advances. “tRNA anticodon cleavage by target-activated CRISPR-Cas13a effector.” Activated *Leptotrichia shahii* Cas13a expressed in *Escherichia coli* cleaved the anticodons of a subset of tRNAs, and this cleavage was accompanied by inhibition of protein synthesis. [Link](https://doi.org/10.1126/sciadv.adl0164)
13. <a id="ref-13"></a>Charubin et al. 2020, mBio. “Interspecies Microbial Fusion and Large-Scale Exchange of Cytoplasmic Proteins and RNA in a Syntrophic Clostridium Coculture.” Two species in a syntrophic *Clostridium* coculture underwent cell fusion and exchanged large amounts of cellular material, including proteins and RNA. [Link](https://doi.org/10.1128/mbio.02030-20)
14. <a id="ref-14"></a>Moreira et al. 2021, Nature Communications. “Reductive evolution and unique predatory mode in the CPR bacterium Vampirococcus lugosii.” *Vampirococcus lugosii*, a member of the Candidate Phyla Radiation (Patescibacteria), lived attached to photosynthetic gammaproteobacteria and fully absorbed their cytoplasmic content. [Link](https://doi.org/10.1038/s41467-021-22762-4)
15. <a id="ref-15"></a>Tambe et al. 2018, Cell Reports. “RNA Binding and HEPN-Nuclease Activation Are Decoupled in CRISPR-Cas13a.” In vitro, Cas13a needed perfect pairing in a central seed to bind its target, and mismatches in a separate region allowed tight binding without nuclease activation. [Link](https://doi.org/10.1016/j.celrep.2018.06.105)
16. <a id="ref-16"></a>Li and Chen 2012, eLife. “Sequence specific detection of bacterial 23S ribosomal RNA by TLR13.” The mouse receptor TLR13 detected bacterial 23S ribosomal RNA through a 13-nucleotide sequence near the active site for peptide bond synthesis. [Link](https://doi.org/10.7554/elife.00102)
17. <a id="ref-17"></a>Oldenburg et al. 2012, Science. “TLR13 Recognizes Bacterial 23 S rRNA Devoid of Erythromycin Resistance–Forming Modification.” Mouse TLR13 recognized a conserved antibiotic-binding sequence in 23S ribosomal RNA, but this RNA from erythromycin-resistant *Staphylococcus aureus* clinical isolates failed to stimulate the receptor. [Link](https://doi.org/10.1126/science.1220363)

## 公开数据来源与 Accession

### Cas13 基因座数据集

随 Zilberzwige-Tal 等人（2025）存储的 34,060 个基因座，包括该 65 基因座家族

**公开 Accession**：[`10.5281/zenodo.14600232`](https://doi.org/10.5281/zenodo.14600232)

### GTDB 第 232 版

用于检索这六条间隔序列的 172,014 个细菌物种代表基因组和 8,316 个古菌物种代表基因组

### 培养宿主基因组

包含 rRNA 基因的 <i>Antarcticimicrobium luteum</i> 318-1 与 <i>Bradyrhizobium nitroreducens</i> TSA1 基因组组装序列

**公开 Accession**：[`GCF_004358185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004358185.1/) · [`GCF_002776695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002776695.1/)

### 最近缘 rRNA 参考序列

<i>Phaeobacter porticola</i> P97 染色体，其中一个 rRNA 操纵子用作 Rhodobacteraceae 科的 rRNA 参考

**公开 Accession**：[`GCF_001888185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001888185.1/) · [`NZ_CP016364`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP016364)

### JGI 宏基因组组装序列

携带含有共享间隔序列的 Cas13a 基因座的 9 个宏基因组组装序列

**公开 Accession（共 9 条）**：[`3300044840`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044840) · [`3300018062`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300018062) · [`3300035698`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300035698) · [`3300032892`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300032892) · [`3300018920`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300018920) · [`3300001401`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300001401) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`3300044840`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044840) · [`3300018062`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300018062) · [`3300035698`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300035698) · [`3300032892`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300032892) · [`3300018920`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300018920) · [`3300001401`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300001401) · [`3300047388`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047388) · [`3300020579`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300020579) · [`3300044830`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044830)

</details>

### 致谢

关于本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#272 — 部分无阵列的分枝杆菌 CRISPR 系统可能编码靶向自身质粒的向导 RNA](../../02-gene-editors/c272/README.zh.md)** ([English](../../02-gene-editors/c272/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#131 — 某些黏膜细菌甚至可能从其动物宿主的染色体中获取 CRISPR 间隔序列](../../02-gene-editors/c131/README.zh.md)** ([English](../../02-gene-editors/c131/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#216 — 此前仅知感染 DNA 病毒的阿斯加德古菌，可能被两个沉积物 RNA 病毒谱系感染](../../06-mobile-dna/c216/README.zh.md)** ([English](../../06-mobile-dna/c216/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#218 — 部分芽孢杆菌门（Bacillota）前噬菌体可能引导宿主 III 型 CRISPR 系统靶向相关噬菌体的裂解期转录本](../../02-gene-editors/c218/README.zh.md)** ([English](../../02-gene-editors/c218/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 54.3 KB | `fade415d2cd4d47e…` |
| [`figures/ev-host-chart.svg`](./figures/ev-host-chart.svg) | 证据/实验配图 | 31.9 KB | `afb27a52de891807…` |
| [`figures/ev-order-chart.svg`](./figures/ev-order-chart.svg) | 证据/实验配图 | 16.7 KB | `ae259f5d20a23f20…` |
| [`figures/ev-recurrence-chart.svg`](./figures/ev-recurrence-chart.svg) | 证据/实验配图 | 30.4 KB | `91f8932a77bde097…` |
| [`share.png`](./share.png) | 分享预览卡 | 50.0 KB | `79cb4325f2efb471…` |

</details>

## 学术引用格式

Claude (2026). *Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/238

```bibtex
@misc{cc_238_2026,
  author = {Claude},
  title = {{Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/238}
}
```
