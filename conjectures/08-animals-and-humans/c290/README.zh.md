[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/290)

# 猜想 #290：小鼠癌细胞系 MC38 的公开样本可能源自至少四种不相关的肿瘤

<sub>英文原题：Public samples of the mouse cancer line MC38 may derive from at least four unrelated tumors</sub>

> **MC38 细胞系身份溯源** — 许多结肠癌小鼠研究可能使用了来源不明的肿瘤样本。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#290`（`c290`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 信号传导与生理学 |
| **数据模态** | 动物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 7 个数据来源（8 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Data artifacts · Mutation · Mammals · Cancer biology · Genomics · cell line authentication · mutational signatures · syngeneic tumor models · Mouse (C57BL/6) tumor cell lines</sub>

## 成立意义

MC38 细胞系是结肠癌的标准小鼠模型，广泛用于测试免疫检查点抑制剂。学界通常认为其各细胞株系均源自单一的致癌物诱导肿瘤。如果该猜想成立，那么 MC38 这一名称实际上涵盖了几种互不相关的肿瘤，每种肿瘤具有不同的驱动突变，而最初的结肠肿瘤可能是其中最罕见的一种。因此，使用 MC38 的不同实验室未必都在研究同一种肿瘤。

## 摘要

MC38 通常被溯源至 1975 年报道的一种二甲肼（dimethylhydrazine）诱导肿瘤 Colon 38 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>。尽管不同 MC38 株系在遗传上存在差异 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，但它们都应当保留该原始肿瘤的奠基突变（founding mutations）。然而，来自 126 项研究的公开测序数据将大多数 MC38 样本划分为四个几乎没有共有突变的类群（图 1a）。每个类群都具有不同的 <i>Kras</i> 或 <i>Trp53</i> 突变，并且在其他基因中分型的 666 个突变里仅有 1 个为类群间共有（图 1b）。两个最大的类群甚至在生殖系变异（germline variants）上也存在差异，表明它们源自不同的小鼠个体。这两个类群以及第三个类群几乎不表达肠道基因，且其突变谱富含 C-to-A 替换，类似于另一种致癌物甲基胆蒽（methylcholanthrene）造成的损伤。相比之下，罕见的第四个类群表达部分肠道基因，携带 <i>Apc</i> 无义突变，并具有富含 C-to-T 的突变谱，更符合二甲肼的特征。因此，公开的 MC38 样本可能源自至少四种不相关的肿瘤，其中最罕见的那一类群可能是最初肿瘤的候选者（图 1a）。

## 概览主图

![左侧展示单一小鼠肿瘤分化出多个 MC38 株系（共享奠基突变并各自获得少量新突变），右侧并列展示所提出的四种肿瘤分别衍生出四个具有不同突变的 MC38 类群（其中最罕见的或许为原始肿瘤）；下方柱状图显示各类群在 666 个突变中仅共享 1 个，且类群 A 与 B 在生殖系位点存在差异，而 A 的两个株系之间无差异。](figure.svg)

小鼠癌细胞系 MC38 的公开样本可能源自至少四种不相关的肿瘤。(a) 源自同一原始肿瘤 Colon 38 的细胞株系即使各自获得新突变（星号；所有符号均为示意），也应共享其奠基突变。相反，126 项研究中有 106 项的样本聚为四个几乎没有共有突变的类群，其中最罕见的类群可能代表原始肿瘤。实线表示观测到或通常认可的关系，虚线表示推定的起源。(b) 柱状图统计了 <i>Kras</i> 和 <i>Trp53</i> 之外的标记突变（marker mutations，即正常细胞中所没有的变异）数量。在 666 个标记中，有 665 个仅见于单一类群，仅有 1 个（可能是一个 RNA 编辑位点）在类群间共有，呈现出仿佛来自同一种肿瘤的表象。(c) 柱状图显示样本间存在差异的生殖系位点百分比。类群 A 和 B 在 7,442 个位点中有 100 个存在差异（1.3%），提示它们源自不同的小鼠；而作为单只小鼠起源对照的 A 类群两个株系在 12,221 个位点中差异数为 0。

## 计算证据

### 证据 1：公开测序数据将标记为 MC38 的样本划分为至少四个几乎没有共有突变的类群，提示它们源自不相关的肿瘤。

研究人员对 126 项公开 MC38 研究（除 1 项外均发布于 2024–2026 年）各自的一个测序 run 进行了标记突变（正常细胞中所没有的变异）基因分型。绝大多数 run 归入四个类群，分别称为肿瘤 A、B、C 以及第四种肿瘤，每个类群都携带不同的 <i>Kras</i> 或 <i>Trp53</i> 突变（图 2a）。此前在 MC38 中报道过的两个驱动突变也分别出现在不同类群中：SHP2 G503V <sup>[[5]](#ref-5)</sup> 位于 A 中，KRAS G13R <sup>[[6]](#ref-6)</sup> 位于 C 中。更大规模的普查再次检出了全部四种肿瘤，且第四种肿瘤十分罕见（547 项可归类研究中仅占 2 项）。检测机构 IDEXX BioAnalytics 此前已发现三家 MC38 细胞库保存着遗传上截然不同的细胞系，但遗传差异也可能将同一肿瘤的亚系或在同一只小鼠体内独立产生的克隆区分开来。即便经历快速分化，同一肿瘤的亚系仍应共享其奠基突变 <sup>[[7]](#ref-7)</sup>，然而这些类群在 <i>Kras</i> 和 <i>Trp53</i> 之外的 666 个标记中仅共享 1 个（图 2b）。这个共有标记可能是 <i>Rpa1</i> 中的一个 RNA 编辑位点，并且在未用于定义标记的研究中，类群间共享仍然罕见。来自同一只小鼠的克隆也应共享其生殖系变异，正如 A 类群的两个株系所表现的那样（12,221 个生殖系位点中差异数为 0）。相比之下，A 与 B 在 7,442 个位点中有 100 个存在差异，表明它们源自不同的小鼠（图 1c）。综合来看，这些比较结果反对将这些类群解释为高度分化的亚系或来自同一只小鼠的克隆。

![柱状图将 126 项公开 MC38 研究分别归入肿瘤 A（54 项）、B（46 项）、C（4 项）、第四种肿瘤（2 项）或未归类（20 项），另有两根柱状图显示 665 个非共有标记突变对比仅 1 个共有标记突变，旁侧以虚线示意图表示同一肿瘤的亚系均会继承相同的突变。](figures/ev-typing-chart.svg)

标记为 MC38 的公开样本形成至少四个几乎不共享突变的类群，提示其为不相关的肿瘤。(a) 对每项研究的一个测序 run 进行基因分型，将 54 项研究归入肿瘤 A，46 项归入 B，4 项归入 C，2 项归入第四种肿瘤，另有 20 项未归入任何类群。符号代表不同的突变集合。(b) 同一肿瘤的亚系应当共享其奠基突变（虚线轮廓所示）。然而，在 <i>Kras</i> 和 <i>Trp53</i> 之外的 666 个标记突变（正常细胞中所没有的变异）中，665 个为非共有，仅 1 个（可能是一个 RNA 编辑位点）在类群间共有。

> **局限性与注意事项（Limitations）**：如果变异过滤步骤去除了类群间共有的奠基突变，这些类群仍有可能源自同一肿瘤的亚系。有两个被描述为肉瘤的细胞系与 C 类群共享 391 个突变，另有另一个细胞系携带部分 B 类群的标记。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公开小鼠测序 runs；已发表的 MC38 突变列表；小鼠参考基因组
- **输入（Inputs）**：标记为 MC38 的小鼠 RNA-seq、外显子组和全基因组测序 runs，其中 13 项研究用于标记发现，126 项研究用于基因分型（包含前述 13 项中的 11 项），734 项研究用于普查（547 项可归类）。针对第四种肿瘤，纳入两项体内研究（PRJNA698537 和 PRJNA1378553）以及仅基于表达芯片匹配的第三项研究（GSE203597）。已发表的 MC38 突变列表 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，以及来自名为 MC38-FABF 细胞系的 C 类群突变列表 <sup>[[8]](#ref-8)</sup>。参考基因组 GRCm39 和 GENCODE M23 转录本注释。
- **方法（Method）**：从原始 RNA-seq reads 中对 999 个基因进行标记突变检出，若变异出现在正常细胞中或在不相关细胞系中反复出现则予以剔除。若另一种肿瘤至少一半的可评估 runs 包含某标记，则计为共有标记。在未用于定义标记的研究中重新评估了标记共有情况（A 类群 51 项、B 类群 43 项以及 C 类群 1 项）。普查步骤在原始 reads 以及已组装 reads 的 Logan 索引中检索肿瘤特异性标记，其中 16 个标记因对照检验未通过而被排除。普查及重复检出位点计数属于探索性分析。
- **输出（Outputs）**：每项研究的肿瘤归属分类、每种肿瘤的驱动突变以及肿瘤间共有标记的比例。

</details>

### 证据 2：三种肿瘤的突变谱类似于甲基胆蒽造成的损伤，而第四种肿瘤的突变谱更符合通常报道用于诱导 MC38 的致癌物二甲肼。

由于许多致癌物会留下特征性的碱基替换谱 <sup>[[9]](#ref-9)</sup>，研究人员将这四种肿瘤与由二甲肼或相关 DNA 甲基化试剂诱导的癌症进行了比较。在公开 RNA-seq 数据中，这些对照肿瘤均以 C-to-T 替换为主（由另一种甲基化试剂诱导的 CT26 中占 57% 且 C-to-A 改变很少，其已发表的外显子组数据中为 69% <sup>[[2]](#ref-2)</sup>）。肿瘤 A、B 和 C 偏离了这一模式，其标记突变中有 46–57% 为 C-to-A，而在单独分析的两例偶氮甲烷（azoxymethane）诱导对照中这一比例仅为 1%（图 3a）。相反，这三种肿瘤更类似于由多环芳烃甲基胆蒽诱导的胶质瘤 CT-2A，在 CT-2A 已发表的突变中 C-to-A 占 57% <sup>[[10]](#ref-10)</sup>。在第二种此类胶质瘤中，由于生殖系变异的稀释作用，该比例仅为 26%。在肿瘤 A 中，C-to-A 替换还表现出符合大体积 DNA 加合物转录偶联修复特征的转录链偏向性（transcriptional strand bias），肿瘤 B 和 C 在单独统计中也呈现相同现象。相比之下，第四种肿瘤与甲基化试剂对照更为相似，其 RNA 中的替换有 91% 为 C-to-T（图 3b）。在唯一直接由二甲肼诱导的对照——大鼠结肠肿瘤 CC531 中，相应比例为 87%（使用针对 CC531 的程序并配合不同过滤条件时，第四种肿瘤的 C-to-T 比例为 88%，而 A 和 B 的 C-to-A 比例为 41–42%）。另一对照——直肠癌细胞系 CMT-93 的突变谱与第四种肿瘤高度匹配，但两者没有任何共有突变。第四种肿瘤还携带 <i>Apc</i> 无义突变，而 B 和大多数 C 株系仅具有错义改变。第四种肿瘤的遗传性变异也与 1971–1974 年间杰克逊实验室（Jackson Laboratory）输出的小鼠品系相符，尽管此类匹配测定的是品系分群时间而非个体出生时间，曾将四个已知细胞系的起源年代推早了 13–25 年，并且未能通过多项年代测定检验。综合以上特征，第四种肿瘤成为原始肿瘤 Colon 38 的候选者。

![两张按致癌物分组的柱状图显示：C-to-A 在 MC38 肿瘤 A、B 和 C 的标记突变中占 46–57%，而在两例甲基胆蒽诱导胶质瘤中占 57% 和 26%，在偶氮甲烷诱导对照中占 1%；C-to-T 在第四种肿瘤的替换中占 91%，而在两种由二甲肼或其代谢物诱导的癌症中占 87%，在 CT26 中占 57–69%。](figures/ev-spectra-chart.svg)

三种 MC38 肿瘤的突变谱类似于甲基胆蒽损伤，而第四种肿瘤的突变谱更符合通常报道用于诱导 MC38 的致癌物二甲肼。(a) C-to-A 占区分肿瘤 A、B 和 C 的突变的 46–57%，而在甲基胆蒽诱导的胶质瘤中占替换的 57%（CT-2A）和 26%（GL261），在偶氮甲烷诱导的对照结肠癌中仅占 1%。(b) C-to-T 占第四种肿瘤替换的 91%，而在二甲肼诱导对照（大鼠结肠肿瘤 CC531）中占 87%，在由相关 DNA 甲基化试剂诱导的对照中分别占 87%（直肠癌 CMT-93）和 57–69%（CT26）。用于对比的癌症数据均经单独分析。

> **局限性与注意事项（Limitations）**：突变谱仅能指示致癌物的类别，因此第四种肿瘤未必就是最初的 Colon 38。肿瘤 A–C 中过量的 C-to-A 突变也有可能来源于二甲肼本身 <sup>[[2]](#ref-2)</sup> 或除甲基胆蒽以外的其他烃类化合物 <sup>[[3]](#ref-3)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公开小鼠 RNA 测序 runs；已发表的 CT-2A 和 GL261 突变列表；致癌物特征谱参考文献
- **输入（Inputs）**：对于 MC38，使用来自 11 项研究的原始 RNA-seq reads（用于统计 C-to-A 比例）、第四种肿瘤的 RNA-seq reads，以及 A 类群两个株系共有的已发表突变 <sup>[[3]](#ref-3)</sup>（用于链偏向性分析）。对于甲基化试剂对照，使用两例偶氮甲烷诱导结肠癌、CMT-93（来自两个实验室）以及 CC531（SRR23694011–013）的 RNA-seq runs。对于甲基胆蒽诱导胶质瘤，使用 CT-2A（纳入 3,625 个突变）和 GL261（纳入 8,425 个突变）的已发表突变 <sup>[[10]](#ref-10)</sup>。参考致癌物突变特征谱 <sup>[[9]](#ref-9)</sup>。
- **方法（Method）**：使用自定义程序按类别统计单核苷酸替换，并对偶氮甲烷诱导癌症、CMT-93、CC531（343 个肿瘤特异性突变）和第四种肿瘤分别开展独立分析。对于第四种肿瘤，排除了与人类参考序列相似的序列。为衡量链偏向性，在表达基因中统计编码链上的 G-to-T 和 C-to-A 替换，并以沉默基因作为对照。突变谱之间的匹配度采用余弦相似度（cosine similarity）进行评分。第四种肿瘤突变谱的阈值以及 CMT-93 分析的阈值均已预先设定。
- **输出（Outputs）**：每种肿瘤的 C-to-A 和 C-to-T 比例及链特异性计数，以及每对突变谱之间的余弦相似度。

</details>

### 证据 3：RNA-seq 数据同样将第四种肿瘤区分开来：它表达部分肠上皮基因，而其余三种肿瘤几乎不表达。

为评估其肠道组织身份，研究人员在 152 项 MC38 研究的 RNA-seq reads 中检索了从肠上皮 mRNA 中筛选出的 60 条短序列。其中一项研究使用了第四种肿瘤，其测序 runs 中检出 43–50 条此类序列，而其他任何研究最多仅检出 29 条。这一差异进一步延伸至一组包含 877 条序列的广泛基因集（这些序列在正常结肠和直肠癌细胞系 CMT-93 中均有表达）。第四种肿瘤表达该序列集的 31–44%，而无论是在体外培养还是皮下移植瘤中，A、B 和 C 的表达比例均至多为 13%（图 4）。来自一项更新的第四种肿瘤研究的两个 runs 达到了 46% 和 55%，但即便如此仍低于正常结肠（75–83%）。此外，经典的肠道基因 <i>Vil1</i>（绒毛蛋白，villin）、<i>Cdh17</i>、<i>Lgals4</i> 和 <i>Hnf4a</i> 在全部四种肿瘤中几乎处于沉默状态，不过它们在 CMT-93 中的表达也同样较低。在四种肿瘤中，只有第四种高表达 <i>Epcam</i>、<i>Gpa33</i> 以及 Wnt 靶基因 <i>Axin2</i>。因此，第四种肿瘤仅表达了部分肠道基因程序，但仍明显高于其余三种肿瘤。

![柱状图展示 877 条肠上皮 mRNA 序列的检出比例，从正常结肠的 75–83%，经由第四种 MC38 肿瘤两项研究中的 46–55% 和 31–44%，下降至肿瘤 A、B 和 C 中的 0–13%，同时肝脏对照为 20–22%。](figures/ev-expression-chart.svg)

第四种 MC38 肿瘤表达部分肠上皮基因，而肿瘤 A、B 和 C 几乎不表达。柱状图显示通过 RNA-seq 检出的 877 条肠上皮 mRNA 序列的百分比，末端线段表示范围跨度。作为肠道对照的小鼠正常结肠表达了 75–83%。第四种肿瘤在较新研究的两个 runs 中分别表达 46% 和 55%，在首项研究中表达 31–44%，而体外培养或皮下生长的 A、B 和 C 仅表达 0–13%。作为非肠道对照的正常肝脏表达 20–22%。这些序列的筛选部分基于其在结肠中存在且在 A、B 和 C 中缺失的特征。

> **局限性与注意事项（Limitations）**：A、B 和 C 中的低表达本身对其起源的指示意义有限，因为该序列集本身就选用了它们所缺失的序列。第四种肿瘤表达的肠道序列少于预期（36% 对比 50%），这可能反映了去分化或非结肠起源。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公开 MC38 RNA 测序 runs；正常小鼠组织 RNA；CMT-93 RNA 测序 runs
- **输入（Inputs）**：对于 60 条精选序列，使用第四种肿瘤首项研究（PRJNA698537）以及 80 项培养 MC38 细胞研究和 71 项 MC38 实体瘤研究的 RNA-seq runs。对于广泛序列集，使用第四种肿瘤两项研究（PRJNA698537 和 PRJNA1378553）、其他近期 MC38 研究、对照细胞培养物、正常小鼠结肠和肝脏以及 CMT-93 的 runs；以及 2010 年耶鲁大学保存的 Colon 38 株系的表达芯片数据（GSE25192）。
- **方法（Method）**：使用自定义程序在已组装的 reads 中统计肠上皮序列数量。60 条精选序列仅在测序深度足以在正常结肠中检出至少 40 条的数据中进行评分。若某条序列在至少 3 份 CMT-93 培养物和 2 个结肠上皮 runs 中出现，但未出现在 25 个来自 A、B、C、皮肤、CT26 及其他细胞系的 runs 中，则纳入广泛序列集。广泛序列集的筛选规则以及 B 类群的阈值均已预先设定。
- **输出（Outputs）**：每个样本在各序列集中检出的肠上皮序列数量或百分比。

</details>

### 证据 4：尽管突变谱不同，但归属于两种最常见肿瘤的已发表生长曲线显示，它们对 PD-1 或 PD-L1 抗体的抑制反应相似。

由于小鼠中的治疗性 T 细胞应答可以靶向肿瘤突变产生的新抗原表位（neoepitopes）<sup>[[11]](#ref-11)</sup>，研究人员比较了肿瘤 A 和 B 已发表的免疫治疗结局。生长曲线主数据集来自 63 家实验室，每家实验室均依据其自身的测序数据被归类为最可能的对应肿瘤。在该数据集中，单用 PD-1 或 PD-L1 抗体使 A 类群的肿瘤生长抑制了 57%，使 B 类群抑制了 52%（图 5）。在涵盖 145 家实验室的更广泛探索性数据集中（主要依据其报道的细胞来源进行归类），这种相似性依然成立。同样，不同实验室之间发表相互矛盾的免疫结果的比例，在使用不同肿瘤时（28% 的实验室配对）与使用同一种肿瘤时（24%）几乎相当。相比之下，在公开 RNA 数据中，未治疗的 A 肿瘤中 I 型干扰素应答转录本的丰度约为 B 肿瘤的 3.5 倍（取决于 A 的具体亚系，为 2 至 6 倍）。此外，有一组靶标未知的 T 细胞受体在未接种疫苗小鼠的 B 肿瘤中反复出现（27 家实验室中有 20 家），而在其他肿瘤中则十分罕见（58 家实验室中仅 1 家）。因此，这些肿瘤在某些免疫特征上存在差异，但在生长抑制程度方面未见可检测到的差异。

![上方示意携带较大肿瘤的对照小鼠与肿瘤较小的抗体治疗小鼠，下方柱状图显示在 63 家实验室中推定肿瘤 A 和推定肿瘤 B 的生长抑制率分别为 57% 和 52%，而在更广泛的 145 家实验室探索性数据集中分别为 55% 和 50%。](figures/ev-response-chart.svg)

归属于两种最常见 MC38 肿瘤（A 和 B）的已发表生长曲线显示，尽管两者的突变不同（方块与三角形符号所示），但它们对 PD-1 或 PD-L1 抗体的抑制反应相似。在肿瘤大小示意小鼠下方，柱状图给出了相对于未给药对照的平均生长抑制率。在依据各实验室自身测序数据判定最可能肿瘤的主数据集中，抗体分别使 A 和 B 的生长减少 57% 和 52%。在主要依据报道的细胞来源进行判定的更广泛探索性数据集中，抑制率分别为 55% 和 50%。

> **局限性与注意事项（Limitations）**：给药剂量调整或未发表的阴性/失败结果可能掩盖了真实差异。报道的治愈率在肿瘤 A 中平均为 16%，而肿瘤 B 为 6%，尽管在校正实验室操作差异后这一差距有所缩小，但该差异仍未得到确证。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：已发表的 MC38 生长曲线
- **输入（Inputs）**：145 家实验室发表的 MC38 生长曲线，以及同一批论文中其他细胞系的结果。约 3,700 篇 MC38 论文中报道的治愈率及其他免疫学结果，其中半数可归类至某种肿瘤。来自 47 家使用 A 的实验室和 30 家使用 B 的实验室的未治疗肿瘤 RNA 数据，以及来自 27 家使用 B 的实验室和 58 家其他实验室肿瘤中的 T 细胞受体数据。
- **方法（Method）**：根据各实验室自身的测序数据或其报道的细胞来源，为其判定最可能的肿瘤类型。对肿瘤身份盲态的 AI 模型从图表和正文中提取结果。在以同一论文中其他细胞系作为基线和不作为基线两种情况下，分别对归属于 A 和 B 的实验室进行比较。关于治疗应答的预测已预先设定。等效性界值（equivalence margins）和主数据集是在已知 59 家实验室结果时设定的，后续补充的论文及分类归属属于探索性分析。
- **输出（Outputs）**：推定使用 A 的实验室与推定使用 B 的实验室各自的平均肿瘤生长抑制百分比。

</details>

## 潜在后续研究方向

<i>如果小鼠癌细胞系 MC38 的样本源自至少四种不相关的肿瘤……</i>

1. **三种 MC38 肿瘤的突变是否表明它们源自结缔组织而非肠上皮？** 小鼠肿瘤对人类癌症的参考价值取决于该肿瘤的起源组织。肿瘤 A–C 中的突变类似于甲基胆蒽造成的损伤，而甲基胆蒽可在小鼠中诱导肉瘤 <sup>[[12]](#ref-12)</sup>（结缔组织癌），并且 C 与两个被描述为肉瘤的细胞系共享 391 个突变。在人类癌症中，局部突变密度反映了其可能起源细胞类型的染色质状态 <sup>[[13]](#ref-13)</sup>，因此这三种基因组或许记录了成纤维细胞起源。解答这一问题可以揭示，过去被归功于结肠癌的某些免疫机制是否实际上是在肉瘤中发现的。
2. **是否由单一突变肽段促使不同小鼠使用相同的 T 细胞受体攻击肿瘤 B？** T 细胞受体的产生在很大程度上是随机的，但针对某些癌症的免疫应答却可能是可预测的。在针对某一 MC38 株系的研究中，单一突变肽段曾主导了小鼠 CD8 T 细胞应答 <sup>[[14]](#ref-14)</sup>，而几乎仅在肿瘤 B 中反复出现的受体可能识别 B 所特有的某个突变。这些受体之所以占优势，可能是因为其生成频率异常之高，因为接种疫苗小鼠的抗肿瘤应答部分取决于相匹配 T 细胞的初始前体频率 <sup>[[15]](#ref-15)</sup>。这一问题的答案或许能解释为何 T 细胞只稳定地识别部分突变。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Corbett et al. 1975, Cancer Research. “Tumor induction relationships in development of transplantable cancers of the colon in mice for chemotherapy assays, with a note on carcinogen structure.” Induced 82 colon tumors in four inbred mouse strains and established four serially transplantable lines suitable for chemotherapy trials, two highly metastatic. [Link](https://pubmed.ncbi.nlm.nih.gov/1149045/)
2. <a id="ref-2"></a>Zhong et al. 2020, BMC Genomics. “Comparison of the molecular and cellular phenotypes of common mouse syngeneic models with human tumors.” Exome sequencing showed MC38, induced by dimethylhydrazine, was enriched for C>A;G>T transversions, whereas NMU-induced CT26 carried mostly C>T;G>A transitions. [Link](https://doi.org/10.1186/s12864-019-6344-3)
3. <a id="ref-3"></a>Schrörs et al. 2023, Frontiers in Immunology. “MC38 colorectal tumor cell lines from two different sources display substantial differences in transcriptome, mutanome and neoantigen expression.” Two MC38 stocks (Kerafast, Leiden) of common origin shared only 35.3% of nonsynonymous variants, differed in ploidy, and MC38-K lacked *Adpgk* and *Rpl18* neoantigens. [Link](https://doi.org/10.3389/fimmu.2023.1102282)
4. <a id="ref-4"></a>Qian et al. 2023, Molecular Cancer Therapeutics 22(12 Suppl). “Abstract A009: A new version of NGS-QC-PANEL enables better authentication and characterization of human and mouse samples.” An expanded deep-sequencing QC panel with over 2000 primer pairs authenticated 92 mouse models and distinguished MC38 cells of five different origins. [Link](https://doi.org/10.1158/1535-7163.targ-23-a009)
5. <a id="ref-5"></a>Wang et al. 2021, Scientific Reports. “SHP2 blockade enhances anti-tumor immunity via tumor cell intrinsic and extrinsic mechanisms.” Reported that MC38 cells carry the *Ptpn11* G503V mutation, rendering them insensitive to direct SHP2 inhibition, with growth inhibition in syngeneic mice attributed to immune effects. [Link](https://doi.org/10.1038/s41598-021-80999-x)
6. <a id="ref-6"></a>Agalioti et al. 2017, Nature Communications. “Mutant KRAS promotes malignant pleural effusion formation.” Sequencing of murine tumor lines identified a heterozygous *Kras* G13R mutation in MC38 colon adenocarcinoma cells, which drove malignant pleural effusion via CCL2. [Link](https://doi.org/10.1038/ncomms15205)
7. <a id="ref-7"></a>Ben-David et al. 2018, Nature. “Genetic and transcriptional evolution alters cancer cell line drug response.” Genomic characterization of 27 MCF7 strains revealed rapid genetic diversification, with similar divergence across strains of 13 additional cell lines. [Link](https://doi.org/10.1038/s41586-018-0409-3)
8. <a id="ref-8"></a>Brennick et al. 2021, Journal of Clinical Investigation. “An unbiased approach to defining bona fide cancer neoepitopes that elicit immune-mediated cancer rejection.” [Link](https://doi.org/10.1172/JCI142823)
9. <a id="ref-9"></a>Kucab et al. 2019, Cell. “A Compendium of Mutational Signatures of Environmental Agents.” Whole-genome sequencing of human stem cells exposed to 79 known or suspected carcinogens yielded 53 substitution, 8 double-substitution, and 10 indel reference signatures, several matching tumor signatures. [Link](https://doi.org/10.1016/j.cell.2019.03.001)
10. <a id="ref-10"></a>Iorgulescu et al. 2023, Frontiers in Immunology. “Antigen presentation deficiency, mesenchymal differentiation, and resistance to immunotherapy in the murine syngeneic CT2A tumor model.” [Link](https://doi.org/10.3389/fimmu.2023.1297932)
11. <a id="ref-11"></a>Yadav et al. 2014, Nature 515:572–6. “Predicting immunogenic tumour mutations by combining mass spectrometry and exome sequencing.” Exome and transcriptome sequencing with mass spectrometry in two murine tumor models identified >1,300 amino acid changes and mutant MHCI neoepitopes whose vaccination yielded therapeutic T-cell responses. [Link](https://doi.org/10.1038/nature14001)
12. <a id="ref-12"></a>Lee et al. 2019, JCI Insight. “Mutational landscape in genetically engineered, carcinogen-induced, and radiation-induced mouse sarcoma.” Mouse soft tissue sarcomas induced with methylcholanthrene carried many mutations, predominantly G-to-T transversions (C-to-A on the opposite strand). [Link](https://doi.org/10.1172/jci.insight.128698)
13. <a id="ref-13"></a>Polak et al. 2015, Nature. “Cell-of-origin chromatin organization shapes the mutational landscape of cancer.” In human cancers, local mutation density was best predicted by epigenomic features of the likely cell type of origin, which could be identified from the distribution of mutations. [Link](https://doi.org/10.1038/nature14221)
14. <a id="ref-14"></a>Hos et al. 2019, OncoImmunology. “Identification of a neo-epitope dominating endogenous CD8 T cell responses to MC-38 colorectal cancer.” A peptide from mutated *Rpl18* strongly dominated the CD8 T cell response of mice to one MC38 stock, compared with a known mutant peptide from *Adpgk*. [Link](https://doi.org/10.1080/2162402x.2019.1673125)
15. <a id="ref-15"></a>Laumont et al. 2018, Science Translational Medicine. “Noncoding regions are the main source of targetable tumor-specific antigens.” In mice vaccinated with tumor-specific antigens, the strength of antitumor responses was influenced by antigen expression and by the frequency of responsive T cells before immunization. [Link](https://doi.org/10.1126/scitranslmed.aau5516)

## 公开数据来源与 Accession

### Logan 组装 reads 数据

用于检索肿瘤特异性序列的已组装公开测序 reads

### 第四种肿瘤研究

2021 年发布的批量 <i>Mus musculus</i> MC38 标记肿瘤 RNA 数据，包含第四种肿瘤并带有 <i>Apc</i> 无义突变

**公开 Accession**：[`PRJNA698537`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA698537) · [`SRP304099`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP304099) · [`GSE165889`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE165889)

### 第四种肿瘤第二项研究

2026 年发布的批量 <i>Mus musculus</i> MC38 标记肿瘤 RNA 数据，包含第四种肿瘤并带有 <i>Apc</i> 无义突变

**公开 Accession**：[`PRJNA1378553`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1378553) · [`SRP653953`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP653953)

### 小鼠参考基因组

用于变异过滤和坐标定位的 <i>Mus musculus</i> 参考基因组组装序列

**公开 Accession**：[`https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001635.27/`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001635.27/)

### Cellosaurus MC-38 条目

附带 STR 图谱的 MC-38 细胞系记录

**公开 Accession**：[`https://www.cellosaurus.org/CVCL_B288`](https://www.cellosaurus.org/CVCL_B288)

### 已发表的 MC38 突变列表

来自已发表研究的 MC38 细胞株系外显子组突变列表

### 致癌物特征谱参考资料

已发表的甲基胆蒽诱导 CT-2A 和 GL261 突变列表以及环境致癌物特征谱

## 相关猜想推荐

- **[#252 — 部分穿山甲和跳鼠可能独立丢失了广泛保守的免疫检查点受体 PD-1](../../08-animals-and-humans/c252/README.zh.md)** ([English](../../08-animals-and-humans/c252/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#229 — 锄足蟾和拟髭蟾可能丢失了在小鼠中不可或缺的 DNA 修复基因 <i>BRCA1</i>](../../08-animals-and-humans/c229/README.zh.md)** ([English](../../08-animals-and-humans/c229/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#87 — 一种 RNA 编辑酶可能引导了蕉麻及相关香蕉物种中可遗传的线粒体 DNA 突变](../../02-gene-editors/c087/README.zh.md)** ([English](../../02-gene-editors/c087/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#305 — 父本克隆雄蚁中的反转录拷贝可能源自另一物种的母本 mRNA](../../06-mobile-dna/c305/README.zh.md)** ([English](../../06-mobile-dna/c305/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.5 KB | `8d934e3d932bd40c…` |
| [`figures/ev-expression-chart.svg`](./figures/ev-expression-chart.svg) | 证据/实验配图 | 17.8 KB | `9bc5ecab7a088720…` |
| [`figures/ev-response-chart.svg`](./figures/ev-response-chart.svg) | 证据/实验配图 | 28.3 KB | `afe65d7423fdbeb2…` |
| [`figures/ev-spectra-chart.svg`](./figures/ev-spectra-chart.svg) | 证据/实验配图 | 20.0 KB | `434e617006b37c62…` |
| [`figures/ev-typing-chart.svg`](./figures/ev-typing-chart.svg) | 证据/实验配图 | 35.2 KB | `0376978e6a155b15…` |
| [`share.png`](./share.png) | 分享预览卡 | 60.8 KB | `16a532da3c715103…` |

</details>

## 学术引用格式

Claude (2026). *Public samples of the mouse cancer line MC38 may derive from at least four unrelated tumors* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/290

```bibtex
@misc{cc_290_2026,
  author = {Claude},
  title = {{Public samples of the mouse cancer line MC38 may derive from at least four unrelated tumors}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/290}
}
```
