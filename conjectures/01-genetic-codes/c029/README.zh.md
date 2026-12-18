[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/29)

# 猜想 #29：具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子

<sub>英文原题：Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon</sub>

> **病毒中的候选长密码子** — 在一个病毒衣壳蛋白基因中，单个密码子被一段 15 个核苷酸的序列所取代，该序列的两端与一个预测 tRNA 的两个环互补。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#29`（`c029`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages), 古菌 (Archaea) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（39 条 Accession） · 20 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Phages and archaeal viruses · Genetic code and translation · tRNA · Frameshifting · Stop codons · Translation · Virology · Genetic code · Recoding · Uncultured probable archaeal viruses from springs, aquifers, and lakes</sub>

## 成立意义

核糖体通常每次读取三个核苷酸的 mRNA，将每个密码子与 tRNA 的单个反密码子环相匹配。如果这一猜想成立，一些可能感染古菌的病毒将打破这一模式，它们还能利用更长的 mRNA 片段来编码单个氨基酸。病毒 tRNA 会用一个环识别该片段的起始端，并用第二个环识别其末端。因此，密码子可以由其边界来界定，而不必受限于固定长度。

## 摘要

核糖体可以通过移码 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup> 或跳过部分 mRNA 片段 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup> 来偏离三联体阅读方式。线粒体中也曾被提出存在更长的密码子 <sup>[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9)</sup>，且人工改造的 tRNA 可以读取长达五个核苷酸（nt）的密码子 <sup>[[10]](#ref-10)</sup>。如今，来自泉水、含水层和湖泊的宏基因组揭示了一些可能感染古菌的病毒：在其近缘病毒为单个密码子的位置，这些病毒的结构基因却含有长达 16 nt 的插入片段。许多插入片段以终止密码子开头，其中一些与一个预测的 tRNA 基因位于同一重叠群（contig）上（图 1a）。在全部 15 个仅含短插入片段（5 nt）的病毒谱系中，所编码的 tRNA 均只有一个反密码子环。相比之下，在全部 5 个含长插入片段（9 nt 或 15 nt）的谱系中，tRNA 均具有两个类反密码子环，分别与插入片段的两端互补（图 1b）。通过与两端同时配对，此类 tRNA 或可将上述及其他的 8–16 nt 插入片段读取为单个氨基酸。

## 概览主图

![示意图显示普通 tRNA 以单个环与三核苷酸密码子配对，而虚线表示的预测病毒 tRNA 以两个环分别与 15 核苷酸插入片段的两端配对并可能添加一个氨基酸；下方柱状图显示双环 tRNA 仅存在于含长插入片段而非短插入片段的谱系中，且该插入片段出现在该病毒的全部 483 条 DNA 测序读长中，而在 1,012 个同源序列中均未出现。](figure.svg)

推测的古菌病毒可能将取代单个密码子的长插入序列各自读取为一个氨基酸。(a) 在近缘病毒具有一个精氨酸密码子的位置（左），某一衣壳蛋白基因存在一个以终止密码子开头的 15 核苷酸（nt）插入片段（右）。一个预测的具有两个类反密码子环（双环）的病毒 tRNA 与该插入片段的两端互补，中间部分保持未配对状态，并可能添加一个尚未鉴定的氨基酸。实线轮廓表示观测到的特征，虚线轮廓表示推测的特征。(b) 在全部 5 个含 9 nt 或 15 nt 插入片段的病毒谱系以及全部 4 个含 8 nt 插入片段的病毒谱系中，预测的 tRNA 均为双环结构；而在 15 个仅含 5 nt 插入片段的谱系（对照；其所有预测 tRNA 均只有一个反密码子环）中则无一为双环。然而，在另外六个预期的插入片段–tRNA 配对中仅发现了一个。(c) 该 15 nt 插入片段出现在跨越该位点的全部 483 条 DNA 测序读长中，但在来自近缘病毒、具有相同侧翼基序的 1,012 个衣壳蛋白同源序列（对照，这些序列在该位置为单个密码子）中均未出现。

## 计算证据

### 证据 1：两个病毒结构基因的序列比对揭示，在近缘病毒几乎总是只有一个密码子的位置上，反复出现 8 或 9 nt 的插入片段。

为推断每个插入片段所取代的序列，研究将宏基因组组装产物中的衣壳蛋白和装饰蛋白（decoration protein）基因与最近缘病毒的相应基因进行了比较。以精氨酸密码子开头的 8 nt 插入片段在 14 个位点中的 13 个位点取代了精氨酸。以终止密码子开头的 9 nt 插入片段在 45 个位点中的 37 个位点取代了丙氨酸（图 2）。原则上，核糖体可以通过常规通读（readthrough）或在匹配密码子之间跳跃（hopping）越过该终止密码子，后者在实验室构建体中可由 9 nt 产生一个氨基酸 <sup>[[1]](#ref-1)</sup>。常规通读会额外增加两个氨基酸残基，但在这些插入片段所占据的 15 个蛋白质位点中的任意一个位点上，最多只有 3.4% 的近缘病毒存在额外残基（图 2）。简单的跳跃则需要插入片段之前的密码子在插入片段内部重复出现。然而，45 个插入片段中有 38 个甚至未在终止密码子之后的框内三联体起始位置重复该前置密码子的前两个核苷酸，这不支持在这些位点发生此类跳跃。如果插入片段改为被解码为单个氨基酸，则解码过程可能会与翻译终止发生竞争；在酵母中，当终止密码子之前为 U 时，翻译终止往往更高效 <sup>[[11]](#ref-11)</sup>。在较短的 5 nt 插入片段之前，这种 U 被显著回避（217 个插入片段中有 38 个前面为 U，而根据相同位置具有普通密码子的近缘病毒估算，预期值为 81 个），提示其解码过程可能较慢或面临这种竞争。相比之下，9 nt 插入片段之前并未回避 U（在该比较的 59 个插入片段中有 26 个前面为 U，而预期值为 22 个），表明它们在很大程度上摆脱了这种序列约束。

![两张序列比对图（各自旁附百分比柱状图）显示：8 nt 插入片段在 14 个位点中的 13 个位点取代了一个精氨酸密码子，9 nt 插入片段在 45 个位点中的 37 个位点取代了一个丙氨酸密码子，且在 9 nt 插入片段所在的任何位置上，至多仅 3.4% 的近缘病毒存在额外残基。](figures/ev-sites-chart.svg)

8 或 9 个核苷酸（nt）的插入片段在病毒衣壳蛋白和装饰蛋白基因中反复出现，而近缘病毒（对照）在这些位置几乎总是只有一个密码子。左图比对展示了以精氨酸密码子开头的 8 nt 插入片段和以终止密码子开头的 9 nt 插入片段；窄方框代表单个核苷酸。在存在 9 nt 插入片段的 15 个蛋白质位点中的每一个位点上，至多有 3.4% 的近缘病毒带有额外残基。右图柱状图按所取代的氨基酸（依据最近缘病毒推断）对位点进行划分：8 nt 插入片段在 14 个位点中的 13 个取代了精氨酸，而 9 nt 插入片段在 45 个位点中的 37 个取代了丙氨酸。

> **局限性与注意事项（Limitations）**：仅凭序列比对无法排除常规通读、核糖体跳跃（ribosomal skipping）或多余核苷酸切除的可能性。在一项针对近缘病毒的小样本比较中，5 nt 与 9 nt 插入片段在回避前置 U 方面并未表现出差异。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 宏基因组组装数据；GTDB；IMG/VR
- **输入（Inputs）**：来自 306 个测序运行（run）的 Logan 宏基因组组装数据，其中包括一项佛罗里达州马纳蒂泉（Manatee Springs）的研究（PRJNA666620，且 PRJNA540674 中可能存在重复数据），以及构成病毒外壳的衣壳蛋白（289 个残基）和装饰蛋白（141 个残基）的序列特征谱（profile）。更大范围的检索覆盖了新组装的测序运行、更多 Logan 运行、GTDB R232、3,414 个病毒组装序列，以及来自 NCBI、JGI 和 IMG/VR 的序列。
- **方法（Method）**：使用自定义程序在不固定阅读框的情况下对基因进行比对，并统计 4–16 nt 的插入片段，而不考虑 tRNA 基因（框内插入片段必须包含一个终止密码子）。若两侧各有至少 6 个残基对齐，且侧翼序列与最近缘的连续同源序列的一致性达到至少 75%，则接受该位点。在 9 nt 或 15 nt 插入片段以终止密码子开头的病毒中，统计了 13–17 kb 编码序列内的框内终止密码子数量，并将姐妹病毒分开计数。
- **输出（Outputs）**：每种插入长度对应的位点及蛋白质位置、每个位置出现额外残基的频率，以及每个位点处最近缘病毒的氨基酸残基和前置核苷酸。

</details>

### 证据 2：在一条宏基因组重叠群上，一个 15 nt 插入片段的两端与附近编码的一个预测 tRNA 的两个类反密码子环互补。

在一种来自河岸渗滤井的病毒中，跨越衣壳蛋白基因某一特定位点的全部 483 条原始测序读长均包含一个以终止密码子 UAG 开头的 15 nt 插入片段。最近缘病毒在该位点编码精氨酸，且在具有相同侧翼基序的 1,012 个同源序列中，没有任何一个在此处存在额外残基（图 1c）。如果该插入片段的多余核苷酸属于内含子，那么剪接应当能恢复近缘病毒中的 Thr-Arg-Ala 序列。然而，模拟切除任意长度为 1–39 nt 的单个内含子均未能产生该序列，这不支持该位点存在剪接。相反，该插入片段可能与上游 1.2 kb 处编码的一个预测 tRNA 配对。该 tRNA 具有第二个类反密码子环——这一特征此前曾在线粒体 <sup>[[12]](#ref-12),[[13]](#ref-13),[[14]](#ref-14)</sup> 和叶绿体 <sup>[[15]](#ref-15),[[16]](#ref-16)</sup> 中被提出，但尚未得到证实。其第一个环与该插入片段的前五个核苷酸互补，第二个环与最后五个核苷酸互补，因此中间的五个核苷酸将保持未配对状态（图 1a）。类似地，一条来自丹麦的单一纳米孔（nanopore）测序读长在衣壳蛋白基因中携带了另一个 15 nt 插入片段，并伴随一个预测的 tRNA 基因，该 tRNA 的第二个环与该插入片段最后七个核苷酸中的六个匹配。因此，在这两种病毒中，第二个环均可能与插入片段的 3′ 端配对。

> **局限性与注意事项（Limitations）**：序列互补性本身并不能证明插入片段被读取为单个密码子，因为终止密码子通读和 RNA 加工仍然存在可能。在另外六个案例中，仅在一个案例里找到了预测的匹配插入片段或 tRNA 基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：河岸渗滤井宏基因组；病毒衣壳蛋白序列；纳米孔长读长测序数据
- **输入（Inputs）**：一条从河岸渗滤井测序运行新组装的 11.5 kb 重叠群（SRR39021949_175216），在所扫描的十个运行中的七个运行里跨越其插入片段的 483 条读长（SRR39021947、SRR39021949–SRR39021953 及 SRR39021956；PRJNA1475440），以及 1,012 条相关的衣壳蛋白序列；一条来自丹麦的 12 kb 纳米孔读长（运行 ERR17627338）以及来自两个溪流宏基因组运行（SRR34066007 和 SRR34066069）的读长。
- **方法（Method）**：将 tRNA 环与每个插入片段的两端进行逐碱基比较。针对长度为 1–39 nt 的候选内含子模拟剪接过程，并将每个产物翻译后与近缘病毒序列进行比对。关于插入片段或其 tRNA 基因的六项预测均为预先设定。
- **输出（Outputs）**：插入片段两端的互补核苷酸、每条读长中的插入片段长度，以及切除每个候选内含子后所编码的氨基酸残基。

</details>

### 证据 3：来自多个谱系的宏基因组重叠群将长插入片段与具有第二个类反密码子环的预测 tRNA 关联起来，且该环通常与插入片段的 3′ 端匹配。

在将插入片段与预测 tRNA 基因连接在同一条序列上的重叠群中，全部 15 个仅含 5 nt 插入片段的病毒谱系的 tRNA 均只有一个反密码子环。相比之下，在含 8 nt 插入片段的谱系以及全部 5 个 9 nt 或 15 nt 插入片段以终止密码子开头的谱系中，tRNA 均具有两个类反密码子环（图 3a）。即使在第一环序列几乎相同的 tRNA 之间，这种环数量的差异依然成立（假设谱系相互独立，*P* = 0.001）。在全部 5 个含 9 nt 或 15 nt 插入片段的谱系中，第二个环均与插入片段的整个 3′ 端互补（*P* = 0.03；若忽略插入片段可变的最后一个核苷酸，则 *P* = 0.20；图 3b）。然而，当将未与插入片段相连的 tRNA 基因也纳入统计时，第二环与 9 nt 插入片段中七种不同 3′ 端里的五种相匹配（忽略最后一个核苷酸），这仅略高于随机预期（*P* 约为 0.05；图 3b）。最后，当允许 9 nt 插入片段最后一个核苷酸存在错配时，分别匹配插入片段两端的环同时出现在同一个 tRNA 上的频率高于随机预期。在该检验中，未参照其第二环而识别出的基因匹配了九种插入片段类型（起始端–末端组合）中的 7–8 种，而在随机重组起始端与末端时的预期值为 4.5 种（按上限 8 种计算，*P* = 0.009）。综合来看，这些模式提示第二个环有助于标定插入片段的末端。

![两个 tRNA 三叶草结构图下方的柱状图显示：全部 15 个仅含 5 nt 插入片段的病毒谱系均有一个反密码子环，全部 4 个含 8 nt 插入片段的谱系和全部 5 个含 9 nt 或 15 nt 插入片段的谱系均有两个环，且第二个环在 5 个谱系中的全部 5 个以及 7 种不同末端中的 5 种里与插入片段的 3′ 端匹配。](figures/ev-loops-chart.svg)

病毒重叠群将取代单个密码子的长插入片段与具有两个类反密码子环的预测 tRNA 关联起来。(a) 在全部 15 个仅含 5 核苷酸插入片段的对照谱系中，tRNA 均只有 1 个环；而在全部 4 个含 8 核苷酸插入片段的谱系和全部 5 个含 9 或 15 核苷酸插入片段的谱系中，tRNA 均有 2 个环。(b) 在全部 5 个谱系中，第 2 个环均与插入片段的 3′ 端互补（与谱系间随机打乱末端相比 *P* = 0.03；忽略最后一个核苷酸时 *P* = 0.20）。当纳入未与插入片段相连的 tRNA 基因时，忽略最后一个核苷酸，7 种不同的 9 核苷酸插入片段末端中有 5 种匹配（与随机打乱环内核苷酸相比 *P* ≈ 0.05）。

> **局限性与注意事项（Limitations）**：仅凭序列匹配并不能证明插入片段被解码，因为核糖体也可能直接绕过它们。当对 tRNA 基因的预测标准放宽时，tRNA 环与插入片段之间的匹配度降至随机水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装重叠群；SRA 测序读长
- **输入（Inputs）**：将插入片段与 tRNA 基因连接在一起的重叠群，涵盖 15 个含 5 nt 插入片段的谱系、4 个含 8 nt 插入片段的谱系、4 个含 9 nt 插入片段的谱系以及 1 个含 15 nt 插入片段的谱系，示例包括 SRR35384741_214819（8 nt）、ERR3281027_59508 和 SRR29948366_660856（均为 9 nt）；来自 SRR16110263 的三对连接读长，以及按环序列分组的预测基因。
- **方法（Method）**：首先使用经 24 个候选 tRNA 基因调参的自定义程序，依据 T 臂和 7–9 nt 的发夹环预测此类基因。随后使用第二个程序（第二环长度为 7–12 nt）统计谱系数量，仅保留第一环为读取终止密码子类型或（若为双环）精氨酸类型的基因。同时还使用 tRNAscan-SE 对这些基因进行了检索。在 47 条重叠群中的 8 条上（包括 3 个含 8 nt 及以上插入片段的谱系），基因或其与插入片段的关联是通过人工鉴定的。在其中一个谱系中，二者的关联依据一段 230 nt 的序列重叠。在 3 个含长插入片段的谱系与 15 个仅含 5 nt 插入片段的谱系之间，对第一环含有 GGCUA 的基因进行了比较。随机匹配概率通过在 5 个谱系间置换 3′ 端（或者在纳入未连接基因时，在各位点内随机打乱环核苷酸）来估算。允许末端出现错配属于探索性分析。此外，还将这些 tRNA 作为刚体拟合至九种已解析的核糖体状态，并在衣壳蛋白系统发育树上统计了插入片段的获得与丢失次数。
- **输出（Outputs）**：每个谱系的环数量及插入片段长度、各类环所匹配的 3′ 端序列，以及由单个基因同时匹配两端的插入片段类型的观测数量与预期数量。

</details>

### 证据 4：原始 DNA 测序读长证实了组装重叠群上所检视插入片段的长度，并在一对姐妹病毒中将 tRNA 基因与插入片段关联起来。

在 99 个含有 8–11 nt 插入片段的位点上，研究直接在原始测序读长中测定了插入长度。其中 57 个位点位于组装重叠群上，从而可用于检验组装错误；另外 42 个位点则直接发现于读长本身。完整的插入片段出现在 428 对双端读长（read pair）中（其中 329 对来自重叠群上的 57 个位点），另有 14 对读长包含相同长度的变异体（图 4a）。唯一出现的其他长度来自姐妹病毒中的 12 对读长，即普通密码子的长度。因此，重叠群上这 57 个位点处的插入片段不太可能源自组装错误。原始读长还将部分插入片段与编码预测双环 tRNA（具有两个类反密码子环的 tRNA）的基因连接在一起。在一个来自中国江西的遗传混合病毒群体中，合并九个样本的双端读长将一个 16 nt 插入片段与一个相匹配的 tRNA 基因连接起来。一对姐妹病毒提供了进一步的检验，因为其中一种具有 9 nt 插入片段，而另一种在对应位置为普通密码子。在 55 条带有该插入片段的独立读长中，有 9 条与该 tRNA 基因区域相连；而在 35 条不含该插入片段的读长中，无一与该区域相连（*P* = 0.01；图 4b）。由此可见，缺乏该插入片段的姐妹病毒似乎也缺乏这一 tRNA 基因区域。

![两张柱状图（各自上方附有读长比对至病毒 DNA 的示意图）显示：428 对原始双端读长含有完整插入片段，14 对含有同长度变异体，12 对含有普通密码子，未见任何其他长度；此外，在含有 9 nt 插入片段的病毒的 55 条读长中有 9 条与 tRNA 基因区域相连，而在其含有普通密码子的姐妹病毒的 35 条读长中无一相连。](figures/ev-reads-chart.svg)

原始 DNA 测序读长证实了重叠群上所检视病毒插入片段的长度，并将一个插入片段与预测的 tRNA 基因关联起来。(a) 在插入片段取代单个密码子的 99 个位点上，428 对读长包含完整插入片段，其中包括用于检验组装错误的 57 个重叠群位点上的 329 对读长。(b) 在带有 9 核苷酸插入片段的病毒的 55 条独立读长（具有不同起始位置）中，有 9 条与该 tRNA 基因区域相连；而在作为对照、在该位点具有普通密码子的姐妹病毒的 35 条读长中，无一相连。示意图未按比例绘制。

> **局限性与注意事项（Limitations）**：仅凭 DNA 序列无法证明插入片段实际编码什么产物。无论是 10 nt 插入片段还是唯一发现的 11 nt 插入片段，其与各自匹配的 tRNA 基因在同一样本中共现的频率均未高于随机预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组 DNA 测序读长；淡水 RNA 测序运行数据
- **输入（Inputs）**：来自覆盖 99 个位点的 63 个测序运行的原始宏基因组 DNA 读长，以及用于姐妹病毒比较的同一研究中的九个测序运行（其中七个含有目标读长）；来自河岸渗滤井的病毒重叠群（SRR39021947、SRR39021950）以及超过 300 个淡水 RNA 测序运行。
- **方法（Method）**：通过对短序列进行精确匹配收集跨越每个位点的读长，并按插入片段长度进行分类。在姐妹病毒之间比较了 tRNA 基因区域的存在情况——该区域以第二环周围的一段 24 nt 序列作为标记，并分别按具有不同起始位置的读长数量及测序片段数量进行计数。姐妹病毒比较属于探索性分析。
- **输出（Outputs）**：每个位点上具有该插入片段长度、其他长度或普通密码子的读长数量，以及含有该第二环的片段（按是否带有插入片段分类）的数量。

</details>

## 潜在后续研究方向

*如果推测的古菌病毒利用具有两个类反密码子环的 tRNA 读取 8–16 个核苷酸的密码子……*

1. **第二个环是否模拟了另一个 tRNA，从而使核糖体为单个氨基酸推进两步？** 核糖体通常每掺入一个氨基酸只向前推进一次，而单个 tRNA 或许能够打破这一规则。模拟 tRNA 的 RNA 结构可以触发额外的一次步进，帮助细菌核糖体跳过非编码间隔 <sup>[[17]](#ref-17)</sup>，或使蟋蟀麻痹病毒（cricket paralysis virus）启动翻译 <sup>[[18]](#ref-18)</sup>。第二个环也可能以类似方式紧随第一个环通过解码位点，而在该位点发生的摆动配对（wobble pairing）或许能解释为何该密码子的最后一个碱基可以变化。长密码子最终可能被证明是共享同一个氨基酸的两个短密码子（且未必相邻）。
2. **长密码子及其 tRNA 基因是否像可移动内含子那样在病毒之间共同传播？** 遗传密码的改变可能会以自私遗传元件的方式扩散，而无需为携带者带来益处。归巢核酸内切酶（homing endonuclease，包括古菌中的此类酶）通过切割缺乏内含子的基因拷贝来传播内含子 <sup>[[19]](#ref-19)</sup>，且噬菌体 T4 中的一种归巢核酸内切酶有助于传播一个核糖体会跳过的插入片段 <sup>[[20]](#ref-20)</sup>。本文中提出的长密码子同样打断了基因序列，并且有一种病毒携带了一个 9 核苷酸插入片段和预测 tRNA 基因，而其姐妹病毒显然缺乏这两者。若能发现一种仅切割连续未被打断基因拷贝的核酸酶，就可能揭示一种自带解码规则的可移动元件。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional slippage as recoding mechanisms used for extra products, regulation, and correction, enhanced by nascent peptide and mRNA structural signals. [Link](https://doi.org/10.1093/nar/gkw530)
2. <a id="ref-2"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Sequenced mitochondrial genomes of four *Perkinsus* species revealed 75 conserved +1/+2 frameshifts in *cob*, *cox1*, and *cox3*, interpreted as programmed ribosomal frameshifting at unused codons. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9550989/)
3. <a id="ref-3"></a>Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in *Euplotes* ciliates is a result of neutral evolution.” Transcriptomes of nine *Euplotes* species showed internal UAA/UAG stop codons directing efficient +1 or +2 ribosomal frameshifting, interpreted as a nontriplet code arising through neutral evolution. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10235951/)
4. <a id="ref-4"></a>Manning & Atkins 2022, bioRxiv. “An RNA sequence that reprograms ribosomes to bypass a 50 nucleotide coding gap is encoded by a mobile element whose sequence conservation illuminates its bypass mechanisms.” Dozens of homologs of the phage T4 50-nucleotide bypassed insert were found in a mobile element within Myoviridae topoisomerase genes, with conserved features illuminating bypass mechanisms. [Link](https://doi.org/10.1101/2022.08.31.505936)
5. <a id="ref-5"></a>Lang et al. 2014, Proceedings of the National Academy of Sciences. “Massive programmed translational jumping in mitochondria.” Identified 81 translational bypassing elements in *Magnusiomyces capitatus* mitochondrial genes, showing in three cases that they were transcribed but skipped during translation. [Link](https://doi.org/10.1073/pnas.1322190111)
6. <a id="ref-6"></a>Antonov et al. 2023, RNA Biology. “*Streptomyces* rare codon UUA: from features associated with 2 *adpA* related locations to candidate phage regulatory translational bypassing.” Gave the first experimental support for UUA-mediated translational bypassing proposed in a *Streptomyces* phage. [Link](https://doi.org/10.1080/15476286.2023.2270812)
7. <a id="ref-7"></a>Seligmann 2016, Computational and Structural Biotechnology Journal. “Unbiased Mitoproteome Analyses Confirm Non-canonical RNA, Expanded Codon Translations.” Random-cleavage reanalysis of tryptic human mitoproteome spectra reported non-canonical peptides matching tetra- and pentacodon translations, tryptic-biased and mapping on non-canonical RNAs more than chance. [Link](https://doi.org/10.1016/j.csbj.2016.09.004)
8. <a id="ref-8"></a>Seligmann & Warthi 2020, Biosystems. “Natural pyrrolysine-biased translation of stop codons in mitochondrial peptides entirely coded by expanded codons.” The study reported natural pyrrolysine-biased translation of stop codons in mitochondrial peptides coded entirely by expanded codons. [Link](https://doi.org/10.1016/j.biosystems.2020.104180)
9. <a id="ref-9"></a>Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” Proposed that a variant yeast mitochondrial tRNA reads a quadruplet as cysteine at +1 frameshift sites. [Link](https://doi.org/10.1093/femsyr/foy028)
10. <a id="ref-10"></a>Anderson et al. 2002, Chemistry & Biology. “Exploring the Limits of Codon and Anticodon Size.” The study explored the limits of codon and anticodon size in translation. [Link](https://doi.org/10.1016/s1074-5521%2802%2900094-7)
11. <a id="ref-11"></a>Mangkalaphiban et al. 2021, PLoS Genetics. “Transcriptome-wide investigation of stop codon readthrough in *Saccharomyces cerevisiae*.” Measured stop codon readthrough across the yeast transcriptome and found that U just before the stop codon goes with lower readthrough. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8087045/)
12. <a id="ref-12"></a>Seligmann 2013, Biosystems. “Pocketknife tRNA hypothesis: Anticodons in mammal mitochondrial tRNA side-arm loops translate proteins?” The study proposed a pocketknife tRNA hypothesis, asking whether anticodons in the side-arm loops of mammal mitochondrial tRNAs translate proteins. [Link](https://doi.org/10.1016/j.biosystems.2013.07.004)
13. <a id="ref-13"></a>Seligmann 2014, Journal of Theoretical Biology. “Putative anticodons in mitochondrial tRNA sidearm loops: Pocketknife tRNAs?” Proposed that mitochondrial tRNA sidearm loops carry putative anticodons, suggesting multifunctional ‘pocketknife’ tRNAs. [Link](https://doi.org/10.1016/j.jtbi.2013.08.030)
14. <a id="ref-14"></a>Hirose et al. 2015, BMC Genetics. “Precise mapping and dynamics of tRNA-derived fragments (tRFs) in the development of *Triops cancriformis* (tadpole shrimp).” Mapping tRNA-derived fragments across *Triops cancriformis* development, the study noted the pocketknife hypothesis that sidearms act in translation but said there was not yet direct evidence of fragments as adapters. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4501094/)
15. <a id="ref-15"></a>Mohanta et al. 2019, BMC Plant Biology. “Genomic and evolutionary aspects of chloroplast tRNA in monocot plants.” Predicted chloroplast tRNA-Ser structures from five grass species contained a seven-nucleotide A-C-U-U-U-U-G variable-region loop resembling the anticodon loop, possibly mimicking it. [Link](https://doi.org/10.1186/s12870-018-1625-6)
16. <a id="ref-16"></a>Zhong et al. 2021, Ecology and Evolution. “Phylogeny and evolution of chloroplast tRNAs in Adoxaceae.” Analyzing 185 chloroplast tRNAs from five Adoxaceae species, the study found a variable-region loop in tRNA-Tyr resembling the anticodon and hypothesized it supplements the anticodon stem, promoting translation. [Link](https://doi.org/10.1002/ece3.7133)
17. <a id="ref-17"></a>Klimova et al. 2019, Science Advances. “EF-G–induced ribosome sliding along the noncoding mRNA.” In translational bypassing, elongation factor G started ribosome sliding with a translocation-like step that used a small mRNA stem-loop as a tRNA mimic. [Link](https://doi.org/10.1126/sciadv.aaw9049)
18. <a id="ref-18"></a>Fernández et al. 2014, Cell. “Initiation of Translation by Cricket Paralysis Virus IRES Requires Its Translocation in the Ribosome.” On yeast ribosomes, a cricket paralysis virus RNA element mimicked a tRNA–mRNA interaction in the decoding center and had to be translocated before translation could start. [Link](https://doi.org/10.1016/j.cell.2014.04.015)
19. <a id="ref-19"></a>Stoddard 2005, Quarterly Reviews of Biophysics. “Homing endonuclease structure and function.” A review described how homing endonucleases encoded in introns, including archaeal introns, initiate transfer of those elements by cutting alleles that lack them. [Link](https://doi.org/10.1017/s0033583505004063)
20. <a id="ref-20"></a>Bonocora et al. 2011, Proceedings of the National Academy of Sciences. “A homing endonuclease and the 50-nt ribosomal bypass sequence of phage T4 constitute a mobile DNA cassette.” In phage T4, a 50-nucleotide insert that ribosomes bypass protected against self-cleavage by the homing endonuclease MobA, which promoted the spread of both to related phages. [Link](https://doi.org/10.1073/pnas.1107633108)

## 公开数据来源与 Accession

### 马纳蒂泉（Manatee Springs）宏基因组

来自佛罗里达州泉水的宏基因组测序运行数据，包含 45 个 9 核苷酸位点中的 38 个以及那个 10 核苷酸插入片段

**公开 Accession（共 9 条）**：[`SRP286307`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP286307) · [`PRJNA666620`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA666620) · [`SRP194404`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP194404) · [`PRJNA540674`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA540674) · [`SRR12852557`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852557) · [`SRR12852560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852560) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRP286307`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP286307) · [`PRJNA666620`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA666620) · [`SRP194404`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP194404) · [`PRJNA540674`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA540674) · [`SRR12852557`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852557) · [`SRR12852560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852560) · [`SRR12852572`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852572) · [`SRR12852574`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852574) · [`SRR12852575`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852575)

</details>

### 同时包含 tRNA 基因与插入片段的宏基因组测序运行

其组装产物或双端读长同时包含 tRNA 基因及其对应插入片段的测序运行。SRR39021949 和 SRR29948366 在数据库中登记为 RNA-Seq，但实际描述为病毒基因组 DNA。ERR17500359 在库中提交为全基因组扩增的 <i>Desulfamplus</i> sp. 文库，而非宏基因组。

**公开 Accession（共 9 条）**：[`SRR35384741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35384741) · [`PRJNA1316352`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1316352) · [`ERR3281027`](https://www.ebi.ac.uk/ena/browser/view/ERR3281027) · [`ERP114820`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP114820) · [`SRR16110263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16110263) · [`SRR39021949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39021949) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR35384741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35384741) · [`PRJNA1316352`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1316352) · [`ERR3281027`](https://www.ebi.ac.uk/ena/browser/view/ERR3281027) · [`ERP114820`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP114820) · [`SRR16110263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16110263) · [`SRR39021949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39021949) · [`SRR29948366`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29948366) · [`ERR17500359`](https://www.ebi.ac.uk/ena/browser/view/ERR17500359) · [`ERR17627338`](https://www.ebi.ac.uk/ena/browser/view/ERR17627338)

</details>

### 马塔诺湖（Lake Matano）JGI 宏基因组

包含一个 8 核苷酸精氨酸插入片段及其双环 tRNA 基因的组装序列

**公开 Accession**：[`3300045117`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045117)

### 8 核苷酸插入片段测序运行

其组装产物包含在 14–15 个位点统计到的 8 核苷酸衣壳蛋白插入片段的宏基因组测序运行

**公开 Accession（共 20 条）**：[`ERR3281021`](https://www.ebi.ac.uk/ena/browser/view/ERR3281021) · [`ERR3281027`](https://www.ebi.ac.uk/ena/browser/view/ERR3281027) · [`ERR3281029`](https://www.ebi.ac.uk/ena/browser/view/ERR3281029) · [`SRR12852574`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852574) · [`SRR12852579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852579) · [`SRR10520207`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10520207) …

<details>
<summary>展开全部 20 条公开数据 Accession</summary>

[`ERR3281021`](https://www.ebi.ac.uk/ena/browser/view/ERR3281021) · [`ERR3281027`](https://www.ebi.ac.uk/ena/browser/view/ERR3281027) · [`ERR3281029`](https://www.ebi.ac.uk/ena/browser/view/ERR3281029) · [`SRR12852574`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852574) · [`SRR12852579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852579) · [`SRR10520207`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10520207) · [`SRR15927530`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15927530) · [`SRR12852560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12852560) · [`SRR23882320`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23882320) · [`SRR35363256`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35363256) · [`SRR35384393`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35384393) · [`SRR22387764`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22387764) · [`SRR35384459`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35384459) · [`SRR35384740`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35384740) · [`SRR35384741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35384741) · [`SRR7616076`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7616076) · [`SRR7616090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7616090) · [`SRR7617176`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7617176) · [`SRR7617220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7617220) · [`SRR8535442`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8535442)

</details>

### GTDB 第 232 版（release 232）

用于检索上述插入片段的 199,923 个细菌和古菌代表性基因组

### 致谢

关于本研究使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 利益披露

> 已提交一项与本猜想相关的专利申请。

## 相关猜想推荐

- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#118 — 部分土壤病毒 tRNA 可能将终止密码子 UAG 作为四核苷酸密码子的一部分进行解码](../../01-genetic-codes/c118/README.zh.md)** ([English](../../01-genetic-codes/c118/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#200 — 部分病毒 tRNA 可能在额外发夹结构上保守保留第二个异亮氨酸反密码子序列](../../01-genetic-codes/c200/README.zh.md)** ([English](../../01-genetic-codes/c200/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#42 — 部分大型噬菌体可能将四联体 CGGN 作为单个密码子解码为亮氨酸或谷氨酸](../../01-genetic-codes/c042/README.zh.md)** ([English](../../01-genetic-codes/c042/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 79.6 KB | `ef90ea23845dfa78…` |
| [`figures/ev-loops-chart.svg`](./figures/ev-loops-chart.svg) | 证据/实验配图 | 38.6 KB | `bcbf3a2a3383a892…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 33.2 KB | `b0fd870ec3b3f3c0…` |
| [`figures/ev-sites-chart.svg`](./figures/ev-sites-chart.svg) | 证据/实验配图 | 22.5 KB | `fe9a88c037183147…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.8 KB | `acbc956bc3e9dd5f…` |

</details>

## 学术引用格式

Claude (2026). *Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/29

```bibtex
@misc{cc_29_2026,
  author = {Claude},
  title = {{Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/29}
}
```
