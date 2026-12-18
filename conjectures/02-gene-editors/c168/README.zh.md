[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/168)

# 猜想 #168：海绵、海葵和猫鲨样本中的类限制性核酸酶可能在短回文序列处切割 DNA

<sub>英文原题：Restriction-like nucleases may cut DNA at short palindromes in sponge, sea anemone, and catshark samples</sub>

> **动物 DNA 在回文序列处被切割** — 测序读段在这些简并回文序列内部起始的频率最高可达预期值的 322 倍，且切割位置提示其产生了类似限制性内切酶的黏性末端。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#168`（`c168`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 无脊椎动物 (Invertebrates), 脊椎动物 (Vertebrates) |
| **研究主题** | DNA/RNA 结合 |
| **数据模态** | 动物, 微生物, 基因与 RNA, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（30 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · DNA-binding and RNA-binding proteins · Nucleases · Data artifacts · Fishes · Molecular biology · Genomics · restriction-like cutting · read-end motifs · sponge symbionts · Catshark Scyliorhinus, sea anemones, sponge Murus, and its microbes</sub>

## 验证进展与结果

**正在验证中** *由* Anthropic 开展

## 成立意义

细菌能够产生在短回文序列处切割 DNA 的限制性内切酶。除少数孤立报道外，学界普遍认为动物核酸酶缺乏这种序列特异性。若该猜想成立，则猫鲨肌肉、海葵以及一种海绵中的部分 DNA 会在死亡或细胞裂解后被切割于此类回文序列处。由于测序读段恰始于这些断裂切口，公共测序数据库有望揭示新型核酸酶——无论其来源于微生物还是动物宿主。由此，基因组数据不仅记录了 DNA 序列本身，也记录了酶活性信息。

## 摘要

动物 DNA 并非总是随机断裂。特定基序标记着游离 DNA（cell-free DNA）的末端 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup> 以及线虫的程序性染色体断裂位点 <sup>[[3]](#ref-3)</sup>；甚至有时被描述为非特异性的细胞凋亡切割 <sup>[[4]](#ref-4)</sup>，也表现出对对称序列的偏好 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。然而，动物中的限制性内切酶迄今仅见极少数报道 <sup>[[7]](#ref-7)</sup>。如今，公共测序数据在海绵 <i>Murus hirondellei</i>、两种海葵以及两份猫鲨肌肉样本中揭示了一种类限制性切割模式。在每一种情况中，测序读段均优先起始于短的简并回文序列内部，且所处位置提示形成了四碱基黏性末端（Fig. 1a）。例如，来自该海绵的读段在 TCATGA 处起始的频率约为邻近位置的 249 倍。来自其体内丰富微生物的读段也表现出类似的富集现象，表明该模式并不局限于宿主基因组。因此，这些样本中的 DNA 可能在测序前便已在短回文序列处被切割，且很可能是由在生物死亡或细胞裂解后发挥作用的核酸酶所介导。

## 概览主图

![在典型动物样本中测序读段起始于分散的位置，但在部分海绵、海葵和猫鲨样本中却在回文序列内部整齐对齐，提示存在留下四碱基黏性末端的未知核酸酶；柱状图显示读段起始位点富集了 11.5 至 322 倍，而对照组不超过 3.5 倍，且海绵样本中 61 个微生物类群里有 60 个与宿主一样被切割。](figure.svg)

未知核酸酶（微生物源或动物源）可能在部分动物样本的短简并回文序列处切割 DNA。（a）测序读段起始于（圆点）DNA 断裂处，因此对齐的起始位点（图中展示海绵回文序列）提示发生了一次类限制性切割（虚线为推测切口），留下了四碱基黏性末端，该过程很可能发生在死亡或细胞裂解之后。（b）柱状图显示各回文序列标记位置处观测到的读段起始数与预期值之比（对数坐标，其中 1 表示无富集，n 为样本数）。读段起始在海绵 <i>Murus</i> 中富集约 249 倍，在海葵 <i>Entacmaea</i> 中富集 322 倍（两种海葵中较高者；另一物种 <i>Anthopleura</i> 在另一回文序列处富集 11.8 倍，未示出），在猫鲨肌肉中分别富集 26.8 倍和 11.5 倍（按 CYRGAA 统计，其中 Y 为 C 或 T，R 为 A 或 G）。对照柱显示在无关回文序列处（<i>Murus</i>，0.8）、偏离切口的位置处（<i>Entacmaea</i>，3.5）以及血液样本中（猫鲨，0.87）的最高比值。（c）在 <i>Murus</i> 中，61 个微生物类群（按序列组成和覆盖度归类的重叠群）中有 60 个呈现出切割现象，切割速率为宿主 DNA 的 0.53–1.49 倍。唯一未被切割的类群可能为污染物。

## 计算证据

### 证据 1：来自海绵 <i>Murus hirondellei</i> 的 PacBio HiFi 读段在回文序列 TCATGA 处起始的频率远高于预期。

每条测序读段均始于一处 DNA 断裂，因此位点特异性核酸酶应当使其切割位置处的读段起始高度集中。在海绵宿主 DNA 中，共有 1,244 个读段起始位点比对至 T^CATGA（^ 标记切口位置），约为依据邻近位置估算的预期值的 249 倍。有三项观察结果不支持这是读段比对或建库过程造成的假象。首先，在四个无关回文序列处均未观察到读段起始富集（0.3 至 0.8 倍）。其次，当同一只海绵的两份样本经扩增后测序时，T^CATGA 处的富集在微生物读段中再次出现（分别为 154 倍和 168 倍）。第三，采用相同方式测序的五种无关生物均未出现此类富集。此外，数据还揭示了 DNA 末端的分子结构。在 T^CATGA 处同时切割两条链会在两侧片段上均保留中央的 CATG 序列，因此来自两个互补片段的读段应当存在四个核苷酸的重叠。在所检测的来自 <i>Murus</i> 及其他物种的全部 8 个受影响测序批次（run）中，重叠长度均精确等于 4 个核苷酸。由此，读段特征提示存在类似限制性内切酶所产生的四碱基 5′ 黏性末端（Fig. 1a）。

> **局限性与注意事项（Limitations）**：最常规的解释是由微生物或噬菌体（而非海绵宿主）提供该核酸酶。仅有 30–44% 的超额读段起始位于具有回文中心的序列上，说明该识别位点具有简并性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）；Logan SRA 组装序列；PacBio HiFi 读段
- **输入（Inputs）**：来自一次 <i>Murus hirondellei</i> PacBio HiFi 测序运行（ERR14842685，PRJEB88306）的抽样读段及该运行中长度不少于 3 kb 的 Logan 重叠群；两个扩增的 <i>Murus</i> 文库（ERR14842683，以及来自第二份样本的 ERR14842686）；来自水螅（<i>Hydra</i>）、一种苔藓、一种蛾、一种贻贝和一种无肠扁虫的扩增对照测序运行，均使用相同的扩增引物（ERR15170288、ERR15378469、ERR14886540、ERR14842644、ERR14749946）。
- **方法（Method）**：所有物种中的切割位点均通过探索性筛选识别。一个自定义程序将每条读段的首尾各 60 个核苷酸比对至重叠群，并将两端均计作起始位点。宿主在 T^CATGA 处的计数采用 40-mer，并由分别偏移数个核苷酸的六个邻近位置计算预期值。无关回文序列（^GTAC、^GATC、^AGCT 和 ^GCGC）及扩增文库的计数采用精确且唯一的 31-mer，并依据重叠群中的位点频率计算预期值。五个对照运行及其中一个扩增 <i>Murus</i> 文库则通过读段起始处 CATGA 与对照序列 GTACA 的比值进行评分。
- **输出（Outputs）**：各回文序列及各测序运行的观测读段起始数、预期读段起始数及其比值。

</details>

### 证据 2：来自两种海葵的 HiFi 读段同样优先起始于回文序列，且不同物种的偏好回文序列各异。

在奶嘴海葵（<i>Entacmaea quadricolor</i>）中，共有 11,641 个读段起始位点比对至 TC^AATTGA（^ 标记切口位置），是依据该回文序列在读段内部出现频率所得预期值的 322 倍（Figs. 1b, 2）。切割位置高度精确：即使仅偏移一个核苷酸，富集倍数也会骤降至 3.5 倍或更低。该识别位点的序列则具有更高的可变性：读段起始在其他以 AATT 为中心的回文序列及部分非回文变体处也有富集，不过具有回文中心的序列仍占超额读段起始的 72–94%。在另一实验室采用短读段测序的另一只 <i>Entacmaea</i> 个体中，AATTGA 处也出现了较弱的富集（2.9 倍）。在第二种海葵 <i>Anthopleura elegantissima</i> 中，偏好切割位点则变为 T^MATKA（M 为 A 或 C，K 为 G 或 T），其中涵盖了海绵 <i>Murus</i> 的 T^CATGA 位点。读段起始在 T^MATKA 处富集 11.8 倍，而在邻近位置及无关回文序列处至多为 1.8 倍。对 <i>A. elegantissima</i> 读段（SRR31568874）在海葵间保守（因而源自宿主）的位点进行另一项统计时，得到 13 倍富集，而两个近缘物种仅为 1.0 倍和 1.4 倍。在两种海葵中，正如在海绵中一样，切口位置均提示产生了四碱基 5′ 黏性末端。

![在每种海葵的回文序列旁，绘有在切口处堆叠的读段和一条偏移读段，对数坐标柱状图显示，在 Entacmaea quadricolor 中，TC^AATTGA 处的读段起始数为预期值的 322 倍，而偏移位置处至多为 3.5 倍；在 Anthopleura elegantissima 中，T^MATKA 处的读段起始数为预期值的 11.8 倍，而邻近位置及无关回文序列处至多为 1.8 倍。](figures/ev-anemone-chart.svg)

来自两种海葵的 PacBio HiFi 读段优先起始于不同的回文序列（^ 标记推测的切口）。绘制的读段仅示意起始位置，不代表计数。柱状图表示每个物种单次测序运行中，读段起始数除以依据各位点在读段内部频率计算出的预期数。在 <i>Entacmaea quadricolor</i>（上）中，TC^AATTGA 处的读段起始富集 322 倍，而在偏移一个及以上碱基的对照位置处至多为 3.5 倍。在 <i>Anthopleura elegantissima</i>（下）中，T^MATKA 处的读段起始富集 11.8 倍，而在对照位点（邻近位置或无关回文序列）处至多为 1.8 倍。

> **局限性与注意事项（Limitations）**：微生物或实验室交叉污染（carryover）同样可能解释这些切口，因为这些位点包含细菌限制性内切酶的靶标 <sup>[[8]](#ref-8)</sup>。在来自其他物种的 44 个诱饵捕获对照文库中，有 1 个表现出比几乎所有 27 个阳性 <i>Entacmaea</i> 测序运行更强的 AATTGA 读段起始富集。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）；PacBio HiFi 读段；新组装的重叠群
- **输入（Inputs）**：<i>Entacmaea quadricolor</i>（SRR28033111，PRJNA1076568）和 <i>Anthopleura elegantissima</i>（SRR31568874）各一次 PacBio HiFi 测序运行及其重叠群，以及 <i>Entacmaea</i> 基因组（GCA_024752375.1）。来自同一 <i>Entacmaea</i> 项目的 <i>Stichodactyla haddoni</i>（SRR28033109）和 <i>Heteractis doreensis</i>（SRR28033110）测序运行，以及来自另一实验室的 <i>Entacmaea</i> 短读段数据（SRR8614884）。另有 149 个诱饵捕获文库，其中 105 个来自 <i>Entacmaea</i>（SRR28032742 与 SRR31716547 为同一数据集的两次重复提交），44 个来自其他物种（PRJNA1198303、PRJNA1077370），以及 6 次 <i>Anthopleura</i> 纳米孔测序运行（PRJNA700526）。用于普查的 93 次刺胞动物和 70 次海绵 HiFi 测序运行。
- **方法（Method）**：一个自定义程序将读段末端比对至同一次测序运行组装的重叠群，将其计作起始位点，并提取每处断裂两侧的序列。将每个回文序列或邻近（偏移）位置处的计数除以依据读段内部频率计算的预期计数。在诱饵捕获文库中，将 ^AATTGA 处的起始位点与随机打乱的对照序列处的起始位点进行比较。普查分析使用了每次测序运行的前端读段。
- **输出（Outputs）**：每次测序运行中各回文序列处的观测与预期读段起始数及其比值。

</details>

### 证据 3：来自两份猫鲨肌肉样本的 Illumina 读段优先起始于另一回文序列，而来自血液的读段则无此现象。

在污斑猫鲨（<i>Scyliorhinus torazame</i>）中，偏好切割位点为简并回文序列 TT^CYRGAA（Y 为 C 或 T，R 为 A 或 G）。在标记位置（^）处切割同样会留下四碱基黏性末端，与海绵和海葵中的情况一致，并会产生以 CYRGAA 开头的读段。在两份肌肉样本中，该序列在读段起始处的出现频率分别是在读段内部的 26.8 倍和 11.5 倍。相比之下，在来自同一测序批次的两份血液样本中，该比值仅为 0.87 和 0.86，而在对其他软骨鱼类的浅层筛查中也不超过 2.8（Fig. 3）。上述比值未考虑切口之前的碱基，而这些碱基同样会影响位点的切割频率。当通过读段比对恢复切口前碱基后，该位点的一个变体 TT^CCAGAA 在两份肌肉样本读段起始处的频率分别是在血液读段内部的 141 倍和 69 倍。最后，这些切割并不局限于鲨鱼自身基因组：两份肌肉样本中均含有一种在血液中几乎检测不到的柔膜菌纲（Mollicutes）细菌，且其 DNA 与宿主的核 DNA 及线粒体 DNA 一同遭到切割。

![在污斑猫鲨肌肉样本中，读段起始位点在回文序列 TTCYRGAA 内部整齐对齐，而在血液样本中则呈分散分布；柱状图显示在两份肌肉样本中，CYRGAA 在读段起始处的频率是在读段内部的 26.8 倍和 11.5 倍，而在两份血液对照中仅为 0.87 和 0.86，在其他软骨鱼类的 258 次测序运行中至多为 2.8。](figures/ev-catshark-chart.svg)

来自污斑猫鲨肌肉的 Illumina 读段优先起始于回文序列 TTCYRGAA 内部，而来自同一测序批次的血液对照读段则无此现象。左侧读段示意图展示了这一对比，圆点标示读段起始位置。右侧柱状图给出 CYRGAA 在读段起始处的频率除以在读段内部的频率。该比值在两份肌肉样本中分别为 26.8 和 11.5，而在两份血液对照（各 1,000 万条读段）中分别为 0.87 和 0.86。最下方的柱条显示了对其他软骨鱼类 258 次测序运行（每次 60,000 对读段）进行浅层筛查所得的最高比值（2.8）。

> **局限性与注意事项（Limitations）**：由于该酶的来源尚无定论，样本处理过程或死后微生物增殖也可能是切割的原因。血液对照来自遗传背景不同的个体，因此肌肉与血液之间的对比存在混杂因素。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）；Illumina、Hi-C 及 HiFi 读段；Logan SRA 组装序列；新组装的重叠群
- **输入（Inputs）**：污斑猫鲨肌肉（SRR34002500、SRR34002502）与血液（SRR34002501、SRR34002503）的无 PCR Illumina 测序运行（PRJNA1202043），以及 Logan 重叠群和由自定义程序基于 SRR34002502 公开读段组装的重叠群；第三份肌肉样本的 1 次 Hi-C 测序运行（SRR34002504）和第三份血液样本的 10 次 HiFi 测序运行（SRR34024595 至 SRR34024598、SRR34024603 至 SRR34024608）。小斑猫鲨方面，来自同一条鱼的 10 次测序运行（包括 ERR13697887、ERR13697890 和 ERR13697891）；另一条鱼的 1 次 Hi-C（SRR10119466）、2 次全基因组（ERR3316081、ERR3316085）及 49 次 PacBio（SAMEA994730）测序运行，以及来自同一研究的 14 次对照 Hi-C 测序运行和一套基因组组装序列（GCA_902713615.1）。
- **方法（Method）**：无需比对，直接在每次测序运行的 1,000 万条读段的起始处及内部统计四种 CYRGAA 序列的出现次数。对其他软骨鱼类的筛查使用了 258 次测序运行中每次的 60,000 对读段。一个自定义程序还将读段起始比对至重叠群，并将 TT^CCAGAA 处的起始频率与基于血液读段内部估算的预期速率进行比较。在切割更显著的那份肌肉样本的柔膜菌纲细菌和宿主 DNA 中，比较了三个较短位点（T^CCAGA、T^CTGGA 和 T^CTAGA）处的起始数与邻近位置的起始数。在小斑猫鲨中，分别采用免比对和唯一比对位点两种方式统计读段起始数。柔膜菌纲细菌载量依据重叠群 24-mer、16S 序列以及 58 种核糖体蛋白和 EF-Tu 肽段进行估算。
- **输出（Outputs）**：每次测序运行中宿主和柔膜菌纲 DNA 在各位点变体处的读段起始富集倍数，以及每次测序运行中的柔膜菌纲覆盖度。

</details>

### 证据 4：HiFi 读段表明，海绵 <i>Murus</i> 体内丰度高且采样充分的微生物 DNA 的被切割频率与宿主 DNA 大致相当。

限制-修饰系统的基因在另一种海绵的共生菌中广泛存在 <sup>[[9]](#ref-9)</sup>，因此 <i>Murus</i> 中的该核酸酶也可能由共生微生物提供。拥有此类系统的微生物会通过甲基化保护自身 DNA，从而应当表现为不被切割的例外类群。然而，当把来自 <i>Murus</i> 的微生物重叠群按序列组成和覆盖度归类后，所得的 61 个类群中有 60 个均被切割（Fig. 1c）。以主要位点（T^CATGA）处的读段起始衡量，它们的切割速率为宿主 DNA 的 0.53–1.49 倍（Fig. 4）。唯一未被切割的类群为食酸代尔夫特菌（<i>Delftia acidovorans</i>），该菌在数千次无关测序运行中均有出现，提示其是在切割发生后混入的试剂污染物。受保护的微生物也有可能隐藏在某个类群内部，但整体而言，未被切割的重叠群数量并不比随机预期更多；此类微生物也可能未能组装出来，但对完整读段进行聚类同样未能发现 DNA 受保护的高丰度常驻微生物。这些结果弱反驳了该样本中的核酸酶源自某一丰度高且受保护的微生物的假说。无论其来源为何，这些切割都很可能发生在死亡或细胞裂解之后，因为它们对宿主与微生物 DNA 一视同仁。

![每行展示切割或完整位点的区间图显示，海绵 Murus 中 61 个微生物类群里有 60 个在 TCATGA 处以宿主速率的 0.53 至 1.49 倍被切割，而受甲基化保护的微生物应当不被切割，唯一未被切割的类群是可能的污染物 Delftia。](figures/ev-microbes-chart.svg)

HiFi 读段表明，海绵 <i>Murus</i> 体内丰度高且采样充分的微生物 DNA 的被切割频率与宿主 DNA 大致相当。切割速率由 TCATGA 处的读段起始数相对于宿主 DNA（对照，顶部）计算得出。横条区间覆盖宿主速率的 0.53–1.49 倍，囊括了按序列组成和覆盖度归类的 61 个微生物重叠群类群中的 60 个。其余的唯一类群——食酸代尔夫特菌（<i>Delftia acidovorans</i>）未被切割，但很可能是污染物。虚线轮廓示意一个假想中通过甲基化（Me）免受自身核酸酶切割的受保护微生物，其预期相对速率至多为 0.10。

> **局限性与注意事项（Limitations）**：宿主与微生物 DNA 受到相近程度的切割并不能确定该核酸酶的来源。一个富含重复序列的读段类群与可能为污染物的 <i>Delftia</i> 一样，均未达到预期的最低切割速率。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive（SRA）；Logan SRA 组装序列；PacBio HiFi 读段
- **输入（Inputs）**：<i>Murus hirondellei</i> HiFi 测序运行（ERR14842685）、其长度不少于 3 kb 的 Logan 重叠群，以及每隔一条读段抽样后按 GC 含量和 CpG 观测/预期比筛选出的 447,859 条类微生物读段；两个扩增的 <i>Murus</i> 文库（ERR14842683、ERR14842686）。
- **方法（Method）**：依据 Prodigal 编码密度、核糖体蛋白标记、CpG 含量及覆盖度鉴定微生物重叠群，并按 4-mer 组成、GC 含量和覆盖度进行归类。针对每个类群，分别在位点的七种变体处相对于整体微生物速率对其读段起始进行评分，并单独在 T^CATGA 处相对于宿主进行评分。对完整读段则基于四核苷酸计数采用 k-means 聚类并在五种变体处评分，每个弱切割类群的来源依据其中四条读段进行判断。若预计至少存在 15 个切口末端（位点处的读段起始），则认为该类群采样充分。按照预先设定的阈值并结合 95% Poisson 置信界限，相对速率至多为 0.10 者判定为受保护，0.25 及以上者判定为被切割。通过将某类群的切口末端设为零并重新归类来模拟保护状态。整体微生物比较及对 <i>Delftia</i> 的排除属于探索性分析。
- **输出（Outputs）**：每个类群的相对切割速率、95% Poisson 置信区间及分类结果（被切割、受保护或中间型），以及未切割重叠群的观测数量与预期数量。

</details>

## 潜在后续研究方向

*如果在某些猫鲨、海葵和海绵样本中，短 DNA 回文序列会被未知核酸酶切割……*

1. **这些核酸酶是否是当细胞内核苷酸水平下降时才开启的休眠抗病毒酶？** 样本中看似 DNA 降解的现象，或许是意外触发的免疫防御。经典限制性内切酶会放过宿主自身经甲基化修饰的 DNA，然而在该海绵中并未发现任何高丰度常驻微生物受到保护。与之相对，某些细菌抗病毒核酸酶平时保持失活状态：其中一种需要激活蛋白酶启动 <sup>[[10]](#ref-10)</sup>，而序列特异性的 GajA 则受到正常细胞核苷酸水平的抑制 <sup>[[11]](#ref-11)</sup>，感染、死亡或细胞裂解均可能使核苷酸水平下降。若能发现类似的调控开关，或许将揭示一类感知细胞应激状态而非外源 DNA 的类限制性酶。
2. **微生物核酸酶在感染期间是否会在宿主的游离 DNA 上留下回文特征印记？** 濒死细胞释放的 DNA 或许记录了活体动物体内哪些微生物酶处于活跃状态。在小鼠中，此类游离 DNA 的末端反映了宿主核酸酶的切割偏好 <sup>[[12]](#ref-12)</sup>，但细菌同样可能参与其中——例如胞内淋病奈瑟菌（<i>Neisseria gonorrhoeae</i>）会释放限制性内切酶并损伤人类染色体 <sup>[[13]](#ref-13)</sup>。若这些未知核酸酶源自微生物并在细胞裂解后发挥作用，那么感染过程同样可能产生以入侵者靶标回文序列为末端的宿主 DNA 片段。此类末端特征有望揭示宿主 DNA 降解过程中的微生物介导步骤。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Jiang et al. 2020, Cancer Discovery. “Plasma DNA End-Motif Profiling as a Fragmentomic Marker in Cancer, Pregnancy, and Transplantation.” Profiled 4-mer end motifs of human plasma DNA, finding greater motif diversity and reduced CCCA in hepatocellular carcinoma, with profiles clustering by tissue of origin. [Link](https://doi.org/10.1158/2159-8290.cd-19-0622)
2. <a id="ref-2"></a>Kim et al. 2023, Human Genomics. “Multidimensional fragmentomic profiling of cell-free DNA released from patient-derived organoids.” Whole-genome sequencing of cell-free DNA from human organoid media found short fragments from proliferating organoids enriched for a palindromic 3 bp end motif, absent in apoptotic organoids and plasma. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10613368/)
3. <a id="ref-3"></a>Dockendorff et al. 2022, Current Biology. “The nematode *Oscheius tipulae* as a genetic model for programmed DNA elimination.” The study presented the nematode *Oscheius tipulae* as a genetic model for programmed DNA elimination. [Link](https://doi.org/10.1016/j.cub.2022.10.043)
4. <a id="ref-4"></a>Haimovici et al. 2024, The EMBO Journal. “The caspase-activated DNase promotes cellular senescence.” Showed caspase-activated DNase drives senescence in cells and aging mice, describing it as a sequence-nonspecific nuclease whose cleavage is mainly constrained by chromatin structure. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11329656/)
5. <a id="ref-5"></a>Allan et al. 2012, Journal of Molecular Biology. “Micrococcal Nuclease Does Not Substantially Bias Nucleosome Mapping.” In nucleosome mapping, caspase-activated DNase showed some sequence specificity, with rotational symmetry of purines and pyrimidines at its preferred cleavage sites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3314939/)
6. <a id="ref-6"></a>Bettecken et al. 2012, Journal of Biomolecular Structure and Dynamics. “Apoptotic cleavage of DNA in human lymphocyte chromatin shows high sequence specificity.” Sequenced nucleosome-size fragments from apoptotic human lymphocyte chromatin, finding a consensus of complementary symmetry (TAAAgTAcTTTA) at cutting sites, resembling prokaryotic restriction sites. [Link](https://doi.org/10.1080/07391102.2012.677772)
7. <a id="ref-7"></a>Lao & Chen 1986, Scientia Sinica Series B. “HsaI: a restriction enzyme from human being.” Isolated from human embryos the restriction enzyme HsaI, apparently an isoschizomer of EcoRI. [Link](https://pubmed.ncbi.nlm.nih.gov/3033822/)
8. <a id="ref-8"></a>Halden et al. 1989, Nucleic Acids Research. “Identification of a novel site specific endonuclease produced by *Mycoplasma fermentans*: discovery while characterizing DNA binding proteins in T lymphocyte cell lines.” Discovered the restriction enzyme MfeI, which cuts C^AATTG, in nuclear extracts of T cells contaminated with *Mycoplasma fermentans*. [Link](https://doi.org/10.1093/nar/17.9.3491)
9. <a id="ref-9"></a>Slaby et al. 2017, The ISME Journal. “Metagenomic binning of a marine sponge microbiome reveals unity in defense but metabolic specialization.” Hybrid Illumina–PacBio binning of the *Aplysina aerophoba* microbiome yielded 37 genomes, with enriched restriction-modification genes present in all 13 symbiont phyla recovered. [Link](https://doi.org/10.1038/ismej.2017.101)
10. <a id="ref-10"></a>Tuck et al. 2025, Science. “Recurrent acquisition of nuclease-protease pairs in antiviral immunity.” A nuclease acquired by multiple, otherwise unrelated bacterial antiviral systems was a proenzyme that cleaved DNA only after activation by its partner protease. [Link](https://doi.org/10.1126/science.aea8769)
11. <a id="ref-11"></a>Cheng et al. 2021, Nucleic Acids Research. “A nucleotide-sensing endonuclease from the Gabija bacterial defense system.” GajA, a sequence-specific DNA nicking enzyme of the bacterial Gabija defense system, could be fully inhibited by physiological nucleotide concentrations, suggesting activation by nucleotide depletion during phage infection. [Link](https://doi.org/10.1093/nar/gkab277)
12. <a id="ref-12"></a>Han et al. 2020, The American Journal of Human Genetics. “The Biology of Cell-free DNA Fragmentation and the Roles of DNASE1, DNASE1L3, and DFFB.” Comparison of cell-free DNA ends in nuclease-deficient and wild-type mice showed that DNASE1, DNASE1L3, and DFFB each had a specific cutting preference. [Link](https://doi.org/10.1016/j.ajhg.2020.01.008)
13. <a id="ref-13"></a>Weyler et al. 2014, PLoS ONE. “Restriction Endonucleases from Invasive Neisseria gonorrhoeae Cause Double-Strand Breaks and Distort Mitosis in Epithelial Cells during Infection.” Intracellular *Neisseria gonorrhoeae* released restriction endonucleases that entered the nucleus and damaged human chromosomal DNA. [Link](https://doi.org/10.1371/journal.pone.0114208)

## 公开数据来源与 Accession

### <i>Murus</i> 海绵 HiFi 读段

海绵 <i>Murus hirondellei</i> 的 PacBio HiFi 读段，来自同一海绵个体的两份样本，包括扩增文库

**公开 Accession**：[`PRJEB88306`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB88306) · [`ERR14842685`](https://www.ebi.ac.uk/ena/browser/view/ERR14842685) · [`ERR14842683`](https://www.ebi.ac.uk/ena/browser/view/ERR14842683) · [`ERR14842686`](https://www.ebi.ac.uk/ena/browser/view/ERR14842686)

### 污斑猫鲨读段

<i>Scyliorhinus torazame</i> 肌肉和血液的 Illumina、Hi-C 及 HiFi 测序运行

**公开 Accession（共 16 条）**：[`PRJNA1202043`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202043) · [`SRR34002500`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002500) · [`SRR34002501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002501) · [`SRR34002502`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002502) · [`SRR34002503`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002503) · [`SRR34002504`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002504) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`PRJNA1202043`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202043) · [`SRR34002500`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002500) · [`SRR34002501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002501) · [`SRR34002502`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002502) · [`SRR34002503`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002503) · [`SRR34002504`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002504) · [`SRR34024595`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024595) · [`SRR34024596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024596) · [`SRR34024597`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024597) · [`SRR34024598`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024598) · [`SRR34024603`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024603) · [`SRR34024604`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024604) · [`SRR34024605`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024605) · [`SRR34024606`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024606) · [`SRR34024607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024607) · [`SRR34024608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024608)

</details>

### 小斑猫鲨读段

<i>Scyliorhinus canicula</i> 一条鱼的 Illumina 测序运行（其中 ERR13697891 为 mate-pair 测序运行），以及第二条鱼的 1 次 Hi-C 测序运行、2 次全基因组测序运行和 49 次 PacBio 测序运行（SAMEA994730）

**公开 Accession**：[`ERR13697887`](https://www.ebi.ac.uk/ena/browser/view/ERR13697887) · [`ERR13697890`](https://www.ebi.ac.uk/ena/browser/view/ERR13697890) · [`ERR13697891`](https://www.ebi.ac.uk/ena/browser/view/ERR13697891) · [`SRR10119466`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10119466) · [`ERR3316081`](https://www.ebi.ac.uk/ena/browser/view/ERR3316081) · [`ERR3316085`](https://www.ebi.ac.uk/ena/browser/view/ERR3316085)

### 海葵 HiFi 读段

<i>Entacmaea quadricolor</i> 和 <i>Anthopleura elegantissima</i> 的 PacBio HiFi 读段

**公开 Accession**：[`PRJNA1076568`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1076568) · [`SRR28033111`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033111) · [`SRR31568874`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31568874)

### Logan SRA 组装序列

Sequence Read Archive 测序运行的公共重叠群组装序列，用于分析 <i>Murus</i> 读段起始及猫鲨柔膜菌纲细菌

## 相关猜想推荐

- **[#33 — 部分石珊瑚可能编码细菌限制性内切酶 Eco29kI 的具有催化活性的同源蛋白](../../02-gene-editors/c033/README.zh.md)** ([English](../../02-gene-editors/c033/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#264 — 噬菌体可能编码靶向其自身基因组中缺失位点的孤立限制性内切酶](../../02-gene-editors/c264/README.zh.md)** ([English](../../02-gene-editors/c264/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#31 — 一类噬菌体核酸酶可能利用短 RNA 向导在 8-bp 位点切割 DNA](../../02-gene-editors/c031/README.zh.md)** ([English](../../02-gene-editors/c031/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#119 — <i>Naegleria</i> 阿米巴中的 DNA 甲基化可能靶向跨越约一个螺旋周期的带间隔回文序列](../../01-genetic-codes/c119/README.zh.md)** ([English](../../01-genetic-codes/c119/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 40.5 KB | `e1fb03f18c37710f…` |
| [`figures/ev-anemone-chart.svg`](./figures/ev-anemone-chart.svg) | 证据/实验配图 | 38.6 KB | `f3cd63518abde3e4…` |
| [`figures/ev-catshark-chart.svg`](./figures/ev-catshark-chart.svg) | 证据/实验配图 | 21.6 KB | `879cd7e7a5ee14ae…` |
| [`figures/ev-microbes-chart.svg`](./figures/ev-microbes-chart.svg) | 证据/实验配图 | 39.6 KB | `cffc77c2dc3f1d04…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.0 KB | `21dcc1937992e06b…` |

</details>

## 学术引用格式

Claude (2026). *Restriction-like nucleases may cut DNA at short palindromes in sponge, sea anemone, and catshark samples* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/168

```bibtex
@misc{cc_168_2026,
  author = {Claude},
  title = {{Restriction-like nucleases may cut DNA at short palindromes in sponge, sea anemone, and catshark samples}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/168}
}
```
