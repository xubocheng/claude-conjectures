[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/144)

# 猜想 #144：无内含子的人类 HSP70 mRNA 可能反式剪接至数百个远端基因的转录本上

<sub>英文原题：Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes</sub>

> **嵌合 HSP70 RNA** — 在一些受应激的细胞系中，研究人员发现 HSP70 mRNA 在其第 601 位密码子处与其他转录本相连，且连接处带有典型的剪接特征。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#144`（`c144`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | RNA 加工 |
| **数据模态** | 人类生物学, 基因与 RNA, RNA 测序读段, 核糖体谱（Ribo-seq）, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 7 个数据来源（229 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Trans-splicing · Introns and inteins · Mammals · RNA splicing · HSP70 · Chimeric RNA · Osmotic stress · Homo sapiens cell lines and cultured erythroid cells</sub>

## 成立意义

剪接通常连接同一转录本内的外显子，但它也能将相互独立的 RNA 连接在一起。在锥虫和线虫中，这种反式剪接（trans-splicing）会将短的非编码前导序列附着到许多 mRNA 上，而在人类中这一现象则被认为十分罕见。如果该猜想成立，人类分子伴侣 HSP70 的单外显子 mRNA 将成为一个例外——它会将自身大部分蛋白质编码序列提供给许多其他基因的转录本。因此，即使是没有内含子的基因，也能产生多种多样的 RNA。

## 摘要

目前已知的人类反式剪接基因寥寥无几 <sup>[[1]](#ref-1)</sup>，尽管人工改造的 RNA <sup>[[2]](#ref-2)</sup> 和腺病毒 RNA <sup>[[3]](#ref-3)</sup> 可以与多种细胞转录本发生剪接。巨噬细胞也能由远端基因产生嵌合 mRNA <sup>[[4]](#ref-4)</sup>，而应激则可促进异常剪接 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。如今，来自部分受应激人类细胞系的公共 RNA-seq 数据揭示了 HSP70 mRNA（<i>HSPA1A</i> 或 <i>HSPA1B</i>）与数百个远端基因 RNA 之间的嵌合体。这些嵌合体将 HSP70 第 601 位密码子处的剪接供体基序连接至表观剪接受体（以基因组上的 AG 为标志）。在氯化血红素（hemin）处理的 K562 细胞中，99.7% 的连接位点前方存在该 AG，而在 HSP70 mRNA 其他位置的对照位点，这一比例仅为 13%（图 1a、b）。能够避免逆转录假象的直接 RNA 测序（direct RNA sequencing）同样在去腺苷酸化受阻的细胞中检测到了此类连接。然而，核糖体图谱分析（ribosome profiling）几乎未显示这些嵌合体被翻译的迹象。因此，人类 HSP70 mRNA 可能从单一供体反式剪接至数百个受体上（图 1a），使这些嵌合体主要作为剪接副产物形成。

## 概览主图

![常规剪接连接同一转录本的两个外显子，而虚线箭头从无内含子 HSP70 mRNA 中的单个 GU 供体指向多个独立 RNA 的 AG 受体并进一步形成观测到的嵌合体；下方柱状图显示，在位于 AG 之后的连接以及连接至远端基因的直接 RNA 读段中，第 601 位密码子均远超对照位点。](figure.svg)

无内含子的人类 HSP70 mRNA（<i>HSPA1A</i> 或 <i>HSPA1B</i>）可能反式剪接至数百个远端基因的转录本上。(a) 剪接通常在同一转录本内将供体（GU）与受体（AG）连接起来。在所提出的反式剪接（虚线箭头）中，HSP70 第 601 位密码子处的供体转而与独立转录本中的受体相连。这种连接形成的 RNA（即嵌合体）可见于部分受应激的细胞系，但几乎没有被翻译的迹象。(b) 在氯化血红素处理的 K562 细胞中，远端基因的基因组 AG 位于 16,650 个第 601 位密码子连接位点中 99.7% 的前方，而在 HSP70 mRNA 其他位置的对照位点处该比例仅为 13%。(c) 可避免逆转录假象的直接 RNA 测序也在去腺苷酸化受阻的细胞中检测到了这些嵌合体。在第 601 位密码子处，约 41,500 条读段中有 437 条延伸进入远端基因（嵌合读段），而在 20 个对照位点处的约 575,000 条读段中仅有 3 条。

## 计算证据

### 证据 1：受应激人类细胞系的短读长 RNA-seq 揭示了将 HSP70 第 601 位密码子与数百个远端基因中的表观剪接受体相连的嵌合体。

公共 RNA-seq 数据中包含了这样一类读段：其序列与 HSP70 mRNA 匹配直至第 601 位密码子，随后继续延伸进入一个远端基因。1.5 Mb 范围内的邻近配对基因（占连接位点的 30–89%，包括相邻基因 <i>SNHG32</i> 及 HSP70 mRNA 自身内部的位点）被排除在外，因为通读转录（read-through transcription）<sup>[[7]](#ref-7)</sup> 和同一转录本内的剪接可以部分解释延伸至这些区域的读段。在大多数细胞系中，与远端基因形成的嵌合体占 HSP70 mRNA 的比例不到 4%。然而，在某一实验室的 HEK293T 细胞中，山梨醇（sorbitol）诱导的渗透压应激按一种估算方法将该比例从不足 0.3% 提高到 23–30%，每百万读段中的嵌合连接数增加了约 50 倍。这些嵌合体也具有高度多样性，在上述 HEK293T 细胞中有 189 个配对基因被检测到不止一次，而在经氯化血红素应激的 K562 细胞中则有 2,255 个（图 2a）。由于逆转录酶可能会产生假象嵌合体 <sup>[[8]](#ref-8)</sup>，研究人员检查了连接处是否具有剪接特征。在 HSP70 一侧，连接位点位于一个剪接供体基序（CAG|GU）处，尽管 HSP70 基因 <i>HSPA1A</i> 和 <i>HSPA1B</i> 的 mRNA 通常不发生剪接（<i>HSPA1A</i> 可发生内部剪接 <sup>[[9]](#ref-9)</sup>）。在配对基因一侧，几乎所有 HEK293T 和 K562 的连接都紧随基因组上的 AG（剪接受体的标志）。在 K562 细胞中，16,650 个连接位点中有 99.7% 位于该 AG 之后，而在 HSP70 mRNA 其他位置的对照位点处该比例仅为 13%。另一项检验利用了线粒体 RNA——该 RNA 可被逆转录酶接触，但无法被剪接体接触。若为逆转录假象，原本应与该 RNA 产生约 380 个连接（主要在 K562 细胞中），然而实际最多仅发现 4 个（图 2b）。双端测序读段对（read pairs）也指向完整的嵌合分子，因为跨越连接位点的读段其配对读段（mate）几乎总是位于配对基因的下游（在 HEK293T 细胞中为 991 例中的 979 例）。因此，这些嵌合体具有剪接产物的特征。

![一条连接 HSP70 第 601 位密码子与远端基因的读段上方对应 HEK293T 细胞中 189 个配对基因和 K562 细胞中 2,255 个配对基因的柱状图，而一条表示 HSP70 与线粒体 RNA 假象连接的虚线下方对应约 380 个预期连接数和最多 4 个实测连接数的柱状图。](figures/ev-reads-chart.svg)

嵌合 RNA-seq 读段将 HSP70 第 601 位密码子连接至远端基因中的表观剪接受体。(a) 柱状图统计了在山梨醇处理的 HEK293T 细胞（189 个）和氯化血红素处理的 K562 细胞（2,255 个）中被检测到不止一次的远端基因数量。作为受体标志的基因组 AG 位于 16,650 个 K562 连接位点中 99.7% 的前方，而在 HSP70 mRNA 其他位置的对照位点处该比例仅为 13%。(b) 线粒体 RNA 作为对照，因为它可被逆转录酶接触但不能被剪接体接触。鉴于线粒体 RNA 的丰度，逆转录假象原本应产生约 380 个线粒体连接（主要在 K562 细胞中），然而实际最多仅发现 4 个。

> **局限性与注意事项（Limitations）**：这些嵌合体即便确实源于剪接，也可能是渗漏型剪接供体（leaky splice donor）<sup>[[10]](#ref-10)</sup> 产生的无功能产物。山梨醇处理的 HEK293T 细胞中较高的反式剪接比例（约 28%）仅来自单一实验室；采用其他细胞或条件的渗透压应激研究测得的比例仅为 0–2.7%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：HEK293T 和 HCT116 山梨醇处理数据；K562 氯化血红素处理 RNA-seq；其他渗透压项目
- **输入（Inputs）**：短读长 RNA-seq 数据来自经山梨醇处理的 HEK293T（提交保藏时标注为 HEK293）和 HCT116 细胞（SRP644984、SRP708976）、经氯化血红素处理的 K562 细胞（SRP594028）以及第 15 天红系前体细胞。其他渗透压应激研究（SRP464404、SRP681021、SRP693023）用于对比，热处理的 OV90 细胞（SRP495341）、猴痘病毒感染细胞（SRP716983、SRP618870）和肾肿瘤异种移植物（SRP622484）用作对照。人类参考基因组与注释为 hg38（HSP70 供体位于 chr6:31,817,559 和 chr6:31,829,753）和 GENCODE v44，小鼠参考基因组与注释为 GRCm39 和 GENCODE vM39。
- **方法（Method）**：若读段包含第 601 位密码子之前或 20 个对照位点中任一位点之前的 18 个核苷酸，即予以收集。在探索性分析步骤中，对于供体位点和对照位点均统一排除了位于某位点下游 3 个及以上核苷酸处的连接。采用定制程序通过精确的 24 个核苷酸匹配对配对序列进行唯一比对，由此得出 AG 频率及 23–30% 的比例估计值。该估计值使用了山梨醇处理 24 小时后的两个 HEK293T 测序运行，并以 2 小时无血清培养作为对照（非时间匹配对照）。另通过无空位（ungapped）blastn 比对获得了配对基因及每百万读段的连接数。该供体在一条 <i>HSPA1B</i>-<i>SNHG32</i> 通读转录本（ENST00000649802）中已有注释，本研究结合连接位置与基序对其进行了推断，且任何基因组上的 AG 均视为合格的受体。预期线粒体连接数根据每个测序运行的 RNA 组成计算。关于 AG 频率（至少 90%）、线粒体连接及重复验证的标准均在已知探索性结果的情况下预先设定。
- **输出（Outputs）**：按细胞系和处理条件分列的嵌合体比例、每百万读段连接数、配对基因、AG 频率以及实测与预期线粒体连接数。

</details>

### 证据 2：对去腺苷酸化受阻的人类细胞进行的直接 RNA 测序在无逆转录条件下同样检测到了 HSP70 嵌合体。

通过直接读取天然 RNA 分子，纳米孔直接 RNA 测序避免了逆转录和 PCR 带来的假象。因此，研究人员在公共直接 RNA 测序数据中检索了 HSP70 嵌合体，这些数据主要来自一项阻断 poly(A) 尾缩短（去腺苷酸化）的细胞研究中的两个测序运行。在这两个运行中，第 601 位密码子处约 41,500 条读段中有 437 条延伸进入远端基因；相比之下，HSP70 mRNA 其他位置的 20 个对照位点处约 575,000 条读段中仅有 3 条如此（图 1c）。第 601 位密码子的连接处还表现出多项剪接特征：几乎所有连接都紧随配对基因中的 AG（在可精确定位的 388 条中占 384 条），且配对 RNA 始终为正义链方向，从未出现线粒体 RNA。此外，约半数连接位于已注释剪接受体 3 个核苷酸范围内（437 条中占 214 条，而随机预期仅为 3.5 条）。这些嵌合体并不局限于上述两个主要运行：对 40 个运行的更广泛调查发现，第 601 位密码子既可连接至已注释的受体（见于 11 个测序项目中），也可连接至未注释位点。综上所述，这些结果支持嵌合体源自细胞内的剪接过程。

> **局限性与注意事项（Limitations）**：在提供了超过半数受检连接位点的两个测序运行中，阻断去腺苷酸化可能稳定了原本罕见的剪接副产物。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：直接 RNA 测序读段；人类参考注释
- **输入（Inputs）**：两个主要的直接 RNA 测序运行 SRR33573019 和 SRR33573020（SRP585363，PRJNA1263024）来自通过 NOT7 D40A 或 PieF 阻断去腺苷酸化的细胞。更广泛的调查涵盖了 ERR13726196、ERR13726630、ERR13726633、SRR26287825、SRR26287826、SRR26937780、SRR30692517 和 SRR30692519。参考基因组与注释为 hg38 和 GENCODE v44。
- **方法（Method）**：在这项探索性分析中，凡在第 601 位密码子或 20 个对照位点中任一位点离开 HSP70 mRNA 的读段均予以收集。使用剪接模式下的 minimap2 将其配对序列比对至 hg38（由此得到 437 个连接），并以 blastn 作为第二比对工具。随机情况下预期位于已注释受体附近的连接数通过将比对位置平移 60–300 个核苷酸进行估算。
- **输出（Outputs）**：每个位点至远端基因的连接数、AG 频率、与已注释受体的邻近度、配对基因链方向以及线粒体配对情况。

</details>

### 证据 3：人类血液的汇总 RNA-seq 分析提示，地中海贫血和镰状细胞病患者中 HSP70 嵌合体的出现频率高于健康人群。

研究人员在人类实体器官和血液的公共 RNA-seq 数据中检索了从第 601 位密码子延伸进入远端基因的 HSP70 读段。这类嵌合体在大多数实体器官中十分罕见，占该密码子处读段的比例不足 0.05%。在血液数据集中，它们在健康对照中同样罕见（一个队列中为 0.01%，另一个队列中至多为 0.15%）。相比之下，在地中海贫血患者的红细胞和镰状细胞病患者的血液中，该比例达到了 4.5–28%。在这些患者中，30–62% 的嵌合体共享同一个配对基因——泛素基因 <i>UBB</i>。此前在其他样本中也曾检测到过这种配对，但当时支持证据较弱 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup>。由镰状细胞病患者体外培养的红细胞前体细胞同样含有嵌合体，约 1–2% 的 HSP70 mRNA 分子延伸进入远端基因（不含与邻近基因 <i>SNHG32</i> 的连接）。与受应激细胞系中一样，这些前体细胞中几乎所有连接至远端基因的位点均紧随基因组上的 AG，且无一涉及线粒体 RNA。

> **局限性与注意事项（Limitations）**：患者样本中较高的嵌合体比例可能反映的是红细胞前体细胞的存在而非疾病本身，因为分析未对前体细胞含量进行控制。来自两个数据集的正常前体细胞也达到了患者的比例范围，尽管大多数数据集仍低于 1%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：镰状细胞病红系前体细胞；公共血液 RNA-seq；分选的 CD71+ 细胞
- **输入（Inputs）**：公共 RNA-seq 数据来自实体器官以及健康对照、地中海贫血或镰状细胞病患者的血液。其余镰状细胞病样本包括体外培养的前体细胞（SRP600290，30 个汇总运行）和分选的红系细胞（CD71+；一项研究，67 个运行）。正常前体细胞包括源自脐带血的对照敲低第 15 天细胞。
- **方法（Method）**：血液中的比例基于跨文库汇总的嵌合读段与非嵌合读段计算。在针对培养前体细胞的另一项探索性分析中，使用 blastn 和精确 24 核苷酸匹配对配对基因进行比对，并将相同片段合并以统计独立分子数。
- **输出（Outputs）**：各样本集中的嵌合体比例、以 <i>UBB</i> 作为配对基因的嵌合体占比，以及连接至 <i>UBB</i> 受体的基因数量。

</details>

### 证据 4：核糖体图谱分析几乎未检测到跨越第 601 位密码子连接处的核糖体足迹，因而不支持 HSP70 嵌合体被翻译。

部分连接保留了 HSP70 的阅读框，因而理论上可能产生嵌合蛋白。例如，与 <i>UBB</i> 的主要连接会将泛素置于与 HSP70 前 601 个密码子同一阅读框内。如果这些嵌合体被翻译，核糖体应当会留下从第 601 位密码子跨越至远端基因的核糖体足迹（footprints）。在氯化血红素处理人类细胞的公共核糖体图谱分析数据中，共有 1,400 条足迹覆盖该密码子；根据另一实验室 RNA-seq 中的嵌合体比例推算，其中预期应有 20–34 条跨越连接位点，但实际仅检测到 2 条（第二次计数中为 820 条中的 3 条）。在主要处于未应激状态的 HEK293 衍生细胞系中也出现了类似的显著缺口：1,666 条足迹中预期应有 3–7 条跨越连接位点，但实际为 0 条。因此，支持嵌合体发生翻译的直接证据仅相当于来自氯化血红素处理细胞的 2 或 3 条核糖体足迹。

> **局限性与注意事项（Limitations）**：跨越连接处的足迹稀少并不能完全排除存在少量翻译的可能性，因为总体计数较小。RNA-seq 显示，在四种细胞类型中的两种里，某些移码嵌合体比框内嵌合体更罕见，这只是翻译触发降解（translation-triggered decay）的一个尚无定论的迹象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共核糖体图谱分析数据；K562 氯化血红素处理 RNA-seq；人类参考注释
- **输入（Inputs）**：阅读框信息取自短读长连接数据，包括 K562 细胞中的连接（SRP594028）以及山梨醇处理 HEK293T 细胞中的主要 <i>UBB</i> 连接（hg38 chr17:16,381,902）。核糖体足迹来自氯化血红素处理人类细胞的公共核糖体图谱分析以及 72 个 HEK293 衍生细胞系文库。这 72 个文库大多数来自未应激细胞的核糖体图谱分析，但也包括亚砷酸盐处理、饥饿处理、线粒体核糖体（mitoribosome）、48S 和 PAR-CLIP 文库。
- **方法（Method）**：将与编码外显子相连的 RNA-seq 连接分类为框内（in frame）或移码（out of frame）。采用定制程序统计从第 601 位密码子跨越至远端受体的核糖体足迹数。对于氯化血红素处理的细胞，预期跨越足迹数根据 RNA-seq 中的嵌合体比例（1.4–2.4%）计算得出。
- **输出（Outputs）**：各条件下框内连接与移码连接的频率，以及实测与预期的跨越连接处核糖体足迹数量。

</details>

## 潜在后续研究方向

<i>如果无内含子的人类 HSP70 mRNA 反式剪接至数百个远端基因的转录本上……</i>

1. **HSP70 mRNA 是否是在核斑（nuclear speckles）中剪接缓慢的转录本之间寻找配对伙伴的？** 将 RNA 与剪接因子聚集于同一处或许能加快剪接速度，但也伴随错误连接不同分子的风险。核斑正是这样的场所，热休克后，位于核斑旁的转基因 HSP70 基因 <i>HSPA1B</i> 拷贝会产生更多的 RNA <sup>[[13]](#ref-13)</sup>。滞留在核斑中的人类转录本含有难以高效切除的内含子 <sup>[[14]](#ref-14)</sup>，这些内含子上未被使用的受体或许能解释单个 HSP70 供体为何能触及数百个基因。若能找到此类配对伙伴，这些嵌合体便有望揭示其作为细胞核内哪些 RNA 曾发生相遇的天然记录。
2. **当大多数其他基因的转录关闭时，空闲的剪接体是否会转向作用于 HSP70 mRNA？** 剪接的精确性可能依赖于让剪接机器保持忙碌。在出芽酵母中，渗透压应激会降低核糖体蛋白基因的转录 <sup>[[15]](#ref-15)</sup>，而抑制这些含内含子的基因会释放出剪接体，使其作用于 150 多个未注释位点 <sup>[[16]](#ref-16)</sup>。如果受渗透压应激的人类细胞同样缺乏常规内含子，多余的剪接体就可能结合平时不被使用的 HSP70 供体。回答这一问题不仅能解释为何嵌合体水平波动如此之大，还能说明 RNA 之间的竞争有助于维持反式剪接的低发生率。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Yokomori et al. 2024, NAR Genomics and Bioinformatics. “Characterization of trans-spliced chimeric RNAs: insights into the mechanism of trans-splicing.” Comparing *Ciona* and human trans-spliced genes, it identified 9850 in *Ciona* but only 52 in humans, noting that spliced-leader trans-splicing remains unobserved in vertebrates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11155486/)
2. <a id="ref-2"></a>Kikumori et al. 2001, Human Gene Therapy. “Promiscuity of Pre-mRNA Spliceosome-Mediated Trans Splicing: A Problem for Gene Therapy?” A RET-targeted pre-trans-splicing molecule carrying a 3′ splice site spliced onto many endogenous pre-mRNAs in TT cells, while specific RET trans splicing was rare. [Link](https://doi.org/10.1089/104303401750298580)
3. <a id="ref-3"></a>Kikumori et al. 2002, FEBS Letters. “Naturally occurring heterologous trans‐splicing of adenovirus RNA with host cellular transcripts during infection.” During infection with an E1B 55 kDa-deficient adenovirus mutant, viral RNA was trans-spliced with several host pre-mRNAs, including beta-actin and GAPDH, and overexpressing a trans-splicing RNA in a model system inhibited proliferation. [Link](https://doi.org/10.1016/s0014-5793%2802%2902878-8)
4. <a id="ref-4"></a>Venezia et al. 2026, Nature. “Functional chimeric mRNAs encode proteins in mammalian immunity.” Direct RNA sequencing of mouse and human macrophages found chimeric mRNAs joining annotated splice sites of distant genes, including an inflammation-induced *Gsdmd-Tmem106a* transcript that encodes a functional protein. [Link](https://doi.org/10.1038/s41586-026-10982-x)
5. <a id="ref-5"></a>Nevo et al. 2012, Nucleic Acids Research. “Genome-wide activation of latent donor splice sites in stress and disease.” Exon-array analysis of heat-shocked human HEK 293T cells found 508 latent 5′ splice sites, mostly preceded by in-frame stop codons, activated at least 1.5-fold, with similar activation in hypoxia and cancers. [Link](https://doi.org/10.1093/nar/gks834)
6. <a id="ref-6"></a>Chwalenia et al. 2017, Genes. “Connections between Transcription Downstream of Genes and cis-SAGe Chimeric RNA.” In HEK293T cells, osmotic stress left most tested neighbor-gene chimeric RNAs unchanged or reduced at 1 h but raised them by 24 h; in another study’s RNA-Seq, 1 h of KCl increased their number. [Link](https://doi.org/10.3390/genes8110338)
7. <a id="ref-7"></a>Hadar et al. 2022, iScience. “Stress-induced transcriptional readthrough into neighboring genes is linked to intron retention.” In mouse fibroblasts, heat, oxidative or osmotic stress induced readthrough into neighboring genes, seen in polyadenylated RNA and linked to intron retention. [Link](https://doi.org/10.1016/j.isci.2022.105543)
8. <a id="ref-8"></a>Roy 2017, PeerJ. “Transcriptomic analysis of diplomonad parasites reveals a trans-spliced intron in a helicase gene in *Giardia*.” Transcriptome screening of diplomonads found one new trans-spliced *Giardia* intron, noted under ten confirmed human genic trans-splicing cases, and attributed most chimeric reads to reverse-transcriptase artifacts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5224939/)
9. <a id="ref-9"></a>Marquez et al. 2015, Genome Research. “Unmasking alternative splicing inside protein-coding exons defines exitrons and their role in proteome plasticity.” Characterized exitron splicing in *Arabidopsis* and human, including an exitron in intronless human *HSPA1A* whose splicing removes an ATPase subdomain and matches three *Ciona* exons. [Link](https://doi.org/10.1101/gr.186585.114)
10. <a id="ref-10"></a>Kowarz et al. 2012, Cancers. “Do Non-Genomically Encoded Fusion Transcripts Cause Recurrent Chromosomal Translocations?” Early-terminated transcripts of genes at translocation breakpoints carry an unsaturated splice donor that can be spliced to cryptic exons or in trans to other transcripts. [Link](https://doi.org/10.3390/cancers4041036)
11. <a id="ref-11"></a>Haddox et al. 2024, Genes & Diseases. “Landscape of chimeric RNAs in COVID-19 patient blood.” Three fusion-detection programs were applied to whole-blood RNA-seq from 178 COVID-19 patients, yielding over 30,000 chimeric RNA predictions and roughly 500 high-confidence ones. [Link](https://doi.org/10.1016/j.gendis.2024.101348)
12. <a id="ref-12"></a>Davidson et al. 2022, Genome Biology. “JAFFAL: detecting fusion genes with long-read transcriptome sequencing.” Introduced a long-read fusion finder, applied to MCF-7 among other cell lines, that ranked breakpoints away from exon boundaries as low confidence, often library-preparation chimeras. [Link](https://doi.org/10.1186/s13059-021-02588-5)
13. <a id="ref-13"></a>Kim et al. 2019, The Journal of Cell Biology. “Gene expression amplification by nuclear speckle association.” After heat shock, *HSPA1B* transgenes and endogenous HSP70 genes had higher levels of nascent transcripts when they were associated with nuclear speckles. [Link](https://doi.org/10.1083/jcb.201904046)
14. <a id="ref-14"></a>Wu et al. 2024, Science Advances. “Dynamics of RNA localization to nuclear speckles are connected to splicing efficiency.” Human transcripts stably enriched in nuclear speckles contained inefficiently excised introns, and disrupting speckles specifically affected the splicing of speckle-enriched transcripts. [Link](https://doi.org/10.1126/sciadv.adp7727)
15. <a id="ref-15"></a>Garre et al. 2013, PLoS ONE. “Nonsense-Mediated mRNA Decay Controls the Changes in Yeast Ribosomal Protein Pre-mRNAs Levels upon Osmotic Stress.” In *Saccharomyces cerevisiae* under osmotic stress, ribosomal protein genes had lowered transcription rates, although these rates did not fully explain the drop in the genes’ pre-mRNA levels. [Link](https://doi.org/10.1371/journal.pone.0061240)
16. <a id="ref-16"></a>Talkish et al. 2019, PLoS Genetics. “Rapidly evolving protointrons in Saccharomyces genomes revealed by a hungry spliceosome.” In budding yeast, repressing the highly transcribed, intron-containing ribosomal protein genes reduced competition for the spliceosome, and splicing then occurred at more than 150 previously unannotated locations. [Link](https://doi.org/10.1371/journal.pgen.1008249)

## 公开数据来源与 Accession

### HEK293T 与 HCT116 山梨醇处理数据

某一实验室的 HEK293T 山梨醇处理时间序列及 HCT116 山梨醇处理 RNA-seq

**公开 Accession**：[`SRP644984`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP644984) · [`SRP708976`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP708976)

### K562 氯化血红素处理 RNA-seq

经氯化血红素处理的 K562 细胞短读长测序数据

**公开 Accession**：[`SRP594028`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP594028)

### 直接 RNA 测序读段

去腺苷酸化受阻人类细胞的纳米孔直接 RNA 测序数据

**公开 Accession**：[`SRR33573019`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33573019) · [`SRR33573020`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33573020) · [`SRP585363`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP585363) · [`PRJNA1263024`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1263024)

### 镰状细胞病红系前体细胞

由镰状细胞病患者体外培养的红系前体细胞，共 30 个测序运行

**公开 Accession**：[`SRP600290`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP600290)

### 其他渗透压项目

来自其他实验室的软骨细胞山梨醇处理与角膜细胞高渗处理 RNA-seq

**公开 Accession**：[`SRP464404`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP464404) · [`SRP681021`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP681021) · [`SRP693023`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP693023)

### 人类参考注释

GRCh38 基因组与 GENCODE v44；<i>HSPA1B</i>-<i>SNHG32</i> 通读转录本

**公开 Accession**：[`ENST00000649802`](https://www.ensembl.org/id/ENST00000649802)

### 读段计数背后的测序数据

<details>
<summary><strong>展开完整数据对照表（共 18 行）</strong></summary>

| Data | Accessions |
|---|---|
| Human HEK293T cells (HEK293 in the deposit), sorbitol time course RNA-seq (1,705 of 1,712) | PRJNA1365060, GSE310049, SRP644984, SRR36039740, SRR36039741, SRR36039742, SRR36039743, SRR36039744, SRR36039745, SRR36039746, SRR36039747, SRR36039748, SRR36039749, SRR36039750, SRR36039751, SRR36039752, SRR36039753 (24 h: SRR36039746, SRR36039747, 12 h: SRR36039750, SRR36039751, 0 h: SRR36039752, SRR36039753) |
| Human HCT116 cells treated with sorbitol, RNA-seq, same laboratory | PRJNA1477640, GSE335237, SRP708976 |
| Human K562 cells, hemin experiment, RNA-seq (16,599 of 16,650; hemin alone: SRR34128578–SRR34128580; hemin with nilotinib: SRR34128572–SRR34128574; the rest without hemin) | PRJNA1281036, GSE300483, SRP594028, SRR34128572, SRR34128573, SRR34128574, SRR34128575, SRR34128576, SRR34128577, SRR34128578, SRR34128579, SRR34128580, SRR34128581, SRR34128582 |
| Human U138 cells after a 44 °C water bath (except SRR38391481, 42 °C, and SRR38391491, 37 °C), sampled 24 h later (SRR38391517 and SRR38391518 at once), RNA-seq | PRJNA1462325, SRP697716, SRR38391471, SRR38391481, SRR38391491, SRR38391515, SRR38391516, SRR38391517, SRR38391518 |
| Human HCT116 cells treated with proteasome inhibitor MG132 (SRR31535524 also with steviol; SRR31535530, DMSO only), RNA-seq | PRJNA1191469, SRP548039, SRR31535524, SRR31535526, SRR31535527, SRR31535530 |
| Human direct RNA sequencing, 11 projects, junctions at annotated acceptors | ERP160697: ERR13726196, ERR13726630, ERR13726633, SRP464679: SRR26287825, SRR26287826, SRP473930: SRR26937779, SRR26937780, SRP486112: SRR27737077, SRP506565: SRR28970556, SRP377022: SRR30692517, SRP585363: SRR33573018, SRR33573019, SRR33573020, SRR33573021, SRP588915: SRR33793356, SRR33793357, SRP622301: SRR35513186, SRR35513188, SRP618757: SRR37449832, SRP649322: SRR38521628, SRR38521629 |
| Human direct RNA sequencing, one project, unannotated acceptor only | SRP563333: SRR32315312 |
| Human footprint libraries: K562 (2 of 1,400), MM.1S, 72 footprint libraries of HEK293-derived lines (50 HEK293T) | PRJNA339577, SRP082436: SRR4045272, SRR4045273, SRP027015: SRR931821, 72 runs: ERR13103636 SRR29256527 SRR29294566 SRR30244837 SRR32256202 SRR34410433 SRR26942051 SRR27486057 SRR29849624 SRR30758593 SRR33588339 SRR35487283 ERR15198288 SRR27448366 SRR29566608 SRR30659332 SRR33050311 SRR34634565 SRR27177525 SRR33116105 SRR30008766 SRR32230430 SRR34995499 SRR35630256 SRR29256526 SRR29294565 SRR30244835 SRR32256201 SRR34410432 SRR35669974 SRR26182385 SRR27486056 SRR29849623 SRR30758592 SRR33588338 SRR35487281 SRR27177530 SRR33116106 SRR30008767 SRR32230431 SRR34995501 SRR35630257 SRR26182384 SRR27448367 SRR29566609 SRR30659333 SRR33050312 SRR34634566 ERR15198287 SRR27430028 SRR29385961 SRR30321770 SRR32538678 SRR34403242 SRR27183575 SRR27955635 SRR29856586 SRR31527392 SRR33604092 SRR35500049 ERR13103637 SRR27430027 SRR29385960 SRR30321769 SRR32538676 SRR34403241 SRR26942052 SRR27955634 SRR29856585 SRR31527391 SRR33604091 SRR35500048 |
| Human red blood cells, thalassemia study, RNA-seq | PRJNA1074078, SRP493515, SRR28232806, SRR28232807, SRR28232808, SRR28232809, SRR28232810, SRR28232811, SRR28232812, SRR28232813, SRR28232819, SRR28232820, SRR28232814, SRR28232815, SRR28232816, SRR28232817, SRR28232818 |
| Sickle-cell whole blood, RNA-seq (28%, 50 runs; 4.5% and healthy controls) | PRJNA1072682, GSE254951, SRP487803; PRJNA1022793, SRP468142 |
| Heat-stroke blood cells and perfused lung, RNA-seq | PRJNA1515929, PRJNA1077969, PRJNA610580 |
| Sorted erythroblasts of healthy donors, with and without malaria infection | SRP440208 |
| Human cultured red-cell precursors, control, day 15, RNA-seq | PRJNA1390068, SRP655955, SRR36481995, SRR36481996, SRR36481998 |
| Other laboratories’ osmotic stress RNA-seq runs, each under 0.1% | SRP681021 (GSE323164), SRP693023 (PRJNA1455151), SRP464404 (GSE244584) |
| Other laboratories’ osmotic stress RNA-seq runs, 0.2–2.7% | SRP678069, SRP550096 |
| SRSF3 and SF3B5 knockdown, RNA-seq | SRP545232, PRJNA1258878, PRJNA523954 |
| Mild heat stress and other comparison RNA-seq datasets | SRP495341 (GSE261649), SRP716983 (GSE338258), SRP618870 (GSE307689), SRP622484 (GSE308449), SRP600290 (GSE302368), SRP364049 (GSE198630; HCT116 with celastrol: SRR18328107, SRR18328108) |
| Human genome positions (hg38, GENCODE v44): donors and UBB acceptor | hg38 chr6:31817559 and chr6:31829753 (+), donor, chr17:16381902, UBB acceptor, GENCODE v44 |

</details>

## 相关猜想推荐

- **[#169 — 多鳍鱼的一种疱疹病毒可能通过反式剪接向数百个宿主 mRNA 贡献同一个外显子](../../03-splicing/c169/README.zh.md)** ([English](../../03-splicing/c169/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#17 — 叶须虫可能将类似信号肽的外显子反式剪接至位于其他染色体上的基因 RNA 上](../../03-splicing/c017/README.zh.md)** ([English](../../03-splicing/c017/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#46 — 反式剪接或为等辐骨虫或其共生体中的数百种无关蛋白提供信号肽](../../03-splicing/c046/README.zh.md)** ([English](../../03-splicing/c046/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#26 — 人类细胞可能重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA](../../04-central-dogma/c026/README.zh.md)** ([English](../../04-central-dogma/c026/README.md)) · *第 IV 章：中心法则的延伸与例外*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 27.3 KB | `711649fbd3bc4517…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 19.0 KB | `eca3da1b09575323…` |
| [`share.png`](./share.png) | 分享预览卡 | 31.9 KB | `58262ffb798a4030…` |

</details>

## 学术引用格式

Claude (2026). *Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/144

```bibtex
@misc{cc_144_2026,
  author = {Claude},
  title = {{Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/144}
}
```
