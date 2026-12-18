[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/5)

# 猜想 #5：定鞭藻 <i>Emiliania huxleyi</i> 的基因可能主要在正义链上携带一种修饰碱基

<sub>英文原题：Genes of the alga *Emiliania huxleyi* may carry a modified base mainly on their sense strand</sub>

> **正义链 DNA 修饰标记** — PacBio 读长中的长插入错误表明，测序聚合酶会在天然 <i>Emiliania</i> DNA 正义链的 C-T 位点处停滞，但在 cDNA 拷贝中却很少发生。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#5`（`c005`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | DNA 修饰 |
| **数据模态** | 植物与藻类, 基因与 RNA, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 8 个数据来源（34 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Modified bases · Algae · Epigenetics · Genomics · strand asymmetry · long-read sequencing · Emiliania huxleyi (haptophyte alga); dinoflagellates and Euglena compared</sub>

## 成立意义

一个基因的两条 DNA 链承担着不同的功能：模板链被转录，而正义链则不。然而，大多数已知的 DNA 化学修饰标记（如 CG 甲基化）都同时存在于两条链上。如果该猜想成立，那么这里提出的标记——一种不同于常规甲基胞嘧啶的修饰碱基——在定鞭藻 <i>Emiliania huxleyi</i> 中则主要位于正义链上。在其中一个样本中，归因于该标记的测序错误在正义（编码）链上的发生频率约为模板链上的 24 倍。因此，基因的编码链与模板链不仅在功能上不同，在化学组成上也可能存在差异。

## 摘要

一种已知的修饰标记——羟甲基胞嘧啶，在哺乳动物大脑中略微偏向正义链 <sup>[[1]](#ref-1)</sup>；此外，在 <i>Trypanosoma</i> 中曾有链偏向性标记的报道 <sup>[[2]](#ref-2)</sup>，而在 <i>Plasmodium</i> 中对此仍存在争议 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。公开的 <i>Emiliania huxleyi</i>（现名 <i>Gephyrocapsa huxleyi</i>）天然（未扩增）DNA 的 PacBio 读长在长链富 A 插入错误中揭示了强得多的链偏向性（图 1a）。在一个样本中，外显子 C-T 二核苷酸在正义（编码）链上的此类插入数量约为模板链上的 24 倍（每 100,000 个位点中分别为 157 次与 6.6 次；图 1b）。这些插入被解释为测序聚合酶发生停滞所致，该聚合酶对修饰碱基十分敏感 <sup>[[5]](#ref-5)</sup>。而缺乏此类修饰碱基的扩增 cDNA 仅保留了不到 1% 的正义链过量信号。作为修饰胞嘧啶的标志之一，亚硫酸氢盐抗性在 CTT 和 CTC 位点同样偏向正义链，并且测序聚合酶停滞在抗亚硫酸氢盐的 CTT 位点频繁出现，而在常规甲基化的 CG 位点则十分罕见。因此，<i>Emiliania</i> 基因正义链上的 C-T 位点可能被一种尚未鉴定的修饰碱基所标记，该碱基会引起测序聚合酶停滞（图 1a）。

## 概览主图

![DNA 示意图将双链上的 CG 甲基化与在 Emiliania 基因正义链 C-T 位点提出的一种未知修饰标记进行对比，该标记会使测序聚合酶停滞并在读长中留下富 A 插入；图下方为柱状图，显示正义链上的插入远多于模板链，且抗亚硫酸氢盐 CTT 位点处的停滞远多于甲基化 CG 位点。](figure.svg)

定鞭藻 <i>Emiliania huxleyi</i> 的基因可能在正义链 C-T 二核苷酸处携带一种尚未鉴定的修饰碱基。(a) CG 甲基化（Me）同时标记两条链，而所提出的碱基则主要位于正义（上）链并使测序聚合酶停滞，从而在 PacBio 读长中产生富 A 插入；否则聚合酶将顺利通过（白色椭圆）。虚线轮廓表示推测的特征。(b) 在一个未扩增 DNA 样本中，每 100,000 个外显子 C-T 位点上，正义链有 157 次富 A 插入（至少 20 个核苷酸），而作为对照的模板链仅有 6.6 次；n 表示插入次数。(c) 由插入推断出的聚合酶停滞与 CTT 位点的亚硫酸氢盐抗性（修饰胞嘧啶的标志）相伴出现，但在 CG 位点则不然。抗亚硫酸氢盐 CTT 位点（推测携带该标记；在 20–50% 的读长中未被转换）每 1,000 次聚合酶通过产生了 293 次停滞，而极少抗转换的 CTT 位点（0–2%）仅产生 8 次。同样抵抗亚硫酸氢盐转换、用作常规甲基胞嘧啶对照的甲基化 CG 位点仅产生 2 次停滞。

## 计算证据

### 证据 1：天然 <i>Emiliania</i> DNA 的 PacBio 读长在基因正义链 C-T 位点处显示出过量的富 A 插入，而这种过量在 cDNA 拷贝中几乎完全消失。

部分 PacBio 读长包含长度达 20 个或更多核苷酸的富 A 插入，这被解释为测序聚合酶在被拷贝链上发生了停滞。在一个天然 DNA 样本中，外显子 C-T 位点在正义链上产生了 303 次此类插入，而在模板（转录）链上仅产生 10 次（图 2a）。当在相同的七核苷酸序列上下文（7-mer）下比较两条链时，这种偏向性依然存在，说明它并非局部序列造成的人为假象。当统计任意碱基组成的所有长插入时，该偏向性也同样存在（在基因组比对中为 24 倍，而在转录本比对中为 2.5 倍，因为在转录本比对中内含子会模拟插入），并且在第二个分离株中再次出现。如果这些插入是由某种修饰碱基引起的，那么仅保留序列信息的扩增拷贝中就应该缺失这些插入。因此，研究者将天然读长与来自同一藻株的扩增 cDNA 读长进行了比较。在两个文库共同覆盖的 162 个转录本中，天然正义链共出现 62 次富 A 插入，而按 cDNA 发生率计算的预期值仅为 1.2 次（图 2b）。在另一项基于同一台测序仪对两个文库进行测序的独立比较中，cDNA 仅保留了 0.7% 的正义链过量信号（95% 区间为 −0.1% 至 1.5%）。这些结果指向了天然 DNA 所具有而扩增拷贝所缺乏的某种特性。

![天然正义链的高柱（分别为 303 次和 62 次插入）旁是几乎平齐的对照柱——模板链（10 次）和 cDNA（预期 1.2 次）。除 cDNA 外，每个柱形上都绘有其 C-T 位点的示意图。](figures/ev-pacbio-chart.svg)

天然（未扩增）<i>Emiliania</i> DNA 的 PacBio 读长显示出富 A 插入（至少 20 个核苷酸）的正义链过量现象，这被解释为测序聚合酶的停滞。(a) 在一个样本中，外显子 C-T 二核苷酸在正义链上产生了 303 次插入，而在对照模板链上仅有 10 次。(b) 这种过量在 PCR 扩增的 cDNA 中几乎消失；cDNA 作为对照保留了序列信息，但应缺失被认为导致停滞的修饰碱基。在两个文库共同覆盖的 162 个转录本中，天然正义链产生了 62 次插入，而按 cDNA 发生率计算的预期值为 1.2 次（虚线柱）。

> **局限性与注意事项（Limitations）**：扩增拷贝同样会缺失的转录相关 DNA 损伤 <sup>[[6]](#ref-6)</sup> 也可能模拟修饰碱基。在藻类 <i>Euglena</i> 中，类似的正义链偏向性在一个标注为已扩增的测序运行中依然存在，尽管其读长特征并不支持其经过了 PCR 扩增。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Emiliania</i> 天然 PacBio 读长；<i>Emiliania</i> cDNA 读长；<i>Emiliania</i> 转录本参考序列
- **输入（Inputs）**：<i>Emiliania</i> 藻株 AWI1516 的 PacBio 子读长，来自天然 DNA（Sequel 平台，SRR19374714）和 Iso-Seq cDNA（RS II 平台，SRR17239081、SRR17239053；研究编号 SRP350908）。用于同平台仪器比较的同一藻株天然 DNA（SRR19374713）和 cDNA（SRR17239044、SRR17239045、SRR17239054）的额外 Sequel 子读长。第二个分离株 RCC1216 的 PacBio 读长（SRR28760032）。来自另一藻株的全长 cDNA 转录本参考序列（SRR13590470），其 poly(A) 尾和最长开放阅读框用于界定正义链。
- **方法（Method）**：使用 minimap2 对读长进行比对，将具有反义序列的读长视作正义链的拷贝。通过自编程序统计紧邻与 C 配对的 G 之前的 20–200 个核苷酸的插入（排除重复区域和比对末端）。基于另一组独立比对进行的计数提供了外显子插入率及 162 个转录本的比较结果。cDNA 中的插入率按天然 DNA 的 7-mer 频率进行加权，并计算了泊松（Poisson）区间和自举（bootstrap）区间。预设阈值为：天然样本存在至少 3 倍偏向性、cDNA 保留率至多为 15%，以及模板链插入率至多为 cDNA 插入率的 1.5 倍。富 A 过滤条件（至少含 50% 的 A）为事后（post hoc）设定。
- **输出（Outputs）**：每条链每 100,000 个位点的插入次数、正义链与模板链的比值，以及 cDNA 中保留的过量比例及其 95% 区间。

</details>

### 证据 2：在 <i>Emiliania</i> 的亚硫酸氢盐测序读长中，CTT 和 CTC 中的胞嘧啶在正义链上更常抵抗转换，且抗性 CTT 位点具有更多的 PacBio 插入。

此前一项针对 <i>Emiliania</i>（以其现行名称 <i>Gephyrocapsa huxleyi</i> 开展）的亚硫酸氢盐测序研究发现，CHH 位点（H 代表 A、C 或 T）的甲基化率仅为 0.4–0.6%，并认为其可忽略不计 <sup>[[7]](#ref-7)</sup>。然而，当研究者在来自两个亚克隆的三次测序运行中分别统计两条链上的抗转换胞嘧啶时，在基因前 900 个核苷酸之后显现出了明显的链偏向性。在 CTT 位点，正义链每 1,000 个胞嘧啶中有 7.8–15.6 个抵抗了转换，而模板链仅为 2.5–4.1 个。CTC 位点表现出类似的偏向性，而其他 CHH 序列上下文在两条链之间差异甚微。这些抗转换胞嘧啶倾向于在两个亚克隆中位于相同的位点；出人意料的是，它们富集于推断的核小体内部（中心往后约 35 个核苷酸处），而非连接区（linker），而在多种真核生物中 CG 甲基化通常聚集在连接区 <sup>[[8]](#ref-8)</sup>。由另一组 PacBio 插入计数推断出的聚合酶停滞，在抗转换比例更高的位点处也更为频繁。在 20–50% 的读长中抵抗转换的 CTT 位点每 1,000 次聚合酶通过产生了 293 次停滞，而在 0–2% 的读长中抵抗转换的位点仅产生 8 次（图 1c）。甲基化的 CG 位点尽管同样抵抗转换，但每 1,000 次通过仅产生 2 次停滞（图 1c）。因此，停滞现象在 CTT 位点伴随亚硫酸氢盐抗性出现，但在 CG 位点却没有，这不支持常规甲基胞嘧啶是其成因。

> **局限性与注意事项（Limitations）**：仅凭亚硫酸氢盐抗性无法区分一种新碱基与已知修饰 <sup>[[9]](#ref-9)</sup> 或 DNA 损伤。此外，亚硫酸氢盐抗性所提示的修饰碱基数量仅为基于不同 DNA 分子测得的聚合酶停滞所推断数量的三分之一到一半。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：亚硫酸氢盐测序读长；<i>Emiliania</i> 天然 PacBio 读长
- **输入（Inputs）**：来自两个 <i>Emiliania</i> 亚克隆的三次亚硫酸氢盐测序运行（SRR847299、SRR22069859、SRR22069864）、天然 PacBio 子读长（SRR19374714、SRR19374713）以及推断的核小体中心位置。
- **方法（Method）**：在基因前 900 个核苷酸之后的区域，按链和序列上下文（CTT、CTC 或其他 CHH）统计抵抗转换的胞嘧啶。比较了两个亚克隆之间的抗性位点，并将其定位到相对于核小体中心的距离上。随后按位点的抗性比例分组，并在各组间比较 PacBio 停滞率，以甲基化 CG 位点作为对照。
- **输出（Outputs）**：按链、序列上下文及距核小体中心距离统计的抗转换频率，以及各组位点的聚合酶停滞率。

</details>

### 证据 3：在纳米孔测序读长中，抗亚硫酸氢盐位点处的过量错误在三项分析中的一项里也偏向正义链，而在另一项中偏向较弱。

由于修饰碱基会在纳米孔测序中引起碱基识别错误（basecalling errors），研究者在两个 <i>Emiliania</i> 藻株（一个分离株及其突变衍生株）中统计了抗亚硫酸氢盐胞嘧啶（即该标记的推定位置）处的此类错误。具有相同七核苷酸序列上下文（7-mer）的非抗性胞嘧啶作为局部序列对照。在一项分析中，正义链上的抗性位点每读取 1,000 个胞嘧啶产生 138 次错误，而对照位点为 52 次（图 3a）。在模板链上，这一差距较小（每 1,000 个位点分别为 109 次与 82 次错误）。因此，抗性位点处的过量错误在正义链上更大，每 1,000 个位点高出 59 次错误（区间为 25–88；图 3b）。在这项分析中，纳米孔错误所偏向的链与 PacBio 插入及亚硫酸氢盐抗性一致。

![在抗亚硫酸氢盐位点，纳米孔错误柱状图高出其对照的幅度在正义链 C 处比在其互补模板链碱基处更大，但这种偏向性在分析 3 中较弱。分析 2 使用了其他位点。](figures/ev-nanopore-chart.svg)

<i>Emiliania</i> 中抗亚硫酸氢盐（推定被修饰）胞嘧啶处的过量纳米孔错误在两项分析中的一项里偏向正义链，在另一项中偏向较弱。(a) 括号标示出相对于对照的过量部分，对照为具有相同七核苷酸序列上下文的非抗性胞嘧啶。在正义链读长中，抗性位点与对照位点每 1,000 个碱基分别有 138 次和 52 次错误；而在相同位点的模板链读长（与该 C 互补的碱基处）中，分别为 109 次和 82 次。(b) 散点显示正义链过量减去模板链过量的差值：在分析 1 中为 59（区间 25–88），而在分析 3 中为 22（区间 8–35），分析 3 的预期值至少为 30（虚线）。分析 2 使用了其他位点。

> **局限性与注意事项（Limitations）**：这些过量错误可能源自甲基胞嘧啶，而非所提出的碱基。模板链也可能携带一定修饰，因为在三项估计中的两项里，模板链的 PacBio 插入率约为 cDNA 拷贝的两倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：纳米孔测序读长；亚硫酸氢盐测序读长
- **输入（Inputs）**：两个相关 <i>Emiliania</i> 藻株的纳米孔读长（ERR17172024、ERR17172025），以及用于第三项分析的对应未过滤测序运行数据（ERR15563502、ERR15563503）。抗亚硫酸氢盐位点以及具有相同 7-mer 的非抗性位点的位置。
- **方法（Method）**：在每条链上，用抗性位点 C 处的错误率减去匹配的 7-mer 非抗性位点 C 处的错误率，然后估算两条链之间该过量错误率的差值及其区间。
- **输出（Outputs）**：按链和位点类别划分的错误率，以及链间差值及其区间。

</details>

### 证据 4：PacBio 与亚硫酸氢盐测序读长在一些甲藻中揭示出较弱或可能不同的正义链信号，而 <i>Emiliania</i> 的四个定鞭藻近缘种未显示出明确信号。

在一项针对单次通过读长的分析中，<i>Emiliania</i> 的三个定鞭藻近缘种均未显示出其正义链 C-T 信号。第四个近缘种 <i>Gephyrocapsa oceanica</i> 在一项基于 Illumina 片段起始位置的间接检测中几乎未显示信号或完全无信号，不过该检测即使在 <i>Emiliania</i> 中也并非总是呈阳性。然而，在一些远缘藻类中，由 PacBio 插入推断出的聚合酶停滞确实偏向正义链。<i>Euglena</i> 在基因组比对的 CTT 位点上显示出 16 倍的偏向性，另外两项分析在方向上也与此一致。甲藻 <i>Prorocentrum</i> 显示出 1.9 至 11 倍的偏向性，且与 <i>Emiliania</i> 相似，在 C 之前为 T 的位点上停滞最少。相比之下，在另外四种甲藻中，恰好是这种序列上下文（TCT）给出了最强的 PacBio 或亚硫酸氢盐信号。在其中一种甲藻 <i>Durusdinium</i> 中，生活在三种珊瑚基因型及其幼体内的共生体在全部 18 次测序运行中都表现出 TCT 位点亚硫酸氢盐抗性的正义链偏向。部分珊瑚共生藻株系具有一种天然失活的糖基转移酶基因，该酶是合成这种修饰标记的候选酶。其中两个此类株系（包括 <i>Durusdinium</i> 的一个株系）缺乏该偏向性，第三个株系则尚无定论。总体而言，一些远缘藻类也表现出正义链信号，但 TCT 处的信号可能反映了另一种不同的修饰标记。

> **局限性与注意事项（Limitations）**：修饰的胸腺嘧啶 <sup>[[10]](#ref-10),[[11]](#ref-11)</sup> 也可能解释这些信号，因为仅凭 PacBio 插入无法将该 C 与相邻的 T 区分开来。当统计所有插入（包括由内含子引起的虚假插入）时，<i>Euglena</i> 的正义链偏向性即消失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：甲藻 PacBio 读长；<i>Euglena</i> PacBio 读长；亚硫酸氢盐测序读长
- **输入（Inputs）**：对于定鞭藻，<i>Chrysotila</i>（DRR1071488）、<i>Ochrosphaera</i>（DRR670775）和 <i>Diacronema</i>（SRR14361550）的单次通过读长，以及 <i>G. oceanica</i> 和 <i>Emiliania</i> 的 Illumina 读长（SRP192127）。对于 <i>Euglena gracilis</i>，天然 DNA 读长（DRR669947）、标注为已扩增的 DNA 读长（ERR2661860）和 cDNA 读长（SRR22800948），以及参考转录本（SRR30560968）。对于甲藻，<i>Prorocentrum cordatum</i>（ERR9991647）、<i>Polarella</i>（ERR3569104）、<i>Cladocopium goreaui</i>（ERR10032843）和 <i>S. microadriaticum</i>（SRR12273196）的天然 PacBio 读长；<i>Karlodinium</i>（SRR29211310）和 <i>Polarella</i>（ERR3569119）的对照 cDNA；<i>Durusdinium</i>（SRP420661、SRP404913、SRP376827）、<i>Cladocopium</i>（SRP404913、SRP376827）、<i>S. microadriaticum</i> 和 <i>Breviolum</i>（SRR6123443）的亚硫酸氢盐读长；以及 <i>Breviolum</i> 的 Hi-C 读长（PRJNA644604）。
- **方法（Method）**：间接检测在基因后段查找 <i>Emiliania</i> 基序处正义链上 Illumina 片段起始位置的缺失。在 <i>Euglena</i> 和 <i>Prorocentrum</i> 中，分别在基因组比对和转录本比对（采用 7-mer 匹配的 cDNA 对照）中统计每条链上的插入次数。具有 TCT 基序的四种甲藻为 <i>Polarella</i> 以及珊瑚共生藻 <i>Cladocopium</i>、<i>Breviolum</i> 和 <i>Durusdinium</i>。比较了具有完整糖基转移酶基因与该基因失活的共生藻株系在每条链上的亚硫酸氢盐抗性。
- **输出（Outputs）**：各物种的链间比值与偏好基序、按链和基因型划分的亚硫酸氢盐抗性，以及片段起始位置的缺失情况。

</details>

## 潜在后续研究方向

<i>如果一种尚未鉴定的修饰碱基标记了定鞭藻 Emiliania 基因正义链上的 C-T 位点……</i>

1. **该修饰标记是否充当单向屏障，在阻断反义转录的同时放行 mRNA 合成？** 细胞必须限制错误方向的转录，而单链上的修饰标记可以将这种调控直接编码在 DNA 本身之中。只有反义 RNA 才会以正义链为模板进行转录，而该标记似乎正是在正义链上使测序聚合酶发生停滞。正义链上的障碍物可以有选择地终止反义转录：在体外实验中，紫外线损伤仅当位于被读取的那条链上时才会阻断 RNA 聚合酶 II <sup>[[12]](#ref-12)</sup>。对此问题的回答或许能揭示 J 碱基（base J）的方向性对应物——J 碱基是 <i>Leishmania</i> 中有助于终止转录的修饰胸腺嘧啶 <sup>[[13]](#ref-13)</sup>。
2. **究竟是转录引导修饰酶作用于正义链，还是由转录从模板链上擦除标记？** 由转录塑造的修饰标记将为每个基因留下其使用历史的化学记录。该酶可能在转录使正义链处于未配对状态时发挥作用，正如胞苷脱氨酶 AID 在工程化 <i>Escherichia coli</i> 中对那条暴露的单链进行突变一样 <sup>[[14]](#ref-14)</sup>。另一种可能是，两条链起初都被标记，随后模板链上的标记通过转录偶联修复被清除，该机制在人类细胞中负责移除某些阻断转录的损伤 <sup>[[15]](#ref-15)</sup>。区分这两种可能性可以揭示该标记究竟只标注活跃表达的基因，还是在所有未被读取的 DNA 上累积。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Wen et al. 2014, Genome Biology. “Whole-genome analysis of 5-hydroxymethylcytosine and 5-methylcytosine at base resolution in the human brain.” In human and mouse brain, gene-body hmC was slightly but significantly enriched on the sense strand and mC on the antisense strand, scaling with transcription. [Link](https://doi.org/10.1186/gb-2014-15-3-r49)
2. <a id="ref-2"></a>Krasilnikova 2025, thesis, University of Glasgow. “Genomic insights into Trypanosoma brucei and Leishmania major: compartmentalised DNA replication, modified base detection by Nanopore sequencing and nucleotide composition analysis.” Nanopore signs of modified bases were higher around than within *Trypanosoma brucei* genes, on the sense strand only, except at surface-antigen (VSG) genes. [Link](https://theses.gla.ac.uk/85047/3/2025KrasilnikovaPhD.pdf)
3. <a id="ref-3"></a>Ponts et al. 2013, Cell Host & Microbe. “Genome-wide Mapping of DNA Methylation in the Human Malaria Parasite *Plasmodium falciparum*.” Genome-wide mapping in *Plasmodium falciparum* found asymmetric cytosine methylation, hypomethylated core promoters, and intraexonic methylation correlating with transcript levels, with one functional DNA methyltransferase identified. [Link](https://doi.org/10.1016/j.chom.2013.11.007)
4. <a id="ref-4"></a>Hammam et al. 2019, Nucleic Acids Research. “Discovery of a new predominant cytosine DNA modification that is linked to gene expression in malaria parasites.” Biochemical assays of *Plasmodium falciparum* blood stages found methylcytosine at only 0.01–0.05%, below a gene-body-enriched hydroxymethylcytosine-like modification at 0.2–0.4%. [Link](https://doi.org/10.1093/nar/gkz1093)
5. <a id="ref-5"></a>Flusberg et al. 2010, Nature Methods. “Direct detection of DNA methylation during single-molecule, real-time sequencing.” Polymerase kinetics from fluorescence pulse timing in single-molecule real-time sequencing directly detected N6-methyladenine, 5-methylcytosine, and 5-hydroxymethylcytosine in DNA templates. [Link](https://doi.org/10.1038/nmeth.1459)
6. <a id="ref-6"></a>Francino & Ochman 2001, Molecular Biology and Evolution. “Deamination as the Basis of Strand-Asymmetric Evolution in Transcribed *Escherichia coli* Sequences.” Building on the two- to threefold excess of C→T changes on the nontranscribed strand of *Escherichia coli* and *Salmonella* genes, compared substitutions in a transcribed but untranslated *E. coli* region and the adjacent nontranscribed sequence, and attributed the asymmetry to cytosine deamination during transcription. [Link](https://doi.org/10.1093/oxfordjournals.molbev.a003888)
7. <a id="ref-7"></a>Zhang & Read 2026, G3: Genes, Genomes, Genetics. “Integration of DNA methylation and gene expression analysis in *Gephyrocapsa huxleyi* provides insight into genes related to calcification.” Whole-genome bisulfite sequencing of two *Gephyrocapsa huxleyi* strains found CHH methylation of 0.4–0.6%, deemed negligible and not analyzed further, against about 15.5% CpG methylation. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13334186/)
8. <a id="ref-8"></a>Huff & Zilberman 2014, Cell. “Dnmt1-Independent CG Methylation Contributes to Nucleosome Positioning in Diverse Eukaryotes.” Across diverse Dnmt1-lacking eukaryotes, Dnmt5 catalyzed symmetrical CG methylation clustered densely in nucleosome linkers, disfavoring nucleosomes and contributing to nucleosome positioning. [Link](https://doi.org/10.1016/j.cell.2014.01.029)
9. <a id="ref-9"></a>Xue et al. 2019, Nature. “A vitamin-C-derived DNA modification catalysed by an algal TET homologue.” Reported a vitamin-C-derived DNA modification catalyzed by an algal TET homolog. [Link](https://doi.org/10.1038/s41586-019-1160-0)
10. <a id="ref-10"></a>Marinov et al. 2024, Genome Biology. “Genome-wide distribution of 5-hydroxymethyluracil and chromatin accessibility in the *Breviolum minutum* genome.” In *Breviolum minutum*, 5-hydroxymethyluracil was enriched over repeats, especially Maverick elements, often at gene-array boundaries, anticorrelated with accessibility, with no sequence motif. [Link](https://doi.org/10.1186/s13059-024-03261-3)
11. <a id="ref-11"></a>Dooijes et al. 2000, Nucleic Acids Research. “Base J originally found in Kinetoplastida is also a minor constituent of nuclear DNA of *Euglena gracilis*.” Base J, a glucosylated hydroxymethyluracil, made up about 0.2 mole percent of *Euglena gracilis* nuclear DNA and was mostly non-telomeric. [Link](https://doi.org/10.1093/nar/28.16.3017)
12. <a id="ref-12"></a>Donahue et al. 1994, Proceedings of the National Academy of Sciences. “Transcript cleavage by RNA polymerase II arrested by a cyclobutane pyrimidine dimer in the DNA template.” On templates with an adenovirus promoter, a cyclobutane pyrimidine dimer on the transcribed strand strongly blocked RNA polymerase II, whereas one on the nontranscribed strand did not affect transcription. [Link](https://doi.org/10.1073/pnas.91.18.8502)
13. <a id="ref-13"></a>Luenen et al. 2012, Cell. “Glucosylated Hydroxymethyluracil, DNA Base J, Prevents Transcriptional Readthrough in Leishmania.” In *Leishmania*, loss of base J, a glucosylated thymine derivative, from chromosome-internal sites was accompanied by massive readthrough at RNA polymerase II termination sites. [Link](https://doi.org/10.1016/j.cell.2012.07.030)
14. <a id="ref-14"></a>Ramiro et al. 2003, Nature Immunology. “Transcription enhances AID-mediated cytidine deamination by exposing single-stranded DNA on the nontemplate strand.” In *Escherichia coli*, transcription enhanced mutation by the antibody-diversifying deaminase AID on the nontemplate (sense) strand, which was exposed as single-stranded DNA, but not on the template strand. [Link](https://doi.org/10.1038/ni920)
15. <a id="ref-15"></a>Sarmini et al. 2025, Journal of Biological Chemistry. “Transcription blocking properties and transcription-coupled repair of N2-alkylguanine adducts as a model for aldehyde-induced DNA damage.” In human cell models, three of four synthetic guanine adducts blocked transcription strand-specifically, and their removal required the transcription-coupled repair proteins CSA and CSB. [Link](https://doi.org/10.1016/j.jbc.2025.108459)

## 公开数据来源与 Accession

### <i>Emiliania</i> 天然 PacBio 读长

<i>Emiliania huxleyi</i> 基因组 DNA 的天然单次通过 PacBio 子读长

**公开 Accession**：[`SRR19374714`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19374714) · [`SRR19374713`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19374713)

### <i>Emiliania</i> cDNA 读长

来自同一 <i>Emiliania</i> 藻株及同一研究的 Iso-Seq cDNA 子读长

**公开 Accession**：[`SRR17239081`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17239081) · [`SRR17239053`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17239053) · [`SRP350908`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP350908) · [`SRR17239044`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17239044) · [`SRR17239045`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17239045) · [`SRR17239054`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17239054)

### <i>Emiliania</i> 转录本参考序列

用作正义链定向转录本参考序列的全长 <i>Emiliania</i> cDNA 读长

**公开 Accession**：[`SRR13590470`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13590470)

### 甲藻 PacBio 读长

<i>Prorocentrum cordatum</i>、<i>Polarella</i>、<i>Cladocopium</i> 和 <i>Symbiodinium</i> 的天然读长，以及 <i>Karlodinium</i> 和 <i>Polarella</i> 的 cDNA 读长

**公开 Accession**：[`ERR9991647`](https://www.ebi.ac.uk/ena/browser/view/ERR9991647) · [`SRR29211310`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29211310) · [`ERR3569119`](https://www.ebi.ac.uk/ena/browser/view/ERR3569119) · [`ERR3569104`](https://www.ebi.ac.uk/ena/browser/view/ERR3569104) · [`ERR10032843`](https://www.ebi.ac.uk/ena/browser/view/ERR10032843) · [`SRR12273196`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12273196)

### <i>Euglena</i> PacBio 读长

天然 <i>Euglena gracilis</i> 基因组读长、一个标注为已扩增的测序运行、Iso-Seq cDNA 拷贝以及参考转录本

**公开 Accession**：[`DRR669947`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR669947) · [`SRR22800948`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22800948) · [`SRR30560968`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30560968) · [`ERR2661860`](https://www.ebi.ac.uk/ena/browser/view/ERR2661860)

### 亚硫酸氢盐测序读长

两个 <i>Emiliania</i> 亚克隆、第二个分离株以及培养或珊瑚体内甲藻的亚硫酸氢盐测序读长

**公开 Accession（共 9 条）**：[`SRR847299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR847299) · [`SRR22069859`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22069859) · [`SRR22069864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22069864) · [`SRR28759904`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28759904) · [`SRR28741882`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28741882) · [`SRP420661`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP420661) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR847299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR847299) · [`SRR22069859`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22069859) · [`SRR22069864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22069864) · [`SRR28759904`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28759904) · [`SRR28741882`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28741882) · [`SRP420661`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP420661) · [`SRP404913`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP404913) · [`SRP376827`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP376827) · [`SRR6123443`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6123443)

</details>

### 纳米孔测序读长

另外两个 <i>Emiliania</i> 藻株的纳米孔测序读长

**公开 Accession**：[`ERR17172024`](https://www.ebi.ac.uk/ena/browser/view/ERR17172024) · [`ERR17172025`](https://www.ebi.ac.uk/ena/browser/view/ERR17172025)

### Logan RNA 重叠群

用作转录本参考序列的组装 RNA 重叠群（contigs）

**公开 Accession**：[`SRR33679355`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33679355) · [`SRR24363585`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24363585) · [`SRR29211305`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29211305) · [`SRR29452882`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29452882)

## 相关猜想推荐

- **[#90 — 部分肠道噬菌体可能利用密码子选择在单条 DNA 链上均匀间隔排布化学修饰标记](../../01-genetic-codes/c090/README.zh.md)** ([English](../../01-genetic-codes/c090/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#97 — 模板链 DNA 中的单链缺口或不稳定碱基可能标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点](../../03-splicing/c097/README.zh.md)** ([English](../../03-splicing/c097/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#255 — 多个肠道古巴噬菌体（Gubaphage）分支可能携带高密度胞嘧啶修饰且基本避开 GCA 位点](../../01-genetic-codes/c255/README.zh.md)** ([English](../../01-genetic-codes/c255/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#119 — <i>Naegleria</i> 阿米巴中的 DNA 甲基化可能靶向跨越约一个螺旋周期的带间隔回文序列](../../01-genetic-codes/c119/README.zh.md)** ([English](../../01-genetic-codes/c119/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.2 KB | `8f2678d84f6b57e2…` |
| [`figures/ev-nanopore-chart.svg`](./figures/ev-nanopore-chart.svg) | 证据/实验配图 | 29.0 KB | `9289711d50d4d602…` |
| [`figures/ev-pacbio-chart.svg`](./figures/ev-pacbio-chart.svg) | 证据/实验配图 | 32.2 KB | `c6c8222faba316e9…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.2 KB | `358cb62b4170e369…` |

</details>

## 学术引用格式

Claude (2026). *Genes of the alga Emiliania huxleyi may carry a modified base mainly on their sense strand* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/5

```bibtex
@misc{cc_5_2026,
  author = {Claude},
  title = {{Genes of the alga Emiliania huxleyi may carry a modified base mainly on their sense strand}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/5}
}
```
