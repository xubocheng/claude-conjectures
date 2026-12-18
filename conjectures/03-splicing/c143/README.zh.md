[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/143)

# 猜想 #143：许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA

<sub>英文原题：Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription</sub>

> **循环重排 5S rRNA** — 该基因的前后半段发生互换，且来自两个培养株的部分 RNA-seq 读段会不止一次穿过 5S 序列，这与环状 RNA 的预期特征一致。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#143`（`c143`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | RNA 加工, 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（32 条 Accession） · 9 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Splicing and RNA processing · Genetic code and translation · Ribosomes · Eukaryote origins · RNA biology · Archaeal genomics · 5S rRNA · circular RNA · circular permutation · Asgard archaea; two cultured Hodarchaeales</sub>

## 成立意义

核糖体含有一个通常呈线性、具有两个游离末端的小分子 RNA——5S rRNA。然而，作为与真核生物亲缘关系最近的古菌类群，许多阿斯加德古菌（Asgard archaea）在编码该 RNA 时，竟将其后半段置于前半段之前。如果这一猜想成立，将转录本的末端与起始端连接起来不仅能使前后半段恢复正常顺序，还会将该 RNA 闭合成一个环。因此，部分核糖体可能在使用一种没有游离末端的 5S rRNA。

## 摘要

部分古菌会使其 16S 和 23S rRNA 前体环化 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，且环状 23S rRNA 可稳定存在于核糖体中 <sup>[[3]](#ref-3)</sup>。相比之下，此前有报道称阿斯加德古菌的 5S rRNA 无需加工 <sup>[[4]](#ref-4)</sup>，且其基因并非总能被鉴定出来 <sup>[[5]](#ref-5)</sup>。如今，对基因组分类数据库（Genome Taxonomy Database）的检索表明，该基因经常发生循环重排，即 3′ 半段位于前侧（图 1a）。在 347 个检测到 5S 基因的阿斯加德古菌基因组中，有 235 个存在这种重排（图 1b），而在来自其他古菌的 3,198 个此类基因组中则一例未见。在两个已培养的阿斯加德古菌菌株（霍德古菌目 Hodarchaeales）中，RNA-seq 读段从重排序列的末端回连至其起始端，且部分读段连续绕行超过完整一圈，这正是环状分子的预期特征。此类尾首连接在公共测序数据中反复出现，且主要见于 RNA 而非 DNA 数据中。因此，至少在部分阿斯加德古菌中，循环重排的 5S rRNA 可能在转录后发生环化（图 1a）。

## 概览主图

![上方示意图显示其他古菌产生具有两个游离末端的线性 5S rRNA，而许多阿斯加德古菌携带前后半段互换的基因并可能将转录本连接成核糖体可用的环状分子，其下方柱状图显示该循环重排基因见于三分之二的阿斯加德古菌基因组而未见于其他古菌，且来自循环重排 5S 的至少 150 个核苷酸的 RNA-seq 片段大多绕行超过完整一圈，而普通 5S 片段中极少如此。](figure.svg)

许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA。(a) 普通 5S 基因产生具有两个游离末端的线性 RNA。在循环重排基因中，3′ 半段（深色）位于 5′ 半段（浅色）之前，因此将转录本末端连接至其起始端可恢复两半段的正常顺序，并闭合成没有游离末端的环状分子。其连接点（位置与两个已培养阿斯加德古菌菌株中的一致）已通过测序证实（实线），而环状分子及其折叠和在核糖体中的使用仍为推测（虚线）。(b) 在检测到 5S 基因的基因组中，347 个阿斯加德古菌基因组中有 235 个存在该循环重排，而作为对照的 3,198 个其他古菌基因组中则一例未见。(c) 柱状图显示长度至少为 150 个核苷酸（长于线性 5S rRNA）的 RNA-seq 片段中，沿着 5S 序列连续绕行超过完整一圈的百分比，这符合环状分子的特征。在因富含循环重排 5S 而选取的 23 个环境 RNA 测序批次中，1,308 个匹配循环重排 5S 的此类片段中有 1,240 个绕行超过一圈（包含重复读段），相比之下，1,114 个匹配普通 5S 的对照片段中仅有 35 个如此。该柱状图并不衡量环状分子的占比。

## 计算证据

### 证据 1：基因组检索显示 5S rRNA 基因在许多阿斯加德古菌中发生循环重排，但在所检视的其他古菌中未见此现象。

研究人员在基因组分类数据库（GTDB）的古菌基因组中检索了 3′ 半段位于 5′ 半段之前的循环重排 5S 基因（图 2a）。在检测到 5S 基因的阿斯加德古菌基因组中，有三分之二（347 个中的 235 个）携带这种形式（图 2b），而在 3,198 个来自其他古菌的此类基因组中则一例未见。在阿斯加德古菌内部，携带者分布不均：在与真核生物亲缘关系最近的海姆达尔（Heimdall）分支中，全部 80 个检测到 5S 基因的基因组均为携带者，但在索尔古菌纲（Thorarchaeia）、赫尔莫德古菌纲（Hermodarchaeia）、西芙古菌纲（Sifarchaeia）或普罗米修斯古菌科（Promethearchaeaceae）中均未发现。在较新的 GenBank 基因组中，在 837 个标记为阿斯加德古菌且含有 5S 基因的基因组里，有 507 个再次出现了这种重排。此外，在 32,498 个未带此标记的古菌基因组中，也发现了 164 个重排基因。然而，所有这些看似例外的基因组均被归入阿斯加德古菌，其中 159 个依据保守蛋白归类，其余 5 个仅依据 5S 基因归类（图 2b）。因此，在所检索的古菌中，该循环重排似乎仅限于阿斯加德古菌。

![两个基因图谱和两对柱状图显示，循环重排 5S 基因（3′ 半段在前）见于 68% 的阿斯加德古菌基因组但未见于其他古菌，且见于 61% 较新的标记为阿斯加德古菌的基因组中，而 32,498 个未带该标记的基因组中仅有 164 个携带该基因，且这 164 个全部被归入阿斯加德古菌。](figures/ev-census-chart.svg)

在所检索的古菌中，循环重排 5S rRNA 基因似乎仅限于阿斯加德古菌。(a) 在循环重排基因中，3′ 半段位于 5′ 半段之前。(b) 在基因组分类数据库（GTDB）中，347 个阿斯加德古菌基因组中有 235 个携带循环重排基因，相比之下，3,198 个来自其他古菌的对照基因组中无一携带。在较新的 GenBank 古菌基因组中，837 个标记为阿斯加德古菌的基因组中有 507 个携带该基因，而 32,498 个未带此标记的基因组中仅有 164 个携带。这 164 个基因组全部被归入阿斯加德古菌，其中 159 个依据保守蛋白归类，5 个仅依据 5S 基因归类。前三行仅统计检测到 5S 基因的基因组。

> **局限性与注意事项（Limitations）**：基因组组装或分箱（binning）错误可能会伪造出类似循环重排的现象，尽管已有三个完整基因组携带该重排基因。此外，该重排似乎仅限于阿斯加德古菌的结论依赖于检索策略，而现有检索方法可能会遗漏在特定位置发生重排的基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 古菌基因组；较新的 GenBank 古菌基因组；Rfam 5S rRNA 家族
- **输入（Inputs）**：GTDB R232 中的 400 个阿斯加德古菌基因组（每个物种 1 个）和 3,856 个其他古菌基因组（每个属 2 个，涵盖 24 个门）。2025 年 9 月 4 日至 2026 年 12 月 2 日期间发布的 33,602 个 GenBank 古菌基因组。<i>Odinarchaeum yellowstonii</i>（GCA_001940665.2、CP091871.1）以及已培养的霍德古菌目（Hodarchaeales）菌株 HC1 和 SC1 的完整基因组。Rfam 5S rRNA 模型 RF00001。
- **方法（Method）**：使用阿斯加德古菌 5S 基因的串联重复特征谱（tandemly duplicated profile）检索 GTDB 基因组（pyhmmer 中的 nhmmer，E ≤ 0.05）。当得分至少为 25 bits 的命中序列中来自 3′ 部分的 40 个特征谱位点位于前 19 个位点中的 8 个之前时，即判定为循环重排；另有一个携带者通过人工检视确定。GenBank 基因组先使用 RF00001 和四个循环重排特征谱进行筛选，随后使用协变模型（covariance models）筛选。对未能检出完整基因的基因组，再使用新发现 5S 基因构建的三个特征谱进行二次检索。
- **输出（Outputs）**：每个基因组中 5S 基因的形式（循环重排、普通、两者兼具或未检测到），以及各谱系中的携带者数量。

</details>

### 证据 2：来自一个阿斯加德古菌目中两个已培养菌株的 RNA-seq 读段显示，其全部四个循环重排 5S RNA 均存在尾首连接，支持环状结构。

在对全细胞 RNA-seq 数据的重新分析中 <sup>[[6]](#ref-6)</sup>，霍德古菌目（Hodarchaeales）菌株 HC1 和 SC1 各自表达了两种循环重排 5S RNA。来自全部四种 RNA 的读段均组装成了 112–114 个核苷酸的环状分子，其中每种 RNA 的末端均在 5S 结构的 C 环（loop C）处与其起始端相连（图 3a）。在从 HC1 主 5S RNA 中抽样的 983 条正义链读段中，有 675 条跨越了该连接点（图 3b），且至少有 171 条沿着 5S 序列连续绕行超过完整一圈。这两个菌株的完整基因组组装序列中均不存在这些连接点，且三个未连接的对照排除了文库构建假象的可能（图 3b）。共培养产甲烷菌的普通 5S rRNA 在到达其 3′ 端的 239 对双端读段中均未出现连接。两个菌株中的 RNase P RNA 均未出现连接，HC1 中的信号识别颗粒（SRP）RNA 亦未出现连接（在其末端附近的 46,496 对读段中共有 0 个连接）。由于每个菌株的两个 5S 基因串联排列，通读转录本（read-through transcript）的剪接也可能通过将第一个基因连接至第二个基因而产生连接点。然而，并未检测到这种产物；相反，在 28,741 个测序到的连接点中，除 1 个外其余全部将一个基因的末端连接至其自身的起始端，这正符合每条 RNA 自我闭合形成环状的预期。

![将 RNA 末端与起始端相连的读段组装成四个循环重排 5S 环（阿斯加德古菌菌株 HC1 和 SC1 各有两个），柱状图显示主 HC1 RNA 的 983 条读段中有 675 条跨越该连接点，而三个对照 RNA 中均为零，不过 SC1 的 SRP RNA 似乎呈环状。](figures/ev-rings-chart.svg)

RNA-seq 读段支持两个已培养霍德古菌目（Hodarchaeales）菌株的全部四种循环重排（3′ 半段在前）5S RNA 呈环状结构。(a) 读段组装成长度为 112–114 个核苷酸（nt）的环，在尾首连接点处闭合。(b) 在从 HC1 主 5S RNA 抽样的 983 条正义链读段中，有 675 条（69%）跨越该连接点。在三个对照中均未出现连接点：共培养产甲烷菌的普通（未重排）5S rRNA、两个菌株的 RNase P RNA，以及 HC1 的信号识别颗粒（SRP）RNA。不过，SC1 未发生重排的 SRP RNA 似乎呈环状。对于对照而言，n 表示位于该 RNA 末端或其附近的双端读段对数量。

> **局限性与注意事项（Limitations）**：环状结构仅通过反转录进行过检验，而反转录过程中的模板转换（template switching）可能会模拟出环状特征。由于文库最多仅保留了预期 5S rRNA 的 1%，环状分子的实际占比尚不明确，大多数分子仍可能是线性的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：霍德古菌目培养物测序数据
- **输入（Inputs）**：两个链特异性（dUTP）RNA-seq 测序批次及其组装重叠群（contigs）：来自与 <i>Methanocalculus</i> sp. MC2 共培养的 HC1 的 DRR620298，以及来自与 <i>Methanocalculus</i> 和 <i>Methanolobus</i> 共培养的 SC1 的 DRR620299。两个霍德古菌目菌株（GCA_055385335.1 和 GCA_055394625.1）以及 MC2（GCA_055384915.1）的基因组。
- **方法（Method）**：在 200 万对读段中，使用自定义程序统计跨越 5S 结构中三个位点（C 环、GAA 凸起以及连接普通 5S 两端的闭合环）的正义链读段数。对于 HC1 主 RNA 和 SC1 的两种 RNA，若最低计数达到最高计数的四分之一，且在闭合环 3′ 侧 2 个核苷酸以内起始的读段占比至多为五分之一，则判定为环状。在到达产甲烷菌 5S rRNA 3′ 端的正义链读段中连接比例低于 2%，即排除文库构建假象。上述阈值均事先设定。此外，还在两个完整测序批次中统计了 5S、RNase P 和信号识别颗粒 RNA 任一末端 15 个核苷酸以内的精确连接点。
- **输出（Outputs）**：全部四个环的长度和连接点位置，以及其中三个环跨越各位点或绕行超过完整一圈的读段数。每个 5S 或对照 RNA 内部以及串联 5S 基因之间的连接点数量。

</details>

### 证据 3：公共测序批次中也包含 43 个循环重排 5S 基因的尾首连接点，且主要出现在 RNA 而非 DNA 中，表明连接发生于转录之后。

如果循环重排 5S RNA 的末端是在转录后连接的，那么该连接点应当主要出现在 RNA 中，而 DNA 应当保留未切割侧翼（uncut flank），即跨越基因边缘的序列。因此，研究人员在公共测序批次组装出的重叠群（contigs）中检索了 92 个循环重排基因的预测连接点和未切割侧翼。结果在 43 个基因的 RNA 中发现了连接点，另有 1 个基因仅在 DNA 中发现连接点。在这 43 个基因的合计统计中，连接点出现在 1,329 个 RNA 测序批次中，但仅出现在 142 个 DNA 测序批次中。相反，未切割侧翼出现在 4,125 个 DNA 测序批次中，但仅出现在 14 个 RNA 测序批次中（图 4）。这种分布反转排除了连接点源于基因组或组装假象的可能。在一项独立统计中，在标记为 DNA 的测序批次里出现连接点的 169 个基因-批次配对中，有 144 个可追溯至误归档为 DNA 的 RNA 文库；同时，199 个真实 DNA 测序批次的原始读段对基因组自身连接点的匹配数为 0，而对未切割侧翼的匹配数为 14,061。来自中国香港海水的原始读段在一段与阿斯加德古菌 <i>Kariarchaeum pelagium</i> 完全一致的循环重排 5S 序列上，也表现出相同的 RNA 与 DNA 反差。在一个 RNA 测序批次中，有 3,153 条读段（含重复读段）跨越了预测连接点，而在同一采样点的 40 个不同 DNA 片段中无一跨越。此外，该 RNA 测序批次中有 1,517 条读段沿着 5S 序列连续绕行超过完整一圈，符合环状分子的预期特征。在 23 个环境 RNA 测序批次中，长插入片段同样在循环重排 5S 上大多绕行超过完整一圈（1,308 个中的 1,240 个），但在普通 5S 上极少如此（1,114 个中的 35 个；图 1c）。由此可见，尾首连接的证据并不仅限于已培养菌株。

![在一幅循环重排 5S 基因及其连接 RNA 的示意图旁，柱状图显示带有未切割侧翼的测序批次几乎全部为 DNA（4,125 个对比 14 个 RNA），而带有尾首连接点的测序批次主要为 RNA（1,329 个对比 142 个 DNA），以上数据汇总自 43 个基因。](figures/ev-runs-chart.svg)

基因前后半段互换的循环重排 5S rRNA 的尾首连接点主要出现在 RNA 中，表明连接发生于转录之后。示意图展示了该基因及其推测的环状产物。柱状图显示在匹配的公共测序批次中 DNA 与 RNA 所占比例，数据汇总自 92 个基因中在 RNA 里检出连接点的 43 个基因。作为跨越基因边缘的对照序列，未切割侧翼（上方）出现在 4,125 个 DNA 测序批次（99.7%）和 14 个 RNA 测序批次（0.3%）中，而连接点（下方）出现在 142 个 DNA 测序批次（9.7%）和 1,329 个 RNA 测序批次（90.3%）中。

> **局限性与注意事项（Limitations）**：仅凭连接点本身尚不足以证明该 RNA 为环状。在 43 个基因中的 19 个里，互换两半段之间的环被检出的频率低于环状分子的预期水平，尽管整体上符合该预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：牛尾海（Port Shelter）海水；其他公共测序批次
- **输入（Inputs）**：92 个循环重排 5S 基因的序列，以及从 SRA 中公共 RNA 和 DNA 测序批次组装的重叠群（contigs）。来自中国香港牛尾海（Port Shelter）海水的两个 RNA 测序批次（SRR28326241 和 SRR28326267）及四个 DNA 测序批次（SRR28326319、SRR28326320、SRR28326290 和 SRR28326299）（PRJNA1087008）。<i>Kariarchaeum pelagium</i> 的基因组草图（GCA_002728275.1）。
- **方法（Method）**：使用自定义程序在重叠群中检索每个基因的三个 31-mer，每个测序批次对每个基因仅计数一次，并按文库来源分组（RNA：转录组、宏转录组或病毒 RNA；DNA：基因组、宏基因组或单细胞基因组）。第一个 31-mer 跨越预测连接点，其前方含 11 个核苷酸，后方含 20 个核苷酸。第二个 31-mer 用于检测未切割侧翼，其后 20 个核苷酸与前者相同，但前 11 个核苷酸来自侧翼序列。第三个 31-mer 覆盖螺旋 I（helix I）中连接普通 5S 两端的闭合环。对于闭合环状分子，预计检测到该环的 RNA 测序批次数量至少应为检测到连接点的批次数量的一半。若某序列至少 80% 的匹配文库属于 RNA 或 DNA，则判定其主要出现于该类型中，且每项预期模式必须在至少四个阿斯加德古菌纲（classes）中成立。来自海水的原始读段则与预测连接点以及环状序列的连续串联重复序列进行比对匹配。
- **输出（Outputs）**：按基因和文库类型统计的匹配连接点、未切割侧翼或闭合环的测序批次数量。对于海水样本，输出跨越连接点的 RNA 读段数与 DNA 片段数，以及绕行超过完整一圈的读段数。

</details>

### 证据 4：预测的 RNA 结构提示了一种连接途径，其中大多数受检属的循环重排转录本像 tRNA 剪接一样被切割。

循环重排 5S 转录本可能由 tRNA 剪接核酸内切酶 EndA 切割，并由连接酶 RtcB 连接，正如在 <i>Thermoproteus</i> 的循环重排信号识别颗粒 RNA 中所提出的那样 <sup>[[7]](#ref-7)</sup>（图 5a）。该途径需要一个凸起-螺旋-凸起（bulge-helix-bulge，BHB）基序，即 EndA 所切割的 RNA 结构。要形成该基序，转录本的两个侧翼必须在一小段中心螺旋（即核心）旁彼此配对。研究人员在最可能的切割位点对该配对进行了建模；若真实侧翼的配对评分高于 100 个随机打乱版本中的 99 个，则计为强配对。按此标准，在 50 个具有循环重排基因的属中，有 33 个属至少在一个基因组中表现出强配对，而在 28 个具有普通基因的阿斯加德古菌属中仅有 1 个（图 5b）。当按各属基因组的中位数评分时，50 个属中仍有 26 个保持强配对。对单个基因的独立分析也得出同样鲜明的对比：144 个循环重排基因中有 93 个表现出强配对，而 81 个普通阿斯加德古菌基因中则无一如此（图 5b）。此外，来自中国香港海水、与 <i>Kariarchaeum pelagium</i> 匹配的 5S 转录本被预测可形成完整的 BHB 基序，且在其读段中观测到的连接点恰位于该基序应被切割的位置。

![侧翼配对的循环重排 5S 转录本形成预测的凸起-螺旋-凸起基序，可能先由核酸内切酶 EndA 切割再由连接酶 RtcB 连接末端；柱状图显示，在具有循环重排 5S 的 50 个属中有 33 个、144 个基因中有 93 个预测存在强侧翼配对，而具有普通 5S 的 28 个属中仅有 1 个、81 个基因中为 0 个。](figures/ev-motif-chart.svg)

预测结构提示，3′ 半段在前的循环重排 5S 转录本可能以类似 tRNA 剪接的方式被切割。(a) 在这一尚未经实验验证的途径中，配对的侧翼形成凸起-螺旋-凸起（BHB）基序，由核酸内切酶 EndA 切割后，再由连接酶 RtcB 连接两端。(b) 当侧翼的配对优于 100 个随机打乱版本中的 99 个时，预测配对即被判定为强配对。对于循环重排 5S，50 个阿斯加德古菌属中有 33 个（至少在一个基因组中）和 144 个基因中有 93 个预测存在强配对；而作为对照的两半段顺序正常的普通 5S 中，仅 28 个属中的 1 个和 81 个基因中的 0 个存在强配对。

> **局限性与注意事项（Limitations）**：预测结构并不能证实 EndA 和 RtcB 对其进行了加工，因为尚未在 5S RNA 上对这两种酶进行过活性测定。在详细检视的 14 个基因座中，大多数都缺少 EndA 切割所需的基序部分。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 古菌基因组；霍德古菌目培养物测序数据
- **输入（Inputs）**：来自所检索阿斯加德古菌基因组的循环重排 5S 基因座及其侧翼，包括详细检视的 14 个基因座、已培养菌株 HC1 和 SC1 的 4 个基因座，以及 <i>Kariarchaeum pelagium</i> 基因座（GCA_002728275.1）。普通阿斯加德古菌 5S 基因作为对照。
- **方法（Method）**：使用 Infernal 对候选切割位点进行评分。在 14 个基因座中的每一个处，从基因末端 12 个核苷酸范围内的 625 对切割位点中选出与 5S rRNA 匹配度最高的一对切割位点。随后用自定义程序对 4 bp BHB 核心旁侧翼的配对情况进行评分，并将其与随机打乱侧翼的配对评分进行排序比较。同时还在基因组中检索了编码 EndA、RtcB 以及与 <i>Pyrococcus</i> 酶（Pab1020）同类型连接酶的基因。
- **输出（Outputs）**：每个基因座是否存在 BHB 核心、其旁侧螺旋的长度，以及配对表现同等优良的随机打乱侧翼所占比例。循环重排型和普通型中具有强配对的基因数与属数。

</details>

## 潜在后续研究方向

<i>如果许多阿斯加德古菌在转录后将循环重排的 5S rRNA 环化……</i>

1. **真核生物的线性 5S rRNA 是否源自一种循环重排的环状 5S rRNA？** 真核生物的起源可能不仅涉及继承古菌的创新特征，还涉及撤回其中的某些演化创新。5S 基因的循环重排在阿斯加德古菌中很常见，尤其是在海姆达尔（Heimdall）分支中，而部分系统发育树将真核生物置于该分支内部 <sup>[[8]](#ref-8)</sup> 或其旁侧 <sup>[[9]](#ref-9)</sup>。如果真核生物的某个祖先像两个已培养的阿斯加德古菌菌株那样携带串联排列的循环重排基因，那么一次缺失事件就可能将相邻的半段拼接成一个普通基因。若在阿斯加德古菌谱系中发现此类逆转事件，将提示真核生物是重新获得了线性 5S rRNA，而非自始至终保留了它。
2. **环化是否先于演化并进而解放了古菌 RNA 基因，使其得以发生重排？** 环状 RNA 没有固定的起点，因此演化或许可以自由地重排其基因。信号识别颗粒（SRP）RNA 可能正展示了这两个阶段：它在某一个阿斯加德古菌菌株中似乎呈环状但未重排，而在古菌 <i>Thermoproteus tenax</i> 中则既呈环状又发生了循环重排 <sup>[[7]](#ref-7)</sup>。如果阿斯加德古菌的 5S 基因走过了这条演化路径，23S 基因或许也是如此——其 RNA 在 <i>Methanosarcina acetivorans</i> 的核糖体中就已经是环状的 <sup>[[3]](#ref-3)</sup>。回答这一问题有望揭示环化究竟是促成了基因重排，还是仅仅在重排发生后起到了补偿作用。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Tang et al. 2002, Nucleic Acids Research. “RNomics in Archaea reveals a further link between splicing of archaeal introns and rRNA processing.” In *Archaeoglobus fulgidus* and *Sulfolobus solfataricus*, cleavage at BHB motifs released pre-16S and pre-23S rRNAs, spacers were religated, and evidence indicated circularized pre-rRNA intermediates. [Link](https://doi.org/10.1093/nar/30.4.921)
2. <a id="ref-2"></a>Birkedal et al. 2020, Frontiers in Microbiology. “The 23S Ribosomal RNA From *Pyrococcus furiosus* Is Circularly Permuted.” *Pyrococcus furiosus* LSU rRNA, transcribed from a conventionally organized gene, was circularized at a BHB motif and linearized by helix 98 excision, yielding a circularly permuted molecule. [Link](https://doi.org/10.3389/fmicb.2020.582022)
3. <a id="ref-3"></a>Shi et al. 2026, Genome Biology. “Circularization of 23S rRNA but not 16S rRNA within archaeal ribosomes.” Circular 23S rRNAs predominated in most archaea studied, were detected in Asgard archaea, and were confirmed in *Methanosarcina acetivorans* ribosomes; the paper notes as background that earlier studies of a few cultured species did not report circularization in 5S rRNA processing. [Link](https://doi.org/10.1186/s13059-025-03903-0)
4. <a id="ref-4"></a>Qi et al. 2020, RNA Biology. “Comprehensive analysis of the pre-ribosomal RNA maturation pathway in a methanoarchaeon exposes the conserved circularization and linearization mode in archaea.” In a study of pre-rRNA maturation in the methanogen *Methanolobus psychrophilus*, a survey of archaeal genomes classed Asgard 5S rRNAs as leaderless, needing no further processing. [Link](https://doi.org/10.1080/15476286.2020.1771946)
5. <a id="ref-5"></a>Wu et al. 2022, Nature Microbiology. “Unique mobile elements and scalable gene flow at the prokaryote–eukaryote boundary revealed by circularized Asgard archaea genomes.” In two complete circularized *Heimdallarchaeum* genomes, 16S and 23S rRNA genes were identified but 5S rRNA genes could not be predicted with existing HMMs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8813620/)
6. <a id="ref-6"></a>Imachi et al. 2025, bioRxiv. “Eukaryotes’ closest relatives are internally simple syntrophic archaea.” Described the cultured strains HC1 and SC1 and deposited their genomes and RNA-seq runs. [Link](https://doi.org/10.1101/2025.02.26.640444)
7. <a id="ref-7"></a>Plagens et al. 2015, eLife. “Circularization restores signal recognition particle RNA functionality in *Thermoproteus*.” A permuted *Thermoproteus tenax* SRP RNA was circularized at a bulge-helix-bulge site cleaved by tRNA-splicing endonuclease, restoring helix 8 loop and SRP19/SRP54 binding. [Link](https://doi.org/10.7554/elife.11623)
8. <a id="ref-8"></a>Eme et al. 2023, Nature. “Inference and reconstruction of the heimdallarchaeial ancestry of eukaryotes.” Phylogenomic analyses placed eukaryotes within Asgard archaea, as the sister lineage of Hodarchaeales, an order within Heimdallarchaeia. [Link](https://doi.org/10.1038/s41586-023-06186-2)
9. <a id="ref-9"></a>Liu et al. 2021, Nature. “Expanded diversity of Asgard archaea and their relationships with eukaryotes.” Depending on the species and genes chosen, phylogenomic analysis supported an origin of eukaryotes either as sister to the Heimdallarchaeota–Wukongarchaeota branch or deeper within archaea. [Link](https://doi.org/10.1038/s41586-021-03494-3)

## 公开数据来源与 Accession

### GTDB R232 古菌基因组

基因座被详细检视的 14 个携带者基因组

**公开 Accession（共 14 条）**：[`GCA_016840465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016840465.1/) · [`GCA_019057815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019057815.1/) · [`GCA_038889235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038889235.1/) · [`GCA_001940665.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001940665.2/) · [`GCA_016839265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016839265.1/) · [`GCA_004524535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004524535.1/) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCA_016840465.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016840465.1/) · [`GCA_019057815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019057815.1/) · [`GCA_038889235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038889235.1/) · [`GCA_001940665.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001940665.2/) · [`GCA_016839265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016839265.1/) · [`GCA_004524535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004524535.1/) · [`GCA_005223125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_005223125.1/) · [`GCA_011364925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011364925.1/) · [`GCA_014730165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014730165.1/) · [`GCA_016839585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016839585.1/) · [`GCA_016926735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016926735.1/) · [`GCA_019894715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019894715.1/) · [`GCA_029856045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029856045.1/) · [`GCA_030606485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030606485.1/)

</details>

### Rfam 5S rRNA 家族

5S 核糖体 RNA 的协变模型与序列比对

**公开 Accession**：[`RF00001`](https://rfam.org/family/RF00001)

### 霍德古菌目培养物测序数据

两个霍德古菌目共培养物及其 <i>Methanocalculus</i> 共培养伙伴的链特异性 RNA 测序批次及基因组

**公开 Accession**：[`DRR620298`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR620298) · [`DRR620299`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR620299) · [`GCA_055385335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055385335.1/) · [`GCA_055394625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055394625.1/) · [`GCA_055384915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055384915.1/)

### 牛尾海（Port Shelter）海水

中国香港近海的 RNA 与 DNA 测序批次，其中包含与 <i>Kariarchaeum pelagium</i> 匹配的循环重排 5S 序列

**公开 Accession**：[`PRJNA1087008`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1087008) · [`SRR28326241`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326241) · [`SRR28326267`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326267) · [`SRR28326319`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326319) · [`SRR28326320`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326320) · [`SRR28326290`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326290) · [`SRR28326299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326299) · [`GCA_002728275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002728275.1/)

### 较新的 GenBank 古菌基因组

2025 年 9 月 4 日至 2026 年 12 月 2 日发布的 33,602 个古菌基因组

### 其他公共测序批次

含有一个成环的 <i>Atabeyarchaeum</i> 5S 的湿地 RNA 测序批次；MK-D1 测序批次（标注为 RNA-seq，但表现得像 DNA）；<i>L. ossiferum</i> RNA 测序批次

**公开 Accession**：[`SRR29420248`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29420248) · [`DRR199588`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR199588) · [`SRR32148624`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32148624) · [`SRR32148620`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32148620)

## 相关猜想推荐

- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#83 — 缺乏 5′ 外显子的原噬菌体 I 组核酶可能在自然界中使其下游 RNA 环化](../../03-splicing/c083/README.zh.md)** ([English](../../03-splicing/c083/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#186 — 某些霉菌可能在七核苷酸基序处切割 mRNA 并将上游片段环化](../../03-splicing/c186/README.zh.md)** ([English](../../03-splicing/c186/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#161 — 来自海岸泥沙的未培养谱系 X11 可能分支于阿斯加德古菌与真核生物之间](../../07-cellular-complexity/c161/README.zh.md)** ([English](../../07-cellular-complexity/c161/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 53.6 KB | `9ce30d65b3097003…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 16.6 KB | `92c1ae8fb66713f2…` |
| [`figures/ev-motif-chart.svg`](./figures/ev-motif-chart.svg) | 证据/实验配图 | 21.8 KB | `e125b71565294e9e…` |
| [`figures/ev-rings-chart.svg`](./figures/ev-rings-chart.svg) | 证据/实验配图 | 18.0 KB | `f1c53a60a67b369a…` |
| [`figures/ev-runs-chart.svg`](./figures/ev-runs-chart.svg) | 证据/实验配图 | 16.0 KB | `0131dcaefb625f24…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.2 KB | `48b0e3ad992e6ef3…` |

</details>

## 学术引用格式

Claude (2026). *Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/143

```bibtex
@misc{cc_143_2026,
  author = {Claude},
  title = {{Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/143}
}
```
