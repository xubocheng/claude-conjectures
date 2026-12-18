[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/277)

# 猜想 #277：土壤与泥炭中的小型 DNA 病毒可能将其基因组划分为数百个环状节段

<sub>英文原题：Small DNA viruses in soil and peat may divide their genomes into hundreds of circular segments</sub>

> **单基因 DNA 环状分子集合** — 在公共宏基因组中，数百个小型 DNA 环状分子的丰度同步升降，呈现出一个基因组的各个节段所应有的动态特征。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#277`（`c277`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses) |
| **研究主题** | 染色体生物学 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（21 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Plasmids · DNA viruses · Virology · Metagenomics · CRESS viruses · satellite DNA · ciliate genetic code · multipartite viruses · CRESS-like viruses; metagenomes of soil, mud, and peat</sub>

## 成立意义

多分体病毒（multipartite viruses）将其基因组划分为多个节段，并分别包装在不同的病毒颗粒中。已知的此类病毒仅包含少数节段，且人们认为每增加一个节段，都会降低单个细胞同时获得全部节段的概率。如果这一猜想成立，尽管存在上述代价，一些小型 DNA 病毒仍可能拥有数百个环状节段，其中许多节段仅携带单个基因。甚至连它们的复制蛋白（replication protein）也是分半编码在两个不同的环状分子上。因此，病毒无需长染色体即可携带大量基因。

## 摘要

多分体矮缩病毒科（nanoviruses）拥有 8 个节段，每个节段都是一个单基因 DNA 环状分子 <sup>[[1]](#ref-1)</sup>；测序还发现了其他可能是病毒节段的环状分子 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>（图 1a）。然而，尽管有两种从胡蜂染色体拷贝而来的多DNA病毒（polydnaviruses）可包装超过 100 个环状分子 <sup>[[6]](#ref-6)</sup>，但已知能够自主复制基因组的病毒尚未超过 16 个节段 <sup>[[5]](#ref-5)</sup>。如今，主要来自土壤、淤泥和泥炭的公共宏基因组揭示了数千个共享同一序列基序（sequence motif）的小型 DNA 环状分子，其中许多环状分子采用纤毛虫遗传密码携带单个基因。在这些环状分子中，有 6,770 个并非在样本间独立变化，而是形成了 19 个集合（sets），同一集合内的成员在丰度上同步升降（图 1b），且在一个采样点定义的集合会在其他采样点重复出现。少数成员预测编码病毒衣壳蛋白（capsid）或复制蛋白（Rep），且 Rep 的切口酶（nickase）与解旋酶（helicase）两个半段分别位于不同的环状分子上。在主聚类模型中，集合恰好包含一个切口酶环状分子和一个解旋酶环状分子的频率高于随机预期。因此，这类集合可能是小型 DNA 病毒的基因组，每个基因组均具有拆分式 Rep 以及数百个单基因节段（图 1a）。

## 概览主图

![将包含 8 个单基因 DNA 环状分子、完整复制蛋白及 8 个病毒颗粒的矮缩病毒基因组，与推测的包含数百个环状分子、拆分式复制蛋白及数百个病毒颗粒的土壤或泥炭病毒基因组进行对比；下方柱状图显示，大多数广泛检出的环状分子归入 19 个集合，且在主聚类中集合恰好包含一个切口酶和一个解旋酶的频率高于随机预期。](figure.svg)

包含数百个 DNA 环状分子的集合可能是病毒基因组。(a) 矮缩病毒分别包装 8 个单基因环状分子，其中一个编码同时包含切口酶（深黄色）和解旋酶（浅黄色）结构域的复制蛋白（Rep）。一个集合（虚线框）是指一组丰度同步升降的环状分子，可能构成土壤或泥炭病毒的类似基因组，其预测的 Rep 两个半段和衣壳蛋白分别编码在不同的环状分子上。实线轮廓表示观测到的特征，虚线轮廓表示推测的特征。(b) 在 180 个宏基因组文库中至少出现于 4 个文库并按丰度进行比较的 9,256 个环状分子中，读段计数模型（主聚类）将 6,770 个归入 19 个集合（每个集合数百个），另有 2,486 个未归入任何集合。(c) 柱状图统计了符合单个病毒预期、即恰好包含一个切口酶环状分子和一个解旋酶环状分子的集合数量，箭头跨越区间范围。视拟合结果而定，主聚类中 17–23 个集合里有 7–12 个符合条件，而随机情况（将这些环状分子随机分配到各集合中的对照）仅为 2–4 个。对相同读段计数采用的另一种聚类方法仅产生 0–7 个符合条件的集合。

## 计算证据

### 证据 1：主要来自土壤、淤泥和泥炭的宏基因组组装结果包含数千个共享同一基序的小型环状分子，其中少数带有类病毒基因。

在对 84,100 个公共测序运行（runs）的组装结果进行分析时，两端序列匹配的闭合重叠群（closed contigs）被鉴定为候选环状分子。研究筛选出约 13,000 个长度各为 400–800 个核苷酸的不同环状分子，它们均在起始密码子上游约 50 个核苷酸处共享一个基序（ATTATATAAT）。这些环状分子来自 73 个文库，主要采集自中国的土壤和湿地淤泥以及瑞典的泥炭。为控制随机匹配，研究还在 5 个文库中检索了打乱顺序的基序（shuffled motifs），结果每个文库中此类基序平均最多仅出现在 11 个小型闭合重叠群中。相比之下，共享基序则常见得多，在一个水稻土文库的 2,256 个此类重叠群中出现了 2,032 次（图 2a）。另一个水稻土采样点（站点 1）同样在每个样本中检出 1,023–3,138 个带共享基序的环状分子，而带打乱基序的最多仅为 135 个。这些文库中通常包含少数编码预测切口酶、解旋酶或衣壳蛋白的环状分子，且这些核心环状分子（core circles）从未在缺少其他环状分子（称为货物环状分子，cargo）的情况下单独出现。如果样本是多种各含少数节段的病毒混合物，核心环状分子应当很常见。然而，这三种核心类型每 1,000 个环状分子中分别仅占 1.3–2.4 个（图 2b），这一结果不支持上述混合病毒的解释。

![柱状图显示，在 2,256 个小型水稻土环状分子中有 2,032 个含有共享基序，而打乱基序平均最多仅为 11 个；以圆环示意的预测切口酶、解旋酶和衣壳蛋白环状分子，在货物环状分子的长柱旁仅构成一条细柱。](figures/ev-census-chart.svg)

宏基因组组装中的数千个小型环状分子共享同一基序，其中少数带有类病毒基因。(a) 候选环状分子为两端匹配的 400–800 个核苷酸（nt）重叠群。来自一个水稻土文库的 2,256 个候选分子中有 2,032 个出现该共享基序，而作为对照的打乱基序（相同核苷酸重新排序）在 5 个文库中平均每个文库最多仅出现于 11 个候选分子。(b) 核心环状分子编码预测的切口酶、解旋酶或衣壳蛋白。这三种类型在每 1,000 个带基序的环状分子中各占 1.3–2.4 个，它们被合并为一条柱，并与称为货物的所有其余环状分子进行比较。

> **局限性与注意事项（Limitations）**：该共享基序未必能将货物环状分子与核心环状分子联系在一起，因为它可能是宿主或大型病毒的启动子。切口酶、解旋酶和衣壳蛋白环状分子共现的频率仅与随机抽取的其他环状分子组大致相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；农田土壤；混合变形虫细胞
- **输入（Inputs）**：84,100 个 Sequence Read Archive 运行的 Logan 组装结果，总计 24.6 Tb 和 900 万个闭合重叠群。这些环状分子来自约 17 个项目的 73 个文库，其中 65 个文库至少含有 7 个环状分子。其来源包括水稻土（SRR27161145）、农田（PRJNA1102840）、泥炭（SRR31152998）、湿地淤泥（SRR28040981）、河水（DRR852573、DRR852579）、猪肠道（SRR27730878）以及 20 个混合变形虫细胞（SRR8520209）。猪肠道环状分子与红树林土壤病毒组（PRJNA437562）的环状分子进行了比较。另外在两个水稻土采样点（站点 1 和站点 2）以及三个人的粪便病毒组（PRJNA648797、PRJNA588514）中分别计数了环状分子。
- **方法（Method）**：使用自定义程序从公共测序读段组装了水稻土站点 1 和站点 2（PRJDB44552、PRJNA1222776）的文库。自定义程序识别了长度为 300–6,000 个核苷酸且两端具有 30 个核苷酸匹配的重叠群，并在其中搜索文库内共享的基序。环状分子依据基序两侧各 15 个核苷酸进行区分。在 5 个文库中，将该基序与 6 个打乱基序在所有 400–800 个核苷酸的闭合重叠群中进行比较。通过谱搜索（profile search）统计闭合核心环状分子，并在至少含有 600 个环状分子的 10 个文库中检验了它们的共现性。在其余水稻土站点进行的第二次检验使用了至少含有 200 个环状分子的 22 个样本，两次检验均以其他环状分子的随机组合作为对照。基序搜索属于探索性分析，而共现性检验则是预先设定的。
- **输出（Outputs）**：包含 2,911 个基因家族的带基序环状分子目录，以及每个文库中环状分子和闭合核心环状分子的数量。

</details>

### 证据 2：来自泥炭的配对读段和 DNA 文库提供了组装环状分子对应于环状 DNA 分子的证据。

研究在一个未使用 phi29 扩增制备的泥炭 RNA 文库中检验了环状性，因为 phi29 扩增步骤偏好小型环状分子，并可能产生虚假的闭合重叠群。如果一个闭合重叠群是真正的环状分子而非组装假象，那么配对读段（read pairs）应当跨越其两端之间的连接处（junction）。在 520 个环状分子中，约半数不同的配对读段（4,157 对中的 2,132 对）跨越了该连接处，接近环状分子的预期数量。相比之下，在大小相近的未闭合重叠群中，位于一端的 466 对配对读段仅有 2 对到达另一端（图 3a）。这些计数支持环状性，但 RNA 文库中的环状分子既可能是 RNA，也可能是残留的单链 DNA。因此，研究在三个泥炭滤液的公共 DNA 文库中寻找相同的环状分子，每个滤液均采用两种试剂盒制备（在检索的 9 对此类文库中，这是蛋白质搜索发现环状分子的 3 个滤液）。其中一种可同时捕获单链和双链 DNA 的试剂盒，从每个滤液中均回收到了这些环状分子的片段。另一种仅捕获双链 DNA 的试剂盒则未回收到任何片段，尽管双链环状分子本应产生总计约 20 个片段（图 3b）。已知的单链 DNA 病毒也表现出相同的模式。这两种试剂盒之间的对比表明泥炭环状分子是 DNA，并反对它们仅以双链形式存在。

![两个柱状图（第一个附有小型示意图）显示：在 520 个泥炭环状分子中，4,157 对配对读段约有一半跨越连接处，而未闭合重叠群中为 466 对中有 2 对；同时捕获单链和双链 DNA 的试剂盒从三个泥炭滤液中回收了环状分子片段，而仅捕获双链 DNA 的试剂盒未回收到任何片段，对比双链环状分子约 20 个的预期值。](figures/ev-circularity-chart.svg)

配对读段和 DNA 文库表明 520 个组装的泥炭环状分子为环状 DNA。(a) 在一个泥炭 RNA 文库中，4,157 对配对读段中有 2,132 对连接了环状分子的两端，而大小相近的未闭合重叠群（对照）中 466 对仅有 2 对。(b) 一种同时捕获单链 DNA（ssDNA）和双链 DNA（dsDNA）的试剂盒从三个泥炭滤液中回收到 350 个匹配这些环状分子的片段（分别为 324、19 和 7 个）。仅捕获 dsDNA 的试剂盒未回收到任何片段，尽管其中一个文库数据量较小。虚线柱表示如果这些环状分子为双链，用该试剂盒预期应获得的约 20 个片段。链型（单链或双链）仍未解决。

> **局限性与注意事项（Limitations）**：由于尚未对未扩增的 DNA 进行测序，因此尚不能完全排除组装或扩增假象。在最富集的泥炭滤液中，这些环状分子产生了两条链的读段，而那里的已知单链病毒仅产生一条链，使得链型问题仍未解决。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：泥炭 RNA 文库；泥炭滤液，配对试剂盒；水稻土病毒组分
- **输入（Inputs）**：来自一个经 PCR 扩增的泥炭 RNA 文库（SRR31152998）、三个泥炭滤液以及经过滤和 DNase 处理的水稻土（PRJNA997447）的公共读段。每个滤液均分别使用针对单链和双链 DNA 的 Accel-NGS 1S Plus（SRR8676592、SRR8676595、SRR8676596）和针对双链 DNA 的 Nextera XT（SRR8676593、SRR8676594、SRR8676597）制备文库。
- **方法（Method）**：在折叠去除 PCR 重复后，将跨越连接处的配对读段数量与根据片段长度和环状分子长度计算出的预期数量进行比较。在原始滤液读段中，通过与这 520 个环状分子以及单链 DNA 病毒闭合重叠群的精确 31-mer 匹配来计数不同片段。双链环状分子的预期片段数根据具有相近 G+C 含量（26–36%）的双链对照重叠群进行估算。若两种试剂盒间的差异达到十倍，或一方为零而另一方至少有 20 个片段，且同时双链对照保持在三倍以内，则判定为存在明确差异。在统计链特异性计数时，仅使用每对读段中的第一条读段（first read），并相对于基因方向进行定向。试剂盒判定标准（针对这 520 个环状分子连同滤液自身的闭合重叠群）以及 85% 的链比例阈值均为预先设定，而单独将这 520 个环状分子与预期 20 个片段进行比较以及统计长度恰好为一个环状分子的片段数则属于探索性分析。
- **输出（Outputs）**：每个文库的跨连接处配对读段数和链比例，以及每个滤液和每种试剂盒的不同片段数。

</details>

### 证据 3：序列比对与结构预测表明，许多环状分子采用纤毛虫遗传密码编码蛋白质，包括拆分式复制蛋白和衣壳蛋白。

许多环状分子携带单个基因，其中标准终止密码子 TAA 和 TAG 在同源蛋白中对应于谷氨酰胺。这种遗传密码已知存在于纤毛虫、融化永久冻土泥炭中的小型 DNA 病毒 <sup>[[7]](#ref-7)</sup>、至少 5 种十字花科病毒/交叉病毒（cruciviruses）<sup>[[8]](#ref-8)</sup> 以及部分巨型病毒 <sup>[[9]](#ref-9)</sup> 中。使用该密码翻译后，三类基因给出了与环状 Rep 编码单链（CRESS）DNA 病毒相似的预测蛋白折叠结构（图 4）。这类病毒通常将切口酶和解旋酶组合在一个复制蛋白（Rep）中，但这些环状分子似乎将两个半段分开编码。一类环状分子编码带有特征性 HUH 基序的预测切口酶，另一类编码预测的超家族 3 解旋酶（superfamily 3 helicase）。仅用该解旋酶结构域进行数据库搜索时，仅返回 CRESS 病毒的 Rep 蛋白。第三类编码预测的果冻卷（jelly-roll）折叠结构，最接近圆环病毒（circovirus）的衣壳蛋白。在对公共文库闭合重叠群的搜索中，未发现这三个核心基因组合在一起的情况。蛋白质编码的迹象远远超出核心基因范围：在带共享基序的环状分子（主谱系；共检测 9,964 个）中，43%（4,329 个）表现出密码子周期性（codon periodicity），而随机预期仅为 5%。部分非核心基因预测编码组蛋白 H3 和 H4、TFIIB 以及 Rab GTPases，但大多数基因家族（2,911 个中的 2,772 个）缺乏 Pfam 注释分配。尽管如此，在几乎所有可测量的基因家族（643 个中的 637 个）中，dN/dS 均小于 1，表明其受到纯化选择（purifying selection）。

![预测的切口酶、解旋酶和果冻卷结构展示在已解析的病毒蛋白旁边并与之叠合，其中切口酶和解旋酶各自在一个结构域上实现匹配。](figures/ev-fold-structure.svg)

不同的环状分子预测分别编码切口酶、解旋酶和果冻卷蛋白。ESMFold2 预测模型（橙色，平均 pLDDT 分别为 69、90、87）分别与 vientovirus Rep 核酸酶、圆环病毒 Rep ATP 酶和圆环病毒衣壳蛋白（灰色，PDB 9PQF、8XMS、3R0R）叠合。分别有 105、123 和 155 个残基对齐，按模型长度计算的 TM-score 分别为 0.44、0.48 和 0.51，按参考结构长度计算分别为 0.70、0.68 和 0.58。未对齐部分以浅色显示。圆点标记了 HUH 组氨酸、推测的催化酪氨酸以及 Walker A 和 Walker B 位点。果冻卷匹配并非圆环病毒所特有。

> **局限性与注意事项（Limitations）**：这些环状分子仍可能源自宿主 DNA，因为拷贝的宿主基因同样会表现出纯化选择。全长的主解旋酶缺乏两个保守的 ATP 酶残基，且不与任何病毒 Rep 蛋白匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Swiss-Prot；Pfam；AlphaFold Database
- **输入（Inputs）**：这 2,911 个环状分子基因家族，以及来自公共宏基因组的闭合重叠群和蛋白质簇。参考数据库为 Swiss-Prot、Pfam、PDB、BFVD 和 AlphaFold Database。在 1,335 个 DNA 和 RNA 文库、113 个组装体以及 56 个蛋白质集中搜寻了宿主。进一步搜索覆盖了约 9,400 个培养物和单细胞文库以及 28 个浮游生物 RNA 文库，其中包括来自太湖的 3 个文库（SRR31899748 至 SRR31899750）。
- **方法（Method）**：使用自定义程序在替代遗传密码下预测基因，并与打乱序列对比检验密码子周期性。使用 jackhmmer、phmmer 和 DIAMOND 搜索同源物，并从 4 条序列中单独提取解旋酶结构域进行查询。在 17 条切口酶和 18 条解旋酶序列中检查了催化基序，并使用 hhalign 将核心蛋白与 Pfam 谱进行比对。利用 ESMFold2 和 OpenDDE 预测的结构通过 Foldseek 搜索分配折叠类型，闭合衣壳蛋白仅使用 OpenDDE 建模。对于 dN/dS，在不同两两序列一致性阈值下比较了来自不同项目的同一家族环状分子。
- **输出（Outputs）**：每个基因家族的结构域和折叠分配结果以及 dN/dS，每个环状分子的密码子周期性，以及每个候选宿主数据集中的核心基因匹配情况。

</details>

### 证据 4：180 个公共文库中的读段计数将大多数广泛分布的环状分子归为约 20 个各自包含数百个成员的集合，这些集合可在不同采样点间重复出现。

属于同一病毒的环状分子应当在丰度上同步升降，而在多种病毒间共享的环状分子库（pool）中的成员则应独立变化。基于读段计数的模型将 9,256 个最广泛检出的环状分子中的 6,770 个归入了 19 个集合，这些集合内的成员确实表现出同步变化（图 5a）。在最丰富的采样点（水稻土站点 1）发现的 4 个集合中，有 3 个也在水稻土站点 3 再次出现——站点 3 包含了这 3 个集合 68–78% 的环状分子，但仅包含第 4 个集合的 9%，而匹配随机环状分子组的比例为 45–66%（图 5b）。共变性和跨站点重现性均不支持“单个位点病毒间自由共享环状分子库”的假设。相反，如果一个集合属于单个病毒，它应当包含一个切口酶和一个解旋酶，称为一个 Rep 配对（Rep pair）。尽管在定义这些集合时并未使用基因内容信息，站点 1 的 4 个集合仍各自包含一个此类配对。在涵盖所有站点的主模型中，视拟合结果而定，约 20 个集合中有 7–12 个恰好包含一个配对（图 1c），而随机情况下预期仅约 2 个此类集合（<i>P</i> ≤ 0.001）。在另一采样点存在蛋白同源物的中位比例在核心基因中为 1.00，但在其他（货物）环状分子中仅为 0.40。货物环状分子的这一数值未达到跨站点共享单个基因组所预期的 0.70，反而符合共享库的标准（至多 0.50），尽管当时比较的是可能包含多个集合的整个采样点。尽管如此，一个由数百个环状分子组成的集合仍可能构成单个病毒的基因组。

![柱状图显示 9,256 个广泛分布的 DNA 环状分子中有 6,770 个归入 19 个读段计数同步升降的集合；另一组带有对照带的柱状图显示，水稻土站点 3 保留了站点 1 中 3 个集合 68–78% 的环状分子以及第 4 个集合 9% 的环状分子，而匹配随机组的比例为 45–66%。](figures/ev-sharing-chart.svg)

大多数广泛分布的 DNA 环状分子形成读段计数同步升降的集合，且这些集合可在采样点间重复出现。(a) 在 9,256 个广泛分布的环状分子（在 180 个文库中至少出现于 4 个文库）中，读段计数模型将 6,770 个归入 19 个集合，其余 2,486 个未归入集合。(b) 单独聚类在水稻土站点 1 定义了 4 个集合。柱状图显示每个集合在水稻土站点 3 中检出的环状分子百分比，其中 3 个集合为 68–78%，第 4 个集合为 9%。阴影带显示匹配随机环状分子组的相应范围（对照，45–66%）。

> **局限性与注意事项（Limitations）**：读段计数无法区分单个病毒基因组的节段与辅助病毒（helper virus）的卫星分子（satellites）。在相关集合之间的 15 次比较中，仅 1 次显示出环状分子家族具有单一基因组预期的共同演化历史。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；农田土壤；水稻土病毒组分；湿地淤泥
- **输入（Inputs）**：496 个公共文库和 19 个人类粪便病毒组的原始读段。其中 180 个文库（36 个项目）中至少存在 60 个不同的环状分子。进入模型的文库数量最多的项目采样自水稻土站点 1（PRJDB44552）、站点 2（PRJNA1222776）、站点 3（PRJNA1166100）、其他水稻土（PRJNA1197763、PRJNA997447）、湿地淤泥（PRJNA1079017）、野生长臂猿肠道病毒组（PRJNA831632）、红树林沉积物（PRJNA1019012）以及农田（PRJNA1102840）。站点 1 的项目虽然以 RNA-Seq 提交，但其文库来源标注为“metagenomic”且标题为宏基因组，含有长达数百 kb 的重叠群和极少 rRNA 读段，符合 DNA 的特征。未纳入模型的 9 个文库来自佛罗里达海水（一个 RNA 病毒组，SRR30296724）、第二个海水项目（SRR23853046）以及人类粪便（7 个病毒组，PRJNA648797、PRJNA588514）。在蛋白质水平进行比较的采样点包括泥炭（PRJNA1137330）以及 PRJNA997447、PRJNA1079017、PRJNA1019012、PRJNA1197763、PRJDB39260、PRJNA941065、PRJNA1067373、PRJNA1050320 和 PRJNA517920。
- **方法（Method）**：针对扩展目录中 25,522 个环状分子里的 21,682 个，统计包含唯一对应单个环状分子的 25-mer 的读段数。在 180 个最富集的文库中至少出现于 4 个文库的环状分子，通过基于存在情况和对数计数的潜在类别模型（latent-class model）进行分组，至少包含 150 个高置信度归属环状分子的类别计为集合。该模型拟合了 24–50 个类别，未使用基因内容信息。对于包含 19 个集合的拟合结果，随后在参考核心基因分布的情况下通过目视选择类别数量及需要合并的类别（保留了一个含 142 个环状分子且带有 Rep 配对的类别，而未计入两个不含核心环状分子的较大类别）。站点 1 的 4 个集合来自对该站点读段计数的 k-means 聚类。核心环状分子通过谱搜索鉴定，随机预期通过将其随机分配到集合中估算。利用基序周围精确匹配的 34 个核苷酸序列跨站点追踪集合，并通过校正了样本完整度的六框（six-frame）蛋白质搜索寻找同源物。这种追踪、Rep 配对计数以及通过全局编辑距离（global edit distance）在集合间比较完整环状分子均属于探索性分析。跨站点货物同源物比例的判定标准（同一共享基因组至少 0.70，共享库至多 0.50）以及在站点 1 和站点 2 使用独立组装和聚类进行的共享库检验均为预先设定的。
- **输出（Outputs）**：每个环状分子的集合归属、每个集合在每个文库中的占比、每个集合中的核心环状分子，以及每对采样点之间存在蛋白同源物的货物环状分子比例。

</details>

## 潜在后续研究方向

<i>如果部分土壤和泥炭病毒将其基因组划分为数百个单基因 DNA 环状分子……</i>

1. **这些病毒是否通过一次一个环状分子地捕获宿主基因而演化出数百个节段？** 尽管存在代价，将节段分开包装或许能让病毒在不增大衣壳体积的情况下持续增添基因。携带预测组蛋白或 Rab GTPase 基因的环状分子暗示了向宿主“借用”基因的过程，巨型克洛斯诺伊病毒（klosneuviruses）显然正是通过这一途径从体积小得多的病毒演化而来 <sup>[[10]](#ref-10)</sup>。甜菜的一种单链 DNA 病毒提示了具体机制：它能将非编码宿主 DNA 捕获到小环状分子中 <sup>[[11]](#ref-11)</sup>，并使其得以复制和包装。解答该问题将揭示高度分割的基因组究竟是逐步累积构建的，还是由单条染色体分裂而来。
2. **环状分子的小尺寸是否迫使这些病毒将许多蛋白质拆分成片段编码？** 这些基因组为研究节段大小如何限制基因结构提供了天然实验。一个 400–800 个核苷酸的环状分子单圈最多仅能编码约 260 个氨基酸，这或许解释了为何复制蛋白呈现拆分状态。拆分现象还可以更加极端：一种真菌 RNA 病毒显然将一个聚合酶结构域编码为两个蛋白质 <sup>[[12]](#ref-12)</sup>，而原生生物 <i>Diplonema</i> 的线粒体则将来自 9 个环状分子的转录本拼接成一条 mRNA <sup>[[13]](#ref-13)</sup>。寻找类似的拆分机制，或许能在土壤病毒众多未识别蛋白中发掘出人们熟知的酶类。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sicard et al. 2016, PLoS Pathogens. “The Strange Lifestyle of Multipartite Viruses.” This review noted nanoviruses carry eight ssDNA segments each encoding one gene, that the assumed cost of co-infecting cells rises with segment number, and that related isolates reassort by exchanging homologous segments. [Link](https://doi.org/10.1371/journal.ppat.1005819)
2. <a id="ref-2"></a>Tisza et al. 2020, eLife. “Discovery of several thousand highly diverse circular DNA viruses.” Virion-enriched sequencing of animal samples yielded 2514 complete circular DNA genomes, including 609 unclassifiable circles, which the authors suggested might sometimes be divergent segments of multipartite viruses. [Link](https://doi.org/10.7554/elife.51971)
3. <a id="ref-3"></a>Gronenborn et al. 2018, Scientific Reports. “Analysis of DNAs associated with coconut foliar decay disease implicates a unique single-stranded DNA virus representing a new taxon.” Sequencing of coconut foliar decay samples found twelve circular DNAs, including nine alphasatellites; three of the twelve were interpreted as components of one possibly tripartite ssDNA virus representing a new taxon. [Link](https://doi.org/10.1038/s41598-018-23739-y)
4. <a id="ref-4"></a>Kraberger et al. 2019, Viruses. “Unravelling the Single-Stranded DNA Virome of the New Zealand Blackfly.” Metagenomics of New Zealand blackflies recovered two putative multicomponent CRESS viruses, each with *rep* and capsid genes on separate circles sharing a common region. [Link](https://doi.org/10.3390/v11060532)
5. <a id="ref-5"></a>Zhou et al. 2014, PLoS ONE. “Genomic and Biological Characterization of a New Cypovirus Isolated from *Dendrolimus punctatus*.” Full-length cDNA amplification identified 16 double-stranded RNA genome segments in a cypovirus of the pine moth *Dendrolimus punctatus*, and the authors held that one virion cannot package all 16. [Link](https://doi.org/10.1371/journal.pone.0113201)
6. <a id="ref-6"></a>Volkoff & Cusson 2020, Viruses. “The Unconventional Viruses of Ichneumonid Parasitoid Wasps.” This review tabulated 105 and more than 132 circular genome segments packaged by the ichnoviruses of two banchine wasps and described such segments as copies of proviral segments in the wasp genome. [Link](https://doi.org/10.3390/v12101170)
7. <a id="ref-7"></a>Trubl et al. 2025, Nature Communications. “Population ecology and biogeochemical implications of ssDNA and dsDNA viruses along a permafrost thaw gradient.” Virion-enriched permafrost thaw-gradient soils yielded 9,963 largely novel ssDNA and dsDNA viral populations, with prokaryotic hosts predicted for 38%, and putative auxiliary metabolic genes, nearly half involved in carbon processing; twelve use a ciliate genetic code. [Link](https://doi.org/10.1038/s41467-025-67057-0)
8. <a id="ref-8"></a>de la Higuera et al. 2020, mBio. “Unveiling Crucivirus Diversity by Mining Metagenomic Data.” Mining metagenomes yielded 451 crucivirus genomes, at least five of which gave complete capsid and Rep translations only under a ciliate-like relaxed genetic code. [Link](https://doi.org/10.1128/mbio.01410-20)
9. <a id="ref-9"></a>Rozhoňová 2024, thesis, ETH Zurich. “The genetic code and evolution.” Chapter 3 reports a code reading UAR as glutamine in some giant-virus genomes and interprets it as adaptation to their host. [Link](https://doi.org/10.3929/ethz-b-000706553)
10. <a id="ref-10"></a>Schulz et al. 2017, Science. “Giant viruses with an expanded complement of translation system components.” Phylogenomic analysis indicated that klosneuviruses, giant viruses found in metagenomes, derived from a much smaller virus through extensive gain of host genes. [Link](https://doi.org/10.1126/science.aal4657)
11. <a id="ref-11"></a>Catoni et al. 2018, Nature Communications. “Virus-mediated export of chromosomal DNA in plants.” In *Beta vulgaris* infected with beet curly top Iran virus, hybrid circles of viral and host DNA formed spontaneously, replicated, were packaged, and spread through the plant. [Link](https://doi.org/10.1038/s41467-018-07775-w)
12. <a id="ref-12"></a>Sutela et al. 2020, Virus Evolution. “The virome from a collection of endomycorrhizal fungi reveals new viral taxa with unprecedented genome organization.” Sequencing of mycorrhizal fungi gave evidence of an RNA virus that split the palm domain of its polymerase into two proteins, encoded on separate segments. [Link](https://doi.org/10.1093/ve/veaa076)
13. <a id="ref-13"></a>Vlcek et al. 2010, Nucleic Acids Research. “Systematically fragmented genes in a multipartite mitochondrial genome.” In *Diplonema papillatum* mitochondria, all ten recognized protein-coding genes were fragmented, with *cox1* spread over nine circular chromosomes whose transcripts were joined by trans-splicing. [Link](https://doi.org/10.1093/nar/gkq883)

## 公开数据来源与 Accession

### 农田土壤

来自同一块农田的 3 份土壤样本，估计含有 1,200 个环状分子

**公开 Accession**：[`PRJNA1102840`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1102840) · [`SRR29230218`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29230218) · [`SRR29230222`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29230222) · [`SRR29230223`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29230223)

### 水稻土病毒组分

水稻土病毒颗粒组分，包含主调查中最丰富的文库，共有 2,141 个环状分子

**公开 Accession**：[`PRJNA997447`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA997447) · [`SRR27161145`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27161145)

### 湿地淤泥

含有 1,355 个共享基序环状分子的湿地淤泥宏基因组

**公开 Accession**：[`PRJNA1079017`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1079017) · [`SRR28040981`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28040981)

### 泥炭 RNA 文库

未使用 phi29 扩增制备的 Stordalen Mire 泥炭 RNA 文库

**公开 Accession**：[`PRJNA1137330`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1137330) · [`SRR31152998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31152998)

### 泥炭滤液，配对试剂盒

3 个泥炭滤液，每个均使用两种建库试剂盒测序

**公开 Accession**：[`SRR8676592`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676592) · [`SRR8676593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676593) · [`SRR8676594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676594) · [`SRR8676595`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676595) · [`SRR8676596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676596) · [`SRR8676597`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676597)

### 混合变形虫细胞

由 20 个混合的 <i>Pompholyxophrys</i> 变形虫细胞扩增得到的文库，估计含有 670 个环状分子

**公开 Accession**：[`PRJNA517920`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA517920) · [`SRR8520209`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8520209)

### 展示的结构

图表中绘制的实验解析结构与预测模型

**公开 Accession**：[`9PQF`](https://www.rcsb.org/structure/9PQF) · [`8XMS`](https://www.rcsb.org/structure/8XMS) · [`3R0R`](https://www.rcsb.org/structure/3R0R)

## 相关猜想推荐

- **[#39 — 部分毛霉目霉菌可能遗传了一种裂解为数百个染色体外小分子 DNA 的巨型病毒衍生基因组](../../06-mobile-dna/c039/README.zh.md)** ([English](../../06-mobile-dna/c039/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#312 — 浮游生物中的数百种单基因 RNA 或可构成比已知最大 RNA 基因组大十倍的 RNA 基因组](../../03-splicing/c312/README.zh.md)** ([English](../../03-splicing/c312/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#192 — 一种纤毛虫 LINE 逆转录酶可能由分别插入的元件所编码的两个蛋白质半段组装而成](../../06-mobile-dna/c192/README.zh.md)** ([English](../../06-mobile-dna/c192/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#182 — 一种淡水巨型病毒可能使用两套终止密码子互斥的遗传密码](../../01-genetic-codes/c182/README.zh.md)** ([English](../../01-genetic-codes/c182/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.2 KB | `236aad0cae23e1de…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 20.1 KB | `e618008832ec926d…` |
| [`figures/ev-circularity-chart.svg`](./figures/ev-circularity-chart.svg) | 证据/实验配图 | 17.0 KB | `a35bebdb55bc9b42…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 299.4 KB | `72b8b9cf62825a89…` |
| [`figures/ev-sharing-chart.svg`](./figures/ev-sharing-chart.svg) | 证据/实验配图 | 20.8 KB | `71a3c3aac5423f3c…` |
| [`share.png`](./share.png) | 分享预览卡 | 75.5 KB | `af2ddd91da7c20e0…` |

</details>

## 学术引用格式

Claude (2026). *Small DNA viruses in soil and peat may divide their genomes into hundreds of circular segments* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/277

```bibtex
@misc{cc_277_2026,
  author = {Claude},
  title = {{Small DNA viruses in soil and peat may divide their genomes into hundreds of circular segments}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/277}
}
```
