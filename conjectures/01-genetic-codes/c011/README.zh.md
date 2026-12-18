[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/11)

# 猜想 #11：部分携带预测防御基因盒的 <i>Bacteroides</i> 属细菌在 RGATCY 位点可能存在一种未知的 DNA 修饰

<sub>英文原题：Some *Bacteroides* with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites</sub>

> **<i>Bacteroides</i> 中的 DNA 修饰** — 继腺嘌呤和胞嘧啶之后，鸟嘌呤或许也将成为细菌所甲基化的 DNA 碱基之一。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#11`（`c011`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-12`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | DNA 修饰, DNA/RNA 结合, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, DNA 测序读段, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 6 个数据来源（18 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · DNA-binding and RNA-binding proteins · Modified bases · Antiviral defense · Microbiology · PacBio HiFi · defense systems · Bacteroides gut and termite bacteria; side evidence from a Staphylococcus phage</sub>

## 成立意义

许多细菌防御系统会在特定序列处修饰 DNA，通常是通过甲基化腺嘌呤或胞嘧啶来实现。如果该猜想成立，那么部分携带预测防御基因盒的 <i>Bacteroides</i> 属细菌，其 DNA 上可能带有一种化学结构尚不明确的修饰。该基因盒编码的一种蛋白与 Trm1 存在远缘相似性——Trm1 是一种可甲基化 tRNA 中鸟嘌呤的酶，因而该蛋白也可能在 DNA 中发挥相同作用。如此一来，鸟嘌呤也将跻身细菌用于标记自身基因组的甲基化碱基之列。

## 摘要

除甲基化的腺嘌呤和胞嘧啶外 <sup>[[1]](#ref-1)</sup>，微生物 DNA 中还可含有修饰的鸟嘌呤，例如 7-脱氮鸟嘌呤衍生物 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，以及在一种噬菌体中发现的 N7-甲基鸟嘌呤 <sup>[[4]](#ref-4)</sup>。即使在修饰的化学结构尚未阐明之前，它也可能因在特定基序处诱发测序错误而显现出来。如今，来自部分携带预测防御基因盒的 <i>Bacteroides</i> 属细菌的 PacBio HiFi 测序读长（reads）即显示出此类错误，表现为 RGATCY（R 代表嘌呤；Y 代表嘧啶）基序中的单个 G 或 C 发生缺失。在 <i>B. reticulotermitis</i> 模式菌株中，此类缺失影响了 2.55% 的该基序测序拷贝，而在十株不携带该基因盒的近缘菌株中，该比例仅为 0.10–0.23%。在携带该基因盒的 <i>B. fragilis</i> 分离株中，纳米孔（nanopore）测序错误也在某些位点集中出现在该基序的 G 附近，且可遗传突变亦在同一碱基对处累积。因此，部分携带该基因盒的 <i>Bacteroides</i> 菌株的 RGATCY 位点可能存在一种未知修饰，且该修饰可能由基因盒编码的 Trm1 样蛋白催化添加（图 1a）。

## 概览主图

![典型细菌甲基化 A 或 C 并产生完整测序读长，而在部分 Bacteroides 中，基因盒编码的 Trm1 样蛋白可能在 RGATCY 的 G 上或其旁侧添加一种未知修饰，导致少数读长丢失一个 G 或 C；下方柱状图显示携带该基因盒时该基序 G:C 碱基对处的测序错误和突变数量均高于未携带该基因盒的情况。](figure.svg)

部分携带预测防御基因盒的 <i>Bacteroides</i> 属细菌在 RGATCY 位点（R = A/G，Y = C/T）可能存在一种未知的 DNA 修饰。(a) 典型的腺嘌呤或胞嘧啶甲基化几乎不引起 PacBio HiFi 测序错误，而推测的修饰会导致少数读长出现 G 或 C 缺失。一个与可甲基化 tRNA 鸟嘌呤的 Trm1 存在远缘相似性的基因盒蛋白，可能在 G 上或其旁侧引入这种推测的修饰。实线表示观测结果，虚线表示推测机制。基因和读长为示意图。(b) 在 HiFi 读长中，上述缺失影响了携带该基因盒的 <i>B. reticulotermitis</i> 中 2.55% 的 RGATCY 测序拷贝，以及一个同样携带该基因盒的 <i>B. fragilis</i> 群基因组中 1.39% 的拷贝，而在十株未携带该基因盒的近缘菌株中该比例仅为 0.10–0.23%（柱状图显示最大值）。(c) 在 <i>B. fragilis</i> 中，20 株携带该基因盒的分离株在基序的 G:C 碱基对处获得了 122 个分离株特异性 G-to-T 突变，而预期值仅为 0.6 个；相比之下，17 株未携带该基因盒的分离株仅获得了 18 个此类突变，而预期值为 2.3 个。

## 计算证据

### 证据 1：PacBio HiFi 读长在四种携带该基因盒的 <i>Bacteroides</i> 菌株的 AGATCT（RGATCY 的一种形式）位点显示出缺失错误，但在近缘未携带株中几乎从未出现。

由于 DNA 修饰可引发测序错误，本研究对读长每次通过（pass）RGATCY 位点时是否发生单个 G 或 C 缺失进行了统计评分（图 2a）。在 <i>B. reticulotermitis</i> 模式菌株中，2.55% 的通过事件发生了缺失；在第二个携带株——一个来自粪便样本的 <i>B. fragilis</i> 群基因组中，这一比例为 1.39%（图 1b）。十株近缘未携带株的背景缺失率为 0.10–0.23%，且该背景错误在 AGATCT（一种不含易出错的 GG 或 CC 连续碱基的 RGATCY 形式）处几乎完全消失。在该六聚体基序处，上述十株未携带株在 81,313 次通过中未发生任何缺失，第十一株未携带株在 16,952 次通过中仅发生 2 次（另外 13 次未携带株测序运行在 497,930 次通过中发生 43 次）。相比之下，包括该模式菌株和 <i>B. fragilis</i> 群基因组在内的四株携带株在通过 AGATCT 时有 0.52–3.13% 出现了缺失（图 2b）。这种差异似乎并非由序列上下文引起，因为在同一物种内部比较完全相同的位点时，该差异依然存在。这些缺失也不像是多态性变异，因为尽管存在一定程度的位点聚集，它们仍分散在众多位点和不同 DNA 分子上。另一可能性是这些缺失源于已知的甲基化修饰，因为已有报道称 RGATCY 处存在 N6-甲基腺嘌呤 <sup>[[5]](#ref-5)</sup> 和 N4-甲基胞嘧啶 <sup>[[6]](#ref-6)</sup>。然而，在由 Dam 甲基转移酶产生 N6-甲基腺嘌呤的 DNA 中，缺失仅影响了 0.007% 的通过事件。同样，在八株其甲基转移酶（若具有活性）应产生 N4-甲基胞嘧啶的未携带株中，缺失也极为罕见（在 AGATCT 处为 0.009%）。在 <i>Bacteroides</i> 之外的物种检索中，所有八株可进行评分的其他基因盒携带株均出现了超额缺失（五株发生在 AGATCT，三株仅发生在 GGATCC），而同一测序运行中的未携带株重叠群（contigs）在 AGATCT 处的缺失率仅为 0.007%。综合上述结果，携带该基因盒的菌株中可能存在一种未知的修饰。

![在一组丢失单个碱基的 HiFi 读长比对图旁，区间图显示四株携带基因盒的 Bacteroides 在通过 AGATCT 时有 0.52% 至 3.13% 发生 G 或 C 缺失，而十株近缘未携带株中为 0，第十一株未携带株中为 0.012%，八株带有 N4-甲基胞嘧啶相关基因的未携带株中为 0.009%。](figures/ev-loss-chart.svg)

四株携带预测防御基因盒的 <i>Bacteroides</i> 菌株中出现的缺失错误提示存在一种未知的 DNA 修饰。(a) PacBio HiFi 读长可能丢失 AGATCT（RGATCY 的一种形式，其中 R 为嘌呤，Y 为嘧啶）中的 G 或 C。(b) 携带株与两组对照之间发生任一缺失的通过事件（单个读长跨越单个位点）百分比比较。横条范围跨越携带株的 0.52–3.13% 区间。近缘未携带株缺乏该基因盒，甲基化对照包含八株其甲基转移酶若具活性则会生成 N4-甲基胞嘧啶的未携带株。

> **局限性与注意事项（Limitations）**：这些缺失可能反映的是测序运行质量或 DNA 制备过程，而非某种修饰。在所有 RGATCY 位点上与粪便样本未携带株的比较尚无定论，因为四株未携带株中有三株超出了预期的背景缺失率。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JCM HiFi 分离株读长；粪便 HiFi 宏基因组；GTDB release 232
- **输入（Inputs）**：Revio 分离株读长（PRJDB20694）来自 <i>B. reticulotermitis</i> JCM 10512（DRR723560）以及六株拟杆菌目（Bacteroidales）未携带株（DRR723583、DRR723558、DRR723544、DRR723753、DRR723733、DRR723604）。Sequel II 粪便宏基因组（PRJNA1052403）在单次测序运行中包含 <i>B. fragilis</i> 群携带株和两株未携带株（SRR27281043，为另一项目中 SRR13392931 的二次提交数据），并包含该携带株所属物种的两株未携带株（SRR27281028、SRR27281026）。另行统计时使用了另外两株同样来自粪便的 <i>B. fragilis</i> 携带株（SRR27281024、SRR15489009）、一株 <i>B. fragilis</i> 未携带株（SRR27281039）、八个带有 N4-甲基胞嘧啶相关基因的基因组，以及海绵样本的天然文库（ERR12303947）和扩增文库（ERR14749985）。物种命名遵循 GTDB release 232。
- **方法（Method）**：使用自定义程序根据唯一侧翼序列定位每个位点，并相对于多数读长序列判定单核苷酸缺失。宏基因组位点需至少具备五次通过且与参考序列一致方计入统计，对于 <i>B. fragilis</i> 群携带株则按五分之一抽样使用读长。对照包括同一基因组中的 RGTACY 和 YGATCR 基序、无参考序列计数以及模拟缺失。针对模式菌株（至少占通过事件的 1%，尽管此前对读长错误的筛查已显示该菌株为 2.5–3.7%）、<i>B. fragilis</i> 群携带株（至少 0.3%）及其对照，均事先设定了 RGATCY 阈值。在 AGATCT 处的比较属于探索性分析。
- **输出（Outputs）**：记录了两株携带株和十株未携带株在 RGATCY、AGATCT 及对照基序处的缺失率，包括相同位点比较以及按读长和位点分布的离散度。同时记录了其余基因组在 AGATCT 处的缺失率。

</details>

### 证据 2：基因比较将两个 <i>Bacteroides</i> 基因组中的缺失错误与该基因盒关联起来，其中的 Trm1 样蛋白是修饰酶的候选蛋白。

修饰酶应当为存在超额 HiFi 缺失错误的基因组所共有，而在无此类错误的近缘基因组中缺失。均存在该错误的 <i>B. reticulotermitis</i> 模式菌株与 <i>B. fragilis</i> 群携带株共享 67 个在两株 <i>Bacteroides</i> 未携带株中均未发现的蛋白。在这 67 个蛋白中，唯一的候选甲基转移酶正是该基因盒的 Trm1 样蛋白，但该列表同时还包含其他基因盒蛋白，例如一种 HerA 样 ATPase，因此无法据此单独锁定某一个基因。直接指向 Trm1 样基因本身的证据来自其他微生物。来自同一样本海绵的十株近缘菌株拥有该基因，但缺乏 <i>herA</i> 及其保守伴侣基因 <i>nurA</i> <sup>[[7]](#ref-7)</sup>，而它们合并后的读长在 GGATCC（RGATCY 的一种形式）处仍存在缺失错误。此外，一种携带该基因的未培养海藻细菌在通过 GGATCC 时有 9.4% 的读长发生缺失，但在通过 AGATCT 时仅为 0.01%，表明其识别基序比 <i>Bacteroides</i> 更窄。不过，该细菌在该基因旁也携带 <i>herA</i> 和 <i>nurA</i> 同源基因，因此它仍是将错误关联到整个基因盒，而非仅关联到 Trm1 样基因。

> **局限性与注意事项（Limitations）**：这些错误也可能是由另一种蛋白引起的，因为目前尚未对 Trm1 样基因进行敲除或异源表达验证。细菌的 Trm1 样蛋白不含有 Pfam 可识别的 Trm1 结构域，因此二者的相似性属于远缘相似。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：JCM HiFi 分离株读长；粪便 HiFi 宏基因组；Bacteroides 参考蛋白质组
- **输入（Inputs）**：蛋白序列来自模式菌株（DRR723560）、<i>B. fragilis</i> 群携带株（SRR27281043）以及未携带株 <i>B. fragilis</i> NCTC 9343 和 <i>B. nordii</i> JCM 12987。读长来自六株未携带分离株、两份不含该基因盒的粪便测序数据（SRR27281028、SRR27281026）、一份含该基因盒的粪便测序数据（SRR27281024）以及海藻细菌（SRR35846948）。检索序列为 23 个 Trm1 样蛋白、4 个基因盒蛋白以及来自 7.8-kb 基因盒重叠群的 15 条 30-mer 序列。
- **方法（Method）**：使用 Pfam 注释结构域，并利用 DIAMOND 和 tblastn 鉴定同源序列，对共有蛋白要求至少 50% 的序列一致性，对 IbrA 要求至少 40%。通过对分离株读长进行翻译搜索，以及在粪便读长中进行精确 30-mer 匹配（以模式菌株读长作为阳性对照），检查未携带株是否含有该基因盒。针对海藻细菌，使用独立程序按每次通过（单个读长跨越单个位点）统计该位点处的任意缺失。
- **输出（Outputs）**：记录了每个基因组的基因盒基因和硫代磷酸化修饰基因情况，并对两株携带株共有的蛋白进行了甲基转移酶结构域筛查。

</details>

### 证据 3：携带该基因盒的 <i>B. fragilis</i> 的纳米孔测序错误集中出现在部分 RGATCY 位点的 G 附近，且可遗传突变在同一碱基对处累积。

HiFi 读长合并了 DNA 双链信息，因而无法显示哪一条链上的核苷酸被修饰，而纳米孔读长则来自单链 DNA。在两侧为 A 或 T 的 RGATCY 位点处，来自携带该基因盒的 <i>B. fragilis</i> 的纳米孔读长在 G 附近出现超额错误，而在 C 处几乎没有或完全没有超额错误。在三次携带株测序运行中，该 G 在每 1,000 条读长中发生 20 次缺失，相比之下，两株未携带株为每 1,000 条读长 3 次，另外两株未携带株为每 1,000 条读长 13 次和 15 次。DNA 修饰还可能通过使其所在碱基对易于发生突变而留下可遗传的印记 <sup>[[8]](#ref-8)</sup>。与这种印记一致的是，20 株携带株分离株的基因组在该基序处获得了 122 个分离株特异性的 G-to-T 替换，而预期值仅为 0.6 个（图 1c）。17 株未携带株中的超额替换则小得多，仅观察到 18 个替换，而预期值为 2.3 个。在另一项独立分析中，全部十个携带 Trm1 样基因的近克隆谱系均达到了该超额突变阈值，而 333 个不携带该基因的谱系中仅有 22 个达到阈值。综上所述，测序读长错误和遗传突变共同支持在携带该基因盒的 <i>B. fragilis</i> 菌株中，G 上或其旁侧存在一种修饰。

> **局限性与注意事项（Limitations）**：该修饰未必位于鸟嘌呤上，因为其他类型的修饰也可能引发类似的错误或突变 <sup>[[8]](#ref-8)</sup>。在更广泛的分离株集合中，G 缺失的超额程度低于预期，且部分未携带株超过了所有携带株。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：纳米孔测序读长；Illumina 短读长；Ion Torrent 读长；PacBio 读长
- **输入（Inputs）**：纳米孔读长来自五株携带株（R9 纳米孔六次测序运行）、三株携带株分离株（R10.4.1 纳米孔）、带有硫代磷酸化修饰的 <i>Salmonella</i>（R9 纳米孔，PRJNA801225），以及用于更广泛比较的 165 株分离株（PRJNA1372458）。替换突变统计涵盖 20 株携带株和 17 株未携带株分离株，并另行统计了来自 343 个近克隆谱系的 2,031 个基因组。短读长来自六株 <i>B. fragilis</i> 携带株和 <i>B. reticulotermitis</i> 模式菌株（Ion Torrent，DRR003174；Illumina，SRR10873106）。PacBio 数据包括一株 <i>B. fragilis</i> 携带株的单次通过（非 HiFi）读长，以及苔藓（ERR16908876）和海绵（ERR15903773）样本的 HiFi 读长。
- **方法（Method）**：使用自定义程序统计各测序平台上该基序处的缺失和错判，并以同一项目中的未携带株作为纳米孔对照。在所有位点上对携带株的九次纳米孔运行进行了计数，其中五次及另一次运行按侧翼序列进行了拆分。在 R10 纳米孔的三次运行中测量了两侧为 A/T 位点处的 G 缺失率。在谱系分析中，比较了基序位点与对照位点之间的 G-to-T 替换。该比较的阈值、两倍 G-to-T 限值以及三倍 G 缺失标准均事先设定，而携带株谱系内部的比较属于探索性分析。
- **输出（Outputs）**：记录了每 1,000 条纳米孔读长中的 G 缺失数以及 G-to-T 替换的观测值与预期值，同时记录了各携带株及各测序平台是否存在信号。

</details>

### 证据 4：均携带 Trm1 样基因的一株 <i>Flagellimonas</i> 菌株和一种噬菌体中的 PacBio 动力学数据显示，聚合酶主要在含 GATC 位点的 G 对侧发生停顿。

修饰的核苷酸可通过使测序聚合酶发生停顿而暴露其所在位置。在与 <i>Bacteroides</i> 同属一个门的基因盒携带菌 <i>Flagellimonas lutaonensis</i> 中，停顿发生在少数 RGATCY 位点，而在其他 GATC 位点则极少发生。大多数 RGATCY 位点的停顿在重复读取同一分子时均会重现（129 次中有 77 次），而对照基序处的停顿则极少重现（132 次中仅有 4 次）。在一种编码 Trm1 样蛋白远缘同源物的 <i>Staphylococcus hyicus</i> 噬菌体中，停顿现象更为普遍。与整合状态的前噬菌体或宿主染色体不同，游离噬菌体 DNA 在绝大多数通过 GATC 的过程中均使聚合酶发生停顿（1,384 次中有 883 次），而在通过其他七种序列时停顿比例仅为 2–5%。在一项覆盖 1,621 份 PacBio 样本的检索中，仅有该噬菌体和 <i>F. lutaonensis</i> 表现出这种主要发生在 G 对侧的停顿模式。在受影响的噬菌体分子上，聚合酶在该位置停留的时间约为平时的 600 倍，其动力学模式不同于 N6-甲基腺嘌呤、N4- 和 5-甲基胞嘧啶、7-脱氮鸟嘌呤以及硫代磷酸化修饰。已发表的文献中最接近的模式是 O6-甲基鸟嘌呤 <sup>[[9]](#ref-9)</sup>，该修饰本应倾向于掺入 T，但测序聚合酶在 95% 的通过事件中掺入了 C。部分纯化聚合酶 <sup>[[10]](#ref-10)</sup>（尽管并非全部 <sup>[[11]](#ref-11)</sup>）在鸟嘌呤的 N2 位（即 Trm1 在 tRNA 中所修饰的原子）发生甲基化时也会掺入 C。综合而言，这些动力学特征与该噬菌体中存在修饰鸟嘌呤相吻合。

> **局限性与注意事项（Limitations）**：其他生物体中的聚合酶停顿现象并不足以证明 <i>Bacteroides</i> 中存在修饰鸟嘌呤。在 G 处的纳米孔测序错误仅影响了少数 <i>S. hyicus</i> 噬菌体分子，且其表现类似于携带 N6-甲基腺嘌呤的菌株。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Staphylococcus hyicus 基因组；Flagellimonas 基因组与读长；PacBio 测序运行数据
- **输入（Inputs）**：PacBio 读长来自 <i>F. lutaonensis</i> CC-HSB-11（SRR1822665；染色体 NZ_CP011071.1）、<i>S. hyicus</i> NCTC10350 及其噬菌体（ERR1140964；染色体 NZ_LS483304.1），以及另一种携带 Trm1 样基因的噬菌体。短读长来自 16 种此类噬菌体，纳米孔读长来自 16 个携带该基因的 <i>S. hyicus</i> 基因组。针对该停顿模式的检索使用了 1,621 份 PacBio 样本的单次通过（非 HiFi）读长。
- **方法（Method）**：使用自定义程序统计含 GATC 六聚体及对照序列处每次通过（单个读长跨越单个位点）的停顿次数。根据 384 个受影响噬菌体分子的聚合酶动力学计时，以及 <i>F. lutaonensis</i> 中在其他通过事件中发生停顿的位点，确定了停顿在基序内的具体位置。在 <i>F. lutaonensis</i> 中，按分子和位点统计了单次停顿后的复发率，以 YGATCR 作为对照基序，并将十倍以上延长等待时间的频率设为事先指定的指标。
- **输出（Outputs）**：记录了两个基因组中发生停顿的通过比例及停顿位置。同时记录了噬菌体的停顿持续时间，以及 <i>F. lutaonensis</i> 的停顿复发率和十倍延长等待时间指标。

</details>

## 潜在后续研究方向

<i>若部分携带预测防御基因盒的 Bacteroides 在 RGATCY 位点带有一种未知的 DNA 标记……</i>

1. **零散分布的标记是否通过抑制沿 DNA 移动的核酸酶来保护整条染色体？** 经典限制性修饰系统几乎会标记每一个靶位点，因此稀疏的标记意味着存在另一种识别“自我”的机制。在一株 <i>Escherichia coli</i> 菌株中，细菌的 Dnd 标记模块仅修饰其 12% 的位点 <sup>[[12]](#ref-12)</sup>，而通常独立存在的 Dnd 限制模块与该基因盒一样，也可包含一个 HerA/FtsK 型 ATPase <sup>[[13]](#ref-13)</sup>。如果该基因盒的 ATPase 驱动核酸酶沿 DNA 移动，那么即便是 <i>Flagellimonas</i> 中看似稀疏的标记也可能起到抑制该核酸酶的作用，正如 Chi 序列在 <i>Bacillus subtilis</i> 中抑制修复核酸酶那样 <sup>[[14]](#ref-14)</sup>。对这一问题的解答有望揭示单个标记如何保护大量未被标记的位点。
2. **基因盒携带菌是否需要损伤跨过聚合酶来复制自身被标记的 DNA？** 若一种保护性标记表现得像 DNA 损伤，将会迫使细菌在防御与复制之间做出权衡。<i>Flagellimonas</i> DNA 中的 RGATCY 位点就暗示了这种代价，因为它们有时会使测序聚合酶发生停顿。<i>Escherichia coli</i> 的一种聚合酶可以顺利通过鸟嘌呤氨基上的单个甲基修饰 <sup>[[15]](#ref-15)</sup>，但如果 Trm1 样蛋白像古菌 Trm1 在 tRNA 中那样添加两个甲基 <sup>[[16]](#ref-16)</sup>，那么携带菌株就可能需要 DinB——一种在 <i>E. coli</i> 中能够越过该基团上较大损伤进行复制的聚合酶 <sup>[[17]](#ref-17)</sup>。这种依赖性或许能够证明，损伤耐受能力塑造了细菌所采用的修饰标记类型。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Blow et al. 2016, PLoS Genetics. “The Epigenomic Landscape of Prokaryotes.” Across 230 bacterial and archaeal methylomes, 858 methylated motifs were found, with modifications typed as m6A (75%), m4C (20%), or m5C (5%). [Link](https://doi.org/10.1371/journal.pgen.1005854)
2. <a id="ref-2"></a>Thiaville et al. 2016, Proceedings of the National Academy of Sciences. “Novel genomic island modifies DNA with 7-deazaguanine derivatives.” 7-deazaguanine derivatives were detected in DNA of *Salmonella enterica* Montevideo and other bacteria carrying the *dpd* genomic island, apparently serving restriction-modification. [Link](https://doi.org/10.1073/pnas.1518570113)
3. <a id="ref-3"></a>Hutinet et al. 2019, Nature Communications. “7-Deazaguanine modifications protect phage DNA from host restriction systems.” Phage genomes carried dPreQ0, dPreQ1, dADG, or dG+ replacing up to about 32% of guanines, and DpdA-dependent modification protected phage DNA from restriction enzymes. [Link](https://doi.org/10.1038/s41467-019-13384-y)
4. <a id="ref-4"></a>Weigele and Raleigh 2016, Chemical Reviews. “Biosynthesis and Function of Modified Bases in Bacteria and Their Viruses.” This review covers *Shigella* phage DDVI, whose DNA carries 7-methylguanine written by a phage-induced methylase (Nikolskaya et al. 1976, 1979). [Link](https://doi.org/10.1021/acs.chemrev.6b00114)
5. <a id="ref-5"></a>Tisza et al. 2023, Nature Communications. “Roving methyltransferases generate a mosaic epigenetic landscape and influence evolution in *Bacteroides fragilis* group.” Native and amplified nanopore reads gave methylation motifs for 268 isolates of the *B. fragilis* group, including RGATCY, typed as 6mA in *B. fragilis*. [Link](https://doi.org/10.1038/s41467-023-39892-6)
6. <a id="ref-6"></a>Ding et al. 2023, Nucleic Acids Research. “PacBio sequencing of human fecal samples uncovers the DNA methylation landscape of 22 673 gut phages.” PacBio sequencing of 22 673 gut phage genomes called RGATCY (n=2676) the second most frequent 4mC motif, after GCAACT. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10711547/)
7. <a id="ref-7"></a>Iyer et al. 2004, Nucleic Acids Research. “Comparative genomics of the FtsK-HerA superfamily of pumping ATPases: implications for the origins of chromosome segregation, cell division and viral capsid packaging.” Genomic context analysis predicted a distinct NurA-superfamily nuclease as the likely endonuclease of a novel restriction-modification system, and *herA* formed a conserved operon with *nurA*. [Link](https://doi.org/10.1093/nar/gkh828)
8. <a id="ref-8"></a>Cherry 2021, mBio. “Extreme C-to-A Hypermutation at a Site of Cytosine-N4 Methylation.” A *Salmonella* restriction-modification system with a cytosine-N4 methyltransferase raised C-to-A mutation (G-to-T on the other strand) about 500-fold at its methylated cytosine, whereas two other *Salmonella* N4 methyltransferases had no such dramatic effect. [Link](https://doi.org/10.1128/mBio.00172-21)
9. <a id="ref-9"></a>Clark et al. 2011, Genome Integrity. “Direct Detection and Sequencing of Damaged DNA Bases.” O6-methylguanine gave a very strong kinetic signal in single-molecule real-time sequencing. [Link](https://doi.org/10.1186/2041-9414-2-10)
10. <a id="ref-10"></a>Choi and Guengerich 2004, Journal of Biological Chemistry. “Analysis of the Effect of Bulk at N2-Alkylguanine DNA Adducts on Catalytic Efficiency and Fidelity of the Processive DNA Polymerases Bacteriophage T7 Exonuclease- and HIV-1 Reverse Transcriptase.” N2-methylguanine lowered the efficiency of dCTP incorporation about 1,000-fold but was bypassed, whereas larger N2 groups blocked the polymerases. [Link](https://pubmed.ncbi.nlm.nih.gov/14985330/)
11. <a id="ref-11"></a>Lim et al. 2012, Chemical Research in Toxicology. “Effects of N2-Alkylguanine, O6-Alkylguanine, and Abasic Lesions on DNA Binding and Bypass Synthesis by the Euryarchaeal B-Family DNA Polymerase Vent (exo–).” Opposite N2-methylguanine, the archaeal B-family polymerase Vent (exo−) inserted G about 3-fold more efficiently than C, whereas Dpo4 favored C. [Link](https://doi.org/10.1021/tx300168p)
12. <a id="ref-12"></a>Cao et al. 2014, Nature Communications. “Genomic mapping of phosphorothioates reveals partial modification of short consensus sequences.” In *Escherichia coli* B7A, the Dnd restriction-modification system placed its phosphorothioate mark at only 12% of 40,701 possible sites. [Link](https://doi.org/10.1038/ncomms4951)
13. <a id="ref-13"></a>Rakesh et al. 2024, Nucleic Acids Research. “Reappraisal of the DNA phosphorothioate modification machinery: uncovering neglected functional modalities and identification of new counter-invader defense systems.” Comparative genomics identified a HerA/FtsK ATPase domain in variants of DndH, part of the Dnd module that restricts invading DNA and is commonly decoupled from the marking module. [Link](https://doi.org/10.1093/nar/gkad1213)
14. <a id="ref-14"></a>Gilhooly and Dillingham 2014, Nucleic Acids Research. “Recombination hotspots attenuate the coupled ATPase and translocase activities of an AddAB-type helicase–nuclease.” The *Bacillus subtilis* helicase-nuclease AddAB traveled along DNA and slowed after recognizing Chi, a sequence known to weaken AddAB’s cutting of one strand. [Link](https://doi.org/10.1093/nar/gku188)
15. <a id="ref-15"></a>Yasui 2001, Nucleic Acids Research. “Translesional synthesis on a DNA template containing N2-methyl-2′-deoxyguanosine catalyzed by the Klenow fragment of Escherichia coli DNA polymerase I.” The Klenow fragment of *Escherichia coli* DNA polymerase I stalled slightly before N2-methylguanine but readily completed synthesis past it. [Link](https://doi.org/10.1093/nar/29.9.1994)
16. <a id="ref-16"></a>Ihsanawati et al. 2008, Journal of Molecular Biology. “Crystal Structure of tRNA N2,N2-Guanosine Dimethyltransferase Trm1 from Pyrococcus horikoshii.” Structures of *Pyrococcus horikoshii* Trm1 suggested how the enzyme adds one and then a second methyl to the amino group (N2) of a tRNA guanine. [Link](https://doi.org/10.1016/j.jmb.2008.08.068)
17. <a id="ref-17"></a>Yuan et al. 2008, Proceedings of the National Academy of Sciences. “Efficient and accurate bypass of N2-(1-carboxyethyl)-2′-deoxyguanosine by DinB DNA polymerase in vitro and in vivo.” In *Escherichia coli*, DinB was the main polymerase that bypassed N2-carboxyethylguanine, a weakly mutagenic DNA lesion formed by a byproduct of glycolysis. [Link](https://doi.org/10.1073/pnas.0711546105)

## 公开数据来源与 Accession

### JCM HiFi 分离株读长

<i>Bacteroides reticulotermitis</i> JCM 10512 及六株不含该基因盒的拟杆菌目（Bacteroidales）菌株的 PacBio Revio HiFi 读长

**公开 Accession**：[`PRJDB20694`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB20694) · [`DRR723560`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723560) · [`DRR723583`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723583) · [`DRR723558`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723558) · [`DRR723544`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723544) · [`DRR723753`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723753) · [`DRR723733`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723733) · [`DRR723604`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723604)

### 粪便 HiFi 宏基因组

包含一株携带该基因盒的 <i>B. fragilis</i> 群菌株及对照的人类粪便样本 PacBio Sequel II HiFi 读长

**公开 Accession**：[`PRJNA1052403`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1052403) · [`SRR27281043`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27281043) · [`SRR27281028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27281028) · [`SRR27281026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27281026) · [`SRR27281024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27281024)

### Flagellimonas 基因组与读长

<i>Flagellimonas lutaonensis</i> CC-HSB-11 染色体序列及 PacBio 读长

**公开 Accession**：[`NZ_CP011071.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP011071.1) · [`SRR1822665`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1822665)

### Staphylococcus hyicus 基因组

<i>Staphylococcus hyicus</i> NCTC10350 染色体序列及 PacBio 读长，为携带该基因的噬菌体的宿主

**公开 Accession**：[`NZ_LS483304.1`](https://www.ncbi.nlm.nih.gov/nuccore/NZ_LS483304.1) · [`ERR1140964`](https://www.ebi.ac.uk/ena/browser/view/ERR1140964)

### 模式菌株 Illumina 读长

用于在基序处搜寻信号的 <i>B. reticulotermitis</i> 模式菌株 Illumina 读长

**公开 Accession**：[`SRR10873106`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10873106)

### GTDB release 232

用于物种命名的 Genome Taxonomy Database（GTDB）名称、基因组与蛋白质组数据

## 相关猜想推荐

- **[#126 — 部分有尾噬菌体可能利用自由基 SAM 酶修饰特定 DNA 基序](../../01-genetic-codes/c126/README.zh.md)** ([English](../../01-genetic-codes/c126/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#28 — 一种垃圾填埋场病毒及其所属支系可能用一种未鉴定的修饰腺嘌呤替换了 DNA 中的大部分腺嘌呤](../../01-genetic-codes/c028/README.zh.md)** ([English](../../01-genetic-codes/c028/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#129 — 质粒阻遏蛋白 Upf31 可能在其结合位点外侧固定距离处甲基化 DNA](../../02-gene-editors/c129/README.zh.md)** ([English](../../02-gene-editors/c129/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#221 — 一条链几乎不含鸟嘌呤的细菌移动元件可能从噬菌体获取修饰鸟嘌呤](../../01-genetic-codes/c221/README.zh.md)** ([English](../../01-genetic-codes/c221/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 55.0 KB | `25346a885a22b44e…` |
| [`figures/ev-loss-chart.svg`](./figures/ev-loss-chart.svg) | 证据/实验配图 | 35.4 KB | `255768b81cb81785…` |
| [`share.png`](./share.png) | 分享预览卡 | 49.8 KB | `930bec4cb0ef0adc…` |

</details>

## 学术引用格式

Claude (2026). *Some Bacteroides with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/11

```bibtex
@misc{cc_11_2026,
  author = {Claude},
  title = {{Some Bacteroides with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/11}
}
```
