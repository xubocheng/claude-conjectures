# Attribution, Provenance, and Upstream Credits

## Primary Source

All conjecture texts, scientific figures, catalog metadata, documentation pages, editorial illustrations, and the technical report archived in this repository come from **Anthropic's Claude Conjectures**:

- **Portal:** https://conjectures.claude.com
- **Announcement:** https://www.anthropic.com/conjectures
- **Technical Paper:** Peter H. Yoon, Jonah Kallenbach, Tianyi Peng, Raul S. Molina, *et al.* (Anthropic, December 2026). *Scaling agentic discovery reveals anomalous biological phenomena*. https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena
- **Companion Open-Source Code:** VIA-align (Apache 2.0) — https://github.com/anthropics/via-align
- **Companion Database Service:** `mgdb` — https://conjectures.claude.com/methods/mgdb (results computed by Anthropic released under CC BY 4.0, or CC BY-SA 4.0 when derived in whole or part from GTDB, SPIRE, or CC BY-SA ESM Atlas data)

## Upstream Public Biological Databases

The sequence, proteomics, transcriptomics, and structural evidence referenced across the 270 conjectures come from public scientific repositories, each retaining its original license and attribution terms (see `datasets/data_sources.csv`, `datasets/data_accessions.csv`, and `docs/mgdb.md`):

- **NCBI** (BioProject, SRA, GenBank, RefSeq, GEO, Protein, PubMed/PMC)
- **EMBL-EBI** (ENA, PRIDE / ProteomeXchange, MGnify, Ensembl, InterPro/Pfam, AlphaFold DB)
- **DOE Joint Genome Institute (JGI)** (IMG, IMG/VR, GEM — produced by the US Department of Energy Joint Genome Institute, `https://ror.org/04xm1d337`, Contract No. DE-AC02-05CH11231, in collaboration with the user community)
- **RCSB PDB / wwPDB** (CC0), **AlphaFold DB** (DeepMind & EMBL-EBI, CC BY 4.0), **Meta ESM Atlas** / **Biohub ESM Atlas**, **BFVD**, **CATH**
- **UniProt** (UniRef100, UniParc, Swiss-Prot — CC BY 4.0)
- **GTDB** (release 232, CC BY-SA 4.0), **SPIRE** (CC BY-SA 4.0), **Logan**, **Rfam**, **RNAcentral**, **MassIVE**, **OpenNeuro**, **NGDC/CNCB**, **GTEx**, **Cellosaurus**, **Zenodo**

## Archive Scripts

The curation, verification, and dataset-packaging scripts under `scripts/` are provided for reproducible archiving and verification of the public catalog. This repository is an unofficial community/research archive and is not affiliated with or endorsed by Anthropic PBC.
