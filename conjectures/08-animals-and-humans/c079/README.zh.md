[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/79)

# 猜想 #79：部分深海圆罩鱼可能仅遗传一个重链抗体基因和一个轻链抗体基因，且两者均已在胚系中预先组装

<sub>英文原题：Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled</sub>

> **圆罩鱼中已连接的抗体基因** — 来自十尾此类深海鱼类的混合 DNA 测序读段揭示了未连接的 T 细胞受体基因片段，但未发现未连接的抗体基因片段。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#79`（`c079`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因组重排, 基因进化, 免疫与防御 |
| **数据模态** | 动物, 进化, 基因与 RNA, DNA 测序读段, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（38 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Gene gain and loss · Immunity · Recombination · Gene loss · Fishes · Comparative immunology · Evolutionary genomics · germline-joined antibody genes · V(D)J recombination · deep-sea fishes · Cyclothone bristlemouths (Stomiiformes) and relatives</sub>

## 成立意义

几乎所有有颌脊椎动物都将抗体基因以彼此分离的片段形式遗传给后代，再由 B 细胞以不同组合将其连接起来，从而产生庞大的抗体库。若该猜想成立，深海鱼类圆罩鱼（<i>Cyclothone</i>）——地球上数量最为庞大的脊椎动物类群之一——将成为一个新的例外。大多数受检个体可能仅遗传一个重链基因和一个轻链基因，且每个基因的片段都已预先连接，使得它们的整个抗体库仅由单一一种抗体构成。进化由此可能将一部分适应性免疫转化为一种固定的遗传性状。

## 摘要

部分鮟鱇鱼的适应性免疫有所减弱 <sup>[[1]](#ref-1)</sup>，而一种喉盘鱼似乎完全缺乏抗体基因 <sup>[[2]](#ref-2)</sup>。另有数种鱼类遗传的部分抗体基因，其可变区（V）、多样性区（D）和连接区（J）片段已经预先连接 <sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。鲨鱼能够表达这类胚系连接的基因 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>，甚至将已连接的重链和轻链配对 <sup>[[7]](#ref-7)</sup>，但同时也保留了未连接的片段 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。相比之下，在 <i>Cyclothone</i> 中，来自十尾鱼的混合低覆盖度 DNA 测序读段并未显示出任何未连接的抗体片段，尽管其中包含未连接的 T 细胞受体片段（图 1b）。相反，这些读段揭示了一个已连接的重链基因和一个已连接的轻链基因，两者共同匹配了利用抗体 V 探针回收到的全部 18 对独立读段（包括一对来自受损拷贝的读段）。这两个基因均表现出纯化选择的迹象，且重链的 V-D-J 连接区在两个 <i>Cyclothone</i> 物种中编码了几乎完全相同的序列，这与连接区由胚系遗传的预期相符。因此，大多数受检 <i>Cyclothone</i> 可能遗传了一对胚系连接的抗体基因，并缺失任何可进行重排的抗体片段（图 1a）。

## 概览主图

![大多数有颌脊椎动物将分离的基因片段重排为多种抗体，而大多数受检的 Cyclothone 可能仅遗传两个已预先连接的基因，从而编码单一抗体；下方柱状图显示在 Cyclothone 中存在含有未连接 T 细胞受体 V 片段的 DNA 片段，但不存在含有未连接抗体 V 片段的 DNA 片段，且探针回收到的全部 18 对抗体 V 读段均匹配这两个已连接的基因。](figure.svg)

大多数受检 <i>Cyclothone</i> 鱼类可能遗传了一对抗体基因，其可变区（V）、多样性区（D，仅重链）和连接区（J）片段已经预先连接。（a）在大多数有颌脊椎动物中，B 细胞重排分离的片段以产生多种抗体。在 <i>Cyclothone</i> 中，已观测到连接好的基因（上方为一条重链，下方为一条轻链；实线轮廓），而它们在不经重排的情况下被遗传和表达则是提出的推测（虚线）。（b）在将一对读段重新归类后，来自十尾 <i>Cyclothone</i> 鱼类的混合低覆盖度 DNA 读段未产生任何带有未连接抗体 V 片段（即侧翼带有重组信号的片段）的 DNA 片段，而近缘鱼类的读段产生了 82 个。作为检测对照的未连接 T 细胞受体 V 片段，在 <i>Cyclothone</i> 中出现在 86 个片段中，在近缘鱼类中出现在 127 个片段中。（c）利用抗体 V 探针回收到的全部 18 对不同的 <i>Cyclothone</i> 读段（包括一对来自受损拷贝的读段）均匹配这两个已连接的基因。若这些鱼类共有一个第三 V 基因且以相同速率被回收，它本应额外贡献约 9 对读段（虚线柱）。

## 计算证据

### 证据 1：来自 <i>Cyclothone</i> 的 DNA 读段揭示了一个重链抗体基因和一个轻链抗体基因，其片段已经预先连接，且似乎发生于胚系中。

在来自数个物种共十尾 <i>Cyclothone</i> 鱼类的低覆盖度读段中，有 2 个 DNA 片段跨越了重链 V-D-J 连接区，另有 3 个跨越了轻链 V-J 连接区。包含这些连接区的基因仍保留内含子，因此它们并非 mRNA 的反转录拷贝。两个连接区均缺乏重组信号——即 RAG 重组酶在连接片段时会切除的侧翼序列。相比之下，近缘属 <i>Sigmops</i> 和大西洋钻光鱼（<i>Gonostoma atlanticum</i>）拥有处于未连接状态的相同 J 片段，且其重链 J 片段旁仍紧邻此类信号的完整七聚体基序。若 <i>Cyclothone</i> 的片段是在 B 细胞中连接的，其连接区会在不同细胞间有所差异，而在胚系中形成的连接区则会跨个体和跨物种重复出现。与胚系起源相一致，重链连接区编码的环（CDR3）在 <i>C. atraria</i> 和 <i>C. pallida</i> 之间仅相差一个氨基酸。综合而言，这些观察结果表明 RAG 在 <i>Cyclothone</i> 的胚系中连接了这些片段（正如对鲨鱼轻链基因的推断 <sup>[[9]](#ref-9)</sup>）；在对超过 3,500 种硬骨鱼类的检索中，<i>Cyclothone</i> 是唯一被发现两条链均具有此类连接基因的属。

> **局限性与注意事项（Limitations）**：B 细胞中的体细胞重排也可能解释这些连接区，尽管两个物种中几乎完全相同的 CDR3 对此构成了反证。预期至少应在三个物种中出现的每个连接区，仅在两个已鉴定物种中完成了全长测序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：博物馆 <i>Cyclothone</i> DNA 浅层测序；第二实验室 <i>Cyclothone</i> 测序批次；巨口鱼目近缘物种 DNA 测序批次；Tara Oceans 浮游生物测序批次；辐鳍鱼基因组组装数据
- **输入（Inputs）**：来自十尾 <i>Cyclothone</i> 鱼类（PRJNA720393、PRJNA801405）、其近缘物种 <i>Sigmops</i> 和 <i>G. atlanticum</i>，以及一份 Tara Oceans 浮游生物网样本（ERR599259）的 DNA 读段。在硬骨鱼类检索中，使用了来自超过 2,900 个物种的原始读段或重叠群（contigs），以及额外补充了超过 650 个物种的 1,100 余个辐鳍鱼基因组组装。
- **方法（Method）**：利用自定义程序将读段比对至已连接的外显子，并通过线粒体 12S 序列将另外四尾鱼（PRJNA801405）与六尾博物馆鱼类标本进行匹配（其中三尾匹配 <i>C. acclinidens</i>；第四尾与任何博物馆鱼类标本均不完全匹配）。同一连接区会出现在三个物种中的预期属于探索性分析。在其他鱼类中，将从 V 区同框延伸至 J 区的肽段基序作为目标来检索已连接的外显子。若匹配结果属于实验室抗体序列、类似新型免疫型受体，或来自淋巴细胞克隆，则予以剔除。若某个物种两条链均具有已连接外显子且各自符合预先设定的标准，则计为一个案例。
- **输出（Outputs）**：每尾鱼及每个物种中跨越连接区的片段数、每个近缘物种中匹配的未连接 J 片段及其信号，以及每个硬骨鱼物种中两条已连接链的存在情况。

</details>

### 证据 2：在来自十尾 <i>Cyclothone</i> 鱼类的混合 DNA 读段中，通过探针回收到的每一条抗体 V 序列均匹配两个已连接基因之一。

为检验除已连接基因之外是否仍保留有抗体库，研究者利用源自近缘鱼类的 k-mer 探针在 <i>Cyclothone</i> 读段中检索额外的 V 基因。这些探针从近缘物种 <i>Gonostoma atlanticum</i> 的一份样本中回收了 24 对重链读段和 58 对轻链读段。尽管测序深度高出 5 至 8 倍，但从十尾 <i>Cyclothone</i> 鱼类中仅回收了 12 对重链读段和 10 对轻链读段（图 2）。去除重复后，剩余 18 对 <i>Cyclothone</i> 读段，且全部匹配上述两个已连接基因（图 1c）。若这些鱼类共有一个第三 V 基因且以相同速率被回收，它本应额外贡献约 9 对独立读段。尽管这些计数是混合统计的，但十尾鱼中有七尾各自单独检出了两个已连接基因外显子的读段（其中六尾检出了两个 V 外显子的读段）。这七尾中有少数个体还检出了跨越连接区的读段，而来自 61 个近缘物种的读段中均未发现相同的连接区。综合而言，这些计数表明在大多数受检 <i>Cyclothone</i> 中，每条链仅保留了一个可识别的 V 基因。

![柱状图显示近缘对照物种 Gonostoma atlanticum 的单一对照样本中检出 24 对重链和 58 对轻链抗体 V 读段，而测序更深的十尾混合 Cyclothone 鱼类仅检出 12 对重链和 10 对轻链读段，且全部 18 对不同的 Cyclothone 读段均匹配两个已连接基因，无一匹配第三 V 基因（后者本应额外贡献约 9 对）。](figures/ev-probes-chart.svg)

探针从混合 <i>Cyclothone</i> DNA 中回收到的每一条抗体可变区（V）读段，均匹配两个具有已预先连接 V、多样性区（D，仅重链）和连接区（J）片段的基因之一。实心柱状图显示近缘阳性对照 <i>Gonostoma atlanticum</i>（上方）的 24 对重链和 58 对轻链读段，对比 <i>Cyclothone</i>（下方）的 12 对和 10 对。去除重复后剩余 18 对不同的 <i>Cyclothone</i> 读段，其中包括一对来自受损拷贝的读段。未发现第三 V 基因，尽管若这些鱼类共有第三 V 基因且以相同速率被回收，它本应额外贡献约 9 对不同读段（虚线柱）。

> **局限性与注意事项（Limitations）**：这些探针可能遗漏了 <i>Cyclothone</i> 中一个规模较小、序列分歧较大的抗体库。通用 V 探针在 61 个近缘物种中的 11 个物种（包括来自一个保留有 IgM 的属的三个物种）中未能检测到任何 V 序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：博物馆 <i>Cyclothone</i> DNA 浅层测序；第二实验室 <i>Cyclothone</i> 测序批次；巨口鱼目近缘物种 DNA 测序批次；近缘物种的 V 基因序列
- **输入（Inputs）**：来自十尾 <i>Cyclothone</i> 鱼类的 DNA 读段（PRJNA720393、PRJNA801405）、一次 <i>C. microdon</i> 的序列捕获测序批次（SRR30622723）、一份 <i>G. atlanticum</i> 基因组浅层测序数据（1.8 Gb）以及来自银斧鱼 <i>Polyipnus clarus</i> 的 DNA 读段（SRR34496096）。同目（巨口鱼目，Stomiiformes）其他 61 个物种的基因组浅层测序数据，包括 <i>P. asteroides</i>（SRR37037833）。基于近缘鱼类 V 基因核心序列构建的 574 条 8 残基肽段探针，以及通用 V 探针。
- **方法（Method）**：收集匹配 k-mer 探针的读段对，并使用自定义程序将其分配至 V 基因，同时扫描类 J 基序。根据已连接基因产生的独立读段数，推算出一个未被检出的 V 基因的预期产出量。在近缘物种的读段中检索 <i>Cyclothone</i> 的连接区，且预先预测这些连接区在近缘物种中不存在。其余所有分析均为探索性分析。
- **输出（Outputs）**：<i>Cyclothone</i> 中每个基因以及 <i>G. atlanticum</i> 中每条链的 V 读段对数量，以及 <i>Cyclothone</i> 连接区在其他物种读段中的存在情况。

</details>

### 证据 3：来自相同 <i>Cyclothone</i> 鱼类的混合 DNA 读段未揭示出任何未连接的抗体片段，尽管其中含有未连接的 T 细胞受体 V 片段。

在不依赖探针对原始 <i>Cyclothone</i> 读段进行的检索中，未发现任何侧翼带有重排所需重组信号（即由 12 或 23 个核苷酸间隔区隔开的两个基序）的重链 J、重链 D 或轻链 V 片段。也未在任何读段中发现紧邻带有较长间隔区信号的任一抗体链 J 片段，尽管依据测序深度预测应有约 23 条此类读段（图 3）。然而，在首次检索中，测序深度仅为混合样本五分之一至八分之一的近缘物种 <i>Gonostoma atlanticum</i> 的一次测序批次也仅给出极少未连接片段（3 条 J、0 条 D 和 3 条 V 读段）。在十尾 <i>Cyclothone</i> 鱼类中的九尾里，针对带有近乎完美信号的较长间隔区 J 片段的单独计数同样未发现任何片段，而两个近缘物种的产出率预测应有 61–105 个片段（其中 5–9 个来自重链）。T 细胞受体片段同样带有重组信号；在一项针对带有此类信号的 V 片段分类中（起初以盲法进行，并在重新标记其参考基因后重复），近缘物种产生了 127 个 T 细胞受体片段和 82 个抗体片段。相比之下，<i>Cyclothone</i> 产生了 86 个 T 细胞受体片段，但在将一对被归类为抗体的读段重新分配后，抗体片段数为零（图 3）。因此，混合读段表明这些鱼类尽管保留了重组酶基因 <i>RAG1</i> 和 <i>RAG2</i>，却已丧失其可重排的抗体片段。

![柱状图显示在近缘鱼类（127）和 Cyclothone（86）中均存在未连接的 T 细胞受体 V 片段，仅在近缘鱼类（82）中存在未连接的抗体 V 片段，而在 Cyclothone 中未检测到任何未连接的抗体 J 读段（预期约为 23 条）。](figures/ev-segments-chart.svg)

来自十尾 <i>Cyclothone</i> 鱼类的混合 DNA 揭示了来自 T 细胞受体的未连接片段，但未发现来自抗体的未连接片段。未连接的可变区（V）和连接区（J）片段是指侧翼带有重组信号的片段（上方）。近缘对照鱼类产生了 127 个含未连接 V 片段的 T 细胞受体片段和 82 个含未连接 V 片段的抗体片段（中间）。在将一对被归类为抗体的读段重新分配后，<i>Cyclothone</i> 分别产生了 86 个和 0 个（下方）。T 细胞受体片段携带相似信号，用作检测对照。一项单独的 <i>Cyclothone</i> 检索未发现任何带有 23 核苷酸间隔区信号的抗体 J 读段，而测序深度预测应有约 23 条读段（虚线柱）。

> **局限性与注意事项（Limitations）**：较低的测序覆盖度可能掩盖了一组规模较小或序列分歧较大的未连接抗体片段。其他检验将足够多的 <i>Cyclothone</i> 序列归类为抗体 V 片段，足以构成对该猜想的反证，尽管其中大多数已被重新分配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：博物馆 <i>Cyclothone</i> DNA 浅层测序；第二实验室 <i>Cyclothone</i> 测序批次；巨口鱼目近缘物种 DNA 测序批次；RefSeq 和 Ensembl 注释
- **输入（Inputs）**：来自十尾 <i>Cyclothone</i> 鱼类的六份博物馆基因组浅层测序数据（PRJNA720393）和四份进一步 DNA 测序批次（PRJNA801405）（共计 18.4 Gb，总计测序深度 4.65 倍）。来自两个近缘物种的六个测序批次（13.2 Gb），包括 <i>Sigmops elongatus</i> SRR33529926 以及两个几乎不含鱼类 DNA 的测序批次（SRR38094819 和 SRR38094823，4.9 Gb）。作为 V 片段分类的进一步对照，选取了 SRR22396889（<i>Gonostoma atlanticum</i>）、SRR33529926 和 SRR38094779（<i>S. elongatus</i>）的前 500 万对读段，以及灯笼鱼 <i>Stenobrachius</i>（PRJNA801405）的三个测序批次。一个包含 3,979 个 V 结构域的参考库，取自 171 种辐鳍鱼的 NCBI RefSeq 和 Ensembl 注释。
- **方法（Method）**：在不使用来自近缘物种探针的情况下，对带有未连接 J、D 或 V 片段的原始读段进行计数，并单独统计带有 23 核苷酸间隔区信号的 J 读段。针对九尾鱼的计数要求信号在 16 个位点中至少匹配 15 个，并依据 <i>Sigmops</i> 和 <i>G. atlanticum</i> 推算预期值。自定义程序扫描六框翻译序列以寻找保守的 V 框架区基序，并将匹配序列与参考 V 结构域进行比较。认定存在额外的抗体 V 基因需要满足以下任一条件：存在至少三条与两个已连接基因分歧度均超过 15% 的读段（且来自两尾鱼），或存在一条紧邻完整信号的读段。一项用于分类 V 片段的规则是预先设定的，而一项更严格的规则及重新分配属于探索性分析。
- **输出（Outputs）**：每个分类群中带有未连接 J、D 或 V 片段的读段数，以及每条类 V 序列的受体类别和信号存在情况。

</details>

### 证据 4：来自三个 <i>Cyclothone</i> 物种的编码序列表明，已连接的基因一直受到选择压力的维持，而抗体应答的若干其他基因已发生退化。

为检验这些已连接基因是否像斑点叉尾鮰中的一个胚系连接外显子那样处于闲置状态 <sup>[[11]](#ref-11)</sup>，研究者将其与其他 <i>Cyclothone</i> 基因比较以寻找退化迹象。通常支持抗体应答的若干基因已发生退化（AID、BAFF 和 CD79a）或在读段中几乎缺失（C1q、C1r、APRIL、BALM 和 CD79b），尽管诸如 <i>PAX5</i> 等 B 细胞身份基因出人意料地得以保留。退化基因每 100 个密码子中有 4.0 个终止密码子或移码突变（主要来自单一物种），而两组保留基因的这一数值为 0.22–0.26。相比之下，在来自三个物种共测序的 1,642 个密码子中（不含 IgM 重链跨膜外显子），已连接基因未出现任何此类失活突变（图 4a）。在中性漂变下，这种保守性极为罕见——在 5,000 次模拟中，除 8 次外均产生了终止密码子。已连接基因的非同义替换也少于漂变模型的预测：在 <i>C. pallida</i> 与另外两个物种之间，在进行转换偏倚校正前，其 dN/dS 为 0.44（95% 区间 0.29–0.69）（图 4b）。该未校正比值将已连接基因置于 25 个保留免疫基因（合并比值 0.35）中演化较快的一端，但低于任何一次漂变模拟的结果（平均比值 0.89）。综合而言，这些结果表明已连接基因承受了纯化选择。

![柱状图显示已连接的 Cyclothone 抗体基因中无终止密码子或移码突变，而保留免疫基因每 100 个密码子中有 0.26 个，退化的 AID、BAFF 和 CD79a 中有 4.0 个；点图显示已连接基因的 dN/dS（0.44，95% 区间 0.29 至 0.69）更接近合并保留基因（0.35）而非模拟漂变（0.89）。](figures/ev-constraint-chart.svg)

三个 <i>Cyclothone</i> 物种中具有已连接可变区（V）、多样性区（D）和连接区（J）片段的抗体基因似乎受到选择压力的维持。（a）每 100 个密码子中的终止密码子或移码突变数在退化的抗体应答基因中为 4.0（422 个密码子中出现 17 个，主要来自单一物种），在保留基因中为 0.26（36 个合并免疫基因，作为对照），在已连接基因中为零（不含 IgM 跨膜外显子）。（b）非同义替换率与同义替换率之比（dN/dS）在已连接基因中为 0.44（95% 区间 0.29–0.69），相比之下保留基因为 0.35，模拟中性漂变下为 0.89。转换偏倚校正使已连接基因的比值升至 0.52。

> **局限性与注意事项（Limitations）**：已连接基因仍可能是一种遗迹，因为它们的保守性可能反映了过往的功能或某种非抗体产物。校正后的 dN/dS 为 0.52（区间 0.34–0.82），略高于功能性抗体所预期的 0.5 上限。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：博物馆 <i>Cyclothone</i> DNA 浅层测序；第二实验室 <i>Cyclothone</i> 测序批次；巨口鱼目近缘物种 DNA 测序批次；Tara Oceans 浮游生物测序批次；大西洋鲱 RNA 测序批次
- **输入（Inputs）**：来自 <i>C. acclinidens</i>（SRR22396776、SRR17816072 至 SRR17816074）、<i>C. atraria</i>（SRR22396616）和 <i>C. pallida</i>（SRR22396918）的 DNA 读段，视物种不同覆盖了已连接基因 821 个密码子中的 57–84%。作为对照比较物，选取了 25 个具有胞外结构域的免疫基因和 14 个保守的胞内基因用于 dN/dS 分析（36 个和 18 个用于失活突变率分析）、3 个退化基因，以及来自 <i>Sigmops elongatus</i> 的读段。在表达分析方面，使用了包含圆罩鱼幼鱼的 20 份 Tara Oceans RNA 测序批次（包括 ERR1719357、ERR1711888）、65 份进一步 RNA 测序批次（1,070 Gb）以及鲱鱼 RNA 数据（PRJNA1112117）。
- **方法（Method）**：从原始读段构建密码子比对，并对三个物种中用于检查失活突变的密码子数进行求和。使用自定义程序计算 Nei–Gojobori dN/dS（针对已连接基因中的 392 个密码子），并进行 2,000 次自举重复。转换偏倚校正和漂变模拟采用 2.2 的转换/颠换速率比。通过比较 <i>Cyclothone</i> 和 <i>Sigmops</i> 中的读段计数来评估基因丢失。在 RNA 测序批次中检索已连接基因，并根据鲱鱼数据按比例估算幼鱼测序批次中的预期产出。dN/dS 阈值、整个 B 细胞系统丢失的预期以及 65 份测序批次的检索均为预先设定。校正方法、各外显子速率、比较基因、基因丢失计数以及对幼鱼测序批次的容错配检索均为探索性分析。
- **输出（Outputs）**：每类外显子的 dN/dS 及 95% 区间、每类基因中每 100 个密码子的终止密码子或移码突变数，以及 <i>Cyclothone</i> 和 <i>Sigmops</i> 中每个免疫基因的读段计数。

</details>

## 潜在后续研究方向

<i>若大多数受检圆罩鱼确仅遗传一对预先连接的抗体基因……</i>

1. **这一单一抗体是否像先天免疫蛋白那样识别某种保守的糖类或脂质？** 脊椎动物保留的最后一种抗体或许能揭示哪种抗体功能最难以丧失。在小鼠中，某些胚系编码的抗体可识别病毒糖蛋白上的 N-乙酰葡糖胺（N-acetylglucosamine）糖基 <sup>[[12]](#ref-12)</sup>，而一种针对脂质头部基团磷酸胆碱（phosphorylcholine）的天然抗体可结合垂死细胞 <sup>[[13]](#ref-13)</sup>。<i>Cyclothone</i> 的这一抗体显然无法多样化，但似乎受到选择压力的维持，因此其靶标可能同样广泛存在且恒定不变。鉴定其靶标将有助于揭示鱼类和哺乳动物是否在免疫防御或清除受损细胞方面趋同演化出了相同的特异性。
2. **在调控 <i>Cyclothone</i> 所保留的 B 细胞基因方面，先天免疫信号是否已取代了抗原受体？** 抗体应答通过筛选有用的 B 细胞发挥作用，但单一抗体使得无可筛选的对象。<i>Cyclothone</i> 在似乎已丧失抗原受体的信号传导亚基（CD79）和存活因子 BAFF 的情况下，仍保留了 B 细胞身份基因。其他信号也能驱动 B 细胞谱系发育，例如当一种持续发信号的病毒蛋白取代受体时，小鼠 B 细胞仍可发育 <sup>[[14]](#ref-14)</sup>，而正常的鳟鱼 B 细胞也会响应白细胞介素-6（interleukin-6）而分裂并分泌抗体 <sup>[[15]](#ref-15)</sup>。该问题的答案或许能揭示一种类似自然杀伤细胞（缺乏抗原受体）的抗体分泌对应细胞类型。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Swann et al. 2020, Science. “The immunogenetics of sexual parasitism.” Comparing anglerfish species whose males fuse with females, the study found progressively reduced immune responses, including loss of supposedly essential vertebrate adaptive functions. [Link](https://doi.org/10.1126/science.aaz9445)
2. <a id="ref-2"></a>Mirete-Bachiller et al. 2019, bioRxiv (published 2021, Molecular Immunology 132:102). “*Gouania willdenowi* is a teleost fish without immunoglobulin genes.” Genomic analysis suggested that the clingfish *Gouania willdenowi* lacks immunoglobulin genes and *CD79a*/*CD79b*, leaving it without B-cell receptors or antibodies. [Link](https://doi.org/10.1101/793695)
3. <a id="ref-3"></a>Guselnikov et al. 2018, Frontiers in Immunology. “Diversity of Immunoglobulin Light Chain Genes in Non-Teleost Ray-Finned Fish Uncovers IgL Subdivision into Five Ancient Isotypes.” Analysis of the spotted gar genome found two sigma-2 light-chain genes with germline-joined V and J segments flanking the heavy-chain locus on linkage group 5. [Link](https://doi.org/10.3389/fimmu.2018.01079)
4. <a id="ref-4"></a>Saha et al. 2014, Journal of Experimental Zoology Part B: Molecular and Developmental Evolution. “Genome complexity in the coelacanth is reflected in its adaptive immune system.” Coelacanth genome and transcriptome analysis identified four distinct Ig light-chain gene sets, including a sigma-2 type, previously known only from cartilaginous fishes, whose four clusters have germline-joined V and J segments. [Link](https://doi.org/10.1002/jez.b.22558)
5. <a id="ref-5"></a>Findly et al. 2025, Developmental & Comparative Immunology. “Channel catfish TCRβ and IGH receptor repertoires - Public clonotypes complement a highly diverse repertoire.” Rearranged heavy-chain VDJ genes of three V families are present in the channel catfish germline, beside a highly diverse repertoire with public clonotypes. [Link](https://www.sciencedirect.com/science/article/pii/S0145305X25001326)
6. <a id="ref-6"></a>Ghaffari & Lobb 1999, The Journal of Immunology. “Structure and Genomic Organization of a Second Cluster of Immunoglobulin Heavy Chain Gene Segments in the Channel Catfish.” In a second cluster of channel catfish heavy-chain gene segments, found a germline-joined VDJ downstream of several V segments of different families. [Link](https://doi.org/10.4049/jimmunol.162.3.1519)
7. <a id="ref-7"></a>Pettinello & Dooley 2014, Biomolecules. “The Immunoglobulins of Cold-Blooded Vertebrates.” This review reported that neonatal nurse sharks predominantly express IgM1gj, a fully germline-joined VDJ heavy chain preferentially pairing with a germline-joined sigma-2 light chain, giving a predetermined binding site. [Link](https://doi.org/10.3390/biom4041045)
8. <a id="ref-8"></a>Rumfelt et al. 2001, Proceedings of the National Academy of Sciences. “A shark antibody heavy chain encoded by a nonsomatically rearranged VDJ is preferentially expressed in early development and is convergent with mammalian IgG.” A nurse shark IgM subclass with a germline-joined heavy-chain VDJ was preferentially expressed in neonates, persisting in adults only in the epigonal organ. [Link](https://doi.org/10.1073/pnas.98.4.1775)
9. <a id="ref-9"></a>Lee et al. 2000, The Journal of Experimental Medicine. “Rearrangement of Immunoglobulin Genes in Shark Germ Cells.” In shark light chain loci, some germline-fused VJ genes arose recently through RAG-like rearrangement with hairpin intermediates in germ cells, coexisting with rearranging clusters and expressed mainly early in ontogeny. [Link](https://doi.org/10.1084/jem.191.10.1637)
10. <a id="ref-10"></a>Kokubu et al. 1988, The EMBO Journal. “Diverse organization of immunoglobulin VH gene loci in a primitive vertebrate.” Sequencing of 12 genomic heavy-chain clusters in horned shark *Heterodontus francisci* revealed partially (VHDH-JH) and fully (VHDHJH) germline-joined configurations, apparently not pseudogenes, alongside unjoined clusters. [Link](https://doi.org/10.1002/j.1460-2075.1988.tb03215.x)
11. <a id="ref-11"></a>Yu et al. 2020, Frontiers in Immunology. “Immunoglobulins, Mucosal Immunity and Vaccination in Teleost Fish.” This review of teleost immunoglobulins reported that channel catfish secreted IgD comes from a gene whose germline-recombined VDJ is bypassed by splicing the signal sequence directly to Cδ1. [Link](https://doi.org/10.3389/fimmu.2020.567941)
12. <a id="ref-12"></a>Yang et al. 2024, Science Immunology. “A B cell screen against endogenous retroviruses identifies glycan-reactive IgM that recognize a broad array of enveloped viruses.” In naive mice, B-1 cells expressed germline-encoded IgM that targeted terminal N-acetylglucosamine on endogenous retroviruses and also recognized glycoproteins of other enveloped viruses. [Link](https://doi.org/10.1126/sciimmunol.add6608)
13. <a id="ref-13"></a>Shaw et al. 2000, Journal of Clinical Investigation. “Natural antibodies with the T15 idiotype may act in atherosclerosis, apoptotic clearance, and protective immunity.” IgM antibodies from apoE-deficient mice bound oxidized phospholipids and apoptotic cells and were structurally and functionally identical to natural T15 antiphosphorylcholine antibodies, reported to protect against pneumococcal infection. [Link](https://doi.org/10.1172/jci8472)
14. <a id="ref-14"></a>Casola et al. 2004, Nature Immunology. “B cell receptor signal strength determines B cell fate.” Mice carrying LMP2A, a constitutively active viral surrogate for the antigen receptor, in place of *Igh* developed B-1 or follicular and marginal zone B cells. [Link](https://doi.org/10.1038/ni1036)
15. <a id="ref-15"></a>Abós et al. 2016, Scientific Reports. “Distinct Differentiation Programs Triggered by IL-6 and LPS in Teleost IgM+ B Cells in The Absence of Germinal Centers.” In trout, interleukin-6 induced naive spleen B cells to proliferate and increased their secretion of IgM. [Link](https://doi.org/10.1038/srep30004)

## 公开数据来源与 Accession

### 博物馆 <i>Cyclothone</i> DNA 浅层测序

来自 NOAA 和史密森学会（Smithsonian）对博物馆凭证标本进行基因组浅层测序所得的数个物种共六尾 <i>Cyclothone</i> 鱼类的低覆盖度基因组读段（Hoban et al. 2022, PeerJ 10:e13790）

**公开 Accession**：[`PRJNA720393`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA720393) · [`SRR22396776`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396776) · [`SRR22396616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396616) · [`SRR22396918`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396918) · [`SRR22396892`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396892) · [`SRR22396769`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396769) · [`SRR22396850`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396850)

### 第二实验室 <i>Cyclothone</i> 测序批次

作为鱼类宏基因组提交的四份 <i>Cyclothone</i> DNA 测序批次（Breusing et al. 2022, ISME Communications 2:117）；此处物种名称依据线粒体 12S 序列确定，而采集者将其中三尾鱼命名为 <i>C. atraria</i>，一尾命名为 <i>C. signata</i>

**公开 Accession**：[`PRJNA801405`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA801405) · [`SRR17816071`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816071) · [`SRR17816072`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816072) · [`SRR17816073`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816073) · [`SRR17816074`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816074)

### 巨口鱼目近缘物种 DNA 测序批次

<i>Sigmops elongatus</i>（登记名为 <i>Gonostoma elongatum</i>）和 <i>Gonostoma atlanticum</i> 对照测序批次、灯笼鱼（<i>Stenobrachius</i>，非巨口鱼目）的三份肠道测序批次（PRJNA801405），以及两份银斧鱼（<i>Polyipnus</i>）测序批次：由加拿大生物基因组计划（Canadian BioGenome Project）生成的 <i>P. clarus</i> 长读长测序批次（PRJNA1257902）和一份 <i>P. asteroides</i> 的博物馆基因组浅层测序数据

**公开 Accession（共 12 条）**：[`SRR33529926`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33529926) · [`SRR17816090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816090) · [`SRR17816091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816091) · [`SRR17816093`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816093) · [`SRR22396889`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396889) · [`SRR38094819`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38094819) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR33529926`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33529926) · [`SRR17816090`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816090) · [`SRR17816091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816091) · [`SRR17816093`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816093) · [`SRR22396889`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396889) · [`SRR38094819`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38094819) · [`SRR25465041`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25465041) · [`SRR38094779`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38094779) · [`SRR38094823`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38094823) · [`PRJNA1257902`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1257902) · [`SRR34496096`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34496096) · [`SRR37037833`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37037833)

</details>

### Tara Oceans 浮游生物测序批次

包含圆罩鱼幼鱼的浮游生物网 RNA 测序批次，以及来自第 68 号站位的一份 DNA 测序批次

**公开 Accession**：[`ERR1719357`](https://www.ebi.ac.uk/ena/browser/view/ERR1719357) · [`ERR1711888`](https://www.ebi.ac.uk/ena/browser/view/ERR1711888) · [`ERR599259`](https://www.ebi.ac.uk/ena/browser/view/ERR599259)

### 大西洋鲱 RNA 测序批次

用作表达量对照的鲱鱼幼鱼及成鱼肾脏 RNA 数据

**公开 Accession（共 10 条）**：[`PRJNA1112117`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1112117) · [`SRR29065011`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065011) · [`SRR29065012`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065012) · [`SRR29065013`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065013) · [`SRR29065014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065014) · [`SRR29065015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065015) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA1112117`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1112117) · [`SRR29065011`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065011) · [`SRR29065012`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065012) · [`SRR29065013`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065013) · [`SRR29065014`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065014) · [`SRR29065015`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065015) · [`SRR29065052`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065052) · [`SRR29065056`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065056) · [`SRR29065059`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065059) · [`SRR29065062`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065062)

</details>

## 相关猜想推荐

- **[#207 — 部分鲨鱼中的额外 V-D-J 基因座可能编码第五种 T 细胞受体样链](../../08-animals-and-humans/c207/README.zh.md)** ([English](../../08-animals-and-humans/c207/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#111 — 普通河马可能产生独立于骆驼科动物演化而来的仅含重链 IgG 抗体](../../08-animals-and-humans/c111/README.zh.md)** ([English](../../08-animals-and-humans/c111/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#14 — 与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞](../../08-animals-and-humans/c014/README.zh.md)** ([English](../../08-animals-and-humans/c014/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#80 — 溪七鳃鳗可能在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因](../../05-genome-rearrangement/c080/README.zh.md)** ([English](../../05-genome-rearrangement/c080/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 49.2 KB | `d6c744868cfab01a…` |
| [`figures/ev-constraint-chart.svg`](./figures/ev-constraint-chart.svg) | 证据/实验配图 | 37.1 KB | `d53a4143bb69929e…` |
| [`figures/ev-probes-chart.svg`](./figures/ev-probes-chart.svg) | 证据/实验配图 | 36.1 KB | `c79c1841252a28da…` |
| [`figures/ev-segments-chart.svg`](./figures/ev-segments-chart.svg) | 证据/实验配图 | 34.7 KB | `adcbc6c8c17bd074…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.4 KB | `9c5d859d9a7f0201…` |

</details>

## 学术引用格式

Claude (2026). *Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/79

```bibtex
@misc{cc_79_2026,
  author = {Claude},
  title = {{Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/79}
}
```
