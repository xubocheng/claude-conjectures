[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/176)

# 猜想 #176：部分古菌 Fic 蛋白可能通过一个小型 β-折叠结构域结合自身启动子

<sub>英文原题：Some archaeal Fic proteins may bind their own promoters through a small β-sheet domain</sub>

> **古菌 β-折叠结构域** — 编码该结构域的古菌 Fic 基因上游出现两个匹配 10-bp 基序的频率，约为不含该结构域的 Fic 基因的两倍。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#176`（`c176`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria), 古菌 (Archaea) |
| **研究主题** | DNA/RNA 结合, 蛋白质结构, 基因调控 |
| **数据模态** | 微生物, 基因与 RNA, 蛋白质, 进化, 基因组, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（13 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：DNA-binding and RNA-binding proteins · DNA-binding proteins · Protein folds · Microbiology · DNA-binding domains · Promoter motifs · Fic proteins · Archaea and bacteria</sub>

## 成立意义

许多原核生物蛋白通过常见的 DNA 结合折叠（例如螺旋-转角-螺旋）来调控自身转录。如果该猜想成立，古菌 Fic 家族中的部分蛋白修饰酶则会改用一种小型、功能尚未表征的 β-折叠结构域，结合自身启动子中的成对基序。该结构域也见于少数不相关的酶中，且这些基序往往会随其在不同基因间共同迁移。因此，一种酶或许能仅凭获得或丢失单个结构域，便随之获得或丧失自我调控能力。

## 摘要

已有研究表明，两种带有螺旋-转角-螺旋的细菌 Fic 蛋白能够结合自身启动子 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，其中一种可在两个反向 10-bp 重复序列处抑制转录 <sup>[[1]](#ref-1)</sup>。自我抑制现象也存在于整合酶中 <sup>[[3]](#ref-3)</sup>，后者可通过三链 β-折叠结合 DNA <sup>[[4]](#ref-4)</sup>。如今，基因组普查显示，编码该古菌 β-折叠结构域（预测具有类似折叠构象）的基因上游，通常存在两个匹配的 10-bp 基序（称为盒，box；图 1a）。在同时编码含与不含该结构域 Fic 蛋白的古菌属中，两个完全相同的盒平均出现在 53% 含该结构域的 Fic 基因上游（图 1b），相比之下，不含该结构域的 Fic 基因和随机基因的这一比例分别为 27% 和 9%。此外，盒序列也随结构域序列而变化：编码不相关蛋白的古菌基因在其结构域相似时往往共享相似的盒序列，且建模所得 β-折叠一侧表面上的残基与盒中的单个碱基存在共变关系。因此，在古菌中，该结构域可能通过结合自身基因启动子中的成对盒序列，从而调控该基因的表达（图 1a）。

## 概览主图

![基因图谱对比了带有螺旋-转角-螺旋并在两个启动子重复序列处抑制自身基因的细菌 Fic 蛋白，与可能通过 β-折叠结构域结合两个启动子盒并调控自身基因的古菌 Fic 蛋白；下方柱状图显示，成对盒序列出现在 53% 含该结构域的古菌 Fic 基因、27% 不含该结构域的 Fic 基因及 9% 随机基因上游，且在 15 对所选的、含相似结构域的不相关蛋白基因对中，有 14 对共享盒序列，而随机预期仅为 2.0 对。](figure.svg)

古菌 β-折叠结构域（预测折叠构象）可能通过结合成对的 10-bp 启动子基序（盒）来调控其自身基因。(a) 细菌 Fic 蛋白 CccR 通过螺旋-转角-螺旋结合自身启动子中的反向重复序列并抑制自身转录。在古菌中，盒序列为实际观测结果（实线），而结合与调控作用为推测过程（虚线）。(b) 在 462 个古菌属（随机基因统计为 451 个属）的平均值中，两个完全相同的盒出现在 53% 编码该结构域的 Fic 基因上游，而对照组中不含该结构域的 Fic 基因和随机基因分别为 27% 和 9%。当作为对照的 Fic 基因同样编码长度相近的 N 端区域时，该差异有所缩小（53% 对比 36%，图中未显示）。(c) 在 15 对所选的、编码相似 β-折叠结构域但其余部分不相关的古菌蛋白基因对中，有 14 对在盒序列 10 个碱基中的至少 8 个位点上一致，而随机情况下预期仅为 2.0 对（对照）。

## 计算证据

### 证据 1：在古菌基因组中，编码该 β-折叠结构域的 Fic 基因上游出现成对 10-bp 盒的频率约为不含该结构域 Fic 基因的两倍。

对原核生物基因组的普查发现，该结构域存在于 14 类蛋白中，通常位于 N 端附近。在所分析的 13,184 个基因中，细菌中主要编码核苷酸转移酶或小型独立蛋白，而在古菌中则主要编码 Fic 蛋白。另一项独立检验在同时拥有含与不含该结构域 Fic 基因的古菌属中，比较了两类 Fic 基因上游的 DNA 序列。在这些属的平均值中，两个完全相同的盒出现在 53% 含该结构域的 Fic 基因上游（图 2），而对照组中不含该结构域的 Fic 基因和随机基因分别为 27% 和 9%。在另外两种盒序列定义下，含该结构域的基因同样显著富集成对盒序列，且这种富集现象也延伸至细菌；不过，在多种蛋白类型的基因上游成对盒较为罕见，且在 29 个整合酶基因上游均未检测到。已知部分阻遏蛋白（如 NrdR）能够结合成对位点 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>，而在古菌中，这些盒通常位于结合蛋白足以阻碍转录的位置。事实上，使用宽容基序矩阵在 1,595 个同时含该结构域及预测 TATA 盒的古菌基因中检出了成对盒，其中 1,550 个基因的成对盒恰位于 TATA 盒两侧。此外，含该结构域及成对盒的古菌基因拥有近共有 TATA 盒的比例也高于随机基因（72% 对比 41%）。这一富集特征符合阻遏蛋白的作用模式——因为依赖激活因子的启动子通常偏离共有序列——但该特征与结构域本身相关，而非仅与检出的成对盒相关。若允许 1 个错配，无论是否检出精确成对盒，84% 含该结构域的古菌 Fic 基因均具有此类 TATA 盒，相比之下，不含该结构域的 Fic 基因和随机基因的这一比例分别为 56% 和 50%。

![在 Fic 基因上游两个完全相同 10-bp 盒的示意图下方，柱状图显示此类成对盒出现在 53% 含该 β-折叠结构域的古菌 Fic 基因、27% 不含该结构域的 Fic 基因和 9% 随机基因上游。](figures/ev-boxes-chart.svg)

在古菌中，成对盒（两个完全相同的 10-bp 序列）出现在编码该 β-折叠结构域的 Fic 基因上游的频率，约为不含该结构域 Fic 基因的两倍。示意图展示了 Fic 基因上游的成对盒。柱状图给出了上游存在成对盒的基因百分比（462 个属的平均值，随机基因为 451 个属的平均值），分别对应含该结构域的 Fic 基因（53%）以及两个对照组——不含该结构域的 Fic 基因（27%）和随机基因（9%）。当将不含该结构域的 Fic 基因限定为编码长度相近的 N 端区域时，该差异有所缩小（53% 对比 36%，图中未显示）。

> **局限性与注意事项（Limitations）**：仅凭成对盒的存在并不足以证明该结构域能够与之结合或抑制自身基因表达。这些成对盒并非该结构域所独有：缺乏该结构域的古菌 Fic 基因上游出现成对盒的频率是随机基因的三倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组；转录起始位点；PLSDB 与 INPHARED
- **输入（Inputs）**：主普查覆盖 9,468 个古菌和 189,746 个细菌 GTDB 基因组，并在其中 5,024 个古菌基因组中单独检验了精确成对序列。第二项独立普查覆盖 6,228 个古菌和随机抽取的 40,000 个细菌 GTDB 基因组。其他输入包括通过差异 RNA-seq 测得的一个转录起始位点（<i>Haloferax volcanii</i> <i>HVO_A0256</i>；PMC4983044），以及用于重复序列普查的 44,049 个质粒、28,190 个噬菌体和 111 个 <i>Thermus</i> 组装基因组。来自 Bathyarchaeia 的一个示例基因座为 CAWDXS010000003.1:1292977–1294000（GCA_963806385.1）。
- **方法（Method）**：利用 MAFFT 和 hmmbuild 构建的两套谱模型检测该结构域，分别对应古菌长发夹分支（25 bits 阈值）和主要为细菌的短发夹分支（30 bits）。在主普查中，使用定制程序搜索位于 −27 至 −11 位置、以 TGT 开头的 10-mer，并在同一 100 个核苷酸区域内的任一链上搜索在 10 个碱基中至少有 9 个相同的拷贝。第二项普查采用了自身的盒定义。含与不含该结构域的 Fic 基因比较（462 个属）仅针对上游至少有 100 个无基因编码核苷酸的基因，在基因上游 120 个核苷酸范围内统计任一链上相距 12–60 个核苷酸、具有完全相同拷贝的任意 10-mer。宽容古菌矩阵由 TGT 基序构建并对其前 5 个碱基进行打分，细菌成对盒则采用三个家族矩阵在 10 bits 阈值下检测。对照包括随机基因、缺乏该结构域的近缘同源基因，以及用于 TGT 和细菌检验的随机打乱窗口。在宽容矩阵检出成对盒的全部 1,995 个古菌基因中搜索近共有 TATA 盒（两个嘌呤后接 TTTA[AT]A）。1.5 倍阈值及含该结构域时的预期富集倍数（总体三倍、最近缘 Fic 同源基因间五倍）为预先设定，而主普查属于探索性分析。与 N 端长度相近的不含该结构域 Fic 基因的比较亦为探索性分析。
- **输出（Outputs）**：按蛋白类型和门类统计了含该结构域的基因数量；记录了每种定义及对照集中成对盒的出现频率，以及盒相对于预测启动子的位置分布。

</details>

### 证据 2：古菌基因的序列比较表明，这些盒序列往往随该结构域从一种蛋白类型转移至另一种蛋白类型。

研究人员将每个含该结构域的古菌基因与其配对基因（即在不同类型蛋白上编码最相似结构域的基因）进行比较。如果该结构域曾在不同蛋白类型之间发生交换，则配对基因之间应共享盒序列，但仍各自保留其自身蛋白类型典型的盒间距。在 15 个所选的非 Fic 酶基因中，确有 14 个在盒序列 10 个碱基中的至少 8 个位点上与其配对基因一致，而随机情况下预期仅为 2.0 个（至少 9 个位点一致的有 12 个，预期为 0.7 个；图 1c、3a）。在另外两个更大规模的数据集中，大多数比较也显示盒序列一致（94 次中有 87 次，111 次中有 80 次；图 3a）。相比之下，盒间距仅在 111 次主普查比较中的 17 次与配对基因相符，而若与同类型蛋白的随机基因相比，预期相符次数可达 52 次。第二项检验利用了古菌 Pacearchaeales 目的甘氨酰-tRNA 合成酶（GlyRS），其基因树提示该结构域经历了多次反复获得或丢失。基于这些基因训练的基序矩阵在 257 个含该结构域的基因中的 166 个上游检出了近基因侧的盒，而在 220 个不含该结构域的基因中仅检出 1 个（图 3b）。在 68 对含与不含该结构域的最近缘同源基因比较中，有 42 对仅含该结构域的基因具有此盒，而反向情况一例未见。因此，在这些合成酶中，该盒似乎与该结构域共同获得或共同丢失。

![基因图谱与柱状图显示，某个基因与其编码另一蛋白类型上最相似结构域的配对基因，在 15 个所选案例中有 14 例共享盒序列（随机预期为 2.0 例），在两组更大样本比较中分别为 94 例中的 87 例与 111 例中的 80 例；此外，该盒出现在 257 个含该结构域的甘氨酰-tRNA 合成酶基因中的 166 个上游，而在 220 个不含该结构域的基因中仅出现 1 个。](figures/ev-exchange-chart.svg)

上游 10-bp 基序（盒）倾向于随古菌 β-折叠结构域在不同蛋白类型之间共同迁移。(a) 基因的配对基因指在另一种蛋白类型上编码最相似结构域的基因。在 15 个所选的非 Fic 酶基因中，有 14 对配对基因共享盒序列，而随机预期仅为 2.0 对（对照）；在另外两个更大规模数据集中，共享比例分别为 87/94 和 80/111。(b) 基于 Pacearchaeales 甘氨酰-tRNA 合成酶（GlyRS）基因训练的基序矩阵，在 257 个含该结构域的此类基因中检出 166 个近基因侧盒，而在 220 个不含该结构域的基因中仅检出 1 个（对照）。

> **局限性与注意事项（Limitations）**：共同起源或协同水平转移即便在没有任何结合作用的情况下，也可能使该结构域与盒序列保持在一起。基因下游出现额外盒拷贝的频率远高于预期，因此这些盒也可能是重组连接点或可移动遗传元件的末端。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组
- **输入（Inputs）**：在 15 组与 94 组比较样本、主普查的 111 组比较以及第二项普查的 98 组比较中统计了盒序列共享情况。系统发育树包含 551 条 Pacearchaeales GlyRS 序列，其中 311 条含该结构域。一个示例基因对分别位于 GCA_964366925.1（含该结构域）与 GCA_964383425.1（不含该结构域）。可移动元件分析纳入了 GCA_000306725.1 中 1815592–1823011 处的一个 <i>Methanolobus</i> 基因座。
- **方法（Method）**：每个配对基因编码另一种蛋白类型上与该结构域亲缘关系最近的同源域（在两项普查中序列一致性均至少为 70%），并相对于随机水平评估盒共享情况。15 个所选基因均带有盒序列，且其最近缘结构域同源体位于另一种蛋白类型上。使用定制程序对近基因侧盒进行打分，所用矩阵分别基于 GlyRS 或 Fic 及最小核苷酸转移酶的盒序列训练得到。在基因三元组中比较了该结构域与蛋白其余部分对盒共享的预测能力，包括一项预设检验（133 个三元组）和一项探索性拟合（两组，分别为 204 和 306 个三元组）。可移动元件检验考察了靶位点重复、末端反向重复序列、邻近重组酶、终止密码子之后的盒序列，以及 IS1634 元件两侧的基序。
- **输出（Outputs）**：每个数据集均给出了共享盒序列的实测计数与预期计数；每个受检 GlyRS 基因均获得了该结构域与近基因侧盒的评分。

</details>

### 证据 3：相关古菌基因的序列比对进一步显示，该结构域中的单个氨基酸残基与盒中的单个碱基存在共变关系。

为寻找可能识别特定碱基的氨基酸残基，研究人员将结构域中的氨基酸替换与相应盒序列中的碱基替换进行了比较。在 867 对相关古菌基因中，约有 24 对在该结构域第 22 位残基存在差异，其中绝大多数在盒的第 1 位碱基也同时存在差异。该残基–碱基关联的共变评分为 7.8，而随机打乱数据中的最高值仅为 5.1（图 4a）。另一项采用不同评分尺度的独立分析沿连接相关蛋白的系统发育树追踪替换事件，在古菌 Fic 蛋白中识别出 7 组残基–碱基关联，其评分超越了结构域外的所有对照位点（最高 z 值为 10.3，对照最高仅为 4.16；图 4b）。Fic 蛋白中排名前列的关联里有 5 组在第二项独立基因组普查中依然位居榜首。在留出的 364 个分析外基因中，这 7 组关联联合评分超越了全部 20,000 组随机位点集合（z 值为 7.85，对照最高仅为 7.6）。在对古菌 Fic 基因的进一步检验中，在 Nanobdellota 门中最能追踪盒共享情况的 6 个残基可用于预测所有其他门类的盒共享情况，反之亦然。这两组选定残基的 z 值分别为 3.6 和 3.7，而 500 组随机选取的 6 个残基最高仅为 2.2，结构域其余部分分别为 0.8 和 1.7。两组共有的 4 个残基（第 5、14、29 和 31 位）均包含在上述 7 组关联之中。此外，系统发育树分析将 Arg 或 Lys 与鸟嘌呤关联，将 Glu 或 Asp 与胞嘧啶关联，将 Val 或 Ile 与胸腺嘧啶关联，这一模式与已知蛋白识别碱基的规律相符。综合而言，这些关联提示该结构域在古菌中识别特定的 DNA 序列。

![在连接盒碱基与结构域残基的示意图下方，柱状图显示第 22 位残基与第 1 位碱基关联评分为 7.8（打乱数据中最高为 5.1），且 Fic 蛋白结构域内部最佳关联的 z 值为 10.3（结构域外对照最高为 4.16）。](figures/ev-covariation-chart.svg)

古菌 β-折叠结构域的氨基酸残基与其基因上游 10-bp 基序（盒）的碱基存在共变。(a) 在第 22 位残基存在差异的相关基因对（约 24 对）通常在第 1 位碱基也存在差异（圆形对比三角形）。该关联的共变评分（衡量两个位点协同变化的稳定程度）为 7.8，而在 500 次数据打乱中最高仅为 5.1，但在结构域亚家族内部该评分仅为 2.3（图中未显示）。(b) 当沿古菌 Fic 蛋白的系统发育树追踪替换事件时，有 7 组残基–碱基关联的评分超越了结构域外的所有对照位点（最高 z 值为 10.3，对照最高为 4.16）。

> **局限性与注意事项（Limitations）**：共同起源或结构域与盒序列的协同交换，即便在没有结构域–DNA 接触的情况下也可能产生上述关联。当在古菌结构域亚家族内部比较基因对时，共变评分降至随机打乱数据的最大值以下。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB 基因组
- **输入（Inputs）**：基因对分析使用了 867 对相关古菌基因以及细菌中共变最强的 6 个残基。系统发育树包含主普查中四个家族的基因：1,455 个古菌 Fic 蛋白、669 个细菌 Fic 蛋白、1,959 个 NTP_transf_8 核苷酸转移酶及 1,034 个独立蛋白。留出的 364 个基因编码非 Fic 蛋白（包括 tRNA 合成酶和最小核苷酸转移酶）或缺乏 Fic 基序的 Fic 蛋白。
- **方法（Method）**：在基因对中，将残基变化相对于碱基变化进行打分，并与 500 次打乱结果比较，同时在结构域亚家族内部重新计算。4 个细菌匹配位点的阈值为预先设定。在树分析中，基因按 95% 序列一致性去冗余，并根据结构域之外的蛋白序列构建生成树；随后使用定制程序沿树枝计算 Cochran–Mantel–Haenszel z 值，并按蛋白序列一致性及结构域与盒的变化比例分层。结构域外的位点及层内打乱数据作为对照。
- **输出（Outputs）**：每项分析均输出了所有残基–碱基组合的评分及对照最大值，并记录了留出集 z 值以及细菌与古菌共有的残基数。

</details>

### 证据 4：在 AlphaFold 模型中，古菌 Fic 蛋白的六个共变残基沿 β-折叠的一侧表面排列，其空间顺序与其在盒中对应碱基的顺序一致。

AlphaFold 预测该古菌结构域由三条反平行 β-链紧密贴合一条螺旋构成（pLDDT 91.1）。这几条 β-链包含了 Fic 蛋白中与盒碱基共变的 7 个残基中的 6 个。这 6 个残基全部背向螺旋朝外伸出，而整体 24 个 β-链位点中仅 13 个朝外。这 6 个残基的空间排列顺序与其对应碱基在盒中的顺序高度吻合（rho 0.986，<i>P</i> ≈ 0.005），而它们在蛋白一级序列中的顺序则并不吻合（rho −0.232）。这些残基跨越 26 Å 的空间距离，与 DNA 大沟中一个盒的 9 个碱基步长相匹配。该预测结构还与一种已知的 DNA 结合折叠相似——该折叠构成了整合酶的三链臂结合结构域 <sup>[[4]](#ref-4)</sup>（图 5），并反复出现于可移动内切核酸酶中 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。该 β-折叠结构域模型与某一臂结合结构域比对的 TM-score 达 0.57–0.64（按模型长度归一化；与 Tn916 及 λ 整合酶的相应结构域比对为 0.38–0.52），且有 29 个酪氨酸整合酶在通常属于臂结合结构域的位置上携带有该 β-折叠结构域。在 Pfam 家族中，该古菌结构域仅与 DUF6788 以及 IS1634 转座酶 N 端有明确匹配。Pfam 提示这两个家族成员的功能之一为 DNA 结合，且某 N 端抗毒素结构域也被提出具有相同功能 <sup>[[9]](#ref-9)</sup>。总体而言，该 β-折叠结构域的上述特征符合 DNA 结合功能。

![预测的古菌蛋白结构域与已解析的整合酶臂结合结构域叠合，显示出较弱的结构相似性，TM-score 为 0.61。](figures/ev-fold-structure.svg)

预测显示某古菌结构域与整合酶的臂结合结构域相似。将预测结构域（橙色，AlphaFold DB A0A849QMJ7）叠合至已解析的臂结合结构域（灰色，PDB 3JU0）上，未对齐部分以浅色显示。按预测结构域长度归一化后，衡量结构相似性的 TM-score 为 0.61。该相似性较弱，反转肽链作为对照时的得分为 0.42。

> **局限性与注意事项（Limitations）**：共同起源可以解释为何这六个残基会与盒碱基发生共变。该结构域与已解析的 DNA 结合 β-折叠之间的同源关系尚未确立，因为其与两个臂结合 Pfam 家族的匹配度并不优于最佳反转序列对照。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：AlphaFold 模型；蛋白质数据库（Protein Data Bank）；Pfam
- **输入（Inputs）**：古菌长发夹分支以 AlphaFold 模型 A0A849QMJ7 为代表，主要为细菌的短发夹分支以模型 A0A356IYB5、A0A351YVJ8 和 A0A1C6J8M8 为代表。已解析结构来自 PDB，其中包括整合酶臂结合结构域 3JU0。Pfam 搜索使用了 27,408 个谱模型和 150 条长发夹结构域序列。
- **方法（Method）**：将每个共变残基沿 β-折叠的位置与其对应碱基在盒中的位置进行相关性分析，并与全部 720 种可能排列顺序以及随机抽取的 6 个朝外位点集合的相关性进行比较。在 PDB 中检索模型结构，并通过 TM-score 将 A0A849QMJ7、A0A356IYB5 以及另一模型 X0ZXH0（第 1–58 位残基）与 3JU0 进行比对。Pfam 匹配统计阈值设为 <i>P</i> < 0.001，并以反转序列作为对照。
- **输出（Outputs）**：分析给出了每个共变残基的朝向与空间顺序、各模型的结构相似性，以及匹配各个 Pfam 家族的序列数量。

</details>

## 潜在后续研究方向

<i>如果某个古菌 β-折叠结构域通过结合成对的启动子基序来调控其自身基因……</i>

1. **该结构域是否将古菌甘氨酰-tRNA 合成酶转化为甘氨酸匮乏的感应器？** 由于酶本身就能够识别其底物，获得 DNA 结合结构域可能是进化出营养感知功能的一条捷径。作为合成酶底物且标志饥饿信号的未氨酰化 tRNA，在 <i>Bacillus subtilis</i> 中可越过转录终止子 <sup>[[10]](#ref-10)</sup>，并能解除酵母合成酶对其自身翻译的抑制 <sup>[[11]](#ref-11)</sup>。在 Pacearchaeales 中，许多甘氨酰-tRNA 合成酶携带该结构域，当甘氨酸短缺时，未氨酰化 tRNA 或许能将其从启动子上拉离。解答这一问题将揭示这些古菌是否能在无需独立调控因子的情况下按需提高合成酶的合成量。
2. **激活古菌 Fic 酶是否也会促使其从自身启动子上释放？** 当一种酶本身即为其自身的阻遏蛋白时，单一开关便能同时控制其酶活性与自身合成。四聚体的形成会抑制 <i>Neisseria meningitidis</i> Fic 酶的激活 <sup>[[12]](#ref-12)</sup>；而在其哺乳动物同源蛋白 FICD 中，单体负责修饰靶蛋白，二聚体则去除该修饰 <sup>[[13]](#ref-13)</sup>。若古菌 Fic 酶具有类似行为且以二聚体形式结合其成对基序，那么亚基解离或许会同时启动靶蛋白修饰与基因转录。解答这一问题将揭示新合成的酶随后是否会通过重新形成二聚体来限制该应答。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Wang et al. 2022, Nature Communications. “A secreted effector with a dual role as a toxin and as a transcriptional factor.” Footprinting showed that the Fic protein CccR protects two inverted 10-bp repeats separated by 26 bp in its own promoter, which it represses. [Link](https://doi.org/10.1038/s41467-022-35522-9)
2. <a id="ref-2"></a>Runge et al. 2026, FEBS Letters. “The *Shewanella oneidensis* Fic enzyme SoFic targets the switch‐I region of EF‐Tu for AMPylation.” Showed that the *Shewanella oneidensis* Fic enzyme SoFic modifies and demodifies elongation factor EF-Tu and binds its own promoter DNA in vitro, suggesting a dual role in transcription and translation. [Link](https://doi.org/10.1002/1873-3468.70457)
3. <a id="ref-3"></a>Panis et al. 2010, PLoS Genetics. “Tight Regulation of the intS Gene of the KplE1 Prophage: A New Paradigm for Integrase Gene Regulation.” Reporter fusions in *Escherichia coli* showed that KplE1 prophage integrase IntS repressed its own promoter about fivefold, attributed to direct binding near the −10 box. [Link](https://doi.org/10.1371/journal.pgen.1001149)
4. <a id="ref-4"></a>Smyshlyaev et al. 2021, Molecular Systems Biology. “Sequence analysis of tyrosine recombinases allows annotation of mobile genetic elements in prokaryotic genomes.” Classified prokaryotic tyrosine recombinases and described the canonical N-terminal arm-binding domain as three β-strands and one helix; SXT-subgroup integrases carried an additional strand and helix. [Link](https://doi.org/10.15252/msb.20209880)
5. <a id="ref-5"></a>Rozman Grinberg et al. 2022, Nature Communications. “A nucleotide-sensing oligomerization mechanism that controls NrdR-dependent transcription of ribonucleotide reductases.” Cryo-EM of *Streptomyces coelicolor* NrdR showed a dATP/ATP-loaded tetramer binding two NrdR boxes through pairs of approximately 43-residue N-terminal zinc ribbons, each preceding an ATP-cone. [Link](https://doi.org/10.1038/s41467-022-30328-1)
6. <a id="ref-6"></a>Shahid et al. 2025, Molecular Microbiology. “NrdR in Streptococcus and Listeria spp.: DNA Helix Phase Dependence of the Bacterial Ribonucleotide Reductase Repressor.” Binding assays with four bacterial NrdRs and an *Escherichia coli* reporter indicated optimal binding when whole helix turns, commonly three, separated NrdR box centers. [Link](https://doi.org/10.1111/mmi.15349)
7. <a id="ref-7"></a>Balaji et al. 2005, Nucleic Acids Research. “Discovery of the principal specific transcription factors of Apicomplexa and their implication for the evolution of the AP2-integrase DNA binding domains.” Sequence and structure searches traced the AP2-integrase DNA-binding fold, finding it in the PI-SceI homing endonuclease and repeatedly combined with mobile endonucleases and recombinases. [Link](https://doi.org/10.1093/nar/gki709)
8. <a id="ref-8"></a>Barth et al. 2023, NAR Genomics and Bioinformatics. “Nuclease genes occupy boundaries of genetic exchange between bacteriophages.” Surveying phage homing endonucleases, the study found *Vibrio* phage ICP1 proteins pairing N-terminal HNH with C-terminal AP2 domains, citing earlier reports of this family in protists, cyanobacteria, and phages. [Link](https://doi.org/10.1093/nargab/lqad076)
9. <a id="ref-9"></a>Kurata et al. 2022, Proceedings of the National Academy of Sciences. “A hyperpromiscuous antitoxin protein domain for the neutralization of diverse toxin domains.” Surveyed Panacea antitoxins across genomes and identified PAD1, lacking detectable homology to known domains, whose N-terminal position and conserved histidines suggested possible DNA binding. [Link](https://doi.org/10.1073/pnas.2102212119)
10. <a id="ref-10"></a>Zhang and Ferré-D’Amaré 2014, Molecular Cell. “Direct Evaluation of tRNA Aminoacylation Status by the T-Box Riboswitch Using tRNA-mRNA Stacking and Steric Readout.” The *Bacillus subtilis glyQS* T-box riboswitch recognized uncharged tRNA without any tRNA-binding protein, and this contact stabilized the riboswitch’s antiterminator conformation. [Link](https://doi.org/10.1016/j.molcel.2014.05.017)
11. <a id="ref-11"></a>Levi and Arava 2019, PLoS Biology. “mRNA association by aminoacyl tRNA synthetase occurs at a putative anticodon mimic and autoregulates translation in response to tRNA levels.” In yeast, higher levels of uncharged histidine tRNA reduced the association of histidyl-tRNA synthetase with its own mRNA and increased translation of the enzyme. [Link](https://doi.org/10.1371/journal.pbio.3000274)
12. <a id="ref-12"></a>Stanger et al. 2016, Proceedings of the National Academy of Sciences. “Intrinsic regulation of FIC-domain AMP-transferases by oligomerization and automodification.” Tetramer formation opposed activation of *Neisseria meningitidis* NmFic and, together with self-modification, made its activity depend nonmonotonically on its concentration. [Link](https://doi.org/10.1073/pnas.1516930113)
13. <a id="ref-13"></a>Perera et al. 2019, The EMBO Journal. “An oligomeric state‐dependent switch in the ER enzyme FICD regulates AMPylation and deAMPylation of BiP.” The endoplasmic reticulum Fic enzyme FICD switched from a dimer that removed AMP from the chaperone BiP to a monomer that attached AMP. [Link](https://doi.org/10.15252/embj.2019102177)

## 公开数据来源与 Accession

### GTDB 基因组

检索了 9,468 个古菌和 189,746 个细菌基因组以查找该结构域及上游盒；列出了示例组装基因组

**公开 Accession**：[`GCA_963806385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963806385.1/) · [`GCA_964366925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964366925.1/) · [`GCA_964383425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964383425.1/) · [`GCA_000306725.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000306725.1/)

### Pfam

蛋白家族谱模型，包括 DUF6788 及 IS1634 转座酶 N 端结构域

**公开 Accession**：[`PF20586`](https://www.ebi.ac.uk/interpro/entry/pfam/PF20586/) · [`PF30413`](https://www.ebi.ac.uk/interpro/entry/pfam/PF30413/) · [`PF12281`](https://www.ebi.ac.uk/interpro/entry/pfam/PF12281/)

### AlphaFold 模型

携带该结构域的四种蛋白的预测结构

**公开 Accession**：[`A0A849QMJ7`](https://www.uniprot.org/uniprotkb/A0A849QMJ7) · [`A0A356IYB5`](https://www.uniprot.org/uniprotkb/A0A356IYB5) · [`A0A351YVJ8`](https://www.uniprot.org/uniprotkb/A0A351YVJ8) · [`A0A1C6J8M8`](https://www.uniprot.org/uniprotkb/A0A1C6J8M8)

### 蛋白质数据库（Protein Data Bank）

用于折叠比对的实验测定结构，包括一个整合酶臂结合结构域

**公开 Accession**：[`3JU0`](https://www.rcsb.org/structure/3JU0)

### 转录起始位点

已发表的 <i>Haloferax volcanii</i> 差异 RNA-seq 图谱，涵盖编码该结构域的基因 <i>HVO_A0256</i>

**公开 Accession**：[`PMC4983044`](https://pmc.ncbi.nlm.nih.gov/articles/PMC4983044/)

### PLSDB 与 INPHARED

用于普查间隔反向重复序列的质粒和噬菌体序列，包括 <i>Thermus</i> 接合元件

## 相关猜想推荐

- **[#178 — 数千种细菌与古菌蛋白可能结合自身编码序列内的 DNA 回文结构](../../02-gene-editors/c178/README.zh.md)** ([English](../../02-gene-editors/c178/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#137 — 部分阿斯加德古菌的重复蛋白可能识别邻近基因编码的短肽](../../07-cellular-complexity/c137/README.zh.md)** ([English](../../07-cellular-complexity/c137/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#272 — 部分无阵列的分枝杆菌 CRISPR 系统可能编码靶向自身质粒的向导 RNA](../../02-gene-editors/c272/README.zh.md)** ([English](../../02-gene-editors/c272/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#206 — 单一可移动元件或利用不同整合酶分别插入细菌和 DPANN 古菌染色体](../../06-mobile-dna/c206/README.zh.md)** ([English](../../06-mobile-dna/c206/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 29.2 KB | `b52256fef03becc6…` |
| [`figures/ev-boxes-chart.svg`](./figures/ev-boxes-chart.svg) | 证据/实验配图 | 15.6 KB | `6462e4745083187d…` |
| [`figures/ev-covariation-chart.svg`](./figures/ev-covariation-chart.svg) | 证据/实验配图 | 19.6 KB | `17fc0681676e6250…` |
| [`figures/ev-exchange-chart.svg`](./figures/ev-exchange-chart.svg) | 证据/实验配图 | 19.8 KB | `b56b22dd7c6f5f57…` |
| [`figures/ev-fold-structure.svg`](./figures/ev-fold-structure.svg) | 证据/实验配图 | 182.3 KB | `a7678159d3dcc048…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.9 KB | `bcfa1c88452051e0…` |

</details>

## 学术引用格式

Claude (2026). *Some archaeal Fic proteins may bind their own promoters through a small β-sheet domain* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/176

```bibtex
@misc{cc_176_2026,
  author = {Claude},
  title = {{Some archaeal Fic proteins may bind their own promoters through a small β-sheet domain}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/176}
}
```
