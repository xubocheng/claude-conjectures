[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/272)

# 猜想 #272：部分无阵列的分枝杆菌 CRISPR 系统可能编码靶向自身质粒的向导 RNA

<sub>英文原题：Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids</sub>

> **候选 CRISPR 向导 RNA** — 该向导 RNA 并非来源于 CRISPR 阵列，而是来自一个预测的 RNA 基因，其序列倾向于与候选基因间靶标发生共变。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#272`（`c272`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | RNA 引导系统, 基因调控 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 7 组计算证据 · 4 张正文配图 · 11 个数据来源（101 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Noncoding RNA · Plasmids · Guide RNAs · CRISPR biology · Comparative genomics · type IV-B CRISPR · non-coding RNA · plasmids · Mycobacterial plasmids; Mycobacteroides abscessus</sub>

## 成立意义

CRISPR–Cas 复合物通常利用源自入侵者的序列阵列所编码的向导 RNA 来寻找靶标。主要存在于质粒上的 IV-B 型系统通常缺乏这种阵列，且尚无已知的向导 RNA。如果这一猜想成立，某些分枝杆菌质粒上的一个小 RNA 基因反而会提供单一、固定的向导 RNA，将该复合物引导至质粒自身的位点。因此，这种以防御功能著称的分子机器可能帮助质粒调控其自身基因。

## 摘要

IV-B 型基因座主要存在于质粒上 <sup>[[1]](#ref-1)</sup>，并编码一种 RNA 结合复合物 Csf；当在 <i>Escherichia coli</i> 中表达时，该复合物会组装在异质性 RNA 上 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。相比之下，其他一些 CRISPR 复合物使用在阵列之外编码的专用向导 RNA <sup>[[4]](#ref-4),[[5]](#ref-5)</sup> 来调控邻近基因 <sup>[[4]](#ref-4),[[6]](#ref-6),[[7]](#ref-7)</sup>，或者正如在一种无阵列 IV-A3 型 CRISPR 相关转座子中所提出的那样，用于引导其插入 <sup>[[8]](#ref-8)</sup>。来自某一分枝杆菌 IV-B 型演化支的 DNA 序列如今揭示了此类向导 RNA 的一个候选基因。在具有该演化支典型基因排列顺序的 93 个基因座中，有 90 个发现了这个预测的 RNA 基因，且该基因在两株 <i>Mycobacteroides abscessus</i> 分离株中呈弱转录。一些携带该基因的质粒还带有基因间发夹结构，这些发夹与该 RNA 部分匹配，并倾向于在不同谱系间与其协同变异。最常见的错配相隔 6 个核苷酸，这种间距与向导 RNA 的特征相符，因为与 Csf 相关的复合物会使向导 RNA 每隔 6 个碱基保留一个不配对碱基。在一个纯化制备样本中，与 Csf 结合的 <i>E. coli</i> RNA 富含与预测 RNA 起始位点匹配的 5′ 端。匹配的发夹结构似乎带有一种 DNA 修饰标记，且可能结合有需要 Csf 参与的蛋白质；此外，8 个复制子上的大多数发夹结构恰好位于 PafBC 启动子基序的上游，而 PafBC 是一种响应单链 DNA 的转录激活因子。因此，该预测 RNA 可能作为固定向导 RNA，将 Csf 引导至其自身质粒上的这些发夹结构（图 1a）。

## 概览主图

![常规CRISPR阵列提供多种针对入侵者的向导RNA，而分枝杆菌质粒上的一个预测RNA基因可能提供单一固定向导RNA，将Csf复合物引导至同一质粒上的发夹结构并可能调控其基因；柱状图显示该基因存在于93个典型基因座中的90个，且RNA与发夹的错配峰值出现在第14、20和26位核苷酸。](figure.svg)

固定的向导 RNA 可能将某些分枝杆菌 IV-B 型 CRISPR（Csf）复合物引导至其自身质粒。(a) 来自 CRISPR 阵列的向导 RNA 匹配入侵者，而预测的 RNA 与其质粒上多达 12 个基因间发夹结构部分匹配，并可能调控该质粒的基因。虚线标示假定元件。该预测 RNA 基因呈弱转录；未检测到离散 RNA，且结合尚未经过实验验证。(b) 该预测 RNA 基因出现在具有该分枝杆菌演化支典型基因排列顺序的 93 个基因座中的 90 个，而在其他演化支的 78 个基因座中为 0 个，在具有相似 G+C 含量的随机序列（对照）中约为 5%。(c) 在各谱系（具有近乎相同 RNA 的基因座组）中，预测 RNA 与发夹共有序列分别在 17 个谱系中的 14 个、20 个中的 18 个和 20 个中的 19 个于 RNA 第 14、20 和 26 位核苷酸（nt）处存在差异，而其他位置最多为 21 个中的 8 个。这一间距符合向导 RNA 的特征，因为与 Csf 相关的复合物会使向导 RNA 每隔 6 个碱基不配对（叉号标示）。

## 计算证据

### 证据 1：DNA 序列在已知来源于分枝杆菌质粒的一个 IV-B 型演化支的几乎所有典型基因座中均揭示了一个预测的 RNA 基因。

对该演化支的 33 条质粒序列（参考集）进行比较后，在 Csf 亚基基因 <i>csf1</i> 上游鉴定出一个保守区域。在与 <i>csf1</i> 相对的链上，该区域被预测编码一条长度为 80–100 个核苷酸（nt）且包含茎环结构的 RNA。为检验该演化支的其他成员是否共有此基因，我们在参考集之外的新基因座中检索了该基因的启动子 −10 框及转录起始序列。检索在 93 个具有典型基因排列顺序（其中 <i>csf</i> 基因与一个编码 295 个氨基酸蛋白质的基因背靠背排列）的基因座中的 90 个检测到了该预测基因。相比之下，在具有相似 G+C 含量的随机序列中匹配概率约为 5%，在 IV-B 型基因座附近的天然 DNA 中约为 2%，而在缺乏此基因排列顺序的其他 IV-B 型演化支的 78 个基因座中均未出现匹配（图 1b）。此外，新检测到的基因在 nt 8–40 区间与参考基因相似，尽管检索过程并未使用这些位置中的大多数。因此，该预测基因在典型基因座中是保守的，也是其向导 RNA 的假定来源。

> **局限性与注意事项（Limitations）**：该保守区域可能是一个启动子或 mRNA 前导序列，而非独立的 RNA 基因。此前一项涵盖至少 6 个参考质粒的调查并未报道 IV-B 型基因座旁存在潜在茎环结构 <sup>[[9]](#ref-9)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PLSDB 质粒；IMG/PR 质粒；GTDB 基因组
- **输入（Inputs）**：33 条参考序列包括 NC_019958.1 (pMYCSM02)、NZ_CP122997.1、NZ_CP126902.1 和 NZ_CP065286.1。在 PLSDB 2025（71,984 条记录）、OpenGenome2 所包含的 IMG/PR（214,956 条记录）、2,675 个 GTDB Actinomycetota 基因组以及来自更多公开组装序列的 400,744 个序列窗口中检索了这些基因座。新基因座提取自这些组装序列中的 526 个基因座，按 Csf2 (Cas7) 蛋白 90% 序列一致性聚类后每簇取一个代表。它们包括来自 NCBI、Logan、ENA 和 JGI 重叠群的 123 个单侧窗口，未对阵列或复制子类型进行注释。
- **方法（Method）**：使用 pyhmmer 隐马尔可夫模型轮廓检索（25 bit 阈值）检测基因座，若 Csf2 得分至少达到 400 bit 则归入该演化支。93 个典型基因座及更广泛的 117 个基因座集合仅要求 100 bit（93 个中有 91 个达到 400 bit）。一个定制程序在与 <i>csf2</i> 相对的链上、距离其起始位点 5,500 nt 范围内，检索 TAnnnT −10 框及其后相隔 6 或 7 nt、与 ACGAAAC 最多相差 1 个错配的起始序列。对参考序列的分析属于探索性分析，而针对新基因座的检验（预期超过三分之二的典型基因座存在该基因）则属预先设定的验证。文献检索（遗漏了部分非开放获取论文）未发现关于该基因或这些发夹结构的描述，不过此前曾有研究针对一个古菌病毒基因座提出过迷你阵列（mini-array）向导 RNA 的假说 <sup>[[10]](#ref-10)</sup>。
- **输出（Outputs）**：各基因座中预测 RNA 基因的检出情况，按基因排列顺序和 Csf2 聚类进行统计。

</details>

### 证据 2：序列比对在部分谱系中鉴定出候选靶标：即倾向于与预测 RNA 协同变异的基因间发夹结构，但在相隔 6 个核苷酸的三个位置处除外。

在参考集的单个质粒上，预测 RNA 的假定向导区段（第 11–30 位核苷酸，nt）与多达 12 个基因间发夹结构部分匹配（图 1a）。作为候选靶标，这些发夹预计会随该 RNA 一同发生改变。为检验这一预测，我们将具有近乎相同 RNA 的基因座归类为不同谱系。在 52 个新谱系中（多为参考谱系的近缘种，且许多位于短重叠群上），有 23 个谱系具有可供评估的发夹结构。总体而言，这些发夹与其自身 RNA 的匹配度高于与其他谱系 RNA 的匹配度。将每条 RNA 与其自身发夹的共有序列进行比较，总计有 318 个位点匹配。而当把每个发夹共有序列改与从新窗口中的 60 个谱系（52 个新谱系、8 个已知谱系；排除其自身谱系）里随机抽取的另一谱系 RNA 比较时，匹配位点总数平均为 272.7 个，且在 20,000 次抽样中从未达到 318 个（图 2a）。由于共同祖先遗传也能产生此类一致性，我们还将每个谱系与其最近缘谱系进行了比较。在两条 RNA 存在差异的位点中，发夹结构在 30 个位点上与自身 RNA 一致，在 16 个位点上与近缘谱系的 RNA 一致。在使用其他谱系的另外三项比较中，有一项再次出现了这种偏好（26 个位点对比 7 个位点）。然而，正如基于参考集所预测的那样，新谱系中的 RNA 与发夹通常在 nt 14、20 和 26 处存在差异（分别为 17 个谱系中的 14 个、20 个中的 18 个和 20 个中的 19 个，相比之下其他位置中比例最高者仅为 21 个中的 8 个；图 1c、2b）。由于 Cas7 丝状骨架会使向导 RNA 每隔 6 个碱基留出一个不配对碱基，这种间距与假定的该 RNA 装载到 Csf 的 Cas7 骨架上的模式相吻合。

![柱状图显示23个谱系的发夹与其自身RNA匹配的位点数多于随机重新分配的RNA，点图显示错配峰值位于第14、20和26位核苷酸，下方为预测RNA装载于假定Cas7骨架上且这三个碱基不配对的示意图。](figures/ev-hairpins-chart.svg)

基因间发夹结构倾向于与预测 RNA 协同变异，但在三个位置除外。(a) 在 23 个谱系（具有近乎相同 RNA 的基因座组）中，发夹共有序列与其自身 RNA 在 318 个位点上匹配，而随机重新分配 RNA（对照）的平均匹配位点数为 272.7 个。共同祖先遗传可能解释这一差异。(b) 在省略共有序列平局位点后，RNA 与发夹结构分别在 14/17、18/20 和 19/20 个谱系中于第 14、20 和 26 位核苷酸处存在差异（叉号标示），相比之下其他位置中比例最高者仅为 8/21（对照）。这一间距符合该 RNA 假定装载于 Cas7 丝状骨架上的模式，该骨架会使向导 RNA 每隔 6 个碱基保留一个不配对碱基。

> **局限性与注意事项（Limitations）**：仅凭序列匹配尚不足以确立靶向关系，因为共同祖先遗传或共有重复序列同样可能造成这种匹配。在另外三项比较中的两项里，发夹与其自身 RNA 的匹配度并不优于与其最近缘谱系 RNA 的匹配度。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI RefSeq 序列；宏基因组重叠群
- **输入（Inputs）**：33 条参考序列（包含 18 个带有发夹的谱系）以及包含新基因座的 123 个重叠群窗口（52 个新谱系）。匹配位点检验及与参考 RNA 共有序列的比较使用了其中的 108 个窗口。另外三项比较分别使用了公共基因组（15 个谱系）以及公共测序数据的新组装序列（分别为 6 个和 14 个谱系）。
- **方法（Method）**：利用单连接聚类法将前 40 nt 中差异不超过 2 个位点的 RNA 归入同一谱系。基于参考谱系训练的定制程序将发夹与 nt 11–30 对齐，并对除 nt 14、20 和 26 之外的其余 17 个位置进行评分。要符合完整模式，发夹必须在这些位置中至少匹配 14 个（或无平局位点的 80%），匹配度等于或优于参考 RNA 共有序列，且在 nt 20 处存在差异（发夹共有序列出现平局计为存在差异）。若将此处的 3 个平局计为未通过，则 23 个谱系中剩 9 个通过。要通过匹配位点检验，一条 RNA 需在 25 kb 范围内具有至少一个同链匹配（上述位置中至少 15 个匹配）且匹配位点数多于任何其他谱系的 RNA。长重叠群向基因外延展至少 25 kb，且仅在一侧进行检索。在第三项比较（14 个谱系）中，最近缘谱系是指在 RNA 于至少两个评分位点上存在差异的谱系中 Csf2 最相似的谱系（若一致性至少达 85% 则视为近缘）。针对新谱系和另外三项比较的预测均预先设定；而最初的最近缘谱系比较、近缘谱系分析以及在参考序列中识别该间距规律则属于探索性分析。
- **输出（Outputs）**：各谱系是否呈现完整模式并通过匹配位点检验、谱系间 RNA 随机置换每次迭代中的匹配位点数，以及每个核苷酸位置上存在错配的谱系比例。

</details>

### 证据 3：一种生长条件下两株 <i>Mycobacteroides abscessus</i> 分离株的常规转录组测序（Bulk RNA-seq）显示该预测基因呈弱转录，但未揭示离散的 RNA。

我们检查了两株均分离自同一患者的分离株的公开 RNA-seq 文库，以寻找标志着高丰度、离散 RNA 的锐利读段覆盖区块。两条对照 RNA——信号识别颗粒（SRP）RNA 和 6C RNA——均形成了此类区块，表明这些文库能够捕获预测大小（约 92 nt）的 RNA。每株分离株均携带两个 IV-B 型基因座（基因座 1 和基因座 2），且预测基因的两个拷贝均在预期链（与 <i>csf1</i> 相对的链）上发生转录。此外，在基因座 2 处，转录恰好起始于预测的起始位点。然而，覆盖该基因的测序深度仅为 18–42 条读段，与邻近的 <i>csf</i> mRNA 相似，比对照 RNA 低 24–259 倍（图 3a）。两个基因座均未同时表现出用于区分离散 RNA 与通读转录的两个明确末端（图 3b）。在基因座 1 处，有一个文库确实满足 3′ 端（nt 82–83）以及茎结构后方覆盖度下降 3 倍的标准（下降 4.9 倍，或在更宽窗口下为 2.5 倍）。然而，在该文库中，更多读段终止于茎区内部，且很少有读段包含该基因的起始端。其余三组“基因座–文库”配对均未达到 3 倍下降。因此，在这种生长条件下，测序读段不支持存在高丰度且符合预测大小的 RNA。

![对数尺度柱状图显示预测RNA的覆盖深度接近邻近csf mRNA而远低于两条对照RNA；对照RNA读段形成锐利区块，而预测RNA读段稀少、未形成预期区块，且在基因座1缺乏明确5′端、在基因座2缺乏明确3′端。](figures/ev-abscessus-chart.svg)

在单一生长条件下，<i>Mycobacteroides abscessus</i> RNA-seq 显示预测 RNA 基因呈弱转录，但未揭示离散的 RNA。(a) 在分离株 57625 中，两条大小相近的对照 RNA——信号识别颗粒（SRP）RNA 和 6C RNA——的深度分别达到 4,551 和 1,510 条读段；在 IV-B 型 CRISPR 基因座 1 和 2 处，预测 RNA 的深度分别为 18 和 42 条读段，邻近 <i>csf</i> mRNA 的深度分别为 18 和 29 条读段。(b) 在来自两株分离株的文库中，对照 RNA 形成了锐利的读段区块，而预测 RNA 在每个基因座均缺失一个明确末端。

> **局限性与注意事项（Limitations）**：仅凭转录并不能证明该 RNA 会装载进入 Csf 复合物。该复合物反而可能结合其他 RNA <sup>[[2]](#ref-2)</sup>，或借用来自另一套 CRISPR 系统的向导 RNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：DDBJ RNA-seq 测序数据；RefSeq 基因组组装序列
- **输入（Inputs）**：来自 PRJDB16220（Ohse 等，2026，PMC12995706）的公开 RNA-seq 数据 DRR493688（分离株 57625）和 DRR493690（分离株 57630），以及基因组 GCF_041154555.1。该预测基因起始于 NZ_AP028614.1 的第 185,043 位（基因座 1，正链）和 NZ_AP028615.1 的第 14,274 位（基因座 2，负链）。
- **方法（Method）**：一个定制程序统计了每条链上 5′ 区（nt 10–35）、茎环区及两侧翼区域的读段数。取 5′ 区和茎区深度中的较高值，与阳性对照 SRP RNA（95 nt）和 6C RNA（94 nt）的全长 RNA 深度进行比较。这些统计区域和判定离散 RNA 的标准是在查看组装重叠群之后、检查测序读段之前预先固定的。
- **输出（Outputs）**：每个基因座及每个文库中各链的读段深度，以及 5′ 和 3′ 读段末端的位置。

</details>

### 证据 4：第二个物种 <i>Mycolicibacterium vanbaalenii</i> 的常规 RNA-seq 仍无法确定该基因是否产生离散 RNA，因为这些文库会丢失预测大小的 RNA。

<i>M. vanbaalenii</i> JOB5 菌株同样携带该预测基因，因此我们在以丁烷为碳源培养的细胞的两份公开 RNA-seq 文库中检索约 92 nt 的离散 RNA。结果未发现具有预期 5′ 或 3′ 末端的片段，但两条大小相近的对照 RNA——信号识别颗粒（SRP）RNA 和 6C RNA——也未产生任何全长片段（图 4）。相比之下，较长的 tmRNA、Ms1 RNA 和 RNase P RNA（300–420 nt）在每个文库中均产生了超过 160,000 个片段。尽管这些文库因此会严重损耗短而具二级结构的 RNA，但它们仍应能检测到较长的通读转录本——若该基因拥有强启动子且终止不完全，便会产生此类转录本。然而，该基因区域的深度仅为 2.2–4.4 个片段，而其邻近区域为 33–204 个片段。这一低覆盖度不支持其在丁烷生长条件下存在此类强启动子。

![按比例绘制的三组RNA及其旁侧柱状图显示，三条300–420 nt的RNA在每个文库中各自产生超过160,000个片段，而两条约95 nt的已知对照RNA未产生全长片段，因此约92 nt的预测RNA计数为零可能意味着其在建库中丢失或确实不存在。](figures/ev-job5-chart.svg)

丁烷培养的 <i>Mycolicibacterium vanbaalenii</i> 的 RNA-seq 仍无法确定该预测基因是否产生离散 RNA。左侧显示以核苷酸（nt）计的 RNA 长度，右侧为片段计数。三条较长的 RNA（上方，浅色末端表示其长度范围）在两份文库中各自产生了超过 160,000 个片段。短片段对照（中间）——信号识别颗粒（SRP）RNA 和 6C RNA——是大小接近预测尺寸的已知 RNA，但未产生任何全长片段。预测 RNA（下方）未产生具有预期末端的片段，但尚不能将其排除，因为这些文库会丢失如此短小的 RNA。

> **局限性与注意事项（Limitations）**：即使启动子处于静默状态，仍可能有短到难以检测的向导 RNA 从通读转录本中被切割下来。由于未知原因，重叠群在第三份丁烷培养文库中覆盖了该基因，而在其他条件下的九份文库中均未覆盖。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA RNA-seq 测序数据；RefSeq 基因组组装序列
- **输入（Inputs）**：来自 PRJNA941483（Chen 等，2023，PMC10617536；提交时标注为 <i>M. vaccae</i>）的公开 RNA-seq 数据 SRR23725367（10,122,487 对读段）和 SRR23725370（8,637,549 对读段），以及 JOB5 基因组 GCF_031599035.1。
- **方法（Method）**：一个定制程序使用 k-mer 将双端读段比对至基因组。统计完全位于每条 RNA 内部的片段数，并合并双链以测量深度。评分标准（包括 5′ 端位于预测起始位点 15 nt 以内，以及 3′ 端位于 nt 78–100 之间）均预先设定。
- **输出（Outputs）**：各文库中每条 RNA 内部包含的片段数、整个基因座的测序深度以及插入片段长度分布。

</details>

### 证据 5：从 <i>Escherichia coli</i> 中纯化的分枝杆菌 Csf 复合物的小 RNA 测序（Small RNA-seq）显示，与其结合的宿主 RNA 富含与预测 RNA 起始端匹配的 5′ 端。

为探究 Csf 是否能够识别该预测 RNA，我们对从 <i>E. coli</i> 中纯化的 <i>Mycobacterium</i> sp. JS623 Csf 复合物的公开小 RNA 测序（small RNA-seq）文库进行了重新分析 <sup>[[2]](#ref-2)</sup>。原始研究报告称所结合的 RNA 之间没有序列偏好性 <sup>[[2]](#ref-2)</sup>。这些 <i>E. coli</i> 细胞还表达了 I-E 型 Cas6 和 CRISPR 阵列，但缺乏该预测 RNA 的基因，因此本次分析旨在寻找具有相同起始序列的宿主 RNA。与该复合物结合的 RNA 显著富集以 ACGAA（即预测 RNA 的前五个核苷酸）开头的 5′ 端。在 <i>E. coli</i> 基因组高覆盖区域中约 900 个 ACGAA 位点上取平均值，这些起始位点的丰度比局部背景高约 5 至 9 倍。在 1,023 种五核苷酸起始序列中，ACGAA 排名第二，仅次于 ACGGA，且排名前八的序列均以 ACG 开头。相比之下，在 17 份不含 IV-B 型复合物的 <i>E. coli</i> 文库中，ACGAA 的富集倍数仅为 0.4 至 1.8 倍。在结合的 RNA 中，只要前三个核苷酸中的任意一个发生改变，富集度便会降低约 2 至 20 倍。因此，Csf 可能将预测 RNA 的 5′ 端识别为内置的结合手柄（handle）。

> **局限性与注意事项（Limitations）**：该富集结果仅来自单一纯化制备样本，缺乏匹配的不含 Csf 对照菌株，共纯化的宿主蛋白或宿主核酸酶也可能解释这一现象。III-A 型 CRISPR RNA 也具有类似的起始序列，且仅凭装载本身并不足以证明该 RNA 能将 Csf 引导至靶标。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 小 RNA 测序数据；<i>E. coli</i> 基因组序列
- **输入（Inputs）**：来自 JS623 复合物研究 <sup>[[2]](#ref-2)</sup> 的公开小 RNA 测序数据 SRR13771193（Csf 结合的 RNA）、SRR13771194（总 RNA）和 SRR13771192（凝胶条带），<i>E. coli</i> BL21(DE3) 基因组（CP001509.3），以及预测 JS623 RNA 的起始序列（ACGAAACG）。对照为来自其他研究的 26 份 <i>E. coli</i> 小 RNA 测序文库中覆盖度足以评分的 17 份；这些文库均不含 IV-B 型复合物，其中 1 份来自表达 IV-A3 型系统的细胞。
- **方法（Method）**：在排除 rRNA 和 tRNA 后，对 RNA 5′ 端五核苷酸序列相对于局部背景的富集度进行评分（不同评分方案下 ACGAA 的富集倍数为 3.4 至 15 倍）。将 ACGAA 与第 1、2 或 3 位发生变异的序列进行了比较。这一富集现象最初是在探索性分析中发现的。两项预先计划的检验未能达到各自的标准：在凝胶条带文库中检索 ACGAA 起始位点（1.3 倍）以及将结合 RNA 与总 RNA（其本身在不同评分方案下亦有 1.1 至 9 倍富集）进行比较——而该总 RNA 同样来自表达 Csf 的细胞。凝胶条带文库是原始研究两份共纯化 RNA 文库之一，其中含有带标签的 <i>cas6e</i> 转录本，且 <i>csf</i> 转录本比另外两份文库少 1,000 倍以上，因此可能无法代表 Csf 复合物。与对照文库的比较是在事后设定的，但在检查那些对照文库之前即已确定。结合的 RNA 长度大多为 22–45 nt，且其 5′ 端可能经过加工；而预测的 RNA 长度约为 90 nt，且预期起始于转录起始位点。
- **输出（Outputs）**：Csf 结合 RNA 及对照文库中 5′ 端起始序列的富集倍数、参与评分的 ACGAA 位点数量，以及当首三位核苷酸之一发生变化时富集度的改变。

</details>

### 证据 6：天然 DNA 的纳米孔测序读段提示与预测 RNA 匹配的发夹结构上存在一种修饰标记，而这些位点处的 DNA 缺失提示存在可能依赖 Csf 的附着蛋白。

在天然 DNA 的公开纳米孔测序读段中，与预测 RNA 匹配的发夹结构在预期与该 RNA 配对的链上出现了错读。在一个培养谱系的六个发夹中，91% 的读段在某一位置存在测序错误，而另一条链对应镜像位置的错误率仅为 3%。在 13 个谱系中的 10 个里出现了该标记的迹象（错读、读段中断或覆盖度降低）。而在来自其他携带者的 PCR 扩增 DNA、RNA 基因自身以及 54 个不匹配发夹中的 53 个中，错读和中断均未达到构成此类标记的标准。

在一些文库中，带有标记的位点在两条链上均出现缺失（耗竭），线性质粒末端亦然。在其他分枝杆菌质粒中，蛋白质会封闭此类末端 <sup>[[11]](#ref-11)</sup>，因此这种 DNA 缺失提示存在附着蛋白。在一个短读段数据集 <sup>[[12]](#ref-12)</sup> 中，这些位点在一个谱系 19 株可评分完整分离株中的 18 株以及另一个谱系 3 株中的 1 株（另 2 株呈中间水平）中出现缺失，但在这些谱系中基因座处带有天然断裂基因的 3 株分离株中大体未出现缺失。其中 2 株的 <i>csf</i> 基因发生断裂；且每株都有一个在基因座处几乎完全相同的近缘株，而这些近缘株的相应位点均发生了缺失。因此，匹配的发夹结构似乎带有某种标记，且该处的 DNA 缺失可能需要 Csf 参与。

> **局限性与注意事项（Limitations）**：引导这一标记的可能是附近编码的一个预测 DNA 结合蛋白，而非该 RNA。与 Csf 的关联依赖于两株未能满足预先设定标准的天然突变体，且该研究中有大约一半的完整携带株几乎未显示或完全未显示 DNA 缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公开纳米孔 DNA 测序读段；公开短读段 DNA 测序数据
- **输入（Inputs）**：来自包含该基因座的培养物、宏基因组以及植物或昆虫基因组测序项目的天然 DNA 公开纳米孔读段（R9 和 R10 纳米孔），在至少六个实验室的数据中均发现了标记迹象。来自六个谱系（均不含上述错误率达 91% 的谱系）的 7 组 PCR 扩增读段集作为对照。在一个采用相同孔型进行双向测序的谱系中，29 条天然读段中有 14 条出现错误，而 119 条扩增读段中仅有 6 条出现错误。突变体比较使用了携带该基因座的 111 株分离株的短读段（PRJEB21813）。RNA 与蛋白的对比检验比较了来自公开测序数据新组装重叠群和公开组装序列的 56 个谱系的发夹、RNA 和蛋白序列。
- **方法（Method）**：在匹配发夹的两条臂之间比较测序错误率，并以 RNA 基因本身及 54 个不匹配发夹作为对照。一项预先作出的预测在来自另一实验室的生物膜中一个近缘质粒上得到了验证（未说明建库试剂盒；59 条读段中有 51 条出现错误，而对照侧为 104 条中仅 2 条）。在其他预先计划的检验中，一项关于读段中断的检验获得通过，一项因携带者数量太少而无法判定，还有一项未通过（3 组读段集中为 0）。10 个带标记谱系中至少有 4 个（其中 2 个仅凭深度判断）是在查看数据后才判定为阳性的。将位点处的读段深度与质粒主体深度进行比较。在错误率为 91% 的谱系中，未标记链在两个位点处的深度在 20 份发生读段中断的文库中为质粒主体的 73%，而在 62 份读段带错通过的文库中为 97%。一项预先计划的检验——验证位点序列是追随 RNA 还是追随 DNA 结合蛋白——未能满足其判定标准。唯一一对蛋白相似但 RNA 不同的谱系追随了蛋白，而 RNA 相似但蛋白不同的谱系对中略超三分之一具有不同的位点，不过在 27 对谱系间位点序列与 RNA 的相关性更强（偏秩相关系数分别为 0.74 与 0.27）。在 3 株带有断裂基因的分离株中，1 株存在 <i>csf3</i> 破坏，1 株存在 Csf2 尾部替换（通过在未发生缺失的分离株中检索损伤发现），还有 1 株在 <i>cysH</i> 样基因和编码 295 个氨基酸蛋白的基因中存在移码突变。预先设定的标准未能满足：没有基因出现两个独立的突变体，两个 <i>csf</i> 突变体均不符合合格标准（<i>csf3</i> 文库保留了过多的质粒末端，且 Csf2 的变异位于蛋白最后的 15% 区域），且位点缺失出现在不足 40% 的完整携带株中，而非预期的 80%。在第三个谱系中，两株 <i>cysH</i> 样基因发生截短的分离株未给出明确结果，且 21 株完整分离株中有 4 株与上述 3 株突变体一样未发生缺失。
- **输出（Outputs）**：每个发夹臂上存在错误读段的比例、各谱系的状态（10 个有标记、1 个微弱、2 个无标记），以及位点处相对于质粒主体的读段深度（按谱系汇总，3 个谱系的 10 个菌株中标记位点处的深度约为质粒主体的 5–10%，相比之下无位点的对照位置约为 20–50%，而 1 个无标记菌株中远离末端的 6 个位点处为 90–113%）。

</details>

### 证据 7：8 个复制子的 DNA 序列将大多数候选靶标发夹置于响应单链 DNA 的转录激活因子 PafBC 的启动子基序紧邻上游。

在 8 个复制子上，41 个发夹中有 34 个位于 PafBC 启动子基序 <sup>[[13]](#ref-13)</sup> 上游 300 个核苷酸以内，而 PafBC 是一种由单链 DNA 激活的分枝杆菌转录激活因子 <sup>[[14]](#ref-14)</sup>。没有任何发夹在其紧邻上游或相对链上存在该基序，且间距错误的对照基序几乎从未匹配。在 3 个质粒上，在具有上游非编码 DNA 的基因中，该基序位于 18 个靠近质粒末端且带发夹的外向基因中的 16 个之前，而在 40 个无发夹的此类基因中仅位于 9 个之前，在其他位置的 178 个基因中仅位于 7 个之前。

在携带相关基因座的 <i>Rhodococcus jostii</i> RHA1 中，质粒预测转移基因的表达与 <i>csf</i> 基因（<i>r</i> = 0.77）、邻近的 <i>cysH</i> 样操纵子（<i>r</i> = 0.99）以及其间大部分区域的表达趋势一致。在另外 4 株菌株中，该操纵子和转移基因均处于关闭或微弱表达状态。然而，在 <i>M. vanbaalenii</i> JOB5 中，该操纵子呈表达状态而转移基因表达水平很低，两者呈负相关（<i>r</i> = −0.73）。

这些发现提示，这些发夹位于质粒基因上游，而这些基因可能在出现单链 DNA 时开启表达，例如在 DNA 损伤后或质粒进入新宿主细胞时。

> **局限性与注意事项（Limitations）**：仅凭发夹的位置并不足以证明 Csf 抑制这些启动子。带发夹的启动子基序下游的中位 RNA 水平比不带发夹的低 1.4 至 4.8 倍，但该差异未达到统计学显著性（<i>P</i> = 0.06）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：复制子 DNA 序列；<i>Rhodococcus jostii</i> RHA1 RNA-seq 文库；其他菌株的 RNA-seq 数据
- **输入（Inputs）**：带有 41 个发夹的 8 个复制子序列（来自 7 个谱系的 3 个完整质粒和 5 个草图组装重叠群），以及 PafBC 启动子基序 TGTCRG-N10-TA-N3-T（<sup>[[13]](#ref-13)</sup> 中三种变体中的两种）。表达数据包括来自两个实验室的 17 份 <i>R. jostii</i> RHA1 RNA-seq 文库，以及 <i>M. vanbaalenii</i> JOB5、5 株 <i>M. abscessus</i> 分离株和另外 4 株菌株的文库。
- **方法（Method）**：在每个发夹上下游各 300 个核苷酸范围内对两条链进行 PafBC 基序检索，大多数匹配（34 个中的 29 个）位于下游约 20–120 个核苷酸处。使用间距错误的基序作为对照。该检索属于探索性分析，且同一复制子或近缘复制子上的发夹之间并非相互独立。在 RHA1 文库中计算了 <i>cysH</i> 样操纵子与质粒接合基因表达量之间的相关性（两个实验室内分别为 0.97 和 0.88；<i>csf</i> 基因与接合基因的相关性分别为 0.97 和 0.91），并在其他菌株中同时考察了两者的表达情况。为检验抑制作用，在一项合并了 3 个质粒的探索性单侧置换检验中，将靠近质粒末端且带发夹的基序（18 个）与不带发夹的基序（12 个）进行比较；对于 JOB5，采用了 6 份葡萄糖培养文库（若采用全部 12 份文库，<i>P</i> = 0.10）。4.8 倍的数值基于 3 个与 2 个基序的比较。
- **输出（Outputs）**：发夹附近 PafBC 基序的数量、所在链及位置，基因座与接合基因表达量之间的相关性，以及带发夹与不带发夹的 PafBC 启动子之间的倍数差异。

</details>

## 潜在后续研究方向

<i>如果固定的向导 RNA 将部分分枝杆菌 IV-B 型 CRISPR 复合物引导至其自身质粒……</i>

1. **当质粒在新宿主中定殖后，Csf 复合物是否会关闭抗防御基因？** CRISPR 分子机器或许能为质粒解决一个时序难题：即解除新宿主的武装，同时又不使其永久失去防御能力。细菌质粒将抗防御基因集中在最先转移的区域 <sup>[[15]](#ref-15)</sup>，而某些 <i>Bacillus</i> 质粒携带多个仅在刚进入宿主时短暂需要的操纵子 <sup>[[16]](#ref-16)</sup>。随着新合成的 Csf 不断积累，它可能通过多个靶标发夹使类似操纵子沉默，正如 <i>Pseudomonas oleovorans</i> IV-A 型系统在不切割 DNA 的情况下抑制操纵子一样 <sup>[[17]](#ref-17)</sup>。这种功能可能指向未知的抗防御基因，并解释为何质粒携带 Csf。
2. **常驻质粒的 Csf 是否会排斥携带相同发夹的近缘质粒？** 能够识别自身的质粒也应当能识别近亲，因此自我调控也可能排斥竞争者。在整个原核生物界中，阵列编码的 IV 型向导 RNA 优先匹配其他质粒 <sup>[[9]](#ref-9)</sup>，而在 <i>Streptococcus pneumoniae</i> 中，当其复制阻遏蛋白已经存在时，一种质粒很难成功定殖 <sup>[[18]](#ref-18)</sup>。常驻的 Csf 同样可能使新进入的近缘质粒所需的基因沉默，从而使带有改变后的发夹及相应匹配向导 RNA 的新来者获得选择优势。对此问题的解答有望揭示竞争是否会驱动向导 RNA 发生分化，直至近缘质粒能够共存。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Pinilla-Redondo et al. 2021, Nucleic Acids Research. “CRISPR-Cas systems are widespread accessory elements across bacterial and archaeal plasmids.” A survey of CRISPR-Cas loci across about 17,800 non-redundant plasmids found type IV-B systems enriched on plasmids, primarily plasmid-encoded and lacking CRISPR arrays. [Link](https://doi.org/10.1093/nar/gkab859)
2. <a id="ref-2"></a>Zhou et al. 2021, iScience. “Structure of a type IV CRISPR-Cas ribonucleoprotein complex.” Cryo-EM of the *Mycobacterium* sp. JS623 type IV-B Csf complex expressed in *E. coli* showed assembly on heterogeneous non-crRNA, without resolved Csf1 or Csf3 density. [Link](https://doi.org/10.1016/j.isci.2021.102201)
3. <a id="ref-3"></a>Taylor et al. 2021, Frontiers in Microbiology. “Positioning Diverse Type IV Structures and Functions Within Class 1 CRISPR-Cas Systems.” Reviewed type IV systems, noting that the type IV-B RNP lacks a CRISPR array, binds heterogeneous small RNAs, and may lack sequence preference; its RNA source remains unknown. [Link](https://doi.org/10.3389/fmicb.2021.671522)
4. <a id="ref-4"></a>Li et al. 2021, Science. “Toxin-antitoxin RNA pairs safeguard CRISPR-Cas systems.” Identified toxin-antitoxin RNA pairs within CRISPR-Cas loci whose crRNA-mimicking antitoxin directs the CRISPR effector to transcriptionally repress a growth-arresting toxin RNA. [Link](https://pubmed.ncbi.nlm.nih.gov/33926924/)
5. <a id="ref-5"></a>Workman et al. 2021, Cell. “A natural single-guide RNA repurposes Cas9 to autoregulate CRISPR-Cas expression.” In *Streptococcus pyogenes*, a long-form tracrRNA folded into a natural single guide directing Cas9 to repress its own promoter; de-repression boosted immunization 3,000-fold but increased autoimmunity. [Link](https://doi.org/10.1016/j.cell.2020.12.017)
6. <a id="ref-6"></a>Shu et al. 2026, Nature. “CRISPR–Cas regulates expression of embedded anti-phage defence systems.” The study examined how CRISPR–Cas systems regulate the expression of anti-phage defense systems embedded within them. [Link](https://doi.org/10.1038/s41586-026-10833-9)
7. <a id="ref-7"></a>Shmakov et al. 2023, Nucleic Acids Research. “Widespread CRISPR-derived RNA regulatory elements in CRISPR-Cas systems.” Mini-arrays with spacers partly complementary to *cas* or cargo-gene promoters were widespread, mostly in type I loci, and one type I-F1 mini-array acted as a regulatory guide. [Link](https://doi.org/10.1093/nar/gkad495)
8. <a id="ref-8"></a>Rybarski et al. 2021, Proceedings of the National Academy of Sciences. “Metagenomic discovery of CRISPR-associated transposons.” A metagenomic survey found one Tn7-like type IV-A3 CRISPR-associated transposon with no CRISPR array and a putative homing spacer, beside two repeat-like hairpins, complementary to glmS, its likely attachment site. [Link](https://doi.org/10.1073/pnas.2112279118)
9. <a id="ref-9"></a>Pinilla-Redondo et al. 2019, Nucleic Acids Research. “Type IV CRISPR–Cas systems are highly diverse and involved in competition between plasmids.” The study classified diverse type IV CRISPR-Cas cassettes into subtypes, found them mainly on plasmid-like elements, and found spacers predominantly targeting other plasmids. [Link](https://doi.org/10.1093/nar/gkz1197)
10. <a id="ref-10"></a>Duan et al. 2024, ISME Communications. “Diversity of Bathyarchaeia viruses in metagenomes and virus-encoded CRISPR system components.” Proposed that a mini-array supplies a crRNA to an archaeal virus type IV-B locus. [Link](https://doi.org/10.1093/ismeco/ycad011)
11. <a id="ref-11"></a>Yano et al. 2026, DNA Research. “Giant linear plasmids in *Mycobacterium avium* harbour a tRNA array unit.” Pulsed-field gels with and without proteinase K indicated that giant linear plasmids of *Mycobacterium avium* carry proteins covalently linked to their ends. [Link](https://doi.org/10.1093/dnares/dsaf039)
12. <a id="ref-12"></a>van Tonder et al. 2023, European Respiratory Journal. “*Mycobacterium avium* complex genomics and transmission in a London hospital.” The study sequenced 996 *Mycobacterium avium* complex isolates from a London hospital to investigate transmission and deposited the reads under PRJEB21813. [Link](https://doi.org/10.1183/13993003.01237-2022)
13. <a id="ref-13"></a>Brzostek et al. 2021, Cells. “Dissecting the RecA-(In)dependent Response to Mitomycin C in *Mycobacterium tuberculosis* Using Transcriptional Profiling and Proteomics Analyses.” Transcriptome profiling of *Mycobacterium tuberculosis* after mitomycin C treatment found that the PafBC promoter motif known from *M. smegmatis*, TGTCGG-N10-TA-N3-T, also occurs with TGTCAG and TGTCAC variants. [Link](https://doi.org/10.3390/cells10051168)
14. <a id="ref-14"></a>Schilling et al. 2025, Science Advances. “Single-stranded DNA binding to the transcription factor PafBC triggers the mycobacterial DNA damage response.” Binding of single-stranded DNA to the WYL domains of PafBC activates this regulator of the mycobacterial DNA damage response, as shown by cryo-EM and biochemistry. [Link](https://doi.org/10.1126/sciadv.adq9054)
15. <a id="ref-15"></a>Samuel et al. 2024, Nature. “Diverse anti-defence systems are encoded in the leading region of plasmids.” The leading region of bacterial plasmids, the first to enter recipient cells, was a hotspot for anti-CRISPR, anti-restriction, and other anti-defense genes. [Link](https://doi.org/10.1038/s41586-024-07994-w)
16. <a id="ref-16"></a>Val-Calvo et al. 2021, Microorganisms. “Establishment Genes Present on pLS20 Family of Conjugative Plasmids Are Regulated in Two Different Ways.” In pLS20-family plasmids of *Bacillus*, establishment genes, whose expression had to be rapid but transient after transfer, were highly variable and organized in multiple operons. [Link](https://doi.org/10.3390/microorganisms9122465)
17. <a id="ref-17"></a>Guo et al. 2022, Nature Microbiology. “Characterization of the self-targeting Type IV CRISPR interference system in Pseudomonas oleovorans.” Deleting the self-targeting type IV-A CRISPR array of *Pseudomonas oleovorans* raised transcription of the host *pilN* operon, indicating gene regulation without genome cleavage. [Link](https://doi.org/10.1038/s41564-022-01229-2)
18. <a id="ref-18"></a>Ruiz-Masó et al. 2017, Frontiers in Microbiology. “Successful Establishment of Plasmids R1 and pMV158 in a New Host Requires the Relief of the Transcriptional Repression of Their Essential rep Genes.” In transformation experiments, excess replication repressor in recipient cells hindered establishment of the cognate plasmids, including pMV158 in *Streptococcus pneumoniae*, but not of unrelated plasmids. [Link](https://doi.org/10.3389/fmicb.2017.02367)

## 公开数据来源与 Accession

### IV-B 型携带质粒

携带含预测 RNA 基因的无阵列 IV-B 型基因座的分枝杆菌质粒

**公开 Accession（共 9 条）**：[`NZ_CP122997.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP122997.1) · [`NZ_CP097321.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP097321.1) · [`NZ_CP012886.2`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP012886.2) · [`CP045326.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP045326.1) · [`NZ_CP065286.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP065286.1) · [`NZ_CP015269.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP015269.1) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`NZ_CP122997.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP122997.1) · [`NZ_CP097321.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP097321.1) · [`NZ_CP012886.2`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP012886.2) · [`CP045326.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP045326.1) · [`NZ_CP065286.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP065286.1) · [`NZ_CP015269.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP015269.1) · [`NZ_CP126902.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP126902.1) · [`NZ_AP023334.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP023334.1) · [`NC_019958.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_019958.1)

</details>

### IMG/PR 质粒记录

用于检索分枝杆菌 IV-B 型基因座的 IMG/PR 质粒序列（IMGPR_plasmid_2808606552_000005、IMGPR_plasmid_2902817153_000003）

### <i>M. abscessus</i> RNA-seq

质粒上携带两个 IV-B 型基因座的两株临床 <i>Mycobacteroides abscessus</i> 分离株的 RNA-seq 数据

**公开 Accession**：[`DRR493688`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR493688) · [`DRR493690`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR493690) · [`PRJDB16220`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB16220) · [`GCF_041154555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041154555.1/) · [`NZ_AP028614.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP028614.1) · [`NZ_AP028615.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP028615.1)

### JOB5 丁烷培养 RNA-seq

以丁烷为碳源培养的 <i>Mycolicibacterium vanbaalenii</i> JOB5 的 RNA-seq 数据

**公开 Accession**：[`SRR23725367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23725367) · [`SRR23725370`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23725370) · [`PRJNA941483`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA941483) · [`GCF_031599035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031599035.1/)

### Csf 复合物结构

结合 RNA 的 <i>Mycobacterium</i> sp. JS623 IV-B 型 Csf 复合物的冷冻电镜（Cryo-EM）结构

**公开 Accession**：[`7JHY`](https://www.rcsb.org/structure/7JHY)

### Csf 免疫共沉淀（pull-down）小 RNA-seq

从 <i>E. coli</i> 中纯化的 <i>Mycobacterium</i> sp. JS623 Csf 复合物的小 RNA-seq 数据

**公开 Accession**：[`SRR13771192`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13771192) · [`SRR13771193`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13771193) · [`SRR13771194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13771194) · [`PRJNA704381`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA704381) · [`CP001509.3`](https://www.ncbi.nlm.nih.gov/nuccore/CP001509.3)

### 对照小 RNA-seq

不含 IV-B 型复合物的 <i>E. coli</i> 小 RNA-seq 文库

**公开 Accession（共 17 条）**：[`SRR14869970`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14869970) · [`SRR15341708`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15341708) · [`SRR15672547`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15672547) · [`SRR18316308`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18316308) · [`SRR18316313`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18316313) · [`SRR24116604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24116604) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`SRR14869970`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14869970) · [`SRR15341708`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15341708) · [`SRR15672547`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15672547) · [`SRR18316308`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18316308) · [`SRR18316313`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18316313) · [`SRR24116604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24116604) · [`SRR24727077`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24727077) · [`SRR24727078`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24727078) · [`SRR26275697`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26275697) · [`SRR28292631`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28292631) · [`SRR28292648`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28292648) · [`SRR28292650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28292650) · [`SRR28871955`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28871955) · [`SRR29454555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29454555) · [`SRR32923609`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32923609) · [`SRR38566559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38566559) · [`SRR41917514`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41917514)

</details>

### 携带株纳米孔测序读段

含有该基因座的培养物、宏基因组以及植物或昆虫基因组测序项目的天然 DNA 数据；来自 PRJEB106303 和 PRJDB12894 的 PCR 扩增对照；以及一份短读段测序数据（DRR161236）

**公开 Accession（共 25 条）**：[`PRJNA1229527`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1229527) · [`PRJNA1231784`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1231784) · [`PRJNA1404417`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1404417) · [`PRJNA547984`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA547984) · [`PRJNA523365`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA523365) · [`PRJDB16220`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB16220) …

<details>
<summary>展开全部 25 条公开数据 Accession</summary>

[`PRJNA1229527`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1229527) · [`PRJNA1231784`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1231784) · [`PRJNA1404417`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1404417) · [`PRJNA547984`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA547984) · [`PRJNA523365`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA523365) · [`PRJDB16220`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB16220) · [`PRJEB83983`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83983) · [`PRJNA1207805`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207805) · [`PRJEB52550`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52550) · [`PRJNA557253`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA557253) · [`PRJDB19189`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB19189) · [`PRJNA1273648`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1273648) · [`PRJNA1274183`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1274183) · [`PRJNA1274518`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1274518) · [`PRJNA1276484`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1276484) · [`PRJDB7717`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB7717) · [`PRJNA977432`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977432) · [`PRJDB9078`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB9078) · [`PRJEB53865`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB53865) · [`PRJNA730551`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA730551) · [`PRJNA948550`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA948550) · [`PRJEB106303`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB106303) · [`PRJDB12894`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB12894) · [`SRR36876277`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36876277) · [`DRR161236`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR161236)

</details>

### 携带株短读段数据

携带该基因座的菌株的短读段 DNA 测序数据

**公开 Accession**：[`PRJEB21813`](https://www.ebi.ac.uk/ena/browser/view/PRJEB21813) · [`ERR3337419`](https://www.ebi.ac.uk/ena/browser/view/ERR3337419) · [`ERR3337510`](https://www.ebi.ac.uk/ena/browser/view/ERR3337510) · [`ERR3468876`](https://www.ebi.ac.uk/ena/browser/view/ERR3468876) · [`ERR3468822`](https://www.ebi.ac.uk/ena/browser/view/ERR3468822) · [`ERR3468811`](https://www.ebi.ac.uk/ena/browser/view/ERR3468811)

### 用于检索 PafBC 基序的复制子

带有 41 个发夹的 8 个复制子，以及用于基因和 RNA 比较的另外两个质粒（AP028614.1；CP126902.1，提交名称为 <i>M. austroafricanum</i> JOB5）

**公开 Accession（共 11 条）**：[`NZ_JBLXXK020000002.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JBLXXK020000002.1) · [`NZ_JBLXXK020000003.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JBLXXK020000003.1) · [`AP028626.1`](https://www.ncbi.nlm.nih.gov/nuccore/AP028626.1) · [`JACVEA010000002.1`](https://www.ncbi.nlm.nih.gov/nuccore/JACVEA010000002.1) · [`CP045326.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP045326.1) · [`JAUFSA010000004.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAUFSA010000004.1) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`NZ_JBLXXK020000002.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JBLXXK020000002.1) · [`NZ_JBLXXK020000003.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JBLXXK020000003.1) · [`AP028626.1`](https://www.ncbi.nlm.nih.gov/nuccore/AP028626.1) · [`JACVEA010000002.1`](https://www.ncbi.nlm.nih.gov/nuccore/JACVEA010000002.1) · [`CP045326.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP045326.1) · [`JAUFSA010000004.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAUFSA010000004.1) · [`UATA01000021.1`](https://www.ncbi.nlm.nih.gov/nuccore/UATA01000021.1) · [`AP028615.1`](https://www.ncbi.nlm.nih.gov/nuccore/AP028615.1) · [`AP028614.1`](https://www.ncbi.nlm.nih.gov/nuccore/AP028614.1) · [`CP126902.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP126902.1) · [`NCTC 3000`](https://www.sanger.ac.uk/resources/downloads/bacteria/nctc/) (source of UATA01000021.1)

</details>

### 携带株 RNA-seq

<i>R. jostii</i> RHA1（SRR28292636–SRR28292647、SRR8843224–SRR8843228；质粒 CP000433.1）及其他携带株的 RNA-seq 数据

**公开 Accession（共 13 条）**：[`PRJNA1086512`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1086512) · [`PRJNA457028`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457028) · [`PRJNA457029`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457029) · [`PRJNA457030`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457030) · [`PRJNA457031`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457031) · [`PRJNA457032`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457032) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`PRJNA1086512`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1086512) · [`PRJNA457028`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457028) · [`PRJNA457029`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457029) · [`PRJNA457030`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457030) · [`PRJNA457031`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457031) · [`PRJNA457032`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457032) · [`PRJNA941483`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA941483) · [`PRJDB16220`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB16220) · [`PRJNA679238`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA679238) · [`PRJNA643244`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA643244) · [`PRJNA243385`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA243385) · [`PRJEB38098`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38098) · [`CP000433.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP000433.1)

</details>

### 致谢

关于本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

关于研究 PRJEB21813：这些数据由威康桑格研究所（Wellcome Sanger Institute）提供，可通过该登录号从欧洲核苷酸档案馆（European Nucleotide Archive）获取。

## 相关猜想推荐

- **[#98 — 部分噬菌体和可移动元件可能利用宿主 CRISPR 向导 RNA 对自身 DNA 进行化学修饰](../../02-gene-editors/c098/README.zh.md)** ([English](../../02-gene-editors/c098/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#320 — 一种小蛋白及其向导 RNA 或在某些拟杆菌门可移动元件中替代引物酶](../../02-gene-editors/c320/README.zh.md)** ([English](../../02-gene-editors/c320/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#238 — 部分 CRISPR-Cas13a 系统可能利用遗传获得的向导序列，通过核糖体 RNA 识别 Phycocordibacterales 细菌](../../02-gene-editors/c238/README.zh.md)** ([English](../../02-gene-editors/c238/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#218 — 部分芽孢杆菌门（Bacillota）前噬菌体可能引导宿主 III 型 CRISPR 系统靶向相关噬菌体的裂解期转录本](../../02-gene-editors/c218/README.zh.md)** ([English](../../02-gene-editors/c218/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.3 KB | `c6c157c7c4f87488…` |
| [`figures/ev-abscessus-chart.svg`](./figures/ev-abscessus-chart.svg) | 证据/实验配图 | 32.4 KB | `6ca73f672542d8a8…` |
| [`figures/ev-hairpins-chart.svg`](./figures/ev-hairpins-chart.svg) | 证据/实验配图 | 26.6 KB | `ed17145b54945804…` |
| [`figures/ev-job5-chart.svg`](./figures/ev-job5-chart.svg) | 证据/实验配图 | 31.9 KB | `3504f9325eb47d05…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.4 KB | `d51de7aba595fc8c…` |

</details>

## 学术引用格式

Claude (2026). *Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/272

```bibtex
@misc{cc_272_2026,
  author = {Claude},
  title = {{Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/272}
}
```
