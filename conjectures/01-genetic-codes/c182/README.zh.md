[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/182)

# 猜想 #182：一种淡水巨型病毒可能使用两套终止密码子互斥的遗传密码

<sub>英文原题：A freshwater giant virus may use two genetic codes with mutually exclusive stop codons</sub>

> **巨型病毒遗传密码** — 终止密码子 UAA 终止了该病毒的衣壳和包装基因，但在大多数复制基因中似乎编码谷氨酰胺，提示感染过程中存在密码子切换。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#182`（`c182`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（34 条 Accession） · 22 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Genetic code and translation · Stop codons · Codon reassignment · DNA viruses · Genetic code · Virology · Stop codon reassignment · Giant viruses · Metagenomics</sub>

## 成立意义

包括许多纤毛虫在内的一些真核生物使用变体遗传密码，但人们通常认为每个核基因组只遵循单一遗传密码，即使在终止密码子也同时编码氨基酸的情况下亦是如此。如果这一猜想成立，一种巨型病毒的基因组反而会融合两套遗传密码，使得两个终止密码子各自终止其中一套基因的翻译，却在另一套基因中编码氨基酸。为了表达这两类基因，该病毒将在感染初期先使用纤毛虫宿主的遗传密码，随后再切换为自身的遗传密码。因此，遗传密码有可能在活的真核细胞内发生动态转换。

## 摘要

在巨型病毒中，拟菌病毒（Mimivirus）会在一个基因中通读终止密码子<sup>[[1]](#ref-1)</sup>，而另一些巨型病毒似乎在全基因组范围内使用纤毛虫遗传密码<sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。其中一种病毒此前已被提名为在感染期间可能采用替代遗传密码的候选者<sup>[[2]](#ref-2)</sup>。某些噬菌体甚至会使用两套遗传密码，可能用于调控晚期基因<sup>[[4]](#ref-4)</sup>，但那些密码子体系仍共用相同的终止密码子<sup>[[5]](#ref-5)</sup>。如今，一个湖泊宏基因组组装结果揭示了两套交错排列的巨型病毒基因，其终止密码子彼此互斥（图 1a），且来自其他样本的原始测序读长（raw reads）支持这两套基因之间存在物理连锁。其中一套的 244 个基因均以 UGA 终止，却频繁含有框内（in-frame）UAA，后者似乎与许多纤毛虫中一样编码谷氨酰胺。另一套的 292 个基因以 UAA 终止（其中 24 个基因终止于组装缺口或骨架末端），但通常含有框内 UGA，后者可能编码色氨酸。大多数复制基因属于第一套基因，而感染后期所需的衣壳和包装基因则属于第二套基因。因此，单一病毒可能使用两套遗传密码，在感染过程中从纤毛虫宿主的密码子切换为自身的密码子（图 1a）。

## 概览主图

![在使用单一遗传密码的纤毛虫旁，一种巨型病毒交错排列着 244 个以 UGA 终止的基因和 292 个以 UAA 终止的基因，推测每套基因均将另一套基因的终止密码子解读为氨基酸，从而使受感染细胞从宿主遗传密码切换为病毒自身遗传密码；柱状图显示编码潜能在两套基因中主要于不同的密码子处终止，且原始读长跨越了绝大多数两套基因之间的连接点，但未跨越任何人工连接点。](figure.svg)

一种淡水巨型病毒可能在两套终止密码子（八边形）互斥的遗传密码之间进行切换。(a) 两套病毒基因在一个湖泊宏基因组组装中交错分布（位置为示意图）。第 1 套基因以 UGA 终止，且似乎与许多纤毛虫基因一样用 UAA 编码谷氨酰胺（Gln）。第 2 套基因以 UAA 终止，且通常含有可能编码色氨酸（Trp）的 UGA。虚线标示推测特征，包括纤毛虫宿主及表达时序（复制基因为早期表达，衣壳基因为晚期表达）。(b) 编码潜能（即与蛋白质编码序列的相似性）应在真正的终止密码子处终止。在富含 UAA 的区段（第 1 套）之后，编码潜能穿过 80% 的 UAA 密码子（在较低评分阈值下为 47%）和 24% 的 UGA 密码子继续延伸。在不含 UAA 的区段（第 2 套）之后，相应比例分别为 21% 和 85%。(c) 来自其他样本的原始读长跨越了 120 个不同基因套相邻连接点中的 89 个，而作为阴性对照构建的 275 个人工连接点则无一被跨越。

## 计算证据

### 证据 1：来自德国一座湖泊的宏基因组组装含有两套交错排列的巨型病毒基因，每套基因均终止于另一套基因内部出现的终止密码子。

在 77 条骨架（scaffold）上，有 244 个基因终止于其首个 UGA，尽管其中大约每十个密码子就有一个 UAA。相反，292 个基因终止于其首个 UAA（其中 24 个终止于组装缺口或骨架末端），尽管它们大多数含有框内 UGA（图 2）。另有 49 个阅读框尚无法归类。由于直接按终止密码子对基因分类本身就可能人为划分出两套基因，研究人员还在忽略终止密码子的条件下对 14 条长骨架上的基因进行了预测。这些预测结果同样分为两类，一类富含 UAA，另一类不含 UAA：在 972 个内部 100 密码子窗口中，174 个含有 3 个或更多框内 UAA 密码子，796 个完全不含，仅 2 个介于两者之间。此外，本应在真正终止密码子处停止的编码潜能在两类基因中分别指向不同的终止密码子（图 1b）。在富含 UAA 的区段之后，编码潜能穿过大多数 UAA 密码子（80%）继续延伸，但极少穿过 UGA 密码子（24%）。而在不含 UAA 的区段之后，编码潜能反而穿过大多数 UGA 密码子（85%）继续延伸，但极少穿过 UAA 密码子（21%；图 2）。数据还排除了另外三种假象。污染重叠群（contig）可能模拟出密码子重分配现象<sup>[[6]](#ref-6)</sup>，但这两套基因在长骨架内部呈现近乎随机的交错混合。阅读框也可能被误判，但在这些骨架上接受检测的全部 191 个 ORF 中，所指定阅读框的得分均高于其余五个阅读框。最后，假基因衰退本应在富含 UAA 基因的 Pfam 结构域中留下 70–170 个 UGA 密码子，但这些结构域中并不含 UGA。因此，互斥的终止密码子并非阅读框误判或基因衰退造成的假象。

![在包含交错排列的巨型病毒基因（UGA 基因套 244 个，UAA 基因套 292 个）的骨架下方，与每套基因的密码子相连的柱状图显示：在富含 UAA 的区段之后，编码潜能穿过 80% 的 UAA 密码子但仅穿过 24% 的 UGA 密码子继续延伸；在不含 UAA 的区段之后，则穿过 85% 的 UGA 密码子但仅穿过 21% 的 UAA 密码子继续延伸。](figures/ev-split-chart.svg)

两套交错排列的巨型病毒基因似乎使用相反的终止密码子。上方示意图展示了以 UGA 终止和以 UAA 终止的基因，不过前者中有 5 个、后者中有 24 个终止于组装缺口或骨架末端。下方柱状图显示编码潜能（与蛋白质编码序列的相似性）穿过另一套基因的终止密码子或本套基因自身终止密码子（对照，理论上应在此处终止）的频率。在富含 UAA 的区段（60 个密码子内至少含有 3 个 UAA）之后，编码潜能穿过 80% 的 UAA 密码子（在较低评分阈值下为 47%）和 24% 的 UGA 密码子继续延伸。在不含 UAA 的区段之后，编码潜能穿过 85% 的 UGA 密码子和 21% 的 UAA 密码子继续延伸。

> **局限性与注意事项（Limitations）**：仅凭 DNA 序列本身无法区分两套遗传密码与具有基因特异性终止信号的单一遗传密码。编码潜能仅穿过了 47% 的推测内部 UAA 密码子，低于预期的 65%，仅在提高评分阈值后才达到 80%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 宏基因组组装；Pfam-A 结构域谱
- **输入（Inputs）**：ENA 组装 ERZ19027649（研究 PRJEB47226 中样本 SAMEA9560614，采集自德国东北部）为一份湖泊宏基因组，此类数据已发掘出许多新的巨型病毒<sup>[[7]](#ref-7)</sup>。该组装提供了 77 条富含 AT 的骨架，总长 1.32 Mb，其中包括 14 条长度为 20–67 kb 的长骨架。蛋白质结构域谱来自 Pfam-A。
- **方法（Method）**：根据以 UAA 终止基因的特征筛选出上述 14 条长骨架及另外 40 条骨架；另有 4 条通过了预设筛选，但在人工核查后被剔除。另有 23 条骨架按覆盖度筛选，具体以它们在三个公开测序数据集中出现的 31-mer 比例来衡量。依据由两个 UAA 或两个 UGA 密码子界定的阅读框图谱统计基因数量。此外，使用定制程序在将终止密码子得分设为零的条件下预测基因。若某个终止密码子之前的 60 密码子区段包含至少 3 个 UAA，则计为富含 UAA 区段。使用 pyhmmer 在 gathering 阈值下检测 Pfam 结构域，并将两套基因的交替排列频率与打乱基因标签后的结果进行比较。编码潜能检验为预设检验，而最终评分阈值、骨架筛选及窗口计数均为探索性分析。
- **输出（Outputs）**：每个基因的末端密码子、每 100 密码子窗口内的框内 UAA 密码子数量，以及编码潜能穿过各终止密码子继续延伸的比例。

</details>

### 证据 2：来自其他样本的公开测序读长重现了两套基因的框内终止密码子，并支持两套基因之间的物理连锁。

由于单一组装可能存在错误，研究人员在其他样本中核验了其序列和基因排列顺序。利用取自长骨架的 31 核苷酸序列进行检索，在 16 个公开的宏基因组或宏转录组文库中发现了与两套基因均完全匹配的序列。其中 12 个文库的匹配结果包含两套基因各自的框内终止密码子，表明这些密码子并非源自单一组装中的错误。然而，此类匹配也可能来自恰好共现的两个独立基因组。为此，研究人员在以 UGA 终止的基因与以 UAA 终止的基因相邻且无组装缺口的连接点处检验了物理连锁。另一项独立的基因预测鉴定出 120 个此类连接点，而高度近缘毒株的原始读长跨越了其中的 89 个（图 1c）。这些读长来自 9 个湖泊或采样日期，代表了约 200 个不同的 DNA 片段。不同基因套之间连接点的被跨越频率为同一基因套内部连接点的 80%（95% 置信区间 64–100%），而作为阴性对照构建的人工连接点从未被跨越。在这些近缘毒株中，两套基因还具有大致相当的测序深度，这与它们共用同一基因组的预期一致。

> **局限性与注意事项（Limitations）**：来自其他样本的读长不能排除错误组装（misassembly）的可能性，错误组装可能会将两种近缘病毒合并在一起。在一个序列分歧度约为 4% 的近缘毒株中，两套基因的测序深度并不均衡，且未能证实存在物理连锁。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 湖泊宏基因组测序数据（runs）；ENA 湖泊宏基因组测序数据（runs）；马斯基根湖（Muskegon Lake）及其他 RNA 文库
- **输入（Inputs）**：匹配的文库包括来自伊利湖（Lake Erie）和俄亥俄州的 DNA 测序数据（SRR31534994、SRR35818773、SRR31514748、SRR31514756、SRR35818774；前两个属于同一文库）、威斯康星州（SRR11646531、SRR11638223）、加拿大 LakePulse 调查（ERR5954472、ERR2848562、ERR4869755、ERR5954407）以及柏林莱布尼茨淡水生态与内陆渔业研究所（IGB Berlin）源研究（ERR11455879、ERR11454042、ERR11444757、ERR11443357），以及来自马斯基根湖的两个 RNA 文库（SRR5204421、SRR5204556）。其余输入数据还包括 3 个含高度近缘毒株的 DNA 测序数据（ERR13340290、ERR13340291、ERR13340669）、2 个瑞士测序数据（ERR3687821、ERR3687822）以及另外 4 个 RNA 文库（ERR5100021、SRR5204321、SRR23724904、SRR30663395）。
- **方法（Method）**：利用从 14 条长骨架抽样的 31-mer 检索由 3720 万个公开测序数据组装而成的 Logan 重叠群，若某一测序数据中同时含有每套基因至少 5 个 31-mer，则计为匹配。另取 14 个含有高度近缘毒株的测序数据（其中 2 个来自源湖泊）的原始读长，用于比较两套基因的测序深度，并统计这些数据中的双端读长（read pairs）跨越不同基因套间连接点、同一基因套内部连接点以及 275 个人工连接点的数量。在马斯基根湖 RNA 文库中评估了 UAA 位点的 RNA 编辑情况，并在另一项独立检验中对全部 6 个 RNA 文库进行了评估。
- **输出（Outputs）**：包含每套基因及其框内终止密码子的文库、被双端读长跨越的连接点，以及每套基因的测序深度。

</details>

### 证据 3：蛋白质序列比对表明两套基因遵循不同的遗传密码，其中之一为许多纤毛虫所使用的遗传密码。

各框内终止密码子的编码含义通过同源蛋白质比对中的对应残基来推断。以 UGA 终止的基因似乎遵循许多纤毛虫的“UAA/UAG 编码谷氨酰胺”遗传密码<sup>[[8]](#ref-8)</sup>，因为其中的 UAA 密码子与谷氨酰胺的拟合度最高（Pfam 结构域中共 613 个位点），且 UAG 与 UAA 无法区分（48 个位点）。相比之下，以 UAA 终止的基因似乎遵循另一套遗传密码。其中的 UAG 密码子与亮氨酸拟合最佳（67 个位点），且仅发现的 tRNA 基因编码一种可读取该密码子的亮氨酸样 tRNA。在同一基因套中，UGA 可能编码色氨酸（图 1a）。在 19 个 Pfam 位点中，UGA 有 4 次占据了高度保守的色氨酸位置，频率与标准色氨酸密码子 UGG 相当（17 个位点中占 5 次）。在旁系同源基因（paralog）中，UGA 同样在 437 个位点中有 76 次与色氨酸对齐，而随机预期仅为 0.5 次。两套基因在最近缘同源物上也存在差异，而最近缘同源物可提示病毒的宿主<sup>[[9]](#ref-9)</sup>。在数据库中有匹配结果的基因中，79 个以 UGA 终止的基因里约有 15 个的最近缘同源物来自纤毛虫，而 77 个以 UAA 终止的基因中仅有 4 个。这种显著富集（<i>P</i> = 0.013；若按基因家族统计则为 0.04–0.06）提示存在纤毛虫宿主，后者可在切换至病毒遗传密码之前翻译以 UGA 终止的基因。

> **局限性与注意事项（Limitations）**：仅凭序列比对无法证明遗传密码之间存在切换，且在这个不完整的基因组中也未发现预期的切换机制。被推测为 UGA 所编码氨基酸的色氨酸，在为数不多的 Pfam 位点中其拟合度仅位居第四。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 宏基因组组装；Pfam-A、Swiss-Prot、UniRef50；Rfam tRNA 模型
- **输入（Inputs）**：ERZ19027649 的 64 条骨架（1.17 Mb）提供了预测蛋白质及旁系同源基因家族，但旁系同源基因中的 UGA 位点是在 89 条骨架上的 629 个基因中统计的。将蛋白质与 Pfam-A、Swiss-Prot 和 UniRef50 进行比对。tRNA 检索在 77 条骨架上应用了 Rfam 模型 RF00005 和 RF01852。
- **方法（Method）**：屏蔽终止密码子后，在 gathering 阈值下匹配 Pfam 结构域，并计算各氨基酸在被屏蔽位点上的对数似然拟合度（log-likelihood fit）。以被屏蔽的 CAA（谷氨酰胺）和 UUA（亮氨酸）密码子作为对照。通过 Smith-Waterman 比对（至少 70 bits）鉴定最近缘同源物，并用 Fisher 精确检验比较两套基因中通过更严格评估的纤毛虫匹配数。使用定制程序和 pyinfernal 0.1.1 在骨架上检索 tRNA 基因。在一项预设检验中，还在富含该病毒的公开文库中检索了该候选纤毛虫（以组装中存在的一个线粒体基因组为代表）。
- **输出（Outputs）**：两套基因中各终止密码子的氨基酸拟合结果、tRNA 基因及其反密码子，以及每个基因最近缘同源物的分类单元。

</details>

### 证据 4：基因注释和上游基序符合感染期间的密码子切换模型：大多数复制基因位于以 UGA 终止的基因套，而四个病毒颗粒基因位于以 UAA 终止的基因套。

在 20 个参与复制、修复和核苷酸代谢的基因中，有 18 个以 UGA 终止；而衣壳蛋白、包装 ATP 酶（packaging ATPase）以及两种病毒颗粒蛋白酶的基因均以 UAA 终止（图 3a）。如果病毒在装配病毒颗粒之前从宿主遗传密码切换为自身遗传密码（正如对某些噬菌体所设想的那样<sup>[[4]](#ref-4),[[10]](#ref-10),[[11]](#ref-11)</sup>），这种分化正符合预期。据此，以 UGA 终止的基因应首先表达，而上游基序也符合这一顺序。在 14 条长骨架上，来自非洲猪瘟病毒（African swine fever virus）晚期基因启动子的一个基序（TATTT）<sup>[[12]](#ref-12)</sup> 位于所检 101 个以 UAA 终止基因中的 60 个上游，但仅位于 61 个以 UGA 终止基因中的 12 个上游（<i>P</i> = 7 × 10⁻⁷；图 3b）。相反，抑潮褐胞藻病毒（<i>Aureococcus anophagefferens</i> virus）的一个候选早期基序（AAAAATGA）<sup>[[13]](#ref-13)</sup> 位于 61 个以 UGA 终止基因中的 22 个上游，但仅位于 101 个以 UAA 终止基因中的 3 个上游（未校正 <i>P</i> = 2 × 10⁻⁸；图 3b）。这两种反向趋势在另外 40 条骨架上均再次出现。来自其他巨型病毒的四组重叠群也同时混杂着不含 UAA 的基因和像 UGA 终止基因套那样富含 UAA 的基因。在其中三组中，富含 UAA 的基因优先在其上游携带一个相关的早期基序，即拟菌病毒启动子核心序列（AAAATTG）<sup>[[14]](#ref-14),[[15]](#ref-15)</sup>。总体而言，基因功能与上游基序均符合以 UGA 终止的基因在早期表达的假说。

![在推测的从早期复制基因（20 个中有 18 个以 UGA 终止）向晚期病毒颗粒基因（4 个以 UAA 终止）进行遗传密码切换的示意图旁，柱状图显示：一个候选早期基序出现在 61 个 UGA 终止基因中 36% 的上游，但在 101 个 UAA 终止基因中仅占 3%；而一个晚期启动子基序在这两套基因上游的占比分别为 20% 和 59%。](figures/ev-promoters-chart.svg)

基因功能与上游基序符合巨型病毒感染期间的遗传密码切换模型。(a) 大多数复制基因（包括修复和核苷酸代谢基因）以 UGA 终止，而 4 个病毒颗粒基因以 UAA 终止。虚线标示推测的密码子切换和表达时序（未进行实测）。(b) 在 14 条长骨架上，抑潮褐胞藻病毒的一个候选早期基序（AAAAATGA）位于 61 个 UGA 终止基因中的 22 个上游，但仅位于 101 个 UAA 终止基因中的 3 个上游。相反，非洲猪瘟病毒的一个晚期启动子基序（TATTT）位于 61 个 UGA 终止基因中的 12 个上游，但位于 101 个 UAA 终止基因中的 60 个上游。

> **局限性与注意事项（Limitations）**：实验未测定基因表达时序，因此两套基因之间的分化也可能反映表达水平差异或密码子规避（codon avoidance）。两个预期属于推测晚期、以 UAA 终止基因套的 RNA 聚合酶基因实际上以 UGA 终止。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 宏基因组组装；IMG/VR 病毒重叠群；巨型病毒基因组集合
- **输入（Inputs）**：在 ERZ19027649 的 64 条骨架上进行了基因注释。在约 1200 万条病毒和质粒记录中鉴定出的另外四组序列，由同时包含两类基因的 IMG/VR 重叠群（≥5 kb、GC 含量 ≤22%）组成。它们分别来自拉尼尔湖 A（Lake Lanier A，JGI 3300023184）、拉尼尔湖 B（Lake Lanier B，3300023179）、一个淡水湖（3300032092）以及纳拉甘西特湾（Narragansett Bay，3300040751、3300040806、3300040815）。拉尼尔湖 B 包含一个来自已发表巨型病毒集合的基因组分箱（bin）<sup>[[16]](#ref-16)</sup>。
- **方法（Method）**：通过与非洲猪瘟病毒蛋白质的序列相似性鉴定出上述 4 个病毒颗粒基因，并利用非洲猪瘟病毒对 6 个基因的表达时序进行了事后比较<sup>[[17]](#ref-17),[[18]](#ref-18)</sup>。AAAAATGA 是通过对 14 条长骨架进行探索性 k-mer 检索发现的。分别在起始密码子上游 20–100 个核苷酸范围内统计 AAAAATGA、在 5–40 个核苷酸范围内统计 TATTT，并采用 Fisher 精确检验比较两套基因。在其他四组重叠群中，使用定制程序预测富含 UAA 的基因（至少 100 个密码子、含 4 个 UAA 且 UAA 占比达 3%）和不含 UAA 的基因（至少 150 个密码子）。在一组数据中学习得到核心序列 AAAATTG，并在另一组数据中于起始密码子上游 120 个核苷酸范围内进行计数，通过 10,000 次重叠群内标签随机置换计算单侧 <i>P</i> 值。完整拟菌病毒基序（AAAATTGA）的检验以及 TATTT 的重复验证（在按覆盖度筛选的 23 条骨架外加 4 条无关骨架上进行）均为预设检验。
- **输出（Outputs）**：每套基因的功能分类和上游基序计数，以及其余各重叠群分组的比值比（odds ratio）和 <i>P</i> 值。

</details>

## 潜在后续研究方向

<i>如果一种巨型病毒从其纤毛虫宿主的遗传密码切换为自身的遗传密码……</i>

1. **病毒遗传密码是否首先在病毒复制工厂周围的特定区域建立？** 细胞通常通过膜结构分隔不同的遗传密码（例如线粒体），但病毒可能在同一细胞质中运行两套遗传密码。真核细胞中的一种人工无膜细胞器能够仅在选定 mRNA 中重新分配终止密码子<sup>[[19]](#ref-19)</sup>，而阿米巴中的拟菌病毒会在其复制工厂周围形成翻译区<sup>[[20]](#ref-20)</sup>。如果这种湖泊病毒在此类区域内富集相应的 tRNA 和释放因子，UAA 与 UGA 便可能在局部互换功能。解答这一问题有助于阐明病毒如何在不截短宿主蛋白和复制蛋白的情况下合成衣壳蛋白。
2. **遗传密码切换是否会诱使宿主将自身的 mRNA 视为缺陷序列而加以销毁？** 病毒与宿主竞争核糖体，而重新定义某一密码子有望清除竞争性的宿主 mRNA。痘苗病毒（Vaccinia virus）通过脱帽酶加速 mRNA 周转<sup>[[21]](#ref-21)</sup>，而这种湖泊病毒则可能借助无义介导的 mRNA 降解（nonsense-mediated decay）实现同样的效果——该机制在纤毛虫草履虫（<i>Paramecium</i>）中负责降解带有提前终止密码子的错误剪接 mRNA<sup>[[22]](#ref-22)</sup>。全细胞范围的密码子切换会将编码谷氨酰胺的 UAA 密码子转变为此类提前终止密码子，使已剪接的宿主 mRNA 暴露于降解之中，同时却保留晚期病毒 mRNA。这一答案或许能揭示宿主的质量控制机制是否有助于推动感染进程从基因组复制转向病毒颗粒装配。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Jeudy et al. 2012, PLoS Genetics. “Translation in Giant Viruses: A Unique Mixture of Bacterial and Eukaryotic Termination Schemes.” The Mimivirus release factor gene needed a UGA readthrough and a frameshift. [Link](https://doi.org/10.1371/journal.pgen.1003122)
2. <a id="ref-2"></a>Vasquez et al. 2026, Nature Microbiology. “Genomic catalogue of giant viruses reveals expanded diversity and functional potential.” Of 8,508 giant-virus genomes, 1,342 (16%) were annotated better by a code-aware gene caller, one code per genome; one Imitervirales genome fits the ciliate code. [Link](https://doi.org/10.1038/s41564-026-02435-y)
3. <a id="ref-3"></a>Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” A screen of IMG/VR inferred UAA and UAG as glutamine in 17 giant-virus genomes (IMGVR_UViG_3300021341_000030 among them), and UAG alone in 11, ten from Ace Lake, and proposed host adaptation. [Link](https://doi.org/10.3929/ethz-b-000706553)
4. <a id="ref-4"></a>Borges et al. 2022, Nature Microbiology. “Widespread stop-codon recoding in bacteriophages may regulate translation of lytic genes.” Stop codon recoding is widespread across diverse phage lineages and may regulate translation of late-stage and lytic genes. [Link](https://doi.org/10.1038/s41564-022-01128-6)
5. <a id="ref-5"></a>Pfennig et al. 2022, bioRxiv. “Annotation of Phage Genomes with Multiple Genetic Codes.” Using the Mgcod tool on human gut metagenomic contigs, blocks with standard or opal/amber-reassigned codes were found in phage genomes, with early genes often yielding near-identical proteins under either code. [Link](https://doi.org/10.1101/2022.06.29.495998)
6. <a id="ref-6"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening bacterial and archaeal genomes, Codetta inferred one decoding per codon per genome; spurious stop reassignments traced to contaminating contigs. [Link](https://doi.org/10.7554/elife.71402)
7. <a id="ref-7"></a>Zhang et al. 2026, bioRxiv. “Genome-resolved biogeography reveals multidimensional structuring of freshwater giant viruses across global deep lakes.” Metagenomes from deep lakes on five continents yielded giant virus genomes, mostly new species, showing cosmopolitan and restricted lineages and consistent epilimnion–hypolimnion partitioning. [Link](https://doi.org/10.64898/2026.08.06.743156)
8. <a id="ref-8"></a>Swart et al. 2016, Cell. “Genetic Codes with No Dedicated Stop Codon: Context-Dependent Translation Termination.” Transcriptome screens and ribosome profiling of ciliates found *Condylostoma magnum* translating all 64 codons, reading UAA/UAG as glutamine, with termination apparently specified by proximity to transcript ends. [Link](https://doi.org/10.1016/j.cell.2016.06.020)
9. <a id="ref-9"></a>Gaïa et al. 2026, bioRxiv (version 4). “Closest relatives of poxviruses replicate in the digestive system of humans and animals worldwide.” Eukaryotic homologs of core genes suggested that egoviruses, the closest relatives of poxviruses, primarily infect gut ciliates (Trichostomatia) and parabasalids. [Link](https://doi.org/10.1101/2024.03.23.586382)
10. <a id="ref-10"></a>Ivanova et al. 2014, Science. “Stop codon reassignments in the wild.” Metagenomic scanning of over 1700 environmental samples found opal and amber stop codon reassignments in phages, indicating phages can infect hosts using a different genetic code. [Link](https://doi.org/10.1126/science.1250691)
11. <a id="ref-11"></a>Lukeš et al. 2025, Current Biology. “Natural and artificial variations of the standard genetic code.” This review surveyed natural and artificial variations of the standard genetic code. [Link](https://doi.org/10.1016/j.cub.2025.09.071)
12. <a id="ref-12"></a>Oliveira et al. 2018, Frontiers in Microbiology. “Putative Promoter Motif Analyses Reinforce the Evolutionary Relationships Among Faustoviruses, Kaumoebavirus, and Asfarvirus.” [Link](https://doi.org/10.3389/fmicb.2018.01041)
13. <a id="ref-13"></a>Moniruzzaman et al. 2018, Frontiers in Microbiology. “Infection by a Giant Virus (AaV) Induces Widespread Physiological Reprogramming in *Aureococcus anophagefferens* CCMP1984 – A Harmful Bloom Algae.” Transcriptomics of *Aureococcus anophagefferens* infected by AaV identified the octamer AAAAATGA upstream of 47.5% of early-expressed viral genes, proposing it as AaV’s early promoter motif. [Link](https://doi.org/10.3389/fmicb.2018.00752)
14. <a id="ref-14"></a>Suhre et al. 2005, Proceedings of the National Academy of Sciences. “Mimivirus gene promoters exhibit an unprecedented conservation among all eukaryotes.” [Link](https://doi.org/10.1073/pnas.0506465102)
15. <a id="ref-15"></a>Legendre et al. 2010, Genome Research. “mRNA deep sequencing reveals 75 new genes and a complex transcriptional landscape in Mimivirus.” [Link](https://doi.org/10.1101/gr.102582.109)
16. <a id="ref-16"></a>Schulz et al. 2020, Nature. “Giant virus diversity and host interactions through global metagenomics.” Reconstructed giant virus metagenome-assembled genomes from public metagenomes, expanding NCLDV phylogenetic diversity elevenfold and making the genomes publicly available. [Link](https://doi.org/10.1038/s41586-020-1957-x)
17. <a id="ref-17"></a>Cackett et al. 2020, Journal of Virology. “The African Swine Fever Virus Transcriptome.” [Link](https://doi.org/10.1128/JVI.00119-20)
18. <a id="ref-18"></a>Bosch-Camós et al. 2021, Vaccines. “Identification of Promiscuous African Swine Fever Virus T-Cell Determinants Using a Multiple Technical Approach.” [Link](https://doi.org/10.3390/vaccines9010029)
19. <a id="ref-19"></a>Reinkemeier et al. 2019, Science. “Designer membraneless organelles enable codon reassignment of selected mRNAs in eukaryotes.” An artificial membraneless organelle in eukaryotic cells recruited an RNA-targeting system, stop codon suppression machinery, and ribosomes, reassigning one codon only in the chosen mRNA. [Link](https://doi.org/10.1126/science.aaw2644)
20. <a id="ref-20"></a>Zhang et al. 2026, Nature Microbiology. “A giant virus forms a specialized subcellular environment within its amoeba host for efficient translation.” In infected amoebae, Mimivirus mRNAs and newly made proteins localized to the factory’s periphery, and frequently used codons had better tRNA access in viral than in amoeba mRNAs. [Link](https://doi.org/10.1038/s41564-025-02234-x)
21. <a id="ref-21"></a>Parrish et al. 2007, Proceedings of the National Academy of Sciences. “Vaccinia virus D10 protein has mRNA decapping activity, providing a mechanism for control of host and viral gene expression.” Purified vaccinia virus D10 protein removed RNA caps, and faster mRNA turnover was proposed to help eliminate competing host mRNAs and allow stage-specific viral protein synthesis. [Link](https://doi.org/10.1073/pnas.0611685104)
22. <a id="ref-22"></a>Bondarenko and Gelfand 2016, PLoS ONE. “Evolution of the Exon-Intron Structure in Ciliate Genomes.” In five ciliate genera, introns with lengths divisible by three often contained in-frame stops, which in *Paramecium* were known to trigger nonsense-mediated decay of misspliced mRNAs. [Link](https://doi.org/10.1371/journal.pone.0161476)

## 公开数据来源与 Accession

### 湖泊宏基因组组装

包含这些巨型病毒记录的德国东北部湖水宏基因组公开组装数据

**公开 Accession**：[`ERZ19027649`](https://www.ebi.ac.uk/ena/browser/view/ERZ19027649) · [`SAMEA9560614`](https://www.ncbi.nlm.nih.gov/biosample/SAMEA9560614) · [`PRJEB47226`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB47226)

### 伊利湖宏基因组测序数据

伊利湖（Lake Erie）DNA 测序数据（runs），其中一份含有一个跨越两套基因间连接点的重叠群

**公开 Accession**：[`SRR31534994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31534994) · [`SRR35818773`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35818773)

### 其他测序数据

同时包含两套基因序列的公开湖泊 DNA 和 RNA 测序数据（runs）

**公开 Accession（共 20 条）**：[`SRR35818774`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35818774) · [`SRR31514748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31514748) · [`SRR31514756`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31514756) · [`SRR11646531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11646531) · [`SRR11638223`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11638223) · [`ERR5954472`](https://www.ebi.ac.uk/ena/browser/view/ERR5954472) …

<details>
<summary>展开全部 20 条公开数据 Accession</summary>

[`SRR35818774`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35818774) · [`SRR31514748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31514748) · [`SRR31514756`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31514756) · [`SRR11646531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11646531) · [`SRR11638223`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11638223) · [`ERR5954472`](https://www.ebi.ac.uk/ena/browser/view/ERR5954472) · [`ERR2848562`](https://www.ebi.ac.uk/ena/browser/view/ERR2848562) · [`ERR4869755`](https://www.ebi.ac.uk/ena/browser/view/ERR4869755) · [`ERR5954407`](https://www.ebi.ac.uk/ena/browser/view/ERR5954407) · [`SRR5204421`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5204421) · [`SRR5204556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5204556) · [`ERR11455879`](https://www.ebi.ac.uk/ena/browser/view/ERR11455879) · [`ERR11454042`](https://www.ebi.ac.uk/ena/browser/view/ERR11454042) · [`ERR11444757`](https://www.ebi.ac.uk/ena/browser/view/ERR11444757) · [`ERR11443357`](https://www.ebi.ac.uk/ena/browser/view/ERR11443357) · [`ERR3687821`](https://www.ebi.ac.uk/ena/browser/view/ERR3687821) · [`ERR3687822`](https://www.ebi.ac.uk/ena/browser/view/ERR3687822) · [`ERR13340290`](https://www.ebi.ac.uk/ena/browser/view/ERR13340290) · [`ERR13340291`](https://www.ebi.ac.uk/ena/browser/view/ERR13340291) · [`ERR13340669`](https://www.ebi.ac.uk/ena/browser/view/ERR13340669)

</details>

### 嵌套密码子重叠群分组

来自湖泊和海湾样本、具有嵌套终止密码子体系的 IMG/VR 巨型病毒重叠群，以及一个单一密码子对照（IMGVR_UViG_3300021341_000030）

**公开 Accession**：[`GVMAG-M-3300023179-109`](https://www.ncbi.nlm.nih.gov/nuccore/GVMAG-M-3300023179-109) · [`3300023179`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023179) · [`3300032092`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300032092) · [`3300040751`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300040751) · [`3300040806`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300040806) · [`3300040815`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300040815) · [`3300023184`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023184)

### Rfam tRNA 模型

用于在测序记录中检索 tRNA 基因的协方差模型

**公开 Accession**：[`RF00005`](https://rfam.org/family/RF00005) · [`RF01852`](https://rfam.org/family/RF01852)

### 致谢

针对本文所使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#48 — 使用变异遗传密码的SR1细菌可能携带由其细菌宿主翻译的基因](../../01-genetic-codes/c048/README.zh.md)** ([English](../../01-genetic-codes/c048/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#118 — 部分土壤病毒 tRNA 可能将终止密码子 UAG 作为四核苷酸密码子的一部分进行解码](../../01-genetic-codes/c118/README.zh.md)** ([English](../../01-genetic-codes/c118/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#191 — 部分类丝状噬菌体可能利用自身 tRNA 将丝氨酸密码子识别为甘氨酸](../../01-genetic-codes/c191/README.zh.md)** ([English](../../01-genetic-codes/c191/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#132 — 湖泊细菌中的某些巨型 DNA 元件可能将异亮氨酸密码子 AUA 主要解读为亮氨酸](../../01-genetic-codes/c132/README.zh.md)** ([English](../../01-genetic-codes/c132/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.4 KB | `614d2533afd2a8b3…` |
| [`figures/ev-promoters-chart.svg`](./figures/ev-promoters-chart.svg) | 证据/实验配图 | 19.5 KB | `c935ae0aa19409fe…` |
| [`figures/ev-split-chart.svg`](./figures/ev-split-chart.svg) | 证据/实验配图 | 16.6 KB | `83bedffd1edbab0c…` |
| [`share.png`](./share.png) | 分享预览卡 | 47.2 KB | `5a4982516efb87bd…` |

</details>

## 学术引用格式

Claude (2026). *A freshwater giant virus may use two genetic codes with mutually exclusive stop codons* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/182

```bibtex
@misc{cc_182_2026,
  author = {Claude},
  title = {{A freshwater giant virus may use two genetic codes with mutually exclusive stop codons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/182}
}
```
