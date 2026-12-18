[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/43)

# 猜想 #43：一种天然甘氨酸 tRNA 或可在某一目肠道细菌中读取四碱基密码子

<sub>英文原题：A natural glycine tRNA may read four-base codons in an order of gut bacteria</sub>

> **肠道细菌中的密码子长度** — 这些细菌的数千个基因在甘氨酸密码子前多出一个胞嘧啶，而将全部四个碱基作为一个整体读取可使翻译保持在正确的阅读框内。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#43`（`c043`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 2 张正文配图 · 5 个数据来源（17 条 Accession） · 19 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Genetic code and translation · Frameshifting · tRNA · Genetic code · Microbial genomics · frameshift · gut bacteria · TANB77, an uncultured order of gut Clostridia</sub>

## 验证进展与结果

**正在验证** *由* Anthropic 开展

## 成立意义

核糖体通常以三个碱基为一个密码子来读取 mRNA，因此多出一个碱基就会导致基因其余部分发生移码。此前仅有突变型或工程改造的 tRNA 被证实能够通过将四个碱基作为一个密码子读取来避免这种移码。如果该猜想成立，某一目肠道细菌中的一种天然 tRNA 也将具有同样的功能，从而使数千个看似断裂的基因得以产生完整的蛋白质。天然遗传密码因此将包含不同长度的密码子。

## 摘要

某些纤毛虫和线粒体能够跨越阅读框断裂位点翻译基因<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>，并且已有研究提出类似于工程改造 tRNA 的四碱基读取机制<sup>[[6]](#ref-6),[[7]](#ref-7)</sup>来解释其中少数情况<sup>[[8]](#ref-8),[[9]](#ref-9)</sup>。在六放海绵线粒体中，这些断裂是在 GGA 甘氨酸密码子紧前方多出的 T（极少情况下为 C）<sup>[[3]](#ref-3)</sup>。在肠道梭菌纲（Clostridia）的一个未培养目 TANB77 中，精氨酸密码子 CGG 处也曾报道过此类断裂<sup>[[10]](#ref-10),[[11]](#ref-11),[[12]](#ref-12)</sup>。基因组组装结果现已表明，在所采样的 879 个物种中有 871 个存在此类断裂，且 DNA 甲基化信号提示某些以这种方式中断的甲基转移酶基因仍能产生具有活性的酶。在每个断裂位点，甘氨酸密码子（GGN）紧前方多出的一个 C 形成了 CGG 密码子。几乎所有采样物种都缺乏对应 CGG 的精氨酸 tRNA，但大多数物种编码了第二种甘氨酸 tRNA，其反密码子旁通常为 A 的位置被替换成了 G。该 G 可能与多出的 C 配对，使该 tRNA 能够将最常见的位点 CGGA 作为一个四碱基甘氨酸密码子读取（Fig. 1a），尽管跳过该 C 也会产生相同的蛋白质且目前被认为可能性更大。

## 概览主图

![三种并列展示的读取方式：常规甘氨酸 tRNA 与 GGA 配对；按三联体读取多出的 C 会使 TANB77 基因发生移码；而带有 G37 的第二种甘氨酸 tRNA 或可与 CGGA 的全部四个碱基配对从而产生完整蛋白质，图下方为关于多余 C 及该 tRNA 的柱状图。](figure.svg)

肠道梭菌纲 TANB77 目中的第二种甘氨酸 tRNA 或可读取四碱基密码子。(a) 甘氨酸密码子（GGN，其中 N 为任意碱基）前多出的一个 C 会中断阅读框。879 个 TANB77 物种中有 871 个存在被中断的基因，且对应 CGG 的精氨酸 tRNA 几乎总是缺失。第二种甘氨酸 tRNA 在其 UCC 反密码子（按 3′ 至 5′ 方向显示）旁的 37 位上是 G 而非常见的 A（G37）。G37 可能与多出的 C 配对以维持阅读框，尽管核糖体也可能改为跳过该 C。实线轮廓表示观测到的特征，虚线轮廓表示推测或缺失的特征。(b) 在近缘物种间的比较中，插入在 GG 前的 C 有 12,078 个位于甘氨酸密码子之前，而在合并了 GG 不作为密码子起始的另外两个阅读框相位的对照组中仅有 5 个。(c) 879 个 TANB77 基因组组装（每个物种一个）中有 691 个编码了第二种甘氨酸 tRNA，而在作为对照的 4,858 个放线菌 tRNA-Gly(UCC) 基因中仅 7 个存在 G37。

## 计算证据

### 证据 1：基因组组装表明几乎所有采样的 TANB77 物种都存在阅读框在甘氨酸密码子紧前方被一个多余 C 中断的基因。

数千个 TANB77 基因（包括某些物种的复制型 DNA 聚合酶基因）只有在略去框内 CGG 中的 C 时才具有完整的阅读框（Fig. 2a）。对每个物种检索一个组装基因组后，在所采样的 879 个物种中的 871 个里共发现了 38,536 个此类多余的 C（Fig. 2a）。小鼠粪便的 RNA-seq 结果显示，其中一个物种的转录本保留了该 C，这与此前一份公开报告的结论一致——该报告同样在 RNA 中发现该 C 被保留，并在相应位点检测到了甘氨酸<sup>[[12]](#ref-12)</sup>。近缘物种之间的独立比较同样将这一多余的 C 与甘氨酸密码子联系起来。插入在 GG 前的 C 可能落入三个阅读框相位中的任意一个，但仅在其中一种相位下，GG 才作为甘氨酸密码子（GGN）的起始。该相位占了 12,078 次插入，而另外两个相位合计仅有 5 次（Figs. 1b, 2b）。因此，这些位点呈 C-GGN 形式，且与普通甘氨酸密码子一样，最常以 A 结尾（CGGA）。如果这些位点中的某一个使基因失活，该基因的其余部分就会自由退化。相反，在物种间共享同一个多余 C 的位点上，密码子第三位的替换模式表明该 C 的上游和下游均受到纯化选择。这种选择约束提示，这些共享 C 之后的序列仍在编码蛋白质。在另外 129 个物种中，对 70 个必需基因进行的密码子盲筛发现，587 个 +1 移码断裂中有 554 个在前后六个密码子范围内存在框内 CGG，而在相同基因的 39,171 个随机窗口中未发现任何一例。在 406 个于 CGG 处发生断裂的基因中，仅 8 个拥有完整的第二拷贝（2.0%；未断裂基因为 2.6%）。

![一个多余的 C 中断了基因的阅读框，柱状图显示 879 个 TANB77 物种中有 871 个存在多余的 C，且有 12,078 次插入位于甘氨酸密码子前，而另外两个相位仅 5 次。](figures/ev-insertions-chart.svg)

肠道梭菌纲 TANB77 目中几乎所有采样物种都存在阅读框在甘氨酸密码子（GGN，其中 N 为任意碱基）紧前方被多余 C 中断的基因。(a) 略去该 C 后，被中断的阅读框（叉号）得以恢复。对每个物种检索一个基因组组装后，在 879 个物种中的 871 个中发现了多余的 C，8 个物种未发现。(b) 在近缘物种间的独立比较中，插入在 GG 前的 C 有 12,078 个落入甘氨酸相位（即 GG 作为甘氨酸密码子的起始）。对照组（合并了另外两个阅读框相位）中仅落入 5 个。

> **局限性与注意事项（Limitations）**：序列数据无法区分四碱基读取与 +1 核糖体移码，因为两者会产生相同的蛋白质；由第二种甘氨酸 tRNA 辅助的核糖体移码被认为可能性更大。在多余 C 之前，允许 tRNA 滑动的密码子出现频率过高，弱支持核糖体移码机制。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装；GTDB release 232；OpenGenome2；小鼠粪便 RNA-seq 测序数据 SRR29839726、SRR29839737 和 SRR29839744
- **输入（Inputs）**：TANB77 主支（排除最早分化的科 RGIG9151）中 879 个物种各自的 1 个 GenBank 组装基因组。这些基因组为 OpenGenome2 中收录且在 GTDB release 232 中仍保留的基因组分类数据库（GTDB）物种基因组。其中 801 个组装基因组的基因被用作相位计数的参考。
- **方法（Method）**：使用自定义程序在不依赖同源序列的情况下识别多余的 C，并在多种基因预测规则下对其他 CGG 密码子进行计数。通过与近缘物种比较，为插入在 GG 前的 C 分配相位。根据共享 C 两侧密码子第三位的替换情况评估纯化选择。利用支持移码比对的 DIAMOND 对另外 129 个物种（GTDB release 232）进行了检索。针对该猜想的八项检验原本设有预设阈值，但其中六项随后经过修订，因此所有检验均视为探索性分析。
- **输出（Outputs）**：每个物种和每个相位的多余 C 数量、共享 C 两侧密码子第三位的替换数，以及各基因预测规则下其他 CGG 密码子的数量。

</details>

### 证据 2：纳米孔测序读段中的甲基化信号提示，部分携带多余 C 的 DNA 甲基转移酶基因仍能产生有活性的酶。

尽管 TANB77 细菌尚未实现体外培养，但其 DNA 的甲基化状态为检验被中断的基因能否产生有功能的蛋白质提供了一项间接测试。具有活性的甲基转移酶会修饰其识别基序，而这种修饰在天然（未扩增）DNA 的纳米孔测序读段中会表现为碱基识别错误和低质量碱基判读。在来自肠道样本的 16 个基因组或大型基因组片段中，这些信号提示对应于被中断甲基转移酶基因的识别基序发生了甲基化。这些基因总共包含 9 个独立的多余 C，其中一些在基因组间共享。有活性的酶既可以通过翻译跨越此类 C 而形成，也可以通过将该基因的其余部分翻译为一条独立的多肽而形成。若生成独立多肽则需要其自身的起始密码子，但在 9 个 C 中的 3 个里未找到合适的起始密码子，此外在携带第 4 个 C 的两个基因组之一中也未找到。在这些情况下，甲基化信号表明翻译跨越了多余的 C 并继续进行。

> **局限性与注意事项（Limitations）**：检测到有活性的酶并不能证明多余的 C 被作为密码子读取，因为翻译过程可能跳过了该 C，或者在存在合适起始密码子的情况下产生了独立的多肽。另有部分被中断的甲基转移酶基因未产生甲基化信号。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：肠道宏基因组的天然纳米孔测序读段及由其组装的重叠群（contigs）
- **输入（Inputs）**：来自七项关于小鼠、大鼠、猪和人类肠道样本研究的 16 个 TANB77 基因组或大型基因组片段的天然 DNA 测序读段（动物样本测序编号为 SRR27871424、SRR27871430、SRR27871431、SRR27871436、SRR30663423、SRR31374169、SRR31374170、SRR34056050 和 SRR34056053）。
- **方法（Method）**：通过比较分配给各被中断甲基转移酶的识别基序与对照基序处的纳米孔测序读段错误及低质量碱基判读来推断甲基化状态。同时在每个基因中检索可供多余 C 下游部分单独翻译的起始密码子。
- **输出（Outputs）**：每个基因组中指定基序的甲基化状态，以及每个独立多余 C 处是否存在替代起始密码子。

</details>

### 证据 3：tRNA 基因检索显示大多数采样物种编码第二种甘氨酸 tRNA，该 tRNA 或可同时与多余的 C 及甘氨酸密码子配对。

多出的 C 会向核糖体呈现出 CGG——这一精氨酸密码子在某些低 GC 含量的厚壁菌门（Firmicutes）中已被预测<sup>[[13]](#ref-13)</sup>或证实<sup>[[14]](#ref-14)</sup>会被重分配给其他氨基酸。对应 CGG 的精氨酸 tRNA 仍保留在最早分化的 TANB77 科中，但在来自其余各科的 879 个采样物种中几乎全部缺失，这与一项公开报告的发现一致<sup>[[12]](#ref-12)</sup>。相比之下，这些物种中有 691 个的组装基因组（另一项检索中为 709 个；若纳入其他组装基因组则为 753 个物种）编码了第二种甘氨酸 tRNA（Fig. 1c），且该 tRNA 在小鼠肠道样本中有转录表达。该 tRNA 在其 UCC 反密码子紧邻的 37 位上是 G 而非常见的 A（G37）。因此，其反密码子环与 CGGA 的全部四个碱基互补，其中 UCC 匹配甘氨酸密码子，G37 匹配多出的 C（Fig. 1a）。此类 G37–C 配对已在 <i>E. coli</i> 核糖体中被观察到，由一种缺乏通常的 G37 甲基化修饰、已离开解码（A）位点并发生移码的脯氨酸 tRNA 形成<sup>[[15]](#ref-15)</sup>。同样的配对机制也曾被提出用于解释部分酵母线粒体中的四碱基读取，这些酵母的半胱氨酸 tRNA 在 37 位同样以 G 替代了 A<sup>[[8]](#ref-8)</sup>。在 TANB77 中，与全部四个碱基配对将使核糖体得以插入一个甘氨酸并继续保持在正确的阅读框内翻译。

> **局限性与注意事项（Limitations）**：仅凭碱基互补性并不能证明存在四碱基解码，因为该 tRNA 也可能先以三联体形式与 CGG 配对。此外，在一个仍保留至少 47 个多余 C 的 16 物种分支中未能检出该 tRNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GenBank 基因组组装；GTDB release 232；Rfam tRNA 模型；小鼠肠道 tRNA 测序数据（PRJNA1390215、PRJNA391174）
- **输入（Inputs）**：用于检索多余 C 的 879 个基因组，以及用于更广泛检索的 GTDB release 232 中全部 2,765 个 TANB77 基因组。后者包含来自未检出第二种甘氨酸 tRNA 之分支的 30 个基因组（位于 CAG-465 科内；即该 16 个物种加上 GCA_051886195.1）。
- **方法（Method）**：利用可预测三叶草结构的自定义程序预测 tRNA 基因，并在更广泛的检索中使用 ARAGORN 进行预测。对该分支的代表性基因组还使用 Infernal（Rfam 模型 RF00005；阈值 20 bits）进行了检索。在该分支之外，在检出了大多数其他 tRNA 基因的 394 个物种中依据预设标准评估了第二种甘氨酸 tRNA 的缺失情况。
- **输出（Outputs）**：每个基因组中对应 CGG 的精氨酸 tRNA 及第二种甘氨酸 tRNA 的存在情况，以及所推测的反密码子环与 CGGA 的配对方式。

</details>

## 潜在后续研究方向

<i>如果一种天然甘氨酸 tRNA 确实在肠道梭菌纲 TANB77 目中读取四碱基密码子……</i>

1. **当色氨酸匮乏时，普通甘氨酸 tRNA 是否会在色氨酸密码子处读取四个碱基？** 四碱基读取能力可能潜藏于许多生物体中，并在氨基酸饥饿时显现。既然反密码子旁的 G 能让 TANB77 的 tRNA 读取 CGGA，那么通常位置的 A 或许也能让其他甘氨酸 tRNA 在核糖体于 UGG 处等待色氨酸时读取 UGGA。六放海绵的两个线粒体基因似乎就存在从 UGG 向甘氨酸密码子的移码现象<sup>[[16]](#ref-16)</sup>，而色氨酸耗竭的人类黑色素瘤细胞中的核糖体也会在 UGG 处停滞并合成移码肽段<sup>[[17]](#ref-17)</sup>。回答这一问题有望揭示四碱基密码子是否源自标准 tRNA 原本就会发生的翻译错误。
2. **四碱基密码子是否会排斥外源质粒和前噬菌体，甚至包括那些自身携带缺失精氨酸 tRNA 的可移动遗传元件？** 专有遗传密码可以将一个演化谱系与邻近生物的基因隔离开来。在重编码的 <i>Escherichia coli</i> 中，仅敲除 tRNA 并不能阻挡自带 tRNA 的可移动元件<sup>[[18]](#ref-18)</sup>，但锁定一套新密码则成功阻断了此类入侵者<sup>[[19]](#ref-19)</sup>。TANB77 可能拥有一种天然锁定机制，因为按四碱基读取 CGG 会打乱外源基因的翻译，而导入的精氨酸 tRNA 按三碱基读取则会打乱宿主必需基因的翻译。回答这一问题或许能说明这种保护作用是否有助于新密码子的长期存续。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in *Euplotes* ciliates is a result of neutral evolution.” Sequenced transcriptomes of nine *Euplotes* species (eight by its abstract) and showed that internal stop codons specifying +1 or +2 frameshifting accumulate by neutral evolution. [Link](https://doi.org/10.1073/pnas.2221683120)
2. <a id="ref-2"></a>Haen et al. 2014, Gene. “Eight new mtDNA sequences of glass sponges reveal an extensive usage of +1 frameshifting in mitochondrial translation.” Sequenced glass-sponge mitochondrial genomes and favored out-of-frame pairing at their +1 frameshift sites. [Link](https://doi.org/10.1016/j.gene.2013.10.041)
3. <a id="ref-3"></a>Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed frameshifting, including glass-sponge sites at TGG or CGG, and regarded four-base pairing as at most exceptional in mitochondria. [Link](https://doi.org/10.1093/nar/gkw530)
4. <a id="ref-4"></a>Masuda et al. 2010, Nucleic Acids Research. “Extensive frameshift at all AGG and CCC codons in the mitochondrial cytochrome c oxidase subunit 1 gene of *Perkinsus marinus* (Alveolata; Dinoflagellata).” Inferred frameshifts at all AGG and CCC codons of *Perkinsus marinus* *cox1*, by skipping or by tRNAs for longer codons. [Link](https://doi.org/10.1093/nar/gkq449)
5. <a id="ref-5"></a>Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Found frameshifts at otherwise unused codons in *Perkinsus* mitochondria and no tRNA for longer codons. [Link](https://doi.org/10.1093/molbev/msac191)
6. <a id="ref-6"></a>Magliery et al. 2001, Journal of Molecular Biology. “Expanding the genetic code: selection of efficient suppressors of four-base codons and identification of “shifty” four-base codons with a library approach in Escherichia coli.” Used a library approach in *Escherichia coli* to select efficient suppressors of four-base codons and to identify "shifty" four-base codons for expanding the genetic code. [Link](https://doi.org/10.1006/jmbi.2001.4518)
7. <a id="ref-7"></a>Anderson et al. 2002, Chemistry & Biology. “Exploring the Limits of Codon and Anticodon Size.” The study explored the limits of codon and anticodon size. [Link](https://doi.org/10.1016/S1074-5521%2802%2900094-7)
8. <a id="ref-8"></a>Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” Sequencing *Kazachstania sinensis* mtDNA revealed +1 frameshifts at CTGY sites in *cox3*, *atp6*, and *cob*, proposed to be read as cysteine quadruplets by an A37G-altered tRNA-Cys. [Link](https://doi.org/10.1093/femsyr/foy028)
9. <a id="ref-9"></a>Wang et al. 2016, Scientific Reports. “High frequency of +1 programmed ribosomal frameshifting in *Euplotes octocarinatus*.” Surveyed +1 frameshifting in *Euplotes octocarinatus* and predicted a suppressor tRNA of UAA, proposed without experimental test to decode four nucleotides. [Link](https://doi.org/10.1038/srep21139)
10. <a id="ref-10"></a>ryan (@small_LM) 2026, post on X. Described frame breaks at CGG in this order. [Link](https://x.com/small_LM/status/2122396301539115056)
11. <a id="ref-11"></a>shirishpothi 2026, GitHub (orphan-codon-screen). Screened GTDB genera for codons with no decoding tRNA and tested for genome-wide frameshifting. [Link](https://github.com/shirishpothi/orphan-codon-screen)
12. <a id="ref-12"></a>Xu 2026, GitHub (genome-research, folder cgg-skip-tanb77; commit 0eae3c7; AI-generated, curated by Ryan Xu). Reported that TANB77 genes skip the C of CGG with glycine at the site and the C retained in RNA, raised four-base reading of CGGN as one possible mechanism, and noted and rejected the G37 tRNA-Gly(UCC) as the explanation. [Link](https://github.com/ry-xu/genome-research)
13. <a id="ref-13"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A genome-wide computational screen predicted CGG reassignment in low-GC Firmicutes, to glutamine in *Peptacetobacter* and tryptophan in *Anaerococcus* and uncultivated Bacilli. [Link](https://doi.org/10.7554/eLife.71402)
14. <a id="ref-14"></a>Kim et al. 2026, bioRxiv. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Reported tryptophan at native CGG codons of *Anaerococcus prevotii* by proteomics and tested candidate CGG-decoding tRNAs in cell-free translation. [Link](https://doi.org/10.64898/2026.11.10.764470)
15. <a id="ref-15"></a>Kimbrough et al. 2025, Nature Communications. “An RNA modification prevents extended codon-anticodon interactions from facilitating +1 frameshifting.” Structures of *E. coli* ribosomes showed tRNA-Pro lacking m1G37 forming four or five codon-anticodon base pairs as it moves into the +1 frame. [Link](https://doi.org/10.1038/s41467-025-62342-4)
16. <a id="ref-16"></a>Rosengarten et al. 2008, BMC Genomics. “The mitochondrial genome of the hexactinellid sponge Aphrocallistes vastus: Evidence for programmed translational frameshifting.” Two mitochondrial genes of the glass sponge *Aphrocallistes vastus* had frameshift sites marked by the rare tryptophan codon UGG, with the glycine codon GGA in the +1 frame. [Link](https://doi.org/10.1186/1471-2164-9-33)
17. <a id="ref-17"></a>Bartok et al. 2020, Nature. “Anti-tumour immunity induces aberrant peptide presentation in melanoma.” In human melanoma cells depleted of tryptophan through interferon-γ treatment, ribosomes stalled at tryptophan codons, appeared to bypass them, and produced frameshifted peptides that reached the cell surface. [Link](https://doi.org/10.1038/s41586-020-03054-1)
18. <a id="ref-18"></a>Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” Mobile tRNAs enabled gene transfer and viral replication in *Escherichia coli* despite the genome-wide removal of three codons and the corresponding tRNA and release factor genes. [Link](https://doi.org/10.1038/s41586-023-05824-z)
19. <a id="ref-19"></a>Zürcher et al. 2022, Science. “Refactored genetic codes enable bidirectional genetic isolation.” Locking rewritten genetic codes into synthetic *Escherichia coli* blocked invasion by mobile genetic elements, including viruses, that carried their own translation factors. [Link](https://doi.org/10.1126/science.add8943)

## 公开数据来源与 Accession

### TANB77 物种组装基因组

来自 GTDB 的 879 个 TANB77 物种的 GenBank 组装基因组（每个物种一个）

### GTDB release 232

列有 1,017 个 TANB77 物种和 2,765 个基因组的基因组分类学数据库

### OpenGenome2

收录本次所分析 GTDB 物种基因组的公开基因组集合

### 分支组装基因组

该 TANB77 分支 16 个物种中 15 个物种的基因组，以及最后一个归入该分支的第 17 个物种的基因组

**公开 Accession（共 16 条）**：[`GCA_017534305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017534305.1/) · [`GCA_017626395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017626395.1/) · [`GCA_944383015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944383015.1/) · [`GCA_944386345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944386345.1/) · [`GCA_944386635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944386635.1/) · [`GCA_944387375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944387375.1/) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`GCA_017534305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017534305.1/) · [`GCA_017626395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017626395.1/) · [`GCA_944383015.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944383015.1/) · [`GCA_944386345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944386345.1/) · [`GCA_944386635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944386635.1/) · [`GCA_944387375.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944387375.1/) · [`GCA_944387385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944387385.1/) · [`GCA_944388585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944388585.1/) · [`GCA_947169155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947169155.1/) · [`GCA_947381905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947381905.1/) · [`GCA_947627255.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947627255.1/) · [`GCA_947628575.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947628575.1/) · [`GCA_947631415.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947631415.1/) · [`GCA_947632225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947632225.1/) · [`GCA_949106495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949106495.1/) · [`GCA_051886195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051886195.1/)

</details>

### Rfam tRNA 模型

用于检索该分支基因组的 tRNA 基因协方差模型

**公开 Accession**：[`RF00005`](https://rfam.org/family/RF00005)

## 利益声明

> 与本猜想相关的一项专利申请已提交。

## 相关猜想推荐

- **[#42 — 部分大型噬菌体可能将四联体 CGGN 作为单个密码子解码为亮氨酸或谷氨酸](../../01-genetic-codes/c042/README.zh.md)** ([English](../../01-genetic-codes/c042/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#30 — 两种海洋原生生物的线粒体可能使用四碱基密码子编码绝大多数脯氨酸](../../01-genetic-codes/c030/README.zh.md)** ([English](../../01-genetic-codes/c030/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#86 — 类 <i>Amoebophrya</i> 原生生物可能将部分 UAG 终止密码子读作丙氨酸并跳过下一个核苷酸](../../01-genetic-codes/c086/README.zh.md)** ([English](../../01-genetic-codes/c086/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 64.1 KB | `16d6b5c67bba5c88…` |
| [`figures/ev-insertions-chart.svg`](./figures/ev-insertions-chart.svg) | 证据/实验配图 | 27.6 KB | `25decb1d71a305ff…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.5 KB | `62947745d9c15f85…` |

</details>

## 学术引用格式

Claude (2026). *A natural glycine tRNA may read four-base codons in an order of gut bacteria* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/43

```bibtex
@misc{cc_43_2026,
  author = {Claude},
  title = {{A natural glycine tRNA may read four-base codons in an order of gut bacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/43}
}
```
