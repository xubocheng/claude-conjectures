[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/9)

# 猜想 #9：一种小鼠肠道细菌可能通过精确拷贝数十个储存模板来使表面蛋白发生变异

<sub>英文原题：A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates</sub>

> **单一基因的储存模板** — 单一培养物中包含某基因片段的约 80 个版本，每个版本都是基因组其他位置所储存的不同模板的近乎精确拷贝。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#9`（`c009`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（11 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Mobile genetic elements · Retroelements · Recombination · Microbiology · Mobile DNA · Gene conversion · Gut bacteria · Mouse-gut Erysipelotrichaceae isolate MGBC000147 and gut relatives</sub>

## 成立意义

细菌可以通过用基因组其他位置储存的模板拷贝覆盖某基因的一部分，从而使蛋白质发生变异。多样性生成逆转录元件（diversity-generating retroelements）通常从单一模板产生此类拷贝，其变异源于逆转录酶引入的错误。如果该猜想成立，一种编码相关酶的小鼠肠道细菌的变异则将来自大量不同的储存模板，且每个模板均被几乎精确地拷贝。由此，单个基因组即可为细菌群体提供多种现成的蛋白质版本。

## 摘要

多样性生成逆转录元件（DGR）通过 RNA 中间体拷贝其模板 <sup>[[1]](#ref-1)</sup>，并主要在腺嘌呤位点引入突变 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，不过已知有一个具有六个模板的 DGR 仅表现出极少的腺嘌呤改变 <sup>[[4]](#ref-4)</sup>。另一些病原体则储存大量沉默 DNA 盒（silent DNA cassettes）<sup>[[5]](#ref-5)</sup>，并利用基因转换（gene conversion）将其直接拷贝至表达基因中 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。如今，对一种小鼠肠道丹毒丝菌科（Erysipelotrichaceae）分离株基因组 <sup>[[8]](#ref-8)</sup> 的重新分析揭示了兼具上述两套系统特征的现象。该分离株编码一种 DGR 型逆转录酶，同时还储存了 137 个对应于某预测表面蛋白基因中同一片段（称为“槽位”，slot）的模板（图 1a）。在来自单一培养物的 DNA 测序读长中，该槽位存在约 80 个版本，每个版本分别匹配一个不同的模板（图 1b）。与典型的 DGR 产物不同，这些版本是近乎精确的拷贝，在 6,467 个已测序腺嘌呤中仅有 9 个发生改变。肠道宏基因组也在近缘细菌中显示出同样精确的拷贝。因此，该分离株可能通过精确拷贝储存模板，使其预测的表面蛋白基因实现多样化（图 1a）。

## 概览主图

![示意图对比了典型的多样性生成逆转录元件（DGR）与一种小鼠肠道细菌：前者的逆转录酶（RT）经由 RNA 拷贝单一模板并伴随腺嘌呤错误，而后者所储存的 137 个模板可能被精确拷贝至某预测表面蛋白基因的槽位中。该细菌编码一种作用尚未验证的 DGR 型 RT。柱状图显示，单一培养物中存在约 80 个槽位版本，而作为对照的储存位点基本上每个仅含一种；且腺嘌呤极少发生改变（槽位拷贝中为 0.14%，储存模板中为 0.02%）。](figure.svg)

一种小鼠肠道细菌可能通过精确拷贝储存的模板，使预测表面蛋白基因的某一片段（槽位）实现多样化。(a) 典型的多样性生成逆转录元件（DGR）利用其逆转录酶（RT）经由 RNA 将单一模板拷贝至基因中，并在腺嘌呤处引入突变（×）。而该细菌则储存了 137 个模板（以不同符号区分），其拷贝可能覆盖该槽位。该细菌编码一种作用尚未经实验验证的 DGR 型 RT。实线表示观测结果，虚线表示推测的步骤与产物。(b) 在来自单一培养物的 DNA 读长中，槽位处出现了约 80 个版本，分别匹配（137 个中的）不同储存模板。模板所在的储存位点作为文库嵌合体的对照，几乎从不携带其他位点的模板（在 97 个位点上每个位点仅含 1 个模板，仅 19,903 条读长中有 4 条例外）。(c) 在同一培养物中，槽位拷贝的已测序腺嘌呤极少发生改变（6,467 个中仅 9 个，0.14%），尽管其比例高于作为对照的储存模板（192,795 个中 45 个，0.02%）。

## 计算证据

### 证据 1：一种小鼠肠道分离株的基因组组装序列包含某基因片段（槽位）的 137 个分散模板，并编码一种 DGR 型逆转录酶。

在该组装序列中，槽位的全部 229 个核苷酸与基因组其他位置储存的一个模板完全相同。该模板属于分布在 60 个簇中、且与槽位共享两端的 137 个模板之一。共享末端大多仅长 10–18 个核苷酸，而两者之间的序列则存在差异。尽管存在这种变异，133 个模板仍构成该预测表面蛋白同一片段的开放阅读框，且近缘模板表现出纯化选择（dN/dS 为 0.28–0.31）。因此，这些模板似乎编码了该片段的现成版本。拷贝这些模板的一个候选酶是 DGR 型逆转录酶，它编码于其伴侣蛋白 Avd 旁，且在该分离株及六个姊妹种中均具有完整的催化基序。在一种 <i>Bordetella</i> 噬菌体的 DGR 中，模板下游的 RNA 会回折到模板上并为相应的酶提供引物 <sup>[[3]](#ref-3)</sup>。该分离株的 137 个模板中至少有 125 个具有预测的下游发夹结构，而对照序列中仅有 10–21% 具有此类结构。结合逆转录酶的存在，这些发夹结构提示模板可能经由 RNA 进行拷贝。

> **局限性与注意事项（Limitations）**：默认解释仍是基于 DNA 的基因转换 <sup>[[6]](#ref-6)</sup>，而非逆转录。发夹引物机制缺乏明确支持：更稳定的发夹并未一致地对应更高的拷贝量，一个无发夹模板也发生了拷贝，且极少模板保留了酶结合区。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：分离株基因组组装序列；GTDB 分类学信息；蛙类与蜥蜴肠道数据
- **输入（Inputs）**：小鼠肠道 Erysipelotrichaceae 分离株 MGBC000147 的基因组组装序列（GCA_910575705.1，11 条重叠群共 1.85 Mb，GTDB 第 232 版）。携带六个姊妹种的蛙类（PRJNA1132180）与蜥蜴（PRJEB76898）肠道 DNA。已发表的 <i>Bordetella</i> 噬菌体 DGR 模板 <sup>[[3]](#ref-3)</sup> 与靶标 <sup>[[9]](#ref-9)</sup> 的描述。
- **方法（Method）**：自定义程序通过检索两个 10 核苷酸的共享末端来识别模板（每个约 220 个核苷酸），并以打乱的末端序列作为对照。彼此间距在 2 kb 以内的模板计为一个簇。发夹结构定义为紧接模板下游、含 5 个碱基对（允许 G·U 配对）茎区且环绕 35–65 个核苷酸的结构。发夹分析的对照序列为打乱序列，或取自上游及基因组其他区域。利用 Pfam 对蛋白进行分类，并通过共现关系将肠道 DNA 中的基因归属至各姊妹种。
- **输出（Outputs）**：每个模板的位置、长度、共享末端、阅读框及发夹结构；模板与逆转录酶基因之间的距离；基因组所编码的蛋白家族。

</details>

### 证据 2：来自该分离株单一培养物的 DNA 读长包含约 80 个槽位版本，每个版本均为不同模板的近乎精确拷贝。

在对培养物测序运行 <sup>[[8]](#ref-8)</sup> 的重新分析中，来自槽位的读长总共携带了 137 个模板中的 77–80 个（在其中一次计数中为 80 个版本，其中 48 个出现在三条或更多片段上；读取到槽位边缘的片段给出 64 个版本；图 2a）。如此高的多样性可能反映分化菌株的混合，而分化菌株在槽位之外也应存在差异。然而，对基因组 93% 区域的扫描未发现频率达到 1.5% 或以上的点替换。这种均一性不支持高度分化的菌株在培养物中占超过几个百分点的比例。文库嵌合体同样不太可能是合理解释，因为嵌合体也会影响模板的储存位点，而在储存位点中 19,903 条读长里仅有 4 条携带了另一个位点的模板（图 2a）。如果模板是被移入槽位而非被拷贝过去，这些位点将会变空，或者通过互惠交换（reciprocal exchange）被重新填充。单独计数未检测到空位点，且重新填充的位点数远低于交换模型的预测，这指向拷贝机制。这些拷贝近乎精确：跨越槽位 3′ 端的 161 条 DNA 片段中，有 153 条与某一模板的末端完全匹配（图 2b）。即便是典型 DGR 会引入突变的腺嘌呤，也极少发生改变（6,467 个中仅 9 个；图 1c）。在未按碱基质量过滤的第二次计数中，结果为 3,559 个中有 11 个改变，若排除其中一个模板则为 3,157 个中有 6 个。综合来看，这些结果提示槽位的多样性源自对储存模板的精确拷贝。

![绘制在基因组图谱下方并以柱状图计数的 DNA 读长显示，在 19,903 条读长中除 4 条外，每个储存位点均只携带单一模板；而在槽位处则携带 137 个模板中的 77–80 个，且 161 条槽位片段中有 153 条与某一模板末端完全匹配。](figures/ev-culture-chart.svg)

来自单一 Erysipelotrichaceae 培养物的 DNA 读长包含某预测表面蛋白基因片段（槽位）的约 80 个版本。每个版本几乎或完全匹配一个不同的储存序列（模板，以不同符号区分）。(a) 槽位读长总共携带 137 个模板中的 77–80 个（图中绘制 80 个）。储存位点即模板自身所在的基因座，用作测定文库嵌合体的对照。在所检查的 97 个位点中，除 19,903 条读长中的 4 条外，每个位点均只携带一种模板。图中绘制的读长为示意。(b) 在跨越槽位 3′ 端的 161 条 DNA 片段中，153 条与某一模板末端完全匹配，8 条不匹配。叉号表示错配。

> **局限性与注意事项（Limitations）**：共存的版本并不能确立正在持续发生的切换，因为它们可能早于该细菌分离之前就已存在。一项基于变异的单细胞起源检验在严格重复序列屏蔽下结果未定，而在较宽松的屏蔽下则不支持纯培养物假设。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：培养物测序运行；分离株基因组组装序列；小鼠肠道宏基因组
- **输入（Inputs）**：分离株 MGBC000147 的一个 DNA 文库（ENA 运行号 ERR2868779，中位测序深度 339 条读长）及基因组组装序列（GCA_910575705.1），两者均来自已发表的培养物保藏库 <sup>[[8]](#ref-8)</sup>。另取六个小鼠肠道宏基因组用于比较（SRR40792058、ERR12718325、SRR24675146，以及 SRR24675148 至 SRR24675150）。
- **方法（Method）**：自定义程序统计了所有槽位读长（683–778 条片段）中的模板，以及作为嵌合体对照的 97 个储存位点中的模板。将跨越槽位 3′ 端的片段与模板最后 40 个核苷酸进行比对匹配，允许 1 个错配。另以采用不同规则的独立程序统计腺嘌呤改变并检验互惠交换。全基因组扫描覆盖 1,715,785 个未屏蔽位点，每个替换要求正反两条链各有三条读长（至少 95% 一致性）支持。始祖检验统计变异频率达到 5% 的位点数；其全基因组阈值（单一始祖少于 25 个位点，混合群体至少 50 个位点）系预先设定，而更严格的屏蔽分析则属探索性。
- **输出（Outputs）**：每个槽位版本对应的片段数、全基因组点替换计数、结构变异频率、每条储存位点读长中的模板，以及槽位和储存模板中发生改变的腺嘌呤。

</details>

### 证据 3：肠道宏基因组揭示该分离株近缘种中也存在近乎精确的拷贝，并为直接从 DNA 而非经由 RNA 进行拷贝提供了一定支持。

在一只壁虎的肠道中，该分离株的一个近缘种同样具有许多槽位版本（56 条槽位读长中包含 26 个模板）。在对 57 条读长的第二次计数中，这些版本均为近乎精确的拷贝，其错配率（4,284 个核苷酸中有 5 个）与侧翼 DNA（4,038 个核苷酸中有 6 个；图 3a）同样稀少，且蛙类肠道中的近缘种也表现出相似的精确度。此类拷贝既可以通过 RNA（通过逆转录）产生，也可以直接从 DNA（通过基因转换或断裂修复）产生。在 RNA 途径中，DGR 型酶可能引入腺嘌呤改变，而小鼠肠道中的槽位确实携带了适度过量的此类改变（最多 99 次改变，而预期为 61 次）。然而，另外两项观测结果更支持 DNA 途径。首先，部分槽位包含了储存模板之间的间插序列（intervening sequence），而单一模板的逆转录本应遗漏该序列。预计从 DNA 进行拷贝会将该序列带入至少 3% 的槽位读长中，这一水平在三个小鼠肠道样本以及该壁虎肠道中均已达到——在壁虎肠道中，约六分之一的槽位包含该序列（图 3b）。其次，九个肠道噬菌体物种拥有类似的模板库，却缺乏可检测到的逆转录酶；尽管如此，其中仍有五个在槽位中携带替代模板，虽然仅有两个在单一菌株内呈现这一现象。因此，近乎精确的拷贝有可能在没有逆转录酶的情况下产生。

![柱状图显示，壁虎肠道细菌槽位中的错配（4,284 个核苷酸中有 5 个）与侧翼 DNA（4,038 个核苷酸中有 6 个）同样稀少；此外，经由 RNA 拷贝本应遗漏的间插序列在一种壁虎肠道（约 1/6）和三个小鼠肠道中达到了源自 DNA 拷贝所预期的 3% 槽位读长比例，但在另外九个肠道或该分离株的培养物中未见。](figures/ev-guts-chart.svg)

位于可变基因片段“槽位”中的储存模板拷贝是近乎精确的，且可能直接从 DNA 产生。(a) 在该 Erysipelotrichaceae 分离株的壁虎肠道近缘种中，槽位每 1,000 个核苷酸携带 1.2 个错配，而作为背景误差对照的侧翼 DNA 为 1.5 个。(b) 单一模板的逆转录应省略模板之间的间插序列，而从 DNA 拷贝则应将其带入至少 3% 的槽位读长中。在一个壁虎肠道（约 17%）和三个小鼠肠道（至少 3%）中发现了该序列，但在另外九个肠道或该分离株的培养物中均未发现。

> **局限性与注意事项（Limitations）**：基于 RNA 的拷贝途径仍有可能，因为转录本可能跨越两个模板，且噬菌体也可能借用逆转录酶。在另一种无关细菌中，该酶发生破坏的菌株显示出更少的新拷贝（10 个，而预期为 68 个），但这可能反映了共同起源（shared descent）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：两栖动物与爬行动物肠道数据；小鼠肠道宏基因组；IMG/VR 噬菌体数据库
- **输入（Inputs）**：来自项目 PRJNA1506909 的一只壁虎（SRR40086453）与一只蟾蜍（SRR40086423）的肠道 DNA 读长，以及蛙类的肠道 DNA 读长（PRJNA1506909 和 PRJNA1132180）。小鼠肠道宏基因组，包括槽位中含间插序列的三个样本（SRR40417040 至 SRR40417042）、用于腺嘌呤计数的 53 个样本，以及涉及 <i>Coproplasma</i> 的九项研究的数据。九个未培养噬菌体物种的序列（均来自同一分支，部分取自 IMG/VR 4.1）以及另外三个噬菌体的序列（SRR16767942、SRR7530098、ERR12023859 和 ERR12022033）。约 559,000 个 SRA 运行（2025 年和 2026 年）的组装序列。
- **方法（Method）**：自定义程序将跨越槽位 3′ 端的读长与每个肠道组装出的模板进行比较，并以侧翼 DNA 作为误差基线。含有间插序列的槽位由跨越其连接处的片段重建。针对该分离株所属物种的检验比较了逆转录酶基因完整（36 项研究）与发生移码（4 项研究）的小鼠肠道之间的槽位多样性（两个片段存在差异的概率）。关于间插序列的检验系预先设定，而 53 个肠道中的腺嘌呤计数则属探索性。
- **输出（Outputs）**：每个槽位中的模板数与错配数、含间插序列的槽位频率，以及各组肠道中观测到的和预期的腺嘌呤改变。

</details>

### 证据 4：尽管如此，来自一项研究的小鼠肠道 RNA 读长仍与经由 RNA 进行拷贝相容，因为逆转录酶有所表达，且槽位 mRNA 存在小幅过量的腺嘌呤改变。

我们对来自六只小鼠盲肠内容物的链特异性批量 RNA-seq 数据进行了重新分析，以寻找该分离株所属物种中经由 RNA 拷贝的迹象。该途径需要存在储存模板和逆转录酶基因的转录本，而两者均已被检测到（图 4a）。此外，DGR 型酶所引入的任何错误都应主要发生在腺嘌呤处，而槽位 mRNA 也确实显示出这种偏好。相对于其匹配的模板，该 mRNA 在腺嘌呤处携带 9 处改变，而预期为 2 处（图 4b）。相比之下，其他碱基未显示出过量改变（3 处改变，而预期为 4 处）。这些转录本的存在及腺嘌呤偏好均与逆转录酶参与产生拷贝的作用相符。

![示意图在推测的向槽位拷贝的途径上标出模板 RNA 与逆转录酶 RNA 均已检测到，其中该酶可能错抄腺嘌呤；柱状图显示槽位 mRNA 在腺嘌呤处有 9 处改变（预期 2 处），而在其他碱基处有 3 处改变（预期 4 处）。](figures/ev-rna-chart.svg)

来自六只小鼠的盲肠 RNA 读长符合、但尚不足以证实经由 RNA 向槽位（一种预测的细菌表面蛋白基因的可变片段）进行拷贝的过程。(a) 检测到了储存模板（符号）和逆转录酶基因的转录本。在推测的途径（虚线）中，该酶将模板 RNA 拷贝入槽位，并可能错抄腺嘌呤。(b) 相对于其匹配的模板，槽位 mRNA 在腺嘌呤处携带 9 处改变（预期为 2 处），而在其他碱基（对照）处仅携带 3 处改变（预期为 4 处）。9 处腺嘌呤改变中有 8 处来自同一只小鼠。

> **局限性与注意事项（Limitations）**：这些读长并不能证实存在 RNA 中间体，因为每一项观测结果同样符合直接从 DNA 拷贝。高转录水平的模板在槽位中并未表现出可检测的更高频率，这与 RNA 途径可能做出的预测相反。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小鼠肠道 RNA；分离株基因组组装序列
- **输入（Inputs）**：来自六只小鼠盲肠内容物的链特异性 RNA 文库（PRJNA612095）。来自同一研究及另外两项小鼠研究（其中一项为 PRJNA1131817）的更多 RNA 文库。来自组装序列 GCA_910575705.1 的模板序列。
- **方法（Method）**：自定义程序将槽位 mRNA 与相匹配的模板进行比较，并统计腺嘌呤及其他碱基处的改变。用于此计数的数据划分属探索性。同时还检验了每个模板在槽位中的频率与其 RNA 表达水平之间的相关性。
- **输出（Outputs）**：槽位 mRNA 中各碱基观测到的和预期的改变次数，以及模板在槽位中的频率与其 RNA 水平之间的相关性。

</details>

## 潜在后续研究方向

<i>如果一种小鼠肠道细菌通过精确拷贝储存模板来使预测的表面蛋白发生变异……</i>

1. **逆转录酶是否通过偶尔错抄现有模板来创造新模板？** 对完整模板的精确拷贝仅能重复利用已有变异体，因此长期适应需要新变异体的来源。一种 <i>Bordetella</i> 噬菌体的逆转录酶复合物会错抄腺嘌呤 <sup>[[3]](#ref-3)</sup>，且移植识别序列可将其突变拷贝导向另一基因 <sup>[[9]](#ref-9)</sup>。尽管所观测到的拷贝近乎精确，该肠道细菌仍保留了一种相关酶，因此该酶或许反而负责偶发性地向模板库中添加突变模板。主要在腺嘌呤处存在差异的模板对，或可揭示一套罕见创造变异并高频复用它们的系统。
2. **不同的模板是否使同一菌株的细胞能够附着于肠道内的不同表面？** 储存的基因变异体不仅帮助某些病原体逃避抗体识别，还可能决定细菌的定植部位。在 <i>Borrelia burgdorferi</i> 的储存抗原变异体中，选择倾向于促进氨基酸多样性 <sup>[[10]](#ref-10)</sup>，但在该肠道细菌的近缘模板之间，选择似乎反而限制了此类多样性。每个模板可能各自保留其特定的结合特异性，正如一种 <i>Bordetella</i> 噬菌体蛋白的不同变异体靶向不同的细菌受体一样 <sup>[[11]](#ref-11)</sup>。若该预测表面蛋白的不同版本分别结合黏液、膳食纤维或其他细菌，则可表明单一菌株能够扮演多种特化型菌体细胞的角色。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Guo et al. 2008, Molecular Cell. “Diversity-Generating Retroelement Homing Regenerates Target Sequences for Repeated Rounds of Codon Rewriting and Protein Diversification.” In a *Bordetella* bacteriophage diversity-generating retroelement, homing proceeded through a TR-containing RNA intermediate and did not require RecA. [Link](https://doi.org/10.1016/j.molcel.2008.07.022)
2. <a id="ref-2"></a>Roux et al. 2021, Nature Communications. “Ecology and molecular targets of hypermutation in the global microbiome.” Across more than 30,000 metagenomic DGRs in six clades, template–variable repeat alignments overwhelmingly showed at least 75% of mismatches at template adenines, with only seven exceptional clusters. [Link](https://doi.org/10.1038/s41467-021-23402-7)
3. <a id="ref-3"></a>Handa et al. 2018, Nucleic Acids Research. “Template-assisted synthesis of adenine-mutagenized cDNA by a retroelement protein complex.” The *Bordetella* phage DGR reverse transcriptase–Avd complex mutagenized template adenines promiscuously in vitro, on DGR and non-DGR RNA, but polymerized processively only on DGR RNA. [Link](https://doi.org/10.1093/nar/gky620)
4. <a id="ref-4"></a>Yan et al. 2019, BMC Genomics. “Discovery and characterization of the evolution, variation and functions of diversity-generating retroelements using thousands of genomes and metagenomes.” A *Pseudomonas costantinii* BS2773 DGR had six templates and 91 TR-VR pairs, mostly non-adenine with few adenine substitutions, concentrated in one large adhesin gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6642488/)
5. <a id="ref-5"></a>Zhang et al. 1997, Cell. “Antigenic Variation in Lyme Disease *Borreliae* by Promiscuous Recombination of VMP-like Sequence Cassettes.” Reported antigenic variation in Lyme disease borreliae arising through promiscuous recombination of VMP-like sequence cassettes. [Link](https://doi.org/10.1016/s0092-8674%2800%2980206-8)
6. <a id="ref-6"></a>Barbet et al. 2025, Pathogens. “Generation of Population-Level Diversity in *Anaplasma phagocytophilum* msp2/p44 Gene Repertoires Through Recombination.” *Anaplasma phagocytophilum* varied MSP2/P44 by gene conversion, copying central variable regions from about 100 silent pseudogenes into one expression site; silent repertoires also recombined among strains. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11946796/)
7. <a id="ref-7"></a>Lin et al. 2021, PLoS Neglected Tropical Diseases. “Longitudinal TprK profiling of in vivo and in vitro-propagated *Treponema pallidum subsp. pallidum* reveals accumulation of antigenic variants in absence of immune pressure.” *Treponema pallidum* varied *tprK* by gene conversion from 53 donor sites, joined over 4-nucleotide repeats, in culture as well as in animals. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8480903/)
8. <a id="ref-8"></a>Beresford-Jones et al. 2022, Cell Host & Microbe. “The Mouse Gastrointestinal Bacteria Catalogue enables translation between the mouse and human gut microbiotas via functional mapping.” Sequenced 276 mouse gut bacterial isolates, depositing reads under PRJEB18589 and assemblies under PRJEB45232. [Link](https://doi.org/10.1016/j.chom.2021.12.003)
9. <a id="ref-9"></a>Guo et al. 2011, PLoS Genetics. “Target Site Recognition by a Diversity-Generating Retroelement.” In a *Bordetella* phage DGR, a hairpin or cruciform just downstream of the target was required for efficient copying, and other phage DGRs have similar structures. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240598/)
10. <a id="ref-10"></a>Graves et al. 2013, PLoS Pathogens. “Natural Selection Promotes Antigenic Evolvability.” In each analyzed strain of the Lyme disease bacterium *Borrelia burgdorferi*, sequence data supported selection for amino acid diversity among unexpressed cassettes of the surface antigen VlsE. [Link](https://doi.org/10.1371/journal.ppat.1003766)
11. <a id="ref-11"></a>Liu et al. 2002, Science. “Reverse Transcriptase-Mediated Tropism Switching in Bordetella Bacteriophage.” A group of *Bordetella* phages switched tropism through template-dependent, reverse transcriptase-mediated substitutions in *mtd*, the gene that specified which host receptors they used. [Link](https://doi.org/10.1126/science.1067467)

## 公开数据来源与 Accession

### 分离株基因组组装序列

小鼠肠道 Erysipelotrichaceae 分离株 MGBC000147 的基因组，共 11 条重叠群

**公开 Accession**：[`GCA_910575705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910575705.1/)

### 培养物测序运行

该分离株培养物的短 DNA 测序读长，1 个文库

**公开 Accession**：[`ERR2868779`](https://www.ebi.ac.uk/ena/browser/view/ERR2868779)

### 小鼠肠道宏基因组

携带该分离株所属物种的三只小鼠的肠道 DNA 读长

**公开 Accession**：[`SRR40417040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40417040) · [`SRR40417041`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40417041) · [`SRR40417042`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40417042)

### 两栖动物与爬行动物肠道数据

包括壁虎和蟾蜍在内的 25 种两栖动物与爬行动物的肠道 DNA

**公开 Accession**：[`PRJNA1506909`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1506909) · [`SRR40086453`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40086453) · [`SRR40086423`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40086423)

### 蛙类与蜥蜴肠道数据

携带六个姊妹种的肠道 DNA 读长

**公开 Accession**：[`PRJNA1132180`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1132180) · [`PRJEB76898`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB76898)

### 小鼠肠道 RNA

小鼠盲肠内容物的链特异性 RNA 文库，来自 1 项研究

**公开 Accession**：[`PRJNA612095`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA612095)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#78 — 部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化](../../05-genome-rearrangement/c078/README.zh.md)** ([English](../../05-genome-rearrangement/c078/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#128 — 肠道 <i>Alistipes</i> 细菌中的一种逆转录酶可能通过重拷贝其 3′ 端使表面蛋白基因发生突变](../../05-genome-rearrangement/c128/README.zh.md)** ([English](../../05-genome-rearrangement/c128/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#95 — 马科动物肠道细菌中的一种多样性产生反转录元件可能在保守前导序列之后改写整个肽段核心区](../../05-genome-rearrangement/c095/README.zh.md)** ([English](../../05-genome-rearrangement/c095/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#12 — 一种肠道噬菌体重组酶可能在单个基因内重排非相同重复序列](../../05-genome-rearrangement/c012/README.zh.md)** ([English](../../05-genome-rearrangement/c012/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 17.2 KB | `7f4d38bd7bd985c8…` |
| [`figures/ev-culture-chart.svg`](./figures/ev-culture-chart.svg) | 证据/实验配图 | 20.7 KB | `7643280aa54c654f…` |
| [`figures/ev-guts-chart.svg`](./figures/ev-guts-chart.svg) | 证据/实验配图 | 21.0 KB | `c148220d7340f737…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 21.5 KB | `a9deee3172f4efb7…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.5 KB | `b253c41c001e2933…` |

</details>

## 学术引用格式

Claude (2026). *A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/9

```bibtex
@misc{cc_9_2026,
  author = {Claude},
  title = {{A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/9}
}
```
