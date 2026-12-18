[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/150)

# 猜想 #150：I 型内含子样元件或可将自身剪接到真菌和原生生物 RNA 上，并借助逆转座子扩散

<sub>英文原题：Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons</sub>

> **核糖体 DNA 之外的 I 型内含子样元件** — 来自一项真菌研究的 RNA-seq 读段显示，这类元件在 1,388 个位点处与其他 RNA 相连，且偏好发生在两者能够碱基配对的位点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#150`（`c150`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae), 真菌 (Fungi), 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 加工, 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（164 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Splicing and RNA processing · Mobile genetic elements · Ribozymes · Trans-splicing · Retroelements · Introns and inteins · Protists · RNA biology · Group I-like ribozymes · Reverse splicing · Retrotransposons · Fungi, water molds, diatoms, ciliates, and a glass sponge</sub>

## 成立意义

I 型内含子是一类能够将自身从转录本中剪接出去的催化性 RNA。在核基因组中，已知它们几乎仅存在于核糖体 DNA 中，但部分真菌和原生生物在其他基因组区域也携带类似元件。如果该猜想成立，这些元件就不会自我剪出，而是会将自身剪接到其他 RNA 上，并通过碱基配对来选择靶标。如果靶标恰好是逆转座子 RNA，该元件就会随之被拷贝到新的基因组位点。由此，一种非编码 RNA 便能使自身具备可移动性。

## 摘要

已有研究提出，I 型内含子通过两步实现扩散：先反向剪接进入另一条 RNA，随后被拷贝到 DNA 中 <sup>[[1]](#ref-1)</sup>。第一步会在内含子的 3′ 端与匹配其向导序列的位点之间形成连接处 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>（图 1a）。如今，来自真菌、原生生物以及一种玻璃海绵的公开 RNA-seq 读段揭示，非编码的 I 型内含子样元件与其他细胞 RNA（宿主 RNA）之间存在类似的连接处。在真菌 <i>Samsoniella hepiali</i> 一项研究的读段中，此类连接出现在宿主 RNA 的 1,388 个位点上。在这些位点中，有 39% 能够与该元件的向导序列完全配对，而基于碱基组成预期的比例仅为 4.4%（图 1b）。真菌基因组组装结果与后续拷贝至 DNA 的过程相符，因为核糖体 DNA 之外的此类元件常常紧邻 LINE 逆转座子，并带有逆转座的印记。已发表的稻瘟病菌 MINE 嵌合体 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup> 将一段截短的 LINE 与一段似乎包含该元件核心的非编码 RNA 连接在一起。因此，这些真菌和原生生物元件可能会将自身剪接到与向导序列匹配的宿主 RNA 上，并利用逆转座子 RNA 在基因组中扩散（图 1a）。

## 概览主图

![典型 I 型内含子从核糖体 RNA 中剪出，而内含子样元件则可能以其向导序列与另一条 RNA 配对并剪接其上，在逆转座子 RNA 上则可被拷贝至新的基因组位点；柱状图显示在一种真菌、一种原生生物和一种玻璃海绵中向导匹配率远高于随机预期，且靶位点重复出现在 505 个真菌拷贝处，对照组仅为 77 个。](figure.svg)

I 型内含子样元件可能剪接到其他细胞（宿主）RNA 上，并通过逆转座子扩散。(a) 典型内含子从核糖体 RNA 中剪出，而该元件则会将其 3′ 末端鸟苷连接到与其向导序列（此处来自 <i>Samsoniella</i>）碱基配对的位点上。与逆转座子 RNA 形成的连接处虽然数量较少，但可能被拷贝至 DNA 中。图中所示基因组位点均位于 rDNA 之外。发夹结构代表折叠的 RNA，虚线表示推测的步骤。(b) 如果 RNA-seq 连接位点（n）上游的三个宿主核苷酸能够与向导序列配对，则判定为匹配向导。在 <i>Samsoniella hepiali</i> 的一项研究中匹配率达到 39%，而基于碱基组成的预期值为 4.4%。在 <i>Paramecium calkinsi</i> 中达到 31%，在一种玻璃海绵中达到 64%，各自对应的背景预期值均为 2%。(c) 该元件的真菌拷贝常紧邻 LINE 逆转座子的 3′ 端。靶位点重复（标记逆转座事件的重复序列）侧翼位于 1,133 个拷贝中的 505 个，而在交换序列的阴性对照中仅为 77 个。

## 计算证据

### 证据 1：来自真菌 <i>Samsoniella hepiali</i> 一项研究的 RNA-seq 读段显示，I 型内含子样元件与宿主 RNA 相连，且偏好位于向导序列匹配的位点。

在八个 poly(A) RNA-seq 文库中，有读段从该元件的 3′ 末端鸟苷跨越至宿主 RNA 的 1,388 个位点。这些连接处非常精确：在其中四个文库的子集中，615 个连接处恰好落在该鸟苷处，而其前方 41 个位置上总共仅有 3 个（图 2a）。这些连接处还具有可重复性，有 186 个位点出现在不止一个文库中，而随机预期仅为 8 个。如果这些连接来自插入基因组中的元件拷贝，那么完整的宿主 RNA 应该非常稀少。然而，在一个文库中检查的 230 个位点上，完整宿主读段的数量远超连接片段（390 万条对比 286 条），因此这些位点并非固定插入。未纳入该检验的 22 个至少含有 10 条连接片段的位点，在单独计数中也通过了该检验（每个位点的完整读段数量均至少高出十倍）。如果这些连接是通过反向剪接产生的，该元件的向导序列应当能够与每个位点紧邻上游的三个宿主核苷酸配对。由于这些核苷酸会在连接后的 RNA 中丢失，因此通过基因组序列来确定它们。在全部位点中，有 39% 能够与向导序列完全配对，远高于基于碱基组成预期的 4.4%（图 2b）。一种还允许 A 与 C 配对的宽松基序出现在 74% 的位点上（预期为 12.2%），而其他谱系向导序列的基序仅出现在 0–8% 的位点上。综上，这些结果支持该真菌中存在向导序列定向的宿主 RNA 切割或连接。

![在展示元件连接至宿主 RNA 及其向导序列正对上游三个宿主核苷酸的示意图下方，柱状图显示末端 G 处有 615 个连接处，而前方 41 个位置仅有 3 个；在 1,388 个位点中，完全和宽松向导匹配分别占 39% 和 74%，而预期值分别为 4.4% 和 12.2%。](figures/ev-samsoniella-chart.svg)

来自真菌 <i>Samsoniella hepiali</i> 一项研究的 RNA-seq 读段显示，I 型内含子样元件连接至宿主 RNA，且偏好位于匹配其向导序列（5′-AUU）的位点。(a) 在四个文库中，有 615 个元件–宿主连接处落在该元件的 3′ 末端鸟苷上，而前方 41 个位置上仅有 3 个。(b) 在八个文库的 1,388 个连接位点中，39% 完全匹配（即所有三个上游宿主核苷酸均可与向导序列配对，允许 G·U 配对），而基于局部碱基组成的预期值为 4.4%。还允许 A 对 C 配对的宽松匹配出现在 74% 的位点上，预期值为 12.2%。

> **局限性与注意事项（Limitations）**：这些连接处也可能是在 cDNA 合成过程中形成的，因为在向导定向切割位点发生的模板转换会模拟剪接现象。另外三项 <i>Samsoniella</i> 研究给出的连接位点数远少于本研究，太少而无法单独检验。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；GenBank 基因组组装
- **输入（Inputs）**：八个 <i>S. hepiali</i> poly(A) RNA-seq 文库（SRP514822，SRR29464650 至 SRR29464657）和组装序列 GCA_001455915.2，另有第九个文库（SRR29464658）仅用于定义宽松基序。来自另外三项 <i>Samsoniella</i> 研究的文库（SRR900012、SRR16067171、SRR5922860 至 SRR5922862）以及这些研究中的全部 13 组 RNA 测序数据（SRP023106、SRP338636、SRP115168）。来自另外两种真菌 <i>Harringtonia lauricola</i>（GCA_050613675.1、SRR36045368、SRR36045369）和 <i>Cercospora sojina</i>（GCA_002534735.1、SRR32993892 至 SRR32993895），以及来自 <i>Chlorociboria aeruginosa</i>（GCA_040112785.1）和 <i>Chlorociboria aeruginascens</i>（GCA_040112845.1、SRP490957）的数据。
- **方法（Method）**：使用自定义程序通过精确、唯一的 20 个核苷酸匹配来定位末端鸟苷之后的序列。排除了 PCR 重复和基因组拷贝，同时也排除了至少含有 10 条片段的 22 个位点。根据每个连接处 100 个核苷酸范围内的碱基组成计算预期的向导配对率。为了估计随机重复出现的概率，在每个位点 500 个核苷酸范围内的宽松基序位置之间将连接处随机重新分配 200 次。一项转换检验测量了 44 个对照嵌合体中宽松基序的富集度，另一项则统计了最常用的 98 个位点连接到 poly(A) 或除该元件以外其他 RNA 的频率。基序、位置、重复性和转换检验均系预先设定，对另外两种真菌的检验亦然。
- **输出（Outputs）**：每个位点在各文库中的连接片段数、重复出现情况、完整宿主读段数以及不含该元件的连接数。跨所有位点汇总时，各基序相对于对照的频率，以及落在该元件每个位置上的连接数量。

</details>

### 证据 2：来自其他真菌、原生生物和一种玻璃海绵的 RNA-seq 读段也揭示了与宿主 RNA 的类似连接处，且常位于匹配各自元件向导序列的位点。

不同谱系的向导序列有所差异，因此每个物种中的连接位点均与该物种自身的向导序列进行比较。在一种玻璃海绵（100 个位点中的 64 个）和纤毛虫 <i>Paramecium calkinsi</i>（2,271 个位点中的 31%；图 1b）中，匹配位点的比例均远高于 2% 的背景值。在硅藻 <i>Skeletonema</i> 的一项研究中，35 条相连 RNA 中有 33 条匹配了三种表达向导序列之一。相比之下，这些向导序列仅匹配了 19% 的对照嵌合体（不含该元件的嵌合读段）。在水霉 <i>Pythium</i> 以及稻瘟病菌的一个文库（546 个位点中的 457 个）中，向导匹配位点也占主导地位。被该真菌感染的植物提供了检验这些连接是否为细胞裂解后形成的人工产物的途径。由于细胞裂解会混合真菌和植物 RNA，此类人工产物应同时涉及两者。然而，在六项受感染植物的研究中，相连的 mRNA 几乎完全来自真菌。另一组受感染的谷物叶片样本同样在真菌 RNA 中产生了 351 个位点，而在植物 RNA 中仅有 3 个，按混合预期本应超过 400 个。这种向真菌 RNA 的偏向性不支持在这些叶片中存在裂解后连接。

> **局限性与注意事项（Limitations）**：这些连接处可能形成于垂死或已裂解的细胞中，而非健康细胞中。硅藻 <i>Thalassiosira</i> 的一个品系显示，其与细胞器或细菌 RNA 的连接处比例处于裂解后混合的预期水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RNA-seq 读段；Sequence Read Archive
- **输入（Inputs）**：稻瘟病菌的 RNA-seq（包括 SRR31936113；DNA 为 SRR32815023、SRR33381584、SRR25731893、ERR9861055、ERR9861057）以及受感染水稻（ERR2593119、ERR2593125、ERR2593129、SRR31204179 至 SRR31204181、SRR36824220、SRR14870472）、大麦（ERR9860270）和小麦（SRR36594193）叶片的数据，其中一项田间研究提供了 351 个真菌位点中的 308 个。另外六项（20 组测序数据）针对受感染小麦（ERP015130、SRP122556）、水稻（ERP129120、SRP171101、SRP618989）和 <i>Brachypodium</i>（SRP305408）的研究。真菌 <i>Fulvia</i>（侵染番茄；SRR29424128、SRR29424129、SRR29437237 至 SRR29437241、SRR29437243、SRR29437244、SRR29437251）和 <i>Sclerotinia</i>（SRR40417023、SRR40417024）的 RNA-seq。来自 <i>Skeletonema</i> 培养物（PRJDB7428、PRJNA555443、PRJNA563119、PRJNA675179、PRJNA1295398、SRR1300462、DRR539431）、海水群落（PRJNA966115）、一个 <i>Thalassiosira</i> 克隆（PRJNA1240261，21 组测序数据）以及另外两个品系（PRJEB106470、PRJEB72406）的 RNA。<i>Pythium</i>（SRR37082795）、玻璃海绵 <i>Aphrocallistes beatrix</i>（PRJEB64255、PRJNA1011355）以及纤毛虫（包括 <i>P. calkinsi</i> (PRJNA1224858) 和 <i>T. utriculariae</i> (PRJNA1120015、PRJNA1236653)）的 RNA-seq。
- **方法（Method）**：自定义程序识别在元件末端鸟苷处发生断裂的读段。来自 <i>Skeletonema</i> 培养物和 <i>Thalassiosira</i> 克隆的连接处，除非在同一研究、克隆或物种的 DNA 中也被检测到，否则均计为新产生。向导匹配在每个位点上游丢失的三个核苷酸上评分，并以对照嵌合体或随机打乱的向导序列作为基线。在混合样本中，将相连 RNA 归属到相应物种，并将计数与混合预期值进行比较。
- **输出（Outputs）**：每个物种的连接位点数、向导匹配数以及相连 RNA 的来源。

</details>

### 证据 3：基因组组装结果将该 I 型内含子样元件置于核糖体 DNA 之外，且许多真菌拷贝带有逆转座的印记。

在调查的约 11,000 个真菌基因组中，约有 1,170 个在核糖体 DNA 之外携带该元件（总计约 6,900 个拷贝）。此类元件也存在于水霉、硅藻、<i>Dictyostelium</i>、纤毛虫和一种玻璃海绵中。如果一个元件将自身剪接到逆转座子 RNA 上并随后被拷贝至 DNA，它会构成新插入序列的 5′ 端，其后紧接该逆转座子的 3′ 端。与这一路径一致，真菌拷贝常常紧邻 LINE 逆转座子的 3′ 端（图 1c）。许多拷贝（受检的 1,133 个中有 505 个，而阴性对照中为 77 个）侧翼还存在靶位点重复，这是逆转座的标志（图 3a）。如果这些拷贝是通过剪接产生的，它们的连接位点就应该匹配向导序列。在 138 个真菌谱系中有 50 个发现了此类匹配，而当向导序列被打乱时仅为 10 个谱系（<i>P</i> < 0.001；图 3b）。普通内含子也会匹配其位点，且某些拷贝确实是完整内含子。然而，内含子会将上游宿主序列保留为外显子，而剪接到另一条 RNA 上则会丢弃该序列。位于插入序列 5′ 端的真菌拷贝保留这段序列的频率与具有相同靶基序的对照拷贝一样低（1,527 个拷贝中占 7.3%，对照组为 6.8%），因此并非普通内含子。

![在展示核糖体 DNA 之外的插入及向导配对的示意图下方，柱状图显示 1,133 个真菌拷贝中有 505 个存在靶位点重复（交换序列对照为 77 个），且 138 个谱系中有 50 个存在向导匹配（打乱向导对照为 10 个）。](figures/ev-genomes-chart.svg)

该 I 型内含子样元件的许多真菌拷贝带有逆转座印记。(a) 位于核糖体 DNA 之外的拷贝常紧邻 LINE 逆转座子的 3′ 端。靶位点重复侧翼位于受检 1,133 个拷贝中的 505 个，而在交换序列的阴性对照中仅为 77 个。(b) 该元件的向导碱基可与紧邻连接位点（即元件与宿主相连处）上游的宿主序列配对。138 个谱系（共享同一属名和向导序列的拷贝）中有 50 个谱系的连接位点匹配向导序列，而打乱向导序列时仅为 10 个。这一比例（36%）低于预期的一半。

> **局限性与注意事项（Limitations）**：这些拷贝也可能无需剪接就实现扩散，因为模板转换同样可以提供其 LINE 逆转座子末端。连接位点在 36% 的真菌谱系中匹配该元件的向导序列，低于预期的 50% 或更高。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：真菌基因组组装；GenBank 基因组组装
- **输入（Inputs）**：约 11,000 个真菌基因组用于普查，77 个真菌组装用于靶位点重复分析，以及 135 个公开登录号（134 个不同真菌组装，每个至少含七个拷贝）用于内含子和谱系检验。其余数据包括 19 个 <i>Skeletonema</i> 组装、<i>Thalassiosira rotula</i>（GCA_047495695）、玻璃海绵 <i>Aphrocallistes beatrix</i>（GCA_963281255）以及 <i>Tetrahymena utriculariae</i> 的 DNA 读段。
- **方法（Method）**：通过保守核苷酸及人工目视判定的折叠结构搜寻元件。同时使用 cmsearch（Rfam 模型）和 DIAMOND blastx（E ≤ 0.001）检索基因组。靶位点重复要求至少跨越 12 个核苷酸，并与交换序列的阴性对照进行比较。共享同一属名和向导序列的拷贝构成一个谱系，跨三个核苷酸的配对（允许 G·U 配对）针对 10,000 次向导序列打乱进行检验。第二项匹配检验要求每个谱系至少具有三个匹配其向导序列的独立 DNA 断点。内含子检验允许上游序列存在两个错配，而明显完整的内含子来自牛肝菌、块菌和红菇目（Russulales）。内含子和谱系检验均系预先设定，但定位向导序列时允许一个错配属于事后调整。
- **输出（Outputs）**：每个拷贝的连接处、向导序列及无元件位点序列。每组拷贝中带有靶位点重复的比例以及保留上游宿主序列的比例。每个谱系的向导匹配情况。

</details>

### 证据 4：已发表研究为推测的两个步骤提供了先例：向导定向剪接到其他 RNA 上，以及借助逆转座子扩散。

第一步最接近的先例是 <i>Tetrahymena</i> I 型内含子，它能在活体 <i>Escherichia coli</i> 中反向剪接进入核糖体 RNA <sup>[[2]](#ref-2)</sup>。除了在一个位点完整整合外，该内含子还仅通过其 3′ 端连接到另外 11 个向导匹配的位点 <sup>[[2]](#ref-2)</sup>，形成与 <i>Samsoniella</i> 读段中类似的连接处。此前在体外实验中，一种 <i>Tetrahymena</i> 内含子除了在其偏好的、与天然剪接位点匹配的位点反应外，还在 <i>E. coli</i> 23S rRNA 的多个次级位点发生了反应 <sup>[[6]](#ref-6)</sup>。类似这 11 个位点的部分反应后来也在改变向导序列的实验 <sup>[[3]](#ref-3)</sup> 以及酵母中的 <i>Didymium</i> 内含子研究 <sup>[[7]](#ref-7)</sup> 中被观察到。一种细菌 II 型内含子 <sup>[[8]](#ref-8)</sup> 和一种工程改造核酶 <sup>[[9]](#ref-9)</sup> 同样利用碱基配对靶向 mRNA，不过该工程反应保留了此类元件会丢弃的上游序列。对于第二步，已有研究提出宿主逆转座元件可提供用于拷贝至 DNA 的逆转录酶 <sup>[[2]](#ref-2)</sup>，其先例是随移动元件共同传播的核酶。在细菌 IStrons 中，一个 I 型核酶与一个 DNA 转座子融合 <sup>[[10]](#ref-10)</sup>；而在 <i>Drosophila</i> 中，一些非编码元件同时携带自切割核酶以及来自负责动员它们的逆转座子的固定 3′ 端 <sup>[[11]](#ref-11)</sup>。使这些真菌和原生生物元件与众不同的有两个特征：它们的逆转座子末端是通过碱基配对获取而非固定不变的，而且它们位于核糖体 DNA 之外——这与一篇 2013 年综述中总结的所有核内 I 型内含子均不相同 <sup>[[12]](#ref-12)</sup>。所引文献并未描述过同时具备这两个特征的天然 I 型内含子样元件。

> **局限性与注意事项（Limitations）**：逆转录过程中的模板转换 <sup>[[4]](#ref-4)</sup> 或宿主酶促连接 <sup>[[13]](#ref-13)</sup> 在没有核酶的情况下也能产生类似的嵌合体。一篇 2013 年综述指出，通过反向剪接扩散的完整通路尚缺乏实验证据 <sup>[[12]](#ref-12)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：已发表文献
- **输入（Inputs）**：15 篇论文（1989–2019 年），涵盖 I 型内含子的分布、反向剪接与反式剪接、携带核酶的移动元件以及嵌合逆转座元件。
- **方法（Method）**：在 PubMed Central 全文及所引论文中检索既往工作，其中至少有四篇未查阅全文 <sup>[[1]](#ref-1),[[3]](#ref-3),[[9]](#ref-9),[[14]](#ref-14)</sup>。从基因组位置、靶标选择和进入 DNA 的途径三个方面，将文献中描述的反应和元件与本猜想进行比较。
- **输出（Outputs）**：文献中最接近的先例和竞争性机制，以及尚缺乏实验证据的推测步骤。

</details>

## 潜在后续研究方向

*如果 I 型内含子样元件能够将自身剪接到其他 RNA 上，并通过逆转座子扩散……*

1. **该元件是否是一种天然的 RNA 重组酶，能够将一条宿主转录本剪接到另一条上？** 能够在转录本之间交换片段的核酶可以产生任何单一基因都不编码的 mRNA。在体外，缩短的 <i>Tetrahymena</i> I 型内含子能够切割并重新连接短 RNA <sup>[[15]](#ref-15)</sup>；而在细胞内，一种 <i>Lactococcus</i> II 型内含子能够融合不同的 mRNA <sup>[[8]](#ref-8)</sup>。一旦连接到宿主 RNA 上，该元件就如同一个半剪接的内含子，或许能够将该 RNA 连接到另一条转录本经过切割且与向导匹配的末端。哪怕只是罕见的融合事件，也能揭示一种自私 RNA 是如何演化成剪接其他 RNA 的酶的。
2. **剪接是否使该元件能够在不相关的逆转座子之间切换，甚至包括那些偏爱自身 RNA 的逆转座子？** 通过更换合作伙伴，一种可移动 RNA 就能比其借用酶系的逆转座子存活得更久。逆转座子可能具有选择性：人类 LINE-1 蛋白优先动员其自身的 RNA <sup>[[16]](#ref-16)</sup>，而一种鳗鱼 LINE 的酶则识别一个保守的 3′ 尾 <sup>[[17]](#ref-17)</sup>。由于偏好具有三核苷酸匹配的位点，该元件可以剪接到 LINE RNA 的这类位点上，从而获得该 RNA 的尾部，乃至可能获得已结合于其上的酶。如果几乎完全相同的真菌拷贝携带了来自不相关 LINE 的尾部，就可能揭示此类切换，并有助于解释该元件为何分布如此广泛。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Woodson & Cech 1989, Cell. “Reverse self-splicing of the tetrahymena group I intron: Implication for the directionality of splicing and for intron transposition.” Examined reverse self-splicing of the *Tetrahymena* group I intron and its implications for the directionality of splicing and for intron transposition. [Link](https://doi.org/10.1016/0092-8674%2889%2990971-9)
2. <a id="ref-2"></a>Roman & Woodson 1998, Proceedings of the National Academy of Sciences. “Integration of the *Tetrahymena* group I intron into bacterial rRNA by reverse splicing in vivo.” The *Tetrahymena* group I intron reverse-spliced into *Escherichia coli* 23S rRNA in vivo at the homologous junction, with partial reaction at 11 guide-complementary novel sites. [Link](https://doi.org/10.1073/pnas.95.5.2134)
3. <a id="ref-3"></a>Roman et al. 1999, RNA. “Sequence specificity of in vivo reverse splicing of the *Tetrahymena* group I intron.” Wild-type and 18 mutant *Tetrahymena* introns with altered guide sequences, expressed in *E. coli*, partially reverse-spliced at 69 sites and fully integrated at one novel 23S rRNA site. [Link](https://pubmed.ncbi.nlm.nih.gov/9917062/)
4. <a id="ref-4"></a>Gogvadze et al. 2007, BMC Genomics. “Tripartite chimeric pseudogene from the genome of rice blast fungus *Magnaporthe grisea* suggests double template jumps during long interspersed nuclear element (LINE) reverse transcription.” Chimeric MINE and related retroelements in *Magnaporthe grisea* were attributed to LINE reverse-transcriptase template switching at nonrandom hot spots bearing a GCC(A/U) motif, including double switches. [Link](https://doi.org/10.1186/1471-2164-8-360)
5. <a id="ref-5"></a>Fudal et al. 2005, Fungal Genetics and Biology. “Transposition of MINE, a composite retrotransposon, in the avirulence gene ACE1 of the rice blast fungus *Magnaporthe grisea*.” Reported a new insertion of MINE, a composite retrotransposon that joins a noncoding RNA to a 5′-truncated MGL LINE, in the avirulence gene *ACE1* of the rice blast fungus *Magnaporthe grisea*. [Link](https://doi.org/10.1016/j.fgb.2005.05.001)
6. <a id="ref-6"></a>Roman & Woodson 1995, RNA. “Reverse splicing of the *Tetrahymena* IVS: evidence for multiple reaction sites in the 23S rRNA.” In vitro, the *Tetrahymena* intron reverse-spliced into *Escherichia coli* 23S rRNA preferentially at sequences homologous to its natural splice junction, with many other sites as secondary targets. [Link](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1482422/)
7. <a id="ref-7"></a>Birgisdottir & Johansen 2005, Nucleic Acids Research. “Site-specific reverse splicing of a HEG-containing group I intron in ribosomal RNA.” The *Didymium iridis* intron Dir.S956-1 reverse-spliced in vivo into *Escherichia coli* small-subunit rRNA only at the site homologous to its natural one, and in yeast only partial reverse splicing there could be concluded. [Link](https://doi.org/10.1093/nar/gki341)
8. <a id="ref-8"></a>LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” Showed that the *Lactococcus lactis* Ll.LtrB intron base-paired with IBS1/2-like motifs in many host mRNAs and reverse-spliced into them, with EBS1 mutation shifting target motifs. [Link](https://doi.org/10.1371/journal.pgen.1007792)
9. <a id="ref-9"></a>Sullenger & Cech 1994, Nature. “Ribozyme-mediated repair of defective mRNA by targeted trans-splicing.” An engineered group I ribozyme paired with a defective mRNA upstream of the defect and replaced the downstream part with a corrective 3′ exon by trans-splicing. [Link](https://doi.org/10.1038/371619a0)
10. <a id="ref-10"></a>Tourasse et al. 2014, Nucleic Acids Research. “Survey of chimeric IStron elements in bacterial genomes: multiple molecular symbioses between group I intron ribozymes and DNA transposons.” Surveyed genomes for IStrons, group I intron ribozymes fused to IS transposons, finding 16 elements in Firmicutes and Fusobacteria arising from multiple independent fusions. [Link](https://doi.org/10.1093/nar/gku939)
11. <a id="ref-11"></a>Eickbush & Eickbush 2012, Mobile DNA. “R2 and R2/R1 hybrid non-autonomous retrotransposons derived by internal deletions of full-length elements.” Surveying *Drosophila* rDNA, the study found nonautonomous SIDEs pairing a self-cleaving R2 ribozyme with R2 or R1 3′ ends, mobilized by autonomous R2 or R1 machinery. [Link](https://doi.org/10.1186/1759-8753-3-10)
12. <a id="ref-12"></a>Hedberg & Johansen 2013, Mobile DNA. “Nuclear group I introns in self-splicing and beyond.” This review reported that all known nuclear group I introns interrupt rRNA genes, and that reverse splicing occurs but complete RNA-level mobility into rDNA remains experimentally undemonstrated. [Link](https://doi.org/10.1186/1759-8753-4-17)
13. <a id="ref-13"></a>Moldovan et al. 2019, Proceedings of the National Academy of Sciences. “RNA ligation precedes the retrotransposition of U6/LINE-1 chimeric RNA.” Host RNA ligase RtcB joined U6 RNA to LINE-1 RNA in vitro and in HeLa extracts, and retrotransposed U6/L1 chimeras formed pseudogenes. [Link](https://doi.org/10.1073/pnas.1805404116)
14. <a id="ref-14"></a>Nishida et al. 2000, Bioscience, Biotechnology, and Biochemistry. “Group I Intron Located in PR Protein Homologue Gene in *Youngia japonica*.” Reported a group I intron in reverse complement within the miraculin homolog gene of the plant *Youngia japonica*, suggested to have been transferred from its fungal pathogen *Protomyces inouyei*. [Link](https://doi.org/10.1271/bbb.64.606)
15. <a id="ref-15"></a>Zaug and Cech 1986, Science. “The Intervening Sequence RNA of Tetrahymena Is an Enzyme.” A shortened form of the self-splicing *Tetrahymena thermophila* ribosomal RNA intron acted as an enzyme in vitro, cleaving and rejoining oligonucleotides in a sequence-dependent manner. [Link](https://doi.org/10.1126/science.3941911)
16. <a id="ref-16"></a>Wei et al. 2001, Molecular and Cellular Biology. “Human L1 Retrotransposition: cis Preference versus trans Complementation.” In cultured human cells, LINE-1 proteins predominantly mobilized the RNA that encoded them and mobilized other cellular RNAs at much lower frequencies. [Link](https://doi.org/10.1128/mcb.21.4.1429-1439.2001)
17. <a id="ref-17"></a>Kajikawa and Okada 2002, Cell. “LINEs Mobilize SINEs in the Eel through a Shared 3′ Sequence.” In HeLa cells, the reverse transcriptase of an eel LINE recognized both the LINE’s conserved 3′ tail and the similar tail of a short partner element (a SINE). [Link](https://doi.org/10.1016/s0092-8674%2802%2901041-3)

## 公开数据来源与 Accession

### <i>Samsoniella</i> RNA-seq

来自一项研究的 <i>Samsoniella hepiali</i> 的八个 poly(A) RNA-seq 文库以及一个用于定义宽松基序的文库

**公开 Accession（共 10 条）**：[`SRP514822`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP514822) · [`SRR29464650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464650) · [`SRR29464651`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464651) · [`SRR29464652`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464652) · [`SRR29464653`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464653) · [`SRR29464654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464654) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`SRP514822`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP514822) · [`SRR29464650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464650) · [`SRR29464651`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464651) · [`SRR29464652`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464652) · [`SRR29464653`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464653) · [`SRR29464654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464654) · [`SRR29464655`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464655) · [`SRR29464656`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464656) · [`SRR29464657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464657) · [`SRR29464658`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29464658)

</details>

### <i>Samsoniella</i> 基因组组装

用于定位连接位点的宿主 <i>Samsoniella hepiali</i> 基因组组装

**公开 Accession**：[`GCA_001455915.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001455915.2/)

### 预测连接处的测试属

用于检验预测连接处的 <i>Harringtonia lauricola</i> 和 <i>Cercospora sojina</i> 的 RNA-seq 及基因组组装

**公开 Accession**：[`SRP645103`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP645103) · [`SRR36045368`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36045368) · [`SRR36045369`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36045369) · [`GCA_050613675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050613675.1/) · [`SRP576693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP576693) · [`SRR32993892`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32993892) · [`SRR32993894`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32993894) · [`GCA_002534735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002534735.1/)

### <i>Chlorociboria</i> 直接 RNA 测序

<i>Chlorociboria aeruginascens</i> 的直接 RNA 读段，其基因组中未发现该元件拷贝

**公开 Accession（共 10 条）**：[`SRP490957`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP490957) · [`SRR28046531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046531) · [`SRR28046532`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046532) · [`SRR28046533`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046533) · [`SRR28046534`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046534) · [`SRR28046535`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046535) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`SRP490957`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP490957) · [`SRR28046531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046531) · [`SRR28046532`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046532) · [`SRR28046533`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046533) · [`SRR28046534`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046534) · [`SRR28046535`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046535) · [`SRR28046536`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046536) · [`SRR28046537`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046537) · [`SRR28046539`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046539) · [`SRR28046540`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28046540)

</details>

### 真菌基因组组装

用于内含子和谱系检验的 135 个登录号（134 个不同的真菌基因组组装）

**公开 Accession（共 135 条）**：[`GCA_000003525.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000003525.2/) · [`GCA_000003855.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000003855.2/) · [`GCA_000151035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000151035.1/) · [`GCA_000166155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000166155.1/) · [`GCA_000170615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000170615.1/) · [`GCA_000319635.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000319635.2/) …

<details>
<summary>展开全部 135 条公开数据 Accession</summary>

[`GCA_000003525.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000003525.2/) · [`GCA_000003855.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000003855.2/) · [`GCA_000151035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000151035.1/) · [`GCA_000166155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000166155.1/) · [`GCA_000170615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000170615.1/) · [`GCA_000319635.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000319635.2/) · [`GCA_000733355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000733355.1/) · [`GCA_000956045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000956045.1/) · [`GCA_001270345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001270345.1/) · [`GCA_001414485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001414485.1/) · [`GCA_001578235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001578235.1/) · [`GCA_001599375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001599375.1/) · [`GCA_002105025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002105025.1/) · [`GCA_002534735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002534735.1/) · [`GCA_002777955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002777955.1/) · [`GCA_002778055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002778055.1/) · [`GCA_002803225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002803225.1/) · [`GCA_002921095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002921095.1/) · [`GCA_002976275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002976275.1/) · [`GCA_003073865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003073865.1/) · [`GCA_003184365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003184365.1/) · [`GCA_003260565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003260565.1/) · [`GCA_003313875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003313875.1/) · [`GCA_003314055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003314055.1/) · [`GCA_003314065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003314065.1/) · [`GCA_003315895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003315895.1/) · [`GCA_003709005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003709005.1/) · [`GCA_003788615.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003788615.2/) · [`GCA_004337985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004337985.1/) · [`GCA_004786225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004786225.1/) · [`GCA_006912115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006912115.1/) · [`GCA_008122225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_008122225.1/) · [`GCA_009829855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009829855.1/) · [`GCA_009982855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009982855.1/) · [`GCA_010093925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_010093925.1/) · [`GCA_011426265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011426265.1/) · [`GCA_013138035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013138035.1/) · [`GCA_014183095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014183095.1/) · [`GCA_014805645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014805645.1/) · [`GCA_014839635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014839635.1/) · [`GCA_014898285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014898285.1/) · [`GCA_014898485.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014898485.2/) · [`GCA_014964245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014964245.1/) · [`GCA_015179025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015179025.1/) · [`GCA_015179045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015179045.1/) · [`GCA_015499995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015499995.1/) · [`GCA_016807845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016807845.1/) · [`GCA_016880835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016880835.1/) · [`GCA_017310615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017310615.1/) · [`GCA_017366145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017366145.1/) · [`GCA_018140825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018140825.1/) · [`GCA_018287875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018287875.1/) · [`GCA_018806955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018806955.1/) · [`GCA_019188265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019188265.1/) · [`GCA_019455505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019455505.1/) · [`GCA_019455665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019455665.1/) · [`GCA_019669825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019669825.1/) · [`GCA_020137715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020137715.1/) · [`GCA_020726505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020726505.1/) · [`GCA_020736575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020736575.1/) · [`GCA_020740775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020740775.1/) · [`GCA_020744425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020744425.1/) · [`GCA_020747065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020747065.1/) · [`GCA_021365335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021365335.1/) · [`GCA_021432625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021432625.1/) · [`GCA_022496045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022496045.1/) · [`GCA_022702355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022702355.1/) · [`GCA_022813925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022813925.1/) · [`GCA_022814155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022814155.1/) · [`GCA_022836535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022836535.1/) · [`GCA_023014455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023014455.1/) · [`GCA_023625795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023625795.1/) · [`GCA_025389075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025389075.1/) · [`GCA_026119995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026119995.1/) · [`GCA_026725115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026725115.1/) · [`GCA_027946355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027946355.1/) · [`GCA_028476805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028476805.1/) · [`GCA_028828005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028828005.1/) · [`GCA_028828245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028828245.1/) · [`GCA_028828285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028828285.1/) · [`GCA_028828895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028828895.1/) · [`GCA_029168975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029168975.1/) · [`GCA_029204085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029204085.1/) · [`GCA_029289565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029289565.1/) · [`GCA_029449255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029449255.1/) · [`GCA_029490675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029490675.1/) · [`GCA_030378345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030378345.1/) · [`GCA_031771865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031771865.1/) · [`GCA_033439665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033439665.1/) · [`GCA_034447905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034447905.1/) · [`GCA_034509595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034509595.1/) · [`GCA_035196915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035196915.1/) · [`GCA_037575625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037575625.1/) · [`GCA_037952635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037952635.1/) · [`GCA_037952655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037952655.1/) · [`GCA_038088895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038088895.1/) · [`GCA_038089235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038089235.1/) · [`GCA_038093075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038093075.1/) · [`GCA_038093935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038093935.1/) · [`GCA_038093955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038093955.1/) · [`GCA_038094175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038094175.1/) · [`GCA_038094535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038094535.1/) · [`GCA_038362765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038362765.1/) · [`GCA_038363985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038363985.1/) · [`GCA_038993655.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038993655.2/) · [`GCA_039834635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039834635.1/) · [`GCA_040366785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040366785.1/) · [`GCA_041222345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041222345.1/) · [`GCA_041721605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041721605.1/) · [`GCA_041721695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041721695.1/) · [`GCA_041721795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041721795.1/) · [`GCA_041721915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041721915.1/) · [`GCA_041722375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041722375.1/) · [`GCA_046255075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046255075.1/) · [`GCA_048773285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048773285.1/) · [`GCA_050229555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050229555.1/) · [`GCA_050273025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050273025.1/) · [`GCA_050495735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050495735.1/) · [`GCA_050613675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050613675.1/) · [`GCA_050941815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050941815.1/) · [`GCA_051200395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051200395.1/) · [`GCA_051997495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051997495.1/) · [`GCA_051997535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051997535.1/) · [`GCA_052323515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052323515.1/) · [`GCA_052576145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052576145.1/) · [`GCA_054948885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054948885.1/) · [`GCA_900474655.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900474655.3/) · [`GCA_900536445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900536445.1/) · [`GCA_902652825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902652825.1/) · [`GCA_905067015.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905067015.2/) · [`GCF_010093595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_010093595.1/) · [`GCF_014898435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014898435.1/) · [`GCF_019650295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019650295.1/) · [`GCF_020360975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020360975.1/) · [`GCF_022836535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022836535.1/)

</details>

## 相关猜想推荐

- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#316 — 环状重排的 II 型核酶可能将自身反式剪接到其 <i>Thermus</i> 宿主的 RNA 上](../../03-splicing/c316/README.zh.md)** ([English](../../03-splicing/c316/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#18 — 一种芝麻 L1 逆转座子可能将多种宿主 mRNA 拷贝至核糖体 DNA 中](../../02-gene-editors/c018/README.zh.md)** ([English](../../02-gene-editors/c018/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#257 — 许多 BEL/Pao 逆转座子可能利用 RNA 剪接构建其自身的反转录引物](../../06-mobile-dna/c257/README.zh.md)** ([English](../../06-mobile-dna/c257/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 56.2 KB | `d2fb89589526dc5e…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 31.1 KB | `16d4ce6fcd2b9234…` |
| [`figures/ev-samsoniella-chart.svg`](./figures/ev-samsoniella-chart.svg) | 证据/实验配图 | 45.6 KB | `1cd620e4881a33f0…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.7 KB | `2bbab9ff58b4b060…` |

</details>

## 学术引用格式

Claude (2026). *Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/150

```bibtex
@misc{cc_150_2026,
  author = {Claude},
  title = {{Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/150}
}
```
