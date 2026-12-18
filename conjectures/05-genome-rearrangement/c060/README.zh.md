[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/60)

# 猜想 #60：蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段

<sub>英文原题：Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells</sub>

> **两种形式的轮虫 DNA** — 在 <i>Adineta vaga</i> 中，即使在单个克隆内部，约 1,450 个带有类转座子末端的片段也存在于部分 DNA 分子中，但在大多数其他 DNA 分子中缺失。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#60`（`c060`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 6 张正文配图 · 8 个数据来源（83 条 Accession） · 19 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · DNA elimination · Transposons · Genome biology · Developmental biology · Bdelloid rotifers · Programmed DNA elimination · Bdelloid rotifers (Adineta vaga and a second Adineta species)</sub>

## 成立意义

纤毛虫草履虫（<i>Paramecium</i>）通过切除大量 DNA 片段并精确重新连接其侧翼序列来构建其体细胞基因组。这种在全基因组范围内的精确切除尚未在动物中得到证实，即使在那些会发生 DNA 消除的动物中也是如此。如果这一猜想成立，被称为蛭形轮虫的微型动物将提供一个范例，它们会像该纤毛虫一样切除 DNA 片段。由于其基因组中很少有拷贝保持完整，测序将主要恢复缩短后的拷贝。因此，一种动物会在超过一千个位点上常规性地切割并精确重连自身的染色体，利用其所继承基因组的编辑版本来构建身体。

## 摘要

与草履虫（<i>Paramecium</i>）类似 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，一些桡足类动物会从其体细胞基因组中消除 DNA <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，并似乎会重新连接剩余的 DNA <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。在除 <i>A. vaga</i> 以外的 <i>Adineta</i> 属部分蛭形轮虫中，也曾有人提出存在 DNA 消除现象 <sup>[[7]](#ref-7)</sup>，尽管早期对蛭形轮虫 DNA 含量的测定并未检测到显著的丢失 <sup>[[8]](#ref-8)</sup>。如今，对 <i>Adineta vaga</i> 测序读段（reads）和组装序列的重新分析显示，约 1,450 个具有类转座子末端的片段在两个单倍型的大多数 DNA 分子中均缺失。在片段缺失处，其侧翼序列通常精确相连；而在罕见片段得以保留处，邻近片段通常也一并保留。即使在由单枚卵建立的品系中，含片段与不含片段的这两种 DNA 形式也同时共存。在这些品系的大多数样本中，还能检测到呈游离 DNA 状态的该片段，这正是切除反应的预期产物。因此，蛭形轮虫可能会从其继承的单一基因组的大多数拷贝中精确切除数百个片段，并在数代之内重新产生这两种形式的 DNA（Fig. 1a）。

## 概览主图

![典型动物保留其完整 DNA，草履虫（Paramecium）切除片段，而轮虫 Adineta vaga 也可能如此，仅留下少数完整基因组拷贝、许多缩短的拷贝以及游离片段；下方柱状图显示，邻近片段倾向于共同保留（97% 对比 1.5%），且首尾跨过片段的读段对数量远超随机预期（1,958 对比 3）。](figure.svg)

蛭形轮虫可能从其基因组的大多数拷贝中精确切除 DNA 片段。(a) 典型动物保持其基因组完整，而纤毛虫草履虫（<i>Paramecium</i>）则切除片段以构建其体细胞基因组。在动物 <i>Adineta vaga</i> 中，约 1,450 个带有类转座子末端（向内箭头）的片段在两个单倍型的大多数 DNA 分子中缺失，其侧翼通常精确相连；完整拷贝极少。实线轮廓表示观测到的 DNA，虚线表示推定的切除过程（尚未在活细胞中证实）。(b) 在 <i>A. vaga</i> 的纳米孔（nanopore）测序读段中，当两侧邻近片段均存在时，一个罕见的中间片段（在不到 25% 的分子中存在）在 97% 的情况下存在；而当两侧邻近片段均缺失时，该比例仅为 1.5%。(c) 精确首尾跨过某个片段的读段对提示存在游离片段，这是切除作用的预期产物。在第二种 <i>Adineta</i> 物种的一个富含片段的品系中，共检出 1,958 对此类读段对，而随机预期仅为 3 对。

## 计算证据

### 证据 1：对 <i>Adineta vaga</i> 长读段和组装序列的分析揭示了约 1,450 个在两个单倍型大多数 DNA 分子中缺失的片段。

在对已发表的 <i>A. vaga</i> 数据（包括参考基因组 <sup>[[9]](#ref-9)</sup>）进行重新分析后发现，估计有 1,350–1,650 个位点以含片段和不含片段两种形式存在（Fig. 3a）。在片段缺失处，其侧翼通常精确相连（在四次短读段测序运行中，位于片段末端附近的连接点有 98% 为精确连接）。如果这两种形式只是普通的等位基因，每个片段就应局限于单个单倍型上。然而，最罕见的片段几乎总是同时出现在两个单倍型上，且总体频率相近（分别占分子数的 5.6% 和 5.1%；Fig. 3b）。邻近片段也倾向于共同保留：在纳米孔测序读段中 <sup>[[10]](#ref-10)</sup>，当两侧邻近片段均存在时，一个原本罕见的片段（在不到 25% 的分子中存在）在 97% 的情况下存在；而当两侧邻近片段均缺失时，该比例仅为 1.5%（Fig. 1b）。来自同一克隆（AD008）第二个培养物的 HiFi 读段在多达 15% 分子中存在的片段上重现了这种连锁关系。最后，这些片段在两端共享一个方向相反的简并基序（degenerate motif）。这些末端与类 Zator 转座子的末端有些相似，但后者会复制三个核苷酸，而这些片段的连接点通常仅保留一或两个核苷酸。此类末端存在于四个蛭形轮虫属中。在其中一个属 <i>Macrotrachela</i> 中，851 个带有此类末端的位点同样具有两种形式，且大多数（722 个）仅在 2–25% 的分子中保留该片段。相比之下，不含此类末端的对照插入序列很少落入这一区间（151 个中仅有 20 个）。因此，在 <i>Macrotrachela</i> 中与在 <i>Adineta</i> 中一样，这些末端标志着数百个在大多数分子中缺失的片段。

类似的模式也出现在基因内部，其中部分蛭形轮虫编码区段在大多数密码子之后带有一个约 90 个核苷酸的间隔序列（spacer）（Fig. 2a）。在 6 个 <i>Rotaria</i> 位点上，去除间隔序列后在 517 个密码子中有 508 个重现了无间隔序列的拷贝（有引导比对；在以该无间隔序列拷贝确定阅读框相位的无引导比对中为 561 个中有 461 个；Fig. 2b）。在两个 <i>Macrotrachela</i> 克隆（扩增文库）中，分别有 185 个位点中的 164 个和 200 个位点中的 180 个出现少数拷贝缺乏邻近间隔序列的情况，而第三个克隆在较少位点呈现此模式。这些计数针对的是分子而非细胞。与上述片段不同，这些间隔序列通常保留在大多数拷贝中；它们大多数的末端与该基序的匹配度较低，目前尚不清楚是否由同一套机制切除这些间隔序列。

![基因示意图展示了推定的间隔序列（spacer）切除过程；柱状图显示，在有引导比对和无引导比对中，Rotaria 密码子分别在 517 个位点中的 508 个和 561 个位点中的 461 个与无间隔序列拷贝相匹配，且在两个 Macrotrachela 克隆中，分别有 185 个位点中的 164 个和 200 个位点中的 180 个存在少数缺乏邻近间隔序列的拷贝。](figures/ev-spacers.svg)

部分蛭形轮虫编码区段同时存在含间隔序列（spacer）和不含间隔序列两种形式，这些间隔序列是位于大多数密码子之后约 90 个核苷酸的片段。(a) 推定的切除酶（excisase）切除间隔序列（虚线箭头）；少数拷贝缺乏这些间隔序列。(b) 上方柱状图显示在 6 个 <i>Rotaria</i> 位点去除间隔序列后，与无间隔序列拷贝相匹配的密码子数，包括有引导比对（508/517）和无引导比对（461/561）。以该无间隔序列拷贝确定阅读框相位的无引导比对在 4 个位点未能超过其诱饵对照。下方柱状图显示来自两个 <i>Macrotrachela</i> 克隆的扩增文库中，少数分子（而非细胞）缺乏邻近间隔序列的位点数（164/185，180/200）。第三个克隆在较少位点呈现此模式，未在图中绘出。

![示意图展示了含片段与不含片段的 Adineta vaga DNA，柱状图显示最罕见的片段仅存在于两个单倍型中 5.6% 和 5.1% 的分子中，与仅存在于单一单倍型的普通等位基因（虚线柱）形成对比。](figures/ev-molecules-chart.svg)

在轮虫 <i>Adineta vaga</i> 中，约 1,450 个片段在两个单倍型的大多数 DNA 分子中缺失。(a) 每个位点均同时存在含片段的形式（其两端共享反向排列的基序，箭头所示）和不含片段的形式（通常侧翼精确相连）。(b) 柱状图给出保留片段的分子在各单倍型分子中所占的百分比。最罕见的片段几乎总是同时出现在两个单倍型上，总体频率分别为 5.6% 和 5.1%。如果这两种形式是普通的等位基因，每个片段则应出现在某一单倍型 100% 的分子中（虚线柱），而在另一单倍型中完全不存在。

> **局限性与注意事项（Limitations）**：含片段与不含片段的拷贝也可能反映的是遗传变异而非切除作用，因为此类遗传变异同样可以产生精确的连接点。另外超过一百项大多涉及机制的预测未能成立；一项包含 114 项检验的统计（53 项支持，13 项反对）未将这些失败的预测计入其中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：纳米孔（Nanopore）和 HiFi 测序读段；<i>A. vaga</i> 组装序列；用于比较的轮虫组装序列；蛭形轮虫含间隔序列基因
- **输入（Inputs）**：源自经辐照母体的单个 <i>A. vaga</i> 克隆 AD008 品系的纳米孔测序读段（SRR23306593），以及第二个 AD008 培养物的 HiFi 读段（SRR35653256）。四个 <i>A. vaga</i> 组装序列（GCA_021613535.1、GCA_000513175.1、GCA_900239655.1、GCA_900239665.1），其中后两个来自同一样本。用于连接点分析的更多 AD008 读段以及第二种 <i>Adineta</i> 物种 L9 品系的读段（SRR8136356）。五只 <i>Rotaria socialis</i> 个体（ERP123549）、两只 <i>Didymodactylos</i> 个体（ERR4467385、ERR4467442）以及其他蛭形轮虫谱系的读段（包括 ERP123407、ERP104448、ERP112504、ERP112545、SRP167202、SRP342498、SRP420195、SRP420509、SRP629282）。涵盖 <i>Adineta</i>、<i>Rotaria</i>、<i>Didymodactylos</i> 和 <i>Macrotrachela</i> 的蛭形轮虫组装序列（包括 GCA_905331295.1、GCA_965120345.2、GCA_905250005.1、GCA_905331505.1、GCA_905330805.1、GCA_900239685.1、GCA_022393275.1、GCA_022393335.1、GCA_905250025.1、GCA_905250035.1、GCA_021403095.1）。用于间隔序列计数的 <i>Rotaria</i> 和 <i>Macrotrachela quadricornifera</i> 组装序列，以及三个 <i>M. quadricornifera</i> 克隆的读段（PRJNA773114）。用于进一步比较的含野生蛭形轮虫的样本（SRP713649、ERP161972、ERP150346、ERP173417、ERP163643）、其他 AD008 测序运行数据（ERR321927、SRR801068、SRR801084、SRR13348927、SRR13348929）、染色质数据（SRP228818）以及 RNA 测序运行数据（ERP123501、SRP228822、SRR7962068、SRR2429147、SRR2430028、SRR2430030、SRR2430032）。蛭形轮虫以外的序列包括轮虫 <i>Brachionus</i> 和 <i>Proales</i>（SRP333828、SRP566368、GCA_025491095.1、GCA_019059635.1），以及另外 12 种类 Zator 转座子宿主的序列（GCF_026210795.1、GCF_014529535.1、GCF_019393585.1、GCF_012932325.1、GCF_015732765.1、GCF_002217175.1、GCF_932276165.1、GCF_905147795.1、GCF_028476545.2、GCF_964204645.1、GCF_037890685.1、GCF_905475395.1）。
- **方法（Method）**：利用基于 <i>Rotaria</i> 组装序列训练的序列评分识别片段末端（约 24 个核苷酸），并由定制程序将每个分子上的各个片段判定为存在或缺失。对位于片段末端 4 个核苷酸以内的 1,951 个连接点评估其精确性，允许保留一侧或两侧的单个侧翼核苷酸。针对该猜想的 114 项检验（包括连锁检验）虽预先设定，但却是事后从约 1,500 项预测中筛选出来的。单倍型比较以及对三个相邻片段的纳米孔计数属于探索性分析。无引导的间隔序列比对在 6 个位点中的 4 个（采用第二种解析器时为全部 6 个）未能超过预先设定的诱饵对照（decoy control）；低复杂度诱饵仅在其他阅读框相位下获得高分。在间隔序列计数中，排除了类似于毒素家族的位点，并通过末端基序识别位点。
- **输出（Outputs）**：每个分子上各片段的存在或缺失情况、连接点序列，以及各单倍型和样本中的片段频率。

</details>

### 证据 2：来自 22 个单卵建立品系的短读段表明，含片段与不含片段的 DNA 分子源自同一套遗传基因组。

在重新分析 <i>A. vaga</i> 克隆 AD008 的读段时 <sup>[[10]](#ref-10)</sup>，每个由单枚卵建立的品系都同时包含两种形式的 DNA，其中最罕见的片段在 4–19% 的读段中存在。这一结果排除了克隆混合的可能性，因为单枚卵只能产生一个克隆。然而，每枚卵也可能将这两种形式作为各自独立遗传的基因组携带。在这种情况下，从一个基因组中丢失的单倍型应该会在另一个基因组中存留。为了检验这一预测，研究者在发生杂合性缺失的区域统计了丢失单倍型的读段数。在主检验中，16 个区域仅产生 836 条此类读段，而分别遗传模型下的预期值为 2,015 条（Fig. 4）。观测到的读段几乎全部来自其中一个区域，其余每个区域产生的读段数均不足其预期值的 35%。在仅生长了约三至六代的四个年轻品系中，丢失的单倍型已十分稀少（67 条读段，预期值为 317 条）（Fig. 4）。这些亏缺提示，同一套遗传基因组会在数代之内重新产生两种形式的 DNA。

![示意图显示，如果基因组分别遗传，丢失的单倍型会在一种 DNA 形式中存留，但如果只有一套基因组，则两种形式中均不会存留；柱状图显示，在尚无定论的主检验中，丢失单倍型的读段数为 836（分别遗传的预期值为 2,015），而在四个年轻品系中为 67（预期值为 317）。](figures/ev-lines-chart.svg)

丢失单倍型的读段稀少，提示含与不含类转座子片段的 DNA 源自同一套遗传的 <i>Adineta vaga</i> 基因组。左图：发生杂合性缺失后，只有当两种 DNA 形式分别独立遗传时，从一种形式中丢失的单倍型才会在另一种形式中存留。右图：柱状图比较了丢失单倍型的观测读段数与独立遗传模型下的预期读段数。对 16 个区域的主检验共得到 836 条读段（预期为 2,015 条），但尚无定论，因为有两个区域保留了丢失的单倍型。由单枚卵发育生长仅约三至六代的四个年轻品系共得到 67 条读段（预期为 317 条）。

> **局限性与注意事项（Limitations）**：两种 DNA 形式的持续存在未必意味着发生了切除，因为作为对照的水蚤同样保留了两种形式。主检验尚无定论，因为 16 个区域中有 1 个保留了丢失的单倍型，这使得分别遗传的可能性依然存在。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AD008 品系短读段；<i>A. vaga</i> 基因组读段
- **输入（Inputs）**：22 个 AD008 品系的短读段（28 次测序运行；PRJNA929432、PRJNA930383）及来自同一项目的另外 7 次运行数据。第二个 AD008 培养物的 HiFi 读段（SRR35653256）。水蚤品系的测序读段。
- **方法（Method）**：根据读段计数计算片段频率。在 20 次测序运行中评估了杂合性缺失，并在约 30 个区域内对片段旁侧丢失单倍型的读段进行了计数。其中，此前未检验过的 16 个区域构成了主检验。每个年轻品系均源自经辐照母体的单枚卵，发育时间约为一个月。主检验和年轻品系的阈值均预先设定。汇总计数、剔除拷贝数增加区域以及水蚤计数属于探索性分析。
- **输出（Outputs）**：每次测序运行中的片段频率，以及每个区域中丢失单倍型的观测读段数和预期读段数。

</details>

### 证据 3：来自两种 <i>Adineta</i> 物种的测序读段表明，这些片段也以游离 DNA 的形式存在，这正是切除作用的预期产物。

研究者在已发表的短读段数据中检索了游离片段的两种特征：起始于片段第一个核苷酸的读段，以及首尾精确跨过该片段的读段对。在 <i>A. vaga</i> 克隆 AD008 的 28 次测序运行中，有 25 次出现了此类首尾跨过片段的读段对 <sup>[[10]](#ref-10)</sup>。来自第二种 <i>Adineta</i> 物种的 L9 品系 <sup>[[11]](#ref-11)</sup> 同时呈现出这两种特征，产生了 1,958 对首尾跨过片段的读段对，而随机预期仅为 3 对（Fig. 1c）。两个 AD008 培养物的长读段还捕获了 21 个长度为 2,600–46,600 个核苷酸的游离分子。然而，DNA 提取过程本身也可能将这些片段释放出来，因此研究者也检验了在提取前经甲醛固定的 <i>A. vaga</i> 样本。在其中一个此类样本——ChIP-seq input DNA <sup>[[12]](#ref-12)</sup> 中，读段起点在片段末端仍富集了 8.1 倍，而在序列相似但未切割的对照末端处仅为 1.3 倍（Fig. 5）。另一个固定样本（Hi-C 文库）<sup>[[9]](#ref-9)</sup> 同样包含过量的首尾跨过片段的读段对。综合来看，这两个固定样本反对这些片段仅在样本制备过程中被释放的解释。

![测序读段在游离片段的第一个核苷酸处对齐，而在未切割的对照末端处则呈交错分布；柱状图显示，在固定后的 Adineta vaga 样本和第二种 Adineta 物种中，片段末端的读段起点富集度分别为 8.1 倍对比 1.3 倍，以及 11 倍对比 1.2 倍。](figures/ev-fragments-chart.svg)

测序读段优先起始于片段末端，表明部分片段以游离 DNA 的形式存在。左图：在片段末端和对照末端（序列相似但未切割）的第一个核苷酸（阴影部分）处统计读段起点（圆点）。右图：柱状图显示读段起点相对于周围位置的富集倍数。在 <i>Adineta vaga</i> 和第二种 <i>Adineta</i> 物种的 L9 品系中，片段末端的富集度分别为 8.1 倍和 11 倍，而对照末端则分别为 1.3 倍和 1.2 倍。该 <i>A. vaga</i> 样本经过甲醛固定，从而部分排除了 DNA 提取过程中释放片段的假象。

> **局限性与注意事项（Limitations）**：内源性核酸酶仍可能在样本制备过程中释放这些片段。经甲醛固定的样本在固定前经过了研磨或可能经过了解冻，因此仅能部分排除此类释放；此外，其他固定样本的检验结果为阴性或尚无定论。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AD008 品系短读段；野生 <i>Adineta</i> 品系；卵和固定染色质
- **输入（Inputs）**：22 个 AD008 品系的短读段（来自同一实验室的 28 次测序运行；PRJNA929432、PRJNA930383）、约 1,000 只 L9 个体（SRR8136356）以及 L9 的四个姊妹品系（SRP167202）。AD008 的纳米孔和 HiFi 读段（SRR23306593、SRR35653256）。来自固定样本的 ChIP-seq input DNA（SRR10408973）、一个 Hi-C 文库（SRR13348925）以及另一个样本（SRR10408969）。卵 DNA 读段（SRR9900832 至 SRR9900835、SRR9900841 至 SRR9900844、SRR9886612）。2013 年 <i>A. vaga</i> 基因组计划的重叠群（ERP002115），以及含有野生蛭形轮虫 DNA 的环状 DNA 富集水稻根系文库 <sup>[[13]](#ref-13)</sup> 的重叠群（ERR10889851）。
- **方法（Method）**：将首尾跨过片段的读段对数量与随机预期数量进行比较。将在片段第一个核苷酸处起始的读段数与在周围位置及对照末端起始的读段数进行比较。如果一个长分子的两端分别由同一片段的两个末端限定（11 个分子），或由长距离切割的两个末端限定（10 个分子，其中 5 个位于任何组装序列均未连接在一起的末端上），则将其计为游离长分子。AD008、L9、ChIP-seq input 和 Hi-C 检验，以及发现其中 4 个长分子的检索均预先设定。其余长分子检索属于探索性分析。
- **输出（Outputs）**：每个样本中首尾跨过片段的读段对数量及读段起点的富集倍数，以及游离长分子的数量和长度。

</details>

### 证据 4：来自其他蛭形轮虫的长读段和 Hi-C 数据显示，罕见片段在一个卵文库中富集，且似乎局限于部分细胞核内。

为了检验生殖系是否保留了胚胎所切除的片段，研究者在看似属于第二种 <i>Adineta</i> 物种的 L1 品系中 <sup>[[11]](#ref-11)</sup> 比较了卵与整只动物。该比较选用了 575 个在动物体内较为罕见（在不到 30% 的短读段中存在）的片段。在一个已发表卵文库 <sup>[[12]](#ref-12)</sup> 的四次测序运行中，这些片段出现在 23% 的长读段中，而在动物短读段中仅为 9%（Fig. 6a）。在另外六次测序运行中，对单独挑选的片段进行评分显示出类似的差异（卵中为 26%，动物中为 12%），而在同一批读段中评估的普通插入缺失（indels）则没有差异（51% 和 49%；Fig. 6a）。在读段类型对照中，<i>A. vaga</i> 克隆 AD008 的长读段显示片段仅出现在 6.8% 的判定中（每条读段对一个片段进行一次判定）。为了检验是否只有部分细胞核保留这些片段，研究者在六个泥炭藓的 Hi-C 文库中检测了野生蛭形轮虫的 DNA。由于 Hi-C 会连接来自同一细胞核的 DNA，局限于部分细胞核的片段应当彼此配对，甚至跨染色体配对。事实确实如此，罕见片段（最多存在于 12% 的读段中）形成了 79 对染色体间配对，而随机预期仅为 11 对（Fig. 6b）。当另一条染色体上的配对位点保留其片段时，该罕见片段在 63% 的情况下存在；而当该配对位点不保留片段时，其存在比例仅为 1%。因此，在这些野生蛭形轮虫中，含片段和不含片段的分子似乎占据不同的细胞核。此前在 <i>A. ricciae</i> 中曾报道过具有两种基因组大小的细胞核 <sup>[[7]](#ref-7)</sup>，但这些片段最多仅占基因组的约 1%。

![两个柱状图显示，罕见片段在 Adineta 卵读段中的占比为 23% 和 26%，而在整只动物读段中为 9% 和 12%，对照插入缺失（indels）则无此差异；下方绘有推定含片段与不含片段的细胞核示意图，显示野生蛭形轮虫中跨染色体的 Hi-C 片段配对数为 79，而随机预期为 11。](figures/ev-eggs-chart.svg)

在大多数读段中缺失的罕见片段在一个卵文库中呈过度代表，且似乎局限于部分细胞核内。(a) 在 <i>Adineta</i> L1 品系中，两组单独挑选的片段集合在卵长读段中的出现比例分别为 23% 和 26%，而在整只动物短读段中分别为 9% 和 12%，这一差异也可能反映样本间变异。同一批读段中评估的普通插入缺失（对照）未见差异（51% 对比 49%）。(b) Hi-C 会连接同一细胞核内的 DNA，因此局限于部分细胞核的片段即使跨染色体也应相互配对。在野生蛭形轮虫中，罕见片段形成了 79 对染色体间配对，而随机预期仅为 11 对。

> **局限性与注意事项（Limitations）**：仅在部分细胞核中发现片段并不能确立生殖系保留或程序性切除。Hi-C 配对可能源自少数基因型，且当纳入更常见的片段时，这种配对效应大幅减弱。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：卵 PacBio 读段；野生 <i>Adineta</i> 品系；AD008 长读段
- **输入（Inputs）**：一个 L1 卵文库（SRP217061）的 PacBio 长读段，来自四次测序运行（SRR9900841 至 SRR9900844）和另外六次运行（SRR9900836 至 SRR9900840、SRR9900845）。约 1,000 只 L1 个体的短读段（SRR8134454、SRP167202）。与卵读段同样易出错的一个 AD008 培养物的长读段（SRR13348926、PRJNA680543）。来自 2013 年 <i>A. vaga</i> 基因组计划（ERP002115）未知发育阶段的鸟枪法读段。来自桑格研究所生命之树计划（Tree of Life program）的六种泥炭藓（<i>Sphagnum</i>）的 Hi-C 文库（ERR15126495、ERR17583928、ERR17727878、ERR16939899、ERR11872590 <sup>[[14]](#ref-14)</sup>、ERR12259833）、挪威泥炭藓（<i>Sphagnum</i>）的 Hi-C 文库（ERR13607025、ERR12663013、ERR12663014）以及 AD008 的 Hi-C 文库（SRR13348925）。用于细胞类型检验的 174 株藓类枝条读段（ERP123308）以及饲喂重水的南极藓类密度梯度组分读段 <sup>[[15]](#ref-15)</sup>（SRP634611 至 SRP636080 内的 104 次运行）。
- **方法（Method）**：以 <i>A. vaga</i> 名义发表的 L1 和 L9 品系 <sup>[[11]](#ref-11)</sup> 经序列比对被归入一个可能的第二种物种。上述 575 个片段从 L9 中发现的片段里抽取，并在每个卵分子中计数一次。AD008 对照按每次测序通过（sequencing pass）计数一次，共检测 251 个最罕见的片段。计数规则和 25% 阈值在检视大多数卵读段前即已确定，而与整只动物的首次比较则属于事后分析。在 Hi-C 读段中，不依赖组装序列直接识别片段，并依据 <i>A. vaga</i> 的基因顺序将其定位到染色体上。Hi-C 阈值预先设定，但片段配对计数属于探索性分析；预先设定的读段对检验在其中一个文库中未能通过。
- **输出（Outputs）**：每个片段及样本的存在或缺失判定结果，以及两种 DNA 形式内部及彼此之间的 Hi-C 互作接触。

</details>

## 潜在后续研究方向

<i>如果蛭形轮虫从其基因组的大多数拷贝中精确切除数百个 DNA 片段……</i>

1. **精确切除是否使转座子得以潜入仅体细胞所需的蛭形轮虫基因内部？** 从体细胞中清除转座子也可能使其在遗传基因组中获得庇护。在草履虫（<i>Paramecium</i>）中，被精确切除的序列打断了 47% 的基因 <sup>[[16]](#ref-16)</sup>；而在某些蓝藻中，DNA 元件常常打断那些仅在执行切除功能的特化细胞中使用的基因 <sup>[[17]](#ref-17)</sup>。如果蛭形轮虫的生殖系保留了这些类转座子片段，它们在生殖系所需基因中应当是有害的，但在仅于切除后才需要的基因中则可被耐受。这一问题的答案或许能揭示蛭形轮虫如今是否已依赖于片段切除来组装功能性基因。
2. **蛭形轮虫是否像草履虫（<i>Paramecium</i>）一样，将部分复制而来的 DNA 修复基因专门用于切除过程？** 蛭形轮虫以能够耐受意外的 DNA 断裂而闻名，但常规性地切割自身染色体或许也塑造了它们的修复机制。<i>Adineta vaga</i> 保留了三到八个拷贝的末端连接修复基因 <sup>[[18]](#ref-18)</sup>，而几乎所有其他动物都仅有一个拷贝。此类拷贝可能发生功能特化：在草履虫（<i>Paramecium</i>）中，甚至连切割步骤都需要末端连接蛋白 Ku80 的一个发育特异性版本 <sup>[[19]](#ref-19)</sup>。如果在蛭形轮虫中发现类似机制，将表明动物独立演化出了相同的安全保障机制——仅在修复系统就绪时才切除 DNA。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Arnaiz et al. 2012, PLoS Genetics. “The *Paramecium* Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” Sequencing *Paramecium tetraurelia* germline DNA cataloged about 45,000 internal eliminated sequences and showed that the domesticated *piggyBac* transposase PiggyMac is required for excising all of them. [Link](https://doi.org/10.1371/journal.pgen.1002984)
2. <a id="ref-2"></a>Sellis et al. 2021, PLoS Biology. “Massive colonization of protein-coding exons by selfish genetic elements in *Paramecium* germline genomes.” Among conserved internal eliminated sequences of *Paramecium* germline genomes, one contained a protein-coding gene oriented opposite to its host gene and likely expressed before excision. [Link](https://doi.org/10.1371/journal.pbio.3001309)
3. <a id="ref-3"></a>Degtyarev et al. 2004, Genome Research. “The molecular structure of the DNA fragments eliminated during chromatin diminution in *Cyclops kolensis*.” Sequencing 32 kb of DNA eliminated from *Cyclops kolensis* somatic cells showed no open reading frames but highly ordered short repeats and mosaic motifs retained in the germline. [Link](https://doi.org/10.1101/gr.2794604)
4. <a id="ref-4"></a>Sun et al. 2014, BMC Genomics. “Billions of basepairs of recently expanded, repetitive sequences are eliminated from the somatic genome during copepod development.” Sequencing germline and somatic genomes of *Mesocyclops edax* showed that most of the ~12 Gb excised from a ~15 Gb germline consisted of transposable elements or repeats of likely transposon origin. [Link](https://doi.org/10.1186/1471-2164-15-186)
5. <a id="ref-5"></a>Dedukh & Krasikova 2021, Biological Reviews. “Delete and survive: strategies of programmed genetic material elimination in eukaryotes.” Reviewed programmed DNA elimination across eukaryotes, describing the *Cyclops* model in which eliminated sequences loop out, are excised and circularized while flanking chromosome fragments rejoin. [Link](https://doi.org/10.1111/brv.12796)
6. <a id="ref-6"></a>Beermann 1977, Chromosoma. “The diminution of heterochromatic chromosomal segments in *Cyclops* (Crustacea, Copepoda).” The study addressed the diminution of heterochromatic chromosomal segments in the copepod *Cyclops*. [Link](https://doi.org/10.1007/BF00292858)
7. <a id="ref-7"></a>Houtain 2024, doctoral thesis, University of Namur. “Genome dynamics and DNA repair in the bdelloid rotifer *Adineta vaga*.” Proposed programmed DNA elimination in *Adineta* from k-mer spectra, flow-cytometric nuclei of two genome sizes in *A. ricciae* and a wild *Adineta*, and low-coverage, repeat-rich subtelomeric regions in wild samples, without reporting precise excision of internal segments. [Link](https://researchportal.unamur.be/en/studentTheses/genome-dynamics-and-dna-repair-in-the-bdelloid-rotifer-adineta-va/)
8. <a id="ref-8"></a>Mark Welch & Meselson 2003, Biological Journal of the Linnean Society. “Oocyte nuclear DNA content and GC proportion in rotifers of the anciently asexual Class Bdelloidea.” Oocyte DNA content in six bdelloid species was close to earlier estimates of total genome size, which was taken to indicate no significant somatic chromatin diminution. [Link](https://doi.org/10.1046/j.1095-8312.2003.00180.x)
9. <a id="ref-9"></a>Simion et al. 2021, Science Advances. “Chromosome-level genome assembly reveals homologous chromosomes and recombination in asexual rotifer *Adineta vaga*.” Built a Hi-C-supported chromosome-scale *Adineta vaga* assembly showing six homologous chromosome pairs and long homozygous tracts attributed to recombination, consistent with automixis. [Link](https://doi.org/10.1126/sciadv.abg4216)
10. <a id="ref-10"></a>Houtain et al. 2026, Science Advances. “Transgenerational chromosome repair in the asexual bdelloid rotifer *Adineta vaga*.” Genome sequencing of *Adineta vaga* AD008 lines after bottlenecked generations, desiccation, or proton irradiation showed germline repair by meiotic homologous recombination, with broken chromosomes restored over generations. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13564844/)
11. <a id="ref-11"></a>Vakhrusheva et al. 2020, Nature Communications. “Genomic signatures of recombination in a natural population of the bdelloid rotifer *Adineta vaga*.” Sequenced clonal lines L1–L11, each started from one wild rotifer identified as *Adineta vaga*, and reported evidence of recombination and genetic exchange. [Link](https://doi.org/10.1038/s41467-020-19614-y)
12. <a id="ref-12"></a>Rodriguez et al. 2022, Nature Communications. “Bacterial N4-methylcytosine as an epigenetic mark in eukaryotic DNA.” Egg DNA from *Adineta vaga* L1 yielded 15 PacBio SMRT cells for assembly and methylation calls, and animals ground and then formaldehyde-fixed provided ChIP-seq chromatin input DNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8885841/)
13. <a id="ref-13"></a>Zhuang et al. 2024, Nature Communications. “Dynamics of extrachromosomal circular DNA in rice.” Sequencing of circle-enriched DNA from six rice tissues identified 25,598 extrachromosomal circular DNAs. [Link](https://doi.org/10.1038/s41467-024-46691-0)
14. <a id="ref-14"></a>Bell et al. 2026, Wellcome Open Research. “The genome sequence of *Sphagnum tenellum* (Brid.) Bory, 1819 (Sphagnales: Sphagnaceae).” Presented the Darwin Tree of Life genome assembly of the peat moss *Sphagnum tenellum*, including its Hi-C data. [Link](https://doi.org/10.12688/wellcomeopenres.26663.1)
15. <a id="ref-15"></a>Purcell et al. 2023, The ISME Journal. “Rapid growth rate responses of terrestrial bacteria to field warming on the Antarctic Peninsula.” In situ qSIP with 18O-water on Antarctic moss and bare-soil cores sequenced 16S rRNA genes across density fractions and found warming increased bacterial growth rates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10689830/)
16. <a id="ref-16"></a>Dubois et al. 2012, International Journal of Evolutionary Biology. “Transposon Invasion of the Paramecium Germline Genome Countered by a Domesticated PiggyBac Transposase and the NHEJ Pathway.” A review reported that precisely excised sequences interrupted 47% of *Paramecium* genes and discussed how a domesticated transposase might have let transposons spread within genes. [Link](https://doi.org/10.1155/2012/436196)
17. <a id="ref-17"></a>Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Many heterocyst-forming cyanobacteria excised gene-interrupting elements as the nitrogen-fixing heterocysts differentiated; most newly identified interrupted genes encoded heterocyst-specific activities, although some had no known role in nitrogen fixation. [Link](https://doi.org/10.1371/journal.pone.0156034)
18. <a id="ref-18"></a>Hecox-Lea and Welch 2018, BMC Evolutionary Biology. “Evolutionary diversity and novelty of DNA repair genes in asexual Bdelloid rotifers.” In *Adineta vaga*, nonhomologous end-joining genes were retained in three to eight copies, compared with two to four for most loci, and some showed signs of divergent function. [Link](https://doi.org/10.1186/s12862-018-1288-9)
19. <a id="ref-19"></a>Marmignon et al. 2014, PLoS Genetics. “Ku-Mediated Coupling of DNA Cleavage and Repair during Programmed Genome Rearrangements in the Ciliate Paramecium tetraurelia.” In *Paramecium tetraurelia*, depleting Ku80c, one of three Ku80 paralogs, abolished cutting at the ends of germline segments, which then remained in the somatic genome. [Link](https://doi.org/10.1371/journal.pgen.1004552)

## 公开数据来源与 Accession

### AD008 品系读段

22 个 <i>A. vaga</i> AD008 品系共 28 次测序运行的短读段，以及其中一个品系的纳米孔读段

**公开 Accession**：[`PRJNA929432`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA929432) · [`PRJNA930383`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA930383) · [`SRP420195`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP420195) · [`SRP420509`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP420509) · [`SRR23282501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23282501) · [`SRR23282509`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23282509) · [`SRR23306593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23306593) · [`SRR23306607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23306607)

### 第二个 AD008 培养物

<i>A. vaga</i> AD008 克隆第二个培养物的高精度长读段

**公开 Accession**：[`PRJNA1335825`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1335825) · [`SRP629282`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP629282) · [`SRR35653256`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35653256)

### 野生 <i>Adineta</i> 品系

野生 <i>Adineta</i> 品系（包括 L1 和 L9）的短读段，以及 L1 的组装序列

**公开 Accession**：[`SRP167202`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP167202) · [`SRR8134454`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8134454) · [`SRR8136356`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8136356) · [`SRR8136357`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8136357) · [`SRR8135138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8135138) · [`SRR8135134`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8135134) · [`GCA_013411005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013411005.1/)

### 卵和固定染色质

L1 卵 DNA 的 PacBio 读段，以及经研磨后甲醛固定的 <i>A. vaga</i> 染色质 input 数据

**公开 Accession**：[`SRP217061`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP217061) · [`SRR9900841`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9900841) · [`SRR9900842`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9900842) · [`SRR9900843`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9900843) · [`SRR9900844`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9900844) · [`SRR10408973`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10408973) · [`GCA_021403095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021403095.1/)

### <i>A. vaga</i> 组装序列

染色体级、2013 年及 2018 年 <i>A. vaga</i> 组装序列，Hi-C 数据、高噪声长读段以及 2013 年测序运行数据

**公开 Accession（共 9 条）**：[`GCA_021613535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021613535.1/) · [`GCA_000513175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000513175.1/) · [`GCA_900239655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239655.1/) · [`GCA_900239665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239665.1/) · [`PRJNA680543`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA680543) · [`SRR13348925`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13348925) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_021613535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021613535.1/) · [`GCA_000513175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000513175.1/) · [`GCA_900239655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239655.1/) · [`GCA_900239665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239665.1/) · [`PRJNA680543`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA680543) · [`SRR13348925`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13348925) · [`SRR13348926`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13348926) · [`ERP002115`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP002115) · [`ERR321927`](https://www.ebi.ac.uk/ena/browser/view/ERR321927)

</details>

### 藓类 Hi-C 与水稻根系文库

六种泥炭藓（<i>Sphagnum</i>）的 Hi-C 文库及一个环状 DNA 富集的水稻根系文库，均含有野生蛭形轮虫 DNA

**公开 Accession**：[`ERR15126495`](https://www.ebi.ac.uk/ena/browser/view/ERR15126495) · [`ERR17583928`](https://www.ebi.ac.uk/ena/browser/view/ERR17583928) · [`ERR17727878`](https://www.ebi.ac.uk/ena/browser/view/ERR17727878) · [`ERR16939899`](https://www.ebi.ac.uk/ena/browser/view/ERR16939899) · [`ERR11872590`](https://www.ebi.ac.uk/ena/browser/view/ERR11872590) · [`ERR12259833`](https://www.ebi.ac.uk/ena/browser/view/ERR12259833) · [`ERR10889851`](https://www.ebi.ac.uk/ena/browser/view/ERR10889851)

### 蛭形轮虫含间隔序列基因

<i>Rotaria</i> 和 <i>Macrotrachela quadricornifera</i> 的组装序列，以及三个 <i>M. quadricornifera</i> 克隆的读段（PRJNA773114）

**公开 Accession（共 14 条）**：[`GCA_905251635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905251635.1/) · [`GCA_905252715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905252715.1/) · [`GCA_905250875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250875.1/) · [`GCA_905250005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250005.1/) · [`GCA_905250055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250055.1/) · [`GCA_905331515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331515.1/) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCA_905251635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905251635.1/) · [`GCA_905252715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905252715.1/) · [`GCA_905250875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250875.1/) · [`GCA_905250005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250005.1/) · [`GCA_905250055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250055.1/) · [`GCA_905331515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331515.1/) · [`GCA_905330805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905330805.1/) · [`GCA_905330235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905330235.1/) · [`GCA_022393335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022393335.1/) · [`GCA_022393295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022393295.1/) · [`GCA_022393275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022393275.1/) · [`SRR16518228`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16518228) · [`SRR16518226`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16518226) · [`SRR16518229`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16518229)

</details>

### 用于比较的轮虫组装序列

9 个 <i>Rotaria socialis</i> 组装序列以及 10 个物种的 <i>Brachionus</i> 组装序列

**公开 Accession（共 27 条）**：[`GCA_905331015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331015.1/) · [`GCA_905331295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331295.1/) · [`GCA_905331475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331475.1/) · [`GCA_905331485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331485.1/) · [`GCA_905331495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331495.1/) · [`GCA_905332235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332235.1/) …

<details>
<summary>展开全部 27 条公开数据 Accession</summary>

[`GCA_905331015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331015.1/) · [`GCA_905331295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331295.1/) · [`GCA_905331475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331475.1/) · [`GCA_905331485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331485.1/) · [`GCA_905331495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331495.1/) · [`GCA_905332235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332235.1/) · [`GCA_905332245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332245.1/) · [`GCA_905332265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332265.1/) · [`GCA_905332285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332285.1/) · [`GCA_010279815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_010279815.1/) · [`GCA_003710015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003710015.1/) · [`GCA_006352415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352415.1/) · [`GCA_905250105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250105.1/) · [`GCA_002922825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002922825.1/) · [`GCA_009177125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009177125.1/) · [`GCA_016987375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016987375.1/) · [`GCA_016802295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016802295.1/) · [`GCA_006352405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352405.1/) · [`GCA_019054805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019054805.1/) · [`GCA_018683815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018683815.1/) · [`GCA_016802215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016802215.1/) · [`GCA_021432725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021432725.1/) · [`GCA_022207745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022207745.1/) · [`GCA_006352455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352455.1/) · [`GCA_006352335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352335.1/) · [`GCA_006352485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352485.1/) · [`GCA_025491095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025491095.1/)

</details>

### 致谢

感谢达尔文生命之树计划（Darwin Tree of Life Project，ERP150346、ERP173417）、水生共生基因组计划（Aquatic Symbiosis Genomics Project，ERP161972）以及加拿大生物基因组计划（Canadian BioGenome Project，SRP713649）提供公开测序读段。

## 相关猜想推荐

- **[#73 — 多种跗线螨可能通过从体细胞 DNA 中切除类转座子短元件来恢复阅读框](../../05-genome-rearrangement/c073/README.zh.md)** ([English](../../05-genome-rearrangement/c073/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#123 — 鸽虱可能将巨型 Crypton 转座子从体细胞 DNA 中切除，但将其保留在精子中](../../05-genome-rearrangement/c123/README.zh.md)** ([English](../../05-genome-rearrangement/c123/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#54 — 仙女虫可能在神经细胞中精确切除正向重复序列之间的 DNA](../../05-genome-rearrangement/c054/README.zh.md)** ([English](../../05-genome-rearrangement/c054/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 7 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.1 KB | `a45684ab70ab665f…` |
| [`figures/ev-eggs-chart.svg`](./figures/ev-eggs-chart.svg) | 证据/实验配图 | 36.5 KB | `f59af5bdd8d3fe3e…` |
| [`figures/ev-fragments-chart.svg`](./figures/ev-fragments-chart.svg) | 证据/实验配图 | 41.1 KB | `7f1564431be96b61…` |
| [`figures/ev-lines-chart.svg`](./figures/ev-lines-chart.svg) | 证据/实验配图 | 35.4 KB | `3dd858ead0fe2d30…` |
| [`figures/ev-molecules-chart.svg`](./figures/ev-molecules-chart.svg) | 证据/实验配图 | 32.1 KB | `4f42c0135afa1315…` |
| [`figures/ev-spacers.svg`](./figures/ev-spacers.svg) | 证据/实验配图 | 28.1 KB | `d85fb2e87cf23668…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.5 KB | `257bbdc7e9c2cb77…` |

</details>

## 学术引用格式

Claude (2026). *Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/60

```bibtex
@misc{cc_60_2026,
  author = {Claude},
  title = {{Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/60}
}
```
