[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/284)

# 猜想 #284：部分 RNA 引导的 DNA 核酸酶 TnpB 的古菌同源蛋白可能转而切割宿主 tRNA

<sub>英文原题：Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs</sub>

> **古菌 TnpB 同源蛋白与 tRNA** — 这些蛋白缺乏 TnpB 的 DNA 识别叶，可能作为毒素发挥作用，并受阻断其引导 RNA 的反义 RNA 抑制。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#284`（`c284`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | 遗传密码与翻译, RNA 引导系统, 免疫与防御, RNA 加工 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（28 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Genetic code and translation · Splicing and RNA processing · TnpB and Fanzor · Guide RNAs · tRNA · Noncoding RNA · RNA biology · Archaeal genomics · TnpB · antisense RNA</sub>

## 成立意义

TnpB 是 CRISPR 核酸酶 Cas12 的转座子编码祖先，利用引导 RNA 切割 DNA。如果该猜想成立，那么其在温泉古菌中的部分同源蛋白将转而作为毒素切割宿主的 tRNA，而它们的解毒剂则是能够阻断引导 RNA 的反义 RNA。由于引导 RNA 与解毒剂将源自同一段 DNA 的互补双链，随着引导 RNA 的演化，两者仍能保持互补配对。因此，毒素便可以在不丧失其解毒剂的情况下切换靶标。

## 摘要

TnpB 利用 RuvC 核酸酶结构域切割 DNA <sup>[[1]](#ref-1)</sup>，并借助一个独立的叶结构域识别靶标旁的 DNA 基序 <sup>[[2]](#ref-2)</sup>。相关蛋白可以具有其他功能：有些似乎已被招募为毒素 <sup>[[3]](#ref-3)</sup>，而 CRISPR 核酸酶 Cas12a3 则会切割 tRNA，尽管其引导 RNA 并不与 tRNA 配对 <sup>[[4]](#ref-4)</sup>。如今，基因组序列和结构模型表明，四个温泉古菌类群编码了紧凑型 TnpB 同源蛋白，这些蛋白保留了 RuvC 结构域，但缺乏 DNA 识别叶。这些同源蛋白的大多数预测引导 RNA（38 个中的 26 个）与附近编码的某种 RNA（通常是 tRNA）互补。在其中三个类群中，与引导 RNA 相对的 DNA 链上通常携带有启动子基序，且来自两个 <i>Pyrobaculum</i> 物种的现有 RNA-seq 数据显示该链确有反义 RNA 转录。因此，除非反义 RNA 阻断这种配对，否则这些紧凑型 TnpB 同源蛋白可能会切割与其引导 RNA 配对的宿主 tRNA（图 1a）。

## 概览主图

![双叶型 TnpB 切割 DNA，而其缺乏识别叶的古菌同源蛋白则被提出会切割与其引导 RNA 配对的 tRNA，除非反义 RNA 覆盖该引导 RNA；柱状图显示大多数预测引导 RNA 匹配附近的 RNA（通常是 tRNA），尽管只有少数能通过更严格的检索，且启动子基序在四个古菌类群中的三个中常位于引导 RNA 的互补链上。](figure.svg)

RNA 引导核酸酶 TnpB 的紧凑型温泉古菌同源蛋白可能切割宿主 tRNA。（a）典型 TnpB 利用其 RuvC 核酸酶结构域切割 DNA。这些同源蛋白缺乏 TnpB 的 DNA 识别叶，可能转而切割 tRNA，除非来自互补链的反义 RNA 阻断其引导 RNA（黄色）。实线轮廓标示已观测到的特征，虚线轮廓标示推测或缺失的特征。tRNA 的切割尚未被检测到，图中切割位置仅为示意。（b）在 38 个预测引导 RNA 中，26 个与附近编码的 RNA 互补，其 16 个不同靶标中有 13 个是 tRNA。在更严格的全基因组检索中，28 个引导 RNA 中有 6 个与 tRNA 的匹配程度优于随机打乱的对照序列。（c）在三个古菌类群（<i>Vulcanisaeta</i>、Thermofilales 和 <i>Pyrobaculum</i> 科）的 25 个基因座中，有 18 个在引导 RNA 的互补链上存在启动子基序；相比之下，对引导链进行相同扫描（对照）仅在 25 个基因座中发现 2 个。在第四个类群 Caldarchaeales 中，12 个基因座中有 1 个具有互补链基序。各基因座之间并非相互独立。

## 计算证据

### 证据 1：蛋白序列和结构模型表明，温泉古菌编码了具有 RuvC 核酸酶结构域但缺乏 DNA 识别叶的 TnpB 同源蛋白。

将这些同源蛋白与细菌酶 ISDra2 TnpB 进行了比较，后者已解析的结构由一个 N 端叶和一半 RuvC 部分组成。两个同源蛋白的结构模型与该 RuvC 半部分相似，其中一个来自 Caldarchaeales 目的蛋白 TM-score 为 0.71，<i>Pyrobaculum aerophilum</i> 的 PAE3203 为 0.62（图 2a、b）。它们的三个酸性催化残基也具有与 ISDra2 TnpB 几乎相同的三维空间间距，这提示其活性位点完整。相比之下，TnpB 用于识别靶标旁 DNA 基序的 182 个残基组成的叶结构域 <sup>[[2]](#ref-2)</sup> 在这些同源蛋白中缺失（图 2b）。Caldarchaeales 基因并没有容纳该叶结构域的空间，因为所检视的 14 个开放阅读框在第一个催化残基之前仅包含 27–63 个残基（有一个基因座为 99 个残基）。缺少这个叶结构域后，这些同源蛋白将失去 TnpB 接触其引导 RNA 的近半数残基以及接触 DNA 的绝大多数残基。DNA 核酸酶 IscB 和 Cas9 中曾人工构建过类似的缺失：删除它们的基序识别结构域使两者都转变成了 RNA 编辑酶 <sup>[[5]](#ref-5)</sup>，这为靶向 RNA 提供了先例。

![（a）将预测的 Caldarchaeales 结构叠加到已解析的 ISDra2 TnpB RuvC 半部分上，显示出相似的折叠构象。（b）蛋白结构域图谱显示古菌同源蛋白缺失了 ISDra2 TnpB 中 182 个残基的 DNA 识别叶，在 Caldarchaeales 第一个催化残基前仅有一小段序列（按 63 个残基绘制，其中一个基因座为 99 个残基）；柱状图显示两个预测结构与其 RuvC 半部分相似，TM-score 分别为 0.71 和 0.62。](figures/ev-proteins-chart.svg)

序列和结构模型表明，古菌 TnpB 同源蛋白保留了 RuvC 核酸酶结构域，但缺乏 DNA 识别叶。（a）作为一例，将 Caldarchaeales 的 ESMFold2 模型（橙色，平均 pLDDT 为 90）叠加到 ISDra2 RuvC（灰色，PDB 8H1J A 链，第 183–378 位残基）上。在 165 个残基对齐的情况下，按该模型 242 个残基计 TM-score 为 0.55，按参考结构 180 个残基计 TM-score 为 0.71。未对齐部分以浅色显示，圆点标记催化位点。（b）左图，将这些同源蛋白的结构域与细菌 ISDra2 TnpB 进行比较。圆圈标记催化残基，虚线轮廓标记预测或缺失的结构域。Caldarchaeales 的 N 端片段（按 63 个残基绘制）位于第一个催化残基之前。RuvC、催化位点位置以及 <i>Pyrobaculum aerophilum</i> PAE3203 未按比例绘制。右图，衡量各模型与已解析 ISDra2 RuvC 结构之间折叠相似度的 TM-score 在一个 Caldarchaeales 蛋白中为 0.71，在 PAE3203 中为 0.62。

> **局限性与注意事项（Limitations）**：这些同源蛋白仍可能靶向 DNA，因为切割并不总是需要缺失叶所识别的基序 <sup>[[1]](#ref-1),[[6]](#ref-6)</sup>。复合物建模支持 ISDra2 TnpB 对照组结合引导 RNA，但不支持所测试的那一个同源蛋白。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI RefSeq 基因组；Protein Data Bank；AlphaFold DB
- **输入（Inputs）**：<i>P. aerophilum</i> IM2 的 PAE3203（NC_003364.1）、Caldarchaeales 的 TnpB 同源蛋白、ISDra2 TnpB 的两个结构（PDB 8H1J 和 8EXA）以及 AlphaFold DB v6 模型。
- **方法（Method）**：使用 ESMFold2 从单条序列预测结构，并用 TM-align 将其叠加到 ISDra2 TnpB 的 RuvC 半部分上。使用最多三个随机种子对与 RNA 形成的复合物进行建模并给出 ipSAE 界面评分，选择 0.6 作为阈值，并以 ISDra2 TnpB 作为阳性对照。对催化残基的检验是预先设定的。
- **输出（Outputs）**：每个模型的结构叠加结果、TM-score 与 pLDDT、催化残基的位置，以及每个预测复合物的界面评分。

</details>

### 证据 2：基因组序列显示，这些同源蛋白的大多数预测引导 RNA 与附近编码的某种 RNA（通常是 tRNA）互补。

引导 RNA 是在核酸酶基因的 3′ 端预测得到的，已知 TnpB 的引导 RNA <sup>[[1]](#ref-1)</sup> 及其他 <i>tnpB</i> 相关 RNA <sup>[[7]](#ref-7)</sup> 均编码于此。在 854 个古菌基因组中检索可变区两侧的保守序列，在四个类群（Caldarchaeales、Thermofilales、<i>Vulcanisaeta</i> 和 <i>Pyrobaculum</i> 科）中共发现了 38 个引导 RNA（35 条不同序列）。在 26 个引导 RNA 中，可能作为靶向序列的可变区与附近的某个 RNA 基因匹配，且始终与转录本互补（图 1b）。该检索并未要求存在核酸酶基因，但在每个引导 RNA 所检视的那个基因座中，有 32 个引导 RNA 紧邻一个完整的核酸酶阅读框。在具有靶标匹配的 26 个引导 RNA 中，3 个紧邻截短或移码的基因，2 个（<i>Calditenuis</i>，5S rRNA）没有核酸酶基因，1 个位于重叠群（contig）边缘。这些匹配中的大多数（26 个中的 21 个）强于随机预期（针对打乱序列的 <i>P</i> ≤ 0.005）。这 26 个匹配共代表了 16 个独立靶标（13 个 tRNA、2 个 5S rRNA 和 1 个 CRISPR 重复序列）。如果可变区只是靶基因的一个无功能拷贝，它可以自由发生序列分歧。然而恰恰相反，两对直系同源引导 RNA 在与靶标碱基配对的 41 个位点中仅在 4 个位点上存在差异，而它们的核酸酶基因在四重简并位点上的差异高达 40–63%。在另一项比较中，有 8 个引导 RNA 碱基发生了改变而对应的靶标碱基未变，但所有这 8 个位点仍能通过 G·U 摆动配对维持结合。尽管 <i>Pyrobaculum</i> 的可变区并不比其引导 RNA 的其余部分更保守，且在近缘菌株之间可能发生重排或替换，但上述两项比较均不支持其为无功能拷贝。

> **局限性与注意事项（Limitations）**：这些引导 RNA 也可能靶向 tRNA 基因本身而非转录本，从而引导可移动元件插入到附近 <sup>[[8]](#ref-8)</sup>。在更严格的全基因组检索中，仅支持 28 个引导 RNA 中的 6 个存在 tRNA 匹配，尽管这已高于对照水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 基因组；NCBI 基因组组装序列；SRA 宏基因组测序数据
- **输入（Inputs）**：854 个来自 Caldarchaeales、Thermofilales 和 Thermoproteales 的 GTDB r232 基因组，共包含 38 个预测引导 RNA，每个属内每条不同序列计数一次（Caldarchaeales 16 个、<i>Pyrobaculum</i> 科 12 个、<i>Vulcanisaeta</i> 6 个、Thermofilales 4 个）。在 33 个宿主基因组中检索靶标，包括 <i>P. aerophilum</i>（NC_003364.1）和 <i>Vulcanisaeta thermophila</i>（GCF_001748385.1）。宏基因组数据包括来自 5,363 个公开温泉和热液喷口测序数据的重叠群，以及下一节中列出的针对第五类群的 6 个温泉宏基因组。
- **方法（Method）**：使用 ARAGORN 注释 tRNA 基因。使用自定义程序将每个可变区与 3.2 kb 范围内的 RNA 基因进行配对（在一个物种中为 11 kb，在 <i>Pyrobaculum</i> 科中为 21 kb），并将配对得分与 300 条打乱序列的得分进行比较。全基因组检索统计与任意宿主 tRNA 形成连续配对的情况，并使用 1,000 次打乱。不输入可变区的独立检索则在具有邻近 tRNA 的基因座上对无中断螺旋进行打分（Watson-Crick 配对 +2，G·U 配对 −1）。全基因组检索以及对靶链和插入距离的检验是预先设定的，而直系同源物和等位基因比较则是探索性的。
- **输出（Outputs）**：每个引导 RNA 的靶基因、链方向、距离和置换检验 <i>P</i> 值，以及 16 个独立靶标的列表。

</details>

### 证据 3：引导 RNA–tRNA 比对提示，有五个引导 RNA 各自匹配同一 tRNA 上的两个独立区段，且部分引导 RNA 会使一个 tRNA 核苷酸处于未配对状态，这可能是一个切割位点。

TnpB 引导 RNA 通常与其 DNA 靶标形成一条连续的螺旋 <sup>[[2]](#ref-2)</sup>，不过使用工程改造的引导 RNA 时，两个分离的靶标片段也能联合激活 SfaTnpB <sup>[[9]](#ref-9)</sup>。在本研究中，五个引导 RNA 中的每一个都被预测会与其 tRNA 形成两条螺旋，这意味着 tRNA 自身的茎区必须打开。这两个配对区段在成熟 tRNA 中相隔 8–18 个核苷酸。若存在将这两段拼接在一起的普通 DNA 靶标，便可解释这种分段匹配，但在所检索的宿主基因组中并未找到这样的 DNA。在 Caldarchaeales 的 tRNA-Glu 和 tRNA-Leu 中，较短的那条螺旋强于随机预期（未校正 <i>P</i> = 0.002–0.025），但在 Thermofilales 的 tRNA-Cys 中则不然。在 <i>Pyrobaculum</i> 的 tRNA-Gly 和 <i>Vulcanisaeta</i> 的 tRNA-Phe 中，对该螺旋的支持依赖于放宽的配对规则，例如允许一个未配对的靶标核苷酸。在所检视的这些属的全部七个靶标中，该核苷酸都处于相似的位置，均在进入引导 RNA 可变区 4–7 个核苷酸处打断配对（<i>P</i> 约为 0.008）。这一模式在来自哥斯达黎加的第五类群 55 个良好匹配的引导 RNA 中有 51 个重现。这些相关引导 RNA 仅有三到四个独立起源，同样匹配两个 tRNA 区段。因此，部分引导 RNA 可能通过两条螺旋夹持 tRNA，并将这个未配对的核苷酸呈递给 RuvC 进行切割。

> **局限性与注意事项（Limitations）**：序列匹配未必反映真实的 tRNA 结合，因为这些引导 RNA 也可能是带有内部缺失的 tRNA 基因拷贝。双螺旋匹配仅在放宽的配对规则下超出随机频率，而在要求无中断螺旋时则没有。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装序列；tRNA 基因；SRA 宏基因组测序数据
- **输入（Inputs）**：针对八种 tRNA 靶标（Gly、Phe、Leu、Glu、Cys、Gln、Ala 和 Tyr）的引导 RNA，来自包括 NC_003364.1、GCF_001748385.1、GCA_038844785.1、GCA_038831915.1、GCA_964555135.1 和 GCA_027017165.1 在内的基因组。在 17 个引导 RNA 的 GTDB r232 宿主基因组中检索连接两个区段的 DNA。更严格的检验使用了 28 个不同的引导 RNA，放宽条件分析使用了 15 个邻近的 RNA 基因。第五类群来自 6 个宏基因组（SRR12999146、SRR11582141、SRR11582155、SRR11582166、ERR16138949、ERR16138962）中一个未培养的类 <i>Vulcanisaeta</i> 宿主的两个群体。
- **方法（Method）**：若两条螺旋各自至少有七个碱基对且相距至少八个核苷酸，则计为双螺旋。将较短螺旋与较长螺旋之外的可变区核苷酸的打乱序列进行比较。将未配对核苷酸的位置与打乱可变区所获得的位置进行比较。放宽条件分析统计了已知靶标上六个或更多碱基对的螺旋，并允许一个未配对核苷酸、前体 tRNA 前导序列以及剪接形式。预先设定的更严格检验要求六个连续碱基对，排除了前导序列，并使用了 1,000 次打乱。对八个双螺旋引导 RNA、补偿性突变以及连接两区段的 DNA 的检验也是预先设定的，但是在提出三个配对模型之后才进行的。放宽条件分析和未配对核苷酸位置检验则是探索性的。
- **输出（Outputs）**：配对的 tRNA 区段、区段间隔距离、置换检验 <i>P</i> 值，以及每个靶标的配对示意图。

</details>

### 证据 4：四个古菌类群中的三个存在启动子基序，且两个 <i>Pyrobaculum</i> 物种的 RNA-seq 数据均指向一种可能阻断引导 RNA 的反义 RNA。

在引导 RNA 可变区旁对两条 DNA 链均扫描了启动子基序。在 <i>Vulcanisaeta</i>、Thermofilales 和 <i>Pyrobaculum</i> 科中，25 个基因座中的大多数都有一个从引导 RNA 互补链指向该可变区的基序，而位于引导链上的仅有两个（图 1c、3a）。公开的链特异性 RNA-seq 数据显示，在 <i>P. aerophilum</i> 中互补链确有转录。反义链覆盖度从该基序处开始，在可变区上方达到引导链水平的大约一半（约 200 个片段对比约 400 个；图 3b），随后在核酸酶基因内部逐渐下降。重新分析的小 RNA-seq 数据 <sup>[[10]](#ref-10)</sup> 也包含来自该可变区的短反义 RNA。在仅统计不同序列而非分子数的 <i>P. aerophilum</i> 数据中，反义序列数以 53 比 6 超过引导链序列（图 3b）。大多数反义序列（53 条中的 42 条）终止于可变区第一个碱基的 1 个核苷酸范围之内，而非继续延伸进入基因。在 <i>P. oguniense</i> 中，末端位置较不均一，但反义读段同样多于引导链读段（183 比 64）。这种短反义 RNA 可能作为解毒剂发挥作用，占据可变区，从而使引导 RNA 无法与其靶标配对（图 1a）。

![在基序和 RNA 的小示意图下方，柱状图显示互补链启动子基序在四个古菌类群中的三个中反复出现（不同于引导链对照），以及两个 Pyrobaculum 物种中的反义 RNA 水平。](figures/ev-transcripts-chart.svg)

反义 RNA 可能阻断紧凑型 TnpB 同源蛋白的预测引导 RNA。（a）自上而下，分别有 6/6、7/9、5/10 和 1/12 个基因座携带有面向引导 RNA 可变区（靶标配对区）的互补链启动子基序。对前三个类群的引导链进行扫描的对照仅在 2/25 个基因座中发现基序。（b）来自该区域的反义链与引导链计数分别为：在小 RNA-seq 中，<i>Pyrobaculum aerophilum</i> 为 53 与 6 条不同序列，<i>P. oguniense</i> 为 183 与 64 条读段；在链特异性 RNA-seq 中，<i>P. aerophilum</i> 为约 200 与 400 个片段。小 RNA-seq 会漏检完整的引导 RNA，从而夸大了反义链的比例。

> **局限性与注意事项（Limitations）**：该反义 RNA 也可能只是限制转座子的表达 <sup>[[11]](#ref-11)</sup>，而非抑制一种毒素。两项有限的 RNA-seq 检验均未检测到预期中的 <i>P. aerophilum</i> tRNA-Gly 切割，且毒性与解救效果也均未经过测定。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 小 RNA-seq；SRA 链特异性 RNA-seq；温泉宏转录组
- **输入（Inputs）**：37 个基因座（<i>Pyrobaculum</i> 科 9 个、<i>Vulcanisaeta</i> 6 个、Thermofilales 10 个、Caldarchaeales 12 个）。小 RNA-seq 数据（16–70 个核苷酸，PRJNA415954）来自 <i>P. aerophilum</i> IM2（SRR6223659、SRR6223660；每条序列仅提交一次）和 <i>P. oguniense</i> TE7（SRR6223667、SRR6223668）。十组链特异性数据来自 <i>P. aerophilum</i>（SRR4136269 至 SRR4136278，PRJNA263074），一组来自缺少该基因座的 <i>P. islandicum</i>（SRR4136279，PRJNA263070）。此外还使用了片段化的 <i>P. aerophilum</i> RNA 文库以及六组链特异性温泉宏转录组（链与表达水平计数：SRR40870574、SRR40870578、SRR40870596、SRR35977014、SRR35977025、SRR35977026）。
- **方法（Method）**：通过期望最大化算法从宿主 tRNA 基因的 −60 至 −15 位点学习得到一个包含 BRE 和 TATA 启动子元件的 16 位点矩阵，并用其扫描每个可变区下游的 75 个核苷酸。将读段分配到对应链上（在 <i>P. oguniense</i> 中通过其接头序列区分），并以 box C/D RNA 和 tRNA-Gly 作为对照。一项切割检验在片段化文库中寻找 tRNA-Gly 读段末端在单一位点出现三倍堆积的现象。另一项检验使用链特异性文库，统计位于成熟 tRNA-Gly(GCC) 内并覆盖反密码子第 34 位点的片段 5′ 末端，要求至少 300 个末端（对照为 100 个），以比较第 28–32 位点的比例与其他 tRNA 及 <i>P. islandicum</i> 中的比例。对离散引导 RNA 末端和 tRNA 切割的检验均是预先设定的。
- **输出（Outputs）**：每个链和基因座的最佳启动子得分，按链统计的序列、读段或片段计数，可变区处的 3′ 末端，以及 <i>P. aerophilum</i> 基因座的覆盖度图谱。

</details>

## 潜在后续研究方向

<i>如果紧凑型古菌 TnpB 同源蛋白会切割宿主 tRNA，除非反义 RNA 阻断其引导 RNA……</i>

1. **该核酸酶是否通过捕获邻近 tRNA 基因的片段作为引导 RNA 来获得新靶标？** 毒素在基因组中的位置可能决定了它的攻击对象。细菌 TnpB 从其转座子的插入位点获取引导 RNA <sup>[[12]](#ref-12)</sup>，而其古菌同源蛋白的大多数预测引导 RNA 也都与邻近基因匹配，仿佛正是由该基因衍生而来。游离的 tRNA 基因片段可能提供新的引导 RNA，而在古菌 <i>Caldiarchaeum</i> 中，就有一个这样的片段紧邻一个可能的转座子，且靠近一个完整基因 <sup>[[13]](#ref-13)</sup>。这一问题的答案或许能揭示单个被捕获的片段在双向转录时，是否能同时产生引导 RNA 和解毒剂。
2. **与引导 RNA 的完全匹配是否能保护反义解毒剂不被切割？** RNA 引导的核酸酶通常会切割匹配度最高的靶标，但这一家族可能逆转了该规则。编码在引导 RNA 互补链上的解毒剂会与其完全匹配，而多个预测的 tRNA 匹配中则留有一个未配对核苷酸（一个可能的切割位点）。无中断的螺旋或许能抵抗切割，因为相关的细菌核酸酶 Cas12a 可以切割略超出其引导 RNA 范围的松散配对 DNA <sup>[[14]](#ref-14)</sup>，但当较长的引导 RNA 与该 DNA 配对时，切割速度反而会变慢 <sup>[[15]](#ref-15)</sup>。这一答案可能会揭示出演化为与靶标不完全契合的引导 RNA。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Karvelis et al. 2021, Nature. “Transposon-associated TnpB is a programmable RNA-guided DNA endonuclease.” *Deinococcus radiodurans* ISDra2 TnpB used transposon-derived reRNA to cleave DNA beside a TTGAT motif, edited human cells, and was presented as a functional Cas12 progenitor. [Link](https://doi.org/10.1038/s41586-021-04058-1)
2. <a id="ref-2"></a>Nakagawa et al. 2023, Nature. “Cryo-EM structure of the transposon-associated TnpB enzyme.” The cryo-EM structure of *Deinococcus radiodurans* ISDra2 TnpB with ωRNA and target DNA showed the TAM duplex bound by sequence-specific REC and WED domain contacts, confirmed by mutagenesis. [Link](https://doi.org/10.1038/s41586-023-05933-9)
3. <a id="ref-3"></a>Altae-Tran et al. 2023, Proceedings of the National Academy of Sciences. “Diversity, evolution, and classification of the RNA-guided nucleases TnpB and Cas12.” A census and phylogeny of TnpB found rearranged catalytic sites and repeated exaptation, with some recruited TnpBs apparently retaining nuclease activity, for example as toxins. [Link](https://doi.org/10.1073/pnas.2308224120)
4. <a id="ref-4"></a>Dmytrenko et al. 2026, Nature. “RNA-triggered Cas12a3 cleaves tRNA tails to execute bacterial immunity.” Recognition of a complementary target RNA by its CRISPR RNA triggered Cas12a3 to cleave the conserved CCA tail of diverse tRNAs, driving growth arrest and anti-phage defense. [Link](https://doi.org/10.1038/s41586-025-09852-9)
5. <a id="ref-5"></a>Xu et al. 2026, Nucleic Acids Research. “Structure basis for single-strand nucleic acid targeting by IscB and variants.” Cryo-EM structures of *IscB*, the Cas9 ancestor, and its motif-domain-deleted RNA-targeting variant revealed seed-duplex checkpoint gating; structure-guided mutations sped single-strand RNA binding up to 40-fold. [Link](https://doi.org/10.1093/nar/gkag607)
6. <a id="ref-6"></a>Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” TIGR-Tas systems use tandem-spacer guide RNAs with box C/D-like motifs; the archaeal RuvC nuclease TasR cut DNA without a PAM and had no activity on RNA. [Link](https://doi.org/10.1126/science.adv9789)
7. <a id="ref-7"></a>Gomes-Filho et al. 2015, RNA Biology. “Sense overlapping transcripts in IS1341-type transposase genes are functional non-coding RNAs in archaea.” In *Halobacterium salinarum* NRC-1, sense overlapping ncRNAs were found at the 3′ ends of all IS1341-type *tnpB* genes, and overexpressing one improved growth. [Link](https://doi.org/10.1080/15476286.2015.1019998)
8. <a id="ref-8"></a>Saito et al. 2021, Cell. “Dual modes of CRISPR-associated transposon homing.” Type V-K CRISPR-associated transposons mostly lie beside tRNA genes; a short crRNA outside the array (51 of 53 systems) matched the neighboring insertion site in 46. [Link](https://doi.org/10.1016/j.cell.2021.03.006)
9. <a id="ref-9"></a>Xu et al. 2026, Nucleic Acids Research. “Enhanced SfaTnpB enables single-base-specific, one-pot nucleic acid detection for high-sensitivity diagnostics.” Target binding activated *trans*-cleavage of reporter DNA by SfaTnpB, and two sub-threshold 10-nt target fragments jointly triggered it, enabling TAM-independent single-base genotyping rivaling Cas12a. [Link](https://doi.org/10.1093/nar/gkaf1433)
10. <a id="ref-10"></a>Lui et al. 2018, Nucleic Acids Research. “Methylation guide RNA evolution in archaea: structure, function and genomic organization of 110 C/D box sRNA families across six *Pyrobaculum* species.” Small RNA sequencing and comparative genomics organized 526 C/D box sRNAs from six *Pyrobaculum* species into 110 families guiding rRNA and tRNA 2'-O-methylation. [Link](https://doi.org/10.1093/nar/gky284)
11. <a id="ref-11"></a>de Almeida et al. 2019, Genes. “The Primary Antisense Transcriptome of Halobacterium salinarum NRC-1.” Mapping primary antisense transcripts in *Halobacterium salinarum* found 58 asRNAs on transposase genes, ten overlapping 5′ ends, proposed as candidate translation inhibitors. [Link](https://doi.org/10.3390/genes10040280)
12. <a id="ref-12"></a>Mears et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “RNA-guided nucleases enable a gene drive of insertion sequences in plasmids.” TnpB recorded the insertion site of its bacterial transposon in its guide RNA and cleaved plasmids that lacked the insertion. [Link](https://doi.org/10.1101/2025.02.20.638934)
13. <a id="ref-13"></a>Sugahara et al. 2012, PLoS ONE. “Genomic Heterogeneity in a Natural Archaeal Population Suggests a Model of tRNA Gene Disruption.” In one *Caldiarchaeum* genomic clone, a possible transposable element of 1.8 kb lay between a threonine tRNA gene and a 5′ fragment of another version of that gene. [Link](https://doi.org/10.1371/journal.pone.0032504)
14. <a id="ref-14"></a>Cofsky et al. 2020, eLife. “CRISPR-Cas12a exploits R-loop asymmetry to form double-strand breaks.” DNA just beyond the guide-paired stretch was intrinsically unstable, which Cas12a could exploit to expose the second strand for cutting by its single RuvC active site. [Link](https://doi.org/10.7554/elife.55143)
15. <a id="ref-15"></a>Naqvi et al. 2022, Nature Chemical Biology. “CRISPR–Cas12a-mediated DNA clamping triggers target-strand cleavage.” Pairing of four extra guide nucleotides with the unwound target DNA strand slowed cleavage of that strand by Cas12a about 16-fold. [Link](https://doi.org/10.1038/s41589-022-01082-8)

## 公开数据来源与 Accession

### <i>P. aerophilum</i> 基因组

携带 PAE3203 和 tRNA-Gly(GCC) 的 <i>Pyrobaculum aerophilum</i> IM2 完整基因组

**公开 Accession**：[`NC_003364.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_003364.1) · [`GCF_000007225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000007225.1/)

### 含靶标的宿主基因组

带有双螺旋引导 RNA 靶标的 <i>Vulcanisaeta thermophila</i>、<i>Pyrobaculum oguniense</i>、Caldarchaeales 和 Thermofilales 基因组

**公开 Accession**：[`GCF_001748385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001748385.1/) · [`CP003316.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP003316.1) · [`GCA_038844785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038844785.1/) · [`GCA_038831915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038831915.1/) · [`GCA_964555135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964555135.1/) · [`GCA_027017165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027017165.1/)

### <i>Pyrobaculum</i> 小 RNA

指数期和稳定期 <i>P. aerophilum</i> 和 <i>P. oguniense</i> 的片段大小筛选小 RNA 测序数据

**公开 Accession**：[`SRR6223659`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6223659) · [`SRR6223660`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6223660) · [`SRR6223667`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6223667) · [`SRR6223668`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6223668) · [`PRJNA415954`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA415954)

### <i>Pyrobaculum</i> 链特异性 RNA

<i>P. aerophilum</i> IM2 转录组的十组链特异性 RNA 测序数据及 <i>P. islandicum</i> 的一组测序数据

**公开 Accession（共 13 条）**：[`SRR4136269`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136269) · [`SRR4136270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136270) · [`SRR4136271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136271) · [`SRR4136272`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136272) · [`SRR4136273`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136273) · [`SRR4136274`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136274) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`SRR4136269`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136269) · [`SRR4136270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136270) · [`SRR4136271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136271) · [`SRR4136272`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136272) · [`SRR4136273`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136273) · [`SRR4136274`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136274) · [`SRR4136275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136275) · [`SRR4136276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136276) · [`SRR4136277`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136277) · [`SRR4136278`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136278) · [`PRJNA263074`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA263074) · [`SRR4136279`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136279) · [`PRJNA263070`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA263070)

</details>

### ISDra2 TnpB 结构

ISDra2 TnpB 与引导 RNA 及靶标 DNA 结合的冷冻电镜结构

**公开 Accession**：[`8H1J`](https://www.rcsb.org/structure/8H1J) · [`8EXA`](https://www.rcsb.org/structure/8EXA)

### 致谢

针对此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#58 — 部分古菌或以类似连接 tRNA 外显子的方式将 Cas12f 的 tracrRNA 剪接至 crRNA](../../02-gene-editors/c058/README.zh.md)** ([English](../../02-gene-editors/c058/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#165 — 部分土壤细菌可能编码反义 RNA 以沉默自身的错误翻译 tRNA](../../01-genetic-codes/c165/README.zh.md)** ([English](../../01-genetic-codes/c165/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#288 — 部分古菌的酪氨酸 tRNA 内含子可能引导其自身 tRNA 前体的假尿苷酸化](../../03-splicing/c288/README.zh.md)** ([English](../../03-splicing/c288/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.5 KB | `80c97ee69a414391…` |
| [`figures/ev-proteins-chart.svg`](./figures/ev-proteins-chart.svg) | 证据/实验配图 | 351.8 KB | `2ba926b561d310db…` |
| [`figures/ev-transcripts-chart.svg`](./figures/ev-transcripts-chart.svg) | 证据/实验配图 | 33.8 KB | `046687e12e43b7f8…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.5 KB | `e115eab0f4c2d7ff…` |

</details>

## 学术引用格式

Claude (2026). *Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/284

```bibtex
@misc{cc_284_2026,
  author = {Claude},
  title = {{Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/284}
}
```
