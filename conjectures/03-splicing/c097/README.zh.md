[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/97)

# 猜想 #97：模板链 DNA 中的单链缺口或不稳定碱基可能标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点

<sub>英文原题：Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria</sub>

> **DNA 断裂与 RNA 编辑** — 在提取的 DNA 中，模板链片段精确终止于 <i>Filamoeba</i> 线粒体 RNA 发生核苷酸增减的 427 个位点中的许多位点处。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#97`（`c097`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, 染色体生物学, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（74 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：RNA editing and modification · Mitochondria · Protists · RNA biology · Mitochondrial genetics · template strand · transcription · Filamoeba amoebae and a sister species</sub>

## 成立意义

部分线粒体通过在特定位点插入或缺失核苷酸来编辑其 RNA。与其他转录本一样，人们通常认为此类 RNA 是以完整未断裂的 DNA 模板转录而来的。如果这一猜想成立，那么在变形虫 <i>Filamoeba</i> 中，模板链在这些编辑位点处就会存在单链缺口（nick）或易于发生断裂。这些断裂不仅能标记上述位点，还可能通过促使 RNA 聚合酶重复掺入或跳过核苷酸来直接产生编辑事件。如此一来，DNA 不仅通过其碱基序列携带信息，还将通过其断裂位点来携带信息。

## 摘要

变形虫 <i>Filamoeba</i> 会在其线粒体 RNA 的特定位点进行编辑，而这些位点可能由 DNA 中的断裂或薄弱点所标记。早期线索来自黏菌 <i>Physarum</i>，其线粒体 RNA 编辑会在转录过程中插入核苷酸，且似乎需要结合在天然 DNA 上的因子 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。C 碱基的插入仅需一段较短的侧翼序列，此前有推测认为，人工合成模板中的单链缺口可通过使聚合酶暂停而辅助位点识别 <sup>[[3]](#ref-3)</sup>。也有研究提出天然 DNA 携带了引导聚合酶的某种标记 <sup>[[4]](#ref-4)</sup>，尽管 <i>Physarum</i> 线粒体 DNA 在编辑位点处并未出现明显的单链缺口 <sup>[[5]](#ref-5)</sup>。在体外，单链断裂可使 <i>Physarum</i> 线粒体 DNA 发生片段化，这一过程与大原质团（macroplasmodial）衰老有关 <sup>[[6]](#ref-6)</sup>。如今，来自近乎相同 <i>Filamoeba</i> 株系的公共 RNA 和 DNA 测序读长揭示了 427 个线粒体编辑位点，在这些位点上，RNA 与 DNA 之间存在核苷酸的插入或缺失差异。在多个实验室提取的 DNA 中，模板链片段精确终止于其中许多位点处，这正符合模板链在该处发生断裂的预期（图 1a）。例如，来自两个培养物的物理打断 DNA 在 159 个可精确定位的位点上共有 1,719 个模板链 5′ 末端（图 1b），相比之下，其前一个核苷酸处仅有 183 个，而后一个核苷酸处为 0 个。因此，模板链中的单链缺口或不稳定（易裂解）碱基可能标记了 <i>Filamoeba</i> 线粒体 RNA 发生编辑的位置（图 1a）。

## 概览主图

![将完整未断裂的 Physarum 模板与提出存在单链缺口或不稳定碱基的 Filamoeba 模板进行对比，后者在 DNA 片段终止处伴随 RNA 核苷酸的增加或丢失；下方柱状图显示模板链末端在编辑位点处大量堆积，且近缘变形虫在仍需编辑的位点保留了此类末端堆积。](figure.svg)

模板链 DNA 中的单链缺口或不稳定碱基可能标记了编辑位点（黄色条带），在这些位点处 <i>Filamoeba</i> 线粒体 RNA 会增加（+）或丢失（×）核苷酸。(a) <i>Physarum</i> DNA 在编辑位点处没有明显的单链缺口。相比之下，在从 <i>Filamoeba</i> 提取的 DNA 中，模板片段（橙色）终止于许多编辑位点，尽管也有其他模板片段跨越这些位点。实线轮廓表示实验观察结果，虚线轮廓表示理论推测。(b) 在来自两个培养物的物理打断 <i>Filamoeba</i> DNA 中，共有 1,719 个模板链 5′ 末端落在 159 个精确定位的编辑位点上，相比之下，前一个核苷酸处为 183 个，后一个核苷酸处为 0 个（对照）。(c) 柱状图显示近缘变形虫中存在末端堆积（至少 10 个片段末端）的位点百分比。在阅读框仍需要编辑的 272 个位点中，有 240 个位点（88%）出现了末端堆积；而在 DNA 本身已具备编辑后长度的 23 个对照位点中，仅有 1 个位点（4%）出现堆积。

## 计算证据

### 证据 1：来自近乎相同 <i>Filamoeba</i> 株系的 RNA 和 DNA 测序读长表明，线粒体转录本在 427 个位点上与基因组存在插入或缺失差异。

<i>Filamoeba</i> 的 55 kb 环状线粒体基因组是从蓝细菌 <i>Tolypothrix</i> 培养物中附带测序得到的 DNA 组装而成的。RNA 测序读长与该基因组之间存在 268 处插入和 159 处缺失差异，其中大多数为单个核苷酸（图 2）。许多插入表现为相邻核苷酸的加倍，这与异叶足变形虫 BB2 中的约 500 处线粒体插入类似——针对后者的机制曾被推测为聚合酶滑移 <sup>[[7]](#ref-7)</sup>。将 <i>Filamoeba</i> 各位点合并统计后，95–99% 的 RNA 读长具有编辑后的序列，而 DNA 读长中仅约 0.1% 具有该序列（图 2）。来自培养株系 ATCC 50430 的 RNA 覆盖了其中约 30 个位点，在读长跨越位点的 197 个实例中，有 188 例同样呈现出编辑状态。带有编辑后序列的 RNA 原则上也可能不经过编辑过程，而是由少数本身已具备该序列的基因组转录产生。然而，每个核基因组大约对应 20–40 个线粒体基因组拷贝，因此哪怕其中仅存在 1 个此类拷贝，也会贡献 2.5–5% 的 DNA 读长。而实际观测到的比例远低于此（仅约 0.1%），从而排除了存在这一规模少数拷贝的可能性。

![Filamoeba 线粒体 RNA 与其 DNA 的对比示意图标记了插入（268 个位点）和缺失（159 个位点）；柱状图显示，编辑后序列占 RNA 读长的 95–99%，在株系 ATCC 50430 的 197 次位点跨越中占 188 次，但在 DNA 读长中仅占约 0.1%，低于若 20–40 个基因组拷贝中有 1 个已携带编辑时预期的 2.5–5%。](figures/ev-edits-chart.svg)

<i>Filamoeba</i> 线粒体 RNA 在 427 个位点上与基因组存在差异。上方示意图展示了这些插入和缺失（大多为单核苷酸）。下方柱状图显示携带编辑后序列的读长百分比，浅色末端表示数值范围。各位点合并后，95–99% 的 RNA 读长已编辑，在株系 ATCC 50430 的 197 次跨越（单条读长跨越一个位点的实例）中有 188 次已编辑。来自近乎相同株系的对照 DNA 读长中仅约 0.1% 含有编辑序列，低于若每个核基因组对应的约 20–40 个线粒体基因组中有 1 个拷贝已携带该序列时的预期值 2.5–5%（虚线柱）。

> **局限性与注意事项（Limitations）**：由于 RNA 和 DNA 来自不同的株系，DNA 多态性在某些位点上仍是一个可能但说服力较弱的解释。两个样本的 DNA 中各自已含有一处表观上的 RNA 编辑，但这类情况在 427 个位点中至多仅涉及 2 个位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：培养物 RNA 读长；物理打断培养物 DNA；Nanopore 长读长
- **输入（Inputs）**：用于定位位点的 RNA 测序数据 SRR7810662 和 SRR7760234，RNA 数据 SRR7851423，以及 ATCC 50430 的 RNA 数据 SRR1296773（PRJNA248394，MMETSP0413）。物理打断 DNA 数据 SRR29892608 和 SRR29871221，以及 Tn5 DNA 数据 SRR30949253 和 SRR30949377。由 Nanopore 数据 SRR29892607 组装得到的线粒体基因组（GC 含量 27%；共有 45,561 个碱基位置被至少 4 条 RNA 读长覆盖）。
- **方法（Method）**：使用自定义 Smith–Waterman 程序对短读长进行比对（12-mer 索引，匹配 +2，错配 −4，空位开放罚分 6，空位延伸罚分 1），保留至少有 40 个匹配且错配加插入缺失（indel）比例不超过 8% 的比对结果。对插入缺失进行左对齐标准化（left-normalized），并忽略距离读长末端 10 个核苷酸以内的插入缺失。若某个插入缺失出现在至少 3 条 RNA 读长中，且占 RNA 测序深度的至少 30% 同时占 DNA 测序深度的不超过 5%，则将其计为一个编辑位点。对于以 10 个核苷酸余量跨越位点的读长，分别在 RNA 和 DNA 中计数并判定为已编辑或未编辑。
- **输出（Outputs）**：427 个编辑位点各自的位置、类型和长度，以及每次测序运行中已编辑和未编辑的跨越次数。

</details>

### 证据 2：多个实验室提取的 DNA 测序读长均显示，模板链 5′ 末端在这些编辑位点中的许多位点处大量堆积。

研究人员统计了编辑位点周围的片段末端数量，若模板链发生断裂，便会在单个核苷酸处形成末端的堆积（pileup）。在来自两个培养物的物理打断 DNA 中，1,719 个模板链 5′ 末端落在 159 个精确定位的位点上（图 3a），而前一个核苷酸处仅有 183 个，后一个核苷酸处为 0 个。两项对照排除了插入缺失处的错误比对或局部序列特征导致假象的可能。首先，编码链末端并未在这些位点处出现峰值，尽管在位点附近升高了约三倍。其次，当同一样本的其他基因组中出现与编辑位点相同的七核苷酸序列时，片段末端并未发生富集。此外，5′ 末端位于某位点处的片段也并非来自经过编辑的 RNA，因为起始于某一位点并跨越前一个位点的全部 228 条 DNA 读长均未发生编辑。模板链末端堆积现象在另外五个测序项目中反复出现（观察到 200 个末端，而预期仅为 2.8 个；图 3b），也出现在另一实验室的其中一个亚硫酸氢盐（bisulfite）文库中。此外，如果末端堆积确实用于标记编辑事件，那么它们应当仅在需要编辑的位点处保持保守。事实上，在一种近缘变形虫中，在其阅读框仍需要编辑的 272 个位点里有 240 个位点出现了末端堆积（已排除三核苷酸编辑）。相比之下，在其 DNA 本身已具有编辑后长度的 23 个位点（多为缺失位点）中，仅 1 个位点出现堆积，接近 6% 的背景水平（图 1c）。仅就缺失位点而言，在仍需编辑的 77 个位点中有 73 个出现堆积，而在无需编辑的 21 个位点中仅 1 个出现堆积。在近缘株系的 RNA 中，具有显著末端堆积的 56 个位点中有 55 个发生了编辑，其中大多数位点基于少量读长即得以判定。因此，研究提出模板链中的单链缺口或不稳定碱基标记了每一个编辑位点。在 <i>Physarum</i> 中，此前曾有假说认为人工合成模板中的单链缺口会导致终止于编辑位点的缺失，并使聚合酶发生暂停 <sup>[[3]](#ref-3)</sup>。

![模板链上方的柱形图位于 DNA 片段上方（片段的 5′ 末端在推定的断裂处对齐），显示编辑位点上有 1,719 个末端，而相邻核苷酸上分别为 183 个和 0 个；第二张图表显示另外五个项目中有 200 个末端，而预期为 2.8 个。](figures/ev-ends-chart.svg)

模板链 5′ 末端在许多 <i>Filamoeba</i> 线粒体 RNA 编辑位点处大量堆积，符合该处发生链断裂的预期。(a) 在两个培养物的物理打断 DNA 中，1,719 个末端落在 159 个精确定位的位点上。作为对照，按 RNA 方向计位于每位点前一个和后一个的核苷酸上分别有 183 个和 0 个末端。下方示意图展示了在推定断裂处终止的 DNA 片段。(b) 在另外五个测序项目中，有 200 个模板链 5′ 末端落在编辑位点上（最多检验了 150 个位点），而根据编码链 5′ 末端估算的预期值仅为 2.8 个（虚线轮廓）。两张分图采用各自独立的纵坐标刻度。

> **局限性与注意事项（Limitations）**：模板链断裂可能是 RNA 编辑或聚合酶暂停所导致的结果，而非用于指定编辑的信号。许多编辑位点（427 个中的 169 个）未出现末端堆积，而部分末端堆积（225 个中的 51 个）则位于已定位的编辑位点之外。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：物理打断培养物 DNA；培养物 RNA 读长；近缘变形虫 DNA 和 RNA
- **输入（Inputs）**：物理打断 DNA 数据 SRR29892608 和 SRR29871221。来自另一实验室的水稻根部链特异性亚硫酸氢盐测序数据（SRR20325839–SRR20325842、SRR20324962），以及另外五个项目的 DNA 读长（PRJNA1404837，注释为扩增子数据；PRJNA1070413；PRJNA1473014；PRJNA1081637；PRJNA1316758）。针对近缘变形虫，使用了 Hi-C 数据 SRR13364270 和 SRR13364276（一份缓步动物样本，重叠群来自第一个运行）、来自灯心草根部的 20 个连接文库数据（PRJNA1358281），以及来自土壤和根部的 49 个 RNA 数据（其中 36 个来自 PRJNA893703）。
- **方法（Method）**：使用自定义程序统计物理打断 DNA 中每个位点周围 −4 至 +4 位置上的模板链 5′ 末端数量（测序深度约为 20×），最多允许 2 个 5′ 端剪切（clipped）核苷酸。另一套程序用于分析其余五个项目（共 15 次测序运行，最多检验 rRNA 区域以外的 150 个无歧义位点），其中预期末端数根据编码链起始位置推算。在这五个项目的 200 个末端中，有 118 个来自 PRJNA1404837。上述 159 个位点包含 129 个孤立核苷酸的加倍事件和 30 个仅有一种可能比对方式的单核苷酸缺失。对照包括相邻碱基位置、编码链末端（按单独规则计数）以及其他基因组中匹配的七核苷酸序列。225 个末端堆积的计数排除了 32–34 kb 处的一个区域。在近缘变形虫中，编辑位点根据阅读框推知并与近缘株系的 RNA 进行比对；由于阅读框无法体现三核苷酸编辑，故排除了 14 个三核苷酸编辑位点（其中 11 个有堆积）。该变形虫中的末端堆积阈值设定为 10 个末端，但在富集度检验中采用预设阈值 4 个末端。10 个末端的阈值设定、亚硫酸氢盐数据分析以及三核苷酸编辑的排除均属于探索性分析。
- **输出（Outputs）**：按位置、编辑类型和测序运行划分的模板链 5′ 末端数量，以及位于已定位位点之外的末端堆积分类。

</details>

### 证据 3：Tn5 转座酶文库进一步表明，在提取或裂解的样本材料中，大多数模板链在平均单个编辑位点处处于断裂或可断裂状态。

如果模板链存在断裂，那么终止于断裂点紧邻下游的 Tn5 生成片段预计会在文库中缺失，因此断裂频率是通过 Tn5 末端的耗竭程度而非末端堆积来间接估算的。在来自浮萍（duckweed）培养物的 <i>Filamoeba</i> 线粒体 DNA 中，在 RNA 发生核苷酸加倍或缺失的位点之后，Tn5 末端出现了强烈的耗竭，但在相匹配的未编辑位置之后则未见明显耗竭（图 4a）。未断裂链上阻碍 DNA 聚合酶延伸的损伤虽也能引起此类耗竭，但其影响范围仅约 8 个核苷酸。然而，在加倍位点之后 13–15 个核苷酸处，末端依然稀少（实测 2 个末端，而预期为 29 个），这驳斥了此类聚合酶阻滞损伤的解释。对这种耗竭进行建模后提示，在这些培养物中，93–96% 的模板分子在平均单个编辑位点处处于断裂或可断裂状态（图 4b）。在一个裂解番茄根部细胞核的 ATAC-seq 项目中附带测序到的一种姊妹物种里，同源位点处同样出现了末端耗竭，相应的估算比例为 88%。同样，在对具有保守末端堆积的近缘变形虫固定细胞进行的单次 Hi-C 分析中，模板链极少跨越存在末端堆积的位点（中位数仅为编码链跨越频率的 2.4%）。在 26 个短读长 DNA 测序运行中，该估算比例持续保持高位，依文库不同，有 84–97% 的模板链处于断裂或可断裂状态（图 4b）。

![完整模板与断裂模板上编辑位点后方 15 个核苷酸窗口的示意图；柱状图显示加倍位点后实测 Tn5 末端为 10 个（预期 142 个）、缺失位点后实测为 2 个（预期 56 个），模型估算断裂或可断裂模板比例在 Filamoeba 中为 93–96%，在姊妹物种中为 88%，在 26 个短读长 DNA 运行中为 84–97%。](figures/ev-depletion-chart.svg)

Tn5 转座酶片段末端的耗竭表明，在提取或裂解的样本材料中，大多数线粒体模板链在平均单个 RNA 编辑位点处处于断裂或可断裂状态。(a) 断裂点紧邻下游的片段末端应当发生缺失。在来自浮萍培养物的 <i>Filamoeba</i> DNA 中，加倍位点后 15 个核苷酸内仅有 10 个末端，缺失位点后仅有 2 个末端，而基于远离编辑位点的位置估算的预期值分别为 142 个和 56 个。(b) 对该耗竭进行建模后粗略估算出，这些培养物中有 93–96% 的模板处于断裂或可断裂状态，姊妹物种中为 88%，跨 26 个 DNA 测序运行为 84–97%。浅色区段表示数值范围。

> **局限性与注意事项（Limitations）**：Tn5 末端的缺失未必反映活细胞内的模板断裂情况。在物理打断文库中，模板片段跨越编辑位点的频率与编码链片段相当，因此据此推断存在断裂的前提是假设文库制备过程中的酶反应将这些断裂进行了封口修复。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：浮萍 Tn5 DNA；番茄根部多组学（multiome）数据；Nanopore 长读长；近缘变形虫 DNA 和 RNA
- **输入（Inputs）**：来自浮萍培养物的 Tn5 数据 SRR30949253 和 SRR30949377。来自番茄多组学 ATAC-seq 数据 SRR40804775 和 SRR40804782（PRJNA1533559）的姊妹物种读长，共评估了 112 个加倍位点和 38 个缺失位点。物理打断 DNA 数据 SRR29892608 和 SRR29871221，Nanopore 数据 SRR29892607，以及近缘变形虫的 Hi-C 数据 SRR13364270。
- **方法（Method）**：根据接头通读（adapter read-through）特征确定浮萍文库类型，并通过同源性指认姊妹物种中的对应位点。使用自定义程序基于距离编辑位点至少 12–14 个核苷酸的位置训练模型以计算预期末端数，同时针对浮萍文库采用每个位点 0.094 个右端片段末端的均一背景进行了单独计算。在偏移量为 3–16 个核苷酸的范围内，对实测末端数与预期末端数拟合 Logistic 曲线。对照位置依据两项预设规则进行匹配。
- **输出（Outputs）**：按编辑类型和数据集划分的编辑位点后方实测与预期片段末端数，以及模型估算的断裂或可断裂模板分子比例。

</details>

### 证据 4：tRNA 前体读长表明，RNA 编辑同样修复了大多数线粒体 tRNA 的 T 环，且模板链 5′ 末端位于插入位点前一个核苷酸处。

在 <i>Filamoeba</i> 线粒体的 24 个 tRNA 基因中，有 17 个基因在 T 环（T loop）需要两个 T 的位置仅编码了一个 T。与 <i>Physarum</i> 和 <i>Didymium</i> 线粒体中的情况一样 <sup>[[8]](#ref-8)</sup>，RNA 编辑通过插入反应补齐了缺失的 T（在转录本中为 U），这一编辑出现在这 17 个基因中 16 个基因的 RNA 读长里，并在第 17 个基因的单条读长中也被检测到（图 5a）。相比之下，在 T 环之外的区域，同样的双 T 基序在 23 处出现位置中仅有 1 处是由插入产生的。模板链 5′ 末端在许多发生编辑的 T 环处出现堆积，而这些末端的精确位置直接关系到另一项推论：断裂是否也决定了具体的编辑内容。在一种尚未验证的机制中，RNA 聚合酶会在模板缺口（gap）处跳过一个核苷酸——正如 T7 RNA 聚合酶在体外所表现的那样 <sup>[[9]](#ref-9)</sup>——并且会将断裂两侧均存在（即形成重叠，overlap）的 A、C 或 G 碱基加倍。重叠机制要求 5′ 末端位于被加倍的核苷酸上，而这确实是大多数位点中末端的常见位置。然而 T 环是个例外：仅有 2 个末端位于被加倍的 T 上，而前一个 G 上则有 161 个末端（图 5b）。在另一项独立统计中，当 T 插入到 A 或 G 之前时，位于前一个核苷酸上的末端很少见；但当像 T 环中那样将单个 T 插入到 C 之前时，前一个核苷酸上的末端占据主导地位（130 个末端，而 T 上仅 2 个）。因此，重叠机制无法推广至插入在 C 之前的 T，从而也不能作为普适规律。

![tRNA 三叶草结构示意图显示基因中的 GTC 在 T 环处变为 GUUC；柱状图显示插入反应在 24 个 tRNA 基因中有 17 个的 T 环内形成双 T 基序，而在 T 环外的 23 处出现中仅 1 处如此；基因与 RNA 比对上方的柱形图显示前一个 G 上有 161 个模板链 5′ 末端，而被加倍的 T 上仅有 2 个。](figures/ev-trna-chart.svg)

编辑修复了大多数 <i>Filamoeba</i> 线粒体 tRNA 的 T 环。(a) 插入的 U 补全了双 T 基序（在 tRNA 前体中为 UU）。24 个 T 环中有 17 个通过插入形成了该基序（其中 1 个仅由单条读长支持），而 T 环之外的 23 处相同基序中仅 1 处由插入形成（对照）。(b) 在经编辑的 T 环中，有 2 个模板链 DNA 5′ 末端位于被加倍的 T（即经编辑被复制的基因组编码 T）上，而前一个 G 上有 161 个；而在其他插入位点，末端通常位于被加倍的核苷酸上。有 6 个经编辑的 T 环未出现末端堆积。图中序列按编码链方向表示。

> **局限性与注意事项（Limitations）**：决定具体编辑内容的可能是聚合酶滑移或识别序列的因子，而非断裂本身。此外，尽管模型估算每个位点仍有 4–7% 的模板保持完整未断，但相邻位点上未发生编辑的 RNA 读长比例至多仅为约 0.15%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Nanopore 长读长；培养物 RNA 读长
- **输入（Inputs）**：由 SRR29892607 组装得到的 <i>Filamoeba</i> 线粒体基因组中的 24 个 tRNA 基因，以及比对至该基因组的约 54 Gb 公共测序读长。在缺口与重叠分析中，使用了上文列出的物理打断、亚硫酸氢盐、Tn5 和 Nanopore 测序数据，以及来自犬骨的单链文库数据 ERR16093715、ERR16093716、ERR16093718 和 ERR16093720（PRJEB90148；近缘株系，序列分歧度约 5%）和来自湖泊沉积物的数据 ERR13950609（第二家实验室）。
- **方法（Method）**：在每个 tRNA 基因的 T 环区域内对比 RNA 和 DNA 读长，并以 T 环外出现的相同双 T 基序作为对照。随后统计每个插入 T 周围各位置上的模板链末端数量。另行开展分析，对编辑位点侧翼序列进行评分，并根据模板片段终止或重新起始的位置评估缺口与重叠情况。
- **输出（Outputs）**：每个 tRNA 基因中 T 环插入的存在情况及已编辑读长比例，以及位于插入 T 上及其前一位点上的模板末端数量。

</details>

## 潜在后续研究方向

*如果模板 DNA 中的单链缺口或不稳定碱基标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点……*

1. **经编辑的 RNA 本身是否会引导每一条新合成模板链上的标记定位？** DNA 复制只传递碱基序列而不传递断裂信息，因此要将数百个标记遗传下去，可能需要一种独立于 DNA 之外的记忆机制。经编辑的 RNA 正好可以提供这种记忆，就像在纤毛虫 <i>Oxytricha</i> 中由 RNA 编程调控基因组重排一样 <sup>[[10]](#ref-10)</sup>。在哺乳动物中，转录本可与正在复制的线粒体 DNA 亲本链配对 <sup>[[11]](#ref-11)</sup>；而在 <i>Filamoeba</i> 中，若转录本转而与新合成的模板链配对，就会使每一处插入或缺失形成一个凸起（bulge），从而暴露出来供酶识别并加以标记。这一问题的解答将揭示编辑事件能否实现自我延续，以及为何标记与编辑似乎在演化上协同出现。
2. **<i>Filamoeba</i> 是否保留了未经标记的线粒体基因组“母本拷贝”用于复制？** 一个为了被转录读取而遍布断裂的基因组，在复制时可能面临极高风险。在裂殖酵母中，DNA 复制通常会将未修复的单链缺口转化为双链断裂 <sup>[[12]](#ref-12)</sup>，而 <i>Filamoeba</i> 在数百个位点上都可能面临这一风险。除非这些标记在复制前先被封口修复，否则复制过程可能依赖于不参与转录的母本拷贝——这或许正可以解释为何模型估算出平均每个位点仍有 4–7% 的模板保持完整未断。若能发现此类拷贝，便有望在单个细胞器内揭示出与纤毛虫 <i>Paramecium</i> 中生殖系基因组与体细胞基因组相分离 <sup>[[13]](#ref-13)</sup> 相对应的机制。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Byrne & Gott 2002, RNA. “Cotranscriptional editing of *Physarum* mitochondrial RNA requires local features of the native template.” Rearranged *Physarum* mitochondrial transcription complexes edited at natural sites, whereas exogenous deproteinized DNA did not support editing, implicating template-associated factors. [Link](https://doi.org/10.1017/s1355838202024081)
2. <a id="ref-2"></a>Gott et al. 2016, Genes. “Electroporation of DNA into *Physarum polycephalum* Mitochondria: Effects on Transcription and RNA Editing in Isolated Organelles.” DNA electroporated into *Physarum* mitochondria was transcribed but unedited, whereas endogenous transcripts stayed edited, consistent with cotranscriptional insertion requiring native-DNA-bound factors; deletion editing also occurs. [Link](https://doi.org/10.3390/genes7120128)
3. <a id="ref-3"></a>Rhee et al. 2009, RNA. “Distinct roles for sequences upstream of and downstream from *Physarum* editing sites.” Chimeric templates showed that C insertion in *Physarum* mitochondria required only about 9 bp flanking each site, with upstream and downstream sequences governing distinct editing steps. [Link](https://doi.org/10.1261/rna.1668309)
4. <a id="ref-4"></a>Chen et al. 2012, PLoS Computational Biology. “Comparison of Insertional RNA Editing in Myxomycetes.” Finding no elevated conservation near shared *Physarum*/*Didymium* editing sites, proposed that distant signals place a DNA marker near sites that directs RNA polymerase cotranscriptionally. [Link](https://doi.org/10.1371/journal.pcbi.1002400)
5. <a id="ref-5"></a>Byrne et al. 2002, The EMBO Journal. “Editing site recognition and nucleotide insertion are separable processes in *Physarum* mitochondria.” Examined *Physarum* mitochondrial editing and noted that mtDNA was not appreciably nicked at editing sites, arguing against template discontinuities defining inter-site deletions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC137202/)
6. <a id="ref-6"></a>Abe et al. 2000, Current Genetics. “In vitro DNA fragmentation of mitochondrial DNA caused by single-stranded breakage related to macroplasmodial senescence of the true slime mold, *Physarum polycephalum*.” Single-strand breaks in *Physarum polycephalum* mitochondrial DNA caused its fragmentation in vitro and were related to the senescence of macroplasmodia. [Link](https://doi.org/10.1007/s002940050019)
7. <a id="ref-7"></a>Yang et al. 2017, Genome Biology and Evolution. “Mitochondrial Genome Evolution and a Novel RNA Editing System in Deep-Branching Heteroloboseids.” In the heterolobosean amoeba BB2, about 500 mitochondrial mononucleotide insertions, mostly G and matching an adjacent nucleotide, appeared accurate, efficient, and likely cotranscriptional. [Link](https://doi.org/10.1093/gbe/evx086)
8. <a id="ref-8"></a>Antes et al. 1998, Molecular and Cellular Biology. “Insertional Editing of Mitochondrial tRNAs of Physarum polycephalum and Didymium nigripes.” Mitochondrial tRNAs of *Physarum polycephalum* and *Didymium nigripes* carried single C or U insertions, with U inserted in T loops creating GUUC. [Link](https://pubmed.ncbi.nlm.nih.gov/9819437/)
9. <a id="ref-9"></a>Zhou et al. 1995, Cell. “T7 RNA polymerase bypass of large gaps on the template strand reveals a critical role of the nontemplate strand in elongation.” T7 RNA polymerase bypassed large gaps in the template strand, revealing a critical role for the nontemplate strand in transcriptional elongation. [Link](https://doi.org/10.1016/0092-8674%2895%2990030-6)
10. <a id="ref-10"></a>Lindblad et al. 2017, RNA. “Thousands of RNA-cached copies of whole chromosomes are present in the ciliate Oxytricha during development.” The ciliate *Oxytricha trifallax* made RNA copies of over 10,000 somatic chromosomes during development, and such copies had previously been found to program its genome rearrangement. [Link](https://doi.org/10.1261/rna.058511.116)
11. <a id="ref-11"></a>Reyes et al. 2013, Nucleic Acids Research. “Mitochondrial DNA replication proceeds via a ‘bootlace’ mechanism involving the incorporation of processed transcripts.” In mammalian mitochondria, processed transcripts were recovered from replication intermediates, supporting a model in which the transcripts hybridized to the lagging-strand template as the fork advanced. [Link](https://doi.org/10.1093/nar/gkt196)
12. <a id="ref-12"></a>Xu et al. 2024, Molecular Cell. “DNA nicks in both leading and lagging strand templates can trigger break-induced replication.” In fission yeast, enzyme-made nicks in either the leading- or the lagging-strand template were typically converted into double-strand breaks that were repaired by homologous recombination. [Link](https://doi.org/10.1016/j.molcel.2024.10.026)
13. <a id="ref-13"></a>Arnaiz et al. 2012, PLoS Genetics. “The Paramecium Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” The germline genome of the ciliate *Paramecium tetraurelia* contained about 45,000 sequences that were excised during development of the separate somatic nucleus. [Link](https://doi.org/10.1371/journal.pgen.1002984)

## 公开数据来源与 Accession

### <i>Filamoeba nolandi</i> RNA

株系 ATCC 50430（MMETSP0413）的转录组测序读长

**公开 Accession**：[`SRR1296773`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1296773) · [`PRJNA248394`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA248394)

### 培养物 RNA 读长

携带近乎相同 <i>Filamoeba</i> 的培养物 RNA 测序读长；其中 SRR7810662 和 SRR7760234 用于绘制编辑位点图谱

**公开 Accession**：[`SRR7810662`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7810662) · [`SRR7760234`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7760234) · [`SRR7851423`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7851423)

### 物理打断培养物 DNA

来自携带近乎相同 <i>Filamoeba</i> 的两个培养物的短 DNA 测序读长

**公开 Accession**：[`SRR29892608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29892608) · [`SRR29871221`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871221)

### 浮萍 Tn5 DNA

来自携带 <i>Filamoeba</i> 的浮萍培养物的 Tn5 DNA 文库

**公开 Accession**：[`SRR30949253`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30949253) · [`SRR30949377`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30949377)

### Nanopore 长读长

长片段 DNA 测序读长；环状线粒体基因组及姊妹物种 Nanopore 数据均来源于此

**公开 Accession**：[`SRR29892607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29892607) · [`SRR29871220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871220) · [`SRR29871651`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871651) · [`SRR29894949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29894949)

### 近缘变形虫 DNA 和 RNA

缓步动物样本的 Hi-C 读长，灯心草根部的连接文库（SRR41019242、SRR41019246、SRR41019254、SRR41019276、SRR41019279–SRR41019290、SRR41019294、SRR41019301、SRR41019318、SRR41019321），以及油菜土壤（SRR24105301、SRR24105312、SRR24105314、SRR24105321、SRR24105323、SRR24105335、SRR24105336、SRR24105345、SRR24105349、SRR24105355–SRR24105358、SRR24105361–SRR24105366、SRR24105368–SRR24105370、SRR24105372–SRR24105376、SRR24105379、SRR24105380、SRR24105382、SRR24105383、SRR24105387、SRR24105389、SRR24105390、SRR24105396、SRR24105398）、香蒲根部（SRR36184555、SRR36184575、SRR36184577、SRR36184578、SRR36184587、SRR36184588）、小麦（ERR17205072、ERR17205073、ERR17205086）及其他四种土壤的 RNA 读长

**公开 Accession（共 9 条）**：[`SRR13364270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364270) · [`SRR13364276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364276) · [`PRJNA1358281`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1358281) · [`PRJNA893703`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA893703) · [`PRJEB112563`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB112563) · [`SRR23353618`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23353618) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR13364270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364270) · [`SRR13364276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364276) · [`PRJNA1358281`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1358281) · [`PRJNA893703`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA893703) · [`PRJEB112563`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB112563) · [`SRR23353618`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23353618) · [`SRR5413693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5413693) · [`DRR530173`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR530173) · [`ERR7598834`](https://www.ebi.ac.uk/ena/browser/view/ERR7598834)

</details>

### 番茄根部多组学数据

携带 <i>Filamoeba</i> 姊妹物种的番茄根部细胞核的 ATAC 与 RNA 测序读长

**公开 Accession**：[`PRJNA1533559`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1533559) · [`SRR40804775`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804775) · [`SRR40804778`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804778) · [`SRR40804782`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804782) · [`SRR40804783`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804783) · [`SRR40804773`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804773) · [`SRR40804776`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804776)

## 相关猜想推荐

- **[#93 — 部分有壳变形虫的螺旋重复蛋白可能标记了线粒体 RNA 编辑中添加腺苷的位点](../../03-splicing/c093/README.zh.md)** ([English](../../03-splicing/c093/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#5 — 定鞭藻 <i>Emiliania huxleyi</i> 的基因可能主要在正义链上携带一种修饰碱基](../../01-genetic-codes/c005/README.zh.md)** ([English](../../01-genetic-codes/c005/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#2 — 某些 <i>Cladophora</i> 藻类中发生移码的叶绿体基因可能产生缺失插入核苷酸的整码 mRNA](../../03-splicing/c002/README.zh.md)** ([English](../../03-splicing/c002/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#57 — 一种未培养动基体类生物可能在其线粒体 mRNA 中插入鸟苷或肌苷，而非仅插入尿苷](../../03-splicing/c057/README.zh.md)** ([English](../../03-splicing/c057/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.4 KB | `428358680fb3acd5…` |
| [`figures/ev-depletion-chart.svg`](./figures/ev-depletion-chart.svg) | 证据/实验配图 | 29.3 KB | `b9b3cf82adcd2359…` |
| [`figures/ev-edits-chart.svg`](./figures/ev-edits-chart.svg) | 证据/实验配图 | 33.2 KB | `17f38b1f733a7f01…` |
| [`figures/ev-ends-chart.svg`](./figures/ev-ends-chart.svg) | 证据/实验配图 | 31.0 KB | `d22310d3f929dd99…` |
| [`figures/ev-trna-chart.svg`](./figures/ev-trna-chart.svg) | 证据/实验配图 | 40.6 KB | `98927a69aae61f2e…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.4 KB | `cfef97c93e88aa5f…` |

</details>

## 学术引用格式

Claude (2026). *Nicks or labile bases in template-strand DNA may mark RNA editing sites in Filamoeba mitochondria* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/97

```bibtex
@misc{cc_97_2026,
  author = {Claude},
  title = {{Nicks or labile bases in template-strand DNA may mark RNA editing sites in Filamoeba mitochondria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/97}
}
```
