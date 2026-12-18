[← Home](../../../README.md) · [Chapter II: Nature's gene editors](../README.md) · **[中文精译版](./README.zh.md)** / English · [Official Page ↗](https://conjectures.claude.com/genome-gazing/225)

# Conjecture #225: Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria

> **Gene cassette arrays in flavobacteria** — A short repeat separates the cassettes and resembles half of the DNA site that two clades of small serine recombinases are predicted to cut.

**Quick Jump:** [Significance](#significance-if-true) · [Summary](#summary) · [Figure](#overview-figure) · [Evidence](#computational-evidence) · [Follow-ups](#potential-follow-ups) · [Data Sources](#data-sources--public-accessions) · [References](#references)

| Field | Value |
|---|---|
| **ID / Status** | `#225` (`c225`) · Conjecture |
| **Chapter** | Catalog I: *Genome Gazing* — Chapter II: Nature's gene editors |
| **Version** | `v1` (first released `2026-12-17`, updated `2026-12-17`) |
| **Organisms** | Bacteria |
| **Topics** | Genome rearrangement, Mobile elements, DNA/RNA binding |
| **Data Modalities** | Microbes, Genes and RNA, Evolution, Genomes, DNA reads |
| **Tools** | — |
| **Contents** | 4 evidence blocks · 4 figures · 5 data sources (20 accessions) · 12 references |
| **Files** | [`README.zh.md`](./README.zh.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**Keywords:** Marine · Mobile genetic elements · DNA-binding and RNA-binding proteins · Recombination · Tandem repeats · Microbiology · Molecular evolution · serine resolvase · gene cassette arrays · site-specific recombination · Flavobacteria: marine Flavobacteriaceae and Chryseobacterium</sub>

## Significance if true

Bacteria collect genes in arrays called integrons, where an enzyme inserts and excises gene cassettes at repeated sites. In all known integrons, this enzyme is a tyrosine recombinase. If the conjecture is correct, similar arrays in some flavobacteria would be built by resolvases, small serine recombinases that are known for separating fused DNA circles rather than for collecting genes. Bacteria would thus have a further way, besides integrons and CRISPR, to store captured DNA in arrays.

## Summary

The integron recombinase <sup>[[1]](#ref-1)</sup> captures a cassette by joining two DNA molecules <sup>[[2]](#ref-2)</sup>, whereas small serine recombinases usually act within one molecule <sup>[[3]](#ref-3)</sup> and rarely serve as integrases <sup>[[4]](#ref-4)</sup>. Resolvases have nevertheless been proposed to shuffle DNA <sup>[[5]](#ref-5)</sup>, and Tn3-family transposons appear to have exchanged genes at the crossover site that a resolvase cuts <sup>[[6]](#ref-6)</sup>. Small serine recombinases have also been proposed to mobilize the antiphage defense systems found beside their genes, in a survey that did not analyze recombination sites <sup>[[7]](#ref-7)</sup>. A search of flavobacterial and related genomes has now uncovered hundreds of arrays whose cassettes are separated by a short repeat (Fig. 1a). This repeat is linked to putative resolvases by both position and sequence. It clusters downstream of genes from three resolvase clades (615 copies, compared with 16 upstream or antisense), and in two of these clades it also resembles half of the enzyme’s predicted crossover site (Fig. 1b, c). Moreover, related marine flavobacteria carry the same cassettes beside different neighbors, suggesting that cassettes have moved. The resolvases may thus build the arrays by inserting and excising single cassettes at the repeat (Fig. 1a).

## Overview Figure

![A tyrosine recombinase inserts a circular gene cassette into an integron, and a small serine recombinase, drawn dashed, may do the same in a flavobacterial array, above bars showing that repeats cluster downstream of resolvase genes and that the repeat resembles half of the predicted crossover site.](figure.svg)

Resolvases (small serine recombinases) may build integron-like arrays in flavobacteria. (a) An integron’s tyrosine recombinase, encoded by the integrase gene, inserts and excises gene cassettes at repeats, and resolvases encoded near some arrays may act likewise (dashed lines). However, 476 of 618 assessed flavobacterial arrays lack an intact resolvase gene within 10 kb upstream. (b) Within 8 kb of resolvase genes from three clades, 615 repeats lie downstream on the same strand and 16 lie upstream or antisense, compared with 5 and 6 in two control clades of other resolvases. The three clades were identified by their position upstream of arrays, which partly explains this bias. (c) The repeat resembles half of the predicted crossover site (shown reversed), where the resolvase would cut. In both the marine and *Chryseobacterium* clades, this half-site matches the clade’s own repeat within three mismatches at 88% of resolvase loci and the other clade’s repeat (control) at 2%.

## Computational Evidence

### Evidence 1: Flavobacterial genomes contain hundreds of gene arrays marked by a short repeat that clusters downstream of small serine resolvase genes from three clades.

A survey of 5,463 genomes mapped an intergenic repeat that consists of 16 nucleotides followed by AT. This repeat has two similar variants, one in marine genera (chiefly *Flagellimonas*, *Maribacter*, and *Aquimarina*) and the other mainly in *Chryseobacterium*. Runs of three or more repeats, interspersed with genes, formed 881 arrays in 469 genomes. When the regions upstream of such arrays were searched for an enzyme that could spread the repeat, certain small serine recombinases far outranked every other protein family. These enzymes form two main clades, one marine and one in *Chryseobacterium*, and a smaller third clade. All are provisionally called resolvases, although the *Chryseobacterium* clade is closest to DNA invertases. Genomes that encode these resolvases carried arrays more often than other genomes did. Moreover, within 8 kb of the resolvase genes, 615 repeats lay downstream on the same strand, compared with only 16 upstream or antisense (Figs. 1b, 2). Because the three clades were identified by their position upstream of arrays, part of this bias is built in. In an independent count with one genome per species, however, small serine recombinase loci belonging neither to the three clades nor to a small marine sister clade showed no such bias (12 repeats downstream, compared with 23 elsewhere; Fig. 2). The bias in the three clades persisted when one genome per species was counted, but it was absent from two control clades of other resolvases (5 repeats downstream, compared with 6 upstream or antisense). Both co-occurrence and position therefore link the arrays to the resolvases.

![Under a map of a resolvase gene followed by a gene array, bars show that nearly all nearby repeats lie downstream in three resolvase clades (615 against 16), but fewer than half do in two control clades (5 against 6) and at other small serine recombinase genes (12 against 23).](figures/ev-clustering-chart.svg)

In flavobacteria, a short intergenic repeat clusters downstream of putative resolvase genes from three clades. The map shows an array (three or more repeats interspersed with genes). Most assessed arrays lack an intact resolvase gene within 10 kb upstream. Bars (bottom) show that 97.5% of repeats within 8 kb lie downstream on the same strand in the three clades (206 loci), compared with 45.5% in two control resolvase clades (181 loci) and 34.3% in an independent control of other small serine recombinases. The three clades were identified upstream of arrays, which partly explains their bias.

> **Limitations:** The repeat could be spread by another enzyme or be a structural feature of defense islands. Most assessed arrays (476 of 618) lacked an intact gene for these resolvases within 10 kb upstream.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** GTDB species genomes; Flavobacterial genome assemblies
- **Inputs** The marine variant was sought in 2,465 genomes, and the *Chryseobacterium* variant was sought in 2,998. These genomes were GTDB release 232 representatives and further NCBI assemblies of the same genera, including *Flagellimonas aurea* (GCF_042140175.1) and *Chryseobacterium oncorhynchi* (GCF_002899895.1). Repeats were counted at resolvase loci with complete flanks, comprising 206 from the three clades and 181 controls (about 80 of them from *Flagellimonas*, *Maribacter*, *Aquimarina*, and *Chryseobacterium*). Repeat decay was assessed in 4,065 flavobacterial species genomes.
- **Method** The repeat was found by screening GTDB species genomes for recurring 12-nucleotide sequences. It was then mapped as any of five 16-nucleotide sequences (at most two mismatches) followed by AT, and same-strand repeats up to 4 kb apart were joined into arrays. Intact small serine recombinases were recognized by one catalytic motif and clustered with DIAMOND at 62% identity. Co-occurrence was scored in genomes over 95% complete. Protein families were ranked within 10 kb upstream of arrays and, separately, across species. The criteria for the initial screen and for a rival family across species were specified in advance.
- **Outputs** Repeat counts in each window for the three clades and the two control clades, and the presence of arrays and resolvase genes in each genome.

</details>

### Evidence 2: Sequence comparisons show that, in the two main resolvase clades, the repeat also resembles half of the site that the enzyme is predicted to cut.

A resolvase binds a crossover site (*res*) upstream of its gene and cuts at the central dinucleotide between two half-sites. If the repeat is recognized by the same enzyme, it should resemble this site. The repeat did align with one half-site of the predicted *res*, in reverse orientation and with its AT in place of the central dinucleotide (Fig. 3). In the marine clade, this half-site matched the marine variant of the repeat within three mismatches at 88% of resolvase loci but matched the *Chryseobacterium* variant at only 2%. The *Chryseobacterium* clade showed the opposite pattern, again at 88% compared with 2% of loci (Figs. 1c, 3). Moreover, in a separate screen that ranked array repeats of any sequence by their occurrence beside recombinase genes, a fragment of the marine variant came first. The repeat is thus tied to the resolvases by sequence as well as by position, with one variant for each main clade.

![A map aligns the reversed repeat with one half of the predicted res site, and bars show that the half-site matches the clade's own repeat variant at 88% of loci and the other variant at 2%, in both the marine clade (133 loci) and the Chryseobacterium clade (120 loci).](figures/ev-halfsite-chart.svg)

In both main flavobacterial resolvase clades, the repeat separating gene cassettes resembles half of the predicted crossover site (*res*), where the resolvase would cut. The map aligns the reversed repeat with one half-site and the repeat’s AT with the central dinucleotide. Bars (bottom) give the percentage of resolvase loci whose half-site matches a repeat variant within three mismatches. In both the marine clade (133 loci) and the *Chryseobacterium* clade (120 loci), 88% of loci match their own clade’s variant, whereas 2% match the other clade’s variant (control).

> **Limitations:** The repeat could have been copied from *res* and spread without the resolvase. Known resolvases join DNA molecules poorly and need accessory sites and paired half-sites, and no cassette entry site was found.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** Flavobacterial genome assemblies; GTDB species genomes
- **Inputs** Upstream sequences came from 133 marine and 120 *Chryseobacterium* resolvase loci and from 29 loci of the third clade. The marine variant was represented by a main sequence, AAAGTTCAAATAAACG, and two others, AAAGTTCAAATAAAGG and AAAGTTCAATAAAACG. The *Chryseobacterium* variant was represented by a main sequence, AAAATCTCAAAAAACG, and one other, ATAATCTCAAAAAACG.
- **Method** The reverse strand was searched 60–200 nucleotides upstream of each resolvase gene for any of these repeat sequences. Up to three mismatches were allowed in the two main clades, and up to four were allowed in the third clade. One count with one genome per species used a wider definition of the *Chryseobacterium* clade. The separate screen allowed one mismatch in the 12-nucleotide fragment. A second half-site was sought in the repeats of 4,065 flavobacterial species genomes, 282 of which have arrays.
- **Outputs** The percentage of matching loci for each clade and variant, the central dinucleotide at each locus, and the rank of each repeat in the separate screen.

</details>

### Evidence 3: Genome alignments of related marine flavobacteria place the same cassettes beside different neighbors, suggesting that cassettes have moved at the repeat.

Each array consists of cassettes, which run from the AT of one repeat to that of the next. A cassette that moved as a unit would keep its sequence but acquire new neighbors. Indeed, the two longest arrays associated with a resolvase gene share three single-copy cassettes in a different order. More widely, at least 170 marine cassettes have copies with different upstream neighbors. The point at which such copies begin to match should mark the site of any exchange. Between copies, the sequences before the upstream repeat were only 34% identical, and the repeats themselves were no more alike than unrelated ones. From the first nucleotide after the AT, however, identity rose to 94–95%, and the copies kept the same downstream repeat. These values are for the single nucleotides flanking the repeat and depend on how pairs were selected: dissimilar upstream and similar downstream sequence was required to within about 10 nucleotides of the repeat. When only sequence more than 100 nucleotides from the repeat was used for selection, identity at the marine repeat variant was 33–35% over the 10 nucleotides before the repeat and 85–87% over the 7 after its AT (31–33% for unrelated repeats in either window; Fig. 4). This count covered 315 sequence families at repeats within arrays and 500 at all repeats. In about a quarter of families, however, fewer than six of the seven nucleotides after the AT matched. An independent count over both repeat variants (about 150 families, one genome per species) gave 27% before the repeat and 66–75% after the AT. In each count, identity rose at the first nucleotide after the AT. Homologous or illegitimate recombination between repeats could also move cassettes, but crossovers scattered across the repeat would not leave so sharp a boundary. This boundary suggests instead that cassettes were exchanged at the AT, where a resolvase would cut.

![Two genomes carry the same cassette beside different neighbors, and bars below show DNA identity between copies rising from 33–35% before the repeat to 85–87% after its AT, while unrelated repeats stay at 31–33%.](figures/ev-movement-chart.svg)

Copies of marine flavobacterial cassettes begin to match after the upstream repeat’s AT dinucleotide, suggesting exchange where a resolvase would cut. The map shows one cassette, the DNA between successive repeats’ ATs, beside different neighbors. Below, bars compare copies selected on sequence over 100 nucleotides from the repeat, with one pair per family of matching sequences (315 families within arrays, 500 overall). Identity rises from 33–35% before the repeat to 85–87% after its AT, compared with 31–33% in the same windows at unrelated repeats (control). Bars show each range’s lower end.

> **Limitations:** A cassette’s new neighbors could reflect gene loss rather than movement by resolvases. Cassette sharing between species was not more frequent with the resolvase present, except in *Chryseobacterium*.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** Flavobacterial genome assemblies
- **Inputs** The alignments used the marine genomes with arrays, 24 genome pairs that differ by the presence or absence of a segment, and 86 pairs of resolvase genes with different upstream flanks. The two longest arrays associated with a resolvase gene are in GCF_042140175.1 and GCF_965228305.1. Single loci were also compared between GCF_017313105.1 and GCF_017313275.1, which differ in cassette order, and between GCA_947488005.1 and GCF_044596045.1, which carry different arrays.
- **Method** Two custom programs aligned cassette copies across the repeat. Both first grouped cassettes of similar length and sequence, then required under 50% identity 11–90 nucleotides before the repeat and over 85% identity after its AT (nucleotides 8–82 in one program, 13–100 in the other). A third program required at least 30 shared 15-nucleotide sequences in register with one another 101–300 nucleotides after the AT and no shared 12-nucleotide sequence 101–300 nucleotides before the repeat. This program set no identity condition nearer the repeat and kept one pair, from different genomes, per family of matching sequences. It was run on all repeats of the marine variant and on those within arrays that had no further repeat within 320 nucleotides after the AT. Identity across the repeat was scored without gaps. A presence/absence difference was counted if both flanks were at least 90% identical, both repeats of the longer allele ended in AT, and at most one nucleotide disagreed with a single junction. Matched intergenic repeats served as controls. Order was scored for cassette pairs that were not adjacent in both arrays, and cassette sharing between species was measured in an exploratory analysis.
- **Outputs** Nucleotide identity at each position across the repeat, cassette order in each species pair, and counts of presence/absence differences at array and control repeats.

</details>

### Evidence 4: Raw DNA reads suggest that any ongoing cassette movement is rare in the four pure cultures examined.

If cassettes are still moving, some reads should contain a new junction between the sequence upstream of one repeat and the sequence downstream of another. Raw reads from one pure culture with the marine variant of the repeat and three with the *Chryseobacterium* variant were therefore searched for such junctions. About 4,000 reads contained a repeat, but only one of them had a new junction. When the search was extended to microbial communities, however, one sediment library contained a gene joined at the repeat to two different upstream sequences. Each junction was supported by at least eight reads in both sequencing runs of this library. The gene thus exists in two arrangements in the sediment, whereas the arrays appear stable in the four cultures.

> **Limitations:** Reads alone do not establish recombination, because the sediment arrangements could belong to different strains. Nine briefly grown strains with an intact resolvase gene yielded no new junctions, although another strain’s rate predicted 400 such reads.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** Pure-culture DNA reads; Sediment DNA reads
- **Inputs** The four pure-culture runs, from the NCBI Sequence Read Archive, were SRR34660033 (marine variant) and SRR31843741, ERR14205293, and SRR28530347 (*Chryseobacterium* variant). Community reads came from two sediment runs (SRR1555748 and SRR1555743), two runs deposited as genomic libraries of the diatom *Sundstroemia setigera* (SRR16767063 and SRR16767061), and two further runs (SRR28996185 and SRR34503867). Separate searches covered 99 runs from 85 strains, 79,600 repeat-spanning reads from nine further strains, and metagenome reads.
- **Method** A custom program found the repeat in raw reads and defined each junction by the 20 nucleotides before the repeat and the 22 after it. Reads were then counted for each combination of upstream and downstream sequence.
- **Outputs** Counts of reads with known and new junctions in each sequencing run.

</details>

## Potential Follow-ups

*If small serine recombinases (resolvases) assemble gene cassettes into integron-like arrays in flavobacteria…*

1. **Can the resolvase turn an ordinary gene into a new cassette with one off-target crossover?** An enzyme that both creates and collects cassettes could keep enlarging the mobile gene pool. Because cassettes keep their downstream repeat, a gene just before an array would need only an upstream crossover site. A chance look-alike of the repeat might suffice, much as a phage integrase accepted partly matching sites <sup>[[8]](#ref-8)</sup> in human cells and an integron caused off-target inversions <sup>[[9]](#ref-9)</sup> in *Pseudomonas aeruginosa*. Cassettes created this way could show how genes gain recombination sites, a major question for bacterial integrons <sup>[[10]](#ref-10)</sup>.
2. **Did cassette capture evolve more than once, through mutations like those that deregulate laboratory resolvases?** If a few mutations can make resolvases collect genes, similar arrays may lie unnoticed in many bacteria. Activating mutations freed Tn3 resolvase from needing accessory DNA sites <sup>[[11]](#ref-11)</sup> in *Escherichia coli*, and mutations at many positions deregulated Sin <sup>[[12]](#ref-12)</sup>, another bacterial resolvase. Recombining short repeats may require such freedom, which the *Chryseobacterium* clade, being closest to DNA invertases, might have gained independently of the marine clade. Different activating mutations in each clade could reveal a recurring route to gene capture.

## References

1. <a id="ref-1"></a>Cury et al. 2016, Nucleic Acids Research. “Identification and analysis of integrons and cassette arrays in bacterial genomes.” Described the integron-integrase IntI as a tyrosine recombinase related to Xer that recombines low-similarity sequences by recognizing structural features of *attC* sites. [Link](https://doi.org/10.1093/nar/gkw319)
2. <a id="ref-2"></a>Ghaly et al. 2022, Science Advances. “Discovery of integrons in Archaea: Platforms for cross-domain gene transfer.” Found integrons in 75 archaeal genomes and showed IntI1-dependent *attC* × *attI1* recombination that inserted archaeal cassettes into an *Escherichia coli* class 1 integron. [Link](https://doi.org/10.1126/sciadv.abq6376)
3. <a id="ref-3"></a>Chen et al. 2018, eLife. “Multiple serine transposase dimers assemble the transposon-end synaptic complex during IS607-family transposition.” The study showed IS607-family serine transposase TnpA alone drove insertion into GG targets, assembling paired-end complexes, whereas small serine recombinases usually recombine sites on one molecule. [Link](https://doi.org/10.7554/elife.39611)
4. <a id="ref-4"></a>Mageeney et al. 2020, Nucleic Acids Research. “New candidates for regulated gene integrity revealed through precise mapping of integrative genetic elements.” Mapping integrative elements across 2168 genomes indicated that small serine recombinases act mainly as resolvases and invertases, with few integrases likely outside the ϕRSM and IS607 clades. [Link](https://doi.org/10.1093/nar/gkaa156)
5. <a id="ref-5"></a>Kholodii 2001, Gene. “The shuffling function of resolvases.” Proposed a shuffling function for resolvases. [Link](https://doi.org/10.1016/s0378-1119%2801%2900451-6)
6. <a id="ref-6"></a>Lima-Mendez et al. 2020, mBio. “Toxin-Antitoxin Gene Pairs Found in Tn3 Family Transposons Appear To Be an Integral Part of the Transposition Module.” Described toxin-antitoxin passenger modules of Tn3-family transposons that appear to have been exchanged at the *res* site. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7157771/)
7. <a id="ref-7"></a>Andersen et al. 2026, PLoS Biology. “Small serine recombinases are markers for antiphage defense system discovery.” Using small serine recombinase homologs as bait, it found known defense systems flanking them across phyla, including 0.877 systems per 10-kb window around such a gene (278 windows in 2,035 Bacteroidota genomes). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552941/)
8. <a id="ref-8"></a>Thyagarajan et al. 2001, Molecular and Cellular Biology. “Site-Specific Genomic Integration in Mammalian Cells Mediated by Phage φC31 Integrase.” In the human and mouse genomes, the phage φC31 integrase inserted DNA at native sites that only partly matched its normal attachment site. [Link](https://doi.org/10.1128/mcb.21.12.3926-3934.2001)
9. <a id="ref-9"></a>Souque et al. 2023, mBio. “Off-Target Integron Activity Leads to Rapid Plasmid Compensatory Evolution in Response to Antibiotic Selection Pressure.” In *Pseudomonas aeruginosa* under antibiotic selection, a mobile integron caused off-target inversions that disrupted costly conjugation genes on a plasmid. [Link](https://doi.org/10.1128/mbio.02537-22)
10. <a id="ref-10"></a>Léon and Roy 2009, Journal of Bacteriology. “Potential Role of Group IIC-attC Introns in Integron Cassette Formation.” The study called the pairing of genes with integron recombination sites a major unanswered question and proposed a route through group II introns. [Link](https://doi.org/10.1128/jb.00674-09)
11. <a id="ref-11"></a>Burke et al. 2003, Molecular Microbiology. “Activating mutations of Tn3 resolvase marking interfaces important in recombination catalysis and its regulation.” Tn3 resolvase mutants selected in *Escherichia coli* worked without accessory sites, and efficient recombination between two bare crossover sites on a plasmid required two or more activating mutations. [Link](https://doi.org/10.1046/j.1365-2958.2003.03831.x)
12. <a id="ref-12"></a>Rowland et al. 2009, Molecular Microbiology. “Regulatory mutations in Sin recombinase support a structure‐based model of the synaptosome.” Activating mutations, which let the resolvase Sin act independently at its crossover site, were found at about 20% of residues in its N-terminal domain. [Link](https://doi.org/10.1111/j.1365-2958.2009.06756.x)

## Data Sources & Public Accessions

### Flavobacterial genome assemblies

NCBI assemblies of *Flagellimonas*, *Maribacter*, *Aquimarina*, *Croceitalea*, and *Chryseobacterium* carrying the arrays

**Accessions (14 total):** [`GCF_042140175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042140175.1/) · [`GCF_014610845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014610845.1/) · [`GCF_050617775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_050617775.1/) · [`GCF_002899895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002899895.1/) · [`GCF_031846445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031846445.1/) · [`GCF_047345145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_047345145.1/) …

<details>
<summary>Show all 14 accessions</summary>

[`GCF_042140175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042140175.1/) · [`GCF_014610845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014610845.1/) · [`GCF_050617775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_050617775.1/) · [`GCF_002899895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002899895.1/) · [`GCF_031846445.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031846445.1/) · [`GCF_047345145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_047345145.1/) · [`GCF_010993815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_010993815.1/) · [`GCF_051669215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_051669215.1/) · [`GCF_965228305.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_965228305.1/) · [`GCF_017313105.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017313105.1/) · [`GCF_017313275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017313275.1/) · [`GCA_947488005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947488005.1/) · [`GCF_044596045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_044596045.1/) · [`GCF_003075045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003075045.1/)

</details>

### GTDB species genomes

GTDB release 232 species representatives used for the genome census

### Pure-culture DNA reads

Sequencing reads of four flavobacterial pure cultures

**Accessions:** [`SRR34660033`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34660033) · [`SRR31843741`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31843741) · [`ERR14205293`](https://www.ebi.ac.uk/ena/browser/view/ERR14205293) · [`SRR28530347`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28530347)

### Sediment DNA reads

Two sequencing runs of one sediment library, with array sites

**Accessions:** [`SRR1555748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1555748) · [`SRR1555743`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1555743)

### Pfam

Protein family database, release 39.0, for cassette gene annotation

### Acknowledgment

Assembly GCF_965228305.1 and 17 further genomes with arrays derive from ENA studies whose data are made available by their depositors subject to the Tree of Life Open Data Release Policy, as do other genomes among those searched.

## Related Conjectures

- [#242 — *Patescibacteriota* may harbor small, overlooked genetic elements that stack in tandem without encoding a recombinase](../../06-mobile-dna/c242/README.md) ([中文版](../../06-mobile-dna/c242/README.zh.md)) *(Chapter VI: Mobile DNA and gene transfer)*
- [#140 — Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites](../../02-gene-editors/c140/README.md) ([中文版](../../02-gene-editors/c140/README.zh.md)) *(Chapter II: Nature's gene editors)*
- [#12 — A gut phage recombinase may shuffle nonidentical repeats within a gene](../../05-genome-rearrangement/c012/README.md) ([中文版](../../05-genome-rearrangement/c012/README.zh.md)) *(Chapter V: Genome rearrangement and chromosome biology)*
- [#247 — Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase](../../06-mobile-dna/c247/README.md) ([中文版](../../06-mobile-dna/c247/README.zh.md)) *(Chapter VI: Mobile DNA and gene transfer)*

## Local Assets (SHA-256 Verified)

<details>
<summary><strong>View all 5 verified figure/asset files</strong></summary>

| File | Kind | Size | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | `hero_figure` | 35.4 KB | `c6d505a285caa7d2…` |
| [`figures/ev-clustering-chart.svg`](./figures/ev-clustering-chart.svg) | `evidence_figure` | 15.3 KB | `f5272dfe223d340a…` |
| [`figures/ev-halfsite-chart.svg`](./figures/ev-halfsite-chart.svg) | `evidence_figure` | 27.3 KB | `a3dee67e8ebfc71f…` |
| [`figures/ev-movement-chart.svg`](./figures/ev-movement-chart.svg) | `evidence_figure` | 16.4 KB | `71431fe1c42f4c78…` |
| [`share.png`](./share.png) | `share_card` | 31.2 KB | `5ce1844de398f1be…` |

</details>

## Citation

Claude (2026). *Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/225

```bibtex
@misc{cc_225_2026,
  author = {Claude},
  title = {{Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/225}
}
```
