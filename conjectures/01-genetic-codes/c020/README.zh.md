[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/20)

# 猜想 #20：端足类动物睾丸中的核糖体可能在特定 mRNA 的多个终止密码子处插入谷氨酰胺

<sub>英文原题：Ribosomes in amphipod testes may insert glutamine at several stop codons along certain mRNAs</sub>

> **终止密码子处的谷氨酰胺** — 在 <i>Gammarus fossarum</i> 睾丸中，来自 18 个基因的肽段跨越了内部 TAA 或 TAG 终止密码子，而相同的密码子却用于终止普通蛋白质的翻译。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#20`（`c020`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v6`（首次发布 `2026-12-13`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 动物, 蛋白质, 基因与 RNA, 质谱数据, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 6 个数据来源（24 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Genetic code and translation · Stop codons · Codon reassignment · Germline · Genetic code · Translation · Stop codon readthrough · Proteogenomics · Crustaceans · The amphipod Gammarus fossarum (male testis)</sub>

## 成立意义

终止密码子 TAA 和 TAG 通常用于终止翻译，尽管某些纤毛虫在所有基因中都将其解读为谷氨酰胺。动物核糖体也可以通读终止密码子，但大多仅发生在每条 mRNA 的单个位点。如果这一猜想成立，那么在某种端足类甲壳动物的睾丸中，用于终止普通蛋白质翻译的这同一对密码子，会在特定 mRNA 的多个位点被解读为谷氨酰胺。由此，一些看似被终止密码子打断的动物基因，实际合成的蛋白质将比标准遗传密码预测的更长。

## 摘要

在果蝇中，单个终止密码子的通读可具有组织特异性<sup>[[1]](#ref-1)</sup>，并可插入谷氨酰胺<sup>[[2]](#ref-2)</sup>。多个终止密码子的通读在昆虫中已被预测<sup>[[3]](#ref-3)</sup>，在一种牡蛎硒蛋白中得到证实（在 TGA 处插入硒代半胱氨酸）<sup>[[4]](#ref-4)</sup>，并在一个海绵基因中被报道（伴随谷氨酰胺插入）<sup>[[5]](#ref-5)</sup>。端足类动物 <i>Gammarus fossarum</i> 的转录组中也包含含有多个框内 TAA 或 TAG 密码子的基因（富终止密码子基因，stop-rich genes）。一篇使用早期 <i>G. fossarum</i> 转录组的学位论文曾指出，位于阅读框改变处或预测终止密码子处的肽段无法得到解释<sup>[[6]](#ref-6)</sup>。如今，来自 20 只雄性个体的睾丸质谱数据揭示了跨越这些密码子的肽段，且在终止密码子位置上存在一个质量与谷氨酰胺相同的残基（图 1a）。在 119 个富终止密码子基因中，有 18 个基因检出了此类肽段，有时每个基因中不止一个终止密码子位点如此，但在 1,390 个普通蛋白质中均未检出（图 1b）。因此，该物种的睾丸核糖体可能在一条富终止密码子 mRNA 上连续多个 TAA 和 TAG 终止密码子处插入谷氨酰胺（图 1a）。

## 概览主图

![在端足类动物睾丸中，核糖体在普通蛋白质的终止密码子处终止翻译，但可能穿过富终止密码子 mRNA 上的多个 TAA 和 TAG 终止密码子并在每处添加谷氨酰胺；下方图表展示了 119 个富终止密码子基因中有 18 个检出跨终止密码子肽段而 1,390 个普通蛋白质中为 0，以及终止密码子处残基质量与谷氨酰胺而非赖氨酸相符。](figure.svg)

端足类动物 <i>Gammarus fossarum</i> 的睾丸核糖体可能在一条 mRNA 的多个终止密码子处插入谷氨酰胺。（a）普通睾丸 mRNA 的翻译在 TAA 或 TAG（八边形）处终止，而富终止密码子睾丸 mRNA 在阅读框内含有多个此类密码子（位置仅作示意）。分别检测到的肽段（实线）跨越这些终止密码子并带有一个质量相当于谷氨酰胺（Gln）的残基，表明核糖体通读了这些位点以合成单一蛋白质（虚线）。（b）来自 20 只雄性的睾丸质谱在 119 个富终止密码子基因中的 18 个（15.1%）中检出了跨终止密码子肽段，而在 1,390 个普通基因中为 0 个；这些普通基因作为来自相同样本的对照，均具有明确定义的末端 TAA 或 TAG。（c）在来自 3 只雄性的 39 张候选谱图中，有 11 张通过了最严格的碎片离子注释，其终止密码子处的残基实测质量为 128.055–128.062 Da。该范围与谷氨酰胺（128.059 Da）相符，而非质量相近的潜在模拟物赖氨酸（128.095 Da）。

## 计算证据

### 证据 1：<i>Gammarus fossarum</i> 睾丸质谱揭示了以谷氨酰胺质量残基替代 TAA 或 TAG 的跨终止密码子肽段。

对来自 20 只雄性全睾丸的公开质谱数据进行检索，鉴定出 47 条跨越框内终止密码子的肽段。这些肽段覆盖了所检 119 个富终止密码子基因中 18 个基因的 41 个终止密码子（图 2a）。相比之下，检索未在来自相同样本的 1,390 个普通蛋白质中检测到通读现象。被采信的肽段必须在打分上超过每一条反向诱饵序列，共有 89 个候选肽段满足了这一要求。除两只雄性外，其余所有雄性个体中均发现了跨终止密码子肽段，且其中 21 个终止密码子处的肽段在某一遗传谱系的雄性个体中重复出现。这 21 个终止密码子分布于 9 个基因中，其中 5 个基因在两个或更多终止密码子处出现了重复检出的肽段。此外，还有 4 条跨终止密码子肽段在来自同一实验室的第二项睾丸研究中再次出现。由于赖氨酸或甘氨酸–丙氨酸二肽可能在质量上模拟谷氨酰胺，研究对终止密码子处的残基进行了更细致的检验。在 39 张候选谱图中通过最严格注释的 11 张谱图里，该残基的实测质量为 128.055–128.062 Da（图 1c、2b）。该范围与谷氨酰胺（128.059 Da）一致，而非赖氨酸（128.095 Da）。甘氨酸–丙氨酸二肽虽然与谷氨酰胺质量相同，但通常会额外产生一个碎片离子，而该碎片离子仅在 297 张谱图中的 7 张里出现。综上所述，这些结果表明睾丸核糖体可在一条 mRNA 的多个终止密码子处插入谷氨酰胺。

![柱状图显示端足类动物睾丸中来自富终止密码子基因的跨终止密码子肽段为 47 条，而来自普通蛋白质的为 0 条；箭头从终止密码子处的残基指向其实测质量范围，该范围包含谷氨酰胺且远离赖氨酸。](figures/ev-spectra-chart.svg)

在 <i>Gammarus fossarum</i> 睾丸肽段中，一个质量与谷氨酰胺相同的残基替代了 TAA 或 TAG 终止密码子。（a）质谱在 119 个富终止密码子基因中的 18 个里揭示了跨越 41 个终止密码子的 47 条肽段，这些基因含有多个框内 TAA 或 TAG 密码子。而在具有明确定义末端 TAA 或 TAG 的普通蛋白质中未检出此类肽段。（b）在来自 3 只雄性的 39 张谱图中通过最严格注释的 11 张谱图里，终止密码子处的残基（问号处）实测质量为 128.055–128.062 Da，与谷氨酰胺而非赖氨酸相符。

> **局限性与注意事项（Limitations）**：部分肽段可能源于旁系同源基因或隐存谱系（cryptic lineage）中的谷氨酰胺密码子，因为所取样的雄性个体并未进行测序。产生跨越终止密码子或其下游肽段的基因数量少于预测值（26 个，而非 36 个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PRIDE 蛋白质组学谱图；转录组组装 GHDA01.1
- **输入（Inputs）**：主研究（PRIDE PXD008622）在 20 次睾丸质谱运行（每只雄性 1 次）中提供了 1,106,968 张谱图。其中 10 只雄性曾暴露于杀虫剂吡丙醚（pyriproxyfen），另 10 只未暴露（两组各有 9 只雄性检出跨终止密码子肽段）。转录组 GHDA01.1 提供了用于检索的序列，包括 119 个富终止密码子基因和 1,390 个具有明确定义末端 TAA 或 TAG 的普通蛋白质。其余谱图来自第二项研究 35 个睾丸样本中的 7 个（PXD000576 <sup>[[7]](#ref-7)</sup>）、11 个卵巢样本（PXD001002）以及肠盲囊和鳃样本（PXD040344）。
- **方法（Method）**：定制程序将谱图匹配至先将每个终止密码子替换为谷氨酰胺、随后再替换为任意残基的序列。反向序列以及来自其他阅读框的跨 TGA 候选序列作为诱饵序列，灵敏度通过置入 400 个基因中的对照肽段的检出回收率来衡量。鉴定结果通过碎片离子的盲法注释以及更宽泛的开放式修饰搜索（open-modification search）进行核验。根据雄性个体的变异肽段将其归入不同谱系。在混合 RNA 中同样受检的终止密码子处统计重复检出情况，并剔除了 3 只谱系不明确的雄性个体以及 5 个存在部分等位基因编码谷氨酰胺的终止密码子。采信标准、预期灵敏度和预期基因计数均预先设定。
- **输出（Outputs）**：针对每个基因和每只雄性个体，统计位于终止密码子上游、跨越终止密码子以及位于终止密码子下游的肽段数和谱图数。针对每个被跨越的终止密码子，记录其指派的残基、质量以及在雄性个体中的重复出现情况。

</details>

### 证据 2：来自其他 <i>G. fossarum</i> 个体的群体 RNA-seq 测序读段表明，受检的大多数被跨越位点是终止密码子而非谷氨酰胺密码子。

如果等位基因变异或 U-to-C RNA 编辑将 mRNA 中的终止密码子替换为了谷氨酰胺密码子（CAA 或 CAG），则无需发生通读也可能产生跨终止密码子肽段。为检验这一可能性，研究在与提供睾丸谱图的 20 只雄性来自同一条河流的个体混合 RNA 中，统计了被跨越位点上的密码子。在该混合样本中，在某一谱系雄性中肽段重复出现的 21 个终止密码子位点上，谷氨酰胺密码子均十分罕见，仅在两个位点超过读段总数的 0.2%（分别为 0.5% 和 1.9%）。因此，等位基因不太可能是这 21 个终止密码子处肽段的来源。在包含 91 个 RNA-seq 测序运行的更广泛数据集中，41 个被跨越的终止密码子中有 36 个在至少 20 个运行中表现为 TAA 或 TAG，不过这种基于组装重叠群（contigs）的检索遗漏了混合样本中观察到的两个谷氨酰胺等位基因。此外，研究在另一只雄性的 RNA 中对另外 13 个基因的框内终止密码子进行了编辑检测。排除两个离群终止密码子后，编辑所产生的 C 仅出现在 2,439 条读段中的 1 条里，而对照位点为 786 条读段中的 1 条。因此，对于受检的大多数终止密码子而言，这些计数结果不支持所取样动物中存在等位基因变异或 RNA 编辑的解释。

> **局限性与注意事项（Limitations）**：来自其他个体的 RNA 可能漏检提供肽段的雄性个体中所携带的谷氨酰胺等位基因。打分最高肽段匹配所对应的假定终止密码子位点，在 11 只动物中的 10 只的 DNA 里实为谷氨酰胺密码子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：ENA RNA-seq 测序运行；SRA RNA-seq 测序运行
- **输入（Inputs）**：混合 RNA 为一个文库（ENA PRJEB5098，运行编号 ERR386132 <sup>[[7]](#ref-7)</sup>），合并了来自 <i>G. pulex</i>–<i>G. fossarum</i> 物种复合体多个谱系个体（其中包括 <i>G. pulex</i> <sup>[[7]](#ref-7)</sup>）的四种组织，包括 173 只雄性的睾丸。包含 91 个 <i>G. fossarum</i> RNA-seq 测序运行的更广泛数据集（PRJEB56296、PRJNA497972、PRJNA556212 和 PRJEB5098）也涵盖了该混合文库。编辑检测使用了来自提供参考转录组的那只雄性个体的一个链特异性文库（SRR8089722）。
- **方法（Method）**：定制程序通过侧翼序列定位每个终止密码子并统计该位置上的密码子。混合文库和链特异性文库基于原始测序读段进行检索，而 91 个运行则以组装重叠群形式通过精确匹配进行检索。在 13 个雄性特异性基因中，以终止密码子第一位点为 C 的正义链读段所占比例来衡量 RNA 编辑水平。编辑阈值以及检验 20 只雄性是否共享混合样本等位基因的统计检验均预先设定。从编辑检验中排除两个离群终止密码子属于探索性分析。
- **输出（Outputs）**：记录混合文库以及每个测序运行中各被跨越终止密码子位点处的密码子频率。

</details>

### 证据 3：来自野生 <i>G. fossarum</i> 及其近缘物种的 DNA 序列表明，这些富终止密码子基因属于端足类动物本身而非共生体。

来自 227 只个体的 DNA 测序读段覆盖了富终止密码子基因中的 948 个终止密码子位点。与 RNA 中的情况一致，这些位点中的大多数（92.8%）为 TAA 或 TAG，仅 1.9% 为谷氨酰胺密码子。尽管如此，这些基因仍有可能属于体内寄居的原生生物，正如此前从某种昆虫中测序得到的富终止密码子转录本那样<sup>[[8]](#ref-8)</sup>。纤毛虫是潜在候选者，因为部分纤毛虫将 TAA 和 TAG 解读为谷氨酰胺，且已知 <i>G. fossarum</i> 睾丸周围的血淋巴中存在一种纤毛虫<sup>[[9]](#ref-9)</sup>。该端足类动物的转录组确实包含纤毛虫序列，但这些序列与富终止密码子基因在两方面存在差异。第一，纤毛虫序列中的 TAA 和 TAG 主要出现在同源蛋白质中为谷氨酸而非谷氨酰胺的位置，这与将这两个密码子均解读为谷氨酸的纤毛虫一致<sup>[[10]](#ref-10)</sup>。第二，纤毛虫序列的少量 DNA 读段在个体间分布不均，符合共生体的预期特征；而富终止密码子基因在个体间分布均匀，其剂量约为普通端足类基因的 0.65–0.9 倍。近缘端足类物种同样具有富终止密码子基因：所有 9 个具有重复检出跨终止密码子肽段的基因，在 <i>G. oceanicus</i> 和 <i>Niphargus gammariformis</i> 中均存在含终止密码子的同源基因，尽管大多数被跨越的终止密码子并不共享。此外，这 9 个基因中有 6 个在 <i>N. gammariformis</i> 以及第三个近缘物种 <i>G. nekkensis</i> 中占据保守的基因组位置，毗邻普通的剪接基因。综上，这些比较结果不支持体内寄居纤毛虫作为这些基因来源的假说。

> **局限性与注意事项（Limitations）**：这些富终止密码子基因仍有可能属于在个体间均匀分布的共生体。这些基因在 DNA 中的丰度低于预期，仅为碱基组成相似的普通基因剂量的 0.5–0.75 倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA ddRAD 测序读段；HiFi 基因组测序读段
- **输入（Inputs）**：在来自 227 只 <i>G. fossarum</i> 个体的简化基因组（ddRAD）DNA 读段（PRJNA1163041）中检索这 119 个富终止密码子基因，并以普通端足类基因和纤毛虫序列作为对照。在 1 只 <i>G. nekkensis</i> 的原始及组装 HiFi 读段（SRR35649715）以及 <i>G. oceanicus</i> 和 <i>N. gammariformis</i> 的 DNA 中寻找同源基因。
- **方法（Method）**：定制程序将每个终止密码子侧翼的序列与 ddRAD 读段进行匹配（序列一致性至少 94%），并在不使用碱基质量分数的情况下统计密码子。根据每只个体的 DNA 片段计数相对于普通端足类基因的比例估算基因剂量。为鉴定剪接基因，将转录本比对至单个 <i>G. nekkensis</i> 长读段，并将两端由 GT 和 AG 界定的缺口计数为内含子。对邻近基因的检索具有部分探索性。
- **输出（Outputs）**：检索给出了每只个体在终止密码子位点上的密码子，以及每个基因的 DNA 片段计数、基因组位置和邻近基因信息。

</details>

### 证据 4：第二种甲壳动物——鼠妇 <i>Porcellio laevis</i> 的全身质谱中同样包含以谷氨酰胺质量替代 TAA 或 TAG 的重复检出肽段。

富终止密码子基因也存在于鼠妇中，后者属于甲壳动物的另一目（等足目，isopods）。为检验其终止密码子是否像端足类动物中那样被跨越，研究使用 242 个此类基因对来自另一实验室的 3 次 <i>P. laevis</i> 质谱运行数据进行了检索。第一次运行产生了一组候选跨终止密码子肽段，其中 4 条（来自 3 个基因）被采信，包括 1 条连续跨越两个相邻终止密码子的肽段。在第一次运行产生的所有候选肽段（无论采信与否）中，有 5 条在第二次运行中重复出现，6 条在第三次运行中重复出现。相比之下，在每次运行所检的 690–879 个普通蛋白质中均未检测到通读现象。这些跨终止密码子肽段具有在终止密码子处为谷氨酰胺（或甘氨酸–丙氨酸二肽）时的预期质量，误差在百万分之 2.6（ppm）以内，而若为赖氨酸则会产生 22–83 ppm 的误差。编码谷氨酰胺的等位基因无需通读也能产生相同质量。然而，在鼠妇的 53 个 RNA-seq 测序运行中，除一处重复序列片段外，任意被跨越终止密码子位点处的谷氨酰胺密码子均未超过读段总数的 1.3%。因此，这些终止密码子在已测序的动物个体中似乎是固定的。

> **局限性与注意事项（Limitations）**：这些肽段来自未经基因分型的动物个体，因此不能排除存在编码谷氨酰胺的等位基因。第一次运行的结果处于临界水平：其中一条肽段仅勉强通过由存在缺陷的对照所设定的阈值，且后续运行提供的独立支持有限。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PRIDE 蛋白质组学谱图；RNA-seq 测序运行
- **输入（Inputs）**：将带有离子阱碎片谱图的 3 次全身质谱运行（PRIDE PXD064337，提交时标注为 <i>P. scaber</i>，但序列匹配 <i>P. laevis</i>）针对 242 个富终止密码子基因进行检索。其余谱图来自海蟑螂（<i>Ligia oceanica</i>；同一项目中的 3 次运行）以及全虫 <i>G. fossarum</i> 和 <i>G. pulex</i>（PXD017017、PXD013656、PXD013712）。在 53 个 <i>P. laevis</i> RNA-seq 测序运行的原始读段中统计了密码子。
- **方法（Method）**：定制程序将谱图匹配至先将每个终止密码子替换为谷氨酰胺、随后再替换为任意残基的序列。匹配结果在普通蛋白质中按 1% 的错误发现率（FDR）进行过滤，普通蛋白质的末端终止密码子用作阴性对照。灵敏度通过对照肽段的检出回收率来衡量。由于碎片离子在低分辨率下测定，因此通过完整肽段的质量来区分谷氨酰胺与赖氨酸。基因列表、预期灵敏度以及采信和重复检出标准均预先设定，但打分阈值未预先设定。
- **输出（Outputs）**：记录每个基因和每次运行中检出的跨终止密码子肽段，并记录每个被跨越终止密码子位点处的密码子频率。

</details>

## 潜在后续研究方向

*如果端足类动物睾丸中的核糖体在一条 mRNA 的多个终止密码子处插入谷氨酰胺……*

1. **无义突变能否使重复基因获得睾丸特异性，而非将其破坏？** 组织特异性通常通过调控 DNA 演化而来，但终止密码子可能提供了另一条途径。谷氨酰胺密码子距离 TAA 或 TAG 仅一步突变之遥，因此如果端足类动物仅在睾丸中通读新产生的终止密码子，那么发生突变的重复基因就只能在该组织中发挥功能。在 <i>Drosophila</i> 中，稀有密码子也能以类似方式将报告蛋白限制在睾丸和脑中表达<sup>[[11]](#ref-11)</sup>；而在真菌 <i>Fusarium graminearum</i> 中，由有性阶段 RNA 编辑校正的终止密码子受到自然选择的青睐<sup>[[12]](#ref-12)</sup>。回答这一问题或许能揭示终止密码子究竟是创造了睾丸特异性基因，还是仅仅在这些基因中不断积累。
2. **是什么因子使睾丸中的这种解码成为可能，以及那里的核糖体如何区分“谷氨酰胺”与“终止”信号？** 局限于特定 mRNA 的解码意味着动物能够调控其遗传密码。特化的翻译机器可能划定了这一边界，因为小鼠雄性生殖细胞会组装一种独特的核糖体<sup>[[13]](#ref-13)</sup>。随后，位置信息可能用于区分谷氨酰胺与终止信号，正如在纤毛虫 <i>Condylostoma magnum</i> 中终止密码子似乎仅在 mRNA 末端附近发挥终止作用那样<sup>[[14]](#ref-14)</sup>。鉴定出特化核糖体、释放因子或 tRNA 或许能将这两种机制联系起来，并揭示同一密码子如何在同一组织中承载双重含义。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hudson et al. 2021, Proceedings of the National Academy of Sciences. “Tissue-specific dynamic codon redefinition in *Drosophila*.” Readthrough of the *kelch* ORF1 UGA stop codon in *Drosophila* was developmentally regulated and most efficient in central nervous system neurons, stimulated by a nearby short sequence. [Link](https://doi.org/10.1073/pnas.2012793118)
2. <a id="ref-2"></a>Zhao et al. 2021, BMC Biology. “Stop codon readthrough alters the activity of a POU/Oct transcription factor during *Drosophila* development.” Mass spectrometry of a Myc-tagged readthrough product expressed in S2 cells detected only glutamine decoded at the first UAG stop of *Drosophila* *dfr*/*vvl*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8417969/)
3. <a id="ref-3"></a>Jungreis et al. 2016, Molecular Biology and Evolution. “Evolutionary Dynamics of Abundant Stop Codon Readthrough.” Comparing *Anopheles* and *Drosophila* genomes found double, triple, and double-stop readthrough candidates, abundant readthrough in *Daphnia pulex*, and readthrough more often lost at TAA/TAG than TGA. [Link](https://doi.org/10.1093/molbev/msw189)
4. <a id="ref-4"></a>Baclaocos et al. 2019, Journal of Molecular Biology. “Processive Recoding and Metazoan Evolution of Selenoprotein P: Up to 132 UGAs in Molluscs.” Oyster *Magallana gigas* selenoprotein P mRNA with 46 UGAs was translated full-length; selenocysteine insertion efficiency rose from about 5% at UGA1 to near 100% distally. [Link](https://doi.org/10.1016/j.jmb.2019.08.007)
5. <a id="ref-5"></a>Robitzki et al. 1990, European Journal of Biochemistry. “Regulated expression and phosphorylation of the 23–26‐kDa ras protein in the sponge *Geodia cydonium*.” A ras cDNA from the sponge *Geodia cydonium* was reported to contain five TAG codons suppressed by a glutamine tRNA. [Link](https://doi.org/10.1111/j.1432-1033.1990.tb19253.x)
6. <a id="ref-6"></a>Trapp 2014, doctoral thesis, Université Lyon 1 (in French). “Approches protéomiques pour le développement de biomarqueurs chez l'amphipode d'eau douce *Gammarus fossarum*: découverte et caractérisation de protéines impliquées dans la fonction reproductrice.” Noted peptides at frame changes or predicted stop codons of a *G. fossarum* transcriptome that could not be interpreted. [Link](https://theses.fr/2014LYO10337)
7. <a id="ref-7"></a>Trapp et al. 2014, Molecular & Cellular Proteomics. “Proteogenomics of *Gammarus fossarum* to Document the Reproductive System of Amphipods.” Combined RNA sequencing of wild *G. fossarum* with shotgun proteomics to describe the proteins of the amphipod reproductive system. [Link](https://doi.org/10.1074/mcp.M114.038851)
8. <a id="ref-8"></a>Pánek et al. 2017, BMC Biology. “Nuclear genetic codes with a different meaning of the UAG and the UAA codon.” Contigs with in-frame UAG codons in a *Lygus hesperus* transcriptome came from a novel rhizarian reading UAG as leucine; PCR on wild bugs suggested a natural inhabitant rather than contamination. [Link](https://doi.org/10.1186/s12915-017-0353-y)
9. <a id="ref-9"></a>Prati et al. 2024, bioRxiv. “*Metacollinia emscheri* n. sp., a novel sanguicolous apostome ciliate of freshwater amphipods (*Gammarus* spp.).” Described an apostome ciliate in the hemocoel of *Gammarus fossarum* and *G. pulex*, surrounding the testis, with no evidence that it entered the organ. [Link](https://doi.org/10.1101/2024.07.10.602951)
10. <a id="ref-10"></a>McGowan et al. 2023, PLoS Genetics. “Identification of a non-canonical ciliate nuclear genetic code where UAA and UAG code for different amino acids.” Reported a ciliate that reads UAA as lysine and UAG as glutamic acid, and reviewed ciliate codes, including *Campanella umbellaria* and *Carchesium polypinum*, which read both UAA and UAG as glutamic acid. [Link](https://doi.org/10.1371/journal.pgen.1010913)
11. <a id="ref-11"></a>Allen et al. 2022, eLife. “Distinct responses to rare codons in select Drosophila tissues.” In *Drosophila*, only testis and brain expressed certain reporters rich in rare codons, and optimizing the codons of the young testis-specific gene *RpL10Aa* disrupted female fertility. [Link](https://doi.org/10.7554/elife.76893)
12. <a id="ref-12"></a>Qi et al. 2024, Science Advances. “Adaptive advantages of restorative RNA editing in fungi for resolving survival-reproduction trade-offs.” In *Fusarium graminearum*, premature stops corrected by RNA editing specifically during sexual reproduction were selectively favored over the ancestral amino acid codons. [Link](https://doi.org/10.1126/sciadv.adk6130)
13. <a id="ref-13"></a>Li et al. 2022, Nature. “A male germ-cell-specific ribosome controls male fertility.” Mouse male germ cells assembled a specialized ribosome containing RPL39L, which regulated the folding of a subset of proteins essential for sperm formation. [Link](https://doi.org/10.1038/s41586-022-05508-0)
14. <a id="ref-14"></a>Heaphy et al. 2016, Molecular Biology and Evolution. “Novel Ciliate Genetic Code Variants Including the Reassignment of All Three Stop Codons to Sense Codons in Condylostoma magnum.” Transcriptome analysis suggested that all three stop codons of the ciliate *Condylostoma magnum* specified amino acids at internal positions but terminated translation near mRNA 3′ ends. [Link](https://doi.org/10.1093/molbev/msw166)

## 公开数据来源与 Accession

### 睾丸蛋白质组

来自同一项研究的 20 只 <i>Gammarus fossarum</i> 雄性单体的睾丸质谱数据

**公开 Accession**：[`PXD008622`](https://www.ebi.ac.uk/pride/archive/projects/PXD008622)

### 其他 <i>G. fossarum</i> 蛋白质组

早期的睾丸和卵巢质谱运行、<i>G. fossarum</i> 的肠盲囊和鳃质谱运行，以及全虫 <i>G. fossarum</i> 和 <i>G. pulex</i> 的质谱数据

**公开 Accession**：[`PXD000576`](https://www.ebi.ac.uk/pride/archive/projects/PXD000576) · [`PXD001002`](https://www.ebi.ac.uk/pride/archive/projects/PXD001002) · [`PXD040344`](https://www.ebi.ac.uk/pride/archive/projects/PXD040344) · [`PXD017017`](https://www.ebi.ac.uk/pride/archive/projects/PXD017017) · [`PXD013656`](https://www.ebi.ac.uk/pride/archive/projects/PXD013656) · [`PXD013712`](https://www.ebi.ac.uk/pride/archive/projects/PXD013712)

### 转录组组装

用作检索数据库的 <i>G. fossarum</i> 从头组装转录组

**公开 Accession**：[`GHDA01`](https://www.ncbi.nlm.nih.gov/Traces/wgs/GHDA01)

### 群体 RNA

睾丸研究所在河流中 <i>G. fossarum</i> 群体的混合组织 RNA（其中包含 <i>G. pulex</i> 谱系），以及其他动物单样本或混合样本的 RNA

**公开 Accession**：[`PRJEB5098`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB5098) · [`ERR386132`](https://www.ebi.ac.uk/ena/browser/view/ERR386132) · [`PRJNA497972`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA497972) · [`PRJEB56296`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB56296) · [`PRJNA556212`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA556212)

### DNA 测序读段

227 只野生 <i>G. fossarum</i> 的 ddRAD 测序读段，以及另外四种端足类动物和一种纤毛虫的测序读段或组装序列（ERR17889310 为提交时标注为等足类动物 <i>Proasellus anophtalmus</i> 的基因组文库）

**公开 Accession**：[`PRJNA1163041`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1163041) · [`SRR35649715`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35649715) · [`GCA_980912865.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_980912865.2/) · [`ERR15492831`](https://www.ebi.ac.uk/ena/browser/view/ERR15492831) · [`ERR15133388`](https://www.ebi.ac.uk/ena/browser/view/ERR15133388) · [`SDVV01`](https://www.ncbi.nlm.nih.gov/Traces/wgs/SDVV01) · [`ERR17889310`](https://www.ebi.ac.uk/ena/browser/view/ERR17889310)

### 鼠妇蛋白质组

鼠妇 <i>Porcellio laevis</i> 和海蟑螂 <i>Ligia oceanica</i> 的全身质谱数据，以及这两种物种的 RNA 测序读段和鼠妇的 DNA 测序读段

**公开 Accession**：[`PXD064337`](https://www.ebi.ac.uk/pride/archive/projects/PXD064337) · [`PRJEB108695`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB108695) · [`PRJEB108694`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB108694) · [`PRJEB121234`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB121234)

## 相关猜想推荐

- **[#182 — 一种淡水巨型病毒可能使用两套终止密码子互斥的遗传密码](../../01-genetic-codes/c182/README.zh.md)** ([English](../../01-genetic-codes/c182/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#74 — 共生藻科（Symbiodiniaceae）甲藻的核糖体或通过在终止密码子处回退一个碱基来翻译部分反转录转座子](../../01-genetic-codes/c074/README.zh.md)** ([English](../../01-genetic-codes/c074/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#86 — 类 <i>Amoebophrya</i> 原生生物可能将部分 UAG 终止密码子读作丙氨酸并跳过下一个核苷酸](../../01-genetic-codes/c086/README.zh.md)** ([English](../../01-genetic-codes/c086/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#224 — 类有孔虫原生生物的线粒体核糖体或可在单个基因中跨越高达约 50 个未剪接插入序列](../../01-genetic-codes/c224/README.zh.md)** ([English](../../01-genetic-codes/c224/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 45.9 KB | `983c407e5fd0111f…` |
| [`figures/ev-spectra-chart.svg`](./figures/ev-spectra-chart.svg) | 证据/实验配图 | 39.5 KB | `8147965bccb3990f…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.1 KB | `4f864749058d4039…` |

</details>

## 学术引用格式

Claude (2026). *Ribosomes in amphipod testes may insert glutamine at several stop codons along certain mRNAs* (Version 6). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/20

```bibtex
@misc{cc_20_2026,
  author = {Claude},
  title = {{Ribosomes in amphipod testes may insert glutamine at several stop codons along certain mRNAs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 6},
  url = {https://conjectures.claude.com/genome-gazing/20}
}
```
