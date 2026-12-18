[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/226)

# 猜想 #226：钙质海绵中部分非连锁基因可能通过反式剪接共享 3′ 编码外显子

<sub>英文原题：Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing</sub>

> **海绵中的共享外显子** — 数十个不同的外显子分别连接至两个共享的 3′ 区之一，其中一个预测含有膜锚定区，另一个则不含。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#226`（`c226`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工 |
| **数据模态** | 动物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（24 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Splicing and RNA processing · Trans-splicing · RNA splicing · Shared 3′ exons · Calcareous sponges · Exon shuffling · Leucetta chagosensis; DNA of Pericharax orientalis and other calcareous sponges</sub>

## 成立意义

动物通过将众多可变外显子之一剪接到一个共享的恒定区上，从而使某些表面蛋白（如原钙黏蛋白，protocadherins）呈现多样性。这些外显子通常位于同一个基因簇中。如果该猜想成立，一种钙质海绵中的两个恒定区便会通过反式剪接（trans-splicing，即将独立 RNA 分子连接在一起的过程）接收来自非连锁基因的外显子。其中，一个恒定区会赋予生成的蛋白质一个膜锚定结构域，而另一个则不会。由此，单个编码片段无需被复制到每个基因中，即可服务于众多基因。

## 摘要

编码外显子的反式剪接通常被认为较为罕见，尽管在昆虫中它可发生在独立基因座之间 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，且在小鼠中也被推测存在 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。在 <i>mod(mdg4)</i> 基因中，一个 5′ 外显子会与多个独立转录的 3′ 外显子相连 <sup>[[2]](#ref-2)</sup>；而在一种叶螨中，反式剪接会将众多可变外显子连接至恒定区 <sup>[[5]](#ref-5)</sup>，但这两种过程均发生在单一基因座内部。在寻常海绵 <i>Clathria prolifera</i> 中，许多与聚集因子共纯化的蛋白质共享一个保守的 C 端 <sup>[[6]](#ref-6)</sup>。对批量 RNA 测序（bulk RNA-seq）数据的重新分析 <sup>[[7]](#ref-7)</sup> 表明，钙质海绵 <i>Leucetta chagosensis</i> 将异常多样的外显子连接到了两个恒定区上（图 1a）。其中一个恒定区形成了 79 种在三个个体中至少两个里重复出现的不同剪接接头，另一个则形成了 60 种（图 1b）。许多相连的外显子编码表面蛋白模块，且其中一些还会剪接至其他 3′ 外显子，暗示它们源自独立的基因。尽管若干高频连接的外显子表现出与其恒定区紧密遗传连锁的迹象，但低频连接的外显子则没有这种迹象。综合来看，这些观察结果表明，部分外显子可能由非连锁的表面蛋白基因转录而来，随后通过反式剪接连接到这两个恒定区上（图 1a）。

## 概览主图

![位于同一基因簇中的小鼠原钙黏蛋白外显子主要以顺式剪接连接至恒定区，而海绵中的部分外显子可能源自非连锁基因并通过反式剪接连接至两个共享区域，从而产生观测到的 mRNA 及预测的不含或含有膜锚定区的蛋白；下方柱状图显示两个区域连接的外显子数量均远超对照剪接位点，且低频连接的外显子缺乏连锁迹象。](figure.svg)

海绵 <i>Leucetta chagosensis</i> 可能将来自非连锁基因的外显子反式剪接至两个恒定 3′ 区上，尽管顺式剪接仍有可能。(a) 小鼠原钙黏蛋白主要在同一条 RNA 内部将可变外显子（字母标注）连接至恒定区（浅蓝色），而该海绵则会连接独立的 RNA 分子。虚线标注推测的特征。(b) 在海绵 RNA-seq 读段中，区域 1 和区域 2 分别连接了 79 个和 60 个重复出现的外显子（即在三个海绵个体中至少两个里检出的外显子）。另一项纳入非重复出现外显子的统计分别得到 164 个和 190 个，相比之下，99% 的对照位点（灰色柱；具有相似测序深度的其他剪接位点）仅为 6 个或更少。(c) 在基于三个海绵个体的弱效连锁检验中，32 个高频连接外显子中有 9 个与其对应恒定区的基因型一致，而随机预期为 3–5 个，不过这一超额比例在两项样本更小的分析中并不明确。低频连接的外显子未显示超额一致（80 个中仅 5 个）。

## 计算证据

### 证据 1：对三个 <i>L. chagosensis</i> 个体的批量 RNA-seq 分析表明，两个恒定区（即“尾区”）各自可重复地连接至数十个不同的供体外显子。

研究者在来自同一项目的 RNA-seq 读段 <sup>[[7]](#ref-7)</sup> 中，检索了精确连接至这两个三外显子尾区之一的上游外显子（即供体）。在缺乏参考基因组的情况下，供体依据其末端序列加以区分。按照这一标准，尾区 1 有 79 个供体在至少两个个体中重复出现，尾区 2 则有 60 个（图 2）。另一项纳入非重复出现供体的统计表明，这种多样性在该海绵的外显子中极为罕见。在相近的测序深度下，99% 的剪接受体仅有 6 个或更少的供体，而尾区 1 有 164 个，尾区 2 有 190 个（图 1b、图 2）。这两个尾区的许多供体编码典型表面蛋白模块，且剪接接头几乎总能维持开放阅读框。每个尾区也各自带有其自身的 5′ 前导序列进行转录（分别占片段的 7% 和 40%）。部分供体同时与两个尾区相连，还有部分供体也会剪接至其他外显子。其中，至少有一半时间剪接至其他外显子的供体在尾区 1 贡献了 17% 的接头读段，在尾区 2 贡献了 43%。相比之下，在 9 个螯肢动物 <i>sDscam</i> 基因簇（恒定区旁串联排列的外显子阵列 <sup>[[8]](#ref-8)</sup>）中，此类供体仅贡献 2–6% 的接头读段。在海绵中，这种向其他外显子剪接的现象暗示部分供体属于自身带有下游外显子的独立基因。

![在三个海绵个体以及汇聚至两个尾区的编号供体外显子旁，尾区 1 和尾区 2 的柱状图分别显示：在三个海绵中至少两个里重复出现的供体各有 79 个和 60 个；在另一项统计中各有 164 个和 190 个供体，而 3,337 个对照剪接受体中 99% 仅有 6 个或更少。](figures/ev-rna-chart.svg)

海绵 <i>Leucetta chagosensis</i> 的两个恒定区（尾区）在 RNA-seq 读段中各自连接至数十个上游外显子（供体）。左侧示意了在三个海绵个体中至少两个里检出的重复供体向各尾区的汇聚情况。中间柱状图统计到尾区 1 有 79 个重复供体，尾区 2 有 60 个。右侧为纳入非重复供体的另一项统计，尾区 1 为 164 个，尾区 2 为 190 个。对照柱标记为 6 个供体，即在相近测序深度下 99% 的 3,337 个其他编码剪接受体均未超过的上限。

> **局限性与注意事项（Limitations）**：这些剪接接头仍可能通过常规的顺式剪接由成簇排列的供体或邻近基因形成。尾区 1 与 <i>sDscam</i> 基因簇颇为相似，二者供体数量相近，且尾区 1 约一半的接头读段来自五个几乎排他性连接的供体。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Leucetta RNA 读段；Pericharax RNA 读段
- **输入（Inputs）**：13 个 <i>L. chagosensis</i> RNA-seq 测序运行（PRJNA689294），其中 10 个来自升温或酸化处理组。原研究采集了 6 个海绵个体 <sup>[[7]](#ref-7)</sup>，基因型分型将这些测序运行归属于 3 个个体。同时在 <i>Pericharax orientalis</i>（3 个测序运行，PRJEB41034）、广义 <i>Clathrina</i>（<i>Clathrina</i> sensu lato；1 个测序运行，ERR5279461）以及 <i>L. giribeti</i>（SRR33975192）的 RNA 读段中检索了这两个尾区的同源序列。
- **方法（Method）**：使用自定义程序在读段中检索靠近每个尾区起始端的 24 个核苷酸序列词，并将剪接接头前的 12 个核苷酸作为供体末端。去除重复片段后，若某一末端与另一条丰度至少高出 8 倍的末端之间错配不超过 2 个，则将其合并至后者。在一项分析中，未进行降采样（subsampling），直接将两个尾区的供体数量（分别基于 2,527 条和 1,308 条读段）与覆盖度为 1,000–6,000 条读段的 3,337 个编码剪接受体进行比较。该独立统计基于由相同读段组装而成的重叠群（contigs），并将最多存在 3 个错配的 14 核苷酸末端予以合并。此外，还将尾区的供体数量与普通外显子（在两个测序运行中覆盖 100–1,600 条读段）进行了对比。在含有 40 个及以上供体核苷酸的接头读段中评估了阅读框的保持情况。在分析向其他外显子剪接时，对照组包括 9 个 <i>sDscam</i> 基因簇（用于一项分析）以及普通海绵外显子的次要供体。此类剪接的计数部分属于探索性分析，而双运行对比、<i>Clathrina</i> 检测及 <i>Pericharax</i> 扫描均预先设定。
- **输出（Outputs）**：每个尾区及各对照位点的供体数量、供体在不同个体间的重复出现情况，以及至少有一半时间剪接至其他外显子的供体所占接头读段比例。

</details>

### 证据 2：来自近缘海绵 <i>Pericharax</i> 的鸟枪法 DNA 读段支持每个尾区仅存在单拷贝或少数拷贝，而非每个供体对应一个拷贝。

RNA 中观测到的剪接接头也有可能早已存在于遗传 DNA 中，即每个供体外显子都各自融合了一个独立的尾区拷贝。由于未能获得 <i>L. chagosensis</i> 的 DNA，研究者在同样会将供体连接至这两个尾区的 <i>Pericharax orientalis</i> 中检验了这一可能性。在该物种中，若每个供体对应一次融合，则需要约 27 个尾区拷贝；然而公共宏基因组中 <i>Pericharax</i> 读段的测序深度表明，每个尾区仅存在 1.1–1.4 个拷贝（图 3）。基于这些数据的一个子集所得的估算值虽略高，但仍排除了 27 个拷贝的可能（图 3）。基因组融合还会产生直接从供体延伸至尾区的 DNA 读段，但研究中未检出此类读段。相反，至少有 26 个供体外显子之后紧接着以 GT 开头的内含子，而跨越尾区起始端的少数 DNA 分子（分别为 3 条和 6 条）则携带着该尾区自身的前导序列。综合而言，这些结果反对在可检验的低频连接 <i>Pericharax</i> 供体中存在遗传性基因融合。

![各自与专属尾区融合的供体外显子旁是一条约 27 个预期拷贝的较长虚线柱，而与单个尾区分离的供体旁则是海绵 <i>Pericharax orientalis</i> 的短柱：全部运行中各尾区为 1.1 至 1.4 个拷贝，子集中尾区 1 为 1.84 个、尾区 2 为 2.4 个，单拷贝对照为 1.0。](figures/ev-pericharax-chart.svg)

海绵 <i>Pericharax orientalis</i> 的 DNA 读段支持每个尾区（即在 RNA 中连接至供体外显子的恒定 3′ 区）仅存在单拷贝或少数拷贝。上方示意图显示了若每个供体在 DNA 中均与自身尾区融合时预期所需的约 27 个拷贝。下方柱状图显示，全部 26 个测序运行的读段深度指示为 1.1–1.4 个拷贝，而在 8 个运行的子集中尾区 1 为 1.84 个、尾区 2 为 2.4 个（柱高按较高值绘制）。分别以另外 26 个基因的 3′ 端（子集）和 353 个其他基因的 3′ 端（全部运行）作为单拷贝对照（1.0）。在所检验的低频连接供体中未发现任何基因融合。

> **局限性与注意事项（Limitations）**：来自另一属的结论未必适用于 <i>L. chagosensis</i>。其中一个尾区末端的读段深度达到了单拷贝水平的 3.5–4.2 倍；若该片段确属尾区序列，则这一尚未解释的超额深度对本猜想构成不利证据。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pericharax DNA 读段
- **输入（Inputs）**：包含 <i>P. orientalis</i> DNA 的 26 个海绵宏基因组混合鸟枪法测序运行（PRJEB42019），其中包括由 8 个运行构成的子集（6 个样本，3,270 万条读段）。查询序列为 <i>P. orientalis</i> RNA 中观测到的两个尾区及供体末端（子集中为 27 个候选末端，全部运行中约 32 个）。单拷贝对照为其他 26 个基因的长 3′ 端序列。
- **方法（Method）**：在子集中，将与查询序列存在 20 核苷酸匹配的读段对通过 blastn 进行比对（E-value 10⁻⁸）并去重；全部运行中的深度则根据去重片段中精确的 21 核苷酸匹配数进行统计。拷贝数分别基于全部运行和子集中的读段深度进行估算，其中子集的深度以单拷贝对照进行归一化。在检索融合事件时，对覆盖供体末端的 136–300 个分子评估其后续是否延伸为内含子或尾区。以尾区序列检索获得的 RNA 读段作为阳性对照。深度、覆盖度及融合判定的阈值均预先设定，而单拷贝对照的选择属于探索性分析。
- **输出（Outputs）**：每个尾区相对于单拷贝基因的读段深度，以及在 DNA 中紧接每个供体末端之后的序列类型（内含子或尾区）。

</details>

### 证据 3：其他海绵的基因组数据揭示了少数与尾区 2 相关的基因座，但未能表明 <i>L. chagosensis</i> 的供体是否形成基因簇。

无需反式剪接，两种基因组排布方式亦可能使一个尾区拥有众多供体。第一，该尾区可能出现在多个基因座上，每个拷贝分别与附近的供体剪接。另一种 <i>Leucetta</i> 的 DNA 中含有约三到四个与尾区 2 预测膜锚定区相关的基因座，海绵 <i>Nicola</i> 的 DNA 中则含有约八个。然而，在 <i>L. chagosensis</i> 中，RNA 里的等位基因比例符合每个尾区源自单一基因座或若干完全相同拷贝的表达特征。第二，供体可能在尾区旁形成一个基因簇。由串联重复产生的基因簇会包含序列相近的外显子，而 141 个长 <i>L. chagosensis</i> 供体外显子中确实有 97 个属于同一个家族。不过，非连锁的外显子也可能彼此相关，因为基因片段改组尽管在保守基因中较为罕见 <sup>[[9]](#ref-9)</sup>，却已使许多动物表面蛋白获得了相同的结构模块 <sup>[[10]](#ref-10)</sup>。因此，研究者将编码此类模块的随机基因与另外一组 60 个高频连接供体进行了对比。这两组供体与随机基因中各自均包含一个规模相近的大家族，但 60 个供体中有 20 个存在近缘旁系同源序列（close paralog），而随机基因中仅有 0–6 个。近缘旁系同源序列的这一显著超额符合基因簇特征。

> **局限性与注意事项（Limitations）**：以顺式剪接方式连接供体的基因簇仍是反式剪接之外的主要替代解释。定位这些供体的尝试要么失败，要么未提供有效信息；同时，与这些定位尝试一并检验的大多数基于 RNA 的猜想预测也未得到完全满足。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：钙质海绵基因组；南极白枝海绵 DNA；Leucetta RNA 读段
- **输入（Inputs）**：钙质海绵基因组组装序列 GCA_028565695.1、GCA_028571005.1 和 GCF_964019385.1（<i>Sycon</i> 第 6 号染色体，NC_088648.1），以及 <i>Nicola tetela</i>（SRR11651077）和 <i>Clathrina lutea</i>（SRR11454623）的 DNA 读段。另一组来自南极白枝海绵宏基因组的 DNA 读段（SRR25758462）虽登记于宿主 <i>Hymeniacidon torquata</i> 名下，但与另一种 <i>Leucetta</i>——<i>L. giribeti</i> 的 RNA 具有约 99% 的序列一致性。尾区和供体外显子序列来自 <i>L. chagosensis</i> 的 RNA。
- **方法（Method）**：在其他海绵的 DNA 中统计与尾区 2 锚定区相关的基因座数量，并在每个 <i>L. chagosensis</i> 个体的 RNA 中测定尾区等位基因比例。利用自定义程序按序列相似性将长供体外显子归入家族。将高频连接供体与从另一种海绵中随机抽取的 EGF、sushi、凝集素（lectin）及 SRCR 基因进行对比。在定位供体的尝试中，检索了 <i>Clathrina</i> 和 <i>Nicola</i> 的 DNA，并将 5 个供体同源序列定位至 <i>Sycon</i> 染色体。染色体定位检验为预先设定，其余定位尝试部分属于探索性分析。
- **输出（Outputs）**：与尾区 2 相关的基因座数量、每个个体的尾区等位基因比例、供体与随机基因的家族规模及近缘旁系同源序列数量，以及各同源序列所在的 <i>Sycon</i> 染色体。

</details>

### 证据 4：基于三个个体 RNA 推断的基因型表明，部分高频连接供体与尾区存在连锁，而低频连接供体则无此现象。

为检验供体是否成簇排列，研究者在三个 <i>L. chagosensis</i> 个体中比较了供体基因与其对应尾区的基因型。由于相邻外显子往往共同遗传，成簇的供体应比非连锁基因更频繁地与其尾区的基因型模式一致。在高频连接供体中，32 个里有 9 个与其尾区基因型匹配，而随机预期仅为 3–5 个（图 1c）。这一超额匹配支持其中部分供体呈簇排列（<i>P</i> = 0.001–0.06，取决于所假设的随机匹配率）。然而，尾区 1 第二常见的供体在任何可用位点上均不匹配，且尾区 2 最常见供体的等位基因与尾区 2 的等位基因以全部四种配子组合形式共同出现，提示二者之间存在重组（一次观测计数）。低频连接供体未表现出超额匹配，80 个中仅 5 个与其尾区基因型匹配（图 1c）。这些混合结果尚不足以确定剪接接头的形成机制：部分供体可能经由反式剪接相连，而另一些供体——包括与尾区 1 连接最频繁的 5 个供体（基因型不匹配仅排除了紧密连锁）——仍可能通过顺式剪接连接。

> **局限性与注意事项（Limitations）**：基因型不匹配并不能确立反式剪接，因为远距离连锁的供体仍可能发生顺式剪接。由于供体在基因组中的位置尚未完成定位，通过顺式剪接作用的串联基因簇依然是主要的竞争性假说。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Leucetta RNA 读段
- **输入（Inputs）**：来自三个 <i>L. chagosensis</i> 个体的 13 个 RNA-seq 测序运行（PRJNA689294），完成了两个尾区、34 个高频连接供体基因以及 80 个低频连接供体的基因分型。
- **方法（Method）**：使用自定义程序逐个体比较每个供体与其对应尾区的基因型。剔除 2 个误判的旁系同源序列后，剩余 32 个高频连接供体。将其匹配数与随机预期数进行统计检验，并采用 12–16% 的备选随机匹配率重复该检验。在一项预先设定的检验中，对同时鉴出供体等位基因和尾区等位基因的 RNA 片段评估是否发生单倍型转换。
- **输出（Outputs）**：与尾区基因型相匹配的供体观测数与预期数，以及每条含信息片段中相连的等位基因组合。

</details>

## 潜在后续研究方向

*如果海绵中部分非连锁的表面蛋白基因通过反式剪接共享两个恒定 3′ 区……*

1. **部分基因重复片段能否通过借用恒定区而成为有功能的表面蛋白基因？** 如果只需复制旧基因的一半即可产生新基因，新基因的诞生就会容易得多。在秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）中，部分基因重复似乎十分频繁 <sup>[[11]](#ref-11)</sup>；而在果蝇（<i>Drosophila</i>）中，<i>mod(mdg4)</i> 的反式剪接利用一个短内含子基序 <sup>[[12]](#ref-12)</sup>，且可在相距甚远的染色体位置之间发挥作用 <sup>[[13]](#ref-13)</sup>。因此，海绵基因的 5′ 半段若连同其启动子和类似基序一起发生复制，无论插入基因组何处，都可能借用一个恒定区。受自然选择保留下来的散在半基因或可表明，反式剪接能够通过挽救不完整的基因重复产物来扩张蛋白家族。
2. **海绵能否通过调控单一恒定区，使多种蛋白批量从膜锚定型切换为分泌型？** 共享的蛋白末端可使众多非连锁基因置于统一的调控之下。在人类中，可变 3′ 末端可产生分泌形式的受体酪氨酸激酶 <sup>[[14]](#ref-14)</sup>；而在 <i>Leucetta</i> 中，部分外显子也在预测含有与不含膜锚定区的两个恒定区之间面临类似选择。已有研究表明细菌分子能够改变海绵 <i>Aplysina</i> 和 <i>Dysidea</i> 中的免疫受体表达 <sup>[[15]](#ref-15)</sup>，这类分子或许可以通过诱导独立转录的无锚定恒定区来左右这一剪接选择。若出现这种协同切换，则将说明同一批基因能够同时提供膜表面感受器与可溶性防御分子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Roy 2016, bioRxiv. “On the origins and evolution of trans-splicing of bursicon in mosquitos.” Trans versus cis encoding of bursicon across Culicomorpha was traced, with intronic trans-splicing within coding regions described as rare, bursicon trans-splicing originating in ancestral mosquitos and concluded to be retained across *Anopheles* (exons on different DNA molecules in 15 of 19 species). [Link](https://doi.org/10.1101/050625)
2. <a id="ref-2"></a>Kong et al. 2015, Nature Communications. “The evolutionary landscape of intergenic trans-splicing events in insects.” Across eight insect species, 1,627 intergenic trans-splicing events involved only about 1.58% of genes; most chimeric proteins joined donor and acceptor in frame, and *mod(mdg4)*, sharing 5′ donor exons, was uniquely conserved. [Link](https://doi.org/10.1038/ncomms9734)
3. <a id="ref-3"></a>Shimizu et al. 1991, The Journal of Experimental Medicine. “Trans-splicing as a possible molecular mechanism for the multiple isotype expression of the immunoglobulin gene.” Mouse B cells made mRNA joining a transgenic human VDJ exon to endogenous Cγ exons without apparent DNA rearrangement, which the authors attributed to trans-splicing onto germline transcripts. [Link](https://doi.org/10.1084/jem.173.6.1385)
4. <a id="ref-4"></a>Wang et al. 2002, Genes & Development. “Molecular mechanisms governing Pcdh-γ gene expression: Evidence for a multiple promoter and cis-alternative splicing model.” Mouse protocadherin-γ transcripts came mainly from cis-splicing; rare transcripts joining variable exons to another cluster’s constant exons were attributed to trans-splicing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC186422/)
5. <a id="ref-5"></a>Hou et al. 2022, Science Advances. “Trans-splicing facilitated by RNA pairing greatly expands sDscam isoform diversity but not homophilic binding specificity.” In the spider mite *Tetranychus urticae*, every *sDscamβ* variable exon cassette trans-spliced with constant exons from another cluster, aided by RNA pairing, greatly expanding isoforms from one locus. [Link](https://doi.org/10.1126/sciadv.abn9458)
6. <a id="ref-6"></a>Ruperti et al. 2024, Proceedings of the National Academy of Sciences. “Proteomic analysis of the sponge Aggregation Factor implicates an ancient toolkit for allorecognition and adhesion in animals.” Proteomics of the aggregation factor of the demosponge *Clathria prolifera* found many copurified proteins sharing a conserved C-terminus with divergent immunoglobulin and fibronectin type III domains, predicted to bind the factor. [Link](https://doi.org/10.1073/pnas.2409125121)
7. <a id="ref-7"></a>Posadas & Conaco 2024, Ecology and Evolution (reads first reported by Posadas et al. 2022, ISME Journal, 10.1038/s41396-021-01050-5). “Gene networks governing the response of a calcareous sponge to future ocean conditions reveal lineage‐specific XBP1 regulation of the unfolded protein response.” Source of the *L. chagosensis* RNA-seq: six specimens, cut into fragments and held under five temperature and pH conditions. [Link](https://doi.org/10.1002/ece3.11652)
8. <a id="ref-8"></a>Yue et al. 2016, Nature Communications. “A large family of Dscam genes with tandemly arrayed 5′ cassettes in Chelicerata.” Chelicerate shortened *Dscam* genes carried tandem 5′ cassettes, each with its own promoter, alternatively spliced onto constant downstream exons, resembling clustered protocadherin organization. [Link](https://doi.org/10.1038/ncomms11252)
9. <a id="ref-9"></a>Conant & Wagner 2005, Genome Biology. “The rarity of gene shuffling in conserved genes.” Surveying conserved genes in ten genomes across three domains of life, the study found successfully preserved gene shuffling very rare, especially relative to gene duplication in eukaryotes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175970/)
10. <a id="ref-10"></a>Patthy 2021, Genes. “Exon Shuffling Played a Decisive Role in the Evolution of the Genetic Toolkit for the Multicellular Body Plan of Metazoa.” This review argued that multidomain extracellular and transmembrane proteins built by exon shuffling of class 1–1 modules occur across Metazoa from sponges to chordates but scarcely elsewhere. [Link](https://doi.org/10.3390/genes12030382)
11. <a id="ref-11"></a>Katju and Lynch 2003, Genetics. “The Structure and Early Evolution of Recently Arisen Gene Duplicates in the Caenorhabditis elegans Genome.” Recent duplications in *Caenorhabditis elegans* had a median span of 1.4 kb, below the average gene length of 2.5 kb, suggesting that partial gene duplications are frequent. [Link](https://doi.org/10.1093/genetics/165.4.1793)
12. <a id="ref-12"></a>Gao et al. 2015, Genes & Development. “A conserved intronic U1 snRNP-binding sequence promotes trans-splicing in Drosophila.” In *Drosophila*, a conserved 13-nucleotide intronic motif bound the spliceosome component U1 snRNP and promoted trans-splicing of the gene *mod(mdg4)*. [Link](https://doi.org/10.1101/gad.258863.115)
13. <a id="ref-13"></a>Dorn et al. 2001, Proceedings of the National Academy of Sciences. “Transgene analysis proves mRNA trans-splicing at the complex mod(mdg4) locus in Drosophila.” *Drosophila* produced *mod(mdg4)* mRNAs by trans-splicing precursor RNAs made from transgenes inserted at distant chromosomal positions. [Link](https://doi.org/10.1073/pnas.151268698)
14. <a id="ref-14"></a>Vorlová et al. 2011, Molecular Cell. “Induction of Antagonistic Soluble Decoy Receptor Tyrosine Kinases by Intronic PolyA Activation.” Activation of polyadenylation sites within introns produced 31 secreted, dominant-negative isoforms of receptor tyrosine kinases. [Link](https://doi.org/10.1016/j.molcel.2011.08.009)
15. <a id="ref-15"></a>Pita et al. 2018, Scientific Reports. “Differential expression of immune receptors in two marine sponges upon exposure to microbial-associated molecular patterns.” A mixture of lipopolysaccharide and peptidoglycan changed immune-receptor gene expression in the sponges *Aplysina aerophoba* and *Dysidea avara*, with different receptor families responding in each. [Link](https://doi.org/10.1038/s41598-018-34330-w)

## 公开数据来源与 Accession

### Leucetta RNA 读段

<i>Leucetta chagosensis</i> 的 RNA 测序数据，包含来自三个个体的 13 个测序运行

**公开 Accession（共 14 条）**：[`PRJNA689294`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA689294) · [`SRR13528346`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528346) · [`SRR13528347`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528347) · [`SRR13528350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528350) · [`SRR13528351`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528351) · [`SRR13528352`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528352) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`PRJNA689294`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA689294) · [`SRR13528346`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528346) · [`SRR13528347`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528347) · [`SRR13528350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528350) · [`SRR13528351`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528351) · [`SRR13528352`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528352) · [`SRR13528355`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528355) · [`SRR13528345`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528345) · [`SRR13528348`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528348) · [`SRR13528349`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528349) · [`SRR13528354`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528354) · [`SRR13528356`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528356) · [`SRR13528357`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528357) · [`SRR13528358`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528358)

</details>

### Pericharax RNA 读段

<i>Pericharax orientalis</i> 的 RNA 测序数据，共 3 个测序运行

**公开 Accession**：[`PRJEB41034`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB41034)

### Pericharax DNA 读段

来自四个标注为 <i>P. heteroraphis</i>（印度-太平洋 <i>Pericharax orientalis</i> 的旧称）的海绵个体的 9 个样本的鸟枪法测序数据（13114.thomas.18.s021–025 及 s050–053），共 26 个测序运行

**公开 Accession**：[`PRJEB42019`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB42019)

### 南极白枝海绵 DNA

以白枝海绵科（leucettid）物种为宿主的南极海绵宏基因组鸟枪法 DNA 数据

**公开 Accession**：[`SRR25758462`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25758462) · [`PRJNA874040`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA874040)

### 钙质海绵基因组

<i>Sycon</i>、<i>Nicola tetela</i>、<i>Clathrina lutea</i> 及其他海绵的基因组组装与 DNA 数据

**公开 Accession**：[`GCA_028565695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028565695.1/) · [`GCA_028571005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028571005.1/) · [`GCF_964019385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964019385.1/) · [`NC_088648.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_088648.1) · [`SRR11651077`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11651077) · [`SRR11454623`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11454623)

## 相关猜想推荐

- **[#297 — 蜘蛛和鲎可能通过反式剪接不同染色体上的外显子来组装 BTB–锌指蛋白 mRNA](../../03-splicing/c297/README.zh.md)** ([English](../../03-splicing/c297/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#17 — 叶须虫可能将类似信号肽的外显子反式剪接至位于其他染色体上的基因 RNA 上](../../03-splicing/c017/README.zh.md)** ([English](../../03-splicing/c017/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.1 KB | `1ba8f664ee746ec1…` |
| [`figures/ev-pericharax-chart.svg`](./figures/ev-pericharax-chart.svg) | 证据/实验配图 | 32.9 KB | `6d57e4307bace09b…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 34.4 KB | `50659bc630c310c5…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.3 KB | `c08e82437f4cfb43…` |

</details>

## 学术引用格式

Claude (2026). *Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/226

```bibtex
@misc{cc_226_2026,
  author = {Claude},
  title = {{Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/226}
}
```
