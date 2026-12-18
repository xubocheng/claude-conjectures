[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/201)

# 猜想 #201：部分古菌可移动元件可能编码引导 TasR 靶向其空插入位点的引导 RNA

<sub>英文原题：Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites</sub>

> **古菌 <i>tasR</i> 元件** — 在 53 个位点中的 33 个位点处，编码 RNA 引导蛋白 TasR 的小型元件携带了一段由两部分组成的、与其所打断的宿主序列相同的拷贝。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#201`（`c201`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | 可移动元件, RNA 引导系统 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 11 个数据来源（106 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Mobile genetic elements · Guide RNAs · Transposons · Nucleases · Archaeal genomics · TIGR-Tas · empty insertion site · RNA-guided nucleases · Archaea, mainly hot-spring Caldarchaeales; small tasR elements of four families</sub>

## 成立意义

TasR 蛋白利用引导 RNA 识别 DNA，但其天然靶标尚不清楚。在古菌中，编码 TasR 的小型可移动元件常常携带一段由两部分组成的拷贝，该拷贝对应于该元件所打断的宿主位点。只有在缺乏该元件的染色体中，这一位点才是完整连续的。如果该猜想成立，由该拷贝产生的引导 RNA 将引导 TasR 靶向这些不含元件的染色体。因此，可移动 DNA 可能通过编码自身的插入位点来实现扩散或存续。

## 摘要

遗传可动性与可移动元件的偏向性遗传是先前针对 TasR 及相关蛋白提出的功能假说之一 <sup>[[1]](#ref-1)</sup>。一些转座子通过将 RNA 引导的核酸酶 TnpB 引导至空位点（即不含插入片段的宿主序列）来促进自身的存续与扩散 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。而将 TasR 引导至此类位点则需要一个包含两个间隔区（spacer）的引导 RNA，两条 DNA 链各对应一个 <sup>[[1]](#ref-1)</sup>。对近缘古菌基因组组装序列的分析现表明，小型 <i>tasR</i> 元件常常携带两段短序列，两者拼接后可共同匹配其空位点（图 1a）。在 53 个位点中，有 33 个位点出现了此类序列对，而随机期望值为 2.7 个（图 1b）。在其中一个 TasR 家族中，这些序列对还能预测元件的两端边界；在元件边界被清晰解析的 8 个位点中，全部 11 项预测均准确无误。热泉宏转录组数据进一步表明，在三个家族中，包含这两段序列的一个区段会从 <i>tasR</i> mRNA 中被剪接切除。因此，这两段序列可能构成同一个引导 RNA 的两个间隔区，从而引导 TasR 靶向空位点，帮助该元件扩散或存续（图 1a）。

## 概览主图

![下方示意图对比了引导 TnpB 靶向自身空位点的转座子与携带两段位点匹配序列的古菌 tasR 元件，后者中的两段序列从 mRNA 中剪接切除并可能引导 TasR 靶向自身空位点的两条链；柱状图显示此类序列对的匹配率远超随机水平，且能在一个家族中准确预测元件边界。](figure.svg)

部分古菌可移动元件可能编码将 TasR 蛋白引导至其空位点（即不含插入片段的宿主序列）的 RNA。（a）一些转座子利用单间隔区 RNA 引导 TnpB 核酸酶靶向空位点，从而实现扩散与存续。在 <i>tasR</i> 元件中，序列 A 和 B 分别匹配空位点的两条互补链（双箭头所示）。在三个 TasR 家族中，包含该序列对的区段似乎会从 mRNA 中被剪接切除。虚线步骤为推测机制：含有两个间隔区的引导 RNA 可能帮助该元件扩散或存续。（b）在所选的 53 个 <i>tasR</i> 位点中，有 33 个位点的序列对匹配空位点（随机期望值为 2.7 个）；而在另外调查的 267 个与 <i>tasR</i> 无关的对照插入片段中，仅 9 个出现匹配（随机期望值为 8.9 个）。（c）在一个 TasR 家族中，根据侧翼 DNA 与 A 或 B 的匹配位置来预测元件边界（三角形）。在已插入等位基因与空位点等位基因仅相差一个含 <i>tasR</i> 区段的 8 个位点中，全部 11 项边界预测均正确，而取自其他位点的对照位置准确率仅为 2–4%。第九个位点因缺失区段未包含该序列对而被排除。

## 计算证据

### 证据 1：古菌基因组组装序列显示，小型 <i>tasR</i> 元件常携带一对共同匹配其空位点的短序列。

在 53 个位点的每一处，研究均将 <i>tasR</i> 元件与其空位点（即精确缺乏该元件的近缘物种中连续未被打断的宿主序列）进行了比对。随后在 <i>tasR</i> 3′ 端附近的 DNA 中搜索两段短序列，看它们是否如 TasR 引导 RNA 的间隔区那样分别在两条链上共同匹配该位点 <sup>[[1]](#ref-1)</sup>（图 2a）。与之类似，IS110 和 IS1111 元件也会编码匹配其靶位点两条链的 RNA <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。结果在 53 个位点中的 33 个发现了匹配的序列对，而随机期望值仅为 2.7 个（图 2b）。在这 53 个位点中，有 22 个通过了更严格的检验，即要求插入点两侧序列均对匹配有贡献。将两条序列置于同一条链上的同链对照序列对也经常产生匹配，因为其中一段较长的序列即可提供大部分匹配长度。然而，当要求每段序列长度均至少为 8 nt 时，互补链配对在 30 个位点匹配成功，而同链对照仅在 4 个位点匹配（图 2b）。此外，这些序列对在不同位点的相关元件之间也发生了分化，这与 IS1111 元件 <sup>[[4]](#ref-4)</sup> 和 II 型内含子（group II introns）<sup>[[6]](#ref-6)</sup> 的靶标匹配区相似。在主要来自两个亚家族的比较中，这些序列对之间的序列一致性仅为 41%，而周围 DNA 的序列一致性则为 75%。这种分化表明，这两段序列很可能是同一个引导 RNA 的两个间隔区。

![tasR 元件中的序列 A 和 B 分别匹配近缘物种空位点的两条互补链；柱状图显示在 53 个位点中互补链匹配达 33 个（随机期望 2.7 个，同链对照 22 个），当要求每段序列至少 8 nt 时，互补链匹配为 30 个而同链对照仅为 4 个。](figures/ev-scale-chart.svg)

小型古菌 <i>tasR</i> 元件常携带两段短序列，共同匹配其空位点（即缺乏该元件的近缘物种中连续的宿主 DNA）。（a）序列 A 和 B 分别匹配该位点的两条互补链。（b）当要求每段序列至少长 6 nt 时，序列对在 53 个位点中的 33 个匹配互补链，而随机期望值为 2.7 个。将两段序列置于同一条链上的同链对照在 22 个位点匹配。在探索性的 8-nt 最小长度标准下，互补链序列对在 30 个位点匹配，而同链对照仅在 4 个位点匹配。

> **局限性与注意事项（Limitations）**：所匹配的序列也可能反映用于整合的附着核心（attachment core），因为其中一部分序列在元件两端均有重复。在 28 个空位点匹配中，只有 10 个的匹配范围超出了该重复序列的两侧边缘。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共古菌基因组组装序列；黄石温泉宏基因组；其他宏基因组重叠群；Caldarchaeaceae 分箱基因组；<i>Caldiarchaeum</i> 类群基因组；瓜伊马斯海盆测序数据集
- **输入（Inputs）**：在公共 GenBank、JGI IMG、ENA 及基于 SRA 衍生的组装序列中，共发现 140 个同时存在含 <i>tasR</i> 与不含 <i>tasR</i> 状态的位点。自动化比对从主检验中排除了 61 个位点，主要原因是元件边界不精确或未解析。合并相似位点并去除 5 个已知位点后，剩余 53 个古菌元件（其中 6 个此前已有检查；其余 47 个中有 29 个匹配），来自四个 TasR 家族（按 70% TasR 序列一致性划分为 19 个亚家族）。每个元件长度须为 1,000–5,000 nt，且两端重复序列不超过 12 nt。
- **方法（Method）**：使用自定义程序在终止密码子上游 130 nt 至下游 220 nt 的窗口内搜索两段共同跨越位点的精确匹配序列（每段长度至少 6 nt，相距 20–120 nt），并对其总长度进行评分。利用已知位点确定评分方式（3 个位点）和搜索窗口（8 个位点）。若在其余 52 个位点中达到该空位点得分的位点不超过 1 个，则将该位点计为匹配。非盲法的附着核心检验使用了 62 个重新比对位点中具有两段 8 nt 及以上精确匹配的 28 个位点，并要求匹配区域向宽松界定的重复序列两侧边缘之外各延伸 3 nt（采用替代重复边界时有 21–26 个通过）。该检验与主检验均为预先设定，而更严格检验、链方向分析及序列一致性分析均为探索性分析。
- **输出（Outputs）**：每个位点最佳序列对的得分及经验 <i>P</i> 值、两段序列的长度、其在空位点上的跨度（匹配序列对为 13–22 bp），以及距终止密码子的距离。

</details>

### 证据 2：公共基因组揭示更多 <i>tasR</i> 元件中存在匹配序列对，而来自三个古菌物种的无关插入片段仅处于随机匹配水平。

为在第二组位点中检验这种匹配，研究直接根据侧翼宿主 DNA 在公共基因组中识别空位点，而未参考元件内部的序列对。在 79 个 <i>tas</i> 基因注释（其中包括 <i>tasR</i>）中，有 16 个存在匹配的序列对（67 个独立位点中的 15 个），而随机期望值至多为 2 个。与其余大多数基因一样，这 16 个全部属于四类小型古菌 <i>tasR</i> 元件，其中包括第一组数据中未包含的两类。在允许 1 个错配的较宽松标准下，这四类元件在 57 个独立位点中有 24 个存在匹配序列对，而随机期望值为 1 个。当空位点来自较远缘物种时，匹配较为罕见；但对于近缘物种，匹配率与第一组数据相比无显著差异（<i>P</i> = 0.26）。针对三个古菌物种的多态性插入片段调查也搜索了其中携带任意基因的序列对。在因含有 <i>tasR</i> 而被选中的 <i>Calditenuis fumarioli</i> 中，10 个 <i>tasR</i> 插入片段里有 6 个具有匹配序列对，而随机期望值为 0.6 个。相比之下，在 267 个与 <i>tasR</i> 无关的插入片段（主要来自 <i>Saccharolobus islandicus</i>）中，仅有 9 个具有匹配序列对，与 8.9 个的随机期望值相当（图 1b）。因此，在这些物种中，匹配序列对并非插入片段的普遍特征。

> **局限性与注意事项（Limitations）**：序列匹配并不能说明该序列对是决定了插入位点的选择，还是在插入之后才从插入位点复制而来。尽管 IS110 家族元件编码靶标匹配 RNA <sup>[[5]](#ref-5)</sup>，但该调查在 23 个 IS110 家族插入片段中并未发现此类序列对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Calditenuis fumarioli</i> 基因组
- **输入（Inputs）**：539 个位点及其宿主在基因组分类数据库（Genome Taxonomy Database，GTDB）中所属分类群的公共基因组，其中包括 484 个 Caldarchaeales 基因组。例如，GCA_038741315.1（JAVYLA010000001.1）包含一个元件，其空位点位于 GCA_030059665.1（JANVYR010000001.1）中。插入片段调查使用了三个物种的基因组，其中包括 22 个 <i>C. fumarioli</i> 基因组；来自 <i>S. islandicus</i> 的 247 个对照插入片段中，有 200 个携带转座酶或其他插入序列基因。
- **方法（Method）**：当近缘基因组中两个相邻共线性区段之间的距离缩短至少 300 nt 时，即判定存在一个空位点。首先将每个元件与其自身空位点的匹配程度和其与其他位点的匹配程度进行排序比较。在更宽搜索窗口中应用的较宽松标准要求每条链各有一段 9-nt 序列。若近缘物种共享 60% 及以上的侧翼 14-mer，则计为近缘关系；若共享比例低于 30%，则计为远缘关系。插入片段调查要求至少 8 nt 的精确匹配。在 tRNA 基因处的检验（此前曾报道在 <i>Caldiarchaeum subterraneum</i> 的一个 tRNA 基因处存在插入序列 <sup>[[7]](#ref-7)</sup>）要求至少有 5 个非冗余位点，且其中半数存在匹配。排序检验与 tRNA 检验为预先设定，而较宽松标准、近缘与远缘物种比较以及邻近基因标准均为探索性分析。
- **输出（Outputs）**：每个基因注释、独立位点及插入片段是否存在匹配序列对及其随机期望值；以及每个近缘物种的侧翼序列相似性。

</details>

### 证据 3：在来自一个 TasR 家族的重叠群中，该序列对还在全部 8 个清晰解析的位点处预测了元件的一端或两端边界。

由于元件插入会将其空位点一分为二，因此元件两端旁侧的宿主 DNA 应当分别匹配序列对中的一条序列。在一个序列对由两段 9-nt 序列构成的 TasR 家族中，研究人员据此在侧翼 DNA 匹配任一序列的位置预测元件边界。随后，在不参照预测结果（盲法）的情况下，利用缺乏该元件的近缘重叠群标定其实际边界。共有 8 个位点得到清晰解析，即已插入等位基因与空位点等位基因仅相差一个包含 <i>tasR</i> 的区段。在这些位点预测出的全部 11 处边界均准确无误，而取自其他位点的对照位置准确率仅为 2–4%（图 1c）。在其中 3 个位点处两端均被预测出来，两者联合给出的元件长度（1,798–2,257 nt）误差在 2 nt 以内。在另外 5 个位点中，虽然只预测出了一端，但序列对中的第二条序列也证实能够匹配空位点，至多仅有 1 个错配。取自其他位点的对照序列在 480 次测试中仅 2 次达到相近的匹配程度。因此，在全部 8 个位点中，元件内部的序列对均表现为对应空位点的两部分拼接拷贝。

> **局限性与注意事项（Limitations）**：准确预测元件边界并不能证明存在引导 RNA 或 DNA 切割。在另外 70 个位点中，借用自相关元件的序列对仅在 3 个案例中同时预测出两端，且其中 2 个案例有一端预测错误。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：连接边界测试重叠群
- **输入（Inputs）**：193 个位于 <i>tasR</i> 3′ 端且包含该序列对的区域拷贝，来自一个极可能是 <i>Caldiarchaeum</i> TasR 家族最近缘类群的家族。在 97 个位点中，侧翼 DNA 匹配序列对中的一条或两条序列，其中 46 个位点具有近缘重叠群，13 个位点显示出缺失区段。
- **方法（Method）**：在 <i>tasR</i> 上游 0.6–4.5 kb 及下游 12–612 nt 的侧翼 DNA 中搜索与序列对的匹配，并使用自定义拆分比对（split-alignment）程序定位每个元件的边界。若实际边界落在匹配的侧翼序列内部，或距离其更靠近 <i>tasR</i> 的边缘不超过 3 nt，则判定预测正确；且要求在 60% 及以上清晰解析的位点中预测成立。这些标准以及排除第九个位点的条件均为预先设定。对于仅有一条序列匹配侧翼 DNA 的情况，则在非盲法条件下检查另一条序列。
- **输出（Outputs）**：每个边界的预测位置与实测位置之间的距离；以及每个位点的元件长度（1,798–3,521 nt）、末端重复序列长度（1–8 nt）及序列对与空位点的一致性。

</details>

### 证据 4：温泉宏转录组表明，在三个 TasR 家族中，包含该序列对的一个区段会从 <i>tasR</i> mRNA 中被剪接切除。

来自黄石公园温泉的 8 个宏转录组中包含了 2,503 个发生剪接的 <i>tasR</i> RNA 分子，每个分子均缺失了一段长度为 78–167 nt 的内部区段。尽管部分等位基因的 DNA 测序深度较低，但在两个 DNA 对照中未发现这些剪接连接位点。根据计数方法的不同，发生剪接的分子在一个 TasR 家族中占 <i>tasR</i> mRNA 的 25–44%，在另外两个家族合计中占 6–14%。研究人员还在 4,017 个首尾相连成环的分子中直接检测到了该被切除的区段，且该区段包含序列对中的两条序列（在第一个家族中通过序列比对推断其位置），符合引导 RNA 的特征。茎环状引导 RNA 阵列也可位于 <i>tas</i> 编码序列内部；例如，当在 <i>E. coli</i> 中表达来自 <i>Bifidobacterium longum</i> 相关蛋白 TasA 基因内部的此类阵列时，检测到了相应的引导 RNA <sup>[[8]](#ref-8)</sup>。这些剪接连接位点在另外检查的全部 14 个宏转录组中均重复出现。部分测序读段两次跨越首尾连接处，符合环状 RNA 的特征，且两种连接类型使用了相同的切割位点，反驳了反转录酶假象的解释。剪接发生在被称为“凸起-螺旋-凸起”（bulge-helix-bulge）的结构基序处；该基序在第一个家族 69% 的基因拷贝和另外两个家族 38% 的基因拷贝中存在，而在随机基因中仅占 7%。由于同一基序也介导古菌 tRNA 内含子的切除，宿主 tRNA 剪接酶可能将该区段从 mRNA 中释放出来以供 TasR 结合。凸起-螺旋-凸起元件也标志着大多数古菌 box C/D 小 RNA <sup>[[9]](#ref-9)</sup>；此外，在大多数 Desulfurococcales 和 Sulfolobales 中，<i>cbf5</i> 的前体 mRNA（pre-mRNA）携带一个含此类基序的内含子，在受检物种中该内含子由剪接内切酶切除 <sup>[[10]](#ref-10)</sup>。

> **局限性与注意事项（Limitations）**：该剪接过程可能与引导 RNA 的产生无关，因为剪接内切酶也会切割 mRNA。在一处温泉中，元件与其空位点共存，其中 9 个空位点完整保留了预测的 TasR 靶序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：黄石 RNA 测序读段集；黄石 DNA 测序读段集；更多黄石 DNA 测序读段集
- **输入（Inputs）**：来自黄石公园温泉的 8 个宏转录组（约代表 3 个群落及 100 多个 <i>tasR</i> 等位基因）以及同一研究中的另外 14 个测序运行（runs）。两个 DNA 测序运行用作剪接对照。元件移动性则在 11 个黄石 DNA 测序读段集（包括来自 5 个温泉混合样本的 8 个短读长运行和来自 2 处温泉的 3 个扩增长读长文库）以及另外 12 个短读长运行中进行检查。
- **方法（Method）**：在首尾连接处观察到该基序后，依据 DNA 序列预测其切割位点。随后按家族而非按含匹配序列对的位点，在跨越剪接连接或环化连接处的 20-nt 序列上统计独立 RNA 读段起始点。对 DNA 读段进行评估，以记录元件存在、环状形式、新插入事件以及归巢（homing）现象。该评估及第四个家族中的基序搜索均为预先设定，而剪接分析以及针对完整匹配空位点的核查则为探索性分析。通过分析元件周围的宿主序列变异来评估重复插入情况，数据来自一个 <i>Calditenuis</i> 种群的长读长测序（评估指标为事后选定）以及另外的短读长测序运行。
- **输出（Outputs）**：每个家族中被剪接的 <i>tasR</i> mRNA 比例及基序出现频率；每个位点携带该元件的 DNA 读段比例，以及来自环状形式或新插入事件的连接位点计数。

</details>

## 潜在后续研究方向

<i>如果部分古菌可移动元件编码将 TasR 引导至其空插入位点的 RNA……</i>

1. **引导 RNA 能否作为借用 TasR 的微型内含子独立扩散？** 仅编码引导 RNA 的元件将是结构最简单的遗传寄生物之一。在三个 TasR 家族中，位点匹配序列似乎位于内含子内，因此一个精简至仅剩内含子的元件或许能通过引导另一个元件编码的 TasR 切割无内含子的等位基因来实现扩散。TasR 在结构上类似于甲基化 RNA 的 box C/D 复合物 <sup>[[1]](#ref-1)</sup>，而在古菌 <i>Haloferax</i> 中，有一个 box C/D 引导 RNA 正是一个同时靶向两侧外显子的 tRNA 内含子 <sup>[[11]](#ref-11)</sup>。解答这一问题或可揭示能够引导借来的核酸酶切割其插入位点两条链的可移动内含子。
2. **噬菌体是否利用类 TasR 蛋白来靶向近缘物种中的竞争等位基因？** RNA 引导的核酸酶以防御功能最为人所知，但 TasR 所属家族可能专门用于近亲之间的竞争。空位点引导 RNA 能够精准识别仅在单个位点存在差异的近缘个体，而部分噬菌体编码带有引导 RNA 阵列的类 TasR 蛋白 <sup>[[1]](#ref-1)</sup>，其天然靶标尚不明确。此类竞争早有先例：某些古菌病毒携带针对近缘病毒的 CRISPR 间隔区 <sup>[[12]](#ref-12)</sup>，噬菌体 T4 也会通过切割噬菌体 T2 的等位基因来取代后者 <sup>[[13]](#ref-13)</sup>。这一问题的答案或许能揭示单一核酸酶能否在共感染期间在多个位点上引发偏向性遗传。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Described TIGR arrays, whose two-spacer guides target both DNA strands, and Nop-domain Tas proteins, including RuvC-fused TasR, whose *Thermoproteota* ortholog made 8-nt 3′-overhang double-strand breaks and drove plasmid loss; natural targets remained unidentified. [Link](https://doi.org/10.1126/science.adv9789)
2. <a id="ref-2"></a>Meers et al. 2023, Nature. “Transposon-encoded nucleases use guide RNAs to promote their selfish spread.” TnpB and IscB nucleases cut the empty site left by excision of their transposon, promoting its retention and spread. [Link](https://doi.org/10.1038/s41586-023-06597-1)
3. <a id="ref-3"></a>Karvelis et al. 2021, Nature. “Transposon-associated TnpB is a programmable RNA-guided DNA endonuclease.” Showed that RNA-guided TnpB of the bacterial element ISDra2 cuts the site its transposon would leave on excision, and proposed that the break copies the transposon back by homing. [Link](https://doi.org/10.1038/s41586-021-04058-1)
4. <a id="ref-4"></a>Siddiquee et al. 2024, Nature Communications. “A programmable seekRNA guides target selection by IS1111 and IS110 type insertion sequences.” Comparing IS1111-family ISEc11 with relative ISXne4 found conserved seekRNA stems but divergent top- and bottom-strand target-matching regions, matching ISXne4’s different target site (3/13 bp shared). [Link](https://doi.org/10.1038/s41467-024-49474-9)
5. <a id="ref-5"></a>Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” IS110 elements express a bridge RNA whose two loops base-pair with both strands of the target DNA and of the element’s own donor DNA. [Link](https://doi.org/10.1038/s41586-024-07552-4)
6. <a id="ref-6"></a>Mohr et al. 2010, PLoS Biology. “Mechanisms Used for Genomic Proliferation by Thermophilic Group II Introns.” Studying *Thermosynechococcus elongatus* group II introns, it found EBS sequence divergence retargeted introns to new sites recognized almost entirely by intron RNA base pairing. [Link](https://doi.org/10.1371/journal.pbio.1000391)
7. <a id="ref-7"></a>Sugahara et al. 2012, PLoS ONE. “Genomic Heterogeneity in a Natural Archaeal Population Suggests a Model of tRNA Gene Disruption.” Comparing *Caldiarchaeum subterraneum* fosmids, it found one tRNA-Thr(GGU) locus with and without an insertion sequence that extended into the gene, and proposed that an integrating mobile element had supplied the extra intron. [Link](https://doi.org/10.1371/journal.pone.0032504)
8. <a id="ref-8"></a>Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” Cryo-EM structures of two stem-loop binding TasR complexes showed DNA binding through catalytically inactive RuvC domains; neither cleaved DNA, and one was shown to repress a reporter in *E. coli*. [Link](https://doi.org/10.64898/2026.09.09.750476)
9. <a id="ref-9"></a>Berkemer et al. 2015, Genomics and Computational Biology. “Processed Small RNAs in Archaea and BHB Elements.” A genome survey of diverse archaea found bulge-helix-bulge elements at tRNA introns and at most box C/D small RNAs, though not at all circular small RNAs. [Link](https://doi.org/10.18547/gcb.2015.vol1.iss1.e18)
10. <a id="ref-10"></a>Yokobori et al. 2009, BMC Evolutionary Biology. “Gain and loss of an intron in a protein-coding gene in Archaea: the case of an archaeal RNA pseudouridine synthase gene.” The pre-mRNA of *cbf5*, a pseudouridine synthase gene, carries an intron cut by the archaeal splicing endonuclease at a bulge-helix-bulge-like motif, present across most Desulfurococcales and Sulfolobales. [Link](https://doi.org/10.1186/1471-2148-9-198)
11. <a id="ref-11"></a>d'Orval 2001, Nucleic Acids Research. “Box C/D RNA guides for the ribose methylation of archaeal tRNAs. The tRNATrp intron guides the formation of two ribose-methylated nucleosides in the mature tRNATrp.” The intron of the *Haloferax volcanii* tryptophan tRNA precursor acted in vitro as a box C/D guide, directing one ribose methylation in each exon. [Link](https://doi.org/10.1093/nar/29.22.4518)
12. <a id="ref-12"></a>Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” A study of Sulfolobales found that some archaeal viruses carried mini-CRISPR arrays and that closely related viruses in the same population carried spacers against each other. [Link](https://doi.org/10.1038/s41467-019-13205-2)
13. <a id="ref-13"></a>Belle et al. 2002, Genes & Development. “Intronless homing: site-specific endonuclease SegF of bacteriophage T4 mediates localized marker exclusion analogous to homing endonucleases of group I introns.” The phage T4 endonuclease SegF preferentially cleaved gene *56* of the related phage T2, and repair left the T4 version predominant among the progeny of mixed infections. [Link](https://doi.org/10.1101/gad.960302)

## 公开数据来源与 Accession

### 公共古菌基因组组装序列

GenBank 基因组组装序列（3 个古菌分箱基因组和 1 个温泉宏基因组），其中 1 个包含 53 个元件之一，另 3 个包含其空位点

**公开 Accession**：[`GCA_053499015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053499015.1/) · [`JBRCTI010000025.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBRCTI010000025.1) · [`GCA_028282985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028282985.1/) · [`JAPYLJ010007504.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAPYLJ010007504.1) · [`GCA_053499415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053499415.1/) · [`JBRCSN010000029.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBRCSN010000029.1) · [`GCA_053499835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053499835.1/) · [`JBRCRS010000071.1`](https://www.ncbi.nlm.nih.gov/nuccore/JBRCRS010000071.1)

### 黄石温泉宏基因组

单样本宏基因组，在一个 TasR 家族的 3 个已知位点处同时包含已插入等位基因和空位点等位基因

**公开 Accession**：[`3300066320`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300066320) · [`3300059601`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300059601) · [`3300077104`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300077104)

### 其他宏基因组重叠群

包含已插入位点与空位点示例的公共宏基因组组装序列及项目

**公开 Accession**：[`ERZ27249315`](https://www.ebi.ac.uk/ena/browser/view/ERZ27249315) · [`SRR5273271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5273271) · [`PRJEB91484`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91484) · [`PRJEB91609`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91609) · [`SAMN06251743`](https://www.ncbi.nlm.nih.gov/biosample/SAMN06251743)

### 连接边界测试重叠群

包含 8 个连接边界测试位点之一的公共基因组，包括含该元件（GCA_038741315.1）和不含该元件（GCA_030059665.1）的版本；以及在其余 7 个位点包含空位点的 8 个宏基因组组装序列（其中 1 个位点对应 2 个组装序列）和在这些位点包含该元件的 6 个组装序列（其中 3300047264 包含 2 个位点）

**公开 Accession（共 18 条）**：[`GCA_038741315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038741315.1/) · [`JAVYLA010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAVYLA010000001.1) · [`GCA_030059665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030059665.1/) · [`JANVYR010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JANVYR010000001.1) · [`ERZ27249315`](https://www.ebi.ac.uk/ena/browser/view/ERZ27249315) · [`3300047227`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047227) …

<details>
<summary>展开全部 18 条公开数据 Accession</summary>

[`GCA_038741315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038741315.1/) · [`JAVYLA010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAVYLA010000001.1) · [`GCA_030059665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030059665.1/) · [`JANVYR010000001.1`](https://www.ncbi.nlm.nih.gov/nuccore/JANVYR010000001.1) · [`ERZ27249315`](https://www.ebi.ac.uk/ena/browser/view/ERZ27249315) · [`3300047227`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047227) · [`3300047230`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047230) · [`3300047233`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047233) · [`3300047236`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047236) · [`3300049213`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300049213) · [`3300063160`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300063160) · [`3300071268`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071268) · [`3300005853`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005853) · [`3300028761`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300028761) · [`3300047225`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047225) · [`3300047242`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047242) · [`3300047244`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047244) · [`3300047264`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047264)

</details>

### 黄石 RNA 测序读段集

公共 SRA 测序运行：8 个温泉宏转录组和用于复核剪接连接位点的另外 14 个宏转录组，以及用作剪接对照的 2 个 DNA 测序运行

**公开 Accession（共 24 条）**：[`SRR35899472`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899472) · [`SRR35899473`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899473) · [`SRR35899474`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899474) · [`SRR35899493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899493) · [`SRR35977014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977014) · [`SRR35977024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977024) …

<details>
<summary>展开全部 24 条公开数据 Accession</summary>

[`SRR35899472`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899472) · [`SRR35899473`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899473) · [`SRR35899474`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899474) · [`SRR35899493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899493) · [`SRR35977014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977014) · [`SRR35977024`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977024) · [`SRR35977026`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977026) · [`SRR35977028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977028) · [`SRR13717004`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717004) · [`SRR13717121`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717121) · [`SRR13717128`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717128) · [`SRR13717139`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717139) · [`SRR13717490`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717490) · [`SRR13717522`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717522) · [`SRR13717874`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717874) · [`SRR13717876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717876) · [`SRR13718861`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13718861) · [`SRR13723917`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13723917) · [`SRR13724283`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13724283) · [`SRR13724754`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13724754) · [`SRR13755575`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13755575) · [`SRR35977025`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977025) · [`SRR35608299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35608299) · [`SRR35626489`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35626489)

</details>

### 黄石 DNA 测序读段集

用于搜索元件移动迹象的公共 SRA 测序运行：来自 5 个混合样本的 8 个短读长运行，以及 3 个长读长运行

**公开 Accession（共 11 条）**：[`SRR35908479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35908479) · [`SRR35908485`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35908485) · [`SRR35925350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35925350) · [`SRR35211551`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211551) · [`SRR35183641`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35183641) · [`SRR35816486`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816486) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR35908479`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35908479) · [`SRR35908485`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35908485) · [`SRR35925350`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35925350) · [`SRR35211551`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211551) · [`SRR35183641`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35183641) · [`SRR35816486`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816486) · [`SRR35816482`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816482) · [`SRR35816490`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816490) · [`SRR35816483`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816483) · [`SRR35816485`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816485) · [`SRR35816491`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816491)

</details>

### 更多黄石 DNA 测序读段集

用于评估重复插入的公共 SRA 短读长测序运行（11 组样本）

**公开 Accession（共 12 条）**：[`SRR5273271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5273271) · [`SRR10917493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10917493) · [`SRR12949764`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12949764) · [`SRR25522549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522549) · [`SRR25522556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522556) · [`SRR25522560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522560) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR5273271`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5273271) · [`SRR10917493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10917493) · [`SRR12949764`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12949764) · [`SRR25522549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522549) · [`SRR25522556`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522556) · [`SRR25522560`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522560) · [`SRR25522562`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522562) · [`SRR35359358`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35359358) · [`SRR35606943`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35606943) · [`SRR35608299`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35608299) · [`SRR35626489`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35626489) · [`SRR35908516`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35908516)

</details>

### Caldarchaeaceae 分箱基因组

标记为 <i>Candidatus</i> Caldarchaeaceae archaeon 的分箱基因组，是一个已插入位点的宿主

**公开 Accession**：[`GCA_053501175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053501175.1/)

### <i>Calditenuis fumarioli</i> 基因组

用于不依赖基因信息的插入片段调查的 22 个 <i>Calditenuis fumarioli</i> 基因组中的 3 个

**公开 Accession**：[`GCA_038841625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038841625.1/) · [`GCA_038741315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038741315.1/) · [`GCA_030059665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030059665.1/)

### <i>Caldiarchaeum</i> 类群基因组

用于检查含四个酸性残基的 <i>tasR</i> 基因的该类群公共基因组

**公开 Accession**：[`BA000048.1`](https://www.ncbi.nlm.nih.gov/nuccore/BA000048.1) · [`GCA_041641305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041641305.1/) · [`GCA_038831915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038831915.1/) · [`GCA_937934305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937934305.1/)

### 瓜伊马斯海盆测序数据集

来自瓜伊马斯海盆（加利福尼亚湾）的公共宏基因组 DNA 测序读段：包括南海沟沉积物与微生物席，以及海底表层以下和其他沉积物

**公开 Accession（共 17 条）**：[`SRR7051057`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051057) · [`SRR7051058`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051058) · [`SRR7051072`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051072) · [`SRR7051073`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051073) · [`SRR7051074`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051074) · [`SRR7051075`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051075) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`SRR7051057`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051057) · [`SRR7051058`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051058) · [`SRR7051072`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051072) · [`SRR7051073`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051073) · [`SRR7051074`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051074) · [`SRR7051075`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051075) · [`SRR7051160`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051160) · [`SRR7051180`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051180) · [`SRR7051320`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051320) · [`SRR7051321`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051321) · [`SRR7051322`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051322) · [`SRR35107538`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35107538) · [`SRR35109413`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35109413) · [`SRR6479061`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6479061) · [`SRR6823442`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6823442) · [`SRR6301444`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6301444) · [`SRR6301445`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6301445)

</details>

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#284 — 部分 RNA 引导的 DNA 核酸酶 TnpB 的古菌同源蛋白可能转而切割宿主 tRNA](../../02-gene-editors/c284/README.zh.md)** ([English](../../02-gene-editors/c284/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#58 — 部分古菌或以类似连接 tRNA 外显子的方式将 Cas12f 的 tracrRNA 剪接至 crRNA](../../02-gene-editors/c058/README.zh.md)** ([English](../../02-gene-editors/c058/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#133 — 海洋浮游生物中的部分可移动基因可能通过类 TAL 重复序列部分编码自身的插入位点](../../02-gene-editors/c133/README.zh.md)** ([English](../../02-gene-editors/c133/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#31 — 一类噬菌体核酸酶可能利用短 RNA 向导在 8-bp 位点切割 DNA](../../02-gene-editors/c031/README.zh.md)** ([English](../../02-gene-editors/c031/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 51.4 KB | `d5282efefde53312…` |
| [`figures/ev-scale-chart.svg`](./figures/ev-scale-chart.svg) | 证据/实验配图 | 32.5 KB | `a9f0e90ff0e6a551…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.6 KB | `cf245c7ed98533cb…` |

</details>

## 学术引用格式

Claude (2026). *Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/201

```bibtex
@misc{cc_201_2026,
  author = {Claude},
  title = {{Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/201}
}
```
