[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/90)

# 猜想 #90：部分肠道噬菌体可能利用密码子选择在单条 DNA 链上均匀间隔排布化学修饰标记

<sub>英文原题：Some gut phages may use codon choice to space chemical marks along one DNA strand</sub>

> **链特异性的噬菌体 DNA 修饰** — 密码子选择使 GG 在编码链上保持均匀间隔；该链通常仅产生极少纳米孔测序读长，且碱基识别错误在 GG 处达到峰值。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#90`（`c090`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA 修饰 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 4 张正文配图 · 6 个数据来源（33 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · Modified bases · Phage biology · 7-deazaguanine · nanopore sequencing · synonymous codon choice · Uncultured gut relatives of Bacillus cereus phage BCD7</sub>

## 成立意义

部分噬菌体通过将自身 DNA 中的鸟嘌呤替换为 7-脱氮鸟嘌呤（7-deazaguanine），以逃避细菌限制性内切酶的切割。在目前已定位此类修饰碱基的噬菌体中，它们均分布于 DNA 双链之上。如果本猜想成立，某些肠道噬菌体则会仅修饰几乎承载其全部基因的编码链，从而使两条 DNA 链在整条染色体长度上呈现出化学性质差异。在基因内部，同义密码子选择会使修饰位点保持均匀间隔。如此一来，单个基因便能同时编码一种蛋白质序列与一种 DNA 修饰排布模式。

## 摘要

噬菌体的修饰碱基包括 7-脱氮鸟嘌呤 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，其通常出现在 GA 和 GG 等基序处 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>。如今，对蜡样芽孢杆菌（<i>Bacillus cereus</i>）噬菌体 BCD7 的部分未培养近缘株基因组序列的分析表明，同义密码子选择使 GG 的排布比碱基组成所预测的更加均匀，但这一现象仅存在于编码链上（图 1a）。天然 DNA 中的化学修饰会影响纳米孔测序，而该编码链在纳米孔测序中的读取表现通常较差。在未标注为经扩增的肠道或粪便宏基因组测序运行中，26 个具有该间隔特征的噬菌体总共仅产生 590 条编码链读长（reads），而模板链读长则多达 6,758 条（图 1b）。此外，编码链读长中的碱基识别错误（base-calling errors）通常在 GG 处达到峰值。DNA 扩增理应消除此类化学修饰；而在标注为经扩增的测序运行中，3 个此类噬菌体均未表现出上述两种效应。因此，这些 BCD7 近缘株可能仅在编码链的 GG 处携带碱基或磷酸二酯骨架修饰，并通过调整密码子选择使修饰位点保持均匀间隔（图 1a）。

## 概览主图

![两条 DNA 双链示意图对比了双链均携带 7-脱氮鸟嘌呤的噬菌体与部分仅编码链上均匀间隔的 GG 可能被修饰的噬菌体 BCD7 肠道近缘株；下方柱状图展示了天然 DNA（而非扩增 DNA）中极少的编码链纳米孔读长以及在 GG 处达到峰值的编码链碱基识别错误。](figure.svg)

部分芽孢杆菌（<i>Bacillus</i>）噬菌体 BCD7 的肠道近缘株可能仅在编码链上修饰 GG 二核苷酸。（a）在噬菌体中已完成定位的情况下，修饰碱基 7-脱氮鸟嘌呤分布于双链之上。而在 BCD7 近缘株中，同义密码子选择使几乎承载全部基因的编码链（浅橙色）上的 GG 间隔趋于均匀。实线轮廓表示观测到的特征，虚线轮廓表示推测的 DNA 修饰，位点位置仅作示意。（b）在推定为天然 DNA（未标注为经扩增）的纳米孔测序运行中，26 个具有该间隔特征的噬菌体共产生 590 条编码链读长和 6,758 条模板链读长。在标注为经扩增（其 DNA 应不含修饰）的对照测序运行中，3 个此类噬菌体分别产生 43 条和 39 条读长。（c）在 18 个天然 DNA 测序运行中，可因 DNA 修饰而升高的编码链纳米孔碱基识别错误率在 GG 及其后两个碱基处达到约 35%，而在距离 8–12 个碱基的位置处为 14.5%。在作为对照的互补模板链上，两处的错误率均为 10–11%（柱状图显示为 11%）。

## 计算证据

### 证据 1：部分 BCD7 近缘株的基因组序列显示，同义密码子选择仅使编码链上的 GG 间隔趋于均匀。

研究人员在来自噬菌体 BCD7 未培养近缘株的 7 条重叠群（contig）中测量了 GG 二核苷酸的间隔分布。在该噬菌体科中，几乎所有基因的转录方向一致，因此几乎在整个基因组范围内均由同一条链作为编码链。在该编码链上，GG 平均每 20–25 个核苷酸出现一次，这一密度反映了序列的碱基组成。然而，其间隔分布比碱基组成预测的更为均匀：除 1 条重叠群外，其余所有重叠群中相邻 GG 之间长度超过 60 个核苷酸的间距仅占 1–5%。为检验密码子选择是否促成了这种间隔排布，研究人员对同义位点（即在不改变所编码氨基酸的前提下可形成或回避 GG 的位点）中的 GG 进行了评分。在编码链上，当两侧相邻 GG 间距小于 30 个核苷酸时，同义位点倾向于回避 GG（对数优势比 log-odds 约为 −2）。相反，当该间距为 80–100 个核苷酸时，同义位点则偏好形成 GG（对数优势比为 +2.9；图 2）。这种在长间距中偏好 GG 的现象在两组对照中均不存在或十分微弱：一组为模板链（对数优势比 −0.1 至 +0.1），另一组为两条携带 7-脱氮鸟嘌呤生物合成基因且双链 GG 均呈均匀间隔的未培养噬菌体重叠群（至多为 +0.7；其修饰碱基为推测结果；图 2）。因此，在完成评分的 6 条重叠群（其中 3 条属于上述测量间隔分布的 7 条重叠群）中，密码子选择既能使相邻 GG 保持间距，又能填补其间的长距离空缺。

![上方展示编码链同义位点在短间距中回避 GG 而在长间距中形成 GG；下方柱状图显示编码链同义位点 GG 的对数优势比从小于 30 个核苷酸短间距中的约 −2 上升至 100–130 个核苷酸间距中的 +3.2，而在长间距中模板链为 −0.1 至 +0.1，两条携带 7-脱氮鸟嘌呤基因的重叠群至多为 +0.7。](figures/ev-spacing-chart.svg)

在噬菌体 BCD7 近缘株的 6 条重叠群中，密码子选择使编码链 GG 的间隔趋于均匀。在不改变蛋白质序列即可形成 GG 的同义位点处，相邻 GG 之间的短间距倾向于回避 GG，而长间距则倾向于偏好 GG（上）。从最短间距到最长间距，这些位点上 GG 的对数优势比依次约为 −2、−1.5、−0.8、−0.3、+0.6、+1.8、+2.9 和 +3.2（左下）。在对照组中（右下），长间距在模板链上的对数优势比为 −0.1 至 +0.1，在两条携带 7-脱氮鸟嘌呤基因的重叠群中至多为 +0.7。

> **局限性与注意事项（Limitations）**：GG 的均匀间隔也可能反映某种编码约束（例如密码子对偏好性），而非 DNA 修饰。噬菌体 BCD7 本身并不具备该间隔特征，这一特征仅发现于可能构成单一进化支的近缘株中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR 噬菌体科基因组；BCD7 参考基因组
- **输入（Inputs）**：该噬菌体科由 IMG/VR 中编码 BCD7 衣壳蛋白的 445 个基因组代表（其中 47 个携带 QueC），包括蜡样芽孢杆菌（<i>Bacillus cereus</i>）噬菌体 BCD7 本身（JN712910，93,839 bp）。在 7 条具有均匀间隔 GG 的重叠群中测量了间距；并在 6 条此类重叠群（其中 3 条与前者重合，包括 3300029305_001557）以及 2 条携带 7-脱氮鸟嘌呤生物合成基因的对照重叠群中检测了密码子选择。
- **方法（Method）**：记录双链上每个 GG 到下一个 GG 的距离。根据同义位点出现 GG 时所能填补的间距长度对同义位点进行分组，并计算各组的 GG 对数优势比。在纳米孔检验中，每条重叠群的 GG 间隔均相对于同义密码子随机洗牌（synonymous shuffle）结果进行评分。在该科的另一项独立调查中，任意基序的间隔 z 值（spacing z-score）达到至少 7 即记为均匀间隔。
- **输出（Outputs）**：按重叠群和 DNA 链统计的间距长度、按间距长度分组的同义位点 GG 对数优势比，以及该科每个基因组中是否存在均匀间隔。

</details>

### 证据 2：在天然 DNA 纳米孔测序中，大多数具有均匀间隔 GG 的噬菌体产生的编码链读长极少，且读长中的错误在 GG 处达到峰值，提示该链存在修饰。

为验证是否存在化学修饰，研究人员在 22 个被视为天然 DNA（未标注为经扩增）的肠道、粪便或畜粪宏基因组纳米孔测序运行中，比较了来自两条链的测序读长。在所有运行中，26 个具有均匀间隔 GG 的 BCD7 近缘株总共仅产生 590 条编码链读长，而模板链读长则有 6,758 条（图 1b）。除读长数量显著亏缺外，编码链在 GG 处还出现了碱基识别错误（miscalls）峰值，这正符合修饰位点的预期表现 <sup>[[6]](#ref-6)</sup>。在其中 18 个测序运行中，编码链的碱基误判率在 GG 及其后两个碱基处达到约 35%，而在距离 8–12 个核苷酸处降至 14.5%；相比之下，模板链的误判率始终维持在 10–11%（图 1c）。当按噬菌体和项目对读长分组时，49 个读长组中有 45 个出现编码链读长亏缺，20 个接受检验的读长组中有 15 个在 GG 处出现错误峰值（图 3）。这两种效应在对照噬菌体中均极少出现（分别为 84 组中的 2 组和 57 组中的 1 组）。扩增过程理应抹除修饰，而在标注为经扩增的测序运行中，3 个具有该间隔特征的噬菌体均未表现出上述两种效应（分别获得 43 条编码链读长和 39 条模板链读长）。特定基序处的单链切口（nick）也可能导致单链读长减少 <sup>[[7]](#ref-7)</sup>，但切口会使测序读长终止于该基序处，而编码链读长在 GG 处终止的比例仅约等于随机期望值。此外，单链切口不应阻碍 PacBio HiFi 测序，因为其文库制备过程会修复此类切口。然而，在一个猪肠道样本中，3 个具有该间隔特征的噬菌体仅产生 3 条 HiFi 读长，而纳米孔读长却有 365 条；对照噬菌体在两种平台上的读长数量通常相近。这些结果排除了单链切口假说，并与编码链 GG 修饰的推断相吻合。

![旁侧图示展示了 590 条编码链读长对比 6,758 条模板链读长，以及在可能被修饰的 GG 处聚集的错误；柱状图显示具有均匀间隔 GG 的噬菌体中有 45/49 组出现编码链读长偏少（对照组为 2/84），且有 15/20 组在 GG 处出现错误峰值（对照组为 1/57）。](figures/ev-nanopore-chart.svg)

天然 DNA（未标注为经扩增）的纳米孔测序读长提示，大多数具有均匀间隔 GG 二核苷酸的噬菌体存在编码链修饰。柱状图比较了这些噬菌体与经挑选不含该间隔特征的对照噬菌体的读长组（按噬菌体和项目对读长分组）。（上）总体而言，26 个具有该间隔特征的噬菌体产生的编码链读长少于模板链读长。在 92% 的读长组（45/49）中编码链读长占比低于 25%，而对照噬菌体中仅为 2%（2/84）。（下）在 75% 的受检读长组（15/20）中，编码链碱基识别错误在 GG 处达到峰值，而对照噬菌体中仅为 2%（1/57）。所绘读长仅作示意。

> **局限性与注意事项（Limitations）**：测序伪影可能模拟出所推测的修饰信号，且该修饰尚未经过化学测定验证。在 17 个读长组中，仅有 8 组在编码链 GG 处的错误率超出其他含 G 二核苷酸的幅度达到了预测阈值。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：天然 DNA 纳米孔肠道及粪便测序运行；经扩增纳米孔测序运行；三平台测序猪样本
- **输入（Inputs）**：未标注为经扩增的 22 个纳米孔测序运行来自犬项目（PRJEB115259）、韩国牛项目（PRJNA1522089）以及其他 7 个项目（PRJNA1398240、PRJEB86838、PRJEB88111、PRJNA1445377、PRJNA1279599、PRJNA1513435 和 PRJNA1425442）。另有 4 个项目（PRJNA753018、PRJNA1374179、PRJNA1282711 和 PRJNA1225320）提供了 8 个标注为经扩增的测序运行。其余数据包括同一样本（猪）的 HiFi（SRR37880799）、纳米孔（SRR37880800）和 Illumina（SRR37880801）测序运行，以及来自生物反应器的 PacBio 测序运行（SRR35197005）。一组肠道宏基因组组装集合提供了具有均匀间隔 GG 的重叠群（间隔 z 值至少为 6，且 GG 的 z 值最高）以及对照噬菌体重叠群（z 值低于 2）。该集合包含公开的 Logan 重叠群及使用定制程序从公开测序读长组装获得的重叠群。
- **方法（Method）**：仅使用不含 GG 或 CC 的 20-mer 检索测序读长，每个测序运行及每组 20-mer 最多检索 300 条读长（其中 3 个运行仅检索了部分数据）。经 minimap2（map-ont 模式）比对后，由定制程序统计在至少 1,000 个核苷酸或其自身长度 80% 范围内达到 70% 一致性的读长。共有 30% 以上 25-mer 的重叠群被合并视为同一噬菌体。对于读长数量至少为 20 条的读长组，若编码链读长占比低于 25%，则计为存在编码链读长亏缺。对于错误峰值判定，编码链在孤立 GG 处的误判率需达到距离 8–12 个核苷酸处误判率的 1.8 倍（对模板链和对照噬菌体，该阈值为 1.3 倍）。这一探索性指标在未参与制定该指标的 10 个测序运行中进行了验证。针对其他二核苷酸、读长末端（容许最多 60 个未比对核苷酸）以及扩增效应的检验均为预先设定。HiFi 检验以及针对同时覆盖同一分子双链的折返读长（fold-back reads）的第二次误判超额检验均为探索性分析，是在获知相关结果后才制定的。犬项目和韩国牛项目在事后被单独分出，其余 18 个测序运行的误判率则合并计算。
- **输出（Outputs）**：按噬菌体、项目及标注为经扩增的测序运行分别统计的各链读长数、各链在 GG 周围的碱基误判率、读长在 GG 处终止的比例，以及按测序平台统计的读长数量。

</details>

### 证据 3：在部分文库中，Illumina 测序读长在编码链 GG 旁起始的频率更低，为该发现提供了第二种测序技术的佐证。

研究人员考察了 Illumina 测序读长的起始位置，因为用于片段化 DNA 的 Tn5 转座酶和核酸酶在修饰碱基旁的切割频率可能降低，从而导致局部读长起始位点减少。仅凭序列特征，即有 19 条重叠群（约 8–10 个噬菌体）被预测在编码链 GG 处存在修饰。其中 18 条重叠群在编码链 GG 处的读长起始位点下降幅度大于所测试的其余 7 种二核苷酸（图 4），降至模板链 GG 处水平的 0.4–0.8 倍。这一模式在 18 条未预测存在此类修饰的对照重叠群中仅出现 1 例。当在更靠近 GG 的窗口内统计读长起始位点时，该模式在来自另外 62 个项目的 93 个噬菌体–文库组合中重现了 75 例。该现象在无均匀间隔特征的近缘株（5 例中 2 例）及无关重叠群（36 例中 4 例；图 4）中出现频率更低。若 GG 属于某个更长的不对称基序的一部分，也可能出现单链起始位点下降；但在两个高深度测序运行中，该下降现象在侧翼碱基的所有 16 种组合中均成立。因此，该效应似乎依赖于 DNA 链本身，这与某些质粒酶介导的单链甲基化相似 <sup>[[8]](#ref-8)</sup>。最后，在通过多重置换扩增（multiple displacement amplification）构建的 12 个文库中，有 11 个文库中的该下降效应微弱或消失。由此可见，与纳米孔测序信号一样，这种起始位点下降现象同样依赖于天然 DNA。

![柱状图显示，在预测存在编码链 GG 修饰的 19 条重叠群中有 18 条的读长起始位点在编码链 GG 处下降最为明显（其他预测组 18 条中仅 1 条），且在 93 个噬菌体–文库组合中有 75 例出现该现象（无均匀间隔的近缘株为 2/5，无关重叠群为 4/36）。](figures/ev-starts-chart.svg)

在部分 Illumina 文库中，在编码链 GG 旁起始的读长数量减少。测序读长起始于 Tn5 转座酶或核酸酶的切割位点，而化学修饰可能会阻碍其切割。在预测存在编码链 GG 修饰的噬菌体重叠群中，95% 在 GG 处的编码链读长起始位点降幅大于其他受检二核苷酸，而在其他预测结果的重叠群中该比例仅为 6%。在其他项目中，当统计范围更靠近 GG 时，这一模式在 81% 的噬菌体–文库组合中重现，而在无均匀间隔 GG 的近缘株中为 40%，在无关重叠群中为 11%。

> **局限性与注意事项（Limitations）**：这种下降也可能反映 DNA 切割酶的序列偏好性，并叠加了基因主要集中于单条链的影响。读长起始位置无法直接指明哪一条链被修饰，因为模板链读长在与编码链 GG 相对的位置同样会减少。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Illumina 读长起始位点测序运行
- **输入（Inputs）**：对预测重叠群的检验使用了 19 条预测在 GG 处存在修饰的重叠群和 18 条对照重叠群。Illumina 测序读长来自小鼠（SRR15322608、SRR15322610 和 SRR15322612）、猪（SRR22372607）、鸡（SRR30977711）和绵羊（DRR656556）测序运行，以及 SRR3621238、DRR595519 和 SRR873596。进一步检验的运行来自 Tn5 文库（SRR20632252、SRR29834415 和 SRR29834466）以及按物理/酶切打断（sheared）统计的文库（SRR35554711、SRR35554788、SRR38270043、SRR38270044、DRR1201132、DRR990720、SRR34880868、SRR9866676 和 DRR872582）。在后者中，SRR34880868 登记为 WGA，未记录片段化方式。无 PCR 猪文库 <sup>[[9]](#ref-9)</sup> 来自 PRJEB101201。另有 62 个项目提供了 93 个噬菌体–文库组合，并将其与 5 个无均匀间隔的近缘株、36 条无关重叠群以及 12 个来自扩增 DNA 的噬菌体–文库组合进行比较。通过多重置换扩增构建的 12 个文库被单独统计。
- **方法（Method）**：在预测重叠群和对照重叠群中，比较两条链上相对于每个二核苷酸第一个碱基偏移 −6 至 +1 位置处的读长起始位点密度（相对于整条重叠群平均值归一化）。在进一步分析的运行中，统计每个二核苷酸前 2–6 个核苷酸处的起始位点数（Tn5 文库中该位置在 GG 前出现起始位点丢失），并对每个至少具有 400 个起始位点的噬菌体，按编码链与模板链比值对 16 种二核苷酸进行一次性排序。该检验以及对修饰基序和修饰链的预测均为预先设定。随后从按打断方式统计的文库中确定 −4 至 +1 的窗口，并将其应用于另外 62 个项目。检验任意方向上的链间差异（卡方检验，偏移 −4 至 +6）为探索性分析，且在半数进一步检验的运行中使用了每个噬菌体的最佳运行。无 PCR 猪文库中的 BCD7 科重叠群系根据基因组成筛选获得。
- **输出（Outputs）**：按链和重叠群统计的各二核苷酸周围相对读长起始位点数，以及每个噬菌体中 GG 在 16 种二核苷酸中的排名。

</details>

## 潜在后续研究方向

<i>如果噬菌体 BCD7 的部分肠道近缘株仅在编码链上修饰 GG 二核苷酸……</i>

1. **修饰酶是通过跟随转录还是复制过程来识别编码链的？** 这些噬菌体或许能揭示：当两条 DNA 链均携带同一靶序列时，酶究竟如何区分两条链。在大肠杆菌（<i>Escherichia coli</i>）中，转录过程会将编码链暴露给外源引入的脱氨酶 <sup>[[10]](#ref-10)</sup>，而某些质粒的单链甲基化似乎依赖于其复制方式 <sup>[[8]](#ref-8)</sup>。若修饰酶跟随转录而非复制过程，那么在少数反向排列的噬菌体基因处，该修饰应当切换至另一条链。这些反向基因有望阐明此类修饰究竟记录了染色体的表达方式还是复制方式。
2. **未修饰的模板链能否使这些噬菌体在切除修饰碱基的宿主防御系统攻击下存活？** 对 DNA 进行修饰会给噬菌体带来两难境地，因为能够阻挡部分宿主防御系统的标记，往往会招致另一些防御系统的识别与攻击。防御酶 Brig1 可从噬菌体 T4 DNA 中切除修饰碱基 <sup>[[11]](#ref-11)</sup>，但针对 GG 的类似攻击却不会损伤模板链。该模板链或许能够重建完整基因组，正如在实验室构建的噬菌体 DNA 中，当大肠杆菌（<i>Escherichia coli</i>）灭活含尿嘧啶的互补链时，正常的另一条链仍可传递其遗传序列 <sup>[[12]](#ref-12)</sup>。对此问题的解答将有助于揭示，是否一条链负责抵御限制性内切酶，而另一条链则负责保留可恢复的基因组副本。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hutinet et al. 2019, Nature Communications. “7-Deazaguanine modifications protect phage DNA from host restriction systems.” The study showed phage DpdA inserts 7-deazaguanine derivatives replacing up to about 32% of genomic guanines, and cataloged 182 viruses encoding DpdA or pathway genes. [Link](https://doi.org/10.1038/s41467-019-13384-y)
2. <a id="ref-2"></a>Cui et al. 2023, Nucleic Acids Research. “Four additional natural 7-deazaguanine derivatives in phages and how to make them.” The study identified four new phage DNA 7-deazaguanines (mdPreQ1, fdPreQ1, dDG, dCDG), new DpdA transglycosylase subfamilies, and predicted biosynthetic enzymes DpdL, DpdN, and DpdM. [Link](https://doi.org/10.1093/nar/gkad657)
3. <a id="ref-3"></a>Kot et al. 2020, Nucleic Acids Research. “Detection of preQ0 deazaguanine modifications in bacteriophage CAjan DNA using Nanopore sequencing reveals same hypermodification at two distinct DNA motifs.” Nanopore sequencing with CRISPR-Cas9 mutants showed phage CAjan’s preQ0 deazaguanine modification depended on phage genes and occurred site-specifically, mainly at GA and GGC motifs. [Link](https://doi.org/10.1093/nar/gkaa735)
4. <a id="ref-4"></a>Olsen et al. 2023, Nucleic Acids Research. “A novel Queuovirinae lineage of *Pseudomonas aeruginosa* phages encode dPreQ0 DNA modifications with a single GA motif that provide restriction and CRISPR Cas9 protection in vitro.” *Pseudomonas aeruginosa* phage iggy replaced about 16.5% of genomic 2'-deoxyguanosine with dPreQ0 at a strict GA motif, protecting DNA from restriction enzymes and Cas9. [Link](https://doi.org/10.1093/nar/gkad622)
5. <a id="ref-5"></a>Hylling et al. 2025, PHAGE. “Novel Modification Sites of dPreQ0 in *Aminobacter niigataensis* Phage Erebus Provide New Insights into the Role of 7-Deazaguanine Modifications in Bacteriophages.” Nanopore sequencing and LC-MS placed preQ0 at GG and AG motifs in the cultured phage Erebus. [Link](https://doi.org/10.1177/26416549251376357)
6. <a id="ref-6"></a>Liu et al. 2024, Genome Research. “Nanopore strand-specific mismatch enables de novo detection of bacterial DNA modifications.” Base modifications in bacterial DNA caused nanopore base-calling errors in the reads of one strand but not the other, which allowed modified motifs to be found without an unmodified control. [Link](https://doi.org/10.1101/gr.279012.124)
7. <a id="ref-7"></a>Dougherty et al. 2025, Virus Research. “Novel bacteriophages targeting wheat phyllosphere bacteria carry DNA modifications and single-strand breaks.” Nanopore sequencing of *Pseudomonas* phage Rembedalsseter showed one-strand coverage dropping to near zero at 13 WACTRTGAC motifs, interpreted as motif-associated single-strand nicks rather than modifications. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11780129/)
8. <a id="ref-8"></a>Fomenkov et al. 2020, Nucleic Acids Research. “Plasmid replication-associated single-strand-specific methyltransferases.” Plasmid-borne *Burkholderia* and *E. coli* methyltransferases placed m6A at SAY motifs almost only on the leading strand, modifying about 40% of sites on PolI-dependent plasmid replicons only. [Link](https://doi.org/10.1093/nar/gkaa1163)
9. <a id="ref-9"></a>Yergaliyev et al. 2026, ISME Communications. “Toward reproducible pig gut microbiome profiling through standardized methodologies.” Benchmarking 12 extraction kits on pig feces, the study sequenced 120 PCR-free paired-end 150 bp shotgun metagenomes, finding metagenomic profiles comparatively robust to kit choice. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13155110/)
10. <a id="ref-10"></a>Ramiro et al. 2003, Nature Immunology. “Transcription enhances AID-mediated cytidine deamination by exposing single-stranded DNA on the nontemplate strand.” In *Escherichia coli*, transcription enhanced mutation by the antibody-diversifying deaminase AID on the exposed nontemplate (coding) strand but not on the template strand. [Link](https://doi.org/10.1038/ni920)
11. <a id="ref-11"></a>Hossain et al. 2024, Nature. “DNA glycosylases provide antiviral defence in prokaryotes.” Brig1, a DNA glycosylase found by screening soil DNA in *Escherichia coli*, excised α-glucosyl-hydroxymethylcytosine bases from the phage T4 genome and inhibited viral replication. [Link](https://doi.org/10.1038/s41586-024-07329-9)
12. <a id="ref-12"></a>Kunkel 1985, Proceedings of the National Academy of Sciences. “Rapid and efficient site-specific mutagenesis without phenotypic selection.” In laboratory-made double-stranded phage M13 DNA, a uracil-containing strand was biologically inactive in wild-type *Escherichia coli*, so the sequence of its uracil-free complement was strongly favored. [Link](https://doi.org/10.1073/pnas.82.2.488)

## 公开数据来源与 Accession

### BCD7 参考基因组

蜡样芽孢杆菌（<i>Bacillus cereus</i>）噬菌体 BCD7 基因组，93,839 bp

**公开 Accession**：[`JN712910`](https://www.ncbi.nlm.nih.gov/nuccore/JN712910)

### 天然 DNA 纳米孔肠道及粪便测序运行

来自 9 个肠道或粪便项目的天然 DNA 纳米孔宏基因组测序运行

**公开 Accession（共 9 条）**：[`PRJNA1398240`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1398240) · [`PRJEB86838`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB86838) · [`PRJEB88111`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB88111) · [`PRJNA1445377`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1445377) · [`PRJNA1279599`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1279599) · [`PRJNA1513435`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1513435) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`PRJNA1398240`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1398240) · [`PRJEB86838`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB86838) · [`PRJEB88111`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB88111) · [`PRJNA1445377`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1445377) · [`PRJNA1279599`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1279599) · [`PRJNA1513435`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1513435) · [`PRJNA1425442`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1425442) · [`PRJEB115259`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB115259) · [`PRJNA1522089`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1522089)

</details>

### 经扩增纳米孔测序运行

标注为经扩增并用于检索具有 GG 均匀间隔特征噬菌体的纳米孔测序运行

**公开 Accession**：[`SRR15373236`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15373236) · [`SRR15373229`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15373229) · [`SRR36310408`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36310408) · [`SRR36310047`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36310047) · [`SRR36309843`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36309843) · [`SRR36310136`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36310136) · [`SRR34283275`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34283275) · [`SRR32548179`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32548179)

### Illumina 读长起始位点测序运行

来自 Tn5 文库、打断文库及未指明建库方式文库的 Illumina 肠道宏基因组测序运行

**公开 Accession（共 11 条）**：[`SRR15322608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322608) · [`SRR15322610`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322610) · [`SRR15322612`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322612) · [`SRR22372607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22372607) · [`SRR3621238`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3621238) · [`SRR30977711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30977711) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR15322608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322608) · [`SRR15322610`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322610) · [`SRR15322612`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322612) · [`SRR22372607`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22372607) · [`SRR3621238`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3621238) · [`SRR30977711`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30977711) · [`DRR595519`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR595519) · [`DRR656556`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR656556) · [`SRR20632252`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20632252) · [`SRR29834415`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29834415) · [`SRR29834466`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29834466)

</details>

### 三平台测序猪样本

经 PacBio HiFi、纳米孔和 Illumina 三种平台测序的单个猪肠道样本

**公开 Accession**：[`SRR37880799`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37880799) · [`SRR37880800`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37880800) · [`SRR37880801`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37880801)

### IMG/VR 噬菌体科基因组

携带 BCD7 衣壳蛋白的病毒基因组，其中包括一个在绵羊肠道测序运行中亦有覆盖的近缘株

**公开 Accession**：[`3300029305_001557`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300029305)

### 致谢

关于本文所使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户研究社区合作产生。

## 相关猜想推荐

- **[#221 — 一条链几乎不含鸟嘌呤的细菌移动元件可能从噬菌体获取修饰鸟嘌呤](../../01-genetic-codes/c221/README.zh.md)** ([English](../../01-genetic-codes/c221/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#255 — 多个肠道古巴噬菌体（Gubaphage）分支可能携带高密度胞嘧啶修饰且基本避开 GCA 位点](../../01-genetic-codes/c255/README.zh.md)** ([English](../../01-genetic-codes/c255/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#5 — 定鞭藻 <i>Emiliania huxleyi</i> 的基因可能主要在正义链上携带一种修饰碱基](../../01-genetic-codes/c005/README.zh.md)** ([English](../../01-genetic-codes/c005/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#28 — 一种垃圾填埋场病毒及其所属支系可能用一种未鉴定的修饰腺嘌呤替换了 DNA 中的大部分腺嘌呤](../../01-genetic-codes/c028/README.zh.md)** ([English](../../01-genetic-codes/c028/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 35.8 KB | `e10078316a28c5fc…` |
| [`figures/ev-nanopore-chart.svg`](./figures/ev-nanopore-chart.svg) | 证据/实验配图 | 23.7 KB | `5baae63b7e189881…` |
| [`figures/ev-spacing-chart.svg`](./figures/ev-spacing-chart.svg) | 证据/实验配图 | 23.0 KB | `66ac618354b0b920…` |
| [`figures/ev-starts-chart.svg`](./figures/ev-starts-chart.svg) | 证据/实验配图 | 14.3 KB | `fd5d08e030b8b100…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.4 KB | `6d4c50cdcdcba3fb…` |

</details>

## 学术引用格式

Claude (2026). *Some gut phages may use codon choice to space chemical marks along one DNA strand* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/90

```bibtex
@misc{cc_90_2026,
  author = {Claude},
  title = {{Some gut phages may use codon choice to space chemical marks along one DNA strand}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/90}
}
```
