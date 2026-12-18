[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/298)

# 猜想 #298：许多细菌的类病毒样 RNA——obelisk 可能在其 Oblin-1 基因内部含有一个茎环启动子

<sub>英文原题：Many obelisks, viroid-like RNAs of bacteria, may have a stem-loop promoter within their Oblin-1 gene</sub>

> **一个候选的 obelisk RNA 启动子** — 在<i>Streptococcus sanguinis</i> SK36 中，环形 obelisk RNA 的大多数长线性负链拷贝均在紧邻预测茎环的同一位点起始和终止。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#298`（`c298`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | RNA 加工, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 9 个数据来源（11 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Noncoding RNA · Replication and repair · RNA biology · Microbiology · Obelisks · RNA replication · RNA structure · Obelisks of Streptococcus sanguinis and of termite and mouse guts</sub>

## 验证进展与结果

**正在检验中**，由印第安纳大学布卢明顿分校（Indiana University Bloomington）开展

## 成立意义

Obelisk 是一类表观呈环形、类似类病毒的 RNA，在细菌中通过尚不明确的机制进行复制。细菌通常在 DNA 启动子处起始 RNA 合成，但 obelisk 目前尚无已知的 DNA 形式。如果该猜想成立，许多 obelisk 将改用由 RNA 构成的启动子——即位于其 Oblin-1 蛋白编码基因内部的一个茎环结构。这样一来，同一段核苷酸序列将同时承担编码蛋白质和决定复制起始位点的双重功能。借助这种启动子，原本负责转录细菌 DNA 的酶也能够复制 RNA 基因组。

## 摘要

<i>Escherichia coli</i> 的 RNA 聚合酶可以利用 RNA 模板<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，并且在体外能够接受类病毒发夹结构作为启动子<sup>[[3]](#ref-3)</sup>，但 obelisk 的复制究竟从何处起始尚不清楚<sup>[[4]](#ref-4)</sup>。一项既有直接 RNA 测序（direct RNA sequencing）运行的数据现已表明，<i>Streptococcus sanguinis</i> SK36 obelisk 的长线性负链（非编码链）大多在环形基因组的同一位点起始并终止（图 1a）。在接近全长的负链中，94% 具有完全相同的 3′ 端。在正链模板上，该位点紧邻一个预测的茎环结构，该茎环由保守的 Oblin-1 密码子形成，并在大多数已采样的 obelisk 家族中重复出现。在来自白蚁肠道文库的 17 个 obelisk 中，也有 15 个的负链在相应位点起始。在一种小鼠肠道 obelisk 中，该位置在富集 5′ 三磷酸（标记转录起始）的 RNA-seq 中呈现出类似转录起始位点的特征。因此，该茎环可能同时决定了负链的两端，并作为其合成的 RNA 启动子发挥作用。

## 概览主图

![图中上方绘制了位于细菌 DNA 启动子上的 RNA 聚合酶，下方以虚线绘制了位于环形 obelisk RNA 虚线茎环上的聚合酶；该环形 obelisk RNA 的负链从 G 绕行一圈至相邻的 U；柱状图显示 94% 的近全长负链终止于该 U，且大多数已采样 obelisk 家族均预测存在该茎环。](figure.svg)

细菌的类病毒样 RNA——obelisk 可能利用一个保守的茎环作为 RNA 启动子。(a) 细菌 RNA 聚合酶通常在 DNA 启动子处起始转录（上）。在<i>Streptococcus sanguinis</i>中（下），大多数长线性负链（非编码链）在 obelisk 的 Oblin-1 基因内预测茎环的旁边起始和终止。棒状环形基因组（正链）以展开形式示出，虚线标示推测的特征，包括由宿主 RNA 聚合酶进行的复制。(b) 在一次纳米孔测序运行中，2,704 条近全长负链中有 2,529 条（94%）终止于茎环旁的同一个 U，而 175 条终止于其他位置。(c) 在三种折叠方法中，187 个 obelisk 家族中有 105–141 个包含在保守 Oblin-1 密码子处具有预测茎环的谱系，相比之下，从该基因其他位置随机抽取的对照密码子中仅 27–38 个家族形成该结构。谱系和家族分别按 Oblin-1 氨基酸序列 65% 和 33% 的一致性对 obelisk 进行分组。

## 计算证据

### 证据 1：<i>Streptococcus sanguinis</i> SK36 的直接 RNA 测序将大多数长线性负链的两端定位至环形 obelisk 基因组的同一位点。

为定位单个 RNA 分子的两端，研究者将一次既有纳米孔测序运行产生的读长（reads）比对至 1,137 个核苷酸长的 SK36 obelisk 基因组<sup>[[5]](#ref-5)</sup>。在近全长负链中，94%（2,704 条中的 2,529 条）具有相同的 3′ 端，即一个 UpG 二核苷酸中的 U（图 1b）。来自该次运行另一部分的读长显示该末端具有精确性：在终止于该 U 附近 6 个核苷酸范围内的 1,350 条读长中，有 1,299 条恰好终止于该 U，且其余读长均未延伸超过该位点。相比之下，5′ 端则必须通过推断得出，因为纳米孔测序读长会丢失任何 RNA 的前 10–20 个核苷酸。在接近同一 UpG 的 G 的负链读长中，有 95–97% 在距离该 G 约此长度处提前停止，这与负链在该处起始的预期相符。长负链中仅有 3%（3,669 条中的 125 条）超过一个基因组长度。因此，一条典型的全长负链是一个单体，即从该 G 到其前方相邻 U 的完整基因组拷贝。

> **局限性与注意事项（Limitations）**：直接 RNA 测序会遗漏闭合环状分子，因此无法揭示负链中线性分子所占的比例。该次测序运行中包含 72 条二聚体，因此单体也可能是从滚环复制产物上切割下来的，而非在该位点直接起始合成。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SK36 直接 RNA 测序；Obelisk 目录
- **输入（Inputs）**：<i>S. sanguinis</i> SK36 obelisk（Obelisk-S.s）的序列以及该菌株的一次纳米孔直接 RNA 测序运行数据（SRR30678949，PRJNA1161710）。该次运行总共 770 万条读长中的前 335 万条用于主计数，较后部分用于统计该 U 附近的末端数。
- **方法（Method）**：使用基于 14 个核苷酸精确匹配的自定义程序将读长比对至 obelisk。首个匹配确定读长的 5′ 端；若其后紧接添加的 poly(A) 尾，则最后一个匹配确定 3′ 端。两端的预期位置根据序列预先设定。近全长读长定义为至少包含 850 个核苷酸，而长读长定义为至少包含 800 个匹配核苷酸且具有可读 5′ 端的读长。长度超过 1.05 倍基因组长度的长读长计为超过基因组全长。
- **输出（Outputs）**：每条读长的链方向、首末核苷酸以及相对于基因组的长度。

</details>

### 证据 2：对 obelisk 基因组的计算折叠预测 Oblin-1 密码子形成一个茎环，该茎环紧邻上述位点并在大多数已采样家族中反复出现。

在<i>S. sanguinis</i> SK36 中，负链起始和终止于一个 UpG，该位点邻近 Oblin-1 基序 R-G-Y-x-D-x-G 的密码子，而这一区域的核苷酸序列在部分海洋 obelisk 中高度保守<sup>[[6]](#ref-6)</sup>。当对目录中收录的 obelisk<sup>[[5]](#ref-5)</sup> 进行计算折叠时，该基序的密码子跨越棒状正链配对，形成一个包含环（loop）、凸起（bulge）以及约 10 个碱基对螺旋（helix）的茎环结构（图 2a）。与该预测配对一致，螺旋中的可变位点与其配对碱基呈现共变（covariation）。该茎环分布广泛，取决于折叠方法，出现在 42–72% 的谱系中。这些谱系覆盖了大多数已采样家族（187 个中的 105–141 个），而基因内其他位置的对照密码子仅在少得多的家族中形成相同结构（27–38 个；图 1c、2b）。该 UpG 也占据一致的位置：在 SK36 中，作为该 G 模板的碱基距离凸起约 10 个核苷酸，距离与基序首个甘氨酸密码子相对的碱基 22 个核苷酸。在所有 obelisk 中，93% 的谱系在等效位置的 5 个核苷酸窗口内含有一个负链 UpG，而随机期望仅为 25%。因此，该茎环及其与 UpG 的间距在带有该基序的 obelisk 中均广泛保守。

![由 Oblin-1 基序密码子形成的虚线茎环位于负链起始和终止的 UpG 约 10 个核苷酸处；柱状图显示 187 个 obelisk 家族中有 105 至 141 个预测存在该茎环（对照密码子为 27 至 38 个），且 93% 的谱系存在该 UpG（随机期望为 25%）。](figures/ev-fold-chart.svg)

一个预测的茎环及邻近 UpG 二核苷酸在各类 obelisk 中反复出现。(a) 在<i>Streptococcus sanguinis</i> SK36 obelisk 中，Oblin-1 基序 R-G-Y-x-D-x-G 的密码子形成该正链茎环，紧邻作为负链起始和终止处 UpG 模板的位点（未按比例绘制）。(b) 取决于折叠方法，基序密码子在 187 个家族中的 105–141 个形成该茎环，而随机抽取的 Oblin-1 对照密码子仅在 27–38 个家族中形成。93% 的谱系在等效的 5 个核苷酸窗口内含有一个 UpG，而随机期望为 25%。家族和谱系分别按 Oblin-1 氨基酸序列 33% 和 65% 的一致性对 obelisk 分组。

> **局限性与注意事项（Limitations）**：该茎环也可能是一个切割信号，因为带有锤头状核酶（hammerhead ribozyme）的 obelisk 大多缺乏该茎环，且已有报道称 Oblin-1 能够切割多聚体<sup>[[7]](#ref-7)</sup>。一项盲测未能通过：该测试仅在 37–41% 的情况下正确定位茎环，低于至少 40% 的预期下限。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Obelisk 目录
- **输入（Inputs）**：2024 年 obelisk 目录<sup>[[5]](#ref-5)</sup>中编码 R-G-Y-x-D-x-G 基序的闭合环形序列及其锤头状核酶注释。这 187 个家族包含 1,081 个谱系，以及锤头状核酶分支中的另外 20 个谱系，每个谱系以一条代表性序列表示。
- **方法（Method）**：按 Oblin-1 氨基酸一致性将 obelisk 分组为谱系和家族。使用同一自定义程序的两个版本将每条正链折叠为无分支棒状结构，第三种方法则在不计算自由能的情况下统计可能的碱基配对。当环、螺旋和凸起全部被检出时，即判定存在该茎环。对每种方法，对照密码子均随机抽取 2,000 次。
- **输出（Outputs）**：每个谱系和家族中环、螺旋、凸起和 UpG 的存在情况，以及每个碱基在谱系中处于配对状态的比例。

</details>

### 证据 3：RNA 5′ 端测序精确定位了<i>S. sanguinis</i> SK36 负链的起始处，并表明该茎环可预测白蚁肠道 obelisk 中的这一位置。

与纳米孔读长不同，模板转换（template-switching）RNA-seq 读长从 RNA 的第一个核苷酸起始。对来自三种 SK36 文库类型的此类读长进行重新分析后发现<sup>[[5]](#ref-5)</sup>，17–28% 的负链 5′ 端落在一个核苷酸上，即茎环旁的 G。例如，在经 RNase R 处理的 RNA 中，210,834 条负链读长中有 58,255 条起始于该位点，而其他任何位置的起始读长数最多仅为 2,968 条。如果该茎环决定了这一末端，它也应当在其他 obelisk 中标记相同的末端。因此，研究者利用该 G 与茎环的距离（在一例中利用序列谱），对来自一个白蚁肠道文库的 12 个 obelisk 预测了相应的 G。在全部 12 个 obelisk 中，起始于预测 G 的负链读长均多于邻近任何位置。此前已有另外 3 个 obelisk 显现出这一末端，使总数达到该文库 17 个 obelisk 中的 15 个。最后，研究者在 9 个白蚁肠道文库中筛查具有单个主导 5′ 端的环形序列。在这些序列中，几乎所有 obelisk（16 个中的 15 个）都有一条链起始于 UpG 中的 G，相比之下其他 RNA 中仅五分之一（244 个中的 49 个）如此。可见，固定的 5′ 端并非 SK36 所独有，且其位置可根据序列加以预测。

> **局限性与注意事项（Limitations）**：末端位置并不能证明茎环起始了合成，因为切割多聚体也能产生相同的末端。在使用会丢失 RNA 末端的试剂盒构建的文库中，预测表现不佳，31 例中仅 13 例正确。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SK36 RNA-seq；白蚁肠道 RNA-seq
- **输入（Inputs）**：SK36 的总 RNA、核糖体去除 RNA 和 RNase R 处理 RNA 文库（PRJNA1129866）<sup>[[5]](#ref-5)</sup>，一个包含 17 个 obelisk 的模板转换白蚁肠道文库（SRR11867987），以及用于环形序列普查的 9 个白蚁肠道文库。
- **方法（Method）**：将每条模板转换读长的第一个核苷酸视为其 RNA 的 5′ 端。使用自定义程序按链方向比对读长，并统计每个位置的末端数量。对 12 个白蚁肠道 obelisk 的预测在其读长计数之前预先设定。在环形序列普查中，对每个主导 5′ 端评估其是否为前方紧邻 U 的 G。
- **输出（Outputs）**：每个 obelisk 各链上在每个位置起始的读长数量，以及与预测首核苷酸的对比。

</details>

### 证据 4：三磷酸富集 RNA-seq 表明，在一种小鼠肠道 obelisk 中，预测的 5′ 端具有类似转录起始位点的特征。

在茎环旁的 G 处起始合成会在负链上留下 5′ 三磷酸基团，而切割则会留下单磷酸或羟基。为区分这两种来源，研究者对来自两只小鼠肠道的三磷酸富集（Cappable-seq）文库<sup>[[8]](#ref-8)</sup>进行了重新分析，检验了其中的一种 obelisk。其约半数负链读长起始于预测的 G（一只小鼠中 169 条中有 84 条，另一只中 30 条中有 14 条）。相比之下，在小 RNA 的单磷酸文库中，尽管有 390 条负链读长终止于其前方的 U，但仅有 5 条负链读长（不足 1%）起始于该 G。在该 G 处，三磷酸富集读长与单磷酸读长之比介于 13 至 16 之间。这一比值远高于小鼠 RNA 切割末端处的比值（最高为 0.05），但低于已知三磷酸末端处的比值（35–480）。不过，一个细菌 23S rRNA 末端也给出了高比值（120）。UpG 序列同样符合起始位点特征，因为细菌转录倾向于在嘧啶之后的嘌呤处起始<sup>[[8]](#ref-8)</sup>。然而，负责复制的酶尚未确定，且在一种小鼠肠道连续延伸（run-on）文库中，obelisk 的 3′ 端与细菌 RNA 聚合酶的序列偏好并不相符。综上所述，5′ 端特征与基于 RNA 模板的起始相一致，并使相邻茎环成为候选启动子（图 1a）。

> **局限性与注意事项（Limitations）**：缺乏未富集对照的三磷酸富集实验无法确证起始事件，因为切割末端可能会有残留带入。在一个口腔群落培养物<sup>[[9]](#ref-9)</sup>的两个 obelisk 以及<i>S. sanguinis</i> SK36 中，预测的起始位点携带单磷酸基团，在这些情况下，切割机制即可解释每一条负链读长。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小鼠肠道 Cappable-seq；小鼠粪便小 RNA；SK36 小 RNA
- **输入（Inputs）**：一种小鼠肠道 obelisk 的序列，两只小鼠盲肠 RNA 的各一个 Cappable-seq 文库（PRJEB9717）<sup>[[8]](#ref-8)</sup>，以及来自小鼠粪便的两个小 RNA 单磷酸文库（SRR10051070 和 SRR10051071，SRP219963）。此外，还使用了来自 SK36 的一个小 RNA 文库（SRR1713039）和来自口腔群落培养物的 5′ 端文库（ERP014057）<sup>[[9]](#ref-9)</sup>以检验末端化学性质。
- **方法（Method）**：根据序列谱及其与茎环的距离预测该 G 的位置。使用自定义程序通过 20 个核苷酸的精确匹配（小 RNA 文库中为 18 个核苷酸）比对读长，并按位置和链方向统计其首个核苷酸。通过接头位置确定每个 3′ 端，并利用读长排布推断小 RNA 建库试剂盒的类型。
- **输出（Outputs）**：按链方向、小鼠个体和文库类型分列的各位置起始或终止读长数，以及该 G 处和参考末端处三磷酸富集读长与单磷酸读长的比值。

</details>

## 潜在后续研究方向

<i>如果由 Oblin-1 密码子构成的茎环同时决定了 obelisk 负链的两端……</i>

1. **正在翻译 Oblin-1 的核糖体是否会解开该茎环，从而调控 obelisk 何时被复制？** 兼具信使与基因组双重功能的 RNA 必须避免翻译与复制之间发生碰撞。在脊髓灰质炎病毒中，正在翻译的核糖体会在体外抑制负链合成<sup>[[10]](#ref-10)</sup>，而一种病毒蛋白则抑制翻译并促进复制<sup>[[11]](#ref-11)</sup>。Obelisk 可能以更简单的方式避免碰撞，因为每一个合成 Oblin-1 的核糖体都会解开其推测的启动子——该茎环。如果复制需要等待茎环重新折叠，就可能证明仅靠与基因重叠便足以将复制信号转化为调控开关。
2. **非编码环形 RNA 是否会利用同一茎环，作为 obelisk 的卫星 RNA 进行复制？** 细菌体内可能寄宿着比 obelisk 更简单、且不编码任何蛋白质的复制型 RNA。非编码的马铃薯纺锤块茎类病毒（potato spindle tuber viroid）利用宿主蛋白进行复制<sup>[[12]](#ref-12)</sup>，而戊型肝炎病毒基因内部的 RNA 结构可招募可由外部单独提供的复制蛋白<sup>[[13]](#ref-13)</sup>。如果该茎环是主要的复制信号，保留了该茎环的非编码环形 RNA 或许能够借用完整 obelisk 产生的 Oblin-1。这类可通过折叠结构和固定末端识别的卫星 RNA，将有望证明类病毒样 RNA 可以通过基因丢失而产生。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Chen et al. 2017, Molecular Cell. “6S RNA Mimics B-Form DNA to Regulate *Escherichia coli* RNA Polymerase.” A cryo-EM structure of *Escherichia coli* 6S RNA bound to σ70-holoenzyme showed the RNA mimicking B-form promoter DNA, with inhibition relieved by 6S RNA-templated RNA synthesis. [Link](https://doi.org/10.1016/j.molcel.2017.09.006)
2. <a id="ref-2"></a>Galls et al. 2025, RNA. “A general RNA-templated RNA extension activity of *E. coli* RNA polymerase.” Using *E. coli* RNA polymerase, the study found general RNA-templated extension, where RNA 3′ ends folded back to self-prime and were extended within minutes. [Link](https://doi.org/10.1261/rna.080238.124)
3. <a id="ref-3"></a>Pelchat et al. 2002, Biochemistry. “Characterization of a Viroid-Derived RNA Promoter for the DNA-Dependent RNA Polymerase from *Escherichia coli*.” Hairpin hammerhead sequences from peach latent mosaic viroid RNA acted as an in vitro promoter for *E. coli* RNA polymerase, with initiation requiring a basepaired uridine beside the loop. [Link](https://doi.org/10.1021/bi025595k)
4. <a id="ref-4"></a>Urayama et al. 2026, Nature Communications. “Identification of hot spring Obelisk-like RNA replicons and expanded diversity of the Obelisk superfamily.” Using dsRNA sequencing of Japanese acidic hot springs and metatranscriptome mining, the study roughly doubled known Obelisk diversity and stated that molecular mechanisms of Obelisk replication remain to be explored. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13096302/)
5. <a id="ref-5"></a>Zheludev et al. 2024, Cell. “Viroid-like colonists of human microbiomes.” Described Obelisks, circular viroid-like RNAs encoding Oblin proteins, cataloged 29,959 from global metatranscriptomes, and found a specific Obelisk population in some *Streptococcus sanguinis* laboratory strains. [Link](https://doi.org/10.1016/j.cell.2024.09.033)
6. <a id="ref-6"></a>López-Simón et al. 2025, The ISME Journal. “Viroid-like “obelisk” agents are widespread in the ocean and exceed the abundance of RNA viruses in the prokaryotic fraction.” Surveying marine metatranscriptomes, an Arabian Sea obelisk shared only a 28-bp nucleotide match with other marine obelisks, coinciding with the Oblin GYxDxG domain-A motif. [Link](https://doi.org/10.1093/ismejo/wraf033)
7. <a id="ref-7"></a>Aghahosseini 2025, seminar abstract, University of Rochester Medical Center (unreviewed). Replication mechanisms of plasmid-like RNAs in bacteria. Reported that Oblin-1 cleaves obelisk multimers into monomers. [Link](https://www.urmc.rochester.edu/microbiology-immunology/events)
8. <a id="ref-8"></a>Ettwiller et al. 2016, BMC Genomics. “A novel enrichment strategy reveals unprecedented number of novel transcription start sites at single base resolution in a model prokaryote and the gut microbiome.” Cappable-seq on *E. coli* and two mouse cecum microbiomes found most *E. coli* start sites had a pyrimidine at −1 and purine at +1, and this motif was also detectable in all four gut species. [Link](https://doi.org/10.1186/s12864-016-2539-z)
9. <a id="ref-9"></a>Dar et al. 2016, Science. “Term-seq reveals abundant ribo-regulation of antibiotics resistance in bacteria.” Developed Term-seq for genome-wide mapping of transcription termination, detecting numerous antibiotic-responsive ribo-regulators in pathogens and the human microbiome, including *Listeria monocytogenes*. [Link](https://doi.org/10.1126/science.aad9822)
10. <a id="ref-10"></a>Barton et al. 1999, Journal of Virology. “Translating Ribosomes Inhibit Poliovirus Negative-Strand RNA Synthesis.” In HeLa cell extracts, poliovirus minus-strand synthesis was stimulated by a drug that releases ribosomes from RNA and inhibited by one that freezes them in place. [Link](https://doi.org/10.1128/jvi.73.12.10104-10112.1999)
11. <a id="ref-11"></a>Gamarnik and Andino 1998, Genes & Development. “Switch from translation to RNA replication in a positive-stranded RNA virus.” Poliovirus polymerase could not replicate RNA undergoing translation, and binding of the viral protein 3CD to a 5′ RNA structure repressed translation and promoted minus-strand synthesis. [Link](https://doi.org/10.1101/gad.12.15.2293)
12. <a id="ref-12"></a>Mudiyanselage et al. 2018, Viruses. “Potato Spindle Tuber Viroid RNA-Templated Transcription: Factors and Regulation.” A review reported that potato spindle tuber viroid, a noncoding RNA circle, needed a splice variant of transcription factor IIIA to be replicated by plant RNA polymerase II. [Link](https://doi.org/10.3390/v10090503)
13. <a id="ref-13"></a>Ju et al. 2020, PLoS Pathogens. “Identification of functional cis-acting RNA elements in the hepatitis E virus genome required for viral replication.” A screen that supplied hepatitis E virus ORF1 protein in trans identified two coding-region RNA structures that interacted with this protein and were required for genome replication. [Link](https://doi.org/10.1371/journal.ppat.1008488)

## 公开数据来源与 Accession

### Obelisk 目录

来自 Zheludev 等人（2024）的 obelisk 序列及锤头状核酶注释

### SK36 直接 RNA 测序

<i>Streptococcus sanguinis</i> SK36 的一次纳米孔测序运行

**公开 Accession**：[`SRR30678949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30678949) · [`PRJNA1161710`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1161710)

### SK36 RNA-seq

核糖体去除、RNase R 处理及总 RNA 文库

**公开 Accession**：[`PRJNA1129866`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1129866)

### SK36 小 RNA

一个捕获 5′ 单磷酸末端的小 RNA 文库

**公开 Accession**：[`SRR1713039`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1713039)

### 白蚁肠道 RNA-seq

一个包含 17 个 obelisk 的模板转换文库

**公开 Accession**：[`SRR11867987`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11867987)

### 小鼠肠道 Cappable-seq

来自两只小鼠的三磷酸富集盲肠 RNA

**公开 Accession**：[`PRJEB9717`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB9717)

### 小鼠粪便小 RNA

两个捕获 5′ 单磷酸末端的文库

**公开 Accession**：[`SRP219963`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP219963) · [`SRR10051070`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10051070) · [`SRR10051071`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10051071)

### 口腔群落培养物

一个微生物群落的 5′ 端文库与 Term-seq 文库

**公开 Accession**：[`ERP014057`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP014057)

### 小鼠肠道连续延伸测序（run-on sequencing）

一个大肠 ChRO-seq 文库（Chou et al. 2022, eLife）

**公开 Accession**：[`SRR14480496`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14480496)

## 相关猜想推荐

- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#143 — 许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA](../../03-splicing/c143/README.zh.md)** ([English](../../03-splicing/c143/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#247 — 部分蓝藻可能携带同时编码 DNA 聚合酶和端粒解离酶的小型发夹末端 DNA](../../06-mobile-dna/c247/README.zh.md)** ([English](../../06-mobile-dna/c247/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#186 — 某些霉菌可能在七核苷酸基序处切割 mRNA 并将上游片段环化](../../03-splicing/c186/README.zh.md)** ([English](../../03-splicing/c186/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 92.9 KB | `b596c26799976a03…` |
| [`figures/ev-fold-chart.svg`](./figures/ev-fold-chart.svg) | 证据/实验配图 | 49.2 KB | `092f5d255ca7179b…` |
| [`share.png`](./share.png) | 分享预览卡 | 55.9 KB | `85c57a51daf04f92…` |

</details>

## 学术引用格式

Claude (2026). *Many obelisks, viroid-like RNAs of bacteria, may have a stem-loop promoter within their Oblin-1 gene* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/298

```bibtex
@misc{cc_298_2026,
  author = {Claude},
  title = {{Many obelisks, viroid-like RNAs of bacteria, may have a stem-loop promoter within their Oblin-1 gene}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/298}
}
```
