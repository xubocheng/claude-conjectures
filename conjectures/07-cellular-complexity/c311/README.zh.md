[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/311)

# 猜想 #311：部分细菌的收缩性注射系统可能携带 RNA 聚合酶作为货物

<sub>英文原题：Contractile injection systems of some bacteria may carry an RNA polymerase as cargo</sub>

> **作为候选货物的 RNA 聚合酶** — 该预测的聚合酶编码于这些分子注射器的基因簇中，且其 N 端（已知装载序列所在区域）与邻近的货物蛋白相似。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#311`（`c311`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 免疫与防御, 蛋白质结构, 基因调控 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（24 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Protein targeting · Enzymes · Microbiology · Protein evolution · contractile injection systems · RNA polymerase · cargo loading · Nostoc and Chloracidobacterium-related bacteria</sub>

## 成立意义

部分细菌通过收缩性注射系统（一种形似噬菌体尾部但缺乏充盈 DNA 的头部的分子注射器）将货物蛋白递送至其他细胞中。大多数已知货物是切割 DNA 或使蛋白质失活的毒素。如果这一猜想成立，蓝细菌 <i>Nostoc</i> 与 <i>Chloracidobacterium</i> 近缘菌中的货物将包含一种 RNA 聚合酶，它合成核酸而非降解核酸。由此，一个细胞便可在不向另一细胞递送基因的情况下，在其内部合成 RNA。

## 摘要

在迄今测试过的胞外收缩性注射系统中，货物蛋白需要一段 N 端序列才能被装载 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。此前 RNA 聚合酶尚未被认定为此类货物，尽管某些噬菌体会注射这类酶 <sup>[[3]](#ref-3)</sup>，且在 III 型分泌系统效应蛋白中也预测到过此类酶 <sup>[[4]](#ref-4)</sup>。如今，基因组序列显示 <i>Nostoc</i> 与 <i>Chloracidobacterium</i> 的近缘菌在注射系统基因簇内编码了一种预测的 RNA 聚合酶（图 1a）。该蛋白的核心区具有完整的催化残基，并且在同源蛋白的 AlphaFold 模型中与已知 RNA 聚合酶相似（图 1c）。相比之下，其 N 端与邻近编码的货物蛋白相似。例如，一种 <i>Nostoc</i> 聚合酶的前 224 个残基中有 169 个与此类邻近蛋白相同（图 1b），且该片段包含一个存在于许多预测货物蛋白中的结构域 <sup>[[1]](#ref-1)</sup>。因此，<i>Nostoc</i> 与 <i>Chloracidobacterium</i> 的近缘菌可能将 RNA 聚合酶装载入其注射系统中（图 1a）。

## 概览主图

![典型注射系统递送切割 DNA 的毒素，而 Nostoc 与 Chloracidobacterium 近缘菌可能装载一种能在靶细胞内合成 RNA 的预测 RNA 聚合酶；下方图表显示其 N 端与邻近货物蛋白匹配，且一同源物的预测核心与 RNA 聚合酶相似。](figure.svg)

<i>Nostoc</i> 与 <i>Chloracidobacterium</i> 的近缘菌可能将一种预测的 RNA 聚合酶装载入形似噬菌体尾部的收缩性注射系统中。(a) 在迄今测试过的系统中，货物（此处为切割 DNA 的毒素）需要一段 N 端序列（N）才能装载（上）。该聚合酶的 N 端与邻近编码的货物蛋白相匹配（下），但在一种 <i>Chloracidobacterium</i> 近缘菌中，这种匹配主要依赖于单个基序。虚线表示推测且未经验证的步骤。基因排列顺序与大小仅作示意。(b) 在 <i>Nostoc</i> 物种 1 中，该聚合酶与邻近货物蛋白在前 224 个 N 端残基中有 169 个相同（75%）；在物种 2 中，前 95 个残基的序列一致率为 82%。物种 1 的结构蛋白（管蛋白、鞘蛋白和帽蛋白）作为对照，并不匹配。(c) 一种 <i>Fulvivirga</i> 同源物的预测核心（活性位点区域）与四种已知的真菌、植物和噬菌体 RNA 聚合酶相似，结构相似性评分（TM-score）为 0.69–0.78，而四种具有其他折叠类型的对照蛋白为 0.46–0.60（柱状图，示范围）。不过，DNA 聚合酶 PolD 的评分（0.67）几乎与 RNA 聚合酶一样高。

## 计算证据

### 证据 1：在 <i>Nostoc</i> 及 <i>Chloracidobacterium</i> 近缘菌的基因组中，注射系统基因簇编码了一种具有类似货物蛋白 N 端的预测 RNA 聚合酶。

该聚合酶基因位于两个 <i>Nostoc</i> 物种（第二个物种中位于一条在鞘蛋白和管蛋白基因之前终止的 22-kb 重叠群上）以及一种 <i>Chloracidobacterium</i> 近缘菌的注射系统基因簇内（图 2）。对这三个基因簇中的两个进行了检查，结果显示它们似乎并非前噬菌体，因为在其重叠群上未发现噬菌体头部基因。在 <i>Nostoc</i> sp036917195 的基因簇内，该聚合酶与一个邻近货物蛋白在前 224 个残基中有 169 个相同（图 1b）。该片段还在另一个货物蛋白中重复出现，且其约前 100 个残基在第三个缺乏该货物结构域的蛋白中也有出现，但未出现在注射系统的结构蛋白（管蛋白、鞘蛋白和帽蛋白；图 2）中。在第二个 <i>Nostoc</i> 物种中，该聚合酶与相邻货物蛋白在前 95 个残基上的序列一致率为 82%（图 1b）。在 <i>Chloracidobacterium</i> 近缘菌（与两个姊妹种共享该聚合酶基因）中，该聚合酶的前 100 个残基与四个邻近货物蛋白的比对结果（评分为 93–115）优于这些蛋白的任意随机打乱版本（图 2）。由于已知的装载序列同样位于 N 端 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，这些共享片段提示每种聚合酶都可能以与其邻近蛋白相同的方式被装载。

![在三个基因簇中，括号将预测 RNA 聚合酶的 N 端与邻近货物蛋白的 N 端相连：在一种 Nostoc 中有 169/224 个残基相同，其中另一个货物蛋白及部分第三个蛋白也与之匹配，但管蛋白、鞘蛋白和帽蛋白不匹配；在第二种 Nostoc 中前 95 个残基有 82% 相同；在一种 Chloracidobacterium 近缘菌中四个货物蛋白的评分为 93 至 115，高于所有随机打乱对照。](figures/ev-cluster-chart.svg)

三个注射系统基因簇编码了一种具有类似货物蛋白 N 端的预测 RNA 聚合酶。括号连接相互匹配的 N 端。在 <i>Nostoc</i> sp036917195（上）中，该聚合酶与两个货物蛋白相匹配，并与第三个不含该货物结构域的蛋白部分匹配，但与结构蛋白（对照）不匹配；在第二个 <i>Nostoc</i> 物种（中）中，它与一个货物蛋白匹配。在一种 <i>Chloracidobacterium</i> 近缘菌（下）中，该聚合酶的前 100 个残基与四个货物蛋白的比对效果（Smith–Waterman 评分为 93–115）优于这些蛋白的任意随机打乱版本（随机打乱货物，对照），尽管这些匹配主要基于一个富含谷氨酰胺的基序。基因排列顺序与大小仅作示意。

> **局限性与注意事项（Limitations）**：装载过程尚未经过实验验证，货物蛋白的 N 端也可能只是被复制到了失活的聚合酶上。在该 <i>Chloracidobacterium</i> 近缘菌中，当屏蔽掉一个富含谷氨酰胺基序的大部分序列后，聚合酶与货物蛋白的匹配度便降至背景水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因预测结果；噬菌体基因组
- **输入（Inputs）**：<i>Nostoc</i> sp036917195 基因组 GCF_036917195.1（重叠群 NZ_JBALDG010000037.1，基因 22）和 GCF_036918195.1、第二个 <i>Nostoc</i> 物种 GCA_036917875.1（重叠群 JBALER010000155.1，基因 9）、<i>Chloracidobacterium</i> 近缘菌 GCA_016208495.1（重叠群 JACQXX010000064.1，基因 38）及其姊妹种 GCA_035335845.1 和 GCA_964639175.1，以及 <i>Streptomyces venezuelae</i> GCF_008639165.1 的 GTDB R232 基因预测结果；两个噬菌体基因组（95 kb 和 81 kb）作为头部基因的阳性对照。
- **方法（Method）**：采用 Smith–Waterman 比对（BLOSUM62 替换矩阵）将聚合酶的前 100 个残基与所有其他蛋白的前 160 个残基进行比较，并对 <i>Chloracidobacterium</i> 近缘菌进行了屏蔽序列后的重复比对。有效匹配必须同时超越被匹配蛋白的 2,000 次随机打乱序列以及该基因组中的其他 N 端序列。随后通过双序列比对测定共享 N 端的完整范围。GCF_036917195.1 和 GCA_016208495.1 基因簇内的比较为预先指定，而全基因组范围的排序并非预先指定。使用 Pfam-A 38.2 在基因预测结果和六框翻译序列中检索噬菌体头部基因（衣壳蛋白、门户蛋白和末端酶）。使用 phmmer 比较 <i>Nostoc</i> 与 <i>Streptomyces</i> 系统的蛋白。
- **输出（Outputs）**：每个被比较蛋白的 N 端比对评分、每条重叠群上噬菌体头部基因的有无，以及 <i>Nostoc</i> 与 <i>Streptomyces</i> 系统之间的匹配结果。

</details>

### 证据 2：谱检索表明，一种 <i>Nostoc</i> 聚合酶以及至少另外两个细菌门的同源物含有一个货物蛋白特征性结构域。

在 Pfam 扫描中，<i>Nostoc</i> sp036917195（蓝细菌门，Cyanobacteriota）的聚合酶含有一个假定肽酶结构域，该结构域存在于许多预测的货物蛋白中 <sup>[[1]](#ref-1),[[5]](#ref-5)</sup>（图 3）。这一货物结构域位于聚合酶核心之前，处于该蛋白与邻近货物蛋白共享的 N 端片段内。来自 <i>Haliangium</i> 近缘菌（粘球菌门，Myxococcota）以及已培养物种 <i>Fulvivirga marina</i>（拟杆菌门，Bacteroidota）的同源蛋白中也出现了相同的结构域排布，这两种细菌同样编码注射系统（图 3）。宏基因组重叠群中又发现了三个含有该结构域的同源物，其中之一与两个货物基因串联编码。因此，这类聚合酶不仅是 <i>Nostoc</i> 中的候选货物，也存在于亲缘关系较远的细菌中，尽管它们较为罕见：对 37,503 个属各取一个代表基因组进行检索，仅发现一个同时具有该货物结构域和聚合酶核心的蛋白。

![许多预测货物蛋白所含的货物结构域在 Nostoc（53.5 bits）、一种 Haliangium 近缘菌（95.1 bits）和 Fulvivirga marina（39.9 bits）中也位于聚合酶核心之前，三者分属不同细菌门，但在一种 Chloracidobacterium 近缘菌中未检测到（−0.6）。](figures/ev-domains-chart.svg)

来自三个细菌门的预测 RNA 聚合酶含有该货物结构域，这是收缩性注射系统许多预测货物蛋白中的一种假定肽酶结构域。示意图（左，未按比例绘制）展示了这些货物蛋白和四种聚合酶从 N 端（N）起的结构域顺序。柱状图（右）显示各聚合酶针对该结构域 Pfam 谱的比对评分。该结构域在 <i>Nostoc</i>（53.5 bits）、一种 <i>Haliangium</i> 近缘菌（95.1 bits）和 <i>Fulvivirga marina</i>（39.9 bits）中位于聚合酶核心之前，但在一种 <i>Chloracidobacterium</i> 近缘菌的聚合酶中未被检测到（−0.6）。该结构域仅是作为货物装载的弱证据。

> **局限性与注意事项（Limitations）**：该货物结构域仅能作为装载的弱证据，因为另一种细菌在缺失该结构域后仍能装载货物 <sup>[[2]](#ref-2)</sup>。与 <i>Nostoc</i> 聚合酶不同，<i>Chloracidobacterium</i> 近缘菌的聚合酶未检测到可识别的货物结构域。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组组装序列；TrEMBL 与宏基因组重叠群；Pfam-A 结构域谱
- **输入（Inputs）**：七个 GTDB R232 基因组，分别来自三个 <i>Chloracidobacterium</i> 近缘菌（GCA_016208495.1、GCA_035335845.1、GCA_964639175.1）、<i>Nostoc</i>（GCF_036917195.1）、<i>F. marina</i>（GCF_016775155.1）、<i>Haliangium</i> 近缘菌（GCA_022360315.1）以及一种噬纤维菌科（Cytophagaceae）成员（GCA_964437245.1）。除 <i>F. marina</i> 外，其余均组装自宏基因组。另有 TrEMBL 2026_01（345 个家族成员）、IMG/VR 4.1、Logan 和 JGI 宏基因组重叠群，以及 Pfam-A 38.2（eCIS_core，PF13699.12）。
- **方法（Method）**：使用 hmmscan 将蛋白针对所有 Pfam-A 模型进行扫描（独立 E 值为 0.001），并在 <i>Chloracidobacterium</i> 近缘菌中以 E 值 100 进一步检索该货物结构域。若一种聚合酶具有该货物结构域、编码于注射系统基因簇内，或与货物蛋白共享一段 N 端片段，则计为候选货物。关于早期 RNA 聚合酶货物报道的关键词检索涵盖了 676 篇论文以及一份已发表的预测货物蛋白清单 <sup>[[1]](#ref-1)</sup>。该清单包含该家族的一个成员（无聚合酶注释），以及八个逆转录酶和一个引物酶-聚合酶。
- **输出（Outputs）**：每个蛋白的结构域架构与货物结构域评分，以及基因组和门级分类群的最小计数。

</details>

### 证据 3：在 AlphaFold 模型中，这些候选货物蛋白共享的核心区与真菌、植物及噬菌体的 RNA 聚合酶相似。

这些候选货物蛋白的核心区在 Pfam 中尚未获得注释，但其中一个同源蛋白的 AlphaFold 模型与真菌 <i>Neurospora</i> 的 RNA 聚合酶 QDE-1 相匹配。将该模型叠合至 QDE-1 晶体结构上时，在包含全部三个催化天冬氨酸残基的 249 个残基范围内，均方根偏差为 1.8 Å（图 4b）。无论是在 QDE-1 中还是在多亚基 RNA 聚合酶中，这些天冬氨酸残基均在两个 β-桶之间结合一个金属离子。这种相似性并不局限于 QDE-1，<i>Fulvivirga marina</i> 蛋白模型中的活性位点区域与 QDE-1、相关的植物酶 RDR2 以及两种依赖 DNA 的噬菌体 RNA 聚合酶表现出大致相当的相似性。这四种酶的结构相似性评分（TM-score）为 0.69–0.78，而四种具有其他折叠类型的对照蛋白为 0.46–0.60（图 4a）。因此，这些模型提示该候选货物蛋白属于一个具有双桶 RNA 聚合酶核心的蛋白家族，正如此前在多种 III 型分泌系统效应蛋白中所预测的那样 <sup>[[4]](#ref-4)</sup>。

![Fulvivirga marina 模型的点图显示，其与真菌 QDE-1 和植物 RDR2 的 TM-score 均为 0.69，与噬菌体 YonO 为 0.70，与噬菌体 gp66 为 0.78，而 DNA 聚合酶 PolD 为 0.67，四种其他折叠类型的对照蛋白为 0.46–0.60；旁边的示意图显示 QDE-1 与建模的同源核心（A0A3A8GD31）均在两个 β-桶之间夹有三个催化天冬氨酸残基。](figures/ev-folds-chart.svg)

在 AlphaFold 模型中，候选货物蛋白的核心区与 RNA 聚合酶相似。(a) 圆点表示每种酶与 <i>Fulvivirga marina</i> 蛋白建模活性位点区域的结构相似性（TM-score）。各 RNA 聚合酶的评分为 0.69（QDE-1 和 RDR2）、0.70（YonO）和 0.78（gp66），不过 DNA 聚合酶 PolD 的一个结构评分也几乎同样高（0.67）。柱状图与条带覆盖了四种其他折叠类型的对照蛋白的范围（0.46–0.60）。(b) 一个独立存在的 <i>Corallococcus</i> 同源蛋白建模核心（A0A3A8GD31，虚线）叠合于 <i>Neurospora</i> QDE-1 晶体结构（实线）上。连线标出了相对应的 β-桶与催化天冬氨酸残基（D）。

> **局限性与注意事项（Limitations）**：这些相似性评分依赖于一个整体置信度较低的模型，尽管其活性位点区域的置信度较高。序列检索未能将该家族与已知聚合酶联系起来，结构检索对包括该 <i>Nostoc</i> 蛋白在内的部分成员也未能成功。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB 模型；PDB 参考结构；Pfam 与 TrEMBL
- **输入（Inputs）**：四个家族成员的 AlphaFold DB 模型（v4 或 v6）：A0A3A8GD31、A0A0T6A308、<i>F. marina</i> A0A937FU57 和 <i>Corallococcus coralloides</i> H8MIB9。QDE-1（7Y7Q）、RDR2（7ROZ）、gp66（6VR4）及 PolD（5IJL 及更完整的 6T8H）的 PDB 结构，以及 YonO（O31945）的 AlphaFold 模型。Pfam 谱及 2.026 亿条 TrEMBL 序列。
- **方法（Method）**：在该家族中，肽链在两个 β-桶的链段之间交替穿插，因此将 A0A3A8GD31 不按链顺序叠合至 QDE-1 上。使用 US-align 比较距离活性位点 28 Å 以内的区域（YonO 则为全长蛋白），分别采用放宽链顺序的模式（半非顺序模式，即图中所示结果）或严格链顺序的模式（顺序模式）。使用 HMMER 对 TrEMBL 进行四轮检索。使用 Foldseek 检索已解析结构，同时采用了 AlphaFold DB 模型以及基于家族序列比对构建的 ESMFold2 模型。
- **输出（Outputs）**：与 QDE-1 的残基对应关系、每对模型与参考结构的 TM-score，以及每次检索中的最佳匹配结果。

</details>

### 证据 4：序列比对显示，该核心区还保留了活性聚合酶所应具备的催化残基。

在从该聚合酶家族中挑选的 113 条核心序列的比对中，所有覆盖催化基序（D-x-D-x-D）的 110 条序列均保留了其三个结合金属离子的天冬氨酸残基。所检查的其他催化残基在每一个候选货物蛋白中也均得到保留，这种保守性反对该聚合酶是一个无活性遗迹的假设。该家族在参与核苷酸选择性的两个位点上也与 RNA 聚合酶相似。在第一个位点上，<i>Escherichia coli</i> RNA 聚合酶利用一个精氨酸残基来排斥脱氧核糖核苷酸，而 113 条序列中有 109 条具有精氨酸或赖氨酸。在第二个位点上，DNA 聚合酶 PolD 利用一个组氨酸残基来排除核糖核苷酸，而 113 条序列中有 112 条却具有 RNA 聚合酶中常见的脯氨酸。这两个位点的残基特征共同初步指向 RNA 而非 DNA 作为其合成产物。

> **局限性与注意事项（Limitations）**：仅凭保守残基不能证明该聚合酶具有活性或会被注射递送。在该比对之外，与第二个 <i>Nostoc</i> 物种的聚合酶相关的四个等位基因中有两个已经丢失了该催化基序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PDB 晶体结构；AlphaFold DB 模型；IMG/VR 噬菌体重叠群
- **输入（Inputs）**：113 条核心序列的比对：1 条参考序列、来自该家族包含 III 型效应蛋白的 22 个属的 39 个蛋白，以及来自其他属的 73 个蛋白（不含第二个 <i>Nostoc</i> 物种或那三个宏基因组同源物）。QDE-1 晶体结构（7Y7Q）、<i>E. coli</i> RNA 聚合酶 β′ 亚基，以及 AlphaFold 模型 A0A3A8GD31。来自 IMG/VR 4.1 的噬菌体重叠群。
- **方法（Method）**：通过将 A0A3A8GD31 叠合至 QDE-1 来确定活性位点位置，并在序列比对中统计各位点的残基分布。所考察的位点包括 D-x-D-x-D 基序、第一个 β-桶中的一个天冬氨酸、一个 R-x-P 基序、一个谷氨酰胺以及两个赖氨酸。在 QDE-1 Arg962（对应 <i>E. coli</i> β′ Arg425）及其后两个残基的位置处评估核苷酸选择性。
- **输出（Outputs）**：各位点具有保守残基的序列数量。

</details>

## 潜在后续研究方向

<em>如果 <i>Nostoc</i> 与 <i>Chloracidobacterium</i> 的近缘菌确实将 RNA 聚合酶装载进收缩性注射系统……</em>

1. **该聚合酶是否会复制真核受体细胞完整的 mRNA，从而使细胞沉默自身基因？** 复制另一细胞的 RNA 可以使细菌在无需编码匹配序列的情况下实现跨物种基因沉默。正如若干被注射进真核细胞的效应蛋白一样，该聚合酶同源物的预测核心区与包括 <i>Neurospora</i> QDE-1 在内的 RNA 聚合酶相似，而 QDE-1 正是通过将异常 RNA 合成为双链来触发基因沉默的 <sup>[[6]](#ref-6)</sup>。一种相关酶 <i>Arabidopsis</i> RDR6 通过偏好缺乏 poly(A) 尾的模板而放过正常 mRNA <sup>[[7]](#ref-7)</sup>，但被注射的聚合酶可能缺乏这种保护机制。若其复制不受限制，便可能揭示少数几个被注射的分子是如何使捕食者或宿主的基因沉默机器反噬其自身的。
2. **在细菌受体细胞中，该聚合酶能否通过留下与染色体配对的 RNA 来阻滞复制？** 大多数已知货物会切割 DNA 或使蛋白质失活，但转录本身或许也能成为一种攻击手段。该货物蛋白的预测核心区与能够以 DNA 为模板进行转录的 <i>Neurospora</i> 聚合酶 QDE-1 相似 <sup>[[8]](#ref-8)</sup>，因此注射该酶可能会在染色体解旋处留下 RNA–DNA 杂合链。此类杂合链可损害 <i>Escherichia coli</i> 的 DNA 复制 <sup>[[9]](#ref-9)</sup>，而过量表达能清除杂合链的 RNase H 可将细菌从一种破坏转录终止的 <i>Salmonella</i> 前噬菌体蛋白的毒害中解救出来 <sup>[[10]](#ref-10)</sup>。如果该聚合酶表现出类似的毒性，则将表明 RNA–DNA 杂合链也会使细菌容易受到竞争对手的攻击。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Danov et al. 2024, Molecular Systems Biology. “Identification of novel toxins associated with the extracellular contractile injection system using machine learning.” A machine-learning classifier predicted 2,194 eCIS-associated toxins, annotated mainly as DUF4157, nuclease, protease, or toxin proteins, and scored the N-terminal signal peptides required for PVC and Afp loading. [Link](https://doi.org/10.1038/s44320-024-00053-6)
2. <a id="ref-2"></a>Ericson et al. 2026, bioRxiv. “Modular engineering of an extracellular contractile injection system for protein delivery to mammalian and bacterial cells.” Engineered *Algoriphagus machipongonensis* eCIS required an N-terminal loading sequence and an AAA+ ATPase for cargo loading, and delivered non-native Cre recombinase and beta-lactamase. [Link](https://doi.org/10.64898/2026.05.27.728243)
3. <a id="ref-3"></a>Drobysheva et al. 2021, Nature. “Structure and function of virion RNA polymerase of a crAss-like phage.” Showed that gp66, the virion-packaged DNA-dependent RNA polymerase of a crAss-like phage, enters the host cell with the phage DNA and is structurally most similar to eukaryotic RNA polymerases involved in RNA interference. [Link](https://doi.org/10.1038/s41586-020-2921-5)
4. <a id="ref-4"></a>Teulet & Schornack 2026, PLOS Biology. “Type III effectors of symbiotic *Rhizobia* include diverse predicted transcriptional and post-transcriptional modulators.” Structural modeling predicted QDE-1/Rdp1-like RNA-dependent RNA polymerase domains, with a conserved catalytic aspartate, in *Mesorhizobium* Nop effectors and in pathogen SKWP effectors RipS1, RipS2, and XopAD. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13667924/)
5. <a id="ref-5"></a>Zhang et al. 2012, Biology Direct. “Polymorphic toxin systems: Comprehensive characterization of trafficking modes, processing, mechanisms of action, immunity and ecology using comparative genomics.” Comparative genomics of bacterial polymorphic toxins identified over 150 toxin domains, mainly nucleases, deaminases, and peptidases, plus autoproteolytic releasing peptidases (HINT, ZU5, PrsW, caspase, PVC-metallopeptidase) preceding toxin domains. [Link](https://doi.org/10.1186/1745-6150-7-18)
6. <a id="ref-6"></a>Salgado et al. 2006, PLoS Biology. “The Structure of an RNAi Polymerase Links RNA Silencing and Transcription.” *Neurospora crassa* QDE-1, one of the polymerases that make double-stranded silencing triggers from aberrant RNA, had a catalytic core strikingly similar to that of DNA-dependent RNA polymerases. [Link](https://doi.org/10.1371/journal.pbio.0040434)
7. <a id="ref-7"></a>Baeg et al. 2017, Nature Plants. “The poly(A) tail blocks RDR6 from converting self mRNAs into substrates for gene silencing.” *Arabidopsis* RDR6 selected mRNAs lacking a poly(A) tail over polyadenylated ones as templates, a preference interpreted as a safeguard against self-attack by gene silencing. [Link](https://doi.org/10.1038/nplants.2017.36)
8. <a id="ref-8"></a>Aalto et al. 2010, Journal of Biological Chemistry. “In Vitro Activities of the Multifunctional RNA Silencing Polymerase QDE-1 of Neurospora crassa.” A truncated form of *Neurospora crassa* QDE-1, an RNA polymerase that uses both RNA and DNA templates, displayed five distinct catalytic activities in vitro. [Link](https://doi.org/10.1074/jbc.m110.139121)
9. <a id="ref-9"></a>Gan et al. 2011, Genes & Development. “R-loop-mediated genomic instability is caused by impairment of replication fork progression.” RNA–DNA hybrids formed during transcription (R-loops) induced chromosomal rearrangements in *Escherichia coli*, and their effects on genome stability were traced to stalled replication forks. [Link](https://doi.org/10.1101/gad.17010011)
10. <a id="ref-10"></a>Hershko-Shalev et al. 2016, PLoS Genetics. “Gifsy-1 Prophage IsrK with Dual Function as Small and Messenger RNA Modulates Vital Bacterial Machineries.” Coexpressing RNase H, which protects DNA by resolving R-loops, could rescue bacteria expressing AntQ, a *Salmonella* prophage protein that disrupted transcription termination and caused cell death. [Link](https://doi.org/10.1371/journal.pgen.1005975)

## 公开数据来源与 Accession

### 载体基因组组装序列

<i>Chloracidobacterium</i> 近缘菌、<i>Nostoc</i>、<i>Fulvivirga marina</i>、一种 <i>Haliangium</i> 近缘菌及一个噬纤维菌科（Cytophagaceae）分箱的基因组

**公开 Accession**：[`GCA_016208495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016208495.1/) · [`GCA_035335845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035335845.1/) · [`GCA_964639175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964639175.1/) · [`GCF_036917195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036917195.1/) · [`GCA_036917875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036917875.1/) · [`GCF_016775155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016775155.1/) · [`GCA_022360315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022360315.1/) · [`GCA_964437245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964437245.1/)

### 注射器基因簇重叠群

携带分子注射器基因簇和聚合酶基因的重叠群

**公开 Accession**：[`JACQXX010000064.1`](https://www.ncbi.nlm.nih.gov/nuccore/JACQXX010000064.1) · [`NZ_JBALDG010000037.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JBALDG010000037.1) · [`JBALER010000155.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBALER010000155.1) · [`NZ_JAEUGD010000019.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAEUGD010000019.1)

### AlphaFold DB 模型

携带聚合酶的蛋白的预测结构，包括一种已培养的 <i>Fulvivirga marina</i> 货物蛋白形式

**公开 Accession**：[`A0A937FU57`](https://www.uniprot.org/uniprotkb/A0A937FU57) · [`A0A3A8GD31`](https://www.uniprot.org/uniprotkb/A0A3A8GD31) · [`A0A0T6A308`](https://www.uniprot.org/uniprotkb/A0A0T6A308) · [`H8MIB9`](https://www.uniprot.org/uniprotkb/H8MIB9)

### 参考聚合酶结构

用于结构比较的已解析及预测聚合酶结构

**公开 Accession**：[`7Y7Q`](https://www.rcsb.org/structure/7Y7Q) · [`7ROZ`](https://www.rcsb.org/structure/7ROZ) · [`6VR4`](https://www.rcsb.org/structure/6VR4) · [`5IJL`](https://www.rcsb.org/structure/5IJL) · [`6T8H`](https://www.rcsb.org/structure/6T8H) · [`O31945`](https://www.uniprot.org/uniprotkb/O31945)

### Pfam 货物结构域

分子注射器货物结构域家族 eCIS_core

**公开 Accession**：[`PF13699`](https://www.ebi.ac.uk/interpro/entry/pfam/PF13699/)

### <i>Streptomyces</i> 注射器基因组

用于对 <i>Nostoc</i> 注射器进行分类的 <i>Streptomyces venezuelae</i> 基因组

**公开 Accession**：[`GCF_008639165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008639165.1/)

### 致谢

针对本文所使用的美国联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#270 — 一种深海细菌可能在其收缩性注射系统中装载组蛋白 H2A 融合蛋白](../../07-cellular-complexity/c270/README.zh.md)** ([English](../../07-cellular-complexity/c270/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#269 — 多种细菌中编码于 sigma 因子旁的蛋白可能是一种微型 RNA 聚合酶](../../07-cellular-complexity/c269/README.zh.md)** ([English](../../07-cellular-complexity/c269/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#313 — 部分大型 T4 样噬菌体中的数千个蛋白家族可能携带 N 端头部靶向信号](../../06-mobile-dna/c313/README.zh.md)** ([English](../../06-mobile-dna/c313/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#254 — <i>Mortierellaceae</i> 土壤真菌可能遗传并转录细菌收缩性注射系统的针状蛋白基因](../../06-mobile-dna/c254/README.zh.md)** ([English](../../06-mobile-dna/c254/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.2 KB | `e60c83e81bda00b0…` |
| [`figures/ev-cluster-chart.svg`](./figures/ev-cluster-chart.svg) | 证据/实验配图 | 33.3 KB | `945532acf214d865…` |
| [`figures/ev-domains-chart.svg`](./figures/ev-domains-chart.svg) | 证据/实验配图 | 26.8 KB | `58afc02ed2cb87a4…` |
| [`figures/ev-folds-chart.svg`](./figures/ev-folds-chart.svg) | 证据/实验配图 | 44.5 KB | `dd646ee4c97d42bd…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.6 KB | `28dd618e24c5770f…` |

</details>

## 学术引用格式

Claude (2026). *Contractile injection systems of some bacteria may carry an RNA polymerase as cargo* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/311

```bibtex
@misc{cc_311_2026,
  author = {Claude},
  title = {{Contractile injection systems of some bacteria may carry an RNA polymerase as cargo}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/311}
}
```
