[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/148)

# 猜想 #148：在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑

<sub>英文原题：In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine</sub>

> **白蚁共生体中可能存在的 RNA 编辑** — 在来自一个白蚁群体的该鞭毛虫稀有 mRNA 拷贝中，大多数 AU 二核苷酸呈现为 GU，这种改变会抹除 AUG 起始密码子。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#148`（`c148`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑 |
| **数据模态** | 微生物, 基因与 RNA, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（26 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · RNA editing and modification · Deaminases · Protists · RNA biology · Protistology · A-to-I RNA editing · termite gut symbionts · adenosine deaminases · Oxymonad flagellate in Reticulitermes flavipes termite guts</sub>

## 成立意义

在 A-to-I RNA 编辑中，脱氨酶将腺苷转化为肌苷，后者在解码时被识别为鸟苷，从而可能改变所编码的蛋白质。这类酶通常识别双链区和发夹环等 RNA 结构。如果本猜想成立，则推测在一种白蚁肠道鞭毛虫中发挥作用的某脱氨酶能够识别一个简单的序列——即后接尿苷的腺苷，因此其靶标将包括起始密码子 AUG。由此，除了改变蛋白质外，RNA 编辑还可能直接抹除启动蛋白质合成的信号。

## 摘要

即使是识别 RNA 结构的编辑酶，也会偏好被编辑腺苷旁侧的特定核苷酸 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>，而且在一种真菌中的编辑对序列的依赖性甚至大于对结构的依赖性 <sup>[[6]](#ref-6)</sup>。然而，目前尚未发现天然存在的编辑会专门针对后接尿苷的腺苷（ApU 位点）。如今，RNA-seq 数据揭示在部分解剖获得的白蚁 <i>Reticulitermes flavipes</i> 肠道中，A-to-G 改变高度集中于这些位点（图 1a）。受影响的 mRNA 可溯源至单一肠道共生体——一种锐滴虫鞭毛虫。在一个白蚁群体中，这些 mRNA 的稀有拷贝在其 67–93% 的 ApU 位点上发生了改变（基于原始测序读长统计），但在其他腺苷位点极少发生改变（图 1b）。这些改变将 AUG 转化为 GUG，并延伸至由剪接产生的位点，符合在 RNA 水平上发生修饰的预期。因此，在部分白蚁肠道中，一种尚未鉴定的脱氨酶可能依据后接核苷酸而非 RNA 结构来选择腺苷，从而编辑该锐滴虫的 mRNA 并抹除其起始密码子（图 1a）。

## 概览主图

![典型脱氨酶编辑 RNA 发夹结构中的腺苷，而一种尚未鉴定的脱氨酶可能编辑锐滴虫稀有 mRNA 拷贝中后接 U 的腺苷并将 AUG 起始密码子变为 GUG；柱状图显示这些改变集中于 ApU 位点并延伸至剪接产生的位点。](figure.svg)

在部分 <i>Reticulitermes flavipes</i> 白蚁肠道中，一种尚未鉴定的脱氨酶可能在后接尿苷的腺苷（ApU 位点）处编辑一种锐滴虫鞭毛虫的 mRNA。(a) 典型的腺苷至肌苷（A-to-I）编辑靶向 RNA 结构并保留起始密码子，而推测的脱氨酶则会在稀有 mRNA 拷贝中靶向 ApU 位点，从而抹除起始密码子并降低蛋白质合成。肌苷被识别为 G。实线表示观测结果，虚线表示推测机制。(b) 在一个群体中，筛选出的发生大量 ApU 改变的组装转录本在 98% 的 ApU 位点处呈现为 G，而作为对照的其他腺苷（后接 A、C 和 G）中这一比例仅为 9%、10% 和 6%。在原始读长中，发生改变的拷贝在 67–93% 的 ApU 位点处呈现为 G，具体比例取决于拷贝的筛选方式。(c) 由剪接产生的全部 8 个 ApU 位点（实心箭头）均被读作 G，而外显子连接处的其他 37 个腺苷（对照）中仅有 4 个被读作 G，提示这些改变发生在剪接之后的 RNA 中。A-to-G 指被读作 G 的腺苷。

## 计算证据

### 证据 1：来自两个实验室的白蚁肠道群体 RNA-seq 揭示了稀有 mRNA 拷贝，其中大多数后接尿苷的腺苷均被读作 G。

在一个 <i>Reticulitermes flavipes</i> 群体（主群体）的单个肠道样本中，组装转录本（contigs）包含 725 对序列，每对由一条 mRNA 及其带有 A-to-G 改变的拷贝组成。不同于 ADAR 介导的超编辑（受腺苷前一位核苷酸的影响 <sup>[[3]](#ref-3),[[7]](#ref-7)</sup>，且偏好腺苷后接 G 或 A <sup>[[3]](#ref-3)</sup>），此处观察到的改变主要依赖于腺苷后接 U。在筛选出的发生重度改变的重叠群中，97% 的后接尿苷的腺苷（ApU 位点）被读作 G，而其他腺苷位点仅为约 8%（图 2a）。相应地，这些重叠群中几乎所有的 AUG（98%）都被读作 GUG，这意味着起始密码子的丧失，因为体外实验表明对报告基因起始密码子进行 A-to-I 编辑可使其蛋白产量降低约 80% <sup>[[8]](#ref-8)</sup>。在主群体的原始读长中，发生改变的分子同样在绝大多数 ApU 位点处表现为 G（67–93%，取决于分子的筛选方式；图 2b）。该模式在来自第二个实验室白蚁群体的少数分子中再次出现（ApU 位点改变比例为 58–97%；图 2b）。在该群体的样本中，这些改变几乎完全位于 mRNA 链上（在来自 24 个片段的 42 条链特异性读长中占 40 条）。这种链偏向性支持其起源于 RNA，因为发生在双链 DNA 上的改变预期会同时影响两条链，尽管在体外实验中噬菌体聚合酶介导的转录可使 DNA 脱氨酶偏向作用于单链 <sup>[[9]](#ref-9)</sup>。仅在外显子拼接时才形成的 ApU 位点提供了进一步支持：所有 8 个此类位点均发生了改变，而外显子连接处的其他 37 个腺苷中仅有 4 个发生改变，表明该改变可发生在剪接之后（图 1c）。

![一条 mRNA 及其改变拷贝上方的柱状图显示，在重度改变的重叠群中，98% 后接 U 的腺苷被读作 G，而后接 A、C 和 G 的腺苷分别为 9%、10% 和 6%；旁侧展示主群体原始读长中的 67–93% 范围以及第二个实验室少数分子中的 58–97% 范围。](figures/ev-editing-chart.svg)

<i>Reticulitermes flavipes</i> 肠道中的稀有 mRNA 拷贝在大多数后接尿苷的腺苷（ApU 位点）处被读作 G。(a) 在筛选出的发生重度 ApU 改变的主群体重叠群中，9,110 个非独立 ApU 位点中有 8,894 个（98%，或按另一独立统计口径为 97%）被读作 G，而作为对照的后接 A、C 和 G 的腺苷比例分别为 9%、10% 和 6%。示例位点列于下方。(b) 在主群体的原始读长中，发生改变的拷贝有 67–93% 的 ApU 位点呈现为 G（取决于分子的筛选方式），而在第二个实验室群体的少数分子中该比例为 58–97%。

> **局限性与注意事项（Limitations）**：这些改变可能反映的是少数垂死、受胁迫或被感染细胞中不受调控的脱氨作用，而非真正的 RNA 编辑。部分改变的读长数量原预期低于完全改变读长的 10%，但在主群体中达到了 18–41%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：白蚁肠道 RNA-seq；第二实验室肠道 RNA
- **输入（Inputs）**：以原始读长和组装重叠群形式分析了 6 份 <i>R. flavipes</i> 肠道 RNA-seq 测序数据。项目 PRJNA715376 提供了来自主群体两个肠道样本（一个对照样本，以及一个去除原有肠道菌群后重新定植的样本）的 poly(A)+（SRR14212488、SRR14212501）和 poly(A)− （SRR14212531、SRR14212536）文库。同一项目还提供了来自群体 16A23b 的一个肠道样本（SRR14212499），其余一份测序数据来自第二个实验室（SRR33480224，源自 PRJNA1198669）。
- **方法（Method）**：使用定制程序将发生改变的重叠群与未改变的重叠群进行匹配。根据链特异性读长和开放阅读框确定 mRNA 链方向，预期位于反义链上的改变分子至多占 10%。在原始读长中，通过 24-mer 计数以及在 4 个此类位点中至少有 2 个发生改变的读长来估算 ApU 位点的改变率；此外还通过依据序列某一部分筛选分子并统计其余部分改变数的方式进行测定。对照包括其他腺苷上的 A-to-G 改变、T-to-C 改变以及反义链改变（ApU 转 ApC）。针对肌苷的间接检验比较了改变腺苷位点与基因组鸟苷位点处随机引物延伸（random priming）的频率。基因通过人工目视进行分类。
- **输出（Outputs）**：按侧翼核苷酸类型和剪接连接类型划分的 A-to-G 改变率、每条读长的链方向，以及按基因类别统计的改变拷贝所占比例。

</details>

### 证据 2：测序深度与蛋白质系统发育分析将发生改变的拷贝溯源至单一肠道共生体——一种与 <i>Pyrsonympha</i> 亲缘关系密切的锐滴虫鞭毛虫。

由于来自同一生物体的转录本在丰度上应同步变化，研究通过受影响 mRNA 未改变拷贝在 8 个肠道样本中的测序深度，将其归属至来源生物。在能够以此方式归类的 178 个重叠群中，有 167 个共同追踪至单一生物体；基于 19 个蛋白质构建的系统发育树将该生物体鉴定为一种锐滴虫，与同一肠道中的一种类 <i>Pyrsonympha</i> 鞭毛虫互为姐妹群（图 3a）。在建库或测序过程中引入的改变理应同等影响同一文库中的所有生物体，因此随后将该锐滴虫与副基体类（parabasalids，另一类肠道鞭毛虫）以及白蚁进行了比较。在保守基因中，该锐滴虫的 112 个重叠群中有 9 个存在改变拷贝，而 66 个副基体类重叠群和 81 个白蚁重叠群中均未发现改变拷贝（图 3b）。若按该锐滴虫的发生率计算，这些重叠群中本应有约 12 个出现改变拷贝，因此该现象仅局限于该锐滴虫，排除了技术假象的可能。

![柱状图与双枝系统发育树显示，178 个受影响重叠群中有 167 个追踪至同一锐滴虫（类 Pyrsonympha 鞭毛虫的姐妹群），且在保守基因中该锐滴虫 112 个重叠群有 9 个存在改变拷贝，而副基体类（66 个中 0 个）和白蚁（81 个中 0 个）均无改变；若为技术假象，两者合计应出现约 12 个。](figures/ev-owner-chart.svg)

白蚁肠道中发生 A-to-G 改变的 mRNA 拷贝可溯源至单一锐滴虫鞭毛虫。(a) 在依据 8 个肠道样本测序深度归属至生物体的 178 个受影响重叠群（组装转录本）中，有 167 个追踪至该锐滴虫，其为类 <i>Pyrsonympha</i> 鞭毛虫的姐妹群。(b) 在保守基因中，112 个锐滴虫重叠群中有 9 个存在改变拷贝，而在同一文库的两个对照——副基体类（其他肠道鞭毛虫）和白蚁中均为 0 个。虚线柱表示若技术假象以锐滴虫的同等速率影响两个对照，二者合计预期出现的约 12 个此类重叠群。

> **局限性与注意事项（Limitations）**：这些发生改变的拷贝也有可能属于某一姐妹谱系，或少数被共生体或病毒感染的细胞。此外，涵盖已知编辑酶家族 <sup>[[2]](#ref-2),[[10]](#ref-10),[[11]](#ref-11)</sup> 的搜索未发现令人信服的候选酶。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Pyrsonympha</i> 单细胞；白蚁肠道 RNA-seq
- **输入（Inputs）**：测序深度数据来自 8 个肠道样本，系统发育树基于 19 个蛋白质的 2,251 列序列比对构建。3 份单细胞测序数据（SRR37537400、SRR37537401、SRR37537402）提供了 <i>Pyrsonympha</i> 序列，1 份肠道文库提供了保守基因重叠群。候选酶搜索覆盖了 12 份测序数据中的 457 个脱氨酶样和聚合酶样重叠群，纳入考察的家族包括 ADAR、TadA、DYW 和 OLD。在包含 3 个受影响群体在内的 69 份 RNA 测序数据中检视了该锐滴虫的 TAD2。
- **方法（Method）**：将在不同肠道样本中测序深度协同变化的重叠群归属于同一生物体。系统发育树采用 FastTree（LG+G 模型）构建，同时还将其核糖体蛋白与 <i>Pyrsonympha</i> 细胞的核糖体蛋白进行了比较。对每个候选酶针对 Pfam 家族进行打分，并比较其在受影响肠道与未受影响肠道中的测序深度。
- **输出（Outputs）**：每个重叠群的生物来源、该锐滴虫在系统发育树中的位置、各生物体中存在改变拷贝的重叠群数量，以及每个候选酶的 Pfam 得分和测序深度。

</details>

### 证据 3：更广泛的 RNA-seq 调查仅在部分解剖获得的 <i>R. flavipes</i> 肠道中发现改变拷贝，而在整只白蚁样本中未见检出。

为衡量该改变分布的广泛程度，研究在原始 RNA-seq 读长中检索了该锐滴虫 mRNA 的短序列窗口，包括未改变形式以及所有后接尿苷的腺苷（ApU 位点）均发生改变的形式。在受影响强烈的主群体的一个肠道样本中，约 2% 的匹配读长发生了改变（针对因存在改变拷贝而选出的基因；在未筛选的 mRNA 中低于 1%），而来自另外两个群体的肠道样本仅受到微弱影响（图 4a）。对另外 212 份包含至少 20,000 条锐滴虫标记读长的测序数据进行更广泛筛查，未发现第二个受强烈影响的群体。若该改变普遍存在，其也应出现在第三个实验室测序的整只白蚁样本中，但这些样本中全部 73,893 对匹配读长（跨重叠群汇总）均未发生改变（图 4a）。肠道样本与整只白蚁之间的这种差异可能是解剖操作所致，然而另外 4 份解剖肠道样本几乎不存在此类改变。由于检索完全改变的窗口很少能检出部分改变，因此还在这 4 份肠道样本中检索了任意两个 ApU 位点发生改变的情况。对这些读长进行抽样仅发现 1 个发生改变的分子，而按微弱受影响肠道中的发生率计算，预期应有 17 个（图 4b）。因此，仅靠解剖操作本身并不足以引发这一改变。

![柱状图显示主群体两份解剖肠道样本中每 100 条未改变锐滴虫读长对应 2.4 和 3.4 条改变读长，另两个群体肠道样本分别为 0.08 和 0.02，整只白蚁样本中 73,893 条读长为 0；此外，另外 4 份解剖肠道样本仅检出 1 个改变分子，而按微弱受影响肠道发生率预期为 17 个。](figures/ev-survey-chart.svg)

具有 A-to-G 改变的锐滴虫 mRNA 仅在部分解剖的 <i>Reticulitermes flavipes</i> 肠道中被发现。(a) 柱状图展示了选定基因窗口内所有 ApU 位点（后接尿苷的腺苷）均发生改变的读长数（以每 100 条未改变读长计）。主群体的两份肠道样本分别为 2.4（2,473 条改变 vs. 103,858 条未改变）和 3.4（1,317 vs. 38,288），而两份受微弱影响的肠道样本分别为 0.08（8 vs. 9,750）和 0.02（6 vs. 29,811）。来自其他群体的整只白蚁样本中未检出任何改变读长。(b) 来自另外 4 份肠道样本的抽样读长中仅包含 1 个在任意两个 ApU 位点发生改变的分子，而按受微弱影响肠道中的发生率预期为 17 个。

> **局限性与注意事项（Limitations）**：由于所有明确阳性样本均为解剖获得的肠道，样本处理过程或垂死细胞仍可能解释这一改变。直接置于裂解缓冲液中的肠道样本未发现此类改变，但它们来自其他群体，从而使样本处理方式与群体差异两个因素相互混杂。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：白蚁肠道 RNA-seq；第二实验室肠道 RNA；整只白蚁 RNA
- **输入（Inputs）**：解剖肠道的 RNA-seq 数据来自项目 PRJNA715376（其中包括 SRR14212495、SRR14212494、SRR14212503 和 SRR14212514）。第二个实验室的数据来自肠道（SRR33480224，源自 PRJNA1198669）和虫体（SRR33480226）样本，第三个实验室的数据为 9 份整只白蚁测序数据（PRJNA379073；共 87 Gb，包括 SRR5341585 和 SRR5341591）。此外还单独检索了 9 份直接置于裂解缓冲液中的肠道混合样本（PRJNA275308）以及另一白蚁物种 <i>R. flaviceps</i> 的总 RNA（SRR39848368）。更广泛的无参考序列筛查共覆盖 1,104 份白蚁、木蟑螂和鞭毛虫测序数据，其中包括上述另外 212 份含至少 20,000 条锐滴虫标记读长的数据（其中 42 份标注为肠道样本）。
- **方法（Method）**：在首次检索中，从 297 个未改变的主群体重叠群（SRR14212488）中提取了 3,356 个窗口，并由定制程序统计分别以未改变形式或完全改变形式匹配各窗口的读长数。针对任意两个 ApU 位点发生改变的检索采用 22 个核苷酸长度的窗口，并取每份测序数据的 1.4 Gb 进行分析，其预期计数根据群体 16A23b 的发生率计算。测序数据需至少包含 5,000 条未改变读长方可用于评估。对于整只白蚁样本，预先设定了判定阈值：支持广泛存在的阈值为在 5 个或更多重叠群上至少检出 10 条改变读长，反对广泛存在的阈值为在 20,000 条或更多未改变读长中未检出改变读长。窗口的选择属于探索性设计。
- **输出（Outputs）**：每次检索下每份测序数据中的改变读长数与未改变读长数。

</details>

### 证据 4：来自其他群体的肠道 DNA 测序读长与该锐滴虫未改变的 mRNA 匹配，而不匹配发生改变的拷贝。

为检验这些发生改变的拷贝是否转录自发生突变的假基因，研究在 5 份 <i>R. flavipes</i> 肠道 DNA 测序数据中检索了受影响 mRNA 的短窗口（分别包含和不包含其 A-to-G 改变）。在排除可能的细菌序列和一处富含 GC 的重复序列后，共有 821 条读长匹配这些窗口，且全部为未改变序列。相比之下，如果改变拷贝在这些 DNA 中的常见程度与受强烈影响的主群体 RNA 中相当（0.8–3.0%，取决于所统计的 mRNA），则预期应出现约 7–25 条改变读长。DNA 互补链的脱氨作用则会留下另一种痕迹，即将 ApT（ApU 在 DNA 中的形式）转变为 ApC，但测序读长中同样未包含此类改变。就所采样的群体而言，这两项结果均不支持改变拷贝源于基因组 DNA。

> **局限性与注意事项（Limitations）**：主群体中的锐滴虫仍有可能在其尚未被测序的基因组中携带这些改变拷贝。该检验的统计功效有限：预期出现的改变读长本就很少，而且其他群体甚至在其 RNA 中也大多缺乏这一改变。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：白蚁肠道 DNA；白蚁肠道 RNA-seq
- **输入（Inputs）**：5 份肠道 DNA 测序数据（SRR8296335 以及 SRR8296337 至 SRR8296340，源自 PRJNA509211）总计包含 6,800 万对读长。另外两份 DNA 测序数据（SRR29409602 以及 SRR32843504 的四分之一）被单独检索。5,301 个查询窗口的长度为 31 个核苷酸，平均含有 4 个 ApU 位点。主群体的 RNA 数据来自 SRR14212488 和 SRR14212501。
- **方法（Method）**：使用定制程序统计分别以未改变形式、改变形式或反义链（ApT 转 ApC）形式匹配各窗口的原始读长数，同时允许其他腺苷位点为 A 或 G。预期计数基于 RNA 中改变读长的占比计算，分别依据 DNA 中检出的 310 个窗口（3.0%）或未筛选 mRNA（0.8–1%）得出。预先设定了排除基因组起源的标准：要求至少有 20 条未改变读长覆盖至少 10 个基因，且改变读长既不得超过未改变读长的 1%，也不得超过反义链改变读长数。富含 GC 的重复序列及 9 个可能来源于细菌的窗口是在事后（post hoc）排除的。
- **输出（Outputs）**：每个窗口中未改变、改变以及反义链改变的 DNA 读长数，以及改变读长的预期数量。

</details>

## 潜在后续研究方向

*如果一种 ApU 选择性脱氨酶编辑锐滴虫的 mRNA 并抹除其起始密码子……*

1. **ApU 编辑是否通过抹除起始密码子来帮助锐滴虫抵御 RNA 病毒？** 细胞或许无需区分病毒 RNA 与自身 RNA 即可对抗病毒：锐滴虫可以通过自身 DNA 重新替换被编辑的 mRNA，而遭到编辑的病毒 RNA 基因组则会永久丧失其起始密码子。序列特异性防御机制能够留下痕迹：<i>Escherichia coli</i> 的 RNA 噬菌体低频率使用其核酸酶 MazF 的切割位点 <sup>[[12]](#ref-12)</sup>，且许多人类病毒也低频率使用 APOBEC3 脱氨酶偏好的基序 <sup>[[13]](#ref-13)</sup>。如果能够发现回避 ApU（甚至在起始密码子处回避）的锐滴虫病毒，将有望证实这种编辑属于一种免疫防御机制。
2. **该脱氨酶是否也会编辑起始 tRNA，从而使 ACG 成为偏好的起始密码子？** 单一的起始 tRNA 决定了翻译在何处启动，因此对其编辑可能会改变细胞合成的蛋白质种类。该起始 tRNA 的 CAU 反密码子中含有 ApU，一旦被编辑，将发挥 CGU 的功能并与不含 ApU 的 ACG 密码子配对。在真菌 <i>Fusarium graminearum</i> 中，反密码子编辑酶同样能够编辑 mRNA <sup>[[14]](#ref-14)</sup>；而在 <i>Escherichia coli</i> 中，反密码子被改造的起始 tRNA 可以在相匹配的密码子处启动翻译 <sup>[[15]](#ref-15)</sup>。若发现仍携带有氨基酸的已编辑起始 tRNA，则可表明该编辑过程是在重定向翻译，而非终止翻译。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Feng et al. 2024, Nature Communications. “Unveiling the A-to-I mRNA editing machinery and its regulation and evolution in fungi.” In *Fusarium graminearum*, FgTad2-FgTad3 performed transcriptome-wide A-to-I mRNA editing requiring the sexual-stage partner Ame1, with tRNA-like base preferences and hairpin-loop enrichment. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11087585/)
2. <a id="ref-2"></a>Elias et al. 2025, Nucleic Acids Research. “A-to-I mRNA editing recodes hundreds of genes in dozens of species and produces endogenous protein isoforms in bacteria.” Across 64 gammaproteobacterial species, TadA-dependent A-to-I mRNA edits were enriched in a UACG motif within a conserved YUACGAA stem-loop context, confirmed by mutating TadA in *Acinetobacter baylyi*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12255301/)
3. <a id="ref-3"></a>Porath et al. 2017, Genome Biology. “Massive A-to-I RNA editing is common across the Metazoa and correlates with dsRNA abundance.” Screening RNA-seq from 19 animals found abundant repeat-associated hyper-editing, universal upstream G depletion, and downstream G preference in mammals/reptiles versus A in amphibians/invertebrates. [Link](https://doi.org/10.1186/s13059-017-1315-y)
4. <a id="ref-4"></a>Liu et al. 2016, Genome Research. “Genome-wide A-to-I RNA editing in fungi independent of ADAR enzymes.” Profiling perithecium-specific A-to-I editing in *Fusarium graminearum* found +1 preference A≈G>U>C, contrasting with human ADAR (G>C≈A>U) and ADARB1 (G>C>U≈A) +1 preferences. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4817773/)
5. <a id="ref-5"></a>Lehmann & Bass 2000, Biochemistry. “Double-Stranded RNA Adenosine Deaminases ADAR1 and ADAR2 Have Overlapping Specificities.” In vitro, ADAR2, unlike ADAR1, showed a 3′ neighbor preference (U = G > C = A) and favored the triplets UAU, AAG, UAG, and AAU. [Link](https://doi.org/10.1021/bi001383g)
6. <a id="ref-6"></a>Feng et al. 2022, mBio. “Uncovering Cis-Regulatory Elements Important for A-to-I RNA Editing in *Fusarium graminearum*.” In *Fusarium graminearum*, primary sequence influenced A-to-I editing more than secondary structure did, and changing G to U at the −1 position raised editing of one site from 40% to 98%. [Link](https://doi.org/10.1128/mbio.01872-22)
7. <a id="ref-7"></a>Rosani et al. 2019, BMC Evolutionary Biology. “A-to-I editing of Malacoherpesviridae RNAs supports the antiviral role of ADAR1 in mollusks.” In herpesvirus-infected Pacific oysters and abalones, viral RNAs showed extensive low-frequency A-to-I hyper-editing favoring adenosines with 5′ T, A, or C over G, with no strong 3′ preference. [Link](https://doi.org/10.1186/s12862-019-1472-6)
8. <a id="ref-8"></a>Ogata et al. 2026, Scientific Reports. “A-to-I RNA editing remodels 5′-UTR initiation codons to tune translational output.” In vitro, site-directed A-to-I editing of a reporter’s AUG start codon to IUG, at 81.6% efficiency, lowered luminescence by about 80%. [Link](https://doi.org/10.1038/s41598-026-57909-0)
9. <a id="ref-9"></a>Pham et al. 2019, Nucleic Acids Research. “AID–RNA polymerase II transcription-dependent deamination of IgV DNA.” In vitro, AID deaminated both DNA strands at similar frequencies during transcription by human RNA polymerase II, but almost only the non-transcribed strand during transcription by phage T7 RNA polymerase. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6846656/)
10. <a id="ref-10"></a>Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” In *Diplonema papillatum*, silencing the single PPR-DYW protein PPRD1 or its partner DAPX1 reduced C-to-U and A-to-I mitochondrial editing at 110 sites; site specificity by sub-stoichiometric partners remained a model. [Link](https://doi.org/10.64898/2026.09.04.749523)
11. <a id="ref-11"></a>Honda et al. 2025, Cell Host & Microbe. “RNA editing of genomic neighbors controls antiviral response in fungi.” In *Neurospora crassa*, OTT_1508-like deaminases (OLD) edit A to I in mRNAs of the neighboring *zao* transcription-factor genes during antiviral defense, favoring hairpin loops and a preceding uridine. [Link](https://doi.org/10.1016/j.chom.2025.02.016)
12. <a id="ref-12"></a>Nikolic et al. 2025, Biology Letters. “A bacterial toxin–antitoxin system as a native defence element against RNA phages.” In *Escherichia coli*, native *mazEF* moderately reduced susceptibility to two RNA phages, and the MazF cleavage site was underrepresented in the genomes of RNA phages infecting this species. [Link](https://doi.org/10.1098/rsbl.2025.0080)
13. <a id="ref-13"></a>Poulain et al. 2020, PLoS Pathogens. “Footprint of the host restriction factors APOBEC3 on the genome of human viruses.” Depletion of APOBEC3-favored motifs among 33,400 human virus genomes indicated selection by these cytidine deaminases on at least 22% of annotated human viral species. [Link](https://doi.org/10.1371/journal.ppat.1008718)
14. <a id="ref-14"></a>Wang et al. 2024, PLoS Pathogens. “Functions and mechanisms of A-to-I RNA editing in filamentous ascomycetes.” In *Fusarium graminearum*, FgTad2 and FgTad3 edited adenosine 34 of tRNA anticodons during vegetative growth and mediated mRNA editing during sexual reproduction. [Link](https://doi.org/10.1371/journal.ppat.1012238)
15. <a id="ref-15"></a>Chattapadhyay et al. 1990, Biochemistry. “Initiation of in vivo protein synthesis with non-methionine amino acids.” In *Escherichia coli*, initiator tRNAs with the anticodon changed from CAU to GAC or GAA carried valine or phenylalanine and initiated protein synthesis at the complementary codons. [Link](https://doi.org/10.1021/bi00470a001)

## 公开数据来源与 Accession

### 白蚁肠道 RNA-seq

来自群体 16A21、16A23b 及其他群体的 <i>Reticulitermes flavipes</i> 解剖肠道 RNA，包括对照肠道以及去除或重新定植肠道菌群的肠道

**公开 Accession（共 12 条）**：[`PRJNA715376`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA715376) · [`SRR14212488`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212488) · [`SRR14212501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212501) · [`SRR14212531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212531) · [`SRR14212536`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212536) · [`SRR14212499`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212499) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PRJNA715376`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA715376) · [`SRR14212488`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212488) · [`SRR14212501`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212501) · [`SRR14212531`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212531) · [`SRR14212536`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212536) · [`SRR14212499`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212499) · [`SRR14212494`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212494) · [`SRR14212495`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212495) · [`SRR14212503`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212503) · [`SRR14212514`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212514) · [`SRR14212511`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212511) · [`SRR14212504`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212504)

</details>

### 第二实验室肠道 RNA

来自第二个实验室的 <i>R. flavipes</i> 肠道 RNA，NovaSeq 平台测序，poly(A)+

**公开 Accession**：[`PRJNA1198669`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1198669) · [`SRR33480224`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33480224)

### 整只白蚁 RNA

来自三个种群的 <i>R. flavipes</i> 整只虫体 RNA，未经解剖

**公开 Accession**：[`PRJNA379073`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA379073) · [`SRR5341585`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5341585) · [`SRR5341591`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5341591)

### 白蚁肠道 DNA

来自其他群体的 <i>R. flavipes</i> 肠道原始 DNA 测序读长

**公开 Accession**：[`PRJNA509211`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA509211) · [`SRR8296335`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296335) · [`SRR8296337`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296337) · [`SRR8296338`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296338) · [`SRR8296339`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296339) · [`SRR8296340`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296340)

### <i>Pyrsonympha</i> 单细胞

用于确定受影响锐滴虫系统发育位置的 <i>Pyrsonympha</i> 锐滴虫单细胞转录组

**公开 Accession**：[`SRR37537400`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37537400) · [`SRR37537401`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37537401) · [`SRR37537402`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37537402)

## 相关猜想推荐

- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#40 — 海洋浮游生物中绿藻内共生体 mRNA 的 RNA 编辑或将大量富含终止密码子的转录本转化为蛋白质编码 mRNA](../../04-central-dogma/c040/README.zh.md)** ([English](../../04-central-dogma/c040/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#250 — 簇虫目放射虫可能利用阅读框靶向遗传的提前终止密码子以进行 RNA 编辑](../../03-splicing/c250/README.zh.md)** ([English](../../03-splicing/c250/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#308 — 部分海洋沉积物微生物 RNA 可能在胞苷和腺苷位点均发生了高密度脱氨](../../03-splicing/c308/README.zh.md)** ([English](../../03-splicing/c308/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 34.3 KB | `e1d8293bcae27da0…` |
| [`figures/ev-editing-chart.svg`](./figures/ev-editing-chart.svg) | 证据/实验配图 | 19.4 KB | `c087fdf6a2dd0140…` |
| [`figures/ev-owner-chart.svg`](./figures/ev-owner-chart.svg) | 证据/实验配图 | 58.3 KB | `e241733df0d2fd54…` |
| [`figures/ev-survey-chart.svg`](./figures/ev-survey-chart.svg) | 证据/实验配图 | 48.3 KB | `ea37fd79bb1b40fc…` |
| [`share.png`](./share.png) | 分享预览卡 | 42.7 KB | `665a83a8dd5786ef…` |

</details>

## 学术引用格式

Claude (2026). *In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/148

```bibtex
@misc{cc_148_2026,
  author = {Claude},
  title = {{In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/148}
}
```
