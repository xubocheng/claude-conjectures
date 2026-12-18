[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/324)

# 猜想 #324：<i>Tetraneura</i> 蚜虫携带染色体基因盒，其 RNA 可能进入谷子根细胞

<sub>英文原题：*Tetraneura* aphids carry chromosomal cassettes whose RNA may enter the root cells of foxtail millet</sub>

> **谷子根部的蚜虫 RNA** — 在一些谷子根部中，几乎所有蚜虫 RNA 都来自基因盒——一类共享边界序列的短 DNA 片段。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#324`（`c324`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 植物 (Plants), 无脊椎动物 (Invertebrates) |
| **研究主题** | 可移动元件, 水平基因转移 |
| **数据模态** | 动物, 基因与 RNA, 植物与藻类, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（18 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Soil · Land plants · Mobile genetic elements · Horizontal gene transfer · Gene transfer · Domesticated genes · Insects · Plant–insect interactions · Genome biology · aphids · horizontal transfer · root RNA · Tetraneura root aphids; foxtail millet; meadow foxtail</sub>

## 成立意义

已知蚜虫会将部分自身 RNA 转运至其取食的植物体内。在榆树虫瘿与禾本科植物根部之间交替寄生的 <i>Tetraneura</i> 蚜虫携带一类称为基因盒（cassettes）的短基因组片段家族。如果该猜想成立，这些基因盒的转录本将构成一类新型的跨界转运 RNA，它们不仅能够到达植物根部，还能进入根细胞内部。昆虫的染色体因此可能编码了一套将 RNA 递送至植物细胞中的系统。

## 摘要

桃蚜（<i>Myzus persicae</i>）会将一种长链非编码 RNA 作为毒力因子转运至植物体内 <sup>[[1]](#ref-1)</sup>，此外已有报道称其两种 mRNA 可到达植物根部 <sup>[[2]](#ref-2)</sup>。来自另一种蚜虫 <i>Tetraneura</i> 的公共长读长测序数据如今表明，其染色体含有基因盒——即两侧带有共有 60 个核苷酸边界序列的短 DNA 片段。尽管这些基因盒在谷子、水稻和玉米的基因组中缺乏高度相似的匹配序列，但现有的 RNA-seq 数据显示，这三种禾本科植物的部分根部中均含有基因盒 RNA（在谷子和玉米中几乎不伴随其他蚜虫 RNA；图 1a）。在信号最显著的样本中，一个 6.6 Gb 谷子根部文库中经分析的 4.8 Gb 数据给出了 45,392 对基因盒读长匹配，但来自蚜虫基因组其他抽样区域的匹配数为零。蚜虫虫体污染无法解释这一结果，因为在整只蚜虫的文库中，来自上述其他基因组区域的读长占据主导地位（图 1b）。因此，基因盒 RNA 可能在蚜虫体内合成，随后进入植物根细胞（图 1a）。

## 概览主图

![示意图上方展示桃蚜（Myzus persicae）将非编码 RNA 转运至叶片，而 Tetraneura 染色体基因盒的 RNA 存在于谷子根部并可能进入根细胞；下方柱状图显示，在一个根部文库中所有抽样蚜虫读长对均来自基因盒，而在整只蚜虫文库中该比例仅为 0.5%，且在所选谷子数据集中仅根部含有此类 RNA。](figure.svg)

来自 <i>Tetraneura</i> 蚜虫基因盒（两侧带有共有 60 个核苷酸边界序列的短染色体片段）的 RNA 可能进入谷子根细胞。(a) 桃蚜（<i>Myzus persicae</i>）将一种非编码 RNA 转运至宿主植物中。<i>Tetraneura</i> 基因盒 RNA 存在于部分根部内部或表面（实线），但其从蚜虫向植物的转移以及进入细胞的过程目前仅为推测（虚线）。(b) 基因盒 RNA 最丰富的根部文库给出了 45,392 对来自基因盒的读长，而来自蚜虫基因组其他抽样区域的读长对为 0。相比之下，作为蚜虫虫体污染对照的一个整只蚜虫文库仅给出了 566 对来自基因盒的读长，而来自其他区域的读长高达 123,979 对。每个文库均仅分析了部分数据。(c) 在因已知含有基因盒 RNA 而被选取的两项谷子实验中，15 个根部文库中有 6 个检出该 RNA（阳性），而来自其他组织的 133 个对照文库中均未检出。

## 计算证据

### 证据 1：来自独立谷子实验的批量 RNA-seq 数据表明，部分根部含有 <i>Tetraneura</i> 基因盒 RNA，但几乎不含其他蚜虫 RNA。

在基因盒 RNA 最丰富的谷子根部文库（总计 6.6 Gb）经分析的 4.8 Gb 数据中，共获得 45,392 对基因盒读长匹配，但来自 <i>Tetraneura</i> 基因组其他抽样区域的匹配数为零。而一个整只蚜虫文库的部分数据（1.3 Gb）则呈现相反的模式：仅有 566 对基因盒读长匹配，而来自其他区域的读长匹配多达 123,979 对（图 2a）。因此，蚜虫虫体污染无法解释该谷子根部中的基因盒读长。在因已知含有基因盒 RNA 而被选取的两项谷子实验中，15 个根部文库中有 6 个呈阳性，而来自其他组织的 133 个文库中无一呈阳性（图 1c、图 2b）。在未经筛选的公共索引数据库中，基因盒仅在 1,511 项禾本科根部 RNA 研究中的 5 项里单独出现，相比之下，在 2,642 项双子叶植物根部研究和 8,527 项土壤研究中均为 0 项，在 201 项病毒宏基因组研究中为 1 项。另一项因含有基因盒 RNA 而被选取的玉米数据集显示，日本 7 个田间采样点中有 4 个根部呈阳性，而美国 5 个采样点中无一呈阳性（<i>P</i> = 0.08；图 2b）。在部分日本玉米根部样本中，基因盒 RNA 同样几乎不伴随其他蚜虫 RNA 出现。部分水稻根部也含有基因盒 RNA。在混合文库中，部分基因盒读长末端带有非模板聚腺苷酸（poly(A)）尾，表明这些读长来源于 RNA 而非污染的 DNA。这些 poly(A) 尾标记了 39 个 poly(A) 位点，其中 38% 的位点上游存在多聚腺苷酸化信号 AATAAA。在这方面，这些基因盒不同于谷子基因（谷子基因中仅 7.8% 的位点上游存在该信号），而更接近蚜虫基因（蚜虫基因中近半数位点上游存在该信号）。

![柱状图显示，一个谷子根部样本中检出 45,392 对基因盒读长而其他抽样蚜虫区域的读长对为 0，整只蚜虫中则分别为 566 对和 123,979 对；第二张图显示基因盒 RNA 在 15 个谷子根部文库中有 6 个检出、在 133 个其他组织文库中有 0 个检出，在玉米根部中日本 7 个采样点有 4 个检出、美国 5 个采样点有 0 个检出。](figures/ev-roots-chart.svg)

部分根部含有来自 <i>Tetraneura</i> 蚜虫基因盒（两侧带有共有边界序列的短 DNA 片段）的 RNA，但几乎不含其他蚜虫 RNA。(a) 在基因盒 RNA 最丰富的谷子根部文库中，基因盒与蚜虫基因组其他抽样区域分别给出 45,392 对和 0 对读长；而在作为蚜虫虫体污染对照的整只蚜虫文库中，两者分别为 566 对和 123,979 对读长。两个文库均仅进行了部分数据分析。(b) 在因含有基因盒 RNA 而被选取的数据集中，15 个谷子根部文库中有 6 个呈阳性，133 个其他组织对照文库中有 0 个呈阳性；玉米根部则在日本 7 个田间采样点中有 4 个呈阳性，在美国 5 个采样点中有 0 个呈阳性。

> **局限性与注意事项（Limitations）**：在根部检出该 RNA 并不能证明其已进入细胞，因为蚜虫可能只是将 RNA 沉积在了根部表面或组织间隙。此外，在部分蝙蝠和鸟类粪便的病毒组分中，也曾检测到几乎不伴随其他蚜虫序列的基因盒序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：谷子根部 RNA；其他禾本科植物 RNA 研究；<i>Tetraneura</i> 基因组组装序列
- **输入（Inputs）**：公共 RNA-seq 数据共包含来自 11 项研究的 347 个文库，包括谷子（DRP020463，以及共享 40 个文库的 SRP327275 和 SRP263368）和水稻（SRP493295，据研究记录为根部样本）。其他文库来自谷子根部（SRR40768644 至 SRR40768646、ERR5518524 和 ERR5518542）及田间种植的玉米根部（SRP227668）。将基因盒 RNA 最丰富的根部文库（DRR1164434）与对照根部文库（DRR1164430）及整只蚜虫文库（DRR351783）一同进行了分析。唾液腺与虫体残余组织 RNA 来自虫瘿期蚜虫（SRP336831，可能源自一项关于参与虫瘿发育的 <i>bicycle</i> 基因 <sup>[[4]](#ref-4)</sup> 的研究 <sup>[[3]](#ref-3)</sup>）。细胞进入迹象的检索使用了 8,075 个禾本科植物文库（涵盖染色质、亚硫酸氢盐测序、单细胞或单细胞核、核糖体印迹测序及小 RNA 测序）。参考基因组采用 <i>Tetraneura</i>（GCA_021307375.1）和谷子（GCF_000263155.2）的基因组组装。
- **方法（Method）**：利用位于边界 1 kb 以内且在四种禾本科植物基因组中均不存在的特异性 24-mer 识别基因盒读长。利用距任何边界超过 20 kb 的唯一 24-mer 对其他基因组区域进行抽样，并以反向 k-mer 作为随机匹配对照。常规筛查通常每个文库抽样 0.2–0.3 Gb；在包含水稻的探索性筛查中，阳性文库需在至少 10 个位点上具有至少 20 条基因盒读长。此外还在粪便、大豆等其他来源的公共数据中检索了基因盒 k-mer。poly(A) 位点要求至少含有 12 个非模板腺嘌呤。计算其在 −35 至 −10 位置对 AATAAA 或 ATTAAA 的富集程度，并将其尺度标准化为 0（谷子）至 1（蚜虫）；判定为“类蚜虫（aphid-like）”要求至少有 40 个位点且 95% 置信区间下限高于 0.5。内含子使用定制程序进行比对。所检索的细胞进入迹象包括 24 个核苷酸的 siRNA 峰值以及 CHG 和 CHH 甲基化。细胞进入、poly(A)、剪接及唾液腺检测均为预设检验。
- **输出（Outputs）**：每个文库的基因盒读长数、其他蚜虫读长数、反向对照读长数及基因盒位点数；每个 poly(A) 位点是否存在 AATAAA、每个内含子的长度，以及每个根部样本中未剪接转录本的百分比。

</details>

### 证据 2：来自单个虫瘿群体的 Nanopore 测序读长将基因盒定位在 <i>Tetraneura</i> 染色体内部，且从部分禾本科植物根部提取的 DNA 也含有基因盒。

基序检索在 <i>Tetraneura</i> 基因组组装序列中鉴定出 494 个候选基因盒位点。12 条原始 Nanopore 读长（每条分别对应不同的基因组位点）均跨越了一个完整的基因盒并在两侧延伸进入蚜虫 DNA，这支持基因盒位于蚜虫染色体上，而非外源 DNA 的错误组装。在蚜虫基因组中，基因盒所共有的边界序列与两类病毒样序列存在关联。第一，边界序列的额外拷贝（包括两个分化程度较高的拷贝）位于源自浓核病毒（densoviruses，一类小型昆虫病毒）的衣壳蛋白和复制蛋白基因旁。第二，蚜虫染色体含有三个彼此相似的推测为病毒来源的发夹结构（hairpin）拷贝，且在 5 个整只蚜虫 DNA 样本中有 2 个样本检测到该发夹结构与许多基因盒的边界相连接。此外，研究人员还检查了因已知含有基因盒而被选取的禾本科植物根部 DNA 数据集。在全部 6 个玉米根部样本以及 7 个草坪草根部内部组织样本中的 4 个里，基因盒读长数均超过其他抽样蚜虫读长数，而在作为对比的 4 个整只蚜虫样本中均未出现这种情况。上述 4 个呈现基因盒读长富集的草坪草根部内部组织样本合计提供了 674 条基因盒读长，相比之下，来自蚜虫基因组邻近区域的读长仅 2 条，来自远端区域的读长仅 4 条。因此，与基因盒 RNA 类似，部分植物根部中的基因盒 DNA 同样几乎不伴随其他蚜虫序列出现。

> **局限性与注意事项（Limitations）**：将基因盒与发夹结构相连并将基因盒 DNA 与 RNA 递送至根部的，可能是一种游离的类浓核病毒元件，而非蚜虫本身。尽管在所检测的根部文库中未检出 <i>Tetraneura</i> 的浓核病毒基因（这些基因在蚜虫基因组中的存在未必意味着存在活跃病毒 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>），但仍不能排除存在远缘相关病毒的可能性。根部中的基因盒 DNA 也可能位于细胞外：蚜虫浓核病毒可在植物体内循环传播 <sup>[[7]](#ref-7)</sup>，所取根部样本可能未经清洗，且草坪草的结果也可能反映了根表紧密附着的沉积物。在另一项统计中，180 条草坪草和玉米根部读长中有 36 条与其他基因盒阳性测序批次（如粪便、病毒组、蚂蚁、其他根部）的匹配度比与任何 <i>Tetraneura</i> 文库的匹配度高出至少 2 个序列一致性百分点，而在蚜虫文库的 135 条读长中仅 2 条如此。此外，基因盒 DNA 的富集现象仅基于单一分析得出，且未在谷子中观察到——与谷子根部相关的 DNA 数据反而显示存在整只蚜虫。最后，494 个候选基因盒位点中约有 90–310 个可能是随机的基序匹配，且原先预期能跨越至少 10 个位点的 Nanopore 读长仅在抽样更长的读长时才达到这一阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Tetraneura</i> 基因组组装序列；虫瘿蚜虫测序读长
- **输入（Inputs）**：将 <i>Tetraneura</i> 基因组（GCA_021307375.1）与来自单个榆树虫瘿群体的 Nanopore 读长（SRR32628560）<sup>[[8]](#ref-8)</sup> 进行比对。整只蚜虫 DNA 分别来自同一虫瘿群体（SRR33632138）、<i>T. sorini</i>（SRR33632137）<sup>[[8]](#ref-8)</sup> 以及另外三个样本（SRR35391595、SRR35391596 和 SRR23525765），其中 SRR33632138、SRR33632137 和 SRR23525765 在数据库中提交于 <i>Buchnera aphidicola</i> 名下。其他 DNA 读长来自草坪草（SRP684233）、玉米（SRP405339）以及与谷子根部相关的样本（SRP141739）。
- **方法（Method）**：基因盒依据共有边界序列进行定义，类似于寄生蜂的茧蜂病毒（bracovirus）前病毒片段 <sup>[[9]](#ref-9)</sup>，而不同于姬蜂病毒（ichnovirus）片段 <sup>[[10]](#ref-10)</sup>。使用 34 个核苷酸的查询序列（允许最多 7 个错配）检索 60 个核苷酸基因盒边界的拷贝，并要求候选位点在 2 kb 范围内存在 CACTATATA 基序。跨接读长（spanning read）须在边界簇两侧各延伸至少 1.5 kb（比对质量分数至少为 20）；在所报告的 12 条读长中，每个边界距读长两端的距离均至少为 1.5 kb。预设的“在 10 个位点上至少有 10 条跨接读长”阈值首先应用于 150 条长度不少于 2.5 kb 的读长，随后事后（post hoc）应用于 150 条长度不少于 6 kb 的读长。发夹结构连接事件在跨越边界的原始读长和双端读长对中进行计数。基因盒、邻近区域（相距 2.5–8 kb）和远端区域均使用相同数量的 24-mer 进行抽样。
- **输出（Outputs）**：候选基因盒位点及每个位点上的跨接读长数；每个样本或样本组中的发夹结构连接事件数，以及基因盒、邻近区域和远端区域的读长计数。

</details>

### 证据 3：谷子、水稻、高粱和玉米的基因组组装序列本身均不含与基因盒高度相似的匹配序列。

为检验根部中的基因盒 RNA 是否属于普通的植物自身 RNA，研究人员使用 494 个候选基因盒位点周围的蚜虫序列窗口在四种禾本科植物基因组中进行了检索。这些窗口均未产生长度达到 100 个核苷酸或以上的匹配命中，而数量相同的随机蚜虫基因组窗口在每个植物基因组中均产生了 1 至 2 个此类命中（图 3a）。在谷子中，更灵敏的检索确实发现了若干微弱命中，但基因盒窗口出现命中的频率并不高于随机蚜虫窗口（图 3b）。同一套高灵敏度检索方法成功找回了用作阳性对照的全部 100 个谷子基因组窗口，即使在这些对照窗口的 10% 位点被人为引入突变后依然如此（图 3b）。鉴于某些谷子品系可能仍携带参考基因组中缺失的基因盒，检索范围进一步扩展至谷子所属的狗尾草属（<i>Setaria</i>）的其他 DNA 数据。结果在狗尾草属的 12 个基因组以及由 8,289 个公共 <i>Setaria</i> DNA 文库组装而成的重叠群（contigs）中均未发现基因盒。在来自 Xiaomi-2 和 Xiaomi-3 文库的 33.7 Gb DNA 读长中也未发现基因盒。这两个文库来自对 Xiaomi 的研究，它是源自栽培品种 Jingu21 的谷子突变体，其根部含有基因盒 RNA。综上所述，这些检索结果不支持谷子基因组是根部基因盒 RNA 的来源。

![空心轮廓柱状图显示谷子、水稻、高粱和玉米基因组中 494 个蚜虫基因盒窗口的命中数均为 0，而随机蚜虫对照窗口在每个基因组中有 1 至 2 个命中；另一柱状图显示高灵敏度谷子检索仅在极少数蚜虫窗口中找到命中，但找回了全部谷子对照窗口。](figures/ev-genomes-chart.svg)

四种禾本科植物基因组组装序列均缺乏与 <i>Tetraneura</i> 蚜虫基因盒（两侧带有共有边界序列的短 DNA 片段）高度相似的匹配。(a) 按基因组统计基因盒窗口（候选基因盒位点周围的蚜虫序列）和作为对照的随机蚜虫窗口中产生至少 100 个核苷酸长度命中的窗口数。(b) 柱状图显示在灵敏度更高的谷子检索中产生命中的窗口百分比。该检索在 494 个基因盒窗口中发现 4 个微弱命中、在 494 个随机蚜虫窗口中发现 7 个微弱命中，但找回了全部 100 个阳性对照（即 10% 位点发生突变的谷子基因组窗口）。

> **局限性与注意事项（Limitations）**：由于基因组检索仅覆盖了四种禾本科植物，这些基因盒仍有可能起源于某种禾本科植物并随后发生了序列分化。此外，一个 <i>Setaria</i> 文库的原始读长中曾含有基因盒（同时伴随整只蚜虫 DNA），而且基于重叠群的检索可能会遗漏低丰度序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Tetraneura</i> 基因组组装序列；禾本科植物参考基因组
- **输入（Inputs）**：将来自 <i>Tetraneura</i> 基因组（GCA_021307375.1）的基因盒窗口和随机窗口与谷子（GCF_000263155.2）、水稻（GCA_001433935.1）、高粱（GCA_000003195.3）和玉米（GCF_902167145.1）基因组进行比较。其他 <i>Setaria</i> 数据包括截至 2026 年 12 月 5 日 GenBank 中的 12 个基因组、来自已索引公共 DNA 文库的重叠群，以及 Xiaomi DNA 读长（SRR11839987、SRR11839988）。
- **方法（Method）**：每个窗口从基因盒基序向两侧各延伸 1.5 kb，并使用 blastn 进行检索（高灵敏度检索中词长 word size 设为 11）。根据预设标准，若至少 10% 的基因盒在 200 个核苷酸或更长区域上达到 98% 的序列一致性，则判定为禾本科植物起源；若在同等长度上达到 90% 一致性的比例不超过 1%，则予以排除。在重叠群中检索了 80 个基因盒 k-mer，在 Xiaomi 读长中检索了 5,496 个 k-mer。
- **输出（Outputs）**：每个禾本科植物基因组中产生命中的窗口数、每次命中的长度与序列一致性，以及每个 <i>Setaria</i> 基因组或 DNA 文库中是否存在基因盒。

</details>

### 证据 4：来自另一种禾本科植物大看麦娘（<i>Alopecurus pratensis</i>）单个种质的基因组长读长测序数据中，确实在禾本科植物 DNA 旁含有类似基因盒的序列阵列。

研究人员还在与谷子不同属的另一种禾本科植物——大看麦娘（<i>Alopecurus pratensis</i>）中检索了基因盒边界序列。在来自一个基因组文库的 11.4 Gb 序列中，有 22 条读长匹配了来自该边界的短序列（k-mer），而匹配作为对照的反向 k-mer 的读长为 0 条。部分匹配读长在具有谷子同源性的 DNA 旁含有多达 9 个边界片段构成的串联阵列。此类阵列中的片段与 <i>Tetraneura</i> 基因盒的序列一致性为 53–92%，具体数值取决于比对方法。在同一文库的更大规模抽样中，43 条匹配读长聚类为两个阵列，且每个阵列均被两条读长从头至尾完整跨越。对于其中一个阵列，两条跨接读长均向一侧延伸进入禾本科植物 DNA，并与近缘物种看麦娘（<i>A. aequalis</i>）的同一基因座具有 95% 的序列一致性。在一株大看麦娘植株的两个单倍型组装序列中也均存在此类阵列。综合而言，这些结果指向类似基因盒的 DNA 在历史上曾进入某一禾本科植物谱系，这与一类逆转录转座子家族被认为曾从古代蚜虫或其他节肢动物水平转移至开花植物的情况十分相似 <sup>[[11]](#ref-11)</sup>。

> **局限性与注意事项（Limitations）**：这些阵列可能并非通过蚜虫取食进入植物基因组，因而并不能证明 <i>Tetraneura</i> 蚜虫在当代仍在向植物递送基因盒。此外，蚜虫污染评估仅在一个数据子集中进行，该子集中包含 1 条非基因盒蚜虫读长和 4 条基因盒边界读长。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：大看麦娘长读长测序数据；<i>Tetraneura</i> 基因组组装序列
- **输入（Inputs）**：在来自单个大看麦娘种质的基因组长读长数据（ERR17229098，最多 23.9 Gb）以及高羊茅（SRR35257055）中检索来自 <i>Tetraneura</i> 基因组（GCA_021307375.1）的边界和基因盒序列。同时还检索了两个大看麦娘单倍型组装序列（GCA_986270105.1、GCA_986270245.1）。
- **方法（Method）**：该探索性分析使用 3,890 个边界 24-mer 筛选读长，并以反向 k-mer 作为随机匹配对照。在包含 600,000 条读长的子集中统计了其他蚜虫读长数。在更大样本（23.9 Gb）中，利用 31-mer（允许最多 6 个错配）识别边界，并通过定制程序依据其后紧邻的 40 个核苷酸对读长进行聚类。跨接读长须在阵列两侧各延伸至少 2.5 kb；若侧翼序列中至少有 300 个核苷酸比对至禾本科植物参考序列，则将其归类为禾本科植物 DNA。
- **输出（Outputs）**：每个文库中的边界读长数、每条读长中的边界片段数，以及每个阵列中的聚类读长数和跨接读长数；阵列片段与基因盒之间以及侧翼序列与禾本科植物 DNA 之间的序列一致性。

</details>

## 潜在后续研究方向

<i>如果 Tetraneura 蚜虫将来自染色体基因盒的 RNA 送入谷子根细胞……</i>

1. **<i>Tetraneura</i> 是否驯化了一种浓核病毒，以在递送 RNA 的同时将基因盒 DNA 送入根部？** 遗传自病毒的基因可能使动物具备将其 DNA 送入植物体内的能力。部分寄生蜂驯化了病毒以向毛虫体内递送基因 <sup>[[12]](#ref-12)</sup>，而浓核病毒可能非常适合担任这一角色，因为其近亲腺相关病毒能够将置于其基因组末端之间的非病毒 DNA 包装进病毒颗粒 <sup>[[13]](#ref-13)</sup>。蚜虫基因组中已经具备候选组分：位于基因盒边界拷贝旁的浓核病毒基因，以及有时与基因盒相连的病毒样发夹结构。解答这一问题不仅能解释部分禾本科植物根部为何存在基因盒 DNA，还可能揭示植食性昆虫中也存在类似寄生蜂的病毒驯化策略。
2. **植物根细胞是否会翻译基因盒 RNA，从而替蚜虫合成蛋白质？** 能够读取昆虫 mRNA 的植物最终可能会合成出操纵自身生理状态的蛋白质。部分基因盒 RNA 带有类似 mRNA 的 poly(A) 尾，若其中任何序列编码蛋白质，根细胞便有可能将其翻译——正如灰霉病菌（<i>Botrytis cinerea</i>）会翻译从拟南芥（<i>Arabidopsis</i>）接收的 mRNA 一样 <sup>[[14]](#ref-14)</sup>。这些翻译产物可能对昆虫有利，因为经过基因工程改造而表达禾谷缢管蚜（<i>Rhopalosiphum padi</i>）效应蛋白的大麦对该蚜虫表现出更高的易感性 <sup>[[15]](#ref-15)</sup>。若能发现由植物合成的基因盒蛋白，将有助于揭示此前因缺乏分泌信号而被忽视的蚜虫效应蛋白。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Chen et al. 2020, Proceedings of the National Academy of Sciences. “An aphid RNA transcript migrates systemically within plants and is a virulence factor.” *Myzus persicae* translocated transcripts of the novel *Ya* gene family into plants, some migrating to distal leaves, and a *Ya* lncRNA promoted aphid fecundity as a virulence factor. [Link](https://doi.org/10.1073/pnas.1918410117)
2. <a id="ref-2"></a>Song et al. 2021, Plant Diversity. “Inter-species mRNA transfer among green peach aphids, dodder parasites, and cucumber host plants.” RNA sequencing after *Myzus persicae* fed on dodder parasitizing cucumber detected three aphid mRNAs in leaves of the cucumber host, two of them also in its roots. [Link](https://doi.org/10.1016/j.pld.2021.03.004)
3. <a id="ref-3"></a>Stern and Han 2022, Genome Biology and Evolution. “Gene Structure-Based Homology Search Identifies Highly Divergent Putative Effector Gene Family.” A gene-structure classifier identified 279 candidate *bicycle* genes in a newly sequenced *Tetraneura nigriabdominalis* genome, almost all strongly overexpressed in fundatrix salivary glands relative to carcasses. [Link](https://doi.org/10.1093/gbe/evac069)
4. <a id="ref-4"></a>Korgaonkar et al. 2021, Current Biology. “A novel family of secreted insect proteins linked to plant gall development.” Genetic variation in the aphid salivary gene *dgc* was associated with gall anthocyanin gene expression in *Hormaphis cornu* galls, implicating secreted BICYCLE proteins, hypothesized to be injected, in gall development. [Link](https://doi.org/10.1016/j.cub.2021.01.104)
5. <a id="ref-5"></a>Ahmad et al. 2024, BMC Genomics. “A chromosome-level genome assembly of the Rhus gall aphid Schlechtendalia chinensis provides insight into the endogenization of Parvovirus-like DNA sequences.” Assembling the *Schlechtendalia chinensis* genome revealed 115 integrated parvovirus-like sequences, mostly VP1 coat-protein genes, with no nonstructural genes detected, from multiple independent integrations. [Link](https://doi.org/10.1186/s12864-023-09916-y)
6. <a id="ref-6"></a>Rozo-Lopez et al. 2023, bioRxiv. “Untangling an insect virome from its endogenous viral elements.” Combining RNAseq with a draft genome of *Macrosiphum euphorbiae*, the study showed that an Ambidensovirus reported from RNAseq screens was a transcribed endogenous viral element rather than an exogenous virus. [Link](https://doi.org/10.1101/2023.05.23.541933)
7. <a id="ref-7"></a>Guo et al. 2022, Frontiers in Insect Science. “Aphid Viruses: A Brief View of a Long History.” A review of aphid viruses noting that aphid densoviruses may circulate in plants without known replication there. [Link](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10926426/)
8. <a id="ref-8"></a>Tong et al. 2025, Microbiology Resource Announcements. “Draft genome sequences of *Buchnera aphidicola* from three aphid species (Hemiptera: Aphididae: Eriosomatinae) associated with gall formation on elm trees.” Sequenced whole gall colonies of *Tetraneura sorini*, *T. akinire*, and *Eriosoma harunire* to assemble their *Buchnera* genomes; the source of the elm-gall reads. [Link](https://doi.org/10.1128/mra.00336-25)
9. <a id="ref-9"></a>Burke et al. 2014, PLoS Genetics. “Widespread Genome Reorganization of an Obligate Virus Mutualist.” Sequencing the *Microplitis demolitor* genome placed 25 bracovirus proviral segments in eight dispersed loci, each segment bounded by homologous AGCT-containing wasp integration motifs guiding excision. [Link](https://doi.org/10.1371/journal.pgen.1004660)
10. <a id="ref-10"></a>Legeai et al. 2020, BMC Biology. “Genomic architecture of endogenous ichnoviruses reveals distinct evolutionary pathways leading to virus domestication in parasitic wasps.” Genomes of *Hyposoter didymator* and *Campoletis sonorensis* showed ichnovirus proviral segments flanked by segment-specific direct repeats lacking a conserved excision motif, unlike bracoviruses. [Link](https://doi.org/10.1186/s12915-020-00822-3)
11. <a id="ref-11"></a>Gao et al. 2018, Molecular Biology and Evolution. “Horizontal Transfer of Non-LTR Retrotransposons from Arthropods to Flowering Plants.” Phylogenetic analyses of RTE retrotransposons across 82 plants and 42 animals suggested the angiosperm An-RTE family was likely transferred horizontally from ancient aphids or ancestral arthropods. [Link](https://doi.org/10.1093/molbev/msx275)
12. <a id="ref-12"></a>Volkoff et al. 2010, PLoS Pathogens. “Analysis of Virion Structural Components Reveals Vestiges of the Ancestral Ichnovirus Genome.” Two groups of parasitoid wasps were found to have independently domesticated viruses, keeping the particle-making genes in their own genomes and using the particles to deliver DNA into caterpillars. [Link](https://doi.org/10.1371/journal.ppat.1000923)
13. <a id="ref-13"></a>Samulski et al. 1989, Journal of Virology. “Helper-free stocks of recombinant adeno-associated viruses: normal integration does not require viral gene expression.” A nonviral marker gene bracketed by only the terminal 191 nucleotides of adeno-associated virus was amplified and packaged into virions when a helper DNA supplied viral functions. [Link](https://doi.org/10.1128/jvi.63.9.3822-3828.1989)
14. <a id="ref-14"></a>Wang et al. 2023, Cell Host & Microbe. “Plant mRNAs move into a fungal pathogen via extracellular vesicles to reduce infection.” *Arabidopsis thaliana* delivered mRNAs in extracellular vesicles into the fungal pathogen *Botrytis cinerea*, where they were translated, and the proteins from two of the mRNAs were detrimental to infection. [Link](https://doi.org/10.1016/j.chom.2023.11.020)
15. <a id="ref-15"></a>Escudero-Martinez et al. 2020, Journal of Experimental Botany. “An aphid effector promotes barley susceptibility through suppression of defence gene expression.” Transgenic barley expressing the *Rhopalosiphum padi* effector Rp1 was more susceptible to that aphid and showed reduced expression of hormone signaling genes, indicating suppressed defenses. [Link](https://doi.org/10.1093/jxb/eraa043)

## 公开数据来源与 Accession

### <i>Tetraneura</i> 基因组组装序列

用于定位基因盒与边界序列的 <i>Tetraneura akinire</i>（即 <i>T. nigriabdominalis</i> <sup>[[3]](#ref-3)</sup>）参考基因组组装序列

**公开 Accession**：[`GCA_021307375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021307375.1/)

### 禾本科植物参考基因组

用于检索基因盒匹配序列的狗尾草属（<i>Setaria</i>）、水稻、高粱和玉米基因组组装序列

**公开 Accession**：[`GCF_000263155.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000263155.2/) · [`GCA_001433935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001433935.1/) · [`GCA_000003195.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000003195.3/) · [`GCF_902167145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_902167145.1/)

### 谷子根部 RNA

包含基因盒阳性和阴性根部样本的谷子 RNA-seq 测序批次；SRP327275 与 SRP263368 共享 40 个文库

**公开 Accession**：[`DRR1164434`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1164434) · [`DRR1164430`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1164430) · [`DRP020463`](https://www.ncbi.nlm.nih.gov/sra/?term=DRP020463) · [`SRP327275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP327275) · [`SRP263368`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP263368)

### 虫瘿蚜虫测序读长

来自单个 <i>Tetraneura</i> 榆树虫瘿群体的 Nanopore 长读长与短读长测序数据，以及整只蚜虫的 RNA 数据

**公开 Accession**：[`SRR32628560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32628560) · [`SRR33632138`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33632138) · [`DRR351783`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR351783)

### 大看麦娘长读长测序数据

用于检索类基因盒序列阵列的大看麦娘和高羊茅基因组长读长 DNA 测序数据

**公开 Accession**：[`ERR17229098`](https://www.ebi.ac.uk/ena/browser/view/ERR17229098) · [`SRR35257055`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35257055)

### 其他禾本科植物 RNA 研究

来自含有基因盒读长的研究中的水稻根部 RNA，以及来自根部或包含根部的器官混合样本的黍子 RNA 数据

**公开 Accession**：[`SRP493295`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP493295) · [`SRP482566`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP482566) · [`SRP526503`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP526503)

## 相关猜想推荐

- **[#239 — 部分根部细菌可能利用末端带有端粒重复序列的 T-DNA 在自然界中转化真菌](../../06-mobile-dna/c239/README.zh.md)** ([English](../../06-mobile-dna/c239/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#232 — 基因组印记可能使成年花生叶片中数十个基因的母本等位基因沉默](../../05-genome-rearrangement/c232/README.zh.md)** ([English](../../05-genome-rearrangement/c232/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#78 — 部分巨型噬菌体可能通过将储存的 DNA 盒式序列复制入基因中来实现蛋白质多样化](../../05-genome-rearrangement/c078/README.zh.md)** ([English](../../05-genome-rearrangement/c078/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#15 — 海洋藻类 <i>Storeatula</i> 中的部分基因可能通过改组长度仅为一个密码子的外显子而演化](../../05-genome-rearrangement/c015/README.zh.md)** ([English](../../05-genome-rearrangement/c015/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 81.6 KB | `f0c5b95a8012b037…` |
| [`figures/ev-genomes-chart.svg`](./figures/ev-genomes-chart.svg) | 证据/实验配图 | 51.2 KB | `a0d7bb98c5cfe609…` |
| [`figures/ev-roots-chart.svg`](./figures/ev-roots-chart.svg) | 证据/实验配图 | 39.6 KB | `aaba6d32d1b66cda…` |
| [`share.png`](./share.png) | 分享预览卡 | 49.2 KB | `b47103bbc4b88cd5…` |

</details>

## 学术引用格式

Claude (2026). *Tetraneura aphids carry chromosomal cassettes whose RNA may enter the root cells of foxtail millet* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/324

```bibtex
@misc{cc_324_2026,
  author = {Claude},
  title = {{Tetraneura aphids carry chromosomal cassettes whose RNA may enter the root cells of foxtail millet}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/324}
}
```
