# Claude Conjectures — Structured Datasets

All tables in this directory are derived deterministically from the canonical JSON snapshots (`raw/index.json` and `conjectures/<chapter>/c<id>/page.json`) archived from [conjectures.claude.com](https://conjectures.claude.com).

Every core table is provided in **CSV** (universal spreadsheet/script access), **JSONL** (streaming / LLM pipelines), and **Parquet** (fast columnar analytics with `pandas`, `polars`, `duckdb`, or Hugging Face `datasets`).

## Table Inventory

| Table | Rows | Formats | Description |
|---|---:|---|---|
| `conjectures` | 270 | `.csv`, `.jsonl`, `.json`, `.parquet` | Master catalog of all 270 conjectures (metadata, faceted tags, counts, full summary/significance in JSONL/Parquet, local file paths) |
| `blocks` | 4,169 | `.csv`, `.jsonl`, `.parquet` | Every structured Markdown block (`significance`, `summary`, `figure`, `evidence`, `validation`, `outcome`, `questions`, `references`, `data`, `disclosure`) |
| `data_sources` | 1,711 | `.csv`, `.jsonl`, `.parquet` | All 1,711 data-source & acknowledgment entries across the 270 conjectures |
| `data_accessions` | 10,962 | `.csv`, `.jsonl`, `.parquet` | Every linked & table-extracted public biological accession (NCBI BioProject/SRA/Genome/Protein, ENA, PRIDE, PDB, UniProt, JGI IMG, AlphaFold, Rfam, Ensembl, etc.) |
| `references` | 3,686 | `.csv`, `.jsonl`, `.parquet` | Parsed numbered literature citations with extracted DOIs and URLs |
| `figures_manifest` | 1,312 | `.csv`, `.jsonl`, `.json`, `.parquet` | SHA-256 verified manifest of all 1,312 SVG/PNG figures and preview cards (63.03 MB) |
| `topics_index` | 5,304 | `.csv`, `.jsonl`, `.parquet` | Long-format `(conjecture_id, tag, facet_type)` table using Anthropic's official taxonomy (`organism`, `topic`, `modality`, `tool`, `keyword`) |
| `related_graph` | 1,080 | `.csv`, `.jsonl`, `.parquet` | Directed `(source_id, target_id)` cross-reference graph between related conjectures |

## Public Biological Database Accessions Breakdown

| Database Category | Accession Mentions |
|---|---:|
| NCBI/INSDC SRA | 6,054 |
| NCBI Genome Assembly | 2,617 |
| NCBI BioProject | 1,024 |
| NCBI Nucleotide/GenBank | 259 |
| RCSB PDB | 242 |
| UniProt | 201 |
| DOE JGI IMG | 132 |
| InterPro / Pfam | 95 |
| NCBI Protein | 68 |
| PRIDE / ProteomeXchange | 55 |
| EMBL-EBI ENA | 43 |
| NCBI GEO | 30 |
| Rfam | 28 |
| NCBI PubMed/PMC | 23 |
| NCBI Other | 22 |
| NCBI BioSample | 18 |
| AlphaFold DB | 15 |
| Ensembl | 14 |
| DOI / Literature | 5 |
| EMBL-EBI Other | 4 |
| OpenNeuro | 3 |
| MassIVE | 2 |
| NGDC / CNCB | 2 |
| RNAcentral | 2 |
| Zenodo | 1 |
| Wellcome Sanger Institute | 1 |
| GTEx Portal | 1 |
| Cellosaurus | 1 |

## Quick Start (Python)

```python
import pandas as pd

conjs = pd.read_parquet('datasets/conjectures.parquet')
accs = pd.read_parquet('datasets/data_accessions.parquet')
refs = pd.read_parquet('datasets/references.parquet')

# 1. Inspect the 4 experimentally validated findings
print(conjs[conjs['status'] == 'finding'][['id', 'section_id', 'title']])

# 2. Find all PDB structures or BioProjects for gene-editor conjectures
ge_pdb = accs[(accs['section_id'] == 'gene-editors') & (accs['database_category'] == 'RCSB PDB')]
print(ge_pdb[['conjecture_id', 'accession', 'url']].head(10))
```
