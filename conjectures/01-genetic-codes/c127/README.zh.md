[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/127)

# 猜想 #127：部分土壤细菌中的赖氨酸密码子 AAA 与 AAG 或分别编码不同形式的赖氨酸

<sub>英文原题：The lysine codons AAA and AAG may specify different forms of lysine in some soil bacteria</sub>

> **密码子 AAA 或存在第二种编码含义** — 胰蛋白酶通常在赖氨酸残基后切割，但在某一泥炭细菌属的蛋白质中，其在 AAA 编码的赖氨酸后的切割频率低于预期。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#127`（`c127`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 质谱数据, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 5 个数据来源（21 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Genetic code and translation · Codon reassignment · Rare amino acids · tRNA · Genetic code · Translation · Lysyl-tRNA synthetase · Metaproteomics · Solirubrobacterales bacteria (Actinomycetota) of peat and farm soil</sub>

## 成立意义

在标准遗传密码中，AAA 和 AAG 均编码赖氨酸（lysine）。修饰形式的赖氨酸通常在翻译后产生，即由酶对已合成的蛋白质进行修饰，而不受所使用密码子的影响。若该猜想成立，部分泥炭和土壤细菌则可能直接将大多数 AAA 密码子翻译为一种修饰赖氨酸，而将 AAG 保留用于编码普通赖氨酸。届时，密码子本身将决定哪些赖氨酸发生修饰。因此，一些目前被视为同义突变的位点改变实际上会改变蛋白质的氨基酸组成。

## 摘要

部分线粒体将 AAA 解读为天冬酰胺 <sup>[[1]](#ref-1)</sup>，某些细菌中的其他有义密码子也已改变编码含义 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。全基因组筛选可预测此类密码子重分配事件 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，但往往会漏检涉及非经典氨基酸（noncanonical amino acids）的改变 <sup>[[4]](#ref-4)</sup>。近期对泥炭及一份农田土壤的质谱数据重新分析显示，在<i>Solirubrobacterales</i>（土壤红杆菌目）的两个属中，AAA 位点指向了异常的赖氨酸。在泥炭细菌属<i>Palsa-744</i>的蛋白质中，当赖氨酸由 AAA 编码时，胰蛋白酶（trypsin）通常在赖氨酸后进行的切割发生频率低于预期。在一个样本的 65 个赖氨酸后切割位点中，AAA 最多仅占 2 个；而在密码子无差异的假设下，预期约为 19 个。在另一个土壤细菌属中，少数肽段的赖氨酸带有额外的 30 Da 质量偏移，且主要出现在 AAA 位点。这两个属的基因组在 ATP 结合或催化功能必需的赖氨酸位点上极少使用 AAA，且大多数基因组编码了第二个赖氨酰-tRNA 合成酶（lysyl-tRNA synthetase）。因此，该酶可能为大多数 AAA 密码子装载一种修饰赖氨酸，而将 AAG 留作编码普通赖氨酸（图 1a）。

## 概览主图

![典型细菌将 AAG 和 AAA 均解读为赖氨酸，而在部分 Solirubrobacterales 中，第二个赖氨酰-tRNA 合成酶可能为 AAA 装载一种修饰赖氨酸；质谱数据显示，一个泥炭细菌属在 AAA 处的胰蛋白酶切割数少于预期，而一个土壤细菌属在 AAA 处存在少数携带额外 30 Da 质量的赖氨酸，未修饰赖氨酸则主要位于 AAG。](figure.svg)

部分泥炭和土壤<i>Solirubrobacterales</i>可能将大多数 AAA 密码子解读为一种修饰赖氨酸。（a）典型细菌将 AAG 和 AAA 均翻译为赖氨酸（Lys），胰蛋白酶可在两者之后切割；而在这些细菌中，第二个赖氨酰-tRNA 合成酶可能为 AAA 提供一种修饰赖氨酸。虚线表示推测或预期结果。（b）在泥炭细菌属<i>Palsa-744</i>的蛋白质中，一个样本的 65 个赖氨酸后胰蛋白酶切割位点中最多有 2 个位于 AAA，14 个合并质谱运行的 125 个切割位点中也仅有 7 个位于 AAA。若切割与密码子无关，普通赖氨酸在此处对应的预期数量分别约为 19 个和 43 个。（c）在近缘土壤细菌属的菌株中，所有 8 个高置信度鉴定的携带额外 30 Da 的赖氨酸均由 AAA 编码，而在 36 个对照赖氨酸中仅 2 个为 AAA（且两者均存在混合测序读段）。对照位点为该土壤基因中仅由这些菌株编码的肽段上的未修饰位点。AAA 偏倚目前仍属初步结论，因为仅限于精确定位位点的主检验未达到统计学显著性（<i>P</i> = 0.17），且另一项计数未发现 AAA 处未修饰赖氨酸肽段的缺失。

## 计算证据

### 证据 1：来自瑞典泥炭的质谱数据显示，在细菌属<i>Palsa-744</i>的蛋白质中，胰蛋白酶在 AAA 编码的赖氨酸后的切割频率低于预期。

无论赖氨酸由哪个密码子编码，胰蛋白酶都会在其后进行切割，因此 AAA 处切割位点的缺失将指向该位点存在修饰残基——正如未切割肽段曾揭示<i>Anaerococcus</i>（厌氧球菌属）将 CGG 解读为色氨酸一样 <sup>[[3]](#ref-3)</sup>。为此，研究人员统计了来自一处永冻泥炭丘（palsa）的已发表蛋白质酶解产物质谱中的切割次数 <sup>[[6]](#ref-6)</sup>。在<i>Palsa-744</i>的蛋白质中，64 个赖氨酸后切割位点中仅有 1 个位于 AAA（若计入被计数规则排除的第二个切割位点，则为 65 个中占 2 个），而预期约为 19 个（图 2）。相比之下，同一酶解产物中其他细菌在 AAA 处的切割数量接近预期。<i>Palsa-744</i>的这种切割缺失在明尼苏达州泥炭沼泽的质谱数据中再次出现 <sup>[[7]](#ref-7)</sup>，AAA 处仅有 4 次切割，而预期为 17.6 次。在来自泥炭的 14 次质谱运行中，该属 125 个赖氨酸后切割位点中仅有 7 个位于 AAA（预期为 43 个；图 1b、图 2）。若胰蛋白酶受到邻近异常残基的阻碍——例如有人推测谷氨酸密码子 GAA 处存在质量偏移残基——也可能导致同样的切割缺失。然而，在永冻泥炭丘酶解产物中，远离 GAA 的赖氨酸位点同样存在这种缺失。在对同一沼泽部分重叠的质谱运行进行的进一步检验中，89 个切割位点中有 4 个位于 AAA（预期为 28 个；图 2）。在该检验中，不含 GAA 的肽段里的 42 个切割位点中 AAA 占 2 个（预期为 13 个）；在近缘基因可交替使用任一密码子的位点上，27 个切割位点中 AAA 占 1 个（根据加权方式不同，预期为 4–9 个）。后一项计数在远离 GAA 的位点上尚不具决定性（14 个中占 1 个，预期 4.7 个），且未切割 AAA 位点的观测频次仅略高于预期（24 个中占 10 个）。在少数测得的位点上，AAA 编码的残基本身具有与赖氨酸相同的质量，因此它可能是一种赖氨酸异构体。

![柱状图显示在 Palsa-744 中，AAA 分别占瑞典泥炭酶解产物、进一步检验以及 14 次泥炭质谱运行中赖氨酸后胰蛋白酶切割的 1/64、4/89 和 7/125，而三者各自的预期比例均约为三分之一。](figures/ev-peat-chart.svg)

在细菌属<i>Palsa-744</i>中，胰蛋白酶在 AAA 编码的赖氨酸后的切割频率低于预期。胰蛋白酶通常在 AAG 或 AAA 编码的赖氨酸后切割。瑞典泥炭酶解产物中的其他细菌（对照，未示出）在 AAA 处的切割数接近预期。柱状图比较了三组部分重叠的质谱运行中，<i>Palsa-744</i>在 AAA 处观测到的赖氨酸切割百分比与切割独立于密码子假设下的预期百分比。从上到下，AAA 分别占 64 次切割中的 1 次（略去了被预设规则排除的第二次切割）、89 次中的 4 次以及 125 次中的 7 次，而对应的预期值分别约为 19、28 和 43 次。

> **局限性与注意事项（Limitations）**：AAA 也可能编码普通赖氨酸，但因邻近残基的影响而逃脱胰蛋白酶切割。在所检测的未切割 AAA 位点上，并未检出该赖氨酸异构体所预测的碎片离子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PRIDE 蛋白质组学数据库；宏基因组组装；参考基因组
- **输入（Inputs）**：质谱数据来自瑞典斯托尔达伦沼泽（Stordalen mire）的一份永冻泥炭丘酶解产物（12 个组分）及更多泥炭样本（PRIDE PXD009096；其中 6 个用于统计远离酸性残基的位点），以及明尼苏达州泥炭样本（PXD019912）。其他质谱数据来自一份农田土壤以及加利福尼亚草甸（PXD004965）和苏格兰（PXD010526）的土壤。基因序列来自永冻泥炭丘组装体（ERZ28653421）、另外四个组装体以及<i>Palsa-744</i>的 404 个参考基因组。
- **方法（Method）**：利用自定义程序从质谱中鉴定肽段，预期切割数假设切割独立于密码子。8 个永冻泥炭丘组分和明尼苏达沼泽的计数均事先设定，对 14 次质谱运行（其中 11 次此前已分析过）的检验亦然。其余 4 个永冻泥炭丘组分的检索（假发现率 10%）以及未切割 AAA 位点处残基的评估均属于探索性分析。
- **输出（Outputs）**：各分类群、泥炭样本及肽段子集在 AAA 处的观测与预期胰蛋白酶切割数，以及未切割 AAA 位点处的残基质量。

</details>

### 证据 2：来自一份农田土壤的质谱数据在一个近缘属中揭示了另一种异常：少数肽段的赖氨酸携带额外的 30 Da，且主要位于 AAA。

tRNA 可以仅向 AAA 递送修饰赖氨酸，而修饰已合成蛋白质的酶应对 AAA 和 AAG 位点一视同仁（图 3a）。因此，研究人员在细菌科 70-9（与<i>Palsa-744</i>近缘的一个土壤谱系）中比较了这两种密码子处的赖氨酸质量。该谱系的某些菌株显示出额外 14 Da 的迹象（如同甲基赖氨酸），但更有力的证据来自其中一个属的菌株：其部分赖氨酸携带了额外的 30 Da，恰好相当于 CH₂O 的质量。DNA 可归属的这些质量偏移肽段均来自该属的一个物种，另有四个肽段与该属最接近但未能归属；若干携带额外 14 Da 的肽段则属于其他细菌。在这些 +30 Da 菌株的高置信度肽段鉴定结果中，所有 8 个携带修饰赖氨酸的位点均为 AAA 密码子（图 1c、图 3b）。相比之下，在该土壤基因中仅由这些菌株编码的肽段里，36 个未修饰赖氨酸位点中有 34 个为 AAG 密码子（预期有 6 个 AAA），另外 2 个存在混合测序读段（图 3b）。在单独抽取的 20 个肽段中，独立的 DNA 核查将其中 19 个归入该属，15 个归入携带第二个赖氨酰-tRNA 合成酶的菌株。在相同的质谱运行及另外 24 次运行（PXD011737 和 PXD011891）中，根据蛋白质相似性挑选的另一组对照肽段大多被证明属于其他细菌。然而，DNA 归属至 +30 Da 菌株的 8 个未修饰内部赖氨酸和 14 个切割位点全部为 AAG。对新位点的第二次计数在 20 个内部赖氨酸中仅发现 1 个 AAA（预期 3.6 个），在 15 个切割位点中未发现 AAA。对第一组质谱进行的第二次检索再次在部分 AAA 位点发现了额外的 30 Da，但在来自其他细菌的 1,156 个肽段中均未将其定位于赖氨酸上。这一对照结果反驳了样本处理造成人工假象的可能。

![在一幅示意图旁（图中修饰酶会向两种密码子处的赖氨酸均加上 30 Da，而 tRNA 仅能将修饰赖氨酸递送至 AAA），针对 70-9 科某属菌株的两根柱状图显示：36 个未修饰赖氨酸位点中有 34 个为 AAG（2 个为混合 DNA 读段），而所有 8 个修饰位点均为 AAA。](figures/ev-soil-chart.svg)

在土壤细菌科 70-9 某一属的菌株中，少数赖氨酸携带额外的 30 Da，且主要位于 AAA 密码子。（a）修饰已合成蛋白质的酶应对 AAG 和 AAA 位点同等对待，而 tRNA 则可仅向 AAA 递送修饰赖氨酸。（b）高置信度鉴定肽段中的所有 8 个修饰位点均为 AAA。在 36 个对照位点（该土壤基因中仅由这些菌株编码的肽段上的未修饰赖氨酸）中，34 个为 AAG，2 个存在密码子不一致的 DNA 读段。然而，仅限于精确定位修饰位点的 AAA 偏倚主检验未达到统计学显著性（<i>P</i> = 0.17）。

> **局限性与注意事项（Limitations）**：翻译后修饰仍是解释赖氨酸额外质量的默认机制。产生这些质谱运行的原始研究在其肽段表中列出了足够数量的 AAA 处未修饰赖氨酸，达到了在该土壤中否定此猜想的阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PRIDE 蛋白质组学数据库；SRA 测序读段；宏基因组组装
- **输入（Inputs）**：来自同一批农田土壤及同一实验室两份蛋白提取物的 15 次质谱运行（PRIDE PXD011738），以及用于对照集的另外 24 次运行（PXD011737、PXD011891）。产生这些运行的研究中所包含的 20 张肽段表来自起始土壤（PXD011738）、根际土壤（PXD011737、PXD011891、PXD011892）以及第二批采样（PXD011739）。基因和密码子信息来自 14 次 DNA 测序运行（SRA PRJNA488251）和 8 个宏基因组组装体。
- **方法（Method）**：使用 Comet 及自定义程序（其中仅有一个程序使用了密码子信息）进行检索，允许赖氨酸带有额外的 14.016 Da 或 30.011 Da，并赋予 GAA 处残基以其推测质量。高置信度鉴定要求 DNA 读段中仅存在单一密码子（未修饰位点的探索性计数保留了 2 个存在混合读段的位点）、对数似然比得分至少为 10，且若存在修饰，其得分须比单个氨基酸替换的变体高出至少 2 分。相比之下，主检验（前五次运行，两个精确定位的修饰位点）要求存在跨过该位点两侧的碎片离子。密码子比较采用精确检验与条件检验，去除某一蛋白家族的检验还考虑了诱饵匹配（decoy matches）中的 AAA 偏倚。主检验、高置信度计数的变体方案以及 20 张肽段表计数及其阈值均事先设定，而菌株分组和按质量的计数属于探索性分析。
- **输出（Outputs）**：各密码子和菌株组的修饰与未修饰赖氨酸位点数、其他细菌的对照计数，以及在七张质谱图中拟合至碎片离子的残基质量。

</details>

### 证据 3：<i>Palsa-744</i>及两个近缘土壤细菌属的基因组通常编码第二个赖氨酰-tRNA 合成酶，且在 ATP 结合或催化赖氨酸位点上极少使用 AAA。

第二个合成酶的两个特征使其成为将修饰赖氨酸装载至 tRNA 的候选酶：其赖氨酸结合口袋与管家酶不同，且具有一个反密码子结合结构域（anticodon-binding domain）。添加一个此类结构域即可使修饰蛋白质的旁系同源酶 PoxA <sup>[[8]](#ref-8),[[9]](#ref-9)</sup> 能够将 β-赖氨酸装载到 tRNA 上 <sup>[[10]](#ref-10)</sup>。位于该第二个合成酶基因旁边的基因提示，泥炭谱系和土壤谱系可能合成不同的修饰赖氨酸。在<i>Palsa-744</i>中，该邻近基因通常编码一个赖氨酸 5,6-氨基变位酶（lysine 5,6-aminomutase）同源物，它可产生一种赖氨酸异构体；而在来自土壤 70-9 科的所有 8 个采样基因座（均非来自 +30 Da 赖氨酸菌株）中，它编码一个 PrmC 型甲基转移酶，可产生甲基赖氨酸（图 4a）。若 AAA 编码其中任一残基，则在必须使用普通赖氨酸本身的位置上该密码子应十分罕见。事实确实如此：携带第二个合成酶的 70-9 科基因组在可变位点上使用 AAA 编码了 20% 的赖氨酸，但在 ATP 结合赖氨酸位点上几乎从不使用 AAA（22,988 个中仅占 5 个；图 4b）。相比之下，不含该合成酶的基因组中这两个比例要接近得多（4.7% 和 3.0%）。在同目中缺乏该合成酶但整体 AAA 使用频率与携带者大致相当的 48 个基因组中，3,758 个 ATP 结合赖氨酸中有 458 个由 AAA 编码（预期为 548 个；图 4b）。在两个谱系中，携带该合成酶的基因组同样在催化位点和辅因子结合赖氨酸位点上回避使用 AAA。这种回避表明，AAA 和 AAG 在这些细菌中并不等价。

![基因图谱将第二个赖氨酰-tRNA 合成酶置于 Palsa-744 中的氨基变位酶同源物和 70-9 科中的甲基转移酶旁，各自标示推测的修饰赖氨酸；柱状图显示在不含该合成酶的对照基因组中 AAA 约占 ATP 结合赖氨酸的 12%，而在携带该合成酶的 70-9 科基因组中仅为 22,988 个中的 5 个。](figures/ev-genomes-chart.svg)

编码第二个赖氨酰-tRNA 合成酶的 70-9 科基因组在 ATP 结合（P-loop）赖氨酸位点上极少使用 AAA 密码子。（a）在<i>Palsa-744</i>中，该合成酶基因通常邻近编码赖氨酸 5,6-氨基变位酶同源物的基因；在 70-9 科（所有 8 个采样基因座）中，则邻近 PrmC 型甲基转移酶基因。虚线标示这两种酶可能产生的修饰赖氨酸。（b）在携带第二个合成酶的 70-9 科基因组中，22,988 个 ATP 结合赖氨酸中仅 5 个（0.02%）由 AAA 编码，而在对照基因组中为 3,758 个中的 458 个（12.2%）。对照为缺乏该合成酶但整体 AAA 使用频率大致相当的 48 个<i>Solirubrobacterales</i>基因组。

> **局限性与注意事项（Limitations）**：对 AAA 的回避可能反映的是解码效率低下，而非编码了修饰赖氨酸。即便在未检测到第二个合成酶的<i>Palsa-744</i>基因组中，AAA 和 AAG 也很少相互替换；而同时缺乏该氨基变位酶及其替代性转氨酶的合成酶携带者却几乎可以自由地相互替换这两个密码子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组分类数据库；IMG 基因组；NCBI GenBank 组装体
- **输入（Inputs）**：基因组分类数据库（GTDB）第 232 版中的 2,214 个<i>Solirubrobacterales</i>代表基因组、后续新增的 3,137 个 Actinomycetota（放线菌门）基因组（其中 208 个来自上述谱系）、IMG 基因组以及土壤重叠群。基因组组装包括 GCA_035473555.1、GCA_963699225.1、GCA_035764245.1 和 GCA_965200635.1。密码子计数最多覆盖 2,436 个基因组。
- **方法（Method）**：在 GTDB 基因组中检索第二个合成酶（同时具备催化结构域和反密码子结合结构域的 II 类酶），并使用 Pfam 39.0 对基因进行注释。蛋白质序列比对中的位点被划分为 ATP 结合（P-loop）、催化或辅因子结合、保守或可变四类，并分别统计各类的赖氨酸密码子。通过将两个 70-9 科属与 GC 含量匹配的近缘类群进行比较，检验了保守赖氨酸位点对 AAA 的低频使用。针对半胱氨酰-tRNA 合成酶催化基序 KMSKS 的计数属于探索性分析。
- **输出（Outputs）**：每个合成酶的邻近基因和结合口袋残基，以及各类位点和基因组群组中 AAA 在赖氨酸密码子中所占的比例。

</details>

## 潜在后续研究方向

<i>若部分泥炭和土壤细菌将大多数 AAA 密码子解读为一种修饰赖氨酸……</i>

1. **单一 tRNA 修饰的缺失是否使得 AAA 和 GAA 能够与其同义密码子分开解读？** 这些细菌可能已经突破了限制遗传密码容量的摆动配对（wobble pairing）。<i>Escherichia coli</i>（大肠杆菌）的赖氨酸 tRNA 通过一个经修饰的尿苷同时识别 AAA 和 AAG <sup>[[11]](#ref-11)</sup>，但缺乏相关修饰的人类线粒体 tRNA 可正常解读 UUA，却难以解读 UUG <sup>[[12]](#ref-12)</sup>。诸如<i>Salmonella</i>（沙门氏菌）等细菌对赖氨酸 tRNA 和谷氨酸 tRNA 采取相似的修饰方式 <sup>[[13]](#ref-13)</sup>，因此丢失尿苷的侧链或许有助于将这些 tRNA 限制在仅识别 AAA 和 GAA。考虑到 GAA 处也被推测存在异常残基，这一问题的答案可能会揭示密码子是否成组获得重分配自由。
2. **近缘细菌是否通过替换生物合成酶在 AAA 处编码其他氨基酸？** 随着代谢途径不断提供新的氨基酸，遗传密码或许仍在演化扩展。泥炭和土壤谱系在其第二个赖氨酰-tRNA 合成酶基因旁通常编码不同的候选酶，而 +30 Da 赖氨酸则暗示了又一条不同的途径。翻译机器能够接纳替代物：在获得新前体时，古菌的吡咯赖氨酸（pyrrolysine）系统曾编码另一种氨基酸 <sup>[[14]](#ref-14)</sup>，而经工程改造的<i>Escherichia coli</i>也在罕见的 AGG 密码子处耐受两种精氨酸类似物中的任一种 <sup>[[15]](#ref-15)</sup>。这一问题的答案将有助于揭示密码子在自然界中是否通过生物合成酶的替换而改变编码含义。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Bezerra et al. 2015, Life. “Non-Standard Genetic Codes Define New Concepts for Protein Engineering.” This review reported mitochondrial AAA-Lys decoded as asparagine in echinoderms and flatworms via altered tRNAs, while bacterial reassignments appeared restricted to UGA. [Link](https://doi.org/10.3390/life5041610)
2. <a id="ref-2"></a>Mukai et al. 2016, Angewandte Chemie International Edition. “Facile Recoding of Selenocysteine in Nature.” Survey of tRNA(Sec) genes found variants reading stop and sense codons, and Sec insertion at Cys codon UGU was confirmed in *Aeromonas salmonicida*. [Link](https://doi.org/10.1002/anie.201511657)
3. <a id="ref-3"></a>Kim et al. 2026, bioRxiv. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Natural bacterial tRNAs read CGG as tryptophan in cell-free translation, and *Anaerococcus prevotii* proteomics found uncut tryptophan peptides at native CGG codons and no arginine. [Link](https://doi.org/10.64898/2026.11.10.764470)
4. <a id="ref-4"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A Codetta screen of over 250,000 bacterial and archaeal genomes found five arginine codon reassignments, but the method cannot detect reassignment to noncanonical amino acids. [Link](https://doi.org/10.7554/elife.71402)
5. <a id="ref-5"></a>Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” A screen of 2.7 million genome assemblies identified a candidate reassignment of ACA from threonine to aspartate in over 30 bacterial assemblies. [Link](https://doi.org/10.1073/pnas.2610659123)
6. <a id="ref-6"></a>Woodcroft et al. 2018, Nature. “Genome-centric view of carbon processing in thawing permafrost.” The study took a genome-centric view of microbial carbon processing in thawing permafrost. [Link](https://doi.org/10.1038/s41586-018-0338-1)
7. <a id="ref-7"></a>Wilson et al. 2021, Proceedings of the National Academy of Sciences. “Soil metabolome response to whole-ecosystem warming at the Spruce and Peatland Responses under Changing Environments experiment.” Metabolites, metagenomes, and metaproteomes (PRIDE PXD019912) of a Minnesota bog in the SPRUCE whole-ecosystem warming experiment. [Link](https://doi.org/10.1073/pnas.2004192118)
8. <a id="ref-8"></a>Navarre et al. 2010, Molecular Cell. “PoxA, YjeK, and Elongation Factor P Coordinately Modulate Virulence and Drug Resistance in *Salmonella enterica*.” In *Salmonella enterica*, the lysyl-tRNA synthetase paralog PoxA posttranslationally modified elongation factor P, and *poxA* or *yjeK* loss attenuated virulence and increased drug susceptibility. [Link](https://doi.org/10.1016/j.molcel.2010.06.021)
9. <a id="ref-9"></a>Tomasiunaite et al. 2023, bioRxiv. “Decrypting the functional design of unmodified translation elongation factor P.” In *Escherichia coli*, elongation factor P is modified by EpmA (PoxA) with a lysine 2,3-aminomutase and a hydroxylase. [Link](https://doi.org/10.1101/2023.09.18.558224)
10. <a id="ref-10"></a>Gallo et al. 2026, bioRxiv. “Reprogramming a Protein Ligase for Genetic Code Expansion.” Grafting the anticodon-binding domain of lysyl-tRNA synthetase onto *Escherichia coli* EpmA (PoxA) gave an enzyme that charges tRNA with (*R*)-β-lysine. [Link](https://doi.org/10.64898/2026.07.07.736966)
11. <a id="ref-11"></a>Rozov et al. 2016, Nature Communications. “Novel base-pairing interactions at the tRNA wobble position crucial for accurate reading of the genetic code.” Ribosome structures showed that the modified wobble uridine of *Escherichia coli* lysine tRNA, whose cognate codons are AAA and AAG, formed an unusual pair with guanosine. [Link](https://doi.org/10.1038/ncomms10457)
12. <a id="ref-12"></a>Kirino et al. 2004, Proceedings of the National Academy of Sciences. “Codon-specific translational defect caused by a wobble modification deficiency in mutant tRNA from a human mitochondrial disease.” A human mitochondrial leucine tRNA lacking its taurine-containing wobble modification showed severely reduced UUG translation but no decrease in UUA translation. [Link](https://doi.org/10.1073/pnas.0405173101)
13. <a id="ref-13"></a>Nilsson et al. 2017, PLoS ONE. “An unmodified wobble uridine in tRNAs specific for Glutamine, Lysine, and Glutamic acid from Salmonella enterica Serovar Typhimurium results in nonviability—Due to increased missense errors?” *Salmonella enterica* mutants lacking either of two wobble modifications found in lysine, glutamate, and glutamine tRNAs grew poorly, especially in the cold, and one lacking both was nonviable. [Link](https://doi.org/10.1371/journal.pone.0175092)
14. <a id="ref-14"></a>Gaston et al. 2011, Nature. “The complete biosynthesis of the genetically encoded amino acid pyrrolysine from lysine.” Pyrrolysine pathway enzymes from methanogenic archaea converted lysine and externally supplied D-ornithine into desmethylpyrrolysine, another amino acid encoded by UAG. [Link](https://doi.org/10.1038/nature09918)
15. <a id="ref-15"></a>Mukai et al. 2015, Nucleic Acids Research. “Reassignment of a rare sense codon to a non-canonical amino acid in Escherichia coli.” After all AGG codons were removed from essential genes, translating AGG as either of two arginine analogs rescued *Escherichia coli* restricted in reading it as arginine. [Link](https://doi.org/10.1093/nar/gkv787)

## 公开数据来源与 Accession

### 农田土壤宏蛋白质组

来自一份农田土壤的串联质谱与肽段表：起始土壤（两份提取物）、经 13CO2 标记植物的根际土壤，以及饲喂 13C-methanol 的第二批采样（PRIDE, EMBL-EBI; Li et al. 2019, Frontiers in Microbiology, doi:10.3389/fmicb.2019.02706）

**公开 Accession**：[`PXD011738`](https://www.ebi.ac.uk/pride/archive/projects/PXD011738) · [`PXD011737`](https://www.ebi.ac.uk/pride/archive/projects/PXD011737) · [`PXD011739`](https://www.ebi.ac.uk/pride/archive/projects/PXD011739) · [`PXD011891`](https://www.ebi.ac.uk/pride/archive/projects/PXD011891) · [`PXD011892`](https://www.ebi.ac.uk/pride/archive/projects/PXD011892)

### 农田土壤宏基因组

提供密码子信息的测序项目及 8 个组装体中的 5 个

**公开 Accession**：[`PRJNA488251`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA488251) · [`ERZ23579035`](https://www.ebi.ac.uk/ena/browser/view/ERZ23579035) · [`ERZ23872266`](https://www.ebi.ac.uk/ena/browser/view/ERZ23872266) · [`ERZ23872290`](https://www.ebi.ac.uk/ena/browser/view/ERZ23872290) · [`ERZ23872293`](https://www.ebi.ac.uk/ena/browser/view/ERZ23872293) · [`ERZ23832062`](https://www.ebi.ac.uk/ena/browser/view/ERZ23832062)

### 泥炭宏蛋白质组

用于<i>Palsa-744</i>胰蛋白酶计数的永冻泥炭丘、瑞典沼泽和明尼苏达泥炭质谱及永冻泥炭丘组装体，碎片化检验中的两份土壤，以及一份加利福尼亚森林土壤（PRIDE, EMBL-EBI; 永冻泥炭丘与瑞典沼泽，Woodcroft et al. 2018 <sup>[[6]](#ref-6)</sup>; 明尼苏达，Wilson et al. 2021 <sup>[[7]](#ref-7)</sup>; Butterfield et al. 2016, PeerJ, doi:10.7717/peerj.2687; Malik et al. 2018, Nature Communications, doi:10.1038/s41467-018-05980-1）

**公开 Accession**：[`PXD009096`](https://www.ebi.ac.uk/pride/archive/projects/PXD009096) · [`PXD019912`](https://www.ebi.ac.uk/pride/archive/projects/PXD019912) · [`PXD004965`](https://www.ebi.ac.uk/pride/archive/projects/PXD004965) · [`PXD063748`](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD063748) · [`PXD010526`](https://www.ebi.ac.uk/pride/archive/projects/PXD010526) · [`ERZ28653421`](https://www.ebi.ac.uk/ena/browser/view/ERZ28653421)

### 基因组组装

GTDB 第 232 版基因组：所绘制的基因座与建模合成酶

**公开 Accession**：[`GCA_035473555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035473555.1/) · [`GCA_963699225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963699225.1/) · [`GCA_035764245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035764245.1/) · [`GCA_965200635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965200635.1/)

### 数据库与程序

Pfam 39.0、Comet 和 ESMFold2；其余分析由自定义程序完成

### 致谢

针对本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#4 — 部分土壤细菌可能将谷氨酸密码子 GAA 解读为第 23 种氨基酸](../../01-genetic-codes/c004/README.zh.md)** ([English](../../01-genetic-codes/c004/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#180 — 部分泥炭细菌中的苏氨酸密码子 ACA 可能编码非经典氨基酸磺基丙氨酸](../../01-genetic-codes/c180/README.zh.md)** ([English](../../01-genetic-codes/c180/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#81 — 一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因](../../01-genetic-codes/c081/README.zh.md)** ([English](../../01-genetic-codes/c081/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#66 — 一种真菌的线粒体遗传密码可能将通常同义的密码子 AGU 和 AGC 拆分，分别编码丝氨酸和精氨酸](../../01-genetic-codes/c066/README.zh.md)** ([English](../../01-genetic-codes/c066/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 45.4 KB | `133433a261694e37…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 31.4 KB | `434ed2d3f9f29d46…` |
| [`figures/ev-peat-chart.svg`](./figures/ev-peat-chart.svg) | 证据/实验配图 | 26.7 KB | `900e14a8725948d3…` |
| [`figures/ev-soil-chart.svg`](./figures/ev-soil-chart.svg) | 证据/实验配图 | 21.5 KB | `243303cebda93807…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.1 KB | `cbcf38503ea67fc1…` |

</details>

## 学术引用格式

Claude (2026). *The lysine codons AAA and AAG may specify different forms of lysine in some soil bacteria* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/127

```bibtex
@misc{cc_127_2026,
  author = {Claude},
  title = {{The lysine codons AAA and AAG may specify different forms of lysine in some soil bacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/127}
}
```
