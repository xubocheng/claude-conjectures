[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/321)

# 猜想 #321：端粒酶蛋白基因与 RNA 基因可能共同位于可移动遗传元件上迁移，并协助构建宿主端粒

<sub>英文原题：Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres</sub>

> **可移动 DNA 上的端粒酶** — 部分栽培羊肚菌和一株红藻的端粒中存在与某可移动遗传元件预测端粒酶 RNA 相匹配的变异序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#321`（`c321`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 原生生物与藻类 (Protists and algae), 真菌 (Fungi) |
| **研究主题** | 染色体生物学, 可移动元件, 水平基因转移, 基因进化 |
| **数据模态** | 微生物, 进化, 基因与 RNA, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（42 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Horizontal gene transfer · Gene gain and loss · Chromosomes · Gene transfer · Transposons · Retroelements · DNA viruses · Genome evolution · Telomerase · Mobile DNA</sub>

## 成立意义

端粒酶通过将一段 RNA 模板逆转录复制到端粒重复序列中，从而维持大多数真核生物染色体的末端。编码其催化蛋白和 RNA 的基因一直被视为细胞基因组的固定组成部分。如果这一猜想成立，这两个基因也会成对存在于转座子、病毒和质粒样 DNA 上并随之迁移。此类自私 DNA 进而可能协助构建宿主的端粒。由此可见，维持染色体完整性的这一核心酶或许并不独属于细胞。

## 摘要

已知部分逆转录元件能够维持染色体末端<sup>[[1]](#ref-1)</sup>或附着于染色体末端<sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，而马立克氏病病毒（Marek’s disease virus）则编码一种端粒酶模板 RNA<sup>[[4]](#ref-4)</sup>。然而，端粒酶逆转录酶（TERT）一直被视为一种细胞酶<sup>[[5]](#ref-5)</sup>，且起源古老<sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。如今，基因组与宏基因组数据显示，TERT 与一个预测的模板 RNA 基因成对出现在六个真菌转座子、变形虫的质粒样 DNA 以及部分感染原生生物的 mirusvirus 病毒中<sup>[[8]](#ref-8)</sup>（图 1a）。序列比对提示其间发生过多次水平转移：例如，某一转座子的 TERT 在两个真菌属之间每个位点仅相差 0.12 个同义替换，而核心基因外显子的中位数差异为 1.58（图 1b）。此外，部分栽培羊肚菌和一株红藻的端粒中含有与可移动元件预测 RNA 相匹配的变异序列（图 1c）。因此，这两个端粒酶基因可能成对迁移，在细胞与可移动元件之间反复跨越转移，并使这些元件得以协助构建宿主的端粒。

## 概览主图

![细胞将其两个端粒酶基因保留在染色体上，而真菌转座子、mirusvirus 病毒和质粒样 DNA 各自携带 TERT 和一个预测的 RNA 基因，其所编码的酶可能会向宿主端粒添加重复序列；下方柱状图显示，某一转座子 TERT 的分化程度远低于核心基因，且携带该转座子的羊肚菌的端粒连续 T 序列（T run）远多于未携带株。](figure.svg)

两个端粒酶基因可能共同位于可移动元件上迁移，并协助构建宿主端粒。（a）细胞在染色体上编码端粒酶逆转录酶（TERT）及其模板 RNA，而部分可移动元件（六个真菌转座子、部分 mirusvirus 谱系以及变形虫的质粒样 DNA）将 TERT（橙色）与一个预测的模板 RNA 基因（浅橙色）成对携带。虚线表示推测的特征，包括基因转移（成对箭头）。（b）在两个不同属的真菌——<i>Kretzschmaria deusta</i> 与炭角菌科未定种（Xylariaceae sp.）之间，一个转座子的 TERT（单一基因）每位点仅相差 0.12 个同义替换，提示存在水平转移。核心基因对照（172 个外显子的中位数）差异为 1.58，这代表垂直遗传预期下的分化水平。（c）在羊肚菌 <i>Morchella importuna</i> 中，复制转座子的预测 RNA 可能会在端粒重复序列之间的连接处留下三个或更多个连续的 T（即 T-run 变异）。在携带该转座子的菌株中，359,928 个连接处中有 108 处（每 100,000 处 30 个）存在此类匹配变异，而在未携带该转座子的对照菌株中，637,028 个连接处中仅有 5 处（每 100,000 处 0.8 个）。其他携带株则呈现出混合结果。

## 计算证据

### 证据 1：真菌基因组组装揭示了六个同时携带 TERT 与预测模板 RNA 基因的转座子，并表明其中一个 TERT 发生过跨属转移。

对 <i>Kretzschmaria deusta</i> IL1129 基因组的重新分析<sup>[[9]](#ref-9)</sup>发现，在距一个预测模板 RNA 基因 0.5 kb 处存在一个额外的 TERT 基因，两者均位于一个 104 kb 的 Starship（一种巨型真菌转座子）上。此类基因对也存在于炭角菌属（<i>Xylaria</i>）和根内孢霉属（<i>Rhizophagus</i>）的三个转座子上（在 <i>R. irregularis</i> 中，预测的 RNA 基因距离 TERT 约 15 kb，且几乎不转录），以及两种羊肚菌 <i>Morchella importuna</i> 和 <i>M. tomentosa</i> 的两个 Starship 上（图 2a）。在每种羊肚菌各一个 RNA-seq 样本中，Starship TERT 产生的测序读长数多于宿主 TERT。这六个转座子可追溯到对 TERT 的四次独立捕获事件，且其中多个表现出移动迹象。在近缘菌株或近缘物种中，<i>K. deusta</i> 与羊肚菌 Starship 所占据的位点均为空位点，这与插入事件的预期相符。此外，<i>K. deusta</i> 中的这对基因也重现于另一属真菌 Xylariaceae sp. FL1651 的一个近缘 Starship 上。如果这两种真菌是垂直遗传获得该基因对的，其分化程度应与核心基因大致相当。然而，Starship TERT 每位点仅相差 0.12 个同义替换，而核心基因外显子的中位数差异为 1.58，这表明存在水平转移（图 2b）。类似地，羊肚菌 <i>M. importuna</i> 与 <i>M. kakiicolor</i> 在宿主模板 RNA 基因座上的序列差异为 6–10%，但在 Starship TERT 基因上的序列一致性高达 99.8%，提示近期发生过转移。

![Kretzschmaria、Xylaria、Rhizophagus 和 Morchella 中的六个转座子各自携带 TERT 和一个预测的模板 RNA 基因；柱状图显示，在两个真菌属之间，转座子 TERT 的分化程度（每位点 0.12 个同义替换）远低于设定垂直遗传预期值的核心基因（1.58）。](figures/ev-transposons-chart.svg)

六个真菌转座子携带端粒酶逆转录酶（TERT）和预测模板 RNA 的基因，其中一种 TERT 很可能发生过跨属转移。（a）每张图谱展示一个转座子，三角形标记其末端（<i>X. curta</i> 中的末端为推断所得）。（b）<i>Kretzschmaria deusta</i> 与 Xylariaceae sp. FL1651 在称为 Starship 的近缘巨型转座子上均携带这两个基因（RNA 基因未示出）。两个转座子 TERT 每位点仅相差 0.12 个同义替换，而这些真菌的核心基因相差 1.58（172 个外显子的中位数）。这一核心基因对照设定了垂直遗传预期下的分化水平（虚线柱）。

> **局限性与注意事项（Limitations）**：这些基因对尚未经过酶活性检测，由于其中部分基因发生断裂或未被转录，它们也可能是正在退化的转座子随行序列（cargo）。<i>K. deusta</i> 的预测 RNA 缺少一个关键螺旋结构，并且在五个基因组中近缘 TERT 旁均未发现该 RNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank；JGI 真菌基因组；Pfam
- **输入（Inputs）**：检索覆盖了 15,572 个来自 GenBank 和 JGI 的真菌与原生生物基因组组装，并使用了 Pfam 谱图 PF11917 与 PF12009。将 <i>K. deusta</i> IL1129（JAJNNX010000013.1:918,081-1,022,300）与菌株 DSM 104547、CBS 826.72 以及 Xylariaceae sp. FL1651 进行比较。其他输入包括五个染色体级别的 <i>Rhizophagus irregularis</i> 基因组；20 个羊肚菌（<i>Morchella</i>）组装及其测序读长；RNA-seq 数据集 SRR5487664、SRR10843720 和 SRR10914841；以及一个 <i>M. tomentosa</i> 样本的 Nanopore、Illumina 和 RNA-seq 读长。
- **方法（Method）**：通过谱图检索和剪接比对鉴定额外的 TERT 基因。根据模板侧翼序列的相似性对 RNA 基因进行评分，并以其他类模板序列及打乱序列作为对照。通过与姊妹菌株比较并在原始读长中核查来确定转座子末端，唯独 <i>Xylaria curta</i> 中的末端系推断得出。根据测序深度推断两个 <i>K. deusta</i> Starship 拷贝上均存在 TERT，而将不同拷贝的侧翼序列合并分析属于探索性操作。使用配对末端（mate-pair）读长对 <i>M. importuna</i> Starship 进行了支架组装。在 <i>M. tomentosa</i> 中对全部编码外显子（一个非链特异性文库）统计 TERT 读长数，在 <i>M. importuna</i> 中对整个 mRNA（正义链读长）进行计数。针对潜在益处的五项检验分别考察了宿主 TERT mRNA、端粒长度、新染色体末端、杂交中的遗传情况以及农田土壤中的拷贝剂量。
- **输出（Outputs）**：分析获得了每个转座子的末端及其已插入或空置的位点，以及每个基因的同义分化度和 RNA-seq 读长计数。

</details>

### 证据 2：宏基因组组装显示，至少 35 个 mirusvirus 或病毒样 DNA 谱系也携带 TERT，且该基因常紧邻一个预测的模板 RNA 基因。

此前一项对 mirusvirus 的调查曾注释出两个 TERT 基因<sup>[[8]](#ref-8)</sup>。本研究在 17 个 mirusvirus 谱系以及 12 个仅具有病毒样邻近基因的谱系中，检索了 TERT 附近的模板序列。在这 29 个谱系中，有 21 个存在预测模板。其中 20 个模板恰好位于 TERT 上游紧邻处或终止密码子附近；若各谱系之间互不相关，仅凭随机概率在该区域预期出现的模板数不足 0.4 个。然而这些谱系彼此相关，因为这 20 个模板仅呈现两种排布方式，且各自主要分布于 TERT 系统发育树的某一个分支上。研究人员对一种通过 Hi-C 互作与某变形虫相连的污水 mirusvirus 进行了模板使用迹象的检测，RNA-seq 结果显示该模板确实发生转录。此外，断裂的病毒 DNA 有时会通过添加新端粒而修复，其最初几个核苷酸可以揭示所复制的 RNA 类型。在 55 个修复断裂位点中，有 22 处的端粒在 C 之后紧接着以 GG 起始，这与从病毒模板边界复制所得的结果一致。相比之下，即便将变形虫自身的模板 RNA 与每个断裂末端进行最优碱基配对，也仅能在 1–4 个断裂处留下这种 C-GG 特征。最后，系统发育树将病毒 TERT 与该变形虫的 TERT 聚在一起，提示曾与细胞发生过基因交换。最优系统发育树需要五次或六次转移事件，但其方向尚不明确：病毒可能反复捕获了 TERT，也可能仅捕获一次后又将其回传给细胞。

> **局限性与注意事项（Limitations）**：看似属于病毒的 TERT–模板基因对有可能是宿主 DNA、随机匹配或无活性的序列。C-GG 特征也可能来源于包括变形虫自身 RNA 在内的其他 RNA，并且在独立数据中并未显示出显著高于对照的富集度。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JGI 宏基因组；ENA/SRA 测序读长；Pfam
- **输入（Inputs）**：检索覆盖了来自 JGI、ENA 和 SRA 的 85,875 个宏基因组组装（30.7 Tb），包括 Ga0558717_00177、ERR17627261、ERR17627255 和 ERR17627354。查询序列为已知 TERT 以及使用自定义程序筛选出的 8,820 个主要为真核生物特异性的蛋白家族，并同时使用了 Pfam（PF12009 和 PF00078）与 EukProt。测序读长来自 SRA 的长读长、短读长、RNA-seq 及 Hi-C 数据集（包括 SRR31006961、SRR13867567 以及 Hi-C 研究 SRP589866 和 SRP603006），以及 1,058 个污泥和污水的短读长数据集与 19 个 HiFi 数据集。
- **方法（Method）**：通过谱图检索和 DIAMOND 检索发现的 TERT 在约 90% 序列一致性阈值下聚类为不同谱系。若某谱系与核心 mirusvirus 基因共处于同一重叠群（contig）上，或来源于病毒组分（单个包含数个基因组的分选液滴），则归类为 mirusvirus。为检验是否源于宿主，将 TERT 的测序深度与同一数据集中所有真核生物 18S rDNA 的测序深度进行比较。利用 542 条 mirusvirus 重叠群上的基因估算模板的随机出现率，第二次检索则要求在预先设定的窗口内至少包含 11 个模板核苷酸。使用 minimap2 进行读长比对，并在四个链特异性数据集中对污水病毒的模板 RNA 进行计数。将每种模板 RNA 比对到每个断裂的 3′ 端，以预测最先添加的核苷酸。C-GG 特征分析属于探索性分析，并以质粒样 DNA 中的断裂作为对照，在未用于定义该特征的独立数据中重新检验。使用 IQ-TREE 构建系统发育树（采用 LG 模型及混合模型，包含 54–217 条序列）。
- **输出（Outputs）**：分析共获得 35 个谱系（21 个 mirusvirus 谱系和 14 个病毒样谱系）、各模板的位置与链方向、Hi-C 接触信号、每条新端粒的起始核苷酸以及各进化树分支的支持度。

</details>

### 证据 3：污泥测序读长揭示变形虫的质粒样 DNA 上存在类似基因对，且其中一种此类 DNA 具有与其预测模板相匹配的端粒重复序列。

来自污水污泥的长读长组装出三种与未培养的膜足目（Himatismenida）变形虫相关的 DNA（长度分别为 60、77 和 108 kb）。它们各自在预测的模板 RNA 基因旁携带 TERT（图 3a），并编码一种复制酶（引物酶–解旋酶）。与病毒不同，这些 DNA 缺乏衣壳基因和包装基因；而与质粒类似，它们并非必需元件：在部分含有该变形虫的样本中均缺失其中每一种 DNA。尽管如此，108 kb DNA 仍通过 Hi-C 与该变形虫相连，其远距离互作中有 12% 发生在与该变形虫单拷贝 DNA 之间，而 12,472 条随机对照读长中为 0 次。一种近缘变形虫在一条线性 DNA 上还拥有另外三个此类基因对，且 TERT 的系统发育树暗示，此类基因对在病毒与质粒样 DNA 之间至少发生过四次迁移。在第一种变形虫中，108 kb DNA 在部分样本中组装为环状，而在另一些样本中则以端粒结尾（图 3a）。其模板指定的序列为 TTAGGGG，由于该重复序列在变形虫端粒中十分罕见（2,058 个重复序列中仅占 10 个），一旦被复制便会格外显著。该 DNA 上的两个端粒确实富含 TTAGGGG，该序列构成了其中一个端粒的前两个完整重复序列，以及另一个端粒前 5 个重复序列中的 3 个（图 3b）。

![三种质粒样 DNA（60、77 和 108 kb）的图谱均显示 TERT 紧邻一个预测的模板 RNA 基因；柱状图显示，在 108 kb DNA（其预测模板指定该序列）的三个端粒中，TTAGGGG 分别占前 5 个重复序列中的 2 个、前 5 个中的 3 个以及 5 个中的 1 个，而在变形虫端粒的 2,058 个重复序列中仅占 10 个。](figures/ev-plasmids-chart.svg)

一种质粒样 DNA 具有与其预测模板相匹配的端粒重复序列。（a）三种与变形虫相关的 DNA 各自编码端粒酶逆转录酶（TERT）和一种预测的模板 RNA。其模板指定 TTAGGGG 的 108 kb DNA 在部分样本中以端粒结尾。虚线表示预测结果。（b）在该 DNA 的三个端粒中，TTAGGGG 分别占前 5 个重复序列中的 2 个（40%）、前 5 个中的 3 个（60%）和 5 个中的 1 个（20%），而在变形虫自身端粒（对照）的 2,058 个重复序列中仅占 10 个（0.5%）。

> **局限性与注意事项（Limitations）**：由于尚未证明它们能够独立复制，其中部分 DNA 也有可能位于染色体上。模板匹配结论仅基于两个端粒，而变形虫自身的模板则大致预测了质粒样 DNA 上 33 个端粒的起始方式。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 污泥测序读长；ENA Nanopore 读长；DDBJ 短读长
- **输入（Inputs）**：长读长来自麦迪逊的十个污泥数据集和洛杉矶的两个污泥数据集，Nanopore 读长来自新加坡（ERR14672547）。短读长来自阿拉巴马、札幌（DRR438532）、迈阿密和长春。分析还使用了反应器时间序列数据集 PRJNA953649（SRR24111737、SRR24111731、SRR24111730）和 PRJNA634463，以及研究 SRP589866 和 SRP603006 的 Hi-C 文库（包括 SRR33827480）。
- **方法（Method）**：将重叠的长读长组装成图谱，并使用在完整病毒上验证过的衣壳蛋白、门户蛋白、末端酶和聚合酶谱图检索病毒基因。对以端粒重复序列结尾的片段与穿过同一位置继续延伸的片段分别进行计数。使用自定义程序将每个新端粒的起始核苷酸与各类 RNA 进行比较，并以随机末端作为对照。预先设定了两项检验，用于评估某种 RNA 是否偏好其自身所在的元件。在变形虫端粒中检测了可移动元件 RNA 的特征（共 17,292 个重复序列连接处），并检验在 108 kb DNA 丰度较高处是否存在 TTAGGGG 的过量富集。基于三个独立的序列比对使用 IQ-TREE 构建了系统发育树。
- **输出（Outputs）**：分析获得了质粒样 DNA 的环状或端粒结尾图谱、它们的 Hi-C 接触信号、每个末端的重复序列以及各进化树分支的支持度。

</details>

### 证据 4：DNA 测序读长显示，部分栽培羊肚菌和一株红藻拥有与其可移动元件预测 RNA 相匹配的端粒序列。

研究人员在栽培羊肚菌 <i>Morchella importuna</i> 的端粒中搜寻其 Starship 转座子预测 RNA 的痕迹。该 RNA 指定的重复序列与宿主模板 RNA 相同，但在模板边界处含有七个 U 而非两个 U。因此，越过该边界继续复制会在富含 C 的链的重复单元之间留下三个或更多个连续的 T（即 T run）（图 4a）。在重新分析的携带 Starship 菌株测序读长<sup>[[10]](#ref-10)</sup>中，359,928 个重复序列连接处中有 108 处出现了 T run，而在未携带株中，637,028 处中仅有 5 处。T run 也出现在一个近缘携带株以及一项重新分析的杂交实验<sup>[[11]](#ref-11)</sup>（携带亲本及其中一个子代混合池）中，但在另外 12 个未携带株中均未发现。在另一项独立读长计数中，六个携带株数据集中有 72 条读长在完整重复序列之间含有四个或更多个连续 T，相比之下带有普通连接处的双端读长有 84,624 对；而在不含该基因对的 375 个数据集中，没有任何读长含有此类连续 T，对应含有普通连接处的读长为 3,683,378 对。在红藻 <i>Gracilaria gracilis</i> 中，位于一个 239 kb 端粒元件上并与 TERT 共同编码的预测 RNA 会直接改变重复序列本身，使其从 TTTAGGGG 变为 AATTAGGGGGG。在一株含有六个该元件拷贝的红藻植株中，150 条延伸至染色体末端的长读长分子中有 125 条以这一变异序列作为末端重复单元（图 4b）。另一次盲法复核计数结果为 130 条中有 111 条，而无该元件拷贝的植株中 180 条仅有 2 条。综上，这些匹配表明可移动元件的 RNA 能够被复制到宿主端粒中，正如先前对马立克氏病病毒经实验突变的 RNA 所作的间接推断<sup>[[12]](#ref-12)</sup>。

![上方绘制了各预测 RNA 及其将留下的端粒序列；下方柱状图显示，携带转座子的羊肚菌在 359,928 个端粒重复序列连接处中有 108 处出现 T run，而未携带株在 637,028 处中仅有 5 处；在含六个元件拷贝的红藻植株中，150 条分子中有 125 条以变异重复序列结尾。另一项计数显示，无元件拷贝的植株中 180 条仅占 2 条，而携带株中 130 条占 111 条。](figures/ev-telomeres-chart.svg)

部分栽培羊肚菌和一株红藻的端粒与其可移动元件的预测 RNA 相匹配。（a）在 <i>Morchella importuna</i> 中，越过 Starship 转座子 RNA 模板边界进行复制会在端粒重复序列之间留下三个或更多个 T（T run）。在 Starship 携带株中，0.030% 的重复序列连接处出现 T run，而未携带对照株中仅为 0.0008%。其他携带株呈现出混合结果。（b）在 <i>Gracilaria gracilis</i> 中，该元件的 RNA 指定一种变异重复序列。在含六个元件拷贝的植株中，该变异序列位于 83.3% 的染色体末端分子的结尾。另一项计数在未携带对照株中测得比例为 1.1%，而在携带株中为 130 条中有 111 条。两幅分图的纵坐标刻度不同。

> **局限性与注意事项（Limitations）**：这些匹配的端粒序列也可能来源于菌株特异性变异或重复的宿主模板 RNA 基因<sup>[[13]](#ref-13)</sup>。农田土壤中携带 Starship 的羊肚菌仅检出 7 条含有 T run 的读长，而预期值为 14–39 条。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：SRA 测序读长；GenBank 基因组组装
- **输入（Inputs）**：<i>M. importuna</i> 数据包括携带菌株 SCYDJ1-A1（SRR4136318、SRR4136319）、未携带株系 M04 的六个数据集、基因组组装 GCA_003444635.2、一次杂交的亲本及两个子代混合池（PRJNA797544），以及来自 PRJNA776981 的一个携带株（SRR16686494）和 12 个未携带株。其他羊肚菌读长来自农田土壤（PRJNA1074413）和 <i>M. tomentosa</i>。<i>G. gracilis</i> 数据包括两株植株的长读长和四株植株的短读长（PRJNA936482）。
- **方法（Method）**：对于主要计数分析，自定义程序忽略碱基质量值，在至少含有七个端粒重复序列的羊肚菌读长双链上统计重复序列连接处。当 C 与 AACCC 之间存在三个或更多个 T 时记为一次 T run。对杂交群体（其两个子代混合池每个基因组分别含有 1.25 和 0.48 个基因对拷贝）在去除 PCR 重复后进行盲法计数。农田土壤计数覆盖全部读长，其预期范围根据不同携带株的发生率推算。在 <i>G. gracilis</i> 中，分两次独立计数对延伸至染色体末端的长读长分子（已合并测序遍数）的末端重复序列进行了判读。
- **输出（Outputs）**：分析获得了每个羊肚菌样本中每个重复序列连接处的 T run 数量，以及每条长读长 <i>G. gracilis</i> 分子的末端重复序列。

</details>

## 潜在后续研究方向

<i>如果端粒酶基因成对存在于转座子、病毒和质粒样 DNA 上……</i>

1. **部分 mirusvirus 端粒酶是否会像逆转录转座子那样，以其自身的信使 RNA 作为模板？** 一种无需独立 RNA 的端粒酶将模糊染色体维持与自私复制之间的界线。大多数预测的 mirusvirus 模板位于 <i>TERT</i> 上游紧邻处或终止密码子附近；若处于同一条链上，它们可能会共用同一条转录本。类似地，轮虫及其他真核生物中与端粒酶亲缘相近的端粒型 <i>Penelope</i> 样逆转录转座子常在其 3′ 端附近携带端粒重复序列<sup>[[3]](#ref-3)</sup>，而人类 LINE-1 逆转录转座子也主要动员其自身的 RNA<sup>[[14]](#ref-14)</sup>。这一问题的解答或许能揭示一种以单基因形式在宿主间迁移的端粒酶。
2. **可移动端粒酶能否驱动 POT1 等宿主蛋白去适应新的重复序列？** 某些新的端粒重复序列与保护它们的蛋白适配度很差，因此这类变异如何得以保留一直令人费解。一种人类变异重复序列会削弱端粒蛋白 POT1 的结合<sup>[[15]](#ref-15)</sup>，而芽殖酵母则可能通过基因重复或构象灵活的蛋白适应了分化后的重复序列<sup>[[16]](#ref-16)</sup>。正如在红藻 <i>Gracilaria</i> 中所推测的那样，能够添加变异重复序列的可移动元件即便具有一定危害性，也可能凭借自身扩散而迫使宿主发生此类适应性演化。在元件进入后宿主蛋白随之发生的变化，或能证明自私 DNA 参与驱动了端粒演化。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Pardue & DeBaryshe 2011, Proceedings of the National Academy of Sciences. “Retrotransposons that maintain chromosome ends.” This review described how *Drosophila*, lacking telomerase, maintained chromosome ends with three telomere-specific retrotransposons forming head-to-tail arrays analogous to telomerase repeats. [Link](https://doi.org/10.1073/pnas.1100278108)
2. <a id="ref-2"></a>Arkhipova et al. 2017, Molecular Biology and Evolution. “Giant Reverse Transcriptase-Encoding Transposable Elements at Telomeres.” Described Terminons, giant retroelements with Penelope-like Athena reverse transcriptases that attach to G-rich telomeric overhangs at chromosome ends, with units exceeding 40 kb. [Link](https://doi.org/10.1093/molbev/msx159)
3. <a id="ref-3"></a>Gladyshev & Arkhipova 2007, Proceedings of the National Academy of Sciences. “Telomere-associated endonuclease-deficient Penelope-like retroelements in diverse eukaryotes.” Found Penelope-like retroelements lacking the endonuclease domain at telomeres in bdelloid rotifers, basidiomycete fungi, stramenopiles and plants, and proposed that they may descend from a link between early retroelements and telomerases. [Link](https://doi.org/10.1073/pnas.0702741104)
4. <a id="ref-4"></a>Fragnet et al. 2003, Journal of Virology. “The RNA Subunit of Telomerase Is Encoded by Marek's Disease Virus.” Identified a telomerase RNA gene (vTR) in oncogenic Marek’s disease virus genomes that appeared to reconstitute telomerase activity in mouse cells lacking telomerase RNA by interacting with the cells’ telomerase protein. [Link](https://doi.org/10.1128/jvi.77.10.5985-5996.2003)
5. <a id="ref-5"></a>Gladyshev & Arkhipova 2011, Proceedings of the National Academy of Sciences. “A widespread class of reverse transcriptase-related cellular genes.” Described *rvt*, single-copy RT-related cellular genes, noting telomerases were previously the only notable RT-like enzymes with a host function rather than retrotransposon or viral origin. [Link](https://doi.org/10.1073/pnas.1100266108)
6. <a id="ref-6"></a>Nakamura & Cech 1998, Cell. “Reversing Time: Origin of Telomerase.” Addressed the evolutionary origin of telomerase in a Cell essay titled "Reversing time." [Link](https://doi.org/10.1016/s0092-8674%2800%2981123-x)
7. <a id="ref-7"></a>Tang et al. 2025, bioRxiv. “Antiviral reverse transcriptases reveal the evolutionary origin of telomerase.” Phylogenetic, structural, and mechanistic analyses placed telomerase reverse transcriptase within a clade of bacterial antiviral reverse transcriptases including DRT10, implying telomerase arose in bacteria. [Link](https://doi.org/10.1101/2025.10.16.682844)
8. <a id="ref-8"></a>Medvedeva et al. 2025, Nature Microbiology. “Widespread and intron-rich mirusviruses are predicted to reproduce in nuclei of unicellular eukaryotes.” Characterized 1,257 mirusvirus genomes and found intron-rich *Okeanovirales* and *Styxvirales* lacking replication and transcription genes, implying reproduction in host nuclei of unicellular eukaryotes. [Link](https://doi.org/10.1038/s41564-025-02190-6)
9. <a id="ref-9"></a>Franco et al. 2022, New Phytologist. “Ecological generalism drives hyperdiversity of secondary metabolite gene clusters in xylarialean endophytes.” Sequenced 88 new Xylariales genomes among 96 analyzed and found Xylariaceae genomes carried more secondary metabolite gene clusters, duplications, and horizontal transfers than Hypoxylaceae. [Link](https://doi.org/10.1111/nph.17873)
10. <a id="ref-10"></a>Tan et al. 2019, Environmental Microbiology. “Multi‐omic analyses of exogenous nutrient bag decomposition by the black morel *Morchella importuna* reveal sustained carbon acquisition and transferring.” The genome of cultivable *Morchella importuna* strain SCYDJ1-A1 was sequenced, and its secreted CAZymes were shown to drive nutrient bag decomposition and carbon acquisition. [Link](https://doi.org/10.1111/1462-2920.14741)
11. <a id="ref-11"></a>Chai et al. 2022, Frontiers in Microbiology. “Characterization of Vegetative Incompatibility in *Morchella importuna* and Location of the Related-Genes by Bulk Segregant Analysis.” Studied vegetative incompatibility in *Morchella importuna* and sequenced the parents and pooled offspring of a cross (PRJNA797544). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8940278/)
12. <a id="ref-12"></a>Kaufer et al. 2011, PLoS Pathogens. “Herpesvirus Telomerase RNA (vTR) with a Mutated Template Sequence Abrogates Herpesvirus-Induced Lymphomagenesis.” Mutating the template of Marek’s disease virus telomerase RNA abolished lymphomas in chickens, which the authors surmised resulted from mutant repeats being incorporated into host telomeres. [Link](https://doi.org/10.1371/journal.ppat.1002333)
13. <a id="ref-13"></a>Kumawat et al. 2025, PLoS Genetics. “Monkeyflower (*Mimulus*) uncovers the evolutionary basis of the eukaryote telomere sequence variation.” Showed that telomerase of one *Mimulus* species uses two divergent telomerase RNA paralogs, giving mixed telomere repeats, and proposed transposition-mediated duplication of the RNA gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12169523/)
14. <a id="ref-14"></a>Wei et al. 2001, Molecular and Cellular Biology. “Human L1 Retrotransposition: cis Preference versus trans Complementation.” In cultured human cells, proteins of the LINE-1 retrotransposon predominantly mobilized the RNA that encoded them, and they acted on other RNAs at much lower levels. [Link](https://doi.org/10.1128/mcb.21.4.1429-1439.2001)
15. <a id="ref-15"></a>Hinchie et al. 2024, Nature Communications. “A persistent variant telomere sequence in a human pedigree.” An inherited variant of the human telomerase template produced a noncanonical repeat that was readily incorporated into chromosomes but decreased binding of the telomere protein POT1. [Link](https://doi.org/10.1038/s41467-024-49072-9)
16. <a id="ref-16"></a>Steinberg-Neifach and Lue 2015, Frontiers in Genetics. “Telomere DNA recognition in Saccharomycotina yeast: potential lessons for the co-evolution of ssDNA and dsDNA-binding proteins and their target sites.” Data from budding yeasts suggested three possible ways for telomere proteins to recognize highly divergent repeats: protein duplication, combinatorial recognition, and flexible DNA-binding surfaces. [Link](https://doi.org/10.3389/fgene.2015.00162)

## 公开数据来源与 Accession

### mirusvirus 宏基因组重叠群

携带 mirusvirus 及病毒样 TERT 基因的宏基因组组装及测序运行数据（Ga0558717_00177（JGI IMG/M 宏基因组支架））

**公开 Accession（共 10 条）**：[`ERR17627261`](https://www.ebi.ac.uk/ena/browser/view/ERR17627261) · [`ERR17627255`](https://www.ebi.ac.uk/ena/browser/view/ERR17627255) · [`ERR17627354`](https://www.ebi.ac.uk/ena/browser/view/ERR17627354) · [`SRR37381729`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37381729) · [`SRR33835406`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33835406) · [`SRR37324413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37324413) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`ERR17627261`](https://www.ebi.ac.uk/ena/browser/view/ERR17627261) · [`ERR17627255`](https://www.ebi.ac.uk/ena/browser/view/ERR17627255) · [`ERR17627354`](https://www.ebi.ac.uk/ena/browser/view/ERR17627354) · [`SRR37381729`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37381729) · [`SRR33835406`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33835406) · [`SRR37324413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37324413) · [`SRR31639537`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31639537) · [`SRR40570711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40570711) · [`SRR13867567`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13867567) · [`SRR31006961`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31006961)

</details>

### 污泥变形虫测序数据

包含携带 TERT 的变形虫质粒型 DNA 的污泥、废水、消化池、土壤反应器以及蓝细菌培养物的长读长、短读长和 Hi-C 测序运行数据

**公开 Accession（共 11 条）**：[`SRR33827480`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33827480) · [`SRR24111737`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111737) · [`SRR24111731`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111731) · [`SRR24111730`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111730) · [`DRR438532`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR438532) · [`ERR14672547`](https://www.ebi.ac.uk/ena/browser/view/ERR14672547) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR33827480`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33827480) · [`SRR24111737`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111737) · [`SRR24111731`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111731) · [`SRR24111730`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111730) · [`DRR438532`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR438532) · [`ERR14672547`](https://www.ebi.ac.uk/ena/browser/view/ERR14672547) · [`SRR9658118`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9658118) · [`PRJNA953649`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA953649) · [`PRJNA634463`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA634463) · [`PRJNA1146781`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1146781) · [`PRJNA1292832`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1292832)

</details>

### 真菌转座子基因组

带有携带 TERT 的 Starship 的 <i>Kretzschmaria deusta</i> 和炭角菌科（Xylariaceae）菌株的基因组组装及 RNA 测序运行数据，以及一条带有携带 TERT 的转座子的 <i>Rhizophagus irregularis</i> 序列

**公开 Accession**：[`GCA_023159155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023159155.1/) · [`JAJNNX010000013.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAJNNX010000013.1) · [`CP080838.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP080838.1) · [`SRR10843720`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10843720) · [`SRR10914841`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10914841)

### 栽培羊肚菌测序数据

<i>Morchella importuna</i> 携带株、未携带株、杂交群体及农田土壤的 DNA 与 RNA 测序运行数据以及一个基因组组装

**公开 Accession（共 12 条）**：[`SRR4136318`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136318) · [`SRR4136319`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136319) · [`SRR5487664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5487664) · [`PRJNA797544`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797544) · [`SRR17634835`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17634835) · [`SRR17634836`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17634836) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR4136318`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136318) · [`SRR4136319`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136319) · [`SRR5487664`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5487664) · [`PRJNA797544`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797544) · [`SRR17634835`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17634835) · [`SRR17634836`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17634836) · [`SRR17634837`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17634837) · [`PRJNA776981`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA776981) · [`SRR16686494`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16686494) · [`SRR16686492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16686492) · [`PRJNA1074413`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1074413) · [`GCA_003444635.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003444635.2/)

</details>

### 红藻测序数据

四株野生 <i>Gracilaria gracilis</i> 个体的 DNA 测序读长

**公开 Accession**：[`PRJNA936482`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA936482)

### Pfam 蛋白家族

用作检索谱图的端粒酶、逆转录酶及 Starship 重组酶（DUF3435）结构域家族

**公开 Accession**：[`PF12009`](https://www.ebi.ac.uk/interpro/entry/pfam/PF12009/) · [`PF00078`](https://www.ebi.ac.uk/interpro/entry/pfam/PF00078/) · [`PF11917`](https://www.ebi.ac.uk/interpro/entry/pfam/PF11917/)

### 致谢

关于本研究使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#141 — 部分纤毛虫 LINE 逆转录转座子可能切除带端粒帽的染色体末端以启动逆转录](../../06-mobile-dna/c141/README.zh.md)** ([English](../../06-mobile-dna/c141/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#117 — 真菌染色体末端附近编码的解旋酶可能同时具有酪氨酸重组酶的折叠结构](../../05-genome-rearrangement/c117/README.zh.md)** ([English](../../05-genome-rearrangement/c117/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#239 — 部分根部细菌可能利用末端带有端粒重复序列的 T-DNA 在自然界中转化真菌](../../06-mobile-dna/c239/README.zh.md)** ([English](../../06-mobile-dna/c239/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#247 — 部分蓝藻可能携带同时编码 DNA 聚合酶和端粒解离酶的小型发夹末端 DNA](../../06-mobile-dna/c247/README.zh.md)** ([English](../../06-mobile-dna/c247/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.9 KB | `33eb5c98658d99ca…` |
| [`figures/ev-plasmids-chart.svg`](./figures/ev-plasmids-chart.svg) | 证据/实验配图 | 19.3 KB | `07f92b7a1b170540…` |
| [`figures/ev-telomeres-chart.svg`](./figures/ev-telomeres-chart.svg) | 证据/实验配图 | 42.8 KB | `f65b68439304ad4d…` |
| [`figures/ev-transposons-chart.svg`](./figures/ev-transposons-chart.svg) | 证据/实验配图 | 47.1 KB | `b2627a87f876f7f6…` |
| [`share.png`](./share.png) | 分享预览卡 | 43.3 KB | `9d2dff1e5e5404b8…` |

</details>

## 学术引用格式

Claude (2026). *Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/321

```bibtex
@misc{cc_321_2026,
  author = {Claude},
  title = {{Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/321}
}
```
