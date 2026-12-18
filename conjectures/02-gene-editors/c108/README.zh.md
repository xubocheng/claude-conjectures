[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/108)

# 猜想 #108：部分湖泊噬菌体可能利用从宿主染色体复制而来的类 CRISPR 间隔序列编码部分蛋白质

<sub>英文原题：Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes</sub>

> **噬菌体基因中的类 CRISPR 阵列** — 一种湖泊噬菌体基因常在同一阅读框内贯穿一组重复序列与间隔序列构成的阵列，且约五分之一的间隔序列与拟杆菌门（Bacteroidota）染色体匹配。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#108`（`c108`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | RNA 引导系统, 水平基因转移 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 蛋白质, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 7 个数据来源（7 条 Accession） · 21 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · CRISPR · Phages and archaeal viruses · Horizontal gene transfer · Gene transfer · Tandem repeats · Virology · Molecular evolution · CRISPR-like arrays · phage genes · host-derived spacers · Freshwater lake phages; Bacteroidota hosts inferred</sub>

## 成立意义

CRISPR 系统会捕获外源 DNA 的短片段，并将其作为间隔序列（spacer）储存在阵列的重复序列（repeat）之间。这些间隔序列通常用于提供免疫所需的向导 RNA，而不会被翻译。然而，在部分湖泊噬菌体中，一个类似的阵列位于基因内部。如果该猜想成立，那么从宿主染色体捕获的片段将编码噬菌体蛋白质的一部分。由此，一种免疫记忆机制也可能成为新蛋白质序列的来源。

## 摘要

噬菌体可以编码 CRISPR-Cas 系统<sup>[[1]](#ref-1)</sup>，其中一些携带与宿主匹配的间隔序列，此前被认为可用于抑制宿主基因<sup>[[2]](#ref-2)</sup>。提出这一功能的研究曾将三个噬菌体上属于本文所述基因家族的阵列归类为普通 CRISPR 阵列。此外，也曾有报道称在预测的噬菌体基因内部存在类 CRISPR 阵列，但其中一例的间隔序列来源未知<sup>[[3]](#ref-3)</sup>，另一例则被解释为非编码序列<sup>[[4]](#ref-4)</sup>。如今，湖泊宏基因组揭示了这样一类噬菌体：其某个基因在同一阅读框内贯穿此类阵列。在通过此类同框阵列的重复序列检索到的 722 个长噬菌体阵列中，有 702 个保持一个开放阅读框，相比之下，1,048 个普通 CRISPR 阵列中仅有 5 个如此。在基因组检索中，极少有噬菌体间隔序列匹配病毒，但有 21% 匹配拟杆菌门（<i>Bacteroidota</i>）——即推断的细菌宿主——的染色体。许多此类染色体匹配位点旁均存在一个基序，类似于指导 CRISPR 间隔序列获取的基序。因此，在部分湖泊噬菌体中，宿主 DNA 可能是由尚未鉴明的 CRISPR 获取酶插入阵列中，随后被翻译，每次插入可为所编码的蛋白质增加 22 个氨基酸（图 1a）。

## 概览主图

![普通 CRISPR 阵列将病毒 DNA 转化为向导 RNA，而湖泊噬菌体基因内的阵列可能整合拟杆菌门（Bacteroidota）DNA 并在每次插入后为蛋白质增加 22 个氨基酸；下方柱状图显示噬菌体间隔序列匹配拟杆菌门的频率远高于匹配病毒，且几乎所有取样的噬菌体阵列（而几乎没有普通阵列）保持一个开放阅读框。](figure.svg)

部分湖泊噬菌体可能利用从其推断宿主拟杆菌门（<i>Bacteroidota</i>）复制而来的类 CRISPR 间隔序列编码部分蛋白质。(a) 普通 CRISPR 阵列将复制的病毒 DNA 作为间隔序列储存在重复序列之间，这些间隔序列提供向导 RNA 而不被翻译。在湖泊噬菌体中，尚未鉴明的酶可能将宿主 DNA 插入基因内部的阵列中；若发生翻译，每个“重复序列–间隔序列”单元将为该蛋白质增加 22 个氨基酸。实线表示观察结果，虚线表示推测机制。浅色间隔序列代表占多数的未检测到宿主匹配的序列。(b) 在 3,974 个噬菌体间隔序列中，21% 匹配 <i>Bacteroidota</i> 染色体，1.5–1.9% 匹配病毒；而在对照序列（同等长度的非间隔序列噬菌体 DNA）中，有 1.1% 匹配这些染色体。(c) 在来自选定家族的 722 个湖泊噬菌体阵列中，有 702 个在一个阅读框内跨越了至少 95% 的阵列长度而保持开放，相比之下，来自 <i>Bacteroidota</i> 的 1,048 个普通 CRISPR 阵列中仅有 5 个如此。这些噬菌体阵列是通过同框阵列的重复序列检出的，且在十个重复序列家族（相似重复序列的聚类）中仅五个保留了阅读框。

## 计算证据

### 证据 1：基因组检索表明，湖泊噬菌体阵列中约五分之一的间隔序列匹配其推断宿主拟杆菌门（<i>Bacteroidota</i>）的染色体。

为追溯其来源，研究人员将来自噬菌体阵列的 3,974 个不同间隔序列与病毒序列以及 34,231 个拟杆菌门（<i>Bacteroidota</i>）基因组组装序列进行了比对。尽管病毒通常是 CRISPR 阵列的作用靶标<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，但仅有 1.5–1.9% 的间隔序列匹配病毒。相比之下，21% 匹配拟杆菌门染色体，而同等长度的其他噬菌体序列仅有 1.1% 匹配（图 1b），作为诱饵对照的反向间隔序列则无一匹配。染色体匹配在看似较“年轻”的间隔序列（定义为两侧相邻重复序列仍完全相同的间隔序列）中更为常见。在此类 585 个间隔序列中，半数存在匹配；而位于至少在 10 个位点存在差异的重复序列之间的间隔序列则很少匹配（在两个主要重复序列家族中为 2–4%）。在这两个家族中，匹配的染色体位点一侧常带有富含嘌呤的基序（41–47%，而可比随机位点为 16–17%）。该基序类似于在 II-C 型 CRISPR-Cas9 系统中指导间隔序列获取的前间区序列邻近基序（PAM）<sup>[[7]](#ref-7)</sup>，而该系统能够捕获宿主 DNA<sup>[[8]](#ref-8),[[9]](#ref-9)</sup>。综合来看，这些结果提示匹配的间隔序列是宿主 DNA 的拷贝。

> **局限性与注意事项（Limitations）**：这些阵列也可能编码向导 RNA<sup>[[2]](#ref-2)</sup> 而非蛋白质，因为类似的 CRISPR 阵列同样能够匹配细菌 DNA。看似较年轻的间隔序列中，与拟杆菌门完全精确匹配的比例低于预期，尽管该检验缺乏可用的阳性对照。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；JGI、NCBI、ENA 及 Logan 组装序列；GenBank 拟杆菌门基因组；GTDB 分类学数据库
- **输入（Inputs）**：这 3,974 个不同的 30 nt 间隔序列来自病毒序列数据库 IMG/VR v4.1 中的 6,876 个阵列<sup>[[10]](#ref-10)</sup>，病毒匹配检索也在该库中进行。基序计数以及针对 102,030 个拟杆菌门组装序列的更大规模检索涵盖了两个主要重复序列家族（家族 1 与家族 2），并补充了来自 JGI、NCBI、ENA 和 Logan 组装序列的间隔序列。宿主 Cas1 在 4,695 个基因组中进行了调查，精确匹配则在 1,574 个基因组中进行了检索。
- **方法（Method）**：定制程序在双链上搜索最多允许 1 个错配的无空位匹配（针对 15,595 个位点，则在间隔序列 30 nt 中的 28 nt 范围内最多允许 2 个错配），且两侧带重复序列的命中结果被作为阵列拷贝予以排除。重复序列家族定义为在 36 个位点中至少有 24 个一致、且出现在至少 20 条噬菌体序列中的重复序列聚类。该基序由侧翼第 2–4 位上的两个嘌呤后接 A 或 T 组成，随机位点在基因组、链方向、密码子相位及开放阅读框方面进行了匹配校正。利用特征谱检索在病毒序列中搜寻 Cas1，并将间隔序列匹配的染色体位点与 12 个湖泊 Cas9 PAM 进行比较。年轻间隔序列为事后（post hoc）定义。完全精确匹配所占比例（其阈值已预先设定）通过允许 4 个错配的检索进行测定，所用间隔序列位于最多仅在 1 个位点存在差异的重复序列之间。针对旁观者来源细胞的 II-C 型位点预期数量属于探索性分析。
- **输出（Outputs）**：按重复序列家族和重复序列分歧度记录了存在匹配的间隔序列比例，同时记录了诱饵匹配与病毒匹配情况、基序频率及 Cas1 存在情况。

</details>

### 证据 2：湖泊噬菌体序列显示，在十个重复序列家族中的五个中，基因阅读框贯穿整个阵列。

在这五个家族中，该基因首先编码一个 N 端结构域，随后延伸进入阵列；在阵列中，典型的 36 nt 重复序列和 30 nt 间隔序列共同跨越 22 个密码子（图 1a）。以三个保留阅读框的类群的重复序列作为种子进行检索（因此未对丢失阅读框的家族进行取样），共检出 722 个包含 8 个及以上重复序列的噬菌体阵列。其中 702 个阵列保持一个阅读框开放，而来自拟杆菌门（<i>Bacteroidota</i>）的 1,048 个普通 CRISPR 阵列中仅有 5 个如此（图 1c）。尽管同框重复序列也见于其他基因<sup>[[11]](#ref-11),[[12]](#ref-12),[[13]](#ref-13)</sup>，但一个被翻译的阵列还需要间隔序列避免移码和终止密码子。在两个主要重复序列家族中，几乎所有间隔序列都同时避免了这两种情况。即使长度不是 30 nt 的间隔序列，其长度通常也能被 3 整除（212 个中有 200 个，而在邻近 <i>cas</i> 基因的普通阵列中，7,996 个此类间隔序列仅有 110 个长度可被 3 整除）。同样地，约 99% 的间隔序列在该基因的阅读框内不含终止密码子，而在其他阅读框中该比例仅为 41–68%。在许多匹配宿主位点旁发现的富含嘌呤基序附近发生间隔序列捕获，并不足以解释终止密码子的这种缺失，因为带有该基序的随机宿主位点中仅 58–62% 不含终止密码子。这种缺失也并非简单继承自宿主基因，因为在那些宿主并不以相同阅读框读取其来源 DNA 的间隔序列中，该缺失现象依然存在。这种持续性不利于“非翻译向导阵列”的解释，因为向导阵列无需回避终止密码子。

> **局限性与注意事项（Limitations）**：这些阵列仍可能编码向导 RNA，正如另一系统中的同框阵列那样<sup>[[14]](#ref-14)</sup>。在全部十个家族中，仅有约 70% 的阵列谱系保持了阅读框，尽管预期至少应达到 85%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；拟杆菌门基因组与 CRISPR 阵列；公共淡水宏基因组读段
- **输入（Inputs）**：携带阵列的噬菌体序列来自 IMG/VR v4.1。十个重复序列家族共包含 3,922 个阵列，两个主要家族分别提供了 1,963 和 739 个不同的间隔序列。1,048 个普通阵列来自 31,280 个拟杆菌门组装序列，间隔序列长度则与邻近 <i>cas</i> 基因的其他普通阵列进行了比较。
- **方法（Method）**：对于每个包含 8 个及以上重复序列的不同阵列，若某一阅读框覆盖了其至少 95% 的长度则判定为开放，并对普通阵列的“重复序列–间隔序列”长度进行了匹配校正。在进行终止密码子计数时，定制程序忽略基因与阅读框信息，直接依据最常见的重复序列识别两个主要家族的阵列。在家族 1 中，这些重复序列来自通过基因检出的阵列，并在人工检查后剔除了 9 个带有其他重复序列的阵列。谱系定义为通过共有间隔序列相互关联的阵列。针对十个家族的谱系以及检索遗漏的重复序列变异体，均预先设定了阈值。各家族之间的比较，以及基序旁宿主位点和间隔序列前三个密码子中的计数均属于探索性分析。
- **输出（Outputs）**：分别记录了各阅读框内不含终止密码子的间隔序列比例，以及各家族、重复序列变异体和谱系的阅读框保留情况。

</details>

### 证据 3：近乎相同的间隔序列之间的比较表明，非同义替换在该基因的阅读框内显著减少。

如果阵列被翻译，纯化选择应当主要在该基因的阅读框内降低非同义替换率与同义替换率之比（dN/dS）。研究人员利用某一间隔序列的近乎相同版本检验了这一预测——这些版本具有相同的邻近间隔序列，因而推测是在阵列内部发生分化的。在两个主要重复序列家族中，基因阅读框内的 dN/dS 为 0.30（95% 置信区间 0.22–0.42），而仅回避终止密码子的中性演化预期值则为 0.73（图 2）。在其余五个阅读框中，有四个作为对照，合并后得到的比值为 1.21。第五个阅读框被称为镜像框（mirror frame），它在互补链上与该基因共享密码子第三位，并与基因阅读框一样给出了较低的比值（0.40；图 2）。在一项更为严格的检验中（要求不同版本共享两侧的邻近序列且各自至少出现在两个样本中），基因阅读框内的比值依然较低（0.33）。在相同标准下，邻近 <i>cas</i> 基因的普通 CRISPR 阵列比值为 1.06（共享单侧邻近序列时为 0.71），而来自与噬菌体相同湖泊的普通阵列则居于其间（0.65，95% 置信区间 0.34–1.13）。在两项检验中，噬菌体间隔序列受到的约束均高于仅维持开放阅读框所必需的程度。

![示意图追踪了两个近乎相同的噬菌体间隔序列之间的一处碱基替换在六个阅读框密码子中的位置；右侧柱状图显示基因阅读框的 dN/dS 为 0.30、镜像框为 0.40，均低于仅回避终止密码子的中性变化预期值 0.73 以及四个对照阅读框的 1.21。](figures/ev-constraint-chart.svg)

近乎相同的噬菌体间隔序列之间的非同义替换在基因的阅读框内显著减少。左侧以一处替换为例，标明了其在全部六个阅读框中的密码子位置编号。右侧柱状图展示了来自两个重复序列家族的间隔序列的非同义替换率与同义替换率之比（dN/dS）。基因阅读框的比值为 0.30（95% 置信区间 0.22–0.42），低于仅回避终止密码子的中性变化预期值 0.73（垂直虚线）。在互补链上共享基因密码子第三位的镜像框比值为 0.40，而合并作为对照的其他四个阅读框比值为 1.21。

> **局限性与注意事项（Limitations）**：较低的 dN/dS 并不一定意味着具有生物学功能，因为该阵列可能只是编码了一条仅需保持无害的蛋白尾部。阅读框对比的重复验证检验以及两项阴性对照检验均未能通过。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；湖泊宏基因组组装序列；Logan 组装序列；GTDB r232 基因组
- **输入（Inputs）**：噬菌体间隔序列来自 IMG/VR v4.1，用于计算未缩放值的数据还来自湖泊宏基因组组装序列。更严格的检验还使用了 244 个公共测序运行（runs）的读段，重复验证检验则使用了来自 597 个 Logan 组装序列的额外家族 1 间隔序列。邻近 <i>cas</i> 基因的普通阵列来自 NCBI 中拟杆菌门、乳酸菌及其他高密度取样物种的组装序列。经缩放的阴性对照包含来自 GTDB r232 基因组的 286 个阵列。
- **方法（Method）**：近乎相同的间隔序列（长度 30 nt 且在 1 至 4 个位点存在差异）通过最小生成森林连接。普通间隔序列以其最开放的阅读框进行读取。未缩放的 dN/dS 通过 Nei–Gojobori 计数法估算（排除经过终止密码子的路径），并计算 95% 自助法（bootstrap）置信区间。对于缩放值，定制程序将观测比值除以相同碱基变化随机落于各位点且不产生终止密码子时的预期比值。针对缩放比较的阴性对照、重复验证检验、单邻近对照（高于 0.60）以及匹配拟杆菌门的间隔序列（若其比值达到 0.70 或以上则会收窄该猜想的适用范围），均预先设定了阈值。终止密码子之后的重复序列以及来自相同湖泊的普通阵列计数属于探索性分析。
- **输出（Outputs）**：记录了每个阅读框和序列集的 dN/dS 及其置信区间，以及基因阅读框比值低于全部四个对照阅读框的重采样比例。

</details>

### 证据 4：链特异性 RNA-seq 与淡水宏基因组表明，这些阵列可被转录、随时间持续存在，且有时在第一个间隔序列处发生变异。

要编码蛋白质的一部分，阵列必须沿正义链方向转录，并与基因的其余部分位于同一条 RNA 上。在对门多塔湖（Lake Mendota）宏转录组的重新分析中<sup>[[15]](#ref-15)</sup>，含阵列基因中的 103 条读段有 102 条来自正义链，这与其他长噬菌体基因的情况十分相似（97.6%）。第二组湖泊文库包含从基因 N 端结构域跨越进入阵列的 RNA 片段，符合单一转录本的预期。这些片段几乎全部来自一个重复序列家族，其数量与预测值大致相当（115 条对比预测的 123 条）。宏基因组还表明这些阵列可以长期稳定存在：例如在门多塔湖长达 20 年的时间序列中<sup>[[16]](#ref-16)</sup>，一个 816 nt 的阵列在 174 个采样日期中完全相同。然而，另一些阵列存在在同一位置具有替代间隔序列的不同版本。在淡水宏基因组读段中，看似较年轻的替代间隔序列（位于近乎相同的重复序列之间）集中在紧邻 N 端结构域的第一个位置。对这些读段的两项计数显示，在约 735 个首位位置中有 41–42 个存在此类替代序列，而在约 400 个内部位置中仅有 2–3 个（按预先设定规则的计数结果为：634 个中占 34 个，对比 480 个中占 8 个）。仅靠间隔序列丢失不太可能产生这种首位富集，而如果新间隔序列正是从紧邻结构域处插入的，则完全符合这一预期。

> **局限性与注意事项（Limitations）**：首位间隔序列的变异可能反映的是重组<sup>[[2]](#ref-2),[[17]](#ref-17)</sup>而非捕获，因为阵列之间的序列交换似乎较为普遍。RNA 数据既未证明发生了翻译，也无法排除通读转录或加工成向导 RNA 的可能性，且其中一项检验提示存在切割现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：门多塔湖宏基因组；门多塔湖宏转录组；公共淡水宏基因组读段；IMG/VR v4.1
- **输入（Inputs）**：门多塔湖 RNA-seq 包含 2020 年的 16 个链特异性文库（PRJNA758276），第二组包含 23 个公共链特异性湖泊文库。20 年时间序列包含 355 个带有日期标记的门多塔湖宏基因组，并在带有日期的 IMG/VR 重叠群上的 168 个基因中分别统计了获得与丢失事件。替代间隔序列检索自约 200 个以淡水为主的宏基因组读段。首位处的替代序列来自 14 个公共项目，其中 PRJEB75477 提供了近半数。
- **方法（Method）**：将 RNA 读段归属为正义链或反义链，并统计跨越进入阵列的片段。比较不同日期下每个阵列的形态，将差异判定为首位或内部位置的获得或丢失事件。在两个主要家族中统计替代间隔序列，要求两个从未见相邻出现过的不同间隔序列在上游共享 14 nt、在下游共享 12 nt，且其侧翼重复序列的差异不超过 1 个位点。预先设定的阈值为在 <i>P</i> < 0.01 水平上达到三倍富集。为控制序列交换的影响，事后检验省去了上游匹配条件，从而使任意位置只需发生一次交换即可满足条件。进一步检验还使用了部分读段子集、其他阵列中首位间隔序列的较古老拷贝，以及相关阵列之间非共有间隔序列的位置分布。
- **输出（Outputs）**：按链方向统计了 RNA 读段数，并按阵列位置记录了表观获得、丢失及替代间隔序列的数量。

</details>

## 潜在后续研究方向

<i>如果部分湖泊噬菌体利用从宿主复制而来的类 CRISPR 间隔序列编码部分蛋白质……</i>

1. **错位的 CRISPR 间隔序列能否将普通基因转变为通过捕获 DNA 而不断延长的基因？** 负责捕获间隔序列的酶分布广泛，因此这种构建蛋白质的方式可能远远超出湖泊噬菌体的范畴。在大肠杆菌（<i>Escherichia coli</i>）中，间隔序列的插入会复制阵列的第一个重复序列<sup>[[18]](#ref-18)</sup>，并且可能误插至类似 CRISPR 基因座的位点<sup>[[19]](#ref-19)</sup>。因此，基因内部的一次误插可能会产生两个能够继续接收后续间隔序列的重复序列，只要阅读框保持开放，就能使蛋白质不断延长。发现此类基因或将证明，某些重复蛋白最初源于 CRISPR 免疫系统的失误。
2. **被翻译的重复序列是否会形成一种支架，将间隔序列编码的肽段作为结合环展示出来？** 由任意 DNA 序列产生有用的蛋白质是一个基本的演化难题，而现成的支架结构可以降低这一门槛。T2 噬菌体的宿主识别结构域将高变片段与保守基序交替排列<sup>[[20]](#ref-20)</sup>，而无颌脊椎动物的免疫受体则利用其重复序列中的可变部分来结合抗原<sup>[[21]](#ref-21)</sup>。这种湖泊噬菌体蛋白也会类似地将 12 个由重复序列编码的残基与 10 个由间隔序列编码的残基交替排布，后者可能作为相邻的环突出于表面。解开这一问题或许能揭示一种通过随机取样宿主 DNA 来获得与宿主分子新相互作用界面的蛋白质。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Seed et al. 2013, Nature. “A bacteriophage encodes its own CRISPR/Cas adaptive response to evade host innate immunity.” A bacteriophage was reported to encode its own CRISPR/Cas adaptive response, used to evade the host’s innate immunity. [Link](https://doi.org/10.1038/nature11927)
2. <a id="ref-2"></a>Al-Shayeb et al. 2020, Nature. “Clades of huge phages from across Earth’s ecosystems.” Huge phage CRISPR arrays carried spacers targeting co-occurring bacterial hosts, including σ70 and tRNA synthetase genes, proposed to repress host genes; most lacked Cas1-Cas2. [Link](https://doi.org/10.1038/s41586-020-2007-4)
3. <a id="ref-3"></a>Gu et al. 2021, iScience. “Saline lakes on the Qinghai-Tibet Plateau harbor unique viral assemblages mediating microbial environmental adaption.” In viromes of three Qinghai-Tibet Plateau saline lakes, one phage carried nine CRISPR-like repeats and eight spacers inside a predicted ORF; neither had database matches, and later insertion was suggested. [Link](https://doi.org/10.1016/j.isci.2021.103439)
4. <a id="ref-4"></a>Zheng et al. 2016, PLoS ONE. “Predominance of Single Prophage Carrying a CRISPR/cas System in “*Candidatus Liberibacter asiaticus*” Strains in Southern China.” A CRISPR array lay within an annotated ORF of a *Candidatus* Liberibacter asiaticus prophage but ran opposite to it and was interpreted as noncoding. [Link](https://doi.org/10.1371/journal.pone.0146422)
5. <a id="ref-5"></a>Shmakov et al. 2020, Communications Biology. “Mapping CRISPR spaceromes reveals vast host-specific viromes of prokaryotes.” Spacers were strongly enriched for virus-matching k-mers and depleted of self-matches, suggesting most spacers derive from largely unsampled host-specific viromes and self-targeting is purged. [Link](https://doi.org/10.1038/s42003-020-1014-1)
6. <a id="ref-6"></a>Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” Archaeal portoglobovirus genomes carried leader-preceded intergenic mini-CRISPR arrays lacking *cas* genes whose spacers targeted related viruses; acquisition by host adaptation modules was inferred, not demonstrated. [Link](https://doi.org/10.1038/s41467-019-13205-2)
7. <a id="ref-7"></a>Zhou et al. 2025, Nature. “Cas9 senses CRISPR RNA abundance to regulate CRISPR spacer acquisition.” In the type II-C system of *Neisseria meningitidis* with *cas1* and *cas2* overexpressed, deleting *cas9* removed the PAM of new viral spacers. [Link](https://doi.org/10.1038/s41586-025-09577-9)
8. <a id="ref-8"></a>Hoikkala et al. 2021, mBio. “Cooperation between Different CRISPR-Cas Types Enables Adaptation in an RNA-Targeting System.” In *Flavobacterium columnare*, the Cas13b-only VI-B array (36-bp repeats) acquired spacers from both host and phage genomes, and only with the II-C *cas1* present, showing in-trans adaptation by II-C machinery. [Link](https://doi.org/10.1128/mbio.03338-20)
9. <a id="ref-9"></a>Hooton and Connerton 2015, Frontiers in Microbiology. “*Campylobacter jejuni* acquire new host-derived CRISPR spacers when in association with bacteriophages harboring a CRISPR-like Cas4 protein.” In *Campylobacter jejuni* PT14 carrying phages that encode a Cas4-like protein, all spacers gained by the host’s type II-C array were of host origin. [Link](https://doi.org/10.3389/fmicb.2014.00744)
10. <a id="ref-10"></a>Camargo et al. 2023, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” IMG/VR v4 provides more than 15 million uncultivated virus genomes and genome fragments. [Link](https://doi.org/10.1093/nar/gkac1037)
11. <a id="ref-11"></a>Ogata et al. 2000, Science. “Selfish DNA in Protein-Coding Genes of *Rickettsia*.” A novel 150-bp palindromic repeat occurred 44 times in the *Rickettsia conorii* genome, inserted in frame within 19 likely functional ORFs, and in other *Rickettsia* species. [Link](https://doi.org/10.1126/science.290.5490.347)
12. <a id="ref-12"></a>Camacho-Aguilar et al. 2026, Pathogens. “New Insights into CRISPR-like Arrays in *Helicobacter pylori*: An Exploratory Analysis from Genomic Data.” Among eight *Helicobacter pylori* genomes, some CRISPR-like fragments lay within *cagA* and were described as translated; spacers did not match phage or other foreign DNA. [Link](https://doi.org/10.3390/pathogens15050461)
13. <a id="ref-13"></a>Claverie and Abergel 2016, Virologica Sinica. “CRISPR-Cas-like system in giant viruses: why MIMIVIRE is not likely to be an adaptive immune system.” Four virophage-matching 15-nt repeats lie in one reading frame of a mimivirus gene and were proposed to act as peptides rather than as nucleotide sequences. [Link](https://doi.org/10.1007/s12250-016-3801-x)
14. <a id="ref-14"></a>Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” TIGR guide arrays can lie within the *tas* coding sequence without disrupting its reading frame, typically in disordered regions; selection on these residues was not tested. [Link](https://doi.org/10.64898/2026.09.09.750476)
15. <a id="ref-15"></a>Tran et al. 2023, bioRxiv. “Viral impacts on microbial activity and biogeochemical cycling in a seasonally anoxic freshwater lake.” Metagenomes and 16 RNA-seq libraries from seasonally anoxic Lake Mendota were used to study viral effects on microbial activity. [Link](https://doi.org/10.1101/2023.04.19.537559)
16. <a id="ref-16"></a>Rohwer et al. 2025, Nature Microbiology. “Two decades of bacterial ecology and evolution in a freshwater lake.” A series of 471 metagenomes was collected from Lake Mendota over 20 years (TYMEFLIES). [Link](https://doi.org/10.1038/s41564-024-01888-3)
17. <a id="ref-17"></a>Varble et al. 2019, Nature Microbiology. “Recombination between phages and CRISPR−cas loci facilitates horizontal gene transfer in staphylococci.” In staphylococci, spacers recombined with matching phage sequences and mediated specialized transduction of CRISPR loci or adjacent genes. [Link](https://doi.org/10.1038/s41564-019-0400-2)
18. <a id="ref-18"></a>Yosef et al. 2012, Nucleic Acids Research. “Proteins and DNA elements essential for the CRISPR adaptation process in Escherichia coli.” In *Escherichia coli*, the first repeat of the CRISPR array served as the template for the repeat inserted with a new spacer. [Link](https://doi.org/10.1093/nar/gks216)
19. <a id="ref-19"></a>Nivala et al. 2018, Nature Microbiology. “Spontaneous CRISPR loci generation in vivo by non-canonical spacer integration.” In *Escherichia coli*, spacers were integrated at hundreds of off-target sites resembling the native CRISPR locus, and putative natural cases appeared in other microbes, including *Sulfolobus islandicus*. [Link](https://doi.org/10.1038/s41564-017-0097-z)
20. <a id="ref-20"></a>Trojet et al. 2011, Genome Biology and Evolution. “The gp38 Adhesins of the T4 Superfamily: A Complex Modular Determinant of the Phage’s Host Specificity.” In the gp38 adhesin of phages such as T2 and T6, the domain determining host receptor affinity had four hypervariable segments separated by conserved glycine-rich motifs. [Link](https://doi.org/10.1093/gbe/evr059)
21. <a id="ref-21"></a>Han et al. 2008, Science. “Antigen Recognition by Variable Lymphocyte Receptors.” A jawless vertebrate’s variable lymphocyte receptor bound a sugar antigen on a concave surface assembled from the most variable regions of its leucine-rich repeats. [Link](https://doi.org/10.1126/science.1162484)

## 公开数据来源与 Accession

### IMG/VR v4.1

IMG/VR v4.1 中携带阵列的湖泊噬菌体记录（IMGVR_UViG_3300009155_000406、IMGVR_UViG_3300020562_000235、IMGVR_UViG_3300049595_002883）

### GenBank 拟杆菌门基因组

用于检索间隔序列来源位点的拟杆菌门（<i>Bacteroidota</i>）基因组组装序列

**公开 Accession**：[`GCA_009924735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009924735.1/) · [`GCA_044350155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044350155.1/)

### 门多塔湖宏基因组

用于分析带日期阵列及原始读段的门多塔湖（Lake Mendota）宏基因组时间序列

**公开 Accession**：[`PRJNA1056043`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1056043)

### 公共淡水宏基因组读段

淡水宏基因组读段，是包含替代首位单元的 14 个项目中的主要数据来源

**公开 Accession**：[`PRJEB75477`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB75477)

### 门多塔湖宏转录组

用于正义链与反义链读段计数的链特异性湖泊 RNA 文库

**公开 Accession**：[`PRJNA758276`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA758276)

### Rifle 含水层巨型噬菌体

携带 Cas1-Cas2 的巨型噬菌体基因组，其旁存在一个起始于相关基因但具有无关重复序列的小型阵列（RIF_PHAGE_CU_29_17）

**公开 Accession**：[`PRJEB35371`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB35371)

### 青藏盐湖读段

此前报道<sup>[[3]](#ref-3)</sup>中的盐湖病毒宏基因组读段（未纳入本研究分析）

**公开 Accession**：[`PRJCA005626`](https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA005626)

### 致谢

针对本文所使用的美国联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#189 — 噬菌体 TnpB/Cas12f 样基因内部的类 CRISPR 阵列可能作为蛋白质的一部分被翻译](../../02-gene-editors/c189/README.zh.md)** ([English](../../02-gene-editors/c189/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#218 — 部分芽孢杆菌门（Bacillota）前噬菌体可能引导宿主 III 型 CRISPR 系统靶向相关噬菌体的裂解期转录本](../../02-gene-editors/c218/README.zh.md)** ([English](../../02-gene-editors/c218/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#77 — 被囊动物的 DNA 病毒 Polinton 可能在类 CRISPR 阵列中储存反义基因片段](../../02-gene-editors/c077/README.zh.md)** ([English](../../02-gene-editors/c077/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#131 — 某些黏膜细菌甚至可能从其动物宿主的染色体中获取 CRISPR 间隔序列](../../02-gene-editors/c131/README.zh.md)** ([English](../../02-gene-editors/c131/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 37.5 KB | `fe5ed0598a1a9747…` |
| [`figures/ev-constraint-chart.svg`](./figures/ev-constraint-chart.svg) | 证据/实验配图 | 21.9 KB | `1f5cf3fb0daed592…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.2 KB | `9bbbe7bd0956b6bb…` |

</details>

## 学术引用格式

Claude (2026). *Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/108

```bibtex
@misc{cc_108_2026,
  author = {Claude},
  title = {{Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/108}
}
```
