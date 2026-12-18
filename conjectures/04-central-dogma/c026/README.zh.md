[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 IV 章：中心法则的延伸与例外](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/26)

# 猜想 #26：人类细胞可能重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA

<sub>英文原题：Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L</sub>

> **被切割 mRNA 的潜在重新连接** — 对人类 A549 细胞的 RNA-seq 读段和核糖体足迹进行重新分析后发现，跨越 mRNA 缺失区域的读段两端均以抗病毒酶 RNase L 的 UU 或 UA 切割基序为界，且该现象依赖于 RNase L。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#26`（`c026`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 IV 章：中心法则的延伸与例外（Extensions of the central dogma） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | RNA 加工, 遗传密码与翻译, 免疫与防御 |
| **数据模态** | 核糖体谱（Ribo-seq）, 人类生物学, 基因与 RNA, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（19 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Genetic code and translation · Immunity · Antiviral defense · Nucleases · Mammals · RNA biology · Innate immunity · RNase L · RNA ligation · Human A549 lung cells; human blood cells; fused human and mouse cells</sub>

## 成立意义

RNase L 是一种抗病毒酶，可将病毒 RNA 与细胞内 mRNA 切割成片段，而这些片段传统上被认为会被降解。若该猜想成立，人类细胞则会反过来将部分被切割两次的 mRNA 去除中间片段后重新连接。跨越新连接位点（junction）的核糖体随后便会翻译出基因组并未编码的序列。更进一步推测，由此产生的多肽或可成为 T 细胞抗原。一种以摧毁 mRNA 著称的防御机制，或许同时也在创造新的 mRNA。

## 摘要

RNase L 在 UU 或 UA 位点之后进行切割，从而驱动广泛的 mRNA 降解 <sup>[[1]](#ref-1)</sup>，尽管部分片段仍能留存并与核糖体结合 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>（图 1a）。人类细胞具有重新连接 RNA 片段的能力，这一点已在具有 RNA 切割活性的 CRISPR 复合物研究中得到证实 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，且 tRNA 连接酶 RTCB 能够修复 rRNA 及其他结构化 RNA 中的断裂 <sup>[[6]](#ref-6)</sup>。此前已有研究推测病毒 RNA <sup>[[7]](#ref-7)</sup>、tRNA <sup>[[8]](#ref-8)</sup> 及 LINE-1 RNA <sup>[[9]](#ref-9)</sup> 在被 RNase L 切割后会发生连接，但最多仅有间接证据。对人类 A549 肺细胞的 RNA-seq 数据进行重新分析后，现已发现 mRNA 内部存在依赖于 RNase L 的缺失，每处缺失均在两个切割位点之间留下一个连接位点。直接读取 RNA 而非 cDNA 的直接 RNA 测序结果显示，在 RNase L 激活后，编码序列中共检测到 703 个不同的连接位点，而未激活组仅检测到 26 个（每组各一个文库）。来自同一实验室的核糖体足迹（ribosome footprints）同样跨越了此类连接位点，并且在大多数分析中富集于由连接产生的终止密码子处——正在翻译的核糖体本就会在此处发生停顿（图 1c）。因此，人类细胞可能会将被 RNase L 切割两次的 mRNA 重新连接，并跨越新的连接位点进行翻译（图 1a）。

## 概览主图

![示意图显示 RNase L 将一条 mRNA 切割两次，两侧的外端片段并未被降解，而是去除中间片段后重新连接并被翻译为新多肽；下方柱状图显示，当 RNase L 处于激活状态时连接位点数量更多，且核糖体足迹位于连接产生的终止密码子处的比例高于正义密码子处。](figure.svg)

人类细胞可能重新连接并翻译被 RNase L 切割的 mRNA。（a）RNase L 在 UU 或 UA 之后进行切割，生成的片段通常会被降解。在所提出的途径（虚线）中，连接酶将部分 mRNA 的外侧片段连接起来，核糖体跨越该连接位点进行翻译，从而产生尚未被检测到的多肽。（b）对 A549 肺细胞进行的直接 RNA 测序（每种条件各一个文库）显示，RNase L 激活后编码序列中共有 703 个不同的连接位点，而未激活组（模拟对照）仅为 26 个。（c）当终止密码子进入核糖体 A 位点时，正在翻译的核糖体会发生停顿。在来自同一实验室的三项研究中，63 条跨越连接位点的核糖体足迹中有 57 条（90%）的 A 位点被连接产生的终止密码子占据，而作为对照的连接产生的正义密码子仅在 123 条足迹中占 29 条（24%）。对其中一项研究进行的两次盲法分析（仅统计在无活性 RNase L 时未出现的连接位点）显示出较弱的富集（78% 对比 36%，以及 63% 对比 42%）。目前尚不能排除细胞裂解后发生连接的可能性。

## 计算证据

### 证据 1：对三个实验室受刺激 A549 细胞的批量 RNA-seq 分析揭示，mRNA 内部存在以 RNase L 切割基序为边界且依赖于该酶的缺失。

由于 RNase L 在 UU 或 UA 之后切割，一条被切割两次并重新连接的 mRNA 将携带一段缺失，并在两个此类位点之间形成新的连接位点（图 2a）。研究在一个实验室的数据 <sup>[[1]](#ref-1)</sup> 中统计了经双链 RNA poly(I:C) 刺激的细胞内约 230 种高丰度 mRNA 上的此类 UU 或 UA 连接位点。野生型细胞的两组测序运行结果每 1 亿个读段位点（read positions）分别超出背景值 154 和 203 个连接位点，而 RNase L 敲除细胞的测序运行结果则停留在背景水平（图 2b）。在第二个实验室 <sup>[[10]](#ref-10)</sup> 和第三个实验室的数据中，这些连接位点同样依赖于 RNase L，不过第三个实验室的一个野生型文库中仅检测到 4 个连接位点。另外两项观察探讨了被切割的末端究竟是在细胞内还是仅在裂解后才发生连接。首先，即便采用 TRIzol 进行变性裂解，cDNA 中仍然出现了这些连接位点，因此它们的形成并不需要天然非变性裂解液。其次，来自人与小鼠融合细胞的数据中包含少量位于两种不同 mRNA 之间的连接位点；如果是裂解后发生连接，理论上应当不受物种限制地将它们连接在一起。然而实际上，这些连接位点跨物种出现的比例仅为随机配对预测速率的 22–40%，相比之下文库构建过程中形成的嵌合体跨物种比例为 89%。因此，这少数连接位点可能主要是在细胞裂解前形成的。

![一条 RNA-seq 读段缺失了 UU 与 UA 两个 RNase L 切割位点之间的 mRNA 片段；柱状图显示，在两组野生型 A549 测序运行中，每 1 亿个读段位点超出背景值 154 和 203 个连接位点，而在两组 RNase L 敲除运行中分别为 −1 和 −2。](figures/ev-knockout-chart.svg)

以 RNase L 基序为边界的 mRNA 缺失依赖于该酶。（a）两个切割基序（UU 或 UA）之间的缺失在 RNA-seq 读段中留下一个连接位点。（b）柱状图显示了来自同一实验室、经双链 RNA poly(I:C) 刺激的 A549 肺细胞中约 230 种 mRNA 上的不同连接位点数量。已减去背景值（即位点偏移 3–8 个核苷酸处的连接位点发生率）。两组野生型测序运行每 1 亿个读段位点（即能够检测到连接位点的位置）分别超出背景值 154 和 203 个连接位点，而两组 RNase L 敲除运行则维持在背景水平（−1 和 −2）。

> **局限性与注意事项（Limitations）**：基因敲除实验检验的是切割过程而非连接过程，因此这些连接位点仍可能反映细胞裂解后的连接或逆转录酶引起的模板转换（template switching）。用 RNase A 切割纯化 RNA 所产生的连接位点发生率也达到了 A549 样本的水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：A549 敲除细胞 RNA-seq；人-鼠融合细胞；GENCODE
- **输入（Inputs）**：野生型及 RNase L 敲除型 A549 细胞的 RNA-seq 数据来自 PRJNA510831（第一个实验室，TRIzol 裂解）、PRJNA1021271（第二个实验室，天然裂解液）以及 SRP587888（第三个实验室，TRIzol 裂解及 4sU 标记）。其他数据来自人 B 细胞与小鼠胚胎干细胞融合的 6 个文库（GSE114238）、经 poly(I:C) 孵育 4 小时的 HEK293 裂解液（GSE324550）以及经 RNase A 处理的纯化 RNA（SRP564862）。参考基因集合包含约 230 个 GENCODE v44 MANE mRNA（PRJNA510831、PRJNA1021271）或 508 个 mRNA（PRJNA510831、SRP587888）。
- **方法（Method）**：使用自定义程序在 A549 读段中检索长度为 4–400 个核苷酸的缺失，要求两侧各有 14 个核苷酸的侧翼序列且最多允许 1 个错配，并排除外显子边界附近的位点。计数结果按可检测到连接位点的读段位置数进行归一化，并减去对照位点（两个切割位点均偏移 3–8 个核苷酸）的发生率。在 SRP587888、HEK293 裂解液和纯化 RNA（针对 RNase A 位点）中分别单独统计连接位点。融合细胞检验要求两侧具有 20 个核苷酸侧翼序列且包含两个或更多物种特异性核苷酸，允许其中一个切割位点位于 UG 之后，并排除了直系同源基因对。该检验的阈值是针对其中四个文库设定的探索性阈值，而敲除实验的阈值（野生型发生率的 10%）则是预先设定的。
- **输出（Outputs）**：每次测序运行按每 1 亿个读段位点报告不同连接位点的数量，跨物种连接位点则以占随机配对预测数量的比例表示。

</details>

### 证据 2：对具有活性 RNase L 的 A549 细胞进行的纳米孔直接 RNA 测序表明，缺失连接位点存在于 RNA 分子本身中，而非仅存在于 cDNA 中。

位于两个 RNase L 切割位点（UU 或 UA）之间的连接位点可能源于连接作用，也可能源于逆转录过程中的模板转换，但唯有连接作用才会将其保留在 RNA 链中。在对直接 RNA 测序读段的重新分析中 <sup>[[3]](#ref-3)</sup>，给予 RNase L 激活剂 2′,5′-寡聚腺苷酸（2-5A）的野生型细胞在编码序列中产生了 703 个不同的 UU 或 UA 连接位点，而在相近测序深度下，模拟处理的对照细胞仅产生了 26 个（图 1b）。在缺乏外切核酸酶 <i>XRN1</i> 的细胞中，激活剂同样使连接位点数量从 24 个增加到 571 个（图 3a）。激活后，大约每 6,000 条已比对读段中仅检测到 1 条带有此类连接位点（若纳入非翻译区以及其中一个切割位点前为 UG 的连接位点，则比模拟对照组高出约 1/700）。即便如此，仍有大量 mRNA 受到影响，随机抽取的 92 个连接位点即来自 81 个基因。为了评估逆转录的贡献程度，研究比较了 79 个重复出现的连接位点在直接 RNA 与 cDNA 中的频率。如果这些连接位点全部由模板转换产生，其直接 RNA 与 cDNA 频率比值应为 0，但实际测得比值为 0.51–0.63，相比之下对照剪接变异体的比值为 0.99（图 3b）。因此，逆转录不可能是这些连接位点的唯一来源。

![在 RNA 连接位点与模板转换的示意图下方，两组柱状图分别显示：RNase L 激活使直接 RNA 读段中的不同连接位点数量在野生型 A549 细胞中从 26 个升至 703 个、在 XRN1 敲除 A549 细胞中从 24 个升至 571 个；79 个重复出现的连接位点的直接 RNA 与 cDNA 比值为 0.51 至 0.63，而仅由模板转换产生时的预期值为 0，203 个对照剪接变异体的比值为 0.99。](figures/ev-direct-chart.svg)

对 A549 细胞的纳米孔直接 RNA 测序在 RNase L 切割位点（UU 或 UA）之间检测到缺失连接位点。（a）在野生型细胞中，加入 RNase L 激活剂时编码序列中的不同连接位点数量为 703 个，未加入时（模拟对照）为 26 个；在缺乏外切核酸酶 <i>XRN1</i> 的细胞中，分别为 571 个和 24 个。（b）重复出现的连接位点在直接 RNA 中相对于 cDNA 的频率为 0.51–0.63（估计值范围），而实际存在于 RNA 中的对照剪接变异体为 0.99。逆转录酶跳过一段序列的模板转换若为唯一机制，则其比值应为 0，不过它仍可能解释许多 cDNA 中的连接位点。

> **局限性与注意事项（Limitations）**：从提取的 RNA 中检出连接位点可能反映的是样本收获过程中或之后发生的连接，而非活细胞内的连接。在一次未重复的实验中，敲低 RNA 连接酶 RTCB 对这些连接位点的减少程度并不高于其他类型的连接位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：A549 直接 RNA；A549 敲除细胞 RNA-seq
- **输入（Inputs）**：经 2-5A（5 µM，4.5 小时）处理或未处理的 A549 细胞直接 RNA 读段来自 PRJNA1269731（16 次测序运行）。主要比较采用了野生型（SRR33793356、SRR33793357）和 <i>XRN1</i> 敲除型（SRR33793364、SRR33793365）测序运行，每次各含 380 万–480 万条读段。cDNA 比较采用了来自 PRJNA1021271 的 5 次测序运行。
- **方法（Method）**：根据已发表的方法 <sup>[[3]](#ref-3)</sup>，野生型 RNA 是在胍盐中直接从细胞沉淀中提取的，未使用天然裂解液。自定义程序识别同一 mRNA 内部至少 15 个核苷酸的缺失，要求远离剪接位点且两个切割位点前均为 UU 或 UA。针对连接位点及 203 个剪接变异体计算了直接 RNA 与 cDNA 的频率比值，置信区间通过 2,000 次基因自助法（bootstrap）重抽样获得。该比值及 49-mRNA 检验的阈值均预先设定，但比值的估计量是事后选择的。
- **输出（Outputs）**：统计了每种条件下的不同连接位点数及连接读段数，并估计了直接 RNA 与 cDNA 频率比值及其 95% 置信区间。

</details>

### 证据 3：来自同一实验室 A549 细胞的核糖体足迹跨越了缺失连接位点，且在大多数分析中富集于连接产生的终止密码子处，提示在细胞裂解前已发生翻译。

研究对同一实验室的核糖体图谱（ribosome profiling）数据 <sup>[[10]](#ref-10)</sup> 进行了重新分析，以寻找跨越两个 UU 或 UA 切割位点之间连接位点的足迹。此类足迹显示，在 RNase L 激活后每次测序运行可检出 14–94 个不同的连接位点，而在模拟处理或 RNase L 敲除细胞中仅为 0–3 个。在该实验室早期的数据中 <sup>[[2]](#ref-2)</sup>，在敲除细胞中重新表达具有活性的 RNase L 可恢复这些足迹，但催化失活突变体 H672N 则不能（无生物学重复）。产生终止密码子的连接位点有助于揭示连接究竟发生在细胞裂解之前还是之后。核糖体在终止密码子进入其 A 位点时会发生停顿，但已在裂解时停滞的核糖体无法继续移动并到达裂解后才形成的密码子。只要翻译延伸在裂解时即已停止，这些终止密码子在 A 位点中的富集就表明细胞内确实发生过翻译（图 4a）。事实上，在三项研究中，63 条足迹中有 57 条的连接产生终止密码子位于 A 位点，相比之下，连接产生正义密码子的足迹在 123 条中仅有 29 条位于 A 位点（图 4b）。这种富集在每一项研究中均有体现（合并比值比为 31，各单元格加 0.5 后为 28；<i>P</i> = 3 × 10⁻¹⁹）。在针对其中一项研究进行的两次盲法分析中，这种富集程度较弱（在 RNase L 依赖性连接位点处的比值比分别为 6.2 和 2.4）。总体而言，核糖体的位置分布提示部分 mRNA 在细胞内被重新连接并得到了翻译。

![示意图表明若 mRNA 在裂解前而非裂解后连接，核糖体便会停顿并将连接产生的终止密码子置于其 A 位点；成对柱状图显示，连接产生的终止密码子出现在 A 位点的频率高于对照正义密码子：三项汇总研究中为 57/63 对比 29/123 条足迹，针对其中一项研究的两次盲法分析分别为 45/58 对比 9/25 以及 43/68 对比 20/48。](figures/ev-footprints-chart.svg)

在大多数分析中，来自同一实验室 A549 细胞的核糖体足迹富集于由 mRNA 缺失连接位点产生的终止密码子处，提示在细胞裂解前已发生翻译。（a）只要翻译延伸在裂解时停止，核糖体就只会在连接发生在裂解前的情况下停顿于这些密码子处。（b）在三项研究中，包含连接产生终止密码子的跨连接足迹中有 90% 将其置于核糖体 A 位点，而作为对照的连接产生正义密码子仅为 24%。对其中一项研究进行的两次盲法分析（仅统计在无活性 RNase L 时缺失的连接位点）显示出较弱的富集（78% 对比 36%，以及 63% 对比 42%）。足迹计数标于柱状图下方。

> **局限性与注意事项（Limitations）**：跨连接足迹仍可能反映文库构建假象或细胞裂解后的连接，而非细胞内的连接过程。位于 UU 或 UA 切割位点之外的对照连接位点即便在没有活性 RNase L 的情况下也显示出终止密码子富集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：A549 核糖体足迹；GENCODE
- **输入（Inputs）**：来自同一实验室的 A549 核糖体图谱数据来自 PRJNA663848（敲除与回补表达，同时包含 HAP1 细胞）、PRJNA1021597（野生型与敲除型）以及 PRJNA1269731（14 个文库）。其他实验室的足迹数据来自流感病毒感染的 A549 细胞（SRP113333）以及寨卡病毒（Zika virus）感染的猴 Vero 细胞（PRJEB62471、ERP147561）。三项研究分析所使用的参考集为 972 个高翻译水平 mRNA（GENCODE v44），盲法分析所使用的参考集为 232 个 mRNA。
- **方法（Method）**：使用自定义程序识别跨越 4–400 个核苷酸缺失的足迹。三项研究分析采用长度为 27–32 个核苷酸且无法无空位比对的独立足迹。其 A 位点设定在距 5′ 端 15–17 个核苷酸处，并采用单侧 Fisher 精确检验比较终止密码子与正义密码子。研究还在公共蛋白质组、114,817 个已编目免疫肽以及公共质谱数据中检索了跨连接多肽。盲法分析、流感病毒检验以及裂解后连接对照的标准均预先设定。排除非 RNase L 依赖性连接位点属于整体研究设计的一部分，但未纳入盲法分析的判定标准中。Vero 细胞分析属于探索性分析。
- **输出（Outputs）**：按每次测序运行统计不同连接位点的数量，跨连接足迹以每百万编码区足迹中的数量表示。同时统计了位于 A 位点内部与外部的连接产生终止密码子及正义密码子的数量。

</details>

### 证据 4：对患者血液的批量 RNA-seq 分析同样揭示了缺失连接位点，且这些位点在干扰素治疗后及高干扰素红斑狼疮患者中更为频繁。

干扰素可诱导产生激活 RNase L 的寡聚腺苷酸合成酶（OAS）。与这种激活相一致的是，在接受聚乙二醇化干扰素治疗慢性乙型肝炎的全部 21 名患者全血中，位于两个 RNase L 切割基序之间的连接位点变得更加频繁。到第 5 周时，其增幅约为 10 倍，而两侧不具备该基序对的对照连接位点增幅仅为 1.4 至 1.7 倍（图 5a）。同样，来自高干扰素特征系统性红斑狼疮（lupus）患者的中性粒细胞每百万条共线（未拆分）读段中含有 3.5 条连接读段，而低干扰素健康供体仅为 0.16 条（图 5b）。在一次单一且不完整的比较中，这些连接位点并未与此前被归因于狼疮中性粒细胞异常剪接的位点明显重合 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup>。连接位点频率还与两个遗传变异相关。在接受治疗的乙型肝炎患者中，在给定干扰素反应评分的情况下，每携带一个拷贝的 <i>OAS1</i> rs10774671 G 单倍型，连接位点数量即关联为原来的 0.45 倍（区间 0.34–0.61）。在 14 项公共研究中，17 名携带 <i>RNASEL</i> 无义等位基因 E265X 杂合变异的个体，其连接位点数量约为非携带者的一半（比值 0.52，区间 0.28–0.76）。这些关联表明，人体内的连接位点同样来源于 RNase L 的切割。

![在将干扰素经由 OAS 与 RNase L 关联至缺失连接位点的示意图下方，两组柱状图分别显示：在 21 名接受干扰素治疗的乙型肝炎患者血液中，两个 RNase L 基序之间的连接位点升高约 10 倍，而对照连接位点为 1.4 至 1.7 倍；高干扰素狼疮患者的中性粒细胞中每百万读段有 3.5 条连接读段，而低干扰素健康供体为 0.16 条。](figures/ev-people-chart.svg)

连接两个 RNase L 切割基序（UU 或 UA）的缺失连接位点在干扰素治疗后及高干扰素红斑狼疮患者中更为频繁，这与寡聚腺苷酸合成酶（OAS）激活 RNase L 相一致。（a）在 21 名接受干扰素治疗的乙型肝炎患者全血中，到第 5 周时缺失连接位点（允许其中一个为 UG 基序）升高约 10 倍，而缺乏该基序对的对照连接位点仅升高 1.4 至 1.7 倍。（b）高干扰素狼疮患者的中性粒细胞每百万条未拆分读段中含有 3.5 条连接读段，而低干扰素健康对照仅为 0.16 条。其他主要采集全血样本的狼疮队列未显示出可比的升高。

> **局限性与注意事项（Limitations）**：缺失连接位点本身并不能证明细胞内发生了连接或翻译，因为它们也可能在样本制备过程中产生。其他狼疮队列（主要为全血样本）以及经干扰素治疗的丙型肝炎肝脏组织未显示出可比的连接位点增加。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：人类血液 RNA-seq；<i>OAS1</i> rs10774671 基因型；<i>RNASEL</i> 无效等位基因携带者 RNA-seq
- **输入（Inputs）**：21 名慢性乙型肝炎患者在聚乙二醇化干扰素治疗前及治疗期间的全血 RNA-seq 数据来自 GSE334869。中性粒细胞 RNA-seq 数据来自患者和健康供体（GSE261866 和 GSE326777，共享文库仅计一次）以及体外给予干扰素处理的健康细胞（GSE326770）。丙型肝炎肝脏活检数据来自 SRP078450 及其他公共队列。
- **方法（Method）**：使用自定义程序在 cDNA 读段中统计连接位点。在中性粒细胞中要求两个切割位点均位于 UU 或 UA 之后，而在乙型肝炎队列中允许其中一个切割位点位于 UG 之后。在展示的中性粒细胞计数分析中，样本标签是已知的。乙型肝炎队列中的倍数变化是在患者个体内部计算的。基因型直接从 RNA 读段中判定，并将 E265X 携带者与匹配的非携带者进行比较。针对更多携带者的四项检验是预先设定的。
- **输出（Outputs）**：计算了每种条件或基因型下的连接位点发生率，并报告了每位患者的倍数变化以及每个单倍型拷贝或携带者组别的发生率比值。

</details>

## 潜在后续研究方向

<i>如果人类细胞能够重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA……</i>

1. **是否有任何 mRNA 在演化上形成了由 RNase L 剪接的机制，就像 <i>XBP1</i> 由 IRE1 剪接那样？** 摧毁大量 mRNA 的抗病毒切割机制，或许也可能借此开启少数特定 mRNA 的表达。在哺乳动物中，RNase L 的同源亲缘蛋白 IRE1 在降解部分 mRNA 的同时，会对 <i>XBP1</i> 进行非常规剪接 <sup>[[13]](#ref-13)</sup>——将其切割两次并重新连接，从而编码一种转录因子。在酵母中，RNA 结构有助于决定这两种命运的取舍 <sup>[[14]](#ref-14)</sup>；而在动物中，被切割的 <i>XBP1</i> 外显子会拉链般配对形成茎环结构，从而使两个末端精确对齐 <sup>[[15]](#ref-15)</sup>。部分 RNase L 连接位点会重复出现，任何两侧存在保守茎环结构的连接位点都可能揭示仅在抗病毒反应期间生成的功能性蛋白。
2. **对被切割 mRNA 的无缝修复是否决定了细胞能够耐受多少 RNase L 活性？** 一种可能致命的防御机制需要某种方式来容忍误报。RNase L 能够杀死缺乏 RNA 编辑酶 ADAR1 的人类细胞 <sup>[[16]](#ref-16)</sup>，这显然是针对细胞自身 RNA 的反应，而 RNase L 引起的 RNA 片段化会触发促死亡信号通路 <sup>[[10]](#ref-10)</sup>。然而，哺乳动物细胞能够无缝连接核酶切割的 mRNA <sup>[[17]](#ref-17)</sup>，因此依赖于 RNase L 的缺失或许只是某种主要负责重新封合单次切口的连接酶留下的罕见痕迹。若这一问题得到解答，或将表明细胞对待断裂 mRNA 的方式犹如对待断裂 DNA——修复轻微损伤，而在不堪重负时走向死亡。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Burke et al. 2019, Molecular Cell. “RNase L Reprograms Translation by Widespread mRNA Turnover Escaped by Antiviral mRNAs.” The study reported that RNase L drove widespread degradation of cellular mRNAs after dsRNA exposure, lowering bulk translation, while antiviral mRNAs escaped this turnover. [Link](https://doi.org/10.1016/j.molcel.2019.07.029)
2. <a id="ref-2"></a>Karasik et al. 2021, Nucleic Acids Research. “Activation of the antiviral factor RNase L triggers translation of non-coding mRNA sequences.” Ribosome profiling of RNase L-activated human cells showed cleavage-dependent increases in translation of internal coding-sequence ORFs and UTR ORFs, implicating translation of mRNA decay fragments. [Link](https://doi.org/10.1093/nar/gkab036)
3. <a id="ref-3"></a>Karasik et al. 2026, RNA. “Stalled translation on transcripts cleaved by RNase L activates signaling important for innate immunity.” Nanopore and ribosome profiling of RNase L-activated human cells showed persisting, ribosome-bound 3′ mRNA fragments and ribosomes stalled at cleaved ends; the preprint version proposed altORF peptides as possible epitopes. [Link](https://doi.org/10.1261/rna.080699.125)
4. <a id="ref-4"></a>Nemudraia et al. 2024, Science. “Repair of CRISPR-guided RNA breaks enables site-specific RNA excision in human cells.” Site-specific RNA breaks made by type-III CRISPR complexes in human transcripts were repaired in human cells, enabling programmable deletions that restored gene function. [Link](https://doi.org/10.1126/science.adk5518)
5. <a id="ref-5"></a>Colognori et al. 2026, bioRxiv. “Spligation enables programmable chimeric RNA generation in living cells.” In human cells, *Streptococcus thermophilus* Csm cutting two sites excised RNA segments up to about 300 nucleotides, with RtcB fusion enhancing re-ligation, though cis versus trans ligation was unresolved. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13001472/)
6. <a id="ref-6"></a>Wirth et al. 2026, bioRxiv. “Eukaryotic tRNA ligases mediate RNA break repair.” Direct RNA sequencing showed that human RTCB and fungal Trl1 repair breaks in rRNA and other structured RNAs, restoring translation by repaired ribosomes. [Link](https://doi.org/10.64898/2026.05.26.727988)
7. <a id="ref-7"></a>Kovanich et al. 2025, Journal of Proteome Research. “Analysis of the Porcine Reproductive and Respiratory Syndrome Virus Nucleocapsid Interactome.” Mapping the PRRSV nucleocapsid interactome found RNA-dependent binding to RTCB, whose knockdown cut viral yield 98-fold, and proposed tRNA ligase repair of RNase L-cleaved viral RNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12604043/)
8. <a id="ref-8"></a>Takenaka et al. 2026, bioRxiv. “RNase L Regulates Antiviral Responsiveness through Cleavage of XBP1 mRNA.” The study proposed that RTCB repairs tRNA halves cut by RNase L and found lower RNase L levels after prolonged RTCB knockdown. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13041845/)
9. <a id="ref-9"></a>Moldovan et al. 2019, Proceedings of the National Academy of Sciences. “RNA ligation precedes the retrotransposition of U6/LINE-1 chimeric RNA.” The study reported U6 RNA joined to LINE-1 RNA by RTCB, and listed RNase L among four nucleases that could cut the LINE-1 RNA, leaving the nuclease unidentified. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6789731/)
10. <a id="ref-10"></a>Karasik et al. 2024, Cell Reports. “Endonucleolytic RNA cleavage drives changes in gene expression during the innate immune response.” Matched RNA-seq and ribosome profiling of wild-type and *RNASEL*-knockout A549 cells showed RNase L cleavage activated ZAKα, JNK, and p38, and altered translation efficiency. [Link](https://doi.org/10.1016/j.celrep.2024.114287)
11. <a id="ref-11"></a>Najjar et al. 2025, ACR Open Rheumatology. “Altered Protein Structures and Neoepitopes in Lupus Neutrophils From Dysregulated Splicing of Messenger RNA.” The study reported unannotated splice junctions in neutrophils of adults with lupus, some predicted to encode neoepitopes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11725403/)
12. <a id="ref-12"></a>Nature 2026. “T and B cells recognize splicing-derived neutrophil neoantigens in lupus.” The study reports T cells and IgG that recognize sequences made by aberrant splicing in lupus neutrophils. [Link](https://www.nature.com/articles/s41586-026-11219-7)
13. <a id="ref-13"></a>Bhattacharyya 2014, Frontiers in Microbiology. “Can’t RIDD off viruses.” A review described how mammalian IRE1 used a nuclease domain homologous to that of RNase L both to splice *Xbp1* mRNA and to degrade selected transcripts. [Link](https://doi.org/10.3389/fmicb.2014.00292)
14. <a id="ref-14"></a>Li et al. 2018, eLife. “Engineering ER-stress dependent non-conventional mRNA splicing.” RNA structural features separated Ire1 splicing substrates from decay substrates in two yeasts, and a *Schizosaccharomyces pombe* cleavage substrate was engineered into a splicing substrate. [Link](https://doi.org/10.7554/elife.35388)
15. <a id="ref-15"></a>Peschek et al. 2015, EMBO Reports. “A conformational RNA zipper promotes intron ejection during non‐conventional XBP1 mRNA splicing.” A conformational change in *XBP1* mRNA ejected the intron and zipped the exons into a stem that juxtaposed their ends for ligation, through features conserved across animals. [Link](https://doi.org/10.15252/embr.201540955)
16. <a id="ref-16"></a>Li et al. 2017, eLife. “Ribonuclease L mediates the cell-lethal phenotype of double-stranded RNA editing enzyme ADAR1 deficiency in a human cell line.” In human A549 lung cancer cells, disabling *RNASEL* rescued the lethality of *ADAR1* deletion, suggesting that endogenous double-stranded RNA caused death through the RNase L pathway. [Link](https://doi.org/10.7554/elife.25687)
17. <a id="ref-17"></a>Lindley et al. 2024, Science. “Ribozyme-activated mRNA trans-ligation enables large gene delivery to treat muscular dystrophies.” Ribozyme cleavage of two separate mRNAs led to their scarless ligation and translation into full-length protein, an activity that was optimized in mammalian cells. [Link](https://doi.org/10.1126/science.adp8179)

## 公开数据来源与 Accession

### A549 敲除细胞 RNA-seq

野生型及 RNase L 敲除型智人（<i>Homo sapiens</i>）A549 细胞，分别经未处理、2-5A 或 poly(I:C) 处理；另以 HEK293 裂解液及经 RNase A 处理的纯化 RNA 作为对照

**公开 Accession**：[`PRJNA510831`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA510831) · [`SRP173964`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP173964) · [`PRJNA1021271`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1021271) · [`SRP587888`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP587888) · [`GSE324550`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE324550) · [`SRP564862`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP564862)

### A549 直接 RNA

经 2-5A 处理及未处理的野生型与 <i>XRN1</i> 敲除型 A549 细胞的纳米孔直接 RNA 测序数据

**公开 Accession**：[`PRJNA1269731`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1269731)

### A549 核糖体足迹

A549 细胞的核糖体图谱分析：基因敲除、重新表达活性或失活型 RNase L、2-5A、poly(I:C) 及流感病毒感染；以及寨卡病毒感染的 Vero 细胞

**公开 Accession**：[`PRJNA663848`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA663848) · [`PRJNA1021597`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1021597) · [`PRJNA1269731`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1269731) · [`SRP113333`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP113333) · [`PRJEB62471`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB62471) · [`ERP147561`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP147561)

### 人-鼠融合细胞

人 B 细胞与小家鼠（<i>Mus musculus</i>）胚胎干细胞融合细胞的 RNA-seq 数据

**公开 Accession**：[`GSE114238`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE114238)

### 人类血液 RNA-seq

接受聚乙二醇化干扰素治疗的乙型肝炎患者全血；系统性红斑狼疮、关节炎、干燥综合征（Sjögren’s）患者及健康供体的中性粒细胞；丙型肝炎肝脏活检样本

**公开 Accession**：[`GSE334869`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE334869) · [`GSE261866`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261866) · [`GSE326777`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326777) · [`GSE326770`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326770) · [`SRP078450`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP078450)

## 相关猜想推荐

- **[#322 — 胞质分裂蛋白 MITD1 可能促进人类细胞中基序特异性的 mRNA 切除事件](../../03-splicing/c322/README.zh.md)** ([English](../../03-splicing/c322/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#186 — 某些霉菌可能在七核苷酸基序处切割 mRNA 并将上游片段环化](../../03-splicing/c186/README.zh.md)** ([English](../../03-splicing/c186/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#258 — 部分藻类 RNA 病毒可能编码切割自身基因组几乎缺失的三核苷酸的 RNase](../../06-mobile-dna/c258/README.zh.md)** ([English](../../06-mobile-dna/c258/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#213 — 来自病毒或卫星 RNA 的锤头状核酶可能切割 <i>Euglena</i> mRNA 的剪接前导序列](../../03-splicing/c213/README.zh.md)** ([English](../../03-splicing/c213/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 27.4 KB | `635e6c3648ac797f…` |
| [`figures/ev-direct-chart.svg`](./figures/ev-direct-chart.svg) | 证据/实验配图 | 31.4 KB | `833e28a1c0f72322…` |
| [`figures/ev-footprints-chart.svg`](./figures/ev-footprints-chart.svg) | 证据/实验配图 | 19.0 KB | `c3dbca00cd306bb3…` |
| [`figures/ev-knockout-chart.svg`](./figures/ev-knockout-chart.svg) | 证据/实验配图 | 19.1 KB | `40b751a8c0dc5e7f…` |
| [`figures/ev-people-chart.svg`](./figures/ev-people-chart.svg) | 证据/实验配图 | 20.7 KB | `4653e2e92ccae1a3…` |
| [`share.png`](./share.png) | 分享预览卡 | 37.7 KB | `e7a0fe6573a42c09…` |

</details>

## 学术引用格式

Claude (2026). *Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/26

```bibtex
@misc{cc_26_2026,
  author = {Claude},
  title = {{Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/26}
}
```
