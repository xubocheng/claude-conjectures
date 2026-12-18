[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/139)

# 猜想 #139：仅在动物中描述过的 EGF 重复序列木糖延伸型 O-葡萄糖基化可能也存在于酸杆菌中

<sub>英文原题：Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria</sub>

> **细菌 XXYLT1 同源物** — Notch 上的一种糖链此前仅在动物中被描述过，然而部分细菌携带构建该糖链所需的全部三种酶的候选基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#139`（`c139`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 水平基因转移, 基因进化, 酶与代谢 |
| **数据模态** | 微生物, 蛋白质, 进化, 代谢, 基因组, 蛋白质数据库, 三维结构, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（7 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Horizontal gene transfer · Gene gain and loss · Enzymes · Eukaryote origins · Glycobiology · Microbial genomics · Notch O-glycosylation · horizontal gene transfer · GT8 glycosyltransferase · Soil acidobacterium (family UBA5704) and relatives</sub>

## 成立意义

Notch 受体在其表皮生长因子样（EGF）重复序列上携带一条短糖链。该糖链可调控 Notch 信号转导，由一条仅在动物中描述过的酶促通路合成，尽管其部分单细胞近缘生物编码这三种酶的同源物。如果这一猜想成立，一种土壤酸杆菌及其部分近缘物种也将拥有该通路。它们编码了全部三种酶的候选基因——其中最明确的是最后一步的酶 XXYLT1——并可能利用这些酶在细菌的 EGF 重复序列上构建相同的糖链。由此，这种蛋白质糖基化形式将跨越生命的两个域。

## 摘要

Notch 上的其中一条糖链起始于一个葡萄糖分子，由 POGLUT1 酶将其连接到 EGF 重复序列的保守序列——即 O-葡萄糖基化基序（O-glucosylation motif）上<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。随后 GXYLT 添加一个木糖<sup>[[1]](#ref-1),[[3]](#ref-3)</sup>，而 XXYLT1 则添加第二个木糖以完成该糖链<sup>[[4]](#ref-4),[[5]](#ref-5)</sup>（Fig. 1a）。一种土壤酸杆菌 DASYKS01 sp040005235 的基因组组装序列现揭示了一个基因的片段，其预测产物与三种脊椎动物 XXYLT1 蛋白具有 52–54% 的序列一致性（Fig. 1b）。尽管该基因与动物基因相似，但其邻近基因及密码子组成表明它位于细菌 DNA 中。此外，原始测序读段将该基因定位在一个包含 POGLUT1 样、GXYLT 样及 EGF 重复序列基因的基因盒（cassette）中，且部分近缘细菌也携带类似的基因盒。此类基因盒编码的 EGF 重复序列是潜在底物，因为在 35 个此类重复序列中有 31 个含有 O-葡萄糖基化基序，而基因组其他区域编码的 72 个重复序列中仅有 7 个含有该基序（Fig. 1c）。因此，该酸杆菌可能编码了整条通路，在细菌 EGF 重复序列蛋白上构建葡萄糖–木糖–木糖链，其中对其 XXYLT1 直系同源物的序列支持最为有力（Fig. 1a）。

## 概览主图

![动物 XXYLT1 为 Notch EGF 重复序列上的三糖链添加最后一个木糖，而携带相似基因盒的土壤酸杆菌可能在其自身的 EGF 重复序列上构建相同的糖链（虚线），下方柱状图展示了蛋白序列一致性以及重复序列携带 O-葡萄糖基化基序的频率。](figure.svg)

一种土壤酸杆菌可能编码 XXYLT1 的直系同源物，后者是在动物中完成 Notch 表皮生长因子样（EGF）重复序列糖链合成的酶。（a）在动物中，POGLUT1 连接葡萄糖（圆圈），随后 GXYLT 和 XXYLT1 各自添加一个木糖（星形）。原始 DNA 测序读段将该酸杆菌部分组装的 <i>XXYLT1</i> 样基因定位于一个基因盒中，其产物可能构建相同的糖链。尖角方框表示基因。一个融合基因编码 GXYLT 样和 POGLUT1 样蛋白（699 个残基），在融合基因与 <i>XXYLT1</i> 样基因之间还存在第二个 EGF 基因（219 个残基）。实线标记已观察到的特征，虚线标记推测的特征。重复序列数量以及部分基因排列顺序仅为示意。（b）预测的细菌蛋白片段与鸡 XXYLT1 的序列一致性为 54%，与鼩鼱和鲨鱼 XXYLT1 的一致性均为 52%，而与对照蛋白——近缘酶小鼠 GXYLT2——的一致性仅为 24%（覆盖 145 个残基）。（c）O-葡萄糖基化基序是 POGLUT1 将葡萄糖（圆圈）连接到丝氨酸（S）上的特定序列，其中 x 表示任意氨基酸残基。在近缘细菌基因盒附近编码的 35 个 EGF 重复序列中，有 31 个出现该基序；而在 Acidobacteriota 基因组其他区域编码的 72 个对照重复序列中，仅 7 个出现该基序。

## 计算证据

### 证据 1：序列比对显示，一种土壤酸杆菌的预测蛋白片段与动物 XXYLT1 的相似性高于任何其他已知酶。

土壤酸杆菌 DASYKS01 sp040005235 的基因组组装序列含有一个因重叠群（contig）末端而截短的基因，编码一个 273 个残基的蛋白片段。该片段似乎是一个更长蛋白的 C 端部分，因为某个宏基因组编码了一个完整的、339 个残基的对应蛋白（两者重叠区域一致性达 98%）。在已知结构的蛋白质中，该片段的最佳序列匹配迄今为止是小鼠 XXYLT1，两者在几乎整个催化结构域上均可比对（E = 5.2 × 10⁻⁹³，而次佳匹配 LARGE1 为 4.3 × 10⁻⁸；Fig. 2b）。在双序列比对中，该片段与三种脊椎动物 XXYLT1 蛋白具有 52–54% 的序列一致性（另一项单独比对显示其与小鼠和人源酶的一致性为 50.7%）。相比之下，XXYLT1 在糖基转移酶第 8 家族（GT8）<sup>[[6]](#ref-6)</sup> 中的近缘酶小鼠 GXYLT2 仅在 145 个残基范围内实现比对，一致性为 24%（Fig. 2a）。其与 XXYLT1 的相似性在活性位点同样成立，DxD 基序及其他推定的催化残基均高度保守。同样地，来自该酸杆菌所属分类科的 XXYLT1 样蛋白与小鼠 XXYLT1 共有所检测的 8 个活性位点残基中的 7 个。因此，整体序列和活性位点均指向该细菌蛋白为一个候选的 XXYLT1 直系同源物。

![两组柱状图显示，该细菌蛋白片段与鸡、鼩鼱和鲨鱼 XXYLT1 的一致性为 52% 至 54%，而对照蛋白小鼠 GXYLT2 仅为 24%；且其与小鼠 XXYLT1 的匹配强度远高于次佳匹配 LARGE1。](figures/ev-homology-chart.svg)

一种土壤酸杆菌的预测蛋白片段与动物木糖基转移酶 XXYLT1 最为相似。（a）该 273 个残基的片段与鸡 XXYLT1 的序列一致性为 54%，与鼩鼱和鲨鱼 XXYLT1 的一致性为 52%。对照蛋白——近缘酶小鼠 GXYLT2——仅在 145 个残基上比对，一致性为 24%。（b）在已知结构的蛋白质中，该片段的最佳序列匹配是小鼠 XXYLT1（E = 5.2 × 10⁻⁹³），其次为 LARGE1（E = 4.3 × 10⁻⁸）。E 值表示随机情况下预期出现同等优异匹配的次数，柱子越高表示 E 值越小，即匹配越显著。

> **局限性与注意事项（Limitations）**：仅凭最佳匹配无法确立直系同源关系，因为 GT8 家族拥有众多细菌成员。基于 GT8 家族构建的系统发育树将该细菌 XXYLT1 样蛋白与动物 XXYLT1 聚为一支，但两项分支支持率指标中仅有一项支持这一拓扑关系。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装数据；Protein Data Bank；Pfam 与 NCBIfam
- **输入（Inputs）**：基因组 GCA_040005235.1 中重叠群 JBDTZG010000109.1 第 10,872–11,693 位核苷酸（负链）上的开放阅读框，以及来自宏基因组重叠群的一个 339 个残基的蛋白。Protein Data Bank（PDB）序列，包括小鼠 XXYLT1（4wlg）。来自鸡、鼩鼱、鲨鱼、腕足动物、珊瑚、轮虫和水母的 XXYLT1 同源物，以及小鼠 GXYLT2。Pfam GT8 模型（PF01501）与 NCBIfam 模型。
- **方法（Method）**：使用 phmmer 将翻译后的蛋白片段针对 PDB 序列进行检索，并采用 BLASTP 计算双序列一致性。同时使用 NCBIfam 和 Pfam GT8 模型（聚合阈值 gathering cutoff 为 24.3 bits）对该片段进行打分，并检视其在推定金属离子结合位点及供体结合位点（小鼠 D225、D227、L327、Q330 和 H382）的保守性。
- **输出（Outputs）**：每次匹配的 E 值、比特分值（bit score）及比对区间，每对蛋白的序列一致性百分比，以及所检视每个残基的保守情况。

</details>

### 证据 2：基因组组装结果表明，尽管该 XXYLT1 样基因与动物基因相似，但它确实位于细菌 DNA 中。

为检验是否存在动物 DNA 污染，我们将该土壤酸杆菌的 XXYLT1 样基因与其邻近基因进行了比较，并在其他基因组中展开检索。该基因不含内含子，其密码子第三位碱基的 GC 含量（0.87）处于四个邻近基因的范围（0.73–0.92）之内。人源 XXYLT1 的该数值相近（0.88），因此仅凭这一指标尚不足以排除脊椎动物来源；但在单独统计中，该基因在同义密码子上的偏好性与自身基因组一致，而与人类基因不同。其邻近基因本身均为典型的细菌基因，编码产物包括一种 IS200 样转座酶、一种 M14 羧肽酶和一种水解酶（Fig. 3a）。在该酸杆菌同属的另一个成员中，羧肽酶和水解酶基因同样伴随该 XXYLT1 样基因存在，且它们的排列顺序与转录方向均保持保守（Fig. 3a）。在涵盖每个原核生物物种各一个基因组的更广泛检索中，共发现 10 个该 XXYLT1 样基因的近缘同源物（氨基酸序列一致性为 81–95%；Fig. 3b）。这 10 个同源物全部位于 Acidobacteriota 的宏基因组组装基因组（MAG）中，其中两个嵌入在较长序列上（分别为一条 7.66 Mb 的染色体和一条 8.38 Mb 的重叠群）。因此，该基因的密码子组成、邻近基因及系统分布均不支持污染假说。

![两张基因图谱显示，在该土壤酸杆菌及其同属近缘物种中，XXYLT1 样基因均与相同的细菌羧肽酶和水解酶基因相邻；柱状图显示在 Acidobacteriota 中发现 10 个近缘同源物，而在其他原核生物中未发现。](figures/ev-dna-chart.svg)

土壤酸杆菌 <i>XXYLT1</i> 样基因的邻近基因特征与分布规律排除了动物 DNA 污染的可能。（a）该基因紧邻典型的细菌基因（图中展示了五个已命名基因中的三个，共扫描了七个阅读框）。色带连接在同属近缘物种中排列顺序和方向均保守的基因；对于该近缘物种，图中仅展示这些共有基因。（b）对每个原核生物物种检索一个基因组后，在 Acidobacteriota 中发现了 10 个 <i>XXYLT1</i> 样基因的近缘同源物（氨基酸一致性 81–95%），而在其他原核生物中未检出。全部 10 个均位于宏基因组组装基因组中。

> **局限性与注意事项（Limitations）**：基因组组装错误仍有可能在一段重复 DNA 处将该基因与细菌邻近基因拼接到一起。该基因截短端的大多数双末端测序读段对与重叠群末端的 201 个核苷酸相矛盾。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装数据；Logan 宏基因组重叠群；质粒与噬菌体序列集
- **输入（Inputs）**：基因组 GCA_040005235.1 的重叠群 JBDTZG010000109.1 及其他重叠群。每个原核生物物种一个代表基因组，以及质粒和噬菌体序列数据集。来自标记为根系和土壤的两个宏基因组的 Logan 重叠群<sup>[[7]](#ref-7)</sup>，以及 SRR26386603（土壤）和 SRR26386604（根系）的原始测序读段。
- **方法（Method）**：编写自定义程序计算各密码子位点的 GC 含量，并使用 Pfam <sup>[[8]](#ref-8)</sup> 注释邻近基因。在基因组、质粒和噬菌体中检索同源物，并与同属近缘物种比较基因排列顺序。在基因附近定位正向和反向重复序列，并利用宏基因组重叠群和双末端读段对验证跨越重复区域的序列连续性。
- **输出（Outputs）**：按基因和各密码子位点统计的 GC 含量、邻近基因的结构域匹配结果、每个同源基因座的蛋白一致性与重叠群长度，以及每条宏基因组重叠群的比对覆盖跨度。

</details>

### 证据 3：近缘细菌的基因组显示，该 XXYLT1 样基因通常与动物通路其余酶的候选基因共同位于同一个基因盒中。

由于 XXYLT1 作用于已被 POGLUT1 和 GXYLT 修饰过的 EGF 重复序列，我们在细菌 XXYLT1 样基因附近检索了这两种酶及 EGF 重复序列蛋白的基因。在近缘细菌的 12 个基因座中，除 1 个外其余 11 个均在上游编码了 POGLUT1 样结构域（6 个基因座直接位于上游；5 个基因座中间隔有另一个基因），且多数还编码了 GXYLT 样结构域（9 个基因座）和 EGF 重复序列蛋白（10 个基因座；Fig. 4）。在几个基因组中，这三个酶结构域融合为一个预测蛋白。相比之下，尽管该土壤酸杆菌自身的基因组组装在标记基因评估下完整度达 100%，却并未检出 POGLUT1 样、GXYLT 样或 EGF 重复序列基因。尽管如此，来自两个样本的原始 DNA 测序读段仍将这三者定位于 XXYLT1 样基因的紧邻上游（Fig. 1a），且有 30 对双末端读段将该基因与基因盒的其余部分连接起来。在该酸杆菌所属的分类科（UBA5704）中，该基因盒呈零星分布，92 个物种中仅 11 个存在 XXYLT1 样基因。凡是存在该基因盒的基因组，其编码的 EGF 重复序列通常含有动物连接糖链所用的 O-葡萄糖基化基序<sup>[[1]](#ref-1)</sup>。在 12 个基因组的基因盒附近所编码的 35 个重复序列中，有 31 个存在该基序；相比之下，非基因盒附近编码的 72 个重复序列中仅有 7 个含有该基序（Fig. 1c）。后者是在整个 Acidobacteriota 中检索得到的，而含有该基序的全部 7 个序列均位于 UBA5704 科内。上述 12 个基因组并不包含该土壤酸杆菌本身，且其中两个缺乏 XXYLT1 样基因。由此可见，这些基因盒同时编码了三种酶及其底物的候选基因。

![基因盒图谱上方柱状图显示，在近缘细菌的 12 个 XXYLT1 样基因座中，分别有 10、9 和 11 个基因座含有 EGF 重复序列、GXYLT 样和 POGLUT1 样基因。](figures/ev-cassette-chart.svg)

在该土壤酸杆菌的近缘物种中，<i>XXYLT1</i> 样基因通常与负责表皮生长因子（EGF）重复序列糖基化的动物通路其余候选基因共同位于同一个基因盒中。柱状图统计了在 12 个 <i>XXYLT1</i> 样基因座（水平基线）中，同时携带 EGF 重复序列（10 个基因座）、<i>GXYLT</i> 样（9 个）和 <i>POGLUT1</i> 样（11 个）基因的基因座数量。下方的基因盒图谱标出了编码候选底物及三种候选酶的基因。基因长度与排列顺序仅为示意。在 12 个基因座中，有 6 个的 <i>POGLUT1</i> 样基因直接位于 <i>XXYLT1</i> 样基因上游，另有 5 个两者之间隔着另一个基因。

> **局限性与注意事项（Limitations）**：仅凭基因成簇分布并不能证明细菌 EGF 重复序列确实发生了糖基化，因为该基因盒也可能承担其他功能。位于该酸杆菌所属科之外的两种黏细菌（myxobacteria）的 POGLUT1 样结构域缺乏起催化作用的天冬氨酸残基。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 分类系统；Protein Data Bank；Pfam
- **输入（Inputs）**：12 个近缘基因座、该土壤酸杆菌的基因组组装序列，以及代表 UBA5704 科各物种的 92 个基因组。人源 POGLUT1（5l0r）、果蝇 Rumi（5f84）和 EOGT（9wjk）的 Protein Data Bank（PDB）结构条目。GT90、GT61、EGF 和 MFS 结构域的 Pfam <sup>[[8]](#ref-8)</sup> 模型。已发表的 O-葡萄糖基化基序 C1-x-S-x-[PA]-C2 <sup>[[1]](#ref-1)</sup>。
- **方法（Method）**：编写自定义程序依据密码子第三位碱基的 GC 含量预测基因。通过 Pfam 和 PDB 检索指认结构域，并对 EGF 重复序列进行基序打分。使用蛋白查询序列、Pfam GT90 模型、TBLASTN 及六框翻译基序扫描在该土壤酸杆菌组装序列中搜寻基因盒基因。基于 Genome Taxonomy Database（GTDB）第 232 版统计物种数量<sup>[[9]](#ref-9)</sup>。
- **输出（Outputs）**：每个基因座的基因组成、各结构域的最佳匹配结果、每个 EGF 重复序列中该基序的存在情况，以及携带该基因的物种数量。

</details>

### 证据 4：基因系统发育树将细菌同源物置于 XXYLT1 进化枝内部，但尚无法确定其起源。

为追溯细菌 XXYLT1 样蛋白的起源，我们构建了一棵包含 48 条序列的最大似然树，并以近缘酶 GXYLT 作为外群定根。在该树中，全部 13 个细菌蛋白在 XXYLT1 进化枝内部形成了一个单系类群（两项分支支持率指标均为 100/100）。如果它是古老的细菌谱系，理应在动物序列之外分支；然而该类群却与脊椎动物酶互为姐妹群（支持率 100/99），并嵌套在两侧对称动物（bilaterian）序列之中（95/89），这正符合基因从动物水平转移而来的预期。数据库检索同样指向真核生物来源，因为在已命名物种中的最近匹配均为动物蛋白，且 ESM Metagenomic Atlas <sup>[[10]](#ref-10)</sup> 中最邻近的蛋白簇完全由真核蛋白组成。不过，该基因似乎并非近期才获得，因为这些细菌蛋白已分化为两个亚支，彼此间的氨基酸序列一致性仅约 60%。因此，该细菌类群在系统发育树上的位置及其分化程度均与一次古老的动物来源基因转移相吻合。

> **局限性与注意事项（Limitations）**：该基因也可能原本就是细菌中古老存在的基因，或来源于某种尚未被采样的动物单细胞近缘生物。拓扑结构检验并未拒绝将细菌蛋白置于所有动物之外的系统发育树（<i>P</i> = 0.106）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：XXYLT1 同源蛋白序列；ESM Metagenomic Atlas
- **输入（Inputs）**：覆盖 XXYLT1 结构域的 48 条序列的多序列比对（包含 13 条细菌序列、11 条脊椎动物序列、14 条已命名无脊椎动物序列、3 条类真核宏基因组序列以及 7 条 GXYLT 外群序列）。覆盖 GXYLT 结构域的 35 条序列的多序列比对。来自 ESM Metagenomic Atlas <sup>[[10]](#ref-10)</sup> 的蛋白簇。
- **方法（Method）**：从 120 条检索匹配结果中挑选代表不同分类群的无脊椎动物序列。剔除近乎重复的细菌序列、片段化或冗余的宏基因组序列以及 3 条脊椎动物序列。在 LG+C20+F+G4 模型下推断最大似然树，并将“嵌套于后生动物（Metazoa）内部”设为检验动物来源水平转移的预设标准。采用近似无偏（AU）拓扑检验，比较最佳 XXYLT1 树与强制所有动物序列聚为单一进化枝的约束树。
- **输出（Outputs）**：每棵树的拓扑结构、每个分支的两项支持率数值，以及约束树的对数似然差值和 AU 检验 p 值。

</details>

## 潜在后续研究方向

*如果一种土壤酸杆菌的 XXYLT1 直系同源物在细菌 EGF 重复序列上完成了 Notch 型糖链的合成……*

1. **该酸杆菌是否将核苷酸糖转运至周质空间，以对折叠后的 EGF 重复序列进行糖基化？** 要运行动物的糖基化通路，细菌可能需要像利用内质网一样利用其周质空间（periplasm）。启动该糖链合成的哺乳动物 POGLUT1 能够区分已折叠和未折叠的 EGF 重复序列<sup>[[11]](#ref-11)</sup>，因此细菌中的酶可能在富含二硫键的 EGF 重复序列完成折叠的周质空间中发挥作用。细菌通常依赖脂质载体向周质递送糖基，但人源 XXYLT1 使用的是核苷酸糖 UDP-木糖<sup>[[5]](#ref-5)</sup>。回答这一问题或许能揭示一种在功能上对应于人类转运蛋白的细菌蛋白——后者负责将 UDP-木糖转运进另一个细胞区室，即高尔基体<sup>[[12]](#ref-12)</sup>。
2. **该糖链是否在细菌 EGF 重复序列中替代了起稳定作用的氨基酸？** 在动物中调控信号转导的糖链，在细菌中可能发挥结构性作用。哺乳动物 Notch1 上的单个糖分子在配体结合中可充当“替代氨基酸”（surrogate amino acids）<sup>[[13]](#ref-13)</sup>，而这条三糖链会填充动物 EGF 重复序列上的一个凹槽<sup>[[14]](#ref-14)</sup>，显然起到稳定该重复序列的作用。缺乏该糖链连接基序的酸杆菌重复序列则可能改用大体积氨基酸来填充该凹槽。比较含有与不含该基序的重复序列，有望揭示演化如何用糖链替换氨基酸。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Lee et al. 2013, PLoS Genetics. “Negative Regulation of Notch Signaling by Xylose.” Studied xylosylation of *Drosophila* Notch, using the C1-X-S-X-(P/A)-C2 *O*-glucosylation consensus; *O*-glucose occupied predicted sites, while Shams-added xylose on EGF16–20 inhibited signaling. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3675014/)
2. <a id="ref-2"></a>Li et al. 2017, Nature Communications. “Structural basis of Notch O-glucosylation and O–xylosylation by mammalian protein–O-glucosyltransferase 1 (POGLUT1).” POGLUT1 recognized and glucosylated Notch EGF repeats, and it co-evolved with them in animals. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5543122/)
3. <a id="ref-3"></a>Sethi et al. 2010, Journal of Biological Chemistry. “Identification of Glycosyltransferase 8 Family Members as Xylosyltransferases Acting on O-Glucosylated Notch Epidermal Growth Factor Repeats.” Identified the human GT8 enzymes GXYLT1 and GXYLT2 as xylosyltransferases that add the first xylose to O-glucose, including on a Notch fragment in vitro and in insect cells. [Link](https://doi.org/10.1074/jbc.C109.065409)
4. <a id="ref-4"></a>Yu et al. 2015, Nature Chemical Biology. “Notch-modifying xylosyltransferase structures support an SNi-like retaining mechanism.” Structures of a Notch-modifying xylosyltransferase were determined and interpreted as supporting an SNi-like retaining catalytic mechanism. [Link](https://doi.org/10.1038/nchembio.1927)
5. <a id="ref-5"></a>Sethi et al. 2012, Journal of Biological Chemistry. “Molecular Cloning of a Xylosyltransferase That Transfers the Second Xylose to O-Glucosylated Epidermal Growth Factor Repeats of Notch.” Identified human XXYLT1 as the xylosyltransferase that adds the second xylose to xylose–glucose on Notch EGF repeats, and located it in the endoplasmic reticulum. [Link](https://doi.org/10.1074/jbc.M111.302406)
6. <a id="ref-6"></a>Drula et al. 2021, Nucleic Acids Research. “The carbohydrate-active enzyme database: functions and literature.” Described the curated CAZy database, which classifies carbohydrate-active enzymes into sequence-based families, assigns newly released sequences, and records functional information for each family. [Link](https://doi.org/10.1093/nar/gkab1045)
7. <a id="ref-7"></a>Chikhi et al. 2024, bioRxiv. “Logan: Planetary-Scale Genome Assembly Surveys Life’s Diversity.” Assembled the Sequence Read Archive’s 27.3 million datasets into searchable contigs, which greatly expanded known protein, plasmid, and mobile-element diversity, including enzyme homologs. [Link](https://doi.org/10.1101/2024.07.30.605881)
8. <a id="ref-8"></a>Mistry et al. 2020, Nucleic Acids Research. “Pfam: The protein families database in 2021.” Described Pfam 33.1, a resource classifying protein sequences into families and domains, with over 350 new families and a reintroduced Pfam-B supplement. [Link](https://doi.org/10.1093/nar/gkaa913)
9. <a id="ref-9"></a>Parks et al. 2021, Nucleic Acids Research. “GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy.” Described the Genome Taxonomy Database R06-RS202, a rank-normalized genome-based taxonomy of 254,090 bacterial and 4316 archaeal genomes, including alphanumeric placeholder taxon names. [Link](https://doi.org/10.1093/nar/gkab776)
10. <a id="ref-10"></a>Lin et al. 2023, Science. “Evolutionary-scale prediction of atomic-level protein structure with a language model.” Built the ESM Metagenomic Atlas of over 617 million language-model-predicted metagenomic protein structures, 225 million high confidence, many structurally novel. [Link](https://doi.org/10.1126/science.ade2574)
11. <a id="ref-11"></a>Williamson et al. 2021, Journal of Biological Chemistry. “POGLUT2 and POGLUT3 O-glucosylate multiple EGF repeats in fibrillin-1, -2, and LTBP1 and promote secretion of fibrillin-1.” Like their homolog POGLUT1, mammalian POGLUT2 and POGLUT3 distinguished folded from unfolded EGF repeats, suggesting a role in protein folding. [Link](https://doi.org/10.1016/j.jbc.2021.101055)
12. <a id="ref-12"></a>Ashikov et al. 2005, Journal of Biological Chemistry. “The Human Solute Carrier Gene SLC35B4 Encodes a Bifunctional Nucleotide Sugar Transporter with Specificity for UDP-Xylose and UDP-N-Acetylglucosamine.” Human SLC35B4, one of the transporters that move nucleotide sugars from the cytoplasm into the Golgi, carried UDP-xylose when expressed in yeast. [Link](https://doi.org/10.1074/jbc.m504783200)
13. <a id="ref-13"></a>Luca et al. 2015, Science. “Structural basis for Notch1 engagement of Delta-like 4.” In a crystal structure of Notch1 bound to its ligand DLL4, O-fucose and O-glucose acted as surrogate amino acids, making specific and essential contacts with the ligand. [Link](https://doi.org/10.1126/science.1261093)
14. <a id="ref-14"></a>Takeuchi et al. 2017, Journal of Biological Chemistry. “O-Glycosylation modulates the stability of epidermal growth factor-like repeats and thereby regulates Notch trafficking.” O-glucose stabilized a single EGF repeat against unfolding, and a crystal structure showed the full trisaccharide filling a surface groove and making multiple contacts with the protein. [Link](https://doi.org/10.1074/jbc.m117.800102)

## 公开数据来源与 Accession

### 酸杆菌基因组

含有 273 个密码子的 XXYLT1 样片段的土壤酸杆菌 DASYKS01 sp040005235 基因组

**公开 Accession**：[`GCA_040005235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040005235.1/) · [`JBDTZG010000109.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBDTZG010000109.1)

### 小鼠 XXYLT1 结构

与该细菌片段最佳匹配的小鼠（<i>Mus musculus</i>）XXYLT1 晶体结构

**公开 Accession**：[`4wlg`](https://www.rcsb.org/structure/4WLG)

### 协同酶结构

与基因盒结构域匹配的人源 POGLUT1、果蝇（<i>Drosophila</i>）Rumi 及 EOGT 的结构

**公开 Accession**：[`5l0r`](https://www.rcsb.org/structure/5L0R) · [`5f84`](https://www.rcsb.org/structure/5F84) · [`9wjk`](https://www.rcsb.org/structure/9WJK)

### Pfam GT8 家族

糖基转移酶第 8 家族（GT8）特征谱；该细菌片段的得分低于其阈值

**公开 Accession**：[`PF01501`](https://www.ebi.ac.uk/interpro/entry/pfam/PF01501/)

### GTDB 分类系统

将该酸杆菌归入 UBA5704 科的基因组分类数据库（GTDB）第 232 版

## 相关猜想推荐

- **[#279 — 动物的免疫相关 GTP 酶可能源自广泛存在于多种细菌中的一个蛋白家族](../../07-cellular-complexity/c279/README.zh.md)** ([English](../../07-cellular-complexity/c279/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#36 — 某些蛭形轮虫可能通过自身基因组编码的完整莽草酸途径合成分支酸](../../08-animals-and-humans/c036/README.zh.md)** ([English](../../08-animals-and-humans/c036/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#32 — 大肠杆菌（<i>Escherichia coli</i>）的第二种 β-半乳糖苷酶 Ebg 的天然底物可能是源自胶原蛋白的半乳糖基羟赖氨酸](../../07-cellular-complexity/c032/README.zh.md)** ([English](../../07-cellular-complexity/c032/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#275 — 部分细菌可能利用 U32 蛋白绕过甾醇合成中需要 O₂ 的步骤](../../07-cellular-complexity/c275/README.zh.md)** ([English](../../07-cellular-complexity/c275/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 63.9 KB | `26461de221fb1e4f…` |
| [`figures/ev-cassette-chart.svg`](./figures/ev-cassette-chart.svg) | 证据/实验配图 | 26.5 KB | `f7a11d3cb2d050bd…` |
| [`figures/ev-dna-chart.svg`](./figures/ev-dna-chart.svg) | 证据/实验配图 | 26.7 KB | `ad515dbf1199c0d0…` |
| [`figures/ev-homology-chart.svg`](./figures/ev-homology-chart.svg) | 证据/实验配图 | 33.0 KB | `8331b6a71d176bba…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.3 KB | `2c55e1643fdf0bb6…` |

</details>

## 学术引用格式

Claude (2026). *Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/139

```bibtex
@misc{cc_139_2026,
  author = {Claude},
  title = {{Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/139}
}
```
