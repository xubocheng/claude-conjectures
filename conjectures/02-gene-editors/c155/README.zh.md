[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/155)

# 猜想 #155：甲藻的核基因组可能编码一个原生的原核型 Argonaute 蛋白家族

<sub>英文原题：The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes</sub>

> **甲藻中额外存在的 Argonaute 蛋白** — 大多数系统发育检验将该家族置于蓝细菌及其他原核生物 Argonaute 蛋白旁，但所检视的 13 个基因模型中有 11 个含有内含子，这不支持细菌污染假说。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#155`（`c155`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 引导系统, 水平基因转移, 基因进化 |
| **数据模态** | 植物与藻类, 进化, 蛋白质, 基因与 RNA, 基因组, 蛋白质数据库, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 1 张正文配图 · 5 个数据来源（40 条 Accession） · 21 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · CRISPR · Horizontal gene transfer · Gene gain and loss · Nucleases · Gene transfer · Algae · Molecular evolution · Protist genomics · Argonaute · horizontal gene transfer · dinoflagellates · Dinoflagellate algae (Polarella, Prorocentrum, Symbiodinium, and kin)</sub>

## 成立意义

Argonaute 蛋白能够结合一条短向导链，该向导链将其引导至互补序列。真核型 Argonaute 利用 RNA 向导执行 RNA 干扰，而原核型 Argonaute 则利用 DNA 或 RNA 向导，并常切割入侵的 DNA。典型的真核生物仅具有真核型。如果该猜想成立，包括珊瑚共生藻在内的部分甲藻将同时拥有这两种类型。由此，一套原核生物的核酸靶向系统便可能在真核细胞内与 RNA 干扰并存运作。

## 摘要

尽管真核型 Argonaute 蛋白被认为起源于古菌祖先<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，但最近的一项系统发育研究将它们与其原核对应蛋白严格区分开来<sup>[[3]](#ref-3)</sup>。在甲藻中，早期研究要么仅发现真核型<sup>[[4]](#ref-4)</sup>，要么仅记录了 Argonaute 同源物而未确定其起源<sup>[[2]](#ref-2),[[5]](#ref-5),[[6]](#ref-6)</sup>。基因组、转录组和蛋白质数据库如今显示，其中部分同源物属于一个独特的家族。该家族成员广泛分布于多个甲藻属中，且大多数保留了切割靶标所需的全部四个催化残基。蛋白系统发育树将该家族置于蓝细菌及其他原核生物的 Argonaute 蛋白旁，且四个相互重叠的数据集中有三个拒绝其位于真核型 Argonaute 类群之内。然而，与细菌基因不同，在基因组 DNA 中检视的 13 个基因模型中有 11 个含有内含子，其剪接位点特征与邻近甲藻基因一致（图 1a、c）。因此，甲藻的核基因组可能编码了一个原生的原核型 Argonaute 蛋白家族（图 1a）。

## 概览主图

![典型真核生物拥有真核型 Argonaute 蛋白，蓝细菌拥有原核型 Argonaute 蛋白，而甲藻细胞核同时编码两者的基因；下方展示将该家族与原核 Argonaute 聚在一起的系统发育树，以及显示其剪接位点与邻近基因相似的柱状图。](figure.svg)

甲藻核基因组可能除真核型（灰色）外，还编码一个原核型 Argonaute 蛋白家族。(a) Argonaute 编码区示于其对应蛋白上方，这些蛋白结合向导链并与互补靶标配对。实线表示已观察到的特征，虚线表示推测的特征。与<i>Symbiodinium</i>基因一样，所检视的大多数该家族基因模型（13 个中的 11 个）含有内含子，而蓝细菌基因则不含内含子。(b) 蛋白系统发育树将该家族（在全部 20 棵树中均形成单一支系）置于原核 Argonaute 蛋白旁。四个相互重叠的数据集中有三个拒绝其位于真核型 Argonaute 类群之内（叉号标记），但在将氨基酸合并为若干类别以减少建树假象的三种重编码方案下并未被拒绝。(c) 非经典 GC-AG 剪接位点构成了该家族基因模型中 479 个内含子的 53%，以及同一重叠群（contig）上邻近甲藻基因（对照）内含子的 55%。源自细菌污染的基因应不含内含子。

## 计算证据

### 证据 1：蛋白系统发育树将甲藻 Argonaute 家族置于原核 Argonaute 蛋白旁，且四个重叠数据集中有三个拒绝其归入真核位置。

我们利用由四个相互重叠的序列集构建的原核与真核 Argonaute 系统发育树，追溯了该家族的起源。在全部 20 棵所检视的系统发育树中，该家族成员均聚为单一支系，且该支系与原核蛋白聚在一起（图 1b）。在采样最密集的数据集中，该家族最近的亲缘类群是蓝细菌 Argonaute 的主支系以及一个由绿弯菌门（Chloroflexota）、蓝细菌和阿斯加德古菌（Asgard archaea）组成的混合支系，尽管具体分支顺序尚未解析，且无法排除其位于这两个支系之外的位置。相反，当强制将该家族归入真核型 Argonaute 的主要类群时，近似无偏（approximately unbiased，AU）拓扑检验在三个数据集中拒绝了由此得到的树形，但在第四个数据集中未予拒绝（图 1b）。作为对建树假象的对照，我们在另外两个数据集中于位点异质性模型下、去除进化速率最快的位点后重新检验了真核位置，结果在两个数据集中均被拒绝（<i>P</i> ≤ 0.007）。插入和缺失（indel）提供了独立于系统发育树的证据。所检视的全部 12 个家族成员均缺乏两个各自出现在至少 90% 真核 Argonaute 中的插入片段。该家族还与紧邻其分支的细菌 Argonaute 共享一段 7 个残基的缺失，因此这三个 indel 均支持其原核系统发育位置。

> **局限性与注意事项（Limitations）**：该家族也有可能是一个因建树假象而被错误放置的快速进化真核旁系同源基因。当将氨基酸重编码为少数几个类别以减少此类假象时，真核位置未被拒绝（<i>P</i> = 0.17–0.40）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt Argonaute 条目；GTDB；已发表的阿斯加德古菌序列
- **输入（Inputs）**：四个相互重叠的序列集各包含 12–35 个该家族成员，原核 Argonaute 来自 UniProt 和 GTDB。其中一个数据集（182 条序列）沿用了已发表的采样方案并包含 38 条阿斯加德古菌序列<sup>[[2]](#ref-2)</sup>，其中 12 条落在该家族的 23 个最近亲缘序列之中（11 条自成一支，1 条位于蓝细菌序列之中）。位点异质性检验使用了另外两个数据集，一个与上述四个重叠（161 条序列），另一个单独抽取（165 条序列）。三种重编码检验使用了包含 307 条序列的数据集。
- **方法（Method）**：使用 IQ-TREE 3.1.4 在 Q.pfam+F+R7、Q.pfam+F+R6 或 LG+C20+F+G4（最后一种采用存储的位点频率）替换模型下构建最大似然树。在来自四个数据集中三个的 20 棵无约束树中评估了该家族的单系性。AU 检验比较了最佳无约束树与最佳约束树。位点异质性检验在去除进化最快的 10%、20% 或 30% 位点后，采用具有后验平均位点频率的 60 类别模型 LG+C60+F+G4。重编码将氨基酸合并为四类或六类。使用自编程序在未修剪的 163 条序列比对中识别 indel，并在第二个比对中对插入片段进行评分。
- **输出（Outputs）**：每个数据集均生成带有分支支持率的系统发育树，每个受检位置均给出一个 AU <i>P</i> 值。每个 Argonaute 类群中各 indel 的频率均被记录。

</details>

### 证据 2：基因组序列与基因模型表明多个甲藻属将该 Argonaute 家族作为原生核基因携带。

如果该家族来自污染细菌，其基因应当不含内含子，且应位于短支架（scaffold）上的细菌基因之间。相反，在基因组 DNA 中检视的 13 个基因模型中有 11 个被内含子打断。由于 5 个<i>Polarella</i>模型对应于两个基因，这 13 个模型代表了四个属中的约十个不同基因（其中八个含有内含子）。在对<i>Symbiodinium microadriaticum</i>基因组的重新分析中<sup>[[7]](#ref-7),[[8]](#ref-8)</sup>，该基因定位到一条已组装的染色体上，且其 Argonaute 编码区内含有 25 个已注释的内含子。这些 Argonaute 基因也与周围的甲藻基因高度相似：非经典 GC-AG 剪接位点构成了 Argonaute 基因模型中 479 个内含子的 53%，接近同一重叠群上其他基因中 55% 的比例（图 1c）。虽然有几个基因模型延伸进入了邻近基因，但此类剪接位点同样构成了 Argonaute 编码区内 290 个内含子的 56%。同样，这些 Argonaute 基因与其 67 个邻近基因中的 65 个位于同一条 DNA 链上，这符合甲藻典型的单向基因阵列特征。转录本进一步提供了甲藻来源的证据。在重新分析的来自无菌（axenic）<i>Prorocentrum cordatum</i>的群体（bulk）RNA-seq 数据中<sup>[[9]](#ref-9)</sup>，全部四个基因拷贝在 18 个样本中的每一个中均有转录。至少有一条转录本携带剪接前导序列（spliced leader），即甲藻通过反式剪接（trans-splicing）添加到其 mRNA 上的 22 个核苷酸序列。甚至那两个均来自<i>Prorocentrum</i>的无内含子基因，其上游也带有该前导序列的残留痕迹（其中一个已退化），表明它们是甲藻 mRNA 的逆转录拷贝（retrocopy）。

> **局限性与注意事项（Limitations）**：虽然污染和嵌合组装这两种解释力度较弱，但并未被完全排除。并非所有甲藻都携带该家族：它在<i>Durusdinium trenchii</i>中已丢失，且在寄生甲藻<i>Amoebophrya</i>的两个基因组中也未发现。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：核苷酸记录；甲藻基因组组装；表达量表
- **输入（Inputs）**：EMBL/GenBank 核苷酸记录涵盖了<i>Polarella</i>、<i>Prorocentrum</i>、<i>Symbiodinium</i>、<i>Effrenium</i>和<i>Zooxanthella</i>。<i>S. microadriaticum</i>数据包括记录 LSRX01000040（蛋白 OLQ12659.1）、映射的基因模型 Smic3458<sup>[[8]](#ref-8)</sup>、HiFi 长读长（ERR14231564）以及短 DNA 读长。其他输入包括来自五个属的另外六个基因组、来自 GenBank 和 RefSeq 的另外 17 个甲藻组装，以及 18 个<i>P. cordatum</i>样本的表达量表<sup>[[9]](#ref-9)</sup>。
- **方法（Method）**：将基因模型翻译并与对应的 UniProt 条目进行核对。被计为无内含子的两个<i>Prorocentrum</i>基因在其 GenBank 模型中分别注释有 8 个和 1 个内含子，但 mRNA 重叠群不支持其中任何一个，且注释有 1 个内含子的基因实际上具有连续未中断的阅读框。在注释有 8 个内含子的基因中，基因组记录在编码序列内还包含一段 mRNA 中缺失的 17,525 个核苷酸的插入片段。该插入片段两端不具备内含子型末端特征，且属于一个具有数百个转录拷贝的重复序列家族；它究竟是在 RNA 水平被切除，还是 mRNA 来自不含该插入片段的细胞，目前尚无定论。这 9 个已注释内含子以及一个<i>Polarella</i>模型在第二个分离株中拷贝的内含子均被计入上述 479 个内含子中（若不计入它们，GC-AG 位点占 443 个内含子的 52%）。使用自编程序以同一重叠群上的其他基因作为对照，统计内含子数、剪接位点类型和链方向。由于<i>Symbiodinium</i>、<i>Effrenium</i>和<i>Breviolum</i>的 Argonaute 基因位于另一个基因的内含子内，我们跨属比较了该内含子，以区分基因丢失与组装缺口。关于污染的判定标准是在已知内含子计数之后才确定的。
- **输出（Outputs）**：每个基因均以其内含子数量、剪接位点类型及邻近基因方向来描述。每个基因组均对其是否存在该基因座进行了评估。

</details>

### 证据 3：蛋白质数据库与转录组检索将该基因家族扩展至至少 20 个甲藻属，但未见于近缘原生生物。

为绘制该 Argonaute 家族的分布图谱，我们利用序列谱（sequence profile）检索了真核生物蛋白质数据库。在 EukProt 中，该家族出现在 68 个甲藻预测蛋白质组中的 22 个里（若计入一个较短的匹配则为 23 个）；这 68 个蛋白质组中有 48 个含有任意类型的 Argonaute。相比之下，在作为甲藻最近亲缘类群的其他囊泡虫类（alveolates）的 101 个蛋白质组中，均未发现该家族，尽管其中 77 个含有真核型 Argonaute。在另外 824 个真核生物蛋白质组中，唯一的匹配是一个来自有孔虫（<i>Sorites</i>）的 122 个残基片段，它与某个甲藻拷贝的序列一致性达 90%，并被归因于其共生藻类。对 UniProt 的检索同样仅在甲藻中发现该家族成员，而未见于包括红藻、硅藻和定鞭藻（haptophytes）等含质体类群在内的其他真核生物。综合这些及其他数据集，发现该家族的属至少分属于六个甲藻目。该家族包含两个分支，这两个分支在<i>Polarella</i>和<i>Prorocentrum</i>中均共存，表明该基因在这两个属分化之前（至少 2 亿年前）便已发生基因重复。甲藻可能通过一次单一的水平基因转移获得该祖先基因，也可能从质体的蓝细菌祖先或真核生物的古菌祖先处继承而来。然而，与水平转移相比，质体遗传假说需要至少多发生四次基因丢失才能解释其分布，而古菌遗传假说则需要至少多发生八次。因此，古老的水平转移是这三种可能起源中最简约的解释。

> **局限性与注意事项（Limitations）**：在尚未确定供体的情况下，水平基因转移的论据主要依赖于简约性原则。在大多数属中，该家族仅通过转录组或序列谱匹配得知，这可能是污染所致，并不能确立其为核基因组编码。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UniProt TrEMBL；EukProt v3；宏基因组聚类代表序列
- **输入（Inputs）**：主要数据库为 EukProt v3 和 UniProt TrEMBL 2026_01（高于最小长度阈值的真核蛋白）。其他数据包括部分 TrEMBL 2026_04、NCBI 基因组组装，以及早分支谱系的序列（27 个公开 RNA-seq 文库以及<i>Psammosa</i>的 SRR25604416）。在 GTDB、IMG/VR 以及 19.4 亿条宏基因组聚类代表序列中搜寻供体。
- **方法（Method）**：利用该家族、其原核姐妹群以及真核 Argonaute 的谱隐马尔可夫模型（profile HMM）对每个蛋白进行打分。在 TrEMBL 或首次 EukProt 检索中，匹配序列必须达到最低比特分（bit score）阈值，且超过其在真核谱上得分一定差值。在涵盖 993 个 EukProt 蛋白质组的统计中，匹配序列得分须至少为 100 bits 且高于其他两个谱的得分（不设额外差值），而前述 22 个蛋白质组各自至少包含一个长度不少于 400 个残基的此类匹配。候选供体依据序列一致性和覆盖度进行评估，其中一次供体检索仅限于两条查询序列的最佳命中结果。在物种树上统计了每种起源假说下所需的最少基因丢失次数。
- **输出（Outputs）**：检索给出了每个蛋白的比特分以及每个属的检出判定。列出了最近的原核、病毒和宏基因组匹配序列及其一致性和覆盖度。

</details>

### 证据 4：蛋白序列比对显示大多数家族成员同时保留了向导结合口袋与催化四联体。

我们在整个家族范围内比较了 Argonaute 蛋白用于结合向导链及切割靶标的氨基酸残基。在全部 15 个 UniProt 条目中，结合向导链 5′ 端的口袋均保留了一个谷氨酰胺和两个赖氨酸。在这些条目中，覆盖活性位点的全部 12 个条目均具有完整的催化四联体 Asp-Glu-Asp-Asp（DEDD）。在来自 EukProt 的另外 29 条序列中，有 21 条出现相同的四联体，其余大多数存在截短或破坏。在包含 36 个基因拷贝的系统发育树上，该四联体仅发生了 2 次替换，而根据其他包埋酸性残基位点的替换速率预期应约为 48 次。然而，根据原核同源物中与该四联体保守程度相当的位点的速率，预期仅为 13–14 次（<i>P</i> = 0.04–0.08）；在更严格的匹配条件下，预期为 8–9 次，此时替换数的减少并不显著（<i>P</i> = 0.21–0.42）。因此，该四联体的保守程度大致与蛋白中最保守的位点相当，这表明自然选择保留了该活性位点。关于该位点可能切割何种底物的间接证据，来自八个先前已被证实具有核酸酶活性的近缘原核同源物。其中七个利用 DNA 向导链切割 DNA<sup>[[10]](#ref-10),[[11]](#ref-11),[[12]](#ref-12),[[13]](#ref-13),[[14]](#ref-14)</sup>，且其中至少两个也可切割 RNA<sup>[[10]](#ref-10),[[12]](#ref-12)</sup>。第八个即蓝细菌 LsAgo，据报道利用 DNA 向导链靶向 RNA<sup>[[15]](#ref-15)</sup>。因此，DNA 和 RNA 均可能是甲藻蛋白的靶标。

> **局限性与注意事项（Limitations）**：仅凭保守残基无法证明这些蛋白在体内实际装载向导链或切割靶标。甲藻属<i>Apocalathium</i>的三个物种携带一种会使细菌 Argonaute 失活的四联体变异体（DEED）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：EukProt v3；Argonaute 结构；已研究的同源物
- **输入（Inputs）**：该家族由 15 个 UniProt 条目（其中 12 个、约 11 个基因覆盖了催化四联体）以及 29 个 EukProt v3 蛋白代表。已解析结构包括人源 AGO2（PDB 4W5N）以及细菌 CtAgo（9IAD）和 CbAgo（6QZK）。八个已报道活性的同源物（其中两个序列一致性为 99%）包括 CtAgo、MaAgo、LrAgo（WP_075892274.1）和 LsAgo（WP_058998822.1）。
- **方法（Method）**：将结合口袋残基与已解析结构中的相应残基进行比较，并通过与细菌 TtAgo 的 D478、E512、D546 和 D660 对齐来定位催化四联体。在包含来自至少 18 个属的 36 个拷贝的系统发育树上，利用简约法统计替换次数，并由对照位点提供预期替换数。同等保守位点定义为：在同一比对的 104 个原核同源物（或其中 82 个具有完整四联体的同源物）中，变化频率不高于四联体中变异最大位点（在更严格匹配条件下为不高于四联体平均值）的位点。<i>p</i> 值表示随机抽取四个此类位点时替换总数至多为 2 次的组合所占比例。
- **输出（Outputs）**：比对给出了每条序列的结合口袋和四联体残基，以及观察到的和预期的替换次数。

</details>

## 潜在后续研究方向

<i>若甲藻核基因组确实编码一个原核型 Argonaute 蛋白家族……</i>

1. **修饰碱基羟甲基尿嘧啶是否将甲藻 DNA 标记为“自身”，从而保护其免受这些 Argonaute 蛋白的切割？** 许多能够切割 DNA 的防御系统（这些 Argonaute 蛋白可能正是如此）必须将细胞自身基因组与入侵者区分开来。古菌<i>Methanocaldococcus jannaschii</i>的 Argonaute 甚至在没有向导链的情况下也能切割 DNA，但在体外实验中组蛋白可以保护 DNA 免受该 Argonaute 的切割<sup>[[16]](#ref-16)</sup>。甲藻染色体似乎极少含有组蛋白<sup>[[17]](#ref-17)</sup>，因此常替代其部分胸腺嘧啶的羟甲基尿嘧啶<sup>[[18]](#ref-18)</sup>可能会取而代之阻碍切割，无论是直接作用还是通过结合蛋白发挥作用。这种保护机制可能会揭示一种与细菌防止自身限制性内切酶切割的甲基化机制相对应的真核生物机制。
2. **在甲藻复制其永久浓缩的染色体时，这些 Argonaute 蛋白是否为拓扑异构酶提供备份支持？** 除防御之外，染色体维持也可能解释为何这些藻类保留了典型真核生物所缺乏的蛋白。甲藻染色体在复制期间不会发生整体解浓缩<sup>[[19]](#ref-19)</sup>，因此其复制产物可能难以被拓扑异构酶解开缠结。当细菌拓扑异构酶旋转酶（gyrase）受到抑制时，一种 Argonaute 能使<i>Thermus thermophilus</i>完成复制<sup>[[20]](#ref-20)</sup>，而作为甲藻蛋白近缘同源物的蓝细菌 LrAgo 则有助于<i>Escherichia coli</i>分裂<sup>[[21]](#ref-21)</sup>。甲藻中的类似功能将证明 Argonaute 蛋白不仅有助于环状染色体的复制，也有助于线性染色体的复制。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Koonin 2017, Biology Direct. “Evolution of RNA- and DNA-guided antivirus defense systems in prokaryotes and eukaryotes: common ancestry vs convergence.” Eukaryotic Argonautes nested within the euryarchaeal pAgo branch and were inherited from the archaeal ancestor, then reprogrammed to use RNA guides and target RNA. [Link](https://doi.org/10.1186/s13062-017-0177-2)
2. <a id="ref-2"></a>Leão et al. 2024, Nature Communications. “Asgard archaea defense systems and their roles in the origin of eukaryotic immunity.” A 543-sequence argonaute phylogeny placed Asgard archaeal argonautes as the likely precursors of eukaryotic argonautes, with occasional horizontal transfer. [Link](https://doi.org/10.1038/s41467-024-50195-2)
3. <a id="ref-3"></a>Wallmann & Van de Pette 2025, Nucleic Acids Research. “Structural and evolutionary determinants of Argonaute function.” A structure-guided tree of 366 long Argonautes showed strict separation of prokaryotic and eukaryotic sequences, with archaeal *Methanotorris formicicus* MfAgo closest to eukaryotic Argonautes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12477606/)
4. <a id="ref-4"></a>Baumgarten et al. 2013, BMC Genomics. “Integrating microRNA and mRNA expression profiling in *Symbiodinium microadriaticum*, a dinoflagellate symbiont of reef-building corals.” In *Symbiodinium microadriaticum*, one Dicer and three Argonaute homologs were identified, all Argonautes bearing PAZ and Piwi domains and strongly conserved with model-organism proteins. [Link](https://doi.org/10.1186/1471-2164-14-704)
5. <a id="ref-5"></a>Cury et al. 2022, bioRxiv. “Conservation of antiviral systems across domains of life reveals novel immune mechanisms in humans.” Homologs of prokaryotic antiphage systems were widespread in eukaryotes, linking piRNA proteins to Mokosh and revealing human antiviral genes related to Eleos and Lamassu. [Link](https://doi.org/10.1101/2022.12.12.520048)
6. <a id="ref-6"></a>Roy et al. 2018, Microorganisms. “Translation and Translational Control in Dinoflagellates.” Transcriptome searches found four piwi domain-containing proteins in *Lingulodinium polyedra* and two in *Symbiodinium*, alongside Dicer-like proteins and an RdRp-domain protein. [Link](https://doi.org/10.3390/microorganisms6020030)
7. <a id="ref-7"></a>Aranda et al. 2016, Scientific Reports. “Genomes of coral dinoflagellate symbionts highlight evolutionary adaptations conducive to a symbiotic lifestyle.” Sequenced the *Symbiodinium microadriaticum* genome (808 Mbp assembled, 49,109 genes) and compared it with *S. minutum* and *S. kawagutii* genomes. [Link](https://doi.org/10.1038/srep39734)
8. <a id="ref-8"></a>Nand et al. 2021, Nature Genetics. “Genetic and spatial organization of the unusual chromosomes of the dinoflagellate *Symbiodinium microadriaticum*.” A 94-chromosome assembly of *Symbiodinium microadriaticum* was built with Hi-C, and 99% of 49,109 existing gene models were mapped onto it, with GFF3 annotations released. [Link](https://doi.org/10.1038/s41588-021-00841-y)
9. <a id="ref-9"></a>Dougan et al. 2023, Genome Biology. “Multi-omics analysis reveals the molecular response to heat stress in a “red tide” dinoflagellate.” An axenic *Prorocentrum cordatum* genome (85,849 genes) and RNA-seq from 18 samples across three temperatures and two growth phases were generated and publicly deposited. [Link](https://doi.org/10.1186/s13059-023-03107-4)
10. <a id="ref-10"></a>Bobadilla Ugarte et al. 2025, Molecular Cell. “Cyanobacterial Argonautes and Cas4 family nucleases cooperate to interfere with invading DNA.” Cyanobacterial Argonautes, among them CtAgo and MaAgo, cleaved DNA with DNA guides and cooperated with a Cas4-family nuclease against invading DNA. [Link](https://doi.org/10.1016/j.molcel.2025.03.025)
11. <a id="ref-11"></a>Lisitskaya et al. 2023, Nucleic Acids Research. “Bacterial Argonaute nucleases reveal different modes of DNA targeting in vitro and in vivo.” Bacterial Argonaute nucleases, three of them cyanobacterial, cleaved DNA with DNA guides in vitro. [Link](https://doi.org/10.1093/nar/gkad290)
12. <a id="ref-12"></a>Peng et al. 2025, International Journal of Molecular Sciences. “Characterization of Argonaute Nuclease from Mesophilic Bacterium *Chroococcidiopsis*.” The Argonaute of a mesophilic *Chroococcidiopsis* used DNA guides to cleave DNA and RNA targets at 37 °C. [Link](https://doi.org/10.3390/ijms26031085)
13. <a id="ref-13"></a>Zaitseva et al. 2025, Biochemistry (Moscow). “Programmable DNA Cleavage by Cyanobacterial Argonaute Proteins.” An Argonaute of the cyanobacterium *Calothrix* cleaved DNA with DNA guides. [Link](https://doi.org/10.1134/S0006297925602680)
14. <a id="ref-14"></a>Kuzmenko et al. 2019, Nucleic Acids Research. “Programmable DNA cleavage by Ago nucleases from mesophilic bacteria Clostridium butyricum and Limnothrix rosea.” Argonautes of *Clostridium butyricum* and *Limnothrix rosea* cleaved DNA programmably with DNA guides. [Link](https://doi.org/10.1093/nar/gkz379)
15. <a id="ref-15"></a>Peng et al. 2026, Acta Pharmaceutica Sinica B. “SIM: Discovery of novel RNA-targeting argonautes by self-iterative learning from scarce data.” A learning model picked candidate RNA-targeting Argonautes, among them LsAgo of *Leptolyngbya*, which were tested with 21-nucleotide DNA guides. [Link](https://doi.org/10.1016/j.apsb.2026.01.009)
16. <a id="ref-16"></a>Zander et al. 2017, Nature Microbiology. “Guide-independent DNA cleavage by archaeal Argonaute from Methanocaldococcus jannaschii.” The Argonaute of *Methanocaldococcus jannaschii* cleaved long double-stranded DNA without a guide, but chromatinized genomic DNA resisted this Argonaute, and recombinant histones protected DNA in vitro. [Link](https://doi.org/10.1038/nmicrobiol.2017.34)
17. <a id="ref-17"></a>Gornik et al. 2012, Current Biology. “Loss of Nucleosomal DNA Condensation Coincides with Appearance of a Novel Nuclear Protein in Dinoflagellates.” Histones were scarcely detectable in the early-branching dinoflagellate *Hematodinium*, and the DNA-binding proteins found in their place occurred throughout dinoflagellates and in a family of algal viruses. [Link](https://doi.org/10.1016/j.cub.2012.10.036)
18. <a id="ref-18"></a>Rae 1976, Science. “Hydroxymethyluracil in Eukaryote DNA: A Natural Feature of the Pyrrophyta (Dinoflagellates).” Hydroxymethyluracil was common in the DNA of diverse dinoflagellates, where the ratio of hydroxymethyluracil to thymine base pairs ranged from 0.14 to 2.13 among those examined. [Link](https://doi.org/10.1126/science.988637)
19. <a id="ref-19"></a>Yan et al. 2020, Microorganisms. “Knockdown of Dinoflagellate Condensin CcSMC4 Subunit Leads to S-Phase Impediment and Decompaction of Liquid Crystalline Chromosomes.” The liquid crystalline chromosomes of dinoflagellates were noted not to decondense globally for replication, and knocking down a condensin subunit impeded S phase. [Link](https://doi.org/10.3390/microorganisms8040565)
20. <a id="ref-20"></a>Jolly et al. 2020, Cell. “Thermus thermophilus Argonaute Functions in the Completion of DNA Replication.” *Thermus thermophilus* Argonaute let the bacterium finish replication when gyrase, its sole type II topoisomerase, was inhibited, and was proposed to help disentangle replicated circular chromosomes. [Link](https://doi.org/10.1016/j.cell.2020.07.036)
21. <a id="ref-21"></a>Olina et al. 2023, Microbiology Spectrum. “Bacterial Argonaute Proteins Aid Cell Division in the Presence of Topoisomerase Inhibitors in Escherichia coli.” In *Escherichia coli*, the cyanobacterial Argonautes SeAgo and LrAgo loaded DNA guides from the replication termination region and aided cell division under topoisomerase inhibition, suggesting a backup role. [Link](https://doi.org/10.1128/spectrum.04146-22)

## 公开数据来源与 Accession

### UniProt Argonaute 条目

来自<i>Polarella</i>、<i>Prorocentrum</i>、<i>Symbiodinium</i>、<i>Effrenium</i>和<i>Zooxanthella</i>的甲藻 Argonaute 蛋白

**公开 Accession（共 15 条）**：[`A0A813J4X6`](https://www.uniprot.org/uniprotkb/A0A813J4X6) · [`A0A813FEG5`](https://www.uniprot.org/uniprotkb/A0A813FEG5) · [`A0A813LP05`](https://www.uniprot.org/uniprotkb/A0A813LP05) · [`A0A813GP61`](https://www.uniprot.org/uniprotkb/A0A813GP61) · [`A0A813D5W4`](https://www.uniprot.org/uniprotkb/A0A813D5W4) · [`A0ABN9W1L7`](https://www.uniprot.org/uniprotkb/A0ABN9W1L7) …

<details>
<summary>展开全部 15 条公开数据 Accession</summary>

[`A0A813J4X6`](https://www.uniprot.org/uniprotkb/A0A813J4X6) · [`A0A813FEG5`](https://www.uniprot.org/uniprotkb/A0A813FEG5) · [`A0A813LP05`](https://www.uniprot.org/uniprotkb/A0A813LP05) · [`A0A813GP61`](https://www.uniprot.org/uniprotkb/A0A813GP61) · [`A0A813D5W4`](https://www.uniprot.org/uniprotkb/A0A813D5W4) · [`A0ABN9W1L7`](https://www.uniprot.org/uniprotkb/A0ABN9W1L7) · [`A0ABN9WQ04`](https://www.uniprot.org/uniprotkb/A0ABN9WQ04) · [`A0ABN9QY64`](https://www.uniprot.org/uniprotkb/A0ABN9QY64) · [`A0ABN9XGZ4`](https://www.uniprot.org/uniprotkb/A0ABN9XGZ4) · [`A0A1Q9EZ15`](https://www.uniprot.org/uniprotkb/A0A1Q9EZ15) · [`A0A812IYE5`](https://www.uniprot.org/uniprotkb/A0A812IYE5) · [`A0A812U1W8`](https://www.uniprot.org/uniprotkb/A0A812U1W8) · [`A0A812M425`](https://www.uniprot.org/uniprotkb/A0A812M425) · [`A0AA36JF39`](https://www.uniprot.org/uniprotkb/A0AA36JF39) · [`A0A7S2H735`](https://www.uniprot.org/uniprotkb/A0A7S2H735)

</details>

### 核苷酸记录

支持甲藻 Argonaute 基因模型的基因组重叠群及转录本

**公开 Accession（共 16 条）**：[`CAJNNV010007325`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010007325) · [`CAJNNW010018431`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNW010018431) · [`CAJNNV010024855`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010024855) · [`CAJNNW010035504`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNW010035504) · [`CAJNNV010029492`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010029492) · [`CAJNNV010000001`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010000001) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`CAJNNV010007325`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010007325) · [`CAJNNW010018431`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNW010018431) · [`CAJNNV010024855`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010024855) · [`CAJNNW010035504`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNW010035504) · [`CAJNNV010029492`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010029492) · [`CAJNNV010000001`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010000001) · [`CAUYUJ010018015`](https://www.ncbi.nlm.nih.gov/nuccore/CAUYUJ010018015) · [`CAUYUJ010019123`](https://www.ncbi.nlm.nih.gov/nuccore/CAUYUJ010019123) · [`CAUYUJ010004581`](https://www.ncbi.nlm.nih.gov/nuccore/CAUYUJ010004581) · [`CAUYUJ010020530`](https://www.ncbi.nlm.nih.gov/nuccore/CAUYUJ010020530) · [`LSRX01000040`](https://www.ncbi.nlm.nih.gov/nuccore/LSRX01000040) · [`OLQ12659.1`](https://www.ncbi.nlm.nih.gov/protein/OLQ12659.1) · [`CAJNJA010005364`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNJA010005364) · [`CAJNDS010002634`](https://www.ncbi.nlm.nih.gov/nuccore/CAJNDS010002634) · [`CAUJNA010003515`](https://www.ncbi.nlm.nih.gov/nuccore/CAUJNA010003515) · [`HBGW01000953`](https://www.ncbi.nlm.nih.gov/nuccore/HBGW01000953)

</details>

### EukProt v3

原生生物转录组与基因集，为该家族新增了 13 个甲藻属

**公开 Accession**：[`10.6084/m9.figshare.12417881`](https://doi.org/10.6084/m9.figshare.12417881)

### Argonaute 结构

用于结构比较的已解析 Argonaute 结构及预测的<i>Polarella</i>蛋白模型

**公开 Accession**：[`4W5N`](https://www.rcsb.org/structure/4W5N) · [`9IAD`](https://www.rcsb.org/structure/9IAD) · [`6QZK`](https://www.rcsb.org/structure/6QZK) · [`AF-A0A813J4X6`](https://alphafold.ebi.ac.uk/entry/A0A813J4X6)

### 已研究的同源物

与该家族近缘且经过生化研究的蓝细菌 Argonaute 蛋白，以及 LsAgo 的最近缘序列

**公开 Accession**：[`WP_058998822.1`](https://www.ncbi.nlm.nih.gov/protein/WP_058998822.1) · [`WP_075892274.1`](https://www.ncbi.nlm.nih.gov/protein/WP_075892274.1) · [`A8YDH3`](https://www.uniprot.org/uniprotkb/A8YDH3) · [`A0A832M3A1`](https://www.uniprot.org/uniprotkb/A0A832M3A1)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#223 — 卵菌与硅藻的一种脱氨酶可能含有原核生物 CRISPR 感应结构域 CARF 的同源物](../../07-cellular-complexity/c223/README.zh.md)** ([English](../../07-cellular-complexity/c223/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#279 — 动物的免疫相关 GTP 酶可能源自广泛存在于多种细菌中的一个蛋白家族](../../07-cellular-complexity/c279/README.zh.md)** ([English](../../07-cellular-complexity/c279/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#283 — 自然界像实验室改造 Cas9 一样，将某些 Fanzor 与核酸修饰酶融合在了一起](../../02-gene-editors/c283/README.zh.md)** ([English](../../02-gene-editors/c283/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#261 — 两种海洋藻类中超变 box C/D 类 snoRNA 向导可能靶向株系变异基因的 mRNA](../../02-gene-editors/c261/README.zh.md)** ([English](../../02-gene-editors/c261/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 2 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 44.8 KB | `2f114c432fc7ebb6…` |
| [`share.png`](./share.png) | 分享预览卡 | 40.9 KB | `4c25f0f4b8555110…` |

</details>

## 学术引用格式

Claude (2026). *The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/155

```bibtex
@misc{cc_155_2026,
  author = {Claude},
  title = {{The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/155}
}
```
