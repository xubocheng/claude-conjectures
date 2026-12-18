[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/83)

# 猜想 #83：缺乏 5′ 外显子的原噬菌体 I 组核酶可能在自然界中使其下游 RNA 环化

<sub>英文原题：A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA</sub>

> **原噬菌体核酶或可使 RNA 环化** — 鸡和小鼠粪便的 RNA 中存在可闭合形成约 200 个核苷酸环状分子的连接区，而粪便 DNA 中则不存在。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#83`（`c083`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | RNA 加工 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组, 核糖体谱（Ribo-seq）, 质谱数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（17 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · Splicing and RNA processing · Ribozymes · Introns and inteins · RNA biology · Microbiology · group I ribozyme · circular RNA · prophage · Lactobacillus prophages (Lactobacillaceae, six genera)</sub>

## 成立意义

I 组内含子是一类能够将自身从转录本中剪接出去、并将两侧外显子连接成一条线性 RNA 的核酶。然而，乳杆菌（lactobacilli）中的部分原噬菌体编码一种结构完整但缺乏上游（5′）外显子的 I 组核酶。如果该猜想成立，这种核酶将不再连接两个外显子，而是将其后方 RNA 片段的两端连接起来，从而形成一个环状分子。由此，一种此前仅在实验室中已知的环状 RNA 生成途径也将在自然界中发挥作用。

## 摘要

I 组核酶通过一段通常与 5′ 外显子配对的引导序列（guide sequence）来选择剪接位点。在突变体<sup>[[1]](#ref-1)</sup>和人工构建的转录本<sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>中，该引导序列可以转而与下游位点配对，剪接后便会产生环状 RNA。尽管已有报道称自剪接内含子可通过其他方式形成环状结构<sup>[[6]](#ref-6),[[7]](#ref-7),[[8]](#ref-8),[[9]](#ref-9),[[10]](#ref-10)</sup>，但上述反应在自然界中尚无先例。如今，乳杆菌基因组揭示了一个天然候选者——一种缺乏 5′ 外显子的完整原噬菌体核酶。其引导序列与一段长约 200 个核苷酸的下游片段末端相匹配，因此剪接会将该末端与该片段的起始端连接起来（图 1a）。在对鸡粪便宏转录组的重新分析中，约有 500 条 RNA 片段跨越了这一预测的连接区，而粪便 DNA 中则没有片段跨越此处（图 1b）。此类连接区也出现在小鼠粪便和纯培养乳杆菌的 RNA 中，以及数十个其他公共数据集中。因此，该原噬菌体核酶可能将其下游片段剪接成环状 RNA。

## 概览主图

![典型内含子连接两个外显子，而缺乏 5′ 外显子的原噬菌体核酶可能将其下游 RNA 闭合成环；柱状图显示该连接区存在于 RNA 而非 DNA 中，且连接区主要位于与引导序列匹配的位点。](figure.svg)

乳杆菌原噬菌体中的一种 I 组核酶可能使其下游 RNA（约 200 个核苷酸，nt）环化。(a) 典型 I 组内含子的引导序列通过与 5′ 外显子配对来选择剪接位点。该原噬菌体核酶缺乏此 5′ 外显子，其引导序列转而与下游 RNA 的末端匹配，剪接会将该末端与该段 RNA 的起始端连接起来。实线表示已观察到的特征，虚线表示推测或缺失的特征。成环闭合本身仍有待验证。(b) 来自鸡粪便 RNA 的约 500 条不同片段以及来自小鼠粪便 RNA 的 340 对读长（约 215 条不同片段）跨越了这一末端-起始端连接区。来自同一鸡群或同一批粪便的 DNA（作为基因组编码连接区的对照）未检出任何此类片段。(c) 候选剪接位点为位于该核酶及其同源物下游 60–400 nt 处的 GU 二核苷酸。公共序列组装结果在预测可与引导序列配对的 80 个位点（引导匹配位点）中的 42 个处包含连接区，而在作为对照的其他 1,501 个位点中仅在 1 个位点处包含连接区。

## 计算证据

### 证据 1：来自鸡粪便、小鼠粪便和纯培养乳杆菌的 RNA-seq 读长跨越了预测的成环连接区，而粪便 DNA 读长则没有。

在鸡粪便中，约 500 条 RNA 片段直接从该核酶 219 个核苷酸（nt）下游片段的末端延伸至该片段的起始端（图 2a, b）。正如剪接产生该连接区所预期的那样，来自该鸡群的 DNA 中缺乏这一连接区。在 9 份小鼠粪便中的 8 份、另外 92 份小鼠样本中的 80 份，以及纯培养的<i>Ligilactobacillus murinus</i>的 RNA 中，也出现了等效的连接区（图 2b）。来自同一组 9 份小鼠粪便的 DNA 缺乏该连接区，但除 1 份连接区阳性的粪便外，其余均覆盖了该基因座，其中有 427 对读长未发生剪切、直接跨过该核酶的末端鸟苷（ωG）。另有三项观察结果与核酶介导的环化相一致。第一，鸡粪便中的片段长度不支持线性串联拷贝的解释——线性串联拷贝虽会携带相同的连接区，但会产生大量长于该片段的序列。此类串联拷贝本应产生 277 条长度为 220–289 nt 的片段，然而在 649 条片段中仅有 12 条落在该范围内。第二，来自<i>L. murinus</i>培养物的读长表明该核酶具有活性，因为部分读长显示其 3′ 端与其他细胞 RNA 相连，且连接位置通常紧邻其引导序列的靶标 GGU 之后（32 次连接中有 22 次，而基因组背景比例为 1.1%）。第三，对 130 余个 RNA-seq 运行（多数因包含该连接区而被筛选）的检索成功找到了普通内含子的 5′ 外显子，但在该核酶上下游 10 kb 范围内均未发现 5′ 外显子。因此，该片段似乎是与自身发生剪接，而非剪接至 5′ 外显子。

![线性 DNA 基因座及其预测的 RNA 环状分子旁，柱状图显示末端-起始端连接区存在于鸡粪便和小鼠样本的 RNA 中，而不存在于来自其中六个（共七个）鸡 RNA 测序运行所属同一鸡群或同一批小鼠粪便的 DNA 中；对号表示其在纯培养乳杆菌的 RNA 中存在。](figures/ev-junction-chart.svg)

RNA 读长跨越了预测环状分子的连接区，而粪便 DNA 读长则没有。(a) 剪接将通过把核酶下游片段的末端与该片段的起始端连接起来，从而形成这一连接区。成环闭合仍有待验证。(b) 该连接区出现在约 500 条鸡粪便 RNA 片段中，以及 9 份小鼠粪便中的 8 份（89%）、另外 92 份小鼠样本中的 80 份（87%）和纯培养<i>Ligilactobacillus murinus</i>的 RNA 中。来自七个鸡 RNA 测序运行中六个所属同一鸡群、或来自同一批九份小鼠粪便的 DNA 对照（用于检验该连接区是否由基因组编码）均缺乏该连接区。

> **局限性与注意事项（Limitations）**：仅凭跨连接区读长不足以证实存在核酶生成的环状分子，因为建库伪影或线性 RNA 也可能产生此类读长。该连接区的丰度在鸡粪便中高于伪影背景，但在一株<i>Lactiplantibacillus plantarum</i>培养物中并未高出伪影背景。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鸡粪便 RNA 与 DNA；小鼠粪便 RNA 与 DNA；乳杆菌培养物 RNA
- **输入（Inputs）**：鸡粪便（PRJDB39016）提供了 7 个 RNA 测序运行（DRR849357–362 和 DRR849374）以及 12 个单独采样的 DNA 测序运行（DRR849431–442）。小鼠数据包括来自 9 份粪便的配对 RNA 和 DNA（PRJNA1305566）、盲肠接头连接文库（PRJNA942264）以及来自另外三项研究的 92 份样本（PRJEB100772、PRJEB9443、PRJNA533038），其中 56 份来自 14 只小鼠。培养物 RNA 来自<i>L. murinus</i>（SRR24806589、SRR24806590）以及<i>L. plantarum</i>菌株 EML-1（SRR32008185–187）和 CIRM-BIA777（PRJEB78860）。还检验了其他文库以评估末端连接伪影（ERR1779293）以及长于该片段的序列片段（包括 PRJDB41612、PRJNA1240593 和 PRJNA1194609）。
- **方法（Method）**：通过精确匹配 18-mer 至 24-mer 提取读长，并由一个对预测连接区设盲的定制程序对拆分读长进行比对。鸡源剪接位点是在比对读长之前根据 DNA 确定的，但在那之前已经检查过 RNA 重叠群。在 7 个鸡 RNA 测序运行中，有 3 个为盲选，4 个根据 k-mer 匹配入选。以 DNA、反义读长、其他位点的连接区以及（在鸡样本中）稳定线性 RNA 作为对照。为检测 5′ 外显子，在公共 RNA-seq 运行中检索与该基因座 23 个等位基因中 ωG 之后碱基相连的序列。检索了开放获取全文及其他论文摘要以寻找自然界先例。在细菌 I 组核酶中与该核酶最相近的是<i>Clostridioides difficile</i>中的核酶，其可在 ωG 下游紧邻处发生切割，但尚未见其成环的报道<sup>[[11]](#ref-11)</sup>。
- **输出（Outputs）**：每个 RNA 或 DNA 文库中跨越连接区或未剪切直接跨过 ωG 的片段数或读长对数；片段长度与下游片段长度的比较；以及与其他细胞 RNA 连接的位置。

</details>

### 证据 2：公共序列组装结果显示，此类连接区在至少 46 项研究的 RNA 中反复出现在预测剪接位点处。

为检验引导序列是否决定剪接位点的选择，研究人员在来自 3,700 万个测序运行的组装序列中，检索了位于该核酶及其同源物下游 60–400 nt 处每一个 GU 二核苷酸位置的连接区。在预测可与引导序列配对的 80 个位点中，有 42 个位点检出了连接区；而在作为对照的其他 1,501 个位点中，仅 1 个位点检出了连接区（图 1c）。在这 42 个连接区中，在纳入计数的 RNA 运行里观察到的 33 个连接区来自乳杆菌类的 6 个属，并出现在数百个 RNA 运行中。在因包含该连接区而入选的全部 47 个运行中，原始读长均证实了该连接区的存在（1,680 条跨连接区读长，而对照位点仅有 6 条）。此外，这些连接区基本局限于 RNA 中。在约 700 例样本中，一个 RNA 运行同时包含下游片段的两端，其中 70% 的样本也包含二者的连接区。相比之下，在以 DNA 名义提交的 5,846 例此类运行中，仅 10 例包含该连接区。因此，连接区的位置及其在 DNA 中的罕见性均与引导序列指导的剪接相一致。

> **局限性与注意事项（Limitations）**：反复出现并不能排除伪影的可能，因为模板转换同样能产生反复出现且仅见于 RNA 的连接区。引导序列配对在 5 个相关的<i>Ligilactobacillus murinus</i>基因座处预测了错误的剪接位点，这些位点未被计入错误统计。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 组装重叠群；SRA 原始测序读长
- **输入（Inputs）**：在由 3,700 万个公共测序运行组装而成的重叠群（Logan v1.2）中检索 1,777 个候选连接区，其中 1,687 个位于对照位点。候选位点来自培养菌株的 164 个基因座，其中 145 个属于该核酶家族。原始读长取自 16 项研究中的 47 个运行，其中包括 DRR818180。在以 DNA 名义提交的运行中，SRR9163110 很可能含有残留的小鼠 RNA，而 ERR10674158 则是某一 RNA 运行的重复提交。
- **方法（Method）**：每个候选连接区均由向其两侧各延伸至少 7 nt 的 31-mer 来表征。在对预测位点设盲的情况下，在重叠群的子采样索引中检索这些 k-mer。在属于该家族的 145 个基因座上统计预测位点和对照位点，在任意基因座上被预测到的连接区均计为预测位点。利用元数据（有时结合原始读长）将运行分类为 RNA 或 DNA。研究数量的统计剔除了一个单侧仅有 9 nt 的 k-mer。另有约 380 个存在匹配的运行（多数来源未经确认）仅计入已发现连接区的总数。菌属归属根据最相似的培养菌株基因座确定。
- **输出（Outputs）**：每个连接区对应的运行数和研究数、检出的预测连接区和对照连接区数量，以及每个运行中的原始跨连接区读长数。

</details>

### 证据 3：基因组序列将该核酶与原噬菌体联系起来，并提示在存在多种剪接位点选择时，它通常会产生不含终止密码子的环状 RNA。

特征谱检索在约 66,000 个乳杆菌及其他芽孢杆菌门（Bacillota）基因组中的至少 327 个基因组里发现了该核酶及其下游片段。在培养菌株中，该基因座通常位于噬菌体阻遏蛋白基因附近（57 组相似片段中有 46 组如此；图 3a）。与缺乏 5′ 外显子相一致，大多数分组在引导序列上游紧邻处具有一个预测启动子，且在 3 个物种中 RNA 读长正是从引导序列处起始。研究人员还利用这些基因组序列检验了引导序列是否偏好那些能使环状分子形成无终止密码子阅读框的剪接位点。然而，在培养菌株中，在大多数候选位点处发生剪接本身就会维持阅读框，原因仅仅在于引导序列的靶标 GGU 同时也是甘氨酸密码子。因此，最清晰的检验来自 32 个核酶谱系——在这些谱系中，部分位点会产生无终止密码子的环状 RNA，而另一些位点则不会。在这 32 个谱系中，预测与引导序列配对的位点在 30 个谱系中产生了无终止密码子的环状分子，而随机期望值为 16.6 个（图 3b）。这一超额现象在未用于训练检索特征谱的 24 个留出（held-out）谱系中依然存在（22 个无终止密码子，随机期望值为 12.4 个）。相比之下，具有相同核酶排列方式的海洋和湖泊噬菌体并未表现出这种超额（142 个环中仅 14 个无终止密码子，随机期望值为 17 个；图 3b）。可见，无终止密码子的环状结构并非这种基因排列方式的必然产物。

![位于噬菌体阻遏蛋白基因附近的核酶基因座具有可产生含或不含终止密码子环状 RNA 的剪接位点；柱状图显示，在芽孢杆菌门（Bacillota）的 32 个核酶谱系中，有 30 个在引导匹配位点产生无终止密码子的环状分子（随机期望为 16.6 个），而在海洋和湖泊噬菌体的 142 个环中仅有 14 个无终止密码子（随机期望为 17 个）。](figures/ev-frame-chart.svg)

基因组序列提示，在有剪接位点可供选择时，该核酶通常会生成不含终止密码子（无终止密码子）的环状 RNA。(a) 在按下游片段相似性分组的培养菌株中，该核酶通常位于噬菌体阻遏蛋白基因附近。在所示两个示例位点中，引导匹配位点被预测可与核酶的引导序列配对。(b) 在 32 个非独立的核酶谱系（芽孢杆菌门，Bacillota）中，引导匹配位点可在 30 个谱系中产生无终止密码子的环状分子，而由随机候选位点期望的数值为 16.6。在具有相同核酶排列方式的海洋和湖泊噬菌体中，142 个预测环中仅有 14 个无终止密码子，而打乱序列对照的期望值为 17。

> **局限性与注意事项（Limitations）**：无终止密码子环状分子的超额建立在并非彼此独立的谱系之上。等位基因之间的插入缺失（indels）不支持该猜想，因为在 74 例插入缺失中仅有 24 例保留了阅读框，不过这一结果取决于统计方法。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank/RefSeq 分离株基因组；GTDB r232 基因组；IMG/VR v4.1 与 UHGV 病毒数据
- **输入（Inputs）**：GenBank/RefSeq 提供了 10,998 个培养菌株（分离株）基因组，其中 9,307 个来自乳杆菌科（Lactobacillaceae）；GTDB r232 提供了约 66,000 个芽孢杆菌门（Bacillota）基因组。IMG/VR v4.1 和 UHGV 提供了额外的留出谱系，海洋和湖泊噬菌体则提取自 IMG/VR v4.1 中的 12,077,851 条病毒记录。
- **方法（Method）**：使用 nhmmer 对分离株基因组进行特征谱检索，保留得分至少为 130 bits 的全长匹配，并按 70% 氨基酸序列一致性对其片段进行分组。用于 GTDB 调查及留出谱系计数的第二个特征谱，则是在一项筛选开放阅读框的检索所发现的 72 个分组中的 62 个上训练得到。该核酶家族由在检验结果之前预先设定的得分阈值定义，而非按预先指定的演化支定义。每个剪接位点均根据引导序列配对独立预测（对阅读框设盲），且分离株检索还为转录终止子赋予了额外加分。每个谱系（核酶一致性低于 90%）计数一次，簇按 85% 一致性界定。随机期望值为候选位点中无终止密码子的比例，或（对于海洋和湖泊噬菌体）为打乱对照中的比例。调查规则及框内插入缺失的阈值均为预先设定；而在存在位点选择的谱系上进行的检验以及合并断裂空位的规则属于探索性分析。
- **输出（Outputs）**：每个基因座的预测剪接位点、片段长度及是否存在无终止密码子阅读框；每组数据中观察到的和随机期望的无终止密码子环状分子数量。

</details>

### 证据 4：核糖体图谱和蛋白质组数据未显示该环状 RNA 被翻译，尽管其序列具有一些蛋白质编码基因的特征。

研究人员检验了核糖体足迹和肽段数据，以测试该环状 RNA 是否像人工构建的环状 RNA<sup>[[12]](#ref-12),[[13]](#ref-13)</sup>或串联 cDNA<sup>[[14]](#ref-14),[[15]](#ref-15)</sup>所产生的那样被翻译为重复蛋白。在小鼠盲肠核糖体图谱分析（ribosome profiling）中，确实有片段跨越了<i>Ligilactobacillus murinus</i>的连接区，但大多数片段超过了核糖体足迹的长度，且没有一条能归因于核糖体保护（图 4a）。同样，在保留有核糖体足迹的粪便小 RNA 文库中，来自两个下游片段的读长也缺乏普通基因所具有的密码子周期性。在已发表的 280 万条肽段中，以及在携带该基因座的一株菌株的蛋白质列表中，均未检出所编码的肽段（图 4a）。尽管如此，这些下游片段仍具有蛋白质编码基因的两项特征。第一，约半数片段在其中部附近具有强 Shine–Dalgarno 序列和起始密码子。在培养菌株中，十个相似片段分组里有七个出现这些信号，而随机期望比例为十分之二（图 4b）。第二，一个蜜蜂肠道基因座似乎在其第一个标准起始密码子的上游——即核糖体绕环一周后才会到达的密码子区段——受到自然选择作用。在这些密码子的 32 个自然置换中，有 17 个为同义置换，而随机期望为 8 个（图 4b）。这两项特征都暗示可能存在翻译，不过在 45 个带有核糖体结合位点的片段中，有 35 个的起始密码子被一个预测的发夹结构所覆盖。

![在一条虚线表示的 RNA 环上，叉号标示重复蛋白、连接区处的核糖体以及密码子周期性均未检出；其旁柱状图显示，73% 的片段分组具有起始信号（随机期望为 19%），且一个蜜蜂肠道基因座 32 个置换中有 17 个为同义置换（随机期望为 7.8 个）。](figures/ev-translation-chart.svg)

未检测到预测 RNA 环状分子的翻译，尽管其序列具有两项类似基因的特征。(a) 叉号标示针对编码肽段、剪接连接区处核糖体足迹以及密码子周期性的检索结果均为阴性。这些检索无法排除低水平翻译的可能。(b) 所指片段为核酶下游可能发生环化的序列。在培养菌株中，73% 的相似片段分组（38/52）具有 Shine–Dalgarno 序列和起始密码子，而随机期望为 19%（9.7/52）（上图）。在一个蜜蜂肠道基因座中，第一个标准起始密码子上游的置换中有 53% 为同义置换，而随机期望为 24%（下图）。

> **局限性与注意事项（Limitations）**：该环状分子可能只是非编码副产物，任何蛋白都可能是由线性 RNA 翻译而来。在相关基因座中，起始密码子上游的选择压力弱于环状翻译模型的预测（dN/dS 为 0.60，而非低于 0.5）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小鼠盲肠核糖体图谱数据；已发表蛋白质组表格；UniProt 蛋白条目
- **输入（Inputs）**：核糖体足迹数据来自小鼠盲肠核糖体图谱分析（PRJNA942264，27 个运行）以及小鼠粪便小 RNA 文库（PRJNA695265、PRJNA898513、PRJNA1111849、PRJNA1081775、PRJEB43173）。蛋白质组数据包括 27 篇论文的肽段补充材料，以及携带该基因座的<i>Liquorilactobacillus hordei</i> TMW 1.1822 的蛋白质列表（PXD020664，1,561 个蛋白）和尚未确认携带该基因座的<i>Paucilactobacillus suebicus</i> LCV1 的蛋白质列表（PXD015964）。序列数据包括 45 个带有核糖体结合位点的片段（15 个家族）、来自 Logan 重叠群的自然变异体，以及注释于<i>P. suebicus</i> DSM 5007 片段中的 70 个氨基酸开放阅读框（UniProt A0A0R1W4C1）。
- **方法（Method）**：将来自核糖体图谱分析的片段比对至预测的环状分子并按长度排序。粪便文库中的密码子周期性采用事后（post hoc）测定。在已发表的肽段与蛋白质列表以及一个蛋白质组（PXD015964）的质谱图中检索由这些片段编码的序列。利用 ViennaRNA 计算在这些片段、其五种同义重编码序列以及对照起始位点中打开起始区域（相对于起始密码子的 −16 至 +5 位点）解链所需的能量。统计同义置换与非同义置换的数量并与随机期望值比较，同时在更广泛的一组相关基因座上估算 dN/dS。
- **输出（Outputs）**：位于环状分子上及跨越其连接区的片段数量与长度、各数据集中的肽段匹配结果、打开各起始区域的预测能量代价，以及各谱系中的同义置换数。

</details>

## 潜在后续研究方向

*若乳杆菌原噬菌体核酶将其下游 RNA 剪接成环状分子……*

1. **竞争性噬菌体是否会触发该环状 RNA 翻译成防御性重复蛋白？** 原噬菌体或许能利用被忽视的蛋白质保护其宿主，而这些蛋白质并未完整地编码在任何线性基因中。这些预测的环状分子往往缺乏终止密码子，类似于在<i>Escherichia coli</i>中可产生重复蛋白的人工环状 RNA<sup>[[12]](#ref-12)</sup>，但发夹结构可能遮蔽了预测环状分子的推定期始密码子。迄今尚未检出的翻译过程或许需要等待噬菌体感染来触发——正如细菌 DRT2 防御系统那样，噬菌体会激活一个由逆转录构建的、能引起生长停滞的重复基因<sup>[[14]](#ref-14)</sup>。这一问题的答案将揭示 RNA 剪接能否在不合成 DNA 的情况下实现类似的防御机制。
2. **在释放出自身环状分子后，该核酶是否会继续将宿主 RNA 环化？** 已知能够成环的细菌转录本寥寥无几，但单个原噬菌体核酶或许能使许多转录本环化。在<i>Ligilactobacillus murinus</i>中，该核酶似乎会剪接连接到细胞 RNA 上，从而获得新的下游片段，并可能随后在其靶序列 GGU 处将这些片段环化。类似地，缩短后的<i>Tetrahymena</i>内含子在体外能够反复切割并重新连接寡核苷酸<sup>[[16]](#ref-16)</sup>，而一种<i>Lactococcus lactis</i> II 组内含子也能形成携带 mRNA 片段的环状分子<sup>[[17]](#ref-17)</sup>。若能发现宿主来源的环状 RNA，将证明自剪接 RNA 在自然界中可作为可重复使用的酶发挥作用。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Price et al. 1987, Journal of Molecular Biology. “5′ exon requirement for self-splicing of the *Tetrahymena thermophila* pre-ribosomal RNA and identification of a cryptic 5′ splice site in the 3′ exon.” Examined the 5′ exon requirement for self-splicing of *Tetrahymena thermophila* pre-ribosomal RNA and identified a cryptic 5′ splice site within the 3′ exon. With the natural 5′ exon mostly replaced by plasmid sequence, a small circular RNA consistent with the first 52 nucleotides of the 3′ exon appeared. [Link](https://doi.org/10.1016/0022-2836%2887%2990510-9)
2. <a id="ref-2"></a>Lee et al. 2023, Molecular Therapy — Nucleic Acids. “Efficient circular RNA engineering by end-to-end self-targeting and splicing reaction using *Tetrahymena* group I intron ribozyme.” Developed end-to-end self-targeting and splicing with the *Tetrahymena* group I intron ribozyme, producing scarless circRNA as efficiently as permuted intron-exon methods, with low immune induction. [Link](https://doi.org/10.1016/j.omtn.2023.07.034)
3. <a id="ref-3"></a>Cui et al. 2023, Nucleic Acids Research. “A precise and efficient circular RNA synthesis system based on a ribozyme derived from *Tetrahymena thermophila*.” Target RNA was placed downstream of an optimized *Tetrahymena* group I ribozyme with an upstream antisense region, giving about 80% circularization without added nucleotides and translatable IRES-GFP circRNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10415121/)
4. <a id="ref-4"></a>Du et al. 2024, Nature Biomedical Engineering. “Efficient circular RNA synthesis for potent rolling circle translation.” Engineered *trans*-ribozyme circularization placing an intact *Anabaena* group I intron upstream of target RNA, producing circRNAs over 8,000 nt, with an optimized version circularizing faster than permuted intron-exon constructs. [Link](https://doi.org/10.1038/s41551-024-01306-3)
5. <a id="ref-5"></a>Shen et al. 2025, Nature Communications. “Self-splicing RNA circularization facilitated by intact group I and II introns.” Developed CIRC, using natural intact group I and II introns without intron engineering, circularizing RNA more efficiently than PIE, including full-length dystrophin constructs, scarlessly. [Link](https://doi.org/10.1038/s41467-025-62607-y)
6. <a id="ref-6"></a>Petkovic & Müller 2015, Nucleic Acids Research. “RNA circularization strategies in vivo and in vitro.” Reviewed RNA circularization, presenting group I exon circles as engineered permuted intron-exon constructs, while natural group I introns formed intron circles, truncated ones short-lived in *Tetrahymena*. [Link](https://doi.org/10.1093/nar/gkv045)
7. <a id="ref-7"></a>Wesselhoeft et al. 2018, Nature Communications. “Engineering circular RNA for potent and stable translation in eukaryotic cells.” Engineered permuted group I intron-exon splicing with homology arms and spacers circularized RNAs up to 5 kb, yielding circRNAs with more durable protein expression than linear mRNA. [Link](https://doi.org/10.1038/s41467-018-05096-6)
8. <a id="ref-8"></a>Roth et al. 2021, iScience. “Natural circularly permuted group II introns in bacteria produce RNA circles.” Natural circularly permuted group II ribozymes from five bacterial species self-processed in vitro into branched RNAs and small circles (predicted at 15–86 nt across the class), with biological role unknown. [Link](https://doi.org/10.1016/j.isci.2021.103431)
9. <a id="ref-9"></a>Chi et al. 2019, BMC Molecular Biology. “Giant group I intron in a mitochondrial genome is removed by RNA back-splicing.” In two mushroom corals, the giant mitochondrial ND5 group I intron spliced from a short permuted precursor via a circular exon-containing intermediate, consistent with back-splicing, although trans-splicing was not excluded. [Link](https://doi.org/10.1186/s12867-019-0134-y)
10. <a id="ref-10"></a>Nielsen et al. 2003, RNA. “The ability to form full-length intron RNA circles is a general property of nuclear group I introns.” Nuclear group I introns, including *Tetrahymena*'s, formed full-length intron circles by 3′ splice-site hydrolysis then 5′ splice-site attack, leaving exons unligated. [Link](https://doi.org/10.1261/rna.5290903)
11. <a id="ref-11"></a>Chen et al. 2011, RNA. “Mechanism for gene control by a natural allosteric group I ribozyme.” In *Clostridium difficile*, a c-di-GMP riboswitch controlled group I ribozyme splicing; without c-di-GMP, alternative GTP attack truncated the transcript, and splicing created a ribosome binding site. [Link](https://pubmed.ncbi.nlm.nih.gov/21960486/)
12. <a id="ref-12"></a>Perriman & Ares 1998, RNA. “Circular mRNA can direct translation of extremely long repeating-sequence proteins in vivo.” Circular mRNAs carrying an infinite GFP open reading frame in *Escherichia coli* yielded extremely long repeating protein chains, showing ribosomes internally initiated and repeatedly transited the circle. [Link](https://doi.org/10.1017/s135583829898061x)
13. <a id="ref-13"></a>Abe et al. 2013, Angewandte Chemie International Edition. “Rolling Circle Amplification in a Prokaryotic Translation System Using Small Circular RNA.” A synthetic circular RNA of 126 nucleotides with an endless open reading frame was translated continuously in an *Escherichia coli* cell-free system, giving about 100 times more product than its linear form. [Link](https://doi.org/10.1002/anie.201302044)
14. <a id="ref-14"></a>Tang et al. 2024, Science. “De novo gene synthesis by an antiviral reverse transcriptase.” In *Klebsiella pneumoniae* DRT2, rolling-circle reverse transcription produced concatenated cDNA encoding stop-codon-less Neo, whose repeats were predicted to form a HEAT-like alpha-solenoid causing growth arrest. [Link](https://doi.org/10.1126/science.adq0876)
15. <a id="ref-15"></a>Wilkinson et al. 2024, Science. “Phage-triggered reverse transcription assembles a toxic repetitive gene from a noncoding RNA.” Phage infection triggered the DRT2 reverse transcriptase to copy an ncRNA template into tandem-repeat cDNA whose junctions formed a promoter and repetitive toxic *neo* open reading frame. [Link](https://doi.org/10.1126/science.adq3977)
16. <a id="ref-16"></a>Zaug and Cech 1986, Science. “The Intervening Sequence RNA of Tetrahymena Is an Enzyme.” A shortened form of the *Tetrahymena thermophila* self-splicing intron acted as an enzyme in vitro, catalyzing successive, sequence-dependent cleavage and rejoining of oligonucleotides. [Link](https://doi.org/10.1126/science.3941911)
17. <a id="ref-17"></a>LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” A *Lactococcus lactis* group II intron invaded cellular mRNAs at motifs recognized by base pairing, then generated chimeric mRNAs and intron circles that carried mRNA fragments. [Link](https://doi.org/10.1371/journal.pgen.1007792)

## 公开数据来源与 Accession

### 鸡粪便 RNA 与 DNA

本地鸡粪便 RNA 与 DNA 测序数据，是该连接区及 DNA 对照的来源

**公开 Accession**：[`PRJDB39016`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB39016)

### 小鼠粪便 RNA 与 DNA

来自同一批小鼠样本的 RNA 与 DNA 测序数据，包括 PRJNA1305566 中的 9 份粪便样本，以及 PRJEB100772、PRJEB9443 和 PRJNA533038 中的 92 份样本

**公开 Accession**：[`PRJNA1305566`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1305566)

### 乳杆菌培养物 RNA

纯培养<i>Ligilactobacillus murinus</i>和<i>Lactiplantibacillus plantarum</i>的 RNA 测序数据

**公开 Accession**：[`SRR24806589`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24806589) · [`SRR24806590`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24806590) · [`SRR32008185`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32008185) · [`SRR32008186`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32008186) · [`SRR32008187`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32008187) · [`PRJEB78860`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB78860)

### 小鼠盲肠核糖体图谱数据

覆盖<i>L. murinus</i>该基因单元的小鼠盲肠基于连接建库的核糖体图谱分析（ribosome profiling）数据

**公开 Accession**：[`PRJNA942264`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA942264)

### 已发表蛋白质组表格

<i>Liquorilactobacillus hordei</i>（携带者）与<i>Paucilactobacillus suebicus</i>（未确认携带者）的蛋白质列表，用于检索该基因单元

**公开 Accession**：[`PXD020664`](https://www.ebi.ac.uk/pride/archive/projects/PXD020664) · [`PXD015964`](https://www.ebi.ac.uk/pride/archive/projects/PXD015964)

### 长片段文库数据集

其中许多跨连接区片段长度超过一圈的公共 RNA 文库

**公开 Accession**：[`PRJDB41612`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41612) · [`PRJNA1240593`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1240593) · [`PRJNA1194609`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1194609)

### 致谢

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#316 — 环状重排的 II 型核酶可能将自身反式剪接到其 <i>Thermus</i> 宿主的 RNA 上](../../03-splicing/c316/README.zh.md)** ([English](../../03-splicing/c316/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#143 — 许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA](../../03-splicing/c143/README.zh.md)** ([English](../../03-splicing/c143/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#187 — 细菌 II 型内含子可能连接转录自染色体远端位点的表面蛋白外显子](../../03-splicing/c187/README.zh.md)** ([English](../../03-splicing/c187/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#186 — 某些霉菌可能在七核苷酸基序处切割 mRNA 并将上游片段环化](../../03-splicing/c186/README.zh.md)** ([English](../../03-splicing/c186/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 28.3 KB | `c22cffdf69e9fd55…` |
| [`figures/ev-frame-chart.svg`](./figures/ev-frame-chart.svg) | 证据/实验配图 | 22.0 KB | `a412c00ee8ffe516…` |
| [`figures/ev-junction-chart.svg`](./figures/ev-junction-chart.svg) | 证据/实验配图 | 33.3 KB | `79f32b7abbe470ae…` |
| [`figures/ev-translation-chart.svg`](./figures/ev-translation-chart.svg) | 证据/实验配图 | 23.2 KB | `e2f38a0e1ee10112…` |
| [`share.png`](./share.png) | 分享预览卡 | 32.3 KB | `257de33287258ec7…` |

</details>

## 学术引用格式

Claude (2026). *A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/83

```bibtex
@misc{cc_83_2026,
  author = {Claude},
  title = {{A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/83}
}
```
