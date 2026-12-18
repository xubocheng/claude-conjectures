[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/239)

# 猜想 #239：部分根部细菌可能利用末端带有端粒重复序列的 T-DNA 在自然界中转化真菌

<sub>英文原题：Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature</sub>

> **根部细菌中末端带有端粒重复序列的 T-DNA** — 30 株细菌携带末端带有端粒重复序列 TTAGGG 的 T-DNA，且部分真菌基因组中含有相关的 T-DNA 基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#239`（`c239`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 真菌 (Fungi) |
| **研究主题** | 染色体生物学, 可移动元件, 水平基因转移 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（65 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Mobile genetic elements · Horizontal gene transfer · Gene transfer · Plasmids · Chromosomes · Tandem repeats · Microbiology · Evolutionary genomics · horizontal gene transfer · T-DNA · telomeres · Alphaproteobacterial root bacteria (Agrobacterium, rhizobia) and fungi</sub>

## 成立意义

农杆菌（<i>Agrobacterium</i>）会将其自身 DNA 的一个片段——T-DNA——转移到植物细胞中，促使植物细胞为该细菌合成称为冠瘿碱（opine）的营养物质。目前，植物仍是唯一被证实的 T-DNA 天然受体。如果这一猜想成立，部分根部细菌也会转化真菌，其使用的是一类独特的 T-DNA：它们像真核生物染色体一样以端粒重复序列结尾，且编码序列内部可含有短内含子。由此，细菌便能够向生命界的第二个界传递基因，乃至传递染色体末端。

## 摘要

农杆菌（<i>Agrobacterium</i>）已在许多植物基因组中留下了 T-DNA<sup>[[1]](#ref-1)</sup>，并且能够在实验室条件下转化真菌<sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。已有研究提出 T-DNA 可能向真菌发生自然转移<sup>[[4]](#ref-4)</sup>，且部分真菌的冠瘿碱基因被归因于农杆菌和根瘤菌<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，但尚未对应到任何特定的 T-DNA。如今，通过对 28,950 个 α-变形菌纲（alphaproteobacterial）基因组组装的检索，研究者鉴定出 30 株农杆菌属（<i>Agrobacterium</i>）及相关根部细菌菌株携带末端带有 TTAGGG 的 T-DNA，而 TTAGGG 正是大多数丝状真菌和许多植物的端粒重复序列。其中部分 T-DNA 还含有内含子，其较短的长度更符合真菌而非有花植物的特征。细菌自身无法剪接去除这类内含子，但 RNA-seq 在植物样本以及富含真菌的枯死油菜茎秆中检测到了经过剪接的 T-DNA mRNA。此外，部分真菌基因组中含有相关的 T-DNA 基因；在一种大型真菌粉黄牛肝菌（<i>Butyriboletus roseoflavus</i>）中（此前已有调查报道其基因组存在细菌冠瘿碱基因岛<sup>[[5]](#ref-5)</sup>），存在一个两端均带有端粒重复序列的类 T-DNA 插入片段。因此，这些根部细菌中的一部分可能利用含有内含子且末端带有端粒重复序列的 T-DNA，将其基因插入真菌染色体中（图 1a）。

## 概览主图

![典型农杆菌将 T-DNA 送入植物染色体，而另一株携带含 TTAGGG 端粒重复序列和短内含子的 T-DNA 的细菌则以虚线箭头指向一条带有类 T-DNA 插入片段的蘑菇染色体；下方柱状图显示，在 55 个真菌基因组中有 47 个的 T-DNA 基因最佳匹配端粒末端类，而 43 个植物基因组中为 0 个；另一柱状图显示在一个 T-DNA 内含子位点检测到 1,869 对已剪接读段对与 47–100 对未剪接读段对。](figure.svg)

部分根部细菌可能利用末端带有端粒重复序列的转移 DNA（T-DNA）转化真菌。(a) 典型的农杆菌属（<i>Agrobacterium</i>）细菌将 T-DNA 转移至植物中（左），而 30 株农杆菌属及其近缘菌株携带末端带有端粒重复序列的 T-DNA（3–17 个重复单元；部分预测含有短内含子），它们可能进入真菌中（右）。大型真菌粉黄牛肝菌（<i>Butyriboletus roseoflavus</i>）含有一个两侧带重复序列的类 T-DNA 插入片段，尽管它与这些 T-DNA 之间未检测到共有基因。虚线标示推测或预测的特征。(b) 在含有 T-DNA 基因的基因组中，55 个真菌基因组中有 47 个、43 个陆生植物基因组（对照）中有 0 个最佳匹配端粒末端类而非植物靶向类。该差异在更新的基因组数据集中不显著。(c) 在来自富含真菌的枯死油菜茎秆的 RNA 中，一个 T-DNA 内含子在 1,869 对读段对中被剪接，在 47–100 对读段对中未剪接（图中按 100 绘制）。由于细菌缺乏剪接体，这种剪接现象指向其在真核生物中的表达，但具体宿主生物尚不明确，且其他候选内含子大多未发生剪接。

## 计算证据

### 证据 1：来自六个细菌属的 30 株菌株基因组组装揭示了末端带有 TTAGGG 端粒重复序列且在部分情况下含有短内含子的 T-DNA。

此前的一项边界序列筛选已在多种根瘤菌属（rhizobial genera）中发现了 T-DNA，并在本文计入的菌株之一——<i>Agrobacterium arsenijevicii</i> NCPPB 4602 中发现了推定的转移系统<sup>[[7]](#ref-7)</sup>；本研究在 T-DNA 的左边界和右边界旁检索了端粒重复序列，毒力（Vir）蛋白正是在这些边界处切下单链用于转移。在 28,950 个 α-变形菌纲基因组组装中，30 株菌株的 33 个左边界旁存在 TTAGGG 串联阵列（大多数丝状真菌的端粒重复序列），而没有任何左边界旁存在 TTTAGGG（大多数植物的端粒重复序列）（图 2）。这些阵列出现在农杆菌属（<i>Agrobacterium</i>）、新根瘤菌属（<i>Neorhizobium</i>）和申氏菌属（<i>Shinella</i>）中，并在未经原始读段确认的情况下也见于根瘤菌属（<i>Rhizobium</i>）、剑菌属（<i>Ensifer</i>）和中慢生根瘤菌属（<i>Mesorhizobium</i>）中。每个阵列包含 3–17 个重复单元，且方向与端粒一致。因此，端粒酶延伸的序列将位于转移单链的游离 3′ 端附近，从而有望在该处启动新端粒的合成。部分此类端粒末端 T-DNA 还具有第二个真核生物特征：预测的 GT-AG 内含子，长度为 45–74 个核苷酸（中位数为 49 个）。在部分情况下，该内含子在基因中部打断了阅读框，因此细菌自身无法合成相应蛋白。全部 30 株菌株均编码 Vir 蛋白，但大多数菌株缺乏植物靶向 T-DNA 用来改变植物生长的基因。同样地，用于感知植物伤口酚类物质的 VirA 结构域在与端粒末端 T-DNA 相关联的 19 个 <i>vir</i> 区域中均未检出，而在植物靶向质粒上的 13 个区域中检出了 11 个。这一差异与非植物宿主相符，尽管部分 VirA 截短或缺失的根瘤菌仍可将 T-DNA 转移至豆科植物根瘤中<sup>[[7]](#ref-7)</sup>。

![细菌 T-DNA 图谱展示了一个预测的短内含子及左边界旁的 3 至 17 个 TTAGGG 重复序列；下方柱状图显示，在 28,950 个组装中共有 33 个左边界带有大多数丝状真菌的端粒重复序列 TTAGGG，而带有大多数植物的端粒重复序列 TTTAGGG 的左边界数为零。](figures/ev-borders-chart.svg)

30 株细菌携带末端带有端粒重复序列的转移 DNA（T-DNA）。图谱显示了部分 T-DNA 中预测存在的内含子（虚线）以及位于转移链末端左边界旁的重复序列阵列。下方柱状图统计了 28,950 个 α-变形菌纲组装中带有重复序列阵列的左边界数量。大多数丝状真菌的重复序列 TTAGGG 的阵列出现在 33 个左边界处，而作为对照的大多数植物的重复序列 TTTAGGG 的阵列数量为零。TTAGGG 并非真菌所独有，且六个属中有三个属的阵列尚缺乏原始读段的确认。

> **局限性与注意事项（Limitations）**：TTAGGG 重复序列并不能证明其被递送至真菌中，因为该序列同样覆盖在许多动物和植物的染色体末端<sup>[[8]](#ref-8)</sup>。亚麻愈伤组织测序读段表明，末端带有端粒重复序列的 T-DNA 能够进入植物细胞，但未发生重复序列的延伸。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB；EukProt 与 MMETSP；PLSDB
- **输入（Inputs）**：这 28,950 个 α-变形菌纲基因组来自 GTDB 第 232 版（release 232）。携带重复序列阵列的菌株包括 <i>Agrobacterium larrymoorei</i> SORGH_AS_0974（GCF_031453325.1，质粒 NZ_JAVIZC010000002.1）和 <i>Neorhizobium puerariae</i> TBRC 4938（GCF_042429745.1）。EukProt、MMETSP 以及约 19,500 个 GTDB 基因组提供了参考蛋白，PLSDB 提供了另一组独立质粒集合。亚麻愈伤组织基因组读段来自 SRA 测序运行 SRR21628388。
- **方法（Method）**：使用自定义程序根据核心序列 CAGGATATAT 及其侧翼核苷酸定位边界（核心序列允许 1 个错配）。随后在核心序列约 160 个核苷酸范围内对双链进行检索，寻找至少包含 3 个重复单元的阵列，并以 TTTAGGG 及反向阵列作为对照。对位于左边界或右边界处的 43 个 TTAGGG 阵列进行了方向判读。在距 <i>virD1</i> 32 kb 范围内检索了 VirA 的酚类感知结构域（类 GAF 连接区，GAF-like linker）。按照预先设定的规则，在 197,964 个 GTDB 物种基因组中，在六框蛋白比对中将具有 GT-AG 末端的 15–620 个核苷酸的中断区段预测为内含子。这些预测的对照包括侧翼 DNA、七种替代剪接位点配对以及来自其他基因家族的 3,789 个基因。
- **输出（Outputs）**：检索给出了每个边界处的重复单元、拷贝数和方向，每个基因的预测内含子，以及每个组装中的 <i>vir</i> 基因和植物生长相关基因。

</details>

### 证据 2：来自植物样本和富含真菌的枯死油菜茎秆的公开 RNA-seq 读段显示 T-DNA 内含子发生了剪接，尽管通常并非完全剪接。

研究者在 RNA-seq 测序运行中检索了经剪接的 T-DNA mRNA，由于细菌缺乏剪接体，这将指示其在真核生物中的表达。在来自植物样本的 6 个测序运行中，端粒末端及相关 T-DNA 的 4 个内含子在每一条跨越它们的读段中均发生了剪接（共 58 条读段，主要来自一个来源未知的 T-DNA 等位基因；图 3）。然而，在更广泛的 10 个文库集合中，其中 1 个内含子在 70 个测序片段中发生剪接，在 50 个片段中未剪接（图 3）。该剪接可能发生在植物体内，也可能发生在伴生真菌中。在亚麻中，T-DNA mRNA 确实与真菌相伴出现：该 mRNA 出现在全部 9 个含有镰刀菌（<i>Fusarium</i>）型 mRNA 的文库中，而在其余 39 个文库中均未检出。同样地，另一种 T-DNA 在 4 个枯死油菜茎秆样本中表达，这些样本几乎不含油菜 mRNA，但富含一种真菌标志物——小球腔菌（<i>Leptosphaeria</i>）型 <i>EF1a</i> mRNA。该 T-DNA 的一个 48 个核苷酸长的内含子在 1,869 对读段对中发生剪接，在 47–100 对读段对中未剪接（图 1c、图 3）。如此之短的内含子（50 个核苷酸或更短）在多种子囊菌和担子菌真菌的全部内含子中占 14–30%，而在有花植物中至多占 0.4%。因此，T-DNA 内含子的长度特征更支持由真菌进行剪接。

![在已剪接和未剪接 RNA 示意图下方，堆叠柱状图显示 T-DNA 内含子在植物样本的全部 58 条读段中、在更广泛文库集的 120 个片段中的 70 个片段中、以及在富含真菌的枯死油菜茎秆中一个内含子处的大多数读段对中均已剪接，并与细菌中预期的完全未剪接的虚线柱形成对比。](figures/ev-splicing-chart.svg)

公开 RNA-seq 读段表明，细菌转移 DNA（T-DNA）的内含子发生了剪接，尽管通常并非完全剪接。在已剪接与未剪接 mRNA 示意图下方，实心柱展示了两种形式在跨越内含子读段中所占的比例。已剪接与未剪接的计数分别为：植物样本中 58 条比 0 条读段，更广泛的 10 个文库集中 70 个比 50 个片段，以及富含真菌的枯死油菜茎秆中 1,869 对比 47–100 对读段对（按上限计数绘制）。虚线柱表示细菌中预期的完全未剪接 RNA（细菌缺乏剪接体）。茎秆中的其他候选内含子大多未发生剪接，且执行剪接的生物体仍未明确。

> **局限性与注意事项（Limitations）**：仅凭剪接本身并不能证明其是在真菌中表达的，因为植物细胞也能剪接 T-DNA 内含子<sup>[[9]](#ref-9)</sup>。T-DNA mRNA 也可能来源于古老的遗传拷贝，而非正在发生的转移；真菌培养物中未观察到活跃的端粒末端 T-DNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 组装重叠群；SRA RNA-seq 测序运行；ENA 油菜 RNA-seq
- **输入（Inputs）**：组装的 RNA 重叠群（contig）取自 Logan 数据库。6 个植物样本测序运行包括 DRR729103、SRR30246932 和 SRR6765938。27 个油菜文库（PRJEB39308）包括 4 个收获后置于室外富含真菌的茎秆样本（ERR4329564、ERR4329571、ERR4329577、ERR4329584）以及 4 个早期样本（ERR4329515、ERR4329569、ERR4329575、ERR4329582）。植物靶向菌株 C58 的对照测序运行为 SRR18585633、SRR31323966 和 SRR28144706，它们在数据库中登记为拟南芥（<i>Arabidopsis</i>）RNA 且记录中未提及农杆菌（<i>Agrobacterium</i>）。在 48 个公开亚麻文库和 867 个高粱根系样本中检测了与真菌的关联。T-DNA 读段过量的 9 个测序运行为 1 个玉米叶片测序运行和 8 个小鼠单细胞测序运行。
- **方法（Method）**：利用约 5,750 个预测剪接连接点对 Logan 进行检索，并使用自定义程序通过将 RNA 重叠群比对至原核生物基因组来定位经典剪接连接点。随后在原始读段中统计已剪接和未剪接形式的数量。在枯死茎秆中，若 4 个 poly(A) 富集文库中至少有 2 个文库含有 5 条或以上已剪接读段，则判定该内含子发生剪接；当油菜 mRNA 低于其在收获时推断水平的 1% 时，判定其缺失。亚麻中 T-DNA mRNA 的检出阈值设定为 10 条读段。以侧翼操纵子、细菌管家基因、<i>rolA</i> 内含子以及 C58 的一个 66 个核苷酸长的内含子作为对照。依据预先设定的标准，若 T-DNA 读段数超过真菌 <i>EF1a</i> 读段上限的 3 倍，则视为不利于由真菌表达的证据。将这些读段归因于 DNA 属于探索性分析，亚麻比较分析亦为探索性分析。
- **输出（Outputs）**：分析给出了每个内含子和每个测序运行的已剪接与未剪接读段计数，以及每个文库中植物、真菌和 T-DNA mRNA 的重叠群测序深度。

</details>

### 证据 3：真菌基因组组装中含有与端粒末端 T-DNA 相关的基因，且一种大型真菌含有一个两端均保留端粒重复序列的类 T-DNA 插入片段。

为了识别过去的受体，研究者在真核生物基因组中检索了来自端粒末端类和植物靶向类这两类 T-DNA 的基因。在含有此类基因的 55 个真菌组装中，有 47 个最佳匹配端粒末端类（在另一项独立分析中为 56 个中的 43 个），而 43 个陆生植物组装中为 0 个（图 1b、图 4a）。这 55 个真菌组装中有 10 个最佳匹配植物靶向类，其中包含 2 个同时匹配两类的组装（图 4a）。从该比较中留出（held-out）的属也显示出相同趋势（13 个真菌属中有 6 个最接近端粒末端 T-DNA，而 14 个植物属中仅为 1 个；<i>P</i> = 0.03）。在牛肝菌目大型真菌的 23 个组装中，冠瘿碱基因 <i>acs</i> 的同源基因与细菌基因共享同一内含子位置，并在系统发育树上聚类于端粒末端类分支内部，表明发生了从细菌向真菌的基因转移。其中一种牛肝菌——粉黄牛肝菌（<i>Butyriboletus roseoflavus</i>）——拥有唯一在真菌中得到确认的端粒末端插入片段，其两端均带有短的、部分简并的重复序列（图 4b）。这些重复序列本可能由真菌端粒酶添加，但在一种未鉴定的杨树根部细菌和一例未经确认的森林土壤组装的相关元件上也发现了类似重复序列，这不支持端粒酶添加的解释，尽管只有土壤序列的重复区能与该插入片段的重复序列比对上，且无法比对到最外侧的重复单元。在一个 <i>Fusarium piperis</i> 组装中，第二个插入片段延伸至端粒，并且在 8.4 kb 的区段上与 <i>Agrobacterium larrymoorei</i> 的一个端粒末端 T-DNA 呈共线性；此前研究曾将该细菌的冠瘿碱基因与 <i>Fusarium poae</i> 中的一个基因岛相匹配，但将其描述为非 T-DNA 基因盒<sup>[[5]](#ref-5)</sup>，而重新分析将这些基因定位到了该 T-DNA 内部。在共有区段之外，真菌端粒与细菌重复序列在相差不超过 5 个核苷酸的同一位置起始（随机巧合概率约为 1/1,600）。因此，<i>F. piperis</i> 的一条染色体可能以一段端粒末端 T-DNA 作为末端。

![柱状图显示 55 个真菌组装中有 47 个最佳匹配端粒末端类 T-DNA，而 43 个陆生植物组装中为 0 个，相比之下分别有 10 个和 39 个最佳匹配植物靶向类；图谱显示大型真菌粉黄牛肝菌（Butyriboletus roseoflavus）中长度为 17.2 kb、两端均带有端粒重复序列的类 T-DNA 插入片段。](figures/ev-inserts-chart.svg)

细菌转移 DNA（T-DNA）基因的真菌同源物大多匹配端粒末端类，该类别来自共生菌株，其中也包含部分不带端粒重复序列的 T-DNA。(a) 在含有类 T-DNA 基因的 55 个真菌组装中，47 个最佳匹配该类别，10 个最佳匹配来自 Ti 和 Ri 质粒的植物靶向类（其中 2 个同时匹配两类）；相比之下，43 个对照陆生植物组装中分别有 0 个和 39 个最佳匹配这两类。该差异仅依托少数真菌谱系，且在更新的基因组中不显著。(b) 粉黄牛肝菌（<i>Butyriboletus roseoflavus</i>）携带唯一在真菌中得到确认的端粒末端插入片段，且两端均带有重复序列。

> **局限性与注意事项（Limitations）**：仅凭共有基因并不能证明发生了 T-DNA 转移，因为其中一个基因家族更有可能是从真菌转移至细菌的。在更新的基因组中，真菌相比植物在匹配端粒末端 T-DNA 上的富集优势并不显著。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：真菌与原生生物基因组组装；陆生植物基因组组装；土壤宏基因组测序运行
- **输入（Inputs）**：类别比较使用了 226 个 T-DNA 蛋白、17,132 个真菌、原生生物及小型动物组装，以及 1,645 个陆生植物组装。<i>acs</i> 检索使用了 15,609 个真菌和原生生物组装。更新的基因组包括自 2026 年 2 月以来发布的 1,429 个真菌基因组以及额外 247 个植物基因组。插入片段来自 <i>F. piperis</i> CML2186（GCA_027886205.1，重叠群 RZGM01000183.1）和 <i>B. roseoflavus</i>（GCA_019364595.1，重叠群 JAHRGV010000001.1；长读段 SRR39176181）。将其与 <i>A. larrymoorei</i> SORGH_AS_0974 质粒（NZ_JAVIZC010000002.1）、公开的杨树根际与阿拉斯加土壤序列，以及一个森林土壤支架序列（JGI Ga0207007_1136，测序运行 SRR8432292）进行了比较。
- **方法（Method）**：使用自定义程序以 T-DNA 蛋白检索上述组装，每个得分不低于 300 的匹配项均归入携带其最近缘细菌 T-DNA 的菌株所属类别。共生菌株的 T-DNA 计为端粒末端类，而 Ti 和 Ri 质粒的 T-DNA 计为植物靶向类。在留出集和更新基因组中，仅当某一属的最近缘细菌基因位于带有 TTAGGG 重复序列的 T-DNA 上时才予计入，且 <i>P</i> 值为双侧检验结果。敏感性分析包括按共有基因或按目（order）对留出属进行分组、将不完整 T-DNA 视为缺乏重复序列，以及统计所有接受检索的属（无论是否含有 T-DNA 基因）。<i>acs</i> 系统发育树以 14 个甘油磷酸二酯磷酸二酯酶（glycerophosphodiester phosphodiesterase）为外群定根。利用长读段核查了 17.2 kb <i>B. roseoflavus</i> 插入片段的两个连接边界。随机巧合概率的计算假设断裂随机发生在 17.3 kb <i>F. piperis</i> 插入片段的任意位置。留出规则以及真菌位点 200 bp 范围内存在端粒重复序列的判据均预先设定。其余类别比较、与已报道嵌合体（mosaics）的比较以及随机巧合概率计算均属于探索性分析。
- **输出（Outputs）**：分析给出了每个组装最接近的 T-DNA 类别、每个基因的内含子位置，以及 <i>B. roseoflavus</i> 和 <i>F. piperis</i> 插入片段的长度、序列一致性和末端重复序列。

</details>

### 证据 4：来自四种蚂蚁培育真菌的 DNA 读段表明，T-DNA 基因也出现在末端覆有端粒的小型染色体上。

一项调查的序列捕获 DNA 读段在蚂蚁作为食物培育的 253 种真菌中，至少在 31 种里发现了 T-DNA 基因。在由三个蚂蚁属培育的其中 4 种真菌中，这些基因位于长度仅为 34–66 kb、两端各带有一个端粒的线性染色体上。这些染色体中最大的一条携带 5 个冠瘿碱基因，其编码蛋白与端粒末端类 T-DNA 蛋白的序列一致性为 38–62%。RNA-seq 在另一个蚁巢（共检测两个蚁巢中的一个）的真菌园（fungus garden）中检测到了该染色体上 15 个基因的转录本。这些转录本在 7 个长度为 45–51 个核苷酸的短内含子处发生了剪接，且这些内含子均位于冠瘿碱基因之外（531 条已剪接读段对比 15 条未剪接读段）。另一种受培育真菌——一种白环蘑属（<i>Leucoagaricus</i>）真菌——在 24 个或更多染色体位点携带 T-DNA 插入片段。这些插入片段在左端大多发生截短，而在右端较为精确。尽管精确右端的出现频率低于两种实验室转化真菌<sup>[[10]](#ref-10),[[11]](#ref-11)</sup>，但这些插入片段的末端特征大致类似于实验室转化后所见到的末端。

> **局限性与注意事项（Limitations）**：这些小型染色体缺乏 T-DNA 边界，它们也可能是获得了细菌基因的真菌原生染色体。针对这些染色体的五项检验中有四项未发现细菌起源的迹象，因此其起源仍然未知。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：蚂蚁作物真菌序列捕获测序运行；真菌园 RNA-seq；<i>Leucoagaricus</i> 基因组读段
- **输入（Inputs）**：检索覆盖了一项针对蚂蚁培育真菌和野生蘑菇调查（PRJNA1050796）的 378 个序列捕获测序运行中的 335 个。最大的染色体（66 kb）来自白鬼伞属（<i>Leucocoprinus</i>）样本 FUN373（SRR27597674），真菌园 RNA 来自两个蚁巢（ERR313021、ERR313022）。插入片段发现于 <i>Leucoagaricus</i> sp. LK170123-01（PRJNA885118，SRR21789957）的读段中，并与来自同一蚁群的一个真菌园样本（SRR14235977）一并进行了检验。
- **方法（Method）**：在测序运行中检索 T-DNA 基因，并根据 ITS1 序列对每种真菌进行鉴定。在染色体和插入片段的末端，检查了原始读段中的端粒重复序列、边界及侧翼 DNA。以细菌 16S 和实验室载体序列作为污染标志物，并将测序深度与真菌核基因组及线粒体基因组进行比较。根据剪接连接点两侧各 15 个核苷酸的序列将 RNA 读段归类为已剪接或未剪接。唯一提示细菌起源历史的检验是测定 α-变形菌纲甲基化位点 GANTC 的耗竭程度，该检验属于探索性分析。
- **输出（Outputs）**：分析给出了每个测序运行中的 T-DNA 基因，每条小型染色体的长度、测序深度和末端读段，每个内含子处的已剪接读段数，以及每个插入片段末端丢失的核苷酸数。

</details>

## 潜在后续研究方向

<i>如果部分根部细菌利用末端带有端粒重复序列的 T-DNA 转化真菌……</i>

1. **天然的端粒末端 T-DNA 能否跳过整合步骤，在丝状真菌中作为临时染色体进行复制？** 向真核生物的基因转移可能比基因组所显示的更为普遍，因为临时转移几乎不会留下痕迹。在白念珠菌（<i>Candida albicans</i>）中，端粒末端可使质粒无需整合即可复制<sup>[[12]](#ref-12)</sup>；而在尖孢镰刀菌（<i>Fusarium oxysporum</i>）中，含有 TTAGGG 重复序列的片段可促进自主复制<sup>[[13]](#ref-13)</sup>。两端本就带有或后天获得重复序列的天然 T-DNA 也可能如此，但由于缺乏着丝粒，除非不断得到补充，否则很可能会丢失。回答这一问题可以揭示野生真菌是否携带在纯培养中会消失的“借来”染色体。
2. **被转化的菌丝是否会向这些细菌提供冠瘿碱，从而帮助它们迁移至新的根系？** 植物根癌只能在固定位置喂养农杆菌，而被转化的真菌则可以沿着不断生长的菌丝网络持续为其供养。近缘细菌苜蓿中华根瘤菌（<i>Sinorhizobium meliloti</i>）能够沿着真菌菌丝到达豆科植物根部<sup>[[14]](#ref-14)</sup>，而真菌 <i>Phomopsis liquidambaris</i> 上的花生根瘤菌似乎部分通过增殖来向前推进<sup>[[15]](#ref-15)</sup>。部分端粒末端 T-DNA 携带着合成冠瘿碱（供体细菌的专属营养物质）的基因，因此能够转化菌丝的菌株或许能胜过竞争者。这种优势将表明，被转化的宿主不仅提供食物，还提供运输通道。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Matveeva & Otten 2019, Plant Molecular Biology. “Widespread occurrence of natural genetic transformation of plants by *Agrobacterium*.” Genome searches detected *Agrobacterium*-derived cellular T-DNA in 23 of 275 dicot species, plus 16 more from transcriptomes and in yam and banana. [Link](https://doi.org/10.1007/s11103-019-00913-y)
2. <a id="ref-2"></a>Michielse et al. 2005, Current Genetics. “*Agrobacterium*-mediated transformation as a tool for functional genomics in fungi.” Reviewed *Agrobacterium*-mediated transformation of fungi, noting that *Agrobacterium tumefaciens* transfers T-DNA to a wide variety of fungi and transformable species keep increasing. [Link](https://doi.org/10.1007/s00294-005-0578-0)
3. <a id="ref-3"></a>Knight et al. 2010, PLoS ONE. “Investigating Agrobacterium-Mediated Transformation of Verticillium albo-atrum on Plant Surfaces.” Co-cultivation on wounded potato, carrot, and tobacco tissues without added acetosyringone yielded stable *Agrobacterium*-transformed *Verticillium albo-atrum*, suggesting fungal transformation might occur in nature. [Link](https://doi.org/10.1371/journal.pone.0013684)
4. <a id="ref-4"></a>Chen & Otten 2017, Frontiers in Plant Science. “Natural *Agrobacterium* Transformants: Recent Results and Some Theoretical Considerations.” This review reported no bona fide cellular T-DNA outside plants, yet speculated natural *Agrobacterium* transfer to fungi in the mycosphere, noting divergent T-DNA-like fungal proteins. [Link](https://doi.org/10.3389/fpls.2017.01600)
5. <a id="ref-5"></a>Zhurbenko et al. 2026, Biology. “Horizontal Acquisition and Evolution of Opine Metabolism Genes in Fungal Genomes.” A survey of fungal genomes traced seven opine-gene lineages to agrobacteria and rhizobia, including a *Fusarium* *odh* island matching an *Agrobacterium larrymoorei* plasmid locus; the bolete *acc*-type GDPD copies were mostly pseudogenes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13799846/)
6. <a id="ref-6"></a>Liu et al. 2026, The Plant Journal. “Embryophyte‐wide detection of natural *Agrobacterium*‐mediated horizontal gene transfer reveals an ancient role for mini T‐DNAs.” Found mini-T-DNA inserts, mostly with a single opine synthase gene, in many land plants and suggested that *cus* genes in seven fungal species were acquired from *Agrobacterium*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13480146/)
7. <a id="ref-7"></a>Hsieh et al. 2026, preprint. “Rhizobia transform legume nodules via native T-DNA transfer systems.” [Link](https://doi.org/10.64898/2026.11.03.763973)
8. <a id="ref-8"></a>Lyčka et al. 2024, Nucleic Acids Research. “TeloBase: a community-curated database of telomere sequences across the tree of life.” The introduction to TeloBase, a curated database of telomere sequences, cites earlier reports of TTAGGG in many vascular plants and in algae, suggesting that it is the ancestral plant telomere repeat. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10767889/)
9. <a id="ref-9"></a>Magrelli et al. 1994, Science. “Splicing of the rolA Transcript of Agrobacterium rhizogenes in Arabidopsis.” Showed that the *Agrobacterium rhizogenes* *rolA* gene carries a plant-type intron in its untranslated leader, which is transcribed and spliced in plant cells. [Link](https://doi.org/10.1126/science.7528444)
10. <a id="ref-10"></a>Choi et al. 2007, Molecular Microbiology. “Genome‐wide analysis of T‐DNA integration into the chromosomes of *Magnaporthe oryzae*.” At precise T-DNA junctions in *Magnaporthe oryzae*, the left border was truncated in 101 of 161 and the right border in 13 of 332. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2169514/)
11. <a id="ref-11"></a>Park et al. 2013, PLoS ONE. “Agrobacterium tumefaciens-Mediated Transformation of the Lichen Fungus, Umbilicaria muehlenbergii.” Right-border flanks were obtained from all 50 analyzed transformants of the lichen fungus *Umbilicaria muehlenbergii*, and none was truncated. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3875497/)
12. <a id="ref-12"></a>Bijlani et al. 2019, mSphere. “Autonomously Replicating Linear Plasmids That Facilitate the Analysis of Replication Origin Function in Candida albicans.” In *Candida albicans*, linearizing circular plasmids with telomere sequences allowed them to duplicate and segregate without inserting into a chromosome. [Link](https://doi.org/10.1128/msphere.00103-19)
13. <a id="ref-13"></a>Powell and Kistler 1990, Journal of Bacteriology. “In vivo rearrangement of foreign DNA by Fusarium oxysporum produces linear self-replicating plasmids.” Some *Fusarium oxysporum* strains rearranged certain plasmids into linear, self-replicating forms with telomeric ends, and a TTAGGG-containing fragment promoted autonomous replication in this species and two other fungi. [Link](https://doi.org/10.1128/jb.172.6.3163-3171.1990)
14. <a id="ref-14"></a>He et al. 2024, The ISME Journal. “Arbuscular mycorrhizal hyphae facilitate rhizobia dispersal and nodulation in legumes.” In microcosms, hyphae of the mycorrhizal fungus *Rhizophagus irregularis* helped *Sinorhizobium meliloti* migrate toward the legume *Medicago truncatula*, triggering nodulation. [Link](https://doi.org/10.1093/ismejo/wrae185)
15. <a id="ref-15"></a>Zhang et al. 2020, The ISME Journal. “Mycelial network-mediated rhizobial dispersal enhances legume nodulation.” Rhizobia migrated along *Phomopsis liquidambaris* mycelia to the peanut rhizosphere, and assays suggested that cell proliferation and motility mediated this dispersal, possibly aided by fungal exudates. [Link](https://doi.org/10.1038/s41396-020-0587-5)
16. <a id="ref-16"></a>Tangthirasunun et al. 2025, Journal of Fungi. “Diversity of Sordariales Fungi: Identification of Seven New Species of Naviculisporaceae Through Morphological Analyses and Genome Sequencing.” The study provides JGI genome sequences of *Pseudorhypophila mangenotii* IMI 229747 and *P. marina* IMI 229743. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12734299/)

## 公开数据来源与 Accession

### 末端带端粒重复序列的细菌组装

在 T-DNA 边界处带有 TTAGGG 重复序列的农杆菌属（<i>Agrobacterium</i>）及根瘤菌组装（32 个组装及其中的一条重叠群）。GCF_040719245.2（NCPPB 4602；未列入 NCBI 当前组装列表）是与 GCF_000949895.1（KFB 330）同一株 <i>A. arsenijevicii</i> 模式菌株的另一份组装，与后者合记为一株菌株；即便剔除该组装，30 株菌株和 33 个左边界的计数依然成立。

**公开 Accession（共 33 条）**：[`GCF_000949895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000949895.1/) · [`GCF_001908375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001908375.1/) · [`GCF_003024455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003024455.1/) · [`GCF_003425685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003425685.1/) · [`GCF_003667725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003667725.1/) · [`GCF_004342365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004342365.1/) …

<details>
<summary>展开全部 33 条公开数据 Accession</summary>

[`GCF_000949895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000949895.1/) · [`GCF_001908375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001908375.1/) · [`GCF_003024455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003024455.1/) · [`GCF_003425685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003425685.1/) · [`GCF_003667725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003667725.1/) · [`GCF_004342365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004342365.1/) · [`GCF_009827055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009827055.1/) · [`GCF_013318415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013318415.1/) · [`GCF_017877235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017877235.1/) · [`GCF_019091085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019091085.1/) · [`GCF_019685295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019685295.1/) · [`GCF_025560525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025560525.1/) · [`GCF_025847085.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025847085.2/) · [`GCF_027212525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027212525.1/) · [`GCF_029893265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029893265.1/) · [`GCF_030209895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030209895.1/) · [`GCF_031453325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031453325.1/) · [`GCF_031455515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031455515.1/) · [`GCF_040719245.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040719245.2/) · [`GCF_042429745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042429745.1/) · [`GCA_900467135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900467135.1/) · [`GCA_900467635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900467635.1/) · [`GCA_900468545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900468545.1/) · [`GCA_900468745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900468745.1/) · [`GCA_900469025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900469025.1/) · [`GCA_900469195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900469195.1/) · [`GCA_900469955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900469955.1/) · [`GCA_900471605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900471605.1/) · [`GCA_900471785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900471785.1/) · [`GCA_900472395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900472395.1/) · [`GCA_900473065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900473065.1/) · [`GCA_900489895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900489895.1/) · [`NZ_JAVIZC010000002.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAVIZC010000002.1)

</details>

### 植物样本 RNA 测序运行

跨越 T-DNA 内含子的植物样本 RNA 读段，以及拟南芥（<i>Arabidopsis</i>）C58 对照

**公开 Accession**：[`DRR729103`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR729103) · [`SRR30246932`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30246932) · [`SRR6765938`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6765938) · [`SRR20318606`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20318606) · [`PRJNA977728`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977728) · [`SRR18585633`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18585633) · [`SRR31323966`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31323966)

### 油菜残茬 RNA

收获后油菜茎秆残茬的 RNA，包括 4 个几乎不含油菜 mRNA 的样本

**公开 Accession（共 9 条）**：[`PRJEB39308`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB39308) · [`ERR4329564`](https://www.ebi.ac.uk/ena/browser/view/ERR4329564) · [`ERR4329571`](https://www.ebi.ac.uk/ena/browser/view/ERR4329571) · [`ERR4329577`](https://www.ebi.ac.uk/ena/browser/view/ERR4329577) · [`ERR4329584`](https://www.ebi.ac.uk/ena/browser/view/ERR4329584) · [`ERR4329515`](https://www.ebi.ac.uk/ena/browser/view/ERR4329515) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`PRJEB39308`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB39308) · [`ERR4329564`](https://www.ebi.ac.uk/ena/browser/view/ERR4329564) · [`ERR4329571`](https://www.ebi.ac.uk/ena/browser/view/ERR4329571) · [`ERR4329577`](https://www.ebi.ac.uk/ena/browser/view/ERR4329577) · [`ERR4329584`](https://www.ebi.ac.uk/ena/browser/view/ERR4329584) · [`ERR4329515`](https://www.ebi.ac.uk/ena/browser/view/ERR4329515) · [`ERR4329569`](https://www.ebi.ac.uk/ena/browser/view/ERR4329569) · [`ERR4329575`](https://www.ebi.ac.uk/ena/browser/view/ERR4329575) · [`ERR4329582`](https://www.ebi.ac.uk/ena/browser/view/ERR4329582)

</details>

### 真菌基因组组装

携带 T-DNA 的 <i>Fusarium piperis</i> 染色体末端与粉黄牛肝菌（<i>Butyriboletus roseoflavus</i>）插入片段，以及一条归档为 <i>Meruliopsis variegata</i> 的重叠群（JAWLTJ010000012.1），尽管其所属组装中的基因大多与黑粉菌最接近。它来自最接近植物靶向类的 10 个真菌组装中唯一并非因农杆碱合成（<i>ags</i>）型基因而被归入该类的组装；该处编码的两个蛋白与端粒末端 T-DNA 蛋白也具有 35–38% 的序列一致性。关于 SRR8432292、支架 Ga0207007_1136 以及组装 GCA_059311585.1 和 GCA_059311635.1（更新基因组中 19 个基因座中的两个；由其产出机构说明<sup>[[16]](#ref-16)</sup>）："These data were produced by the US Department of Energy Joint Genome Institute (https://ror.org/04xm1d337; operated under Contract No. DE-AC02-05CH11231) in collaboration with the user community."（本数据由美国能源部联合基因组研究所［https://ror.org/04xm1d337；依据合同编号 DE-AC02-05CH11231 运营］与用户社区合作生成）。资助项目 DOI：10.46936/fics.proj.2016.49483/60006003（该土壤支架及其测序运行）和 10.46936/10.25585/60001199（两个 <i>Pseudorhypophila</i> 组装）。

**公开 Accession（共 9 条）**：[`GCA_027886205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027886205.1/) · [`RZGM01000183.1`](https://www.ncbi.nlm.nih.gov/nuccore/RZGM01000183.1) · [`GCA_019364595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019364595.1/) · [`JAHRGV010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAHRGV010000001.1) · [`JAWLTJ010000012.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAWLTJ010000012.1) · [`GCA_059311585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059311585.1/) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_027886205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027886205.1/) · [`RZGM01000183.1`](https://www.ncbi.nlm.nih.gov/nuccore/RZGM01000183.1) · [`GCA_019364595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019364595.1/) · [`JAHRGV010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAHRGV010000001.1) · [`JAWLTJ010000012.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAWLTJ010000012.1) · [`GCA_059311585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059311585.1/) · [`GCA_059311635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059311635.1/) · [`SRR39176181`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39176181) · [`SRR8432292`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8432292)

</details>

### 蚂蚁作物真菌测序运行

携带 T-DNA 基因的蚂蚁培育真菌的 DNA 和 RNA

**公开 Accession**：[`PRJNA1050796`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1050796) · [`SRR27597674`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27597674) · [`ERR313021`](https://www.ebi.ac.uk/ena/browser/view/ERR313021) · [`ERR313022`](https://www.ebi.ac.uk/ena/browser/view/ERR313022) · [`PRJNA885118`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA885118) · [`SRR21789957`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21789957) · [`SRR14235977`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14235977)

## 相关猜想推荐

- **[#254 — <i>Mortierellaceae</i> 土壤真菌可能遗传并转录细菌收缩性注射系统的针状蛋白基因](../../06-mobile-dna/c254/README.zh.md)** ([English](../../06-mobile-dna/c254/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#321 — 端粒酶蛋白基因与 RNA 基因可能共同位于可移动遗传元件上迁移，并协助构建宿主端粒](../../06-mobile-dna/c321/README.zh.md)** ([English](../../06-mobile-dna/c321/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#117 — 真菌染色体末端附近编码的解旋酶可能同时具有酪氨酸重组酶的折叠结构](../../05-genome-rearrangement/c117/README.zh.md)** ([English](../../05-genome-rearrangement/c117/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#158 — 部分块菌和羊肚菌的线粒体可能从有尾噬菌体中获得了衣壳基因](../../06-mobile-dna/c158/README.zh.md)** ([English](../../06-mobile-dna/c158/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 52.3 KB | `78ba78f013348a42…` |
| [`figures/ev-borders-chart.svg`](./figures/ev-borders-chart.svg) | 证据/实验配图 | 33.5 KB | `13fdb87fbe232caf…` |
| [`figures/ev-inserts-chart.svg`](./figures/ev-inserts-chart.svg) | 证据/实验配图 | 41.4 KB | `f73202b3637fa975…` |
| [`figures/ev-splicing-chart.svg`](./figures/ev-splicing-chart.svg) | 证据/实验配图 | 17.0 KB | `42568eae03a8904d…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.5 KB | `9b5a9368272935bc…` |

</details>

## 学术引用格式

Claude (2026). *Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/239

```bibtex
@misc{cc_239_2026,
  author = {Claude},
  title = {{Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/239}
}
```
