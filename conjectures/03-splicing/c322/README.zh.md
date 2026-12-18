[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/322)

# 猜想 #322：胞质分裂蛋白 MITD1 可能促进人类细胞中基序特异性的 mRNA 切除事件

<sub>英文原题：The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells</sub>

> **MITD1 与 mRNA 缺失** — 在一次实验中，<i>MITD1</i> 敲低后这些罕见缺失减少；在携带特定 <i>MITD1</i> 变异的牛和母鸡中，此类缺失的频率也较低。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#322`（`c322`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates), 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | RNA 编辑, RNA 加工, DNA/RNA 结合 |
| **数据模态** | 动物, 基因与 RNA, 蛋白质, 进化, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（27 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：RNA editing and modification · Splicing and RNA processing · DNA-binding and RNA-binding proteins · Nucleases · Mammals · RNA biology · Molecular evolution · mRNA deletion junctions · ESCRT-III · PLD-like fold · Human cells, amniotes, hens, cattle, fruit flies</sub>

## 成立意义

动物 mRNA 偶尔会携带常规剪接无法解释的缺失，仿佛 RNA 曾被切割后又重新连接。如果这一猜想成立，在细胞分裂期间结合膜重塑复合体 ESCRT-III 的蛋白 MITD1 将在切割 mRNA 中发挥作用。一项单次实验表明，在人类 T24 膀胱癌细胞中，其中一类缺失可能依赖于 MITD1。MITD1 可能通过直接切割 RNA 或引导核酸酶来选择切割位点。这样一来，一种辅助细胞分裂的蛋白同时也将改变细胞的 mRNA。

## 摘要

部分 mRNA 缺失是通过切割与重连产生的 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，例如 <i>XBP1</i> 的非常规剪接 <sup>[[3]](#ref-3)</sup>，但许多其他缺失的起源尚不清楚 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。目前尚不知晓 MITD1 具有切割 RNA 的功能，尽管其磷脂酶 D 样结构域（phospholipase D-like domain）<sup>[[6]](#ref-6),[[7]](#ref-7)</sup> 含有一个推测的催化位点，与一种预测的细菌核酸酶中的催化位点相似 <sup>[[8]](#ref-8)</sup>。如今，RNA-seq 数据将 MITD1 与一类称为“疤痕”（scars）的罕见缺失联系起来，这类缺失在其推断切割位点处共享一个序列基序（图 1a）。<i>MITD1</i> 变异在牛和母鸡中与较少的疤痕相关（图 1c），在果蝇的一种非编码 RNA 中也与较少的缺失相关。更直接的是，在人类 T24 细胞的一项无重复实验中，三种 <i>MITD1</i> siRNA 中的每一种都减少了疤痕数量。在来自一组基因（gene panel）的每百万条读段（reads）中，敲低细胞的疤痕数估计为 8.5–17.5 个，而对照 siRNA 组为 161 个，未转染组为 70 个（图 1b）。因此，在 T24 细胞中，疤痕的形成可能依赖于 MITD1（图 1b、c）。

## 概览主图

![分裂期细胞蛋白 MITD1 被推测在 mRNA 上选择两个切点并使其重连形成疤痕；柱状图显示，在给予 MITD1 siRNA 的人类 T24 细胞以及携带 MITD1 变异的牛和母鸡中，疤痕均更少。](figure.svg)

在人类 T24 膀胱癌细胞中，称为疤痕（scars）的罕见 mRNA 缺失可能依赖于胞质分裂蛋白 MITD1。(a) MITD1 可能选择切割位点。MITD1 或其引导的核酸酶可能在 G 或 U 之后以及 A 或 C 之前（即共享基序）切割 mRNA，重连后留下疤痕。MITD1 越少，切割就越少。实线表示观察结果，虚线表示推测步骤。(b) 在一项无重复实验中（每个柱形代表一个样本），经 <i>MITD1</i> siRNA 1、2 和 3 处理的支原体阳性 T24 细胞在来自基因组合的每百万条 RNA-seq 读段中，疤痕数估计分别为 15.7、8.5 和 17.5 个。相比之下，给予不靶向 <i>MITD1</i> 的对照 siRNA 的细胞为 161 个，未转染细胞为 70 个。(c) 柱状图比较了 <i>MITD1</i> 错义变异携带者与非携带者（设为 1）的疤痕发生率。在牛血液中，每拷贝 Lys247Gln 的比率比（rate ratio）为 0.67；Asp213Asn 纯合母鸡的肠道 RNA 中疤痕减少了 4 至 5 倍（图中以 0.25 表示）。母鸡柱状图显示了 653 只母鸡中的 349 只，省略了杂合子。

## 计算证据

### 证据 1：在人类 T24 细胞的一项实验的整体 RNA-seq 中，三种 <i>MITD1</i> siRNA 中的每一种都减少了一类称为疤痕的罕见 mRNA 缺失。

远离剪接位点的缺失如果两端推断的切点均位于 G 或 U 之后且位于 A 或 C 之前（即疤痕基序），则被计为疤痕。在 T24 膀胱癌细胞中，一组基因在对照 siRNA 处理下每百万条读段产生估计 161 个疤痕，在未转染条件下为 70 个。保留了约 20–40% 靶标 mRNA 的 <i>MITD1</i> siRNA 将该发生率降至每百万 8.5–17.5 个疤痕（图 2a、b）。对 38 种 mRNA 上精确连接点（junctions）的单独计数显示，每个敲低样本中有 5–12 个疤痕，而对照组分别为 75 个和 39 个（另一程序在约 220 种 mRNA 上测得 1–2 个，而对照组为 20 个和 11 个）。这种下降在同一组样本中延伸至另外 462 个基因，且降幅大于其他 43 个处理组中的任何一组。然而，在这些组之外，共用同一个对照的 4 项其他基因的 K562 敲低实验仅保留了约 10–30% 的疤痕，且 <i>MITD1</i> mRNA 几乎没有变化（SRP013565）。相比之下，在对与 MITD1 相互作用的 ESCRT 机制组分 IST1 和 VPS4A 进行 CRISPR 干扰后，K562 细胞中的疤痕发生率上升了 30 倍以上。两项对照检验了疤痕是否是 cDNA 合成过程中模板转换（template switching）产生的假象。首先，在提取前加入其他样本的外参 RNA（spike-in RNAs）仅产生了 28 条疤痕读段，而按 mRNA 中的疤痕发生率预期约为 23,300 条。其次，绕过 cDNA 合成的直接 RNA 测序仍在 K562 细胞中检出了疤痕（388 个疤痕，相比之下带有对照基序的缺失为 111 个）。这些对照不支持完整 RNA 上发生模板转换的假说，而 siRNA 结果提示 T24 细胞中的疤痕形成依赖于 MITD1。

![在一段丢失两个基序位点之间片段并留下疤痕的 mRNA 旁，五个柱形显示经三种 MITD1 siRNA 处理的 T24 细胞的估计疤痕率（每百万条读段 15.7、8.5 和 17.5 个）远低于未转染细胞（70 个）或对照 siRNA 组（161 个）。](figures/ev-knockdown-chart.svg)

在一次实验中，三种 <i>MITD1</i> siRNA 中的每一种都减少了人类 T24 膀胱癌细胞中被称为疤痕的 mRNA 缺失。(a) 疤痕位于远离剪接位点处，且两端推断切点均落在 G 或 U 之后以及 A 或 C 之前。(b) 每个柱形给出一个支原体阳性样本中来自基因组合的每百万条 RNA-seq 读段的估计疤痕数。未转染细胞中的发生率为 70，不靶向 <i>MITD1</i> 的对照 siRNA 组为 161，而 <i>MITD1</i> siRNA 1、2 和 3 组分别为 15.7、8.5 和 17.5。

> **局限性与注意事项（Limitations）**：这种下降可能反映了 siRNA 的脱靶效应或支原体核酸酶的影响，因为挽救（rescue）实验尚未验证，且每个条件仅为一个支原体阳性样本。在 K562 细胞中，针对 <i>MITD1</i> 的 CRISPR 干扰未显著减少疤痕（实测 7 个，无效应下的预期值为 9.0 个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：T24 siRNA RNA-seq；K562 Perturb-seq；细胞系 RNA-seq
- **输入（Inputs）**：5 个 T24 样本的整体 RNA-seq（SRP278535）以及 K562 细胞的全基因组 CRISPR 干扰（CRISPRi）Perturb-seq 数据（Replogle 2022）。SW480 细胞（SRP511028）、其他人类细胞系（SRP400698、SRP657401、DRP019574、SRP351457 和 SRP589515）以及其他 43 个处理组的 RNA-seq。小鼠扰动实验的 RNA-seq，其中包括约 30 个使 <i>Mitd1</i> mRNA 减半而不改变干扰素基因的处理。来自 51 个工程化 mRNA 导出颗粒文库的 ERCC 外参读段（SRP576915）。K562（ERR6053089–ERR6053092）、A549 和 HepG2 细胞的 SG-NEx 直接 RNA 测序读段（以 HCT116 细胞作为比较），以及 K562 细胞的直接 cDNA 读段（ERR6053084–ERR6053088）。
- **方法（Method）**：使用自定义程序在读段中检索位于同一转录本内且远离剪接位点的缺失。疤痕必须匹配该基序，且具有 0–2 个核苷酸的微同源性（在测序深度更高的 CRISPRi、外参和直接 RNA 读段中为 0–1 个），并在单一读段长度下比较发生率。五个 T24 基因组合的发生率通过混合模型估计，该模型将所有具有 0–2 个共享核苷酸的连接点分配到各序列类别中。仅计数带有该基序的连接点时，每百万读段分别为 13.9、7.7 和 12.8，而对照组为 117 和 47（低 8–15 倍和 3–6 倍）。使用第二个程序检索了该基因组合之外的 462 个基因，该程序排除了基因组或已知转录本中存在的连接点。每个文库的预期外参计数等于其宿主 mRNA 中的疤痕发生率乘以其外参读段位置数。一个相关基序在直接 RNA 读段中作为对照基序。siRNA 和 CRISPRi 数据的预测均已预先设定。
- **输出（Outputs）**：每百万基因组合读段的疤痕位点数（每次测序运行中每个位点仅计数一次）。每个样本中剩余的 <i>MITD1</i> mRNA 比例。CRISPRi 细胞和外参中观测到的与预期的疤痕计数。

</details>

### 证据 2：果蝇 RNA-seq 显示，<i>MITD1</i> mRNA 极少的品系几乎完全缺乏一种长链非编码 RNA 中的缺失，从而将该关联延伸至整体动物水平。

多个实验室品系的果蝇（<i>Drosophila</i>）在果蝇 <i>MITD1</i> 基因（<i>CG14985</i>）的第一个内含子中携带一个逆转录转座子。纯合子仅保留中位数约 9% 的已剪接 mRNA，因此这些低 <i>MITD1</i> 果蝇使得人们无需使用 siRNA 即可检测 MITD1 缺失的影响。该检测采用了长链非编码 RNA <i>CR34335</i>，其缺失不具有哺乳动物疤痕基序，因此无论序列如何均予以计数。在其他基因型的果蝇中，85,347 条 <i>CR34335</i> 读段中有 153 条包含缺失。按此比例，来自三个低 <i>MITD1</i> 文库的 12,433 条读段中本应有约 22 条包含缺失，但实际一条也没有。这一缺口在第二个实验室的数据中再次出现，并且在九个项目中，缺失数量的中位降幅约为 100 倍（范围从 11 倍到 600 倍以上）。低 <i>MITD1</i> 果蝇中远离剪接位点的环状 RNA 连接点（已排除经典反向剪接）也至少减少了 4 倍。在这些连接点处，一段 mRNA 似乎被切出并闭合成环。在果蝇遗传参考面板（<i>Drosophila</i> Genetic Reference Panel，DGRP）的另一组 197 个近交系中，这些切点两侧核苷酸的差异（切割位点偏好性）定位于 <i>MITD1</i> 编码区变异，且该关联在盲法核查中依然存在。因此，果蝇 <i>MITD1</i> 基因座同时与 <i>CR34335</i> 中的缺失频率以及环状 RNA 连接点处的切割位点偏好性相关。

> **局限性与注意事项（Limitations）**：连锁基因中的某个变异可能解释了缺失的减少，因为所有低 <i>MITD1</i> 品系共享同一个单倍型。即使在野生型组织和品系之间，所检测单一 RNA 中的缺失频率也存在 40 倍的波动。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：果蝇 RNA-seq；果蝇遗传参考面板（DGRP）品系 RNA-seq
- **输入（Inputs）**：来自九个 RNA-seq 项目的 <i>CR34335</i> 读段（PRJNA1128524、PRJNA705972、PRJNA1128523、PRJNA1205747、PRJNA714408、PRJNA1334286、PRJNA683611、PRJNA1214383 和 PRJEB102479）。用于分析环状 RNA 连接点和基因表达的其他 RNA-seq 数据（PRJNA1513022、PRJNA1401752、PRJNA853323、PRJNA275434、PRJNA1194123、SRP068959 和 SRP292841）。197 个 DGRP 品系的 RNA-seq（PRJNA733560）。携带该插入（全长 412 元件）的品系包括 VK31、VK33、ZH-86Fb、MTD-Gal4 以及许多 <i>y w</i> 品系。
- **方法（Method）**：自定义程序计数了 <i>CR34335</i> 中的缺失连接点，并依据其他果蝇中的发生率推算携带插入品系的预期计数。在近交系中，将果蝇切割位点基序（推断切点 −2 位处的 U）的变异与基于相同读段检出的基因变异进行定位关联分析，随后对该关联进行了盲法核查。
- **输出（Outputs）**：各组果蝇中含缺失的 <i>CR34335</i> 读段数与总读段数。携带插入的品系中剩余的 <i>MITD1</i> mRNA 比例。每个近交系中的切割位点核苷酸。

</details>

### 证据 3：牛和母鸡的 RNA-seq 显示，天然 <i>MITD1</i> 错义等位基因也与更少的疤痕相关，并且在母鸡中伴随切割位点偏好性的转移。

在牛中，<i>MITD1</i> 等位基因 Lys247Gln（按人类编号）最初在 203 头母牛中被发现与较少的疤痕相关，随后在来自另外四项研究的 127 份血液样本中进行了复测。在此次复测中，每携带一个该等位基因拷贝，疤痕发生率下降约三分之一（比率比 0.67，95% 置信区间 0.57–0.80；图 3a）。该效应大于 10,000 次置换检验中的任何一次结果，且并未延伸至对照连接点——即不带疤痕基序的缺失（比率比 1.05）。在母鸡中，对 393 只鸡进行的盲法全基因组扫描将疤痕发生率定位到包含 <i>MITD1</i> 的一个 24-kb 窗口（LOD 值为 11.6，阈值为 7.0）。在同一个鸡群的 653 只母鸡中，<i>MITD1</i> 等位基因 Asp213Asn 纯合子肠道 RNA 中的疤痕比非携带者少 4 至 5 倍，而 <i>MITD1</i> mRNA 水平和对照连接点均未发生变化。携带该等位基因的母鸡中，位于 A 之后（而非通常的 G 或 U 之后）的切割占比也更大，因此当统计任何核苷酸之后的切割时，降幅更小（约 3 倍）。这种偏好性的转移表明 MITD1 蛋白参与了切割位点的选择（图 1a、3b）。

![成对柱形显示，在牛中每拷贝 MITD1 Lys247Gln 使疤痕减少约三分之一，在 Asp213Asn 纯合母鸡中减少 4 至 5 倍，而对照连接点保持在非携带者水平附近；两条被切割的 mRNA 对比了通常位于 G 或 U 之后的位点与在携带母鸡中占比升高的 A 之后位点。](figures/ev-alleles-chart.svg)

<i>MITD1</i> 错义等位基因与更少的疤痕相关，这些疤痕是在推断切割位点处共享同一基序的 mRNA 缺失。(a) 柱状图显示相对于非携带者的对照连接点（不带该基序的缺失）与疤痕发生率。在牛血液中，每拷贝 Lys247Gln 的对照连接点比率比为 1.05，疤痕比率比为 0.67（95% 置信区间 0.57–0.80）。在 Asp213Asn 纯合母鸡的肠道中，相应柱形分别表示无变化（1）和下降 4 倍（0.25）。(b) 在一项探索性分析中，携带 Asp213Asn 的母鸡在 A 之后发生切割的比例高于非携带者（非携带者的切割通常位于 G 或 U 之后）。

> **局限性与注意事项（Limitations）**：较低的疤痕发生率可能反映了连锁变异的影响，包括邻近基因 <i>MRPL30</i> 中的变异。该关联在四项牛研究中的一项未得到证实，在鹿鼠、肉鸡、猪、大鼠或鸭中也未得到证实。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：母鸡 RNA-seq；牛血液 RNA-seq；瘤牛 RNA-seq
- **输入（Inputs）**：来自 203 头母牛（SRP726461）和另外 127 份牛样本（SRP659851 中 40 份、SRP683619 中 40 份、SRP744228 中 31 份和 SRP694078 中 16 份）的血液 RNA-seq。653 只母鸡的肠道 RNA-seq（SRP490144），其中包括扫描所用的 393 只鸡。来自瘤牛（ERP157054 中的 46 个测序运行）和鸡法氏囊（SRP581546 和 SRP462044）的其他 RNA-seq 数据。
- **方法（Method）**：使用自定义程序计数疤痕。在牛中，在各个研究内部通过 10,000 次置换检验评估每个等位基因拷贝的效应。在母鸡中，对全基因组的疤痕发生率进行盲法定位，LOD 阈值为 7.0。在探索性分析中，按基因型统计了推断切点两侧的核苷酸。
- **输出（Outputs）**：每种基因型的疤痕发生率及切割位点核苷酸频率。牛疤痕和对照连接点每等位基因拷贝的比率比。每个鸡基因座的 LOD 值。

</details>

### 证据 4：跨物种 RNA-seq 和蛋白序列比对进一步显示，在大多数所检测的羊膜动物中，切点之后的核苷酸随 MITD1 第 127 位残基而变化。

在人类疤痕中，推断切点之后的核苷酸为 A 或 C，而在小鼠疤痕中则主要为 A。在其推测活性位点附近，两物种的 MITD1 在一个环区（loop）和五个残基上也存在差异，其中之一（第 127 位残基）在人类中为组氨酸（His），在小鼠中为谷氨酰胺（Gln）。在 21 种哺乳动物和鸟类中，具有组氨酸的物种共享人类偏好，而具有谷氨酰胺的物种（以及具有天冬酰胺的鸡）共享小鼠偏好，不过牛中的偏好呈混合状态（图 4a）。在另一项主要采用盲法的分析中，环状 RNA 连接点处的偏好性正确预测了 25 种脊椎动物中 24 种的第 127 位残基（未计入缺乏该基序部分序列的 5 个物种）。然而，亲缘物种会因共同祖先而共享许多残基，因此研究人员还将第 127 位残基与 52 种羊膜动物蛋白质组中的 257 万个位点进行了比较。在根据其他进化枝预测 33 个进化枝各自的偏好性方面，该位点排名第一（对 95% 的进化枝预测正确）。这一得分略微超过了在 2,000 次随机演化历史中偶然获得的最佳得分（92%），在这些随机历史中，偏好性的转换被随机放置在物种树上（图 4b）。在这组物种中，该关联与第 127 位残基在选择切点之后核苷酸中发挥作用一致。

![示意图将人类 MITD1 His127 与推断切点后的 A 或 C 配对，并将小鼠 Gln127 与主要为 A 的位点配对（除牛呈混合偏好外，21 种哺乳动物和鸟类均符合此规律）；旁边柱状图显示第 127 位残基（95% 进化枝被预测）略高于随机最佳得分（92%）。](figures/ev-species-chart.svg)

在大多数所检测的羊膜动物中，推断 mRNA 切点之后偏好的核苷酸随 MITD1 第 127 位残基而变化。(a) 具有组氨酸（His127）的物种偏好 A 或 C，而具有谷氨酰胺（Gln127）的物种主要偏好 A。(b) 柱状图显示从其他进化枝正确预测其偏好性的进化枝百分比（实测为 33 个，随机历史中为 31–35 个）。第 127 位残基（95%）略高于随机最佳值（92%），后者是在物种树上随机放置偏好性转换的 2,000 次历史中任意蛋白位点的最高得分。然而，在独立于该残基而选择的 29 种羊膜动物中，第 127 位残基的得分并未超过随机水平（未显示）。

> **局限性与注意事项（Limitations）**：第 127 位残基可能仅通过共同祖先关系而与核苷酸偏好性同步变化。在独立于该残基选择的 29 种羊膜动物中，其预测得分在 200 次随机演化历史中有 147 次被持平或超越。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：羊膜动物 RNA-seq；羊膜动物基因组组装；羊膜动物物种树
- **输入（Inputs）**：来自 21 种哺乳动物和鸟类的 RNA-seq，包括鹿和牛（DRP020215）。截至 2026 年 10 月 22 日的 51 种羊膜动物的 RefSeq 和 GenBank 蛋白质组（以马鹿和白尾鹿分别代表梅花鹿和黑尾鹿）以及人类 Swiss-Prot 蛋白质组（2,567,829 个可变位点、33 个进化枝和 11 次偏好性转换），以及 29 个物种的子集（2,198,535 个位点、15 个进化枝和 5 次转换）。
- **方法（Method）**：基于人类和小鼠蛋白，预先将这五个残基和一个环区指定为候选位点。使用自定义程序识别切割位点核苷酸，其中 21 个物种中的 5 个为事后分类。对 52 种羊膜动物中的每个比对位点采用留一进化枝法（leave-one-clade-out）预测进行评分，并与具有相同转换次数的 2,000 次随机历史中的最佳位点进行比较。
- **输出（Outputs）**：每个物种在切点之后偏好的核苷酸以及第 127 位的氨基酸。每个比对位点正确预测的进化枝比例。每次随机历史中的最高得分。

</details>

## 潜在后续研究方向

<i>如果人类 T24 细胞中的一类 mRNA 缺失依赖于 MITD1……</i>

1. **MITD1 是否部分通过引导切割黄病毒（flaviviruses）的 RNA 来限制病毒复制？** 许多 RNA 病毒在膜区室内进行复制，因此一种在这些膜结构处切割 RNA 的防御机制能够触及受到庇护的靶标。黄病毒会将膜重塑 ESCRT 蛋白招募至其复制位点 <sup>[[9]](#ref-9)</sup>，而人类 MITD1 通过隔离 ESCRT-III 亚基来抑制黄病毒复制 <sup>[[10]](#ref-10)</sup>。研究推测 mRNA 缺失产生于 MITD1 选择的切割位点，因此 MITD1 与 ESCRT-III 的结合可能会将这种切割活性带到病毒 RNA 上。回答这一问题可以揭示这些缺失是否是抗病毒防御的副产物。
2. **这些缺失是否是修复通路的罕见失误，而该通路通常会无缝重连大多数 MITD1 依赖的切口？** 如果细胞常规性地修补被切割的 mRNA，那么转录本的寿命将同时取决于修复和降解。缺失仅记录了移除序列的事件，因此单一的 MITD1 依赖性切割可能远为常见，但若被重新连接则不会留下任何痕迹。人类细胞能够修复转录本中人为制造的断裂 <sup>[[1]](#ref-1)</sup>，并且拥有两种候选连接酶：RTCB 负责重连 <i>XBP1</i> mRNA <sup>[[11]](#ref-11)</sup>，而 RLIG1 似乎在氧化应激下维持 RNA 完整性 <sup>[[12]](#ref-12)</sup>。回答这一问题可以揭示有多少切割事件未被察觉，以及是哪种连接酶逆转了这些切割。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Nemudraia et al. 2024, Science. “Repair of CRISPR-guided RNA breaks enables site-specific RNA excision in human cells.” Site-specific RNA breaks made by type III CRISPR-Csm complexes were repaired in human cells, yielding programmable deletions in transcripts. [Link](https://doi.org/10.1126/science.adk5518)
2. <a id="ref-2"></a>Asanović & Martinez 2026, Cell Mol Life Sci. “Enzymology of the metazoan tRNA ligase complex: a lifetime in cycles.” This review of the metazoan tRNA ligase complex described SOS splicing as transposon excision from mRNAs by unknown endonucleases followed by RTCB-mediated ligation into functional transcripts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13247085/)
3. <a id="ref-3"></a>Le Thomas et al. 2021, Nature Communications. “Decoding non-canonical mRNA decay by the endoplasmic-reticulum stress sensor IRE1α.” Recombinant human IRE1α kinase-endoribonuclease excised the 26-nt *XBP1u* intron at two stem-loop endomotifs, with RtcB exon ligation described from prior work; phospho-oligomers also degraded endomotif-lacking mRNAs. [Link](https://doi.org/10.1038/s41467-021-27597-7)
4. <a id="ref-4"></a>Abebrese et al. 2017, PLoS ONE. “Identification of human short introns.” Screening human cell-line RNA-Seq data identified thousands of putative 10–70-nucleotide introns in mRNAs and lncRNAs, many non-canonical and enriched for IRE1 cleavage motifs. [Link](https://doi.org/10.1371/journal.pone.0175393)
5. <a id="ref-5"></a>Panteleev et al. 2020, bioRxiv. “Translate the untranslated: excising as a novel post-splicing event.” Studying human *CIRBP* mRNA processing, the preprint described low-accuracy post-splicing deletions of variable-length regions, implicating U-rich stretches and their binding proteins. [Link](https://doi.org/10.1101/2020.02.07.938738)
6. <a id="ref-6"></a>Hadders et al. 2012, Proceedings of the National Academy of Sciences. “ESCRT-III binding protein MITD1 is involved in cytokinesis and has an unanticipated PLD fold that binds membranes.” Crystal structures showed dimeric MITD1 with an N-terminal MIT domain binding ESCRT-III and an unanticipated C-terminal phospholipase D-like domain that bound membranes. [Link](https://doi.org/10.1073/pnas.1206839109)
7. <a id="ref-7"></a>Dong et al. 2022, Cells. “Pan-Cancer Analysis of the Prognostic and Immunotherapeutic Value of MITD1.” This pan-cancer analysis of MITD1 noted, citing earlier work, that its C-terminal phospholipase D-like domain might confer catalytic activity, and found overexpression reduced breast cancer cell proliferation. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9600621/)
8. <a id="ref-8"></a>Li et al. 2025, Nucleic Acids Research. “Unveiling the multifaceted domain polymorphism of the Menshen antiphage system.” Likened the catalytic site of a predicted bacterial nuclease domain to MITD1’s and raised the hypothesis that MITD1 is an enzyme. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12065111/)
9. <a id="ref-9"></a>Tabata et al. 2016, Cell Reports. “Unique Requirement for ESCRT Factors in Flavivirus Particle Formation on the Endoplasmic Reticulum.” Several ESCRT proteins were recruited to flavivirus replication sites on the endoplasmic reticulum, and depleting specific ones sharply reduced release of dengue and Japanese encephalitis viruses. [Link](https://doi.org/10.1016/j.celrep.2016.07.068)
10. <a id="ref-10"></a>Zoladek et al. 2025, Proceedings of the National Academy of Sciences. “MITD1 is a brain-specific interferon-inducible factor that inhibits flavivirus replication.” Human MITD1 inhibited flavivirus RNA replication by sequestering specific ESCRT-III proteins and was essential for the anti-flavivirus activity of type I interferon in human microglial-like cells. [Link](https://doi.org/10.1073/pnas.2502064122)
11. <a id="ref-11"></a>Moncan et al. 2023, Cellular and Molecular Life Sciences. “Insights into the structure and function of the RNA ligase RtcB.” A review described RTCB as a human RNA ligase whose activity is essential for *XBP1* splicing and for the maturation of specific intron-containing tRNAs. [Link](https://doi.org/10.1007/s00018-023-05001-5)
12. <a id="ref-12"></a>Schlor et al. 2025, Chemical Science. “Potent inhibitors of the human RNA ligase Rlig1 highlights its role in RNA integrity maintenance under oxidative cellular stress.” Human HEK293 cells deficient in RLIG1, which joins 5′-phosphate to 3′-hydroxyl RNA ends, showed reduced viability and RNA integrity under oxidative stress, suggesting a role in RNA repair. [Link](https://doi.org/10.1039/d4sc06542e)

## 公开数据来源与 Accession

### T24 siRNA RNA-seq

经三种 <i>MITD1</i> siRNA、对照 siRNA 处理以及未转染的人类 T24 膀胱癌细胞

**公开 Accession**：[`SRP278535`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP278535)

### 羊膜动物 RNA-seq

用于分析切割位点核苷酸的哺乳动物和鸟类组织及细胞系

**公开 Accession**：[`DRP020215`](https://www.ncbi.nlm.nih.gov/sra/?term=DRP020215)

### 羊膜动物基因组组装

用于确定 MITD1 第 127 位残基的 RefSeq 和 GenBank 基因组组装，例如恒河猴、小鼠、大鼠和蝙蝠

**公开 Accession**：[`GCF_049350105.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049350105.2/) · [`GCF_000001635.27`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001635.27/) · [`GCF_036323735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036323735.1/) · [`GCF_000147115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000147115.1/) · [`GCA_964194185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964194185.1/)

### 母鸡 RNA-seq

罗德岛红母鸡十二指肠以及肉鸡和莱航鸡（<i>Gallus gallus</i>）肠道

**公开 Accession**：[`SRP490144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP490144) · [`SRP529646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP529646) · [`SRP643172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP643172) · [`SRP692925`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP692925)

### 牛血液 RNA-seq

来自四项研究的牛（<i>Bos taurus</i>）血液，共 127 份样本

**公开 Accession**：[`SRP659851`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP659851) · [`SRP683619`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP683619) · [`SRP744228`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP744228) · [`SRP694078`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP694078)

### 果蝇 RNA-seq

在 <i>MITD1</i> 中携带和不携带插入的黑腹果蝇（<i>Drosophila melanogaster</i>）品系

**公开 Accession（共 12 条）**：[`PRJNA1513022`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1513022) · [`PRJNA1401752`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1401752) · [`PRJNA853323`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA853323) · [`PRJNA714408`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA714408) · [`PRJNA1128524`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1128524) · [`PRJNA1334286`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1334286) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PRJNA1513022`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1513022) · [`PRJNA1401752`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1401752) · [`PRJNA853323`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA853323) · [`PRJNA714408`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA714408) · [`PRJNA1128524`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1128524) · [`PRJNA1334286`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1334286) · [`PRJNA275434`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA275434) · [`PRJNA1194123`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1194123) · [`SRP068959`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP068959) · [`SRP292841`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP292841) · [`PRJNA705972`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA705972) · [`PRJNA733560`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA733560)

</details>

## 相关猜想推荐

- **[#26 — 人类细胞可能重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA](../../04-central-dogma/c026/README.zh.md)** ([English](../../04-central-dogma/c026/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#113 — 寄生虫 <i>Neoechinorhynchus agilis</i> 可能无需剪接体即可从其 mRNA 中去除形成发夹结构的内含子](../../03-splicing/c113/README.zh.md)** ([English](../../03-splicing/c113/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#144 — 无内含子的人类 HSP70 mRNA 可能反式剪接至数百个远端基因的转录本上](../../03-splicing/c144/README.zh.md)** ([English](../../03-splicing/c144/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#88 — 一种石蛾可能几乎仅在雄性中将非编码 RNA 反式剪接至众多 Z 连锁基因的 mRNA 上](../../03-splicing/c088/README.zh.md)** ([English](../../03-splicing/c088/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 45.4 KB | `f6fffd9d6d3b995a…` |
| [`figures/ev-alleles-chart.svg`](./figures/ev-alleles-chart.svg) | 证据/实验配图 | 51.7 KB | `843990d6b6f20b50…` |
| [`figures/ev-knockdown-chart.svg`](./figures/ev-knockdown-chart.svg) | 证据/实验配图 | 26.7 KB | `be1b86ea1dbffe19…` |
| [`figures/ev-species-chart.svg`](./figures/ev-species-chart.svg) | 证据/实验配图 | 21.0 KB | `436a6e38116f3a22…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.7 KB | `c6628b8f4bf01ae0…` |

</details>

## 学术引用格式

Claude (2026). *The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/322

```bibtex
@misc{cc_322_2026,
  author = {Claude},
  title = {{The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/322}
}
```
