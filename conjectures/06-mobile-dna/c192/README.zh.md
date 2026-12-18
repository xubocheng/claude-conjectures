[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/192)

# 猜想 #192：一种纤毛虫 LINE 逆转录酶可能由分别插入的元件所编码的两个蛋白质半段组装而成

<sub>英文原题：A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements</sub>

> **纤毛虫中的一种拆分型逆转录酶** — 两个短 DNA 元件各自编码该酶的一半，并显示出分别插入生殖系基因组的迹象。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#192`（`c192`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 蛋白质, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 4 个数据来源（13 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Retroelements · Ciliates · Genome biology · LINE retrotransposons · reverse transcriptase · ciliates · Spirotrich ciliates (Oxytricha, Tetmemena); litostome Chaenea a weaker case</sub>

## 成立意义

LINE 反转录转座子通过利用逆转录酶将其 RNA 反转录回 DNA 来进行扩增，而这种逆转录酶通常由单个基因编码。如果该猜想成立，纤毛虫 <i>Oxytricha</i> 和 <i>Tetmemena</i> 中的这样一种酶将由两个蛋白质组装而成，这两个蛋白质编码在分别插入的两段 DNA 上。这两段 DNA 均以相同的短序列（即尾序列）结尾，组装后的酶可利用该尾序列识别并复制它们的 RNA。因此，一个反转录转座子并不一定需要是一段连续的 DNA。

## 摘要

反转录元件并非总是自给自足的。一些 LINE 缺失了整整一个基因 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而一些植物反转录元件似乎具有分为两部分的基因组 <sup>[[3]](#ref-3)</sup> 或以群体形式协同工作 <sup>[[4]](#ref-4)</sup>。在反转录元件之外，某些真菌 RNA 病毒甚至将聚合酶基因本身拆分在两个基因组片段之间 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。如今，<i>Oxytricha</i> 和 <i>Tetmemena</i> 的生殖系基因组组装结果揭示了 LINE 逆转录酶（RT）基因中也存在类似的拆分：该基因的两半位于不同的短元件上，且这些短元件带有各自独立插入的迹象。与这一排布相一致的是，<i>Oxytricha</i> 生殖系 DNA 的五次测序运行均未包含任何连接这两半的配对读段，而在完整、未拆分的 LINE 中有 47,904 对读段跨越了等效的连接处。同样，交配期 <i>Oxytricha</i> 的 RNA-seq 检测到了每一半的转录本，但未检测到将两者连接在一起的转录本。在这两种纤毛虫中，这两半可能转而在蛋白质水平上结合，从而由两个分别插入的元件共同提供一套具有功能的 RT（图 1a）。

## 概览主图

![典型 LINE 由单个基因产生其逆转录酶，而在 Oxytricha 和 Tetmemena 中，两个具有相同尾序列的独立元件各自编码一个据推测会组装并将两种 RNA 复制为 DNA 的酶的一半；下方柱状图显示没有任何 DNA 配对读段连接这两半，且真实侧翼序列中的靶位点重复远多于随机重排侧翼序列。](figure.svg)

纤毛虫 <i>Oxytricha</i> 和 <i>Tetmemena</i> 可能由分别编码的两半组装形成 LINE 逆转录酶（RT）。(a) 典型的 LINE 反转录转座子编码完整的 RT 来复制自身的 RNA，而两个独立的纤毛虫元件则各自编码该酶的一半。组装后的 RT 可通过两段 RNA（已在 <i>Oxytricha</i> 中检测到）共有的末端序列（即尾序列）来识别它们，并可能将两者都进行复制。虚线标记推测的或未检测到的特征。(b) 在 <i>Oxytricha</i> 生殖系 DNA 中，有 47,904 对读段跨越完整 LINE 中的等效连接处，另有 40,284 对读段位于单个半段内部（对照），但没有任何读段对将两半连接起来。(c) 在每种纤毛虫中针对一个集合（共享同一尾序列的元件家族，包括非 RT 家族）统计了靶位点重复——即插入后留下的短侧翼重复序列（箭头所示）。在 <i>Oxytricha</i> 和 <i>Tetmemena</i> 中，分别有 271 个和 29 个元件拷贝两侧存在重复序列，而在将来自不同拷贝的侧翼配对形成的随机重排侧翼对照中，两者各仅出现 1 例。这一显著超额表明这些元件是分别插入的，尽管有一项重分析未能证实这一超额现象。

## 计算证据

### 证据 1：<i>Oxytricha</i> 和 <i>Tetmemena</i> 的生殖系基因组组装结果将逆转录酶基因的两半置于不同的短元件上，并提示此类元件系分别插入。

纤毛虫将其生殖系基因组与体细胞基因组分隔保存；对生殖系基因组的检索揭示了若干短元件（1.2–1.8 kb）集合。每个集合包含约十个以相同尾序列结尾的元件家族，其中一个家族编码 LINE 逆转录酶（RT）的 N 端半段，另一个家族编码其 C 端半段。此类集合（有时每个基因组中不止一个）出现在 <i>Oxytricha</i>、<i>Tetmemena</i> 及其近缘属 <i>Halteria</i> 中，但在 <i>Euplotes woodruffi</i> 或 <i>Strombidium</i> 的生殖系基因组以及纤毛虫以外的生物中均未发现。然而，在 <i>Tetmemena</i> 的第二个集合中仅发现 N 端半段，而未找到匹配的 C 端半段。如果一个集合中的元件是分别插入的，那么单个拷贝的两侧应当存在靶位点重复（图 2a）。事实正是如此：在一个 <i>Oxytricha</i> 集合中，有 271 个拷贝的两侧存在重复序列，而在拷贝间随机重排侧翼的对照中仅为 1 个（图 1c）。这一超额现象在 <i>Oxytricha</i> 的第二个集合（82 个拷贝对比 2 个）以及 <i>Tetmemena</i>（29 个拷贝对比 1 个；图 2b）中再次出现。插入的另一个迹象是空位点，即与某个拷贝的侧翼相匹配但缺失该元件本身的序列。在 <i>Oxytricha</i> 生殖系限定 DNA 的 314 个拷贝中，有 130 个找到了空位点（大多位于相关重复序列中），而在 408 个互换侧翼的对照中仅找到 1 个。这 130 个拷贝包括 5 个 N 端半段和 10 个 C 端半段，说明两半均表现出这种插入迹象。

![每个逆转录酶半段位于各自的元件上，三个元件集合的成对柱状图显示真实侧翼存在大量靶位点重复，而插图所绘的由另一拷贝的侧翼组成的对照中几乎没有重复。](figures/ev-genomes-chart.svg)

纤毛虫 <i>Oxytricha</i> 和 <i>Tetmemena</i> 的生殖系短元件可能分别插入。(a) 在一个集合（即共享同一尾序列的一组元件家族）内，两个家族各自编码 LINE 逆转录酶的一半。匹配的形状标示靶位点重复，即在插入位点两侧重复出现的序列。(b) 柱状图统计了单次检索中带有重复序列的元件拷贝数（不限家族）。真实侧翼在 <i>Oxytricha</i> 集合 1 中检出 271 个拷贝，在集合 2 中检出 82 个拷贝，在 <i>Tetmemena</i> 中检出 29 个拷贝；相比之下，将不同拷贝的侧翼配对形成的随机重排侧翼对照分别仅为 1、2 和 1 个。

> **局限性与注意事项（Limitations）**：这些元件也可能是由同一基因组中的完整 LINE 插入的，而非由拆分型逆转录酶插入。此外，有一项重分析未能证实此前两次检索所发现的靶位点重复超额现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装序列；转录组重叠群（contig）集合
- **输入（Inputs）**：148 个纤毛虫基因组组装序列，包括 <i>Oxytricha trifallax</i>（GCA_000711775.1）、<i>Tetmemena</i>（GCA_027382625.1）和 <i>Halteria</i>（GCA_047495895.1）的生殖系组装序列，以及 <i>Pseudokeronopsis flava</i>（GCA_013420745.1）的体细胞组装序列。纤毛虫以外的 1,524 个基因组组装序列和 1,340 个 RNA 重叠群集合。
- **方法（Method）**：集合依据共有的尾序列进行界定，家族则通过单连锁聚类（超过 60 个共有 11-mer）来划分。在绘图的三个集合中，使用自定义程序在每个集合末端基序之后最多 170 个碱基范围内定位 TTA 重复尾序列。如果尾序列之后的 11–22 个碱基在上游 1,200–1,800 bp 处再次出现（排除低复杂度序列），则计为一个靶位点重复。第二次检索未限制元件长度。使用 DIAMOND 统计具有未拆分 RT 的基因座。对 DNA 切割位点、非 RT 蛋白以及与完整 LINE 相似性的检验均在事前预先设定。
- **输出（Outputs）**：每个基因组的集合、家族及未拆分 RT 基因座数量；每个集合在真实侧翼与随机重排侧翼条件下带有靶位点重复的拷贝数；每个拷贝的尾序列与重复序列长度。

</details>

### 证据 2：来自 <i>Oxytricha</i> 和 <i>Tetmemena</i> 的原始 DNA 测序读段支持该拆分，因为它们几乎总是将不同家族的元件分隔放置，且未显示两半相连。

为检验逆转录酶（RT）的两半是否属于一个未拆分或组装错误的基因，研究人员在短读段中检索将其中一半与另一半连接起来的配对读段。来自四个 <i>Oxytricha</i> 生殖系文库的五次测序运行包含 40,284 对位于单个半段内部的读段，但没有任何一对将两半连接起来。相比之下，在完整 LINE 的未拆分 RT 基因中，有 47,904 对读段跨越了等效的连接处（图 1b）。长读段能够同时捕获元件及其周边序列，从而将该检验扩展至每个集合中的其他家族。在 <i>Oxytricha</i> 中，这些读段上的 2,892 个完整元件中有 2,847 个距离任何其他家族的元件均超过 2 kb。<i>Tetmemena</i> 中的一次统计也给出了相近的比例（702 个元件中有 693 个）。最后，无论是在对公共测序读段与组装序列的更广泛检索中，还是在另外六个同时具有两半的纤毛虫属的较有限数据中，均未发现这两半连接成单个基因。综合来看，这些结果支持基因组本身存在拆分，而非组装错误。

> **局限性与注意事项（Limitations）**：由于多条读段可能覆盖同一个基因座，长读段计数会高估独立插入事件的数目。在另一个纤毛虫属的一个基因座上，两半的残缺片段仅相距约 20 个密码子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序读段；GenBank 基因组组装序列
- **输入（Inputs）**：来自 <i>Oxytricha</i> 生殖系 DNA 的短读段（五次运行 SRR1013485、SRR1013495、SRR1013496、SRR1013497 和 SRR1015452，以及 SRR1013484 和 SRR1015451）以及来自 <i>Oxytricha</i>（SRR6055428、SRR12789869）和 <i>Chaenea</i>（SRR30947018）全细胞 DNA 的短读段；来自 <i>Oxytricha</i>（PacBio，PRJNA194431）和 <i>Tetmemena</i>（SRR19632827）的长读段；<i>Oxytricha trifallax</i>（GCA_000711775.1）和 <i>Tetmemena</i>（GCA_027382625.1）的生殖系组装序列；一个 <i>Urosoma</i> 组装序列（SRR32489320）以及来自另外四个属的读段（PRJNA1189698，每个属检视 6 Gb 数据）。
- **方法（Method）**：一个自定义程序若发现某条短读段与某元件家族共享至少八个 19-mer，便将该读段归属给该家族；若配对读段中的两条分别匹配不同的半段，则计为连接两半的读段对。上述五次运行的检验在事前预先设定。第二个自定义程序根据 13-mer 的共线性链在长读段上定位元件；完整元件须覆盖至少 1,000 个参考碱基，且两侧各有 2 kb 读段序列。<i>Tetmemena</i> 的计数来自另一个程序，其阈值设为完整元件 1,100 个参考碱基、邻近元件 150 个参考碱基。
- **输出（Outputs）**：每个 DNA 文库中位于单个半段内部及连接两半的读段对数量；各物种长读段上 2 kb 范围内无其他家族元件的完整元件所占比例。

</details>

### 证据 3：交配期 <i>Oxytricha</i> 的 RNA-seq 检测到了逆转录酶基因两半的转录本，但未检测到连接两者的转录本。

研究人员对交配期的一组 RNA-seq 时间序列数据进行了重分析，以追踪这些短元件在交配过程中的动态——在此期间，<i>Oxytricha</i> 会将其富含转座子的生殖系基因组的一份拷贝 <sup>[[7]](#ref-7)</sup> 重排为转座子匮乏的体细胞基因组 <sup>[[8]](#ref-8)</sup>。与 LINE 基因 <sup>[[9]](#ref-9)</sup> 及许多生殖系限定基因 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup> 一样，这些元件也在该阶段发生转录。它们的 RNA 在最初 12 小时内基本检测不到，但在 18–24 小时出现，大多数家族在 48 小时达到峰值，至 72 小时已下降约 50 倍。在 48 小时峰值处的另一次统计中，这类 RNA 约占每 1,000 万条测序片段中的 2,400 条。如果同一条 mRNA 编码了逆转录酶（RT）的两半，其中一部分片段应当从一半延伸至另一半。然而实际上并未发现此类片段，而位于单个半段内部的片段总计有 751 条。同样，对九次测序运行的检索也未在拆分位点附近发现任何连接两半的片段。在全部 27 次运行中，没有任何一对读段将它们连接起来，而如果两半相连则预期约有 90–124 对（图 3）。相比之下，在完整 LINE 中有 160 对读段跨越了等效的连接处。这些结果不支持所检样本中两半共用同一条转录本。

![RNA 与配对读段示意图旁的柱状图显示：完整 LINE 中有 160 对连接读段，若拆分型逆转录酶的两半相连则预期约有 90 至 124 对，而实际观测为 0 对，尽管在 48 小时时有 751 对读段位于单个半段内部。](figures/ev-rna-chart.svg)

交配期 <i>Oxytricha</i> 的 RNA-seq 检测到拆分型逆转录酶（RT）N 端和 C 端半段的转录本，但未检测到连接两者的转录本。柱状图统计了全部 27 次运行中同时匹配两半的连接读段对数目。在 RT 未拆分的反转录转座子即完整 LINE（对照，顶部）中，有 160 对读段跨越等效连接处。如果同一条 mRNA 编码了拆分型 RT 的两半，则预期会出现约 90–124 对连接读段（中部，虚线轮廓）。然而实际观测值为零（底部，叉号），不支持这些样本中存在共用转录本的假说。在交配 48 小时处的另一次统计中，有 751 对读段位于单个半段内部。

> **局限性与注意事项（Limitations）**：时间变化规律无法指明究竟是哪一种逆转录酶复制了这些元件，因为完整 LINE 也在同一时间发生转录。此外，元件 RNA 在 48 小时前的上升跨及两个独立的样本系列，而第一个系列在 36 小时时仍显示含量很少。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA RNA-seq 测序运行；BioProject PRJNA665991
- **输入（Inputs）**：来自 <i>Oxytricha</i> 交配时间序列（PRJNA665991）的 27 次 RNA-seq 运行。其中位于 SRR12730787 至 SRR12730810 之间的 10 次运行用于测定 RNA 丰度并统计连接片段，27 次运行中的 9 次用于在拆分位点附近进行检索。
- **方法（Method）**：在这 10 次运行中，一个自定义程序在读段与元件家族共享至少八个 19-mer 时将该读段归属给该家族，并将各时间点的计数按测序深度进行归一化。同时匹配两半的片段（配对读段）计为连接片段，并与位于单个半段内部的片段进行比较。在全部 27 次运行中分别分析了时间动态与连接读段对，而在拆分位点附近的检索则在事前预先设定。
- **输出（Outputs）**：每个时间点的读段计数；在 48 小时处及拆分位点附近位于单个半段内部或连接两半的片段数目。

</details>

### 证据 4：来自 <i>Oxytricha</i> 及其近缘种的蛋白质序列比对显示，拆分位点位于逆转录酶保守基序 A 与基序 B 之间。

为确定拆分位置，研究人员将由短元件预测得到的蛋白质与完整 LINE 的未拆分逆转录酶（RT）进行了序列比对。在旋毛纲（spirotrich）纤毛虫如 <i>Oxytricha</i> 和 <i>Tetmemena</i> 中，N 端半段延伸至包含基序 A，而 C 端半段则从基序 B 开始。相比之下，在叶口纲（litostome）纤毛虫 <i>Chaenea</i> 中，拆分位点位于基序 A 之前。系统发育检验未能确定这两个位置究竟反映独立起源，还是一次祖先拆分在演化后发生了位移。在旋毛纲内部，尽管两半是分别编码的，但仅由每一半单独构建的系统发育树对于四个元件集合间的亲缘关系达成一致（分支支持率为 99–100，第五个集合位置未定）。这种分别编码的方式不同于其他纤毛虫 LINE 已报道的基因排布——后者可将核酸内切酶与 RT 编码于同一个基因 <sup>[[1]](#ref-1),[[11]](#ref-11)</sup> 或相邻基因中 <sup>[[12]](#ref-12)</sup>。事实上，发生在 RT 本身内部的拆分似乎此前尚未在任何 LINE 中被报道过，包括在 <i>Oxytricha</i> 中已编目的那些 LINE <sup>[[9]](#ref-9)</sup>。不过，旋毛纲的这种拆分在一种真菌病毒中有其对应案例：该病毒的 RNA 聚合酶同样在基序 A 与基序 B 之间被拆分 <sup>[[13]](#ref-13)</sup>。

> **局限性与注意事项（Limitations）**：仅凭序列比对无法区分具有活性的酶半段与正在衰变或已被驯化的片段。在 <i>Oxytricha</i> 的一个元件集合中完整半段十分罕见，且两个 <i>Halteria</i> 集合各自缺失其中一半的完整拷贝。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RT 蛋白质序列；GenBank 基因组组装序列
- **输入（Inputs）**：79 条拆分型和未拆分型 RT 序列（292 个比对氨基酸位点），包括一条来自 <i>Entodinium longinucleatum</i> 组装序列 GCA_023807305.1 的序列，以及两条来自 <i>Myriokaryon</i> RNA 重叠群（SRR26752672、SRR26752675）的序列。
- **方法（Method）**：使用 MAFFT（局部成对比对模式）进行序列比对，并以 trimAl（空位阈值 0.7）修剪，随后在 IQ-TREE 3 中推断系统发育树（LG+F+G4 模型，1,000 次超快自举）。在两种替换模型（LG+F+G4 与 LG+C20+F+G4）下进行近似无偏检验（approximately unbiased tests），将该树与强行把旋毛纲及叶口纲拆分型 RT 聚为单一演化支的树进行比较。第三次检验（唯一事前预先设定的检验）采用了另外汇编的包含 78 条序列的比对。两半的系统发育树分别独立构建。采用 Nei–Gojobori 类方法，结合纤毛虫遗传密码及 Jukes–Cantor 校正，从每个家族至多十个基因组拷贝中估算 dN/dS 值。
- **输出（Outputs）**：各谱系中的拆分位置、每条序列中的基序 C 残基、带分支支持率的系统发育树、单一起源假说的 <i>P</i> 值，以及每个家族的 dN/dS 值。

</details>

## 潜在后续研究方向

<em>如果 <i>Oxytricha</i> 和 <i>Tetmemena</i> 由两个分别编码的半段组装成 LINE 逆转录酶……</em>

1. **拆分型逆转录酶是否在翻译过程中组装，从而偏爱编码有功能半段的 RNA？** 当有缺陷的拷贝无需做出贡献就能使用共享的酶时，遗传元件之间的合作便十分脆弱。人类 LINE-1 蛋白主要复制编码其自身的 RNA <sup>[[14]](#ref-14)</sup>，而拆分型酶则源自两条不同的 RNA。在出芽酵母中，已合成完成的蛋白质可以结合仍在翻译中的伴侣蛋白 <sup>[[15]](#ref-15)</sup>，因此一个有功能的半段或许能在核糖体上招募其伴侣，从而赋予自身 RNA 优先权。这一问题的答案将揭示仅靠自私复制是否足以维持两半的完整性。
2. **该酶的 N 端半段是否负责选择被复制的 RNA，从而使 C 端半段具有可互换性？** 由两部分组成的酶只需替换其中一部分即可改变所复制的靶标。在两种斑马鱼 LINE 中，位于逆转录酶结构域 N 端侧的一个区域负责识别元件自身的 RNA 尾序列 <sup>[[16]](#ref-16)</sup>，而在动物 R2 元件中，类似位置的基序也支持 RNA 结合 <sup>[[17]](#ref-17)</sup>。纤毛虫中的这两半似乎协同演化，但一个未检测到配对伴侣的 <i>Tetmemena</i> N 端半段可能会借用其他元件的伴侣来复制自身 RNA。这种“借用”现象或将揭示仅在一半逆转录酶上依赖其他元件的反转录转座子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Guérin et al. 2017, BMC Genomics. “Flow cytometry sorting of nuclei enables the first global characterization of *Paramecium* germline DNA and transposable elements.” Seven *Paramecium tetraurelia* germline solo ORF1 elements lacked ORF2 and were likely mobilized in trans; other non-LTR retrotransposons carried ORF2 with APE and RT domains. [Link](https://doi.org/10.1186/s12864-017-3713-7)
2. <a id="ref-2"></a>Bao & Jurka 2010, Gene. “Origin and evolution of LINE-1 derived “half-L1” retrotransposons (HAL1).” Traced the origin and evolution of "half-L1" (HAL1) retrotransposons derived from LINE-1. [Link](https://doi.org/10.1016/j.gene.2010.06.005)
3. <a id="ref-3"></a>Geering et al. 2014, Nature Communications. “Endogenous florendoviruses are major components of plant genomes and hallmarks of virus evolution.” Endogenous florendoviruses in grapevine, rice and sorghum comprised complementary A and B components, suggesting a putative bipartite genome, unique among viral retroelements, evolving three times independently. [Link](https://doi.org/10.1038/ncomms6269)
4. <a id="ref-4"></a>Wicker et al. 2021, Advanced Genetics. “Transposable Element Populations Shed Light on the Evolutionary History of Wheat and the Complex Co‐Evolution of Autonomous and Non‐Autonomous Retrotransposons.” Population analysis of wheat retrotransposons proposed that autonomous *RLG_Wilma*, encoding GAG, RT and integrase, likely mobilizes GAG-encoding *RLG_Sabrina* and *RLG_WHAM* as a cooperative complex. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9744471/)
5. <a id="ref-5"></a>Sutela et al. 2020, Virus Evolution. “The virome from a collection of endomycorrhizal fungi reveals new viral taxa with unprecedented genome organization.” In ericoid mycorrhizal fungi, a bipartite narnavirus-related virus split its RdRP palm domain into two distinct proteins, each encoded by a separate genome segment. [Link](https://doi.org/10.1093/ve/veaa076)
6. <a id="ref-6"></a>Chiba et al. 2021, Virus Evolution. “Discovery of divided RdRp sequences and a hitherto unknown genomic complexity in fungal viruses.” Narnaviruses from *Aspergillus fumigatus* and *Pyricularia oryzae* carried RdRp split across two segments, one ORF bearing motifs F, A, and B, and another bearing C/D-like GDD motifs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7816673/)
7. <a id="ref-7"></a>Feng et al. 2022, eLife. “Comparative genomics reveals insight into the evolutionary origin of massively scrambled genomes.” *Oxytricha* germlines carried about 10,000 complete plus about 24,000 partial Tc1/*mariner* TBE transposons (15.2% of genome) versus 48 complete in *Tetmemena*, which carried only TBE3; LINEs were listed only as a minor repeat class (1.1% in *Oxytricha*). [Link](https://doi.org/10.7554/elife.82979)
8. <a id="ref-8"></a>Swart et al. 2013, PLoS Biology. “The *Oxytricha trifallax* Macronuclear Genome: A Complex Eukaryotic Genome with 16,000 Tiny Chromosomes.” Apart from telomerase, only one protein with a reverse transcriptase domain was found in the *Oxytricha* macronuclear genome, suggesting it is nearly devoid of transposons. [Link](https://doi.org/10.1371/journal.pbio.1001473)
9. <a id="ref-9"></a>Chen et al. 2014, Cell. “The Architecture of a Scrambled Genome Reveals Massive Levels of Genomic Rearrangement during Development.” The germline genome held over 3,500 scrambled genes and over 800 predicted germline-limited genes expressed, some posttranslationally modified, during genome rearrangement. [Link](https://doi.org/10.1016/j.cell.2014.07.034)
10. <a id="ref-10"></a>Miller et al. 2021, G3: Genes, Genomes, Genetics. “Transcribed germline-limited coding sequences in *Oxytricha trifallax*.” Thousands of germline-limited ORFs in *Oxytricha trifallax* were transcribed during genome rearrangement and then eliminated from the somatic macronucleus; repeat-associated sequences were excluded. [Link](https://doi.org/10.1093/g3journal/jkab092)
11. <a id="ref-11"></a>Seah et al. 2023, Proceedings of the National Academy of Sciences. “MITE infestation accommodated by genome editing in the germline genome of the ciliate *Blepharisma*.” In the *Blepharisma stoltei* somatic assembly, 29 genes encoded full or partial reverse transcriptase domains, and the four longest also encoded an upstream endonuclease domain. [Link](https://doi.org/10.1073/pnas.2213985120)
12. <a id="ref-12"></a>Singh et al. 2023, Proceedings of the National Academy of Sciences. “Origins of genome-editing excisases as illuminated by the somatic genome of the ciliate *Blepharisma*.” The *Blepharisma stoltei* macronuclear genome carried over 30 APE-type non-LTR retrotransposon copies with APE endonuclease and reverse transcriptase domains on adjacent genes, negligibly expressed. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9942806/)
13. <a id="ref-13"></a>Battersby et al. 2024, Journal of Fungi. “The Expanding Mycovirome of Aspergilli.” This review of *Aspergillus* viruses described divided RNA polymerases, one of them split between domains A and B. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11355518/)
14. <a id="ref-14"></a>Wei et al. 2001, Molecular and Cellular Biology. “Human L1 Retrotransposition: cis Preference versus trans Complementation.” In cultured human cells, LINE-1 proteins predominantly mobilized the RNA that encoded them (*cis* preference) and mobilized mutant LINE-1 RNAs at under 1% of the wild-type frequency. [Link](https://doi.org/10.1128/mcb.21.4.1429-1439.2001)
15. <a id="ref-15"></a>Shiber et al. 2018, Nature. “Cotranslational assembly of protein complexes in eukaryotes revealed by ribosome profiling.” Nine of 12 protein complexes examined in *Saccharomyces cerevisiae* assembled during translation, often in one direction, with a fully synthesized subunit engaging its nascent partner. [Link](https://doi.org/10.1038/s41586-018-0462-y)
16. <a id="ref-16"></a>Hayashi et al. 2014, Nucleic Acids Research. “Mechanism by which a LINE protein recognizes its 3′ tail RNA.” Proteins of two zebrafish LINEs strictly recognized their own 3′ tails, binding an RNA stem-loop through the region between the endonuclease and reverse transcriptase domains. [Link](https://doi.org/10.1093/nar/gku753)
17. <a id="ref-17"></a>Jamburuthugoda and Eickbush 2014, Nucleic Acids Research. “Identification of RNA binding motifs in the R2 retrotransposon-encoded reverse transcriptase.” In the animal retrotransposon R2, mutating two motifs N-terminal to the reverse transcriptase domain greatly reduced RNA binding but preserved reverse transcription from an annealed primer. [Link](https://doi.org/10.1093/nar/gku514)

## 公开数据来源与 Accession

### 纤毛虫生殖系基因组组装

<i>Oxytricha trifallax</i>、<i>Tetmemena</i> 和 <i>Halteria</i> 的生殖系基因组组装序列，以及 <i>Pseudokeronopsis flava</i> 和 <i>Entodinium longinucleatum</i> 的体细胞或全细胞基因组组装序列

**公开 Accession**：[`GCA_000711775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000711775.1/) · [`GCA_027382625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027382625.1/) · [`GCA_047495895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047495895.1/) · [`GCA_013420745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013420745.1/) · [`GCA_023807305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023807305.1/)

### 长 DNA 测序读段

<i>Tetmemena</i> 的长基因组测序读段和 <i>Oxytricha trifallax</i> 的 PacBio 测序读段

**公开 Accession**：[`SRR19632827`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19632827) · [`PRJNA194431`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA194431)

### 短 DNA 测序读段

<i>Oxytricha trifallax</i> 的生殖系与全细胞 DNA 测序读段，以及 <i>Chaenea</i> 的全细胞 DNA 测序读段

**公开 Accession**：[`SRR1013484`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1013484) · [`SRR1015451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1015451) · [`SRR6055428`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6055428) · [`SRR12789869`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12789869) · [`SRR30947018`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30947018)

### 交配期 RNA 测序读段

<i>Oxytricha trifallax</i> 交配全过程的 RNA 时间序列数据

**公开 Accession**：[`PRJNA665991`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA665991)

## 相关猜想推荐

- **[#141 — 部分纤毛虫 LINE 逆转录转座子可能切除带端粒帽的染色体末端以启动逆转录](../../06-mobile-dna/c141/README.zh.md)** ([English](../../06-mobile-dna/c141/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#187 — 细菌 II 型内含子可能连接转录自染色体远端位点的表面蛋白外显子](../../03-splicing/c187/README.zh.md)** ([English](../../03-splicing/c187/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#297 — 蜘蛛和鲎可能通过反式剪接不同染色体上的外显子来组装 BTB–锌指蛋白 mRNA](../../03-splicing/c297/README.zh.md)** ([English](../../03-splicing/c297/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 59.6 KB | `59edcba31bddb27c…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 30.3 KB | `6d26f1df6ac416ee…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 30.0 KB | `359533af93f83787…` |
| [`share.png`](./share.png) | 分享预览卡 | 37.4 KB | `2bd951e03248315b…` |

</details>

## 学术引用格式

Claude (2026). *A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/192

```bibtex
@misc{cc_192_2026,
  author = {Claude},
  title = {{A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/192}
}
```
