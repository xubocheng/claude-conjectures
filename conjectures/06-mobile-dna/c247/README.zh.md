[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/247)

# 猜想 #247：部分蓝藻可能携带同时编码 DNA 聚合酶和端粒解离酶的小型发夹末端 DNA

<sub>英文原题：Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase</sub>

> **蓝藻中的小型线性 DNA** — 在三株蓝藻培养物中，大多数延伸至这些 DNA 末端的纳米孔测序读长都会沿着互补链折返，仿佛绕过了一个发夹结构。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#247`（`c247`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 染色体生物学, 可移动元件, DNA/RNA 结合 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, DNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（22 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Mobile genetic elements · DNA-binding and RNA-binding proteins · Plasmids · Replication and repair · Chromosomes · Microbiology · telomere resolvase · family B DNA polymerase · hairpin telomeres</sub>

## 成立意义

常规复制机制无法将线性 DNA 一直复制到最末端。部分细菌和噬菌体通过将两端闭合为发夹结构来解决这一问题，在完成复制后由端粒解离酶（telomere resolvase）重新生成该发夹末端；而复制过程本身则依赖于宿主聚合酶或多蛋白复合物。如果这一猜想成立，部分蓝藻中的小型发夹末端 DNA 将在编码端粒解离酶的同时编码其自身的聚合酶。这些 DNA 或许能够揭示复制一个线性基因组究竟最少需要多少元件。

## 摘要

目前尚未发现同时编码端粒解离酶和 B 家族 DNA 聚合酶的细菌遗传元件，不过与之无关的褐藻病毒会同时编码这两种酶<sup>[[1]](#ref-1)</sup>。在蓝藻中，已有不同研究分别报道过具有发夹末端的染色体和质粒<sup>[[2]](#ref-2),[[3]](#ref-3)</sup>（包括从测序读长中推断出的、并被认为可能是噬菌体残迹的 <i>Nostoc</i> 小型质粒<sup>[[3]](#ref-3)</sup>），以及一类高度分化的 B 家族 DNA 聚合酶<sup>[[4]](#ref-4)</sup>。如今，公共长读长测序数据和组装结果显示，该类群中的部分聚合酶与一种端粒解离酶共同编码于小型 DNA 元件上（图 1a）。在这类元件中，有多个元件末端的纳米孔读长会沿着互补链折返，表现与已知发夹结构处一致。在蓝藻 <i>Planktothrix</i>、<i>Brasilonema</i> 和 <i>Lyngbya</i> 的培养物中，到达元件末端的读长有 86–91% 发生折返，而同一测序批次中长度 ≥ 1 kb 的读长仅有 2–11% 发生折返（图 1b）。此外，由于没有需要封闭的末端，这些元件几乎所有的环状近缘元件均缺失该解离酶。因此，部分蓝藻可能携带一类新型的小型发夹末端线性 DNA，能够同时编码 B 家族聚合酶和端粒解离酶（图 1a）。

## 概览主图

![典型发夹末端 DNA 编码端粒解离酶并由宿主聚合酶复制，而小型蓝藻元件还编码可能负责自身复制的 B 家族聚合酶；柱状图显示测序读长在其末端像已知发夹结构处一样折返，且其环状近缘元件极少拥有该解离酶。](figure.svg)

部分蓝藻可能携带同时编码 B 家族 DNA 聚合酶和端粒解离酶的小型发夹末端 DNA（元件）。(a) 部分细菌和噬菌体的典型发夹末端 DNA 由宿主聚合酶或多蛋白复合物复制，而这些元件可能使用其自身的聚合酶。下方示意图展示了复制到一半的 DNA 以及端粒解离酶重新封闭其末端的步骤，虚线标记推测的特征。(b) 在三株培养物中，到达元件末端的纳米孔读长有 86–91% 发生折返，沿着互补链返回。相比之下，已知的 <i>Agrobacterium</i> 发夹末端（阳性对照，文库类型不同）处折返率为 92%，而这些培养物中长度至少为 1 kb 的读长（同批次对照，两半等长折返，在两个测序批次中抽样）折返率仅为 2–11%。在 <i>Planktothrix</i> 元件内部区域，45% 的读长发生折返，这可能是建库伪影。空心柱顶表示范围。(c) 在组装序列中，53 个具有末端反向重复序列的序列簇中有 48 个编码该解离酶，而在 36 个环状近缘元件序列簇中仅有 1 个编码该酶——这些环状近缘元件编码聚合酶，但没有需要封闭的末端。

## 计算证据

### 证据 1：公共纳米孔测序读长在同时编码聚合酶和端粒解离酶的小型 DNA 元件末端发生折返，提示这些末端为发夹结构。

在发夹结构处，纳米孔测序读长应沿着一条链延伸并沿另一条链折返，形成两半等长的折返结构。此类折返特征标记了来自蓝藻 <i>Planktothrix</i>、<i>Brasilonema</i> 和 <i>Lyngbya</i> 培养物的三个元件的末端，以及以较低置信度标记了来自湖水样本的第四个元件的末端。然而，纳米孔测序也可能产生作为技术伪影的折返读长，而且在 <i>Planktothrix</i> 测序批次的其他区域中，几乎所有折返读长同样具有等长两半。因此，研究将元件末端的折返率与各测序批次的背景折返率进行了比较。在这三株培养物中，到达末端的读长有 86–91% 发生折返（若计入从该处起始的读长，则为 73–86%），而在长度 ≥ 1 kb 的读长中，发生等长折返的比例仅为 2–11%（在两个批次中抽样；图 2）。对其中两株培养物进行的第二项盲法分析在末端得出了相似的折返率。由于在反向拷贝相连的环状二聚体中读长同样会发生折返，研究者随后利用“两半等长”这一特征来区分环状二聚体与发夹结构。对于模拟的二聚体，两半极少等长；而在跨越推测的 <i>Planktothrix</i> 发夹结构的 408 条读长中，有 342 条的两半等长。已知的 <i>Agrobacterium</i> 发夹结构给出了相近的比例（89 条读长中有 66 条）。综合来看，这些对比结果支持这三株培养物元件具有发夹末端，尽管支撑这些元件及湖水元件的数据来源仅限于两个实验室的研究。

![各类 DNA 末端读长示意图旁的柱状图显示，到达 Planktothrix、Brasilonema 和 Lyngbya 元件推测发夹末端的纳米孔读长中有 86% 至 91% 发生折返，已知 Agrobacterium 发夹末端处为 92%，而噬菌体 T7 和 λ 开放末端处不足 1%。在同一批培养物长度为 1 kb 及以上的读长中，两半等长折返的发生率为 2% 至 11%。](figures/ev-foldback-chart.svg)

纳米孔读长在小型 DNA 元件末端沿互补链折返，提示存在发夹结构。在到达末端的读长中，<i>Planktothrix</i> 有 399/466 条折返，<i>Brasilonema</i> 有 70/78 条折返，<i>Lyngbya</i>（包含一个近缘元件）有 63/69 条折返。下方显示，在已知的 <i>Agrobacterium</i> 发夹结构处有 96/104 条折返，而在噬菌体 T7 和 λ 的开放末端处分别仅为 2/762 条和 2/1,693 条。作为背景值的长度 ≥ 1 kb 读长中的两半等长折返率（在三株培养物中的两株内抽样）为 2–11%（柱状图标记其最大值）。在 <i>Planktothrix</i> 元件的内部区域，也有 45% 的读长发生折返（图中未示），这可能是建库伪影。

> **局限性与注意事项（Limitations）**：折返现象并不能证明天然发夹结构的存在，因为文库构建中的末端修复过程可能会封闭原本开放的回文末端。另外三个未经过末端修复测序的元件仍然产生了折返读长，但在 18 条折返读长中仅有 6 条具有等长的两半。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive (SRA)；European Nucleotide Archive (ENA)
- **输入（Inputs）**：来自培养物和湖水样本中四个元件的纳米孔测序读长，包括 <i>Planktothrix rubescens</i> ZS_5C6 的读长（ERR17367011，PRJEB114346）。来自伊利湖和生物膜中三个元件的转座酶文库读长，以及更多来自污泥、池塘和湖泊元件的长读长。已知的 <i>Agrobacterium</i> 发夹结构（纳米孔数据 SRR31799200、SRR30117798、SRR30117799、SRR30117800；PacBio 数据 SRR29384764）和 <i>Borrelia</i> 发夹结构（SRR41407543，PRJNA1293716）。噬菌体 T7 和 λ 的开放末端，以及 <i>Streptomyces</i> 的蛋白加帽末端。结论尚不明确的测序批次，包括 SRR27558939（PacBio，<i>Microcoleus</i>）、SRR35645343（PacBio，一个整合拷贝）、SRR40194066、ERR15660424、SRR33985132 和 SRR38976599。
- **方法（Method）**：使用自定义程序识别同时包含某内部序列及其反向互补序列的读长。末端折返率基于到达末端的读长计算。若折返点位于读长总长度的 45–55% 处（湖水元件为 45–56%），则判定为两半等长。对于生物膜测序批次，依据接头序列推断文库类型。在经 DNase 处理的污水质粒制备样本中，通过与 G+C 含量相近的染色体重叠群（contig）比较来评估富集度。为区分发夹结构与环状结构，盲法分析中采用了一项更严格的计数标准，要求折返必须越过末端反向重复序列并继续返回。该项要求属于探索性分析，而 70% 阈值以及污泥元件中头对头（折返）连接处的检验则均为预先设定的方案。
- **输出（Outputs）**：各元件末端发生折返或具有等长两半的读长计数，以及每个测序批次和对照组的折返率。

</details>

### 证据 2：公共组装序列显示，解离酶在线性元件中普遍存在而在环状近缘元件中罕见，且 CRISPR 间隔序列匹配指向蓝藻为其可能宿主。

为确定该解离酶是否与线性形态相关，研究将这些元件与同样编码该聚合酶的环状近缘元件进行了对比。线性元件通过重叠群两端存在反向重复序列（至少 15 个核苷酸）来识别。在这 53 个线性元件中有 48 个编码该解离酶，但几乎所有环状近缘元件（36 个序列簇中的 35 个；图 1c）均缺失该酶。另一方面，该聚合酶似乎替代了其他复制酶，这间接提示其在复制中发挥作用。在编码解离酶的元件或其环状近缘元件中，几乎从未发现与该聚合酶共存的引物酶或解旋酶；来自伊利湖的一个 7.6 kb 元件中，可识别的基因甚至只有该聚合酶基因和解离酶基因（其宿主未知）。相比之下，10 个缺失该聚合酶的线性近缘元件中有 9 个编码引物酶、解旋酶或复制起始蛋白。为确定可能宿主，随后将这些元件的序列与 CRISPR 间隔序列（spacer）进行了比对。共有 9 个元件与 24 条间隔序列获得高分匹配，且这些间隔序列全部来自蓝藻；而作为诱饵的反向序列仅产生 1 个匹配。此外，<i>Planktothrix</i> 元件还具有与 <i>Planktothrix</i> 染色体相同的碱基修饰特征，这同样指向蓝藻宿主。

> **局限性与注意事项（Limitations）**：组装重叠群末端的反向重复序列并不能证明其为发夹结构。在 169 个不含该聚合酶的序列簇（大多为部分重叠群）中，仅有 60 个编码其他复制酶，低于“若该聚合酶替代此类酶”所预期的 80% 比例。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 代表基因组；Pfam 蛋白家族；PDB90 结构谱
- **输入（Inputs）**：公共基因组与宏基因组组装序列，以及公共测序批次的组装结果。另一组主要由编码该解离酶的部分重叠群构成的数据集。已提交保藏的 <i>Gloeothece verrucosa</i> PCC 7822 的 14 kb 线性元件序列<sup>[[5]](#ref-5)</sup>（CP002204）及 <i>Stanieria</i> PCC 7437 的序列（NC_020052、NC_019766）。来自 204,527 个基因组（GTDB r232 代表基因组以及所有 Cyanobacteriota 和 Planctomycetota 基因组）的 CRISPR 间隔序列。Pfam 38、Pfam 39.0 和 PDB90 结构谱。
- **方法（Method）**：以 50% 序列一致性将聚合酶聚为 571 个簇，并分别统计环状簇与具有末端反向重复序列的簇。包括 DNA 包装基因（末端酶和 FtsK 型 ATP 酶）在内的基因使用 DIAMOND 进行聚类，并利用 HMMER 在 Pfam gathering 阈值下进行注释。在经完整检查的 18 个元件中，对长度至少为 60 个密码子的阅读框检索 Pfam，并辅以 HH-suite，对部分阅读框还使用 ESMFold2 和 Foldseek 进行分析。间隔序列匹配在不超过 60 个核苷酸的范围内打分（匹配 +1，错配 −2）。预先设定的宿主判定标准为：得分至少 28 分、至少涉及两个不同的间隔序列或元件，且匹配数达到诱饵计数的十倍。
- **输出（Outputs）**：每个序列簇的形态（线性、环状或整合态）与基因组成，以及各宿主门的间隔序列匹配计数和诱饵匹配计数。

</details>

### 证据 3：组装得到的末端序列与元件解离酶演化支的一致性高于与聚合酶演化支的一致性，这符合解离酶形成末端的预期。

在公共组装序列中，这些元件的末端具有显著特征：28 个末端中有 15 个以相同的五核苷酸基序起始，而在 3,424 个其他回文末端中仅有 14 个如此。如果每个元件的端粒解离酶像噬菌体 N15 的解离酶那样<sup>[[6]](#ref-6)</sup>在特定回文位点形成这些末端，那么解离酶亲缘关系相近的元件应具有相似的末端（图 3a）。在 23 个元件中，末端序列差异确实随端粒解离酶系统发育树上的距离增大而增加（Spearman 相关系数 rho = 0.52，<i>P</i> = 0.0002–0.001；图 3b）。同样的末端差异与聚合酶系统发育树上距离的相关性则较弱（rho = 0.15，<i>P</i> = 0.04–0.18）。为检验仅凭共同祖先是否就能产生这种模式，研究在聚合酶系统发育树上模拟了对照末端序列。这些对照末端与解离酶树的相关性均值仅为 0.06，远低于真实末端（<i>P</i> = 0.0005；图 3b）。因此，末端序列与解离酶演化支之间的关联经受住了对共同祖先效应的对照检验。

![在示意图中，近缘解离酶预计形成相似的 DNA 末端，而远缘解离酶形成不同的末端；旁侧三个柱状图显示，末端序列差异与解离酶系统发育树距离的相关性（rho 0.52）高于与聚合酶系统发育树距离的相关性（0.15），而模拟对照末端与解离酶树的平均相关性仅为 0.06。](figures/ev-tips-chart.svg)

23 个 DNA 元件的末端序列与端粒解离酶演化支的对应关系比与 DNA 聚合酶演化支更为密切。(a) 如果每种解离酶各自形成其元件的推测发夹末端，则携带近缘解离酶的元件应具有相似的末端。(b) 末端序列差异与解离酶系统发育树上距离的相关性（Spearman rho 0.52）强于与聚合酶树上距离的相关性（0.15）。在聚合酶树上模拟以仅代表共同祖先效应的对照末端，其与解离酶树的平均相关性为 0.06。对于真实末端，在 6 个或 8 个解离酶演化支内部，其与解离酶树的相关性并不显著（在 4 个演化支内部 <i>P</i> = 0.004）。

> **局限性与注意事项（Limitations）**：跨演化支的相关性并不能证明单个解离酶能够识别不同的末端。在剔除远缘解离酶以及来自相关测序批次的两个末端后，末端与解离酶的相关性有所减弱；且移除单个演化支时该相关性也会发生变化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共测序研究的组装序列
- **输入（Inputs）**：来自 21 项公共研究组装序列的 28 个元件末端，以及用于对比的 3,424 个其他回文末端；23 个元件的末端序列、解离酶和聚合酶。
- **方法（Method）**：使用 MAFFT 对蛋白序列进行比对，并用 trimAl 进行修剪（空位阈值 0.6），随后使用 FastTree（LG 模型，Gamma 分布速率）构建系统发育树。采用基于 Spearman 相关性的 Mantel 检验比较末端序列差异与树距离。通过聚合酶演化支内重排、系统发育置换以及聚合酶树上的模拟来评估显著性。该比较及其对照方案均预先设定，而 23 个元件中纳入的其中 4 个属于探索性分析。
- **输出（Outputs）**：每组末端的基序计数，以及每棵系统发育树和元件子集的相关系数及 <i>P</i> 值。

</details>

### 证据 4：序列比对表明，该聚合酶保留了绝大多数催化残基并处于纯化选择之下，这符合有功能酶的特征。

为评估该聚合酶是否具备复制这些元件的能力，研究在来自这些元件及其近缘元件的 570 条序列中检查了其活性位点。尽管该酶属于高度分化的 B 家族聚合酶类群 PolB_SITDG<sup>[[4]](#ref-4)</sup>，但其手掌（palm）结构域和校对外切核酸酶结构域中的绝大多数催化残基在 95–100% 的序列中均高度保守。氨基酸替换也受到显著约束，十对近缘序列的 dN/dS 中位数为 0.18。在结构叠合分析中，两个近缘 Planctomycetota 聚合酶的 AlphaFold 模型与噬菌体 phi29 聚合酶相似（图 4），而三个解离酶的 ESMFold2 模型也同样与端粒解离酶 TelA 和 TelK 相似。总体而言，该聚合酶的保守性为其参与元件复制提供了间接支持。

![预测的 Planctomycetota 聚合酶结构叠合在已解析的噬菌体 phi29 聚合酶结构上，可与后者的主体结构对齐，而该模型的很大一部分区域没有对应结构。](figures/ev-fold-structure.svg)

一种近缘 <i>Planctomycetota</i> 聚合酶经预测与噬菌体 phi29 聚合酶结构相似。该预测模型（橙色，AlphaFold DB A0A225DEG1，第 10–870 位残基，平均 pLDDT 为 91）叠合于已解析的 phi29 结构（灰色，PDB 2PYL A 链）上，共有 515 个残基实现对齐。基于该模型 861 个残基计算的 TM-score 为 0.53，基于参考结构 571 个残基计算的 TM-score 为 0.77。未对齐部分以浅色显示，且模型中有很大一部分区域在参考结构中无对应部分。该聚合酶并非这些元件自身编码的聚合酶。

> **局限性与注意事项（Limitations）**：仅凭序列保守性尚不能证明是该聚合酶而非宿主酶负责复制这些元件。证据最为充分的 <i>Planktothrix</i> 元件中，其解离酶在一个催化残基处存在替换，因此可能没有活性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold 结构模型；Protein Data Bank (PDB)；UniProt 蛋白序列
- **输入（Inputs）**：来自线性、环状、整合态元件以及形态未定重叠群的 570 条聚合酶序列，其中包含用于计算 dN/dS 的十对近缘序列。两个 Planctomycetota 聚合酶（A0A225DEG1 以及缺失大部分外切核酸酶结构域的 A0A5Q3L732）和两个 pipolin 聚合酶（A0A812GNA7、A0A1Y2UG14）的 AlphaFold 模型，以及三个解离酶的 ESMFold2 模型。已解析的 phi29 聚合酶（PDB 2PYL）、TelA（4E0G）和 TelK（2V6E）结构。
- **方法（Method）**：使用 MAFFT 对聚合酶进行多序列比对，并统计外切核酸酶结构域和手掌结构域催化位点的保守性。通过近缘基因间的成对 dN/dS 估算选择压力。使用 TM-align（20220412 版）将预测结构叠合到已解析结构上，并参照 pipolin 和 phi29 聚合酶评估引物合成和链置换特征。
- **输出（Outputs）**：每个催化位点的保守性、每对基因的 dN/dS 值、每个模型的结构叠合结果，以及上述各项特征的存在或缺失情况。

</details>

## 潜在后续研究方向

<i>如果蓝藻中的小型发夹末端 DNA 同时编码 DNA 聚合酶和端粒解离酶……</i>

1. **发夹结构是否使单一聚合酶能够连续复制两条链，而无需滞后链合成？** 如果两条链都不需要以片段形式复制，DNA 复制就可以省去大量机器组件。这些 DNA 几乎从不编码已知的解旋酶或引物酶，而它们的发夹结构将两条链连接成单个环路。聚合酶或许可以独立完成该环路的复制：在远缘同源蛋白中，噬菌体 phi29 聚合酶能够在复制的同时解开双链<sup>[[7]](#ref-7)</sup>，而一种来自细菌可移动遗传元件的聚合酶能够自行合成引物<sup>[[8]](#ref-8)</sup>。这一问题的答案有望揭示是否仅凭两种酶就已足够——聚合酶合成相连的拷贝，再由解离酶将其分离。
2. **这些小型 DNA 是否通过提供末端结构和端粒解离酶，使部分蓝藻染色体转变为线性？** 环状染色体如何演变为线性一直是未解之谜，因为它们必须同时获得端粒及其维持机制。与这些小型 DNA 发生一次重组交换即可同时提供这两者，这或许能够解释蓝藻 <i>Cyanothece</i> 51142 中存在的 430 kb 线性染色体<sup>[[9]](#ref-9)</sup>。在原本就拥有端粒解离酶的 <i>Borrelia</i> 中，一段人工合成的端粒序列即可使环状 DNA 线性化<sup>[[10]](#ref-10)</sup>；而在 <i>Streptomyces</i> 中，质粒很可能在不同菌株之间传递端粒<sup>[[11]](#ref-11)</sup>。在染色体末端附近若发现该聚合酶基因的残迹，将证明这些小型 DNA 曾重塑宿主基因组。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Duchêne et al. 2026, Nature Microbiology. “Latent endogenous giant viruses drive active infection and inheritance in a multicellular algal host.” Integrated *Ectocarpus* phaeoviruses carried DNA polymerase and telomere resolvase genes; nanopore reads reverting sense-to-antisense at a palindromic site suggested hairpin telomeres or replication intermediates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13236599/)
2. <a id="ref-2"></a>Hsieh et al. 2025, Science. “Telomeric transposons are pervasive in linear bacterial genomes.” Identified independently evolved telomeric transposon families in cyanobacteria and *Streptomyces* that move using two transposon ends, likely via transiently bridged telomeres, and have sometimes replaced native telomeres. [Link](https://doi.org/10.1126/science.adp1973)
3. <a id="ref-3"></a>Gagunashvili & Andrésson 2018, BMC Genomics. “Distinctive characters of *Nostoc* genomes in cyanolichens.” Inferred covalently closed hairpin ends on three linear *Nostoc* plasmids from palindromic reads and coverage drops, and suggested that the elements might be phage remnants. [Link](https://doi.org/10.1186/s12864-018-4743-5)
4. <a id="ref-4"></a>Kazlauskas et al. 2020, Nucleic Acids Research. “Diversity and evolution of B-family DNA polymerases.” Clustering of B-family DNA polymerases defined a divergent PolB_SITDG group from cyanobacteria and algae, named for its MotifC, where the first conserved aspartate was replaced by a hydrophobic residue. [Link](https://doi.org/10.1093/nar/gkaa760)
5. <a id="ref-5"></a>Bandyopadhyay et al. 2011, mBio. “Novel Metabolic Attributes of the Genus *Cyanothece*, Comprising a Group of Unicellular Nitrogen-Fixing Cyanobacteria.” Compared six *Cyanothece* genomes and reported three linear elements in strain PCC 7822 (now *Gloeothece verrucosa*), the smallest 14 kb with 13 coding sequences. [Link](https://doi.org/10.1128/mbio.00214-11)
6. <a id="ref-6"></a>Houmel et al. 2025, The EMBO Journal. “Phage-encoded TelN inhibits bacterial Mre11-Rad50 nuclease to protect hairpin telomeres.” Showed that phage N15 resolvase TelN, which forms covalently closed hairpin telomeres, also protects them from *E. coli* Mre11-Rad50 independently of its catalytic activity. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12624138/)
7. <a id="ref-7"></a>Rodríguez et al. 2005, Proceedings of the National Academy of Sciences. “A specific subdomain in φ29 DNA polymerase confers both processivity and strand-displacement capacity.” Deleting one subdomain from phage phi29 DNA polymerase abolished its intrinsic ability to displace a strand during synthesis and drastically reduced its processivity. [Link](https://doi.org/10.1073/pnas.0500597102)
8. <a id="ref-8"></a>Redrejo-Rodríguez et al. 2017, Cell Reports. “Primer-Independent DNA Synthesis by a Family B DNA Polymerase from Self-Replicating Mobile Genetic Elements.” A family B polymerase encoded by pipolins, mobile elements of bacteria and mitochondria, displaced DNA strands and began copying a template without a preexisting primer. [Link](https://doi.org/10.1016/j.celrep.2017.10.039)
9. <a id="ref-9"></a>Welsh et al. 2008, Proceedings of the National Academy of Sciences. “The genome of Cyanothece 51142, a unicellular diazotrophic cyanobacterium important in the marine nitrogen cycle.” The genome of *Cyanothece* sp. ATCC 51142 comprised a large circular chromosome, four small plasmids, and a 430-kb linear chromosome. [Link](https://doi.org/10.1073/pnas.0805418105)
10. <a id="ref-10"></a>Chaconas et al. 2001, The EMBO Journal. “Telomere resolution in the Lyme disease spirochete.” In *Borrelia*, a synthetic 140-bp sequence modeled on a replicated telomere was resolved in vivo and was sufficient to convert a circular replicon to a linear form. [Link](https://doi.org/10.1093/emboj/20.12.3229)
11. <a id="ref-11"></a>Algora-Gallardo et al. 2021, Microbial Genomics. “Bilateral symmetry of linear streptomycete chromosomes.” Among streptomycetes, telomere types were not associated with particular clades and were judged likely to be shared between strains by plasmid-driven horizontal gene transfer. [Link](https://doi.org/10.1099/mgen.0.000692)

## 公开数据来源与 Accession

### <i>Planktothrix</i> 长读长数据

包含该 9.7 kb 元件的 <i>Planktothrix rubescens</i> 培养物的纳米孔测序读长

**公开 Accession**：[`ERR17367011`](https://www.ebi.ac.uk/ena/browser/view/ERR17367011) · [`PRJEB114346`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB114346)

### 其他培养物及湖水样本读长

<i>Brasilonema</i>、<i>Lyngbya</i> 及湖水样本元件的纳米孔测序读长

**公开 Accession**：[`SRR37771149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37771149) · [`SRR36204698`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36204698) · [`ERR15462212`](https://www.ebi.ac.uk/ena/browser/view/ERR15462212)

### 已知发夹结构对照

具有发夹末端的 <i>Agrobacterium</i> 和 <i>Borrelia</i> 长读长数据

**公开 Accession**：[`SRR31799200`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31799200) · [`SRR29384764`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29384764) · [`SRR30117798`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30117798) · [`SRR30117799`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30117799) · [`SRR30117800`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30117800) · [`SRR41407543`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41407543) · [`PRJNA1293716`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1293716)

### 整合拷贝读长

该家族成员一个整合拷贝的 PacBio 测序读长

**公开 Accession**：[`SRR35645343`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35645343)

### 待定 HiFi 元件

编码聚合酶和解离酶的 <i>Microcoleus</i> 元件的 PacBio HiFi 测序读长

**公开 Accession**：[`SRR27558939`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27558939)

### 保藏菌株基因组

<i>Gloeothece verrucosa</i> PCC 7822 和 <i>Stanieria</i> PCC 7437 的线性及环状序列记录

**公开 Accession**：[`CP002204`](https://www.ncbi.nlm.nih.gov/nuccore/CP002204) · [`NC_020052`](https://www.ncbi.nlm.nih.gov/nuccore/NC_020052) · [`NC_019766`](https://www.ncbi.nlm.nih.gov/nuccore/NC_019766)

### 蛋白质结构

AlphaFold 聚合酶模型及已解析的 phi29 聚合酶和端粒解离酶结构

**公开 Accession**：[`A0A225DEG1`](https://www.uniprot.org/uniprotkb/A0A225DEG1) · [`A0A5Q3L732`](https://www.uniprot.org/uniprotkb/A0A5Q3L732) · [`2PYL`](https://www.rcsb.org/structure/2PYL) · [`4E0G`](https://www.rcsb.org/structure/4E0G) · [`2V6E`](https://www.rcsb.org/structure/2V6E)

### 致谢

关于本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#39 — 部分毛霉目霉菌可能遗传了一种裂解为数百个染色体外小分子 DNA 的巨型病毒衍生基因组](../../06-mobile-dna/c039/README.zh.md)** ([English](../../06-mobile-dna/c039/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#307 — 与 A 家族 DNA 聚合酶融合的 Rep 蛋白可能起始可移动遗传元件的滚环复制](../../06-mobile-dna/c307/README.zh.md)** ([English](../../06-mobile-dna/c307/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#141 — 部分纤毛虫 LINE 逆转录转座子可能切除带端粒帽的染色体末端以启动逆转录](../../06-mobile-dna/c141/README.zh.md)** ([English](../../06-mobile-dna/c141/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#231 — 一种 Y1 转座酶可能通过触发蓝藻 GUN4 传感器基因 3′ 端替换而使其发生多样化](../../02-gene-editors/c231/README.zh.md)** ([English](../../02-gene-editors/c231/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 58.5 KB | `76bce7238026933c…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 1.07 MB | `411e5ccdb3955b51…` |
| [`figures/ev-foldback-chart.svg`](./figures/ev-foldback-chart.svg) | 证据/实验配图 | 38.0 KB | `b0b972ed27f91d6c…` |
| [`figures/ev-tips-chart.svg`](./figures/ev-tips-chart.svg) | 证据/实验配图 | 20.5 KB | `e0ec469c5bdf303d…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.2 KB | `31fa29ed51588f6f…` |

</details>

## 学术引用格式

Claude (2026). *Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/247

```bibtex
@misc{cc_247_2026,
  author = {Claude},
  title = {{Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/247}
}
```
