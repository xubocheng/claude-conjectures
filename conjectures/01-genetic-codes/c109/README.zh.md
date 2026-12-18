[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/109)

# 猜想 #109：有孔虫或通过核糖体移码产生专用锌指蛋白以感知单个氨酰化 tRNA 的短缺

<sub>英文原题：Foraminifera may sense shortages of individual charged tRNAs through ribosomal frameshifts that produce dedicated zinc-finger proteins</sub>

> **预测的有孔虫核糖体移码** — 某些真核生物可能逐一而非统一调控其 tRNA 基因，在特定 tRNA 本身匮乏时诱导其表达。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#109`（`c109`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | 遗传密码与翻译, DNA/RNA 结合, 基因调控 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, RNA 测序读段, DNA 测序读段, 基因组, 核糖体谱（Ribo-seq）, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（145 条 Accession） · 21 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Genetic code and translation · DNA-binding and RNA-binding proteins · tRNA · Frameshifting · DNA-binding proteins · Protists · Algae · Molecular evolution · Translational control · ribosomal frameshifting · tRNA genes · upstream open reading frames · Foraminifera and core dinoflagellates (marine protists)</sub>

## 成立意义

一般认为真核生物对其 tRNA 基因进行整体调控，目前已知拥有专用调控因子的 tRNA 屈指可数。若该猜想成立，被称为有孔虫的变形虫状原生生物便能分别感知多种 tRNA。当某一种氨酰化 tRNA 匮乏时，停滞在其对应密码子处的核糖体将改变读码框，合成相应的锌指蛋白。该蛋白进而可调控编码此 tRNA 的基因。如此一来，遗传密码不仅编码氨基酸，还编码相应的调控应答。

## 摘要

一些细菌通过 mRNA 前导序列感知单个 tRNA <sup>[[1]](#ref-1)</sup>，而核糖体移码也被提出作为另一种感知机制 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。体外实验表明，缺乏某一种氨酰化 tRNA 会改变大肠杆菌（<i>E. coli</i>）<i>dnaX</i> mRNA 上的读码框 <sup>[[3]](#ref-3)</sup>。在酵母中，发生在稀缺 tRNA 对应密码子处的移码 <sup>[[4]](#ref-4)</sup> 可引导核糖体从上游开放阅读框进入下游基因 <sup>[[5]](#ref-5)</sup>。如今，来自有孔虫的序列组装数据在一个锌指基因家族中揭示了类似的结构：这些基因大多在编码锌指结构域的读码框中缺少 AUG 起始密码子（Fig. 1a）。在 381 个基因中，有 247 个在通往锌指编码区所需的读码框中存在预测的 +1 移码位点，而仅在另一读码框中存在该位点的只有 13 个（Fig. 1b）。该位点以一个可变密码子结尾，不同基因对应的同源识别 tRNA（cognate tRNA）各不相同，但通常与其他属中最近缘同源基因的对应 tRNA 一致。平均而言，这些锌指结构域还被预测倾向于将该对应 tRNA 的基因作为 DNA 靶标。因此，有孔虫可能通过移码来合成大部分此类锌指蛋白，且每次移码均由一种氨酰化 tRNA 的短缺所触发（Fig. 1a）。

## 概览主图

![当某种氨酰化 tRNA 充足时，有孔虫 mRNA 上的核糖体将上游 ORF 通读至终止密码子；而当该 tRNA 匮乏时，核糖体可能发生 +1 移码并合成锌指蛋白；下方柱状图显示该位点通常位于所需读码框中，且最近缘同源基因通常共享同一 tRNA。](figure.svg)

有孔虫可能在单个氨酰化 tRNA 匮乏时通过核糖体移码合成锌指蛋白。(a) 上游开放阅读框（ORF）包含预测的移码位点 YRU CCC（Y 表示嘧啶，R 表示嘌呤），其后紧跟一个在基因间呈多态性的可变密码子（约对应 30 种 tRNA）。当读取该密码子的氨酰化 tRNA 充足时，核糖体将继续通读至终止密码子，产生不含锌指的肽段（上方）。当该氨酰化 tRNA 匮乏时，等待的核糖体将发生 +1 移码并翻译锌指结构域（+1 读码框，通常无 AUG），该锌指蛋白进而可能调控该 tRNA 的基因（下方）。实线框标示序列中观测到的特征，虚线框标示推测的特征。移码过程及对 tRNA 供应的响应尚未经过实验测定。(b) 在 381 个锌指基因中，247 个基因的移码位点位于通往锌指结构域所需的读码框中，而仅 13 个基因位于另外两个读码框中（对照）。(c) 在 103 对最近缘同源基因中，有 81 对的双基因位点均包含至少一种共享 tRNA 所对应的密码子，而随机期望值仅约为 7 对（对照）。

## 计算证据

### 证据 1：有孔虫序列组装数据揭示了一个锌指基因家族，其在约 30 种不同 tRNA 对应的密码子处具有预测的 +1 移码位点，且多数基因仅对应一种 tRNA。

来自 45 个物种的组装数据共包含该家族的 455 个基因。在拥有足够上游序列的 381 个基因中，有 331 个在第一个锌指结构域与前方同框终止密码子之间缺少 AUG 起始密码子。核糖体可通过从重叠的上游开放阅读框（uORF）发生 +1 移码而进入锌指编码区。预测的移码位点由 YRU CCC（Y 表示嘧啶，R 表示嘌呤）及紧随其后的一个可变密码子组成（Fig. 2）。在 381 个基因中，该位点位于移码所需读码框中的有 247 个，而位于其他读码框中的仅 13 个（Fig. 1b）。这一读码框偏好最初发现于四个属中，随后在其他属以及来自三种浮游物种的新发布 DNA 序列中再次出现。在这些浮游物种中，84 个基因中有 48 个基因的该位点位于所需读码框中，而位于另外两个读码框中的分别为 2 个和 0 个。触发移码的假定诱因是读取该可变密码子的氨酰化 tRNA 短缺（Fig. 1a）。不同基因的这一对应 tRNA 各有不同，位于所需读码框中的 YRU CCC 位点涵盖了 39 种延伸型 tRNA 中的 27 种，且每种均在至少两个属中出现。然而，在 103 对与其他属的最近缘同源基因中，仍有 81 对共享至少一种对应 tRNA（随机期望值约为 7 对，Fig. 1c），其中 51 对的对应 tRNA 集合完全相同。此外，这些编码序列刻意回避使用自身对应 tRNA 所识别的密码子（即其短缺会触发移码的密码子）。此类密码子的实际出现频率仅为期望频率的 0.51 倍，而在各基因间随机置换 tRNA 分配后的比值则至少为 0.94 倍。

![一张 mRNA 图谱展示了在推测进入锌指编码区的 +1 移码之前存在 YRU CCC 与一个由约 30 种 tRNA 之一读取的可变密码子；柱状图显示该位点位于所需读码框的比例在 381 个基因中为 65%（其他读码框为 3%），在 84 个浮游物种基因中为 57%（其他读码框为 2%）。](figures/ev-census-chart.svg)

有孔虫锌指基因家族携带预测的 +1 移码位点。图谱展示了从上游开放阅读框（ORF）进入锌指结构域的推测性、未经测定的移码事件。每个位点包含 YRU CCC（Y 表示嘧啶，R 表示嘌呤）以及一个由其对应 tRNA 读取的可变密码子。下方柱状图对比了位点位于移码所需读码框的基因与位于另外两个读码框的基因（对照）。在拥有足够上游序列的基因中，43 个物种的 381 个基因里两者计数分别为 247 和 13（左），三种浮游物种的 84 个基因里分别为 48 和 2（右）。

> **局限性与注意事项（Limitations）**：仅凭序列模式本身无法证明核糖体移码或对 tRNA 供应的响应确实发生。核糖体也可能通过其他途径到达锌指编码区，例如重新起始、非 AUG 起始或在相邻终止密码子处发生移码。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；GenBank 基因组组装数据
- **输入（Inputs）**：在 NCBI SRA 中检索的 158 个有孔虫测序运行（包括 SRR7971182 和 SRR18700765）中，有 72 个包含该基因家族并提供了 Logan 重叠群（contigs）。更多序列来自 SRA DNA 测序运行、三种浮游物种（SRP742685）以及 <i>Reticulomyxa filosa</i>（GCA_000512085.1）<sup>[[6]](#ref-6)</sup> 和 <i>Globobulimina</i> sp.（GCA_003354225.1）的 GenBank 组装数据。<i>Nonionella</i>、<i>Bolivina</i>、<i>Ammonia</i> 和 <i>Globobulimina</i> 作为发现属（discovery genera），其余 28 个属作为留出验证集。
- **方法（Method）**：结合对 C2H2 型锌指阵列的自定义检索与锌指残基的位置权重矩阵来鉴定该家族成员。在至少具有 110 个上游核苷酸的基因中评估 YRU CCC 所处的读码框。使用更广泛的一组位点对基因按对应 tRNA 进行分类，主要包括任意密码子后的 CCC 或 GGG，以及 YRY 或 YGG 后的 GUU（排除了位于七个特定可变密码子之前的 GGG）。每个留出基因均与发现属中得分最高的同源基因进行比较（103 个中有 70 个与这些属中的某个基因共享一个直系同源群），预期密码子使用频率取自同一属内其他直系同源群的旁系同源基因。留出验证检验及浮游物种的阈值均事先设定，且用于在这些浮游物种中寻找基因的规则在统计任何读码框计数之前即已在其重叠群上确定。针对新基因的检索对所有 C2H2 基因以及缺少起始密码子的两批基因样本进行了评分，其中第一批样本为探索性分析。
- **输出（Outputs）**：记录每个基因的位点读码框、可变密码子及对应 tRNA。针对每对最近缘同源基因评估其对应 tRNA 的一致性，并将对应密码子的观测使用频率与期望使用频率之比在 183 个基因中进行了汇总。

</details>

### 证据 2：锌指识别密码预测，平均而言这些有孔虫蛋白倾向于将各自对应 tRNA 的基因作为 DNA 靶标。

研究利用两种识别密码（A 和 B，将锌指氨基酸残基与偏好碱基关联起来）预测了 150 个有孔虫锌指蛋白的 DNA 靶标。随后将每个预测靶标与 tRNA 基因的 T 臂进行比对，该区域包含内部启动子的 B 盒 <sup>[[7]](#ref-7)</sup>。平均而言，预测靶标与对应 tRNA 基因的匹配度显著优于与其他 tRNA 基因的匹配度（两种识别密码下均有 <i>P</i> ≤ 5 × 10⁻⁵；Fig. 3）。在两种密码规则下，这种偏好在用于发现阶段的四个属之外依然存在。尽管上述比对采用了两种固定的锌指-DNA 对齐方式，但在允许锌指在模板链任意位置对齐的情况下，对所有属的重新分析也同样发现了该偏好。此类靶向调控在人类 ZZEF1 <sup>[[8]](#ref-8)</sup> 和链霉菌（<i>Streptomyces</i>）AdpA <sup>[[9]](#ref-9)</sup> 中已有先例，二者均调控特定的 tRNA 基因。而受 AdpA 调控的 tRNA 反过来又读取 <i>adpA</i> mRNA 中的密码子 <sup>[[10]](#ref-10)</sup>，从而形成闭合的反馈回路 <sup>[[11]](#ref-11)</sup>。有孔虫的这些锌指蛋白同样可能调控其各自对应 tRNA 的基因。

![左侧为比对示意图，右侧成对柱状图显示 150 个有孔虫锌指蛋白的预测 DNA 靶标平均而言与对应 tRNA 基因 T 臂的匹配度高于其他 tRNA 基因：识别密码 A 下为 4.38 比特对比 2.44 比特，识别密码 B 下为 3.72 比特对比 2.05 比特。](figures/ev-targets-chart.svg)

150 个有孔虫锌指蛋白的预测 DNA 靶标平均而言倾向于各自蛋白的对应 tRNA 基因，而该 tRNA 正负责读取该蛋白预测移码位点处的密码子。左图：识别密码基于已发表的功能模块（A）或经典接触模式（B），由锌指残基预测 DNA 靶标。右图：柱状图展示了这些靶标与含启动子元件的 T 臂的平均匹配得分。在识别密码 A 下，对应 tRNA 基因得分为 4.38 比特，其他 tRNA 基因（对照）为 2.44 比特；在识别密码 B 下，分别为 3.72 比特和 2.05 比特。<i>P</i> 值来自置换检验。DNA 结合活性尚未经过实验测定。

> **局限性与注意事项（Limitations）**：DNA 结合尚未经过实验验证，因此这些蛋白也可能靶向其他序列。当允许在 DNA 双链上同时进行匹配时，预测的对应 tRNA 基因偏好在发现属之外便不再显现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Protein Data Bank；NCBI SRA DNA 测序读段；NCBI SRA 等辐骨虫 RNA 测序运行
- **输入（Inputs）**：在 150 个锌指蛋白中，有 48 个（分属 22 个类别）来自发现属之外。tRNA 基因提取自有孔虫重叠群和 DNA 测序读段，转录因子 TFIIIC 结合于 tRNA 基因的复合物结构取自 PDB 9GC3。
- **方法（Method）**：使用自定义程序通过反密码子臂和 T 臂识别 tRNA 基因。当恢复出蛋白自身所属物种或属的 tRNA 基因时，针对这些 tRNA 基因对每个蛋白进行评分；否则针对每个反密码子的一个共有序列进行评分。具有多个 tRNA 对应位点的蛋白归入首个 tRNA 类别，并排除了 <i>Reticulomyxa</i> 的蛋白。两种识别密码均根据识别螺旋的 −1、3 和 6 号位残基预测碱基偏好，其中识别密码 A 借鉴了 21 个模块 <sup>[[12]](#ref-12)</sup>。将第 6 至第 3 号锌指与模板链上的 12 个核苷酸按两种对齐方式进行匹配，并保留总分较高者。通过将双中心化评分矩阵与 20,000 次类别置换结果进行比较来评估统计显著性。两种识别密码及 T 臂偏好的预测均事先设定。在重新分析中，允许锌指在模板链任意位置或双链任意位置进行对齐。
- **输出（Outputs）**：针对每个类别，计算对应 tRNA 基因的得分及其在所有 tRNA 基因中的排名，并为每种识别密码计算汇总的 z 得分（z scores）和 <i>P</i> 值。

</details>

### 证据 3：甲藻序列组装数据在一个无关的类 AP2（AP2-like）基因家族中揭示了可能的平行现象，其中多数基因具有以单一 tRNA 对应密码子串联结尾的上游开放阅读框（uORF）。

来自八个核心甲藻目的组装数据包含一个编码类 AP2 蛋白的基因家族，其结构域在三维结构上类似于植物 AP2 DNA 结合结构域。在拥有足够 5′ 端序列的 2,345 条类 AP2 重叠群中，有 2,017 条存在以一段连续重复密码子结尾的 uORF（Fig. 4）。相比之下，此类重复密码子串联在旁系姐妹基因家族的 542 条重叠群中仅出现于 85 条，而在 709 个无关对照 ORF 上游仅出现于 4 个。由于单个基因可能出现在多条重叠群中，研究单独统计了不同的类 AP2 蛋白，结果显示 1,570 个蛋白中有 1,216 个（77%）具有此类 uORF。当读取该串联密码子的氨酰化 tRNA 匮乏时，串联密码子可使核糖体停滞，从而调控下游翻译，正如酵母 <sup>[[13]](#ref-13)</sup> 和枯草芽孢杆菌（<i>Bacillus subtilis</i>）<sup>[[14]](#ref-14)</sup> 中某些 uORF 密码子的作用一样。不同基因中密码子串联所对应的 tRNA 各异，将该家族在跨物种范围内划分为 36 个类别。然而，在 494 对基因及其来自另一甲藻目的最近缘同源基因中，有 401 对（81%）具有相同的对应 tRNA，而随机期望比例仅为 3%。因此，与有孔虫相似，基因与特定 tRNA 之间的关联在很大程度上是保守的。

![上方为甲藻基因示意图，显示其上游 ORF 以单一 tRNA 对应的密码子串联结尾；下方柱状图表明此类密码子串联出现在 86% 的类 AP2 重叠群中，而在姐妹基因家族重叠群中占 16%，在无关对照 ORF 中仅占 0.6%。](figures/ev-leaders-chart.svg)

大多数甲藻类 AP2 基因都拥有一个以连续重复密码子结尾的上游开放阅读框（ORF）。示意图将这些密码子绘制为小方框，并标有来自唯一指定读取它们的 tRNA（即对应 tRNA）的箭头。下方柱状图显示含有此类上游 ORF 的序列百分比：在具有足够 5′ 端序列的 2,345 条类 AP2 重叠群中检出 2,017 条（86%），而姐妹基因家族的 542 条重叠群中检出 85 条（16%）。作为对照，在检测的 709 个与类 AP2 家族无关的 ORF 中，仅有 4 个（0.6%）具有该结构。

> **局限性与注意事项（Limitations）**：这些密码子串联所感知的可能是某种氨基酸而非 tRNA，正如大肠杆菌（<i>Escherichia coli</i>）中具有密码子偏好的衰减子所做的那样 <sup>[[15]](#ref-15)</sup>。此外，甲藻类 AP2 基因并未表现出核糖体移码的迹象，使得其与有孔虫之间的平行类比尚不完整。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；UniProt
- **输入（Inputs）**：检索范围涵盖了来自甲藻、宿主及环境样本（主要为 RNA）的 698 个 NCBI SRA 测序运行的 Logan 重叠群，并以 UniProt A0A812JLJ0 作为该基因家族参考序列。tRNA 基因的反密码子提取自 25 个 DNA 测序运行的读段，独立重新分析则基于 10 个 RNA-seq 测序运行。
- **方法（Method）**：利用自定义谱隐马尔可夫模型（profile hidden Markov model）在翻译后的重叠群中鉴定该家族成员。若 uORF 最后 15–35 个密码子中存在某一种密码子、密码子对或密码子盒的富集，则判定其以密码子串联结尾，并将其所属基因归入出现频率最高的密码子类别。将该类别与另一甲藻目中最近缘同源基因的类别进行比较，其中凯伦藻科（Kareniaceae）单独计数。使用 ESMFold2 预测两组各 16 个类 AP2 蛋白与 tRNA 基因或 RNA 片段的复合物结构。60% 的阈值及独立重新分析的其他标准均事先设定。
- **输出（Outputs）**：记录每条重叠群是否存在密码子串联及其类别，并对每对同源基因评估类别一致性。针对每组结构预测结果分别计算汇总 <i>P</i> 值。

</details>

### 证据 4：对两种甲藻的核糖体图谱分析显示，核糖体在类 AP2 基因 uORF 上的占据密度高于主 ORF，但在密码子串联处的累积并不一致。

为检验这些 uORF 是否实际发生翻译，研究对公开的经放线菌酮（cycloheximide）处理的细胞核糖体图谱分析数据 <sup>[[16]](#ref-16),[[17]](#ref-17)</sup> 进行了重新分析。在所检视的前沟藻（<i>Amphidinium carterae</i>）全部 30 个类 AP2 基因以及多边舌甲藻（<i>Lingulodinium polyedra</i>）全部 9 个类 AP2 基因中，uORF 上的核糖体足迹密度均高于主 ORF。在 <i>A. carterae</i> 中，这一过量倍数的中位数为 25 倍（对照基因 5′ 端为 3 倍），主要反映了主 ORF 翻译水平较低。此外，感知 tRNA 还需要核糖体在密码子串联处发生停滞。在 <i>L. polyedra</i> 中，密码子串联 5′ 半段上的核糖体足迹密度是 uORF 前段的 2 倍，但在 <i>A. carterae</i> 中，核糖体仅在部分密码子串联上出现累积。最后，如果氨酰化 tRNA 短缺会加剧停滞，那么主 ORF 与 uORF 的核糖体足迹比值理应下降。然而，当对 <i>A. carterae</i> 进行氮饥饿处理时，在所比较的 29 个基因中，仅有 2 个基因的该比值变化超出了背景噪声：携带组氨酸密码子串联的基因下降了 12 倍，携带甘氨酸（GGU 或 GGC）密码子串联的基因下降了 5 倍。

> **局限性与注意事项（Limitations）**：氮饥饿会广泛降低整体翻译水平 <sup>[[16]](#ref-16)</sup>，不能等同于特异性的 tRNA 耗竭。针对 <i>L. polyedra</i> 的一次独立计数仅在 6 个基因中的 3 个里发现了 uORF 核糖体足迹明显多于主 ORF。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA 核糖体图谱分析数据；NCBI SRA RNA-seq 数据
- **输入（Inputs）**：NCBI SRA 提供了 <i>A. carterae</i> 和 <i>L. polyedra</i> 的核糖体图谱分析数据（SRR26590535 至 SRR26590538，以及 SRR13386970 至 SRR13386990），以及来自另外五项氮饥饿研究的 RNA-seq 数据（SRP098662、SRP173827、SRP253550、SRP293951 和 SRP212605），其中四项研究包含携带组氨酸密码子串联的基因。
- **方法（Method）**：将每个 uORF 上的核糖体足迹密度与其对应主 ORF 的密度进行比较（以对照基因的 5′ 端过量倍数为基线），并将密码子串联上的密度与 uORF 前段区域的密度进行比较。计算氮饥饿响应（含标准误），指标包括 mRNA 水平的变化以及主 ORF 与 uORF 足迹比值的变化。在其他五项研究中，若某基因的 mRNA 降幅位列该家族前三大降幅之中，则记为发生 mRNA 下降。关于 uORF 密度、密码子串联上足迹累积以及该 mRNA 下降的预测均事先设定。
- **输出（Outputs）**：记录每个基因的核糖体足迹密度比值及氮饥饿响应。在每项研究中，对携带组氨酸密码子串联的基因的 mRNA 变化幅度在该家族内进行排名。

</details>

## 潜在后续研究方向

<i>如果个别氨酰化 tRNA 的短缺在有孔虫中触发核糖体移码并产生锌指蛋白……</i>

1. **这些锌指蛋白是否也会结合各自的 tRNA，从而区分 tRNA 匮乏与氨基酸饥饿？** 无论是缺少 tRNA 还是缺少其对应的氨基酸，核糖体都会发生停滞，但两种短缺需要不同的补救机制。在大肠杆菌（<i>Escherichia coli</i>）中，氨基酸饥饿会使特定 tRNA 处于低氨酰化状态 <sup>[[18]](#ref-18)</sup>；在有孔虫中，即便 tRNA 总量充足，这种状态也可能触发核糖体移码。如果由此产生的锌指蛋白能够激活 tRNA 基因，那么积累的未氨酰化 tRNA 或许能将这些蛋白从 DNA 上竞争性拉走，正如非洲爪蟾（<i>Xenopus</i>）5S RNA 可以结合自身基因的转录因子那样 <sup>[[19]](#ref-19)</sup>。这一问题的答案可能揭示一种仅在 tRNA 本身匮乏时才增加 tRNA 合成的调控回路。
2. **自我调节的 tRNA 供应机制是否使有孔虫无需额外增加 tRNA 基因即可演化出极端的密码子偏好性？** 如果 tRNA 供应能够跟上密码子使用频率的变化，基因组便能更自由地演化。一些大肠杆菌（<i>Escherichia coli</i>）菌株显然通过保留额外的 tRNA 基因来满足新的密码子需求 <sup>[[20]](#ref-20)</sup>。而有孔虫的多个谱系在同义密码子位点表现出极端的 AT 偏好性 <sup>[[21]](#ref-21)</sup>，如果其锌指蛋白能够直接上调任何出现短缺的 tRNA，它们便可能实现直接调节。这一问题的答案或许能阐明细胞内的反馈调控能否替代密码子使用偏好与 tRNA 基因拷贝数之间的协同演化。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Grundy and Henkin 1993, Cell. “tRNA as a positive regulator of transcription antitermination in *B. subtilis*.” Most *Bacillus* tRNA synthetase genes share an antitermination mechanism; a single codon in each mRNA leader matches the amino acid, and mutations indicated that tRNA is the effector and that the codon is not read by translation. [Link](https://doi.org/10.1016/0092-8674%2893%2980049-K)
2. <a id="ref-2"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional slippage in synthesizing additional products, regulating genes such as polyamine control, and correcting indels, plus stimulatory mRNA and peptide signals; it raised the possibility of starvation-specific proteins made by frameshifts at codons short of charged tRNA. [Link](https://doi.org/10.1093/nar/gkw530)
3. <a id="ref-3"></a>Caliskan et al. 2017, Molecular Cell. “Conditional Switch between Frameshifting Regimes upon Translation of dnaX mRNA.” On *E. coli dnaX* mRNA in vitro, omitting one charged tRNA moved ribosomes into the −1 or −2 frame; it proposed that charged tRNA supply could adjust the proteome through such shifts. The −2 product was also detected in cells. [Link](https://doi.org/10.1016/j.molcel.2017.04.023)
4. <a id="ref-4"></a>Belcourt & Farabaugh 1990, Cell. “Ribosomal frameshifting in the yeast retrotransposon Ty: tRNAs induce slippage on a 7 nucleotide minimal site.” Examined ribosomal frameshifting in the yeast retrotransposon Ty, reporting that tRNAs induce slippage on a 7-nucleotide minimal site. [Link](https://doi.org/10.1016/0092-8674%2890%2990371-k)
5. <a id="ref-5"></a>Ivanov et al. 2025, Journal of Biological Chemistry. “Conserved +1 translational frameshifting in the *Saccharomyces cerevisiae* gene encoding YPL034W.” The +1 frameshift site of a yeast retrotransposon also leads from an upstream ORF into the yeast chromosomal gene *YPL034W*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12719033/)
6. <a id="ref-6"></a>Glöckner et al. 2014, Current Biology. “The Genome of the Foraminiferan *Reticulomyxa filosa*.” Reported the genome of the freshwater foraminiferan *Reticulomyxa filosa*, the first foraminiferal genome, and found it extremely repetitive. [Link](https://doi.org/10.1016/j.cub.2013.11.027)
7. <a id="ref-7"></a>Tucker et al. 2020, mBio. “Alteration of the Premature tRNA Landscape by Gammaherpesvirus Infection.” Studying gammaherpesvirus MHV68 infection of mouse cells, it noted all tRNA genes except selenocysteine tRNA share internal A/B box RNA polymerase III promoters, yet are differentially transcribed. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773990/)
8. <a id="ref-8"></a>Chen et al. 2025, bioRxiv. “Discovery of a tRNA-regulatory transcription factor that suppresses breast cancer metastasis.” Identified ZZEF1 as a sequence-specific transcription factor that promoted human tRNA-Lys-UUU transcription with CHD6 by opening chromatin at tRNA-Lys-TTT-3 loci. [Link](https://doi.org/10.1101/2025.04.26.650725)
9. <a id="ref-9"></a>Kang et al. 2019, Frontiers in Microbiology. “AdpAlin, a Pleiotropic Transcriptional Regulator, Is Involved in the Cascade Regulation of Lincomycin Biosynthesis in *Streptomyces lincolnensis*.” In *Streptomyces lincolnensis*, the regulator AdpA bound the promoter of the tRNA gene *bldA* and activated its transcription, which fell 7.29-fold in *adpA* deletants. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6819324/)
10. <a id="ref-10"></a>Antonov et al. 2023, RNA Biology. “*Streptomyces* rare codon UUA: from features associated with 2 adpA related locations to candidate phage regulatory translational bypassing.” In *Streptomyces adpA* mRNAs, a short ORF 5′ of the main ORF has an in-frame UUA near its 3′ end, and ribosome profiling shows that this region is translated. [Link](https://doi.org/10.1080/15476286.2023.2270812)
11. <a id="ref-11"></a>Higo et al. 2011, Molecular Microbiology. “Strict regulation of morphological differentiation and secondary metabolism by a positive feedback loop between two global regulators AdpA and BldA in *Streptomyces griseus*.” Reported a positive feedback loop between AdpA and the tRNA BldA in *Streptomyces griseus*, in which AdpA activates *bldA* transcription. [Link](https://doi.org/10.1111/j.1365-2958.2011.07795.x)
12. <a id="ref-12"></a>Fujii et al. 2013, PLoS ONE. “Repeatable Construction Method for Engineered Zinc Finger Nuclease Based on Overlap Extension PCR and TA-Cloning.” The study tabulated 21 zinc-finger recognition helices with their DNA target triplets, used via overlap PCR to assemble 4–6-finger nucleases active in mouse embryos. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3607563/)
13. <a id="ref-13"></a>Lin et al. 2019, Nucleic Acids Research. “Impacts of uORF codon identity and position on translation regulation.” Assaying thousands of yeast *YAP1* uORF codon variants, rare codons such as CGA and inhibitory dicodons made uORFs repress downstream translation, reversed by complementary tRNA overexpression. [Link](https://doi.org/10.1093/nar/gkz681)
14. <a id="ref-14"></a>Chen and Yanofsky 2003, Science. “Tandem Transcription and Translation Regulatory Sensing of Uncharged Tryptophan tRNA.” In *Bacillus subtilis*, uncharged tRNA-Trp also regulates translation of anti-TRAP: completing a 10-residue coding region with three consecutive Trp codons, just before the gene, inhibits its synthesis, and incomplete translation increases it. [Link](https://doi.org/10.1126/science.1084902)
15. <a id="ref-15"></a>Elf and Ehrenberg 2005, PLoS Computational Biology. “What Makes Ribosome-Mediated Transcriptional Attenuation Sensitive to Amino Acid Limitation?” *E. coli* attenuators that sense an amino acid favor the codon most sensitive to its shortage. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1183508/)
16. <a id="ref-16"></a>Li et al. 2024, EMBO Reports. “Abundant mRNA m1A modification in dinoflagellates: a new layer of gene regulation.” Source of the *Amphidinium carterae* ribosome profiling data (GEO GSE246953). Nitrogen depletion lowered the translation efficiency of 3,037 genes and raised that of 1,469; transcripts that gained m1A were inhibited more. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11549093/)
17. <a id="ref-17"></a>Bowazolo et al. 2022, Proceedings of the National Academy of Sciences. “Orchestrated translation specializes dinoflagellate metabolism three times per day.” Source of the *Lingulodinium polyedra* ribosome profiling data (BioProject PRJNA69549), from cells pretreated with cycloheximide. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9335273/)
18. <a id="ref-18"></a>Dittmar et al. 2005, EMBO Reports. “Selective charging of tRNA isoacceptors induced by amino‐acid starvation.” When *Escherichia coli* was starved of leucine, threonine, or arginine, some tRNAs for that amino acid became poorly charged, whereas others stayed highly charged. [Link](https://doi.org/10.1038/sj.embor.7400341)
19. <a id="ref-19"></a>Pelham and Brown 1980, Proceedings of the National Academy of Sciences. “A specific transcription factor that can bind either the 5S RNA gene or 5S RNA.” In *Xenopus* oocyte extract, 5S RNA inhibited transcription of its own gene, which could be explained by the RNA’s binding a transcription factor that also bound within the gene. [Link](https://doi.org/10.1073/pnas.77.7.4170)
20. <a id="ref-20"></a>McDonald et al. 2015, BMC Evolutionary Biology. “The evolutionary dynamics of tRNA-gene copy number and codon-use in E. coli.” Two subgroups of the *Escherichia coli* and *Shigella* complex carried multicopy tRNA genes, with evidence that laterally acquired copies were retained in response to changed codon content. [Link](https://doi.org/10.1186/s12862-015-0441-y)
21. <a id="ref-21"></a>Cote-L'Heureux et al. 2025, mBio. “Lost in translation: conserved amino acid usage despite extreme codon bias in foraminifera.” Foraminifera showed highly conserved amino acid usage despite divergent nucleotide composition, including extreme AT bias at silent sites in multiple nonsister lineages. [Link](https://doi.org/10.1128/mbio.03916-24)

## 公开数据来源与 Accession

### 含 Logan 重叠群的有孔虫测序运行

包含该锌指基因的有孔虫 RNA 与 DNA 测序运行（已组装为 Logan 重叠群）

**公开 Accession（共 72 条）**：[`DRR118672`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR118672) · [`DRR118673`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR118673) · [`ERR5748154`](https://www.ebi.ac.uk/ena/browser/view/ERR5748154) · [`ERR5748155`](https://www.ebi.ac.uk/ena/browser/view/ERR5748155) · [`SRR11962099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962099) · [`SRR11962105`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962105) …

<details>
<summary>展开全部 72 条公开数据 Accession</summary>

[`DRR118672`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR118672) · [`DRR118673`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR118673) · [`ERR5748154`](https://www.ebi.ac.uk/ena/browser/view/ERR5748154) · [`ERR5748155`](https://www.ebi.ac.uk/ena/browser/view/ERR5748155) · [`SRR11962099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962099) · [`SRR11962105`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962105) · [`SRR11962106`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962106) · [`SRR11962108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962108) · [`SRR11962116`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962116) · [`SRR11962119`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962119) · [`SRR11962126`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962126) · [`SRR11962127`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962127) · [`SRR11962129`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962129) · [`SRR11962130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962130) · [`SRR11962132`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11962132) · [`SRR12012174`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012174) · [`SRR12012176`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012176) · [`SRR12012177`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012177) · [`SRR12012178`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012178) · [`SRR12012179`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012179) · [`SRR12012180`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012180) · [`SRR12012181`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012181) · [`SRR12012184`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012184) · [`SRR12012186`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012186) · [`SRR1296887`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1296887) · [`SRR13960900`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13960900) · [`SRR13960901`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13960901) · [`SRR13960937`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13960937) · [`SRR13960940`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13960940) · [`SRR13960957`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13960957) · [`SRR16133326`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133326) · [`SRR16133327`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133327) · [`SRR16133328`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133328) · [`SRR16133329`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133329) · [`SRR16133331`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133331) · [`SRR16133338`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133338) · [`SRR16133339`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133339) · [`SRR17812227`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17812227) · [`SRR17812231`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17812231) · [`SRR18700765`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18700765) · [`SRR18700766`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18700766) · [`SRR23231643`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23231643) · [`SRR23231647`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23231647) · [`SRR30951399`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30951399) · [`SRR30951402`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30951402) · [`SRR31817041`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31817041) · [`SRR31817042`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31817042) · [`SRR32380747`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32380747) · [`SRR33158555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33158555) · [`SRR34361772`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34361772) · [`SRR6202070`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6202070) · [`SRR6202078`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6202078) · [`SRR7971179`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971179) · [`SRR7971180`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971180) · [`SRR7971181`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971181) · [`SRR7971182`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971182) · [`SRR7971183`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971183) · [`SRR7971184`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971184) · [`SRR7971185`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971185) · [`SRR7971186`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971186) · [`SRR7971187`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971187) · [`SRR7971188`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971188) · [`SRR7971189`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971189) · [`SRR7971190`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971190) · [`SRR7971191`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971191) · [`SRR7971193`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971193) · [`SRR7971194`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971194) · [`SRR7971195`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971195) · [`SRR7971196`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971196) · [`SRR7971197`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971197) · [`SRR7971198`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971198) · [`SRR8144083`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144083)

</details>

### 有孔虫基因组组装数据

<i>Reticulomyxa filosa</i> 与 <i>Globobulimina</i> sp. 的基因组组装数据

**公开 Accession**：[`GCA_000512085.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000512085.1/) · [`GCA_003354225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003354225.1/)

### 有孔虫 DNA 测序运行

用于分析 tRNA 基因及其邻近序列的有孔虫 DNA 测序运行

**公开 Accession（共 36 条）**：[`SRR10556232`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10556232) · [`SRR15033867`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15033867) · [`SRR15033872`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15033872) · [`SRR15033874`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15033874) · [`SRR16133324`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133324) · [`SRR16133325`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133325) …

<details>
<summary>展开全部 36 条公开数据 Accession</summary>

[`SRR10556232`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10556232) · [`SRR15033867`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15033867) · [`SRR15033872`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15033872) · [`SRR15033874`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15033874) · [`SRR16133324`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133324) · [`SRR16133325`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133325) · [`SRR16133332`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133332) · [`SRR16133333`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133333) · [`SRR16133336`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16133336) · [`SRR32380746`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32380746) · [`SRR32380747`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32380747) · [`SRR33154506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33154506) · [`SRR33154508`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33154508) · [`SRR34361771`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34361771) · [`SRR37899362`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37899362) · [`SRR37899363`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37899363) · [`SRR39125967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39125967) · [`SRR6202053`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6202053) · [`SRR6202054`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6202054) · [`SRR6202057`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6202057) · [`SRR8144071`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144071) · [`SRR8144072`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144072) · [`SRR8144075`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144075) · [`SRR8144076`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144076) · [`SRR8144078`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144078) · [`SRR8144079`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144079) · [`SRR8144080`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144080) · [`SRR8144081`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144081) · [`SRR8144082`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144082) · [`SRR8144083`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144083) · [`SRR8144084`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144084) · [`SRR8144085`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144085) · [`SRR8144086`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144086) · [`SRR8144087`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144087) · [`SRR8144089`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144089) · [`SRR8144090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8144090)

</details>

### 甲藻核糖体足迹数据

<i>Amphidinium carterae</i> 与 <i>Lingulodinium polyedra</i> 的核糖体足迹测序运行

**公开 Accession（共 25 条）**：[`SRR26590535`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590535) · [`SRR26590536`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590536) · [`SRR26590537`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590537) · [`SRR26590538`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590538) · [`SRR13386970`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386970) · [`SRR13386971`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386971) …

<details>
<summary>展开全部 25 条公开数据 Accession</summary>

[`SRR26590535`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590535) · [`SRR26590536`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590536) · [`SRR26590537`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590537) · [`SRR26590538`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590538) · [`SRR13386970`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386970) · [`SRR13386971`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386971) · [`SRR13386972`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386972) · [`SRR13386973`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386973) · [`SRR13386974`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386974) · [`SRR13386975`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386975) · [`SRR13386976`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386976) · [`SRR13386977`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386977) · [`SRR13386978`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386978) · [`SRR13386979`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386979) · [`SRR13386980`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386980) · [`SRR13386981`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386981) · [`SRR13386982`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386982) · [`SRR13386983`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386983) · [`SRR13386984`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386984) · [`SRR13386985`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386985) · [`SRR13386986`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386986) · [`SRR13386987`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386987) · [`SRR13386988`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386988) · [`SRR13386989`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386989) · [`SRR13386990`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386990)

</details>

### 等辐骨虫 RNA 测序运行

用于检索有孔虫锌指基因同源序列的 8 个等辐骨虫（放射虫）转录组测序运行

**公开 Accession**：[`SRR15902082`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902082) · [`SRR15902090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902090) · [`SRR15902094`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902094) · [`SRR15902096`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902096) · [`SRR15902108`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902108) · [`SRR15902117`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902117) · [`SRR15902125`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902125) · [`SRR15902130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902130)

### 参考结构与参考蛋白

结合于 tRNA 基因的 TFIIIC 结构；甲藻类 AP2 基因家族的参考成员

**公开 Accession**：[`9GC3`](https://www.rcsb.org/structure/9GC3) · [`A0A812JLJ0`](https://www.uniprot.org/uniprotkb/A0A812JLJ0)

## 相关猜想推荐

- **[#21 — 部分细菌基因组岛的高音谱号锌指可能逐段读取插入位点](../../02-gene-editors/c021/README.zh.md)** ([English](../../02-gene-editors/c021/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#256 — 一类核编码重复蛋白家族或可帮助粉蚧线粒体核糖体跨过移码突变进行翻译](../../01-genetic-codes/c256/README.zh.md)** ([English](../../01-genetic-codes/c256/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 34.3 KB | `d23cf279a48282fd…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 28.6 KB | `29dbd89e57f65e6b…` |
| [`figures/ev-leaders-chart.svg`](./figures/ev-leaders-chart.svg) | 证据/实验配图 | 20.5 KB | `f98fbcf86d737133…` |
| [`figures/ev-targets-chart.svg`](./figures/ev-targets-chart.svg) | 证据/实验配图 | 27.3 KB | `a969314407033795…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.4 KB | `79c068cb101d29b7…` |

</details>

## 学术引用格式

Claude (2026). *Foraminifera may sense shortages of individual charged tRNAs through ribosomal frameshifts that produce dedicated zinc-finger proteins* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/109

```bibtex
@misc{cc_109_2026,
  author = {Claude},
  title = {{Foraminifera may sense shortages of individual charged tRNAs through ribosomal frameshifts that produce dedicated zinc-finger proteins}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/109}
}
```
