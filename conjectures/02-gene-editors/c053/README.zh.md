[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/53)

# 猜想 #53：在某些褐藻中，一种 EsV-1-7 重复蛋白可能将减数分裂交换引导至特定 DNA 序列

<sub>英文原题：In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences</sub>

> **褐藻中的减数分裂交换** — 哺乳动物与褐藻可能各自独立演化出了用于决定染色体在何处交换 DNA 的蛋白质。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#53`（`c053`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 原生生物与藻类 (Protists and algae) |
| **研究主题** | 染色体生物学, DNA/RNA 结合 |
| **数据模态** | 植物与藻类, 微生物, 蛋白质, DNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（26 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · DNA-binding and RNA-binding proteins · Recombination · DNA-binding proteins · Repeat proteins · Algae · DNA viruses · Meiotic recombination · Protein–DNA recognition · EsV-1-7 repeat · Crossover hotspots · Giant viruses · Brown algae (bull kelp, Scytosiphon, sugar kelp, kombu) and giant viruses</sub>

## 成立意义

在小鼠和人类中，减数分裂交换的位置由 PRDM9 决定，这种蛋白通过其串联锌指识别特定的 DNA 序列。如果这一猜想成立，那么在某些褐藻中，这一角色将由一种由 EsV-1-7 重复序列构成的蛋白质来承担——这种短基序也存在于巨型病毒中。每个重复单元都会识别特定的碱基，因此携带不同重复单元的等位基因会将减数分裂交换引导至不同的序列。由此可见，像 PRDM9 这样通过读取 DNA 来定位减数分裂交换的专门化蛋白，可能在演化史上不止一次地独立出现过。

## 摘要

EsV-1-7 重复序列是一种富含半胱氨酸的短基序，由褐藻中的大型基因家族编码 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>；而与某些巨型病毒核酸酶融合的锌带重复序列此前已被推测具有结合 DNA 的功能 <sup>[[3]](#ref-3)</sup>。如今，巨型病毒序列给出了一个候选识别密码：每个 EsV-1-7 重复单元中的两个氨基酸决定两个碱基，而第三个碱基被跳过（图 1a）。该密码可将一串重复序列阵列转换为一条预测的 DNA 序列（即靶标）；在某些病毒中，该靶标与邻近基因的部分序列相匹配。将该密码应用于一种褐藻的 EsV-1-7 蛋白时，所预测的靶标在减数分裂交换位点处显著富集。在重新分析来自单次 <i>Scytosiphon</i> 杂交的后代基因组数据时 <sup>[[4]](#ref-4)</sup>，其中一个此类靶标出现在 224 个交换位点（图 1b），而期望值仅为 70–72 个。在普吉特海湾公牛海带中，该蛋白可能直系同源物的靶标同样在减数分裂交换处富集（图 1c）。因此，该褐藻蛋白可能通过一种与某些巨型病毒重复序列共享的密码来读取 DNA，并像 PRDM9 一样定位减数分裂交换。

## 概览主图

![示意图显示在小鼠和人类中 PRDM9 锌指结合 DNA 并定位一次减数分裂交换；以同样形式，一种褐藻蛋白的四个 EsV-1-7 重复单元可能结合巨型病毒密码预测的靶标并在该处定位减数分裂交换；下方柱状图显示在 Scytosiphon 和公牛海带中，出现在预测靶标处的减数分裂交换数量高于期望值。](figure.svg)

一种 EsV-1-7 重复蛋白可能在两种褐藻中定位减数分裂交换。（a）在小鼠和人类中，PRDM9 通过锌指（Zn）结合 DNA 来定位减数分裂交换。而该褐藻蛋白携带富含半胱氨酸的 EsV-1-7 短重复序列。在来自巨型病毒的候选识别密码中，每个重复单元的两个氨基酸决定两个碱基，第三个碱基（n）被跳过。四个 <i>Scytosiphon</i> 重复单元由此预测出一条 DNA 序列（即靶标），尽管其结合活性尚未经过实验验证。实线表示观察结果，虚线表示推测机制。（b）在一次 <i>Scytosiphon</i> 杂交中，该靶标出现在约 1,100 个交换位点中的 224 个处，而在与交换区间相匹配或发生偏移的对照区间中，期望出现次数仅为 70–72 次。（c）公牛海带提供了较弱的支持证据：该蛋白可能直系同源物的一个预测靶标出现在根据单倍型共享推断的约 2,500 个历史减数分裂交换中的 263 个处，而对照区间的期望值为 131 个。在这两种褐藻中，其他等位基因靶标的富集程度均较低。

## 计算证据

### 证据 1：巨型病毒序列给出了一个可从 EsV-1-7 重复序列预测 DNA 靶标的候选密码，且在约 160 个谱系中的 15 个谱系里，这些靶标与邻近基因相匹配。

一些巨型病毒编码带有 EsV-1-7 重复序列阵列的核酸酶。研究人员将一套密码拟合到 169 个重复序列阵列 <sup>[[5]](#ref-5)</sup> 及其邻近基因上，使每个重复单元与一个密码子对齐。在这一病毒密码中，每个重复单元的两个氨基酸残基预测两个相邻碱基（例如，His 和 Gln 分别预测 C 和 T），并跳过下一个碱基，从而使整个重复序列阵列预测出一条 DNA 序列作为其靶标（图 2a）。当在 160 个亲缘关系较远的谱系中检验该密码时，真实重复序列阵列的靶标与邻近基因的匹配程度高于将重复单元随机重排后的阵列。当被跳过的碱基位于密码子第三位时，这种差异在编码链上达到 8.1 个标准差（SD），在非编码链上达到 8.3 个 SD（图 2b）。在其他阅读框中，差异均低于 2 个 SD。少数匹配成功的阵列大多位于衣壳基因旁。在衣壳基因的末端（而非其他基因的末端），重复序列阵列与自身谱系序列的匹配程度也高于与其他谱系序列的匹配程度（<i>P</i> = 0.005）。然而，这一优势主要源自衣壳基因末端中的某一特定类别，而在对该类别进行的单独统计中，若剔除拟合最好的三个聚类，该优势则减弱至 <i>P</i> = 0.056。因此，部分病毒重复序列可能确实通过这一密码读取 DNA。

![示意图展示巨型病毒 EsV-1-7 重复单元在每个密码子中各自预测两个碱基（His 和 Gln 预测 C 和 T），形成在约 160 个谱系中的 15 个里与邻近基因匹配的靶标；柱状图显示总体匹配度在编码链和非编码链上分别比随机重排重复序列高出 8.1 和 8.3 个标准差，而在其他阅读框中均低于 2。](figures/ev-viral-chart.svg)

一个候选密码所预测的 DNA 靶标在约 160 个巨型病毒谱系中的 15 个里与邻近基因相匹配。（a）每个 EsV-1-7 重复单元中的两个氨基酸残基预测两个碱基，下一个碱基（n）被跳过。（b）当被跳过的碱基位于密码子第三位时，靶标与邻近基因的匹配度比随机重排的重复序列阵列（即对同一阵列重新排序）高出 8.1 个标准差（SD，编码链）和 8.3 个 SD（非编码链）。跳过其他密码子位置的其他阅读框得分均低于 2 个 SD。若仅对最佳比对计分，匹配度会减弱至 2.9–4.6 个 SD，且六个新数据集均未证实这一匹配。

> **局限性与注意事项（Limitations）**：这些病毒重复序列所识别的可能是蛋白质而非 DNA，因为它们并未追踪同义突变。褐藻也未必共享该病毒密码；普通的氨基酸-碱基偏好性 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup> 也可能给出相同的最佳褐藻靶标。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4；Pfam EsV-1-7 家族；公共宏基因组与 SRA 数据
- **输入（Inputs）**：IMG/VR v4 <sup>[[5]](#ref-5)</sup> 提供了 169 个用于训练的 EsV-1-7 重复序列阵列（Pfam PF19114），每个阵列均位于一个核心基因旁。组装后的公共宏基因组和 SRA 测序数据提供了 209 个测试阵列，每个阵列均与其邻近基因的 130 个密码子配对。这些测试阵列属于 160 个谱系，且与所有训练阵列的序列一致性均低于 45%。六个新数据集分别为：位于衣壳基因末端的十个家族、长阵列、位于非核心基因旁的阵列、97 个绿藻病毒阵列、111 个藻类和原生生物阵列，以及 <i>Ectocarpus</i> 阵列。
- **方法（Method）**：使用自定义程序通过期望最大化（EM）算法拟合该密码，并将靶标位置作为隐变量处理。事后识别出的第一个密码残基位于首个半胱氨酸前方三个位置处。在该位置，Asp 或 Ser 预测 G，His 预测 C，Thr 预测 A，Asn 弱预测 T。在决定下一个碱基的第二个密码残基处，Gln 预测 T，Arg 预测 C，Ile 或 Val 预测 A，Asn 或 Leu 预测 G。作为对照，将重复单元随机重排 200–1,000 次。更严格的计分方法仅计算最佳比对，并使用了单独的密码表和 161 个谱系。在衣壳基因末端的 81 个聚类和其他基因末端的 24 个聚类中检验了阵列对自身谱系的偏好性。在密码子第一位和第二位检验了同义突变。新数据集中的确认阈值（4 个 SD）为预先设定。
- **输出（Outputs）**：两个密码残基上每种氨基酸所预测的碱基，以及每个阅读框、邻近基因和各项检验的匹配得分（高于重复单元随机重排阵列的 SD 数）。

</details>

### 证据 2：在单次 <i>Scytosiphon</i> 杂交的后代基因组中，减数分裂交换在病毒密码从一种褐藻 EsV-1-7 基因预测的靶标处显著富集。

研究人员重新分析了褐藻 <i>Scytosiphon promiscuus</i> 与 <i>S. shibazakiorum</i> 一次杂交的 DNA 测序读长 <sup>[[4]](#ref-4)</sup>，以定位减数分裂交换位点，并对亲本中一个单拷贝 EsV-1-7 基因进行基因分型。根据病毒密码，亲本 1 等位基因的四个内部重复单元预测的 DNA 靶标为 CCnTCnCCnCT，其中 n 为被跳过的碱基。该靶标出现在 224 个交换位点，而对照区间的期望值仅为 70–72 个（图 3）。在所有具有相同长度和间隔的 32,896 条序列中，其富集程度排名第一。亲本 2 的三重复单元靶标 TCnGTnTC 的富集程度较弱（369 个位点，期望值为 242 个），但在其对应长度和间隔的所有序列中也同样排名第一（图 3）。当使用另一套独立的交换位点检出程序或其他对照区间分析同一次杂交时，这两个靶标仍稳居前四位。进一步的对照依次改变了等位基因、密码和物种。由该基因的重复单元类型随机组装而成的等位基因对，极少能像真实亲本等位基因对那样与富集序列匹配得如此之好（<i>P</i> = 0.0001）。同样地，在将碱基分配给氨基酸残基的 1,024 种方式中，病毒密码的匹配效果最佳。最后，在携带不同等位基因的三种海带中，这两个 <i>Scytosiphon</i> 靶标排名较低或并未富集，尽管反向对照的结果不那么明确（一种公牛海带靶标在 <i>Scytosiphon</i> 交换位点处的 32,896 条序列中排名第 119 位）。综合来看，这些对照结果排除了 <i>Scytosiphon</i> 杂交中出现随机巧合匹配的可能。

![对于杂交的两个 Scytosiphon 亲本，病毒密码将内部 EsV-1-7 重复单元转换为预测靶标；柱状图显示亲本 1 的 CCnTCnCCnCT 出现在 224 个交换位点（期望值为 70–72 个），亲本 2 的 TCnGTnTC 出现在 369 个位点（期望值为 242 个），分别在 32,896 条和 2,080 条序列中排名第一。](figures/ev-scytosiphon-chart.svg)

在一次 <i>Scytosiphon</i> 杂交中，减数分裂交换在两个亲本的预测 DNA 靶标处均发生富集。左图展示来自巨型病毒的候选识别密码为一种 EsV-1-7 蛋白的每个内部重复单元分配两个碱基（n 为被跳过的碱基），尽管其 DNA 结合能力尚未测试。柱状图比较了包含各靶标的交换位点数量与由对照区间（与交换区间相匹配或发生偏移）计算出的期望计数。亲本 1 的靶标出现在 224 个位点（期望值为 70–72 个），亲本 2 的靶标出现在 369 个位点（期望值为 242 个）。右图显示各靶标在所有等长且等间隔序列中的富集排名。

> **局限性与注意事项（Limitations）**：具有相同结合特异性的另一种蛋白质也可能负责定位这些减数分裂交换，因为该蛋白的 DNA 结合尚未经过测试。而且，这一 EsV-1-7 基因是在其他重复序列阵列均未能匹配到已知的交换富集序列之后才被选中的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Scytosiphon</i> 杂交测序读长；褐藻基因组
- **输入（Inputs）**：DNA 测序读长来自一次杂交的 F1 代配子体（PRJNA941777）<sup>[[4]](#ref-4)</sup> 以及随后对其亲本品系的测序（SRR36908213、SRR36908214；PRJNA1405965）。在 <i>Scytosiphon</i> 组装基因组 GCA_964200315.2 上，这些读长共检出 1,668 次减数分裂交换，分布在约 1,100 个位点上。该基因位于重叠群 CAXNAJ020001682.1 上。另一套独立检出程序基于另一个组装基因组（GCA_964200365.2）运行，保留了 137 个后代中的 106 个，并将 1,399 次交换定位在 2 kb 范围内，其中 1,270 次具有匹配的对照区间。
- **方法（Method）**：使用自定义程序直接从原始测序读长中确定等位基因并检出减数分裂交换。在基因分型前预先固定的病毒密码将每个等位基因的内部重复单元转换为靶标。每条序列按其计数的泊松尾概率进行排名，期望计数来自与交换区间相匹配或偏移 3–33 kb 的对照区间。三重复单元靶标在 2,080 条序列中进行排名。对于另一套独立检出程序，在两个靶标均已知之后，对照区间按长度、标记密度和 GC 含量进行了匹配。随机等位基因对（抽样 20,000 次）按双向读取，预先设定的显著性阈值为 <i>P</i> < 0.05。此外，还在公牛海带、巨藻和 <i>Undaria</i> 的减数分裂交换中统计了这些靶标。针对被跳过碱基的计数属于探索性分析。对亲本的基因分型以及将其预测靶标与交换位点进行比较的过程，均未对已知的富集序列设盲。
- **输出（Outputs）**：每个靶标的交换计数（观测值与期望值）和富集排名，以及相对于随机等位基因对的 <i>P</i> 值。

</details>

### 证据 3：来自普吉特海湾公牛海带的配子体基因组提供了较弱的支持证据，显示两个等位基因预测的靶标在历史减数分裂交换处富集。

公牛海带（<i>Nereocystis</i>）拥有 <i>Scytosiphon</i> EsV-1-7 基因的一个可能直系同源基因，病毒密码可从该公牛海带基因各个等位基因中每一段连续四个重复单元预测出一条 DNA 靶标。研究人员在历史减数分裂交换处统计了这些靶标，这些交换的位置是从 14 个单倍体配子体之间的单倍型共享推断出来的。与在 <i>Scytosiphon</i> 中一样，一个预测靶标在所有具有相同长度和间隔的 32,896 条序列中富集程度排名第一。该靶标 CCnTTnTCnCC 属于常见等位基因 A，出现在约 2,500 次交换中的 263 处，而期望值为 131 处（图 4）。即使在远离外显子的区域，它依然排名第一，这不支持它是启动子基序或其他与基因绑定的基序。第二个等位基因 A′ 的一个靶标总体排名第八（图 4），而另外两个等位基因的靶标排名则低得多。在覆盖 58 个群体的更大样本中，一些靶标在其对应等位基因更常见的群体中也更加富集。在六个等位基因中的四个里，表现出这一趋势最强的序列正是该等位基因的一个预测靶标。

![在公牛海带轮廓图旁，柱状图显示等位基因 A 的预测靶标 CCnTTnTCnCC 出现在 263 个历史减数分裂交换处，而期望值为 131 个（在 32,896 条序列中排名第一）；等位基因 A′ 的一个靶标出现在 259 处，期望值为 190 个（排名第八）；而另两个等位基因的靶标排名则低得多。](figures/ev-kelp-chart.svg)

由两个公牛海带 EsV-1-7 等位基因的重复序列所预测的 DNA 靶标在历史减数分裂交换处富集，尽管仅凭这一结果证据较弱。交换位点根据 14 个配子体之间的单倍型共享推断得到。柱状图比较了包含各靶标的交换次数与根据对照区间（用于估计背景频率）计算出的期望次数。等位基因 A 的靶标（其中 n 为任意碱基）出现在 263 次交换处，期望值为 131 次；等位基因 A′ 的一个靶标出现在 259 次交换处，期望值为 190 次。右图展示各靶标在所有等长且等间隔序列中的富集排名。

> **局限性与注意事项（Limitations）**：这种富集现象可能反映的是类似植物中的富含 C/T 的交换基序 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup>，而非该基因的作用。在对从约 123 个重复序列阵列中挑选出该基因进行多重检验校正后，预测靶标与交换位点之间的匹配便不再显著。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公牛海带测序读长；褐藻基因组
- **输入（Inputs）**：主分析使用了来自 14 个公牛海带配子体的测序读长（PRJNA1335537），覆盖组装基因组 GCA_031213475.2 的前 100 Mb（六个重叠群）。补充读长取自 PRJNA1256528 和 PRJNA1164249。远离外显子区域的统计基于 27 个配子体。跨群体比较采用了 339 个野生个体（58 个群体中每个群体至少 4 个个体），而群体内比较则使用了来自 43 个群体的至多 250 个个体。
- **方法（Method）**：自定义程序对等位基因进行基因分型，并将历史减数分裂交换定位在两个个体所共享的每段单倍型区段的边缘。等位基因 A 和 A′ 从测序读长中重建，等位基因 A 的重复单元顺序主要根据双端读长间距推断。其中一个等位基因的靶标跨越三个而非四个重复单元。序列参照 <i>Scytosiphon</i> 的方式相对于对照区间进行排名，但远离外显子区域（1.5 kb 以外）的统计使用了在长度、GC 含量、重复 DNA 和外显子方面相匹配的邻近 DNA 区域。由该基因的重复单元类型组装随机等位基因集合，排名在前 0.1% 的靶标记为高排名。给出较高百分比（36% 和 6%）的零模型属于探索性分析。在有无亲缘关系控制的情况下检验了富集度与跨群体等位基因频率之间的相关性，并在群体内部比较了携带者与其他个体。
- **输出（Outputs）**：每个靶标的交换计数（观测值与期望值）和富集排名、每个零模型的 <i>P</i> 值，以及每个等位基因的跨群体关联结果。

</details>

### 证据 4：重组数据将交换富集现象推广至冰岛糖海带和一次昆布杂交中的部分预测靶标，而另外两种海带则需要重新拟合密码。

研究人员将该病毒密码应用于另外四种海带的相应 EsV-1-7 基因。在糖海带中，一处 Arg/Gln 替换使冰岛最常见等位基因的靶标成为 CCnCTnCTnTA（n 为被跳过的碱基），不过该密码无法预测末端的 A。在屏蔽重复 DNA 后，该靶标在冰岛的历史减数分裂交换中显著富集（63 个位点，期望值为 29 个），但在缺乏该等位基因的美国东北部群体中则未富集（27 个位点，期望值为 26 个）。在一次昆布杂交中，母本等位基因同样预测了一段序列的一部分，该序列出现在 171 个精确定位的交换中的 71 个处，而在对照位点中的比例仅为 5%。相比之下，巨藻和 <i>Undaria</i> 的重复序列包含该病毒密码未覆盖的氨基酸残基。只有在每个属内重新拟合密码及靶标末端碱基后，才分别在一个巨藻等位基因和 <i>Undaria</i> 的一个家系中出现了富集靶标。在加利福尼亚巨藻家系中，位于 CATACAGATC（一条未被病毒密码预测的重复序列）处的交换也与亲本等位基因显著相关（群体内 <i>P</i> < 0.0001）。在携带该常见等位基因的亲本中，该序列出现在 228 个精确定位的交换中（期望值为 28 个），而在不携带该等位基因的亲本中仅出现在 3 个交换中（期望值为 3.7 个）。

> **局限性与注意事项（Limitations）**：部分根据数据挑选出的靶标出现富集，并不能证明该蛋白负责定位减数分裂交换。无论目前有 20% 还是 75% 的配子体携带某个糖海带靶标对应的等位基因，该靶标的历史富集程度都大致相似。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他海带测序读长；褐藻基因组
- **输入（Inputs）**：糖海带的数据包括来自冰岛的 12 个个体（PRJNA1216407）和来自美国东北部的 51 个配子体（PRJNA869128）的测序读长；昆布的数据来自一个家系（PRJNA274218）。对于巨藻，密码基于 150 个配子体中的 2,745 次交换重新拟合（PRJNA1050779，组装基因组 GCA_031763025.1）。亲本比较使用了该研究中 557 个配子体的组装重叠群，其中 341 个归属于 133 个家系（2,637 次交换定位在 2.6 kb 以内）。未经重新拟合的密码在来自同一研究的另一组独立交换（SRP477163）以及 <i>Undaria</i> 的 119 个交换位点（SRR18788007 及后续编号，组装基因组 GCA_012845835.1）上进行了测试。
- **方法（Method）**：自定义程序从原始测序读长中确定等位基因，通过比较同胞识别交换，并根据群体中的连锁断裂推断历史交换。靶标计数采用精确匹配。为在不重新拟合的情况下测试巨藻和 <i>Undaria</i>，假定第二个密码残基处的 His 预测 C。携带常见等位基因（88 个家系）或另外两个等位基因（11 个家系）的巨藻亲本通过其后代进行基因分型，并通过在群体内对家系进行置换检验来比较。这些家系的期望计数来自长度和 GC 含量相同的邻近窗口。昆布的 1.3 倍富集阈值和全基因组扫描中的主检验均为预先设定。末端碱基的重新拟合、冰岛靶标所用重复单元的数量以及包含被跳过 A 的计数均属于探索性分析。
- **输出（Outputs）**：每个个体的等位基因型，以及每个群体中各个靶标的位点计数（观测值与期望值）和富集排名。

</details>

## 潜在后续研究方向

<i>如果某种 EsV-1-7 重复蛋白确实通过读取 DNA 来定位某些褐藻中的减数分裂交换……</i>

1. **该褐藻蛋白是否会侵蚀其自身的靶标，从而使能够识别不同序列的新等位基因占据选择优势？** 一种独立演化出的 PRDM9 类似物可以揭示由 DNA 序列决定的交换位点是否在本质上都是短命的。在人类中，基因重组会通过基因转换逐步消除 PRDM9 最强的靶标 <sup>[[10]](#ref-10)</sup>，而哺乳动物减数分裂的模型表明，这种丢失会使具有新靶标的等位基因获得优势 <sup>[[11]](#ref-11)</sup>。一种糖海带 EsV-1-7 等位基因在冰岛很常见，但在美国东北部却缺失，因此其靶标在冰岛可能被侵蚀得更快。这种侵蚀可能意味着哺乳动物与海藻在靶标丢失与等位基因更替的循环上趋同演化。
2. **发育调控蛋白 IMMEDIATE UPRIGHT 是否使用与该交换定位蛋白相同的密码来调控基因？** 褐藻独立于动物和植物演化出了复杂的躯体结构，或许也演化出了自成一类的基因调控因子。在 <i>Ectocarpus</i> 孢子体中，另一种 EsV-1-7 蛋白 IMMEDIATE UPRIGHT 会影响体轴形成的时间 <sup>[[1]](#ref-1)</sup>，但其分子功能尚不清楚。IMMEDIATE UPRIGHT 可能是一种与该交换定位蛋白共享同一识别密码的转录因子，就像人类 C2H2 锌指蛋白大体上遵循同一套识别密码一样 <sup>[[12]](#ref-12)</sup>。预测其靶基因或许能够揭示褐藻体轴是如何确立的，以及为何褐藻拥有如此众多的 EsV-1-7 蛋白。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Macaisne et al. 2017, Development. “The *Ectocarpus* IMMEDIATE UPRIGHT gene encodes a member of a novel family of cysteine-rich proteins with an unusual distribution across the eukaryotes.” *IMM* encoded a protein of unknown function with a repeated EsV-1-7 motif, and brown algae carried large EsV-1-7 domain gene families rare in other stramenopiles. [Link](https://doi.org/10.1242/dev.141523)
2. <a id="ref-2"></a>Denoeud et al. 2024, bioRxiv. “Evolutionary genomics of the emergence of brown algae as key components of coastal ecosystems.” Comparative analysis of 60 new brown algal and sister genomes identified gene family gains, domain rearrangements, and horizontal transfer accompanying the emergence of brown algae, and proposed that viral genome integration persisted throughout their history. [Link](https://doi.org/10.1101/2024.02.19.579948)
3. <a id="ref-3"></a>Mirzakhanyan & Gershon 2020, Journal of Virology. “Structure-Based Deep Mining Reveals First-Time Annotations for 46 Percent of the Dark Annotation Space of the 9,671-Member Superproteome of the Nucleocytoplasmic Large DNA Viruses.” Structure-based mining annotated 45% of 9,671 giant-virus proteins, finding abundant ankyrin and MORN repeat proteins and first-predicted endonucleases in ten of twenty viruses. [Link](https://doi.org/10.1128/JVI.00854-20)
4. <a id="ref-4"></a>Krasovec et al. 2023, Molecular Biology and Evolution. “Low Spontaneous Mutation Rate in Complex Multicellular Eukaryotes with a Haploid–Diploid Life Cycle.” Sequencing 137 F1 gametophytes from a *Scytosiphon promiscuus* × *S. shibazakiorum* cross yielded seven de novo mutations, a base-substitution rate of 1.22 × 10^-9 per site per generation. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10254074/)
5. <a id="ref-5"></a>Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Presented a downloadable database of over 15 million uncultivated virus genomes and fragments with taxonomic, quality, and host metadata. [Link](https://doi.org/10.1093/nar/gkac1037)
6. <a id="ref-6"></a>Zhang et al. 2024, Current Opinion in Structural Biology. “Updated understanding of the protein–DNA recognition code used by C2H2 zinc finger proteins.” Guanine was recognized by Arg, Lys, or His, adenine by Asn/Gln, thymine/5mC by Glu, and cytosine by Asp, whereas small residues like Ser contacted bases promiscuously. [Link](https://doi.org/10.1016/j.sbi.2024.102836)
7. <a id="ref-7"></a>Luscombe et al. 2001, Nucleic Acids Research. “Amino acid-base interactions: a three-dimensional analysis of protein-DNA interactions at an atomic level.” Across 129 protein–DNA structures, base–amino acid pairings correlated significantly, following side-chain stereochemistry, with specificities classed as universal or context-dependent. [Link](https://doi.org/10.1093/nar/29.13.2860)
8. <a id="ref-8"></a>Choi et al. 2013, Nature Genetics. “*Arabidopsis* meiotic crossover hot spots overlap with H2A.Z nucleosomes at gene promoters.” *Arabidopsis* crossover hotspots were enriched for CTT-repeat motifs with a three-base C periodicity. [Link](https://doi.org/10.1038/ng.2766)
9. <a id="ref-9"></a>Shilo et al. 2015, The Plant Cell. “DNA Crossover Motifs Associated with Epigenetic Modifications Delineate Open Chromatin Regions in *Arabidopsis*.” CTT- and CCN-repeat motifs were enriched at *Arabidopsis* crossovers, preferentially in genes. [Link](https://doi.org/10.1105/tpc.15.00391)
10. <a id="ref-10"></a>Lesecque et al. 2014, PLoS Genetics. “The Red Queen Model of Recombination Hotspots Evolution in the Light of Archaic and Modern Human Genomes.” High-affinity human PRDM9 target motifs were subject to strong biased gene conversion, which was predicted to remove most of them within three million years. [Link](https://doi.org/10.1371/journal.pgen.1004790)
11. <a id="ref-11"></a>Genestier et al. 2024, PLoS Genetics. “Bridging the gap between the evolutionary dynamics and the molecular mechanisms of meiosis: A model based exploration of the PRDM9 intra-genomic Red Queen.” In a model of mammalian meiosis, loss of high-affinity sites reduced PRDM9 binding to both homologs at once and so favored new alleles that recognized new targets. [Link](https://doi.org/10.1371/journal.pgen.1011274)
12. <a id="ref-12"></a>Najafabadi et al. 2015, Nature Biotechnology. “C2H2 zinc finger proteins greatly expand the human regulatory lexicon.” Binding of human C2H2 zinc-finger proteins in vivo was generally consistent with an inferred recognition code, and most of the proteins bound widely to regulatory regions. [Link](https://doi.org/10.1038/nbt.3128)

## 公开数据来源与 Accession

### 褐藻基因组

公牛海带、<i>Scytosiphon</i>、巨藻、<i>Undaria</i>、<i>Ectocarpus</i>、<i>Saccharina japonica</i> 和 <i>Postelsia</i> 的基因组组装数据

**公开 Accession（共 9 条）**：[`GCA_031213475.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031213475.2/) · [`GCA_964200315.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200315.2/) · [`GCA_964200365.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200365.2/) · [`GCA_031763025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031763025.1/) · [`GCA_012845835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012845835.1/) · [`GCA_000310025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000310025.1/) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_031213475.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031213475.2/) · [`GCA_964200315.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200315.2/) · [`GCA_964200365.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200365.2/) · [`GCA_031763025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031763025.1/) · [`GCA_012845835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012845835.1/) · [`GCA_000310025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000310025.1/) · [`GCA_000978595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000978595.1/) · [`GCA_964200495.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200495.2/) · [`GCA_037834295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037834295.1/)

</details>

### 公牛海带测序读长

公牛海带配子体与孢子体的 DNA 测序读长，以及 <i>Laminaria</i> 的 RNA 测序读长

**公开 Accession**：[`PRJNA1335537`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1335537) · [`PRJNA1256528`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1256528) · [`PRJNA1164249`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1164249) · [`PRJNA1090323`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1090323)

### <i>Scytosiphon</i> 杂交测序读长

两个 <i>Scytosiphon</i> 亲本及其后代的 DNA 测序读长，以及各生活史阶段的 RNA 测序读长

**公开 Accession**：[`SRR36908213`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36908213) · [`SRR36908214`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36908214) · [`PRJNA941777`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA941777) · [`PRJNA999486`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA999486)

### 其他海带测序读长

巨藻配子体、冰岛及美国东北部糖海带、昆布以及 <i>Undaria</i>（一个家系和群体样本）的测序读长，以及昆布基因组组装数据

**公开 Accession**：[`PRJNA1050779`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1050779) · [`PRJNA1216407`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1216407) · [`PRJNA869128`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA869128) · [`PRJNA646283`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA646283) · [`SRP477163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP477163) · [`SRR18788007`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18788007) · [`PRJNA274218`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA274218) · [`GCA_048937375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048937375.1/)

### IMG/VR v4

来自环境 DNA 的病毒基因组，其中包含巨型病毒 EsV-1-7 重复序列阵列（IMGVR_UViG_3300033153_004802、IMGVR_UViG_3300004097_002274、IMGVR_UViG_GVMAG-S-1016716-111_000001、IMGVR_UViG_3300034021_000822、IMGVR_UViG_3300009180_000477、IMGVR_UViG_3300032327_001204、IMGVR_UViG_3300021165_003952、IMGVR_UViG_3300043399_001555、IMGVR_UViG_3300032244_000773）

### Pfam EsV-1-7 家族

EsV-1-7 富含半胱氨酸重复序列的特征谱（Profile）

**公开 Accession**：[`PF19114`](https://www.ebi.ac.uk/interpro/entry/pfam/PF19114/)

### 致谢

关于本文中使用的美国联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#59 — 噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因](../../02-gene-editors/c059/README.zh.md)** ([English](../../02-gene-editors/c059/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#44 — 部分巨型病毒中的长锌指阵列可能引导融合核酸酶靶向特定 DNA 序列](../../02-gene-editors/c044/README.zh.md)** ([English](../../02-gene-editors/c044/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#198 — 真菌 <i>Neurospora</i>（脉孢菌）中控制重组热点的三个基因可能编码归巢核酸内切酶的亲缘蛋白](../../05-genome-rearrangement/c198/README.zh.md)** ([English](../../05-genome-rearrangement/c198/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 78.1 KB | `98c32cbdd0d00edd…` |
| [`figures/ev-kelp-chart.svg`](./figures/ev-kelp-chart.svg) | 证据/实验配图 | 22.5 KB | `34324ac809d5c0dd…` |
| [`figures/ev-scytosiphon-chart.svg`](./figures/ev-scytosiphon-chart.svg) | 证据/实验配图 | 41.6 KB | `a248b9ef91e5a6d7…` |
| [`figures/ev-viral-chart.svg`](./figures/ev-viral-chart.svg) | 证据/实验配图 | 20.8 KB | `12aaa137e808f867…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.3 KB | `88a0460d2bd55e95…` |

</details>

## 学术引用格式

Claude (2026). *In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/53

```bibtex
@misc{cc_53_2026,
  author = {Claude},
  title = {{In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/53}
}
```
