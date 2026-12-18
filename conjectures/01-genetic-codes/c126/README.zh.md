[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/126)

# 猜想 #126：部分有尾噬菌体可能利用自由基 SAM 酶修饰特定 DNA 基序

<sub>英文原题：Some tailed phages may modify specific DNA motifs using a radical SAM enzyme</sub>

> **噬菌体 DNA 修饰** — 编码该酶不同变体的近缘废水噬菌体在不同基序（CTT、GAA 或 GTC）处表现出 DNA 修饰迹象。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#126`（`c126`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA 修饰, 酶与代谢, DNA/RNA 结合 |
| **数据模态** | 微生物, 蛋白质, 进化, DNA 测序读段, 基因组, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 9 个数据来源（44 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · DNA-binding and RNA-binding proteins · Modified bases · Enzymes · Virology · Enzymology · Radical SAM enzymes · Cobalamin · Related tailed phages of wastewater and guts</sub>

## 成立意义

许多噬菌体利用常规甲基化酶保护自身 DNA 免受限制性内切酶切割，这类酶无需自由基化学反应即可使短基序发生甲基化。目前在部分有尾噬菌体中，一种预测的自由基 <i>S</i>-腺苷甲硫氨酸（SAM）酶被发现与一种表观 DNA 修饰相关，该修饰所针对的基序因酶变体而异，且该酶具有一个预测的维生素 B12 结合口袋。若该猜想成立，这些噬菌体将利用此酶在特定的短基序处修饰其 DNA。由此，两种截然不同的酶将执行相同的任务——修饰特定的 DNA 序列，尽管该修饰标记本身尚未被鉴定，也有可能只是一个甲基。

## 摘要

许多噬菌体编码常规 DNA 甲基化酶 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，可使其免受限制性内切酶攻击 <sup>[[4]](#ref-4)</sup>。部分自由基 SAM 酶在修饰噬菌体 DNA 方面也具有已证实 <sup>[[5]](#ref-5)</sup> 或推测 <sup>[[6]](#ref-6)</sup> 的作用。在噬菌体 ParB 基因与末端酶（terminase）基因之间的区域（即本文所述酶的编码区域）此前曾被预测包含编码 DNA 修饰酶的基因，其中包括另一种不同的自由基 SAM 酶 <sup>[[7]](#ref-7)</sup>。然而，此前报道的这些自由基 SAM 酶尚未知晓能够决定被修饰的 DNA 基序。如今，宏基因组纳米孔测序读段将一种预测的自由基 SAM 酶与噬菌体 DNA 的一种表观修饰关联起来（图 1a）。该修饰（或称为“标记”）是根据特定基序处较低的碱基识别置信度推断得出的。在检测到标记的 12 个噬菌体物种中，76 条携带该酶基因的读段中有 63 条带有标记，而来自不含该基因的近缘噬菌体的 51 条读段中仅有 2 条带有标记（图 1b）。短读段测序也在更多携带该基因的噬菌体（包括两个不含已知 DNA 甲基化酶的噬菌体）中显示出标记迹象，而 5 个自由基 SAM 基因受损的噬菌体则无标记。此外，带有标记的基序因该酶的不同变体而异（图 1c）。结构模型还在全部受检的 38 个酶中预测出维生素 B12 结合口袋。因此，该酶可能修饰噬菌体 DNA，并决定被标记的基序（如 CTT、GAA 或 GTC）。

## 概览主图

![许多噬菌体利用常规甲基化酶对 DNA 基序进行甲基化，而部分废水与肠道噬菌体可能利用预测的自由基 SAM 酶标记基序；柱状图显示该标记在携带该酶基因时常见、不含该基因时罕见，且被标记的基序（CTT、GAA 或 GTC）因基因变体而异。](figure.svg)

部分废水和肠道噬菌体可能利用一种预测的自由基 <i>S</i>-腺苷甲硫氨酸（SAM）酶修饰其 DNA。(a) 常规甲基化酶无需自由基即可使 DNA 基序甲基化，而该酶可能利用自由基产生一种标记——即根据某基序处较低的纳米孔碱基识别置信度推断出的表观修饰。该标记可能就是普通甲基化。实线表示观测到的特征，虚线表示推测的特征。(b) 在检测到标记的 12 个噬菌体物种中，76 条携带自由基 SAM 基因的纳米孔读段中有 63 条带有标记，而来自不含该基因的近缘噬菌体的 51 条对照读段中仅有 2 条带有标记。(c) 在一个废水噬菌体属中，携带基因变体 1 的读段在 CTT 处被标记（14/15），携带变体 2 的读段在 GAA 处被标记（7/7），携带变体 3 的读段在 GTC 处被标记（4/4）。5 条在相同基因座上改为携带甲基化酶基因的对照读段在这些基序处均未被标记。

## 计算证据

### 证据 1：近缘噬菌体的纳米孔读段将自由基 SAM 基因与一种 DNA 标记关联起来，且该标记的基序随基因变体变化。

该基因编码的酶因具有 CxxxCxxC 基序而被归入自由基 SAM 超家族，该基序存在于来自带有可检测基序噬菌体的全部 38 种不同酶中，且序列检索在至少 407 个噬菌体物种中发现了该家族。研究对来自 9 次宏基因组测序运行的单个纳米孔读段进行了自由基 SAM 基因及标记（即在某一基序处降低碱基识别置信度的表观修饰）评分。在检测到标记的 12 个噬菌体物种中，76 条携带该基因的读段中有 63 条在其所属物种的基序处带有标记（在这 76 条读段中，基序为 GAA 的有 50 条，TTC 有 15 条，CTT 有 6 条，其他基序有 5 条，GTC 为 0 条）。相比之下，来自不含该基因的近缘噬菌体的读段极少带有标记（2/51），这反驳了碱基识别伪影的解释（图 1b）。在更严格的计数规则下，覆盖完整基因的 47 条读段中有 40 条带有标记，而缺失该基因但覆盖该基因座两侧翼区的 19 条读段中则有 0 条带有标记（图 2a）。此外，在来自单个废水样本的同一噬菌体属内，该基序随基因变体而不同。几乎所有携带变体 1 的读段都在 CTT 处带有标记（14/15），而全部 4 条携带变体 3 的读段都在 GTC 处带有标记（图 2b）。全部 7 条携带变体 2 的读段均在 GAA 处带有标记；3 条携带差异较大的变体 4 的读段也是如此，但由于它们是通过检查 GAA 标记读段而发现的，因此无法用于检验该关联。在相同基因座上改为携带甲基化酶基因的 5 条读段上，上述三种标记均未出现（图 2b）。该关联在另一组来自猪粪的数据集中再次出现：在 85 个携带自由基 SAM 基因的测序分子中，有 69 个在由该基因预测的基序处带有标记。另有 11 条携带远缘变体的读段没有预测基序，未计入统计；其中 4 条在 GAA 处带有标记。不含该基因的近缘读段同样极少带有标记（16/531）。因此，在这些样本中，该基因与标记及其对应基序均存在关联。

![柱状图显示在两个数据集中，大多数携带自由基 SAM 基因的纳米孔读段或分子带有标记，而不含该基因者几乎无标记；携带变体 1、2 和 3 的读段分别在 CTT、GAA 和 GTC 处带有标记，而携带甲基化酶基因的读段不具有上述任何标记。](figures/ev-swap-chart.svg)

自由基 SAM 基因与一种 DNA 标记（即在某基序处降低纳米孔碱基识别置信度的表观修饰）相关。(a) 在检测到标记的物种中，跨越该基因的 47 条读段中有 40 条带有标记（其中 9 条按更宽泛的基序 GA 计分），而缺失该基因但覆盖两侧翼区的 19 条对照读段中有 0 条带有标记（更严格计数）。其中 5 条对照读段来自另一物种。在猪粪样本中，85 个携带该基因的分子中有 69 个带有标记，而来自不含该基因的近缘噬菌体的 531 条对照读段中有 16 条带有标记。(b) 携带变体 1、2 和 3 的读段分别在 CTT（14/15）、GAA（7/7）和 GTC（4/4）处带有标记。在该基因座改为携带甲基化酶基因的对照读段不具有上述任何标记（0/5）。

> **局限性与注意事项（Limitations）**：该基因与噬菌体谱系存在混杂，因此另一种酶（或许是未被检测到的甲基化酶）也可能产生该标记。在另外 10 次测序运行中，携带该基因的读段出现标记的比例低于预期（55% 对比 70%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 纳米孔读段；Pfam；PDB 与 AlphaFold DB；SRA 纳米孔宏基因组测序运行
- **输入（Inputs）**：12 个噬菌体物种的天然纳米孔读段来自 9 次废水、厌氧消化池、污泥、养猪场及牛肠道测序运行（由 5 个实验室产生），包括 SRR35831521、SRR37829895、SRR37062725、SRR37062729、SRR37062730、SRR37829894 和 SRR34720678。变体比较是在来自畜牧废水测序运行 SRR37829895 的一组单独抽取的 319 条完整读段中进行的；其中 15 条变体 1 读段里有 5 条也包含在上述 76 条读段中。其余读段来自 24 个猪粪样本（PRJNA1279599）以及运行 SRR41178442 和 SRR38976579。另外 10 次测序运行包括 4 个猪粪样本和 6 次其他运行。基因注释参考了 Pfam、PDB 和 AlphaFold DB。
- **方法（Method）**：无论是否带有标记，均根据共有序列筛选读段，并使用 minimap2 进行比对。若某读段在基序处的低置信度碱基比例比距离基序超过 6 个碱基的位置高出至少 15 个百分点，则计为“有标记”；高出 8–15 个百分点则计为“不明确”。这些阈值在按基因对读段分类之前即已设定。用于比较变体的废水读段（长度至少 2,500 个碱基，包含至少 8 个基序位点）则不经比对直接评分，以简单重复序列之外全长读段的平均值为对照，仅采用 15 个百分点的阈值。在猪粪样本和另外 10 次运行中，读段同样不经比对直接评分；若该基序在 64 种三核苷酸中排名前 3 且其超额比例超过该次运行随机读段的第 99 百分位数，则计为“有标记”。标记被视为指示修饰核苷酸，纳米孔测序能够对其定位 <sup>[[8]](#ref-8)</sup>。在前述 9 次运行中，基序是从待评分的同一噬菌体重叠群（contig）的汇总读段中推导出来的；这些重叠群使用自编程序由各次运行的公开读段组装而成。在较宽松规则下，若读段中有至少 200 个碱基比对到该基因内部且错配率低于 12%，即视为包含该基因。70% 的预期比例为预先设定，而猪粪比较则是在检视部分样本后才规划的。在污泥运行中选择 GAA 而非 GA 属于探索性分析。
- **输出（Outputs）**：每条读段的状态（有标记、不明确或无标记），按基序、测序运行以及该基因座上的基因进行汇总统计。

</details>

### 证据 2：短读段显示更多携带自由基 SAM 基因的噬菌体（包括两个缺乏已知 DNA 甲基化酶的噬菌体）中存在该标记的迹象。

研究采用第二种方法搜寻 DNA 标记，即统计起始于每个基序的短读段数量。在利用 Tn5 转座酶构建的文库中，读段起始于转座插入位点，因此阻碍插入的标记会减少其对应基序处的读段起始数（read starts）。在 Tn5 及其他文库中，另有 25 个携带自由基 SAM 基因的噬菌体中有 20 个在由各自酶序列预测的基序处出现了这种减少（图 3a）。相比之下，来自这些噬菌体所属测序运行及另外 6 次运行的 186 个对照重叠群均未显示此减少现象，这排除了 Tn5 插入偏好的解释。然而，这些标记仍有可能来自噬菌体基因组其他位置编码的常规甲基化酶。为此，研究在两个完整基因组包含自由基 SAM 基因但不编码任何已知 DNA 甲基化酶的噬菌体中检验了这一解释。两者均在 GAA 处表现出读段起始数减少，而对照重叠群仍未出现。其中来自沉积物的一个噬菌体在该基序处仅有 42 个读段起始位点，而无标记时的预期值为 165 个；另一个来自鸡肠道的噬菌体在其预测基序 GAA 处有 174 个起始位点，而预期值为 480 个（图 3b）。即便是基于预测蛋白质折叠的检索也未在该噬菌体中发现甲基化酶，因此其标记似乎并不需要已知的噬菌体甲基化酶。

![柱状图显示，25 个携带自由基 SAM 基因的噬菌体中有 20 个出现读段起始数减少，而 186 个对照重叠群中无一出现；两个不含已知甲基化酶的噬菌体在 GAA 处的读段起始数分别为 42 和 174，而无标记时的预期值分别为 165 和 480。](figures/ev-starts-chart.svg)

短读段提示携带自由基 SAM 基因的噬菌体中存在一种 DNA 修饰（标记）。在 Tn5 文库中，读段起始于 Tn5 转座酶的插入位点，因此阻碍插入的标记会减少读段起始数。(a) 在 Tn5 及其他文库中，在较宽松阈值下，25 个噬菌体中有 20 个、186 个对照重叠群（来自上述运行及另外 6 次运行的其他序列）中有 0 个在由各自自由基 SAM 酶序列预测的基序处表现出起始数减少。(b) 携带该基因但无已知 DNA 甲基化酶的沉积物噬菌体和鸡肠道噬菌体在 GAA 处的读段起始数分别为 42 和 174，而无标记时的预期值分别为 165 和 480。

> **局限性与注意事项（Limitations）**：这些 DNA 标记也可能源自宿主甲基化酶或另一种噬菌体酶。25 个噬菌体测试之外的若干预测未能成功，主要是因为携带自由基 SAM 基因的噬菌体缺乏预期的读段起始数减少。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 短读段（主要为 Illumina）；IMG/VR
- **输入（Inputs）**：短读段覆盖另外 25 个携带该基因的噬菌体（23 个项目）、来自鸡肠道（SRR30977708）和沉积物的完整噬菌体基因组，以及对照重叠群。噬菌体与其宿主的比较使用了来自小鼠样本的两个文库。其他噬菌体来自矿水（SRR35866690）、随机片段化文库（SRR39925902），以及运行 SRR29871630、SRR23370819 和 SRR37837382。更多 ParB–末端酶基因座来自 IMG/VR。
- **方法（Method）**：使用自编程序在相对于基序的每个位置统计读段起始数，并针对局部测序深度以及同一次运行中的对照重叠群进行归一化。每个基序均预先根据具有已知基序的最相似酶进行预测，且较宽松的阈值在计数前即已选定。利用双端读段（read pairs）检验基因组的闭环完整性。在 32.0-kb 的鸡肠道噬菌体基因组中，通过序列（267 个 Pfam 模型，全部六个阅读框）和折叠结构（对 48 个预测蛋白中的 34 个以及 11 个反义阅读框的 ESMFold2 模型使用 Foldseek 进行搜索，以 Dam 作为阳性对照；末端酶、门户蛋白、蛋白酶、衣壳蛋白、两个超过 750 个残基的蛋白以及 8 个不足 100 个残基的蛋白未进行建模）搜索甲基化酶。此外，还在 IMG/VR 基因座以及另外 6 个其酶与鸡肠道噬菌体一样属于主要 GAA 相关谱系的基因组中分别进行了甲基化酶检索。
- **输出（Outputs）**：各噬菌体及对照重叠群按基序统计的读段起始数观测值与预期值之比，以及在各基因组中检出的任何甲基化酶基因。

</details>

### 证据 3：短读段还显示，5 个自由基 SAM 基因天然受损的噬菌体缺乏该标记，这与大多数基因完整并被评分的噬菌体不同。

在发现的大约 10 个带有截短或部分缺失自由基 SAM 基因的噬菌体中，有 5 个接受了指示标记的读段起始数减少评分。若该酶负责产生该标记，这 5 个噬菌体在 GAA（其携带完整基因的最近亲缘噬菌体所对应的基序）处应不出现起始数减少。事实上，这 5 个噬菌体在 GAA 处的读段起始数均与无标记时的预期值相当（观测值与预期值之比为 0.87–1.09；图 4）。相比之下，携带完整基因的对照噬菌体在各自基序处的比值仅为 0.28–0.73。在包含 30 个携带完整基因噬菌体的更大样本集中，同样有 21 或 22 个带有标记（若计入探索性指标则为 29 个）。此外，在带有标记的噬菌体中，自由基 SAM 基因对基序的预测能力优于邻近的 ParB 和末端酶基因。例如，35 个噬菌体中有 32 个与拥有最相似自由基 SAM 酶的噬菌体共享同一基序，而仅有 15 个与拥有最相似末端酶的噬菌体共享同一基序。因此，在所检视的噬菌体中，该标记似乎依赖于该酶，且基序随酶变体而变化。

![柱状图显示，5 个自由基 SAM 基因受损的噬菌体在无标记预期基础上的读段起始倍数为 0.87 至 1.09，均无标记；而 5 个基因完整的对照噬菌体为 0.28 至 0.73，其中 4 个带有标记。](figures/ev-broken-chart.svg)

在发现的大约 10 个自由基 SAM 基因天然受损的噬菌体中，有 5 个缺乏指示 DNA 修饰（标记）的读段起始数减少现象。每根柱条表示一个噬菌体在某一基序处短读段起始数观测值与预期值之比。携带完整基因的对照噬菌体（上方）在各自基序处的比值分别为 0.28、0.40、0.41、0.62 和 0.73。基因受损的噬菌体（下方）在 GAA（其基因完整的最近亲缘噬菌体的基序）处的比值分别为 0.87、0.95、0.97、1.02 和 1.09。比值 ≤ 0.70 计为有标记，≥ 0.85 计为无标记。

> **局限性与注意事项（Limitations）**：自由基 SAM 基因受损的噬菌体可能是休眠的前噬菌体，原本就不会带有标记。39 个有标记噬菌体中有 12 个来自标注为经过扩增的文库，而此类文库按理不应保留 DNA 修饰。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 短读段；Pfam
- **输入（Inputs）**：截至 2026 年 12 月已公开的约 6,600 次候选测序运行中，对其中 367 次运行的短读段进行了比对。受损基因来自 ERR14314264、ERR14314266、SRR29243437、SRR35305832 和 SRR41605818，完整等位基因来自 SRR29243423。更多近缘噬菌体来自 PRJNA1496759。
- **方法（Method）**：对于每个噬菌体重叠群，预期的读段起始数根据同次运行中的其他读段推算。预先设定的主要指标统计了标记碱基位于第 2–4 位的读段。比值 ≤ 0.70 的噬菌体判定为有标记，≥ 0.85 则判定为无标记。探索性指标仅使用读段第 2 位或基序处的链末端。在 39 个有标记噬菌体中，有 35 个可用于比较该酶与末端酶作为基序预测因子的表现，另有独立计数将该酶与 ParB 进行了比较。
- **输出（Outputs）**：按噬菌体和基序统计的读段起始数观测值与预期值之比，以及噬菌体与其在酶、ParB 或末端酶序列上最接近的噬菌体共享同一基序的频率。

</details>

### 证据 4：结构模型提示这些噬菌体自由基 SAM 酶具有维生素 B12 结合口袋。

在 ESMFold2 模型中，这些酶含有一个额外的 N 端结构域（图 5a）。该结构域单独来看具有常见的折叠方式，仅以其进行数据库检索只返回了较弱的匹配。而利用完整的预测结构检索 PDB 时，最接近的匹配是依赖维生素 B12 的自由基 SAM 酶（首先是 MgmA，其次是 OxsB），这一类酶的底物包括核糖体 RNA <sup>[[9]](#ref-9)</sup>，以及（在体外条件下）游离核苷酸 <sup>[[10]](#ref-10)</sup>。其他自由基 SAM 酶（如 Elp3）得分低得多。由于序列谱和系统发育树未能区分这两种类型，研究测试了另一种替代可能——MiaB 型酶，这类酶携带一个相似的结构域但结合的是第二个铁硫簇。为此，对来自带有可检测基序噬菌体的 38 种不同酶预测了其与辅因子的复合物。B12 在全部 38 种噬菌体酶以及 4 种已知 B12 结合酶中均占据同一位点，而在 4 种非结合酶中均未占据（图 5b）。相比之下，噬菌体酶中从未出现第二个铁硫簇被 3 个半胱氨酸配位固定的情况，而在非结合酶 MiaB 和 RimO 的全部 6 个模型中均出现该情况。在已知的 B12 结合酶中，有一个酸性残基结合 B12 的核苷酸尾部，而 38 种噬菌体酶中有 24 种在该位置同样具有酸性残基。因此，这些噬菌体酶具有一个预测的 B12 结合口袋，支持其结合 B12 而非第二个铁硫簇。

![飘带图显示预测的噬菌体酶结构域与已解析的 B12 酶 TokK 相似；柱状图显示在全部 38 种噬菌体酶和全部 4 种已知结合酶的该位点中均成功建模出 B12，而在 4 种非结合酶中均未出现。](figures/ev-b12-chart.svg)

结构预测在全部 38 种与基序相关的噬菌体自由基 SAM 酶的同一位点处均放置了 B12。(a) 其中一种噬菌体酶的预测 B12 结合结构域与 TokK 相似（PDB 7KDY，按模型长度归一化的 TM-score 为 0.63）。叠合图展示了 TokK 的 B12。圆点标出了 Ser61、Gly88、Glu111 及其在 TokK 中的对应残基。(b) 在 3 个随机种子中的至少 2 个里，ESMFold2 将 B12 置于该位点的比例为：噬菌体酶 38/38（其中 1 个根据坐标单独评分）、已知结合酶 4/4、不结合 B12 的酶 0/4。

> **局限性与注意事项（Limitations）**：B12 的结合尚未经过实验测定，且当位点上的两个残基被替换时模型仍将 B12 对接进入，因此对接仅表明存在一个形状相符的开放口袋。该模型未能高置信度地放置 DNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蛋白质结构
- **输入（Inputs）**：38 种不同酶来自带有可检测基序（GAA、TTC、CTT、GTC 或 TGG）的噬菌体。对照包括 4 种已知的 B12 结合酶（TsrM、TokK、OxsB 和 CysS）和 4 种非结合酶（MiaB、RimO、AprD4 和 RlmN）。3 种酶（GAA、CTT 和 GTC 型）的模型作为查询序列用于检索 PDB，其中最高匹配为 MgmA（PDB 9CCB）。
- **方法（Method）**：利用 Foldseek 将完整模型及其 N 端结构域针对 PDB 进行检索。检查序列在对应已知 B12 结合酶第 111 位或第 109 位处是否具有酸性残基。使用不带序列比对的 ESMFold2 预测复合物，若 B12 在 3 个种子中的至少 2 个内占据该位点，则计为阳性。在更严格规则下，39 个条目中有 33 个通过（其中 1 个为重复条目）。在 9 种酶中测试的血红素（heme）和 F430 未能稳定停留在位点内（置信度低）。为测试模型敏感性，在一种噬菌体酶和 TokK 中将对应于 Ser61 和 Glu111 的残基替换为丙氨酸。对于 13 种酶，加入了含或不含该基序的 DNA（界面置信度 ipTM 中位数分别为 0.27 对比 0.30）。
- **输出（Outputs）**：预测的复合物、其置信度评分，以及位点内含 B12、含由 3 个半胱氨酸配位的第二个铁硫簇、或在第 111 位或第 109 位具有酸性残基的酶的数量。

</details>

## 潜在后续研究方向

<i>若部分噬菌体利用自由基 SAM 酶标记短 DNA 基序……</i>

1. **这些标记是否会掩盖许多 CRISPR 系统识别噬菌体所需的短基序（PAM）？** 噬菌体 DNA 上的序列特异性标记通常被视为抵御限制性内切酶的盾牌，但也可能挫败 CRISPR 免疫。至少有两个被标记的三联体与 I 型系统用于选择靶标的 PAM 相匹配：<i>Escherichia coli</i> K12 中的 CTT <sup>[[11]](#ref-11)</sup>（另一条链上为 AAG）以及 <i>Synechocystis</i> 中的 GTC <sup>[[12]](#ref-12)</sup>。由于使一个 PAM 胞嘧啶甲基化即可阻断 <i>Acidothermus cellulolyticus</i> Cas9 <sup>[[13]](#ref-13)</sup>，标记单个三联体或许就能同时保护多个靶位点。这一问题的答案将揭示近缘噬菌体是否通过标记不同基序来匹配其宿主的 PAM。
2. **该酶是否会使 DNA 骨架上的糖基发生甲基化，从而在不触发识别修饰碱基的防御系统的情况下保护噬菌体？** 修饰碱基虽能保护噬菌体 DNA 免受部分核酸酶切割，却会招致另一部分核酸酶的攻击，而标记糖基或许可以避免这种权衡。脱氧核糖是一个合理的靶标：自由基 SAM 酶能够使非活性碳原子发生甲基化 <sup>[[14]](#ref-14)</sup>。在 5′ 碳上甲基化的糖基可帮助寡核苷酸抵抗蛇毒外切核酸酶 <sup>[[15]](#ref-15)</sup>，并可能逃避像 <i>Escherichia coli</i> Mrr 这样识别甲基化碱基的限制性内切酶 <sup>[[16]](#ref-16)</sup>。这一问题的答案或许能解释，在存在更简单甲基化酶的情况下，这些噬菌体为何还要使用自由基 SAM 酶。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Tisza et al. 2023, Nature Communications. “Roving methyltransferases generate a mosaic epigenetic landscape and influence evolution in *Bacteroides fragilis* group.” Network analysis of 1255 *Bacteroides fragilis* group prophages revealed extensive methyltransferase gene flow, with apparent modular swaps of methyltransferases of different classes between disparate phage genomes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10333322/)
2. <a id="ref-2"></a>Sun et al. 2023, Advanced Science. “Long‐Read Sequencing Reveals Extensive DNA Methylations in Human Gut Phagenome Contributed by Prevalently Phage‐Encoded Methyltransferases.” Long-read sequencing of 8848 gut phages found 97.6% methylated, with one-third encoding bacterial-like methyltransferases whose copy number tracked methylation density, implying substantial but partial phage-encoded contribution. [Link](https://doi.org/10.1002/advs.202302159)
3. <a id="ref-3"></a>Ding et al. 2023, Nucleic Acids Research. “PacBio sequencing of human fecal samples uncovers the DNA methylation landscape of 22 673 gut phages.” Across 22 673 human gut phage genomes, phages carrying predicted restriction-modification genes had mean 6mA methylation of 1.16% versus 0.39% without, roughly threefold higher. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10711547/)
4. <a id="ref-4"></a>Murphy et al. 2014, BMC Genomics. “Methyltransferases acquired by lactococcal 936-type phage provide protection against restriction endonuclease activity.” Methylome sequencing of three lactococcal 936-type phages showed orphan methyltransferase genes inserted in the packaging-region hotspot methylated GGWGA and GATC motifs, protecting phage DNA from HphI and DpnII. [Link](https://doi.org/10.1186/1471-2164-15-831)
5. <a id="ref-5"></a>Lee et al. 2021, Nucleic Acids Research. “Pathways of thymidine hypermodification.” Phage thymidine hypermodifications arose from amino acids installed on 5-hydroxymethyluridine in DNA, then reshaped by enzymes including radical SAM isomerases, PLP-dependent decarboxylases, and acetyltransferases. [Link](https://doi.org/10.1093/nar/gkab781)
6. <a id="ref-6"></a>Carvalho et al. 2012, Virology Journal. “The genome and proteome of a *Campylobacter coli* bacteriophage vB_CcoM-IBB_35 reveal unusual features.” The genome of *Campylobacter* phage vB_CcoM-IBB_35 encodes six proteins homologous to radical SAM enzymes, and the authors suggested that methylations by them protect the phage from restriction. [Link](https://doi.org/10.1186/1743-422X-9-35)
7. <a id="ref-7"></a>Iyer et al. 2013, Nucleic Acids Research. “Computational identification of novel biochemical systems involved in oxidation, glycosylation and other complex modifications of bases in DNA.” Sequence, structure, and genomic-context analyses predicted over 12 novel DNA base modification systems, many in bacteriophages and large DNA viruses, including enzymes using modified S-adenosyl methionine derivatives. [Link](https://doi.org/10.1093/nar/gkt573)
8. <a id="ref-8"></a>Kot et al. 2020, Nucleic Acids Research. “Detection of preQ0 deazaguanine modifications in bacteriophage CAjan DNA using Nanopore sequencing reveals same hypermodification at two distinct DNA motifs.” Genome editing and Nanopore sequencing showed that phage CAjan’s preQ0 DNA modification depended on phage genes, including the tRNA-enzyme homolog DpdA, and occurred mainly at GA and GGC. [Link](https://doi.org/10.1093/nar/gkaa735)
9. <a id="ref-9"></a>Cusack et al. 2026, Microbiology and Molecular Biology Reviews. “Compendium of RNA modifications for bacterial stress adaptation.” This review of bacterial RNA modifications describes RlmX, a cobalamin-dependent radical SAM methyltransferase that methylates the 5′ carbon of ribose at positions 2449 and 2498 of *E. coli* 23S rRNA. [Link](https://doi.org/10.1128/mmbr.00374-25)
10. <a id="ref-10"></a>Lee et al. 2023, Journal of the American Chemical Society. “Changing Fates of the Substrate Radicals Generated in the Active Sites of the B12-Dependent Radical SAM Enzymes OxsB and AlsB.” The B12-dependent radical SAM enzymes OxsB and AlsB, known from oxetanocin A and albucidin biosynthesis, also catalyzed stereoselective C2′-methylation of free 2′-deoxyadenosine monophosphate in vitro. [Link](https://doi.org/10.1021/jacs.2c12953)
11. <a id="ref-11"></a>Díez-Villaseñor et al. 2013, RNA Biology. “CRISPR-spacer integration reporter plasmids reveal distinct genuine acquisition specificities among CRISPR-Cas I-E variants of Escherichia coli.” Spacer acquisition experiments confirmed CTT as the protospacer adjacent motif (PAM) of the type I-E CRISPR system of *Escherichia coli* K12. [Link](https://doi.org/10.4161/rna.24023)
12. <a id="ref-12"></a>Scholz et al. 2019, BMC Microbiology. “Divergent methylation of CRISPR repeats and cas genes in a subtype I-D CRISPR-Cas-system.” A type I-D CRISPR system of *Synechocystis* sp. PCC 6803 distinguished nonself from self targets by the PAMs GTA and GTC. [Link](https://doi.org/10.1186/s12866-019-1526-3)
13. <a id="ref-13"></a>Das et al. 2020, Nature Communications. “The molecular basis for recognition of 5′-NNNCC-3′ PAM and its methylation state by Acidothermus cellulolyticus Cas9.” Methylation of the first, but not the second, cytosine in the NNNCC PAM abolished the activity of *Acidothermus cellulolyticus* Cas9. [Link](https://doi.org/10.1038/s41467-020-20204-1)
14. <a id="ref-14"></a>Nguyen and Nicolet 2022, Life. “Structure and Catalytic Mechanism of Radical SAM Methylases.” A review reported that many radical SAM enzymes, unlike conventional methyltransferases, used radical chemistry to methylate unreactive carbon centers. [Link](https://doi.org/10.3390/life12111732)
15. <a id="ref-15"></a>Kel′in et al. 2016, The Journal of Organic Chemistry. “Structural Basis of Duplex Thermodynamic Stability and Enhanced Nuclease Resistance of 5′-C-Methyl Pyrimidine-Modified Oligonucleotides.” Placing 5′-*C*-methyl nucleotides at the 3′ end of synthetic oligonucleotides increased their stability against snake venom phosphodiesterase. [Link](https://doi.org/10.1021/acs.joc.5b02375)
16. <a id="ref-16"></a>Loenen and Raleigh 2013, Nucleic Acids Research. “The other face of restriction: modification-dependent enzymes.” A review described restriction enzymes that target modified DNA, including *Escherichia coli* Mrr, which recognized both methylcytosine and methyladenine. [Link](https://doi.org/10.1093/nar/gkt747)

## 公开数据来源与 Accession

### 废水纳米孔读段

来自一个畜牧废水样本的纳米孔读段，其中噬菌体在单一基因座上发生了基因交换

**公开 Accession**：[`SRR37829895`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37829895)

### 更多纳米孔读段

来自猪粪及另外 6 个宏基因组的携带该基因噬菌体的更多纳米孔读段

**公开 Accession**：[`PRJNA1279599`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1279599) · [`SRR41178443`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41178443) · [`ERR17627290`](https://www.ebi.ac.uk/ena/browser/view/ERR17627290) · [`ERR12982444`](https://www.ebi.ac.uk/ena/browser/view/ERR12982444) · [`SRR27534539`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27534539) · [`DRR596271`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR596271) · [`SRR40218710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40218710)

### 纳米孔宏基因组测序运行

来自废水、厌氧消化池、污泥、养猪场及牛肠道的携带与不携带该基因噬菌体的天然纳米孔读段

**公开 Accession**：[`SRR37062725`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37062725) · [`SRR37062729`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37062729) · [`SRR37062730`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37062730) · [`SRR37829894`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37829894) · [`SRR34720678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34720678) · [`SRR35831521`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35831521) · [`SRR41178442`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41178442) · [`SRR38976579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976579)

### 闭环噬菌体基因组

包含一个完整鸡肠道噬菌体和一个完整矿水噬菌体的 Illumina 测序运行

**公开 Accession**：[`SRR30977708`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30977708) · [`SRR35866690`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35866690)

### Illumina 携带者测序运行

更多基因携带者的短读段测序运行，包括未出现读段起始数减少的携带者

**公开 Accession（共 11 条）**：[`SRR39925902`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39925902) · [`SRR39915457`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39915457) · [`SRR39886600`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39886600) · [`PRJNA656110`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA656110) · [`SRR12447084`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447084) · [`SRR12447086`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447086) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR39925902`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39925902) · [`SRR39915457`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39915457) · [`SRR39886600`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39886600) · [`PRJNA656110`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA656110) · [`SRR12447084`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447084) · [`SRR12447086`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447086) · [`SRR12447092`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447092) · [`SRR12447095`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447095) · [`SRR37837382`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37837382) · [`SRR23370819`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23370819) · [`SRR29871630`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871630)

</details>

### 基因受损测序运行

包含基因受损噬菌体、完整等位基因以及在该基因座携带其他基因的近缘噬菌体的短读段测序运行

**公开 Accession**：[`ERR14314264`](https://www.ebi.ac.uk/ena/browser/view/ERR14314264) · [`ERR14314266`](https://www.ebi.ac.uk/ena/browser/view/ERR14314266) · [`SRR29243437`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29243437) · [`SRR29243423`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29243423) · [`SRR35305832`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35305832) · [`SRR41605818`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41605818) · [`PRJNA1496759`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1496759)

### 蛋白质结构

结合钴胺素（cobalamin）的自由基 SAM 酶及相关非结合酶的晶体结构

**公开 Accession**：[`6WTF`](https://www.rcsb.org/structure/6WTF) · [`5UL4`](https://www.rcsb.org/structure/5UL4) · [`9N1B`](https://www.rcsb.org/structure/9N1B) · [`7MJV`](https://www.rcsb.org/structure/7MJV) · [`4JC0`](https://www.rcsb.org/structure/4JC0) · [`6FD2`](https://www.rcsb.org/structure/6FD2) · [`9CCB`](https://www.rcsb.org/structure/9CCB)

### 图中所示结构

插图中绘制的实验测定结构与预测模型

**公开 Accession**：[`7KDY`](https://www.rcsb.org/structure/7KDY)

### 噬菌体基因组目录

用于统计 ParB–末端酶基因座处甲基化酶的 IMG/VR 噬菌体序列（vOTU_01378833）

### 致谢

针对本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#6 — 短蛋白重复序列可能决定部分有尾噬菌体中 Dam 相关甲基转移酶的 DNA 靶点](../../02-gene-editors/c006/README.zh.md)** ([English](../../02-gene-editors/c006/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#255 — 多个肠道古巴噬菌体（Gubaphage）分支可能携带高密度胞嘧啶修饰且基本避开 GCA 位点](../../01-genetic-codes/c255/README.zh.md)** ([English](../../01-genetic-codes/c255/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#27 — 一种废水噬菌体可能将其 DNA 中的腺嘌呤和胸腺嘧啶同时替换为修饰碱基](../../01-genetic-codes/c027/README.zh.md)** ([English](../../01-genetic-codes/c027/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#98 — 部分噬菌体和可移动元件可能利用宿主 CRISPR 向导 RNA 对自身 DNA 进行化学修饰](../../02-gene-editors/c098/README.zh.md)** ([English](../../02-gene-editors/c098/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 50.3 KB | `7ef8c596692408c5…` |
| [`figures/ev-b12-chart.svg`](./figures/ev-b12-chart.svg) | 证据/实验配图 | 314.1 KB | `264b8234ee61f6b3…` |
| [`figures/ev-broken-chart.svg`](./figures/ev-broken-chart.svg) | 证据/实验配图 | 18.0 KB | `93351dc0f59f58f3…` |
| [`figures/ev-starts-chart.svg`](./figures/ev-starts-chart.svg) | 证据/实验配图 | 19.1 KB | `9782fb6b54507182…` |
| [`figures/ev-swap-chart.svg`](./figures/ev-swap-chart.svg) | 证据/实验配图 | 23.8 KB | `2bd026c6f6fbba23…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.5 KB | `084fe1ed4a5b6eb8…` |

</details>

## 学术引用格式

Claude (2026). *Some tailed phages may modify specific DNA motifs using a radical SAM enzyme* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/126

```bibtex
@misc{cc_126_2026,
  author = {Claude},
  title = {{Some tailed phages may modify specific DNA motifs using a radical SAM enzyme}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/126}
}
```
