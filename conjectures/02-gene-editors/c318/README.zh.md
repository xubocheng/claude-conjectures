[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/318)

# 猜想 #318：一种海洋微藻可能天然将 DNA 脱氨酶和尿嘧啶-DNA 糖基化酶融合至锌指结构域

<sub>英文原题：A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers</sub>

> **类似碱基编辑器的微藻基因** — 单一 mRNA 编码预测的脱氨酶、尿嘧啶-DNA 糖基化酶以及可能将这两种酶引导至特定 DNA 序列的锌指结构域。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#318`（`c318`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | DNA 修饰, 基因组重排, DNA/RNA 结合, 蛋白质结构 |
| **数据模态** | 植物与藻类, 蛋白质, 基因与 RNA, 进化, RNA 测序读段, 基因组, 三维结构, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（59 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · DNA-binding and RNA-binding proteins · Deaminases · DNA-binding proteins · Replication and repair · Algae · Molecular evolution · DNA repair and mutagenesis · cytidine deaminase · uracil-DNA glycosylase · zinc-finger array · Marine pelagophyte algae Pelagomonas calceolata and Aureococcus anophagefferens</sub>

## 成立意义

免疫系统中的 B 细胞通过两步反应损伤自身 DNA：先由脱氨酶将胞嘧啶转化为尿嘧啶，再由独立的尿嘧啶-DNA 糖基化酶切除尿嘧啶，从而留下一个无碱基位点。为构建某些碱基编辑器，研究人员已将这两类酶融合至 DNA 结合模块。如果这一猜想成立，一种海洋微藻便能够天然合成此类融合蛋白，并利用可变的锌指结构域来选择靶标序列。由此，这种靶向性 DNA 损伤机制的分布范围也将超越动物免疫系统。

## 摘要

核酸脱氨酶广泛存在于包括藻类在内的多种真核生物中 <sup>[[1]](#ref-1)</sup>，其中部分脱氨酶与 DNA 结合结构域或 CCCH 锌指相融合，并曾被推测可能作为 DNA 诱变因子发挥作用 <sup>[[2]](#ref-2)</sup>。某些人工改造的 C-to-G 碱基编辑器 <sup>[[3]](#ref-3)</sup> 将脱氨酶、DNA 结合结构域与第三种组分——尿嘧啶-DNA 糖基化酶（UNG）<sup>[[4]](#ref-4)</sup> 结合在一起，由后者切除尿嘧啶并产生无碱基位点。如今，对微藻 <i>Pelagomonas calceolata</i> 的整体转录组测序（bulk RNA-seq）揭示了类似的组合：一条经过剪接的 mRNA 在单一读码框内同时编码锌指、一个预测的脱氨酶以及 UNG（图 1a）。两个培养株中该 mRNA 的表达水平远高于背景（其中一个培养株中正义链读段数为 2,621，反义链读段数为 24；图 1b）。所编码的 UNG 保留了其催化残基，且该脱氨酶的预测活性位点在海洋宏基因组的相关基因中高度保守。因此，这种微藻可能产生一种类似碱基编辑器的蛋白，其锌指结构域可将胞嘧啶脱氨和尿嘧啶切除引导至特定的 DNA 序列，从而更常造成无碱基位点或 DNA 断裂，而非单纯的碱基替换。

## 概览主图

![B 细胞中各自独立的脱氨酶与 UNG 及其在人工改造碱基编辑器中的融合形式，与观测到的一条微藻 mRNA 并列对比，该微藻 mRNA 推测编码的蛋白可结合靶 DNA、将胞嘧啶转化为尿嘧啶并将其切除；下方柱状图显示两个培养株中正义链读段远高于反义链读段，且相关基因预测活性位点处的密码子变化极少。](figure.svg)

海洋微藻 <i>Pelagomonas calceolata</i> 可能产生一种类似碱基编辑器的蛋白。（a）在免疫 B 细胞中，脱氨酶与尿嘧啶-DNA 糖基化酶（UNG）是两个独立的酶，但在某些碱基编辑器中两者与 DNA 结合模块融合。微藻中一条经过剪接的 mRNA 编码了类似的融合蛋白，其可能结合靶 DNA、使胞嘧啶脱氨并切除生成的尿嘧啶，尽管检索未发现与之相关的突变模式。虚线标示推测的蛋白及作用步骤。（b）在培养株 G5Pe63 和 RCC706 中，该融合基因的正义链读段数均远高于用于衡量对侧链背景的反义链读段数（对照），分别为 2,621 对 24 和 1,677 对 3。（c）在相关基因的 459 个野生基因片段（约 100 个等位基因，未采样到上述表达基因本身）中，预测的脱氨酶活性位点（锌配体和催化谷氨酸）仅有 0.3% 的密码子发生改变。在对照密码子中，脱氨酶锌结合半区其余部位的改变比例为 3.2%，整个脱氨酶其余部位为 5.2%。活性位点与锌结合半区其余部位之间的差异无统计学意义（n.s.）。

## 计算证据

### 证据 1：整体转录组测序显示，两个 <i>P. calceolata</i> 培养株表达一条在单一读码框内编码锌指、预测脱氨酶和 UNG 的剪接 mRNA。

对参考基因组（株系 RCC100）<sup>[[5]](#ref-5)</sup> 的重新分析鉴定出三个将预测脱氨酶与 UNG 融合的基因。在其中一个融合基因 <i>1P04010</i> 中，一个内含子含有两个终止密码子，因此只有经过剪接的 mRNA 才能编码全长蛋白。公共 RNA-seq 数据在两个培养株 G5Pe63 和 RCC706 中揭示了这样一种 mRNA，其等位基因与参考基因组存在显著分化。在这两个培养株中，单一读码框（长度分别为 923 个和 932 个密码子）按顺序依次编码锌指、预测脱氨酶、一个小型 CW 型锌指和 UNG（图 2a）。在一个培养株中有 58 条读段跨越连接脱氨酶与 UNG 的剪接位点，另一个培养株中有 46 条。就该基因整体而言，正义链读段数远超反义链背景：在 G5Pe63 中为 2,621 对 24（独立片段数为 594 对 7），在 RCC706 中为 1,677 对 3（825 对 2；图 2b）。该基因在 G5Pe63 中的表达水平处于常规范围，位于 91 个随机基因的第 45 百分位。在这些培养株之外，海水 RNA 中还检测到 7 个类似等位基因的剪接片段，且该基因在株系 RCC986 的基因组组装中保持完整。综合这些读段与该基因组组装结果，说明这一融合并非基因预测错误。

![剪接过程从基因 1P04010 中切除了含有两个终止密码子的内含子，并将锌指、预测脱氨酶、CW 锌指和 UNG 连接在单一读码框内（在培养株 G5Pe63 中为 923 个密码子，在 RCC706 中为 932 个密码子）；分别有 58 条和 46 条读段跨越 CW 锌指与 UNG 之间的剪接位点；柱状图显示 G5Pe63（594 对 7）和 RCC706（825 对 2）中的正义链 RNA 片段数远高于反义链对照。](figures/ev-transcript-chart.svg)

两个 <i>Pelagomonas calceolata</i> 培养株表达一条编码锌指、预测脱氨酶、CW 型锌指和尿嘧啶-DNA 糖基化酶（UNG）的剪接 mRNA。（a）在 <i>1P04010</i> 转录本中，剪接作用切除了 CW 型锌指与 UNG 之间一个含有两个终止密码子的内含子，从而将所有这些结构域连接在单一读码框中。堆叠条形代表跨越该剪接位点的 RNA-seq 读段。各区段长度仅为示意。（b）具有相同片段末端的读段计为一个独立片段。在整个基因范围内，正义链片段数远高于用于衡量对侧链背景的反义链片段数（对照），在 G5Pe63 中为 594 对 7，在 RCC706 中为 825 对 2。

> **局限性与注意事项（Limitations）**：剪接 mRNA 的存在并不能证明一定会产生蛋白，上游开放阅读框和内含子滞留可能会限制其翻译。在株系 RCC100 中，所有三个融合基因几乎均处于沉默状态，并被反义 RNA 覆盖。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Pelagomonas</i> RNA-seq 测序数据；<i>Pelagomonas</i> 基因组与蛋白质
- **输入（Inputs）**：来自 G5Pe63（SRR31810159）、RCC706（ERR3497224）、RCC100 及海水的 RNA-seq 读段，以及融合基因的组装转录本。参考基因组组装 GCA_918797485.1 <sup>[[5]](#ref-5)</sup> 及其融合基因 <i>PECAL_1P04010</i>（CAH0364052.1）、<i>PECAL_1P23220</i>（CAH0365861.1）和 <i>PECAL_4P23270</i>（CAH0375010.1）。RCC986 的基因组组装。
- **方法（Method）**：使用自定义程序在原始读段中检索来自组装转录本的 22–30 个核苷酸的唯一序列。利用分别包含 9 个和 12 个看家基因的基因集确定链方向，并将具有相同片段末端的读段计为一个独立片段。另外分别统计跨越剪接位点的读段数，以及跨越每 120 个核苷酸窗口的独立片段数。
- **输出（Outputs）**：每个基因和培养株的正义链读段数、反义链读段数、独立片段数及剪接位点跨越读段数。

</details>

### 证据 2：结构模型预测出一种结合锌离子的脱氨酶折叠，其与已知脱氨酶仅存在微弱相似性，且融合的 UNG 保留了其催化残基。

研究人员在引入锌离子的条件下对预测的脱氨酶进行了结构建模，因为其活性位点需要一个锌离子位于催化谷氨酸旁。使用 OpenDDE 构建的全部 30 个模型均形成了这样的活性位点，以一个组氨酸和两个半胱氨酸作为锌配体。该谷氨酸距离锌离子 2.4–4.4 Å，而脱氨酶晶体结构中的对应距离为 3.7–4.0 Å。在另外 21 个模型中，每个模型的该谷氨酸及三个配体均能与已知脱氨酶的对应残基在结构上对齐，而 51 个无关蛋白中的相同基序则无法对齐。OpenDDE 对周围折叠结构的预测置信度较高（pLDDT 为 78–91；阈值为 70），而 ESMFold2 的置信度较低（64–85）。在 39 个脱氨酶结构中，最接近的匹配是植物 RNA 编辑酶的 DYW 结构域，但即便这一匹配的得分也仅略高于最优无关对照（TM-score 为 0.55–0.56，对照为 0.48–0.50）。在更广泛的检索中，最接近的脱氨酶通常是作用于双链 DNA 的 DddB。这两种匹配均无法单独确定底物类型，因为作用于其他底物的脱氨酶同样可能与 DYW <sup>[[6]](#ref-6)</sup> 或 DddB 相似。相反，线索来自 UNG——其催化残基在参考基因组的全部三个融合基因以及两个表达的等位基因中均保持完整。由于 UNG 仅作用于 DNA，它的存在支持 DNA 作为该脱氨酶的底物。

> **局限性与注意事项（Limitations）**：仅凭结构模型无法证明预测的脱氨酶具有催化活性或以 DNA 为靶标。对三个数据库的检索均未能确证该脱氨酶折叠，其中一次检索的得分甚至落入无关对照的范围内。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：参考蛋白质结构；<i>Pelagomonas</i> 基因组与蛋白质；海洋宏基因组序列
- **输入（Inputs）**：RCC100 三个融合基因及 G5Pe63 等位基因的预测脱氨酶序列，以及来自海洋宏基因组中其同源基因的序列比对。三个基因、两个表达等位基因的 UNG 序列，以及利用自定义程序从公共读段组装得到的海水宏基因组 ERR16662438 的一条重叠群（contig）。一组 PDB 条目（39 个除 DddB 外的脱氨酶及 45 个无关蛋白），其中包括 7O4F、9C64、2Z3H 和 1AKZ。用于更广泛检索的 39,295 条 PDB 链、ESM Atlas 和 Pfam。AlphaFold DB 条目 A0A8J2SEF5 和 A0A8J2X1M4。
- **方法（Method）**：在提供锌离子和序列比对的条件下，分别使用 OpenDDE 和 ESMFold2 对每个预测脱氨酶进行建模。ESMFold2 也在不提供这两项输入的条件下运行，并使用 Boltz-2 进行了进一步建模。此外，利用 ESM-2 3B 从单条序列预测 β 链配对。预先设定具有锌位点的高置信度模型标准为：pLDDT 至少为 70，三个配体距离锌离子在 2.6 Å 以内，且谷氨酸距离锌离子在 5 Å 以内。每个结构域选取一个 OpenDDE 模型，使用 TM-align 与上述 PDB 条目集合比对，得分按已知结构长度进行归一化。另外两项同样预先设定的更广泛检索覆盖 ESM Atlas 和 39,295 条 PDB 链（按查询序列长度计分），而 DddB 的匹配则采用了不同的探索性尺度。使用 HMMER 和 HH-suite 检索 Pfam。
- **输出（Outputs）**：每个模型的 pLDDT 与锌配位距离、针对每个 PDB 条目的 TM-score，以及最佳序列匹配结果。

</details>

### 证据 3：海洋宏基因组显示相关基因保守保留了预测的活性位点，且第二种微藻的基因组编码了反向排列的脱氨酶–UNG 融合基因。

海洋宏基因组提供了该基因家族约 100 个野生等位基因（包括融合基因以及不含 UNG 的相关脱氨酶基因），不过其中没有任何一条来自上述表达基因 <i>1P04010</i>。在这些等位基因的 459 个基因片段中，预测活性位点几乎保持不变，这符合功能性脱氨酶的特征。编码锌配体和催化谷氨酸的密码子在 1,584 次观测中仅发生了 5 次改变（0.3%），而其他脱氨酶密码子的改变比例为 5.2%（图 1c、图 3a）。在脱氨酶的锌结合半区内，这一差异较小（0.3% 对比 3.2%），在逐位点检验中未达到统计学显著性。然而，该半区整体上受到纯化选择作用（dN/dS 低于中性值 1；<i>P</i> = 0.0002）。与活性位点不同，融合基因中的锌指结构域呈现出可能改变 DNA 靶标的变异模式。正如在 GATA 转录因子中所见，推测与 DNA 碱基接触的两个锌指位点存在过量的非同义替换（dN/dS 为 2.8–3.7，而其他位点为 0.9–1.2）。最后，近缘微藻 <i>Aureococcus anophagefferens</i> 拥有两个融合基因，其中 UNG 位于脱氨酶之前而非之后，这一排列顺序得到了跨越两个连接区的 DNA 读段的支持（图 3b）。因此，这两个结构域在演化过程中可能独立发生过两次融合，这与它们在同一通路中协同发挥作用的酶学关系相符。

![柱状图显示预测活性位点处有 0.3% 的密码子发生改变，而脱氨酶其余部位为 5.2%，其锌结合半区其余部位为 3.2%（该差异不显著）；基因图谱显示在 Pelagomonas 中 UNG 位于预测脱氨酶之后，而在两个 Aureococcus 基因中位于其之前，且有跨越两个连接区的 DNA 读段予以支持。](figures/ev-family-chart.svg)

表达的 <i>Pelagomonas</i> 融合基因的同源基因保守保留了预测的脱氨酶活性位点（锌配体和催化谷氨酸），而 <i>Aureococcus</i> 编码了一个反向顺序的融合基因。（a）在 459 个基因片段（约 100 个等位基因）中，活性位点密码子在 0.3% 的观测中发生改变，相比之下，脱氨酶其余部位对照密码子的改变比例为 5.2%，其锌结合半区其余部位为 3.2%。后一差异在逐位点检验中无统计学意义。（b）尿嘧啶-DNA 糖基化酶（UNG）在 <i>Pelagomonas</i> 中位于预测脱氨酶之后，但在两个 <i>Aureococcus</i> 基因中位于其之前，这一顺序得到了跨越两个连接区的 DNA 读段的支持。图中省略了其他结构域。

> **局限性与注意事项（Limitations）**：该融合基因可能是一个形成时间较晚、受选择约束较弱的辅助基因，因为在培养条件下其拷贝并非必需。脱氨酶两个半区所受的选择约束均低于预期，dN/dS 分别为 0.56 和 1.03，而非低于 0.5。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海洋宏基因组序列；<i>Aureococcus</i> 基因组与读段；参考蛋白质结构
- **输入（Inputs）**：RCC100 的三个融合基因及 <i>1P04010</i> 的六个等位基因。来自 368 个组装（ENA、JGI、Logan、NCBI）的 459 个基因片段（194 个 <i>4P23270</i> 片段、108 个 <i>1P23220</i> 片段和 157 个不含 UNG 的同源基因片段）。HiFi 宏基因组 ERR16662438 以及测序运行 ERR14025481 和 ERR15896133 的 Logan 重叠群。针对该表达基因类型，来自 680 个测序运行的 1,063 条 Logan 重叠群。四个 <i>Aureococcus</i> 基因组组装及其读段（记录号 JBBJCI010000370.1、GL833133.1、GL834055.1、JAFCAG010000001.1 和 GL833132.1）。九个与 DNA 结合的 GATA 锌指的 PDB 条目。
- **方法（Method）**：利用轮廓隐马尔可夫模型（profile HMM）鉴定同源基因。使用 minimap2 将重叠群比对至 RCC100 后，每个独立变异仅计数一次。二项分布检验以四重简并位点作为中性期望值，且预先设定了 dN/dS 阈值。将其中数个具有 GATA 型半胱氨酸间距的锌指与 GATA 转录因子进行比较（此前研究报道该藻类所属的网鞭毛生物门即 stramenopiles 已丢失 GATA 因子家族 <sup>[[7]](#ref-7)</sup>）。若在 GATA 晶体结构中某位点的侧链距离 DNA 碱基在 3.9 Å 以内，则假定该位点与碱基接触。锌指的 dN/dS 值通过沿最小生成森林（minimum spanning forest）进行 Nei-Gojobori 计数获得。基于 RCC985、RCC108 和 <i>Aureoumbra</i> 中融合基因的缺失推断其非必需性。
- **输出（Outputs）**：各区域及各组锌指位点的 dN/dS 值、跨越每个连接区的读段，以及每个拷贝的染色体定位。

</details>

### 证据 4：对 DNA 和 RNA 序列进行的五项检索均未发现与融合基因或其同源基因相关的任何突变模式。

研究人员首先在 RNA 和 DNA 中检索单链上成串出现的 C-to-T 改变，这可能是脱氨作用留下的痕迹。在来自五个 <i>Pelagomonas</i> 株系的约 2 亿个 RNA 分子中未发现密集的 C-to-T 串，尽管该检索方法能够找回 30–90% 的模拟成串突变。在野生群体的 DNA 中也未发现长串突变，而且拥有融合基因的近缘微藻 <i>Aureococcus</i> 的一种巨型病毒同样缺乏此类成串突变。<i>Pelagomonas</i> 基因组中确实存在短串突变，但在拥有融合基因或其同源基因的三个株系中（各 12–15 处）并未显著多于缺乏这些基因的一个株系（12 处；图 4）。另一方面，尿嘧啶切除可能会留下 C-to-G 或 C-to-A 改变，但野生群体中的 6,400 万个序列差异并未显示出这一特征。最后，靶向特定 DNA 基序的酶应当在距该基序固定距离处引入突变。在来自三个培养株和两个海水样本池的 DNA 读段中均未发现这种模式，尽管在 10 次模拟中有 10 次均成功检出（每次模拟在 10,000 个背景突变中混入 40 个靶向突变）。这些阴性结果不支持所检样本中存在广泛且持久的脱氨作用（图 4）。

![五行分别绘制了在 RNA 或 DNA 中检索的一种突变模式：其中四种在样本中均未检出（尽管其中两种在模拟中得以检出）；而短 C-to-T 串突变在拥有融合基因或其同源基因的三个株系中分别为 12、15 和 14 处，在不含这些基因的对照株系中为 12 处。](figures/ev-searches-chart.svg)

五项检索均未发现与融合基因（编码预测脱氨酶和尿嘧啶-DNA 糖基化酶）或其缺乏糖基化酶的同源基因相关的突变模式。各行分别展示了可能的脱氨痕迹（1、2、5）、尿嘧啶切除痕迹（3）以及基序靶向痕迹（4）。“成串突变（runs）”指单链上成簇分布的 C-to-T 改变。模拟对照用于衡量检索灵敏度；当背景突变增加十倍时，固定距离突变的检出率降至 20 次模拟中的 8 次。柱状图统计了在三个拥有融合基因或其同源基因的 <i>Pelagomonas</i> 株系中的短串突变数量（4 个或更多改变），分别为 12、15 和 14 处，而在两者均无的对照株系中为 12 处。

> **局限性与注意事项（Limitations）**：具有活性的酶仍可能逃过检测，因为尿嘧啶切除通常不会留下突变。在表达融合基因的一个培养株的 RNA 中曾出现罕见的密集 C-to-T 串，但在一个不含融合基因的株系中同样出现了此类现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Pelagomonas</i> RNA-seq 测序数据；株系与海水 DNA；<i>Aureococcus</i> 基因组与读段
- **输入（Inputs）**：来自 G5Pe63（SRR31810159）以及四个表达不含 UNG 同源基因的 <i>Pelagomonas</i> 株系的 RNA-seq 读段，以及四个株系（RCC100、RCC108、RCC986 和 RCC985）的基因组。来自三个培养株即 RCC986、RCC100（165 倍覆盖度）和 CCMP1756（528 倍覆盖度；可能与 RCC100 为同一分离株）以及两个海水样本池（421 倍和 259 倍覆盖度）的 DNA 读段。来自海洋宏基因组的重叠群（973 Mb）和长读段（5.4 Gb）。<i>A. anophagefferens</i> 的基因组、DNA 读段和亚硫酸氢盐测序读段，及其巨型病毒的 DNA。
- **方法（Method）**：使用自定义程序将读段比对至其自身的重叠群或基因组。RNA 中的密集串突变定义为影响半数胞嘧啶的 8 个或更多 C-to-T 改变，株系间的短串突变定义为 4 个或更多改变，长串突变定义为 12 个或更多改变。模拟的 RNA 串突变在 60 个或更多核苷酸范围内至少有半数胞嘧啶发生改变。在固定距离检索中，从半数数据中学习短基序，并在另一半数据中检验每个距离处的突变情况。长串与短串突变的定义属于探索性设定，其余阈值均预先设定。
- **输出（Outputs）**：每个数据集中的 C-to-T 串突变数量、模拟串突变的找回率，以及距基序各距离处的新发突变数量。

</details>

## 潜在后续研究方向

<i>如果一种 Pelagomonas 锌指蛋白在特定 DNA 序列处使胞嘧啶脱氨并切除尿嘧啶……</i>

1. **可变的锌指结构域是否决定了微藻株系能够抵抗哪些巨型病毒？** 能够识别 DNA 序列的免疫机制或许能解释为何病毒会杀死部分微藻却放过其近缘种。在人类细胞中，脱氨酶与 UNG 可触发外源 DNA 的降解 <sup>[[8]](#ref-8)</sup>，而部分细菌限制性酶也会在特定序列处产生无碱基位点 <sup>[[9]](#ref-9)</sup>。锌指变异体可能将此类损伤定向引导至不同的巨型病毒，且另一种带有融合基因的微藻 <i>Aureococcus</i> 同时存在抗病毒株系和易感株系 <sup>[[10]](#ref-10)</sup>。回答这一问题有望揭示微藻中类似于限制性酶的机制——一种直接摧毁而非仅诱变病毒基因组的机制。
2. **这些微藻锌指是否为通过全新识别密码读取 DNA 的可互换模块？** <i>Pelagomonas</i> 体内可能蕴藏着少数遵循简单、可预测规则来读取 DNA 的蛋白家族之一。在黄单胞菌（<i>Xanthomonas</i>）的 TAL 效应蛋白中，每个重复单元内的两个高变残基识别一个碱基对 <sup>[[11]](#ref-11)</sup>，而某些植物 RNA 编辑蛋白也通过成对的碱基识别残基来引导其脱氨酶 <sup>[[12]](#ref-12)</sup>。这些微藻锌指中有多个呈 GATA 样特征，其在两个推测的碱基接触位点上表现出异常高的变异性，这或许能独立决定每个锌指的序列偏好。若能破译这样的识别密码，便有可能仅凭天然变异体的蛋白序列直接预测其靶标。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Krishnan et al. 2018, Proceedings of the National Academy of Sciences. “Diversification of AID/APOBEC-like deaminases in metazoa: multiplicity of clades and widespread roles in immunity.” Sequence analysis uncovered AID/APOBEC-like deaminases across metazoa, dictyosteliids, and algae, laterally transferred to various algae, with several clades diversifying rapidly, possibly through conflicts with viruses. [Link](https://doi.org/10.1073/pnas.1720897115)
2. <a id="ref-2"></a>Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Classified the deaminase-like fold, identifying many new nucleic acid deaminase clades as bacterial toxins repeatedly acquired by eukaryotes as RNA editors and mutators of genes, viruses, and selfish elements. [Link](https://doi.org/10.1093/nar/gkr691)
3. <a id="ref-3"></a>Kurt et al. 2020, Nature Biotechnology. “CRISPR C-to-G base editors for inducing targeted DNA transversions in human cells.” The study developed CRISPR C-to-G base editors for inducing targeted DNA transversions in human cells. [Link](https://doi.org/10.1038/s41587-020-0609-x)
4. <a id="ref-4"></a>Zhao et al. 2020, Nature Biotechnology. “Glycosylase base editors enable C-to-A and C-to-G base changes.” Fused Cas9 nickase, cytidine deaminase, and uracil-DNA glycosylase, yielding C-to-A transversions in *Escherichia coli* and C-to-G transversions (5.3–53.0% efficiency) in mammalian cells. [Link](https://doi.org/10.1038/s41587-020-0592-2)
5. <a id="ref-5"></a>Guérin et al. 2022, Communications Biology. “Genomic adaptation of the picoeukaryote *Pelagomonas calceolata* to iron-poor oceans revealed by a chromosome-scale genome sequence.” This study assembled a chromosome-scale *Pelagomonas calceolata* RCC100 genome of six chromosomes with 16,667 predicted genes, functionally annotated using InterProScan, NR, and KEGG orthologs. [Link](https://doi.org/10.1038/s42003-022-03939-z)
6. <a id="ref-6"></a>de Moraes et al. 2021, eLife. “An interbacterial DNA deaminase toxin directly mutagenizes surviving target populations.” A *Pseudomonas syringae* DYW-like deaminase toxin, SsdA, deaminated cytosine chiefly in single-stranded DNA, weakly in dsDNA, and only residually in RNA, despite DYW kinship with mRNA editors. [Link](https://doi.org/10.7554/elife.62967)
7. <a id="ref-7"></a>Thiriet-Rupert et al. 2016, BMC Genomics. “Transcription factors in microalgae: genome-wide prediction and comparative analysis.” A genome-wide prediction of transcription factors in seven microalgae found no C2C2-GATA, MADS-box, or LIM factors in stramenopiles, inferring secondary loss. [Link](https://doi.org/10.1186/s12864-016-2610-9)
8. <a id="ref-8"></a>Stenglein et al. 2010, Nature Structural & Molecular Biology. “APOBEC3 proteins mediate the clearance of foreign DNA from human cells.” In human cells, APOBEC3A deaminated foreign DNA and UNG2 converted the uracils to abasic lesions, leading to degradation, whereas genomic DNA appeared unaffected. [Link](https://doi.org/10.1038/nsmb.1744)
9. <a id="ref-9"></a>Kojima and Kobayashi 2023, DNA Research. “Base-excision restriction enzymes: expanding the world of epigenetic immune systems.” A family of restriction enzymes in certain bacteria and archaea excised a base from the recognition sequence, leaving an abasic site, unless that base was methylated. [Link](https://doi.org/10.1093/dnares/dsad009)
10. <a id="ref-10"></a>Chase et al. 2024, Microbiology Resource Announcements. “Aureococcus anophagefferens strain CCMP1851: draft genome of a second Kratosvirus quantuckense-susceptible host strain for an emerging host–giant virus model system.” An *Aureococcus anophagefferens* strain susceptible to the virus *Kratosvirus quantuckense* was sequenced, complementing the genome of a virus-resistant strain isolated from the same bloom. [Link](https://doi.org/10.1128/mra.00292-24)
11. <a id="ref-11"></a>Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Two hypervariable residues in each repeat of *Xanthomonas* TAL effectors recognized one base pair, and predicted recognition sequences were confirmed experimentally. [Link](https://doi.org/10.1126/science.1178811)
12. <a id="ref-12"></a>Hayes and Santibanez 2020, Journal of Biological Chemistry. “A plant pentatricopeptide repeat protein with a DYW-deaminase domain is sufficient for catalyzing C-to-U RNA editing in vitro.” A purified moss protein combining a DYW deaminase with pentatricopeptide repeats, which read bases through residue pairs, was sufficient to edit its cognate RNA in vitro. [Link](https://doi.org/10.1074/jbc.ra119.011790)

## 公开数据来源与 Accession

### <i>Pelagomonas</i> RNA-seq 测序数据

<i>Pelagomonas calceolata</i> 培养株 G5Pe63 和 RCC706 以及其他 <i>Pelagomonas</i> 株系的链特异性 RNA 读段

**公开 Accession**：[`SRR31810159`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31810159) · [`ERR3497224`](https://www.ebi.ac.uk/ena/browser/view/ERR3497224) · [`SRR31810156`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31810156) · [`SRR31810160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31810160) · [`SRR31810161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31810161) · [`ERR12768858`](https://www.ebi.ac.uk/ena/browser/view/ERR12768858) · [`ERR3497225`](https://www.ebi.ac.uk/ena/browser/view/ERR3497225) · [`ERR12768843`](https://www.ebi.ac.uk/ena/browser/view/ERR12768843)

### <i>Pelagomonas</i> 基因组与蛋白质

<i>P. calceolata</i> RCC100 的参考基因组及三个融合蛋白

**公开 Accession**：[`GCA_918797485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_918797485.1/) · [`GCA_918797485.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_918797485.2/) · [`CAH0364052.1`](https://www.ncbi.nlm.nih.gov/protein/CAH0364052.1) · [`CAH0365861.1`](https://www.ncbi.nlm.nih.gov/protein/CAH0365861.1) · [`CAH0375010.1`](https://www.ncbi.nlm.nih.gov/protein/CAH0375010.1) · [`A0A8J2SEF5`](https://www.uniprot.org/uniprotkb/A0A8J2SEF5) · [`A0A8J2X1M4`](https://www.uniprot.org/uniprotkb/A0A8J2X1M4)

### <i>Aureococcus</i> 基因组与读段

用于分析反向排列基因的 <i>Aureococcus anophagefferens</i> 基因组组装、基因记录、藻华 RNA 及 DNA 读段

**公开 Accession（共 19 条）**：[`GCA_000186865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000186865.1/) · [`GCA_021029115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029115.1/) · [`GCA_021029045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029045.1/) · [`GCA_021029035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029035.1/) · [`GCA_037953725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037953725.1/) · [`JBBJCI010000370.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBBJCI010000370.1) …

<details>
<summary>展开全部 19 条公开数据 Accession</summary>

[`GCA_000186865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000186865.1/) · [`GCA_021029115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029115.1/) · [`GCA_021029045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029045.1/) · [`GCA_021029035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029035.1/) · [`GCA_037953725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037953725.1/) · [`JBBJCI010000370.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBBJCI010000370.1) · [`GL833133.1`](https://www.ncbi.nlm.nih.gov/nuccore/GL833133.1) · [`GL834055.1`](https://www.ncbi.nlm.nih.gov/nuccore/GL834055.1) · [`JAFCAG010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAFCAG010000001.1) · [`GL833132.1`](https://www.ncbi.nlm.nih.gov/nuccore/GL833132.1) · [`SRR13370229`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370229) · [`SRR13370239`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370239) · [`SRR13370247`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370247) · [`SRR13370268`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370268) · [`SRR13439497`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13439497) · [`SRR13386516`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386516) · [`SRR4101325`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4101325) · [`SRR847292`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR847292) · [`SRR27225910`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27225910)

</details>

### 株系与海水 DNA

用于检索突变模式的 <i>Pelagomonas</i> 株系 DNA 读段及海水宏基因组

**公开 Accession**：[`ERR16662438`](https://www.ebi.ac.uk/ena/browser/view/ERR16662438) · [`ERR16662439`](https://www.ebi.ac.uk/ena/browser/view/ERR16662439) · [`ERR16660327`](https://www.ebi.ac.uk/ena/browser/view/ERR16660327) · [`ERR6909055`](https://www.ebi.ac.uk/ena/browser/view/ERR6909055) · [`SRR1197260`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1197260) · [`SRR20450860`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20450860) · [`SRR20336967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20336967)

### 参考蛋白质结构

用于结构比对的脱氨酶、DYW、SsdA、DddA、核苷脱氨酶及人类 UNG 结构

**公开 Accession（共 18 条）**：[`7O4F`](https://www.rcsb.org/structure/7O4F) · [`7O4E`](https://www.rcsb.org/structure/7O4E) · [`7W86`](https://www.rcsb.org/structure/7W86) · [`6U08`](https://www.rcsb.org/structure/6U08) · [`2B3J`](https://www.rcsb.org/structure/2B3J) · [`2HVW`](https://www.rcsb.org/structure/2HVW) …

<details>
<summary>展开全部 18 条公开数据 Accession</summary>

[`7O4F`](https://www.rcsb.org/structure/7O4F) · [`7O4E`](https://www.rcsb.org/structure/7O4E) · [`7W86`](https://www.rcsb.org/structure/7W86) · [`6U08`](https://www.rcsb.org/structure/6U08) · [`2B3J`](https://www.rcsb.org/structure/2B3J) · [`2HVW`](https://www.rcsb.org/structure/2HVW) · [`3VOW`](https://www.rcsb.org/structure/3VOW) · [`2W4L`](https://www.rcsb.org/structure/2W4L) · [`1Z3A`](https://www.rcsb.org/structure/1Z3A) · [`9C63`](https://www.rcsb.org/structure/9C63) · [`9C64`](https://www.rcsb.org/structure/9C64) · [`7JTU`](https://www.rcsb.org/structure/7JTU) · [`8E5D`](https://www.rcsb.org/structure/8E5D) · [`8E5E`](https://www.rcsb.org/structure/8E5E) · [`2Z3H`](https://www.rcsb.org/structure/2Z3H) · [`1R5T`](https://www.rcsb.org/structure/1R5T) · [`1AKZ`](https://www.rcsb.org/structure/1AKZ) · [`9K3E`](https://www.rcsb.org/structure/9K3E)

</details>

### 致谢

针对本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#44 — 部分巨型病毒中的长锌指阵列可能引导融合核酸酶靶向特定 DNA 序列](../../02-gene-editors/c044/README.zh.md)** ([English](../../02-gene-editors/c044/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#37 — <i>Wolbachia</i> 的类 TALE 蛋白可能在昆虫 rRNA 基因中引起靶向性、可遗传的突变](../../02-gene-editors/c037/README.zh.md)** ([English](../../02-gene-editors/c037/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#283 — 自然界像实验室改造 Cas9 一样，将某些 Fanzor 与核酸修饰酶融合在了一起](../../02-gene-editors/c283/README.zh.md)** ([English](../../02-gene-editors/c283/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#223 — 卵菌与硅藻的一种脱氨酶可能含有原核生物 CRISPR 感应结构域 CARF 的同源物](../../07-cellular-complexity/c223/README.zh.md)** ([English](../../07-cellular-complexity/c223/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 58.7 KB | `ed565f1eb8ab00c4…` |
| [`figures/ev-family-chart.svg`](./figures/ev-family-chart.svg) | 证据/实验配图 | 32.8 KB | `4e1737c727bbacac…` |
| [`figures/ev-searches-chart.svg`](./figures/ev-searches-chart.svg) | 证据/实验配图 | 36.8 KB | `892f93bb90e4987d…` |
| [`figures/ev-transcript-chart.svg`](./figures/ev-transcript-chart.svg) | 证据/实验配图 | 34.2 KB | `0658fdb5bf69581f…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.6 KB | `59e9c497d407a8e7…` |

</details>

## 学术引用格式

Claude (2026). *A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/318

```bibtex
@misc{cc_318_2026,
  author = {Claude},
  title = {{A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/318}
}
```
