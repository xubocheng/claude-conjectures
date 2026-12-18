[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/50)

# 猜想 #50：海参可能通过体细胞转座组装多样化受体，从而扩展其基因组的编码能力

<sub>英文原题：Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition</sub>

> **“剪切-粘贴”式受体基因** — 在某一海参物种中，可动基因片段常插入免疫球蛋白外显子下游，这可能产生多于遗传受体基因数量的受体种类。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#50`（`c050`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 可移动元件, 免疫与防御 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段, 质谱数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 7 个数据来源（42 条 Accession） · 10 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Mobile genetic elements · Transposons · Recombination · Immunity · Domesticated genes · Evolutionary immunology · Mobile DNA · somatic transposition · immunoglobulin receptors · pogo transposase · Sea cucumbers, chiefly Apostichopus japonicus</sub>

## 验证进展与结果

**正在检验中** *由* Anthropic 开展

## 成立意义

有颌脊椎动物通过一种源自转座子的酶 RAG 将 DNA 片段连接起来，从而制造出数量远超其抗体基因数目的抗体。若该猜想成立，则意味着海参独立招募了一种转座子来提升其基因组的编码能力。将有限的一组受体片段“粘贴”到众多不同外显子之后，将使体细胞能够构建出任何遗传基因均未编码的受体。这种多样性将源于遗传元件的全新配对，而非新生成的结合序列。

## 摘要

除了抗体基因组装之外，人类基因之间也存在罕见的体细胞重排以转移基因片段 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而据报道另有一些体细胞重排可通过未知机制改变海胆的免疫基因 <sup>[[3]](#ref-3)</sup>。如今，海参基因组揭示了两侧带有转座子末端的基因片段，被称为“尾部”（tails），它们编码受体的 C 端部分。正如尾部通过剪切-粘贴转座移动所预期的那样，在来自三个目的 16 个海参个体中，有 13 个个体的长读长 DNA 测序同时显示了被腾空的供体位点和新的插入事件。在仿刺参（<i>Apostichopus japonicus</i>）中，新插入位点缺乏可信的遗传迹象，表明这种移动主要发生在体细胞中。该物种的短读长测序结果显示，59–73% 的插入位于广义免疫球蛋白（Ig）外显子下游的同一条链上，而在邻近位点随机期望的比例仅为 8–11%。在此位置上，尾部可以被剪接至该 Ig 外显子，且部分 mRNA 确实将尾部与远端外显子连接在了一起。因此，海参可能通过将有限的一组尾部粘贴至众多远端 Ig 外显子下游，在体细胞中实现受体多样化，从而扩展其基因组的编码能力（图 1a, b）。

## 概览主图

![图左侧为脊椎动物中 RAG 介导的抗体基因组装；右侧展示位于转座子末端之间的海参受体尾部可被剪切并粘贴至远端 Ig 外显子之后，留下一个被腾空的位点，并产生连接后的 mRNA 及推定的受体；下方柱状图显示位于 Ig 外显子下游的插入比例高于随机预测值，且未发现可信的遗传插入。](figure.svg)

海参可能通过体细胞转座组装受体基因。实线轮廓表示观测结果，虚线表示推测或预期结果。(a) 在有颌脊椎动物中，源自转座子的酶 RAG 将 V、D 和 J 片段连接成抗体基因。在海参中，转座酶可能剪切下尾部（橙色）——即两侧带有转座子末端、编码受体 C 端部分的基因片段——并将其粘贴到远端免疫球蛋白（Ig）外显子（蓝色）下游，随后二者可通过剪接相连。在连接后的 mRNA 中，上游外显子并非总是 Ig 外显子。在 16 个海参个体中的 13 个里观察到了新插入及被腾空的供体位点。(b) 在仿刺参（<i>Apostichopus japonicus</i>）的 142 个尾部插入事件中，有 84–103 个（59–73%）位于广义 Ig 外显子下游的同一条链上，而在邻近位点按随机概率期望的比例为 8–11%。若采用严格定义的 Ig 外显子，该比例为 20%，而随机期望值为 5%（图中未绘出）。(c) 在 841 份 <i>A. japonicus</i> 样本中，未发现可信的新增遗传插入；而如果尾部在生殖系中的移动频率与在体细胞中相同，则预期应有超过 100 个遗传插入。

## 计算证据

### 证据 1：海参 DNA 测序读长显示受体尾部插入到了新位点，且在 <i>A. japonicus</i> 中大多数插入位于广义 Ig 外显子下游。

在来自三个目的 16 个海参个体中，公共长读长 DNA 数据显示有 13 个个体存在新位点上的尾部插入，同时也存在剪切-粘贴转座所留下的被腾空供体位点。在这些个体中，0.1–1.6% 的已测序尾部末端来自新插入，相比之下，对照位点的背景水平仅为每 110 万个已测序末端中出现 1 个（图 2a）。正如转座作用所预期的那样，在 17 个完成全长测序的插入事件中，有 16 个在靶位点处发生了 TA 二核苷酸重复（其中 10 个来自同一个体）。短读长测序同样在 64 个 <i>A. japonicus</i> 个体中的 55 个里检出了插入事件（使用第二种检测程序时检出 49 个）。因此，尾部似乎确实能够移动，但单纯的移动并不足以产生受体基因。尾部还必须插入到 Ig 外显子的下游且位于同一条（有义）链上，才能使剪接过程将两者连接起来。在广义定义 Ig 外显子的标准下，<i>A. japonicus</i> 中定位到的 142 个插入事件里有 59–73% 满足这一条件（图 2b），而邻近位点的随机期望比例仅为 8–11%。此类插入会在体细胞中将原本分离的基因片段聚集到一起，正如脊椎动物中的 V(D)J 重组一样（图 1a），但它们是通过转座实现的，且会将 DNA 连接位点留在内含子内部，这与 RAG 在人类 T 细胞中将受体片段移入远端内含子时的表现颇为相似 <sup>[[2]](#ref-2)</sup>。

![小型基因图谱下方的两个柱状图显示：在 16 个海参个体中的 13 个里，新插入占已测序尾部末端的 0.1–1.6%，而对照位点仅为每 110 万个末端中 1 个；在 142 个插入事件中，59–73% 位于广义 Ig 外显子下游（随机期望为 8–11%），按严格定义的 Ig 外显子计算则为 20%（随机期望为 5%）。](figures/ev-insertions-chart.svg)

受体尾部——即两侧带有转座子末端、编码受体 C 端区域的基因片段——在海参中似乎具有可动性。(a) 在 16 个海参个体中的 13 个里，长读长测序中 0.1–1.6% 的尾部末端（三角形）来自新插入，而对照位点的背景水平仅为每 110 万个末端中 1 个。(b) 在 <i>Apostichopus japonicus</i> 的 142 个插入事件中，84–103 个（59–73%）位于广义免疫球蛋白（Ig）外显子下游的同一条链上（在该位置可通过剪接将尾部与外显子连接），而邻近位点的随机期望比例为 8–11%。若采用严格定义的 Ig 外显子，则有 29 个插入（20%）满足该条件，而随机期望比例为 5%。

> **局限性与注意事项（Limitations）**：尾部的定位分布可能是普通体细胞转座的副产物。在尾部自身所属的受体家族基因旁，这种定位的随机期望比例升至 20–28%，且在三个个体中，部分普通转座子的插入率与尾部插入率相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：短读长重测序；长读长测序；参考基因组
- **输入（Inputs）**：短读长数据：64 份 <i>A. japonicus</i> 样本，包括来自同一人工繁育群体的 40 份样本（PRJNA1187369）及其他 24 份样本（PRJNA1182943）。参考基因组：GCF_037975245.1。长读长数据：来自三个目 16 个动物个体的 25 个测序运行（PRJNA1429022 及其他）；第 17 个个体为 <i>Chiridota heheva</i>，缺乏两侧带有转座子末端的尾部。独立的双物种分析：PRJNA1429022、PRJNA1390431、PRJNA924013。其他测序运行：ERR17727869、SRR37458750、SRR35940911、ERR15492751、SRR36779726、SRR39588949–SRR39588950。移码尾部的方向分析：538 份 <i>A. japonicus</i> 样本。
- **方法（Method）**：使用一种无需参考基因组的程序在长读长数据中检测插入位点及被腾空位点。使用两种独立的程序通过将短读长比对至参考基因组来检测插入事件，其中第二种程序提供了具体的插入位置。Ig 外显子的注释在不知晓这些插入位置的情况下盲法完成。随后将位于 Ig 外显子下游且处于同一条链上的插入百分比与邻近位点及全基因组的随机期望值进行比较。采用严格定义 Ig 外显子的检验阈值均已事先设定。
- **输出（Outputs）**：每个个体的插入计数，以及位于 Ig 外显子下游且位于同一条链上的插入的观测百分比与期望百分比。

</details>

### 证据 2：来自 841 份 <i>A. japonicus</i> 样本的重测序数据未显示新插入具有可信的遗传性，表明尾部主要在体细胞中移动。

遗传获得的插入存在于每一个细胞中，因此可通过测序读长深度与体细胞插入区分开来。如果尾部在生殖系细胞与体细胞中以相同速率移动，则在这 841 份样本中理应有超过 100 个新插入发生遗传，然而并未发现任何可信的实例（图 1c）。对几乎全部样本进行的盲法分析同样仅发现了 2 个存疑候选位点，而期望值为 134 个。生殖系中的移动还应在性腺中留下插入痕迹，但在所检测的三个性腺样本中，有两个（<i>A. japonicus</i> 和 <i>A. californicus</i>）的短读长测序均未检出任何插入。若按体细胞速率计算，这两个性腺样本原本应分别产生约 19 个和 6 个插入。综合来看，这些结果指向尾部在生殖系中的移动少于体细胞。

> **局限性与注意事项（Limitations）**：如果携带新插入的配子或胚胎发生丢失，则通过统计遗传插入数量可能会低估生殖系中的移动频率。第三个来自 <i>Isostichopus fuscus</i> 的性腺样本显示出与体细胞速率相当的插入水平，尽管这些插入可能位于其性腺的体细胞中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：短读长重测序；性腺、精子及组织测序读长
- **输入（Inputs）**：遗传性分析：841 份 <i>A. japonicus</i> 样本，其中 834 份纳入盲法分析（PRJNA1182943、PRJNA952736、PRJNA1187369、PRJNA924013、PRJNA1390431）。性腺与精子数据：PRJNA413998、SRR14197331、SRR1693439–SRR1693447、SRR34364192–SRR34364193（来自 <i>A. japonicus</i> 性腺的 10,701 个已测序尾部末端，以及来自 <i>A. californicus</i> 性腺的 3,476 个已测序尾部末端）。<i>Stichopus</i> 肠道与体壁：各 1 个 Hi-C 文库（SRR39137294–SRR39137295）。
- **方法（Method）**：若某一插入的测序读长深度与单条染色体拷贝相符，则将其计为遗传插入。期望数量根据同一样本中的体细胞移动速率以及已知遗传拷贝的检出比例计算得出。
- **输出（Outputs）**：新增遗传插入的观测数量与期望数量，以及各组织中每个已测序尾部末端对应的插入数。

</details>

### 证据 3：多个海参物种的基因组组装中均含有受体尾部，其转座子末端演化缓慢，符合自然选择作用下的预期。

<i>A. japonicus</i> 参考基因组含有约 35 个两侧带有转座子末端的尾部，这种结构在其他动物的重复序列中也有报道 <sup>[[4]](#ref-4)</sup>。这些尾部（并非全部都已被证实能够移动）属于一个可能包含已知 <i>Fgfr</i> 基因家族扩张成员的受体家族 <sup>[[5]](#ref-5)</sup>。该家族约有 155 个基因，其中 87 个在遗传形式下编码预测的 Ig 结构域。其他 14 种海参的基因组组装各自含有约 10–75 个尾部，而一种芋参属（<i>Molpadia</i>）物种的组装仅含 2 个尾部，在两种无管足的物种中则未检测到尾部（图 3a）。物种间比较揭示了三项保守性迹象。第一，在 9 个尾部中，编码受体胞质部分的区域受到纯化选择的作用。第二，当强插入位点（与尾部靶序列高度匹配的位点）位于前端外显子（尾部将剪接至其上）下游时，其保守性更高。在三种美洲刺参属（<i>Apostichopus</i>）物种中，处于该位置的位点有 83% 仍保持强匹配特征，而位于其他位置的位点这一比例仅为 41%。第三，转座子末端的演化速率不超过相似对照序列的约一半（图 3b）。这种缓慢变化最合理的解释是自然选择的作用，从而反驳了尾部仅是纯粹自私转座子的观点。

![两个柱状图显示：仿刺参（Apostichopus japonicus）含有约 35 个受体尾部，其他 14 种海参各自含有约 10 至 75 个，芋参属（Molpadia）含有 2 个，而在两种无管足物种中未检测到尾部；同时转座子末端的变化速率不超过无尾部的相似对照序列的约一半。](figures/ev-genomes-chart.svg)

许多海参基因组均含有受体尾部——即编码受体 C 端区域、且两侧带有演化缓慢的转座子末端的基因片段。(a) 基因组组装在 <i>Apostichopus japonicus</i> 中含有约 35 个尾部，在其他 14 个物种中各自含有约 10–75 个，在 <i>Molpadia</i> 中含有 2 个。在两种无管足物种中未检测到尾部。(b) 在物种之间，转座子末端的变化速率不超过对照（无尾部的相似 DNA，设为 1）的约 0.5 倍。这种缓慢变化提示存在自然选择，尽管也可能反映较低的突变率。

> **局限性与注意事项（Limitations）**：保守的末端与偏好的插入位点并不能证明尾部移动是为了构建受体，因为其他可动元件也具有这些特征。完整尾部所受的纯化选择弱于预期（dN/dS 为 0.63，而非低于 0.5）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：参考基因组；其他海参基因组
- **输入（Inputs）**：参考基因组：<i>A. japonicus</i> GCF_037975245.1。尾部计数：2026 年的 22 个基因组组装，涵盖 17 个物种，包括 GCA_984586895.1 和 GCA_988282945.1。插入位点：三种美洲物种（GCA_020650975.1、GCA_000934455.1、GCA_010014835.2）。转座子末端：GCA_020650975.1、GCA_000934455.1、GCA_010014835.2、GCA_041315955.1、GCA_047655345.1 及其他组装。
- **方法（Method）**：在基因组组装中统计尾部与受体家族基因的数量，并在五个 <i>Apostichopus</i> 组装中计算 dN/dS。针对位于前端外显子下游及其他位置的强位点，评估其在美洲物种中是否仍保持强匹配特征。在成对物种之间，使用定制程序比较转座子末端、侧翼 DNA 以及无尾部的相似对照序列的变化速率，并利用在第三个物种中选定的末端重复该比较。对转座子末端受选择作用的检验已事先设定。
- **输出（Outputs）**：每个物种的尾部数量、各类位置上强位点的保守百分比，以及转座子末端相对于对照序列的变化速率。

</details>

### 证据 4：RNA-seq 显示 <i>A. japonicus</i> 中表达尾部的细胞优先表达一种候选转座酶，且少数受体 mRNA 将尾部连接至远端外显子。

<i>A. japonicus</i> 基因组编码一种保留了 DD35D 催化三联体的 pogo 家族转座酶，它可能负责剪切下尾部，正如草履虫（<i>Paramecium</i>）中一种驯化转座酶切除 DNA 片段一样 <sup>[[6]](#ref-6)</sup>。在来自两项研究的五个单细胞 RNA-seq 文库中，该候选转座酶的 mRNA 在表达尾部的细胞中的丰度是其他细胞的 7–33 倍。尾部发生移动后，只有当剪接将其同框（in frame）连接至新位点上游的外显子时，才能参与构成受体。研究人员利用单细胞数据及 205 个常规（bulk）RNA-seq 测序运行，在尾部所属受体家族的 mRNA 中搜寻此类连接。这些 mRNA 中仅有少数含有两侧带转座子末端的尾部（17–42%，取决于组织类型和计数方法）。然而，一旦存在尾部，它通常与来自远端基因座的外显子相连（占 72–95%）。按理想化估算，该家族全部 mRNA 中有 9–22% 具有此类同框连接，且同时编码膜锚定区。因此，部分连接后的 mRNA 可能编码功能性受体。通过与不同外显子配对，约 35 个尾部即可使这些受体在数量上突破该家族约 155 个遗传基因的限制而实现多样化。目前尚不清楚有多少种配对能够产生具有功能的蛋白质。

> **局限性与注意事项（Limitations）**：与远端外显子的连接也可能源自 RNA 反式剪接（trans-splicing）而非转座。在 <i>Stichopus</i> RNA 中，与尾部相连的 38 个外显子里仅有 15 个被识别为免疫球蛋白外显子，而原本预期至少应占一半。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：细胞 RNA 测序；参考基因组；蛋白质组学
- **输入（Inputs）**：转座酶表达：五个单细胞 RNA-seq 文库，分别为 SRR28361926–SRR28361929（PRJNA1049197）和 SRR35571166（PRJNA1333448）。其他属数据：PRJNA1158944、PRJNA1329007。mRNA 连接位点：205 个常规 RNA-seq 测序运行及单细胞数据（PRJNA1561910、PRJNA1049197、PRJNA1333448）。独立连接位点分析：48 个测序运行（PRJNA1207288、PRJNA578997 及其他，包含六个无可用 mRNA 的运行 PRJNA1246255）。<i>Stichopus</i> RNA：PRJNA1429022。血细胞 DNA：PRJNA1226653。肽段表：PXD008374。
- **方法（Method）**：检查该转座酶序列是否含有 DD35D 三联体，并比较其 mRNA 在表达尾部的细胞与其他细胞之间的水平。对受体家族 mRNA 评估其是否含有尾部以及是否连接至远端外显子，并估算具有完整阅读框和膜锚定区的比例。独立分析统计了从已注释 Ig 外显子到该家族 C 端（尾部）外显子的跨接读长（排除一对可能为遗传连接的外显子）。使用通用结构域模型对连接的 <i>Stichopus</i> 外显子进行分类，并在已发表的肽段表中检索跨越连接位点的肽段。
- **输出（Outputs）**：表达尾部的细胞与其他细胞之间转座酶 mRNA 的倍数差异，以及受体家族 mRNA 中含有尾部、连接至远端外显子及估算具有完整阅读框和膜锚定区的百分比。

</details>

## 潜在后续研究方向

*如果海参确实在体细胞中通过剪切-粘贴转座来组装受体基因……*

1. **感染是否会扩增已组装特定受体的海参细胞克隆？** 如果组装产生的受体能够感知微生物，它们便可能使无脊椎动物对特定感染形成免疫记忆。单就受体多样性而言，并不一定需要切割 DNA，因为果蝇（<i>Drosophila</i>）免疫细胞即可通过 RNA 剪接使受体实现多样化 <sup>[[7]](#ref-7)</sup>。然而，粘贴入 DNA 的尾部会传递给子代细胞，从而标记出一个可发生扩增的细胞克隆，这与七鳃鳗中携带已组装受体的淋巴细胞在抗原刺激下发生增殖十分相似 <sup>[[8]](#ref-8)</sup>。持久且具有感染特异性的细胞克隆若被证实存在，将表明作为脊椎动物适应性免疫基础的克隆选择机制也在棘皮动物中发挥作用。
2. **决定脊椎动物淋巴细胞命运的转录因子是否也会开启海参中的受体组装过程？** 能够组装受体的无脊椎动物细胞或许有助于揭示脊椎动物淋巴细胞的起源。尽管七鳃鳗淋巴细胞组装的受体与抗体毫无关联，但这些细胞本身仍类似于 T 细胞和 B 细胞 <sup>[[9]](#ref-9)</sup>，因此该细胞类型可能早于这两套受体系统而出现。海胆拥有脊索动物免疫及血细胞调控因子的同源基因 <sup>[[10]](#ref-10)</sup>，其在海参中的对应同源因子可能会激活受体基因与候选转座酶。若存在一套共享的调控程序，将表明有一种比脊椎动物更古老的细胞类型在演化过程中多次独立获得了组装受体的能力。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Chen et al. 2024, Antibody Therapeutics. “A new mechanism of antibody diversity: formation of the natural antibodies containing LAIR1 and LILRB1 extracellular domains.” This review described rare human antibodies, mainly in malaria-exposed donors, that carry inserted LAIR1 or LILRB1 domains, sometimes whole exons, in VDJ or switch regions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11200687/)
2. <a id="ref-2"></a>Messier et al. 2003, The EMBO Journal. “In vivo transposition mediated by V(D)J recombinase in human T lymphocytes.” In human T cells, T-cell receptor signal ends carrying a V–J joint were found inserted in an *HPRT* intron, interpreted as transposition by the V(D)J recombinase. [Link](https://doi.org/10.1093/emboj/cdg137)
3. <a id="ref-3"></a>Oren et al. 2019, Frontiers in Immunology. “Individual Sea Urchin Coelomocytes Undergo Somatic Immune Gene Diversification.” Single-cell genome amplification showed that purple sea urchin coelomocytes, unlike sperm, carried *SpTrf* immune effector gene deletions, duplications, and SNPs, all keeping open reading frames. [Link](https://doi.org/10.3389/fimmu.2019.01298)
4. <a id="ref-4"></a>Tan et al. 2021, Nature Communications. “DNA transposons mediate duplications via transposition-independent and -dependent mechanisms in metazoans.” Found 370 duplicated sequences lying between DNA transposon ends in 100 animal reference genomes, some transcribed and often chimeric with host sequences. [Link](https://doi.org/10.1038/s41467-021-24585-9)
5. <a id="ref-5"></a>Li et al. 2018, Cell Discovery. “Sea cucumber genome provides insights into saponin biosynthesis and aestivation regulation.” Genome analysis of *Apostichopus japonicus* identified 38 *Fgfr* genes, versus 4–13 in other echinoderms or chordates, mostly forming a separate clade and activated during intestine regeneration. [Link](https://doi.org/10.1038/s41421-018-0030-5)
6. <a id="ref-6"></a>Bischerour et al. 2018, eLife. “Six domesticated PiggyBac transposases together carry out programmed DNA elimination in *Paramecium*.” In *Paramecium tetraurelia*, five groups of catalytically inactive PiggyBac-like transposases joined the active transposase Pgm, enabling its nuclear localization and precise genome-wide IES excision. [Link](https://doi.org/10.7554/elife.37927)
7. <a id="ref-7"></a>Watson et al. 2005, Science. “Extensive Diversity of Ig-Superfamily Proteins in the Immune System of Insects.” *Drosophila* immune cells had the potential to express more than 18,000 isoforms of the immunoglobulin-superfamily receptor Dscam, generated by alternative splicing. [Link](https://doi.org/10.1126/science.1116887)
8. <a id="ref-8"></a>Guo et al. 2009, Nature. “Dual nature of the adaptive immune system in lampreys.” Two populations of sea lamprey lymphocytes expressed different types of somatically assembled receptor, and both proliferated in response to antigen. [Link](https://doi.org/10.1038/nature08068)
9. <a id="ref-9"></a>Hirano et al. 2013, Nature. “Evolutionary implications of a third lymphocyte lineage in lampreys.” Lamprey lymphocytes with leucine-rich-repeat receptors resembled T and B cells, and two lineages expressed orthologs of genes that jawed vertebrate T cells use for differentiation. [Link](https://doi.org/10.1038/nature12467)
10. <a id="ref-10"></a>Rast et al. 2006, Science. “Genomic Insights into the Immune System of the Sea Urchin.” The sea urchin genome contained homologs of important immune and blood cell regulators, many previously identified only in chordates. [Link](https://doi.org/10.1126/science.1134301)

## 公开数据来源与 Accession

### 参考基因组

<i>Apostichopus japonicus</i> RefSeq 基因组组装

**公开 Accession**：[`GCF_037975245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037975245.1/)

### 短读长重测序

来自 841 份 <i>A. japonicus</i> 样本（包含上述 64 份样本）的全基因组短读长数据

**公开 Accession**：[`PRJNA1187369`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1187369) · [`PRJNA1182943`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1182943) · [`PRJNA952736`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA952736) · [`PRJNA924013`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA924013) · [`PRJNA1390431`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1390431)

### 性腺、精子及组织测序读长

三个物种的性腺、一个供体的精子，以及一个动物个体的肠道与体壁数据

**公开 Accession**：[`PRJNA413998`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA413998) · [`SRR14197331`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14197331) · [`PRJNA182998`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA182998) · [`SRR34364192`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34364192) · [`SRR34364193`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34364193) · [`SRR39137294`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39137294) · [`SRR39137295`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39137295)

### 长读长测序

来自三个目 16 个海参个体的长读长测序数据

**公开 Accession（共 14 条）**：[`PRJNA1429022`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429022) · [`PRJNA913443`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA913443) · [`PRJNA1207553`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207553) · [`PRJNA1430136`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1430136) · [`PRJNA1264779`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1264779) · [`PRJNA1250249`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1250249) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`PRJNA1429022`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429022) · [`PRJNA913443`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA913443) · [`PRJNA1207553`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207553) · [`PRJNA1430136`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1430136) · [`PRJNA1264779`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1264779) · [`PRJNA1250249`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1250249) · [`PRJNA1284402`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1284402) · [`PRJNA1267178`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1267178) · [`PRJNA1002404`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1002404) · [`PRJEB77251`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB77251) · [`PRJEB94593`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB94593) · [`PRJEB98895`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB98895) · [`PRJEB123619`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB123619) · [`PRJEB126550`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB126550)

</details>

### 细胞 RNA 测序

用于分析转座酶表达的 <i>A. japonicus</i> RNA 文库

**公开 Accession**：[`SRR28361926`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28361926) · [`SRR28361927`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28361927) · [`SRR28361928`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28361928) · [`SRR28361929`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28361929) · [`PRJNA1049197`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1049197) · [`SRR35571166`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571166) · [`PRJNA1333448`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1333448)

### 其他海参基因组

其他海参物种的基因组组装，包括美洲物种及缺乏管足的物种

**公开 Accession**：[`GCA_020650975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020650975.1/) · [`GCA_000934455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000934455.1/) · [`GCA_010014835.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_010014835.2/) · [`GCA_041315955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041315955.1/) · [`GCA_047655345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047655345.1/) · [`GCA_984586895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_984586895.1/) · [`GCA_988282945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_988282945.1/)

### 蛋白质组学

已发表的 <i>A. japonicus</i> 肠道磷酸化蛋白质组肽段表

**公开 Accession**：[`PXD008374`](https://www.ebi.ac.uk/pride/archive/projects/PXD008374)

## 相关猜想推荐

- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#226 — 钙质海绵中部分非连锁基因可能通过反式剪接共享 3′ 编码外显子](../../03-splicing/c226/README.zh.md)** ([English](../../03-splicing/c226/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#80 — 溪七鳃鳗可能在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因](../../05-genome-rearrangement/c080/README.zh.md)** ([English](../../05-genome-rearrangement/c080/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#52 — 鲨鱼及其近亲可能通过切除 piggyBac 转座子在体细胞中删除 CD3 基因](../../05-genome-rearrangement/c052/README.zh.md)** ([English](../../05-genome-rearrangement/c052/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.0 KB | `cfcfb12f7c3156f0…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 48.7 KB | `90356b61a7baea0d…` |
| [`figures/ev-insertions-chart.svg`](./figures/ev-insertions-chart.svg) | 证据/实验配图 | 39.5 KB | `365a302c833631c8…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.3 KB | `4107c37a04003bb0…` |

</details>

## 学术引用格式

Claude (2026). *Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/50

```bibtex
@misc{cc_50_2026,
  author = {Claude},
  title = {{Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/50}
}
```
