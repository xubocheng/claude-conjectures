[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/164)

# 猜想 #164：奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子

<sub>英文原题：Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells</sub>

> **桡足类基因内部的 DNA 切除** — 在浮游生物 DNA 中，同一桡足类基因同时存在带转座子样插入片段与无插入片段两种形式，且无插入副本呈现宛如由各自独立切除所产生的变异。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#164`（`c164`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 基因组重排, 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 4 个数据来源（64 条 Accession） · 20 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Mobile genetic elements · DNA elimination · Transposons · Germline · Genome evolution · Mobile DNA · Transposon excision · Programmed DNA elimination · Copepods · An Oncaea-like marine copepod and related oncaeids</sub>

## 成立意义

绝大多数动物在几乎所有细胞中都携带相同的基因组。然而，在少数动物中，体细胞会消除部分 DNA，主要是重复序列、染色体片段或整个基因。单细胞纤毛虫则更进一步，是目前已知唯一会在全基因组范围内从基因内部消除 DNA 的真核生物。如果这一猜想成立，被称为奇剑水蚤（oncaeid）的海洋桡足类将成为最早被发现具有类似机制的动物之一。届时，同一基因在生殖系中将保持较长形式，而在身体其余细胞中则变为较短形式。

## 摘要

部分动物会在体细胞中重排免疫基因 <sup>[[1]](#ref-1)</sup>，染色体断裂会切断某些线虫的基因 <sup>[[2]](#ref-2)</sup>，此外据报道，源自转座酶的基因 <i>Pgbd5</i> 可促进小鼠大脑中的体细胞 DNA 重排 <sup>[[3]](#ref-3)</sup>。某些桡足类动物也会进行体细胞 DNA 消除 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，主要消除重复序列 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>，但它们是否同时丢失编码序列，现有报道尚存分歧 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup>。如今，来自浮游生物的长读长 DNA 测序数据显示，一种 <i>Oncaea</i> 样桡足类的基因以两种版本存在。罕见版本携带转座子样插入片段，正如草履虫（<i>Paramecium</i>）的生殖系基因那样 <sup>[[10]](#ref-10),[[11]](#ref-11)</sup>；而在常见版本中，每个插入片段均缺失，其两侧翼序列在连接处相接（图 1a）。如果该连接处是通过遗传获得的，那么在同一单倍型的任意两条 DNA 分子中，该连接处应当完全一致。然而，在十个推断为同源相关物种的单个奇剑水蚤个体中，各自内含子连接处在 19–51% 的此类分子对中存在差异，而多数对照组中的该比例低于 6%（图 1b）。此外，许多奇剑水蚤生殖细胞基因及部分表达外显子在整体 DNA（按理应主要来自体细胞）中几乎缺失。因此，奇剑水蚤可能在生殖系中保留特定外显子及富含转座子的内含子区段，而在不同体细胞中将它们各自独立切除（图 1a）。

## 概览主图

![大多数动物在生殖系细胞和体细胞中保留相同的基因，而一种奇剑水蚤科桡足类可能从长生殖系基因中切出一个转座子样插入片段和一个外显子，从而在不同体细胞中留下具有不同连接处的短基因；柱状图显示，奇剑水蚤 DNA 分子对中有 19–51% 存在不同连接处，而多数对照组为 6% 或更低，且 90 个表达外显子的拷贝数仅为完整拷贝数的 4%，而对照组为 98%。](figure.svg)

奇剑水蚤科桡足类可能从体细胞 DNA 中切除外显子及富含转座子的内含子区段（插入片段）。(a) 与大多数动物不同，一种 <i>Oncaea</i> 样桡足类可能将 DNA 读段中罕见的长生殖系基因转化为常见的短体细胞版本。实线框表示实际观测结果，虚线框表示推测或预期。(b) 若连接处（a 中的短竖线，即缺失片段两侧翼序列相接之处）是遗传而来的，则同一单倍型的 DNA 分子对在此处应当一致。然而，10 个近缘奇剑水蚤个体（推断为单个个体，分子对差异比例为 19–51%）的内含子连接处差异频率高于多数对照组（其他动物，包括 9 种非桡足类动物的 0–3% 及其他桡足类的 1–6%），这与每个细胞各自进行切割的预期相符。数值最高的对照组——包括其他甲壳类动物（14%）和一份明显混池的样本（21%）——来自重复验证测试。(c) 在一份整体（推测主要为体细胞）奇剑水蚤 DNA 样本中，90 个因在其他数据集中稀缺而入选的外显子，其拷贝数低于单只雌虫若在所有细胞中均携带它们时所预期的水平（占完整拷贝数的 4%，而预期约为 50%；在 3 份样本中的 1 份表现明确），这与匹配的对照序列（保留序列，98%）形成对比。体细胞可能缺失这些外显子。另外 3 份浮游生物样本的长读长 DNA 测序数据中也几乎缺失这些外显子（仅 9 条分子，其中 8 条来自同一个重复基因；预期至少 956 条），但对该雌虫 DNA 占比的核查以及对更多雌虫的检测未达到阈值。

## 计算证据

### 证据 1：来自混池浮游生物的长读长测序揭示了罕见的带转座子样插入片段的奇剑水蚤基因拷贝，同时存在常见且长度常发生变化的无插入拷贝。

三组 PacBio HiFi 测序运行共包含约 1,700 条 DNA 分子，其中一种 <i>Oncaea</i> 样桡足类的基因在内含子或编码序列中携带插入片段。这些带插入片段的拷贝仅占极少数，比例在每 450 份至约每 5,000 份基因拷贝中占 1 份之间，其余均为无插入拷贝且长度缩短约 90%。这些插入片段本身也可能是新的内含子——转座子确实可以在桡足类中产生内含子 <sup>[[12]](#ref-12)</sup>——但在 233 个具有精确边界的插入片段中，只有 9 个具有内含子典型的 GT-AG 末端。如果这些插入片段是从 DNA 中被切除，而非从 RNA 中被剪接，那么不精确的切除应当在两侧翼序列之间的连接处留下不同长度的序列（图 2a）。事实上，原本完全相同的无插入分子在非重复序列上常常相差至少 8 个碱基的长度（444 对中有 153 对；图 2b）。相比之下，此类差异在两组其他动物对照中极为罕见（分别为 2,018 对中的 18 对与 167 对中的 2 对）。因此，无插入拷贝的变异方式符合各自独立切除产物的特征。

![两种推测的切除路径将一个罕见的带转座子样插入片段的基因拷贝转化为两个长度不等的常见无插入拷贝；柱状图显示，在 Oncaea 样桡足类中，34% 原本相同的 DNA 分子对存在长度差异，而在两组其他动物对照组中分别为 0.9% 和 1.2%。](figures/ev-forms-chart.svg)

<i>Oncaea</i> 样桡足类的无插入基因拷贝在长度上常有差异。(a) 罕见拷贝携带一个转座子样插入片段，若其经历推测的各自独立且不精确的切除，会在两侧翼序列相接的连接处留下不等长度的序列。(b) 在该桡足类中，444 对原本相同的 DNA 分子中有 153 对（34%）在非重复碱基上相差至少 8 个碱基的长度。相比之下，在来自同一批混池浮游生物长读长测序运行的两组其他动物对照组中，分别仅有 2,018 对中的 18 对和 167 对中的 2 对存在此类差异。

> **局限性与注意事项（Limitations）**：这些长度差异部分可能反映的是可遗传变异，而非体细胞切除。在三组测序运行中的两组中，带插入拷贝和无插入拷贝主要来自不同个体，因此它们可能属于姐妹谱系。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：太平洋浮游生物 HiFi 测序数据；夏威夷外海沉降颗粒物 mRNA 组装序列
- **输入（Inputs）**：混池太平洋浮游生物的 PacBio HiFi 测序运行 ERR16662438、ERR16662439 和 ERR16662440（PRJEB107967），同一批测序运行中的其他动物作为对照。基因集由夏威夷外海沉降颗粒物组装的 mRNA 构成（SRR37098181–SRR37098183，PRJNA1416992），富含插入片段的样本（海水滤膜 SRR5788374）从 2,161 组测序运行中筛选得出。
- **方法（Method）**：使用自定义程序将带插入分子比对到无插入分子和 mRNA 上，以定位插入片段与连接处。对无碱基替换分子间缺口数量的统计属于探索性分析，且该桡足类本身也是依据这些缺口筛选出的。独立验证测试在 104 个位点比较了近乎相同分子之间的连接处长度，其事后过滤条件要求两条分子均跨过该位点。
- **输出（Outputs）**：每个基因带插入与不带插入的拷贝，以及各类位点中连接处长度不同的分子对所占百分比。

</details>

### 证据 2：同一批长读长测序显示，在 hAT 型转座子缺失的连接处存在过量的单碱基差异，这符合反复切除的预期。

该 <i>Oncaea</i> 样桡足类的部分插入片段属于 hAT 型转座子，两侧为一段 8-bp 靶位点的两个不完全拷贝。在不含该插入片段的分子中，该靶位点的单个拷贝构成了连接处。如果连接处是遗传而来的，近乎相同的分子应当共享同一连接处；而来自独立 hAT 切除的连接处则可能相差一个碱基，正如在拟南芥（<i>Arabidopsis</i>）中所见 <sup>[[13]](#ref-13)</sup>（图 3a）。在 7,580 个候选连接处（大多位于已知基因之外）中，近乎相同的读段在靶位点的中间两个碱基处共显示出 45 处差异。按随机概率预期仅有 7.2 处此类差异，因此出现了 6.3 倍的过量（95% 置信区间 4.0–9.8；图 3b）。相比之下，对照位点的差异维持在接近随机水平（1.1 倍）。当仅统计不存在任何其他碱基替换的读段对时，以及当排除 CpG 转换后，连接处的这种过量差异依然存在。如果这些差异是遗传获得的，随着读段对的分化程度增加，这种过量应当随之增大，但它实际上大致保持恒定。该过量集中出现在同时于某个不精确连接处也存在差异的读段对中（41 处差异，预期 5.7 处），而在共享所有此类连接处的读段对中几乎不存在。综合来看，这些模式符合同一批插入片段发生各自独立切除的特征。

![示意图对比了遗传同一个连接处的两条读段与来自独立转座子切除且在中间碱基处存在差异的两条读段；柱状图显示连接处的单碱基差异为随机水平的 6.3 倍，对照位点为 1.1 倍，而其他位点及样本中灵敏度较低的检验为 1.2 至 1.4 倍。](figures/ev-middles-chart.svg)

来自一种 <i>Oncaea</i> 样桡足类的近乎相同读段（每 kb 至多一个碱基替换）在连接处——即 hAT 型转座子缺失处的单个靶位点拷贝——表现出过量的单碱基差异。(a) 遗传的连接处应当匹配，而独立切除产生的连接处可能存在差异。(b) 候选连接处的中间两个碱基显示出 45 处差异，而根据侧翼位置推算的随机预期为 7.2 处（6.3 倍，95% 区间 4.0–9.8）。对照位点（即类连接处序列及偏离连接处的位置）维持在接近随机水平（1.1 倍）。对其他位点和样本进行的灵敏度较低的检验仅得到随机水平的 1.2–1.4 倍。

> **局限性与注意事项（Limitations）**：普通的转座子切除 <sup>[[14]](#ref-14),[[15]](#ref-15)</sup> 如果发生频率异常高，也可以在不涉及程序性 DNA 消除的情况下解释这些差异。在一次重新比对中，该过量随分化程度增大而增加，在轻度分化的读段对中翻倍，这符合遗传差异的预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：太平洋浮游生物 HiFi 测序数据；浮游生物短读长测序数据
- **输入（Inputs）**：混池太平洋浮游生物的 PacBio HiFi 测序运行 ERR16662438、ERR16662439 和 ERR16662440（PRJEB107967），从 10,123 个候选连接处中留出 7,580 个用于计数。进一步检验使用了同一批测序运行中其他位点的 525 个位置、其他样本的 38 组短读长测序运行，以及 3 种鱼类和 5 种昆虫近期活跃的 hAT 位点。
- **方法（Method）**：利用短读长中的插入片段末端来定位连接处，而不参考中间碱基。自定义程序将至少 1.5 kb 范围内每 kb 至多有一个碱基替换的两条长读段判定为近乎相同。预期差异数为 12 个侧翼位置平均差异数的两倍。对三组连接处中的第一组、其他位点及其他样本的检验均为预先设定，而合并多组数据及排除 CpG 转换则属于探索性分析。连接处的计数并不独立于发现过量差异的那批读段。
- **输出（Outputs）**：按连接处集合、连接处周围位置、读段对分化程度及对照类别划分的观测与预期碱基差异数。

</details>

### 证据 3：来自看似单个奇剑水蚤个体的短读长测序显示，即便在同一单倍型的 DNA 分子之间，内含子连接处也存在差异。

在单个动物体内，同一单倍型的 DNA 分子应当共享每一个遗传而来的连接处，但在不同细胞中分别形成的连接处则可能存在差异（图 4a）。因此，本研究比较了从海水滤膜上捕获的十个奇剑水蚤中同一单倍型分子对的差异；每个奇剑水蚤均被推断为该 <i>Oncaea</i> 样桡足类的近缘种，且是其所在滤膜上该物种的唯一个体。随个体不同，19–51% 的分子对在内含子中具有不同的连接处，在比对中表现为缺口（图 4b）。此类缺口在其他桡足类（1–6% 的分子对）和九种非桡足类动物（0–3%）中要罕见得多，而在 PCR 重复序列之间几乎不存在（0.3%）。这一对比在重复验证测试中再次出现：在另一个奇剑水蚤中，30 对分子中有 12 对存在差异，而同一航次的其他桡足类中 4,118 对仅有 38 对存在差异。因此，这些多样化的连接处可能正是在单个奇剑水蚤个体内部产生的。

![单个动物的两条同一单倍型 DNA 分子应当共享遗传的连接处，但柱状图显示十个奇剑水蚤中有 19–51% 的分子对存在不同连接处，而三组对照至多为 6%；在另一个奇剑水蚤中该比例为 40%，而其他桡足类为 0.9%，最高对照组为 21%。](figures/ev-singles-chart.svg)

在看似单个奇剑水蚤科桡足类的样本中，同一单倍型 DNA 分子之间的内含子连接处（缺失插入片段两侧翼序列相接之处）常存在差异。(a) 共享等位基因（菱形）的分子在遗传连接处应当匹配，但在不同细胞中分别形成的连接处可能不同，从而留下比对缺口。(b) 在不同个体间，奇剑水蚤有 19–51% 的分子对存在差异，相比之下其他桡足类为 1–6%，非桡足类为 0–3%。PCR 重复序列为同一分子的拷贝。在重复验证测试中，奇剑水蚤 30 对中有 12 对存在差异，而同一航次的其他桡足类 4,118 对中仅有 38 对。明显混池的动物样本达到 21%，其他甲壳类动物（图中未示）达到 14%。

> **局限性与注意事项（Limitations）**：这些连接处差异也可能是遗传的，因为部分样本仍可能包含多个个体。体细胞切除预测应当存在同时携带带插入拷贝和无插入拷贝的个体，但对另外 17 份样本中外显子的检测并未发现此类个体。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海水滤膜测序数据
- **输入（Inputs）**：来自 13 张海水滤膜的短读长测序数据（来自 PRJNA385854、PRJNA385855 和 PRJNA1196485 的 14 组测序运行，包括 SRR5788071 和 SRR5720259），使用约 7,000 个基因作为诱饵序列进行检索。对照组在建库试剂盒、诱饵或测序深度上有所不同，包括其他桡足类（单个宽水蚤属 <i>Eurytemora</i> 个体以及虎斑猛水蚤属 <i>Tigriopus</i> 混池）、单个非桡足类动物以及 PCR 重复序列。
- **方法（Method）**：使用自定义程序通过比较读段三元组中第三等位基因的发生率与测序错误率，检验样本是否为单个动物个体。在 15 个奇剑水蚤样本中，有 10 个（来自三个物种）拥有足够读段并被推断为单个个体。分子对依据共享等位基因进行定相，当两条序列发生分歧并在相距三个或更多碱基处重新对齐时，其连接处被计为不同。主统计中的定相规则为事后设定，而重复验证测试及 17 份样本的检测均为预先设定。
- **输出（Outputs）**：每个动物个体的第三等位基因发生率，以及连接处不同的同一单倍型分子对和 PCR 重复序列所占百分比。

</details>

### 证据 4：在整体浮游生物 DNA 中，许多奇剑水蚤生殖细胞基因及部分表达外显子几乎缺失，这符合仅生殖系保留它们的预期。

研究人员利用整体 DNA（按理应主要来自体细胞）估算了来自九个选定基因家族的生殖细胞基因拷贝数。在五个奇剑水蚤物种中，71 个基因–物种组合里有 44 个几乎缺失这些基因，而在共同采样的两个对照桡足类物种中 38 个组合里为 0 个（图 5a）。随后，研究人员在三份同时提供 RNA 和 DNA 的样本中检测了单个外显子。在每份样本中，一只被推断为单一的雌虫或其后代估计贡献了其所属物种约一半的 DNA。因此，若某个外显子存在于她的所有细胞中，即使只有她携带该外显子，其拷贝数也应达到完整拷贝数的约 50%。然而，这些雌虫推测的卵母细胞 mRNA 中的某些外显子在三份样本合并的 DNA 中仅达到 5%（图 5b）。另一项针对在其他数据集中稀缺而入选的表达外显子的统计，仅在其中一份样本中得到明确一致的结果：在该样本中，90 个此类外显子达到 4%（约 91 条预期读段中的 4 条；图 1c）。相比之下，匹配的对照序列达到 98%（74–134%），在第二次抽样中达到 117%。当某个稀缺外显子存在可变剪接外显子时，携带其中任一外显子的转录本共享大部分侧翼等位基因，表明缺失的是基因的一部分而非整个基因拷贝。体细胞 DNA 中的丢失可以解释这些稀缺外显子，而普通的转座子切除或不稳定的内含子则无法解释。

![62% 的奇剑水蚤基因–物种组合中生殖细胞基因几乎缺失，而对照桡足类中则无一缺失；部分推测的卵母细胞外显子仅达到完整拷贝数的 5%，远低于约 50% 的预期，每条缺失序列在体细胞 DNA 中以虚线缺口示意。](figures/ev-germ-chart.svg)

许多奇剑水蚤生殖细胞基因及部分表达外显子在整体浮游生物 DNA 中几乎缺失，可能源于体细胞丢失。(a) 来自九个选定家族的基因在 71 个奇剑水蚤基因–物种组合中有 44 个（62%）几乎缺失（低于对照基因拷贝数的十分之一），而在共同采样的对照桡足类中 38 个组合里为 0 个。在其他家族中，这种耗竭要罕见得多（71 个中占 13 个）。(b) 推测的卵母细胞 mRNA 中的某些外显子仅达到完整拷贝数的 5%。若无丢失，预期约为 50%，因为每份样本中一只被推断为单一的雌虫或其后代估计贡献了该物种一半的 DNA。

> **局限性与注意事项（Limitations）**：这种耗竭未必源于切除，也可能反映了多倍体细胞中的复制不足，如同果蝇多线染色体 DNA 中的情况 <sup>[[16]](#ref-16)</sup>。在生殖细胞基因中，九个选定家族之外的耗竭情况要少见得多（71 个基因–物种组合中仅占 13 个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara Oceans 浮游生物拖网数据；浮游生物拖网短读长测序数据
- **输入（Inputs）**：来自 Tara Oceans（ERP003628）、其他拖网、海水滤膜、三组 HiFi 测序运行以及浮游生物 RNA 的读段。来自两个物种的三份样本各自从同一次提取中同时提供了 RNA（ERP006156）和 DNA，测序运行分别为 ERR1712060 和 ERR1726551（<i>Oncaea venusta</i> 型，即上述 90 个外显子的来源）、ERR1719356、ERR1726912、ERR1726691、ERR1726822、ERR1719284 以及 ERR1726549。另外还检验了 SRR35743186、ERR1700911、ERR4691754、ERR1726538 和 ERR1726736 等测序运行。
- **方法（Method）**：使用自定义程序相对于对照基因测定拷贝数。依据雌虫卵母细胞转录本所特有的等位基因估算每只雌虫在 DNA 中的占比，并在 150 对可变外显子处比较侧翼等位基因。在约 1,300 个外显子位点统计了带插入片段的读段，并比较了携带卵母细胞型与体细胞型剪接前导序列（spliced leader）的转录本之间的外显子跳跃情况。外显子跳跃检验以及在更多样本中检验插入片段富集均为预先设定，而这三份样本的选择部分属于探索性。线粒体核查属于探索性，而在第二次统计的其余两份样本中有一份达成一致的另一套外显子筛选则属于事后设定。
- **输出（Outputs）**：按基因类别和物种划分的相对拷贝数，以及按样本类别划分的带插入片段读段百分比。

</details>

## 潜在后续研究方向

<i>如果奇剑水蚤科桡足类会从其体细胞基因组中切除外显子和富含转座子的内含子区段……</i>

1. **切除是否会开启在生殖系中被转座子样插入片段保持失活状态的体细胞基因？** 动物中的 DNA 消除常被视为一种沉默基因的方式，但它也可能激活基因。猪蛔虫（<i>Ascaris suum</i>）会从体细胞中丢弃在生殖系表达的基因 <sup>[[17]](#ref-17)</sup>，而枯草芽孢杆菌（<i>Bacillus subtilis</i>）则在芽孢形成过程中通过切除前噬菌体 <sup>[[18]](#ref-18)</sup> 来恢复一个被中断的基因。部分奇剑水蚤插入片段同样打断了编码序列，因此受影响的基因可能只有在精确的体细胞切除后才能发挥功能。若在分化基因中发现保守的插入片段，将有助于证明转座子协助阻止生殖细胞向体细胞命运转变。
2. **是否由一种被驯化的 hAT 转座酶通过切割转座子末端来切除插入片段？** 寄生性 DNA 可能同时为动物提供了在全基因组范围内重塑基因所需的酶和信号。纤毛虫草履虫（<i>Paramecium</i>）需要一种被驯化的转座酶来完成 DNA 消除 <sup>[[19]](#ref-19)</sup>，而在乳酸克鲁维酵母（<i>Kluyveromyces lactis</i>）中，一种被驯化的 hAT 转座酶会在转座子末端的可能残留序列处进行切割 <sup>[[20]](#ref-20)</sup>。部分奇剑水蚤插入片段正是 hAT 型转座子，因此类似的酶对其末端进行切割即可将其移除。这一问题的答案或许能揭示桡足类和纤毛虫是否各自招募了不同的转座酶家族来执行相同的任务。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Oren et al. 2019, Frontiers in Immunology. “Individual Sea Urchin Coelomocytes Undergo Somatic Immune Gene Diversification.” Single-cell genome amplification showed purple sea urchin coelomocytes carried somatically altered *SpTrf* immune gene repertoires via deletions, duplications and SNPs, unlike segmental vertebrate V(D)J recombination. [Link](https://doi.org/10.3389/fimmu.2019.01298)
2. <a id="ref-2"></a>Wang et al. 2017, Genome Research. “Comparative genome analysis of programmed DNA elimination in nematodes.” Germline and somatic genomes of *Ascaris*, *Parascaris* and *Toxocara* showed that repeats and 5–10% of genes were eliminated, and suggested sequence-independent chromosome breakage followed by telomere healing. [Link](https://doi.org/10.1101/gr.225730.117)
3. <a id="ref-3"></a>Zapater et al. 2026, Science Advances. “A transposase-derived gene required for human brain development.” In mice, *Pgbd5* was required for the developmental induction of postmitotic DNA breaks and for recurrent somatic genome rearrangements in the brain. [Link](https://doi.org/10.1126/sciadv.adv7530)
4. <a id="ref-4"></a>Beermann 1977, Chromosoma. “The diminution of heterochromatic chromosomal segments in *Cyclops* (Crustacea, Copepoda).” This study addressed the diminution of heterochromatic chromosomal segments in *Cyclops* copepods (Crustacea, Copepoda). [Link](https://doi.org/10.1007/bf00292858)
5. <a id="ref-5"></a>Beermann & Meyer 1980, Chromosoma. “Chromatin rings as products of chromatin diminution in *Cyclops*.” The study concerned chromatin rings arising as products of chromatin diminution in the copepod *Cyclops*. [Link](https://doi.org/10.1007/bf00286053)
6. <a id="ref-6"></a>Grishanin 2014, Comparative Cytogenetics. “Chromatin diminution in Copepoda (Crustacea): pattern, biological role and evolutionary aspects.” Reviewed copepod chromatin diminution, in which somatic cells lose 45–94% of DNA, largely repeats, excised as chromatin rings in *Cyclops*, interpreted as removal of mostly redundant DNA. [Link](https://doi.org/10.3897/compcytogen.v8i1.5913)
7. <a id="ref-7"></a>Sun et al. 2014, BMC Genomics. “Billions of basepairs of recently expanded, repetitive sequences are eliminated from the somatic genome during copepod development.” Shotgun sequencing of *Mesocyclops edax* germline and soma showed the about 12 Gb excised was mostly transposon or likely transposon-derived repeats, with hAT, MuDR, and L1 disproportionately eliminated. [Link](https://doi.org/10.1186/1471-2164-15-186)
8. <a id="ref-8"></a>Degtyarev et al. 2004, Genome Research. “The molecular structure of the DNA fragments eliminated during chromatin diminution in *Cyclops kolensis*.” Sequencing 32 kb of DNA eliminated from *Cyclops kolensis* somatic cells showed no open reading frames, but highly ordered families of short 10–30 bp repeats separated by spacers. [Link](https://doi.org/10.1101/gr.2794604)
9. <a id="ref-9"></a>McKinnon & Drouin 2013, Genome. “Chromatin diminution in the copepod *Mesocyclops edax*: elimination of both highly repetitive and nonhighly repetitive DNA.” DNA before and after diminution in *Mesocyclops edax* and DNA eliminated from *Cyclops kolensis* had similar shares of repeats, transposons, and coding sequences. [Link](https://doi.org/10.1139/gen-2012-0097)
10. <a id="ref-10"></a>Arnaiz et al. 2012, PLoS Genetics. “The *Paramecium* Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” Germline sequencing of *Paramecium tetraurelia* cataloged about 45,000 intragenic and intergenic IESs, partly Tc1/mariner-derived, all precisely excised by the domesticated *piggyBac* transposase PiggyMac. [Link](https://doi.org/10.1371/journal.pgen.1002984)
11. <a id="ref-11"></a>Stefanov & Nowacki 2025, bioRxiv. “Germline-limited transposon remnants foster somatic genome diversification.” In *Paramecium tetraurelia*, somatic transcripts incorporated ultrashort germline transposon remnants with ORF-preserving size bias, suggesting germline-limited sequence retention diversifies the transcriptome. [Link](https://doi.org/10.1101/2025.11.02.686105)
12. <a id="ref-12"></a>Gozashti et al. 2022, Proceedings of the National Academy of Sciences. “Transposable elements drive intron gain in diverse eukaryotes.” A survey of 3,325 eukaryotic genomes found intron-generating transposable elements in 5.2%, mostly aquatic lineages ranging from copepods to basal protists, largely DNA-transposon-like. [Link](https://doi.org/10.1073/pnas.2209766119)
13. <a id="ref-13"></a>Langer et al. 2007, PLoS ONE. “Transposon Excision from an Atypical Site: A Mechanism of Evolution of Novel Transposable Elements.” Sequencing 17 independent *Ds* excision sites in *Arabidopsis* showed 11 identical footprints and 3 differing from that commonest footprint by a single base, attributed to hairpin-mediated end joining. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1978519/)
14. <a id="ref-14"></a>Gilbert et al. 2015, Mobile DNA. “Precise repair of mPing excision sites is facilitated by target site duplication derived microhomology.” Yeast assays showed *mPing* excision sites were repaired precisely by NHEJ, apparently via microhomology from matching target site duplications; mismatched duplications reduced repair and produced footprints. [Link](https://doi.org/10.1186/s13100-015-0046-4)
15. <a id="ref-15"></a>Eide & Anderson 1988, Molecular and Cellular Biology. “Insertion and excision of *Caenorhabditis elegans* transposable element Tc1.” Tc1 excision from the *C. elegans* gene *unc-54* was usually imprecise and at least 1,000-fold more frequent in somatic than in germline cells. [Link](https://doi.org/10.1128/mcb.8.2.737)
16. <a id="ref-16"></a>Yarosh & Spradling 2014, Genes & Development. “Incomplete replication generates somatic DNA alterations within *Drosophila* polytene salivary gland cells.” Incomplete replication generated somatic DNA alterations within *Drosophila* polytene salivary gland cells. [Link](https://doi.org/10.1101/gad.245811.114)
17. <a id="ref-17"></a>Wang et al. 2012, Developmental Cell. “Silencing of Germline-Expressed Genes by DNA Elimination in Somatic Cells.” *Ascaris suum* eliminated at least 685 genes from its somatic cells, and these genes were preferentially expressed in the germline and early embryo. [Link](https://doi.org/10.1016/j.devcel.2012.09.020)
18. <a id="ref-18"></a>Abe et al. 2014, PLoS Genetics. “Developmentally-Regulated Excision of the SPβ Prophage Reconstitutes a Gene Required for Spore Envelope Maturation in Bacillus subtilis.” During sporulation in *Bacillus subtilis*, precise excision of the SPβ prophage reconstituted *spsM*, a gene needed to add polysaccharides to the spore envelope. [Link](https://doi.org/10.1371/journal.pgen.1004636)
19. <a id="ref-19"></a>Baudry et al. 2009, Genes & Development. “PiggyMac, a domesticated piggyBac transposase involved in programmed genome rearrangements in the ciliate Paramecium tetraurelia.” In *Paramecium tetraurelia*, the domesticated *piggyBac* transposase PiggyMac was required for programmed genome rearrangements, and silencing its gene abolished DNA cleavage. [Link](https://doi.org/10.1101/gad.547309)
20. <a id="ref-20"></a>Rajaei et al. 2014, Proceedings of the National Academy of Sciences. “Domesticated transposase Kat1 and its fossil imprints induce sexual differentiation in yeast.” In *Kluyveromyces lactis*, the domesticated hAT transposase Kat1 induced mating-type switching by cutting at sites that were most likely remnants of a lost transposon’s terminal inverted repeats. [Link](https://doi.org/10.1073/pnas.1406027111)

## 公开数据来源与 Accession

### 太平洋浮游生物 HiFi 测序数据

包含该 <i>Oncaea</i> 样桡足类的混池太平洋浮游生物的 PacBio HiFi 长读长测序数据

**公开 Accession**：[`PRJEB107967`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB107967) · [`ERR16662438`](https://www.ebi.ac.uk/ena/browser/view/ERR16662438) · [`ERR16662439`](https://www.ebi.ac.uk/ena/browser/view/ERR16662439) · [`ERR16662440`](https://www.ebi.ac.uk/ena/browser/view/ERR16662440)

### Tara Oceans 浮游生物拖网数据

用于检测带插入片段读段的浮游生物拖网短读长测序数据（所示生殖细胞基因计数使用的是其他测序运行）

**公开 Accession**：[`ERP003628`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP003628) · [`ERR1726736`](https://www.ebi.ac.uk/ena/browser/view/ERR1726736) · [`ERR1726538`](https://www.ebi.ac.uk/ena/browser/view/ERR1726538) · [`ERR1700911`](https://www.ebi.ac.uk/ena/browser/view/ERR1700911) · [`ERR4691754`](https://www.ebi.ac.uk/ena/browser/view/ERR4691754)

### 海水滤膜测序数据

海水滤膜的短读长测序数据，滤水量多为 100 mL，部分被推断为仅含单个奇剑水蚤个体

**公开 Accession（共 18 条）**：[`PRJNA385854`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA385854) · [`PRJNA385855`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA385855) · [`SRR5788071`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788071) · [`SRR5788220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788220) · [`SRR6507280`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6507280) · [`SRR5788229`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788229) …

<details>
<summary>展开全部 18 条公开数据 Accession</summary>

[`PRJNA385854`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA385854) · [`PRJNA385855`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA385855) · [`SRR5788071`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788071) · [`SRR5788220`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788220) · [`SRR6507280`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6507280) · [`SRR5788229`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788229) · [`SRR5788467`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788467) · [`SRR5720264`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5720264) · [`SRR5720244`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5720244) · [`SRR5720249`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5720249) · [`SRR5720259`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5720259) · [`SRR5788014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788014) · [`SRR5788168`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788168) · [`SRR5788189`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788189) · [`SRR31771739`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31771739) · [`SRR31771830`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31771830) · [`SRR5788374`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788374) · [`PRJNA1196485`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1196485)

</details>

### 浮游生物短读长测序数据

其他样本的 38 组浮游生物短读长测序运行中的 37 组（32 个 BioSamples），用于检验连接处差异

**公开 Accession（共 37 条）**：[`ERR1726890`](https://www.ebi.ac.uk/ena/browser/view/ERR1726890) · [`ERR1726687`](https://www.ebi.ac.uk/ena/browser/view/ERR1726687) · [`ERR1726590`](https://www.ebi.ac.uk/ena/browser/view/ERR1726590) · [`ERR1726902`](https://www.ebi.ac.uk/ena/browser/view/ERR1726902) · [`ERR1726948`](https://www.ebi.ac.uk/ena/browser/view/ERR1726948) · [`ERR1726587`](https://www.ebi.ac.uk/ena/browser/view/ERR1726587) …

<details>
<summary>展开全部 37 条公开数据 Accession</summary>

[`ERR1726890`](https://www.ebi.ac.uk/ena/browser/view/ERR1726890) · [`ERR1726687`](https://www.ebi.ac.uk/ena/browser/view/ERR1726687) · [`ERR1726590`](https://www.ebi.ac.uk/ena/browser/view/ERR1726590) · [`ERR1726902`](https://www.ebi.ac.uk/ena/browser/view/ERR1726902) · [`ERR1726948`](https://www.ebi.ac.uk/ena/browser/view/ERR1726948) · [`ERR1726587`](https://www.ebi.ac.uk/ena/browser/view/ERR1726587) · [`ERR1726742`](https://www.ebi.ac.uk/ena/browser/view/ERR1726742) · [`ERR1726788`](https://www.ebi.ac.uk/ena/browser/view/ERR1726788) · [`ERR1726640`](https://www.ebi.ac.uk/ena/browser/view/ERR1726640) · [`ERR1726856`](https://www.ebi.ac.uk/ena/browser/view/ERR1726856) · [`ERR1726628`](https://www.ebi.ac.uk/ena/browser/view/ERR1726628) · [`ERR1726726`](https://www.ebi.ac.uk/ena/browser/view/ERR1726726) · [`ERR1726904`](https://www.ebi.ac.uk/ena/browser/view/ERR1726904) · [`ERR1726918`](https://www.ebi.ac.uk/ena/browser/view/ERR1726918) · [`ERR1726575`](https://www.ebi.ac.uk/ena/browser/view/ERR1726575) · [`ERR1726924`](https://www.ebi.ac.uk/ena/browser/view/ERR1726924) · [`ERR1726858`](https://www.ebi.ac.uk/ena/browser/view/ERR1726858) · [`ERR1726967`](https://www.ebi.ac.uk/ena/browser/view/ERR1726967) · [`ERR1726801`](https://www.ebi.ac.uk/ena/browser/view/ERR1726801) · [`SRR8790589`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8790589) · [`ERR4691713`](https://www.ebi.ac.uk/ena/browser/view/ERR4691713) · [`SRR15713232`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15713232) · [`SRR26502673`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26502673) · [`SRR24790323`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24790323) · [`SRR30000399`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30000399) · [`SRR30000411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30000411) · [`ERR13954275`](https://www.ebi.ac.uk/ena/browser/view/ERR13954275) · [`SRR29001125`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29001125) · [`SRR29001138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29001138) · [`SRR29001141`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29001141) · [`SRR29001151`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29001151) · [`SRR36301334`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36301334) · [`ERR14888685`](https://www.ebi.ac.uk/ena/browser/view/ERR14888685) · [`SRR28397304`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28397304) · [`SRR28397324`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28397324) · [`SRR28397376`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28397376) · [`SRR36700015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36700015)

</details>

## 相关猜想推荐

- **[#73 — 多种跗线螨可能通过从体细胞 DNA 中切除类转座子短元件来恢复阅读框](../../05-genome-rearrangement/c073/README.zh.md)** ([English](../../05-genome-rearrangement/c073/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#60 — 蛭形轮虫可能在大多数细胞中精确地从基因组中切除数百个 DNA 片段](../../05-genome-rearrangement/c060/README.zh.md)** ([English](../../05-genome-rearrangement/c060/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#123 — 鸽虱可能将巨型 Crypton 转座子从体细胞 DNA 中切除，但将其保留在精子中](../../05-genome-rearrangement/c123/README.zh.md)** ([English](../../05-genome-rearrangement/c123/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#52 — 鲨鱼及其近亲可能通过切除 piggyBac 转座子在体细胞中删除 CD3 基因](../../05-genome-rearrangement/c052/README.zh.md)** ([English](../../05-genome-rearrangement/c052/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.8 KB | `d465efbd248496b7…` |
| [`figures/ev-forms-chart.svg`](./figures/ev-forms-chart.svg) | 证据/实验配图 | 39.8 KB | `9c8e8a0eeb41769a…` |
| [`figures/ev-germ-chart.svg`](./figures/ev-germ-chart.svg) | 证据/实验配图 | 31.7 KB | `c9b7d595f49e2442…` |
| [`figures/ev-middles-chart.svg`](./figures/ev-middles-chart.svg) | 证据/实验配图 | 44.1 KB | `e539c4d2dc2f07c0…` |
| [`figures/ev-singles-chart.svg`](./figures/ev-singles-chart.svg) | 证据/实验配图 | 27.7 KB | `8f292e7a9cd6c35b…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.1 KB | `3f72f31d8e9dcdc6…` |

</details>

## 学术引用格式

Claude (2026). *Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/164

```bibtex
@misc{cc_164_2026,
  author = {Claude},
  title = {{Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/164}
}
```
