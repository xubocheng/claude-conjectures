[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/28)

# 猜想 #28：一种垃圾填埋场病毒及其所属支系可能用一种未鉴定的修饰腺嘌呤替换了 DNA 中的大部分腺嘌呤

<sub>英文原题：A landfill virus, and perhaps its clade, may replace most DNA adenine with an unidentified modified adenine</sub>

> **病毒 DNA 中存在修饰腺嘌呤的迹象** — 天然病毒 DNA 的纳米孔测序读段在腺嘌呤处的错误率为 37%，而在胸腺嘧啶处仅为 13%；7-脱氮鸟嘌呤合成基因与发生改变的 <i>purA</i> 基因共同提示该修饰碱基可能为 7-脱氮腺嘌呤。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#28`（`c028`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA 修饰, 酶与代谢 |
| **数据模态** | 微生物, 基因与 RNA, 代谢, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（45 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Phages and archaeal viruses · Modified bases · DNA viruses · Virology · Nucleic acid chemistry · DNA base modification · Nanopore sequencing · 7-deazaadenine</sub>

## 成立意义

一些病毒会利用修饰碱基来保护其 DNA 免受宿主限制性内切酶的切割。目前已知在天然基因组中能够全面替换腺嘌呤的此类碱基只有一种，即 2-氨基腺嘌呤（2-aminoadenine）。如果本猜想成立，在垃圾填埋场中发现的一种病毒同样会替换其大部分腺嘌呤，但其基因特征提示其采用的是一种化学性质截然不同的替代物——7-脱氮腺嘌呤（7-deazaadenine）。由于标准测序方法会先对 DNA 进行复制扩增，会将这种修饰碱基读取为普通腺嘌呤，因此类似的碱基替换此前可能一直未被察觉。

## 摘要

为了合成 2-氨基腺嘌呤，噬藻体 S-2L（cyanophage S-2L）使用了腺嘌呤合成酶 PurA 的一种同源蛋白 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。另一些噬菌体则携带将鸟嘌呤替换为 7-脱氮鸟嘌呤（7-deazaguanine）的基因，这类碱基在 7 位氮原子（N7）位置上被碳原子取代 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>。宏基因组组装结果显示，一种未培养的垃圾填埋场病毒与其所属支系的大多数成员一样，同时具备 7-脱氮鸟嘌呤合成基因和一个发生改变的 PurA，提示存在一条通往 7-脱氮腺嘌呤的潜在合成途径（图 1a）。该病毒的公共测序读段表明，发生修饰的是腺嘌呤而非鸟嘌呤。纳米孔测序（nanopore sequencing）往往容易误读修饰碱基，其结果显示该病毒在腺嘌呤处的错误率为 37%，而在胸腺嘧啶处仅为 13%（图 1b），且腺嘌呤处的过高错误率沿整个基因组反复出现。修饰碱基还可以改变 DNA 的断裂位点，而该病毒及其部分近缘病毒的 Illumina 测序读段起始于腺嘌呤或其邻近位置的频率低于预期。因此，该病毒及其所属支系可能用一种尚待鉴定的修饰腺嘌呤替换了其 DNA 中的大部分腺嘌呤。

## 概览主图

![图中包含四列，从基因到碱基再到 DNA，分别展示了典型细胞（含腺嘌呤）、噬藻体 S-2L（全基因组均为 2-氨基腺嘌呤）、其他噬菌体（部分鸟嘌呤位点为 7-脱氮鸟嘌呤）以及垃圾填埋场病毒（大部分腺嘌呤位点推测为一种未鉴定的碱基，可能是 7-脱氮腺嘌呤）；下方柱状图显示，在垃圾填埋场病毒中纳米孔测序于腺嘌呤处的错误率分别是胸腺嘧啶、胞嘧啶和鸟嘌呤处的 2.8 倍、2.4 倍和 1.5 倍（对照病毒中分别为 1.4 倍、1.6 倍和 1.6 倍），且 2,422 条病毒读段中有 2,266 条表现为存在修饰，而推测宿主的 384 条读段中至多只有 1 条表现为存在修饰。](figure.svg)

一种垃圾填埋场病毒及其所属支系可能用一种未鉴定的修饰腺嘌呤（A*）替换了 DNA 中的大部分腺嘌呤。（a）典型细胞利用 PurA 酶合成腺嘌呤，而噬藻体 S-2L 利用一种 PurA 同源蛋白合成 2-氨基腺嘌呤（Z）并替换其全部腺嘌呤。其他噬菌体则将部分鸟嘌呤替换为 7-脱氮鸟嘌呤（G*，图中示其母体碱基）。垃圾填埋场病毒的 7-脱氮鸟嘌呤基因与发生改变的 <i>purA</i> 协同作用，可能合成 N7 位被碳原子取代的 7-脱氮腺嘌呤，但尚不能排除 N6-甲基腺嘌呤（N6-methyladenine）和 2-氨基腺嘌呤的可能。虚线元素表示推测的组分，DNA 链上的圆盘标记示意性的碱基位置。（b）修饰碱基往往容易被误读。柱状图显示纳米孔测序在腺嘌呤处的错误率除以在其他各碱基处的错误率之比。相对于其配对碱基胸腺嘧啶，腺嘌呤错误率的超额幅度在垃圾填埋场病毒中（37% vs. 13%，121 条读段）大于在近缘对照病毒中（23% vs. 16%，约 300 条读段）；这些对照病毒是因其缺乏该修饰信号而挑选的。两者的 A:G 比值相近，因为鸟嘌呤处的错误率在腺嘌呤邻近位置也会升高。（c）以腺嘌呤处的纳米孔超额错误率判断，覆盖垃圾填埋场病毒或其近缘病毒预测碱基修饰基因的沼气池与废水测序读段中，绝大多数（2,266/2,422；其中约半数或以上来自携带预测碱基转运蛋白的近缘病毒）表现为存在修饰，而其推测宿主——一种古菌——的读段则并非如此（≤1/384）。宿主读段来自另一项研究及更新型号的纳米孔。

## 计算证据

### 证据 1：纳米孔测序错误表明，该垃圾填埋场病毒基因组的大部分区段都携带修饰腺嘌呤。

该垃圾填埋场病毒携带合成 7-脱氮鸟嘌呤的基因，因此原本预期是其鸟嘌呤被修饰并被误读。然而，测序错误却集中在腺嘌呤上。鸟嘌呤处的错误率也确实有所上升（约 25%，相比之下近缘对照病毒为 15%），但仅发生在腺嘌呤附近（图 2），这与 2-氨基腺嘌呤噬菌体 DNA 中的情况一致。在一项荷兰垃圾填埋场研究中获得的 121 条天然病毒 DNA 读段中，腺嘌呤处的错误率为 37%，而其配对碱基胸腺嘧啶处的错误率仅为 13%。在因缺乏该信号而选取的近缘对照病毒中，两者的错误率更为接近（23% 和 16%）（图 1b）。正如大部分腺嘌呤被修饰时所预期的那样，沿垃圾填埋场病毒基因组的全部 24 个窗口中腺嘌呤处的错误率均升高（图 2），且在一组以低质量读段为主的数据集中，所评估的全部 9 种序列上下文中均观察到这一现象。来自纯培养对照的低质量读段并未重现这种错误模式。此外，腺嘌呤处的超额错误并非局限于单一物种或单一研究：它在同一支系的第二个物种（仅 6 条高质量读段）中同样出现，并在另一实验室来自猪粪的病毒读段中以较弱的形式出现。在垃圾填埋场病毒及该第二物种的 54 条以低质量为主的读段（显然来自较旧型号的纳米孔）中，A 到 G 的错误与 A 到 C 的错误几乎同样常见（分别为每 1,000 个 A 中 90 次与 82 次）；而在携带 PurZ 基因、因此预测含有 2-氨基腺嘌呤（Z）的噬菌体的 13 条读段中，则以 A 到 G 的错误占主导（每 1,000 个 A 中 178 次对比 48 次）。在另一项研究的沼气池与废水样本中，有 2,422 条读段覆盖了垃圾填埋场病毒或其近缘病毒的预测碱基修饰基因。其中约半数或以上的读段来自以预测碱基转运蛋白取代合成基因的近缘病毒，且约五分之三来自同一个样本。在这 2,422 条读段中，有 2,266 条表现为存在修饰（图 1c）。相比之下，在所检视的推测宿主 384 条读段中至多只有 1 条表现为存在修饰（图 1c），这一结果不支持宿主是该修饰的来源。不过，宿主读段来自更新型号的纳米孔，而来自此类纳米孔的 5 条病毒读段均未满足应用于上述 2,422 条读段的判定规则，尽管它们在腺嘌呤处的超额错误幅度（12–19 个百分点）仍高于所检视的大多数宿主读段（中位数为 5 个百分点）。

![柱状图显示垃圾填埋场病毒与对照病毒的纳米孔测序错误率：腺嘌呤处分别为 37% 和 23%，胸腺嘧啶处分别为 13% 和 16%，鸟嘌呤处分别为约 25% 和 15%（仅在腺嘌呤附近升高）；下方为垃圾填埋场病毒基因组图谱，显示全部 24 个窗口的腺嘌呤错误率均升高。](figures/ev-reads-chart.svg)

纳米孔测序错误表明垃圾填埋场病毒基因组的大部分区段都存在修饰腺嘌呤。当病毒 DNA 通过纳米孔时，这一推测存在但尚未鉴定的修饰腺嘌呤往往会被误读。垃圾填埋场病毒在腺嘌呤、其配对碱基胸腺嘧啶以及鸟嘌呤处的错误率分别为 37%、13% 和约 25%，而因缺乏大量腺嘌呤超额错误而选取的近缘对照病毒中对应错误率分别为 23%、16% 和 15%。鸟嘌呤处的错误率仅在腺嘌呤附近升高。下方图示显示，垃圾填埋场病毒基因组的全部 24 个窗口（23 个 2 kb 窗口和最后一个较短窗口）中腺嘌呤错误率均升高。

> **局限性与注意事项（Limitations）**：这些测序错误也可能仅仅反映高密度的 N6-甲基腺嘌呤修饰，因为该病毒编码 DNA 甲基化酶。病毒的错误模式在较旧型号纳米孔上与 N6-甲基腺嘌呤标准品存在差异，但在较新型号纳米孔上则与后者无法区分。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：垃圾填埋场纳米孔测序数据；厌氧消化器纳米孔测序数据；沼气池与废水纳米孔测序数据；甲基化 A λ 噬菌体标准品
- **输入（Inputs）**：来自一项对三个荷兰垃圾填埋场的研究的 6 个纳米孔测序运行（PRJNA1147207，SRR30208876–SRR30208881），其中包括约 300 条对照病毒读段，以及用于错误类型比较的 54 条垃圾填埋场读段（SRR30208878–SRR30208880）。其余纳米孔读段来自一项沼气池与废水研究的 20 个测序运行（PRJEB34573：ERR3561495、ERR3662306–ERR3662314 及 ERR3662316–ERR3662325），沼气池与消化器运行 SRR28714048、ERR7256374 和 ERR12982444，以及猪粪样本（40 条读段，SRP593250）。参考序列为 IMG/VR 重叠群 3300028602_002887 以及一个 46,542 bp 的闭合基因组（SRR32546282）。对照读段来自推测宿主（一个消化器运行中的 5,154 条读段）、预测的 Z 噬菌体（13 条读段；SRR30208878–SRR30208880、SRR28714048、SRR30694163、SRR30693993、SRR30693855、DRR845831 及 SRR35908923）、Mu 噬菌体（SRR20999485）及纯培养物（2,117 个测序运行）。较旧型号纳米孔的 N6-甲基腺嘌呤标准品包括经 EcoGII 处理的 λ 噬菌体 DNA（SRR23448856，甲基化程度约 90%；未处理对照，SRR23448857）与拟南芥（<i>Arabidopsis</i>）DNA（ERR12767470），以及在 A 和 C 上均被甲基化的酵母染色质（SRR10765860）。PacBio 数据来自 HiFi 测序运行 SRR31061295、SRR31061296 和 SRR31065934，以及含（SRR24282059、SRR24282060）或不含（SRR24282061）N6-甲基腺嘌呤核苷酸扩增的人类 K562 DNA。
- **方法（Method）**：利用不含 A 的 k-mer 识别任意质量的病毒读段，随后进行比对（minimap2，参数 -x map-ont -k 11 -w 3 -s 40）。前述 54 条较旧型号纳米孔读段与 13 条 Z 噬菌体读段来自另一批次抽样，主要选取低质量读段（54 条中的 39 条以及全部 13 条），采用 -k 12 -w 4 参数比对。使用自编程序统计每个碱基和每 2-kb 窗口的错误率，并在孤立的 A 位点评估序列上下文。将沼气池和废水读段比对至 24 条诱饵重叠群及来自相同样本的相似 Illumina 重叠群，若读段覆盖预测的修饰碱基合成或转运基因则予以计数。按照探索性判定规则，若 A 处错误率超过 T 处错误率不超过 10 个百分点，则该读段判为未修饰。若要判定为存在修饰，沼气池或废水读段需满足 A 处超额错误至少为 16 个百分点，且净 A 到 C 错误率达到每 1,000 个 A 中 30 次或以上。基于 CRISPR 间隔区匹配预测推测宿主为一种 <i>Methanoculleus</i> 相关科古菌，并对其质量最低的 424 条读段中可成功比对的 384 条进行了逐条检视。
- **输出（Outputs）**：按碱基和基因组窗口统计的错误率、每 1,000 个 A 的替换数，以及每条读段的分类结果（存在修饰、不明确或未修饰）。

</details>

### 证据 2：该垃圾填埋场病毒所属支系的基因组同时具有 7-脱氮鸟嘌呤合成基因与发生改变的腺嘌呤合成基因，因此修饰碱基可能是 7-脱氮腺嘌呤。

产甲烷古菌（其中包括该垃圾填埋场病毒的推测宿主）的部分病毒携带 FolE 和辫苷合成酶（queuosine synthases），可能用于 DNA 修饰，此外许多此类病毒还编码腺嘌呤或胞嘧啶特异性甲基转移酶 <sup>[[6]](#ref-6)</sup>。在该支系的 13 个物种中，至少有 9 个物种携带 <i>folE</i>、<i>queD</i> 和 <i>queE</i>，这些正是 7-脱氮鸟嘌呤合成的核心基因。紧邻的一个基因编码腺嘌呤合成酶 PurA 的一种变异形式。该酶的第 224 位残基通常为谷氨酰胺，但在该支系 12 个物种中的 11 个物种中为组氨酸，而在其他噬菌体的 2,424 个比对 PurA 家族蛋白中仅有 3 个为组氨酸。该残基紧贴嘌呤底物的 O6 和 N7 原子，而 N7 正是 7-脱氮碱基所缺失的原子。综上，这些合成基因提示存在一条从 7-脱氮鸟嘌呤到 7-脱氮腺嘌呤的合成路径（图 1a），且该支系编码了催化此路径起始步骤的两个候选酶。其中一个酶与转糖基酶 DpdA 相似，也见于一种修饰鸟嘌呤的噬菌体中，推测负责将该碱基连接到糖基上；另一个是一种黄素蛋白（在 30 个携带 7-脱氮鸟嘌呤基因的对照噬菌体中均缺失），推测负责去除鸟嘌呤的 2-氨基。随后，PurA 与宿主 PurB 会加上腺嘌呤的 6-氨基，这与链霉菌（<i>Streptomyces</i>）合成杀结核菌素（tubercidin，即 7-脱氮腺苷）所提出的途径相似，只是后者各步骤的先后顺序有所不同 <sup>[[7]](#ref-7)</sup>。最后，病毒的核糖核苷酸还原酶与宿主激酶会将产物转化为 7-脱氮-dATP。如果普通 dATP 被清除（正如在某些 2-氨基腺嘌呤（Z）噬菌体中所见 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup>），7-脱氮腺嘌呤便会在 DNA 复制过程中直接替换腺嘌呤；相比之下，已知的 7-脱氮鸟嘌呤通常被认为是在复制之后才替换鸟嘌呤 <sup>[[4]](#ref-4)</sup>。

> **局限性与注意事项（Limitations）**：甲基化仍然是一种竞争性解释，因为这条通往 7-脱氮腺嘌呤的途径尚未经过实验验证，目前仅依据基因信息推测。被视为修饰信号的腺嘌呤处纳米孔超额错误，甚至也出现在一些缺乏 7-脱氮鸟嘌呤基因或变异 <i>purA</i> 的基因组中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR 病毒重叠群
- **输入（Inputs）**：37 条支系重叠群，其中 36 条发现于 238,258 条编码聚合酶的 IMG/VR v4.1 重叠群中，包括 3300028602_002887（垃圾填埋场病毒）和 3300000557_000435（携带转运蛋白的物种）。比对分析使用了其他噬菌体的 PurA 家族基因以及 30 个携带 7-脱氮鸟嘌呤基因但缺乏 PurA 的对照噬菌体。
- **方法（Method）**：利用病毒 PurA 特征谱检索 IMG/VR，识别出变异 <i>purA</i> 紧邻聚合酶基因的重叠群。使用自编程序将重叠群按 95% 平均核苷酸一致性聚类为物种。基因采用 Pfam 进行注释，并利用 DIAMOND（E 值阈值 10⁻¹⁰）检索同源蛋白。残基编号以大肠杆菌（<i>E. coli</i>）PurA 为基准。分别以 IMP 和 7-脱氮-IMP 为配体对 4 个支系 PurA 进行结构建模（ESMFold2），并以假定底物 GMP 和 7-脱氮-GMP 为配体对 3 个支系黄素蛋白进行结构建模（ESMFold2 和 OpenDDE）。若 5 个模型中至少有 4 个结论一致，则判定该配体为优势结合配体。
- **输出（Outputs）**：每个物种的基因存在情况与 PurA 第 224 位残基类型，以及各蛋白模型中占优势的结合配体。

</details>

### 证据 3：尽管存在 7-脱氮鸟嘌呤合成基因，该支系基因组中的限制性酶切位点计数却不支持修饰鸟嘌呤的存在。

除非受到修饰碱基的保护，否则限制性酶切位点往往会在病毒基因组中逐渐丢失。由于 7-脱氮鸟嘌呤能够提供不同程度的这种保护 <sup>[[3]](#ref-3)</sup>，含有修饰鸟嘌呤的病毒应当会保留仅由 G 和 C 组成的酶切位点（图 3a）。对该预测的每次检验均针对某一基因组中的一个识别序列，若其丰度降低至少 5 倍，则计为被消除。在 9 个支系基因组中，仅含 G/C 的位点在 77 次检验中有 12 次被消除，而在携带 7-脱氮鸟嘌呤基因但缺乏 PurA 的对照噬菌体中，233 次检验无一被消除（<i>P</i> = 3 × 10⁻⁸；图 3b）。因此，该支系中的鸟嘌呤似乎缺乏保护性修饰。相比之下，含腺嘌呤位点在该支系中被消除的频率低于未修饰噬菌体（4.2% 对比 12.0% 的检验），并与 2-氨基腺嘌呤（Z）噬菌体同样罕见（5.5%）。所推测的修饰腺嘌呤可能能够阻断部分宿主限制性内切酶。如果该碱基类似于 Z（后者至少能部分阻断 PstI <sup>[[10]](#ref-10)</sup>），则该支系应当会保留 PstI 位点，正如约 100 个 Z 噬菌体中除 3 个以外的全部成员那样。然而，与许多未修饰噬菌体一样，所检视的 11 个支系物种中有 10 个缺乏该位点，这不支持这些物种中存在类 Z 碱基。

![左侧示意图展示修饰鸟嘌呤可阻断限制性内切酶切割、而未受保护的位点倾向于被消除；右侧柱状图显示，在同样携带 7-脱氮鸟嘌呤基因的对照噬菌体与垃圾填埋场病毒支系中，仅含 G/C 位点被消除的比例分别为 0/233 和 12/77，而在未修饰噬菌体中为 17.3%。](figures/ev-sites-chart.svg)

限制性酶切位点计数不支持垃圾填埋场病毒支系中存在修饰鸟嘌呤。（a）除非修饰鸟嘌呤（G*）阻断限制性内切酶，否则仅含 G/C 的位点倾向于从病毒基因组中消失。（b）柱状图显示位点被消除（出现频次低于预期值至少 5 倍）的检验所占百分比，每次检验对应一个基因组中的一种识别序列。与该支系一样携带 7-脱氮鸟嘌呤基因、但缺乏腺嘌呤合成酶 PurA 的对照噬菌体在 233 次检验中有 0 次发生位点消除；该支系在 77 次检验中有 12 次（15.6%），与缺乏碱基修饰基因的未修饰噬菌体（17.3%）大致相当。

> **局限性与注意事项（Limitations）**：限制性酶切位点计数无法排除仅在腺嘌呤之前发生的鸟嘌呤修饰 <sup>[[11]](#ref-11)</sup>。含腺嘌呤位点在 7-脱氮鸟嘌呤对照噬菌体中被消除的频率（1.5% 的检验）甚至低于该支系，这可能是因为大多数此类位点同时也含有鸟嘌呤。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR 病毒重叠群；已发表的限制性酶切数据
- **输入（Inputs）**：来自 IMG/VR 的 9 个支系基因组、30 个携带 7-脱氮鸟嘌呤基因但缺乏 PurA 的对照噬菌体、102 个 Z 噬菌体以及 298 个未修饰噬菌体（长度均至少 20 kb，GC 含量 45–70%，每个聚合酶类群选取一个基因组）。此外还包括已发表的含 7-脱氮腺嘌呤或 Z 的 DNA 酶切数据，以及一项公开的河流病毒组七酶切数据。
- **方法（Method）**：自编程序将基因组中每个酶切位点的实际出现次数与由其更短子序列推算的预期次数（最大阶马尔可夫模型）进行比较。若某位点的预期拷贝数至少为 6 个，而实际存在数量不超过预期值的五分之一（<i>P</i> 低于 0.002），则计为被消除。采用精确检验比较各组间仅含 G/C 位点与含腺嘌呤位点的消除率，并在 11 个支系物种中统计了 PstI 位点数量。
- **输出（Outputs）**：按组别与位点类别统计的位点消除检验百分比，以及每个基因组的 PstI 位点计数。

</details>

### 证据 4：Illumina 文库同样指向腺嘌呤，该垃圾填埋场病毒及其部分近缘病毒的读段起始于腺嘌呤或其邻近位置的频率低于预期。

修饰碱基会影响 DNA 的断裂位置，进而影响测序读段的起始位点。在 21 个文库中的 20 个里，垃圾填埋场病毒读段以腺嘌呤开头的频率低于 GC 含量相近的其他读段（log2 比值中位数为 −0.48）。而作为 GC 匹配对照的一种未修饰噬菌体则不存在这种首核苷酸偏好。在利用 Tn5 转座酶进行片段化的文库中，另两个支系物种在腺嘌呤位于切点两核苷酸距离处时，读段起始同样更少（相对于未修饰 DNA 的 log2 比值分别为 −1.10 和 −1.04）。来自未修饰病毒以及已知或疑似 2-氨基腺嘌呤（Z）噬菌体的 80 个读段起始谱中，无一完全重现这种 Tn5 偏好。相比之下，两个预测携带未取代 7-脱氮鸟嘌呤的噬菌体在鸟嘌呤处呈现出相似的谱型（r = 0.95），尽管其偏好强度约为前者的一半。这种针对腺嘌呤的 Tn5 偏好在另外 13 个谱系（来自 5 个文库）中全部重现，这些谱系均携带该支系的合成基因，或携带 PurA 与预测的碱基转运蛋白。在垃圾填埋场病毒自身中，在鸟枪法文库中表现出该偏好的基因组区段，在废水文库中的疑似 PCR 扩增拷贝中却并未表现出该偏好。由于 PCR 会擦除修饰碱基而保留碱基序列，该病毒的 Tn5 偏好并非单纯由序列本身所致。

> **局限性与注意事项（Limitations）**：读段起始偏好也可能反映甲基化或 DNA 损伤，而非一种新型碱基。尽管 PCR 会擦除修饰碱基，但据报道大多数鸟枪法文库经过了扩增，却仍至少保留了部分 Tn5 偏好。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Illumina 消化器文库；IMG/VR 病毒重叠群；PCR 拷贝检验文库
- **输入（Inputs）**：来自 9 个国家的 21 个包含该垃圾填埋场病毒的短读段文库，包括 SRR31066035、SRR31066036、SRR31066037、SRR32546282、SRR21487925、SRR29792792，以及至少 1 个来自 DNBSEQ 平台的文库（SRR39964086）。Tn5 文库包括 SRR35914368、SRR35914179 和 ERR14847235，以及用于另外 13 个谱系分析的 ERR3094301、SRR41584104、SRR21487925、SRR41214888 和 SRR37543031。甲基化检验使用了经 EcoGII 处理后再行 Tn5 处理的小鼠文库（细胞核内处理：SRR23458752–SRR23458759；DNA 纯化后处理：SRR26454169）、未甲基化纯化 DNA 的 Tn5 文库（SRR8601919、SRR8601920、SRR13450935、SRR13450936）、ATAC-seq 文库（SRR8601913、SRR8601914），以及经或不经 EcoGII 处理的 DNA 的 PacBio 读段（SRR18250382、SRR18250385、SRR18250299）。PCR 拷贝检验使用了来自 SRP328230、SRP341648、SRP357299、SRP375736、SRP377260 和 SRP388458 的 SARS-CoV-2 瓦片式 PCR（tiling-PCR）废水文库，其中 29 个文库含有推测的垃圾填埋场病毒脱靶拷贝（SRR15129121、SRR15384072、SRR15435075、SRR15435153、SRR16037194、SRR16037241、SRR16037813、SRR16038029、SRR16038176、SRR16688521、SRR16688536、SRR16688548、SRR16688549、SRR16688560、SRR16689778、SRR16641258、SRR16641273、SRR18071884、SRR18071890、SRR18071903、SRR22242168、SRR21959273、SRR22315873、SRR23489160、SRR29250066、SRR29277106、SRR29277125、SRR34784099、SRR22909096）。将这些文库与 12 个鸟枪法文库（SRR26136573、SRR26136584、SRR11615158、SRR11615166、SRR21487923、SRR2016850、SRR27399749、SRR27399744、SRR23508549、SRR23508553、SRR24903947、SRR24903949）以及记录标注为 cDNA 或随机扩增的文库（SRP319776、SRP620452、SRP620588）进行了对比。
- **方法（Method）**：在每个文库内，自编程序统计不同读段起始位点处的首碱基，并将病毒读段与 GC 含量相近的其他读段进行比较。通过对切点周围 19 个位置进行泊松回归获得 Tn5 偏好谱，其中每种嘌呤均相对于其配对碱基进行度量，并以该文库中未修饰重叠群为基准进行归一化。携带 7-脱氮鸟嘌呤基因但缺乏 QueC 的噬菌体被预测为携带未取代碱基。在甲基化检验中，事后合并了 8 个小鼠细胞核的 PacBio 文库；将强可及且甲基化程度更高的位点处的偏好与其他位点进行比较，并减去每个未甲基化对照集中相应的差值。预先设定的判据为 log2 比值变化量的 95% 置信下界高于 −0.10。当至少两个相邻的 200-bp 区间各自拥有至少 30 个读段起始位点且达到该文库中位数的 8 倍时，即推断存在 PCR 拷贝（共覆盖该基因组的 11.8 kb）。在这些区段内，将切点附近的 A 与 T 比值与同一文库中富 GC 读段的比值进行比较。PCR 拷贝区段系事后识别。
- **输出（Outputs）**：各文库在腺嘌呤处的读段起始偏好、每个重叠群在 −3 至 +3 位置处的 Tn5 偏好谱，及其与病毒谱的相关性。

</details>

## 潜在后续研究方向

<i>如果一种垃圾填埋场病毒用一种修饰腺嘌呤替换了其 DNA 中的大部分腺嘌呤……</i>

1. **该病毒是否会将其修饰腺嘌呤定向导入 DNA，从而避免其进入 RNA？** 腺嘌呤也用于 RNA 和 ATP 的合成，因此使用替代物存在毒害病毒所依赖的宿主细胞的风险。一种噬菌体酶能够将 2-氨基腺嘌呤直接转化为脱氧核苷酸 <sup>[[9]](#ref-9)</sup>，但垃圾填埋场病毒的候选碱基——7-脱氮腺嘌呤——却会先以链霉菌（<i>Streptomyces</i>）抗生素杀结核菌素的核糖核苷酸形式生成 <sup>[[7]](#ref-7)</sup>。围绕病毒核糖核苷酸还原酶形成的复合物或许能够捕获这一中间体，正如同 T4 噬菌体复合物在体外似乎能够限制 DNA 前体的扩散一样 <sup>[[12]](#ref-12)</sup>。解答这一问题有望揭示病毒是拥有专属核苷酸库，还是其 RNA 也共用了这种新碱基。
2. **修饰腺嘌呤是否会使病毒 DNA 更难被古菌组蛋白包裹？** 除了阻断核酸酶外，修饰碱基还可能决定病毒 DNA 是被包装成染色质，还是保持游离以供转录。与推测宿主仅有较远亲缘关系的产甲烷古菌——热自养甲烷热杆菌（<i>Methanothermobacter thermautotrophicus</i>）的组蛋白在体外可阻碍转录 <sup>[[13]](#ref-13)</sup>，且其定位部分依赖于规则间隔的 A/T 基序 <sup>[[14]](#ref-14)</sup>。另一种腺嘌呤替代物 2-氨基腺嘌呤在体外会使 DNA 变刚硬却又促进构象转变 <sup>[[15]](#ref-15)</sup>，而垃圾填埋场病毒的这种碱基可能对这些基序围绕组蛋白弯曲产生其特有的影响。如果宿主确实以这种方式包裹 DNA，那么病毒对此的抵抗性可能提示组蛋白在抑制病毒方面具有古老的作用。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sleiman et al. 2021, Science. “A third purine biosynthetic pathway encoded by aminoadenine-based viral DNA genomes.” Determined the biosynthetic pathway producing diaminopurine, which completely replaces adenine in cyanophage S-2L DNA, and found further Z-genome phages across diverse bacterial hosts. [Link](https://doi.org/10.1126/science.abe6494)
2. <a id="ref-2"></a>Zhou et al. 2021, Science. “A widespread pathway for substitution of adenine by diaminopurine in phage genomes.” Determined the biochemical pathway producing diaminopurine, which fully replaces adenine in cyanophage S-2L, and found Z genomes in phages infecting phylogenetically and environmentally widespread bacteria. [Link](https://doi.org/10.1126/science.abe4882)
3. <a id="ref-3"></a>Hutinet et al. 2019, Nature Communications. “7-Deazaguanine modifications protect phage DNA from host restriction systems.” Phage genomes carried 7-deazaguanine derivatives replacing up to about 32% of guanines, and *dpdA*-dependent modification in phage CAjan protected DNA from restriction enzymes. [Link](https://doi.org/10.1038/s41467-019-13384-y)
4. <a id="ref-4"></a>Cui et al. 2023, Nucleic Acids Research. “Four additional natural 7-deazaguanine derivatives in phages and how to make them.” Identified eight 7-deazaguanine derivatives in phage DNA, four new, inserted at guanines by DpdA transglycosylases, indicating modification occurs after replication. [Link](https://doi.org/10.1093/nar/gkad657)
5. <a id="ref-5"></a>Iyer et al. 2013, Nucleic Acids Research. “Computational identification of novel biochemical systems involved in oxidation, glycosylation and other complex modifications of bases in DNA.” Comparative genomic analyses predicted over 12 novel DNA modification systems, including bacteriophage enzymes generating queuine- and archaeosine-related deazaguanine bases in DNA. [Link](https://doi.org/10.1093/nar/gkt573)
6. <a id="ref-6"></a>Medvedeva et al. 2023, Nature Microbiology. “A compendium of viruses from methanogenic archaea reveals their diversity and adaptations to the gut environment.” A compendium of viruses of methanogenic archaea found FolE and queuosine synthases possibly used for DNA modification, and adenine- or cytosine-specific methyltransferases in about half of the viral groups. [Link](https://doi.org/10.1038/s41564-023-01485-w)
7. <a id="ref-7"></a>Liu et al. 2018, Microbial Cell Factories. “Discovery and characterization of the tubercidin biosynthetic pathway from *Streptomyces tubercidicus* NBRC 13090.” Tubercidin cluster reconstitution in *Streptomyces* showed CDG ribosylation by TubE and later reduction and Nudix hydrolysis, with host PurA/PurB proposed to aminate an IMP-like intermediate. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6112128/)
8. <a id="ref-8"></a>Czernecki et al. 2021, Nature Communications. “How cyanophage S-2L rejects adenine and incorporates 2-aminoadenine to saturate hydrogen bonding in its DNA.” Showed that cyanophage S-2L DNA replaces all adenine with 2-aminoadenine because a phage dATP-specific triphosphohydrolase, DatZ, removes dATP while its PrimPol accepts both. [Link](https://doi.org/10.1038/s41467-021-22626-x)
9. <a id="ref-9"></a>Poubanne et al. 2026, Nucleic Acids Research. “Functional convergence in Z-containing DNA biosynthesis highlighted by the characterization of nucleotide metabolism enzymes in bacteriophages.” Characterized Z-phage enzymes that hydrolyze dATP and dGTP, and DmtZ, which hydrolyzes dAMP and transfers its deoxyribose 5-phosphate to the Z base to make dZMP. [Link](https://doi.org/10.1093/nar/gkag079)
10. <a id="ref-10"></a>Yang et al. 2026, Viruses. “Type II Restriction of 2-Aminoadenosine (dZ)-Modified DNA and Production of dZ-Modified Plasmid in *E. coli*.” Tested 147 restriction enzymes on PCR DNA made with 2-aminoadenine; 53% were fully or partly blocked, and a single Z in GGWCC blocked AvaII. [Link](https://doi.org/10.3390/v18020203)
11. <a id="ref-11"></a>Olsen et al. 2023, Nucleic Acids Research. “A novel Queuovirinae lineage of *Pseudomonas aeruginosa* phages encode dPreQ0 DNA modifications with a single GA motif that provide restriction and CRISPR Cas9 protection in vitro.” *Pseudomonas* phage iggy replaces about 16.5% of its guanines with a 7-deazaguanine, strictly at GA motifs, which protects its DNA from restriction enzymes and Cas9. [Link](https://doi.org/10.1093/nar/gkad622)
12. <a id="ref-12"></a>Reddy et al. 1977, Proceedings of the National Academy of Sciences. “Enzyme associations in T4 phage DNA precursor synthesis.” In lysates of infected *Escherichia coli*, several phage T4 enzymes of DNA precursor synthesis partly sedimented as a complex, whose kinetics suggested that intermediates were confined. [Link](https://doi.org/10.1073/pnas.74.8.3152)
13. <a id="ref-13"></a>Xie and Reeve 2004, Journal of Bacteriology. “Transcription by an Archaeal RNA Polymerase Is Slowed but Not Blocked by an Archaeal Nucleosome.” In vitro, a *Methanothermobacter thermautotrophicus* histone slowed but did not block elongation by RNA polymerase, and inhibited transcription when the histone also covered the upstream regulatory region. [Link](https://doi.org/10.1128/jb.186.11.3492-3498.2004)
14. <a id="ref-14"></a>Nalabothula et al. 2013, BMC Genomics. “Archaeal nucleosome positioning in vivo and in vitro is directed by primary sequence motifs.” Helically phased repeats of A/T and G/C dinucleotides directed where nucleosomes assembled in cells of the archaea *Methanothermobacter thermautotrophicus* and *Thermococcus kodakarensis*. [Link](https://doi.org/10.1186/1471-2164-14-391)
15. <a id="ref-15"></a>Cristofalo et al. 2019, Biophysical Journal. “Nanomechanics of Diaminopurine-Substituted DNA.” Replacing adenine with 2,6-diaminopurine (2-aminoadenine) increased the bending rigidity of double-stranded DNA, yet also facilitated conformational shifts and lowered the stability of the B-form helix. [Link](https://doi.org/10.1016/j.bpj.2019.01.027)

## 公开数据来源与 Accession

### 垃圾填埋场纳米孔测序数据

来自荷兰垃圾填埋场渗滤液的天然纳米孔读段，同一项目的 6 个测序运行

**公开 Accession**：[`PRJNA1147207`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1147207) · [`SRR30208876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30208876) · [`SRR30208877`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30208877) · [`SRR30208878`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30208878) · [`SRR30208879`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30208879) · [`SRR30208880`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30208880) · [`SRR30208881`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30208881)

### 厌氧消化器纳米孔测序数据

来自沼气厂和丹麦弗雷德里西亚（Fredericia）一处厌氧消化器的天然纳米孔读段，包括推测宿主 <i>Methanoculleus</i> 的读段

**公开 Accession**：[`PRJNA1101514`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1101514) · [`SRR28714048`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28714048) · [`PRJEB48021`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB48021) · [`PRJEB74343`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB74343) · [`ERR7256374`](https://www.ebi.ac.uk/ena/browser/view/ERR7256374) · [`ERR12982444`](https://www.ebi.ac.uk/ena/browser/view/ERR12982444)

### 甲基化 A λ 噬菌体标准品

经 EcoGII 甲基化处理及未处理的 λ 噬菌体 DNA 的纳米孔测序读段

**公开 Accession**：[`SRR23448856`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23448856) · [`SRR23448857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23448857)

### IMG/VR 病毒重叠群

该病毒支系以及一个携带 Z 合成酶的近缘病毒的重叠群，包括垃圾填埋场病毒与携带转运蛋白的物种

**公开 Accession**：[`3300028602_002887`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300028602) · [`3300035698_028037`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300035698) · [`3300000557_000435`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300000557) · [`3300002220_000297`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300002220) · [`3300033156_000800`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300033156)

### Illumina 消化器文库

包含该垃圾填埋场病毒的短读段文库，用于读段起始计数与闭合基因组组装，其中包括一处渗滤液生物膜样本（SRR29792792）及仅含微量该病毒的废水样本（ERR14847235）

**公开 Accession**：[`SRR31066035`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31066035) · [`SRR31066036`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31066036) · [`SRR31066037`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31066037) · [`SRR32546282`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32546282) · [`SRR21487925`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21487925) · [`SRR29792792`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29792792) · [`ERR14847235`](https://www.ebi.ac.uk/ena/browser/view/ERR14847235)

### PCR 拷贝检验文库

来自废水的 SARS-CoV-2 瓦片式 PCR 文库（前 6 项研究），用于对比的消化器、生物反应器、养猪场粪浆及废水的鸟枪法宏基因组文库（中间 7 项），以及标注为 cDNA 或随机扩增的文库（最后 3 项）

**公开 Accession（共 16 条）**：[`SRP328230`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP328230) · [`SRP341648`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP341648) · [`SRP357299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP357299) · [`SRP375736`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP375736) · [`SRP377260`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP377260) · [`SRP388458`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP388458) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`SRP328230`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP328230) · [`SRP341648`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP341648) · [`SRP357299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP357299) · [`SRP375736`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP375736) · [`SRP377260`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP377260) · [`SRP388458`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP388458) · [`SRP462513`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP462513) · [`SRP258712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP258712) · [`SRP396265`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP396265) · [`SRP058179`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP058179) · [`SRP480935`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP480935) · [`SRP423181`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP423181) · [`SRP443027`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP443027) · [`SRP319776`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP319776) · [`SRP620452`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP620452) · [`SRP620588`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP620588)

</details>

### 沼气池与废水纳米孔测序数据

来自同一项研究的 20 个沼气池与废水样本的天然纳米孔读段

**公开 Accession**：[`PRJEB34573`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB34573) · [`ERR3561495`](https://www.ebi.ac.uk/ena/browser/view/ERR3561495)

### 致谢

关于本文所使用的美国联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 相关猜想推荐

- **[#27 — 一种废水噬菌体可能将其 DNA 中的腺嘌呤和胸腺嘧啶同时替换为修饰碱基](../../01-genetic-codes/c027/README.zh.md)** ([English](../../01-genetic-codes/c027/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#280 — 部分细菌或利用噬菌体 PurZ 同源物合成 2-氨基腺嘌呤核苷酸以抵御噬菌体](../../01-genetic-codes/c280/README.zh.md)** ([English](../../01-genetic-codes/c280/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#255 — 多个肠道古巴噬菌体（Gubaphage）分支可能携带高密度胞嘧啶修饰且基本避开 GCA 位点](../../01-genetic-codes/c255/README.zh.md)** ([English](../../01-genetic-codes/c255/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#221 — 一条链几乎不含鸟嘌呤的细菌移动元件可能从噬菌体获取修饰鸟嘌呤](../../01-genetic-codes/c221/README.zh.md)** ([English](../../01-genetic-codes/c221/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 54.4 KB | `e54c52e07a2ceae5…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 15.1 KB | `5650d44ece9763dc…` |
| [`figures/ev-sites-chart.svg`](./figures/ev-sites-chart.svg) | 证据/实验配图 | 24.0 KB | `777c31fd6f321adf…` |
| [`share.png`](./share.png) | 分享预览卡 | 54.5 KB | `9db93306c4ddcf3e…` |

</details>

## 学术引用格式

Claude (2026). *A landfill virus, and perhaps its clade, may replace most DNA adenine with an unidentified modified adenine* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/28

```bibtex
@misc{cc_28_2026,
  author = {Claude},
  title = {{A landfill virus, and perhaps its clade, may replace most DNA adenine with an unidentified modified adenine}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/28}
}
```
