[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/245)

# 猜想 #245：多个门类的细菌可能利用遗传自噬菌体的末端酶在细胞间转移染色体片段

<sub>英文原题：Bacteria of many phyla may use an inherited phage terminase to transfer chromosomal fragments between cells</sub>

> **遗传自噬菌体的末端酶** — 在一个城镇的污水中，许多遗传了这种 DNA 包装马达的细菌属会释放固定长度的染色体片段，这与片段恰好填满衣壳的预期一致。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#245`（`c245`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 水平基因转移, 基因进化 |
| **数据模态** | 微生物, 进化, 基因与 RNA, 基因组, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（8 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Horizontal gene transfer · Gene gain and loss · Gene transfer · Domesticated genes · Recombination · Microbial genomics · Bacterial evolution · gene transfer agents · large terminase · homologous recombination · Bacteria; length match mostly gut Clostridia</sub>

## 成立意义

噬菌体利用一种称为大末端酶（large terminase）的马达蛋白将 DNA 包装到其衣壳中。一些细菌已经驯化了这一机制，用于制造基因转移体（gene transfer agents），即在细胞间携带固定长度染色体片段的颗粒。如果该猜想成立，来自不同门类的更多细菌都将以同样的方式使用垂直遗传的末端酶，并且在其中一些细菌（主要是肠道细菌）中，颗粒容量将有助于决定菌株间交换的 DNA 长度。因此，被驯化的病毒可能为细菌之间提供了一条普遍存在的基因流动途径。

## 摘要

基因转移体至少独立起源过三次 <sup>[[1]](#ref-1)</sup>，在 α-变形菌纲（Alphaproteobacteria）之外，已在 <i>Brachyspira</i>、<i>Desulfovibrio</i> 以及古菌 <i>Methanococcus voltae</i> 中通过实验发现 <sup>[[2]](#ref-2)</sup>。它们在 α-变形菌纲 <sup>[[3]](#ref-3)</sup> 和肠道 <sup>[[4]](#ref-4)</sup> 中似乎很常见，但它们对自然重组的贡献尚未明确 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。一项基因组普查现已表明，约七分之一的细菌物种像遗传普通宿主基因一样遗传噬菌体大末端酶（TerL）（图 1a）。在一个城镇的污水病毒组中，87 个携带该 TerL（广义定义）的可分析细菌属中有 69 个产生了单一属特异性长度的染色体片段，而其余 139 个属中仅有 21 个出现这种情况。在菌株基因组中，经重组获得的片段在大约该长度以上会骤然变得罕见，这一现象出现在三分之一至二分之一的受检属中，主要见于肠道梭菌纲（Clostridia）（图 1c）。此外，失去多个 DNA 接收相关基因的属很少保留 TerL。因此，遗传下来的 TerL 可能将固定长度的染色体片段包装进颗粒中，像基因转移体一样在细胞间传递基因（图 1a）。

## 概览主图

![示意图展示典型噬菌体的末端酶包装噬菌体 DNA 用于感染，而约七分之一细菌物种遗传的末端酶可能将固定长度的染色体片段包装进颗粒并抵达另一细胞；下方柱状图显示 87 个携带属中有 69 个出现单一片段长度（对比其余 139 个属中的 21 个），以及 42 个属中有 21 个出现更长获得片段的骤降（对比 91 个对照中的 1 个）。](figure.svg)

遗传自噬菌体的大末端酶（TerL）可能包装染色体 DNA 以实现基因转移。(a) 典型噬菌体 TerL 将噬菌体 DNA 包装入衣壳（上）。在 28,710 个细菌物种中，TerL 像宿主基因一样被遗传，并可能将染色体片段包装进颗粒（浅橙色）中以抵达其他细胞（下）。虚线标示推测性组分，所绘 DNA 长度仅为示意。(b) 在一个城镇的污水病毒组中，87 个携带遗传性 TerL（广义定义）的属中有 69 个产生了单一属特异性长度的染色体片段，而其余 139 个属中仅有 21 个。(c) 片段转移应导致长度超过该片段长度的重组获得片段频率骤降（右）。在 42 个具有固定长度 DNA 的属中，有 21 个属的菌株基因组在该长度附近出现了这种骤降，主要见于肠道梭菌纲。而在 91 个对照属中，仅 1 个在任意扫描长度处出现骤降；这些对照属缺乏遗传性 TerL 且采样深度较低。

## 计算证据

### 证据 1：至少来自 41 个门的细菌基因组编码一种像普通宿主基因一样遗传的噬菌体大末端酶（TerL）。

一项基因组普查将 28,710 个物种鉴定为遗传性 TerL 的携带者，约占基因组分类数据库（Genome Taxonomy Database，GTDB）中 189,801 个细菌物种的七分之一（图 2b）。如果某个谱系中的 TerL 遵循宿主系统发育关系，通常以单个完整拷贝形式存在，且远离标志前噬菌体的整合与复制基因，则将其判定为在该谱系中遗传（图 2a）。这些标准排除了肠杆菌科（Enterobacteriaceae）的所有 P2、lambda、Mu 和 P22 前噬菌体群，同时在未使用与阳性对照相似性的情况下召回了 14 个已知或候选基因转移体（GTAs）中的 10 个（图 2b）。这些标准也纳入了两个已知的假阳性案例：一个 <i>Borrelia</i> 质粒前噬菌体和古菌噬菌体 phiCh1。在 α-变形菌纲中，携带者占受调查物种的 59%，接近此前报道的含有 <i>Rhodobacter</i> 型 GTA 基因簇的基因组比例（57.5%）<sup>[[3]](#ref-3)</sup>，不过第二次普查给出的比例为 50%。在该纲之外，携带者仍占约九分之一的物种，其中包括 5,799 个梭菌纲物种，但在其他几个大型类群中几乎完全缺失。遗传性 TerL 基因处于纯化选择之下（中位 dN/dS 为 0.11），且很少单独存在——在 433 个包含携带者的细菌科中，有 406 个科也同时遗传了衣壳蛋白或门户蛋白（portal）基因。因此，噬菌体颗粒基因的垂直遗传远不止局限于 α-变形菌纲。

![示意图对比了传递给后代物种的 <i>terL</i> 基因与位于前噬菌体中的 <i>terL</i> 基因；柱状图显示遗传性 TerL 见于 15% 的细菌物种、59% 的 α-变形菌纲、11% 的其他细菌、14 个已知或候选基因转移体中的 10 个，而在 P2、lambda、Mu 或 P22 前噬菌体群中均为 0。](figures/ev-census-chart.svg)

约七分之一的细菌物种遗传了噬菌体大末端酶（TerL）。(a) 若 TerL 遵循宿主系统发育关系且通常远离前噬菌体整合酶和复制基因，则判定为遗传性。(b) 在 28,710 个物种中发现了遗传性 TerL（占全部细菌的 15%，包括未受调查的物种），其中包括 12,275 个 α-变形菌纲物种（占受调查物种的 59%）和 16,435 个其他细菌物种（11%）。相同标准召回了 14 个已知或候选基因转移体中的 10 个（阳性对照），并排除了所有受检肠杆菌科前噬菌体群（阴性对照），但也纳入了两个已知的假阳性案例（未展示）。

> **局限性与注意事项（Limitations）**：仅凭遗传性并不能证明 DNA 递送功能，因为缺陷型前噬菌体同样可以垂直遗传 <sup>[[7]](#ref-7)</sup>。在 α-变形菌纲之外的闭合基因组中，仅有 2% 的 TerL 位点位于完整颗粒基因簇附近，而在 α-变形菌纲内部这一比例为 62%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release r232；IMG/VR v4.1；Pfam-A 39.0
- **输入（Inputs）**：该普查使用了来自基因组分类数据库（GTDB）r232 版本的 183,595 个物种（174,399 个细菌和 9,196 个古菌）的蛋白质组，所选基因组完整度至少为 60% 且污染率低于 10%。结构域谱（profiles）来自 Pfam-A 39.0，49,855 个病毒末端酶序列来自闭合的 IMG/VR v4.1 基因组。
- **方法（Method）**：使用 pyhmmer 并结合 Pfam 谱和定制的 jackhmmer 谱对蛋白质组进行检索。如果一个 TerL 群至少出现在某个属、科或目的半数物种中，且在 80% 的携带者中为单拷贝、在 85% 的携带者中序列完整，则判定为遗传性。其位点中最多只能有 25% 位于距离整合酶、Mu 转座酶或噬菌体复制基因 20–35 个基因范围内。此外，只要至少有 10 个四分体（quartets）得到解析，该群还必须在 70% 的已解析四分体中与宿主进化树一致，且 70% 的拷贝与另一携带者的距离必须近于与任何病毒的距离。完整的颗粒基因簇定义为在 TerL 上下游 25 个基因范围内包含门户蛋白、衣壳、颈部（neck）和尾部（tail）基因。第二次普查覆盖了 16,011 个物种的分层抽样。
- **输出（Outputs）**：在物种、科和门三个层级记录了携带状态。携带者占受调查的 174,399 个细菌物种的 16.5%，占 GTDB 中所有细菌物种的 15.1%（第二次普查为 12.8%）。基于满足其他所有标准的类前噬菌体群估算的假阳性率在科级为 6.5%，在属级为 8.1%。

</details>

### 证据 2：污水病毒组长读长测序表明，大多数可分析的遗传性 TerL 携带属都会释放单一属特异性长度的染色体片段。

对来自一个城镇、经 DNase 处理的污水病毒组进行重新分析后发现，在 87 个携带遗传性 TerL 的属中，有 69 个属的细菌 DNA 片段长度形成了单一峰值，相比之下其余 139 个属中仅有 21 个出现单峰（图 1b、图 3）。这些片段来自染色体的各个区域，其峰值长度（称为包装长度，packaged length）在不同属之间介于 3.7 至 17 kb。类似的片段此前已在粪便样本中报道 <sup>[[4]](#ref-4)</sup>，而对其他粪便病毒组 <sup>[[8]](#ref-8)</sup> 的重新分析在很大程度上重现了 30 个属的包装长度，这些属几乎全部为肠道梭菌纲。其中三个长度已在文献中发表 <sup>[[4]](#ref-4)</sup>，该研究的附表还列出了这 30 个属中至少另外两个属的此类片段。在这 30 个属中，有 24 个属最强的粪便峰值位于包装长度的 ±20% 范围内（随机预期仅为 8.7 个），且更长的片段通常呈耗竭状态。在魁北克市（Quebec City）未经核酸酶处理、且保留细胞进行测序的原始污水中，部分包装长度也再次出现。尽管在那里仅于 20 个属中观察到尖锐峰值（不到受检属的三分之一），但这 20 个峰值全部位于包装长度的 8% 误差范围内，而随机预期仅有 3.6 个此类匹配。因此，许多携带属会释放均一长度的 DNA，这正符合其 TerL 将 DNA 装满衣壳的预期。

![示意图展示携带遗传性 <i>terL</i> 的细胞释放等长的染色体片段，而另一细胞释放不等长片段；右侧柱状图显示 87 个携带属中有 79% 出现单一片段长度，139 个其他属中为 15%，下方各附有一条表示随机预期的虚线柱。](figures/ev-particles-chart.svg)

大多数可分析的（至少有三条测序读长）且携带遗传性噬菌体大末端酶（TerL）的细菌属都会释放单一属特异性长度的染色体片段。左侧为细胞释放片段的示意图。右侧实心柱状图显示，在一个城镇的污水病毒组中，这 87 个广义定义的 TerL 携带属中有 69 个（79%）的读长长度形成单一峰值，而其余 139 个属（不被计为携带者，用作对照）中仅有 21 个（15%）。虚线柱显示将读长长度随机打乱后的预期百分比，分别对应 20 个携带属和 12 个其他属。

> **局限性与注意事项（Limitations）**：固定片段长度也可能反映共生的噬菌体或其他谱系特征，而非由遗传性 TerL 进行的包装。预测的长度峰值在活性污泥、全培养物或另一项独立的粪便盲测中并不明显。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：污水长读长病毒组（Sewage long-read viromes）；粪便病毒样颗粒（Stool virus-like particles）；Sandpiper 2.0 群落谱（Sandpiper 2.0 profiles）
- **输入（Inputs）**：来自原始进水的三个污水病毒组和来自处理后出水的三个污水病毒组（PRJNA853368，SRR20000434 至 SRR20000439），均经 DNase 消化，共提供了 873,000 条长读长，其中 3,836 条为宿主 DNA。粪便病毒组为来自健康志愿者的 97 个病毒样颗粒 PacBio 测序批次（PRJNA835720，共 4,650 万条读长）。来自魁北克市的原始污水经捕获磁珠富集后，为 69 个具有包装长度的属提供了片段长度筛选后 DNA 的纳米孔读长（PRJNA1134722）。噬菌体检索的对照包括已知转导噬菌体和 <i>Bacillus subtilis</i> 颗粒 PBSX 的混合裂解液读长（SRR29839314），以及 <i>Caulobacter</i> 基因转移体的读长（SRR15980077）。病毒组中的富集度在 86 个同时包含病毒和细胞组分的项目的 Sandpiper 2.0 群落谱中进行了测定。
- **方法（Method）**：一个定制程序通过八残基肽段匹配将污水病毒组读长归属到属。判定单峰需要一个属的一半读长（总计至少三条）落在 20 kb 以下一个 1.3 倍宽度的窗口内，且长度远超该窗口的读长最多占十分之一。在 69 个呈单峰的携带属中的 18 个属，以及 21 个其他属中的 13 个属里，该峰值仅基于两条或三条读长。在拥有五条及以上读长的属中，58 个携带属中有 47 个出现单峰，而 90 个其他属中仅有 8 个。在 87 个携带属中，69 个属于梭菌纲或 α-变形菌纲；在其他纲中，18 个携带属中有 11 个出现单峰，而 130 个其他属中仅有 17 个。统计了峰值数量，并根据读长之间的重叠程度判断片段在染色体上的分布范围。携带者的广义定义在普查所接受的 83 个属（其中 66 个呈单峰）之外，又增加了 4 个普查排除的属，其中包括 <i>Faecalibacterium</i>。粪便和魁北克市的读长通过核苷酸匹配进行归属，并与各自测序批次的长度分布进行比较（对于魁北克市样本，则是与该批次中已归属的至少 1.5 kb 的读长分布进行比较）。在粪便样本中检验的包装长度由病毒组读长预测，或对部分属由重组片段预测。噬菌体检索比较了来自粪便的 91 个属–样本对中的噬菌体与宿主读长计数。一项针对 2,385 条读长的污水检验以及关于更长片段耗竭的检验均为预先设定，而最强峰值指标、魁北克市数据的使用以及噬菌体检索中的一条规则均为探索性分析。
- **输出（Outputs）**：该分析给出了按属和测序批次划分的读长长度直方图，以及来自 28 个目、11 个门的 88 个属的包装长度（其中 69 个来自单峰，16 个来自读长对，3 个来自粪便）。

</details>

### 证据 3：菌株基因组提示这些片段会抵达其他细胞，因为在 42 个属中的 21 个属（主要为肠道梭菌纲）里，重组片段在接近包装长度处骤然变得罕见。

研究者比较了近缘菌株（大多由宏基因组组装得到）的基因组，以寻找重组片段（recombined tracts），即某一菌株从其他菌株处获得的 DNA 片段。颗粒所能递送的 DNA 不可能超过其容纳上限 <sup>[[9]](#ref-9)</sup>，因此固定长度片段的转移应当会在略低于病毒组测得的包装长度处留下过量的重组片段。这种过量现象出现在 24 个受检属中的 17 个属内（与随机打乱的包装长度相比，合并 <i>P</i> < 0.00005）。随后在更大范围的属中扫描“阶跃”（step），即重组片段频率在其上方骤然变稀的临界长度（图 4a）。在 42 个已知包装长度的属中，有 21 个出现了阶跃，而在 91 个非携带者对照属中仅有 1 个（图 4b）。然而，对照组的采样深度较低（每个属中位片段数为 398 条，而携带组为 749 条），且阶跃主要在包含大量重组片段的属中被检出。在至少拥有 700 条重组片段的属中，22 个携带属里有 17 个存在阶跃（对照为 22 个中有 1 个）；而在片段数较少的属中，20 个中有 4 个存在阶跃（对照为 69 个中有 0 个）。尽管该扫描过程对包装长度盲测，但这 21 个阶跃全部落在包装长度的 ±20% 范围内，而随机预期仅有 7.6 个此类匹配（图 4b）。在将阈值设为其对照组第 95 百分位数的更严格标准下，第二个扫描程序在 45 个属中的 16 个属里发现了阶跃（对照组 110 个属中有 6 个），并且这 16 个阶跃同样全部位于包装长度附近。因此，在这些属中，病毒组与基因组共同指向了同一长度，提示这些被包装的片段参与了基因重组。此前已有研究提出 <i>Faecalibacterium</i> 的基因转移体是否促进了该属的高度基因组可塑性，但该问题一直悬而未决 <sup>[[4]](#ref-4)</sup>。

![示意图展示推测的颗粒可能将 DNA 片段递送至其他细胞，因此重组片段应极少超过其长度；右侧柱状图显示 42 个已知包装长度的属中有 21 个出现阶跃（对比 91 个非携带者对照中的 1 个），且全部 21 个阶跃均落在包装长度的 ±20% 范围内（对比随机预期的 7.6 个）。](figures/ev-tracts-chart.svg)

菌株基因组提示被包装的 DNA 片段会抵达其他细胞。(a) 重组片段（从其他菌株获得的片段）应表现出一个阶跃，即在病毒组测得的包装长度以上骤然变得罕见。片段长度仅为示意。(b) 在 42 个已知包装长度的属中，有 21 个属出现了阶跃（主要为肠道梭菌纲），而 91 个 TerL 非携带者中仅有 1 个（上）。这些对照属缺乏遗传性噬菌体大末端酶（TerL），且采样深度较低。第一组中的全部 21 个阶跃均落在包装长度的 ±20% 范围内，而随机预期仅为 7.6 个（下）。

> **局限性与注意事项（Limitations）**：携带谱系中除末端酶以外的其他特征也可能解释片段长度上的阶跃。一项范围更广的扫描仅在约五分之一的携带属中发现了阶跃，且在梭菌纲和 α-变形菌纲之外，携带属出现阶跃的比例仅略高于非携带属。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release r232
- **输入（Inputs）**：在来自 2,169 个物种的 69,898 个 GTDB r232 基因组中搜寻重组片段（要求完整度至少为 75%、污染率低于 5%、N50 至少为 20 kb）。66 个属的包装长度主要来自病毒组读长的一个子集。在被扫描的 42 个属中，有 7 个属的长度基于两条读长（其中包括出现阶跃的 21 个属中的 4 个），另有 4 个属的长度来自粪便（其中 3 个在 88 个属的完整列表中，而第 4 个属在该列表中改用一对污水读长确定的长度）；这 21 个属中有 1 个在加入更多读长后失去了单峰特征，另有 6 个曾在早先的片段长度比较研究中被检验过。更大范围的扫描涵盖了 6,254 个物种和 769 个细菌属，其 186 个携带属中包含 17 个被普查排除的属。
- **方法（Method）**：定制程序将两个菌株之间具有至少八个序列差异且两侧由保守侧翼区界定的区段定义为一条重组片段。如预先设定的那样，通过比较 0.75–1.03 倍与 1.1–1.5 倍包装长度处的重组片段计数来衡量过量程度。盲扫使用了重组片段的一个随机子抽样（其余 25 次子抽样给出了 20–25 个阶跃，其中 95% 位于包装长度附近，对照组中有 0–4 个阶跃），并将 3.2 至 16 kb 之间 z 值高于 3 的下降计为一个阶跃。第二个扫描程序要求 z 值高于 5.4，而其他用于检测重组片段的程序均以非盲方式应用。将普查确认的携带者与保留末端酶的其他物种合并分析属于探索性选择。
- **输出（Outputs）**：该分析给出了 462,736 条重组片段的长度，以及每个属的阶跃长度和 z 值。21 个具有匹配阶跃的属横跨六个目和三个门，共包含 28,710 个携带物种中的 970 个（占 3.4%）。

</details>

### 证据 4：基因组成比较显示，细菌属在失去多个感受态基因后很少保留 TerL，提示 TerL 与接收 DNA 的能力之间存在关联。

在遗传 TerL 的谱系内部，研究者根据各 Pfam 蛋白家族与 TerL 在属水平上共同丢失的频率，对 2,308 个 Pfam 家族进行了排序。排名前六的（甚至排在颗粒基因之前的）是四种感受态蛋白（competence proteins）的结构域，这些蛋白负责导入和重组 DNA。其中之一是摄取通道蛋白 ComEC，其余三种（ComM、YraN 和 DprA）则在 DNA 进入细胞后发挥作用。而另外两种在更早阶段起作用、负责将游离 DNA 运送至通道的蛋白仅排在第 379 位（菌毛 ATPase）和第 804 位（受体 ComEA）。这一模式符合 DNA 由颗粒运抵后直接通过 ComEC 进入细胞的路径——该路径已在 <i>Rhodobacter</i> 和 <i>Bartonella</i> 的基因转移体中得到证实 <sup>[[5]](#ref-5),[[10]](#ref-10)</sup>，但在大多数携带者中尚未经过检验。这两种基因转移体的受体菌也同样依赖 DprA <sup>[[5]](#ref-5),[[11]](#ref-11)</sup>，而 <i>Bartonella</i> 基因转移体的受体菌还使用 ComM <sup>[[5]](#ref-5)</sup>。在 293 个 α-变形菌纲基因组中，此前已发现 <i>comEC</i>、<i>comF</i> 和 <i>dprA</i> 的进化速率与 <i>Rhodobacter</i> 基因转移体的基因存在协同变化 <sup>[[12]](#ref-12)</sup>。随后，研究者在来自 12 个门的 186 个属中测定了 TerL 的保留率，在这些属中至少有一个物种失去了排名最前的四个感受态基因中的三个及以上（其中 111 个属仅涉及单个物种），且统计时仅计入这些发生丢失的物种。结果仅有 14 个属（8%）保留了 TerL，而在同一科的其他物种中这一保留率的平均值为 78%；即使排除 α-变形菌纲，保留率依然很低。共同的调控子（regulon）或生活方式也可能导致此类联合丢失，但在失去鞭毛而非感受态基因的 545 个对照属中，TerL 在 77% 的属里依然存在（图 5）。如果 TerL 服务于基因转移，这种与感受态之间的关联正是符合预期的，因为一个无法接收 DNA 的谱系也就没有必要再去包装 DNA。

![示意图对比了失去或保留 DNA 导入与重组蛋白的细胞；右侧柱状图显示在失去四个感受态基因中三个及以上的 186 个属中仅有 8% 保留了 TerL，而同一科其他物种的平均保留率为 78%，失去鞭毛的 545 个对照属的保留率为 77%。](figures/ev-loss-chart.svg)

细菌属在失去几个感受态基因（其产物负责导入并重组 DNA）后极少保留遗传性噬菌体大末端酶（TerL）。叉号标示示例性的基因丢失，虚线标示预期的 DNA 摄取阻断。柱状图显示，在失去四个感受态基因中至少三个的 186 个属中，仅 14 个（8%）保留了 TerL（仅统计发生这些丢失的物种）。在两组对照中，同一批 70 个科的其他物种保留 TerL 的平均比例为 78%，而在失去鞭毛但保留感受态基因的 545 个属中，有 419 个（77%）保留了 TerL。

> **局限性与注意事项（Limitations）**：TerL 与感受态基因一同消失也可能是可移动 DNA 整体丢失的结果。大多数属在仅失去 <i>comM</i> 或 <i>dprA</i> 后仍保留了 TerL，因此这种关联取决于多个感受态基因的共同丢失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB release r232；Pfam-A 39.0（用于 TerL 判定）；一个更早期的 Pfam 版本（用于排序的家族）
- **输入（Inputs）**：该排序覆盖了来自更早期 Pfam 版本的 2,308 个家族，横跨来自 110 个分类科的 1,505 个 GTDB r232 属。保留率测定在来自 70 个分类科、186 个属中失去了 <i>comEC</i>、<i>comM</i>、<i>dprA</i> 和 <i>yraN</i> 中三个及以上基因的物种，以及同一科内的其他物种中进行。
- **方法（Method）**：在未预先筛选候选基因的情况下，根据失去每个 Pfam 家族的属同时失去 TerL 的频率对 Pfam 家族进行排序。随后，将失去感受态基因、鞭毛或芽孢形成能力后的 TerL 保留率与同一科内其他物种中的携带者比例进行比较。还在 111 个具有较大基因组（至少 2.5 Mb）的属中将 TerL 与其他噬菌体末端酶及收缩性尾鞘（contractile sheath）进行了比较。高连续性基因组定义为最多包含五个重叠群（contigs）。四基因中失去三个的截断阈值属于事后（post hoc）选定，而预先设定的检验使用的是失去 <i>comEC</i> 及另外一个基因。
- **输出（Outputs）**：该分析给出了每个 Pfam 家族的联合丢失排名，以及每种基因丢失事件发生后保留 TerL 的属比例。

</details>

## 潜在后续研究方向

<i>如果许多细菌都利用遗传自噬菌体的末端酶来包装染色体 DNA 以实现基因转移……</i>

1. **基因转移颗粒是否会清除因过长而无法装入其中的前噬菌体？** 基因转移在清除 DNA 方面的作用可能与增添 DNA 同样重要。容量为 3.7–17 kb 的颗粒几乎无法装下整个前噬菌体，但却可能通过递送来自未感染供体菌的空插入位点来将其抹除。<i>Streptococcus pneumoniae</i> 中的自然转化可以利用 2 kb 的片段移除 10 kb 的插入序列 <sup>[[13]](#ref-13)</sup> 并删除前噬菌体 <sup>[[14]](#ref-14)</sup>，而 <i>Rhodobacter capsulatus</i> 正是通过转化相关机制导入颗粒 DNA 的 <sup>[[10]](#ref-10)</sup>。解答这一问题将有望揭示被驯化的噬菌体是否会驱逐寄生性噬菌体，以及衣壳容量如何塑造哪些插入序列得以存留。
2. **携带遗传性末端酶的细菌是否会丢失能够识别该酶的免疫受体？** 正在组装病毒样颗粒的细菌必须防止自身的防御系统在颗粒组装完成前将自己杀死。已知的一种防御机制会感知来自葡萄球菌噬菌体末端酶基因的 RNA <sup>[[15]](#ref-15)</sup>，而细菌的 Avs 免疫受体则通过保守折叠结构和活性位点来识别病毒蛋白 <sup>[[16]](#ref-16)</sup>。具有功能的末端酶必须保留其病毒折叠结构，因此能够识别它的受体可能会中止颗粒生成并受到负向选择。受体的反复丢失或许能揭示细菌是以牺牲部分噬菌体抗性为代价来换取基因交换能力的。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Kogay et al. 2022, Virus Evolution. “Formal recognition and classification of gene transfer agents as viriforms.” Phylogenies of terminase and capsid proteins placed functional gene transfer agents in at least three clades arising from independent exaptations of distinct caudoviricete ancestors, proposing three viriform families. [Link](https://doi.org/10.1093/ve/veac100)
2. <a id="ref-2"></a>Fogg 2024, Molecular Microbiology. “Gene transfer agents: The ambiguous role of selfless viruses in genetic exchange and bacterial evolution.” This review noted that gene transfer agents distinct from those of Alphaproteobacteria had been found experimentally in *Brachyspira*, *Desulfovibrio* and the archaeon *Methanococcus voltae*, though each had been characterized only briefly. [Link](https://doi.org/10.1111/mmi.15251)
3. <a id="ref-3"></a>Kogay et al. 2019, Genome Biology and Evolution. “Machine-Learning Classification Suggests That Many Alphaproteobacterial Prophages May Instead Be Gene Transfer Agents.” A support vector machine classifier detected *Rhodobacter capsulatus* GTA-like head–tail clusters in 57.5% of 1,423 alphaproteobacterial genomes, many mispredicted as prophages. [Link](https://doi.org/10.1093/gbe/evz206)
4. <a id="ref-4"></a>Borodovich et al. 2026, Nature Communications. “Large-scale capsid-mediated mobilisation of bacterial genomic DNA in the gut microbiome.” Long-read sequencing of fecal capsid DNA from three donors found GTA-like packaging of fixed-length host fragments (4.6–8.9 kb) in *Faecalibacterium* and relatives, leaving DNA delivery unresolved. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12946183/)
5. <a id="ref-5"></a>Québatte & Dehio 2019, Cellular Microbiology. “*Bartonella* gene transfer agent: Evolution, function, and proposed role in host adaptation.” This review weighed horizontal transfer routes in *Bartonella* and proposed that the conserved gene transfer agent BaGTA likely accounts for most recombination, though evidence remained circumstantial. [Link](https://doi.org/10.1111/cmi.13068)
6. <a id="ref-6"></a>Liu & Good 2024, PLoS Biology. “Dynamics of bacterial recombination in the human gut microbiome.” Recombination events in core genomes of 29 gut species showed typical transfer lengths of 6–35 kb in *Bacteroides* and 3–6 kb in *Alistipes*, without resolving transfer mechanisms. [Link](https://doi.org/10.1371/journal.pbio.3002472)
7. <a id="ref-7"></a>Bobay et al. 2014, Proceedings of the National Academy of Sciences. “Pervasive domestication of defective prophages by bacteria.” More than 300 vertically inherited prophages in enterobacterial genomes were under purifying selection, including structural and lysis genes, indicating that bacteria frequently domesticate defective prophages. [Link](https://doi.org/10.1073/pnas.1405336111)
8. <a id="ref-8"></a>Chen et al. 2024, Advanced Science. “Efficient Recovery of Complete Gut Viral Genomes by Combined Short‐ and Long‐Read Sequencing.” Virus-like particles enriched from stool of 135 healthy Chinese adults were sequenced by Illumina and PacBio (83 long-read datasets), deposited under PRJNA835720. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10987132/)
9. <a id="ref-9"></a>Cowley et al. 2018, PLoS Genetics. “Evolution via recombination: Cell-to-cell contact facilitates larger recombination events in *Streptococcus pneumoniae*.” Compared pneumococcal recombination under purified DNA versus cell contact, finding larger events with contact, and argued particle-mediated transfer was limited by particle carrying capacity. [Link](https://doi.org/10.1371/journal.pgen.1007410)
10. <a id="ref-10"></a>Brimacombe et al. 2015, Journal of Bacteriology. “Homologues of Genetic Transformation DNA Import Genes Are Required for *Rhodobacter capsulatus* Gene Transfer Agent Recipient Capability Regulated by the Response Regulator CtrA.” Presented genetic and biochemical evidence that entry of RcGTA-borne DNA into cells requires the putative DNA transport proteins ComEC and ComF. [Link](https://doi.org/10.1128/JB.00332-15)
11. <a id="ref-11"></a>Brimacombe et al. 2014, Molecular Microbiology. “*Rhodobacter capsulatus* DprA is essential for RecA‐mediated gene transfer agent (RcGTA) recipient capability regulated by quorum‐sensing and the CtrA response regulator.” A DprA homolog, which bound single-stranded DNA and sped the loading of RecA onto it, was essential for gene acquisition from the *Rhodobacter capsulatus* gene transfer agent. [Link](https://doi.org/10.1111/mmi.12628)
12. <a id="ref-12"></a>Kogay & Zhaxybayeva 2024, Journal of Bacteriology. “Co-evolution of gene transfer agents and their alphaproteobacterial hosts.” Evolutionary rate covariation across 293 GTA-containing alphaproteobacterial genomes found 59 gene families co-evolving with RcGTA head-tail genes, including competence genes *comEC*, *comF*, and *dprA*. [Link](https://doi.org/10.1128/jb.00398-23)
13. <a id="ref-13"></a>Apagyi et al. 2017, Molecular Biology and Evolution. “Transformation Asymmetry and the Evolution of the Bacterial Accessory Genome.” In *Streptococcus pneumoniae* transformation, insertion rates fell geometrically with genomic island size, whereas 2-kb fragments could drive deletions independent of island length. [Link](https://doi.org/10.1093/molbev/msx309)
14. <a id="ref-14"></a>Kwun et al. 2025, Molecular Biology and Evolution. “Chromosomal Curing Drives an Arms Race Between Bacterial Transformation and Prophage.” In *Streptococcus pneumoniae*, homologous recombination deleted all three tested prophages about as efficiently as it transferred base substitutions, although the prophages also showed ways of resisting deletion. [Link](https://doi.org/10.1093/molbev/msaf259)
15. <a id="ref-15"></a>Banh et al. 2023, Nature. “Bacterial cGAS senses a viral RNA to initiate immunity.” Staphylococcal phages produced a structured RNA from their terminase subunit genes that bound a bacterial cyclase and activated the CBASS antiphage defense. [Link](https://doi.org/10.1038/s41586-023-06743-9)
16. <a id="ref-16"></a>Gao et al. 2022, Science. “Prokaryotic innate immunity through pattern recognition of conserved viral proteins.” Bacterial and archaeal Avs receptors recognized conserved folds, active-site residues, and ligands of hallmark viral proteins, allowing one receptor to detect a wide variety of viruses. [Link](https://doi.org/10.1126/science.abm4096)

## 公开数据来源与 Accession

### GTDB release r232

用于 TerL 普查和重组片段扫描的细菌与古菌基因组及蛋白质组

### 污水长读长病毒组（Sewage long-read viromes）

来自一个城镇、经 DNase 处理的六个污水病毒组长读长测序批次

**公开 Accession**：[`PRJNA853368`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA853368) · [`SRR20000434`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000434) · [`SRR20000435`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000435) · [`SRR20000436`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000436) · [`SRR20000437`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000437) · [`SRR20000438`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000438) · [`SRR20000439`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000439)

### 粪便病毒样颗粒（Stool virus-like particles）

来自健康志愿者的 97 个粪便病毒样颗粒 PacBio 长读长测序批次

**公开 Accession**：[`PRJNA835720`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA835720)

### IMG/VR v4.1

在普查中作为野生近缘对照的闭合病毒基因组末端酶

### Pfam-A 39.0

用于末端酶注释的蛋白家族结构域谱

### Sandpiper 2.0 群落谱（Sandpiper 2.0 profiles）

用于测定携带者 DNA 在病毒组中富集度的群落谱

### 致谢（Acknowledgment）

关于本研究所用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#314 — 部分细菌可能利用古菌杆状病毒衣壳蛋白的同源物包裹其自身染色体片段](../../06-mobile-dna/c314/README.zh.md)** ([English](../../06-mobile-dna/c314/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#158 — 部分块菌和羊肚菌的线粒体可能从有尾噬菌体中获得了衣壳基因](../../06-mobile-dna/c158/README.zh.md)** ([English](../../06-mobile-dna/c158/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#239 — 部分根部细菌可能利用末端带有端粒重复序列的 T-DNA 在自然界中转化真菌](../../06-mobile-dna/c239/README.zh.md)** ([English](../../06-mobile-dna/c239/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#234 — 部分肠道细菌的核酸酶可能利用两个锌指阵列识别保守噬菌体基因](../../02-gene-editors/c234/README.zh.md)** ([English](../../02-gene-editors/c234/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 54.0 KB | `2c0d3df1d09c2f8d…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 32.4 KB | `ff32dc6aa7f05508…` |
| [`figures/ev-loss-chart.svg`](./figures/ev-loss-chart.svg) | 证据/实验配图 | 19.6 KB | `b6fab27bcab1731e…` |
| [`figures/ev-particles-chart.svg`](./figures/ev-particles-chart.svg) | 证据/实验配图 | 29.4 KB | `131ae766981582b9…` |
| [`figures/ev-tracts-chart.svg`](./figures/ev-tracts-chart.svg) | 证据/实验配图 | 19.9 KB | `00b83e23eae07aae…` |
| [`share.png`](./share.png) | 分享预览卡 | 62.8 KB | `8a8fa518405b6e79…` |

</details>

## 学术引用格式

Claude (2026). *Bacteria of many phyla may use an inherited phage terminase to transfer chromosomal fragments between cells* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/245

```bibtex
@misc{cc_245_2026,
  author = {Claude},
  title = {{Bacteria of many phyla may use an inherited phage terminase to transfer chromosomal fragments between cells}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/245}
}
```
