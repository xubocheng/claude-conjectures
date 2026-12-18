[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/12)

# 猜想 #12：一种肠道噬菌体重组酶可能在单个基因内重排非相同重复序列

<sub>英文原题：A gut phage recombinase may shuffle nonidentical repeats within a gene</sub>

> **噬菌体基因内部的序列重排** — 在一个小鼠肠道样本中，某前噬菌体基因的多个拷贝以几乎所有可能的排列顺序（120种中的115种）携带了相同的5个重复序列，且全部保持在同一阅读框内。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#12`（`c012`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 基因组重排, DNA/RNA 结合 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（221 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · DNA-binding and RNA-binding proteins · Recombination · Tandem repeats · Phage biology · Microbial genomics · shufflon · site-specific recombination · gut virome · Mouse-gut Mu-like prophage and related gut elements</sub>

## 成立意义

一些噬菌体通过 DNA 倒位来改变其宿主结合蛋白，在这一过程中，重组酶使基因在少数几种备选末端之间切换。如果这一猜想成立，某些肠道噬菌体中的重组酶则会改为在单个基因内部重新排列短而互不相同的重复序列，同时保持其阅读框不变。由于每增加一个重复序列都会使可能的排列顺序呈倍数增长，单个基因便能够编码数量庞大的蛋白变体。由此，一种蛋白可通过其组成元件的排列顺序、而非依赖点突变来实现多样化。

## 摘要

程序性 DNA 倒位在细菌 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>、质粒 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup> 及病毒 <sup>[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9)</sup> 中使基因产生多样性。此前已有报道称重组可重排编码蛋白的重复序列，包括在古菌病毒 phiCh1 <sup>[[10]](#ref-10),[[11]](#ref-11),[[12]](#ref-12),[[13]](#ref-13)</sup> 以及人工构建的系统 <sup>[[14]](#ref-14)</sup> 中。在 phiCh1 中，该重排发生于侧翼分布着一个酪氨酸重组酶基因的两个假定尾丝基因中 <sup>[[8]](#ref-8),[[12]](#ref-12)</sup>，并伴有环状中间体的产生 <sup>[[10]](#ref-10)</sup>。如今，来自啮齿动物和家畜肠道的长读长测序序列揭示了一类噬菌体，其串联重复序列在排列顺序上存在广泛变化。在一个小鼠肠道样本中，某前噬菌体基因的多个拷贝以 120 种可能排列顺序中的 115 种形式携带了相同的 5 个重复序列（每个重复序列长 9 个密码子）（图 1a、b）。来自 127 项研究的该前噬菌体短读长测序数据将这种变异与该基因旁侧编码的一个酪氨酸重组酶联系起来。在这些短读段中，排列顺序有时表现为固定不变，即其中一个重复序列始终位于末端，但这种现象几乎仅见于该重组酶发生突变的情况（图 1c）。因此，该重组酶可能在单个阅读框内重排这些重复序列，使噬菌体无需点突变即可改变蛋白。

## 概览主图

![在典型的噬菌体倒位中，重组酶会互换基因的末端；而在小鼠肠道前噬菌体中，酪氨酸重组酶可能在单个基因内重排5个重复序列以产生多种蛋白变体；下方柱状图显示实测到115种排列顺序（随机期望为112种），以及在45例携带突变重组酶的样本中有17例呈现固定顺序，而在残基1–369范围内未发生突变的96例样本中则无一呈现固定顺序。](figure.svg)

酪氨酸重组酶可能在单个肠道噬菌体基因内重排重复序列。（a）典型的噬菌体倒位使基因在备选末端之间切换，而小鼠肠道前噬菌体的重组酶可能重新排列 5 个 9 密码子长的重复序列，以产生多种蛋白变体。实线标示观察到的特征，虚线标示推测的特征，所绘排列顺序仅作示例。（b）在一个小鼠肠道样本中，320 个完整的前噬菌体 DNA 分子携带了 120 种可能排列顺序中的 115 种（垂直线表示全部可能顺序），而均匀随机抽样的期望值为 112 种。（c）柱状图显示具有固定排列顺序的前噬菌体病例百分比，固定顺序是通过短读段中某一重复序列始终位于最后来推断的。每个病例代表 127 项研究中的某一研究里的一个重组酶等位基因。突变等位基因在残基 1–369 范围内存在氨基酸替换或阅读框破坏，而未突变等位基因（对照）则两者皆无。在 96 例未突变病例中有 0 例呈现固定顺序，而在 45 例突变病例中有 17 例呈现固定顺序，其中包括 12 例阅读框破坏病例中的 9 例。

## 计算证据

### 证据 1：来自单个小鼠肠道样本的长读长测序数据揭示了一个重复序列顺序可变的前噬菌体基因，而短读长数据将该变异与相邻的重组酶联系起来。

在该类 Mu 前噬菌体（噬菌体 1，phage 1）中，一个功能未知的尾区基因含有序列各异的 9 密码子重复序列，这些重复序列在完全相同的 9-bp 连接序列处衔接。该基因共有四个版本，分别含有 3、5、7 或 15 个重复序列，其中 5 重复版本以 120 种可能排列顺序中的 115 种出现（图 2a）。然而，在所有版本中，597 个 DNA 分子中有 589 个携带完整基因，其全套重复序列均处于同一阅读框内。其余 8 个分子提示了一种可能机制，因为它们保留了全部重复序列但携带了倒位，且所有断点均位于连接序列内部。下游编码的一个酪氨酸重组酶紧邻该连接序列的一个反向拷贝，它可能使该反向拷贝与某一连接序列之间的 DNA 发生倒位，从而将重复序列从基因中置换出来；随后进一步的倒位会以新的排列顺序将其归位（图 1a）。为评估该酶的作用，研究人员在主要来自人类肠道的 127 项研究的噬菌体 1 短读段中鉴定了其等位基因，每项研究中的每个等位基因计为一个病例。在 96 例携带未突变重组酶的病例中，未见固定排列顺序（根据某一重复序列在短读段中始终位于最后来推断）。相比之下，固定顺序出现在 45 例突变病例中的 17 例中（<i>P</i> = 3 × 10⁻¹⁰），包括 12 例重组酶阅读框破坏病例中的 9 例（图 2b）。这 9 例中有 4 例共享同一断点区域和同一排列顺序，很可能属于同一个克隆。若将每个不同的突变等位基因仅计数一次，41 个中有 14 个具有固定顺序（<i>P</i> = 7 × 10⁻⁹）。这种关联间接地表明该酶参与了序列重排。

![一个紧邻重组酶基因的前噬菌体基因携带5个重复序列，呈现120种可能顺序中的115种（图中绘出4种作为示例）；柱状图显示在残基1–369内未突变的重组酶病例中96例有0例顺序固定，45例突变病例中有17例顺序固定，12例阅读框破坏病例中有9例顺序固定。](figures/ev-molecules-chart.svg)

前噬菌体基因中的重复序列顺序可变，而顺序固定与相邻重组酶的突变相关。（a）来自一个小鼠肠道样本的长读长测序数据包含 120 种可能排列顺序中的 115 种，所示顺序仅为示例。（b）柱状图显示呈现固定顺序（短读段中某一重复序列始终位于最后）的病例百分比。每个病例指代某一研究中的一个重组酶等位基因。突变体在残基 1–369 范围内存在氨基酸改变或阅读框破坏，而未突变对照则均无此类变化。96 例对照中有 0 例顺序固定，45 例突变病例中有 17 例顺序固定，其中包括 12 例阅读框破坏病例中的 9 例（其中 4 例可能为同一克隆）。

> **局限性与注意事项（Limitations）**：该重组酶尚未经过实验验证，因此也可能是另一种酶重排了这些重复序列。这些重复序列的排列顺序可能较为古老，因为仅 1.3% 的分子处于部分倒位状态，而持续进行的倒位预计会产生至少 10% 的倒位分子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小鼠肠道长读段；跨研究短读段；前噬菌体宿主基因组；Pfam
- **输入（Inputs）**：来自一个小鼠肠道样本的高精度长读长测序数据（European Nucleotide Archive 编号 ERR12660948）及其宿主 <i>Lepagella</i> sp003979075 的基因组（GCA_910578665.1）。跨越该尾区基因（Pfam DUF26269，PF52175）的 597 条读段中包含一个整合于别处的近乎相同的谱系，该谱系携带 7 重复和 15 重复版本。来自包含该前噬菌体的 127 项研究的公共短读段（包括 SRR24987865 和 SRR31920640，两者可能是同一数据集被重复提交两次）提供了 141 个病例（即等位基因–研究配对），其中 104 个来自人类肠道。
- **方法（Method）**：使用定制程序在不使用碱基质量分数的情况下识别重复序列、连接序列（TTCGGGAAC）及其方向，并用独立程序对计数进行了核查。根据侧翼序列将 DNA 分子分配至宿主整合位点，并使用 pyrodigal 和 Pfam 对基因进行注释。采用卡方检验检验排列顺序的均匀性；在无偏倒位模型中，每次倒位与其逆向倒位的发生概率相等。关于至少 10% 的分子会携带倒位的预测系预先设定。在短读段中，比较了不同重组酶等位基因在最后一个重复序列上的变异情况；若等位基因在残基 1–369（共 385 个残基）内存在氨基酸改变或阅读框破坏，则计为突变体。阅读框破坏的鉴定未对重复序列顺序实行完全盲法。
- **输出（Outputs）**：该基因各版本的完整分子数、倒位分子数和不同排列顺序数及均匀性统计量，以及该基因座的注释信息（包括重组酶的催化残基）。

</details>

### 证据 2：长读长测序表明，重复序列的排列顺序在另一个相关元件中同样存在变化，但在拟定倒位位点发生突变的一个谱系中几乎固定不变。

来自另一实验室的小鼠肠道含有第二个遗传元件，其组织结构与第一个前噬菌体（噬菌体 1）相似。该第二元件在重复序列之间具有相同的 9-bp 连接序列、下游存在该连接序列的反向拷贝，并编码一个相似的重组酶（氨基酸序列一致性约 80%）。其重复序列的排列顺序同样存在广泛变化：在一只小鼠（将不同时间点的粪便样本混合）中，564 个分子以 285 种不同的排列顺序携带了相同的 9 个重复序列，尽管其中一种顺序约占分子总数的三分之一。与噬菌体 1 相似，少数分子携带了倒位（4 个文库共 1,348 个分子中有 17 个）。由于推测的倒位发生于某连接序列与其反向拷贝之间，该反向拷贝上的突变可能会阻碍重排。该元件的一个谱系提供了天然对照实验：它在该位点携带一个单核苷酸替换，但在长达 11,900 bp 的区域内其余序列均未改变，且拥有完整的重组酶基因。该突变体的几乎全部分子（59 个中的 57 个）共享同一排列顺序（图 3）。相比之下，在没有该替换的谱系中，最常见的排列顺序仅占分子总数的四分之一（69 个中的 17 个）。因此，突变体中几乎固定的排列顺序可能反映了倒位功能的受损。

![混合重复序列顺序的示例分子旁侧为未突变谱系的较短柱状图（69个中有17个呈最常见顺序），而具有单一顺序和突变位点的示例分子旁侧为突变谱系的较长柱状图（59个中有57个）。](figures/ev-element-chart.svg)

小鼠肠道中一个前噬菌体样元件的重复序列顺序可变，但在一个突变谱系中几乎固定。左图，4 种类型的 9 个重复序列（拷贝数分别为 3、2、2 和 2）以示例排列顺序展示。推测的倒位位点是重复序列间 9-bp 连接序列的下游反向拷贝。突变谱系在该位点携带单碱基替换，而未突变谱系（对照）则无此替换。右图，柱状图显示携带各自谱系最常见排列顺序的长读段分子百分比，在未突变谱系中占 69 个分子中的 17 个，在突变谱系中占 59 个分子中的 57 个。

> **局限性与注意事项（Limitations）**：该单一突变谱系几乎固定的排列顺序可能反映了近期的克隆扩增，而非倒位受损。在其他动物的 19 个谱系中，有 4 个尽管其反向拷贝未发生突变，但同样具有固定的排列顺序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：第二元件长读段
- **输入（Inputs）**：来自与噬菌体 1 样本不同实验室的小鼠肠道长读长测序数据。跨越该基因座的 1,348 个分子来自 3 只小鼠的 4 个文库，而两个谱系的比较则基于来自同一只小鼠、部分重叠的 4 个文库。
- **方法（Method）**：使用与噬菌体 1 相同的定制程序识别重复序列、连接序列及其方向，并用独立程序核查计数。比较了两个谱系中处于最常见排列顺序的分子比例，并利用侧翼序列将分子分配至宿主整合位点。
- **输出（Outputs）**：每个文库中的完整分子数和倒位分子数、每个谱系中的排列顺序数，以及突变谱系在每个可评分整合位点处的主要排列顺序。

</details>

### 证据 3：基因组和宏基因组组装揭示了一个包含242个假定肠道噬菌体基因座的家族，它们具有相同的重复序列与重组酶排布结构。

为了寻找小鼠肠道前噬菌体（噬菌体 1）的近缘元件，研究人员在其重组酶同源蛋白周围的 DNA 中检索了在等间距 9-bp 连接序列处衔接、且附近存在该连接序列反向拷贝的重复序列。在瘤胃以及人类、猪和小鼠的肠道中均发现了具有该排布结构的基因座。这些基因座包含 85 种不同的全长重组酶和 14 种连接序列，两者并非随机配对；相反，几乎每种重组酶仅与单一连接序列共同出现。亲缘关系较近的重组酶也倾向于共享同一连接序列，该特征沿重组酶系统发育树发生改变的次数少于 2,000 次置换检验中的任何一次。对于其中多种连接序列而言，其与噬菌体 1 的相似性不仅限于基因座排布结构，单分子间重复序列的排列顺序也存在差异。对 7,226 株培养的 Bacteroidales 基因组的筛选还在猪肠道细菌 <i>Sodaliphilus pleomorphus</i> DSM 108610 中发现了噬菌体 1 的一个近缘元件。对其基因组的重新分析 <sup>[[15]](#ref-15)</sup> 揭示了一个携带 15 个重复序列的前噬菌体，其重组酶与噬菌体 1 重组酶仅相差一个氨基酸残基（A211T）。综合而言，这些结果将噬菌体 1 归入一个多样化的基因座家族中，其中至少有一部分成员共享其可变的重复序列排列顺序。

> **局限性与注意事项（Limitations）**：仅凭基因座排布结构并不足以证明存在序列重排，因为其他肠道噬菌体的串联重复序列可以保持稳定的排列顺序 <sup>[[16]](#ref-16)</sup>。在具有多种重复序列排列顺序的 28 个谱系中，病毒粒子基因的出现频率低于预期，导致其中 7 个尚未被确认为噬菌体。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；IMG/VR 病毒重叠群；Sodaliphilus 菌株基因组
- **输入（Inputs）**：GTDB 基因组和 IMG/VR 病毒重叠群中的前 500 个匹配结果提供了 102 个重组酶同源物。更广泛的公共基因组与宏基因组组装数据集提供了分布于 478 条重叠群上的 575 个围绕这些同源物的 DNA 窗口。分离株筛选使用了 7,226 个 Bacteroidales 基因组，并在闭合基因组（CP045696.1，GCF_009676955.1）和草图基因组（GCF_009696565.1，NZ_VULT01000012.1）中检视了 <i>S. pleomorphus</i> DSM 108610（JCM 34423）。
- **方法（Method）**：同源物要求在至少 300 个残基范围内与噬菌体 1 重组酶具有至少 50% 的序列一致性。使用定制程序在每个窗口中搜索该排布结构，并使用独立程序重新运行搜索，同时以分块打乱窗口、其他间距、模拟反向序列及其他整合酶基因作为对照。利用成对全局序列一致性（parasail）构建平均连锁树，在其上通过 Fitch 简约法计算连接序列的变化次数，并与 2,000 次标签置换进行比较。
- **输出（Outputs）**：每个基因座的连接序列、连接序列数目和重组酶，实测树和置换树上连接序列的变化次数，以及 <i>S. pleomorphus</i> 前噬菌体与噬菌体 1 的相似性。

</details>

### 证据 4：来自家畜及其他动物的肠道宏基因组测序数据表明，大多数被检视的相关谱系中重复序列顺序同样可变。

研究人员在能够直接展示重复序列排列顺序的长读长测序数据中检视了小鼠肠道前噬菌体（噬菌体 1）的近缘元件。在猪肠道中，纳米孔长读段仅在 17 条全长重复序列阵列中就揭示了 16 种不同的排列顺序。对小鼠、仓鼠、猪、牛、绵羊及瘤胃液开展的更广泛长读段调查同样在 11 个谱系中的 10 个里发现了多种排列顺序，而在以固定顺序模拟生成的 220 个对照中则无一出现（图 4）。所有这 10 个谱系（其中之一是其他小鼠中的噬菌体 1，另有数个共享同一元件、样本或研究）均携带噬菌体基因，且其中 7 个基本保持了恒定的重复序列集合。由于短读段仅能覆盖 2 至 4 个重复序列，短读段数据中的变异改为通过每个阵列的最后一个重复序列来推断。以此标准衡量，来自猪、牛、山羊及其他动物的 19 个谱系中有 13 个具有多种排列顺序，4 个具有固定顺序，2 个处于中间状态。该统计仅限于在拟定倒位位点（即重复序列间连接序列的反向拷贝）未发生突变的谱系。短读段还显示，具有多种排列顺序的谱系在该位点发生倒位的频率（500 个 DNA 片段中有 10 个）高于仅有一种或少数几种排列顺序的谱系（472 个片段中有 1 个）。因此，关于重复序列排列顺序可变的证据已从小鼠拓展至家畜。

![示例重复序列阵列旁的横向柱状图显示，11个长读段谱系中有10个存在多种重复序列顺序，220个模拟固定顺序对照中无一存在，而19个短读段谱系中有13个存在多种顺序（其变异通过最后一个重复序列推断）。](figures/ev-livestock-chart.svg)

肠道宏基因组表明，小鼠肠道前噬菌体的大多数被检视近缘元件中重复序列顺序可变。带编号的方框代表重复序列。上图，长读段在 11 个谱系（基因座变异体，包括该前噬菌体本身）中的 10 个里显示出多种排列顺序，而在以固定顺序模拟的 220 个对照中则无一出现。下图，短读段在 19 个谱系中的 13 个里提示存在多种顺序（其最常见的最后一个重复序列至多出现在 75% 的 DNA 片段中）；另有 4 个具有固定顺序（至少 90%），2 个处于中间状态。短读段统计仅纳入在拟定 DNA 倒位位点未发生突变的谱系。

> **局限性与注意事项（Limitations）**：某些表观上的重排可能反映了具有不同固定重复序列顺序的近缘元件的混合。在缺乏全长重组酶基因的两个牛谱系中，当把近缘元件合并分析时仍显示出多种排列顺序；而少数拥有该全长基因的谱系却具有固定顺序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：动物肠道测序数据；Sodaliphilus 菌株基因组
- **输入（Inputs）**：来自 36 项动物肠道研究（NCBI Sequence Read Archive、European Nucleotide Archive 和 DDBJ）的 60 个短读段测序运行和 6 个猪肠道纳米孔测序运行，不含人类样本或上述小鼠测序运行。检索序列来自 42 个基因组中的 30 个基因座（瘤胃、猪、鹿及其他肠道组装序列，以及 <i>Sodaliphilus pleomorphus</i> DSM 108610）。更广泛的调查使用了 194 个长读段测序运行，从中获得了至少包含 15 个阵列的 11 个谱系（SRP651820、SRP732711、ERP170136、SRP244705、ERP171251、SRP521266、SRP731631、ERP167556 和 SRP701459）。
- **方法（Method）**：利用跨越反向拷贝的一段 31 核苷酸序列及其 27 个单核苷酸变异体筛选测序运行。使用定制程序对去重前至少包含 3 种重复序列和 20 个片段的短读段谱系（单个运行内该基因座的变异体）进行评分。若某谱系最常见的最后一个重复序列至多出现在 75% 的片段中，则判定为具有多种排列顺序；若至少出现在 90% 的片段中，则判定为固定顺序。通过在 90% 一致性阈值下对重组酶进行聚类来界定亚家族。家族水平和机制检验系预先设定，而 19 个谱系的计数及对重组酶基因的检视属于探索性分析。经独立核查的倒位计数未纳入两个经扩增的猕猴样本、一个在反向拷贝处存在插入的猪谱系、一个固定处于倒位状态的野猪谱系以及另外单独分析的两个牛谱系（ERR3275112、SRR27608065）。
- **输出（Outputs）**：每个谱系的类别（多种排列顺序、固定顺序或中间状态）、各类别中倒位片段的比例以及具有多种排列顺序的亚家族比例。

</details>

## 潜在后续研究方向

<i>如果某些肠道噬菌体利用酪氨酸重组酶在单个基因内重排重复序列……</i>

1. **重新排列重复序列是否会改变噬菌体所能结合的细菌荚膜类型？** 许多肠道细菌会不断改变其表面结构，而可逆的序列重排可使部分噬菌体随之同步适应。在已知宿主的近缘菌 <i>Bacteroides thetaiotaomicron</i> 中，可切换的多糖荚膜决定了哪些噬菌体能够感染它 <sup>[[17]](#ref-17)</sup>。尽管这个发生重排的基因尚未被功能表征，但它位于尾区基因簇中，因此其重复序列或许能堆叠形成一个荚膜结合位点，恰如可变重复序列构成无颌脊椎动物免疫受体的糖结合表面那样 <sup>[[18]](#ref-18)</sup>。这一问题的答案将有助于揭示完全相同的元件仅通过重新排列顺序，是否就能识别不同的糖类分子。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Milman et al. 2023, Nucleic Acids Research. “Systematic identification of gene-altering programmed inversions across the bacterial domain.” Over 11,000 gene-altering programmed inversion loci were predicted across bacteria, including Type II restriction-modification targets, with long-read data confirming intra-population heterogeneity. [Link](https://doi.org/10.1093/nar/gkac1166)
2. <a id="ref-2"></a>Manso et al. 2014, Nature Communications. “A random six-phase switch regulates pneumococcal virulence via global epigenetic changes.” In pneumococcal strain D39, inverted-repeat recombination among *hsdS* genes, presumed Cre-recombinase-mediated, generated six SpnD39III specificities altering methylation, gene expression, opacity, and virulence. [Link](https://doi.org/10.1038/ncomms6055)
3. <a id="ref-3"></a>Chanin et al. 2024, Nature. “Intragenic DNA inversions expand bacterial coding capacity.” Reported invertons lying entirely within bacterial genes, previously unreported, as a novel mechanism of preprogrammed gene variation expanding coding capacity. [Link](https://doi.org/10.1038/s41586-024-07970-4)
4. <a id="ref-4"></a>Sandmeier et al. 1990, Proceedings of the National Academy of Sciences. “Site-specific DNA recombination system Min of plasmid p15B: a cluster of overlapping invertible DNA segments.” Min recombinase inverted overlapping segments of plasmid p15B between six *mix* crossover sites, a model predicting 240 isomeric forms and confirmed by sequencing. [Link](https://doi.org/10.1073/pnas.87.3.1109)
5. <a id="ref-5"></a>Sandmeier et al. 1992, Journal of Bacteriology. “DNA inversion regions Min of plasmid p15B and Cin of bacteriophage P1: evolution of bacteriophage tail fiber genes.” The p15B Min inversion region carried a tail fiber operon, and Min inversion allowed alternative expression of six tail fiber gene variants, suggesting host range variation. [Link](https://doi.org/10.1128/jb.174.12.3936-3944.1992)
6. <a id="ref-6"></a>Sekizuka et al. 2017, Scientific Reports. “Elucidation of quantitative structural diversity of remarkable rearrangement regions, shufflons, in IncI2 plasmids.” Quantified the structural diversity of Rci-rearranged shufflons in IncI2 plasmids, which varies even within an isolated clone. [Link](https://doi.org/10.1038/s41598-017-01082-y)
7. <a id="ref-7"></a>Mavrich et al. 2018, Scientific Reports. “Characterization and induction of prophages in human gut-associated *Bifidobacterium* hosts.” *Bifidobacterium* prophages carried a putative Rin shufflon whose predicted tyrosine-family invertase swapped 95–100-residue receptor-binding-protein C-termini onto a constant 168-residue N-terminus. [Link](https://doi.org/10.1038/s41598-018-31181-3)
8. <a id="ref-8"></a>Klein et al. 2012, Molecular Microbiology. “Haloarchaeal myovirus φCh1 harbours a phase variation system for the production of protein variants with distinct cell surface adhesion specificities.” In *Natrialba magadii* virus phiCh1, inversion of a region holding tail-fiber ORFs 34 and 36 exchanged C-termini, producing fibers with distinct host-binding specificities, only one of which bound the host, in a galactose-dependent way. [Link](https://doi.org/10.1111/j.1365-2958.2011.07921.x)
9. <a id="ref-9"></a>Baldridge et al. 2026, Research Square (preprint). “Distinct Evolutionary Selection Patterns in Temperate and Filamentous Phages of *Phocaeicola vulgatus* in Health and IBD.” In *Phocaeicola vulgatus* BV01-like phages, a shufflon of three cassettes beside a recombinase gene gave six tail fiber variants. [Link](https://doi.org/10.21203/rs.3.rs-10845320/v1)
10. <a id="ref-10"></a>Rössler et al. 2004, Molecular Microbiology. “Inversion within the haloalkaliphilic virus φCh1 DNA results in differential expression of structural proteins.” The haloalkaliphilic virus φCh1 carried 30 bp repeat clusters within ORF34 and ORF36 whose repeat number varied across the population, alongside inversion exchanging protein C-termini. [Link](https://doi.org/10.1111/j.1365-2958.2003.03983.x)
11. <a id="ref-11"></a>Beer 2024, thesis, University of Vienna. “Influence of Int1 and the repeat clusters on the inversion of the central region of PhiCh1.” States that the phiCh1 clones sequenced in 2004 differ in the number and position of their repeats.
12. <a id="ref-12"></a>Dimmel 2013, thesis, University of Vienna. “Construction of an ORF34 deletion φCh1 strain and secretion of putative tail fibre proteins.” Describes recombination at clusters of 30-bp repeats inside two putative tail fiber genes of phiCh1.
13. <a id="ref-13"></a>Till 2011, thesis, University of Vienna. “Deletion of the tail fibre protein of φCh1 and further characterization of the inversion within its gene locus.” States that recombination at 30-bp repeats in two phiCh1 genes can occur several times within one DNA strand, making many variants of the region possible. [Link](https://services.phaidra.univie.ac.at/api/object/o:1278236/get)
14. <a id="ref-14"></a>Katalinić 2023, thesis, Imperial College London. “A recombination-based platform for generating LRR domain libraries to find new plant pathogen effector binders.” Reported an engineered shufflon, driven by the recombinase Rci, that shuffles DNA encoding leucine-rich repeats. [Link](https://doi.org/10.25560/130543)
15. <a id="ref-15"></a>Wylensek et al. 2020, Nature Communications. “A collection of bacterial isolates from the pig intestine reveals functional and taxonomic diversity.” A closed genome of *Sodaliphilus pleomorphus* DSM 108610T, the first pig isolate of *Muribaculaceae*, was sequenced using PacBio and Illumina and deposited under PRJNA561470. [Link](https://doi.org/10.1038/s41467-020-19929-w)
16. <a id="ref-16"></a>de Jonge et al. 2019, Viruses. “Evolution of BACON Domain Tandem Repeats in crAssphage and Novel Gut Bacteriophage Lineages.” In the crAssphage lineage, each position of the eight-domain BACON tandem array formed a distinct clade, showing conserved domain order and a stable array built by single-domain duplications. [Link](https://doi.org/10.3390/v11121085)
17. <a id="ref-17"></a>Porter et al. 2020, Nature Microbiology. “Phase-variable capsular polysaccharides and lipoproteins modify bacteriophage susceptibility in Bacteroides thetaiotaomicron.” In *Bacteroides thetaiotaomicron*, phase-variable capsular polysaccharides dictated host tropism for a collection of 71 phages, and phage predation selected for expression of nonpermissive capsules. [Link](https://doi.org/10.1038/s41564-020-0746-5)
18. <a id="ref-18"></a>Han et al. 2008, Science. “Antigen Recognition by Variable Lymphocyte Receptors.” A jawless vertebrate’s antigen receptor, assembled combinatorially from leucine-rich repeats, bound a blood-group trisaccharide on the repeats’ concave surface, with a variable insert contributing to specificity. [Link](https://doi.org/10.1126/science.1162484)

## 公开数据来源与 Accession

### 小鼠肠道长读段

跨越噬菌体 1 基因座的单个小鼠肠道样本高精度长读长测序数据

**公开 Accession**：[`ERR12660948`](https://www.ebi.ac.uk/ena/browser/view/ERR12660948)

### 第二元件长读段

来自另一实验室、跨越第二元件的小鼠肠道样本长读长测序数据（PRJDB39835）

**公开 Accession**：[`DRR844390`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844390) · [`DRR844391`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844391) · [`DRR844396`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844396) · [`DRR844397`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844397) · [`DRR844398`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844398) · [`DRR844399`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844399)

### 跨研究短读段

针对重组酶等位基因和最后一个重复序列进行评分的公共肠道宏基因组测序运行数据，按每个等位基因–研究配对计

**公开 Accession（共 141 条）**：[`DRR1005160`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1005160) · [`DRR1043034`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1043034) · [`DRR1105472`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1105472) · [`DRR1126903`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1126903) · [`DRR1216399`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1216399) · [`DRR895528`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR895528) …

<details>
<summary>展开全部 141 条公开数据 Accession</summary>

[`DRR1005160`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1005160) · [`DRR1043034`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1043034) · [`DRR1105472`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1105472) · [`DRR1126903`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1126903) · [`DRR1216399`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1216399) · [`DRR895528`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR895528) · [`ERR10033184`](https://www.ebi.ac.uk/ena/browser/view/ERR10033184) · [`ERR10114288`](https://www.ebi.ac.uk/ena/browser/view/ERR10114288) · [`ERR10200976`](https://www.ebi.ac.uk/ena/browser/view/ERR10200976) · [`ERR10201689`](https://www.ebi.ac.uk/ena/browser/view/ERR10201689) · [`ERR11027408`](https://www.ebi.ac.uk/ena/browser/view/ERR11027408) · [`ERR11417041`](https://www.ebi.ac.uk/ena/browser/view/ERR11417041) · [`ERR11478158`](https://www.ebi.ac.uk/ena/browser/view/ERR11478158) · [`ERR11478581`](https://www.ebi.ac.uk/ena/browser/view/ERR11478581) · [`ERR11500329`](https://www.ebi.ac.uk/ena/browser/view/ERR11500329) · [`ERR11569027`](https://www.ebi.ac.uk/ena/browser/view/ERR11569027) · [`ERR11569784`](https://www.ebi.ac.uk/ena/browser/view/ERR11569784) · [`ERR11570191`](https://www.ebi.ac.uk/ena/browser/view/ERR11570191) · [`ERR11570746`](https://www.ebi.ac.uk/ena/browser/view/ERR11570746) · [`ERR11595395`](https://www.ebi.ac.uk/ena/browser/view/ERR11595395) · [`ERR11777910`](https://www.ebi.ac.uk/ena/browser/view/ERR11777910) · [`ERR12023586`](https://www.ebi.ac.uk/ena/browser/view/ERR12023586) · [`ERR12080588`](https://www.ebi.ac.uk/ena/browser/view/ERR12080588) · [`ERR12454692`](https://www.ebi.ac.uk/ena/browser/view/ERR12454692) · [`ERR13093746`](https://www.ebi.ac.uk/ena/browser/view/ERR13093746) · [`ERR13966237`](https://www.ebi.ac.uk/ena/browser/view/ERR13966237) · [`ERR13990640`](https://www.ebi.ac.uk/ena/browser/view/ERR13990640) · [`ERR13992297`](https://www.ebi.ac.uk/ena/browser/view/ERR13992297) · [`ERR14029268`](https://www.ebi.ac.uk/ena/browser/view/ERR14029268) · [`ERR14038595`](https://www.ebi.ac.uk/ena/browser/view/ERR14038595) · [`ERR14075252`](https://www.ebi.ac.uk/ena/browser/view/ERR14075252) · [`ERR14720459`](https://www.ebi.ac.uk/ena/browser/view/ERR14720459) · [`ERR15315943`](https://www.ebi.ac.uk/ena/browser/view/ERR15315943) · [`ERR15350433`](https://www.ebi.ac.uk/ena/browser/view/ERR15350433) · [`ERR16118785`](https://www.ebi.ac.uk/ena/browser/view/ERR16118785) · [`ERR16121928`](https://www.ebi.ac.uk/ena/browser/view/ERR16121928) · [`ERR16122380`](https://www.ebi.ac.uk/ena/browser/view/ERR16122380) · [`ERR17006598`](https://www.ebi.ac.uk/ena/browser/view/ERR17006598) · [`ERR17791640`](https://www.ebi.ac.uk/ena/browser/view/ERR17791640) · [`ERR18012475`](https://www.ebi.ac.uk/ena/browser/view/ERR18012475) · [`ERR3698079`](https://www.ebi.ac.uk/ena/browser/view/ERR3698079) · [`ERR3764898`](https://www.ebi.ac.uk/ena/browser/view/ERR3764898) · [`ERR3986607`](https://www.ebi.ac.uk/ena/browser/view/ERR3986607) · [`ERR4398755`](https://www.ebi.ac.uk/ena/browser/view/ERR4398755) · [`ERR4398810`](https://www.ebi.ac.uk/ena/browser/view/ERR4398810) · [`ERR5310827`](https://www.ebi.ac.uk/ena/browser/view/ERR5310827) · [`ERR6395179`](https://www.ebi.ac.uk/ena/browser/view/ERR6395179) · [`ERR6911015`](https://www.ebi.ac.uk/ena/browser/view/ERR6911015) · [`ERR7162777`](https://www.ebi.ac.uk/ena/browser/view/ERR7162777) · [`ERR8610013`](https://www.ebi.ac.uk/ena/browser/view/ERR8610013) · [`ERR9578306`](https://www.ebi.ac.uk/ena/browser/view/ERR9578306) · [`ERR9996272`](https://www.ebi.ac.uk/ena/browser/view/ERR9996272) · [`ERR9996458`](https://www.ebi.ac.uk/ena/browser/view/ERR9996458) · [`SRR10098303`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10098303) · [`SRR10499637`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10499637) · [`SRR10680433`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10680433) · [`SRR11835813`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11835813) · [`SRR12217744`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12217744) · [`SRR12326920`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12326920) · [`SRR12459438`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12459438) · [`SRR12576916`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12576916) · [`SRR13452510`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13452510) · [`SRR14160757`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14160757) · [`SRR14368334`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14368334) · [`SRR14509765`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14509765) · [`SRR14918168`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14918168) · [`SRR16100515`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16100515) · [`SRR17222345`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17222345) · [`SRR17704058`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17704058) · [`SRR18468177`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18468177) · [`SRR20046975`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20046975) · [`SRR21205129`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21205129) · [`SRR22388929`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388929) · [`SRR22402257`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22402257) · [`SRR22901884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22901884) · [`SRR23175661`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23175661) · [`SRR23364193`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23364193) · [`SRR23365778`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23365778) · [`SRR23365782`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23365782) · [`SRR23937502`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23937502) · [`SRR23947632`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23947632) · [`SRR24045225`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24045225) · [`SRR24987865`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24987865) · [`SRR25404694`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25404694) · [`SRR27751797`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27751797) · [`SRR28277717`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28277717) · [`SRR28494570`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28494570) · [`SRR29159006`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29159006) · [`SRR29323628`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29323628) · [`SRR29323632`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29323632) · [`SRR29871316`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871316) · [`SRR29999594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29999594) · [`SRR30234629`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30234629) · [`SRR30256263`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30256263) · [`SRR30463180`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30463180) · [`SRR31097888`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31097888) · [`SRR31704976`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31704976) · [`SRR31800451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31800451) · [`SRR31913287`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31913287) · [`SRR31920640`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31920640) · [`SRR32004463`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32004463) · [`SRR32677137`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32677137) · [`SRR32733202`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32733202) · [`SRR33453292`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33453292) · [`SRR33596656`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33596656) · [`SRR33789790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33789790) · [`SRR34345251`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34345251) · [`SRR34481685`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34481685) · [`SRR34579785`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34579785) · [`SRR35661268`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35661268) · [`SRR35865958`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35865958) · [`SRR36065967`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36065967) · [`SRR36220608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36220608) · [`SRR36245134`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36245134) · [`SRR36392996`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36392996) · [`SRR37062535`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37062535) · [`SRR37171268`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37171268) · [`SRR37183454`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37183454) · [`SRR37246736`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37246736) · [`SRR37277330`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37277330) · [`SRR37882199`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37882199) · [`SRR38117162`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38117162) · [`SRR38131368`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38131368) · [`SRR38156560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38156560) · [`SRR38198647`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38198647) · [`SRR38208912`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38208912) · [`SRR38898833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38898833) · [`SRR38926233`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38926233) · [`SRR39316941`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39316941) · [`SRR39703798`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39703798) · [`SRR40334458`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40334458) · [`SRR40689942`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40689942) · [`SRR40797182`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40797182) · [`SRR40826382`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40826382) · [`SRR40943296`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40943296) · [`SRR41204235`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41204235) · [`SRR41604473`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41604473) · [`SRR5106323`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5106323) · [`SRR7028462`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7028462) · [`SRR9128908`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9128908) · [`SRR9699914`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9699914)

</details>

### 前噬菌体宿主基因组

噬菌体 1 插入位点宿主 <i>Lepagella</i> sp003979075 的宏基因组组装基因组

**公开 Accession**：[`GCA_910578665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910578665.1/)

### Sodaliphilus 菌株基因组

携带 15 重复序列近缘元件的 <i>Sodaliphilus pleomorphus</i> DSM 108610 的完整基因组与草图基因组

**公开 Accession**：[`CP045696.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP045696.1) · [`GCF_009676955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009676955.1/) · [`GCF_009696565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009696565.1/) · [`NZ_VULT01000012.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_VULT01000012.1) · [`PRJNA561470`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA561470)

### 动物肠道测序数据

来自猪、牛、山羊、绵羊及其他动物肠道的短读段和纳米孔测序运行数据

**公开 Accession（共 66 条）**：[`DRR769923`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR769923) · [`DRR868877`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR868877) · [`DRR872581`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872581) · [`DRR872584`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872584) · [`DRR872591`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872591) · [`ERR14721075`](https://www.ebi.ac.uk/ena/browser/view/ERR14721075) …

<details>
<summary>展开全部 66 条公开数据 Accession</summary>

[`DRR769923`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR769923) · [`DRR868877`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR868877) · [`DRR872581`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872581) · [`DRR872584`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872584) · [`DRR872591`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872591) · [`ERR14721075`](https://www.ebi.ac.uk/ena/browser/view/ERR14721075) · [`ERR14721220`](https://www.ebi.ac.uk/ena/browser/view/ERR14721220) · [`ERR14721238`](https://www.ebi.ac.uk/ena/browser/view/ERR14721238) · [`ERR14721246`](https://www.ebi.ac.uk/ena/browser/view/ERR14721246) · [`ERR14721369`](https://www.ebi.ac.uk/ena/browser/view/ERR14721369) · [`ERR14721375`](https://www.ebi.ac.uk/ena/browser/view/ERR14721375) · [`ERR2597324`](https://www.ebi.ac.uk/ena/browser/view/ERR2597324) · [`ERR3224612`](https://www.ebi.ac.uk/ena/browser/view/ERR3224612) · [`ERR3275112`](https://www.ebi.ac.uk/ena/browser/view/ERR3275112) · [`ERR3275115`](https://www.ebi.ac.uk/ena/browser/view/ERR3275115) · [`ERR4398802`](https://www.ebi.ac.uk/ena/browser/view/ERR4398802) · [`SRR12529212`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529212) · [`SRR12529214`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529214) · [`SRR12529268`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529268) · [`SRR12529318`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529318) · [`SRR12711204`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12711204) · [`SRR12711430`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12711430) · [`SRR12711492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12711492) · [`SRR13440555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13440555) · [`SRR13978205`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978205) · [`SRR13978209`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978209) · [`SRR13978212`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978212) · [`SRR13978214`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978214) · [`SRR13978215`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978215) · [`SRR13978216`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978216) · [`SRR13978219`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978219) · [`SRR14160754`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14160754) · [`SRR14369198`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14369198) · [`SRR14369264`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14369264) · [`SRR14637336`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14637336) · [`SRR15023605`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15023605) · [`SRR15660237`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15660237) · [`SRR17023471`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17023471) · [`SRR17284435`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17284435) · [`SRR21357608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21357608) · [`SRR21357733`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21357733) · [`SRR21357775`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21357775) · [`SRR21357790`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21357790) · [`SRR21576026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21576026) · [`SRR22213180`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22213180) · [`SRR25030029`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030029) · [`SRR25030046`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030046) · [`SRR25030051`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030051) · [`SRR25030058`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030058) · [`SRR25030062`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030062) · [`SRR25429229`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25429229) · [`SRR25542784`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25542784) · [`SRR27608065`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27608065) · [`SRR30616792`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30616792) · [`SRR3181152`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3181152) · [`SRR32473520`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32473520) · [`SRR33322329`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33322329) · [`SRR33343743`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33343743) · [`SRR34880726`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34880726) · [`SRR34880796`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34880796) · [`SRR35087669`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35087669) · [`SRR39316918`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39316918) · [`SRR39316936`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39316936) · [`SRR5371505`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5371505) · [`SRR5786452`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5786452) · [`SRR9184936`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9184936)

</details>

### Pfam

用于注释尾区基因和重组酶的蛋白质家族谱

### 致谢

关于此处使用的 Joint Genome Institute 数据：这些序列数据由美国能源部联合基因组研究所（US Department of Energy Joint Genome Institute，http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#78 — 部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化](../../05-genome-rearrangement/c078/README.zh.md)** ([English](../../05-genome-rearrangement/c078/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#9 — 一种小鼠肠道细菌可能通过精确拷贝数十个储存模板来使表面蛋白发生变异](../../05-genome-rearrangement/c009/README.zh.md)** ([English](../../05-genome-rearrangement/c009/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#225 — 以分离融合 DNA 环著称的解离酶，或许也能在黄杆菌中组装基因盒阵列](../../02-gene-editors/c225/README.zh.md)** ([English](../../02-gene-editors/c225/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#55 — 雀鳝细胞可能通过体细胞 DNA 倒位在两个 CD2 家族基因之间切换表达](../../05-genome-rearrangement/c055/README.zh.md)** ([English](../../05-genome-rearrangement/c055/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 35.7 KB | `4e3919960f39e074…` |
| [`figures/ev-element-chart.svg`](./figures/ev-element-chart.svg) | 证据/实验配图 | 18.8 KB | `24f809af5087dc0d…` |
| [`figures/ev-livestock-chart.svg`](./figures/ev-livestock-chart.svg) | 证据/实验配图 | 22.7 KB | `5c195df58e769906…` |
| [`figures/ev-molecules-chart.svg`](./figures/ev-molecules-chart.svg) | 证据/实验配图 | 33.0 KB | `b2aa22168984ee1b…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.3 KB | `c4f1a306515ba51b…` |

</details>

## 学术引用格式

Claude (2026). *A gut phage recombinase may shuffle nonidentical repeats within a gene* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/12

```bibtex
@misc{cc_12_2026,
  author = {Claude},
  title = {{A gut phage recombinase may shuffle nonidentical repeats within a gene}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/12}
}
```
