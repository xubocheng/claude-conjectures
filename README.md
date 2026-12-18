# Claude Conjectures — Complete Structured Archive & Dataset

![Claude Conjectures: Catalog I — Genome Gazing](./site/assets/og-site.jpg)

> **Complete, SHA-256 verified open-science mirror & structured dataset of Anthropic's [Claude Conjectures](https://conjectures.claude.com) (Catalog I: *Genome Gazing*, released December 17, 2026).**
>
> **Anthropic Claude Conjectures（Catalog I: *Genome Gazing*）完整中文/英文双语导航仓库**：系统整理全部 **270 个生物学猜想**（含 **4 个已实验验证的 Finding** 与 **18 个正在实验验证中的猜想**）的**完整原文、1,312 张高清 SVG/PNG 配图、4,169 个结构化内容块、1,711 个数据来源区块、10,962 条公共生物数据库 Accession、3,686 条文献引用、官方 53 页方法论文 PDF 以及站内全部方法/工具/资助文档**，并提供即开即用的 `CSV` / `JSONL` / `Parquet` 数据集。

---

## Archive Snapshot at a Glance / 核心资产一览

| Metric | Count / Details | Local Path |
|---|---|---|
| **Catalog** | Catalog I: *Genome Gazing* (Revision `1797526935`, Published `2026-12-17`) | [`raw/index.json`](./raw/index.json) |
| **Total Conjectures** | **270** (4 experimentally supported *Findings*, 18 *Being tested*, 248 open *Conjectures*) | [`conjectures/`](./conjectures/) |
| **Conjecture Figures & Cards** | **1,312 files** (`270` hero `figure.svg` + `766` evidence `.svg` + `6` evidence `.png` + `270` `share.png`, **63.03 MB**, 100% SHA-256 verified) | [`datasets/figures_manifest.csv`](./datasets/figures_manifest.csv) |
| **Site Editorial Artworks** | **19 files** (catalog cover, 8 chapter illustrations, 9 visual motifs, OG card) | [`site/assets/`](./site/assets/) |
| **Structured Content Blocks** | **4,169 blocks** (`significance`, `summary`, `figure`, `evidence`, `validation`, `outcome`, `questions`, `references`, `data`, `disclosure`) | [`datasets/blocks.parquet`](./datasets/blocks.parquet) |
| **Public Dataset Accessions** | **10,962 extracted accessions** across **1,711 data blocks** (NCBI BioProject/SRA/Genome/Protein, ENA, PRIDE, RCSB PDB, UniProt, JGI IMG, AlphaFold DB, Rfam, Ensembl, etc.) | [`datasets/data_accessions.csv`](./datasets/data_accessions.csv) |
| **Literature References** | **3,686 parsed citations** with DOIs & links | [`datasets/references.csv`](./datasets/references.csv) |
| **Technical Methods Paper** | *Scaling agentic discovery reveals anomalous biological phenomena* (Yoon et al., Anthropic, 53 pages, 5.06 MB) | [`paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf`](./paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf) |
| **Site Docs & Tools** | About, Methods, `mgdb` MCP Connector, `VIA-align`, Grants FAQ, Grant Program Terms | [`docs/`](./docs/) |

---

## Catalog I: *Genome Gazing* — 8 Chapters / 八大章节导航

| Chapter | Section | Conjectures | Findings | Figures | Public Accessions | Directory |
|---|---|---:|---:|---:|---:|---|
| Chapter I | **[New nucleotides and genetic codes](./conjectures/01-genetic-codes/README.md)** | 44 | 0 | 160 | 1,630 | [`conjectures/01-genetic-codes/`](./conjectures/01-genetic-codes/) |
| Chapter II | **[Nature's gene editors](./conjectures/02-gene-editors/README.md)** | 60 | 2 | 252 | 2,238 | [`conjectures/02-gene-editors/`](./conjectures/02-gene-editors/) |
| Chapter III | **[Novelties and oddities in splicing](./conjectures/03-splicing/README.md)** | 43 | 0 | 157 | 2,184 | [`conjectures/03-splicing/`](./conjectures/03-splicing/) |
| Chapter IV | **[Extensions of the central dogma](./conjectures/04-central-dogma/README.md)** | 3 | 0 | 17 | 102 | [`conjectures/04-central-dogma/`](./conjectures/04-central-dogma/) |
| Chapter V | **[Genome rearrangement and chromosome biology](./conjectures/05-genome-rearrangement/README.md)** | 33 | 0 | 125 | 1,446 | [`conjectures/05-genome-rearrangement/`](./conjectures/05-genome-rearrangement/) |
| Chapter VI | **[Mobile DNA and gene transfer](./conjectures/06-mobile-dna/README.md)** | 33 | 1 | 132 | 1,586 | [`conjectures/06-mobile-dna/`](./conjectures/06-mobile-dna/) |
| Chapter VII | **[Origins of cellular complexity](./conjectures/07-cellular-complexity/README.md)** | 33 | 1 | 124 | 556 | [`conjectures/07-cellular-complexity/`](./conjectures/07-cellular-complexity/) |
| Chapter VIII | **[Animal and human biology](./conjectures/08-animals-and-humans/README.md)** | 21 | 0 | 75 | 1,220 | [`conjectures/08-animals-and-humans/`](./conjectures/08-animals-and-humans/) |

## Experimentally Supported Findings (4 / 270) / 已获实验验证的发现

| ID | Chapter | Title | Card Summary |
|---|---|---|---|
| [`#31`](./conjectures/02-gene-editors/c031/README.md) | Ch. II: Nature's gene editors | **[A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites](./conjectures/02-gene-editors/c031/README.md)** | Predicted RNA-guided phage nucleases |
| [`#33`](./conjectures/02-gene-editors/c033/README.md) | Ch. II: Nature's gene editors | **[Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI](./conjectures/02-gene-editors/c033/README.md)** | Coral relatives of a restriction enzyme |
| [`#34`](./conjectures/06-mobile-dna/c034/README.md) | Ch. VI: Mobile DNA and gene transfer | **[Animal genomes contain inteins that may move between DNA polymerase genes of Polinton transposons](./conjectures/06-mobile-dna/c034/README.md)** | Inteins in animal transposons |
| [`#32`](./conjectures/07-cellular-complexity/c032/README.md) | Ch. VII: Origins of cellular complexity | **[The natural substrate of *Escherichia coli*’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen](./conjectures/07-cellular-complexity/c032/README.md)** | A candidate substrate for Ebg |

## Repository Layout / 仓库目录结构

```text
claude-conjectures/
├── README.md                              # Master overview, chapter index & quick start
├── ATTRIBUTION.md                         # Source attribution, citation & license notes
├── conjectures/                           # All 270 conjectures organized into 8 chapters
│   ├── 01-genetic-codes/                  # Chapter I (44 conjectures) + README.md
│   │   ├── README.md                      # Chapter table with links & summaries
│   │   └── c004/                          # Example conjecture folder (renders on GitHub)
│   │       ├── README.md                  # Full prose, inline SVG/PNG figures, data, refs & BibTeX
│   │       ├── page.json                  # Exact canonical JSON from conjectures.claude.com
│   │       ├── figure.svg                 # Hero figure (SHA-256 verified)
│   │       ├── share.png                  # Preview card image (SHA-256 verified)
│   │       └── figures/                   # All evidence SVG/PNG figures (SHA-256 verified)
│   ├── 02-gene-editors/                   # Chapter II (60 conjectures)
│   ├── 03-splicing/                       # Chapter III (43 conjectures)
│   ├── 04-central-dogma/                  # Chapter IV (3 conjectures)
│   ├── 05-genome-rearrangement/           # Chapter V (33 conjectures)
│   ├── 06-mobile-dna/                     # Chapter VI (33 conjectures)
│   ├── 07-cellular-complexity/            # Chapter VII (33 conjectures)
│   └── 08-animals-and-humans/             # Chapter VIII (21 conjectures)
├── datasets/                              # Analysis-ready CSV, JSONL & Parquet tables
│   ├── README.md                          # Complete schema dictionary & Python snippets
│   ├── conjectures.{csv,jsonl,json,parquet}
│   ├── blocks.{csv,jsonl,parquet}
│   ├── data_sources.{csv,jsonl,parquet}
│   ├── data_accessions.{csv,jsonl,parquet}
│   ├── references.{csv,jsonl,parquet}
│   ├── figures_manifest.{csv,jsonl,json,parquet}
│   ├── topics_index.{csv,jsonl,parquet}
│   └── related_graph.{csv,jsonl,parquet}
├── docs/                                  # Verbatim site documentation pages
│   ├── about.md                           # About Claude Conjectures
│   ├── methods.md                         # Methods and tools overview
│   ├── mgdb.md                            # mgdb (15B+ protein MCP database) docs & credits
│   ├── via-align.md                       # VIA-align protein structure aligner docs
│   ├── grants-faq.md                      # $100M Exploration Grants FAQ
│   └── grant-terms.md                     # Exploration Grant Program Terms & Exhibit A
├── paper/                                 # Official 53-page technical paper PDF
│   └── scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf
├── site/assets/                           # 19 official editorial illustrations (cover, chapters, motifs)
├── raw/                                   # Raw site index.json, rss.xml & sitemap.xml
└── scripts/                               # Reproducible archive sync & build scripts
    ├── sync_from_site.py                  # Fetches & SHA-256 verifies all JSON + figures
    └── build_archive.py                   # Generates all Markdown & CSV/JSONL/Parquet datasets
```

## Taxonomic & Topical Coverage / 物种与主题分布

**Organisms:** Bacteria (`95`) · Protists and algae (`52`) · Invertebrates (`47`) · Phages (`39`) · Vertebrates (`34`) · Archaea (`20`) · Fungi (`19`) · Eukaryotic viruses (`18`) · Humans (`12`) · Plants (`9`)

**Research Topics:** Mobile elements (`66`) · Gene evolution (`49`) · DNA/RNA binding (`47`) · Code and translation (`46`) · Immunity and defense (`46`) · RNA-guided systems (`41`) · RNA processing (`40`) · Protein structure (`39`) · Genome rearrangement (`39`) · Chromosome biology (`36`) · Organelles and symbiosis (`33`) · Horizontal transfer (`33`) · RNA editing (`23`) · DNA modification (`17`) · Enzymes and metabolism (`16`) · Gene regulation (`14`) · Signaling and physiology (`14`)

**Data Modalities:** Genomes (`244`) · Genes and RNA (`220`) · Evolution (`214`) · DNA reads (`193`) · Microbes (`174`) · RNA reads (`159`) · Proteins (`113`) · Protein databases (`89`) · Animals (`68`) · Structures (`60`) · Plants and algae (`28`) · Mass spectra (`16`) · Single-cell data (`11`) · Metabolism (`10`) · Ribosome profiling (`6`) · Human biology (`6`) · Human genetics (`3`)

## Companion Official Resources / 官方配套资源

- **Official Catalog Portal:** https://conjectures.claude.com
- **Anthropic Announcement Blog:** https://www.anthropic.com/conjectures
- **Technical Paper (PDF):** [Scaling agentic discovery reveals anomalous biological phenomena](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena) ([local copy](./paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf))
- **VIA-align (Apache 2.0):** https://github.com/anthropics/via-align ([local docs](./docs/via-align.md))
- **mgdb MCP Connector (`https://mgdb.mcp.claude.com/mcp`):** https://conjectures.claude.com/methods/mgdb ([local docs](./docs/mgdb.md))

## Attribution & Citation / 来源说明与引用

All conjectures, scientific figures, site documentation, and the technical paper originate from **Anthropic's Claude Conjectures** (`conjectures.claude.com`). This repository is an independent, non-official structured archive and dataset repackaging created for open research, offline reading, programmatic analysis, and bioinformatics workflows. Please cite individual conjectures using the official BibTeX block at the bottom of each conjecture's `README.md`, and cite the technical paper:

```bibtex
@article{yoon2026conjectures,
  author  = {Yoon, Peter H. and Kallenbach, Jonah and Peng, Tianyi and Molina, Raul S. and Chai, Chew and Chen, Anqi and Lorenz, Alex and Athukoralage, Januka S. and Yin, Peter and Blum, Jacob A. and Doughty, Benjamin R. and Richman, Ethan B. and Moss, Eli L. and Maeder, Morgan L. and Hsu, Jonathan and Grue, Katherine and Rizvi, Ammar and Kauderer-Abrams, Eric and Durrant, Matthew G. and Perry, Nicholas T.},
  title   = {Scaling agentic discovery reveals anomalous biological phenomena},
  journal = {Anthropic Technical Report},
  year    = {2026},
  url     = {https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena}
}
```

See [`ATTRIBUTION.md`](./ATTRIBUTION.md) and [`docs/mgdb.md`](./docs/mgdb.md) for upstream biological database credits (NCBI, ENA, JGI IMG, GTDB, UniProt, AlphaFold DB, PDB, ESM Atlas, BFVD, CATH, Pfam, Rfam, etc.).
