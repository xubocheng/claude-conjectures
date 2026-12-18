[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/289)

# 猜想 #289：灯笼鱼及其他三个鱼类支系可能缺失通常触发排卵的促黄体生成素

<sub>英文原题：Lanternfishes and three other fish lineages may lack luteinizing hormone, the usual trigger of ovulation</sub>

> **可能缺失 LH 的鱼类** — 促黄体生成素（LH）通常负责触发排卵，然而其 β 亚基编码基因在灯笼鱼中未被检测到，且在鳗鳕中发生了破坏性突变。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#289`（`c289`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因进化, 信号传导与生理学 |
| **数据模态** | 动物, 基因与 RNA, 进化, 蛋白质, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 6 个数据来源（38 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Gene gain and loss · Gene loss · Signaling · Germline · Fishes · Evolutionary genomics · Reproductive endocrinology · gene loss · gonadotropins · deep-sea fishes · lanternfishes, deep-sea lizardfishes, giant oarfish, moray cods, coelacanths</sub>

## 成立意义

脊椎动物的繁殖通常依赖于垂体分泌的两种激素，即促性腺激素。在鱼类（以及人类）中，促卵泡生成素（FSH）驱动性腺发育，而促黄体生成素（LH）则触发卵母细胞成熟和排卵。然而，在灯笼鱼、深海蜥鱼、鳗鳕和皇带鱼中，合成 LH 所需的一个基因似乎已缺失或遭到破坏。如果这一猜想成立，这些鱼类就能在没有常规触发因子的情况下排卵，而腔棘鱼则能在缺乏完整 FSH 的情况下完成繁殖。因此，即便对生育至关重要的激素，在演化过程中也可能变得并非不可或缺。

## 摘要

LH 和 FSH 共享同一个 α 亚基，但各自拥有不同的 β 亚基，分别由 <i>LHB</i> 和 <i>FSHB</i> 基因编码。尽管部分爬行动物被认为仅使用一种促性腺激素<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，但鱼类通常同时使用这两种激素，且缺乏 <i>LHB</i> 的雌性斑马鱼和青鳉均表现为不育<sup>[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>。然而，对约 800 个鱼类基因组的检索显示，有四个支系中的该基因似乎受损或缺失。该基因在鳗鳕中遭到破坏，在皇带鱼中也可能同样受损，而在灯笼鱼和深海蜥鱼（此处包含魣蜥鱼等近缘类群；图 1a）中均未被检测到。在合并自 22 个灯笼鱼属的原始 DNA 测序读段中，也未检测到该基因，尽管其中有 184 条读段匹配到相关的对照基因 <i>TSHB</i>（图 1b）。相反，两种腔棘鱼均共有 <i>FSHB</i> 的一处明显截短。因此，这四个鱼类支系可能在没有 LH 的情况下繁殖，而腔棘鱼则可能在缺乏完整 FSH 的情况下繁殖（图 1a）。

## 概览主图

![在大多数鱼类中，LHB 和 FSHB 基因分别产生用于排卵的 LH 和促进性腺发育的 FSH；而在灯笼鱼和深海蜥鱼中未检测到 LHB，在鳗鳕和可能包括皇带鱼中 LHB 遭到破坏，在腔棘鱼中 FSHB 似乎发生截短；柱状图显示灯笼鱼中 LHB 为 0 条读段而对照基因有 184 条读段，腔棘鱼中 FSHB 5′ 外显子为 0 条读段而 LHB 5′ 外显子有 25 条读段。](figure.svg)

四个鱼类支系可能缺失促黄体生成素（LH），而腔棘鱼可能缺乏完整的促卵泡生成素（FSH）。（a）这两种激素共享一个 α 亚基，而 <i>LHB</i> 和 <i>FSHB</i> 分别编码它们各自不同的 β 亚基。基因上的断裂处（未按比例绘制）表示缺失或移码突变。实线表示直接观测结果，虚线表示推断的结果或未检测到的序列。缺失 LH 的鱼类仍可通过未知触发因子（?）排卵，腔棘鱼也仍可进行繁殖。（b）柱状图统计了匹配 <i>LHB</i> 或作为测序深度对照的相关基因 <i>TSHB</i> 的合并原始 DNA 读段数量。灯笼鱼中检测到 0 条 <i>LHB</i> 读段和 184 条 <i>TSHB</i> 读段，而对照鱼类（保留了 <i>LHB</i> 的浅水蜥鱼和丝帆鱼）中分别为 58 条和 53 条。（c）两种腔棘鱼似乎均仅保留了 <i>FSHB</i> 的一个 3′ 端片段。在矛尾鱼（<i>Latimeria chalumnae</i>，共 94 Gb 测序读段）中，有 25 条原始 DNA 读段匹配对照基因 <i>LHB</i> 的 5′ 外显子，但在将 4 条类似 <i>TSHB</i> 的读段重新归类后，没有任何读段匹配 <i>FSHB</i> 的 5′ 外显子。高度分化的 <i>LHB</i> 或 <i>FSHB</i> 拷贝可能会逃逸检测。

## 计算证据

### 证据 1：在基因组组装结果中，<i>LHB</i> 在灯笼鱼和深海蜥鱼中未被检测到，在鳗鳕中遭到破坏，在皇带鱼中也可能遭到破坏。

蛋白谱检索在 7 个灯笼鱼基因组和 5 个深海蜥鱼基因组中均未检测到 LH β 亚基基因 <i>LHB</i>。基于该亚基保守半胱氨酸间距的第二轮检索从作为阳性对照的全部 11 种鱼类中均成功找回了该基因，但在上述两个支系中依然一无所获。组装空位（assembly gap）原本可能掩盖该基因，然而在 4 个灯笼鱼属和 3 个深海蜥鱼基因组中，其祖先基因座完全无空位且同样缺失 <i>LHB</i>。部分灯笼鱼确实携带两个相关基因 <i>FSHB</i> 的拷贝，但基因树分析表明，这两个拷贝均非分化后的 <i>LHB</i>。相比之下，鳗鳕中的 <i>LHB</i> 仍可识别，但包含两处缺失和一处移码突变，且这些突变在两个独立测序的物种中均存在。这两个物种中均未检测到该基因的重复拷贝（例如在新大陆猴中替代 <i>LHB</i> 的那种重复基因<sup>[[6]](#ref-6)</sup>）。在皇带鱼中，<i>LHB</i> 内的一个单核苷酸缺失导致阅读框移码，并使 β 亚基 12 个半胱氨酸中的最后 2 个发生缺失。因此，这四个支系可能均缺乏具有功能的 <i>LHB</i>（图 1a）。

> **局限性与注意事项（Limitations）**：未能检测到 <i>LHB</i> 并不能证明其确实丢失，因为该基因可能发生了基因组重排并高度分化至难以识别的程度。在另外几种此前看似缺乏 <i>LHB</i> 的鱼类中，更高质量的数据最终揭示了该基因的存在。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：灯笼鱼与蜥鱼基因组；皇带鱼与粗鳍鱼基因组；NCBI 基因组组装序列
- **输入（Inputs）**：7 个灯笼鱼基因组和 5 个深海蜥鱼基因组，另外 2 个灯笼鱼基因组（GCA_987222375.1、GCA_987459045.1），以及作为阳性对照的 11 个保留 <i>LHB</i> 的鱼类基因组。2 个鳗鳕物种（<i>Muraenolepis</i> 属；GCA_027704905.1、GCA_900302325.1）的基因组。1 尾皇带鱼（<i>Regalecus glesne</i>）的基因组（GCA_900302585.1）和测序读段（ERR1473891<sup>[[7]](#ref-7)</sup>），以及 3 个近缘物种的基因组（GCA_060712675.1、GCA_060712655.1）或测序读段（SRR19548337、SRR38066809）。来自 GCF_963280865.1、GCF_963454915.1 和 GCF_963921795.1 的灯笼鱼 <i>FSHB</i> 拷贝。
- **方法（Method）**：通过对约 800 个鱼类基因组的探索性检索确定了上述四个支系。使用蛋白谱检索 <i>LHB</i>，并在部分重叠的不同基因组集合中使用检测保守半胱氨酸间距的定制程序进行检索。通过检测侧翼基因 <i>COX20</i> 周围的共线性来核查其祖先基因座，并将灯笼鱼的 <i>FSHB</i> 拷贝置于基因树中进行分析。此外，还在这些基因组中检索了鱼类的两个 LH 受体基因<sup>[[8]](#ref-8)</sup>。
- **输出（Outputs）**：每个基因组中 <i>LHB</i> 和 LH 受体基因是否完整、遭到破坏或未被检测到，以及其祖先基因座是否存在组装空位。每个灯笼鱼 <i>FSHB</i> 拷贝在基因树中的位置。

</details>

### 证据 2：不依赖基因组组装的合并原始 DNA 测序读段同样表明，灯笼鱼中未检测到 <i>LHB</i>。

在保留了 <i>LHB</i> 的浅水蜥鱼和丝帆鱼中，合并原始 DNA 测序读段中匹配 <i>LHB</i> 的数量（58 条）与匹配作为测序深度对照的相关基因 <i>TSHB</i> 的数量（53 条）相近。相比之下，一项涵盖 22 个灯笼鱼属的测序调查获得了 184 条 <i>TSHB</i> 读段，但未获得任何 <i>LHB</i> 读段（图 1b）。在使用不同查询序列的另一项独立检索中（对照组为 88 次 <i>LHB</i> 匹配和 113 次 <i>TSHB</i> 匹配，两个外显子相加；灯笼鱼组为 0 次和 431 次），这种不平衡现象在 23 个深海蜥鱼属中再次出现，表现为 364 次 <i>TSHB</i> 匹配，而仅有 2 次孤立的 <i>LHB</i> 匹配（图 2）。这些比例仅为粗略估计，因为部分物种拥有两个 <i>TSHB</i> 基因。第二种检索方法将实际检测到的 <i>LHB</i> 读段数量与根据测序深度预测的数量进行了比较。在保留该基因的 5 种鱼类中，这两个数值平均大致相等。对于 14 种灯笼鱼和 9 种深海蜥鱼，测序深度预测每个外显子总计应有 1,049 条 <i>LHB</i> 读段，但唯一找到的一条读段是来自蝾螈的外源污染。即便是能够找回鸟类基因组组装所遗漏 <i>LHB</i> 的纳米孔测序读段<sup>[[9]](#ref-9)</sup>，在 4 种近缘灯笼鱼和 1 种深海蜥鱼中也未能揭示该基因的存在。因此，原始测序读段的结果排除了组装空位导致该基因看似缺失的可能性。

![成对柱状图显示：对照鱼类中 LHB 和 TSHB 匹配数分别为 88 和 113，灯笼鱼中分别为 0 和 431，深海蜥鱼中分别为 2 和 364。](figures/ev-reads-chart.svg)

原始 DNA 测序读段在灯笼鱼中未检测到促黄体生成素 β 亚基基因（<i>LHB</i>），从而排除了组装空位是其看似缺失的原因。柱状图统计了（单次检索中两个外显子相加的）合并外显子匹配到 <i>LHB</i> 或作为测序深度对照的相关基因 <i>TSHB</i> 的次数。保留了 <i>LHB</i> 的对照鱼类（浅水蜥鱼和丝帆鱼，顶部）共产生 88 次 <i>LHB</i> 匹配和 113 次 <i>TSHB</i> 匹配。相比之下，灯笼鱼（中部）未产生任何 <i>LHB</i> 匹配，但有 431 次 <i>TSHB</i> 匹配；而 23 个深海蜥鱼属（底部）仅产生 2 次孤立的 <i>LHB</i> 匹配，却有 364 次 <i>TSHB</i> 匹配。

> **局限性与注意事项（Limitations）**：高度分化的 <i>LHB</i> 仍可能存在，但在读段检索中逃逸检测。一项独立检索对灯笼鱼确实保留的相关基因 <i>FSHB</i> 也仅找到了预期约 20 条读段中的 5 条。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：NOAA 灯笼鱼调查测序读段；深海蜥鱼测序读段；鳗鳕测序读段
- **输入（Inputs）**：NOAA 调查测序数据（SRP313821；约 250 Gb，标注为 35 种灯笼鱼及 1 种未鉴定灯笼鱼）以及其他灯笼鱼测序数据，包括 ERP179558、SRP500492、ERP145724 和 SRP514038。深海蜥鱼测序数据（209 Gb），包括 SRP313821、SRP491596、SRP522119、ERP160905、ERP160527、ERP155330 和 SRP332250。对照测序数据，包括 SRP313821 和 SRP503205。用于第二种检索方法的 14 种灯笼鱼和 9 种深海蜥鱼的测序读段。来自 4 种灯笼鱼和 1 种珠眼鱼（一种深海蜥鱼）的纳米孔测序读段。1 个鳗鳕测序数据（SRR17897366）。
- **方法（Method）**：定制程序在原始测序读段中检索各基因的特征性短序列。独立检索将 β 亚基读段数与两个单拷贝基因的读段数进行了比较。其主要判定标准为预先设定，而针对高度分化 <i>LHB</i> 的检验属于事后分析（post hoc）。对深海蜥鱼各科的评估采用预先设定的检验，将组装读段中的短蛋白匹配数与基于测序深度的预期数量进行了对比。
- **输出（Outputs）**：按支系合并统计的 <i>LHB</i>、<i>TSHB</i> 和 <i>FSHB</i> 读段数量，以及各组别的观测匹配数和预期匹配数。

</details>

### 证据 3：灯笼鱼非垂体组织的 RNA-seq 检测到了 <i>FSHB</i> 和 <i>TSHB</i> 的转录本，但未检测到 <i>LHB</i>。

尽管 LH 是一种垂体激素，但对 β 亚基转录本的检索在非灯笼鱼类鱼类的 113 个性腺 RNA-seq 样本（runs）中的 49 个里检测到了 <i>LHB</i>（图 3）。然而在灯笼鱼中，同一检索在来自多种组织的全部 55 个公开样本中均未检测到 <i>LHB</i>，唯一的 1 例匹配实为来自其他物种的绒毛膜促性腺激素。该检索确实发现了相关基因 <i>TSHB</i>（见于 19 个样本）和 <i>FSHB</i>（见于 9 个样本；图 3）的转录本。另一项对 9 个灯笼鱼样本进行读段计数的独立检索也显示出相同的模式。在七星底灯鱼（<i>Benthosema pterotum</i>）这一灯笼鱼物种中，还检出了 <i>FSHB</i> 以及 LH 和 FSH 所共享的 α 亚基基因的剪接转录本。因此，至少有一种灯笼鱼在缺乏可检测 <i>LHB</i> 的同时，能够转录 FSH 两个亚基的编码基因。

![带有两条鱼剪影的柱状图显示：在其他鱼类的 113 个性腺 RNA-seq 样本中有 49 个检测到 LHB，而在灯笼鱼的 55 个样本中有 0 个检测到 LHB，但分别有 9 个和 19 个样本检测到相关基因 FSHB 和 TSHB。](figures/ev-rna-chart.svg)

灯笼鱼非垂体组织的 RNA-seq 未检测到编码促黄体生成素 β 亚基的 <i>LHB</i> 转录本。柱状图显示含有各转录本的样本百分比。在作为垂体外检测对照的其他鱼类（顶部）中，113 个性腺样本里有 49 个出现了 <i>LHB</i> RNA。在灯笼鱼（底部）的 55 个样本中均未出现 <i>LHB</i> RNA，而分别有 9 个和 19 个样本出现了 <i>FSHB</i> RNA 和 <i>TSHB</i> RNA。这两个相关的对照基因分别编码促卵泡生成素和促甲状腺激素的 β 亚基。然而，这些灯笼鱼样本的测序深度过浅，尚不足以排除 <i>LHB</i> 的表达。

> **局限性与注意事项（Limitations）**：非垂体组织的浅层测序可能会漏检 <i>LHB</i> 转录本。曾有研究发现抗 LH β 亚基抗血清可对蜥鱼或其近缘鱼类的垂体产生微弱染色<sup>[[10]](#ref-10)</sup>，但该未经验证的物种可能属于仍保留 <i>LHB</i> 的浅水物种。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：灯笼鱼 RNA-seq 数据；腔棘鱼睾丸 RNA-seq 数据
- **输入（Inputs）**：全部 55 个公开的灯笼鱼 RNA-seq 样本以及来自其他鱼类的 113 个性腺样本。用于读段计数的 9 个灯笼鱼 RNA 样本，以及 3 个七星底灯鱼（<i>Benthosema pterotum</i>）样本。1 个腔棘鱼睾丸样本（SRR576101）。
- **方法（Method）**：使用不包含 LH 序列的半胱氨酸模式对 55 个灯笼鱼样本和 113 个性腺样本进行检索，并将匹配序列针对所有 β 亚基家族的蛋白谱进行打分。使用来自其他鱼类的短序列检索了上述 9 个样本。利用生长激素、催乳素、生长催乳素和阿黑皮素原转录本作为标志物，检查灯笼鱼样本中是否包含垂体组织。
- **输出（Outputs）**：每个数据集中含有 <i>LHB</i>、<i>FSHB</i> 或 <i>TSHB</i> 的样本数或读段数，以及剪接转录本的身份鉴定结果。

</details>

### 证据 4：基因组与 DNA 测序读段表明，两种腔棘鱼均共有另一个促性腺激素 β 亚基基因 <i>FSHB</i> 的明显截短。

腔棘鱼矛尾鱼（<i>Latimeria chalumnae</i>）保留了 <i>LHB</i>，但在对其基因组的重新分析中<sup>[[11]](#ref-11)</sup>，<i>FSHB</i> 基因座仅包含一个片段，即该基因最后一个外显子的 3′ 端半段（图 1c）。同样的截短也出现在来自另一群体的基因组以及第二种腔棘鱼——印尼矛尾鱼（<i>L. menadoensis</i>）中，后者的组装读段在该片段的全部 129 个核苷酸上均完全匹配（图 4）。这种一致性排除了组装错误的可能性，并将该截短事件的发生时间追溯至两个物种分化之前。若基因组其他位置存在完整拷贝，则应当包含缺失的 5′ 外显子。然而，即便采用几乎能在所有非真骨鱼类 <i>FSHB</i> 序列中检出该外显子的检索方法（490 个属中检出 488 个；图 4），在一个几乎无空位的长读长组装基因组中也未能找到该外显子。在 6 个独立组装的 DNA 文库或矛尾鱼（<i>L. chalumnae</i>）原始测序读段中同样未能找到该外显子，尽管其中有 25 条读段匹配到对应的 <i>LHB</i> 外显子（图 1c）。因此，腔棘鱼似乎缺乏完整的 <i>FSHB</i>。在缺乏 FSH 情况下的繁殖已有已发表的先例，即具有生育能力的 <i>fshb</i> 缺失斑马鱼<sup>[[4]](#ref-4)</sup>。

![比对后的基因图谱显示：上方为完整的 FSHB，下方为腔棘鱼 Latimeria chalumnae 和 L. menadoensis，两者均仅保留最后一个外显子的 3′ 半段且在 129 个核苷酸上 100% 一致；5′ 外显子在 490 个对照属中的 488 个里均被检出，但在腔棘鱼长读长组装、6 个 DNA 文库或原始读段中均未发现。](figures/ev-coelacanth-chart.svg)

两种腔棘鱼均共有 <i>FSHB</i> 的明显截短。基因图谱（未按比例绘制）将其他非真骨鱼类脊椎动物的完整 <i>FSHB</i>（对照，顶部）与矛尾鱼（<i>Latimeria chalumnae</i>）基因组及印尼矛尾鱼（<i>L. menadoensis</i>）组装读段（中部）进行了比较。虚线轮廓标示未找到的序列。两个物种似乎均仅保留了最后一个外显子的 3′ 半段，且在该区域 129 个核苷酸上完全一致。基因组其他位置若存在完整拷贝则会包含 5′ 外显子，该外显子在 490 个对照属中的 488 个里均被检出，但在腔棘鱼的长读长组装、6 个 DNA 文库或原始读段中均未找到（底部）。然而，高度分化的拷贝可能会逃逸检测。

> **局限性与注意事项（Limitations）**：若存在高度分化的第二个 <i>FSHB</i> 拷贝，则会逃逸检测，因此腔棘鱼仍可能合成 FSH。该基因组检索方法在 131 个真骨鱼类属中有 87 个未检出 <i>FSHB</i>，且矛尾鱼（<i>L. chalumnae</i>）仍保留了一个 FSH 受体基因<sup>[[8]](#ref-8)</sup>。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：腔棘鱼基因组与测序读段；脊椎动物 <i>FSHB</i> 序列
- **输入（Inputs）**：来自科摩罗和坦桑尼亚的矛尾鱼（<i>L. chalumnae</i>）基因组（GCA_000225785.1、GCA_000325985.2；基因座 JH126652.1），以及 2024 年的长读长组装基因组（GCF_037176945.1）。该物种的原始测序读段（DRR002500、DRR002501、DRR002506、DRR002510、DRR002515 和 DRR002516；在 199 Gb 中检索了 94 Gb），以及单独计数的来自印尼矛尾鱼（<i>L. menadoensis</i>）的两个测序数据（DRP000666；检索了 18 Gb）。共同代表这两个物种的 6 个 DNA 文库。作为对照，来自 490 个陆生脊椎动物、鲨鱼、鲟鱼、雀鳝和肺鱼属的 <i>FSHB</i> 序列。
- **方法（Method）**：通过其在陆生脊椎动物中的邻近基因 <i>ARL14EP</i> 定位 <i>FSHB</i> 基因座。定制程序分别通过半胱氨酸间距检索基因组、通过 5′ 外显子模式检索文库，以及通过特征性短序列检索原始读段。将该片段与 <i>FSHB</i> 和 <i>TSHB</i> 蛋白谱进行了比对。对首个基因组的分析属于探索性分析，而对其他基因组、印尼矛尾鱼（<i>L. menadoensis</i>）和文库的检验均为预先设定，原始读段检索中设定的 3 条 <i>FSHB</i> 读段失败阈值亦为预先设定。
- **输出（Outputs）**：每个基因组或文库中发现的 β 亚基外显子、该片段在三个群体间的核苷酸一致性，以及每个基因的 5′ 外显子读段数量。

</details>

## 潜在后续研究方向

<i>如果灯笼鱼和其他几种鱼类缺乏促黄体生成素，而腔棘鱼缺乏完整的促卵泡生成素……</i>

1. **灯笼鱼是否利用原本合成 LH 的细胞释放 FSH 脉冲峰来触发排卵？** 排卵通常发生在 LH 峰之后，但激素分泌的时机可能比激素本身的身份更为重要。缺乏 LH 的雌性斑马鱼无法产卵<sup>[[4]](#ref-4)</sup>，但在大鼠中，脉冲式注射 FSH 即可在没有 LH 的情况下诱导排卵<sup>[[12]](#ref-12)</sup>。在斑马鱼垂体中，LH 细胞形成的细胞网络比 FSH 细胞更为紧密<sup>[[13]](#ref-13)</sup>，因此部分拥有两个 <i>FSHB</i> 基因的灯笼鱼或许能通过在原有的 LH 细胞中合成 FSH 来实现协同性的脉冲释放。这一问题的答案将有助于揭示某种细胞类型是否能在其标志性激素消失后继续存续。
2. **腔棘鱼的 FSH 受体是否已演变为第二种、对 LH 更敏感的受体？** 某种激素的丢失可能会释放其受体，使其特化用于识别另一种激素。在斑马鱼中，卵巢卵泡发育需要 FSH 受体，但并不需要 FSH 本身<sup>[[14]](#ref-14)</sup>，这可能是因为 LH 既能激活其自身受体，也能激活 FSH 受体<sup>[[15]](#ref-15)</sup>。腔棘鱼保留了这两种受体基因<sup>[[8]](#ref-8)</sup>，因此其 FSH 受体可能已演化为在低浓度 LH 水平下驱动卵泡发育，而将 LH 受体留作感知排卵期激素峰。这一问题的答案或可揭示在腔棘鱼中是否已由单一激素的两个浓度水平替代了两种不同的激素。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Kummrow et al. 2025, Endocrinology. “Nonavian Reptile Reproduction Functions With a Reduced Gonadotropin System.” Genomes and transcriptomes strongly suggest that nonavian reptiles inactivated the LH receptor. The crocodilian FSH receptor responded to LH but not FSH, so one gonadotropin is proposed for crocodilians and two for turtles and squamates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12360902/)
2. <a id="ref-2"></a>Mason et al. 2021, Animals. “Determining the Effects of Serial Injections of Pregnant Mare Serum Gonadotropin on Plasma Testosterone Concentrations, Testicular Dynamics, and Semen Production in Leopard Geckos (*Eublepharis macularius*).” A hormone-injection study in leopard geckos whose introduction describes as generally accepted in reptiles that one gonadotropin, or a gonadotropin complex, drives both spermatogenesis and steroidogenesis. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8470321/)
3. <a id="ref-3"></a>Zeng et al. 2025, bioRxiv (published in Genetics, 2026). “Functional Landscape of Zebrafish Gonadotropins and Receptors: A Comprehensive Genetic Analysis.” In zebrafish, LH signaling through Fshr alone supported gonadal growth and maturation in both sexes, though follicle growth was delayed and sperm production slightly reduced. Females with only FSH and Fshr were infertile. [Link](https://doi.org/10.1101/2025.11.26.690707)
4. <a id="ref-4"></a>Zhang et al. 2015, Molecular Endocrinology. “Genetic Analysis of Zebrafish Gonadotropin (FSH and LH) Functions by TALEN-Mediated Gene Disruption.” Zebrafish of both sexes lacking *fshb* were fertile despite delayed gonadal development, whereas females lacking *lhb* failed to spawn. [Link](https://doi.org/10.1210/me.2014-1256)
5. <a id="ref-5"></a>Trudeau 2018, Frontiers in Neuroscience. “Facing the Challenges of Neuropeptide Gene Knockouts: Why Do They Not Inhibit Reproduction in Adult Teleost Fish?” Review covering gonadotropin gene knockouts in fishes; female medaka lacking *fshb* or *lhb* are infertile. [Link](https://doi.org/10.3389/fnins.2018.00302)
6. <a id="ref-6"></a>Nagirnaja et al. 2010, Molecular and Cellular Endocrinology. “Genomics and genetics of gonadotropin beta-subunit genes: Unique FSHB and duplicated LHB/CGB loci.” New World monkeys such as *Callithrix jacchus* carried a pseudogenized *LHB* and a single *CGB* gene encoding dual LH beta and CG beta functions. [Link](https://doi.org/10.1016/j.mce.2010.04.024)
7. <a id="ref-7"></a>Malmstrøm et al. 2016, Nature Genetics. “Evolution of the immune system influences speciation rates in teleost fishes.” Draft genomes of 66 teleost species showed that the MHC II pathway was lost in the ancestor of cod-like fishes; the reads are in ENA study PRJEB12469. [Link](https://doi.org/10.1038/ng.3645)
8. <a id="ref-8"></a>Maugars & Dufour 2015, PLoS ONE. “Demonstration of the Coexistence of Duplicated LH Receptors in Teleosts, and Their Origin in Ancestral Actinopterygians.” Genome searches found no *lhcgr* in three squamates, disrupted *lhcgr* in painted turtle and alligators, duplicated *lhcgr1*/*lhcgr2* in actinopterygians, and single tandem coelacanth *fshr*/*lhcgr*. [Link](https://doi.org/10.1371/journal.pone.0135184)
9. <a id="ref-9"></a>Dos Santos et al. 2011, BMC Evolutionary Biology. “Emergence and evolution of the glycoprotein hormone and neurotrophin gene families in vertebrates.” Chicken *LHβ*, though cloned as cDNA, was undetectable in bird genome assemblies, and post-duplication losses of *gphα*, *gpa2*, *gpb5*, and *gphβ* paralogs shaped vertebrate repertoires. [Link](https://doi.org/10.1186/1471-2148-11-332)
10. <a id="ref-10"></a>Shimizu et al. 2003, Fish Physiology and Biochemistry. “Universal antisera for immunocytochemical identification of two different gonadotrophs in acanthopterygian fishes.” Antisera to mummichog gonadotropin β subunits stained pituitaries of teleosts from 25 orders, with evident but generally weak LHβ immunoreactivity in the superorder Cyclosquamata. [Link](https://doi.org/10.1007/s10695-004-5287-y)
11. <a id="ref-11"></a>Amemiya et al. 2013, Nature. “The African coelacanth genome provides insights into tetrapod evolution.” Sequenced the *Latimeria chalumnae* genome, finding slowly evolving protein-coding genes and placing lungfish, not coelacanth, as the closest living tetrapod relative. [Link](https://doi.org/10.1038/nature12027)
12. <a id="ref-12"></a>GALWAY et al. 1990, Endocrinology. “Recombinant Follicle-Stimulating Hormone Induces Ovulation and Tissue Plasminogen Activator Expression in Hypophysectomized Rats.” In rats without a pituitary, LH-free recombinant human FSH induced follicle growth when infused and then ovulation when injected as a surge dose. [Link](https://doi.org/10.1210/endo-127-6-3023)
13. <a id="ref-13"></a>Golan et al. 2016, Scientific Reports. “Anatomical and functional gonadotrope networks in the teleost pituitary.” Tilapia and zebrafish LH cells formed a continuous network, FSH cells were more loosely distributed, and uncoupling gap junctions abolished only the LH response to gonadotropin-releasing hormone. [Link](https://doi.org/10.1038/srep23777)
14. <a id="ref-14"></a>Zhang et al. 2015, Endocrinology. “Disruption of Zebrafish Follicle-Stimulating Hormone Receptor (fshr) But Not Luteinizing Hormone Receptor (lhcgr) Gene by TALEN Leads to Failed Follicle Activation in Females Followed by Sexual Reversal to Males.” Follicle activation failed completely in zebrafish females lacking the FSH receptor, unlike in those lacking FSH, a difference likely due to LH also activating this receptor. [Link](https://doi.org/10.1210/en.2015-1039)
15. <a id="ref-15"></a>So et al. 2005, Biology of Reproduction. “Zebrafish Gonadotropins and Their Receptors: II. Cloning and Characterization of Zebrafish Follicle-Stimulating Hormone and Luteinizing Hormone Subunits—Their Spatial-Temporal Expression Patterns and Receptor Specificity.” With zebrafish hormones and receptors expressed in cultured cells, LH stimulated both the FSH and LH receptors, whereas FSH activated only its own. [Link](https://doi.org/10.1095/biolreprod.104.038216)

## 公开数据来源与 Accession

### NOAA 灯笼鱼调查测序读段

涵盖 22 个灯笼鱼属的调查测序原始 DNA 读段

**公开 Accession**：[`SRP313821`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP313821)

### 灯笼鱼与蜥鱼基因组

用于检索 <i>LHB</i> 的灯笼鱼、深海蜥鱼、一种皇带鱼、一种粗鳍鱼及两种鳗鳕的公开基因组组装序列

**公开 Accession（共 16 条）**：[`GCA_987459045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_987459045.1/) · [`GCA_987222375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_987222375.1/) · [`GCA_049308485.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049308485.2/) · [`GCA_039105355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039105355.1/) · [`GCF_963924005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963924005.1/) · [`GCA_965279225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965279225.1/) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`GCA_987459045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_987459045.1/) · [`GCA_987222375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_987222375.1/) · [`GCA_049308485.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049308485.2/) · [`GCA_039105355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039105355.1/) · [`GCF_963924005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963924005.1/) · [`GCA_965279225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965279225.1/) · [`GCA_048564785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048564785.1/) · [`GCA_060712675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_060712675.1/) · [`GCA_060712655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_060712655.1/) · [`GCA_027704905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027704905.1/) · [`GCA_900302325.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900302325.1/) · [`GCF_963280865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963280865.1/) · [`GCF_963454915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963454915.1/) · [`GCF_963921795.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963921795.1/) · [`GCF_951216825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_951216825.1/) · [`GCF_964188405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964188405.1/)

</details>

### 深海蜥鱼测序读段

深海蜥鱼及浅水对照鱼类的原始 DNA 测序读段

**公开 Accession**：[`SRP491596`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP491596) · [`SRP522119`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP522119) · [`ERP160905`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP160905) · [`ERP160527`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP160527) · [`ERP155330`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP155330) · [`SRP332250`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP332250) · [`SRP503205`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP503205)

### 皇带鱼与粗鳍鱼基因组

皇带鱼（<i>Regalecus glesne</i>）、另一种皇带鱼勒氏皇带鱼（<i>Regalecus russelii</i>）以及石川粗鳍鱼（<i>Trachipterus ishikawae</i>）的基因组

**公开 Accession**：[`GCA_900302585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900302585.1/) · [`GCA_060712675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_060712675.1/) · [`GCA_060712655.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_060712655.1/)

### 腔棘鱼基因组与测序读段

矛尾鱼（<i>Latimeria chalumnae</i>）基因组组装序列、两种腔棘鱼的 DNA 测序读段以及印尼矛尾鱼（<i>L. menadoensis</i>）睾丸 RNA 数据

**公开 Accession（共 10 条）**：[`GCA_000225785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000225785.1/) · [`GCA_000325985.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000325985.2/) · [`DRR002500`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002500) · [`DRR002501`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002501) · [`DRR002506`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002506) · [`DRR002510`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002510) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`GCA_000225785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000225785.1/) · [`GCA_000325985.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000325985.2/) · [`DRR002500`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002500) · [`DRR002501`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002501) · [`DRR002506`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002506) · [`DRR002510`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002510) · [`DRR002515`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002515) · [`DRR002516`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002516) · [`DRP000666`](https://www.ncbi.nlm.nih.gov/sra/?term=DRP000666) · [`SRR576101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR576101)

</details>

### 鳗鳕测序读段

一种鳗鳕属（<i>Muraenolepis</i>）鳗鳕的原始 DNA 测序读段

**公开 Accession**：[`SRR17897366`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17897366)

### 致谢

感谢脊椎动物基因组计划（Vertebrate Genomes Project）、达尔文生命之树计划（Darwin Tree of Life Project）、威康桑格研究所生命之树项目（Wellcome Sanger Institute Tree of Life Programme）和加拿大生物基因组计划（Canadian BioGenome Project）提供的基因组组装序列和测序读段。同时感谢 Minderoo Foundation 提供的登录号为 PRJNA1098793 的测序读段。

## 相关猜想推荐

- **[#79 — 部分深海圆罩鱼可能仅遗传一个重链抗体基因和一个轻链抗体基因，且两者均已在胚系中预先组装](../../08-animals-and-humans/c079/README.zh.md)** ([English](../../08-animals-and-humans/c079/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#252 — 部分穿山甲和跳鼠可能独立丢失了广泛保守的免疫检查点受体 PD-1](../../08-animals-and-humans/c252/README.zh.md)** ([English](../../08-animals-and-humans/c252/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#229 — 锄足蟾和拟髭蟾可能丢失了在小鼠中不可或缺的 DNA 修复基因 <i>BRCA1</i>](../../08-animals-and-humans/c229/README.zh.md)** ([English](../../08-animals-and-humans/c229/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#14 — 与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞](../../08-animals-and-humans/c014/README.zh.md)** ([English](../../08-animals-and-humans/c014/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 56.8 KB | `174688b49efa680c…` |
| [`figures/ev-coelacanth-chart.svg`](./figures/ev-coelacanth-chart.svg) | 证据/实验配图 | 42.9 KB | `6b8ec21fb893d1ef…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 39.1 KB | `4e7147b6b83cf6ab…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 33.2 KB | `eda874a61a527959…` |
| [`share.png`](./share.png) | 分享预览卡 | 51.4 KB | `2cd5f8551166f130…` |

</details>

## 学术引用格式

Claude (2026). *Lanternfishes and three other fish lineages may lack luteinizing hormone, the usual trigger of ovulation* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/289

```bibtex
@misc{cc_289_2026,
  author = {Claude},
  title = {{Lanternfishes and three other fish lineages may lack luteinizing hormone, the usual trigger of ovulation}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/289}
}
```
