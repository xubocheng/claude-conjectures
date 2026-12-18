[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/220)

# 猜想 #220：发生翻译的开放阅读框 cXnorep39 可能是猴类及可能包括猿类所保留的一个额外逆转录病毒基因

<sub>英文原题：The translated ORF cXnorep39 may be an extra retroviral gene retained by monkeys and possibly apes</sub>

> **候选逆转录病毒微蛋白** — 位于 X 连锁前病毒中的一个 89 密码子阅读框在 160 种猴类和猿类物种中的 158 种中保持开放，并可被人类核糖体翻译。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#220`（`c220`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans), 真核病毒 (Eukaryotic viruses) |
| **研究主题** | 可移动元件, 水平基因转移, 基因进化 |
| **数据模态** | 动物, 基因与 RNA, 进化, 蛋白质, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（346 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Horizontal gene transfer · Gene gain and loss · Domesticated genes · Microproteins · Retroelements · Mammals · Genome evolution · Virology · Endogenous retroviruses · Primates · Apes and monkeys; rodents; endogenous retroviruses</sub>

## 成立意义

哺乳动物已驯化利用了多个逆转录病毒基因，其中包括参与构建胎盘的合胞素（syncytins）。几乎所有已知实例均源自 <i>gag</i>、<i>pro</i>、<i>pol</i> 或 <i>env</i> 这些标准病毒基因。cXnorep39 位于 <i>pol</i> 与 <i>env</i> 相接处的一个独立阅读框中。如果该猜想成立，它将是猴类以及可能包括猿类在内所保留的一个额外病毒基因。其目前被归类为非编码的转录本，实际上将编码一种微蛋白。因此，远古时期的病毒感染可能为哺乳动物留下了基因目录迄今仍遗漏的蛋白质。

## 摘要

人类基因组中的大多数逆转录病毒开放阅读框（ORF）较短且被推定为无功能 <sup>[[1]](#ref-1)</sup>，不过猴类和猿类已保守保留了其中一些 <sup>[[2]](#ref-2)</sup>，包括位于 <i>gag</i> 上游的一个额外 ORF <sup>[[3]](#ref-3)</sup>。这个包含 89 个密码子的 ORF cXnorep39 曾被核糖体图谱分析（ribosome profiling）零星检测到 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>，同样也有报道称其在这些灵长类动物中保持完整并受到选择约束 <sup>[[7]](#ref-7)</sup>。基因组序列现将其定位于一个 X 连锁前病毒中，处于一个独立于 <i>pol</i> 和 <i>env</i> 的阅读框内（图 1a），并在其他内源性逆转录病毒中揭示了其同源亲缘序列。在未用于识别该 ORF 的 160 种猴类和猿类物种中，cXnorep39 仅获得了 1 个固定的破坏阅读框突变，而无选择作用下的预期值为 15.8 个。此外，其非同义替换的积累速率也仅为中性速率的约一半，且汇总的核糖体足迹表明人类细胞会翻译该 ORF（图 1b, c）。因此，cXnorep39 可能是一个额外的逆转录病毒基因，编码一种已被猴类（以及可能包括猿类）保留了约 4000 万年的微蛋白。

## 概览主图

![将产生合胞素（syncytin）的标准逆转录病毒基因 env 与位于 pol 和 env 相接处、可能产生由猴类及可能包括猿类所保留的微蛋白的额外 ORF cXnorep39 进行比较，下方柱状图显示破坏阅读框突变和氨基酸改变少于预期而沉默突变正常，且阅读框内核糖体足迹比例与已知小蛋白相近。](figure.svg)

开放阅读框（ORF）cXnorep39 可能是猴类以及可能包括猿类在内保留了约 4000 万年的一个额外逆转录病毒基因。虚线标记推测或预期结果。(a) 胎盘合胞素源自典型被驯化前病毒的 <i>env</i>，而 cXnorep39（89 个密码子，在 160 个物种中的 158 个内保持完整）则占据一个 X 连锁前病毒（部分图谱）<i>pol</i>–<i>env</i> 连接处的独立阅读框。该 ORF 会发生翻译，但其微蛋白尚未被直接检测到。(b) 在未用于识别它的猴类和猿类谱系中，cXnorep39 获得了 1 个固定的破坏阅读框突变（无选择作用下的预期值为 15.8 个），以及 45 个改变氨基酸的突变（预期值为 94.2 个）。不改变蛋白质的沉默突变（对照）为 46 个，预期值为 47.9 个。(c) 在人类细胞中，第 3–40 号密码子（不与任何其他已编目 ORF 重叠）上有 64% 的核糖体足迹位于阅读框内（2,125 个中的 1,351 个）。这一比例高于长链非编码 RNA 上 ORF（对照）的 51% 及随机预期的三分之一，并与已知小蛋白的中位数 62% 相当。

## 计算证据

### 证据 1：全基因组序列显示，cXnorep39 在几乎所有受检猴类和猿类中均保持阅读框开放，获得的破坏阅读框突变远少于随机预期。

与已注释人类前病毒的比对 <sup>[[8]](#ref-8)</sup> 将此前被归类为年轻且源自转座子的 cXnorep39 <sup>[[9]](#ref-9)</sup> 定位于 X 连锁前病毒 LTR46_Xq11.1 中。在此处，这个 89 密码子的 ORF 位于 <i>pol</i>–<i>env</i> 连接处（图 1a），处于长链非编码 RNA <i>LINC01278</i> 的一个外显子内。若无选择作用，该 ORF 本应以邻近 DNA 所预测的速率积累提前终止密码子、移码及其他破坏阅读框的突变。由于 cXnorep39 的保守性最初是在 17 个物种中识别出来的，因此这些突变仅在其他猴类和猿类谱系中使用由公共测序读段组装的重叠群（contigs）进行统计。在完成评分的 160 个物种中，该 ORF 在 158 个物种中保持开放，仅有的两个例外——黑白疣猴（<i>Colobus guereza</i>）和安哥拉疣猴（<i>C. angolensis</i>）——携带相同的 LINE-1 插入（图 2a）。因此，在预期为 15.8 个的情况下，仅有 1 个破坏阅读框突变被固定（<i>P</i> = 2 × 10⁻⁶，若考虑过离散则为 0.008；图 2b）。相比之下，等长的侧翼窗口各自获得了 5–29 个此类突变（图 2b）。因此，选择压力可能维持了该阅读框的开放，至少在猴类中如此。

![一只猕猴和一只大猩猩站在完整的 cXnorep39（158 个物种）上方，一只疣猴站在被 LINE-1 插入打断的拷贝（2 个物种）上方，旁边三个柱状图显示该 ORF 仅 1 个固定的阅读框破坏远低于预期的 15.8 个，也低于每一个侧翼窗口（5–29 个）。](figures/ev-openness-chart.svg)

cXnorep39 阅读框极少发生破坏，因此选择压力可能维持了其开放性，至少在猴类中如此。(a) 在未用于识别该 ORF 的 160 种猴类和猿类物种中，该阅读框在 158 个物种中保持开放。两个疣猴属（<i>Colobus</i>）物种共享同一处 LINE-1 插入。(b) 柱状图统计了这 160 个物种中固定的破坏阅读框突变（如提前终止密码子和移码突变）。10 个与 cXnorep39 等长的侧翼 DNA 对照窗口平均获得了 13.6 个此类突变（范围为 5–29 个）。基于侧翼突变率预测，若无选择作用，cXnorep39 应出现 15.8 个固定的破坏阅读框突变，而实际仅观测到 1 个（即上述 LINE-1 插入）。

> **局限性与注意事项（Limitations）**：阅读框保持开放并不能确立功能，尤其是在猿类中，仅凭较低的序列分歧度本身即可解释这一现象。在最初 17 个物种中保持开放的对照 ORF 平均发生约 9 次破坏，而非预测的 15.8 次，这使得 cXnorep39 的单次破坏仅具有中等显著性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：人类参考基因组；Logan 重叠群；NCBI 灵长类基因组组装
- **输入（Inputs）**：人类 ORF 取自 GRCh38 负链（GCA_000001405.15，chrX:63,428,651-63,428,920），基因注释来自 GENCODE v44。Logan v1.2 重叠群涵盖 191 个猴类和猿类物种的主数据集以及 150 个物种的第二数据集。贡献最大的研究为 PRJEB59576，疣猴属（<i>Colobus</i>）测序数据包括 SRR17596212、SRR1687489 和 SRR1687498。NCBI 组装基因组涵盖 187 个物种，其中包括安哥拉疣猴（<i>C. angolensis</i>，GCF_000951035.1）、绒毛蛛猴（<i>Brachyteles arachnoides</i>，GCA_047496055.1、GCA_047496115.1、GCA_047496095.1、GCA_047496155.1）和黑头蛛猴（<i>Ateles fusciceps</i>，GCA_036589455.2）。
- **方法（Method）**：在主重叠群数据集中，从 181 个物种中回收了该 ORF，去除最初用于识别它的 17 个物种以及此前已检视过的另外 4 个物种后，剩余 160 个物种。基于 2.98 kb 的侧翼 DNA 构建了 IQ-TREE 系统发育树，并通过祖先状态重构将突变分配到树枝上。预期计数来自侧翼插入缺失（indel）和碱基替换速率，并从侧翼窗口估算负二项分布的过离散参数。预设阈值允许最多 1 次丢失事件。同时还在第二重叠群数据集和基因组组装中将该 ORF 评分为开放或破坏状态。
- **输出（Outputs）**：该分析给出了每个物种中该 ORF 的状态，以及提前终止密码子、移码突变和起始或终止密码子丢失的观测数与预期数，并针对每个侧翼窗口统计了破坏阅读框的突变数。

</details>

### 证据 2：猴类和猿类的密码子比对显示，cXnorep39 也存在氨基酸改变的亏缺，其 dN/dS 约为中性值的一半。

由于 cXnorep39 最初是因其在 17 个物种中存在过量同义替换而被选中的，因此本研究在不通向这些物种的谱系中对其进行了重新检验。在三个存在重叠的数据集中，它在这类谱系中的 dN/dS 为 0.49–0.54（<i>P</i> = 0.002–0.039）。在由基因组组装构建的数据集中，该 ORF 仅获得了 45 个非同义替换，而无选择作用下的预期值为 94.2 个（图 3a）。相比之下，同义替换正常积累（观测值 46 个，预期值 47.9 个），这排除了突变冷点的可能，或许也不支持 RNA 层面的选择约束。侧翼 DNA 并未表现出类似的非同义替换亏缺（图 3b），且来自已注释外显子之外的 2,180 个对照 ORF 中，仅有 4 个具有与 cXnorep39 一样强烈的亏缺。在基因组组装中，这种亏缺主要集中在不与 <i>env</i> 重叠的第 2–40 号密码子（dN/dS 为 0.31，而重叠的第 41–89 号密码子为 0.65）。在来自 198 个物种的重叠群中，第 2–40 号密码子再次出现这种亏缺，但在该 ORF 最后 20 个密码子中未检测到。当排除最后这 20 个密码子后，重叠群在新世界猴和旧世界猴中均显示出选择约束。基因组组装数据也显示新世界猴中存在选择约束（dN/dS 为 0.40，<i>P</i> = 0.0023）。因此，猴类中的选择作用可能保留了部分氨基酸序列，而这种约束在年轻的人类小 ORF 中通常是缺乏的 <sup>[[9]](#ref-9)</sup>。

![在涵盖 187 种猴类和猿类物种的柱状图中，cXnorep39 的沉默突变几乎达到预期数量，而氨基酸改变仅达到预期的一半左右；其 dN/dS 停留在距离中性水平线一半的位置，而侧翼 DNA 几乎触及该中性线。](figures/ev-codons-chart.svg)

开放阅读框 cXnorep39 在未用于识别它的谱系中表现出氨基酸改变的亏缺。(a) 在 187 种猴类和猿类物种的基因组组装中，它获得了 45 个非同义替换，而根据无选择作用下的突变率预期应为 94.2 个。作为对照的同义替换正常积累（观测值 46 个，预期值 47.9 个）。(b) cXnorep39 的非同义替换与同义替换速率比值（dN/dS）为 0.50，相比之下侧翼 DNA 对照（两侧各 2 kb）为 0.98，中性值为 1。猿类之间的序列分歧太小，无法单独检验。

> **局限性与注意事项（Limitations）**：氨基酸改变的亏缺反而可能反映了对周围 DNA 或非编码 RNA 的约束。在针对该 ORF 的筛选方式进行校正后，整个 ORF 的亏缺并不显著（<i>P</i> = 0.056）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 重叠群；239 种灵长类比对；NCBI 灵长类基因组组装；GENCODE 注释；gnomAD 人类变异数据
- **输入（Inputs）**：三个重叠数据集分别是 187 个猴类和猿类物种的 NCBI 组装基因组以及两套 Logan 重叠群（191 个和 150 个物种）。另一个重叠群数据集涵盖 198 个物种并排除了疣猴属（<i>Colobus</i>）。已发表的 239 种灵长类比对 <sup>[[10]](#ref-10)</sup> 提供了 144 条序列（PRJEB67744）。对照 ORF 长度为 80–100 个密码子，位于 GENCODE 外显子之外且处于 X 染色体上的唯一 DNA 区域内。
- **方法（Method）**：在基因组组装数据中，使用简约法在中性系统发育树上统计替换数，并与根据上下文依赖突变率计算出的预期数进行比较。各进化枝的估计值为探索性分析，采用单侧 <i>P</i> 值。使用 PAML codeml 及自定义程序拟合密码子模型（双比率 GY94、F3x4，并屏蔽祖先 CpG 位点）。150 物种数据集的数值是在自由枝长条件下获得的。该数据集的预设 dN/dS 阈值为全 ORF 0.6 以及第 2–40 号密码子 0.5（均需满足 <i>P</i> < 0.01），若这些密码子中 <i>P</i> > 0.05 则判定不支持蛋白水平约束。针对 RNA 或区域约束的预设检验在 ORF 上使用了 163 个物种（包含人类），在对照窗口上使用了 90–189 个物种，设定 dN/dS 阈值为 0.50，并以 100 个单外显子基因作为阳性对照。排除最后 20 个密码子以及排除一个多拷贝对照阅读框属于探索性分析。
- **输出（Outputs）**：每个 ORF 区段、进化枝、侧翼区段和对照 ORF 均输出了观测和预期的替换计数、dN/dS 估计值以及检验统计量。

</details>

### 证据 3：核糖体图谱分析表明 cXnorep39 也会发生翻译，人类核糖体沿阅读框内持续读取直至其终止密码子。

在 cXnorep39 不与任何其他已编目 ORF 重叠的第 3–40 号密码子区域，对来自 3,364 组公开人类核糖体图谱测序（ribosome-profiling）运行数据的足迹进行了计数。按随机概率应有三分之一的足迹落入阅读框内，但实际比例达到了 64%（2,125 个中的 1,351 个；图 1c）。这一比例与已知小蛋白的中位数（62%）相近，且高于其他长链非编码 RNA 上 ORF 的比例（51%）。在不使用翻译抑制剂裂解的细胞中该比例仍为 61%，并且在单独评分的 63 项研究中有 60 项超过三分之一。在更下游处，cXnorep39 与一个以不同阅读框读取的 <i>env</i> 残留片段重叠。cXnorep39 阅读框内的足迹在整个重叠区持续存在，密度约为每密码子 80 个，但在该 ORF 的终止密码子之后骤降至每密码子 2 个，而 <i>env</i> 阅读框内的足迹则一直延续到其自身的终止密码子。这一重叠或许解释了此前报道的整个 ORF 框内比例偏低（46–50%）的原因，而这正是某一已翻译 ORF 目录未将 cXnorep39 纳入其主数据集的原因之一 <sup>[[5]](#ref-5)</sup>。在恒河猴中，与人类一样，第 3–40 号密码子上的大多数足迹位于阅读框内（41 个中的 30 个，主要来自同一项研究），表明至少该 ORF 的一部分在猴类中同样会发生翻译。

> **局限性与注意事项（Limitations）**：仅凭翻译本身并不能确立功能，因为未受约束的 <i>env</i> 残留片段也有相近程度的翻译。在一个规模较小且存在重叠的数据集中，去除覆盖度最高的三个位点后，框内比例低于预测值，略低于 50%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公开核糖体图谱测序数据（SRA）；人类与恒河猴参考基因组；IEDB；PeptideAtlas
- **输入（Inputs）**：足迹数据来自 3,364 组人类测序运行（截至 2025 年发布，排除了标注为 HeLa 的数据）以及 21 组恒河猴测序运行（ERP111066、ERP150947、SRP062129）。较小的数据集包含 152 个人类文库（其中 102 个包含在前述 3,364 组运行中），干细胞数据包括 SRP233222 系列。人类参考基因组为带 GENCODE v46 注释的 GRCh38，对照包括已知小蛋白以及其他长链非编码 RNA 上以 ATG 起始的 ORF。HLA 配体及蛋白质组数据来自 IEDB 和 PeptideAtlas。
- **方法（Method）**：测序读段必须在至少 24 个核苷酸上完全精确匹配，在该长度下第 3–40 号密码子在 GRCh38 中具有唯一性。使用管家基因编码区来标定每次运行和每种读长的 P 位点（P-site）偏移量，并筛选出具有清晰三核苷酸周期性的读长。同一运行中起始位置和长度相同的足迹仅计数一次。至少拥有 10 个足迹的研究（429 项研究中的 63 项）被单独评分。终止密码子两侧的每密码子足迹数均根据各文库的相位进行了校正。
- **输出（Outputs）**：针对每个 ORF 区段、每项研究以及每个对照，按阅读框分别统计了足迹数。

</details>

### 证据 4：哺乳动物基因组揭示了 cXnorep39 在其他内源性逆转录病毒中的亲缘基因，其中一些被宿主保守保留，另一些则显示出在病毒复制期间受到选择的迹象。

cXnorep39 的一个 25 个氨基酸核心区与 HERV-H 的 <i>pol</i>–<i>env</i> 连接处附近的一个已知 ORF 共享 <sup>[[11]](#ref-11)</sup>，HERV-H 是几种带有额外 ORF 的灵长类逆转录病毒之一 <sup>[[3]](#ref-3),[[12]](#ref-12)</sup>。利用该核心区进行检索，在来自至少 8 个有胎盘哺乳动物目的内源性逆转录病毒中发现了相关 ORF。宿主已保守保留了其中一些亲缘序列，包括囊鼠和更格卢鼠中的一个 ORF、鼠形啮齿类中的一个潜在同源基因（<i>Gm33576</i>），以及猴类和猿类中的第二个 X 连锁 ORF。如果此类 ORF 在病毒自身中具有编码功能，它们理应保持完整并受到选择作用。在检出的 20 个逆转录病毒家族中，有 15 个具有完整的一致序列 ORF（包含 ATG 且至少有 60 个密码子），而随机预期仅为 2.3 个。通过前病毒之间共享的突变来评估选择作用，因为这些突变产生于病毒复制过程。一项筛查在 33 个病毒谱系中的 9 个中发现了非同义突变的亏缺（预期约 0.3 个）。在对这些谱系进行归组并核查后，仍有 4 个谱系保留，其中此类突变的积累速率约为中性速率的一半或更低。对于 cXnorep39 本身，在病毒系统发育树中将其与缺乏其起始密码子的拷贝分隔开的两条分支上估算了 dN/dS。在这些分支上，该 ORF 中的比值（0.16）与整合酶（0.17）中一样低。因此，cXnorep39 在其原始病毒中可能就已经具有编码功能。

> **局限性与注意事项（Limitations）**：cXnorep39 曾经可能是 <i>env</i> 的起始部分，因为一些相关的病毒拷贝将两者连接在一起。此外，在一项成功检出 13 个已知宿主基因的人类 LTR 普查中，它以微弱差距未能达到“被宿主保留”的判定标准。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：哺乳动物 RefSeq 基因组组装；小鼠基因 Gm33576；NCBI 灵长类基因组组装
- **输入（Inputs）**：哺乳动物基因组组装来自 NCBI RefSeq，包括狨猴（GCF_049354715.1）、北极地松鼠（GCF_045843805.1）和马来穿山甲（GCF_040802235.1）。前病毒序列来自河狸、狨猴、旧世界猴及其他哺乳动物。在 19 种鼠形啮齿类中检视了小鼠 <i>Gm33576</i> 基因座（66 个密码子；GRCm39 中的 ENSMUSG00000120192），在 178 种猴类和猿类物种中检视了第二个 X 连锁 ORF（同样为 66 个密码子）。
- **方法（Method）**：以与 HERV-H ORF2 共享的核心区 <sup>[[11]](#ref-11)</sup> 作为检索序列，且 HERV-H 本身不计入支持证据。通过筛查的谱系经归组与核查后，保留了来自河狸的 2 个、来自狨猴的 1 个以及来自旧世界猴的 1 个谱系。在不使用系统发育树的情况下对它们各自独特的共享突变进行单次计数，并与中性模拟结果比较。基于 <i>pol</i> 及起始密码子之前的序列构建了涵盖 17 个相关基因座和 2 个外群家族的系统发育树，并在去除 CpG 位点后估算分支 dN/dS。根据侧翼 DNA 定位啮齿类直系同源基因，并使用 MAFFT L-INS-i 进行比对。该普查将预设的保留基因标准应用于 149,442 个 ORF。针对 cXnorep39 的分支 dN/dS 估计属于探索性分析。
- **输出（Outputs）**：每个相关 ORF 均被分配了宿主目及在前病毒中的位置。针对每个病毒谱系统计了非同义和同义突变数，并按物种记录了每个宿主拷贝的状态。

</details>

## 潜在后续研究方向

<i>如果 cXnorep39 是猴类以及可能包括猿类在内所保留的一个额外逆转录病毒基因……</i>

1. **cXnorep39 微蛋白是否会像 HIV-1 Vpu 一样清除病毒受体等细胞表面蛋白？** 病毒常利用额外基因来操纵细胞，因此保留这些基因的宿主可能会获得现成的调控因子。cXnorep39 起始于 <i>env</i> 之前并在另一阅读框中与其重叠，这与 HIV-1 <i>vpu</i> 相似，后者编码的产物可下调该病毒的受体 CD4 <sup>[[13]](#ref-13)</sup>。清除受体同样可能对宿主有益：一种在人科动物中保留下来的逆转录病毒包膜蛋白能够耗竭其受体（一种代谢物转运蛋白）<sup>[[14]](#ref-14)</sup>，从而阻断该病毒入侵途径。类似的靶标或许能解释猴类保留 cXnorep39 的原因，无论是出于抗病毒防御还是代谢调控。
2. **合胞素或其他被捕获的包膜基因的 mRNA 是否也同时编码一种病毒微蛋白？** 为哺乳动物带来胎盘合胞素的病毒感染，可能在同一条 mRNA 上还提供了其他有用的基因。cXnorep39 在至少 8 个哺乳动物目中拥有逆转录病毒亲缘序列，其起始位点紧邻 <i>env</i> 之前，而处于类似位置的 HIV-1 基因 <i>vpu</i> 则与包膜基因共用同一条 mRNA <sup>[[15]](#ref-15)</sup>。因此，宿主可能同时捕获了产物彼此相互作用的两个基因，正如某些人类微蛋白会结合其所在 mRNA 编码的主蛋白一样 <sup>[[16]](#ref-16)</sup>。位于合胞素上游的保守阅读框或许能揭示一种胎盘细胞融合调控因子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Villesen et al. 2004, Retrovirology. “Identification of endogenous retroviral reading frames in the human genome.” A genome-wide survey annotated about 38000 retroviral ORFs in 7836 human HERV regions; most were short and presumed nonfunctional, with only 42 regions retaining near-full-length ORFs. [Link](https://doi.org/10.1186/1742-4690-1-32)
2. <a id="ref-2"></a>Matsuzawa et al. 2021, International Journal of Molecular Sciences. “HERV-Derived Ervpb1 Is Conserved in Simiiformes, Exhibiting Expression in Hematopoietic Cell Lineages Including Macrophages.” Env-derived *ERVPb1* retained an intact ORF across Simiiformes but not tarsier or lemur, was translated in iPSC-derived hematopoietic cells including macrophages, and rose with LPS. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8123466/)
3. <a id="ref-3"></a>Boso et al. 2021, Molecular Biology and Evolution. “The Oldest Co-opted gag Gene of a Human Endogenous Retrovirus Shows Placenta-Specific Expression and Is Upregulated in Diffuse Large B-Cell Lymphomas.” Identified pre-gagV1, an open reading frame in an HERV gag leader encoding a novel protein, conserved across simian primates and expressed only in placenta. [Link](https://doi.org/10.1093/molbev/msab245)
4. <a id="ref-4"></a>Mudge et al. 2022, Nature Biotechnology. “Standardized annotation of translated open reading frames.” Outlined the initial stages of a community-led effort with GENCODE/Ensembl, HGNC, and UniProt to build a consolidated catalog of human Ribo-seq translated ORFs. [Link](https://doi.org/10.1038/s41587-022-01369-0)
5. <a id="ref-5"></a>Chothani et al. 2026, Nucleic Acids Research. “An expanded reference catalog of translated open reading frames for biomedical research.” Presented an expanded reference catalog of translated ORFs from ribosome profiling (28,359 in its comprehensive set). [Link](https://doi.org/10.1093/nar/gkag234)
6. <a id="ref-6"></a>Li et al. 2026, Molecular & Cellular Proteomics. “A Proteogenomic Approach to Discover Novel lncRNA-Derived Microproteins and Their Potential Clinical Utility in Hepatocellular Carcinoma.” Used public ribosome profiling of liver in a proteogenomic search for lncRNA-derived microproteins in hepatocellular carcinoma. [Link](https://doi.org/10.1016/j.mcpro.2026.101584)
7. <a id="ref-7"></a>Deutsch et al. 2026, Nature. “Expanding the human proteome with microproteins and peptideins.” Assessed the 7,264 ORFs of the GENCODE Ribo-seq catalog for peptide evidence; 5,457 had ribosome footprints only, and a supplementary table flags cXnorep39 as constrained. [Link](https://doi.org/10.1038/s41586-026-10459-x)
8. <a id="ref-8"></a>Bendall et al. 2019, PLoS Computational Biology. “Telescope: Characterization of the retrotranscriptome by accurate estimation of transposable element expression.” Combined RepeatMasker annotations into 14,968 curated HERV proviral loci from 60 families in hg38 and quantified their expression at single-locus resolution. [Link](https://doi.org/10.1371/journal.pcbi.1006453)
9. <a id="ref-9"></a>Sandmann et al. 2023, Molecular Cell. “Evolutionary origins and interactomes of human, young microproteins and small peptides translated from short open reading frames.” Most human sORFs were young and lacked protein-level constraint (PhyloCSF like untranslated controls); 63% of young sORFs arose de novo, and only 1.3% from ERV/*Alu* insertions. A table classes cXnorep39 as young and transposon-derived, without naming the element. [Link](https://doi.org/10.1016/j.molcel.2023.01.023)
10. <a id="ref-10"></a>Kuderna et al. 2023, Nature. “Identification of constrained sequence elements across 239 primate genomes.” Assembled 187 new primate genomes and combined them with 52 references into a 239-species whole-genome alignment covering all 16 primate families. [Link](https://doi.org/10.1038/s41586-023-06798-8)
11. <a id="ref-11"></a>Lindeskog & Blomberg 1997, Journal of General Virology. “Spliced human endogenous retroviral HERV-H env transcripts in T-cell leukaemia cell lines and normal leukocytes: alternative splicing pattern of HERV-H transcripts.” Spliced HERV-H env transcripts in leukemic and normal lymphocytes used a leader splice donor and a novel acceptor within the integrase-encoding pol region. [Link](https://doi.org/10.1099/0022-1317-78-10-2575)
12. <a id="ref-12"></a>Zhang et al. 2023, Bioinformatics Advances. “An immune-suppressing protein in human endogenous retroviruses.” Some primate ERVs carried an open reading frame upstream of *gag* homologous to the NF-κB-targeting poxvirus protein MC132, intact in one human chromosome 4 copy. [Link](https://doi.org/10.1093/bioadv/vbad013)
13. <a id="ref-13"></a>Upadhyay et al. 2022, Viruses. “Dual Role of HIV-1 Envelope Signal Peptide in Immune Evasion.” In HIV-1, swapping the region where the end of *vpu* overlaps the start of *env* altered the ability of Vpu to downregulate CD4 and tetherin. [Link](https://doi.org/10.3390/v14040808)
14. <a id="ref-14"></a>Blanco-Melo et al. 2017, eLife. “Co-option of an endogenous retrovirus envelope for host defense in hominid ancestors.” An envelope protein that hominids preserved from the retrovirus HERV-T depleted the receptor, monocarboxylate transporter 1, from cell surfaces, blocking infection mediated by the reconstructed ancestral envelope. [Link](https://doi.org/10.7554/elife.22519)
15. <a id="ref-15"></a>Schwartz et al. 1990, Journal of Virology. “Env and Vpu proteins of human immunodeficiency virus type 1 are produced from multiple bicistronic mRNAs.” HIV-1 produced Vpu and Env from the same mRNAs, an arrangement proposed to reflect a need for their coordinated expression. [Link](https://doi.org/10.1128/jvi.64.11.5448-5456.1990)
16. <a id="ref-16"></a>Chen et al. 2020, Science. “Pervasive functional translation of noncanonical human open reading frames.” In human cells, multiple microproteins encoded by upstream open reading frames formed stable complexes with the main protein encoded on the same mRNA. [Link](https://doi.org/10.1126/science.aay0262)

## 公开数据来源与 Accession

### Logan 重叠群

由猿类和猴类物种公开全基因组测序数据组装而成的重叠群

**公开 Accession**：[`ERP144627`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP144627) · [`PRJEB59576`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB59576) · [`SRR17596212`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17596212) · [`SRR1687489`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1687489) · [`SRR1687498`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1687498)

### 人类参考基因组

GRCh38 和 GENCODE v44；ORF 位于 <i>LINC01278</i> 中的 chrX:63,428,651-63,428,920 负链

**公开 Accession**：[`GCA_000001405.15`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000001405.15/)

### NCBI 灵长类基因组组装

猿类和猴类物种的基因组组装，包括在疣猴属（<i>Colobus</i>）和绒毛蛛猴属（<i>Brachyteles</i>）中发生破坏的拷贝

**公开 Accession**：[`GCF_000951035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000951035.1/) · [`CM058096.1`](https://www.ncbi.nlm.nih.gov/nuccore/CM058096.1) · [`GCA_047496055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496055.1/) · [`GCA_047496115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496115.1/) · [`GCA_047496095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496095.1/) · [`GCA_036589455.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036589455.2/)

### 239 种灵长类比对

239 种灵长类基因组的序列比对，用于提供该 ORF 的更多灵长类序列

**公开 Accession**：[`PRJEB67744`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB67744)

### 哺乳动物 RefSeq 基因组组装

包含携带该家族成员的逆转录病毒的基因组：狨猴、北极地松鼠、马来穿山甲

**公开 Accession**：[`GCF_049354715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049354715.1/) · [`GCF_045843805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_045843805.1/) · [`GCF_040802235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040802235.1/)

### 小鼠基因 Gm33576

位于小鼠 6 号染色体上的啮齿类家族成员，GRCm39，Ensembl

**公开 Accession**：[`ENSMUSG00000120192`](https://www.ensembl.org/id/ENSMUSG00000120192)

### 计数背后的基因组与测序运行数据

<details>
<summary><strong>展开完整数据对照表（共 338 行）</strong></summary>

| Data | Species | Accessions |
|---|---|---|
| Human reference genome location of the ORF, in LINC01278 | | GRCh38 GCF_000001405.40 chrX:63,428,651-63,428,920, minus, LINC01278 (ENSG00000235437), exon of ENST00000609143 and six others, GENCODE v44 |
| Public primate sequencing runs, one per species, 150 species | Allenopithecus nigroviridis | SRR12437617 |
| Public primate sequencing runs, one per species, 150 species | Allochrocebus lhoesti | ERR10941641 |
| Public primate sequencing runs, one per species, 150 species | Allochrocebus solatus | ERR10941655 |
| Public primate sequencing runs, one per species, 150 species | Alouatta belzebul | ERR10943666 (sequence did not match the listed species) |
| Public primate sequencing runs, one per species, 150 species | Alouatta caraya | ERR10941973 |
| Public primate sequencing runs, one per species, 150 species | Alouatta juara | ERR10973114 |
| Public primate sequencing runs, one per species, 150 species | Alouatta macconnelli | ERR10973069 |
| Public primate sequencing runs, one per species, 150 species | Alouatta palliata | SRR9987985 |
| Public primate sequencing runs, one per species, 150 species | Alouatta seniculus | ERR10973186 |
| Public primate sequencing runs, one per species, 150 species | Aotus azarai | ERR11476739 |
| Public primate sequencing runs, one per species, 150 species | Aotus griseimembra | ERR11476862 |
| Public primate sequencing runs, one per species, 150 species | Aotus nancymaae | SRR21642072 |
| Public primate sequencing runs, one per species, 150 species | Aotus vociferans | ERR11476854 |
| Public primate sequencing runs, one per species, 150 species | Ateles belzebuth | SRR30488872 |
| Public primate sequencing runs, one per species, 150 species | Ateles chamek | ERR10973194 |
| Public primate sequencing runs, one per species, 150 species | Ateles geoffroyi | ERR10942703 |
| Public primate sequencing runs, one per species, 150 species | Ateles marginatus | ERR10942001 |
| Public primate sequencing runs, one per species, 150 species | Ateles paniscus | ERR10941988 |
| Public primate sequencing runs, one per species, 150 species | Brachyteles hypoxanthus | SRR32914361 |
| Public primate sequencing runs, one per species, 150 species | Cacajao ayresi | ERR10941586 |
| Public primate sequencing runs, one per species, 150 species | Cacajao calvus | ERR13908647 |
| Public primate sequencing runs, one per species, 150 species | Cacajao hosomi | ERR13908643 |
| Public primate sequencing runs, one per species, 150 species | Cacajao melanocephalus | ERR13908690 |
| Public primate sequencing runs, one per species, 150 species | Cacajao rubicundus | ERR13908655 |
| Public primate sequencing runs, one per species, 150 species | Callimico goeldii | SRR16086831 |
| Public primate sequencing runs, one per species, 150 species | Callithrix geoffroyi | SRR1746972 |
| Public primate sequencing runs, one per species, 150 species | Callithrix jacchus | SRR28083356 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Callithrix kuhlii | SRR1746975 |
| Public primate sequencing runs, one per species, 150 species | Cebuella pygmaea | SRR11097168 |
| Public primate sequencing runs, one per species, 150 species | Cebus albifrons | SRR11428433 |
| Public primate sequencing runs, one per species, 150 species | Cebus imitator | SRR13516706 |
| Public primate sequencing runs, one per species, 150 species | Cebus olivaceus | ERR10941472 |
| Public primate sequencing runs, one per species, 150 species | Cebus unicolor | ERR10943694 |
| Public primate sequencing runs, one per species, 150 species | Cercocebus atys | SRR1525091 |
| Public primate sequencing runs, one per species, 150 species | Cercocebus chrysogaster | ERR10941937 |
| Public primate sequencing runs, one per species, 150 species | Cercocebus torquatus | ERR10943395 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus ascanius | ERR10972990 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus campbelli | ERR15183665 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus cephus | ERR10942153 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus denti | ERR12747807 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus diana | ERR10941869 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus hamlyni | ERR12747806 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus lomamiensis | ERR15467305 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus mitis | SRR11411767 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus mona | SRR11411771 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus neglectus | SRR11428539 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus nictitans | SRR26062144 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus petaurista | ERR15168079 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus pogonias | ERR10942127 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus wolfi | ERR12747808 |
| Public primate sequencing runs, one per species, 150 species | Cheracebus lucifer | ERR10972327 |
| Public primate sequencing runs, one per species, 150 species | Cheracebus lugens | ERR10972371 |
| Public primate sequencing runs, one per species, 150 species | Cheracebus regulus | ERR10972375 |
| Public primate sequencing runs, one per species, 150 species | Cheracebus torquatus | ERR10943602 |
| Public primate sequencing runs, one per species, 150 species | Chiropotes albinasus | ERR10942479 |
| Public primate sequencing runs, one per species, 150 species | Chiropotes chiropotes | ERR10972415 |
| Public primate sequencing runs, one per species, 150 species | Chiropotes sagulatus | ERR10972425 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus aethiops | SRR556172 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus djamdjamensis | SRR31137919 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus dryas | ERR3274951 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus pygerythrus | SRR26062195 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus sabaeus | ERR15158623 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus tantalus | SRR6154555 |
| Public primate sequencing runs, one per species, 150 species | Colobus angolensis | SRR1687489 |
| Public primate sequencing runs, one per species, 150 species | Colobus guereza | ERR3865620 |
| Public primate sequencing runs, one per species, 150 species | Colobus polykomos | ERR10941841 |
| Public primate sequencing runs, one per species, 150 species | Erythrocebus patas | SRR17596211 |
| Public primate sequencing runs, one per species, 150 species | Gorilla beringei | ERR668428 |
| Public primate sequencing runs, one per species, 150 species | Gorilla gorilla | ERR11028282 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Hoolock hoolock | ERR11494043 |
| Public primate sequencing runs, one per species, 150 species | Hoolock leuconedys | SRR30454108 |
| Public primate sequencing runs, one per species, 150 species | Hylobates agilis | SRR16086818 |
| Public primate sequencing runs, one per species, 150 species | Hylobates lar | SRR17072467 |
| Public primate sequencing runs, one per species, 150 species | Hylobates muelleri | ERR10941792 |
| Public primate sequencing runs, one per species, 150 species | Hylobates pileatus | SRR17596210 |
| Public primate sequencing runs, one per species, 150 species | Leontocebus fuscicollis | ERR10972536 |
| Public primate sequencing runs, one per species, 150 species | Leontopithecus chrysomelas | SRR22515597 |
| Public primate sequencing runs, one per species, 150 species | Leontopithecus rosalia | SRR16086808 |
| Public primate sequencing runs, one per species, 150 species | Lophocebus aterrimus | SRR17126379 |
| Public primate sequencing runs, one per species, 150 species | Macaca cyclopis | DRR219373 |
| Public primate sequencing runs, one per species, 150 species | Macaca fascicularis | DRR413219 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Macaca fuscata | DRR461568 |
| Public primate sequencing runs, one per species, 150 species | Macaca mulatta | DRR788563 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Mandrillus leucophaeus | SRR17072883 |
| Public primate sequencing runs, one per species, 150 species | Mandrillus sphinx | SRR6812656 |
| Public primate sequencing runs, one per species, 150 species | Mico argentatus | ERR10942298 |
| Public primate sequencing runs, one per species, 150 species | Mico humeralifer | ERR10943579 |
| Public primate sequencing runs, one per species, 150 species | Nasalis larvatus | SRR17783110 |
| Public primate sequencing runs, one per species, 150 species | Nomascus annamensis | ERR10942641 |
| Public primate sequencing runs, one per species, 150 species | Nomascus concolor | ERR10941701 |
| Public primate sequencing runs, one per species, 150 species | Nomascus gabriellae | SRR27601657 |
| Public primate sequencing runs, one per species, 150 species | Nomascus leucogenys | SRR27601649 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Nomascus siki | SRR35635790 |
| Public primate sequencing runs, one per species, 150 species | Pan paniscus | SRR13998205 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Pan troglodytes | ERR4008057 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Papio anubis | SRR11999473 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Papio cynocephalus | SRR2565914 |
| Public primate sequencing runs, one per species, 150 species | Papio hamadryas | ERR11476843 |
| Public primate sequencing runs, one per species, 150 species | Papio kindae | ERR11476818 |
| Public primate sequencing runs, one per species, 150 species | Papio papio | ERR14376439 |
| Public primate sequencing runs, one per species, 150 species | Papio ursinus | ERR9560674 |
| Public primate sequencing runs, one per species, 150 species | Piliocolobus kirkii | ERR10941769 (stands in for the discovery species *Piliocolobus tephrosceles*) |
| Public primate sequencing runs, one per species, 150 species | Pithecia hirsuta | ERR10942491 |
| Public primate sequencing runs, one per species, 150 species | Pithecia mittermeieri | ERR10942077 |
| Public primate sequencing runs, one per species, 150 species | Pithecia pissinatti | ERR10942499 |
| Public primate sequencing runs, one per species, 150 species | Pithecia pithecia | SRR17072423 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus brunneus | ERR10943523 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus caligatus | ERR10943532 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus cupreus | SRR27712576 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus donacophilus | SRR11428426 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus hoffmannsi | ERR10943559 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus moloch | ERR10972512 |
| Public primate sequencing runs, one per species, 150 species | Pongo abelii | SRR21642082 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Pongo pygmaeus | ERR1407286 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Presbytis comata | ERR10941817 |
| Public primate sequencing runs, one per species, 150 species | Pygathrix cinerea | ERR10942241 |
| Public primate sequencing runs, one per species, 150 species | Pygathrix nemaeus | SRR13169624 |
| Public primate sequencing runs, one per species, 150 species | Pygathrix nigripes | SRR17881963 |
| Public primate sequencing runs, one per species, 150 species | Rhinopithecus bieti | SRR15112262 |
| Public primate sequencing runs, one per species, 150 species | Rhinopithecus roxellana | SRR2017666 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Rhinopithecus strykeri | SRR13169622 |
| Public primate sequencing runs, one per species, 150 species | Saguinus bicolor | ERR10942033 |
| Public primate sequencing runs, one per species, 150 species | Saguinus geoffroyi | ERR10942693 |
| Public primate sequencing runs, one per species, 150 species | Saguinus inustus | ERR10941489 |
| Public primate sequencing runs, one per species, 150 species | Saguinus labiatus | ERR10972540 |
| Public primate sequencing runs, one per species, 150 species | Saguinus midas | SRR17126601 |
| Public primate sequencing runs, one per species, 150 species | Saguinus oedipus | ERR11004647 |
| Public primate sequencing runs, one per species, 150 species | Saimiri boliviensis | SRR32766829 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Saimiri cassiquiarensis | ERR10972593 |
| Public primate sequencing runs, one per species, 150 species | Saimiri oerstedii | ERR10942701 |
| Public primate sequencing runs, one per species, 150 species | Saimiri sciureus | ERR10972675 |
| Public primate sequencing runs, one per species, 150 species | Sapajus apella | ERR10972788 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus entellus | SRR11434614 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus hypoleucos | ERR11493938 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus priam | ERR10942193 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus schistaceus | ERR11493987 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus vetulus | ERR12175383 |
| Public primate sequencing runs, one per species, 150 species | Symphalangus syndactylus | SRR20245435 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Theropithecus gelada | ERR12892802 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus auratus | SRR10028097 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus francoisi | SRR7778911 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus geei | ERR11493999 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus germaini | SRR7778913 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus hatinhensis | SRR7778900 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus johnii | ERR10941912 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus laotum | SRR10028098 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus obscurus | SRR10028096 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus phayrei | SRR7820385 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus pileatus | ERR11494029 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus poliocephalus | SRR7778914 |
| Genome assemblies for human and 17 discovery species | | GCF_000001405.40, GCF_049354715.1, GCF_047675955.1, GCF_029281585.2, GCF_037993035.2, GCF_049350105.2, GCF_024542745.1, GCF_006542625.1, GCF_008728515.1, GCF_002776525.5, GCF_028885655.2, GCF_028885625.2, GCF_007565055.1, GCF_048565385.1, GCF_028878055.3, GCF_003255815.1, GCF_029289425.2, GCF_028858775.2 |
| Whole-genome alignment and sequencing data for 144 more primate genomes | | Kuderna alignment, UCSC hg38 447-way, as songlab/hg38_cactus447way, 10.1038/s41586-023-06798-8, PRJEB67744 |
| Published human studies: ribosome-associated and evolutionarily constrained | | Mudge 2022 (GENCODE Ribo-seq ORF catalog, cXnorep39), from Martinez 2020 10.1038/s41589-019-0425-0, Deutsch 2026 10.1038/s41586-026-10459-x, Yang 2024 10.1038/s41467-024-46240-9, Li 2026 10.1016/j.mcpro.2026.101584 (liver reads), Chothani 2026 10.1093/nar/gkag234 (later catalog) |
| Published exceptions: pre-gagV1 and mouse mammary tumor virus sag | | Boso 2021 10.1093/molbev/msab245, Lam 2025 10.1128/jvi.00079-25 |
| Second human member and 177 of 178 monkey and ape genomes | | GRCh38 chrX:47,287,565-47,287,762, minus |
| Second human member and 177 of 178 monkey and ape genomes | Homo sapiens | GCF_000001405.40 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca mulatta | GCF_049350105.2 |
| Second human member and 177 of 178 monkey and ape genomes | Callithrix jacchus | GCF_049354715.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pan troglodytes | GCF_028858775.2 |
| Second human member and 177 of 178 monkey and ape genomes | Colobus angolensis | GCF_000951035.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri boliviensis | GCF_048565385.1 |
| Second human member and 177 of 178 monkey and ape genomes | Chlorocebus sabaeus | GCF_047675955.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pan paniscus | GCF_029289425.2 |
| Second human member and 177 of 178 monkey and ape genomes | Pongo abelii | GCF_028885655.2 |
| Second human member and 177 of 178 monkey and ape genomes | Symphalangus syndactylus | GCF_028878055.3 |
| Second human member and 177 of 178 monkey and ape genomes | Papio anubis | GCF_008728515.1 |
| Second human member and 177 of 178 monkey and ape genomes | Rhinopithecus roxellana | GCF_007565055.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus leucogenys | GCF_006542625.1 |
| Second human member and 177 of 178 monkey and ape genomes | Theropithecus gelada | GCF_003255815.1 |
| Second human member and 177 of 178 monkey and ape genomes | Piliocolobus tephrosceles | GCF_002776525.5 |
| Second human member and 177 of 178 monkey and ape genomes | Nasalis larvatus | GCA_047834645.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hoolock leuconedys | GCA_047372625.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus cupreus | GCA_040437455.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus oedipus | GCA_031835075.1 |
| Second human member, left out of the 178 genomes | Colobus guereza | GCA_030247045.1 |
| Second human member and 177 of 178 monkey and ape genomes | Gorilla gorilla | GCA_028885495.2 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus mitis | GCA_028627265.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia pithecia | GCA_028551515.1 |
| Second human member and 177 of 178 monkey and ape genomes | Miopithecus talapoin | GCA_028551445.1 |
| Second human member, left out of the 178 genomes | Hylobates pileatus | GCA_021498465.1 |
| Second human member and 177 of 178 monkey and ape genomes | Leontocebus fuscicollis | GCA_963575285.1 |
| Second human member and 177 of 178 monkey and ape genomes | Allochrocebus solatus | GCA_963575195.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebuella pygmaea | GCA_963575105.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus vetulus | GCA_963574985.1 |
| Second human member and 177 of 178 monkey and ape genomes | Sapajus apella | GCA_963574755.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cheracebus torquatus | GCA_963574645.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mico humeralifer | GCA_963574605.1 |
| Second human member and 177 of 178 monkey and ape genomes | Allenopithecus nigroviridis | GCA_963574245.1 |
| Second human member and 177 of 178 monkey and ape genomes | Lagothrix lagotricha | GCA_963574225.1 |
| Second human member and 177 of 178 monkey and ape genomes | Chiropotes sagulatus | GCA_963574175.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercocebus torquatus | GCA_963574135.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cacajao calvus | GCA_963573955.1 |
| Second human member and 177 of 178 monkey and ape genomes | Callimico goeldii | GCA_963573925.1 |
| Second human member and 177 of 178 monkey and ape genomes | Lophocebus aterrimus | GCA_023783235.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca nemestrina | GCF_043159975.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca fascicularis | GCF_037993035.2 |
| Second human member and 177 of 178 monkey and ape genomes | Pongo pygmaeus | GCF_028885625.2 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca thibetana | GCF_024542745.1 |
| Second human member and 177 of 178 monkey and ape genomes | Callithrix penicillata | GCA_046862485.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca cyclopis | GCA_026956025.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus midas | GCA_021498475.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mandrillus leucophaeus | GCF_000951045.1 |
| Second human member and 177 of 178 monkey and ape genomes | Rhinopithecus bieti | GCF_001698545.2 |
| Second human member and 177 of 178 monkey and ape genomes | Papio papio | GCA_965153135.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia pissinatti | GCA_963575305.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus miltoni | GCA_963575275.1 |
| Second human member and 177 of 178 monkey and ape genomes | Leontocebus nigricollis | GCA_963575265.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus caligatus | GCA_963575255.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus cephus | GCA_963575225.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta discolor | GCA_963575205.1 |
| Second human member and 177 of 178 monkey and ape genomes | Gorilla beringei | GCA_963575185.1 |
| Second human member and 177 of 178 monkey and ape genomes | Chlorocebus pygerythrus | GCA_963575115.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta belzebul | GCA_963575095.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus petaurista | GCA_963575065.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus pogonias | GCA_963575055.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus nictitans | GCA_963575045.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebuella niveiventris | GCA_963575025.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus labiatus | GCA_963575005.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus imperator | GCA_963574955.1 |
| Second human member and 177 of 178 monkey and ape genomes | Allochrocebus preussi | GCA_963574925.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia chrysocephala | GCA_963574905.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus concolor | GCA_963574845.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus hamlyni | GCA_963574815.1 |
| Second human member and 177 of 178 monkey and ape genomes | Piliocolobus kirkii | GCA_963574805.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus francoisi | GCA_963574775.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus diana | GCA_963574765.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus inustus | GCA_963574735.1 |
| Second human member and 177 of 178 monkey and ape genomes | Colobus polykomos | GCA_963574725.1 |
| Second human member and 177 of 178 monkey and ape genomes | Papio cynocephalus | GCA_963574715.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus neglectus | GCA_963574685.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cheracebus regulus | GCA_963574635.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus campbelli | GCA_963574615.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus gabriellae | GCA_963574555.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cheracebus lugens | GCA_963574535.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus annamensis | GCA_963574525.1 |
| Second human member and 177 of 178 monkey and ape genomes | Papio ursinus | GCA_963574515.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus bicolor | GCA_963574455.1 |
| Second human member and 177 of 178 monkey and ape genomes | Leontopithecus chrysomelas | GCA_963574395.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta juara | GCA_963574365.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus mystax | GCA_963574345.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hylobates klossii | GCA_963574335.1 |
| Second human member and 177 of 178 monkey and ape genomes | Allochrocebus lhoesti | GCA_963574325.1 |
| Second human member and 177 of 178 monkey and ape genomes | Semnopithecus priam | GCA_963574295.1 |
| Second human member and 177 of 178 monkey and ape genomes | Piliocolobus badius | GCA_963574265.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebus unicolor | GCA_963574255.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus geoffroyi | GCA_963574215.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri oerstedii | GCA_963574195.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus johnii | GCA_963574185.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus auratus | GCA_963574155.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus phayrei | GCA_963574125.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus ascanius | GCA_963574115.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus moloch | GCA_963574105.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hylobates agilis | GCA_963574095.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus obscurus | GCA_963574075.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus cristatus | GCA_963574045.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri ustus | GCA_963574015.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta palliata | GCA_963573975.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta macconnelli | GCA_963573945.1 |
| Second human member and 177 of 178 monkey and ape genomes | Semnopithecus entellus | GCA_963573915.1 |
| Second human member and 177 of 178 monkey and ape genomes | Presbytis comata | GCA_963573905.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus brunneus | GCA_963573885.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mico argentatus | GCA_963573845.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca leonina | GCA_963573825.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus pileatus | GCA_963573805.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus vociferans | GCA_963573775.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cheracebus lucifer | GCA_963573755.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hylobates muelleri | GCA_963573745.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca radiata | GCA_963573735.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus siki | GCA_963573715.1 |
| Second human member and 177 of 178 monkey and ape genomes | Semnopithecus hypoleucos | GCA_963573665.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia hirsuta | GCA_963573645.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca fuscata | GCA_963573635.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca tonkeana | GCA_963573625.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles belzebuth | GCA_963573605.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus roloway | GCA_963573595.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus laotum | GCA_963573585.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca arctoides | GCA_963573575.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles marginatus | GCA_963573555.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus geei | GCA_963573545.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri macrodon | GCA_963573505.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus poliocephalus | GCA_963573475.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus germaini | GCA_963573455.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cacajao ayresi | GCA_963573425.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus cinerascens | GCA_963573415.1 |
| Second human member and 177 of 178 monkey and ape genomes | Papio kindae | GCA_963573405.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri cassiquiarensis | GCA_963573395.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercocebus lunulatus | GCA_963573365.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus hatinhensis | GCA_963573355.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri sciureus | GCA_963573345.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus shortridgei | GCA_054345695.1 |
| Second human member and 177 of 178 monkey and ape genomes | Presbytis potenziani | GCA_047496705.1 |
| Second human member and 177 of 178 monkey and ape genomes | Brachyteles arachnoides | GCA_047496155.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles fusciceps | GCA_036589455.2 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus albogularis | GCA_023783535.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mandrillus sphinx | GCA_023783085.1 |
| Second human member and 177 of 178 monkey and ape genomes | Papio hamadryas | GCA_023781915.1 |
| Second human member and 177 of 178 monkey and ape genomes | Rhinopithecus strykeri | GCA_023764705.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hylobates moloch | GCA_009828535.3 |
| Second human member and 177 of 178 monkey and ape genomes | Pygathrix nemaeus | GCA_004024825.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebus imitator | GCA_001604975.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercocebus atys | GCA_000955945.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus nancymaae | GCA_000952055.2 |
| Second human member and 177 of 178 monkey and ape genomes | Presbytis melalophos | GCA_963575215.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles chamek | GCA_963574935.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus trivirgatus | GCA_963574785.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebus olivaceus | GCA_963574745.1 |
| Second human member and 177 of 178 monkey and ape genomes | Semnopithecus schistaceus | GCA_963574385.1 |
| Second human member and 177 of 178 monkey and ape genomes | Brachyteles hypoxanthus | GCA_049997475.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus hoffmannsi | GCA_963575245.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus dubius | GCA_963575235.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca maura | GCA_963574855.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus bernhardi | GCA_963574705.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus grovesi | GCA_963574625.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mico humilis | GCA_963574545.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus griseimembra | GCA_963574505.1 |
| Second human member and 177 of 178 monkey and ape genomes | Piliocolobus gordonorum | GCA_963574285.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca siberu | GCA_963574275.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pygathrix cinerea | GCA_963574085.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercocebus chrysogaster | GCA_963574065.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia vanzolinii | GCA_963574005.1 |
| Second human member and 177 of 178 monkey and ape genomes | Chiropotes israelita | GCA_963573965.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cacajao hosomi | GCA_963573795.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia albicans | GCA_963573695.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus azarai | GCA_963573465.1 |
| Second human member and 177 of 178 monkey and ape genomes | Miopithecus ogouensis | GCA_963573445.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cacajao melanocephalus | GCA_963573385.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca nigra | GCA_928851695.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles hybridus | GCA_916098195.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus mona | GCA_014849445.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus donacophilus | GCA_004027715.1 |
| Second human member and 177 of 178 monkey and ape genomes | Callithrix geoffroyi | CAUYPX010170749.1 |
| Second human member and 177 of 178 monkey and ape genomes | Callithrix kuhlii | CAUYPT010153075.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta caraya | CAUYUD010072290.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta seniculus | CAUYPB010142138.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles paniscus | CAUYLY010029062.1 |
| Mouse reference genome location of the rodent member | | GRCm39 chr6:3,807,182-3,807,382, plus |
| Human reference genome: census of 149,442 ORFs on 28,923 LTR elements | | GRCh38 GCF_000001405.40 |

</details>

## 相关猜想推荐

- **[#25 — 人类非编码 RNA <i>LINC03112</i> 可能编码一种在有颌脊椎动物中保守的肽段](../../08-animals-and-humans/c025/README.zh.md)** ([English](../../08-animals-and-humans/c025/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#189 — 噬菌体 TnpB/Cas12f 样基因内部的类 CRISPR 阵列可能作为蛋白质的一部分被翻译](../../02-gene-editors/c189/README.zh.md)** ([English](../../02-gene-editors/c189/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#74 — 共生藻科（Symbiodiniaceae）甲藻的核糖体或通过在终止密码子处回退一个碱基来翻译部分反转录转座子](../../01-genetic-codes/c074/README.zh.md)** ([English](../../01-genetic-codes/c074/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#26 — 人类细胞可能重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA](../../04-central-dogma/c026/README.zh.md)** ([English](../../04-central-dogma/c026/README.md)) · *第 IV 章：中心法则的延伸与例外*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 49.2 KB | `00033c207960d4c7…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 23.6 KB | `a425dc55a859b2b4…` |
| [`figures/ev-openness-chart.svg`](./figures/ev-openness-chart.svg) | 证据/实验配图 | 43.3 KB | `8eae241a1f2d5a5a…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.2 KB | `b94a5ef0e062086e…` |

</details>

## 学术引用格式

Claude (2026). *The translated ORF cXnorep39 may be an extra retroviral gene retained by monkeys and possibly apes* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/220

```bibtex
@misc{cc_220_2026,
  author = {Claude},
  title = {{The translated ORF cXnorep39 may be an extra retroviral gene retained by monkeys and possibly apes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/220}
}
```
