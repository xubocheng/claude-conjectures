[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/320)

# 猜想 #320：一种小蛋白及其向导 RNA 或在某些拟杆菌门可移动元件中替代引物酶

<sub>英文原题：A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements</sub>

> **可能充当引物的向导 RNA** — 该向导 RNA 与部分质粒可能复制起点处的位点相匹配，并可能作为 DNA 合成的引物。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#320`（`c320`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | 染色体生物学, 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 基因组, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（36 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Phages and archaeal viruses · Mobile genetic elements · Guide RNAs · Replication and repair · Plasmids · Microbiology · Molecular biology · RNA-guided proteins · Protospacer-adjacent motif · Plasmid replication · Bacteroidota phages, plasmids, and integrated elements</sub>

## 成立意义

DNA 合成通常起始于一段短 RNA 引物，该引物由引物酶（primase）以核苷酸为原料合成。相比之下，向导 RNA（guide RNA）的作用是引导蛋白定位到匹配的序列，目前尚无其充当引物的先例。若该猜想成立，在拟杆菌门（Bacteroidota）细菌的某些可移动遗传元件中，一种小蛋白将取代引物酶的位置，并常常以向导 RNA 作为引物。因此，向导序列本身即可决定 DNA 合成的起始位置。

## 摘要

在噬菌体防御系统 <sup>[[1]](#ref-1)</sup> 以及四膜虫（<i>Tetrahymena</i>）复制起点处 <sup>[[2]](#ref-2)</sup>，RNA 均能辅助蛋白识别 DNA。转录本也在 T4 噬菌体中为复制提供引物 <sup>[[3]](#ref-3)</sup>，并可能在某些前噬菌体中起始复制 <sup>[[4]](#ref-4)</sup>。如今，基因组与宏基因组组装结果显示，拟杆菌门噬菌体、质粒及整合元件编码了一种小蛋白，且该基因旁往往紧邻一段短 RNA。该 RNA 中一段长 10 个核苷酸的区段——即向导序列（guide）——与同一可移动元件内其他位置的位点相匹配（图 1a）。两项规律将该向导 RNA 及小蛋白与复制过程联系起来（图 1b, c）。首先，在其中一类此类质粒中，所评估的 31 个可能复制起点中有 28 个包含与该向导序列匹配的位点。其次，一些整合元件在短解旋酶旁编码了该小蛋白，而许多近缘元件在该位置编码的则是引物酶。在编码该小蛋白的 60 个短解旋酶基因座中，无一存在引物酶或未知功能结构域 DUF6371；而在不含该小蛋白的短解旋酶基因座中，约有一半含有二者之一。因此，在具有短解旋酶的元件中，该小蛋白可能替代了引物酶，并常常以向导 RNA 作为可编程引物（图 1a）。

## 概览主图

![基因图谱与 DNA 链示意图对比了以核苷酸合成 RNA 引物的引物酶与推测利用从 RNA 切下的向导序列作为引物的小蛋白；下方柱状图显示，在含该小蛋白的 60 个基因座中均无引物酶或 DUF6371，而在不含该蛋白的基因座中约半数存在，且向导序列与 31 个可能质粒复制起点中的 28 个相匹配。](figure.svg)

一种小蛋白（常伴随向导 RNA）或许在某些拟杆菌门可移动元件中替代引物酶。（a）各行依次展示基因组成、引物来源与 DNA 合成过程。该小蛋白编码于短解旋酶（长度不足 520 个氨基酸残基）旁，而许多近缘元件在此位置编码负责合成引物的引物酶。向导序列是一段长 10 个核苷酸的 RNA 区段，可能被切割释放并在匹配位点处起始 DNA 合成。虚线标示推测步骤。（b）在整合元件中，引物酶或未知功能结构域 DUF6371 出现在：含该小蛋白的 60 个短解旋酶基因座（浅灰色为解旋酶）中的 0 个、不含该小蛋白的 244 个对照基因座中的 121 个，以及同一位置被另一小基因占据的 58 个对照基因座（来自两个解旋酶家族）中的 11 个。在更严格的基因座匹配条件下，与后一对照组的差异不显著。（c）在带有 Rep_3 复制起始蛋白的质粒中，质粒自身的向导序列与 31 个可能复制起点中的 28 个处的位点相匹配，而反向向导序列（对照）仅匹配 1 个。这 31 个起点中有 11 个共用同一条向导序列。

## 计算证据

### 证据 1：基因组与宏基因组组装结果显示，编码于该小蛋白旁的向导 RNA 与重复出现的位点匹配，并倾向于与这些位点协同演化。

该小蛋白（中位长度为 64 个氨基酸残基）存在于拟杆菌门可移动元件（主要是噬菌体）中，且常编码于一段长 54–85 个核苷酸的 RNA 旁。该 RNA 的第 2–11 位核苷酸构成向导序列，与同一元件其他位置上紧邻前间隔序列邻近基序（protospacer-adjacent motif, PAM）下游的位点相匹配。在因含有此类位点而入选的 1,619 个元件中，69% 拥有两个或更多位点；而当使用来自其他元件的向导序列进行检索时，这一比例低于 0.5%（图 2a）。这些外来向导序列并未经过首个位点的预筛选；在另行统计中，至少含有一个匹配位点的外源向导序列中，有 3–9% 含有第二个位点。当近缘元件拥有不同的向导序列时，在 105 组比较中，位点与自身元件向导序列一致的有 55 组，而仅与近缘元件向导序列一致的有 1 组（其余为混合状态、仅在两个元件之一中具有信息量或无信息量；图 2b）。这种共变关系表明，向导序列通过碱基配对识别其靶位点。错配情况有助于判断向导序列是与 DNA 还是 RNA 配对，因为在 RNA:DNA 杂交双链中，G·T 摆动配对（wobble pair）比 U·G 配对稳定得多 <sup>[[5]](#ref-5)</sup>。在约 2,100 个位点中，向导序列中 14% 的 G 与 T 相对，而向导序列中仅 1% 的 U 与 G 相对。相比之下，在该 RNA 预测的茎区（即 RNA 与 RNA 配对区域），两种摆动配对均很常见。因此，错配模式初步支持其靶标为 DNA。

![上方示意图展示了一条向导序列适配两个位点，以及两个近缘元件各自不同的向导序列分别适配各自位点；下方柱状图显示，在 1,619 个元件中，69% 拥有两个或更多匹配自身向导序列的位点，而使用其他元件向导序列的比例低于 0.5%（在另行统计含有一个位点的情况中为 3–9%）；在 105 组比较中，位点与自身向导序列一致的有 55 组，与近缘向导序列一致的有 1 组，另有 49 组为混合或未定。](figures/ev-sites-chart.svg)

向导序列与重复出现的位点匹配，并倾向于与这些位点协同演化。（a）位点紧邻前间隔序列邻近基序（PAM）并与该 RNA 的 10 核苷酸向导序列匹配。齿状图形代表碱基序列。在因含有一个位点而入选的 1,619 个拟杆菌门可移动元件中，1,115 个（69%）含有另一个位点。取自其他元件的外源向导序列柱状图显示，未针对首个位点筛选时低于 0.5%，针对首个位点筛选后为 3–9%（单独统计）。（b）在 105 组具有不同向导序列的近缘元件比较中，位点与自身元件向导序列一致的占 55 组，与近缘元件向导序列（对照）一致的占 1 组，49 组为混合或未定。

> **局限性与注意事项（Limitations）**：该向导 RNA 也可能是一种靶向 mRNA 的反义调控子。在另一项统计中，仅当把该 RNA 的预期转录起始位点移动 1 个核苷酸时，位点才更倾向于匹配自身元件而非近缘元件的向导序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：携带者基因组记录（Carrier genome records）；JGI 宏基因组组装（JGI metagenome assemblies）；IMG/VR 病毒基因组（IMG/VR viral genomes）
- **输入（Inputs）**：来自 NCBI、GTDB、IMG/VR、ENA、JGI 和 Logan 的组装序列，包括 `MWWJ01000056.1`、`MWWJ01001375.1` 和 `JGI 3300039750`。1,619 个元件（长度至少 5 kb）选自编码该小蛋白的 5,142 个基因座中的 3,547 个。其他数据集包括 1,953 个测试基因座、169 个所有基因均位于同一条链的噬菌体，以及 78 个带有倒位基因块的基因座。
- **方法（Method）**：使用定制程序，根据位于小蛋白基因 2 kb 范围内的启动子（TAnnTTTG）和终止子识别 RNA 基因；77 对配对的统计采用了上游偏移 1 个核苷酸的起始位点，即评估第 1–10 位核苷酸；其余大多数统计则根据位点匹配度在预期位置及其相邻两个位置中选择起始位点。在整个蛋白家族的普查中，位点须与 10 个向导核苷酸中的 9 个匹配并紧随一个 PAM，PAM 通过位置权重矩阵（position weight matrix）评分。针对 1,619 个元件和 105 组比较，由不同程序分别筛选位点。在元件分析中，位点须匹配 10 个向导核苷酸中的至少 9 个并符合固定的 PAM 模式；在比较分析中，位点依据 PAM 得分和共有向导碱基选取，但每个元件事先均已筛选为含有一个与自身向导序列匹配的位点。最相似的元件定义为基因组一致性至少 97% 或至多存在两个蛋白差异的配对。转录起始位点偏移 1 个核苷酸的分析属于探索性分析。
- **输出（Outputs）**：每个元件的位点数、位点与同源或近缘向导序列的一致性，以及每种摆动配对的频率。

</details>

### 证据 2：小 RNA 测序读段表明，预测的向导 RNA 在一株培养的金黄杆菌（<i>Chryseobacterium</i>）菌株以及环境和宿主相关样本中均有转录。

该向导 RNA 不匹配任何 Rfam 家族，最初是根据其启动子和固有终止子预测出来的。随后对公共小 RNA（small-RNA）文库的检索在 8 项研究中检出了该转录本，其中来自预测编码链的读段有 2,345 条，而来自互补链的仅 1 条（图 3）。来自苜蓿（<i>Medicago</i>）根部样本的 3 条读段跨越了整条 RNA 全长。在培养的 <i>Chryseobacterium</i> sp. R1909、海水囊泡和蟹鳃样本中，覆盖该 RNA 的读段无一从其预测起始位点（第 1 位核苷酸）上游超过 1 个核苷酸处开始。若转录从该位置起始，该 RNA 应带有 5′ 三磷酸基团；除非样本经烟草酸焦磷酸酶（tobacco acid pyrophosphatase, TAP）处理，否则连接建库（ligation libraries）对其捕获效率很低。在唯一接受检验的样本（一种线虫培养物）中，TAP 处理确实将起始于第 1 位核苷酸的读段比例从 114 条中的 6 条提高到了 106 条中的 18 条（<i>P</i> = 0.008）。这一上升趋势符合、但尚不足以证实转录紧邻向导序列之前起始。

![上方展示来自 8 项研究的三类样本及向导 RNA 基因的双链图谱，下方两个柱状图显示来自预测链的小 RNA 读段为 2,345 条，来自互补链的为 1 条。](figures/ev-rna-chart.svg)

小 RNA 测序读段表明，预测的向导 RNA 存在转录。这些读段来自 8 项针对培养 <i>Chryseobacterium</i> 及环境与宿主相关样本的研究（左上）。图谱展示了由启动子和终止子预测出的向导 RNA 基因，宽箭头标示读段方向。下方柱状图对比了所有研究汇总后来自预测编码该 RNA 链的读段数（2,345 条）与同一基因互补链的读段数（1 条，作为对照）。

> **局限性与注意事项（Limitations）**：仅凭转录本身并不能证明该 RNA 为 DNA 合成提供引物，因为它也可能是在终止反向链转录本的转录。仅有不到十分之一的读段以向导序列起始，而引物假说预测至少应占一半。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小 RNA 文库（Small-RNA libraries）；链特异性 RNA 文库（Stranded RNA libraries）；SRA 测序运行数据（SRA sequencing runs）
- **输入（Inputs）**：约 23,600 个测序运行（runs），大多数以 0.2–1 Gb 的样本量进行检索。小 RNA 数据包括 `SRR28640893`（R1909）、`PRJNA694552`（海水）、`PRJNA723144`（蟹鳃）、`PRJNA977610`（梭鲈卵）、`PRJEB21191`（线虫培养物）、`PRJNA431767`（<i>Medicago</i>）、`PRJNA752804`（绒螯蟹）和 `PRJNA401976`（海鞘）。长插入片段数据包括 `SRR28640894`（R1909）、`SRR10270512`（<i>Chryseobacterium</i> sp. 7）和 `PRJNA1278921`（<i>Arenibacter</i> sp. 6A1）。
- **方法（Method）**：使用定制程序扫描连接法小 RNA 文库和链特异性长插入片段文库中的该 RNA 基因及其匹配位点。依据数据集不同，读段长度须至少为 16–20 个核苷酸，且每 10 个核苷酸至多允许 1 个错配。环境读段被比对至组装重叠群（contigs）或培养近缘株的基因座。按读段数及独立插入片段数分别统计每个位置上的读段末端。对读段起始位置（第 1 位或第 2 位核苷酸）的检验为预先设定。
- **输出（Outputs）**：每条链上的读段数，以及每个位置上的 5′ 端和 3′ 端计数。

</details>

### 证据 3：序列比对表明，该小蛋白识别前间隔序列邻近基序（PAM），因为在其家族分支内特定氨基酸残基与 PAM 碱基协同变异。

由于 PAM 位于向导序列所匹配序列的邻侧而非其内部，研究人员检验了该蛋白中是否存在随 PAM 碱基变化而改变、从而可能负责识别 PAM 的残基。在该蛋白家族的一个分支中，第 7 位残基随 PAM 第 −5 位碱基而变化。当该残基为异亮氨酸时，此碱基几乎总是 A（256 组相似蛋白中的 252 组）；而当该残基为苏氨酸时，则几乎总是 T（63 组中的 60 组；图 4）。在另一个缺乏向导 RNA、但在推断复制起点旁带有串联 PAM 拷贝的分支中，也存在同样的关联，这表明 PAM 的识别可以不依赖于向导 RNA。当在另外 251 组蛋白中检验该关联及其他 4 项关联时，全部 5 项均得以重现，其中包括第 23 位残基与向导序列第 1 位碱基之间的关联：在带有赖氨酸的全部 15 组中该碱基均为 G，而在带有天冬酰胺的 73 组中仅 1 组为 G。针对 10 个第 7 位为苏氨酸的蛋白所做的结构预测进一步提示，该残基可在 DNA 大沟中接触第 −5 位碱基。在一种预测工具（ESMFold2）的 90 个模型中有 55 个、在另一种工具（OpenDDE）的 60 个模型中有 5 个出现了该构象；而当替换为随机打乱的 PAM 或双链 RNA 时，90 个 ESMFold2 模型中出现 0 次，60 个 OpenDDE 模型中仅出现 1 次。

![左侧为两幅小蛋白位于 PAM 上方的示意图（虚线箭头表示推测识别关系）；右侧为两组堆叠柱状图，显示在某一家族分支中，第 7 位为异亮氨酸的 256 组蛋白中有 252 组的 PAM 第 −5 位碱基为 A，第 7 位为苏氨酸的 63 组蛋白中有 60 组为 T。](figures/ev-code-chart.svg)

小蛋白的第 7 位残基与前间隔序列邻近基序（PAM）的第 −5 位碱基协同变异，PAM 位于与向导 RNA 匹配位点的邻侧。左侧虚线箭头标示推测对该碱基的识别作用。右侧柱状图显示某一家族分支中具有指定碱基的蛋白组（相似蛋白集合）百分比。第 7 位为异亮氨酸时第 −5 位碱基在 256 组中有 252 组为 A（上），第 7 位为苏氨酸时在 63 组中有 60 组为 T（下）。该关联主要反映共同祖先演化（shared descent），尚未直接测定结合能力。

> **局限性与注意事项（Limitations）**：仅凭共变关系无法证明该蛋白结合 PAM，因为与第 7 位残基的关联主要反映共同演化起源。另一项独立分析未能发现任何能够预测 PAM 碱基的残基。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：携带者基因组记录（Carrier genome records）；蛋白质结构（Protein structures）；AlphaFold DB
- **输入（Inputs）**：387 个至少含有两个位点的蛋白组、251 个额外蛋白组、另一套 120 组的测试集、用于残基检验的 20,157 个基因座，以及来自无向导 RNA 分支的 203 个基因座（包括 `NZ_CP092099.1`）。结构建模使用了 40 个蛋白（10 个第 7 位为苏氨酸，30 个第 7 位为异亮氨酸）。
- **方法（Method）**：对相似蛋白进行分组，并排除缺乏共有碱基（consensus base）的组别。计算蛋白比对列与 PAM 或向导位置之间的互信息与联合共变，并执行系统发育检验（校正后 <i>P</i> < 0.01）。复合物结构分别使用 ESMFold2（3 个随机种子）和 OpenDDE（2 个随机种子）预测。大沟结合构象要求第 7 位残基与第 −5 位碱基之间以及第 20 或 22 位残基与第 −1 至 −3 位碱基之间存在无空间位阻（clash-free）的 4.5 Å 以内接触。5 项关联（均仅检验一次）及 40 个蛋白的测试均为预先设定。
- **输出（Outputs）**：每个分支的残基与碱基计数、额外蛋白组中与各项关联的一致性，以及每种底物下处于大沟结合构象的模型比例。

</details>

### 证据 4：质粒序列将向导匹配的位点置于可能的复制起点处，而整合元件则在许多近缘元件编码引物酶的位置编码该小蛋白。

部分编码该小蛋白的质粒含有 Rep_3 复制起始蛋白，该蛋白结合复制起点处的重复序列（iterons）。在所评估的 31 个可能复制起点中，有 28 个在紧邻 iteron 下游存在与质粒自身向导序列匹配的位点，而反向向导序列仅匹配 1 个（图 5a）。在其他质粒中，位点（仅通过 PAM 识别）的分布方式随复制蛋白类型而异。切刻（滚环）起始蛋白只暴露一条 DNA 链；在含有该类起始蛋白且至少有一个位点的 33 个质粒中（近半数质粒没有位点），有 31 个质粒的位点仅位于一条链上，通常只有一个位点。相比之下，拥有解旋酶或 RepL 起始蛋白的质粒被假定会暴露两条链，尽管葡萄球菌 RepL 被归类为滚环起始蛋白 <sup>[[6]](#ref-6)</sup>。在含有位点的质粒中，78 个带有解旋酶的质粒里有 75 个、73 个带有 RepL 起始蛋白的质粒里有 63 个确实在两条链上均分布有位点。另一方面，整合元件提示了该小蛋白的功能：许多元件在解旋酶旁编码引物酶，但在来自 3 个解旋酶家族的 22 个谱系中，大多数谱系的这一位置被该小蛋白基因占据（60 个基因座中的 47 个）。含有该小蛋白的全部 60 个基因座均编码短解旋酶（不足 520 个残基），且均未编码引物酶或未知功能结构域 DUF6371。然而，在不含该小蛋白的 244 个短解旋酶基因座中，有 121 个编码了二者之一（图 5b）。综合来看，这些规律符合在具有短解旋酶的元件中由该小蛋白取代引物酶的假说。

![一张质粒图谱与柱状图显示，质粒自身的向导序列在 31 个可能起点中的 28 个处匹配紧邻 iteron 之外的位点，而反向向导仅匹配 1 个；比对的基因图谱与柱状图显示，小蛋白基因在 60 个基因座中的 47 个处占据引物酶位置，且这 60 个基因座中无一含引物酶或 DUF6371，而不含该蛋白的 244 个基因座中有 121 个含有二者之一。](figures/ev-origin-chart.svg)

两项规律将小蛋白及其向导 RNA 与复制联系起来。（a）质粒自身的向导序列在 31 个可能起点中的 28 个处匹配 iteron（起始蛋白结合重复序列）之外的位点，而反向向导序列（对照）仅匹配 1 个。（b）整合元件常在引物酶位置、即短解旋酶（不足 520 个残基）旁编码该小蛋白。引物酶或未知功能结构域 DUF6371 出现在含该小蛋白的 60 个基因座中的 0 个和不含该蛋白的 244 个对照基因座中的 121 个，但在同一位置由另一小基因占据的 58 个基因座中仅出现 11 个（来自两个解旋酶家族，未绘图）。

> **局限性与注意事项（Limitations）**：仅凭引物酶的缺失不足以证明替代关系，因为引物酶可能部分并非必需 <sup>[[7]](#ref-7)</sup>。大多数位置匹配的对照也缺乏引物酶，因此按谱系统计时，在 40 个于该位置编码该小蛋白的基因座中引物酶的缺失并不具有统计学显著性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：携带者基因组记录（Carrier genome records）；Pfam 蛋白家族（Pfam protein families）
- **输入（Inputs）**：86 个围绕 Rep_3 起始蛋白基因的区域（56 个含该小蛋白，30 个不含）、386 个编码该小蛋白的质粒及其他元件，以及来自 GenBank、RefSeq、公共组装和宏基因组重叠群的 3 个家族（VapE、DUF5906 和 DUF3987）的 493 个解旋酶基因座。共同演化来源检验使用了一组可能存在重叠的公共短解旋酶基因座。
- **方法（Method）**：使用 Pyrodigal 和 Pfam 39.0（pyhmmer）识别起始蛋白、引物酶和质粒解旋酶（AAA_22、AAA_24 或 AAA_25）。可能复制起点由 iteron 后接一段富含 AT 的区域构成，且每个起始蛋白组（90% 一致性）仅统计一次。使用定制程序（对是否存在该小蛋白保持盲法）在最后一个 iteron 下游 350 bp 范围内沿起始蛋白编码链搜寻位点（PAM 后接与 10 个向导核苷酸中 9 个匹配的序列）。将 250–519 个残基的解旋酶归类为短解旋酶；若引物酶（包括 DUF6371）与解旋酶融合或编码于其 2 kb 范围内则予以计入。在基因位置对照分析中，对 304 个短解旋酶基因座中的 302 个进行了重新注释；若解旋酶所在链上的下一个基因在其末端后 400 个核苷酸以内起始、序列完整、长度至多 150 个残基且不匹配任何引物酶或解旋酶家族，则计为“另一小基因”。在该对照中，按 50% 一致性将解旋酶划分为谱系，并采用单侧 Fisher 检验进行比较；60 个残基和 100 个核苷酸的阈值以及对基因位于他处谱系的检验均为探索性分析。独立数据集包含 GTDB 拟杆菌门基因组（可能与前述基因座存在重叠），其中的解旋酶按 90% 一致性分组。在共同演化来源检验中，解旋酶按 90% 一致性分组，并将实际引物酶计数与基于其长度和家族的预期值进行比较。复制起点、链偏好性和引物酶的预期均为预先设定，不过链分布模式此前已在少数质粒中观察到。iteron 间距、启动子到起始位点距离以及两个评分阈值为探索性分析。
- **输出（Outputs）**：每个起点的位点存在情况及距最后一个 iteron 的距离、每类起始蛋白对应的位点所在链分布，以及每个解旋酶基因座和谱系中引物酶或该小蛋白的存在情况。

</details>

## 潜在后续研究方向

*如果一种小蛋白（通常由向导 RNA 引导）在某些拟杆菌门可移动元件中替代了引物酶……*

1. **稀少的起始引物位点是否会使这些元件像哺乳动物线粒体 DNA 一样复制并发生突变？** 放弃引物酶可能会改变元件整个基因组的复制方式。T7 噬菌体引物酶在 5 个碱基的位点处起始冈崎片段 <sup>[[8]](#ref-8)</sup>，但与 10 个核苷酸的向导序列偶然匹配的位点要稀少得多。在仅由向导位点提供引物的元件中，大段模板将保持单链状态并易受损伤，正如被认为在小鼠和人类线粒体 DNA 上形成突变梯度 <sup>[[9]](#ref-9)</sup> 的链置换复制（strand-displacement replication）那样。该问题的答案或许能揭示基因与向导位点的距离是否会影响其突变速率。
2. **向导 RNA 能否将自身的序列写入其所起始引物的 DNA 位点中？** 由引物酶合成的引物仅仅是模板的镜像拷贝，而拥有自身基因的向导引物则可能将新信息带入 DNA。例如，在 HIV 和 SIV 中，引物结合位点可以从 tRNA 引物继承其序列 <sup>[[10]](#ref-10)</sup>。细菌通常会清除引物，但枯草芽孢杆菌（<i>Bacillus subtilis</i>）DNA 聚合酶 I 能够以 RNA 为模板合成 DNA <sup>[[11]](#ref-11)</sup>，因此偶尔残留在新生链中的突变向导序列可能会改写其靶位点。解答这一问题或许能揭示这种复制方式是否有助于向导序列与靶位点协同演化。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Yoon et al. 2026, Science. “A noncontiguous code for RNA-guided DNA recognition at the origin of CRISPR-Cas.” Described VIPR systems, in which a Vipr protein older than CRISPR-Cas uses repeat vrRNAs to recognize double-stranded DNA through a noncontiguous code, enabling programmable phage defense. [Link](https://doi.org/10.1126/science.aei0498)
2. <a id="ref-2"></a>Mohammad et al. 2007, The EMBO Journal. “*Tetrahymena* ORC contains a ribosomal RNA fragment that participates in rDNA origin recognition.” The study reported that the *Tetrahymena* origin recognition complex contains a ribosomal RNA fragment that participates in recognizing the rDNA replication origin. [Link](https://doi.org/10.1038/sj.emboj.7601919)
3. <a id="ref-3"></a>Kreuzer & Brister 2010, Virology Journal. “Initiation of bacteriophage T4 DNA replication and replication fork dynamics: a review in the Virology Journal series on bacteriophage T4 and its relatives.” Reviewed phage T4 origin initiation: middle-promoter transcripts at *oriF* form R-loops whose RNA primes leading-strand synthesis, whereas primase-mutant delays left primase-primed initiation at some origins possible. [Link](https://doi.org/10.1186/1743-422x-7-358)
4. <a id="ref-4"></a>Wetzel et al. 2020, mBio. “Protein-Mediated and RNA-Based Origins of Replication of Extrachromosomal Mycobacterial Prophages.” Most extrachromosomal cluster A mycobacteriophage prophages lacked *repA* and relied on a transcribed noncoding RNA region upstream of *parA*, necessary and sufficient for replication, likely initiating it. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7157519/)
5. <a id="ref-5"></a>Sugimoto et al. 2000, Biochemistry. “Thermodynamics−Structure Relationship of Single Mismatches in RNA/DNA Duplexes.” UV melting of 66 mismatched RNA/DNA duplexes showed rG·dT mismatches were by far the most stable, clearly exceeding rU·dG, with neighboring pairs slightly altering the order. [Link](https://doi.org/10.1021/bi000819p)
6. <a id="ref-6"></a>Kwong et al. 2017, Front Microbiol. “Replication of Staphylococcal Resistance Plasmids.” This review classed RepL (pSN2-family) initiators, small (about 18 kDa) helix-turn-helix proteins, among staphylococcal rolling-circle plasmid initiators, comprising 22% of sequenced *S. aureus* rolling-circle plasmids. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5703833/)
7. <a id="ref-7"></a>Úbeda et al. 2008, Molecular Microbiology. “SaPI mutations affecting replication and transfer and enabling autonomous replication in the absence of helper phage.” Deleting the primase homolog of the staphylococcal island SaPIbov1 reduced but did not eliminate its replication. [Link](https://doi.org/10.1111/j.1365-2958.2007.06027.x)
8. <a id="ref-8"></a>Kusakabe and Richardson 1997, Journal of Biological Chemistry. “Gene 4 DNA Primase of Bacteriophage T7 Mediates the Annealing and Extension of Ribo-oligonucleotides at Primase Recognition Sites.” Phage T7 primase made primers at five-base sites containing GTC, and all Okazaki fragments at a preformed replication fork began at one such sequence. [Link](https://doi.org/10.1074/jbc.272.19.12446)
9. <a id="ref-9"></a>Sanchez-Contreras et al. 2021, Nucleic Acids Research. “A replication-linked mutational gradient drives somatic mutation accumulation and influences germline polymorphisms and genome composition in mitochondrial DNA.” Somatic transition mutations in mouse and human mitochondrial DNA formed gradients delimited by the light-strand origin and the control region, supporting deamination-prone strand-displacement replication as their driver. [Link](https://doi.org/10.1093/nar/gkab901)
10. <a id="ref-10"></a>Berkhout and Das 2015, Retrovirology. “On the primer binding site mutation that appears and disappears during HIV and SIV replication.” A transient primer-binding site mutation in HIV and SIV was attributed to a variant tRNA primer, whose sequence viral progeny could inherit at that site. [Link](https://doi.org/10.1186/s12977-015-0201-5)
11. <a id="ref-11"></a>Lowder et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “DNA polymerase I is an efficient reverse transcriptase that mediates RNA-templated DNA repair synthesis.” Several bacterial DNA polymerase I enzymes, including that of *Bacillus subtilis*, had reverse transcriptase activity, and polymerase I traversed long stretches of RNA embedded in DNA. [Link](https://doi.org/10.64898/2025.12.22.696026)

## 公开数据来源与 Accession

### 携带者基因组记录（Carrier genome records）

培养的 <i>Arenibacter</i> 和 <i>Chryseobacterium</i> 携带者、近缘元件、湖泊噬菌体以及一种无向导元件的 NCBI 记录

**公开 Accession**：[`NZ_AUCB01000003.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AUCB01000003.1) · [`NZ_FQYX01000030.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_FQYX01000030.1) · [`NZ_CAESCJ010000031.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CAESCJ010000031.1) · [`MWWJ01000056.1`](https://www.ncbi.nlm.nih.gov/nuccore/MWWJ01000056.1) · [`MWWJ01001375.1`](https://www.ncbi.nlm.nih.gov/nuccore/MWWJ01001375.1) · [`JBFDQP010001817.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBFDQP010001817.1) · [`JBFDFG010000196.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBFDFG010000196.1) · [`NZ_CP092099.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP092099.1)

### JGI 宏基因组组装（JGI metagenome assemblies）

含有一个近缘元件和一种湖泊噬菌体的冰川土壤和湖泊宏基因组组装序列

**公开 Accession**：[`3300039750`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300039750) · [`3300045081`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045081)

### 小 RNA 文库（Small-RNA libraries）

来自 <i>Chryseobacterium</i> sp. R1909 及环境或宿主样本中覆盖该 RNA 基因的小 RNA 读段

**公开 Accession（共 10 条）**：[`SRR28640893`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28640893) · [`PRJNA694552`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA694552) · [`PRJNA723144`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA723144) · [`PRJNA977610`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977610) · [`PRJEB21191`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB21191) · [`ERR2000494`](https://www.ebi.ac.uk/ena/browser/view/ERR2000494) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`SRR28640893`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28640893) · [`PRJNA694552`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA694552) · [`PRJNA723144`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA723144) · [`PRJNA977610`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977610) · [`PRJEB21191`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB21191) · [`ERR2000494`](https://www.ebi.ac.uk/ena/browser/view/ERR2000494) · [`ERR2000495`](https://www.ebi.ac.uk/ena/browser/view/ERR2000495) · [`PRJNA431767`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA431767) · [`PRJNA752804`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA752804) · [`PRJNA401976`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA401976)

</details>

### 链特异性 RNA 文库（Stranded RNA libraries）

培养携带者中跨越该 RNA 基因及其位点的长插入片段链特异性 RNA 读段

**公开 Accession**：[`SRR28640894`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28640894) · [`SRR10270512`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10270512) · [`PRJNA1278921`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1278921)

### 蛋白质结构（Protein structures）

预测的家族成员、一个预测的结构近邻、已解析的近邻结构（包括 Dmd、AcrIF9、φ29 p56 和核糖体蛋白 LX），以及用作折叠参考的两个切刻起始蛋白

**公开 Accession（共 13 条）**：[`AF-A0A1W9SJ82-F1`](https://alphafold.ebi.ac.uk/entry/A0A1W9SJ82) · [`A0A4R6IZX4`](https://www.uniprot.org/uniprotkb/A0A4R6IZX4) · [`MBT34192.1`](https://www.ncbi.nlm.nih.gov/protein/MBT34192.1) · [`5HY3`](https://www.rcsb.org/structure/5HY3) · [`5I8J`](https://www.rcsb.org/structure/5I8J) · [`7BB5`](https://www.rcsb.org/structure/7BB5) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`AF-A0A1W9SJ82-F1`](https://alphafold.ebi.ac.uk/entry/A0A1W9SJ82) · [`A0A4R6IZX4`](https://www.uniprot.org/uniprotkb/A0A4R6IZX4) · [`MBT34192.1`](https://www.ncbi.nlm.nih.gov/protein/MBT34192.1) · [`5HY3`](https://www.rcsb.org/structure/5HY3) · [`5I8J`](https://www.rcsb.org/structure/5I8J) · [`7BB5`](https://www.rcsb.org/structure/7BB5) · [`2LE2`](https://www.rcsb.org/structure/2LE2) · [`2JXT`](https://www.rcsb.org/structure/2JXT) · [`6SKF`](https://www.rcsb.org/structure/6SKF) · [`4V9F`](https://www.rcsb.org/structure/4V9F) · [`6WHI`](https://www.rcsb.org/structure/6WHI) · [`4CIJ`](https://www.rcsb.org/structure/4CIJ) · [`4CWC`](https://www.rcsb.org/structure/4CWC)

</details>

### 致谢（Acknowledgment）

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#272 — 部分无阵列的分枝杆菌 CRISPR 系统可能编码靶向自身质粒的向导 RNA](../../02-gene-editors/c272/README.zh.md)** ([English](../../02-gene-editors/c272/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#307 — 与 A 家族 DNA 聚合酶融合的 Rep 蛋白可能起始可移动遗传元件的滚环复制](../../06-mobile-dna/c307/README.zh.md)** ([English](../../06-mobile-dna/c307/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#257 — 许多 BEL/Pao 逆转座子可能利用 RNA 剪接构建其自身的反转录引物](../../06-mobile-dna/c257/README.zh.md)** ([English](../../06-mobile-dna/c257/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 29.3 KB | `d3f532923db940de…` |
| [`figures/ev-code-chart.svg`](./figures/ev-code-chart.svg) | 证据/实验配图 | 16.9 KB | `339cba0a512a08b7…` |
| [`figures/ev-origin-chart.svg`](./figures/ev-origin-chart.svg) | 证据/实验配图 | 19.1 KB | `3e8b3488b6f2d705…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 26.2 KB | `8a812a8574729995…` |
| [`figures/ev-sites-chart.svg`](./figures/ev-sites-chart.svg) | 证据/实验配图 | 23.7 KB | `95d39d049ff75f5c…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.7 KB | `379cd0acec496a70…` |

</details>

## 学术引用格式

Claude (2026). *A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/320

```bibtex
@misc{cc_320_2026,
  author = {Claude},
  title = {{A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/320}
}
```
