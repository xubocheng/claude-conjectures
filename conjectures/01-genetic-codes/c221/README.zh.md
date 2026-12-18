[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/221)

# 猜想 #221：一条链几乎不含鸟嘌呤的细菌移动元件可能从噬菌体获取修饰鸟嘌呤

<sub>英文原题：Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages</sub>

> **几乎不含鸟嘌呤的 DNA 链** — 在最极端的元件中，一个类聚合酶基因完全不含鸟嘌呤的配对碱基胞嘧啶，因而仅编码 20 种氨基酸中的 15 种。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#221`（`c221`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | DNA 修饰, 染色体生物学, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, DNA 测序读段, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 8 个数据来源（35 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Phages and archaeal viruses · Mobile genetic elements · Modified bases · Plasmids · Molecular evolution · Marine microbiology · Modified DNA bases · Phage satellites · Reduced amino acid alphabets · Mobile DNA rings, likely of flavobacteria, and large phages</sub>

## 成立意义

某些噬菌体通过将鸟嘌呤替换为修饰碱基来保护其 DNA 免受细菌限制性内切酶的切割。如果该猜想成立，被感染细胞中的某些环状移动元件也会获得这种修饰碱基，但会对其复制或修复造成代价。它们会通过使其中一条链几乎不含鸟嘌呤来限制这一代价，尽管这会限制其部分基因所能编码的氨基酸种类。由此，一个基因组的化学防御机制可能会重塑另一个基因组的序列。

## 摘要

修饰噬菌体 DNA 的酶也可作用于质粒 <sup>[[1]](#ref-1)</sup>，并可能作用于卫星元件 <sup>[[2]](#ref-2)</sup>——这是噬菌体可包装的两类移动元件 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。如今，公共宏基因组数据揭示了一个主要分布于水生环境、宿主很可能为黄杆菌（flavobacteria）的环状元件（环，rings）家族，其一条链几乎不含鸟嘌呤（G），且这一特征在很大程度上与转录方向无关（图 1a）。另一条链相应地缺乏胞嘧啶，在最极端的情况下，一个类聚合酶基因完全不含胞嘧啶，因而仅编码 15 种氨基酸。在来自北极卤水的一个较不极端的环中，纳米孔测序仅能正确读取 44% 的鸟嘌呤，而其他碱基的正确率达 94–95%，提示 G 存在修饰。在该卤水的大型噬菌体以及许多游离环中，G 也同样出现错读，但在整合到染色体中的环中却极少发生（图 1b、c）。因此，这些环可能从大型噬菌体获取了修饰 G，并通过保持一条链几乎不含 G 来减轻复制或修复负担，而非为了促进转录（图 1a）。

## 概览主图

![推测的大型噬菌体修饰 G 会出现在普通 DNA 环的两条链上，但主要出现在环状移动元件的其中一条链上，其几乎不含 G 的链可能有助于复制或修复；下方柱状图显示，G 在环和大型噬菌体中以及连接环末端的读长中经常被错读，而在整合型环中较少被错读。](figure.svg)

宿主很可能为黄杆菌的环状移动元件（环）可能从大型噬菌体获取一种尚未鉴定的修饰鸟嘌呤（G）。(a) 几乎不含 G 的链（含 0.5–5.0% 的 G）所携带的修饰 G 极少；与两条链均被修饰的普通元件相比，这可能有助于其复制或修复。实线轮廓表示观测结果，虚线轮廓表示推测内容，G 的位置仅为示意。(b) 纳米孔测序常会错读修饰碱基。在北极卤水的一个环中，纳米孔测序错读了 56% 的鸟嘌呤，而其他碱基（对照）的错读率仅为 5–6%。它还错读了该卤水中大型噬菌体 62% 的鸟嘌呤，而其他病毒（对照，排除了一条鸟嘌呤错读率为 65% 的读长）仅为 13%。(c) 在河口环及其近缘元件中，在连接环末端的 108 条纳米孔读长（包含游离环）中有 54 条出现 G 错读（通常至少 35% 的鸟嘌呤判读错误），而在延伸至侧翼 DNA 的 182 条其他读长（整合型环，对照）中仅有 9 条出现该情况。

## 计算证据

### 证据 1：病毒数据库中的序列揭示了一个宿主很可能为黄杆菌的移动 DNA 环家族，其模板链几乎不含鸟嘌呤（G）。

在 IMG/VR 数据库中检索某一种碱基含量低于 5% 的序列，发现了一个主要分布于水生环境、包含 52 个物种级类群的家族。其中 13 条序列组装为 6–10 kb 的闭合环，而其他拷贝则整合在 30 个基因组中，这些基因组几乎全部来自 Flavobacteriales。Hi-C 数据同样将这些环与一种黄杆菌 <i>Formosa</i> 关联起来。与某些线粒体类似 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，几乎所有环上基因都位于贫胞嘧啶（C）的编码链上，而互补的模板链仅含 0.5–5.0% 的 G（图 2a）。碱基替换也表现出类似的偏向性：编码链获得 C 的频率仅为模板链的约四分之一（42 个类群中的比值为 0.23，而在碱基组成正常的近缘元件中为 1.27；图 2b）。然而，这些环丢失 C 的速度并未快于其近缘元件，这不支持胞嘧啶脱氨作用作为成因的解释。另一种可能的原因是转录：由于某些修饰形式的 G 会阻碍 RNA 聚合酶（主要发生在启动子处）<sup>[[7]](#ref-7)</sup>，贫 G 模板链可能有利于转录进行。若果真如此，碱基组成偏向性应在反向排列的基因处发生链间反转，而 52 个代表性环中有 44 个存在此类反向基因。然而，将这些基因汇总分析后，偏向性反而跨越它们持续存在，使得转录作为成因的可能性低于复制或链断裂与修复。最后，这些环与被推测提供修饰 G 的大型噬菌体存在关联：在 145 个含环样本中，有 54 个样本出现了这些噬菌体的近缘株，而预期值为 22.9 个，其富集程度高于远缘噬菌体。

![上方为放大显示的黄杆菌中的 DNA 环，其中一个编码链上的 C 与模板链上的 G 配对；下方条形图显示鸟嘌呤仅占模板链的 0.5–5.0%，两组柱状图显示环中编码链与模板链获得 C 的比值为 0.23（因此其模板链获得的 G 更少），而普通近缘元件中该比值为 1.27。](figures/ev-strand-chart.svg)

宿主很可能为黄杆菌的移动 DNA 环在模板链上几乎不含鸟嘌呤（G）。(a) 模板链上的 G 与编码链上的胞嘧啶（C）配对。在 52 个物种级类群中，G 占模板链碱基的 0.5–5.0%，图中绘出了最大值。(b) 编码链上替换为 C 的突变会在模板链上引入 G。环中替换为 C 的编码链与模板链比值为 0.23（42 个类群），而普通近缘元件（碱基组成正常的近缘对照元件）中为 1.27。比值为 1 表示无链偏向性。

> **局限性与注意事项（Limitations）**：链特异性突变偏向是解释贫 G 链的默认假说。目前尚未发现这些环与被推测提供修饰 G 的大型噬菌体共处于同一细胞或共享序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；GTDB 与 NCBI 基因组；CRISPR 间隔区（spacer）数据集
- **输入（Inputs）**：检索覆盖 IMG/VR v4.1 中长度至少为 1,500 个核苷酸的 1,560 万条记录。碱基替换统计来自 4 个类群的序列三联组（sequence trios），以及来自 1,473 个 SRA 测序运行（runs）的 Logan 组装中与环匹配的重叠群（contigs）。宿主检索基于 GTDB 与 NCBI 基因组（30 个含环基因组和 4,701 个其他分类群基因组）、180 万条 CRISPR 间隔区以及 1 项 Hi-C 测序运行（SRR13002036）。其他输入数据还包括 145 个含环样本以及来自一项海洋卫星元件调查 <sup>[[3]](#ref-3)</sup> 的 3 个测序运行（SRR20299298、SRR20299299、SRR20299301）。
- **方法（Method）**：使用自定义程序计算每条链的碱基组成。该家族编码两个丝氨酸重组酶（serine recombinases），筛选自任一碱基含量低于设定阈值 5% 的 640 条记录，并使用 HMMER 收集其近缘序列。首尾相连的序列计为闭合环。在 4 个类群中，根据序列三联组推断每次碱基替换的方向。在 42 个类群中，对与类群代表序列一致性至少为 97% 的重叠群，统计其密码子第三位同义位点和基因间区的碱基替换，图所示比值采用姊妹类群间固定的差异。反向排列基因的预期模式为预先设定。Hi-C 配对读长通过精确 27-mer 匹配进行定位。在探索性阈值（末端酶 terminase 序列一致性达 66%）下将噬菌体计为近缘噬菌体。通过共现分析（Mantel-Haenszel 比值比）及样本序列中的测序深度（秩相关）评估噬菌体与环的关联性。
- **输出（Outputs）**：各类群的链碱基组成、C 获得与丢失的比值、含整合拷贝的基因组、Hi-C 连接数，以及环与噬菌体的观测共现数和预期共现数。

</details>

### 证据 2：宏基因组组装显示，环的类聚合酶基因部分拷贝已完全丢失胞嘧啶（C），但在所测定的三个谱系中仍受到纯化选择作用。

在公共组装数据中检索该环家族的类聚合酶基因，在 5 个谱系中共发现 131 个不含 C 的基因座（81 个不同基因），蛋白系统发育树表明至少发生了两次独立的 C 丢失事件。由于 Ala、Pro、Thr、His 和 Gln 的所有密码子均含有 C，这些编码蛋白在其 515–561 个残基中仅使用 15 种氨基酸（图 3b）。在长度至少为 400 个残基的蛋白中，6 个病毒组均未发现相同的缩减氨基酸字母表；在 UniRef90 数据库中，除低复杂度序列外也未见此类情况。尽管氨基酸组成异常，这些环蛋白在结构上仍类似聚合酶：它们属于预测的引发酶-聚合酶（primase-polymerases）TV-Pol 家族 <sup>[[8]](#ref-8)</sup>，且 ESMFold2 对其中一条序列预测出了 A 家族聚合酶折叠（图 3a）（平均置信度 pLDDT 为 80.7，而打乱序列的预测值为 33.9）。这一折叠结构也存在于其他移动元件的已知及推测引发酶中 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。此外，在所测定的三个谱系中，无 C 基因的非同义变异与同义变异比值（pN/pS）仅为 0.11–0.26，而按移码方式读取时的中位数为 1.26（图 3c）。这些极低的比值表明自然选择在维持这些蛋白的功能。

![预测的类聚合酶蛋白结构与 Taq DNA 聚合酶 I 部分叠合，TM-score 为 0.56。仅含 A、G 和 T 而不含 C 的类聚合酶基因编码 15 种氨基酸，不含 Ala、Pro、Thr、His 或 Gln；柱状图显示三个谱系的无 C 基因的 pN/pS 分别为 0.26、0.11 和 0.15，远低于无选择预期值 1 以及相同基因移码读取时的 1.26。](figures/ev-genes-chart.svg)

环状移动元件的无胞嘧啶（无 C）类聚合酶基因在所测定的三个谱系中表现出纯化选择。(a) 一个示例蛋白的 ESMFold2 模型（橙色，IMG/VR 序列，残基 160–528，平均 pLDDT 为 83）与 Taq DNA 聚合酶 I（灰色，PDB 3KTQ，残基 424–831）进行结构叠合。共比对上 293 个残基，相对于参考结构的 408 个残基 TM-score 为 0.56，相对于模型结构的 369 个残基 TM-score 为 0.61。在 5 Å 范围内无对应比对残基的部分以浅色显示。圆点标出了 Taq 的两个催化天冬氨酸残基及模型中的对应残基。该折叠无法区分 DNA 聚合酶与 RNA 聚合酶。(b) 这些基因仅编码 15 种氨基酸，因为其余 5 种氨基酸的所有密码子均含有 C。(c) 每个谱系汇总最多 8 个基因的非同义与同义变异比值（pN/pS）在谱系 1、2 和 3 中分别为 0.26、0.11 和 0.15，远低于无选择压力下的预期值 1。对照（30 对相同基因的移码读取）的 pN/pS 中位数为 1.26。

> **局限性与注意事项（Limitations）**：缩减的氨基酸字母表可能是整条链胞嘧啶丢失的副产物，而非选择的直接靶标。目前尚未证实这些蛋白的活性或基因转录，且匹配到的宏转录组读长也可能来源于单链 DNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；宏基因组组装（ENA、MGnify）；UniRef90
- **输入（Inputs）**：来自 IMG/VR v4.1 的 52 个类群代表序列中包含 3 条含有无 C 基因的线性记录（3300017746_005907、3300025276_005333、3300039180_001724）。使用 12 条查询蛋白序列从 ENA、MGnify、SPIRE、NCBI、Logan 和 JGI 的组装数据中检索到 1,338 个不同的匹配序列。基线对照为 6 个 Station ALOHA 病毒组组装（PRJNA855972）以及 UniRef90（2026 年 10 月版）。提交为 RNA 的测序读长来自北海（PRJEB52999，ERR9769234–ERR9769263）、北太平洋（PRJNA816919）和香港（PRJNA1198199）。
- **方法（Method）**：在一项非穷尽检索中，将针对该家族 HMMER 谱打分达 200 bits 及以上的蛋白通过 80% 一致性单连锁聚类（DIAMOND）划分为不同谱系。仅当蛋白完全缺乏需要 C 的全部 5 种氨基酸时，才检查其对应基因是否含 C，并在共享测序读长的项目间统计基因座数目。利用 FastTree（LG 模型）推断蛋白系统发育树。为估算 pN/pS，采用自定义程序对每个谱系最多 8 个基因的 MAFFT 密码子比对中 A、G、T 之间的变异进行汇总。置信区间通过密码子自举法（codon bootstraps）获得，且预先设定了 0.5 的上限。低复杂度序列通过序列熵和 3-mer 多样性进行识别。使用 ESMFold2 对一条 528 个残基的蛋白进行结构建模，并利用 Foldseek 将模型针对 PDB 和 BFVD 进行结构检索。对匹配极少或不含胞嘧啶基因的宏转录组双端读长，统计其基因覆盖度及链方向。
- **输出（Outputs）**：各谱系中无 C 基因座及不同基因的数目、它们在系统发育树上的位置、框内及移码 pN/pS 值、需 C 编码的残基计数，以及结构模型的置信度。

</details>

### 证据 3：其中一个类聚合酶基因的原始测序读长同样几乎不含 C，这不支持其为组装假象。

如果该基因仅在组装序列中不含 C，那么其底层测序读长中应当含有 C（图 4a）。然而，在来自流式分选细胞的 121 条读长（两条链占比大致相等）中，C 仅占该基因碱基的 0.10%，远低于约 2% 的整体错配率（图 4b）。来自另外三项研究的该基因读长也给出了相似数值，而这些测序运行中其他区域的 C 含量均属正常。此外，单条 PacBio 分子包含了一个完整的、由 527 个密码子组成的无 C 阅读框。即便通过侧翼序列而非基因本身来富集 PacBio 分子，在来自某一谱系及其最近邻谱系的 41 条分子中仍有 14 条含有无 C 基因（15 个不同基因中的 6 个），而在其他近缘元件的 617 条分子中为 0 条。虽然测序仪本身也有可能误判 C，但这些环序列出现在 12 种 Illumina 和 2 种 PacBio 测序仪型号的测序运行中。此外，若将 C 误判为 G，编码链基因间区的 G 含量将达到 28.4%，而最贫 C 的环其中位数仅为 17.5%。碱基误判还会破坏阅读框，因为在 13 个相关基因中将所有 C 替换后，没有任何一条序列能保持超过 255 个密码子的开放阅读框。因此，系统性测序误差难以解释 C 的缺失。

![在无 C 组装基因下方，虚线表示的假象预测含 C 读长与实际观测到的几乎无 C 读长形成对比；柱状图显示来自流式分选细胞和另外三项研究的读长中 C 含量为 0.08% 至 0.12%，而整体错配率约为 2%。](figures/ev-reads-chart.svg)

来自环（环状移动元件）的类聚合酶基因的原始测序读长几乎不含胞嘧啶（C），不支持其为组装假象。(a) 若为组装假象，读长中仍会保留 C（虚线，位置仅为示意），而实际观测到的读长几乎不含 C。(b) 在通过与该基因精确匹配招募的读长中，流式分选细胞读长的 C 占碱基总数的 0.10%，另外三项研究中分别为 0.12%（33,854 中的 39 个）、0.09%（30,783 中的 29 个）和 0.08%（16,288 中的 13 个）。对照为整体错配率（约 2%），即分选细胞读长中与组装序列不一致的碱基比例。

> **局限性与注意事项（Limitations）**：通过与无 C 基因精确匹配来招募读长可能会遗漏含 C 的读长。拥有无 C 基因的环是否确实携带修饰 G 尚未通过这些碱基计数得到检验，也未能在纳米孔读长中进行评估。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序运行；IMG/VR v4.1
- **输入（Inputs）**：读长来自 1 批经扩增的流式分选细胞（SRR27602035）、另 1 个谱系的 1 个测序运行（SRR32407451）以及来自其他研究的 4 个测序运行（ERR4674071、ERR3589588、ERR4918863、ERR11733768），其中 1 个未通过对照检验。PacBio 读长来自 1 个 Revio 运行（ERR14749951）以及北海（PRJEB52999）和加利福尼亚（PRJNA1220791、PRJNA1220805）的 HiFi 运行。系统误差检验使用了来自 82 个项目的 237 个 SRA 运行、13 个 C 含量低于 2% 的类群代表序列以及 13 个 C 含量为 4–15% 的相关基因。
- **方法（Method）**：利用与无 C 基因的精确匹配从分选细胞和另外三项研究中招募读长。PacBio HiFi 分子则通过在基因两侧 2 kb 范围内各 24 个碱基的匹配进行招募（其中 T 与 C 视为等价）。使用自定义程序按位置和读长方向统计 C 含量。记录了通过 9 个环的 k-mer 检索所发现的各测序运行的仪器型号。根据一个 <i>Polaribacter</i> 基因组预测了若将 C 误判为 G 时基因间区的预期碱基组成。为模拟相关基因中的碱基误判，将每个 C 替换为 T、G 或 A，并测定仍保持开放的阅读框长度。
- **输出（Outputs）**：该基因位点读长的 C 含量（按研究与链方向统计）、具有无 C 阅读框的单分子、各运行所使用的测序仪型号，以及每个环的基因间区碱基组成。

</details>

### 证据 4：未经扩增 DNA 的纳米孔读长提示，许多游离环和共现的大型噬菌体携带修饰 G，而大多数染色体整合拷贝则不携带。

纳米孔测序常会错读修饰碱基；在来自北极卤水的一个环中，它仅能正确读取 44% 的鸟嘌呤（图 1b），而其他碱基的正确率为 94–95%。如果环在噬菌体感染期间获得修饰 G，那么该碱基应出现在首尾相连的游离环中，而不应出现在染色体拷贝中。与此一致，在汇总的河口环及其近缘元件中，连接环末端的读长有一半存在 G 错读（108 条中的 54 条），而延伸至侧翼 DNA 的其他读长中却极少出现（182 条中的 9 条；图 5a）。一个带有无 C 基因的染色体拷贝也得到了正常读取，表明这些错误并非源自序列本身。在来自北太平洋的病毒颗粒中，这些环的近缘元件形成了串联体（concatemers），正如海洋卫星元件那样 <sup>[[3]](#ref-3)</sup>，因此错读可通过重复单元之间的不一致来检测。在此类串联体中，22 个里有 17 个主要在 G 位点出现重复单元不一致，而在总体 11,228 个串联体中仅有 42 个如此。最后，来自该卤水的大型噬菌体是修饰 G 的候选来源，因为它们的鸟嘌呤仅有 38% 被正确读取，而其他病毒的 38 条读长中正确率为 87%（第 39 条读长因 65% 的鸟嘌呤被错读而被排除；图 5b）。此外，在不同序列上下文（sequence contexts）下，这些大型噬菌体的错误特征与卤水环的匹配程度比普通 DNA 更接近。一种近缘的 <i>Flavobacterium</i> 噬菌体 immuto_2-6A 会将每个 G 替换为 7-脱氮鸟嘌呤（7-deazaguanine）<sup>[[11]](#ref-11)</sup>，且 104 个近缘噬菌体基因组中有 85 个携带合成此类碱基的基因。环中未发现这些基因，因此它们可能从辅助噬菌体（helper phage）处获取修饰 G。

![两组柱状图（上方分别标示游离环、染色体拷贝、大型噬菌体及其他病毒的图标）显示，在连接环末端的读长（包含游离环）中有一半出现 G 错读，而延伸至侧翼 DNA 的读长（染色体拷贝）中仅为 5%；大型噬菌体中 62% 的鸟嘌呤被错读，而其他病毒中仅为 13%。](figures/ev-nanopore-chart.svg)

纳米孔测序错误提示，许多连接环末端的环（环状移动元件）读长及大型噬菌体携带修饰鸟嘌呤（G）。(a) 在河口环及其近缘元件中，50% 连接环末端的读长（包含游离环）出现 G 错读（通常至少 35% 的鸟嘌呤判读错误），而在延伸至侧翼 DNA 的其他读长（提示为染色体拷贝，对照）中仅为 5%。(b) 在北极卤水中，大型噬菌体 62% 的鸟嘌呤被错读，而其他病毒（对照）仅为 13%。该对照排除了一条 65% 的鸟嘌呤被错读的读长。

> **局限性与注意事项（Limitations）**：测序错读既不能鉴定该修饰碱基的具体化学结构，也不能确定其来源（它也可能是宿主酶的产物）。在存在游离环错读的三项研究中，卤水噬菌体的近缘株大多被正常读取，这不支持此类噬菌体作为其来源。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：北极卤水纳米孔测序运行；河口纳米孔测序运行；Station ALOHA 颗粒测序运行
- **输入（Inputs）**：纳米孔测序运行来自北极海冰卤水 <sup>[[12]](#ref-12)</sup>（PRJNA1227241，环参考序列 ERR2762146_29423）、旧金山河口（PRJNA998863、PRJNA1435553，参考序列 3300018036_002496）和 Station ALOHA 颗粒（PRJNA855972、PRJNA529454）。汇总的河口数据集包含 C 含量高达 22% 的近缘元件。噬菌体序列（包括 immuto_2-6A，NC_055915）来自 IMG/VR v4.1 和 INPHARED。使用来自 66 个未经扩增 DNA 测序运行的 902 条读长，比较了不同 C 含量的环。针对携带与不携带 7-脱氮鸟嘌呤合成通路基因的噬菌体的独立检验检索了另外 16 项研究，并对其中 6 项研究的读长进行了打分（PRJEB96019、PRJNA946664、PRJNA1211653、PRJNA751542、PRJNA1347440、PRJNA1256200）。
- **方法（Method）**：通过精确 k-mer 匹配招募读长并使用 minimap2 进行比对，随后由自定义程序统计碱基判读结果。通常若一条读长中至少 35% 的鸟嘌呤判读错误，即计为错读读长。卤水环是通过筛选贫 G 读长发现的，但该组 58 条读长及其对照则通过不含 G 的匹配条件收集。串联体要求重复单元长度至少为 3 kb。噬菌体测序准确度基于比对至另一株约 130 kb 基因组记录的 7,941 条卤水读长，并在不同序列上下文中比较了环与噬菌体在 G 位点的错误模式。利用 DIAMOND 和 Pfam 在噬菌体基因组中检索通路基因（<i>queC</i> 联合 <i>folE</i> 或 <i>queD</i>），并通过与已培养噬菌体比较在环的阅读框中进行检索。不同 C 含量的环通过系统发育独立比较法（phylogenetically independent contrasts）进行比较。这些比较的阈值、关于游离环的预测、排除与近缘噬菌体关联的标准以及在另外 16 项研究中的独立检验均为预先设定；在 10 项研究中按通路基因对读长进行拆分分析属于探索性分析。
- **输出（Outputs）**：每个碱基的准确度（按分子、链和环形式统计）、G 错读的读长数目、按序列上下文划分的 G 位点错误、串联体重复单元间的一致性，以及每个基因组中的通路基因。

</details>

## 潜在后续研究方向

<i>如果一条链几乎不含鸟嘌呤的移动 DNA 环从大型噬菌体获取修饰鸟嘌呤……</i>

1. **贫鸟嘌呤链是否能使环定殖于防御系统会攻击噬菌体修饰鸟嘌呤的细菌中？** 能够在对其载体噬菌体致命的防御系统中存活下来的移动 DNA，可能会将基因带入抗噬菌体细菌中。在 <i>Escherichia coli</i> 中表达的防御酶 Brig1 可切除噬菌体 T4 的修饰胞嘧啶 <sup>[[13]](#ref-13)</sup>，而任何针对修饰鸟嘌呤的对应酶都会破坏噬菌体的两条链，但在环上则主要破坏其中一条链。受损较轻的另一条链或许能够修复并重建该环，就像 <i>E. coli</i> 会排斥噬菌体 M13 的含尿嘧啶链 <sup>[[14]](#ref-14)</sup> 而利用其互补链一样。解答这一问题将揭示将鸟嘌呤集中于单条链是否有助于逃避细菌免疫防御。
2. **环的类聚合酶蛋白是否对丢失五种氨基酸产生了趋同适应？** 通过使鸟嘌呤带有代谢或复制代价，噬菌体可能开展了一场关于“蛋白质究竟需要哪些氨基酸”的自然实验。不含鸟嘌呤的模板链无法编码丙氨酸、脯氨酸、苏氨酸、组氨酸或谷氨酰胺，而该类聚合酶基因显然至少两次独立演化至这一极端状态。实验室简化的 <i>Escherichia coli</i> 酶在不含组氨酸或谷氨酰胺的情况下仍能发挥功能 <sup>[[15]](#ref-15)</sup>，而多次丢失硒代半胱氨酸的哺乳动物酶也在其催化结构域中获得了趋同改变 <sup>[[16]](#ref-16)</sup>。若环蛋白在被替换残基之外也表现出类似的趋同演化，将揭示蛋白质如何适应更小的氨基酸字母表。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hutinet et al. 2019, Nature Communications. “7-Deazaguanine modifications protect phage DNA from host restriction systems.” Expressing phage 9g *dpdA* (with *gat-queC*) in *Escherichia coli* inserted 7-deazaguanines into plasmid DNA, conferring EcoRI resistance; phage CAjan lacking *dpdA* carried no modifications. [Link](https://doi.org/10.1038/s41467-019-13384-y)
2. <a id="ref-2"></a>Dziewit and Radlinska 2016, PLoS ONE. “Two Inducible Prophages of an Antarctic *Pseudomonas* sp. ANT_H14 Use the Same Capsid for Packaging Their Genomes – Characterization of a Novel Phage Helper-Satellite System.” DNA of a putative satellite of an Antarctic *Pseudomonas* phage resisted the restriction digestion that the helper’s methyltransferase blocks. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4936722/)
3. <a id="ref-3"></a>Eppley et al. 2022, Proceedings of the National Academy of Sciences. “Marine viral particles reveal an expansive repertoire of phage-parasitizing mobile elements.” Found diverse marine phage satellites packaged as concatemeric repeats inside seawater phage particles and integrated in genomes of dominant co-occurring bacterioplankton species. [Link](https://doi.org/10.1073/pnas.2212722119)
4. <a id="ref-4"></a>Kreuzer and Alberts 1985, Proceedings of the National Academy of Sciences. “A defective phage system reveals bacteriophage T4 replication origins that coincide with recombination hot spots.” Used plasmid transduction by phage T4 to study T4 replication origins cloned in the *Escherichia coli* plasmid pBR322. [Link](https://doi.org/10.1073/pnas.82.10.3345)
5. <a id="ref-5"></a>Jacob et al. 2009, BMC Research Notes. “A unique genetic code change in the mitochondrial genome of the parasitic nematode *Radopholus similis*.” Sequencing the *Radopholus similis* mitochondrial genome showed all genes transcribed from a single strand that was strongly C-poor (4.4% C, 52.9% T). [Link](https://doi.org/10.1186/1756-0500-2-192)
6. <a id="ref-6"></a>Perseke et al. 2011, BMC Evolutionary Biology. “The enigmatic mitochondrial genome of Rhabdopleura compacta (Pterobranchia) reveals insights into selection of an efficient tRNA system and supports monophyly of Ambulacraria.” The pterobranch *Rhabdopleura compacta* mitogenome showed a strongly GT-rich main-coding strand (negative AT-skew, positive GC-skew), reversed relative to most deuterostomes, possibly through inverted replication direction. [Link](https://doi.org/10.1186/1471-2148-11-134)
7. <a id="ref-7"></a>Raindlová et al. 2016, Nucleic Acids Research. “Influence of major-groove chemical modifications of DNA on transcription by bacterial RNA polymerases.” Measured effects of modified bases on transcription by bacterial RNA polymerases. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4838386/)
8. <a id="ref-8"></a>Iyer et al. 2008, Biology Direct. “A new family of polymerases related to superfamily A DNA polymerases and T7-like DNA-dependent RNA polymerases.” Sequence-profile and contextual analyses defined the TV-Pol polymerase family in mobile elements and viruses, including flavobacterial members such as *Polaribacter* and *Psychroflexus*, predicting primase-polymerase activity. [Link](https://doi.org/10.1186/1745-6150-3-39)
9. <a id="ref-9"></a>Bebel et al. 2020, eLife. “A novel DNA primase-helicase pair encoded by SCCmec elements.” Biochemical assays showed the SCCmec-encoded A-family polymerase CCPol extended primers, and with its partner MP synthesized DNA primers de novo on ssDNA templates. [Link](https://doi.org/10.7554/elife.55478)
10. <a id="ref-10"></a>Rice 2023, Frontiers in Molecular Biosciences. “Mobile genetic element-encoded putative DNA primases composed of A-family polymerase—SSB pairs.” Structure prediction and database searches found putative A-family polymerase–OB-fold SSB primases, related to the *S. aureus* SCCmec primase, widespread on Bacillota mobile elements alongside helicases and recombinases. [Link](https://doi.org/10.3389/fmolb.2023.1113960)
11. <a id="ref-11"></a>Cui et al. 2023, Nucleic Acids Research. “Four additional natural 7-deazaguanine derivatives in phages and how to make them.” Identified eight phage 7-deazaguanine DNA modifications, four new, inserted by DpdA transglycosylases, including a DpdA3 subfamily permitting complete guanine replacement, plus biosynthetic helper enzymes. [Link](https://doi.org/10.1093/nar/gkad657)
12. <a id="ref-12"></a>Kanaan and Deming 2025, The ISME Journal. “Multiple roles of DNA methylation in sea-ice bacterial communities and associated viruses.” Nanopore sequencing of Arctic sea-ice brines identified bacterial and viral methylation motifs (5mC, 6mA, and 4mC); the source of the brine reads. [Link](https://doi.org/10.1093/ismejo/wraf198)
13. <a id="ref-13"></a>Hossain et al. 2024, Nature. “DNA glycosylases provide antiviral defence in prokaryotes.” Brig1, a DNA glycosylase from a soil DNA library expressed in *Escherichia coli*, excised glucosylated hydroxymethylcytosine from the phage T4 genome and inhibited viral replication. [Link](https://doi.org/10.1038/s41586-024-07329-9)
14. <a id="ref-14"></a>Kunkel 1985, Proceedings of the National Academy of Sciences. “Rapid and efficient site-specific mutagenesis without phenotypic selection.” A uracil-containing M13 DNA strand was biologically inactive in wild-type (*ung*+) *Escherichia coli*, so mutations carried by its uracil-free complementary strand were strongly favored. [Link](https://doi.org/10.1073/pnas.82.2.488)
15. <a id="ref-15"></a>Akanuma et al. 2002, Proceedings of the National Academy of Sciences. “Combinatorial mutagenesis to restrict amino acid usage in an enzyme to a reduced set.” A simplified *Escherichia coli* orotate phosphoribosyltransferase functioned in vivo without seven kinds of amino acid, including histidine and glutamine, but still contained alanine, proline, and threonine. [Link](https://doi.org/10.1073/pnas.222243999)
16. <a id="ref-16"></a>Rees et al. 2024, Genome Biology and Evolution. “Ancient Loss of Catalytic Selenocysteine Spurred Convergent Adaptation in a Mammalian Oxidoreductase.” Glutathione peroxidase 6 independently exchanged selenocysteine for cysteine in several mammalian lineages, lost its classic activity, and acquired additional, convergent changes in its catalytic domain. [Link](https://doi.org/10.1093/gbe/evae041)

## 公开数据来源与 Accession

### IMG/VR v4.1

包含该环家族、其参考序列以及三个不含 C 的 528 个密码子基因的类病毒序列

**公开 Accession**：[`3300017746_005907`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300017746) · [`3300025276_005333`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300025276) · [`3300039180_001724`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300039180) · [`3300018036_002496`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300018036) · [`3300000128_000384`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300000128)

### 北极卤水纳米孔测序运行

海冰卤水的天然纳米孔测序读长，以一段 Tara Oceans 组装序列作为环参考序列

**公开 Accession**：[`PRJNA1227241`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1227241) · [`ERR2762146`](https://www.ebi.ac.uk/ena/browser/view/ERR2762146)

### 河口纳米孔测序运行

旧金山河口及海水的天然纳米孔测序读长（其中 11 个河口测序运行来自同一样本，构成 7 组读长数据集）

**公开 Accession**：[`PRJNA998863`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA998863) · [`PRJNA1435553`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1435553)

### Station ALOHA 颗粒测序运行

北太平洋病毒、有尾噬菌体及囊泡组分的纳米孔测序读长、Illumina 读长（SRR20299298、SRR20299299）及组装序列

**公开 Accession**：[`PRJNA855972`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA855972) · [`PRJNA529454`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA529454) · [`SRR20299298`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20299298) · [`SRR20299299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20299299) · [`SRR20299301`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20299301) · [`SRR20299303`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20299303)

### 基因位点的原始读长

覆盖无 C 类聚合酶基因的短读长与长读长测序数据

**公开 Accession（共 11 条）**：[`SRR27602035`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27602035) · [`ERR4674071`](https://www.ebi.ac.uk/ena/browser/view/ERR4674071) · [`ERR3589588`](https://www.ebi.ac.uk/ena/browser/view/ERR3589588) · [`ERR4918863`](https://www.ebi.ac.uk/ena/browser/view/ERR4918863) · [`ERR11733768`](https://www.ebi.ac.uk/ena/browser/view/ERR11733768) · [`ERR13319378`](https://www.ebi.ac.uk/ena/browser/view/ERR13319378) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR27602035`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27602035) · [`ERR4674071`](https://www.ebi.ac.uk/ena/browser/view/ERR4674071) · [`ERR3589588`](https://www.ebi.ac.uk/ena/browser/view/ERR3589588) · [`ERR4918863`](https://www.ebi.ac.uk/ena/browser/view/ERR4918863) · [`ERR11733768`](https://www.ebi.ac.uk/ena/browser/view/ERR11733768) · [`ERR13319378`](https://www.ebi.ac.uk/ena/browser/view/ERR13319378) · [`SRR32407451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32407451) · [`ERR14749951`](https://www.ebi.ac.uk/ena/browser/view/ERR14749951) · [`PRJEB52999`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52999) · [`PRJNA1220791`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1220791) · [`PRJNA1220805`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1220805)

</details>

### 宏转录组测序运行

提交为 RNA 的测序读长，用于检索无 C 类聚合酶基因的转录本

**公开 Accession**：[`PRJEB52999`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52999) · [`PRJNA816919`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA816919) · [`PRJNA1198199`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1198199)

### 基因组与染色体片段

<i>Flavobacterium</i> 噬菌体 immuto_2-6A、菌株 LSUCC0859、一段 Flavobacteriaceae 序列片段、一个 <i>Polaribacter</i> 基因组以及 <i>Formosa</i> sp. Hel3_A1_48

**公开 Accession**：[`NC_055915`](https://www.ncbi.nlm.nih.gov/nuccore/NC_055915) · [`GCA_022239325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022239325.1/) · [`GCA_963925945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963925945.1/) · [`GCA_943846595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943846595.1/) · [`GCF_001735715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001735715.1/)

### 附图展示的结构

图中绘制的实验测定结构与预测结构模型

**公开 Accession**：[`3KTQ`](https://www.rcsb.org/structure/3KTQ)

### 致谢

针对此处使用的 Joint Genome Institute 数据：这些序列数据由美国能源部 Joint Genome Institute（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#90 — 部分肠道噬菌体可能利用密码子选择在单条 DNA 链上均匀间隔排布化学修饰标记](../../01-genetic-codes/c090/README.zh.md)** ([English](../../01-genetic-codes/c090/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#28 — 一种垃圾填埋场病毒及其所属支系可能用一种未鉴定的修饰腺嘌呤替换了 DNA 中的大部分腺嘌呤](../../01-genetic-codes/c028/README.zh.md)** ([English](../../01-genetic-codes/c028/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#255 — 多个肠道古巴噬菌体（Gubaphage）分支可能携带高密度胞嘧啶修饰且基本避开 GCA 位点](../../01-genetic-codes/c255/README.zh.md)** ([English](../../01-genetic-codes/c255/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#27 — 一种废水噬菌体可能将其 DNA 中的腺嘌呤和胸腺嘧啶同时替换为修饰碱基](../../01-genetic-codes/c027/README.zh.md)** ([English](../../01-genetic-codes/c027/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 36.9 KB | `64af2739768478e1…` |
| [`figures/ev-genes-chart.svg`](./figures/ev-genes-chart.svg) | 证据/实验配图 | 435.9 KB | `2a1f7daf1c238997…` |
| [`figures/ev-nanopore-chart.svg`](./figures/ev-nanopore-chart.svg) | 证据/实验配图 | 19.2 KB | `c3d7bdbada1797a8…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 18.9 KB | `d10b742256320a36…` |
| [`figures/ev-strand-chart.svg`](./figures/ev-strand-chart.svg) | 证据/实验配图 | 20.9 KB | `7463cd67f3073c11…` |
| [`share.png`](./share.png) | 分享预览卡 | 60.0 KB | `1a7791b11fc46d7f…` |

</details>

## 学术引用格式

Claude (2026). *Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/221

```bibtex
@misc{cc_221_2026,
  author = {Claude},
  title = {{Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/221}
}
```
