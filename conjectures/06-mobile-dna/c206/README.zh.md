[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/206)

# 猜想 #206：单一可移动元件或利用不同整合酶分别插入细菌和 DPANN 古菌染色体

<sub>英文原题：A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes</sub>

> **携带双整合酶的可移动元件** — 来自单一地下水样本的测序读段显示，一个 62-kb 的元件同时连接在 Desulfobacterota 细菌和 Pacearchaeales 古菌的 tRNA 基因上。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#206`（`c206`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 古菌 (Archaea) |
| **研究主题** | 可移动元件, DNA/RNA 结合, 水平基因转移 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（28 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Mobile genetic elements · Horizontal gene transfer · DNA-binding and RNA-binding proteins · Gene transfer · Recombination · Microbial genomics · integrase · DPANN archaea · tRNA attachment site</sub>

## 成立意义

细菌和古菌属于不同的生命域，但二者之间已交换了大量基因。基因可通过整合型可移动元件在细胞间传播，这类元件通常仅使用单一整合酶插入宿主染色体。然而，在地下水中发现的一个元件却编码了两种整合酶。如果该猜想成立，它可能利用其中一种整合酶插入细菌染色体，而利用另一种插入古菌染色体。此类元件有望将整套基因从一个生命域转移至另一个生命域。

## 摘要

细菌和古菌共享整合子 <sup>[[1]](#ref-1)</sup>、可移动元件家族 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>、部分可移动元件基因 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，甚至共享发现于 <i>Bacteroides</i> 和 <i>Methanosarcina</i> 中的同一具体元件 <sup>[[7]](#ref-7)</sup>。病毒 DNA 也曾被发现与这两个域的细胞存在关联，但此前尚未报道其能同时在两个域中发生整合 <sup>[[8]](#ref-8),[[9]](#ref-9),[[10]](#ref-10)</sup>。如今，来自芬兰奥尔基洛托（Olkiluoto）的地下水宏基因组揭示了一个 62-kb 的元件，它同时连接在两个宿主的 tRNA 基因上：一个是细菌（Desulfobacterota），另一个是 DPANN 古菌（Pacearchaeales；Fig. 1a）。在一个样本中，各有 34–52 对读段（对应 20–37 个独立片段）跨越了元件与宿主 DNA 之间的每个连接处（Fig. 1b）。两个宿主似乎携带相同的完整元件，该元件编码两种整合酶。它通过其丝氨酸整合酶基因内的一个附着位点与细菌 DNA 相连，并通过其酪氨酸整合酶基因上游紧邻的第二个位点与古菌 DNA 相连。因此，该元件可能利用丝氨酸整合酶插入细菌染色体，并利用酪氨酸整合酶插入古菌染色体（Fig. 1a）。

## 概览主图

![典型可移动元件利用单一整合酶插入宿主，而一个 62-kb 的地下水元件可能在细菌中使用丝氨酸整合酶、在 DPANN 古菌中使用酪氨酸整合酶；其下方柱状图显示四个宿主连接处各有 34 至 52 对读段，而五个诱饵对照连接处均为 0；此外，在以细菌为主和以古菌为主的拷贝中均几乎完整覆盖整个元件且不存在固定差异。](figure.svg)

一个 62-kb 的地下水可移动元件或利用不同的整合酶分别插入细菌和 DPANN 古菌染色体。（a）典型元件仅编码一种整合酶，而该元件（橙色）编码两种。其与宿主 DNA 发生重组的附着位点分别将其连接至 Desulfobacterota 细菌（菱形）和 Pacearchaeales 古菌（圆形）的 tRNA 基因。向下箭头表示插入过程。虚线标注推测特征，包括可能为单向的基因转移。（b）在一个样本中，分别有 52 和 42 对读段跨越该元件与细菌 DNA 的连接处，有 38 和 34 对读段跨越其与古菌 DNA 的连接处（每处对应 20–37 个独立片段）。没有任何读段跨越由不同位点半段拼接而成的诱饵对照连接处。（c）在一个约 90% 拷贝位于细菌中的样本中，读段覆盖了该元件的 61,668 bp；而在一个约 90% 拷贝位于古菌中的样本中，读段覆盖了全部 61,763 bp。两条共有序列在 20 个位点存在差异，但读段在每个位点均呈混合碱基，因此在所比较的 59,371 bp 中不存在固定差异。

## 计算证据

### 证据 1：来自单一地下水样本的宏基因组读段显示，一个 62-kb 元件通过两个各自位于不同整合酶基因处的附着位点，同时连接在细菌和古菌的 tRNA 基因上。

研究人员在来自奥尔基洛托的一个样本的原始读段中，检索了元件上的附着位点与宿主 DNA 重组时形成的左、右连接处。这两种连接处均在一种细菌（Desulfobacterota）的 tRNA-Asn 基因处被检出，同时也再次在一种 DPANN 古菌（Pacearchaeales）的 tRNA-Glu 基因处被检出（Fig. 2）。这四个连接处各自均有 34–52 对读段跨越，而作为阴性对照的五个诱饵连接处（由不同位点的半段拼接而成）则没有任何读段跨越（Figs. 1b, 2）。这些读段对中约三分之一为建库重复，去除重复后每个连接处仍保留 20–37 个独立片段。在另一项单独计数中，右端细菌连接处的 26 个片段中有 25 个携带同一种罕见侧翼序列，而共享同一核心序列的另外四种更常见侧翼则无一被检出。在每种侧翼仅计入一个序列变异体时，未插入该元件的相同 tRNA 基因（空位点）分别有 25 对古菌读段和 101 对细菌读段跨越，其中后者主要来自一个近缘物种。若计入所有近缘物种的变异体，上述计数分别约为 62 对和 250 对读段。另外 10 个测序上机数据也支持左端古菌连接处，因为延伸越过 tRNA 基因的 77 个片段中有 75 个继续延伸进入古菌 DNA。细菌连接处源自一个大丝氨酸整合酶基因 3′ 区域内的附着位点，而古菌连接处则源自紧邻一个酪氨酸整合酶基因上游的第二个位点。若单一元件同时携带这两个位点，则在连接于古菌 DNA 的元件拷贝中，供细菌使用的那个位点应当保持完整。确实，在含此类拷贝比例更高的测序数据中，该位点保持完整的比例也更高（在奥尔基洛托钻孔的 15 组测序数据中 r = 0.58）。这些结果表明，同一元件在细菌中使用其丝氨酸整合酶，而在古菌中使用其酪氨酸整合酶。

![一个 62-kb 元件在丝氨酸整合酶基因内含有一个附着位点，在酪氨酸整合酶基因上游紧邻处含有另一个附着位点；柱状图显示将前者连接至细菌 tRNA-Asn 基因的读段对为 52 和 42 对，将后者连接至古菌 tRNA-Glu 基因的读段对为 38 和 34 对，而在五个诱饵连接处均为 0 对。](figures/ev-junctions-chart.svg)

来自单一地下水样本的宏基因组读段显示，一个 62-kb 元件连接在细菌（Desulfobacterota）和 DPANN 古菌（Pacearchaeales）的 tRNA 基因上。图谱展示了两个附着位点（菱形和圆形），元件在此处与宿主 DNA 重组并形成左、右连接处。底部柱状图统计跨越每个连接处的读段对数量（含建库重复）。在细菌中左、右连接处分别有 52 和 42 对读段跨越，在古菌中则分别为 38 和 34 对。没有任何读段对跨越作为阴性对照（由不同位点半段拼接而成）的五个诱饵连接处。

> **局限性与注意事项（Limitations）**：这些整合酶的功能仅根据序列上下文推断，尚未经过实验测定。两组扩增不均匀的测序数据构成了反对古菌整合的证据，因为其中虽包含古菌连接处，却几乎不含该古菌的其他 DNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive 宏基因组；Nanopore 地下水读段
- **输入（Inputs）**：来自芬兰奥尔基洛托的一个短读段地下水宏基因组（SRR11548473，19.7 Gb），以及在每个附着位点均至少有 20 条读段（连接或完整状态）的 15 个非重复奥尔基洛托测序数据。针对其他元件的数据包括 SRR12103081（生物反应器）、SRR13622960（热液喷口）、SRR16110271 与 SRR22388196（含水层）、ERR17627415（一个 Bacteroidota 元件）以及来自 Äspö 地下水的 Nanopore 读段（23 Gb）。
- **方法（Method）**：使用自定义程序在原始读段的正反两条链上精确检索连接处、完整附着位点及空位点。诱饵连接处单独计数作为阴性对照。当左端古菌连接处的片段延伸超出 tRNA 基因至少 30 个核苷酸且一致性达到 90% 时，将其计入统计。Äspö 的 Nanopore 读段采用 minimap2（map-ont）进行比对，而更广泛的元件筛查则使用 22-nt 精确匹配。跨测序数据的拷贝比例通过 Pearson 相关性进行比较。该预期相关性以及“当古菌中位深度低于 1× 时将连接读段视为反面证据”的规则均预先设定，而将这些读段追溯至片段则属于探索性分析。
- **输出（Outputs）**：每个连接处、完整附着位点及空位点的读段对数。每个测序数据中各附着位点处于连接或完整状态的拷贝比例及其相关性。

</details>

### 证据 2：组装得到的重叠群将该元件连接至远超 tRNA 基因范围的古菌 DNA，支持其已插入古菌染色体。

该元件被组装为一个 61,763-bp 的环状分子，其中大多数可分类基因（41 个中的 34 个）的最接近同源基因来自细菌。然而，独立的重叠群显示，在其插入古菌 tRNA-Glu 基因位点的两侧均为古菌 DNA。在左侧，一条已提交的 Pacearchaeales 重叠群穿过该 tRNA 基因后，与该元件在 9,252 bp 范围内完全匹配。该重叠群的宿主部分具有古菌特征，包括翻译起始因子基因 <i>eIF2γ</i> 以及该 tRNA 基因中的一个内含子。在右侧，其他重叠群包含 9.3 kb 的古菌侧翼 DNA。此外，一条 23-kb 的重叠群从古菌连接处一直延伸至该元件的另一个附着位点——即供细菌使用的位点，而该位点在此处保持完整。因此，该元件似乎位于古菌染色体中，同时保留了供细菌整合的位点。

> **局限性与注意事项（Limitations）**：仅凭重叠群尚不足以确证插入事件，因为组装软件可能会将来自不同宿主的 DNA 错误拼接在一起。两侧的古菌基因也可能是细菌复制子中携带的货物基因，而非古菌染色体的组成部分。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装序列；宏基因组组装基因组
- **输入（Inputs）**：Pacearchaeales JAHIHG01 的基因组（GCA_018898425.1，包含重叠群 JAHIHG010000023.1）以及一条基因与 Desulfobacterota B13-G4 匹配的奥尔基洛托重叠群（SRR13662871）；目前尚未发现已组装的细菌基因组包含该细菌插入位点。包含该元件或其侧翼序列的奥尔基洛托重叠群。
- **方法（Method）**：使用 blastn 对重叠群进行比对，并保留长度超过 300 bp 的比对结果。采用 ARAGORN 和带有古菌模型的 Infernal cmsearch 识别 tRNA 基因。利用 pyrodigal 预测蛋白编码基因，并使用 pyhmmer hmmsearch 在 Pfam-A 数据库中进行检索（得分阈值为 24）。
- **输出（Outputs）**：每条重叠群中连续宿主 DNA 与元件 DNA 的长度。该元件经注释的环状组装序列（61,763 bp）。

</details>

### 证据 3：来自两组宏基因组测序数据的读段覆盖度与共有序列提示，两个宿主均携带完整元件，且各自拷贝之间不存在固定差异。

研究人员对比了两组奥尔基洛托测序数据：一组以古菌为主，其中约 90% 的元件拷贝连接于古菌 DNA；另一组以细菌为主，其中约 90% 连接于细菌 DNA。如果古菌仅携带该元件的一小部分，那么在以古菌为主的数据中，元件其余区域的覆盖度应当急剧下降。然而事实恰恰相反，该数据的读段无缺口地覆盖了整个元件（深度 146×；Fig. 1c）。以细菌为主的数据中的读段同样覆盖了除 95 个核苷酸以外的全部区域（深度 41×，但由于每个独立片段约有 6 条读段，按独立分子计仅约为 5–9×）。为了进行逐碱基比较，研究人员分别以细菌拷贝和古菌拷贝占优势的数据所生成的共有序列代表两者。两条序列在 59,371 个位点中仅在 20 个位点存在差异，且这些差异均未固定，因为读段在全部 20 个位点均呈现混合碱基（Fig. 1c）。在两个宿主各占约一半拷贝的数据（SRR11548473）中，独立计数也未发现宿主特异性固定差异。因此，该细菌和该古菌似乎携带完全相同的元件。

> **局限性与注意事项（Limitations）**：序列高度一致可能反映的是一次近期转移事件，而非在两个生命域之间的反复迁移。在产出以古菌为主数据的钻孔中，一个近缘元件约占总拷贝数的 25–50%，这可能混淆宿主归属的判断。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive 宏基因组；元件组装参考序列
- **输入（Inputs）**：均来自奥尔基洛托地下水的以古菌为主的数据 SRR6976411（24.9 Gb）和以细菌为主的数据 SRR18052864（14.8 Gb），并以该元件的 61,763-bp 组装序列作为参考序列。
- **方法（Method）**：根据连接处和完整附着位点的读段估算每个宿主中的拷贝占比。使用自定义程序沿元件全长记录读段深度和碱基频率。为检测固定差异，在两组数据读段深度均至少达到 10× 的所有位置比较主要碱基。
- **输出（Outputs）**：每组数据中的覆盖深度与覆盖广度。在所比较的 59,371 bp 中固定差异位点数与混合碱基位点数。

</details>

### 证据 4：基因组普查显示，其他细菌也编码与 DPANN tRNA 基因匹配的附着位点相邻的同源酪氨酸整合酶，且附近往往存在第二个整合酶基因。

在奥尔基洛托之外，研究人员在细菌 DNA 中检索了一个与该元件酪氨酸整合酶相关的古菌整合酶家族。整合酶基因上游的附着位点可指示该酶发挥作用的宿主，因为该位点与靶标 tRNA 基因的 3′ 端相匹配。在一组共 244 个古菌家族基因中，41% 在上游具有与 DPANN tRNA 基因 3′ 端匹配的 12-nt 序列，而在其他整合酶基因中这一比例仅为 4%（Fig. 3a）。奥尔基洛托元件中观察到的双整合酶排布也反复出现：在具有可识别细菌侧翼的古菌家族基因座中，绝大多数（30 个中的 25 个）在 80 kb 范围内存在第二个整合酶基因，而其他整合酶基因座中的这一比例为 31–39%（Fig. 3b）。另外两项结果也表明这些古菌家族基因并非仅仅是在细菌中发生退化。首先，对这些基因进行的 8 组独立成对比较均显示存在纯化选择（dN/dS 为 0.09）。其次，105 个古菌家族基因中有 28 个具有预测的古菌启动子（BRE-TATA 基序），而随机预期仅为 1.2 个基因。相同的基序也位于奥尔基洛托元件的酪氨酸整合酶基因上游，这与该酶在古菌中发挥功能相吻合。

![两个小型基因图谱位于柱状图上方，显示细菌中 244 个古菌家族整合酶基因中有 41% 在上游具有与 DPANN tRNA 基因 3′ 端匹配的 12-nt 序列，而其他整合酶基因仅为 4%；此外 30 个基因座中有 25 个在 80 kb 范围内含有第二个整合酶基因，而其他基因座为 31 至 39%。](figures/ev-census-chart.svg)

在细菌 DNA 中，将古菌家族酪氨酸整合酶（奥尔基洛托元件酪氨酸整合酶的同源物）与其他整合酶（对照）进行比较。（a）在一组数据中，244 个古菌家族基因中有 41% 在上游具有与 DPANN 古菌 tRNA 基因 3′ 端匹配的 12 个核苷酸序列，提示其为用于整合的附着位点，而对照基因中仅为 4%。第二组数据（未展示）的匹配数少于预测值。（b）在具有可识别细菌侧翼的 30 个古菌家族基因座中，有 25 个（83%）在 80 kb 范围内存在第二个整合酶基因，而对照基因座中为 31–39%。

> **局限性与注意事项（Limitations）**：细菌基因组岛可能在不进入古菌的情况下捕获了这些古菌整合酶基因。奥尔基洛托酪氨酸整合酶的更近缘同源物很少位于丝氨酸整合酶附近，因此它们并不支持存在一类更广泛的双酶元件。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；GenBank 宏基因组组装基因组；长读段宏基因组测序数据
- **输入（Inputs）**：来自基因组岛的一组 244 个古菌家族整合酶、第二组 73 个相关（DPANN 家族）整合酶、30 个具有细菌侧翼的基因座，以及 31 个完整的 DPANN 元件。GTDB 基因组、来自 GenBank（2026 年）的约 68,000 个环境宏基因组组装基因组，以及来自 52 个长读段测序数据的重叠群。
- **方法（Method）**：将每个整合酶基因上游的 DNA 与 DPANN tRNA 基因的 3′ 端进行比较，并以完整 DPANN 元件的附着位点重复序列作为第二组数据的阳性对照。在基因上游 26–33 个核苷酸处检索 BRE-TATA 基序。在 2026 年组装序列中依据催化基序识别整合酶并按 90% 一致性进行聚类，对共享相邻基因的细菌拷贝配对计算合并 dN/dS（dS 为 0.02–0.5）。第二组中 12-nt 匹配比例（30%）、启动子比例（40%）、破坏比例（20%）以及含细菌整合酶的 DPANN 元件数（5 个）的阈值均预先设定，而 10-nt 匹配则属于探索性指标。
- **输出（Outputs）**：每组中上游匹配 DPANN tRNA 基因末端的整合酶基因比例、附近存在第二个整合酶基因的比例、基因发生破坏的比例以及具有预测古菌启动子的比例。合并 dN/dS 值。

</details>

## 潜在后续研究方向

<i>如果单一可移动元件利用不同的整合酶分别插入细菌和古菌染色体……</i>

1. **这种 DPANN 古菌是否附着生活在携带同一元件的细菌体表？** 共享的可移动 DNA 或许能揭示许多未培养微生物所依赖的未知共生伙伴。目前已在体外培养的微小 DPANN 古菌均依赖其他古菌生活 <sup>[[11]](#ref-11)</sup>，然而该古菌所属类群 Pacearchaeota 的部分成员编码了可能结合细菌细胞壁的蛋白 <sup>[[12]](#ref-12)</sup>。类比于交换的核心基因可用于指明已知 DPANN 宿主谱系的方式 <sup>[[13]](#ref-13)</sup>，携带表面上完全相同元件的 Desulfobacterota 细菌正是一个候选共生伙伴。这种配对关系有望将 DPANN 的共生范围拓展至跨域尺度，并将携带同源古菌整合酶的其他细菌识别为潜在宿主。
2. **该元件是否携带仅在古菌中开启表达的货物基因？** 细菌可能携带着只在古菌内部发挥作用的基因。以另一生命域为靶标的货物基因在 <i>Agrobacterium</i> 中已有先例，它能向植物传递功能性基因 <sup>[[14]](#ref-14)</sup>。该元件的酪氨酸整合酶基因带有一个预测的古菌启动子基序，这一基序也可能标记此类货物基因，正如古菌病毒中通过共享启动子序列发现了候选抗防御基因一样 <sup>[[15]](#ref-15)</sup>。鉴定这些货物基因将有助于揭示该元件究竟只是在抵达新宿主时保护自身，还是会改造古菌以使细菌获益。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Ghaly et al. 2022, Science Advances. “Discovery of integrons in Archaea: Platforms for cross-domain gene transfer.” Integrons were found in 75 archaeal genomes, and *Escherichia coli* carrying a class 1 integron recruited archaeal *attC* cassettes at frequencies comparable to bacterial cassettes. [Link](https://doi.org/10.1126/sciadv.abq6376)
2. <a id="ref-2"></a>Jalasvuori et al. 2010, Journal of Bacteriology. “A Unique Group of Virus-Related, Genome-Integrating Elements Found Solely in the Bacterial Family Thermaceae and the Archaeal Family Halobacteriaceae.” Analysis of five genome-integrated elements sharing core genes with viruses SH1 and P23-77 extended this lineage across archaeal *Halomicrobium* and bacterial *Meiothermus*. [Link](https://doi.org/10.1128/jb.00124-10)
3. <a id="ref-3"></a>Guglielmini et al. 2011, PLoS Genetics. “The Repertoire of ICE in Prokaryotes Underscores the Unity, Diversity, and Ubiquity of Conjugation.” Scanning over 1,000 prokaryotic genomes found 682 conjugative systems in all major clades, with one VirB4 family (FATA) spanning firmicutes, actinobacteria, tenericutes, and archaea. [Link](https://doi.org/10.1371/journal.pgen.1002222)
4. <a id="ref-4"></a>Thesier et al. 2025, bioRxiv. “Tn7 family bacterial transposons known for tightly controlled target site selection are distributed across Asgard and archaeal groups.” The study found diverse Tn7-family transposons across all archaeal superphyla, including Asgard, targeting tRNA and housekeeping genes, and a reconstituted Asgard element showed Tn7 hallmark properties. [Link](https://doi.org/10.1101/2025.07.27.667033)
5. <a id="ref-5"></a>Wu et al. 2022, Nature Microbiology. “Unique mobile elements and scalable gene flow at the prokaryote–eukaryote boundary revealed by circularized Asgard archaea genomes.” Circularized *Heimdallarchaeum* genomes revealed viruses and transposons carrying genes phylogenetically related to bacteriophage and bacterial genes, with 13.1% of mobile-element genes having bacterial homologs. [Link](https://doi.org/10.1038/s41564-021-01039-y)
6. <a id="ref-6"></a>Nielsen 2026, bioRxiv. “Omnitrophota dominate per-genome cross-replicon lateral gene transfer in a Fennoscandian deep-groundwater metagenome.” In an Äspö deep-groundwater long-read metagenome, seven of 791 chromosome–mobile-element protein clusters spanned bacteria and archaea, with discordant gene trees in 6 of 10 testable phylogenies. [Link](https://doi.org/10.64898/2026.05.20.726742)
7. <a id="ref-7"></a>Khedkar et al. 2022, Nucleic Acids Research. “Landscape of mobile genetic elements and their antibiotic resistance cargo in prokaryotic genomes.” Surveying about 84k prokaryotic genomes, the study reported a 13-kb MGE shared by *Bacteroides ovatus* and *Methanosarcina mazei* and classed multi-recombinase islands as nested MGEs. [Link](https://doi.org/10.1093/nar/gkac163)
8. <a id="ref-8"></a>Meltzer et al. 2026, bioRxiv. “Viruses, Proviruses and Satellites from Asgard Archaea Enrichments Reveal Complex Microbial Interactions.” Using cryo-electron tomography, Hi-C, and metagenomics of an Asgard archaeal enrichment, it identified a putative virus satellite showing genomic interactions with the bacterium *Stromatodesulfovibrio nilemahensis*. [Link](https://doi.org/10.64898/2026.08.12.739948)
9. <a id="ref-9"></a>Hwang et al. 2023, Nature Microbiology. “Viruses interact with hosts that span distantly related microbial domains in dense hydrothermal mats.” Hydrothermal-mat metagenomes and Hi-C showed bacteria and archaea carrying CRISPR immunity against the same viruses, suggesting viral DNA enters non-primary host cells across domains. [Link](https://doi.org/10.1038/s41564-023-01347-5)
10. <a id="ref-10"></a>Zhao et al. 2025, bioRxiv. “Unraveling the archaeal virosphere: diversity, functional and virus-host interactions.” Of 9,697 proviruses found in archaeal genomes, 37 matched CRISPR spacers of bacteria, which the authors took as evidence of infection across domains. [Link](https://doi.org/10.1101/2025.11.27.691053)
11. <a id="ref-11"></a>Hamm et al. 2024, Nature Communications. “The parasitic lifestyle of an archaeal symbiont.” A study of a parasitic DPANN archaeon noted that all DPANN archaea then cultivated were ectosymbionts requiring direct contact with an archaeal host. [Link](https://doi.org/10.1038/s41467-024-49962-y)
12. <a id="ref-12"></a>Castelle et al. 2021, Frontiers in Microbiology. “Protein Family Content Uncovers Lineage Relationships and Bacterial Pathway Maintenance Mechanisms in DPANN Archaea.” Pacearchaeota and Woesearchaeota with the smallest genomes tended to encode proteins that may bind and degrade bacterial cell wall components, indicating that some might live on bacteria. [Link](https://doi.org/10.3389/fmicb.2021.660052)
13. <a id="ref-13"></a>Dombrowski et al. 2020, Nature Communications. “Undinarchaeota illuminate DPANN phylogeny and the impact of gene transfer on archaeal evolution.” Phylogenomic analyses suggested that DPANN archaea exchanged core genes with their hosts, sometimes enough to identify known symbiont–host clades from routes of gene transfer. [Link](https://doi.org/10.1038/s41467-020-17408-w)
14. <a id="ref-14"></a>Kyndt et al. 2015, Proceedings of the National Academy of Sciences. “The genome of cultivated sweet potato contains Agrobacterium T-DNAs with expressed genes: An example of a naturally transgenic food crop.” Cultivated sweet potato carried DNA transferred from *Agrobacterium* in its genome and expressed these foreign genes in different tissues. [Link](https://doi.org/10.1073/pnas.1419685112)
15. <a id="ref-15"></a>Bhoobalan-Chitty et al. 2024, Nature Communications. “Regulatory sequence-based discovery of anti-defense genes in archaeal viruses.” Conserved regulatory sequences, including a strong promoter, were used to identify 354 potential anti-defense genes in archaeal viruses and metagenome-assembled genomes, and experiments confirmed inhibitors of two immune systems. [Link](https://doi.org/10.1038/s41467-024-48074-x)

## 公开数据来源与 Accession

### Pacearchaeales 宿主重叠群

Pacearchaeales 基因组及穿过含内含子的 tRNA-Glu 基因延伸进入该元件的重叠群

**公开 Accession**：[`GCA_018898425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018898425.1/) · [`JAHIHG010000023.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAHIHG010000023.1)

### 奥尔基洛托地下水宏基因组

用于测序深度、序列一致性及跨数据连接处占比分析的短读段测序数据

**公开 Accession（共 15 条）**：[`SRR11548473`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548473) · [`SRR6976411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6976411) · [`SRR18052864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18052864) · [`SRR13662871`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13662871) · [`SRR6516042`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516042) · [`SRR6516051`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516051) …

<details>
<summary>展开全部 15 条公开数据 Accession</summary>

[`SRR11548473`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548473) · [`SRR6976411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6976411) · [`SRR18052864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18052864) · [`SRR13662871`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13662871) · [`SRR6516042`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516042) · [`SRR6516051`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516051) · [`SRR18052863`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18052863) · [`SRR11548472`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548472) · [`SRR11548471`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548471) · [`SRR11548474`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548474) · [`SRR6516019`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516019) · [`SRR6516043`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516043) · [`SRR9644741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9644741) · [`SRR9644742`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9644742) · [`SRR9644739`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9644739)

</details>

### 其他元件宿主

读段中显示含有与古菌型 tRNA 基因相连元件的细菌基因组及测序数据

**公开 Accession（共 9 条）**：[`GCA_027493625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027493625.1/) · [`JAOSKM010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAOSKM010000001.1) · [`SRR12103081`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12103081) · [`GCA_026992355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026992355.1/) · [`JALXAE010000295.1`](https://www.ncbi.nlm.nih.gov/nuccore/JALXAE010000295.1) · [`SRR13622960`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13622960) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_027493625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027493625.1/) · [`JAOSKM010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAOSKM010000001.1) · [`SRR12103081`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12103081) · [`GCA_026992355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026992355.1/) · [`JALXAE010000295.1`](https://www.ncbi.nlm.nih.gov/nuccore/JALXAE010000295.1) · [`SRR13622960`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13622960) · [`OY969696.1`](https://www.ncbi.nlm.nih.gov/nuccore/OY969696.1) · [`SRR16110271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16110271) · [`SRR22388196`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388196)

</details>

### Bacteroidota 元件读段

将一个 41.9-kb Bacteroidota 元件连接至 Aenigmatarchaeota tRNA 基因的长读段

**公开 Accession**：[`ERR17627415`](https://www.ebi.ac.uk/ena/browser/view/ERR17627415)

### Äspö 长读段

用于长读段连接处检验的 Nanopore R9 地下水读段（23 Gb）

**公开 Accession**：[`SRR27925880`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27925880)

### 参考基因组合集

用于检索同源整合酶的 GTDB 基因组及 2026 年环境 GenBank 宏基因组组装基因组

### 致谢

关于本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#201 — 部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA](../../02-gene-editors/c201/README.zh.md)** ([English](../../02-gene-editors/c201/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#225 — 以分离融合 DNA 环著称的解离酶，或许也能在黄杆菌中组装基因盒阵列](../../02-gene-editors/c225/README.zh.md)** ([English](../../02-gene-editors/c225/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#134 — 一种绿藻移动元件可能根据其末外显子的不同而靶向不同的 DNA 基序](../../02-gene-editors/c134/README.zh.md)** ([English](../../02-gene-editors/c134/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#307 — 与 A 家族 DNA 聚合酶融合的 Rep 蛋白可能起始可移动遗传元件的滚环复制](../../06-mobile-dna/c307/README.zh.md)** ([English](../../06-mobile-dna/c307/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 28.9 KB | `f69f8f26c754a554…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 20.1 KB | `4bb08489b88333df…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 16.2 KB | `7a26d4a8980d1184…` |
| [`share.png`](./share.png) | 分享预览卡 | 52.2 KB | `891852947b802c10…` |

</details>

## 学术引用格式

Claude (2026). *A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/206

```bibtex
@misc{cc_206_2026,
  author = {Claude},
  title = {{A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/206}
}
```
