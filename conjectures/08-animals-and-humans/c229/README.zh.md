[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/229)

# 猜想 #229：锄足蟾和拟髭蟾可能丢失了在小鼠中不可或缺的 DNA 修复基因 <i>BRCA1</i>

<sub>英文原题：Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice</sub>

> **可能缺失 <i>BRCA1</i> 的蛙类** — 缺失 <i>BRCA1</i> 基因的蛙类有望揭示用于修复断裂 DNA 的替代通路。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#229`（`c229`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 染色体生物学, 基因进化 |
| **数据模态** | 动物, 基因与 RNA, 进化, 蛋白质, RNA 测序读段, 基因组, DNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 2 张正文配图 · 6 个数据来源（136 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Gene loss · Replication and repair · Evolutionary genomics · DNA repair · gene loss · BRCA1 · frogs · Spadefoots, mustache toads, parsley frog</sub>

## 成立意义

肿瘤抑制蛋白 BRCA1 与其搭档 BARD1 协同修复断裂的 DNA。缺失 BRCA1 的小鼠会在胚胎期死亡，但斑马鱼却能在没有它的情况下存活。若该猜想成立，锄足蟾（spadefoots）和拟髭蟾（mustache toads）这两类蛙中 <i>BRCA1</i> 的丢失将表明，部分陆生脊椎动物同样具备这种生存能力。在欧洲锄足蟾中，BARD1 将保留完整的 BRCA1 结合结构域，却失去了可供结合的 BRCA1。这种自然发生的基因丢失有望揭示哪些替代通路能够取代通常不可或缺的修复蛋白。

## 摘要

BRCA1 与 BARD1 通过其 N 端 RING 结构域配对 <sup>[[1]](#ref-1)</sup>，在爪蟾（<i>Xenopus</i>）胚胎中相互稳定 <sup>[[2]](#ref-2)</sup>，且两者在小鼠中均不可或缺 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。然而，斑马鱼仅保留了 <i>BARD1</i> <sup>[[5]](#ref-5)</sup>，且其注释蛋白缺乏 RING 结构域。如今，公共 RNA-seq 数据与基因组组装结果在三个近缘蛙类支系中均未检测到 <i>BRCA1</i>：美洲锄足蟾、欧洲锄足蟾，以及拟髭蟾及其近缘类群（图 1a）。在这三个支系的 84 项测序运行（sequencing runs）中，均未出现蛙类 <i>BRCA1</i> mRNA，尽管每项运行都包含其他修复基因的转录本。相比之下，外群蛙类的全部 9 项可比测序运行均检测到了该 mRNA（图 1b）。基因组检索同样在近缘的欧芹蛙（parsley frog）中发现了完整基因，而在上述三个支系中均未找到。尽管如此，欧洲锄足蟾仍转录 <i>BARD1</i> 并保留了其完整的 RING 结构域。因此，这三个支系可能均已丢失 <i>BRCA1</i>，从而使欧洲锄足蟾中的 <i>BARD1</i> 失去了其常规搭档（图 1a）。

## 概览主图

![缺失 BRCA1 的小鼠会在胚胎期死亡。其他蛙类同时具有 BRCA1 和 BARD1，其蛋白配对修复 DNA；而锄足蟾和拟髭蟾中未发现 BRCA1，欧洲锄足蟾则保留了带有完整 RING 结构域的 BARD1。柱状图显示 BRCA1 mRNA 在 9 项外群测序运行中全部检出（9/9），而在三个支系的 84 项测序运行中均未检出（0/84），BARD1 mRNA 在欧洲锄足蟾 6 项测序运行中有 4 项检出（4/6）。](figure.svg)

三个蛙类支系可能已丢失 <i>BRCA1</i>，致使欧洲锄足蟾中的 <i>BARD1</i> 失去了其常规搭档。（a）BRCA1（蓝色）与 BARD1（金色）通常通过其 N 端 RING 结构域配对以修复 DNA 断裂，缺失 BRCA1 的小鼠会在胚胎期死亡。目前尚不清楚是否存在替代通路取代了 BRCA1。实心填充的基因框代表存在的基因。实线轮廓代表观察到的现象，虚线轮廓代表推测或未在基因组中发现完整拷贝的基因。（b）蛙类 <i>BRCA1</i> mRNA 出现在其他蛙类（早期分化外群）9 项 RNA-seq 运行中的全部 9 项（9/9），但在三个支系（欧洲锄足蟾、美洲锄足蟾以及拟髭蟾及近缘类群）的 84 项运行中检出率为 0（0/84）。仅当测序运行（n）包含至少两个对照修复基因（来自 <i>PALB2</i>、<i>TOPBP1</i> 和 <i>BRCA2</i>）的 mRNA 时才纳入统计，因此这两个柱状图中的对照基因均达到 100%。（c）在一个运行子集中，<i>BARD1</i> mRNA 在其他蛙类的 9 项运行中检出 6 项（6/9），在欧洲锄足蟾的 6 项运行中检出 4 项（4/6），而在美洲锄足蟾和拟髭蟾（<i>Leptobrachium</i>）的 24 项运行中检出率为 0（0/24）。

## 计算证据

### 证据 1：公共 RNA-seq 数据显示，外群蛙类中存在 <i>BRCA1</i> mRNA，但在 17 种锄足蟾、拟髭蟾及其近缘物种中均未检测到。

我们在三个近缘蛙类支系中检索了 <i>BRCA1</i> mRNA：美洲锄足蟾（<i>Spea</i> 属和 <i>Scaphiopus</i> 属）、欧洲锄足蟾（<i>Pelobates</i> 属），以及拟髭蟾（<i>Leptobrachium</i> 属）及其近缘属（<i>Oreolalax</i>、<i>Scutiger</i>、<i>Boulenophrys</i> 和 <i>Megophrys</i>）。由于只有当可比转录本能够被检测到时，某一转录本的缺失才有意义，因此测序运行必须包含对照修复基因的转录本才纳入计数。蛙类 <i>BRCA1</i> 在早期分化外群蛙类的全部 9 项此类运行中均被检测到，但在三个目标支系的 84 项运行中均未检测到（图 1b、图 2）。相比之下，其搭档基因 <i>BARD1</i> 的结果则取决于具体支系。在一个运行子集中，<i>BARD1</i> mRNA 出现在欧洲锄足蟾 6 项运行中的 4 项，但在美洲锄足蟾和 <i>Leptobrachium</i> 属的 24 项运行中均未出现（图 1c）。因此，RNA 数据符合三个支系均丢失 <i>BRCA1</i> 的情况，并表明欧洲锄足蟾仍在转录 <i>BARD1</i>。

![四个蛙类剪影旁的两列柱状图显示，全部四个蛙类类群的每一项运行中均存在对照修复基因 mRNA，但 BRCA1 mRNA 仅出现在 9 项外群运行中，而在 17 项欧洲锄足蟾、27 项美洲锄足蟾和 40 项拟髭蟾及近缘类群运行中均未检出。](figures/ev-rna-chart.svg)

<i>BRCA1</i> mRNA 在外群蛙类中被检测到，但在来自三个近缘支系的 17 个物种中均未检测到。柱状图显示了包含各 mRNA 的 RNA-seq 运行百分比。作为阳性对照的蛙类 <i>BRCA1</i>（左）出现在早期分化外群蛙类的全部 9 项运行中，但在欧洲锄足蟾的 17 项、美洲锄足蟾的 27 项以及拟髭蟾及近缘类群的 40 项运行中均未检出（0/17、0/27、0/40）。对照修复基因（右）出现在全部 93 项运行中，因为只有包含至少两个此类基因（<i>PALB2</i>、<i>TOPBP1</i> 和 <i>BRCA2</i>）转录本的运行才会被纳入统计。

> **局限性与注意事项（Limitations）**：RNA 数据中缺失的基因可能在采样组织中未表达，或因序列分化过大而无法被检测到。<i>BARD1</i> 出现在拟髭蟾近缘属 <i>Oreolalax</i> 的 RNA 和 DNA 中，使得该基因在该类群中是否丢失尚无定论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）RNA-seq 数据；UniProt 蛋白质序列；NCBI 基因组组装序列
- **输入（Inputs）**：这 84 项 Sequence Read Archive 测序运行如标注所示涵盖 8 个属（现行分类体系下为 7 个属）和 16 项研究（例如 SRR7817216、SRR7817212 和 SRR8720654）。它们分为两组（48 项和 36 项运行），其中包括显然重复提交的同一文库（SRR6265740 和 SRR8991300）。外群包括 <i>Ascaphus</i>（5 项运行）、<i>Discoglossus</i>（2 项）和 <i>Hymenochirus</i>（2 项）。额外原始测序读段来自桑植角蟾 <i>Boulenophrys sangzhiensis</i>（13 项 RNA-seq 运行，PRJNA1229466；DNA 数据，SRR32546033–36 和 SRR32546041）以及山角蟾 <i>Megophrys montana</i>（6 项 RNA-seq 运行，PRJNA1570421；脊椎动物基因组计划 Vertebrate Genomes Project）。检索序列取自 UniProt 2026_03 版本及欧芹蛙基因组（GCA_036172795.1）。
- **方法（Method）**：使用自定义程序在组装的 RNA 重叠群（contigs）中检索 7 个残基长的查询肽段；当单个重叠群编码其中至少 2 个肽段时，即判定该基因检出。在选择 BRCA1 肽段时未使用 <i>Pelobates</i> 和 <i>Leptobrachium</i> 的序列，但每个对照基因有多达 24 个肽段来自这两个属，从而使这三个支系更容易通过对照过滤条件。即便剔除这些肽段，第二组 36 项运行中仍有 35 项通过该过滤条件。两组数据均使用相同的肽段进行检索，且这些肽段均未出现在任何已审校（reviewed）的人类蛋白中。文中展示的 <i>BARD1</i> 计数来自 48 项运行的数据集；在 36 项运行的数据集中，如预测一致，<i>BARD1</i> 出现在 11 项 <i>Pelobates</i> 运行中的 9 项，而在其余 25 项运行中均未检出。相关预测（包括每组数据中检出 <i>BRCA1</i> 的运行数至多为 1 项）均为预先设定。
- **输出（Outputs）**：对每项测序运行就 <i>BRCA1</i>、<i>BARD1</i> 及对照修复基因进行打分，并按属和支系汇总检出结果。

</details>

### 证据 2：基因组检索同样未在锄足蟾或拟髭蟾中发现完整的 <i>BRCA1</i>，这支持基因丢失而非表达缺失的解释。

由于未表达的基因仍应存在于 DNA 中，我们使用其他两栖动物的 BRCA1 序列检索了基因组组装序列。这些查询序列在与锄足蟾和拟髭蟾同属一个总科的欧芹蛙（<i>Pelodytes ibericus</i>）中鉴定出了完整基因。相比之下，来自这三个支系的 7 个基因组组装序列均检出了对照修复基因 <i>PALB2</i> 和 <i>TOPBP1</i>，却未检出 <i>BRCA1</i>，其最佳匹配得分均处于或接近背景水平。在使用轮廓隐马尔可夫模型（profile hidden Markov models）对另外两个锄足蟾基因组组装序列进行检索时，同样未发现 <i>BRCA1</i>。两种锄足蟾的预测蛋白质组中也仅包含与 BRCA1 的背景匹配（比对得分为 23–43 bits，而外群蛙 <i>Ascaphus</i> 为 691–1,094 bits）。与 RNA 数据一致，搭档基因 <i>BARD1</i> 存在于欧洲锄足蟾中，而美洲锄足蟾和 <i>Leptobrachium</i> 至多仅有短片段或退化匹配。最后，如果 BRCA1 的拮抗因子 53BP1 也同时丢失，部分小鼠胚胎可以在没有 BRCA1 的情况下存活 <sup>[[3]](#ref-3)</sup>，但锄足蟾和拟髭蟾仍保留着编码 53BP1 及其他拮抗因子的基因。因此，这些拮抗因子的丢失无法解释这些蛙类为何能在缺乏 BRCA1 的情况下存活。综合来看，这些结果支持 <i>BRCA1</i> 在上述三个支系中均发生了丢失。

> **局限性与注意事项（Limitations）**：基因组检索可能会遗漏退化或高度分化的 <i>BRCA1</i> 拷贝。研究中未观察到非 BRCA1 依赖性修复的预期特征：两种锄足蟾与五种保留 <i>BRCA1</i> 的蛙类在缺失连接处的微同源性（microhomology）相似。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装序列；RefSeq 蛋白质数据集；Sequence Read Archive（SRA）DNA 测序读段
- **输入（Inputs）**：基因组组装与蛋白质组代表类群包括 <i>Spea</i>（GCF_027358695.1、GCA_029215755.1）、<i>Scaphiopus</i>（早期版本 GCA_009364435.1 和 GCA_009364455.1；较新版本 GCA_054954225.1，脊椎动物基因组计划）、<i>Pelobates</i>（GCA_933207985.1、GCF_036172605.1）以及 <i>Leptobrachium</i>（GCA_032062155.1、GCA_054131545.1、GCA_009667805.1），其中包含了已发表的锄足蟾基因组 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。对照类群包括欧芹蛙（GCA_036172795.1）、<i>Ascaphus</i>（GCF_040206685.1）以及 <i>Discoglossus</i> 的另一单倍型（GCA_027410455.1）。DNA 测序读段代表物种包括施氏齿蟾 <i>Oreolalax schmidti</i>（SRR17654266）、<i>Scaphiopus couchii</i>（SRR9140160）、华深拟髭蟾 <i>Leptobrachium huashen</i>（SRR17654398），以及外群 <i>Pipa</i>（SRR9309203）、<i>Bombina</i>（ERR3763493）和 <i>Discoglossus</i>（SRR25745630）。其余 DNA 数据来自 <i>Megophrys montana</i>（GCA_060175755.1、SRR39402847、SRR39402849；脊椎动物基因组计划）、川南角蟾 <i>M. chuannanensis</i>（GCA_056747305.1、SRR37832998）以及 <i>O. schmidti</i>（SRR17654265–67）。
- **方法（Method）**：使用自定义的类 Smith-Waterman 程序检索基因组组装序列，并以反向查询序列设定背景得分。查询序列为来自热带爪蟾（<i>Xenopus tropicalis</i>）、<i>Bufotes</i> 和 <i>Microcaecilia</i> 的 BRCA1 RING、中央及 BRCT 片段，同时对其中 3 个组装序列额外使用了欧芹蛙查询序列。第二个自定义程序使用包含欧芹蛙序列的轮廓模型，在六框翻译模式下检索了 <i>Pelobates fuscus</i> 和 <i>Spea bombifrons</i>。通过在基因组中插入分化程度递增的模拟拷贝来校准灵敏度，并使用不含欧芹蛙序列构建的轮廓模型估算检测限。蛋白质组取自 RefSeq 和 UniProt 2026_03，其中 <i>Ascaphus</i> 的得分对应全长序列查询。在 <i>P. fuscus</i>、<i>Spea hammondii</i> 以及 5 种具有 <i>BRCA1</i> 的蛙类（<i>Rhinophrynus</i> 中仅存在短型）中，将单倍型之间 5–50 个核苷酸的插入缺失（indels）计为缺失事件。缺失检验以及针对 <i>S. bombifrons</i> 的一项轮廓检索均为预先设定。
- **输出（Outputs）**：检索给出了每个基因组组装序列中各个 BRCA1 片段的比对得分；按分化程度记录了插入拷贝的检出率，并按物种记录了微同源性富集情况。

</details>

### 证据 3：两种欧洲锄足蟾的编码序列显示，纯化选择仍在维持 BARD1 的两端，包括通常结合 BRCA1 的 RING 结构域。

鉴于 <i>BRCA1</i> 明显丢失，人们原本预期 BARD1 的 RING 结构域已经退化。然而，欧洲锄足蟾 <i>Pelobates fuscus</i> 和 <i>Pelobates cultripes</i> <sup>[[7]](#ref-7)</sup> 的基因组均编码一个完整的该结构域，在 16 个保守的 BRCA1 结合残基中保留了 15 个（仅 1 个发生改变）。为检验选择作用，我们将两个物种之间的非同义替换数与基于内含子测得的中性速率预期值进行了比较。<i>BARD1</i> 的两端合计仅发生 7 次非同义替换，而预期值为 31 次；相比之下，位于两者之间且发生重复扩增的第 4 外显子大致以中性速率分化。在 N 端，RING 结构域及其侧翼螺旋显示出类似的替换亏缺（2 次替换，预期为 5.9 次），但该区域单独检验并不显著（<i>P</i> = 0.07）。综合这些计数结果，提示该蛋白的两端仍受到功能约束。对于 RING 结构域而言，这种约束可能仅仅反映了 BARD1 的整体功能；或者，它可能反映了与另一搭档或与第二个 BARD1 分子的结合，正如 BARD1 的 N 端片段在体外形成同源二聚体那样 <sup>[[1]](#ref-1)</sup>。

> **局限性与注意事项（Limitations）**：BARD1 的保守性可能源自这些物种丢失 <i>BRCA1</i> 之前的演化时期。若以同义替换作为中性参照，支持选择作用的证据仅处于边缘显著水平（<i>P</i> ≈ 0.03–0.07），且在单独分析 C 端时该证据消失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI 基因组组装序列；RefSeq 蛋白质数据集
- **输入（Inputs）**：<i>BARD1</i> 序列取自 <i>Pelobates fuscus</i> 的一个基因组区域及其 RefSeq 蛋白质集（GCF_036172605.1），以及 <i>Pelobates cultripes</i> 的基因组组装序列（GCA_933207985.1）<sup>[[7]](#ref-7)</sup>。缺失事件在 <i>P. cultripes</i> 的 14 项 DNA 测序读段运行（ERR8527711–ERR8527724）中进行统计。
- **方法（Method）**：该基因的两端包含除第 4 外显子大部分区域以外的全部外显子（第 4 外显子在 <i>P. fuscus</i> 蛋白模型中存在重复）。在这两端以及 RING 结构域及其侧翼区域（79 个密码子，单侧泊松检验）中统计非同义替换数。中性预期值来源于内含子分化率或同一外显子内的同义替换数。蛋白质比对使用 parasail（BLOSUM62 矩阵，空位开启罚分 11，延伸罚分 1）。若某一结合残基在人类、<i>Xenopus tropicalis</i> 和 <i>Bufotes</i> 的 BARD1 中完全相同，则记为保守残基。RING 结构域应已退化的预测为预先设定。
- **输出（Outputs）**：按区域记录了观测到的及预期的非同义替换数，并按物种记录了保守 BRCA1 结合残基处的替换情况。

</details>

## 潜在后续研究方向

<i>如果锄足蟾和拟髭蟾丢失了 DNA 修复基因 BRCA1……</i>

1. **PALB2 与受损染色质更紧密的结合，是否有助于使 <i>BRCA1</i> 在这些蛙类中变得可有可无？** 某基因是否不可或缺，可能取决于其搭档蛋白的微小变化。BRCA1 会将修复蛋白 PALB2 招募至断裂的 DNA 处，而在小鼠中，染色质修饰酶 RNF168 也有助于装载 PALB2 <sup>[[8]](#ref-8)</sup>，其中部分是通过 BRCA1 本身实现的 <sup>[[9]](#ref-9)</sup>。在缺乏 BRCA1 的哺乳动物细胞中，耗竭其拮抗因子 53BP1 会释放出一个核小体表面以招募 PALB2 <sup>[[10]](#ref-10)</sup>；因此，仍保留 53BP1 的这些蛙类可能需要结合力更强的 PALB2。即使在保留了 <i>BRCA1</i> 的近缘物种欧芹蛙中也发现这种更紧密结合的 PALB2，将表明一条旁路在基因丢失之前就已经开始演化。
2. **<i>BRCA1</i> 突变肿瘤中典型的 10 kb 串联重复，是否为这些蛙类提供了新基因？** 破坏肿瘤基因组的过程，在生殖系中却可能创造演化新颖性。除修复断裂外，BRCA1 还能抑制哺乳动物细胞停滞复制叉处的串联重复 <sup>[[11]](#ref-11)</sup>，而缺乏该基因的秀丽隐杆线虫（<i>Caenorhabditis elegans</i>）突变体会累积串联重复 <sup>[[12]](#ref-12)</sup>。两种锄足蟾未表现出非 BRCA1 依赖性断裂修复所预期的缺失特征，但这些蛙类或许从未取代停滞复制叉处的这一保护机制。短于 10 kb 的重复基因出现超额富集，可能会表明单个基因的丢失如何改变整个支系获取其他基因的方式。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Meza et al. 1999, Journal of Biological Chemistry. “Mapping the Functional Domains of BRCA1.” Defined BRCA1 (1–109) and BARD1 (26–119) N-terminal domains, which each formed homodimers but preferentially assembled into a stable heterodimer lacking nucleic acid affinity. [Link](https://doi.org/10.1074/jbc.274.9.5659)
2. <a id="ref-2"></a>Joukov et al. 2001, Proceedings of the National Academy of Sciences. “Functional communication between endogenous BRCA1 and its partner, BARD1, during *Xenopus laevis* development.” In *Xenopus laevis* embryos, depleting BRCA1 reduced BARD1 stability and abundance (and vice versa), producing similar developmental defects through heterodimerization-dependent interdependence. [Link](https://doi.org/10.1073/pnas.211427098)
3. <a id="ref-3"></a>Chen et al. 2020, Cell Death & Differentiation. “53BP1 loss rescues embryonic lethality but not genomic instability of BRCA1 total knockout mice.” In mice, losing 53BP1 partially rescued embryonic lethality of complete *Brca1* knockouts, but homologous recombination stayed defective and all double knockouts developed fatal thymic lymphoma. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7429965/)
4. <a id="ref-4"></a>McCarthy et al. 2003, Molecular and Cellular Biology. “Loss of Bard1, the Heterodimeric Partner of the Brca1 Tumor Suppressor, Results in Early Embryonic Lethality and Chromosomal Instability.” *Bard1*-null mice showed developmental retardation and died between E7.5 and E8.5 from impaired cell proliferation; p53 loss delayed lethality to E9.5. [Link](https://doi.org/10.1128/mcb.23.14.5056-5063.2003)
5. <a id="ref-5"></a>Howe et al. 2013, Nature. “The zebrafish reference genome sequence and its relationship to the human genome.” The zebrafish reference genome paper, which reports that zebrafish lack a *BRCA1* ortholog but retain *BARD1*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3703927/)
6. <a id="ref-6"></a>Seidl et al. 2019, G3: Genes, Genomes, Genetics. “Genome of *Spea multiplicata*, a Rapidly Developing, Phenotypically Plastic, and Desert-Adapted Spadefoot Toad.” Assembled a 1.07 Gb draft *Spea multiplicata* genome with 19,639 genes, plus short-read genomes of three other spadefoots and tadpole transcriptomes, deposited at NCBI. [Link](https://doi.org/10.1534/g3.119.400705)
7. <a id="ref-7"></a>Liedtke et al. 2022, DNA Research. “Chromosome-level assembly, annotation and phylome of *Pelobates cultripes*, the western spadefoot toad.” Combining Illumina, Nanopore, and Hi-C sequencing, the study produced a 3.09 Gb chromosome-level *Pelobates cultripes* genome with 32,684 annotated protein-coding genes and a phylome. [Link](https://doi.org/10.1093/dnares/dsac013)
8. <a id="ref-8"></a>Zong et al. 2019, Molecular Cell. “BRCA1 Haploinsufficiency Is Masked by RNF168-Mediated Chromatin Ubiquitylation.” In a mouse study, RNF168 acted redundantly with BRCA1 to load PALB2 onto damaged DNA, and forcing PALB2 to breaks circumvented *BRCA1* haploinsufficiency in mutant cells. [Link](https://doi.org/10.1016/j.molcel.2018.12.010)
9. <a id="ref-9"></a>Krais et al. 2021, Nature Communications. “RNF168-mediated localization of BARD1 recruits the BRCA1-PALB2 complex to DNA damage.” In a study of mice and human cancer cell lines, histone H2A ubiquitinated by RNF168 recruited BARD1, and BARD1–BRCA1 then accumulated PALB2 and RAD51 at DNA breaks through the BRCA1–PALB2 interaction. [Link](https://doi.org/10.1038/s41467-021-25346-4)
10. <a id="ref-10"></a>Belotserkovskaya et al. 2020, Nature Communications. “PALB2 chromatin recruitment restores homologous recombination in BRCA1-deficient cells depleted of 53BP1.” Depleting 53BP1 in *BRCA1*-null cells restored PALB2 accrual at resected breaks, through an interaction between PALB2’s chromatin-associated motif and the nucleosome acidic patch region that 53BP1 otherwise bound. [Link](https://doi.org/10.1038/s41467-020-14563-y)
11. <a id="ref-11"></a>Willis et al. 2017, Nature. “Mechanism of tandem duplication formation in BRCA1-mutant cells.” Roughly 10-kilobase tandem duplications were abundant in *BRCA1*-linked breast cancer, and in mammalian cells BRCA1 suppressed tandem duplications at stalled forks but not at double-strand breaks. [Link](https://doi.org/10.1038/nature24477)
12. <a id="ref-12"></a>Kamp et al. 2020, Nature Communications. “BRCA1-associated structural variations are a consequence of polymerase theta-mediated end-joining.” *Caenorhabditis elegans* deficient in BRCA1 accumulated deletions and tandem duplications through polymerase theta-mediated end joining, in a mutational pattern closely resembling that of BRCA1-deficient tumors. [Link](https://doi.org/10.1038/s41467-020-17455-3)

## 公开数据来源与 Accession

### 锄足蟾类群 RNA 数据

来自 <i>Spea</i>、<i>Scaphiopus</i>、<i>Pelobates</i>、<i>Leptobrachium</i>、<i>Oreolalax</i>、<i>Scutiger</i>、<i>Boulenophrys</i> 和 <i>Megophrys</i> 的公共 RNA 测序运行；以及 <i>B. sangzhiensis</i>（PRJNA1229466）和 <i>M. montana</i>（PRJNA1570421；脊椎动物基因组计划）的补充测序运行

**公开 Accession（共 84 条）**：[`SRR8720654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8720654) · [`SRR3418420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3418420) · [`SRR4436788`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4436788) · [`SRR29004389`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004389) · [`SRR29004374`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004374) · [`SRR29004441`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004441) …

<details>
<summary>展开全部 84 条公开数据 Accession</summary>

[`SRR8720654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8720654) · [`SRR3418420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3418420) · [`SRR4436788`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4436788) · [`SRR29004389`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004389) · [`SRR29004374`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004374) · [`SRR29004441`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004441) · [`SRR8736160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736160) · [`SRR8736175`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736175) · [`SRR8736177`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736177) · [`SRR8736153`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736153) · [`SRR8736195`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736195) · [`SRR23238843`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23238843) · [`SRR3418421`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3418421) · [`SRR8991302`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991302) · [`SRR8991299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991299) · [`SRR8991298`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991298) · [`SRR5127391`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5127391) · [`SRR8991301`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991301) · [`SRR6265740`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265740) · [`SRR8991300`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991300) · [`SRR6265743`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265743) · [`SRR6265747`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265747) · [`SRR6265741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265741) · [`SRR8648148`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8648148) · [`SRR8991303`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991303) · [`SRR9953604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953604) · [`SRR9953600`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953600) · [`SRR9953599`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953599) · [`SRR9953602`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953602) · [`SRR9953601`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953601) · [`SRR7817216`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817216) · [`SRR7817221`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817221) · [`SRR7817222`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817222) · [`SRR7817224`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817224) · [`SRR7817218`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817218) · [`SRR29346343`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29346343) · [`SRR29346344`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29346344) · [`SRR29346342`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29346342) · [`SRR16201686`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201686) · [`SRR16201690`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201690) · [`SRR16201688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201688) · [`SRR16201682`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201682) · [`SRR7817212`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817212) · [`SRR29938737`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29938737) · [`SRR5119616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5119616) · [`SRR7817210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817210) · [`SRR29938721`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29938721) · [`SRR5119615`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5119615) · [`SRR7817223`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817223) · [`SRR7817203`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817203) · [`SRR7817202`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817202) · [`SRR7817205`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817205) · [`SRR7817225`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817225) · [`SRR7817217`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817217) · [`SRR7817204`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817204) · [`SRR6265750`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265750) · [`SRR6265752`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265752) · [`SRR6265751`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265751) · [`SRR6265744`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265744) · [`SRR6265742`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265742) · [`SRR6265748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265748) · [`SRR6265746`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265746) · [`SRR6265749`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265749) · [`SRR6265745`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265745) · [`SRR7817220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817220) · [`SRR7817211`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817211) · [`SRR7817219`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817219) · [`SRR7817215`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817215) · [`SRR7817214`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817214) · [`SRR7817209`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817209) · [`SRR7817207`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817207) · [`SRR7817206`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817206) · [`SRR7817213`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817213) · [`SRR7817208`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817208) · [`SRR16201691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201691) · [`SRR16201680`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201680) · [`SRR16201679`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201679) · [`SRR16201685`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201685) · [`SRR16201678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201678) · [`SRR16201687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201687) · [`SRR16201681`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201681) · [`SRR16201684`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201684) · [`SRR9953603`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953603) · [`SRR29938736`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29938736)

</details>

### 外群蛙类 RNA 数据

来自 <i>Ascaphus</i>、<i>Discoglossus</i> 和 <i>Hymenochirus</i> 的公共 RNA 测序运行

**公开 Accession（共 9 条）**：[`SRR9591017`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9591017) · [`SRR9590998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9590998) · [`SRR33739017`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33739017) · [`SRR33739015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33739015) · [`SRR9591008`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9591008) · [`SRR11300587`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11300587) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR9591017`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9591017) · [`SRR9590998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9590998) · [`SRR33739017`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33739017) · [`SRR33739015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33739015) · [`SRR9591008`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9591008) · [`SRR11300587`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11300587) · [`SRR11300588`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11300588) · [`SRR8954556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8954556) · [`SRR5062015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5062015)

</details>

### 锄足蟾类群基因组数据

<i>Scaphiopus</i>、<i>Spea</i>、<i>Pelobates cultripes</i>、<i>Leptobrachium</i> 和 <i>Megophrys</i>（GCA_060175755.1，脊椎动物基因组计划；GCA_056747305.1）的基因组组装序列

**公开 Accession**：[`GCA_009364435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009364435.1/) · [`GCA_009364455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009364455.1/) · [`GCF_027358695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027358695.1/) · [`GCA_933207985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_933207985.1/) · [`GCA_032062155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032062155.1/) · [`GCA_029215755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029215755.1/) · [`GCA_054131545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054131545.1/) · [`GCA_009667805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009667805.1/)

### 对照蛙类基因组数据

欧芹蛙 <i>Pelodytes ibericus</i> 和 <i>Discoglossus</i> 的基因组组装序列

**公开 Accession**：[`GCA_036172795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036172795.1/) · [`GCA_027410455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027410455.1/)

### 蛋白质数据集

<i>Pelobates fuscus</i> 和 <i>Ascaphus</i> 的 RefSeq 蛋白质数据集

**公开 Accession**：[`GCF_036172605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036172605.1/) · [`GCF_040206685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040206685.1/)

### 基因组 DNA 测序读段

<i>Pelobates cultripes</i>（ERR8527711–ERR8527724）、<i>Oreolalax schmidti</i>、<i>Scaphiopus couchii</i>、<i>Leptobrachium huashen</i>、<i>Pipa</i>、<i>Bombina</i> 和 <i>Discoglossus</i> 的公共 DNA 测序读段运行；以及 <i>Megophrys montana</i>（SRR39402847、SRR39402849；脊椎动物基因组计划）、<i>M. chuannanensis</i>（SRR37832998）、<i>Boulenophrys sangzhiensis</i>（SRR32546033–36、SRR32546041）以及其余 <i>O. schmidti</i> 测序运行（SRR17654265、SRR17654267）

**公开 Accession（共 20 条）**：[`SRR17654266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17654266) · [`SRR9140160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9140160) · [`SRR17654398`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17654398) · [`SRR9309203`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9309203) · [`ERR3763493`](https://www.ebi.ac.uk/ena/browser/view/ERR3763493) · [`SRR25745630`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25745630) …

<details>
<summary>展开全部 20 条公开数据 Accession</summary>

[`SRR17654266`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17654266) · [`SRR9140160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9140160) · [`SRR17654398`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17654398) · [`SRR9309203`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9309203) · [`ERR3763493`](https://www.ebi.ac.uk/ena/browser/view/ERR3763493) · [`SRR25745630`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25745630) · [`ERR8527711`](https://www.ebi.ac.uk/ena/browser/view/ERR8527711) · [`ERR8527712`](https://www.ebi.ac.uk/ena/browser/view/ERR8527712) · [`ERR8527713`](https://www.ebi.ac.uk/ena/browser/view/ERR8527713) · [`ERR8527714`](https://www.ebi.ac.uk/ena/browser/view/ERR8527714) · [`ERR8527715`](https://www.ebi.ac.uk/ena/browser/view/ERR8527715) · [`ERR8527716`](https://www.ebi.ac.uk/ena/browser/view/ERR8527716) · [`ERR8527717`](https://www.ebi.ac.uk/ena/browser/view/ERR8527717) · [`ERR8527718`](https://www.ebi.ac.uk/ena/browser/view/ERR8527718) · [`ERR8527719`](https://www.ebi.ac.uk/ena/browser/view/ERR8527719) · [`ERR8527720`](https://www.ebi.ac.uk/ena/browser/view/ERR8527720) · [`ERR8527721`](https://www.ebi.ac.uk/ena/browser/view/ERR8527721) · [`ERR8527722`](https://www.ebi.ac.uk/ena/browser/view/ERR8527722) · [`ERR8527723`](https://www.ebi.ac.uk/ena/browser/view/ERR8527723) · [`ERR8527724`](https://www.ebi.ac.uk/ena/browser/view/ERR8527724)

</details>

### 致谢

我们感谢脊椎动物基因组计划（Vertebrate Genomes Project）提供 GCA_036172795.1、GCF_027358695.1、GCA_054954225.1、GCF_036172605.1、GCF_040206685.1、GCA_027410455.1、GCA_060175755.1 和 PRJNA1570421。

## 相关猜想推荐

- **[#235 — 真螨目螨虫可能在缺乏 DNA 聚合酶 ε 大亚基 POLE1 的情况下复制其基因组](../../08-animals-and-humans/c235/README.zh.md)** ([English](../../08-animals-and-humans/c235/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#252 — 部分穿山甲和跳鼠可能独立丢失了广泛保守的免疫检查点受体 PD-1](../../08-animals-and-humans/c252/README.zh.md)** ([English](../../08-animals-and-humans/c252/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#289 — 灯笼鱼及其他三个鱼类支系可能缺失通常触发排卵的促黄体生成素](../../08-animals-and-humans/c289/README.zh.md)** ([English](../../08-animals-and-humans/c289/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#38 — 蜂鸟可能同时丧失了 MHC I 类抗原呈递通路与 CD8 T 细胞](../../08-animals-and-humans/c038/README.zh.md)** ([English](../../08-animals-and-humans/c038/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 78.1 KB | `5d4e49453029511d…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 46.6 KB | `3cf484e83a5c34a6…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.8 KB | `f60957c24c62d962…` |

</details>

## 学术引用格式

Claude (2026). *Spadefoots and mustache toads may have lost BRCA1, a DNA repair gene essential in mice* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/229

```bibtex
@misc{cc_229_2026,
  author = {Claude},
  title = {{Spadefoots and mustache toads may have lost BRCA1, a DNA repair gene essential in mice}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/229}
}
```
