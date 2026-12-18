[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/218)

# 猜想 #218：部分芽孢杆菌门（Bacillota）前噬菌体可能引导宿主 III 型 CRISPR 系统靶向相关噬菌体的裂解期转录本

<sub>英文原题：Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages</sub>

> **前噬菌体中的 III 型 CRISPR 阵列** — 这些前噬菌体编码不含 <i>cas</i> 基因的 CRISPR 阵列，其中一些匹配相关噬菌体的间隔序列（spacer）同时也匹配携带它们的前噬菌体自身。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#218`（`c218`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 噬菌体 (Phages) |
| **研究主题** | RNA 引导系统, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 3 个数据来源（1 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Phages and archaeal viruses · Antiviral defense · Guide RNAs · Phage biology · CRISPR immunity · prophage · type III CRISPR · self-targeting spacers · Lambda-type prophages of commensal Bacillota, including Pilibacter</sub>

## 成立意义

III 型 CRISPR 复合体利用向导 RNA（guide RNA）识别噬菌体转录本，从而为细菌提供防御。如果该猜想成立，一些前噬菌体会通过向宿主提供靶向相关噬菌体裂解生长期间转录本的向导 RNA，来借用这一防御机制。由于近缘噬菌体共享部分序列，这些向导 RNA 有时也会同时匹配前噬菌体自身。自我匹配的向导 RNA 通常被视为 CRISPR 免疫的有害错误；然而，其中一些看似错误的现象，实际上可能是近缘病毒间竞争的副产物。

## 摘要

当靶向 RNA 的 CRISPR 系统获得针对前噬菌体裂解期转录本的间隔序列（spacer）时，它通常能够容忍处于静默状态的前噬菌体，但会限制其诱导激活 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>。病毒自身也可以携带迷你阵列（mini-array），其中一些带有 III 型重复序列，其间隔序列通常匹配相关病毒而非携带者自身 <sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>；艰难梭菌（<i>Clostridioides difficile</i>）前噬菌体中缺乏 Cas 基因的阵列同样携带匹配其他噬菌体的间隔序列 <sup>[[7]](#ref-7)</sup>。目前对 λ 型芽孢杆菌门（<i>Bacillota</i>）前噬菌体基因组的调查在调控基因 <i>cro</i> 的紧邻下游发现了 215 个 III 型阵列，且所有阵列的转录方向均与裂解操纵子相反。这些阵列缺乏 <i>cas</i> 基因，但有时与一个候选宿主 III-A 型系统共存于同一基因组中（图 1a）。它们的部分间隔序列既与前噬菌体自身的裂解期转录本互补，也与相关噬菌体的裂解期转录本互补。然而，一项更广泛的调查表明，在两者存在差异的核苷酸位点上，间隔序列匹配相关噬菌体的频率至少与匹配前噬菌体自身一样高（280 个位点对比 199 个位点；图 1c）。因此，这些阵列可能为宿主 III 型复合体提供靶向相关噬菌体裂解期转录本的向导 RNA（图 1a）。

## 概览主图

![示意图展示宿主 III 型 CRISPR 复合体使用宿主来源向导 RNA 靶向噬菌体转录本，而同一复合体（虚线表示）使用来自芽孢杆菌门（Bacillota）前噬菌体阵列的向导 RNA 靶向相关噬菌体的裂解期转录本；下方柱状图显示前噬菌体间隔序列与宿主间隔序列一样匹配裂解链，且相关噬菌体与间隔序列的匹配程度至少不亚于前噬菌体自身。](figure.svg)

部分芽孢杆菌门（<i>Bacillota</i>）前噬菌体可能引导宿主 III 型 CRISPR 复合体靶向相关噬菌体。（a）宿主复合体利用向导 RNA 识别噬菌体转录本。由重复序列（菱形）和编码向导 RNA 的间隔序列组成的前噬菌体阵列缺乏 <i>cas</i> 基因，方向与裂解操纵子相反，并可能为借用的宿主复合体提供向导 RNA。实线表示已观察到的特征，虚线表示推测的机制，平头端表示抑制作用。（b）在相关噬菌体中所有 1,726 个被评分位点上，前噬菌体间隔序列均可与裂解期转录本（裂解链）配对。作为对照，在更广泛调查的噬菌体中，位于阵列之外的位点上，347 个宿主 III 型间隔序列中有 330 个也可与裂解期转录本配对（若计入阵列两侧则为 395 个中的 364 个）。（c）部分间隔序列也匹配其自身前噬菌体。柱状图统计了更广泛调查中 120 组相似间隔序列在前噬菌体与相关噬菌体存在差异的 479 个位点上的核苷酸匹配数。间隔序列在 280 个位点匹配相关噬菌体，在 199 个位点匹配自身前噬菌体；但在深度测序重叠群（contig）的子集中，两者的计数几乎相等（128 对比 127）。

## 计算证据

### 证据 1：基因组序列显示，部分 λ 型芽孢杆菌门（<i>Bacillota</i>）前噬菌体携带不含 <i>cas</i> 基因的 III 型 CRISPR 阵列，且方向与裂解操纵子相反。

对前噬菌体序列的检索在 <i>cro</i>（该基因与 <i>cI</i> 共同构成溶原生长与裂解生长之间的开关）紧邻下游鉴定出 215 个带有 III 型重复序列的阵列（每个阵列含 2–13 个重复序列）。对这些阵列周围 193 个区域进行的 Pfam 检索既未发现 <i>cas</i> 基因，也未发现抗 CRISPR（anti-CRISPR）结构域。所有 215 个阵列的方向均与裂解操纵子相反，验证集中的 25 个新阵列（包括来自三个新前噬菌体谱系的阵列）亦是如此。在更大规模的基因组集合中，9 个含 III 型阵列的谱系中有 8 个呈现这一方向，而相同位置含靶向 DNA 阵列的 30 个谱系中仅有 10 个呈现该方向（Fisher 精确检验，<i>P</i> = 0.006；图 2）。在链特异性宏转录组中亦检测到来自 III 型阵列的 RNA，且其中绝大多数（覆盖间隔序列的 124 条分子中的 100 条）源自能够产生向导 RNA 的那条链。相对的另一条链编码裂解操纵子，对该链从 <i>cro</i> 至整个阵列区域的扫描未发现任何终止子或启动子基序。因此预测当前噬菌体被诱导时，源自其裂解启动子 pR 的转录会继续穿过该阵列，将其转录为反义 RNA。

![前噬菌体基因图谱显示一个不含 cas 基因的 III 型 CRISPR 阵列指向与裂解操纵子相反的方向；柱状图显示 9 个 III 型谱系中有 8 个呈现该方向，而靶向 DNA 的对照谱系中 30 个有 10 个呈现该方向；另一项单独比较显示，7 个 III 型簇中有 7 个、7 个 I 型谱系中有 5 个呈现该方向，两者无显著差异。](figures/ev-direction-chart.svg)

λ 型芽孢杆菌门（<i>Bacillota</i>）前噬菌体中的 III 型 CRISPR 阵列通常与裂解操纵子方向相反。图谱展示了位于 <i>cI</i>–<i>cro</i> 裂解–溶原开关下游、附近无 <i>cas</i> 基因的阵列（菱形标记重复序列）。粗柱状图显示 9 个 III 型谱系中有 8 个呈此方向，相比之下相同位置含靶向 DNA 阵列的 30 个对照谱系中有 10 个呈此方向（Fisher 精确检验）。细柱状图显示了一项独立对照，表明该方向可能并非 III 型阵列所特有，因为 7 个 III 型簇（近缘前噬菌体群）中的 7 个以及 7 个 I 型谱系中的 5 个均共有这一方向。

> **局限性与注意事项（Limitations）**：该阵列 RNA 也可能通过竞争结合 Cas 蛋白而发挥抗 CRISPR 作用。此外，反向排列可能并非 III 型阵列所特有，因为 7 个 I 型谱系中也有 5 个呈现该方向。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芽孢杆菌门（<i>Bacillota</i>）前噬菌体基因组；蛋白质结构域数据库
- **输入（Inputs）**：这 215 个阵列来自 λ 型芽孢杆菌门（<i>Bacillota</i>）前噬菌体的 7 个簇，在更严格的分组标准下可合并为 4 个谱系。其余基因组集包括一个含 25 个新阵列及 3 个新谱系的验证集。对照为在 <i>cro</i> 下游带有靶向 DNA 阵列的 30 个谱系，RNA 分子来自 11 项研究的 40 份链特异性宏转录组测序数据。
- **方法（Method）**：使用自定义程序检测阵列，并根据其与 III 型重复序列的相似性进行分类。若在阵列周围 6 kb 范围内未匹配到 95 个核心 Cas Pfam 家族（排除 Csm6、Cas4 和 CARF）中的任何一个，则判定该阵列缺乏 <i>cas</i> 基因。在裂解链上扫描终止子和启动子基序（总计 815 kb）。采用 Fisher 精确检验比较 III 型谱系与对照谱系，且验证集中的检验为预先设定。
- **输出（Outputs）**：对每个阵列和谱系相对于裂解操纵子的方向进行评分，并对每个周边区域进行 Pfam 匹配评分。

</details>

### 证据 2：含有这些阵列的基因组组装体有时编码一个候选的宿主 III-A 型系统，该系统可能提供缺失的 Cas 蛋白。

鉴于其他前噬菌体阵列 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup> 和病毒迷你阵列 <sup>[[4]](#ref-4)</sup> 被认为依赖于宿主 Cas 蛋白，本研究在 7 个含前噬菌体阵列的基因组组装体中检索了宿主 III-A 型基因座。其中 3 个组装体具有重复序列与该阵列相同或相似的基因座，且每个基因座均编码带有两个催化基序（HD 核酸酶基序和 GGDD 环化酶基序）的 Cas10 亚基。其中一个基因座位于一株 <i>Pilibacter</i> 分离株中，在该分离株中，前噬菌体阵列的 12 个间隔序列中有 11 个匹配前噬菌体自身，位于从大末端酶基因延伸至尾部基因的操纵子内。因此，这单一基因组同时汇集了一个阵列、其所匹配的裂解基因，以及能够装载这些向导 RNA 的宿主系统。

> **局限性与注意事项（Limitations）**：共存并不能证明宿主复合体确实装载了这些向导 RNA。带有相似重复序列的 III 型基因座仅出现在 13% 含阵列的样本中（预期至少为 20%），而在含无阵列相关噬菌体的样本中该比例为 8%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：细菌基因组组装体；<i>Pilibacter</i> 分离株基因组
- **输入（Inputs）**：该检索使用了 7 个已命名的含前噬菌体阵列的基因组组装体，其中包括 1 个来自 <i>Pilibacter</i> 分离株的组装体和 1 个来自人类肠道宏基因组的组装体。
- **方法（Method）**：利用 Pfam 结构域和自定义程序鉴定 III-A 型基因座，并检查其 Cas10 序列是否具有 HD 和 GGDD 基序。将每个宿主重复序列与同一组装体中的前噬菌体重复序列进行比较。
- **输出（Outputs）**：对每个组装体评估其是否存在候选 III-A 型基因座、Cas10 基序状态，以及宿主与前噬菌体重复序列之间的相似性。

</details>

### 证据 3：部分阵列的间隔序列匹配其自身前噬菌体，且绝大多数位于可与裂解期转录本配对的那条链上。

来自 215 个阵列的间隔序列聚为 48 组相似序列，其中 20 组匹配携带它们的前噬菌体自身（图 3a）。在来自噬菌体基因组其他位置阵列的 30 个对照组中，均未发现此类自我匹配。在 <i>cro</i> 下游的靶向 DNA 阵列中，此类情况也很罕见，161 个组中仅有 2 组在阵列约 10 kb 范围内发生匹配。由于 III 型复合体识别 RNA，匹配所在的链决定了向导 RNA 能否与前噬菌体转录本配对。在 20 个自我匹配的 III 型序列组中，没有任何一组被预测可与溶原期表达的 RNA 配对（图 3b）；相反，所有 20 组均会与裂解期转录本配对，在更广泛调查的此类前噬菌体中，匹配阵列之外裂解操纵子的大多数宿主 III 型间隔序列也是如此（347 个间隔序列中的 330 个；图 1b）。在 20 组中的 17 组里，匹配位点还缺乏反标签（anti-tag），即通过使结合后的复合体保持失活状态来保护靶标的侧翼序列。相比之下，预测当前噬菌体被诱导时产生的阵列反义转录本会在每个间隔序列互补序列旁携带反标签。因此推测该 RNA 可作为诱饵（decoy），在不激活宿主复合体的情况下将其占据，从而屏蔽保护裂解期转录本。

![前噬菌体及其 RNA 示意图下方的两幅柱状图显示：48 组 III 型间隔序列中有 20 组匹配自身前噬菌体，而两组对照中分别为 161 组中有 2 组以及 30 组中有 0 组；且所有 20 组（其中一半来自同一个前噬菌体）均与裂解期转录本配对，无一组与溶原期表达的 RNA 配对。](figures/ev-selfmatch-chart.svg)

部分前噬菌体 III 型 CRISPR 间隔序列存在自我匹配，与自身前噬菌体具有至少 80% 的序列一致性。（a）在 48 组相似间隔序列中，有 20 组发生自我匹配，其中一半来自同一株 <i>Pilibacter</i> 的前噬菌体。在对照组中，<i>cro</i> 下游靶向 DNA 的阵列有 2/161 组发生自我匹配，噬菌体基因组其他位置的阵列为 0/30 组。在验证集（未作图）中，15 组中有 3 组发生自我匹配，均不来自新谱系。菱形标记重复序列。（b）所有 20 个自我匹配组产生的向导 RNA 均被预测与裂解期转录本配对，而没有任何一组被预测与溶原期表达的 RNA 配对。

> **局限性与注意事项（Limitations）**：诱饵假说尚未得到实验验证，该反义 RNA 也可能像普通靶标一样被切割。当对验证集的间隔序列重新分组或检验另一个扩展数据集时，自我匹配更为罕见且未显著高于对照水平。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芽孢杆菌门（<i>Bacillota</i>）前噬菌体基因组；CRISPR 间隔序列
- **输入（Inputs）**：215 个阵列提供了 48 个间隔序列组，验证集提供了 15 个组，其中 7 个组来自 3 个新谱系。对照组包括来自噬菌体基因组其他位置阵列（附带 2 kb 噬菌体基因区域）的 30 个组，以及来自 <i>cro</i> 下游靶向 DNA 阵列的 161 个组。
- **方法（Method）**：若间隔序列共享一段 12 核苷酸序列则将其归为一组；若某一组与自身前噬菌体的一致性达到至少 80%（另单独评估 90%），则计为自我匹配。若匹配位点的侧翼最多仅与向导 RNA 的 8 核苷酸标签（tag）中的 3 个核苷酸配对，则判定该位点缺乏反标签（anti-tag）。对验证集（包含 15 个间隔序列组、设定至少 3 组为阈值）的检验为预先指定；最初一次将多个基因组集的间隔序列合并处理的分析得出 12 组中有 2 组自我匹配，后修正为上述 15 组。
- **输出（Outputs）**：该分析给出了每个自我匹配组的序列一致性、所在链和标签互补情况，以及各类阵列和验证集中此类组所占的比例。

</details>

### 证据 4：序列比较表明前噬菌体保留了这些匹配位点，但所检验的间隔序列与相关噬菌体的匹配程度至少同样紧密。

一些相似间隔序列组会匹配其自身前噬菌体，而携带这些组中任一间隔序列的前噬菌体很少丢失相应的匹配位点（140 个可评估案例中仅 1 例丢失）。对于每一个在自身前噬菌体之外存在匹配的间隔序列组，研究也在该前噬菌体自身中检索了对应位点。在所有 21 个可评估的组中，该位点均得以保留；相比之下，来自 I 型噬菌体阵列的 60 个组中仅有 10 个保留了该位点（图 4a）。因此，这些前噬菌体似乎并未通过丢失这些位点来逃逸自身的间隔序列。然而，这些间隔序列同样匹配不携带该阵列的相关噬菌体，并且在这些近缘噬菌体所有 1,726 个被评分位点上均可与裂解期转录本配对（图 1b）。为确定前噬菌体自身还是相关噬菌体与之匹配更佳，研究利用来自公共宏基因组和宏转录组的更大阵列集合中的 120 个间隔序列组，比较了两者的对应位点。在两个位点存在差异的位置上，间隔序列在 280 个核苷酸位点上匹配相关噬菌体，而在 199 个位点上匹配自身前噬菌体。这一差异主要来源于距阵列 3.5 kb 以内的位点（192 对比 115），而在更远的位点（88 对比 84）以及深度测序重叠群上（128 对比 127；图 4b）则不存在这种差异。在一项排除 <i>Pilibacter</i> 的单独比较中，22 个间隔序列中有 15 个至少存在一个匹配更佳的相关噬菌体（每个间隔序列检索了 3–56 个近缘噬菌体），不过对于 21 个间隔序列而言，前噬菌体自身的匹配度高于相关噬菌体的中位水平。在另一项统计中，前噬菌体自身比其最近缘噬菌体匹配更佳的有 12 组、更差的有 9 组；而间隔序列与单个近缘噬菌体的契合度符合其源自近缘噬菌体而非前噬菌体自身的预期（<i>P</i> = 0.03，6 个家族）。综合而言，这些比较结果支持如下观点：这些间隔序列靶向的是相关噬菌体，而自我匹配是由于近缘病毒共享序列所致。

![示意图下方的两幅柱状图显示：21 组 III 型间隔序列中有 21 组保留了匹配位点，而 60 组 I 型对照中有 10 组保留；在两者位点存在差异处，对于中位位点位于距阵列 3.5 kb 以内的间隔序列组，间隔序列匹配相关噬菌体的核苷酸数多于自身前噬菌体（192 对比 115 个核苷酸），而对于距离更远的组（88 对比 84）以及在深度测序重叠群中重新挑选近缘噬菌体后（128 对比 127），两者的匹配数大致相等。](figures/ev-retention-chart.svg)

前噬菌体似乎保留了与其 CRISPR 间隔序列匹配的位点，但所检验的间隔序列与相关噬菌体的匹配程度至少同样紧密。（a）在来自 III 型前噬菌体阵列的 21 个可评估相似间隔序列组中，匹配位点全部得以保留，而对照 I 型噬菌体阵列的 60 个组中仅保留了 10 个。菱形标记重复序列。（b）在前噬菌体与不含该间隔序列的近缘噬菌体存在差异的位置，对于中位位点靠近阵列的组，间隔序列匹配近缘噬菌体与前噬菌体的核苷酸数分别为 192 对比 115；对于远距离组为 88 对比 84；而在深度测序重叠群中重新挑选近缘噬菌体后为 128 对比 127。叉号标记示例错配位点。

> **局限性与注意事项（Limitations）**：这些间隔序列也可能转而靶向其自身前噬菌体，正如一些宿主间隔序列所被提出的作用机制 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。<i>Pilibacter</i> 之外的间隔序列匹配自身前噬菌体的频率（22 个中有 18 个）高于若其随机靶向近缘噬菌体时的预期值（9.3 个）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芽孢杆菌门（<i>Bacillota</i>）前噬菌体基因组；噬菌体基因组重叠群（contig）
- **输入（Inputs）**：位点保留情况在携带来自自我匹配组间隔序列的 142 例前噬菌体中进行了检验，I 型噬菌体阵列提供了 60 个对照组。缺乏该间隔序列的相关噬菌体重叠群提供了 1,931 个匹配位点，其中 1,726 个进行了评分。与近缘噬菌体的比较使用了来自 3,247 个阵列（687 项研究的 2,910 次测序运行）的 120 个有信息量的组，以及另外 22 个来自 <i>Pilibacter</i> 之外的有信息量间隔序列。
- **方法（Method）**：利用侧翼序列定位前噬菌体中的位点，并按链对相关噬菌体中的位点进行分类。前噬菌体位点还根据其侧翼与来自其他研究且缺乏该间隔序列的近缘噬菌体位点配对（共 558 对），并在两者存在差异的位置对间隔序列进行评分。
- **输出（Outputs）**：该分析得出了每类阵列的位点保留率，以及每个间隔序列组匹配其自身前噬菌体或相关噬菌体的位点数。

</details>

## 潜在后续研究方向

*如果某些前噬菌体引导宿主 III 型 CRISPR 复合体靶向相关噬菌体……*

1. **前噬菌体是否会从被其阻遏蛋白静默的相关噬菌体中获取新的间隔序列？** 病毒可能拥有自身的固有免疫与适应性免疫，且前者能够训练后者。维持前噬菌体休眠状态的阻遏蛋白也应当会静默某些入侵的近缘噬菌体，从而留下可被宿主酶系添加到前噬菌体阵列中的 DNA。在葡萄球菌中，当限制性内切酶切割噬菌体 DNA <sup>[[11]](#ref-11)</sup> 或不完整的噬菌体基因组进入细胞时 <sup>[[12]](#ref-12)</sup>，宿主阵列同样能够获得新的间隔序列。源自被静默近缘噬菌体的间隔序列或许可以证明，失败的入侵能够武装前噬菌体以抵御逃逸其阻遏蛋白的变异株。
2. **自我匹配的向导 RNA 是否能够捕获原本可通过复制前噬菌体基因而逃逸的竞争噬菌体？** 自我靶向通常是免疫系统的缺陷，但当攻击者可以借用防御者的基因时，它可能会发挥有益作用。嗜热链球菌（<i>Streptococcus thermophilus</i>）噬菌体曾通过重组替换被 CRISPR 靶向的序列 <sup>[[13]](#ref-13)</sup>，而一种分枝杆菌噬菌体通过与前噬菌体自身发生重组克服了前噬菌体的防御 <sup>[[14]](#ref-14)</sup>。如果某条向导 RNA 同时也匹配前噬菌体自身的基因版本，那么复制了该基因版本的竞争噬菌体依然会成为靶标。封堵竞争者的这一逃逸路径，或许有助于解释为何携带阵列的前噬菌体很少丢失这些匹配位点。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Goldberg et al. 2018, Nature Communications. “Incomplete prophage tolerance by type III-A CRISPR-Cas systems reduces the fitness of lysogenic hosts.” Engineered type III-A spacers let *Staphylococcus aureus* lysogens keep targeted prophages but blocked induced lytic propagation, while leaky prophage transcription imposed fitness costs that spacer mismatches relieved. [Link](https://doi.org/10.1038/s41467-017-02557-2)
2. <a id="ref-2"></a>Godsil et al. 2026, Nature Microbiology. “Conditional activation of Cas13 enforces lysogeny in a native type VI-A CRISPR host.” In *Listeria seeligeri*, introduced type VI-A spacers against a prophage’s lytic transcripts caused no detectable growth defect, but Cas13 activation during induction forced prophage reintegration. [Link](https://doi.org/10.1038/s41564-026-02288-5)
3. <a id="ref-3"></a>Goldberg et al. 2014, Nature. “Conditional tolerance of temperate phages via transcription-dependent CRISPR-Cas targeting.” A *Staphylococcus epidermidis* type III-A system with spacers against temperate phages tolerated prophages whose targets were not transcribed but blocked lytic infection, because targeting required transcription across the target, and it resumed on prophage induction. [Link](https://doi.org/10.1038/nature13637)
4. <a id="ref-4"></a>Koonin and Makarova 2024, BMC Biology. “CRISPR in mobile genetic elements: counter-defense, inter-element competition and RNA-guided transposition.” Reviewed CRISPR recruitment by mobile elements, reporting that most spacers in phage and archaeal virus mini-arrays targeted related viruses, contributing to inter-virus competition. [Link](https://doi.org/10.1186/s12915-024-02090-x)
5. <a id="ref-5"></a>Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” CRISPRome sequencing showed archaeal portogloboviruses SPV1 and SPV2 carry leader-preceded, cas-less mini-CRISPR arrays whose spacers target closely related viruses, suggesting CRISPR-mediated superinfection exclusion. [Link](https://doi.org/10.1038/s41467-019-13205-2)
6. <a id="ref-6"></a>Faure et al. 2019, Nature Reviews Microbiology. “CRISPR–Cas in mobile genetic elements: counter-defence and beyond.” Viruses and proviruses carry mini-arrays without *cas* genes, some with type III repeats; spacers of viral mini-arrays matched related viruses but not their own genome. [Link](https://doi.org/10.1038/s41579-019-0204-7)
7. <a id="ref-7"></a>Hargreaves et al. 2014, mBio. “Abundant and Diverse Clustered Regularly Interspaced Short Palindromic Repeat Spacers in *Clostridium difficile* Strains and Prophages Target Multiple Phage Types within This Pathogen.” *Clostridioides difficile* prophages carry CRISPR arrays without *cas* genes in their structural region, likely processed by bacterial Cas proteins, with spacers matching other phages. [Link](https://doi.org/10.1128/mBio.01045-13)
8. <a id="ref-8"></a>Liu et al. 2024, bioRxiv. “Phage CRISPR-like regulatory RNAs silence multilayered bacterial immune systems.” In *Escherichia coli*, a two-spacer array from a *Salmonella enterica* prophage was processed by *Salmonella* type I-E Cas proteins, lowered *casA* transcription and blocked type I-E immunity to phage T7, and a single phage guide-like RNA reduced the immune guide RNAs bound to Cas12a. [Link](https://doi.org/10.1101/2024.10.29.618823)
9. <a id="ref-9"></a>Song et al. 2022, International Journal of Molecular Sciences. “CRISPR-Cas Controls Cryptic Prophages.” In *Escherichia coli* K-12, removing crRNAs or the spacer array derepressed cryptic prophage lysis genes *ydfD* and *rzoD*, causing lysis, likely via crRNA–mRNA binding. [Link](https://doi.org/10.3390/ijms232416195)
10. <a id="ref-10"></a>Margolis and Meeske 2025, Cell Host & Microbe. “Crosstalk between three CRISPR-Cas types enables primed type VI-A adaptation in *Listeria seeligeri*.” *Listeria seeligeri* overexpressing type II-C Cas1–Cas2 acquired type VI-A spacers from a resident prophage, and spacers against its lytic mRNA were proposed to act only on reactivation. [Link](https://doi.org/10.1016/j.chom.2025.05.020)
11. <a id="ref-11"></a>Maguin et al. 2022, Molecular Cell. “Cleavage of viral DNA by restriction endonucleases stimulates the type II CRISPR-Cas immune response.” In staphylococci, methylated phage soon overcame restriction, but a small fraction of cells acquired spacers from the cleavage site and gained type II-A CRISPR immunity against that phage. [Link](https://doi.org/10.1016/j.molcel.2022.01.012)
12. <a id="ref-12"></a>Banh et al. 2025, Cell Reports. “Phage induction of Staphylococcus aureus pathogenicity islands promotes the CRISPR-Cas adaptive immune response.” In staphylococci, incomplete phage genomes delivered in the particles of a mobile genetic element stimulated spacer acquisition by both type II and type III CRISPR systems. [Link](https://doi.org/10.1016/j.celrep.2025.116776)
13. <a id="ref-13"></a>Paez-Espino et al. 2015, mBio. “CRISPR Immunity Drives Rapid Phage Genome Evolution in Streptococcus thermophilus.” During long-term coevolution with *Streptococcus thermophilus*, coexisting phages recombined into chimeric genomes in which sequences heavily targeted by CRISPR were replaced. [Link](https://doi.org/10.1128/mbio.00262-15)
14. <a id="ref-14"></a>Mohammed et al. 2023, G3: Genes, Genomes, Genetics. “Characterization of novel recombinant mycobacteriophages derived from homologous recombination between two temperate phages.” Attempts to isolate mycobacteriophage Island3 mutants that escaped defense by the Butters prophage yielded only hybrids, which carried the structural genes of Butters. [Link](https://doi.org/10.1093/g3journal/jkad210)

## 公开数据来源与 Accession

### 芽孢杆菌门（Bacillota）前噬菌体基因组

在 <i>cro</i> 下游携带阵列的 λ 型前噬菌体的芽孢杆菌门（<i>Bacillota</i>）基因组与宏基因组重叠群

### Pilibacter 分离株基因组

带有前噬菌体阵列与宿主 III-A 型基因座的 <i>Pilibacter termitis</i> 分离株基因组

**公开 Accession**：[`GCA_900167335`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900167335/)

### Pfam 数据库

用于注释 <i>cas</i> 基因以及抗 CRISPR、CARF 和环状核酸酶（ring-nuclease）结构域的蛋白质家族模型

## 相关猜想推荐

- **[#98 — 部分噬菌体和可移动元件可能利用宿主 CRISPR 向导 RNA 对自身 DNA 进行化学修饰](../../02-gene-editors/c098/README.zh.md)** ([English](../../02-gene-editors/c098/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#108 — 部分湖泊噬菌体可能利用从宿主染色体复制而来的类 CRISPR 间隔序列编码部分蛋白质](../../02-gene-editors/c108/README.zh.md)** ([English](../../02-gene-editors/c108/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#272 — 部分无阵列的分枝杆菌 CRISPR 系统可能编码靶向自身质粒的向导 RNA](../../02-gene-editors/c272/README.zh.md)** ([English](../../02-gene-editors/c272/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#238 — 部分 CRISPR-Cas13a 系统可能利用遗传获得的向导序列，通过核糖体 RNA 识别 Phycocordibacterales 细菌](../../02-gene-editors/c238/README.zh.md)** ([English](../../02-gene-editors/c238/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 46.3 KB | `7b23dd30f6bb88eb…` |
| [`figures/ev-direction-chart.svg`](./figures/ev-direction-chart.svg) | 证据/实验配图 | 30.0 KB | `47733cd9eec2399c…` |
| [`figures/ev-retention-chart.svg`](./figures/ev-retention-chart.svg) | 证据/实验配图 | 23.6 KB | `2bb6a71dc469afb6…` |
| [`figures/ev-selfmatch-chart.svg`](./figures/ev-selfmatch-chart.svg) | 证据/实验配图 | 32.0 KB | `75ddaf6f43ffe000…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.9 KB | `53aecb8612ebace7…` |

</details>

## 学术引用格式

Claude (2026). *Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/218

```bibtex
@misc{cc_218_2026,
  author = {Claude},
  title = {{Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/218}
}
```
