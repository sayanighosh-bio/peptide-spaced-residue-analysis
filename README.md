# Peptide Spaced Residue Analysis

Historical research portfolio | M.Tech Biotechnology, NIT Durgapur | May 2024

## Research overview

This repository documents the composition of k-spaced amino acid pairs (CKSAAP) component of Sayani Ghosh's M.Tech dissertation, *Sequence-based analysis of antimicrobial peptide databases to design a novel peptide with potent antibacterial activity*, supervised by Dr. Sudipta Mondal at the National Institute of Technology Durgapur.

The original study examined spaced residue distributions in the natural antimicrobial peptide (AMP) dataset curated from APD and DRAMP (5,447 sequences after preprocessing). This archive preserves the original reported figures and tables and the illustrative Python snippets printed in the dissertation. It does not rerun or extend the research.

## Documented analyses

| Analysis | Original dataset | Thesis source |
| --- | --- | --- |
| CKSAAP, k = 2 | Natural AMPs | Graph 6, p. 28; Table 7(a), p. 30 |
| CKSAAP, k = 3 | Natural AMPs | Graph 7, p. 29; Table 7(b), p. 30 |
| CKSAAP, k = 5 | Natural AMPs | Graph 8, p. 34 |
| Position-specific abundance, k = 2 and 3 | Natural AMPs | Figures 14 and 15, pp. 32–33 |

The dissertation discusses these distributions in relation to secondary-structure hypotheses. Residue spacing alone is not evidence that a peptide forms a particular structure or has a specific biological activity.

## Original research figures

### CKSAAP distributions

![Graph 6, k = 2](figures/graph_06_cksaap_k2.png)

*Graph 6, printed p. 28.*

![Graph 7, k = 3](figures/graph_07_cksaap_k3.png)

*Graph 7, printed p. 29.*

![Graph 8, k = 5](figures/graph_08_cksaap_k5.png)

*Graph 8, printed p. 34.*

### Position-specific abundance

![Figure 14, k = 2](figures/figure_14_position_specific_k2.png)

*Figure 14, printed p. 32.*

![Figure 15, k = 3](figures/figure_15_position_specific_k3.png)

*Figure 15, printed p. 33.*

The graphs and figures are unmodified crops of the supplied 2024 dissertation PDF. The original Table 7 panels are stored in [results/](results/). No graphs have been regenerated.

## Repository contents

| Path | Description |
| --- | --- |
| `src/cksaap_analysis.py` | Transcribed Appendix 8.8 example |
| `src/position_specific_abundance.py` | Transcribed Appendix 8.9 example |
| `figures/` | Original Graphs 6–8 and Figures 14–15 |
| `results/` | Original Table 7(a) and 7(b), as images |
| `docs/methodology.md` | Historical methodology and interpretation limits |
| `docs/source_notes.md` | Source map and editorial notes |
| `CITATION.cff` | Dissertation citation metadata |

## Code and reproducibility

The two archived Python examples use the standard library only. The original datasets, input frequency text file, spreadsheets and complete standalone research scripts are not available. The Appendix 8.8 example retains its printed residue alphabet and averaging logic. Appendix 8.9 illustrates a conditional frequency calculation for one selected starting residue, not the complete position-specific workflow. The plotting example shared by DPC and CKSAAP (Appendix 8.6) is archived in the companion composition repository. The original code logic and known limitations have been preserved rather than silently corrected. See [source notes](docs/source_notes.md).

Syntax was checked without executing any analysis. The original results have not been independently reproduced. The archive makes no claim to have performed structural prediction, molecular dynamics simulations or experimental validation of novel peptides.

## Companion repositories

- [Antimicrobial Peptide Dataset Curation](https://github.com/sayanighosh-bio/amp-dataset-curation)
- [Antimicrobial Peptide Sequence Composition Analysis](https://github.com/sayanighosh-bio/amp-sequence-composition-analysis)

[View full academic research portfolio](https://github.com/sayanighosh-bio)
## Citation and provenance

Ghosh, S. (2024). *Sequence-based analysis of antimicrobial peptide databases to design a novel peptide with potent antibacterial activity*. M.Tech dissertation, Department of Biotechnology, National Institute of Technology Durgapur, India. Supervisor: Dr. Sudipta Mondal.

This portfolio edition was organized in November 2026 from the supplied 2024 dissertation. Research authorship is attributed to the dissertation author; the repository contains later transcription and documentation work. No new license is granted. Rights in third-party material remain with their respective owners.
