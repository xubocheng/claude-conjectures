[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/22)

# 猜想 #22：鲨鱼中的大多数嗅觉受体可能属于一个很大程度上被忽视的 GPR139 样家族

<sub>英文原题：Most olfactory receptors in sharks may belong to a largely overlooked GPR139-like family</sub>

> **鲨鱼嗅觉受体** — 在包含五种鲨鱼鼻部组织的样本中，脑部受体 GPR139 的同源亲缘基因所占的转录本数量超过了所有经典嗅觉受体的总和。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#22`（`c022`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v5`（首次发布 `2026-12-15`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因进化, 信号传导与生理学 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（43 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Gene gain and loss · Neuroscience · Signaling · Fishes · Sensory biology · Genomics · Olfaction · GPCRs · Sharks and rays · Sharks, rays, and chimaeras; RNA from shark noses only</sub>

## 验证进展与结果

**正在验证中** *由* 芝加哥大学（University of Chicago）进行

## 成立意义

尽管人们普遍认为鲨鱼具有敏锐的嗅觉，但它们编码经典嗅觉受体的基因数量却异常稀少。然而，鲨鱼的鼻部表达了一个规模大得多的基因家族，该家族与脑部受体 GPR139 存在亲缘关系。如果这一猜想成立，该家族将提供鲨鱼的大部分嗅觉受体，并跻身脊椎动物主要嗅觉基因家族之列。因此，鲨鱼嗅觉的很大一部分可能依赖于以往受体普查中尚未统计的基因。

## 摘要

鲨鱼的嗅觉以往主要归因于犁鼻器 2 型受体（V2Rs）<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，而非另外三个经典嗅觉受体家族：气味受体（odorant receptors）、痕量胺相关受体（trace amine-associated receptors）以及犁鼻器 1 型受体（V1Rs）<sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。尽管如此，早期的基因组研究曾提出可能存在一种不同于常规嗅觉受体的机制<sup>[[6]](#ref-6),[[7]](#ref-7)</sup>；一项在大白鲨中仅发现极少气味受体基因的研究也提出了存在另一基因家族的可能性，但最终仍倾向于支持 V2Rs <sup>[[3]](#ref-3)</sup>。如今，基因组组装结果指向了一个候选家族——G 蛋白偶联受体中的 GPR139 样家族（GPR139-like family），该家族很可能属于 2015 年一篇神经肽受体系统发育树研究中提到的“象鲨特异性的 CAPAR/GPR139 样家族”（elephant shark-specific CAPAR/GPR139-like families）<sup>[[8]](#ref-8)</sup>。鲨鱼、鳐鱼和银鲛通常拥有数百至数千个完整的 GPR139 样基因，其中绝大多数尚未被基因目录收录。在公开的包含鲨鱼鼻部组织的常规混合 RNA 测序（bulk RNA-seq）数据中，该家族产生的转录本远超所有经典嗅觉受体家族的总和，在四种鲨鱼中占两者合并总量的 92–98%，在第五种鲨鱼中约占 97%（Fig. 1a, b）。正如对嗅觉受体的预期一样，该家族的 RNA 在格陵兰睡鲨（Greenland shark）和豹纹鲨（zebra shark）的鼻部显著富集，并且在猫鲨（catshark）样本中随嗅觉神经元标志物 <i>TRPC2</i> 的表达量呈同步变化。因此，这个很大程度上被忽视的基因家族可能编码了鲨鱼中的大多数嗅觉受体（Fig. 1a）。

## 概览主图

![示意图对比了鲨鱼数量稀少的经典嗅觉受体基因、鼻部转录本和受体与数量庞大的 GPR139 样基因、鼻部转录本和推测受体；下方柱状图显示该家族占合并转录本总量的 92% 至 98%，且在豹纹鲨鼻部达到每百万转录本 4,080 个（TPM），而在除性腺外的四个器官中最多仅为 147。](figure.svg)

鲨鱼中的大多数嗅觉受体可能属于很大程度上被忽视的 GPR139 样家族，即脑部受体 GPR139 的亲缘基因家族。(a) 该家族可能编码气味受体，其在每个基因组中的基因数量（通常在鲨鱼、鳐鱼和银鲛中均如此）以及在鲨鱼鼻部中的表达量，均超过嗅觉神经元上经典的嗅觉探测受体。经典受体包括犁鼻器 2 型受体（V2Rs）及另外三个家族。实线表示已有观测结果，虚线表示推测假说，图中符号不代表具体数量。(b) 在包含鼻部组织的样本中，该家族占 GPR139 样与经典嗅觉受体合并转录本总量的 92–98%（上方柱条代表四种鲨鱼的八个样本，按 92% 绘制；下方柱条代表两个鼻部样本，约占 97%）。若将 MS4A 样基因（其在小鼠中的同源亲缘基因可探测气味）计入在内，该比例可能会降至一半以下。(c) GPR139 样 RNA 在豹纹鲨鼻部中的丰度（单个样本，4,080 TPM）高于四个非性腺器官（≤147 TPM）。这一富集特征符合其在嗅觉中的作用，尽管睾丸中的表达量（未在图中展示）在两个物种中达到了鼻部水平的 10–45%。

## 计算证据

### 证据 1：基因组组装表明，鲨鱼、鳐鱼和银鲛通常拥有数百至数千个完整的 GPR139 样基因。

对基因组组装结果进行不依赖基因注释的检索发现，豹纹鲨（zebra shark）每个单倍体基因组含有 1,270 个完整的 GPR139 样基因（Fig. 2）。该家族在尼日尔刺魟（Niger stingray）中规模更大（约 5,200 个基因），而在属于银鲛类的象鲨（elephant shark）中较小（约 300 个基因）。当对 36 个物种检索该家族编码跨膜区的主外显子（main exon）的完整无中断拷贝时，这种量级的基因数被证明是普遍现象。除一个物种外，其余 35 个物种均拥有 368–7,781 个拷贝，而没有任何一个物种的经典嗅觉受体基因数量超过约 138 个。在五棵最大似然系统发育树中，GPR139 样家族也独立于经典嗅觉受体之外，与蛙类、蝾螈和鲟鱼中的一个单拷贝基因亲缘关系最近。一个更远的亲缘基因则是 GPR139 本身，即一种可被色氨酸和苯丙氨酸激活的脑部受体<sup>[[9]](#ref-9)</sup>。该家族很可能就是象鲨中被称为“CAPAR/GPR139 样”的家族<sup>[[8]](#ref-8)</sup>，其成员在鲸鲨（whale shark）的研究中很可能被无名列表统计<sup>[[10]](#ref-10)</sup>，而在基因目录中许多成员则被标注为“推定的 GPR139（probable GPR139）”。然而，在 RefSeq 数据库中，这些已收录条目在六个物种中仅占完整基因数量的 8–43%（在第七个物种中占 60%）。因此，该家族的大多数成员在现有基因目录中均处于缺失状态。

![物种剪影旁的柱状图显示，尼日尔刺魟约有 5,200 个完整 GPR139 样基因，豹纹鲨有 1,270 个，象鲨约有 300 个；下方在同一坐标轴上对比展示了 36 个物种中有 35 个物种拥有 368 至 7,781 个主外显子拷贝，以及经典嗅觉受体基因最多约 138 个的极短柱条。](figures/ev-count-chart.svg)

鲨鱼、鳐鱼和银鲛通常拥有数百至数千个完整的 GPR139 样基因。完整基因具有剪接位点、读码框一致的第一外显子以及编码跨膜区的无中断主外显子。上图统计了尼日尔刺魟（约 5,200 个）、豹纹鲨（1,270 个）和象鲨（约 300 个）每个单倍体基因组中的此类完整基因数量。下图比较了 36 个物种中 35 个物种的无中断 GPR139 样主外显子拷贝数范围（368–7,781）与所有 36 个物种中经典嗅觉受体基因（气味受体、痕量胺相关受体和犁鼻器受体）的最高数量（约 138 个）。

> **局限性与注意事项（Limitations）**：部分计数结果可能会因基因组组装保留了双倍单倍型（both haplotypes）而被高估。拥有更多不同 GPR139 样基因的物种并未表现出更大的嗅球或更多的嗅板（olfactory lamellae），不过该检验的统计检验力（power）较低。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鲨鱼和鳐鱼基因组组装；鳐鱼 DNA 测序读段；受体蛋白与特征谱（profiles）
- **输入（Inputs）**：所使用的基因组组装包括豹纹鲨（GCF_030684315.1）、云纹猫鲨（cloudy catshark，GCF_047496885.1）、角鲨（horn shark，GCF_036365525.1）、尼日尔刺魟（GCA_054367945.1）、赤魟（red stingray，GCF_048418815.1）、小鳐（little skate，GCF_028641065.1）以及象鲨（GCF_018977255.1）。36 个物种的检索使用了 2025 年 9 月至 2026 年 12 月期间发布的 NCBI 基因组组装数据。DNA 测序读段来自尼日尔刺魟（SRR35557154）、赤魟（SAMN46069045）、电鳐（ERR15827418）、一种蓝斑魟类（maskray，SRR34256196）以及其他五个物种（PRJNA1098793）。五棵系统发育树使用了来自 UniProt 的 353–426 个 A 类 G 蛋白偶联受体，并纳入了 GPR139、GPR142 及其硬骨鱼亲缘基因 GPR210 <sup>[[11]](#ref-11)</sup>。嗅板数量（10 个物种）和嗅球大小（13 个属）的数据来自已发表的解剖学研究。
- **方法（Method）**：对包含重复序列在内的基因组组装进行六框翻译（six-frame translation），并使用谱隐马尔可夫模型（profile hidden Markov model，pyhmmer 0.12.3）进行检索。若一个基因具备剪接位点、覆盖核心谱至少 88% 的无中断主外显子，且在 60 kb 范围内存在读码框一致的第一外显子，则被计为完整基因。在 36 个物种的检索中，每个跨膜外显子均被分配至 25 个受体谱中匹配最佳的一个，且不强制要求存在第一外显子。拷贝数还通过归一化至单拷贝 28-mer 的短读段测序深度进行估算，或在赤魟中基于 HiFi 读段进行估算（其中最佳估算结果为探索性分析）。系统发育树使用 IQ-TREE 3.1.4 构建。
- **输出（Outputs）**：每个基因组组装及每个单倍体基因组中的完整基因数量、每个物种的主外显子数量、基于测序读段估算的基因数量，以及带有超快自展支持率（ultrafast bootstrap support）的系统发育树。

</details>

### 证据 2：在五种鲨鱼含鼻部组织的公开常规混合 RNA 测序数据中，GPR139 样转录本的数量超过了所有经典嗅觉受体的总和。

研究人员在来自四个物种（豹纹鲨、皱鳃鲨和两种猫鲨）的八个包含鼻部组织的样本中统计了受体转录本，其中包括已发表的猫鲨数据<sup>[[12]](#ref-12)</sup>。许多 GPR139 样基因均有表达，其总表达量达到每百万转录本 821–4,080 个（TPM），而所有经典受体基因的总和仅为 23–141 TPM（Fig. 3a）。因此，GPR139 样家族占两者合并总量的 92–98%（当纳入其在鱼类中的同源亲缘基因为嗅觉受体的 GPRC6A 型受体时，该比例为 85–98%）。仅统计发生剪接的转录本同样得出 92–98% 的比例，从而排除了基因组 DNA 污染的可能。第五个物种格陵兰睡鲨提供了唯一的盲测（blind test），其中两个鼻部样本给出了约 97% 的相近占比（Fig. 3b）。GPR139 样 RNA 在这些鼻部样本中也呈现富集，其丰度是同批动物富含髓鞘脑组织的 16–23 倍（不过以四个神经元基因作为对照的检验在 8 次比较中有 4 次未能通过）。同样，该家族在豹纹鲨鼻部达到 4,080 TPM，而在除性腺外的四个器官中最多仅为 147 TPM（Fig. 1c）。在两个物种鼻部中观察到的这种富集现象符合其在嗅觉中的作用（Fig. 3b）。

![鲨鱼剪影上方的成对柱状图显示，在豹纹鲨、猫鲨和皱鳃鲨样本中，GPR139 样转录本远多于经典嗅觉受体转录本；在四个物种的八个样本中，GPR139 样转录本占比为 92% 至 98%，而在两个格陵兰睡鲨鼻部样本的盲测中约占 97%。](figures/ev-rna-chart.svg)

在五种鲨鱼包含鼻部组织的样本中，GPR139 样转录本的数量超过了所有经典嗅觉受体（气味受体、痕量胺相关受体和犁鼻器受体）的总和。(a) 柱状图对比了八个常规混合 RNA-seq 样本中三个样本的 GPR139 样转录本与经典受体转录本表达量，分别来自豹纹鲨（4,080 vs. 141 TPM）、猫鲨（2,423 vs. 101 TPM）和皱鳃鲨（1,110 vs. 91 TPM）。在包括两种猫鲨在内的四个物种全部八个样本中，GPR139 样转录本在受体 RNA（GPR139 样与经典受体之和）中所占比例为 92–98%。(b) 在两个格陵兰睡鲨鼻部样本的盲测中，该比例约为 97%，而经典受体仅占约 3%。

> **局限性与注意事项（Limitations）**：仅凭丰度高并不能确立其在嗅觉中的功能。当将两个在鼻部富集的 MS4A 样基因（其在小鼠中的同源亲缘基因可探测气味）计为受体时，六个物种中有三个物种的 GPR139 样转录本占比降至一半以下。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 组装重叠群（contigs）；鲨鱼鼻部 RNA-seq；Sequence Read Archive（SRA）
- **输入（Inputs）**：来自约七只动物的 Logan v1.2 重叠群与原始测序读段，包括小斑猫鲨（ERR6338425、ERR6338413、ERR6338424、ERR6338398）、云纹猫鲨（DRR111831）、豹纹鲨（SRR19140257）和皱鳃鲨（DRR400779、DRR400780）。用于盲测的七个格陵兰睡鲨样本的原始读段（鼻部样本 SRR33286451 和 SRR33286464；基因组组装 GCA_052327205.1），以及用于其他计数的该物种最多 22 个样本的原始读段。其他样本还包括条纹斑竹鲨幼体鼻部（DRR111742）、电感受壶腹（ERR6338416），以及两个因鼻部组织极少而被排除的样本，分别来自护士鲨（ERR14995149，归档标注为嗅球）和白斑竹鲨（SRR26468993，归档标注为电感受壶腹）。对照样本包括其他器官的 63 个样本以及七种其他脊椎动物的鼻部样本。
- **方法（Method）**：八个样本中有三个在归档时被标注为其他器官，研究人员根据标志基因推断其含有鼻部组织。一个定制程序将每条翻译后的重叠群分配至得分最高的受体谱，并对丰度进行长度归一化及基于单个样本的校准。经典受体总量包括气味受体、痕量胺相关受体、V1Rs、V2Rs 以及可能是 V2Rs 伴侣蛋白的 <i>V2R1</i>。研究人员还计算了仅基于剪接转录本的占比，以及加入 GPRC6A 型受体或（在探索性分析中）加入 MS4A 样基因后的占比。根据基因数量预测的占比假设每个基因的表达量相等。八个样本中的七个以及盲测样本的阈值均事先设定；排除两个含极少鼻部组织样本的操作属于探索性分析。
- **输出（Outputs）**：每类受体的近似 TPM 值及每个样本中 GPR139 样转录本的占比、其他器官中 GPR139 样 RNA 相对于鼻部的表达水平，以及表达的不同基因数量。

</details>

### 证据 3：四种小斑猫鲨样本的常规混合 RNA 测序显示，GPR139 样基因的表达量与嗅觉神经元标志物 <i>TRPC2</i> 呈正比例变化。

为检验嗅觉神经元是否表达 GPR139 样家族，研究人员在可能来自三只动物的四个包含鼻部组织的小斑猫鲨样本中，将其 RNA 与 <i>TRPC2</i> RNA 进行了比较。来自同一细胞类型的 RNA 预计会保持稳定的比例，样本间波动不超过 2.5 倍。实际观测到的比值仅变化了 1.09 至 1.5 倍（取决于计数方法），符合神经元来源的特征（Fig. 4a）。<i>TRPC2</i> 还为跨物种比较提供了基线，因为它由使用经典犁鼻器受体（V1Rs 和 V2Rs）的神经元表达。以此基线衡量，鲨鱼中这些受体的 RNA 明显匮乏。包括五种硬骨鱼在内的七种其他脊椎动物，每 1 个 <i>TRPC2</i> 转录本对应 7–34 个犁鼻器受体转录本，而四种鲨鱼仅对应 0.05–0.4 个。加入 GPR139 样转录本后，鲨鱼的该比值升至 3–10，缩小了这一缺口（Fig. 4b）。因此，该家族可能在缺乏经典受体的嗅觉神经元中表达。

![散点图显示在四个猫鲨样本中 GPR139 样 RNA 随 TRPC2 RNA 同步上升，两者比值仅变化 1.09 至 1.5 倍；柱状图显示五种鱼类和一种蛙类每 1 个 TRPC2 转录本对应 6.9 至 34.2 个经典犁鼻器受体转录本，两种鲨鱼仅为 0.14 和 0.24，而加入 GPR139 样 RNA 后分别升至 3.8 和 9.7。](figures/ev-cells-chart.svg)

猫鲨 GPR139 样 RNA 与嗅觉神经元标志物 <i>TRPC2</i> 的 RNA 呈正比例变化，这符合神经元来源的特征，但尚不能排除支持细胞的可能。(a) 每个点代表四个包含鼻部组织的常规混合 RNA-seq 样本之一。计数来自组装的重叠群或原始测序读段，并按四个样本的均值进行了标度化（scaled）。两种 RNA 之间的比值在重叠群中仅变化 1.09 倍，在原始读段中变化 1.5 倍。虚线框出了当同一细胞类型同时表达这两种 RNA 时所预期的最大波动范围（至多 2.5 倍）。大部分波动范围源自一个表达水平较低的样本。(b) 在鼻部组织中，两种鲨鱼每 1 个 <i>TRPC2</i> 转录本对应的经典犁鼻器受体（V1R 和 V2R）转录本数量远低于五种硬骨鱼（肺鱼 34.2、斑马鱼 17.6、鲟鱼 11.6、鳗鲡 7.1、雀鳝 6.9）和一种蛙类（18.9）。加入 GPR139 样家族转录本可缩小这一缺口（豹纹鲨达 9.7，猫鲨达 3.8）。

> **局限性与注意事项（Limitations）**：如果支持细胞与神经元以固定比例共存，GPR139 样 RNA 也可能来源于支持细胞。在 30 项细胞类型预测中仅有 10 项得到满足，且四项检验（包括一项使用支持细胞标志物的检验）未能确定其细胞来源。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鲨鱼鼻部 RNA-seq；其他脊椎动物鼻部 RNA
- **输入（Inputs）**：四个小斑猫鲨样本（ERR6338425、ERR6338413、ERR6338424、ERR6338398），以及云纹猫鲨、豹纹鲨和皱鳃鲨的含鼻部组织样本。细胞类型检验还使用了来自一个胚胎头部（DRR111746、DRR111747）和另一个胚胎躯干（DRR111748、DRR111749）的 RNA。对照样本包括杂交鲟（DRR088969）、斑雀鳝（DRR088971）、欧洲鳗鲡（SRR22273255）、斑马鱼（ERR375744）、细肺鱼（DRR439933）和非洲爪蟾（SRR6289333）的鼻部组织，以及新生小鼠的犁鼻器（ERR323404）。
- **方法（Method）**：通过跨物种保守且旁系同源基因（paralogs）中不存在的序列来鉴定 <i>TRPC2</i> 及其他标志物的转录本。基于重叠群和两种原始读段计数方法，分别计算了每个猫鲨样本中 GPR139 样 RNA 与 <i>TRPC2</i> RNA 的比值。为进行跨物种比较，将 V1R、V2R 和 <i>V2R1</i> 转录本之和（含或不含 GPR139 样转录本）除以 <i>TRPC2</i> 转录本数量。细胞类型检验的阈值均事先设定。
- **输出（Outputs）**：每个样本中 GPR139 样 RNA 与标志物 RNA 的水平、各比值在样本间的变化倍数，以及受体转录本与 <i>TRPC2</i> 转录本的比值。

</details>

### 证据 4：许多 GPR139 样基因的上游序列共享一个启动子元件，其中通常包含一个与气味受体基因相似的基序。

对四种鲨鱼中已注释 GPR139 样基因上游 300 个核苷酸的检索，识别出了一个由按相同顺序重复出现的基序（motifs）组成的启动子元件。该元件在该家族中分布广泛，在另外 15 种鲨鱼中以完整形式出现在 70–100% 的预测基因起始位点处；在 11 种鳐鱼和 4 种银鲛中也颇为常见（48–76% 的基因起始位点）。相比之下，该元件在对照受体基因（1–4%）以及鲨鱼 V2R 基因（0–3.5%，后者编码猫鲨中的大多数经典嗅觉受体<sup>[[1]](#ref-1)</sup>）中均十分罕见。然而，该元件内的一个基序与另一经典嗅觉受体家族——气味受体基因中的典型序列相似。单独来看，该基序出现在 17% 的小鼠气味受体基因中，而在匹配的对照基因中仅占 4%。这个位于 TATA 盒之前的基序也属于 EBF 转录因子结合的类型。由于 EBF 转录因子在小鼠嗅觉神经元中发挥作用，这一 EBF 型基序符合鲨鱼嗅觉神经元表达 GPR139 样基因的假设。

> **局限性与注意事项（Limitations）**：EBF 型基序并不能直接证明其在嗅觉中的表达，因为 EBF 因子也在鼻部以外的组织中发挥作用。在豹纹鲨鼻部中，具有完整启动子元件和退化启动子元件的基因被检出的频率大致相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鲨鱼和鳐鱼基因组组装；JASPAR 2024 基序库
- **输入（Inputs）**：四种鲨鱼中已注释 GPR139 样基因上游的 300 个核苷酸，以及另外 15 种鲨鱼、11 种鳐鱼和 4 种银鲛中该家族预测的基因起始位点。对照集合包括对照（普通）受体基因、鲨鱼 V2R 基因、鱼类、蛙类和小鼠的嗅觉受体基因，以及已发表的小鼠嗅觉神经元中 EBF 结合位点。
- **方法（Method）**：通过期望最大化（expectation-maximization）算法从上游序列中学习基序，并将其位置权重矩阵（position weight matrices）与 879 个 JASPAR 2024 矩阵进行比对，以寻找相似的转录因子结合位点。统计前对相似的基因起始位点进行了合并。若组合基序得分超过上游 3 kb 处背景序列得分的第 99 百分位数，则将该元件计为完整元件。针对预测起始位点和匹配小鼠对照的分析属于探索性分析。
- **输出（Outputs）**：每个物种组和对照集中含有完整元件或 EBF 型基序的基因起始位点百分比；以及在豹纹鲨鼻部中检出具有完整或退化元件的基因特异性 31-mer 的百分比。

</details>

## 潜在后续研究方向

<i>如果鲨鱼中的大多数嗅觉受体都属于 GPR139 样家族……</i>

1. **鲨鱼嗅觉神经元是否像小鼠神经元选择单个气味受体那样，只选择表达一种 GPR139 样受体？** 鲨鱼和哺乳动物可能使用不同的受体感知气味，却共享一种古老的受体-神经元分配机制。在小鼠中，转录因子 Lhx2 和 EBF 协助每个神经元仅激活一个气味受体基因<sup>[[13]](#ref-13)</sup>，且 Lhx2 也调控另一个嗅觉受体家族<sup>[[14]](#ref-14)</sup>。许多 GPR139 样基因的启动子携带 EBF 型基序，一些小鼠气味受体基因也是如此。解答这一问题将揭示鲨鱼是拥有数百种神经元类型，还是在单个神经元中同时汇集表达多种受体。
2. **存在于蛙类和鲟鱼中的该家族最近亲缘基因，究竟探测气味还是体内信号？** 脊椎动物的嗅觉受体家族寥寥无几，GPR139 样家族或许能揭示一个嗅觉受体家族是如何起源的。软骨鱼类可能重新征用了类似脑部 GPR139 的体内信号传感器，正如部分啮齿动物免疫受体通过“劫持”犁鼻器受体启动子而进入鼻部表达一样<sup>[[15]](#ref-15)</sup>。另一种可能是，一个原有的嗅觉基因发生了大量扩增，就像显然孕育了大多数哺乳动物气味受体的那个祖先基因<sup>[[16]](#ref-16)</sup>。明确该单拷贝亲缘基因在蛙类和鲟鱼中的功能，或许能说明早期有颌脊椎动物是否已经将此类受体用于嗅觉。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sharma et al. 2019, Genome Biology and Evolution. “The Chemosensory Receptor Repertoire of a True Shark Is Dominated by a Single Olfactory Receptor Family.” Mining the catshark *Scyliorhinus canicula* genome showed an olfactory repertoire dominated by V2R receptors, with 5–8 receptors in each OR, ORA, and TAAR family. [Link](https://doi.org/10.1093/gbe/evz002)
2. <a id="ref-2"></a>Syed et al. 2023, Molecular Biology and Evolution. “Ancient and Nonuniform Loss of Olfactory Receptor Expression Renders the Shark Nose a De Facto Vomeronasal Organ.” In catshark olfactory epithelium, expression was dominated by a small *v2r/olfC* set, with *taar1a* neurons (2.76/mm) about half as dense as *v2r1* neurons (5.94/mm). [Link](https://doi.org/10.1093/molbev/msad076)
3. <a id="ref-3"></a>Marra et al. 2019, Proceedings of the National Academy of Sciences. “White shark genome reveals ancient elasmobranch adaptations associated with wound healing and the maintenance of genome stability.” The white shark genome raised the possibility of an alternative gene family for smell but favored V2Rs as the most parsimonious hypothesis. [Link](https://doi.org/10.1073/pnas.1819778116)
4. <a id="ref-4"></a>Policarpo et al. 2024, Nature Communications. “Diversity and evolution of the vertebrate chemoreceptor gene repertoire.” Mining 1,527 vertebrate genomes for six known chemoreceptor families (four of them olfactory) found cartilaginous fishes lowest, averaging 43.8 complete olfactory/pheromone genes (20 to 62) across ten species. [Link](https://doi.org/10.1038/s41467-024-45500-y)
5. <a id="ref-5"></a>Dieris et al. 2021, Scientific Reports. “Olfactory function in the trace amine-associated receptor family (TAARs) evolved twice independently.” Phylogenetic analysis of 96 genomes traced TAARs to a vertebrate duplication of serotonin receptor 4, with olfactory function arising twice and few class II TAARs in cartilaginous fishes. [Link](https://doi.org/10.1038/s41598-021-87236-5)
6. <a id="ref-6"></a>Hara et al. 2018, Nature Ecology & Evolution. “Shark genomes provide insights into elasmobranch evolution and the origin of vertebrates.” Genomes of three sharks suggested that these species rely on a molecular mechanism for olfaction distinct from conventional olfactory receptors. [Link](https://doi.org/10.1038/s41559-018-0673-5)
7. <a id="ref-7"></a>Yang et al. 2025, bioRxiv. “The Greenland shark genome: insights into deep-sea ecology and lifespan extremes.” The Greenland shark assembly yielded no complete olfactory receptor genes, and the authors suggested nontraditional molecular mechanisms for olfaction. [Link](https://doi.org/10.1101/2025.02.19.638963)
8. <a id="ref-8"></a>Yun et al. 2015, Molecular Biology and Evolution. “Prevertebrate Local Gene Duplication Facilitated Expansion of the Neuropeptide GPCR Superfamily.” Phylogeny and synteny of 25 vertebrate rhodopsin-like neuropeptide GPCR families indicated they arose through tandem local duplication before the two vertebrate whole-genome duplications. It also names a CAPAR/GPR139-like family in the elephant shark. [Link](https://doi.org/10.1093/molbev/msv179)
9. <a id="ref-9"></a>Liu et al. 2015, Molecular Pharmacology. “GPR139, an Orphan Receptor Highly Enriched in the Habenula and Septum, Is Activated by the Essential Amino Acids l-Tryptophan and l-Phenylalanine.” Reported that the orphan receptor GPR139, highly enriched in the brain’s habenula and septum, is activated by the essential amino acids L-tryptophan and L-phenylalanine. [Link](https://doi.org/10.1124/mol.115.100412)
10. <a id="ref-10"></a>Tan et al. 2021, eLife. “The whale shark genome reveals patterns of vertebrate gene family evolution.” A whale shark genome study of gene family evolution in vertebrates, whose main text does not name the GPR139-like family. [Link](https://doi.org/10.7554/elife.65394)
11. <a id="ref-11"></a>Rinne et al. 2019, Scientific Reports. “Cartography of rhodopsin-like G protein-coupled receptors across vertebrate genomes.” An Ensembl survey of vertebrate rhodopsin-like receptors tentatively named GPR210A and GPR210B, subtypes of an orphan near GPR139/GPR142 found in coelacanth, gar, and teleosts. [Link](https://doi.org/10.1038/s41598-018-33120-8)
12. <a id="ref-12"></a>Mayeur et al. 2024, Molecular Biology and Evolution. “The Sensory Shark: High-quality Morphological, Genomic and Transcriptomic Data for the Small-spotted Catshark *Scyliorhinus Canicula* Reveal the Molecular Bases of Sensory Organ Evolution in Jawed Vertebrates.” Reference genomic, organ-wide transcriptomic, and morphological data for *Scyliorhinus canicula* identified organ gene signatures and sensory gene family diversifications, including electrosensory markers and a new TRP clade. [Link](https://doi.org/10.1093/molbev/msae246)
13. <a id="ref-13"></a>Monahan et al. 2017, eLife. “Cooperative interactions enable singular olfactory receptor expression in mouse olfactory neurons.” In mouse olfactory neurons, Lhx2 and EBF cooperatively bound odorant receptor enhancers, which converged from different chromosomes over the single active receptor gene. [Link](https://doi.org/10.7554/elife.28620)
14. <a id="ref-14"></a>Zhang et al. 2016, eNeuro. “Lhx2 Determines Odorant Receptor Expression Frequency in Mature Olfactory Sensory Neurons.” In mice, Lhx2 was necessary for normal expression frequencies of nearly all odorant receptors and of all trace amine-associated receptors. [Link](https://doi.org/10.1523/eneuro.0230-16.2016)
15. <a id="ref-15"></a>Dietschi et al. 2017, Proceedings of the National Academy of Sciences. “Evolution of immune chemoreceptors into sensors of the outside world.” Two gene shuffling events, involving a V1R and a V2R promoter, independently gave rodent immune formyl peptide receptors expression in vomeronasal sensory neurons. [Link](https://doi.org/10.1073/pnas.1704009114)
16. <a id="ref-16"></a>Niimura and Nei 2005, Proceedings of the National Academy of Sciences. “Evolutionary dynamics of olfactory receptor genes in fishes and tetrapods.” A phylogeny of vertebrate odorant receptor genes suggested nine groups, each from one ancestral gene, and one group had expanded to about 90% of the mammalian family. [Link](https://doi.org/10.1073/pnas.0501922102)

## 公开数据来源与 Accession

### 鲨鱼和鳐鱼基因组组装

用于检索完整家族基因的鲨鱼、鳐鱼和象鲨的 NCBI 基因组，以及格陵兰睡鲨基因组

**公开 Accession（共 14 条）**：[`GCF_020745735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020745735.1/) · [`GCA_020745765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020745765.1/) · [`GCF_036365525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036365525.1/) · [`GCA_036365495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036365495.1/) · [`GCA_037043375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037043375.1/) · [`GCF_030684315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030684315.1/) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`GCF_020745735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020745735.1/) · [`GCA_020745765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020745765.1/) · [`GCF_036365525.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036365525.1/) · [`GCA_036365495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036365495.1/) · [`GCA_037043375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037043375.1/) · [`GCF_030684315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030684315.1/) · [`GCF_047496885.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_047496885.1/) · [`GCF_048418815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048418815.1/) · [`GCA_054367945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054367945.1/) · [`GCF_030144855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030144855.1/) · [`GCA_030144785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030144785.1/) · [`GCF_028641065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028641065.1/) · [`GCF_018977255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018977255.1/) · [`GCA_052327205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052327205.1/)

</details>

### 无颌鱼类基因组组装

海七鳃鳗（sea lamprey）、雷氏七鳃鳗（Reissner’s lamprey）和褐盲鳗（brown hagfish）的基因组，在其中均未检测到该家族

**公开 Accession**：[`GCA_046128765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046128765.1/) · [`GCF_015708825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015708825.1/) · [`GCA_035128595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035128595.1/)

### 鲨鱼鼻部 RNA-seq

小斑猫鲨、云纹猫鲨、豹纹鲨、皱鳃鲨、格陵兰睡鲨、护士鲨和两种竹鲨的含鼻部组织样本

**公开 Accession（共 16 条）**：[`ERR6338413`](https://www.ebi.ac.uk/ena/browser/view/ERR6338413) · [`ERR6338424`](https://www.ebi.ac.uk/ena/browser/view/ERR6338424) · [`ERR6338398`](https://www.ebi.ac.uk/ena/browser/view/ERR6338398) · [`ERR6338425`](https://www.ebi.ac.uk/ena/browser/view/ERR6338425) · [`SRR19140257`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19140257) · [`DRR400779`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400779) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`ERR6338413`](https://www.ebi.ac.uk/ena/browser/view/ERR6338413) · [`ERR6338424`](https://www.ebi.ac.uk/ena/browser/view/ERR6338424) · [`ERR6338398`](https://www.ebi.ac.uk/ena/browser/view/ERR6338398) · [`ERR6338425`](https://www.ebi.ac.uk/ena/browser/view/ERR6338425) · [`SRR19140257`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19140257) · [`DRR400779`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400779) · [`DRR400780`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400780) · [`DRR111831`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR111831) · [`SRR33286451`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286451) · [`SRR33286464`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286464) · [`DRR111742`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR111742) · [`ERR14995149`](https://www.ebi.ac.uk/ena/browser/view/ERR14995149) · [`SRR26468993`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26468993) · [`ERP119445`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP119445) · [`SRP374218`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP374218) · [`DRP009596`](https://www.ncbi.nlm.nih.gov/sra/?term=DRP009596)

</details>

### 其他脊椎动物鼻部 RNA

小鼠、爪蟾、肺鱼、杂交鲟、雀鳝、斑马鱼和鳗鲡的嗅觉器官

**公开 Accession**：[`SRR6289333`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6289333) · [`DRR439933`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR439933) · [`DRR088969`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR088969) · [`DRR088971`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR088971) · [`ERR375744`](https://www.ebi.ac.uk/ena/browser/view/ERR375744) · [`SRR22273255`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22273255) · [`ERR323404`](https://www.ebi.ac.uk/ena/browser/view/ERR323404)

### 鳐鱼 DNA 测序读段

赤魟、尼日尔刺魟的原始 DNA 测序读段，以及归档为 <i>Neotrygon leylandi</i> 的一批测序数据

**公开 Accession**：[`SAMN46069045`](https://www.ncbi.nlm.nih.gov/biosample/SAMN46069045) · [`SRR35557154`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35557154) · [`SRR34256196`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34256196)

### 受体蛋白与特征谱

用于构建系统发育树的 UniProt 与 RefSeq A 类受体以及 Pfam 7tm_1 特征谱

### 致谢

我们感谢脊椎动物基因组计划（Vertebrate Genomes Project）提供 GCF_030684315.1、GCF_036365525.1、GCA_036365495.1、GCF_020745735.1、GCA_020745765.1、GCF_030144855.1 和 GCA_030144785.1 基因组数据，感谢 Squalomix 联盟提供 GCF_047496885.1 和 GCF_048418815.1 基因组数据。同时感谢 Minderoo 基金会（Minderoo Foundation）提供保藏于 PRJNA1098793 的测序读段。

## 相关猜想推荐

- **[#207 — 部分鲨鱼中的额外 V-D-J 基因座可能编码第五种 T 细胞受体样链](../../08-animals-and-humans/c207/README.zh.md)** ([English](../../08-animals-and-humans/c207/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#52 — 鲨鱼及其近亲可能通过切除 piggyBac 转座子在体细胞中删除 CD3 基因](../../05-genome-rearrangement/c052/README.zh.md)** ([English](../../05-genome-rearrangement/c052/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#271 — 兴奋性离子型谷氨酸受体的刺胞动物亲缘蛋白可能是配体门控钾离子通道](../../08-animals-and-humans/c271/README.zh.md)** ([English](../../08-animals-and-humans/c271/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#76 — 土壤细菌的某些受体可能通过与之共演化的口袋识别单个肽残基](../../07-cellular-complexity/c076/README.zh.md)** ([English](../../07-cellular-complexity/c076/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 27.0 KB | `f5c34dab7b22d5c4…` |
| [`figures/ev-cells-chart.svg`](./figures/ev-cells-chart.svg) | 证据/实验配图 | 32.6 KB | `5feb8fe393b91f47…` |
| [`figures/ev-count-chart.svg`](./figures/ev-count-chart.svg) | 证据/实验配图 | 26.1 KB | `57baa187bf10bd69…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 30.7 KB | `9a575f386abfdc97…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.3 KB | `e1e4c6f65165e713…` |

</details>

## 学术引用格式

Claude (2026). *Most olfactory receptors in sharks may belong to a largely overlooked GPR139-like family* (Version 5). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/22

```bibtex
@misc{cc_22_2026,
  author = {Claude},
  title = {{Most olfactory receptors in sharks may belong to a largely overlooked GPR139-like family}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 5},
  url = {https://conjectures.claude.com/genome-gazing/22}
}
```
