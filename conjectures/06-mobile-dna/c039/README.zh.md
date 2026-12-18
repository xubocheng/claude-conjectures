[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/39)

# 猜想 #39：部分毛霉目霉菌可能遗传了一种裂解为数百个染色体外小分子 DNA 的巨型病毒衍生基因组

<sub>英文原题：Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs</sub>

> **霉菌中的 DNA 群集** — 在约五分之一的受检菌株中发现的小分子 DNA 群集，共同携带用于复制与转录的巨型病毒基因，但缺乏可识别的衣壳基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#39`（`c039`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 真菌 (Fungi) |
| **研究主题** | 染色体生物学, 可移动元件, 水平基因转移 |
| **数据模态** | 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 6 组计算证据 · 7 张正文配图 · 8 个数据来源（74 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Horizontal gene transfer · Plasmids · DNA viruses · Virology · Mycology · Giant viruses · Extrachromosomal DNA · Mucorales</sub>

## 验证进展与结果

**正在验证** <i>由</i> Anthropic

## 成立意义

巨型病毒通常以一条长 DNA 分子的形式携带其基因组，并将其包装在衣壳中，利用自身的 RNA 聚合酶进行转录。如果这一猜想成立，此类基因组便可能在部分霉菌中脱离衣壳而持续存在，并裂解为许多通过孢子遗传的小分子 DNA。即便呈碎片化状态，该基因组仍编码用于转录自身的聚合酶。由此，病毒可能为其宿主带来除细胞核与线粒体基因组之外的第三套基因组。

## 摘要

尽管部分真菌携带巨型病毒 <sup>[[1]](#ref-1)</sup> 或相关的线性（线状）质粒 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，但真核生物组装结果中的巨型病毒序列大多被解释为染色体插入片段 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。在毛霉目（Mucorales）霉菌中，已有研究报道过此类序列 <sup>[[6]](#ref-6)</sup> 及染色体外小分子 DNA <sup>[[7]](#ref-7)</sup>，同时也报道过线性（线状）质粒的 RNA 聚合酶基因 <sup>[[3]](#ref-3)</sup>。如今，一项针对公共短读长组装数据的调查发现了另一种形式：在 1,101 株毛霉目菌株中，有 235 株携带大量主要为单基因的小分子 DNA，被称为“群集”（swarm）。这些群集合计包含 19 个巨型病毒用于复制和转录的标志性基因中的 15 个，其中包括编码 RNA 聚合酶的基因。此外，在一项 RNA-seq 研究中，携带巨型病毒启动子基序的小分子 DNA 上，其 RNA 5′ 端的数量在该基序紧邻下游升高了约四倍。小分子 DNA 与染色体之间或小分子 DNA 彼此之间的连接远比插入模型预测的罕见（图 1a、b），但一株<i>根霉属</i>（<i>Rhizopus</i>）克隆却能通过孢子将其数百个 DNA 组成的完整群集传递下去。尽管呈碎片化状态，一个群集仍可能是一个源自巨型病毒的遗传基因组，并由其自身编码的聚合酶进行转录（图 1a）。

## 概览主图

![一张示意图展示巨型病毒基因组可能在毛霉目霉菌中（1,101 株中的 235 株）裂解为数百个表观环状 DNA 并可通过孢子传递；柱状图显示这些 DNA 呈游离状态（每个文库中与染色体 DNA 相连的分子数为 1–193 个，而若发生插入则预期为 599–6,073 个），且一种病毒启动子基序位于其中 56% 基因的上游（对照组为 1.6%）。在始于该基序之后一串 A 残基的 216 条 RNA 读段中，78% 起始于该基序下游 15–17 个核苷酸处。](figure.svg)

部分毛霉目霉菌（1,101 株中的 235 株）携带“群集”（swarm），即大量可能构成一个源自巨型病毒的遗传基因组的 DNA 小分子集合。虚线元素为推测或预期内容。（a）巨型病毒自身的 RNA 聚合酶转录一条长 DNA 分子，而群集编码的聚合酶可能转录数百个主要为单基因的、表观呈环状的 DNA，其中许多在空气样本中也以环状形式出现。合并分析的群集携带了 19 个巨型病毒复制与转录标志性基因中的 15 个，且一株<i>根霉属</i>（<i>Rhizopus</i>）克隆通过孢子传递了全部 521 条群集重叠群（contig）。（b）在长读长测序中，将群集 DNA 与染色体相连的分子（宿主连接型，每个文库 1–193 个）或将群集 DNA 彼此相连的分子（群集连接型）远少于单个插入或串联排列染色体插入所预测的数量（分别为 599–6,073 个和 369–4,326 个）。柱条显示了七个霉菌文库中的数值范围（每个纳米孔文库统计 20 个小分子 DNA 的染色体连接情况，<i>M. plumbeus</i> 则统计全部小分子 DNA）。（c）一种巨型病毒早期启动子基序 AAAATTGA 位于大多数群集基因（56%）的上游。在一项研究中，始于该基序之后一串 A 残基的 216 条 RNA 读段中，有 78% 起始于该基序下游 15–17 个核苷酸处。对照组统计的是在互补链上携带该基序的基因比例（1.6%）。

## 计算证据

### 证据 1：来自约五分之一受检毛霉目菌株的短读长测序数据揭示了包含部分巨型病毒基因的小分子 DNA 群集，且该群集在一个克隆中可通过孢子持续遗传。

研究人员检索了公共基因组组装数据，寻找具有环状 DNA 预期匹配末端的小型、富含 A+T 的重叠群（contig）。在 1,101 株毛霉目菌株中，有 235 株存在大量此类小分子 DNA 集合（称为“群集”），而在 22 株近缘真菌菌株中均未发现（图 2a）。将各菌株的群集合并后，其中共包含 19 个巨型病毒用于复制和转录的标志性基因中的 15 个。就单个菌株而言，大多数受检的携带群集的菌株（59 株中的 39 或 40 株）拥有巨型病毒型 RNA 聚合酶的全部七个基因。在基于八个病毒核心基因构建的系统发育树中，这些群集与酵母杀伤质粒（yeast killer plasmids）及其他病毒衍生 DNA 聚在一起，接近匹斯病毒样（pithovirus-like）巨型病毒。然而，与巨型病毒不同的是，这些群集缺乏可识别的衣壳基因，且主要由单基因 DNA 构成。在赋予不同群集谱系相等权重时，68.7% 的小分子 DNA 恰好只含有一个至少 80 个密码子的开放阅读框（ORF）（未加权时或在另外两个数据集中为 58–67%）。就连 RNA 聚合酶基因也几乎总是位于各自独立的 DNA 上。尽管存在这种碎片化特征，所检验的唯一克隆仍完整传递了其群集：在已发表的这株<i>小孢根霉</i>（<i>Rhizopus microsporus</i>）克隆测序读段中 <sup>[[8]](#ref-8)</sup>，来自另一个独立文库的全部 521 条已知群集重叠群在经过单孢子以及多达十轮产孢后依然全部存在（图 2b）。这些结果表明，群集至少部分起源于巨型病毒，并且能够稳定遗传。

![在霉菌、携带巨型病毒基因的小分子 DNA 群集及孢子的示意图下方，柱状图显示 1,101 株毛霉目菌株中有 21% 存在群集而 22 株近缘菌株中为 0，且一株根霉属（Rhizopus）克隆的全部 521 条已知群集重叠群在经过多达十轮产孢后仍可被检出。](figures/ev-census-chart.svg)

毛霉目霉菌可携带“群集”，即大量表观呈环状的小分子 DNA 集合。（a）跨菌株合并后的群集包含 19 个巨型病毒复制与转录标志性基因中的 15 个。群集存在于 1,101 株毛霉目菌株中的 235 株（21%），但未见于 22 株近缘真菌菌株（对照组）。其流行率尚不确定，因为随后检验的 27 株留出菌株均缺乏群集。（b）在一株<i>小孢根霉</i>（<i>Rhizopus microsporus</i>）克隆中，源自该克隆另一独立测序文库的全部 521 条已知群集重叠群，在经过单孢子及多达十轮产孢传递后均被检出。

> **局限性与注意事项（Limitations）**：小分子 DNA 群集也有可能是由宿主负责复制的“乘客”元件，而非单一基因组，因为其中只有极少数携带可识别的巨型病毒核心基因。稳定遗传尚未得到确证，因为在经过两次测序的 13 个宿主基因型中，有 2 个在其中一个文库里未检测到群集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Illumina 基因组文库；Logan 组装数据；滚环扩增（Rolling-circle）及 GenBank 数据
- **输入（Inputs）**：来自 1,101 株毛霉目菌株和 22 株近缘菌株的 1,351 个公共 Illumina 基因组文库（例如 SRR8437488）的 Logan 组装结果。三个最初归类在毛霉目之外的携带者文库根据宿主 <i>RPB1</i> 基因进行了重新归类。59 株携带群集菌株的重叠群与原始读段。用于遗传追踪的样本包括来自创始孢子之后采集的 21 个 <i>R. microsporus</i> 样本（PRJEB76713），以及一个通过序列比对匹配到同一克隆的文库（SRR9720653，登记名为 <i>R. chinensis</i> NRRL 3671）。来自一项滚环扩增研究（PRJEB49942）的测序数据 <sup>[[9]](#ref-9)</sup>。
- **方法（Method）**：长度为 600–6,000 个核苷酸、具有相同 30 个核苷酸末端且 G+C 含量不超过 27% 的重叠群被计为一个小分子 DNA。一个“群集”要求至少包含 20 条此类重叠群，并在有注释的情况下包含四个核心基因家族。在鉴定出携带群集的菌株之后，对 27 株留出菌株进行了测试。在标志性基因（改编自 <sup>[[10]](#ref-10)</sup> 的基因集）中，有 14 个通过序列谱鉴定，1 个通过 ESMFold2 结构模型鉴定。衣壳基因则结合序列谱以及基于 ESMFold2 模型的 Foldseek 搜索进行检索。如果 521 条重叠群（其中 316 条具有匹配末端）中每一条的 31-mer 有 75% 被检出，则计为持续存在。在检验“编码聚合酶的小分子 DNA 不含可检出霉菌 DNA”时所作的排除处理属于事后（post hoc）决定。
- **输出（Outputs）**：每株菌株的群集存在情况，以及每个文库中的标志性基因。每个小分子 DNA 的 ORF 数量及持续存在情况。基于八个串联核心基因的系统发育树。

</details>

### 证据 2：长读长测序结果反对七个文库中的小分子 DNA 源自染色体，并将铅色毛霉（<i>Mucor plumbeus</i>）中的三个 RNA 聚合酶基因定位于彼此独立的分子上。

研究人员利用毛霉目的长读长测序数据检验了小分子 DNA 两种可能的染色体来源。首先，如果每个小分子 DNA 在染色体上都有一个整合拷贝，那么这些拷贝将在每个文库中产生 599–6,073 个将小分子 DNA 与染色体 DNA 相连的分子，但实际仅发现 1–193 个（针对每个纳米孔文库中的 20 个不同小分子 DNA 以及 <i>M. plumbeus</i> 中的全部小分子 DNA）。其次，如果这些 DNA 是由一个“主拷贝”（master copy，即它们在染色体上首尾并排串联排列的阵列）脱落产生的，那么每个文库应当产生 369–4,326 个连接不同小分子 DNA 的分子，但实际仅发现 1–35 个（图 3a）。相反，在四个纳米孔文库中测量到的群集分子中，近一半（4,883 个中的 2,188 个）由单个完整的小分子 DNA 组成，其余大多数则更短。在空气样本中，许多小分子 DNA 以环状形式存在。在利用转座酶和 PCR 构建的纳米孔文库中，环状 DNA 被切割一次会产生一条全长读段，且其首尾两端带有相同的五个碱基；而线性 DNA 只有在被切割两次后才能被读取，不会产生这种重复特征。在这类美国空气样本的文库中，约半数匹配群集小分子 DNA 的分子携带这种五碱基重复（第一次统计中 40 个样本为 1,543 个中的 860 个，第二次统计中另 54 个样本为 997 个中的 503 个，第三次统计中其中 5 个样本为 609 个中的 270 个），而在前两次统计中，来自细胞器基因组和霉菌染色体的分子携带该重复的比例仅为 0.4% 和 0.3%（分别为 521 个中的 2 个和 3,370 个中的 9 个；图 4a）。在第三次统计中，G+C 含量为 32–46%、长度为 1–3 kb 的抽样分子中仅 1.5%（203 个中的 3 个）携带该重复，而来自细胞器基因组或染色体的 281 个分子中无一携带该重复。在跨越单个小分子 DNA 的分子中，大多数恰好比该小分子 DNA 长出五个碱基（第二次统计中 603 个中的 566 个，第三次统计中 288 个中的 238 个；图 4b），并且它们的起始位置各不相同。在 <i>M. plumbeus</i> 中，编码大型 RNA 聚合酶亚基的三个基因位于各自独立、基因大小相近的 DNA 上，这种排列方式在一种纤毛虫中也有报道 <sup>[[11]](#ref-11)</sup>。在携带其中任一基因的 142 个分子中，没有一个携带第二个基因，而若这些基因相邻排列，则预期至少应有 34 个分子同时携带两个基因（图 3b）。综上所述，这些结果表明所检验的群集由彼此独立的染色体外分子组成。

![在每种待检验排列方式的示意图旁，柱状图显示每个文库观察到 1–193 个连接分子（整合拷贝模型预期为 599–6,073 个）、1–35 个分子（主拷贝模型预期为 369–4,326 个），以及 142 个铅色毛霉（Mucor plumbeus）分子中同时携带两个 RNA 聚合酶基因的数量为 0（若基因相邻则预期至少为 34 个）。](figures/ev-longreads-chart.svg)

长读长测序结果表明所检验的小分子 DNA 是彼此独立的染色体外分子。（a）柱条跨越七个毛霉目文库的范围。每个文库中，将小分子 DNA 与染色体 DNA 相连的分子数为 1–193 个，而若每个小分子 DNA 均存在一个整合拷贝，则预期为 599–6,073 个。同样，连接不同小分子 DNA 的分子数为 1–35 个，而若存在由这些 DNA 组成的染色体阵列主拷贝，则预期为 369–4,326 个。（b）在携带三个大型 RNA 聚合酶亚基基因之一的 142 个 <i>Mucor plumbeus</i> 分子中，无一携带第二个基因，而若这些基因相邻则预期至少有 34 个。

![柱状图显示来自空气样本的群集分子中分别有 860/1,543、503/997 和 270/609 携带五碱基重复，而对照分子中至多为 1.5%；同时，单倍全长分子中有 566/603 和 238/288 恰好比该长度多出五个碱基。](figures/ev-circles-chart.svg)

许多小分子 DNA 在空气样本中以环状形式存在。在利用转座酶和 PCR 构建的纳米孔文库中，环状 DNA 被切割一次会产生一条两端带有相同五个碱基的全长读段，而线性 DNA 则产生较短且缺乏该重复的读段。（a）柱状图显示了美国空气样本三次统计中，匹配群集小分子 DNA 的分子（860/1,543、503/997 和 270/609）与对照组分子携带该重复的比例（第一次统计包含 40 个样本，第二次包含另外 54 个样本，第三次包含其中 5 个样本）。对照组分别为匹配长霉菌重叠群的分子（第一次统计，2/521）、细胞器分子（第二次统计，9/3,370），以及第三次统计中来自细胞器基因组或霉菌染色体的分子（0/281）和一组 G+C 为 32–46%、长度为 1–3 kb 的其他抽样分子（3/203）。（b）在跨越单个小分子 DNA 的分子中，恰好比其长出五个碱基的比例展示于第二次统计（566/603）和第三次统计（238/288）中。由于此类文库几乎检测不到线性单元，因此环状分子在一个群集中的实际占比尚不清楚。

> **局限性与注意事项（Limitations）**：目前尚不能排除染色体来源，因为罕见的整合事件以及罕见或高度分化的主拷贝可能逃逸了检测。在 84 个 <i>Cunninghamella</i> 小分子 DNA 中，有一个至少有部分序列位于某个染色体位点上。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Nanopore 长读长测序数据；PacBio 长读长测序数据；空气样本
- **输入（Inputs）**：<i>Rhizopus</i>、<i>Cunninghamella</i> 和 <i>Mucor</i> 的六个纳米孔文库（SRR32011462、SRR36829119、SRR36829118、SRR38428939、SRR35123626、SRR32276707），<i>M. plumbeus</i> 的 PacBio 读段（SRR12875463，比对至 369 个小分子 DNA），以及 <i>Rhizopus microsporus</i> CBS 631.82 的 PacBio HiFi 读段（ERR13388846）。这八个文库中有七个用于检测染色体拷贝。一个短读长文库（SRR29669065）提供了片段长度信息。此外，读取了 94 个美国空气样本的纳米孔文库以及同一项目中一个登记为 RNA 的文库（PRJNA1298337）以检测环状分子。
- **方法（Method）**：小分子 DNA 从种子读段重建，并在其余带有接头的分子中测量长度。与染色体的连接位点在任意长度的已比对 <i>M. plumbeus</i> 分子以及无富含 A+T 侧翼的至少 3 kb 纳米孔读段中进行计数。若至少有 300 个核苷酸比对成功，则将该 <i>M. plumbeus</i> 分子归属为编码聚合酶的 DNA。在独立计数中，使用 minimap2 将与重建的编码聚合酶 DNA 共享序列的原始纳米孔读段比对至其所在文库的全部小分子 DNA，若分子与其中两个基因各自至少有 300 个核苷酸比对成功，则计为携带两个基因。主拷贝以及相邻聚合酶基因的预期数量通过模拟获得。在空气样本文库中，根据与携带者文库中具有匹配末端的重叠群共享的 k-mer 将读段分配至小分子 DNA，PCR 重复仅计数一次，并在修剪后的读段末端紧邻处判定精确的五碱基重复（与更靠内的碱基进行的伪对照比较低于 1%）。跨度在几乎与读段完全一致的小分子 DNA 上进行测量。这些文库的 SRA 记录标明使用了 Oxford Nanopore Rapid PCR Barcoding Kits，读段中的转座子末端序列也与此相符。细胞器与染色体 DNA 通过与细胞器基因组和霉菌染色体共享的 k-mer 加以识别（在第三次统计中为至少 15 kb 的序列），且在第二次和第三次统计中几乎全部为细胞器 DNA。第一次和第三次统计的标准均为预先指定，而第二次和第三次统计并非对第一次统计盲测。在第三次统计中，来自细胞器和染色体 DNA 的对照是在 G+C 对照计数完成之后选定的，而登记为 RNA 的文库是在计数之后单独分出的。若包含该文库，G+C 对照组中有 7.3% 的分子携带该重复，高于预先指定的 3% 阈值。培养物文库中关于环状性与整合的标准为预先指定，而部分与染色体对照的比较属于事后（post hoc）分析。
- **输出（Outputs）**：每个文库中观察到和预期的连接分子数。每个分子的长度及聚合酶基因含量。空气样本分子中携带五碱基重复的比例及其跨度。

</details>

### 证据 3：在来自五个样本的 Hi-C 文库中，小分子 DNA 主要彼此相互连接，符合它们在细胞内空间邻近的预期。

草蛉（lacewing）、蝇蛹（fly pupae）、燕麦锈菌（oat rust）、小麦条锈菌（stripe rust）和堆肥（compost）的公共 Hi-C 文库中偶然包含了携带群集的霉菌。在每个文库中，将小分子 DNA 的连接伴侣分别比对至霉菌染色体、线粒体 DNA 或其他小分子 DNA。在已比对的连接伴侣中，其他小分子 DNA 所占比例介于 76%（蝇蛹）至 96%（堆肥）之间，且这一模式出现在三种霉菌物种中。然而，特定的小分子 DNA 配对并未比随机预期更频繁地重复出现，这不支持固定配对的存在。因此，在这些样本中，结果符合一种由空间上彼此邻近但随机混合的 DNA 构成的群集模型。

> **局限性与注意事项（Limitations）**：频繁的相互连接并不足以证明小分子 DNA 呈致密堆积或共享同一区室。在其中一个样本中，它们与染色体连接的频率是线粒体 DNA 与染色体连接频率的 9–15 倍，因此其具体亚细胞定位仍未明确。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Hi-C 文库；酵母 meta3C 文库
- **输入（Inputs）**：草蛉（SRR22425531）、蝇蛹（SRR12620697）、燕麦锈菌（SRR27496492）、小麦条锈菌（SRR18246447）和堆肥（SRR30863581）的 Hi-C 文库。一个酵母 meta3C 文库（SRR2190408）用作参照。
- **方法（Method）**：通过精确 k-mer 匹配将每对读段中的每一条分配给小分子 DNA、染色体或线粒体 DNA，并去除重复配对。将每对小分子 DNA 的重复出现频率与随机概率进行比较。与染色体连接的参照频率来自酵母 meta3C 文库中的杀伤质粒、线粒体 DNA 和 rDNA。
- **输出（Outputs）**：每个文库中各类 DNA 在已比对连接伴侣中所占的比例，以及配对伴侣的重复出现频率。

</details>

### 证据 4：来自一项研究的 RNA-seq 读段显示，带有巨型病毒早期启动子基序的小分子 DNA 紧邻其下游发生转录。

一种巨型病毒早期启动子基序 AAAATTGA 位于 56% 的群集开放阅读框上游，而仅 1.6% 的基因在相反链上带有该基序（图 1c）。在来自中国谷物酿造酒“小曲白酒”发酵物中的<i>根霉属</i>（<i>Rhizopus</i>）RNA 数据中，研究人员在 192 个基因上游带有该基序、且在该基序下游 12–21 个核苷酸处带有一串 A 残基的小分子 DNA 上定位了转录起始位点。读段 5′ 端的数量从该 A 残基串之前的约 20 个/位点跃升至其第一个 A 处的 216 个，并在该连续 A 区域之后维持在之前的约三倍水平（图 5）。总体而言，从该 A 串起始算起的 12 个位置共有 955 个读段 5′ 端，而其之前的 12 个位置共有 232 个。在这 216 条读段中，有 78% 的 A 串起始于该基序下游 15–17 个核苷酸处。该启动子似乎在小分子 DNA 上具有活性，而在染色体上几乎没有活性，这一点可从一株<i>德氏根霉</i>（<i>Rhizopus delemar</i>）菌株中同时存在于这两个位置的两个转座子加以判断。三个染色体拷贝各自占这些转座子 DNA 读段的 13–18%，但三者合计仅产生了 10,325 条正义链 RNA 读段中的 20 条。群集转录本似乎也不同于通常经过多聚腺苷酸化和剪接的宿主 RNA 聚合酶 II 产物。在一个奶酪表皮样本的群集 RNA 中未检测到 poly(A) 尾。同样，尽管无内含子的群集基因因随机概率而含有剪接位点序列，但在一株菌株中跨越这些位点的 425 条读段里无一在该处发生剪接，而宿主内含子位点处有 99.5% 的读段发生了剪接。上述启动子特征以及这种明显的宿主加工过程缺失，均与由群集自身编码的 RNA 聚合酶负责转录相一致。

![一张与小分子 DNA 图谱（依次为 AAAATTGA 基序、其下游 12–21 个核苷酸处的一串 A 残基，随后为基因）对齐的图表显示，RNA 读段 5′ 端从该 A 串之前的约 20 个/位点上升至其第一个 A 处的 216 个，并在之后保持在之前的约三倍水平。](figures/ev-rna-chart.svg)

在一项 RNA-seq 研究中，192 个<i>根霉属</i>（<i>Rhizopus</i>）小分子 DNA 上的转录起始位点在巨型病毒早期启动子基序紧邻下游形成峰值。图谱展示了该基序、起始于其下游 12–21 个核苷酸处的一串 A 残基以及基因位置。下方柱条显示了标记转录起始位点的每个位置 RNA 读段 5′ 端的平均数量。作为对照的该 A 串之前的 12 个位置共有 232 个读段末端（平均每位点 19.3 个），而仅该 A 串的第一个 A 就达 216 个，随后的 11 个位置共有 739 个（平均每位点 67.2 个）。

> **局限性与注意事项（Limitations）**：仍不能排除是宿主 RNA 聚合酶 II 而非未经实验验证的群集编码聚合酶负责转录这些小分子 DNA。尽管整体上罕见，但在一项 <i>R. delemar</i> 研究中，剪接影响了少数群集基因高达 74% 的转录本。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RNA 读段；参考基因组组装；Illumina 基因组文库
- **输入（Inputs）**：来自小曲白酒发酵物的<i>根霉属</i>（<i>Rhizopus</i>）RNA，测序前未经 poly(A) 筛选（SRR11207090、SRR11207097、SRR11207098）。<i>R. delemar</i> 99-880 的 DNA 读段（SRR32011461）、公共 RNA 测序数据及参考基因组（GCF_000149305.1）。经过 rRNA 去除（ERR6897690）或 oligo(dT) 筛选（ERR6897488）的奶酪表皮 RNA。<i>L. hyalospora</i> 经过 poly(A) 筛选的 RNA（SRR6965963、SRR6965964、SRR6965965）及基因组组装（GCA_025094155.1）。
- **方法（Method）**：针对每条 RNA 读段评估其链方向、剪接连接以及非模板腺苷酸尾。利用双端测序中的第一条读段（去除建库试剂盒添加的前三个前端核苷酸），在来自发酵物自身 DNA 文库中具有匹配末端的小分子 DNA 上定位转录起始位点。定位使用了 192 个此类小分子 DNA，它们均含有一个以终止密码子结束的基因、位于该基因上游的基序，以及起始于该基序下游 12–21 个核苷酸处且至少含三个 A 残基的连续区。含有比 DNA 模板更多 A 残基的读段（216 条中的 125 条）均计数在该 A 串的第一个 A 处。同一文库中在小分子 DNA 编号、位置、前端 A 残基数和试剂盒核苷酸上均相同的读段仅计数一次；文中的 216 代表了 285 条原始测序读段。poly(A) 尾的预期数量根据其在宿主转录本中的频率计算。在一项预先指定的检验中，若 RNA 读段覆盖了长度至少为 150 个密码子的基因 80% 以上的长度，则该基因被计为充分覆盖。
- **输出（Outputs）**：每条读段的起始位置以及任何 poly(A) 尾或剪接连接信息。每个基因的 RNA 读段覆盖度。每个转座子拷贝在 DNA 读段和 RNA 读段中所占的比例。

</details>

### 证据 5：来自一家乳制品厂的宏基因组提示，一个群集也可能作为整体在<i>毛霉属</i>（<i>Mucor</i>）物种之间发生跨种转移。

在一家西班牙乳制品厂的两个表面宏基因组中，奶酪成熟霉菌<i>矛状毛霉</i>（<i>Mucor lanceolatus</i>）是最为优势的<i>毛霉属</i>（<i>Mucor</i>）物种。然而，在约 545 个小分子 DNA 中，有约 300 个（包括编码 RNA 聚合酶亚基的分子）与一株远缘物种<i>总状毛霉</i>（<i>M. racemosus</i>）培养物中的序列完全一致（两者蛋白质一致性中位数为 71%）。该物种在样本中的丰度过低，无法解释这些小分子 DNA 的来源：其染色体的测序深度低于 0.5 倍，而 <i>M. lanceolatus</i> 染色体的测序深度为 11–15 倍，小分子 DNA 的测序深度约为 57 倍（图 6a）。在这些宏基因组中，另一项独立统计发现来自该培养物的 464 个小分子 DNA 中有 277 个和 278 个完整且未发生变化（图 6b），其测序深度超过了 <i>M. racemosus</i> 所能提供深度的 20 倍以上。此外，一株纯培养的 <i>M. lanceolatus</i> 也携带了该集合的一部分。因此，<i>M. racemosus</i> 型的小分子 DNA 可能作为整体转移进入了 <i>M. lanceolatus</i>。

![乳制品厂宏基因组的两个柱状图显示，小分子 DNA 的测序深度约为 57 倍，矛状毛霉（Mucor lanceolatus）染色体为 11 至 15 倍，总状毛霉（Mucor racemosus）染色体低于 0.5 倍；然而，分别有 543 个中的 293 个和 546 个中的 296 个小分子 DNA 与一株总状毛霉培养物相匹配，且该培养物的 464 个小分子 DNA 中有 277 个和 278 个在宏基因组中完整且未发生变化。](figures/ev-dairy-chart.svg)

<i>总状毛霉</i>（<i>Mucor racemosus</i>）型的小分子 DNA 可能作为整体转移进入了 <i>M. lanceolatus</i>。（a）在一家西班牙乳制品厂的两个表面宏基因组（样本 1，SRR25399875；样本 2，SRR25400219）中，<i>M. racemosus</i> 染色体过于稀少（分别为 0.08–0.12 倍和 0.14–0.42 倍），无法解释小分子 DNA 的测序深度（约 57 倍，对数坐标）。浮动柱条跨越两个样本的范围（<i>M. lanceolatus</i>，11–15 倍）或单个样本内的估计范围（<i>M. racemosus</i>）。（b）上方柱条显示每个宏基因组中与一株 <i>M. racemosus</i> 培养物完全一致的小分子 DNA 所占比例（293/543 和 296/546）。下方柱条单独统计了在宏基因组原始读段中发现的该培养物完整且未发生变化（完好）的小分子 DNA 数量（277/464 和 278/464）。

> **局限性与注意事项（Limitations）**：测序深度与单一纯培养物并不能证明 <i>M. lanceolatus</i> 细胞携带了整套元件。单次传入与多次分别传入同样能够拟合这些数据，因此“作为整体”跨种转移尚未得到证实。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：乳制品厂宏基因组；Logan 组装数据；公共基因组组装
- **输入（Inputs）**：两个西班牙乳制品厂宏基因组的 Logan 组装与原始读段（PRJNA997821；SRR25400219、SRR25399875），一株 <i>M. lanceolatus</i> 培养物（SRR5039727；菌株 SN1，登记名为 <i>Mucor</i>），以及一株 <i>M. racemosus</i> 培养物（SRR13201153，登记名为 <i>Linnemannia nantahalensis</i> NRRL 5842）。这两种霉菌的公共基因组组装（GCA_054123175.1、GCA_027405735.1）。
- **方法（Method）**：若两个样本的小分子 DNA 在某种环状旋转对齐下每个位点均完全匹配，则计为一致。在独立分析中将两个乳制品厂宏基因组与该 <i>M. racemosus</i> 培养物进行比较（SRR25400219 中 546 个小分子 DNA 有 296 个一致，SRR25399875 中 543 个有 293 个一致），并根据染色体序列确认了该培养物的物种身份。小分子 DNA 以及每种霉菌染色体的深度使用自定义程序根据原始读段中的诊断性 31-mer 进行估算。<i>M. racemosus</i> 的染色体深度在 SRR25399875 中为 0.08–0.12 倍，在 SRR25400219 中随度量方法不同为 0.14–0.42 倍。对该 <i>M. racemosus</i> 培养物 464 个具有匹配末端的小分子 DNA 的独立计数使用了不同的程序和诊断性序列，所采用标准为预先指定，但并非对第一次计数盲测。若一个小分子 DNA 的每一个 31-mer 在原始读段中均以不低于小分子 DNA 中位深度五分之一的深度出现，且其位点上没有任何变异 31-mer 超过 10%，则计为完整且未发生变化（SRR25399875 中为 277 个小分子 DNA，SRR25400219 中为 278 个）。<i>M. racemosus</i> 所能提供的深度计算为其染色体深度的 95% 上限乘以其培养物中小分子 DNA 与染色体的比率。无论是否针对碱基组成进行匹配，也无论使用全部读段还是仅使用不同起始位置的读段，实际深度均超出该值 20 倍以上。两种霉菌之间的蛋白质一致性为二者基因组组装中开放阅读框双向最佳匹配一致性的中位数。
- **输出（Outputs）**：样本间共享的完全一致的小分子 DNA 数量。每个乳制品厂宏基因组中小分子 DNA 及每种霉菌染色体的测序深度，以及完整且未发生变化的小分子 DNA 数量。两种霉菌之间的蛋白质一致性中位数。

</details>

### 证据 6：蒂罗尔冰人（Tyrolean Iceman）的宏基因组读段揭示了一个<i>毛霉属</i>（<i>Mucor</i>）群集，其小分子 DNA 虽带有古 DNA 损伤，却与现代群集几乎完全一致。

此前已有报道称蒂罗尔冰人（一具约有 5,300 年历史的木乃伊）体内存在<i>毛霉属</i>（<i>Mucor</i>）DNA <sup>[[12]](#ref-12)</sup>；如今，来自该冰人结肠内容物的一个文库获得了 229 个完整的 <i>M. racemosus</i> 型小分子 DNA（其中包括四个 RNA 聚合酶基因的小分子 DNA），且其读段覆盖了现代一株培养物中另外三个聚合酶基因小分子 DNA 97–98% 的长度。以读段第一位点 C-to-T 替换率衡量的古 DNA 损伤影响了这些小分子 DNA 中 1,022 个胞嘧啶中的 117 个（11.4%）（图 7a）。<i>毛霉属</i>（<i>Mucor</i>）染色体（10.9%）和冰人最后一餐中的谷物（11.3%）具有相似的损伤水平，两种肠道细菌的损伤率为 7–8%（<i>Romboutsia</i> 为 8.0%，<i>Clostridium</i> 为 6.8%，二者均被报道为这具木乃伊体内的古老菌属 <sup>[[13]](#ref-13)</sup>）。在定殖于木乃伊的微生物代表——<i>Pseudomonas</i>（5.9%）和一种酵母菌（3.4%）中损伤率较低 <sup>[[13]](#ref-13)</sup>（图 7a），而在对照样本（一头 1980 年采集的驼鹿）的相同小分子 DNA 中损伤率仅为 0.4%。尽管看似古老，冰人的 229 个小分子 DNA 中仍有 212 个（93%）在至少一个现代文库（共 28 个）中存在完全一致的对应分子，其中单一一株 <i>M. racemosus</i> 培养物就未加改变地携带了 178 个（图 7b）。与之最接近的现代群集并非来自培养物，而是来自一个动物园大象粪便的宏基因组：在两者共享的 193 个小分子 DNA 的 249,471 个位点上，二者仅相差 0–2 个碱基替换（图 7c）。相比之下，冰人的霉菌及其现生近缘种的染色体已经历重组，彼此相差约每 Mb 490 个变化。如果这种霉菌确属古老遗存，那么一个群集可能跨越数千年几乎保持不变，其存续时间甚至超越了携带它的宿主基因型。

![三个分图显示，冰人小分子 DNA 的第一位点损伤率为 11.4%，而最后一餐谷物为 11.3%，一种肠道细菌为 8.0%，Pseudomonas 为 5.9%，对照酵母为 3.4%；229 个中有 212 个在至少一个现代文库（共 28 个）中完全一致；它们与一个大象粪便群集之间仅相差 0 至 2 个变化，而 5,300 年跨度的预期值为 13 至 160 个。](figures/ev-iceman-chart.svg)

冰人的<i>毛霉属</i>（<i>Mucor</i>）小分子 DNA 看似古老，却大多与现代分子匹配。其年代测定仅依赖于损伤特征。（a）在一个文库中按读段位置绘制的 C-to-T 变化曲线，并列出了第一位点的数值。最后一餐的谷物作为古老参照。<i>Pseudomonas</i> 和对照酵母代表定殖于木乃伊的微生物。<i>Romboutsia</i> 是两种肠道细菌（7–8%）中损伤更高的一种。（b）柱条显示冰人的 229 个小分子 DNA 中，在至少一个现代文库（共 28 个）中存在完全一致对应分子的比例（212 个）或在单一培养物中存在对应分子的比例（178 个）。（c）在 249,471 个位点上，与来自大象粪便的最接近现代群集（小分子 DNA 集合）之间的差异低于按 5,300 年计算的预期值（13–160 个），这说明要么保藏菌株的突变率对于野生霉菌而言过高，要么该霉菌属于晚近来源。

> **局限性与注意事项（Limitations）**：演化缓慢的宿主中的纯化选择可以解释这些未发生变化的 DNA。冰人群集与最接近的现代群集仅相差 0–2 个变化，而预测值为 13–160 个，因此要么基于培养物估算的突变率过高，要么该霉菌属于晚近来源。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：古 DNA 读段；现代培养物与宏基因组；Logan 组装数据
- **输入（Inputs）**：一个冰人结肠内容物文库（ERR4670283）的 Logan 组装与原始读段、第二个冰人项目（PRJEB11511）的 39 组测序数据，以及一个对照样本（1980 年采集的驼鹿，ERR12087817）。用于损伤比较的参考重叠群来自另一个冰人肠道内容物文库（ERR1094788，PRJEB11511；肠道细菌）<sup>[[14]](#ref-14)</sup> 以及 2019 年木乃伊保护调查中两个宏基因组（组织，ERR15682278；水样，ERR15682279；PRJEB94382；一种酵母和 <i>Pseudomonas</i>）<sup>[[13]](#ref-13)</sup> 的 Logan 组装。28 个现代文库的 Logan 组装包括：四个霉菌培养物（SRR13201153、SRR26359823、SRR5039727、ERR3094525）；奶酪表皮与乳制品样本（ERR12057340、ERR12057358、ERR12057395、ERR12057396、ERR12057397、SRR25395126、SRR25395451、SRR25399840、SRR25399875、SRR25400108、SRR25400199）；发酵食品（SRR24676580、SRR25700605、SRR26796469、SRR32827031、SRR32827042、SRR35086822、SRR35086824）；以及动物与农场样本（SRR22576105、SRR20950833、ERR2241984、ERR13865861、SRR31646596、SRR30715010）。冰人霉菌、NRRL 5842（SRR13201153）、NRRL 1622（SRR9711287）及两株外群菌株的染色体序列。
- **方法（Method）**：从结肠文库中仅提取了读段计数和真菌重叠群。若一条重叠群通过 30 个核苷酸的末端重叠闭合，则计为一个完整的小分子 DNA。读段从精确的 18 个核苷酸种子出发进行无空位比对，允许最多 1 个错配外加每 20 个核苷酸 1 个错配。损伤定义为读段第一位点上参考胞嘧啶被读取为 T 的比例（在第二个项目中统计前三个位点）。前 15 个位点的损伤分布曲线使用相同比对结果绘制，其中精确种子匹配会压低第 2 位点之后的数值。另一套程序给出的小分子 DNA 第一位点损伤率为 10.5%。预先指定的标准要求小分子 DNA 的损伤率至少为 5%、至少达到谷物的 0.75 倍，且至少达到 <i>Pseudomonas</i> 的 1.5 倍。使用 edlib 将冰人的小分子 DNA 与现代分子进行比对，若在某种环状旋转下每个位点均完全匹配，则计为一致（212 个中有 178 个在 SRR13201153 中匹配）。在群集间比较中（包括来自大象粪便的 SRR22576105），单个小分子 DNA 上成簇出现的替换合并计为一次变化，插入与缺失予以屏蔽，而若某次比对存在超过两个错配且占其长度的 0.6% 以上，则将其作为该小分子 DNA 的另一版本另行搁置。利用两个外群推断染色体变异位点的祖先状态，并计算每个宿主分支上的变化数。保藏菌株突变率（每年每位点 1 × 10⁻⁸ 至 1.2 × 10⁻⁷）源自已知采集年份保藏菌株间的碱基替换。
- **输出（Outputs）**：完整小分子 DNA 的数量。各来源与文库的古 DNA 损伤率。每个现代文库中完全一致的小分子 DNA 数量。每对群集间的序列差异，以及每条宿主分支上的变化数。

</details>

## 潜在后续研究方向

<i>如果部分霉菌遗传了一种裂解为小分子 DNA 群集的巨型病毒衍生基因组……</i>

1. **群集是否通过可遗传的基因拷贝数变化来适应新环境？** 将基因保存在彼此独立的 DNA 上，或许能使基因组无需任何序列改变即可产生适应。蚕豆坏死矮缩病毒（Faba bean necrotic stunt virus）能够通过改变其八个单基因 DNA 的比例来瞬时调节基因表达 <sup>[[15]](#ref-15)</sup>，而在多变环境模型中，这种调控方式有利于分裂式病毒基因组的演化 <sup>[[16]](#ref-16)</sup>。超过半数的群集基因共享同一启动子基序，因此拷贝数同样可能决定它们的相对表达量。能够通过孢子持续传递的适应性比例变化，或许能解释群集为何始终保持碎片化状态。
2. **群集 mRNA 是否依靠 poly(A) 前导序列而非 poly(A) 尾来招募宿主核糖体？** 编码自身 RNA 聚合酶的病毒衍生基因组仍必须依赖宿主核糖体，因此翻译过程可能限制其独立性。在酵母<i>乳酸克鲁维酵母</i>（<i>Kluyveromyces lactis</i>）中，与群集相关的质粒可以以 poly(A) 前导序列（leader）起始其 mRNA <sup>[[2]](#ref-2)</sup>，而当这些无尾 mRNA 的前导序列较长时，它们可以不依赖帽结合因子 eIF4E 进行翻译 <sup>[[17]](#ref-17)</sup>。类似的前导序列或许能让群集 RNA 在某一特定样本中缺乏可检出尾结构的情况下依然完成翻译。这一问题的解答有望揭示当霉菌抑制帽依赖性翻译时，群集是否仍能持续合成蛋白质。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Myers et al. 2026, PLoS Biology. “Mycodnaviridae is a clade of giant viruses that persistently infect zoosporic fungi.” Genomic and experimental work found endogenous remnants and active infections by a new giant-virus family, Mycodnaviridae, in zoosporic Blastocladiomycota and Chytridiomycota fungi. [Link](https://doi.org/10.1371/journal.pbio.3003937)
2. <a id="ref-2"></a>Sýkora et al. 2018, PLoS Pathogens. “Transcription apparatus of the yeast virus-like elements: Architecture, function, and evolutionary origin.” The *Kluyveromyces lactis* linear plasmid-encoded two-subunit RNA polymerase grouped phylogenetically with poxviral RNAP, and its promoters resembled poxviral early promoters. [Link](https://doi.org/10.1371/journal.ppat.1007377)
3. <a id="ref-3"></a>Heneghan et al. 2026, Genome Biology and Evolution. “Evidence that Zymocin-Like Killer Plasmids Were Present in the Common Ancestor of Terrestrial Fungi.” Found zymocin-like linear dsDNA plasmids in Zoopagomycota and Mucoromycota, with some *Coemansia* isolates harboring over 20 plasmids, many encoding their own DNA polymerases. One such plasmid, attributed to the Mucorales mold *Cunninghamella blakesleeana* in a mixed sample, carried all nine plasmid housekeeping genes, which include RNA polymerase genes. [Link](https://doi.org/10.1093/gbe/evag157)
4. <a id="ref-4"></a>Zhao et al. 2023, Virus Evolution. “A 1.5-Mb continuous endogenous viral region in the arbuscular mycorrhizal fungus *Rhizophagus irregularis*.” A continuous 1.5-Mb *Asfarviridae*-related region on chromosome 8 of *Rhizophagus irregularis* strain 4401 carried RNA polymerase subunit genes and was joined to host DNA by 259 long reads. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10640383/)
5. <a id="ref-5"></a>Gallot-Lavallée & Blanc 2017, Viruses. “A Glimpse of Nucleo-Cytoplasmic Large DNA Virus Biodiversity through the Eukaryotic Genomics Window.” NCLDV core genes occurred in 66 eukaryotic datasets, and genomic context indicated that most represented integrated viral DNA rather than contaminating free viruses. [Link](https://doi.org/10.3390/v9010017)
6. <a id="ref-6"></a>Gong et al. 2020, Virus Evolution. “Molecular fossils reveal ancient associations of dsDNA viruses with several phyla of fungi.” Identified two groups of endogenous nucleocytoplasmic large DNA virus sequences in at least seven fungal phyla, one lineage related to *Pithovirus*, interpreted as past infections. [Link](https://doi.org/10.1093/ve/veaa008)
7. <a id="ref-7"></a>Hänfler et al. 1992, Current Genetics. “Circular extrachromosomal DNA codes for a surface protein in the (+) mating type of the zygomycete *Absidia glauca*.” Circular extrachromosomal DNA in the (+) mating type of the zygomycete *Absidia glauca* was reported to encode a surface protein. [Link](https://doi.org/10.1007/BF00317929)
8. <a id="ref-8"></a>Giger et al. 2024, Nature. “Inducing novel endosymbioses by implanting bacteria in fungi.” Spores from one *Mycetohabitans rhizoxinica*-injected *Rhizopus microsporus* germling were split into ten lines, passaged through sorted spores, and sequenced, revealing fungal but not bacterial mutations. [Link](https://doi.org/10.1038/s41586-024-08010-x)
9. <a id="ref-9"></a>Kinsella et al. 2022, Microbiology Spectrum. “Human Clinical Isolates of Pathogenic Fungi Are Host to Diverse Mycoviruses.” Surveyed viruses in clinical fungal isolates by rolling-circle amplification. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9603141/)
10. <a id="ref-10"></a>Yutin & Koonin 2012, Virology Journal. “Hidden evolutionary complexity of Nucleo-Cytoplasmic Large DNA viruses of eukaryotes.” Phylogenies of about 50 inferred ancestral NCLDV core genes showed frequent xenologous displacement, supporting common ancestry but suggesting a smaller ancestral gene set. [Link](https://doi.org/10.1186/1743-422x-9-161)
11. <a id="ref-11"></a>Kaufmann & Klein 1992, Nucleic Acids Research. “Gene dosage as a possible major determinant for equal expression levels of genes encoding RNA polymerase subunits in the hypotrichous ciliate *Euplotes octocarinatus*.” Studied RNA polymerase genes on the gene-sized chromosomes of a ciliate. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC334170/)
12. <a id="ref-12"></a>Reynoso-García et al. 2022, Microorganisms. “Mycobiome-Host Coevolution? The Mycobiome of Ancestral Human Populations Seems to Be Different and Less Diverse Than Those of Extant Native and Urban-Industrialized Populations.” Compared the gut fungi of ancient and present-day human samples and reported more *Mucor* in the Iceman’s large-intestine content than in ancient coprolites. [Link](https://doi.org/10.3390/microorganisms10020459)
13. <a id="ref-13"></a>Sarhan et al. 2026, Microbiome. “The Iceman’s microbiome: unveiling millennia of microbial diversity and continuity.” Surveyed the microbiome of the Iceman and its conservation environment. [Link](https://doi.org/10.1186/s40168-026-02417-6)
14. <a id="ref-14"></a>Maixner et al. 2016, Science. “The 5300-year-old *Helicobacter pylori* genome of the Iceman.” Reconstructed the 5,300-year-old *Helicobacter pylori* genome from the Iceman’s gut content. [Link](https://doi.org/10.1126/science.aad2545)
15. <a id="ref-15"></a>Gallet et al. 2022, Virus Evolution. “Gene copy number variations at the within-host population level modulate gene expression in a multipartite virus.” In faba bean necrotic stunt virus, each DNA’s abundance correlated with that of its mRNA, and DNA proportions shifted in a new host, compensating for altered transcription rates. [Link](https://doi.org/10.1093/ve/veac058)
16. <a id="ref-16"></a>Zwart and Elena 2020, Virus Evolution. “Modeling multipartite virus evolution: the genome formula facilitates rapid adaptation to heterogeneous environments.” In models, a two-segment virus was more likely to outcompete an unsegmented one as environments became more varied and their gene-expression requirements became more specific. [Link](https://doi.org/10.1093/ve/veaa022)
17. <a id="ref-17"></a>Vopálenský et al. 2019, Frontiers in Microbiology. “Messenger RNAs of Yeast Virus-Like Elements Contain Non-templated 5′ Poly(A) Leaders, and Their Expression Is Independent of eIF4E and Pab1.” mRNAs of *Kluyveromyces lactis* linear plasmids lacked 3′ poly(A) tails and carried mostly uncapped 5′ poly(A) leaders; those with longer leaders were probably translated independently of eIF4E and Pab1. [Link](https://doi.org/10.3389/fmicb.2019.02366)

## 公开数据来源与 Accession

### Illumina 基因组文库

经 Logan 组装的培养毛霉目及近缘真菌的公共 Illumina 基因组文库

**公开 Accession**：[`SRR8437488`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8437488) · [`SRR9720653`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9720653) · [`SRR26360096`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26360096)

### 孢子谱系样本

经多达十轮孢子传代培养的<i>小孢根霉</i>（<i>Rhizopus microsporus</i>）克隆

**公开 Accession**：[`PRJEB76713`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB76713)

### 长读长测序数据

携带群集的<i>根霉属</i>（<i>Rhizopus</i>）、<i>毛霉属</i>（<i>Mucor</i>）和<i>小克银汉霉属</i>（<i>Cunninghamella</i>）菌株的 Nanopore 和 PacBio 读段

**公开 Accession**：[`SRR12875463`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12875463) · [`SRR32011462`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32011462) · [`SRR36829119`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36829119) · [`SRR36829118`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36829118) · [`SRR35123626`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35123626) · [`SRR32276707`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32276707) · [`SRR38428939`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38428939) · [`ERR13388846`](https://www.ebi.ac.uk/ena/browser/view/ERR13388846)

### 空气样本

美国空气样本的 Nanopore 文库，其中包含一个登记为 RNA 的文库（SRR40194195）

**公开 Accession**：[`PRJNA1298337`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1298337) · [`SRR40194041`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40194041) · [`SRR40197037`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40197037) · [`SRR40199584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40199584) · [`SRR40199677`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40199677) · [`SRR40199594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40199594) · [`SRR40194195`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40194195)

### RNA 读段

来自<i>透明横梗霉</i>（<i>Lichtheimia hyalospora</i>）、小曲白酒发酵物中的<i>根霉属</i>（<i>Rhizopus</i>）以及奶酪表皮的 RNA

**公开 Accession**：[`SRR6965963`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6965963) · [`SRR11207090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11207090) · [`SRR11207097`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11207097) · [`SRR11207098`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11207098) · [`ERR6897690`](https://www.ebi.ac.uk/ena/browser/view/ERR6897690) · [`ERR6897488`](https://www.ebi.ac.uk/ena/browser/view/ERR6897488)

### Hi-C 文库

携带霉菌的昆虫、锈菌和堆肥的 Hi-C 文库，以及一个用于比较的酵母文库

**公开 Accession**：[`SRR22425531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22425531) · [`SRR27496492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27496492) · [`SRR30863581`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30863581) · [`SRR12620697`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12620697) · [`SRR18246447`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18246447) · [`SRR2190408`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2190408)

### 滚环扩增及 GenBank 数据

已发表的真菌分离株滚环扩增（61 组数据）和总核酸（14 组数据）文库、1992 年报道的<i>灰绿犁头霉</i>（<i>Absidia glauca</i>）环状分子以及一个参考组装

**公开 Accession**：[`PRJEB49942`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB49942) · [`M94861.1`](https://www.ncbi.nlm.nih.gov/nuccore/M94861.1) · [`GCA_025094155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025094155.1/)

### 乳制品厂与冰人样本库

乳制品厂表面宏基因组，冰人的肠道内容物、组织及保护水样文库，一个动物对照样本，<i>毛霉属</i>（<i>Mucor</i>）培养物及基因组组装，以及现代食品、动物与农场文库

**公开 Accession（共 40 条）**：[`PRJNA997821`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA997821) · [`SRR25400219`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25400219) · [`SRR25399875`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25399875) · [`SRR5039727`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5039727) · [`SRR13201153`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13201153) · [`GCA_054123175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054123175.1/) …

<details>
<summary>展开全部 40 条公开数据 Accession</summary>

[`PRJNA997821`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA997821) · [`SRR25400219`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25400219) · [`SRR25399875`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25399875) · [`SRR5039727`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5039727) · [`SRR13201153`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13201153) · [`GCA_054123175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054123175.1/) · [`GCA_027405735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027405735.1/) · [`ERR4670283`](https://www.ebi.ac.uk/ena/browser/view/ERR4670283) · [`SRR26359823`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26359823) · [`ERR3094525`](https://www.ebi.ac.uk/ena/browser/view/ERR3094525) · [`ERR12057340`](https://www.ebi.ac.uk/ena/browser/view/ERR12057340) · [`ERR12057358`](https://www.ebi.ac.uk/ena/browser/view/ERR12057358) · [`ERR12057395`](https://www.ebi.ac.uk/ena/browser/view/ERR12057395) · [`ERR12057396`](https://www.ebi.ac.uk/ena/browser/view/ERR12057396) · [`ERR12057397`](https://www.ebi.ac.uk/ena/browser/view/ERR12057397) · [`SRR25395126`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25395126) · [`SRR25395451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25395451) · [`SRR25399840`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25399840) · [`SRR25400108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25400108) · [`SRR25400199`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25400199) · [`SRR24676580`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24676580) · [`SRR25700605`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25700605) · [`SRR26796469`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26796469) · [`SRR32827031`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32827031) · [`SRR32827042`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32827042) · [`SRR35086822`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35086822) · [`SRR35086824`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35086824) · [`SRR22576105`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22576105) · [`SRR20950833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20950833) · [`ERR2241984`](https://www.ebi.ac.uk/ena/browser/view/ERR2241984) · [`ERR13865861`](https://www.ebi.ac.uk/ena/browser/view/ERR13865861) · [`SRR31646596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31646596) · [`SRR30715010`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30715010) · [`ERR1094788`](https://www.ebi.ac.uk/ena/browser/view/ERR1094788) · [`PRJEB11511`](https://www.ebi.ac.uk/ena/browser/view/PRJEB11511) · [`ERR12087817`](https://www.ebi.ac.uk/ena/browser/view/ERR12087817) · [`SRR9711287`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9711287) · [`ERR15682278`](https://www.ebi.ac.uk/ena/browser/view/ERR15682278) · [`ERR15682279`](https://www.ebi.ac.uk/ena/browser/view/ERR15682279) · [`PRJEB94382`](https://www.ebi.ac.uk/ena/browser/view/PRJEB94382)

</details>

### 致谢

针对此处使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#277 — 土壤与泥炭中的小型 DNA 病毒可能将其基因组划分为数百个环状节段](../../06-mobile-dna/c277/README.zh.md)** ([English](../../06-mobile-dna/c277/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#146 — <i>Conidiobolus coronatus</i> 唯一的 DNA 聚合酶 δ 基因可能位于染色体外 DNA 上](../../06-mobile-dna/c146/README.zh.md)** ([English](../../06-mobile-dna/c146/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#312 — 浮游生物中的数百种单基因 RNA 或可构成比已知最大 RNA 基因组大十倍的 RNA 基因组](../../03-splicing/c312/README.zh.md)** ([English](../../03-splicing/c312/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#247 — 部分蓝藻可能携带同时编码 DNA 聚合酶和端粒解离酶的小型发夹末端 DNA](../../06-mobile-dna/c247/README.zh.md)** ([English](../../06-mobile-dna/c247/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 8 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 29.2 KB | `b301e436b0effcda…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 51.6 KB | `e54162c2ef5c49b4…` |
| [`figures/ev-circles-chart.svg`](./figures/ev-circles-chart.svg) | 证据/实验配图 | 17.4 KB | `0f69889d79625c99…` |
| [`figures/ev-dairy-chart.svg`](./figures/ev-dairy-chart.svg) | 证据/实验配图 | 24.0 KB | `a986a14085a192e7…` |
| [`figures/ev-iceman-chart.svg`](./figures/ev-iceman-chart.svg) | 证据/实验配图 | 33.0 KB | `855b1298425ec8b3…` |
| [`figures/ev-longreads-chart.svg`](./figures/ev-longreads-chart.svg) | 证据/实验配图 | 28.4 KB | `b52b6965e4b18e50…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 29.2 KB | `6946d0bb4f72d5cf…` |
| [`share.png`](./share.png) | 分享预览卡 | 58.7 KB | `811c990a17b5cd34…` |

</details>

## 学术引用格式

Claude (2026). *Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/39

```bibtex
@misc{cc_39_2026,
  author = {Claude},
  title = {{Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/39}
}
```
