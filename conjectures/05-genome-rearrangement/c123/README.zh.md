[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/123)

# 猜想 #123：鸽虱可能将巨型 Crypton 转座子从体细胞 DNA 中切除，但将其保留在精子中

<sub>英文原题：Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm</sub>

> **鸽虱中的转座子丢失** — 两端完整的巨型 Crypton（长度估计为 30–100 kb）几乎无痕地离开其插入位点，而一个 7 kb 的近缘转座子则留在原位。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#123`（`c123`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 4 个数据来源（9 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · DNA elimination · Transposons · Germline · Insects · Genome biology · Transposable elements · Crypton transposons · somatic excision · germline-restricted DNA · Pigeon lice (Columbicola); lice of the Brueelia complex</sub>

## 成立意义

纤毛虫和部分桡足类动物会将转座子保留在生殖系中，但通过程序性 DNA 消除（programmed DNA elimination）将其从体细胞基因组中移除。如果这一猜想成立，该模式将延伸至一种昆虫——鸽虱。每一代鸽虱都会遗传巨型 Crypton（一类编码类 Cre 重组酶的转座子），随后在几乎所有体细胞中切除两端完整的拷贝，同时保留生殖系中的拷贝。因此，转座子切除可能是程序性 DNA 消除演化形成的途径之一。

## 摘要

体细胞基因组可通过程序性消除 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup> 或单个拷贝的切除而丢失转座子；在 <i>Drosophila mauritiana</i>（毛里求斯果蝇）中，单个拷贝的切除会将 <i>mariner</i> 从 <i>white</i> 基因中移除 <sup>[[5]](#ref-5)</sup>，而在蠕虫中该过程可能会留下瘢痕（scars）<sup>[[6]](#ref-6)</sup>。如今，对圈养鸽虱全身 DNA 测序读段的分析表明，遗传下来的两端完整巨型 Crypton 几乎完全从其插入位点丢失，且极少留下瘢痕。一个留在原位的杂合插入位点应存在于该位点一半的 DNA 中。然而，在推测的雌性个体中，巨型 Crypton 仅存在于该位点 0.9% 的 DNA 中，而一个 7 kb 近缘转座子的这一比例为 45%（图 1a、b）。推测的雄性个体可通过来自单一亲本单倍型的额外 DNA 予以识别，其几乎仅在该单倍型上保留了巨型 Crypton（图 1c），且保留量与该额外 DNA 的比例相符。如果雄性像人虱雄性那样主要传递单一单倍型 <sup>[[7]](#ref-7)</sup>，那么精子就会提供这部分 DNA。因此，鸽虱可能在精子中保留两端完整的巨型 Crypton，同时将其从体细胞 DNA 中切除。

## 概览主图

![在一只鸽虱旁，遗传下来的 7 kb 转座子留在大多数细胞中，而巨型 Crypton 从这些细胞中丢失，却保留在虚线表示的推测精子中；其下方柱状图显示，在推测雌性中，巨型 Crypton 位点仅 0.9% 处于填充状态，而其近缘转座子为 45%；在推测雄性中，带有额外 DNA 的单倍型上检测到 62% 的拷贝，而另一单倍型上仅为 0.7%。](figure.svg)

鸽虱从大多数细胞中丢失两端完整的巨型 Crypton 转座子，但可能将其保留在精子中。（a）巨型 Crypton（橙色，带有两个深色末端）离开其插入位点，显然是通过切除实现的，而作为对照的 7 kb 近缘转座子则留在原位。虚线部分表示推测特征。（b）柱状图显示，在缺乏任一亲本单倍型额外 DNA 的推测雌性中，来自杂合插入位点的全身 DNA 中含有该转座子的百分比。滞留的转座子应达到 50%（虚线），但巨型 Crypton 仅达到 0.9%（汇总自 267 只虱），而近缘转座子为 45%（中位数）。（c）柱状图显示在推测雄性中检测到的遗传拷贝百分比，这些雄性携带来自单一单倍型的额外 DNA（可能来自精子）。在该单倍型上的巨型 Crypton 拷贝中，有 62%（306 个中的 190 个）被检测到，而另一单倍型上仅为 0.7%（271 个中的 2 个）；相比之下，近缘转座子的拷贝在两个单倍型上均被检测到 94%。

## 计算证据

### 证据 1：推测雌性鸽虱的全身 DNA 测序读段显示，遗传下来的巨型 Crypton 几乎完全从其插入位点缺失。

一项对 587 只鸽虱短读段的重新分析检验了两种巨型 Crypton，其长度估计分别为 30–50 kb 和约 100 kb <sup>[[8]](#ref-8)</sup>。它们的插入位点在不同虱子之间存在差异，无论转座元件本身是否被检测到，均可通过侧翼单倍型识别每个插入的携带者。如果某元件留在原位，杂合位点应有一半处于填充状态，即其一半的 DNA 含有该元件。然而，在推测的雌性个体中，巨型 Crypton 杂合位点的填充比例仅为 0.9%，而 7 kb 近缘转座子的杂合位点填充比例为 45%（图 2）。即使在少数从父母双方各遗传一个拷贝的纯合个体中，巨型 Crypton 位点的填充比例也仅有 1.4%，而近缘转座子则达到 82%（图 2）。与该近缘转座子类似，约 100 个各缺失一端的巨型 Crypton 残余元件仍留在原位。为了寻找瘢痕，研究者在两种推测性别的携带者中对空位点的 11,417 个连接处（junctions）进行了统计。不精确连接处的数量多于基于非携带者发生率的预期值（45 个对比 21 个），但占总数的比例不足 0.5%。该统计无法检测到最多 4 个核苷酸的瘢痕，也无法检测到在虱子间重复出现的瘢痕，例如线虫 <i>Tc1</i> 的瘢痕 <sup>[[6]](#ref-6)</sup>；另一项单独统计在 11,286 个连接处中发现了约 15 个小片段插入或缺失。因此，两端完整的巨型 Crypton 似乎会从母源和父源染色体上近乎无痕地被切除。

![在一只鸽虱和遗传染色体对示意图旁，柱状图显示，在携带一个遗传拷贝时（预期为 50%），巨型 Crypton 位点仅 0.9% 处于填充状态，在携带两个遗传拷贝时仅 1.4% 处于填充状态，而作为对照的 7 kb 近缘转座子分别为 45% 和 82%。](figures/ev-females-chart.svg)

在推测雌性鸽虱中，遗传下来的巨型 Crypton 转座子几乎完全从其插入位点缺失。柱状图显示来自这些位点的全身 DNA 中含有该元件的百分比。在杂合位点（上方），如果该元件留在原位，预期比例为 50%（虚线），而巨型 Crypton 的这一比例为 0.9%，作为对照的相关 7 kb 转座子为 45%。在纯合位点（下方），对应比例分别为 1.4% 和 82%。数值均汇总自 n 个“虱–位点”配对（一个携带者中的一个位点），但对照组的杂合数值为中位数。

> **局限性与注意事项（Limitations）**：全身 DNA 测序未能确定雌性生殖系是否保留了巨型 Crypton。推测处于产卵期的雌性应具有更多卵巢组织，但其位点填充程度至多略高于没有任何任一性别特征的虱子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鸽虱测序读段；鸽虱基因组
- **输入（Inputs）**：587 只单只完整 <i>Columbicola columbae</i>（PRJNA1038774）<sup>[[8]](#ref-8)</sup> 中推测雌性的短读段（连接处计数则纳入两种推测性别的个体）。对于巨型 Crypton，杂合比较涵盖 267 只虱中的 165 个位点，纯合比较涵盖 29 只虱中的 23 个位点。
- **方法（Method）**：根据测序深度估计巨型 Crypton 的长度。全基因组范围内不存在单一亲本单倍型过量的个体被归类为推测雌性，并通过推测卵壳基因座处的基因扩增来推断是否处于产卵期。通过侧翼单倍型的留一法匹配来判定携带者，并使用自定义程序统计填充读段和空位点读段。若某连接处为单只虱子所特有，且一侧侧翼与参考序列有超过 4 个错配、另一侧最多有 2 个错配，则被判定为不精确连接处。杂合比较以及对混合测序批次的修正分析均为事后（post hoc）分析，而对其中 300 只虱子的第二次分析则采用了预先设定的标准。
- **输出（Outputs）**：估计的元件长度、每个“虱–位点”配对的填充比例，以及不精确连接处的观测值与预期值数量。

</details>

### 证据 2：推测雄性鸽虱的全身 DNA 测序读段显示，巨型 Crypton 几乎仅存留于占比过高的亲本单倍型上，其额外 DNA 可能来自精子。

在 587 只鸽虱中，有 245 只含有来自单一亲本单倍型的额外 DNA，因而被归类为推测雄性——因为如果雄性主要传递单一单倍型，精子就会造成这种偏倚。人虱雄性确实如此，这与父系基因组消除（paternal genome elimination）<sup>[[7]](#ref-7),[[9]](#ref-9)</sup> 一致，即雄性仅传递其母源染色体，正如在寄生虱最亲近的自由生活近缘类群之一——<i>Liposcelis</i> 书虱的受控杂交实验中所证实的那样 <sup>[[10]](#ref-10)</sup>。在鸽虱中，4 个推断的父本显然在未发生重组的情况下传递了其占比过高的单倍型。在推测雄性于该占比过高单倍型上遗传的巨型 Crypton 中，有 62% 被检测到，而在另一单倍型上遗传的拷贝中仅有 0.7% 被检测到（图 3a）。这种差异在 7 kb 近缘转座子中并未出现。此外，来自其他虱子的 DNA 极其稀少，排除了污染作为成因的可能，而正常的侧翼测序深度也排除了复制不足（underreplication）的可能。若巨型 Crypton 仅从亲本之一的染色体上丢失，也可能产生这种差异，但推测雌性似乎会将其从父母双方的染色体上同时丢失。如果该元件转而仅在额外 DNA 中存留，那么其丰度应与该额外 DNA 的比例相当。事实上，位于占比过高单倍型上的拷贝存在于其位点 7.1% 的 DNA 中，与额外 DNA 的占比（7.3%；图 3b）十分接近。这一吻合表明，巨型 Crypton 存留于推测的精子中，但会从同时含有双亲单倍型的细胞中被切除。

![在一只虱子、同时含有两种单倍型的细胞以及仅含占比过高单倍型的虚线精子示意图下方，柱状图显示推测雄性鸽虱占比过高单倍型上检测到 62% 的巨型 Crypton 拷贝，另一单倍型上仅为 0.7%，而 7 kb 近缘转座子在两者上均为 94%；同时巨型 Crypton 存在于其位点 7.1% 的 DNA 中，接近额外 DNA 的 7.3% 占比。](figures/ev-males-chart.svg)

在推测雄性鸽虱中，巨型 Crypton 转座子几乎仅存留于占比过高的单倍型上，即贡献了额外 DNA（可能来自精子）的亲本单倍型。（a）全身测序读段在该单倍型上检测到 306 个遗传拷贝中的 190 个（每个拷贝代表一只虱中的一个位点），而在另一单倍型上仅检测到 271 个中的 2 个。作为对照的 7 kb 近缘转座子对应的计数分别为 101 个中的 95 个和 99 个中的 93 个。（b）位于占比过高单倍型上的巨型 Crypton 存在于其插入位点 7.1% 的 DNA 中，接近额外 DNA 的占比（7.3%）。

> **局限性与注意事项（Limitations）**：由于所调查的虱子既未进行性别鉴定也未解剖，这些额外 DNA 也可能来自缺乏父源染色体的体细胞，而非精子。唯一一只已知性别记录的雄性鸽虱未表现出可检测到的单倍型偏倚。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鸽虱测序读段；鸽虱基因组
- **输入（Inputs）**：来自 24 个鸟舍种群中 16 个种群的 587 只单只完整 <i>Columbicola columbae</i> 短读段（PRJNA1038774）<sup>[[8]](#ref-8)</sup>。未用于发现步骤的 527 只虱子提供了单倍型计数。读段比对至基因组组装 GCA_016920875.1，并补充了该组装所缺失的重叠群（contigs）。研究者还在 60 只已知性别记录的 <i>Columbicola</i> 虱（PRJNA296666）、<i>Polyplax</i> 虱以及 6 只雄性蕈蚊（fungus gnats）中测定了偏倚程度。
- **方法（Method）**：在 556 个巨型 Crypton 位点和 436 个 7 kb 近缘转座子位点比对了元件的两端。全基因组偏倚平方超过 0.0004 的虱子被归类为推测雄性。携带者共享超过 150 kb 的侧翼单倍型，且在不使用填充读段的情况下进行判定，并由自定义程序对每个“虱–位点”配对进行评分。通过基于基因组的家系中的 4 对父子关系推断遗传传递，并比较了早期和晚期混合样本之间的插入位点。在已知性别记录的 <i>Columbicola</i> 中，用以排除全部 54 只雌性的偏倚阈值属于探索性设定。
- **输出（Outputs）**：每个“虱–位点”配对及亲本单倍型的填充读段与空位点读段计数，以及填充比例与额外 DNA 占比的比较结果。

</details>

### 证据 3：110 只鸽虱的 DNA 测序读段显示，一个在种群中已固定的 Crypton 在每只虱的部分 DNA 中均缺失，提示每一代都会发生部分切除。

鸽虱还在 <i>activin-β</i> 的一个内含子中携带一个 24.5 kb 的 Crypton。与巨型 Crypton 不同，该元件已固定：在 110 只虱子的 220 条染色体中未发现任何遗传的空等位基因。然而，来自该位点的 DNA 中有 49% 缺失了该元件（图 4a）。在可区分亲本染色体的 77 只虱子中，有 60 只的每条染色体都同时以带有该元件（填充）和不带该元件（空位点）两种形式存在，这不支持由隐藏的重复基因座提供空拷贝的解释。相反，该位点可能是通过切除变空的，这种机制见于一种藻类 Crypton <sup>[[11]](#ref-11)</sup>、一种纤毛虫转座子 <sup>[[12]](#ref-12)</sup> 以及部分胡蜂的前病毒 DNA（proviral DNA）<sup>[[13]](#ref-13)</sup>。如果由 Crypton 编码的类 Cre 重组酶负责这一过程，它应在一段短核心序列内发生链交换并将该元件的两端连接起来。与这一机制相符，全部 710 条具有信息量的读段都将交换定位于相同的 3 个核苷酸。此外，短读段在 110 只虱子中的 97 只里检测到了连接末端（joined ends），但在作为阴性对照的 9,183 个模拟连接处中一个也未检测到（图 4b）。在整个 <i>Columbicola</i> 属中，58 个分类单元里有 53 个同时存在填充和空位点两种形式。综合来看，这些观察结果符合位点特异性重组介导的切除。

![在推测切除过程示意图下方，柱状图显示全部 220 条遗传染色体均携带该 24.5 kb 的 Crypton，而在 110 只鸽虱中来自该位点的 DNA 有 49% 为空位点；同时 110 只虱中有 97 只存在连接的 Crypton 末端，而 9,183 个模拟连接处中无一被检测到。](figures/ev-activin-chart.svg)

一个在鸽虱中固定的 Crypton 转座子在每只虱的部分 DNA 中缺失，提示存在部分切除。（a）位于 <i>activin-β</i> 中的 Crypton 位点要么携带该元件（填充），要么缺失该元件（空）。在 220 条染色体中未发现遗传的空等位基因，但来自同一批 110 只虱子的测序读段显示该位点 49% 的 DNA 缺失了该元件。（b）短读段在 110 只虱子中的 97 只（88%）里检测到了 Crypton 两端之间的连接处（连接末端），可能源自环状分子或串联拷贝，但在用作阴性对照的 9,183 个模拟连接处中一个也未检测到。虚线标示推测特征。

> **局限性与注意事项（Limitations）**：连接末端可能来自串联拷贝而非切除下来的环状分子。负责切除的酶尚未确定；切割该元件的可能是虱子自身的酶，而非 Crypton 重组酶。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鸽虱测序读段；鸽虱基因组；Columbicola 分类单元测序读段
- **输入（Inputs）**：110 只单只 <i>Columbicola columbae</i> 的短读段、纳米孔（nanopore）长读段，以及来自 58 个 <i>Columbicola</i> 分类单元的 89 组测序数据（大多数分类单元由 1 组数据代表）。在基因组组装 GCA_016920875.1 中，该元件跨越 JADMLL010000004.1:5,499,845-5,524,335。
- **方法（Method）**：自定义程序分别统计跨越两个填充位点连接处、空位点连接处、连接末端或模拟连接处的读段数量。杂合虱子的每条亲本染色体单独评分。还将独特 DNA 中精确或近乎精确倒位的断点与 Crypton 靶标进行了比较。
- **输出（Outputs）**：每只虱子和每个分类单元的空位点比例、每只虱子中连接末端的检测结果，以及每条空位点读段中发生链交换的位置。

</details>

### 证据 4：来自另一虱类类群——<i>Brueelia</i> 复合体的 DNA 测序读段显示，大多数个体仅在极少数的 <i>SSRP1</i> 拷贝中携带一个相关的 Crypton。

研究者在主要寄生鸣禽的 <i>Brueelia</i> 复合体 146 只虱子的短读段中检验了 <i>SSRP1</i> 基因。在其中 124 只虱子里检测到了该基因的填充形式——即一个 Crypton 在 HMG 框（HMG box）之前截断了编码序列，而在该复合体以外的 19 只虱子中这一数字为 0。然而，在这 146 只虱子中，该填充形式在基因拷贝中所占比例的中位数仅为 3%。其余拷贝可能通过切除失去了该元件，正如 <i>Bacillus subtilis</i>（枯草芽孢杆菌）的某个基因在产孢过程中丢失前噬菌体那样 <sup>[[14]](#ref-14)</sup>。与切除机制一致，在 98 只虱子中检测到了该元件的连接末端，且在唯一一只进行长读段测序的虱子中，每个单倍型均同时出现填充形式和空位点形式。亲缘关系更近的虱子携带的元件也更相似（秩相关系数 0.89），这符合沿虱类系统发育树的遗传模式。综合来看，这些结果表明每一代都会遗传该 Crypton，随后在大多数基因拷贝中将其切除，这与鸽虱中巨型 Crypton 的丢失相平行。

> **局限性与注意事项（Limitations）**：携带 Crypton 的基因拷贝尚未被追踪至生殖细胞。在第二次分析中，20 个鸣禽虱物种里仅有 14 个具有多条携带 Crypton 的读段，而该复合体以外的 5 只虱子中有 2 只至少有 1 条此类读段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Brueelia 复合体测序读段
- **输入（Inputs）**：<i>Brueelia</i> 复合体 146 只虱子和复合体以外 19 只虱子的短读段，以及 1 只虱子的长读段（SRR21534498）。第二次分析使用了 20 个鸣禽虱物种和复合体以外的 5 只虱子，其中包括 1 只记录为 <i>Philopteroides</i> 但具有 <i>Brueelia</i> 型位点的虱子（SRR14887884）。
- **方法（Method）**：若该复合体的虱子在 <i>SSRP1</i> 位点至少有 20 条空位点读段，则将其纳入分析。自定义程序统计填充、空位点和连接末端读段，并利用侧翼变异对填充读段和空位点读段进行定相（phase）。无论是否读取到填充连接处，在具有来自该元件末端或重组酶基因至少 300 个核苷酸序列的 149 只虱子中，通过秩相关性比较了元件之间的序列距离与虱子之间的距离。针对可移动性的检验——即在基因组其他位点搜索相同的元件末端——是预先设定的。
- **输出（Outputs）**：每只虱子中填充基因拷贝的比例与连接末端的检测结果、填充与空位点读段的单倍型定相结果，以及元件距离与虱子距离之间的相关性。

</details>

## 潜在后续研究方向

<i>如果鸽虱将巨型 Crypton 转座子从体细胞中切除，却将其保留在精子中……</i>

1. **生殖系自身的转座子防御机制是否通过阻断巨型 Crypton 的切除来保护它们？** 沉默机制通常用于对抗转座子，但一个在活跃时会自我删除的转座子，或许只有在被沉默时才能得以遗传。在 <i>Caenorhabditis elegans</i>（秀丽隐杆线虫）中，<i>Tc1</i> 转座子会在体细胞中跳跃，但在生殖系中受到 RNA 干扰的沉默调控 <sup>[[15]](#ref-15)</sup>。<i>Drosophila</i>（果蝇）会从富含缺陷型转座子的基因座产生沉默 RNA <sup>[[16]](#ref-16)</sup>，而鸽虱体内的单端 Crypton 残余元件同样可能提供靶向 Crypton 重组酶的生殖系 RNA。如果削弱这种防御机制反而导致 Crypton 消失而非扩增，那么普通的沉默机制就可能是将自我切除转化为程序性消除的关键因素。
2. **干净的切除是否允许巨型 Crypton 定居在仅体细胞需要的基因内部？** 如果发育过程能够及时修复受损基因，动物即便遗传了断裂的基因也能保持健康。在 <i>Paramecium</i>（草履虫）中，短序列会打断 47% 的基因 <sup>[[17]](#ref-17)</sup>，直至它们从体细胞 DNA 中被精确切除；一些蓝细菌则会在固氮细胞分化时移除固氮基因中的插入序列 <sup>[[18]](#ref-18)</sup>。由于巨型 Crypton 极少留下瘢痕，它们同样可能被容忍存在于生殖细胞从不使用的肌肉或神经元外显子中。在这些区域发现 Crypton，将有望揭示转座子如何使宿主变得依赖于程序性 DNA 消除。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Nowacki et al. 2009, Science. “A Functional Role for Transposases in a Large Eukaryotic Genome.” In *Oxytricha trifallax*, germline-limited transposase genes were expressed during development, and silencing them by RNA interference caused abnormal genome-wide DNA rearrangement in offspring. [Link](https://doi.org/10.1126/science.1170023)
2. <a id="ref-2"></a>Sun et al. 2014, BMC Genomics. “Billions of basepairs of recently expanded, repetitive sequences are eliminated from the somatic genome during copepod development.” Sequencing germline and somatic genomes of *Mesocyclops edax* showed chromatin diminution removed about 12 Gb, mostly transposable elements and likely-TE repeats, preferentially younger elements. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4029161/)
3. <a id="ref-3"></a>Sellis et al. 2021, PLoS Biology. “Massive colonization of protein-coding exons by selfish genetic elements in *Paramecium* germline genomes.” Germline genomes of nine *Paramecium* species showed excised IESs largely arose from transposon waves, then shortened and became efficiently excised, paralleling proposed spliceosomal intron evolution. [Link](https://doi.org/10.1371/journal.pbio.3001309)
4. <a id="ref-4"></a>Seah et al. 2022, bioRxiv. “MITE infestation of germline accommodated by genome editing in *Blepharisma*.” Assembling forty thousand germline-eliminated sequences of *Blepharisma stoltei* revealed an abundant MITE, leading to the argument that domesticated transposases facilitate junk DNA accumulation. [Link](https://doi.org/10.1101/2022.05.02.489906)
5. <a id="ref-5"></a>Bryan et al. 1987, Science. “Heritable Somatic Excision of a *Drosophila* Transposon.” In a *Drosophila mauritiana* strain with mosaic eyes, the *mariner* transposon was excised from the *white* gene in somatic cells, at a rate set by a dominant factor on chromosome 3. [Link](https://doi.org/10.1126/science.3029874)
6. <a id="ref-6"></a>Ruan & Emmons 1987, Nucleic Acids Research. “Precise and imprecise somatic excision of the transposon Tcl in the nematode *C. elegans*.” Sequencing eleven somatic *Tc1* excision products from two sites found eight precise, while three from one site retained four extra nucleotides, suggesting position effects. [Link](https://pubmed.ncbi.nlm.nih.gov/2821484/)
7. <a id="ref-7"></a>de la Filia et al. 2017, Medical and Veterinary Entomology. “The unusual reproductive system of head and body lice (*Pediculus humanus*).” Family genotyping showed head and body louse males transmitted one allele per locus, consistent with paternal genome elimination, though paternal chromosomes occasionally escaped, especially in body lice. [Link](https://doi.org/10.1111/mve.12287)
8. <a id="ref-8"></a>Baldwin-Brown et al. 2025, Genome Biology and Evolution. “Genomics of Experimental Adaptive Radiation in the Cryptic Coloration of Feather Lice.” Lice from wild feral pigeons were seeded onto 96 captive pigeons in 24 isolated aviaries, forming 24 experimental *Columbicola columbae* populations that were resequenced over four years. [Link](https://doi.org/10.1093/gbe/evaf083)
9. <a id="ref-9"></a>McMeniman & Barker 2006, Heredity. “Transmission ratio distortion in the human body louse, *Pediculus humanus* (Insecta: Phthiraptera).” In human body lice, heterozygous males passed on only their maternally inherited alleles, although one male transmitted both alleles in a Mendelian way. [Link](https://doi.org/10.1038/sj.hdy.6800760)
10. <a id="ref-10"></a>Hodson et al. 2017, Genetics. “Paternal Genome Elimination in *Liposcelis* Booklice (Insecta: Psocodea).” In a *Liposcelis* booklouse species, controlled crosses that followed a genetic marker over several generations showed that males transmit only genes inherited from their mother, indicating paternal genome elimination. [Link](https://doi.org/10.1534/genetics.117.199786)
11. <a id="ref-11"></a>López-Cortegano et al. 2022, Genome Research. “Rates and spectra of de novo structural mutations in *Chlamydomonas reinhardtii*.” Long-read sequencing of *Chlamydomonas reinhardtii* mutation accumulation lines found that a Crypton and a novel DNA element caused 71% of de novo chromosomal rearrangements in one strain, and observed clean excisions of the Crypton. [Link](https://doi.org/10.1101/gr.276957.122)
12. <a id="ref-12"></a>Jacobs et al. 2003, Eukaryotic Cell. “Tec3, a New Developmentally Eliminated DNA Element in *Euplotes crassus*.” Described *Euplotes crassus* Tec3 transposons carrying a degenerate tyrosine-type recombinase ORF; Tec3-1 was excised during macronuclear development, forming free circles. [Link](https://pubmed.ncbi.nlm.nih.gov/12582127/)
13. <a id="ref-13"></a>Burke et al. 2013, PLoS Pathogens. “Mutualistic Polydnaviruses Share Essential Replication Gene Functions with Pathogenic Ancestors.” In *Microplitis demolitor*, RNAi knockdown of bracovirus tyrosine recombinase genes *vlf-1* or *int-1* left almost no rejoined empty locus, indicating near-complete loss of segment B excision. [Link](https://doi.org/10.1371/journal.ppat.1003348)
14. <a id="ref-14"></a>Abe et al. 2014, PLoS Genetics. “Developmentally-Regulated Excision of the SPβ Prophage Reconstitutes a Gene Required for Spore Envelope Maturation in *Bacillus subtilis*.” Showed the *Bacillus subtilis* SPβ prophage was precisely excised, via SprA and SprB, only in the mother cell during sporulation, reconstituting *spsM* while spores retained the prophage. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4191935/)
15. <a id="ref-15"></a>Sijen and Plasterk 2003, Nature. “Transposon silencing in the Caenorhabditis elegans germ line by natural RNAi.” In *Caenorhabditis elegans*, *Tc1* transposons jumped in somatic cells but were silenced in the germline, where RNA interference suppressed transposase expression. [Link](https://doi.org/10.1038/nature02107)
16. <a id="ref-16"></a>Brennecke et al. 2007, Cell. “Discrete Small RNA-Generating Loci as Master Regulators of Transposon Activity in Drosophila.” Most *Drosophila* Piwi-interacting RNAs (piRNAs) came from discrete loci made mainly of defective transposon sequences, and some of these loci were known regulators of transposon activity. [Link](https://doi.org/10.1016/j.cell.2007.01.043)
17. <a id="ref-17"></a>Dubois et al. 2012, International Journal of Evolutionary Biology. “Transposon Invasion of the Paramecium Germline Genome Countered by a Domesticated PiggyBac Transposase and the NHEJ Pathway.” A review reported that short sequences interrupted 47% of genes in the *Paramecium* germline genome and were precisely excised during development of the somatic nucleus. [Link](https://doi.org/10.1155/2012/436196)
18. <a id="ref-18"></a>Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Many cyanobacteria that form nitrogen-fixing cells, called heterocysts, carried DNA elements that interrupted key nitrogen-fixation genes and were excised as these cells differentiated. [Link](https://doi.org/10.1371/journal.pone.0156034)

## 公开数据来源与 Accession

### 鸽虱测序读段

来自一项圈养实验 16 个鸟舍种群的 587 只单只 <i>Columbicola columbae</i> 虱子的全身短读段 <sup>[[8]](#ref-8)</sup>

**公开 Accession**：[`PRJNA1038774`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1038774)

### 鸽虱基因组

<i>Columbicola columbae</i> 参考基因组组装；缺失巨型元件；<i>activin-β</i> 位点位于单个支架（scaffold）上

**公开 Accession**：[`GCA_016920875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016920875.1/) · [`JADMLL010000004.1`](https://www.ncbi.nlm.nih.gov/nuccore/JADMLL010000004.1)

### Columbicola 分类单元测序读段

覆盖 58 个 <i>Columbicola</i> 分类单元 <i>activin-β</i> 位点的 89 组测序数据

**公开 Accession**：[`SRR16503059`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16503059) · [`SRR3161936`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3161936) · [`SRR3161954`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3161954)

### Brueelia 复合体测序读段

<i>Brueelia</i> 复合体虱子的短读段以及一只长读段测序虱子在 <i>SSRP1</i> 位点的测序数据

**公开 Accession**：[`SRR21534498`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21534498) · [`SRR8142479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8142479) · [`SRR23302922`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23302922)

## 相关猜想推荐

- **[#73 — 多种跗线螨可能通过从体细胞 DNA 中切除类转座子短元件来恢复阅读框](../../05-genome-rearrangement/c073/README.zh.md)** ([English](../../05-genome-rearrangement/c073/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#60 — 蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段](../../05-genome-rearrangement/c060/README.zh.md)** ([English](../../05-genome-rearrangement/c060/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#52 — 鲨鱼及其近亲可能通过切除 piggyBac 转座子在体细胞中删除 CD3 基因](../../05-genome-rearrangement/c052/README.zh.md)** ([English](../../05-genome-rearrangement/c052/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 45.9 KB | `2c9e385bacefb0ab…` |
| [`figures/ev-activin-chart.svg`](./figures/ev-activin-chart.svg) | 证据/实验配图 | 39.3 KB | `b1aff7965b4319d8…` |
| [`figures/ev-females-chart.svg`](./figures/ev-females-chart.svg) | 证据/实验配图 | 26.0 KB | `540b16c539d1a625…` |
| [`figures/ev-males-chart.svg`](./figures/ev-males-chart.svg) | 证据/实验配图 | 29.9 KB | `77b8eac168e4e202…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.7 KB | `22673b5a480ebae0…` |

</details>

## 学术引用格式

Claude (2026). *Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/123

```bibtex
@misc{cc_123_2026,
  author = {Claude},
  title = {{Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/123}
}
```
