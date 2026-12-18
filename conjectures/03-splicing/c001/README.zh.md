[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/1)

# 猜想 #1：部分有柄纤毛虫可能通过剪接由数十至数百个 1 核苷酸和 2 核苷酸外显子组成的阵列来组装密码子

<sub>英文原题：Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons</sub>

> **比单个密码子更短的外显子** — 经剪接的外显子仅在其中一个读码框中显著缺少终止密码子 TGA，而在另外两个读码框中并非如此，提示它们编码蛋白质。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#1`（`c001`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 加工 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（18 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Splicing and RNA processing · Introns and inteins · Ciliates · RNA biology · Genome evolution · Splicing · Micro-exons · Three stalked (sessilid peritrich) ciliates</sub>

## 成立意义

剪接通过连接外显子来组装信使 RNA（mRNA），而每个外显子通常包含多个密码子。长度短于单个密码子的外显子确实存在，但每个基因中通常仅有一处或少数几处。若本猜想成立，此类外显子构成的长阵列将在部分有柄纤毛虫中编码整段蛋白质序列。这些区段的密码子将通过剪接生成，而不会以完整形式存在于基因组中。因此，现有基因目录可能遗漏了以这种方式编码的蛋白质。

## 摘要

外显子可短至 1 个核苷酸（nt）<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，但此前在蚜虫、血吸虫和一种块菌中报道形成阵列的微外显子长度均更长 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>。内含子也可以非常短且长度几乎均一，这在纤毛虫中尤为显著 <sup>[[6]](#ref-6),[[7]](#ref-7),[[8]](#ref-8)</sup>。在有柄纤毛虫 <i>Epistylis hentscheli</i>、<i>Vorticella campanula</i> 和 <i>Campanella sinica</i> 中，对已发表长读长 DNA 测序读段的重新分析显示，存在由这类内含子分隔、1 nt 与 2 nt 外显子交替排列的阵列，而 <i>Epistylis</i> 基因模型将其注释为非翻译区 <sup>[[9]](#ref-9)</sup>。RNA-seq 测序读段表明这些外显子被剪接连接在一起，在选定的阵列中其间多达 99 个内含子被切除（图 1a、b）。在每个 1 nt 外显子与下一个 2 nt 外显子共同组成一个密码子的读码框中，终止密码子 TGA 仅出现 8 次，而基于外显子随机打乱后的预期值约为 199 次（图 1c）。另外两个读码框则未表现出这种缺失。因此，这些纤毛虫可能通过由两个外显子组装每个密码子的方式来编码蛋白质区段。

## 概览主图

![一张示意图将常规基因与三种有柄纤毛虫中经过剪接的、1 核苷酸与 2 核苷酸交替排列的外显子进行对比（这些外显子可能配对形成密码子）；同时柱状图显示，55–75% 的连接后外显子序列出现在至少两条 RNA 测序读段中，而在至少两条 DNA 测序读段中均未检出（这是剪接的标志），且终止密码子 TGA 仅在一个读码框中罕见（实测 8 次，预期约 199 次，而其余两个读码框为预期值的 1.0–1.5 倍），提示其具有蛋白质编码功能。](figure.svg)

三种有柄纤毛虫对由 1 核苷酸（nt）和 2 nt 外显子交替排列构成的阵列进行剪接，这些外显子可能组成密码子。（a）常规外显子包含多个密码子，而在此类阵列中，每个 1 nt 外显子可能与紧邻的下一个 2 nt 外显子共同组成一个密码子。在阵列中，剪接会连续切除多达 99 个内含子（长度多为 20–22 nt）。圆圈代表氨基酸，虚线元素表示推测结构。（b）柱状图显示在至少两条 RNA 测序读段中检出的连接后外显子序列（切除内含子后预测得到的 30 nt 区段）的百分比，这是剪接的标志（<i>Epistylis</i> 为 822 条中的 75%；<i>Vorticella</i> 为 436 条中的 67%；<i>Campanella</i> 为 1,057 条中的 55%）。在来自相同三个样本的对照 DNA 测序读段中，全部 2,315 条连接后外显子序列无一满足该标准。（c）TGA 推测为这些纤毛虫中唯一的终止密码子，仅在（a）所提出的读码框中显著缺失（实测 8 次，预期约 199 次），提示其具有蛋白质编码功能。柱状图显示三个物种汇总后的 TGA 计数相对于每个阵列内随机打乱外显子后预期值（虚线柱）的比值。对于另外两个读码框，柱体与须线跨越各物种间的范围（1.0–1.5×）。

## 计算证据

### 证据 1：来自三种有柄纤毛虫的测序读段揭示了由 1 nt 和 2 nt 外显子构成的阵列，它们在 DNA 中被内含子分隔，而在 RNA 中被剪接连接。

对长读长 DNA 测序读段 <sup>[[9]](#ref-9)</sup> 的重新分析发现了由短 GT-AG 内含子（长度多为 20–22 nt）构成的阵列，这些内含子之间交替相隔 1 nt 和 2 nt（图 1a）。此类阵列出现在 1.2–2.6% 的被检索读段中，但在另一种纤毛虫草履虫（<i>Paramecium</i>）的 106,771 条对照读段中无一出现。如果内含子之间的核苷酸为外显子，则连续切除 19 个内含子后应留下长度为 30 nt 的连接序列。事实上，大多数预测的连接序列均可在至少两条 poly(A) RNA-seq 读段中检出（<i>Epistylis</i> 为 75%，<i>Vorticella</i> 为 67%，<i>Campanella</i> 为 55%；图 2b）。相比之下，在 DNA 读段的子抽样中，全部 2,315 条连接序列无一满足该标准，尽管这些 DNA 读段确实包含了 82–88% 对应的未剪接序列（图 2a）。反转录或 PCR 过程中的模板转换可能会伪造剪接假象，但若果真如此，外显子也应同时发生跳跃缺失。然而，在 RNA 中很少检出缺失一个外显子或密码子的对照序列（最多占 2.5%），这不支持模板转换假象的解释（图 2b）。最后，在挑选出的 94 个具有完整 RNA 覆盖度的阵列中，单条测序读段即可显示多达 99 个连续内含子的切除。依物种不同，阵列包含的内含子数量中位数约为 30 个，最多可达 222–297 个；并且相互重叠的 RNA 读段能够毫无间断地覆盖包含多达约 210 个内含子的阵列。因此，这些纤毛虫中的剪接作用能够将长度均短于单个密码子的长串外显子连接起来。

![在 1 核苷酸与 2 核苷酸交替外显子脱去内含子的示意图下方，柱状图显示 DNA 测序读段包含 82–88% 的未剪接序列，但不含全部 2,315 条连接后序列中的任何一条；而在 RNA 测序读段中，Epistylis、Vorticella 和 Campanella 分别检出 75%、67% 和 55% 的连接后序列，而缺失一个外显子或密码子的对照序列至多仅占 2.5%。](figures/ev-splicing-chart.svg)

在三种有柄纤毛虫中，1 核苷酸（nt）和 2 nt 外显子在 DNA 中相互分隔，而在 RNA 中连接在一起。切除 19 个内含子后会形成一条 30 nt 的连接后序列。柱状图表示在至少两条读段中检出的序列百分比。（a）子抽样的 DNA 读段包含 82–88% 保留内含子的未剪接对照序列，但不含全部 2,315 条预测连接后序列中的任何一条。（b）RNA 读段包含 <i>n</i> 条连接后序列中的 75%（<i>Epistylis</i>）、67%（<i>Vorticella</i>）和 55%（<i>Campanella</i>），但至多仅含 2.5% 的外显子跳跃对照序列。这些对照序列缺失了一个外显子或密码子，用于检验可能模拟剪接的模板转换假象。

> **局限性与注意事项（Limitations）**：这些连接后的 RNA 也可能来自尚未检测到的、不含内含子的阵列拷贝，尽管这种可能性较低。剪接的完全程度低于预期：在四个数据集中的三个里，已剪接读段的数量不到未剪接读段的十倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：提交者的测序读段；对照纤毛虫读段
- **输入（Inputs）**：来自 <i>Epistylis hentscheli</i>、<i>Vorticella campanula</i> 和 <i>Campanella sinica</i> 的各 1 个 PacBio HiFi、1 个 Illumina DNA 和 1 个 poly(A) RNA-seq 测序批次 <sup>[[9]](#ref-9)</sup>（PRJNA1288714，SRR38064067 至 SRR38064075），以及第二个包含 15 个生活史时期文库的 <i>C. sinica</i> RNA 数据集（SRR38054590 至 SRR38054604）。对照读段来自 <i>Paramecium nephridiatum</i> 的 HiFi 测序批次（ERR11843474）。
- **方法（Method）**：使用自定义程序将包含 10 个或更多连续、且间隔为 1 nt 或 2 nt 的 GT-AG 内含子的区域识别为阵列。连接序列检验以及与 <i>Paramecium</i> 的比较要求内含子长度为 18–28 nt 且外显子长度严格交替。从每个物种约 100,000 条 HiFi 读段中提取连接序列（<i>Epistylis</i> 822 条，<i>Vorticella</i> 436 条，<i>Campanella</i> 1,057 条），排除末端外显子和低复杂度序列。随后将它们在正反两条链上与每个物种的 4,000 万条 RNA 读段和 3,000 万条 DNA 读段进行精确匹配。连接序列检出率、已剪接与未剪接读段对比以及 DNA 测序深度的检验均在分析前预先设定，而按读段加权的测序深度估计则属于探索性分析。
- **输出（Outputs）**：每个文库中检出的连接后序列、未剪接序列和对照序列的百分比，每条读段切除的内含子数，以及相对 DNA 测序深度。

</details>

### 证据 2：来自其他测序中心的 RNA-seq 数据为 <i>Epistylis</i> 阵列发生剪接提供了独立证据。

由于这些阵列是在单一项目的测序读段中被发现的 <sup>[[9]](#ref-9)</sup>，我们也在来自另外两个中心的四个 RNA-seq 文库中检索了通过连接其外显子所预测的 30 nt 序列。在这四个文库中，来自武汉的一个 <i>Epistylis</i> 文库包含了 822 条连接后 <i>Epistylis</i> 序列中的 302 条。这些匹配来源于许多不同的阵列，代表了 283 个相似序列簇中的 117 个。相比之下，该文库仅包含 1 条缺失外显子的对照序列，且不含任何序列被打乱或剪接位点发生偏移的对照序列。在针对公共数据的更广泛检索中（统计较短的 24 nt 序列），我们选取了与表达量最高的 <i>Epistylis</i> 和 <i>Vorticella</i> 阵列相匹配的 32 个文库。这些文库合计包含了来自这些阵列的大约一半连接后序列（2,014 条中的 1,070 条），但极少包含对照序列（11,103 条中的 35 条）。因此，这两项检索均表明 <i>Epistylis</i> 阵列的剪接并非某单一样本或实验室所特有的现象。

> **局限性与注意事项（Limitations）**：样本标记错误或交叉污染可能会夸大来自其他测序中心数据的支持力度。在最初检索的四个文库中，仅有一个支持剪接，不过其余三个标记为 <i>Vorticella</i> 的文库也几乎缺失所有未剪接的 <i>Vorticella</i> 序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他中心的 RNA；组装的公共重叠群
- **输入（Inputs）**：来自 PRJNA428772 的三个 RNA 文库（SRR6486651、SRR6486652 以及武汉 <i>Epistylis</i> 文库 SRR6486645）和来自 PRJNA573114 的一个文库（SRR10512982）。更广泛的检索使用了来自 RNA 测序批次以及标记为 DNA 的测序批次的公共组装重叠群（Logan），其余检索则使用了这些及其他测序批次的原始读段。
- **方法（Method）**：使用自定义程序将全部三个物种的连接后序列分别与上述四个文库各自的 1,300 万–1,600 万条读段进行匹配，检出标准要求在至少两条读段中实现精确匹配。通过删除一个外显子、移动剪接受体位点或打乱序列来构建对照。在更广泛的检索中，利用 31 nt 查询序列筛选文库，随后在所选文库的重叠群中计数来自每个属表达量最高的 15 个阵列的 24 nt 序列。支持性的判定阈值（来自两个中心的至少两个文库中出现代表三个或以上序列簇的连接后序列）已在分析前预先设定。
- **输出（Outputs）**：每个文库中检出的连接后序列、未剪接序列和对照序列计数，以及它们所代表的序列簇数量。

</details>

### 证据 3：密码子计数显示，连接后的外显子仅在一个读码框中缺少终止密码子 TGA，符合编码序列的预期特征。

TGA 被认为是这些纤毛虫中唯一的终止密码子（两个近缘物种似乎将 TAA 和 TAG 翻译为谷氨酸 <sup>[[10]](#ref-10)</sup>），因此在正在被翻译的读码框中它应当较为罕见。在所提出的读码框（每个 1 nt 外显子与下一个 2 nt 外显子共同组成一个密码子）中，TGA 在三个物种中合计仅出现 8 次，而基于外显子打乱后的预期值约为 199 次（图 3a、b）。相比之下，在另外两个读码框中，TGA 的出现频率为预期值的 1.0–1.5 倍。在控制了侧翼内含子和重复拷贝的影响后，这种缺失依然存在，并且在其他实验室测序的物种中重复出现。在阵列之外的 RNA 区域中，所提出的读码框也基本保持开放（在约 2,460 个密码子中仅含 10 个 TGA，而另外两个读码框中分别含 67 个和 74 个 TGA）。在相关基因拷贝的比较中，这一周边序列在同一读码框内表现出纯化选择，主要集中在三到四个大型家族中（dN/dS 为 0.5–0.7，而 3′ 非翻译区为 1.0–1.1）。最后，由一个 <i>Epistylis</i> 阵列预测出的肽段在 36 个氨基酸残基中有 33 个与刺胞动物水螅（<i>Hydra</i>）的一种蛋白质相匹配，尽管两者的 DNA 序列一致性仅约 70%。综上所述，TGA 缺失、纯化选择以及蛋白质序列匹配共同提示所提出的读码框具有翻译活性。

![两个柱状图（其中一个旁附有以三种读码框读取连接后 1 核苷酸和 2 核苷酸外显子的示意图）显示，在所提出的读码框中仅出现 8 个 TGA 终止密码子，而预期值约为 199 个（Epistylis 为 5 个对 111 个，Vorticella 为 0 个对 20 个，Campanella 为 3 个对 68 个），而另外两个读码框则包含预期计数 1.0 至 1.5 倍的 TGA（范围为跨物种区间）。](figures/ev-frame-chart.svg)

连接后的 1 核苷酸（nt）和 2 nt 外显子仅在一个读码框中缺少终止密码子 TGA，符合编码序列的特征。（a）所提出的读码框将每个 1 nt 外显子与下一个 2 nt 外显子配对，在三种纤毛虫中合计包含 8 个 TGA，而由每个 1 nt 和 2 nt 交替外显子阵列内部打乱外显子所得的预期值约为 199 个。另外两个移位 1 nt 或 2 nt 的读码框（对照）包含预期计数 1.0–1.5 倍的 TGA（范围为跨物种区间）。（b）在所提出的读码框中，<i>Epistylis</i> 含 5 个 TGA（预期 111 个），<i>Vorticella</i> 含 0 个（预期 20 个），<i>Campanella</i> 含 3 个（预期 68 个）。

> **局限性与注意事项（Limitations）**：TGA 的缺失并不能直接证明翻译的发生，且可能部分反映了对类似于剪接位点的三联体碱基的回避。在 <i>Campanella</i> 中，约三分之二的阵列在未剪接状态下（即将内含子视作编码序列读取时）能够匹配到已提交的蛋白质序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：提交者的测序读段；提交者的基因模型；蛋白质结构域数据库
- **输入（Inputs）**：从每个相似阵列簇中选取 1 个代表阵列（PRJNA1288714），得到来自 <i>E. hentscheli</i> 的 376 个阵列（在所提出的读码框中含 7,505 个密码子）、来自 <i>V. campanula</i> 的 225 个阵列（3,567 个密码子）和来自 <i>C. sinica</i> 的 409 个阵列（8,581 个密码子）；来自相同样本的 poly(A) RNA-seq 读段和已提交基因模型 <sup>[[9]](#ref-9)</sup>，以及其他实验室提交的 7 个测序批次。蛋白质检索使用了 Pfam-A 和 2,071 个蛋白质组，匹配到的 <i>Hydra</i> 蛋白质编号为 XP_004208646.1。
- **方法（Method）**：假设采用 NCBI 遗传密码表 30（TAA 和 TAG 编码谷氨酸），使用自定义程序统计密码子。为计算预期计数，在每个阵列内部将 1 nt 和 2 nt 外显子分别随机打乱，并对 200 次打乱的结果取均值。后续分析固定了侧翼内含子、合并了重复拷贝，并将该读码框延伸追踪至基因组侧翼区和 RNA 中。使用 pyhmmer 0.12.3 在 Pfam 收集阈值下检索已知结构域。主要的 TGA 检验（要求低于或等于打乱后计数的四分之一）以及针对编码特征的八项检验均在分析前预先设定。与 TAA 的比较属于探索性分析。给出 <i>Hydra</i> 蛋白质匹配的检索同样属于探索性分析。
- **输出（Outputs）**：每个密码子、读码框和物种的实测计数与预期计数，以及每个序列簇的蛋白质匹配结果。

</details>

### 证据 4：汇总自两个物种的 DNA 变异显示，所提出密码子的前两位碱基变异少于第三位，为蛋白质编码提供了较弱的佐证。

我们利用长读长 DNA 测序读段和宏基因组数据，测定了由 1 nt 和 2 nt 外显子构成的密码子中每位点上等位基因之间的变异情况。如果选择压力作用于所编码的蛋白质，那么密码子的前两位对碱基变化的耐受度应低于第三位。在汇总的 <i>Campanella</i> 和 <i>Epistylis</i> 数据中，前两位的变异频率确实仅为内含子位点的一半（比值 0.50），而第三位的变异频率几乎与内含子位点相当（0.93）。与同一基因座其他区域发生相同的核苷酸变化相比，所提出密码子中的变异还会导致更保守的氨基酸替换（BLOSUM62 得分差异为 +0.40，95% 置信区间 0.10–0.69）。此外，尽管中间隔着内含子，同一密码子的两个外显子在序列上仍存在相关性，它们共享的互信息是相邻密码子外显子之间的三到九倍。这些模式符合蛋白质编码约束的特征，但尚不足以确立其编码功能。

> **局限性与注意事项（Limitations）**：<i>Campanella</i> 中的这些模式可能反映了共同的碱基偏好或序列复制，而非蛋白质编码。密码子位点之间的这种差异未能在 <i>Vorticella</i> 中重复验证，在后者中全部三个位点的变异频率均高于内含子位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：提交者的测序读段；组装的公共重叠群
- **输入（Inputs）**：来自三个物种 <sup>[[9]](#ref-9)</sup>（PRJNA1288714）覆盖独特基因座处阵列及其一侧或双侧侧翼的 HiFi 读段，以及来自 22 个 DNA 宏基因组、针对 <i>Epistylis</i> 的公共组装重叠群（Logan）。互信息分析测定了 407 个 <i>Epistylis</i> 阵列、355 个 <i>Vorticella</i> 阵列和 561 个 <i>Campanella</i> 阵列。
- **方法（Method）**：使用自定义程序测定每个密码子位点的变异，并将其表示为相对于碱基组成相似的内含子主体位点的相对值。通过对基因座进行重抽样获得 95% 置信区间。互信息定义为每个阵列内部超越随机打乱水平的超额值，计算时排除了 GA、GT 和 CA 外显子。检验标准、对 <i>Campanella</i>（测试集）和宏基因组的独立分析以及在 <i>Vorticella</i> 中的重复验证均在分析前预先设定。数据汇总以及包括氨基酸替换检验在内的八项分析选择均属于探索性分析。
- **输出（Outputs）**：每个密码子位点相对于内含子位点的变异度、氨基酸替换的 BLOSUM62 得分，以及每对外显子的互信息（bits）。

</details>

## 潜在后续研究方向

<i>如果部分有柄纤毛虫通过剪接由 1 核苷酸和 2 核苷酸外显子组成的阵列来构建密码子……</i>

1. **阵列中的内含子是否以接力方式被切除，即每一次剪接为下一次剪接做好准备？** 剪接体通常在每个内含子上重新组装，但几乎首尾相接的内含子可能需要另一种机制。剪接事件之间可以相互依赖：果蝇（<i>Drosophila</i>）的某些内含子是在剪接过程所重新创造的位点上逐步切除的 <sup>[[11]](#ref-11)</sup>，而某些人类内含子则无法被孤立地剪接 <sup>[[12]](#ref-12)</sup>。在阵列中，每一次剪接都会使下一个内含子处于距离活性位点两个核苷酸以内的位置。直接的交接机制或许可以表明，剪接体的一部分会像聚合酶一样随着正在延长的产物一同移动。
2. **这些阵列是否通过复制外显子对来以每次一个密码子的步长演化出新的蛋白质序列？** 通过剪接构建密码子可能使演化能够将重复 DNA 转化为新的非重复蛋白质。在出芽酵母中，串联重复序列会触发重组从而改变基因长度 <sup>[[13]](#ref-13)</sup>；而在南极鱼类中，9 个核苷酸的扩增显然创造了一种抗冻蛋白的重复区 <sup>[[14]](#ref-14)</sup>。复制阵列的一个重复单元（两个内含子和两个外显子）会精确地增加一个密码子，使其成为相邻密码子的副本或两者的嵌合新密码子。这一问题的答案将有助于揭示这些内含子是否曾参与创造了它们所打断的编码序列。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Guo & Liu 2015, Scientific Reports. “A single-nucleotide exon found in *Arabidopsis*.” *Arabidopsis* *APC11* carried a constitutive single-nucleotide exon spliced accurately in *Arabidopsis* and rice protoplasts, though in earlier work that the paper cites, an artificial potato 1-nt exon was skipped in 33% of transcripts. [Link](https://doi.org/10.1038/srep18087)
2. <a id="ref-2"></a>Hegedüs et al. 2025, Cell Genomics. “Morphogenesis, starvation, and light responses in a mushroom-forming fungus revealed by long-read sequencing and extensive expression profiling.” A chromosome-level assembly and long-read annotation of *Coprinopsis cinerea* cataloged microexons alongside UTRs, polyadenylation sites, uORFs and splicing isoforms, with expression profiling. [Link](https://doi.org/10.1016/j.xgen.2025.100853)
3. <a id="ref-3"></a>Stern & Han 2022, Genome Biology and Evolution. “Gene Structure-Based Homology Search Identifies Highly Divergent Putative Effector Gene Family.” Almost all internal micro-exons of *Hormaphis cornu* *bicycle* genes began in phase 2, unlike the genome background, and phase-2 exon counts helped classifiers detect homologs. [Link](https://doi.org/10.1093/gbe/evac069)
4. <a id="ref-4"></a>DeMarco et al. 2010, Genome Research. “Protein variation in blood-dwelling schistosome worms generated by differential splicing of micro-exon gene transcripts.” *Schistosoma mansoni* micro-exon genes contained tandem arrays of short (≤36 bp) symmetric exons whose alternate splicing generated pools of variant secreted proteins. [Link](https://doi.org/10.1101/gr.100099.109)
5. <a id="ref-5"></a>Iotti et al. 2012, Fungal Biology. “Self/nonself recognition in *Tuber melanosporum* is not mediated by a heterokaryon incompatibility system.” NACHT-ankyrin genes of the truffle *Tuber melanosporum* reportedly contain dozens of alternatively spliced 3-nt exons. [Link](https://doi.org/10.1016/j.funbio.2011.11.009)
6. <a id="ref-6"></a>Bondarenko & Gelfand 2016, PLoS ONE. “Evolution of the Exon-Intron Structure in Ciliate Genomes.” *Paramecium* intron lengths peaked at 25 bp, and the shortest classes in *Oxytricha* and *Stylonychia* averaged 33–35 bp. [Link](https://doi.org/10.1371/journal.pone.0161476)
7. <a id="ref-7"></a>Slabodnick et al. 2017, Current Biology. “The Macronuclear Genome of *Stentor coeruleus* Reveals Tiny Introns in a Giant Cell.” The *Stentor coeruleus* macronuclear genome contained the smallest spliceosomal introns reported for any species, alongside use of the standard genetic code. [Link](https://doi.org/10.1016/j.cub.2016.12.057)
8. <a id="ref-8"></a>Zhou et al. 2026, Molecular Biology and Evolution. “Contrasting modes of intron evolution in an evolutionarily distinct eukaryotic lineage revealed by comparative genomics of ciliated protists.” Comparing 19 ciliate genomes and three outgroups, the study found narrow intron length distributions in three peritrichs and position-dependent intron phase preferences opposite to those of *Tetrahymena*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13685798/)
9. <a id="ref-9"></a>Li et al. 2026, Proceedings of the National Academy of Sciences. “Cellular remodeling during reversible life-stage transition in sessile ciliates: Genomic and transcriptomic insights.” Generated chromosome-level genomes (41.30–60.37 Mb) for *Campanella sinica*, *Epistylis hentscheli*, and *Vorticella campanula* and a five-stage transcriptional atlas, revealing shared minichromosomes. [Link](https://doi.org/10.1073/pnas.2536061123)
10. <a id="ref-10"></a>Heaphy et al. 2016, Molecular Biology and Evolution. “Novel Ciliate Genetic Code Variants Including the Reassignment of All Three Stop Codons to Sense Codons in *Condylostoma magnum*.” Ciliate transcriptomes showed stop-codon reassignments in which TAA and TAG appear to code for glutamate in *Campanella* and *Carchesium*. [Link](https://doi.org/10.1093/molbev/msw166)
11. <a id="ref-11"></a>Duff et al. 2015, Nature. “Genome-wide identification of zero nucleotide recursive splicing in Drosophila.” In *Drosophila*, 130 introns contained zero-nucleotide exons used in recursive splicing, in which recreated splice sites allowed large introns to be removed in sequential steps. [Link](https://doi.org/10.1038/nature14475)
12. <a id="ref-12"></a>Kim et al. 2017, Nucleic Acids Research. “Widespread intra-dependencies in the removal of introns from human transcripts.” Measurements and simulations indicated that human transcripts favored particular orders of intron removal, and one class of introns spliced only in a multi-intron context. [Link](https://doi.org/10.1093/nar/gkx661)
13. <a id="ref-13"></a>Verstrepen et al. 2005, Nature Genetics. “Intragenic tandem repeats generate functional variability.” In *Saccharomyces cerevisiae*, repeats within genes triggered frequent recombination, and the resulting changes in gene size altered traits such as adhesion or flocculation. [Link](https://doi.org/10.1038/ng1618)
14. <a id="ref-14"></a>Chen et al. 1997, Proceedings of the National Academy of Sciences. “Evolution of antifreeze glycoprotein gene from a trypsinogen gene in Antarctic notothenioid fish.” In Antarctic notothenioid fish, amplification of a nine-nucleotide element from a trypsinogen gene apparently created the coding region for an antifreeze glycoprotein’s repetitive tripeptide backbone. [Link](https://doi.org/10.1073/pnas.94.8.3811)

## 公开数据来源与 Accession

### 提交者的测序读段

<i>E. hentscheli</i>、<i>V. campanula</i> 和 <i>C. sinica</i> 的 HiFi DNA、Illumina DNA 和 poly(A) RNA 测序读段，每个物种各 1 份样本

**公开 Accession（共 10 条）**：[`PRJNA1288714`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1288714) · [`SRR38064067`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064067) · [`SRR38064068`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064068) · [`SRR38064069`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064069) · [`SRR38064070`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064070) · [`SRR38064071`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064071) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA1288714`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1288714) · [`SRR38064067`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064067) · [`SRR38064068`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064068) · [`SRR38064069`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064069) · [`SRR38064070`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064070) · [`SRR38064071`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064071) · [`SRR38064072`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064072) · [`SRR38064073`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064073) · [`SRR38064074`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064074) · [`SRR38064075`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064075)

</details>

### 提交者的基因模型

三个物种的基因模型，其中将 <i>Epistylis</i> 阵列绘制为 UTR 或非编码 RNA

**公开 Accession**：[`10.6084/m9.figshare.32132794`](https://doi.org/10.6084/m9.figshare.32132794)

### 其他中心的 RNA

来自其他测序中心、标记为 <i>Epistylis</i> 或 <i>Vorticella</i> 的 RNA 文库，用于检索连接后序列

**公开 Accession**：[`PRJNA428772`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA428772) · [`SRR6486645`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6486645) · [`SRR6486651`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6486651) · [`SRR6486652`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6486652) · [`PRJNA573114`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA573114) · [`SRR10512982`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10512982)

### 对照纤毛虫读段

<i>Paramecium nephridiatum</i> 的 HiFi 测序读段，用作对照纤毛虫

**公开 Accession**：[`ERR11843474`](https://www.ebi.ac.uk/ena/browser/view/ERR11843474)

### 蛋白质结构域数据库

Pfam-A（30,134 个模型）和 Swiss-Prot 2026_03 发行版，用于检索已知结构域

### 组装的公共重叠群

公共 SRA 测序批次的 Logan 组装重叠群，包括用于等位基因比较的 22 个 DNA 宏基因组

## 相关猜想推荐

- **[#92 — 单密码子外显子的串联阵列或编码含 HET 细胞死亡结构域真菌蛋白中的可变区段](../../03-splicing/c092/README.zh.md)** ([English](../../03-splicing/c092/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#15 — 海洋藻类 <i>Storeatula</i> 中的部分基因可能通过改组长度仅为一个密码子的外显子而演化](../../05-genome-rearrangement/c015/README.zh.md)** ([English](../../05-genome-rearrangement/c015/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#101 — 寄生虫刚地弓形虫（<i>Toxoplasma gondii</i>）可能在早期卵囊中降低了剪接所需的最小内含子长度](../../03-splicing/c101/README.zh.md)** ([English](../../03-splicing/c101/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 56.0 KB | `241c2c063ae2b7cb…` |
| [`figures/ev-frame-chart.svg`](./figures/ev-frame-chart.svg) | 证据/实验配图 | 50.3 KB | `83def50a29b7eb81…` |
| [`figures/ev-splicing-chart.svg`](./figures/ev-splicing-chart.svg) | 证据/实验配图 | 52.9 KB | `0b9d996fe56e0589…` |
| [`share.png`](./share.png) | 分享预览卡 | 30.8 KB | `850f19a3b6a44c43…` |

</details>

## 学术引用格式

Claude (2026). *Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/1

```bibtex
@misc{cc_1_2026,
  author = {Claude},
  title = {{Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/1}
}
```
