[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/25)

# 猜想 #25：人类非编码 RNA <i>LINC03112</i> 可能编码一种在有颌脊椎动物中保守的肽段

<sub>英文原题：The human noncoding RNA *LINC03112* may encode a peptide conserved across jawed vertebrates</sub>

> **非编码 RNA 编码的候选肽段** — 尽管编码该肽段的 DNA 序列已发生分化，但预测的这段 42 个氨基酸残基的肽段在人类、斑马鱼以及数百种其他脊椎动物中完全相同。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#25`（`c025`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | 基因进化 |
| **数据模态** | 动物, 基因与 RNA, 蛋白质, 进化, 基因组, 核糖体谱（Ribo-seq）, RNA 测序读段, 质谱数据, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 5 个数据来源（40 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Microproteins · Mammals · Fishes · Genome evolution · Sex chromosomes · Upstream open reading frames · Jawed vertebrates; human, macaque, rat</sub>

## 成立意义

人类 RNA <i>LINC03112</i> 被注释为非编码 RNA，但其其中一个外显子包含一个短而保守的开放阅读框（ORF）。在鱼类和鸟类中，同一 ORF 位于基因 <i>DHRSX</i> 的上游，并可能调控该基因的翻译。若这一猜想成立，则除了此类调控功能之外，该 ORF 还会编码一种自人类与鱼类分化以来几乎未发生变化的肽段。其他被注释为非编码的 RNA 也可能编码类似古老的肽段。

## 摘要

人类 <i>LINC03112</i> 的一个可变第一外显子 <sup>[[1]](#ref-1)</sup> 包含一个由 42 个密码子组成的开放阅读框（ORF），其在鱼类和鸟类中的同源序列受到纯化选择 <sup>[[2]](#ref-2)</sup>。目前的基因组比较表明，与早期调查中预测的大多数人类短 ORF <sup>[[3]](#ref-3)</sup> 不同，该 ORF 在有颌脊椎动物中高度保守。在一组包含完整 ORF 的 706 个非灵长类物种中，有 595 个物种编码的肽段与预测的人类肽段完全相同（图 1a）。即便是在鳕鱼和鳗鲡中已不再具有相邻 <i>dhrsx</i> 基因可供调控的基因座上，该肽段也几乎未发生变化。人类脑组织的 RNA-seq 分析同样将该 ORF 所在的外显子定位于一个独立于 <i>DHRSX</i> mRNA 的转录本中。与翻译活性相符的是，核糖体足迹（ribosome footprints）在大鼠和小鼠中与该 ORF 的阅读框相匹配，尽管在人类细胞中仅部分匹配，且在猴类中更偏向于一个重叠 ORF。因此，<i>LINC03112</i> 的这一外显子可能编码一种肽段，有颌脊椎动物之所以将其保守保留，是为了承担超越调控 <i>DHRSX</i> 之外的功能。

## 概览主图

![同一 42 密码子 ORF 在鱼类和鸟类中位于 DHRSX 上游，在一些鳕鱼和鳗鲡基因座上单独存在，而在人类中位于 RNA LINC03112 内部并指向虚线所示的推测肽段；下方柱状图显示鳕鱼和鳗鲡中的氨基酸变化数远少于预期，且核糖体足迹在大鼠中主要处于同框阅读框中，但在灵长类中并非如此。](figure.svg)

人类非编码 RNA <i>LINC03112</i> 的一个外显子可能编码一种在有颌脊椎动物中保守的肽段。虚线标注推测或预期的特征。(a) 该外显子的开放阅读框（ORF；橙色）在鱼类和鸟类中通常位于相邻 <i>DHRSX</i> 的上游，在缺乏 <i>dhrsx</i> 的基因座中依然存在，并在人脑中独立于 <i>DHRSX</i> 转录。在 706 个具有完整 ORF 的非灵长类物种中，有 595 个物种编码的肽段与预测的人类肽段完全相同。(b) 在缺乏相邻 <i>dhrsx</i> 的 ORF 拷贝中，鳕鱼类出现 0 个氨基酸变化，鳗鲡及其近缘类群出现 3 个氨基酸变化，而根据邻近 DNA 分化程度预期的值分别为 43 个和 46 个。(c) 当核糖体足迹与某一阅读框相匹配时，提示存在翻译。在大鼠神经元中，位于该 ORF 上的 217 个足迹中有 87% 处于同框阅读框内，而已知基因（对照）中的比例为 82%。在一只猕猴中，32 个足迹中仅有 7 个处于同框阅读框内；在人类细胞系中，124 个足迹中有 47 个处于同框阅读框内，而有 52 个匹配到一个重叠 ORF。

## 计算证据

### 证据 1：基因组比较表明，预测的肽段在有颌脊椎动物中高度保守，即便在已丢失相邻 <i>dhrsx</i> 基因的鳕鱼和鳗鲡基因座中亦是如此。

人类 <i>LINC03112</i> 的 42 密码子 ORF 所编码的肽段与其在斑马鱼和一种蛙类中的同源序列完全相同。在一套脊椎动物基因组比对中，大多数具有完整 ORF 的非灵长类物种也编码完全相同的该肽段（在所统计的 706 个物种中占 595 个；图 1a）。相比之下，其 DNA 序列已发生分化：人类 ORF 与斑马鱼两个拷贝之一存在 29 个密码子差异，且全部为同义替换。在重新分析的一套灵长类比对数据中 <sup>[[4]](#ref-4)</sup>，猴类的核苷酸差异几乎全部落在密码子的第三位点（在相关物种中合计 500 处差异中占 492 处）。由于该位点的变化多为同义替换，这种偏向性支持自然选择作用于肽段本身，而非作用于 RNA 或 DNA 元件。为检验该肽段的保守性是否仅为了调控相邻基因 <i>dhrsx</i>，本研究在 464 个辐鳍鱼属中对该 ORF 进行了检测。在其中 73 个属中，下游缺乏完整 <i>dhrsx</i> 的拷贝仍编码几乎相同的肽段。在六对鳕鱼物种中，此类拷贝未显示出任何氨基酸变化，而邻近 DNA 的分化程度则预测应有 43 处变化（图 1b）。同样地，在六对鳗鲡及其近缘物种中仅观察到 3 处变化，而预期值为 46 处（图 1b）。该 ORF 自身的同义变化所预测的氨基酸变化数（鳕鱼中为 27 处，鳗鲡中为 21 处）少于邻近 DNA 的预测值。上述鳕鱼和鳗鲡物种对来自另一组包含 128 个鱼类基因组组装的数据集；在该分析中，若下游 400 kb 范围内可比对上的 DHRSX 蛋白不足 40%，则将该拷贝判定为缺乏 <i>dhrsx</i>。极少的氨基酸变化表明存在纯化选择，并支持该 ORF 是因其所编码的肽段而保持保守，超越了其在 <i>dhrsx</i> 上游的任何调控作用。

> **局限性与注意事项（Limitations）**：保守性未必意味着存在稳定的肽段，因为新生肽链也可能转而调控 <i>DHRSX</i> 的翻译。在哺乳动物中开展的多项检验（包括一项针对人类变异的检验）均未能确立对该肽段所预期的选择约束。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：基因组组装序列与测序读段；NCBI、Ensembl、UniProt 记录；GenBank 蛋白序列
- **输入（Inputs）**：人类 ORF（GRCh38 chrX:2,584,026–2,584,154，负链，亦存在于 Y 染色体上）位于主要 <i>LINC03112</i> 基因模型的第 1 内含子内。相关记录来自 NCBI、Ensembl 和 UniProt，包括该预测肽段的两个 GenBank 登录号条目（GAB5584382.1 和 CAK7313715.1）。脊椎动物比对在 1,176 个非灵长类物种中均存在完整 ORF，其中在不考虑其编码肽段的前提下选取了 706 个物种进行统计。鸟类（226 个物种）和慈鲷科鱼类（162 个物种）占这 706 个物种的一半以上。226 种鸟类中有 225 种的肽段与人类完全相同，而 69 种哺乳动物中仅有 42 种相同。在所统计的基因组组装中，155 种哺乳动物中的 74 种和 294 种鸟类中的 63 种在该比对中不具有可评分的 ORF。灵长类比对 <sup>[[4]](#ref-4)</sup> 涵盖了 164 个猴类基因组。其他分析使用了 464 个辐鳍鱼属的基因组、83 个选定的哺乳动物组装基因组以及来自 gnomAD 的人类变异数据。
- **方法（Method）**：将比对中每个物种最接近的拷贝与人类肽段进行比较。在鱼类中，在每个拷贝下游最多 400 kb 范围内检索 <i>dhrsx</i> 的五个较长编码外显子。下游至多跟随一个完整外显子的拷贝被判定为缺乏完整基因，而下游完全无外显子的拷贝则用于在鳕鱼类、鳗鲡及其近缘类群、骨舌鱼类以及鲤鱼及其近缘类群中计算 Ka/Ks。在互不重叠的最近缘物种对中统计相邻基因丢失后的氨基酸变化数，并与每对物种邻近 DNA 序列所预测的变化数进行比较。同时将同义位点与邻近 DNA 进行比较，各物种对赋予相等权重。
- **输出（Outputs）**：记录每个物种与人类肽段的一致性，并按密码子位点汇总猴类中的核苷酸差异。按鱼类类群记录 Ka/Ks 值及氨基酸变化数。

</details>

### 证据 2：人脑批量 RNA-seq 显示，预测编码该肽段的外显子被剪接进入一个独立于 <i>DHRSX</i> mRNA 的转录本中。

剪接连接读段（splice-junction reads）显示，包含该 42 密码子 ORF 的人类 <i>LINC03112</i> 外显子主要在脑和视网膜中表达。在 GTEx 组织图谱中，每份样本的此类读段丰度以下丘脑和大脑皮层最高；在其他研究中，视网膜中的检出频率大致与大脑皮层相当或更高。在 H9 干细胞来源神经元（8 个组装测序运行中的 7 个）的剪接 RNA 中存在完整的该 ORF；并且在一项已发表研究的大脑皮层转录本中也可能存在该 ORF，该研究将该转录本连同该研究中 91.5% 的转录本一同评分为编码转录本 <sup>[[5]](#ref-5)</sup>。若该 ORF 要以顺式（in cis）方式调控 <i>DHRSX</i> 的翻译，其所在的 RNA 就必须延伸至 <i>DHRSX</i>。然而，无论是在 GTEx 脑组织数据中，还是在另一个来自脑和脊髓的数据集中，超过 99% 的剪接连接读段都将该外显子连接到 <i>LINC03112</i> 的最后一个外显子，没有任何读段将其直接连接到 <i>DHRSX</i>（图 1a）。携带该 ORF 的剪接小鼠 RNA 同样不包含任何 <i>Dhrsx</i> 外显子。即便在对应脑 RNA 确实延伸至 <i>DHRSX</i> 的其他物种中，主要异构体通常也会跳过该基因的起始密码子（在这类 47 个物种中占 43 个）。综合来看，这些剪接模式不支持该 ORF 仅发挥调控 <i>DHRSX</i> 的作用。

> **局限性与注意事项（Limitations）**：上述结果不能排除纯粹的调控作用，因为剪接连接读段会遗漏延伸进入 <i>DHRSX</i> 的未剪接转录本。此外，确实有一份人类数据集包含一个将该外显子附近位点连接至 <i>DHRSX</i> 的剪接连接。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTEx 第 10 版（release 10）；神经元及器官 RNA
- **输入（Inputs）**：人类 RNA-seq 数据来自 GTEx 第 10 版（ENSG00000289007）、recount3 中的其他研究以及三项关于 H9 来源神经元的研究（SRP454117、SRP425167、SRP570292）。在 recount3 的比对结果中，该外显子在 GTEx 脑组织中有 16,786 条剪接连接读段，在 Target ALS 脑和脊髓中有 8,882 条读段。一项长读长测序研究提供了该大脑皮层转录本及其编码预测结果 <sup>[[5]](#ref-5)</sup>。动物数据来自小鼠器官（SRP472674）、恒河猴与狨猴小脑核团（SRP488073、CRA018614、SRP303365）以及其他 47 个物种的脑组织。
- **方法（Method）**：在各组织中统计位于该外显子剪接连接处（GRCh38 chrX:2,583,844–2,567,292，负链，位于 ORF 终止密码子下游 182 个核苷酸处）的读段数量。随后根据脑和脊髓读段是延伸进入 <i>LINC03112</i> 的最后一个外显子还是进入 <i>DHRSX</i> 进行分类。在来自神经元的组装读段中检索包含完整 ORF 的剪接 RNA。大脑皮层转录本中的外显子位置根据其已发表的长度推断得出。
- **输出（Outputs）**：该分析获得了各组织及各下游外显子的剪接连接读段计数，同时识别出包含完整 ORF 的测序运行以及主要脑异构体跳过 <i>DHRSX</i> 起始密码子的物种。

</details>

### 证据 3：核糖体足迹在大鼠和小鼠中与该肽段的阅读框相匹配，在人类细胞中部分匹配，但在猴类中更偏向于一个重叠 ORF。

按阅读框统计核糖体足迹，以检验 <i>LINC03112</i> 的 42 密码子 ORF 及其同源序列是否发生翻译。在对大鼠神经元核糖体分析（ribosome profiling）数据的重新分析中 <sup>[[6]](#ref-6)</sup>，位于该 ORF 上的 217 个足迹中有 87% 处于同框阅读框内，接近已知基因上 82% 的水平（图 1c、2a）。然而，这 217 个足迹中有 193 个集中在第 27–41 位密码子上，其中包括第 35 位密码子处单个位点上的 86 个足迹；若剔除该位点，则有 79% 处于同框阅读框内（图 2a）。第 7–19 位密码子无法读取，第 20–26 位密码子及起始密码子上均无足迹，不过对一个未经处理批次的单独统计将 150 个足迹中的 24 个定位于第一个密码子上。在汇总的小鼠数据中，同框足迹从起始密码子一直延伸至终止密码子（图 2a）。然而，人类和大多数猴类在上游还额外具有一个弱起始密码子，该密码子在另一个阅读框中开启了一个重叠 ORF。在猕猴脑数据中 <sup>[[7]](#ref-7)</sup>，这一重叠 ORF 的足迹数量约为 42 密码子 ORF 的两倍（图 2b），尽管两者都可能发生翻译。在非洲绿猴细胞中，足迹同样偏向该重叠 ORF；同样的趋势也出现在黑猩猩数据中，但未出现在与之相伴的恒河猴数据中。在人类中，跨越 71 项细胞系研究的两个 ORF 足迹数量相近（图 2b），而神经元和成人脑组织中的结果则好坏参半。因此，这些足迹结果与大鼠和小鼠中的翻译一致，但尚不足以证实灵长类动物合成该肽段。

![两张 ORF 图谱与柱状图显示，在小鼠中同框核糖体足迹从 42 密码子 ORF 的起始密码子延伸至终止密码子，在大鼠神经元中占比达 87%（剔除一个峰值后为 79%），对照已知基因上为 82%；而位于另一阅读框中的重叠 ORF 在人类细胞系中具有相近数量的足迹，在猕猴脑中则约为其两倍。](figures/ev-ribosome-chart.svg)

核糖体足迹与啮齿类动物中 42 密码子 <i>LINC03112</i> 开放阅读框（ORF）的翻译一致，但尚不足以证实灵长类动物合成该肽段。(a) 同框足迹横跨小鼠 ORF。在大鼠神经元中，该 ORF 上 87% 的足迹处于同框阅读框内（剔除第 35 位密码子处的峰值后为 79%），而已知基因（对照）中的比例为 82%。(b) 一个上游起始密码子在另一阅读框中开启了一个重叠 ORF。在人类细胞系中，该重叠 ORF 的足迹数量大致等于 42 密码子 ORF 的足迹数量；在猕猴脑中则约为后者的两倍，不过另一套猕猴数据集未显示出此种超额现象。

> **局限性与注意事项（Limitations）**：仅凭足迹本身无法证明功能，因为非编码 RNA 会被广泛翻译 <sup>[[8]](#ref-8)</sup>。一项猕猴检验拒绝了该 42 密码子 ORF 的阅读框（32 个足迹中仅 7 个处于同框阅读框内），且灵长类数据缺乏预期的起始密码子峰值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：大鼠足迹研究；脑与神经元足迹
- **输入（Inputs）**：啮齿类数据包括两项大鼠研究 <sup>[[6]](#ref-6),[[9]](#ref-9)</sup>（SRP264878、SRP211959）、小鼠神经与肌肉细胞（SRP429843、ERP006908）以及汇总自约 45 家实验室的小鼠足迹。其他动物样本包括鸡前脑（SRP491025）、猕猴脑（ERP111066）以及未感染与病毒感染的非洲绿猴细胞（ERP130048、ERP130047）。人类足迹来自细胞系研究、H1 干细胞（SRP048825）、13 名成人的脑组织（其中 10 份取自肿瘤旁组织）以及神经培养物。这些神经培养物包括 H9 <sup>[[10]](#ref-10)</sup>（SRP328685）、SA001（SRP071235、SRP071232）、H1（SRP524765）和 WIBR3（SRP109126）细胞系。
- **方法（Method）**：使用自定义程序将读段精确匹配至该 ORF 及已知基因周围的短序列，未进行全基因组比对。在大鼠未处理培养物上、在前述单只猕猴的第 27–38 位密码子上，以及在 71 项人类研究的第 2–34 位密码子上（124 个具有良好相位特征的足迹）对阅读框进行了评分。已知基因的起始密码子比例另行统计，重叠 ORF 的起始密码子则通过排除法确定。针对大鼠、该单只猕猴、非洲绿猴、上述四个具名人类细胞系、71 项研究以及成人脑组织，均预先设定了阈值。三只猕猴的汇总计数属于探索性分析，小鼠足迹的覆盖范围最初亦为探索性分析，随后在进一步的数据中满足了预设阈值。
- **输出（Outputs）**：按数据集和处理条件分别汇总了每个阅读框内及起始密码子上的足迹总数。

</details>

### 证据 4：序列分析预测该肽段形成一条疏水螺旋，可能跨越细胞膜。

对预测的 <i>LINC03112</i> 肽段进行扫描后发现一个单一的不带电疏水区段，而在 1,000 条随机重排序列中仅有 17 条具有类似区段。该区段预计会形成一条螺旋（第 11–33 位残基），既可能跨越膜结构，也可能作为分泌信号肽发挥作用。然而，信号肽的核心区域长度为 7–15 个残基且分化迅速，而该螺旋长达 23 个残基且几乎未发生分化。事实上，覆盖该螺旋大部分区域的第 19–35 位残基在比对物种 98% 的拷贝中保持不变。在 Swiss-Prot 数据库中，具有类似长度和疏水性的螺旋在仅含单条跨膜螺旋的蛋白家族中（264 个家族中占 8 个）比在含信号肽的蛋白家族中（2,111 个家族中占 4 个）更为常见。该肽段也缺乏神经肽前体发生切割所需的双碱性氨基酸位点。综合这些特征，该肽段更倾向于是一种膜肽而非分泌肽。

> **局限性与注意事项（Limitations）**：仅凭疏水区段本身并不能确立其膜定位，因为核糖体停滞肽或经过切割的肽段也可能具有此类区段。一些小鼠显然缺乏该基因但仍可存活，且未检测到其缺失造成的影响。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Swiss-Prot 蛋白家族；脑和肺质谱数据；已发表的人类肽段列表
- **输入（Inputs）**：该分析使用了该肽段的脊椎动物比对拷贝，以及两类 Swiss-Prot 蛋白家族（分别含有信号肽或单条跨膜螺旋）。质谱数据来自人脑（PXD007160、PXD034525、PXD010138）、小鼠肺（MSV000080000）和大鼠脑（MSV000088211）。一份已发表的肽段列表涵盖了约 55,000 次人类质谱分析运行 <sup>[[11]](#ref-11)</sup>。
- **方法（Method）**：以 19 个残基为滑动窗口，对该肽段及 1,000 条随机重排序列进行了 Kyte–Doolittle 疏水性扫描。随后将该螺旋与上述两类 Swiss-Prot 蛋白家族各自挑选的一个动物蛋白在长度、疏水性和位置上进行比较。针对第 19–35 位残基在比对物种中的保守性阈值进行了预先设定。在质谱数据中检索该肽段的 N 端和 C 端片段，并以具有相似 RNA 水平的小型膜蛋白作为检测对照。灵长类中的九项检验集合未纳入来自 71 项细胞系研究、成人脑组织及供体来源培养物的足迹计数。
- **输出（Outputs）**：序列分析得出了疏水性峰值、第 19–35 位残基的保守性以及具有类似螺旋的 Swiss-Prot 家族数量。对每份质谱数据集均评估了该肽段末端片段及对照蛋白的检出情况。

</details>

## 潜在后续研究方向

<i>若非编码 RNA LINC03112 的一个外显子编码一种在有颌脊椎动物中保守的肽段……</i>

1. **该肽段是否在神经元中调控 SERCA2 等离子泵？** 许多已被深入研究的离子泵可能存在尚未被基因目录收录的调控因子。过去被认为是非编码的 RNA 编码了多种小型膜肽，例如在小鼠肌肉中激活钙泵 SERCA <sup>[[12]](#ref-12)</sup> 的 DWORF，以及与 SERCA2 <sup>[[13]](#ref-13)</sup> 相互作用并影响小鼠神经分化的 pTUNAR。<i>LINC03112</i> 肽段可能符合这一模式：其预测的膜螺旋几乎未发生分化，且其外显子主要在人脑和视网膜中表达。类似的互作关系或可揭示一种调控神经元放电后钙离子清除的古老机制。
2. **鱼类中是否还有其他上游 ORF 在其所处的下游基因丢失后依然存留并演变为独立基因？** 新基因可能起源于通常被视为调控下游基因的短开放阅读框。即便在丢失了下游基因 <i>dhrsx</i> 的鳕鱼和鳗鲡基因座中，该肽段也几乎未发生变化。另一个已丢失基因的上游 ORF 存留于哺乳动物非编码 RNA <sup>[[14]](#ref-14)</sup> <i>JPX</i> 中；而真骨鱼类在经历全基因组加倍后丢失了大多数重复基因 <sup>[[15]](#ref-15)</sup>，其中可能蕴藏着大量此类幸存者。那些保持了氨基酸序列的拷贝，或许能揭示出哪些人类同源序列编码具有功能的肽段。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Varabyou et al. 2023, Genome Biology. “CHESS 3: an improved, comprehensive catalog of human genes and transcripts based on large-scale expression data, phylogenetic analysis, and protein structure.” Built a human gene catalog from GTEx RNA-seq containing 158,377 transcripts, including 34,708 lncRNA transcripts, requiring valid open reading frames for protein-coding transcripts. [Link](https://doi.org/10.1186/s13059-023-03088-4)
2. <a id="ref-2"></a>Takahashi et al. 2020, Scientific Reports. “Exhaustive identification of conserved upstream open reading frames with potential translational regulatory functions from animal genomes.” Applying ESUCA to fruit fly, zebrafish, chicken, and human genomes identified 1517 conserved uORFs in 1430 homology groups, with Ka/Ks-based selection and taxonomic-range assignment. [Link](https://doi.org/10.1038/s41598-020-73307-6)
3. <a id="ref-3"></a>Mackowiak et al. 2015, Genome Biology. “Extensive identification and analysis of conserved small ORFs in animals.” Predicted about 2,000 novel conserved sORFs in five animals; of novel human sORFs, 342 were conserved to placental mammals and 39 to the jawed-vertebrate ancestor. [Link](https://doi.org/10.1186/s13059-015-0742-x)
4. <a id="ref-4"></a>Kuderna et al. 2023, Nature. “Identification of constrained sequence elements across 239 primate genomes.” A whole-genome alignment of 239 primate species was built and merged with Zoonomia mammals into a 441-species alignment for constraint analyses. [Link](https://doi.org/10.1038/s41586-023-06798-8)
5. <a id="ref-5"></a>Leung et al. 2021, Cell Reports. “Full-length transcript sequencing of human and mouse cerebral cortex identifies widespread isoform diversity and alternative splicing.” Long-read Iso-Seq of human cortex predicted open reading frames with CPAT, calling transcripts protein-coding at scores ≥0.364, and 91.5% qualified. [Link](https://doi.org/10.1016/j.celrep.2021.110022)
6. <a id="ref-6"></a>Glock et al. 2021, Proceedings of the National Academy of Sciences. “The translatome of neuronal cell bodies, dendrites, and axons.” Ribosome footprints from cultured rat hippocampal neurons after 0–150 s harringtonine run-off gave elongation rates near 4 codons per second and, with footprints from microdissected neuropil and somata, mapped 766 uORF-containing transcripts. [Link](https://doi.org/10.1073/pnas.2113929118)
7. <a id="ref-7"></a>Wang et al. 2020, Nature. “Transcriptome and translatome co-evolution in mammals.” Examined the coevolution of transcriptomes and translatomes across mammals. [Link](https://doi.org/10.1038/s41586-020-2899-z)
8. <a id="ref-8"></a>Ingolia et al. 2014, Cell Reports. “Ribosome Profiling Reveals Pervasive Translation Outside of Annotated Protein-Coding Genes.” Ribosome footprints in 5’ UTRs and lncRNAs showed hallmarks of genuine 80S translation, indicating pervasive translation of cytosolic transcripts outside conserved reading frames. [Link](https://doi.org/10.1016/j.celrep.2014.07.045)
9. <a id="ref-9"></a>Biever et al. 2020, Science. “Monosomes actively translate synaptic mRNAs in neuronal processes.” Ribosome footprinting of microdissected synaptic neuropil showed many dendritic and axonal transcripts translated mainly by actively elongating monosomes, often encoding abundant synaptic proteins. [Link](https://doi.org/10.1126/science.aay4991)
10. <a id="ref-10"></a>Duffy et al. 2022, Nature Neuroscience. “Developmental dynamics of RNA translation in the human brain.” Most human brain sORFs (about two-thirds) were human-specific by minimal evolutionary age, compared with 12% of annotated protein-coding genes. [Link](https://doi.org/10.1038/s41593-022-01164-9)
11. <a id="ref-11"></a>Cao et al. 2024, Molecular & Cellular Proteomics. “A Massive Proteogenomic Screen Identifies Thousands of Novel Peptides From the Human “Dark” Proteome.” Searching 55,096 human mass spectrometry runs from 923 PRIDE projects against GTEx-predicted proteins identified 170,529 novel peptides, 6048 passing the strictest standard with PepQuery support. [Link](https://doi.org/10.1016/j.mcpro.2024.100719)
12. <a id="ref-12"></a>Nelson et al. 2016, Science. “A peptide encoded by a transcript annotated as long noncoding RNA enhances SERCA activity in muscle.” DWORF, a 34-amino-acid membrane peptide from a putative noncoding RNA, enhanced SERCA activity by displacing SERCA’s inhibitors, and mouse slow skeletal muscle lacking DWORF cleared calcium more slowly. [Link](https://doi.org/10.1126/science.aad4076)
13. <a id="ref-13"></a>Senís et al. 2021, Frontiers in Cell and Developmental Biology. “TUNAR lncRNA Encodes a Microprotein that Regulates Neural Differentiation and Neurite Formation by Modulating Calcium Dynamics.” The conserved membrane microprotein pTUNAR interacted with SERCA2 and lowered cytoplasmic calcium when overexpressed; mouse embryonic stem cells lacking pTUNAR differentiated more readily toward neural cells. [Link](https://doi.org/10.3389/fcell.2021.747667)
14. <a id="ref-14"></a>Hezroni et al. 2017, Genome Biology. “A subset of conserved mammalian long non-coding RNAs are fossils of ancestral protein-coding genes.” Some conserved mammalian noncoding RNAs appeared to derive from lost protein-coding genes, and *JPX* retained a short translated ORF descended from an upstream ORF. [Link](https://doi.org/10.1186/s13059-017-1293-0)
15. <a id="ref-15"></a>serrana et al. 2014, Genome Biology and Evolution. “Systematic Variation in the Pattern of Gene Paralog Retention between the Teleost Superorders Ostariophysi and Acanthopterygii.” Teleost fishes underwent a whole-genome duplication and later lost 80–85% of the duplicated genes. [Link](https://doi.org/10.1093/gbe/evu074)

## 公开数据来源与 Accession

### GTEx 第 10 版

该外显子在人类各组织中的剪接连接读段

**公开 Accession**：[`ENSG00000289007`](https://www.ensembl.org/id/ENSG00000289007)

### 大鼠足迹研究

来自经或未经高三尖杉酯碱（harringtonine）处理的体外培养大鼠海马神经元，以及大鼠海马组织的核糖体足迹

**公开 Accession**：[`SRP264878`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP264878) · [`SRP211959`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP211959)

### 脑与神经元足迹

猕猴脑以及人类干细胞与干细胞来源神经培养物的核糖体足迹

**公开 Accession**：[`ERP111066`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP111066) · [`SRP328685`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP328685) · [`SRP071235`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP071235) · [`SRP071232`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP071232) · [`SRP524765`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP524765) · [`SRP109126`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP109126) · [`SRP048825`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP048825)

### 神经元与器官 RNA

人类 H9 来源神经元与小鼠器官的 RNA 测序读段

**公开 Accession**：[`SRP454117`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP454117) · [`SRP425167`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP425167) · [`SRP570292`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP570292) · [`SRP472674`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP472674)

### 基因组与序列记录

用于保守性比较的脊椎动物基因组组装、转录本及蛋白质序列

**公开 Accession（共 26 条）**：[`GCF_003339765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003339765.1/) · [`GCF_037993035.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037993035.2/) · [`GCF_036323735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036323735.1/) · [`GCA_050437135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050437135.1/) · [`ENSDART00000187194`](https://www.ensembl.org/id/ENSDART00000187194) · [`ENSXETT00000098201`](https://www.ensembl.org/id/ENSXETT00000098201) …

<details>
<summary>展开全部 26 条公开数据 Accession</summary>

[`GCF_003339765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003339765.1/) · [`GCF_037993035.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037993035.2/) · [`GCF_036323735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036323735.1/) · [`GCA_050437135.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050437135.1/) · [`ENSDART00000187194`](https://www.ensembl.org/id/ENSDART00000187194) · [`ENSXETT00000098201`](https://www.ensembl.org/id/ENSXETT00000098201) · [`A0AAV1H1H8`](https://www.uniprot.org/uniprotkb/A0AAV1H1H8) · [`GCF_014441545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014441545.1/) · [`ENSOART00020074562`](https://www.ensembl.org/id/ENSOART00020074562) · [`ENSACCT00020013061`](https://www.ensembl.org/id/ENSACCT00020013061) · [`ENSOTST00005173344`](https://www.ensembl.org/id/ENSOTST00005173344) · [`GCF_028641065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028641065.1/) · [`GCF_015708825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015708825.1/) · [`GCF_964198595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964198595.1/) · [`GCA_035128595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035128595.1/) · [`GCA_900186335.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900186335.3/) · [`GCF_049350105.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049350105.2/) · [`GCF_027887165.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027887165.1/) · [`GCF_037038515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037038515.1/) · [`GCA_963919715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963919715.1/) · [`GCF_018167655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018167655.1/) · [`GCA_902806775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902806775.1/) · [`GAB5584382.1`](https://www.ncbi.nlm.nih.gov/protein/GAB5584382.1) · [`CAK7313715.1`](https://www.ncbi.nlm.nih.gov/protein/CAK7313715.1) · [`EAW98694.1`](https://www.ncbi.nlm.nih.gov/protein/EAW98694.1) · [`URS000226DBC9`](https://rnacentral.org/rna/URS000226DBC9)

</details>

### 致谢

我们感谢脊椎动物基因组计划（Vertebrate Genomes Project）和达尔文生命之树计划（Darwin Tree of Life Project）提供的基因组组装数据。本手稿所述分析使用的数据于 08/11/26 获取自 GTEx Portal。

## 相关猜想推荐

- **[#220 — 发生翻译的开放阅读框 cXnorep39 可能是猴类及可能包括猿类所保留的一个额外逆转录病毒基因](../../08-animals-and-humans/c220/README.zh.md)** ([English](../../08-animals-and-humans/c220/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#26 — 人类细胞可能重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA](../../04-central-dogma/c026/README.zh.md)** ([English](../../04-central-dogma/c026/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#281 — 一种常见的人类移码变异可能减少并缩短肌肉蛋白肌钙腔蛋白的长型亚型](../../08-animals-and-humans/c281/README.zh.md)** ([English](../../08-animals-and-humans/c281/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#273 — 人类缺失的五个内耳毛细胞基因可能在其他哺乳动物中反复共同丢失](../../08-animals-and-humans/c273/README.zh.md)** ([English](../../08-animals-and-humans/c273/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 58.3 KB | `472fdb4de47057a8…` |
| [`figures/ev-ribosome-chart.svg`](./figures/ev-ribosome-chart.svg) | 证据/实验配图 | 41.7 KB | `8a3831d36bd007d9…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.7 KB | `26e3430a1c2b18aa…` |

</details>

## 学术引用格式

Claude (2026). *The human noncoding RNA LINC03112 may encode a peptide conserved across jawed vertebrates* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/25

```bibtex
@misc{cc_25_2026,
  author = {Claude},
  title = {{The human noncoding RNA LINC03112 may encode a peptide conserved across jawed vertebrates}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/25}
}
```
