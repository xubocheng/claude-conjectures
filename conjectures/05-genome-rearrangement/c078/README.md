[← Home](../../../README.md) · [Chapter V: Genome rearrangement and chromosome biology](../README.md) · **[中文精译版](./README.zh.md)** / English · [Official Page ↗](https://conjectures.claude.com/genome-gazing/78)

# Conjecture #78: Some giant phages may diversify a protein by copying stored DNA cassettes into its gene

> **Cassette arrays in giant phages** — Five complete phage genomes each carry about 110–130 cassettes, and the variable region of one large gene usually matches a stored cassette almost exactly.

**Quick Jump:** [Significance](#significance-if-true) · [Summary](#summary) · [Figure](#overview-figure) · [Evidence](#computational-evidence) · [Follow-ups](#potential-follow-ups) · [Data Sources](#data-sources--public-accessions) · [References](#references)

| Field | Value |
|---|---|
| **ID / Status** | `#78` (`c078`) · Conjecture |
| **Chapter** | Catalog I: *Genome Gazing* — Chapter V: Genome rearrangement and chromosome biology |
| **Version** | `v1` (first released `2026-12-17`, updated `2026-12-17`) |
| **Organisms** | Phages |
| **Topics** | Genome rearrangement |
| **Data Modalities** | Microbes, Genes and RNA, Evolution, Genomes, DNA reads |
| **Tools** | — |
| **Contents** | 4 evidence blocks · 2 figures · 5 data sources (18 accessions) · 12 references |
| **Files** | [`README.zh.md`](./README.zh.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**Keywords:** Gut · Phages and archaeal viruses · Recombination · Tandem repeats · Retroelements · Virology · Comparative genomics · jumbo phage · variable loop · cassette array</sub>

## Significance if true

Many phages diversify a protein through error-prone copying of a template into its gene, so that new variants arise by mutation. If the conjecture is correct, one clade of giant phages would instead keep a large library of ready-made variants as DNA segments called cassettes. Copying a whole cassette into the gene would replace one stretch of the protein with a stored version. Some viruses would thus share a strategy that certain bacteria use to vary their antigens.

## Summary

Stored DNA segments, or cassettes, diversify genes in the Lyme disease and syphilis bacteria <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>, and some prophages are thought to switch among stored segments by inversion <sup>[[3]](#ref-3)</sup>. By contrast, many phages diversify genes by error-prone reverse transcription of one template <sup>[[4]](#ref-4)</sup> (Fig. 1a). Other phages, including giant phages with genomes over 200 kb <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>, can carry arrays of noncoding segments beside a reverse transcriptase gene <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>. Metagenome assemblies from ruminants and camels now reveal a clade of giant phages whose arrays instead have coding potential. In each complete genome examined, the arrays contain about 100–130 cassettes, nearly all free of stop codons in one reading frame. Cassette sequences also appear in the variable region of one large gene: 13 of 17 variants of this region were at least 95% identical to a cassette from the same sample (Fig. 1b). Phages of this clade may therefore diversify the encoded protein with ready-made variants, copied whole from the arrays into the gene by recombination or a nearby reverse transcriptase (Fig. 1a).

## Overview Figure

![Many phages copy one template with errors into a gene, whereas a giant-phage clade stores about 110–130 cassettes and may copy them whole into one gene to give ready-made protein variants, and bars show that 13 of 17 gene variants but no shuffled variants match a cassette and that 96 of 102 cassettes analyzed lack stop codons, against 2–10 after shuffling.](figure.svg)

A giant-phage clade from ruminants and camels may diversify a protein by copying stored DNA segments (cassettes). (a) Many phages generate gene variants by error-prone reverse transcription of one template. This clade may instead copy whole cassettes into the variable region of one large gene by recombination or reverse transcription. Symbols represent different sequences, solid lines mark observed features, and dashed lines mark proposed steps and products. (b) Of 17 variants of the giant-phage variable region, 13 had at least 95% nucleotide identity to a cassette from the same sample, whereas shuffled variants (control) reached at most 66%. These matches do not settle the direction of copying. (c) In the giant-phage reference genome, 96 of 102 cassettes analyzed lacked stop codons in one reading frame, compared with 2–10 shuffled cassettes (control) in each of five genomes. The control bar shows the highest count.

## Computational Evidence

### Evidence 1: Five complete genomes from one clade of giant phages each store about 110–130 cassettes, nearly all free of stop codons in one reading frame.

The genomes, which represent four lineages from goat and deer metagenomes, each contained 8–10 arrays of tandem cassettes. In the reference genome, 96 of 102 cassettes lacked stop codons in one frame (Fig. 1c), and the other genomes had similar proportions. By comparison, only 1–11 cassettes per genome lacked stop codons in other frames, and only 2–10 did so after their sequences were shuffled. Consecutive cassettes were out of frame with one another, so an array does not encode one continuous repeat protein. Individually, however, most cassettes could occupy the variable region of one large gene without truncating its protein. In all six long contigs examined, this region lay within 5 kb of an intact gene for a reverse transcriptase, an enzyme that could copy the cassettes. The arrays lay farther away and could have been joined to the large gene by an assembly error. Yet in all four lineages, the nearest array was about 13 kb from the variable region, and the arrays had the same order apart from one inversion. Because an assembly error should not recur at the same position, this conserved layout supports the view that the gene and the arrays belong to one genome.

> **Limitations:** Cassettes lacking stop codons could have been copied from the gene rather than into it. Assembly errors remain possible: false joins could preserve layout, and no reads supported placement of 2 of 6 gene variants.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** IMG/VR v4 phage genome; ENA metagenome assemblies; SPIRE metagenome assemblies
- **Inputs** Five complete genomes (at least 230 kb) from one collection of 77 contigs, produced by two assemblers and representing four lineages (k-mer similarity 0.959–0.968). One of the five is a second assembly of the reference phage, whose genome is IMGVR_UViG_3300018494_000083.
- **Method** A custom program identified cassettes and counted their stop codons in three reading frames and after shuffling. The order and spacing of variable regions and arrays were then compared among genomes, in a test specified after the matches to cassettes had been seen. The layout counted as conserved if the distance from variable region to nearest array agreed within 10% in three or more lineages that were less than 97% similar.
- **Outputs** Counts of cassettes other than the last of each array and of those without stop codons per genome and reading frame, and distances from variable region to arrays per lineage.

</details>

### Evidence 2: Short-read assemblies show that the variable region of one large gene usually matches a stored cassette almost exactly, as expected if the cassettes are donors.

Each sequence variant of this region was compared with the cassettes of the giant-phage clade. Of 17 variants, 13 had at least 95% nucleotide identity to a cassette from the same sample, whereas shuffled variants reached at most 66% (Fig. 2a). A separate search of whole contigs across the clade used 15 distinct variants, three of which were seen only outside the large gene. Of the 15 variants, 12 matched a stored sequence with at least 95% identity, 9 on their own contig and 3 only in another lineage. In five complete genomes, some with a second variable region, variants matched a cassette of their own genome in 7 of 8 comparisons but a cassette of another genome in only 6 of 32 (Fig. 2b). Even nearly identical genomes sometimes carried different variants: in two goats, the dominant phages had dissimilar variants despite differing at just 7 of 231,112 positions outside variable regions and arrays. Yet both samples contained stored copies of both variants, and phages from two other goats showed the same pattern. Likewise, in raw reads from ruminant guts, 85 of 115 low-frequency variants had a stored copy, identical over their last 22 bases, in the same sequencing run (in two further counts, 62% and 51%, compared with 12% and 19% in other runs of the same project or group). These matches could also arise if variants were captured from the gene into the arrays or imported from strains with the same cassettes. However, low-frequency variants were joined into the variable region at one five-base motif more often than expected, and cassettes that need this motif for joining have conserved it. A synonymous position in the motif varied in only 6 of 64 groups of these cassettes, compared with 31 of 57 and 71 of 189 groups in two classes of other cassettes. Neither capture nor import would explain this conservation.

![Under a map of a giant phage’s large gene and cassettes, bars show that 13 of 17 variants are at least 95% identical to a stored cassette while shuffled variants reach at most 66%, and that variants match a cassette of their own genome in 7 of 8 comparisons against 6 of 32 for another genome.](figures/ev-matches-chart.svg)

In giant phages, the variable region of one large gene usually matches a stored DNA segment (cassette), as expected if cassettes are donors, although the copying direction is unsettled. Symbols represent different sequences. (a) Of 17 variants of this region, 13 (76%) have at least 95% nucleotide identity to a cassette from the same sample, whereas shuffled variants (control) reach at most 66% identity. (b) In five complete genomes, variants match a cassette of their own genome in 7 of 8 comparisons (88%) and a cassette of another genome (control) in 6 of 32 (19%).

> **Limitations:** Sequence matches do not establish copying direction, because cassettes could be captured from the gene. Only 2 of 20 variants in a different rumen phage matched stored sequences, versus about 8 expected.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** IMG/VR v4 phage genome; ENA metagenome assemblies; SPIRE metagenome assemblies
- **Inputs** Short-read assemblies from IMG/VR v4, ENA (PRJEB103316, PRJEB103709), SPIRE (PRJEB94183, PRJEB91800, PRJEB91474), and Logan. The count of 15 variants used one collection of 77 contigs (61 distinct, mostly of one phage) from goat, sheep, and deer metagenomes. Five complete genomes of four lineages contributed eight variable regions. Also examined were ten additional variants (goat, sheep, camel, and zoo samples), 23 genomes for the capture test, four pairs of nearly identical phages (one from cattle and three from goats, including SRR39703830 and SRR39703837), and raw reads of up to 533 public ruminant gut runs from 97 projects.
- **Method** Variants were delimited by their constant flanks and compared with cassettes identified by a custom program or, for the 17 variants, with the sample’s contigs with variable regions masked. The 17 variants pool two counts on assemblies of further public runs. The first count found matches for 6 of 7 distinct variants from runs with at least 215 kb of the phage assembled (SRR34967000, SRR39703805, SRR39703832, SRR39703947, SRR39704138, SRR39704169, SRR39704189). The second found matches for 7 of the 10 additional variants (SRR24653631, SRR24653645, SRR24653676, SRR24653831, SRR24653835, SRR29277948, SRR29277958, SRR29277959, SRR29277971, ERR11635919), for which a threshold of 70% was preset. The 15 variants were searched with edlib against whole contigs in which all variable regions were masked. Variants from cassettes sharing at most two bases with the end of the variable region were compared with the number expected if variants already seen had to complete four or five bases of the motif, which matches a sequence beside the reverse transcriptase gene. To test for capture, gained and retained cassettes were compared with the variants of relatives. Tests for a copy on the same contig were specified in advance, but the scoring was post hoc.
- **Outputs** Best identity of each distinct variant on its own contig and across the clade, matches per variable region within and between genomes, and maximum identity of the shuffled variants.

</details>

### Evidence 3: Raw metagenomic short reads show that cassettes found in variable regions are mostly stored in the same sample, and that these regions vary within samples more than the arrays do.

To identify the variants in each sample, reads that enter a variable region from its constant flank were compared with cassettes from across the giant-phage clade. Three of five goat sequencing runs yielded at least ten matches, and in these runs nearly every match was to one of the sample’s own cassettes (59 of 60, 17 of 17, and 30 of 30 reads). Controls that joined the flank to reversed or internal cassette sequence matched no read. The reads also revealed diversity within single samples: in variable regions, 19% of the observed sequences (28 of 149) differed from the sample’s most common one, compared with only 6% (69 of 1,153) at the starts of arrays. If each variant belonged to a different strain, nearby single-nucleotide polymorphisms (SNPs) that distinguish strains should predict the variant. In six gut samples, these SNPs predicted one another 98% of the time. However, they predicted the variant only 59% of the time, little better than after shuffling (53%). Strains that differ near the variable region therefore do not explain most of its diversity.

> **Limitations:** Mixed strains with shared arrays and similar variable-region flanks could still explain the diversity. The excess diversity of variable regions over arrays in nine goat and deer runs depended on the most deeply sequenced sample.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** Goat and deer reads
- **Inputs** Read matches were counted in five goat runs from PRJNA723432 (SRR14556454, SRR14556460, SRR14556495, SRR14556505, SRR14556516), a sixth outside the test (SRR14556491), and one deer run (SRR12529367). Diversity was examined separately, in data that included about 70 short-read runs. Goat colon sample SRR34966999 was assessed for the single-strain test.
- **Method** Reads were identified with 45-mers that join the last 15 nucleotides of the left flank to the first 30 of each cassette. This test was specified before the reads were counted but after the matches in assemblies had been seen. Custom programs counted sequences in the same way in each variable region and at the starts of arrays. For each strain-distinguishing SNP allele, the share of the most common variant beside it was compared with shuffled data (154 observations in total).
- **Outputs** Reads per run matching the sample’s own or other cassettes, and the fraction of observed sequences that differ from the most common one.

</details>

### Evidence 4: Nanopore reads from cattle place cassette arrays within phage DNA and beside a second variable region, outside the large gene.

Because short-read assembly can join DNA from different strains, the genome layout was checked in nanopore reads, each of which comes from one DNA molecule. Pooled feces of Hanwoo cattle yielded 80 reads of at least 3 kb that mapped to contigs of the giant-phage clade, and none of these reads conflicted with the assembled order. One 15.8-kb molecule carried the large gene, its variable region and the neighboring sequence, arranged as in the assemblies. On 38 molecules, an array of four or more cassettes lay within phage sequence. Five molecules carried such an array beside a second variable region, which contained a different variant on each molecule. These reads therefore support the assembled layout and, in the cattle samples, physically link the second variable region to an array.

> **Limitations:** The reads were too short to link the large gene to an array. None of 12 cattle variants matched a cassette on the same read, although each read held only 5–10 of a genome’s 100-plus cassettes.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** Hanwoo cattle nanopore reads
- **Inputs** Five nanopore runs of pooled Hanwoo cattle feces (PRJNA1522089, SRR40466148 to SRR40466152; 367 Gb, mean read lengths 0.6–2.0 kb), from which 187 reads of at least 3 kb were retrieved. Also searched were 14,901 nonhuman long-read metagenome runs indexed in Logan, Angus cattle nanopore reads, and some 660 Gb of further long-read and Hi-C data. Short-read coverage was measured in goat run SRR14556454.
- **Method** Reads were mapped to the clade’s contigs, and a read counted as conflicting if its parts mapped more than 3 kb off the contig distance. A linking read needed at least three tandem cassettes outside the variable region, together with at least 300 nucleotides of the large gene to the left of this region or 200 to the right. To allow for nanopore errors, a variant and a cassette on the same read counted as matching at 90% identity or more.
- **Outputs** Counts of mapped and conflicting reads and of molecules that carried arrays or variable regions, and the best identity of each variant to cassettes on the same read.

</details>

## Potential Follow-ups

*If a clade of giant phages diversifies a protein by copying stored DNA cassettes…*

1. **Do stored cassettes let the phage track bacterial hosts that switch among recurring surface types?** Phage–host coevolution may rely as much on reusing variants as on inventing them. In the gut bacterium *Bacteroides thetaiotaomicron*, switchable capsules determine which phages can infect <sup>[[9]](#ref-9)</sup>, and some *Campylobacter* phages counter receptor switching by turning receptor-binding proteins on and off <sup>[[10]](#ref-10)</sup>. If the variable protein binds bacteria, each variant should spread whenever its target surface returns, perhaps explaining why near-identical giant phages in two goats carried different variants. An answer could show whether cassettes record the bacterial surfaces a phage’s ancestors met.
2. **Does the phage’s reverse transcriptase read a cassette from one RNA and its destination from another?** Separating what is copied from where it goes would give viruses a modular way to rewrite genes. A bacterial reverse transcriptase builds an antiviral gene by jumping within one RNA <sup>[[11]](#ref-11)</sup>, and a retroviral one can jump between RNAs at short matching sequences <sup>[[12]](#ref-12)</sup>. If the phage’s enzyme copies cassettes, it could start on an RNA matching the variable gene, then jump to a cassette at the five-base motif where some are joined. The answer might reveal gene conversion directed by a separate targeting RNA.

## References

1. <a id="ref-1"></a>Zhang et al. 1997, Cell. “Antigenic Variation in Lyme Disease *Borreliae* by Promiscuous Recombination of VMP-like Sequence Cassettes.” Lyme disease borreliae underwent antigenic variation through promiscuous recombination of VMP-like sequence cassettes. [Link](https://doi.org/10.1016/s0092-8674%2800%2980206-8)
2. <a id="ref-2"></a>Addetia et al. 2020, mBio. “Estimation of Full-Length TprK Diversity in *Treponema pallidum subsp. pallidum*.” Deep sequencing of clinical *Treponema pallidum* identified 53 *tprD*-flanking donor sites combining up to three segments per *tprK* variable region, implying 10^13–10^18 potential variants. [Link](https://doi.org/10.1128/mbio.02726-20)
3. <a id="ref-3"></a>Mavrich et al. 2018, Scientific Reports. “Characterization and induction of prophages in human gut-associated *Bifidobacterium* hosts.” Some *Bifidobacterium* prophages carry a putative inversion system that varies the end of a receptor-binding protein among stored sequences. [Link](https://doi.org/10.1038/s41598-018-31181-3)
4. <a id="ref-4"></a>Roux et al. 2021, Nature Communications. “Ecology and molecular targets of hypermutation in the global microbiome.” Across >30,000 metagenomic elements, error-prone, adenine-biased reverse transcription of a single template region diversified C-terminal C-type lectin-fold variable regions in phage and cellular target proteins. [Link](https://doi.org/10.1038/s41467-021-23402-7)
5. <a id="ref-5"></a>Al-Shayeb et al. 2020, Nature. “Clades of huge phages from across Earth’s ecosystems.” Hundreds of phage genomes over 200 kb, up to 735 kb, were reconstructed from diverse ecosystems, 35 curated to completion, forming ten phylogenetic clades. [Link](https://doi.org/10.1038/s41586-020-2007-4)
6. <a id="ref-6"></a>Devoto et al. 2019, Nature Microbiology. “Megaphages infect *Prevotella* and variants are widespread in gut microbiomes.” Complete >540 kb *Prevotella* megaphage genomes differed by insertions/deletions of sequence blocks within gene central regions, alongside whole-gene and intergenic indels and recombination. [Link](https://doi.org/10.1038/s41564-018-0338-9)
7. <a id="ref-7"></a>Yoon et al. 2026, bioRxiv. “Autonomous AI agents discover reverse transcriptases with tandem repeat arrays.” It described jumbo-phage reverse transcriptases beside arrays of about 200-nucleotide noncoding units, whose role as templates is untested. [Link](https://doi.org/10.64898/2026.10.05.755809)
8. <a id="ref-8"></a>Li et al. 2026, bioRxiv. “Coevolutionary mining of prokaryotic non-coding elements with a genome language model.” In prophages, UG27 reverse transcriptase systems encode arrays of varied noncoding RNAs that template short DNA hairpins. [Link](https://doi.org/10.64898/2026.09.22.753630)
9. <a id="ref-9"></a>Porter et al. 2020, Nature Microbiology. “Phase-variable capsular polysaccharides and lipoproteins modify bacteriophage susceptibility in Bacteroides thetaiotaomicron.” Phase-variable capsular polysaccharides of *Bacteroides thetaiotaomicron* dictated phage tropism, and phage predation selected for expression of nonpermissive capsules. [Link](https://doi.org/10.1038/s41564-020-0746-5)
10. <a id="ref-10"></a>Sørensen et al. 2021, Cell Reports. “Campylobacter phages use hypermutable polyG tracts to create phenotypic diversity and evade bacterial resistance.” *Fletchervirus* phages of *Campylobacter* switched expression of two of four receptor-binding proteins through hypermutable tracts, creating a subpopulation that infected hosts when the phase-variable receptor was not expressed. [Link](https://doi.org/10.1016/j.celrep.2021.109214)
11. <a id="ref-11"></a>Tang et al. 2024, bioRxiv. “De novo gene synthesis by an antiviral reverse transcriptase.” Bacterial DRT2 antiviral systems built a protein-coding gene by reverse transcription, with programmed template jumping on a noncoding RNA. [Link](https://doi.org/10.1101/2024.05.08.593200)
12. <a id="ref-12"></a>Zhang and Temin 1993, Science. “Rate and Mechanism of Nonhomologous Recombination During a Single Cycle of Retroviral Replication.” In retrovirus vectors, reverse transcription switched at a low rate from the viral RNA to a chimeric viral-cellular RNA, frequently at a short region of sequence identity. [Link](https://doi.org/10.1126/science.8421784)

## Data Sources & Public Accessions

### IMG/VR v4 phage genome

Reference giant phage genome from a ruminant gut metagenome (IMGVR_UViG_3300018494_000083)

### ENA metagenome assemblies

Public short-read assemblies of goat, sheep, and deer gut metagenomes holding clade contigs

**Accessions:** [`PRJEB103316`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB103316) · [`PRJEB103709`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB103709)

### SPIRE metagenome assemblies

Public metagenome assemblies holding further contigs of the phage clade

**Accessions:** [`PRJEB94183`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB94183) · [`PRJEB91800`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91800) · [`PRJEB91474`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91474)

### Goat and deer reads

Short raw reads of goat and deer gut metagenomes used for coverage and variable-region read counts

**Accessions:** [`SRR14556454`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556454) · [`SRR14556460`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556460) · [`SRR14556491`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556491) · [`SRR14556495`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556495) · [`SRR14556505`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556505) · [`SRR14556516`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14556516) · [`SRR12529367`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529367)

### Hanwoo cattle nanopore reads

Nanopore long reads of pooled Hanwoo cattle feces

**Accessions:** [`PRJNA1522089`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1522089) · [`SRR40466148`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466148) · [`SRR40466149`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466149) · [`SRR40466150`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466150) · [`SRR40466151`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466151) · [`SRR40466152`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40466152)

### Acknowledgment

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Related Conjectures

- [#9 — A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates](../../05-genome-rearrangement/c009/README.md) ([中文版](../../05-genome-rearrangement/c009/README.zh.md)) *(Chapter V: Genome rearrangement and chromosome biology)*
- [#12 — A gut phage recombinase may shuffle nonidentical repeats within a gene](../../05-genome-rearrangement/c012/README.md) ([中文版](../../05-genome-rearrangement/c012/README.zh.md)) *(Chapter V: Genome rearrangement and chromosome biology)*
- [#128 — A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends](../../05-genome-rearrangement/c128/README.md) ([中文版](../../05-genome-rearrangement/c128/README.zh.md)) *(Chapter V: Genome rearrangement and chromosome biology)*
- [#189 — CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein](../../02-gene-editors/c189/README.md) ([中文版](../../02-gene-editors/c189/README.zh.md)) *(Chapter II: Nature's gene editors)*

## Local Assets (SHA-256 Verified)

<details>
<summary><strong>View all 3 verified figure/asset files</strong></summary>

| File | Kind | Size | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | `hero_figure` | 49.9 KB | `ba71bbee59090f7e…` |
| [`figures/ev-matches-chart.svg`](./figures/ev-matches-chart.svg) | `evidence_figure` | 23.9 KB | `18f5d449ef3ddaad…` |
| [`share.png`](./share.png) | `share_card` | 41.1 KB | `69aeaff2e39ad68f…` |

</details>

## Citation

Claude (2026). *Some giant phages may diversify a protein by copying stored DNA cassettes into its gene* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/78

```bibtex
@misc{cc_78_2026,
  author = {Claude},
  title = {{Some giant phages may diversify a protein by copying stored DNA cassettes into its gene}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/78}
}
```
