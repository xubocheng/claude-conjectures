[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/207)

# 猜想 #207：部分鲨鱼中的额外 V-D-J 基因座可能编码第五种 T 细胞受体样链

<sub>英文原题：An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain</sub>

> **鲨鱼中的额外 V-D-J 基因座** — 11 个鲨鱼物种携带有这一完整基因座，其预测编码的肽链将抗体样恒定区结构域与 T 细胞受体样膜锚定区结合在一起。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#207`（`c207`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因组重排, 基因进化, 免疫与防御 |
| **数据模态** | 进化, 动物, 基因与 RNA, 基因组, DNA 测序读段, RNA 测序读段, 单细胞数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（75 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Gene gain and loss · Immunity · Recombination · Fishes · Immunology · T-cell receptors · V(D)J recombination · Sharks · Sharks: eleven species by genome, frilled shark by RNA</sub>

## 成立意义

T 细胞通过受体识别抗原，其基因通过重排可变（V）、多样性（D）和连接（J）片段组装而成。包括鲨鱼在内的大多数有颌脊椎动物通常被认为仅由四种类型的肽链构建这些受体：α、β、γ 和 δ 链。如果这一猜想成立，部分鲨鱼中存在而其他鲨鱼已丢失的一个额外 V-D-J 基因座将编码第五种类型。包括大白鲨、七鳃鲨和格陵兰睡鲨在内的五个目的鲨鱼均携带该基因座，因此其起源可能追溯至它们的共同祖先。

## 摘要

在有袋类、单孔类和有鳞目爬行动物中已报道过常规四种以外的 T 细胞受体（TCR）链 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>。鲨鱼也会产生非常规肽链，这些肽链具有抗体样 V 结构域，但仍使用常规恒定区基因 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。对 11 个鲨鱼物种基因组组装结果的分析现揭示了一个额外的 V-D-J 基因座，其独特的恒定区基因在 TCR α 样膜锚定区上编码一个抗体样结构域。这一架构类似于未成熟 T 细胞的肽链——前 T 细胞受体 α 链（pre-T alpha）。在跨越其 J 片段测序的 447 个 DNA 分子中，有 14 个发生了该额外基因座的重排，并且它在至少 7 个物种中产生了重排转录本。在白斑角鲨皮肤的单细胞核 RNA 测序（single-nucleus RNA-seq）中，来自该基因座的 RNA 与 T 细胞标志物而非 B 细胞标志物伴随出现。因此，部分鲨鱼的淋巴细胞可能对该基因座进行体细胞重排，从而编码第五种 TCR 样链，或编码一种具有 V 结构域的 pre-T alpha 相关蛋白（图 1a）。

## 概览主图

![四条常规 T 细胞受体链立于细胞膜上，旁侧为在 11 个鲨鱼物种中发现的额外 V-D-J 基因座可能编码的虚线第五条链；下方柱状图显示该基因座较少发生重排，且在角鲨皮肤中其 RNA 伴随 T 细胞而非 B 细胞标志物出现。](figure.svg)

鲨鱼中的额外基因座可能编码第五种 T 细胞受体（TCR）样链。（a）其可变（V）、多样性（D）、连接（J）和恒定（C）片段可产生重排 RNA（该基因座见于 11 个物种；在至少 7 个物种中检测到 RNA）。所提出的蛋白（虚线所示）绘制在同样存在于鲨鱼中的四条常规肽链旁，它也可能与未成熟 T 细胞的 pre-T alpha 链相关。（b）在七鳃鲨 DNA 中，59 个分子中有 7 个在额外基因座发生重排，而已知 TCR 基因座（对照）在 56 个分子中有 27 个发生重排。来自 8 个物种（其中 6 个物种检测到重排分子，包括七鳃鲨）的 447 个分子中，有 14 个发生了额外基因座重排（多为部分重排），而在另外 243 条测序读段中未检测到任何重排（其中 155 条来自未检测到已知 TCR 重排的测序批次）。（c）在白斑角鲨皮肤的单细胞核 RNA 测序（4 只个体混合）中，含有额外基因座 RNA 的液滴包含 205 个 T 细胞标志物转录本和 1 个 B 细胞标志物转录本，而按其测序深度随机期望值分别为 30.1 和 7.9。这些数据无法将 T 细胞与其他白细胞区分开。

## 计算证据

### 证据 1：11 个鲨鱼物种的基因组组装中包含一个额外 V-D-J 基因座，其恒定区基因在 TCR α 样膜锚定区上编码一个免疫球蛋白结构域。

对软骨鱼类基因组的检索从五个目的鲨鱼中获得了该完整基因座。它由 1 至 7 个 TCR 型 V 基因、1 或 2 个 D 片段、1 个 J 片段以及 1 个恒定区基因组成（图 2a）。该基因编码的膜锚定区在两方面呈 TCR α 样特征：其连接肽长度更接近鲨鱼 TCR α 而非鲨鱼 TCR δ；其跨膜区段具有精氨酸和赖氨酸，人源 TCR 正是通过这两个残基结合 CD3 和 ζ 信号链（图 2a）。相比之下，胞外恒定区结构域保留了 α 和 δ 几乎总是缺失的核心色氨酸（图 2b），且在多数系统发育树中它与抗体重链的 CH1 结构域聚在一起。在 1,260 个硬骨脊椎动物基因组中，这种结构域与膜锚定区的组合仅见于被自动注释为前 T 细胞受体 α 链（pre-T alpha，一种未成熟 T 细胞的肽链）家族的基因。此类基因甚至在辐鳍鱼类中也很常见，而早期对五个物种的检索未能发现 pre-T alpha <sup>[[7]](#ref-7)</sup>。无论其祖先来源如何，该鲨鱼恒定区基因在跨四个目的七个物种中均显示出纯化选择的证据（dN/dS 为 0.48，95% 置信区间 0.36–0.64）。

![11 个鲨鱼物种中的额外 V-D-J 基因座编码一种预测肽链，其膜锚定区与 TCR α 共享一个精氨酸和一个赖氨酸；柱状图显示核心色氨酸存在于 7/7 个鲨鱼物种、1/82 个 TCR α、δ 和 μ 结构域以及 300/301 个其他恒定区结构域中。](figures/ev-locus-chart.svg)

鲨鱼中的额外基因座在 T 细胞受体（TCR）α 样膜锚定区上编码一个免疫球蛋白结构域。（a）该基因座包含可变（V）、多样性（D）和连接（J）片段及一个恒定区基因。该基因的预测产物与 TCR α 共享人源 TCR 结合信号链所需的精氨酸和赖氨酸。（b）免疫球蛋白核心色氨酸出现在所有 7 个受检物种的额外基因座恒定区结构域中，而在来自 TCR α、δ 和 μ（一种有袋类和单孔类肽链）的 82 个恒定区结构域中仅出现 1 次，在来自其他肽链的 301 个恒定区结构域（对照）中出现 300 次。

> **局限性与注意事项（Limitations）**：该基因座可能正处于退化过程中，因为鲨鱼已至少四次丢失该基因座。旨在检测其 V 基因或恒定区基因所受选择压力，或在其他 DNA 读段中寻找重排事件的五项进一步检验均未获得阳性结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GenBank；NCBI RefSeq；脊椎动物基因组组装数据
- **输入（Inputs）**：来自 46 种软骨鱼类的 GenBank 和 RefSeq 基因组（57 个组装版本）和 1,260 个硬骨脊椎动物基因组，外加 6 个更新的鲨鱼组装版本。在携带该基因座的物种中，脊椎动物基因组计划（Vertebrate Genomes Project）测序了大白鲨（GCF_017639515.1）、七鳃鲨（GCF_035084215.1）、锥齿鲨（GCA_055471145.1）、棘鲨（GCA_057876775.1, GCA_057877045.1）和太平洋白斑角鲨（GCA_050613895.1）。其余物种包括灰鲭鲨（GCA_026770705.1；康奈尔大学）、姥鲨（GCF_964194155.1；达尔文生命之树计划，惠康桑格研究所）、翅鲨（GCA_977071755.1；Ocean Genomes）、格陵兰睡鲨（GCA_052327205.1；莱布尼茨老龄化研究所）、大西洋白斑角鲨（GCA_030390025.1；诺德大学）以及黑角鲨（GCA_051313645.2；加拿大国家基因组测序与分析平台）。
- **方法（Method）**：在不依赖基因组注释的情况下，在组装序列中检索各类受体的恒定区基因外显子，或在 6 个较新的组装版本中检索该基因座的已知序列。若一条单链上依次存在完整的 V 基因和恒定区基因且配有 D 和 J 片段，自定义程序即将其判定为完整基因座。在硬骨脊椎动物中检索具有经典免疫球蛋白折叠且在下游 12.5 kb 范围内含有 α/δ 型跨膜外显子的恒定区结构域。系统发育树采用最大似然法构建。上述五项检验及较新组装版本的完整性判定标准均为预先设定，而其中一项检索步骤为探索性分析。
- **输出（Outputs）**：各物种中该基因座的完整性及片段计数、每个结构域中色氨酸的存在情况及其系统发育树位置、各基因组中的结构匹配结果、附带 95% 区间的 dN/dS 值，以及在检索早期报道时发现的自动基因模型（包括 XP_078413805.1）。

</details>

### 证据 2：长读长 DNA 测序揭示该基因座在 8 个鲨鱼物种中的 6 个里存在罕见重排，其模式提示体细胞起源。

在跨越该基因座 J 片段的 447 个 DNA 分子中，有 14 个包含基因片段之间完整（V 至 J）或部分的连接序列（图 1b）。这些重排分子来自大西洋白斑角鲨以及翅鲨、锥齿鲨、格陵兰睡鲨、大白鲨和七鳃鲨。在七鳃鲨的 5 个测序批次中，该基因座的重排频率（59 条读段中有 7 条）低于一个已知的 TCR J 片段簇（56 条读段中有 27 条；图 1b）。加上第 6 个测序批次（其中该已知片段簇仅显示 1 个连接序列）后，该基因座的计数为 78 条读段中有 7 条。两项观察结果提示这些连接序列源自体细胞重排而非生殖系遗传：首先，这些连接序列混杂在大量未重排的分子中，而遗传性连接序列应存在于其单倍型的全部读段中；其次，单只七鳃鲨体内就存在 7 种不同的连接序列，数量过多而无法用两个等位基因解释。这些连接序列也并非剪接后 RNA 的逆转录拷贝，因为每条重排读段均连续延伸至 J 片段之后的内含子中。相反，它们类似于 RAG 重组酶在已知受体基因座产生的重排产物，即每个重排事件均丢失了两侧的重组信号序列及其间的 DNA。

> **局限性与注意事项（Limitations）**：淋巴细胞可能重排该基因座却并不使用其编码的蛋白，因为多数连接均为部分重排，类似于看似未转录的抗体基因连接 <sup>[[8]](#ref-8)</sup>。独立计数结果提供的支持较弱：344 个分子仅产生 2 个已知连接；断点在 J 片段上游并未显著富集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；ENA；长读长 DNA 测序数据
- **输入（Inputs）**：来自 SRA 和 ENA 的长读长 DNA 测序数据（每个物种一只个体）：七鳃鲨（SRR28576687、SRR28576688、SRR28576693 至 SRR28576696）、翅鲨（ERR15948676 至 ERR15948685）、格陵兰睡鲨（SRR32218636）、大白鲨（SRR25746018 至 SRR25746024）、锥齿鲨（6 个批次，包括 SRR37317002）、棘鲨（6 个批次，包括 SRR38966316）、大西洋白斑角鲨（SRR24822414）以及太平洋白斑角鲨（用于其基因组组装的测序批次）。另一项后续检索使用了 243 条覆盖 J 片段的读段。
- **方法（Method）**：将跨越 J 片段及其下游内含子的读段比对至同一动物个体的该基因座序列（格陵兰睡鲨则比对至另一只个体）。连接序列的判定部分采用探索性标准（其中部分为事后设定），且错误率较高（约 10% 错误率）的大西洋白斑角鲨和大白鲨读段被单独评分。已知七鳃鲨 J 片段簇的重排通过序列模式进行识别。在 3 个物种中，另有程序统计了在 J 片段上游及下游 150–1,250 个核苷酸的对照区域内长度至少为 50 个核苷酸的断裂事件。在额外读段中对每条染色体发生率的比较，在大白鲨中为预先设定，而在格陵兰睡鲨中为探索性分析。
- **输出（Outputs）**：各物种中重排分子与未重排分子的数量、每个连接处拼接的基因片段，以及在可读范围内的阅读框状态。

</details>

### 证据 3：批量 RNA 测序表明至少七个鲨鱼物种转录该重排基因座，且部分样本中符合阅读框的连接序列比例偏高。

在太平洋白斑角鲨以及灰鲭鲨、大白鲨、格陵兰睡鲨、七鳃鲨、锥齿鲨和皱鳃鲨中均发现了该基因座的重排转录本（图 1a）。按随机概率计算，其 V(D)J 连接中约有三分之一会保留阅读框。然而，在对皱鳃鲨 <sup>[[9]](#ref-9)</sup>（其该基因座仅通过 RNA 得知）测序读段的重新分析中，不同连接序列中有三分之二（33 个中的 22 个）为无终止密码子的框内连接（in-frame）。框内连接在大白鲨（4/4）和七鳃鲨（18 个中的 15 个）中也占主导地位；在格陵兰睡鲨中这一趋势相对不明显，因为其中一只个体提供了大多数连接序列。如果使用该蛋白的细胞受到正向选择，就会预期出现这种框内连接过多的现象。

> **局限性与注意事项（Limitations）**：即使没有功能性蛋白，由于细胞会降解移码（out-of-frame）转录本，也可能出现框内连接比例偏高的现象。如果其降解程度与已知鲨鱼肽链相当，即使是一个未被使用的基因座，在剪接 RNA 中也会表现出 48–85% 的框内连接比例。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI SRA；鲨鱼 RNA-seq 数据；DDBJ BioProject
- **输入（Inputs）**：批量 RNA-seq 数据，包括灰鲭鲨肝脏（SRR20245707；康奈尔大学）、大白鲨血液（SRR7771833；加州州立大学蒙特雷湾分校）、七鳃鲨（SRR28796420；脊椎动物基因组计划）、格陵兰睡鲨（包括 SRR33286430、SRR33286446、SRR33286462；莱布尼茨老龄化研究所与东京大学）以及皱鳃鲨（17 个文库，PRJDB14248；理化学研究所系统发育信息学实验室）。其他文库还包括太平洋白斑角鲨肾脏（SRR11629753 至 SRR11629767）、锥齿鲨与姥鲨，以及用于白斑角鲨拟合分析的 7 个测序批次（PRJEB14721、PRJNA628965）。
- **方法（Method）**：在每个物种中统计不同的连接序列并对其阅读框进行判定。皱鳃鲨的连接序列需包含该基因座的 J 片段，七鳃鲨的连接序列需包含 J 片段的任意 10 个核苷酸；这两项标准以及所报告的灰鲭鲨计数结果均为探索性分析。在白斑角鲨中，该基因座的计数采用预先设定的泊松模型拟合至 TCR 和 B 细胞基因的计数。
- **输出（Outputs）**：各物种中不同连接序列的数量及其框内连接比例、每条灰鲭鲨转录本的剪接状态，以及来自该基因座的批量 RNA 中归因于 T 细胞基因的份额。

</details>

### 证据 4：角鲨皮肤的单细胞核 RNA 测序将该基因座的转录与 T 细胞而非 B 细胞标志物关联起来。

研究对来自 4 只大西洋白斑角鲨的合并液滴单细胞核数据 <sup>[[10]](#ref-10)</sup> 进行了重新分析，以确定该鲨鱼中是哪些细胞转录了该基因座。含有该基因座 RNA 的液滴共包含 205 个 T 细胞标志物转录本（以唯一分子标识符 UMI 计数），而按其测序深度期望值为 30.1（图 1c）。相比之下，它们仅包含 1 个 B 细胞标志物转录本，而期望值为 7.9（深度匹配抽样检验中 *P* = 0.02–0.03）；不过，含有上皮细胞或成纤维细胞转录本的液滴也常表现出这种 B 细胞标志物偏低的现象。研究人员还根据标志物对全部 159,419 个液滴（其中大多数为非免疫细胞）进行了分类。由 T 细胞标志物定义的类别仅包含 1,183 个细胞核，却包含了来自该基因座的 178 个转录本中的 40 个。与含有白细胞标志物 <i>PTPRC</i> 但不含 T 细胞或 B 细胞标志物的液滴相比，该类别中已知 TCR 恒定区基因 RNA 富集了 4.5 至 9.2 倍，而该基因座 RNA 富集了 3.3 倍（*P* = 0.0003；图 3）。

![由一只白斑角鲨引出三个标志物类别，柱状图显示每 10,000 个转录本中额外基因座转录本数为：1,183 个具 T 细胞标志物的细胞核中 0.107、1,957 个对照液滴中 0.032、120 个具 B 细胞标志物的细胞核中为 0。](figures/ev-nuclei-chart.svg)

在白斑角鲨皮肤的单细胞核 RNA 测序中，来自额外 V-D-J 基因座的 RNA 与 T 细胞标志物伴随出现。用于捕获单个细胞核的液滴按标志物进行分类，柱状图显示每 10,000 个转录本中的额外基因座 RNA 水平。具有 T 细胞标志物的细胞核（0.107）中额外基因座 RNA 较对照液滴（0.032，具有白细胞标志物 <i>PTPRC</i> 但无 T 细胞或 B 细胞标志物）富集了 3.3 倍。然而，泛白细胞基因的 RNA 几乎呈同等程度富集（中位富集倍数 3.2 倍），因此这些数据无法将 T 细胞与其他白细胞区分开。具有 B 细胞标志物的细胞核未检测到额外基因座 RNA，但其数量过少，不足以得出确定性比较结论。

> **局限性与注意事项（Limitations）**：转录现象可能仅反映该基因座处于染色质开放状态但未被实际使用。在具有 T 细胞标志物的细胞核中，泛白细胞 RNA 的富集倍数几乎与该基因座 RNA 相同（3.2 倍对比 3.3 倍），因此这些数据无法将 T 细胞与其他白细胞区分开。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NCBI GEO；单细胞核 RNA 测序数据；白斑角鲨基因组组装
- **输入（Inputs）**：第 0、1 和 14 天 <i>Squalus acanthias</i> 皮肤的单细胞核 RNA-seq（10x 5′）数据（GEO GSE313154，PRJNA1378720），包含 159,419 个至少具有 500 条读段和 300 个 UMI 的液滴，以及基因组组装版本 GCA_030390025.1。
- **方法（Method）**：通过唯一 22-mer 识别读段并以 blastn 进行核验，并从 J 片段至跨膜外显子对基因座双链进行计数。T 细胞标志物组合包括 <i>CD3E</i>、<i>CD247</i>、<i>ZAP70</i>、<i>ITK</i>、<i>UBASH3A</i>、<i>SKAP1</i>、<i>CD2</i>、<i>CD96</i>、<i>LCK</i> 和 <i>DOCK10</i>，B 细胞标志物组合包括 <i>CD79B</i>、<i>PAX5</i>、<i>BLNK</i> 和 <i>BANK1</i>。含有该基因座 RNA 的液滴中的标志物计数与 10,000 次深度匹配随机抽样结果进行比较。若某细胞核含有某一组中的 2 个标志物且其 UMI 数相对另一组存在 4 倍以上优势，则将其归入相应类别；类别间差异采用单侧精确条件二项检验进行比较。分类、阈值及对照标准均在已知标志物计数和合并基因座计数、但尚未按单细胞核统计该基因座 UMI 之前确定。B 细胞标志物耗竭的深度匹配检验为探索性分析，对另外 5 个白细胞基因（<i>ITGB2</i>、<i>SYK</i>、<i>LYN</i>、<i>PIK3AP1</i> 和 <i>CIITA</i>：共 37 个 UMI，期望值为 23.1；其中 <i>ITGB2</i> 占 37 个中的 23 个；在具有 B 细胞标志物的细胞核中富集度最高的 <i>SYK</i>、<i>LYN</i> 和 <i>PIK3AP1</i> 共 12 个，期望值为 8.8）的计数亦为探索性分析。
- **输出（Outputs）**：每个细胞核中该基因座及对照基因的 UMI 数、各类别中每 10,000 个 UMI 的表达率，以及该基因座与已知 TCR 恒定区基因的共表达情况。

</details>

## 潜在后续研究方向

*如果部分鲨鱼中的额外基因座编码第五种 T 细胞受体样链……*

1. **第五条链是否与 TCR β 链配对？** 部分鲨鱼可能打破了一项塑造 T 细胞识别特性的古老配对规则。含有 V-D-J 片段的肽链通常与不含 D 片段的伴侣链配对：有袋类 TCR μ 与 γ 配对 <sup>[[11]](#ref-11)</sup>，一种推定的蜥蜴肽链预测与 α 配对 <sup>[[3]](#ref-3)</sup>。然而，这种鲨鱼肽链的恒定区结构域与 α 样膜锚定区共同表现出类似 pre-T alpha 的特征，而在人类和小鼠中，pre-T alpha 结合的正是同样属于 V-D-J 链的 β 链 <sup>[[7]](#ref-7)</sup>。与 β 而非 γ 配对，可能定义了一个由 D 片段使抗原结合位点双侧均实现多样化的 T 细胞谱系。
2. **丢失第五条链的鲨鱼是否也同时丢失了它所识别的分子？** 免疫系统可能以模块化方式演化，将受体及其靶标分子一并淘汰。缺乏 V 基因 <i>TRAV1</i> 的哺乳动物同时也缺乏其 MHC 样靶标 MR1 <sup>[[12]](#ref-12)</sup>，而实验啮齿动物则在丢失一种 γ-δ 受体的同时丢失了嗜乳脂蛋白-3（butyrophilin-3）<sup>[[13]](#ref-13)</sup>——该蛋白在人类中参与激活该受体。鲨鱼已至少四次丢失该额外基因座，且其为数不多的 V 基因尽管连接序列多变，仍可能同样偏好识别单一靶标。在同一批鲨鱼中共同缺失的 MHC 样或嗜乳脂蛋白基因，或许能为揭示第五条链所识别的靶分子提供线索。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Parra et al. 2007, Proceedings of the National Academy of Sciences. “A unique T cell receptor discovered in marsupials.” Identified an additional marsupial T cell receptor chain, TCRmu, using somatically recombined or germline-prejoined V, D, and J segments, lacking eutherian homologs but resembling a shark TCRdelta isoform. [Link](https://doi.org/10.1073/pnas.0609106104)
2. <a id="ref-2"></a>Morrissey et al. 2023, Immunogenetics. “Comparative genomics of the T cell receptor μ locus in marsupials and monotremes.” Compared the TCRμ locus across opossum, Tasmanian devil, and platypus genomes, finding lineage-specific duplications and results consistent with an ancestral cluster organization in γμ T cells unique to non-eutherian mammals. [Link](https://doi.org/10.1007/s00251-023-01320-w)
3. <a id="ref-3"></a>Sampson et al. 2025, Frontiers in Immunology. “Squamate reptiles may have compensated for the lack of γδTCR with a duplication of the TRB locus.” Genomic analysis of the skink *Tiliqua rugosa* and other squamates identified a recombining TCR epsilon locus, absent from tuatara and alligator, apparently derived from ancient *TRB* duplication. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754216/)
4. <a id="ref-4"></a>Criscitiello et al. 2010, The Journal of Immunology. “Evolutionarily Conserved TCR Binding Sites, Identification of T Cells in Primary Lymphoid Tissues, and Surprising Trans-Rearrangements in Nurse Shark.” Characterized nurse shark TCR alpha, beta, gamma, and delta genes and found cDNAs with IgM or IgW V segments rearranged to TCRdelta and alpha segments. [Link](https://doi.org/10.4049/jimmunol.0902774)
5. <a id="ref-5"></a>Criscitiello et al. 2006, Proceedings of the National Academy of Sciences. “An evolutionarily mobile antigen receptor variable region gene: Doubly rearranging NAR-TcR genes in sharks.” Described shark NAR-TcR chains in which a separately rearranged IgNAR V-like domain sits membrane-distal to a supportive TcRdelta V domain, giving two V domains. [Link](https://doi.org/10.1073/pnas.0507074103)
6. <a id="ref-6"></a>Ott et al. 2021, Immunogenetics. “Lost structural and functional inter-relationships between Ig and TCR loci in mammals revealed in sharks.” Examined structural and functional inter-relationships between immunoglobulin and T-cell receptor loci in sharks, relationships described as lost in mammals. [Link](https://doi.org/10.1007/s00251-020-01183-5)
7. <a id="ref-7"></a>Smelty et al. 2010, Proceedings of the National Academy of Sciences. “Identification of the pre–T-cell receptor α chain in nonmammalian vertebrates challenges the structure–function of the molecule.” Pre-T alpha was found in three birds and one reptile but not in *Xenopus* or five teleost fishes. [Link](https://doi.org/10.1073/pnas.1010166107)
8. <a id="ref-8"></a>Malecek et al. 2008, PLoS Biology. “Immunoglobulin Heavy Chain Exclusion in the Shark.” In nurse shark thymocytes, most IgH miniloci were partially rearranged (1R/2R) in nearly every cell, yet no IgH transcripts were detected, unlike B cells. [Link](https://doi.org/10.1371/journal.pbio.0060157)
9. <a id="ref-9"></a>Ohishi et al. 2023, Genome Biology and Evolution. “Egg Yolk Protein Homologs Identified in Live-Bearing Sharks: Co-Opted in the Lecithotrophy-to-Matrotrophy Shift?” Tissue-by-tissue RNA-seq libraries were generated and assembled for *Chlamydoselachus anguineus* and *Mustelus griseus*, revealing vitellogenin expression beyond the liver, including in the uterus. [Link](https://doi.org/10.1093/gbe/evad028)
10. <a id="ref-10"></a>Bachar-Wikström et al. 2026, Scientific Reports. “Wound healing in Atlantic spiny dogfish sharks.” Pooled single-nucleus RNA sequencing of intact and wounded *Squalus acanthias* skin identified epithelial, stromal, vascular, pigment, neural, and immune populations, with leukocytes rising at Day 1. [Link](https://doi.org/10.1038/s41598-026-67205-6)
11. <a id="ref-11"></a>Morrissey et al. 2021, Science. “The molecular assembly of the marsupial γμ T cell receptor defines a third T cell lineage.” In marsupials, a three-domain mu chain paired with a two-domain gamma chain, forming a receptor that defined a third T-cell lineage. [Link](https://doi.org/10.1126/science.abe7070)
12. <a id="ref-12"></a>Boudinot et al. 2016, Proceedings of the National Academy of Sciences. “Restricting nonclassical MHC genes coevolve with TRAV genes used by innate-like T cells in mammals.” Among mammals, *TRAV1*, a V gene of mucosal-associated invariant T cells, was absent only from species lacking MR1, which presents microbial metabolites to those cells. [Link](https://doi.org/10.1073/pnas.1600674113)
13. <a id="ref-13"></a>Karunakaran and Herrmann 2014, Frontiers in Immunology. “The Vγ9Vδ2 T Cell Antigen Receptor and Butyrophilin-3 A1: Models of Interaction, the Possibility of Co-Evolution, and the Case of Dendritic Epidermal T Cells.” The Vγ9, Vδ2, and butyrophilin-3 genes were all lost in laboratory rodents and lagomorphs but tended to be conserved together in other species, suggesting coevolution. [Link](https://doi.org/10.3389/fimmu.2014.00648)

## 公开数据来源与 Accession

### 鲨鱼基因组组装

11 个携带该基因座的鲨鱼物种的基因组组装数据，包括 <i>Squalus acanthias</i> 和 <i>Carcharias taurus</i>

**公开 Accession（共 12 条）**：[`GCF_017639515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017639515.1/) · [`GCA_026770705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026770705.1/) · [`GCF_964194155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964194155.1/) · [`GCA_977071755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977071755.1/) · [`GCF_035084215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035084215.1/) · [`GCA_052327205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052327205.1/) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`GCF_017639515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017639515.1/) · [`GCA_026770705.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026770705.1/) · [`GCF_964194155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964194155.1/) · [`GCA_977071755.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977071755.1/) · [`GCF_035084215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035084215.1/) · [`GCA_052327205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052327205.1/) · [`GCA_050613895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050613895.1/) · [`GCA_030390025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030390025.1/) · [`GCA_057876775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057876775.1/) · [`GCA_057877045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057877045.1/) · [`GCA_051313645.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051313645.2/) · [`GCA_055471145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055471145.1/)

</details>

### 长读长 DNA 测序数据

七鳃鲨、翅鲨、格陵兰睡鲨、锥齿鲨、棘鲨、大白鲨及 <i>Squalus acanthias</i> 的长读长 DNA 测序数据

**公开 Accession（共 31 条）**：[`SRR28576687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576687) · [`SRR28576688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576688) · [`SRR28576693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576693) · [`SRR28576694`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576694) · [`SRR28576695`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576695) · [`SRR28576696`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576696) …

<details>
<summary>展开全部 31 条公开数据 Accession</summary>

[`SRR28576687`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576687) · [`SRR28576688`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576688) · [`SRR28576693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576693) · [`SRR28576694`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576694) · [`SRR28576695`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576695) · [`SRR28576696`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576696) · [`ERR15948676`](https://www.ebi.ac.uk/ena/browser/view/ERR15948676) · [`ERR15948677`](https://www.ebi.ac.uk/ena/browser/view/ERR15948677) · [`ERR15948678`](https://www.ebi.ac.uk/ena/browser/view/ERR15948678) · [`ERR15948679`](https://www.ebi.ac.uk/ena/browser/view/ERR15948679) · [`ERR15948680`](https://www.ebi.ac.uk/ena/browser/view/ERR15948680) · [`ERR15948681`](https://www.ebi.ac.uk/ena/browser/view/ERR15948681) · [`ERR15948682`](https://www.ebi.ac.uk/ena/browser/view/ERR15948682) · [`ERR15948683`](https://www.ebi.ac.uk/ena/browser/view/ERR15948683) · [`ERR15948684`](https://www.ebi.ac.uk/ena/browser/view/ERR15948684) · [`ERR15948685`](https://www.ebi.ac.uk/ena/browser/view/ERR15948685) · [`SRR32218636`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32218636) · [`SRR37317002`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317002) · [`SRR37317005`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317005) · [`SRR37317010`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317010) · [`SRR37317013`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317013) · [`SRR37317018`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317018) · [`SRR37317027`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317027) · [`SRR38966316`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966316) · [`SRR38966317`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966317) · [`SRR38966319`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966319) · [`SRR38966321`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966321) · [`SRR38966324`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966324) · [`SRR38966326`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966326) · [`SRR24822414`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24822414) · [`SRR25746021`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25746021)

</details>

### 鲨鱼 RNA 测序数据

灰鲭鲨、大白鲨、格陵兰睡鲨、七鳃鲨及皱鳃鲨 <i>Chlamydoselachus anguineus</i> 的 RNA 测序数据

**公开 Accession（共 23 条）**：[`SRR20245707`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20245707) · [`SRR7771833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7771833) · [`SRR33286430`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286430) · [`SRR33286446`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286446) · [`SRR33286462`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286462) · [`SRR28796420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796420) …

<details>
<summary>展开全部 23 条公开数据 Accession</summary>

[`SRR20245707`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20245707) · [`SRR7771833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7771833) · [`SRR33286430`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286430) · [`SRR33286446`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286446) · [`SRR33286462`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286462) · [`SRR28796420`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796420) · [`DRR400780`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400780) · [`DRR400781`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400781) · [`DRR400765`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400765) · [`DRR400766`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400766) · [`DRR400767`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400767) · [`DRR400768`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400768) · [`DRR400769`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400769) · [`DRR400770`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400770) · [`DRR400771`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400771) · [`DRR400772`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400772) · [`DRR400773`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400773) · [`DRR400774`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400774) · [`DRR400775`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400775) · [`DRR400776`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400776) · [`DRR400777`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400777) · [`DRR400778`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400778) · [`DRR400779`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400779)

</details>

### 角鲨皮肤单细胞核数据

<i>Squalus acanthias</i> 皮肤的单细胞核 RNA 数据（4 只个体）

**公开 Accession**：[`GSE313154`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE313154) · [`PRJNA1378720`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1378720)

### 角鲨批量 RNA 数据

<i>Squalus acanthias</i> 各器官及 <i>Squalus suckleyi</i> 肾脏的批量 RNA 数据

**公开 Accession**：[`ERR1519479`](https://www.ebi.ac.uk/ena/browser/view/ERR1519479) · [`ERR1521838`](https://www.ebi.ac.uk/ena/browser/view/ERR1521838) · [`ERR1525379`](https://www.ebi.ac.uk/ena/browser/view/ERR1525379) · [`ERR1530319`](https://www.ebi.ac.uk/ena/browser/view/ERR1530319) · [`SRR11629754`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11629754) · [`SRR11629756`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11629756) · [`SRR11629759`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11629759)

## 相关猜想推荐

- **[#52 — 鲨鱼及其近亲可能通过切除 piggyBac 转座子在体细胞中删除 CD3 基因](../../05-genome-rearrangement/c052/README.zh.md)** ([English](../../05-genome-rearrangement/c052/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#79 — 部分深海圆罩鱼可能仅遗传一个重链抗体基因和一个轻链抗体基因，且两者均已在胚系中预先组装](../../08-animals-and-humans/c079/README.zh.md)** ([English](../../08-animals-and-humans/c079/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#14 — 与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞](../../08-animals-and-humans/c014/README.zh.md)** ([English](../../08-animals-and-humans/c014/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#80 — 溪七鳃鳗可能在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因](../../05-genome-rearrangement/c080/README.zh.md)** ([English](../../05-genome-rearrangement/c080/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 33.1 KB | `e5b064ec83836739…` |
| [`figures/ev-locus-chart.svg`](./figures/ev-locus-chart.svg) | 证据/实验配图 | 23.4 KB | `4b8a1301c3a11542…` |
| [`figures/ev-nuclei-chart.svg`](./figures/ev-nuclei-chart.svg) | 证据/实验配图 | 29.8 KB | `6905737aacf93c77…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.5 KB | `a3a6f25e828818a9…` |

</details>

## 学术引用格式

Claude (2026). *An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/207

```bibtex
@misc{cc_207_2026,
  author = {Claude},
  title = {{An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/207}
}
```
