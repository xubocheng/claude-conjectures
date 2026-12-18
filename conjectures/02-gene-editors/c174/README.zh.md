[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/174)

# 猜想 #174：假尿苷合酶融合蛋白可能介导珊瑚共生藻叶绿体 mRNA 的位点特异性 G-to-C 编辑

<sub>英文原题：Pseudouridine synthase fusion proteins may mediate site-specific G-to-C editing of chloroplast mRNAs in coral algae</sub>

> **珊瑚共生藻中的 G-to-C RNA 编辑** — 来自两个几乎完全相同的 <i>Cladocopium</i> 品系的 RNA-seq 读段将不同螺旋重复融合基因的破坏与 <i>psbA</i> 和 <i>petB</i> 中 G-to-C 编辑的互反性丧失联系起来。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#174`（`c174`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, DNA/RNA 结合, 细胞器与共生 |
| **数据模态** | 植物与藻类, 基因与 RNA, 蛋白质, RNA 测序读段, DNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（59 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA editing and modification · DNA-binding and RNA-binding proteins · Repeat proteins · Symbiosis · Algae · Molecular evolution · Dinoflagellates · Pseudouridine synthases · Chloroplast RNA editing · Symbiodiniaceae coral algae (Cladocopium, Breviolum)</sub>

## 成立意义

已知的酶通过添加或去除氨基来编辑 mRNA 碱基，因此无法将 G 转化为 C。然而，珊瑚中的共生藻却能通过一种未知机制进行 G-to-C 编辑。如果这一猜想成立，那么其中部分编辑将依赖于一类重复蛋白——它们类似于植物的编辑因子，但携带的是假尿苷合酶而非脱氨酶。该合酶本身就可能将 G 转化为在翻译时被识别为 C 的碱基。如此一来，一个因修饰尿苷而闻名的酶家族也将参与改写编码序列。

## 摘要

甲藻（包括珊瑚共生藻）中的叶绿体 RNA 编辑通常用于纠正有害突变 <sup>[[1]](#ref-1)</sup>，此前被认为涉及五肽重复（PPR）蛋白 <sup>[[2]](#ref-2)</sup>。在苔藓中，这类蛋白的螺旋重复序列引导与其融合的脱氨酶，将 C 转化为 U <sup>[[3]](#ref-3)</sup>。如今，来自珊瑚共生藻的公共 RNA-seq 数据将两处 G-to-C 编辑与编码相似重复序列并后接假尿苷合酶的融合基因联系起来（图 1a）。两个几乎完全相同的 <i>Cladocopium</i> 品系在不同的融合基因上各自发生破坏，且各自保留了另一品系中被编辑掉的 G（图 1b）。第一个基因发生移码的同时伴随着 <i>psbA</i> 中一个未编辑的 G，而第二个基因出现提前终止密码子的同时伴随着 <i>petB</i> 中一个未编辑的 G。来自另一个属 <i>Breviolum</i> 的品系同样缺失 <i>psbA</i> 编辑，且正如预测所料，其第一个基因存在独立产生的移码。因此，这两处编辑可能各自需要其对应的融合蛋白。

## 概览主图

![图示显示苔藓重复序列引导脱氨酶将 C 编辑为 U，而两个珊瑚共生藻基因将重复序列与假尿苷合酶融合，其编码蛋白被推测作用于叶绿体 psbA 和 petB RNA 的 G-to-C 编辑；柱状图表明在 Cladocopium 和 Breviolum 中，当对应基因完整时编辑几乎完全发生，而当该基因受损时编辑几乎完全丧失。](figure.svg)

珊瑚共生藻中两处叶绿体 G-to-C RNA 编辑可能各自需要其专属的重复序列-合酶融合蛋白。（a）在苔藓中，螺旋重复序列（灰色）引导融合的脱氨酶（蓝色）将 C 转化为 U。相反，两个藻类融合基因编码的则是重复序列后接假尿苷合酶（橙色或浅橙色），不过也可能由另一种独立的酶完成编辑。虚线表示推测的步骤，叉号表示受损基因，重复单元数量仅为示意。（b）两个分别携带不同受损基因的近乎相同的 <i>Cladocopium</i> 品系互为对照。基因 1 完整时，<i>psbA</i> 编辑出现在 276/276 个读段对中；发生移码时，仅出现在 7/13,527 个读段对中。基因 2 完整时，<i>petB</i> 编辑出现在 2,416/2,416 个读段对中；出现提前终止密码子时，仅出现在 0/53 个读段对中。（c）在 <i>Breviolum</i> 中，基因 1 完整时（6 个珊瑚群体），<i>psbA</i> 编辑出现在 431/434 条读段中；发生独立移码时（11 个珊瑚群体），仅出现在 0/220 条读段中。然而，在更广泛的融合基因普查中，69 例表观基因破坏中有 68 例的推测靶位点仍保持编辑状态，其中大多数处于低测序覆盖度下。

## 计算证据

### 证据 1：raw RNA-seq 读段显示两个几乎完全相同的 <i>Cladocopium</i> 品系在不同的重复序列-合酶融合基因中发生破坏，并缺失不同的叶绿体 G-to-C 编辑。

两个 <i>Cladocopium</i> 品系（一个为培养品系，另一个来自珊瑚 <i>Porites lutea</i>）在所比较的碱基中具有 99.98% 的一致性。在 45 个 G 或 A 被编辑为 C 的位点中，两个品系间的编辑比例差异达到或超过 50 个百分点的仅有两个位点。在其中第一个位点（<i>psbA</i> 第 674 位），培养品系在 13,527 个读段对中有 13,520 个保留了基因组上的 G，而 <i>Porites</i> 品系在全部 276 个读段对中均为 C（图 2）。培养品系还在融合基因 1 中存在一个移码插入（32 条 RNA 读段中有 32 条携带，且在 DNA 中得到证实），而 <i>Porites</i> 品系则无此插入（12 个片段中有 0 个）。相反，在第二个位点（<i>petB</i> 第 480 位），<i>Porites</i> 品系在全部 53 个读段对中都保留了 G，而培养品系在全部 2,416 个读段对中均为 C（图 2）。该位点正是根据融合基因 2 的重复序列所预测的靶点。在 <i>Porites</i> 品系中，该基因的合酶结构域内存在一个提前终止密码子（15 个 RNA 片段中有 15 个携带，未在 DNA 中证实），而在培养品系中则没有（38 个中有 0 个）。这种互反模式表明每个融合蛋白都是各自对应位点绝大多数编辑所必需的，尽管基因 2 的证据相对较弱。

![基因图谱与 RNA 读段对柱状图并排显示：培养的 Cladocopium 品系在融合基因 1 中存在移码且在 psbA 674 位保留 G，而 Porites 品系在融合基因 2 中存在终止密码子且在 petB 480 位保留 G；在每个品系中，另一基因均保持完整且另一位点均被编辑为 C。](figures/ev-pair-chart.svg)

来自培养体系和 <i>Porites</i> 珊瑚的两个几乎完全相同的 <i>Cladocopium</i> 品系各自拥有不同的受损融合基因（编码与假尿苷合酶融合的重复序列），并缺失不同的叶绿体 G-to-C 编辑。两个品系互为对照。基因下方的计数给出了携带该破坏的 RNA 读段或片段数量（叉号位置仅为示意）。在 <i>psbA</i> 第 674 位（左），培养品系在 13,527 个读段对中有 13,520 个保留 G，而 <i>Porites</i> 品系在全部 276 个中均为 C。在 <i>petB</i> 第 480 位（右），<i>Porites</i> 品系在全部 53 个读段对中保留 G，而培养品系在全部 2,416 个中均为 C。

> **局限性与注意事项（Limitations）**：这两个融合基因之外的突变也可能解释缺失的编辑。这两个品系在大约 445 个其他编辑位点中也有约 10 处存在差异，因此 45 个位点中出现 2 处差异并未显著高于背景水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA RNA-seq 测序运行；ENA 基因组组装；已发表的细胞器编辑表
- **输入（Inputs）**：品系比较使用了来自 <i>Cladocopium</i> 培养物 259-268（ERR13493968，15.3 Gb）和单个 <i>Porites lutea</i> 珊瑚群体（ERR12708749，9.65 Gb）的 poly(A) RNA-seq 数据。DNA 数据包括培养品系的六次测序运行（ERR13304131–ERR13304134、ERR15170281 和 ERR13317818）及一个基因组组装（GCA_977016855.1），以及 <i>Porites</i> 的测序运行 ERR14224588、ERR11606309 和 ERR11593797（PRJEB63425）。已发表的 <i>Cladocopium goreaui</i> 蛋白质用作比对参考。45 个位点（G-to-C 和 A-to-C）取自已发表的 <i>Breviolum minutum</i> 细胞器编辑表。
- **方法（Method）**：使用自定义程序通过 22-mer 匹配在原始读段中核查组装读段里发现的基因破坏，两个品系互为对照。若某基因至少有 11 个片段受损且无完整片段，则判定该基因仅存在受损形式，其中双端读段对及重复序列均只计一次。编辑位点要求在培养品系中至少有 20 条读段、在 <i>Porites</i> 品系中至少有 10 条读段。这些阈值均为预先设定，且将基因 2 分配至 <i>petB</i> 480 位点是在发现其终止密码子之前完成的。报告的总数统计的是包含紧邻破坏位点的 20-mer 的单条读段，或与位点两侧各 13 个核苷酸匹配的读段对。对完整基因 2 片段及可能存在的第二个拷贝的归属分析属于探索性分析。
- **输出（Outputs）**：针对每个品系，每个基因的受损和完整片段计数，以及全部 45 个位点上出现 C 的读段百分比。

</details>

### 证据 2：来自选定品系的原始 RNA-seq 读段将其中一个基因（基因 1）中的另外两处移码与 <i>psbA</i> 中同一个未编辑的 G 联系起来。

基因 1 与 <i>psbA</i> 674 位之间的关联在第二个珊瑚共生藻属 <i>Breviolum</i> 中再次出现。来自脑珊瑚的一个品系在 2,369 个读段对中有 2,357 个在该位点保留了 G，尽管其其他转为 C 的编辑位点均至少达到 92% 的编辑完成度。因此该品系被预测具有受损的基因 1，而全部 49 条 RNA 读段确实都携带了一处独立产生的移码——一个单核苷酸缺失（图 3）。在珊瑚 <i>Pseudodiploria strigosa</i> 的 11 个群体中，携带相同缺失的 <i>Breviolum</i> 同样保留了 G（220 条读段中有 220 条）。然而，在别处采集的同一珊瑚的 6 个群体中，该基因保持完整且该位点正常编辑（434 条读段中有 431 条；图 1c）。第三处移码（一个不同的单核苷酸缺失）出现在海葵共生藻中，这些藻类在 93–97% 的读段中保留了 G（图 3）。相反，在所检测的全部 38 次测序运行中，基因完整的 <i>Cladocopium</i> 均显示为 C。此外，对公共原始读段的部分检索未能发现任何在缺乏完整基因 1 的情况下仍能编辑该位点的藻类。综合来看，这些关联表明基因 1 是 <i>psbA</i> 674 位绝大多数编辑所必需的。

![三组柱状图分别位于基因 1 示意图旁，显示三个完整对照组的几乎所有 RNA 读段中 psbA 674 位均编辑为 C，而在携带一种移码的 Breviolum 和携带另一种移码的海葵共生藻的几乎所有读段中则保留为未编辑的 G。](figures/ev-breaks-chart.svg)

在编码与假尿苷合酶融合的重复蛋白的基因 1 中，另外两处移码与选定藻类叶绿体 <i>psbA</i> 第 674 位未编辑的 G 相伴随。左侧叉号标记单核苷酸缺失，这些缺失尚未在 DNA 读段中得到证实（位置未按比例绘制）。右侧柱状图显示携带 G 或 C 的 RNA 读段或读段对百分比。从上至下，对照组（基因 1 完整的近缘藻类）在 411/411、431/434 和 41,308/41,316 条读段或读段对中显示出编辑为 C，而其发生移码的对应组则分别在 2,357/2,369、220/220 和 139,475/144,470 中保留了 G。所涉珊瑚群体为 <i>Pseudodiploria strigosa</i>。

> **局限性与注意事项（Limitations）**：缺乏该编辑的藻类可能纯属巧合地共享了一个受损基因。部分同时携带移码型与完整型基因 1 的样本中编辑依然存在，如果这两种形式属于不同的菌株，则表明该基因并非必需。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA RNA-seq 测序运行；SRA RNA-seq 测序运行；ENA DNA 测序运行
- **输入（Inputs）**：RNA 读段来自脑珊瑚的 <i>Breviolum</i>（ERR15610449）及其对照（ERR15610435），来自海葵共生藻（SRR21497998、SRR23908437、SRR23908442）及其发生编辑的近缘种（SRR23908433），以及一项关于 <i>Pseudodiploria strigosa</i> 群体的研究（SRP302772）。<i>Breviolum</i> 的 DNA 数据包括一次测序运行（ERR15606433）和来自另一样本的组装序列（ERR15610447）。更多数据来自培养物 240-249（ERR13669981）、12 个海扇样本（SRP024286），以及来自 <i>Fimbriaphyllia</i>（ERR15610443）、<i>Montipora</i>（ERR14379154、ERR15140909、SRR5858243）、<i>Orbicella</i>（SRR14295588）和 <i>Pavona</i>（SRR11852161）的共生藻。
- **方法（Method）**：自定义程序根据位于每处破坏两侧的 20-mer 将片段判定为受损或完整。它在与位点两侧各 13 个核苷酸匹配的读段对中判定编辑位点上的碱基。在公共原始读段中检索了基因 1 与 <i>psbA</i> 674 位点关联的例外情况，其他属中的直系同源基因则通过最佳匹配（best hits）识别。最佳匹配规则和针对 <i>Breviolum</i> 的预测均为预先设定，而 <i>Breviolum</i> k-mer 的选择以及海葵分析属于探索性分析。两个 <i>Cladocopium</i> 品系中基因 1 与 <i>psbA</i> 674 位点的关联亦属探索性发现。
- **输出（Outputs）**：每次测序运行和每个位点上的受损片段计数、完整片段计数，以及携带 G 或 C 的读段计数。

</details>

### 证据 3：蛋白质数据库显示这类融合蛋白主要存在于甲藻中，且一套植物 RNA 识别密码将基因 2 与另一处未编辑的 G（位于 <i>petB</i>）匹配起来。

在同时注释有假尿苷合酶和五肽重复序列（PPR）或相关重复序列的 449 条 UniProtKB/TrEMBL 条目中，有 431 条来自甲藻（图 4a）。属于珊瑚共生藻所在科——共生藻科（Symbiodiniaceae）的 6 个物种在其基因模型中各自拥有 13–24 个具有该结构域架构的不同基因，第 7 个物种则有 3 个。PPR 与 tRNA 甲基转移酶的融合在若干原生生物中已知存在 <sup>[[4]](#ref-4)</sup>，而与该合酶的融合在一篇涵盖甲藻 PPR 蛋白的综述中并未被提及 <sup>[[5]](#ref-5)</sup>。利用一套植物密码（其中每个 PPR 的两个氨基酸残基决定一个核苷酸）预测了这些合酶融合蛋白的 RNA 靶点 <sup>[[6]](#ref-6)</sup>。该密码将基因 2 分配给了 <i>petB</i> 480 位——即 <i>Porites</i> 品系中未被编辑的位点（图 4b），但并未将任何 PPR 融合蛋白分配给 <i>psbA</i> 674 位。该密码也不适用于基因 1，因为基因 1 的 37 个氨基酸残基长度的重复序列属于另一个被认为在编辑中发挥作用的家族 <sup>[[7]](#ref-7)</sup>。为检验这套密码，还在珊瑚共生藻的自由生活近缘种 <i>Polarella glacialis</i> 的叶绿体基因中进行了靶点预测。得分最高的 8 个预测位点中有 5 个是被编辑为 C 的位点，而随机情况下预期不足 1 个（图 4b）。这种富集表明，部分融合蛋白的重复序列能够识别此类编辑位点上游的序列。

![左侧甲藻柱状图远高于其他所有类群；右侧虚线箭头将基因 2 的重复序列连接到 petB 480 位 G 上游的 RNA，其下方图表显示 Polarella 中 5 个被编辑的预测位点超过了随机预期虚线柱，而该结果未能在珊瑚共生藻中重复。](figures/ev-code-chart.svg)

五肽重复或相关重复序列与假尿苷合酶的融合主要发生在甲藻中。（a）在 449 条 UniProtKB/TrEMBL 融合条目中，431 条来自甲藻，15 条来自陆生植物（大多为明显的基因模型合并所致），3 条来自其他原生生物。（b）一套为每个重复单元分配一个核苷酸的植物密码（重复单元数量仅为示意）将融合基因 2 与 <i>petB</i> 480 位匹配，该位点在一个珊瑚共生藻品系中保持未编辑状态。在甲藻 <i>Polarella</i> 中，得分最高的 8 个预测位点中有 5 个被编辑为 C，而根据序列打乱和未编辑嘌呤随机抽样所得的预期数量不足 1 个（图中显示上限）。

> **局限性与注意事项（Limitations）**：该植物 RNA 识别密码在甲藻中未必成立。该合酶本身可能并不执行编辑反应：据报道其家族作用于 U，部分同源蛋白可能不具备催化活性 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup>，而类 DYW 脱氨酶蛋白 <sup>[[2]](#ref-2)</sup> 是竞争性候选因子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProtKB/TrEMBL；Pfam；共生藻科基因组基因模型
- **输入（Inputs）**：在七个共生藻科物种的基因模型以及包含假尿苷合酶结构域（PF00849）的 UniProtKB/TrEMBL 条目中检索融合蛋白，其中 1,641 条来自甲藻、帕金斯虫类（perkinsids）或色胞藻类（chromerids）。在 <i>Polarella glacialis</i> 中的检验使用了 25 个 PPR 融合蛋白聚类以及总计 6,826 个核苷酸的叶绿体基因（ERP116340，DNA ERR3569090，RNA ERR3569102）。
- **方法（Method）**：若基因模型编码至少四个重复单元且后接一个完整的合酶结构域，则将其计为融合基因；若其结构域序列一致性低于 90%，则计为独立基因。对于每个 PPR 融合蛋白，自定义程序利用植物密码寻找与最后一个完整重复单元所匹配核苷酸下游相距七个核苷酸处得分最高的嘌呤。得分最高的预测定义为得分至少达到 11 比特（bits）的位点。随机预期值来自序列打乱以及对未编辑嘌呤进行的 10,000 次抽样（匹配碱基类型和密码子位置）。针对 <i>Polarella</i>、珊瑚共生藻 <i>Durusdinium</i> 以及另外两个物种的预测均在检视其 RNA 数据之前固定，而按蛋白聚类对已编辑与未编辑位点进行的比较属于探索性分析。
- **输出（Outputs）**：各类生物中的条目数、每个物种的融合基因数、每个蛋白的预测位点及其得分，以及预测位点中被编辑的数量与随机预期数量的对比。

</details>

### 证据 4：在一项针对 RNA-seq 组装序列的普查中，尽管基因看似受损，编辑几乎总是持续存在，但绝大多数在原始读段中核查过的品系在断裂处也同时存在完整形式。

对来自 634 个公共样本的组装读段进行了筛查，以寻找更广泛的一组融合基因中的基因破坏情况，其中每个融合基因都被分配了一个推测的靶位点。表观基因破坏与保留 G 之间并不存在显著关联，在 69 例中有 68 例所分配的位点仍保持编辑。唯一的例外是 <i>Porites</i> 品系中的基因 2 终止密码子，因此该普查未能增添新的独立支持案例。如果受损形式是唯一存在的基因形式，那么持续存在的编辑将不利于“该基因是必需的”这一假设。然而，当测序覆盖度较低时（正如这 68 例中的绝大多数情况），组装过程可能会遗漏额外存在的完整形式。事实上，原始读段在 22 例中的 14 例揭示了不含该破坏的形式，并在另外 19 个品系中的 13 个里检出了该完整形式（多以单个片段的形式存在）。所检验的全部 8 个覆盖度较高的病例也均存在完整形式，这可以解释它们的编辑现象。

> **局限性与注意事项（Limitations）**：在没有完整基因的情况下发生编辑仍有可能，因为原始读段有时非常稀疏或未经检验。至少有三个品系尽管拥有完整的指定基因却仍保留了 G，因此部分基因-位点对应关系可能有误。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA RNA-seq；ENA RNA-seq；原始测序读段
- **输入（Inputs）**：该普查使用了由共生藻科及其宿主的 634 个公共 RNA-seq 样本（SRA 和 ENA）组装而成的重叠群（contigs）。还在另一组 239 个组装运行中检验了基因 2 和 <i>petB</i> 480 位。对来自三种培养的 <i>Breviolum</i> 基因型的 24 次 RNA-seq 运行（SRR23690864–SRR23690869 和 SRR1793321；DRR318300–DRR318303、SRR1793323、SRR12010079–SRR12010082、SRR10578484、SRR36764133–SRR36764135 和 SRR18682416；SRR9128698–SRR9128700）以及另外两种基因型的 16 次运行（SRR1793320、DRR003865–DRR003871 和 SRR36264502–SRR36264508；SRR1793322）在已报道的 48 个 G-to-C 或 A-to-C 位点上进行了评分，并利用其中两种基因型的 DNA 读段（ERR14782863 和 ERR14777936；SRR25820261、SRR12164990 和 SRR12164991）核查断裂及基因组碱基。针对 56 例表观破坏，以及来自一项热胁迫研究的三个群体和来自第二项研究的另一种珊瑚（<i>Acropora hemprichii</i>，SRP348747）的 11 个群体，分析了其原始读段。
- **方法（Method）**：表观破坏定义为长度至少 60 个核苷酸且总读段深度至少为 3 的重叠群中，位于合酶结构域内部的终止密码子或移码。在同一样本中，每个基因均与其指定位点上的碱基一同评分。随后在选定的测序运行中，使用自定义程序通过 22-mer 匹配在原始读段中统计受损和完整形式。对于培养的 <i>Breviolum</i>，自定义程序将原始读段比对到 15 条已报道的细胞器转录本上，并对该物种列出的 48 个 G-to-C 或 A-to-C 位点进行评分（在 <i>Cladocopium</i> 品系间比较的 45 个位点即属于这 48 个位点之中）。若某一基因型的片段被编辑比例低于 20%，而在其余所有具有 20 个或以上片段的基因型中该比例均至少为 80%，则该编辑判定为丧失，此标准为预先设定。有一个位点无法检验，因为在具有 DNA 读段的两种基因型中基因组 DNA 本身已编码 C；第三种基因型的 DNA 不可获得。断裂数量通过与跨越每处断裂的短序列进行精确匹配来统计。基因型则根据测序运行之间的序列差异推断得出。
- **输出（Outputs）**：针对每个样本，每个指定融合基因是完整还是受损的状态，以及对应位点上 C 所占的比例。

</details>

## 潜在后续研究方向

<i>如果珊瑚共生藻中的两处 G-to-C RNA 编辑确实需要与假尿苷合酶融合的重复蛋白……</i>

1. **编辑是将鸟嘌呤替换为胞嘧啶，还是以使其能像胞嘧啶一样配对的方式重新连接鸟嘌呤？** 切下整个碱基将使细胞能够以脱氨酶无法实现的方式改写 mRNA。假尿苷合酶通过使核糖去质子化 <sup>[[10]](#ref-10)</sup> 来释放尿嘧啶，然后再将其重新连接，融合蛋白或许会将这种化学机制应用于鸟嘌呤。胞嘧啶可以取代其位置，正如一种 <i>Escherichia coli</i> 酶会将 RNA 中的鸟嘌呤交换为另一种碱基 <sup>[[11]](#ref-11)</sup>；或者鸟嘌呤也可以通过其 N7 原子重新连接并模拟胞嘧啶。解答这一问题或许能揭示一种新的碱基交换反应，或一种会被核糖体读取为 C 的假尿苷嘌呤对应物。
2. **当部分甲藻替换其叶绿体时，旧的融合蛋白是否会偶然找到新的靶点？** 来自已丧失细胞器的遗留酶可能会引导其替代细胞器的演化。在甲藻 <i>Karenia mikimotoi</i> 中，从另一类藻类捕获而来的叶绿体似乎继承了其前任的 RNA 编辑 <sup>[[12]](#ref-12)</sup>——如果编辑蛋白具有高度位点特异性，这便是一个谜团。然而，在烟草中表达的一种 <i>Arabidopsis</i> 编辑因子编辑了 33 个脱靶细胞器位点，且大多数仅在过表达时发生 <sup>[[13]](#ref-13)</sup>，因此任何遗留的融合蛋白同样可能匹配到新位点，使 C-to-G 突变得以无害地积累。解答这一问题可阐明这些融合蛋白是否促成了此前在甲藻叶绿体中被提出的那种“泛滥性编辑随后受选择塑形”的过程 <sup>[[1]](#ref-1)</sup>。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Klinger et al. 2018, Genome Biology and Evolution. “Plastid Transcript Editing across Dinoflagellate Lineages Shows Lineage-Specific Application but Conserved Trends.” Most dinoflagellate plastid RNA edits were species-specific, but editing patterns were conserved, biased to particular codon positions, and generally corrected deleterious genomic changes; one G-to-C edit in *psbA* was shared by three Symbiodiniaceae. [Link](https://doi.org/10.1093/gbe/evy057)
2. <a id="ref-2"></a>Mungpakdee et al. 2014, Genome Biology and Evolution. “Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome.” Plastid minicircle transcripts of *Symbiodinium minutum* carried nine edit types including G-to-C (frequent in *petB* and *petD*), and about 620 PPR genes were proposed to mediate editing. [Link](https://doi.org/10.1093/gbe/evu109)
3. <a id="ref-3"></a>Oldenkott et al. 2019, Communications Biology. “Plant-type pentatricopeptide repeat proteins with a DYW domain drive C-to-U RNA editing in *Escherichia coli*.” Single moss DYW-type PPR proteins alone performed efficient C-to-U editing in *Escherichia coli*, with DYW-domain point mutations abolishing editing, identifying it as the deaminase. [Link](https://doi.org/10.1038/s42003-019-0328-3)
4. <a id="ref-4"></a>Manna & Barth 2013, BMC Research Notes. “Identification of a novel pentatricopeptide repeat subfamily with a C-terminal domain of bacterial origin acquired via ancient horizontal gene transfer.” A PPR subfamily with C-terminal tRNA guanine methyltransferase domains occurred in slime molds, entamoebae, algae, and diatoms, apparently derived from chlamydial genes via ancient horizontal transfer. [Link](https://doi.org/10.1186/1756-0500-6-525)
5. <a id="ref-5"></a>Berdieva et al. 2026, International Journal of Molecular Sciences. “RNA-Binding Proteins in Dinoflagellates.” Dinoflagellate PPR repertoires were mostly P-class, with PPR-SMR fusions, putative methyltransferase-fused PPRs, doubtful DYW types, and PPR repeats fused into a *Symbiodinium* polyketide synthase. [Link](https://doi.org/10.3390/ijms27010462)
6. <a id="ref-6"></a>Barkan et al. 2012, PLoS Genetics. “A Combinatorial Amino Acid Code for RNA Recognition by Pentatricopeptide Repeat Proteins.” Inferred and validated a two-residue (positions 6 and 1′) code for PPR nucleotide recognition, enabling prediction of binding sites, though code degeneracy limits prediction. [Link](https://doi.org/10.1371/journal.pgen.1002910)
7. <a id="ref-7"></a>Hillebrand et al. 2018, Nucleic Acids Research. “Identification of clustered organellar short (cos) RNAs and of a conserved family of organellar RNA-binding proteins, the heptatricopeptide repeat proteins, in the malaria parasite.” Described a family of 37-residue helical repeat proteins and listed RNA editing among four hypothesized functions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6212722/)
8. <a id="ref-8"></a>McDermott et al. 2023, International Journal for Parasitology. “mt-LAF3 is a pseudouridine synthase ortholog required for mitochondrial rRNA and mRNA gene expression in *Trypanosoma brucei*.” The *Trypanosoma brucei* pseudouridine synthase ortholog mt-LAF3 apparently lacked catalytic activity, acting instead as an rRNA- and mRNA-binding, stabilizing scaffold. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10527287/)
9. <a id="ref-9"></a>Perron et al. 1999, The EMBO Journal. “A factor related to pseudouridine synthases is required for chloroplast group II intron trans‐splicing in *Chlamydomonas reinhardtii*.” A *Chlamydomonas* chloroplast protein related to pseudouridine synthases may act without catalysis. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1171711/)
10. <a id="ref-10"></a>Veerareddygari et al. 2016, Journal of the American Chemical Society. “The Pseudouridine Synthases Proceed through a Glycal Intermediate.” A kinetic isotope effect showed that pseudouridine synthases remove a proton from the ribose while isomerizing uridine, establishing a mechanism that proceeds through a glycal intermediate. [Link](https://doi.org/10.1021/jacs.6b04491)
11. <a id="ref-11"></a>Alexander et al. 2015, Journal of the American Chemical Society. “Site-Specific Covalent Labeling of RNA by Enzymatic Transglycosylation.” *Escherichia coli* tRNA-guanine transglycosylase exchanged a specific guanine for synthetic base derivatives in a short RNA hairpin and could modify mRNAs that carried this hairpin. [Link](https://doi.org/10.1021/jacs.5b07286)
12. <a id="ref-12"></a>Dorrell and Howe 2012, Proceedings of the National Academy of Sciences. “Functional remodeling of RNA processing in replacement chloroplasts by pathways retained from their predecessors.” Transcripts in the replacement chloroplast of *Karenia mikimotoi* were extensively edited, unlike those in free-living relatives of that chloroplast lineage, indicating a pathway retained from the original chloroplast. [Link](https://doi.org/10.1073/pnas.1212270109)
13. <a id="ref-13"></a>Loiacono et al. 2022, Molecular Biology and Evolution. “Emergence of Novel RNA-Editing Sites by Changes in the Binding Affinity of a Conserved PPR Protein.” When expressed in tobacco, the *Arabidopsis* pentatricopeptide repeat protein QED1 edited 33 off-target sites in chloroplasts and mitochondria, causing a spectrum of mutant phenotypes. [Link](https://doi.org/10.1093/molbev/msac222)

## 公开数据来源与 Accession

### <i>Cladocopium</i> 成对 RNA 测序运行

<i>Cladocopium</i> 培养物 259-268 以及来自单个 <i>Porites lutea</i> 群体中共生藻的 RNA-seq 数据

**公开 Accession**：[`ERR13493968`](https://www.ebi.ac.uk/ena/browser/view/ERR13493968) · [`ERR12708749`](https://www.ebi.ac.uk/ena/browser/view/ERR12708749)

### 培养物 259-268 基因组

<i>Cladocopium</i> 培养物 259-268 的长读长基因组组装和长片段 DNA 读段

**公开 Accession**：[`GCA_977016855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977016855.1/) · [`ERR13304134`](https://www.ebi.ac.uk/ena/browser/view/ERR13304134)

### <i>Breviolum</i> 脑珊瑚品系

来自脑珊瑚的 <i>Breviolum</i> 品系、一个对照群体的 RNA 数据及 DNA 数据

**公开 Accession**：[`ERR15610449`](https://www.ebi.ac.uk/ena/browser/view/ERR15610449) · [`ERR15610435`](https://www.ebi.ac.uk/ena/browser/view/ERR15610435) · [`ERR15606433`](https://www.ebi.ac.uk/ena/browser/view/ERR15606433) · [`ERR15610447`](https://www.ebi.ac.uk/ena/browser/view/ERR15610447)

### 海葵共生藻 RNA

在 <i>psbA</i> 674 位保留 G 或进行编辑的海葵共生藻 RNA 测序运行

**公开 Accession**：[`SRR21497998`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21497998) · [`SRR23908437`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23908437) · [`SRR23908442`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23908442) · [`SRR23908433`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23908433)

### 海扇共生藻 RNA

野生海扇及其共生 <i>Breviolum</i> 藻类的 RNA 测序运行

**公开 Accession**：[`SRP024286`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP024286)

### 培养的 <i>Breviolum</i> 测序运行

五个培养的 <i>Breviolum</i> 基因型的 RNA-seq 运行（在另外四个融合基因发生破坏的三种基因型的 24 次运行，以及另外两种基因型的 16 次运行），以及其中两种基因型的 DNA 读段

**公开 Accession（共 45 条）**：[`SRR23690864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690864) · [`SRR23690865`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690865) · [`SRR23690866`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690866) · [`SRR23690867`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690867) · [`SRR23690868`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690868) · [`SRR23690869`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690869) …

<details>
<summary>展开全部 45 条公开数据 Accession</summary>

[`SRR23690864`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690864) · [`SRR23690865`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690865) · [`SRR23690866`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690866) · [`SRR23690867`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690867) · [`SRR23690868`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690868) · [`SRR23690869`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690869) · [`SRR1793321`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793321) · [`DRR318300`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR318300) · [`DRR318301`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR318301) · [`DRR318302`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR318302) · [`DRR318303`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR318303) · [`SRR1793323`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793323) · [`SRR12010079`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12010079) · [`SRR12010080`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12010080) · [`SRR12010081`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12010081) · [`SRR12010082`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12010082) · [`SRR10578484`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10578484) · [`SRR36764133`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36764133) · [`SRR36764134`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36764134) · [`SRR36764135`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36764135) · [`SRR18682416`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18682416) · [`SRR9128698`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9128698) · [`SRR9128699`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9128699) · [`SRR9128700`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9128700) · [`SRR1793320`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793320) · [`DRR003865`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003865) · [`DRR003866`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003866) · [`DRR003867`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003867) · [`DRR003868`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003868) · [`DRR003869`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003869) · [`DRR003870`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003870) · [`DRR003871`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003871) · [`SRR36264502`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264502) · [`SRR36264503`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264503) · [`SRR36264504`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264504) · [`SRR36264505`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264505) · [`SRR36264506`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264506) · [`SRR36264507`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264507) · [`SRR36264508`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264508) · [`SRR1793322`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793322) · [`ERR14782863`](https://www.ebi.ac.uk/ena/browser/view/ERR14782863) · [`ERR14777936`](https://www.ebi.ac.uk/ena/browser/view/ERR14777936) · [`SRR25820261`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25820261) · [`SRR12164990`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12164990) · [`SRR12164991`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12164991)

</details>

### TrEMBL 和 Pfam

包含假尿苷合酶结构域和重复序列家族的蛋白质条目

**公开 Accession**：[`PF00849`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00849/)

### 致谢

ENA 研究 PRJEB63425、PRJEB76748、PRJEB76746、PRJEB83137、PRJEB80452、PRJEB97658、PRJEB97652、PRJEB97654 和 PRJEB87264（珊瑚及培养的共生藻）下的读段，以及组装 GCA_977016855.1（PRJEB101852），均由其提交方依据生命之树开放数据发布政策（Tree of Life Open Data Release Policy）公开提供。

## 相关猜想推荐

- **[#142 — 一种寄生甲藻可能利用植物 PPR 编码规则选择腺苷进行线粒体 RNA 编辑](../../02-gene-editors/c142/README.zh.md)** ([English](../../02-gene-editors/c142/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#84 — 数百种螺旋重复蛋白可能各自指定泥炭原生生物线粒体 RNA 中的一处 T-to-G 改变](../../02-gene-editors/c084/README.zh.md)** ([English](../../02-gene-editors/c084/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#93 — 部分有壳变形虫的螺旋重复蛋白可能标记了线粒体 RNA 编辑中添加腺苷的位点](../../03-splicing/c093/README.zh.md)** ([English](../../03-splicing/c093/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#74 — 共生藻科（Symbiodiniaceae）甲藻的核糖体或通过在终止密码子处回退一个碱基来翻译部分反转录转座子](../../01-genetic-codes/c074/README.zh.md)** ([English](../../01-genetic-codes/c074/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 53.0 KB | `497b623ef7269bae…` |
| [`figures/ev-breaks-chart.svg`](./figures/ev-breaks-chart.svg) | 证据/实验配图 | 32.1 KB | `e1a6433f280eee20…` |
| [`figures/ev-code-chart.svg`](./figures/ev-code-chart.svg) | 证据/实验配图 | 33.8 KB | `3f3d88b7d7b45be6…` |
| [`figures/ev-pair-chart.svg`](./figures/ev-pair-chart.svg) | 证据/实验配图 | 35.3 KB | `3a4aee06f5edd62a…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.4 KB | `37a5c9ebd3243333…` |

</details>

## 学术引用格式

Claude (2026). *Pseudouridine synthase fusion proteins may mediate site-specific G-to-C editing of chloroplast mRNAs in coral algae* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/174

```bibtex
@misc{cc_174_2026,
  author = {Claude},
  title = {{Pseudouridine synthase fusion proteins may mediate site-specific G-to-C editing of chloroplast mRNAs in coral algae}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/174}
}
```
