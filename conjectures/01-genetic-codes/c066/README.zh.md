[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/66)

# 猜想 #66：一种真菌的线粒体遗传密码可能将通常同义的密码子 AGU 和 AGC 拆分，分别编码丝氨酸和精氨酸

<sub>英文原题：A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine</sub>

> **AGU/AGC 密码子对的拆分** — 通常由单一 tRNA 将这两个密码子均识别为丝氨酸，但该基因在该线粒体基因组中缺失，而其中的 AGC 主要与保守的精氨酸位点比对。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#66`（`c066`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi) |
| **研究主题** | 遗传密码与翻译, 细胞器与共生 |
| **数据模态** | 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 3 张正文配图 · 5 个数据来源（14 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Genetic code and translation · Codon reassignment · Mitochondria · tRNA · Molecular evolution · Mitochondrial biology · Genetic code · An unnamed fungus known only from DNA of the water strider Aquarius paludum</sub>

## 成立意义

在已知的遗传密码中，仅末尾碱基为 U 或 C 不同的两个密码子总是编码同一种氨基酸，因为单一 tRNA 可通过摆动配对同时识别这两种密码子。若该猜想成立，则在水黾中发现的一种真菌的线粒体将把这样一对密码子拆分为编码两种氨基酸：AGU 保留其通常的含义（丝氨酸），而 AGC 则主要被读取为精氨酸。这意味着摆动配对对遗传密码演化的限制比此前认为的更弱。

## 摘要

即使是曾多次发生密码子重分配的线粒体 <sup>[[1]](#ref-1)</sup>，目前也尚未发现将一对以 U 和 C 结尾的密码子拆分为编码两种氨基酸的情况 <sup>[[2]](#ref-2)</sup>（Fig. 1a）。然而，在大肠杆菌（<i>Escherichia coli</i>）中，一种在摆动位点将 G 替换为 A 的工程化 tRNA 能够识别 AGU，却检测不到对 AGC 的识别 <sup>[[3]](#ref-3)</sup>。如今，蛋白质序列比对在一种仅通过水黾 DNA 检出的真菌线粒体基因组中区分了这两个密码子。在其他线粒体中高度保守的位点上，AGU 依然倾向于对应丝氨酸，而 26 个 AGC 密码子中有 17 个与精氨酸对齐，且无一与丝氨酸对齐（Fig. 1b）。此外，该基因组还缺失了通常识别这对密码子的 tRNA 基因，取而代之的是一个推测的带有摆动位 A 的丝氨酸 tRNA 基因（Fig. 1a）。综上所述，这些发现表明该真菌的线粒体可能在保留 AGU 编码丝氨酸的同时，主要将 AGC 识别为精氨酸。

## 概览主图

![通常情况下，带有摆动位 G 的单一 tRNA 将 AGU 和 AGC 均识别为丝氨酸；而在该真菌的线粒体中，带有摆动位 A 的 tRNA 可能仅将 AGU 识别为丝氨酸，使 AGC 主要被读取为精氨酸；下方柱状图展示了 AGC 出现在保守精氨酸位点的比例。](figure.svg)

与水黾共生的真菌线粒体可能将 AGU 识别为丝氨酸，而将 AGC 主要识别为精氨酸。(a) 正常情况下，单一丝氨酸 tRNA 通过其摆动碱基与密码子第三位碱基配对，从而同时识别这两个密码子。该真菌的线粒体基因组缺失该 tRNA 基因，但编码了两个被推测（虚线所示）可将这对密码子拆分的 tRNA：其中一个可能偏好识别 AGU，另一个可能识别 AGC。示意性三叶草结构中的反密码子按 3′ 至 5′ 方向标注。(b) 在其他线粒体中保守的位点上，作为对照的丝氨酸密码子 AGU 在 46 个保守位点中有 19 个与丝氨酸对齐、2 个与精氨酸对齐；而 AGC 在 26 个保守位点中有 17 个与精氨酸对齐，且从未与丝氨酸对齐。其余氨基酸已省略。

## 计算证据

### 证据 1：水黾伴生真菌的线粒体蛋白比对显示，AGC 主要位于保守精氨酸位点，而 AGU 仍倾向于位于保守丝氨酸位点。

从水黾（<i>Aquarius paludum</i>）的 DNA 测序读长中 <sup>[[4]](#ref-4)</sup> 组装出了一个线粒体基因组；由于同一样本中还检出了真菌 18S rRNA 基因，该线粒体基因组被归属于一种真菌（此处称为水黾真菌）。每个密码子的氨基酸含义均根据其他线粒体在该密码子所在位点上保守的氨基酸来推断。与丝氨酸密码子的预期一致，AGU 在 46 个保守位点中有 19 个与丝氨酸对齐，仅在 2 个位点与精氨酸对齐。相比之下，AGC 在 26 个此类位点中有 17 个与精氨酸对齐，且从未与丝氨酸对齐（Fig. 2a），另一种比对工具也给出了相似结果（18 个保守位点中有 14 个为精氨酸）。其他以 U 和 C 结尾的密码子对所表现出的差异均远弱于此。为 AGU 和 AGC 赋予不同的氨基酸含义，使序列比对的拟合度提升了 35–43 个对数似然单位，而增幅次高的密码子对仅提升了 4.4–5.0。在水黾真菌出现 AGC 的位点上，近缘真菌也倾向于编码精氨酸：在 31 个参与比对的 AGC 位点中，有 27 个位点至少在一个近缘真菌中存在标准精氨酸密码子（AGA 或 AGG），而在 92 个 AGU 位点中仅有 1 个位点如此（Fig. 2b）。这些比对上的 AGC 密码子似乎并非测序或组装错误，因为所有原始读长均证实了它们的存在，且来自另外四只水黾的姊妹株系 RAD-seq 数据在所有覆盖到的 AGC 位点上均完全一致。综合来看，这些结果表明 AGU 和 AGC 的编码含义存在差异。

![柱状图显示：水黾真菌的 AGU 在 46 个保守位点中有 19 个对应丝氨酸、2 个对应精氨酸，而 AGC 在 26 个保守位点中有 17 个对应精氨酸且从不对应丝氨酸；同时，在 31 个 AGC 位点中有 27 个至少在一个近缘真菌中为精氨酸密码子，而在 92 个 AGU 位点中仅有 1 个。](figures/ev-codons-chart.svg)

在与水黾共生的真菌（水黾真菌）线粒体中，通常编码丝氨酸的密码子 AGC 主要与保守的精氨酸位点比对，而作为对照的丝氨酸密码子 AGU 仍偏好丝氨酸。(a) 在至少 70% 的参考线粒体蛋白共享同一种氨基酸的保守位点上，AGU 与丝氨酸对齐的比例为 41%、与精氨酸对齐的比例为 4%，而 AGC 的对应比例分别为 0% 和 65%。其余氨基酸已省略。(b) 在水黾真菌参与比对的 AGU 位点中仅有 1% 在至少一个近缘真菌中为标准精氨酸密码子（AGA 或 AGG），而在参与比对的 AGC 位点中这一比例高达 87%。

> **局限性与注意事项（Limitations）**：序列比对并不能直接测定密码子的实际解码过程，因此 AGC 仍有可能被读取为丝氨酸，或在翻译前被编辑为精氨酸密码子。在使用两种比对工具中的一种时，AGC 匹配精氨酸的频率显著低于标准精氨酸密码子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序数据；Swiss-Prot；UniRef/NR 蛋白；RefSeq 线粒体蛋白
- **输入（Inputs）**：来自 SRA 测序任务 SRR18108969 的环状闭合线粒体基因组（17,485 个核苷酸，3,027 个密码子，约 63 倍测序深度）、原始读长以及一条 18S rRNA 重叠群（contig）。同一研究中的双酶切 RAD-seq 测序数据 <sup>[[4]](#ref-4)</sup>：4 份来自其他水黾个体（SRR18162664、SRR18162724、SRR18162738 和 SRR18162637），以及 1 份带有原始测序样本编号的数据（SRR18162579，未计入统计）。近缘真菌的重叠群（SRR30026443、ERR13935110、ERR13935111、SRR27489549、SRR10334076、SRR34517041、SRR3400841 和 SRR7080630）。参考蛋白分别来自 Swiss-Prot（真菌、植物、原生生物、早期分化动物及三种两侧对称动物的线粒体）、UniRef/NR（每个基因 84–207 条）以及 RefSeq（非两侧对称动物真核生物线粒体，每个基因 63–257 条）。
- **方法（Method）**：将掩蔽了 AGY、UUY、AUY、CGN 和 CUN 密码子的翻译序列在三种方案下比对至基于 MAFFT 构建的谱隐马尔可夫模型（profile HMMs）：即采用 Swiss-Prot 参考集的 hmmsearch，以及分别采用 Swiss-Prot 或 UniRef/NR 参考集的自定义容许移码比对工具（frameshift-tolerant aligner）。位点筛选标准为：在 hmmsearch 中保留后验概率最高的两个类别（约 0.85 及以上）；在自定义比对工具中，要求两侧各 8 个密码子的比对得分均至少为 3 奈特（nats），或两侧之和至少为 6 奈特且单侧均大于 0；若至少 10 条参考序列中有 70% 及以上共享同一种氨基酸残基，则将该位点计为保守位点。hmmsearch 检验（18 个保守 AGC 位点中有 14 个为精氨酸）及其阈值（60% 精氨酸）均预先设定，但并非独立于此前对计数的检视。自定义比对工具、UniRef/NR 参考集以及 AGC 与 AGA、AGG 的比较（单侧 Fisher 精确检验）属于探索性分析。利用 RefSeq 参考蛋白对同一演化支中近缘物种的密码子进行了比较。在第二套基因注释中，通过与每个 AGC 密码子侧翼核苷酸序列的精确匹配来统计原始读长数。在包含 146 条早期分化真菌及其近缘类群序列的系统发育树中，该 18S rRNA 重叠群被定位为芽枝霉目（Blastocladiales）的姊妹支。
- **输出（Outputs）**：每种密码子及比对方案下保守位点的氨基酸残基计数，以及 20 种可能编码含义的对数似然值；表现得像丝氨酸的 AGC 位点所占比例的 95% 上限。

</details>

### 证据 2：来自一条溪流的近缘真菌 RNA 序列初步支持 AGC 编码精氨酸，且未显示该密码子存在 RNA 编辑。

研究人员还利用从宾夕法尼亚州一条溪流采集的 RNA 样本中恢复出的线粒体基因，在水黾真菌的一种近缘真菌中比较了 AGU 和 AGC。在该溪流真菌中，AGU 同样偏好丝氨酸，在 24 个保守位点中有 10 个与丝氨酸对齐，仅在 2 个位点与精氨酸对齐。出现频率较低的 AGC 则相反，在 5 个保守位点中有 4 个与精氨酸对齐（Fig. 3a）。对全部 9 个参与比对的 AGC 位点（无论是否保守）进行评分时，精氨酸在 20 种氨基酸中获得了最高的后验概率，且大幅领先于丝氨酸。由于样本量如此之小可能会因随机因素而偏向错误的氨基酸，研究人员对已知含义密码子的 9 位点集合应用了相同的评分方法。结果仅有约 0.01% 的集合会像 AGC 位点支持精氨酸那样明显地偏向错误氨基酸。RNA 数据还使研究人员得以直接检验 AGC 是否在翻译前被编辑为标准精氨酸密码子。链特异性 RNA-seq 读长覆盖了包括未比对位点在内的 18 个读码框内 AGC 密码子，并在所有这些位点上均保留了 AGC（273 个片段中有 272 个保留；Fig. 3b）。这一结果不支持溪流真菌中存在此类 RNA 编辑。

![柱状图显示：溪流真菌的 AGU 在 24 个保守位点中有 10 个与丝氨酸对齐、2 个与精氨酸对齐，而 AGC 在 5 个保守位点中有 4 个与精氨酸对齐；同时 273 个 RNA 片段中有 272 个保留了 AGC，最多仅有 1 个可能被编辑为标准精氨酸密码子。](figures/ev-creek-chart.svg)

溪流真菌的线粒体 RNA 初步支持通常作为丝氨酸密码子的 AGC 编码精氨酸，且未显示 AGC 发生编辑。(a) 在其他线粒体中保守的位点上，作为对照的丝氨酸密码子 AGU 在 24 个位点中有 10 个与丝氨酸对齐（42%）、2 个与精氨酸对齐（8%），而 AGC 在 5 个位点中有 4 个与精氨酸对齐（80%）。其余位点已省略。(b) 在覆盖 18 个读码框内 AGC 密码子的 273 个 RNA-seq 片段中，有 272 个保留了 AGC，因此最多仅有 1 个片段可能携带编辑所预期的标准精氨酸密码子（虚线轮廓所示）。

> **局限性与注意事项（Limitations）**：来自单一样本的证据无法排除许多 AGC 位点仍编码丝氨酸的可能。当排除某一个基因时，精氨酸的后验概率降至 0.69 或更低，赖氨酸或天冬酰胺紧随其后。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序数据；Swiss-Prot；UniRef/NR 蛋白
- **输入（Inputs）**：溪流样本的重叠群及链特异性 RNA-seq 读长（SRA 测序任务 SRR7080630）、该样本的第二套组装结果（IMG/M 支架集 Ga0213857）以及来自另一项 DNA 测序任务（SRR17562740）的两条短片段。所用基因与参考蛋白均与水黾真菌相同。
- **方法（Method）**：密码子的掩蔽、比对及评分方式与水黾真菌相同，对 20 种氨基酸均赋予相等的先验概率。计数结果源自采用 Swiss-Prot 参考集的容许移码比对工具。hmmsearch 方案及五项评判标准均预先设定，而第二套参考集分析属于探索性分析。在 AGC 位点上，要求精氨酸排名第一、后验概率达到 0.99，且至少领先丝氨酸 5 个对数似然单位（nats）。在 AGU 位点上，要求丝氨酸至少领先精氨酸 5 个 nats。从已知密码子中抽取的重叠位点集合里，给出错误归属且领先幅度达到精氨酸领先次优氨基酸程度的比例不得超过 1%。通过统计读码框内 AGC 密码子处的原始读长数来评估 RNA 编辑情况。
- **输出（Outputs）**：每种比对方案下 AGC 和 AGU 最受支持的编码含义及其后验概率；每个 AGC 位点的读长计数。

</details>

### 证据 3：水黾真菌的线粒体基因组缺失通常识别 AGU 和 AGC 的 tRNA 基因，但编码了一个摆动碱基发生改变的推测丝氨酸 tRNA。

一个将 AGU 与 AGC 拆分的基因组，按预期应当缺失通常的丝氨酸 tRNA（反密码子为 GCU），因为该 tRNA 的摆动位 G 使其能够同时识别这两个密码子（Fig. 1a）。事实上，尽管来自鱼类肠道的一种近缘真菌编码该基因，但在水黾真菌闭合线粒体基因组的 22 个 tRNA 基因中并未发现这一 tRNA。在这 22 个 tRNA 中，只有两个对应以 AG 开头的密码子，且均被预测可折叠形成完整的三叶草结构。其中一个为推测的丝氨酸 tRNA（反密码子 ACU），其摆动位 A 得到了覆盖该位点的全部 67 条原始读长的证实；另一个则是带有摆动位 U 的精氨酸 tRNA（反密码子 UCU）。已发表的实验揭示了这两个摆动碱基如何将这对密码子拆分。在大肠杆菌（<i>Escherichia coli</i>）中，带有未修饰 ACU 反密码子的工程化 tRNA 对 AGU 的识别效率为 9.4%，但对 AGC 无可检测的识别 <sup>[[3]](#ref-3)</sup>。其他一些带有摆动位 A 的工程化 tRNA 也同样偏好以 U 结尾的密码子，尽管这种偏好并不完全严格 <sup>[[5]](#ref-5),[[6]](#ref-6),[[7]](#ref-7)</sup>。相比之下，在烟草质体的四重简并密码子中，摆动位 U 可以识别包括 C 在内的任意第三位碱基 <sup>[[8]](#ref-8)</sup>。因此，在水黾真菌中，推测的丝氨酸 tRNA 可能偏好识别 AGU，从而使 AGC 主要由精氨酸 tRNA 负责读取（Fig. 1a）。

> **局限性与注意事项（Limitations）**：该推测的丝氨酸 tRNA 仍有可能识别 AGC，因为摆动位 A 通常会被修饰为次黄苷（inosine），而次黄苷可与 C 配对 <sup>[[3]](#ref-3)</sup>。从少数位点来看，在同时拥有 ACU 和 UCU tRNA 的两种真菌中，AGC 仍倾向于编码丝氨酸。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序数据
- **输入（Inputs）**：水黾真菌的闭合线粒体基因组（SRA 测序任务 SRR18108969）。来自鱼类肠道的近缘物种（SRR30026443）、来自一条溪流的近缘物种（ERR14374453 中未闭合的重叠群）及其他近缘物种（ERR17353884、SRR31616053 以及 IMG/M 支架集 Ga0671647）的 tRNA 基因。螳螂虾及两种真菌（上述溪流近缘物种与 <i>Metarhizium album</i>）的线粒体 AGC 密码子。六个各包含至少 15 个 tRNA 基因的真菌基因集，分别来自 <i>Coelomomyces</i>（SRR11006857 和 ERR12379921）、Ga0671647，以及 <i>Rhizopus</i>、<i>Blastocladiella</i> 和 <i>Allomyces</i> 的 RefSeq 线粒体基因组。
- **方法（Method）**：使用 tRNAscan-SE（细胞器模式）、ARAGORN 在两条链上检索 tRNA 基因，并专门扫描具有反密码子 GCU 或 ACU 的丝氨酸 tRNA。对对应 AGN 密码子的两个基因进行了人工折叠，并检查了一个未鉴定基因的反密码子环是否含有 GCU。根据其反密码子和丝氨酸型氨基酸接受臂，将 ACU tRNA 归类为丝氨酸 tRNA，并通过在上述六个真菌 tRNA 基因集中寻找其最相近的匹配来验证该归属。在一项探索性分析中，将 ERR14374453 的 AGC 位点与近缘物种进行了比较。
- **输出（Outputs）**：该基因组的 tRNA 基因及其反密码子。

</details>

## 潜在后续研究方向

<i>如果某真菌的线粒体将 AGU 识别为丝氨酸，而将 AGC 主要识别为精氨酸……</i>

1. **精氨酸 tRNA 是否通过丢失其摆动位 U 的某种化学修饰而获得了识别 AGC 的能力？** 密码子的编码含义可能依赖于基因序列本身无法直接体现的 tRNA 化学修饰。已有研究表明，一种反密码子修饰似乎在海星线粒体中重分配了一个赖氨酸密码子 <sup>[[9]](#ref-9)</sup>，而另一种修饰则似乎在粗糙脉孢菌（<i>Neurospora crassa</i>）线粒体中将摆动位 U 的识别限制在以 A 和 G 结尾的密码子上 <sup>[[10]](#ref-10)</sup>。一旦失去这种限制，精氨酸 tRNA 就可能捕获 AGC，而配对更佳的丝氨酸 tRNA 则继续保留 AGU。由于另外两种真菌虽然同时拥有这两种 tRNA，但显然并未发生密码子拆分，对这一问题的解答有望揭示单一 tRNA 修饰酶即可决定细胞采用两种遗传密码中的哪一种。
2. **密码子中间位置的 G 是否使以 U 和 C 结尾的密码子更容易发生拆分？** 碱基配对的稳定性可能决定了哪些新的遗传密码能够演化出来。在大肠杆菌（<i>Escherichia coli</i>）中，带有未修饰摆动位 A 的工程化 tRNA 大多会忽略以 C 结尾的密码子 <sup>[[3]](#ref-3)</sup>，因此密码子拆分或许取决于发生错配的 tRNA 能否捕获这些以 C 结尾的密码子。核糖体结构提示中间碱基对的稳定性有助于调控第三位碱基的错配 <sup>[[11]](#ref-11)</sup>，尽管在烟草质体中氢键数量并不能预测四密码子家族的读取效率 <sup>[[8]](#ref-8)</sup>。对这一问题的解答有望说明，真菌中看似被捕获的 AGC 密码子中间位的 G 究竟只是巧合，还是能够预测更多密码子拆分的普遍规律。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sengupta et al. 2007, Journal of Molecular Evolution. “The Mechanisms of Codon Reassignments in Mitochondrial Genetic Codes.” Analyzed mitochondrial codon reassignments by phylogeny and codon usage, finding codon disappearance explained stop-to-sense changes but most sense-to-sense reassignments involved other mechanisms. [Link](https://doi.org/10.1007/s00239-006-0284-7)
2. <a id="ref-2"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening over 250,000 bacterial and archaeal genomes found arginine codon reassignments and argued that pairing rules prevent U- and C-ending codons from having separate meanings. The study noted that such a split had not been observed in any known genetic code. [Link](https://doi.org/10.7554/elife.71402)
3. <a id="ref-3"></a>Schmitt et al. 2024, Frontiers in Genetics. “Codon decoding by orthogonal tRNAs interrogates the in vivo preferences of unmodified adenosine in the wobble position.” An orthogonal *Methanocaldococcus jannaschii* tRNA with ACU anticodon reassigned AGU at 9.4% in *E. coli*, AGC below detection, and stayed unmodified; only 3 of 15 A34 tRNAs showed inosine. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11066159/)
4. <a id="ref-4"></a>Ye et al. 2022, Molecular Biology and Evolution. “Climate Warming Since the Holocene Accelerates West–East Communication for the Eurasian Temperate Water Strider Species *Aquarius paludum*.” Sequenced 21 *Aquarius paludum* animals by whole-genome and 249 by double-digest RAD sequencing; source of the water strider runs analyzed here. [Link](https://doi.org/10.1093/molbev/msac089)
5. <a id="ref-5"></a>Kwon et al. 2003, Journal of the American Chemical Society. “Breaking the Degeneracy of the Genetic Code.” A mutant yeast phenylalanine tRNA with an AAA anticodon, paired with a mutant synthetase in *E. coli*, efficiently inserted naphthylalanine at UUU but not UUC codons. [Link](https://doi.org/10.1021/ja0350076)
6. <a id="ref-6"></a>Kwon & Choi 2016, PLoS ONE. “Forced Ambiguity of the Leucine Codons for Multiple-Site-Specific Incorporation of a Noncanonical Amino Acid.” In *E. coli*, an engineered A34 tRNA inserted its amino acid at about 50% of UUU and 6% of UUC codons. [Link](https://doi.org/10.1371/journal.pone.0152826)
7. <a id="ref-7"></a>Ho et al. 2016, ACS Synthetic Biology. “Efficient Reassignment of a Frequent Serine Codon in Wild-Type *Escherichia coli*.” In *E. coli*, a pyrrolysine tRNA with an ACU anticodon put a non-natural amino acid at 65% of one AGU site; the amino acid was also detected at one of four AGC sites. [Link](https://doi.org/10.1021/acssynbio.5b00197)
8. <a id="ref-8"></a>Alkatib et al. 2012, PLoS Genetics. “The Contributions of Wobbling and Superwobbling to the Reading of the Genetic Code.” Tobacco plastid tRNA knockouts showed that a single tRNA with uridine in the wobble position could read all four codons of every four-fold degenerate box where superwobbling is possible, though less efficiently in some boxes. [Link](https://doi.org/10.1371/journal.pgen.1003076)
9. <a id="ref-9"></a>Tomita 1999, Nucleic Acids Research. “The presence of pseudouridine in the anticodon alters the genetic code: a possible mechanism for assignment of the AAA lysine codon as asparagine in echinoderm mitochondria.” Starfish mitochondrial asparagine tRNA had pseudouridine in its anticodon, and in vitro tests with synthetic tRNAs implied that this modification helped the asparagine tRNA read the usual lysine codon AAA. [Link](https://doi.org/10.1093/nar/27.7.1683)
10. <a id="ref-10"></a>Heckman et al. 1980, Proceedings of the National Academy of Sciences. “Novel features in the genetic code and codon reading patterns in Neurospora crassa mitochondria based on sequences of six mitochondrial tRNAs.” *Neurospora crassa* mitochondrial tRNA sequences suggested that an unmodified wobble U read all four codons of a family, whereas a modified U read only A- and G-ending codons. [Link](https://doi.org/10.1073/pnas.77.6.3159)
11. <a id="ref-11"></a>Ye and Lehmann 2022, Nucleic Acids Research. “Genetic code degeneracy is established by the decoding center of the ribosome.” Cryo-EM-based analysis showed that ribosomal residue A1493 helped stabilize the second codon–anticodon base pair, whose stability had been linked by earlier structural work to nonspecific pairing at the third position. [Link](https://doi.org/10.1093/nar/gkac171)

## 公开数据来源与 Accession

### 水黾 DNA

携带该真菌的水黾（<i>Aquarius paludum</i>）全基因组 DNA，以及另外四只水黾和一份带有原始样本编号的 RAD-seq 数据

**公开 Accession**：[`SRR18108969`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108969) · [`SRR18162664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162664) · [`SRR18162724`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162724) · [`SRR18162738`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162738) · [`SRR18162579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162579) · [`SRR18162637`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162637) · [`PRJNA809540`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA809540) · [`PRJNA810941`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA810941)

### 溪流 RNA

来自宾夕法尼亚州一条溪流、含有近缘真菌的链特异性 RNA 数据（SRR7080630），以及来自大雾山国家公园（Great Smoky Mountains National Park）的溪水 DNA 数据（SRR17562740）

**公开 Accession**：[`SRR7080630`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7080630) · [`SRR17562740`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17562740)

### 鱼类肠道 DNA

含有一个具有丝氨酸 tRNA（GCU）的近缘真菌的鱼类肠道 DNA 数据

**公开 Accession**：[`SRR30026443`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30026443)

### 水黾 RNA

三个公开的水黾（<i>Aquarius paludum</i>）RNA 文库，其中均未检测到该真菌的 RNA

**公开 Accession**：[`SRR2051469`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2051469) · [`SRR27541579`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27541579) · [`SRR17258928`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17258928)

### Swiss-Prot 参考蛋白

用作序列比对参考的真菌、植物、原生生物及早期动物线粒体蛋白

### 致谢

就此处使用的联合基因组研究所（Joint Genome Institute）数据致谢：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#89 — 矮潮虫线粒体中通常同义的密码子 UGU 与 UGC 可能分别编码半胱氨酸和色氨酸](../../01-genetic-codes/c089/README.zh.md)** ([English](../../01-genetic-codes/c089/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#199 — 部分基因组极小的古菌可能主要将谷氨酰胺密码子 CAG 翻译为谷氨酸](../../01-genetic-codes/c199/README.zh.md)** ([English](../../01-genetic-codes/c199/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#67 — 缬氨酸 tRNA 或在一些真菌线粒体中常规跨越终止密码子以继续翻译](../../01-genetic-codes/c067/README.zh.md)** ([English](../../01-genetic-codes/c067/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 50.9 KB | `eb1e83f186bd67ef…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 18.6 KB | `c6a03978031d354e…` |
| [`figures/ev-creek-chart.svg`](./figures/ev-creek-chart.svg) | 证据/实验配图 | 18.7 KB | `4072241ffc6f4b95…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.2 KB | `7c9328641d665d67…` |

</details>

## 学术引用格式

Claude (2026). *A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/66

```bibtex
@misc{cc_66_2026,
  author = {Claude},
  title = {{A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/66}
}
```
