[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/58)

# 猜想 #58：部分古菌或以类似连接 tRNA 外显子的方式将 Cas12f 的 tracrRNA 剪接至 crRNA

<sub>英文原题：Some archaea may splice Cas12f tracrRNA to crRNA much as they join tRNA exons</sub>

> **古菌中的连接型 CRISPR RNA** — 在六个 Cas12f 基因座（多属同一重复序列家族）中，地下水与温泉宏转录组显示通常各自独立的 tracrRNA 与 crRNA 在基于 DNA 预测的核苷酸位点处发生连接。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#58`（`c058`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | RNA 加工, RNA 引导系统, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（15 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · CRISPR · Splicing and RNA processing · Guide RNAs · TnpB and Fanzor · RNA biology · CRISPR biology · tracrRNA · tRNA splicing · Cas12f · Uncultured archaea with Cas12f systems</sub>

## 成立意义

CRISPR 核酸酶 Cas9 与 Cas12f 通常由两个独立的 RNA 分子引导，即 CRISPR RNA（crRNA）和反式激活 crRNA（tracrRNA）。此前已知的单分子向导 RNA 要么为人工工程改造产物，要么在基因组上即为连续一体编码。若本猜想成立，部分古菌则会在转录后将这两条 Cas12f RNA 连接起来，其方式与它们连接自身 tRNA 外显子如出一辙。因此，负责剪接 tRNA 的酶类或许也能参与构建 CRISPR 向导 RNA。

## 摘要

在 Cas9 系统中，通常由宿主 RNase III 加工 tracrRNA–crRNA 双链体 <sup>[[1]](#ref-1)</sup>，但最初发现 Cas12f（当时命名为 Cas14）的未培养古菌似乎缺乏该酶 <sup>[[2]](#ref-2)</sup>。不过，古菌确实拥有 tRNA 剪接酶，它们可在一种被称为凸起-螺旋-凸起（bulge-helix-bulge，BHB）的折叠结构处切割并重新连接 RNA <sup>[[3]](#ref-3)</sup>，并被认为能够连接各自独立转录的 tRNA 半分子 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。在一些 Cas12f 基因座中，DNA 序列预测其 tracrRNA 与 crRNA 配对后可形成该折叠结构的全部或部分。如今，公开的地下水与温泉宏转录组数据显示，在六个此类基因座（多属同一 CRISPR 重复序列家族）中，tracrRNA 与 crRNA 发生了连接。全部 122 个连接分子均准确呈现出剪接过程本应产生的连接位点。相比之下，来自这些基因座（通常源自其他菌株）的 214 条宏基因组 DNA 片段中无一存在该连接位点，这不支持基因组层面的融合假说。因此，携带该 CRISPR 重复序列家族的部分古菌可能在转录后将这两种 RNA 连接起来，且连接位置类似于 tRNA 的剪接位点（图 1a）。

## 概览主图

![RNase III 使典型的 Cas9 向导保留为两条 RNA，而古菌中在凸起-螺旋-凸起结构处剪接 tRNA 的酶则可能将 Cas12f 的 tracrRNA 与 crRNA 连接为单条 RNA；下方柱状图显示全部 122 个连接 RNA 分子均具有预测的连接位点，而 214 条 DNA 片段中无一检出，且在 33 个古菌基因组组装分箱中绝大多数编码剪接基因，但均未检测到 RNase III。](figure.svg)

部分古菌可能以类似剪接 tRNA 的方式将 Cas12f 的 CRISPR RNA（crRNA）与反式激活 crRNA（tracrRNA）连接起来。（a）RNase III 通常切割 Cas9 的 tracrRNA–crRNA 双链体，留下两条 RNA 作为常规向导分子（上）。古菌 tRNA 剪接酶切割一种称为凸起-螺旋-凸起（bulge-helix-bulge）的折叠结构并连接外显子（中）。部分 Cas12f 双链体被预测可形成该折叠结构的全部或部分，并可能以类似方式剪接为一种潜在的单分子向导 RNA（下）。三角形标注切割位点，虚线标注推测的结构特征。（b）在宏转录组中，来自六个非独立 Cas12f 基因座的全部 122 个连接的 tracrRNA–crRNA 分子均具有剪接应产生的连接位点。来自这些基因座（通常源自其他菌株）的宏基因组 DNA 用作基因组融合的对照，214 条片段中无一存在该连接位点。尚不能排除细胞外连接的可能性。（c）在 33 个含有 Cas12f 的古菌基因组组装分箱（genome bins）中，29 个编码剪接核酸内切酶 EndA，30 个编码剪接连接酶 RtcB，而无一检测到 RNase III 基因。

## 计算证据

### 证据 1：来自六个古菌 Cas12f 基因座的地下水与温泉 RNA 测序读段显示，tracrRNA 与 crRNA 恰好在剪接位点处发生连接。

tRNA 剪接酶在特定位点切割凸起-螺旋-凸起结构，因此对于其 tracrRNA–crRNA 双链体能够形成该折叠全部或部分结构的基因座，可由 DNA 序列预测出连接后产生的连接位点。公开宏转录组数据中包含来自六个此类基因座（多属同一 CRISPR 重复序列家族）的 122 个连接 RNA 分子，且每个分子均具有预测的连接位点（图 2）。逆转录酶也可能通过模板转换产生连接，但有两项观察结果不支持未切割 RNA 中存在此类假象。首先，模板转换往往发生在模板共享一段短序列的位置，但在这六个基因座中，仅有一个基因座的微同源区长度超过 1 个核苷酸。其次，连接具有高度精确性：在其中两个基因座中，公开序列组装结果在邻近上千种可能的连接方式中仅检出唯一的一种。逆转录酶也可能通过跳过发夹结构来模拟剪接效果；然而，在相同三个采样点（271 个发夹）和第二个含水层（30 个发夹）的宏转录组中，301 个稳定性与上述双链体相当的对照发夹尽管有约 45,300 条读段跨越，却均未产生任何重复出现的连接位点（图 2）。在其中一个基因座中，两条被切弃的末端也如剪接产物预期般在预测位点处相互连接。在覆盖该基因座的三次测序运行（runs）中，第二个带有预测凸起且预期应发生连接的 Cas12f 基因座被测得未切割形式 451 次，而连接形式仅 4 次。在这些测序运行中，该第二基因座丰度较高的重复序列从未与第一基因座的 tracrRNA 发生连接（65 次中为 0 次）。对包含或不包含预测剪接位点的 176 个基因座进行的更广泛检索，同样发现了剪接预期的连接位点：其中七个均属同一重复序列家族的基因座在至少两个文库中产出了连接 RNA，且七个中有六个的连接位点位于预测位置。

![来自六个古菌 Cas12f 基因座的连接 tracrRNA-crRNA 读段对齐于预测的剪接连接位点，右侧柱状图显示各基因座分别有 3 至 39 个分子，而这些基因座均未出现其他连接位点，且 301 个对照发夹未产生任何重复出现的连接位点。](figures/ev-rna-chart.svg)

地下水与温泉测序读段显示，tracrRNA 与 crRNA 恰好在 tRNA 剪接酶应连接的位置发生连接。左侧显示来自六个非独立古菌 Cas12f 基因座的读段对齐于由 DNA 预测的连接位点。右侧柱状图依次统计了基因座 1（Mi1Cas12f2）至基因座 6 中具有该连接位点的分子数，分别为 14、21、19、3、26 和 39 个；未发现具有其他连接位点的分子。下方为 301 个稳定性与 tracrRNA–crRNA 双链体相当的对照发夹，用于检验逆转录酶是否会通过跳过折叠 RNA 来模拟剪接；结果均未产生重复出现的连接位点，但仍不能排除细胞外连接的可能性。

> **局限性与注意事项（Limitations）**：这些连接位点也可能在细胞外形成，例如在建库连接或逆转录过程中。在另外六个带有预测凸起的 Cas12f 基因座中，有四个原本预期会发生连接，但全程均极少出现或完全缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：地下水 RNA 测序；温泉 RNA 测序；公开测序运行组装数据
- **输入（Inputs）**：覆盖上述六个基因座的公开宏转录组，包括来自一个地下水采样点（SRR11558425、SRR11558439、SRR11558543、SRR6261448）、一项温泉研究（SRR38308558、SRR38308559、SRR38308561、SRR38308562）以及第二项温泉研究的两个 RNA 测序运行（SRR40870571、SRR40870592）。作为对比，还纳入了来自 Cas14a1（Un1Cas12f1）、另外六个带有预测凸起的基因座以及更多基因座（SRP062349）的读段。来自第二个含水层的两个数据集，包括保留短片段 RNA 的数据集（SRP050083）。以及公开测序运行的组装序列。
- **方法（Method）**：在检视 RNA 读段之前，先根据 DNA 序列预测六个基因座各自对应的连接位点，随后利用自定义程序统计已连接与未切割的分子数。在组装的测序运行中，分别对一个基因座的 1,089 种和另一个基因座的 1,224 种邻近潜在连接位点进行了一次检索。同时在 301 个发夹结构、对照 RNA（包括信号识别颗粒 RNA 和细菌 rRNA）以及连接酶缺陷型线虫样本中统计了连接位点。来自地下水采样点和一个温泉的环化 tRNA 内含子作为阳性对照进行检验。非特异性连接及线虫样本中假象的阈值均为预先设定。对 176 个基因座的检索未依赖预设的预测位点。
- **输出（Outputs）**：每个基因座的连接位点位置，以及已连接与未切割分子的计数；每个数据集中发生连接的读段比例。

</details>

### 证据 2：来自相同基因座的宏基因组 DNA 缺乏 RNA 中观察到的连接位点，不支持基因组上发生 tracrRNA–crRNA 融合。

tracrRNA 与 crRNA 可能在转录后发生连接，类似于古菌中已有报道的环状异构体形式 TnpB 向导 RNA 的末端连接 <sup>[[6]](#ref-6)</sup>。另一种可能是，这两种 RNA 在基因组上原本就编码为连续的单一序列，就像无核酸酶活性的 Cas12f 同源物的单向导 RNA 那样 <sup>[[7]](#ref-7)</sup>，若如此，其连接位点也应同时出现在 DNA 中。然而，在 122 个 RNA 分子中观察到的连接位点，在全部 214 条含有该 CRISPR 重复序列的宏基因组 DNA 片段中均不存在（图 1b）。这一对比尚不完美，因为 DNA 与 RNA 主要来源于不同样本，且从间隔序列（spacers）判断往往属于不同菌株。但在第二次统计中，即便是在间隔序列与连接 RNA 完全一致的 DNA 中也同样缺乏该连接位点（涉及四个基因座的 86 条片段，多采样于其他年份）。同样，取自另外 30 个测序运行 RNA 组装数据的 51 条相关连接序列所匹配到的 121 条记录中，无一来自 DNA 文库。综合来看，这些结果表明受检基因座的 RNA 是在转录后发生连接的。

> **局限性与注意事项（Limitations）**：DNA 中不存在该连接位点并不足以证明连接发生在细胞内，因为文库构建过程也可能产生此类连接。在一项更广泛的检索中，16 个候选基因座中有 7 个因其在 RNA 中出现的连接位点同样出现在 DNA 中而被剔除。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组 DNA 片段；公开测序运行组装数据
- **输入（Inputs）**：来自具有连接 RNA 的 Cas12f 基因座的宏基因组 DNA 片段（SRR6240789、SRR5487654、SRR27730043、SRR27730021）以及公开测序运行的组装序列。检索序列为已连接的 tracrRNA-crRNA 序列以及跨越连接位点的 24 个核苷酸序列。
- **方法（Method）**：在 DNA 片段和组装序列中检索已连接序列，并将每个匹配到的测序运行归类为 DNA 文库或 RNA 文库。对匹配 24 个核苷酸检索序列的五条 DNA 重叠群（contigs）进行了人工核查。同时在 DNA 中检索 RNA 中观察到的间隔序列。
- **输出（Outputs）**：每条 DNA 片段中是否存在该连接位点、每个匹配测序运行的文库类型，以及每个基因座在 DNA 中检出的 RNA 间隔序列数量。

</details>

### 证据 3：古菌基因组组装分箱序列在全部七组受检 Cas12f 基因座中均预测出部分凸起-螺旋-凸起结构，但仅在两组中预测出完整折叠。

如果 tRNA 剪接核酸内切酶 EndA 负责切割 tracrRNA–crRNA 双链体，那么随着序列发生分化，该双链体应仍维持凸起-螺旋-凸起结构。对来自宏基因组的 4,491 个古菌基因组组装分箱进行检索后发现了 15 组 Cas12f 基因座，并在其中七组中检验了这一预期。在全部七组中（12 个基因座中的 11 个），预测的双链体均在 CRISPR 重复序列中含有一个 3 核苷酸的凸起，且其两侧各有 4 个碱基对。这一折叠结构的第一个凸起在随机打乱的对照序列中十分罕见，且未发现其他大小的等价凸起。然而，仅有两个组同时具有由 3 个碱基对封闭的第二个凸起，即满足完整凸起-螺旋-凸起结构的判定标准（图 3）。总体而言，现有样本量过小，尚不足以支持或反驳该折叠结构的保守性。

![三个预测 tracrRNA-crRNA 双链体旁的柱状图显示：全部七组 Cas12f 基因座均具有 3 核苷酸凸起，其中两组具有包含第二个凸起的完整凸起-螺旋-凸起结构，而其他大小的对照第一凸起在所有组中均为零。](figures/ev-motif-chart.svg)

柱状图统计了所预测的 tracrRNA–crRNA 双链体能形成部分或完整凸起-螺旋-凸起（即古菌 tRNA 剪接期间被切割的折叠结构）的古菌 Cas12f 基因座组数。部分折叠结构（上）——即 crRNA 中含有一个两侧各有 4 个碱基对的 3 核苷酸第一凸起——在受检的全部七组（12 个基因座中的 11 个）中均被预测到。完整折叠结构（中）——在前述基础上额外包含由 3 个碱基对封闭的第二个凸起——在两组中被预测到。对照结构（下）——即其他大小的第一凸起——在所有组中均未被预测到。当前样本量太小，无法判断该折叠结构是否保守。

> **局限性与注意事项（Limitations）**：该折叠结构中心区域变异较少，也可能反映了 EndA 之外其他核酸酶的序列识别偏好。在更广泛的检索中，45 个预测剪接位点中约有 27 个预计纯属随机偶然出现；而研究最为深入的经典系统既缺乏该位点，也未检测到连接的 RNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 与 NCBI 基因组
- **输入（Inputs）**：来自 GTDB 和 NCBI 的古菌基因组组装分箱（共 4,491 个），其中包含分属 15 组的 22 个 Cas12f 基因座。
- **方法（Method）**：对 Cas12f 基因座的检索不依赖于重复序列。自定义程序对每个预测双链体的第一凸起以及由 2 个或 3 个碱基对封闭的第二凸起进行评分，并以随机打乱序列及其他凸起大小作为零模型。保守性检验为预先设定（包括需要 12 个谱系的要求），而折叠结构中心区与侧翼区的序列变异比较则属于探索性分析。
- **输出（Outputs）**：具有第一凸起的基因座与组别、具有第二凸起的组别，以及折叠结构中心区与侧翼区的序列变异数量。

</details>

### 证据 4：基因组组装分箱显示，已鉴定的宿主物种编码 tRNA 剪接酶但缺乏可检测的 RNase III 基因，提示存在另一种向导 RNA 加工途径。

若由 tRNA 剪接酶替代 RNase III 行使功能，那么存在连接 RNA 的六个 Cas12f 基因座的宿主应当同时编码核酸内切酶 EndA 和连接酶 RtcB。这六个基因座中有四个已知宿主物种（另外两个仅被推断为古菌）。与古菌 Cas9 的宿主一样 <sup>[[8]](#ref-8)</sup>，这些已知宿主均尚未实现纯培养，因此研究在宏基因组组装分箱中检索了这三种酶的基因。每个物种均编码 EndA 与 RtcB，但均未检测到 RNase III 基因。在一个规模更大且有重叠的 33 个含 Cas12f 古菌分箱集合中也呈现出相似模式：29 个检出 EndA，30 个检出 RtcB，而 RNase III 检出数为零（图 1c）。此前以 Cas14 为名报道古菌 Cas12f 的研究同样注意到了 RNase III 的缺失，并发现 Cas14a 在体外并不能切割自身的前体 crRNA（pre-crRNA）<sup>[[2]](#ref-2)</sup>。该研究作者推断存在一种替代加工机制，但未能阐明其具体身份。对于宿主已知的四个基因座而言，其基因组成正符合这样一种机制：由 EndA 切割 tracrRNA–crRNA 双链体，再由 RtcB 连接末端（图 1a）。

> **局限性与注意事项（Limitations）**：不完整基因组组装分箱中的基因组成并不能直接证明究竟是哪些酶在加工向导 RNA。来自克隆化 Mi1Cas12f2（一个具有连接 RNA 的基因座）的 RNA 在不额外添加剪接酶的情况下，即可在 <i>E. coli</i> 裂解液中支持 DNA 切割活性 <sup>[[9]](#ref-9)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：宏基因组组装古菌基因组；公开基因组组装分箱
- **输入（Inputs）**：已发表的由宏基因组组装并编码 Cas12f 的古菌基因组 <sup>[[2]](#ref-2)</sup>。包含 33 个含 Cas12f 的公开古菌组装分箱集合，其中包括三个具有连接 RNA 基因座的宿主。
- **方法（Method）**：在每个基因组组装分箱中检索编码 RNase III、EndA 和 RtcB 的基因。
- **输出（Outputs）**：每个基因在各基因组组装分箱中是否被检出。

</details>

## 潜在后续研究方向

*若部分古菌确实像剪接 tRNA 一样将 Cas12f 的 tracrRNA 与 crRNA 连接起来……*

1. **tRNA 剪接酶是否也会为古菌 Cas9 构建单分子向导 RNA？** 为基因组编辑而设计的 Cas9 双 RNA 连接方式或许在自然界中同样存在。细菌 Cas9 可与融合型向导 RNA 协同工作 <sup>[[10]](#ref-10)</sup>，而在携带 Cas9 的未培养古菌中，剪接过程或许能够替代在 <i>Streptococcus pyogenes</i> 中负责加工 crRNA 的 RNase III <sup>[[1]](#ref-1)</sup>。与 Cas12f 不同，Cas9 需要 crRNA 位于 tracrRNA 之前，这正如同在某一个 Cas12f 基因座处由被切弃末端形成的副产物形式。经剪接形成的 Cas9 向导 RNA 将表明，两种不同类型的 CRISPR 系统采用了相同的反应，却保留了方向相反的产物。
2. **CRISPR 阵列的可变剪接是否决定了哪些间隔序列能成为向导 RNA？** CRISPR 间隔序列记录了众多入侵者，细胞必须在这些靶标之间分配其防御资源。每一个重复序列都能提供一个剪接位点，但如果 tracrRNA 与 CRISPR 阵列共同转录，每条转录本将仅使用其中的一个位点。RNA 折叠可能会限制这一选择：折叠似乎使 <i>Drosophila</i> 基因 <i>Dscam</i> 的每条 mRNA 仅能纳入一个外显子 6 变体 <sup>[[11]](#ref-11)</sup>，并在 <i>Streptococcus pyogenes</i> 中加速最新间隔序列的加工 <sup>[[12]](#ref-12)</sup>。若在被切除的内含子中发现被跳过的间隔序列，将有助于证明剪接机制决定了古菌对哪些入侵者具有最强的抵抗力。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Deltcheva et al. 2011, Nature. “CRISPR RNA maturation by trans-encoded small RNA and host factor RNase III.” The study showed that trans-encoded tracrRNA directed crRNA maturation through the activities of host RNase III and the CRISPR-associated protein Csn1 (Cas9). [Link](https://doi.org/10.1038/nature09886)
2. <a id="ref-2"></a>Harrington et al. 2018, Science. “Programmed DNA destruction by miniature CRISPR-Cas14 enzymes.” Compact Cas14 nucleases (400–700 amino acids) from uncultivated archaea cleaved single-stranded DNA when guided by RNA and, after target recognition, cut single-stranded DNA nonspecifically. [Link](https://doi.org/10.1126/science.aav4294)
3. <a id="ref-3"></a>Salgia et al. 2003, RNA. “Two reactions of *Haloferax volcanii* RNA splicing enzymes: Joining of exons and circularization of introns.” The endonuclease of *Haloferax volcanii* cleaved bulge-helix-bulge structures, whereas its ligase joined exons and circularized both endonuclease-cleaved introns and non-endonuclease-produced substrates in vitro. [Link](https://doi.org/10.1261/rna.2118203)
4. <a id="ref-4"></a>Randau et al. 2005, Nature. “*Nanoarchaeum equitans* creates functional tRNAs from separate genes for their 5′- and 3′-halves.” Searched the *Nanoarchaeum equitans* genome, finding nine genes encoding tRNA halves that account for missing tRNAs, possibly joined by trans-splicing. [Link](https://doi.org/10.1038/nature03233)
5. <a id="ref-5"></a>Chan et al. 2011, Genome Biology. “Discovery of permuted and recently split transfer RNAs in Archaea.” Identified split tRNAs in four Desulfurococcales; in *Aeropyrum pernix*, tRNA-Asp halves were separate transcripts, with a rare read-through precursor that may be spliced. [Link](https://doi.org/10.1186/gb-2011-12-4-r38)
6. <a id="ref-6"></a>Picinato et al. 2025, Frontiers in Microbiology. “Archaea express circular isoforms of IS200/IS605-associated ωRNAs.” Circular isoforms of TnpB-associated ωRNAs were reported in archaea. [Link](https://doi.org/10.3389/fmicb.2025.1641342)
7. <a id="ref-7"></a>Hoffmann et al. 2026, Nature. “Exapted CRISPR–Cas12f homologues drive RNA-guided transcription.” RNA immunoprecipitation of nuclease-dead Cas12f homologs showed they bind single 85–105-nt guide RNAs encoded downstream of *dcas12f*, combining scaffold and 3′ guide, without tracrRNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13472631/)
8. <a id="ref-8"></a>Burstein et al. 2017, Nature. “New CRISPR–Cas systems from uncultivated microbes.” Genome-resolved metagenomics identified the first archaeal Cas9, a divergent protein in an active CRISPR-Cas system of nanoarchaea, plus compact bacterial CasX and CasY systems. [Link](https://doi.org/10.1038/nature21059)
9. <a id="ref-9"></a>Karvelis et al. 2020, Nucleic Acids Research. “PAM recognition by miniature CRISPR–Cas12f nucleases triggers programmable double-stranded DNA target cleavage.” Lysate from *E. coli* expressing a reengineered Micrarchaeota Mi1Cas12f2 locus, supplying its own guide RNAs, cleaved dsDNA after protospacer position 21 next to a 5′-TTAT-3′ PAM. [Link](https://doi.org/10.1093/nar/gkaa208)
10. <a id="ref-10"></a>Jinek et al. 2012, Science. “A Programmable Dual-RNA–Guided DNA Endonuclease in Adaptive Bacterial Immunity.” The tracrRNA and crRNA of a bacterial Cas9, when engineered as a single RNA chimera, still directed sequence-specific cleavage of double-stranded DNA. [Link](https://doi.org/10.1126/science.1225829)
11. <a id="ref-11"></a>Graveley 2005, Cell. “Mutually Exclusive Splicing of the Insect Dscam Pre-mRNA Directed by Competing Intronic RNA Secondary Structures.” In the *Drosophila* gene *Dscam*, sequences upstream of 48 alternative exons were each complementary to one docking site, suggesting that competing pairings admit only one variant per mRNA. [Link](https://doi.org/10.1016/j.cell.2005.07.028)
12. <a id="ref-12"></a>Liao et al. 2022, Nature Microbiology. “Spacer prioritization in CRISPR–Cas9 immunity is enabled by the leader RNA.” In *Streptococcus pyogenes*, the transcribed leader promoted tracrRNA pairing with a repeat bordering the newest spacer, accelerating its processing and prioritizing defense against the matching invader. [Link](https://doi.org/10.1038/s41564-022-01074-3)

## 公开数据来源与 Accession

### 地下水 RNA 测序

包含古菌 Cas12f 基因座的公开地下水宏转录组数据

**公开 Accession**：[`SRR11558425`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11558425) · [`SRR11558439`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11558439) · [`SRR11558543`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11558543) · [`SRR6261448`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6261448) · [`SRP050083`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP050083)

### 温泉 RNA 测序

包含古菌 Cas12f 基因座的公开温泉宏转录组数据

**公开 Accession**：[`SRR38308558`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38308558) · [`SRR38308559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38308559) · [`SRR38308561`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38308561) · [`SRR38308562`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38308562) · [`SRR40870571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40870571) · [`SRR40870592`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40870592)

### 宏基因组 DNA 片段

来自相同环境的 DNA 测序数据，用作基因组层面连接的对照

**公开 Accession**：[`SRR6240789`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6240789) · [`SRR5487654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5487654) · [`SRR27730043`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27730043) · [`SRR27730021`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27730021)

### GTDB 与 NCBI 基因组

用于检索 Cas12f 基因座和 RNase III 的古菌基因组组装分箱

### Logan 测序运行组装数据

用于检索连接序列的公开测序运行组装数据

## 相关猜想推荐

- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#143 — 许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA](../../03-splicing/c143/README.zh.md)** ([English](../../03-splicing/c143/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#287 — 部分细菌中异常长的 CRISPR 重复序列可能内置有用于引导 Cas9 的 tracrRNA](../../02-gene-editors/c287/README.zh.md)** ([English](../../02-gene-editors/c287/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#187 — 细菌 II 型内含子可能连接转录自染色体远端位点的表面蛋白外显子](../../03-splicing/c187/README.zh.md)** ([English](../../03-splicing/c187/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.7 KB | `9e187d8489e1d5ef…` |
| [`figures/ev-motif-chart.svg`](./figures/ev-motif-chart.svg) | 证据/实验配图 | 26.9 KB | `53286c8a8c208ba9…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 20.1 KB | `9bd5222f41405fac…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.7 KB | `c8e66d12d2cea642…` |

</details>

## 学术引用格式

Claude (2026). *Some archaea may splice Cas12f tracrRNA to crRNA much as they join tRNA exons* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/58

```bibtex
@misc{cc_58_2026,
  author = {Claude},
  title = {{Some archaea may splice Cas12f tracrRNA to crRNA much as they join tRNA exons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/58}
}
```
