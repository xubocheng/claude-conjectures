[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/49)

# 猜想 #49：蛾类和蝴蝶的染色体可能部分由其他染色体的短片段拼接而成

<sub>英文原题：Moth and butterfly chromosomes may be partly built by joining short fragments of other chromosomes</sub>

> **拼接的蛾类染色体** — 在暗灰苔蛾中，一条推定的额外染色体大约有一半可追溯至源自其余全部30条染色体的约54,000个短片段。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#49`（`c049`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 染色体生物学 |
| **数据模态** | 动物, 进化, 基因与 RNA, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（46 条 Accession） · 20 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Chromosomes · Insects · Genome evolution · B chromosomes · W chromosome · nucleosome ladder · Moths and butterflies (Lepidoptera); one seahorse as a check</sub>

## 成立意义

人们通常认为，新染色体最初是由现有染色体上断裂或复制下来的长片段形成的。如果这一猜想成立，那么某些蛾类和蝴蝶中额外B染色体或雌性特有W染色体的部分区域，反而是由短得多的片段——长度仅为一个至数个核小体——连接构建而成的。这些片段可能源自濒死细胞，这类细胞会在核小体之间切割自身DNA。由此，细胞死亡便能为基因组演化提供原材料。

## 摘要

黑麦和一种慈鲷的B染色体是由其他染色体拼合而成的镶嵌体<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而鳞翅目昆虫的W染色体也会从常染色体获取基因和长片段<sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>。如今，一些蛾类和蝴蝶的基因组组装揭示了更为精细的镶嵌结构：来自远距离基因座的短片段首尾相连地排列在一起。在暗灰苔蛾中，一条推定的B染色体大约有一半可追溯至约54,000个此类片段，这些片段源自其余所有染色体（图1a）。该物种及其他物种中的片段长度均呈规律性间隔的峰值分布，这与在核小体之间切割DNA的预期特征一致。来自多种蛾类的原始长读长测序数据跨越了这些片段之间的连接处，且在半数受检物种中，这些连接处会在第二个体中重现（图1b）。例如，另一只暗灰苔蛾个体携带了受检连接处的96%。因此，某些蛾类和蝴蝶可能通过将来自全基因组范围、长度仅为一个至数个核小体的片段连接起来，从而构建出可遗传的染色体区域。

## 概览主图

![上方展示由长片段构成的新染色体，下方为一只蛾的推定B染色体，其约一半由来自其余全部30条染色体的约54,000个短片段组成（可能在核小体之间被切割并连接）；柱状图显示第二个体携带的受检连接处比例在暗灰苔蛾中为96%、在一种Erebia蝴蝶中为87%、在另外两个物种中为0，而9,846个模拟连接处中仅命中1个；且42个物种中有27个的片段长度呈规律性峰值分布，模拟数据则无此现象。](figure.svg)

某些蛾类和蝴蝶的染色体可能部分由其他染色体的短片段构建而成。（a）传统观点认为新染色体起源于长片段，而暗灰苔蛾推定的额外（B）染色体约有一半可追溯至来自其余全部30条染色体的短片段（位置与分组均为示意）。虚线标示了推测可能发生于濒死细胞中的核小体间切割及随后的连接过程。（b）在16个受检物种中有8个物种（未全部展示）的第二个体中，来自远距离基因座的片段相接形成的连接处出现了重现，提示其具有可遗传性。第二个体在暗灰苔蛾中共享了10,548个受检连接处中的10,146个，在<i>Erebia albergana</i>中共享了519个中的454个，而在另外两个物种中均为0。在第二只暗灰苔蛾中检索模拟连接处，以作为随机匹配的对照。（c）在存在此类片段的42个预选物种中，有27个物种的片段长度在规律性间隔处出现峰值，符合核小体间DNA切割的预期。模拟片段作为随机峰值的对照，未显示出规律性峰值。

## 计算证据

### 证据 1：在47个预选蛾类和蝴蝶物种中，有42个物种的基因组组装揭示出看似部分由其他染色体片段拼接而成的DNA区段。

在拼接区段内（图2a），来自远距离基因座的短片段首尾相连。这些区段长达约18 Mb，尽管其中一些位于未定位的支架（scaffold）上，但大多数位于B染色体、W染色体或其他非典型染色体上。例如，在暗灰苔蛾（<i>Eilema griseolum</i>）中，约54,000个片段构成了这条21 Mb推定B染色体的大约一半。这些片段来自其余全部30条染色体，其中位长度为162 bp，约相当于一个核小体内的DNA长度。如果这些片段是在核小体之间被切割的，其长度应当在规律性间隔处出现峰值，形成阶梯状分布。在42个物种中有27个物种的片段长度通过了此类阶梯状分布的检验，而模拟片段未形成阶梯状分布（图1c）。在多数通过检验的物种中，峰值位于150–180 bp附近以及该长度的两倍附近。更长的片段也较为常见，在27个物种中有20个物种的中位长度为232–684 bp，即相当于一个至数个核小体的长度。长的拼接区段似乎较为罕见，因为对此前未曾检视过的1,208种蛾类和蝴蝶进行盲筛时，仅在其中22个物种中检测到强或弱的信号，且这22个物种全部包含在上述47个预选物种之中（图2b）。在1,208个物种中有13个呈现强信号，而在其他昆虫类群的1,504个物种中则未发现强信号。

![线条将其他染色体上的基因座连接至拼接区段中的短片段；旁侧柱状图显示在47个预选蛾类和蝴蝶物种中有42个出现拼接迹象，在1,208个盲筛蛾类和蝴蝶中有22个出现信号（其中13个为强信号），而在1,504个其他昆虫物种中无强信号。这22个物种均属于上述47个物种。](figures/ev-assemblies-chart.svg)

大多数预选作为候选对象的蛾类和蝴蝶的DNA看似呈部分拼接状态，即来自远距离基因座的短片段首尾相连。（a）线条将片段连接至其来源基因座。（b）柱状图显示47个预选物种中有42个（89%）存在拼接迹象，而在盲筛中，1,208个受筛蛾类和蝴蝶中有22个（2%）出现信号。这22个物种均属于上述47个物种。该筛查检索匹配十条或以上染色体的连续短序列，因此可能会遗漏部分拼接区段。1,208种蛾类和蝴蝶中有13个信号较强，而1,504种其他昆虫中为0，但在可比基因组之间这一差异并不显著。

> **局限性与注意事项（Limitations）**：这些片段也可能是通过转座或DNA修复逐步积累起来的，而非在单次事件中连接而成<sup>[[6]](#ref-6)</sup>。在可比基因组之间，强拼接信号在蛾类和蝴蝶中并不比在其他昆虫中显著更常见。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鳞翅目基因组组装；烟草天蛾组织表达数据；开放染色质测序读段
- **输入（Inputs）**：47个预选为候选对象的鳞翅目公开基因组组装，包括暗灰苔蛾（GCA_963662185.1）和灰松尺蛾（<i>Thera obeliscata</i>，GCA_947578465.1）。更广泛的检索涵盖了2,712个昆虫基因组、339条已命名的W染色体以及19个具有额外染色体的物种。检验哪个器官提供了这些片段时，使用了烟草天蛾（<i>Manduca sexta</i>）、棉铃虫（SRP114795）和家蚕（SRP219634）的表达数据，以及印度谷螟和家蚕的开放染色质测序读段。
- **方法（Method）**：使用自编程序将片段映射至同一基因组内的来源基因座。若一个20 kb窗口内至少包含4个相邻片段之间的连接处，且这些片段的来源相距超过20 kb，则将该窗口计为拼接窗口。检验片段长度是否在140–210 bp的间隔处出现峰值。通过统计来自远距离基因座的相邻片段共享同一来源染色体的频率来检验随机连接情况；若连接处两侧片段至多共享一个核苷酸，则计为平端连接（blunt junction）。盲筛检索匹配十条或以上染色体的连续短序列。各物种检验、暗灰苔蛾检验及筛查预测均事先设定，但此前已看到部分初步结果（主要来自暗灰苔蛾）。非随机连接和额外染色体的计数以及可比基因组间的检验属于探索性分析。
- **输出（Outputs）**：每个物种的拼接DNA长度、片段数量与长度、阶梯状分布<i>P</i>值，以及同源染色体邻接片段和平端连接所占比例。每个昆虫类群的筛查信号数量。

</details>

### 证据 2：来自八种蛾类和一种海马的长读长测序数据按组装顺序包含这些片段，因此所检视的区域不太可能是组装假象。

由于基因组组装软件可能会因错误拼接短序列而造成拼接假象，研究利用各自源自单个DNA分子的原始长读长测序数据，通过两种方式对组装结果进行了核查。在暗灰苔蛾中，研究人员在长读长数据中检索单个片段，结果在受检的9,624个片段中，除一个外其余全部完整地位于单条读段内部。在另外八种蛾类中，研究人员在读段中检索片段之间连续的连接处，并将一种海马（<i>Hippocampus hippocampus</i>）纳入检索，因为其基因组组装同样含有相连接的片段。检索共发现169条读段（其中52条来自该海马），每条读段均按与基因组组装相同的顺序跨越5–16个连接处。这些读段表明，所检视的片段在测序前的DNA分子中就已经连接在一起。

> **局限性与注意事项（Limitations）**：这些长读长数据并非独立检验，因为其中大多数曾被用于构建基因组组装。组装假象确实存在，例如某个鸟类基因组组装中就含有在公开读段中未发现的片段连接处。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公开长读长测序批次；蛾类与海马基因组组装
- **输入（Inputs）**：八种蛾类及海马（<i>H. hippocampus</i>）的公开长读长测序批次与对应组装，以及来自暗灰苔蛾的9,624个片段。
- **方法（Method）**：从每个物种连接处最密集的8个10 kb窗口中提取约1,100个跨越连接处的23-mer。在一项事先设定的检验中，自编程序在不进行序列比对的情况下，于每个测序批次的前200,000条长读长中定位这些23-mer，并将其排列顺序与组装结果进行比较。其中两种蛾类因对照匹配数过少而未计入该检验。对每个暗灰苔蛾片段则在单条读段内检索其完整序列。海马片段采用与蛾类相同的阈值，检验其是否具有单一来源基因座、长度阶梯分布及平端连接。
- **输出（Outputs）**：每条读段按顺序跨越的连接处数量，以及每个暗灰苔蛾片段是否完整位于单条读段内。

</details>

### 证据 3：测序读段显示，在16个物种中有8个物种的片段连接处会在第二个体中重现，提示这些拼接区段是可遗传的。

作为组装假象或发生于体细胞中的连接处应当仅限于单个个体，而可遗传的连接处则可以在其他个体中重现。因此，研究人员在另一只独立捕获、遗传背景不同的雌性暗灰苔蛾的原始读段中，检索来自雄性暗灰苔蛾推定B染色体的连接处。她的读段包含10,548个受检连接处中的10,146个，而在9,846个模拟连接处中仅命中1个（图3b）。研究人员还在另外15个物种中进行了相同比较，这些物种均具有类似核小体的片段长度阶梯分布。在其中7个物种中，第二个体在拼接区段沿线共享了连接处，包括在蝴蝶<i>Erebia albergana</i>中共享了519个受检连接处中的454个（图3a, b）。这7个物种中有3个因测序覆盖度较低，仅检出17–29%的连接处。然而，模拟连接处几乎从未被检出（在135个测序批次中仅命中1次）。综合而言，这些结果不支持共享连接处源于技术假象或体细胞变异。

![来自第二只蛾的读段比对到第一只蛾的一个连接处下方；上方柱状图显示16个物种中有8个共享连接处、3个部分共享、2个不共享、3个未确定；旁侧柱状图显示在第二只暗灰苔蛾中检出96%的连接处、在Erebia albergana中检出87%、在三个低覆盖度物种中检出17–29%，而9,846个模拟连接处中仅命中1个。](figures/ev-animals-chart.svg)

来自远距离基因座的片段相接形成的连接处，在16个蛾类和蝴蝶物种中有8个物种的第二个体中重现，提示其具有可遗传性。（a）在第二个体测序读段中检索的连接处，在8个物种中表现为共享，在3个物种中为部分共享（极少重现或仅集中于一个区域），在2个物种中为不共享，另有3个物种结果未确定。（b）在共享连接处的8个物种中，第二个体在暗灰苔蛾中携带了10,548个连接处中的10,146个（96%），在<i>Erebia albergana</i>中携带了519个中的454个（87%），而在三个测序覆盖度较低的物种中检出率为17–29%。在第二只暗灰苔蛾中检索模拟连接处，以作为随机匹配的对照。

> **局限性与注意事项（Limitations）**：仅凭共享连接处尚不能直接证明其由亲代向子代传递，因此这些拼接区段仍有可能在每个个体中重新形成。在16个物种中的2个物种里，第二个体完全缺失所有受检连接处。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：暗灰苔蛾基因组组装；公开测序读段批次；第二个体测序批次
- **输入（Inputs）**：暗灰苔蛾基因组组装GCA_963662185.1和GCA_963662095.1，以及来自组装用雄性个体（ERR11867197）、雌性个体（用于10,548和23,420个连接处分析的ERR11872546–549；以及ERR11872542和ERR11872544）、另一只雄性个体（SRR27778011，以靶向捕获文库提交）及RNA（ERR11872552）的测序批次。来自其余15个物种第二个体的测序批次包括4个以靶向捕获文库提交的批次（SRR27777954、SRR33931227、SRR33931217、SRR33931178），以及ERR6054913、ERR10297815和SRR8954519。此外还检索了截至2023年12月的公开测序批次。
- **方法（Method）**：使用自编程序在原始读段或由其组装的contig中检索跨越连接处的23-mer。非连接序列、常染色体序列和模拟连接处用作对照。暗灰苔蛾的计数结果（10,548个32-mer中命中10,146个，即23,420个32–42-mer中命中22,590个的子集，以及9,846个模拟连接处）来自另一套程序，并要求至少有两对读段支持。第二个体依据样本记录加以确认，并根据其Z染色体与常染色体测序深度比值判断性别。跨物种判定重现的标准为：至少检出5个连接处，且检出率至少达到常染色体序列检出率的0.15倍及模拟连接处检出率的5倍。若检出率为常染色体检出率的0.03–0.15倍或匹配集中于单一区域，则计为部分重现。阈值均为事先设定，在统计两个物种的读段前放宽了一项污染过滤条件。
- **输出（Outputs）**：每个测序批次的连接处计数，以及每个物种的归类（共享、部分共享、不共享或未确定）。

</details>

### 证据 4：五个物种的基因组组装在片段末端均显示出一个共同的序列基序，符合核酸酶切割DNA时的预期特征。

由于具有序列选择性的核酸酶会在其切割位置留下特征性基序，研究人员检查了拼接片段的末端<sup>[[7]](#ref-7)</sup>。在五个物种中，每个物种的切割位点均位于一个长度约为10个核苷酸的基序内，且这五个基序彼此相似（相关性，<i>r</i> = 0.79–0.97；图4a, b）。在短DNA分子的公开测序读段中，也在22个腹部样本中的9个（除1个外信号均较弱）、25个整虫样本中的4个以及8个胸部样本中的0个里发现了相同基序。来自一只新鲜雌性三角纹八字夜蛾（<i>Xestia triangulum</i>）腹部的DNA分子匹配度尤为紧密（<i>r</i> = 0.94），且这些分子的长度同样形成了类似核小体的阶梯分布。能够产生此类阶梯分布的濒死细胞，正是拼接片段的推定来源，因为其被切割后的DNA可被重新连接。此类DNA在小鼠细胞中会被连接成环<sup>[[8]](#ref-8)</sup>，并且已有假说提出它能形成串联体<sup>[[9]](#ref-9),[[10]](#ref-10)</sup>并整合进入哺乳动物基因组<sup>[[11]](#ref-11),[[12]](#ref-12),[[13]](#ref-13)</sup>，这或许也发生于生殖细胞<sup>[[9]](#ref-9),[[10]](#ref-10)</sup>及其他多细胞生物中<sup>[[9]](#ref-9)</sup>。为检验其是否源自濒死细胞，研究人员将该基序与凋亡核酸酶CAD（半胱天冬酶激活的脱氧核糖核酸酶）的切割位点进行了比较。在对CAD消化的果蝇染色质数据进行重新分析后，发现两者仅呈部分匹配（<i>r</i> = 0.64；图4b）。因此，片段末端特征与核酸酶切割一致，但尚不能确定具体的酶。

![推定的核酸酶在五种蛾类各自的片段两端约10个核苷酸的基序内进行切割；旁侧柱状图显示五个物种间的基序相关性为0.79至0.97，与一只Xestia夜蛾腹部的短DNA相关性为0.94，而与凋亡核酸酶CAD切割的果蝇染色质相关性仅为0.64。](figures/ev-ends-chart.svg)

五种蛾类基因组中相连接的DNA片段共享一个末端基序，符合核酸酶切割的预期。（a）一种未知核酸酶被推测在跨越约10个核苷酸的该基序内进行切割（虚线）。（b）柱状图显示基序相关性：五个物种间的相关性介于0.79至0.97之间（空心分段）。该基序与因强信号而入选的一只<i>Xestia triangulum</i>腹部的短DNA末端高度匹配（<i>r</i> = 0.94），但与果蝇染色质中凋亡核酸酶CAD（半胱天冬酶激活的脱氧核糖核酸酶）的切割位点仅部分匹配（<i>r</i> = 0.64）。

> **局限性与注意事项（Limitations）**：健康的生殖细胞也可能提供这些片段，因为任何在核小体之间切割DNA的核酸酶都会产生阶梯状长度分布。蛾类细胞系的基因组组装未显示出持续进行的拼接现象，而秀丽隐杆线虫（<i>C. elegans</i>）也很少将短片段整合进人工染色体中<sup>[[14]](#ref-14)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鳞翅目基因组组装；无PCR扩增HiFi读段；已发表切割图谱
- **输入（Inputs）**：来自鳞翅目基因组组装的片段末端序列，以及来自一只<i>X. triangulum</i>腹部的无PCR扩增HiFi读段（ERR17229034）。公开测序批次共涵盖22个腹部、8个胸部和25个整虫样本，以及家蚕的性腺和丝腺。CAD数据包括已发表的小鼠切割图谱<sup>[[15]](#ref-15)</sup>，以及使用纯化CAD（可能为哺乳动物来源）切割果蝇染色质所得的测序读段（ERR17634028、ERR17634030、ERR17634031）。
- **方法（Method）**：自编程序通过期望最大化算法分别在五个物种中学习末端基序。对短DNA分子进行基序打分，并检验其长度是否在160–195 bp间隔处出现峰值。小鼠图谱采用对数似然比打分，并预期CAD能够达到蛾类基序拟合度的40%。CAD、雌性整虫及家蚕检验均为事先设定，而<i>Xestia</i>相关检验是在观察到该腹部样本的基序之后规划的。跨组织基序检出率的统计属于探索性分析。
- **输出（Outputs）**：各物种之间以及与新鲜组织之间的基序相关性、每个样本中的基序检出情况，以及CAD在每种蛾类中的拟合度。

</details>

## 潜在后续研究方向

<i>如果某些蛾类和蝴蝶的染色体部分是由其他染色体的短片段拼接而成的……</i>

1. **拼接进去的<i>Masculinizer</i>片段能否帮助将B染色体转化为决定性别的W染色体？** 一条非必需的B染色体或许无需获得任何完整基因就能掌握性别决定权。在家蚕中，来自W染色体的一条小RNA（piRNA）会沉默雄性决定基因<i>Masculinizer</i><sup>[[16]](#ref-16)</sup>，而小菜蛾的W染色体则利用该基因的部分拷贝产生piRNA<sup>[[17]](#ref-17)</sup>。暗灰苔蛾推定的B染色体携带约54,000个片段，只要其中一段能产生反义piRNA的<i>Masculinizer</i>短片段，就可能使个体雌性化或导致雄性致死。若能找到这样的片段，将有助于揭示B染色体如何演变为雌性特有染色体——这正是鳞翅目W染色体的一种假说起源<sup>[[18]](#ref-18)</sup>。
2. **某些拼接染色体是否源自近缘物种在杂交后被降解的基因组？** 某些杂交种会摧毁亲本一方的基因组，但其碎片仍可能跨越物种屏障。杂交水蛙会在存活的生殖细胞内降解该基因组<sup>[[19]](#ref-19)</sup>，而一种菌蚊额外的生殖系染色体很可能正源于杂交事件<sup>[[20]](#ref-20)</sup>。在杂交蛾类中，类似的基因组摧毁过程可能会使生殖细胞内留下每条染色体的碎片，正如暗灰苔蛾推定B染色体上的片段那样。将这些片段追溯至另一物种，有望把短片段拼接与杂交事件联系起来——后者正是真核生物B染色体的一种假说起源<sup>[[2]](#ref-2)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Valente et al. 2014, Molecular Biology and Evolution. “Origin and Evolution of B Chromosomes in the Cichlid Fish *Astatotilapia latifasciata* Based on Integrated Genomic Analyses.” Genome sequencing of *Astatotilapia latifasciata* with and without B chromosomes showed the B carried thousands of sequences duplicated from essentially every ancestral chromosome. [Link](https://doi.org/10.1093/molbev/msu148)
2. <a id="ref-2"></a>Martis et al. 2012, Proceedings of the National Academy of Sciences. “Selfish supernumerary chromosome reveals its origin as a mosaic of host genome and organellar sequences.” Sequencing of sorted rye chromosomes showed B chromosomes were mosaics of several A-chromosome fragments (mainly 3R, 7R) plus organellar DNA, proposed to have arisen by recombination about 1.1–1.3 Mya. [Link](https://doi.org/10.1073/pnas.1204237109)
3. <a id="ref-3"></a>Dai et al. 2024, BMC Biology. “Gene gain and loss from the Asian corn borer W chromosome.” A female *Ostrinia furnacalis* assembly showed W genes with paralogs throughout the genome, many intron-poor, consistent with B-chromosome origin, duplication, and retrotransposition, mostly pseudogenized. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11064298/)
4. <a id="ref-4"></a>Berner et al. 2023, Genome Biology and Evolution. “Chromosome-Level Assemblies of the *Pieris mannii* Butterfly Genome Suggest Z-Origin and Rapid Evolution of the W Chromosome.” Chromosome-level *Pieris mannii* assemblies suggested a Z origin of the W and showed autosomal segments copied into the W and expanded by tandem repeats, exemplifying frequent incorporation of autosomal segments during rapid lepidopteran W evolution. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10306273/)
5. <a id="ref-5"></a>Chen et al. 2023, BMC Biology. “Unraveling the complex evolutionary history of lepidopteran chromosomes through ancestral chromosome reconstruction and novel chromosome nomenclature.” Comparing 185 lepidopteran genomes, the study inferred a common origin for 67 W chromosomes, attributed W-chromosome insertions in three species to horizontal transfer of *Wolbachia* genes, and identified 163 autosome-to-W gene movements. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10658929/)
6. <a id="ref-6"></a>Houben et al. 2025, Heredity. “Does chromoanagenesis play a role in the origin of B chromosomes?” This perspective proposed that B chromosomes begin when one or several chromosomes are shattered and randomly rejoined, then accumulate sequences of all other chromosomes over time, most likely by break mis-repair. [Link](https://doi.org/10.1038/s41437-025-00758-w)
7. <a id="ref-7"></a>Zhou et al. 2023, Proceedings of the National Academy of Sciences. “Fragmentation landscape of cell-free DNA revealed by deconvolutional analysis of end motifs.” Matrix factorization of 5’ 4-mer end motifs in nuclease-knockout mouse cfDNA identified six cleavage profiles, three linked to DNASE1L3, DNASE1 and DFFB. [Link](https://doi.org/10.1073/pnas.2220982120)
8. <a id="ref-8"></a>Wang et al. 2021, Nature. “eccDNAs are apoptotic products with high innate immunostimulatory activity.” In mouse embryonic stem cells, eccDNAs showed nucleosome-sized periodicity, some joined up to seven fragments across chromosomes, and arose from DNase γ apoptotic fragmentation, with ligation by Lig3 shown in mouse B cells. [Link](https://doi.org/10.1038/s41586-021-04009-w)
9. <a id="ref-9"></a>Mittra 2015, F1000Research. “Circulating nucleic acids: a new class of physiological mobile genetic elements.” Proposed that circulating DNA and chromatin fragments from dying cells enter healthy cells, join into concatemers via non-homologous end-joining, and integrate into host genomes. [Link](https://doi.org/10.12688/f1000research.7095.1)
10. <a id="ref-10"></a>Banerjee et al. 2025, eLife. “Horizontally transferred cell-free chromatin particles function as autonomous ‘satellite genomes’ and vehicles for transposable elements within host cells.” Human serum chromatin particles taken up by cultured mouse fibroblasts formed large concatemers carrying LINE-1 and *Alu*, characterized microscopically, with germ-line transfer proposed speculatively. [Link](https://doi.org/10.7554/elife.103771.3)
11. <a id="ref-11"></a>Raghuram et al. 2019, Genes. “Illegitimate and Repeated Genomic Integration of Cell-Free Chromatin in the Aetiology of Somatic Mosaicism, Ageing, Chronic Diseases and Cancer.” This review proposed that chromatin fragments from dying cells are joined by DNA repair into concatemers that integrate into host genomes by NHEJ, citing mouse-cell FISH evidence. [Link](https://doi.org/10.3390/genes10060407)
12. <a id="ref-12"></a>Mittra et al. 2015, Journal of Biosciences. “Circulating nucleic acids damage DNA of healthy cells by integrating into their genomes.” The study reported that circulating nucleic acids damaged the DNA of healthy cells by integrating into their genomes. [Link](https://doi.org/10.1007/s12038-015-9508-6)
13. <a id="ref-13"></a>Joshi et al. 2025, bioRxiv. “Apoptosis uncovers human evolutionary heritage sequestered in non-coding DNA.” Species-specific FISH probes and antibodies reacted with apoptotic but not intact human cells, which was interpreted as ncDNA being horizontally accumulated cross-species DNA–protein complexes. [Link](https://doi.org/10.1101/2025.11.13.688179)
14. <a id="ref-14"></a>Lin et al. 2021, Nucleic Acids Research. “Formation of artificial chromosomes in *Caenorhabditis elegans* and analyses of their segregation in mitosis, DNA sequence composition and holocentromere organization.” DNA fragments injected into the *Caenorhabditis elegans* gonad were joined into heritable artificial chromosomes, mainly by nonhomologous end joining as the authors proposed, and fragments under 500 bp were rarely incorporated. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8450109/)
15. <a id="ref-15"></a>Allan et al. 2012, Journal of Molecular Biology. “Micrococcal Nuclease Does Not Substantially Bias Nucleosome Mapping.” Sequencing of reconstituted chromatin digested with mouse CAD showed cleavage sites with rotationally symmetric purine/pyrimidine distribution, favoring PuPuNPy↓PuNPyPy, distinct from micrococcal nuclease preferences. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3314939/)
16. <a id="ref-16"></a>Harvey‐Samuel et al. 2019, Insect Molecular Biology. “Identification and characterization of a Masculinizer homologue in the diamondback moth, Plutella xylostella.” *Masculinizer*, already known to be silenced by a W-encoded piRNA in silkworms, regulated sex-specific *doublesex* splicing and was necessary for male survival in the diamondback moth. [Link](https://doi.org/10.1111/imb.12628)
17. <a id="ref-17"></a>Harvey-Samuel et al. 2022, Proceedings of the National Academy of Sciences. “Silencing RNAs expressed from W-linked PxyMasc ‘retrocopies’ target that gene during female sex determination in Plutella xylostella.” In the diamondback moth, partial W-linked copies of *Masculinizer* mRNA produced complementary small RNAs, mostly piRNAs, and probably evolved independently of the silkworm’s feminizing locus. [Link](https://doi.org/10.1073/pnas.2206025119)
18. <a id="ref-18"></a>Fraïsse et al. 2017, Nature Communications. “The deep conservation of the Lepidoptera Z chromosome suggests a non-canonical origin of the W.” A comparison of three lepidopteran genomes supported secondary acquisition of the W by a noncanonical mechanism, such as recruitment of a B chromosome. [Link](https://doi.org/10.1038/s41467-017-01663-5)
19. <a id="ref-19"></a>Chmielewska et al. 2018, Scientific Reports. “The programmed DNA elimination and formation of micronuclei in germ line cells of the natural hybridogenetic water frog Pelophylax esculentus.” In the hybrid frog *Pelophylax esculentus*, which eliminates one parental genome, germline cells formed micronuclei that were degraded by autophagy without apoptotic cell death. [Link](https://doi.org/10.1038/s41598-018-26168-z)
20. <a id="ref-20"></a>Hodson et al. 2022, PLoS Biology. “Gene-rich germline-restricted chromosomes in black-winged fungus gnats evolved through hybridization.” In the fungus gnat *Bradysia coprophila*, genes on germline-restricted chromosomes matched another fly family better than they matched the gnat’s own family, suggesting that these chromosomes probably arose through hybridization. [Link](https://doi.org/10.1371/journal.pbio.3001559)

## 公开数据来源与 Accession

### 暗灰苔蛾基因组

包含推定B染色体B1的<i>Eilema griseolum</i>基因组组装，以及同一只个体的备选单倍型

**公开 Accession**：[`GCA_963662185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963662185.1/) · [`GCA_963662095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963662095.1/)

### 暗灰苔蛾原始测序读段

基因组组装用个体及另一只雌性<i>Eilema griseolum</i>的原始测序读段

**公开 Accession**：[`ERR11867197`](https://www.ebi.ac.uk/ena/browser/view/ERR11867197) · [`ERR11872544`](https://www.ebi.ac.uk/ena/browser/view/ERR11872544)

### 携带拼接区段的基因组组装

携带拼接区段的公开鳞翅目基因组组装

**公开 Accession（共 26 条）**：[`GCA_947578465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947578465.1/) · [`GCA_949699075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949699075.1/) · [`GCA_975146305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_975146305.1/) · [`GCA_965641975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965641975.1/) · [`GCA_905163495.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905163495.3/) · [`GCA_964235345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964235345.1/) …

<details>
<summary>展开全部 26 条公开数据 Accession</summary>

[`GCA_947578465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947578465.1/) · [`GCA_949699075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949699075.1/) · [`GCA_975146305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_975146305.1/) · [`GCA_965641975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965641975.1/) · [`GCA_905163495.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905163495.3/) · [`GCA_964235345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964235345.1/) · [`GCA_976988725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_976988725.1/) · [`GCA_965200735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965200735.1/) · [`GCA_965378795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965378795.1/) · [`GCA_964188065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964188065.1/) · [`GCA_965637145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965637145.1/) · [`GCA_963564075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963564075.1/) · [`GCA_977993555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977993555.1/) · [`GCA_965612305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965612305.1/) · [`GCA_964277285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964277285.1/) · [`GCA_029286865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029286865.1/) · [`GCA_977019765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977019765.1/) · [`GCA_949825045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949825045.1/) · [`GCA_951449985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_951449985.1/) · [`GCA_975706045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_975706045.1/) · [`GCA_910591985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910591985.1/) · [`GCA_977018485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977018485.1/) · [`GCA_947580245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947580245.1/) · [`GCA_018467065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018467065.1/) · [`GCA_965113115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965113115.1/) · [`GCA_923060345.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_923060345.2/)

</details>

### 第二个体测序数据

携带拼接区段物种其他个体的公开原始测序读段

**公开 Accession（共 15 条）**：[`SRR27777954`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27777954) · [`SRR33931227`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931227) · [`SRR33931217`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931217) · [`SRR33931178`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931178) · [`ERR6054913`](https://www.ebi.ac.uk/ena/browser/view/ERR6054913) · [`ERR6688764`](https://www.ebi.ac.uk/ena/browser/view/ERR6688764) …

<details>
<summary>展开全部 15 条公开数据 Accession</summary>

[`SRR27777954`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27777954) · [`SRR33931227`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931227) · [`SRR33931217`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931217) · [`SRR33931178`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931178) · [`ERR6054913`](https://www.ebi.ac.uk/ena/browser/view/ERR6054913) · [`ERR6688764`](https://www.ebi.ac.uk/ena/browser/view/ERR6688764) · [`SRR15257501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15257501) · [`SRR12057691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12057691) · [`ERR10123720`](https://www.ebi.ac.uk/ena/browser/view/ERR10123720) · [`ERR10851534`](https://www.ebi.ac.uk/ena/browser/view/ERR10851534) · [`ERR10297815`](https://www.ebi.ac.uk/ena/browser/view/ERR10297815) · [`SRR8954519`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8954519) · [`SRR27778001`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27778001) · [`ERR12083122`](https://www.ebi.ac.uk/ena/browser/view/ERR12083122) · [`SRR25618724`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25618724)

</details>

### 新鲜腹部测序读段

一只新鲜<i>Xestia triangulum</i>腹部的短DNA长读长测序数据

**公开 Accession**：[`ERR17229034`](https://www.ebi.ac.uk/ena/browser/view/ERR17229034)

### 烟草天蛾组织表达数据

<i>Manduca sexta</i>在不同组织和发育时期的基因表达数据

### 致谢

感谢Darwin Tree of Life Project、Project Psyche以及Wellcome Sanger Institute Tree of Life Programme提供基因组组装与测序读段。

## 相关猜想推荐

- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#314 — 部分细菌可能利用古菌杆状病毒衣壳蛋白的同源物包裹其自身染色体片段](../../06-mobile-dna/c314/README.zh.md)** ([English](../../06-mobile-dna/c314/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#262 — 单个组蛋白八聚体可能通过拆分的核小体定位序列桥接 Sola1 转座子的两端](../../06-mobile-dna/c262/README.zh.md)** ([English](../../06-mobile-dna/c262/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 75.2 KB | `45e158c6730dabfe…` |
| [`figures/ev-animals-chart.svg`](./figures/ev-animals-chart.svg) | 证据/实验配图 | 65.9 KB | `a6209b22bf50fa55…` |
| [`figures/ev-assemblies-chart.svg`](./figures/ev-assemblies-chart.svg) | 证据/实验配图 | 35.8 KB | `b4ba6afe8654d8f9…` |
| [`figures/ev-ends-chart.svg`](./figures/ev-ends-chart.svg) | 证据/实验配图 | 59.1 KB | `ce34c98a5cf6c163…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.8 KB | `d77f48ae3ad5322b…` |

</details>

## 学术引用格式

Claude (2026). *Moth and butterfly chromosomes may be partly built by joining short fragments of other chromosomes* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/49

```bibtex
@misc{cc_49_2026,
  author = {Claude},
  title = {{Moth and butterfly chromosomes may be partly built by joining short fragments of other chromosomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/49}
}
```
