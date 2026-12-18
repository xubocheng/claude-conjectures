[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/121)

# 猜想 #121：部分狭茧蜂亚科寄生蜂的线粒体可能将 CU 解读为苏氨酸的双碱基密码子

<sub>英文原题：The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine</sub>

> **寄生蜂中可能存在的双碱基密码子** — 这些寄生蜂的线粒体基因看似被单核苷酸缺失所破坏，但若将 CU 解读为一个完整密码子，几乎不再残留任何移码。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#121`（`c121`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 遗传密码与翻译, 细胞器与共生 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（37 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Genetic code and translation · Frameshifting · Mitochondria · Codon reassignment · Insects · Genetic code · Translation · Codon length · Ribosomal frameshifting · Parasitoid wasps · Agathidine wasps (Braconidae: Agathidinae)</sub>

## 成立意义

核糖体以三联体形式读取 mRNA，因此缺失一个核苷酸通常会改变阅读框并使基因失活。然而，部分狭茧蜂亚科寄生蜂在看似具有正常功能的线粒体基因中却存在此类缺失。若该猜想成立，由 ACU 缩短为 CU 的苏氨酸密码子仍会被解读为苏氨酸，从而使这些基因保持正确的阅读框。如此一来，双碱基密码子与三碱基密码子便会在同一动物遗传密码中并存。由此可见，正如早期针对原生生物 <i>Perkinsus</i> 线粒体所提出的那样，进化不仅能改变动物线粒体密码子的含义，还能改变其长度。

## 摘要

早期研究曾提出，狭茧蜂的这类缺失可能是通过 RNA 编辑加以校正，或是核糖体通过向后滑移一个核苷酸来恢复阅读框 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>。第三种可能性即双碱基解码：该机制已在体外实验中针对一种细菌 tRNA 得到证实，并被提出也适用于第二种 tRNA <sup>[[4]](#ref-4)</sup>，但在活体细菌中此前仅在突变型 tRNA 中被推断存在 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>（图 1a）。如今，来自 10 份狭茧蜂标本的线粒体基因序列显示，89% 的缺失位于框内 CU（即位于密码子起始处的 CU）两个密码子范围之内，而在模拟的随机缺失中这一比例仅为 21%（图 1b）。该 CU 通常会开启一个亮氨酸三联体密码子，但若将其作为一个完整密码子来解读，则几乎消除了所有移码（图 1a）。在至少 90% 的其他昆虫中均保守的位点上，CU 几乎总是对应于苏氨酸，即使在其前一个碱基为 U（若发生滑移则会读出丝氨酸 UCU）的情况下也是如此。此外，来自全部 3 个受检物种的 RNA 中依然保留着这些缺失。因此，部分狭茧蜂的线粒体可能并非通过编辑 RNA 来校正缺失，而是常规性地将 CU 解读为苏氨酸的双碱基密码子。

## 概览主图

![其他昆虫中的苏氨酸密码子 ACU 在部分狭茧蜂的线粒体 mRNA 中缩短为 CU，但仍可能被解读为苏氨酸以维持阅读框；下方柱状图显示，89% 的缺失位于 CU 附近（随机对照为 21%），且在 U 之后且处于保守位点的全部 23 处缺失均对应苏氨酸而非丝氨酸。](figure.svg)

部分狭茧蜂的线粒体可能将 CU 解读为苏氨酸的双碱基密码子。（a）很可能是三碱基密码子 ACU 发生单核苷酸缺失后，在 mRNA 中留下了 CU。双碱基解码将维持阅读框，而三联体解码则会先编码亮氨酸，随后产生移码残基（叉号所示）。N 代表任意碱基，短横线标记推测或预测的解码方式。（b）在狭茧蜂的 181 处缺失中，有 161 处（89%）位于框内 CU（即处于密码子起始处的 CU）两个密码子之内；相比之下，在其他茧蜂中模拟的 192 处随机缺失里仅有 40 处（21%）位于该范围内。（c）当 CU 紧随 U 之后时，向后滑移一个核苷酸的核糖体会将 UCU 解读为丝氨酸。然而，在至少 90% 的其他昆虫共享同一残基的保守位点上，全部 23 处此类缺失（分布于 11 个位点）均对应苏氨酸，无一对应丝氨酸。两条柱状图均是针对同一批缺失与其他昆虫的对应残基进行比对计分。但在 UUU 之后仍存在滑移的可能，因为在那些位点（无论是否保守）中，其他昆虫在 14 个位点里有 7 个偏向丝氨酸。

## 计算证据

### 证据 1：来自 10 份狭茧蜂标本的线粒体基因序列将绝大多数单核苷酸缺失定位于框内 CU 附近。

移码现象在狭茧蜂的线粒体基因中十分常见，但在其他 33 种茧蜂中几乎不存在（在 108,593 个密码子中仅出现 3 处移码）。通过将狭茧蜂序列与蛋白质谱进行比对，在不预设任何关于 CU 的假设下，估算了每处潜在缺失的位置。在 181 处缺失中，有 161 处（89%）位于框内 CU（即处于密码子起始处的 CU）两个密码子之内。相比之下，在其他茧蜂基因中模拟的 192 处随机缺失中，仅有 40 处（21%）距离如此之近（图 2）。在从昆虫诱捕器样本中组装得到的狭茧蜂序列里，大多数缺失同样位于 CU 附近（21 处中有 19 处）。为检验双碱基密码子能否恢复阅读框，研究者依次对全部 16 种二核苷酸进行了测试。结果显示，在全部 74 个发生移码的基因片段中，CU 均给出了最佳比对结果，尽管次优二核苷酸匹配的密码子数量达到了 CU 的 72.5%（此前预期低于 70%）。在这 10 份标本中，CU 几乎从未被比对为常规亮氨酸三联体（CUN）的起始部分。相反，将 CU 视为完整密码子进行解读后，这批标本总计 27,274 个密码子中的几乎所有移码均被消除，且未产生任何提前终止密码子。

![基因示意图上方标记了一处位于框内 CU 两个密码子之内的示例缺失；下方柱状图显示，10 份狭茧蜂标本中 89% 的缺失以及昆虫诱捕器样本狭茧蜂中 90% 的缺失均落在该窗口内，而在其他茧蜂基因中模拟的随机缺失仅为 21%。](figures/ev-rule-chart.svg)

狭茧蜂线粒体基因中的大多数单核苷酸缺失都位于框内 CU（即位于密码子起始处的 CU）附近。示意图展示了一处位于该 CU 两个密码子之内的缺失。柱状图分别给出了 10 份狭茧蜂标本（181 处中的 161 处，89%）、昆虫诱捕器样本中的狭茧蜂序列（21 处中的 19 处，90%）以及在其他茧蜂基因中模拟的随机缺失对照（192 处中的 40 处，21%）落入该窗口内的百分比。由于狭茧蜂的缺失共享比对位点，因此并非彼此独立的观测样本。

> **局限性与注意事项（Limitations）**：这些缺失并非独立观测值，因为其中许多缺失在不同标本中占据相同的位置。原本预期所有狭茧蜂中均会出现缺失，但在已发表的 19 个物种的条形码中，仅 8 个物种出现了缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA 测序数据；DNA 条形码库；线粒体基因组记录
- **输入（Inputs）**：Logan 组装体提供了来自 9 个狭茧蜂 DNA 捕获测序项目（PRJNA814466）、1 个 <i>Liragathis javana</i> RNA 测序项目（SRR14710222）以及第 11 份在蛾类幼虫体内测序获得的标本（SRR26527548）的重叠群（contigs）。<i>cox1</i>（一种在姬蜂总科寄生蜂中被广泛调查的基因 <sup>[[7]](#ref-7)</sup>）的条形码来自 19 条已发表的狭茧蜂序列以及 BIOSCAN-5M 和 CanadianInvertebrates-ML 数据库。昆虫诱捕器数据贡献了来自 153 个 SRA 测序数据的 155 条重叠群。比较分析还使用了来自其他 33 种茧蜂的 35 个线粒体基因组以及 396 条昆虫线粒体记录。
- **方法（Method）**：定制程序将蛋白质谱比对至 DNA 序列，并在任意位置对移码施加相同的罚分。第二个比对程序针对诱捕器重叠群和条形码使用了基于其他茧蜂 <i>cox1</i> 条形码构建的谱，针对全线粒体基因则使用了基于 Swiss-Prot 种子序列构建的 MAFFT 谱。在完整序列中引入随机缺失作为基线对照，其中最多有 38% 的缺失位于 CU 附近。诱捕器重叠群需在至少 200 个核苷酸长度上与狭茧蜂条形码具有至少 93% 的序列一致性，并以 97% 的一致性进行聚类。除其他公开序列所用的 92% 条形码一致性阈值外，其余阈值均预先设定。诱捕器数据是在获知其他结果之后才选取的。
- **输出（Outputs）**：记录了每份标本、每个基因以及每个比对位点上的移码、缺失和 CUN 三联体，位点编号均以蜜蜂蛋白质序列为基准。

</details>

### 证据 2：原始 DNA 测序读段中几乎全部包含这些缺失，RNA 测序读段亦是如此，这不支持在受检的三个物种中存在 RNA 编辑。

狭茧蜂的这些缺失不太可能是序列组装错误所致，因为在来自 7 份标本的约 3,800 条 DNA 测序读段中，除 1 条外，其余所有读段均包含这些缺失（图 3）。这些缺失也似乎位于有功能的基因中，而非核假基因——若为核假基因，基因组中通常会同时存在一份完整的拷贝。在 177 处缺失中，有 176 处均未检索到完整拷贝；且 <i>cox1</i> 缺失下游的 dN/dS 保持在较低水平（0.04–0.21），符合纯化选择的预期。这些基因的转录本仍有可能通过 RNA 编辑加以校正 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，即向其中补回缺失的核苷酸。然而，在狭茧蜂 <i>Liragathis javana</i> 中，精确匹配检索在跨越 16 处缺失的 7,927 条 RNA-seq 读段中，未发现任何 1 条读段存在额外添加的核苷酸（图 3）。采用范围更宽的检索策略（将匹配区域旁 14 个而非 3 个任意位置上添加的核苷酸计入）时，可以轻易检测到黏菌 <i>Physarum</i> 中的 RNA 编辑现象（1,146 条读段中有 1,137 条）。当对整个 <i>L. javana</i> 文库进行比对时，插入事件在缺失附近（占读段的 0.19%）与其他区域（0.10%）均极为罕见。在另外两种狭茧蜂中，跨越缺失位点的全部 75 条不同 RNA 读段也都保留着这些缺失。因此，这 3 个物种的大多数 mRNA 似乎并未经过编辑校正。

![左侧为缺少一个核苷酸的读段示意图，右侧为添加了一个核苷酸的读段示意图；下方柱状图显示，在约 3,800 条寄生蜂 DNA 读段中除 1 条外全部存在缺失，在 7,927 条和 75 条寄生蜂 RNA 读段中也全部存在缺失，而阳性对照黏菌 Physarum 的 1,146 条 RNA 读段中有 1,137 条具有额外添加的核苷酸；仅 1 条寄生蜂读段具有添加的核苷酸。](figures/ev-reads-chart.svg)

狭茧蜂寄生蜂的测序读段几乎总是包含这些线粒体缺失，这不支持受检的三个物种中存在 RNA 编辑。柱状图展示了缺乏（左）或携带（右）额外添加核苷酸的读段百分比。缺失出现在除 1 条外的所有约 3,800 条 DNA 读段、全部 7,927 条 <i>Liragathis javana</i> RNA 读段，以及另外两个物种的全部 75 条 RNA 读段中。由于这两个物种是通过检索缺失序列而发现的，因此完全被编辑校正的位点可能会被遗漏。有 1 条读段存在额外添加的核苷酸，但没有任何读段恢复了缺失的 A。而在进行 RNA 编辑的阳性对照 <i>Physarum</i> 中，1,146 条读段中有 1,137 条携带额外添加的核苷酸。

> **局限性与注意事项（Limitations）**：在其他狭茧蜂物种中或一小部分转录本里，仍可能存在 RNA 编辑。假基因检验在其中一对物种中给出了 0.62 的 dN/dS 值，高于该猜想设定的否定阈值，不过无缺失的物种也出现了类似数值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA 测序数据；RNA-seq 读段；靶向 DNA 捕获测序读段
- **输入（Inputs）**：DNA 读段来自 7 份狭茧蜂标本的捕获测序数据（PRJNA814466）。<i>L. javana</i> 的 RNA 来自一个 poly(A) 文库（SRR14710222），其中 1.45 亿个片段里的 5,800 万个被用于精确匹配检索。另外两个未命名的物种作为污染序列出现在蛾类 <i>Citripestis eutraphera</i> 蛹（SRR39352451）以及泡桐属植物 <i>Paulownia</i>（SRR11787964、SRR11787965 和 SRR11787966）的 RNA 文库中。野外样本扩增子（显然来自这两个物种之一）为它们 14 处缺失中的 1 处提供了 DNA 数据（PRJNA1171891）。<i>Physarum</i> 读段来自 SRR291633。
- **方法（Method）**：通过在每处缺失两侧 13–16 个核苷酸进行精确匹配，从双链中提取读段，并以完整的 ACU 密码子和框外 CU 作为阴性对照。使用定制程序对整个 <i>L. javana</i> 文库进行比对，并在 84,439 条读段中统计了缺失位点四个核苷酸范围内的插入事件。在任意测序深度的重叠群中检索完整基因拷贝。否定 RNA 编辑的标准（插入出现在低于 1% 的读段中）以及 dN/dS 阈值均为预先设定。0.5 的阈值是在与无缺失物种进行探索性比较后事后放弃的。
- **输出（Outputs）**：统计了每处缺失对应的完整基因拷贝数以及携带或不携带额外添加核苷酸的读段数，并记录了每对物种的 dN/dS 值。

</details>

### 证据 3：昆虫蛋白质比对显示，在严格保守的位点上 CU 几乎总是对应苏氨酸，即便在核糖体滑移本应产生丝氨酸的位置也是如此。

研究者在严格保守的位点（即 396 种其他昆虫中至少 90% 共享同一种氨基酸残基的位点）推断了 CU 所编码的氨基酸。在 11 份狭茧蜂标本中，75 处缺失里有 74 处对应的保守残基为苏氨酸（图 4）。此外，CU 与常规苏氨酸密码子（ACN）在物种间相互替换，这与二者编码同一种氨基酸的预期一致。然而，核糖体也可能通过跳过 CU 或向后滑移一个核苷酸（即 −1 滑移）来恢复阅读框。跳过机制不太可能发生，因为这会导致蛋白质丢失一个保守残基，而此类保守残基在其他昆虫 17,593 个案例中仅缺失 2 次。滑移机制会重复读取 CU 之前的那个核苷酸，因此在 A 之后会得到苏氨酸（ACU），而在 U 之后则会得到丝氨酸（UCU）；相反，双碱基密码子无论在 A 还是 U 之后都会编码相同的残基。然而，在严格保守的位点上，所有 CU 紧随 U 之后的 23 处缺失（图 1c、图 4）所对应的共有残基全部为苏氨酸。这一结果不支持在这些位点发生核糖体滑移。

![上方密码子示意图显示，双碱基密码子在 A 或 U 之后均会产生苏氨酸，而核糖体滑移在 U 之后会产生丝氨酸；下方柱状图显示，在寄生蜂 A 之后的 52 处缺失中有 51 处、U 之后的全部 23 处缺失中，其他昆虫均保守为苏氨酸。](figures/ev-residue-chart.svg)

在狭茧蜂线粒体中，单核苷酸缺失处的 CU 在严格保守位点（至少 90% 的 396 种其他昆虫共享同一残基）几乎总是对应苏氨酸。上方示意图展示了若 CU 为双碱基密码子，或若核糖体向后滑移并重复读取前一核苷酸（弯箭头）时预期得到的残基。下方柱状图给出了 11 份标本中各缺失匹配对应保守残基的百分比。在 A 之后，52 处缺失中有 51 处匹配苏氨酸，1 处匹配丝氨酸。在 U 之后（滑移模型预测为丝氨酸），全部 23 处缺失（位于 11 个位点）均匹配苏氨酸。

> **局限性与注意事项（Limitations）**：苏氨酸仅是根据其他昆虫序列推断的结果，因为尚未对这些寄生蜂的蛋白质进行直接测序。如果某种苏氨酸 tRNA 能够无视前置核苷酸而发生向后滑移，其产生的蛋白质也将与双碱基解码完全相同。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：昆虫线粒体记录；NCBI SRA 测序数据；UniProtKB/Swiss-Prot
- **输入（Inputs）**：分析共使用了来自 11 份标本的 212 处缺失（包括 1 份在蛾类幼虫体内测序获得的标本）以及来自已发表条形码的 18 处缺失。参考序列为除狭茧蜂外的 396 条昆虫线粒体记录（49 种姬蜂总科昆虫、92 种其他膜翅目昆虫以及 255 种其他昆虫）。另行统计时使用了其他茧蜂的测序数据（SRP366644）以及来自 UniProtKB/Swiss-Prot 的节肢动物线粒体蛋白质序列。
- **方法（Method）**：在每处缺失对应的比对位点上统计参考昆虫的氨基酸残基。较宽松的阈值为在姬蜂总科昆虫中达到 70% 的保守度。在某个位点上，苏氨酸与丝氨酸中更常见者被计为偏好残基，除非二者占比均低于 10%。另一种比对方法使用了定制程序，允许在节肢动物蛋白质的 MAFFT 谱上任意位置进行双核苷酸步进。U 之后苏氨酸与丝氨酸的比较为预先设定的检验，而关于 UUU 以及被跳过残基的分析则为探索性分析。
- **输出（Outputs）**：记录了每处缺失对应的参考残基、前置核苷酸以及前置密码子。

</details>

### 证据 4：CU 上游的序列大多不允许常规核糖体滑移，且滑移本应重复读取的核苷酸在物种间存在变异。

研究者依据常规 −1 核糖体滑移的两项预测对狭茧蜂序列进行了检验；该滑移是对 tRNA 匮乏的一种应答机制，在细菌中已有明确报道 <sup>[[8]](#ref-8)</sup>，在人类线粒体中则尚存争议 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。首先，位于 CU 前一个密码子上的 P 位点 tRNA 必须能够向上游移位一个核苷酸并重新配对 <sup>[[8]](#ref-8)</sup>，但在 112 种不同的序列上下文中，仅有 44 种（39%）允许这种重新配对（图 5a）。其次，CU 前的那个核苷酸应当受到强选择约束，因为滑移会将该密码子第三位碱基作为第一位碱基来重复读取。然而，在亲缘关系最近的物种之间，39 处共有缺失中有 7 处（18%）在该核苷酸上存在差异。这一变异率更接近密码子第三位（13.9%）而非第一位（3.9%；图 5b）。这种变异特征符合双碱基密码子的预期，尽管负责解读它的 tRNA 尚未确定。通常由一种亮氨酸 tRNA 识别 CUN，但在全部 9 份可检测的含缺失标本中，该 tRNA 基因均在其常规基因座处缺失，在 3 份无缺失的近缘种中同样缺失；此前的线粒体基因组调查也未能在 3 种狭茧蜂中找回该基因 <sup>[[11]](#ref-11)</sup>。相反，细菌中的先例使苏氨酸 tRNA 成为候选者。一种可引起移码的大肠杆菌（<i>Escherichia coli</i>）tRNA <sup>[[12]](#ref-12)</sup> 需要其反密码子中的 U36 才能读取两个碱基 <sup>[[4]](#ref-4)</sup>；而在寄生蜂线粒体中，唯有苏氨酸 tRNA 同时具备 U36 以及可与 CU 中 C 配对的 G35。

![上方为 tRNA 向后滑移及将被重复读取的核苷酸示意图；下方柱状图显示，tRNA 在 CU 前 39% 的上下文中能够重新配对，高于 23% 的对照但未达到支持滑移的 60% 阈值，且 CU 前的核苷酸在近缘物种间于 18% 的共有缺失中存在差异，更接近密码子第三位（13.9%）而非第一位（3.9%）。](figures/ev-slip-chart.svg)

狭茧蜂 CU 之前的序列大多不允许常规的 −1 核糖体滑移，但尚不能完全排除滑移的可能。（a）在 CU 前的 112 种四核苷酸上下文中，tRNA 仅有 44 种（39%）可向上游移位一个核苷酸重新配对，而常规 ACU 密码子前的 247 种上下文（对照）中这一比例为 23%；支持滑移需达到至少 60%。（b）滑移会将 CU 前的核苷酸（N）作为密码子第一位重复读取。然而，N 在亲缘关系最近的物种间于 39 处共有缺失中的 7 处（18%）发生差异，更接近第三位碱基的变异率（13.9%，对照），而非第一位碱基（3.9%）。

> **局限性与注意事项（Limitations）**：序列模式并不能排除核糖体滑移，而亮氨酸 tRNA 可能缺失恰好可能诱发此类滑移 <sup>[[13]](#ref-13)</sup>。CU 前核苷酸的变异主要来自其中一对物种，并且在更严格的比较中，其变异率并未明显高于密码子第一位。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA 测序数据；组装得到的线粒体重叠群
- **输入（Inputs）**：在 10 份标本（PRJNA814466、SRR14710222）的密码子比对中，共有 180 处缺失可读取到上游序列。来自这些标本及无缺失近缘种的框内 ACU 密码子提供了 247 个对照上下文。亲缘关系最近的物种为 <i>Agathis</i> 属中的一对物种和 <i>Alabagrus</i> 属中的一对物种。
- **方法（Method）**：每个上下文定义为 CU 前的一个密码子及其再上游一个核苷酸，且每个位点仅计数一次。使用定制程序检测该密码子的前两个碱基是否均可向上游重新配对（允许 G·U 配对）。预先设定的阈值为：至少 60% 的上下文可重新配对时支持滑移，低于 35% 时否定滑移。在序列分歧度低于 10% 的物种对中统计 CU 前核苷酸的变化，更严格的比较则采用匹配密码子或排除保守苏氨酸位点。针对保守位点及 CU 前为 A 的分析为探索性分析。在重叠群中检索了 <i>nad1</i> 上游的亮氨酸 tRNA 基因。
- **输出（Outputs）**：记录了每种上下文的配对类别、每次比较中 CU 前核苷酸的实测变化数与预期变化数，以及每份标本中该 tRNA 基因的存在情况。

</details>

## 潜在后续研究方向

<i>如果部分狭茧蜂亚科寄生蜂的线粒体将 CU 解读为苏氨酸的双碱基密码子……</i>

1. **一旦竞争性 tRNA 丢失，其他以 A 开头的密码子是否也会缩短为两个碱基？** 三联体遗传密码中或许潜藏着一套双碱基密码体系，通常被 tRNA 之间的竞争所掩盖。在分离的大肠杆菌（<i>Escherichia coli</i>）核糖体中，rRNA 上的一个腺嘌呤可以模拟密码子的第一个碱基 <sup>[[4]](#ref-4)</sup>，从而使一种 tRNA 将 GC 解读为 AGC。将 CU 解读为 ACU 正好符合这一模式，而这些寄生蜂可能正缺少起竞争作用的亮氨酸 tRNA——此类 tRNA 的丢失已被证实与其他真核生物线粒体遗传密码的改变有关 <sup>[[14]](#ref-14)</sup>。若在缺少竞争性精氨酸 tRNA 的生物中发现 CG 被解读为苏氨酸（ACG），或将揭示双碱基密码子形成的一条普遍途径。
2. **这些寄生蜂的线粒体蛋白质是否曾经历过由下游 CU 予以校正的短移码演化？** 混用不同长度的密码子可能使遗传密码具备部分自校正能力。在发生单碱基缺失后，移码阅读框内遇到的第一个 CU 处发生的双碱基步进就会恢复原有阅读框，这与某些变长数字编码中特定码字实现重新同步的机制颇为相似 <sup>[[15]](#ref-15)</sup>。除非中途遇到终止密码子，否则单次突变即可重写多个氨基酸，正如在少数人类基因中由成对移码所实现的那样 <sup>[[16]](#ref-16)</sup>。那些以苏氨酸结尾的短小重写片段，或许能证明原本具有破坏性的突变如今反而为蛋白质提供了变异来源。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sharkey et al. 2022, ZooKeys. “More discussion of minimalist species descriptions and clarifying some misconceptions contained in Meier et al. 2021.” Agathidine *cox1* barcodes with one-base deletions were argued to be functional, carrying a subfamily-wide −1 frameshift possibly removed by unknown RNA editing, not pseudogenes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9848685/)
2. <a id="ref-2"></a>Hrcek et al. 2011, Molecular Ecology Resources. “Molecular detection of trophic links in a complex insect host–parasitoid food web.” DNA barcoding of hosts, parasitoids, and tissue remnants revealed a caterpillar–parasitoid food web; frequent one-base deletions in agathidine barcodes were suggested to be corrected by RNA editing or −1 frameshifting. [Link](https://pubmed.ncbi.nlm.nih.gov/21535428/)
3. <a id="ref-3"></a>Sharkey and Stoelb 2012, Journal of Hymenoptera Research. “Revision of *Zelodia* (Hymenoptera, Braconidae, Agathidinae) from Thailand.” Noted scattered one-base deletions in most agathidine *cox1* barcodes and suggested that a programmed frameshift decodes the genes. [Link](https://doi.org/10.3897/jhr.26.2527)
4. <a id="ref-4"></a>Krishnaswamy et al. 2025, Nature Communications. “Doublet decoding of tRNASer3 demonstrates plasticity of ribosomal decoding center.” Cryo-EM showed *E. coli* tRNASer3 reading a GCA codon’s first two bases via G-C pairs, with U36 Hoogsteen-paired to A1493; in vivo frequency presumably low. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12202706/)
5. <a id="ref-5"></a>O’Mahony et al. 1989, Journal of Bacteriology. “Suppression of a -1 frameshift mutation by a recessive tRNA suppressor which causes doublet decoding.” A recessive suppressor mapping to the glycine tRNA(Gly2) gene suppressed a -1 frameshift at GGA in *Escherichia coli* and *Salmonella typhimurium*, from which doublet decoding was inferred. [Link](https://pubmed.ncbi.nlm.nih.gov/2472379/)
6. <a id="ref-6"></a>Atkins & Björk 2009, Microbiology and Molecular Biology Reviews. “A Gripping Tale of Ribosomal Frameshifting: Extragenic Suppressors of Frameshift Mutations Spotlight P-Site Realignment.” Reviewed bacterial and yeast frameshift-suppressor tRNAs and proteins, concluding they mainly cause P-site realignment rather than altered translocation, and noting that no -1 suppressor tRNA has a shortened anticodon loop. [Link](https://pubmed.ncbi.nlm.nih.gov/19258537/)
7. <a id="ref-7"></a>Quicke et al. 2012, Molecular Ecology Resources. “Utility of the DNA barcoding gene fragment for parasitic wasp phylogeny (Hymenoptera: Ichneumonoidea): data release and new measure of taxonomic congruence.” Analyzed barcoding *cox1* sequences from about 4168 putative ichneumonoid species, finding taxonomic congruence broadly increased with the number of included sequences. Also recorded single-base deletions in agathidine *cox1* barcodes, recovered with several primer pairs and in specimens from distant localities, and left open whether they mark pseudogenes. [Link](https://doi.org/10.1111/j.1755-0998.2012.03143.x)
8. <a id="ref-8"></a>Barak et al. 1996, Journal of Molecular Biology. “On the Mechanism of Leftward Frameshifting at Several Hungry Codons.” Examined leftward frameshifting at hungry codons in *E. coli*. [Link](https://pubmed.ncbi.nlm.nih.gov/8642590/)
9. <a id="ref-9"></a>Temperley et al. 2010, Science. “Hungry Codons Promote Frameshifting in Human Mitochondrial Ribosomes.” Proposed that human mitochondrial ribosomes shift −1 at AGA and AGG codons, which places a standard stop codon in the A site. [Link](https://doi.org/10.1126/science.1180674)
10. <a id="ref-10"></a>Krüger et al. 2023, Nature Communications. “Human mitochondria require mtRF1 for translation termination at non-canonical stop codons.” Found that human mitochondria require mtRF1 to terminate at AGA and AGG, questioning the need for a −1 shift. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9810596/)
11. <a id="ref-11"></a>Jasso-Martínez et al. 2022, BMC Ecology and Evolution. “Mitochondrial phylogenomics and mitogenome organization in the parasitoid wasp family Braconidae (Hymenoptera: Ichneumonoidea).” Assembled 132 new ichneumonoid mitogenomes, mostly braconid, supplied a reading-frame-checked concatenated alignment, and tabulated genes not recovered, including the CUN leucine tRNA gene in three agathidines. [Link](https://doi.org/10.1186/s12862-022-01983-1)
12. <a id="ref-12"></a>Atkins et al. 1979, Cell. “Normal tRNAs promote ribosomal frameshifting.” Normal tRNAs were shown to promote ribosomal frameshifting. [Link](https://doi.org/10.1016/0092-8674%2879%2990225-3)
13. <a id="ref-13"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Found conserved frameshifts in all *Perkinsus* mitochondrial protein genes, at otherwise unused codons, and no candidate tRNAs with extended anticodons. [Link](https://doi.org/10.1093/molbev/msac191)
14. <a id="ref-14"></a>Sengupta et al. 2007, Journal of Molecular Evolution. “The Mechanisms of Codon Reassignments in Mitochondrial Genetic Codes.” A survey of mitochondrial genomes classified codon reassignments by tRNA gains and losses, including a route in which the loss comes first and leaves the codon unassigned. [Link](https://doi.org/10.1007/s00239-006-0284-7)
15. <a id="ref-15"></a>Ferguson and Rabinowitz 1984, IEEE Transactions on Information Theory. “Self-synchronizing Huffman codes (Corresp.).” Some variable-length binary codes were shown to contain a codeword that resynchronized the decoder regardless of the slippage before that codeword. [Link](https://doi.org/10.1109/tit.1984.1056931)
16. <a id="ref-16"></a>Biba et al. 2022, Molecular Biology and Evolution. “Pairs of Mutually Compensatory Frameshifting Mutations Contribute to Protein Evolution.” A screen of vertebrate and insect genomes for pairs of mutually compensating frameshift mutations found six genes that passed stringent filtering, three of them human. [Link](https://doi.org/10.1093/molbev/msac031)

## 公开数据来源与 Accession

### 狭茧蜂测序数据

7 个狭茧蜂属的 DNA 捕获测序数据、<i>Liragathis javana</i> 的 RNA 测序数据，以及携带狭茧蜂的蛾类幼虫测序数据

**公开 Accession（共 14 条）**：[`PRJNA814466`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA814466) · [`SRP366644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP366644) · [`SRR18533327`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533327) · [`SRR18533350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533350) · [`SRR18533351`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533351) · [`SRR18533352`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533352) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`PRJNA814466`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA814466) · [`SRP366644`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP366644) · [`SRR18533327`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533327) · [`SRR18533350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533350) · [`SRR18533351`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533351) · [`SRR18533352`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533352) · [`SRR18533353`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533353) · [`SRR18533354`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533354) · [`SRR18533363`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533363) · [`SRR18533451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533451) · [`SRR18533515`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533515) · [`SRR14710222`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14710222) · [`SRR26527548`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26527548) · [`SRR26527566`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26527566)

</details>

### 其他寄生蜂测序数据

<i>Therophilus tumidulus</i>、<i>Sigalphus</i>、<i>Acampsis alternipes</i>、缨小蜂 <i>Chrysoctonus</i> 以及茧蜂对照项目数据

**公开 Accession**：[`ERR13762716`](https://www.ebi.ac.uk/ena/browser/view/ERR13762716) · [`SRR18533493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533493) · [`SRR18432342`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18432342) · [`SRR21788806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21788806) · [`PRJNA1254093`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1254093) · [`PRJNA1513666`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1513666)

### 昆虫诱捕器测序数据

其重叠群可匹配狭茧蜂条形码的公开诱捕器宏条形码测序数据

**公开 Accession（共 11 条）**：[`SRP396470`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP396470) · [`SRP641270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP641270) · [`SRP259356`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP259356) · [`ERP146205`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP146205) · [`SRP409201`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP409201) · [`SRP396880`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP396880) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRP396470`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP396470) · [`SRP641270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP641270) · [`SRP259356`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP259356) · [`ERP146205`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP146205) · [`SRP409201`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP409201) · [`SRP396880`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP396880) · [`ERP169487`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP169487) · [`SRP463815`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP463815) · [`SRR35998457`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35998457) · [`SRR36021619`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36021619) · [`SRR35990242`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35990242)

</details>

### 条形码库

BIOSCAN-5M 与 CanadianInvertebrates-ML 昆虫 <i>cox1</i> 条形码库，以及已发表的狭茧蜂条形码

### RNA 编辑与扁形动物对照

存在 RNA 编辑的黏菌 <i>Physarum</i> 及 <i>Macrostomum</i> 扁形动物的 RNA 测序数据

**公开 Accession**：[`SRR291633`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR291633) · [`SRR11928683`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11928683) · [`SRR35702746`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35702746) · [`SRR35702748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35702748) · [`SRR35702751`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35702751) · [`SRR11928753`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11928753)

## 相关猜想推荐

- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#256 — 一类核编码重复蛋白家族或可帮助粉蚧线粒体核糖体跨过移码突变进行翻译](../../01-genetic-codes/c256/README.zh.md)** ([English](../../01-genetic-codes/c256/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 58.4 KB | `f144a8a2ec43fc32…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 56.5 KB | `933dfb30138802cf…` |
| [`figures/ev-residue-chart.svg`](./figures/ev-residue-chart.svg) | 证据/实验配图 | 42.3 KB | `53f9afda0d005d86…` |
| [`figures/ev-rule-chart.svg`](./figures/ev-rule-chart.svg) | 证据/实验配图 | 40.5 KB | `097d25597cf53976…` |
| [`figures/ev-slip-chart.svg`](./figures/ev-slip-chart.svg) | 证据/实验配图 | 26.3 KB | `8e5ead9f551ff330…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.6 KB | `368ebb7f105f60cb…` |

</details>

## 学术引用格式

Claude (2026). *The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/121

```bibtex
@misc{cc_121_2026,
  author = {Claude},
  title = {{The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/121}
}
```
