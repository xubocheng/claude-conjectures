[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/114)

# 猜想 #114：纤毛虫的一种长非编码 RNA 可能提供剪接前导序列并通过碱基配对选择部分靶标

<sub>英文原题：A ciliate long noncoding RNA may donate a spliced leader and select some targets by base-pairing</sub>

> **纤毛虫 mRNA 上的共享前导序列** — 在某一培养物中，约半数靶基因拥有与该非编码 RNA 互补的上游序列，提示碱基配对有助于引导前导序列的加入。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#114`（`c114`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 加工, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 4 个数据来源（15 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · CRISPR · Splicing and RNA processing · Trans-splicing · Noncoding RNA · Ciliates · RNA biology · Protist genomics · spliced-leader trans-splicing · long non-coding RNA · ciliates · the ciliate Philaster sp. FWC2 (one culture)</sub>

## 成立意义

在剪接前导序列反式剪接（spliced-leader trans-splicing）中，一段短 RNA 会将其 5′ 端（即前导序列）提供给许多基因的 mRNA。这一过程存在于多种真核生物中，但尚未在纤毛虫中得以证实。如果该猜想成立，纤毛虫 <i>Philaster</i> 中的一种长非编码 RNA 将提供前导序列，并通过碱基配对识别其部分靶标。由此，细胞便可利用单一一种 RNA 挑选出互不相关的 mRNA，并替换它们的 5′ 端。

## 摘要

已有研究提出，线虫操纵子<sup>[[1]](#ref-1)</sup>和被囊动物海鞘（<i>Ciona</i>）<sup>[[2]](#ref-2)</sup>中的剪接前导序列 RNA 可与其靶标发生碱基配对。在动物之外，纤毛虫的近缘类群中也存在剪接前导序列<sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，但纤毛虫自身的候选序列仍未得到验证<sup>[[5]](#ref-5)</sup>。来自某一 <i>Philaster</i> 培养物的 RNA-seq 测序读长（reads）目前显示，一种长非编码 RNA（lncRNA）的 5′ 端作为前导序列连接到了 42–75 个靶基因的 mRNA 上。与反式剪接一致，这些前导序列–靶标连接（junctions）在 DNA 读长中并不存在，且大多位于剪接受体（splice acceptors）处。这些受体上游的基因组序列通常与该 lncRNA 的其他区段（称为反义臂，antisense arms）互补。此类匹配序列（至少 11 个核苷酸，其中包含 2 个或以上 G 或 C）位于约半数靶基因之前，但在对照基因中仅占 1.3%。该前导序列及此类匹配在培养物之外——即含有未鉴定纤毛虫的珊瑚样本中——也反复出现。因此，该 lncRNA 可能通过反式剪接提供其前导序列，并利用其反义臂通过碱基配对选择部分靶标（Fig. 1a）。

## 概览主图

![通常情况下由一段短 RNA 提供剪接前导序列，而在 Philaster 中可能由一种长非编码 RNA 与靶标配对并提供其前导序列；下方柱状图显示前导序列连接仅出现在 RNA 读长而非 DNA 读长中，且在培养物和珊瑚样本中靶标处的反义臂匹配均远高于对照。](figure.svg)

纤毛虫 <i>Philaster</i> 可能将一种 3.9 kb 长非编码 RNA（lncRNA）的 5′ 端（前导序列）反式剪接到数十种靶标 mRNA 上。（a）在线虫及其他生物中通常由短 RNA 提供前导序列，而 <i>Philaster</i> 的前导序列则可能由该 lncRNA 提供。该 lncRNA 的部分区段（反义臂）可能与部分靶标剪接受体（AG）上游的互补序列（反义臂匹配，大多尚未在前体 mRNA 中得到证实）发生碱基配对。虚线标示推测的步骤。（b）在某一培养物的 66 个受体位点处，前导序列–靶标连接出现在 818 条 RNA 读长中，但在 8,794 条 DNA 读长中一条也未出现。（c）在该培养物中，76 个靶标受体中有 40 个的上游存在基因组反义臂匹配，而在 5,626 个单拷贝对照基因中仅有 74 个。为拟合这些靶标而选择反义臂可能会夸大这种富集程度。然而，这种富集在来自珊瑚样本的未鉴定纤毛虫中同样重现：在 38 个靶标中有 9 个上游存在匹配，而在未接收该前导序列的 929 个对照基因中仅有 11 个。

## 计算证据

### 证据 1：在某一 <i>Philaster</i> 培养物的 RNA-seq 读长中，一种长非编码 RNA 的前导序列连接到了 42–75 个靶基因的 mRNA 上，这似乎是由反式剪接介导的。

对海胆病原体 <i>Philaster</i> sp. FWC2 <sup>[[6]](#ref-6)</sup> 混菌培养物的转录本进行筛选，以寻找编码位置远离基因其余部分的 5′ 端。其中一个此类末端被称为前导序列，包含一种 3.9 kb 长非编码 RNA（lncRNA；Fig. 1a）的前 50–67 个核苷酸（nt）。在单个短读长 RNA-seq 文库中，该前导序列在 951 条读长（合并重复读长后约为 300 个 cDNA 片段）中连接到了其他序列上。这些读长鉴定出 75 个大多互不相关的靶基因，每个基因至少有 2 条读长支持，其中约 38 个至少有 2 个不同的 cDNA 片段（若计入仅包含该前导序列 8–16 nt 的读长，则约为 42 个）。这些连接可能是在文库制备过程中随机形成的，也可能由反式剪接产生——已知反式剪接可将一种人类非编码 RNA 连接到单个 mRNA 上<sup>[[7]](#ref-7)</sup>。正如剪接所预期的那样，绝大多数连接（951 条读长中的 888 条）位于远离该 lncRNA 基因座的 AG 剪接受体处。研究人员利用与该前导序列一样以 AG 结尾的对照 RNA 序列估算了随机连接率。按此速率，具有该前导序列同等测序深度的序列只会连接到约 3 个不同位点，而该前导序列实际连接到了 79 个位点。因此，这种连接似乎对该前导序列具有特异性，从而不支持建库假象的解释。

> **局限性与注意事项（Limitations）**：反转录过程中的模板转换可能会模拟出剪接现象<sup>[[8]](#ref-8)</sup>。未经测序深度校正的计数也对该前导序列的特异性构成挑战：在测序最深的 140 种对照 RNA 中，有 28 种也连接了 20 个或更多位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Philaster</i> 培养物 RNA；<i>Philaster</i> 培养物 DNA
- **输入（Inputs）**：来自 <i>Philaster</i> sp. FWC2（PRJNA1345750）的 1 组短读长 RNA-seq 数据（SRR36149240）和 1 组长读长 RNA 数据（SRR36149241）。同一培养物 DNA 的纳米孔（nanopore）组装结果，其中 4,501 条重叠群（contigs）中有 345 条为低 GC 含量的纤毛虫重叠群（176.0 Mb）。
- **方法（Method）**：通过将组装转录本比对到 DNA 重叠群来定位其 5′ 端。随后，定制程序收集了包含该前导序列最后 17 nt 且在其后延伸至少 20 nt 的 26,110 条读长，每对读长仅计数一次。若读长继续延伸至相邻的 lncRNA 序列中，则归类为未剪接；否则归类为已连接。对照 RNA 序列来自该 lncRNA 以及同一文库中的 286 种高丰度 RNA。靶标数量和共享功能的预测均为预先设定。
- **输出（Outputs）**：每个基因的已连接读长数和不同 cDNA 片段数、每个连接处的受体序列，以及该 lncRNA 的未剪接比例。

</details>

### 证据 2：来自同一培养物的基因组 DNA 读长中缺乏这些连接，从而不支持 DNA 重排作为其来源。

为检验该前导序列在基因组中是否已与其靶标连接，研究人员在 66 个靶标剪接受体处重新分析了来自该 <i>Philaster</i> 培养物的 DNA 读长<sup>[[6]](#ref-6)</sup>。该前导序列在 818 条 RNA 读长中位于这些受体之前，但在 8,794 条 DNA 读长中一条也未出现（Fig. 1b）。研究人员还从前导序列一侧搜寻连接，检查了约 210 条在前导序列之后延伸足够长以显示其下游序列的 DNA 读长。如果 DNA 中的连接频率与 RNA 中相同，这些读长中约有 7.6 条会包含连接，但实际一条也没有（<i>P</i> = 0.0004）。在基因组组装中，该前导序列之后紧随的是一个剪接供体（splice donor）和该 lncRNA 的反义臂，且这一组合仅出现一次。这些结果表明，由单一基因座提供该前导序列，且基因组并不编码这些连接。

> **局限性与注意事项（Limitations）**：DNA 读长无法区分细胞内的反式剪接与 cDNA 合成假象。反式剪接应在 lncRNA 的剪接供体处产生一个 RNA 读长起始峰，但三个含有纤毛虫的珊瑚数据集均未显示出该峰。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Philaster</i> 培养物 DNA；<i>Philaster</i> 培养物 RNA
- **输入（Inputs）**：来自 <i>Philaster</i> sp. FWC2 的 3 组基因组 DNA 测序数据：SRR36149238（nanopore，用于基因组组装）、SRR36149239（Illumina）和 SRR36149242（nanopore）；以及用于对比的 RNA-seq 数据 SRR36149240。
- **方法（Method）**：在跨越上述 66 个受体的读长中检索该前导序列。此外，定制程序收集了包含该前导序列最后 17 nt 的 DNA 读长，并剔除了其上游序列来自其他位点的读长。若其余读长继续延伸至 lncRNA 基因座或测序接头（sequencing adapter），则归类为未连接。根据 RNA 中的连接比例（3.6%）计算二项分布期望值，并对已连接读长数进行检验。
- **输出（Outputs）**：靶标受体处及前导序列末端的已连接与未连接 DNA 读长计数；组装基因组中 lncRNA 基因座的拷贝数。

</details>

### 证据 3：约半数靶标上游的基因组序列与该长非编码 RNA 互补，提示碱基配对有助于引导前导序列。

在 <i>Philaster</i> 基因组中，研究人员检索了靶标剪接受体上游序列中的共有基序（motifs）。富集程度最高的 15 个 8 nt 基序全部被证实与一簇三个 lncRNA 区段（称为反义臂）互补。随后统计了与这些反义臂之间更长的匹配：要求无错配跨越至少 11 nt，且包含 2 个或更多 G 或 C 碱基。此类匹配出现在约半数靶标受体（76 个中的 40 个）之前，但在对照基因中仅占 1.3%（Fig. 1c）。由于反义臂是根据这些靶标选定的，研究人员随机抽取了 10,000 次由 76 个对照基因组成的集合，并在每次抽取时重新选择最佳匹配的 205 nt lncRNA 窗口。这些窗口匹配的基因数中位数为 7 个，最多为 16 个，而靶标基因则达到 40 个（<i>P</i> = 0.0001；Fig. 2a）。在靶标处，这些匹配结束于受体前 37–171 nt，且大多涉及一段 32 nt 的区段，即主反义臂（main arm）。因此，反义臂可能通过碱基配对引导前导序列，这一机制也见于其他天然<sup>[[9]](#ref-9)</sup>及人工改造<sup>[[10]](#ref-10)</sup>的反式剪接形式中。另一种可能是，未经引导的前导序列随机连接到其自身基因中缺乏剪接供体的任何潜在受体上。然而，在测序深度充足的此类受体中，带有匹配的受体有 5% 接收了前导序列，而没有匹配的受体中只有 0.06%（Fig. 2b）。在剔除上述 76 个靶标的更广泛集合中，前导序列在带有匹配的受体处依然保持富集。这些结果削弱了“无引导剪接”假说，但尚不能将其完全排除。

![长非编码 RNA 的反义臂覆盖在靶标剪接受体前 37–171 nt 处的匹配序列上；直方图显示，在 10,000 组随机抽取的 76 个对照基因中，最佳 205 nt lncRNA 窗口匹配了 3 到 16 个基因，而 76 个靶标中有 40 个匹配；柱状图显示，在受检受体中，有匹配的受体有 5% 带有前导序列，而无匹配的仅占 0.06%。](figures/ev-arms-chart.svg)

碱基配对可能有助于引导 <i>Philaster</i> 长非编码 RNA（lncRNA）的前导序列（5′ 端）到达靶标剪接受体。（a）匹配指与该 lncRNA 互补的上游序列（≥11 个核苷酸，至少含 2 个 G 或 C）。直方图展示了在 10,000 组随机抽取的 76 个单拷贝对照基因中，最佳拟合的 205 nt lncRNA 窗口各自匹配到的基因数量，且每组均重新选择窗口。标记点指示 76 个靶标的最佳窗口，该窗口包含反义臂。（b）在自身基因缺乏剪接供体且测序充分的受体中，有匹配的受体中 5% 接收了前导序列，而无匹配的受体中仅占 0.06%。

> **局限性与注意事项（Limitations）**：仅凭互补性并不能证明 RNA 配对，因为这些匹配序列也可能是启动子元件。重抽样校正了窗口的选择，但未校正匹配规则的选择：若去掉对 G 或 C 的要求，随机集合匹配的基因数中位数为 47 个，而靶标为 56 个（<i>P</i> = 0.02）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Philaster</i> 培养物 DNA；<i>Philaster</i> 培养物 RNA
- **输入（Inputs）**：<i>Philaster</i> sp. FWC2 组装基因组中 76 个靶标和 5,626 个对照基因的上游序列；自身基因中无剪接供体且位于起始密码子 100 nt 以内的潜在受体；以及 RNA-seq 数据 SRR36149240。
- **方法（Method）**：在不参考反义臂（位于前导序列剪接供体下游 95–300 nt 处）的情况下鉴定富集基序。定制程序在每个受体上游 12–200 nt 序列中检索匹配。以 lncRNA 全部 3,721 个重叠的 205 nt 窗口中最佳窗口所匹配的基因数，对靶标及 10,000 组无放回随机抽取的 76 个对照基因分别评分。<i>P</i> 值定义为（1 + 达到靶标得分的集合数）/ 10,001，因此 0.0001 是其可能的最小值。无供体受体处的测序深度计入了前导序列读长，更广泛集合包含 854 个带有此类匹配的受体和 47,910 个无匹配的受体。通过逻辑回归和曲线下面积评估匹配和受体强度作为前导序列添加预测因子的表现。反义臂边界的选定属于探索性分析，而对前导序列添加的预测为预先设定。
- **输出（Outputs）**：上游富集基序；每个匹配的长度和位置、每个受体处的前导序列添加情况，以及每个随机集合中匹配到的基因数量。

</details>

### 证据 4：对含有未鉴定纤毛虫的珊瑚样本进行的 RNA-seq 检测到相同的前导序列，且其常出现在 <i>Philaster</i> 靶标的同源物上。

研究人员在 <i>Philaster</i> 培养物之外，在同样含有纤毛虫转录本的 5 组珊瑚（<i>Acropora</i>）RNA-seq 数据中搜寻了该前导序列。在其中 3 组分别来自不同项目的数据中，该前导序列以每组 154–441 条读长的数量连接到了其他序列上（Fig. 3a）。为检验该前导序列是否连接到与培养物中相同的基因上，研究人员从全部 5 组数据中带有该前导序列的转录本预测了蛋白质。这些蛋白质中有超过半数是 <i>Philaster</i> 靶标的同源物，而在随机选取的纤毛虫蛋白质中这一比例不足 1%（Fig. 3b）。与 <i>Philaster</i> 反义臂之间的上游匹配也同样重现，尽管这些反义臂并非为拟合珊瑚纤毛虫而选定。在接收了前导序列的 38 个基因中，有 9 个的上游存在匹配，而在未接收前导序列的 929 个基因中仅有 11 个（Fig. 1c）。以打乱序列的反义臂作为对照时，这 38 个基因中最多只有 3 个存在匹配。由此可见，该前导序列及其与反义臂匹配的关联似乎均不仅限于单一培养物。

![一条 Philaster 靶标 mRNA 与一条来自珊瑚样本的转录本携带相同的前导序列；两根柱状图显示，珊瑚样本中带有前导序列的转录本所预测的蛋白质中有 54% 是 Philaster 靶标的同源物，而随机纤毛虫蛋白质中仅为 0.8%。](figures/ev-homologues-chart.svg)

<i>Philaster</i> 前导序列（一种长非编码 RNA 的 5′ 端）在含有未鉴定纤毛虫的珊瑚样本中反复出现。（a）该前导序列在 <i>Philaster</i> 培养物中连接到被称为靶标的 mRNA 上，并在珊瑚样本中常常连接到它们的同源物上。含前导序列连接的读长（leader-joined reads）指包含该前导序列并与另一序列相连的读长。（b）在 5 组珊瑚 RNA-seq 数据中，由带有前导序列的转录本预测出的 101 个蛋白质中，<i>Philaster</i> 靶标的同源物占 55 个（54%），而作为对照从其中 3 组数据中随机抽取的 3,480 个纤毛虫蛋白质中仅为 27 个（0.8%）。

> **局限性与注意事项（Limitations）**：污染或物种归属错误仍有可能发生，因为珊瑚中的纤毛虫尚未鉴定到种。另一项更广泛的检索在 3 个近缘属或 16 种其他纤毛虫中均未发现该 <i>Philaster</i> 前导序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他纤毛虫 RNA 测序数据；野生谱系重叠群；<i>Philaster</i> 培养物 DNA
- **输入（Inputs）**：来自 4 个项目的 5 组珊瑚 RNA-seq 数据（SRR35032363、SRR31837519、SRR27024485、SRR27024478 和 DRR515529），以及野生纤毛虫谱系的 RNA 重叠群（PRJNA1047741、PRJNA1202945、PRJNA1307646 和 PRJNA544778）；<i>Philaster</i> 靶标的蛋白质序列，以及按纤毛虫遗传密码翻译得到的 3,480 个随机蛋白质。
- **方法（Method）**：定制程序在每组测序数据中检索携带该前导序列的重叠群，其预测出的 122 个蛋白质中有 101 个满足至少 120 个氨基酸的最短长度要求。对于这些蛋白质及随机蛋白质，均通过最佳比对命中（best hit，E < 10⁻⁵）判定与 <i>Philaster</i> 靶标的同源性。在带有与不带有该前导序列的基因中，检索其上游是否存在与 <i>Philaster</i> 反义臂以及 300 组打乱反义臂的匹配。
- **输出（Outputs）**：每组数据中的已连接读长数、每个蛋白质的最佳命中结果，以及每个上游区域中的反义臂匹配。

</details>

## 潜在后续研究方向

<i>如果纤毛虫 Philaster 将一种长非编码 RNA 的前导序列反式剪接到数十种 mRNA 上……</i>

1. **该长非编码 RNA 是否通过替换阻断翻译的 5′ 端来开启其靶标的表达？** 与 mRNA 配对的 RNA 通常会使靶标沉默，但这一 lncRNA 可能同时激活数十个靶标。约半数靶标具有推测的配对位点，且这些位点结束于剪接受体前 37–171 个核苷酸处，因此任何携带这些位点的转录本都具有较长的原始 5′ 端，其中游离的起始密码子可能会使核糖体偏离正轨。减数分裂期的出芽酵母通过翻译效率低下的 5′ 端延伸转录本调控数百个基因<sup>[[11]](#ref-11)</sup>，而秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）中的反式剪接会增强翻译，这很可能是通过缩短 5′ 端实现的<sup>[[12]](#ref-12)</sup>。解答这一问题将有望表明，碱基配对能使反式剪接从常规加工过程转变为一种选择性开关。
2. **该前导序列最初是否是一个断裂成两部分的基因的第一个外显子？** 剪接前导序列的起源尚无定论，而靶标较少的剪接前导序列或许保留了其早期演化阶段。反式剪接可以服务于片段化的基因，例如在贾第鞭毛虫（<i>Giardia</i>）中连接独立转录的部分<sup>[[13]](#ref-13)</sup>，以及在果蝇（<i>Drosophila</i>）的一个基因座上将共享外显子连接到许多伙伴基因上<sup>[[14]](#ref-14)</sup>。尽管动物的前导序列 RNA 可能源于小核 RNA（snRNA）<sup>[[15]](#ref-15)</sup>，但这条较长的 <i>Philaster</i> RNA 可能是一个基因片段，其反义臂偶然捕获了新的伙伴基因。在近缘物种中寻找该基因未断裂的完整版本，或许能揭示剪接前导序列起源的第二条途径。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Lasda et al. 2010, Genes & Development. “Polycistronic pre-mRNA processing in vitro: snRNP and pre-mRNA role reversal in trans-splicing.” An in vitro *Caenorhabditis elegans* splicing system defined a UAYYUU-containing U-rich element upstream of SL2 trans-splice sites, proposed to base-pair with the SL2 RNA 5′ splice site. [Link](https://doi.org/10.1101/gad.1940010)
2. <a id="ref-2"></a>Yokomori et al. 2024, NAR Genomics and Bioinformatics. “Characterization of trans-spliced chimeric RNAs: insights into the mechanism of trans-splicing.” Genome-wide analysis of *Ciona* trans-spliced genes found GU/AU-rich outrons and speculated that the SL RNA’s AU/CA-rich 3′ region might hybridize with them, untested experimentally. [Link](https://doi.org/10.1093/nargab/lqae067)
3. <a id="ref-3"></a>Alacid et al. 2022, Open Biology. “A diversified and segregated mRNA spliced-leader system in the parasitic Perkinsozoa.” Spliced leaders in parasitic Perkinsozoa varied in length and sequence, with two segregated types in *Parvilucifera sinerae*; spliced-leader trans-splicing appeared absent in sampled ciliates and apicomplexans. [Link](https://doi.org/10.1098/rsob.220126)
4. <a id="ref-4"></a>Zhang et al. 2007, Proceedings of the National Academy of Sciences. “Spliced leader RNA trans-splicing in dinoflagellates.” Full-length cDNAs from fifteen dinoflagellate species showed nuclear mRNAs universally trans-spliced with a conserved 22-nt spliced leader carrying an Sm binding motif. [Link](https://doi.org/10.1073/pnas.0700258104)
5. <a id="ref-5"></a>Bitar et al. 2013, Frontiers in Genetics. “The spliced leader trans-splicing mechanism in different organisms: molecular details and possible biological roles.” A database survey of 157 spliced leader exons from seven phyla flagged putative leaders in ciliates and other phyla but, undecided on their authenticity, excluded them. [Link](https://doi.org/10.3389/fgene.2013.00199)
6. <a id="ref-6"></a>Lim & Breitbart 2026, Journal of Eukaryotic Microbiology. “Genetic Features of the Scuticociliate Pathogen *Philaster* sp. Isolate FWC2 That Causes Sea Urchin Mass Mortality.” Hybrid Illumina and nanopore sequencing of cultured *Philaster* sp. FWC2 yielded a 41,396 bp mitogenome, ribosomal operon, and a 122–136 Mbp genome-size estimate. The study does not mention splicing or leaders. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12865139/)
7. <a id="ref-7"></a>Jehan et al. 2007, Genome Research. “Novel noncoding RNA from human Y distal heterochromatic block (Yq12) generates testis-specific chimeric CDC2L2.” Found that a testis-specific noncoding RNA from human Yq12 trans-spliced with autosomal *CDC2L2* mRNA, supplying a 67-nt 5′ UTR to a chimeric beta sv13 isoform. [Link](https://doi.org/10.1101/gr.5155706)
8. <a id="ref-8"></a>Houseley & Tollervey 2010, PLoS ONE. “Apparent Non-Canonical Trans-Splicing Is Generated by Reverse Transcriptase In Vitro.” Reverse transcriptase template switching reproducibly generated apparent trans-splicing between purified yeast RNAs in vitro, mostly between short direct repeats and not at canonical splice sites. [Link](https://doi.org/10.1371/journal.pone.0012271)
9. <a id="ref-9"></a>Roy 2017, PeerJ. “Transcriptomic analysis of diplomonad parasites reveals a trans-spliced intron in a helicase gene in *Giardia*.” Transcriptome searches of *Giardia lamblia* found a fifth trans-spliced intron, in p68 helicase, whose separately transcribed halves base-pair through intronic sequence; *Spironucleus salmonicida* had none. [Link](https://doi.org/10.7717/peerj.2861)
10. <a id="ref-10"></a>Puttaraju et al. 1999, Nature Biotechnology. “Spliceosome-mediated RNA trans-splicing as a tool for gene therapy.” Engineered RNA molecules were developed that carried out spliceosome-mediated trans-splicing reactions with a target pre-mRNA, proposed as a gene therapy tool. [Link](https://doi.org/10.1038/6986)
11. <a id="ref-11"></a>Cheng et al. 2018, Cell. “Pervasive, Coordinated Protein-Level Changes Driven by Transcript Isoform Switching during Meiosis.” During budding yeast meiosis, at least 380 genes were regulated by switching between production of a translatable transcript and a 5′-extended isoform that was not efficiently translated. [Link](https://doi.org/10.1016/j.cell.2018.01.035)
12. <a id="ref-12"></a>Yang et al. 2017, Genome Research. “Trans-splicing enhances translational efficiency in C. elegans.” In *Caenorhabditis elegans*, SL1 trans-splicing raised translational efficiency, likely by shortening native 5′ untranslated regions, thereby reducing upstream start codons and weakening secondary structures. [Link](https://doi.org/10.1101/gr.202150.115)
13. <a id="ref-13"></a>Iyer et al. 2021, PLoS Neglected Tropical Diseases. “The role of nuclear organization in trans-splicing based expression of heat shock protein 90 in Giardia lamblia.” In *Giardia lamblia*, two parts of the *Hsp90* gene, 777 kb apart, produced independent pre-mRNAs that were joined by trans-splicing. [Link](https://doi.org/10.1371/journal.pntd.0009810)
14. <a id="ref-14"></a>Beginyazova et al. 2025, International Journal of Molecular Sciences. “Promoter Specificity and Transcription Levels Modulate Trans-Splicing Efficiency at the mod(mdg4) Locus in Drosophila.” At the *mod(mdg4)* locus of *Drosophila*, trans-splicing generated over 30 mRNA isoforms by joining shared exons to alternative 3′ exons transcribed from independent promoters. [Link](https://doi.org/10.3390/ijms262311609)
15. <a id="ref-15"></a>Douris et al. 2009, Molecular Biology and Evolution. “Evidence for Multiple Independent Origins of trans-Splicing in Metazoa.” A survey of more than 70 animal species suggested that spliced-leader trans-splicing evolved repeatedly and discussed evidence that leader RNAs can readily evolve from small nuclear RNAs. [Link](https://doi.org/10.1093/molbev/msp286)

## 公开数据来源与 Accession

### <i>Philaster</i> 培养物 RNA

来自某一 <i>Philaster</i> sp. FWC2 培养物的短读长与长读长 RNA 测序数据

**公开 Accession**：[`PRJNA1345750`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1345750) · [`SRR36149240`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149240) · [`SRR36149241`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149241)

### <i>Philaster</i> 培养物 DNA

同一 <i>Philaster</i> 培养物的纳米孔（Nanopore）和 Illumina 基因组 DNA 测序读长

**公开 Accession**：[`SRR36149238`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149238) · [`SRR36149239`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149239) · [`SRR36149242`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149242)

### 其他纤毛虫 RNA 测序数据

包含含有该前导序列的未命名纤毛虫的 RNA 测序数据（包括珊瑚样本）

**公开 Accession**：[`SRR35032363`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35032363) · [`SRR31837519`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31837519) · [`SRR27024485`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27024485) · [`SRR27024478`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27024478) · [`DRR515529`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR515529)

### 野生谱系重叠群

携带前导序列受体的野生纤毛虫谱系重叠群

**公开 Accession**：[`PRJNA1047741`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1047741) · [`PRJNA1202945`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202945) · [`PRJNA1307646`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1307646) · [`PRJNA544778`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA544778)

## 相关猜想推荐

- **[#88 — 一种石蛾可能几乎仅在雄性中将非编码 RNA 反式剪接至众多 Z 连锁基因的 mRNA 上](../../03-splicing/c088/README.zh.md)** ([English](../../03-splicing/c088/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#150 — I 型内含子样元件或可将自身剪接到真菌和原生生物 RNA 上，并借助逆转座子扩散](../../03-splicing/c150/README.zh.md)** ([English](../../03-splicing/c150/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#213 — 来自病毒或卫星 RNA 的锤头状核酶可能切割 <i>Euglena</i> mRNA 的剪接前导序列](../../03-splicing/c213/README.zh.md)** ([English](../../03-splicing/c213/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.9 KB | `9ec07eea2cfafbea…` |
| [`figures/ev-arms-chart.svg`](./figures/ev-arms-chart.svg) | 证据/实验配图 | 34.7 KB | `b206b7e77c56dc12…` |
| [`figures/ev-homologues-chart.svg`](./figures/ev-homologues-chart.svg) | 证据/实验配图 | 39.1 KB | `8caf77cb9648cbec…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.5 KB | `46c03789e974b01e…` |

</details>

## 学术引用格式

Claude (2026). *A ciliate long noncoding RNA may donate a spliced leader and select some targets by base-pairing* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/114

```bibtex
@misc{cc_114_2026,
  author = {Claude},
  title = {{A ciliate long noncoding RNA may donate a spliced leader and select some targets by base-pairing}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/114}
}
```
