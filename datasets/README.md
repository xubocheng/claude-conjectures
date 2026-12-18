[← 返回仓库首页](../README.md) · [270 篇中文总目录](../CATALOG.zh.md) · [官方文档中文版](../docs/README.md)

# Claude Conjectures 结构化数据集说明（`datasets/`）

本目录包含由官方原始 JSON 快照（`raw/index.json` 与全部 270 份 `conjectures/<章节>/c<编号>/page.json`）及完整中文精译语料确定性构建的**全套分析就绪数据集**。

每张核心数据表均同步提供三种标准格式，满足不同科研与工程场景：
- **`.csv`**：通用表格格式，可直接用 Excel、R、Python `csv`/`pandas` 打开；
- **`.jsonl`**：按行存储的 JSON Lines，适合大模型微调、RAG 检索与流式处理；
- **`.parquet`**：列式压缩格式（保留原生数组列类型），适合 `pandas`、`polars`、`DuckDB` 与 Hugging Face `datasets` 高速分析。

---

## 一、数据表清单与核心字段说明

| 数据表 | 行数 | 提供格式 | 用途与关键字段说明 |
|---|---:|---|---|
| `conjectures` | 270 | `.csv`, `.jsonl`, `.json`, `.parquet` | **270 篇猜想总表**：中英文标题（`title_zh` / `title`）、中英文卡片摘要（`card_short_zh` / `card_text_zh`）、章节（`section_id` / `section_title_zh`）、验证状态与测试机构（`status` / `being_tested` / `testing_group`）、官方分类标签数组（`organisms` / `research_topics` / `data_modalities` / `tools_used`）、配图与 Accession 统计、本地中英文路径与 `content_sha256` |
| `translations_zh` | 270 | `.jsonl` | **全量中文精译结构化语料**：每篇猜想的完整中文标题、卡片摘要及逐块 `blocks[*].heading_zh` / `markdown_zh` 原文（含全部证据、局限性与技术细节） |
| `blocks` | 4,169 | `.csv`, `.jsonl`, `.parquet` | **全量内容块表**：拆解全部 270 篇猜想的 4,169 个原始区块（`significance` / `summary` / `figure` / `evidence` / `validation` / `outcome` / `questions` / `references` / `data` / `disclosure`），附字符数、内联图文件名与外链计数 |
| `data_sources` | 1,711 | `.csv`, `.jsonl`, `.parquet` | **数据来源区块表**：全部 1,711 个数据区块及 JGI 致谢区块，含数据描述、`accession_count`、`accessions` 与 `urls` 数组 |
| `data_accessions` | 10,962 | `.csv`, `.jsonl`, `.parquet` | **公共生物数据库 Accession 明细表**：提取全部 **10,962** 条公开数据库编号（同时覆盖超链接与 Markdown 表格内裸编号），附标准化数据库分类（`database_category`）、域名与直达 URL，便于直接批量下载测序/质谱/结构原始数据 |
| `references` | 3,686 | `.csv`, `.jsonl`, `.parquet` | **参考文献表**：解析自全部 270 篇猜想的 3,686 条编号文献引用，自动抽取 `doi` 与文献直达 `url` |
| `figures_manifest` | 1,312 | `.csv`, `.jsonl`, `.json`, `.parquet` | **配图资产校验清单**：全部 1,312 张 SVG/PNG 配图（63.03 MB）的本地路径、官方源 URL、精确字节数、SHA-256 哈希与校验标记（`sha256_verified = True`） |
| `topics_index` | 5,304 | `.csv`, `.jsonl`, `.parquet` | **多维标签长表**：按 Anthropic 官方词表将全部标签划分为 `organism`（物种）、`topic`（主题）、`modality`（数据模态）、`tool`（工具）与 `keyword`（自由关键词）五类，方便做交叉聚合统计 |
| `related_graph` | 1,080 | `.csv`, `.jsonl`, `.parquet` | **猜想关联知识图谱**：记录官方推荐的 1,080 条有向关联边 `(source_id, target_id)`（平均每篇猜想关联 4 篇相关猜想） |

---

## 二、10,962 条公共生物数据库 Accession 分布

| 数据库类别（英文键） | 中文说明 | Accession 条目数 |
|---|---|---:|
| `NCBI/INSDC SRA` | NCBI / INSDC 原始测序读段库（SRA） | 6,054 |
| `NCBI Genome Assembly` | NCBI 基因组组装库（GenBank / RefSeq Assembly） | 2,617 |
| `NCBI BioProject` | NCBI 生物项目库（BioProject） | 1,024 |
| `NCBI Nucleotide/GenBank` | NCBI 核酸序列库（GenBank / Nuccore） | 259 |
| `RCSB PDB` | RCSB 蛋白质三维结构数据库（PDB） | 242 |
| `UniProt` | UniProt 蛋白质序列与功能数据库 | 201 |
| `DOE JGI IMG` | 美国能源部联合基因组研究所（DOE JGI IMG） | 132 |
| `InterPro / Pfam` | EMBL-EBI InterPro / Pfam 蛋白结构域库 | 95 |
| `NCBI Protein` | NCBI 蛋白质序列库（Protein） | 68 |
| `PRIDE / ProteomeXchange` | PRIDE / ProteomeXchange 蛋白质组质谱库 | 55 |
| `EMBL-EBI ENA` | 欧洲核苷酸档案库（EMBL-EBI ENA） | 43 |
| `NCBI GEO` | NCBI 基因表达数据库（GEO） | 30 |
| `Rfam` | Rfam 非编码 RNA 家族数据库 | 28 |
| `NCBI PubMed/PMC` | NCBI PubMed / PMC 开放文献补充数据 | 23 |
| `NCBI Other` | NCBI 其他数据库条目 | 22 |
| `NCBI BioSample` | NCBI 生物样本元数据（BioSample） | 18 |
| `AlphaFold DB` | AlphaFold 蛋白质预测结构数据库 | 15 |
| `Ensembl` | Ensembl 真核基因组浏览器 | 14 |
| `DOI / Literature` | 文献 DOI 附带数据集 | 5 |
| `EMBL-EBI Other` | EMBL-EBI Other | 4 |
| `OpenNeuro` | OpenNeuro 神经影像/电生理公开库 | 3 |
| `MassIVE` | MassIVE 质谱蛋白质组库 | 2 |
| `NGDC / CNCB` | 国家基因组科学数据中心（NGDC / CNCB） | 2 |
| `RNAcentral` | RNAcentral 非编码 RNA 综合库 | 2 |
| `Zenodo` | Zenodo 开放科学数据仓储 | 1 |
| `Wellcome Sanger Institute` | 桑格研究所（Wellcome Sanger NCTC 3000） | 1 |
| `GTEx Portal` | GTEx 人类组织基因表达图谱 | 1 |
| `Cellosaurus` | Cellosaurus 细胞系知识库 | 1 |

---

## 三、科研与生信快速上手代码（Python / DuckDB）

```python
import pandas as pd

# 1. 加载 270 篇中英双语猜想主表与 10,962 条公开数据库 Accession
conjs = pd.read_parquet('datasets/conjectures.parquet')
accs  = pd.read_parquet('datasets/data_accessions.parquet')
refs  = pd.read_parquet('datasets/references.parquet')

# 2. 查看 4 篇已获湿实验验证的 Finding（中文标题 + 英文原题）
print(conjs[conjs['status'] == 'finding'][['id', 'section_title_zh', 'title_zh']])

# 3. 筛选所有涉及“人类 (Humans)”或“质谱数据 (Mass spectra)”的猜想
human_conjs = conjs[conjs['organisms'].apply(lambda xs: 'Humans' in xs)]
print(human_conjs[['id', 'title_zh', 'local_readme_zh']])

# 4. 批量导出基因编辑章节涉及的全部 RCSB PDB 三维结构编号
ge_pdb = accs[(accs['section_id'] == 'gene-editors') & (accs['database_category'] == 'RCSB PDB')]
print(ge_pdb[['conjecture_id', 'accession', 'url']].drop_duplicates().head(15))

# 5. 用 DuckDB 一行 SQL 跨表统计每个章节关联的 NCBI BioProject 数量
import duckdb
print(duckdb.sql('''
    SELECT c.section_title_zh, COUNT(DISTINCT a.accession) AS bioprojects
    FROM 'datasets/data_accessions.parquet' a
    JOIN 'datasets/conjectures.parquet' c ON a.conjecture_id = c.id
    WHERE a.database_category = 'NCBI BioProject'
    GROUP BY 1 ORDER BY 2 DESC
''').df())
```
