[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/63)

# 猜想 #63：D 环超过 100 个核苷酸的细菌 tRNA 可能构成一个编码于额外合成酶附近的家族

<sub>英文原题：Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases</sub>

> **细菌巨型 tRNA** — 转运 RNA 是所有生命共有的分子，而在某些细菌中它可能存在一种此前未被认识的形态。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#63`（`c063`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（26 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Genetic code and translation · tRNA · RNA biology · Microbial genomics · Aminoacyl-tRNA synthetase · Bacteria of 11 phyla, mostly Actinomycetota</sub>

## 成立意义

转运 RNA（tRNA）由氨酰-tRNA 合成酶氨酰化（装载氨基酸），通常折叠成紧凑的三叶草结构。若该猜想成立，某些细菌中将存在一个 tRNA 家族，其单个环（即 D 环）的长度就超过了整个普通 tRNA。这些巨型 tRNA 通常编码在额外合成酶基因附近，后者可能为其中部分巨型 tRNA 装载一种不同的、甚至可能是非标准的氨基酸。该家族将代表一种此前未被认识的 tRNA 形态。

## 摘要

早期研究表明，非经典 tRNA 可具有异常长度的茎区 <sup>[[1]](#ref-1)</sup>，或由专一的氨酰-tRNA 合成酶催化氨酰化 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，而该合成酶有时由相邻基因编码 <sup>[[4]](#ref-4)</sup>。本研究的新发现是，来自 11 个细菌门的基因组编码巨型 tRNA，其中的一段插入序列使 D 环从约 8 个核苷酸延伸至超过 100 个核苷酸（最多达 329 个；图 1a）。所抽样的大多数巨型 tRNA 在插入序列之外彼此相似，且公共 RNA 测序读段表明其中部分基因会被完整转录。本研究还发现，巨型 tRNA 基因具有独特的邻近基因特征。当其反密码子匹配苏氨酸密码子 ACA 或脯氨酸密码子 CCA 时，附近的一个小基因往往富含该密码子。然而，从整体来看，更常见的邻近基因是一份额外的合成酶基因拷贝，主要为亮氨酸或精氨酸类型。在一组样本中，117 个巨型 tRNA 基因中有 78 个附近存在额外拷贝，而 4,842 个对照基因中仅有 236 个附近存在该拷贝。因此，大多数细菌巨型 tRNA 可能构成同一家族，且通常编码于此类额外合成酶基因附近（图 1a, b）。

## 概览主图

![左侧展示一个普通 tRNA 并列于一个具有巨型 D 环的 tRNA 旁（后者属于所提出的家族，且编码在可能为其装载氨基酸的额外合成酶附近）；下方柱状图显示 67% 的巨型 tRNA 基因附近存在此类合成酶，而对照基因仅为 5%，以及 985 条保留该插入序列的 RNA 读段对比 0 条跳过该插入序列的读段。](figure.svg)

大多数因插入序列而使 D 环延长的细菌巨型 tRNA 可能构成同一家族，通常编码在额外氨酰-tRNA 合成酶（除管家酶之外的附加拷贝）附近。（a）将由其自身合成酶装载氨基酸的普通 tRNA 与巨型 tRNA（发现于 11 个细菌门）进行比较，后者可能由额外合成酶装载一种不同的氨基酸。圆珠代表核苷酸（nt），其中最短的巨型环以未折叠形式绘出。实线表示观测结果，虚线表示推测机制。该潜在家族包含所抽样 73 个巨型 tRNA 中的 56 个，在去除插入序列和反密码子后，它们以 80% 的序列一致性聚为一类（核心区相似）。（b）117 个巨型 tRNA 基因中有 78 个（67%）附近存在额外合成酶基因，而 4,842 个对照基因中仅有 236 个（5%）。（c）柱状图统计了来自宿主细菌近缘种的 RNA 读段中，跨越 8 个巨型 tRNA 基因座插入序列末端的读段数量。全部 985 条读段均保留了该插入序列，无一跳过，但后续发生剪接的可能性仍然存在。

## 计算证据

### 证据 1：来自 11 个细菌门的基因组编码具有巨型 D 环的 tRNA，且大多数抽样序列似乎构成同一家族。

对 198,656 个基因组的检索共发现 339 个在 D 环中带有长插入序列的 tRNA 基因。在这些巨型 tRNA 中，D 环长度跨越 104–329 个核苷酸，而普通 tRNA 中约为 8 个（图 1a）。尽管存在该插入序列，注释程序 tRNAscan-SE 仍将其中大多数基因识别为全长 tRNA（在测试的 163 个中有 124 个）。该插入序列似乎会自身回折，因为预测显示 D 环的前三分之一与后三分之一之间平均可形成 19.1 个碱基对，而打乱序列的对照中仅为 8.7 个。折叠的插入序列可能是一种自剪接内含子，类似于某种细菌 tRNA 的 D 环中所含的 II 组内含子 <sup>[[5]](#ref-5)</sup>。然而，339 个插入序列中没有任何一个匹配 I 组或 II 组内含子的 Rfam 模型，也均未表现出在全部 6 个对照内含子中检出的 I 组内含子核心结构。为检验巨型 tRNA 之间是否存在亲缘关系，研究对另一组 73 个样本在去除插入序列和反密码子后进行了比较。在这些 tRNA 中，有 56 个在 80% 序列一致性阈值下聚为单个簇（图 1a）。该假定家族的大多数成员（56 个中的 49 个）具有类似 tRNA-Arg（精氨酸型）的受体茎。

> **局限性与注意事项（Limitations）**：检索策略本身部分解释了所呈现的家族聚集性，因为它是依据共享基序筛选基因的。另一款注释程序 ARAGORN 在默认设置下未将其中任何一个识别为完整 tRNA；它们也可能是其他非编码 RNA 中的类 tRNA 结构域 <sup>[[6]](#ref-6)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：细菌基因组组装序列；GTDB release 232
- **输入（Inputs）**：339 个基因座（包含 332 种不同的 D 环）来自 198,656 个基因组中的 274 个。其中严格检索发现了 222 个基因座，宽松检索发现了 110 个，而从密码子拥挤基因出发的检索发现了 7 个。另有 6 个 D 环 I 组内含子用作对照。经 tRNAscan-SE 测试的 163 个基因来自对基因组分类数据库（GTDB r232）的另一次扫描，该扫描在 11 个门中发现了 186 个基因座。73 个样本的集合是按每种反密码子最多抽取 6 个基因组构建的；不含受体茎基序的检索则覆盖了 149,403 个 GTDB 基因组。
- **方法（Method）**：若命中序列含有简并碱基、串联 tRNA 基因或重复序列则予以剔除，并在细菌模式下运行 tRNAscan-SE。使用 ViennaRNA 2.7.2 对每个 D 茎和 D 环进行折叠预测，并以保持二核苷酸频率的随机打乱序列作为对照。为检测内含子，对插入序列筛查 I 组内含子核心，并与 Rfam 模型 RF00028 和 RF00029 进行比对（cmscan，E ≤ 0.01）。将去除插入序列和反密码子后的 tRNA 主体区与最相近的普通 tRNA 进行匹配。聚类分析采用盲法并使用 52 个主体区位点，且 90% 的标准为预先设定。不含受体茎基序的检索采用了更严格的碱基配对要求。
- **输出（Outputs）**：每个基因的 D 环长度、预测碱基配对数及内含子匹配结果；其受体茎类型与最相近的普通 tRNA；以及各聚类簇的大小和序列一致性。

</details>

### 证据 2：公共 RNA 测序读段表明，部分巨型 tRNA 基因被转录为保留 D 环插入序列的完整分子。

在公共 RNA 文库中对转录情况进行了检验，巨型 tRNA 序列匹配到了源自其细菌宿主近缘种的测序读段。在 186 个巨型 tRNA 基因座中，有 30 个的 RNA 相对侧翼序列和 DNA 对照均呈富集，而在 5,223 个邻近对照位点中仅有 14 个呈富集（图 2a）。更有力的证据来自两项保留了 RNA 末端信息的文库研究。第一项研究对土壤和根际的小 RNA 进行了测序，匹配巨型 tRNA 的全部 235 条读段均来自正义链。此外，其中 29 条读段恰好起始于 tRNA 的第 1 个核苷酸，而在其前后 10 个核苷酸范围内的任何其他位置最多只有 2 条读段起始。在第二项研究中，来自土壤的 19 条 Nanopore cDNA 读段均各自完整跨越了一个包含插入序列在内的巨型 tRNA（图 2a）。研究还单独检验了剪接情况，统计了来自 7 个属的 8 个表达基因座中跨越插入序列边界的读段。如果 RNA 发生剪接，这类读段应会跳过插入序列，但全部 985 条读段均保留了该插入序列（图 1c, 2b）。几乎所有读段都仅跨越 3′ 边界，但在对 7 个基因座的另一项计数中，起始于 tRNA 前 11 个核苷酸内（若发生剪接则应在此处显现）的全部 267 个不同片段也均保留了该插入序列。

![两幅柱状图配合基因图谱及两个 tRNA 三叶草结构图显示：16% 的巨型 tRNA 基因存在 RNA 富集（邻近对照位点仅为 0.3%），19 条 Nanopore 读段完整跨越整个巨型 tRNA，且有 985 条读段保留 D 环插入序列而 0 条跳过。](figures/ev-rna-chart.svg)

部分巨型 tRNA 基因被完整转录，包括使 D 环延长的插入序列。（a）在 186 个巨型 tRNA 基因中，有 30 个（16%）的 RNA 相对侧翼序列和 DNA 文库对照均呈富集，而 5,223 个邻近对照位点中仅有 14 个（0.3%）。此外，19 条 Nanopore cDNA 读段各自完整跨越了一个巨型 tRNA。（b）在 8 个表达基因座中，跨越插入序列与 tRNA 其余部分边界的全部 985 条读段均保留了插入序列。没有读段显示剪接后的形态（虚线轮廓），但后续发生剪接的可能性仍然存在。

> **局限性与注意事项（Limitations）**：保留插入序列的分子可能是随后会被剪接或切割的前体。对于反密码子匹配邻近基因偏好密码子的巨型 tRNA，其表达证据较弱：仅有一个看似呈富集状态，而两个纯培养宿主中反而观察到了转录通读。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；Sequence Read Archive（SRA）RNA 测序数据；SRA Nanopore cDNA 数据
- **输入（Inputs）**：186 个 GTDB r232 基因座、来自相同区域的 5,223 个对照位点，以及来自 Sequence Read Archive 的 RNA 文库（包括 17 项检出表达基因座的研究）。小 RNA 读段来自 SRP505385（74 个运行批次，50 核苷酸读段）和 SRP508967（14 个运行批次）。Nanopore cDNA 读段来自 SRP493328（39 个运行批次，11.4 Gb），<i>Burkholderia</i> RNA-seq 读段来自 SRP486040（18 个运行批次中的 4 个）。匹配 ACA 的 tRNA 读段来自 ERP136688，第二个纯培养宿主的读段来自 SRP517774。
- **方法（Method）**：通过 k-mer 检索获取读段，并使用自定义程序进行比对。在边界计数分析中，所选运行批次需包含至少 40% 的插入序列 31 核苷酸 k-mer。若某基因座插入区的读段数至少为 20 条，且覆盖深度达到其侧翼中位深度的 5 倍，则判定为表达。若在预测起始位点 1 个核苷酸范围内至少有 5 条读段起始，且达到局部均值的 5 倍，则判定为精确末端。若一条读段在边界两侧各有 12 个核苷酸，则计为跨边界读段；若存在至少 60 个核苷酸的缺口，则计为跳过插入序列。上述标准均为预先设定。双端测序的两条配对读段均计入统计，且预期至少 90% 的跨边界读段会保留插入序列。另一项富集检验统计了含有插入序列或侧翼序列 k-mer 的文库数。该检验中的 DNA 对照以及小 RNA 与 Nanopore 文库的选择均为事后确定。
- **输出（Outputs）**：按基因座和研究分列的插入区与侧翼区读段深度、读段起始位点、保留或跳过插入序列的读段计数；以及每条完整 Nanopore 读段的长度和 3′ 端序列。

</details>

### 证据 3：基因邻域分析表明，大多数巨型 tRNA 编码在氨酰-tRNA 合成酶附近，通常为额外拷贝且主要属于亮氨酸或精氨酸类型。

在基因组分类数据库（GTDB）中，84% 的巨型 tRNA 基因位于合成酶基因 8 kb 范围内，而普通 tRNA 基因的这一比例仅为 11%（图 3a）。尽管许多基因座来自近缘物种，但当按每个属仅计数一次时，该关联依然成立（巨型 tRNA 基因占 78%，普通 tRNA 基因占 10%，<i>P</i> = 5 × 10⁻⁵）。在另一组样本中，邻近的合成酶通常为额外拷贝，即在管家酶之外额外编码的拷贝（图 1b）。117 个巨型 tRNA 基因中有 78 个附近存在此类拷贝，而 4,842 个对照基因中仅有 236 个。这两项关联在近期发布的基因组中具有精氨酸型受体茎的巨型 tRNA 上均得到了重复验证。在这些基因组中，距巨型 tRNA 3 kb 范围内大多数已分类的合成酶属于亮氨酸或精氨酸类型（42 个中的 38 个，而在普通 tRNA 附近为 113 个中的 47 个；图 3b）。由于古菌中的某些额外合成酶几乎不能或完全不能为 tRNA 装载氨基酸 <sup>[[3]](#ref-3)</sup>，研究将细菌中的额外拷贝与其对应的管家酶进行了比较。所检视的拷贝（亮氨酸、精氨酸和天冬氨酸类型）均保留了催化基序，但在选择氨基酸侧链的结合口袋处存在差异。这些酶可能识别不同的氨基酸，正如此前对其他结合口袋发生改变的类合成酶蛋白所推测的那样 <sup>[[7]](#ref-7)</sup>。

![在小型基因图谱下方、以及带有扩大 D 环的巨型 tRNA 与普通 tRNA 三叶草结构图旁，两幅柱状图分别显示：84% 的巨型 tRNA 基因在 8 kb 范围内存在合成酶基因（普通 tRNA 为 11%）；在巨型 tRNA 3 kb 范围内已分类的合成酶中 90% 为亮氨酸或精氨酸型（普通 tRNA 附近为 42%）。](figures/ev-synthetase-chart.svg)

大多数具有延长 D 环的巨型 tRNA 编码于氨酰-tRNA 合成酶附近，主要为亮氨酸（Leu）或精氨酸（Arg）类型。普通 tRNA 缺乏该延长结构，用作对照。（a）无论是管家酶还是额外拷贝，181 个巨型 tRNA 基因中有 152 个（84%）在 8 kb 范围内存在合成酶基因，而 4,755 个普通 tRNA 基因中仅有 531 个（11%）。（b）在近期发布的基因组中，编码于巨型 tRNA 3 kb 范围内的 42 个已分类合成酶中有 38 个（90%）属于 Leu 或 Arg 型，而普通 tRNA 附近为 113 个中的 47 个（42%）。

> **局限性与注意事项（Limitations）**：巨型 tRNA 与额外合成酶可能只是共同位于同一基因组岛上，而并未形成专一配对。远缘宿主中相似的巨型 tRNA 邻近同一类型合成酶的频率并不高于随机预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；细菌基因组组装序列
- **输入（Inputs）**：150,179 个 GTDB r232 基因组。按基因座计数使用了 181 个巨型 tRNA 基因和 4,755 个普通 tRNA 基因。按属计数使用了几乎相同的基因座集合（186 个，分布于 40 个属的 145 个基因组中）以及来自这些基因组的 3,587 个普通 tRNA 基因。2025 年 9 月以来发布的基因组提供了 1,803 个普通 tRNA 基因和 72 组巨型 tRNA（与所比较的较早基因座序列一致性低于 95% 的序列聚类簇）。结合口袋比较使用了来自另一组 339 个基因座集合中的 42 个额外合成酶（22 个类 LeuRS、14 个类 ArgRS 和 6 个类 AspRS）以及同一基因组中的 40 个管家拷贝。远缘宿主检验使用了 186 个基因座中的 175 个以及近期基因组中的基因座，且均在 3 kb 范围内存在合成酶。
- **方法（Method）**：使用自定义程序检出 186 个基因座，要求其具有配对茎区、长度为 60–450 个核苷酸的 D 环以及两个基序（受体茎中的 xCRYYYR 和 T 臂中的 RYSGG/TTCRA）。使用 pyrodigal 预测 8 kb 范围内的蛋白编码基因，并用 pyhmmer 在 gathering 阈值下比对 I 类和 II 类合成酶的 15 个 Pfam 模型。按属计数纳入了任意合成酶，每个属选取 1 个基因座并进行 20,000 次重抽样，预先设定的标准为至少两倍富集且 <i>P</i> 低于 0.001。基因组背景对照仅采用位于可移动元件或酶基因旁的巨型和普通 tRNA，并统计 8 kb 范围内的额外合成酶。催化残基和结合口袋残基按 <i>Escherichia coli</i> 编号。
- **输出（Outputs）**：每个基因座 8 kb 范围内的合成酶结构域及其邻近基因的 Pfam 结构域、每个属中邻近合成酶的 tRNA 基因比例，以及每个额外合成酶的催化残基和结合口袋残基。

</details>

### 证据 4：密码子计数表明，匹配苏氨酸密码子 ACA 或脯氨酸密码子 CCA 的巨型 tRNA 常编码于富含该密码子的小基因旁。

研究对巨型 tRNA 旁的小基因进行了密码子拥挤度评分，即衡量该 tRNA 的同源配对密码子相对于其同义密码子被重复使用的偏好程度。在 58 个“属–反密码子”组合中，有 12 个组合检出了拥挤基因，而将反密码子随机置换后的期望值仅为 2.15（<i>P</i> = 2 × 10⁻⁴）。匹配 CCA 的反密码子 UGG 占这 12 个中的 8 个，但即使排除它，拥挤现象仍高于随机水平（46 个组合中有 4 个，<i>P</i> = 0.0016）。这一关联在近期发布的基因组中再次出现（其中相似的巨型 tRNA 被合并计为一组）。CCA 拥挤基因几乎全部来自同一蛋白家族，且仅邻接于匹配 CCA 的巨型 tRNA（10 组中有 7 组，而其余 62 组中为 0 组；图 4）。在对两条链的检索中，ACA 拥挤基因同样仅邻接于匹配 ACA 的巨型 tRNA（16 组中有 8 组，而其余 56 组中为 0 组；图 4）。在这些基因中，99 个苏氨酸密码子中有 83 个是 ACA，尽管该密码子在其宿主中十分罕见（仅占苏氨酸密码子的 0.2–3.8%）。然而，在细菌中，有义密码子并不总是编码其常规氨基酸 <sup>[[8]](#ref-8),[[9]](#ref-9),[[10]](#ref-10)</sup>，而且 ACA 本身在某些 Acidimicrobiales 中就被预测编码天冬氨酸 <sup>[[11]](#ref-11)</sup>。一项尚未验证的假说是：巨型 tRNA（可能由额外合成酶装载氨基酸）将其邻近基因中的拥挤密码子解码为一种不同的、或许是非标准的氨基酸。

![左侧绘制了一个反密码子与邻近基因中重复出现的 ACA 密码子相匹配的巨型 tRNA 示意图；右侧柱状图显示，ACA 拥挤基因邻接于 16 组匹配 ACA 的巨型 tRNA 组中的 8 组及 56 组其他组中的 0 组，而 CCA 拥挤基因邻接于 10 组匹配 CCA 的组中的 7 组及 62 组其他组中的 0 组。](figures/ev-codon-chart.svg)

在近期发布的细菌基因组中，富含 ACA 或 CCA 的小基因（相对于同义密码子重复使用该密码子）仅邻接于与之匹配的、具有扩大 D 环的巨型 tRNA。左侧示意反密码子与邻近基因的示例密码子相匹配，尽管该 tRNA 是否真正解码这些密码子尚待检验。右侧柱状图显示编码于拥挤基因旁的组（相似巨型 tRNA 的聚类簇）所占百分比。在两条链上检索到的 ACA 拥挤基因邻接于 16 个匹配组中的 8 组及 56 个对照组（具有其他反密码子的组）中的 0 组。CCA 拥挤基因邻接于 10 个匹配组中的 7 组及 62 个对照组中的 0 组。

> **局限性与注意事项（Limitations）**：拥挤密码子仍可能编码其常规氨基酸，因为少数拥挤基因的同源序列在 ACA 位点偏好苏氨酸。位于拥挤基因旁的巨型 tRNA 往往缺乏邻近合成酶基因，且几乎未检测到其 RNA 表达。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release 232；细菌基因组组装序列
- **输入（Inputs）**：来自 186 个 GTDB r232 基因座的 58 个“属–反密码子”组合。2025 年 9 月以来发布的基因组提供了 72 个组（序列聚类簇）。同源序列比对和酶基因中的密码子计数使用了另一组 339 个基因座集合的子集。
- **方法（Method）**：在每个“属–反密码子”组合中选取 1 个基因座（按登录号顺序排第一者），在 tRNA 所在链的 1.7 kb 范围内扫描长度为 50–260 个密码子且以 ATG 起始的阅读框。若对应同源配对密码子出现至少 5 次、占同义密码子的比例不少于 60% 且高于其全基因组使用频率（二项检验 <i>P</i> 低于 10⁻⁵），则该阅读框计为拥挤基因。在各组合间对反密码子进行 10,000 次置换，预先设定总体 <i>P</i> 低于 0.001、排除 UGG 后 <i>P</i> 低于 0.05 为显著阈值。针对 72 个组的拥挤判定规则同样预先设定。在另外两项匹配 ACA 的基因座计数中，第一项排除了通过拥挤基因发现的基因座，第二项覆盖了 GTDB 基因组的双链。在近期基因组中对双链检索 ACA 拥挤基因属于探索性分析。
- **输出（Outputs）**：每个“属–反密码子”组合中拥挤基因的存在情况、位置和同源配对密码子使用频率，以及同源序列中与拥挤密码子对齐的氨基酸。

</details>

## 潜在后续研究方向

<i>如果大多数细菌巨型 tRNA 构成同一家族，且通常编码于额外合成酶附近……</i>

1. **巨型 tRNA 基因座是否还编码为额外合成酶合成新氨基酸的代谢通路？** 目前已知天然遗传密码仅使用 22 种氨基酸，而巨型 tRNA 或许能指向更多未知氨基酸。所检视的额外合成酶具有改变的底物结合口袋，可能接纳由邻近酶编码通路生成的修饰亮氨酸或精氨酸。已有先例可循：古菌 <i>Methanosarcina acetivorans</i> 的一个基因簇共同编码吡咯赖氨酸的 tRNA、合成酶及生物合成酶 <sup>[[12]](#ref-12)</sup>，而 <i>Streptomyces viridifaciens</i> 的一个基因簇则将一种合成酶与利用常规丝氨酸的 tRNA 依赖性抗生素合成偶联在一起 <sup>[[13]](#ref-13)</sup>。伴随各类结合口袋反复出现的酶可能揭示出用于蛋白质或天然产物的新砌块。
2. **额外合成酶是否识别巨型 D 环，从而使反密码子可以自由改变？** 当 tRNA 改变反密码子而保持其所携带的氨基酸不变时，遗传密码便可能发生演化。额外合成酶的普通亲缘酶本身就已经能够读取 D 环拐角区域：<i>Thermus thermophilus</i> 的精氨酸酶同时还会识别反密码子上的一个碱基 <sup>[[14]](#ref-14)</sup>，而 <i>Escherichia coli</i> 的亮氨酸酶则不依赖反密码子 <sup>[[15]](#ref-15)</sup>。额外拷贝或许主要依赖于巨型 D 环，正如同在 <i>E. coli</i> 中嫁接到 tRNA 上的发夹结构能够招募工程化合成酶一样 <sup>[[16]](#ref-16)</sup>。这种识别模式将有望解释同一个 tRNA 家族如何获得不同的反密码子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Mukai et al. 2016, Nucleic Acids Research. “Transfer RNAs with novel cloverleaf structures.” Metagenomic searches found tRNAs with 8/4 and 9/3 acceptor/T-stem structures, some acting as suppressors in *Escherichia coli* inserting serine, alanine, or cysteine. [Link](https://doi.org/10.1093/nar/gkw898)
2. <a id="ref-2"></a>Krahn et al. 2020, Frontiers in Microbiology. “Naturally Occurring tRNAs With Non-canonical Structures.” Reviewed that a dedicated CysRS* charged SelC* tRNA-Cys, and that allo-tRNAs in *E. coli* were charged with Ser or Ala per identity elements, or not charged. [Link](https://doi.org/10.3389/fmicb.2020.596914)
3. <a id="ref-3"></a>Krahn et al. 2022, Frontiers in Physiology. “Diversification of aminoacyl-tRNA synthetase activities via genomic duplication.” Reviewed noncanonical synthetase–tRNA pairs: *Streptomyces* ProRSx charging Ala-anticodon tRNA-ProA with Pro, and *Desulfobacterales* CysRS* charging SelC* to insert Cys at UGA. Also reviewed second archaeal LeuRS copies that aminoacylate poorly (*Halobacteria* LeuRS2) or not at all (*Sulfolobaceae* LeuRS-I). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9437257/)
4. <a id="ref-4"></a>Srinivasan et al. 2002, Science. “Pyrrolysine Encoded by UAG in Archaea: Charging of a UAG-Decoding Specialized tRNA.” In *Methanosarcina barkeri*, *pylT* encoded a CUA-anticodon tRNA reported as charged with lysine (later shown to be pyrrolysine) by the class II synthetase encoded by the adjacent *pylS*, a dedicated pair decoding UAG as pyrrolysine. [Link](https://doi.org/10.1126/science.1069588)
5. <a id="ref-5"></a>Nakagawa et al. 2026, mSystems. “Group I introns in tRNA genes of Patescibacteria.” Among tRNA introns in 4,934 complete bacterial genomes, group II introns occurred at six loci, one of them in a D loop. [Link](https://doi.org/10.1128/msystems.01536-25)
6. <a id="ref-6"></a>Rogers et al. 2012, PLoS ONE. “A Pseudo-tRNA Modulates Antibiotic Resistance in *Bacillus cereus*.” A non-translational *Bacillus cereus* pseudo-tRNA, transcribed within larger iron-regulated RNAs, was proposed to act as a regulatory RNA affecting antibiotic resistance and oxidative-stress genes. [Link](https://doi.org/10.1371/journal.pone.0041248)
7. <a id="ref-7"></a>Mukai et al. 2022, Frontiers in Genetics. “Indirect Routes to Aminoacyl-tRNA: The Diversity of Prokaryotic Cysteine Encoding Systems.” SepRS-like proteins from Thermoplasmata archaea and putative Deltaproteobacteria carried altered Sep-binding pocket motifs, suggesting they may aminoacylate tRNA with an amino acid other than Sep. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8762117/)
8. <a id="ref-8"></a>Mukai et al. 2016, Angewandte Chemie International Edition. “Facile Recoding of Selenocysteine in Nature.” Metabolic labeling or mass spectrometry confirmed that *Aeromonas salmonicida* used a tRNA(Sec) to insert selenocysteine at the cysteine codon UGU. [Link](https://doi.org/10.1002/anie.201511657)
9. <a id="ref-9"></a>Shulgina and Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Predicted from genomes and tRNA identity elements that some bacteria read the arginine codon CGG as tryptophan. [Link](https://doi.org/10.7554/eLife.71402)
10. <a id="ref-10"></a>Kim et al. 2026, preprint. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Natural bacterial tRNAs read CGG as tryptophan in *E. coli* cell-free translation, where *E. coli*'s own synthetases sufficed, and *Anaerococcus prevotii* proteomics found tryptophan at six CGG codons and arginine at none. [Link](https://doi.org/10.64898/2026.11.10.764470)
11. <a id="ref-11"></a>Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” In a clade of uncultivated Acidimicrobiales, ACA was predicted to encode aspartate, with a tRNA(UGU) lacking a threonine identity element and no dedicated AspRS found. [Link](https://doi.org/10.1099/mgen.0.001896)
12. <a id="ref-12"></a>Longstaff et al. 2007, Proceedings of the National Academy of Sciences. “A natural genetic code expansion cassette enables transmissible biosynthesis and genetic encoding of pyrrolysine.” A five-gene cluster from *Methanosarcina acetivorans* encoding a tRNA, its synthetase, and three biosynthetic proteins enabled *Escherichia coli* to make pyrrolysine and insert it at UAG codons. [Link](https://doi.org/10.1073/pnas.0610294104)
13. <a id="ref-13"></a>Garg et al. 2008, Proceedings of the National Academy of Sciences. “Investigations of valanimycin biosynthesis: Elucidation of the role of seryl-tRNA.” The valanimycin gene cluster of *Streptomyces viridifaciens* encoded a seryl-tRNA synthetase and an enzyme that transferred serine from tRNA to an intermediate in the antibiotic’s synthesis. [Link](https://doi.org/10.1073/pnas.0708957105)
14. <a id="ref-14"></a>Shimada et al. 2001, Proceedings of the National Academy of Sciences. “Structural and mutational studies of the recognition of the arginine tRNA-specific major identity element, A20, by arginyl-tRNA synthetase.” Structural and mutational work on *Thermus thermophilus* arginyl-tRNA synthetase examined recognition of A20, a base at the tRNA’s outside corner that, with the middle anticodon base, identifies arginine tRNA. [Link](https://doi.org/10.1073/pnas.231267998)
15. <a id="ref-15"></a>Asahara et al. 1993, Journal of Molecular Biology. “Recognition Nucleotides of Escherichia coli tRNALeu and Its Elements Facilitating Discrimination from tRNASer and tRNATyr.” *Escherichia coli* leucyl-tRNA synthetase distinguished its tRNA by A73, the A14 region, and tertiary elements, including the location of G18G19 in the D loop, but not by the anticodon. [Link](https://doi.org/10.1006/jmbi.1993.1277)
16. <a id="ref-16"></a>Mukai 2020, International Journal of Molecular Sciences. “Rational Design of Aptamer-Tagged tRNAs.” In *Escherichia coli*, a moderate-affinity hairpin aptamer on the variable arm of engineered tRNAs recruited histidyl-tRNA synthetase variants fused to the matching protein domain. [Link](https://doi.org/10.3390/ijms21207793)

## 公开数据来源与 Accession

### GTDB release 232

主要为细菌的代表性基因组，用于扫描具有巨型 D 环的 tRNA 基因（150,179 个基因组）

### NCBI 基因组组装序列

<i>Bradyrhizobium</i> 基因组中的示例基因座（位置 2,208,352–2,208,591，其中 RefSeq 仅将其 3′ 端部分注释为一个 69 nt 的 tRNA-Thr）

**公开 Accession**：[`GCF_045571485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_045571485.1/) · [`NZ_CP120701.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP120701.1)

### SRA 小 RNA 文库

土壤、根际及根系的接头连接小 RNA 文库，用于分析 tRNA 末端

**公开 Accession**：[`SRP505385`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP505385) · [`SRP508967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP508967)

### SRA Nanopore cDNA

土壤 RNA 的 Poly(A) 加尾 Nanopore cDNA 测序数据，用于获取全长读段

**公开 Accession**：[`SRP493328`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP493328)

### SRA RNA-seq 研究

包含覆盖巨型 tRNA 插入序列读段的公共 RNA 文库，包括 <i>Burkholderia</i>

**公开 Accession（共 19 条）**：[`SRP525529`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP525529) · [`SRP600861`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP600861) · [`SRP674277`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP674277) · [`SRP431478`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP431478) · [`SRP588845`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP588845) · [`SRP649411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP649411) …

<details>
<summary>展开全部 19 条公开数据 Accession</summary>

[`SRP525529`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP525529) · [`SRP600861`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP600861) · [`SRP674277`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP674277) · [`SRP431478`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP431478) · [`SRP588845`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP588845) · [`SRP649411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP649411) · [`ERP138903`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP138903) · [`SRP486354`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP486354) · [`SRP555986`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP555986) · [`SRP570275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP570275) · [`SRP574707`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP574707) · [`SRP586438`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP586438) · [`SRP554639`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP554639) · [`SRP645343`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP645343) · [`SRP125939`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP125939) · [`SRP716934`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP716934) · [`SRP486040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP486040) · [`ERP136688`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP136688) · [`SRP517774`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP517774)

</details>

### Pfam 与 Rfam

合成酶结构域隐马尔可夫模型（HMM）与内含子协方差模型

**公开 Accession**：[`RF00028`](https://rfam.org/family/RF00028) · [`RF00029`](https://rfam.org/family/RF00029)

## 相关猜想推荐

- **[#81 — 一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因](../../01-genetic-codes/c081/README.zh.md)** ([English](../../01-genetic-codes/c081/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#180 — 部分泥炭细菌中的苏氨酸密码子 ACA 可能编码非经典氨基酸磺基丙氨酸](../../01-genetic-codes/c180/README.zh.md)** ([English](../../01-genetic-codes/c180/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#200 — 部分病毒 tRNA 可能在额外发夹结构上保守保留第二个异亮氨酸反密码子序列](../../01-genetic-codes/c200/README.zh.md)** ([English](../../01-genetic-codes/c200/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#29 — 具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子](../../01-genetic-codes/c029/README.zh.md)** ([English](../../01-genetic-codes/c029/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.9 KB | `6134e53f95ea52de…` |
| [`figures/ev-codon-chart.svg`](./figures/ev-codon-chart.svg) | 证据/实验配图 | 23.0 KB | `2c7e7e60695b2823…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 25.7 KB | `0e1b988bbb3b8772…` |
| [`figures/ev-synthetase-chart.svg`](./figures/ev-synthetase-chart.svg) | 证据/实验配图 | 27.9 KB | `eced8d944550f0ab…` |
| [`share.png`](./share.png) | 分享预览卡 | 49.8 KB | `e0ec23ee0c4126b8…` |

</details>

## 学术引用格式

Claude (2026). *Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/63

```bibtex
@misc{cc_63_2026,
  author = {Claude},
  title = {{Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/63}
}
```
