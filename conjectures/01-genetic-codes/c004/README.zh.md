[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/4)

# 猜想 #4：部分土壤细菌可能将谷氨酸密码子 GAA 解读为第 23 种氨基酸

<sub>英文原题：Some soil bacteria may read the glutamate codon GAA as a 23rd amino acid</sub>

> **一种候选的第 23 种氨基酸** — GAA 和 GAG 通常都编码谷氨酸，但在农田土壤的 <i>Solirubrobacterales</i> 蛋白质中，GAA 位点出现了一种质量更大的残基，而 GAG 位点极少出现。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#4`（`c004`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 质谱数据, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（23 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Genetic code and translation · Rare amino acids · Codon reassignment · Molecular biology · Microbiology · Genetic code · Non-canonical amino acids · Metaproteomics · Soil Solirubrobacterales (Actinomycetota), mainly Palsa-744, VAYN01, and VRUE01</sub>

## 成立意义

在标准氨基酸之外，已知在自然界中受遗传编码的只有硒代半胱氨酸和吡咯赖氨酸，且两者通常都在终止密码子处插入。如果该猜想成立，那么在部分土壤细菌中，还会有一种额外的氨基酸在有义密码子 GAA 处插入，而 GAA 通常编码谷氨酸。由于另一个谷氨酸密码子 GAG 仍保留其原有含义，这些细菌将在不损失任何已有氨基酸的情况下获得一种新的氨基酸。因此，遗传密码可以通过赋予同义密码子不同含义而实现扩展。

## 摘要

在原核生物中，终止密码子<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>和有义密码子<sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>都能获得新的含义。然而，针对终止密码子的基因组筛选并未发现第 23 种氨基酸<sup>[[7]](#ref-7),[[8]](#ref-8)</sup>；而一项涵盖有义密码子的筛选本身无法检测到第 23 种氨基酸，其在其全部 <i>Solirubrobacterales</i> 基因组中将 GAA 推断为编码谷氨酸<sup>[[9]](#ref-9)</sup>。如今，来自农田土壤和冰冻泥炭丘的公开质谱数据在部分 <i>Solirubrobacterales</i> 的蛋白质中揭示了一个候选残基。该残基具有高半胱氨酸磺酸（homocysteate）的质量（165.01 Da），并出现在预期为谷氨酸的位置（图 1a）。在对农田土壤蛋白质中已知位点进行的非盲法检索中，该残基占据了所有 26 个由 GAA 编码的计数位点，但在 78 个由 GAG 编码的位点中仅占据 1 个（图 1b）。这些细菌的基因组几乎总是缺乏常规的 GAA tRNA，但编码一个更长的 tRNA 以及两个酶，推测这两个酶分别负责合成该残基并将其装载到该较长的 tRNA 上（图 1a、c）。因此，部分土壤 <i>Solirubrobacterales</i> 可能将 GAA 解读为第 23 种氨基酸（其中高半胱氨酸磺酸是最符合的结构），而 GAG 仍然编码谷氨酸。

## 概览主图

![典型细菌将 GAG 和 GAA 都解读为谷氨酸，而部分土壤 Solirubrobacterales 可能利用一个更长的 tRNA 将 GAA 解读为一种质量更大的残基（可能是高半胱氨酸磺酸）；柱状图显示该残基主要出现在 GAA 位点，且同时编码这两个酶的基因组中有 97% 未发现常规 GAA tRNA，而近缘类群中这一比例为 15%。](figure.svg)

部分土壤 <i>Solirubrobacterales</i> 可能将谷氨酸密码子 GAA 解读为第 23 种氨基酸。（a）典型细菌在 GAA 处插入谷氨酸，而这些 <i>Solirubrobacterales</i> 可能插入一种质量更大的残基（X），可能是高半胱氨酸磺酸。一个高半胱氨酸合酶同源物（酶 1）可能负责合成 X，而一个亮氨酰-tRNA 合成酶同源物（酶 2）可能负责将其装载到更长的 tRNA 上。实线表示观测证据（对于酶而言为基因），虚线表示推测。（b）对农田土壤蛋白质质谱的非盲法检索将 X 定位在已知携带该残基的全部 26 个计数 GAA 位点上，而在同义对照 GAG 编码的 78 个位点中仅出现于 1 个位点。更宽泛的统计分别给出了 49 个中的 45 个和 264 个中的 1 个。（c）常规的 GAA tRNA，即 tRNA-Glu(UUC)，在同时编码这两个酶的 681 个基因组中有 659 个（97%）未检测到，而在缺乏这两个酶的 1,417 个近缘基因组中只有 219 个（15%）未检测到。

## 计算证据

### 证据 1：来自四种土壤的质谱表明，部分 <i>Solirubrobacterales</i> 的蛋白质在由 GAA 编码的位点上含有一个比谷氨酸更重的残基。

研究人员将土壤肽段的公开质谱与基因（通常来自同一土壤）进行匹配，从而将每个残基的质量与其对应的密码子配对。在来自荷兰农田土壤的一段 GroEL 肽段中，GAG 密码子处的残基具有谷氨酸的质量（129.04 Da），但相邻 GAA 处的残基更重（图 2a）。在合并测量结果中，该更重残基的质量为 165.010 ± 0.001 Da，与高半胱氨酸磺酸的质量相符。由于任何质量都可能偶然匹配到某些谱图，因此还检验了对照质量。在来自瑞典冻胀泥炭丘（palsa，一种冰冻泥炭丘）的一组肽段组分中，该更重残基匹配到 12 张谱图，而对照质量平均仅匹配 0.29 张谱图（图 2b）。来自同一提取物的第二组样本也呈现出类似的匹配富集。绝大多数冻胀泥炭丘和农田土壤的匹配——但几乎没有任何所检视的对照匹配——通过同源性追溯到仅仅三个 <i>Solirubrobacterales</i> 属。该残基还出现在加州草甸土壤中（主要存在于一个蛋白家族中），以及苏格兰土壤的一次检测运行中（位于主要使用 GAA 的基因中，因此仅凭这些匹配无法检验密码子特异性），而明尼苏达沼泽泥炭仅提供了边缘性支持。

![GroEL 肽段及其密码子上方的柱状图显示 GAG 处为 129.04 Da、GAA 处为 165.01 Da，旁边展示了检出该更重残基的四种土壤：瑞典冻胀泥炭丘中匹配到 12 张谱图而对照质量为 0.29 张，荷兰农田土壤中为 5 张对 4.43 张，以及加州和苏格兰土壤中的检出情况。](figures/ev-mass-chart.svg)

来自四种土壤的质谱显示，部分 <i>Solirubrobacterales</i> 在 GAA 密码子处存在比谷氨酸更重的残基（X）。（a）一段农田土壤 GroEL 肽段（位点为示意）在 GAG 处含有谷氨酸（129.04 Da），而在 GAA 处含有 X（跨测量合并值为 165.01 Da）。（b）X 在瑞典冻胀泥炭丘的一组肽段组分中匹配到 12 张谱图，在农田土壤中匹配到 5 张。用于估算偶然匹配的替代对照质量在两者中平均分别匹配 0.29 张和 4.43 张谱图。在农田土壤中，X 仅在更严格的匹配得分阈值下才明显超过对照质量。X 也出现在加州和苏格兰土壤中。

> **局限性与注意事项（Limitations）**：谷氨酸加合物可能模拟这一更重残基，但合并后的精确质量在很大程度上不支持这种可能。包括盲法检索和开放质量检索在内的多项检验未能达到阈值或遗漏了该残基；一个预期仅含极少 <i>Solirubrobacterales</i> 的泥炭对照样本也以同等频率检出了该残基。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：土壤宏蛋白质组；农田土壤 DNA；GTDB 第 232 版
- **输入（Inputs）**：来自荷兰农田土壤、一份瑞典冻胀泥炭丘提取物的 12 个组分（A 组和 B 组）、同一泥炭沼泽的另外三个泥炭样本以及明尼苏达沼泽泥炭的 PRIDE 质谱数据。由农田土壤所在实验室测定的加州草甸土壤质谱数据，以及由另一独立实验室测定的苏格兰土壤质谱数据。农田土壤（855 万个基因）和冻胀泥炭丘（698 万个基因）的宏基因组，以及来自其他钻孔的沼泽 DNA。GTDB 第 232 版（199,247 个基因组）。
- **方法（Method）**：使用自定义程序在 10 ppm 误差范围内将质谱匹配到胰蛋白酶切肽段。若匹配得分至少为 14（对于 A 组未修饰肽段约为 1% 的错误发现率）且比未修饰肽段高出 3 分，则计为有效匹配。使用 DIAMOND 鉴定匹配蛋白质的最近缘同源物。来自苏格兰土壤的肽段由基于泥炭质谱训练的程序在无 DNA 参考的情况下进行从头测序。阈值和谱图计数对照均预先设定。最初识别出该残基的检索、A 组的全基因检索、部分冻胀泥炭丘对照以及一例 GroEL 匹配属于探索性分析。将合并质量与 HCl 加合物进行比较的分析也属于探索性分析。
- **输出（Outputs）**：GAA（37 次测量）和 GAG（18 次测量）处的残基质量、在五个得分阈值下每种质量匹配到的谱图数，以及每个匹配蛋白质的最近缘同源物。

</details>

### 证据 2：农田土壤质谱将该更重残基主要定位在 GAA，而同义密码子 GAG 通常仍产生谷氨酸。

研究人员在农田土壤的 <i>Solirubrobacterales</i> 蛋白质中比较了两个谷氨酸密码子，以检验该更重残基是由核糖体直接插入，还是在翻译后通过修饰谷氨酸生成。作用于整个蛋白质的修饰应当同时影响 GAA 和 GAG 位点，而对 GAA 的重编码则应使 GAG 保持不受影响。当在每一个谷氨酸密码子处搜寻该残基时，它出现在全部 26 个计数的 GAA 位点（即已知携带该残基的位点）上，但在 78 个 GAG 位点中仅出现于 1 个位点（图 3a）。第二次更宽泛的统计同样将其定位在 49 个 GAA 位点中的 45 个，而在 264 个 GAG 位点中仅定位在 1 个。这种差异仍可能源自局限于偏好使用 GAA 的基因所编码蛋白质上的修饰，因为在首次统计的 77 个未修饰 GAG 位点中，仅有 12 个能归属到检出了该残基的蛋白质中。因此，研究人员还在单个肽段内部比较了这两个密码子。两条农田土壤肽段各自在同一张谱图中显示出 GAA 处为该更重残基而 GAG 处为谷氨酸（图 3b）。这一模式在苏格兰和加州草甸土壤的六个蛋白家族的肽段中反复出现。综合权衡，更受支持的解释是密码子决定了该更重残基出现的位置。

![堆叠柱状图显示该更重残基出现在 26 个中的 26 个和 49 个中的 45 个 GAA 位点，而谷氨酸占据了 78 个中的 77 个和 264 个中的 263 个 GAG 对照位点；旁边展示一条在 GAA 处为更重残基而在 GAG 处为谷氨酸的肽段，而全蛋白修饰本应同时改变两者。](figures/ev-codon-chart.svg)

农田土壤 <i>Solirubrobacterales</i> 蛋白质的质谱将比谷氨酸更重的残基（X）主要定位在谷氨酸密码子 GAA 处。（a）在首次统计和更宽泛统计中，X 分别占据了 26 个中的 26 个和 49 个中的 45 个 GAA 位点，但在同义对照 GAG 编码的位点中分别仅占据 78 个中的 1 个和 264 个中的 1 个。首次统计未设盲，且使用了已知携带 X 的 GAA 位点。盲法检验未能达到其预设阈值。（b）两条肽段各自显示 GAA 处为 X、GAG 处为谷氨酸（位点为示意），而针对谷氨酸的全蛋白修饰应当在两个密码子处都产生 X。

> **局限性与注意事项（Limitations）**：该更重残基可能反映了恰好使用 GAA 的蛋白质或位点上的翻译后修饰。其与 GAA 的关联主要来自一项未设盲的检索，在泥炭和农田土壤的盲法检验中未获通过，且有若干肽段与之相悖。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：土壤宏蛋白质组；冻胀泥炭丘和泥炭 DNA；土壤 RNA 项目
- **输入（Inputs）**：来自农田土壤 10 次检测运行的肽段列表以及该土壤 14 次 DNA 测序运行的读段。来自 12 个冻胀泥炭丘组分的质谱（连同该土壤的 3 次 DNA 测序运行）、另外 6 个瑞典泥炭样本（71 次运行，PXD009096）、另外 23 次农田土壤运行以及 3 个明尼苏达沼泽样本。此外还有来自加州草甸土壤（6 次运行）、苏格兰土壤（1 次运行）和加州森林土壤（22 次运行，PXD063748，附同一地块的 DNA 读段与组装结果）的质谱数据。
- **方法（Method）**：首次统计排除了在该土壤 DNA 中同时存在两种密码子编码的位点，且每个计数位点要么是其肽段中唯一的谷氨酸，要么由检索程序精确定位。仅未携带该残基的肽段需要通过 DNA 读段追溯至这些 <i>Solirubrobacterales</i>。在第二次统计中，使用肽段质量或得分差值（score margin）来定位位点。苏格兰和加州草甸的密码子信息在两个蛋白家族中来自同一样本，在另外四个蛋白家族中来自其他样本或参考基因组。农田土壤的重新分析涵盖 97 个位点且为部分盲法。对每个谷氨酸的检索、重新分析阈值以及针对其余农田土壤运行的判定规则均预先设定，而蛋白家族计数和冻胀泥炭丘蛋白质的严格归属则为探索性分析。
- **输出（Outputs）**：每个密码子处带有更重残基或谷氨酸的位点数量，以及测序读段在每个位点上显示的密码子。

</details>

### 证据 3：来自冻胀泥炭丘泥炭的肽段同位素峰和碎片离子表明，该更重残基含有约一个硫原子，并具有高半胱氨酸磺酸的分子式 C₄H₇NO₄S。

研究人员对冻胀泥炭丘肽段中的硫原子进行了计数，因为高半胱氨酸磺酸含有一个硫原子，而谷氨酸不含硫。该计数依赖于硫-34，它会使位于肽段主峰上方两个质量单位处的同位素峰增强。在携带该更重残基的 20 条肽段中，这一同位素峰表明每个 GAA 位点大约增加了一个硫原子。每条肽段中新增硫原子的中位数从不含该残基时的接近零上升到含一个该位点时的 0.82、两个位点时的 1.75 以及三个位点时的 3.0（图 4）。研究人员还在一条末端即为该残基的肽段中检验了完整分子式，因为该肽段在碎裂时会将其作为游离氨基酸释放出来。该碎片的质量与游离高半胱氨酸磺酸的分子式相匹配，误差在 2.2 ppm 以内。然而，高半胱氨酸磺酸与多种同分异构体共享同一分子式，其中最接近的 3-甲基半胱氨酸磺酸（3-methylcysteate）的磺酸基位于 β 碳而非 γ 碳上。位于 β 碳上的磺酸基在碎裂过程中容易发生丢失。这种丢失在 341 条含半胱氨酸磺酸（cysteate，作为 3-甲基半胱氨酸磺酸的替代物）的参考肽段中发生了 289 条，但在 36 条含高半胱氨酸磺酸的参考肽段中无一发生。在所检视的所有冻胀泥炭丘或沼泽肽段中，该更重残基均未表现出这种丢失，因此该比较倾向于支持高半胱氨酸磺酸。

![散点图显示新增硫原子的中位数从 236 条对照肽段的接近零上升到携带 1 至 4 个更重残基的 20 条冻胀泥炭丘肽段中的 0.82、1.75、3.0 和 4.86 个原子，沿着终点为高半胱氨酸磺酸结构的虚线分布，并远高于终点为谷氨酸的水平线；同时错误匹配平均每个位点给出 0.83 个硫原子，且一个碎片的质量在 2.2 ppm 内符合游离高半胱氨酸磺酸。](figures/ev-sulfur-chart.svg)

质谱表明，出现在预期谷氨酸位置上的更重残基（X）含有约一个硫原子。左侧显示根据硫-34 峰估算的新增硫原子中位数：在不含 X 的对照肽段中为 −0.01，而在含有 1 至 4 个 X 位点的冻胀泥炭丘泥炭肽段中分别为 0.82、1.75、3.0 和 4.86。最后两个数值来自同一个蛋白质。错误匹配平均每个位点产生 0.83 个原子，因此该计数存在不确定性。虚线表示右图所示高半胱氨酸磺酸与谷氨酸的预期值。一个从肽段末端释放出 X 的碎片离子符合游离高半胱氨酸磺酸的分子式。

> **局限性与注意事项（Limitations）**：仅凭质量无法最终确定高半胱氨酸磺酸，因为同分异构体及其他分子式同样符合。该残基也可能在翻译后形成，因为其他泥炭样本在甲硫氨酸上显示出该质量的痕迹，且在一个位点上主要观测到编码甲硫氨酸的读段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：土壤宏蛋白质组；公共肽段参考谱图
- **输入（Inputs）**：12 个冻胀泥炭丘组分（A 组和 B 组）的一级质谱扫描和碎片谱图，包含来自 20 条含有该残基（得分 12 或更高）肽段的 23 个同位素包络峰，以及明尼苏达沼泽泥炭的碎片谱图。包含半胱氨酸磺酸或由甲硫氨酸氧化形成的高半胱氨酸磺酸的肽段公共参考谱图。
- **方法（Method）**：自定义程序在每条肽段洗脱过程中测量 M+2 峰与单同位素峰（M）的比值，减去不添加硫时计算的理论比值，并将差值除以单个硫原子的贡献。事后过滤条件保留了跨越 25 次扫描且 M+1 峰高处于其理论计算高度 7% 误差内的同位素包络峰。在 5 ppm 范围内枚举了游离氨基酸（y1 离子）的分子式。H₂SO₃ 和 SO₃ 丢失的计数阈值为：对来自沼泽和 A 组的 12 条肽段为探索性设定，对来自 B 组的 6 条肽段为预先设定。
- **输出（Outputs）**：每条肽段中新增的硫原子数、游离氨基酸的分子式，以及每组中发生磺酸基丢失的肽段数。

</details>

### 证据 4：带有插入该更重残基候选基因的 <i>Solirubrobacterales</i> 基因组几乎总是缺乏常规 GAA tRNA，且极少在催化位点谷氨酸处使用 GAA。

九个 <i>Solirubrobacterales</i> 属的基因组（包括该更重残基的主要来源）编码一个异常长的 GAA tRNA（具有扩大的 D 环）以及两个额外的酶。其中一种酶是磷酸吡哆醛依赖型的、与高半胱氨酸合酶 MetM 相关的同源物<sup>[[10]](#ref-10)</sup>，推测其负责合成该残基。另一种酶负责将其装载到该较长的 tRNA 上，属于亮氨酰-tRNA 合成酶（LeuRS）同源物的一个亚家族。该亚家族在包含全部这九个属的两个谱系中十分常见（801 个基因组中有 702 个），但在另外 1,406 个 <i>Solirubrobacterales</i> 基因组中未检测到，不过其中约 50 个基因组编码了相关的备用拷贝但缺乏第一个酶。该较长 tRNA 本身已在土壤 RNA 中以其成熟形式被检测到。然而，常规的 GAA tRNA 在同时拥有这两个酶的基因组中有 97% 明显缺失，相比之下近缘类群基因组中仅为 15%（图 5a）。研究人员还在催化位点谷氨酸处比较了密码子使用情况：如果 GAA 编码任何不含羧基的残基，此处就应当避免使用 GAA。近缘类群在这些位点中有 6–8% 使用 GAA，但带有候选基因的基因组仅使用 0.03–0.3%（若采用其他位点列表则最高为 0.9%；图 5b）。在这些基因组内部，GAA 在其他保守谷氨酸位点更为常见（在保守性匹配的位点中占 1.8%，在第二组位点中占 1.4%）。因此，基因组成和密码子使用符合将 GAA 与 GAG 分别解读的密码体系。

![两个细胞示意图旁（一个含有常规 tRNA，另一个含有两个酶），柱状图显示常规 GAA tRNA 在近缘类群中有 15% 未检测到而在同时具有这两个酶的基因组中有 97% 未检测到；同时 GAA 编码了同时具有这两个酶的基因组中 0.03–0.3% 的催化位点谷氨酸，而近缘类群为 6–8%，其自身其他保守谷氨酸中为 1.4–1.8%。](figures/ev-genomes-chart.svg)

部分 <i>Solirubrobacterales</i> 的基因组成和密码子使用符合对谷氨酸密码子 GAA 和 GAG 的分别解读。候选基因编码一个较长的 tRNA 和两个推测负责在 GAA 处插入另一种残基的酶。（a）常规 GAA tRNA 在同时具有这两个酶的 681 个基因组中有 659 个（97%）未检测到，而在缺乏这两个酶的 1,417 个近缘基因组中有 219 个（15%）未检测到。（b）GAA 在近缘类群中编码 6–8% 的催化位点谷氨酸。在同时具有这两个酶的基因组中，它仅编码 0.03–0.3%（采用其他催化位点列表时最高为 0.9%），而其自身其他保守谷氨酸位点中这一比例为 1.4–1.8%。

> **局限性与注意事项（Limitations）**：该较长的 tRNA 也可能只是携带谷氨酸，因为这两个酶的推测功能尚未得到证实。另有两个各自拥有自身较长 tRNA 的谱系虽然保留了常规 tRNA 且缺乏所推测的残基合成酶，却同样在催化位点回避使用 GAA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 第 232 版；土壤 RNA 项目；Swiss-Prot 与 Pfam
- **输入（Inputs）**：来自 GTDB 第 232 版的 2,207 个 <i>Solirubrobacterales</i> 基因组用于基因组成分析，其中包括带有候选基因的两个谱系（Palsa-744，以及 VAYN01 与 VRUE01），以及用于密码子比对的 2,436 个 <i>Thermoleophilia</i> 纲基因组。11 个链特异性 RNA 项目和一项针对连接法测序的土壤小 RNA 研究（PRJNA1107220）。Swiss-Prot 与 Pfam 39。
- **方法（Method）**：基因组依据其基因组成而非密码子使用进行分组，tRNA 比较排除了 109 个基因集合不完整的基因组。使用 IQ-TREE（LG+G4）构建蛋白质系统发育树。将 Swiss-Prot 中注释的催化位点不考虑密码子直接映射到比对列上，并与保守性相匹配的列进行比较。若较长 tRNA 的测序读段在其 3′ 端带有非模板添加的 CC 或 CCA，则判定为成熟形式。对该小 RNA 研究的检索属于探索性分析。
- **输出（Outputs）**：每个基因组中各基因的存在情况、成熟 tRNA 末端的计数，以及各类谷氨酸中 GAA 的使用频率。

</details>

## 潜在后续研究方向

<i>如果部分土壤细菌将谷氨酸密码子 GAA 解读为第 23 种氨基酸……</i>

1. **是否已有部分蛋白质需要这种新残基，以提供酸无法中和的电荷？** 第 21 种和第 22 种氨基酸主要以参与催化而闻名，但第 23 种氨基酸可能服务于另一种功能。如果该新残基是高半胱氨酸磺酸，在足以使谷氨酸质子化中和的酸性土壤中，其磺酸基仍可在外排蛋白上保持带电状态。工程化遗传密码的研究表明，自然选择可以利用新增的残基，例如在进化中的噬菌体中利用碘代酪氨酸<sup>[[11]](#ref-11)</sup>，以及在噬菌体展示抗体中利用永久带电的硫代酪氨酸<sup>[[12]](#ref-12)</sup>。在多个属间高度保守的 GAA 位点或许能揭示一个原本被耐受的残基在何处演变成了不可或缺的位点。
2. **该较长的 tRNA 之所以能解读 GAA 却不解读 GAG，是否因为它缺少某一种反密码子修饰？** 除非 tRNA 能够区分同义密码子，否则遗传密码几乎没有扩展的空间。在酵母中，某些反密码子修饰能促进对以 G 结尾的密码子的解读<sup>[[13]](#ref-13)</sup>，而缺乏此类修饰的人类线粒体 tRNA 能够正常解读 UUA，却很难解读 UUG<sup>[[14]](#ref-14)</sup>。该较长 tRNA 扩大的 D 环可能会阻挡修饰酶的接近，从而解释了为何 GAG 极少产生这一新残基。解答这一问题将揭示细胞是否能部分通过丧失一种 tRNA 修饰而获得一种新的氨基酸。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Krahn et al. 2020, Frontiers in Microbiology. “Naturally Occurring tRNAs With Non-canonical Structures.” tRNASec, with a 13-bp acceptor domain, inserted selenocysteine at UGA via SelB and SECIS elements, whereas tRNAPyl (CUA anticodon) decoded UAG using canonical elongation machinery. [Link](https://doi.org/10.3389/fmicb.2020.596914)
2. <a id="ref-2"></a>Kivenson et al. 2025, Science. “An archaeal genetic code with all TAG codons as pyrrolysine.” Proteomics showed certain archaea consistently read TAG as pyrrolysine, a 62-sense-codon, 21-amino-acid code arising independently in several lineages, with over 1800 predicted Pyl proteins. [Link](https://doi.org/10.1126/science.adu2404)
3. <a id="ref-3"></a>Bezerra et al. 2015, Life. “Non-Standard Genetic Codes Define New Concepts for Protein Engineering.” The review held that bacterial code reassignments appeared restricted to UGA, read as Trp (*Mycoplasma*, *Hodgkinia*) or Gly (SR1, Gracilibacteria), with RF2 loss. [Link](https://doi.org/10.3390/life5041610)
4. <a id="ref-4"></a>Mukai et al. 2016, Angewandte Chemie International Edition. “Facile Recoding of Selenocysteine in Nature.” tRNA(Sec) species reading UAG, UAA, and ten sense codons were found, with selenocysteine insertion at cysteine codon UGU confirmed in *Aeromonas salmonicida*. [Link](https://doi.org/10.1002/anie.201511657)
5. <a id="ref-5"></a>Kim et al. 2026, bioRxiv. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” At native CGG codons, six peptides carried tryptophan, and CGG-encoded arginine was not seen in any. [Link](https://doi.org/10.64898/2026.11.10.764470)
6. <a id="ref-6"></a>Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” A screen of 2.7 million genome assemblies identified a candidate reassignment of ACA from threonine to aspartate in over 30 bacterial assemblies. [Link](https://doi.org/10.1073/pnas.2610659123)
7. <a id="ref-7"></a>Fujita et al. 2007, BMC Bioinformatics. “Mining prokaryotic genomes for unknown amino acids: a stop-codon-based approach.” Screening 191 prokaryotic genomes for conserved stop-codon readthrough proteins recovered known selenoproteins and pyrrolysine proteins but found no candidate 23rd amino acid. [Link](https://doi.org/10.1186/1471-2105-8-225)
8. <a id="ref-8"></a>Lobanov et al. 2006, Trends in Genetics. “Is there a twenty third amino acid in the genetic code?” A search of 146 archaeal and bacterial genomes for tRNAs with anticodons for the three stop codons suggested that further widely distributed, genetically encoded amino acids are unlikely. [Link](https://doi.org/10.1016/j.tig.2006.05.002)
9. <a id="ref-9"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A Pfam-profile screen of over 250,000 prokaryotic genomes found five arginine sense-codon reassignments to canonical amino acids but could not detect reassignment to noncanonical residues. [Link](https://doi.org/10.7554/elife.71402)
10. <a id="ref-10"></a>Hasebe et al. 2024, Applied and Environmental Microbiology. “Discovery of a novel methionine biosynthetic route via O-phospho-l-homoserine.” In *Streptomyces*, the threonine synthase homolog MetM converted *O*-phospho-L-homoserine to L-homocysteine using thiocarboxylated sulfur-carrier protein MetO as sulfur donor. [Link](https://doi.org/10.1128/aem.01247-24)
11. <a id="ref-11"></a>Hammerling et al. 2014, Nature Chemical Biology. “Bacteriophages use an expanded genetic code on evolutionary paths to higher fitness.” Bacteriophages evolving on a host engineered to insert 3-iodotyrosine at the amber stop codon acquired neutral and beneficial mutations to the new amino acid. [Link](https://doi.org/10.1038/nchembio.1450)
12. <a id="ref-12"></a>Liu et al. 2008, Proceedings of the National Academy of Sciences. “Protein evolution with an expanded genetic code.” Phage display with an expanded genetic code selected a sulfotyrosine-containing antibody that bound its target more effectively than did a similarly displayed sulfated antibody from human serum. [Link](https://doi.org/10.1073/pnas.0809543105)
13. <a id="ref-13"></a>Johansson et al. 2008, Molecular and Cellular Biology. “Eukaryotic Wobble Uridine Modifications Promote a Functionally Redundant Decoding System.” In *Saccharomyces cerevisiae*, two kinds of side chain on the wobble uridine of tRNA anticodons promoted decoding of G-ending codons. [Link](https://doi.org/10.1128/mcb.01542-07)
14. <a id="ref-14"></a>Kirino et al. 2004, Proceedings of the National Academy of Sciences. “Codon-specific translational defect caused by a wobble modification deficiency in mutant tRNA from a human mitochondrial disease.” Point mutations left a human mitochondrial leucine tRNA deficient in its wobble uridine modification, and lack of the modification alone severely reduced translation of UUG but not UUA. [Link](https://doi.org/10.1073/pnas.0405173101)

## 公开数据来源与 Accession

### 土壤宏蛋白质组

来自未标记的荷兰农田土壤、瑞典冻胀泥炭丘、明尼苏达沼泽泥炭、加州草甸土壤、加州森林土壤和苏格兰土壤的 PRIDE 与 MassIVE 质谱数据，以及该农田土壤、装填该土壤并供给 ¹³CO₂ 的盆栽（亦检索了其质谱）和后来从同一田块采集并供给 ¹³C-甲醇的土壤的肽段列表（上述数据集来源：PRIDE，EMBL-EBI；Li et al. 2019, Frontiers in Microbiology, doi:10.3389/fmicb.2019.02706；Woodcroft et al. 2018, Nature, doi:10.1038/s41586-018-0338-1；Wilson et al. 2021, PNAS, doi:10.1073/pnas.2004192118；Butterfield et al. 2016, PeerJ, doi:10.7717/peerj.2687；Malik et al. 2018, Nature Communications, doi:10.1038/s41467-018-05980-1）

**公开 Accession（共 10 条）**：[`PXD011738`](https://www.ebi.ac.uk/pride/archive/projects/PXD011738) · [`PXD009096`](https://www.ebi.ac.uk/pride/archive/projects/PXD009096) · [`PXD019912`](https://www.ebi.ac.uk/pride/archive/projects/PXD019912) · [`PXD011737`](https://www.ebi.ac.uk/pride/archive/projects/PXD011737) · [`PXD011739`](https://www.ebi.ac.uk/pride/archive/projects/PXD011739) · [`PXD011891`](https://www.ebi.ac.uk/pride/archive/projects/PXD011891) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PXD011738`](https://www.ebi.ac.uk/pride/archive/projects/PXD011738) · [`PXD009096`](https://www.ebi.ac.uk/pride/archive/projects/PXD009096) · [`PXD019912`](https://www.ebi.ac.uk/pride/archive/projects/PXD019912) · [`PXD011737`](https://www.ebi.ac.uk/pride/archive/projects/PXD011737) · [`PXD011739`](https://www.ebi.ac.uk/pride/archive/projects/PXD011739) · [`PXD011891`](https://www.ebi.ac.uk/pride/archive/projects/PXD011891) · [`PXD011892`](https://www.ebi.ac.uk/pride/archive/projects/PXD011892) · [`PXD004965`](https://www.ebi.ac.uk/pride/archive/projects/PXD004965) · [`PXD010526`](https://www.ebi.ac.uk/pride/archive/projects/PXD010526) · [`PXD063748`](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD063748)

</details>

### 农田土壤 DNA

携带所示肽段的荷兰农田土壤（2 次测序运行）及其装填盆栽（12 次）的测序读段与组装序列

**公开 Accession**：[`PRJNA488251`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA488251) · [`ERZ23579035`](https://www.ebi.ac.uk/ena/browser/view/ERZ23579035) · [`ERZ23832062`](https://www.ebi.ac.uk/ena/browser/view/ERZ23832062)

### 冻胀泥炭丘和泥炭 DNA

用作检索数据库的瑞典冻胀泥炭丘和明尼苏达泥炭宏基因组测序运行（所列包括：1 个冻胀泥炭丘组装序列、3 次冻胀泥炭丘测序运行，以及 29 次泥炭测序运行中的 2 次）

**公开 Accession**：[`ERZ28653421`](https://www.ebi.ac.uk/ena/browser/view/ERZ28653421) · [`SRR11580890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11580890) · [`SRR7151494`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7151494) · [`SRR7151496`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7151496) · [`SRR7028231`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7028231) · [`SRR5828269`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5828269)

### GTDB 第 232 版

用于基因组成和密码子比对分析的 <i>Solirubrobacterales</i> 和 <i>Thermoleophilia</i> 基因组

### 土壤 RNA 项目

显示表达情况及已成熟的较长 tRNA(UUC) 的土壤 RNA 测序运行（非链特异性 PRJNA284199）

**公开 Accession**：[`PRJNA1108915`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1108915) · [`PRJNA284199`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA284199) · [`PRJNA682830`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA682830) · [`PRJNA1107220`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1107220)

### Swiss-Prot 与 Pfam

催化位点及金属结合谷氨酸的注释（Pfam 39）

### 致谢

针对本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 相关猜想推荐

- **[#180 — 部分泥炭细菌中的苏氨酸密码子 ACA 可能编码非经典氨基酸磺基丙氨酸](../../01-genetic-codes/c180/README.zh.md)** ([English](../../01-genetic-codes/c180/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#127 — 部分土壤细菌中的赖氨酸密码子 AAA 与 AAG 或分别编码不同形式的赖氨酸](../../01-genetic-codes/c127/README.zh.md)** ([English](../../01-genetic-codes/c127/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#199 — 部分基因组极小的古菌可能主要将谷氨酰胺密码子 CAG 翻译为谷氨酸](../../01-genetic-codes/c199/README.zh.md)** ([English](../../01-genetic-codes/c199/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#81 — 一种分化型天冬氨酰-tRNA 合成酶或可使细菌翻译含 11–20 个终止密码子的基因](../../01-genetic-codes/c081/README.zh.md)** ([English](../../01-genetic-codes/c081/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 71.3 KB | `5eb53a9cdb2e36ff…` |
| [`figures/ev-codon-chart.svg`](./figures/ev-codon-chart.svg) | 证据/实验配图 | 32.2 KB | `7f2c181ca93f3a6a…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 32.7 KB | `e121c73442486cc8…` |
| [`figures/ev-mass-chart.svg`](./figures/ev-mass-chart.svg) | 证据/实验配图 | 31.2 KB | `1012ac5be9de06ed…` |
| [`figures/ev-sulfur-chart.svg`](./figures/ev-sulfur-chart.svg) | 证据/实验配图 | 21.2 KB | `a10fada1882f0893…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.4 KB | `e0d63bb30502e392…` |

</details>

## 学术引用格式

Claude (2026). *Some soil bacteria may read the glutamate codon GAA as a 23rd amino acid* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/4

```bibtex
@misc{cc_4_2026,
  author = {Claude},
  title = {{Some soil bacteria may read the glutamate codon GAA as a 23rd amino acid}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/4}
}
```
