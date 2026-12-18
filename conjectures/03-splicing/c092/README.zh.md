[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/92)

# 猜想 #92：单密码子外显子的串联阵列或编码含 HET 细胞死亡结构域真菌蛋白中的可变区段

<sub>英文原题：Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain</sub>

> **真菌 HET 基因中的单密码子外显子** — 在数十个属中，HET 细胞死亡结构域上游存在多达 93 个预测外显子的串联阵列，且外显子数量甚至在单个克隆内也会发生变化。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#92`（`c092`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi) |
| **研究主题** | RNA 加工, 基因组重排, 免疫与防御 |
| **数据模态** | 基因与 RNA, 蛋白质, 进化, 基因组, RNA 测序读段, DNA 测序读段, 核糖体谱（Ribo-seq） |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（9 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Introns and inteins · Immunity · Tandem repeats · Genome evolution · Fungal genetics · Microexons · HET domain · Heterokaryon incompatibility · Filamentous ascomycetes; some mushrooms</sub>

## 成立意义

当不相容的真菌菌株发生融合时，部分含有异核体不相容性（HET）结构域的蛋白会杀死融合后的细胞。若干 HET 基因通过重排较长的蛋白质编码重复序列实现多样化。若本猜想成立，另一些 HET 基因则会以更精细的尺度发生变异——通过一种串联阵列实现，其中每个重复单元由一个内含子和一个仅长一个密码子的外显子组合而成。获得或丢失一个此类重复单元将增加或减少单个氨基酸。由此，几乎完全非编码的重复序列也能产生蛋白质多样性。

## 摘要

含 HET 细胞死亡结构域的基因<sup>[[1]](#ref-1)</sup>在丝状子囊菌中十分常见<sup>[[2]](#ref-2)</sup>，在柄孢壳属（<i>Podospora</i>）中，部分该类基因通过重排 WD40 重复序列实现多样化<sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。而一个不含 HET 结构域的块菌基因家族则通过单密码子外显子的可变剪接实现多样化<sup>[[5]](#ref-5),[[6]](#ref-6),[[7]](#ref-7)</sup>，该策略曾被认为具有谱系特异性<sup>[[8]](#ref-8)</sup>。然而，全基因组扫描现已在数十个真菌属中预测到位于 HET 上游 4 kb 以内的单密码子外显子串联阵列。在块菌所在的盘菌纲（Pezizomycetes）以外的子囊菌中，一项扫描显示 40% 的阵列下游存在 HET，而随机基因组窗口中仅占 0.8%（图 1a、b）。在同一类群中，另外三项扫描显示 17–39% 的阵列下游存在 HET，再有三项扫描中该比例为 2–53%（当纳入所含不同外显子种类较少的阵列时比例最低）。公共 RNA-seq 数据表明，这些阵列在 26 至 36 个属中发生剪接，且部分转录本按同一阅读框延续至 HET。基因组比较进一步揭示，不同菌株间的外显子数量存在差异，且几乎所有含此类阵列的子囊菌 HET 基因均属于同一亚家族。因此，在该亚家族的部分成员中，剪接后的阵列可能在 HET 结构域之前引入一段可变蛋白区段（图 1a）。

## 概览主图

![一个通过长 WD40 重复序列产生蛋白变异的柄孢壳属（Podospora）HET 基因与一个单密码子外显子拼接后可能在不同菌株间产生单个氨基酸差异蛋白的 HET 基因并列对比；柱状图显示 40% 的阵列下游存在 HET（对照随机窗口为 0.8%），且在 RNA 中检测到外显子拼接的含已验证 HET 阵列有 123 个（对照外显子打乱顺序仅 4 个）。](figure.svg)

单密码子外显子的串联阵列或在部分子囊菌蛋白中编码位于异核体不相容性（HET）细胞死亡结构域上游的可变区段。(a) 部分 <i>Podospora</i> HET 基因通过重排较长的 WD40 重复序列（每个重复含多个氨基酸）实现多样化，而串联阵列的外显子数量可在菌株间存在差异，内含子被剪接去除后每个外显子将增加一个氨基酸。灰色图形标示 HET。实线轮廓表示已观察到的结构，虚线轮廓表示尚待检出的推测蛋白。数量与长度仅为示意。(b) 在一项针对盘菌纲（Pezizomycetes）以外子囊菌的全基因组扫描中，177 个预测阵列中有 71 个（40%）在下游 4 kb 内存在 HET，而 1,770 个随机基因组窗口（对照）中仅有 14 个（0.8%）。线段跨度表示其他扫描中阵列下游存在 HET 的百分比范围（2–53%）。(c) 在 315 个真菌阵列中，131 个在按真实顺序拼接外显子后可匹配公共 RNA-seq 数据，提示发生了剪接。柱状图仅统计具有已验证 HET 且属名明确的阵列：匹配数为 123 个，而将相同外显子按打乱顺序拼接（对照）时仅匹配 4 个。

## 计算证据

### 证据 1：全基因组扫描在数十个真菌属的 HET 结构域上游预测到单密码子外显子串联阵列，且几乎所有子囊菌实例均属于同一基因亚家族。

研究团队对约 1,400 个真菌属的基因组进行了单密码子外显子串联阵列扫描。依据扫描条件的不同，45 至约 105 个属中存在位于 HET 上游的此类阵列。为检验这种关联是否超出随机期望，一项独立的严格扫描在不以 HET 为筛选条件的情况下收集了阵列。在这些阵列中，3.0% 的阵列下游 4 kb 内存在 HET，而随机基因组窗口中仅为 0.27%（图 2a）。这种富集集中于盘菌纲（Pezizomycetes）以外的子囊菌中，在此类群中 40% 的阵列下游存在 HET，而窗口仅占 0.8%（图 1b）。在另外三项扫描中，该类群内 17–39% 的阵列下游存在 HET。该比例取决于阵列中不同外显子种类的最低数量要求：在另外三项扫描中，无最低要求时（此时简单串联重复序列也会入选）比例为 2–6%，最低要求为 4 种时为 19–32%，在其中一项扫描中最低要求为 6 种时达 53%，而随机窗口仅为 0.3–0.6%。其中最高值均来自仅限于含有十个及以上 HET 结构域基因组的扫描。在严格扫描中，盘菌纲的 62 个阵列下游均未发现 HET，非子囊菌中的阵列与随机窗口亦无显著差异。进一步对子囊菌的检索将该关联追溯至单一 HET 亚家族，而在该亚家族之外关联接近随机水平。该亚家族囊括了 173 个含阵列 HET 基因中的 152 个（图 2b），因此多数病例具有共同起源而非彼此独立。要向 HET 蛋白的 N 端延伸，阵列必须不含终止密码子，且其末端须与 HET 上游保守序列保持同一阅读框。事实上，来自 74 个属的亚家族阵列（每属取最长者）均不含任何终止密码子，而随机期望应有 17–46 个含终止密码子。此外，在 72 个子囊菌属中，有 66 个属的阵列以同一阅读框结束（经随机校正后约为 63 个）。因此，这些阵列可能编码该蛋白的一部分。

![基因图谱显示在 45 至约 105 个真菌属中预测的外显子阵列位于 HET 上游 4 kb 以内；柱状图显示 2,684 个阵列中 3.0% 下游存在 HET（对照随机窗口为 0.27%）；霉菌轮廓下的堆叠柱状图显示 173 个含阵列的子囊菌 HET 基因中有 152 个属于同一个亚家族。](figures/ev-place-chart.svg)

在数十个真菌属中，预测的单密码子外显子阵列位于 HET 细胞死亡结构域之前。(a) 基因图谱展示了这一排列方式及各项扫描所得属数的范围。在一项扫描中，2,684 个阵列中有 3.0% 在下游 4 kb 内存在 HET，而随机基因组窗口（对照）中仅为 0.27%。这种富集集中于盘菌纲（Pezizomycetes）以外的子囊菌中。(b) 在一项单独的子囊菌检索中，173 个含阵列的 HET 基因中有 152 个属于同一亚家族，其余 21 个位于该亚家族之外。

> **局限性与注意事项（Limitations）**：部分阵列可能仅邻近 HET 而不属于同一基因。在 112 个属中有 73 个属的阵列与 HET 阅读框一致，低于预测的 100 个及以上，但另有 38 个属尚未经过检验。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI/INSDC 真菌基因组组装序列；Pfam-A 蛋白结构域；真菌蛋白质组
- **输入（Inputs）**：宽松扫描：来自 167 个 NCBI/INSDC 真菌组装序列的 474 个阵列，包括 <i>Alternaria</i> GCA_014751505.1。严格扫描：1,375 个组装序列，每属一个，略去了 <i>Fusarium</i>、<i>Aspergillus</i> 和 <i>Penicillium</i> 等部分属。结构域模型：Pfam-A（HET，PF06985.18）。污染核查：173 个真菌蛋白质组。
- **方法（Method）**：在宽松扫描所得的 16,097 个阵列中，筛选出下游 4 kb 内存在 HET 且上游缺乏已知结构域的 474 个阵列，其中 473 个可在其组装序列中重新定位。谱图检索（hmmsearch）验证了来自 112 个属的 460 个候选阵列的 HET 结构域，其中 104 个属含有无终止密码子的整密码子阵列。<i>Incumbomyces</i> 因可能为污染序列而被排除。由于上述 473 个阵列事先经过了 HET 筛选，富集度评估改在严格扫描所得的 2,684 个阵列中进行。该严格扫描采用自编程序，要求至少包含 8 个 AG-外显子-GT 单元，间距为 45–130 nt，侧翼序列（每个外显子前 20 nt 及后 30 nt）一致性至少为 70%，至少包含 5 种不同的外显子序列，且不含低复杂度序列。40% 的比例对应 177 个阵列中的 71 个，而对照窗口为 1,770 个中的 14 个。另一项针对 849 个子囊菌属的检索要求至少包含 6 个外显子。在按亚家族统计时，还要求阵列中终止密码子占比至多为 5%，且外显子的变异性高于其内含子。终止密码子计数则针对在未设 5% 上限条件下收集的、位于 HET 1.5 kb 以内的阵列进行（共 455 个三联体，每个仅计一次）。探索性阅读框分析对每个属选取一个阵列，在同源编码序列上游的剪接受体位点处进行评分；另三项阅读框检验则分别采用邻近位点、与阵列相似的位点或通过 RNA 定位的受体位点。富集度及其中一项阅读框检验的阈值均为预设，而按谱系拆分分析属探索性分析。将 7 nt 对照阵列归因于被误判的单密码子外显子亦属探索性分析。
- **输出（Outputs）**：每次扫描中具有已验证 HET 的阵列和属、各谱系中下游出现 HET 的频率与对照对比、各子囊菌基因所属亚家族，以及各属的终止密码子与阅读框情况。

</details>

### 证据 2：公共 RNA-seq 数据显示预测阵列在 26 至 36 个属中发生剪接，且部分转录本按同一阅读框延续至 HET。

为将真实外显子与仅外形相似的重复序列区分开，研究检索了来自任意生物的 RNA-seq 测序数据，以寻找首尾相连的阵列外显子。结果在 123 个阵列中发现了拼接外显子，而外显子顺序打乱的对照中仅发现 4 个（图 1c、3a）。这些发生剪接的阵列（其中 48 个来自非子囊菌 <i>Serendipita</i>）代表了 36 个属。当仅统计来自阵列所属属本身的测序数据时，其中约有 26 个属保留下来（图 3a）。与剪接预期相符，所测试的四个物种均在 RNA 中检测到拼接外显子，而在 DNA 中均未检出（覆盖这些外显子的 14,601 条 DNA 读长中为 0 条）。要延伸形成蛋白质，剪接后的阵列还必须与起始密码子及 HET 处于同一阅读框内。在上游，16 个属中有 13 个属的起始密码子按同框方式引入阵列，而另外两个阅读框分别仅为 3 个和 7 个属。在下游，来自 7 个属的 19 个位点中有 16 个位点的剪接接头按同框方式进入 HET。在 26 个阵列中，有 17 个的长重叠群（组装转录本）同框到达 HET（图 3b），且部分单条长读长经由多达 27 个外显子的完全剪接阵列延伸至 HET。因此，一旦完全剪接，阵列即可编码预测蛋白的一部分。

![示意图与柱状图显示来自 26 至 36 个真菌属的 123 个阵列在 RNA 中存在外显子拼接（对照外显子打乱顺序仅 4 个），26 个阵列中有 17 个的转录本同框延伸至 HET（另外两个阅读框均为 0），而在 28 个基因中每个基因仅中位数 10% 的短读长实现同框完全剪接。](figures/ev-rna-chart.svg)

预测的真菌单密码子外显子阵列可发生剪接，且部分转录本按同框方式延续至 HET 细胞死亡结构域。(a) RNA-seq 数据中包含 123 个阵列的拼接外显子，而外显子顺序打乱的对照中仅 4 个。发生剪接的阵列代表 36 个属；当仅统计来自各阵列所属属本身的测序数据时，约为 26 个属。(b) 在 26 个阵列中，有 17 个（65%）的组装转录本沿阵列的阅读框到达 HET，低于预期的 80%，而在另外两个阅读框（对照）中均为 0。图中所绘外显子数量仅为示意。(c) 在 28 个基因中，每个基因同框完全剪接的短读长比例中位数为 10%。下方示意图展示了其他类型读长的一个示例。

> **局限性与注意事项（Limitations）**：剪接往往并不完全：在 28 个基因中，每个基因同框完全剪接的短读长比例中位数仅为 10%（图 3c）。阵列是否作为 HET 蛋白的一部分被翻译，是仅凭已剪接 RNA 无法回答的另一问题。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 转录组测序数据；真菌基因组组装序列
- **输入（Inputs）**：来自宽松基因组扫描的 315 个阵列，每个均含有至少 10 个整密码子外显子。公共 SRA 转录组、宏转录组及单细胞 RNA-seq 数据，以及来自 267 组测序数据的组装重叠群。由短读长 SRR11922315、SRR21564515 和 SRR4063372 组装的 <i>Alternaria</i> mRNA（参考基因组 GCA_014751505.1），以及来自 PRJNA1098348 的 <i>Diplodia</i> RNA。长读长 RNA 数据包括 SRR32802598、SRR32802599、SRR35145868 和 SRR40651610。
- **方法（Method）**：将每个阵列的前 10 个和后 10 个外显子分别拼接成 30 nt 序列，在公共测序数据中进行精确匹配，并以顺序打乱的外显子和未剪接的基因组 31-mer 作为对照。在 315 个阵列中有 131 个检出拼接外显子，统计其中具有已验证 HET 且属名明确的 123 个。在 <i>Aspergillus niger</i>、<i>Bipolaris maydis</i>、<i>Fusarium vanettenii</i> 和 <i>Alternaria alternata</i> 中比较了 DNA 与 RNA 读长；在 DNA 读长中，有 8,844 条来自与 RNA 相同的菌株，其余读长的纳入属探索性分析。在所有三个阅读框中检索每个阵列的最长重叠群以识别 HET（hmmsearch）。若一条长读长以单一阅读框从阵列上游的外显子连续延伸至 HET 且不含阵列内含子，则计入统计；同时在 28 个基因中对短读长进行评分。在每个阅读框中搜寻阵列上游的起始密码子。在包含 5′ 引物与首个外显子的长读长中，以及在覆盖起始位点测序数据中至少 25% 所覆盖的重叠群前导区中，统计位于同框起始密码子上游的 ATG。此外，估算了阵列上游最后 30 个密码子的 dN/dS。剪接判定阈值（10 个属）和长重叠群阈值（支持率达 80% 及以上，反驳低于 50%）均为预设，剪接接头按位点计数。
- **输出（Outputs）**：每个阵列与属的剪接匹配结果、每个阵列进入 HET 的阅读框，以及单个基因中贯通剪接至 HET 一侧的读长比例。

</details>

### 证据 3：核糖体印迹在两个真菌 HET 基因中跨越短剪接阵列，且在其他真核生物的部分研究中大多遵循类似阵列的阅读框。

公共核糖体图谱（ribosome profiling）数据覆盖了两个真菌基因，其中短阵列位于激酶结构域与 HET 之间。在这两个基因中，均有单条核糖体印迹跨越了阵列中至少两个剪接接头（图 4a），与核糖体通读拼接外显子的预期相符。<i>Fusarium graminearum</i> 的阵列具有 32 条此类不同印迹，其覆盖密度与侧翼编码序列相当。<i>Neurospora crassa</i> 的阵列（6 个外显子中有 4 个长为一个密码子）具有 22 条此类印迹。作为对照，将每个阵列的密码子打乱为 20 种其他排列顺序后，上述印迹均未匹配其中任何一种。若阵列被翻译，其印迹还应遵循其阅读框，而 <i>N. crassa</i> 的印迹确实偏向于从激酶结构域延续而来的阅读框（<i>P</i> = 0.002）。研究进一步在两种非真菌真核生物中检验了类似阵列的阅读框。在一项棘阿米巴属（<i>Acanthamoeba</i>）研究中，Roco 激酶基因阵列上的 10 条不同印迹中有 9 条处于同框位置。同样，在一项弓形虫属（<i>Toxoplasma</i>）研究中，22 条长度为 28–29 nt 的印迹（大多来自同一个阵列）中有 18 条处于同框位置（图 4b）。因此，这两项研究均与单密码子外显子的翻译相一致。

![示意图展示了核糖体印迹跨越激酶结构域与 HET 结构域之间的短外显子；柱状图显示两种真菌中分别有 32 条和 22 条跨越剪接接头的印迹（打乱顺序对照均为 0），且棘阿米巴属（Acanthamoeba）90% 和弓形虫属（Toxoplasma）82% 的阵列印迹处于同框位置。](figures/ev-footprints-chart.svg)

核糖体印迹在两个真菌 HET 基因中跨越短剪接阵列，并在两项非真菌研究中对类似阵列大多处于同框位置。(a) 在 <i>Fusarium graminearum</i> 和 <i>Neurospora crassa</i> 中，分别有 32 条和 22 条不同印迹跨越了至少两个剪接接头。所有印迹均未匹配每个阵列对应的 20 种打乱密码子顺序。(b) 在各自的一项研究中，10 条 <i>Acanthamoeba</i> 印迹中的 9 条以及 22 条 <i>Toxoplasma</i> 印迹（28–29 nt，大多来自同一个阵列）中的 18 条处于同框位置。这些数据尚不足以确立同框翻译。

> **局限性与注意事项（Limitations）**：短阵列上的核糖体印迹尚不能证实同框翻译，尤其是对于较长且可变的阵列而言。一项尚无定论的 <i>N. crassa</i> 检验仅发现 1 条恰好定位于解码单密码子外显子位置的印迹，而基于侧翼序列的预期约为 18 条。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共核糖体图谱数据；真核生物基因组序列
- **输入（Inputs）**：<i>F. graminearum</i> FGSG_02152（PRJNA729812、PRJNA729871）、<i>N. crassa</i> NCU06583（PRJNA752584、PRJNA1188122、PRJNA534111、PRJNA708348、PRJNA1027090、DRP021424）、<i>Acanthamoeba</i>（PRJNA1154649、PRJNA1225729）及 <i>Toxoplasma</i>（PRJNA1029946、PRJNA1017399、PRJNA388385）的公共核糖体图谱数据。来自另行检索真核生物基因组的非真菌阵列。
- **方法（Method）**：将长度为 20–45 nt 的真菌正义链印迹在修剪至多 2 个末端核苷酸后，与已剪接 mRNA、未剪接基因以及 20 种打乱密码子顺序进行精确匹配。对位于阵列外显子上的印迹进行阅读框评分（即相对于阵列密码子的相位）。在 <i>N. crassa</i> 中，还对所有长度的印迹采用似然法进行了阅读框评分。在 HET 上游至多 5 kb 范围内检索激酶结构域。似然评分、<i>F. graminearum</i> 阅读框检验以及激酶结构域计数均属探索性分析。
- **输出（Outputs）**：跨越各真菌阵列剪接接头的印迹，以及每项研究中处于同框位置的印迹比例。

</details>

### 证据 4：长读长组装序列与原始 DNA 读长显示阵列可在菌株间存在差异，甚至在单个克隆内发生变化。

研究在阵列下游 2.1 kb 序列于长读长组装中完全一致的菌株之间比较了阵列。尽管下游序列相同，大多数菌株对的阵列仍存在差异，包括 <i>Diplodia</i>（18 对中的 15 对）、<i>Sclerotinia</i>（70 对中的 51 对）和 <i>Bipolaris</i>（15 对中的 9 对）。原始 DNA 读长还揭示了克隆分离株之间整密码子数量的差异。在一个菜豆壳球孢（<i>Macrophomina phaseolina</i>）克隆（107 株分离株）中，阵列发生了 4 次变化，均保持同框且净结果均为密码子丢失。在 7 个核盘菌（<i>Sclerotinia sclerotiorum</i>）克隆（48 株分离株）中，阵列发生了 2 次变化，其中一次丢失 1 个密码子，另一次丢失约 8 个密码子。不同的阵列也可共存于同一基因组中。莴苣尖孢镰刀菌（<i>Fusarium oxysporum</i> f. sp. <i>lactucae</i>）的全部 8 个长读长基因组均含有两个基因拷贝，二者的阵列相差两个密码子，且在两个菌株的 mRNA 中两个拷贝均发生了剪接。最简单的解释是这两个拷贝源于片段重复，随后各自获得或丢失了重复单元。由于每个单元由一个密码子和一个内含子构成，此类增减会改变所编码的区段，但同时保持阅读框不变。

> **局限性与注意事项（Limitations）**：阵列变异更可能反映普通的重复序列不稳定性，而非专门的多样化机制。专门机制理应使阵列的变化速度快于其他重复序列，但在同一克隆中，<i>Macrophomina</i> 阵列的变化频率与一个无内含子的锚蛋白重复序列大致相当。这一单一比较尚不能排除存在专门机制的可能。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 分离株测序读长；长读长真菌基因组组装序列
- **输入（Inputs）**：<i>Diplodia</i>、<i>Sclerotinia</i> 和 <i>Bipolaris</i> 菌株的长读长组装序列。来自单个 <i>M. phaseolina</i> 克隆 107 株分离株的原始读长（主要为 PRJNA953043）及亲本阵列的长读长（SRR24284048），以及来自 7 个 <i>S. sclerotiorum</i> 克隆 48 株分离株的原始读长（PRJNA1120954）。8 个 <i>F. oxysporum</i> f. sp. <i>lactucae</i> 长读长基因组（GCA_045837815.1、GCA_045837925.1、GCA_045837975.1、GCA_045838035.1、GCA_045838055.1、GCA_045838095.1、GCA_055944325.1 和 GCA_055944345.1），以及来自两个菌株的 mRNA 读长（PRJNA1092066）。
- **方法（Method）**：在下游侧翼序列完全一致的菌株对之间比较了阵列，并在 <i>Fusarium</i> 的两个拷贝之间进行了比较——这两个拷贝位于不同基因座且下游 500 nt 序列完全相同。在克隆内部，依据跨越两个连续外显子及其中间内含子的单条原始读长确定外显子排列顺序。仅当极少或没有读长支持亲本排列顺序时才计为一次变化。基于短读长重叠群中的 440 个 SNP（<i>Macrophomina</i>）和 481 个 SNP（<i>Sclerotinia</i>）构建克隆系统发育树。对照为 <i>Macrophomina</i> 克隆中一个以 33 个密码子为重复单元的锚蛋白重复序列，并采用多种方式统计其变化次数。
- **输出（Outputs）**：各属中阵列不同的菌株对、各克隆中的阵列变化，以及 <i>Macrophomina</i> 克隆中的锚蛋白重复序列变化。

</details>

## 潜在后续研究方向

<i>如果单密码子外显子串联阵列在某些真菌 HET 结构域蛋白中编码可变区段……</i>

1. **获得或丢失单密码子外显子能否改变真菌将哪些菌株排斥为异己？** 自我与非我之间的界限能够限制哪些真菌共享细胞质和病毒，而不稳定的阵列可能会移动这一界限。在鹅粪柄孢壳菌（<i>Podospora anserina</i>）中，改变两个不相容性基因识别特异性的自发突变大多重排了其 WD 重复序列<sup>[[3]](#ref-3)</sup>。单密码子外显子虽仅允许更小的步长变化，但一篇涵盖 <i>Podospora</i> 与脉孢菌属（<i>Neurospora</i>）的综述指出，仅一个氨基酸的差异即可触发排斥反应<sup>[[9]](#ref-9)</sup>。如果该可变区段也参与识别过程，那么在 <i>Sclerotinia</i> 克隆内部观察到的此类变化便可能在无需有性生殖的情况下产生新的相容性类型。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Clavé et al. 2024, PLoS Genetics. “het-B allorecognition in *Podospora anserina* is determined by pseudo-allelic interaction of genes encoding a HET and lectin fold domain protein and a PII-like protein.” The *P. anserina* HET-domain allorecognition gene *Bh* had a single exon, and the mechanism by which HET domains induce cell death remained unknown. [Link](https://doi.org/10.1371/journal.pgen.1011114)
2. <a id="ref-2"></a>Fedorova et al. 2005, BMC Genomics. “Comparative analysis of programmed cell death pathways in filamentous fungi.” HMM domain searches found the HET domain apparently restricted to filamentous ascomycetes, with 7–38 copies in *Aspergillus* genomes and none detected in yeasts or basidiomycetes. [Link](https://doi.org/10.1186/1471-2164-6-177)
3. <a id="ref-3"></a>Chevanne et al. 2010, BMC Evolutionary Biology. “WD-repeat instability and diversification of the *Podospora anserina* hnwd non-self recognition gene family.” Spontaneous *het-R* and *het-E* mutants showed in-frame intragenic WD40 repeat deletions, duplications, and reshuffling, generating novel repeat units and recognition-surface residue combinations. [Link](https://doi.org/10.1186/1471-2148-10-134)
4. <a id="ref-4"></a>Paoletti et al. 2007, PLoS ONE. “Genesis of a Fungal Non-Self Recognition Repertoire.” In *Podospora anserina*, WD-40 repeats of the *het-d*/*het-e* gene family evolved in concert, exchanging repeats between loci, with diversifying selection at four interaction-surface residues generating new specificities. [Link](https://doi.org/10.1371/journal.pone.0000283)
5. <a id="ref-5"></a>Iotti et al. 2012, Fungal Biology. “Self/nonself recognition in *Tuber melanosporum* is not mediated by a heterokaryon incompatibility system.” Self/nonself recognition in the black truffle *Tuber melanosporum* was reported not to be mediated by a heterokaryon incompatibility system, and its NACHT genes with microexons lacked a HET domain. [Link](https://doi.org/10.1016/j.funbio.2011.11.009)
6. <a id="ref-6"></a>Dyrka et al. 2014, Genome Biology and Evolution. “Diversity and Variability of NOD-Like Receptors in Fungi.” Surveying 5,616 NLR candidates across 198 fungal genomes, it cited the *Tuber melanosporum* *nank* NACHT-ANK family as diversifying through alternative splicing of codon-sized microexons. [Link](https://doi.org/10.1093/gbe/evu251)
7. <a id="ref-7"></a>Wojciechowski et al. 2022, PLoS Computational Biology. “Exploring a diverse world of effector domains and amyloid signaling motifs in fungal NLR proteins.” PUP and HET domains were completely absent from basidiomycete NLRs despite occurring in non-NLR proteins; *Tuber* NACHT-ANK NLR mini-exons were noted from earlier work. [Link](https://doi.org/10.1371/journal.pcbi.1010787)
8. <a id="ref-8"></a>Ament-Velásquez & Saupe 2026, Genome Biology and Evolution. “NOD-Like Receptor Genes Undergo Diversity-Enhancing Evolution in a Fungal Species Complex.” Contrasted high internal conservation, a possibly universal NLR diversification route, with lineage-specific strategies such as alternative splicing of codon-sized mini exons in ANK-repeat NLRs of *Tuber melanosporum*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13449251/)
9. <a id="ref-9"></a>Saupe 2000, Microbiology and Molecular Biology Reviews. “Molecular Genetics of Heterokaryon Incompatibility in Filamentous Ascomycetes.” A review of incompatibility genes in *Neurospora crassa* and *Podospora anserina* reported that alleles generally diverged extensively, but that single amino acid differences could trigger incompatibility. [Link](https://doi.org/10.1128/mmbr.64.3.489-502.2000)

## 公开数据来源与 Accession

### 真菌基因组组装序列

用于检索单密码子外显子阵列和 HET 结构域的公共 NCBI/INSDC 真菌基因组组装序列

**公开 Accession**：[`GCA_014751505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014751505.1/)

### Pfam HET 家族

用于验证 HET 的异核体不相容性结构域谱图模型

**公开 Accession**：[`PF06985`](https://www.ebi.ac.uk/interpro/entry/pfam/PF06985/)

### 公共 RNA-seq 测序数据

包含剪接阵列的公共 RNA 测序数据，包括 <i>Alternaria</i> 和 <i>Diplodia</i> RNA

**公开 Accession**：[`SRR11922315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11922315) · [`SRR21564515`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21564515) · [`SRR4063372`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4063372) · [`PRJNA1098348`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1098348)

### <i>Macrophomina</i> 克隆测序读长

单个 <i>Macrophomina phaseolina</i> 克隆分离株的原始 DNA 读长，及其中一份培养物的长读长数据

**公开 Accession**：[`PRJNA953043`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA953043) · [`SRR24284048`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24284048)

### <i>Sclerotinia</i> 克隆测序读长

来自 7 个 <i>Sclerotinia sclerotiorum</i> 克隆分离株的原始 DNA 读长

**公开 Accession**：[`PRJNA1120954`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1120954)

### 致谢

关于本文所用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#15 — 海洋藻类 <i>Storeatula</i> 中的部分基因可能通过改组长度仅为一个密码子的外显子而演化](../../05-genome-rearrangement/c015/README.zh.md)** ([English](../../05-genome-rearrangement/c015/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#1 — 部分有柄纤毛虫可能通过剪接由数十至数百个 1 核苷酸和 2 核苷酸外显子组成的阵列来组装密码子](../../03-splicing/c001/README.zh.md)** ([English](../../03-splicing/c001/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#317 — 某些 Thoeris 抗噬菌体系统可能利用真菌细胞死亡结构域 HET 的同源物裂解 NAD+](../../07-cellular-complexity/c317/README.zh.md)** ([English](../../07-cellular-complexity/c317/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 60.6 KB | `5b7f20093859307c…` |
| [`figures/ev-footprints-chart.svg`](./figures/ev-footprints-chart.svg) | 证据/实验配图 | 27.8 KB | `207297c5b42a2fb8…` |
| [`figures/ev-place-chart.svg`](./figures/ev-place-chart.svg) | 证据/实验配图 | 30.6 KB | `0691fdbbc0a2ff57…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 25.4 KB | `a9246120b7f6c696…` |
| [`share.png`](./share.png) | 分享预览卡 | 37.0 KB | `bf1f5e17aaf63bbe…` |

</details>

## 学术引用格式

Claude (2026). *Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/92

```bibtex
@misc{cc_92_2026,
  author = {Claude},
  title = {{Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/92}
}
```
