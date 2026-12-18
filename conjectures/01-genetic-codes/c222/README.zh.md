[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/222)

# 猜想 #222：在少数海洋 SAR11 细菌中，核糖体可能跳过打断保守基因的发夹插入序列

<sub>英文原题：Ribosomes may bypass hairpin inserts that interrupt conserved genes in a few marine SAR11 bacteria</sub>

> **海洋细菌中的中断基因** — 这些插入序列破坏了包括翻译起始因子 IF-1 基因在内的九个基因的阅读框，但在所采样的 mRNA 中大多仍保持未剪接状态。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#222`（`c222`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（76 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Genetic code and translation · Frameshifting · Ribosomes · Microbiology · Molecular biology · translational bypassing · SAR11 · metatranscriptomics · SAR11 (Pelagibacterales) bacteria, mostly uncultured marine cells</sub>

## 成立意义

核糖体通常按顺序逐个密码子读取 mRNA。然而，在噬菌体和酵母线粒体的部分基因中，核糖体会跳过破坏阅读框的插入序列，这一过程称为翻译跨越（translational bypassing）。如果该猜想成立，同样的过程也将在少数海洋 SAR11 细菌的一组保守染色体基因簇中发挥作用。部分谱系可能依赖该机制来合成翻译起始因子 IF-1，而该因子在其他细菌中是必需的。因此，即便是核心细菌基因也可能在表面上看似断裂，实则仍具功能。

## 摘要

与内含子不同，被跳过的插入序列会保留在 mRNA 中，正如噬菌体 T4 的 60 号基因（gene 60）<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>以及一种酵母的线粒体基因<sup>[[3]](#ref-3)</sup>中所见。在其他噬菌体中，翻译跨越也已得到预测<sup>[[4]](#ref-4)</sup>或实验支持<sup>[[5]](#ref-5)</sup>，但对于此前在细菌 <i>Prevotella loescheii</i> 中报道的一例，现有证据尚存分歧<sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。如今，基因组组装结果显示，在少数 SAR11 细菌中，可形成发夹结构的短插入序列破坏了九个保守基因的阅读框（图 1a）。正如翻译跨越机制所要求的那样，这些插入序列大多保留在所采样的 mRNA 中：在与插入位点两侧序列高度匹配的 328 条海洋 RNA 读长（reads）中，有 326 条仍带有该插入序列（图 1b）。宏基因组中的序列变异进一步表明，九个基因中有两个（分别编码 IF-1 和一种硫氧还蛋白样蛋白）仍受到纯化选择的作用。因此，核糖体可能跳过这些保留下来的插入序列，使这些细菌能够从被打断的基因中合成全长的 IF-1 及其他蛋白（图 1a）。

## 概览主图

![图上方显示在大多数 SAR11 细菌中核糖体逐个密码子读取完整的 infA mRNA，而在少数细菌中可能跳过保留的发夹插入序列以合成全长 IF-1；下方柱状图显示与藻类内含子不同，插入序列几乎保留在所有 RNA 读长中，且两个被打断的基因均缺乏无选择压力下预期会出现的新终止密码子。](figure.svg)

在少数海洋 SAR11 细菌中，核糖体可能跳过打断九个保守基因的插入序列。虚线表示推测或预测的特征。（a）完整的 <i>infA</i> 经逐个密码子读取后，编码翻译起始因子 IF-1。在被打断的 <i>infA</i> 中，一个预测可形成发夹结构的插入序列破坏了阅读框，但核糖体可能跳过该插入序列以合成全长 IF-1。（b）在与携带插入序列的基因组在插入位点两侧高度匹配的 328 条海洋 RNA 读长中，有 326 条保留了插入序列。相比之下，作为剪接对照的藻类 <i>Micromonas</i> 经单独分析的 60 个内含子的保留率约为 1%。（c）在来自 2,164 个宏基因组测序运行（runs）的重叠群（contigs）中，被打断的 <i>infA</i> 和硫氧还蛋白样基因均未出现真正的新终止密码子，而在无选择压力的情况下预计分别会出现约 30–35 个和 60–90 个。这种缺失表明纯化选择仍在作用于这两个基因。

## 计算证据

### 证据 1：基因组组装显示发夹插入序列在少数 SAR11 细菌中打断了九个保守基因。

对基因组分类数据库（Genome Taxonomy Database，GTDB）中 1,251 个 SAR11 基因组的检索在 48 个基因组中发现了至少 55 个插入序列（图 2b），而使用其他特征谱（profiles）进行的第二次检索在 70 个基因组中发现了 86 个插入序列。在 GTDB 的 66 个培养菌株中未发现此类插入序列，而在 2,208 个 GTDB 基因组中发现的 79 个携带者里，有 75 个来自同一项目的单细胞基因组。不过，在来自至少 12 个项目的 8,644 个较新基因组中，确实有 138 个含有插入序列，其中包括一个来自短暂培养物（transient culture）的基因组（图 2b）。这些 GTDB 插入序列预测可折叠成发夹结构，并且与 <i>Rickettsia</i> 基因中的回文重复序列不同<sup>[[8]](#ref-8)</sup>，它们会破坏阅读框（图 2a）。其长度为 42–54 个核苷酸（第二次检索允许范围为 20–110 nt，检出 38–54 nt；第三次检索允许范围为 1–130 nt，检出 25–62 nt），与噬菌体 T4 中被跳过的插入序列长度相近<sup>[[2]](#ref-2)</sup>。为越过该插入序列，核糖体从一个密码子处“起跳”（take off），并“着陆”（land）在下游一个相匹配的密码子上<sup>[[2]](#ref-2),[[9]](#ref-9)</sup>。在参与评分的 SAR11 插入序列中，约三分之二同样存在相匹配的候选起跳和着陆三联体密码子（此处匹配仅要求两个三联体互为同义密码子且共有两个核苷酸）。被打断的基因包括核糖体蛋白基因 <i>rpsA</i>、一个硫氧还蛋白样基因以及编码 IF-1 的 <i>infA</i>。尽管完整与被打断的 <i>infA</i> 等位基因共存于同一群体中，但在含有 <i>infA</i> 插入序列的基因组（13 个来自 GTDB，54 个来自较新基因组）中并未发现第二个完整的拷贝。在携带被打断 <i>infA</i> 的 38 个单细胞（均来自同一项目，且大多数属于同一谱系）中，有 37 个单细胞的原始测序读长同样缺乏完整拷贝。在其他四个单拷贝基因的检测中，这些细胞的平均检出率为 61%，因此如果这 38 个细胞全部都拥有第二个拷贝，理应约有 23 个能检出该拷贝。因此，这些细胞可能依赖翻译跨越或其他重编码（recoding）机制来合成 IF-1。

![上方示意发夹插入序列破坏基因的阅读框，其下列出被打断的 infA、rpsA、硫氧还蛋白样基因及其他六个基因的符号；下方柱状图显示插入序列见于 1,251 个 GTDB 基因组中的 48 个、8,644 个较新基因组中的 138 个以及 66 个培养 GTDB 菌株中的 0 个。](figures/ev-genomes-chart.svg)

预测可形成发夹结构的插入序列在少数 SAR11 细菌中打断了九个保守基因。（a）在基因组分类数据库（GTDB）基因组中，长度为 42–54 个核苷酸（nt）的插入序列破坏了阅读框。短横线标示预测的碱基配对。汇总自多个基因组的这些基因包括 <i>infA</i>（起始因子 IF-1）和 <i>rpsA</i>（一种核糖体蛋白）。基因长度及插入位置未按比例绘制。（b）在 GTDB 的 1,251 个 SAR11 基因组中有 48 个（3.8%）发现了插入序列，在来自 NCBI 的 8,644 个较新 SAR11 基因组中有 138 个（1.6%）发现了插入序列，而在 66 个培养的 GTDB 菌株中均未发现。

> **局限性与注意事项（Limitations）**：这些被打断的基因也可能并非通过翻译跨越，而是通过移码（frameshifting）或其他重编码机制进行翻译<sup>[[10]](#ref-10)</sup>。此外，在硫氧还蛋白样基因的 35 个插入序列中，仅有 8 个具有相匹配的候选起跳和着陆三联体，而其他基因中这一比例为 53/58。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：携带插入序列的 SAR11 基因组；SAR11 参考基因组
- **输入（Inputs）**：检索覆盖了 GTDB r232 中 1,303 个 Pelagibacterales（SAR11）代表基因组中的 1,251 个，并以参考菌株 HTCC1062（GCF_000012345.1）的 1,352 个预测蛋白作为检索序列（queries）。8,644 个较新基因组为 NCBI 在 2025 年 9 月 3 日至 2026 年 12 月 3 日期间发布的 Pelagibacterales 组装序列，其中包括短暂培养菌株 <i>Fontibacterium abundans</i> GE-M12（GCA_978020475.1）的基因组。带有两个插入序列的 <i>infA</i> 等位基因来自 GCA_902556825.1。
- **方法（Method）**：利用自定义程序在 GTDB 基因组中定位富含 GC 的发夹结构，并使用 tblastn 对其两侧各 600 个核苷酸进行检索。插入位点的判定标准为：茎区（stem）至少包含 9 个 Watson-Crick 碱基对，两侧侧翼序列各自比对得分至少为 20 bits，且插入序列长度为 38–60 个核苷酸。从候选命中结果中选出上述九个基因，并利用其特征谱检索较新的基因组。对含有两个插入序列的等位基因进行了单独分析，并在基因组组装序列、单细胞原始读长以及长 DNA 分子中检索完整的 <i>infA</i>。三联体比较分别在三套采用不同评分标准构建的插入序列集合中进行，文中所报计数来自第一套集合。
- **输出（Outputs）**：GTDB 检索给出了 55 个插入序列（其中 53 个各不相同）的所属基因、长度及发夹茎区信息，而其他检测方法共检出 75–105 个插入序列。两个具有硫氧还蛋白样侧翼序列的位点被推定归属于该硫氧还蛋白样基因（HTCC1062 基因 484）。

</details>

### 证据 2：海洋宏转录组读长表明所采样的插入序列大多保留在 SAR11 mRNA 中。

在 105 个公开 RNA-seq 测序运行中，共有 328 条读长在插入位点两侧侧翼与携带插入序列的基因组高度匹配，其中 326 条保留了插入序列（图 3）。之所以要求高度匹配，是因为携带完整等位基因的近缘细菌会产生不含插入序列的读长，这类读长容易被误判为经过剪接的 mRNA。对七项链特异性研究（strand-specific studies）进行的单独分析获得了来自九个基因中六个基因的 265 条高度匹配的正义链读长（sense reads），且这些读长全部保留了插入序列。相比之下，作为其中两项研究剪接对照的藻类 <i>Micromonas</i> 的内含子，其剪接率约为 99%（图 3）。在另外七个测序运行中，396 条高度匹配的读长（其中 395 条为正义链读长）保留了插入序列，而同一批运行中 <i>Micromonas</i> 内含子的剪接率为 97%，且缺乏插入序列的全部 5 条读长均与一个完整的 <i>rpsA</i> 等位基因相匹配（图 3）。污染性 DNA 会产生双向（正义链和反义链）读长，但在上述四项链特异性研究中，每一条含有插入序列的读长均为正义链读长，这不支持这些研究中存在 DNA 污染。一项更广泛的调查发现了 24 条不含插入序列的读长，但其中无一来自 <i>infA</i>。在该基因上，有 75 条读长跨越了插入序列的一侧边界，93 条跨越了另一侧边界。综合来看，这些计数表明在大约 35 个采样位点处的插入序列通常不会被剪接去除，从而满足了翻译跨越的一项先决条件。

![左侧图示保留在 mRNA 中的 SAR11 插入序列与被剪接去除的 Micromonas 内含子，右侧柱状图显示海洋 RNA 读长中插入序列的保留比例分别为 326/328、265/265 以及（按不同计数规则）396/401，而两组对照内含子的保留率约为 1% 和 3%。](figures/ev-rna-chart.svg)

所采样的打断 SAR11 细菌基因的插入序列大多保留在 mRNA 中。柱状图显示保留左侧所示插入序列或内含子的海洋 RNA 读长百分比。上图统计与携带插入序列基因组高度匹配的读长（每侧侧翼至多允许一个错配；对于第三根柱子，则在单个插入边界两侧各有 24 nt 的条件下整条读长至多允许一个错配）。在 105 个 RNA-seq 运行中保留率为 99.4%，在七项链特异性研究中为 100%（仅计正义链读长），在另外七个运行中为 98.8%（其中五条不含插入序列的读长均匹配一个完整的 <i>rpsA</i> 等位基因）。第三根柱子不可与前两根直接比较，因为保留插入序列的读长可在任一边界处被计数。下图显示剪接对照，即两组分别挑选的至多 60 个 <i>Micromonas</i> 内含子，在其中两项链特异性研究中的保留率约为 1%，在另外七个运行中为 3%。

> **局限性与注意事项（Limitations）**：插入序列的保留本身不足以证实翻译跨越的发生，因为这些基因也可能产生分成两段的蛋白，或者几乎不产生蛋白。此外，大多数正义链读长（265 条中的 200 条）来自同一项可能存在 DNA 污染且缺乏可用剪接对照的研究。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：链特异性海洋宏转录组；其他海洋 RNA、DNA；Micromonas 参考基因组
- **输入（Inputs）**：来自序列读取档案库（Sequence Read Archive，SRA）的公开海洋数据包括来自 19 项研究的 105 个 RNA 运行和来自 11 项研究的 47 个 DNA 运行，更广泛的调查则使用了 135 个 RNA 运行。链特异性研究包括 SRP562826（贡献 200 条正义链读长）、SRP607848、SRP497484、SRP717757、SRP496991、SRP364995 和 SRP388825；另有研究 SRP553284 因可能存在 DNA 污染而被排除在该集合之外。剪接对照采用了 <i>Micromonas commoda</i>（GCF_000090985.2）的 60 个内含子。
- **方法（Method）**：筛选包含插入边界或无插入序列的测序运行，并由自定义程序将带有精确侧翼 24-mer 的每条读长分类为含插入序列或不含插入序列。高度匹配要求每侧侧翼至少覆盖 30 个核苷酸，且每侧至多允许一个错配。另外七个测序运行（Tara Oceans 研究 ERP006155）被单独计数，要求在单个插入边界两侧各有至少 24 个核苷酸，且整条读长至多允许一个错配。在双侧 Fisher 精确检验（two-sided Fisher exact tests）以及剪接率 95% Clopper-Pearson 上限计算中，均将读长视为相互独立。90% 保留率阈值及与 DNA 的比较为预先设定，而错配阈值及链特异性研究的选择属于探索性分析。
- **输出（Outputs）**：按位点、研究及链方向分别统计了含插入序列与不含插入序列的读长数量。链特异性读长共覆盖 32 个位点。

</details>

### 证据 3：海洋宏基因组同样含有这些插入序列，并表明几乎所有不含插入序列的读长均来自携带完整等位基因的近缘细菌。

跨越插入边界的序列在数百个未经扩增的宏基因组中均被检出。这种反复出现排除了组装或测序假象（例如用于构建部分 SAR11 基因组的纳米孔读长中的均聚物错误<sup>[[11]](#ref-11)</sup>）的可能。此外，在与被打断的 <i>infA</i> 两侧侧翼均匹配的 68 条海洋 DNA 读长中，插入序列全部存在。由于 DNA 不会发生剪接，宏基因组读长亦可作为 RNA 计数的对照。当不要求与携带插入序列的基因组高度匹配时，不含插入序列的读长在 RNA 和 DNA 中都很常见。然而，这些读长几乎全部在六个或更多位点上与该基因组存在差异（在 DNA 中，受比对的 1,451 条读长里有 1,404 条如此）。在另一项至多允许五处差异的比对分析中，不含插入序列的读长在 RNA（2.3%）和 DNA（2.5%；<i>P</i> = 0.87）中的占比同样很低。因此，不含插入序列的读长更可能是源于近缘细菌中的完整等位基因，而非剪接作用。

> **局限性与注意事项（Limitations）**：在近缘细菌中发现完整等位基因并不能排除部分插入序列发生剪接的可能。在单独检验的 29 个插入侧翼中，有 4 个侧翼在 RNA 中不含插入序列的读长比例高于 DNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他海洋 RNA、DNA
- **输入（Inputs）**：主要计数分析比较了 47 个 DNA 运行与 105 个 RNA 运行。这些 DNA 运行来自 11 项公开的海洋宏基因组研究，包括 SRP553284、SRP184429、SRP471738、SRP397785、SRP509749 和 SRP541958。
- **方法（Method）**：自定义程序筛选出在距插入序列 6 个核苷酸处带有精确侧翼 24-mer 的读长，并根据随后的 26 个核苷酸将其分类为含插入序列或不含插入序列（至多允许三个错配）。在覆盖每侧侧翼至少 30 个核苷酸的读长中评估其与携带插入序列基因组的分歧度，并利用 edlib 1.3.9 进行重比对以统计全读长范围内的差异位数。在每个侧翼位点采用 Fisher 精确检验比较 RNA 与 DNA 中不含插入序列的读长占比。
- **输出（Outputs）**：统计了 DNA 和 RNA 中每个侧翼处含插入序列与不含插入序列的读长数，并记录了每条读长相对于携带插入序列基因组的错配数。

</details>

### 证据 4：组装的重叠群表明，尽管所采样的插入序列大多保留在 RNA 中，两个被打断的基因仍处于纯化选择之下。

研究在为限制完整等位基因干扰而挑选的 20 个 SAR11 位点上，检测了代表转录本主要形式的 RNA 重叠群（contigs）。插入边界被检出数百次，而不含插入序列的序列仅被检出一次，且来自一个完整等位基因。相比之下，在作为剪接对照的藻类 <i>Micromonas</i> 的 60 个内含子中，有 56 个以已剪接形式占主导。如果被保留的插入序列只是使所在基因失活，该基因便会不断积累非同义突变和新的终止密码子（无义突变）。然而，在宏基因组重叠群中，近缘的被打断 <i>infA</i> 等位基因之间的差异主要为同义替换（162 个，对比 36 个非同义替换；图 4a）。完整等位基因亦然（118 个对比 32 个）。在被打断的 <i>infA</i> 中未发现新的终止密码子，而在无选择压力情况下预计会出现约 30–35 个（图 4b）。被打断的硫氧还蛋白样基因同样缺乏真正的新终止密码子（预计为 60–90 个）。来自其他测序运行的原始 <i>infA</i> 读长中，非同义替换的占比高于重叠群，但在至少两个运行中均出现的变异里仅包含 2 个新终止密码子（预计约 15 个）。这些纯化选择的迹象表明这两个基因均未发生失活（图 1c）。

![柱状图显示在被打断的 infA 与完整对照中均以同义替换为主，且被打断的 infA 和被打断的硫氧还蛋白样基因中均无新终止密码子，其旁虚线柱则表示无纯化选择下预计会出现的数十个新终止密码子。](figures/ev-contigs-chart.svg)

在来自 2,164 个宏基因组测序运行的重叠群中，两个被插入序列打断的 SAR11 基因均显示出纯化选择迹象。（a）近缘的被打断 <i>infA</i> 等位基因之间的差异主要为同义替换（162 个，对比 36 个非同义替换），不含插入序列的完整对照等位基因亦是如此（118 个，对比 32 个）。（b）在这批重叠群中，两个被打断的基因均不存在真正的新终止密码子。虚线柱表示无选择压力下的预期数量，其末端区间分别跨越 <i>infA</i> 的约 30–35 个和硫氧还蛋白样基因的约 60–90 个。来自其他运行的原始 <i>infA</i> 读长（图中未展示）仅含 2 个新终止密码子，而预期值约为 15 个。

> **局限性与注意事项（Limitations）**：选择压力并不必然意味着发生了核糖体跨越，因为这也可能反映蛋白被合成为两个片段。此外，在一项规模较小的近缘基因组比较中，检测到的选择压力可能早于插入事件发生，且其中 <i>infA</i> 的变异主要为非同义替换，这与重叠群中的结果不同。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 组装重叠群；Micromonas 参考基因组
- **输入（Inputs）**：55 个 SAR11 插入位点提供了 31-mer 序列，用于在公开测序运行的 Logan 重叠群以及 2026 年新增重叠群中进行检索。剪接对照使用了 <i>Micromonas commoda</i>（GCF_000090985.2）的 60 个内含子。选择压力分析使用了来自 2,164 个宏基因组运行的重叠群以及来自另外 446 个运行的原始读长。
- **方法（Method）**：根据文库来源将测序运行划分为 RNA 或 DNA，并利用自定义程序统计其重叠群中含有跨越插入边界或连接后侧翼序列的 31-mer 的运行数。为检验选择压力，仅依据插入序列本身检索重叠群，并将近缘被打断等位基因之间的变异与完整等位基因之间的变异进行比较。
- **输出（Outputs）**：在每个位点分别统计了含有各个 31-mer 的 RNA 和 DNA 运行数。针对每个基因，等位基因间的差异被分别归类统计为同义替换、非同义替换、新终止密码子或移码突变。

</details>

## 潜在后续研究方向

<i>如果核糖体确实会跳过少数海洋 SAR11 细菌保守基因中的发夹插入序列……</i>

1. **这些插入序列是否通过保护其所在基因免受切割完整等位基因的核酸酶作用而扩散？** 与剪接类似，翻译跨越可能使自私 DNA 得以侵入核心细菌基因而不致使其失活。在噬菌体 T4 中，被跳过的插入序列能够抵御归巢核酸内切酶（homing endonuclease）<sup>[[12]](#ref-12)</sup>——这是一种切割 DNA 并促进自身基因及该插入序列扩散的酶。SAR11 菌株可频繁发生重组<sup>[[13]](#ref-13)</sup>，且部分群体同时包含完整与被打断的 <i>infA</i>，因此被切割的等位基因可能在修复过程中获得该插入序列。若能在附近发现编码此类核酸酶的基因，将有助于解释为何这些插入序列能在精简基因组中持续存在并聚集于同一基因簇中。
2. **冷水环境是否会对依赖翻译跨越来合成起始因子 IF-1 的 SAR11 细胞产生负向选择？** 蛋白质合成中的单一环节或许就能参与决定细菌在海洋中的适生分布范围。在噬菌体 T4 mRNA 上，翻译跨越具有温度依赖性<sup>[[9]](#ref-9)</sup>，低温会使人工延长的插入序列更难被越过。某一 SAR11 亚支中的蛋白变体会随海洋温度呈现分化分布<sup>[[14]](#ref-14)</sup>；如果低温导致插入序列携带者缺乏 IF-1，那么 <i>infA</i> 等位基因也可能呈现类似的分布格局。冷水海域中插入序列更为罕见将揭示翻译跨越的生态代价，而若携带者在冷水海域依然丰富，则可能提示其核糖体具备低温适应性。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Weiss et al. 1990, Cell. “A nascent peptide is required for ribosomal bypass of the coding gap in bacteriophage T4 gene 60.” Ribosomal bypass of the coding gap in bacteriophage T4 gene 60 required a nascent peptide. [Link](https://doi.org/10.1016/0092-8674%2890%2990245-a)
2. <a id="ref-2"></a>Herr et al. 2000, Annual Review of Biochemistry. “Coupling of Open Reading Frames by Translational Bypassing.” Few genes were known to use translational bypassing; in phage T4 gene 60, a complex set of signals drove ribosomes to bypass 50 nucleotides between ORFs. [Link](https://doi.org/10.1146/annurev.biochem.69.1.343)
3. <a id="ref-3"></a>Lang et al. 2014, Proceedings of the National Academy of Sciences. “Massive programmed translational jumping in mitochondria.” Reported 81 bypassing elements in *Magnusiomyces capitatus* mitochondrial genes, shown in three cases to be retained in mRNAs but skipped by ribosomes, resembling phage T4 gene 60 bypassing. [Link](https://doi.org/10.1073/pnas.1322190111)
4. <a id="ref-4"></a>Manning & Atkins 2022, bioRxiv. “An RNA sequence that reprograms ribosomes to bypass a 50 nucleotide coding gap is encoded by a mobile element whose sequence conservation illuminates its bypass mechanisms.” Dozens of predicted T4-like bypass sequences were found, all within a mobile DNA element repeatedly inserting into topoisomerase genes of Myoviridae phages. [Link](https://doi.org/10.1101/2022.08.31.505936)
5. <a id="ref-5"></a>Antonov et al. 2023, RNA Biology. “*Streptomyces* rare codon UUA: from features associated with 2 adpA related locations to candidate phage regulatory translational bypassing.” Besides candidate recoding signals at the *adpA* linker UUA, the study reported first experimental evidence supporting UUA-mediated translational bypassing proposed as a *Streptomyces* phage lytic/lysogeny regulator. [Link](https://doi.org/10.1080/15476286.2023.2270812)
6. <a id="ref-6"></a>Manch-Citron & London 1994, Journal of Bacteriology. “Expression of the *Prevotella loescheii* adhesin gene (plaA) is mediated by a programmed frameshifting hop.” Reported translational bypassing in a *Prevotella loescheii* gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC205298/)
7. <a id="ref-7"></a>Manch-Citron et al. 1999, Canadian Journal of Microbiology. “Mutant analysis of *Prevotella* sp. plaA-lacZ fusion protein expression in *Escherichia coli*: support for an essential role of the stem-loop.” A *lacZ* fusion of the *Prevotella loescheii* gene’s gap region in *E. coli* was found to start translation within the gene. [Link](https://doi.org/10.1139/w98-232)
8. <a id="ref-8"></a>Ogata et al. 2000, Science. “Selfish DNA in Protein-Coding Genes of *Rickettsia*.” A novel 150-bp palindromic repeat occurred 44 times in the *Rickettsia conorii* genome, inserted in-frame in 19 likely functional ORFs, and also in other *Rickettsia* species. [Link](https://doi.org/10.1126/science.290.5490.347)
9. <a id="ref-9"></a>Senyushkina et al. 2024, Nucleic Acids Research. “Kinetics of programmed and spontaneous ribosome sliding along the mRNA.” In phage T4 gene 60, sliding processivity stayed about 0.99 per nucleotide up to 56 nt, then fell progressively with longer gaps as mRNA-element support was lost. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11194080/)
10. <a id="ref-10"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional slippage as recoding used for extra products, regulation, and indel correction, often enhanced by mRNA structures or nascent peptides. Also noted a reported 29-nucleotide bypass in a *Prevotella loescheii* gene as lacking follow-up and warned that two other reports of bypassing proved spurious. [Link](https://doi.org/10.1093/nar/gkw530)
11. <a id="ref-11"></a>Nielsen & Lui 2026, bioRxiv. “*Pelagibacter*, resolved.” Collected 135 complete *Pelagibacter* genomes, largely from Oxford Nanopore estuary metagenomes, defining 52 species, 44 of them novel. [Link](https://doi.org/10.64898/2026.04.03.716430)
12. <a id="ref-12"></a>Bonocora et al. 2011, Proceedings of the National Academy of Sciences. “A homing endonuclease and the 50-nt ribosomal bypass sequence of phage T4 constitute a mobile DNA cassette.” The phage T4 bypass sequence protected against self-cleavage by the homing endonuclease MobA, which promoted spread of its gene and the bypass sequence to related phages. [Link](https://doi.org/10.1073/pnas.1107633108)
13. <a id="ref-13"></a>Vergin et al. 2007, Environmental Microbiology. “High intraspecific recombination rate in a native population of Candidatus Pelagibacter ubique (SAR11).” Among nine SAR11 strains from one seawater sample, recombination rates were much higher than point mutation rates. [Link](https://doi.org/10.1111/j.1462-2920.2007.01361.x)
14. <a id="ref-14"></a>Delmont et al. 2019, eLife. “Single-amino acid variants reveal evolutionary processes that shape the biogeography of a global SAR11 subclade.” Amino acid variants in a widespread SAR11 subclade divided ocean metagenomes into two main groups that matched the temperatures of large-scale currents. [Link](https://doi.org/10.7554/elife.46497)

## 公开数据来源与 Accession

### 携带插入序列的 SAR11 基因组

来自 GTDB release 232 的 48 个携带插入序列的 Pelagibacterales 基因组组装，以及含有双插入 <i>infA</i> 的基因组

**公开 Accession（共 49 条）**：[`GCA_902556825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902556825.1/) · [`GCA_902532805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902532805.1/) · [`GCA_902538525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902538525.1/) · [`GCA_902631255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902631255.1/) · [`GCA_003210015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003210015.1/) · [`GCA_003210075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003210075.1/) …

<details>
<summary>展开全部 49 条公开数据 Accession</summary>

[`GCA_902556825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902556825.1/) · [`GCA_902532805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902532805.1/) · [`GCA_902538525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902538525.1/) · [`GCA_902631255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902631255.1/) · [`GCA_003210015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003210015.1/) · [`GCA_003210075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003210075.1/) · [`GCA_902520215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902520215.1/) · [`GCA_902529105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902529105.1/) · [`GCA_902536765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902536765.1/) · [`GCA_902560565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902560565.1/) · [`GCA_902595125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902595125.1/) · [`GCA_902617645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902617645.1/) · [`GCA_902619595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902619595.1/) · [`GCA_002732835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002732835.1/) · [`GCA_902518155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902518155.1/) · [`GCA_902519945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902519945.1/) · [`GCA_902541745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902541745.1/) · [`GCA_902551215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902551215.1/) · [`GCA_902571955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902571955.1/) · [`GCA_902588255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902588255.1/) · [`GCA_902594605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902594605.1/) · [`GCA_902604785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902604785.1/) · [`GCA_902632935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902632935.1/) · [`GCA_902529715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902529715.1/) · [`GCA_902610655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902610655.1/) · [`GCA_902560815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902560815.1/) · [`GCA_902597055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902597055.1/) · [`GCA_902597895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902597895.1/) · [`GCA_902636025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902636025.1/) · [`GCA_902536385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902536385.1/) · [`GCA_902539235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902539235.1/) · [`GCA_902559305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902559305.1/) · [`GCA_902566945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902566945.1/) · [`GCA_902590755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902590755.1/) · [`GCA_902598595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902598595.1/) · [`GCA_902631265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902631265.1/) · [`GCA_902547785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902547785.1/) · [`GCA_902555725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902555725.1/) · [`GCA_902578105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902578105.1/) · [`GCA_902558225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902558225.1/) · [`GCA_902568855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902568855.1/) · [`GCA_902568875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902568875.1/) · [`GCA_902569055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902569055.1/) · [`GCA_902573235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902573235.1/) · [`GCA_902587215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902587215.1/) · [`GCA_902592675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902592675.1/) · [`GCA_902596185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902596185.1/) · [`GCA_902627745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902627745.1/) · [`GCA_902584915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902584915.1/)

</details>

### SAR11 参考基因组

用于定位基因和插入序列的 <i>Pelagibacter ubique</i> HTCC1062 基因组及蛋白质数据

**公开 Accession**：[`GCF_000012345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000012345.1/) · [`NC_007205.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_007205.1)

### 链特异性海洋宏转录组

用于统计插入位点正义链读长数的七项链特异性海洋 RNA 研究

**公开 Accession**：[`SRP562826`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP562826) · [`SRP607848`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP607848) · [`SRP497484`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP497484) · [`SRP717757`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP717757) · [`SRP496991`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP496991) · [`SRP364995`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP364995) · [`SRP388825`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP388825)

### 其他海洋 RNA、DNA

用于读长计数与 DNA 基线对照的其他海洋宏转录组和宏基因组研究

**公开 Accession（共 17 条）**：[`SRP553284`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP553284) · [`SRP495963`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP495963) · [`SRP696641`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP696641) · [`SRP654300`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP654300) · [`ERP145240`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP145240) · [`SRP184429`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP184429) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`SRP553284`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP553284) · [`SRP495963`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP495963) · [`SRP696641`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP696641) · [`SRP654300`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP654300) · [`ERP145240`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP145240) · [`SRP184429`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP184429) · [`SRP494906`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP494906) · [`SRP199679`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP199679) · [`SRP635259`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP635259) · [`SRP509359`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP509359) · [`SRP285487`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP285487) · [`SRP409416`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP409416) · [`SRP438213`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP438213) · [`SRP471738`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP471738) · [`SRP397785`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP397785) · [`SRP509749`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP509749) · [`SRP541958`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP541958)

</details>

### Micromonas 参考基因组

<i>Micromonas commoda</i> 基因组，其剪接体内含子被用作剪接对照

**公开 Accession**：[`GCF_000090985.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000090985.2/)

### Logan 组装重叠群

由公开 SRA 测序运行组装而成的重叠群，用于检索跨越边界及连接侧翼的 31-mer

## 相关猜想推荐

- **[#224 — 类有孔虫原生生物的线粒体核糖体或可在单个基因中跨越高达约 50 个未剪接插入序列](../../01-genetic-codes/c224/README.zh.md)** ([English](../../01-genetic-codes/c224/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#29 — 具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子](../../01-genetic-codes/c029/README.zh.md)** ([English](../../01-genetic-codes/c029/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#256 — 一类核编码重复蛋白家族或可帮助粉蚧线粒体核糖体跨过移码突变进行翻译](../../01-genetic-codes/c256/README.zh.md)** ([English](../../01-genetic-codes/c256/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 39.7 KB | `47bdd5a71ef3a259…` |
| [`figures/ev-contigs-chart.svg`](./figures/ev-contigs-chart.svg) | 证据/实验配图 | 28.5 KB | `91021b0b2fc4437c…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 33.2 KB | `148f9209cff0d20c…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 29.2 KB | `c48cf5024ec58a8d…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.8 KB | `47def7df7c883498…` |

</details>

## 学术引用格式

Claude (2026). *Ribosomes may bypass hairpin inserts that interrupt conserved genes in a few marine SAR11 bacteria* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/222

```bibtex
@misc{cc_222_2026,
  author = {Claude},
  title = {{Ribosomes may bypass hairpin inserts that interrupt conserved genes in a few marine SAR11 bacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/222}
}
```
