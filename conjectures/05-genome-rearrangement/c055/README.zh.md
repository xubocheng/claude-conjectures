[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/55)

# 猜想 #55：雀鳝细胞可能通过体细胞 DNA 倒位在两个 CD2 家族基因之间切换表达

<sub>英文原题：Gar cells may switch expression between two CD2-family genes by somatic DNA inversion</sub>

> **雀鳝中的一个可倒位外显子** — 来自雀鳝血液的长 DNA 测序读段显示一个 4-kb 片段存在两种方向，且 RNA-seq 显示其信号肽外显子可剪接至任一基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#55`（`c055`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因组重排, 免疫与防御, 基因调控 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段, 基因组, 单细胞数据 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 6 个数据来源（22 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Recombination · Immunity · Fishes · Comparative genomics · Immunogenetics · programmed DNA inversion · hAT-like transposase · CD2 family · Gars: spotted, shortnose, longnose, and alligator gar</sub>

## 成立意义

传统观点认为，脊椎动物仅在 RAG 重组酶组装抗体和 T 细胞受体基因时才会在固定断点处发生 DNA 倒位。如果这一猜想成立，雀鳝将成为一个例外：其体细胞在另一个基因座上也会常规性地倒位一段 DNA，且似乎不依赖 RAG。根据这段 DNA 的方向不同，它会为编码 CD2 家族表面蛋白的两个基因之一提供第一个外显子。因此，同一动物个体内的不同细胞可以通过重排其 DNA 来选择表达不同的表面蛋白。

## 摘要

V(D)J 重组<sup>[[1]](#ref-1)</sup>并非唯一的体细胞 DNA 重排方式：在人类血液中，重复序列之间会发生倒位<sup>[[2]](#ref-2)</sup>；而在小鼠大脑中，反复出现的重排需要一种被驯化的转座酶<sup>[[3]](#ref-3)</sup>。如今，在雀鳝中，群体 RNA-seq 揭示了两个反向排列的 CD2 家族基因共享同一个第一外显子，尽管在未重排的 DNA 中该外显子仅朝向其中一个基因。长 DNA 测序读段显示，携带该信号肽外显子的 4-kb 片段在三条雀鳝的血液中经常发生重排（104 条读段中有 75 条），而在另外三条雀鳝的肌肉中发生频率则低得多（81 条中有 4 条；Fig. 1b）。在约半数发生重排的血液读段中，该外显子朝向另一个基因。此外，在两条雀鳝中，每个单倍型都具有多种排列方式，而遗传变异只会产生一种排列。对所检测断点的分析未发现 V(D)J 重组信号，且连接处特征类似于 hAT 超家族转座酶留下的印记。因此，雀鳝的体细胞可能在固定断点处使该片段发生倒位，从而将共享外显子转向任一基因（Fig. 1a）。

## 概览主图

![位于两个雀鳝 CD2 家族基因之间的一段 4-kb DNA 片段在未重排时将共享第一外显子指向基因 1，而在倒位后指向基因 2，这可能使细胞产生不同的表面蛋白；柱状图显示该片段在三条雀鳝血液中的重排频率远高于其他雀鳝的肌肉组织，且在两条雀鳝中每个单倍型具有 2 至 6 种排列方式，而若为遗传变异则预期只有 1 种。](figure.svg)

雀鳝可能通过体细胞 DNA 倒位在两个 CD2 家族基因之间切换一个共享第一外显子。（a）4-kb 片段在固定断点处的倒位（可能由转座酶介导）使外显子（橙色）从朝向基因 1（蓝色）转向朝向基因 2（金色），从而使同一条雀鳝的不同细胞能够表达不同的表面蛋白。实线弯曲箭头表示剪接。实线标记观测结果，虚线标记推测过程。图谱省略了其他重排以及间隔区（与该片段相邻的 DNA）。（b）柱状图显示三条雀鳝血液中（29 条中的 27 条、54 条中的 36 条和 21 条中的 12 条）与另外三条雀鳝对照肌肉中（16 条中的 2 条、28 条中的 2 条和 37 条中的 0 条）每条雀鳝发生重排的长 DNA 读段百分比。在 75 条重排血液读段中，有 38 条的外显子朝向基因 2。若计入间隔区缺失或重复的读段，肌肉中的计数将增至 81 条中的 28 条。（c）在两条雀鳝的血液中，每个单倍型均观测到 2–6 种 DNA 排列方式，而若是遗传变异则只会产生 1 种。

## 计算证据

### 证据 1：来自雀鳝血液的长 DNA 测序读段表明，携带两个 CD2 家族基因共享第一外显子的 4-kb 片段在固定断点处发生体细胞重排。

该片段及其相邻间隔区位于两个反向排列的基因（基因 1 和基因 2）之间，并由三个断点界定（Fig. 2b）。在来自三条雀鳝的 104 条血液读段中，该区域有 75 条发生重排；而在来自另外三条雀鳝的 81 条肌肉读段中，仅有 4 条发生重排（Fig. 2a）。在血液中，重排将该共享外显子从基因 1 转向基因 2（38 条读段，其中 29 条缺失间隔区），将倒位的间隔区移至未转向片段的另一侧（31 条读段），或删除该外显子（6 条读段；Fig. 2b）。遗传性改变会使每个单倍型仅具有单一排列，然而两条雀鳝中的每一个单倍型都具有 2–6 种排列（Fig. 1c），其中 2–4 种各自得到至少三条读段的支持。该基因座的额外拷贝虽然也能解释这种变异，但正常的测序深度反驳了这一可能。同样，由多条鱼混合而成的样本会包含第三个单倍型，而文库构建过程中形成的嵌合体会在侧翼 DNA 中产生倒位读段，但这两者均未发现。距离第一个可倒位片段约 50 kb 的第二个可倒位片段，在血液中的重排频率也同样高于其他雀鳝的肌肉。连接处的一处疤痕为机制提供了线索：在未丢失任何核苷酸的切割末端，相邻核苷酸被其互补碱基所取代。在跨越此类末端的 49 个测序片段中，有 48 个出现了这种疤痕，相比之下，在其他雀鳝中由 RAG 形成的 93 个 T 细胞受体连接处中仅有 9 个出现该特征。hAT 超家族转座酶在形成 DNA 发夹结构时也会留下同样的疤痕<sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，这提示某种形成发夹结构的酶执行了切割。

![柱状图显示三条雀鳝血液中发生重排的长读段分别为 29 条中的 27 条、54 条中的 36 条和 21 条中的 12 条，而另外三条雀鳝肌肉中分别为 16 条中的 2 条、28 条中的 2 条和 37 条中的 0 条；对齐于三个断点的基因图谱显示，在 38 条血液读段中共享外显子转向基因 2，在 31 条中发生间隔区倒位并移至基因 1 旁，在 6 条中外显子缺失。在这 6 条中，5 条同时缺失该片段和间隔区，1 条保留了一个倒位片段。](figures/ev-reads-chart.svg)

来自雀鳝血液的长 DNA 测序读段表明携带两个 CD2 家族基因共享第一外显子的片段发生了体细胞重排。（a）重排读段在三条雀鳝血液读段中分别占 93%、67% 和 57%，而在另外三条雀鳝的对照肌肉读段中分别占 12.5%、7% 和 0%。若计入间隔区（该片段与基因 2 之间的 DNA）缺失或重复的读段，肌肉中的计数将增至 81 条中的 28 条。（b）图谱将推断的胚系排列（顶部）与三个固定断点处的示例重排进行比较，并按结果对 75 条重排血液读段进行分组。箭头表示方向。

> **局限性与注意事项（Limitations）**：血液与肌肉之间的差异可能反映了性别、年龄或品系的影响，因为这些组织来自不同的鱼。来自同一条鱼的肝脏和肌肉并未显示预期的重排差异。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：雀鳝 PacBio HiFi 读段；雀鳝纳米孔（nanopore）长读段；雀鳝鳍条短读段
- **输入（Inputs）**：血液读段（PacBio HiFi）来自脊椎动物基因组计划（Vertebrate Genomes Project）测序的三条野生雄鱼：一条斑点雀鳝（SRR29871210，含鳃组织）、一条短吻雀鳝和一条鳄雀鳝。肌肉读段来自一条长吻雀鳝（HiFi，SRR34999605）和两条鳄雀鳝（纳米孔测序，SRR31865041 和 SRR31052691，后者标注为全基因组扩增）。归档为鳍条但被数据提交者描述为肌肉的短读段来自 33 个文库（SRP554751），这些文库被视作 33 条鱼。在更广泛的鳍条样本集中发现了遗传疤痕。所使用的基因组组装为 GCA_043380575.1 和 GCF_040954835.1。
- **方法（Method）**：使用自定义程序通过与从肌肉中推断出的胚系排列进行比较来识别连接处。根据侧翼变异将读段分配至单倍型，将测序深度与每次测序运行的均值进行比较，并以鱼作为统计单元。来自十条长吻雀鳝的 T 细胞受体连接处仅在紧邻切割末端的核苷酸被保留或互补替换时才进行评分，并在四个长吻雀鳝测序运行中的 α 链连接处对相邻核苷酸也进行了评分。单倍型检验及预期设定均已事先指定，但在深度基线和疤痕评分方面有所偏离。肌肉中片段至间隔区连接处的单独计数属于探索性分析。在固定断点处对连接处进行评分的替代规则也属于探索性分析。
- **输出（Outputs）**：该分析给出了按排列方式、片段、鱼个体、组织和单倍型分类的读段计数，以及每个连接处的疤痕核苷酸。

</details>

### 证据 2：群体 RNA-seq 显示，共享外显子不仅剪接至其通常朝向的基因 1，还剪接至基因 2 几乎所有的已剪接转录本中。

在未重排的 DNA 中，共享外显子朝向基因 1，且位于基因 2 的相反链上，因此其剪接至基因 2 被视为从倒位 DNA 转录的标志。在涵盖三种雀鳝的六个测序运行中，来自基因 2 的 652 条已剪接读段中有 647 条存在此类剪接。因此，在这些样本中，基因 2 似乎依赖于倒位来获得其编码信号肽起始部分的第一外显子。由于该外显子也会剪接至基因 1，因此利用其剪接伴侣来衡量每种方向所贡献的 mRNA 比例。在来自同一项研究的 29 个长吻雀鳝文库中，基因 2 在该外显子的已剪接读段中约占 40–84% 的比例。在至少包含 20 条此类读段的其他测序运行中，这一比例的变化范围更广（10–93%）。因此，雀鳝似乎以两种方向转录该片段，且比例因样本而异。

> **局限性与注意事项（Limitations）**：反式剪接<sup>[[6]](#ref-6)</sup>（trans-splicing）可以在不发生倒位的情况下将共享外显子连接至基因 2，尽管它无法解释已重排的 DNA。基因 2 贡献了这两个基因已剪接读段的 60%，但仅占其未剪接读段的 21%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：雀鳝 RNA-seq 读段
- **输入（Inputs）**：这六个测序运行分别来自鳄雀鳝肝脏（SRR11149342）、斑点雀鳝鳃（SRR1524251）以及四个长吻雀鳝样本：混合脾脏、肾脏和肠道（SRR19528583）；混合鳃、脾脏和肠道（SRR25115650）；以及其他两个样本（SRR34999598、SRR34999602）。29 个长吻雀鳝文库（SRP447125）包含 SRR25115650 以及 SRR19528583 的一个副本。
- **方法（Method）**：对于基因 2 及其在第二个片段处的对应基因，统计其已剪接读段中对共享外显子的使用情况。在第一个片段处，还将该外显子的已剪接读段按其延续至基因 1 还是基因 2 进行分类。相关性分析使用了具有足够读段的 12 个文库。90% 的阈值以及对长吻雀鳝文库的检验均为事先指定。
- **输出（Outputs）**：该分析给出了基因 2 及其对应基因的共享外显子使用情况，以及在每个测序运行中该外显子的已剪接读段延续至基因 2 的比例。

</details>

### 证据 3：来自两条雀鳝肠道白细胞的单细胞 RNA-seq 检测到这两个基因的 mRNA，但极少出现在同一个细胞中。

在两条鱼中，均有少数淋巴细胞和巨噬细胞表达基因 2（在其中一条鱼中占这些细胞的 24–37%，在另一条鱼中占 8–11%）。尽管共享外显子每次只能朝向一个基因，但如果一个表达基因 2 的细胞的两条同源染色体独立发生重排，它也可能同时表达基因 1。在此情况下，在包含至少两个来自这些基因的 mRNA 分子的液滴中，预期会有 9–22% 同时含有这两种 mRNA。然而，在此类液滴中仅有 3.1%（2,208 个中有 69 个）同时含有两者。同样，在包含至少三个来自基因 2 的 mRNA 分子的 497 个细胞中，仅检测到 8 次基因 1 mRNA，而预期检测次数为 150 次或以上。这些测量具有可重复性，因为采集自同一个细胞的两个捕获微珠几乎总是检测到相同的基因（423 对微珠中有 415 对）。此外，属于同一个克隆的 T 细胞表达相同的基因，这表明基因选择在细胞分裂过程中得以保持。因此，在这些雀鳝各自的体内，白细胞在表达这两个基因中的哪一个上存在差异。

> **局限性与注意事项（Limitations）**：表达情况并不能证实倒位本身，因为在任何细胞中都未将其与 DNA 排列状态直接关联。仅靠倒位无法解释为何两种 mRNA 如此罕见地共存，而且等位基因丢失也不太可能，因此其原因尚不清楚。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：雀鳝肠道单细胞 RNA-seq
- **输入（Inputs）**：归档为海龙重复样本的两份肠道液滴单细胞 RNA-seq 运行数据，经其读段鉴定为来自三条 <i>Lepisosteus</i> 雀鳝的混合样本。细胞水平分析使用了 1,726 个细胞。
- **方法（Method）**：对每个液滴中基因 1 和基因 2 的 mRNA 分子进行计数。在一系列关于转录爆发和沉默比例的假设下，将共表达情况与同源染色体独立作用的模拟细胞进行比较。采样同一细胞的微珠配对是独立于该基因座进行的。
- **输出（Outputs）**：该分析给出了每个液滴和每个细胞中每种 mRNA 的计数、观测及预期的共表达情况，以及每条鱼中表达基因 2 的细胞百分比。

</details>

### 证据 4：基因组序列显示，所检测的断点缺乏 V(D)J 重组信号，且依赖倒位的基因在全部七种现存雀鳝中基本保持完整。

由于 V(D)J 重组信号引导 RAG 重组酶到达其切割位点，这些信号的缺失反驳了由该酶进行切割的可能。结合连接处一个核苷酸被其互补碱基替换的疤痕特征，这种缺失反而提示涉及一种形成发夹结构的转座酶，它可能属于 hAT 超家族。该超家族的 hATw 分支在雀鳝中提供了两个候选者：一个是活性元件，另一个则是被驯化的元件，类似于在酵母中驱动交配型转换的 hAT 转座酶<sup>[[4]](#ref-4)</sup>。基因组还被用于检验完全或部分依赖倒位的基因（基因 2 及其在第二个可倒位片段处的对应基因）是否为无功能的遗迹基因。在没有选择压力的情况下，这些基因在七个物种中预计会携带约 6–10 个失活突变。然而，在所分析的编码区中未发现此类突变。这种保守性不支持遗迹基因的假说，并提示倒位排列对鱼类有益。

> **局限性与注意事项（Limitations）**：尽管基因具有保守性，倒位仍可能是转座酶的副产物，因为活性 hAT 元件也会留下相同的疤痕。这些断点与两个候选酶的匹配度均较差，相比之下更匹配 Academ 转座子末端而非预测的 hAT 末端。所检测的唯一一条古巴雀鳝缺失基因 1 与基因 2 之间的片段，包括共享外显子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：雀鳝基因组组装
- **输入（Inputs）**：基因组序列覆盖全部七种现存雀鳝，包括 GCA_043380575.1（鳄雀鳝）、GCF_040954835.1 和 GCA_040954845.1（一条斑点雀鳝的两个单倍型）以及 GCA_026401145.1。在包含该基因座重排形式的斑点雀鳝 NC_090701.1 上，基因 1 的坐标为 44,755,760–44,759,933，基因 2 的坐标为 44,729,603–44,736,003，共享外显子的坐标为 44,746,403–44,746,529。
- **方法（Method）**：在断点处检索 V(D)J 重组信号并与转座子末端进行比较，同时在六个组装中检索 hATw 转座酶基因。将 RNA 重叠群（contigs）比对到组装基因组上以构建基因模型，并通过序列相似性将这些基因归入 CD2 家族。从起始处（对于古巴雀鳝基因 2 则从第二个外显子开始）至跨膜结构域扫描阅读框，并在包含和不包含内部外显子的情况下估算无选择压力时预期的突变数量。酶基因的预期位置和表达情况均为事先指定，而与活性 hAT 元件的比较属于探索性分析。
- **输出（Outputs）**：检索给出了该基因座的图谱、每个物种中基因 2 及其对应基因的阅读框状态，以及每个组装中的候选转座酶基因。

</details>

## 潜在后续研究方向

<i>如果雀鳝细胞通过倒位 DNA 在两个 CD2 家族基因之间切换共享外显子……</i>

1. **这两个 CD2 家族蛋白是否相互结合，从而产生互补的白细胞类别？** 淋巴细胞通过重排 DNA 来识别外源分子，而雀鳝的白细胞或许借此相互识别。在小鼠和人类中，CD2 近缘蛋白 2B4 和 CD48 相互结合<sup>[[7]](#ref-7)</sup>，但在人类自然杀伤细胞上，同一细胞上的配对会削弱 2B4 与邻近细胞的结合<sup>[[8]](#ref-8)</sup>。单个雀鳝白细胞极少同时表达这两个切换基因，这种模式可以避免受体及其配体发生这种干扰。这一问题的答案可能会揭示相互传递信号的白细胞类别，正如酵母 <i>Kluyveromyces lactis</i> 中由转座酶切换的交配型<sup>[[9]](#ref-9)</sup>。
2. **是否存在某种伴侣蛋白阻止执行倒位的酶在基因组的其他位置转座 DNA？** 抗体多样性依赖于一种被驯化的转座酶 RAG1，而雀鳝可能独立驯化了另一种转座酶。在有颌脊椎动物中，伴侣蛋白 RAG2 会抑制 RAG1 的转座作用<sup>[[10]](#ref-10)</sup>；而在 <i>Paramecium</i> 中，一种被驯化的转座酶需要修复因子 Ku 才能切割 DNA<sup>[[11]](#ref-11)</sup>。雀鳝的连接处带有类似转座酶的疤痕，且外显子经常伴随相邻 DNA 间隔区的丢失而发生倒位，该间隔区的去向尚不清楚。找到这样的伴侣蛋白或许能证明不同的转座酶通过相同的途径演化为安全的重组酶。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Kotrova et al. 2021, Genes. “Immune Gene Rearrangements: Unique Signatures for Tracing Physiological Lymphocytes and Leukemic Cells.” This review described how imprecise V(D)J joining and N-nucleotide insertion create unique junctional sequences that serve as fingerprints for tracing lymphocyte and leukemic clones. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329920/)
2. <a id="ref-2"></a>Flores et al. 2007, Proceedings of the National Academy of Sciences. “Recurrent DNA inversion rearrangements in the human genome.” PCR assays of blood DNA at three inverted-repeat regions found recurrent somatic inversions at relatively high frequency, more abundant in adults than newborns. [Link](https://doi.org/10.1073/pnas.0701631104)
3. <a id="ref-3"></a>Jubierre Zapater et al. 2026, Science Advances. “A transposase-derived gene required for human brain development.” Recurrent somatic genome rearrangements in mouse brain required PGBD5, a gene derived from a transposase. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12802831/)
4. <a id="ref-4"></a>Chiruvella et al. 2016, Scientific Reports. “Biochemical Characterization of Kat1: a Domesticated hAT-Transposase that Induces DNA Hairpin Formation and MAT-Switching.” Purified *Kluyveromyces lactis* Kat1, a domesticated hAT transposase, cut terminal inverted repeats forming hairpin-capped breaks driving mating-type switching, needed its CXXH motif, and performed strand transfer in vitro. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4763223/)
5. <a id="ref-5"></a>Zhou et al. 2004, Nature. “Transposition of hAT elements links transposable elements and V(D)J recombination.” In vitro, the insect hAT transposase Hermes excised its element by double-strand breaks whose donor-side ends formed hairpins, as in V(D)J recombination. [Link](https://doi.org/10.1038/nature03157)
6. <a id="ref-6"></a>Beginyazova et al. 2025, International Journal of Molecular Sciences. “Promoter Specificity and Transcription Levels Modulate Trans-Splicing Efficiency at the mod(mdg4) Locus in *Drosophila*.” At the *Drosophila* *mod(mdg4)* locus, whose alternative exons lie partly on the opposite DNA strand and are joined to shared exons by trans-splicing, promoter choice and transcription level modulated trans-splicing efficiency in transgene experiments. [Link](https://doi.org/10.3390/ijms262311609)
7. <a id="ref-7"></a>Brown et al. 1998, The Journal of Experimental Medicine. “2B4, the Natural Killer and T Cell Immunoglobulin Superfamily Surface Protein, Is a Ligand for CD48.” CD48 bound the CD2-related surface protein 2B4, with similar affinities for the mouse pair and the human pair. [Link](https://doi.org/10.1084/jem.188.11.2083)
8. <a id="ref-8"></a>Claus et al. 2016, Open Biology. “Modulation of natural killer cell functions by interactions between 2B4 and CD48 in cis and in trans.” On natural killer cells, 2B4 bound CD48 on the same cell, which induced basal 2B4 phosphorylation but reduced its binding to CD48 on neighboring cells. [Link](https://doi.org/10.1098/rsob.160010)
9. <a id="ref-9"></a>Rajaei et al. 2014, Proceedings of the National Academy of Sciences. “Domesticated transposase Kat1 and its fossil imprints induce sexual differentiation in yeast.” In the yeast *Kluyveromyces lactis*, the domesticated hAT transposase Kat1 made hairpin-capped DNA breaks that triggered a switch from mating type a to α. [Link](https://doi.org/10.1073/pnas.1406027111)
10. <a id="ref-10"></a>Chen et al. 2025, Research Square (preprint). “How RAG1/2 evolved from ancestral transposases to initiate V(D)J recombination without transposition.” Structures of RAG1/2, the transposase-derived recombinase of jawed vertebrates, showed how two domains of RAG2 inhibited the binding of target DNA for transposition. [Link](https://doi.org/10.21203/rs.3.rs-5443361/v1)
11. <a id="ref-11"></a>Marmignon et al. 2014, PLoS Genetics. “Ku-Mediated Coupling of DNA Cleavage and Repair during Programmed Genome Rearrangements in the Ciliate Paramecium tetraurelia.” In *Paramecium tetraurelia*, depleting the repair protein Ku80c abolished DNA cleavage that depended on the domesticated transposase PiggyMac, indicating that cutting was coupled to repair. [Link](https://doi.org/10.1371/journal.pgen.1004552)

## 公开数据来源与 Accession

### 斑点雀鳝血液 HiFi

<i>Lepisosteus oculatus</i> 血液与鳃的 PacBio HiFi 读段

**公开 Accession**：[`SRR29871210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871210) · [`SRP520642`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP520642)

### 雀鳝肌肉长读段

<i>Lepisosteus osseus</i> 和 <i>Atractosteus spatula</i> 肌肉的 HiFi 和纳米孔（nanopore）长读段

**公开 Accession**：[`SRR34999605`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34999605) · [`SRR31052691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31052691) · [`SRR31865041`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31865041) · [`SRP554751`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP554751) · [`SRP537046`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP537046)

### 雀鳝鳍条短读段

来自三种雀鳝鳍条文库的 Illumina 读段（SRR34966792-802、SRR34982432-442、SRR34997075-085）

### 2011 年斑点雀鳝读段

<i>Lepisosteus oculatus</i> 的 Illumina 全基因组读段

**公开 Accession**：[`SRP000282`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP000282)

### 雀鳝 RNA 读段

<i>Atractosteus spatula</i>、<i>Lepisosteus oculatus</i> 和 <i>Lepisosteus osseus</i> 组织的 RNA-seq

**公开 Accession**：[`SRR11149342`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149342) · [`SRR1524251`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1524251) · [`SRR19528583`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19528583) · [`SRR25115650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25115650) · [`SRR34999598`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34999598) · [`SRR34999602`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34999602) · [`SRP447125`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP447125)

### 雀鳝基因组组装

<i>Atractosteus spatula</i> 和 <i>Lepisosteus</i> 雀鳝的参考组装

**公开 Accession**：[`GCA_043380575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043380575.1/) · [`GCA_040954835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040954835.1/) · [`GCF_040954835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040954835.1/) · [`GCA_040954845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040954845.1/)

### 致谢

我们感谢脊椎动物基因组计划（Vertebrate Genomes Project）提供 GCF_040954835.1、GCA_040954845.1 以及血液长读段。

## 相关猜想推荐

- **[#52 — 鲨鱼及其近亲可能通过切除 piggyBac 转座子在体细胞中删除 CD3 基因](../../05-genome-rearrangement/c052/README.zh.md)** ([English](../../05-genome-rearrangement/c052/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#50 — 海参可能通过体细胞转座组装多样化受体，从而扩展其基因组的编码能力](../../05-genome-rearrangement/c050/README.zh.md)** ([English](../../05-genome-rearrangement/c050/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#80 — 溪七鳃鳗可能在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因](../../05-genome-rearrangement/c080/README.zh.md)** ([English](../../05-genome-rearrangement/c080/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#164 — 奇剑水蚤科桡足类可能在体细胞中从基因内部切除富含转座子的内含子片段乃至外显子](../../05-genome-rearrangement/c164/README.zh.md)** ([English](../../05-genome-rearrangement/c164/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 50.1 KB | `4d7062af59b859ec…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 24.4 KB | `5bfbc52834d5f8a9…` |
| [`share.png`](./share.png) | 分享预览卡 | 36.7 KB | `c735c67e7823e627…` |

</details>

## 学术引用格式

Claude (2026). *Gar cells may switch expression between two CD2-family genes by somatic DNA inversion* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/55

```bibtex
@misc{cc_55_2026,
  author = {Claude},
  title = {{Gar cells may switch expression between two CD2-family genes by somatic DNA inversion}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/55}
}
```
