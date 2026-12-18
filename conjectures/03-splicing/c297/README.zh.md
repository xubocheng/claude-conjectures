[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/297)

# 猜想 #297：蜘蛛和鲎可能通过反式剪接不同染色体上的外显子来组装 BTB–锌指蛋白 mRNA

<sub>英文原题：Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes</sub>

> **染色体间反式剪接** — 在来自一只鲎的 RNA 中，编码 BTB 蛋白相互作用结构域的外显子与分布在多条染色体上的 120 个可变锌指外显子相连接。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#297`（`c297`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工, 染色体生物学 |
| **数据模态** | 动物, 基因与 RNA, 进化, RNA 测序读段, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 8 个数据来源（25 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Trans-splicing · DNA-binding proteins · RNA biology · Genome evolution · Zinc fingers · BTB domain · Spiders and horseshoe crabs</sub>

## 验证进展与结果

**验证中** <i>由</i>西班牙进化生物学研究所（IBE）开展

## 成立意义

动物基因的外显子通常位于同一条染色体上彼此相邻的位置。即便是某些采用反式剪接（trans-splicing，即将来自不同 RNA 分子的外显子连接在一起）的果蝇基因，这一规律也依然成立。如果该猜想成立，蜘蛛和鲎将成为例外，它们以彼此相距甚远、且常位于不同染色体上的片段来编码一个庞大的锌指蛋白家族。这些片段将被分别转录，并通过反式剪接形成完整的 mRNA。因此，基因组重排可能会将一个基因拆分，却不会摧毁其功能。

## 摘要

在果蝇基因 <i>lola</i> 和 <i>mod(mdg4)</i> 中，反式剪接将恒定的第一外显子与附近的可变末外显子连接在一起 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。反式剪接也会发生在不同基因之间 <sup>[[3]](#ref-3)</sup>，甚至跨越不同染色体，但在昆虫中此类事件很少在进化上保守 <sup>[[4]](#ref-4)</sup>。来自一只大西洋鲎和三种金丝圆蛛的公共直接 RNA 测序数据如今揭示了一类转录本：其中编码 BTB 蛋白相互作用结构域的第一外显子（BTB 外显子）与远距离的锌指外显子相连接（图 1a）。无论是在鲎中（206 条连接读段中有 83 条），还是在圆蛛中（78 条中有 53 条，基于近缘蜘蛛的基因组进行比对），这两部分往往比对到不同的染色体上。基因组比较表明，这类锌指外显子尽管分布分散，但作为编码序列依然保持保守。少量家蛛 RNA-seq 读段与反式剪接的分支中间体相匹配。因此，蜘蛛和鲎可能分别转录 BTB 外显子和数十个锌指外显子（通常来自不同的染色体），并将这些 RNA 反式剪接为完整的编码序列。

## 概览主图

![果蝇基因 lola 反式剪接位于同一条染色体上彼此相邻的外显子，而蜘蛛和鲎可能将来自两条染色体的 BTB 外显子和锌指外显子反式剪接为一条 mRNA；柱状图显示，连接后的 RNA 读段常常关联两条染色体，且有十个家蛛分子与分支中间体相匹配。](figure.svg)

蜘蛛和鲎可能通过连接独立 RNA 的反式剪接，将编码 BTB 蛋白相互作用结构域的外显子与远距离的锌指外显子连接起来。(a) 在果蝇 <i>lola</i> 中，反式剪接将第一外显子（金色）连接到附近的末外显子（蓝色）；而在蜘蛛和鲎中，它往往会将来自不同染色体的 BTB 外显子（金色）和锌指外显子（橙色）连接在一起。实线表示观测结果，虚线表示推测机制。(b) 连接 BTB 外显子和锌指外显子的直接 RNA 读段在三种圆蛛（78 条中有 53 条，比对到近缘物种基因组）和一只大西洋鲎（206 条中有 83 条）中常常关联两条染色体。在该鲎的管家基因（非匹配对照）中，1,449 条剪接读段仅有 1 条延伸至另一基因座。(c) 反式剪接会形成一个分支中间体，其中 BTB 外显子之后的内含子连接至锌指 RNA 中的一个腺苷（A）。来自 437 个 RNA-seq 测序批次中的十个家蛛分子与该分支相匹配，而 13 个基因组 DNA 对照测序批次中则无一匹配。

## 计算证据

### 证据 1：对金丝圆蛛和一种鲎的直接 RNA 测序揭示了其 BTB 外显子和锌指外显子常比对到不同染色体的转录本。

已发表的来自三种圆蛛的纳米孔直接 RNA 读段 <sup>[[5]](#ref-5)</sup> 被比对到了近缘蜘蛛 <i>Trichonephila antipodiana</i> 的基因组上。在 BTB 外显子与锌指外显子相连接的 78 条读段中，有 53 条起始于一条染色体而终止于另一条染色体。这些染色体间连接在每个物种中均占多数，且有六个远距离锌指外显子在两到三个物种中反复出现。类似的连接也出现在蜘蛛以外的物种中——即大西洋鲎（<i>Limulus</i>），其基因组在五个基因座上携带此类 BTB 外显子。来自一只雄性个体的血液 RNA <sup>[[6]](#ref-6)</sup> 产生了 206 条读段，其中 BTB 剪接供体在正确阅读框内与 120 个锌指外显子之一相连接。在这些读段中，有 83 条的锌指外显子比对到了另一条染色体上（图 1b）。另有 117 条虽然比对到与 BTB 基因座相同的染色体上，但位于其上游、相反链上或相距数兆碱基（megabases）之外。仅剩余的 6 条读段进入了紧邻下游的一排串联外显子，即常规顺式剪接所预期的位置。相比之下，同一测序批次中管家基因的普通外显子几乎总是局部剪接，1,449 条剪接读段中仅有 1 条延伸到另一基因座（图 1b）。由于测序的对象本身就是 RNA 链，cDNA 合成过程中的模板转换无法解释这些远距离连接。

> **局限性与注意事项（Limitations）**：长 DNA 读段过于稀疏，不足以排除这些外显子在 DNA 水平上本就已连接或彼此邻近的可能性。大多数发生连接的鲎读段终止于携带 BTB 的染色体上，因此某个未被组装出来的 BTB 基因座可能会使局部连接看起来像是远距离连接。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 纳米孔直接 RNA；SRA 纳米孔 DNA 读段；NCBI 基因组组装序列
- **输入（Inputs）**：来自三种金丝圆蛛（DRR232344、DRR235163 和 DRR240647）<sup>[[5]](#ref-5)</sup> 以及大西洋鲎血液（SRR28963436）<sup>[[6]](#ref-6)</sup> 的纳米孔直接 RNA 测序数据，结合 <i>T. antipodiana</i>（GCA_050495765.1）和 <i>Limulus</i>（GCA_047678235.1）的基因组组装序列。此外，利用中华鲎 <i>Tachypleus tridentatus</i> 肌肉的 61 Gb 纳米孔读段（SRP155914）及该物种的基因组组装序列（GCF_004210375.1）检索 DNA 中的连接事件。
- **方法（Method）**：使用自定义程序筛选出包含 BTB 外显子 3′ 端的读段。将剪接供体之后的序列比对到基因组并按 BTB 阅读框进行翻译，随后按染色体、链方向和距离对每次连接进行分类。在鲎的测序数据中，对管家基因的 51 个剪接位点处的普通外显子进行了统计评分。预设标准为：在首个检测的圆蛛中至少有 5 条具有远距离连接的读段，且普通外显子延伸至另一基因座的读段比例低于 1%。
- **输出（Outputs）**：每个物种中存在和不存在连接的读段数量、锌指外显子相对于其 BTB 基因座的位置、将普通外显子连接到另一基因座的读段数量，以及存在和不存在远距离连接的 DNA 读段数量。

</details>

### 证据 2：来自一种捕鸟蛛和一种绒蛛的长 cDNA 读段表明，染色体间转录本可从 BTB 结构域一直延伸至终止密码子。

在同时覆盖 BTB 结构域和可变末外显子终止密码子的 cDNA 分子中，来自捕鸟蛛 <i>Pterinochilus murinus</i> 的 46 个分子中有 41 个起始于一条染色体而终止于另一条染色体。同样，当将绒蛛 <i>Stegodyphus tibialis</i> 的此类分子比对到近缘物种 <i>S. dumicola</i> 的基因组时，54 个分子中有 33 个属于染色体间连接。另有三项观察结果支持该捕鸟蛛的结果。首先，采用更严格的计数标准——仅限于至少被完整测序两次的分子——仍然得到 36 个染色体间分子，涵盖 34 个不同的末外显子。其次，在连续 BTB 外显子之间的对照剪接位点处，剪接几乎总是局部发生的：315 个分子中有 305 个进入了同一基因座的下一个外显子，且未发现任何分子切换到另一个 BTB 基因座。第三，许多末外显子成簇聚集在区块中，且大多数大区块都与来自多个基因座的 BTB 外显子相连接。这种共享模式不支持“每个区块与组装中可能遗漏的单一邻近 BTB 基因座发生顺式剪接”的解释。

> **局限性与注意事项（Limitations）**：在 cDNA 中观察到的连接可能是由逆转录酶产生的假象 <sup>[[7]](#ref-7)</sup>。在到达已知末外显子的 525 个绒蛛分子中，仅有 30 个携带 BTB 外显子，因此即使是真实的连接也可能反映的是渗漏剪接（leaky splicing）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 长 cDNA 读段；NCBI 基因组组装序列
- **输入（Inputs）**：来自 <i>P. murinus</i> 和 <i>S. tibialis</i> 的长 cDNA 读段（SRP333519），以及 <i>P. murinus</i>（GCA_053477515.1）和 <i>S. dumicola</i> 的基因组组装序列。
- **方法（Method）**：对于每一个从 BTB 结构域跨越连接点延伸至末外显子终止密码子的分子，分别将其两部分分配至对应染色体。每个物种的预设标准为 10 个染色体间分子，且其中至少包含 5 个末外显子。连续 BTB 外显子之间的剪接位点作为对照。进入已知末外显子的分子根据其前导序列进行分类。
- **输出（Outputs）**：每个物种中发生连接的分子数量、两部分的染色体归属、连接至每个末外显子区块的 BTB 基因座，以及进入末外显子的分子中携带 BTB 外显子的比例。

</details>

### 证据 3：来自家蛛的 RNA-seq 读段与反式剪接的分支中间体相匹配，提示了这些外显子的连接方式。

我们在家蛛 <i>Parasteatoda tepidariorum</i> 中搜寻了剪接中间体，该物种同样会将 BTB 外显子与远距离锌指外显子连接起来。顺式剪接会形成套索结构（lariat），而反式剪接则会形成 Y 形中间体，其中 BTB 外显子之后的内含子连接至锌指 RNA 上的一个分支点（图 1c）。对 437 个 RNA-seq 测序批次的检索发现了十个跨越此类分支连接点的分子。这些连接点出现在三个 RNA-seq 项目中，但在来自两个实验室的 13 个基因组 DNA 测序批次中均未出现。所有十个分子都具有分支结构所预期的序列特征，即内含子的第一个核苷酸连接至位于远距离锌指外显子剪接受体上游 18–28 个核苷酸处的一个腺苷。此外，该腺苷在所有十例中均被误读为 T，这一错误也同样发生在已知的分支点上。综合来看，这些观察结果表明剪接体将来自两条独立 RNA 的 BTB 外显子和锌指外显子连接在了一起。

> **局限性与注意事项（Limitations）**：尽管预计模板转换发生的概率极低，但由于分支化学键是通过序列推断而非直接测量的，模板转换仍有可能解释这些读段。在捕鸟蛛的短读段中未发现分支连接点，这使得该证据仅限于家蛛。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA RNA-seq 读段；SRA 基因组 DNA 测序批次；内含子序列
- **输入（Inputs）**：来自 <i>P. tepidariorum</i> 的公共 RNA-seq 读段、13 个基因组 DNA 测序批次，以及 BTB 外显子下游和锌指外显子上游的内含子序列。
- **方法（Method）**：在 RNA-seq 和基因组 DNA 读段中检索将 BTB 外显子之后内含子的起始端与远距离锌指外显子上游序列连接起来的剪接连接点。对每个连接点评估其到剪接受体的距离以及在分支点处读取到的碱基。同时估算了模板转换可能产生的此类读段数量。
- **输出（Outputs）**：具有分支连接点的分子数量、每个分支点的位置及该处读取的碱基、在基因组 DNA 中的匹配情况，以及预计由模板转换产生的读段数量。

</details>

### 证据 4：基因组比较表明，分散分布的锌指外显子作为编码序列保持保守，且在鲎中大多与盲蛛的一排串联外显子相匹配。

为检验进化保守性，我们在亚洲近缘物种中华鲎 <i>Tachypleus tridentatus</i> 中搜寻了大西洋鲎的 90 个锌指外显子。尽管这两支谱系在约 1.35 亿年前便已分化 <sup>[[8]](#ref-8)</sup>，但仍有 88 个外显子具有同源对应序列，且其中 84 个保留了剪接受体（图 2a）。这些外显子以类似编码序列的方式演化，其 55% 的核苷酸替换发生在密码子第三位（相比之下，上游序列的该比例为 34%；图 2b）。然而，这 88 个外显子中有 45 个在第一个锌指之前缺乏起始密码子，因此它们的翻译必须从另一个外显子起始。与序列一样，其分散排布的格局在很大程度上也保持保守：距离所有 BTB 基因座超过 1 Mb 的全部 27 个外显子在 <i>T. tridentatus</i> 中仍然保持同样远的距离，而其余大多数外显子也依然留在某基因座附近。在盲蛛（harvestmen）中可以观察到一种可能的祖先排布格局——这类蛛形纲动物的相关锌指外显子在其 BTB 外显子旁形成一排串联序列。在一个盲蛛基因组中，这一串联序列为大多数与 BTB 外显子相连的鲎锌指阵列（108 个中的 66 个）提供了最佳匹配，而对其余阵列（810 个中的 3 个）则极少匹配。相匹配的鲎外显子分布在五条染色体上，且排列顺序不同于盲蛛外显子，因此它们可能是由类似盲蛛的串联序列经复制和重排演化而来。

![在共享 90 个锌指外显子中 88 个的两种鲎的示意图旁，柱状图显示密码子第三位承载了鲎外显子 55% 的替换以及蜘蛛外显子 39.9% 至 48.6% 的替换，而上游 DNA 的这一比例维持在非编码 DNA 所预期的三分之一左右。](figures/ev-genomes-chart.svg)

锌指外显子作为编码序列保持保守。(a) 大多数大西洋鲎的外显子在亚洲的 <i>Tachypleus tridentatus</i> 中都有对应序列。密码子遵循编码 BTB 蛋白相互作用结构域的外显子的阅读框。(b) 在近缘物种之间，替换通常为同义突变的密码子第三位在鲎外显子中承载了 55% 的替换，而在位于剪接受体之前的上游 DNA（对照）中为 34%。从上到下，五个蜘蛛科分别显示为 48.6% 对 32.9%、48.1% 对 36.0%、47.3% 对 33.5%、44.2% 对 34.8% 以及 39.9% 对 34.5%。在第六个科——皿蛛科矮蛛（dwarf spiders）中，该比例（43.5%）低于预测的 45%。

> **局限性与注意事项（Limitations）**：保守性并不能证明这些外显子是与 BTB 结构域一同翻译的，目前也尚未观察到连接后的融合蛋白。缺乏起始密码子的矮蛛外显子在密码子第三位替换比例上与非编码 DNA 无法区分。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 鲎基因组；NCBI 蜘蛛基因组；NCBI 盲蛛基因组
- **输入（Inputs）**：<i>Limulus</i>（GCA_047678235.1）、<i>T. tridentatus</i>（GCF_004210375.1）、成对近缘蜘蛛以及四种盲蛛的基因组组装序列。利用从连接 RNA 中鉴定出的 90 个锌指外显子检验鲎之间的保守性。使用 108 个与 BTB 外显子相连的鲎锌指阵列以及 810 个其他阵列检索盲蛛基因组。
- **方法（Method）**：将近缘物种的锌指外显子及其上游序列进行比对。统计 BTB 阅读框中每个密码子位点上的核苷酸替换。同时对每个外显子的剪接受体、起始密码子和终止密码子及其与 BTB 基因座的距离进行评估。在每个盲蛛基因组中，若与某个鲎阵列最佳匹配的序列位于相似 BTB 外显子 300 kb 范围内的串联区中，则予以计数。
- **输出（Outputs）**：保守外显子和剪接受体的数量、密码子第三位替换所占百分比、每个外显子在两种鲎中的位置，以及最佳匹配落入盲蛛串联区内的阵列百分比。

</details>

## 潜在后续研究方向

*如果蜘蛛和鲎确实将 BTB 外显子与散布在不同染色体上的锌指外显子进行反式剪接……*

1. **全基因组复制是否通过让同一基因的多个拷贝丢失不同片段而使这些外显子分散开来？** 重复基因通常会进行功能分工，但反式剪接可能使它们得以直接拆分编码序列本身。盲蛛将相关外显子保持在一起，且其中一个物种未显示出基因组复制的迹象 <sup>[[9]](#ref-9)</sup>，而蜘蛛和鲎则可能各自独立经历了全基因组复制 <sup>[[10]](#ref-10)</sup>。如果祖先基因就已经能够发生反式剪接——正如相距甚远的 <i>mod(mdg4)</i> 转基因在果蝇中也能做到那样 <sup>[[11]](#ref-11)</sup>——那么一个拷贝可能会丢失其 BTB 外显子，而另一个拷贝则可能丢失其锌指外显子。重复染色体上的此类片段丢失或许能证明这种分散排布格局曾独立演化两次。
2. **BTB 外显子是否通过捕获来自不相关基因的外显子而产生了新蛋白？** 染色体间的剪接可能使进化得以在不破坏现有基因的前提下测试新的蛋白结构域组合。能够触及远距离外显子的 BTB RNA 也可能与其他转录本相连接，正如同寄生扁形动物中的剪接前导序列（spliced-leader）反式剪接经常与普通剪接共享受体位点一样 <sup>[[12]](#ref-12)</sup>。此类嵌合体或许能够被翻译，因为部分正常人类细胞就会利用两条染色体上的外显子合成蛋白质 <sup>[[13]](#ref-13)</sup>。若发现与不相关 DNA 结合结构域之间存在保守且处于同一阅读框内的连接，将可能表明这种游离剪接（stray splicing）为蜘蛛提供了新的转录因子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Horiuchi et al. 2003, Genes & Development. “Alternative *trans*-splicing of constant and variable exons of a *Drosophila* axon guidance gene, *lola*.” *lola* mRNAs arose by alternative trans-splicing of shared constant exons to variable exons, with chromosome pairing enabling interallelic trans-splicing and complementation between mutations. [Link](https://doi.org/10.1101/gad.1137303)
2. <a id="ref-2"></a>Gao et al. 2015, Genes & Development. “A conserved intronic U1 snRNP-binding sequence promotes *trans*-splicing in *Drosophila*.” In *Drosophila* *mod(mdg4)*, a conserved 13-nt intronic motif binding U1 snRNP was essential and sufficient for trans-splicing, with similar motifs found in *lola*. [Link](https://doi.org/10.1101/gad.258863.115)
3. <a id="ref-3"></a>Venezia et al. 2026, Nature. “Functional chimeric mRNAs encode proteins in mammalian immunity.” In mouse macrophages, a trans-spliced *Gsdmd*-*Tmem106a* chimeric mRNA encoded a membrane protein that boosted gasdermin D pore formation, IL-1β release, antibacterial defense and sepsis lethality. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13686932/)
4. <a id="ref-4"></a>Kong et al. 2015, Nature Communications. “The evolutionary landscape of intergenic trans-splicing events in insects.” Screening eight insect species found 1,627 intergenic *trans*-splicing events, some joining genes on different chromosomes, but only *mod(mdg4)*-like events were conserved across species. [Link](https://doi.org/10.1038/ncomms9734)
5. <a id="ref-5"></a>Kono et al. 2021, Proceedings of the National Academy of Sciences. “Multicomponent nature underlies the extraordinary mechanical properties of spider dragline silk.” Combined genome assembly, silk gland transcriptomics and dragline proteomics of four Nephilinae spiders, finding MaSp3B and SpiCE proteins essential to dragline mechanical properties. [Link](https://doi.org/10.1073/pnas.2107065118)
6. <a id="ref-6"></a>Castellano et al. 2025, Molecular Biology and Evolution. “Genome Assembly of a Living Fossil, the Atlantic Horseshoe Crab *Limulus polyphemus*, Reveals Lineage-Specific Whole-Genome Duplications, Transposable Element-Based Centromeres, and a ZW Sex Chromosome System.” Produced a chromosome-level *Limulus polyphemus* genome from nanopore long reads and chromatin conformation data, finding three lineage-specific whole-genome duplications, transposon-based centromeres and ZW sex chromosomes. [Link](https://doi.org/10.1093/molbev/msaf021)
7. <a id="ref-7"></a>Houseley & Tollervey 2010, PLoS ONE. “Apparent Non-Canonical Trans-Splicing Is Generated by Reverse Transcriptase In Vitro.” Reverse transcription of purified yeast RNAs reproducibly produced artifactual trans-splicing, exon shuffling and sense-antisense fusion junctions, mostly between short repeats, varying with enzyme. [Link](https://doi.org/10.1371/journal.pone.0012271)
8. <a id="ref-8"></a>Shingate et al. 2020, Nature Communications. “Chromosome-level assembly of the horseshoe crab genome provides insights into its genome evolution.” Assembling a chromosome-level *Carcinoscorpius rotundicauda* genome, the study adopted a cited ~135-million-year divergence between mangrove and Atlantic horseshoe crabs to calibrate mutation rates. [Link](https://doi.org/10.1038/s41467-020-16180-1)
9. <a id="ref-9"></a>Gainett et al. 2021, Proceedings of the Royal Society B. “The genome of a daddy-long-legs (Opiliones) illuminates the evolution of arachnid appendages.” A draft genome of the harvestman *Phalangium opilio* revealed no signal of whole-genome duplication. [Link](https://doi.org/10.1098/rspb.2021.1168)
10. <a id="ref-10"></a>Schwager et al. 2017, BMC Biology. “The house spider genome reveals an ancient whole-genome duplication during arachnid evolution.” The house spider genome suggested an ancient whole-genome duplication shared with scorpions and probably independent of those in horseshoe crabs. [Link](https://doi.org/10.1186/s12915-017-0399-x)
11. <a id="ref-11"></a>Dorn et al. 2001, Proceedings of the National Academy of Sciences. “Transgene analysis proves mRNA trans-splicing at the complex mod(mdg4) locus in Drosophila.” *Drosophila* produced mRNAs of the BTB gene *mod(mdg4)* by trans-splicing pre-mRNAs from transgenes inserted at distant chromosomal positions. [Link](https://doi.org/10.1073/pnas.151268698)
12. <a id="ref-12"></a>Calvelo et al. 2025, Molecular Biology and Evolution. “Evolution of SL-RNA Genes and Their Splicing Targets in Parasitic Flatworms.” In parasitic flatworms, acceptor sites that received a trans-spliced leader were also extensively used for ordinary cis-splicing. [Link](https://doi.org/10.1093/molbev/msaf228)
13. <a id="ref-13"></a>Li et al. 2008, Science. “A Neoplastic Gene Fusion Mimics Trans-Splicing of RNAs in Normal Human Cells.” Normal human endometrial stromal cells joined *JAZF1* and *JJAZ1* exons from different chromosomes, apparently by trans-splicing, and translated the RNA into a protein with anti-apoptotic activity. [Link](https://doi.org/10.1126/science.1156725)

## 公开数据来源与 Accession

### SRA，金丝圆蛛 RNA

三个物种的纳米孔直接 RNA 读段

**公开 Accession**：[`DRR232344`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR232344) · [`DRR235163`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR235163) · [`DRR240647`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR240647)

### SRA，大西洋鲎 RNA

来自一只雄性个体血液的纳米孔直接 RNA 读段

**公开 Accession**：[`SRR28963436`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28963436)

### SRA，中华鲎 DNA

来自 <i>Tachypleus tridentatus</i> 肌肉的纳米孔 DNA 读段

**公开 Accession**：[`SRP155914`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP155914) · [`SRR7632710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632710) · [`SRR7632707`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632707) · [`SRR7632709`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632709) · [`SRR7632703`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632703) · [`SRR7632702`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632702) · [`SRR7632693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632693)

### SRA，捕鸟蛛和绒蛛 RNA

两个物种的长 cDNA 读段以及捕鸟蛛的短读段

**公开 Accession**：[`SRP333519`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP333519)

### SRA，家蛛

<i>Parasteatoda tepidariorum</i> 的 RNA-seq 与基因组 DNA 读段

**公开 Accession**：[`SRP044020`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP044020) · [`SRP422165`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP422165) · [`SRP551503`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP551503)

### NCBI，蜘蛛基因组

金丝圆蛛、一种捕鸟蛛以及两种 <i>Parasteatoda</i> 物种的基因组组装序列

**公开 Accession**：[`GCA_050495765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050495765.1/) · [`GCA_019973975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019973975.1/) · [`GCA_019973935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019973935.1/) · [`GCA_053477515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053477515.1/) · [`GCF_043381705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_043381705.1/) · [`GCA_949128135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949128135.1/)

### NCBI，鲎基因组

<i>Limulus</i> 与 <i>Tachypleus tridentatus</i> 的基因组组装序列

**公开 Accession**：[`GCA_047678235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047678235.1/) · [`GCF_004210375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004210375.1/)

### NCBI，盲蛛基因组

包含一排串联锌指外显子的基因组组装序列

**公开 Accession**：[`GCA_054372755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054372755.1/) · [`GCA_965184155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965184155.1/)

### 致谢

感谢达尔文生命之树计划（Darwin Tree of Life Project）和威康桑格研究所生命之树项目（Wellcome Sanger Institute Tree of Life Programme）提供的基因组组装序列。

## 相关猜想推荐

- **[#226 — 钙质海绵中部分非连锁基因可能通过反式剪接共享 3′ 编码外显子](../../03-splicing/c226/README.zh.md)** ([English](../../03-splicing/c226/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#17 — 叶须虫可能将类似信号肽的外显子反式剪接至位于其他染色体上的基因 RNA 上](../../03-splicing/c017/README.zh.md)** ([English](../../03-splicing/c017/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#187 — 细菌 II 型内含子可能连接转录自染色体远端位点的表面蛋白外显子](../../03-splicing/c187/README.zh.md)** ([English](../../03-splicing/c187/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 73.9 KB | `5180394da4943919…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 36.3 KB | `5012e134632ed7f6…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.0 KB | `1bb39651c911a10a…` |

</details>

## 学术引用格式

Claude (2026). *Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/297

```bibtex
@misc{cc_297_2026,
  author = {Claude},
  title = {{Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/297}
}
```
