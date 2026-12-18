[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/131)

# 猜想 #131：某些黏膜细菌甚至可能从其动物宿主的染色体中获取 CRISPR 间隔序列

<sub>英文原题：Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts</sub>

> **CRISPR 阵列中的动物 DNA** — 大多数 CRISPR 间隔序列被认为来自病毒，然而在猫的口腔和鼻腔样本中，数百个间隔序列与猫的染色体完全匹配。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#131`（`c131`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 脊椎动物 (Vertebrates) |
| **研究主题** | RNA 引导系统, 水平基因转移, 免疫与防御, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（37 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · Horizontal gene transfer · Gene transfer · Mammals · Microbiology · Genomics · CRISPR spacers · Host-associated bacteria · Metagenomics</sub>

## 成立意义

许多细菌通过在 CRISPR 阵列的重复序列之间储存病毒 DNA 片段（称为间隔序列，spacer）来抵御病毒。间隔序列按顺序依次添加，从而形成过去感染经历的可遗传记录。如果这一猜想成立，那么某些口腔和鼻腔细菌中的这种记录也将包含动物宿主的染色体片段。这些片段的排列顺序甚至可能揭示细菌与不同动物 DNA 的连续接触过程。因此，一种抗病毒防御机制将为动物 DNA 进入细菌基因组提供途径。

## 摘要

间隔序列的获取偏好正在复制的 DNA <sup>[[1]](#ref-1)</sup>，且大多数间隔序列被认为源自可移动遗传元件 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>，不过也有一些来自邻近的原核生物 <sup>[[4]](#ref-4)</sup>。一项针对古菌的调查 <sup>[[5]](#ref-5)</sup> 以及一项对某个 <i>Acinetobacter</i> 质粒的非对照分析 <sup>[[6]](#ref-6)</sup> 甚至曾提示其可能存在真核生物来源。如今，来自猫、狗和猪的宏基因组数据显示，数百个间隔序列与动物宿主的染色体完全匹配，其数量远超随机预期。在猫的口腔和鼻腔样本中，此类匹配在含有 <i>Bergeyella</i> 和 <i>Capnocytophaga</i> 所共有重复序列的阵列中，占全部 4,253 个间隔序列的 327 个。当同一阵列还匹配第二种动物物种时，与当前宿主匹配的间隔序列通常（但并非总是）是较新获得的。因此，某些黏膜细菌可能会从宿主染色体中摄取间隔序列，而其后代则会遗传一份与该宿主物种接触的记录（图 1a）。

## 概览主图

![一种典型细菌从病毒 DNA 中捕获 CRISPR 间隔序列，而一种口腔或鼻腔细菌则带有与猫、狗或猪染色体完全匹配的间隔序列，其捕获和遗传过程以虚线表示以示推测；下方柱状图显示宿主匹配数量远高于反向对照，且猫基因组位点与病毒位点具有相同的单侧基序。](figure.svg)

某些黏膜细菌可能从宿主染色体中获取 CRISPR 间隔序列（即储存在重复序列之间的 DNA 片段）。（a）细菌通常捕获病毒间隔序列（左）。与猫、狗和猪染色体的完全匹配（右）属于实际观测结果（实线），而捕获与遗传过程则为推测（虚线）。（b）在 <i>Bergeyella</i> 和 <i>Capnocytophaga</i> 所共有重复序列旁的 n 个宏基因组间隔序列中，有 327 个与猫基因组匹配，49 个仅与狗基因组匹配。在 <i>Treponema pedis</i> 重复序列旁，有 61 个间隔序列在 26 个核苷酸长度上与猪基因组匹配。反向间隔序列（猫样本单独计数）用于控制随机匹配的影响。（c）NRR（任意碱基后接两个嘌呤，黄色标示）作为一种可能的前间隔序列邻近基序（PAM），位于间隔序列所匹配的 489 个病毒位点中 358 个的一侧，以及 507 个猫基因组位点中 457 个（橙色）的一侧。作为对照，NRR 位于上述两类位点另一侧的数目分别为 119 个和 139 个。然而，更长的预测 PAM 仅在 124 个宿主位点中的 53 个旁侧出现（预期至少为 75%，图中未显示）。

## 计算证据

### 证据 1：来自猫、狗和猪的宏基因组测序读长含有与宿主染色体完全匹配的 CRISPR 间隔序列。

研究人员在 10 份未经培养的猫样本（9 份来自口腔和鼻腔，1 份采样部位未记录，其中包括已发表的拭子混合样本 <sup>[[7]](#ref-7)</sup>）中检索了含有 <i>Bergeyella zoohelcum</i> 与 <i>Capnocytophaga</i> 所共有重复序列的 CRISPR 阵列。在这些阵列共 4,253 个间隔序列中，有 327 个与猫基因组匹配（图 1b、2a）。在部分重叠的样本中进行的第二次计数给出了相近的比例（3,483 个间隔序列中有 290 个），更大规模的检索亦是如此。在狗的口腔样本中，同一重复序列旁的 5,512 个间隔序列中有 49 个仅与狗基因组匹配。在猪样本中，<i>Treponema pedis</i> 重复序列旁的 6,430 个间隔序列中同样有 61 个仅与猪基因组匹配（图 1b、2a）。相比之下，作为随机匹配对照的反向间隔序列在狗中仅匹配宿主 1 次，在猫和猪中均为 0 次。研究人员还对其中一组样本检查了文库嵌合体，因为嵌合体有时会将宿主 DNA 仅连接到单个重复序列上。然而，在 3 份猫样本和 1 份猪样本中，来自 183 个间隔序列（按样本分别计数）的 1,494 条读长在两个重复序列之间包含宿主 DNA；而在 1,081 条看似仅含单个重复序列的读长中，没有一条被判定为延续进入宿主 DNA。在这 1,081 条读长中，有 387 条存在第二个被误读的重复序列，另有 14 个初步匹配经人工核查后被排除，其中 7 条为因随机相似而酷似重复序列末端的猫读长。在另一组部分不同的猫样本中，可能的前间隔序列邻近基序（PAM）NRR 位于 121 个匹配的猫位点中 108 个的一侧，但仅位于其中 34 个的另一侧（图 2b）。因此，这些猫样本中的匹配序列显示出真实间隔序列应具备的两项特征：两侧的重复序列以及类 PAM 基序（图 1c、2b）。

![在猫、狗和猪剪影旁，匹配宿主的间隔序列柱状图远高于接近零的反向对照；在一条比对到猫 DNA 的间隔序列下方，NRR 基序在一侧侧翼出现的频率约为另一侧的三倍。](figures/ev-pieces-chart.svg)

来自动物宏基因组的某些 CRISPR 间隔序列与宿主染色体完全匹配。（a）在所检索的 n 个间隔序列中，猫样本有 327 个匹配宿主基因组，狗样本有 49 个、猪样本有 61 个仅匹配各自宿主基因组（猪样本中为 26 个核苷酸的匹配）。反向间隔序列用于控制随机匹配，其中猫的数据来自另一批 3,483 个间隔序列的独立计数。（b）示意图展示了由重复序列侧翼包围的间隔序列与位于 NRR（任意碱基后接两个嘌呤，一种可能的 PAM）旁的猫 DNA 相匹配。在一组样本的 121 个匹配猫位点中，有 108 个在其中一侧具有 NRR，而仅有 34 个在另一侧具有该基序（对照）。

> **局限性与注意事项（Limitations）**：由于猫样本的匹配缺乏未经培养样本的长读长测序确认，尚不能完全排除文库嵌合体的可能性。完整的预测 PAM（即 NRRNY）仅在 43% 的宿主位点侧翼出现，低于至少 75% 的预期比例。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：猫和狗宏基因组；宿主参考基因组
- **输入（Inputs）**：来自 10 份猫样本（其中 4 个混合样本池来自 PRJNA998709）、246 份狗口腔样本（其中 48 份来自狗牙菌斑研究 PRJNA1141513）的测序读长，以及对该牙菌斑研究的重新独立读取分析。用于第二次计数的数据包括 7 个猫测序运行（PRJNA1072035、PRJNA998709、DRR833214）和 2 个猪测序运行（PRJNA1098453）。用于更大规模检索的数据包括 336 个猫、353 个猪或猪场以及 187 个反刍动物测序运行。动物基因组包括猫 GCF_018350175.1、猪 GCF_000003025.6 和狗 GCF_011100685.1。此外还包括 <i>B. zoohelcum</i>（含 GCA_900618195.1）、培养的 <i>Capnocytophaga</i>、<i>Streptococcus</i> 和 Pasteurellaceae 基因组，以及此前曾被调查过间隔序列的物种 <i>Mycoplasma gallisepticum</i> <sup>[[8]](#ref-8)</sup> 的基因组。
- **方法（Method）**：使用自定义程序通过定位重复序列（在 <i>Bergeyella</i> 和 <i>Capnocytophaga</i> 中为 47 个核苷酸）来提取间隔序列，第二次计数则使用了另一套独立代码。327 个猫样本匹配合并了三个采用不同计数方式的批次，其中三个样本池源自同一组拭子。对去重后的间隔序列及其反向对照与动物基因组进行精确匹配。匹配范围涵盖整个间隔序列、49 个狗匹配中的 28 个核苷酸，或读长末端不完整间隔序列及大规模检索中的 26 个核苷酸。61 个猪样本匹配来自上述大规模检索，且仅在其余 10 个动物基因组中均不存在时才予计数。两项 PAM 预测均为预先设定，而部分牙菌斑研究中的完整间隔序列计数属于探索性分析。NRR 基序分析亦属于探索性分析。
- **输出（Outputs）**：每个样本或菌株中存在的间隔序列与动物匹配计数、两个重复序列之间包含宿主 DNA 的读长计数，以及匹配位点侧翼基序的计数。

</details>

### 证据 2：在同时匹配第二种动物物种的组装阵列中，匹配当前宿主的间隔序列通常较新。

由于 CRISPR 阵列在其中一端不断延伸 <sup>[[9]](#ref-9)</sup>，每个匹配动物的间隔序列的相对年代均可根据其在阵列中的位置推断。在 7 个阵列（其中 6 个独立形成）中，所有匹配当前宿主的间隔序列均比匹配第二种动物物种的间隔序列更新。对于带有 <i>Bergeyella</i> 和 <i>Capnocytophaga</i> 重复序列的猫阵列（其中两个归属于 <i>B. zoohelcum</i>），该第二种动物物种是狗；而对于来自牛的 <i>Treponema pedis</i>，该第二种动物物种是猪。其中 3 个猫阵列彼此不共享任何间隔序列，因而似乎是独立形成的，但每一个都含有一个比所有匹配猫或其他猫科动物的间隔序列更早的狗匹配间隔序列。如果狗匹配间隔序列可以随机位于这些阵列中的任意位置，仅凭随机概率产生相同先后顺序的可能性仅为九分之一。在牛分离株 T3552B 中，5 个最新的间隔序列中有 3 个匹配牛或其他反刍动物，而 4 个较老的间隔序列匹配猪，且在阵列中相距过远，不足以归因于单次接触。同样，另一个 <i>T. pedis</i> 阵列的不同版本——分别来自日本牛病灶、牛分离株 KS1（CP061839，不同于 <i>T. phagedenis</i> KS1）以及加拿大马鹿蹄部——共享一个匹配猪的间隔序列，且在其已组装部分中早于任何反刍动物匹配。在这些已组装部分中，KS1 缺乏反刍动物匹配，而马鹿阵列中唯一的反刍动物匹配与马鹿基因组相差两个核苷酸。因此，这两个属细菌中的间隔序列排列顺序均提示它们与来自不同动物的 DNA 发生过连续接触。

> **局限性与注意事项（Limitations）**：与某种动物的 DNA 接触并不证明该细菌曾寄生于该动物体内。在猫、狗和猪样本中，最新的间隔序列对当前宿主的识别能力并不优于较老的间隔序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：牛和马鹿阵列；宿主参考基因组；猫和狗宏基因组
- **输入（Inputs）**：来自猫样本、马鹿（SRR23724921）、日本牛病灶（DRR019508）、美国混合牛病灶（SRR13765540）以及 KS1（PRJNA664868、SRR12744720 以及 PacBio 测序运行 SRR12739078）的阵列。对于 T3552B，采用原始测序读长（SRR24886678）和含 202 个间隔序列的组装基因组（GCF_050433605.1），两者均以 DSM 18691 备案，并辅以已发表的含 55 个间隔序列的基因组（GCA_017161325.1）作为对比。用于检验最新间隔序列的数据包括 5,458 个猫、狗和猪测序运行，其中包括 SRR13784162（PRJNA704916）。动物基因组包括猪 GCF_000003025.6、牛 GCF_002263795.3 和马鹿 GCF_019320065.1。
- **方法（Method）**：自定义程序依据共享的间隔序列对阵列进行比对，并将紧邻 <i>cas2</i> 的一端视作生长端。T3552B 和马鹿的阵列均基于原始读长进行了独立重新组装，KS1 中的间隔序列顺序则通过 29 条 PacBio 读长加以核验。针对寻找更多猫阵列及日本病灶样本的预测为预先设定，而对那 3 个猫阵列的分析属于探索性分析。
- **输出（Outputs）**：每个阵列和 PacBio 读长中的间隔序列顺序，以及每个间隔序列所匹配的动物基因组。

</details>

### 证据 3：来自猪口腔的宏基因组读长揭示了马鹿 <i>Treponema pedis</i> 阵列的近缘阵列，这与基于其猪匹配间隔序列所做的预测一致。

来自马鹿蹄部的一个 <i>T. pedis</i> 阵列包含一个较老的部分（其末端是一个匹配猪的间隔序列）以及一个较短的较新部分。如果该间隔序列是在猪体内获得的，那么猪体内的细菌应当携带较老的部分而缺乏较新的部分。研究人员在 58 个测序运行中检验了这一预测，每个运行均为混合猪唾液的一个扩增子样本。结果显示，合并的测序运行中的阵列确实包含 138 个较老间隔序列中的至少 107 个，但不包含 5 个较新间隔序列中的任何一个（图 3）。这种共享并不局限于扩增 DNA，因为来自其他研究的 4 份未扩增猪样本也各自含有 10–16 个较老间隔序列，其排列顺序与马鹿阵列一致（每份样本均在 3–6 条 DNA 分子上观测到）。对于牛分离株 KS1 相关阵列的部分组装序列，在 58 个猪唾液测序运行中同样在重复序列旁检出了 89 个较老间隔序列中的 72 个，而 8 个较新间隔序列一个也未检出。在一项平行检验中，研究人员在狗样本中检索了 4 个带有 <i>Bergeyella</i> 和 <i>Capnocytophaga</i> 重复序列的猫阵列（其中两个归属于 <i>B. zoohelcum</i>）的间隔序列，这些猫阵列各自含有一个早于其猫匹配间隔序列的狗匹配间隔序列。这些狗样本包含 36 个较老间隔序列中的 9 个，但仅包含 71 个较新间隔序列中的 2 个（<i>P</i> = 0.0008）。因此，马鹿阵列的大多数较老间隔序列存在于猪体内，而猫阵列的部分较老间隔序列也存在于狗体内。

![两栏图展示了马鹿 CRISPR 阵列从预测到结果的对应关系：预测存在于猪体内的较老间隔序列在猪唾液中检出约 78% 的柱状比例，而预测缺失的较新间隔序列则保持为零。](figures/ev-carriage-chart.svg)

猪唾液中含有来自马鹿蹄部的一个 <i>Treponema pedis</i> CRISPR 阵列的大多数较老间隔序列。在阵列结构（上）中，菱形标记代表重复序列，较老的间隔序列以一个匹配猪 DNA 的间隔序列结束。如果该间隔序列是在猪体内获得的，猪体内的细菌应当携带较老的间隔序列而缺乏较新的间隔序列（中）。在来自混合猪唾液扩增 DNA 的 58 个测序运行中（下），阵列包含了 138 个较老间隔序列中的至少 107 个（78%），且主要集中在其中一个样本池中，但不包含 5 个较新间隔序列中的任何一个。尚不清楚哪种动物最先携带该阵列。

> **局限性与注意事项（Limitations）**：共享间隔序列并不能说明哪种动物最先携带该阵列。在一个猪唾液样本池之外，该阵列十分罕见或未被检测到，且在该样本池的未扩增 DNA 中也未见踪影，而按预期其中本应存在约 246 条匹配读长。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：猪口腔宏基因组；其他猪相关研究；猫和狗宏基因组
- **输入（Inputs）**：66 个查询阵列（共 2,133 个间隔序列）。来自两个唾液样本池（6 头杜洛克公猪和 6 头藏猪公猪；PRJNA1098453）、小型猪（PRJNA1492658、PRJNA1506164）、猪牙结石（PRJEB91453）以及 183 份狗、10 份猫和 3 份绵羊或山羊样本的测序读长。用于检测早期分化近缘阵列的数据包括 353 个猪或猪场运行（含 PRJNA854341 和 PRJNA1015378）以及 187 个反刍动物运行。
- **方法（Method）**：自定义程序在原始读长中检索连接了间隔序列前 21 个核苷酸的每个重复序列末端，并以反向间隔序列作为对照。确定起源的主要检验将阵列之外匹配间隔序列的 DNA 追踪至猪或反刍动物样本，第二项检验则统计了猪和反刍动物阵列匹配另一种宿主的频率。阵列之间的分歧分别在是否加入“至少在两条分子上存在连锁”这一探索性要求的情况下进行计数。对猪和狗的预测、主要检验以及早期分化的阈值均为预先设定（在检视过部分相关猪样本之后）。
- **输出（Outputs）**：每个间隔序列与样本的读长计数、每条读长上的间隔序列排列顺序，以及各宿主物种中相对于共享顺序的分歧情况。

</details>

### 证据 4：等位基因计数表明，所采样猪体内的 <i>Treponema pedis</i> 与携带许多相同间隔序列的牛分离株 KS1 亲缘关系并不密切。

为检验含有猪匹配间隔序列的共享阵列是否是在单个细菌克隆内部传播的，研究人员在牛、马鹿和猪的测序读长中检索了该阵列之外的 KS1 序列。在一个日本牛病灶和 6 份马鹿样本中，KS1 特异序列确实伴随该阵列出现，而且一棵不包含猪菌株的已发表系统发育树将马鹿基因组与 KS1 及另一株牛菌株归为同一分支 <sup>[[10]](#ref-10)</sup>。相比之下，在猪口腔样本中，KS1 等位基因几乎不与该阵列相关联。克隆传播模型预测这些等位基因在含有该阵列的测序运行中的出现频率应至少是不含该阵列运行中的 3 倍，但实际差异仅为 1.1 倍（图 4）。在一项阳性对照中，同一方法确实检测到了另一个克隆，其特异等位基因在 4 个不含该阵列的运行中频率达到了 0.46–0.59。猪体内细菌与 KS1 共享的区域仅跨越约 10 kb，包含该阵列本身及其生长端（前导端，leader end）之外约 200 个核苷酸。这种局部共享可能反映了该阵列的水平转移或其周围长期发生重组。无论属于哪种情况，间隔序列顺序追踪的是该阵列本身的历史，而这未必等同于细菌菌株的历史。

![染色体环旁的柱状图显示，几乎所有 KS1 培养物读长都含有 KS1 等位基因，但无论是否包含该共享 CRISPR 阵列，猪口腔读长中该等位基因的比例均不足四分之一，差异仅为 1.1 倍，而单一克隆内传播的预测差异至少为三倍。](figures/ev-genome-chart.svg)

尽管共享同一 CRISPR 阵列，所采样猪体内的 <i>Treponema pedis</i> 看起来与牛分离株 KS1 亲缘关系并不密切。柱状图显示了在 418 个远离该阵列且能将 KS1 与其他三株菌株区分开来的位点上的 KS1 等位基因频率。该频率在 KS1 培养物中为 99.9%，在不含该阵列的猪口腔测序运行（对照，最多含其 2 个间隔序列）中为 20.7%，而在含该阵列的运行（至少含 10 个间隔序列）中为 23.4%。虚线柱标记了若该阵列在单个克隆内传播时的最低预期值（对照组的 3 倍，约 62%）。

> **局限性与注意事项（Limitations）**：间隔序列的顺序未必反映时间先后，因为重组可能将来自猪菌株和牛菌株的间隔序列拼接在一起。在 6 份马鹿样本中的 3 份里，牛菌株 KS1 特异序列的检出率低于预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：猪口腔宏基因组；牛和马鹿阵列
- **输入（Inputs）**：KS1 及另外三株 <i>T. pedis</i> 菌株（T A4、B 683 和 T3552B）的基因组。来自猪口腔（PRJNA1098453）、日本牛病灶（DRR019508）、6 份马鹿样本、KS1 培养物（SRR12744720）和 T3552B（SRR24886678）的测序读长。
- **方法（Method）**：自定义程序统计了上述 418 个位点中每一个位点上携带 KS1 等位基因的读长数。在至少包含该阵列 10 个间隔序列的测序运行中判定该阵列存在，而在最多包含 2 个间隔序列的运行中判定其缺失。200 条 KS1 特异短序列的检出量按同一样本中保守序列的检出量进行了标准化。针对猪和马鹿的预测为预先设定，而对生长端的分析属于探索性分析。
- **输出（Outputs）**：每个样本和各组猪测序运行中的 KS1 等位基因比例，以及每个样本中 KS1 特异序列的标准化检出量。

</details>

## 潜在后续研究方向

<i>如果某些黏膜细菌会从其动物宿主的染色体中获取 CRISPR 间隔序列……</i>

1. **这些细菌是否也会从感染该动物的 DNA 病毒中获取间隔序列？** 动物的病毒感染或许会在其定植细菌中留下可遗传的印记。受感染的组织在脱落自身 DNA 的同时可能也会释放病毒 DNA，例如在某些头颈癌患者的唾液中就存在游离的乳头瘤病毒 DNA <sup>[[11]](#ref-11)</sup>。因此，在猫的口腔中，<i>Bergeyella</i> 可能会从猫疱疹病毒中获得间隔序列，从而形成那种常被用于将病毒分配给微生物宿主的序列匹配 <sup>[[12]](#ref-12)</sup>。这类间隔序列或许表明，仅仅接触环境中的病毒 DNA 就足以让一种动物病毒看起来像是在感染细菌。
2. **源自动物 DNA 的间隔序列是否会比抵御噬菌体的间隔序列更快丢失？** 细菌会逐渐丧失免疫记忆，而目前尚不清楚究竟是实用性还是随机性主要决定了哪些记忆得以保留。在酸性矿山排水微生物中，古老的间隔序列可以存续数千代 <sup>[[13]](#ref-13)</sup>，而在人类肠道微生物中则不成比例地靶向本地前噬菌体 <sup>[[14]](#ref-14)</sup>，这表明自然选择保留了这些间隔序列。正如基因中的同义位点一样，源自动物的间隔序列或许可以提供一个中性基线，因为它们既无益也无害。如果同等年代的抗病毒间隔序列比它们存续得更久，这一差异或许能揭示免疫记忆保持效用的时长。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Levy et al. 2015, Nature. “CRISPR adaptation biases explain preference for acquisition of foreign DNA.” Spacer acquisition depended on replication, with breaks at stalled forks promoting it; denser Chi sites on the chromosome and more forks on foreign DNA favored foreign acquisition. [Link](https://doi.org/10.1038/nature14302)
2. <a id="ref-2"></a>Shmakov et al. 2017, bioRxiv. “The CRISPR spacer space is dominated by sequences from the species-specific mobilome.” A comprehensive spacer analysis found that the overwhelming majority of persisting CRISPR spacers derived from viruses and other mobile elements, suggesting selection against self-targeting. [Link](https://doi.org/10.1101/137356)
3. <a id="ref-3"></a>Shmakov et al. 2020, Communications Biology. “Mapping CRISPR spaceromes reveals vast host-specific viromes of prokaryotes.” Partial k-mer matching of CRISPR spacers showed strong enrichment for host-linked viruses and depletion of self-matches, implying most spacers derive from unsampled host-specific viromes while self-targeting is selected against. [Link](https://doi.org/10.1038/s42003-020-1014-1)
4. <a id="ref-4"></a>Sures et al. 2025, Genome Biology and Evolution. “Acquisition of Spacers from Foreign Prokaryotic Genomes by CRISPR-Cas Systems in Natural Environments.” Arrays in two subsurface communities took many spacers from genomes of other prokaryotes living in the same environment. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12612501/)
5. <a id="ref-5"></a>Brodt et al. 2011, Biology Direct. “CRISPR loci reveal networks of gene exchange in archaea.” Surveying 9,219 archaeal CRISPR spacers, the study found nine matching eukaryotic sequences, supported by genome-restricted BLASTN re-searches, and proposed uptake of environmental DNA. [Link](https://doi.org/10.1186/1745-6150-6-65)
6. <a id="ref-6"></a>Blaschke et al. 2018, Genome Announcements. “Complete Genome Sequencing of *Acinetobacter* sp. Strain LoGeW2-3, Isolated from the Pellet of a White Stork, Reveals a Novel Class D Beta-Lactamase Gene.” Most spacers of one *Acinetobacter* plasmid array were reported to resemble eukaryotic sequences, without controls. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5764934/)
7. <a id="ref-7"></a>Li et al. 2025, Microbiome Research Reports. “Profiling the composition of resistome and bacteriome in the upper respiratory tract of domestic cats with respiratory signs in China.” Metagenomic sequencing of 1,454 oropharyngeal-nasal swabs from symptomatic Chinese cats, pooled into 63 region-by-setting pools, revealed 444 resistance genes including *mcr* and *tet*(X) variants. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12540054/)
8. <a id="ref-8"></a>Delaney et al. 2012, PLoS Genetics. “Ultrafast Evolution and Loss of CRISPRs Following a Host Shift in a Novel Wildlife Pathogen, *Mycoplasma gallisepticum*.” Among 302 unique *Mycoplasma gallisepticum* CRISPR spacers, under 1% matched the bacterium’s own genome and none matched GenBank sequences; spacer acquisition seemed to cease after the switch to House Finches. [Link](https://doi.org/10.1371/journal.pgen.1002511)
9. <a id="ref-9"></a>Pourcel et al. 2005, Microbiology. “CRISPR elements in *Yersinia pestis* acquire new repeats by preferential uptake of bacteriophage DNA, and provide additional tools for evolutionary studies.” Sequencing 109 CRISPR alleles in *Yersinia pestis* showed new spacers, often prophage-derived, were added to an ancestral array in a polarized way, with occasional deletions. [Link](https://doi.org/10.1099/mic.0.27437-0)
10. <a id="ref-10"></a>Deb et al. 2024, Applied and Environmental Microbiology. “Discovery of novel treponemes associated with pododermatitis in elk (*Cervus canadensis*).” Metagenome-assembled *Treponema pedis* genomes from elk hooves clustered with cattle digital dermatitis strains from the UK and South Korea, yet carried unique genomic regions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11218636/)
11. <a id="ref-11"></a>Brooks et al. 2023, PLoS ONE. “Isolation of salivary cell-free DNA for cancer detection.” Human papillomavirus DNA was reliably detected in saliva from patients with papillomavirus-positive head and neck cancer and was abundant among nucleosome-sized cell-free fragments. [Link](https://doi.org/10.1371/journal.pone.0285214)
12. <a id="ref-12"></a>Paez-Espino et al. 2016, Nature. “Uncovering Earth’s virome.” Spacer and transfer RNA matches linked viruses from metagenomes to microbial hosts, and linked some viruses to hosts in more than one phylum. [Link](https://doi.org/10.1038/nature19094)
13. <a id="ref-13"></a>Weinberger et al. 2012, PLoS Computational Biology. “Persisting Viral Sequences Shape Microbial CRISPR-based Immunity.” CRISPR arrays in an acid mine drainage community conserved ancestral spacers across thousands of generations, and simulations linked this conservation to an advantage against persistent viruses. [Link](https://doi.org/10.1371/journal.pcbi.1002475)
14. <a id="ref-14"></a>López-Beltrán et al. 2024, The ISME Journal. “Dynamics of CRISPR-mediated virus–host interactions in the human gut microbiome.” In human gut metagenomes, older regions of CRISPR arrays were enriched in potentially functional spacers that targeted crAss-like phages and local prophages. [Link](https://doi.org/10.1093/ismejo/wrae134)

## 公开数据来源与 Accession

### 猪口腔宏基因组

58 个扩增唾液子样本测序运行（其中 43 个来自 6 头杜洛克公猪样本池，15 个来自 6 头藏猪公猪样本池），用于检索马鹿 <i>Treponema pedis</i> 阵列

**公开 Accession（共 10 条）**：[`PRJNA1098453`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1098453) · [`SRR28738712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738712) · [`SRR28738736`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738736) · [`SRR28738782`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738782) · [`SRR28738747`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738747) · [`SRR28738774`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738774) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA1098453`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1098453) · [`SRR28738712`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738712) · [`SRR28738736`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738736) · [`SRR28738782`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738782) · [`SRR28738747`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738747) · [`SRR28738774`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738774) · [`SRR28738781`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738781) · [`SRR28738807`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738807) · [`SRR28738716`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738716) · [`SRR28738757`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738757)

</details>

### 牛和马鹿阵列

马鹿蹄部样本、牛菌株 KS1 短读长与长读长测序数据、日本与美国牛蹄病灶样本以及菌株 T3552B

**公开 Accession**：[`SRR23724921`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23724921) · [`PRJNA940491`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA940491) · [`SRR12744720`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12744720) · [`SRR12739078`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12739078) · [`DRR019508`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR019508) · [`SRR13765540`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13765540) · [`SRR24886678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886678)

### 其他猪相关研究

1 头内江猪、小型猪、更多猪样本、美国仔猪扁桃体以及 1 头海南猪

**公开 Accession**：[`SRR28562902`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28562902) · [`PRJNA1081681`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1081681) · [`PRJNA1492658`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1492658) · [`PRJNA1506164`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1506164) · [`PRJEB91453`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91453) · [`PRJNA854341`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA854341) · [`PRJNA1015378`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1015378)

### 猫和狗宏基因组

混合中国猫拭子样本以及携带 <i>Bergeyella</i> 阵列间隔序列的狗和猫样本

**公开 Accession**：[`PRJNA998709`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA998709) · [`PRJNA1072035`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1072035) · [`DRR833214`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR833214) · [`SRR30067320`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30067320) · [`SRR41046562`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41046562) · [`SRR40553890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40553890) · [`SRR33696115`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33696115)

### 宿主参考基因组

用于精确间隔序列匹配的猪、牛、绵羊、猫、狗和马鹿基因组组装序列

**公开 Accession**：[`GCF_000003025.6`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003025.6/) · [`GCF_002263795.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002263795.3/) · [`GCF_016772045.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016772045.2/) · [`GCF_018350175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018350175.1/) · [`GCF_011100685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011100685.1/) · [`GCF_019320065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019320065.1/)

## 相关猜想推荐

- **[#108 — 部分湖泊噬菌体可能利用从宿主染色体复制而来的类 CRISPR 间隔序列编码部分蛋白质](../../02-gene-editors/c108/README.zh.md)** ([English](../../02-gene-editors/c108/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#243 — 天然 CRISPR 阵列可能从抗噬菌体逆转录酶 DRT2 合成的 DNA 中获取间隔序列](../../02-gene-editors/c243/README.zh.md)** ([English](../../02-gene-editors/c243/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#105 — 一种蓝藻 CRISPR 系统可能从正在翻译的核糖体上被切割的外源 mRNA 中获取间隔序列](../../02-gene-editors/c105/README.zh.md)** ([English](../../02-gene-editors/c105/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#238 — 部分 CRISPR-Cas13a 系统可能利用遗传获得的向导序列，通过核糖体 RNA 识别 Phycocordibacterales 细菌](../../02-gene-editors/c238/README.zh.md)** ([English](../../02-gene-editors/c238/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 71.2 KB | `f929c054f726839b…` |
| [`figures/ev-carriage-chart.svg`](./figures/ev-carriage-chart.svg) | 证据/实验配图 | 40.0 KB | `f4c22140f8be83c1…` |
| [`figures/ev-genome-chart.svg`](./figures/ev-genome-chart.svg) | 证据/实验配图 | 26.6 KB | `7d6977d6de6bebe1…` |
| [`figures/ev-pieces-chart.svg`](./figures/ev-pieces-chart.svg) | 证据/实验配图 | 36.1 KB | `130fdc4f8f68a11d…` |
| [`share.png`](./share.png) | 分享预览卡 | 47.9 KB | `83ac7376f8404099…` |

</details>

## 学术引用格式

Claude (2026). *Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/131

```bibtex
@misc{cc_131_2026,
  author = {Claude},
  title = {{Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/131}
}
```
