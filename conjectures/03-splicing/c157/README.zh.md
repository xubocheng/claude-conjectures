[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/157)

# 猜想 #157：某些<i>Colletotrichum</i>真菌分泌的脱氨酶可能编辑核桃及其他宿主的 mRNA

<sub>英文原题：A deaminase secreted by some *Colletotrichum* fungi may edit the mRNA of walnut and other hosts</sub>

> **真菌酶可能编辑植物 mRNA** — 在受感染的核桃果实中，约十分之一的宿主 mRNA 分子在 72 小时内获得成簇的 C-to-U 变化，而质体和真菌 RNA 则未受影响。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#157`（`c157`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi), 植物 (Plants) |
| **研究主题** | RNA 编辑, 免疫与防御, 细胞器与共生 |
| **数据模态** | 植物与藻类, 基因与 RNA, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（61 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Land plants · RNA editing and modification · Deaminases · Plant pathology · anthracnose · cytidine deamination · effector gene islands · Colletotrichum fungi and their infected host plants</sub>

## 成立意义

植物中的 RNA 编辑以质体和线粒体中最为常见，在这些细胞器中，植物酶将胞苷（C）转化为尿苷（U）。如果该猜想成立，炭疽菌属（<i>Colletotrichum</i>）某些菌株分泌的脱氨酶会在感染过程中对宿主核基因转录的 mRNA 执行同样的转化，使单个分子中的许多胞苷发生改变。因此，病原体自身的基因不仅会改变宿主转录本的丰度，还会改变其序列。

## 摘要

核基因编码的植物 mRNA 的推论性编辑<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>此前一直被归因于植物自身。然而，至少有一种病原体会对宿主 RNA 进行化学修饰<sup>[[3]](#ref-3)</sup>，且已有研究提出细菌脱氨酶毒素<sup>[[4]](#ref-4)</sup>可对其进行编辑<sup>[[5]](#ref-5)</sup>。如今，对受<i>Colletotrichum</i>感染的核桃果实 RNA-seq 数据<sup>[[6]](#ref-6)</sup>的重新分析揭示，在核基因编码的宿主 mRNA 单个分子上出现了成簇的 C-to-U 变化。在 72 小时内，CCC 和 CCU 基序中间位点 C 的 C-to-U 发生率从 0.1% 上升至 5–6%（图 1a、b）。该核桃病原体属于<i>C. gloeosporioides</i>复合种，其中仅有部分菌株携带一个编码类似细菌毒素 YwqJ 的分泌型脱氨酶的基因岛。在该复合种引起的感染中，这些变化与基因岛的表达相吻合：在检测到基因岛转录本的 16 项研究中有 15 项出现了这些变化，而在未检测到该基因岛转录本的 22 项研究中无一出现（图 1c）。在其他<i>Colletotrichum</i>物种中，相关的脱氨酶则与不同基序处的变化有关。因此，该基因岛编码的脱氨酶可能就是在宿主 mRNA 中将 C 转化为 U 的酶。

## 概览主图

![图示在将细胞器 RNA 中的 C 转化为 U 的植物酶旁边，携带基因岛的 Colletotrichum 真菌被认为向核桃细胞分泌一种脱氨酶，使一条核基因编码的 mRNA 获得多处 C-to-U 变化；柱状图显示 CCC 和 CCU 基序处的变化在感染期间上升，并与脱氨酶基因附近的读段相吻合。](figure.svg)

某些<i>Colletotrichum</i>菌株分泌的脱氨酶可能编辑宿主 mRNA。(a) 植物酶在细胞器 RNA 中将胞苷（C）转化为尿苷（U）。在受感染的核桃中，由真菌基因岛编码的脱氨酶可能进入细胞，并导致核基因编码的 mRNA 中 CCC 和 CCU 基序处出现成簇的 C-to-U 变化（每条读段至少 4 处）。实线表示已观察到的现象，虚线表示尚未验证的假说。基因和基序位置仅为示意。(b) 在两个核桃品系的果实 mRNA 中，至感染 72 小时时，CCC 和 CCU 基序中间位点 C 的 C-to-U 发生率从 0.1% 上升至 5–6%（方括号表示范围）。作为对照、用于衡量反向互补基序处背景变化的 G-to-A 发生率维持在约 0.1%。(c) 在由<i>C. gloeosporioides</i>复合种引起的感染中，在检测到基因岛转录本的 16 项研究中有 15 项（94%）的宿主 mRNA 在这些基序处存在成簇变化（至少为对照的 4 倍，且三分之一或以上的变化位于该基序处），而在脱氨酶基因 5 kb 范围内无读段的 22 项对照研究中均未出现。

## 计算证据

### 证据 1：核桃果实的常规转录组测序（Bulk RNA-seq）表明，植物核基因编码的 mRNA 在<i>Colletotrichum</i>感染期间获得成簇的 C-to-U 变化。

我们对一项已发表的两个核桃品系受感染果实基因表达时间序列研究<sup>[[6]](#ref-6)</sup>重新进行了 C-to-U 变化分析。在感染初始时，一个品系中来自剪接读段对（spliced read pairs）的读段仅有 22 条、另一个品系仅有 9 条包含 4 处或以上的成簇变化。到 72 小时时，这些读段数分别上升至约 42,000 条和 32,000 条（图 2a）。这些变化偏好 CCY 基序（CCC 或 CCU）中间的 C。在编码序列中的这些位点上，同期 C-to-U 发生率从 0.1% 上升至 5–6%，而作为对照的 G-to-A 发生率维持在约 0.1%（图 2b）。这种对单一变化类型的偏好与在受<i>Fusarium</i>感染的小麦中报道的多种 RNA–DNA 差异类型<sup>[[7]](#ref-7)</sup>形成鲜明对比。72 小时时核桃中的变化并非均匀分布，而是集中在约十分之一的 mRNA 分子中，在这些分子中影响了 41–57% 的 CCY 位点。在另一项独立分析中，在受感染果实中发现了所有 CCY 位点均发生变化的 RNA 片段，而在远离感染部位的未接种果实组织中则未发现。即使在受感染样本内部，质体或真菌 RNA 中的 C-to-U 发生率也未上升（图 2b）。这种选择性排除了普遍化学损伤或建库假象的可能。

![柱状图显示至感染 72 小时时，具有 4 处或以上 C-to-U 变化的核桃剪接读段对读段数在一个品系中从 22 条上升至约 42,000 条、在另一品系中从 9 条上升至约 32,000 条；范围图显示核桃 mRNA 中的 C-to-U 发生率从 0.1% 上升至 5–6%，而对照 G-to-A 发生率维持在约 0.1%；两个符号标示质体或真菌 RNA 中 C-to-U 发生率无上升。](figures/ev-walnut-chart.svg)

核桃果实受<i>Colletotrichum</i>感染期间，核基因编码的 mRNA 获得成簇的 C-to-U 变化。(a) 一个变化簇指单条读段中包含 4 处或以上变化（位置仅为示意）。至 72 小时时，含变化簇的剪接读段对读段数在核桃品系 1 中从 22 条上升至约 42,000 条，在品系 2 中从 9 条上升至约 32,000 条。(b) 编码区 CCY 基序（CCC 或 CCU）中间位点 C 的 C-to-U 发生率从 0.1% 上升至 5–6%。来自相同样本的对照（反向互补基序处的 G-to-A 发生率以及质体和真菌 RNA 中的 C-to-U 发生率）均未上升。

> **局限性与注意事项（Limitations）**：这些变化可能反映组织死亡，或者由于该研究缺乏机械损伤对照，也可能反映创伤。主要计数来自单个生物学重复，该重复可能与另外两个重复并不独立，且计数未经过归一化处理。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：核桃感染 RNA-seq
- **输入（Inputs）**：主分析使用了来自 PRJNA612972<sup>[[6]](#ref-6)</sup> 的 8 个 RNA-seq 测序运行（第三个生物学重复，SRR28799027–SRR28799034），对应抗病核桃品系和感病核桃品系各 4 个时间点。每个运行取前 5,431,819 条读段（其中一个运行取 6,516,781 条）。尽管病原体被标注为<i>C. gloeosporioides</i>，但真菌读段实际匹配<i>C. siamense</i>。其他输入还包括第 1 和第 2 生物学重复（SRR11319272–SRR11319291）以及三个未接种的核桃青皮文库，包括 SRR20584413 及其姊妹运行 SRR20584412。
- **方法（Method）**：使用 minimap2（剪接短读段模式）比对后，从每条读段两端各修剪 6 个核苷酸。若一条比对跨越至少 70 个核苷酸且不计 C-to-T 或 G-to-A 时最多只有 1 个插入缺失（indel）和 3 个错配，则予以保留。细胞器序列通过比对进行分离，核序列的最低比对质量（mapping quality）设为 20。使用自定义程序统计 mRNA 链上的 C-to-U 变化，并以嘌呤-G-G 基序（CCY 的反向互补序列）处的 G-to-A 变化作为对照。另行分析统计了所有 CCY 位点均发生变化的 RNA 片段，并将经 C-to-T 转换的读段比对到转换后的参考序列上。
- **输出（Outputs）**：每个测序运行中具有 4 处或以上 C-to-U 变化的读段数、每个覆盖 CCY 位点的 C-to-U 发生率，以及完全发生变化的片段数量。

</details>

### 证据 2：宿主 RNA-seq 中的链特异性和剪接模式表明 C-to-U 变化发生在 RNA 而非 DNA 中，并排除了样本制备假象的可能。

为区分 RNA 中的变化与 DNA 中的突变，我们按链方向和剪接状态对宿主读段进行了分离。基因中的 C-to-T 突变在反义转录本中应表现为 G-to-A 变化，但这些反义转录本在自身链上发生的却是 C-to-U 变化。此外，成簇变化在已剪接读段中远比在未剪接读段中常见；这两种模式均表明这些变化发生在转录之后。变化与无义介导的 mRNA 降解（NMD，即活细胞清除带有提前终止密码子的 mRNA 的机制）之间存在明显关联，这进一步提示变化发生在 RNA 提取之前，因为提取之后的任何变化都不应偏好 NMD 靶标。在感染 72 小时的核桃中，具有提前终止密码子的剪接异构体在发生变化的分子中富集了 2.1 至 3.6 倍，而具有正常终止密码子的异构体则未见富集。因此，发生变化的分子似乎源自 NMD 速率因细胞死亡或免疫反应而减慢的特定细胞。相反，在 NMD 仍处于活跃状态的细胞中，它应当会清除因自身变化而产生终止密码子的 mRNA。这类新产生的终止密码子在另外两种<i>Colletotrichum</i>宿主——羽扇豆（在变化较少的 mRNA 中）以及受<i>C. nymphaeae</i>感染的草莓<sup>[[8]](#ref-8)</sup>中显著减少，提示这些样本中受影响的细胞仍然存活。

> **局限性与注意事项（Limitations）**：这些 RNA 变化可能发生在细胞膜破损或已死亡的细胞中，而非活细胞中。在核桃、蓝莓、辣椒或变化严重的晚期羽扇豆中，均未观察到活细胞中预期出现的新生终止密码子耗竭现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：核桃感染 RNA-seq；其他感染 RNA-seq 运行
- **输入（Inputs）**：该分析使用了 72 小时核桃感染 RNA-seq 数据（PRJNA612972）<sup>[[6]](#ref-6)</sup>，以及公开的受<i>C. nymphaeae</i>感染的草莓和受感染羽扇豆、蓝莓及辣椒的 RNA-seq 数据。
- **方法（Method）**：分别统计正义和反义转录本以及已剪接和未剪接读段中的 C-to-U 变化。使用自定义程序检验具有提前终止密码子的剪接异构体是否在发生变化的分子（带有成簇变化的测序片段）中富集，并以具有正常终止密码子的异构体作为对照。按照预先设定的预测，检验了新产生的终止密码子是否出现耗竭。
- **输出（Outputs）**：每个数据集中发生变化分子的链特异性、剪接状态以及终止密码子特征谱。

</details>

### 证据 3：对<i>C. gloeosporioides</i>复合种公开 RNA-seq 研究的分析将宿主变化与编码脱氨酶的真菌基因岛表达联系起来。

该核桃病原体表达一种分泌型 YwqJ 样脱氨酶，其 mRNA 丰度与真菌<i>GAPDH</i> mRNA 相当。该脱氨酶基因位于一个附属基因岛上，并且在某一菌株中处于已知效应蛋白基因簇之内<sup>[[9]](#ref-9)</sup>。由于只有部分菌株携带此基因岛，我们根据 RNA 读段推断基因岛是否存在，对<i>C. gloeosporioides</i>复合种的感染研究进行了分组。在检测到基因岛读段的 16 项研究中有 15 项在宿主 mRNA 的 CCY 基序处出现了成簇 C-to-U 变化，而在无基因岛读段的 22 项研究中无一出现（图 3a）。真菌载量无法解释这种分化，因为变化出现在部分真菌读段仅占 0.1–0.4% 的感染中，却未出现在真菌读段占 12–48% 的其他感染中。这种关联在唯一一项匹配了感染阶段的草莓研究中也同样成立：在该研究中，两个携带基因岛的<i>C. fructicola</i>菌株在 12 个样本中有 11 个引发了变化，而一个不携带基因岛的菌株至多仅出现微量变化。由于该不携带基因岛的菌株无致病性，这一差异可能反映的是发病与否而非基因岛本身。然而，在对芒果、葡萄和木瓜进行的盲测中，8 个具有致病性但不携带基因岛的菌株引起的宿主变化均停留在背景水平：每个菌株仅产生 16–110 个具有成簇变化的宿主分子，而在另一项芒果研究中一个携带基因岛的菌株则产生了 47,924 个（图 3b）。这一对比排除了单纯由疾病本身导致变化的可能。在核桃叶片中，另一种真菌<i>Ophiognomonia</i>未产生任何发生变化的 RNA 片段（271,223 条中为 0 条，相比之下，在一个核桃品系中<i>Colletotrichum</i>在 303,907 条中产生了 769 条）。

![柱状图显示在表达真菌脱氨酶基因岛的 16 项感染研究中有 15 项的宿主 mRNA 在该基序处被成簇 C-to-U 变化标记，而在脱氨酶基因 5 kb 范围内无读段的 22 项研究中均未出现；同时显示 1 个已知阳性对照样本产生 47,924 个发生变化的宿主分子，而 8 个致病性非携带株的 18 个文库每个文库仅产生 16–110 个。](figures/ev-island-chart.svg)

宿主 mRNA 中成簇的 C-to-U 变化（位置仅为示意）与编码脱氨酶的真菌基因岛表达相关。(a) 在由<i>Colletotrichum gloeosporioides</i>复合种引起的感染中，在脱氨酶基因 5 kb 范围内存在 RNA 读段的 16 项研究中有 15 项出现了变化簇（每条读段至少 4 处变化）超出对照 4 倍且三分之一或以上变化位于该基序处的情况，而在无此类读段的 22 项对照研究中均未出现。(b) 变化簇定义为在 CCC 或 CCU 基序处至少有 2 处变化。作为已知阳性对照、来自另一项研究的 9 个携带株样本中变化最显著的一个产生了 47,924 个含变化簇的宿主 mRNA 分子，而 8 个致病性非携带株（缺乏该基因岛的对照菌株）在盲测中每个文库仅产生 16–110 个（共 18 个文库）。

> **局限性与注意事项（Limitations）**：相关性并不能单独锁定脱氨酶，因为其他基因也与这些变化相伴出现。某真菌突变体尽管相对于宿主 RNA（而非真菌 RNA）的脱氨酶 mRNA 较少，却产生了比野生型高 16 至 18 倍的变化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他感染 RNA-seq 运行；核桃感染 RNA-seq
- **输入（Inputs）**：主比较使用了来自该复合种的 38 项感染研究的公开 RNA-seq 数据。盲测使用了 1 个草莓上的携带株、1 个此前已分析的芒果携带株样本作为阳性对照，以及 8 个致病性非携带株（6 个在芒果上、1 个在葡萄上、1 个在木瓜上，其中最后一个为来自另一复合种的<i>C. brevisporum</i>）。其他 RNA-seq 数据来自核桃果实<sup>[[6]](#ref-6)</sup>和叶片（30 个运行）、1 项<i>C. fructicola</i>草莓研究、116 个受推定携带株感染的样本，以及受真菌<i>HSF1</i>敲低突变体或其野生型感染的橡胶树叶片。
- **方法（Method）**：在主比较中，变化簇定义为单条宿主读段中至少有 4 处 C-to-U 变化，仅当含有 2 处或以上基序变化的成簇组装转录本数量至少为对照的 4 倍且成簇变化中有三分之一或以上位于该基序处时，该研究才被判定为呈阳性标记；而在草莓研究、盲测和核桃叶片分析中，变化簇定义为 CCY 基序处至少有 2 处变化。以 G-to-A 变化作为对照，并根据 RNA 读段确定基因岛表达情况。按基因岛读段对研究进行分组属于探索性分析，而盲测中基于基因型的预测以及最多不超过 5 个其他基因家族的检验范围则属预先设定。
- **输出（Outputs）**：每项研究和样本中是否存在成簇变化，以及每个真菌菌株对应的含成簇变化的宿主分子数。

</details>

### 证据 4：与宿主 RNA-seq 配对的真菌基因组进一步表明，变化的序列基序随真菌所携带脱氨酶的进化枝而变化。

成簇的 C-to-U 变化也出现在受<i>C. acutatum</i>复合种感染的植物中，尽管该复合种缺乏编码脱氨酶的基因岛，因此与该基因岛的关联仅在<i>C. gloeosporioides</i>复合种内部成立。然而，对 348 个<i>Colletotrichum</i>基因组的检索显示，YwqJ 样脱氨酶比该基因岛分布更广，并形成多个进化枝。包含基因岛脱氨酶在内的第一进化枝基因在来自<i>C. gloeosporioides</i>复合种三个物种的 66 个基因组中有 22 个保持完整。第二进化枝以单拷贝基因形式存在于 127 个基因组中（图 4），主要来自<i>C. acutatum</i>复合种。当真菌携带第一进化枝脱氨酶时（在核桃、芒果和草莓中），宿主 mRNA 的变化发生在 CCY 处；而当其携带第二进化枝脱氨酶时（在羽扇豆、蓝莓和辣椒中），变化则发生在界定较宽松的 ACA 基序处（图 4）。第三进化枝在菜豆中与微弱的 UCA 基序相关。若由宿主谱系决定基序，同为蔷薇类植物的羽扇豆理应更接近核桃，而非菊类植物蓝莓。然而在感染携带第二进化枝基因的真菌时，羽扇豆表现出了与蓝莓相同的基序（图 4）。因此，基序似乎取决于真菌而非宿主谱系，这符合由真菌酶催化产生这些变化的预期。

![当真菌携带第一进化枝脱氨酶时（核桃、芒果、草莓），宿主 mRNA 变化发生在 CCY；携带第二进化枝脱氨酶时（羽扇豆、蓝莓、辣椒），发生在 ACA；携带第三进化枝时（菜豆），微弱地发生在 UCA；因此蔷薇类的羽扇豆与菊类的蓝莓一致而非与同为蔷薇类的核桃一致，而桔梗在携带第二进化枝以外的脱氨酶时也表现出 ACA 基序。](figures/ev-clades-chart.svg)

宿主 mRNA 中 C-to-U 变化的基序似乎随所感染<i>Colletotrichum</i>真菌中 YwqJ 样脱氨酶的进化枝而变化。各行显示进化枝、受感染宿主以及基序（发生变化的 C 及其侧翼核苷酸）。第一进化枝基因在三个物种的 66 个基因组中有 22 个完整存在，第二进化枝基因在全部检索的 348 个基因组中有 127 个存在。宿主谱系对照将羽扇豆与核桃（相同宿主谱系，不同脱氨酶进化枝）以及蓝莓（不同宿主谱系，相同脱氨酶进化枝）进行比较。羽扇豆与蓝莓共享 ACA 基序，而非与核桃一致。然而，桔梗在携带第二进化枝之外的脱氨酶时也显示出 ACA 基序。

> **局限性与注意事项（Limitations）**：这些真菌脱氨酶尚未在 RNA 上进行验证，它们可能并不编辑 RNA，因为部分细菌脱氨酶主要靶向 DNA<sup>[[10]](#ref-10)</sup>。在一次盲测中，在真菌携带 YwqJ 样脱氨酶基因的 14 项研究中，仅有 7 项出现了宿主 mRNA 变化。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Colletotrichum</i> 基因组组装序列；其他感染 RNA-seq 运行；核桃感染 RNA-seq
- **输入（Inputs）**：检索涵盖了 348 个<i>Colletotrichum</i>基因组组装（340 个来自 GenBank，8 个来自 RefSeq），其中包括 66 个<i>C. siamense</i>、<i>C. gloeosporioides</i>和<i>C. fructicola</i>基因组。代表性示例包括<i>C. fructicola</i> Nara gc5（GCA_000319635.2）、<i>C. nymphaeae</i> SA-01（GCA_001563115.1）和<i>C. scovillei</i> KC05（GCA_001593745.2）。RNA-seq 数据来自受感染的核桃、芒果、草莓、羽扇豆、蓝莓、辣椒、菜豆和桔梗，以及盲选的 14 项研究。
- **方法（Method）**：对每个脱氨酶匹配序列及其两侧各 900 bp 序列运行 DIAMOND blastx（极高灵敏度模式，E ≤ 1e−8）。按百分比一致性将脱氨酶基因划分为不同进化枝，并从宿主中发生变化胞苷的侧翼核苷酸提取各基序。对于上述 14 项研究，基于真菌基因型的预测均预先设定，并统计任意基序处的变化。
- **输出（Outputs）**：各物种中携带各脱氨酶进化枝的基因组数量，以及每个宿主–真菌组合中发生变化所处的基序。

</details>

## 潜在后续研究方向

*如果某些 <i>Colletotrichum</i> 真菌分泌的脱氨酶会编辑宿主植物的 mRNA……*

1. **该脱氨酶是否在菌丝侵入前就已扩散至邻近细胞，从而先行削弱这些细胞？** 感染的结局或许在病斑边缘之外不远处就已经决定，而病原体在该处的影响往往难以察觉。稻瘟病菌的两种蛋白能够移动进入尚未被侵入的水稻细胞<sup>[[11]](#ref-11)</sup>，而黑粉菌的一种酶也可在玉米细胞间扩散并改变其代谢<sup>[[12]](#ref-12)</sup>。脱氨酶所到之处都会留下分子印记；在核桃中，编辑事件集中在约十分之一的 mRNA 分子中，且似乎来源于特定细胞。确定这些细胞的空间位置及其表达谱，或许能揭示宿主防御是否在菌丝抵达之前就已崩溃。
2. **脯氨酸密码子的编辑是否会使宿主细胞因大量全长但错误折叠的蛋白而超负荷？** 病原体通过改写而非摧毁 mRNA，可能将宿主自身的蛋白质合成机制转化为攻击宿主的武器。在被高度编辑的核桃 mRNA 中，约一半的 CCC 和 CCU 基序变成了 CUC 和 CUU，若这些转录本被翻译，将在不产生终止密码子的情况下替换大量脯氨酸。在酵母中，低水平的错误翻译即可激活未折叠蛋白反应<sup>[[13]](#ref-13)</sup>——这是内质网应激的标志，而这种应激可导致拟南芥（<i>Arabidopsis</i>）细胞死亡<sup>[[14]](#ref-14)</sup>。解答这一问题将揭示宿主细胞究竟是更多受困于正常蛋白的丧失，还是错误蛋白的积累。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Wang et al. 2021, Forestry Research. “A study of RNA-editing in *Populus trichocarpa* nuclei revealed acquisition of RNA-editing on the endosymbiont-derived genes, and a preference for intracellular remodeling genes in adaptation to endosymbiosis.” Poplar xylem RNA-seq yielded 24,653 putative nuclear RNA-editing sites in 8,603 transcripts, mostly synonymous in coding regions, with candidate host PPR and adenosine-deaminase editing machinery identified. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11524294/)
2. <a id="ref-2"></a>Meng et al. 2010, BMC Genomics. “RNA editing of nuclear transcripts in *Arabidopsis thaliana*.” A transcriptome-wide computational search of public MPSS and PARE data predicted diverse one-base editing in 355 nuclear protein-coding transcripts and 36 pre-miRNAs of *Arabidopsis thaliana*. [Link](https://doi.org/10.1186/1471-2164-11-s4-s12)
3. <a id="ref-3"></a>McCaffrey et al. 2026, Cell Host & Microbe. “Bacterial effector modifies host messenger RNA to promote virulence.” The *Legionella* effector FadA binds host mRNA and oxidizes its guanines, blocking translation. [Link](https://doi.org/10.1016/j.chom.2026.07.018)
4. <a id="ref-4"></a>Zhang et al. 2012, Biology Direct. “Polymorphic toxin systems: Comprehensive characterization of trafficking modes, processing, mechanisms of action, immunity and ecology using comparative genomics.” Comparative genomics cataloged over 150 polymorphic toxin domains, including diverse deaminases, and found multiple domains repeatedly transferred to eukaryotes and their viruses. [Link](https://doi.org/10.1186/1745-6150-7-18)
5. <a id="ref-5"></a>Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Classified the deaminase-like fold and identified numerous previously unknown nucleic acid deaminase clades, most of them inferred from context to be toxin domains of bacterial polymorphic and other toxin systems. Named the YwqJ-like deaminases, reported fungal members only from basidiomycetes, and proposed that deaminase toxins of bacterial pathogens edit host RNA. [Link](https://doi.org/10.1093/nar/gkr691)
6. <a id="ref-6"></a>Li et al. 2024, BMC Plant Biology. “A dual RNA-seq analyses revealed dynamic arms race during the invasion of walnut by *Colletotrichum gloeosporioides*.” Time-series dual RNA-seq of *Colletotrichum gloeosporioides*-infected walnut fruit bracts profiled host and fungal differential expression, with no RNA editing analysis reported. [Link](https://doi.org/10.1186/s12870-024-05368-y)
7. <a id="ref-7"></a>Yang et al. 2022, International Journal of Molecular Sciences. “Genome-Wide Identification and Characterization of RNA/DNA Differences Associated with *Fusarium graminearum* Infection in Wheat.” RNA/DNA differences in *Fusarium graminearum*-infected wheat were of 12 types; 36% of putative sites were transitions (C to T 15%, A to G 21%). [Link](https://doi.org/10.3390/ijms23147982)
8. <a id="ref-8"></a>Ozbudak et al. 2025, Frontiers in Plant Science. “Transcriptome analysis of *Colletotrichum nymphaeae*-Strawberry interaction reveals in planta expressed genes associated with virulence.” Sequenced RNA from strawberry leaves and fruit infected by *Colletotrichum nymphaeae* and found fungal genes upregulated during infection, including secreted effectors and tannases. [Link](https://doi.org/10.3389/fpls.2024.1390926)
9. <a id="ref-9"></a>Gan et al. 2021, Environmental Microbiology. “Telomeres and a repeat‐rich chromosome encode effector gene clusters in plant pathogenic *Colletotrichum* fungi.” Accessory effector gene clusters in strawberry-pathogenic *Colletotrichum* strains were syntenic, varied in copy number, and sat near telomeres and on repeat-rich chromosomes. [Link](https://doi.org/10.1111/1462-2920.15490)
10. <a id="ref-10"></a>de Moraes et al. 2021, eLife. “An interbacterial DNA deaminase toxin directly mutagenizes surviving target populations.” The *P. syringae* deaminase toxin SsdA deaminated single-stranded DNA potently but showed only residual RNA activity in vitro and no detectable transcript editing in *E. coli*. [Link](https://doi.org/10.7554/elife.62967)
11. <a id="ref-11"></a>Khang et al. 2010, The Plant Cell. “Translocation of Magnaporthe oryzae Effectors into Rice Cells and Their Subsequent Cell-to-Cell Movement.” Fluorescently labeled effectors PWL2 and BAS1 of the blast fungus *Magnaporthe oryzae* reached the rice cytoplasm and moved into uninvaded neighboring cells. [Link](https://doi.org/10.1105/tpc.109.069666)
12. <a id="ref-12"></a>Djamei et al. 2011, Nature. “Metabolic priming by a secreted fungal effector.” The chorismate mutase Cmu1, secreted by the maize smut fungus *Ustilago maydis*, entered plant cells, could spread to neighboring cells, and changed their metabolic status. [Link](https://doi.org/10.1038/nature10454)
13. <a id="ref-13"></a>Paredes et al. 2012, BMC Biology. “Low level genome mistranslations deregulate the transcriptome and translatome and generate proteotoxic stress in yeast.” Low-level codon misreading engineered in yeast barely affected growth rate but activated the unfolded protein response and reduced protein synthesis. [Link](https://doi.org/10.1186/1741-7007-10-55)
14. <a id="ref-14"></a>Ge et al. 2016, Cell Death & Differentiation. “Inhibition of cathepsin B by caspase-3 inhibitors blocks programmed cell death in Arabidopsis.” In *Arabidopsis*, endoplasmic reticulum stress induced programmed cell death, which was strongly reduced in cathepsin B triple mutants. [Link](https://doi.org/10.1038/cdd.2016.34)

## 公开数据来源与 Accession

### 核桃感染 RNA-seq

受<i>Colletotrichum</i>感染的核桃果实的 RNA-seq 数据，包含两个品系及感染时间序列

**公开 Accession（共 9 条）**：[`PRJNA612972`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA612972) · [`SRR28799027`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799027) · [`SRR28799028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799028) · [`SRR28799029`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799029) · [`SRR28799030`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799030) · [`SRR28799031`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799031) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`PRJNA612972`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA612972) · [`SRR28799027`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799027) · [`SRR28799028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799028) · [`SRR28799029`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799029) · [`SRR28799030`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799030) · [`SRR28799031`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799031) · [`SRR28799032`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799032) · [`SRR28799033`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799033) · [`SRR28799034`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799034)

</details>

### 其他感染 RNA-seq 运行

用于统计成簇 C-to-U 变化的其他公开 RNA-seq 运行（子集；所列研究还包括 PRJNA476648、PRJNA872313、PRJNA952825、PRJNA692338、PRJNA776681、PRJNA747857、PRJNA1074080 和 PRJNA1169352）

**公开 Accession（共 11 条）**：[`SRR39845348`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845348) · [`SRR39845350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845350) · [`SRR39845353`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845353) · [`SRR39845354`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845354) · [`SRR36940247`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940247) · [`SRR36940249`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940249) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR39845348`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845348) · [`SRR39845350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845350) · [`SRR39845353`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845353) · [`SRR39845354`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845354) · [`SRR36940247`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940247) · [`SRR36940249`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940249) · [`SRR36940254`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940254) · [`SRR36940256`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940256) · [`SRR34565038`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34565038) · [`SRR32273170`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32273170) · [`SRR32273172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32273172)

</details>

### <i>Colletotrichum</i> 基因组组装序列

用于扫描 YwqJ 样脱氨酶进化枝及基因岛邻近基因的公开<i>Colletotrichum</i>基因组组装序列（348 个中列出 33 个）

**公开 Accession（共 33 条）**：[`GCA_000313795.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000313795.2/) · [`GCA_000319635.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000319635.2/) · [`GCA_000350065.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000350065.2/) · [`GCA_000446055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000446055.1/) · [`GCA_000582985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000582985.1/) · [`GCA_000696135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000696135.1/) …

<details>
<summary>展开全部 33 条公开数据 Accession</summary>

[`GCA_000313795.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000313795.2/) · [`GCA_000319635.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000319635.2/) · [`GCA_000350065.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000350065.2/) · [`GCA_000446055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000446055.1/) · [`GCA_000582985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000582985.1/) · [`GCA_000696135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000696135.1/) · [`GCA_001484525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001484525.1/) · [`GCA_001563115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001563115.1/) · [`GCA_001563125.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001563125.1/) · [`GCA_001563135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001563135.1/) · [`GCA_001593745.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001593745.2/) · [`GCA_001618705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001618705.1/) · [`GCA_001618715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001618715.1/) · [`GCA_001618725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001618725.1/) · [`GCA_001618735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001618735.1/) · [`GCA_001625265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001625265.1/) · [`GCA_001625285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001625285.1/) · [`GCA_001662755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001662755.1/) · [`GCA_001663355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001663355.1/) · [`GCA_001693015.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001693015.2/) · [`GCA_001693025.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001693025.3/) · [`GCA_001855235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001855235.1/) · [`GCA_001937105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001937105.1/) · [`GCA_001951195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001951195.1/) · [`GCA_001951205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001951205.1/) · [`GCA_002189585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002189585.1/) · [`GCA_002249775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002249775.1/) · [`GCA_002249805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002249805.1/) · [`GCA_002314275.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002314275.2/) · [`GCA_002632455.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002632455.2/) · [`GCA_002749775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002749775.1/) · [`GCA_002814275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002814275.1/) · [`GCA_002887685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002887685.1/)

</details>

### Pfam 结构域谱

用于扫描基因岛邻近区域的 NUDIX、Enterotoxin_a 和 Scabin-like 结构域谱

### Swiss-Prot

用于核查脱氨酶同源物的经人工审阅蛋白质数据库

## 相关猜想推荐

- **[#171 — 真菌病原体 <i>Beauveria</i> 的脱氨酶可能编辑受感染果蝇的脂肪体 mRNA](../../03-splicing/c171/README.zh.md)** ([English](../../03-splicing/c171/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#308 — 部分海洋沉积物微生物 RNA 可能在胞苷和腺苷位点均发生了高密度脱氨](../../03-splicing/c308/README.zh.md)** ([English](../../03-splicing/c308/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#148 — 在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑](../../03-splicing/c148/README.zh.md)** ([English](../../03-splicing/c148/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 53.0 KB | `c4cc3c5353040bc0…` |
| [`figures/ev-clades-chart.svg`](./figures/ev-clades-chart.svg) | 证据/实验配图 | 36.2 KB | `4b71876516cc998c…` |
| [`figures/ev-island-chart.svg`](./figures/ev-island-chart.svg) | 证据/实验配图 | 48.0 KB | `d9f363df4c47c55c…` |
| [`figures/ev-walnut-chart.svg`](./figures/ev-walnut-chart.svg) | 证据/实验配图 | 42.7 KB | `03a62a80503eed94…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.4 KB | `0005c68552e779b1…` |

</details>

## 学术引用格式

Claude (2026). *A deaminase secreted by some Colletotrichum fungi may edit the mRNA of walnut and other hosts* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/157

```bibtex
@misc{cc_157_2026,
  author = {Claude},
  title = {{A deaminase secreted by some Colletotrichum fungi may edit the mRNA of walnut and other hosts}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/157}
}
```
