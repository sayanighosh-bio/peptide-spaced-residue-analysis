# Source and editorial notes

Page numbers below refer to printed thesis pagination, unless stated otherwise.

| Content | Thesis source |
| --- | --- |
| Research identity | Title page (PDF p. 1) |
| Dataset size | Figure 11, p. 22 |
| CKSAAP methodology | Section 4.2.2 D, p. 19 |
| CKSAAP results and discussion | Section 5.5, pp. 28–36 |
| Graph 6 | p. 28 (PDF p. 41) |
| Graph 7 | p. 29 (PDF p. 42) |
| Graph 8 | p. 34 (PDF p. 47) |
| Figure 14 | p. 32 (PDF p. 45) |
| Figure 15 | p. 33 (PDF p. 46) |
| Table 7(a) and 7(b) | p. 30 (PDF p. 43) |
| `src/cksaap_analysis.py` | Appendix 8.8, pp. 50–51 |
| `src/position_specific_abundance.py` | Appendix 8.9, pp. 51–52 |
| Shared plotting example | Appendix 8.6, pp. 48–49; archived in companion composition repository |

## Editorial changes

The printed Python examples were transcribed with PDF line wrapping repaired and source comments added. No algorithm, sequence value, or result was changed. The PNG files are crops of the original PDF; the original annotations and labels remain as printed. Literature illustrations (Figure 13, Figure 16 and Table 8) are not included in this archive.

## Known limitations in the printed examples

- Appendix 8.8 uses a residue alphabet containing extra characters beyond the standard 20 amino acids. It therefore does not strictly implement the stated 400-pair feature space. The printed alphabet is preserved, rather than silently corrected.
- Appendix 8.8 averages per-sequence relative frequencies; that is not necessarily the same as pooling raw counts across the dataset. The original production implementation and full output are unavailable.
- The example filters short sequences in its usage block, but its functions do not robustly handle all empty or invalid inputs.
- Appendix 8.9 requires `amino_acid_pairs.txt`, which was not supplied; it calculates conditional frequencies for a single chosen starting residue, not all reported position-specific abundances. Its result cannot be assumed to reproduce the figures.
- The thesis's figure labels and structural interpretations are historical material and not independently verified. Pair spacing does not demonstrate a particular secondary structure.

Only Python syntax was checked, without running any analysis. This is a later archival edition, not the original 2024 Git history. Before public release, confirm rights to share all excerpts and figures and record the actual contributions of anyone who helped prepare the portfolio.
