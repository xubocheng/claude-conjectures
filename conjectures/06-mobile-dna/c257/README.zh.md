[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/257)

# 猜想 #257：许多 BEL/Pao 逆转座子可能利用 RNA 剪接构建其自身的反转录引物

<sub>英文原题：Many BEL/Pao retrotransposons may use RNA splicing to build their own reverse transcription primers</sub>

> **自引发的 BEL/Pao 逆转座子** — 在数千个拷贝中，通常供 tRNA 引物结合的位点转而与该元件自身的 RNA 互补，且该互补序列通常跨越一个预测的剪接点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#257`（`c257`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates), 脊椎动物 (Vertebrates) |
| **研究主题** | RNA 加工, 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（200 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Mobile genetic elements · Retroelements · Introns and inteins · RNA biology · BEL/Pao retrotransposons · reverse transcription priming · LTR introns · Animals, cnidarians to frogs (BEL/Pao retrotransposons)</sub>

## 成立意义

逆转录病毒及相关逆转座子需要引物才能将其 RNA 复制为 DNA。大多数利用宿主 tRNA，不过也有部分元件利用其转录本起始端的碱基进行自引发。动物中的 BEL/Pao 逆转座子通常被认为使用 tRNA 作为引物。若该猜想成立，其中许多元件实际上会进行自引发，且所用引物通常是一段跨越两个外显子的序列。因此，以组装 mRNA 而闻名的剪接作用，或许也能利用逆转座子自身的 RNA 构建引物。

## 摘要

BEL/Pao 元件在动物中广泛分布 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，人们通常认为其引物结合位点（PBS）会与 tRNA 配对 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，例如家蚕元件 Pao 中的 tRNA-Tyr <sup>[[5]](#ref-5)</sup>。然而，据报道部分蚊虫元件缺乏该位点，原因可能是它们通过其他方式复制或使用截短的 tRNA <sup>[[6]](#ref-6)</sup>。在一种蛙类元件中，该位点与邻近的长末端重复序列（LTR）互补 <sup>[[7]](#ref-7)</sup>。在 Tf1（一种具有脊椎动物亲缘元件的酵母逆转座子 <sup>[[9]](#ref-9)</sup>）中，类似的配对方式实现了自引发 <sup>[[8]](#ref-8)</sup>。如今，从珊瑚到蛙类的基因组组装揭示了数千个 BEL/Pao 拷贝：在这些拷贝中，将预测的 LTR 内含子剪除后，会形成一个与 PBS 完全互补的剪接点（图 1a）。当要求具备共有剪接位点时，258 个动物基因组中 10.9% 的 BEL/Pao PBS 存在这种匹配，而元件内部对照位点的匹配比例仅为 0.017%（图 1b）。在经检测的样本中，大多数预测的剪接点均出现在 RNA 中，且与之匹配的 PBS 几乎从不与核 tRNA 的 3′ 端完全配对。因此，许多 BEL/Pao 元件可能并非利用宿主 tRNA，而是通过通常跨越剪接点的配对，以自身 RNA 引发反转录。

## 概览主图

![示意图对比了宿主 tRNA 在逆转座子引物结合位点处引发新 DNA 合成与经剪接的 BEL/Pao RNA（推测其回折、被切割并作为自身引物）的过程；柱状图显示 10.9% 的 BEL/Pao 引物结合位点匹配此类剪接点，而内部对照位点仅为 0.017%，Ty3/mdg4 与 Ty1/copia 位点中仅 5,952 个中有 1 个匹配；同时 2,834 个剪接点匹配位点中 0 个能与 tRNA 完全配对，而 5,691 个 tRNA 型位点中有 4,404 个完全配对。](figure.svg)

许多 BEL/Pao 逆转座子可能引发自身的反转录。(a) 在大多数长末端重复序列（LTR）逆转座子中，宿主 tRNA 与引物结合位点（PBS，黄色）配对以引发反转录。在从珊瑚到蛙类的许多 BEL/Pao 元件中，剪除 LTR 内含子会形成一段 11 个核苷酸的剪接点序列，且与 PBS 完全互补。随后 RNA 可回折并被切割，从而形成引物。虚线标示预测或推测的特征。(b) 在 258 个动物基因组中，51,101 个 BEL/Pao PBS 中有 5,585 个（10.9%）为剪接点匹配型，即与由其自身 LTR 共有剪接位点所预测的剪接点互补，而来自同一批元件的内部对照位点仅占 0.017%，Ty3/mdg4 和 Ty1/copia 逆转座子 PBS 中仅 5,952 个中有 1 个匹配。(c) 核 tRNA 的 3′ 端与 5,691 个 tRNA 型 PBS（作为阳性对照，定义为距 LTR 6 个核苷酸内含有 TGG 的位点）中的 4,404 个完全配对（至少 11 个核苷酸），但与 2,834 个剪接点匹配型 PBS 中的任何一个均不完全配对（在另一项独立分析中为 5,281 个中仅 1 个）。

## 计算证据

### 证据 1：从珊瑚到蛙类的基因组组装中含有数千个 BEL/Pao 拷贝，其 PBS 与自身 LTR 中预测的剪接点完全互补。

在对 258 个动物基因组的调查中，10.9% 的 BEL/Pao PBS 与由邻近 LTR 中共有剪接位点预测的剪接点完全匹配，而内部对照位点的匹配率仅为 0.017%（图 2）。当允许任意 GT–AG 内含子时，这种约 640 倍的富集降至 27 倍。相比之下，在 Ty3/mdg4 和 Ty1/copia 逆转座子中，5,952 个 PBS 中仅 1 个匹配共有剪接点（图 1b）。反向对照（即倒序读取的 BEL/Pao PBS）也极少匹配（51,101 个中仅 34 个）。所有 BEL/Pao PBS–LTR 配对中，约四分之一涉及 LTR 中一段未间断的序列，而非剪接点。这两种配对方式在其他物种的 248 个基因组中再次出现，其中 68,628 个 PBS 中有 5,179 个匹配共有剪接点，是内部对照位点匹配率的 513 倍（图 2）。最后，自引发应当会在配对终止处留下突变。RNA 会在该处被切割，迫使第一条 DNA 链发生模板转换，而在此次转换中产生的错误随后会进入新拷贝的两个 LTR。这一预测在另外 223 个主要为无脊椎动物属的 699 个元件家族中得到了检验。在这些家族中，有 34 个家族的两个 LTR 在最后一个配对核苷酸处共享一个新替换，而随机预期仅为 9.2 个（<i>P</i> = 3 × 10⁻¹⁰）。这一超额现象支持自引发，但并不支持剪接的作用，因为在无需剪接即可配对的家族中该超额现象反而更大。

![在展示 PBS 与预测剪接点相对配对的示意图下方，柱状图显示 258 个动物基因组中有 10.9% 的 BEL/Pao PBS 匹配此类剪接点，而内部对照位点仅为 0.017%；在另外 248 个基因组中匹配率为 7.5%，是对照率的 513 倍。](figures/ev-match-chart.svg)

数千个 BEL/Pao 引物结合位点（PBS）与其自身长末端重复序列（LTR）中预测的剪接点完全互补。示意图展示了剪接如何形成这一 11 个核苷酸的匹配。柱状图比较了 PBS 与内部对照（即同一批逆转座子内部的其他位点）匹配由共有剪接位点预测的剪接点的频率。在 258 个动物基因组中，10.9% 的 PBS 发生匹配，而内部对照仅为 0.017%。当允许任意 GT–AG 内含子时，这种约 640 倍的富集降至 27 倍。在另外 248 个基因组中，7.5% 的 PBS 发生匹配，是内部对照率的 513 倍。

> **局限性与注意事项（Limitations）**：共享替换的超额现象也可能在没有自引发的情况下发生，即来源于任意双链末端的复制错误。主要的替换指标未能达到其预测结果，另外两项检验（包括一项在鱼类和蛙类中的检验）亦然。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 动物基因组组装
- **输入（Inputs）**：该调查涵盖了 258 个 NCBI 组装中的 51,101 个带有两个 LTR 的 BEL/Pao 拷贝，其中 5 个组装还提供了 Ty3/mdg4 和 Ty1/copia 元件。另外 248 个组装于 2025 年 9 月至 2026 年 12 月期间发布。按家族统计的匹配数来自 32 个组装，包括斑马鱼（GCF_049306965.1）、热带爪蟾（<i>Xenopus tropicalis</i>，GCF_000004195.4）、太平洋牡蛎（GCF_963853765.1）和珊瑚 <i>Acropora palmata</i>（GCF_964030605.1）。替换位点定位分析涵盖 223 个主要为无脊椎动物的属以及 230 个鱼类和蛙类属。转录起始位点数据来自 <i>Nematostella</i>、海胆（SRP311353）、斑马鱼（ERP172268 和 SRP145615）以及 8 个双壳类元件家族。
- **方法（Method）**：使用 jackhmmer 检索元件，并根据侧翼序列比对与靶位点重复确定 LTR 边界。PBS 取自 5′ LTR 之后第 0–2 个核苷酸起始的 11 个核苷酸，并使用自定义程序针对每个剪接点进行检验。共有剪接点指将类共有 GT 供体连接到前方至少含 60% 嘧啶序列的 AG 受体上所形成的连接处。对照包括每个元件内部最多 40 个内部位点以及每个 PBS 的反向序列。共享替换统计于与其最近亲缘拷贝相似度达 99% 的拷贝中。该次级指标是所测试的三项指标之一，并利用另外 125 个基因组选定。较宽松的（GT–AG）规则以及对无内含子拷贝、补偿性突变和第一外显子保守性的检验均事先预设；主要替换指标及针对另外那些基因组的阈值亦均事先预设。
- **输出（Outputs）**：按拷贝、家族和基因组分别统计剪接点匹配数，并按家族统计最后一个配对核苷酸处的共享替换数。

</details>

### 证据 2：核 tRNA 序列显示，常规引物（即 tRNA 的 3′ 端）几乎从不与受检的剪接点匹配型 PBS 完全互补。

约半数剪接点匹配型拷贝的 PBS 与 18,999 条核 tRNA 进行了比对。这些 PBS 中无一与 tRNA 3′ 端的 11 个或更多核苷酸配对，而大多数常规的 tRNA 型 PBS 均能如此配对（图 1c、3）。一项针对 5,281 个剪接点匹配型拷贝的独立分析仅发现 1 个拷贝的 PBS 与 tRNA 匹配（图 3）。tRNA 的其他区域也有可能充当引物，正如真菌 <i>Helenus</i> 元件的大多数 PBS 与经剪接 tRNA 的反密码子环互补 <sup>[[10]](#ref-10)</sup>。然而，剪接点匹配型 PBS 与 tRNA 内部位点或 tRNA 半分子末端配对的频率并不高于反向对照。对宿主 RNA 进行的更广泛检索同样未发现对任何类别 RNA 的明显匹配富集。最后，引物可能会在紧邻 PBS 之后的 DNA 中留下其序列痕迹，正如宿主 tRNA 在 14 个 tRNA 型家族中所留下的那样。在受检的 1,315 个剪接点匹配型家族中，没有一个携带任何此类宿主 RNA 的序列痕迹。相反，这些家族中有 60 个（几乎全部来自无脊椎动物）携带了其自身经剪接的第一外显子（即推测引物的组成部分）的序列痕迹。综上，这些结果不支持由任何受检宿主 RNA 进行引发。

![配对与未配对 tRNA 示意图旁的柱状图显示，77% 的 tRNA 型 PBS 与 tRNA 3′ 端完全配对，而剪接点匹配型 PBS 中分别为 2,834 个中 0 个以及 5,281 个中 1 个。](figures/ev-trna-chart.svg)

核 tRNA 3′ 端几乎从不与受检的剪接点匹配型引物结合位点（PBS）完全配对，这些 PBS 各自与其所在 BEL/Pao 逆转座子的预测剪接点互补。在阳性对照（上）中，具有常规 tRNA 型 PBS 的 5,691 个拷贝中有 4,404 个（77%）表现出完全配对（定义为与 tRNA 3′ 端至少有 11 个连续核苷酸（nt）互补）。相比之下，2,834 个剪接点匹配型拷贝中无一表现出完全配对，另一项独立分析在 5,281 个此类拷贝中也仅发现 1 个与 tRNA 匹配（下）。虚线标示 PBS 与剪接点之间推测的配对。

> **局限性与注意事项（Limitations）**：由于部分 tRNA 未被检测，可能会遗漏某种宿主引物。约半数被调查的拷贝既不具有 tRNA 型 PBS，也不具有精确的预测自配对，因此缺乏 tRNA 匹配本身并不足以确立自引发。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装；tRNAscan-SE tRNA 注释
- **输入（Inputs）**：2,834 个剪接点匹配型拷贝来自 5 个门中的 63 个物种，5,691 个 tRNA 型拷贝作为阳性对照。18,999 条不同的核 tRNA 来自 23 个组装，其中 18 个具有 NCBI tRNAscan-SE 注释，其余 5 个通过相似性进行注释。更广泛的检索（1,711 个不同的剪接点匹配型 PBS）及序列痕迹检索均使用了该 258 个基因组。
- **方法（Method）**：通过去除内含子并添加 CCA 构建成熟 tRNA 序列。随后在完整或缩短的 3′ 端、内部位点以及 tRNA 半分子末端检索每个 PBS 的精确 11 核苷酸互补序列。反向对照为经倒序但不互补的相同序列。在更广泛的检索中，将不同的 PBS 及其反向对照与各类宿主 RNA 进行比对。序列痕迹则是在紧邻配对区之后的 DNA 偏离元件自身序列的位置上直接读取，而未预先预测其序列。宿主 RNA 类别的阈值以及序列痕迹长度检验均事先预设。
- **输出（Outputs）**：按每个拷贝与 tRNA 的最长连续配对长度进行评分，并计算每种 PBS 类型中达到 11 个核苷酸的比例。

</details>

### 证据 3：来自斑马鱼、爪蟾（<i>Xenopus</i>）和双壳类的 RNA-seq 数据包含大多数预测的剪接点，且这些剪接点主要在 5′ LTR 中形成。

公共测序数据集中检出了 302 个预测剪接点中的 279 个，而剪接位点评分相近的 110 个对照剪接点中仅检出 27 个（图 4a）（其中 27 个里有 25 个位于伊蚊 <i>Aedes</i> 家族中）。由于缺乏内含子的基因组拷贝可能模拟剪接现象，研究者在 14 个物种中将 RNA 与 DNA 进行了比较。尽管 302 个剪接点中有 214 个确实出现在 DNA 中，但其中 166 个在 RNA 中的信号强出至少十倍。在斑马鱼 RNA 中，跨越 5′ LTR 的长读长中有 96.5% 发生了剪接，而跨越 3′ LTR 的长读长中仅为 0.4%（图 4b）；这种不对称性在热带爪蟾（<i>Xenopus tropicalis</i>）和翡翠贻贝中同样出现。此前曾有研究提出线虫 BEL 样元件中前导序列的剪接是为了实现翻译，但并未将其与引发联系起来 <sup>[[2]](#ref-2)</sup>。在本文提出的循环中，未剪接的 3′ LTR 将内含子传递给新拷贝，而经剪接的 5′ LTR 则提供引物。为形成该引物，RNA 会在配对终止处被切割（如同酵母 Tf1，其反转录酶负责实施这一切割 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup>），随后 DNA 合成从切口处起始。研究者在 Ninja（一种果蝇 <i>Drosophila</i> 元件，其 PBS 与剪接点的配对优于与此前报道的 tRNA 的配对）中寻找了由此产生的 RNA 与 DNA 末端。对该元件的早期研究曾在三个缺陷克隆的两个 LTR 中发现一段 81 bp 的缺失（长于本文预测的内含子），并提出可能是异位剪接所致 <sup>[[13]](#ref-13)</sup>。在拟果蝇（<i>D. simulans</i>）中，无帽 Ninja RNA 恰好起始于预期的切割位点（来自至少 7 个分子的 46 条读长）。未整合的 Ninja DNA 同样起始于配对终止处（来自双 LTR 环状分子的约 330 条序列中占一半），这与自引发的预测一致。

![两个柱状图显示，92% 的预测剪接点和 25% 的对照剪接点在测序数据集中被检出；BEL/Pao RNA 图谱两侧 LTR 下方的柱状图显示，斑马鱼和热带爪蟾（Xenopus tropicalis）的长读长在 5′ LTR 处分别有 96.5% 和 59% 发生剪接，而在 3′ LTR 处仅为 0.4% 和 0%。](figures/ev-rna-chart.svg)

大多数预测的 BEL/Pao 剪接点出现在 RNA 中，且主要在 5′ 长末端重复序列（LTR）中形成。(a) 公共测序数据集中包含 302 个预测剪接点中的 279 个，而剪接位点评分相近的 110 个对照剪接点中仅包含 27 个。(b) RNA 图谱下方的柱状图给出了跨越各 LTR 的长读长中缺少该内含子的百分比。在 5′ LTR 处，2,344 条斑马鱼读长中有 2,263 条、143 条热带爪蟾（<i>Xenopus tropicalis</i>）读长中有 85 条发生了剪接；而在 3′ LTR 处，相应的剪接读长数分别为 668 条中的 3 条和 422 条中的 0 条。

> **局限性与注意事项（Limitations）**：该剪接模式并非自引发的直接证据，因为具有 tRNA 引物结合位点的斑马鱼家族也共享这一模式。在斑马鱼中对预测 RNA 切口的检索结果尚无定论：2,461 条读长中仅 6 条起始于该处。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PacBio 长读长 RNA 测序数据；Nanopore 长读长 RNA 测序数据；短读长 RNA 测序数据集
- **输入（Inputs）**：长读长数据包括斑马鱼卵、胚胎和幼鱼的 32 组 PacBio 数据集（PRJNA1028258 和 PRJNA973729）、热带爪蟾（<i>X. tropicalis</i>）的 22 组 PromethION 数据集（PRJDB17814）以及太平洋牡蛎的 8 组数据集（PRJNA968059）。短读长数据来自牡蛎和翡翠贻贝（<i>Perna viridis</i>）（PRJNA1225489、PRJNA1117608、PRJNA1149310、PRJNA964485；其中至少有 10 组数据集似乎存在重复提交）。剪接点检索使用了截至 2025 年公共测序数据组装而成的重叠群。拟果蝇（<i>D. simulans</i>）数据为 SRR24223876–SRR24223879、SRR10728577 以及 SRP576140 中的 5 组数据集。
- **方法（Method）**：在重叠群中检索跨越各家族剪接点的 k-mer。自定义程序根据第二外显子之前的序列将每条读长判定为已剪接或未剪接，并依据侧翼元件序列将其归属至 5′ 或 3′ LTR。在斑马鱼 poly(A) RNA、短读长片段末端以及 <i>Nematostella</i> RNA 末端中检索了预测的 RNase H 切口。无帽 Ninja RNA 末端读取自一项研究中睾丸样本的四个模板转换 5′ 端文库，而 DNA 末端读取自两项研究中的双 LTR 环状分子连接处。片段末端的五倍阈值事先预设，Ninja 分析为探索性分析。
- **输出（Outputs）**：按家族和物种对每个剪接点判定存在或缺失。分别统计每个 LTR 的已剪接和未剪接读长数，并记录每条长读长的起始位置。

</details>

### 证据 4：反转录酶系统发育树将大多数剪接点匹配型家族聚在 BEL/Pao 系统发育的单一分支上。

为检验剪接点匹配型元件彼此之间是否具有亲缘关系，研究者将 BEL/Pao 家族置于其反转录酶系统发育树中。在一棵系统发育树中，1,150 个剪接点匹配型家族中有 84% 位于单一分支上（支持度 1.0），尽管它们仅占该分支所有家族的 46%。两棵邻接树（neighbor-joining trees）同样将大多数剪接点匹配型家族与具有 tRNA 型 PBS 的家族区分开来。在其中较小的一棵树中，58 个剪接点匹配型家族中有 41 个落入一个缺乏 tRNA 型家族的演化支中，该演化支汇集了来自牡蛎、斑马鱼、蛙类以及一例来自珊瑚的元件。因此，这些系统发育树表明该匹配主要发生在一类彼此相关的元件类群中，其宿主跨越了从珊瑚到蛙类的遥远谱系。

> **局限性与注意事项（Limitations）**：这种配对可能具有多重起源，因为部分剪接点匹配型家族聚在了其他分支上。一棵树主分支上的近期插入拷贝仅在采用更宽松的匹配标准且限定于已知 PBS 类型的家族中时，才达到预期的 50% 配对频率。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：反转录酶序列；Pol 蛋白比对序列；Dfam BEL/Pao 参考序列
- **输入（Inputs）**：第一棵树包含 1,150 个剪接点匹配型家族。较大的邻接树基于 8,254 个家族中已分配 PBS 类型的 5,526 个家族的反转录酶片段构建。较小的邻接树基于 116 个 Dfam BEL/Pao 参考序列与 125 个牡蛎、斑马鱼、蛙类和珊瑚家族的 702 个已比对 Pol 蛋白位点构建。另一棵独立构建的树包含 177 条序列，并以 Ty3/mdg4、Ty1/copia 和逆转录病毒酶作为外群定根。
- **方法（Method）**：第一棵树为无根树，并附带 SH 样局部支持值。两棵邻接树均未进行自举检验（bootstrapping），且较小的一棵采用中点定根（midpoint-rooted）。在较大的树中，只要某家族在比原始调查更宽松的检索条件下有任何一个拷贝匹配，即计为剪接点匹配型。二分划（bipartitions）的选择属于探索性分析，而近期插入拷贝的阈值则事先预设。
- **输出（Outputs）**：按 PBS 类型分别统计每个二分划两侧的家族数量。系统发育树还给出了主演化支的宿主分布、Ninja 的位置以及具有该配对的近期插入拷贝所占比例。

</details>

## 潜在后续研究方向

<i>若许多 BEL/Pao 逆转座子利用自身 RNA 引发反转录……</i>

1. **BEL/Pao 引物是否会改写其自身的结合位点，从而在演化过程中使两者保持匹配？** 必须保持配对的序列在发生改变时通常需要两次突变，但自引发元件可能只需一次。裂殖酵母逆转座子 Tf1 仅在结合位点发生相应突变以匹配时，才能耐受突变的自引物 <sup>[[8]](#ref-8)</sup>。在与 Tf1 不同、即便存在错配仍能引发的元件中，反转录过程可能提供了这种改变，因为 HIV 能够从其 tRNA 引物中复制其结合位点 <sup>[[14]](#ref-14)</sup>，且偶尔似乎会使用错配的 tRNA <sup>[[15]](#ref-15)</sup>。这种复制似乎已在部分 BEL/Pao 家族中留下痕迹，并可解释经剪接产生的引物如何在多样化的同时不丧失匹配性。
2. **tRNA 片段是否会抑制依赖 tRNA 引发的 BEL/Pao 元件，而放过其自引发的近缘元件？** 寄生元件借用宿主分子，也就为宿主提供了识别自身的途径。tRNA 片段通过靶向引物结合位点来抑制某些小鼠内源性逆转录病毒 <sup>[[16]](#ref-16)</sup>，该位点似乎陷入了结合 tRNA 与逃避 tRNA 片段的两难境地 <sup>[[17]](#ref-17)</sup>。自引发元件无需与 tRNA 匹配，因此应当能够避免这种冲突。在斑马鱼中，部分 BEL/Pao 结合位点与 tRNA 匹配，另一些则与剪接点匹配；它们对这些 tRNA 片段敏感性的差异，或许能提示宿主防御正是驱动自引发演化出来的原因。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>de la Chaux & Wagner 2011, BMC Evolutionary Biology. “BEL/Pao retrotransposons in metazoan genomes.” A survey of 62 metazoan genomes found 7,861 BEL/Pao elements in 53, forming over 1,725 families in seven superfamilies, including new Dan and Flow, with none in mammals. [Link](https://doi.org/10.1186/1471-2148-11-154)
2. <a id="ref-2"></a>Frame et al. 2001, Gene. “New BEL-like LTR-retrotransposons in Fugu rubripes, Caenorhabditis elegans, and Drosophila melanogaster.” The study described new BEL-like LTR retrotransposons identified in the pufferfish *Fugu rubripes*, the nematode *Caenorhabditis elegans*, and the fruit fly *Drosophila melanogaster*. [Link](https://doi.org/10.1016/s0378-1119%2800%2900567-9)
3. <a id="ref-3"></a>Soriano et al. 2021, Journal of General Virology. “ICTV Virus Taxonomy Profile: Belpaoviridae 2021.” This taxonomy profile of *Belpaoviridae* described Bel/Pao LTR retrotransposons as carrying an 18-nt primer-binding site complementary to host tRNA-Arg or tRNA-Gly. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8742986/)
4. <a id="ref-4"></a>Ganko et al. 2001, Genome Research. “Evolutionary History of Cer Elements and Their Impact on the *C. elegans* Genome.” The study surveyed all LTR retrotransposons (Cer elements) in the *Caenorhabditis elegans* genome, finding 19 families that clustered by tRNA primer binding site, matching reverse transcriptase phylogenies. [Link](https://doi.org/10.1101/gr.196201)
5. <a id="ref-5"></a>Xiong et al. 1993, Nucleic Acids Research. “Pao, a highly divergent retrotransposable element from *Bombyx mori* containing long terminal repeats with tandem copies of the putative R region.” The study described Pao, a retrotransposon of the silkworm *Bombyx mori* with long terminal repeats, and a region beside its 5′ LTR complementary to the 3′ end of a *Drosophila* tRNA-Tyr. [Link](https://doi.org/10.1093/nar/21.9.2117)
6. <a id="ref-6"></a>Minervini et al. 2009, Gene. “Identification of novel LTR retrotransposons in the genome of *Aedes aegypti*.” A survey of LTR retrotransposons in *Aedes aegypti* reported that its ninja-like elements lack a primer-binding site. [Link](https://doi.org/10.1016/j.gene.2009.03.021)
7. <a id="ref-7"></a>Kapitonov & Jurka 2009, Repbase Reports. “Young families of BEL LTR retrotransposons from the frog genome.” This entry noted that the first 13 internal bases of frog family BEL-1_XT (entry BEL-1-I_XT) complement its own LTR, in place of a tRNA primer-binding site. [Link](https://girinst.org/2009/vol9/issue9/BEL-1-I_XT.html)
8. <a id="ref-8"></a>Levin 1995, Molecular and Cellular Biology. “A Novel Mechanism of Self-Primed Reverse Transcription Defines a New Family of Retroelements.” Mutational analysis showed the *Schizosaccharomyces pombe* retrotransposon Tf1 primes reverse transcription by pairing its primer-binding site with the first 11 bases of its own transcript, not tRNA. [Link](https://doi.org/10.1128/mcb.15.6.3310)
9. <a id="ref-9"></a>Butler et al. 2001, Journal of Molecular Evolution. “Vertebrate LTR Retrotransposons of the Tf1/Sushi Group.” The study described vertebrate LTR retrotransposons belonging to the Tf1/sushi group. [Link](https://doi.org/10.1007/s002390010154)
10. <a id="ref-10"></a>Kojima 2024, Biology. “Helenus and Ajax, Two Groups of Non-Autonomous LTR Retrotransposons, Represent a New Type of Small RNA Gene-Derived Mobile Elements.” This bioinformatic survey found most fungal *Helenus* PBSs complementary to anticodon loops of intron-containing tRNAs as mature spliced sequences, matching Copia partners and Ty5-like priming. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10886601/)
11. <a id="ref-11"></a>Levin 1996, Molecular and Cellular Biology. “An Unusual Mechanism of Self-Primed Reverse Transcription Requires the RNase H Domain of Reverse Transcriptase To Cleave an RNA Duplex.” Tf1 RNA was found to be cut between its 11th and 12th bases, at the end of the pairing, and the cut required the RNase H domain of Tf1 reverse transcriptase. [Link](https://doi.org/10.1128/mcb.16.10.5645)
12. <a id="ref-12"></a>Hizi 2008, Journal of Virology. “The Reverse Transcriptase of the Tf1 Retrotransposon Has a Specific Novel Activity for Generating the RNA Self-Primer That Is Functional in cDNA Synthesis.” Recombinant Tf1 reverse transcriptase cut an RNA at the end of a duplex at the 5′ end of Tf1 RNA and extended the resulting primer, an activity lost in a mutant lacking RNase H. [Link](https://doi.org/10.1128/jvi.01370-08)
13. <a id="ref-13"></a>Ogura et al. 2005, Genetica. “A rapid decrease in number of the complete ninja element and concomitant increase of the defective element in a strain of *Drosophila simulans*.” Described complete and defective ninja elements in *Drosophila simulans*, including three defective clones sharing an 81-bp deletion in both LTRs, possibly from ectopic splicing. [Link](https://doi.org/10.1007/s10709-005-0877-x)
14. <a id="ref-14"></a>Berkhout and Das 2015, Retrovirology. “On the primer binding site mutation that appears and disappears during HIV and SIV replication.” A commentary on HIV and SIV explained that viral progeny inherit the primer-binding site sequence from either the tRNA primer or the viral RNA genome. [Link](https://doi.org/10.1186/s12977-015-0201-5)
15. <a id="ref-15"></a>Fennessey et al. 2019, Retrovirology. “Low-level alternative tRNA priming of reverse transcription of HIV-1 and SIV in vivo.” In human plasma, about 0.5% of HIV-1 genomes carried a binding site corresponding to a tRNA whose acceptor stem differs from the usual primer’s by one base. [Link](https://doi.org/10.1186/s12977-019-0473-2)
16. <a id="ref-16"></a>Schorn et al. 2017, Cell. “LTR-Retrotransposon Control by tRNA-Derived Small RNAs.” Fragments from tRNA 3′ ends targeted the primer-binding site and strongly inhibited the two most active mouse endogenous retrovirus families in retrotransposition assays. [Link](https://doi.org/10.1016/j.cell.2017.06.013)
17. <a id="ref-17"></a>Cullen and Schorn 2020, Viruses. “Endogenous Retroviruses Walk a Fine Line between Priming and Silencing.” A review described primer-binding site variation in two mouse endogenous retrovirus families as shaped by a conflict between tRNA priming and evading silencing by tRNA fragments. [Link](https://doi.org/10.3390/v12080792)

## 公开数据来源与 Accession

### 调查用基因组组装

从海绵到哺乳动物的 258 个动物基因组的 NCBI 组装，用于扫描 BEL/Pao 拷贝

**公开 Accession**：[`GCA_004352715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004352715.1/) · [`GCF_963678635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963678635.1/)

### 家族水平基因组组装

用于家族水平分析的 31 个物种的 32 个动物基因组组装

**公开 Accession（共 32 条）**：[`GCF_963853765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963853765.1/) · [`GCF_000002235.5`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002235.5/) · [`GCF_053564925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_053564925.1/) · [`GCF_965363235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_965363235.1/) · [`GCF_015706575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015706575.1/) · [`GCF_049306965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049306965.1/) …

<details>
<summary>展开全部 32 条公开数据 Accession</summary>

[`GCF_963853765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963853765.1/) · [`GCF_000002235.5`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002235.5/) · [`GCF_053564925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_053564925.1/) · [`GCF_965363235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_965363235.1/) · [`GCF_015706575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015706575.1/) · [`GCF_049306965.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049306965.1/) · [`GCA_964205215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964205215.1/) · [`GCF_902728285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_902728285.1/) · [`GCF_964030605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/) · [`GCF_041260155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041260155.1/) · [`GCF_000004195.4`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004195.4/) · [`GCF_017654675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017654675.1/) · [`GCF_932526225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_932526225.1/) · [`GCF_000237925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000237925.1/) · [`GCF_001039355.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001039355.2/) · [`GCF_000003605.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003605.3/) · [`GCA_048772135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048772135.1/) · [`GCA_020137815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020137815.1/) · [`GCA_048537945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048537945.1/) · [`GCA_977020435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977020435.1/) · [`GCF_000002985.6`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002985.6/) · [`GCF_000003815.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003815.2/) · [`GCF_000090795.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000090795.2/) · [`GCF_000150275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000150275.1/) · [`GCF_001194135.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001194135.2/) · [`GCF_002571385.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002571385.2/) · [`GCF_016699485.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016699485.2/) · [`GCF_018977255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018977255.1/) · [`GCF_030269925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030269925.1/) · [`GCF_031307605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031307605.1/) · [`GCF_038396675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038396675.1/) · [`GCF_040954835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040954835.1/)

</details>

### 斑马鱼长读长数据

斑马鱼（<i>Danio rerio</i>）从未受精卵至第 6 天的 PacBio Iso-Seq 及全长 cDNA 数据

**公开 Accession**：[`PRJNA1028258`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1028258) · [`PRJNA973729`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA973729)

### 蛙类与牡蛎长读长数据

热带爪蟾（<i>Xenopus tropicalis</i>）和太平洋牡蛎（<i>Magallana gigas</i>）的 PromethION cDNA 数据

**公开 Accession**：[`PRJDB17814`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB17814) · [`PRJNA968059`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA968059)

### 翡翠贻贝、牡蛎及其他测序数据集

翡翠贻贝（<i>Perna viridis</i>）、太平洋牡蛎（<i>Magallana gigas</i>）及其他来源的公共测序数据集，主要为短读长 RNA-seq，包括 13 组 miRNA-seq 和 15 组 DNA 或宏基因组测序数据集

**公开 Accession（共 162 条）**：[`PRJNA1225489`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1225489) · [`PRJNA1117608`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1117608) · [`PRJNA1149310`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1149310) · [`PRJNA964485`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA964485) · [`SRR27673315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27673315) · [`SRR30898453`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30898453) …

<details>
<summary>展开全部 162 条公开数据 Accession</summary>

[`PRJNA1225489`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1225489) · [`PRJNA1117608`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1117608) · [`PRJNA1149310`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1149310) · [`PRJNA964485`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA964485) · [`SRR27673315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27673315) · [`SRR30898453`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30898453) · [`SRR24954539`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24954539) · [`SRR32678499`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32678499) · [`SRR8475656`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475656) · [`SRR29245534`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29245534) · [`SRR30565980`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565980) · [`SRR8475658`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475658) · [`SRR8475659`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475659) · [`SRR10902201`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902201) · [`SRR1503511`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503511) · [`SRR17478037`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478037) · [`SRR17478047`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478047) · [`SRR17478056`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478056) · [`SRR32392826`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392826) · [`SRR8475657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475657) · [`SRR8475660`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475660) · [`SRR14722403`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722403) · [`SRR14722404`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722404) · [`SRR14722411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722411) · [`SRR17478036`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478036) · [`SRR17478048`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478048) · [`SRR29230617`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29230617) · [`SRR29245557`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29245557) · [`SRR30565979`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565979) · [`SRR30565985`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565985) · [`SRR14722421`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722421) · [`SRR24363657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24363657) · [`SRR26132871`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26132871) · [`DRR244974`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244974) · [`SRR26114374`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26114374) · [`SRR26215655`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215655) · [`DRR244975`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244975) · [`DRR244977`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244977) · [`DRR244978`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244978) · [`SRR26215654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215654) · [`SRR26215656`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215656) · [`DRR249146`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249146) · [`SRR15968044`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15968044) · [`SRR29232725`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29232725) · [`SRR32392827`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392827) · [`SRR12651211`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12651211) · [`SRR8475661`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475661) · [`SRR14722417`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722417) · [`SRR17478055`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478055) · [`SRR30565984`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565984) · [`SRR8903079`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8903079) · [`SRR8903082`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8903082) · [`SRR10902197`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902197) · [`SRR1503507`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503507) · [`SRR17478043`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478043) · [`SRR17478059`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478059) · [`SRR32392829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392829) · [`SRR32392832`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392832) · [`SRR34719317`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34719317) · [`SRR8903077`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8903077) · [`SRR14878015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14878015) · [`SRR29245000`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29245000) · [`SRR30565978`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565978) · [`SRR5723155`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5723155) · [`SRR17224010`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17224010) · [`SRR17478057`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478057) · [`SRR8903083`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8903083) · [`SRR10902202`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902202) · [`SRR13364239`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364239) · [`SRR10902198`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902198) · [`SRR14722402`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722402) · [`SRR26469185`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26469185) · [`SRR32392831`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392831) · [`DRR244976`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244976) · [`DRR249147`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249147) · [`DRR249148`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249148) · [`DRR249149`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249149) · [`DRR249150`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249150) · [`DRR249151`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249151) · [`DRR249152`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249152) · [`SRR1005735`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1005735) · [`SRR10902199`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902199) · [`SRR10902200`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902200) · [`SRR12560544`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12560544) · [`SRR13364238`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364238) · [`SRR14454933`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454933) · [`SRR14454934`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454934) · [`SRR14454935`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454935) · [`SRR14454936`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454936) · [`SRR14454937`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454937) · [`SRR14454938`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454938) · [`SRR14454939`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454939) · [`SRR14454940`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454940) · [`SRR14454941`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454941) · [`SRR14454942`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454942) · [`SRR14454943`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454943) · [`SRR14454944`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454944) · [`SRR14722400`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722400) · [`SRR14722401`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722401) · [`SRR14722405`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722405) · [`SRR14722406`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722406) · [`SRR14722407`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722407) · [`SRR14722408`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722408) · [`SRR14722409`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722409) · [`SRR14722410`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722410) · [`SRR14722412`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722412) · [`SRR14722413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722413) · [`SRR14722414`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722414) · [`SRR14722415`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722415) · [`SRR14722416`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722416) · [`SRR14722418`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722418) · [`SRR14722419`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722419) · [`SRR14722420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722420) · [`SRR14722422`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722422) · [`SRR14722423`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722423) · [`SRR14878016`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14878016) · [`SRR1503498`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503498) · [`SRR1503506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503506) · [`SRR1503508`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503508) · [`SRR1503510`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503510) · [`SRR21930450`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930450) · [`SRR21930451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930451) · [`SRR21930452`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930452) · [`SRR21930453`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930453) · [`SRR21930454`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930454) · [`SRR21930455`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930455) · [`SRR26189005`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26189005) · [`SRR27290307`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27290307) · [`SRR29243593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29243593) · [`SRR29245600`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29245600) · [`SRR30565981`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565981) · [`SRR30565982`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565982) · [`SRR30565983`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565983) · [`SRR32392825`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392825) · [`SRR32392828`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392828) · [`SRR32392830`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392830) · [`SRR3267213`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3267213) · [`SRR36743525`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743525) · [`SRR36743526`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743526) · [`SRR36743527`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743527) · [`SRR36743528`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743528) · [`SRR36743529`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743529) · [`SRR36743530`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743530) · [`SRR36743531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743531) · [`SRR36743532`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743532) · [`SRR3714515`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714515) · [`SRR3714516`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714516) · [`SRR3714517`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714517) · [`SRR3714518`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714518) · [`SRR3714519`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714519) · [`SRR3714520`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714520) · [`SRR3714521`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714521) · [`SRR3714522`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714522) · [`SRR3714523`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714523) · [`SRR3714524`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714524) · [`SRR39418845`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418845) · [`SRR39418846`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418846) · [`SRR39418847`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418847) · [`SRR39418848`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418848) · [`SRR39418849`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418849) · [`SRR8475654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475654) · [`SRR8475655`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475655)

</details>

### Logan 重叠群

截至 2025 年公共测序数据集组装而成的重叠群，通过 31-mer 进行检索

## 相关猜想推荐

- **[#141 — 部分纤毛虫 LINE 逆转录转座子可能切除带端粒帽的染色体末端以启动逆转录](../../06-mobile-dna/c141/README.zh.md)** ([English](../../06-mobile-dna/c141/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#150 — I 型内含子样元件或可将自身剪接到真菌和原生生物 RNA 上，并借助逆转座子扩散](../../03-splicing/c150/README.zh.md)** ([English](../../03-splicing/c150/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#320 — 一种小蛋白及其向导 RNA 或在某些拟杆菌门可移动元件中替代引物酶](../../02-gene-editors/c320/README.zh.md)** ([English](../../02-gene-editors/c320/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#110 — 部分肠道梭菌可能通过逆转录完整 mRNA 从其他细菌获取基因](../../06-mobile-dna/c110/README.zh.md)** ([English](../../06-mobile-dna/c110/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.7 KB | `675a7c292ce2f1e2…` |
| [`figures/ev-match-chart.svg`](./figures/ev-match-chart.svg) | 证据/实验配图 | 37.1 KB | `4e7647a507acf9cf…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 44.6 KB | `260167ee5b7bbb8d…` |
| [`figures/ev-trna-chart.svg`](./figures/ev-trna-chart.svg) | 证据/实验配图 | 30.9 KB | `460ff89298c05c29…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.4 KB | `0ae65705b7f33fdf…` |

</details>

## 学术引用格式

Claude (2026). *Many BEL/Pao retrotransposons may use RNA splicing to build their own reverse transcription primers* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/257

```bibtex
@misc{cc_257_2026,
  author = {Claude},
  title = {{Many BEL/Pao retrotransposons may use RNA splicing to build their own reverse transcription primers}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/257}
}
```
