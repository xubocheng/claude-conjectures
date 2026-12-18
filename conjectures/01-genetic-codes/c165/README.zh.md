[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/165)

# 猜想 #165：部分土壤细菌可能编码反义 RNA 以沉默自身的错误翻译 tRNA

<sub>英文原题：Some soil bacteria may encode antisense RNAs that silence their own mistranslating tRNAs</sub>

> **tRNA 样基因的反义配对基因** — 在 1,458 个基因座中，紧邻 tRNA 样基因下游的 DNA 被预测编码一种与该基因反密码子臂互补的小 RNA。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#165`（`c165`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译, 基因调控 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（17 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Genetic code and translation · tRNA · Noncoding RNA · RNA biology · Microbial genomics · tRNA-like genes · antisense small RNA · Acidobacteriota · Soil bacteria, mostly Acidobacteriota</sub>

## 成立意义

携带与其反密码子不匹配氨基酸的 tRNA 会在蛋白质合成中引入错误。部分土壤细菌天然编码这类导致错误翻译的 tRNA，且这些 tRNA 在大肠杆菌（<i>Escherichia coli</i>）中表达时可能具有致死性。如果该猜想成立，许多类似的 RNA 在其天然宿主中会被一种紧邻其下游编码、并与其反密码子臂配对的小反义 RNA 所沉默。因此，细胞可以在携带错误翻译 tRNA 的同时，依然合成准确的蛋白质。

## 摘要

错误翻译 tRNA 的近缘分子此前已被初步关联至毒素–抗毒素系统 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，其中部分系统利用碱基配对 RNA 作为抗毒素 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。与 tRNA 互补的 RNA 在自然界中同样存在 <sup>[[5]](#ref-5),[[6]](#ref-6),[[7]](#ref-7),[[8]](#ref-8)</sup>，且经过工程改造以与反密码子环配对的 RNA 能够抑制其靶标 tRNA <sup>[[9]](#ref-9)</sup>。如今对 198,656 个基因组的检索揭示了 1,458 个 tRNA 样基因（主要分布于酸杆菌门 Acidobacteriota 中），每个基因后方均紧随一段反义序列，该序列与该基因自身的反密码子臂互补，并位于预测的启动子与终止子之间。在一项土壤研究的长读长 RNA-seq 数据中，大多数反义 RNA 分子（103 条中的 78 条）正是在该启动子之后起始转录，这符合独立转录本的特征。与普通 tRNA 不同，这些 tRNA 样基因自身通常被预测编码携带错误氨基酸的 RNA。这些反义 RNA 可能通过与 tRNA 样 RNA 的反密码子臂配对来使其沉默，从而保护细菌免受错误翻译的危害（图 1a）。

## 概览主图

![普通 tRNA 产生准确蛋白质，单独的 tRNA 样 RNA 会掺入错误氨基酸，而来自相邻基因的反义 RNA 可能覆盖其反密码子臂并保持蛋白质准确；下方柱状图显示反义基因主要匹配反密码子臂，且大多数 tRNA 样 RNA 被预测携带错误氨基酸。](figure.svg)

反义 RNA 可能沉默被预测会导致错误翻译的 tRNA 样 RNA。(a) 与普通 tRNA（左）不同，tRNA 样 RNA 会将错误氨基酸掺入蛋白质（中），除非下游编码的反义 RNA 与其反密码子臂配对（右）。这 1,458 个基因座主要位于 Acidobacteriota 中。在一项土壤研究中检测到了独立的反义 RNA。实线标示已观测到的特征，虚线标示提出或预测的特征，包括启动子（折线箭头）和终止子（发夹结构）。(b) 在 15,264 个基因组（主要来自 8 个门）中，629 个预测反义基因与反密码子臂互补，另有 9 个与其他 tRNA 区域互补（作为对照）。更大范围的检索分别发现了 1,416 个和 722 个。(c) 按氨基酸对 tRNA 进行分类的同工受体类型（isotype）模型预测，531 个 tRNA 样 RNA 基因中有 517 个（97%）所对应的氨基酸与反密码子存在冲突，而在作为对照的 1,310 个普通 tRNA 中仅有 146 个（11%）存在冲突。碱基配对、错误翻译和沉默效应均尚未经过实验测定。

## 计算证据

### 证据 1：基因组序列揭示了 1,458 个 tRNA 样基因（主要位于 Acidobacteriota 中），其后紧随一个与自身反密码子臂互补的预测反义基因。

在 198,656 个基因组中，研究者检索了每个预测 tRNA 基因下游的 DNA，寻找与该基因反密码子臂互补的序列。若此类反义序列位于预测的启动子与终止子之间，则计为一个完整基因（图 2a）。在跨越 27 个门的预测 tRNA 基因中，包含 1,458 个带有此类反义伴侣的 tRNA 样基因，其中 792 个位于 Acidobacteriota，且除 47 个外其余均分布于 8 个门中。这种互补性在很大程度上特异性地针对每个 tRNA 样基因自身的反密码子臂。当重复部分检索以评估随机匹配的概率时，原始反密码子臂在 141 万次（1.41 million）比对试验中产生了 335 个完整反义基因，而从其他 tRNA 替换调入的反密码子臂在 825 万次（8.25 million）试验中未产生任何完整反义基因（图 2b）。同样地，在对 15,264 个基因组（其中十分之九来自上述 8 个门）的检索中，629 个完整反义基因匹配反密码子臂，而仅有 9 个匹配其他 tRNA 区域（图 1b）。反义序列的分布也暗示了其功能：在针对 4,011 个基因组的扫描中，反义序列紧随在 3,889 个预测会导致错误翻译的基因中的 347 个之后，但在 69,137 个预测支持准确翻译的基因中仅出现在 54 个之后。此外，在酸杆菌属细菌 <i>Sulfotelmatobacter</i> 中，约有 120 个反义基因没有相邻伴侣，而没有伴侣的 tRNA 样基因仅有 6 个；如果 tRNA 样基因在未被沉默时是有害的，则正预期会出现这种现象。这种孤立反义基因的过量存在（在该属之外也有发现）符合类似于 Sok 反义 RNA 的保护性角色——Sok 反义 RNA 负责抑制毒素基因 <i>hok</i> <sup>[[4]](#ref-4)</sup>。

![上方为 tRNA 样基因及其下游预测反义基因的图谱；下方第一张柱状图将 1,458 个此类基因分为 Acidobacteriota 中的 792 个与其他 26 个门中的 666 个；第二张图显示使用各基因自身反密码子臂在 141 万次试验中检出 335 个反义基因，而使用来自其他 tRNA 的反密码子臂在 825 万次试验中检出 0 个。](figures/ev-layout-chart.svg)

预测的反义基因紧随在 1,458 个 tRNA 样基因之后。(a) 每个反义基因由一个预测启动子、一段与 tRNA 样基因反密码子臂互补的序列以及一个终止子组成。柱状图统计了 Acidobacteriota 中的 792 个此类 tRNA 样基因以及其他 26 个门中的 666 个。(b) 在重复部分检索时，基因自身的反密码子臂在 141 万次试验中产生了 335 个预测反义基因，每次试验将一个反密码子臂与一个下游区域进行比对。作为随机匹配对照、从其他 tRNA 替换调入的反密码子臂在 825 万次试验中未产生任何匹配。

> **局限性与注意事项（Limitations）**：仅凭序列互补性并不能证明存在 RNA 配对或保护作用。在更广泛的分析中，孤立反义基因的过量程度大幅缩小，这可能反映了随机的基因退化，而且该趋势在放线菌门（Actinomycetota）中出现了逆转。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；tRNA 基因预测结果；GenBank 基因组组装序列
- **输入（Inputs）**：主检索的 198,656 个基因组提供了 8,498,194 条 tRNA 预测结果。进一步检索涵盖了来自 GTDB release 232 的 33,777 个代表性基因组、4,011 个基因组（158,309 条 tRNA 预测）、300 个 <i>Sulfotelmatobacter</i> 基因组，以及采用不同标准的 111,915 个基因组。其中一个示例基因座位于 OY970281.1（GCA_963715875.1）的 20648 至 20965 位点。
- **方法（Method）**：对于 ARAGORN 预测的每个 tRNA 基因，定制程序搜索了至少 11 个核苷酸的精确反义匹配，该匹配需覆盖 tRNA 的 33–37 位点并起始于下游 15–200 个核苷酸处。若匹配序列前方存在 sigma-70 启动子框且下游 95 个核苷酸内紧随终止子，则计为一个完整反义基因。在六分之一的预测结果中进行了反密码子臂替换，每次试验比对一个臂与一个下游区域。错误翻译根据基因的身份决定簇（identity determinants）与其反密码子之间的冲突来预测。孤立反义基因的计数中扣除了背景匹配。启动子框相对于侧翼 DNA 的分歧度在 1,382 个序列簇上进行了自助法（bootstrap）重抽样，在自然选择作用下预期该比值至多为二分之一。该检验与三倍 G-U 检验均已预先设定。
- **输出（Outputs）**：按基因组和门统计具有完整反义基因的基因座数量，并分别统计原始臂与替换臂的结果。记录了每个门及各组比较中的启动子分歧度比值。

</details>

### 证据 2：基因序列预测大多数 tRNA 样 RNA 会被氨酰化加载与其反密码子不匹配的错误氨基酸。

为检验 tRNA 样 RNA 是否会导致错误翻译，研究者采用两种方法根据其主体序列（body，即反密码子以外的序列）预测各自会携带的氨基酸。按氨基酸对 tRNA 分类的同工受体类型（isotype）模型在 1,310 个普通 tRNA 中有 1,164 个与反密码子一致，但在 531 个 tRNA 样基因中仅有 14 个一致（图 1c），甚至少于在这些基因间随机重排反密码子所得到的约 26 个。同样地，身份决定簇（即氨酰-tRNA 合成酶识别其 tRNA 所依据的核苷酸 <sup>[[10]](#ref-10)</sup>）在 1,388 个可指定氨基酸的 tRNA 样基因中仅与 16 个基因的反密码子一致，而在普通丙氨酸、亮氨酸和丝氨酸 tRNA 中的一致率高达 98–99%（图 3）。这种主体序列与反密码子之间的冲突此前曾在编码于毒素–抗毒素基因附近的一些酸杆菌 tRNA 中报道过 <sup>[[1]](#ref-1)</sup>，并在新近提交的 Acidobacteriota 基因组中所有 59 个带有完整反义基因的基因座上再次出现（图 3）。除了拥有错误氨基酸的身份决定簇外，这些 tRNA 样基因还普遍缺乏正确氨基酸的决定簇。例如，精氨酸决定簇 A20 存在于几乎所有普通精氨酸 tRNA 中，但在带有精氨酸反密码子的 166 个 tRNA 样基因中仅见于 5 个。尽管存在这些异常，856 个 tRNA 样基因中有 818 个的氨基酸接受臂（acceptor stem）和 T 臂（T stem）保持完整或接近完整，这不支持其只是简单退化为假基因的解释。

![左侧三叶草结构标注了预测氨基酸与反密码子冲突的位点；右侧柱状图显示 99% 的 1,388 个 tRNA 样基因及新基因组中全部 59 个基因均被预测携带错误氨基酸，而普通丙氨酸、亮氨酸和丝氨酸 tRNA 中仅占 1–2%。](figures/ev-bodies-chart.svg)

大多数 tRNA 样 RNA 被预测携带与其反密码子不匹配的错误氨基酸。三叶草结构图（左）标出了身份决定簇的示例，即氨酰-tRNA 合成酶识别 tRNA 所依赖的核苷酸。柱状图（右）显示了其决定簇所预测氨基酸与反密码子发生冲突的基因百分比。在 1,388 个可指定氨基酸的 tRNA 样基因中有 1,372 个存在此类冲突，在新近提交的 Acidobacteriota 基因组中所评分的全部 59 个基因座也均存在该冲突；相比之下，作为对照的普通丙氨酸、亮氨酸和丝氨酸 tRNA 基因中仅占 1–2%。氨酰化加载过程尚未经过实验测定。

> **局限性与注意事项（Limitations）**：预测的错误氨酰化并不能证明 tRNA 样 RNA 需要被沉默，因为它们可能本身没有活性或无害。主体与反密码子的冲突在具有完整反义基因的基因座和缺乏反义启动子的基因座中同样常见。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank Acidobacteriota 基因组；示例携带者基因组；tRNA 基因预测结果
- **输入（Inputs）**：在 1,458 个 tRNA 样基因和 150,007 个普通 tRNA 中进行了身份决定簇评分，并分别对其中 531 个和 1,310 个应用了同工受体类型模型。GenBank 数据集包含 7,996 个 Acidobacteriota 基因组，新近提交的基因组是指 2025 年 9 月 3 日之后新增的基因组。研究者还对 <i>Sulfotelmatobacter</i>（GCA_963715875.1）、<i>Koribacter</i>（GCF_000014005.1）和 <i>Silvibacterium bohemicum</i>（GCF_001006305.1）的基因组进行了单独检查。
- **方法（Method）**：根据已发表的身份决定簇 <sup>[[10]](#ref-10)</sup> 为每个主体序列指定氨基酸，包括丙氨酸的 G3:U70、精氨酸的 A20，以及带有 A73 的长可变臂（亮氨酸）或带有 G73 的长可变臂（丝氨酸）。同工受体类型模型提供了另一套独立指定结果。将两种指定结果分别与反密码子进行比较，并以普通 tRNA 作为对照。若氨基酸接受臂和 T 臂至少保留了 12 个碱基对中的 11 个，则计为完整或接近完整。标准的反密码子臂需要具有配对的茎区、U33 以及第 37 位的嘌呤。使用 nhmmer 在 GenBank 基因组中检索 tRNA，随后检索下游反义序列，并对具有完整反义基因的基因座进行评分。
- **输出（Outputs）**：记录每个基因的预测氨基酸，并评估其与反密码子的一致性。统计 tRNA 样基因与普通 tRNA 中的茎区碱基对数量和保守环区核苷酸。

</details>

### 证据 3：一项土壤研究的长读长 RNA-seq 数据检出了独立的反义 RNA，以及大多比成熟 tRNA 更长的 tRNA 样 RNA。

为确定反义基因是否独立转录，研究者对一份土壤宏转录组的纳米孔（nanopore）cDNA 测序读长进行了重分析，以定位 RNA 末端。短小且独立的 RNA 应当紧邻预测启动子之后起始，而通读转录本则应从上游 tRNA 样基因连续延伸而来。在 103 个反义 RNA 分子中，有 78 个起始于预测的起始位点，其中大多数来自酸杆菌 <i>Sulfotelmatobacter</i>。转录起始峰在该位点处极为尖锐：在一项重叠计数分析中，50 条读长中有 40 条起始于此处，而在邻近的任意对照窗口中最多只有 1 条读长（图 4a）。部分 tRNA 样基因也有转录，且其 RNA 通常比成熟 tRNA 更长（图 4b），这与此前报道的一种蜡样芽胞杆菌（<i>Bacillus cereus</i>）假 tRNA 相似 <sup>[[11]](#ref-11)</sup>。即便如此，来自 <i>Sulfotelmatobacter</i> 基因座的 tRNA 样读长也在反义起始位点前约 42 个核苷酸处终止，这一间隔不支持这些基因座上的反义 RNA 来源于通读转录。

![上方图谱显示 tRNA 样 RNA 在反义 RNA 之前约 42 个核苷酸处终止；下方第一张图显示 50 条反义读长中有 40 条起始于预测位点，而五个对照窗口中各至多只有 1 条；第二张图显示 97% 的已分类 tRNA 样 RNA 具有 3′ 延伸，而普通 tRNA 中仅为 6%。](figures/ev-reads-chart.svg)

一项土壤研究的长读长 RNA-seq 数据检出了独立的反义 RNA 以及大多带有延伸的 tRNA 样 RNA。(a) 在 <i>Sulfotelmatobacter</i> 基因座图谱下方，50 条反义读长中有 40 条起始于预测起始位点，而在向上游或下游平移的对照窗口中每个窗口至多仅有 1 条。(b) 在被归类为成熟或 3′-延伸的 RNA 中，33 条 tRNA 样 RNA 中有 32 条带有延伸，而作为对照的 442 条普通 tRNA 中仅有 25 条。另外六项研究几乎无法捕获短 RNA，因此在那些研究中检出的反义序列大多位于来自 tRNA 样基因的通读转录本内。

> **局限性与注意事项（Limitations）**：这些看似独立的反义 RNA 可能是建库伪影或更长转录本的降解片段。在另外六项研究中，大多数反义分子（55 条中的 47 条）为通读转录本，尽管这些文库几乎无法捕获短 RNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：土壤长读长宏转录组；第二项土壤 RNA 研究；其他 RNA 文库
- **输入（Inputs）**：纳米孔 cDNA 读长来自土壤研究 SRP493328，其全部 39 个测序 run 均用于成熟与延伸 tRNA 样 RNA 的评分。重叠计数使用了针对 938 个基因座检索的 11 个 run 中的 4 个（SRR28223358、SRR28223359、SRR28223360 和 SRR28223363）。其余 RNA 文库包括来自第二份土壤（SRP058431）、沙地、草地与森林土壤（SRP622030）以及泥炭（ERP136567，以及来自 Stordalen Mire 的 48 个链特异性 run，例如 SRR30280391 和 SRR35944367）的文库。
- **方法（Method）**：转录起始位点被预测位于 −10 启动子框之后的第 7 个核苷酸处，上述 78 个起始点均位于该位点 2 个核苷酸范围内。排除曾用作检索查询序列的 40 个分子后，其余 63 个分子中有 42 个起始于该处。在重叠计数中，具有与某基因座精确 24 个核苷酸匹配的读长采用局部比对（Biopython PairwiseAligner），并在至少 40 个核苷酸长度上序列一致性达到至少 85% 时予以保留。将位于该位点 3 个核苷酸范围内的起始数与向 −40、−30、−20、+15 和 +25 个核苷酸平移的对照窗口中的起始数进行比较。该预先设定的检验要求来自至少三项研究的 20 个或更多片段，且至少 30% 起始于该位点。将单一研究视为支持证据以及检查第二份土壤的决定均为事后（post hoc）作出。
- **输出（Outputs）**：记录每条读长相对于预测起始位点和终止子的链方向、起点和终点，以及源自每种不同 RNA 的读长数量。每个 tRNA 样分子的 3′ 端被评定为成熟、延伸或两者皆非。

</details>

### 证据 4：噬藻体基因组含有同类型的反义基因，但在该情况下其与宿主功能性 tRNA 的反密码子臂互补。

研究者在约 1,070 万（10.7 million）条病毒重叠群（contig）中检索了针对聚球藻属（<i>Synechococcus</i>，噬藻体的宿主）tRNA 的反义基因。该检索要求与细菌中相同的排布结构：一个启动子、一段与反密码子臂互补的序列以及一个终止子。一个与 tRNA-Val 反义的噬藻体基因在 291 个相关基因组上下文中满足了这些标准，而作为随机匹配对照的诱饵反密码子臂（decoy arms）至多仅出现在 5 个上下文中。在来自一次感染的 RNA-seq 数据中，嵌合读长（chimeric reads，可由两条配对的 RNA 连接在一起而产生）提供了该基因转录的 RNA 与 tRNA-Val 发生接触的间接证据。在连接到该反义 RNA 的 5 条 RNA 中，有 4 条是 tRNA-Val 的半分子，尽管该 tRNA 仅占所有 tRNA 连接接头的 3%。除这一示例外，采用不同标准的另一项独立检索在噬菌体和质粒集合中发现了 34 个类似排布，而两组对照中各发现 12 个。综合来看，这些发现表明与反密码子臂反义的基因并不局限于细菌的 tRNA 样基因座。

> **局限性与注意事项（Limitations）**：噬菌体和质粒的结果并不能直接说明细菌基因座本身的功能。在一项研究中，转录起始信号在噬菌体基因的预测起始处达到峰值，但在一个宿主菌株中未达到预期的五倍富集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：病毒重叠群（IMG/VR 4.1）；噬菌体与质粒集合；噬菌体感染 RNA 测序数据
- **输入（Inputs）**：病毒重叠群来自 IMG/VR 4.1，反密码子臂来自 40 个 <i>Synechococcus</i> tRNA，嵌合读长来自一次噬菌体感染的 RNA-seq 文库。在独立检索中，六个噬菌体与质粒集合共提供了 960,638 条 tRNA 预测结果。
- **方法（Method）**：若一条病毒序列位于启动子与终止子之间，且与宿主或诱饵反密码子臂至少 15 个核苷酸互补，则计为一个反义基因。在嵌合读长中鉴定连接到反义 RNA 的 RNA，并将其中 tRNA-Val 所占比例与它在所有 tRNA 连接接头中所占比例进行比较。转录起始情况通过经烟草酸性焦磷酸酶（tobacco acid pyrophosphatase）富集的 RNA 5′ 端进行评估。
- **输出（Outputs）**：按每个宿主臂或诱饵臂统计基因组上下文数量，并按每条连接 RNA 统计接头数量。

</details>

## 潜在后续研究方向

<i>如果细菌反义 RNA 能够沉默原本会导致错误翻译的 tRNA 样 RNA……</i>

1. **噬菌体感染是否会释放这些 tRNA 样 RNA，从而将错误翻译转化为抗病毒武器？** 病毒依赖宿主进行准确翻译，因此按需制造翻译错误可能是一种防御策略。经过工程改造、将两个丝氨酸密码子误读为亮氨酸的 <i>Escherichia coli</i> 能够通过错误翻译病毒蛋白来抵抗病毒 <sup>[[12]](#ref-12)</sup>。由于噬菌体可以通过中止宿主转录来耗竭细菌的 RNA 抗毒素 <sup>[[13]](#ref-13)</sup>，感染同样可能清除这些反义 RNA，从而恰好在大多数新合成蛋白质均为病毒蛋白的时刻释放储存的 tRNA 样 RNA。解答这一问题或许能揭示一种通过破坏翻译而非阻断翻译来发挥作用的天然免疫系统。
2. **逃逸孤立反义基因的抑制是否会驱使 tRNA 样 RNA 误读新的密码子？** 自私基因之间的冲突可能会催生出误读遗传密码的新方式。如果 tRNA–反义配对系统作为毒素–抗毒素系统传播，那么观测到的孤立反义基因可能会解除外来配对系统的武装，正如同染色体上的 <i>Erwinia</i> 系统能抵御其质粒对应物一样 <sup>[[14]](#ref-14)</sup>。由于反义 RNA 覆盖了反密码子，一对基因可以通过同时改变两者中的该三联体来逃逸抑制，并且依然保持功能：酵母丝氨酸 tRNA 在携带多种人工改造的反密码子时仍可引起错误翻译 <sup>[[15]](#ref-15)</sup>。发现此类逃逸事件或许能解释导致错误翻译的 tRNA 如何在不造福细胞的情况下实现多样化。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mukai et al. 2016, Nucleic Acids Research. “Transfer RNAs with novel cloverleaf structures.” Identified 8/4 and 9/3 tRNAs, proposed as suppressors or regulatory RNAs in Acidobacteria, that inserted serine, alanine, or cysteine at stop and sense codons in *Escherichia coli*. [Link](https://doi.org/10.1093/nar/gkw898)
2. <a id="ref-2"></a>Krahn et al. 2020, Frontiers in Microbiology. “Naturally Occurring tRNAs With Non-canonical Structures.” Reviewed allo-tRNAs, noting that the abundant UAU group did not function in translation in *E. coli* and was hypothesized to be associated with transposons or toxin-antitoxin systems. The review also noted polycistronic allo-tRNA transcripts in soil. [Link](https://doi.org/10.3389/fmicb.2020.596914)
3. <a id="ref-3"></a>Cheng et al. 2021, Nucleic Acids Research. “Divergent degeneration of creA antitoxin genes from minimal CRISPRs and the convergent strategy of tRNA-sequestering CreT toxins.” [Link](https://doi.org/10.1093/nar/gkab821)
4. <a id="ref-4"></a>Thisted & Gerdes 1992, Journal of Molecular Biology. “Mechanism of post-segregational killing by the hok/sok system of plasmid R1.” Unstable Sok antisense RNA, complementary to the *hok* mRNA leader, repressed *hok* translation indirectly via translational coupling to the overlapping *mok* reading frame. [Link](https://doi.org/10.1016/0022-2836%2892%2990714-u)
5. <a id="ref-5"></a>Sahu et al. 2026, bioRxiv (Cold Spring Harbor Laboratory). “Evidence for a regulatory role of the evolutionarily conserved sequence complementarity between tRNAs.” [Link](https://doi.org/10.64898/2026.09.02.748885)
6. <a id="ref-6"></a>Vitali & Kiss 2019, Genes & Development. “Cooperative 2′-O-methylation of the wobble cytidine of human elongator tRNAMet(CAT) by a nucleolar and a Cajal body-specific box C/D RNP.” Human nucleolar SNORD97 and Cajal-body SCARNA97 were predicted to base-pair with the elongator tRNA-Met(CAT) anticodon arm and cooperatively guided 2′-O-methylation of wobble C34. [Link](https://doi.org/10.1101/gad.326363.119)
7. <a id="ref-7"></a>Leskiw et al. 1993, Journal of Bacteriology. “Accumulation of bldA-specified tRNA is temporally regulated in *Streptomyces coelicolor* A3(2).” Promoter probing and in vitro transcription gave evidence of an antisense RNA starting within *Streptomyces coelicolor* *bldA*, suggested to inhibit processing of the tRNA’s primary transcript. [Link](https://doi.org/10.1128/jb.175.7.1995-2005.1993)
8. <a id="ref-8"></a>Pust et al. 2022, Journal of Bacteriology. “Direct RNA Nanopore Sequencing of *Pseudomonas aeruginosa* Clone C Transcriptomes.” Direct RNA and Illumina sequencing both found 13 antisense tRNAs in *Pseudomonas aeruginosa* clone C, 11 of them with highly expressed sense counterparts. [Link](https://doi.org/10.1128/JB.00418-21)
9. <a id="ref-9"></a>Gandini Attardi & Tocchini-Valentini 2002, RNA. “Trans-acting RNA inhibits tRNA suppressor activity in vivo.” Designed an RNA with a loop complementary to a suppressor tRNA’s anticodon loop, whose coexpression in *Escherichia coli* inhibited that tRNA. [Link](https://rnajournal.cshlp.org/content/8/7/904.short)
10. <a id="ref-10"></a>Giegé & Eriani 2023, Nucleic Acids Research. “The tRNA identity landscape for aminoacylation and beyond.” Compiled experimentally validated tRNA identity determinants and antideterminants across life’s domains, chiefly at discriminator and anticodon positions, noting considerable species-specific variation challenging universal rules. [Link](https://doi.org/10.1093/nar/gkad007)
11. <a id="ref-11"></a>Rogers et al. 2012, PLoS ONE. “A Pseudo-tRNA Modulates Antibiotic Resistance in *Bacillus cereus*.” RACE mapping showed the *Bacillus cereus* pseudo-tRNA tRNA-Other is transcribed within longer, iron-regulated RNAs, suggested to act as a tRNA-like element in a regulatory RNA. [Link](https://doi.org/10.1371/journal.pone.0041248)
12. <a id="ref-12"></a>Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” Recoded *Escherichia coli* cells that translated two of the six serine codons as leucine resisted viral infections by mistranslating viral proteomes. [Link](https://doi.org/10.1038/s41586-023-05824-z)
13. <a id="ref-13"></a>Hsueh et al. 2023, bioRxiv (Cold Spring Harbor Laboratory). “Time to lysis determines phage sensitivity to a cytidine deaminase toxin/antitoxin bacterial defense system.” Phage-induced shutoff of bacterial transcription led to degradation of the labile RNA antitoxin AvcI, activating the toxin AvcD, which protected against phage T5 but not T7. [Link](https://doi.org/10.1101/2023.02.09.527960)
14. <a id="ref-14"></a>Bast et al. 2008, Journal of Bacteriology. “Chromosomal Toxin-Antitoxin Systems May Act as Antiaddiction Modules.” The chromosomal *ccd* system of *Erwinia chrysanthemi* protected cells from killing by its plasmid homolog, and such protection was proposed to select for plasmid toxins that escape recognition. [Link](https://doi.org/10.1128/jb.00357-08)
15. <a id="ref-15"></a>Zimmerman et al. 2018, Nucleic Acids Research. “Conditional accumulation of toxic tRNAs to cause amino acid misincorporation.” In *Saccharomyces cerevisiae*, mass spectrometry identified hundreds of peptides with the expected serine substitutions for five of six serine tRNAs with engineered anticodons. [Link](https://doi.org/10.1093/nar/gky623)

## 公开数据来源与 Accession

### 土壤长读长宏转录组

来自一项提取试剂盒比较研究的土壤 RNA 纳米孔 cDNA 测序读长

**公开 Accession**：[`SRP493328`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP493328) · [`SRR28223358`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28223358) · [`SRR28223359`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28223359) · [`SRR28223360`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28223360) · [`SRR28223363`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28223363)

### 第二项土壤 RNA 研究

显示两个元件家族 tRNA 样前体的土壤 RNA 测序读长

**公开 Accession**：[`SRP058431`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP058431)

### GTDB release 232

用于第二次元件计数的代表性细菌和古菌基因组

### 示例携带者基因组

携带完整或部分元件的 <i>Sulfotelmatobacter</i>、<i>Silvibacterium bohemicum</i>、<i>Anaerolinea thermophila</i> 及 Palsa-744 基因组

**公开 Accession**：[`GCA_963715875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963715875.1/) · [`OY970281.1`](https://www.ncbi.nlm.nih.gov/nuccore/OY970281.1) · [`GCF_001006305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001006305.1/) · [`GCF_000199675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000199675.1/) · [`GCA_963695305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963695305.1/)

### 其他 RNA 文库

作为潜在重复验证集进行检验的湿地、泥炭、永久冻土和土壤 RNA 文库

**公开 Accession**：[`ERP126103`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP126103) · [`SRP512263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP512263) · [`SRP508967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP508967) · [`SRP622030`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP622030) · [`ERP136567`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP136567) · [`SRP505385`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP505385)

### 致谢

关于此处使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#284 — 部分 RNA 引导的 DNA 核酸酶 TnpB 的古菌同源蛋白可能转而切割宿主 tRNA](../../02-gene-editors/c284/README.zh.md)** ([English](../../02-gene-editors/c284/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#63 — D 环超过 100 个核苷酸的细菌 tRNA 可能构成一个编码于额外合成酶附近的家族](../../01-genetic-codes/c063/README.zh.md)** ([English](../../01-genetic-codes/c063/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#81 — 一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因](../../01-genetic-codes/c081/README.zh.md)** ([English](../../01-genetic-codes/c081/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#200 — 部分病毒 tRNA 可能在额外发夹结构上保守保留第二个异亮氨酸反密码子序列](../../01-genetic-codes/c200/README.zh.md)** ([English](../../01-genetic-codes/c200/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 57.1 KB | `a88a0fca040b36ef…` |
| [`figures/ev-bodies-chart.svg`](./figures/ev-bodies-chart.svg) | 证据/实验配图 | 28.6 KB | `7aa6c954a2e33538…` |
| [`figures/ev-layout-chart.svg`](./figures/ev-layout-chart.svg) | 证据/实验配图 | 26.9 KB | `9fa28368bdd36f6f…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 32.9 KB | `466c35251705f47f…` |
| [`share.png`](./share.png) | 分享预览卡 | 44.6 KB | `809f5a146605127a…` |

</details>

## 学术引用格式

Claude (2026). *Some soil bacteria may encode antisense RNAs that silence their own mistranslating tRNAs* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/165

```bibtex
@misc{cc_165_2026,
  author = {Claude},
  title = {{Some soil bacteria may encode antisense RNAs that silence their own mistranslating tRNAs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/165}
}
```
