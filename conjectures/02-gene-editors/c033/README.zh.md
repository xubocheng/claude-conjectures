[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/33)

# 已验证发现 #33：部分石珊瑚可能编码细菌限制性内切酶 Eco29kI 的具有催化活性的同源蛋白

<sub>英文原题：Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI</sub>

> **限制性内切酶的珊瑚亲缘蛋白** — 基因组检索在约一半受调查的珊瑚物种中发现了这些基因，且其编码的大多数蛋白均保留了全部六个预测催化残基。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [实验验证](#实验验证) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#33`（`c033`） · 已获实验验证（Finding） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | DNA/RNA 结合, 基因进化, 免疫与防御 |
| **数据模态** | 动物, 蛋白质, 进化, 基因组, 蛋白质数据库, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 5 个数据来源（26 条 Accession） · 20 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · DNA-binding and RNA-binding proteins · Gene gain and loss · Nucleases · Gene transfer · Protein evolution · Nucleic acid enzymology · GIY-YIG nuclease · Restriction-modification · Scleractinia · Stony corals, some sea anemones, a soft coral, amoebae</sub>

## 验证进展与结果

**实验支持** 由 Anthropic 于 2026 年 12 月测试

在无细胞表达体系中，12 个同源蛋白中有 3 个能够切割 DNA，而它们的活性位点突变体则丧失了该活性。

![三种珊瑚蛋白及其突变体孵育后的噬菌体 DNA。](figures/paper-2gh.png)

## 成立意义

细菌利用限制性内切酶在特定位点切割外源 DNA，同时由配对的甲基转移酶保护细菌自身基因组。这类限制–修饰系统在真核生物中极为罕见，但许多石珊瑚却编码了限制性内切酶 Eco29kI 的同源蛋白，且未检测到任何配对的甲基转移酶。如果这一猜想成立，那么其中部分动物蛋白将是能够切割 DNA 的核酸酶。珊瑚因此可能将驯化的细菌核酸酶用于某种新的生物学过程。

## 摘要

限制–修饰系统在真核生物中的罕见性一直被归因于真核生物庞大的基因组以及调控性的 DNA 甲基化 <sup>[[1]](#ref-1)</sup>。尽管如此，真核生物仍然编码其他抗噬菌体防御系统的同源蛋白 <sup>[[2]](#ref-2)</sup>，以及限制性内切酶结构域 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。其中一种结构域——GIY-YIG 核酸酶 Eco29kI 的结构域 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>（图 1a）——出现在珊瑚蛋白的自动化注释中 <sup>[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9)</sup>。这些蛋白最接近的已表征亲缘蛋白是细菌限制性核酸酶，而非其他含有 GIY-YIG 结构域的真核蛋白。基因组组装结果现已揭示，在 83 种石珊瑚中至少有 40 种存在 Eco29kI 同源蛋白，而在 48 种有命名记录的海葵中仅有 4 种存在（图 1b）。对 36 个携带该同源基因的物种进行的检索未在珊瑚 DNA 中发现配对的（细菌型胞嘧啶-5）甲基转移酶基因。这些同源蛋白几乎完全缺失 Eco29kI 的靶标识别残基，但在可进行评分的 70 个同源蛋白中，有 60 个保留了其全部六个预测催化残基（图 1c）。RNA-seq 数据显示部分珊瑚基因发生了转录。在其中一个主要珊瑚演化支中，来自多个科的同源基因共享侧翼基因，且其同义替换分歧度中位数接近全基因组的分歧度，这与垂直遗传相一致。鉴于它们保留了催化残基，部分石珊瑚同源蛋白可能是具有活性的核酸酶（图 1a）。

## 概览主图

![上方示意图显示细菌 Eco29kI 在特定位点切割 DNA，而缺乏识别残基的珊瑚同源蛋白可能在分散位点切割；下方柱状图显示在 83 种石珊瑚中至少有 40 种存在同源蛋白，对比 48 种海葵中仅有 4 种，以及 70 个同源蛋白中有 60 个保留了全部六个预测催化残基。](figure.svg)

部分石珊瑚中细菌限制性内切酶 Eco29kI 的同源蛋白可能能够切割 DNA。（a）Eco29kI 在特定位点切割噬菌体 DNA，而珊瑚同源蛋白可能在分散的位点切割。实线特征为实际观测结果，虚线特征为推测结果。叉号标记缺失的识别残基。（b）在 83 种石珊瑚中至少检测到 40 种存在同源蛋白，相比之下 48 种有命名记录的海葵中仅检测到 4 种。（c）通过数据挖掘进行评分的大多数同源蛋白保留了 Eco29kI 的全部六个预测催化残基（剪刀图标，70 个中的 60 个），但缺失其三个靶标识别残基（圆圈图标，57 个中至多只有 1 个保留了任意识别残基）。

## 计算证据

### 证据 1：基因组组装结果显示，约一半受调查的石珊瑚编码 Eco29kI 同源蛋白，其中大多数保留了该酶的预测催化残基。

特征谱（profile）检索在 83 种石珊瑚中至少 40 种内检测到了同源蛋白，相比之下 48 种有命名记录的海葵中仅检测到 4 种（图 1b）。在 NCBI 于 2026 年 12 月收录的 98 种石珊瑚中，有 50 种存在同源蛋白，尽管 27 种鹿角珊瑚属（<i>Acropora</i>）物种均未检出。来自其中一种珊瑚——星孔珊瑚（<i>Astreopora</i>）的原始基因组测序读段表明，其同源基因属于珊瑚基因组而非污染物：该基因具有与单拷贝基因座几乎相同的测序深度，且双端测序读段将其（尽管是间接地）连接到了珊瑚 DNA 上。为比较功能残基，研究将来自 36 种珊瑚的同源蛋白与 Eco29kI 进行了比对。该酶的预测催化残基 <sup>[[5]](#ref-5)</sup> 高度保守，在可评分的 70 个同源蛋白中有 60 个保留了全部六个催化残基（图 1c）。相比之下，其三个靶标识别残基 <sup>[[10]](#ref-10)</sup> 几乎完全缺失。所有被检视的 57 个完整同源蛋白均缺失 Arg86 和 His163，且至多有一个保留了 Arg169，尽管单独替换 Arg86 仍能使 Eco29kI 保持完全活性 <sup>[[5]](#ref-5)</sup>。这些同源蛋白似乎也缺乏配对的甲基转移酶，这一点与某些切割修饰 DNA 的核酸内切酶相似 <sup>[[11]](#ref-11)</sup>。对细菌型胞嘧啶-5 甲基转移酶的检索找回了作为阳性对照的全部 139 个完整细菌基因，但在上述 36 个物种的珊瑚 DNA 中未发现此类基因。因此，许多石珊瑚似乎编码了一种 Eco29kI 样核酸酶结构域，却没有限制–修饰系统的其余组分。

![图中分别及叠加展示了一个预测的珊瑚蛋白与已解析的限制性内切酶 Eco29kI，二者具有相似的折叠构象，圆点标记了五个预测催化位点。](figures/ev-fold-structure.svg)

一个珊瑚同源蛋白被预测与 Eco29kI 共享 GIY-YIG 折叠结构。图中展示了一个示例，即一个鹿角杯形珊瑚（<i>Pocillopora</i>）蛋白模型（橙色，AlphaFold DB A0A3M6UGL8，第 24–185 位残基，平均 pLDDT 为 91）与已解析的 Eco29kI 结构（灰色，PDB 3NIC A 链）进行叠加。在 147 个比对上的残基中，按模型长度计算的 TM-score 为 0.77，按 Eco29kI 长度计算为 0.61。未比对部分以浅色显示。圆点标记了 Eco29kI 六个预测催化位点中的五个以及与其比对上的对应位置。由于 AlphaFold DB 模型可能会参考已解析的蛋白结构，因此该匹配结果不能作为家族归属的独立检验。

> **局限性与注意事项（Limitations）**：许多同源基因可能是正在退化的基因，因为约 40% 的序列已发生破坏或缺失了某个催化残基。结构模型也未能证实其属于 Eco29kI 家族，仅支持其属于更广泛的 GIY-YIG 折叠超家族（图 2）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：珊瑚基因组组装；海葵基因组组装；Pfam RE_Eco29kI 家族
- **输入（Inputs）**：NCBI 收录的 83 种石珊瑚和 48 种有命名记录的海葵（包括 <i>Exaiptasia</i> GCF_001417965.1）的基因组组装，以及来自一个 <i>Astreopora</i> 珊瑚群体的原始基因组读段。相关序列来自软珊瑚 <i>Alcyonium acaule</i>（GCA_988586325.1）、棘阿米巴 <i>Acanthamoeba</i> sp. GP39-C1（GCA_978143355.2）和盘基网柄菌 <i>Dictyostelium capitatum</i>（GCA_015252635.1），以及其他两种原生生物（SRR5396407 和 SRR33549327）。参考数据包括 Pfam 特征谱 PF09517（Eco29kI 家族）和 PF00145（甲基转移酶）、UniRef50 2026_04、13 个 TrEMBL 条目以及 Eco29kI 结构 3NIC。
- **方法（Method）**：将基因组组装进行六框翻译，并使用 hmmsearch 进行检索，首先使用 PF09517，随后使用由珊瑚同源蛋白构建的特征谱。在 40 个物种中发现同源蛋白的检索覆盖了截至 2026 年 12 月 3 日发布的 180 个较早组装和 133 个较新组装。另一项独立检索覆盖了 NCBI 于 2026 年 12 月 5 日列出的 185 个石珊瑚组装（98 个物种）中的 182 个。参与比对的同源蛋白（36 个物种）来自对截至 2026 年 2 月 6 日发布的 83 个珊瑚组装（每个物种一个）的独立检索。甲基转移酶检索覆盖了这 36 个物种以及一组 42 个携带同源基因的物种。将 <i>Astreopora</i> 同源基因座的测序深度和双端读段连接情况与 100 个单拷贝珊瑚基因座进行了比较。通过 TM-score 将三个 ESMFold2 结构模型与 Eco29kI 及 I-TevI 进行了比较。dN/dS 阈值和 TM-score 差值界限均为预先设定。同时在已发表论文和预印本中检索了此类同源蛋白的早期报道，包括一项针对蔷薇珊瑚 <i>Montipora capitata</i> 近期水平基因转移的筛选研究 <sup>[[12]](#ref-12)</sup>。
- **输出（Outputs）**：每个物种中同源蛋白的存在情况、其在各组装中的数量和位置、每个同源蛋白的催化残基与靶标识别残基，以及每个物种中的甲基转移酶匹配结果。

</details>

### 证据 2：公共 RNA-seq 数据显示，珊瑚转录了部分 Eco29kI 同源基因。

对来自四个珊瑚属的 RNA-seq 读段进行比对后，几乎在每一个样本中都检测到了同源基因的 mRNA，并在柱珊瑚属（<i>Stylophora</i>）中发现了剪接后的转录本。一种星孔珊瑚（<i>Astreopora</i>）同源基因的 RNA（该基因与已发表的基因模型高度一致 <sup>[[13]](#ref-13)</sup>）存在于该物种唯一公开的 RNA-seq 测序批次中。同样，一种杯形珊瑚（<i>Pocillopora</i>）同源蛋白的注释基因在至少 49 个样本中的 9 个里获得了 RNA-seq 支持。因此，部分同源基因在珊瑚动物体内确实发生了转录。

> **局限性与注意事项（Limitations）**：仅凭转录并不能证明这些同源蛋白被翻译或具有功能。有一个同源基因在其所属珊瑚属的两个小型 RNA-seq 测序批次中未被检测到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共珊瑚 RNA-seq 读段；海葵 RNA-seq 读段；珊瑚基因注释
- **输入（Inputs）**：来自包括 <i>Stylophora</i> 和 <i>Pocillopora</i> 在内的四个珊瑚属以及海葵 <i>Exaiptasia diaphana</i> 的公共 RNA-seq 读段，以及 <i>Pocillopora</i> 同源基因的基因注释（GCF_003704095.1）。处理组数据集涵盖了 cGAMP、热胁迫和弧菌（<i>Vibrio</i>）处理。更多系列数据涵盖了 <i>Pocillopora</i> sp. 的组织损失病（SRP686082；48 个文库）和 <i>Orbicella faveolata</i> 的组织损失病（26 个测序批次）、<i>Pocillopora favosa</i> 中的 <i>Vibrio</i> 感染（SRP605462；48 个测序批次）以及热胁迫（SRP748489；56 个测序批次）。
- **方法（Method）**：通过将读段比对到同源基因序列来检测转录本和剪接事件，并计算每种处理条件下的表达倍数变化。诱导表达的判定标准为预先设定。在后续系列数据中，若某个同源基因在每个基因型中的表达量均至少升高两倍，且该升幅在约 1,000 个基因组成的参考面板中位列前 2%，则将其计为受诱导表达。
- **输出（Outputs）**：每个样本中同源基因 mRNA 的存在情况与剪接情况，以及其在每种处理下的表达倍数变化。

</details>

### 证据 3：在一个主要珊瑚演化支中的共线性和同义替换分歧度符合同源基因在单一基因座上的垂直遗传。

为区分垂直遗传与水平基因转移，研究比较了石珊瑚两大主要演化支之一——“强壮型（robust）”珊瑚中的同源基因。正如遗传基因所预期的那样，来自多个珊瑚科的同源基因占据相同的基因座，在来自这些科的 16 个基因组组装中有 14 个共享侧翼基因（图 3a）。然而，这种共线性在另一演化支或海葵中均未发现，且星孔珊瑚（<i>Astreopora</i>）的同源基因位于其他位置。遗传下来的同源基因在同义位点上的分歧度也应与基因组其余部分大致相当。在强壮型珊瑚的各科之间，同源基因与全基因组同义分歧度的中位比值确实接近于 1，而作为阳性对照的、推断水平转移进入蔷薇珊瑚属（<i>Montipora</i>）的基因，其比值仅为 0.18–0.25（图 3b）。在支持度最高的物种树中最深的分歧节点——将杯形珊瑚科（Pocilloporidae）与其他科分开的节点两侧，该比值依然很高（几乎全部达到 0.8 或以上）。综上所述，共线性和分歧度表明，位于这一共享基因座上的同源基因自该分歧事件以来便一直垂直遗传，而该分歧早于 <i>Desmophyllum</i> 谱系的形成。如果距今约 1.6 亿年的化石 <sup>[[14]](#ref-14)</sup> 属于这一谱系，那么这段遗传历史将跨越超过 1.5 亿年。

![基因图谱和柱状图显示，在 16 个强壮型珊瑚组装中有 14 个的 Eco29kI 同源基因两侧紧邻 POGLUT1-like 和 SRPK-like 基因，这种共线性在另一珊瑚演化支或海葵中未发现；第二张图显示强壮型珊瑚中的同源基因与全基因组同义分歧度中位比值为 0.98 和 1.18，接近垂直遗传预期的 1，而推断水平转移进入 Montipora 的基因比值为 0.18–0.25。](figures/ev-descent-chart.svg)

作为石珊瑚主要演化支之一的强壮型珊瑚中，Eco29kI 同源基因的共线性和同义替换分歧度符合垂直遗传，但未排除水平基因转移。（a）在 16 个强壮型珊瑚组装中有 14 个的同源基因与 <i>POGLUT1</i>-like 和 <i>SRPK</i>-like 基因位于同一重叠群（contig）上。（b）同源基因分歧度除以单拷贝基因的分歧度中位数，因此垂直遗传预测该比值接近 1（虚线）。跨科物种对的中位比值在包含 <i>Desmophyllum</i> 时为 0.98，不包含时为 1.18；而作为阳性对照的、推断转移进入珊瑚 <i>Montipora</i> 的基因比值范围为 0.18–0.25。

> **局限性与注意事项（Limitations）**：水平基因转移并未被排除，因为部分同源基因的分歧度低于其侧翼基因。此外，垂直遗传也并不意味着其核酸酶活性必然得以保留。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：珊瑚基因组组装；Pfam RE_Eco29kI 家族
- **输入（Inputs）**：Pfam PF09517 以及约 35 个包含 42 个同源基因开放阅读框的珊瑚纲动物组装，其中包括 <i>Pocillopora verrucosa</i>（GCF_036669915.1）和 <i>Desmophyllum pertusum</i>（GCA_029204205.1）。全基因组 dS 来自每对物种约 1,500 个单拷贝基因的外显子，物种树则由两组互不重叠的 500 个外显子构建。所使用的化石为归入 <i>Caryophyllia</i> 属的化石 <sup>[[14]](#ref-14)</sup>。
- **方法（Method）**：使用 DIAMOND 检索外显子开放阅读框，使用 hmmsearch 检索同源蛋白。若某同源基因与 POGLUT1-like 和 SRPK-like 基因位于同一 contig 上，则计为具有共线性。dS 值采用 Nei–Gojobori 方法（在密码子水平进行自举重抽样）以及 yn00 进行估算。对于每一对物种，将同源基因 dS 与全基因组中位数以及两个侧翼基因的 dS 进行比较。使用 IQ-TREE 中的近似无偏检验（approximately unbiased tests）比较 FastTree 构建的物种树。使用 MCMCtree 基于核苷酸序列估算分歧时间，将强壮型与复杂型演化支之间的分歧节点分别校准为 2.20–2.65 亿年或 1.88–2.25 亿年。遗传和年代的判定阈值均为预先设定，而其他替代先验设置属于探索性分析。
- **输出（Outputs）**：每个组装中的侧翼基因、每对物种的 dS 比值、每种物种树拓扑结构的检验结果，以及每种定年方案下的相对与绝对年龄。

</details>

## 实验验证

### 实验证据

12 个珊瑚 Eco29kI 同源蛋白在无细胞体系中进行了表达，其中 3 个未纯化制备物能够切割噬菌体 DNA，而它们的活性位点突变体则大多使 DNA 保持完整。<i>Echinopora horrida</i> 和 <i>Astreopora myriophthalma</i> 的制备物完全降解了 DNA，而 <i>Pocillopora grandis</i> 的制备物则将其部分切割。这些实验发表于技术论文 <sup>[[15]](#ref-15)</sup> 中。

### 对 12 个珊瑚同源蛋白的无细胞测定表明，其中 3 个未纯化制备物可切割噬菌体 DNA（两个强烈降解，一个部分切割）。

研究利用无细胞表达体系检测了 12 个同源蛋白是否能够切割来自噬菌体 lambda 和 ΦX174 的 DNA。作为对照，每个同源蛋白都配对了一个活性位点突变体，该突变体携带将谷氨酸替换为丙氨酸的突变——在 Eco29kI 中该突变会完全消除切割活性 <sup>[[5]](#ref-5)</sup>。在所有测试条件下，有三个野生型制备物都能切割 DNA，而相应的突变体大多使 DNA 保持完整。<i>Echinopora horrida</i> 和 <i>Astreopora myriophthalma</i> 的制备物完全降解了两种 DNA，而 <i>Pocillopora grandis</i> 的制备物则产生了拖尾条带（图 4b）。因此，这三个同源蛋白似乎在没有严格切割位点限制的情况下切割 DNA（图 1a、4b）。

![体外核酸酶活性测定。](figures/paper-2gh.png)

（a）体外（<i>in vitro</i>）核酸酶活性测定。（b）三种珊瑚蛋白及其突变体孵育后的噬菌体 DNA。– 表示无模板对照。未纯化反应体系在 16 °C 下反应 16 h，并在琼脂糖凝胶上电泳分离；W08 和 W09 共用一个无模板对照泳道，箭头标示发生 DNA 降解丢失的条带。各泳道系从更大的凝胶图片中裁剪而来。改编自技术论文 <sup>[[15]](#ref-15)</sup>。

> **局限性与注意事项（Limitations）**：尚未排除由污染性核酸酶引起切割的可能性，因为所用蛋白未经纯化。活性位点突变体实验结果反对污染假说，但原本预期应无活性的 <i>Astreopora</i> 突变体仍对噬菌体 DNA 产生了切口（nick）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 珊瑚序列；UniProt 蛋白条目
- **输入（Inputs）**：12 个针对大肠杆菌（<i>Escherichia coli</i>）进行密码子优化重编码的合成珊瑚基因，以及各自对应的活性位点突变体。具有活性的同源蛋白分别来自 <i>E. horrida</i>（OZ118730.1，第 1,802,562–1,803,605 位，为两个串联拷贝之一）、<i>A. myriophthalma</i>（BLFK01000994.1）以及 <i>P. grandis</i>（与 UniProt A0A3M6UGL8 一致，其来源基因组登记为 <i>P. damicornis</i>，并暂定鉴定为 <i>P. capitata</i>）。Lambda 和 ΦX174 RF I DNA 作为反应底物。
- **方法（Method）**：以线性 PCR 模板为起点，使用 PURExpress（NEB E6800）合成蛋白。测定实验在三种条件（仅镁离子、镁离子加锰离子、以及 16 °C 反应 16 h）下分别于单管中进行，产物经琼脂糖凝胶电泳分离。
- **输出（Outputs）**：每种同源蛋白在各条件下是否切割 DNA。

</details>

## 潜在后续研究方向

<i>如果部分石珊瑚中限制性内切酶 Eco29kI 的同源蛋白是具有活性的核酸酶……</i>

1. **是否部分珊瑚同源蛋白会切割经化学修饰的 DNA，例如共生藻类的 DNA？** 细菌通过化学修饰标记区分自身与外源基因组，而细胞内栖居着甲藻（虫黄藻）的造礁珊瑚也可能采取类似机制。另一种细菌限制性内切酶 BisI 的许多同源蛋白靶向甲基化 DNA，尽管其中有两个以较宽松的特异性切割未修饰 DNA <sup>[[16]](#ref-16)</sup>。部分珊瑚同源蛋白可能与这两个蛋白类似，而另一些则可能需要某种修饰碱基，例如 5-羟甲基尿嘧啶（5-hydroxymethyluracil）——该碱基在甲藻中含量丰富，但在其他生物中极其罕见 <sup>[[17]](#ref-17)</sup>。对此问题的解答或可揭示珊瑚是否有选择性地销毁垂死或被消化共生体 DNA 的机制。
2. **这些珊瑚核酸酶及其阿米巴近缘蛋白是否会攻击在细胞质中复制的巨型病毒？** 拥有细胞核的细胞仅凭空间位置即可将部分病毒 DNA 与自身 DNA 区分开来。珊瑚核酸酶所属超家族的哺乳动物成员 Ankle1 主要定位于细胞核外 <sup>[[18]](#ref-18)</sup>，类似的亚细胞定位可能会使保护性甲基转移酶变得不再必要。这些珊瑚酶在棘阿米巴（<i>Acanthamoeba</i>）的一个菌株中存在近缘蛋白，而巨型病毒 Mimivirus 正是在该属阿米巴的细胞质中复制 <sup>[[19]](#ref-19)</sup>，且部分珊瑚样本中也含有与 Mimivirus 家族相匹配的序列 <sup>[[20]](#ref-20)</sup>。这一问题的答案或许能够揭示动物与阿米巴之间共享的抗病毒防御机制。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Bernheim et al. 2024, PLoS Biology. “The immune modules conserved across the tree of life: Towards a definition of ancestral immunity.” The essay noted restriction-modification, present in over 80% of prokaryotic genomes, was essentially undocumented in eukaryotes, proposing large genomes and regulatory DNA methylation counter-selected it. [Link](https://doi.org/10.1371/journal.pbio.3002717)
2. <a id="ref-2"></a>Cury et al. 2022, bioRxiv. “Conservation of antiviral systems across domains of life reveals novel immune mechanisms in humans.” Found homologs of antiphage systems widespread in eukaryotes, piRNA pathway proteins homologous to Mokosh, and human antiviral genes related to Eleos and Lamassu. [Link](https://doi.org/10.1101/2022.12.12.520048)
3. <a id="ref-3"></a>Zhang et al. 2016, Nucleic Acids Research. “Transposons to toxins: the provenance, architecture and diversification of a widespread class of eukaryotic effectors.” Comparative genomics found effector-like proteins with C-terminal restriction endonuclease domains across eukaryotes, including free-living animals such as the *Tribolium* Medea1 selfish element. [Link](https://doi.org/10.1093/nar/gkw221)
4. <a id="ref-4"></a>Vaysset et al. 2026, bioRxiv. “Homology to bacterial immunity enables systematic discovery of eukaryotic immune genes.” A survey of domains shared with bacterial immune systems; its Table S1 counts four hits of PF09517 in unnamed eukaryotes. [Link](https://doi.org/10.64898/2026.12.01.770533)
5. <a id="ref-5"></a>Ibryashkina et al. 2007, BMC Structural Biology. “Type II restriction endonuclease R.Eco29kI is a member of the GIY-YIG nuclease superfamily.” Modeling on I-TevI and mutagenesis placed R.Eco29kI in the GIY-YIG superfamily; Y49A, H108F, and E142A abolished cleavage, while R104A and N154L retained about 2% and 10% of wild-type activity. [Link](https://doi.org/10.1186/1472-6807-7-48)
6. <a id="ref-6"></a>Dunin-Horkawicz et al. 2006, BMC Genomics. “Phylogenomic analysis of the GIY-YIG nuclease superfamily.” A superfamily-wide survey placed a small family of five GIY-YIG restriction enzymes in Proteobacteria and *Deinococcus*, noting their association with protective DNA methyltransferases. [Link](https://doi.org/10.1186/1471-2164-7-98)
7. <a id="ref-7"></a>Voolstra et al. 2017, Scientific Reports. “Comparative analysis of the genomes of Stylophora pistillata and Acropora digitifera provides evidence for extensive differences between species of corals.” [Link](https://doi.org/10.1038/s41598-017-17484-x)
8. <a id="ref-8"></a>Armstrong et al. 2023, Nature Communications. “Host transcriptomic plasticity and photosymbiotic fidelity underpin *Pocillopora* acclimatization across thermal regimes in the Pacific Ocean.” [Link](https://doi.org/10.1038/s41467-023-38610-6)
9. <a id="ref-9"></a>Noel et al. 2023, Genome Biology. “Pervasive tandem duplications and convergent evolution shape coral genomes.” [Link](https://doi.org/10.1186/s13059-023-02960-7)
10. <a id="ref-10"></a>Mak et al. 2010, Structure. “Folding, DNA Recognition, and Function of GIY-YIG Endonucleases: Crystal Structures of R.Eco29kI.” The study reported crystal structures of the GIY-YIG restriction endonuclease R.Eco29kI, addressing its folding, DNA recognition, and function. [Link](https://doi.org/10.1016/j.str.2010.07.006)
11. <a id="ref-11"></a>Lutz et al. 2019, Nucleic Acids Research. “A protein architecture guided screen for modification dependent restriction endonucleases.” A domain-guided screen found PUA-domain endonucleases cleaving methylated or hydroxymethylated DNA, whose genes mostly lacked neighboring DNA methyltransferase genes, supporting modification-dependent activity. [Link](https://doi.org/10.1093/nar/gkz755)
12. <a id="ref-12"></a>Shumaker et al. 2019, Scientific Reports. “Genome analysis of the rice coral *Montipora capitata*.” A phylogenomic screen for recent horizontal transfers in the *Montipora capitata* genome found only one candidate, a proteobacterium-derived four-gene cluster likely delivered by a gene transfer agent. [Link](https://doi.org/10.1038/s41598-019-39274-3)
13. <a id="ref-13"></a>Yoshioka et al. 2022, BMC Ecology and Evolution. “Comparative genomics highlight the importance of lineage-specific gene families in evolutionary divergence of the coral genus, *Montipora*.” Comparative genomics of acroporid corals provided gene models for *Astreopora myriophthalma* (Additional file 13), including astr_s0076.g0032 at the active homolog. [Link](https://doi.org/10.1186/s12862-022-02023-8)
14. <a id="ref-14"></a>Stolarski et al. 2011, BMC Evolutionary Biology. “The ancient evolutionary origins of Scleractinia revealed by azooxanthellate corals.” Calibrated a scleractinian molecular clock with the earliest *Caryophyllia*, Late Jurassic (Oxfordian, ca. 160 Ma) *C. simplex* and *C. suevica*, identified by diagnostic pali, columella, and wall characters. [Link](https://doi.org/10.1186/1471-2148-11-316)
15. <a id="ref-15"></a>Yoon et al. 2026, technical paper. “Scaling agentic discovery reveals anomalous biological phenomena.” [Link](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)
16. <a id="ref-16"></a>Xu et al. 2016, Scientific Reports. “Expression and purification of the modification-dependent restriction enzyme BisI and its homologous enzymes.” Of 34 bacterial homologs of the methylation-dependent restriction enzyme BisI, 23 digested DNA containing 5-methylcytosine, and 2 cleaved unmodified DNA with degenerate specificity. [Link](https://doi.org/10.1038/srep28579)
17. <a id="ref-17"></a>Marinov et al. 2024, Genome Biology. “Genome-wide distribution of 5-hydroxymethyluracil and chromatin accessibility in the Breviolum minutum genome.” The base 5-hydroxymethyluracil, described as highly abundant in dinoflagellates but otherwise very rare, was mapped across the genome of *Breviolum minutum*, a member of the Symbiodiniaceae. [Link](https://doi.org/10.1186/s13059-024-03261-3)
18. <a id="ref-18"></a>Zlopasa et al. 2016, BMC Cell Biology. “Nucleo-cytoplasmic shuttling of the endonuclease ankyrin repeats and LEM domain-containing protein 1 (Ankle1) is mediated by canonical nuclear export- and nuclear import signals.” Mammalian Ankle1, which has a GIY-YIG nuclease domain, shuttled in and out of the nucleus through import and export signals but was located predominantly in the cytoplasm. [Link](https://doi.org/10.1186/s12860-016-0102-z)
19. <a id="ref-19"></a>Mayer et al. 2025, Journal of Virology. “Mimivirus transcription and translation occur at well-defined locations within amoeba host cells.” In *Acanthamoeba*, Mimivirus replicated in cytoplasmic viral factories, and its genes were transcribed at well-defined sites within them. [Link](https://doi.org/10.1128/jvi.00554-25)
20. <a id="ref-20"></a>Weynberg et al. 2017, PeerJ. “Coral-associated viral communities show high levels of diversity and host auxiliary functions.” Viral metagenomes from Great Barrier Reef corals, which also host algae and other protists, contained sequences assigned to large DNA virus families, including *Mimiviridae* and *Poxviridae*. [Link](https://doi.org/10.7717/peerj.4054)

## 公开数据来源与 Accession

### 珊瑚基因组组装

包含珊瑚同源基因的基因组组装（<i>Stylophora pistillata</i> 的两个同源基因位于 GCF_002571385.2 中，并在下方以 UniProt 条目列出），包括 <i>Echinopora horrida</i>、<i>Astreopora myriophthalma</i> 以及 <i>Pocillopora</i>（登记为 <i>P. damicornis</i>）

**公开 Accession（共 14 条）**：[`GCA_964199735.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964199735.2/) · [`GCA_014634185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014634185.1/) · [`GCF_003704095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095.1/) · [`GCA_014529365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014529365.1/) · [`GCA_964330385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964330385.1/) · [`GCA_029204205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029204205.1/) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCA_964199735.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964199735.2/) · [`GCA_014634185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014634185.1/) · [`GCF_003704095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095.1/) · [`GCA_014529365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014529365.1/) · [`GCA_964330385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964330385.1/) · [`GCA_029204205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029204205.1/) · [`GCA_977012875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977012875.1/) · [`GCA_900290455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900290455.1/) · [`GCA_022457155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022457155.1/) · [`GCA_052402645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052402645.1/) · [`GCF_036669915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/) · [`OZ118730.1`](https://www.ncbi.nlm.nih.gov/nuccore/OZ118730.1) · [`BLFK01000994.1`](https://www.ncbi.nlm.nih.gov/nuccore/BLFK01000994.1) · [`NW_020844002.1`](https://www.ncbi.nlm.nih.gov/nuccore/NW_020844002.1)

</details>

### UniProt 蛋白条目

在 Eco29kI 家族中被注释的珊瑚条目，以及细菌 R.Eco29kI

**公开 Accession**：[`A0A3M6UGL8`](https://www.uniprot.org/uniprotkb/A0A3M6UGL8) · [`A0A9X0CUI3`](https://www.uniprot.org/uniprotkb/A0A9X0CUI3) · [`A0A2B4S1X0`](https://www.uniprot.org/uniprotkb/A0A2B4S1X0) · [`A0A2B4S161`](https://www.uniprot.org/uniprotkb/A0A2B4S161) · [`A0A2B4RYT1`](https://www.uniprot.org/uniprotkb/A0A2B4RYT1) · [`A0AAU9X3U9`](https://www.uniprot.org/uniprotkb/A0AAU9X3U9) · [`Q46944`](https://www.uniprot.org/uniprotkb/Q46944)

### Pfam RE_Eco29kI 家族

用于检索该核酸酶结构域的特征谱

**公开 Accession**：[`PF09517`](https://www.ebi.ac.uk/interpro/entry/pfam/PF09517/)

### 海葵基因组组装

<i>Exaiptasia diaphana</i> 基因组组装，包括不含该基因的品系和含该基因的品系

**公开 Accession**：[`GCF_001417965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001417965.1/) · [`GCA_024322265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024322265.1/)

### Eco29kI 晶体结构

与 DNA 结合的 R.Eco29kI 结构，用于定位催化残基与识别残基

**公开 Accession**：[`3NIC`](https://www.rcsb.org/structure/3NIC)

### 致谢

针对此处使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#212 — 整合在盲鳗染色体中的 Maverick 病毒可能编码一种切割 GTNAC 序列的限制性内切酶](../../06-mobile-dna/c212/README.zh.md)** ([English](../../06-mobile-dna/c212/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#286 — 水平转移可能曾反复将数千碱基 DNA 片段在珊瑚与海葵的不同科之间转移](../../06-mobile-dna/c286/README.zh.md)** ([English](../../06-mobile-dna/c286/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#264 — 噬菌体可能编码靶向其自身基因组中缺失位点的孤立限制性内切酶](../../02-gene-editors/c264/README.zh.md)** ([English](../../02-gene-editors/c264/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#198 — 真菌 <i>Neurospora</i>（脉孢菌）中控制重组热点的三个基因可能编码归巢核酸内切酶的亲缘蛋白](../../05-genome-rearrangement/c198/README.zh.md)** ([English](../../05-genome-rearrangement/c198/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 42.7 KB | `78738815f65fe33e…` |
| [`figures/ev-descent-chart.svg`](./figures/ev-descent-chart.svg) | 证据/实验配图 | 48.8 KB | `e89ab710530b6d74…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 368.3 KB | `b869ec171538c735…` |
| [`figures/paper-2gh.png`](./figures/paper-2gh.png) | 证据/实验配图 | 512.6 KB | `f665e4aed2acd086…` |
| [`share.png`](./share.png) | 分享预览卡 | 32.5 KB | `833ec96c9f1a5eff…` |

</details>

## 学术引用格式

Claude (2026). *Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/33

```bibtex
@misc{cc_33_2026,
  author = {Claude},
  title = {{Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/33}
}
```
