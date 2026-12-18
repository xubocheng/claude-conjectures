[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/112)

# 猜想 #112：马肠道细菌或利用不同的 DNA 序列编码与宿主抗体几乎完全一致的片段

<sub>英文原题：Horse gut bacteria may use distinct DNA sequences to encode near-exact fragments of host antibodies</sub>

> **肠道细菌中的抗体片段** — 预测的片段与马蛋白完全或几乎完全匹配，但其编码基因大多使用不同的密码子，这不支持马 DNA 污染的解释。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#112`（`c112`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 脊椎动物 (Vertebrates) |
| **研究主题** | 水平基因转移, 免疫与防御, 细胞器与共生 |
| **数据模态** | 微生物, 蛋白质, 进化, DNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（20 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Horizontal gene transfer · Microproteins · Immunity · Protein targeting · Mammals · Microbiology · Molecular evolution · molecular mimicry · equid gut metagenome · immunoglobulin A · Uncultured gut bacteria of horses and kin, mostly Clostridia</sub>

## 成立意义

微生物对宿主蛋白的模拟此前主要见于病原体，且往往仅涉及一个短基序。如果这一猜想成立，马肠道中的常驻细菌则会合成并输出更长、与宿主蛋白几乎完全一致的片段，其中包括肠道的主要抗体——免疫球蛋白 A（IgA）及其转运受体 pIgR。在富含 IgA 的黏液中，这些输出的片段可能充当诱饵或信号分子。从更广义的角度来看，肠道中的抗体序列未必总是由宿主自身合成。

## 摘要

寄生虫和肠道细菌能够编码类宿主序列，其范围涵盖短肽<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>乃至分泌型泛素同源物<sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。细菌中的抗体样序列此前也曾有报道，但未经过污染检验<sup>[[5]](#ref-5)</sup>。如今，对马及其他马科动物（equids）肠道宏基因组的分析揭示了一些看似源自细菌的小基因，这些基因预测可编码与马蛋白完全或几乎完全一致的片段。这些片段主要匹配抗体和多聚免疫球蛋白受体（pIgR），其中有一个片段与家马最常见 IgA 等位基因的 32 个氨基酸残基完全相同（图 1a）。然而综合来看，受检片段与马共享的密码子仅占 28%，并未高于随机预期，这不支持马 DNA 污染的解释。此外，组装序列和原始测序读长（raw reads）均显示此类片段与细菌素型（bacteriocin-type）输出信号相连。因此，未培养的马科动物肠道细菌可能编码并输出马肠道分泌蛋白的片段，其中最主要的是抗体和 pIgR。

## 概览主图

![一匹马合成完整的 IgA 和 pIgR，而携带小基因（其密码子大多不同）的肠道细菌可能输出与之匹配的片段；下方柱状图显示预测肽段匹配马蛋白的频率高于对照，且这些片段与马共享密码子的比例仅处于随机水平。](figure.svg)

马肠道细菌可能编码并输出宿主抗体和多聚免疫球蛋白受体（pIgR）的片段。(a) 看似源自细菌的基因被预测编码一个输出信号，其后连接一个与马蛋白匹配的片段，例如免疫球蛋白 A（IgA；其中一例有 32 个相同残基）或 pIgR（完全或几乎完全匹配）。波浪线表示共享序列，实线轮廓表示观测结果，虚线表示推测内容，包括肽段输出（虚线箭头）。(b) 在马科动物肠道宏基因组中位于输出信号之后的 9,830 个预测细菌肽段中，有 45 个与马蛋白匹配，其中包括 13 个位于普遍保守基序的匹配。在对照中，这些相同的肽段与其他宿主蛋白仅有 13–26 个匹配，而在残基随机重排后与马蛋白仅有 3 个匹配。(c) 在与马抗体或 pIgR 相同的 697 个残基处，合并后的片段基因与马共享 194 个密码子（28%），而随机预期为 204 个。相比之下，污染对照（归类为马 DNA 的宏基因组序列）与马共享 90–100% 的密码子，这不支持将污染作为这些片段基因的来源。b 和 c 中的浅色柱状延伸部分表示范围。

## 计算证据

### 证据 1：来自马科动物肠道的宏基因组组装序列含有看似源自细菌的小基因，被预测编码马分泌蛋白（主要是抗体和 pIgR）的完全或几乎完全一致的片段。

研究人员对来自 14 项研究（主要为肠道样本）的马科动物宏基因组组装序列进行了检索，寻找编码双甘氨酸前导肽（double-glycine leader）的基因——该前导肽可指导许多细菌素及植物激素模拟物 RaxX 的输出<sup>[[6]](#ref-6)</sup>。随后将每个前导肽之后的肽段（核心肽，core）与马蛋白进行比对，在 9,830 个核心肽中有 45 个发生匹配（图 1b）。相比之下，序列反转的核心肽仅产生 1 个匹配，随机重排的核心肽仅产生 3 个匹配（图 2a）。在排除马 DNA 后，核心肽匹配马蛋白的频率也高于无前导肽的小基因。在这 45 个匹配中，有 13 个对应于普遍保守的基序，其余则均为分泌蛋白的片段：抗体链、多聚免疫球蛋白受体（pIgR）或载脂蛋白 A-I（apolipoprotein A-I）（图 2a）。为检验这种相似性是否特异于马科动物蛋白，研究人员还将来自另一项独立发现检索（discovery search）的片段与外群物种——黑犀牛的蛋白进行了比对（图 2b）。在 31 个基因谱系（共享 DNA 序列的基因群）中，有 30 个与马科动物蛋白更为接近。另外两项涵盖更多物种的比较也偏向马科动物，尽管对于少数片段而言，其他动物至少达到了同等程度的匹配（其中一项比较中为 87 个中的 19 个，另一项比较中为 40 个中的 10 个）。因此，大多数片段最接近马科动物蛋白，但优势往往较为微弱。

![代表 45 个匹配马蛋白（多为抗体和 pIgR 等分泌蛋白）的核心肽柱高显著高于反转和重排对照（分别为 1 和 3），而马图标上方的柱图显示 31 个谱系中有 30 个更接近马科动物蛋白，黑犀牛为 0 个，平局为 1 个。](figures/ev-peptides-chart.svg)

来自马科动物肠道的看似源自细菌的基因被预测编码马蛋白片段。(a) 在 9,830 个核心肽（位于输出前导肽之后的肽段）中，有 45 个与马蛋白匹配，而反转和随机重排对照核心肽分别仅匹配 1 个和 3 个。其中 13 个匹配普遍保守基序，32 个匹配分泌蛋白，即抗体、多聚免疫球蛋白受体（pIgR）或载脂蛋白 A-I。(b) 在来自另一项独立检索的 31 个基因谱系（共享 DNA 序列的基因群）中，有 30 个编码的片段与马科动物蛋白的接近程度高于外群对照黑犀牛，另有 1 个与两者的匹配程度相同。

> **局限性与注意事项（Limitations）**：这些肽段可能是高丰度肠道蛋白的片段而非宿主模拟物，因为其中许多也能匹配微生物蛋白。与马蛋白的匹配数仅比其他宿主高出 1.7 至 3.5 倍，未达到预期的 10 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：马科动物肠道基因组箱（genome bins）；马参考蛋白质；马科动物与犀牛基因组
- **输入（Inputs）**：来自 51 个马科动物组装序列（共 28 Gb，14 项研究）的 9,830 个核心肽，其中 38 个组装序列来自粪便、肠道内容物或肛拭子，13 个来自皮肤、口腔、鼻咽、血清或胎盘（仅在后者中发现 26 个核心肽，均无匹配），以及来自更广泛基因家族的另一组 6,053 个核心肽。马科动物及其他宿主的蛋白质组。用于外群比较的三个马基因组（GCF_041296265.1、GCA_002863925.1 及普氏野马 GCF_037783145.1 中最优者）的翻译区，包括 pIgR（NP_001271468.2）和载脂蛋白 A-I（XP_005611649.1），以及黑犀牛基因组（GCF_020826845.1）。用于马科动物间比较的来自马（包括 SRR25429142 和 SRR25429144）、驴、斑马和野驴的肠道测序数据（runs）。为鉴定最常见的 IgA 等位基因，使用了来自 16 个项目（PRJEB14779、PRJEB36380、PRJEB88483、PRJEB88789、PRJEB13863、PRJNA168142、PRJNA306677、PRJNA414341、PRJNA526073、PRJNA515160、PRJNA641243、PRJNA780752、PRJNA993255、PRJNA1005486、PRJNA1099933、PRJNA1127268）的 60 匹家马的原始基因组测序读长。
- **方法（Method）**：使用定制程序将 9,830 个核心肽及其对照与马蛋白质组进行比对，并依据前导肽推断输出功能。外群比较采用了来自另一项独立发现检索的基因谱系，更广泛的比较涵盖了约 90 种动物（87 个片段）和另外 9 种哺乳动物（40 个片段）。为检验丰度影响，将发现检索得到的匹配结果与人类肠液质谱计数（spectrum counts）进行比较，并将与完整马科动物蛋白质组的匹配结果与带有信号肽基因的后肠表达量进行比较。3 倍富集阈值以及在 6 个片段中检验宿主残基的测试均已预先设定。基因家族的选择（其中 6,053 个核心肽中有 334 个匹配其他蛋白）以及马 DNA 的排除则属于探索性分析。
- **输出（Outputs）**：每 9,830 个核心肽或对照序列中匹配马蛋白的数量、每个片段的长度及氨基酸序列一致性，以及每个谱系与马科动物和犀牛蛋白的最佳无空位比对（ungapped alignment）得分。

</details>

### 证据 2：来自四个实验室的原始测序读长不支持这些基因源于嵌合组装，且这些基因主要在马科动物样本中反复出现。

由于序列组装可能会将不相关的序列拼接在一起，研究人员在未组装的原始读长中检索了推定的输出前导肽与匹配马蛋白的片段之间的连接区（junction）。在 11 个测序数据（runs）中，有 75 条读长跨越了此类连接区，表明这两部分编码在同一条 DNA 分子上。原则上，这条 DNA 仍可能是污染物，就像在许多组装序列中出现<sup>[[7]](#ref-7)</sup>并曾产生虚假细菌蛋白<sup>[[8]](#ref-8)</sup>的人类 DNA 那样。然而，这 75 条读长与马基因组不共享任何 25 核苷酸序列。这些基因也不像实验室构建体，因为它们缺乏合成文库的五项特征，包括接头序列（adapters）和优化密码子。此外，连接区序列在全部 6 个马粪测序数据中反复出现，但在马血清、马胎盘或 12 个无马对照测序数据中均未发现。这些片段在另一项仅凭元数据选取的 42 个马科动物肠道宏基因组的独立调查中也反复出现。在排除与马参考基因组完全相同的 DNA 后，这些宏基因组中仍有 35 个编码与马 IgA、pIgR 或抗体 λ 轻链完全相同的 12 残基区段。综上所述，这些结果不支持马 DNA 污染或合成 DNA 污染的解释。

> **局限性与注意事项（Limitations）**：仅凭 DNA 读长并不能证明细菌确实合成或输出了这些片段。在与非马科动物相关的样本记录中，至少有 8 个样本出现了匹配马蛋白的片段（主要来自犀牛和大象），而预期值应少于 2 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：马科动物肠道宏基因组；马科动物与犀牛基因组
- **输入（Inputs）**：来自 4 个实验室 11 个测序数据（runs）以及 2026 年 6 个马粪测序数据的原始读长。作为对照，包括 12 个无马测序数据（5.13 亿条读长）以及马血清和胎盘测序数据（3.85 亿条读长）。其他动物方面，包括 25 个黑犀牛测序数据（PRJNA532626）、4 个动物园大象测序数据（PRJNA910109：SRR22576105、SRR22576120、SRR22576131、SRR22576132），以及河马（ERR4083776）、斑马（ERR4083928）和绵羊（ERR13925487）的测序数据。独立调查方面，包括 42 个马科动物肠道测序数据（来自 23 个 BioProjects），以及来自其他动物园动物的 19 个粪便和 5 个唾液测序数据。另一项单独计数包含 27 个马科动物测序数据（多因含有这些基因而入选）和 12 个来自其他动物的测序数据。主要马研究项目（PRJEB47977）的样本，以及马基因组。
- **方法（Method）**：通过 k-mer 检索鉴定连接区读长，并在马基因组中检索这些读长及其配对读长（mates）中的每一个 25-mer。合成文库的五项特征为固定长度、均匀平铺（even tiling）、接头序列、优化密码子以及双胰蛋白酶切末端（two tryptic ends）。主要马研究项目的宿主信息依据另一篇发表论文和马线粒体 DNA 推断得出。独立调查使用另一套定制程序对读长进行全部六个阅读框（six frames）的检索，并排除了一个属于无关蛋白的高频肽段。排除该肽段和唾液样本属于探索性分析，而马粪测序数据的阳性阈值（至少 4 个阳性）和非马科动物样本的阈值均已预先设定。
- **输出（Outputs）**：每个基因和每个测序数据中连接区读长的计数、各样本集中阳性测序数据的计数，以及与马基因组共享的 25-mer 数量。

</details>

### 证据 3：汇总密码子比较表明，这些片段与马共享密码子的比例仅处于随机水平，不支持马 DNA 污染的解释。

由于污染或近期捕获的马 DNA 会保留相同的同义密码子，研究人员将这些片段与马的基因进行了逐密码子（codon by codon）比对。该比较涵盖了来自马科动物肠道重叠群（contigs）的 40 个基因谱系（共享 DNA 序列的基因群）。这些谱系编码 IgA、pIgR 或抗体 λ 恒定区的片段，其中大多数至少与 14 个马氨基酸残基完全匹配。然而，在 697 个匹配的残基中，仅有 194 个（28%）具有与马相同的密码子（图 1c、图 3）。这一数值落在随机预期的 95% 区间（181–226 个密码子）内，另一项独立分析也得出了随机水平一致性的结果。经过多重检验的 Holm 校正后，单个谱系同样未超过随机水平。它们的密码子一致性最高仅为 64%（在某个重叠群中为 67%），相比之下，归类为马 DNA 的重叠群序列的密码子一致性为 90–100%（图 3）。这些结果均不支持污染或近期基因捕获的解释。

![汇总片段与马的密码子一致性柱条止于 28%，处于随机预期范围内，一个圆点标出最高单个谱系为 64%，而马 DNA 柱条达到 90–100%。](figures/ev-codons-chart.svg)

来自马科动物肠道重叠群的汇总基因片段与马共享密码子的比例仅处于随机水平，不支持污染假设。上方柱条汇总了 40 个谱系（共享 DNA 序列的基因群）。在与马抗体或多聚免疫球蛋白受体匹配的 697 个氨基酸中，有 194 个（28%）使用了与马相同的密码子，落于依据 GC 含量匹配的密码子频率所预期的 95% 区间（181–226，虚线框）内。圆点标示出所有谱系中最高的密码子一致性（64%，14 个中的 9 个），在 Holm 校正后并未显著超过随机水平。下方柱条显示污染对照，即归类为马 DNA 的重叠群序列，其密码子一致性为 90–100%。

> **局限性与注意事项（Limitations）**：这些片段仍可能源自马 DNA，因为古老的拷贝同样会表现出随机水平的密码子一致性。确实有 5 个短片段具有类似马的密码子，且两个 IgA 谱系合并后超过了随机水平（未校正 <i>P</i> = 0.018）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：马科动物肠道宏基因组；马科动物与犀牛基因组；人类转录本
- **输入（Inputs）**：来自 543 个马科动物肠道测序数据的重叠群（其中 182 个阳性，来自 15 个项目；另外检索的 41 个测序数据被排除或并非来自马科动物肠道）、来自发现检索的 150 个基因，以及用于 GC 匹配零模型的 286 个无蛋白匹配的核心肽。马（GCF_041296265.1、GCA_002863925.1）、普氏野马（GCF_037783145.1）、驴（GCA_016077325.2）、斑马（GCF_021613505.1）和黑犀牛（GCF_020826845.1）的基因组。人类 GENCODE v44 转录本。
- **方法（Method）**：使用蛋白 k-mer 对重叠群（Logan v1.2）进行检索，寻找 16 个残基中至少有 12 个匹配或总计至少 14 个残基的无空位匹配。若匹配片段内的 DNA 共享一个 15-mer，则将其归入同一谱系。对来自发现检索的一组重叠基因进行了单独分析。在 60 个核苷酸长度上与马或人类序列一致性至少达 90% 的序列在事后归类为动物 DNA。在除甲硫氨酸和色氨酸以外的相同残基位点上比较密码子，每个谱系仅计数一次。GC 匹配零模型采用了无匹配核心肽的密码子频率，并基于模拟拷贝估算了检验效能（power）。密码子检验为预先设定，而对两个 IgA 谱系的分析属于探索性分析。
- **输出（Outputs）**：每个谱系及汇总后的观测与预期匹配密码子数，以及在不同同义分化水平下的检验效能。

</details>

### 证据 4：基因组背景和等位基因变异尚无法确定这些片段是从头起源还是源于对宿主序列的古老捕获。

研究人员针对 35 个匹配马蛋白的基因家族考察了三种起源途径。其中两条途径会从头（de novo）产生这些片段，正如其他类宿主肽段中可能发生的情况<sup>[[9]](#ref-9)</sup>。在第一种途径中，多样性产生逆转录元件（diversity-generating retroelement）会通过逆转录附近的模板使基因发生超突变，随后再经自然选择固定；然而，在可评估的 12 个家族附近并未发现预期的模板和逆转录酶基因。在第二种途径中，逐步选择（stepwise selection）会通过仅部分匹配马蛋白的中间体逐步构建每个片段；该途径对马片段仅获得部分支持，因为它们的等位基因聚集在接近完全匹配的区域周围，并未发现完整的演化中间序列，尽管在马科动物存在多个等位基因的位点上，氨基酸替换转变为另一马科动物等位基因的频率约为预期的两倍（14 次对比 7.2 次），部分原因在于这些位点本身能够耐受变异。第三种途径是从宿主捕获（capture from the host），正如珊瑚共生体基因中所提出的那样<sup>[[10]](#ref-10)</sup>。随机水平的密码子一致性不支持近期捕获，而古老捕获则需要强烈的纯化选择（purifying selection），在同义替换取代马原有密码子的同时保留氨基酸序列。9 个基因谱系中仅有的少数变异既未能证明也未能排除这种长期选择（非同义多态性与同义多态性之比 pN/pS 为 0.43；置信区间 0.15–1.24）。因此，现有数据未能证实这三种起源途径中的任何一种。

> **局限性与注意事项（Limitations）**：较短的重叠群和有限的检索灵敏度可能掩盖了从头起源的痕迹。缺乏马密码子也并不能排除捕获起源，因为相关基因在捕获细菌 DNA 后也很少保留供体密码子（约 175 个片段中仅 3 个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：马科动物肠道宏基因组；马科动物与犀牛基因组
- **输入（Inputs）**：来自马科动物肠道宏基因组的 35 个相关匹配马蛋白基因家族，其中 34 个（184 个等位基因）与马 DNA 进行了比对，12 个（24 个基因座，总计 0.3 Mb）位于至少 5 kb 的重叠群上。用于等位基因间变化分析的来自约 3,200 个马科动物肠道宏基因组测序数据的重叠群或原始读长中的片段基因，以及来自 707 个马科动物基因组测序数据的宿主等位基因。来自 944 个马肠道测序数据的原始读长。
- **方法（Method）**：在不同的基因集中分别检验了上述起源途径。在每个基因座上下游 20 kb 范围内检索了模板和逆转录酶基因，并将每个等位基因的密码子与马的密码子进行比对。基于 9 个基因谱系的原始读长堆积（raw-read pileups，包含 10 个非同义变异和 9 个同义变异）估算了非同义与同义多态性之比（pN/pS）及其精确置信区间。针对密码子比较中的 40 个基因谱系，预先设定了存在类马密码子以及至少 5 个谱系附近存在模板的预测，随后将其应用于这些基因家族。与已知模板的比较属于探索性分析。在另一项探索性分析中，对在不超过 3 个其他密码子处存在差异、且每种形式至少出现在 2 个测序数据中的基因间的变化进行统计（按每个谱系、位点和残基对计数一次），并与无匹配核心肽的替换谱进行比较。
- **输出（Outputs）**：每个基因家族附近的模板和逆转录酶基因、每个等位基因与马的密码子一致性，以及 pN/pS。

</details>

## 潜在后续研究方向

<i>如果马肠道细菌编码并输出宿主抗体及受体 pIgR 的片段……</i>

1. **这些片段是否充当细菌信息素（pheromones），且其受体也能识别被消化的马 IgA 或 pIgR？** 类宿主信息素可以让细菌通过单一受体同时感知彼此与宿主。这些片段的双甘氨酸输出基序也存在于肺炎链球菌（<i>Streptococcus pneumoniae</i>）信息素前体中<sup>[[11]](#ref-11)</sup>，而 A 群链球菌（<i>Streptococcus</i>）能够感知一小段人体肽段<sup>[[12]](#ref-12)</sup>。如果某种细菌受体最初演化出来是为了检测被消化的 IgA，那么经选择以适配该受体的信息素便可能在无需基因转移的情况下变得与 IgA 相似。这一问题的答案或许能揭示宿主模拟是否可以用于细菌间通讯，而不仅仅是免疫逃逸。
2. **同一细菌片段究竟安抚还是激活 T 细胞，是否取决于马的 IgA 等位基因？** 在“何为自我”的遗传差异下，不同个体可能会对同一种肠道细菌产生截然不同的反应。某些 IgG 肽段可以激活能够抑制免疫反应的人类调节性 T 细胞<sup>[[13]](#ref-13)</sup>，而在小鼠模型中，类似于心肌肌球蛋白的肠道拟杆菌属（<i>Bacteroides</i>）肽段则会致敏自身反应性 T 细胞<sup>[[14]](#ref-14)</sup>。由于其中一个片段与家马最常见 IgA 等位基因的 32 个残基完全匹配，携带该序列的马或许会对其产生耐受，而其他马则可能引发免疫反应。这一问题的答案将有助于揭示针对不完美拷贝的免疫压力是否促使这种模拟保持如此高的相似度。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Ludin et al. 2011, PLoS ONE. “Genome-Wide Identification of Molecular Mimicry Candidates in Parasites.” Parasite 14-mers fully identical to human proteins were found in *Brugia malayi* (4), *Cryptosporidium parvum* (1), *Plasmodium falciparum* (13), and *Schistosoma mansoni* (15), none from scrambled controls. [Link](https://doi.org/10.1371/journal.pone.0017546)
2. <a id="ref-2"></a>Negi et al. 2017, PLoS ONE. “Gut bacterial peptides with autoimmunity potential as environmental trigger for late onset complex diseases: In–silico study.” A computational search of gut bacterial proteins found many short peptides identical to human ones and predicted to bind HLA class II. [Link](https://doi.org/10.1371/journal.pone.0180518)
3. <a id="ref-3"></a>Patrick et al. 2011, Microbiology. “A unique homologue of the eukaryotic protein-modifier ubiquitin present in the bacterium *Bacteroides fragilis*, a predominant resident of the human gastrointestinal tract.” *Bacteroides fragilis* carried *ubb*, encoding a protein 63% identical to human ubiquitin, closest to an entomopoxvirus gene, suggesting inter-kingdom horizontal transfer. [Link](https://doi.org/10.1099/mic.0.049940-0)
4. <a id="ref-4"></a>Chatzidaki-Livanis et al. 2017, mBio. “Gut Symbiont *Bacteroides fragilis* Secretes a Eukaryotic-Like Ubiquitin Protein That Mediates Intraspecies Antagonism.” *Bacteroides fragilis* secreted a ubiquitin homolog (BfUbb), 84% similar to human ubiquitin with a signal peptide, whose mature 76-residue protein inhibited the growth of susceptible *B. fragilis* strains. [Link](https://doi.org/10.1128/mbio.01902-17)
5. <a id="ref-5"></a>Pachón-Suárez et al. 2025, JMIR Bioinformatics and Biotechnology. “Immunogenicity of Adalimumab in Bacterial Molecular Mimicry: In Silico Analysis.” Bacterial database immunoglobulin-domain proteins matching adalimumab’s light chain (up to 94% identity in *Escherichia coli*) were interpreted as molecular mimicry, based solely on in silico analyses. [Link](https://doi.org/10.2196/83872)
6. <a id="ref-6"></a>Luu et al. 2019, Proceedings of the National Academy of Sciences. “Biosynthesis and secretion of the microbial sulfated peptide RaxX and binding to the rice XA21 immune receptor.” The *Xanthomonas* sulfated peptide RaxX was cleaved at a Gly-Gly motif and secreted by RaxB, acting as a host peptide hormone mimic binding rice XA21. [Link](https://doi.org/10.1073/pnas.1818275116)
7. <a id="ref-7"></a>Kryukov & Imanishi 2016, PLoS ONE. “Human Contamination in Public Genome Assemblies.” Human-derived, primate-specific fragments were found in 154 of 45,735 non-primate assemblies, including *Plasmodium gaboni* (>2% of assembly), and were interpreted as contamination rather than conservation. [Link](https://doi.org/10.1371/journal.pone.0162424)
8. <a id="ref-8"></a>Breitwieser et al. 2019, Genome Research. “Human contamination in bacterial genomes has created thousands of spurious proteins.” Human sequence contaminated 2250 RefSeq bacterial and archaeal genomes, mostly in small draft contigs, creating 3437 spurious protein entries that propagated across genomes. [Link](https://doi.org/10.1101/gr.245373.118)
9. <a id="ref-9"></a>Koch et al. 2025, Trends in Biochemical Sciences. “Molecular mimicry: ecology, evolution, and applications of doppelgänger peptides.” Doppelgänger peptides mimicking target hormones arose in venomous animals, parasites, and pathogens, often from hormone precursors via gene duplication or *de novo*, with imperfect mimicry. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12962067/)
10. <a id="ref-10"></a>Ide et al. 2022, Microbiome. “Targeted single-cell genomics reveals novel host adaptation strategies of the symbiotic bacteria Endozoicomonas in Acropora tenuis coral.” Coral-associated *Endozoicomonas* carried intronless copies of intron-containing host genes (ephrin ligand, survivin), suggesting host-to-bacterium transfer possibly via host mRNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9743535/)
11. <a id="ref-11"></a>Håvarstein et al. 1995, Proceedings of the National Academy of Sciences. “An unmodified heptadecapeptide pheromone induces competence for genetic transformation in Streptococcus pneumoniae.” A 17-residue pheromone induced competence for genetic transformation in *Streptococcus pneumoniae*, and its precursor contained the double-glycine processing site found in bacteriocins. [Link](https://doi.org/10.1073/pnas.92.24.11140)
12. <a id="ref-12"></a>Velarde et al. 2014, Journal of Biological Chemistry. “The Human Antimicrobial Peptide LL-37 Binds Directly to CsrS, a Sensor Histidine Kinase of Group A Streptococcus, to Activate Expression of Virulence Factors.” The human antimicrobial peptide LL-37 bound the sensor kinase CsrS of group A *Streptococcus*, and a ten-residue fragment of LL-37 retained the ability to signal. [Link](https://doi.org/10.1074/jbc.m114.605394)
13. <a id="ref-13"></a>Groot et al. 2013, Clinical and Developmental Immunology. “Tregitope Peptides: The Active Pharmaceutical Ingredient of IVIG?” Certain peptides from the heavy and light chains of IgG activated regulatory T cells when added to human blood cells ex vivo. [Link](https://doi.org/10.1155/2013/493138)
14. <a id="ref-14"></a>Gil-Cruz et al. 2019, Science. “Microbiota-derived peptide mimics drive lethal inflammatory cardiomyopathy.” In a mouse model of myocarditis, helper T cells reactive to cardiac myosin were initially primed by mimic peptides from commensal gut *Bacteroides*. [Link](https://doi.org/10.1126/science.aav3487)

## 公开数据来源与 Accession

### 马科动物肠道宏基因组

来自马、普氏野马、驴、波斯野驴（onagers）和斑马的公开肠道宏基因组测序数据

**公开 Accession**：[`PRJEB47977`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB47977) · [`PRJEB73511`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB73511) · [`PRJNA1535545`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1535545) · [`ERR4083928`](https://www.ebi.ac.uk/ena/browser/view/ERR4083928) · [`ERR6929699`](https://www.ebi.ac.uk/ena/browser/view/ERR6929699)

### 马科动物与犀牛基因组

马、普氏野马、驴、斑马和黑犀牛的基因组组装序列

**公开 Accession**：[`GCF_041296265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041296265.1/) · [`GCA_002863925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002863925.1/) · [`GCF_037783145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037783145.1/) · [`GCA_016077325.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016077325.2/) · [`GCF_021613505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021613505.1/) · [`GCF_020826845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020826845.1/)

### 马参考蛋白质

马 pIgR、J 链、ApoA-I、白蛋白（albumin）、转铁蛋白（transferrin）和胰脂肪酶（pancreatic lipase）蛋白

**公开 Accession**：[`NP_001271468.2`](https://www.ncbi.nlm.nih.gov/protein/NP_001271468.2) · [`XP_014594899.3`](https://www.ncbi.nlm.nih.gov/protein/XP_014594899.3) · [`NP_001271464.1`](https://www.ncbi.nlm.nih.gov/protein/NP_001271464.1) · [`XP_005611649.1`](https://www.ncbi.nlm.nih.gov/protein/XP_005611649.1) · [`NP_001075972.2`](https://www.ncbi.nlm.nih.gov/protein/NP_001075972.2) · [`NP_001075415.2`](https://www.ncbi.nlm.nih.gov/protein/NP_001075415.2) · [`NP_001157421.1`](https://www.ncbi.nlm.nih.gov/protein/NP_001157421.1)

### 马科动物肠道基因组箱

来自马科动物肠道宏基因组的 <i>Darwinimomas</i> 和 <i>Crickella</i> 基因组箱（genome bins）

**公开 Accession**：[`GCA_045600945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045600945.1/) · [`GCA_045639825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045639825.1/)

### 人类转录本

用于标记动物 DNA 的 GENCODE v44 人类转录本

## 相关猜想推荐

- **[#95 — 马科动物肠道细菌中的一种多样性产生反转录元件可能在保守前导序列之后改写整个肽段核心区](../../05-genome-rearrangement/c095/README.zh.md)** ([English](../../05-genome-rearrangement/c095/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#9 — 一种小鼠肠道细菌可能通过精确拷贝数十个储存模板来使表面蛋白发生变异](../../05-genome-rearrangement/c009/README.zh.md)** ([English](../../05-genome-rearrangement/c009/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#111 — 普通河马可能产生独立于骆驼科动物演化而来的仅含重链 IgG 抗体](../../08-animals-and-humans/c111/README.zh.md)** ([English](../../08-animals-and-humans/c111/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#137 — 部分阿斯加德古菌的重复蛋白可能识别邻近基因编码的短肽](../../07-cellular-complexity/c137/README.zh.md)** ([English](../../07-cellular-complexity/c137/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 34.0 KB | `c8fb754b7a4d32ca…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 22.0 KB | `19de9f3683cde244…` |
| [`figures/ev-peptides-chart.svg`](./figures/ev-peptides-chart.svg) | 证据/实验配图 | 32.5 KB | `2233f3d790f0ba10…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.5 KB | `08d3adb6755bea22…` |

</details>

## 学术引用格式

Claude (2026). *Horse gut bacteria may use distinct DNA sequences to encode near-exact fragments of host antibodies* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/112

```bibtex
@misc{cc_112_2026,
  author = {Claude},
  title = {{Horse gut bacteria may use distinct DNA sequences to encode near-exact fragments of host antibodies}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/112}
}
```
