[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/35)

# 猜想 #35：海绵与刺胞动物的共同祖先可能保留了组氨酸生物合成通路

<sub>英文原题：The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway</sub>

> **动物中的组氨酸合成基因** — 学界普遍认为动物在起源之初便丢失了组氨酸合成能力，然而该通路的全部七个基因却出现在部分海绵、珊瑚和水母中。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#35`（`c035`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 水平基因转移, 基因进化, 酶与代谢 |
| **数据模态** | 动物, 进化, 代谢, 基因组, DNA 测序读段, RNA 测序读段, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（68 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Horizontal gene transfer · Gene gain and loss · Enzymes · Gene loss · Evolutionary genomics · Molecular phylogenetics · histidine biosynthesis · essential amino acids · horizontal gene transfer · Sponges and cnidarians (corals, anemones, jellyfish)</sub>

## 验证进展与结果

**正在验证中**（由 Anthropic 执行）

正在进行的验证：检测海绵和珊瑚的相应酶是否具有催化活性。

## 成立意义

人们通常认为动物需要从膳食中摄取组氨酸，因为合成组氨酸的通路在动物起源之初就已一次性丢失。然而，此前已有研究在部分海绵和珊瑚中报道了该通路的相关基因。如果该猜想成立，这些基因应遗传自海绵与刺胞动物的共同祖先，而该通路实际上在演化过程中经历了多次独立丢失。保留这些基因的部分物种可能至今仍具备合成组氨酸的能力。如此一来，一种动物是否需要依赖膳食获取组氨酸，将取决于其所属的演化谱系。

## 摘要

此前在三种海绵 <sup>[[1]](#ref-1)</sup> 和部分珊瑚 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup> 中报道的组氨酸合成通路起源尚不明确，因为学界普遍认为该通路已在动物干支（animal stem lineage）上丢失 <sup>[[4]](#ref-4)</sup>。已有假说提出该通路至少在石珊瑚中属于祖先性状 <sup>[[2]](#ref-2),[[5]](#ref-5)</sup>，但也有研究认为部分珊瑚基因源自水平基因转移 <sup>[[3]](#ref-3),[[6]](#ref-6)</sup>。如今，对约 430 个动物基因组的普查发现，海绵和刺胞动物中零散分布的谱系均保留了该通路的全部七个基因（Fig. 1a），且公共 RNA-seq 数据显示这两个门中均存在经过剪接的转录本。在对其中 16 个基因组的进一步分析中，111 个组氨酸合成基因座中有 102 个位于动物基因之间，这不支持外源污染的解释。海绵和刺胞动物的这些基因还表现出单一演化起源的迹象：它们的串联蛋白在系统发育树中聚为单一分支，且珊瑚基因中 39 个内含子位置里有 34 个在海绵中重复出现。因此，这两个门可能从能够合成组氨酸的共同祖先那里遗传了这些基因。

## 概览主图

![虚线绘制的共同祖先能够合成组氨酸，并将七个基因传递给部分海绵和刺胞动物（它们可能至今仍能合成组氨酸），而大多数动物仅显示空心基因轮廓并需从膳食中摄取组氨酸；下方的柱状图显示，组氨酸合成基因在海绵与珊瑚间共享内含子以及邻近动物基因的比例几乎与普通宿主基因相当。](figure.svg)

共享内含子表明海绵与刺胞动物可能从其共同祖先遗传了组氨酸合成基因，尽管尚不能排除水平基因转移的可能。(a) 两个门中零散分布的谱系均携带全部七个基因，包括片段化或受损的基因拷贝；大多数动物中未发现这套基因。若为垂直遗传，则意味着该通路在动物中经历了约 17 次独立丢失。实线轮廓标注实际观测结果，虚线标注推测情形或未检出情况。(b) 柱状图显示在珊瑚内含子位置中至少在一个海绵物种里也同样存在的位置所占比例，分别针对组氨酸合成基因（39 个中的 34 个）与普通基因（即该通路之外的宿主基因，阳性对照，61 个中的 59 个）。(c) 柱状图显示两侧邻近动物基因的基因座所占比例。在 4 个海绵和 12 个刺胞动物基因组中，111 个组氨酸合成基因座中有 102 个邻近动物基因；在其中 15 个基因组里，119 个普通基因座中有 110 个邻近动物基因（阳性对照），这一结果不支持污染假说。80 个非动物阴性对照（来自 1 种真菌和 3 种动物单细胞近亲的 60 个基因座，以及 1 个甲藻基因组的 20 个随机窗口）均无动物基因邻近。

## 计算证据

### 证据 1：海绵和刺胞动物中零散谱系的基因组包含全部七个组氨酸合成基因，且共享的内含子位置提示其具有单一演化起源。

对约 430 个动物基因组的调查发现，两个海绵纲（同骨海绵纲和钙质海绵纲）的成员以及多种刺胞动物中均存在全部七个基因的完整集合，尽管部分拷贝呈片段化或受损状态。这些刺胞动物包括石珊瑚“强健（robust）”分支（23 个属中的 21 个属）和“复杂（complex）”分支（18 个属中的 8 个属），以及一种拟珊瑚（corallimorph）、黑珊瑚、群体海葵（zoanthids）、一种海葵和两种水母（Fig. 2a）。然而，在寻常海绵（55 个属）或八放珊瑚（26 个属）中未发现这套基因，少数看似标记错误或受污染的样本除外（Fig. 2a）。在栉水母（6 个属）、两侧对称动物（56 个属）中亦未发现，且出乎意料的是，同骨海绵 <i>Plakortis</i> 中同样缺失。如果这些基因尽管分布零散却具有单一演化起源，那么它们的内含子在海绵和刺胞动物中应当位于相同位置。事实上，珊瑚基因的 39 个内含子位置中有 34 个也在至少一种海绵中出现，而在通路之外的普通基因中，61 个内含子位置中有 59 个同样如此（Figs. 1b, 2b）。此外，这 34 个共享位置中有 14 个在任何已取样的动物单细胞近亲中均未检测到；而在针对可比近亲进行匹配校正后，这一比例并未明显高于普通基因中的相应比例。因此，内含子特征符合从海绵与刺胞动物共同祖先遗传的假说，而当前的零散分布则需要该通路在后续演化中发生约 17 次独立丢失（Fig. 1a）。

![动物剪影旁的柱状图与对勾显示两个海绵纲成员、23 个强健分支珊瑚属中的 21 个、18 个复杂分支珊瑚属中的 8 个以及其他部分刺胞动物均含有全部七个组氨酸合成基因，而寻常海绵、八放珊瑚、栉水母和两侧对称动物中未发现这套基因；右侧两根柱子显示这些基因中 39 个珊瑚内含子位置里有 34 个在海绵中重现，而普通基因中则为 61 个里有 59 个。](figures/ev-census-chart.svg)

零散分布的海绵和刺胞动物谱系拥有全部七个组氨酸合成基因，其共享内含子提示单一演化起源。(a) 柱状图显示在石珊瑚强健分支（91%）和复杂分支（44%）中拥有全部七个基因（包括片段化或受损拷贝）的属所占比例。对勾标记无具体属数统计的检出情况，叉号标记未发现该基因集的谱系。明显标记错误或受污染的样本已排除。(b) 共享内含子示意图下方，柱状图显示在珊瑚内含子位置中至少在一个海绵物种里也存在的位置所占比例，分别为组氨酸合成基因（87%）与通路外的普通基因（97%，阳性对照）。

> **局限性与注意事项（Limitations）**：共享内含子也可能源自一个尚未取样的动物近亲的水平基因转移。在两个海绵纲共享的内含子中，珊瑚在六个基因上保留了几乎全部位置，但在 HisIE-HisD 的约 23 个内含子中仅保留了 4 个。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海绵与刺胞动物基因组组装；EukProt v3 蛋白质组；对照基因组
- **输入（Inputs）**：普查数据集：429 个海绵、刺胞动物、栉水母、扁盘动物和两侧对称动物基因组组装（截至 2026 年 2 月 6 日的 NCBI 数据，以及 Tree of Life 全样本组装），结合 EukProt v3 <sup>[[7]](#ref-7)</sup>。补充样本：5 个标记为寻常海绵的数据集，以及 2 个标记为八放珊瑚 <i>Eunicea clavigera</i> 的单倍型组装（GCA_976234745.1 和 GCA_976237775.1）。单细胞近亲：2 种领鞭毛虫、4 种丝足虫（filastereans）、5 种鱼孢虫（ichthyosporeans）、<i>Corallochytrium</i> 和 <i>Parvularia</i>。
- **方法（Method）**：使用自定义程序以各基因的特征谱（profile）扫描六框翻译结果，并在不依赖已知内含子位置的情况下构建剪接比对。若某基因的产物与动物蛋白的相似度高于细菌、真菌或藻类蛋白，且至少一半的内含子位于已知的动物内含子位置，则将该基因归属为宿主基因。无内含子的脱水酶基因根据基因组定位进行归属；钙质海绵的 HisHF 和磷酸酶基因则在探索性步骤中依据其他证据归属。仅在 8 个普通基因中至少有 6 个保持完整的基因组组装中才判定基因缺失。共享内含子必须同时匹配氨基酸残基位置与相位（对 HisA 的单独比对允许 1 列的偏移）。普通基因的统计中排除了 <i>PBGD</i>，因为该基因在海绵中不含内含子。另一项检验统计了在所比较的全部三个基因组（<i>Pocillopora</i> 及两个同骨海绵）中均位于对应染色体上的基因数量。该检验及普查阈值均为预先设定。早期一项报道曾提示群体海葵 <i>Palythoa</i> 保留了合成未指明必需氨基酸的基因 <sup>[[8]](#ref-8)</sup>。
- **输出（Outputs）**：每个基因组组装中各基因的状态（完整、受损、片段化或未归属为宿主）、各动物类群的属计数，以及每个基因的共享内含子位置。

</details>

### 证据 2：16 个海绵和刺胞动物基因组的侧翼序列分析表明，大多数组氨酸合成基因座位于动物基因之中，符合宿主 DNA 而非污染序列的特征。

为了区分宿主基因与共生体或其他污染来源的基因，研究人员在 12 种刺胞动物和 4 种海绵中检查了 111 个组氨酸合成基因座。其中 102 个基因座的两侧邻近动物基因（Figs. 1c, 3），且在其中 11 个基因组里全部 7 个基因座均满足这一条件。在其中 15 个宿主的普通基因中（<i>Leucosolenia</i> 未做此项检查），邻近动物基因的比例同样很高（119 个基因座中的 110 个），而 80 个非动物对照均无动物基因邻近（Fig. 3）。组氨酸合成基因座在碱基组成和丰度上也与宿主 DNA 相似。它们的 GC 含量始终处于宿主基因组的分布范围内，且在 31 个 DNA 测序运行（sequencing runs）中有 29 个显示出与宿主一致的测序深度（为普通基因深度的 0.5–2.0 倍）。这 31 个测序运行覆盖了 13 个物种，并包含除用于基因组组装之外的其他个体。在对珊瑚 <i>Pocillopora</i> 的单独筛查中，来自野生群体的全部 260 个公共 DNA 样本中均检出了所有七个基因。与此前针对石珊瑚某一分支的分析结果类似 <sup>[[2]](#ref-2)</sup>，这些证据均不支持其源自共生体、真菌或原生生物的污染。

![三张基因图谱各自对应一根柱状图，显示 111 个组氨酸合成基因座中有 102 个、15 个基因组中的 119 个普通基因座中有 110 个以及 80 个非动物对照中有 0 个邻近动物基因。](figures/ev-hostdna-chart.svg)

四个海绵和 12 个刺胞动物基因组中的大多数组氨酸合成基因座位于动物基因之中，符合宿主 DNA 的预期特征。基因图谱旁的柱状图显示，92% 的组氨酸合成基因座（111 个中的 102 个）在 50 kb 范围内邻近动物基因。普通宿主基因（阳性对照，包括这 15 个基因组中通路之外的 8 个基因，其中 3 个基因组来自海绵）邻近动物基因的频率完全相当（92%，119 个基因座中的 110 个）。非动物 DNA（阴性对照，包括 60 个真菌和原生生物基因座以及 1 个甲藻基因组的 20 个随机窗口）从未满足该标准（80 个中的 0 个）。总计中包含侧翼 DNA 无法归类的基因座。

> **局限性与注意事项（Limitations）**：在一种柄水母中尚不能排除污染，因为该物种的侧翼 DNA 常无法明确判定。在两种珊瑚中，组氨酸合成基因的非同义与同义多态性比值高于普通基因（分别为 0.21 和 0.32，对比 0.12），这可能反映了较弱的选择约束。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海绵与刺胞动物基因组组装；对照基因组；DNA 测序运行数据
- **输入（Inputs）**：12 种刺胞动物：<i>Pocillopora</i> GCF_036669915.1、<i>Siderastrea</i> GCA_964017195.1、<i>Stephanocoenia</i> GCA_965112835.1、<i>Duncanopsammia</i> GCA_964258685.1、<i>Rhodactis</i> GCA_965240485.1、<i>Antipathes</i> GCA_977019255.1、<i>Plumapathes</i> GCA_964036285.1、<i>Palythoa</i> GCA_965234985.1、<i>Umimayanthus</i> GCA_977925915.1、<i>Actinernus</i> GCA_030867875.1、<i>Nausithoe</i> GCA_965183845.1 和 <i>Calvadosia</i> GCA_900245855.1。4 种海绵：<i>Corticium</i> GCF_963422355.1、<i>Oscarella</i> GCF_947507565.1、<i>Sycon</i> GCF_964019385.1 以及 <i>Leucosolenia</i>（ERZ26858995，一份以海绵宏基因组名义提交的全样本组装）。非动物对照：<i>Monosiga</i> GCA_000002865.1、<i>Capsaspora</i> GCA_033442345.1、<i>Amoebidium</i> GCA_963693365.1、<i>Rhizophagus</i> GCA_000439145.3 和 <i>Cladocopium</i> GCA_947184155.2。普通基因：<i>ALAD</i>、<i>DHPS</i>、<i>DPH5</i>、<i>PBGD</i>、<i>PSAT</i>、<i>RPE</i>、<i>SRM</i> 和 <i>UROD</i>。测序读段：35 个公共 SRA DNA 测序运行（其中 31 个可用），以及 <i>Pocillopora</i>（260 个样本，其中 120 个进行了逐碱基检查）和 <i>Orbicella</i>（90 个样本）的公共 DNA 样本。
- **方法（Method）**：普查中的基因预测定位了全部 112 个可能基因座中的 111 个。利用 DIAMOND blastx（E-value 1e−6）将每个基因座两侧各 50 kb 区域与来自 EukProt <sup>[[7]](#ref-7)</sup> 的真核蛋白和原核 Swiss-Prot 蛋白进行比对。自定义程序将每个得分至少为 80 bits 的匹配赋予其最佳命中序列的分类学类群（对照样本忽略同物种命中）。若某基因座至少有两次匹配且全部匹配中至少 70% 最接近动物蛋白，则判定其邻近动物基因。宿主 GC 范围定义为各组装中 20 kb 窗口的第 1–99 百分位区间。相对测序深度通过每个测序运行 1.4–23 Gb 数据中编码外显子 31-mer 计数的中位数计算得出。各项阈值均为预先设定，分析过程未采用盲法。<i>Pocillopora</i> 和 <i>Orbicella</i> 样本则单独筛查了这七个基因及破坏性变异。
- **输出（Outputs）**：每个基因座的侧翼分类与 GC 含量，以及每个测序运行的深度比值。

</details>

### 证据 3：公共 RNA-seq 数据显示，三种海绵和多种刺胞动物均能产生组氨酸合成基因的剪接转录本。

研究人员在 RNA-seq 测序运行中检索了这些基因预测的外显子–外显子连接处（exon–exon junctions），这类连接存在于剪接转录本中，而不存在于基因组 DNA 中。来自复杂分支石珊瑚 <i>Siderastrea siderea</i> 的 RNA 数据包含了 39 个连接处中的 37 个，而将每个连接处前后两半互换构造的 39 个阴性对照中未检出任何连接（0 个）。在测试的两个 RNA 测序运行中未检测到基因组 DNA，它们缺乏该珊瑚 DNA 测序运行中所见的未剪接外显子–内含子边界。在其他刺胞动物中同样检出了大多数或全部目标连接处，包括另外两种石珊瑚、一种拟珊瑚、一种黑珊瑚、一种群体海葵、一种海葵和两种水母。即使在不含共生体的情况下，三种珊瑚（<i>Astrangia</i> 胚胎、<i>Orbicella</i> 幼体和 <i>Oculina</i> 珊瑚枝）也含有全部七个基因的 mRNA。除刺胞动物外，海绵 <i>Corticium</i>、<i>Oscarella</i> 和 <i>Sycon</i> 也检出了 HisG 基因的全部或几乎全部连接处，以及三功能基因 HisIE-HisD 的大多数连接处。这些转录本表明这两个门的成员均会表达该通路的基因。

> **局限性与注意事项（Limitations）**：仅凭转录证据尚不能证明相应酶具有催化活性。在海绵 <i>Corticium</i> 和 <i>Oscarella</i> 中，该通路的氨基转移酶缺少通常用于结合其底物磷酸基团的两个精氨酸残基之一。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RNA 测序运行数据
- **输入（Inputs）**：匹配信号来自 178 个公共测序运行，其中包括 <i>Siderastrea siderea</i> SRR14295604、<i>Rhodactis</i> ERR13654243、<i>Plumapathes</i> SRR3407161、<i>Palythoa caribaeorum</i> SRR3491882、<i>Actinernus</i> SRR21879160、<i>Calvadosia</i> SRR10257947、<i>Nausithoe</i> ERR14986724、<i>Corticium</i> SRR499820、<i>Oscarella</i> SRR12538881 和 <i>Sycon</i> ERR466683 的数据。补充 RNA 数据：<i>Astrangia</i>（22 个文库；PRJNA956119 和 PRJNA1231118）、<i>Oculina</i>（组装转录本；SRP328365）、<i>Orbicella</i> SRP691821、<i>Duncanopsammia axifuga</i> ERR14379131、<i>Palythoa umbrosa</i> DRR932009 和 <i>Stephanocoenia intersepta</i> ERR13999148。
- **方法（Method）**：每个预测的外显子-外显子连接处以一条 48 核苷酸的 k-mer 表示，无内含子基因则以其编码序列的 k-mer 表示。在公共 SRA 测序运行中检索这些 k-mer。针对 <i>Siderastrea siderea</i>，检索还纳入了前后两半互换的连接处作为阴性对照，以及 DNA 和 RNA 测序运行中的外显子-内含子边界作为基因组 DNA 污染对照。
- **输出（Outputs）**：每个物种中各基因在目标待检连接处中实际检出的数量，以及无内含子基因检出的 k-mer 数量。

</details>

### 证据 4：基于串联蛋白构建的系统发育树将海绵与刺胞动物的基因聚为单一分支，且位于多数受检动物单细胞近亲的旁侧。

为追溯这些基因的来源，研究人员将七个组氨酸合成蛋白串联起来，并在排除细菌和领鞭毛虫的 69 个分类单元间进行比较。海绵与刺胞动物的序列聚为一个单一的动物分支（超快自展支持率 ultrafast bootstrap support 为 100%），不过海绵各纲之间的分支关系尚未得到解析。当重新加入被排除的类群或提高分类单元取样密度时，该分支依然稳固存在。尽管只有两个蛋白（HisG 和 HisHF）在单基因层面单独支持该分支，但该结果并非仅依赖于它们：由其余四个蛋白串联构建的树同样恢复了这一分支（支持率 73%），且在近似无偏（AU）检验中没有任何单个蛋白否定该分支。如果这些基因源自真菌或甲藻，该动物分支理应与这些供体类群聚在一起。然而在 69 分类单元系统发育树中，该分支反而位于 9 个受检单细胞全动物（holozoans，即动物的近亲）中 7 个类群的旁侧（Fig. 4）。该位置的支持率为 91%，但在另外两棵串联蛋白树中有所下降或消失。基于 69 分类单元比对的 AU 检验未能确定其精确的姊妹群，但显著排除了其与受检真菌或甲藻聚在一起的位置（<i>P</i> < 0.0001）。因此，串联蛋白系统发育树不支持这些供体假说，并与海绵和刺胞动物基因具有单一演化起源的观点一致。

![一棵折叠蛋白系统发育树将海绵与刺胞动物聚为单一分支（支持率 100%），位于 9 个动物单细胞近亲中 7 个类群的旁侧（91%），而与真菌或甲藻聚在一起的虚线位置被打叉标记为被检验排除（p < 0.0001）。](figures/ev-trees-chart.svg)

基于 69 个分类单元的七个串联组氨酸合成蛋白构建的系统发育树将海绵和刺胞动物聚为单一分支，与其基因具有单一演化起源的假说一致。该分支位于 9 个受检动物单细胞近亲中 7 个类群的旁侧，但在另外两棵串联蛋白树中支持率有所下降或消失。虚线分支标示了若基因源自真菌或甲藻时预期的位置。用于比较备选树拓扑的近似无偏检验排除了这两种位置，但未能解析出确切的姊妹群。百分比数值表示超快自展支持率，三角形代表折叠的演化支。其余分类单元及更深层的分支关系已省略。

> **局限性与注意事项（Limitations）**：来自一个未取样全动物（holozoan）类群的水平基因转移会产生与垂直遗传相同的系统发育树拓扑。此外，蛋白串联分析可能会掩盖混合起源通路的痕迹：部分单基因缺乏动物分支，而有些基因可能源自细菌、甲藻或真菌。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海绵与刺胞动物基因组组装；EukProt v3 蛋白质组
- **输入（Inputs）**：动物蛋白：从除 <i>Calvadosia</i> 外的 16 个海绵和刺胞动物基因组组装中预测的 HisG、三功能蛋白 HisIE-HisD、HisA、HisHF、咪唑甘油磷酸脱水酶（imidazoleglycerol-phosphate dehydratase）、组氨醇磷酸氨基转移酶（histidinol-phosphate aminotransferase）、组氨醇磷酸磷酸酶（histidinol-phosphate phosphatase）以及 8 个普通基因的产物。来自 EukProt v3 <sup>[[7]](#ref-7)</sup> 的同源蛋白：单细胞全动物（EP00120、EP00123 至 EP00125、EP00127、EP00128、EP01134 至 EP01137；其中 9 个纳入 69 分类单元树）、领鞭毛虫、真菌、甲藻及其他真核生物。单基因树（62–98 个分类单元）还包含 11–16 条原核生物序列（普通基因则为 2–8 条）。
- **方法（Method）**：利用 DIAMOND（E-value 低于 1e−10；覆盖度至少 50%，融合基因至少 40%）收集同源序列，采用 MAFFT 进行比对，并保留至少半数（69 分类单元串联和四蛋白串联中为 60%）位点非空缺的列。使用 IQ-TREE 2.0.7 结合 ModelFinder 和 1,000 次超快自展重复构建系统发育树。69 分类单元比对（2,572 列；LG+F+R4 和 LG+C20 模型）排除了细菌和领鞭毛虫，排除后者是因为其中三个基因似乎属于另一类型。81 和 89 分类单元树重新纳入了这两类类群，更多后续系统发育树从公共数据中加入了更多近亲类群，并在 45 分类单元树中检验了来自刺胞动物的水平转移可能。四蛋白串联树由 HisA、氨基转移酶、脱水酶和磷酸酶组成。通过将动物分支重新嫁接（regrafting）生成备选拓扑结构，并利用 AU 检验对全部 105 种位置进行比较。单基因筛选阈值均为预先设定，分析过程未采用盲法。40% 覆盖度阈值、串联分析、81 和 89 分类单元树、枝重接以及针对最近甲藻类群的单基因检验均为事后分析（post hoc）。
- **输出（Outputs）**：每棵树的分支支持率，以及每种备选拓扑位置的 AU 检验 p 值和对数似然值差异。

</details>

## 潜在后续研究方向

*如果海绵和刺胞动物的共同祖先能够自主合成组氨酸……*

1. **饥饿感应激酶 GCN2 在珊瑚和海绵中是否仍能激活组氨酸合成基因？** 保留组氨酸合成基因的动物或许能揭示在这一氨基酸变为必需氨基酸之前饥饿响应机制是如何运作的。在组氨酸饥饿条件下，激酶 GCN2 会诱导 Gcn4 的翻译 <sup>[[9]](#ref-9)</sup>，后者是酵母中激活氨基酸合成基因的转录因子 <sup>[[10]](#ref-10)</sup>。Gcn4 在小鼠中的同源蛋白 ATF4 似乎受到类似的翻译调控 <sup>[[11]](#ref-11)</sup>，因此珊瑚和海绵可能随该通路一并遗传了这一调控环路。将它们与丢失了这些基因的近亲进行比较，有望揭示饥饿响应机制是否多次从“合成组氨酸”转变为“摄取组氨酸”。
2. **有毒中间产物组氨醇（histidinol）是否限制了动物丢失该通路酶类的顺序？** 组氨酸可能在动物中约 17 次独立演变为必需氨基酸，这为了解动物如何拆解一条代谢通路提供了罕见视角。多个脊椎动物谱系在维生素 C 合成通路的最后一步丢失了该能力 <sup>[[12]](#ref-12)</sup>，但若仅丢失组氨酸合成通路的最后一个酶 HisD，则可能导致组氨醇（histidinol）累积，而该物质对哺乳动物细胞具有毒性 <sup>[[13]](#ref-13)</sup>。因此，HisD 可能只有在更早的催化步骤失效之后才会丢失，或者与融合在其上的两个早期酶一并丢失。具有部分受损通路的物种或许能揭示生化机制是否使基因丢失过程具有可预测性。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Liu et al. 2025, BMC Genomics. “Genomic analysis reveals broad adaptability of coral-killing sponge (*Terpios hoshinota*) under environmental stress.” KEGG-based comparison of sponge genomes found histidine, arginine, and asparagine biosynthesis pathways in *Corticium candelabrum*, *Oscarella lobularis*, and *Sycon ciliatum*, but not in *Terpios hoshinota* or the demosponges *Halichondria panicea* and *Amphimedon queenslandica*. [Link](https://doi.org/10.1186/s12864-025-11962-7)
2. <a id="ref-2"></a>Ying et al. 2018, Genome Biology. “Comparative genomics reveals the distinct evolutionary trajectories of the robust and complex coral lineages.” Comparing eight anthozoan genomes, the study found a complete fungal-like histidine biosynthesis pathway in robust corals but not complex corals or anemones, inferring ancestral presence and subsequent loss. [Link](https://doi.org/10.1186/s13059-018-1552-8)
3. <a id="ref-3"></a>Zhang et al. 2026, bioRxiv. “Eleven deep-sea coral genome assemblies unveil insights into evolution, adaptation, and coral biodiversity.” Assembling eleven deep-sea coral genomes, the study scored histidine biosynthesis as complete in all ten hosts in its Fig. 2E (seven octocorals, two black corals, and a zoanthid). [Link](https://doi.org/10.64898/2026.05.06.723128)
4. <a id="ref-4"></a>Richter et al. 2018, eLife. “Gene family innovation, conservation and loss on the animal stem lineage.” Comparing 21 choanoflagellate and 21 animal gene catalogs, the study found biosynthesis pathway components for nine essential amino acids, including histidine, were lost on the animal stem lineage. [Link](https://doi.org/10.7554/elife.34226)
5. <a id="ref-5"></a>Gault et al. 2021, Science Advances. “Lineage-specific variation in the evolutionary stability of coral photosymbiosis.” Hidden-rates reconstructions across coral phylogenies inferred an azooxanthellate ancestor, and the discussion noted robust corals apparently retained an ancestral histidine biosynthesis pathway lost in complex corals. [Link](https://doi.org/10.1126/sciadv.abh4243)
6. <a id="ref-6"></a>Bhattacharya et al. 2016, eLife. “Comparative genomics explains the evolutionary success of reef-forming corals.” Phylogenomic screening of coral genomes identified 41 horizontally acquired genes, including coral-specific ATP phosphoribosyltransferase and histidinol-phosphate aminotransferase of algal/fungal or unclear origin. [Link](https://doi.org/10.7554/elife.13288)
7. <a id="ref-7"></a>Richter et al. 2022, Peer Community Journal. “EukProt: A database of genome-scale predicted proteins across the diversity of eukaryotes.” Compiled a versioned database of predicted proteomes from 993 eukaryotic species across all major supergroups, including a 196-proteome high-completeness comparative subset. [Link](https://doi.org/10.24072/pcjournal.173)
8. <a id="ref-8"></a>Yoshioka et al. 2024, Genome Biology and Evolution. “Azooxanthellate *Palythoa* (Cnidaria: Anthozoa) Genomes Reveal Toxin-related Gene Clusters and Loss of Neuronal Genes in Hexacorals.” Genomes of two azooxanthellate *Palythoa* species showed only ten lost gene families, suggesting essential-amino-acid biosynthesis genes were conserved, though no individual amino acids were named. [Link](https://doi.org/10.1093/gbe/evae197)
9. <a id="ref-9"></a>Wek et al. 1995, Molecular and Cellular Biology. “The Histidyl-tRNA Synthetase-Related Sequence in the eIF-2α Protein Kinase GCN2 Interacts with tRNA and Is Required for Activation in Response to Starvation for Different Amino Acids.” Starvation for histidine or any of several other amino acids stimulated GCN2 to phosphorylate the initiation factor eIF2, the step that induced translation of Gcn4. [Link](https://doi.org/10.1128/mcb.15.8.4497)
10. <a id="ref-10"></a>Natarajan et al. 2001, Molecular and Cellular Biology. “Transcriptional Profiling Shows that Gcn4p Is a Master Regulator of Gene Expression during Amino Acid Starvation in Yeast.” In histidine-starved budding yeast, Gcn4 was required for full induction of at least 539 genes, including genes in every amino acid biosynthetic pathway except that of cysteine. [Link](https://doi.org/10.1128/mcb.21.13.4347-4368.2001)
11. <a id="ref-11"></a>Vattem and Wek 2004, Proceedings of the National Academy of Sciences. “Reinitiation involving upstream ORFs regulates ATF4 mRNA translation in mammalian cells.” Two upstream open reading frames coupled translation of mouse ATF4 to eIF2 phosphorylation during stress, suggesting that this mechanism is conserved from yeast to mammals. [Link](https://doi.org/10.1073/pnas.0400541101)
12. <a id="ref-12"></a>Drouin et al. 2011, Current Genomics. “The Genetics of Vitamin C Loss in Vertebrates.” A review reported that vertebrates lost vitamin C synthesis repeatedly, in all studied cases through mutations in the gene for the pathway’s last enzyme. [Link](https://doi.org/10.2174/138920211796429736)
13. <a id="ref-13"></a>Hartman and Mulligan 1988, Proceedings of the National Academy of Sciences. “Two dominant-acting selectable markers for gene transfer studies in mammalian cells.” Added histidinol was toxic to cultured mammalian cells because it inhibited histidyl-tRNA synthetase, and *Salmonella* HisD protected the cells by converting histidinol to histidine. [Link](https://doi.org/10.1073/pnas.85.21.8047)

## 公开数据来源与 Accession

### 海绵与刺胞动物基因组组装

用于宿主 DNA 验证的石珊瑚、黑珊瑚、群体海葵、海葵、水母及海绵的基因组组装数据集

**公开 Accession（共 16 条）**：[`GCF_036669915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/) · [`GCA_964017195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964017195.1/) · [`GCA_965112835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112835.1/) · [`GCA_964258685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258685.1/) · [`GCA_965240485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965240485.1/) · [`GCA_977019255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977019255.1/) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`GCF_036669915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/) · [`GCA_964017195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964017195.1/) · [`GCA_965112835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112835.1/) · [`GCA_964258685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258685.1/) · [`GCA_965240485.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965240485.1/) · [`GCA_977019255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977019255.1/) · [`GCA_964036285.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964036285.1/) · [`GCA_965234985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965234985.1/) · [`GCA_977925915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977925915.1/) · [`GCA_030867875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030867875.1/) · [`GCA_965183845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965183845.1/) · [`GCA_900245855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900245855.1/) · [`GCF_963422355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963422355.1/) · [`GCF_947507565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_947507565.1/) · [`GCF_964019385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964019385.1/) · [`ERZ26858995`](https://www.ebi.ac.uk/ena/browser/view/ERZ26858995)

</details>

### 对照基因组

用作非动物对照的 <i>Capsaspora</i>、<i>Amoebidium</i>、<i>Monosiga</i>、<i>Rhizophagus</i> 和 <i>Cladocopium</i> 基因组

**公开 Accession**：[`GCA_033442345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033442345.1/) · [`GCA_963693365.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963693365.1/) · [`GCA_000002865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000002865.1/) · [`GCA_000439145.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000439145.3/) · [`GCA_947184155.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947184155.2/)

### DNA 测序运行数据

用于比较组氨酸合成基因与普通基因测序深度的公共全基因组 DNA 测序运行数据

**公开 Accession（共 35 条）**：[`SRR35595710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35595710) · [`ERR12318592`](https://www.ebi.ac.uk/ena/browser/view/ERR12318592) · [`ERR12318595`](https://www.ebi.ac.uk/ena/browser/view/ERR12318595) · [`ERR10168729`](https://www.ebi.ac.uk/ena/browser/view/ERR10168729) · [`ERR10168727`](https://www.ebi.ac.uk/ena/browser/view/ERR10168727) · [`ERR11814105`](https://www.ebi.ac.uk/ena/browser/view/ERR11814105) …

<details>
<summary>展开全部 35 条公开数据 Accession</summary>

[`SRR35595710`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35595710) · [`ERR12318592`](https://www.ebi.ac.uk/ena/browser/view/ERR12318592) · [`ERR12318595`](https://www.ebi.ac.uk/ena/browser/view/ERR12318595) · [`ERR10168729`](https://www.ebi.ac.uk/ena/browser/view/ERR10168729) · [`ERR10168727`](https://www.ebi.ac.uk/ena/browser/view/ERR10168727) · [`ERR11814105`](https://www.ebi.ac.uk/ena/browser/view/ERR11814105) · [`ERR14749924`](https://www.ebi.ac.uk/ena/browser/view/ERR14749924) · [`ERR12737307`](https://www.ebi.ac.uk/ena/browser/view/ERR12737307) · [`SRR24899270`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24899270) · [`SRR24899278`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24899278) · [`ERR13994832`](https://www.ebi.ac.uk/ena/browser/view/ERR13994832) · [`ERR13999147`](https://www.ebi.ac.uk/ena/browser/view/ERR13999147) · [`SRR41446015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41446015) · [`SRR41446350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41446350) · [`ERR14749958`](https://www.ebi.ac.uk/ena/browser/view/ERR14749958) · [`SRR26955529`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26955529) · [`SRR33549786`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33549786) · [`ERR12921345`](https://www.ebi.ac.uk/ena/browser/view/ERR12921345) · [`SRR26955432`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26955432) · [`ERR14048102`](https://www.ebi.ac.uk/ena/browser/view/ERR14048102) · [`SRR11206360`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11206360) · [`SRR37980781`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37980781) · [`SRR21879206`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21879206) · [`SRR21879205`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21879205) · [`ERR14048091`](https://www.ebi.ac.uk/ena/browser/view/ERR14048091) · [`ERR14048092`](https://www.ebi.ac.uk/ena/browser/view/ERR14048092) · [`SRR13003944`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13003944) · [`ERR2216064`](https://www.ebi.ac.uk/ena/browser/view/ERR2216064) · [`SRR27317640`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27317640) · [`SRR27317666`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27317666) · [`SRR27317645`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27317645) · [`SRR11880677`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11880677) · [`ERR14842669`](https://www.ebi.ac.uk/ena/browser/view/ERR14842669) · [`ERR13654244`](https://www.ebi.ac.uk/ena/browser/view/ERR13654244) · [`ERR13650029`](https://www.ebi.ac.uk/ena/browser/view/ERR13650029)

</details>

### RNA 测序运行数据

用于检索组氨酸合成基因剪接位点的公共 RNA-seq 测序运行数据

**公开 Accession（共 12 条）**：[`SRR14295604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14295604) · [`SRR10257947`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10257947) · [`ERR14986724`](https://www.ebi.ac.uk/ena/browser/view/ERR14986724) · [`SRR21879160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21879160) · [`SRR3407161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3407161) · [`SRR3491882`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3491882) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR14295604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14295604) · [`SRR10257947`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10257947) · [`ERR14986724`](https://www.ebi.ac.uk/ena/browser/view/ERR14986724) · [`SRR21879160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21879160) · [`SRR3407161`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3407161) · [`SRR3491882`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3491882) · [`ERR13654243`](https://www.ebi.ac.uk/ena/browser/view/ERR13654243) · [`SRR499820`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR499820) · [`SRR12538881`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12538881) · [`ERR466683`](https://www.ebi.ac.uk/ena/browser/view/ERR466683) · [`PRJNA956119`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA956119) · [`PRJNA1231118`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1231118)

</details>

### EukProt v3 蛋白质组

用作外群的单细胞全动物及其他真核生物预测蛋白质组（EP00120、EP00123、EP00124、EP00125、EP00127、EP00128、EP01134、EP01135、EP01136、EP01137、EP00158、EP00160）

## 相关猜想推荐

- **[#36 — 某些蛭形轮虫可能通过自身基因组编码的完整莽草酸途径合成分支酸](../../08-animals-and-humans/c036/README.zh.md)** ([English](../../08-animals-and-humans/c036/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#286 — 水平转移可能曾反复将数千碱基 DNA 片段在珊瑚与海葵的不同科之间转移](../../06-mobile-dna/c286/README.zh.md)** ([English](../../06-mobile-dna/c286/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#33 — 部分石珊瑚可能编码细菌限制性内切酶 Eco29kI 的具有催化活性的同源蛋白](../../02-gene-editors/c033/README.zh.md)** ([English](../../02-gene-editors/c033/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#139 — 仅在动物中描述过的 EGF 重复序列木糖延伸型 O-葡萄糖基化可能也存在于酸杆菌中](../../07-cellular-complexity/c139/README.zh.md)** ([English](../../07-cellular-complexity/c139/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 49.1 KB | `2638cfec5725d8bb…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 50.9 KB | `72e40ceb19a6e470…` |
| [`figures/ev-hostdna-chart.svg`](./figures/ev-hostdna-chart.svg) | 证据/实验配图 | 26.1 KB | `300b54614fba6377…` |
| [`figures/ev-trees-chart.svg`](./figures/ev-trees-chart.svg) | 证据/实验配图 | 28.6 KB | `c1d364741a212c56…` |
| [`share.png`](./share.png) | 分享预览卡 | 37.3 KB | `a7acc337393e97c3…` |

</details>

## 学术引用格式

Claude (2026). *The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/35

```bibtex
@misc{cc_35_2026,
  author = {Claude},
  title = {{The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/35}
}
```
