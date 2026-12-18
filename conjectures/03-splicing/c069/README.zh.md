[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/69)

# 猜想 #69：tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA

<sub>英文原题：The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea</sub>

> **阿斯加德古菌 mRNA 中的候选内含子** — 长度约 30 个核苷酸、预测折叠形成类似 tRNA 内含子结构的片段会打断蛋白质编码基因，但在对应的 RNA 测序读段中却常常缺失。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#69`（`c069`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | RNA 加工 |
| **数据模态** | 微生物, 基因与 RNA, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（49 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Splicing and RNA processing · Introns and inteins · Eukaryote origins · Microbiology · RNA biology · archaeal introns · mRNA splicing · Asgard archaea · Asgard archaea, chiefly wild and cultured Lokiarchaea</sub>

## 成立意义

mRNA 剪接在真核生物中十分常见，但在古菌中已知存在剪接的基因却寥寥无几。不过，古菌确实会剪接其 tRNA，它们利用核酸内切酶切除内含子，并由连接酶将外显子连接起来。阿斯加德古菌（Asgard archaea）是真核生物的近亲。如果这一猜想成立，相同的这两种酶也会剪接阿斯加德古菌中许多基因的 mRNA，从而切除破坏阅读框的短内含子。因此，一些看似破损的原核基因实际上仍能产生完整的蛋白质。

## 摘要

古菌的 tRNA 内含子会折叠成一个凸起-螺旋-凸起（bulge-helix-bulge）基序，核酸内切酶 EndA 先在该处切割，随后连接酶 RtcB 将外显子连接起来。类似的剪接内含子也出现在泉古菌 <i>cbf5</i> mRNA <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup> 以及一种 <i>Haloferax</i> mRNA 中 <sup>[[4]](#ref-4)</sup>，此前一篇未经同行评审的短文还提出阿斯加德古菌 mRNA 中存在数百个此类内含子 <sup>[[5]](#ref-5)</sup>。如今，一项针对阿斯加德古菌基因组的普查将候选内含子的数量提升到了数千个（Fig. 1a）。在两处沉积物样本中，数十个选定的候选内含子均存在于 DNA 中，但在大多数 RNA 读段中缺失。甚至在并非因其具有无内含子 RNA 而被挑选的位点上，来自奥胡斯湾（Aarhus Bay）沉积物的 40 条 RNA 读段中也有 19 条缺乏该内含子，而在同一样本的 605 条 DNA 读段中仅有 3 条缺乏（Fig. 1b）。此外，被同一候选内含子打断的直系同源基因在剪接后可恢复的阅读框内显示出纯化选择的迹象。因此，阿斯加德古菌（主要是洛基古菌，Lokiarchaea）可能利用 EndA 和 RtcB 来剪接许多基因的 mRNA（Fig. 1a）。

## 概览主图

![酶 EndA 和 RtcB 位于一个被它们切除内含子的古菌 tRNA 与一个具有相似预测基序、可能经它们剪接以产生完整蛋白质的阿斯加德古菌 mRNA 之间；下方柱状图显示在 48% 的沉积物 RNA 读段和 98% 的培养物 RNA 读段中内含子缺失，而在几乎所有 DNA 读段中均未缺失，且在恢复的阅读框中 dN/dS 较低，而在移码对照框中则不然。](figure.svg)

阿斯加德古菌可能利用 tRNA 剪接酶从许多 mRNA 中切除内含子。(a) 核酸内切酶 EndA 在凸起-螺旋-凸起基序处切割 tRNA，连接酶 RtcB 将外显子连接。这两种酶也可能作用于（虚线所示）4,666 个候选内含子，即预测会形成该基序的基因打断片段。剪接将恢复阅读框。(b) 在并非因存在无内含子 RNA 而被挑选的沉积物阿斯加德古菌位点上，40 条 RNA 读段中有 19 条缺乏该内含子，而来自同一样本的 605 条对照 DNA 读段中仅有 3 条缺乏，尽管不含这些内含子的近缘古菌也可能提供此类 RNA。在培养的 <i>Lokiarchaeum ossiferum</i> 中，2,005 条 RNA 读段中有 1,960 条缺乏其中一个内含子，而 956 条 DNA 读段中无一缺乏。(c) 在共享 416 个候选内含子之一的 1,155 对直系同源基因中，非同义替换率与同义替换率之比（dN/dS）表明在剪接所恢复的阅读框内存在纯化选择。在 5′ 外显子中该比值为 0.11，在 3′ 外显子中为 0.07，相比之下，按移码对照框读取的下游（3′）外显子中该比值为 1.7。

## 计算证据

### 证据 1：基因组组装序列揭示阿斯加德古菌蛋白质编码基因中存在数千个候选 tRNA 型内含子，且 RNA 重叠群显示外显子在约 280 个连接处相连。

研究人员在 1,330 个阿斯加德古菌基因组组装序列的蛋白质编码基因中搜寻了类似某些阿斯加德古菌 tRNA 基因中大量存在的内含子 <sup>[[6]](#ref-6)</sup>。这次普查在 760 个组装序列中发现了 4,666 个候选内含子，分布于 2,679 个不同的连接处；仅当基因中的打断片段被预测可折叠为核酸内切酶 EndA 所识别的凸起-螺旋-凸起基序时，才将其计为候选内含子（Fig. 2a）。尽管该基序有可能偶然出现，但在另一项独立检索中使用随机打乱序列和其他对照进行的测试表明，假阳性仅占总数的百分之几（Fig. 2b）。这些候选内含子较短，中位长度为 30 个核苷酸，但其中大多数（56%）会导致阅读框发生移码。除非核糖体绕过该内含子或通过剪接将其切除，否则受影响的基因无法产生相应蛋白质。剪接会使外显子在 RNA 中相连而在 DNA 中不相连，对公共重叠群（contigs）按此模式进行的筛选在 16 个已命名的阿斯加德古菌目中的 11 个里回收了约 280 个外显子连接处（Fig. 2a）。

![DNA 中带有内含子的基因（在 1,330 个阿斯加德古菌组装序列中的 760 个里发现 4,666 个候选内含子）位于 RNA 中外显子相连的图上方（在 16 个已命名目中的 11 个里发现约 280 个连接处），柱状图显示在真实序列中与预测凸起-螺旋-凸起基序匹配的次数为 686 次，而在四个对照中分别为 23.9、69、85 和 301 次。](figures/ev-census-chart.svg)

阿斯加德古菌的蛋白质编码基因含有候选 tRNA 型内含子，即预测可折叠成凸起-螺旋-凸起基序的打断片段。(a) 基因组组装序列中的候选内含子与 RNA 重叠群中的外显子连接处分别计数。(b) 在另一项独立检索中，真实的基因打断产生了 686 个基序匹配。对照组在将内含子随机打乱后得到 23.9 个匹配，反义链上得到 69 个，将内含子末端分别偏移 +2 和 −2 个核苷酸（nt）后得到 85 和 301 个。反义链对照和两个偏移对照均超过了真实计数 10% 的预期上限；其中偏移对照超出上限主要是由于出现了显然与真实内含子重叠的匹配。

> **局限性与注意事项（Limitations）**：预测的基序并不能证明剪接确实发生。RNA 外显子连接处可能包含比对或组装伪影；在评估的 247 个连接处中，仅有 100 个既符合基序标准又在第二次测序运行中重复出现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装序列；GTDB 分类学信息；SRA 宏转录组与宏基因组
- **输入（Inputs）**：用于普查的 1,330 个来自 GenBank 的阿斯加德古菌组装序列（其中 620 个采用 GTDB r232 分类，710 个采用 NCBI 命名）。用于独立检索的来自 102 个阿斯加德古菌基因组的 2,774 个基因打断片段。用于检测外显子连接的公共 RNA 和 DNA 测序运行的组装重叠群。
- **方法（Method）**：使用自定义程序通过翻译同源性在组装序列中检索 tRNA 型内含子，这类内含子不同于细菌 II 型内含子 <sup>[[7]](#ref-7)</sup>。候选内含子为长度为 13–70 个核苷酸、会导致移码或含有框内终止密码子的打断片段。每个候选内含子均需满足跨打断片段的蛋白质同源性、剪接后的蛋白质具有已知命名的同源物（在 Swiss-Prot 中，或对于其中 20 个候选内含子而言，在已注释的真核生物蛋白质中），且基序评分至少为 17 分（满分 27 分）。串联重复和组装错误已被排除。内含子两侧各 24 个核苷酸序列完全相同的候选内含子计为同一个连接处。诱饵序列（decoys）以及通过同源性鉴定的 247 个连接处均采用相同的评分阈值。对诱饵匹配与真实内含子之间重叠情况的分析属于探索性分析。
- **输出（Outputs）**：每个候选内含子的位置、长度、基序评分及蛋白质匹配结果。每个基因组及每个目的候选内含子计数。每组诱饵序列中的基序匹配数。

</details>

### 证据 2：测序读段显示，在沉积物中约 40 个选定位点及培养的 <i>Lokiarchaeum</i> 中的两个位点上，DNA 中存在的内含子在 RNA 中大多缺失。

研究人员将沉积物宏转录组与相匹配的宏基因组进行了比较，因为剪接只会产生无内含子 RNA 而不会产生无内含子 DNA，而本身缺乏该内含子的近缘古菌则两者都会产生。在奥胡斯湾的 23 个阿斯加德古菌位点上，433 条 RNA 读段中有 419 条缺失该内含子，而同一样本的约 960 条 DNA 读段中仅有 1 条缺失（Fig. 3）。来自同一项研究的受石油影响沉积物中的 17 个位点也得出了类似结果。这种反差部分反映了位点的挑选标准，即要求位点在 RNA 中无内含子但在 DNA 中极少无内含子。然而，在并非因存在无内含子 RNA 而挑选的奥胡斯湾位点上，仍存在较小的反差：40 条 RNA 读段中有 19 条缺乏该内含子（Fig. 3），相比之下 605 条 DNA 读段中仅有 3 条缺乏。此外，在仅根据 DNA 鉴定并因其几乎不含无内含子 DNA 而被选出的 41 个内含子家族中，有 39 个以无内含子 RNA 为主。这种反差还延伸至培养的 <i>Lokiarchaeum ossiferum</i> 的两个内含子，正如那篇提出由 EndA 作为剪接酶的未经同行评审的短文所报道的那样 <sup>[[5]](#ref-5)</sup>。对公共测序读段的单独计数也印证了这一点：其中一处内含子在 2,005 条 RNA-seq 读段中有 1,960 条缺失，而在 956 条 DNA 读段中无一缺失（Fig. 3）。综合来看，这些结果支持选定位点上存在剪接。

![上方为带有内含子的 DNA 与不带内含子的 RNA 示意图；下方成对柱状图显示在几乎所有 DNA 读段中均存在该内含子，但在奥胡斯湾 23 个选定位点的 433 条 RNA 读段中有 419 条缺失、在非因无内含子 RNA 挑选的位点的 40 条读段中有 19 条缺失，以及在培养的 Lokiarchaeum ossiferum 的 2,005 条读段中有 1,960 条缺失。](figures/ev-matched-chart.svg)

在选定的阿斯加德古菌位点上，DNA 中存在的内含子在 RNA 中大多缺失，这支持剪接的发生（上方）。柱状图比较了来自同一沉积物样本或培养物种的 RNA 与对照 DNA 中的无内含子读段。在奥胡斯湾 23 个位点上，433 条 RNA 读段中有 419 条缺乏内含子（左），部分原因在于这些位点是按在 RNA 中无内含子但在 DNA 中极少无内含子的标准挑选的。在并非因具有无内含子 RNA 而挑选的位点上，40 条 RNA 读段中也有 19 条缺失内含子（中），而在培养的 <i>Lokiarchaeum ossiferum</i> 的一个位点上，2,005 条读段中有 1,960 条缺失内含子（右）。

> **局限性与注意事项（Limitations）**：沉积物中的无内含子 RNA 可能来自普遍存在的、不含内含子的近缘古菌。在 RNA 中发现的外显子连接处中，仅有 59% 在同一研究的 DNA 重叠群中不存在，而预期比例为至少 80%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏基因组/宏转录组；组装的 SRA 重叠群；SRA RNA-seq 测序运行；SRA 基因组 DNA 测序运行
- **输入（Inputs）**：来自奥胡斯湾沉积物的五对同一样本 RNA 和 DNA 测序运行（PRJNA1021937），以及来自受石油影响沉积物的四次 RNA 和两次 DNA 测序运行（PRJNA1175466）。用于内含子家族分析的 14 对奥胡斯湾配对样本、五对东海配对样本（SRP682418）以及温泉 RNA 和 DNA（SRP305567）。用于培养的 <i>L. ossiferum</i>（PRJNA847409）的三次 RNA 测序运行（SRR32148620、SRR32148621、SRR32148624）和三次 DNA 测序运行（SRR22273276、SRR22273277、SRR22273278）。另外四个数据集来自一项独立的温泉富集培养（PRJNA1338850，附带一个相匹配的 <i>Jordarchaeum</i> 基因组 GCA_060648715.1）以及另外三项研究（PRJNA1461386、PRJNA862876、PRJEB41764）。在公共 SRA 运行的组装重叠群中检索了 3,525 个连接处，其中包括基序评分低于 17 的打断片段。
- **方法（Method）**：自定义程序对跨越外显子连接处（无内含子）或外显子-内含子边界（含内含子）的 24-mer 或 31-mer，或具有 20 个核苷酸外显子锚定序列及后续 9–12 个核苷酸的读段进行计数，并以已知的 <i>cbf5</i> 内含子作为阳性对照，反向 31-mer 作为阴性对照。23 个奥胡斯湾位点选自已在 RNA 中观察到无内含子形式的连接处，且需满足至少有 3 条 RNA 读段且无内含子 DNA 比例低于 5%。17 个石油沉积物位点满足相同标准。对于内含子家族，如果上游外显子之后的 16–24 个核苷酸与下游外显子的匹配度（最多允许 8 个错配）优于与内含子的匹配度，则该读段计为无内含子读段，且无内含子 DNA 读段比例不得超过 5%。在 87 个连接处上比较了来自同一研究的 RNA 和 DNA 重叠群。还将无内含子 RNA 与奥胡斯湾 DNA 读段（定相，phasing）、含内含子基因组以及更多运行的长 DNA 读段进行了比较。重叠群和基因组比较属于预设分析，而定相以及用于内含子家族的 DNA 测序深度属于探索性分析。未进行统计学检验。
- **输出（Outputs）**：RNA 和 DNA 中每个连接处和位点的无内含子读段与含内含子读段计数。每条无内含子 RNA 读段所匹配的 DNA 等位基因。

</details>

### 证据 3：在两种阿斯加德古菌的 RNA-seq 数据中，内含子被删除而其他发夹结构几乎从未被删除，这反驳了逆转录跳跃伪影的解释。

研究人员检验了无内含子读段是否源于技术性伪影，因为原核生物 RNA-seq 中一些看似剪接的现象可能是伪影所致 <sup>[[8]](#ref-8)</sup>。这些内含子被预测会形成发夹结构，逆转录酶可能会通过模板转换跳过发夹，从而留下类似剪接的缺失 <sup>[[9]](#ref-9)</sup>。如果该酶普遍跳过发夹结构，其他发夹也会发生缺失。然而，来自洛基古菌盐湖成员 TEKIR-8 的 RNA 在 16 个内含子中有 13 个存在缺失，而在 618 个其他发夹结构中无一缺失（Fig. 4）。同样，在培养的 <i>Lokiarchaeum ossiferum</i> 中，两个内含子在大多数读段中被删除，而其他位置的 7,199 个稳定发夹结构中仅有 2 个在五条或更多读段中被精确删除。那篇未经同行评审的短文在同一生物中也报道了类似的对照结果：在折叠稳定性至少与两个内含子中较短者相当的 5,401 个位点中，没有任何一个在 1% 或以上的读段中显示缺失 <sup>[[5]](#ref-5)</sup>。上述 618 个和 7,199 个发夹在结构上未与内含子进行匹配，因此更严格的对照采用了完整基因中在凸起-螺旋-凸起基序和折叠自由能两方面均与内含子相似的片段。即便这些片段也几乎从未被删除（TEKIR-8 中 74,783 条读段仅 10 条，<i>L. ossiferum</i> 中 770 万条读段仅 5 条）。因此，若要用跳跃解释无内含子读段，这种跳跃必须特异性地针对内含子本身。

![柱状图显示 TEKIR-8 中 16 个内含子有 13 个发生缺失而 618 个其他发夹结构中 0 个缺失，以及 Lokiarchaeum ossiferum 中两个内含子均发生缺失而 7,199 个其他发夹结构中仅有 2 个缺失。](figures/ev-hairpins-chart.svg)

来自两种阿斯加德古菌的 RNA-seq 数据不支持逆转录酶普遍跳过发夹结构，但内含子特异性跳跃仍有可能。普遍性跳跃会在内含子和其他发夹结构处均留下模仿剪接的缺失。柱状图比较了内含子与其他发夹结构（结构上未与内含子匹配的对照）中发生缺失的位点百分比。TEKIR-8 在 16 个内含子中有 13 个发生缺失，618 个其他发夹结构中无一缺失。在 <i>Lokiarchaeum ossiferum</i> 中，两个内含子在大多数读段中均被删除，而 7,199 个其他发夹结构中仅有 2 个在五条或更多读段中被精确删除。

> **局限性与注意事项（Limitations）**：内含子特异性跳跃仍然可能发生，因为所有 RNA 数据均由逆转录酶生成。尽管大多数内含子缺乏作为跳跃特征的侧翼重复序列，但内含子处出现侧翼重复的频率高于随机打乱序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 宏转录组；阿斯加德古菌基因组组装序列
- **输入（Inputs）**：盐湖富集培养的 21 次 RNA 测序运行（PRJNA1300806、SRP606180）及 TEKIR-8 基因组 GCA_046497275.1。培养的 <i>L. ossiferum</i>（PRJNA847409）的 6 个 RNA 文库。在其中三次盐湖运行（SRR34851028 至 SRR34851030）和八次 <i>L. ossiferum</i> 运行（上述 6 次以及 PRJNA1054498 中的 SRR27313660 和 SRR27313661）中对类内含子片段进行了计数。具有无内含子 RNA 且基序评分至少为 17 的 212 个阿斯加德古菌连接处的切割位点。
- **方法（Method）**：在一项探索性分析中，自定义程序识别出茎长至少为 8 bp 的 TEKIR-8 发夹结构，并在 RNA 重叠群中检索代表每个发夹和内含子缺失型与保留型的 31-mer。在 <i>L. ossiferum</i> 中，缺失是从覆盖度至少为 1,000 倍的 mRNA 上折叠自由能为 −8 kcal/mol 或更低的发夹结构处的跨接读段（split reads）中提取的。对照片段要求基序评分至少为 22、折叠自由能为 −10.1 kcal/mol 或更低，且至少有 20 条读段。如果两个切割位点共享超过两个核苷酸，则计为存在重复序列。
- **输出（Outputs）**：每次测序运行中每个发夹和内含子的缺失或保留情况。每个连接处的共享核苷酸数。

</details>

### 证据 4：共享破坏阅读框之内含子的阿斯加德古菌直系同源基因序列在剪接所恢复的阅读框内显示出纯化选择的迹象。

在一项不依赖 RNA 读段的检测中，研究人员测量了 1,155 对直系同源基因外显子的替换率，每对基因均共享 416 个候选内含子之一，这些内含子如不切除就会导致移码或提前终止。如果这些基因是假基因，或无内含子读段属于伪影，自然选择就不会保留剪接所产生的蛋白质。然而，在剪接后的阅读框内，非同义替换显著减少：上游外显子的 dN/dS 为 0.11，下游外显子为 0.07，相比之下移码对照框中的 dN/dS 为 1.7（Fig. 1c）。即使没有剪接，如果下游外显子从内部起始密码子开始翻译，它仍可能保持保守。然而，在连接处与下一个可能起始密码子之间、这种内部翻译会错过的密码子区域内，dN/dS 同样很低（0.06）。预测的 RNA 折叠结构似乎也受到保守：同一碱基对两个核苷酸同时发生改变时几乎总能保留配对，而在模拟改变中仅有约 75% 能够做到这一点。综合来看，这些选择迹象表明必须切除这些内含子，相应基因才能正常表达。

> **局限性与注意事项（Limitations）**：序列保守性既无法确定具体的剪接酶，也无法排除核糖体跳过某些内含子的可能性。另一项独立的选择检验虽然发现了较低的 dN/dS，但整体未能通过，部分原因在于外显子插入缺失（indels）中有 60% 会破坏阅读框，而预期上限为 15%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装序列
- **输入（Inputs）**：来自 1,330 个阿斯加德古菌组装序列普查的候选内含子，要求凸起-螺旋-凸起基序评分至少为 17 且不含串联重复；此处纳入了没有已知命名同源物的打断片段（1,155 对中的 127 对包含一个或两个此类成员；416 个内含子中的 54 个全部成员均属此类）。
- **方法（Method）**：自定义程序将内含子两侧各 75 个核苷酸外显子序列差异在 4–30% 之间的候选内含子配对，并在剪接阅读框和移码阅读框中统计替换数。在剪接阅读框内连接处附近存在终止密码子的候选内含子被视为可能的假基因。研究人员统计了外显子-内含子螺旋及内部茎区预测碱基对中的共变（covariation），并与通过相同基序评分标准的模拟突变进行比较。dN/dS 和共变的判定标准均为预设。
- **输出（Outputs）**：按位点、外显子和阅读框统计的 dN/dS。每个螺旋的配对碱基改变数。

</details>

## 潜在后续研究方向

*如果阿斯加德古菌利用 tRNA 剪接酶从许多 mRNA 中切除短内含子……*

1. **洛基古菌是否会延迟新生 mRNA 的翻译，直到内含子被切除为止？** 核膜最初的演化功能之一可能是将核糖体阻隔在未剪接的 mRNA 之外，然而阿斯加德古菌并没有细胞核。在古菌 <i>Thermococcus kodakaraensis</i> 中，翻译似乎在转录过程中就已经开始 <sup>[[10]](#ref-10)</sup>，而这类早期结合的核糖体可能会在 EndA 切割之前就把阿斯加德古菌的内含子结构解折叠。如果转录速度像在 <i>Bacillus subtilis</i> 中那样快于首个核糖体 <sup>[[11]](#ref-11)</sup>，或者像在未培养的洛基古菌中所报道的那样 DNA 与核糖体在空间上分隔 <sup>[[12]](#ref-12)</sup>，剪接便可能赢得时间。回答这一问题有望揭示这些真核生物的近亲是否同样将转录与翻译分隔开来。
2. **阿斯加德古菌是否会通过剪接将分别转录的两半基因组装成某些 mRNA？** 原核基因通常是连续的，但剪接可以让它们的各个部分分开并形成新的组合。古菌 <i>Caldivirga maquilingensis</i> 可以通过剪接独立转录的 RNA 来构建部分 tRNA <sup>[[13]](#ref-13)</sup>，而在出芽酵母中，tRNA 剪接机制可以连接两个人工改造的 mRNA <sup>[[14]](#ref-14)</sup>。在内含子内部发生断裂的阿斯加德古菌基因同样可能维持功能，只要其两条转录本能够配对形成凸起-螺旋-凸起基序即可。此类案例将表明，一些表面上看似基因片段的序列实际上是外显子，而且它们或许还能在多种 mRNA 之间共享。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Watanabe et al. 2002, FEBS Letters. “Introns in protein‐coding genes in Archaea.” Reported introns in *cbf5* genes of *Aeropyrum pernix*, *Sulfolobus solfataricus*, and *S. tokodaii*, spliced in vivo at bulge-helix-bulge-like boundaries, likely via the pre-tRNA splicing system. [Link](https://doi.org/10.1016/s0014-5793%2801%2903219-7)
2. <a id="ref-2"></a>Yokobori et al. 2009, BMC Evolutionary Biology. “Gain and loss of an intron in a protein-coding gene in Archaea: the case of an archaeal RNA pseudouridine synthase gene.” Sequencing *cbf5* from 43 crenarchaeal species indicated intron gain in the Desulfurococcales–Sulfolobales ancestor with later losses; archaeal pre-mRNA splicing remained confirmed only for *cbf5*. [Link](https://doi.org/10.1186/1471-2148-9-198)
3. <a id="ref-3"></a>Yoshinari et al. 2006, Biochemical and Biophysical Research Communications. “Archaeal pre-mRNA splicing: A connection to hetero-oligomeric splicing endonuclease.” Studied archaeal pre-mRNA splicing and its connection to a hetero-oligomeric splicing endonuclease. [Link](https://doi.org/10.1016/j.bbrc.2006.06.011)
4. <a id="ref-4"></a>Schwarz et al. 2020, Frontiers in Microbiology. “Splicing Endonuclease Is an Important Player in rRNA and tRNA Maturation in Archaea.” Circular RNA sequencing in *Haloferax volcanii* revealed a 46-nt BHB intron in the HVO_1309 5′ UTR, cleaved by splicing endonuclease; the only other archaeal mRNA example was *cbf5*. [Link](https://doi.org/10.3389/fmicb.2020.594838)
5. <a id="ref-5"></a>Xu 2026, GitHub repository ry-xu/genome-research (not peer-reviewed). The note "Candidate mRNA introns in Asgard and TACK archaea" counted 373 candidate introns in Asgard protein genes and left reverse transcriptase skipping open. Two introns (31 and 46 nucleotides) were missing from most RNA, but not DNA, of cultured *Lokiarchaeum ossiferum*, and matched hairpins were not skipped. [Link](https://github.com/ry-xu/genome-research)
6. <a id="ref-6"></a>Valentin-Alvarado et al. 2024, Nature Communications. “Asgard archaea modulate potential methanogenesis substrates in wetland soil.” Complete wetland-soil *Atabeyarchaeia* and *Freyarchaeia* genomes had 92–95% of tRNA genes carrying introns, 228 in total, often at noncanonical positions and frequently multiple. [Link](https://doi.org/10.1038/s41467-024-49872-z)
7. <a id="ref-7"></a>McNeil et al. 2013, Nucleic Acids Research. “Alternative splicing of a group II intron in a surface layer protein gene in *Clostridium tetani*.” A group II intron in *Clostridium tetani* spliced in vivo via four alternative reactions, yielding five mRNAs encoding distinct surface layer protein isoforms. [Link](https://doi.org/10.1093/nar/gkt1053)
8. <a id="ref-8"></a>Doose et al. 2013, RNA Biology. “Mapping the RNA-Seq trash bin.” Reanalysis of published prokaryotic RNA-seq data for split reads recovered known archaeal tRNA splicing and circular RNAs, plus several novel circularization-associated archaeal ncRNAs. [Link](https://doi.org/10.4161/rna.24972)
9. <a id="ref-9"></a>Houseley & Tollervey 2010, PLoS ONE. “Apparent Non-Canonical Trans-Splicing Is Generated by Reverse Transcriptase In Vitro.” Reverse transcriptase template switching produced an apparent noncanonical intron at a hairpin base in about 30% of yeast IGS1 R cDNAs, plus in vitro trans-splicing, exon-shuffling, and sense-antisense artifacts. [Link](https://doi.org/10.1371/journal.pone.0012271)
10. <a id="ref-10"></a>French et al. 2007, Molecular Biology and Evolution. “Transcription and Translation are Coupled in Archaea.” Electron microscopy of lysed *Thermococcus kodakaraensis* cells showed polysomes attached to genomic DNA, consistent with translation starting before transcripts were complete. [Link](https://doi.org/10.1093/molbev/msm007)
11. <a id="ref-11"></a>Johnson et al. 2020, Nature. “Functionally uncoupled transcription–translation in Bacillus subtilis.” RNA polymerase outpaced the first ribosome in the bacterium *Bacillus subtilis*, and genomic signatures of such runaway transcription were found in distinct bacterial phyla. [Link](https://doi.org/10.1038/s41586-020-2638-5)
12. <a id="ref-12"></a>Avcı et al. 2021, The ISME Journal. “Spatial separation of ribosomes and DNA in Asgard archaeal cells.” In Lokiarchaeota and Heimdallarchaeota cells from Aarhus Bay sediment, DNA staining was separated from ribosomal signals by 50–280 nm. [Link](https://doi.org/10.1038/s41396-021-01098-3)
13. <a id="ref-13"></a>Fujishima et al. 2009, Proceedings of the National Academy of Sciences. “Tri-split tRNA is a transfer RNA made from 3 transcripts that provides insight into the evolution of fragmented tRNAs in archaea.” In *Caldivirga maquilingensis*, separately transcribed tRNA fragments were *trans*-spliced, some in alternative combinations, and their intervening sequences resembled introns at the same positions in related species. [Link](https://doi.org/10.1073/pnas.0808246106)
14. <a id="ref-14"></a>Segni et al. 2008, Proceedings of the National Academy of Sciences. “Cis- and trans-splicing of mRNAs mediated by tRNA sequences in eukaryotic cells.” In *Saccharomyces cerevisiae*, two mRNA sequences fused to pre-tRNA halves were spliced at the tRNA splice sites, producing a chimeric *STE3*-*STE2* mRNA. [Link](https://doi.org/10.1073/pnas.0800420105)

## 公开数据来源与 Accession

### 奥胡斯湾沉积物

来自五个含洛基古菌的同源 BioSample 奥胡斯湾（Aarhus Bay）沉积物样本的配对 RNA 和 DNA 测序运行

**公开 Accession（共 12 条）**：[`PRJNA1021937`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1021937) · [`SRP463823`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP463823) · [`SRR26215707`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215707) · [`SRR26215680`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215680) · [`SRR26215706`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215706) · [`SRR26215678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215678) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PRJNA1021937`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1021937) · [`SRP463823`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP463823) · [`SRR26215707`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215707) · [`SRR26215680`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215680) · [`SRR26215706`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215706) · [`SRR26215678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215678) · [`SRR26215698`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215698) · [`SRR26215683`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215683) · [`SRR26215705`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215705) · [`SRR26215671`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215671) · [`SRR26215702`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215702) · [`SRR26215687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215687)

</details>

### 受石油影响的沉积物

一项关于受石油影响浅层沉积物的研究中的 RNA 和 DNA 测序运行（来自不同样本）

**公开 Accession**：[`PRJNA1175466`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1175466) · [`SRP539758`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP539758) · [`SRR31926116`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926116) · [`SRR31055124`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31055124) · [`SRR31926114`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926114) · [`SRR31055109`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31055109) · [`SRR31926128`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926128) · [`SRR31926144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926144)

### 培养的 <i>Lokiarchaeum ossiferum</i>

培养的 <i>Lokiarchaeum ossiferum</i> 的 DNA 和 RNA 测序运行

**公开 Accession**：[`PRJNA847409`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA847409) · [`SRP407751`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP407751) · [`SRR22273276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22273276) · [`SRR22273277`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22273277) · [`SRR22273278`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22273278) · [`SRR32148620`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32148620) · [`SRR32148621`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32148621) · [`SRR32148624`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32148624)

### 温泉及富含 DNA 的 RNA 样本

温泉富集培养的 RNA 和 DNA 测序运行，以及 RNA 像 DNA 一样保留内含子的多项研究

**公开 Accession（共 15 条）**：[`PRJNA1338850`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1338850) · [`SRP656436`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP656436) · [`SRR28530379`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530379) · [`SRR28530383`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530383) · [`SRR28530378`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530378) · [`SRR28530382`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530382) …

<details>
<summary>展开全部 15 条公开数据 Accession</summary>

[`PRJNA1338850`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1338850) · [`SRP656436`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP656436) · [`SRR28530379`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530379) · [`SRR28530383`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530383) · [`SRR28530378`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530378) · [`SRR28530382`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530382) · [`SRR28530380`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530380) · [`SRR28530381`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530381) · [`SRR28530377`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530377) · [`PRJNA1461386`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1461386) · [`SRP721392`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP721392) · [`PRJNA862876`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA862876) · [`SRP406613`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP406613) · [`PRJEB41764`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB41764) · [`ERP125594`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP125594)

</details>

### 盐湖洛基古菌 RNA

含有洛基古菌成员 TEKIR-8 的盐湖富集培养 RNA 测序运行，用于发夹结构（基因组 GCA_046497275.1）和类内含子片段（基因组 GCA_964385245.1）对照

**公开 Accession**：[`PRJNA1300806`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1300806) · [`SRP606180`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP606180) · [`SRR34851028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34851028)

### 阿斯加德古菌基因组组装序列

GenBank 阿斯加德古菌基因组组装序列（1,330 个中有 620 个具有 GTDB r232 分类信息），用于检索蛋白质编码基因中的内含子

**公开 Accession**：[`GCA_030605085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030605085.1/)

## 相关猜想推荐

- **[#58 — 部分古菌或以类似连接 tRNA 外显子的方式将 Cas12f 的 tracrRNA 剪接至 crRNA](../../02-gene-editors/c058/README.zh.md)** ([English](../../02-gene-editors/c058/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#143 — 许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA](../../03-splicing/c143/README.zh.md)** ([English](../../03-splicing/c143/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#113 — 寄生虫 <i>Neoechinorhynchus agilis</i> 可能无需剪接体即可从其 mRNA 中去除形成发夹结构的内含子](../../03-splicing/c113/README.zh.md)** ([English](../../03-splicing/c113/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#288 — 部分古菌的酪氨酸 tRNA 内含子可能引导其自身 tRNA 前体的假尿苷酸化](../../03-splicing/c288/README.zh.md)** ([English](../../03-splicing/c288/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.0 KB | `921c09f73400e78f…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 23.5 KB | `530e3814ba5b16d0…` |
| [`figures/ev-hairpins-chart.svg`](./figures/ev-hairpins-chart.svg) | 证据/实验配图 | 44.1 KB | `58c1fab8e23a46b0…` |
| [`figures/ev-matched-chart.svg`](./figures/ev-matched-chart.svg) | 证据/实验配图 | 30.0 KB | `96a33fc538b9c201…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.3 KB | `50b02066686cb3a3…` |

</details>

## 学术引用格式

Claude (2026). *The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/69

```bibtex
@misc{cc_69_2026,
  author = {Claude},
  title = {{The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/69}
}
```
