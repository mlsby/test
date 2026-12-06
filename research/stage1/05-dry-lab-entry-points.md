# Synthetic circuits + how to do this research without a lab — scout report

*Stage 1 literature scan. Agent-generated; ★ = must-read. Cost figures are
"from" prices or unlabelled quote tiers — verify before relying on them.*

## A. Synthetic circuits / "smart" cell therapy — the mathematically rich design space

**Receptor platforms (the substrate you'd model)**

- **synNotch** (Morsut/Roybal/Lim, *Cell* 2016) — ligand-induced proteolysis → TF release; the workhorse for AND-gating. Lim lab PDF archive: https://limlab.ucsf.edu/pdfs/
- **SNIPRs** — Zhu et al., Roybal + Khalil labs, *Cell* 185:1431 (2022). Modular rebuild of the synNotch architecture across many human RIP cores; explicitly a combinatorial design space (ectodomain × proteolytic core × TF). https://www.bu.edu/khalillab/_papers/zhu-cell2022.pdf ; soluble-ligand SNIPRs (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11839477/
- **MESA** (Leonard lab, Northwestern) — soluble-ligand receptor. The 2017 **mechanistic model incl. cell-to-cell variation**, used in silico to design better logic gates: https://pmc.ncbi.nlm.nih.gov/articles/PMC5693605 ; model-guided tuning, *Synthetic Biology* 2020: https://pmc.ncbi.nlm.nih.gov/articles/PMC7759213/
- **Protease circuits (CHOMP)** — Gao, Chong, Kim, Elowitz, *Science* 361:1252 (2018). Protease-on-protease logic, single-transcript, degron-based readouts. https://pmc.ncbi.nlm.nih.gov/articles/PMC7176481
- **LOCKR / degronLOCKR** — Langan, Ng et al., Baker + El-Samad, *Nature* 572:205 (2019). Thermodynamically designed cage/latch/key — genuinely parameterisable. https://www.nature.com/articles/s41586-019-1425-7
- **Drug-gated control** — ON-switch CAR, Wu/Roybal/Lim, *Science* 350:aab4077 (2015): titratable, reversible, two-input.
- **NOT-gating / iCARs** — Wilson Wong lab, *Cell Systems* 2026 systematic iCAR screen (argues NOT > AND for most solid-tumour targets): https://sites.bu.edu/wilsonwong/files/2026/03/SL-NOT-Gate-CAR-Cell-Systems-2026.pdf ; dual-inhibitory iCAR, *PNAS* 2023 — selectivity fails because of a **kinetic delay** in inhibition, i.e. a pure timescale-separation problem: https://pubmed.ncbi.nlm.nih.gov/37963244/

**Threshold / density discrimination — the best math entry point**

- ★ **Hernandez-Lopez et al., *Science* 371:1166 (2021), Lim lab.** Low-affinity synNotch (K_D 210 nM) → high-affinity CAR gives **Hill coefficients 1.7–4.4** and separates 100× HER2 overexpression from normal tissue. The affinity/density/ultrasensitivity trade-off is explicitly quantitative and under-modelled. https://limlab.ucsf.edu/pdfs/hernandez-lopez_2021.pdf
- Diefes, Sbaiti, Ciocanel, Kim, *Math. Biosci. Eng.* 2026 — ODE model of synNotch-CAR with fast receptor/slow gene-expression timescales + global sensitivity analysis. https://www.aimspress.com/article/doi/10.3934/mbe.2026099
- ★ **François & Altan-Bonnet, adaptive sorting / kinetic proofreading** — *PNAS* 110:E888 (2013) https://pmc.ncbi.nlm.nih.gov/articles/PMC3593884 and *J. Stat. Phys.* 162:1130 (2016); 2025 review (Bourassa, Achar, Altan-Bonnet, François) https://arxiv.org/abs/2511.18626 . Speed/energy/accuracy trade-off: https://pmc.ncbi.nlm.nih.gov/articles/PMC6095552/

**CAR-T PK/PD, QSP, escape**

- ★ **Kirouac et al., *Nat. Biotechnol.* 41:1783 (2023)** — T-cell differentiation model explains clinical variance in expansion/persistence. https://pmc.ncbi.nlm.nih.gov/articles/PMC10635825 ; their *npj Syst. Biol. Appl.* 2024 review: https://pmc.ncbi.nlm.nih.gov/articles/PMC10948391
- ★ **"CAR T Cells from Code to Clinic", arXiv:2511.03873 (2025)** — maps the whole modelling landscape to translational questions; best single doc for finding an unoccupied niche. https://arxiv.org/pdf/2511.03873
- Multiscale PK-PD linking CAR affinity × antigen density × tumour burden: https://pmc.ncbi.nlm.nih.gov/articles/PMC6927769 ; population QSP in NHL: https://pmc.ncbi.nlm.nih.gov/articles/PMC8199881
- Escape/evolution: **TEAL**, *eLife* 2023 — tumour antigen loss as an optimal control/evolutionary strategy. https://elifesciences.org/articles/82786 ; MOLAB (Pérez-García, UCLM) B-ALL model arXiv:2003.10236 and T-ALL arXiv:2004.14291
- Control theory: Del Vecchio, Dy, Qian, *J. R. Soc. Interface* 13:20160380 (2016); Hiscock, gradient-descent circuit search (2019) https://pmc.ncbi.nlm.nih.gov/articles/PMC6487017/ ; **CircuiTree** (MCTS for de novo circuit topology), Caltech thesis 2024 https://thesis.caltech.edu/16459/

## B. Practical entry points for a dry-lab person

**Groups that publish purely computational work here:** Leonard (Northwestern); Del Vecchio (MIT); Elowitz (Caltech) theory side; Altan-Bonnet (NCI Immunodynamics) & François (Montréal) — pure theory of T-cell discrimination; MOLAB/Pérez-García (UCLM) and Kirouac-style QSP groups publish CAR-T models with **zero new experiments**. Reviews: *Immunol. Rev.* 2023 https://pubmed.ncbi.nlm.nih.gov/37464881/ ; *Front. Immunol.* 2025.

**Outsourced wet lab — realistic costs** (protein-level = feasible; mammalian cell circuits = not self-serve)

- **Adaptyv Bio**: **from $149/protein** incl. 2 replicates, ~3 weeks standard; binding/expression/thermostability/enzyme activity; batches to 768. ~100 designs ≈ $15k. https://www.adaptyvbio.com/
- **Tamarind Bio Assay Portal** — single front-end to Adaptyv, A-Alpha Bio, Ginkgo; prices not public. https://www.tamarind.bio/blog/introducing-the-tamarind-bio-assay-portal
- **Twist**: fragments **$0.07/bp**, clonal genes **$0.09/bp** (+$25 cloning, $35–55 vector); a 1.5 kb receptor construct ≈ $160–220. https://twistbioscience.com/products/genes
- **Emerald Cloud Lab**: quote page shows ~**$30,295/month** plus a $12,500 add-on and usage fees. Not viable unaffiliated. https://www.emeraldcloudlab.com/get-started/quote
- **Ginkgo Cloud Lab** launched Mar 2026, no public pricing — sales-gated. **Strateos** pivoted away from open cloud labs in Apr 2023, so the self-serve cloud-lab market effectively shrank.
- Bottom line: **no one will run a primary mammalian T-cell circuit for you off a credit card.** Dry-lab-only modelling, or binder/protein-level validation, or a named collaborator.

**Free competition routes (best ROI — wet-lab validation at zero cost)**

- ★ **"Crowdsourced Protein Design: Lessons from the Adaptyv EGFR Binder Competition", bioRxiv 2025** — 130 designers, 1,131 designs, 400 tested, 30 produced binders; **winners got 10 free assays**; a community paper + **BenchBB** benchmark came out of it. The template: unaffiliated → tested → co-authored paper. https://www.biorxiv.org/content/10.1101/2025.04.17.648362.full.pdf
- **GEM workshop @ ICLR 2026** — includes an Adaptyv-sponsored wet-lab challenge; RBX1 round drew 12,000+ designs from 180+ designers, 300 tested. https://iclr.cc/virtual/2026/workshop/10000794
- **Protein Engineering Tournament** (Align Foundation) — free DNA synthesis + wet-lab testing, $30k prize pool, open data release. arXiv:2309.09955 ; https://alignbio.org/
- **Align to Innovate** community dataset requests (free); **Bits in Bio** (Slack/meetups); **OBF/BOSC** free membership + event fellowships; Rosetta Commons Winter Protein Design Games.

**Publishing norms**

- Modelling-only is fully normal here. Venues: *PLoS Comput. Biol.*, *Cell Systems*, *npj Systems Biology & Applications*, *Bull. Math. Biol.* / *Math. Biosci. Eng.*, *ACS Synthetic Biology*, *Synthetic Biology* (OUP), *CPT:PSP* / *J. Pharmacokinet. Pharmacodyn.* for QSP, *Front. Immunol.*; ML side: **MLSB — now merged with MLCB into MLBio** (https://www.mlsb.io/), GEM@ICLR, NeurIPS/ICLR workshops (no affiliation required, OpenReview).
- The two credible dry-lab paper shapes: (1) re-analyse published clinical/flow data with a new mechanistic or control-theoretic model (Kirouac-style); (2) design-space exploration + benchmark/tool release, ideally validated through a free competition round.

**Caveats:** ECL quote-page figure is an unlabelled tier, not an academic rate; Adaptyv's $149 is a "from" price; MLBio's 2026 dates were not yet posted; the arXiv CAR-T review (2511.03873) is a preprint.
