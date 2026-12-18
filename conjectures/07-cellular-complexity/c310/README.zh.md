[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/310)

# 猜想 #310：发光被囊动物大西洋火体虫（<i>Pyrosoma atlanticum</i>）可能遗传一种携带生物发光基因的基因组缩减细菌

<sub>英文原题：A genome-reduced bacterium with bioluminescence genes may be inherited by the luminous tunicate *Pyrosoma atlanticum*</sub>

> **火体虫的一种基因组缩减细菌** — 在所调查的全部十个火体虫群体中均检测到该细菌 563-kb 基因组的标记基因，但该基因在海水中极为稀少。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#310`（`c310`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因进化, 细胞器与共生 |
| **数据模态** | 微生物, 动物, 进化, 基因与 RNA, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（22 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Gene gain and loss · Symbiosis · Gene loss · Microbial genomics · genome reduction · bioluminescence · tunicates · Pyrosoma atlanticum colonies and a Vibrio-related bacterium</sub>

## 成立意义

火体虫是一类会发光的群体被囊动物，但其光亮是否由细菌产生长期以来一直存在争议。已知利用发光细菌的鱿鱼和鱼类通常被认为是从海水中获取这些细菌，而某些线虫则会垂直遗传其体内的发光细菌。如果这一猜想成立，某一种火体虫就会遗传一种已经丢失大部分基因组、却仍保留发光基因的细菌。因此，动物的发光能力可能源自亲代传递给后代的微生物。

## 摘要

某些线虫能够遗传发光细菌 <sup>[[1]](#ref-1)</sup>，而长期以来也有观点认为火体虫同样如此 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>。火体虫发光器提取物确实具有细菌荧光素酶活性 <sup>[[5]](#ref-5)</sup>，但此前尚未有任何已鉴定的火体虫细菌被证明是可以遗传的。如今，来自大西洋火体虫（<i>Pyrosoma atlanticum</i>）群体的宏基因组测序读段组装出了一种与弧菌（<i>Vibrio</i>）相关的细菌的 563-kb 基因组，其 16S 标记与此前在火体虫群体中报道的一种占优势的新型弧菌（<i>Vibrio</i>）相吻合 <sup>[[6]](#ref-6)</sup>。该基因组缺乏负责 DNA 复制（<i>dnaA</i>）、细胞分裂（<i>ftsZ</i>）和重组（<i>recA</i>）的关键基因，却保留了负责生物发光的 <i>lux</i> 基因。扩增子调查将该细菌与其宿主关联起来：在所有十个采样的群体中都检测到了该细菌的 16S rRNA 基因，而在海水中仅极少出现或呈痕量水平。此外，在五个群体中，该细菌的蛋白编码基因与宿主线粒体具有一致的系统发育关系，这与两者共同由亲代向下传递的预期相符。因此，<i>P. atlanticum</i> 可能是遗传了这种细菌，而非从海水中获取（图 1a）。

## 概览主图

![一只鱿鱼从海水中获取发光细菌，而火体虫群体则可能将其 563-kb 基因组中缺乏 dnaA、ftsZ 和 recA 但保留 lux 基因的细菌传递给后代；柱状图显示该细菌存在于全部十个群体中但在海水中极为稀少，且其基因支持宿主的线粒体系统发育树。](figure.svg)

发光被囊动物大西洋火体虫（<i>Pyrosoma atlanticum</i>）可能遗传一种保留生物发光（<i>lux</i>）基因的基因组缩减细菌。（a）鱿鱼可能从海水中获取发光细菌，而 <i>P. atlanticum</i> 则可能从亲本群体获得其细菌。放射线表示细菌发光（在后代中亦可能存在）。虚线标示拟议特征或未发现的基因（<i>dnaA</i>，复制；<i>ftsZ</i>，分裂；<i>recA</i>，重组）。基因组未按比例绘制。（b）该细菌的 16S rRNA 基因标记出现在全部十个群体中，但在 720 个墨西哥湾海水数据集中仅出现在 4 个中。八个太平洋海水文库（未作图）含有痕量水平。作为对照的发光杆菌（<i>Photobacterium</i>，一种近缘细菌）的标记出现在 488 个墨西哥湾数据集中，且大多为痕量水平。（c）在五个群体中，该基因组缩减细菌的蛋白编码基因与宿主线粒体的系统发育树相互吻合。柱状图统计了支持度最弱（决定性最低）的四群体组合中细菌 DNA 的信息位点（即支持某一种树形而非其他树形的位点）数量。在这些位点中，有 16 个支持宿主线粒体树，有 3 个与之冲突。

## 计算证据

### 证据 1：来自两个大西洋火体虫（<i>Pyrosoma atlanticum</i>）群体的宏基因组读段揭示了一种细菌，其缩减的基因组缺乏负责 DNA 复制、细胞分裂和重组的关键基因。

来自一个澳大利亚群体扩增 DNA 的 HiFi 长读段组装出了一条仅 563 kb 的环状细菌重叠群（GC 含量 29%，407 个开放阅读框）。来自一个美国群体未扩增 DNA 的 Illumina 读段给出了大小相近的组装结果，且来自两个群体的读段均跨越了使其成环闭合的连接位点。该重叠群缺乏负责复制起始（<i>dnaA</i>）、细胞分裂（<i>ftsZ</i>）以及重组与修复（<i>recA</i>、<i>recF</i>、<i>lexA</i> 和 <i>ruvB</i>）的基因，尽管它保留了 <i>recBCD</i>（图 2a）。它还缺乏糖酵解、脂多糖合成和核黄素合成（除 <i>ribF</i> 外）的完整基因。由于近缘细菌（弧菌科 Vibrionaceae）拥有两条染色体，该重叠群原本可能只是第二条染色体，而缺失的基因位于主染色体上。然而，该重叠群更像一条主染色体：两个组装结果均编码了 54 种核糖体蛋白中的 52 种，而四种近缘物种的第二条染色体仅编码极少或完全不编码这些蛋白（图 2b）。该重叠群还编码了全部氨酰-tRNA 合成酶、所有 20 种氨基酸对应的 tRNA 以及一套 rRNA。此外，序列搜索和一个 Hi-C 文库均未发现另一条约 10 kb 或更大的复制子。综合来看，这些结果表明该重叠群就是一个完整基因组，甚至比发光鱼类共生菌的缩减基因组（约 1–2.6 Mb）还要小 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。

![一个 563-kb 环状细菌基因组缺乏 dnaA、ftsZ、recA、recF、lexA 和 ruvB 但保留 recBCD；柱状图显示来自两个 Pyrosoma atlanticum 群体的该细菌各含有 54 个核糖体蛋白基因中的 52 个，而三个近缘物种的主染色体含有 53 个，四个近缘物种的第二条染色体仅含有 0 至 4 个。](figures/ev-genome-chart.svg)

来自大西洋火体虫（<i>Pyrosoma atlanticum</i>）的一条环状细菌重叠群缺乏关键基因，却类似主染色体，提示其是一个完整基因组。（a）虚线框标示在澳大利亚群体该重叠群中未发现的基因。（b）柱状图统计了核糖体蛋白基因数量。来自澳大利亚群体和美国群体的该细菌组装结果均携带 54 个中的 52 个。对照为具有两条染色体的近缘细菌（弧菌科 Vibrionaceae）。其中三个物种的主染色体各自携带 53 个，而它们的第二条染色体在这些物种中一个也不携带，在另一个额外物种中仅携带 4 个。圆环代表重叠群和染色体，未按比例绘制。

> **局限性与注意事项（Limitations）**：该重叠群可能并非完整基因组，因为序列搜索可能会遗漏低拷贝复制子。缺失的 <i>dnaA</i>、<i>ftsZ</i> 和 <i>recA</i> 基因确实出现在美国群体中，但似乎属于第二种细菌。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 测序读段；RefSeq 弧菌科（Vibrionaceae）基因组；Swiss-Prot 蛋白
- **输入（Inputs）**：一个澳大利亚群体的 HiFi 读段（ERR16680687）及一个美国群体两个片段的 Illumina 读段（ERR16728403、ERR16728405），均来自 PRJEB107504。四种近缘细菌的两条染色体（GCF_000011805.1、GCF_000196255.1、GCF_002381345.1、GCF_024346975.1）。大肠杆菌（<i>Escherichia coli</i>）K-12 的 Swiss-Prot 蛋白、77 个弧菌（<i>Vibrio</i>）蛋白以及用于检测缺失基因的 29 个标记。
- **方法（Method）**：使用 minimap2 将读段比对跨越成环连接处。使用 Prodigal、barrnap 和 ARAGORN 预测基因，并用 DIAMOND 鉴定其蛋白。通过六框 DIAMOND 和 tblastn 搜索（E ≤ 0.001）寻找缺失基因。利用上述 29 个标记，并通过筛查 ERR16728405 重叠群（测序深度 35 至 200 倍，GC 含量 18–40%）中的细菌蛋白来寻找其他复制子。将与其他重叠群的 Hi-C 接触信号与随机读段进行比较。完整基因组的判定标准（包括至少含有 90% 的核糖体蛋白）为事先设定，而测序深度与 GC 含量范围以及细菌丰度估计则为事后确定。
- **输出（Outputs）**：环状重叠群的长度、GC 含量与测序深度，每次测序运行中跨越连接处的读段数，以及每个复制子的核心基因数。

</details>

### 证据 2：来自同一批两个群体的组装结果显示，尽管存在上述基因丢失，该细菌仍保留了六个完整的用于生物发光的 <i>lux</i> 基因。

对该缩减基因组的搜索发现了发光基因 <i>luxCDABEG</i>，但未发现群体感应基因 <i>luxR</i>、<i>luxI</i>、<i>luxS</i> 或 <i>luxO</i>。在澳大利亚和美国的 <i>P. atlanticum</i> 群体中，保留下来的这六个基因均保持常规排列顺序且为全长，没有提前终止密码子或插入缺失（图 3a）。这些基因似乎还受到纯化选择的作用，因为它们在这一对群体中的 dN/dS 比值仅为 0.20，接近全基因组水平（0.22；图 3b）。由于群体中的其他细菌也可能携带这些基因，研究人员对 <i>lux</i> 读段进行了溯源。在一次 DNA 测序运行所检视的全部 70 条 <i>lux</i> 读段中，均来自该缩减基因组，这不支持该样本中存在第二个来源。同样，在来自四个群体转录组的 270 条 <i>lux</i> 读段中（其中大部分来自某一个转录组），该基因组占据了 269 条。此外，另一个火体虫属 <i>Pyrostremma</i> 的转录组中含有 14 个基因（包括 <i>lux</i> 基因），它们在序列上与该缩减基因组的相似度高于与五个参考基因组中任一个的相似度。而且，其 Lux 蛋白与哈氏弧菌（<i>Vibrio harveyi</i>）Lux 蛋白的相似程度大致相当于近缘细菌的 Lux 蛋白与后者的相似程度，而核心蛋白 RpoB 的分化则大得多（一致性为 59%，近缘物种中为 87–92%）。因此，<i>lux</i> 基因在基因组缩减过程中得以留存，且 <i>Pyrostremma</i> 似乎也寄主着一种同样携带这些基因的近缘细菌。

![基因图谱显示澳大利亚和美国群体细菌中的 luxC、luxD、luxA、luxB、luxE 和 luxG 均完整存在且四个群体感应基因未发现，旁边柱状图显示六个 lux 基因的 dN/dS 为 0.20、全基因组为 0.22，远低于无选择作用时预期的 1。](figures/ev-lux-chart.svg)

该基因组缩减细菌保留了六个完整的发光（<i>lux</i>）基因，且这些基因似乎处于纯化选择之下。（a）在来自两个大西洋火体虫（<i>Pyrosoma atlanticum</i>）群体的组装结果中，这些基因（未按比例绘制）保持常规顺序且无提前终止密码子或插入缺失，而四个群体感应基因未被发现。（b）柱状图显示两个组装结果之间的 dN/dS（非同义替换率与同义替换率之比）。六个 <i>lux</i> 基因的比值为 0.20，全基因组对照（包含两个组装结果共有的全部 382 个基因）的比值为 0.22。两个比值均远低于无选择作用时预期的值 1（虚线）。

> **局限性与注意事项（Limitations）**：存在完整的 <i>lux</i> 基因并不表明该细菌就是火体虫发光的来源。其荧光素酶与一种灯眼鱼共生菌的荧光素酶相似，但火体虫提取物在动力学特性上与灯眼鱼提取物不同，反而指向发光杆菌属（<i>Photobacterium</i>）<sup>[[5]](#ref-5)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 测序读段；SRA 火体虫转录组；细菌参考蛋白
- **输入（Inputs）**：该缩减基因组的蛋白编码基因，以及美国群体的一次 DNA 测序运行（ERR16728403）。<i>P. atlanticum</i> 的转录组（ERR16839084、SRR26427028–30、SRR26965609），以及一个以 <i>Pyrosomella verticillata</i> 名义提交但与美国群体线粒体匹配的样本（SRR6363556）。刺火体虫（<i>Pyrostremma spinosum</i>）的 RNA 读段（SRR26427027）及转录组重叠群（SRR26427025、PRJNA1029749）。用于 <i>Pyrostremma</i> 比较的五个参考基因组的蛋白，其中包括 <i>E. altilux</i>，但不包括灯眼鱼共生菌。
- **方法（Method）**：使用 Prodigal 预测基因，计算两个组装结果之间的 dN/dS，并使用 minimap2 比对 <i>lux</i> 读段。若 <i>lux</i> 基因的表达量在由六个相邻基因组成的所有窗口中排名前四分之一，则计为高表达。该检验事先规定该细菌蛋白编码基因上的总读段数至少为 500 条。使用 DIAMOND blastx（E ≤ 1e-10）搜索 <i>Pyrostremma</i> 重叠群。如果某个基因与该缩减基因组的序列一致性超过 50%，且比与任何参考基因组的一致性高出超过 3 个百分点，则将其计入。
- **输出（Outputs）**：<i>lux</i> 基因的存在情况与排列顺序、各基因集的 dN/dS、比对到及未比对到该缩减基因组上的 <i>lux</i> 读段数，以及每个 <i>Pyrostremma</i> 基因的氨基酸一致性。

</details>

### 证据 3：扩增子调查显示，该细菌的 16S rRNA 基因存在于所检视的全部十个群体中，但在海水中极为稀少。

研究人员在群体与海水中搜索了该细菌 16S rRNA 基因的一个标记，因为仅凭基因组缩减并不足以推断垂直遗传：虽然有一种基因组缩减共生菌在其被囊动物宿主发生隐存物种形成的过程中得以持续保留 <sup>[[9]](#ref-9)</sup>，但𩽾𩾌鱼和灯眼鱼的基因组缩减共生菌似乎来自环境 <sup>[[8]](#ref-8),[[10]](#ref-10)</sup>。在对来自美国太平洋沿岸 <sup>[[6]](#ref-6)</sup> 和墨西哥湾 <sup>[[11]](#ref-11)</sup> 调查数据的重新分析中，每一个 <i>P. atlanticum</i> 群体都含有该标记，占 16S 读段的 0.3% 至超过 80%（图 4）。相比之下，在太平洋调查的八个海水文库中，该标记在每个文库中仅占读段的 0.01–0.06%。即便是这些痕量信号，也大多看似是从群体文库中错误分配过来的读段（串扰，crosstalk）。在另外进行的墨西哥湾海水调查中，该标记在 720 个数据集中仅出现于 4 个，而近缘菌发光杆菌（<i>Photobacterium</i>）的标记则出现在 488 个数据集中，且大多为痕量水平（图 1b）。此外，在海水宏基因组和宏转录组中检测到该基因组缩减细菌的地方，通常都伴随有宿主序列。因此，在所检视的数据集中，该细菌主要与其宿主共存，这一分布特征与垂直遗传相一致。

![同一对数坐标轴上的两个独立区间显示，该基因组缩减细菌在全部十个 Pyrosoma atlanticum 群体中占 16S 读段的 0.3% 至超过 80%，而在八个太平洋海水文库中仅占 0.01% 至 0.06%。](figures/ev-seawater-chart.svg)

该基因组缩减细菌的 16S rRNA 基因存在于所检视的全部十个大西洋火体虫（<i>Pyrosoma atlanticum</i>）群体中，但在海水中极为稀少。柱条跨度以对数尺度表示该细菌在 16S 扩增子读段中所占的最低至最高比例。在对照组（来自美国太平洋沿岸调查的八个海水文库；左）中，该细菌占读段的 0.01–0.06%。这些痕量信号大多看似是从群体文库错误分配过来的读段。而在同一项调查以及来自墨西哥湾的火体虫群体（右）中，该细菌占读段的 0.3% 至超过 80%。

> **局限性与注意事项（Limitations）**：在海水中稀少并不足以确立遗传关系，因为群体仍可能获取作为自由生活细胞存在、或由邻近群体脱落到水中的该细菌。该细菌有时会在海水中出现，而其中几乎没有或完全没有宿主序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 16S 扩增子测序运行；SRA 与 ENA 海水宏转录组；被囊动物测序读段
- **输入（Inputs）**：十个 <i>P. atlanticum</i> 群体的 16S 扩增子读段（PRJNA659246、PRJNA636187；SRR11928476 与 ERR16728403 所属群体具有相同的采样日期和坐标，可能是同一群体）、八个美国太平洋海水文库 <sup>[[6]](#ref-6)</sup>，以及 720 个墨西哥湾海水数据集，包括技术重复（PRJNA429259、PRJNA544332）。从六个项目随机抽取的 198 个海水宏转录组测序运行，主要来自加利福尼亚海流（PRJNA665326、PRJNA1088233、PRJNA555783、PRJNA966115、PRJNA1258289、PRJEB6609；部分样本存在重复提交）。
- **方法（Method）**：在扩增子读段中搜索该细菌的标记——一段位于 16S V4 区的 43 核苷酸序列，与太平洋调查中报道的新型弧菌（<i>Vibrio</i>）相吻合 <sup>[[6]](#ref-6)</sup>。同时在墨西哥湾海水数据集中搜索了发光杆菌（<i>Photobacterium</i>）标记。在宏转录组中搜索该细菌的基因及宿主序列（至少一个线粒体 k-mer），并在含有该细菌的宏基因组中搜索宿主核基因组读段。宿主序列的阈值（最多占宏转录组测序运行的 5%）以及优势菌株的阈值（至少 95%）均事先规定。
- **输出（Outputs）**：每个群体和海水数据集中该细菌标记的存在情况、每个墨西哥湾数据集中 <i>Photobacterium</i> 标记的存在情况，以及每个宏转录组中宿主序列的存在情况。

</details>

### 证据 4：来自五个群体的 DNA 和 RNA 读段为该细菌的蛋白编码基因与宿主线粒体给出了相同的系统发育树，符合垂直遗传的预测。

为检验该细菌与宿主线粒体是否共享同一谱系，研究人员比较了它们在五个 <i>P. atlanticum</i> 群体中的基因。在所有可能的四个群体组合中，该细菌的单拷贝蛋白编码基因均支持与线粒体基因相同的系统发育树（bootstrap 支持率为 99.8–100%）。即使在决定性最低的组合中，也有 16 个信息位点支持该树，仅 3 个与之冲突（图 1c）。细菌之间的遗传距离也随线粒体之间遗传距离的增加而增大（Mantel <i>r</i> = 0.98），但在这些群体所代表的四个谱系之间，并不随地理距离的增加而增大。细菌与宿主之间的一致性还延伸至另外九个样本，其中大多数为含有火体虫序列的海水样本。在这些样本中，有 266 条读段来自宿主线粒体谱系所预测的细菌谱系，只有 1 条不符。综合来看，这些结果与该细菌由亲代传递给后代相一致。

> **局限性与注意事项（Limitations）**：相互吻合的系统发育树并不能确立遗传关系，因为这也可能反映了偶然性、地理因素或隐存宿主物种。在单一宿主谱系内部，细菌与宿主遗传距离之间原本预期的相关性并不显著（11 个样本）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA 测序读段；SRA 火体虫转录组
- **输入（Inputs）**：一个澳大利亚群体的读段（ERR16680687，以及来自约 130 km 外第二个样本的 ERR16728404）、两个美国群体的读段（DNA：ERR16728403 和 ERR16728405；RNA：ERR16839084）、一个菲律宾群体的读段（PRJNA1029749），以及一个来自圣地亚哥以西太平洋群体的读段（RNA：SRR26965609，提交物种为 Pyrosomatidae sp.）。该细菌的单拷贝蛋白编码基因（48.4 kb）与宿主的线粒体基因（13.8 kb）。
- **方法（Method）**：将读段比对至细菌基因（一致性 ≥92%）和线粒体基因（一致性 ≥88%），并在一致率达到 85% 时判读共识碱基。系统发育树依据位点计数而非最大似然法或邻接法推断。在每一组四个群体中，使用自编程序统计信息位点，并对 1-kb 窗口进行 1,000 次自展（bootstrap）抽样。通过 Mantel 检验比较遗传距离。判定树形一致的阈值（三分之二的信息位点）以及加利福尼亚样本相关性的阈值（<i>P</i> < 0.01）均事先规定，对同一地点宿主谱系的比较亦为事先规定。
- **输出（Outputs）**：每组四个群体的位点计数与 bootstrap 支持率、每对群体的细菌与线粒体遗传距离，以及这些距离之间的相关性。

</details>

## 潜在后续研究方向

<i>如果火体虫遗传了一种保留生物发光基因的基因组缩减细菌……</i>

1. **一个群体中的所有发光器是否都源自与该细菌一同遗传下来的母体细胞？** 动物通常由单个受精卵发育而来，但遗传共生体可能会使它们成为跨两代嵌合体。火体虫（<i>Pyrosoma</i>）的发光器由充满疑似细菌的细胞构成 <sup>[[4]](#ref-4)</sup>，而在蚧壳虫 <i>Puto superbus</i> 中，充满细菌的细胞会整细胞迁移至发育中的卵细胞 <sup>[[12]](#ref-12)</sup>。长期以来被认为将火体虫细菌带入胚胎的母体滤泡细胞，随后可能增殖并为整个群体的发光器提供细胞来源。若这些发光器中存在截然不同的核基因型，将可能揭示一种在生殖系之外遗传的脊索动物细胞谱系。
2. **该细菌是否正在演化为一种借助线粒体分裂机制进行分裂的发光细胞器？** 共生关系曾产生供给能量或营养的细胞器，而制造光亮将是一种全新的细胞器功能。原生生物 <i>Angomonas deanei</i> 为其共生体提供了部分分裂机器 <sup>[[13]](#ref-13)</sup>，而一种海洋藻类的固氮蓝细菌也已整合进宿主细胞器的分裂过程 <sup>[[14]](#ref-14)</sup>。在其组装基因组中，火体虫的这种细菌缺乏分裂基因 <i>ftsZ</i>，因此宿主细胞可能会利用使线粒体收缩缢裂的动力蛋白样蛋白 Drp1 来分裂该细菌。这种由宿主驱动的分裂将表明，动物和原生生物通过相似的步骤获得细胞器。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Ciche et al. 2008, Applied and Environmental Microbiology. “Cell Invasion and Matricide during Photorhabdus luminescens Transmission by Heterorhabditis bacteriophora Nematodes.” Tracked fluorescent *Photorhabdus* in *Heterorhabditis bacteriophora* and found maternal transmission: symbionts invaded the mother’s rectal gland, reaching offspring developing by intrauterine hatching and matricide. [Link](https://doi.org/10.1128/AEM.02646-07)
2. <a id="ref-2"></a>Pierantoni 1921, Pubblicazioni della Stazione Zoologica di Napoli 3, 191–222. “Gli organi luminosi simbiotici ed il loro ciclo ereditario in *Pyrosoma giganteum*.”
3. <a id="ref-3"></a>Lexikon der Biologie, Spektrum. The entry Leuchtsymbiose states that the luminous bacteria of pyrosomes colonize some follicle cells, which then enter the embryo. [Link](https://www.spektrum.de/lexikon/biologie/leuchtsymbiose/39074)
4. <a id="ref-4"></a>Mackie and Bone 1978, Proceedings of the Royal Society B. “Luminescence and associated effector activity in *Pyrosoma* (Tunicata: Pyrosomida).” Described the histology and the luminescent and ciliary responses of *Pyrosoma*. [Link](https://doi.org/10.1098/rspb.1978.0081)
5. <a id="ref-5"></a>Leisman et al. 1980, Science. “Bacterial Origin of Luminescence in Marine Animals.” Light organ extracts of squids, fishes, and pyrosomes showed bacterial luciferase activity, with pyrosome enzyme kinetics resembling *Photobacterium*, though luminous bacteria could not be cultured. [Link](https://doi.org/10.1126/science.208.4449.1271)
6. <a id="ref-6"></a>Thompson et al. 2021, ISME Communications. “Host-specific symbioses and the microbial prey of a pelagic tunicate (*Pyrosoma atlanticum*).” 16S sequencing of *Pyrosoma atlanticum* colonies found 14 pyrosome-specific or enriched *Vibrio*, *Photobacterium*, and *Aliivibrio* ASVs, including dominant novel *Vibrio* ASVs, varying among colonies. [Link](https://doi.org/10.1038/s43705-021-00007-1)
7. <a id="ref-7"></a>Hendry et al. 2013, Environmental Microbiology. “Genomic signatures of obligate host dependence in the luminous bacterial symbiont of a vertebrate.” Draft genome of the flashlight-fish luminous symbiont *Candidatus* Photodesmus katoptron was reduced by 80% relative to close relatives, lacking most amino acid synthesis genes. [Link](https://doi.org/10.1111/1462-2920.12302)
8. <a id="ref-8"></a>Hendry et al. 2018, mBio. “Ongoing Transposon-Mediated Genome Reduction in the Luminous Bacterial Symbionts of Deep-Sea Ceratioid Anglerfishes.” Sequencing of lure symbionts from two ceratioid anglerfishes found genomes of 2.1 and 2.6 Mb, about half the size of free-living *Enterovibrio* relatives. [Link](https://doi.org/10.1128/mbio.01033-18)
9. <a id="ref-9"></a>Kwan and Schmidt 2013, PLoS One. “Bacterial Endosymbiosis in a Chordate Host: Long-Term Co-Evolution and Conservation of Secondary Metabolism.” The intracellular, genome-reduced symbiont *Candidatus* Endolissoclinum faulkneri persisted through cryptic speciation of its tunicate host. [Link](https://doi.org/10.1371/journal.pone.0080822)
10. <a id="ref-10"></a>Baker et al. 2019, eLife. “Diverse deep-sea anglerfishes share a genetically reduced luminous symbiont that is acquired from the environment.” Across six deep-sea anglerfish genera, genome-reduced luminous symbionts showed no host codivergence, were shared among hosts, and were detected in seawater, indicating environmental acquisition. [Link](https://doi.org/10.7554/elife.47606)
11. <a id="ref-11"></a>Berger et al. 2021, Frontiers in Marine Science. “Microscopic and Genetic Characterization of Bacterial Symbionts With Bioluminescent Potential in *Pyrosoma atlanticum*.” Using 16S sequencing, FISH, and electron microscopy, this study identified a *Photobacterium* r33-like symbiont as the most abundant bacterium, concentrated in *Pyrosoma atlanticum* light organs. [Link](https://doi.org/10.3389/fmars.2021.606818)
12. <a id="ref-12"></a>Szklarzewicz et al. 2017, PROTOPLASMA. “Symbiotic microorganisms in Puto superbus (Leonardi, 1907) (Insecta, Hemiptera, Coccomorpha: Putoidae).” In the scale insect *Puto superbus*, entire bacteria-filled cells crossed the follicular epithelium and gathered at one pole of the oocyte during symbiont transmission. [Link](https://doi.org/10.1007/s00709-017-1135-7)
13. <a id="ref-13"></a>Maurya et al. 2025, mBio. “Host-encoded ETP2 is involved in recruiting the dynamin-like protein ETP9 to the endosymbiont division site in trypanosomatid Angomonas deanei.” A nucleus-encoded component of the endosymbiont’s division machinery was identified in the trypanosomatid *Angomonas deanei*, supporting the view that an intermediate between endosymbiont and organelle had evolved. [Link](https://doi.org/10.1128/mbio.02247-25)
14. <a id="ref-14"></a>Coale et al. 2024, Science. “Nitrogen-fixing organelle in a marine alga.” The nitrogen-fixing cyanobacterium UCYN-A was tightly integrated into a marine alga’s cell architecture and organellar division and also imported algal proteins, marking it as an early-stage organelle. [Link](https://doi.org/10.1126/science.adk1075)

## 公开数据来源与 Accession

### Sanger 火体虫测序

来自澳大利亚和美国的 <i>Pyrosoma atlanticum</i> 群体长读长、短读长及 RNA 测序数据

**公开 Accession**：[`PRJEB107504`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB107504) · [`ERR16680687`](https://www.ebi.ac.uk/ena/browser/view/ERR16680687) · [`ERR16728402`](https://www.ebi.ac.uk/ena/browser/view/ERR16728402) · [`ERR16728403`](https://www.ebi.ac.uk/ena/browser/view/ERR16728403) · [`ERR16728404`](https://www.ebi.ac.uk/ena/browser/view/ERR16728404) · [`ERR16728405`](https://www.ebi.ac.uk/ena/browser/view/ERR16728405) · [`ERR16839084`](https://www.ebi.ac.uk/ena/browser/view/ERR16839084)

### 同济火体虫转录组

<i>Pyrosoma atlanticum</i> 和 <i>Pyrostremma spinosum</i> 转录组读段

**公开 Accession**：[`PRJNA1029749`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1029749) · [`SRR26427024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427024) · [`SRR26427030`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427030) · [`SRR26427028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427028) · [`SRR26427025`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427025) · [`SRR26427027`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427027) · [`SRR26427029`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427029)

### Bigelow 海洋无脊椎动物

来自圣地亚哥以西太平洋的火体虫 RNA 长读段（提交物种为 Pyrosomatidae sp.）

**公开 Accession**：[`PRJNA1039758`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1039758) · [`SRR26965609`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26965609)

### 被囊动物系统发育基因组学转录组

火体虫 RNA（提交物种为 <i>Pyrosomella verticillata</i>）

**公开 Accession**：[`PRJNA421093`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA421093) · [`SRR6363556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6363556)

### 弧菌科（Vibrionaceae）参考基因组

用作基因目录对照的双染色体弧菌科（Vibrionaceae）基因组（三个完整基因组，<i>E. altilux</i> 为染色体水平）

**公开 Accession**：[`GCF_000011805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000011805.1/) · [`GCF_000196255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000196255.1/) · [`GCF_002381345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002381345.1/) · [`GCF_024346975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_024346975.1/)

### Swiss-Prot 蛋白

用于基因搜索的已审校大肠杆菌（<i>Escherichia coli</i>）K-12 蛋白、发光蛋白及群体感应蛋白

## 相关猜想推荐

- **[#181 — 一种纤毛虫可能利用 N 端靶向序列将一种好氧细菌改造成了细胞器](../../07-cellular-complexity/c181/README.zh.md)** ([English](../../07-cellular-complexity/c181/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#77 — 被囊动物的 DNA 病毒 Polinton 可能在类 CRISPR 阵列中储存反义基因片段](../../02-gene-editors/c077/README.zh.md)** ([English](../../02-gene-editors/c077/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#40 — 海洋浮游生物中绿藻内共生体 mRNA 的 RNA 编辑或将大量富含终止密码子的转录本转化为蛋白质编码 mRNA](../../04-central-dogma/c040/README.zh.md)** ([English](../../04-central-dogma/c040/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#286 — 水平转移可能曾反复将数千碱基 DNA 片段在珊瑚与海葵的不同科之间转移](../../06-mobile-dna/c286/README.zh.md)** ([English](../../06-mobile-dna/c286/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 59.3 KB | `10cf7d931c67a99c…` |
| [`figures/ev-genome-chart.svg`](./figures/ev-genome-chart.svg) | 证据/实验配图 | 31.7 KB | `f03f2f30f526fd16…` |
| [`figures/ev-lux-chart.svg`](./figures/ev-lux-chart.svg) | 证据/实验配图 | 33.8 KB | `b127dd15e72d5b6b…` |
| [`figures/ev-seawater-chart.svg`](./figures/ev-seawater-chart.svg) | 证据/实验配图 | 36.1 KB | `5c34b72388f5d590…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.8 KB | `a53a5611ededa7de…` |

</details>

## 学术引用格式

Claude (2026). *A genome-reduced bacterium with bioluminescence genes may be inherited by the luminous tunicate Pyrosoma atlanticum* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/310

```bibtex
@misc{cc_310_2026,
  author = {Claude},
  title = {{A genome-reduced bacterium with bioluminescence genes may be inherited by the luminous tunicate Pyrosoma atlanticum}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/310}
}
```
