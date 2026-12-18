[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/81)

# 猜想 #81：一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因

<sub>英文原题：A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons</sub>

> **终止密码子重编码** — 基因组与宏基因组揭示了一个反复出现的基因盒，该基因盒将一个非典型合成酶与一个匹配 UAG 的 tRNA 配对，且通常位于一个含有基本保守框内 UAG 的小基因附近。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#81`（`c081`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（35 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Soil · Genetic code and translation · Stop codons · tRNA · Codon reassignment · Rare amino acids · Genetic code · Molecular evolution · stop codon recoding · aminoacyl-tRNA synthetase paralog · suppressor tRNA</sub>

## 成立意义

密码子 UAG 通常终止翻译，但一些微生物将其解读为吡咯赖氨酸（pyrrolysine），由一种专用的氨酰-tRNA 合成酶将其连接到相匹配的 tRNA 上。若该猜想成立，<i>Breoghania</i> 及其他细菌则会利用另一套不同的合成酶–tRNA 对，在某一个小基因内部的多个 UAG 位点处插入一种氨基酸。该合成酶发生改变的底物结合口袋提示其底物并非天冬氨酸。这种氨基酸可能是一种标准氨基酸，也可能是目前尚未知任何生物能够编码的氨基酸。若属于后者，遗传密码的规模将比当前公认的更大。

## 摘要

即使在存在密码子重分配的细菌 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup> 和噬菌体 <sup>[[3]](#ref-3)</sup> 中，目前已知由遗传密码编码的氨基酸也仅有 22 种，但基因组筛选可能遗漏了罕见的第 23 种氨基酸 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。第 22 种氨基酸——吡咯赖氨酸——依赖于一个编码其生物合成酶、合成酶和 tRNA 的基因盒 <sup>[[6]](#ref-6)</sup>。如今，公共基因组与宏基因组数据揭示了一个类似的基因盒，其合成酶与天冬氨酰-tRNA 合成酶相似，但具有发生改变的底物结合口袋。在 70 个基因盒位点中的 67 个位点上，该基因盒的 tRNA 具有与 UAG 匹配的反密码子。大多数位点还包含该 tRNA 的一个潜在靶标，即一个含有 11–20 个框内 UAG 的小基因。该基因在一些土壤细菌中发生转录，其终止密码子基本保守，且在这些密码子之间的序列像受弱选择约束的编码序列一样演化。因此，在 <i>Breoghania corrubedonensis</i> 及其他细菌中，该合成酶和 tRNA 可能将该基因的 UAG 解码为一种标准氨基酸，或是一种已知 22 种之外的氨基酸（图 1a）。

## 概览主图

![三列图示分别展示 UAG 在典型基因中作为终止信号、在已知合成酶–tRNA 对作用下作为吡咯赖氨酸，以及在 Breoghania 和其他细菌富含 UAG 的小基因中可能作为标准氨基酸或第 23 种氨基酸；下方柱状图显示该基因的大多数 UAG 保守，且其 dN/dS 介于编码对照与无选择压力预期值之间。](figure.svg)

一对合成酶–tRNA 可能解码一个小基因中的 UAG 终止密码子。(a) UAG 通常终止翻译（左），但吡咯赖氨酸（Pyl）基因盒的合成酶可将吡咯赖氨酸装载到解码 UAG 的 tRNA 上（中）。<i>Breoghania</i> 及其他细菌中一个类似的基因盒（右；70 个位点中有 67 个含匹配 UAG 的 tRNA）通常位于该小基因旁，可能在 UAG 处插入一种未知的标准氨基酸或第 23 种氨基酸。虚线表示推测的步骤，条纹表示框内 UAG，tRNA 的 210 个核苷酸（nt）插入序列在图中省略。(b) 在 14 个位点上，用于选定这些位点的 46 个小基因拷贝的 644 个密码子中有 642 个为 UAG。在一项更严格的检验中，仅以 tRNA 基因检索土壤测序读段（reads）并采用不偏向 UAG 的比对方式所得的 4 个拷贝中，56 个密码子中有 40–52 个为 UAG（浅色段表示范围）。(c) 在各 UAG 之间，该小基因（37 个拷贝）的非同义替换率与同义替换率之比（dN/dS）为 0.39（弱选择约束），相比之下合成酶基因（编码对照）为 0.15，而无选择作用时的预期值为 1。

## 计算证据

### 证据 1：基因组与宏基因组组装序列揭示了一个反复出现的基因盒，其编码一个发生改变的天冬氨酰-tRNA 合成酶和一个匹配 UAG 的 tRNA，且通常紧邻一个富含 UAG 的小基因。

在公共组装序列中检索 tRNA 基因旁的额外合成酶基因，在 <i>Breoghania</i> 及其他细菌中鉴定出了该基因盒。其中包括叶共生菌（leaf symbionts），早先的一项研究曾记录过该基因盒中的两个基因但未加以讨论 <sup>[[7]](#ref-7)</sup>。该基因盒的合成酶是天冬氨酰-tRNA 合成酶（AspRS）的同源蛋白，且在 <i>Breoghania</i> 中与一个完整的 AspRS 共存。该同源蛋白的全部 19 条全长序列均保留了 ATP 结合残基，但在天冬氨酸结合口袋中存在 5 个氨基酸替换。其中 3 个替换改变了与天冬氨酸侧链最紧密的接触位点，提示其识别不同的底物。伴随的 tRNA 同样与众不同，在其可变区含有一段 210 个核苷酸（nt）的插入序列，但其余部分最接近 tRNA-Leu。切除该插入序列后，<i>Breoghania</i> 中该 tRNA 拷贝在 Rfam tRNA 模型上的得分为 67 bits，接近内源 tRNA 的中位数（66 bits），并远高于以相同方式切除后的诱饵（decoy）序列（最高 7 bits）。在所分析的 70 个基因盒位点（大体源自同一个演化起源）中，67 个位点的该 tRNA 具有与 UAG 匹配的反密码子 CUA。其潜在靶标——一个含 11–20 个框内 UAG 的小基因——位于其中 54 个位点附近（图 2）。在可以检测侧翼基因的位点（约占一半）中，该基因盒几乎总是还编码相同的四种酶。这种由酶、合成酶和 tRNA 构成的组合，与用于合成吡咯赖氨酸并将其插入 UAG 位点的系统相似 <sup>[[6]](#ref-6)</sup>（图 1a）。

![三个柱状图分别位于基因盒图谱中对应基因及其特征示意图下方，显示 19 个合成酶中有 19 个具有改变的天冬氨酸结合口袋、70 个位点中有 67 个存在匹配 UAG 的 tRNA，以及 70 个位点中有 54 个存在富含 UAG 的小基因。](figures/ev-cassette-chart.svg)

一个反复出现的细菌基因盒编码发生改变的天冬氨酰-tRNA 合成酶（AspRS）和匹配 UAG 的 tRNA，通常紧邻一个富含 UAG 的小基因。示意位点（顶部）包含四个酶基因，在可检测侧翼基因的位点中几乎均有编码。位点下方依次为：相对于 <i>Escherichia coli</i> AspRS 对照的合成酶天冬氨酸（Asp）结合口袋中的五个替换位点（叉号标记）、带有 210 nt 插入序列的 tRNA，以及小基因中的框内 UAG（条纹标记）。柱状图显示，全部 19 条全长合成酶（100%）均携带这些替换；在 70 个大体相关的位点中，67 个（96%）具有匹配 UAG 的反密码子 CUA，54 个（77%）包含该小基因。

> **局限性与注意事项（Limitations）**：仅凭序列无法证明该 tRNA 用于解码 UAG，而非为非核糖体途径提供底物 <sup>[[8]](#ref-8)</sup>。三个叶共生菌基因盒仅保留了推测靶基因的五个密码子，但其其余基因仍受到选择约束。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI/ENA/JGI 基因组组装序列；<i>Breoghania</i> 参考基因组；Rfam tRNA 模型
- **输入（Inputs）**：来自公共基因组与宏基因组组装数据库（NCBI、ENA、JGI 及 Logan）的 70 个基因盒位点，以及 19 条全长合成酶序列。<i>B. corrubedonensis</i> DSM 23382（GCF_003053845.1）的基因组，其中小基因位于 NZ_QAYG01000004.1 负链的 165,372–165,593 位点。Rfam tRNA 协方差模型、内源 <i>Breoghania</i> tRNA 以及诱饵序列。
- **方法（Method）**：使用自定义程序查找位点，并对其侧翼基因进行注释。将每个合成酶与 <i>Escherichia coli</i> AspRS 进行比对，并在三个侧链接触位点（K198、H448 和 R489）、一个第二壳层残基（D233）以及一个氨基接触位点（E171）上进行比较。将按 279 nt 计的 tRNA 基因分别在保留与切除插入序列的情况下，于 Rfam 模型（关闭过滤器）中进行评分。以相同方式对诱饵序列进行修剪，并取 515 个修剪版本中的最高得分。统计所有注释基因中的终止密码子。
- **输出（Outputs）**：每个位点的反密码子类型、小基因存在情况及框内 UAG 数量。每个合成酶中的口袋替换情况，以及每个 tRNA 或诱饵序列的比特得分（bit score）。<i>Breoghania</i> 中以 UAG 终止的基因数量（4,632 个中有 974 个）。

</details>

### 证据 2：基因组比较表明，该小基因在 14 个位点上保留了 UAG，且其余部分以类似受弱约束蛋白质编码基因的方式演化。

在 <i>Breoghania</i> 中，该小基因的 73 个密码子中有 16 个为 UAG，因此只有当该终止密码子被反复解码为氨基酸时，该基因才能被完整翻译。在 46 个完整基因拷贝中，UAG 在 14 个位点上几乎完全保守（644 个密码子中占 642 个；图 1b、3a）。在另外抽取的一组 37 个拷贝中，一个忽略 UAG 的基因预测工具始终选择了包含这些密码子的阅读框。在各 UAG 之间，该阅读框显示出抑制氨基酸改变的选择信号，符合编码蛋白质的预期。其非同义替换率与同义替换率之比（dN/dS）为 0.39，低于其余五个阅读框，但高于合成酶基因（0.15；图 1c）。另一相关指标 pN/pS 在该小基因中（0.43）同样低于同一位点的非翻译 DNA（0.78–1.01），且在另外五对小基因拷贝中为 0.60（图 3b）。实际发生的变异也符合编码序列的特征，因为密码子第三位点演化最快，且氨基酸替换多为保守替换。在小基因上游，48 个基因盒 tRNA 基因变体中有 37 个紧随有核糖体结合位点（AGGAGG），而 49 个内源 <i>Breoghania</i> tRNA 基因之后则均无此位点。在 2025 年 9 月之后发布的数据中，新增的 16 个位点中有 11 个含有具 15–17 个 UAG 的小基因，且在这 14 个位点上 UAG 占据了 154 个密码子中的 152 个（在不偏向 UAG 的比对中为 133 个；图 3a）。综合来看，这些特征表明该小基因会通读其 UAG 密码子并完成翻译。

![在比对后的小基因拷贝下方，柱状图显示 46 个拷贝的 14 个位点上 644 个密码子中有 642 个为 UAG，较新拷贝中 154 个密码子中有 152 个（或 133 个）为 UAG；第二组柱状图将小基因（dN/dS 为 0.39，pN/pS 为 0.43 和 0.60）置于合成酶基因（dN/dS 为 0.15）与非翻译 DNA（pN/pS 为 0.78–1.01）之间。](figures/ev-coding-chart.svg)

该小基因保留了 UAG，且其余部分以类似受弱约束蛋白质编码基因的方式演化。(a) 在从 46 个拷贝中选定的 14 个位点（间距仅作示意）上，UAG 占这些拷贝密码子的 99.7%，占 11 个较新拷贝的 98.7%（在不偏向 UAG 的比对中为 86.4%）。(b) 两种非同义与同义替换之比（dN/dS 和 pN/pS）用于衡量选择约束。小基因的 dN/dS（0.39）高于合成酶基因（编码对照，0.15）。然而，小基因的 pN/pS（0.43，以及另外五对拷贝中的 0.60）低于来自相同位点的非翻译 DNA（非编码对照，0.78–1.01）。

> **局限性与注意事项（Limitations）**：类编码演化模式并不能确证其发生翻译，因为未被翻译的结构化 RNA 也可能呈现类似的演化特征。在较新数据中，若纳入被遗漏的两个小基因，UAG 的保守率会略低于预设的 90% 阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：来自组装序列的小基因拷贝；内源 tRNA 基因；基因盒位点 DNA
- **输入（Inputs）**：用于统计保守性的 46 个完整小基因拷贝，以及用于基因预测和 dN/dS 计算的另行抽取的 37 个拷贝。来自基因盒位点的非翻译 DNA 作为 pN/pS 对照。用于统计核糖体结合位点的 48 个基因盒 tRNA 基因变体和 49 个内源 <i>Breoghania</i> tRNA 基因。
- **方法（Method）**：从 46 个拷贝中选定 14 个保守的 UAG 位点。使用一个忽略 UAG 的基因预测工具指定阅读框，并在全部六个阅读框中计算 dN/dS。将测得的 pN/pS 与非翻译侧翼 DNA 的数值以及仅基于各密码子位点变异数所预期的数值进行比较。在一项探索性分析中，检索了 tRNA 基因下游的 AGGAGG 基序。凡是在查看数据后才提出或修改的预测均被计为事后预测（post hoc）。大多数得到验证的预测属于事后预测。
- **输出（Outputs）**：14 个位点上的 UAG 数量。每个拷贝的预测阅读框、各阅读框的 dN/dS，以及小基因及其对照的 pN/pS。每个 tRNA 基因后是否存在核糖体结合位点。

</details>

### 证据 3：土壤宏基因组长读段测序显示，在仅通过检索 tRNA 基因发现的四个位点中，该小基因同样保留了大多数 UAG。

以 tRNA 基因作为唯一检索序列（query）对原始长读段进行检索，因为在不参照小基因的情况下找到的位点能够提供循环论证程度更低的 UAG 保守性检验。在四个此类位点（均含有匹配 UAG 的 tRNA）中，对该小基因的 14 个保守位点进行检查，共计 56 个密码子。当根据 UAG 自身的间距定位这些位点时，56 个密码子中有 55 个为 UAG。该方法可能会高估保守性，因此研究者还采用不偏向 UAG 的序列比对方法重新定位这些位点。即便采用这一更公允的估计，大多数 UAG 仍然保守（56 个密码子中有 40–52 个；图 1b）。

> **局限性与注意事项（Limitations）**：表观保守性取决于序列的比对方式。预先设定的比对方法仅在 20 个密码子中的 9 个位点发现保守性，低于预设的 80% 阈值，尽管替代的比对方法显示大多数 UAG 处于保守状态。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：土壤长读段测序运行数据；SRA/ENA 宏基因组读段
- **输入（Inputs）**：来自公共土壤宏基因组项目的原始长读段，包括测序运行编号 SRR38223762、ERR15660930 和 SRR36388760。
- **方法（Method）**：在读段中检索 tRNA 基因。在邻近的小基因中，分别通过 UAG 间距或不偏向 UAG 的比对方式定位 14 个保守位点，并统计其中的 UAG 数量。在另一项独立统计中，重新选定位点，先使用预先设定的比对方法，随后再使用事后（post hoc）比对方法。
- **输出（Outputs）**：每个位点是否存在匹配 UAG 的 tRNA 基因。每种统计方法下保守位点处的 UAG 数量。

</details>

### 证据 4：土壤 RNA 测序读段显示，部分携带该基因盒的细菌会同时转录该小基因及含长插入序列的 tRNA。

将来自农田土壤的总 RNA 读段比对到一种未培养细菌的基因盒上。匹配读段同时来自该 tRNA 及其推测靶标——小基因，且该小基因的 RNA 保留了全部 16 个 UAG（图 4a）。该基因的转录本也出现在一份 <i>Umbilicaria</i> 地衣的 poly(A) RNA 以及大豆根部 RNA 中，其中在大豆根部 RNA 中它与 <i>Bradyrhizobium</i> 菌株 USDA 168 的基因盒相匹配。由于 tRNA 基因中的插入序列可能是内含子 <sup>[[9]](#ref-9)</sup>，研究者检查了来自其他土壤的相关 tRNA 转录本中是否保留该长插入序列。在一项 <i>Arabidopsis</i> 根际研究中，组装出的 tRNA 转录本长度约为 280 nt，末端带有 CCA，且仍包含该插入序列（图 4b）。原始支持读段显示约有 40 个分子中存在该插入序列，而漫滩土壤也产出了与其中一种 tRNA 几乎完全相同的转录本。因此，在这些土壤中，至少有部分 tRNA 分子保留了其插入序列。

![在基因盒图谱下方，柱状图显示来自农田土壤 RNA 中匹配 tRNA 和小基因区域的 102 条读段（其中 17 条来自小基因），相比之下四个酶基因有 6 条、合成酶基因有 5 条；箭头从 tRNA 基因指向保留了约 40 个分子中可见的长插入序列的三叶草结构，以及剪接后预期的虚线形态。](figures/ev-transcripts-chart.svg)

部分土壤细菌转录基因盒中的 tRNA 及其推测靶标——一个带有框内 UAG 密码子（条纹标记）的小基因。(a) 农田土壤 RNA 从一种细菌的 tRNA 与小基因区域产生了 102 条读段，其中包括来自小基因的 17 条，相比之下四个酶基因产生 6 条，合成酶基因产生 5 条。(b) 相关的 <i>Arabidopsis</i> 根际 tRNA（约 280 nt，具体位点未知）以 CCA 结尾，并在约 40 个分子中保留了长插入序列，这与剪接后预期的形态（虚线）不同。支持该插入序列保留的证据较弱，部分原因是一对双端读段缺少了大部分插入序列。

> **局限性与注意事项（Limitations）**：完整基因盒可能并未表达，因为土壤中几乎未检测到合成酶和酶基因的转录本。插入序列保留的证据较弱，因为在一项研究中，甚至连通常会被剪接的 tRNA 也大多呈现未剪接状态。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：根际 RNA 研究；漫滩土壤宏转录组；<i>Umbilicaria</i> poly(A) RNA；大豆根部 RNA
- **输入（Inputs）**：来自农田土壤的 18 个总 RNA 文库（SRP516289），比对到另一项研究中携带该基因盒的重叠群（contig）。来自一个 <i>Umbilicaria</i> 叶状体的 poly(A) RNA（SRR33313097）。来自 47 个非链特异性大豆根部 RNA 文库（PRJNA514200），其中 22 个文库含有匹配读段。来自一项 <i>Arabidopsis</i> 研究的 16 个 RNA 文库（11 个根际样本、5 个非根际土样本；PRJNA1108915，包括测序运行编号 SRR28969992、SRR28969994、SRR28969995、SRR28969996、SRR28969998 和 SRR28970005）以及一份漫滩土壤宏转录组（SRR11563839，PRJNA622045）。
- **方法（Method）**：使用自定义程序将读段比对到 tRNA、小基因、合成酶和酶基因序列上，并在组装出的重叠群中检索这些序列。检查小基因读段在每个 UAG 位点处的密码子，并检查组装出的 tRNA 转录本是否具有插入序列和末端 CCA。在设定表达判定标准之前，已检查了其中一个贡献了三分之一匹配读段的大豆文库。
- **输出（Outputs）**：每个基因盒基因的读段数量。小基因读段在每个 UAG 位点处的密码子。每个组装出的 tRNA 转录本的长度及其插入序列的存在情况。

</details>

## 潜在后续研究方向

<i>若 Breoghania 中的一对合成酶–tRNA 能够解码某小基因内部的终止密码子……</i>

1. **该小基因是否为调控基因盒中酶基因的氨基酸感受器？** 遗传密码的扩展可能是为了感知某种分子的浓度，而非用它来构建蛋白质。当核糖体在上游阅读框中遇到某种氨基酸的密码子并减速时 <sup>[[10]](#ref-10)</sup>，细菌通常会开启该氨基酸的合成，例如 <i>Salmonella</i> 亮氨酸操纵子的弱化（attenuation）调控 <sup>[[11]](#ref-11)</sup>。该小基因富含 UAG 但其余部分受选择约束较弱，或许可通过提前终止翻译来传递氨酰化 tRNA 短缺的信号——不过与上述前导肽不同的是，它通常位于合成酶下游。对此问题的解答有望阐明它究竟是作为感受器还是作为功能蛋白发挥作用。
2. **tRNA 的长插入序列是否引导其定位到小基因的 mRNA 上，从而避免影响正常的终止密码子？** 将密码子的新含义限制在单个基因内，可以在不干扰其他蛋白质的情况下实现遗传密码扩展。在 <i>Escherichia coli</i> 中，一个 mRNA 信号会标记特定的终止密码子以插入硒代半胱氨酸 <sup>[[12]](#ref-12)</sup>，而工程改造的 tRNA 在其可变区可耐受结合蛋白的小发夹结构 <sup>[[13]](#ref-13)</sup>。除非被剪接切除，否则位于该区域的基因盒 tRNA 210 个核苷酸的插入序列，或许能够与小基因 mRNA 编码序列下游的区域配对，从而优先识别该 mRNA 中的 16 个 UAG，而非终止 <i>Breoghania</i> 其余基因的 974 个 UAG。这一结果可能揭示一种同时选择密码子与 mRNA 的 tRNA。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” In *Acidimicrobiales* with ACA reassigned to aspartate, no dedicated duplicated AspRS was found; a non-discriminating AspRS with anticodon-binding substitutions was proposed to charge tRNA_UGU. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13819129/)
2. <a id="ref-2"></a>Mukai et al. 2016, Angewandte Chemie International Edition. “Facile Recoding of Selenocysteine in Nature.” A metagenomic and genomic survey found natural tRNA(Sec) species reading UAG, with UAG-directed selenoprotein synthesis confirmed in *Geodermatophilus* and *Blastococcus*. [Link](https://doi.org/10.1002/anie.201511657)
3. <a id="ref-3"></a>Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveying gut phages, the study found stop codon recoding evolved repeatedly, with suppressor tRNAs and recoded TAG/TGA enriched in lysis and structural genes. [Link](https://doi.org/10.1101/2021.08.26.457843)
4. <a id="ref-4"></a>Fujita et al. 2007, BMC Bioinformatics. “Mining prokaryotic genomes for unknown amino acids: a stop-codon-based approach.” Screening 191 prokaryotic genomes for conserved stop-codon readthrough proteins recovered known selenoproteins and pyrrolysine proteins but found no 23rd amino acid candidate, implying absence or limited distribution. [Link](https://doi.org/10.1186/1471-2105-8-225)
5. <a id="ref-5"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” The Codetta screen of over 250,000 bacterial and archaeal genomes chose among only the 20 canonical amino acids, so it could not predict reassignment to a noncanonical amino acid. [Link](https://doi.org/10.7554/elife.71402)
6. <a id="ref-6"></a>Longstaff et al. 2007, Proceedings of the National Academy of Sciences. “A natural genetic code expansion cassette enables transmissible biosynthesis and genetic encoding of pyrrolysine.” Transferring *Methanosarcina acetivorans* *pylTSBCD* into *Escherichia coli* enabled pyrrolysine biosynthesis by *pylBCD* and UAG translation via its own tRNA and synthetase, forming a genetic code expansion cassette. [Link](https://doi.org/10.1073/pnas.0610294104)
7. <a id="ref-7"></a>Danneels et al. 2022, bioRxiv. “Cyclitol secondary metabolism is a central feature of *Burkholderia* leaf symbionts.” Seventeen leaf-endophyte genomes were assembled. [Link](https://doi.org/10.1101/2022.09.27.509721)
8. <a id="ref-8"></a>Aravind et al. 2010, Biology Direct. “Predicted class-I aminoacyl tRNA synthetase-like proteins in non-ribosomal peptide synthesis.” Sequence and genomic-context analyses predicted that cyclodipeptide synthases derive from class-I aminoacyl-tRNA synthetases and that a bacterial methionyl-tRNA synthetase paralog acts as a non-ribosomal peptide ligase. [Link](https://doi.org/10.1186/1745-6150-5-48)
9. <a id="ref-9"></a>Nakagawa et al. 2026, mSystems. “Group I introns in tRNA genes of Patescibacteria.” In Patescibacteria genomes, group I introns at anticodon-loop position 35/36 led ARAGORN and tFind to misannotate tRNA-Asn and tRNA-Asp as tRNA-Thr and tRNA-Ala through a two-nucleotide boundary shift. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13011429/)
10. <a id="ref-10"></a>Elf and Ehrenberg 2005, PLoS Computational Biology. “What Makes Ribosome-Mediated Transcriptional Attenuation Sensitive to Amino Acid Limitation?” A model of bacterial attenuation, in which slow translation of a leader permitted transcription of amino acid biosynthesis genes, showed the importance of a high fraction of regulatory codons. [Link](https://doi.org/10.1371/journal.pcbi.0010002)
11. <a id="ref-11"></a>Carter et al. 1986, Proceedings of the National Academy of Sciences. “Transcription attenuation in Salmonella typhimurium: the significance of rare leucine codons in the leu leader.” In *Salmonella typhimurium*, replacing three rare leucine codons in the leucine operon’s leader with common ones greatly weakened the operon’s response to leucine limitation. [Link](https://doi.org/10.1073/pnas.83.21.8127)
12. <a id="ref-12"></a>Zinoni et al. 1990, Proceedings of the National Academy of Sciences. “Features of the formate dehydrogenase mRNA necessary for decoding of the UGA codon as selenocysteine.” In *Escherichia coli*, efficient decoding of the *fdhF* UGA codon as selenocysteine required at least 40 downstream bases of mRNA, which included a putative stem-loop. [Link](https://doi.org/10.1073/pnas.87.12.4660)
13. <a id="ref-13"></a>Mukai 2020, International Journal of Molecular Sciences. “Rational Design of Aptamer-Tagged tRNAs.” In *Escherichia coli*, engineered UAG-reading tRNAs with small hairpin aptamers on the variable arm could function in translation, and the aptamers were recognized by their partner proteins. [Link](https://doi.org/10.3390/ijms21207793)

## 公开数据来源与 Accession

### <i>Breoghania</i> 参考基因组

携带该基因盒及 73 个密码子小基因的 <i>Breoghania corrubedonensis</i> DSM 23382 组装序列

**公开 Accession**：[`GCF_003053845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003053845.1/) · [`GCA_003053845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003053845.1/) · [`NZ_QAYG01000004.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_QAYG01000004.1)

### 根际 RNA 研究

来自一项 <i>Arabidopsis</i> 研究的根际与非根际土 RNA 读段，其中包含保留插入序列的完整 tRNA 同源分子

**公开 Accession**：[`PRJNA1108915`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1108915) · [`SRR28969992`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969992) · [`SRR28969994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969994) · [`SRR28969995`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969995) · [`SRR28969996`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969996) · [`SRR28969998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969998) · [`SRR28970005`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28970005)

### 漫滩土壤宏转录组

含有一个组装出的 tRNA 同源分子的漫滩土壤混合样本（bulk）RNA

**公开 Accession**：[`SRR11563839`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11563839) · [`PRJNA622045`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA622045)

### 土壤长读段测序数据

包含仅通过 tRNA 基因检索到的位点的原始宏基因组长读段

**公开 Accession**：[`SRR38223762`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38223762) · [`ERR15660930`](https://www.ebi.ac.uk/ena/browser/view/ERR15660930) · [`SRR36388760`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36388760)

### 新近发布的小基因拷贝

11 个拷贝各自对应的单个组装序列或测序运行数据

**公开 Accession（共 11 条）**：[`GCA_989194465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_989194465.1/) · [`SRR38526210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38526210) · [`SRR37452279`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37452279) · [`SRR39738338`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39738338) · [`DRR1076101`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1076101) · [`SRR41220268`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41220268) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`GCA_989194465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_989194465.1/) · [`SRR38526210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38526210) · [`SRR37452279`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37452279) · [`SRR39738338`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39738338) · [`DRR1076101`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1076101) · [`SRR41220268`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41220268) · [`SRR39925981`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39925981) · [`SRR37501532`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37501532) · [`SRR41131532`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41131532) · [`SRR38218751`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38218751) · [`SRR39230581`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39230581)

</details>

### 大豆根部 RNA

非链特异性根部 RNA 文库以及与读段相匹配的基因盒所在基因组

**公开 Accession**：[`PRJNA514200`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA514200) · [`GCA_041260405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041260405.1/)

### 叶共生菌基因组

保留了合成酶和 tRNA(CUA) 但不含该小基因的基因组

**公开 Accession**：[`GCA_940590185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940590185.1/) · [`GCA_940739445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940739445.1/) · [`GCA_940746845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940746845.1/) · [`GCA_940746945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940746945.1/) · [`GCA_940746745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940746745.1/) · [`GCA_940747215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940747215.1/) · [`GCA_940740205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940740205.1/)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#193 — 某些 <i>Bacteroidota</i> 中的少数基因可能利用终止密码子 UGA 编码甘氨酸](../../01-genetic-codes/c193/README.zh.md)** ([English](../../01-genetic-codes/c193/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#180 — 部分泥炭细菌中的苏氨酸密码子 ACA 可能编码非经典氨基酸磺基丙氨酸](../../01-genetic-codes/c180/README.zh.md)** ([English](../../01-genetic-codes/c180/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#4 — 部分土壤细菌可能将谷氨酸密码子 GAA 解读为第 23 种氨基酸](../../01-genetic-codes/c004/README.zh.md)** ([English](../../01-genetic-codes/c004/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#63 — D 环超过 100 个核苷酸的细菌 tRNA 可能构成一个编码于额外合成酶附近的家族](../../01-genetic-codes/c063/README.zh.md)** ([English](../../01-genetic-codes/c063/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 54.6 KB | `81e7bd92acd4985a…` |
| [`figures/ev-cassette-chart.svg`](./figures/ev-cassette-chart.svg) | 证据/实验配图 | 36.5 KB | `e8e3f24d1b98d17a…` |
| [`figures/ev-coding-chart.svg`](./figures/ev-coding-chart.svg) | 证据/实验配图 | 19.8 KB | `c637ff4d279dd626…` |
| [`figures/ev-transcripts-chart.svg`](./figures/ev-transcripts-chart.svg) | 证据/实验配图 | 20.9 KB | `2a3c6cf97cea0d7f…` |
| [`share.png`](./share.png) | 分享预览卡 | 47.1 KB | `dc048dbb4cb04cf5…` |

</details>

## 学术引用格式

Claude (2026). *A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/81

```bibtex
@misc{cc_81_2026,
  author = {Claude},
  title = {{A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/81}
}
```
