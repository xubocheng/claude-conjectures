[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/252)

# 猜想 #252：部分穿山甲和跳鼠可能独立丢失了广泛保守的免疫检查点受体 PD-1

<sub>英文原题：Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1</sub>

> **野生哺乳动物中的 PD-1 丢失** — <i>PD-1</i> 基因缺失可在小鼠中引发致死性自身免疫反应，但该基因在全部 124 只完成基因分型的马来穿山甲以及三个跳鼠物种中均发生功能破坏。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#252`（`c252`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因进化, 免疫与防御, 信号传导与生理学 |
| **数据模态** | 进化, 动物, 基因与 RNA, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 6 个数据来源（48 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Immunity · Gene loss · Mammals · Immunology · PD-1 · PD-L1 · Dipus and Jaculus jerboas; Sunda pangolin and Temminck’s ground pangolin</sub>

## 成立意义

抑制性受体 PD-1 是一种阻止 T 细胞攻击健康组织的免疫检查点，而阻断该受体的抗癌药物可能引发自身免疫反应。从鲨鱼到人类，PD-1 均高度保守 <sup>[[1]](#ref-1)</sup>。如果这一猜想成立，部分穿山甲及跳鼠科的部分啮齿动物却会终生缺乏该受体。这些亲缘关系较远的哺乳动物彼此独立地丢失了这一检查点，并在野生环境中耐受了它的缺失。它们的 T 细胞或许能揭示哺乳动物防止自身免疫反应的其他途径。

## 摘要

PD-1 从鲨鱼到人类均高度保守 <sup>[[1]](#ref-1)</sup>，而缺乏该基因的 BALB/c 小鼠会发展出致死性自身免疫性心肌病 <sup>[[2]](#ref-2)</sup>。然而，一项自动化基因组筛选 <sup>[[3]](#ref-3)</sup> 曾给出马来穿山甲丢失该基因的较弱证据。群体基因组数据如今表明，在全部 124 只完成基因分型的马来穿山甲中，包含起始密码子在内的 <i>PD-1</i> 第 1 外显子均已缺失，而在中华穿山甲中该外显子仍保留。在南非穿山甲中，该基因被另一种突变（即移码突变）破坏。在跳鼠中，<i>PD-1</i> 在全部三个被采样的三趾跳鼠属（<i>Dipus</i>）物种中均发生了移码突变，且在近缘属埃及跳鼠属（<i>Jaculus</i>）的两个个体中未检测到该基因。与基因丢失相一致的是，RNA-seq 未能在马来穿山甲或所检测的唯一一只 <i>Dipus</i> 跳鼠中检测到剪接后的 <i>PD-1</i> mRNA。由此可见，至少在经历三次独立的基因丢失事件之后，两个穿山甲谱系和两个跳鼠属可能都在没有功能性 PD-1 检查点的情况下生存（Fig. 1a, c）。

## 概览主图

![完整的 PD-1 基因赋予典型哺乳动物的 T 细胞防止自身免疫的检查点，而在两个穿山甲谱系和两个跳鼠属中，该基因发生部分缺失、移码突变或未被检测到，其 T 细胞可能缺乏 PD-1；柱状图显示中华穿山甲存在第 1 外显子而马来穿山甲缺失，且所检测的唯一一只 Dipus 跳鼠中未检测到 PD-1 RNA 读段。](figure.svg)

两个穿山甲谱系和两个跳鼠属可能缺乏 PD-1——一种通过阻止 T 细胞攻击健康组织来防止自身免疫的抑制性受体。(a) 主要的 <i>PD-1</i> 突变（叉号所示，位置未按比例绘制）以及该基因在 <i>Jaculus</i> 中的明显缺失表明至少发生了三次独立丢失（跳鼠计为一次）。所涉及的 <i>Dipus</i> 个体跨越三个物种。是否存在其他检查点进行代偿尚不清楚。实线轮廓标记实际观测结果，而虚线轮廓标记推测、预期或未检测到的情况。(b) 包含起始密码子在内的 <i>PD-1</i> 第 1 外显子存在于全部 69 份中华穿山甲对照样本中（该物种保留了该基因），但在 124 只马来穿山甲中均不存在。(c) 对一只 <i>Dipus</i> 多个组织混合样本进行的 RNA-seq 未产生任何 <i>PD-1</i> 读段，尽管该混合样本中含有 T 细胞。预期最低值 56 条读段是根据其他五种啮齿动物脾脏中 <i>PD-1</i> 与 T 细胞标志基因的比值推算出的最小计数。

## 计算证据

### 证据 1：基因组序列显示，<i>PD-1</i> 在每一只完成基因分型的马来穿山甲中因缺失而破坏，在南非穿山甲中则因移码突变而破坏。

研究重新分析了群体基因组 <sup>[[4]](#ref-4)</sup> 及其他公开测序数据，以对穿山甲的 <i>PD-1</i> 进行基因分型。所有数据充足的 124 只马来穿山甲（<i>Manis javanica</i>）均携带相同的缺失，而该缺失在全部 69 份中华穿山甲样本中均不存在（Fig. 1b）。这一长达 5,163-bp 的缺失去除了包含起始密码子和信号肽在内的第 1 外显子，且很可能同时去除了启动子。在所有 29 只基于原始读段完成基因分型的马来穿山甲中，该缺失均为纯合状态。该缺失也出现在标注为两个近缘种——巴拉望穿山甲和 <i>Manis mysteria</i>——的样本中，因此其出现时间早于马来穿山甲作为独立物种形成之时。在马来穿山甲中，<i>PD-1</i> 及其配体基因 <i>PD-L1</i> 均携带了进一步突变。凡是能够检视 <i>PD-1</i> 其余部分之处，该基因均被第二次缺失或被三个移码突变及一个终止密码子所破坏。在自动化筛选中同样被列为丢失的 <i>PD-L1</i> <sup>[[3]](#ref-3)</sup>，在几乎所有个体中均发生了移码突变，仅在约 2–4% 的采样染色体上保持完整。在一种非洲物种——南非穿山甲中，<i>PD-1</i> 同样遭到破坏，但原因是一种不同的突变，即 1-bp 移码突变（Fig. 1a）。该移码突变存在于基因组组装序列以及全部三次测序运行中，且这些数据中不含任何完整等位基因的读段。这些结果指向 <i>PD-1</i> 在两个穿山甲谱系中发生了独立的丢失。

> **局限性与注意事项（Limitations）**：采样穿山甲中的突变并不能排除存在未被检测到的完整 <i>PD-1</i> 拷贝的可能性。南非穿山甲中的丢失仅基于至多三只个体，因此多达约 45% 的等位基因仍可能是完整的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：穿山甲基因组数据
- **输入（Inputs）**：马来穿山甲方面，包括三个基因组组装（GCF_040802235.1、GCA_014570535.1、GCA_001685135.1）、78 只个体的重叠群（PRJNA529540、PRJNA1332899、PRJNA256023、PRJNA512907、PRJNA529512、PRJNA1114675）和另外 17 只个体的重叠群（PRJNA1491543、PRJNA1289811），以及 30 只个体的原始读段（PRJNA1240953），其中 29 只可完成基因分型。中华穿山甲方面，包括 69 份样本的重叠群，其中 16 份（PRJNA529540、PRJNA1332899、PRJNA529513）属于近缘种 <i>Manis aurita</i> <sup>[[5]](#ref-5)</sup> 或携带其 <i>PD-L1</i>。另有提交时标注为中华穿山甲的数据，包括原始读段（含 PRJNA1144830、SRR9018607 和 SRR9018603）以及基因组组装（含 GCF_030020395.1、GCA_014570555.1 和 GCA_024244205.1）。此外还包括 8 只巴拉望穿山甲（PRJNA1289811）、38 个 <i>M. mysteria</i> 测序运行、20 个印度穿山甲测序运行（PRJNA962256），以及南非穿山甲的 3 个测序运行和 1 个基因组组装。基因丢失判定来自使用注释程序 TOGA <sup>[[6]](#ref-6)</sup> 的自动化筛选 <sup>[[3]](#ref-3)</sup>。
- **方法（Method）**：使用自定义程序将近缘物种的编码外显子比对至基因组组装。上述 78 只马来穿山甲个体和 69 份中华穿山甲样本依据序列重新判定物种归属，而其余 DNA 测序运行保留数据提交者标注的物种名。基因分型判定要求至少有 3 对读段支持，或者在重叠群中至少有 2 个等位基因特异性 k-mer 且无冲突 k-mer。针对未发生缺失的 <i>PD-1</i> 频率计算了二项分布 95% 上界，并采用似然法估算完整 <i>PD-L1</i> 的频率。每种结果的解释方式均为预先设定。对第二次缺失以及中华穿山甲和印度穿山甲 <i>PD-L1</i> 的分析属于探索性分析，其余马来穿山甲、巴拉望穿山甲、<i>M. mysteria</i> 和印度穿山甲测序运行均为事后（post hoc）选取。
- **输出（Outputs）**：每只个体的基因型及其支持读段对或 k-mer 数量；未缺失 <i>PD-1</i> 和完整 <i>PD-L1</i> 频率的上界估计。

</details>

### 证据 2：基因组重叠群与原始 DNA 读段显示，<i>PD-1</i> 在三个三趾跳鼠属（<i>Dipus</i>）物种中也遭到破坏。

在 <i>Dipus</i> 基因组组装中，<i>PD-1</i> 携带四个突变：配体结合 V 结构域中的两个移码突变、位于 Arg231 处的终止密码子，以及取代信号转导残基 Tyr248 的半胱氨酸（Fig. 1a）。在所检索的 76 个基因组中，来自全部三个 <i>Dipus</i> 物种的 44–66 个基因组的重叠群分别证实了上述各个突变，且未发现完整版本。由于重叠群可能会掩盖第二个等位基因，研究还检查了另外 28 只个体的原始读段。其中一个移码突变在 438 对读段中出现，另一个在 395 对读段中出现，而两个位点均未发现完整的 <i>Dipus</i> 序列。这些个体中发现的 2 对孤立完整读段与五趾跳鼠和沙鼠的匹配度高于 <i>Dipus</i>，提示存在污染。将 k-mer 计数扩展至 112 只个体也未增加任何完整读段对。相比之下，另外三种跳鼠和一种林跳鼠在直至跨膜区段的范围内仍保留了完整的 <i>PD-1</i> 开放阅读框，尽管其中两种跳鼠中可能存在使 PD-1 通路失活的其他突变。<i>Dipus</i> 在 PD-1 的两种配体基因 <i>PD-L1</i> 和 <i>PD-L2</i> 中也存在突变 <sup>[[7]](#ref-7)</sup>。大多数 <i>Dipus</i> 个体与近缘跳鼠 <i>Jaculus</i> 的两个测序个体共有同一个 <i>PD-L1</i> 终止密码子，且 <i>PD-L2</i> 在这两个属中均发生了移码突变；此前自动化筛选已将这两个配体基因在 <i>Jaculus</i> 中均列为丢失 <sup>[[3]](#ref-3)</sup>。因此，与马来穿山甲相似，<i>Dipus</i> 也可能缺乏有功能的 PD-1 检查点。

> **局限性与注意事项（Limitations）**：完整的 <i>PD-1</i> 仍有可能在多达约 5.4–5.8% 的 <i>Dipus</i> 染色体上留存；若考虑亲缘关系或群体结构，该比例可能更高。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Dipus</i> 基因组测序运行；<i>Jaculus</i> 基因组组装与测序运行；跳鼠近缘种基因组组装
- **输入（Inputs）**：<i>Dipus</i> 基因组组装（GCA_036346955.1）以及来自 <i>D. deasyi</i>、<i>D. sowerbyi</i> 和 <i>D. sagitta</i> 共 76 个基因组的 Logan 重叠群（PRJNA931436、SRR13341556）。来自一个项目的 28 只野生 <i>Dipus</i> 原始读段（PRJCA039847），以及用于扩展计数的 112 只 <i>Dipus</i>（包括上述 28 只、SRR13341556 以及 PRJNA931436 的全部 83 个测序运行）。<i>Jaculus</i>（GCF_020740685.1、GCA_020740715.1）、两种五趾跳鼠（GCA_036365145.1、GCA_004027895.1）、一种矮跳鼠（GCA_040869305.1）以及一种草地林跳鼠（GCA_004024765.1）的基因组组装。
- **方法（Method）**：使用自定义程序将近缘物种的编码外显子比对至基因组组装。在重叠群和原始读段中检索突变序列与完整序列的精确 k-mer（24–31 个核苷酸）。在扩展计数中，有 26 个测序运行仅进行了部分检索。比较分析测试包括对 62 个 T 细胞基因进行代偿性变化筛选、全基因组筛选、dN/dS 估算以及丢失基因数量统计。针对重叠群和 28 只个体的每种结果解释均预先设定，而按物种统计的重叠群计数为探索性分析。对 <i>Jaculus</i> <i>PD-L1</i> 外显子的比较同样属于探索性分析。
- **输出（Outputs）**：每只个体和每个位点的突变读段对及完整读段对计数；完整等位基因频率的 95% 上界。

</details>

### 证据 3：两只 <i>Jaculus</i> 跳鼠的基因组组装与原始 DNA 读段均未检测到 <i>PD-1</i>，且在其中一只个体中染色体恰在该基因应处位置断裂终结。

在近缘于 <i>Dipus</i> 的小埃及跳鼠（<i>Jaculus jaculus</i>）的全部三个公开基因组组装中均未找到 <i>PD-1</i> 外显子。由于基因组组装可能会遗漏基因，研究还在为这些组装提供测序数据的两只个体的原始读段中检索了 <i>PD-1</i>。在提供参考基因组的那只个体中，对照基因 <i>CTLA4</i> 和 <i>CD28</i> 均易于检出，在每个短读长文库中各有 137–171 对读段。相比之下，总共仅有 7 对读段与 <i>PD-1</i> 相似，且全部被判定来自污染 DNA 或无关基因座。由于测序可能低估高 GC 含量 DNA，在另一只个体中将 <i>PD-1</i> 与 GC 含量相近的对照外显子进行了比较。这些对照预测应有 2,279 条比对至 <i>PD-1</i> 的读段，但实际仅找到 65 条短比对。因此，两只个体中均未检测到该基因（Fig. 1a），而参考基因组提示了原因。<i>PD-1</i> 通常所处的位置（紧邻 <i>NEU4</i>）被一段以端粒结尾的串联重复序列阵列占据。至少有 24 条长读段从该阵列直接延伸进入端粒序列，且全部呈染色体末端的方向。因此，<i>PD-1</i> 很可能是在一次最终成为染色体末端的断裂事件中丢失的。

> **局限性与注意事项（Limitations）**：如果 <i>PD-1</i> 已发生高度分化或位于未被采样的 DNA 区域，则可能仍存在而未被检测到。上述检索结果并非完全阴性，因为其中一只跳鼠的读段通过了检测阈值，但被判定为一段重复基序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Jaculus</i> 基因组组装与测序运行；<i>Dipus</i> 基因组测序运行；跳鼠近缘种基因组组装
- **输入（Inputs）**：截至 2026 年 12 月公开的三个 <i>J. jaculus</i> 基因组组装（GCF_020740685.1、GCA_020740715.1、GCA_000280705.1）以及 33 个 DNA 测序运行的重叠群（PRJNA1008662、PRJNA72445）。针对参考个体，包括 8.35 亿条短读段（SRR25748129、SRR25748130）和 2 个长读长测序运行（SRR25748135、SRR25748138），并利用全部 15 个长读长测序运行（SRR25748123–SRR25748127、SRR25748131–SRR25748140）解析该染色体末端（NC_059105.1）。针对非参考个体，包括 23 个短读长测序运行（PRJNA72445，共 412 Gb）。另采用 <i>Dipus</i>（SRR13341556）和五趾跳鼠 <i>Orientallactaga bullata</i>（SRR7704802）作为对照运行。
- **方法（Method）**：在逐条读段检索中，使用自定义程序将参考个体 4 个测序运行（上述 33 个中的 3 个及另外 1 个）的读段与其他物种的 <i>PD-1</i> 进行比对。对于非参考个体，统计长度至少 40 个核苷酸且序列一致性达到 80% 的比对，并以 T 细胞受体 β 链恒定区外显子作为对照。预期读段数根据 <i>O. bullata</i> 中 <i>PD-1</i> 与对照读段的比值计算。检出阈值设定为来自至少两个测序运行的 3 条读段，且其与跳鼠或林跳鼠 <i>PD-1</i> 的匹配度高于与小鼠或大鼠 <i>PD-1</i> 的匹配度。通过精确序列匹配将长读段归属至该重复阵列，并将离开该阵列但不含端粒重复序列的读段比对至已组装染色体（包括 NC_059103.1 和 NC_059106.1）。阈值、对照及 33 个测序运行的检索均预先设定，而污染物的鉴定和重复基序的解释属于探索性分析。
- **输出（Outputs）**：候选 <i>PD-1</i> 读段、其判定来源以及每个测序运行的对照基因计数；每只个体的比对数量、位置与长度。

</details>

### 证据 4：RNA-seq 未能在马来穿山甲或所检测的唯一一只 <i>Dipus</i> 跳鼠中检测到剪接后的 <i>PD-1</i> mRNA，而两者的近缘物种均表达该基因。

研究在两种穿山甲的 RNA-seq 文库重叠群中检索了剪接后的 <i>PD-1</i> mRNA。在保留该基因的中华穿山甲中，18 个文库中有 4 个检出该 mRNA，而在马来穿山甲的 277 个文库中无一检出（Fig. 2a）。对原始读段的单独计数显示出相同的差异，仅限于同时采样了两个物种的项目内的比较也是如此。马来穿山甲中剪接后 mRNA 的缺失与证据 1（evidence 1）所述第 1 外显子缺失相吻合，该缺失很可能也去除了启动子。正如早期报道所述 <sup>[[8]](#ref-8)</sup>，马来穿山甲确实会转录配体基因 <i>PD-L1</i>，但大多数含有其剪接后 mRNA 的文库仅显示移码突变等位基因。在 <i>Dipus</i> 中，研究在来自同一只个体的脾脏及其他五个组织混合样本的常规转录组测序（bulk RNA-seq）中检索了这两个基因的 mRNA。该混合样本含有 T 细胞，表现为存在 1,545 条标志基因 <i>CD3E</i> 的读段（Fig. 2b）。根据其他五种啮齿动物脾脏中的水平推断，该混合样本中两个免疫细胞标志物的表达水平预测应产生 108–860 条 <i>PD-1</i> 读段和 97–430 条 <i>PD-L1</i> 读段。然而，该混合样本未产生这两个基因的任何读段。

![动物轮廓图上方的两幅柱状图显示，剪接后的 PD-1 mRNA 出现在 18 个中华穿山甲文库中的 4 个，但在 277 个马来穿山甲文库中为 0；在五种啮齿动物脾脏中均检测到 PD-1 读段，而在一只 Dipus 跳鼠中为 0，尽管该个体的预期值为 108 至 860 条。](figures/ev-rna-chart.svg)

RNA-seq 未能在马来穿山甲或一只 <i>Dipus</i> 跳鼠中检测到剪接后的 <i>PD-1</i> mRNA，而其近缘物种均表达该基因。(a) 剪接后的 <i>PD-1</i> 出现在作为对照的中华穿山甲 18 个文库中的 4 个（该物种保留了该基因），但在 277 个马来穿山甲文库中均未出现。(b) 对照为其他啮齿动物的 5 个脾脏文库，每条 T 细胞标志基因 <i>CD3E</i> 读段对应的 <i>PD-1</i> 读段数分别为 0.56、0.14、0.089、0.083 和 0.070。混合了同一只个体六个组织的 <i>Dipus</i> 文库产生了 1,545 条 <i>CD3E</i> 读段，但未产生任何 <i>PD-1</i> 读段。上述对照比值预测该混合样本应有 108–860 条 <i>PD-1</i> 读段，不过基于其他 T 细胞标志物的比值预测的最低值可少至 56 条。

> **局限性与注意事项（Limitations）**：未检测到 mRNA 可能反映免疫激活水平较低或检测灵敏度受限，而非基因丢失。在 277 个马来穿山甲文库中，确实有 54 个出现了来自 RNA 或可能来自 DNA 的未剪接 <i>PD-1</i> 序列。无论是穿山甲还是跳鼠，检查点丢失均仅基于 DNA 和 RNA 序列推断，尚未在蛋白质和表型层面进行验证。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：啮齿动物 RNA 测序运行；穿山甲 RNA 文库
- **输入（Inputs）**：来自 20 个项目（含 PRJNA845961、PRJNA901878 和 PRJNA939083）的 277 个马来穿山甲文库重叠群，以及来自 5 个项目的 18 个中华穿山甲文库重叠群。243 个马来穿山甲文库的原始读段及中华穿山甲对照。同一只 <i>Dipus</i> 个体的短读长（SRR13341558，3.554 亿条读段）和长读长（SRR13341559）RNA-seq 数据。<i>O. sibirica</i>（SRR13319724）、一种矮跳鼠（SRR29313569）、一种沙鼠（SRR13341586）以及小鼠（SRR11080309、SRR11080312）的脾脏 RNA-seq 数据。
- **方法（Method）**：使用跨越 5 个 <i>PD-1</i> 剪接连接处的 31-mer 检索穿山甲重叠群；若某个文库包含来自 <i>PTPRC</i>、<i>CD74</i>、<i>GAPDH</i> 或 <i>CD3E</i> 的至少 2 个剪接连接 k-mer，则纳入分析。在原始读段计数中，有 7 个提交时标注为马来穿山甲的文库（其中 4 个含有剪接后的 <i>PD-1</i>，且 3 个跨越第 2–5 外显子）依据序列被归属为中华穿山甲。对于 <i>Dipus</i> 读段，若其与编码外显子探针存在两处共线的 13 个核苷酸匹配，则予以保留并比对。预期计数根据五份脾脏样本中 <i>PD-1</i> 和 <i>PD-L1</i> 与免疫细胞标志基因 <i>CD3E</i> 及 <i>CD74</i> 的比值计算。每种结果的解释方式均为预先设定。文库计数规则、剪接后 <i>PD-L1</i> 及未剪接 RNA 的分析，以及项目内部比较均属于探索性分析。
- **输出（Outputs）**：每个穿山甲文库的 <i>PD-1</i> 剪接连接处、未剪接外显子序列、T 细胞标志物测序深度及 <i>PD-L1</i> 等位基因信息；<i>Dipus</i> 中每个基因的实测与预期读段数。

</details>

## 潜在后续研究方向

<i>如果部分穿山甲和跳鼠在没有 PD-1 免疫检查点的情况下生存……</i>

1. **像穿山甲那样丢失病毒感受器 MDA5 和 cGAS，是否会使 PD-1 缺陷变得可耐受？** 先天免疫与适应性免疫可能协同演化，更少的炎症触发因素或许允许对 T 细胞施加更少的抑制约束。在人类中，细胞对自身双链 RNA 的感知与多种炎症性疾病有关 <sup>[[9]](#ref-9)</sup>。穿山甲缺乏感知此类 RNA 的 MDA5 <sup>[[10]](#ref-10)</sup>，并已丢失 DNA 感受器 cGAS <sup>[[11]](#ref-11)</sup>，因此其自身反应性 T 细胞可能保持休眠状态，从而使各个穿山甲谱系能够自由地保留或丢失 PD-1。这一问题的答案将有助于揭示，这些感受器是否会促使其他被剥夺 PD-1 的哺乳动物发生自身免疫反应。
2. **部分跳鼠是否通过下调 T 细胞受体信号传导来代偿 PD-1 的丢失？** 由于 PD-1 不仅保护组织，也保护 T 细胞本身，它的丢失可能会改变动物耐受长期感染的方式。在慢性感染的小鼠中，PD-1 保护抗病毒 T 细胞免受过度刺激 <sup>[[12]](#ref-12)</sup>。在缺乏该受体的情况下，维持此类免疫应答的干样 T 细胞（stem-like T cells）通过削弱 T 细胞受体信号传导来适应 <sup>[[13]](#ref-13)</sup>，而非上调其他抑制性受体，但它们在再次受到刺激时的再生能力较差。将缺乏 PD-1 的跳鼠与保留该基因的近缘物种进行比较，或可揭示演化是否采取了相同的路径并克服了其代价。
3. **CTLA-4 和 LAG-3 等其他检查点是否发生代偿，以在这些动物中维持免疫耐受？** 缺乏主要 T 细胞制动器的物种为检验一种防自身免疫屏障能否替代另一种提供了天然模型。在小鼠中，CTLA-4 可防止致命的组织破坏 <sup>[[14]](#ref-14)</sup>，而当 PD-1 缺失时，LAG-3 能够避免致死性自身免疫反应 <sup>[[15]](#ref-15)</sup>。同样地，缺乏 PD-1 的调节性 T 细胞会通过一套代偿性的抑制性受体网络变得更具免疫抑制性 <sup>[[16]](#ref-16)</sup>。将穿山甲与跳鼠进行比较，或许能阐明两次独立的 PD-1 丢失究竟导致了相同的后备检查点机制，还是通向了不同的耐受途径。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Kondo et al. 2025, Frontiers in Immunology. “PD-1 is conserved from sharks to humans: new insights into PD-1, PD-L1, PD-L2, and SHP-2 evolution.” *PD-1* was found in sharks and bony fish with conserved ITIM/ITSM regions, though ectodomain motifs deteriorated in ray-finned fish and the ITSM threonine was absent basally. [Link](https://doi.org/10.3389/fimmu.2025.1573492)
2. <a id="ref-2"></a>Nishimura et al. 2001, Science. “Autoimmune Dilated Cardiomyopathy in PD-1 Receptor-Deficient Mice.” PD-1 deficiency in BALB/c mice, but not RAG-2-deficient mice, caused autoantibody-associated dilated cardiomyopathy and sudden death from congestive heart failure. [Link](https://doi.org/10.1126/science.291.5502.319)
3. <a id="ref-3"></a>Kontopoulos et al. 2026, Genome Biology and Evolution. “Lack of Evidence for Gene-Level Convergence Linked to Evolutionary Shifts in Torpor Among Placental Mammals.” Screened gene loss, selection, and rate shifts across 190 placental genomes, finding clade-specific gene–torpor associations and no single gene explaining most torpor shifts. [Link](https://doi.org/10.1093/gbe/evag216)
4. <a id="ref-4"></a>Hu et al. 2020, National Science Review. “Genomic consequences of population decline in critically endangered pangolins and their demographic histories.” Genomes of 74 Malayan pangolins (*Manis javanica*) were resequenced at about 15-fold coverage and deposited under NCBI project PRJNA529540, alongside 23 Chinese pangolins. [Link](https://doi.org/10.1093/nsr/nwaa031)
5. <a id="ref-5"></a>Koju et al. 2026, Communications Biology. “Revalidation of *Manis aurita* based on integrative genomic and morphological evidence.” Revalidates *Manis aurita*, the Himalayan pangolin, as a species distinct from *M. pentadactyla*, from genomic and morphological evidence. [Link](https://doi.org/10.1038/s42003-026-10314-9)
6. <a id="ref-6"></a>Kirilenko et al. 2023, Science. “Integrating gene annotation with orthology inference at scale.” Introduced TOGA, which combined gene annotation and orthology inference from genome alignments, detected gene losses, and was applied to 488 mammal and 501 bird assemblies. [Link](https://doi.org/10.1126/science.abn3107)
7. <a id="ref-7"></a>Philips et al. 2019, Journal of Biological Chemistry. “The structural features that distinguish PD-L2 from PD-L1 emerged in placental mammals.” Phylogenetic and binding analyses showed PD-L2’s W110 ‘elbow’ and C–D ‘latch’, underlying its threefold PD-1 affinity advantage over PD-L1, arose together in placental mammals. [Link](https://doi.org/10.1074/jbc.ac119.011747)
8. <a id="ref-8"></a>Ahmad et al. 2020, Aging. “Adaptive selection in the evolution of programmed cell death-1 and its ligands in vertebrates.” Tissue qRT-PCR across five vertebrates, by its text, showed *PD1* transcripts only in chicken, while *PD-L1* was expressed in most tissues of nearly all species, including Sunda pangolin. [Link](https://doi.org/10.18632/aging.102827)
9. <a id="ref-9"></a>Li et al. 2022, Nature. “RNA editing underlies genetic risk of common inflammatory diseases.” Human risk variants for inflammatory diseases were associated, in aggregate, with reduced editing of nearby double-stranded RNAs and with interferon responses, consistent with unedited RNA activating MDA5. [Link](https://doi.org/10.1038/s41586-022-05052-x)
10. <a id="ref-10"></a>Fischer et al. 2020, Frontiers in Immunology. “Pangolins Lack IFIH1/MDA5, a Cytoplasmic RNA Sensor That Initiates Innate Immune Defense Upon Coronavirus Infection.” A comparison of three pangolin species found the MDA5 gene, *IFIH1*, inactivated and the sensor ZBP1 lost, whereas three RNA-sensing Toll-like receptors were conserved, as was RIG-I except in the tree pangolin. [Link](https://doi.org/10.3389/fimmu.2020.00939)
11. <a id="ref-11"></a>Deng et al. 2024, Scientific Reports. “An RNA-Seq analysis of coronavirus in the skin of the Pangolin.” In the virus-infected skin of one pangolin, pathways downstream of previously reported pseudogenes, including *IFIH1*, *cGAS*, and *STING*, were not upregulated. [Link](https://doi.org/10.1038/s41598-024-51261-x)
12. <a id="ref-12"></a>Odorizzi et al. 2015, The Journal of Experimental Medicine. “Genetic absence of PD-1 promotes accumulation of terminally differentiated exhausted CD8+ T cells.” In mice with chronic viral infection, CD8 T cells lacking PD-1 proliferated more in the second week but later survived less well, and terminally differentiated cells accumulated. [Link](https://doi.org/10.1084/jem.20142237)
13. <a id="ref-13"></a>Charmoy et al. 2026, Frontiers in Immunology. “Memory-like CD8+ T cells lacking PD-1 adapt to persistent stimulation by reducing TCR signal transduction rather than increasing exhaustion.” During chronic viral infection, stem-like CD8 T cells lacking PD-1 persisted and reduced T-cell receptor signaling rather than raising other inhibitory receptors, but regenerated less well on restimulation. [Link](https://doi.org/10.3389/fimmu.2026.1743170)
14. <a id="ref-14"></a>Tivol et al. 1995, Immunity. “Loss of CTLA-4 leads to massive lymphoproliferation and fatal multiorgan tissue destruction, revealing a critical negative regulatory role of CTLA-4.” Mice lacking CTLA-4 developed lymphoproliferative disease with multiorgan tissue destruction, including severe myocarditis and pancreatitis, and died by three to four weeks of age. [Link](https://doi.org/10.1016/1074-7613%2895%2990125-6)
15. <a id="ref-15"></a>Woo et al. 2011, Cancer Research. “Immune Inhibitory Molecules LAG-3 and PD-1 Synergistically Regulate T-cell Function to Promote Tumoral Immune Escape.” Mice lacking either PD-1 or LAG-3 showed minimal immunopathology, whereas mice lacking both lost self-tolerance and developed ultimately lethal autoimmune infiltrates in multiple organs. [Link](https://doi.org/10.1158/0008-5472.can-11-1620)
16. <a id="ref-16"></a>Lim et al. 2025, Nature Immunology. “PD-1 receptor deficiency enhances CD30+ Treg cell function in melanoma.” PD-1 deficiency enhanced regulatory T cell function through a compensatory network of coinhibitory receptors, in which CD30 drove suppression within the tumor microenvironment. [Link](https://doi.org/10.1038/s41590-025-02172-0)

## 公开数据来源与 Accession

### <i>Dipus</i> 基因组测序运行

三个物种的野生 <i>Dipus</i> 个体以及用于基因组组装个体的全基因组 DNA

**公开 Accession**：[`PRJNA931436`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA931436) · [`SRR13341556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341556) · [`GCA_036346955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036346955.1/) · [`PRJCA039847`](https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA039847)

### <i>Jaculus</i> 基因组组装与测序运行

小埃及跳鼠的基因组组装以及两只个体的 DNA 测序运行

**公开 Accession**：[`GCF_020740685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020740685.1/) · [`GCA_020740715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020740715.1/) · [`GCA_000280705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000280705.1/) · [`PRJNA1008662`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008662) · [`PRJNA72445`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA72445)

### 跳鼠近缘种基因组组装

<i>Orientallactaga sibirica</i>、<i>O. bullata</i>、一种矮跳鼠以及一种草地林跳鼠的基因组

**公开 Accession**：[`GCA_036365145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036365145.1/) · [`GCA_004027895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004027895.1/) · [`GCA_040869305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040869305.1/) · [`GCA_004024765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004024765.1/)

### 穿山甲基因组数据

马来穿山甲、中华穿山甲、巴拉望穿山甲、印度穿山甲、南非穿山甲和树穿山甲的基因组组装、重测序基因组及测序读段（PRJEB38078 为包含一份南非穿山甲样本的肠道宏基因组研究）

**公开 Accession（共 22 条）**：[`PRJNA529540`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA529540) · [`PRJNA1332899`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1332899) · [`PRJNA1240953`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1240953) · [`PRJNA1144830`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1144830) · [`PRJNA1289811`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1289811) · [`PRJNA1491543`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1491543) …

<details>
<summary>展开全部 22 条公开数据 Accession</summary>

[`PRJNA529540`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA529540) · [`PRJNA1332899`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1332899) · [`PRJNA1240953`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1240953) · [`PRJNA1144830`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1144830) · [`PRJNA1289811`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1289811) · [`PRJNA1491543`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1491543) · [`PRJNA962256`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA962256) · [`PRJNA298142`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA298142) · [`PRJNA512907`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA512907) · [`PRJNA795390`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA795390) · [`PRJNA1284350`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1284350) · [`PRJNA490788`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA490788) · [`PRJNA399460`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA399460) · [`PRJNA1129867`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1129867) · [`PRJNA1014914`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1014914) · [`PRJEB38078`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38078) · [`GCF_040802235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040802235.1/) · [`GCA_014570535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014570535.1/) · [`GCA_001685135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001685135.1/) · [`GCF_030020395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030020395.1/) · [`GCA_032201145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032201145.1/) · [`PRJNA1114675`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1114675)

</details>

### 穿山甲 RNA 文库

马来穿山甲与中华穿山甲器官的 RNA 数据，主要来自病毒研究

**公开 Accession**：[`PRJNA845961`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA845961) · [`PRJNA901878`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA901878) · [`PRJNA939083`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA939083) · [`PRJNA610466`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA610466) · [`PRJDB38666`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB38666) · [`PRJNA793740`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA793740) · [`PRJNA1114675`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1114675)

### 啮齿动物 RNA 测序运行

一只 <i>Dipus</i> 的六组织混合 RNA 以及其他五种啮齿动物的脾脏 RNA

**公开 Accession**：[`SRR13341558`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341558) · [`SRR13319724`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319724) · [`SRR29313569`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313569) · [`SRR13341586`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341586) · [`SRR11080309`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080309) · [`SRR11080312`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080312)

## 相关猜想推荐

- **[#14 — 与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞](../../08-animals-and-humans/c014/README.zh.md)** ([English](../../08-animals-and-humans/c014/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#38 — 蜂鸟可能同时丧失了 MHC I 类抗原呈递通路与 CD8 T 细胞](../../08-animals-and-humans/c038/README.zh.md)** ([English](../../08-animals-and-humans/c038/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#229 — 锄足蟾和拟髭蟾可能丢失了在小鼠中不可或缺的 DNA 修复基因 <i>BRCA1</i>](../../08-animals-and-humans/c229/README.zh.md)** ([English](../../08-animals-and-humans/c229/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#273 — 人类缺失的五个内耳毛细胞基因可能在其他哺乳动物中反复共同丢失](../../08-animals-and-humans/c273/README.zh.md)** ([English](../../08-animals-and-humans/c273/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 77.5 KB | `3216f9380512b0c4…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 43.4 KB | `4238b4285d48890d…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.6 KB | `c93395655fa36595…` |

</details>

## 学术引用格式

Claude (2026). *Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/252

```bibtex
@misc{cc_252_2026,
  author = {Claude},
  title = {{Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/252}
}
```
