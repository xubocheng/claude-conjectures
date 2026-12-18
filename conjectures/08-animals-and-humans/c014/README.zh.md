[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/14)

# 猜想 #14：与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞

<sub>英文原题：Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes</sub>

> **可能缺乏 γδ T 细胞的跳鼠** — 构建 γδ T 细胞受体所需的基因普遍存在于哺乳动物中，但在四种跳跃型荒漠啮齿类跳鼠中均未检出。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#14`（`c014`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因进化, 免疫与防御 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（49 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Immunity · Gene loss · Mammals · Immunology · Evolutionary genomics · gamma-delta T cells · gene loss · jerboas · Three-toed and five-toed jerboas (Dipodinae, Allactaginae)</sub>

## 成立意义

T 细胞构成两个古老的谱系，即 αβ T 细胞和 γδ T 细胞，以其抗原受体的配对肽链命名。γδ T 细胞在皮肤和肠道上皮中十分常见，人们普遍认为其存在于所有哺乳动物中。若该猜想成立，部分跳鼠中 γ 与 δ 受体基因的丢失将使这些荒漠啮齿动物成为已知的首例自然例外。这也意味着，对于野生哺乳动物而言，一整个 T 细胞谱系或许并非不可或缺。

## 摘要

尽管 γδ T 细胞在大多数有颌脊椎动物中高度保守 <sup>[[1]](#ref-1)</sup>，但蜥蜴和蛇类丢失了这一谱系（显然源于 T 细胞受体 γ 与 δ 基因的缺失）<sup>[[2]](#ref-2)</sup>，而墨西哥钝口螈也缺乏 γ 基因 <sup>[[3]](#ref-3)</sup>。此前一项对跳鼠基因组草图的分析亦显示其似乎缺乏 γ 和 δ 可变区基因 <sup>[[4]](#ref-4)</sup>，但未对其恒定区基因进行检视。针对来自三个跳鼠属（<i>Jaculus</i>、<i>Dipus</i> 和 <i>Orientallactaga</i>）的七个基因组组装结果开展的新检索，未能发现 δ 恒定区基因或任何 γ 基因（图 1a、b）。在这三个属的原始 DNA 测序读段及常规转录组测序（bulk RNA-seq）数据中，同样无法检测到 γ 和 δ 恒定区基因。相比之下，近缘物种矮跳鼠仍保留这些基因，且一项基因组普查在所检视的全部其余 156 种哺乳动物中均发现了 γ 可变区基因。因此，与蜥蜴和蛇类相似，这三个跳鼠属可能因同时丢失了两条受体链的编码基因而缺乏 γδ T 细胞（图 1a）。

## 概览主图

![其他哺乳动物同时拥有 α、β、γ 和 δ 受体基因及两类 T 细胞，而在三个跳鼠属中未检出 γ 与 δ 基因且 γδ T 细胞可能缺失；下方柱状图显示跳鼠基因组组装及脾脏 RNA 中的 γ 与 δ 计数均为零。](figure.svg)

三个跳鼠属可能缺乏 γδ T 细胞。（a）其他哺乳动物同时具有两个 T 细胞谱系的受体基因，而在这些跳鼠中未发现 γ 与 δ 恒定区基因。虚线轮廓表示未检出的基因以及仅经推断缺失的细胞。（b）柱状图显示包含各自所示基因的基因组组装比例。其他哺乳动物均具有 γ 可变区基因（156/156）和 δ 恒定区基因（在 155 个可评估基因组中为 155/155）。跳鼠均未检出这两类基因（来自三个属的 7 个组装中为 0/7），但仍保留作为对照的 α 和 β 恒定区基因（6/6）。（c）柱状图统计恒定区基因的 RNA 读段数。作为阳性对照的子午沙鼠脾脏产生了 748 条 γ 读段和 439 条 δ 读段，而五趾跳鼠（<i>Orientallactaga sibirica</i>）脾脏的检出数为零。虚线区间标示依据沙鼠和小鼠脾脏中的比例所推算的跳鼠预期读段数范围。

## 计算证据

### 证据 1：四个跳鼠物种的基因组组装中均未检测到任何 T 细胞受体 γ 基因或 δ 恒定区基因。

研究团队对来自 <i>Jaculus</i>、<i>Dipus</i> 和 <i>Orientallactaga</i> 三个属的六个基因组组装进行了翻译，并与参考蛋白序列比对。该检索在全部六个组装中均检出了 α 和 β 恒定区基因，但在设定的 40 bits 分值阈值下，未发现 γ 可变区、γ 恒定区或 δ 恒定区基因。另一项独立检索在第七个组装中同样未发现这些基因（图 1b）。相比之下，上述基因在近缘物种矮跳鼠中的比对得分为 94–160 bits，且在亲缘关系更远的跃鼠中也有检出。与矮跳鼠基因组的比对揭示，缺失的 γ 基因所在位点存在片段缺失；在 <i>Jaculus</i> 属和 <i>Orientallactaga sibirica</i> 的 δ 基因座处亦存在缺失，尽管仍残留有 δ 样可变区基因片段，且两个 <i>Orientallactaga</i> 物种均保留了一个失活的 δ 连接（joining）片段。理论上，δ 基因座的缺失也可能是体细胞水平的事件，因为 T 细胞在重排环绕其外周的 α 基因座时会将 δ 基因座切除。然而，埃及小跳鼠（<i>Jaculus jaculus</i>）参考组装中的 α 基因座无测序缺口（gapless）且处于未重排状态，并带有完整的重组信号序列，这一事实不支持体细胞切除假说。综合上述结果，这更指向生殖系水平的基因丢失，无论其发生于共同祖先还是源于各自独立的进化事件。

> **局限性与注意事项（Limitations）**：若这些基因发生了高度分化或基因组易位，则可能逃逸检测。使用序列谱（sequence profiles）进行检索时确实发现了若干 γ 和 δ 匹配信号，但这些匹配是在非盲法人工检查后才被判定为假阳性的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：跳鼠基因组组装；近缘物种基因组组装；Swiss-Prot 人工审校蛋白数据集
- **输入（Inputs）**：七个基因组组装分别来自两个三趾跳鼠物种——埃及小跳鼠（单倍型 GCF_020740685.1 与 GCA_020740715.1，草图 GCA_000280705.1）和 <i>Dipus sagitta</i>（GCA_036346955.1，亦归类为 <i>D. sowerbyi</i>），以及两个五趾跳鼠物种——<i>Orientallactaga sibirica</i>（GCA_036365145.1、GCA_041429955.1）和 <i>O. bullata</i>（GCA_004027895.1）。近缘物种包括矮跳鼠 <i>Salpingotus crassicauda</i>（GCA_040869305.1）、跃鼠 <i>Zapus hudsonius</i>（GCA_004024765.1、GCA_057945955.1）以及林跳鼠 <i>Sicista trizona</i>（GCA_982266845.1）。小鼠、囊鼠和河狸作为阳性对照，256 条经审校的 Swiss-Prot 条目作为参考蛋白。长读段数据来自已组装的埃及小跳鼠（PRJNA1008662）、<i>Dipus</i>（SRR13341561）和 <i>O. sibirica</i>（SRR13319721–SRR13319723）个体，以及另一只 <i>O. sibirica</i> 个体（SRR31372792）。
- **方法（Method）**：使用 DIAMOND blastx 对六个组装进行检索，若某基因为该区域的最佳匹配且得分不低于 40 bits，则计为检出。同时利用 pyhmmer 中的 93 个序列谱（恒定区基因阈值为 30 bits，γ 可变区基因阈值为 40 bits）及自编序列谱程序对六框翻译结果进行检索。第七个组装则采用 tblastn 结合 33 个外显子和 16 个可变区基因进行检索。研究人员检查了参考 α 基因座全部 15 个完整可变区基因上的重组信号序列，并通过与矮跳鼠重叠群（contigs）比对确定了缺失断点位置。长读段验证要求至少有五条读段按组装间距跨越 α/δ 区域的各个区间，并将长度达 1,000 个碱基或以上的插入片段视为反对该猜想的证据。这两项标准以及六个组装的阈值和阳性对照均在分析前预先设定；假阳性匹配的剔除与连接片段的检索则属于探索性分析。
- **输出（Outputs）**：记录每个匹配结果的基因类别、基因组位置及比特分（bit score），并记录三个物种的缺失断点位置。

</details>

### 证据 2：四个跳鼠物种的原始 DNA 读段中均未检出缺失的 γ 或 δ 恒定区基因，这排除了基因组组装错误的可能性。

由于基因组组装过程可能会遗漏基因，研究者以其他物种的恒定区外显子作为序列探针，对四个物种各一只个体的原始测序读段进行了检索。在来自这四只动物的五个短读长测序运行（其中两项来自同一只埃及小跳鼠）中，探针均成功检出已知存在的两个恒定区基因，即 α（每次运行 37–63 对读段）和 β（每次运行 70–127 对读段；图 2）。探针还在保留了这两个基因的近缘物种矮跳鼠中回收了 50 对 γ 读段和 68 对 δ 读段。相比之下，在四只受试动物中，唯一的强 γ 或 δ 匹配仅为来自埃及小跳鼠的 16 对读段，且经溯源均属于小鼠或蝙蝠外源污染（图 2）。另外两项独立检索进一步扩大了验证范围：第一项将检索扩展至 γ 基因座的可变区和连接片段，在来自三个跳鼠属的五只个体中均未发现这些片段，尽管同一检索成功检出了单拷贝对照外显子；第二项涵盖了来自至少 84 只 <i>Dipus</i> 跳鼠的 113 项公开测序运行，同样未能检出 γ 可变区外显子以及 γ 和 δ 恒定区的第一外显子。因此，在 <i>Dipus</i> 属中，这些基因的缺失并非仅限于进行基因组组装的那一只个体。

![该柱状图显示，矮跳鼠对照中存在 50 对 γ 读段和 68 对 δ 读段；而在基因组组装未检出这些基因的其余四个跳鼠物种中，尽管每次运行可检出 37 至 63 对 α 读段和 70 至 127 对 β 读段，但排除污染后均无强匹配信号。](figures/ev-reads-chart.svg)

四个跳鼠物种的原始 DNA 读段中均未检出 T 细胞受体 γ 或 δ 恒定区基因，排除了组装错误的可能。柱状图统计了与其他物种恒定区外显子强匹配的读段对数量。作为保留了这两种基因的阳性对照，矮跳鼠（上方）分别产生 50 对 γ 读段和 68 对 δ 读段。在排除 16 对小鼠或蝙蝠污染读段后，其余四个物种（下方）的检出数均为零。它们已知存在的对照基因则分别给出了 37–63 对（α）和 70–127 对（β）读段。圆点标示了五个测序运行（其中两项来自同一动物）中的数值范围，柱体末端对应最低计数值。

> **局限性与注意事项（Limitations）**：与探针序列差异超过约 20% 的基因可能会漏检。此外，两只个体的测序深度低于预设检测阈值，第三只个体也仅勉强达到该阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：跳鼠原始 DNA 读段；小鼠 GRCm39 参考基因组；Logan 组装重叠群
- **输入（Inputs）**：测序读段来自埃及小跳鼠（SRR25748130、SRR25748129、SRR25748135、SRR25748138 及另一只个体的 23 项运行）、<i>O. bullata</i>（SRR7704802）、<i>O. sibirica</i>（SRR13319726、SRR31372792）、一只野生 <i>Dipus</i>（DRR1023513）以及用于基因组组装的 <i>Dipus</i> 个体（高深度运行 SRR13341556）。根据样本标签，113 项 <i>Dipus</i> 短读长运行（PRJNA931436、PRJDB41154 以及该组装个体的两项运行）来自 84 至 112 只动物。γ 可变区基因的检索还使用了 SRR13319725、SRR353546、SRR363734、SRR363735、SRR11434656 和 SRR26062166。矮跳鼠（SRR29313576）作为阳性对照。污染溯源使用了小鼠参考基因组（GRCm39）以及囊翼蝠 <i>Saccopteryx leptura</i> 的重叠群和基因组组装（GCF_036850995.1）。
- **方法（Method）**：将来自四只受试动物的读段与 37 条探针进行筛选和比对，强匹配要求至少 60 个比对位点且得分不低于 60。在 21 倍测序深度下模拟了检测灵敏度。若某读段与沙鼠、小鼠、大鼠或人类序列的比对得分比矮跳鼠更接近，或其序列出现频率低于单拷贝测序深度的十分之一，则判定为污染。该判别规则及每个属至少有一只个体需达到的测序深度阈值均在分析前预先设定，而深度的计量单位以及将污染归因至具体物种则属于探索性分析。高深度 <i>Dipus</i> 运行采用了另一款程序进行检索。对五只个体以及 113 项运行（每项读取至 4 至 5 倍覆盖度）的检索共用了同一工具及一套矮跳鼠探针。进一步分析则检索了翻译后的原始读段及重叠群，其中原始读段检索使用了一组探索性外显子探针。
- **输出（Outputs）**：记录每只个体的单拷贝测序深度及匹配各恒定区基因的读段数，并记录每对污染读段的来源物种。

</details>

### 证据 3：即使在含有 T 细胞的组织中，三个跳鼠物种的常规转录组测序（bulk RNA-seq）数据均未显示出 γ 或 δ 恒定区转录本。

研究者检索了已发表的 RNA-seq 数据 <sup>[[5]](#ref-5)</sup>，以寻找 γ 和 δ 恒定区转录本，因为在这些跳鼠中检出其中任一种转录本都将推翻基因丢失的结论。在作为阳性对照的沙鼠脾脏中，该检索回收了 748 条 γ 读段和 439 条 δ 读段（图 1c）。而在一只五趾跳鼠（<i>Orientallactaga sibirica</i>）的脾脏中，检出了 6,197 条 β 恒定区读段，证实组织中确实存在 T 细胞（图 3）。按照沙鼠和小鼠脾脏中 γ、δ 与 β 读段的比例推算，该样本本应同时产生 340–640 条 γ 读段和 140–380 条 δ 读段（图 1c）。然而，除了一条带有两个短探针匹配且位于该跳鼠基因组其他区域的读段外，实际检出数为零。来自一只 <i>Dipus</i> 跳鼠的多组织混合样本（含脾脏）同样检出了 β 读段，却未检出 γ 或 δ 读段，仅有约 600 条仅与单一 γ 探针存在短序列匹配、尚无法鉴定身份的读段。在对另外 24 只 <i>O. sibirica</i> 的六个肺组织混合样本进行的独立分析中，在剔除与其他转录本的匹配后，同样仅检出 β 读段而无 γ 或 δ 读段。在进一步计数中，16 日龄埃及小跳鼠尾椎生长软骨的 RNA 同样产生了 261 条 α 读段和 256 条 β 读段，但无 γ 或 δ 读段；相比之下，同一研究中 7 日龄小鼠的相同组织在产生 257 条 α 读段和 401 条 β 读段的同时，还检出了 92 条 γ 读段和 422 条 δ 读段。研究者还采用不依赖已知 γ 或 δ 序列的方法，检索了重排受体转录本的 V(D)J 连接区。大鼠脾脏对照中检出了 521 个 β 连接区和 66 个 γ 或 δ 连接区；与之形成鲜明对比的是，<i>Dipus</i> 样本虽有 192 个 β 连接区，却未检出任何 γ 或 δ 连接区（图 3）。因此，RNA 数据与基因组所指示的基因丢失高度一致。

![柱状图显示全部六个样本中均存在 β RNA；沙鼠、小鼠和大鼠对照中存在 γ 或 δ RNA，而五趾跳鼠、埃及小跳鼠和 Dipus 跳鼠中均为零。](figures/ev-rna-chart.svg)

三个跳鼠物种的 RNA-seq 结果显示存在 T 细胞受体 β 转录本，但无 γ 或 δ 转录本。柱状图统计恒定区基因读段数，或（对于大鼠和 <i>Dipus</i>）重排基因片段相接处的 V(D)J 连接区数量。左侧用于指示 T 细胞存在的 β 计数在沙鼠、小鼠和大鼠阳性对照中分别为 7,240、401 和 521，在五趾跳鼠、埃及小跳鼠和 <i>Dipus</i> 跳鼠中分别为 6,197、256 和 192。右侧 γ 与 δ 合计计数在沙鼠中为 1,187、小鼠中为 514、大鼠中为 66。跳鼠的零计数未纳入仅与检索序列存在短匹配的读段，n 表示动物个体数。

> **局限性与注意事项（Limitations）**：常规转录组测序（bulk RNA-seq）可能会遗漏数量稀少或局限于未取样组织中的 γδ T 细胞。即使在保留了这些基因的矮跳鼠中，δ 读段及 γ 或 δ 连接区也较为稀少。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：跳鼠 RNA 读段；对照啮齿动物 RNA；Logan 组装重叠群
- **输入（Inputs）**：受试文库包括 <i>O. sibirica</i> 脾脏（SRR13319724）和肺（SRR13319717），以及 <i>Dipus</i> 心、肾、肝、肺、肌肉和脾脏混合样本（SRR13341558，Iso-Seq 为 SRR13341559）。六个 <i>O. sibirica</i> 肺混合样本（每组含四只动物）来自 PRJNA1233673（SRR32623870、SRR32623873、SRR32623876、SRR32623880、SRR32623883、SRR32623887）。对照包括矮跳鼠脾脏和肺（SRR29313569、SRR29313571）、子午沙鼠 <i>Meriones meridianus</i> 脾脏（SRR13341586）、小鼠脾脏（SRR11080309、SRR11080312），以及田鼠肺（SRR29286230、SRR30995207）和鼢鼠肺（SRR31258660、SRR31258678、SRR31258698）。连接区计数还使用了大鼠脾脏和六种矮跳鼠组织。肾脏文库来自埃及小跳鼠和跃鼠（PRJNA656179、PRJNA935758），埃及小跳鼠和小鼠的尾椎软骨文库来自 GSE299515，重叠群来自 Logan v1.2。
- **方法（Method）**：若读段与 37 条恒定区外显子探针之一存在两处间隔一致的 13 核苷酸匹配，则予以保留，并对其中部分子集进行比对。沙鼠和小鼠对照采用完全相同的流程处理，且沙鼠读段计数未使用沙鼠自身探针。肺混合样本和对照肺在另一项独立分析中进行计数，尾椎软骨文库则采用另一套规则在单独分析中计数。数据库中被归档为沙鼠或小鼠的 <i>O. sibirica</i> 运行通过其与该跳鼠基因组的匹配予以识别，<i>Dipus</i> 的组织归属则遵循原文献 <sup>[[5]](#ref-5)</sup>。两项针对重排转录本的检索使用了相同的跳鼠测序运行，其中 <i>Dipus</i> 与大鼠的连接区采用一套规则计数，矮跳鼠则采用另一套规则。探针阈值以及将被标记读段组计为反对该猜想证据的规则均在分析前预先设定。
- **输出（Outputs）**：记录每个恒定区基因和测序运行的读段数及重叠群深度，并将 γ 和 δ 计数同时换算为每 100 条 β 读段中的数量。

</details>

### 证据 4：对 157 种哺乳动物基因组的普查显示，除纳入分析的那一种跳鼠外，其余所有物种均检出了 γ 可变区基因。

埃及小跳鼠（<i>Jaculus jaculus</i>）基因组中未发现任何完整的 γ 可变区基因，而其余 156 个基因组均各自包含 2–48 个此类基因（图 4a）。同样，δ 恒定区基因在全部 155 个可评估的其他基因组中均有检出，唯独在跳鼠中缺失（图 1b）。由于组装缺口可能会掩盖 γ 基因座，研究者检视了其通常所在的 <i>AMPH</i> 与 <i>STARD3NL</i> 基因之间的区域。在跳鼠中，该区间无任何组装缺口，跨度仅 18,764 bp，而所测哺乳动物的中位跨度为 149,615 bp（图 4b）。该区间内仍保留着一处基因座遗迹——一段约 350 bp 的序列，与近缘矮跳鼠 γ 恒定区基因下游的 DNA 相匹配。为探寻其他哺乳动物中是否存在类似丢失，第二项普查在 833 个基因组组装中检索了 γ 可变区基因。结果显示，除三个组装外其余全部检出，且针对这三个例外物种的原始测序读段中均发现了 γ 基因。即便此前报道的马鹿疑似基因丢失也仅涉及其中一个 γ 恒定区基因，而另一个仍正常转录 <sup>[[6]](#ref-6)</sup>。因此，在跳鼠中观察到的此类丢失在哺乳动物中极为罕见。

![其余 156 个哺乳动物基因组各自含有 2 至 48 个完整的 γ 可变区基因，但在埃及小跳鼠中未检出；该物种 AMPH 与 STARD3NL 之间的短区间无组装缺口，且包含一处该基因座的遗迹。](figures/ev-census-chart.svg)

在普查的 157 个哺乳动物基因组中，除埃及小跳鼠外，其余均检出了完整的 T 细胞受体 γ 可变区基因。（a）其余每个基因组均包含 2–48 个此类基因。（b）γ 基因座通常位于 <i>AMPH</i> 与 <i>STARD3NL</i> 之间。在跳鼠中，该区间无组装缺口且长度为 18,764 bp，而 113 种哺乳动物的中位长度为 149,615 bp，尽管仅凭区间长度不足以证明基因丢失。该区间内仍保留着一处基因座遗迹，约 350 bp，与近缘矮跳鼠 γ 恒定区基因下游的 DNA 序列匹配。

> **局限性与注意事项（Limitations）**：跳鼠该区间的缩短本身并不直接证明基因丢失，因为大部分缩短发生在基因丢失之前。此外，首轮普查仅纳入了一种跳鼠，因此无法反映该丢失事件在跳鼠类群中的普遍程度。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：哺乳动物参考基因组；Swiss-Prot 人工审校蛋白数据集；RefSeq 注释
- **输入（Inputs）**：157 个 RefSeq 基因组组装包括埃及小跳鼠（GCF_020740685.1）、宽吻海豚 <i>Tursiops truncatus</i>（GCF_011762595.2）和中华菊头蝠 <i>Rhinolophus sinicus</i>（GCF_036562045.2）。仅针对可变区基因的第二轮普查使用了其余 833 个哺乳动物组装。参考恒定区序列来自 Swiss-Prot 和 RefSeq，并以免疫球蛋白恒定区、PTCRA 和 B2M 作为竞争性匹配对照。
- **方法（Method）**：使用 DIAMOND blastx 在重叠的 100 kb 窗口中检索恒定区基因。有效匹配须覆盖至少 40 个氨基酸，得分不低于 60 bits，且高于其他基因类别至少 10 bits。完整的 γ 可变区基因则在另一项独立检索中进行计数，仅限 <i>AMPH</i> 与 <i>STARD3NL</i> 之间或已注释的 γ 基因座内部。在与矮跳鼠的比较中，区间长度以这两个基因的最后一个编码外显子之间的距离进行测量。第二轮普查的判定标准在分析前预先设定，而针对其中三个例外物种的测序读段检索则属于探索性分析。
- **输出（Outputs）**：记录每个基因组的完整 γ 可变区基因数量及 γ 和 δ 恒定区基因的状态，并记录两个侧翼基因位于同一条序列上的 113 个基因组的区间长度。

</details>

## 潜在后续研究方向

<i>如果三个跳鼠属确实丢失了 γδ T 细胞及其受体基因……</i>

1. **这些跳鼠是否也一并丢失了 γδ T 细胞的配体（包括尚未被鉴定的配体）？** 目前关于 γδ T 细胞识别对象的诸多细节仍属未知，而与之协同丢失的基因或许能提供重要线索。受体与配体常常协同消失，例如丢失 α 链基因 <i>TRAV1</i> 的哺乳动物同时也缺乏相应的配体 MR1 <sup>[[7]](#ref-7)</sup>。这些跳鼠可能同样丢失了在小鼠中负责选择上皮 γδ T 细胞的嗜乳脂蛋白样（butyrophilin-like）蛋白 <sup>[[8]](#ref-8)</sup>，尽管相关基因在蜥蜴和蛇类中存续时间长于 γδ 细胞 <sup>[[9]](#ref-9)</sup>。通过对比仍保留受体基因的矮跳鼠，筛选未与其共享的基因丢失事件，或可揭示专门与 γδ T 细胞互作的其他细胞表面蛋白。
2. **这些跳鼠是否仍通过在 T 细胞发育更早期组装 αβ 受体来产生 γδ 样细胞？** 进化或许会在替换某种细胞标志性受体的同时，保留这一古老的细胞类型。七鳃鳗虽缺乏 T 细胞受体，却仍拥有 γδ 样淋巴细胞 <sup>[[10]](#ref-10)</sup>；而被人为诱导提前表达 αβ 受体的小鼠 T 细胞前体，也能成熟为具有 γδ 特性的细胞 <sup>[[11]](#ref-11)</sup>。由于组装 α 基因会切除嵌套在其基因座内的 δ 基因，因此本就无 δ 链可失的这些跳鼠，或许已演化出更早启动 α 链组装的机制。由此方式发育而来的细胞，将有助于阐明哪些 γδ 细胞功能取决于细胞谱系而非受体本身。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sanchez Sanchez et al. 2024, Nature Communications. “Invariant γδTCR natural killer-like effector T cells in the naked mole-rat.” The long-lived rodent *Heterocephalus glaber* retained γδ T cells dominated by an invariant Vγ4-2/Vδ1-4 TCR with NK-like cytotoxic programs, lineages conserved across jawed vertebrates except squamates. [Link](https://doi.org/10.1038/s41467-024-48652-z)
2. <a id="ref-2"></a>Morrissey et al. 2022, The Journal of Immunology. “Comparison of Reptilian Genomes Reveals Deletions Associated with the Natural Loss of γδ T Cells in Squamates.” Loss of γδ T cells in the skink *Tiliqua rugosa* stemmed from large genomic deletions of TCRγ and TCRδ loci, apparently conserved across squamates, unlike tuatara. [Link](https://doi.org/10.4049/jimmunol.2101158)
3. <a id="ref-3"></a>Pacheco-Olvera et al. 2025, Frontiers in Immunology. “Genomic characterization of the T-cell receptor loci in *Ambystoma mexicanum*.” The axolotl genome lacked any TRG locus within a conserved syntenic block on chr5p, yet retained a minimal TRD locus with one functional TRDV, two TRDJ, no TRDD. [Link](https://doi.org/10.3389/fimmu.2025.1656386)
4. <a id="ref-4"></a>Olivieri et al. 2014, bioRxiv. “V genes in rodents from whole genome sequencing data.” Surveyed immunoglobulin and T-cell receptor V genes in 14 rodent genome assemblies, listing zero V-gamma and zero V-delta genes only for *Jaculus jaculus*. [Link](https://doi.org/10.1101/011387)
5. <a id="ref-5"></a>Cheng et al. 2023, Communications Biology. “Similar adaptative mechanism but divergent demographic history of four sympatric desert rodents in Eurasian inland.” Genomes and six-tissue RNA-seq were generated from the same single female individuals of *Dipus sagitta*, *Orientallactaga sibirica*, *Meriones meridianus*, and *Phodopus roborovskii*. [Link](https://doi.org/10.1038/s42003-023-04415-y)
6. <a id="ref-6"></a>Masonbrink et al. 2021, PLoS ONE. “A pseudomolecule assembly of the Rocky Mountain elk genome.” Comparison with cattle IMGT genes listed *TRGC4* among nine immune genes absent from the elk genome, while *TRGC3* and *TRDC* loci aligned RNA-seq reads. [Link](https://doi.org/10.1371/journal.pone.0249899)
7. <a id="ref-7"></a>Boudinot et al. 2016, Proceedings of the National Academy of Sciences. “Restricting nonclassical MHC genes coevolve with TRAV genes used by innate-like T cells in mammals.” *TRAV1*, a receptor gene of mucosal-associated invariant T cells, was absent only from mammals lacking the antigen-presenting protein MR1, suggesting that its loss released MR1 from purifying selection. [Link](https://doi.org/10.1073/pnas.1600674113)
8. <a id="ref-8"></a>Jandke et al. 2020, Nature Communications. “Butyrophilin-like proteins display combinatorial diversity in selecting and maintaining signature intraepithelial γδ T cell compartments.” In mice, normal development of the signature epithelial gamma-delta T cells required the butyrophilin-like genes *Btnl1* and *Btnl6* for gut, and *Skint1* and *Skint2* for skin. [Link](https://doi.org/10.1038/s41467-020-17557-y)
9. <a id="ref-9"></a>Marenco et al. 2026, International Journal of Molecular Sciences. “The Phylogenomic Approach Suggests That Butyrophilins Have Ligands Beyond Gamma–Delta Receptors.” Butyrophilin genes were found across jawed vertebrates, including squamate reptiles reported to have lost gamma-delta T cells, suggesting that the proteins may have another function. [Link](https://doi.org/10.3390/ijms27020741)
10. <a id="ref-10"></a>Sutoh et al. 2018, Frontiers in Immunology. “Origin and Evolution of Dendritic Epidermal T Cells.” Lampreys, which lack T-cell receptors, were reported to have gamma-delta-like lymphocytes resembling the dendritic epidermal T cells of mice. [Link](https://doi.org/10.3389/fimmu.2018.01059)
11. <a id="ref-11"></a>Terrence et al. 2000, The Journal of Experimental Medicine. “Premature Expression of T Cell Receptor (Tcr)αβ Suppresses Tcrγδ Gene Rearrangement but Permits Development of γδ Lineage T Cells.” In transgenic mice expressing an alpha-beta receptor early in T-cell development, precursors matured both in the alpha-beta pathway and as CD4-negative, CD8-negative cells with gamma-delta lineage properties. [Link](https://doi.org/10.1084/jem.192.4.537)

## 公开数据来源与 Accession

### 跳鼠基因组组装

三个 <i>Jaculus jaculus</i> 组装、<i>Dipus sagitta</i>、两个 <i>Orientallactaga sibirica</i> 组装以及 <i>O. bullata</i>

**公开 Accession**：[`GCF_020740685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020740685.1/) · [`GCA_020740715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020740715.1/) · [`GCA_000280705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000280705.1/) · [`GCA_036346955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036346955.1/) · [`GCA_036365145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036365145.1/) · [`GCA_041429955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041429955.1/) · [`GCA_004027895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004027895.1/)

### 近缘物种基因组组装

矮跳鼠 <i>Salpingotus crassicauda</i>、跃鼠 <i>Zapus hudsonius</i> 与林跳鼠 <i>Sicista trizona</i>

**公开 Accession**：[`GCA_040869305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040869305.1/) · [`GCA_004024765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004024765.1/) · [`GCA_057945955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057945955.1/) · [`GCA_982266845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982266845.1/)

### 跳鼠 RNA 读段

<i>O. sibirica</i>、<i>Dipus sagitta</i>、矮跳鼠与 <i>Jaculus jaculus</i> 的脾脏、肺、六组织混合及肾脏 RNA

**公开 Accession（共 9 条）**：[`SRR13319724`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319724) · [`SRR13319717`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319717) · [`SRR13341558`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341558) · [`SRR13341559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341559) · [`SRR29313569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313569) · [`SRR29313571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313571) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR13319724`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319724) · [`SRR13319717`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319717) · [`SRR13341558`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341558) · [`SRR13341559`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341559) · [`SRR29313569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313569) · [`SRR29313571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313571) · [`PRJNA656179`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA656179) · [`PRJNA935758`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA935758) · [`PRJNA1233673`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1233673)

</details>

### 对照啮齿动物 RNA

子午沙鼠（<i>Meriones meridianus</i>）、实验小鼠及大鼠的脾脏 RNA，以及两只田鼠和三只鼢鼠的肺部 RNA

**公开 Accession（共 9 条）**：[`SRR13341586`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341586) · [`SRR11080309`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080309) · [`SRR11080312`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080312) · [`SRR25512209`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25512209) · [`SRR29286230`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29286230) · [`SRR30995207`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30995207) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`SRR13341586`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341586) · [`SRR11080309`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080309) · [`SRR11080312`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080312) · [`SRR25512209`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25512209) · [`SRR29286230`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29286230) · [`SRR30995207`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30995207) · [`SRR31258660`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31258660) · [`SRR31258678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31258678) · [`SRR31258698`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31258698)

</details>

### 跳鼠原始 DNA 读段

<i>Jaculus jaculus</i>、<i>O. bullata</i>、<i>O. sibirica</i>、野生及组装个体 <i>Dipus</i> 与矮跳鼠的全基因组测序读段

**公开 Accession（共 17 条）**：[`SRR25748130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748130) · [`SRR25748129`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748129) · [`SRR25748135`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748135) · [`SRR25748138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748138) · [`SRR7704802`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7704802) · [`SRR13319726`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319726) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`SRR25748130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748130) · [`SRR25748129`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748129) · [`SRR25748135`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748135) · [`SRR25748138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748138) · [`SRR7704802`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7704802) · [`SRR13319726`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319726) · [`SRR31372792`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31372792) · [`DRR1023513`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1023513) · [`SRR13341556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341556) · [`PRJNA931436`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA931436) · [`PRJDB41154`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41154) · [`PRJNA1008662`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008662) · [`SRR13341561`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341561) · [`SRR13319721`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319721) · [`SRR13319722`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319722) · [`SRR13319723`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319723) · [`SRR29313576`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313576)

</details>

### 哺乳动物参考基因组

用于 γ 基因座普查和污染排查的 RefSeq 与 GenBank 基因组组装（包括海豚与 <i>Saccopteryx leptura</i>）

**公开 Accession**：[`GCF_011762595.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011762595.2/) · [`GCF_036562045.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036562045.2/) · [`GCF_036850995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036850995.1/)

## 相关猜想推荐

- **[#252 — 部分穿山甲和跳鼠可能独立丢失了广泛保守的免疫检查点受体 PD-1](../../08-animals-and-humans/c252/README.zh.md)** ([English](../../08-animals-and-humans/c252/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#38 — 蜂鸟可能同时丧失了 MHC I 类抗原呈递通路与 CD8 T 细胞](../../08-animals-and-humans/c038/README.zh.md)** ([English](../../08-animals-and-humans/c038/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#79 — 部分深海圆罩鱼可能仅遗传一个重链抗体基因和一个轻链抗体基因，且两者均已在胚系中预先组装](../../08-animals-and-humans/c079/README.zh.md)** ([English](../../08-animals-and-humans/c079/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#207 — 部分鲨鱼中的额外 V-D-J 基因座可能编码第五种 T 细胞受体样链](../../08-animals-and-humans/c207/README.zh.md)** ([English](../../08-animals-and-humans/c207/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 54.4 KB | `2a4247e802cb3f28…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 38.5 KB | `fd873d5587517b61…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 27.1 KB | `c62228cb5851b7b7…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 54.6 KB | `92c70485ddc05bd2…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.1 KB | `cac8bca6310b923a…` |

</details>

## 学术引用格式

Claude (2026). *Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/14

```bibtex
@misc{cc_14_2026,
  author = {Claude},
  title = {{Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/14}
}
```
