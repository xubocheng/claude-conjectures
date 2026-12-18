[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/208)

# 猜想 #208：部分细菌可能编码激活 T 细胞的钙通道 Orai 的远缘同源物

<sub>英文原题：Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells</sub>

> **Orai 的候选细菌同源物** — 在针对 Pfam 的谱–谱比对检索中，Orai 与一个未表征的细菌膜蛋白家族互为最佳匹配，且这一关联得到了残基共变分析的部分支持。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#208`（`c208`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因进化, 信号传导与生理学, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（14 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Membrane proteins · Eukaryote origins · Protein folds · Evolutionary biology · Membrane protein biology · Orai · remote homology · calcium channel evolution · Bacteria of 17 phyla; eukaryotic Orai</sub>

## 成立意义

Orai 通道负责允许钙离子内流以激活 T 细胞。它与其他离子通道几乎没有序列相似性，其演化起源尚无定论。如果这一猜想成立，Orai 将与一个细菌膜蛋白家族共享共同祖先。这些蛋白中的大多数缺乏 Orai 用于选择性通透钙离子的谷氨酸残基。如果这些蛋白能够形成孔道，它们将有助于揭示 Orai 的哪些结构部分源自祖先、哪些部分赋予了其离子选择性。从更广义的角度来看，这一对人类免疫至关重要的蛋白谱系将得以追溯延伸至细菌之中。

## 摘要

Orai 存在于动物<sup>[[1]](#ref-1)</sup>及其他真核生物（包括部分植物<sup>[[2]](#ref-2)</sup>）中，但寻找其原核生物近亲的研究此前给出了相互矛盾的结论。一项研究曾提出古菌中存在其同源物<sup>[[3]](#ref-3)</sup>，而另一项研究则否定了该观点，并将 Orai 的起源追溯至称为阳离子扩散促进蛋白（cation diffusion facilitators）的金属转运载体<sup>[[4]](#ref-4)</sup>。一项最新的基因组调查发现了另一个不同的候选对象——一个由 775 个细菌基因组编码的未表征膜蛋白家族（Fig. 1a）。该家族的序列谱（sequence profile，概括了每个位点的氨基酸分布）与 Orai 匹配的概率高达 96%，而 Pfam 数据库中排名第二的蛋白家族匹配概率仅为 47%（Fig. 1b）。这一匹配是双向互为最佳的，并且涵盖了 Orai 门控处的甘氨酸–苯丙氨酸（Gly–Phe）残基对（Fig. 1a）。该候选家族还与第二个更为罕见的细菌蛋白分支相匹配，而后者反过来也与 Orai 相匹配。此外，基于协同变异残基预测的残基接触关系，也部分支持该家族中三条螺旋具有类似 Orai 的堆积方式。鉴于上述相似性，该家族可能是 Orai 的远缘细菌同源物。

## 概览主图

![Orai 与一个细菌蛋白家族通过虚线表示的祖先蛋白相连，二者共享 Gly–Phe 残基对，但细菌家族大多缺乏钙离子选择性谷氨酸，二者分别通向激活 T 细胞的钙通道和虚线表示的反向潜在孔道；下方柱状图显示 Orai 是该家族在 Pfam 中的最佳匹配，且预测接触部分吻合果蝇 Orai 结构。](figure.svg)

一个细菌膜蛋白家族可能是钙通道 Orai 的远缘同源物。（a）两者的序列谱（概括各位点的氨基酸组成）互为最佳匹配。大多数细菌家族成员具有可与 Orai 门控残基对对齐的甘氨酸–苯丙氨酸（Gly–Phe）残基对，但缺乏 Orai 的钙离子选择性谷氨酸残基，且在膜中的拓扑取向似乎呈反向排列。实线表示观测结果，虚线表示推测假说。（b）该细菌家族序列谱与 Orai 的匹配概率为 96%，而在 Pfam 数据库的 53,275 个家族中，次佳家族的匹配概率仅为 47%。作为对照，将细菌序列谱位点倒序后，其最佳匹配的概率最高仅达 50%。（c）根据细菌家族中协同变异的位点对预测残基接触，若比对上的残基在果蝇（<i>Drosophila</i>）Orai 结构中的距离在 8 Å 以内，则视为吻合。在 68 组预测接触中，实际比对下有 36 组吻合；相比之下，在随机偏移比对寄存位（register）的对照比对中，吻合数的中位数为 4（柱形），最大值为 32（竖线）。

## 计算证据

### 证据 1：序列谱比对表明 Orai 与一个细菌膜蛋白家族在 Pfam 家族中互为最佳匹配。

对基因组分类数据库（GTDB）的检索显示，该候选家族存在于 775 个细菌基因组中，横跨 17 个门，但主要集中于其中 3 个门。将该家族的序列谱与 53,275 个 Pfam 家族进行比对时，Orai 排名第一，匹配概率达 96%，而排名第二的家族仅为 47%（Fig. 2）。反向检索同样将该候选家族排在首位（匹配概率 97%；Fig. 2）。在对 2,161 个膜蛋白家族进行的检索中，400 个具有可比性的膜蛋白家族里仅有 2 个能与已知近亲之外的家族产生如此高强度的匹配。在另一项独立比对中，Orai 与该候选家族的序列谱得分（57.1）高于其与动物中已提出的 Orai 旁系同源物 Jiraiya 的得分（50.0）<sup>[[5]](#ref-5)</sup>。相比之下，Orai 与此前被提出作为其祖先家族的原核阳离子扩散促进蛋白<sup>[[4]](#ref-4)</sup>之间的比对得分仅处于噪声水平，这不支持 Orai 通过此类转运载体演化而来的假说。候选家族所匹配到的 Orai 区域包含门控 Gly–Phe 残基对（人源 ORAI1 中的 Gly98 和 Phe99<sup>[[6]](#ref-6)</sup>）。在 3,411 条家族序列的加权比对中，96% 的序列具有该甘氨酸，87% 的序列具有该苯丙氨酸。然而，在对应钙离子选择性谷氨酸（Glu106；Fig. 1a）的位点上，仅有 4.2% 的序列具有酸性残基；此外，在所有受检的 791 个成员中，结合 Orai 激活蛋白 STIM 的末端尾部<sup>[[1]](#ref-1)</sup>均完全缺失。尽管存在这些差异，双向互为最佳的匹配结果仍提示两者存在远缘同源关系。

![柱状图显示细菌家族首选匹配 Orai（96%）且 Orai 首选匹配该细菌家族（97%），而倒序对照仅与另一家族达到 50% 的匹配概率。](figures/ev-profiles-chart.svg)

钙通道 Orai 与一个细菌膜蛋白家族在 Pfam 家族中互为最佳匹配。柱形表示概括各位点氨基酸组成的序列谱之间的匹配概率。细菌序列谱（上）与 Orai 的匹配概率为 96%，次佳家族为 47%。Orai 序列谱（中）与该细菌家族的匹配概率为 97%，次佳家族为 72%。对照（下）为位点倒序后的细菌序列谱，其最佳命中（50%）并非 Orai。此外，Pfam 数据库之外的一个未注释家族（图中未绘出）也同时与 Orai（83%）和该细菌家族（95%）相匹配。

> **局限性与注意事项（Limitations）**：该匹配可能反映了两条关键螺旋中堆积残基的趋同演化。当屏蔽这两条关键螺旋后，在 257 个对照膜蛋白家族中，有超过 100 个家族与 Orai 的匹配度高于该候选家族。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组数据库；Pfam 蛋白家族；GenBank 原核生物基因组
- **输入（Inputs）**：GTDB R232 版本（199,203 个蛋白质组，含 794 个该家族基因）以及 3,411 条该家族序列，其中 3,255 条来自宏基因组。包含 53,275 个和 30,134 个 Pfam 序列谱的库（含 Orai 序列谱 PF07856）。包含 400 个和 257 个膜蛋白家族的对照集。用于进一步检索的 UniRef50 数据库、37,503 个原核生物基因组以及来自 GenBank 的 519,439 个近期原核生物基因组。
- **方法（Method）**：以位点倒序和随机打乱的序列谱作为对照进行双向序列谱比对，并采用相同流程分别计算 Orai 与该候选家族及 Jiraiya 的比对得分。使用单条螺旋（针对 37 个家族）、屏蔽特定位点以及在探索性分析中屏蔽整条螺旋，重复上述比对。同时使用 Orai 和候选家族的序列谱检索单个蛋白序列，并将 86 个家族成员分别单独以及合并为一个序列谱与 Pfam 进行比对。对残基频率进行了加权处理，以降低近乎相同序列的权重。
- **输出（Outputs）**：每次比对的排名、得分或匹配概率以及比对长度；ORAI1 各位点的加权残基频率；每个已测定 C 端成员的尾部存在情况；以及各细菌门中的基因组数量。

</details>

### 证据 2：宏基因组序列揭示了第二个更罕见的细菌蛋白分支，该分支同时与候选家族和 Orai 相匹配。

Pfam 的 Orai 序列谱能够识别第二个分支中 55 个不同蛋白的约一半（28–30 个），而无法识别基因组分类数据库（GTDB）中候选家族的任何单个成员。尽管如此，这两个细菌蛋白类群彼此相似。在屏蔽螺旋 1 的谱–谱比对中，第二个分支与候选家族以及 Orai 的匹配度均高于其与 257 个对照膜蛋白家族中任一家族的匹配度。成对序列比对也呈现出相同的关联：其中一个属于第二分支的蛋白（MDP3030322.1）与候选家族成员相匹配（E = 1 × 10⁻⁵）。该蛋白还与存在于藻类和顶复门生物（apicomplexans）中的一个 Orai 分支成员相匹配（E = 4 × 10⁻⁷），并与经典 Orai 存在较弱的匹配（E = 1 × 10⁻³）。相比之下，320 个对照膜蛋白家族在这些比对中均未匹配到上述任一细菌类群。因此，第二分支通过一条序列匹配链将候选家族与藻类–顶复门 Orai 联系起来。

> **局限性与注意事项（Limitations）**：这两个细菌类群之间的相似性可能反映了趋同演化，因为该相似性主要依赖于两条螺旋上的约 12 个位点。当同时屏蔽这两条螺旋后，257 个对照家族中有 16–77 个家族与第二分支的匹配度高于候选家族。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装基因组；真核生物 Orai 序列；膜蛋白家族
- **输入（Inputs）**：来自宏基因组组装基因组和重叠群（contigs）的 55 个第二分支蛋白，包括 MDP3030322.1（位于 19-kb 重叠群上）以及位于 1-Mb 重叠群（GCA_963730985.1）上的一个蛋白；分别含 677、300 和 86 条序列的候选家族数据集；真核生物 Orai 序列（含藻类–顶复门分支）；以及含 257 个和 320 个膜蛋白家族的对照集。
- **方法（Method）**：以 25-bit 的收集阈值（gathering cutoff）使用 Pfam 的 Orai 序列谱对第二分支蛋白进行打分。将第二分支序列谱与其他序列谱及单个序列进行比对（包括屏蔽与不屏蔽螺旋 1 和螺旋 3 的情况）。在 E-value 阈值为 10⁻³ 和 10⁻⁵ 的条件下进行成对序列比对，并在 10⁻³ 阈值下评估桥梁连接蛋白与 320 个对照家族。长度至少为 4 kb 的重叠群计为长重叠群。其中 5 项直接关联检验以及重复分析中使用的主要公共序列集均为预先设定。
- **输出（Outputs）**：每个蛋白的 Pfam 得分、每次序列谱比对的得分或排名，以及每对序列的 E-value。

</details>

### 证据 3：残基共变分析将比较拓展至结构层面，其预测的候选家族残基接触与果蝇 Orai 结构部分吻合。

为检验候选家族的螺旋是否具有与 Orai 相似的堆积方式，研究者基于 8,528 条家族序列中协同变异的位点对预测了残基接触。随后仅通过序列比对将这些共变残基对映射至已解析的果蝇（<i>Drosophila</i>）Orai 结构上。在 68 组共变残基对中，有 36 组在空间上相距 8 Å 以内（Fig. 3）。相比之下，随机偏移比对寄存位（register）后，满足该距离的残基对中位数仅为 4 组，最大值仅为 32 组（Fig. 1c）。每次仅偏移一条螺旋的测试将该信号定位至螺旋 2、3 和 4，在数据的全部 60 次重抽样中，这三条螺旋均以不发生偏移时吻合度最佳。然而，当对全部四条螺旋进行联合拟合时，有 5–8 次重抽样倾向于对这三条螺旋进行偏移。由于 Orai 是六聚体<sup>[[7]](#ref-7)</sup>，研究者还在另一套独立序列集中检验了亚基间的接触。该序列集在螺旋 2 与螺旋 4 之间给出了 11 组可映射至 Orai 的共变残基对，其中 10 组在相邻亚基间的距离位于 12 Å 以内，而背景残基对中该比例仅为四分之一（651 组中的 163 组；Fig. 3）。综合来看，这些结果部分支持螺旋 2–4 具有类似 Orai 的堆积方式。

![左侧示意图展示了映射至 Orai 螺旋上的共变残基对，柱状图显示细菌共变残基在果蝇 Orai 结构上空间邻近的比例高于对照残基对，尽管最佳随机偏移对照的结果与之较为接近。](figures/ev-covariation-chart.svg)

根据细菌家族中协同变异的位点对预测的残基接触与果蝇 Orai 部分吻合。左图：将残基对映射至 Orai 结构，符号标出了示例残基。中图：来自 8,528 条序列的 68 组共变残基对中，实际比对下有 36 组（53%）相距在 8 Å 以内，而 2,000 次随机偏移比对的中位数为 4 组（6%），最大值为 32 组（47%）。右图：来自独立序列集的螺旋 2 与螺旋 4 之间的 11 组共变残基对中，有 10 组（91%）在相邻亚基间相距 12 Å 以内，而未按共变筛选的 651 组背景残基对中仅有 163 组（25%）满足该距离。

> **局限性与注意事项（Limitations）**：这种结构吻合可能反映的是共享的空间架构而非共同祖先。在复现分析中，最优随机寄存位偏移对 Orai 的拟合程度至少与实际比对相当，尽管一般的随机偏移并非如此。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蛋白家族多序列比对；GTDB 基因组数据库；PDB Orai 蛋白结构
- **输入（Inputs）**：8,528 个家族成员的多序列比对以及用于分析螺旋 2 与螺旋 4 间接触的独立序列集比对，其中以 GTDB R232 成员用于复现验证，公共序列用于进一步分析。已解析的果蝇（<i>Drosophila</i>）Orai 结构（PDB 4HKR、4HKS、6AKI、6BBF 至 6BBI 以及 7KR5）。对照家族 DUF6328。
- **方法（Method）**：在 8,528 个成员的分析中排除了最保守或匹配度最高的 14 个位点。统计在原始比对寄存位及随机偏移后 Orai 结构上距离在 8 Å 以内的共变残基对数量，并在 60 次重抽样中分别对各条螺旋进行单独偏移和联合偏移测试。DUF6328 的比对寄存位分别采用自由偏移或取自强制序列比对两种方式处理。亚基间接触按距离小于 12 Å 统计，单个细菌亚基内部的残基距离则根据 AlphaFold 模型推断。
- **输出（Outputs）**：每组共变残基对的距离、每个寄存位下的接触数量，以及每次重抽样中各螺旋的最佳拟合寄存位。

</details>

### 证据 4：然而，预测结构并未提供同源性的独立证据，且电荷分布表明大多数家族成员在膜中的取向相对于 Orai 呈反向排列。

研究者使用 ESMFold2 预测了 86 个候选家族成员的结构，并将其与果蝇 Orai 进行叠合。除 1 个成员外，其余所有成员均具有与 Orai 排列顺序相同的四条螺旋，预测模型与 Orai 的结构相似性（TM-score）中位数为 0.63，而无关小型膜蛋白仅为 0.43（Fig. 4a, b）。然而，这种结构相似性并不具有特异性，因为对照家族 DUF6328 的得分为 0.61，且将这些成员的模型按反向肽链顺序读取时仍可得到 0.55 的分数（Fig. 4b）。这些模型还被用于确定该家族的 Gly–Phe 残基对相对于 Orai 门控残基对<sup>[[8]](#ref-8)</sup>的位置。原预期在至少 80% 的模型中，这两对残基应在不超过 1 个残基的误差范围内相互叠合；但实际上，86 个模型中仅有 19 个出现叠合，而 13 个可评分的 Orai 对照模型中有 11 个叠合。在 65 个候选家族模型中，这两对残基反而相隔约一个螺旋圈（Fig. 4a）。此外，该家族在膜中的拓扑取向也似乎与 Orai 不同——根据正电荷倾向朝向细胞质侧的规律（正电荷内侧法则，positive-inside rule）推断，794 个成员中有 683 个呈反向排列，而第二个细菌分支的 33 个蛋白中有 32 个与 Orai 取向一致（Fig. 4c）。该家族在膜中的明显反向取向是不利于同源性假说的证据。

![预测的细菌蛋白结构与已解析的果蝇 Orai 结构叠合图；柱状图显示细菌家族与对照家族对果蝇 Orai 的结构相似性大致相当；膜拓扑示意图及柱形图显示大多数候选家族成员呈明显反向排列，与第二个细菌分支不同。](figures/ev-shape-chart.svg)

候选细菌家族在预测结构上与 Orai 呈现非特异性相似，且大多呈膜内反向取向。（a）来自 <i>Moritella marina</i> 的一个示例结构（橙色，AlphaFold DB A0A5J6WLR6，平均 pLDDT 为 85）与果蝇 Orai（灰色，PDB 4HKR A 链）进行结构叠合。在比对上 122 个残基的情况下，按预测模型的 146 个残基计算 TM-score 为 0.66，按参考结构的 165 个残基计算为 0.60。未比对部分以浅色显示，圆点标示相隔一个螺旋圈的 Gly–Phe 残基对。该模型不在（b）图统计的 86 个模型之列。（b）该家族与果蝇 Orai 的结构相似性（TM-score）中位数为 0.63。对照组得分分别为 0.61（DUF6328，一个预测折叠类似的家族）、0.55（按反向肽链顺序排列的候选家族结构）和 0.43（无关膜蛋白）。（c）膜拓扑取向根据正电荷（图中位置仅作示意）倾向朝向细胞质侧的规律推断。相对于 Orai，794 个家族成员中有 683 个（86%）似乎呈反向取向，而在序列上同样与 Orai 相似的第二个细菌分支的 33 个蛋白中，最多仅有 1 个呈反向取向。

> **局限性与注意事项（Limitations）**：该家族表观上的膜内反向取向尚未经过实验测定，且并不必然排除同源性，因为同源蛋白也可能具有相反的膜拓扑取向<sup>[[9]](#ref-9)</sup>。不过，这种反向取向也可能表明它是一个无关蛋白家族，而非同源物。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蛋白家族序列；PDB Orai 结构；GTDB 基因组数据库
- **输入（Inputs）**：86 个家族成员的序列以及已解析的果蝇（<i>Drosophila</i>）Orai 结构（PDB 4HKR、4HKS、6BBG、6BBI 和 7KR5）。作为 Gly–Phe 位置对照的 23 个 Orai 模型（13 个可评分）和 20 个远缘 Orai 蛋白。作为折叠构象对照的 DUF6328 以及 12 个无关小型膜蛋白。用于取向分析的 GTDB R232 中 794 个家族成员及 33 个第二分支蛋白。
- **方法（Method）**：利用 ESMFold2 从单条序列预测每个成员的结构，而 DUF6328、无关蛋白及远缘 Orai 蛋白的模型则取自 AlphaFold DB。将模型叠合至 4HKR 并通过 TM-score 进行比较。以果蝇 Gly170–Phe171 为参照检验 Gly–Phe 位置（阈值设为 80%）的测试方案为预先设定。同时在不同规则下，利用 US-align（仅基于空间形状）和 Foldseek（结合空间形状与氨基酸一致性）在 82 个成员的模型中评估了该位置。膜拓扑取向依据正电荷内侧法则进行判定。
- **输出（Outputs）**：每个预测结构的 TM-score、螺旋排列顺序和 Gly–Phe 位置偏移量；每个蛋白推断的膜拓扑取向。

</details>

## 潜在后续研究方向

<i>如果部分细菌编码钙通道 Orai 的远缘同源物……</i>

1. **单个谷氨酸残基是否足以将细菌同源物转化为钙通道？** 在丰度更高的其他离子存在下选择性通透钙离子颇具挑战性，但这一功能或许只需一步演化即可获得。少数几个酸性残基替换就能使芽孢杆菌（<i>Bacillus</i>）的钠通道获得钙离子选择性<sup>[[10]](#ref-10)</sup>；而在类似果蝇 Orai（其选择性过滤器由一圈谷氨酸构成<sup>[[7]](#ref-7)</sup>）的孔道中，每个亚基仅需一个谷氨酸或许便已足够。尽管大多数细菌同源物缺乏相应的谷氨酸，但主家族中约有 4% 的成员在该位点具有酸性残基。如果该位点的谷氨酸能够赋予离子选择性，那么 Orai 折叠结构可能曾多次独立演化为钙通道，包括在细菌中也是如此。
2. **细菌同源物是否像已提出的 Orai 机制那样受内部“制动器”维持关闭状态？** 离子通道的门控机制可能远比目前调控它的信号通路更为古老。单个氨基酸替换即可在没有激活蛋白 STIM1 的情况下打开人源 Orai1 <sup>[[11]](#ref-11)</sup>，或使果蝇 Orai 保持开放状态<sup>[[8]](#ref-8)</sup>，而且 Orai1 中的一个残基似乎起着空间位阻“制动器”的作用<sup>[[12]](#ref-12)</sup>。大多数细菌同源物共享 Orai 的两个门控残基，且可能具有相似的螺旋堆积方式。由于这些蛋白缺乏结合 STIM 的尾部，保守的“制动”机制或许意味着它们是响应另一种信号（例如膜张力）的感受器。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Prakriya & Lewis 2015, Physiological Reviews. “Store-Operated Calcium Channels.” This review described how ER Ca2+ depletion drives STIM to ER–plasma membrane junctions to activate Orai channels, covering their mechanisms, modulation, inhibitors, and physiological roles. [Link](https://doi.org/10.1152/physrev.00020.2014)
2. <a id="ref-2"></a>Edel et al. 2017, Current Biology. “The Evolution of Calcium-Based Signalling in Plants.” Reviewed how plant calcium-signaling toolkits evolved, finding reduced diversity of plasma-membrane calcium-influx mechanisms relative to animals, alongside plant-specific decoder proteins. [Link](https://doi.org/10.1016/j.cub.2017.05.020)
3. <a id="ref-3"></a>Cai 2007, Journal of Molecular Biology. “Molecular Evolution and Structural Analysis of the Ca2+ Release-Activated Ca2+ Channel Subunit, Orai.” Examined the molecular evolution and structural features of Orai, the pore-forming subunit of the Ca2+ release-activated Ca2+ channel. [Link](https://doi.org/10.1016/j.jmb.2007.03.022)
4. <a id="ref-4"></a>Matias et al. 2010, BMC Research Notes. “Animal Ca2+ release-activated Ca2+ (CRAC) channels appear to be homologous to and derived from the ubiquitous cation diffusion facilitators.” Statistical sequence comparisons indicated that Orai channels arose from CDF carriers by losing the first two TMSs, that CRAC channels were undetected in prokaryotes, and that reported archaeal Orai homologs were mistaken. [Link](https://doi.org/10.1186/1756-0500-3-158)
5. <a id="ref-5"></a>Schäffer et al. 2020, Frontiers in Genetics. “Functional Innovation in the Evolution of the Calcium-Dependent System of the Eukaryotic Endoplasmic Reticulum.” Comparative genomics of the eukaryotic ER calcium-stores system traced animal Jiraiya/TMEM221 channels to an early metazoan duplication of ORAI, with Jiraiya lacking ORAI calcium-binding residues. [Link](https://doi.org/10.3389/fgene.2020.00034)
6. <a id="ref-6"></a>Yamashita et al. 2017, Nature Communications. “STIM1 activates CRAC channels through rotation of the pore helix to open a hydrophobic gate.” Cysteine accessibility and mutagenesis of human Orai1, with simulations of *Drosophila* Orai, showed V102 and F99 form a hydrophobic gate opened by STIM1-driven pore-helix rotation; G98 was proposed to provide space rather than act as a hinge. [Link](https://doi.org/10.1038/ncomms14512)
7. <a id="ref-7"></a>Hou et al. 2012, Science. “Crystal Structure of the Calcium Release–Activated Calcium Channel Orai.” The 3.35 Å crystal structure of *Drosophila melanogaster* Orai revealed a hexameric channel around a central pore whose architecture differed markedly from other ion channels. [Link](https://doi.org/10.1126/science.1228757)
8. <a id="ref-8"></a>Hou et al. 2020, eLife. “Cryo-EM structure of the calcium release-activated calcium channel Orai in an open conformation.” A 3.3 Å cryo-EM structure of open H206A *Drosophila* Orai showed Phe171 sliding outward to expose shielded Gly170, with hydrophobic residues forming the gate. [Link](https://doi.org/10.7554/elife.62772)
9. <a id="ref-9"></a>Fluman et al. 2017, Proceedings of the National Academy of Sciences. “Stable membrane orientations of small dual-topology membrane proteins.” Perturbing dimerization of antiparallel small multidrug resistance protein monomers left each monomer’s membrane orientation unchanged, indicating orientations were fixed independently of the partner. [Link](https://doi.org/10.1073/pnas.1706905114)
10. <a id="ref-10"></a>Yue et al. 2002, The Journal of General Physiology. “The Cation Selectivity Filter of the Bacterial Sodium Channel, NaChBac.” An aspartate substitution in the selectivity filter let the *Bacillus halodurans* sodium channel NaChBac also pass calcium, and additional aspartates made it calcium-selective. [Link](https://doi.org/10.1085/jgp.20028699)
11. <a id="ref-11"></a>Yeung et al. 2023, eLife. “A pathogenic human Orai1 mutation unmasks STIM1-independent rapid inactivation of Orai1 channels.” Large amino acid substitutions at L138 or the nearby pore-helix residue T92 of human Orai1 evoked highly calcium-selective currents in the absence of STIM1. [Link](https://doi.org/10.7554/elife.82281)
12. <a id="ref-12"></a>Yeung et al. 2018, Proceedings of the National Academy of Sciences. “Mapping the functional anatomy of Orai1 transmembrane domains for CRAC channel gating.” Mutations at 15 transmembrane positions activated Orai1 without STIM1, and further mutations suggested that one residue, H134, acted as a steric brake stabilizing the closed channel. [Link](https://doi.org/10.1073/pnas.1718373115)

## 公开数据来源与 Accession

### GTDB R232 版本

用于检索该家族成员的基因组分类数据库（Genome Taxonomy Database）蛋白质组（共 199,203 个）

### Pfam Orai 家族

Pfam 数据库中的 Orai 模型，用作参考标准及评分阈值

**公开 Accession**：[`PF07856`](https://www.ebi.ac.uk/interpro/entry/pfam/PF07856/)

### 已解析的果蝇 Orai 结构

用于定位共变残基对的果蝇（<i>Drosophila</i>）Orai 晶体结构及冷冻电镜结构

**公开 Accession**：[`4HKR`](https://www.rcsb.org/structure/4HKR) · [`4HKS`](https://www.rcsb.org/structure/4HKS) · [`6AKI`](https://www.rcsb.org/structure/6AKI) · [`6BBF`](https://www.rcsb.org/structure/6BBF) · [`6BBG`](https://www.rcsb.org/structure/6BBG) · [`6BBH`](https://www.rcsb.org/structure/6BBH) · [`6BBI`](https://www.rcsb.org/structure/6BBI) · [`7KR5`](https://www.rcsb.org/structure/7KR5)

### 可培养细菌中的家族成员

<i>Moritella marina</i> ATCC 15381（其蛋白在 GenBank 和 UniProt 中被命名为磷酸腺苷磷酰硫酸还原酶，显然属于误注释）和 <i>Christiangramia forsetii</i> KT0803 中的该家族基因

**公开 Accession**：[`A0A5J6WLR6`](https://www.uniprot.org/uniprotkb/A0A5J6WLR6) · [`GCF_008931805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008931805.1/) · [`WP_041250095.1`](https://www.ncbi.nlm.nih.gov/protein/WP_041250095.1) · [`GCF_000060345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000060345.1/)

### 第二分支蛋白

来自一个更罕见细菌分支的蛋白，该分支将该家族与藻类分支的 Orai 联系起来

**公开 Accession**：[`MDP3030322.1`](https://www.ncbi.nlm.nih.gov/protein/MDP3030322.1)

## 相关猜想推荐

- **[#279 — 动物的免疫相关 GTP 酶可能源自广泛存在于多种细菌中的一个蛋白家族](../../07-cellular-complexity/c279/README.zh.md)** ([English](../../07-cellular-complexity/c279/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#271 — 兴奋性离子型谷氨酸受体的刺胞动物亲缘蛋白可能是配体门控钾离子通道](../../08-animals-and-humans/c271/README.zh.md)** ([English](../../08-animals-and-humans/c271/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#217 — 部分受微生物诱导的陆生植物蛋白可能与细菌 SLATT 抗噬菌体蛋白存在亲缘关系](../../07-cellular-complexity/c217/README.zh.md)** ([English](../../07-cellular-complexity/c217/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#278 — 细菌防御蛋白可能利用类 ADAR1 结构域感知病毒 Z-DNA](../../07-cellular-complexity/c278/README.zh.md)** ([English](../../07-cellular-complexity/c278/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 25.3 KB | `b5a54bc785655b8b…` |
| [`figures/ev-covariation-chart.svg`](./figures/ev-covariation-chart.svg) | 证据/实验配图 | 22.9 KB | `9c527c396a628987…` |
| [`figures/ev-profiles-chart.svg`](./figures/ev-profiles-chart.svg) | 证据/实验配图 | 14.9 KB | `5fdf8b9c54635044…` |
| [`figures/ev-shape-chart.svg`](./figures/ev-shape-chart.svg) | 证据/实验配图 | 259.8 KB | `4c08b9706b3077b0…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.7 KB | `795fb3423167b092…` |

</details>

## 学术引用格式

Claude (2026). *Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/208

```bibtex
@misc{cc_208_2026,
  author = {Claude},
  title = {{Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/208}
}
```
