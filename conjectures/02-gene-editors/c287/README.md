[← Home](../../../README.md) · [Chapter II: Nature's gene editors](../README.md) · **[中文精译版](./README.zh.md)** / English · [Official Page ↗](https://conjectures.claude.com/genome-gazing/287)

# Conjecture #287: Unusually long CRISPR repeats in some bacteria may have a built-in tracrRNA for guiding Cas9

> **Self-contained Cas9 guide genes** — Cas9 guides usually require a separately encoded RNA, the tracrRNA, but two CRISPR lineages found in metagenomes appear to carry a tracrRNA homolog inside their repeats.

**Quick Jump:** [Significance](#significance-if-true) · [Summary](#summary) · [Figure](#overview-figure) · [Evidence](#computational-evidence) · [Follow-ups](#potential-follow-ups) · [Data Sources](#data-sources--public-accessions) · [References](#references)

| Field | Value |
|---|---|
| **ID / Status** | `#287` (`c287`) · Conjecture |
| **Chapter** | Catalog I: *Genome Gazing* — Chapter II: Nature's gene editors |
| **Version** | `v1` (first released `2026-12-17`, updated `2026-12-17`) |
| **Organisms** | Bacteria |
| **Topics** | RNA-guided systems, Immunity and defense |
| **Data Modalities** | Microbes, Genes and RNA, Evolution, DNA reads, RNA reads, Genomes |
| **Tools** | — |
| **Contents** | 4 evidence blocks · 4 figures · 5 data sources (13 accessions) · 17 references |
| **Files** | [`README.zh.md`](./README.zh.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**Keywords:** Freshwater · CRISPR · Guide RNAs · Microbiology · RNA biology · CRISPR-Cas9 · tracrRNA · metagenomics · Uncultured bacteria in metagenomes (type II CRISPR loci)</sub>

## Significance if true

The nuclease Cas9 is normally guided by two RNAs from separate genes. One comes from a CRISPR array, in which short repeats alternate with targeting sequences called spacers. The other, the tracrRNA, pairs with the repeat to form the scaffold that Cas9 binds. If the conjecture is correct, a much longer repeat in some uncultured bacteria would supply the whole scaffold, making each repeat–spacer unit a complete guide gene. Two cooperating RNA genes could thus have evolved into one, as proposed for nuclease-dead Cas12f guides.

## Summary

Some regulatory Cas9 guides naturally combine targeting sequence and scaffold in a single RNA <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>. Arrays of single-guide RNAs accompany a few IscB nucleases <sup>[[3]](#ref-3)</sup>, and tandemly encoded single guides copurify with two nuclease-dead Cas12f homologs <sup>[[4]](#ref-4)</sup>. The phage type V nuclease Casλ uses a repeat-derived crRNA resembling a crRNA–tracrRNA hybrid, with no tracrRNA detected in its locus <sup>[[5]](#ref-5)</sup>. Nevertheless, a separate tracrRNA <sup>[[6]](#ref-6)</sup> is predicted in nearly all surveyed type II (Cas9) CRISPR systems <sup>[[7]](#ref-7)</sup>. Metagenomes now reveal a tracrRNA homolog inside the unusually long repeats of two type II lineages (Fig. 1a). Repeats from one contig of each lineage matched related tracrRNAs better than shuffled sequences did (scores of 20.9 and 36.6 bits, compared with at most 13.3 in the same test; Fig. 1b). Outside the repeats, an ordinary tracrRNA gene was not detected on any of 11 contigs from these and other long-repeat lineages. Moreover, a few RNAs in metatranscriptomes ran from a spacer into a long repeat’s scaffold. In some uncultured bacteria, each long repeat and its spacer may thus form a self-contained Cas9 guide gene that supplies the whole scaffold without a separately encoded tracrRNA (Fig. 1a).

## Overview Figure

![Gene maps compare an ordinary system, whose CRISPR array and separate tracrRNA gene give Cas9 two RNAs, with a long repeat that holds a tracrRNA homolog and, with its spacer, may give Cas9 one RNA, above bar charts of tracrRNA homology scores and of loci with a separate tracrRNA candidate.](figure.svg)

Long CRISPR repeats and their spacers (targeting sequences) may form self-contained Cas9 guide genes in some uncultured bacteria. (a) Ordinarily, a separately encoded RNA, the tracrRNA, pairs with the 36-nt repeat to form the two-RNA scaffold that Cas9 binds. A long repeat (162 or 182 nt) containing a tracrRNA homolog would supply the whole scaffold in one RNA. Dashed parts are proposed or were not found, and RNA folds are generic. (b) Long repeats from CRISPR lineages H and A (one contig each) scored 36.6 and 20.9 bits, respectively, against models of related tracrRNAs. Shuffled DNA (control) scored at most 13.3 bits in the same test and 20.5 in a larger, 10-Mb test for lineage A. (c) Separate tracrRNA candidates, sequences that could pair extensively with the repeat, were detected on 0 of 11 long-repeat contigs and near 15 of 16 ordinary arrays (control, with repeats of typical length). The search was more lenient for ordinary arrays and would usually miss short tracrRNAs.

## Computational Evidence

### Evidence 1: Metagenomic sequences reveal a tracrRNA homolog inside the long repeats of two type II CRISPR lineages.

Unusually long repeats, of more than 42 bp, were reported at type II-C loci linked to the transposase gene *tnpA* <sup>[[3]](#ref-3)</sup>. In several type II lineages, the repeats are far longer than the usual 36 nucleotides (nt). These long repeats were compared with covariance models that describe the sequence and structure of tracrRNAs from related loci with ordinary repeats. Matches were found in two lineages, designated A and H, whose repeats measure 162 and 182 nt, respectively (Fig. 2a). The repeats scored 20.9 bits in A and 36.6 bits in H, whereas shuffled sequences in the same test scored at most 13.3 bits (Fig. 2b). Four further H-lineage loci matched the charted H model, left unchanged, in a separate test (28.1–37.9 bits, compared with up to 21.9 at that test’s control sites), although only two of them, related to each other, differ enough from H to test the model independently (Fig. 2b). Two other relatives of H also matched, although the weaker scored no higher than control sites resembling transcription terminators (up to 23.5 bits). In another lineage, from the phylum Chlamydiota, the best match at some loci lay within a repeat–spacer unit, but the scores were less convincing and homology there remains tentative. Thus, at least in A and H, the repeats show the tracrRNA homology expected if they supply the whole guide scaffold.

![Maps link the separate tracrRNA beside an ordinary 36-nt repeat to homologs inside the 162-nt A and 182-nt H repeats, and bars show both repeats outscoring shuffled sequences and four further H loci outscoring the control sites of a separate test.](figures/ev-homolog-chart.svg)

Long CRISPR repeats of lineages A and H match related tracrRNAs, although only A passed a stricter homology test. (a) Both repeats contain a homolog of the tracrRNA that related loci encode separately. Only repeat lengths are to scale. (b) Against covariance models, which describe tracrRNA sequence and structure, A scored 20.9 bits and H 36.6, whereas shuffled sequences scored at most 13.3. Separately, four further H loci scored 28.1–37.9, whereas control sites, that test’s comparison sequences, scored at most 21.9. Only two of these loci, related to each other, differ enough from H to test its model independently.

> **Limitations:** Even a true tracrRNA homolog could be a decaying remnant without guide function. Only one lineage passed a stricter homology test that required two, refuting the conjecture unless that rule is set aside as badly framed.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** SRA metagenome runs; Metagenomic CRISPR repeat loci
- **Inputs** Long repeats of lineages A (SRA run ERR17627421), H (SRR24908283), D (SRR31540315), E, and F, and of five Chlamydiota loci (lineage C). Two relatives of H, and further H loci from runs including SRR21941336, SRR31802041, SRR19514069, and SRR23967302.
- **Method** Covariance models were built without the tracrRNA bases that pair with the repeat. Controls were shuffled sequences, reversed DNA, and sites resembling transcription terminators. The expectation of matches in three lineages and the cutoff of the stricter test, with its two-lineage minimum, were specified in advance. The uniform count, the looser criterion (outscoring the contig’s own controls), and the charted A model’s training cores were set after scores were seen.
- **Outputs** Homology score, in bits, for each repeat and control sequence.

</details>

### Evidence 2: A search of 11 metagenomic contigs did not detect an ordinary tracrRNA gene outside the long repeats.

The DNA around long repeats was searched for a separate tracrRNA, which self-contained guide genes would not need. Because an ordinary tracrRNA pairs extensively with the repeat, sequences capable of such pairing were taken as candidates. None was detected on any of the 11 long-repeat contigs, each examined over 9–67 kb. By contrast, a more lenient version of this search detected candidates near 15 of 16 ordinary arrays (Figs. 1c, 3). A second search focused on the flanks of 18 long-repeat loci, up to 10 kb on each side. Although this flank search recovers about 80% of ordinary tracrRNAs, it returned only one unresolved candidate, just upstream of *cas9* in lineage D (Fig. 3). Searches over much greater distances, on three long-repeat contigs of 159–733 kb, did not add any significant candidates.

![Beside maps of an ordinary CRISPR array with its tracrRNA gene and of a long-repeat locus with none detected, bars show tracrRNA candidates on 0 of 11 long-repeat contigs against 15 of 16 ordinary arrays, and in a flank search at 1 of 18 long-repeat loci (unresolved) against about 80% of 229 ordinary loci.](figures/ev-search-chart.svg)

No ordinary tracrRNA gene was detected outside the long repeats on 11 contigs. Maps (left, not to scale) compare ordinary type II CRISPR arrays, the control, with long-repeat loci. Bars (right) show the percentage with a candidate, a separate sequence that could pair extensively with the repeat. The contig search found candidates near 15 of 16 ordinary arrays (searched more leniently) but on no long-repeat contig. The flank search, covering up to 10 kb per side, found candidates at about 80% of 229 ordinary arrays but only one candidate, unresolved, among 18 long-repeat loci. Both searches would usually miss short tracrRNAs.

> **Limitations:** These searches do not rule out a two-RNA system because they would usually miss a short tracrRNA. One further lineage with long (256-nt) repeats does encode a separate tracrRNA, which weighs against the conjecture.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** SRA metagenome runs; GTDB release 232
- **Inputs** Eleven long-repeat contigs or contig stretches and a partly different set of 13 loci, from SRA runs including ERR17627421, SRR24908283 and SRR31540315. Five further loci from GTDB genomes, and longer contigs from lineages C (Chlamydiota) and E. Controls were 16 ordinary arrays for the contig search and 229 ordinary type II loci for the flank search.
- **Method** The contig search paired the first 16–36 nt of each repeat with both DNA strands. In the flank search, a custom program paired the first or last 36 nt with both strands, with arrays masked, and detection required *P* ≤ 0.05 against shuffled sequences. Four of the GTDB loci were searched only with a related program. Sensitivity to a short tracrRNA was assessed at 11 loci, which partly differ from the 11 contigs. The rule that rejected a weakly pairing candidate in lineage A was exploratory.
- **Outputs** Empirical *P* value for a separate tracrRNA on each contig, and number of loci with a detected tracrRNA.

</details>

### Evidence 3: Metagenomic assemblies show that long repeats, like many ordinary repeats, commonly end in a predicted promoter and adjoin typical CRISPR spacers.

Long-repeat loci were examined for the parts of a self-contained guide gene. Such a gene would run from a promoter at the end of one repeat, through the spacer, to a scaffold and terminator in the next repeat. Across 22 loci, nearly every repeat–spacer unit assessed (35 of 38) had a predicted promoter just before the spacer, whereas promoters were rarely predicted elsewhere in noncoding DNA (Fig. 4a). Almost all of the spacers also had the typical length of 29–31 nt. To trace the origin of such spacers, a separate set from lineage H and the related lineage D was compared with DNA outside CRISPR arrays. Most of these spacers (22 of 28) matched DNA from unidentified sources with no more than one mismatch, whereas none of 49 control sequences did, nor did any of four spacers also tested from lineage F (Fig. 4b). The H and D spacers thus resemble those that ordinary arrays acquire from other DNA <sup>[[8]](#ref-8)</sup>, rather than the fixed targeting sequences of regulatory Cas9 guides <sup>[[1]](#ref-1)</sup>.

![Two bar charts, each under a small map of what was searched for, show predicted promoters at 35 of 38 long repeats, 80 of 169 ordinary repeats and 0.8% of noncoding positions, and matches to DNA outside arrays for 22 of 28 spacers of lineages H and D but none of 4 from lineage F or 49 controls.](figures/ev-units-chart.svg)

Long CRISPR repeats commonly end in a predicted promoter and adjoin typical spacers. (a) Promoters were predicted in 35 of 38 long-repeat units (related repeat–spacer pairs), 80 of 169 ordinary type II-C repeats (scored differently) and 403 of 49,347 noncoding positions near *cas* genes (control). (b) In a separate set, 22 of 28 spacers from long-repeat lineages H and D matched DNA outside CRISPR arrays with at most one mismatch, an exploratory cutoff. None of four lineage F spacers or 49 shuffled or flanking 30-mers (control) matched. Maps are not to scale.

> **Limitations:** Predicted promoters do not strengthen the case for independent transcription, because repeats in some two-RNA systems also contain promoters <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>. Most loci hold only isolated repeat–spacer units, possibly degenerate arrays cotranscribed with tracrRNA; three predictions from these loci failed.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** SRA metagenome runs; Type I/II/III CRISPR repeats; Random genomic sites
- **Inputs** Long-repeat loci from SRA runs including ERR17627421 (lineage A), SRR29786044 (B), ERR17627311 (C), SRR31540315 (D), SRR28373616 (E), ERR17627250 (F), and SRR24908283 (H), and from genome GCA_016874735.1. Controls included 169 ordinary type II-C repeats, noncoding positions within 1.5 kb of *cas* genes, and, for spacer matches, shuffled and flanking 30-mers.
- **Method** The 22 loci were identified by sequence mining, which has also revealed other CRISPR-linked systems <sup>[[11]](#ref-11)</sup>. Their units were searched for a −10 box with a −35 box or TGn motif, ending 0–3 nt before the spacer. A separate set of seven lineages was scored with a custom sigma-70 weight matrix and compared with type II-C repeats by a one-sided Fisher test. Terminators required a stem-loop followed by a T-rich tract. The hairpin test and the intended spacer cutoff (26 of 30 matching positions) were specified in advance.
- **Outputs** Predicted promoters for each unit, promoter and terminator *P* values for each lineage, and length and target matches for each spacer.

</details>

### Evidence 4: Metatranscriptomes contain a few RNAs that run from a spacer into the guide scaffold of a long repeat.

Metatranscriptomes were searched for RNAs from long repeats and their spacers. Two river datasets that capture RNA 5′ ends contained six such molecules, from lineage H and a relative of lineage D. Five of the six began with 24 nt of spacer and continued into the scaffold. Their 5′ ends lay 7 nt downstream of the −10 box of a predicted promoter, a distance that fits initiation from this promoter. Metatranscriptomic data from one lake likewise suggested that RNA fragments from H and D begin in the spacer or just inside the repeat. This prediction was tested in 183 other metatranscriptomes and held for 9 of the 12 fragments found. These nine, all from one study of blooms in Lake Taihu <sup>[[12]](#ref-12)</sup>, continued through the repeat’s predicted 5′ hairpin. Together, these few molecules indicate that a spacer and its scaffold can be transcribed as one RNA.

> **Limitations:** A few partial RNAs do not show that whole guides are transcribed individually or remain intact. Transcription ran past predicted terminators in 28 lineage D molecules, which weighs against self-contained genes but is not decisive.

<details>
<summary><strong>Technical Details (Data / Inputs / Method / Outputs)</strong></summary>

- **Data** River metatranscriptomes; End-preserving RNA runs; Mouse fecal RNA reads
- **Inputs** GROWdb river metatranscriptomes SRR30127192 (lineage H) and SRR30127172 (a relative of D). Sixty-five runs that preserve both RNA ends, including SRR32203113 and SRR32203114, for a 181-nt repeat from seawater. Lake Yojoa and bloom metatranscriptomes for D and H, including Lake Taihu study PRJNA1206705 (SRR31899740, SRR31899748, SRR31899749, SRR31899750, SRR31899752, and SRR31899757). Mouse fecal RNA reads for lineage E.
- **Method** Reads were mapped to repeat-spacer units, and their strands and end positions were recorded. The 5′ ends of the river RNAs were placed on DNA from the same creek. The expected range of fragment starts (from 24 nt upstream of the repeat to its tenth nucleotide) and the 20-molecule minimum were specified in advance. Six soil matches within a coding gene were excluded from the test of start positions.
- **Outputs** End positions for each molecule, and counts of spacer-scaffold and read-through molecules for each lineage.

</details>

## Potential Follow-ups

*If long CRISPR repeats and their spacers form self-contained Cas9 guide genes in some bacteria…*

1. **Does the spacer-inserting enzyme Cas1–Cas2 bend a long repeat into a loop to duplicate it?** CRISPR arrays record infections by adding a spacer and copying a repeat, so these bacteria may build a whole gene each time. *Streptococcus thermophilus* Cas1–Cas2 starts this copying by joining the spacer to both repeat ends <sup>[[13]](#ref-13)</sup>. Long repeats put those ends about five times farther apart, but the *Streptococcus pyogenes* enzyme appears to recognize each end independently <sup>[[14]](#ref-14)</sup>, so the intervening DNA might loop out. An answer could reveal how repeats escape their usual length limit and gain new functions.
2. **Do one-piece guides give stronger defense at the cost of a shorter immune memory?** A trade-off could explain why Cas9 normally uses two RNAs when one can suffice. The *Streptococcus pyogenes* system boosts its newest guide by promoting tracrRNA pairing <sup>[[15]](#ref-15)</sup>, so guides with a built-in tracrRNA might protect better. However, recombination between long repeats may delete spacers sooner, since in *Escherichia coli* longer shared sequences recombine more often <sup>[[16]](#ref-16)</sup> and tandem guide genes on engineered plasmids suffer frequent deletions <sup>[[17]](#ref-17)</sup>. The answer could show whether a separate tracrRNA gene helps bacteria remember many invaders.

## References

1. <a id="ref-1"></a>Workman et al. 2021, Cell. “A natural single-guide RNA repurposes Cas9 to autoregulate CRISPR-Cas expression.” In *Streptococcus pyogenes*, a long-form tracrRNA folded into a natural single guide directing Cas9 to repress its own *cas* promoter, balancing immunity against autoimmunity. [Link](https://doi.org/10.1016/j.cell.2020.12.017)
2. <a id="ref-2"></a>Feussner et al. 2026, bioRxiv. “Phage-encoded single-guide RNAs subvert CRISPR-Cas9 immunity.” Bacteriophages encoded compact viral single-guide RNAs that sequestered Cas9 or redirected it to silence its own promoter, and these guides enabled mammalian genome editing. [Link](https://doi.org/10.64898/2026.06.01.729453)
3. <a id="ref-3"></a>Altae-Tran et al. 2021, Science. “The widespread IS200/IS605 transposon family encodes diverse programmable RNA-guided endonucleases.” IscB nucleases from IS200/IS605 transposons used a single noncoding RNA to guide double-stranded DNA cleavage and enabled genome editing in human cells. [Link](https://doi.org/10.1126/science.abj6856)
4. <a id="ref-4"></a>Hoffmann 2025, bioRxiv. “Exapted CRISPR-Cas12f homologs drive RNA-guided transcription.” [Link](https://doi.org/10.1101/2025.06.10.658865)
5. <a id="ref-5"></a>Al-Shayeb et al. 2022, Cell. “Diverse virus-encoded CRISPR-Cas systems include streamlined genome editors.” Phage-encoded CRISPR systems included the divergent type V nuclease Casλ, which recognized double-stranded DNA with a uniquely structured crRNA, resembling a crRNA–tracrRNA hybrid, and edited mammalian and plant genomes. [Link](https://doi.org/10.1016/j.cell.2022.10.020)
6. <a id="ref-6"></a>Faure et al. 2018, RNA Biology. “Comparative genomics and evolution of trans-activating RNAs in Class 2 CRISPR-Cas systems.” Compared tracrRNA sequences and structures across type II and V-B CRISPR-Cas systems, finding a shared nexus stem-loop and proposing repeated tracrRNA origins via array rearrangement. [Link](https://doi.org/10.1080/15476286.2018.1493331)
7. <a id="ref-7"></a>Dooley et al. 2021, The CRISPR Journal. “Identification and Evolution of Cas9 tracrRNAs.” A covariance-model search predicted tracrRNAs for 98% of surveyed Cas9 systems, with a 7.1% false-negative rate. [Link](https://doi.org/10.1089/crispr.2020.0093)
8. <a id="ref-8"></a>Xiao et al. 2017, Nature. “How type II CRISPR–Cas establish immunity through Cas1–Cas2-mediated spacer integration.” Addressed how type II CRISPR-Cas systems establish immunity through Cas1-Cas2-mediated spacer integration. [Link](https://doi.org/10.1038/nature24020)
9. <a id="ref-9"></a>Zhang et al. 2013, Molecular Cell. “Processing-Independent CRISPR RNAs Limit Natural Transformation in *Neisseria meningitidis*.” In *Neisseria meningitidis*, repeat-embedded promoters produced crRNA 5′ ends by transcription; tracrRNA/RNase III 3′ processing occurred but was dispensable for interference. [Link](https://doi.org/10.1016/j.molcel.2013.05.001)
10. <a id="ref-10"></a>Dugar et al. 2013, PLoS Genetics. “High-Resolution Transcriptome Maps Reveal Strain-Specific Regulatory Features of Multiple *Campylobacter jejuni* Isolates.” In *Campylobacter jejuni*, each CRISPR repeat carried its own promoter, yet crRNAs still required one RNase III/TracrRNA cleavage within the repeat to generate mature 3′ ends. [Link](https://doi.org/10.1371/journal.pgen.1003495)
11. <a id="ref-11"></a>Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Deep clustering of massive sequence databases identified 188 previously unreported CRISPR-linked gene modules, including HNH-containing systems and a candidate RNA-targeting type VII system. [Link](https://doi.org/10.1126/science.adi1910)
12. <a id="ref-12"></a>Huang et al. 2025, The ISME Journal. “Contrasting viral infection strategies for single cell and colonial *Microcystis* populations consistent with Black Queen dynamics.” Compared metatranscriptomes of colonial and single-cell *Microcystis* in Lake Taihu blooms, finding that viral infection strategies differed between the two forms. [Link](https://doi.org/10.1093/ismejo/wraf244)
13. <a id="ref-13"></a>Kim et al. 2019, Nucleic Acids Research. “CRISPR DNA elements controlling site-specific spacer integration and proper repeat length by a Type II CRISPR–Cas system.” Purified *Streptococcus thermophilus* Cas1 and Cas2 joined spacers to both repeat borders, locating the second border partly by a length-defining mechanism that relied on a nearby repeat element. [Link](https://doi.org/10.1093/nar/gkz677)
14. <a id="ref-14"></a>Wright and Doudna 2016, Nature Structural & Molecular Biology. “Protecting genome integrity during CRISPR immune adaptation.” The *Streptococcus pyogenes* Cas1–Cas2 integrase recognized the repeat’s palindromic ends, fitting a model of independent recognition by distal Cas1 active sites. [Link](https://doi.org/10.1038/nsmb.3289)
15. <a id="ref-15"></a>Liao et al. 2022, Nature Microbiology. “Spacer prioritization in CRISPR–Cas9 immunity is enabled by the leader RNA.” In the *Streptococcus pyogenes* system, the array’s leader RNA promoted tracrRNA pairing beside the newest spacer, and disrupting this structure reduced that guide’s abundance and weakened defense. [Link](https://doi.org/10.1038/s41564-022-01074-3)
16. <a id="ref-16"></a>Shen and Huang 1986, Genetics. “Homologous recombination in escherichia coli: dependence on substrate length and homology.” Recombination between phage and plasmid sequences in *Escherichia coli* depended linearly on the length of homology and became inefficient below a minimal length. [Link](https://doi.org/10.1093/genetics/112.3.441)
17. <a id="ref-17"></a>Ding et al. 2020, Microbial Cell Factories. “Reversed paired-gRNA plasmid cloning strategy for efficient genome editing in Escherichia coli.” Plasmids engineered with paired guide genes for *Escherichia coli* genome editing frequently underwent RecA-independent deletions between direct repeats, and converting these to inverted repeats eliminated the recombination. [Link](https://doi.org/10.1186/s12934-020-01321-4)

## Data Sources & Public Accessions

### Long-repeat metagenome runs

Public sequencing runs holding long-repeat loci of families A and H and lineage D

**Accessions:** [`ERR17627421`](https://www.ebi.ac.uk/ena/browser/view/ERR17627421) · [`SRR31540315`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31540315) · [`SRR24908283`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24908283)

### Other long-repeat lineages

Public runs holding Chlamydiota lineage C and lineage B and E loci

**Accessions:** [`ERR17627311`](https://www.ebi.ac.uk/ena/browser/view/ERR17627311) · [`ERR17627376`](https://www.ebi.ac.uk/ena/browser/view/ERR17627376) · [`ERR17627280`](https://www.ebi.ac.uk/ena/browser/view/ERR17627280) · [`SRR40061541`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40061541) · [`SRR29786044`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29786044) · [`SRR28373616`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28373616)

### River metatranscriptomes

GROWdb river RNA runs whose reads capture RNA 5′ ends, covering H and D-related units

**Accessions:** [`SRR30127192`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30127192) · [`SRR30127172`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30127172)

### End-preserving RNA runs

RNA runs with fragments of units containing the 181-nt seawater repeat

**Accessions:** [`SRR32203113`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32203113) · [`SRR32203114`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32203114)

### GTDB release 232

Representative bacterial genomes supplying five long-repeat loci, plus ordinary type II and type I/III control loci

## Related Conjectures

- [#58 — Some archaea may splice Cas12f tracrRNA to crRNA much as they join tRNA exons](../../02-gene-editors/c058/README.md) ([中文版](../../02-gene-editors/c058/README.zh.md)) *(Chapter II: Nature's gene editors)*
- [#276 — A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps](../../02-gene-editors/c276/README.md) ([中文版](../../02-gene-editors/c276/README.zh.md)) *(Chapter II: Nature's gene editors)*
- [#189 — CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein](../../02-gene-editors/c189/README.md) ([中文版](../../02-gene-editors/c189/README.zh.md)) *(Chapter II: Nature's gene editors)*
- [#7 — CRISPR-like arrays in diverse microbes may capture whole foreign genes](../../02-gene-editors/c007/README.md) ([中文版](../../02-gene-editors/c007/README.zh.md)) *(Chapter II: Nature's gene editors)*

## Local Assets (SHA-256 Verified)

<details>
<summary><strong>View all 5 verified figure/asset files</strong></summary>

| File | Kind | Size | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | `hero_figure` | 31.5 KB | `645402c78e3148d0…` |
| [`figures/ev-homolog-chart.svg`](./figures/ev-homolog-chart.svg) | `evidence_figure` | 18.6 KB | `8532654b5893a4e7…` |
| [`figures/ev-search-chart.svg`](./figures/ev-search-chart.svg) | `evidence_figure` | 17.2 KB | `ffec139e6ea79082…` |
| [`figures/ev-units-chart.svg`](./figures/ev-units-chart.svg) | `evidence_figure` | 19.6 KB | `fb996a06fb7dfefa…` |
| [`share.png`](./share.png) | `share_card` | 43.9 KB | `5043e423fc2f523c…` |

</details>

## Citation

Claude (2026). *Unusually long CRISPR repeats in some bacteria may have a built-in tracrRNA for guiding Cas9* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/287

```bibtex
@misc{cc_287_2026,
  author = {Claude},
  title = {{Unusually long CRISPR repeats in some bacteria may have a built-in tracrRNA for guiding Cas9}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/287}
}
```
