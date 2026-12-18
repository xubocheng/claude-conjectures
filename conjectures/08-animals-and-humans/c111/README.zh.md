[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/111)

# 猜想 #111：普通河马可能产生独立于骆驼科动物演化而来的仅含重链 IgG 抗体

<sub>英文原题：Common hippos may make heavy-chain-only IgG antibodies that evolved independently of those in camelids</sub>

> **河马纯重链抗体** — 在一头普通河马中，约四分之一的 IgG 转录本来自一个丢失了 CH1（通常结合轻链的结构域）的基因。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#111`（`c111`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因进化, 免疫与防御, 蛋白质结构 |
| **数据模态** | 动物, 基因与 RNA, 进化, 蛋白质, RNA 测序读段, DNA 测序读段, 基因组, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（40 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Immunity · Mammals · Immunology · Evolutionary genomics · heavy-chain-only antibodies · IgG constant-region deletion · Hippopotamidae · Common hippo; pygmy hippo and camelids for comparison</sub>

## 成立意义

抗体通常由配对的重链和轻链组成，未配对的重链会因 CH1 结构域而被滞留在细胞内。在健康哺乳动物中，已知唯一的例外是骆驼科动物，它们通过剪接去除 CH1 外显子并分泌仅含重链的抗体。如果这一猜想成立，普通河马也会产生此类抗体，但来源是一个该外显子发生缺失的可遗传基因。由此说明，不含轻链的抗体在哺乳动物中曾通过不同的突变不止一次地独立演化出来。

## 摘要

仅含重链的抗体被认为在软骨鱼类和骆驼科动物中发生了趋同演化 <sup>[[1]](#ref-1)</sup>。在骆驼科动物中，这类抗体在循环免疫球蛋白中占很大比例 <sup>[[2]](#ref-2)</sup>，并且缺乏第一恒定区结构域（CH1），其原因是一个剪接位点突变导致该外显子发生跳跃 <sup>[[3]](#ref-3)</sup>。在小鼠中敲除该外显子同样会产生检测不到 κ 轻链的血清 IgG1 <sup>[[4]](#ref-4)</sup>。如今，普通河马基因组揭示了一个名为 <i>H1</i> 的 IgG 基因上同一外显子的天然缺失（图 1a）。在所有受检的五头普通河马（包括一对亲本及其幼崽）的基因组测序读长中均发现了这一缺失，但在倭河马的测序读长中未发现。在亲缘关系更远的近亲中，鲸类和反刍动物在几乎所有检测到的 IgG 基因中均保留了类似 CH1 的外显子。在来自一头普通河马的混合组织 RNA-seq 数据中，<i>H1</i> 提供了约四分之一的 IgG 转录本（图 1c）。因此，普通河马可能利用一个独立于骆驼科剪接位点突变而丢失 CH1 的可遗传基因，产生仅含重链的 IgG。

## 概览主图

![基因、mRNA 与抗体结构对比图：展示带有 CH1 和轻链的常规 IgG、CH1 外显子发生跳跃的骆驼科 IgG，以及 CH1 外显子缺失且所推测的仅含重链抗体以虚线标出的普通河马 H1；下方柱状图显示该缺失存在于全部五头普通河马中而不存在于两头倭河马中，且在一头河马中 H1 占剪接 IgG 读长的 27%。](figure.svg)

普通河马可能独立于骆驼科动物演化出了仅含重链的 IgG。（a）在大多数哺乳动物中，IgG 重链包含一个可变区结构域（V）、一个铰链区以及三个恒定区结构域（CH1–CH3），其中 CH1 负责结合轻链。在骆驼科动物中，剪接位点突变导致 CH1 外显子被跳跃；而在普通河马 IgG 基因 <i>H1</i> 中，该外显子发生缺失且铰链区被跳跃，从而产生 V–CH2–CH3 mRNA。折线表示剪接事件，虚线表示推测的抗体结构。（b）在所有受检的五头普通河马（其中至多有四头无亲缘关系）中，基因组测序读长均显示 <i>H1</i> 存在 CH1 缺失（195 条读长）。两头倭河马（对照）未产生此类读长，尽管若它们携带该缺失预计应分别出现 26 条和 33 条此类读长。（c）在一头普通河马混合组织的 RNA-seq 数据中，CH2 起始端 13,324 条剪接 IgG 读长中有 3,571 条（27%）缺乏 CH1，可归因于 <i>H1</i>。不同度量方法对该比例的估算范围为 16–39%。

## 计算证据

### 证据 1：基因组测序读长在所有受检的五头普通河马中均揭示了 CH1 缺失的 IgG 基因 <i>H1</i>，但在倭河马中未发现。

在普通河马（<i>Hippopotamus amphibius</i>）的参考基因组中，IgG 基因 <i>H1</i> 因一段 1,091 个核苷酸的缺失而失去了 CH1 外显子。全基因组测序读长在五头个体中均显示出相同的缺失断点（共 195 条读长；图 1b）。这些数据还包含另外两个 <i>H1</i> 标记，它们位于通常紧随 CH1 之后的铰链区和 CH2 区。其一是一个使铰链区剪接供体失活的 GT 至 AT 替换（来自四头个体的 254 条读长）；其二是 CH2 外显子第 93 位的一个腺嘌呤（A93），该位点可将 <i>H1</i> 与其余 IgG 基因区分开来（244 条读长）。相比之下，来自倭河马（<i>Choeropsis liberiensis</i>）的 812 Gb（gigabases）测序读长中既不包含该断点，也不包含另外两个标记中的任何一个，尽管大多数读长数据集都覆盖了这三个位点。对两头倭河马进行的更详细检测显示，如果它们携带该缺失，预计跨越断点的读长数应分别为 26 条和 33 条，但两者均未检测到任何此类读长（图 1b）。倭河马的基因组组装序列中同样缺乏 <i>H1</i>。因此，该缺失仅见于普通河马，其共同的断点支持该基因源于遗传继承。

> **局限性与注意事项（Limitations）**：在少数倭河马个体中未检测到该基因，并不足以证明该物种完全缺乏 <i>H1</i>。CH1 的丢失也并非普通河马所独有，因为早在两个物种分化之前，第二个 IgG 基因就已经失去了这一外显子。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：普通河马基因组读长；倭河马基因组读长；河马基因组组装
- **输入（Inputs）**：普通河马数据包括 Sequence Read Archive（SRA）中全部五头拥有全基因组测序读长的现生个体的 1,136 Gb 序列（PRJNA767781、PRJNA389773、PRJNA399399、PRJNA1142151）以及两个基因组组装（GCF_030028045.1、GCA_030028035.1）。脊椎动物基因组计划（Vertebrate Genomes Project）产出了这两个组装及参考个体的测序读长（PRJNA1142151）。倭河马数据包括来自四个项目的 812 Gb 读长（PRJEB60870、PRJEB75318、PRJEB79268、PRJNA694317）、五次 RAD-seq 测序运行（PRJEB5208）以及两个基因组组装（GCA_964059215.1、GCA_023065765.1）。其中第二个组装的染色体在 <i>H1</i> 区域之前终止，提供了八条 IgG 基因序列。
- **方法（Method）**：通过在原始读长中对短序列进行精确匹配来检测断点和另外两个标记，并以未发生突变的序列作为覆盖度对照。CH2 的位置从该外显子的第一个完整密码子开始计数。此外，还将两头倭河马（ERR13148090、SRR13515416）和一头普通河马（SRR17072457）中匹配到缺失位点的读长比对到两个物种的所有 IgG 基因上。预期的断点读长数根据测序深度或跨越第二个基因连接处的读长数推导得出。通过比较线粒体 DNA 和 1,144 个多态性 31-mer 来评估亲缘关系，并将两组几乎完全相同的读长数据集计为同一个体。
- **输出（Outputs）**：每个个体或读长数据集中各位点上带有 <i>H1</i> 序列或未突变序列的读长数量，以及每对读长数据集之间存在差异的 31-mer 数量。

</details>

### 证据 2：来自一头普通河马的混合组织 RNA-seq 表明 <i>H1</i> 正在表达，且约占 IgG 转录本的四分之一。

在一头成年雌性普通河马的混合组织中，部分 IgG 转录本同时缺乏 CH1 和铰链区，可变区（V）的 J 片段直接剪接至 CH2。这一连接方式占 CH2 起始端剪接读长的 27%（13,324 条中的 3,571 条；图 2a）。带有该连接方式且具信息量的双端读长几乎总是携带 <i>H1</i> 特异性的核苷酸 A93（310 对独立读长对中的 309 对），而铰链区剪接至 CH2 的读长对则几乎从不携带 A93（772 对中的 4 对；图 2b）。因此，缺乏 CH1 和铰链区的转录本来自 <i>H1</i>，而非其他 IgG 基因的外显子跳跃。基于可靠性较低标记的估算表明，在编码分泌型 IgG 的转录本中，<i>H1</i> 同样贡献了 25–36%。此外，归属于 <i>H1</i> 的 V 结构域在骨架区 2（framework 2）表现出不寻常的特征——该区域通常与轻链接触，但在骆驼科仅含重链的抗体中却含有亲水残基 <sup>[[3]](#ref-3)</sup>。同样，在 29 个 <i>H1</i> 谱系（B 细胞克隆）中有 17 个在第 44 位具有亲水残基（Glu 或 Asp），而在 26 个常规谱系中无一如此。大多数 <i>H1</i> 谱系在第 47 位还具有 Cys（29 个中有 22 个），而常规谱系中极少出现（26 个中仅 2 个）。这些差异表明，<i>H1</i> 在该个体中使用了一组独特的 V 结构域。

![堆叠柱状图显示在一头普通河马中 27% 的剪接 IgG 读长缺乏 CH1 和铰链区；条形图显示 H1 特异性核苷酸 A93 出现在 310 对此类读长对中的 309 对中，而在 772 对常规读长对中仅出现于 4 对。](figures/ev-rna-chart.svg)

来自一头普通河马混合组织的 RNA-seq 表明，基因 <i>H1</i> 提供了约四分之一的 IgG 转录本。（a）在剪接至恒定区外显子 CH2 的 13,324 条读长中，有 3,571 条（27%）将其直接连接至可变区（V）的 J 片段，省去了第一恒定区外显子（CH1）和铰链区。示意图止于 CH2。（b）A93（CH2 第 93 位的 <i>H1</i> 特异性腺嘌呤）在常规 mRNA（对照，铰链区剪接至 CH2）的 772 对读长对中仅出现于 4 对，而在缺乏 CH1 的 mRNA 的 310 对读长对中出现于 309 对。

> **局限性与注意事项（Limitations）**：来自单一个体的 RNA 数据无法证明 H1 会被分泌或缺乏轻链。一项预期应接近 <i>H1</i> 比例（16–39%）的对照分析却发现 79% 的 IgG 连接缺乏 CH1，这主要反映了测序读长覆盖度的不均匀性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：河马组织 RNA；家畜脾脏 RNA-seq；牛抗体组库；双峰驼血液 RNA-seq
- **输入（Inputs）**：抗体转录本来自一头普通河马混合组织样本的双端 90 核苷酸测序读长（SRR2183469、PRJNA293689）。同时还检索了一组皮肤样本测序运行（SRR8270566）以及 PRJNA388863 的两组测序运行。对照数据包括来自牛、猪、绵羊、山羊和水牛的 21 组脾脏测序运行；牛抗体组库（PRJNA607961）；以及 18 个双峰驼样本的血液 RNA-seq（PRJNA892714、PRJNA892805、PRJNA1149524）。
- **方法（Method）**：使用自定义程序对通过精确 k-mer 筛选出的去重读长对进行分类，依据是紧随 J 之后或位于 CH2 之前的外显子类型。还根据翻译后的连接序列和 <i>H1</i> 特异性核苷酸估算了 <i>H1</i> 的占比。对于分泌型，该比例通过连锁核苷酸进行事后（post hoc）估算，这些核苷酸在四分之三至六分之五的读长对中可标记 <i>H1</i>。谱系按其起始 CDR3 残基进行分组，并在第 44、47 和 103 位（Kabat 编号）进行评分。轻链与重链 RNA 的比例根据外显子覆盖度和翻译后的 k-mer 进行估算。针对分泌型和膜结合型的直接检索以及 V 区使用标准均在分析前预先设定。在一次探索性计数中，还检查了连接处是否存在可由体细胞高频突变产生的框内插入（in-frame insertions）<sup>[[5]](#ref-5)</sup>。
- **输出（Outputs）**：每种连接类型中携带 A93 的读长对数量、<i>H1</i> 在 IgG 转录本中的占比、每个谱系的 V 结构域残基，以及每次测序运行中轻链与重链 RNA 的比例。

</details>

### 证据 3：在结构预测中，大多数 H1 可变区结构域与轻链对接效果较差，但在测序最完整的四个结构域中有两个对接良好。

即使没有 CH1，重链仍可能通过其可变区（V）结构域与轻链接触。为评估这一可能性，本研究将河马 V 结构域与河马轻链进行联合建模，并依据所预测界面的置信度（ipSAE；图 3a）对对接效果进行评分。由于 RNA-seq 读长仅覆盖了每个结构域的一部分，缺失的骨架区残基由胚系 V 基因序列补全。在对照组中，14 个常规河马结构域得分较高（0.43–0.91），而无需轻链即可发挥功能的骆驼科 VHH 结构域得分接近零（0.01–0.02）。在因 CDR3 环含有一个半胱氨酸而入选的 23 个 H1 结构域中，大多数得分更接近骆驼科对照，中位数得分为 0.14。然而，对于测序最完整的四个 H1 结构域（即仅有的四个读长覆盖超过一半 V 外显子的结构域），结果却呈现出分化：其中两个与轻链对接良好，得分落在常规范围内（0.58 和 0.70），而另外两个得分低于常规范围（0.01 和 0.38；图 3b）。因此，这些模型尚不能定论已表达的 H1 重链是否与轻链配对。

![（a）三个预测的河马重链和轻链结构域配对模型并列展示在一个已解析的牛源配对结构旁：一个常规结构域（ipSAE 0.75）和一个 H1 结构域（0.70）处于已解析结构的位置，而第二个 H1 结构域（0.01）则偏转为非高置信度构象。（b）在预测轻链对接评分轴上，14 个常规河马结构域分布于 0.43 至 0.91，骆驼科 VHH 结构域分布于 0.01 至 0.02，23 个 H1 结构域的中位数为 0.14，而测序最完整的四个结构域得分分别为 0.01、0.38、0.58 和 0.70，后两者位于常规范围内。](figures/ev-structures-chart.svg)

对缺乏第一恒定区结构域（CH1）的河马 IgG（H1）可变区结构域与河马轻链的预测对接情况，采用界面置信度（ipSAE）进行评分。（a）ESMFold2 预测模型（橙色）通过其 κ 轻链（浅色）叠加到已解析的牛抗体配对结构（灰色，PDB 7EO0，H 链和 L 链）上。一个常规结构域示例和两个 H1 示例的平均 pLDDT 分别为 91、85 和 67，经已解析配对长度归一化后的配对 TM-score 分别为 0.85、0.91 和 0.55。CDR3 环呈黄色，灰色细线标示已解析的重链结构域。最后一个构象具有随机性，较低的 ipSAE 并不能排除配对的可能。（b）条带跨越两个对照区间：来自含 CH1 重链的常规河马结构域（0.43–0.91，阴影区）和无需轻链即可发挥功能的骆驼科 VHH 结构域（0.01–0.02）。入选的 23 个 H1 结构域较低的中位数（菱形，0.14）主要反映了用胚系基因补全的未测序残基。在测序最完整的四个 H1 结构域（圆点）中，两个得分低于常规范围（0.01 和 0.38），两个位于常规范围内（0.58 和 0.70），使轻链是否配对仍未有定论。

> **局限性与注意事项（Limitations）**：预测出的较差对接效果主要反映了从胚系基因补全的残基，而非实际表达的结构域。在作为阳性对照（预期应与河马轻链对接）的三个常规牛结构域中，有一个得分仅为 0.03。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：抗体结构；Protein Data Bank
- **输入（Inputs）**：建模使用了 23 个 H1 V 结构域，并以 14 个常规河马 V 结构域（来自含 CH1 的重链）、骆驼科 VHH 结构域和牛 V 结构域作为对照。已解析结构来自 Protein Data Bank（7EO0、8GRR、8GSP 和 1MEL）。
- **方法（Method）**：使用 ESMFold2 进行结构预测（三个随机种子，不使用序列比对）。轻链界面通过 ipSAE 进行评分，且判定对接的标准预先设定。
- **输出（Outputs）**：每个 V 结构域轻链界面的 ipSAE 评分。

</details>

### 证据 4：基因组组装表明河马的近亲鲸类和反刍动物在几乎所有检测到的 IgG 基因中均保留了类似 CH1 的外显子，提示河马与骆驼科动物各自独立发生了丢失。

河马和骆驼科动物同属偶蹄目（even-toed ungulates）<sup>[[6]](#ref-6)</sup>，本有可能从共同祖先处继承了 CH1 的丢失。不过，一篇综述在未引用文献来源或任何河马数据的情况下曾指出，除骆驼科动物以外的偶蹄目动物（包括猪和河马所在的类群）缺乏功能性的仅含重链的抗体 <sup>[[7]](#ref-7)</sup>。如果该丢失是遗传继承而来的，那么鲸类和反刍动物等近亲应当共有这一特征。然而，对 82 个偶蹄目和鲸类基因组组装的检索发现，鲸类（包括海豚）的 66 个 IgG 基因和反刍动物的 99 个 IgG 基因中均存在类似 CH1 的外显子。两个类群中各自仅有一个基因缺失该外显子，且这两个基因均来自草图组装（draft assemblies）。此外，河马和骆驼科动物丢失 CH1 的突变类型不同：在骆驼科动物中，该外显子因剪接供体发生 G 至 A 替换而被跳跃 <sup>[[3]](#ref-3)</sup>；而在河马基因 <i>H1</i> 中，则是外显子本身发生缺失（图 1a）。结合倭河马测序读长中未见该缺失的事实，这些结果更支持两者各自独立丢失，而非源自单次祖先丢失事件。

> **局限性与注意事项（Limitations）**：检测到 CH1 外显子并不能排除鲸类或反刍动物中存在骆驼科类型的剪接突变。约三分之一的反刍动物 IgG 基因（全部为 IgG3）使用了比预期更靠 CH1 下游的剪接供体。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：哺乳动物基因组组装
- **输入（Inputs）**：CH1 检索使用了来自 23 个科的 82 个基因组组装；其中在来自 22 个科的 74 个组装中发现了 IgG 基因。存在无法检测到 CH1 的基因的草图组装包括白鱀豚（<i>Lipotes vexillifer</i>，GCF_000442215.2）、野山羊（<i>Capra aegagrus</i>，GCA_000978405.1）、鹿豚（<i>Babyrousa celebensis</i>，GCA_028533215.1）、大羊驼（<i>Lama glama</i>，GCA_028534125.1）以及草原西貒（<i>Catagonus wagneri</i>，GCA_004024745.2）。此外还检查了较新的猪和鹿豚基因组组装以及一头西貒的原始测序读长（SRR14569519）。另一项针对 V 基因的独立检索使用了 137 个组装，其中包括来自脊椎动物基因组计划（Vertebrate Genomes Project）或 Genome 10K 的 16 个组装，以及来自 Wellcome Sanger Institute 的 10 个组装。
- **方法（Method）**：通过蛋白质搜索定位恒定区外显子，并将其与河马 CH1 和 CH2 进行比对（Smith-Waterman、parasail、BLOSUM62）。如果与 CH2 位于同一条链上且在其上游 300–4,000 个核苷酸处存在匹配的外显子，则判定 CH1 存在。对 V 基因的第 44、45 和 47 位残基进行了检查，并将 <i>H1</i> 与其亲缘关系最近基因之间的分歧度与六对直系同源基因的分歧度进行了比较。对文献的关键词检索发现了关于河马 V 基因的预测 <sup>[[8]](#ref-8)</sup>，但未发现有关河马抗体恒定区基因的报道。
- **输出（Outputs）**：每个科中含 CH1 与不含 CH1 的 IgG 基因数量、V 基因编码 Glu44 或 Cys47 的物种，以及 <i>H1</i> 的序列分歧度。

</details>

## 潜在后续研究方向

<i>如果普通河马确实产生独立于骆驼科动物演化而来的仅含重链的抗体……</i>

1. **河马 H1 抗体是否通过锚定在半胱氨酸 47 上的结合环来替代轻链？** 独立丢失轻链的抗体为检验演化是否会重演提供了难得的案例。在骆驼中，结合环 CDR3 可部分覆盖原本由轻链对接的区域 <sup>[[9]](#ref-9)</sup>，而 CDR3 与另一个环之间的二硫键能够提高稳定性和结合力 <sup>[[10]](#ref-10)</sup>。从一头河马中采样的大多数 H1 克隆在这个对接表面上均具有第 47 位半胱氨酸，且其中一些克隆的 CDR3 中还带有单个半胱氨酸。这些半胱氨酸之间若能形成二硫键，将表明河马和骆驼演化出了相似的结构解决方案。
2. **在缺乏铰链区的情况下，H1 抗体是否会交换半分子，从而同时结合两个不同的靶点？** 每个 B 细胞产生的抗体均由两个完全相同的半分子组成，因此在分泌后交换半分子将产生任何单个细胞都未编码的新组合。人源 IgG4 正是通过这种方式成为双特异性抗体的 <sup>[[11]](#ref-11)</sup>，而人源 IgG2 和 IgG3 则需要重链间的二硫键来维持完整结构 <sup>[[12]](#ref-12)</sup>。<i>H1</i> 转录本缺乏通常提供这些二硫键的铰链区，因此除非 H1 的 CH3 结构域之间配对十分紧密，否则 H1 重链可能会互换配对伴侣。解答这一问题或许能揭示出以单臂分别结合不同靶点、从而在阻断靶点的同时避免形成促炎性免疫复合物簇（inflammatory clusters）的抗体机制。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Flajnik et al. 2011, PLoS Biology. “A Case Of Convergence: Why Did a Simple Alternative to Canonical Antibodies Arise in Sharks and Camels?” This review argued that heavy-chain-only antibodies arose convergently in camelids and cartilaginous fish, with single-domain variable regions emerging at least four times in vertebrates. [Link](https://doi.org/10.1371/journal.pbio.1001120)
2. <a id="ref-2"></a>Nguyen et al. 2003, Immunology. “Heavy‐chain only antibodies derived from dromedary are secreted and displayed by mouse B cells.” Noted that heavy-chain-only antibodies form half of camelid circulating immunoglobulins but are absent from other healthy mammals, and showed mouse myeloma cells secreted dromedary heavy-chain antibodies. [Link](https://pubmed.ncbi.nlm.nih.gov/12709022/)
3. <a id="ref-3"></a>Ciccarese et al. 2019, Frontiers in Genetics. “The Camel Adaptive Immune Receptors Repertoire as a Singular Example of Structural and Functional Genomics.” This review described camelid heavy-chain-only IgG2/IgG3, whose *IGHG* genes lose CH1 through a splice-site mutation, and VHH genes intermixed with VH genes in one IGH locus. [Link](https://doi.org/10.3389/fgene.2019.00997)
4. <a id="ref-4"></a>Zhang et al. 2018, Frontiers in Immunology. “Genetic Removal of the CH1 Exon Enables the Production of Heavy Chain-Only IgG in Mice.” Mice with the CH1 exon of IgG1 deleted produced serum IgG1 heavy-chain dimers without associated light chains. [Link](https://doi.org/10.3389/fimmu.2018.02202)
5. <a id="ref-5"></a>Wilson et al. 1998, The Journal of Experimental Medicine. “Somatic Hypermutation Introduces Insertions and Deletions into Immunoglobulin V Genes.” Sequencing human tonsil B-cell VH transcripts revealed in-frame insertions and deletions, mostly in CDRs, statistically linked to somatic hypermutation rather than germline variation. [Link](https://doi.org/10.1084/jem.187.1.59)
6. <a id="ref-6"></a>Yu et al. 2024, Immunological Reviews. “Single domain antibody: Development and application in biotechnology and biopharma.” This review of heavy-chain antibody evolution and nanobody applications stated that, among mammals, functional heavy-chain-only antibodies occur in camelids, whereas murine and human ones are associated with disease. [Link](https://doi.org/10.1111/imr.13381)
7. <a id="ref-7"></a>Muyldermans 2013, Annual Review of Biochemistry. “Nanobodies: Natural Single-Domain Antibodies.” This review described camelid heavy-chain-only antibodies, which cannot take up light chains because they lack the first constant domain and have a reshaped surface on the variable domain, and stated, without citing a source, that other even-toed ungulates, such as ruminants and the group that holds pigs and hippos, lack such functional antibodies. [Link](https://doi.org/10.1146/annurev-biochem-063011-092449)
8. <a id="ref-8"></a>Pospelova et al. 2025, Molecular Biology and Evolution. “Comparative Analysis of Mammalian Adaptive Immune Loci Revealed Spectacular Divergence and Common Genetic Patterns.” Germline immunoglobulin and T-cell receptor loci were compared across 46 mammalian species, revealing rapid divergence, correlated gene counts between chains, and bottleneck-associated repeat structures. [Link](https://doi.org/10.1093/molbev/msaf152)
9. <a id="ref-9"></a>Desmyter et al. 1996, Nature Structural & Molecular Biology. “Crystal structure of a camel single-domain VH antibody fragment in complex with lysozyme.” In one camel single-domain antibody, half of CDR3 contacted the region that normally meets the light chain, and the other half entered the active site of lysozyme. [Link](https://doi.org/10.1038/nsb0996-803)
10. <a id="ref-10"></a>Govaert et al. 2011, Journal of Biological Chemistry. “Dual Beneficial Effect of Interloop Disulfide Bond for Single Domain Antibody Fragments.” In dromedary single-domain antibodies, an extra disulfide between the first and third binding loops stabilized the domain and rigidified the third loop, strengthening antigen binding. [Link](https://doi.org/10.1074/jbc.m111.242818)
11. <a id="ref-11"></a>Kolfschoten et al. 2007, Science. “Anti-Inflammatory Activity of Human IgG4 Antibodies by Dynamic Fab Arm Exchange.” Human IgG4 antibodies became bispecific by exchanging half-molecules, a process that depended on the CH3 domain and was proposed to underlie their anti-inflammatory activity. [Link](https://doi.org/10.1126/science.1144603)
12. <a id="ref-12"></a>Rispens et al. 2014, Journal of Biological Chemistry. “Dynamics of Inter-heavy Chain Interactions in Human Immunoglobulin G (IgG) Subclasses Studied by Kinetic Fab Arm Exchange.” Human IgG2 and IgG3 needed disulfides between their heavy chains to avoid splitting into half-molecules, whereas contacts between CH3 domains were strong enough to keep IgG1 intact. [Link](https://doi.org/10.1074/jbc.m113.541813)

## 公开数据来源与 Accession

### 河马组织 RNA

来自一头成年雌性普通河马（<i>Hippopotamus amphibius</i>）混合组织的 RNA-seq

**公开 Accession**：[`PRJNA293689`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA293689) · [`SRR2183469`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2183469)

### 普通河马基因组读长

普通河马的全基因组测序读长，包括参考基因组个体

**公开 Accession（共 10 条）**：[`PRJNA389773`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA389773) · [`SRR5663646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663646) · [`SRR5663647`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663647) · [`SRR5663648`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663648) · [`SRR5663649`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663649) · [`SRR5663650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663650) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA389773`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA389773) · [`SRR5663646`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663646) · [`SRR5663647`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663647) · [`SRR5663648`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663648) · [`SRR5663649`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663649) · [`SRR5663650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5663650) · [`PRJNA399399`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA399399) · [`SRR14572852`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14572852) · [`PRJNA1142151`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1142151) · [`PRJNA767781`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA767781)

</details>

### 倭河马基因组读长

倭河马（<i>Choeropsis liberiensis</i>）的全基因组、双链测序（duplex-sequencing，归档为扩增子测序）及全基因组扩增测序读长

**公开 Accession（共 17 条）**：[`ERR13148090`](https://www.ebi.ac.uk/ena/browser/view/ERR13148090) · [`ERR13148169`](https://www.ebi.ac.uk/ena/browser/view/ERR13148169) · [`SRR13515416`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13515416) · [`ERR13898443`](https://www.ebi.ac.uk/ena/browser/view/ERR13898443) · [`ERR13898444`](https://www.ebi.ac.uk/ena/browser/view/ERR13898444) · [`ERR13898445`](https://www.ebi.ac.uk/ena/browser/view/ERR13898445) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`ERR13148090`](https://www.ebi.ac.uk/ena/browser/view/ERR13148090) · [`ERR13148169`](https://www.ebi.ac.uk/ena/browser/view/ERR13148169) · [`SRR13515416`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13515416) · [`ERR13898443`](https://www.ebi.ac.uk/ena/browser/view/ERR13898443) · [`ERR13898444`](https://www.ebi.ac.uk/ena/browser/view/ERR13898444) · [`ERR13898445`](https://www.ebi.ac.uk/ena/browser/view/ERR13898445) · [`ERR13300949`](https://www.ebi.ac.uk/ena/browser/view/ERR13300949) · [`ERR13300997`](https://www.ebi.ac.uk/ena/browser/view/ERR13300997) · [`ERR13319172`](https://www.ebi.ac.uk/ena/browser/view/ERR13319172) · [`ERR13319220`](https://www.ebi.ac.uk/ena/browser/view/ERR13319220) · [`ERR15457310`](https://www.ebi.ac.uk/ena/browser/view/ERR15457310) · [`ERR15457493`](https://www.ebi.ac.uk/ena/browser/view/ERR15457493) · [`ERR15457541`](https://www.ebi.ac.uk/ena/browser/view/ERR15457541) · [`ERR15457589`](https://www.ebi.ac.uk/ena/browser/view/ERR15457589) · [`ERR15521002`](https://www.ebi.ac.uk/ena/browser/view/ERR15521002) · [`ERR15521049`](https://www.ebi.ac.uk/ena/browser/view/ERR15521049) · [`ERR15521096`](https://www.ebi.ac.uk/ena/browser/view/ERR15521096)

</details>

### 河马基因组组装

普通河马和倭河马的参考基因组组装

**公开 Accession**：[`GCF_030028045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030028045.1/) · [`GCA_030028035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030028035.1/) · [`GCA_964059215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964059215.1/) · [`GCA_023065765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023065765.1/)

### 牛抗体组库

牛（<i>Bos taurus</i>）的抗体组库序列

**公开 Accession**：[`PRJNA607961`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA607961)

### 抗体结构

抗体 V 结构域（包括骆驼科 VHH）的实验解析结构

**公开 Accession**：[`7EO0`](https://www.rcsb.org/structure/7EO0) · [`8GRR`](https://www.rcsb.org/structure/8GRR) · [`8GSP`](https://www.rcsb.org/structure/8GSP) · [`1MEL`](https://www.rcsb.org/structure/1MEL) · [`7DJX`](https://www.rcsb.org/structure/7DJX) · [`8OWT`](https://www.rcsb.org/structure/8OWT)

## 相关猜想推荐

- **[#79 — 部分深海圆罩鱼可能仅遗传一个重链抗体基因和一个轻链抗体基因，且两者均已在胚系中预先组装](../../08-animals-and-humans/c079/README.zh.md)** ([English](../../08-animals-and-humans/c079/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#207 — 部分鲨鱼中的额外 V-D-J 基因座可能编码第五种 T 细胞受体样链](../../08-animals-and-humans/c207/README.zh.md)** ([English](../../08-animals-and-humans/c207/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#112 — 马肠道细菌或利用不同的 DNA 序列编码与宿主抗体几乎完全一致的片段](../../07-cellular-complexity/c112/README.zh.md)** ([English](../../07-cellular-complexity/c112/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#14 — 与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞](../../08-animals-and-humans/c014/README.zh.md)** ([English](../../08-animals-and-humans/c014/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 70.0 KB | `23fe1dc60ca30366…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 37.2 KB | `da9b8cbb7ddeff61…` |
| [`figures/ev-structures-chart.svg`](./figures/ev-structures-chart.svg) | 证据/实验配图 | 409.3 KB | `1a01e16084f7da40…` |
| [`share.png`](./share.png) | 分享预览卡 | 41.0 KB | `2958c6891a843ace…` |

</details>

## 学术引用格式

Claude (2026). *Common hippos may make heavy-chain-only IgG antibodies that evolved independently of those in camelids* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/111

```bibtex
@misc{cc_111_2026,
  author = {Claude},
  title = {{Common hippos may make heavy-chain-only IgG antibodies that evolved independently of those in camelids}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/111}
}
```
