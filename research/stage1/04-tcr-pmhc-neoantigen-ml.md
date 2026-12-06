# ML for TCR specificity, pMHC presentation, and neoantigen vaccines — state of play, late 2026

*Stage 1 literature scan. Agent-generated; ⭐ = must-read. Several key items are
preprints — flagged at the end.*

## 1. TCR–pMHC binding prediction: the honest picture

- **Model families.** (a) Distance/clustering: **TCRdist / tcrdist3** (Dash et al., Thomas lab, *Nature* 2017; Mayer-Blackwell et al., *eLife* 2021), GLIPH2, TCRdist-based NN — still competitive baselines. (b) Supervised sequence CNN/LSTM: **NetTCR-2.2** (Jensen & Nielsen, DTU, *eLife* 2024, https://github.com/mnielLab/NetTCR-2.2), **ERGO-II** (Springer/Louzoun, Bar-Ilan, *Front. Immunol.* 2021, https://github.com/IdoSpringer/ERGO-II), ATM-TCR, TEINet, epiTCR. (c) Attention/PLM: **EPIC-TRACE** (Korpela et al., Aalto, *Bioinformatics* 39(12):btad743, 2023, https://academic.oup.com/bioinformatics/article/39/12/btad743/7467056), **TULIP** (Meynard-Piganeau, Mora/Walczak/Zecchina, 2024, https://github.com/barthelemymp/TULIP-TCR), **tcrLM** (masked LM pretrained on >100M CDR3s, *Cell Rep. Methods* 2026), **LANTERN** (ESM-based, *PeerJ* 2026, https://peerj.com/articles/20980/), **UpTCR** (progressive transfer foundation model, *Nat. Commun.* 2026, https://www.nature.com/articles/s41467-026-78075-x), **ImmSET** (Adaptive Biotech, ML4H 2025 / arXiv:2603.26994 — beats AF2/AF3 pipelines on HLA-A\*02:01, but trained on proprietary MIRA/pairSEQ data). (d) Structure: AF3/Boltz-2/Chai-1 + TCRdock scoring.
- **Performance reality.** Seen epitopes: median AUC_0.1 ≥0.7, often AUC >0.9 — largely memorization. **Unseen epitopes: near random.** IMMREP22 (Meysman et al., *ImmunoInformatics* 2023, https://doi.org/10.1016/j.immuno.2023.100024) found no generalization to held-out peptides; IMMREP23 (Nielsen et al., *ImmunoInformatics* 2024) reported most methods ~random on unseen peptides *and* leakage/bias in its own negative test set. **IMMREP25** (bioRxiv 2026) ran unseen-peptide-only: 126 submissions, 1,000 TCRs × 20 unseen peptides (HLA-A\*02:01, B\*40:01); best **macro-AUC_0.1 ≈ 0.60** — significantly above random for the first time, with top entries using **structural modeling**. That is the real ceiling today.
- **Independent benchmarks agree.** Drost et al., **ePytope-TCR**, *Cell Genomics* 2025 (Kohlbacher lab; 21 predictors; all fail on infrequent epitopes) https://www.cell.com/cell-genomics/fulltext/S2666-979X(25)00202-2, with commentary by Gfeller, "Predicting TCR-epitope recognition: how good are we?" same issue. Lu et al., *Nat. Methods* 2025, ~50 methods, https://www.nature.com/articles/s41592-025-02910-0. Liao, Li, Jiang, Li & Chen, arXiv:2606.04994 (2026). 18-model OOD study: https://pmc.ncbi.nlm.nih.gov/articles/PMC12993716/
- **Why it fails.** **Negative-data bias** is the canonical critique: Dens, Bittremieux, Laukens & Meysman, "The pitfalls of negative data bias for the T-cell epitope specificity challenge," *Nat. Mach. Intell.* 2023, https://www.nature.com/articles/s42256-023-00727-0 (+ Reply, same issue). Reshuffled/background negatives leak TCR-repertoire signal; high-capacity models exploit it.
- **Structure.** AF3 is the most consistent for TCR–pMHC class I (median DockQ 0.636) in the unified 70-complex benchmark (*Brief. Bioinform.* 27(3):bbag289, 2026, code https://github.com/Jiadong001/TCR-pMHC-folding-benchmark). Boltz-2 is best pre-cutoff (TCR-iRMSD 0.92 Å) but degrades to 4.59 Å post-cutoff — i.e. memorization again. Structure-based classifiers still hit AUC≈0.5 on some unseen-peptide clusters (*npj Drug Discovery* 2026).

## 2. pMHC presentation / immunogenicity

- **Class I incumbents hold.** NetMHCpan-4.1 (Reynisson et al., *NAR* 2020) and MHCflurry 2.0 (O'Donnell/Hammerbacher, *Cell Systems* 2020) remain best-validated defaults; **NetMHCpan-4.2** adds structural cleft features + transfer learning on epitope data for modest gains (Nilsson, Greenbaum, Peters, Nielsen, *Front. Immunol.* 16:1616113, 2025). MixMHCpred-3.0 / PRIME-2.0 (Gfeller lab) add TCR-recognition propensity. **BigMHC** (Albert et al., *Nat. Mach. Intell.* 2023, https://www.nature.com/articles/s42256-023-00694-6) transfers EL-MS representations to immunogenicity; its immunogenicity signal is weaker than its presentation signal in independent studies. MUNIS (2026) reports median AP 0.894 vs NetMHCpan-4.1 0.868 / MHCflurry-2.0 0.867.
- **Presentation is largely solved; immunogenicity is not.** Binding/presentation AUC ~0.95+ for common alleles; immunogenicity PPV remains low. A 2026 review quantifies **class II PPV ~15–20 points below class I**, and accuracy falling with allele frequency (a population-equity gap) — https://academic.oup.com/bib/article/27/6/bbag638/9102968. Class II SOTA is **NetMHCIIpan-4.3** (Nilsson et al., *Sci. Adv.* 2023, https://www.science.org/doi/10.1126/sciadv.adj6367), >96% population coverage across DR/DQ/DP.

## 3. Personalized neoantigen vaccines

- **First positive phase 3: INTerpath-001** — intismeran autogene (mRNA-4157/V940) + pembrolizumab, resected stage IIB–IV melanoma, n=1,137 (2:1). **HR 0.58 (95% CI 0.45–0.75) for RFS**, DMFS also met; median f/u 24.6 mo; presented by Georgina Long at ESMO 2026 Presidential Symposium. OS immature. Builds on phase 2b KEYNOTE-942 (Weber et al., *Lancet* 2024; 5-yr 49% RFS risk reduction).
- **Autogene cevumeran (BNT122) is mixed.** PDAC phase 1 (Rojas et al., Balachandran lab, *Nature* 2023; 3-yr follow-up Sethna et al., *Nature* 2025; 6-yr at AACR 2026) shows durable vaccine-induced T cells correlating with RFS — but n=16, uncontrolled. **The randomized CRC phase 2 (BNT122-01, NCT04486378) was terminated in Aug 2026** after crossing a futility boundary (Oct 2025) with a numerical OS imbalance favoring control. Randomized PDAC phase 2 (IMCODE003) continues.
- **What the selection algorithms actually do.** WES+RNA-seq → variant calling → HLA typing → NetMHCpan/MHCflurry binding + expression + VAF/clonality + agretopicity/foreignness → hand-curated shortlist of ~20–34 peptides. Open-source reference: **pVACtools** (Griffith lab, WashU) v6/v7 with internal ranking (arXiv:2606.26659); **NEAT** learns accept/reject/review from 1,943 peptides across 33 patients/3 trials (AUC 0.955), now in pVACtools v7; **NeoDisc** (Lausanne) is rule+ML. In practice the "algorithm" is a filter cascade plus human review, not a trained immunogenicity model.
- **TESLA** (Wells et al., *Cell* 183:818–834, 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7652061): 25–33 teams, 6 tumors; of **608 tested pMHCs only 37 were T-cell recognized**. Team rankings barely overlapped. Their learned filter removed 98% of non-immunogenic peptides at precision >0.70, validated on 310 independent epitopes. This remains the best open benchmark for neoantigen immunogenicity.

## 4. Public data — sizes, licenses, biases

- **IEDB 2026** (Scheffer, Richardson, …, Sette, Peters; *NAR* 2026, gkag1120): 241,072 receptors / 204,725 receptor groups / 9,227 epitopes; **210,708 unique αβ TCR-group–epitope pairs**; >1.9M peptidic epitopes overall. Free; weekly exports (iedb.org/database_export_v3.php) + Zenodo snapshots. Biases stated by the authors: ~97% human, only 3.3% of TCRs annotated to >1 epitope, a 2020 spike from one SARS-CoV-2 study, IMGT germline reference skewed to European ancestry, inconsistent legacy CDR3/gene formatting (use the "calculated" fields), and **no assessment of binding-evidence reliability**.
- **VDJdb** (Shugay/Chudakov; *NAR* 2018, *Nat. Methods* 2022): 164,860 αβ pairs; 43.6% overlap with IEDB. License is inconsistently reported across sources (CC BY-NC vs CC BY 4.0) — **check the repo LICENSE at github.com/antigenomics/vdjdb-db before any commercial/redistributive use**. **McPAS-TCR** (Tickotsky/Friedman, *Bioinformatics* 2017): 14,433 pairs, 63.7% in IEDB, **unmaintained since 2022**. Effective independent data is far smaller than the headline sums: ~81% of pooled pairs come from IEDB.
- **Epitope sparsity (the core bottleneck)**: ~79 epitopes have ≥50 paired-chain TCRs; ~100 have 10–49; ~1,000 have 1–9; tens of thousands have none. A handful (A0201_GILGFVFTL, NLVPMVATV) dominate and contaminate swapped negatives.
- **Other**: 10x Genomics dextramer/5' VDJ public datasets (~150k T cells, 44 dextramers; CC-BY, but notorious barcode spillover); Adaptive **immuneACCESS** (large bulk β-chain repertoires, MIRA COVID set; registration + non-commercial-leaning terms); **TCGA / GDC**; single-cell atlases via **CZI CELLxGENE**, ImmunoVerse (16,667 tumor-specific targets, 21 cancers, 2026); AIRR Data Commons / iReceptor.

## 5. Open problems attackable with public data, no wet lab

1. **Unseen-epitope generalization** — close the gap between AUC_0.1 0.60 (IMMREP25) and useful. Treat as zero/few-shot transfer over epitope space, not binary classification.
2. **Principled negatives.** Formalize as **positive-unlabeled learning**; derive estimators robust to unknown class prior; build leakage-proof splits (cluster by epitope *and* by TCR sequence similarity).
3. **Benchmark hygiene as a contribution.** A de-duplicated, error-corrected, provenance-tracked union of IEDB/VDJdb/McPAS with cluster-based splits and calibrated uncertainty would be widely used.
4. **Cross-reactivity as a first-class object.** No public DB encodes it; one TCR ↔ many peptides. Build the resource + a metric-learning / energy-based model.
5. **Calibration & selective prediction.** Conformal prediction over TCR–pMHC is almost untouched.
6. **Single-chain / unpaired inference.** Clinical repertoires are β-only; most models want paired αβ. Marginalization / latent α imputation.
7. **Repertoire-level inference.** Infer antigen exposure or response from a whole repertoire (10^4–10^6 TCRs) — multiple-instance / weak supervision, abundant public bulk data.
8. **Distillation of structure into speed.** Top IMMREP25 methods use structure at tens of seconds–minutes per complex.
9. **Class II and rare alleles.** Largest accuracy gap and an explicit equity gap; MS ligandome data is public.
10. **Neoantigen ranking as learning-to-rank.** TESLA (608 peptides, 37 positives) + pVACtools outputs = a public, label-scarce ranking benchmark with extreme class imbalance.
11. **HLA-aware fairness audits** across ancestry groups — cheap, publishable, currently missing.

## Must-reads (5)

- ⭐ **Gfeller, Racle & Roessner, "Modeling TCR-Epitope Recognition Specificity: What We Should Learn to Succeed," *Immunological Reviews* 340(1):e70140, 2026** — https://onlinelibrary.wiley.com/doi/10.1111/imr.70140
- ⭐ **IMMREP25: Unseen Peptides, bioRxiv 2026** — the current, honest performance ceiling.
- ⭐ **Dens et al., *Nat. Mach. Intell.* 2023** — https://www.nature.com/articles/s42256-023-00727-0 — why most published numbers are inflated.
- ⭐ **Wells et al. (TESLA), *Cell* 2020** — 37/608; the neoantigen prediction reality check.
- ⭐ **Scheffer et al., IEDB 2026, *NAR*** — exact data sizes, overlaps and documented biases.

## Caveats on this scan

IMMREP25, the arXiv benchmarks and several 2026 structure papers are **preprints**; the IMMREP25 PDF could not be fetched (bioRxiv 403) so its numbers come from secondary summaries. VDJdb licensing is reported inconsistently — verify at source. Autogene cevumeran CRC termination details are undisclosed by BioNTech.
