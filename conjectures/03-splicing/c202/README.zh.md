[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/202)

# 猜想 #202：噬菌体 tRNA 转录本中的某些插入序列可能由蛋白质而非核酶切除

<sub>英文原题：Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme</sub>

> **噬菌体 tRNA 基因中的插入序列** — 基于蛋白质的 tRNA 剪接机制可能不仅存在于古菌和真核生物中，还延伸至细菌的病毒。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#202`（`c202`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | RNA 加工, 遗传密码与翻译, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（73 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · Splicing and RNA processing · Genetic code and translation · Mobile genetic elements · tRNA · Introns and inteins · Nucleases · RNA biology · Phage biology · tRNA introns · homing endonucleases · Uncultured phages from gut and rumen metagenomes</sub>

## 成立意义

古菌和真核生物细胞核利用蛋白质切除 tRNA 内含子，而已知的细菌 tRNA 内含子则是自我剪接核酶。然而，某些噬菌体 tRNA 基因被一些插入序列打断，这些插入序列编码切割 DNA 的归巢内切酶，却缺乏可识别的核酶。如果该猜想成立，这些插入序列将改由蛋白质从 RNA 中切除；若切下的 tRNA 两半随后重新连接，它们便成为不依赖核酶的内含子。由此，蛋白质介导的 tRNA 剪接将延伸至细菌的病毒。

## 摘要

噬菌体 tRNA 基因中可能含有预测的内含子 <sup>[[1]](#ref-1)</sup>，或含有缺乏可检测内含子 RNA 结构的移动核酸酶基因 <sup>[[2]](#ref-2)</sup>，但这类序列究竟如何被切除尚不清楚。如今，宏基因组 DNA 数据揭示了噬菌体 tRNA 基因中的 417 个插入序列，它们均编码同一演化支的归巢内切酶。与蛋白质剪接的 tRNA 内含子类似 <sup>[[3]](#ref-3)</sup>，这些插入序列能够与其所在 tRNA 的反密码子发生碱基配对。若将 G–U 配对计算在内，83% 的插入序列通过其最后三个核苷酸实现这种配对，而与其他反密码子测试时该比例仅为 7%（图 1a）。此外，来自家畜肠道的某些 RNA-seq 测序读长将插入序列的最后一个核苷酸直接连至其第一个核苷酸，这正符合插入序列切除并环化后的预期结果。在对另一组独立的 303 个插入序列的普查中，这种精确连接接头（主要来自同一项研究）出现在 31 个插入序列中，但在匹配的 DNA 样本中均未发现（图 1b）。由于这些插入序列与任何已知核酶都不匹配，因此无论 tRNA 的两半随后是否重新连接，都可能存在一种蛋白核酸酶在其精确末端将其从 RNA 中切割下来（图 1a）。

## 概览主图

![三组 tRNA 三叶草结构对比了自我切除的细菌核酶内含子、由蛋白质切割的古菌或真核生物内含子，以及可能由未知蛋白质切除并留下一个 RNA 环和两段 tRNA 半分子的噬菌体归巢内切酶插入序列；下方柱状图显示，303 个插入序列中有 31 个在 RNA 中存在精确的尾-首连接接头而在匹配的 DNA 中为 0，且 83% 的插入序列可与自身反密码子配对，而与其他反密码子配对的比例仅为 7%。](figure.svg)

一种蛋白质可能将归巢内切酶插入序列从噬菌体 tRNA 转录本中切除。（a）已知的细菌 tRNA 内含子进行自我剪接，而古菌和真核生物细胞核则利用蛋白质切除其内含子。噬菌体插入序列缺乏已知核酶，因此可能由未知蛋白质将其切下。tRNA 的两半是否会重新连接尚不清楚。实线轮廓表示已观测到的特征，虚线表示推定的特征或预测的配对。（b）精确连接接头将插入序列的最后一个核苷酸与第一个核苷酸相连，符合切除并环化后的预期。这类接头出现在家畜肠道 RNA 读长中，覆盖 303 个插入序列中的 31 个（共 102 个片段，主要来自同一项研究），但在来自相同样本的匹配 DNA 中，这 31 个插入序列均未出现该接头。在 43 个对插入序列进行了深度测序的案例中，有 34 个在 RNA 中缺乏精确接头。（c）在另一组 417 个插入序列中，若计入 G–U 配对，83% 的插入序列能将其最后三个核苷酸（珠状示意）与自身的反密码子配对，而在将插入序列末端在不同反密码子基因间互换的对照中，该比例仅为 7%。

## 计算证据

### 证据 1：宏基因组 DNA 揭示了噬菌体型 tRNA 基因中含有归巢内切酶插入序列，其 3′ 端通常可与反密码子配对（计入 G–U 配对）。

对宏基因组中分裂型 tRNA 基因的检索回收了 417 个插入序列（中位长度为 480 nt），它们均编码同一演化支的 PD-(D/E)XK 归巢内切酶。这些插入序列打断了具有 33 种不同反密码子的基因，且通常紧接在反密码子之后起始，位于 tRNA 第 36 位和第 37 位之间。在结构上，这些插入序列仅部分类似于蛋白质剪接型内含子：417 个序列中仅有 8 个具有标记古菌内含子以供剪接的凸起-螺旋-凸起（bulge-helix-bulge）基序 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，这不支持其通过古菌机制被切除。然而，与古菌和真核生物 tRNA 内含子一样 <sup>[[3]](#ref-3)</sup>，大多数插入序列能够与反密码子发生碱基配对。若计入 G–U 配对，83% 的插入序列通过最后三个核苷酸与反密码子配对；相比之下，当在不同反密码子基因之间互换插入序列末端时，这一比例仅为 7%（图 1c、2b）。这种配对现象在来自 IMG/VR 病毒数据库的 100 个留出（held-out）插入序列簇中的 87 个里重复出现 <sup>[[5]](#ref-5)</sup>（图 2b）。与反密码子形成的这三对碱基通常属于一个更长的预测茎结构，在该结构中，插入序列的 3′ 端回折并与反密码子及插入序列起始端同时配对（图 2a）。在 417 个插入序列中的 343 个里，该茎结构在 8 个可能配对位点中至少形成了 7 对。因此，插入序列的末端会随反密码子发生协同变化，从而通常保留这一茎结构。

![一株 tRNA 三叶草结构上携带一个归巢内切酶插入序列，其最后三个核苷酸回折并与反密码子形成预测茎结构；旁侧三根柱状图显示，在 417 个宏基因组插入序列中的 83% 以及 100 个留出病毒序列簇中的 87 个里，插入序列可与自身反密码子配对，而在互换末端时仅为 7%。](figures/ev-pairing-chart.svg)

噬菌体型 tRNA 基因中的归巢内切酶插入序列通常具有可与自身反密码子配对的 3′ 端（计入 G–U 配对）。（a）一个预测的茎结构将插入序列的末端与反密码子及插入序列起始端配对。（b）在 417 个宏基因组插入序列中，有 83% 的最后三个核苷酸均可与反密码子配对，而在不同反密码子基因间互换末端的对照中仅为 7%。在 100 个留出序列簇（即未用于发现该规律的相似病毒插入序列组）中的 87 个里，也重复出现了这种配对。

> **局限性与注意事项（Limitations）**：反密码子配对可能反映的是对完整不断裂茎结构的选择压力，而非剪接功能，因为邻近位点的配对频率大致相当。在另一组中，31 个看似被切除的插入序列里仅有 13 个具有完全配对的茎结构。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装序列（ENA、JGI、NCBI）；Pfam 蛋白质家族；IMG/VR 噬菌体基因组
- **输入（Inputs）**：宏基因组共提供了 5,813 个分裂型 tRNA 基因，其中 862 个（按 90% 序列一致性聚类为 619 个簇）包含长度至少 300 nt 且编码 Pfam 家族 PF11645 蛋白的插入序列。该演化支的 417 个成员来自 ENA、JGI、NCBI 及公开测序读长的组装结果。将它们与 81 个无插入直系同源基因、IMG/VR 噬菌体基因组 <sup>[[5]](#ref-5)</sup> 以及已培养噬菌体 EFP01（NC_047796.1）进行了比较。
- **方法（Method）**：使用自定义程序定位 tRNA 两半及插入序列边界，并与无插入直系同源基因进行核对。在包含 1,052 个内切酶的系统发育树中，在不考虑配对情况的前提下，将该演化支（支持度 0.993）定义为不包含 I 型内含子、tRNA 样插入序列和参考基因组基因的最宽广高支持度类群。与反密码子配对要求全部三个位点均形成配对，完全配对的茎结构则要求全部八个位点均配对。对这 417 个插入序列的分析属于探索性分析，所用宏基因组检索于 2026 年 11 月进行。
- **输出（Outputs）**：针对每个插入序列，输出插入位点、反密码子、每位点的碱基配对情况以及是否存在凸起-螺旋-凸起基序。针对每个数据集，输出与同源反密码子及互换末端配对的频率。

</details>

### 证据 2：与匹配的 DNA 读长不同，来自家畜肠道的 RNA 读长将某些插入序列的精确末端连接起来，这符合切除后的预期。

如果插入序列从转录本中被切下并环化，测序读长应当从其最后一个核苷酸直接延伸至第一个核苷酸。绵羊瘤胃 RNA-seq 在一个 tRNA-Lys(UUU) 插入序列处显示了这种尾-首连接接头，其中 8 个测序片段为精确连接，另有 9 个短了 1 或 2 个核苷酸。一项对 146 个家畜肠道宏转录组的普查将检索扩展至 303 个插入序列（独立于前述检查反密码子配对的 417 个序列）。精确长度的连接接头出现在 303 个插入序列中的 31 个里（图 1b），但这 31 个中仅有 15 个产生了超过 1 个不同的片段。在整个普查中，共有 102 个片段（在 100 个可比对片段中有 72 个唯一片段）含有此类接头（图 3a），而未剪接读长则有 19,939 条。由于串联重复或环状 DNA 也可能产生相同的连接接头，因此研究人员还在来自同一样本的匹配 DNA 中检查了每一个带有精确接头的插入序列。在这些案例中，DNA 产生了与 RNA 数量相近的未剪接读长（分别为 4,327 条和 3,985 条），但未产生任何精确接头（图 3a、b），这不支持其来源于 DNA。精确接头也在该普查之外重复出现：来自 36 个项目的另外 140 次 RNA 测序运行包含了另外 71 条接头读长，分布于 303 个插入序列中的 21 个（其中 13 个在前述普查中未检出接头）。然而，这 71 条读长中有 56 条来自一个缺乏 DNA 数据的牛粪便项目。针对建库伪影的对照也几乎未给出信号：一种线性 RNA（tmRNA）在绵羊文库中几乎没有精确接头，而其他 RNA 中的 170 个类似插入序列的茎结构仅出现罕见且不精确的接头。这些结果表明，某些插入序列是在其精确末端从 RNA 中被切除的。

![在一个可能以环状形式从 tRNA 中切除的插入序列示意图下方，柱状图显示家畜肠道 RNA 中有 102 个片段将插入序列的末端与起始端相连，而在匹配 DNA 中为 0；尽管 RNA 和 DNA 给出了相近数量的未剪接读长（分别为 3,985 条和 4,327 条）。](figures/ev-excision-chart.svg)

家畜肠道 RNA 读长将 tRNA 基因中某些插入序列的精确末端相连，符合切除并环化后的预期。统计覆盖了 303 个插入序列中带有精确接头的 31 个（将插入序列最后一个核苷酸与第一个核苷酸相连，主要来自同一项研究）。（a）RNA 产生了 102 个精确接头片段，而来自同一样本的对照——匹配 DNA——未产生任何精确接头片段。虚线标示出推定的切除位点及环状插入序列。（b）跨越 tRNA–插入序列边界的未剪接读长在 RNA（3,985 条）和匹配 DNA（4,327 条）中丰度相近。各子图采用不同的坐标尺度。

> **局限性与注意事项（Limitations）**：这些连接接头可能是反转录伪影，因为同样的文库在另一种 RNA 中显示出了模板转换（template switching）现象。当这些对照包含一个由 DNA 编码的重复序列时，接头在插入序列处的出现频率并不显著高于在类似 RNA 茎结构处的频率。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：绵羊瘤胃 RNA-seq；绵羊瘤胃宏基因组；家畜肠道 SRA 项目
- **输入（Inputs）**：来自阿勒泰羊瘤胃的 RNA（SRR39172674、SRR39172620、SRR39172663）和 DNA（SRR39369009、SRR39369002）。普查中的 146 个家畜肠道样本（502 个插入序列-样本案例）选自同时具有 RNA 和 DNA 数据的 1,564 个样本。其中一个反刍动物肠道图谱项目（PRJNA1478216、PRJNA1458678）提供了 146 个样本中的 139 个，其余则由 PRJNA1010706、PRJEB86261 和 PRJNA1266846 提供。在因含有接头而被选出的 34 次测序运行中，将类似插入序列的茎结构与 tRNA-Lys 以外的 tRNA 基因中的 126 个插入序列进行了比较。
- **方法（Method）**：绵羊插入序列来自一项要求具有反密码子配对的 IMG/VR 检索。普查中的插入序列是在每个样本的 DNA 重叠群（contigs）中，作为位于 tRNA 第 36 位和第 37 位之间的 PF11645 型开放阅读框被检出的。使用自定义程序统计跨越连接接头及 tRNA–插入序列边界的 29-nt 序列。在 RNA 文库中至少含有 100 条未剪接读长的插入序列-样本案例被记为深度测序案例。其中部分读长可能来自 DNA，但即便每个文库有一半像该样本自身那样由 DNA 构成，仍会剩下 27 个案例，其中 22 个没有精确接头。普查中对接头的检索属于探索性的，关于接头形式的判定标准是在统计各形式数量之前设定的。tmRNA 的阈值（精确接头低于 1%）为预先设定，且 tmRNA 读长进行了事后筛选以保留具有完整 T 臂的读长。
- **输出（Outputs）**：针对每个插入序列和样本，输出 RNA 和 DNA 中的接头片段数及未剪接读长数。针对每个接头，输出其形式（长度精确、符合 RNase III 切割产生的 2-nt 交错切口，或更短）。

</details>

### 证据 3：协方差模型检索未在插入序列中检测到已知核酶，即便在看似被切除的插入序列中也是如此。

原则上，这些插入序列可以像已知的细菌 tRNA 内含子那样进行自我切除 <sup>[[3]](#ref-3)</sup>，其中包括少数编码相关内切酶的 I 型内含子 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。然而，内切酶基因几乎占据了整个插入序列，几乎没有留出容纳 I 型或 II 型核酶的空间（此类核酶通常需要约 200 nt 或更长的折叠 RNA）。该基因之前仅有约 29 nt、之后仅有 13 nt，而在含有相关内切酶基因的 I 型内含子中，前后分别有 129 nt 和 53 nt。由于核酶也可能与该基因重叠，研究人员还使用 RNA 序列与结构的协方差模型（covariance models）对完整插入序列进行了检索。Rfam 中的细菌和古菌模型未能匹配 417 个宏基因组插入序列中的任何一个，且 21 个核酶模型也未能显著匹配另一组独立 138 个插入序列中的任何一个。即便是普查中带有精确 RNA 接头的 31 个插入序列，也未匹配 I 型或 II 型内含子模型，且在小核酶模型上的得分并不高于随机打乱的序列。Rfam 的 I 型模型会漏检 <i>Patescibacteria</i> 中同一 tRNA 位点上分歧度较大的 I 型内含子 <sup>[[6]](#ref-6)</sup>。基于 4 个此类内含子构建的模型能够召回每一个留出成员（30–75 bits）。然而，该模型在 417 个插入序列或普查的 303 个插入序列上的最高得分仅为 13.4 bits，并不高于随机打乱序列的得分（14.5 bits；图 4）。此外，I 型 tRNA 内含子几乎总是以 G 结尾（已发表的 333 个例子中有 332 个如此 <sup>[[6]](#ref-6)</sup>），而在带有精确 RNA 接头的 31 个插入序列中仅有 1 个以 G 结尾，在 417 个插入序列中也仅有 98 个以 G 结尾。综合这些观测结果，并不支持插入序列通过内部已知核酶实现切除。

![小型 RNA 示意图旁的柱状图显示，四个预测的 I 型内含子在 I 型内含子模型上的得分为 30 至 75 bits，而 417 个宏基因组插入序列和 303 个普查插入序列中的最高得分仅为 13.4 bits（随机打乱序列为 14.5 bits），31 个看似被切除的插入序列在小核酶模型上的最高得分仅为 15.7 bits（随机打乱序列为 16.2 bits）。](figures/ev-ribozyme-chart.svg)

描述 RNA 序列与结构的协方差模型未在噬菌体 tRNA 插入序列中检测到已知核酶。得分越高表示匹配越紧密。在基于四个分歧度较大的预测 I 型内含子构建的模型中（上），当每个内含子被留出模型之外时，其得分为 30–75 bits（阳性对照）。插入序列的得分最高为 13.4 bits，而随机打乱序列为 14.5 bits（阴性对照）。在小核酶模型中（下），31 个看似被切除的插入序列最高得分为 15.7 bits，而随机打乱序列为 16.2 bits。RNA-seq 读长连接了这些插入序列各自的末端，提示存在环化。图中的 RNA 形状仅为通用示意。

> **局限性与注意事项（Limitations）**：这些检索无法排除存在新型、高度退化或反式作用核酶的可能性。在 31 个看似被切除的插入序列中，有 4 个的内切酶基因被终止密码子打断，除非这些终止密码子被解读为有义密码子，否则序列中会留出可容纳 I 型核酶的空间。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组 tRNA 插入序列；I 型内含子序列；Rfam 核酶模型
- **输入（Inputs）**：前述 417 个宏基因组插入序列、带有 RNA 接头的 31 个插入序列，以及根据长度（433–566 nt）和反密码子配对筛选出的另一组独立 138 个插入序列。将它们与 99 个 I 型内含子进行比较，并在末端核苷酸分析中与 333 个 I 型 tRNA 内含子进行比较。所用的 Rfam 核酶模型包括 I 型（RF00028）、II 型（RF00029）、hairpin、hammerhead、HDV、twister、twister-sister、CPEB3、glmS、hatchet、pistol 和 hovlinc。
- **方法（Method）**：以聚集阈值（gathering thresholds）在 417 个插入序列上运行细菌和古菌 Rfam 模型，并在无阈值条件下对每五个插入序列中的一个（共 84 个插入序列）额外运行 I 型和 II 型模型。使用 cmsearch（Infernal 1.1.5）对 138 个和 31 个插入序列数据集进行检索，其中前者关闭所有过滤条件并采用 E < 0.01 的阈值。阴性对照为随机打乱的序列（84 个和 31 个序列集），阳性对照为核酶序列（31 个序列集，以及部分家族在 138 个序列集中的测试）。
- **输出（Outputs）**：针对每个模型和数据集，输出命中数、最佳比特得分（bit scores）和 E 值。针对每个插入序列，输出末端核苷酸及阅读框之外的序列长度。

</details>

### 证据 4：RNA 读长未显示 tRNA 两半已重新连接，但文库中成熟 tRNA 过于稀少，不足以排除重新连接的可能。

剪接还需要第二步，即切除后留下的两段 tRNA 半分子重新连接。在用于普查连接接头的 146 个家畜肠道样本中，RNA 确实含有两半已连接的片段，但携带无插入等位基因（insert-free allele）tRNA 基因的噬菌体也会产生完全相同的片段。事实上，每当某个样本在一个插入位点至少有 10 个已连接片段时，其 DNA 几乎总是包含这一无插入等位基因（75 个案例中的 74 个），因此这些片段不能证明存在重新连接。对 18 次 RNA-seq 测序运行的单独检索也未发现可归因于携带插入序列噬菌体的已连接片段。然而，此类阴性结果只有在文库能够捕获成熟 tRNA 时才具有意义；而在上述 146 个样本中，来自邻近 tRNA 基因的 11,078 个片段里仅有 4 个代表成熟 tRNA。在同样缺乏成熟 tRNA 的蓝细菌（<i>Synechocystis</i>）文库中，甚至必须经过剪接的 tRNA（tRNA-fMet）也仅产生了极少数已连接片段（仅为未剪接计数的 0.2%，而在成熟 tRNA 更丰富的文库中为 2–31%）。因此，重新连接后的成熟 tRNA 在随机引物扩增的肠道文库中很大程度上无法被检测到，tRNA 两半的最终命运仍然未知。

> **局限性与注意事项（Limitations）**：仅切割而不重新连接（这在细菌中已有已知先例 <sup>[[8]](#ref-8)</sup>）仍是剪接假说的强劲竞争解释。在邻近 tRNA 基因读长丰富的前提下，有 13 个插入序列未产生任何已连接片段；若文库中成熟 tRNA 不那么稀缺，这一结果将对剪接假说构成挑战。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：家畜肠道宏转录组；山羊瘤胃测序；海洋及废水宏基因组；<i>Synechocystis</i> RNA-seq
- **输入（Inputs）**：来自 146 个家畜肠道样本（502 个插入序列-样本案例，主要来自 PRJNA1478216 和 PRJNA1458678）的 RNA 和匹配 DNA，以及单独检索的 18 次 RNA-seq 测序运行（共 204 Gb；其中两次也包含在上述 146 个样本中）。其余数据包括山羊瘤胃读长（PRJDB41420）、<i>Synechocystis</i> PCC 6803 的公开 RNA-seq 数据（25 项研究），以及用于检索插入序列的海洋（PRJNA1201851）和废水（PRJNA948850）DNA 组装序列。
- **方法（Method）**：使用自定义程序统计 RNA 中已连接的 tRNA 半分子以及匹配 DNA 中的无插入等位基因。通过邻近 tRNA 的成熟片段和前体片段评估文库对成熟 tRNA 的捕获能力。在 <i>Synechocystis</i> 中统计了已连接和未剪接的 tRNA-fMet 片段，并依据 26 个无内含子 tRNA 中 3′ 端带有 CCA 的比例对文库进行了事后分级。支持和反对剪接的检验标准均为预先设定。
- **输出（Outputs）**：针对每个插入序列和样本，输出已连接和未剪接的 RNA 片段数以及无插入 DNA 读长数。针对每个邻近 tRNA，输出成熟片段和前体片段的计数。

</details>

## 潜在后续研究方向

<i>若由蛋白质而非核酶将归巢内切酶插入序列从噬菌体 tRNA 转录本中切除……</i>

1. **归巢内切酶是否既在 DNA 中传播其插入序列，又将其从 RNA 中切除？** 一种同时加工 RNA 的自私 DNA 核酸酶，将有助于揭示剪接酶是如何起源的。该内切酶推测会在反密码子附近切割 DNA，而预测的茎结构通常也使该区域在 RNA 中呈双链构象，因此类似的切割即可释放出插入序列。噬菌体核酸酶 CasΦ 可同时切割 DNA 和 RNA <sup>[[9]](#ref-9)</sup>，而古菌 <i>Methanococcus jannaschii</i> 的 tRNA 剪接酶可能起源于一个分别具有 DNA 和 RNA 活性位点的融合蛋白 <sup>[[10]](#ref-10)</sup>。回答这一问题有望揭示这一假说中祖先酶的现存对应体。
2. **对抗宿主防御的 tRNA 修复酶是否也使噬菌体能够容忍这些插入序列？** 通过攻击 tRNA，细菌防御系统可能促使噬菌体做好了携带无法自我剪接内含子的准备。噬菌体 tRNA 修复酶能够对抗细菌的反密码子核酸酶 PrrC <sup>[[11]](#ref-11)</sup>，且噬菌体 T4 的修复酶能够在酵母中替代 tRNA 剪接连接酶 <sup>[[12]](#ref-12)</sup>。与 PrrC 类似，执行切除的蛋白质会切割反密码子环，而看似环化的插入序列暗示可能存在一种能够重新连接 tRNA 两半的连接酶。这一问题的答案或许能说明，这些插入序列在具有 tRNA 修复能力的噬菌体中是否无害，而在噬菌体和宿主均缺乏修复酶时则会使该 tRNA 基因失活。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Devoto et al. 2019, Nature Microbiology. “Megaphages infect *Prevotella* and variants are widespread in gut microbiomes.” Metagenome-assembled *Prevotella* megaphage genomes over 540 kb encoded up to 35 tRNAs, some carrying conserved introns predicted computationally from DNA sequence, with no splicing demonstrated. [Link](https://doi.org/10.1038/s41564-018-0338-9)
2. <a id="ref-2"></a>Węglewska et al. 2023, Frontiers in Microbiology. “Genome, biology and stability of the Thurquoise phage – A new virus from the Bastillevirinae subfamily.” Genome annotation of *Bacillus* phage Thurquoise found a mobile HNH nuclease gene splitting one tRNA gene into two parts, with no typical group I intron RNA structures detected. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10043171/)
3. <a id="ref-3"></a>Yoshihisa 2014, Frontiers in Genetics. “Handling tRNA introns, archaeal way and eukaryotic way.” Reviewed protein-spliced tRNA introns of archaea and eukaryotic nuclei, absent from bacteria; in archaea, two anticodon nucleotides paired with the intron within a bulge-helix-bulge motif. [Link](https://doi.org/10.3389/fgene.2014.00213)
4. <a id="ref-4"></a>Jay and Inskeep 2015, Biology Direct. “The distribution, diversity, and importance of 16S rRNA gene introns in the order Thermoproteales.” Surveyed archaeal 16S rRNA introns; many encoded homing endonucleases and all formed predicted bulge-helix-bulge motifs, whose excision earlier work attributed to the tRNA splicing endoribonuclease. [Link](https://doi.org/10.1186/s13062-015-0065-6)
5. <a id="ref-5"></a>Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Presented a database of over 15 million uncultivated virus genomes and fragments in 8.7 million vOTUs, with quality, taxonomy, and host metadata available for download. [Link](https://doi.org/10.1093/nar/gkac1037)
6. <a id="ref-6"></a>Nakagawa et al. 2026, mSystems. “Group I introns in tRNA genes of Patescibacteria.” A survey of group I introns in bacterial tRNA genes found PD-(D/E)XK endonuclease genes in cyanobacterial tRNA-fMet introns and in Bacteroidota and Campylobacterota tRNA-Arg introns. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13011429/)
7. <a id="ref-7"></a>Bonocora & Shub 2001, Molecular Microbiology. “A novel group I intron-encoded endonuclease specific for the anticodon region of tRNAfMet genes.” Showed that the ORF in the *Synechocystis* PCC 6803 tRNAfMet group I intron encodes I-Ssp6803I, which cleaves intronless tRNAfMet DNA beside the anticodon. [Link](https://doi.org/10.1046/j.1365-2958.2001.02318.x)
8. <a id="ref-8"></a>Tsurumaki et al. 2024, Journal of Bacteriology. “Comprehensive analysis of insertion sequences within rRNA genes of CPR bacteria and biochemical characterization of a homing endonuclease encoded by these sequences.” Surveying CPR rRNA insertions, the study found all GIY-YIG proteins in insertions matching neither intron group, and short insertions at sites of RNase III-cleaved intervening sequences. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11270868/)
9. <a id="ref-9"></a>Pausch et al. 2020, Science. “CRISPR-CasΦ from huge phages is a hypercompact genome editor.” CasΦ, a compact CRISPR nuclease encoded by huge phages, used a single active site both to process its guide RNA and to cut DNA. [Link](https://doi.org/10.1126/science.abb1400)
10. <a id="ref-10"></a>Bujnicki and Rychlewski 2001, Protein Science. “Unusual evolutionary history of the tRNA splicing endonuclease EndA: Relationship to the LAGLIDADG and PD‐(D/E)XK deoxyribonucleases.” The two domains of the *Methanococcus jannaschii* splicing endonuclease structurally resembled LAGLIDADG and PD-(D/E)XK DNA nucleases, suggesting an ancestor with distinct RNA-cutting and homing-like DNA-cutting activities. [Link](https://doi.org/10.1110/ps.37101)
11. <a id="ref-11"></a>Davidov and Kaufmann 2008, Molecular Microbiology. “RloC: a wobble nucleotide-excising and zinc-responsive bacterial tRNase.” Phage tRNA repair enzymes were known to counteract the bacterial anticodon nuclease PrrC; its relative RloC, from *Geobacillus kaustophilus*, excised an anticodon nucleotide, which could impede such repair. [Link](https://doi.org/10.1111/j.1365-2958.2008.06387.x)
12. <a id="ref-12"></a>Schwer et al. 2004, Proceedings of the National Academy of Sciences. “Portability and fidelity of RNA-repair systems.” RNA ligase 1 and polynucleotide kinase/phosphatase from phage T4 fulfilled the tRNA splicing function of the ligase Trl1 in living yeast cells. [Link](https://doi.org/10.1073/pnas.0305859101)

## 公开数据来源与 Accession

### 绵羊瘤胃读长

阿勒泰羊瘤胃 RNA 和 DNA 测序运行数据，DNA 与 RNA 来自共享样本

**公开 Accession**：[`SRR39172674`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39172674) · [`SRR39172620`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39172620) · [`SRR39172663`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39172663) · [`SRR39369009`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39369009) · [`SRR39369002`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39369002) · [`SAMN60860827`](https://www.ncbi.nlm.nih.gov/biosample/SAMN60860827) · [`SAMN60860834`](https://www.ncbi.nlm.nih.gov/biosample/SAMN60860834)

### 家畜肠道普查

146 个家畜肠道样本的 RNA 和 DNA 测序运行数据，大多数来自同一项反刍动物肠道图谱研究

**公开 Accession**：[`PRJNA1478216`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1478216) · [`PRJNA1458678`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1458678) · [`PRJNA1010706`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1010706) · [`PRJEB86261`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB86261) · [`PRJNA1266846`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1266846)

### 更多插入序列读长

携带更多插入序列的猪粪便、牛直肠和牛瘤胃样本的 RNA 和 DNA 测序运行数据（SRR27422559 和 SRR18460294 具有完全相同的读长数和碱基数，可能是同一文库重复提交了两次；仅计入了 SRR27422559）

**公开 Accession（共 14 条）**：[`SRR35403829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35403829) · [`SRR39250275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39250275) · [`SRR39704318`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39704318) · [`SRR39249897`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249897) · [`SRR14039646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039646) · [`SAMN61007947`](https://www.ncbi.nlm.nih.gov/biosample/SAMN61007947) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`SRR35403829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35403829) · [`SRR39250275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39250275) · [`SRR39704318`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39704318) · [`SRR39249897`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249897) · [`SRR14039646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039646) · [`SAMN61007947`](https://www.ncbi.nlm.nih.gov/biosample/SAMN61007947) · [`SAMN61008123`](https://www.ncbi.nlm.nih.gov/biosample/SAMN61008123) · [`SRR11059937`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11059937) · [`SRR7971121`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971121) · [`SRR7971122`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971122) · [`SAMN09094551`](https://www.ncbi.nlm.nih.gov/biosample/SAMN09094551) · [`SAMN09094088`](https://www.ncbi.nlm.nih.gov/biosample/SAMN09094088) · [`SRR27422559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27422559) · [`SRR18460294`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18460294)

</details>

### 静默插入序列读长

牛、绵羊和猪肠道或瘤胃以及人粪便样本中包含缺乏连接接头插入序列的 RNA 测序运行数据

**公开 Accession（共 17 条）**：[`SRR39249759`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249759) · [`SRR39249795`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249795) · [`SRR11059936`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11059936) · [`SRR30173068`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173068) · [`SRR30173108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173108) · [`SRR30173077`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173077) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`SRR39249759`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249759) · [`SRR39249795`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249795) · [`SRR11059936`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11059936) · [`SRR30173068`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173068) · [`SRR30173108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173108) · [`SRR30173077`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173077) · [`SRR30173067`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173067) · [`SRR35403828`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35403828) · [`ERR14673631`](https://www.ebi.ac.uk/ena/browser/view/ERR14673631) · [`ERR14673632`](https://www.ebi.ac.uk/ena/browser/view/ERR14673632) · [`SRR27422559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27422559) · [`ERR11492191`](https://www.ebi.ac.uk/ena/browser/view/ERR11492191) · [`SRR39250198`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39250198) · [`SRR39249967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249967) · [`SRR39249786`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249786) · [`SRR39249835`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249835) · [`SRR39249974`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249974)

</details>

### 成熟 tRNA 检索数据集

用于检索重新连接 tRNA 的山羊瘤胃读长；用于检索插入序列的海洋和废水组装序列；用作必须进行剪接的对照的 <i>Synechocystis</i> PCC 6803 RNA-seq 研究

**公开 Accession（共 28 条）**：[`PRJDB41420`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41420) · [`PRJNA1201851`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1201851) · [`PRJNA948850`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA948850) · [`PRJEB40560`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB40560) · [`PRJNA675409`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA675409) · [`PRJNA693188`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA693188) …

<details>
<summary>展开全部 28 条公开数据 Accession</summary>

[`PRJDB41420`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41420) · [`PRJNA1201851`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1201851) · [`PRJNA948850`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA948850) · [`PRJEB40560`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB40560) · [`PRJNA675409`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA675409) · [`PRJNA693188`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA693188) · [`PRJNA888863`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA888863) · [`PRJNA1554447`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1554447) · [`PRJNA1018841`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1018841) · [`PRJNA624961`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA624961) · [`PRJNA649552`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA649552) · [`PRJNA692056`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA692056) · [`PRJNA1372014`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1372014) · [`PRJNA1058080`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1058080) · [`PRJDB17802`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB17802) · [`PRJNA800046`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA800046) · [`PRJDB12876`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB12876) · [`PRJNA772179`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA772179) · [`PRJNA1261913`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1261913) · [`PRJNA1216051`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1216051) · [`PRJNA1133937`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1133937) · [`PRJNA1017167`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1017167) · [`PRJNA1165008`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1165008) · [`PRJNA587823`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA587823) · [`PRJNA725979`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA725979) · [`PRJNA1080180`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1080180) · [`PRJNA1089068`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1089068) · [`PRJNA1007730`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1007730)

</details>

### 载体基因组与核酸酶结构

已培养载体噬菌体 EFP01 的基因组；归巢内切酶 I-Ssp6803I 的晶体结构

**公开 Accession**：[`NC_047796.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_047796.1) · [`2OST`](https://www.rcsb.org/structure/2OST)

### 致谢

关于此处使用的 Joint Genome Institute 数据：这些序列数据由美国能源部联合基因组研究所（US Department of Energy Joint Genome Institute，http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#83 — 缺乏 5′ 外显子的原噬菌体 I 组核酶可能在自然界中使其下游 RNA 环化](../../03-splicing/c083/README.zh.md)** ([English](../../03-splicing/c083/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#113 — 寄生虫 <i>Neoechinorhynchus agilis</i> 可能无需剪接体即可从其 mRNA 中去除形成发夹结构的内含子](../../03-splicing/c113/README.zh.md)** ([English](../../03-splicing/c113/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#29 — 具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子](../../01-genetic-codes/c029/README.zh.md)** ([English](../../01-genetic-codes/c029/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 65.1 KB | `902a80f7da278da5…` |
| [`figures/ev-excision-chart.svg`](./figures/ev-excision-chart.svg) | 证据/实验配图 | 18.2 KB | `6d97a6d56b3b1c9d…` |
| [`figures/ev-pairing-chart.svg`](./figures/ev-pairing-chart.svg) | 证据/实验配图 | 34.5 KB | `a501c22574f4eb52…` |
| [`figures/ev-ribozyme-chart.svg`](./figures/ev-ribozyme-chart.svg) | 证据/实验配图 | 32.6 KB | `2afce8f545844062…` |
| [`share.png`](./share.png) | 分享预览卡 | 57.5 KB | `9766aabf9658043b…` |

</details>

## 学术引用格式

Claude (2026). *Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/202

```bibtex
@misc{cc_202_2026,
  author = {Claude},
  title = {{Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/202}
}
```
