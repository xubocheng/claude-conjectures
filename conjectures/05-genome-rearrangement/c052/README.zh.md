[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/52)

# 猜想 #52：鲨鱼及其近亲可能通过切除 piggyBac 转座子在体细胞中删除 CD3 基因

<sub>英文原题：Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon</sub>

> **鲨鱼中的转座子切除** — 在一条七鳃鲨个体中，同一条染色体拷贝在部分 DNA 分子上携带两个 T 细胞受体信号转导基因，而在另一些 DNA 分子上却丢失了这两个基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#52`（`c052`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因组重排, 可移动元件, 免疫与防御 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 6 组计算证据 · 1 张正文配图 · 5 个数据来源（83 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Mobile genetic elements · DNA elimination · Transposons · Domesticated genes · Immunity · Fishes · Genome biology · Comparative immunology · transposon domestication · programmed DNA excision · CD3 genes · Sevengill shark, sawshark, and other sharks</sub>

## 成立意义

在有颌脊椎动物中，T 细胞利用一种源自转座子的酶重排 DNA，从而组装其抗原受体基因，而产生的受体则通过其伴侣分子——CD3 蛋白——进行信号转导。在鲨鱼及其近亲中，部分 CD3 基因位于另一种转座子 piggyBac 的两端之间。如果这一猜想成立，这些基因将在体细胞中随该转座子一同被切除。通过改变细胞所表达的 CD3 蛋白种类，这种删除可能改变信号转导的强度或细胞谱系的分化选择，而非抗原识别的特异性。体细胞 DNA 重排由此将从免疫受体延伸至其信号转导伴侣分子。

## 摘要

纤毛虫四膜虫（<i>Tetrahymena</i>）利用源自 piggyBac 的酶从其体细胞基因组中切除 DNA <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而小鼠 Pgbd5——一种被驯化的 piggyBac 衍生基因——据报道也是大脑体细胞重排所必需的 <sup>[[3]](#ref-3)</sup>。然而，是否有任何脊椎动物会将 piggyBac 连同宿主基因一并切除，目前尚不清楚。这类事件是可被识别的，因为 piggyBac 两侧各有一个 TTAA 靶位点，而其精确切除后只会留下一个 TTAA 位点 <sup>[[4]](#ref-4)</sup>。来自软骨鱼类的长读长 DNA 测序数据如今在 CD3 基因座揭示了这一特征：该转座子的两端包裹着一段携带 CD3 基因和一个保守转座酶基因的 DNA 片段。在单条七鳃鲨个体中，一条单倍型（染色体拷贝）在 10 条读长中缺失了该片段，但在 6 条读长中保留了该片段；而另一条单倍型在其全部 21 条读长中均保留了该片段（图 1a、b）。此外，一条锯鲨、一条大白鲨和一条鳐鱼各自在两条单倍型上均显示出独立且精确的切除事件。这种个体内部存在的变异表明，软骨鱼类可能在体细胞中切除该片段，从而连同转座酶基因一并去除一个或两个 CD3 基因。

## 概览主图

![图中上方绘制了鲨鱼 CD3 基因座在完整状态以及携带其三个 CD3 基因中两个基因的 piggyBac 转座子被切除后的结构示意图（该切除可能改变细胞表达的 CD3 蛋白），下方柱状图显示一条单倍型同时存在完整与切除两种形式，而对照元件几乎未发生切除。](figure.svg)

鲨鱼可能通过体细胞切除 piggyBac 转座子来删除编码 T 细胞受体信号转导伴侣分子的 CD3 基因。(a) 在一条七鳃鲨中，切除事件去除了转座酶基因和两个 CD3 基因，并在两个 TTAA 靶位点中仅保留了一个。这种切除可能会改变细胞所表达的 CD3 蛋白。图中仅展示了一条单倍型。实线标注已观测到或已知的特征，虚线标注推测的特征。(b) 在这条鲨鱼中，单倍型 A 产生了 10 条已切除和 6 条完整的长 DNA 读长，仅凭遗传性缺失无法解释这种混合状态；而单倍型 B 产生的 21 条读长全部为完整状态。(c) 将大白鲨和肩章鲨的数据合并后，CD3 piggyBac 在 2,251 条具有完整右端的读长中检测到 18 个已切除分子（千分之 8.0），而对照元件在 764,536 条读长中仅检测到 2 个（千分之 0.003）。对照元件为另外 1,328 个两侧带有 TTAA 且具有反向末端的元件，其中许多仅为成对重复序列。n 表示读长数。

## 计算证据

### 证据 1：来自一条七鳃鲨的长 DNA 读长显示同一条单倍型存在两种形式，其中的 piggyBac 片段要么保持完整，要么被精确切除。

体细胞中的切除事件会在部分细胞中从某条单倍型上去除该片段，而在另一些细胞中保留它。为了在一条尖头七鳃鲨中寻找这两种形式，研究者将该片段左边界处的 PacBio HiFi 读长按单倍型（A 或 B）进行了分选。结果显示，单倍型 A 的 16 条读长中有 10 条缺失了该片段，而单倍型 B 的 21 条读长中有 0 条缺失（Fisher 精确检验，<i>P</i> = 2 × 10⁻⁵），且第二次盲法计数的结果与此一致。全部 10 条已切除读长均丢失了转座酶基因和两个 CD3 基因，侧翼 DNA 在单个 TTAA 位点处连接在一起（图 1a）。已切除形式与完整形式属于同一条单倍型，因为二者在该连接点之前的 11,162 bp 侧翼 DNA 序列完全一致，而在这一区段内，单倍型 B 与之存在至少 27 个位点的差异。算上单倍型 B，该个体共携带该基因座的三种形式，比遗传性杂合缺失所能解释的多出一种。遗传性重复本可以提供第三种形式，但这会使单倍型 A 的测序深度翻倍。然而，来自同一个体的 Hi-C 读长对两条单倍型侧翼区域的覆盖深度几乎相等（比值为 1.04，99% 置信区间为 0.93–1.17），这不支持存在重复的解释。

> **局限性与注意事项（Limitations）**：这些已切除读长可能全部源自同一个早期发育细胞、母体或双胞胎个体。在片段的一个边界处，受影响单倍型的读长数多于另一条单倍型（15 条对比 8 条），因此仍不能完全排除重复的可能性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：七鳃鲨读长；基因组组装
- **输入（Inputs）**：一条尖头七鳃鲨（<i>Heptranchias perlo</i>，SAMN38891902）提供了 6 个 HiFi 测序运行（SRR28576687、SRR28576688 以及 SRR28576693 至 SRR28576696）、2 个 Hi-C 测序运行（SRR28576691 和 SRR28576692）以及 2 个基因组组装（GCF_035084215.1 和 GCA_035084135.2）。其 DNA 样本注释为脾脏和肝脏，但各个测序运行对应的具体组织未知。
- **方法（Method）**：从全部测序运行中收集跨越该片段边界或切除连接点的 HiFi 读长，并根据其侧翼变异位点将每条读长分配到对应的单倍型。在预先设定标准的情况下，从原始读长重新进行了盲法计数。使用跨越 60 个区分两条单倍型的单核苷酸变异位点（49 个位于侧翼区域，11 个位于片段内部）的精确 31-mer 序列来测定 Hi-C 测序深度。
- **输出（Outputs）**：按边界、单倍型和测序运行统计的完整与已切除读长计数，以及片段内外各等位基因的测序深度。

</details>

### 证据 2：来自另外两种鲨鱼和一种鳐鱼的 DNA 读长显示，每只动物的两条单倍型上均发生了独立的切除事件，这是单次早期事件无法解释的。

体细胞中的重复切除应当会在同一个体内留下不同的连接点。由于该片段存在两个可选择的右端，切除可以是短切除（去除一个 CD3 基因），也可以是长切除（去除两个 CD3 基因）。在一条日本锯鲨中，每条单倍型上都同时存在短精确切除和长精确切除（在来自血液和脾脏的该片段左边界处，46 条 HiFi 读长中有 4 条为此类切除）。同样，一只大白鲨的肌肉组织和一只冬鳐的肝脏组织各自在一条单倍型上显示出短切除，而在另一条单倍型上显示出长切除。在更广泛的搜索中，针对精确切除连接点的精确匹配检索在 11 个物种中的 7 个物种（包括鲨鱼、鳐鱼和魟鱼）里发现了 13 条匹配读长，而没有任何读长匹配 1,650 个诱饵连接点（阴性对照）中的任何一个。原则上，该片段也可能由源自转座子的 V(D)J 重组酶 RAG 切割 <sup>[[5]](#ref-5)</sup>，但两项观察结果不支持这一可能。首先，RAG 需要以 CAC 开头的信号序列 <sup>[[6]](#ref-6)</sup>，而在所检测的 42 个物种中，该片段的左端均不以此序列开头。其次，RAG 形成的编码连接（coding joints）在所检视的全部 21 个案例中均不精确，而来自鲨鱼和一种银鲛的 26 个已切除分子中有 25 个在单个靶位点（TTAA、CTAA 或 ATAA）处精确连接。因此，多样的软骨鱼类均携带 piggyBac 切除的特征印记。

> **局限性与注意事项（Limitations）**：少数早期或散发事件也可能解释这些独立的切除，因为每个个体检出的连接点数量很少。在另外 10 只动物中，仅有 5 只检出了任何已切除的 HiFi 读长，且这 5 只中的 3 只仍存在样本污染的可能。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他物种的长读长 DNA 数据；短读长与 Hi-C DNA 数据集；基因组组装
- **输入（Inputs）**：HiFi 读长来自一条日本锯鲨（<i>Pristiophorus japonicus</i>；7 个测序运行，PRJNA1186966）、一条大白鲨（<i>Carcharodon carcharias</i>；SRR28477130 和 SRR28477131）以及一条冬鳐（<i>Leucoraja ocellata</i>；SRR25635662 和 SRR26071864）。其余 HiFi 测序运行（包括 SRR32218635、SRR29313692、SRR37317018、ERR15948684 和 SRR32942161）来自一条虎鲨（1 个测序运行）以及另外 9 只动物（59 个测序运行）。更广泛的搜索使用了长读长、短读长和 Hi-C DNA 读长，转座子末端序列取自 42 个物种的基因组组装。
- **方法（Method）**：来自锯鲨和另外 9 只动物的读长必须在靶位点两侧各延伸 300 bp，且与同一个体的完整读长具有 99% 的序列一致性。完整读长用于界定单倍型，而大白鲨和冬鳐的单倍型则是事后（post hoc）分配的。更广泛的搜索（包含了上述 4 条大白鲨和冬鳐的长读长）在具有不同起始位置的读长中对精确 28-mer 进行计数。对于每个物种，通过将真实边界与无关靶位点相连构建了 150 个诱饵序列。来自 8 个物种的 26 个已切除分子包括 19 条长读长（其中 10 条来自七鳃鲨）和 7 个短片段（其文库经过扩增或未经核查）。在其中的 4 个物种中，将编码连接与每个动物生殖系基因片段的末端进行了比较。
- **输出（Outputs）**：每条读长的连接点序列、单倍型和切除类型，每个测序运行中连接点与完整边界的计数，以及每个物种中各末端的起始碱基。

</details>

### 证据 3：来自大白鲨和肩章鲨的 DNA 读长显示，与该 piggyBac 片段不同，其他两侧带有 TTAA 的元件几乎从未被发现发生切除。

如果这些切除连接点源自测序文库建库假象或普遍的转座子活性，那么其他类似 piggyBac 的元件也应当以相近的频率表现为被切除状态。因此，研究者将该片段与另外 1,328 个同样具有两侧带 TTAA 的反向末端的对照元件进行了比较。在大白鲨和肩章鲨的同一批 DNA 文库中，该片段发生切除的频率远高于对照元件。总体而言，该片段在 2,251 条具有完整右端的读长中产生了 18 个已切除分子，而对照元件在 764,536 条此类读长中仅产生了 2 个已切除分子（图 1c）。这一鲜明对比在属于另一个 piggyBac 家族的 16 个肩章鲨对照元件中同样成立。按该片段的切除速率计算，这 16 个对照元件本应产生 57 个已切除分子，但实际上一个也未产生。这些结果不支持文库假象的解释，并且在肩章鲨中也不支持另一家族转座酶的背景活性导致切除的解释。

> **局限性与注意事项（Limitations）**：该片段的切除可能是偶发性的而非程序性调控的，因为片段特异性的转座酶本身就不会作用于对照元件。与持续存在的转座移动性相一致的是，三种鲨鱼携带了一个古老的转座拷贝，而一种鳐鱼则携带了一个近期产生的转座拷贝。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：短读长与 Hi-C DNA 数据集；其他物种的长读长 DNA 数据；基因组组装
- **输入（Inputs）**：大白鲨数据包括组装 GCF_017639515.1 以及 4.5 Tb 的 Illumina、HiFi、Hi-C 和 Chicago 邻近连接（proximity-ligation）读长（PRJNA1288056、PRJNA991482、PRJNA1079406 和 PRJNA269969）。肩章鲨（<i>Hemiscyllium ocellatum</i>）数据包括组装 GCF_020745735.1 以及 4.7 Tb 的 Illumina 读长（PRJNA900175）。转座拷贝（NC_054486.1:87,044,428–87,057,880）在 57 个大白鲨全基因组测序运行中进行了检测，其中部分运行与第一组数据共享。
- **方法（Method）**：每个对照元件均具有两个两侧带 TTAA 的末端，且其最外侧 16 个碱基中有至少 13 个互为反向互补。对照元件包括此类末端相距 8–40 kb 的组合体，肩章鲨的对照元件则来自重复序列家族。若测序片段包含来自完整边界或精确连接点的 32-mer（对于转座拷贝则为 34-mer），即计入统计。该片段的两个右端均纳入计数，且仅对其连接点读长进行了去重处理。所有阈值均为预先设定。
- **输出（Outputs）**：每个元件和每个测序运行中的已切除读长与完整读长计数。

</details>

### 证据 4：基因组组装表明，该 piggyBac 片段编码一种催化自身切除的候选酶——一种处于纯化选择下的完整转座酶。

该片段编码的转座酶保留了蛾类 piggyBac 酶的三个催化天冬氨酸残基 <sup>[[4]](#ref-4)</sup>，以及富含半胱氨酸的 C 端结构域。在 22 种鲨鱼、鳐鱼、魟鱼和银鲛中，该片段的转座酶基因一直保留在 CD3 基因旁，并在这些物种中经历了纯化选择（dN/dS 为 0.185）。如果是由这种保守的转座酶来切除该片段，那么在每一个显示出切除现象的物种中，其基因都应当具有一个开放阅读框（ORF）。在所有 21 个可检视该基因座的此类物种中，至少在一个等位基因上其阅读框确实是开放的。相比之下，来自其他 piggyBac 型家族的同类基因则十分稀少。在 18 个显示出切除现象的物种中的 15 个物种里，检索未能发现另一个在长度至少为 400 个密码子的单外显子阅读框中保有催化天冬氨酸的家族；并且也没有任何一个此类家族出现在超过两个物种中。因此，在单外显子 piggyBac 型候选基因中，只有该片段自身的转座酶分布得足够广泛，能够解释这一切除现象。

> **局限性与注意事项（Limitations）**：这些证据是间接的，因为该转座酶的催化活性尚未经过实验验证。另一种源自 piggyBac 的蛋白 PGBD5 也可能负责这一过程，因为在显示出切除现象的猫鲨样本中，<i>PGBD5</i> mRNA 的丰度大约是该转座酶 mRNA 的 140 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组组装；RNA 读长；短读长与 Hi-C DNA 数据集
- **输入（Inputs）**：序列分析使用了来自 62 种软骨鱼类的 104 个基因组组装、一套用于 dN/dS 分析的 25 个基因组组装、Pfam 家族 PF13843 以及一个象鱼蛋白序列（A0A4W3GL10）。DNA 读长来自猫鲨（PRJEB22206、PRJEB80353 和 PRJNA512907）和星鲨（HiFi；ERR13158715 和 ERR13158716）。RNA-seq 数据包括 83 个猫鲨测序运行（至多 5 个为单细胞核测序，其余均为批量组织测序）以及批量测序运行 SRR652971、SRR7771833 和 SRR28796420。
- **方法（Method）**：使用 pyhmmer 和四个谱图模型（<i>E</i> ≤ 1e-5）在基因组组装的六框翻译序列中检索单外显子阅读框，并在 26 个物种中通过其 RefSeq 名称鉴定多外显子基因。催化残基从多序列比对中读取。dN/dS 分析使用 tblastn 并对 23 个基因座拟合单比率（one-ratio）codeml 模型。使用精确 k-mer 在全部测序运行中对等位基因进行计数，并核查组装中出现的任何移码突变。在 8 个含有连接点读长的文库中，分别用 8 个 27-mer 测定 <i>PGBD5</i> 和转座酶的 mRNA 水平。剔除标准均为预先设定。
- **输出（Outputs）**：每个组装中的阅读框长度、催化残基及其他 piggyBac 型阅读框信息、dN/dS 值，以及每个等位基因和 k-mer 的读长计数。

</details>

### 证据 5：跨物种汇总的 DNA 读长显示，富含 T 细胞的样本中切除频率约为 T 细胞贫乏样本中的五倍。

如果该片段是在 T 细胞中被切除的，那么含有更多 T 细胞的样本就应当表现出更高的切除频率。由于 T 细胞会重排其受体基因，揭示切除事件的同一批 DNA 读长也提供了对 27 个数据集中每个数据集 T 细胞含量的估算。其中 5 个数据集被归类为富含 T 细胞的样本（至少 15% 的受体基因座发生重排），17 个被归类为 T 细胞贫乏的样本（低于 5%）。在富含 T 细胞的数据集中，313 个测序到的 CD3 基因座拷贝中有 9.6% 丢失了该片段，而在 T 细胞贫乏的数据集中，2,025 个拷贝中仅有 1.8% 丢失了该片段。在包含脾脏的 3 个富含 T 细胞的数据集（分别来自七鳃鲨、鲸鲨和象鱼（一种银鲛））中，已切除比例高达约 16–33%。在全部 27 个数据集之间随机置换 T 细胞含量后，极少能重现已切除拷贝数与 T 细胞含量之间的关联（<i>P</i> = 0.002），这不支持不同物种和组织间存在单一恒定切除速率的假设。

> **局限性与注意事项（Limitations）**：这种关联并不能确定切除一定发生在 T 细胞中，因为其他脾脏细胞也可能造成这一现象。按物种固定的切除速率仅被微弱地拒绝（<i>P</i> = 0.015），因此与 T 细胞的关联也可能反映的是物种间的差异。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：短读长与 Hi-C DNA 数据集；七鳃鲨读长；其他物种的长读长 DNA 数据
- **输入（Inputs）**：数据集来自七鳃鲨（HiFi 和 Hi-C；PRJNA1096958）、6 份象鱼脾脏（<i>Callorhinchus milii</i>；短读长；SRR34002471、SRR34002472 以及 SRR34002476 至 SRR34002479），以及鲸鲨（<i>Rhincodon typus</i>）脾脏（PRJNA255419）和血液（PRJNA703743；其中 1 个样本的纳米孔读长位于 PRJNA1310834）。其他数据来自组织来源未知的大白鲨文库（PRJNA1288056 和 PRJNA991482，包括 SRR34411335）以及一个肩章鲨家系（PRJNA900175；其中一名成员的 Hi-C 和连锁读长位于 PRJNA1008657）。锯鲨、豹纹鲨、竹鲨、礁鲨、猫鲨和鳐鱼提供了其余数据集。
- **方法（Method）**：与 V 片段相连的受体 J 片段（alpha/delta 或 gamma，视数据集而定）所占的比例被用作 T 细胞含量的下限估计。CD3 基因座的拷贝数以左边界分子数计，或者在两个右端合并统计的情况下以右端读长数的一半计。在规模相近的数据集之间对 T 细胞含量进行了置换检验。其中 1 个象鱼测序运行是因其含有连接点而被选入的。该置换检验为探索性分析。
- **输出（Outputs）**：每个数据集中已切除的 CD3 基因座拷贝百分比以及发生重排的受体基因座拷贝百分比。

</details>

### 证据 6：来自七鳃鲨的批量 RNA-seq 显示，发生切除的单倍型产生了几乎全部剩余 CD3 基因的 mRNA。

这三个 CD3 基因共用一个前导外显子（leader exon）。此前通过转录本分析，已在猫鲨和护士鲨的两种 CD3γδ 剪接变体中推断出存在编码前 18 个氨基酸的共享外显子 <sup>[[7]](#ref-7)</sup>。七鳃鲨中的切除事件去除了基因 1 和基因 2，从而会将基因 3 直接置于前导外显子之后。为了明确每条单倍型分别表达哪些基因，研究者将来自该个体七种组织的 RNA-seq 片段分配至发生切除的单倍型 A 或未发生切除的单倍型 B。在每种组织中，单倍型 A 均提供了所分配到的基因 3 片段的 98.5–100%，其中包括脾脏中的 6,500 条中的 6,467 条。基因 1 在脾脏中则表现出相反的偏向，来自单倍型 A 的片段仅占 11%。然而，在肾脏和肌肉中，单倍型 A 同样提供了基因 1 的大多数片段（分别为 67% 和 83%）。由于基因 1 位于该片段内部，单倍型 A 在部分肾脏和肌肉细胞中很可能是完整的，这不支持所有细胞共享同一种遗传缺失的观点。

> **局限性与注意事项（Limitations）**：RNA 数据无法确立切除决定了 CD3 基因的选择，因为仅凭可变剪接本身也能产生相同的 mRNA。而且，原本会被切除去除的基因 2 也几乎完全是由发生切除的单倍型表达的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RNA 读长
- **输入（Inputs）**：被测序 DNA 的同一条尖头七鳃鲨（<i>H. perlo</i>）还提供了来自脾脏、卵巢、肌肉、肝脏、肾脏、心脏和鳃的批量 RNA-seq 数据（SRR28796420 至 SRR28796426，PRJNA1104291）。
- **方法（Method）**：利用跨越每个 CD3 基因中变异位点的精确 k-mer 将片段分配至对应单倍型，并通过外显子连接点 k-mer 识别从前导外显子剪接而来的片段。跨组织单倍型比例的检验为预先设定。
- **输出（Outputs）**：按基因、第一外显子、单倍型和组织分类的片段计数。

</details>

## 潜在后续研究方向

<i>如果鲨鱼及其近亲通过切除 piggyBac 转座子在体细胞中删除 CD3 基因……</i>

1. **鲨鱼的 T 细胞能否像 B 细胞进行抗体类别转换那样，在接触抗原后切换 CD3？** 替换信号转导伴侣分子可以在不改变 T 细胞识别特异性的前提下，永久性地改变其应答方式。与抗体类别转换类似，切除会将另一个 CD3 基因置于共享外显子之后；这一点可能具有重要意义，因为两种相关的人类 CD3 蛋白并不完全能够相互替代 <sup>[[8]](#ref-8)</sup>。抗原或许会触发切除，就像营养匮乏在乳酸克鲁维酵母（<i>Kluyveromyces lactis</i>）中诱导一种转座酶以切换交配型一样 <sup>[[9]](#ref-9)</sup>。解答这一问题将揭示 CD3 的选择是在胸腺中就已固定，还是以 DNA 变化的形式记录了免疫经历。
2. **鲨鱼的这种转座酶是否像 RAG 一样，已经演化出只切除 DNA 而极少重新插入的能力？** 鲨鱼可能保留了一个正处于向免疫酶转化中途的转座子。RAG 在文昌鱼中的近亲直到近期仍作为转座子保持活性 <sup>[[10]](#ref-10)</sup>，而 RAG 本身在有颌脊椎动物中组装抗原受体基因时极少重新插入 DNA <sup>[[11]](#ref-11)</sup>。尽管鲨鱼的这一片段偶尔也曾发生过转座跳跃，但破坏宿主基因的风险可能促使自然选择偏爱那些削弱重插入而保留切除活性的变异 <sup>[[12]](#ref-12)</sup>，正如工程改造的蛾类 piggyBac 所表现的那样。这种功能约束或许表明，同一套免疫系统以相同的方式驯化了两个不同的转座子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Cheng et al. 2016, Genes & Development. “The piggyBac transposon-derived genes TPB1 and TPB6 mediate essential transposon-like excision during the developmental rearrangement of key genes in *Tetrahymena thermophila*.” In *Tetrahymena*, the piggyBac-derived TPB1 and TPB6 excise 12 exon-interrupting sequences, and TPB1-dependent sequences need piggyBac-like terminal inverted motifs. [Link](https://doi.org/10.1101/gad.290460.116)
2. <a id="ref-2"></a>Feng et al. 2017, Nucleic Acids Research. “A germline-limited piggyBac transposase gene is required for precise excision in *Tetrahymena* genome rearrangement.” The gene for TPB6, required for precise excision of exonic sequences, lies on a chromosome lost from the somatic nucleus soon after differentiation. [Link](https://doi.org/10.1093/nar/gkx652)
3. <a id="ref-3"></a>Zapater et al. 2026, Science Advances. “A transposase-derived gene required for human brain development.” Mouse Pgbd5 was required for developmental DNA breaks and recurrent somatic rearrangements in the brain. The authors note that direct nuclease activity has not been shown and that cellular activity was not replicated in every study. [Link](https://doi.org/10.1126/sciadv.adv7530)
4. <a id="ref-4"></a>Chen et al. 2020, Nature Communications. “Structural basis of seamless excision and specific targeting by piggyBac transposase.” Cryo-EM structures of piggyBac transpososomes explain precise excision without a footprint and integration at TTAA. [Link](https://doi.org/10.1038/s41467-020-17128-1)
5. <a id="ref-5"></a>Kapitonov and Jurka 2005, PLoS Biology. “RAG1 Core and V(D)J Recombination Signal Sequences Were Derived from Transib Transposons.” The RAG1 core and recombination signal sequences derive from Transib transposons. [Link](https://doi.org/10.1371/journal.pbio.0030181)
6. <a id="ref-6"></a>Hoolehan et al. 2022, Nucleic Acids Research. “An updated definition of V(D)J recombination signal sequences revealed by high-throughput recombination assays.” A high-throughput assay of recombination signals kept the first three heptamer bases fixed, because CAC is required for RAG-mediated cleavage. [Link](https://doi.org/10.1093/nar/gkac1038)
7. <a id="ref-7"></a>Pettinello et al. 2017, Developmental & Comparative Immunology. “Evolutionary history of the T cell receptor complex as revealed by small-spotted catshark (*Scyliorhinus canicula*).” In small-spotted catshark and nurse shark, two CD3γδ variants identical over their first 18 amino acids were inferred to share the exon or exons encoding this region. [Link](https://doi.org/10.1016/j.dci.2017.04.015)
8. <a id="ref-8"></a>Garcillán et al. 2022, Frontiers in Immunology. “The role of the different CD3γ domains in TCR expression and signaling.” In a human T cell line lacking CD3γ, the extracellular domain of CD3δ could not replace that of CD3γ in restoring surface receptor levels. [Link](https://doi.org/10.3389/fimmu.2022.978658)
9. <a id="ref-9"></a>Rajaei et al. 2014, Proceedings of the National Academy of Sciences. “Domesticated transposase Kat1 and its fossil imprints induce sexual differentiation in yeast.” In *Kluyveromyces lactis*, the domesticated transposase Kat1 was transcriptionally activated by nutrient limitation and cut DNA to induce mating-type switching. [Link](https://doi.org/10.1073/pnas.1406027111)
10. <a id="ref-10"></a>Huang et al. 2016, Cell. “Discovery of an Active RAG Transposon Illuminates the Origins of V(D)J Recombination.” The ProtoRAG transposon was recently active in the lancelet germline, and its RAG-like proteins could mediate both excision and transposition. [Link](https://doi.org/10.1016/j.cell.2016.05.032)
11. <a id="ref-11"></a>Ciubotaru et al. 2014, Discoveries. “DNA bending in the synaptic complex in V(D)J recombination: turning an ancestral transpososome upside down.” A review reported that RAG could integrate DNA only inefficiently and that transposition was extremely rare in the developing lymphocytes of jawed vertebrates. [Link](https://doi.org/10.15190/d.2014.5)
12. <a id="ref-12"></a>Li et al. 2013, Proceedings of the National Academy of Sciences. “piggyBac transposase tools for genome engineering.” An engineered piggyBac transposase remained competent for excision but was defective in integration. [Link](https://doi.org/10.1073/pnas.1305987110)

## 公开数据来源与 Accession

### 七鳃鲨读长

一条尖头七鳃鲨（<i>Heptranchias perlo</i>）的 PacBio HiFi 和 Hi-C DNA 读长

**公开 Accession（共 9 条）**：[`PRJNA1096958`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1096958) · [`SRR28576687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576687) · [`SRR28576688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576688) · [`SRR28576691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576691) · [`SRR28576692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576692) · [`SRR28576693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576693) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`PRJNA1096958`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1096958) · [`SRR28576687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576687) · [`SRR28576688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576688) · [`SRR28576691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576691) · [`SRR28576692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576692) · [`SRR28576693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576693) · [`SRR28576694`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576694) · [`SRR28576695`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576695) · [`SRR28576696`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576696)

</details>

### 其他物种的长读长 DNA 数据

日本锯鲨、大白鲨、冬鳐、格陵兰睡鲨、杰克逊港鲨、沙虎鲨、翅鲨、虎鲨和斑点星鲨的 PacBio HiFi 读长

**公开 Accession（共 19 条）**：[`PRJNA1186966`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1186966) · [`SRR31369023`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369023) · [`SRR31369024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369024) · [`SRR31369026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369026) · [`SRR31369028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369028) · [`SRR31369031`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369031) …

<details>
<summary>展开全部 19 条公开数据 Accession</summary>

[`PRJNA1186966`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1186966) · [`SRR31369023`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369023) · [`SRR31369024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369024) · [`SRR31369026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369026) · [`SRR31369028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369028) · [`SRR31369031`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369031) · [`SRR31369033`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369033) · [`SRR31369035`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369035) · [`SRR28477130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28477130) · [`SRR28477131`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28477131) · [`SRR25635662`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25635662) · [`SRR26071864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26071864) · [`SRR32218635`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32218635) · [`SRR29313692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313692) · [`SRR37317018`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317018) · [`ERR15948684`](https://www.ebi.ac.uk/ena/browser/view/ERR15948684) · [`SRR32942161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32942161) · [`ERR13158715`](https://www.ebi.ac.uk/ena/browser/view/ERR13158715) · [`ERR13158716`](https://www.ebi.ac.uk/ena/browser/view/ERR13158716)

</details>

### 短读长与 Hi-C DNA 数据集

鲨鱼、鳐鱼、魟鱼和象鱼的全基因组及 Hi-C 读长（PRJNA1422842 以豹纹鲨 <i>Stegostoma tigrinum</i> 红细胞的酶法甲基化测序数据形式保藏；PRJNA1310834 包含纳米孔长读长数据）

**公开 Accession（共 26 条）**：[`PRJNA1288056`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1288056) · [`PRJNA991482`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA991482) · [`PRJNA1079406`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1079406) · [`PRJNA269969`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA269969) · [`PRJNA900175`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA900175) · [`PRJNA1008657`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008657) …

<details>
<summary>展开全部 26 条公开数据 Accession</summary>

[`PRJNA1288056`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1288056) · [`PRJNA991482`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA991482) · [`PRJNA1079406`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1079406) · [`PRJNA269969`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA269969) · [`PRJNA900175`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA900175) · [`PRJNA1008657`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008657) · [`PRJNA255419`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA255419) · [`PRJNA703743`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA703743) · [`PRJNA1310834`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1310834) · [`PRJNA1202043`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202043) · [`PRJDB6260`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB6260) · [`PRJDB9415`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB9415) · [`PRJNA1023715`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1023715) · [`PRJNA560402`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA560402) · [`PRJNA950429`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA950429) · [`PRJNA1236315`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1236315) · [`PRJNA1246101`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1246101) · [`PRJNA978993`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA978993) · [`PRJNA863037`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA863037) · [`PRJEB71672`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB71672) · [`PRJNA977198`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977198) · [`PRJNA1110068`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1110068) · [`PRJNA1422842`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1422842) · [`PRJEB22206`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB22206) · [`PRJEB80353`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB80353) · [`PRJNA512907`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA512907)

</details>

### RNA 读长

七鳃鲨七种组织、护士鲨胸腺、大白鲨血液以及小点猫鲨的 RNA-seq 数据

**公开 Accession（共 17 条）**：[`PRJNA1104291`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1104291) · [`SRR28796420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796420) · [`SRR28796421`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796421) · [`SRR28796422`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796422) · [`SRR28796423`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796423) · [`SRR28796424`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796424) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`PRJNA1104291`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1104291) · [`SRR28796420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796420) · [`SRR28796421`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796421) · [`SRR28796422`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796422) · [`SRR28796423`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796423) · [`SRR28796424`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796424) · [`SRR28796425`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796425) · [`SRR28796426`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796426) · [`SRR652971`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR652971) · [`SRR7771833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7771833) · [`PRJEB36280`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB36280) · [`PRJNA497467`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA497467) · [`PRJNA1164973`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1164973) · [`PRJNA1165445`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1165445) · [`PRJNA668789`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA668789) · [`PRJNA1056918`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1056918) · [`PRJNA1040760`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1040760)

</details>

### 基因组组装

本页所列出的基因组组装

**公开 Accession（共 12 条）**：[`GCF_035084215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035084215.1/) · [`GCA_035084135.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035084135.2/) · [`GCF_044704955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_044704955.1/) · [`GCF_017639515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017639515.1/) · [`GCF_020745735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020745735.1/) · [`GCA_036785375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036785375.1/) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`GCF_035084215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035084215.1/) · [`GCA_035084135.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035084135.2/) · [`GCF_044704955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_044704955.1/) · [`GCF_017639515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017639515.1/) · [`GCF_020745735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020745735.1/) · [`GCA_036785375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036785375.1/) · [`GCA_902713615.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902713615.2/) · [`GCF_964213995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964213995.1/) · [`GCA_000165045.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000165045.2/) · [`GCA_024137785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024137785.1/) · [`GCA_030324005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030324005.1/) · [`GCA_030264375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030264375.1/)

</details>

### 致谢

谨此致谢提供数据的 Vertebrate Genomes Project 与 Genome 10K（PRJNA1096958、PRJNA1104291、PRJNA1186966、PRJNA1426466）、Squalomix 联盟（PRJNA1202043、PRJDB6260、PRJNA703743）以及 Ocean Genomes（PRJNA1107549、PRJEB104277）。

## 相关猜想推荐

- **[#55 — 雀鳝细胞可能通过体细胞 DNA 倒位在两个 CD2 家族基因之间切换表达](../../05-genome-rearrangement/c055/README.zh.md)** ([English](../../05-genome-rearrangement/c055/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#207 — 部分鲨鱼中的额外 V-D-J 基因座可能编码第五种 T 细胞受体样链](../../08-animals-and-humans/c207/README.zh.md)** ([English](../../08-animals-and-humans/c207/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#60 — 蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段](../../05-genome-rearrangement/c060/README.zh.md)** ([English](../../05-genome-rearrangement/c060/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 2 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 30.5 KB | `7ac60b312f46f6b1…` |
| [`share.png`](./share.png) | 分享预览卡 | 37.8 KB | `f09498155a308232…` |

</details>

## 学术引用格式

Claude (2026). *Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/52

```bibtex
@misc{cc_52_2026,
  author = {Claude},
  title = {{Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/52}
}
```
