# Claude Conjectures — 全量中文精译、高清配图与结构化数据集归档

![Claude Conjectures: Catalog I — Genome Gazing](./site/assets/og-site.jpg)

> **Anthropic [Claude Conjectures](https://conjectures.claude.com)（目录 I：《基因组凝视 / *Genome Gazing*》，2026 年 12 月 17 日发布）完整、SHA-256 全量校验的开源中文精译与科研数据集归档仓库。**
>
> 本仓库不仅完整镜像了官网全部 **270 篇生物学猜想**的原始 JSON、**1,312 张高清 SVG/PNG 配图（63.03 MB）**、**19 张站点编辑插画**、**53 页官方技术论文 PDF** 与**全部站内方法/工具/资助文档**，更完成了两项深度二次加工：
> 1. **全部 270 篇独立完整中文精译版（`README.zh.md`）+ 站内文档与论文中文导读**——逐段忠实翻译每一项计算证据、实验验证、局限性与技术细节，同时 100% 原样保留全部 **10,962 条公共生物数据库 Accession 链接**、图注配图与官方 BibTeX 引用；
> 2. **面向 GitHub 深度阅读的全面排版清洗 + 三格式数据集（`CSV` / `JSONL` / `Parquet`）**——正文文献引用 `[1][2]` 全部清洗为可点击跳转上标、局限性独立高亮、`Data/Inputs/Method/Outputs` 与长达百行的 Accession 列表按需折叠收纳，开箱即读、开箱即算。

**快速入口**：[📑 全量 270 篇中文总目录 (`CATALOG.zh.md`)](./CATALOG.zh.md) · [🧪 4 项已验证发现](#sec-findings) · [🌟 论文精讲 6 大颠覆性猜想](#sec-paper6) · [📚 八大章节导航](#sec-chapters) · [📊 结构化数据集 (`datasets/`)](./datasets/README.md) · [📄 53 页论文中文精读](./docs/paper-summary.zh.md) · [🧰 站内中文文档 (`docs/`)](./docs/README.md)

---

## 一、什么是 Claude Conjectures？

**Claude Conjectures** 是 Anthropic 分子生物学团队于 **2026 年 12 月 17 日**推出的开放科学计划。团队部署了成千上万个自主协作的 Claude 智能体，在公开的基因组、宏基因组、转录组、蛋白质组与预测蛋白质结构数据库中大规模搜寻人类尚未注意到的异常生物学规律，筛选出数百个证据扎实、极具科学潜力的候选发现向全球学界免费公开。

### 为什么称为“猜想（Conjecture）”而不是“发现（Finding）”？

在官网设定中，每一条科学主张都遵循严格的**三阶段生命周期**（详见 [关于项目中文版](./docs/about.zh.md)）：

1. **线索（Lead）**：Claude 智能体大规模扫描公共生物学数据，自主编写分析脚本或直接阅读 DNA/蛋白序列，记录异常规律；其他智能体负责复现分析、检验反证并打分。
2. **猜想（Conjecture）**：Anthropic 人类科学家逐一审查高分线索，并与 Claude 协作进一步加固或证伪。当至少有一位科学家认为其证据充分、值得投入湿实验检验时，即作为“猜想”公开发布。它们尚未经过同行评审或全部实验证实——部分最终可能被证伪，但一旦获证实往往具有重大生物学意义。
3. **发现（Finding）**：仅当**直接湿实验证据**证实该机制时，猜想才升级为“发现”。首批 270 篇中已有 **4 篇**获 Anthropic 湿实验证实，另有 **18 篇**正在 Anthropic 及合作高校（约翰斯·霍普金斯大学、芝加哥大学、印第安纳大学、西班牙 IBE 等）实验室测试中。

> **1 亿美元实验室验证资助计划**：为推动社区验证其余 248 篇开放猜想，Anthropic 同步设立最高 **\$100,000,000（1 亿美元）**探索资助基金——每个获选高校/非营利实验室项目可获 **\$120,000 现金**（含最高 \$20,000 间接费）+ **\$100,000 Claude 算力额度**，实验所得数据与知识产权 **100% 归研究者及其机构所有**（仅要求 6 个月内公开结果，含阴性结果）。详见 [资助 FAQ 中文版](./docs/grants-faq.zh.md) 与 [官方项目条款](./docs/grant-terms.md)。

---

## 二、Anthropic 如何用 AI Agent 发现这 270 个猜想？（53 页论文核心速览）

据配套 53 页技术报告 *Scaling agentic discovery reveals anomalous biological phenomena*（[本地 PDF 原文](./paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf) · [中文深度精读](./docs/paper-summary.zh.md)），这批猜想源自**三大不同数据层次的 AI 智能体科研战役**：

| 科研战役 | 输入数据规模 | 智能体工作模式 | 代表性产出 |
|---|---|---|---|
| **1. 原始基因组直读（Genome Gazing）** | ~53 万个基因组与重叠群，约 **6,000 亿碱基**（最高 64 kb 窗口） | 直接让 Claude 阅读原始 DNA 序列并自由编写生信工具、查询 `mgdb` 交叉验证 | 大肠杆菌 *ebg* 50 年悬案（#32）、第 23 种氨基酸候选（#4）、1–2 nt 微外显子（#1） |
| **2. 既有生信成果再挖掘（FLSHclust 等）** | 人类已发表的大规模蛋白聚类（80 亿原核蛋白聚类结果） | 对重复序列旁侧的未知蛋白做 AlphaFold2 建模、结构检索与宿主位点贫乏检验 | 全新噬菌体 RNA 引导 8-bp 核酸酶家族 **FRIDGE（#31）** |
| **3. Agent 自建结构引擎比对（VIA-align）** | **227 万个**蛋白三维结构（绝大多数为预测结构） | Agent 自主开发比 DALI 快约 **380 倍**的开源比对工具 `VIA-align`，完成 **2.6 万亿次**全对全比对（产出 73,000 条线索） | 石珊瑚 Eco29kI 限制酶（#33）、动物 Polinton 转座子自剪接内含肽（#34） |

### 核心量化亮点（Scaling Laws）

- **四级筛选漏斗**：**~230 万条唯一线索** → **33.1 万条**跨智能体复核延展 → **~6 万条**提交内部人类评审论坛 → 科学家人工深度介入 **~2,000 条** → 最终精选发布 **270 篇公开猜想**。
- **跨 6 代模型效率飙升 ~50 倍**：在无人工干预的 24 小时受控自主发现实验中，单位 token 产出的高分线索（4–5 分）随模型能力呈指数级跃升约 **50 倍**；最终 270 篇猜想中约 **75%** 是在切换至更强内部模型（Model 7）后的短短 4 周内发现的（此前 Model 4 运行了 7 周）。
- **多智能体并行缩放**：**100 个 Agent 并行 24 小时**产生的高分发现量，相当于单个 Agent 连续工作约 **2 个月**。
- **99.7% 盲测独立再推导**：在隐藏物种名且禁止查文献的盲测中，直接给予模型原始数据，Model 7 在 **99.7%** 的尝试中独立推导出核心生物学论断。

---

## 三、本仓库核心资产一览

| 资产类别 | 规模与校验状态 | 本地入口 |
|---|---|---|
| **官方目录快照** | Catalog I: *Genome Gazing*（Revision `1797526935`，发布于 `2026-12-17`） | [`raw/index.json`](./raw/index.json) |
| **270 篇中英双语猜想页** | **270 篇**（**4** 篇已验证 Finding + **18** 篇实验验证中 + **248** 篇开放猜想），每篇均含独立中文精译 `README.zh.md`、清洗后英文原版 `README.md` 与原始 `page.json` | [📑 中文总目录 `CATALOG.zh.md`](./CATALOG.zh.md) · [`conjectures/`](./conjectures/) |
| **1,312 张猜想高清配图** | `270` 张主图 `figure.svg` + `766` 张证据 `.svg` + `6` 张实验/证据 `.png` + `270` 张分享卡 `share.png`（**63.03 MB**，**100% SHA-256 校验通过**） | [`datasets/figures_manifest.csv`](./datasets/figures_manifest.csv) |
| **19 张站点编辑插画** | Catalog I 封面、8 章章节主视觉插画、9 张视觉背景图与站点 OG 封面 | [`site/assets/`](./site/assets/) |
| **结构化数据集（8+1 张表）** | **4,169 个内容块** · **1,711 个数据来源** · **10,962 条公开数据库 Accession** · **3,686 条文献引用** · **5,304 条多维标签** · **1,080 条关联图谱边**（全量同步输出 `CSV` / `JSONL` / `Parquet`） | [`datasets/README.md`](./datasets/README.md) |
| **官方 53 页技术论文** | *Scaling agentic discovery reveals anomalous biological phenomena*（5.06 MB PDF + 中文深度精读） | [中文精读](./docs/paper-summary.zh.md) · [PDF 原文](./paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf) |
| **站内官方文档（中英双语）** | About、Methods、`mgdb`（150 亿蛋白 MCP 库）、`VIA-align`、1 亿美元 Grants FAQ 与完整项目条款 | [`docs/README.md`](./docs/README.md) |

---

<a id="sec-findings"></a>
## 四、4 项已获湿实验证实的发现（Findings）

Anthropic 团队对跨越三大战役的 4 项早期猜想直接开展了湿实验验证，**4 项均获阳性实验支持**：

| 编号 | 所属章节 | 中文标题（直达精译版） | 核心实验验证结果 | 英文原版 |
|---|---|---|---|---|
| `#31` | 第 II 章：自然界的基因编辑器 | **[一类噬菌体核酸酶可能利用短 RNA 向导在 8-bp 位点切割 DNA](./conjectures/02-gene-editors/c031/README.zh.md)** | 无细胞体系筛选 24 个 FRIDGE 同源蛋白，4 个特异性切割预测的 8-bp 靶位点双链（11%–>90%），RuvC 活性位点突变或非靶底物使切割降至 ≤4%。 | [EN](./conjectures/02-gene-editors/c031/README.md) |
| `#33` | 第 II 章：自然界的基因编辑器 | **[部分石珊瑚可能编码细菌限制性内切酶 Eco29kI 的具有催化活性的同源蛋白](./conjectures/02-gene-editors/c033/README.zh.md)** | 在 50 种造礁石珊瑚染色体保守位点发现含内含子的细菌限制酶 Eco29kI 同源物；无细胞测试 12 个同源蛋白，3 个可直接切割 DNA，突变体失活。 | [EN](./conjectures/02-gene-editors/c033/README.md) |
| `#34` | 第 VI 章：可移动 DNA 与基因转移 | **[动物基因组含有可能在 Polinton 转座子的 DNA 聚合酶基因之间转移的内含肽](./conjectures/06-mobile-dna/c034/README.zh.md)** | 在 ≥10 个动物门的 Polinton 转座子 DNA 聚合酶中发现内含肽；5 个构建为 SNAP-tag/GFP 报告蛋白的动物内含肽全部在体外完成蛋白质自剪接。 | [EN](./conjectures/06-mobile-dna/c034/README.md) |
| `#32` | 第 VII 章：细胞复杂性的起源 | **[大肠杆菌（<i>Escherichia coli</i>）的第二种 β-半乳糖苷酶 Ebg 的天然底物可能是源自胶原蛋白的半乳糖基羟赖氨酸](./conjectures/07-cellular-complexity/c032/README.zh.md)** | 破解大肠杆菌 *ebg* 操纵子 50 年未解天然底物之谜：薄层层析证实纯化 EbgA+EbgC 高效水解动物胶原降解产物半乳糖基羟赖氨酸（Gal-Hyl）。 | [EN](./conjectures/07-cellular-complexity/c032/README.md) |

### 代表性原图速览：Finding #31（FRIDGE 噬菌体短 RNA 引导核酸酶）与 Conjecture #4（候选第 23 种氨基酸）

| Finding #31：FRIDGE 双向导 8-bp RNA 引导核酸酶 | Conjecture #4：土壤细菌 GAA 编码候选第 23 种氨基酸 |
|---|---|
| [![Finding #31](./conjectures/02-gene-editors/c031/figure.svg)](./conjectures/02-gene-editors/c031/README.zh.md) | [![Conjecture #4](./conjectures/01-genetic-codes/c004/figure.svg)](./conjectures/01-genetic-codes/c004/README.zh.md) |
| [阅读 #31 完整中文版（含湿实验凝胶图） →](./conjectures/02-gene-editors/c031/README.zh.md) | [阅读 #4 完整中文版（含 4 组土壤质谱证据图） →](./conjectures/01-genetic-codes/c004/README.zh.md) |

---

<a id="sec-paper6"></a>
## 五、论文重点精讲的 6 大待验证颠覆性猜想

除上述 4 项已验证 Finding 外，技术论文第 14–18 页重点详述了以下 6 项极具突破性的待验证猜想：

| 编号 | 章节 | 亮点标题（直达中文精译版） | 核心生物学看点 |
|---|---|---|---|
| `#4` | 第 I 章：新核苷酸与非常规遗传密码 | **[土壤细菌疑似将有义密码子 GAA 编码为第 23 种氨基酸（高半胱氨酸磺酸）](./conjectures/01-genetic-codes/c004/README.zh.md)** | 若证实，将是 2002 年吡咯赖氨酸之后首个全新遗传编码氨基酸，且首次出现在有义密码子而非终止密码子，获 4 地土壤质谱与 681 个基因组双重支持。 |
| `#24` | 第 IV 章：中心法则的延伸与例外 | **[海洋动基体线粒体 mRNA 没有独立基因，而是由数百条小向导 RNA 3′→5′ 拼接而成](./conjectures/04-central-dogma/c024/README.zh.md)** | 必需基因 *cox1* 在基因组中找不到完整编码区，却能由数千个 ~800 bp 微环 DNA 转录出的 ~35 nt 重叠向导 RNA 拼出超 500 个密码子，并捕获到正在组装中的中间体转录本。 |
| `#1` | 第 III 章：RNA 剪接的新奇机制与异常现象 | **[有柄纤毛虫约 700 个基因由密集交替的 1-nt / 2-nt 微外显子拼接成完整密码子](./conjectures/03-splicing/c001/README.zh.md)** | 传统剪接的外显子通常跨越多个密码子，而 3 种缘毛目纤毛虫的数百个基因被极短内含子切碎为 1–2 个碱基长的外显子阵列，RNA-seq 证实其被精准剪接还原。 |
| `#22` | 第 VIII 章：动物与人类生物学 | **[鲨鱼与鳐鱼的“隐形”主力嗅觉受体：被长期忽视的 GPR139 样受体大家族](./conjectures/08-animals-and-humans/c022/README.zh.md)** | 软骨鱼类基因组中存在数百至数千个未充分注释的 GPR139-like 基因，在 3 种鲨鱼 5 份嗅囊转录组中的表达量是已知 4 大脊椎动物嗅觉受体家族总和的 24–42 倍。 |
| `#37` | 第 II 章：自然界的基因编辑器 | **[昆虫共生菌 *Wolbachia* 编码天然可编程碱基编辑器，可定向改写宿主 rRNA 基因](./conjectures/02-gene-editors/c037/README.zh.md)** | 跨 448 个鳞翅目基因组的 k-mer GWAS 将宿主 rRNA 位点特异性、可遗传的 C→T 突变直接锁定至共生菌 *Wolbachia* 的 TALE 样串联重复蛋白。 |
| `#39` | 第 VI 章：可移动 DNA 与基因转移 | **[毛霉目真菌中的“病毒样环状 DNA 群（Ring Swarms）”：介于病毒与质粒之间的新实体](./conjectures/06-mobile-dna/c039/README.zh.md)** | 235/1,101 株毛霉目真菌携带数百个长度相近的单基因小型环状 DNA，整体保留 15/19 个巨病毒复制与转录核心基因但完全缺乏衣壳蛋白，且可稳定垂直遗传至少 10 代。 |

---

## 六、正在实验室验证中的 18 项猜想（Being tested）

以下 18 项猜想目前正由 Anthropic 内部实验室或合作高校科研团队开展湿实验测试（点击标题直接阅读中文版）：

<details>
<summary><strong>展开查看全部 18 项正在验证中的猜想与测试机构</strong></summary>

| 编号 | 章节 | 中文标题 | 测试机构 | 英文原版 |
|---|---|---|---|---|
| `#43` | 第 I 章：新核苷酸与非常规遗传密码 | **[一种天然甘氨酸 tRNA 或可在某一目肠道细菌中读取四碱基密码子](./conjectures/01-genetic-codes/c043/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/01-genetic-codes/c043/README.md) |
| `#7` | 第 II 章：自然界的基因编辑器 | **[多种微生物中的类 CRISPR 阵列可能捕获完整的外源基因](./conjectures/02-gene-editors/c007/README.zh.md)** | 社区/合作实验室测试中 | [EN](./conjectures/02-gene-editors/c007/README.md) |
| `#18` | 第 II 章：自然界的基因编辑器 | **[一种芝麻 L1 逆转座子可能将多种宿主 mRNA 拷贝至核糖体 DNA 中](./conjectures/02-gene-editors/c018/README.zh.md)** | 社区/合作实验室测试中 | [EN](./conjectures/02-gene-editors/c018/README.md) |
| `#168` | 第 II 章：自然界的基因编辑器 | **[海绵、海葵和猫鲨样本中的类限制性核酸酶可能在短回文序列处切割 DNA](./conjectures/02-gene-editors/c168/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/02-gene-editors/c168/README.md) |
| `#297` | 第 III 章：RNA 剪接的新奇机制与异常现象 | **[蜘蛛和鲎可能通过反式剪接不同染色体上的外显子来组装 BTB–锌指蛋白 mRNA](./conjectures/03-splicing/c297/README.zh.md)** | 西班牙进化生物学研究所（IBE, Spain） | [EN](./conjectures/03-splicing/c297/README.md) |
| `#175` | 第 III 章：RNA 剪接的新奇机制与异常现象 | **[部分真菌和原生生物的剪接体内含子可能含有催化自身剪接的 RNA](./conjectures/03-splicing/c175/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/03-splicing/c175/README.md) |
| `#50` | 第 V 章：基因组重排与染色体生物学 | **[海参可能通过体细胞转座组装多样化受体，从而扩展其基因组的编码能力](./conjectures/05-genome-rearrangement/c050/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/05-genome-rearrangement/c050/README.md) |
| `#296` | 第 V 章：基因组重排与染色体生物学 | **[广泛的逆转录转座可能使多个无脊椎动物谱系中的保守基因从祖先连锁群中分散出去](./conjectures/05-genome-rearrangement/c296/README.zh.md)** | 西班牙进化生物学研究所（IBE, Spain） | [EN](./conjectures/05-genome-rearrangement/c296/README.md) |
| `#104` | 第 V 章：基因组重排与染色体生物学 | **[海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](./conjectures/05-genome-rearrangement/c104/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/05-genome-rearrangement/c104/README.md) |
| `#115` | 第 V 章：基因组重排与染色体生物学 | **[水云目（Ectocarpales）褐藻可能在内含子回文序列处将受体外显子重排为可遗传的新组合](./conjectures/05-genome-rearrangement/c115/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/05-genome-rearrangement/c115/README.md) |
| `#39` | 第 VI 章：可移动 DNA 与基因转移 | **[部分毛霉目霉菌可能遗传了一种裂解为数百个染色体外小分子 DNA 的巨型病毒衍生基因组](./conjectures/06-mobile-dna/c039/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/06-mobile-dna/c039/README.md) |
| `#298` | 第 VI 章：可移动 DNA 与基因转移 | **[许多细菌的类病毒样 RNA——obelisk 可能在其 Oblin-1 基因内部含有一个茎环启动子](./conjectures/06-mobile-dna/c298/README.zh.md)** | 印第安纳大学伯明顿分校（Indiana University Bloomington） | [EN](./conjectures/06-mobile-dna/c298/README.md) |
| `#161` | 第 VII 章：细胞复杂性的起源 | **[来自海岸泥沙的未培养谱系 X11 可能分支于阿斯加德古菌与真核生物之间](./conjectures/07-cellular-complexity/c161/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/07-cellular-complexity/c161/README.md) |
| `#293` | 第 VII 章：细胞复杂性的起源 | **[一种海洋细菌的类真核微管蛋白可能无需伴侣蛋白 CCT 即可折叠](./conjectures/07-cellular-complexity/c293/README.zh.md)** | 约翰斯·霍普金斯大学（Johns Hopkins University） | [EN](./conjectures/07-cellular-complexity/c293/README.md) |
| `#294` | 第 VII 章：细胞复杂性的起源 | **[具有镜像半胱氨酸间距的桡足类蛋白可能折叠成由二硫键梯稳定的超长 β-发夹结构](./conjectures/07-cellular-complexity/c294/README.zh.md)** | 约翰斯·霍普金斯大学（Johns Hopkins University） | [EN](./conjectures/07-cellular-complexity/c294/README.md) |
| `#295` | 第 VII 章：细胞复杂性的起源 | **[缺乏信号识别颗粒的细菌的膜蛋白在异源表达时可能仍需要该颗粒](./conjectures/07-cellular-complexity/c295/README.zh.md)** | 约翰斯·霍普金斯大学（Johns Hopkins University） | [EN](./conjectures/07-cellular-complexity/c295/README.md) |
| `#22` | 第 VIII 章：动物与人类生物学 | **[鲨鱼中的大多数嗅觉受体可能属于一个很大程度上被忽视的 GPR139 样家族](./conjectures/08-animals-and-humans/c022/README.zh.md)** | 芝加哥大学（University of Chicago） | [EN](./conjectures/08-animals-and-humans/c022/README.md) |
| `#35` | 第 VIII 章：动物与人类生物学 | **[海绵与刺胞动物的共同祖先可能保留了组氨酸生物合成通路](./conjectures/08-animals-and-humans/c035/README.zh.md)** | Anthropic 内部实验室 | [EN](./conjectures/08-animals-and-humans/c035/README.md) |

</details>

---

<a id="sec-chapters"></a>
## 七、八大章节全景导读与直达入口

Catalog I（*Genome Gazing*）将全部 270 篇猜想划分为 8 个主题章节。点击章节名即可进入该章专属中文导读与完整猜想列表：

| 章节 | 中文主题与英文原名 | 猜想数 | Finding | 配图数 | 公开 Accession | 核心科学看点 |
|---|---|---:|---:|---:|---:|---|
| 第 I 章 | **[新核苷酸与非常规遗传密码](./conjectures/01-genetic-codes/README.md)**<br/><sub>New nucleotides and genetic codes</sub> | 44 | 0 | 160 | 1,630 | 第 23 种氨基酸、2/4/5/8–16 碱基非常规密码子、单链与新型修饰碱基 |
| 第 II 章 | **[自然界的基因编辑器](./conjectures/02-gene-editors/README.md)**<br/><sub>Nature's gene editors</sub> | 60 | 2 | 252 | 2,238 | FRIDGE 短 RNA 核酸酶、珊瑚限制酶、*Wolbachia* 碱基编辑器与新型可编程酶 |
| 第 III 章 | **[RNA 剪接的新奇机制与异常现象](./conjectures/03-splicing/README.md)**<br/><sub>Novelties and oddities in splicing</sub> | 43 | 0 | 157 | 2,184 | 1–2 nt 微外显子阵列、跨染色体反式剪接、古菌 mRNA 剪接与大规模 RNA 编辑 |
| 第 IV 章 | **[中心法则的延伸与例外](./conjectures/04-central-dogma/README.md)**<br/><sub>Extensions of the central dogma</sub> | 3 | 0 | 17 | 102 | 无基因向导 RNA 组装 mRNA、RNase L 切割后再连接翻译、跨界 RNA 编辑修复 |
| 第 V 章 | **[基因组重排与染色体生物学](./conjectures/05-genome-rearrangement/README.md)**<br/><sub>Genome rearrangement and chromosome biology</sub> | 33 | 0 | 125 | 1,446 | 程序性 DNA 消除与重排、非常规染色体末端/复制及染色质演化 |
| 第 VI 章 | **[可移动 DNA 与基因转移](./conjectures/06-mobile-dna/README.md)**<br/><sub>Mobile DNA and gene transfer</sub> | 33 | 1 | 132 | 1,586 | 动物 Polinton 自剪接内含肽、毛霉目巨病毒环状 DNA 群（Ring Swarms）与水平转移 |
| 第 VII 章 | **[细胞复杂性的起源](./conjectures/07-cellular-complexity/README.md)**<br/><sub>Origins of cellular complexity</sub> | 33 | 1 | 124 | 556 | 大肠杆菌 *ebg* 50 年天然底物破解、细胞器起源、内共生整合与新代谢通路 |
| 第 VIII 章 | **[动物与人类生物学](./conjectures/08-animals-and-humans/README.md)**<br/><sub>Animal and human biology</sub> | 21 | 0 | 75 | 1,220 | 鲨鱼 GPR139-like 嗅觉受体、蜂鸟缺失杀伤 T 细胞、人类隐藏新基因与动物生理 |

---

## 八、物种、研究主题与 10,962 条公共数据库分布全景

### 1. 物种覆盖（10 大生物类群，一篇猜想可跨多个物种）

| 生物类群 | 猜想数 | 占比分布 |
|---|---:|---|
| **细菌**（`Bacteria`） | 95 | `████████████████` (35.2%) |
| **原生生物与藻类**（`Protists and algae`） | 52 | `█████████░░░░░░░` (19.3%) |
| **无脊椎动物**（`Invertebrates`） | 47 | `████████░░░░░░░░` (17.4%) |
| **噬菌体**（`Phages`） | 39 | `███████░░░░░░░░░` (14.4%) |
| **脊椎动物**（`Vertebrates`） | 34 | `██████░░░░░░░░░░` (12.6%) |
| **古菌**（`Archaea`） | 20 | `███░░░░░░░░░░░░░` (7.4%) |
| **真菌**（`Fungi`） | 19 | `███░░░░░░░░░░░░░` (7.0%) |
| **真核病毒**（`Eukaryotic viruses`） | 18 | `███░░░░░░░░░░░░░` (6.7%) |
| **人类**（`Humans`） | 12 | `██░░░░░░░░░░░░░░` (4.4%) |
| **植物**（`Plants`） | 9 | `██░░░░░░░░░░░░░░` (3.3%) |

### 2. 高频研究主题（Top 10 / 17 大官方主题）

| 研究主题 | 猜想数 | 占比分布 |
|---|---:|---|
| **可移动元件**（`Mobile elements`） | 66 | `████████████████` (24.4%) |
| **基因进化**（`Gene evolution`） | 49 | `████████████░░░░` (18.1%) |
| **DNA/RNA 结合**（`DNA/RNA binding`） | 47 | `███████████░░░░░` (17.4%) |
| **遗传密码与翻译**（`Code and translation`） | 46 | `███████████░░░░░` (17.0%) |
| **免疫与防御**（`Immunity and defense`） | 46 | `███████████░░░░░` (17.0%) |
| **RNA 引导系统**（`RNA-guided systems`） | 41 | `██████████░░░░░░` (15.2%) |
| **RNA 加工**（`RNA processing`） | 40 | `██████████░░░░░░` (14.8%) |
| **蛋白质结构**（`Protein structure`） | 39 | `█████████░░░░░░░` (14.4%) |
| **基因组重排**（`Genome rearrangement`） | 39 | `█████████░░░░░░░` (14.4%) |
| **染色体生物学**（`Chromosome biology`） | 36 | `█████████░░░░░░░` (13.3%) |

### 3. 数据模态与上游公共生物数据库（Top 12 / 27 类数据库）

**数据模态覆盖**：基因组 (`244`) · 基因与 RNA (`220`) · 进化 (`214`) · DNA 测序读段 (`193`) · 微生物 (`174`) · RNA 测序读段 (`159`) · 蛋白质 (`113`) · 蛋白质数据库 (`89`) · 动物 (`68`) · 三维结构 (`60`) · 植物与藻类 (`28`) · 质谱数据 (`16`) · 单细胞数据 (`11`) · 代谢 (`10`) · 核糖体谱（Ribo-seq） (`6`) · 人类生物学 (`6`) · 人类遗传学 (`3`)

| 公共生物数据库 | 中文说明 | Accession 条目数 |
|---|---|---:|
| `NCBI/INSDC SRA` | NCBI / INSDC 原始测序读段库（SRA） | **6,054** |
| `NCBI Genome Assembly` | NCBI 基因组组装库（GenBank / RefSeq Assembly） | **2,617** |
| `NCBI BioProject` | NCBI 生物项目库（BioProject） | **1,024** |
| `NCBI Nucleotide/GenBank` | NCBI 核酸序列库（GenBank / Nuccore） | **259** |
| `RCSB PDB` | RCSB 蛋白质三维结构数据库（PDB） | **242** |
| `UniProt` | UniProt 蛋白质序列与功能数据库 | **201** |
| `DOE JGI IMG` | 美国能源部联合基因组研究所（DOE JGI IMG） | **132** |
| `InterPro / Pfam` | EMBL-EBI InterPro / Pfam 蛋白结构域库 | **95** |
| `NCBI Protein` | NCBI 蛋白质序列库（Protein） | **68** |
| `PRIDE / ProteomeXchange` | PRIDE / ProteomeXchange 蛋白质组质谱库 | **55** |
| `EMBL-EBI ENA` | 欧洲核苷酸档案库（EMBL-EBI ENA） | **43** |
| `NCBI GEO` | NCBI 基因表达数据库（GEO） | **30** |

<sub>完整 27 类数据库明细与字段字典见 [`datasets/README.md`](./datasets/README.md)。</sub>

---

## 九、本仓库的排版清洗与双语阅读优化

原始网站为动态单页应用（SPA），若直接导出 JSON/Markdown 存在上百行垂直 Accession 刷屏、平铺 `[1][2]` 引用无法点击、方法学长段落与核心结论混排、中文语境下斜体拉丁学名星号渲染失败等问题。本仓库在保持 **100% 信息零丢失**的前提下，对全部 270 篇猜想的中英文页面完成了 6 项系统清洗：

1. **独立中文全文精译（`README.zh.md`）+ 顶栏双语秒切**：每篇猜想同时提供完整学术中文版（`README.zh.md`）与清洗后英文原版（`README.md`），顶部提供首页 / 总目录 / 章节 / 中英文切换 / 官网原页五合一导航与页内锚点快速跳转。
2. **正文引文可点击跳转**：全部 1,223 个含文献引用的区块均将原始 `[1][2]` 清洗为上标锚点 <sup>[[1]](#ref-1)</sup>，并在参考文献条目自动注入 `<a id="ref-N"></a>`，点击即跳。
3. **局限性醒目高亮**：全部 1,074 处 `Limitations` 自动抽离为引用块（`> **局限性与注意事项（Limitations）**：...`），让读者一眼区分“核心证据”与“已知局限”。
4. **方法细节按需折叠**：全部 1,073 处 `Data / Inputs / Method / Outputs` 冗长参数列表收纳至可展开的 `<details>` 折叠面板，正文主线更连贯，需要复现细节时一键展开。
5. **超长 Accession 列表压缩整理**：针对多达 162 行的垂直 Accession 链接列表，8 条以内转为单行紧凑胶囊链接，超过 8 条则展示前 6 条并折叠完整列表，大幅降低翻页疲劳且保留全部 10,962 条可点击链接。
6. **中文拉丁学名斜体规范化**：自动将紧贴中文标点的 `*Solirubrobacterales*` 等学名转为 HTML `<i>Solirubrobacterales</i>`，彻底杜绝 GitHub 渲染出裸露星号。

---

## 十、配套官方工具与仓库目录结构

### 官方配套科研工具

- **`mgdb`（超 150 亿蛋白与 DNA 数据库 MCP 连接器）**：支持在 Claude / Claude Code 中接入 `https://mgdb.mcp.claude.com/mcp`，提供基于 MMseqs2 序列检索、Foldseek 三维结构检索与基因邻域查看。[中文完整文档 →](./docs/mgdb.zh.md)
- **`VIA-align`（Apache 2.0 开源蛋白结构比对引擎）**：Linux 命令行工具，较 DALI 快约 380 倍，可跨百万结构发现远缘共享结构域。[GitHub 仓库 ↗](https://github.com/anthropics/via-align) · [中文完整文档 →](./docs/via-align.zh.md)

### 仓库目录结构

```text
claude-conjectures/
├── README.md                              # 本页：中文深度导读、论文亮点、8 章总览与统计全景
├── CATALOG.zh.md                          # 单页可 Ctrl+F 检索的全部 270 篇猜想中文总目录
├── ATTRIBUTION.md                         # 来源归属、上游公共生物数据库致谢与许可说明
├── conjectures/                           # 全部 270 篇猜想（按官方 8 大章节分目录存放）
│   ├── 01-genetic-codes/                  # 第 I 章（44 篇）含中文章节导读 README.md
│   │   ├── README.md                      # 本章导读 + 全部猜想中英双语索引表
│   │   └── c004/                          # 单篇猜想目录示例
│   │       ├── README.zh.md               # 独立完整中文精译版（图文混排 + 清洗排版）
│   │       ├── README.md                  # 清洗后的英文原版（中英文顶部一键互切）
│   │       ├── page.json                  # 官网原始规范 JSON 快照
│   │       ├── figure.svg                 # 概览主图（SHA-256 已校验）
│   │       ├── share.png                  # 官方分享预览卡（SHA-256 已校验）
│   │       └── figures/                   # 全部证据/实验配图（SHA-256 已校验）
│   ├── 02-gene-editors/                   # 第 II 章（60 篇，含 Finding #31、#33）
│   ├── 03-splicing/                       # 第 III 章（43 篇）
│   ├── 04-central-dogma/                  # 第 IV 章（3 篇）
│   ├── 05-genome-rearrangement/           # 第 V 章（33 篇）
│   ├── 06-mobile-dna/                     # 第 VI 章（33 篇，含 Finding #34）
│   ├── 07-cellular-complexity/            # 第 VII 章（33 篇，含 Finding #32）
│   └── 08-animals-and-humans/             # 第 VIII 章（21 篇）
├── datasets/                              # 全套分析就绪数据集（CSV / JSONL / Parquet）
│   ├── README.md                          # 中文数据字典与 Python / DuckDB 实战代码
│   ├── conjectures.{csv,jsonl,json,parquet}  # 270 篇中英双语主表
│   ├── translations_zh.jsonl              # 270 篇完整中文精译结构化语料
│   ├── blocks.{csv,jsonl,parquet}         # 4,169 个原始结构化内容块
│   ├── data_sources.{csv,jsonl,parquet}   # 1,711 个数据来源区块
│   ├── data_accessions.{csv,jsonl,parquet}# 10,962 条公共生物数据库 Accession 明细
│   ├── references.{csv,jsonl,parquet}     # 3,686 条解析后文献引用（含 DOI）
│   ├── figures_manifest.{csv,jsonl,json,parquet} # 1,312 张配图 SHA-256 清单
│   ├── topics_index.{csv,jsonl,parquet}   # 5,304 条多维分类标签
│   └── related_graph.{csv,jsonl,parquet}  # 1,080 条猜想关联图谱边
├── docs/                                  # 站内官方文档（中文精译 + 英文原版 + 论文精读）
│   ├── README.md                          # 文档中文导航目录
│   ├── paper-summary.zh.md                # 53 页官方技术论文中文深度导读
│   ├── about.{zh.md,md}                   # 关于 Claude Conjectures
│   ├── methods.{zh.md,md}                 # 方法与工具总览
│   ├── mgdb.{zh.md,md}                    # mgdb MCP 数据库完整说明与许可
│   ├── via-align.{zh.md,md}               # VIA-align 结构比对工具说明
│   ├── grants-faq.{zh.md,md}              # 1 亿美元资助计划 FAQ
│   └── grant-terms.md                     # Exploration Grant Program Terms 完整法律条款
├── paper/                                 # 官方 53 页技术论文 PDF
│   └── scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf
├── site/assets/                           # 19 张官方编辑插画（封面、8 章插画、背景装饰）
├── raw/                                   # 官网原始 index.json、rss.xml、sitemap.xml
└── scripts/                               # 可复现同步与归档构建脚本
    ├── sync_from_site.py                  # 从官网增量拉取并做 SHA-256 校验
    └── build_archive.py                   # 自动生成全部清洗后中英页面与多格式数据集
```

---

## 十一、数据快速调用示例（Python）

```python
import pandas as pd

# 读取 270 篇中英双语猜想总表与 10,962 条公共生物数据 Accession
conjs = pd.read_parquet('datasets/conjectures.parquet')
accs  = pd.read_parquet('datasets/data_accessions.parquet')

# 搜索标题或摘要包含“氨基酸”或“核酸酶”的猜想
hits = conjs[conjs['title_zh'].str.contains('氨基酸|核酸酶', na=False)]
print(hits[['id', 'display_status_zh', 'title_zh', 'local_readme_zh']])
```

---

## 十二、来源声明、上游致谢与标准引用

本仓库中所有猜想文本、科学配图、站内文档与 53 页技术论文均源自 **Anthropic Claude Conjectures**（https://conjectures.claude.com）。本仓库为面向科研检索、离线阅读与生信分析的独立非官方中文整理与结构化数据集归档（与 Anthropic PBC 无隶属或背书关系）。完整上游公共生物数据库（NCBI、ENA、DOE JGI、GTDB、UniProt、AlphaFold DB、RCSB PDB、ESM Atlas、BFVD、CATH、Pfam、Rfam 等）归属与许可详情见 [`ATTRIBUTION.md`](./ATTRIBUTION.md) 与 [`docs/mgdb.zh.md`](./docs/mgdb.zh.md)。

引用具体猜想时，请直接使用每篇猜想页面底部附带的官方标准 BibTeX；引用整体方法与技术报告请使用：

```bibtex
@article{yoon2026conjectures,
  author  = {Yoon, Peter H. and Kallenbach, Jonah and Peng, Tianyi and Molina, Raul S. and Chai, Chew and Chen, Anqi and Lorenz, Alex and Athukoralage, Januka S. and Yin, Peter and Blum, Jacob A. and Doughty, Benjamin R. and Richman, Ethan B. and Moss, Eli L. and Maeder, Morgan L. and Hsu, Jonathan and Grue, Katherine and Rizvi, Ammar and Kauderer-Abrams, Eric and Durrant, Matthew G. and Perry, Nicholas T.},
  title   = {Scaling agentic discovery reveals anomalous biological phenomena},
  journal = {Anthropic Technical Report},
  year    = {2026},
  url     = {https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena}
}
```
