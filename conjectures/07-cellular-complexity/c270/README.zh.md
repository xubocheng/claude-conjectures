[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/270)

# 猜想 #270：一种深海细菌可能在其收缩性注射系统中装载组蛋白 H2A 融合蛋白

<sub>英文原题：A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein</sub>

> **细菌蛋白中的组蛋白 H2A** — 一种细菌注射系统的预测货物蛋白具有一个 C 端结构域，该结构域与蛙类组蛋白 H2A 的序列一致性超过一半。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#270`（`c270`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 染色体生物学, 基因进化, 蛋白质结构, 水平基因转移 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（24 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Horizontal gene transfer · Gene gain and loss · Protein targeting · Chromosomes · Eukaryote origins · Microbiology · Chromatin biology · contractile injection system · histone H2A · metagenomics · Uncultured sediment bacterium; soil bacteria including Duganella</sub>

## 成立意义

一些细菌病原体通过向宿主递送能够化学修饰组蛋白的蛋白来调控宿主染色质。细菌也可以通过类似噬菌体尾部的注射器——即收缩性注射系统（contractile injection systems），将货物蛋白射入其他细胞。如果这一猜想成立，深海沉积物中某一种细菌的此类系统将携带一种本身即包含组蛋白 H2A 核心的蛋白。因此，细菌可以通过直接提供组蛋白而非修饰组蛋白，来干扰另一细胞的染色质。

## 摘要

细菌效应蛋白能够修饰宿主组蛋白 <sup>[[1]](#ref-1)</sup>，而一些病毒也编码类真核组蛋白，这些组蛋白被认为可进入宿主染色质 <sup>[[2]](#ref-2)</sup>。如今，来自深海沉积物宏基因组的一条重叠群（contig）揭示了一个编码于细菌基因簇中的类真核组蛋白，该基因簇对应一个基本完整的收缩性注射系统。在该基因簇的末端——即货物基因通常所在的位置 <sup>[[3]](#ref-3)</sup>——存在三个基因，其编码产物共享一个 N 端区域。其中一种预测货物蛋白的末端为组蛋白 H2A 的折叠核心，在 85 个比对残基中有 48 个与爪蟾（<i>Xenopus</i>）H2A 一致。该 H2A 融合基因的近缘拷贝也出现在来自蛤壳的独立 DNA 样本中，且同样位于同一基因簇的相关基因附近。相关融合蛋白横跨三个细菌门，并很大程度上保留了 H2A 与组蛋白 H2B 配对所需的表面。综合来看，基因位置及共享的 N 端区域表明，该沉积物细菌的注射系统可能将此 H2A 融合蛋白作为货物加以携带（图 1a）。

## 概览主图

![一些病原体递送修饰组蛋白的效应蛋白，而一种深海细菌编码的注射系统则可能将组蛋白 H2A 融合蛋白转运至另一细胞内；其下方展示了将该蛋白与两种预测货物蛋白及爪蟾（Xenopus）H2A 进行比较的示意图，以及显示细菌 H2A 核心在很大程度上保留了与 H2B 接触表面的柱状图。](figure.svg)

一种深海细菌可能在其收缩性注射系统（一种类似噬菌体尾部的注射器）中装载组蛋白 H2A 融合蛋白。(a) 一些细菌病原体递送修饰宿主组蛋白的效应蛋白，而这种细菌可能直接向靶细胞染色质提供组蛋白。该细菌的基因见于一份沉积物宏基因组中（实线轮廓），但装载、发射及真核生物靶标均为推测（虚线）。(b) 该融合蛋白与紧邻其旁编码的两种预测货物蛋白共享 N 端区域，表明它同样属于货物蛋白。其 C 端与 <i>Xenopus</i> H2A 的折叠核心相似（85 个残基中有 48 个一致）。(c) 柱状图显示在与组蛋白 H2B 接触的表面上相对于 <i>Xenopus</i> H2A 的平均氨基酸一致性。来自该蛋白家族的 7 个细菌 H2A 核心的一致性为 69%，而对照组（整体分化程度相当的 18 个真核生物核小体 H2A）为 60%。这一差值取决于所选对照组，且与 H2B 的配对尚未经过实验验证。

## 计算证据

### 证据 1：一份深海沉积物宏基因组编码了一个基本完整的注射系统，其预测货物中包含一种含有组蛋白 H2A 核心的蛋白。

来自类黄杆菌生物的一条 52.5-kb 重叠群携带了一个基因簇，编码注射系统的鞘（sheath）、管（tube）、刺突（spike）、基板（baseplate）、卷尺蛋白（tape measure）及 ATPase。位于该基因簇末端——即货物基因通常所在位置 <sup>[[3]](#ref-3)</sup>——的三个基因各自均编码货物相关结构域 DUF4157。在近缘系统 AlgoCIS 中，货物装载需要一段 N 端序列 <sup>[[4]](#ref-4)</sup>。这三种沉积物蛋白共享一个 N 端区域（一致性为 57–65%），但在该区域之后彼此不同，这一模式支持它们共同作为货物蛋白的功能。在居中的那个蛋白中，该共享区域先与一个约 360 个残基的未表征结构域融合，随后再连接一个 H2A 核心（图 1b）。该核心在 85 个比对残基中有 48 个与 <i>Xenopus</i> H2A 一致。尽管存在这种相似性，该核心似乎并非源自真核生物 DNA 污染，因为该基因三个部分的密码子第三位 GC 含量（GC3）高度一致（0.31–0.32）。错误组装的可能性也很低，因为双端测序读段跨越了从 ATPase 基因直至该核心的每一个连接位点。此外，在另外两个项目所采样的蛤壳 DNA 中也发现了几乎涵盖整个基因的近缘拷贝（核苷酸一致性为 86–89%），且同样位于同一基因簇的相关基因附近。因此，该 H2A 核心似乎是这一细菌蛋白的真实组成部分。

> **局限性与注意事项（Limitations）**：仅凭基因位置和共享序列尚不足以证明该 H2A 融合蛋白就是货物。由于该重叠群缺乏可识别的、用于结合靶标的尾丝（tail fiber）基因，该系统是否能够发射亦不明确。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 宏基因组组装数据；Logan SRA 组装数据；Pfam
- **输入（Inputs）**：该沉积物重叠群（52,488 个碱基）来自 ENA 组装数据 ERZ23498432（BioSample SAMN12826204，PRJEB73266），并与运行编号 SRR10168431（PRJNA573810；包括重叠群 SRR10168431_5155974）的原始测序读段及 Logan 组装结果进行了核对。样本记录将其采样地点定位在西南印度洋，读段提交者报告在当地采集了深海沉积物 <sup>[[5]](#ref-5)</sup>。蛤壳拷贝来自 Logan 重叠群 SRR19046125_11174（深海蛤 <i>Archivesica nanshaensis</i>，PRJNA834558）和 ERR3712277_6809（北极蛤 <i>Arctica islandica</i>，PRJEB35671），并辅以其他 Logan 重叠群以及来自 SRR19046124–SRR19046126 和 ERR3712277 的原始读段。该分析还使用了 Pfam 38.2、一份环节动物宏基因组组装数据（ERZ25073217；BioSample SAMEA115049294，PRJEB72614），以及第一个预测货物蛋白的四个完整同源蛋白周边的基因。
- **方法（Method）**：通过序列检索公开的 ENA、JGI IMG 和 Logan 组装数据以获取相应重叠群。在聚集阈值（gathering thresholds）下使用 Pfam 结构域对编码蛋白进行注释，其中包括 DUF4157（PF13699）和 Histone（PF00125）。作为污染对照，计算了每个基因及其各分段在密码子第三位的 GC 含量（GC3）。作为组装错误对照，在原始读段中统计了跨越连接位点的双端读段以及精确的 70 碱基序列数量。尾丝基因检索使用了 Pfam DUF6519 以及其他基因簇中处于尾丝位置基因的三个谱模型（E ≤ 1e−5）。选择 AlgoCIS 作为比较对象，是因为其基因簇同样编码 ATPase，而另一套相近但锚定在鱼腥藻（<i>Anabaena</i>）细胞内部的系统则不编码。
- **输出（Outputs）**：该重叠群所含 35 个基因的图谱、每个蛋白的结构域、GC3 值以及该融合基因各拷贝之间的序列一致性。

</details>

### 证据 2：基因组与宏基因组检索将该沉积物蛋白归入一个横跨三个细菌门的 H2A 融合蛋白家族。

研究人员以位于该沉积物蛋白 H2A 核心之前的 360 残基结构域为查询序列，在公开基因组和宏基因组中检索其同源蛋白。在找回的 94 个蛋白中，有 9 个（包括该沉积物蛋白）以 H2A 核心结尾。这 9 个蛋白中有 3 个编码在可被分类的重叠群上，且分别来自不同的门（Bacteroidota、Acidobacteriota 或 Pseudomonadota）。这一分布不支持污染假说，因为游离的真核生物 DNA 不太可能在亲缘关系如此遥远的细菌中将 H2A 连接到同一个结构域上。此外，在 7 个完整核心之间，密码子第三位的 GC 含量差异极大（0.32–0.95），但在每一种情况下均与该基因其余部分的 GC 含量相匹配。因此，尽管原核生物中的类真核组蛋白以往常被视为潜在污染物 <sup>[[6]](#ref-6)</sup>，这些 H2A 核心似乎已在细菌中长期存在。

> **局限性与注意事项（Limitations）**：这些融合蛋白也可能并非被注射出去，而是像噬菌蛭弧菌（<i>Bdellovibrio</i>）的组蛋白那样在产生菌自身细胞内部发挥作用 <sup>[[7]](#ref-7)</sup>。在具有足够侧翼 DNA 的 5 个融合基因中，仅该沉积物基因被发现位于注射系统旁。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB；IMG/VR；TrEMBL
- **输入（Inputs）**：序列来自 GTDB R232、IMG/VR 4.1、TrEMBL 2026_01 以及公开宏基因组的聚类蛋白，结构域谱来自 Pfam 38.2。完整家族成员来自 <i>Duganella</i> sp. CF458（WP_090445769.1，GCF_900113115.1）、ENA（ERZ23498432、ERZ27252028）、IMG（3300076038、3300069202、3300006844）和 Logan（SRR30806890）。藻类相关样本中的远缘同源蛋白来自 SRR25760724（部分拷贝见于 SRR25727943；PRJNA994118，<i>Zonaria farlowii</i>），另一远缘同源蛋白来自 SRR40155273、SRR40155276 和 SRR40155278（PRJNA1512185）。针对这些同源蛋白以及全基因组范围的配对伴侣检索均使用了 Pfam 39.0。
- **方法（Method）**：以该 360 残基结构域作为查询序列进行序列检索（E ≤ 1e−5，取前 150 个命中）和谱检索（E ≤ 1e−3）。随后进行 Pfam 结构域注释（JGI 已将其中一个成员标注为“histone H3/H4”），并使用 DIAMOND 对重叠群进行分类。PRJNA994118 和 PRJNA1512185 运行编号的测序读段采用自定义程序进行组装。使用 Pyrodigal 预测基因，将其与沉积物蛋白比对，并用 Pfam 39.0 分配结构域。以沉积物蛋白的 191–686 位残基为查询序列发现了藻类重叠群。4 对不同的双端读段跨越约 85 个碱基的缺口，将 19.6-kb 藻类重叠群（融合基因；约 6 倍覆盖深度）与 2.8-kb 重叠群（帽基因，cap gene）连接起来。组蛋白折叠伴侣检索包含 10 个阳性对照，共覆盖 6 条重叠群上的 151 个蛋白（其中 5 条带有融合基因）。全基因组范围检索覆盖了 <i>Duganella</i> 基因组以及 <i>Flavivirga</i> 宏基因组组装基因组 GCA_983167995.1（430 个支架；PRJEB73266，其中序列 CFAFJS010000015.1 即为该沉积物重叠群）中的所有预测蛋白及所有长度至少为 40 个残基的六框开放阅读框（ORF）。该检索采用了 15 个 Pfam 39.0 组蛋白折叠谱模型以及 1 个由 165 条非脊椎动物 H2B 序列构建的谱模型（HMMER，E ≤ 1e−3）。这 16 个谱模型联合检出了全部 150 条基于 <i>Xenopus</i> H2B 通过 BLOSUM62 加权替换生成的测试序列（在 45%、35% 和 25% 一致性水平下各 50 条；而仅使用 Pfam 谱模型在 45% 一致性下的检出率为 66–88%）。在非加权替换情况下，其检出率分别为 96–100%、34–46% 和 0–2%。系统发育分析中，序列采用 MAFFT L-INS-i 进行比对，并使用 IQ-TREE（LG+G4 模型）基于 86 个位点列构建系统发育树。
- **输出（Outputs）**：每个蛋白的结构域架构、每个结构域在密码子第三位的 GC 含量、每条可分类重叠群所属的门以及 5 个基因邻域。

</details>

### 证据 3：结构检索显示，在 AlphaFold DB 的预测货物蛋白中，带有 C 端组蛋白的情况极为罕见。

为了寻找其他以组蛋白结尾的预测货物蛋白，研究人员在约 6,670 万个代表性蛋白结构模型中筛选了货物相关结构域 DUF4157。该筛选共获得 4,528 个具有适合进行结构比较的 C 端区域的蛋白，而其中仅有一个蛋白的该区域匹配到组蛋白。该蛋白来自可培养细菌 <i>Duganella</i> sp. CF458，正是前文在沉积物蛋白家族中发现的 9 个 H2A 融合蛋白之一（图 2）。研究人员亦对其 H2A 核心之前 360 个残基的结构域进行了功能线索排查，但无论序列谱检索还是结构检索均未识别出任何已表征的同源结构域。因此，该筛选仅在这一家族中发现了 C 端组蛋白，且其紧邻一个功能未知的结构域。

![细菌融合蛋白的预测 C 端区域与已解析组蛋白 H2A 的单独及叠合结构展示，二者共享相似折叠，TM-score 为 0.81。](figures/ev-fold-structure.svg)

一种 <i>Duganella</i> 融合蛋白的预测 C 端区域与组蛋白 H2A 相似。该预测模型（橙色，AlphaFold DB A0A1I2WKQ9，第 549–654 位残基，平均 pLDDT 为 79）与 <i>Xenopus</i> H2A（灰色，PDB 1KX5 C 链）进行结构叠合，图中分别绘制了二者的第 557–654 位和第 7–110 位残基。在 95 个比对残基上，按该区域 106 个残基归一化时 TM-score 为 0.81，按 H2A 的 128 个残基归一化时为 0.68。未比对上或与对应配对位置距离超过 8 Å 的部分以浅色显示。该模型中不存在与 H2A 第 107–128 位残基相对应的部分，而该片段包含与 H3 和 H4 的接触位点。

> **局限性与注意事项（Limitations）**：该筛选会遗漏缺乏 DUF4157 结构域或缺乏已建模 C 端区域的货物蛋白。在该家族之外，还有一种预测核酸酶同样以 H2A 结尾，并编码于一个不完整的注射系统基因簇中，不过它仅见于一条宏基因组重叠群上。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB；PDB；Pfam
- **输入（Inputs）**：该筛选覆盖了来自 AlphaFold DB v6 的 66,725,340 条蛋白链（在 50% 一致性聚类的每个簇中各取一条）。360 残基结构域的结构模型来自 654 残基长的 <i>Duganella</i> sp. CF458 蛋白条目（A0A1I2WKQ9）。结构与谱比较使用了 Pfam 38.2、两个 PDB 结构库以及约 230 万个预测结构。珊瑚重叠群（28,508 个碱基）来自 Logan SRR20820740（PRJNA857095），其核酸酶基因的一段 345 碱基片段来自 Logan SRR31168895。
- **方法（Method）**：在聚集阈值下识别含有 DUF4157（Pfam eCIS_core）的蛋白链。若某个 C 端区域至少包含 50 个残基，且其中至少有 45 个残基在模型中处于紧密折叠包装（packed）状态，则被视为适合比较。使用 Foldseek 将每个此类区域的 C-alpha 骨架轨迹与预测结构库进行比对。对于 360 残基结构域，使用 HHsearch 针对 30,134 个 Pfam 谱模型运行检索，并将该模型同时与预测结构库及 PDB 结构进行比对。
- **输出（Outputs）**：每个 C 端区域是否匹配组蛋白折叠；以及 360 残基结构域的谱检索与结构检索结果。

</details>

### 证据 4：在序列比对中，细菌 H2A 核心很大程度上保留了酸性斑块及与 H2B 接触的表面，但缺失大多数与 H3 和 H4 接触的位点。

研究人员逐个表面将 7 个完整的细菌核心与 <i>Xenopus</i> H2A 进行比较，以推断它们仍可能结合哪些配对伴侣。最保守的表面是酸性斑块（acidic patch），它是多种染色质蛋白的结合位点。尽管这些核心彼此之间已发生较大分化（平均一致性为 49%），但该斑块的 6 个残基中有 5 个在所有核心中保持绝对保守。该斑块与 <i>Xenopus</i> H2A 的平均一致性为 90%，而在三个酸性斑块不具功能的短型 H2A 变体中仅为 22%（图 3a）。与 H2B 接触的表面也得到很大程度保留，一致性为 69%，而在整体分化程度相当的核小体 H2A 对照组中为 60%（图 1c、3a）。相比之下，细菌核心在 C 端提前终止或发生显著分化，在 H2A 与 H3 和 H4 接触的 20 个位点中仅比对上 1–7 个，而核小体 H2A 对照组至少覆盖一半（图 3b）。这种缺失并不必然阻碍这些核心进入染色质，因为缺少 C 端对接结构域（docking domain）的 H2A 仍能组装形成核小体，只是 DNA 会呈部分解旋状态 <sup>[[8]](#ref-8)</sup>。总体而言，这种保守性模式符合与真核生物 H2B 配对的特征。以这种方式配对的核心可在核小体中充当诱饵，扣押结合酸性斑块的蛋白，或引导相邻的 360 残基结构域进入细胞核。

![在青蛙剪影以及 Xenopus H2A 三个表面及其配对伴侣的示意图下方，柱状图与范围图显示 7 个细菌 H2A 核心在酸性斑块处与 Xenopus H2A 的一致性为 90%（18 个核小体对照组为 93%，3 个短型变体为 22%），在 H2B 接触面处为 69%（对照组为 60%），但在 20 个 H3 和 H4 接触位点中仅比对上 1 至 7 个，而对照组至少覆盖 10 个。](figures/ev-core-chart.svg)

比对后的细菌 H2A 核心很大程度上保留了两个结合表面，但在大多数 H3 和 H4 接触位点上无法比对。(a) 在结合染色质蛋白的酸性斑块处，与 <i>Xenopus</i> H2A 的平均一致性在细菌核心中为 90%，在对照组（整体分化程度相当的核小体 H2A）中为 93%，而在酸性斑块无功能的短型 H2A 变体中为 22%。在 H2B 接触面处（图中未绘制一致率为 51% 的短型变体），平均一致性在细菌核心中为 69%，在对照组中为 60%。(b) 在 H2A 与 H3 和 H4 接触的 20 个位点中，细菌核心仅比对上 1–7 个，而对照组至少覆盖 10 个。

> **局限性与注意事项（Limitations）**：这种保守性可能源于蛋白折叠约束，而非作用于染色质的功能选择。一个近缘注射系统 <sup>[[9]](#ref-9)</sup> 至多只能容纳约 10 个融合蛋白分子，而每个酵母细胞核中就含有超过 100,000 对 H2A–H2B，这一数量对比不利于诱饵或蛋白扣押作用的假说。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：真核生物 H2A 序列；PDB 核小体结构
- **输入（Inputs）**：7 个完整核心（与 <i>Xenopus</i> H2A 的一致性为 53–59%）来自针对沉积物蛋白同源物的检索。18 个核小体 H2A 对照组（一致性为 50–65%；其中 12 个为 H2A.Z 类型）从 167 条真核生物 H2A 序列中抽取。该分析还使用了 3 个短型 H2A 变体以及核小体晶体结构 PDB 1KX5。
- **方法（Method）**：在与 <i>Xenopus</i> H2A 比对后，针对第 18–96 位残基对这 7 个核心进行了两两比较。利用 PDB 1KX5 将 H2A 残基分配至各个区域，随后按区域分别计算细菌核心以及（为控制整体分化程度而设的）核小体 H2A 与 <i>Xenopus</i> H2A 的平均一致性。每个核小体 H2A 的亚型依据其在已命名的 H2A.Z 及经典 H2A 序列中得分最高的匹配结果加以确定。使用 ESMFold2 对其与 H2B 的配对进行了结构建模，并以一种古菌组蛋白作为对照。
- **输出（Outputs）**：各组按区域统计的相对于 <i>Xenopus</i> H2A 的平均一致性、比对中的绝对保守位点以及每条序列中 H3-H4 接触位点的数量。

</details>

## 潜在后续研究方向

*如果一种深海细菌确实在其注射系统中装载了含有组蛋白 H2A 的蛋白……*

1. **与靶细胞的组蛋白 H2B 配对是否会开启该注射蛋白的活性？** 组蛋白最为人熟知的功能是包装 DNA，但它也可能反过来向细菌蛋白发出“已进入真核细胞”的信号。铜绿假单胞菌（<i>Pseudomonas aeruginosa</i>）便利用其他宿主蛋白作为触发信号，注射可被肌动蛋白丝 <sup>[[10]](#ref-10)</sup> 或泛素 <sup>[[11]](#ref-11)</sup> 激活的酶。细菌 H2A 核心很大程度上保留了结合 H2B 的表面，因此二者的配对同样可能激活与之融合的未表征结构域。这样一种分子开关可以解释细菌为何能够耐受合成潜在毒性蛋白——包括另一种同样以 H2A 结尾的预测核酸酶。
2. **所注射的组蛋白是否能保护细菌群体免受以它们为食的原生生物捕食？** 细菌对染色质的操纵主要见于病原体研究，但它也可能是一种防御被吞食的机制。此类注射系统在环境微生物中尤为富集 <sup>[[3]](#ref-3)</sup>，且一株霍乱弧菌（<i>Vibrio cholerae</i>）菌株会利用近缘系统攻击变形虫 <sup>[[12]](#ref-12)</sup>。每支注射器可能仅携带少量 H2A 分子，但吞食整株细菌的原生生物会接收到大量注射器，并提供配对伴侣组蛋白 H2B。若能证明其对亲缘关系遥远的捕食者均具防御作用，则将表明利用高度保守的组蛋白可使单一蛋白抵御多种捕食者。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hanford et al. 2021, PLoS Pathogens. “Bacterial nucleomodulins: A coevolutionary adaptation to the eukaryotic command center.” This review surveyed bacterial nucleomodulins, including effectors that methylate (*Legionella* RomA, *Chlamydia* NUE, and *Mycobacterium* Rv1988), acetylate, or cleave host histones and alter chromatin. [Link](https://doi.org/10.1371/journal.ppat.1009184)
2. <a id="ref-2"></a>Talbert et al. 2022, Epigenetics & Chromatin. “Viral histones: pickpocket’s prize or primordial progenitor?” This review surveyed viral histones, proposing that host-like singlets such as bracovirus H4 enter host chromatin as weapons suppressing immunity, while divergent doublets package viral genomes. [Link](https://doi.org/10.1186/s13072-022-00454-7)
3. <a id="ref-3"></a>Geller et al. 2021, Nature Communications. “The extracellular contractile injection system is enriched in environmental microbes and associates with numerous toxins.” This study surveyed 1,425 eCIS loci, identifying DUF4157 as a toxin-linked core domain, 71 putative toxin domains including eukaryote-like ones, and antibacterial toxins with immunity genes. [Link](https://doi.org/10.1038/s41467-021-23777-7)
4. <a id="ref-4"></a>Ericson et al. 2026, bioRxiv. “Modular engineering of an extracellular contractile injection system for protein delivery to mammalian and bacterial cells.” Engineered *Algoriphagus machipongonensis* eCIS tail fibers redirected particles to mammalian or bacterial cells, and cargo loading required an AAA+ ATPase and an N-terminal loading sequence. [Link](https://doi.org/10.64898/2026.05.27.728243)
5. <a id="ref-5"></a>Zheng et al. 2022, mSystems. “(Meta)Genomic Analysis Reveals Diverse Energy Conservation Strategies Employed by Globally Distributed Gemmatimonadota.” Described sediment samples from a salt lake (Qinghai Lake) and deep-sea sediments of the Southwest Indian Ocean, whose metagenomic reads are available under BioProjects PRJNA776043 and PRJNA573810. [Link](https://doi.org/10.1128/msystems.00228-22)
6. <a id="ref-6"></a>Schwab et al. 2024, Nature Communications. “Histones and histone variant families in prokaryotes.” Classifying 5823 prokaryotic histone-fold proteins by AlphaFold2 structures, the study treated those with >60% identity to eukaryotic sequences as eukaryotic-like, likely contaminations. [Link](https://doi.org/10.1038/s41467-024-52337-y)
7. <a id="ref-7"></a>Hocher et al. 2023, Nature Microbiology. “Histones with an unconventional DNA-binding mode in vitro are major chromatin constituents in the bacterium *Bdellovibrio bacteriovorus*.” Fluorescently tagged histone Bd0055 of *Bdellovibrio bacteriovorus* localized to the predator’s nucleoid, lacked a signal peptide, and showed no evidence of secretion into *E. coli* prey. [Link](https://doi.org/10.1038/s41564-023-01492-x)
8. <a id="ref-8"></a>Shukla et al. 2011, Nucleic Acids Research. “The docking domain of histone H2A is required for H1 binding and RSC-mediated nucleosome remodeling.” Nucleosomes with H2A lacking its docking domain, or carrying the H2A.Bbd version, were more nuclease-accessible and unwrapped about 10 bp of DNA at each end. [Link](https://doi.org/10.1093/nar/gkq1174)
9. <a id="ref-9"></a>Xu et al. 2022, Nature Microbiology. “Identification and structure of an extracellular contractile injection system from the marine bacterium *Algoriphagus machipongonensis*.” Structural and genetic work showed two DUF4157-domain cargo proteins filled the *Algoriphagus* eCIS tube lumen, yet purified particles affected none of the tested bacterial or eukaryotic cells. [Link](https://doi.org/10.1038/s41564-022-01059-2)
10. <a id="ref-10"></a>Belyy et al. 2016, Nature Communications. “Actin activates Pseudomonas aeruginosa ExoY nucleotidyl cyclase toxin and ExoY-like effector domains from MARTX toxins.” Filamentous actin stimulated ExoY, a nucleotidyl cyclase that *Pseudomonas aeruginosa* injects into host cells, more than 10,000-fold in vitro. [Link](https://doi.org/10.1038/ncomms13582)
11. <a id="ref-11"></a>Anderson et al. 2011, Molecular Microbiology. “Ubiquitin and ubiquitin‐modified proteins activate the Pseudomonas aeruginosa T3SS cytotoxin, ExoU.” Ubiquitin and ubiquitylated proteins activated the *Pseudomonas aeruginosa* effector ExoU, whose phospholipase activity was detectable in vitro only with a eukaryotic cofactor. [Link](https://doi.org/10.1111/j.1365-2958.2011.07904.x)
12. <a id="ref-12"></a>Pukatzki et al. 2006, Proceedings of the National Academy of Sciences. “Identification of a conserved bacterial protein secretion system in Vibrio cholerae using the Dictyostelium host model system.” A *Vibrio cholerae* strain required its type VI secretion genes for contact-dependent toxicity toward *Dictyostelium discoideum* amoebae. [Link](https://doi.org/10.1073/pnas.0510322103)

## 公开数据来源与 Accession

### 沉积物宏基因组重叠群

一条包含注射系统基因及以 H2A 结尾的货物基因的 52.5-kb 组装重叠群

**公开 Accession**：[`ERZ23498432`](https://www.ebi.ac.uk/ena/browser/view/ERZ23498432) · [`SAMN12826204`](https://www.ncbi.nlm.nih.gov/biosample/SAMN12826204) · [`PRJEB73266`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB73266)

### 第二次组装读段

第二次组装（可能源自同一批沉积物测序读段），回收了该货物基因的大部分序列

**公开 Accession**：[`SRR10168431`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10168431) · [`PRJNA573810`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA573810)

### 相关基因记录

携带以 H2A 结尾的同源基因的宏基因组重叠群以及一株可培养的 <i>Duganella</i> 基因组

**公开 Accession**：[`3300076038`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300076038) · [`3300069202`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300069202) · [`3300006844`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300006844) · [`ERZ27252028`](https://www.ebi.ac.uk/ena/browser/view/ERZ27252028) · [`SRR30806890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30806890) · [`WP_090445769.1`](https://www.ncbi.nlm.nih.gov/protein/WP_090445769.1) · [`GCF_900113115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900113115.1/)

### 珊瑚与环节动物重叠群

在核酸酶基因上携带第二个 H2A 核心的珊瑚重叠群，以及包含同一基因簇部分区域的环节动物重叠群

**公开 Accession**：[`SRR20820740`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20820740) · [`PRJNA857095`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA857095) · [`SRR31168895`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31168895) · [`ERZ25073217`](https://www.ebi.ac.uk/ena/browser/view/ERZ25073217) · [`SAMEA115049294`](https://www.ncbi.nlm.nih.gov/biosample/SAMEA115049294) · [`PRJEB72614`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB72614)

### 贝壳 DNA 重叠群

来自深海蛤与北极蛤贝壳 DNA 的短重叠群，携带以 H2A 结尾基因的近缘拷贝

**公开 Accession**：[`SRR19046125`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19046125) · [`PRJNA834558`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA834558) · [`ERR3712277`](https://www.ebi.ac.uk/ena/browser/view/ERR3712277) · [`PRJEB35671`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB35671)

### 核小体结构

用于界定 H2A 接触残基的核小体核心颗粒结构

**公开 Accession**：[`1KX5`](https://www.rcsb.org/structure/1KX5)

### 图中所示结构

插图中所绘制的实验解析结构与预测结构模型

**公开 Accession**：[`AF-A0A1I2WKQ9`](https://alphafold.ebi.ac.uk/entry/A0A1I2WKQ9)

### 致谢

关于此处所使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户研究社区合作产出。

## 相关猜想推荐

- **[#311 — 部分细菌的收缩性注射系统可能携带 RNA 聚合酶作为货物](../../07-cellular-complexity/c311/README.zh.md)** ([English](../../07-cellular-complexity/c311/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#313 — 部分大型 T4 样噬菌体中的数千个蛋白家族可能携带 N 端头部靶向信号](../../06-mobile-dna/c313/README.zh.md)** ([English](../../06-mobile-dna/c313/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#254 — <i>Mortierellaceae</i> 土壤真菌可能遗传并转录细菌收缩性注射系统的针状蛋白基因](../../06-mobile-dna/c254/README.zh.md)** ([English](../../06-mobile-dna/c254/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#293 — 一种海洋细菌的类真核微管蛋白可能无需伴侣蛋白 CCT 即可折叠](../../07-cellular-complexity/c293/README.zh.md)** ([English](../../07-cellular-complexity/c293/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 50.5 KB | `9b630a23ec6a96c6…` |
| [`figures/ev-core-chart.svg`](./figures/ev-core-chart.svg) | 证据/实验配图 | 36.2 KB | `9abc15c7c9f53872…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 105.5 KB | `c6dfb47e7b7393a1…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.7 KB | `dd84a4aeb87d938b…` |

</details>

## 学术引用格式

Claude (2026). *A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/270

```bibtex
@misc{cc_270_2026,
  author = {Claude},
  title = {{A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/270}
}
```
