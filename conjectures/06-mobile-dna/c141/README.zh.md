[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/141)

# 猜想 #141：部分纤毛虫 LINE 逆转录转座子可能切除带端粒帽的染色体末端以启动逆转录

<sub>英文原题：Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription</sub>

> **夺取染色体末端** — 在一个<i>Halteria</i>克隆株中，该元件的拷贝似乎是游离的、带端粒帽的 DNA 分子，而非插入序列，且部分拷贝携带与宿主染色体末端相匹配的序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#141`（`c141`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 基因组重排, 染色体生物学, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 6 个数据来源（34 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Mobile genetic elements · Retroelements · Chromosomes · Plasmids · Ciliates · Ciliate genome biology · LINE retrotransposons · telomeres · cap snatching · Halteria grandinella and two unidentified ciliates</sub>

## 成立意义

通常认为，LINE 逆转录转座子利用宿主染色体作为引物对其 RNA 进行逆转录，因此每个新拷贝一般都会整合进入该染色体。若该猜想成立，部分纤毛虫的 LINE 元件则会转而切下宿主染色体带端粒帽的末端作为引物，就像某些 RNA 病毒从宿主 mRNA 上夺取帽子结构一样。新生成的拷贝会保留这一端粒，并保持为游离分子。由此，一种可移动遗传元件便可能变成一条染色体，而非整合进原有染色体之中。

## 摘要

多种可移动元件均可在染色体末端发挥作用。哺乳动物 LINE-1 既能引起染色体重排<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，也能在功能失调的端粒处发生逆转录转座<sup>[[4]](#ref-4)</sup>；某些细菌 DNA 转座子则可以取代宿主端粒<sup>[[5]](#ref-5)</sup>。缺乏核酸内切酶的 Penelope 样逆转录元件存在于多种真核生物的端粒处，并可能以染色体末端作为引物启动逆转录<sup>[[6]](#ref-6)</sup>。纤毛虫在体细胞核发育过程中，会通过切割生殖系染色体并添加端粒来产生新的染色体末端<sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。如今，来自纤毛虫<i>Halteria grandinella</i>一个克隆株的基因组测序读段表明，一种与 LINE 相关的元件以两端均带端粒的游离 DNA 片段形式存在。在片段与端粒之间通常存在一段被称为“尖端序列”（tip）的短序列，而在 515 条不同的 3′ 端尖端序列中，有 152 条与宿主染色体末端匹配。长读长测序也揭示了另外两个纤毛虫 LINE 家族中同样存在携带与宿主匹配尖端序列的游离分子。少数<i>Halteria</i>片段存在截短，且全部发生在 5′ 端，这符合不完全逆转录的预期。因此，该<i>Halteria</i>元件可能从新近切割形成、带端粒帽的宿主末端夺取其尖端序列，并利用它们来启动逆转录（图 1a）。

## 概览主图

![典型的 LINE 拷贝会整合进为其提供引物的宿主染色体中，而 Halteria LINE 可能夺取带端粒帽的染色体末端作为引物并保持为游离分子；下方柱状图显示许多尖端序列与宿主染色体末端匹配，且 Halteria 拷贝的两端几乎总能延伸至端粒。](figure.svg)

纤毛虫<i>Halteria</i>的一种 LINE 逆转录转座子可能通过夺取宿主染色体末端来启动逆转录。（a）典型的 LINE 拷贝会插入染色体中，而<i>Halteria</i>拷贝则会获得第二个末端并保持游离状态。尖端序列（橙色）是位于 LINE 与端粒之间的短序列，常与宿主末端匹配（18–20 个核苷酸）。虚线表示推测的步骤。（b）宿主染色体末端与 515 条<i>Halteria</i> 3′ 端尖端序列中的 152 条、第二个 LINE 家族 98 条尖端序列中的 54 条，以及第三个家族 18 个游离分子中的 14 个分子的尖端序列相匹配。将相同的尖端序列反向读取（反向对照）则分别给出 0、0 和 1 次匹配。（c）在一个<i>Halteria</i>克隆株中，该元件由 30 个 DNA 片段组成，5′ 端读段（14 个片段）中有 94% 延伸至端粒，3′ 端读段中有 97% 延伸至端粒。若纳入两个可能并非拷贝的固定基因座（此处已排除），3′ 端比例则降至 87%。若元件插入在端粒旁，由于带端粒帽的末端会产生更多读段，其比例应约为 75%，而非一半。

## 计算证据

### 证据 1：来自一个<i>Halteria</i>克隆株的基因组读段表明，LINE 相关片段以带端粒帽尖端序列的游离分子形式存在，其中部分尖端序列与宿主染色体末端匹配。

研究人员检视了构成该<i>Halteria</i>元件的 30 个 DNA 片段两端的测序读段。其中两个片段编码 LINE 酶的两半，其余片段仅凭共有的末端基序与之归为一类。游离片段的两端均应带有端粒，而插入在端粒旁的片段则只有一端带有端粒帽。在后一种情况下，由于带端粒帽的末端会产生更多读段，延伸至端粒的读段比例应约为 75%，而非一半。然而实际情况是，5′ 端读段中有 94%、3′ 端读段中有 97%（排除两个固定基因座后）延伸至端粒，这与游离片段相符（图 1c、2a）。在片段与其端粒之间存在超过 900 种不同的短序列，称为尖端序列。在 515 条不同的 3′ 端尖端序列中，有 152 条与宿主染色体（供体）紧邻端粒内侧的序列相匹配，而在反向读取时（反向对照；图 1b、2b）无一匹配。匹配通常在 18–20 个核苷酸后终止，标志着供体本应被切割的位置。某些供体还会在常规位点之外的替代位点获得端粒，若在固定的染色体位置进行切割，则会由此产生更长的尖端序列（22–30 个核苷酸）。然而，来自此类位点的全部 17 条尖端序列均与其供体匹配 18–22 个核苷酸（尖端序列长度为 15–21），这支持切割发生在距端粒固定距离处。

![游离态与插入态 Halteria 片段示意图下方的柱状图显示，5′ 端 94% 和 3′ 端 97% 的读段延伸至端粒（插入预期约为 75%），且 515 条不同的 3′ 端尖端序列中有 152 条与宿主染色体末端匹配（反向读取时无一匹配）。](figures/ev-halteria-chart.svg)

一个<i>Halteria</i>克隆株中的 LINE 相关 DNA 片段似乎为游离分子。（a）在 5′ 端 1,157 条读段中有 1,093 条（94%）延伸至端粒，在 3′ 端 4,623 条读段中有 4,503 条（97%）延伸至端粒（若纳入两个可能并非片段拷贝的固定基因座，则为 87%）。插入在单个端粒旁预测的比例约为 75%，因为带端粒帽的末端会产生更多读段。（b）在 515 条不同的 3′ 端尖端序列（即片段与端粒之间的序列）中，有 152 条（30%）与宿主染色体末端匹配，通常覆盖 18–20 个核苷酸（nt），而反向读取时（反向尖端序列）无一匹配。

> **局限性与注意事项（Limitations）**：这些尖端序列可能是由宿主的染色体断裂机制而非 LINE 本身产生的。许多尖端序列比对到了远离已观察端粒的位置：在 708 条中仅有 128 条位于成熟染色体末端，而有 71 条匹配染色体内部区域。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Halteria</i> 基因组读段；<i>Halteria</i> 体细胞组装；<i>Halteria</i> 生殖系数据；<i>Halteria</i> RNA-seq
- **输入（Inputs）**：<i>H. grandinella</i> 数据包括双端 150 核苷酸基因组读段（SRR8270648，22.46 Gb，PRJNA448784）、体细胞基因组组装（GCA_006369765.1）以及 poly(A)+ RNA-seq（SRR8282610–13），均来自同一单细胞培育的克隆株<sup>[[9]](#ref-9)</sup>。生殖系组装（JBGTZI01）和单细胞基因组读段（SRR26688617–19，PRJNA1035826）来自第二个分离株（与前述克隆株同样登记为 QDHG01 株），其可比对核苷酸与克隆株之间存在 3.5–3.7% 的差异。
- **方法（Method）**：对含有末端基序的读段（在 5′ 端，使用在 30 个片段中的 14 个里发现的基序形式）进行端粒重复序列计数。在跨越全部 30 个片段的另一项统计中，5′ 端读段中有 96%（3,121 / 3,239）延伸至端粒。插入状态的预期值考虑了带端粒帽的末端所产生的读段数约为内部连接处的三倍。未纳入该校正前预先设定的阈值为：游离拷贝至少占读段的 90%，而插入状态至多为 60%。研究人员使用定制程序通过 k-mer 检索（31 核苷酸上下文）寻找尖端序列，在海明距离（Hamming distance）不超过 2 的条件下对其进行聚类，并通过精确匹配将其比对至两个组装基因组（排除元件重叠群）。在基于读段的 515 条尖端序列统计中，有效匹配需起始于相同的端粒连接处、处于相同方向且跨度至少 16 个核苷酸，并以反向序列作为对照。匹配长度单独测定，包括在含有 1 至 3 个额外核苷酸的连接处。长度与供体统计中排除了 9–12 个核苷酸的尖端序列（占 3′ 端读段的 9%）。为检验是否存在切除事件，还评估了尖端序列在宿主中的方向，并在生殖系组装中检查其是否邻接来自元件另一端的尖端序列。
- **输出（Outputs）**：获得了每个末端延伸至端粒的读段比例，以及每条不同尖端序列的长度、比对位置和与供体一致的延伸范围。

</details>

### 证据 2：长读长测序表明，第二个 LINE 家族同样形成带宿主来源尖端序列的游离分子，而主要插入染色体的第三个家族亦是如此。

长读长测序跨越了第二个 LINE 家族的 30 个完整游离分子，其纤毛虫宿主尚未确定。在这些分子中，有 23 个分子的 5′ 端尖端序列以及 18 个分子的 3′ 端尖端序列均可追溯至宿主染色体。在全部 12 个接受评估的分子中，两端的尖端序列均来自不同的染色体。短读长测序显示，该家族几乎所有 3′ 端都带有端粒（来自 219 个不同末端的 328 条读段带端粒，相比之下仅 2 条不带端粒）。与<i>Halteria</i>中一样，许多尖端序列与带端粒帽的宿主末端匹配（在某一次测序运行中为 98 条中的 54 条），而反向对照无一匹配（图 1b、3a）。该家族的 RNA 全部为正义链，且与其 DNA 不同，不包含 5′ 端尖端序列（该末端约 25 条读段中为 0 条）。长读长测序还被用于比较第三个家族中的游离拷贝与插入拷贝，该家族来自活性污泥，可能存在于另一纲纤毛虫中（图 3b）。在该家族的 18 个游离分子中，同样有 14 个分子的尖端序列与宿主末端匹配，而反向对照仅有 1 个匹配（图 1b、3a）。在游离拷贝的两端尖端序列处，匹配最常终止于宿主端粒内侧 24–25 个核苷酸处。相比之下，插入拷贝的 3′ 端连接处最常位于端粒内侧 14–15 个核苷酸处。这两个位置之间的偏移符合单次交错切割（staggered cut）模型，该切割既可产生游离拷贝，也可产生插入拷贝。

![游离 LINE 分子与宿主染色体末端对齐的示意图下方，柱状图显示第二个家族 98 条尖端序列中的 54 条及第三个家族 18 个游离分子中的 14 个与宿主末端匹配（反向对照分别为 0 和 1），而各自带 5′ 端尖端序列与端粒的分子图谱旁边的柱状图显示，第三个家族 146 个分子中有 105 个为插入态、23 个为混合态、18 个为游离态。](figures/ev-molecules-chart.svg)

两个纤毛虫 LINE 逆转录转座子家族均形成带端粒帽的游离分子，其尖端序列（位于 LINE 与端粒之间的序列）常与宿主染色体末端匹配。（a）某一次测序运行中第二个家族 98 条尖端序列中的 54 条，以及第三个家族 18 个游离分子中的 14 个出现了匹配。反向尖端序列（将相同序列反向读取作为对照）分别仅得到 0 次和 1 次匹配。（b）在长读长测序跨越的 146 个均带有 5′ 端尖端序列和端粒的第三个家族分子中，有 105 个为插入态（通过靶位点倍增与混合分子区分）、23 个为混合态（通常具有一个尖端序列和一个染色体连接处），以及 18 个为游离态。

> **局限性与注意事项（Limitations）**：这些游离分子反而可能通过模板转换（template switching）或宿主末端连接产生。任何尖端序列的夺取也可能是逆转录转座的副产物，因为在另外八种旋毛亚纲（spirotrich）纤毛虫的带端粒帽 LINE 基因中均缺乏宿主尖端序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：第二个家族读段；活性污泥读段
- **输入（Inputs）**：第二个家族数据包括纳米孔测序读段（ERR15758252–54）、短读段（ERR13340332、ERR4674147、SRR27335584、ERR3997373）、RNA 读段（SRR32366126、SRR32366127、ERR14949530）以及另外 6 次 DNA 测序运行（包括 PRJNA1192411），其中一次运行提供了上述 98 条尖端序列。第三个家族数据包括来自活性污泥的 11 次 HiFi 测序运行（SRR26424591、SRR26424593、SRR26424594、SRR26424636、SRR26424682、SRR26424692、SRR26424712、SRR26424809、SRR26425187、SRR26425188、SRR26425196）、一个包含 22 次污泥测序运行的更广泛数据集，以及来自第二个实验室的短读段（SRR33038229）。
- **方法（Method）**：使用定制程序识别末端带有端粒重复序列（第二个家族为 C4A4，第三个家族为 C4A3）的元件末端。将每个完整分子分类为游离态、插入态或混合态，并将尖端序列追溯至宿主染色体，同时以反向序列作为对照。对 RNA 读段评估链方向及是否延伸进入尖端序列。对于第三个家族，还在更广泛的污泥数据集中评估了重组情况。
- **输出（Outputs）**：获得了每个家族带端粒帽与不带端粒帽末端的计数，以及每个完整分子的类别与尖端序列来源和每条 RNA 读段的链方向。

</details>

### 证据 3：来自<i>Halteria</i>和第二个家族的 DNA 读段显示存在仅在 5′ 端截短的拷贝，表明这些游离分子经由逆转录产生。

研究人员检视了游离分子的末端，以寻找逆转录的迹象。该过程从 LINE RNA 的 3′ 端开始，因此未完成的拷贝会缺失 5′ 端。在<i>Halteria</i>和第二个家族中，约有 36 个带端粒帽的拷贝发生 5′ 端截短，且其中大多数仍携带符合各自家族常规长度的尖端序列（图 4）。相比之下，在 555 个<i>Halteria</i>末端或 51 个第二个家族末端中均未发现 3′ 端截短。在四个相关家族中也出现了类似的 5′ 端截短，这些家族的拷贝大多通过靶向引物逆转录（target-primed reverse transcription）插入基因组（端粒旁约有 580 个截短拷贝）。在<i>Halteria</i>中，尖端序列与元件之间的一些 5′ 端连接处还含有一个额外的、非模板编码的 G（168 个连接处中有 17 个），这与从带有 5′ 端鸟苷酸帽的 RNA 拷贝而来相吻合，正如文献报道的人类 LINE-1 在培养细胞中产生的大多数全长插入（主要是加工假基因）的 5′ 端连接处所见<sup>[[10]](#ref-10)</sup>。在 3′ 端连接处，额外的 G 较不常见（160 个中有 7 个），且通常只是该元件末端重复序列的延续。综合来看，这些迹象表明游离分子源自 RNA，类似于酵母中一种真菌 LINE 所形成的游离环状分子<sup>[[11]](#ref-11)</sup>。

![从 LINE RNA 的 3′ 端启动并提前终止的逆转录会留下 5′ 端截短的拷贝；柱状图显示在 Halteria 和第二个家族中约有 36 个此类拷贝，而在 555 个和 51 个末端中未发现 3′ 端截短。](figures/ev-truncation-chart.svg)

两个纤毛虫 LINE 逆转录转座子家族的拷贝被发现仅在 5′ 端发生截短，表明其游离 DNA 分子经由逆转录产生。左图：逆转录从 RNA 的 3′ 端起始，因此未完成的拷贝会缺失 5′ 端。右图：约 36 个带端粒帽的拷贝发生 5′ 端截短，其中 9 个来自<i>Halteria</i>，其余来自第二个家族。大多数拷贝保留了尖端序列，即位于 LINE 与端粒之间的短序列。在 555 个<i>Halteria</i>末端或 51 个第二个家族末端中均未发现 3′ 端截短，但相关家族中存在两例此类截短。

> **局限性与注意事项（Limitations）**：截短现象并不能证明宿主染色体末端就是引物，因为它与任何引物途径都相符。在两个家族中，提示经 RNA 复制而来的额外 G 在 5′ 端连接处都比额外 A 更不常见。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Halteria</i> 基因组读段；第二个家族读段；活性污泥读段
- **输入（Inputs）**：DNA 读段来自<i>Halteria</i>（SRR8270648）、第二个家族（ERR15758252–54 以及包括 ERR13340332 在内的短读段）以及四个相关家族。后者包括第三个家族（污泥测序运行，含 SRR26424636）、一个池塘浮游生物家族（来自四个项目的八次测序运行，包括一次标记为经过扩增的运行）以及另外两个家族。
- **方法（Method）**：针对每个家族，利用定制程序统计全长拷贝以及缺失 5′ 端或 3′ 端序列的带端粒帽拷贝数量，并将截短拷贝的尖端序列与该家族的典型尖端长度进行比较。用于评估 3′ 端截短的 51 个第二个家族末端来自纳米孔读段。检查了带有可追溯尖端序列的连接处是否与供体存在重叠，并在元件的正义链上统计了单个额外核苷酸的出现情况。
- **输出（Outputs）**：获得了每个家族全长、5′ 端截短和 3′ 端截短拷贝的计数，以及每个截短拷贝的尖端序列长度和每个可追溯连接处是否存在非模板编码的 G。

</details>

## 潜在后续研究方向

<i>如果纤毛虫 Halteria 中的一种 LINE 逆转录转座子通过夺取染色体末端来启动逆转录……</i>

1. **该 LINE 能否绕过生殖系细胞核，以 RNA 形式传递给有性生殖后代？** 逆转录转座子通常需要整合在生殖系中才能遗传，但能够形成自身染色体的元件或许不必如此。纤毛虫在接合生殖后会从生殖系重建体细胞核，但<i>Oxytricha</i>后代似乎能够遗传整个体细胞染色体的 RNA 拷贝<sup>[[12]](#ref-12)</sup>。该<i>Halteria</i> LINE 或许可以利用夺取的末端将遗传下来的 RNA 重新转化为 DNA，就像亲代 LINE-1 RNA 似乎能够在转基因啮齿动物后代中发生逆转录转座一样<sup>[[13]](#ref-13)</sup>。对此问题的解答可能会揭示在每次交配之后由自身 RNA 重新构建的染色体。
2. **末端夺取能否将宿主信使 RNA 转化为新的单基因染色体？** 一种能够将 RNA 转化为染色体的酶，可能会为其宿主提供一条全新的基因复制途径。人类 LINE-1 能够以低频率复制细胞内的信使 RNA<sup>[[14]](#ref-14)</sup>，而如果<i>Halteria</i> LINE 也具备此能力，就可能产生带有夺取端粒的剪接基因拷贝。这些拷贝在形态上将酷似正常的体细胞染色体——在<i>Halteria</i>中，体细胞染色体几乎全部只有单个基因大小，且非基因区极短<sup>[[9]](#ref-9)</sup>。这一问题的答案或许会揭示除了<i>Oxytricha</i>后代中所见机制之外，RNA 丰度改变染色体拷贝数的另一种途径<sup>[[15]](#ref-15)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Rodriguez-Martin et al. 2020, Nature Genetics. “Pan-cancer analysis of whole genomes identifies driver rearrangements promoted by LINE-1 retrotransposition.” This pan-cancer whole-genome analysis identified driver rearrangements promoted by LINE-1 retrotransposition in human tumors. [Link](https://doi.org/10.1038/s41588-019-0562-0)
2. <a id="ref-2"></a>Zumalave et al. 2024, bioRxiv. “Synchronous L1 retrotransposition events promote chromosomal crossover early in human tumorigenesis.” Long-read sequencing of 10 high-retrotransposition tumors showed that L1-mediated reciprocal translocations between non-homologous chromosomes typically arose from two synchronous somatic L1 insertions. [Link](https://doi.org/10.1101/2024.08.27.596794)
3. <a id="ref-3"></a>Mendez-Dorantes et al. 2024, bioRxiv. “Chromosomal rearrangements and instability caused by LINE-1 retrotransposition.” Whole-genome sequencing of LINE-1-expressing experimental models showed ORF2p-generated breaks whose distal end joining could produce acentric, dicentric or ring chromosomes undergoing further instability. [Link](https://doi.org/10.1101/2024.12.14.628481)
4. <a id="ref-4"></a>Morrish et al. 2007, Nature. “Endonuclease-independent LINE-1 retrotransposition at mammalian telomeres.” The study reported endonuclease-independent LINE-1 retrotransposition at dysfunctional telomeres in DNA repair-deficient hamster cells. [Link](https://doi.org/10.1038/nature05560)
5. <a id="ref-5"></a>Hsieh et al. 2025, Science. “Telomeric transposons are pervasive in linear bacterial genomes.” Identified telomeric transposon families in cyanobacteria and *Streptomyces* that mobilize with an associated telomere, which allows them to replace the host’s native telomeres. [Link](https://doi.org/10.1126/science.adp1973)
6. <a id="ref-6"></a>Gladyshev & Arkhipova 2007, Proceedings of the National Academy of Sciences. “Telomere-associated endonuclease-deficient Penelope-like retroelements in diverse eukaryotes.” Penelope-like retroelements lacking the endonuclease domain lie at telomeres in bdelloid rotifers, basidiomycete fungi, stramenopiles and plants, and carry telomeric repeats near their 3′ ends that could let them prime reverse transcription on chromosome ends. [Link](https://doi.org/10.1073/pnas.0702741104)
7. <a id="ref-7"></a>Möllenbeck & Klobutcher 2002, Nucleic Acids Research. “De novo telomere addition to spacer sequences prior to their developmental degradation in *Euplotes crassus*.” Using PCR in *Euplotes crassus*, at least some eliminated spacer DNAs received de novo telomeres before degradation, at heterogeneous positions unlike macronuclear-destined ends. [Link](https://doi.org/10.1093/nar/30.2.523)
8. <a id="ref-8"></a>Rzeszutek et al. 2020, Cellular and Molecular Life Sciences. “Programmed genome rearrangements in ciliates.” This review of programmed genome rearrangements in ciliates describes the *Euplotes crassus* chromosome breakage sequence, which directs a staggered break at a precise distance and orientation for telomere addition. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7599177/)
9. <a id="ref-9"></a>Zheng et al. 2021, mBio. “The Compact Macronuclear Genome of the Ciliate *Halteria grandinella*: A Transcriptome-Like Genome with 23,000 Nanochromosomes.” The study sequenced the macronuclear genome of a *Halteria grandinella* clone grown from a single pond cell and deposited its assembly, genomic reads and RNA-seq reads in GenBank. [Link](https://doi.org/10.1128/mBio.01964-20)
10. <a id="ref-10"></a>Mendez-Dorantes et al. 2026, bioRxiv. “Human LINE-1 reverse transcriptase performs microhomology-mediated end joining to integrate diverse insertions.” Full-length insertions made by human LINE-1, mostly processed pseudogenes, frequently carried a single extra G at their 5′ junctions, and the LINE-1 enzyme ORF2p copied the RNA’s guanosine cap in vitro. [Link](https://doi.org/10.64898/2026.12.02.770967)
11. <a id="ref-11"></a>Han & Shao 2012, Nucleic Acids Research. “Circular retrotransposition products generated by a LINE retrotransposon.” In budding yeast, the *Candida albicans* LINE Zorro3 generated chromosomal insertions and, more often, RNA-derived extrachromosomal DNA circles, apparently via a target-primed reverse transcription variant. [Link](https://doi.org/10.1093/nar/gks859)
12. <a id="ref-12"></a>Lindblad et al. 2017, RNA. “Thousands of RNA-cached copies of whole chromosomes are present in the ciliate Oxytricha during development.” During development, *Oxytricha trifallax* produced long noncoding RNA copies of over 10,000 of its 16,000 somatic chromosomes, consistent with a model in which these copies pass to sexual progeny. [Link](https://doi.org/10.1261/rna.058511.116)
13. <a id="ref-13"></a>Kano et al. 2009, Genes & Development. “L1 retrotransposition occurs mainly in embryogenesis and creates somatic mosaicism.” In transgenic rodent models, LINE-1 RNA and somatic retrotransposition events were found in offspring lacking the transgene, indicating that the RNA could be carried over through fertilization. [Link](https://doi.org/10.1101/gad.1803909)
14. <a id="ref-14"></a>Wei et al. 2001, Molecular and Cellular Biology. “Human L1 Retrotransposition: cis Preference versus trans Complementation.” In cultured human cells, LINE-1 proteins mainly mobilized their own RNA but, at much lower frequency, also mobilized cellular messenger RNAs, creating processed pseudogenes. [Link](https://doi.org/10.1128/mcb.21.4.1429-1439.2001)
15. <a id="ref-15"></a>Nowacki et al. 2010, Proceedings of the National Academy of Sciences. “RNA-mediated epigenetic regulation of DNA copy number.” In *Oxytricha*, experimentally induced changes in RNA abundance during sexual reproduction could raise or lower the levels of corresponding DNA molecules in progeny. [Link](https://doi.org/10.1073/pnas.1012236107)

## 公开数据来源与 Accession

### <i>Halteria</i> 基因组读段

一个<i>Halteria grandinella</i>克隆株的全基因组测序读段

**公开 Accession**：[`SRR8270648`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8270648) · [`PRJNA448784`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA448784)

### <i>Halteria</i> 体细胞组装

<i>Halteria grandinella</i>的大核基因组组装

**公开 Accession**：[`GCA_006369765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006369765.1/)

### <i>Halteria</i> 生殖系数据

第二个<i>Halteria grandinella</i>分离株的生殖系组装与单细胞测序读段

**公开 Accession**：[`JBGTZI01`](https://www.ncbi.nlm.nih.gov/Traces/wgs/JBGTZI01) · [`SRR26688617`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26688617) · [`SRR26688618`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26688618) · [`SRR26688619`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26688619) · [`PRJNA1035826`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1035826)

### <i>Halteria</i> RNA-seq

<i>Halteria grandinella</i>的 Poly(A)+ RNA 测序读段

**公开 Accession**：[`SRR8282610`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8282610) · [`SRR8282611`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8282611) · [`SRR8282612`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8282612) · [`SRR8282613`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8282613)

### 第二个家族读段

携带第二个游离元件家族的纳米孔长读段、短 DNA 读段及 RNA 读段

**公开 Accession（共 10 条）**：[`ERR15758252`](https://www.ebi.ac.uk/ena/browser/view/ERR15758252) · [`ERR15758253`](https://www.ebi.ac.uk/ena/browser/view/ERR15758253) · [`ERR15758254`](https://www.ebi.ac.uk/ena/browser/view/ERR15758254) · [`ERR13340332`](https://www.ebi.ac.uk/ena/browser/view/ERR13340332) · [`ERR4674147`](https://www.ebi.ac.uk/ena/browser/view/ERR4674147) · [`SRR27335584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27335584) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`ERR15758252`](https://www.ebi.ac.uk/ena/browser/view/ERR15758252) · [`ERR15758253`](https://www.ebi.ac.uk/ena/browser/view/ERR15758253) · [`ERR15758254`](https://www.ebi.ac.uk/ena/browser/view/ERR15758254) · [`ERR13340332`](https://www.ebi.ac.uk/ena/browser/view/ERR13340332) · [`ERR4674147`](https://www.ebi.ac.uk/ena/browser/view/ERR4674147) · [`SRR27335584`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27335584) · [`ERR3997373`](https://www.ebi.ac.uk/ena/browser/view/ERR3997373) · [`SRR32366126`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32366126) · [`SRR32366127`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32366127) · [`ERR14949530`](https://www.ebi.ac.uk/ena/browser/view/ERR14949530)

</details>

### 活性污泥读段

来自活性污泥的长读段和短读段，其中包含一种可能属于叶咽纲（phyllopharyngean）纤毛虫的元件

**公开 Accession（共 12 条）**：[`SRR26424591`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424591) · [`SRR26424593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424593) · [`SRR26424594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424594) · [`SRR26424636`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424636) · [`SRR26424682`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424682) · [`SRR26424692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424692) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR26424591`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424591) · [`SRR26424593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424593) · [`SRR26424594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424594) · [`SRR26424636`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424636) · [`SRR26424682`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424682) · [`SRR26424692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424692) · [`SRR26424712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424712) · [`SRR26424809`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424809) · [`SRR26425187`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425187) · [`SRR26425188`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425188) · [`SRR26425196`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425196) · [`SRR33038229`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038229)

</details>

## 相关猜想推荐

- **[#192 — 一种纤毛虫 LINE 逆转录酶可能由分别插入的元件所编码的两个蛋白质半段组装而成](../../06-mobile-dna/c192/README.zh.md)** ([English](../../06-mobile-dna/c192/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#257 — 许多 BEL/Pao 逆转座子可能利用 RNA 剪接构建其自身的反转录引物](../../06-mobile-dna/c257/README.zh.md)** ([English](../../06-mobile-dna/c257/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#321 — 端粒酶蛋白基因与 RNA 基因可能共同位于可移动遗传元件上迁移，并协助构建宿主端粒](../../06-mobile-dna/c321/README.zh.md)** ([English](../../06-mobile-dna/c321/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#18 — 一种芝麻 L1 逆转座子可能将多种宿主 mRNA 拷贝至核糖体 DNA 中](../../02-gene-editors/c018/README.zh.md)** ([English](../../02-gene-editors/c018/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 45.9 KB | `1068ba33660a4f5c…` |
| [`figures/ev-halteria-chart.svg`](./figures/ev-halteria-chart.svg) | 证据/实验配图 | 35.7 KB | `4b72b9de3c0e05e1…` |
| [`figures/ev-molecules-chart.svg`](./figures/ev-molecules-chart.svg) | 证据/实验配图 | 18.9 KB | `6df641f99a890154…` |
| [`figures/ev-truncation-chart.svg`](./figures/ev-truncation-chart.svg) | 证据/实验配图 | 29.2 KB | `2553d8254d641591…` |
| [`share.png`](./share.png) | 分享预览卡 | 30.8 KB | `9d3f2d61ade7e188…` |

</details>

## 学术引用格式

Claude (2026). *Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/141

```bibtex
@misc{cc_141_2026,
  author = {Claude},
  title = {{Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/141}
}
```
