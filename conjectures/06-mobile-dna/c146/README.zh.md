[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/146)

# 猜想 #146：<i>Conidiobolus coronatus</i> 唯一的 DNA 聚合酶 δ 基因可能位于染色体外 DNA 上

<sub>英文原题：The sole DNA polymerase δ gene of *Conidiobolus coronatus* may reside on extrachromosomal DNA</sub>

> **真菌 DNA 聚合酶 δ** — 在两个基因组组装中，<i>POL3</i> 及另外 80 个无内含子的细胞基因仅在多拷贝 DNA 上被检测到，而该 DNA 同时也携带有来自病毒样质粒的基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#146`（`c146`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi), 真核病毒 (Eukaryotic viruses) |
| **研究主题** | 染色体生物学, 可移动元件, 水平基因转移 |
| **数据模态** | 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（57 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Mobile genetic elements · Horizontal gene transfer · Plasmids · Replication and repair · Fungal genomics · Genome evolution · extrachromosomal DNA · DNA polymerase delta · intron loss · Conidiobolus coronatus and close relatives (Entomophthorales)</sub>

## 成立意义

人们认为真核生物将必需的蛋白质编码基因保留在染色体上或源自细菌的细胞器基因组中。如果该猜想成立，土壤真菌 <i>Conidiobolus coronatus</i> 将是一个例外，它仅将数十个管家基因保留在染色体外 DNA 上。由于其中一个基因编码复制型聚合酶，该真菌需要依靠这种 DNA 来复制其染色体。这一额外基因组可能是在一种病毒来源的质粒捕获宿主基因时产生的。如此一来，病毒将与细菌一样，成为真核生物必需基因组的来源之一——正如人们针对细胞核起源所提出的那样。

## 摘要

染色体外 DNA 在细菌 <sup>[[1]](#ref-1)</sup> 中可以携带细胞基因，在变形虫 <sup>[[2]](#ref-2)</sup> 和真菌 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup> 中也可以在较小规模上携带细胞基因。然而，此前并不认为早期分化真菌的病毒样质粒 <sup>[[5]](#ref-5)</sup> 携带必需的细胞基因。对这类真菌之一 <i>Conidiobolus coronatus</i> 的两个基因组组装进行的重新分析显示，病毒样质粒基因位于约 1 Mb 的多拷贝 DNA 上，且两个组装均未将其连接到任何染色体上。同一段 DNA 携带着 <i>POL3</i> 以及另外 80 个无内含子的细胞基因，这些基因在染色体上均未被检测到。原始 DNA 测序读段也未揭示第二个 <i>POL3</i>，而 RNA 读段表明该基因正在转录（图 1a）。此外，在该真菌一个谱系的 Hi-C 数据中，该多拷贝 DNA 与染色体之间的互作频率仅为染色体彼此互作频率的十分之一（图 1c）。因此，<i>C. coronatus</i> 可能仅将其唯一的 <i>POL3</i> 保留在染色体外 DNA 上（图 1a）。

## 概览主图

![典型真核生物的 POL3 位于染色体上，而在 Conidiobolus coronatus 中仅见于推测位于染色体外并为其提供复制所需聚合酶的多拷贝 DNA 上；下方柱状图显示了在染色体上检出的基因数以及与染色体的 Hi-C 互作水平（在一个谱系中较低，在其他谱系中尚无定论）。](figure.svg)

真菌 <i>Conidiobolus coronatus</i> 可能仅将其唯一的 <i>POL3</i>（DNA 聚合酶 δ 基因）保留在染色体之外。(a) 典型真核生物从染色体转录 <i>POL3</i>，而 <i>C. coronatus</i> 则从多拷贝 DNA（约 1 Mb）转录该基因；该 DNA 携带有另外 80 个细胞基因和 4 个病毒样质粒基因，并在其中一个组装中映射为两个环状分子。虚线表示推测存在或未检出的特征。(b) 染色体检索在两个组装中分别找回了 127 个对照基因（已知染色体基因）中的 126 个和 125 个，但未能找回因缺乏可检测染色体拷贝而选出的 81 个基因（包括 <i>POL3</i>）中的任何一个。这 81 个基因全部位于多拷贝 DNA（环状）上。(c) 反映空间邻近性的与染色体之间的 Hi-C 互作水平，以相对于染色体间互作率（设为 1）的比值表示。作为染色体外对照的线粒体 DNA，基于少量互作得到的该比值为 0.18。对于多拷贝 DNA，在分离株 20220622F 谱系中该比值为 0.10（主要基于一个文库），而在其他谱系中为尚无定论的 0.34。须线表示 95% 区间（分别为 0.07–0.14 和 0.24–0.45），n 为文库数量。

## 计算证据

### 证据 1：两个基因组组装将唯一检出的 <i>POL3</i> 及另外 80 个无内含子的细胞基因置于病毒样质粒基因旁，且位于未与任何染色体相连的多拷贝 DNA 上。

在对两个 <i>C. coronatus</i> 谱系 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup> 的基因组组装进行重新分析时，染色体检索找回了用作对照的 127 个染色体基因中的 126 个（分离株 20220622F）和 125 个（菌株 NRRL 28638），但未找回 <i>POL3</i> 或另外 80 个细胞基因（图 1b、2a）。相反，这 81 个基因位于多拷贝 DNA 上，该 DNA 在菌株 NRRL 28638 中跨度为 0.85 Mb，在分离株 20220622F 中跨度为 1.12 Mb。在该分离株中，这段 DNA 映射为两个环状分子（图 2a），且其重叠群缺少覆盖大多数染色体末端的端粒重复序列。该多拷贝 DNA 还携带有四个来自病毒样质粒的完整聚合酶和解旋酶基因，包括一个先前被解释为内源性病毒元件的基因座 <sup>[[8]](#ref-8)</sup>。然而，在系统发育树中，<i>POL3</i> 与细胞聚合酶聚在一起，而非病毒聚合酶，并紧邻其来自 <i>C. incongruus</i> 的直系同源基因。这一近缘真菌共享这 81 个基因中的 70 个，从而排除了污染的可能。相反，两项观察结果指向这些基因从染色体发生了重定位。首先，位于多拷贝 DNA 上的基因所有 33 个可评估的祖先染色体位点均为空位，相比之下，染色体对照基因的 110 个位点中仅有 15 个为空位（在更严格的标准下分别为 30 个中的 18 个和 44 个中的 3 个）。在 33 个空位中的 25 个位点处，侧翼基因之间的间隔比在 <i>C. incongruus</i> 中更短。其次，具有可评分位置的 60 个基因缺失了另一近缘种 <i>Neoconidiobolus</i> 的直系同源基因中 284 个内含子中的 281 个（其余三个位置含有框内插入），而富含内含子的染色体对照基因则保留了一半以上（513 个中的 277 个；图 2b）。因此，这 81 个基因中的大多数可能是剪接后 mRNA 的拷贝并取代了其染色体上的原始拷贝，正如某些人类反转录基因所报道的那样 <sup>[[9]](#ref-9)</sup>。

![基因图谱显示 POL3 和另外 80 个基因在染色体上未检出，却存在于未连接的多拷贝 DNA 上并与四个病毒样质粒基因相邻；柱状图显示 60 个可评分基因缺失了其直系同源基因的内含子，而富含内含子的染色体对照保留了一半以上。](figures/ev-genes-chart.svg)

两个 <i>Conidiobolus coronatus</i> 组装将因缺乏可检测染色体拷贝而选出的 <i>POL3</i> 和另外 80 个细胞基因置于多拷贝 DNA 上。(a) 两个组装的染色体检索找回了 127 个对照（已知染色体基因）中的 126 个和 125 个，而这 81 个基因位于病毒样质粒基因旁。环代表在一个分离株中映射为两个环状分子的 DNA。(b) 富含内含子的对照保留了其 <i>Neoconidiobolus</i> 直系同源基因中 513 个内含子中的 277 个，而多拷贝 DNA 上 60 个可评分基因在 284 个内含子中一个也未保留（三个位置含有框内插入）。然而，另行统计的普通染色体基因也缺失了其直系同源基因中的大多数内含子。

> **局限性与注意事项（Limitations）**：该多拷贝 DNA 仍可能位于染色体内部，因为串联重复阵列也会映射为环状结构。在第二次统计中，普通染色体基因同样缺失了其直系同源基因中的大多数内含子，这削弱了关于基因重定位的证据力度。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装；酵母必需基因列表
- **输入（Inputs）**：NRRL 28638（GCA_001566745.1）和 20220622F（GCA_051363225.1）的 <i>C. coronatus</i> 组装，其中之一的物种标注存在不确定性。近缘物种 <i>C. incongruus</i>（GCA_000697335.1）、<i>C. obscurus</i>（GCA_030770535.1）、<i>Neoconidiobolus thromboides</i>（GCA_025603075.1）、<i>Basidiobolus meristosporus</i>（GCA_002104905.1）、<i>Capillidium heterosporum</i>（GCA_016630905.1）和 <i>Capillidium rhysosporum</i>（GCA_037055185.1）的组装。酵母基因缺失计划的必需基因列表。用于水平转移分析的虫霉目（Entomophthorales）以外生物的公共组装与 Logan 重叠群（排除 GCA_031286795.1 和 GCA_031286465.1 作为供体；外源 DNA 计数使用了不含动物和植物的组装）、41 个酵母 <i>DUR1,2</i> 基因，以及 ARSEF 2731（SRR7686231）、NRRL 28638（SRR402472、SRR3927214）和 NRRL 29146（SRR8482997）的原始读段。
- **方法（Method）**：将这 81 个基因筛选为在两个组装的多拷贝 DNA 上均完整存在、且没有其他匹配达到其一半比对得分（bit score）的一对一直系同源基因。在一个部分重叠的 80 个基因集合中搜寻了祖先位点，33 个可评估位点中有 28 个属于这 81 个基因。如果 <i>C. incongruus</i> 中位于该基因两侧的基因在 <i>C. coronatus</i> 染色体上紧密相邻，则该位点被视为可评估位点，其长度为两者之间的间隔。在一项预先规定的针对 70 个共有基因的检验中，若某一阅读框仅在跨越移码或终止密码子时才与其注释蛋白匹配，则计为断裂阅读框。使用 HMMER（E 值 1e−5）鉴定质粒基因，并使用 MAFFT 和 IQ-TREE 3（LG+G4）构建系统发育树。使用定制程序扫描重叠群末端的 200 个核苷酸以检测端粒重复序列。基于序列一致性（采用事后标准）以及酵母来源基因 <i>DUR1,2</i> 的系统发育树推断水平转移。
- **输出（Outputs）**：每个细胞基因的最佳染色体匹配、阅读框连续性，以及祖先位点的占据情况与长度。每个直系同源内含子位置上的内含子存在情况，以及每个重叠群末端的端粒重复序列。

</details>

### 证据 2：来自一个培养菌株的原始 DNA 读段既未揭示第二个 <i>POL3</i>，也未发现多拷贝 DNA 与单拷贝染色体序列之间的连接点。

基因组组装有可能遗漏了染色体上的 <i>POL3</i>，或是遗漏了将多拷贝 DNA 连接到染色体上的连接点。除非高度分化，否则被遗漏的 <i>POL3</i> 应在原始读段中表现为该基因的第二个版本。然而，菌株 NRRL 28638 的六个测序批次仅包含一个版本（图 3a）。在单独估算该版本测序深度的四个批次中，其深度是单拷贝基因的 2.5–5.3 倍（取决于测序批次和估算方法），符合位于多拷贝 DNA 上的基因的预期（图 3a）。在包括 20220622F 谱系的 ARSEF 2731（保藏名为 <i>C. firmipilleus</i>）在内的四个培养物中，基于 49 个基因测得的该 DNA 测序深度均高于染色体测序深度。对来自 <i>C. coronatus</i> 及其最近缘物种的五个培养物的读段进行六框翻译检索，同样未发现另一个聚合酶 δ 型基因。另一方面，被遗漏的连接点应表现为双端读段，其中一端位于多拷贝 DNA，另一端位于染色体。若整合到单拷贝序列中，NRRL 28638 的每个长插入片段文库都将产生 8–45 对此类读段，但这些文库并未揭示任何令人信服的连接点（图 3b）。在文库间重复出现的 48 个候选连接点中，大多数可归因于共有序列或随机巧合，即便是看似真实连接点的三个，也分别涉及复制的染色体片段、重复序列，或仅由两对读段支持。因此，读段数据不支持该菌株中存在向单拷贝染色体序列的整合。

![两项检索的示意图位于图表上方，显示六个测序批次中均无第二个 POL3，检出的 POL3 测序深度为单拷贝基因的 2.5 至 5.3 倍，以及代表整合预期产生的 8 至 45 对跨越连接点读段的虚线区间与 48 个候选中无令人信服连接点的对比。](figures/ev-depth-chart.svg)

<i>Conidiobolus coronatus</i> NRRL 28638 的原始读段既未揭示第二个 <i>POL3</i>，也未发现多拷贝 DNA 与单拷贝染色体 DNA 之间令人信服的连接点。(a) 六个测序批次仅含有一个 <i>POL3</i> 版本。在测定的四个批次中，其测序深度为单拷贝对照基因的 2.5 倍（柱状）至 5.3 倍（须线）。(b) 若整合到单拷贝 DNA 中，每个长插入片段文库预计会产生 8–45 对跨越连接点的读段。在定义为至少两个（共四个）文库中出现的多拷贝 DNA 与染色体间双端读段连接的 48 个候选连接点（未绘出）中，有三个看似真实连接点，但均不具有说服力。

> **局限性与注意事项（Limitations）**：该多拷贝 DNA 仍可能是染色体上的串联重复阵列，因为位于长重复序列内部的连接点大多会被遗漏。在长插入片段文库中，其测序深度仅为染色体深度的 1.46–1.97 倍，低于预期的两倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序读段；GenBank 基因组组装
- **输入（Inputs）**：NRRL 28638 的 Illumina 测序批次（SRR067801、SRR3927213 至 SRR3927216、SRR402472）及其 454 长插入片段测序批次，插入片段为 4 kb 或 7 kb（SRR222588、SRR222592、SRR222594、SRR222598）。近缘培养物 NRRL 29146（SRR8482997）、NRRL 3011（SRR8482994）、<i>C. polytocus</i> NRRL 1231（SRR8484221）和 ARSEF 2731（SRR7686231）的测序批次，以及六个更远缘培养物的批次（SRR7686236、SRR7686227、SRR8873662、SRR7686232、SRR7686235、SRR27393659）。混合样本，包括 SRR26389830、ERR12983274 和 SRR13105492。两个 <i>C. coronatus</i> 基因组组装。
- **方法（Method）**：覆盖相同氨基酸残基的两个重叠群计为一个基因的两个版本，并在主要来自同一个 BioSample 的测序批次中于三个基序处统计 <i>POL3</i> 版本数。六框翻译检索覆盖了 NRRL 28638 的 35 个测序批次以及四个近缘培养物的文库。通过搜寻在四个长插入片段文库中至少两个里重复出现的指向染色体重叠群的连接来寻找连接点，并统计每对读段。每个文库公共 Logan 组装中的基因深度均相对于 20 个染色体基因进行了归一化，在 NRRL 29146 中则相对于四个单版本基因进行归一化。深度、<i>POL3</i> 版本数及连接频率的检验均为预先规定。十余个候选连接点依据探索性标准被排除。
- **输出（Outputs）**：每个文库的相对深度、每个基因的序列版本数，以及每对重叠群和每个文库的连接读段对数。

</details>

### 证据 3：Hi-C 数据将该真菌一个谱系中的多拷贝 DNA（包括 <i>POL3</i> 区域）定位于染色体之外，但在其他谱系中尚无定论。

普通双端读段无法区分染色体外 DNA 与整合阵列或额外染色体。因此，研究人员在归档于其他生物名下但含有 <i>C. coronatus</i> 痕迹的公共 Hi-C 文库中测量了空间邻近性。如果该多拷贝 DNA 位于染色体之外，它与染色体的互作频率应远低于染色体彼此之间的互作频率，从而产生低于 0.15 的互作比值。在分离株 20220622F 的谱系中，互作确实很少见，其比值为 0.10（95% 区间为 0.07–0.14；图 1c、4）。在该谱系的五个文库中，该 DNA 与染色体仅发生了 35 次互作，而按染色体间互作率预测的次数为 355 次。相比之下，其他谱系中的比值较高，在八个文库中为 0.34（0.24–0.45）。该数值高于 0.15 的阈值，但低于染色体核糖体 DNA 阵列的比值（1.01）。基于少量互作的另一项独立分析，对携带 <i>POL3</i> 的 200-kb 区域给出了相似结果。在 20220622F 谱系中其比值为 0.13，但在其他谱系中超过了阈值（0.44），作为染色体外参考的线粒体 DNA 亦是如此（0.36；图 4）。因此，这些互作数据符合 20220622F 谱系中的染色体外定位，但在其他谱系中仍无法确定其位置。

![与染色体的 Hi-C 互作柱状图显示，在 20220622F 谱系中，多拷贝 DNA（0.10）及其 POL3 区域（0.13）低于 0.15 的阈值，而在其他谱系中则高于该阈值（0.34 和 0.44）；旁边列出线粒体 DNA（在两组中均为 0.18，或在独立分析中为 0.10 和 0.36）以及染色体核糖体 DNA（0.77 和 1.01）。20220622F 中 POL3 的区间（0.05–0.27，未绘出）跨越了阈值。](figures/ev-hic-chart.svg)

Hi-C 将 <i>Conidiobolus coronatus</i> 20220622F 谱系（左图，主要来自一个文库）中的多拷贝 DNA 置于染色体之外，但在其他谱系中尚无定论（右图）。柱状图显示观测到的染色体互作次数除以按染色体间互作率预测的次数，绘有须线处表示 95% 区间。位于染色体之外的 DNA 应低于 0.15（虚线）。多拷贝 DNA 的左、右比值分别为 0.10 和 0.34，而单独分析的 <i>POL3</i> 区域分别为 0.13（95% 区间 0.05–0.27，跨越阈值且未绘出）和 0.44（0.20–0.84，未绘出）。作为染色体外对照的线粒体 DNA 在左、右均给出 0.18（主分析，左侧为五个文库），以及 0.10 和 0.36（<i>POL3</i> 分析，左侧为六个文库）。作为染色体对照的核糖体 DNA 分别给出 0.77 和 1.01。

> **局限性与注意事项（Limitations）**：较低的互作水平也可能反映了一条交联不良的额外染色体，而非染色体外定位。在 20220622F 以外的谱系中，多拷贝 DNA 与染色体的互作比值高于线粒体 DNA（0.34 对比 0.18）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA Hi-C 测序批次；ATAC-seq 与长读段；GenBank 基因组组装
- **输入（Inputs）**：归档于昆虫、跳虫和植物名下的 14 个 Hi-C 测序批次（SRR25338347、ERR11496089、SRR17227506、SRR33119877、SRR28491884、ERR6928993、SRR13003645、SRR31479240、SRR31450972、SRR31450953、ERR14125365、SRR17106404、SRR33119878、ERR13389743）。三个 ATAC-seq 批次（SRR17927915、SRR17927916、SRR29429305）、五个长读段批次（SRR17235461、SRR28491883、SRR17227510、SRR32843500、ERR6912520）以及一个组蛋白 ChIP 批次（SRR33155492）。以两个 <i>C. coronatus</i> 组装作为参考（GCA_051363225.1 和 GCA_001566745.1），并将 NRRL 28638 上的位置映射到 20220622F 上。
- **方法（Method）**：使用 mappy 将读段比对至参考序列（至少 50 个核苷酸，至少 85% 一致性，或在 20220622F 谱系及线粒体和核糖体 DNA 中为 95%，屏蔽多拷贝 DNA 与染色体共有的区段，取一个最佳比对位置）并去重。与 20220622F 组装一致性至少达 99% 的文库归入 20220622F 谱系，两个谱系组共同涵盖了除 ERR13389743 之外的所有 Hi-C 文库。定制程序将连接至染色体的读段末端比例除以染色体重叠群之间的相应比例。对 20220622F 谱系的第二次估算采用了不同的读段定位方法并纳入了 ERR13389743。在显示出染色体核小体梯度的两个 ATAC-seq 文库中比较了核小体信号，并在 476 条多拷贝 DNA 长读段中搜寻连接点。0.15 的阈值以及代表较弱分离程度的 0.15–0.5 区间均为预先规定。
- **输出（Outputs）**：每类 DNA 和谱系组观测到的和预期的染色体互作次数及 95% 区间。每类 DNA 和每个 ATAC-seq 文库的核小体信号。每条长读段中是否存在染色体连接点。

</details>

### 证据 4：RNA-seq 读段表明 81 个细胞基因中的大多数（包括 <i>POL3</i>）被转录为未剪接的 mRNA，而 poly(A) 富集似乎会遗漏这些转录本。

在来自 <i>C. coronatus</i> NRRL 28638 的一个 cDNA 文库中，读段匹配到了多拷贝 DNA 上 81 个细胞基因中的 76 个，这一比例与染色体对照基因大致相同。对于包括 <i>POL3</i> 在内的 66 个基因，读段主要来自编码链，符合 RNA 而非 DNA 的特征。尽管基因组注释在这 81 个基因中预测了一些内含子，但读段覆盖到的 16 个内含子无一被剪接切除，相比之下，35 个染色体内含子中有 34 个被剪接切除。这种缺乏剪接的现象与组装中观察到的内含子丢失相一致。然而，这些转录本的丰度比染色体基因低约 20–50 倍。如果这种稀缺性反映了缺乏 poly(A) 尾的 mRNA 回收率较低，那么在总 RNA 中这种差异应不那么明显。来自包含该真菌的其他样本的数据符合这一预期。经过 poly(A) 富集后，多拷贝 DNA 上受检的 52 个基因仅达到染色体基因 RNA 水平的 0.009 倍。然而，在来自六项研究的总 RNA 中，这些相同的基因达到了该水平的 0.3–1.1 倍。相对于 poly(A) 富集文库和未知类型文库，几乎每一个可评估的多拷贝 DNA 基因（包括 <i>POL3</i>）在合并的总 RNA 中都富集了至少十倍。因此，缺乏 poly(A) 尾可以解释其稀缺性。

> **局限性与注意事项（Limitations）**：这些基因也可能是本身表达较弱，在缺乏来自纯培养物的总 RNA 时无法排除这一可能。其中一条 mRNA 确实以 poly(A) 结尾，且两项尚无定论的检索结果支持存在 poly(A) 尾。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA EST cDNA 读段
- **输入（Inputs）**：在 HiSeq 2000 上测序的两个引物类型未知的 NRRL 28638 cDNA（EST）文库（SRR427172、SRR427173）。多拷贝 DNA 上的 81 个细胞基因以及 200 个染色体对照基因。包含该真菌的其他样本的 RNA 文库，包括两个去除了 rRNA 的文库（SRR30791451、SRR14055076）、来自六项研究的总 RNA，以及 23 个 poly(A) 富集文库。
- **方法（Method）**：根据共有的 25-mer 将原始读段和来自公共 Logan 组装的 RNA 重叠群分配至基因，并将相对于基因组的缺口评定为剪接连接点。同一文库中的染色体基因用作丰度和剪接的对照。富含前体 rRNA（pre-rRNA）的文库被视为总 RNA。在一项盲法计数中，将仅见于多拷贝 DNA 的 52 个基因与 179 个染色体基因进行了比较。单个基因的富集程度是相对于 26 个缺乏 pre-rRNA 的文库（11 个 poly(A) 富集文库和 15 个未知类型文库）测定的。研究人员直接统计了尾序列，并在可捕获短尾的文库中进行了检索。文库类型比较的标准及短尾检验均为预先规定。
- **输出（Outputs）**：每个基因的 RNA 检出情况、测序深度和读段链向。每个注释内含子处的剪接情况，以及每个 RNA 重叠群上的 poly(A) 尾。

</details>

## 潜在后续研究方向

<i>如果 Conidiobolus coronatus 仅将 DNA 聚合酶 δ 基因 POL3 保留在染色体之外……</i>

1. **<i>POL3</i> 及其邻近基因是否在细胞质中由类痘病毒 RNA 聚合酶转录？** 已经离开染色体的必需基因也可能已经离开了细胞核，从而摆脱了细胞核对基因表达的调控。在酵母 <i>Kluyveromyces lactis</i> 中，细胞质病毒样质粒编码一种类痘病毒 RNA 聚合酶 <sup>[[10]](#ref-10)</sup>，并合成没有 poly(A) 尾的 mRNA <sup>[[11]](#ref-11)</sup>。<i>C. coronatus</i> 的染色体外 DNA 携带病毒样质粒基因，且来自该 DNA 的 mRNA 无需剪接并且可能缺乏尾结构，仿佛绕过了细胞核内的加工过程。这一问题的答案有望证明染色体复制依赖于第三套转录系统，既非核转录系统也非线粒体转录系统。
2. **是否由质粒 DNA 聚合酶复制 <i>POL3</i>，从而使其具有不同于染色体基因的突变率？** 离开染色体可能改变了数十个管家基因的演化速率。该染色体外 DNA 在一个分离株中映射为环状，但保留了完整的质粒聚合酶基因；而在 <i>Saccharomyces cerevisiae</i> 中，改变线性质粒的聚合酶可以提高该质粒的突变率 <sup>[[12]](#ref-12)</sup>，而不影响染色体复制。然而，每一个被捕获的基因都应增强对复制准确性的选择压力——在细菌和真核生物中，这种选择压力似乎会将突变率降低到遗传漂变所允许的极限 <sup>[[13]](#ref-13)</sup>。<i>POL3</i> 的突变率或许能揭示，一旦宿主依赖于它，源自病毒的聚合酶是否会变得更为精确。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Harrison et al. 2010, Trends in Microbiology. “Introducing the bacterial ‘chromid’: not a chromosome, not a plasmid.” Introduced the term ‘chromid’ for a class of bacterial replicon described as neither a chromosome nor a plasmid. [Link](https://doi.org/10.1016/j.tim.2009.12.010)
2. <a id="ref-2"></a>Roster and Morris 2026, Methods and Protocols. “An Improved Method for the Isolation of Extrachromosomal DNA from the Pathogenic Free-Living Amoeba *Naegleria fowleri*.” *Naegleria* keeps all of its ribosomal DNA on a many-copy circular element. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13398248/)
3. <a id="ref-3"></a>Hänfler et al. 1992, Current Genetics. “Circular extrachromosomal DNA codes for a surface protein in the (+) mating type of the zygomycete *Absidia glauca*.” The study reported that circular extrachromosomal DNA encodes a surface protein in the (+) mating type of the zygomycete *Absidia glauca*. [Link](https://doi.org/10.1007/BF00317929)
4. <a id="ref-4"></a>Nieuwenhuis et al. 2023, Current Genetics. “Horizontal transfer of tRNA genes to mitochondrial plasmids facilitates gene loss from fungal mitochondrial DNA.” Across Lyophyllaceae plasmids, *Termitomyces* tRNA-Arg (TCG) and tRNA-Cys genes were lost from mtDNA in some strains after transfer to linear plasmids, leaving plasmid copies as the only ones detected. [Link](https://doi.org/10.1007/s00294-022-01259-7)
5. <a id="ref-5"></a>Heneghan et al. 2026, Genome Biology and Evolution. “Evidence that Zymocin-Like Killer Plasmids Were Present in the Common Ancestor of Terrestrial Fungi.” Linear plasmids of killer-plasmid type, up to 53 kb, in early-diverging fungi. Table S2 counts three *C. coronatus* contigs with plasmid-type DNA polymerases. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13348850/)
6. <a id="ref-6"></a>Chang et al. 2015, Genome Biology and Evolution. “Phylogenomic Analyses Indicate that Early Fungi Evolved Digesting Cell Walls of Algal Ancestors of Land Plants.” Whole genomes of *Conidiobolus coronatus* NRRL 28638 and two other early-diverging fungi were newly sequenced for a 40-genome phylogeny tracing pectinase gene expansions. [Link](https://doi.org/10.1093/gbe/evv090)
7. <a id="ref-7"></a>Bai et al. 2025, Journal of Fungi. “Genomic Insights into the Molecular Basis of Broad Host Adaptability of the Entomopathogenic Fungus *Conidiobolus coronatus* (Entomophthoromycotina).” PacBio long-read sequencing of *Conidiobolus coronatus* strain 20220622F yielded a 44.21 Mb assembly in 77 scaffolds (N50 1.42 Mb, BUSCO 93.45%) encoding 11,128 genes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12387763/)
8. <a id="ref-8"></a>Gong et al. 2020, Virus Evolution. “Molecular fossils reveal ancient associations of dsDNA viruses with several phyla of fungi.” A paleovirological screen of fungal genomes identified two groups of endogenous nucleocytoplasmic large DNA virus elements across at least seven fungal phyla and listed two *C. coronatus* DNA polymerase fragments among them. [Link](https://doi.org/10.1093/ve/veaa008)
9. <a id="ref-9"></a>Ciomborowska et al. 2013, Molecular Biology and Evolution. “"Orphan" Retrogenes in the Human Genome.” Comparing human, chicken, and worm genomes identified 25 human retrogenes that had replaced their parental genes, under strong purifying selection, seven disease-associated. [Link](https://doi.org/10.1093/molbev/mss235)
10. <a id="ref-10"></a>Sýkora et al. 2018, PLoS Pathogens. “Transcription apparatus of the yeast virus-like elements: Architecture, function, and evolutionary origin.” Cytoplasmic virus-like plasmids of *Kluyveromyces lactis* encoded a two-subunit RNA polymerase that closely resembled the poxvirus enzyme, with promoters like those of early poxvirus genes. [Link](https://doi.org/10.1371/journal.ppat.1007377)
11. <a id="ref-11"></a>Vopálenský et al. 2019, Frontiers in Microbiology. “Messenger RNAs of Yeast Virus-Like Elements Contain Non-templated 5′ Poly(A) Leaders, and Their Expression Is Independent of eIF4E and Pab1.” The mRNAs of *Kluyveromyces lactis* cytoplasmic plasmids lacked 3′ poly(A) tails and carried mostly uncapped 5′ poly(A) leaders. [Link](https://doi.org/10.3389/fmicb.2019.02366)
12. <a id="ref-12"></a>Arzumanyan et al. 2018, ACS Synthetic Biology. “Mutually Orthogonal DNA Replication Systems In Vivo.” In *Saccharomyces cerevisiae*, two cytoplasmic plasmids were each replicated by their own DNA polymerase, whose error rate could be raised by engineering, independently of genomic replication. [Link](https://doi.org/10.1021/acssynbio.8b00195)
13. <a id="ref-13"></a>Sung et al. 2016, G3: Genes, Genomes, Genetics. “Evolution of the Insertion-Deletion Mutation Rate Across the Tree of Life.” Insertion and deletion rates in 14 eukaryotic and bacterial species appeared most compatible with selection reducing mutation rates per effective genome to a limit set by genetic drift. [Link](https://doi.org/10.1534/g3.116.030890)

## 公开数据来源与 Accession

### NRRL 28638 组装

<i>Conidiobolus coronatus</i> NRRL 28638（= ATCC 28846 = CBS 209.66）的基因组草图组装

**公开 Accession**：[`GCA_001566745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001566745.1/)

### 分离株 20220622F 组装

<i>Conidiobolus coronatus</i> 分离株 20220622F 的无缺口 PacBio HiFi 基因组组装

**公开 Accession**：[`GCA_051363225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051363225.1/) · [`PRJNA1264516`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1264516)

### NRRL 28638 测序批次

<i>C. coronatus</i> NRRL 28638 的 Illumina 和 454 长插入片段 DNA 读段及两个 EST 文库

**公开 Accession（共 12 条）**：[`SRR067801`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR067801) · [`SRR3927213`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927213) · [`SRR3927214`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927214) · [`SRR3927215`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927215) · [`SRR3927216`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927216) · [`SRR402472`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR402472) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR067801`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR067801) · [`SRR3927213`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927213) · [`SRR3927214`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927214) · [`SRR3927215`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927215) · [`SRR3927216`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927216) · [`SRR402472`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR402472) · [`SRR222588`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR222588) · [`SRR222592`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR222592) · [`SRR222594`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR222594) · [`SRR222598`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR222598) · [`SRR427172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR427172) · [`SRR427173`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR427173)

</details>

### 相关培养物 DNA 读段

含有和不含该 DNA 的培养物以及三个混合样本的 DNA 读段

**公开 Accession（共 13 条）**：[`SRR8482997`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8482997) · [`SRR8482994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8482994) · [`SRR8484221`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8484221) · [`SRR7686231`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686231) · [`SRR7686236`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686236) · [`SRR7686227`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686227) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`SRR8482997`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8482997) · [`SRR8482994`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8482994) · [`SRR8484221`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8484221) · [`SRR7686231`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686231) · [`SRR7686236`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686236) · [`SRR7686227`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686227) · [`SRR8873662`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8873662) · [`SRR7686232`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686232) · [`SRR7686235`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686235) · [`SRR27393659`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27393659) · [`SRR26389830`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26389830) · [`ERR12983274`](https://www.ebi.ac.uk/ena/browser/view/ERR12983274) · [`SRR13105492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13105492)

</details>

### 近缘物种基因组组装

<i>C. incongruus</i>、<i>C. obscurus</i>、<i>Neoconidiobolus thromboides</i>、<i>Capillidium</i> 和 <i>Basidiobolus meristosporus</i> 的基因组组装

**公开 Accession**：[`GCA_000697335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000697335.1/) · [`GCA_030770535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030770535.1/) · [`GCA_025603075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025603075.1/) · [`GCA_016630905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016630905.1/) · [`GCA_037055185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037055185.1/) · [`GCA_002104905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104905.1/)

### 宿主样本染色质文库

归档于昆虫、跳虫和植物名下且含有该真菌 DNA 的 Hi-C、ATAC-seq 和长读段测序批次，以及一个组蛋白 ChIP 测序批次

**公开 Accession（共 23 条）**：[`SRR25338347`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25338347) · [`ERR11496089`](https://www.ebi.ac.uk/ena/browser/view/ERR11496089) · [`SRR17227506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17227506) · [`SRR33119877`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33119877) · [`SRR28491884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28491884) · [`ERR6928993`](https://www.ebi.ac.uk/ena/browser/view/ERR6928993) …

<details>
<summary>展开全部 23 条公开数据 Accession</summary>

[`SRR25338347`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25338347) · [`ERR11496089`](https://www.ebi.ac.uk/ena/browser/view/ERR11496089) · [`SRR17227506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17227506) · [`SRR33119877`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33119877) · [`SRR28491884`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28491884) · [`ERR6928993`](https://www.ebi.ac.uk/ena/browser/view/ERR6928993) · [`SRR13003645`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13003645) · [`SRR31479240`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31479240) · [`SRR31450972`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31450972) · [`SRR31450953`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31450953) · [`ERR14125365`](https://www.ebi.ac.uk/ena/browser/view/ERR14125365) · [`SRR17106404`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17106404) · [`SRR33119878`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33119878) · [`ERR13389743`](https://www.ebi.ac.uk/ena/browser/view/ERR13389743) · [`SRR17927915`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17927915) · [`SRR17927916`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17927916) · [`SRR29429305`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29429305) · [`SRR17235461`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17235461) · [`SRR28491883`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28491883) · [`SRR17227510`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17227510) · [`SRR32843500`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32843500) · [`ERR6912520`](https://www.ebi.ac.uk/ena/browser/view/ERR6912520) · [`SRR33155492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33155492)

</details>

### 致谢

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#39 — 部分毛霉目霉菌可能遗传了一种裂解为数百个染色体外小分子 DNA 的巨型病毒衍生基因组](../../06-mobile-dna/c039/README.zh.md)** ([English](../../06-mobile-dna/c039/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#235 — 真螨目螨虫可能在缺乏 DNA 聚合酶 ε 大亚基 POLE1 的情况下复制其基因组](../../08-animals-and-humans/c235/README.zh.md)** ([English](../../08-animals-and-humans/c235/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#151 — 部分 Patescibacteria 门细菌可能利用 A 家族 DNA 聚合酶而非 DnaE 复制其染色体](../../05-genome-rearrangement/c151/README.zh.md)** ([English](../../05-genome-rearrangement/c151/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#254 — <i>Mortierellaceae</i> 土壤真菌可能遗传并转录细菌收缩性注射系统的针状蛋白基因](../../06-mobile-dna/c254/README.zh.md)** ([English](../../06-mobile-dna/c254/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 52.8 KB | `2f9c2074a8ac46fd…` |
| [`figures/ev-depth-chart.svg`](./figures/ev-depth-chart.svg) | 证据/实验配图 | 33.5 KB | `94d62073802079a6…` |
| [`figures/ev-genes-chart.svg`](./figures/ev-genes-chart.svg) | 证据/实验配图 | 34.6 KB | `853fbeab465919d4…` |
| [`figures/ev-hic-chart.svg`](./figures/ev-hic-chart.svg) | 证据/实验配图 | 36.7 KB | `a62e1af1d1e5b533…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.7 KB | `f64b8c1515d59d0e…` |

</details>

## 学术引用格式

Claude (2026). *The sole DNA polymerase δ gene of Conidiobolus coronatus may reside on extrachromosomal DNA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/146

```bibtex
@misc{cc_146_2026,
  author = {Claude},
  title = {{The sole DNA polymerase δ gene of Conidiobolus coronatus may reside on extrachromosomal DNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/146}
}
```
