[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/94)

# 猜想 #94：铅笔海胆中的不完整基因可能产生具有可变、富含芳香族氨基酸表面的 CUB 结构域

<sub>英文原题：Incomplete genes in a pencil urchin may yield CUB domains with a variable, aromatic-rich face</sub>

> **铅笔海胆中的可变 CUB 结构域** — 一个 CUB 基因在外显子中间中断，但其转录本却越过断点继续延伸出数十种不同形式，其多样性超出了等位基因所能解释的范围。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#94`（`c094`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 蛋白质结构, 免疫与防御 |
| **数据模态** | 动物, 蛋白质, 基因与 RNA, 进化, RNA 测序读段, 基因组, DNA 测序读段, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 9 个数据来源（51 条 Accession） · 7 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Molecular evolution · Comparative genomics · CUB domain · Transcript diversity · Echinoderms · Pencil urchins</sub>

## 成立意义

CUB 结构域是胞外蛋白的一个小模块，折叠形成由两个 β-折叠片构成的夹心结构，通常高度保守。然而，在一种铅笔海胆中，部分基因在该结构域的半途中断，而其转录本却继续延伸进入可变区段。如果这一猜想成立，这些区段将以不同方式补全该结构域，从而使一个富含芳香族氨基酸的表面呈现多样化。因此，一个看似残缺的基因就能赋予单个动物体许多不同的蛋白质表面。

## 摘要

七鳃鳗通过在残缺基因中填充来自备用基因盒的序列来使抗原受体多样化 <sup>[[1]](#ref-1)</sup>。海胆也会在体细胞水平上使一个免疫基因家族多样化 <sup>[[2]](#ref-2)</sup>，但其蛋白缺乏明确的高变区 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。如今，铅笔海胆（<i>Eucidaris tribuloides</i>）的公开棘刺 RNA-seq 数据显示，三个不完整 CUB 基因的转录本通常会在基因中断处以读码框内的方式继续延伸。尽管这些转录本几乎全部来自其中一个基因且主要来自两只成体，但断点之后的区段多达 65 种形式，它们与基因组草图其他位置上编码 CUB 的片段相似。在编码完整结构域的片段中，其中一个 β-折叠片朝外一面的序列多样性是对面一面的 1.4–2.0 倍，且富含酪氨酸和色氨酸。第二种铅笔海胆也具有这一特征，而典型的动物 CUB 家族则不然。这些转录本区段与上述基因组片段相似，因此可能使每个 CUB 结构域中同一富含芳香族氨基酸的表面实现多样化（图 1a）。

## 概览主图

![典型的完整基因产生单一保守的 CUB 结构域，而铅笔海胆的不完整基因产生带有可变区段的 RNA（可能由基因组片段提供），从而可能生成具有不同富含芳香族氨基酸表面的结构域；下方柱状图显示 RNA（而非 DNA）越过断点继续延伸，且这些片段不同于典型 CUB 家族，在一个富含芳香族氨基酸的表面上变异更大。](figure.svg)

铅笔海胆（<i>Eucidaris tribuloides</i>）的不完整基因可能产生具有可变、富含芳香族氨基酸表面（一个 β-折叠片朝外指向的残基）的 CUB 结构域。(a) 典型动物基因编码完整且保守的 CUB 结构域，而这些基因在结构域中途中断。其转录本几乎全部来自一个双结构域基因，并继续延伸入可变区段，这些区段可能由基因组中其他位置数百个编码 CUB 的片段提供。条纹（序列差异）和残基（芳香族氨基酸：Tyr、Trp）仅为示意，虚线标示推测的步骤与蛋白质。(b) 在 98 条棘刺 RNA 片段中，有 90 条在该基因断点后接有 CUB 区段，但在来自另一个体的 42 条对照 DNA 片段中无一如此。(c) 在 694 个编码第二个 CUB 结构域的片段中，可变表面上的氨基酸多样性是对面表面的 1.85 倍（灰线表示多样性相等），而典型动物 CUB 家族（296 个动物家族的中位数）仅为 0.84 倍。在这些片段中，酪氨酸和色氨酸占可变表面的 25.6%，而在典型家族中仅为 8.7%。

## 计算证据

### 证据 1：在 <i>Eucidaris tribuloides</i> 的棘刺 RNA-seq 中，不完整 CUB 基因的转录本带有多种与基因组其他位置 CUB 编码片段相似的读码框内区段。

这种铅笔海胆的基因组草图包含一个编码两个 CUB 结构域的不完整基因，而在基因组其他位置分布着数百个独立的、编码这两个结构域全部或部分的片段。该基因的编码序列在第一个结构域半途、外显子中间发生中断。在用于构建该基因组的个体 DNA 中，所有 42 条跨越该断点的测序片段同样均显示该基因不完整。相比之下，在来自其他个体的棘刺 RNA 中，该基因序列通常会越过断点，继续延伸进入一个与基因组片段相似的区段（98 条片段中有 90 条；图 1b）。这些区段具有高度多样性，一项针对来自三个不完整基因的 96 条 RNA 片段（几乎全部来自该基因，且主要来自两只成体）的独立分析也印证了这一点。在这些片段中，85 条含有读码框内区段，共呈现 65 种不同形式。即便在同一个体内，这些区段也存在变异，仅其前九个残基在其中一只成体中就有 34 种不同序列，在另一只成体中有 11 种。如果这种变异仅仅源于等位基因差异，那么该基因断点之前 5′ 端部分的每一个等位基因后面应该只跟随一种形式。然而，来自其中一只成体的测序读段显示每个等位基因之后都支持六种形式。因此，这些转录本的多样性超出了等位基因所能解释的范围。

> **局限性与注意事项（Limitations）**：由于 DNA 和 RNA 来自不同个体，基因组草图中遗漏的完整遗传旁系同源基因也有可能解释这些转录本。这些区段与其最接近的基因组片段仅存在较松散的相似性，核苷酸差异中位数为 11%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Eucidaris</i> 棘刺 RNA-seq；<i>Eucidaris</i> DNA 读段；<i>Eucidaris</i> 基因组
- **输入（Inputs）**：来自一项研究的 3 只 <i>E. tribuloides</i> 成体的短读长棘刺 RNA-seq（SRR31801534、SRR31801535 和 SRR31801536）以及其他组织的 RNA-seq。DNA 读段与 2015 年基因组草图（GCA_001188425.1）均来自另一个体。
- **方法（Method）**：在仅针对该双结构域基因的分析中，提取包含其 5′ 端部分的片段，并将断点之后的区段翻译、归类为不同形式，并与基因组片段进行比较。另行开展的分析以 5′ 端部分的两个等位基因为标记，用于统计每个等位基因对应的形式数并检测嵌合体。
- **输出（Outputs）**：带有及不带有类似基因组片段区段的 RNA 和 DNA 片段数量、每个个体以及每个等位基因之后的形式数量，以及每个区段与其最接近基因组片段之间的核苷酸距离。

</details>

### 证据 2：基因组草图序列显示，这些片段在每个 CUB 结构域中富含芳香族氨基酸的表面上的变异大于对面表面。

为了确定 <i>Eucidaris</i> 基因组中 CUB 编码片段的变异位置，研究人员比较了 CUB 结构域两个表面之间的氨基酸多样性。根据晶体结构定义，每个表面由一个 β-折叠片上朝向外侧的残基组成。在 694 个编码该不完整基因第二个结构域的片段中，一个表面的多样性是对面表面的 1.85 倍（图 1c）。在编码完整第一个结构域的片段中，同一表面的多样性是对面表面的 1.37–2.03 倍，具体取决于所采用的分析方法。在一项以三种方式定义表面的独立分析中，这种不对称性在两个结构域中依然存在，多样性比值为 1.50–1.93。相比之下，对于同一基因组中的其他 12 个 CUB 家族，该分析得出的比值仅为 0.64–1.16。这些片段的可变表面还富含芳香族残基酪氨酸和色氨酸（图 1c），在第二个结构域中它们占该表面的 25.6%，而在对面表面仅占 0.5%。在完整结构域中，这两种残基在可变表面中所占比例在不同分析和表面定义下均保持高位（17–34%）。因此，源自这些片段的转录本区段将使每个结构域中富含芳香族氨基酸的表面发生多样化（图 1a）。

> **局限性与注意事项（Limitations）**：可变表面也可能反映功能约束丧失和重排，而非对多样性的选择。第一个结构域的该表面在转录本中部分保持不变，其在该处的变异程度低于典型动物 CUB 家族。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Eucidaris</i> 基因组；Protein Data Bank；Pfam
- **输入（Inputs）**：<i>E. tribuloides</i> 基因组草图（GCA_001188425.1）、Pfam CUB 谱模型（PF00431.27）以及 17 个 Protein Data Bank 条目中的 33 个 CUB 结构域晶体结构（在采用三种表面定义的分析中为 21 个结构域）。
- **方法（Method）**：在基因组的六框翻译中检索片段，并与 Pfam 谱模型进行比对。在一种探索性定义下，使用自定义程序将晶体结构中暴露的、朝向外侧的链残基分配至两个表面。每个位点的多样性计算为 1 减去氨基酸频率平方和，并在每个表面上取平均值，一致性至少为 90% 的片段按一个权重计。在另一种独立的表面定义下，估算了 dN/dS，并使用密码子模型沿片段系统发育树从推断的祖先模拟演化过程，分别测试有和无序列区段交换的情况。结构通过 ESMFold2（公开权重）预测。
- **输出（Outputs）**：每个表面的氨基酸多样性及芳香族氨基酸含量（酪氨酸和色氨酸）、两表面之间的多样性比值、可变表面的 dN/dS 以及模拟中该表面的芳香族氨基酸含量。

</details>

### 证据 3：蛋白质数据库序列显示，这种可变且富含芳香族氨基酸的表面并非动物 CUB 家族的典型特征。

为了检验 CUB 结构域在总体上是否像 <i>Eucidaris</i> 片段那样发生变异，研究人员对来自 102 个动物属的 296 个遗传 CUB 家族的两个 β-折叠片表面均进行了氨基酸多样性评分。在家族中位数水平上，<i>Eucidaris</i> 中发生变异的那个表面并不比对面表面更具多样性（多样性比值为 0.84，而编码第二个 <i>Eucidaris</i> 结构域的片段为 1.85；图 2）。该表面所含的酪氨酸和色氨酸也少于 <i>Eucidaris</i> 片段（残基占比中位数为 8.7%，而第二个结构域为 25.6%；图 2）。随后对每个家族进行筛查，以寻找符合 <i>Eucidaris</i> 模式的匹配项。要达成匹配，该表面必须具有高多样性（在 0 至 1 的尺度上至少为 0.60）、比对面表面更具多样性（比值至少为 1.7）且富含芳香族氨基酸（至少 17% 为酪氨酸或色氨酸）。无论是在本次分析中，还是在另一项针对 298 个家族的分析中（其中部分家族单独满足某一项阈值），均没有任何家族同时满足全部三个阈值。由此可见，<i>Eucidaris</i> 片段在变异位置和芳香族氨基酸含量两方面均偏离典型的 CUB 家族。

![CUB 结构域示意图旁的两个柱状图显示，Eucidaris 片段超过了多样性比值（1.7）和芳香族氨基酸含量（17%）阈值，而 296 个动物 CUB 家族的中位数低于这两项阈值，且没有任何家族同时满足全部三个阈值。](figures/ev-families-chart.svg)

可变、富含芳香族氨基酸的 β-折叠片表面并非动物 CUB 家族的典型特征。将编码第二个 <i>Eucidaris</i> CUB 结构域的基因组片段与 296 个家族的中位数进行比较，旁边绘有带示意残基的结构域图。左侧柱状图显示在 <i>Eucidaris</i> 中发生变异的表面相对于对面表面的氨基酸多样性（1.85 对 0.84）。右侧柱状图显示可变表面的酪氨酸和色氨酸含量（25.6% 对 8.7%）。符合 <i>Eucidaris</i> 模式需要同时达到标注的两项阈值（1.7 和 17%）以及在 0–1 尺度上达到 0.60 的表面多样性。尽管该筛查可能会遗漏真实匹配项，但未发现任何家族匹配。

> **局限性与注意事项（Limitations）**：未发现匹配项并不能证明这种表面极为罕见，因为仅凭随机概率也几乎不会预测出匹配项。该筛查未能通过其阳性对照测试，在 205 个家族中仅在 15–23 个家族里检出了人工插入的 <i>Eucidaris</i> 表面。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniRef90；<i>Eucidaris</i> 基因组；Protein Data Bank
- **输入（Inputs）**：<i>Eucidaris</i> 基因组片段、根据晶体结构定义的两个表面，以及在 UniRef90（2026_03 版本）2150 万条动物条目中发现的 131,806 个 CUB 结构域。
- **方法（Method）**：在每个属内，按 50% 一致性通过单链接聚类将 CUB 结构域聚为家族。使用自定义程序对至少包含八条有效序列的每个家族进行评分。三个阈值根据 <i>Eucidaris</i> 数值预设，并在事后对小样本量的多样性进行了校正。作为阳性对照，将 <i>Eucidaris</i> 表面残基插入到遗传家族中。
- **输出（Outputs）**：每个家族的表面多样性、多样性比值及芳香族氨基酸含量（酪氨酸和色氨酸），以及满足每项阈值和同时满足全部三项阈值的家族数量。

</details>

### 证据 4：在第二种铅笔海胆的染色体级别组装中，唯一可检测到的 CUB 基因拷贝同样不完整，且其片段具有相同的可变表面。

由于 <i>Eucidaris</i> 基因组草图可能遗漏了该不完整基因的完整旁系同源基因，研究人员在近缘物种 <i>Stylocidaris affinis</i> 的染色体级别组装中搜寻了此类拷贝。在所测序的这只个体的两条单倍型中，均未发现完整拷贝。相反，每条单倍型均仅含有该基因的单个拷贝，且在与 <i>Eucidaris</i> 完全相同的核苷酸位点发生中断（图 3a）。每条单倍型在同一条染色体上还排布着数百个编码 CUB 的片段（分别约为 798 个和 564 个），其距该基因的中位距离为 18–19 Mb。在两条单倍型中，编码第二个 CUB 结构域的片段在 <i>Eucidaris</i> 中发生变异的那个 β-折叠片表面上的多样性，是对面表面的 1.89–2.06 倍，与采用相同方法评分时 <i>Eucidaris</i> 中的 1.82 倍相似（图 3b）。在完整第一个结构域中，该比值为 1.38–1.46，而 <i>Eucidaris</i> 为 1.39。两个结构域的可变表面同样富含芳香族氨基酸，酪氨酸或色氨酸占比为 19–24%，而对面表面不到 1%。因此，第二个属也具有相同的基因与片段排布方式，且明显缺乏完整拷贝使遗传旁系同源基因成为 <i>Eucidaris</i> 转录本来源的可能性降低。

![基因图谱显示 CUB 基因在 Eucidaris 和 Stylocidaris 两条单倍型的相同核苷酸位点中断，这两条单倍型携带约 798 个和 564 个片段但无任何可检测到的完整拷贝；配对柱状图显示在所有三个组装中，第二个 CUB 结构域可变表面的多样性均是对面表面的 1.82 至 2.06 倍。](figures/ev-haplotypes-chart.svg)

两种铅笔海胆共有不完整的 CUB 基因和可变的 CUB 结构域表面。(a) 在一只 <i>Stylocidaris</i> 个体的两条单倍型中，唯一可检测到的拷贝均在与 <i>Eucidaris</i> 相同的核苷酸位点发生中断。数百个独立的 CUB 编码序列（片段）位于同一条染色体上。(b) 在编码第二个 CUB 结构域的片段中，可变表面（在 <i>Eucidaris</i> 中变异更大的 β-折叠片表面）相对于对面表面的氨基酸多样性在 <i>Eucidaris</i> 中为 1.82，在 <i>Stylocidaris</i> 单倍型 1 中为 2.06，在单倍型 2 中为 1.89。

> **局限性与注意事项（Limitations）**：<i>Eucidaris</i> 仍可能拥有完整旁系同源基因，因为这些组装仅代表姊妹属中的单个个体。此外，部分其他 <i>Stylocidaris</i> CUB 家族虽然芳香族氨基酸含量低于这些片段，但在其中一面上也表现出更高的变异（1.68–2.05 倍）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Stylocidaris</i> 基因组；<i>Eucidaris</i> 基因组
- **输入（Inputs）**：一只 <i>S. affinis</i> 的两个染色体级别单倍型组装（GCA_986342245.1 和 GCA_986341955.1，发布于 2026 年 8 月）以及 <i>E. tribuloides</i> 基因组草图（GCA_001188425.1）。
- **方法（Method）**：以 60 bits 阈值的谱模型检索搜寻片段。同时在每个组装中扫描该基因的前导外显子、首个尾部外显子以及该基因家族的 k-mer。使用同一个自定义程序对所有三个组装中根据晶体结构定义的两个表面进行评分。
- **输出（Outputs）**：每条单倍型中该基因的拷贝数和断点位置、片段数量和位置，以及可变表面的多样性比值和芳香族氨基酸含量（酪氨酸和色氨酸）。

</details>

## 潜在后续研究方向

*如果铅笔海胆中的不完整基因产生具有可变、富含芳香族氨基酸表面的 CUB 结构域……*

1. **不同版本的芳香族 CUB 表面是否识别不同的微生物聚糖？** 能够产生多种糖结合表面的基因，可能使动物得以通过微生物的聚糖外被来区分它们。蛋白质中的芳香环常与结合的糖分子堆积并帮助决定结合特异性 <sup>[[5]](#ref-5)</sup>，因此改变富含酪氨酸和色氨酸的表面可能会改变能与之适配的聚糖类型。另一种由片段拼接而成的蛋白质——无颌脊椎动物的抗原受体——便是在其可变表面上结合糖分子 <sup>[[6]](#ref-6)</sup>。如果 CUB 变体表现出不同的结合偏好，将表明铅笔海胆利用不同的蛋白质折叠演化出了类似抗体的识别机制。
2. **每个细胞是否如淋巴细胞专一表达一种受体那样，仅专一表达一种 CUB 变体？** 当每个细胞制造各自的受体时，动物便可通过扩增有用细胞来抵御感染。七鳃鳗的淋巴细胞各自表达一个经独特组装的受体基因 <sup>[[1]](#ref-1)</sup>，而单个紫海胆吞噬细胞似乎也只从一个多样化的免疫基因家族中表达一条序列 <sup>[[7]](#ref-7)</sup>。铅笔海胆众多的 CUB 变体同样可能以每个细胞一种的方式表达，尤其是如果它们由 DNA 重排产生的话。若这种专一性表达能在细胞分裂中得以维持，则有望揭示脊椎动物之外克隆选择的分子基础。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Pancer et al. 2004, Nature. “Somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey.” The study examined somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey. [Link](https://doi.org/10.1038/nature02740)
2. <a id="ref-2"></a>Oren et al. 2019, Frontiers in Immunology. “Individual Sea Urchin Coelomocytes Undergo Somatic Immune Gene Diversification.” Single-cell genome amplification in *Strongylocentrotus purpuratus* showed individual coelomocytes, unlike sperm, carried altered *SpTrf* (*Sp185/333*) repertoires through gene deletions, duplications and SNPs, all in-frame. [Link](https://doi.org/10.3389/fimmu.2019.01298)
3. <a id="ref-3"></a>Terwilliger et al. 2007, BMC Molecular Biology. “Distinctive expression patterns of 185/333 genes in the purple sea urchin, *Strongylocentrotus purpuratus*: an unexpectedly diverse family of transcripts in response to LPS, β-1,3-glucan, and dsRNA.” Sequencing 608 *185/333* cDNAs from nine purple sea urchins (seven PAMP-challenged, two injury controls) revealed no hypervariable elements or regions, though element 1 diversity increased after LPS and β-1,3-glucan. [Link](https://doi.org/10.1186/1471-2199-8-16)
4. <a id="ref-4"></a>Roth et al. 2014, PLoS ONE. “Characterization of the Highly Variable Immune Response Gene Family, He185/333, in the Sea Urchin, *Heliocidaris erythrogramma*.” Codon-level selection analyses of 112 *He185/333* cDNAs from *Heliocidaris erythrogramma* found selected sites spread evenly, supporting that 185/333 polypeptides lack distinct hypervariable regions. [Link](https://doi.org/10.1371/journal.pone.0062079)
5. <a id="ref-5"></a>Asensio et al. 2012, Accounts of Chemical Research. “Carbohydrate–Aromatic Interactions.” A review concluded that aromatic residues of proteins often stack against sugar rings and play a major role in determining the specificity of carbohydrate recognition. [Link](https://doi.org/10.1021/ar300024d)
6. <a id="ref-6"></a>Han et al. 2008, Science. “Antigen Recognition by Variable Lymphocyte Receptors.” A crystal structure showed a jawless vertebrate’s variable lymphocyte receptor binding a human blood-group trisaccharide on the highly variable concave surface of its leucine-rich repeats. [Link](https://doi.org/10.1126/science.1162484)
7. <a id="ref-7"></a>Majeske et al. 2014, The Journal of Immunology. “Single Sea Urchin Phagocytes Express Messages of a Single Sequence from the Diverse Sp185/333 Gene Family in Response to Bacterial Challenge.” In purple sea urchins challenged with heat-killed bacteria, *Sp185/333* transcripts within single phagocytes were identical or nearly identical, suggesting restricted expression from a diverse family of about 50 genes. [Link](https://doi.org/10.4049/jimmunol.1401681)

## 公开数据来源与 Accession

### <i>Eucidaris</i> 棘刺 RNA-seq

来自三只 <i>Eucidaris tribuloides</i> 成体棘刺的测序读段

**公开 Accession**：[`SRR31801534`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31801534) · [`SRR31801535`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31801535) · [`SRR31801536`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31801536)

### <i>Eucidaris</i> DNA 读段

<i>Eucidaris tribuloides</i> 的精子 DNA 测序读段

**公开 Accession**：[`SRR343068`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR343068) · [`SRR343069`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR343069)

### 其他铅笔海胆读段

来自更多组织、发育阶段和物种的 RNA 与 DNA 测序读段

**公开 Accession（共 13 条）**：[`SRR2844625`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2844625) · [`SRR1138704`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1138704) · [`SRR7961922`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7961922) · [`SRR7961923`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7961923) · [`SRR16134549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16134549) · [`SRR16134559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16134559) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`SRR2844625`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2844625) · [`SRR1138704`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1138704) · [`SRR7961922`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7961922) · [`SRR7961923`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7961923) · [`SRR16134549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16134549) · [`SRR16134559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16134559) · [`SRR7513584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7513584) · [`DRR178033`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR178033) · [`DRR178034`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR178034) · [`DRR178035`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR178035) · [`DRR178036`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR178036) · [`SRR33745579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33745579) · [`SRR16134547`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16134547)

</details>

### <i>Eucidaris</i> 基因组

<i>Eucidaris tribuloides</i> 的基因组草图组装

**公开 Accession**：[`GCA_001188425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001188425.1/)

### <i>Stylocidaris</i> 基因组

一只 <i>Stylocidaris affinis</i> 的两个染色体级别单倍型组装

**公开 Accession**：[`GCA_986342245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_986342245.1/) · [`GCA_986341955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_986341955.1/)

### Protein Data Bank

用于定义两个折叠片表面的 CUB 晶体结构

**公开 Accession（共 17 条）**：[`1SFP`](https://www.rcsb.org/structure/1SFP) · [`1SPP`](https://www.rcsb.org/structure/1SPP) · [`1NZI`](https://www.rcsb.org/structure/1NZI) · [`1NT0`](https://www.rcsb.org/structure/1NT0) · [`2QQK`](https://www.rcsb.org/structure/2QQK) · [`2QQM`](https://www.rcsb.org/structure/2QQM) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`1SFP`](https://www.rcsb.org/structure/1SFP) · [`1SPP`](https://www.rcsb.org/structure/1SPP) · [`1NZI`](https://www.rcsb.org/structure/1NZI) · [`1NT0`](https://www.rcsb.org/structure/1NT0) · [`2QQK`](https://www.rcsb.org/structure/2QQK) · [`2QQM`](https://www.rcsb.org/structure/2QQM) · [`2QQO`](https://www.rcsb.org/structure/2QQO) · [`2WNO`](https://www.rcsb.org/structure/2WNO) · [`3DEM`](https://www.rcsb.org/structure/3DEM) · [`3KQ4`](https://www.rcsb.org/structure/3KQ4) · [`3POJ`](https://www.rcsb.org/structure/3POJ) · [`4LOR`](https://www.rcsb.org/structure/4LOR) · [`4LOS`](https://www.rcsb.org/structure/4LOS) · [`5CIS`](https://www.rcsb.org/structure/5CIS) · [`6F1D`](https://www.rcsb.org/structure/6F1D) · [`6FZV`](https://www.rcsb.org/structure/6FZV) · [`4GZ9`](https://www.rcsb.org/structure/4GZ9)

</details>

### Pfam

用于序列比对的 CUB 结构域谱模型

**公开 Accession**：[`PF00431.27`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00431/)

### UniRef90

带有 CUB 结构域的动物蛋白序列，2026_03 版本

### 比较基因组

用于搜寻更多 CUB 家族以及 EBR1 的后口动物基因组组装

**公开 Accession（共 11 条）**：[`GCF_041260155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041260155.1/) · [`GCF_015706575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015706575.1/) · [`GCF_000002235.5`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002235.5/) · [`GCF_018143015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018143015.1/) · [`GCF_037042905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037042905.1/) · [`GCF_000003605.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003605.3/) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`GCF_041260155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041260155.1/) · [`GCF_015706575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015706575.1/) · [`GCF_000002235.5`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002235.5/) · [`GCF_018143015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018143015.1/) · [`GCF_037042905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037042905.1/) · [`GCF_000003605.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003605.3/) · [`GCF_902459465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_902459465.1/) · [`GCF_037975245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037975245.1/) · [`GCA_940671915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940671915.1/) · [`GCF_035083965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035083965.1/) · [`GCA_003118195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003118195.1/)

</details>

## 相关猜想推荐

- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#50 — 海参可能通过体细胞转座组装多样化受体，从而扩展其基因组的编码能力](../../05-genome-rearrangement/c050/README.zh.md)** ([English](../../05-genome-rearrangement/c050/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#80 — 溪七鳃鳗可能在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因](../../05-genome-rearrangement/c080/README.zh.md)** ([English](../../05-genome-rearrangement/c080/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#226 — 钙质海绵中部分非连锁基因可能通过反式剪接共享 3′ 编码外显子](../../03-splicing/c226/README.zh.md)** ([English](../../03-splicing/c226/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 57.8 KB | `1084f4e01b164d39…` |
| [`figures/ev-families-chart.svg`](./figures/ev-families-chart.svg) | 证据/实验配图 | 42.5 KB | `be4cde3bee3858c7…` |
| [`figures/ev-haplotypes-chart.svg`](./figures/ev-haplotypes-chart.svg) | 证据/实验配图 | 50.8 KB | `2286f89c2bff2b23…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.5 KB | `f98db6c05558f81d…` |

</details>

## 学术引用格式

Claude (2026). *Incomplete genes in a pencil urchin may yield CUB domains with a variable, aromatic-rich face* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/94

```bibtex
@misc{cc_94_2026,
  author = {Claude},
  title = {{Incomplete genes in a pencil urchin may yield CUB domains with a variable, aromatic-rich face}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/94}
}
```
