[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/254)

# 猜想 #254：<i>Mortierellaceae</i> 土壤真菌可能遗传并转录细菌收缩性注射系统的针状蛋白基因

<sub>英文原题：*Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system</sub>

> **真菌中的细菌针状蛋白基因** — 与其细菌同源基因不同，这些真菌基因拷贝远离该注射系统的其他基因，且其转录本会在真菌内含子处发生剪接。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#254`（`c254`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi) |
| **研究主题** | 水平基因转移, 基因进化, 蛋白质结构 |
| **数据模态** | 基因与 RNA, 进化, 微生物, 基因组, RNA 测序读段, 三维结构, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（69 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Horizontal gene transfer · Gene gain and loss · Gene transfer · Protein targeting · Evolutionary genomics · Microbiology · horizontal gene transfer · extracellular contractile injection system · Mortierellaceae · Mortierellaceae soil fungi (Linnemannia, Podila, Mortierella)</sub>

## 成立意义

许多细菌利用收缩性注射系统递送毒素，这是一种起源于噬菌体尾部的分子注射器。该注射器的针状结构（内管）、尾鞘及其他组分通常共同编码于同一个基因簇中。如果这一猜想成立，被孢霉科（<i>Mortierellaceae</i>）土壤真菌将是一个例外：它们携带独立的针状蛋白基因，其附近没有任何其他注射器基因，并且能够转录这些基因并将其遗传给后代。真核生物因此可能重新利用了细菌武器的某一结构组件。

## 摘要

胞外收缩性注射系统（eCIS）被认为通过水平基因转移在原核生物间传播<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，这一过程也曾将其他细菌武器的基因带入真核生物中<sup>[[3]](#ref-3)</sup>。已有研究报道真菌基因组编码细菌型毒素<sup>[[4]](#ref-4)</sup>、噬菌体尾部组分<sup>[[5]](#ref-5)</sup>，甚至编码 eCIS 针状蛋白的结构域<sup>[[6]](#ref-6)</sup>。在一项真菌蛋白质组筛选研究的附表中，三个相应基因（未具名）被评定为未通过其全部筛选过滤条件的细菌转移基因<sup>[[7]](#ref-7)</sup>。然而，真菌是否遗传并表达针状蛋白基因仍属未知。被孢霉科（<i>Mortierellaceae</i>）真菌可宿主细菌内共生体<sup>[[8]](#ref-8)</sup>，如今对 96 个公开基因组组装结果的检索在两种基因组环境中发现了针状蛋白基因（图 1a）。位于细菌重叠群（contig）上的全部 22 个拷贝均紧邻其他 eCIS 基因，而另外 83 个拷贝（几乎全部位于真菌重叠群上）则缺乏可检测到的邻近 eCIS 基因（图 1b）。其中部分独立存在的拷贝在不同物种中占据相同的基因座，这与遗传基因的特征相符。此外，公开的群体 RNA 测序（bulk RNA-seq）数据显示，四个物种中的针状蛋白转录本均在真菌内含子处发生剪接。因此，这些真菌自身可能遗传并转录独立的针状蛋白基因（图 1a）。

## 概览主图

![在细菌中，针状蛋白基因位于构建毒素注射器装置的基因簇内；而在被孢霉科土壤真菌中，它孤立存在于真菌基因之间，在两个物种中占据相同基因座并产生经剪接的 RNA，其中水平转移、遗传及蛋白产物以虚线表示推测步骤；柱状图显示在细菌重叠群上的全部 22 个拷贝附近均检测到 eCIS 邻近基因，而在其余 83 个拷贝附近均未检测到，且在全部四个真菌物种中均检测到经剪接的针状蛋白 RNA。](figure.svg)

<i>Mortierellaceae</i> 真菌可能遗传并转录细菌胞外收缩性注射系统（eCIS）的针状蛋白基因。(a) 细菌在 eCIS 基因簇内编码针状结构（内管），而真菌中的独立拷贝则位于真菌基因之间并被转录，其非翻译区中的一个真菌内含子会被剪接切除（窄条表示非翻译区；宽块表示编码序列）。在物种间或远缘菌株间共享的四个基因座中，序列分歧度支持其中两个基因座的垂直遗传，包括图中所示的 <i>Podila minutissima</i> 与 <i>P. epicladia</i> 共享的基因座。实线表示直接观测结果，虚线表示推测步骤，包括翻译为可能被重新利用的蛋白质。(b) 在 <i>Mortierellaceae</i> 基因组组装中，细菌重叠群（对照）上的全部 22 个针状蛋白基因附近均检测到其他 eCIS 基因，但在其余 83 个位于其他重叠群（几乎全部为真菌重叠群）上的针状蛋白基因附近均未检测到。(c) 柱状图统计了去除真菌内含子的针状蛋白转录本 RNA-seq 双端读长（read pairs）数量：<i>Linnemannia elongata</i> 中总计 151 对，<i>P. humilis</i> 中为 98 对，<i>L. fluviae</i> 中为 22 对，<i>P. minutissima</i> 中为 5 对。细菌内共生体无法切除真菌内含子，因此其预期计数为零。

## 计算证据

### 证据 1：<i>Mortierellaceae</i> 基因组组装将针状蛋白基因定位于真菌基因之间并远离其他 eCIS 基因，且有时在不同物种中位于同一基因座。

研究人员利用基因组上下文特征，将真菌针状蛋白基因与可编码完整 eCIS 的细菌内共生体基因区分开来。对 67 个基因组组装的检索共鉴定出 39 个针状蛋白基因拷贝，其中大多数位于真菌基因之间，另有 2 个位于已组装的染色体上。在这 39 个拷贝中，有 13 个位于真菌 28S rDNA 片段 3 kb 范围内，而随机基因组窗口的预期值仅为 0.77 个拷贝。在对 96 个组装进行的更广泛检索中，位于细菌重叠群上的 22 个拷贝附近均存在其他 eCIS 基因；相比之下，其余 83 个拷贝（除 1 个外均位于真菌重叠群上）附近均未检测到任何 eCIS 邻近基因（图 2a）。如果真菌确实遗传了此类独立拷贝，它应当保留其基因座位置并随基因组同步发生序列分歧。事实上，不同物种或远缘菌株（基因组一致性低于 97%）在四个基因座上共享完整拷贝。序列分歧度明确支持其中两个基因座为垂直遗传：一个由一对 <i>Podila clonocystis</i> 菌株共享，另一个由 <i>P. minutissima</i> 与 <i>P. epicladia</i> 共享（图 2b）。后两个物种共享的基因处于纯化选择之下（dN/dS 约为 0.18）。共同起源的另一项证据是两个物种中存在一个具有相同提前终止密码子的针状蛋白假基因。因此，这些真菌似乎至少遗传了其部分针状蛋白基因。

![对齐的基因图谱与点图显示，细菌重叠群上 22 个针状蛋白基因中的 22 个均存在 eCIS 邻近基因，而其他重叠群（几乎全部为真菌重叠群）上的 83 个拷贝中有 0 个存在 eCIS 邻近基因；下方展示了一个由 Podila minutissima 和 Podila epicladia 共享的基因座，以及另一个由两株 Podila clonocystis 菌株共享的基因座。](figures/ev-loci-chart.svg)

在 <i>Mortierellaceae</i> 真菌中，位于真菌重叠群上的针状蛋白基因缺乏可检测到的胞外收缩性注射系统（eCIS）邻近基因，且部分拷贝表现为垂直遗传。(a) 在 96 个基因组组装中，细菌重叠群（对照）上的全部 22 个针状蛋白基因拷贝附近均检测到 eCIS 邻近基因，而其余 83 个位于其他重叠群（几乎全部为真菌重叠群）上的拷贝附近均未检测到。(b) 不同物种或远缘菌株（基因组一致性低于 97%）在四个基因座上共享完整拷贝。序列分歧度支持图中所示的两个 <i>Podila</i> 基因座的垂直遗传，但在另外两个基因座上尚无定论。基因图谱展示了典型邻近基因。

> **局限性与注意事项（Limitations）**：共享基因座并不能证明垂直遗传，因为基因也可能在真菌物种之间发生水平转移。部分拷贝仍可能源于内共生体 DNA，因为在接受检测的 52 个拷贝中，有 12 个的测序深度与细菌重叠群上拷贝的测序深度存在重叠。此外，四个携带针状蛋白基因的组装结果还在另一条重叠群上含有一个完整的尾鞘基因，因此部分针状蛋白基因可能是被捕获的较大基因组片段的残留。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Mortierellaceae</i> 基因组组装；<i>Mycoavidus</i> 基因组组装；针状蛋白序列
- **输入（Inputs）**：首次检索使用了 67 个公开的 <i>Mortierellaceae</i> 基因组组装以及 6 个其他真菌的组装，更广泛的检索使用了 100 个公开 <i>Mortierellaceae</i> 组装中的 96 个。携带针状蛋白基因的组装包括 GCA_001651415.1、GCA_977013585.1、GCA_036320915.1、GCA_025677895.1 和 GCA_000739165.1。参考数据集包括内共生菌 <i>Mycoavidus</i> 的 18 个组装以及 13,223 条针状（内管）蛋白序列。
- **方法（Method）**：使用 pyhmmer 将满足与 Pfam Phage_T4_gp19 模型匹配条件（比值分数 ≥40 bits 且覆盖该模型长度 ≥60%）的开放阅读框（≥30 个密码子）鉴定为针状蛋白基因，包括位于短重叠群上或重叠群末端的拷贝。更广泛的检索（≥25 个密码子）采用了更低的 Pfam 阈值以及基于真菌拷贝构建的第二个隐马尔可夫模型，仅靠该模型就检出了 105 个拷贝中的 21 个（83 个中的 18 个），且均为不完整拷贝。在每个拷贝上下游 25 kb 范围内检索其他 eCIS 基因；在更广泛的检索中，则在 20 kb 范围内及整条重叠群上检索。将各拷贝与随机基因组窗口进行比较，以检验其是否更接近位于 rDNA 阵列之外的 28S 片段。该检验以及至少存在两个共享基因座的检验均属于预先设定，而更广泛的检索中则是依据事后规则将拷贝归类为基因座。测序深度基于原始 DNA 读长单独测定。对 <i>L. elongata</i> 长拷贝的选择压力检验及终止密码子计数均为探索性分析。
- **输出（Outputs）**：对每个拷贝的位置、完整性、邻近 eCIS 基因以及距 28S 片段的距离进行了评分，并对每个共享基因座评估了序列分歧度。

</details>

### 证据 2：群体 RNA-seq 显示针状蛋白基因在四个物种中均发生转录，且所有四个物种的转录本均经过剪接。

在来自 <i>Linnemannia elongata</i>、<i>L. fluviae</i>、<i>Podila minutissima</i> 和 <i>P. humilis</i> 的公开数据中均检测到了针状蛋白转录本（图 3）。在与一种藻类共培养的条件下，<i>L. elongata</i> 菌株 AG77 转录了其两个针状蛋白基因，即一个短拷贝和一个长拷贝。长拷贝在 AG77 纯培养物中基本处于沉默状态，但在第二个 <i>Linnemannia</i> 菌株的全部六次测序运行中均有表达。研究人员通过两项检验评估这些转录本是否可能由细菌内共生体产生。第一项检验依据位于基因非翻译区的真菌内含子，细菌无法切除此类内含子。事实上，在 AG77 的 151 对读长、<i>P. humilis</i> 的 98 对读长、<i>L. fluviae</i> 的 22 对读长以及 <i>P. minutissima</i> 的 5 对读长中，这些内含子均已被剪接切除（图 1c、图 3）。第二项检验依据抗生素清除处理，该处理可从 AG77 中清除内共生菌 <i>Mycoavidus cysteinexigens</i><sup>[[8]](#ref-8)</sup>，理应同时消除所有细菌转录本。然而，在全部三个标记为已清除内共生菌的培养物中均检测到了短拷贝 mRNA，而在三个标记为未清除的培养物中则几乎检测不到或完全未检测到。因此，剪接现象以及（证据相对较弱的）已清除培养物中的表达结果均不支持内共生体是这些转录本的来源。

![勾选标记显示在四个真菌物种中均存在针状蛋白 RNA，圆点显示在所有四个物种中分别检测到 151、98、22 和 5 对经剪接的读长，而细菌内共生体因保留该内含子，预期计数应为零。](figures/ev-rna-chart.svg)

细菌收缩性注射系统的针状蛋白基因在四个真菌物种中均发生转录，且所有四个物种中的剪接现象均不支持细菌内共生体作为其来源。图谱展示了非翻译区中一个真菌内含子被切除的过程。下方勾选标记表示检测到转录，圆点统计了同时包含外显子连接位点与针状蛋白编码序列的 RNA-seq 双端读长数：<i>Linnemannia elongata</i> AG77 中为 151 对，<i>Podila humilis</i> 中为 98 对，<i>L. fluviae</i> 中为 22 对，<i>P. minutissima</i> 中为 5 对。虚线轮廓表示内共生体的预期值（因其无法切除该内含子）。

> **局限性与注意事项（Limitations）**：存在经剪接的转录本并不能证明该基因具有功能，因为一个序列已受损的拷贝同样会产生此类转录本。蛋白质翻译也尚未得到证实：一份浅层蛋白质组数据中缺失这两种针状蛋白，且在某一菌株中剪接通常会切除其中一个基因的起始密码子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AG77 RNA 系列数据；其他真菌 RNA 测序数据；AG77 蛋白质组
- **输入（Inputs）**：AG77 数据包括来自六个标记为已清除或未清除内共生菌的培养物各一次测序运行（共 15 次运行，PRJNA411396 至 PRJNA411401）、一次与微拟球藻（<i>Nannochloropsis</i>）共培养的测序（SRR7005491）、一次归档为基因组 DNA 的测序运行（SRR892003）以及一份蛋白质组数据（PXD003240）。其他测序运行来自 <i>L. elongata</i> NVP64（PRJNA809543）、<i>L. fluviae</i>（ERR15467803）、<i>P. verticillata</i>（SRR343048）、<i>P. minutissima</i>（SRR6256835）、<i>P. humilis</i> PMI1414 的六个培养物（SRR6256862 至 SRR6256867）以及三个未命名分离株（SRR16961907、SRR16961910、SRR16961917）。另有两次测序运行的菌株归属尚不确定（SRR8264663、SRR7005490）。
- **方法（Method）**：根据组装后的 RNA-seq 重叠群在各编码序列上的覆盖深度估算表达量，并采用自定义程序统计原始读长与各基因 30 核苷酸序列的匹配数。若双端读长同时包含外显子连接位点和针状蛋白编码序列，则计为已剪接读长对。来自 <i>P. verticillata</i> 的转录本归入 <i>P. humilis</i> 统计，因二者按基因组序列属于同一物种。已清除与未清除内共生菌培养物对比的基线定义为：在全部三个标记为已清除的培养物中均检测到、而在标记为未清除的培养物中均未检测到的同等丰度 mRNA 所占比例，其中 10% 的阈值在计算基线之前即已预先设定。
- **输出（Outputs）**：每次测序运行均输出短拷贝、长拷贝、肌动蛋白相关参考 mRNA 以及内共生体 16S rRNA 的读长匹配计数，每个菌株均输出经剪接的双端读长计数。

</details>

### 证据 3：结构预测表明 <i>Linnemannia elongata</i> 中转录的两个针状蛋白基因仍编码细菌折叠构象，且其中一个还编码一个预测的信号肽。

这两个基因分别编码一个短蛋白（与细菌 <i>Photorhabdus asymbiotica</i> 针状亚基具有 57% 的序列一致性）和一个长蛋白（序列一致性为 46%）。两种蛋白的 AlphaFold DB 模型在其全长或几乎全长范围内均与该细菌亚基的已解析结构相匹配（图 4b），均方根偏差（RMSD）约为 1 Å（图 4a）。在细菌针状结构中，该亚基会组装形成堆叠的六聚体环，而第二种结构预测工具（ESMFold2）也一致地为五种真菌针状蛋白各自构建出了此类六聚体环模型。因此，两组模型均支持它们与细菌亚基的同源性。然而，长蛋白具有一段 N 端延伸区，在针状结构域之前包含 36–42 个残基，而细菌针状蛋白中该区域仅有 13–16 个残基（图 4c）。该延伸区类似于真核生物信号肽，起始端带正电荷，随后为一段疏水区。至少有九个真菌针状蛋白基因编码此类延伸区，它们分别来自七个 <i>L. elongata</i> 菌株、<i>L. zychae</i> 和 <i>Podila clonocystis</i>。相比之下，细菌针状蛋白基因极少在结构域之前编码疏水区（在 315 个最近缘同源蛋白中为 0 个，在全部 13,223 个参考蛋白中仅占 0.6%）。因此，长蛋白预计会被分泌至胞外，而缺乏该延伸区的短蛋白则会滞留在细胞质中（图 4c）。

![柱状图显示真菌短、长针状蛋白的预测模型几乎完全匹配已解析的细菌亚基结构；蛋白结构图谱显示仅长蛋白具有含疏水区的 36–42 个残基 N 端延伸并被预测为分泌蛋白，而短蛋白及来自细菌重叠群的十个蛋白均缺乏该延伸区；上方展示了短蛋白预测结构与已解析亚基的紧密叠合。](figures/ev-protein-chart.svg)

预测表明 <i>Linnemannia elongata</i> 的两种针状蛋白均保留了细菌折叠构象，且其中一种具有预测的信号肽。(a) 以短蛋白模型为例（橙色，AlphaFold DB A0A197JFR6，平均 pLDDT 为 83），其与已解析的 <i>Photorhabdus</i> 针状亚基（灰色，PDB 6J0B a 链）进行结构叠合。二者在 142 个残基上实现比对，以模型 142 个残基计算的 TM-score 为 0.95，以参考结构 148 个残基计算的 TM-score 为 0.92。未比对部分以浅色显示。(b) 短蛋白和长蛋白的 AlphaFold DB 模型与已解析的 <i>Photorhabdus asymbiotica</i> 针状亚基相匹配，TM-score（结构相似性）分别为 0.92 和 0.96。(c) 在来自细菌重叠群的十个蛋白中，针状结构域位于 13–16 个残基之后，而在长蛋白中则位于 36–42 个残基之后（须线表示数值范围）。至少九个真菌基因编码 N 端疏水区，而短蛋白及 315 个最近缘细菌同源蛋白均缺乏该区域。真菌细胞示意图展示了预测的蛋白质亚细胞定位。

> **局限性与注意事项（Limitations）**：结构预测以及与信号肽的相似性并不能证明任一蛋白能够实际组装成针状结构或被分泌。短蛋白缺乏在细菌针状结构中用于将相邻蛋白环扣合在一起的臂状结构。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold DB 模型；已解析的针状蛋白结构；针状蛋白序列
- **输入（Inputs）**：结构数据包括短蛋白（UniProt A0A197JFR6）与长蛋白（A0A197JQA1）的 AlphaFold DB 模型，以及 <i>Photorhabdus asymbiotica</i> 针状亚基的实验结构（PDB 6J0B）。参考序列为 13,223 条针状蛋白序列（主要为细菌来源，另有部分为古菌或来源未定），其中序列一致性至少为 40% 的 315 条序列被划为最近缘同源蛋白。
- **方法（Method）**：使用自定义程序将每个预测模型叠合到已解析亚基上，并采用参考亚基长度对 TM-score 进行归一化。使用 ESMFold2 为五种真菌蛋白各预测了五个六聚体模型。当蛋白 N 端具备带正电荷的起始区、其后紧接疏水区且在 −3 和 −1 位点存在小侧链残基时，即判定存在预测的真菌信号肽。在细菌蛋白中，疏水区定义为结构域之前任意 12 个残基窗口的 Kyte-Doolittle 疏水性值至少达到 2.0。
- **输出（Outputs）**：每个模型均输出 TM-score、RMSD 及序列一致性；每个六聚体均评估其成环闭合情况；每个基因均评估是否含有预测的信号肽。

</details>

### 证据 4：五个 <i>Linnemannia elongata</i> 菌株的基因组显示，两个针状蛋白基因中较短者的非同义差异频率异常偏高。

这五个基因组之间的一致性高达 97–98%，但其中两个菌株在短拷贝的非同义位点上存在高达 17% 的差异。同义位点的差异相对较小（9%），视计算方法不同，该基因的 dN/dS 估算值在 1.9 至 2.9 之间。该基因近邻侧翼序列的分歧度仍然较高（7–11% 的位点），但在更宽泛的侧翼区域则降至 3.3–3.9%（两个范围均涵盖两对菌株；图 5）。即使经过多重检验校正，非同义位点的分歧度仍显著高于这些更宽泛的侧翼区域（<i>P</i> = 2 × 10⁻¹⁸）。短拷贝在全基因组比较中也十分突出：在其他 71 个明显源自细菌的开放阅读框或 7,670 个真菌原生开放阅读框中均未发现此类变异水平。这种主要分布于针状亚基间结合界面的异常变异，类似于参与免疫或自我/非我识别的基因特征。一种假说认为，该短拷贝编码一种免疫诱饵（immune decoy），即一种由真菌 NOD 样受体（NLR）所监控的诱饵蛋白。

![基因座图谱上方的柱状图显示，两株 Linnemannia elongata 菌株在短针状蛋白基因的非同义位点和同义位点上分别存在 17% 和 9% 的差异，两对菌株在其近邻侧翼位点上存在 7% 至 11% 的差异，而在作为对照的更宽泛侧翼位点上存在 3.3% 至 3.9% 的差异。](figures/ev-variation-chart.svg)

在五株 <i>Linnemannia elongata</i> 菌株中，有两株在短针状蛋白基因非同义位点上的差异大于其侧翼 DNA 的差异。基因座图谱上方的柱状图表示差异位点百分比，误差线帽盖表示不同菌株对之间的数值范围。非同义分歧度（17%，330 个位点中的 56 个）显著高于更宽泛侧翼（3.3–3.9%）——即两侧共用同一数值范围的 5.8 kb 对照区域。非同义分歧度并未显著高于同义分歧度（9%，90 个位点中的 8 个，<i>P</i> = 0.068）。近邻侧翼覆盖上游 150 个核苷酸和下游 200 个核苷酸，其位点差异分别为 7–9% 和 9–11%。

> **局限性与注意事项（Limitations）**：这种变异可能反映了基因渗入（introgression）或选择约束的放松，并不能确立正选择作用<sup>[[9]](#ref-9)</sup>。短拷贝也可能并非异常多变，因为当把证据支持较弱的开放阅读框纳入分析时，全基因组比较结果便不再具有明确结论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Mortierellaceae</i> 基因组组装
- **输入（Inputs）**：所用基因组组装来自 <i>L. elongata</i> 菌株 AG77、GBA34、NVP71、GBA40 和 NVP64，包括 GCA_001651415.1 和 GCA_015679495.1。此外还检测了菌株 MPI-CAGE-AA-0104 和 AD073（GCA_033807475.1），原始 DNA 测序读长包括 SRR5192040、SRR5191070 和 SRR5191073。对比基线为另外 71 个明显源自细菌的开放阅读框、7,670 个原生开放阅读框以及 5.8 kb 的侧翼 DNA。
- **方法（Method）**：计算了菌株间在非同义位点、同义位点及侧翼位点上的分歧度，并以 500 核苷酸为窗口定位分歧峰值。采用五种方法估算 dN/dS，通过似然比检验将其与比值 1 进行比较，并针对 587 对基因进行了多重检验显著性校正。全基因组比较将每个开放阅读框比对至其余四个菌株。在针状蛋白基因附近检索了含 NACHT 结构域（NLR 型）的基因作为潜在受体，并在 AG77 的 14,849 个蛋白中检索了细菌噬菌体尾管受体 Avs16 的同源物<sup>[[10]](#ref-10)</sup>。全基因组比较及邻近受体基因检验均预先设定了阈值，而针对亚基界面的分析属于探索性分析。
- **输出（Outputs）**：分析输出了各类位点及各侧翼区间的分歧度、dN/dS 估算值，以及短拷贝在所有开放阅读框中按非同义变异程度排序的位次。

</details>

## 潜在后续研究方向

<i>如果 Mortierellaceae 真菌确实遗传并转录了细菌收缩性注射系统的针状蛋白基因……</i>

1. **这些针状蛋白基因是否是与 28S 核糖体 DNA 相关联的可移动元件的携带货物？** 追踪单个外源基因的传播途径，有助于揭示其他外源基因进入并扩散的通道。针状蛋白基因位于游离 28S rDNA 片段附近的频率远高于随机预期，仿佛某一可移动元件携带或靶向该序列。自然界中存在类似元件：甲壳动物水蚤（<i>Daphnia</i>）的一种转座子靶向 28S 基因并携带源自 rDNA 的重复序列<sup>[[11]](#ref-11)</sup>，而真菌 <i>Macrophomina</i> 中携带基因的 <i>Starship</i> 元件会插入 5S rDNA<sup>[[12]](#ref-12)</sup>。在 <i>Mortierellaceae</i> 中发现类似元件，将揭示细菌基因在进入真菌后如何持续发生迁移。
2. **真菌短针状蛋白能否掺入正在生长的细菌针状结构中并阻滞其组装？** 真菌或许能利用细菌自身武器的残缺部件来解除入侵细菌的武装。预测的 <i>Linnemannia elongata</i> 短蛋白缺乏将针状蛋白环彼此扣合的臂状结构，因此若被入侵细菌摄取，便可能阻滞其正在组装的任何针状结构。这两个步骤均有先例可循：粉蚧的一种蛋白可进入内共生体<sup>[[13]](#ref-13)</sup>；而在酵母中，一种截短的衣壳蛋白能够破坏逆转录转座子颗粒的组装<sup>[[14]](#ref-14)</sup>，且其中三个界面残基决定了其作用靶标<sup>[[15]](#ref-15)</sup>。这一问题的答案将揭示短蛋白多变的界面是否记录了一场演化军备竞赛。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sarris et al. 2014, Genome Biology and Evolution. “A Phage Tail-Derived Element with Wide Distribution among Both Prokaryotic Domains: A Comparative Genomic and Phylogenetic Study.” Genome mining found Afp/PVC-homologous gene clusters in hundreds of bacterial genomes across many phyla and in 35 archaea, suggesting one ancient origin plus horizontal transfers. [Link](https://doi.org/10.1093/gbe/evu136)
2. <a id="ref-2"></a>Geller et al. 2021, Nature Communications. “The extracellular contractile injection system is enriched in environmental microbes and associates with numerous toxins.” A genomic survey identified 1,425 eCIS loci in 1,230 bacterial and 19 archaeal genomes, with tree–genome incongruence, plasmid carriage, and integration events indicating frequent horizontal transfer. [Link](https://doi.org/10.1038/s41467-021-23777-7)
3. <a id="ref-3"></a>Chou et al. 2015, Nature. “Transferred interbacterial antagonism genes augment eukaryotic innate immune function.” Type VI amidase effector genes were transferred repeatedly from bacteria into eukaryotes, and one restricts *Borrelia burgdorferi* in the tick *Ixodes scapularis*. [Link](https://doi.org/10.1038/nature13965)
4. <a id="ref-4"></a>Saud et al. 2026, Frontiers in Cellular and Infection Microbiology. “Discovery of a fungal Tc toxin complex and functional mycoserpin through a novel two-by-two comparative genomics approach.” *Metarhizium brunneum* carries spliced genes for all three Tc toxin subunits, and flies infected with a mutant lacking one subunit survived longer. [Link](https://doi.org/10.3389/fcimb.2026.1800461)
5. <a id="ref-5"></a>Liu et al. 2024, mBio. “Uneven distribution of prokaryote-derived horizontal gene transfer in fungi: a lifestyle-dependent phenomenon.” Screened 829 fungal genomes, mostly Dikarya, and identified 20,093 putative prokaryote- and virus-derived genes, with functional predictions tabulated per gene, 42 of them from viruses. [Link](https://doi.org/10.1128/mbio.02855-24)
6. <a id="ref-6"></a>Wang et al. 2023, Genome Biology and Evolution. “Divergent Evolution of Early Terrestrial Fungi Reveals the Evolution of Mucormycosis Pathogenicity Factors.” Comparative genomics of zygomycete fungi identified lineage-specific genomic content and undescribed CotH pathogenicity-factor diversity, with duplications across Mucoromycotina, Mortierellomycotina, and *Basidiobolus*. [Link](https://doi.org/10.1093/gbe/evad046)
7. <a id="ref-7"></a>Ciach et al. 2024, Evolution Letters. “The interkingdom horizontal gene transfer in 44 early diverging fungi boosted their metabolic, adaptive, and immune capabilities.” Screening 44 early-diverging fungal proteomes found 829 well-supported xenologs plus 254 weakly supported candidates, with signal peptides predicted in 33% of xenologs versus 7.7% background. [Link](https://doi.org/10.1093/evlett/qrae009)
8. <a id="ref-8"></a>Uehling et al. 2017, Environmental Microbiology. “Comparative genomics of Mortierella elongata and its bacterial endosymbiont Mycoavidus cysteinexigens.” Sequenced *Mortierella elongata* AG77 and its reduced-genome endosymbiont *Mycoavidus cysteinexigens*, finding that host metabolism shifted when the bacterium was cured and that the symbiosis is likely ancient. [Link](https://doi.org/10.1111/1462-2920.13669)
9. <a id="ref-9"></a>Kryazhimskiy & Plotkin 2008, PLoS Genetics. “The Population Genetics of dN/dS.” Modeling and simulation showed within-population dN/dS is insensitive to and nonmonotonic in selection strength, with strong positive selection yielding values below one. [Link](https://doi.org/10.1371/journal.pgen.1000304)
10. <a id="ref-10"></a>Lee et al. 2026, Nature. “Diverse bacterial pattern recognition receptors sense the core phage proteome.” Thirteen additional families of bacterial Avs immune receptors were found to be activated by core structural and replicative proteins of tailed phages, with Avs16 recognizing tail tube proteins. [Link](https://doi.org/10.1038/s41586-026-10852-6)
11. <a id="ref-11"></a>Elliott et al. 2013, Mobile DNA. “In and out of the rRNA genes: characterization of Pokey elements in the sequenced Daphnia genome.” In *Daphnia pulex*, *Pokey* transposons targeted a site in 28S genes, carried repeats derived from the rDNA spacer and, outside rDNA, favored sites resembling that target. [Link](https://doi.org/10.1186/1759-8753-4-20)
12. <a id="ref-12"></a>Gluck-Thaler et al. 2022, Molecular Biology and Evolution. “Giant Starship Elements Mobilize Accessory Genes in Fungal Genomes.” Giant *Starship* elements of filamentous ascomycetes carried diverse accessory genes, and one such element in *Macrophomina phaseolina* inserted into 5S rDNA. [Link](https://doi.org/10.1093/molbev/msac109)
13. <a id="ref-13"></a>Bublitz et al. 2019, Cell. “Peptidoglycan Production by an Insect-Bacterial Mosaic.” A mealybug protein, encoded by a gene acquired from bacteria, was transported into the cytoplasm of the endosymbiont *Moranella*. [Link](https://doi.org/10.1016/j.cell.2019.08.054)
14. <a id="ref-14"></a>Saha et al. 2015, Journal of Virology. “A trans-Dominant Form of Gag Restricts Ty1 Retrotransposition and Mediates Copy Number Control.” In *Saccharomyces*, a truncated form of the Ty1 retrotransposon’s capsid protein disrupted assembly of its virus-like particles and reduced its mobility. [Link](https://doi.org/10.1128/jvi.03060-14)
15. <a id="ref-15"></a>Beckwith et al. 2025, PLoS Genetics. “Probing the molecular determinants of Ty1 retrotransposon restriction specificity in yeast.” In *Saccharomyces cerevisiae*, two capsid-domain inhibitors, one Ty1-encoded and one endogenized, each restricted a different Ty1 subfamily, and mutating three interface residues swapped their targets. [Link](https://doi.org/10.1371/journal.pgen.1011898)

## 公开数据来源与 Accession

### <i>Mortierellaceae</i> 基因组组装

在所检索的 67 个 <i>Mortierellaceae</i> 基因组组装中携带针状蛋白基因拷贝的公开组装，以及仅在其中发现基因片段的 GCA_033807475.1（AD073）。其余携带该基因的组装未在此一一列出，包括 GCA_015852395.1（NVP5）和 GCA_020744185.1（MPI-CAGE-AA-0104）。

**公开 Accession（共 30 条）**：[`GCA_000739165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000739165.1/) · [`GCA_001651415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001651415.1/) · [`GCA_015500155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015500155.1/) · [`GCA_015502465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015502465.1/) · [`GCA_015502565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015502565.1/) · [`GCA_015529785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015529785.1/) …

<details>
<summary>展开全部 30 条公开数据 Accession</summary>

[`GCA_000739165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000739165.1/) · [`GCA_001651415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001651415.1/) · [`GCA_015500155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015500155.1/) · [`GCA_015502465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015502465.1/) · [`GCA_015502565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015502565.1/) · [`GCA_015529785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015529785.1/) · [`GCA_015679425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679425.1/) · [`GCA_015679485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679485.1/) · [`GCA_015679495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679495.1/) · [`GCA_015679545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679545.1/) · [`GCA_015679595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679595.1/) · [`GCA_015680655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015680655.1/) · [`GCA_015847185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015847185.1/) · [`GCA_015847235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015847235.1/) · [`GCA_015852375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852375.1/) · [`GCA_015852385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852385.1/) · [`GCA_015852415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852415.1/) · [`GCA_015852425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852425.1/) · [`GCA_015852495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852495.1/) · [`GCA_016097855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016097855.1/) · [`GCA_016097865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016097865.1/) · [`GCA_016097925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016097925.1/) · [`GCA_016098005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016098005.1/) · [`GCA_016098025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016098025.1/) · [`GCA_016098155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016098155.1/) · [`GCA_025603085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025603085.1/) · [`GCA_025677895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025677895.1/) · [`GCA_036320915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036320915.1/) · [`GCA_977013585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977013585.1/) · [`GCA_033807475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033807475.1/)

</details>

### AG77 RNA 系列数据

<i>Linnemannia elongata</i> AG77 在保留或清除内共生菌条件下以及与藻类共培养时的 RNA 数据

**公开 Accession（共 10 条）**：[`PRJNA411396`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA411396) · [`PRJNA411401`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA411401) · [`SRR6225690`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225690) · [`SRR6225691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225691) · [`SRR6225692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225692) · [`SRR6225693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225693) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA411396`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA411396) · [`PRJNA411401`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA411401) · [`SRR6225690`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225690) · [`SRR6225691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225691) · [`SRR6225692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225692) · [`SRR6225693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225693) · [`SRR6225695`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225695) · [`SRR6225696`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225696) · [`SRR7005491`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7005491) · [`SRR892003`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR892003)

</details>

### 其他真菌 RNA 测序数据

携带针状蛋白基因转录本的 <i>Podila</i>、<i>Linnemannia</i> 和 <i>Mortierella</i> 分离株的 RNA 数据

**公开 Accession（共 18 条）**：[`PRJNA809543`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA809543) · [`SRR18108984`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108984) · [`SRR18108985`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108985) · [`SRR18109002`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18109002) · [`SRR18108998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108998) · [`SRR18108999`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108999) …

<details>
<summary>展开全部 18 条公开数据 Accession</summary>

[`PRJNA809543`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA809543) · [`SRR18108984`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108984) · [`SRR18108985`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108985) · [`SRR18109002`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18109002) · [`SRR18108998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108998) · [`SRR18108999`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108999) · [`SRR343048`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR343048) · [`SRR6256835`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256835) · [`SRR6256862`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256862) · [`SRR6256863`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256863) · [`SRR6256864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256864) · [`SRR6256865`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256865) · [`SRR6256866`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256866) · [`SRR6256867`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256867) · [`ERR15467803`](https://www.ebi.ac.uk/ena/browser/view/ERR15467803) · [`SRR16961907`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16961907) · [`SRR16961910`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16961910) · [`SRR16961917`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16961917)

</details>

### 针状蛋白序列

真菌针状蛋白：<i>L. elongata</i> 的短拷贝、长拷贝以及一个相关同源拷贝

**公开 Accession**：[`A0A197JFR6`](https://www.uniprot.org/uniprotkb/A0A197JFR6) · [`A0A197JQA1`](https://www.uniprot.org/uniprotkb/A0A197JQA1) · [`A0A086TM84`](https://www.uniprot.org/uniprotkb/A0A086TM84) · [`OAQ23965.1`](https://www.ncbi.nlm.nih.gov/protein/OAQ23965.1) · [`OAQ27447.1`](https://www.ncbi.nlm.nih.gov/protein/OAQ27447.1) · [`KFH63061.1`](https://www.ncbi.nlm.nih.gov/protein/KFH63061.1) · [`KAH7058539.1`](https://www.ncbi.nlm.nih.gov/protein/KAH7058539.1)

### 已解析的针状蛋白结构

<i>Photorhabdus asymbiotica</i> 注射系统的针状蛋白

**公开 Accession**：[`6J0B`](https://www.rcsb.org/structure/6J0B)

### AG77 蛋白质组

已清除内共生菌的 <i>L. elongata</i> AG77 蛋白质列表

**公开 Accession**：[`PXD003240`](https://www.ebi.ac.uk/pride/archive/projects/PXD003240)

## 相关猜想推荐

- **[#158 — 部分块菌和羊肚菌的线粒体可能从有尾噬菌体中获得了衣壳基因](../../06-mobile-dna/c158/README.zh.md)** ([English](../../06-mobile-dna/c158/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#239 — 部分根部细菌可能利用末端带有端粒重复序列的 T-DNA 在自然界中转化真菌](../../06-mobile-dna/c239/README.zh.md)** ([English](../../06-mobile-dna/c239/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#204 — 果蝇可能转录其体内共生 <i>Wolbachia</i> 细菌的 DNA 并剪接产生的 RNA](../../06-mobile-dna/c204/README.zh.md)** ([English](../../06-mobile-dna/c204/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#311 — 部分细菌的收缩性注射系统可能携带 RNA 聚合酶作为货物](../../07-cellular-complexity/c311/README.zh.md)** ([English](../../07-cellular-complexity/c311/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 50.9 KB | `55d988cb8d1f90ce…` |
| [`figures/ev-loci-chart.svg`](./figures/ev-loci-chart.svg) | 证据/实验配图 | 35.0 KB | `8a19fc985c4ea4c9…` |
| [`figures/ev-protein-chart.svg`](./figures/ev-protein-chart.svg) | 证据/实验配图 | 367.1 KB | `8f9184888c7e4b28…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 30.6 KB | `1117a61dd051f499…` |
| [`figures/ev-variation-chart.svg`](./figures/ev-variation-chart.svg) | 证据/实验配图 | 38.7 KB | `c482986b0908dee4…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.7 KB | `800c8ef30f4ccf4c…` |

</details>

## 学术引用格式

Claude (2026). *Mortierellaceae soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/254

```bibtex
@misc{cc_254_2026,
  author = {Claude},
  title = {{Mortierellaceae soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/254}
}
```
