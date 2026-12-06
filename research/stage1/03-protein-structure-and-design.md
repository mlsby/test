# Computational protein structure prediction & design — state of play, Dec 2026

*Stage 1 literature scan. Agent-generated; ★ = must-read. Several figures are
self-reported or preprint-only — flagged inline. Verify licences against repo
LICENSE files before relying on them.*

## 1. Structure prediction: AF3 is no longer the only option, and no longer the best at antibodies

- **AlphaFold3** remains the reference. Weights still **non-commercial, gated by Google form**; code CC BY-NC-SA 4.0. Non-commercial orgs only; outputs may not train other models. Terms unchanged since 2024-11. https://github.com/google-deepmind/alphafold3
- ★ **"The state of 3D protein structure prediction in late 2026"** (MindWalk, 2026) — best single synthesis of the model zoo, licenses, independent (not vendor) benchmarks. Independent Ab-Ag top-1 pass rates on 200 complexes: **OpenDDE 63–64%, Protenix-v2 59–61%, ESMFold2 ~54%, AF3 52–54%, OpenFold3-preview ~37%**. https://www.mindwalkai.com/blog/state-of-protein-structure-prediction-2026
- **Boltz-2** (Wohlwend/Barzilay/Jaakkola, MIT) — **MIT license, code + weights, commercial OK**; joint structure + affinity. The default open workhorse. https://github.com/jwohlwend/boltz
- **Chai-1** Apache 2.0 code+weights (commercial OK). **Chai-2/Chai-3 are partner-only, no weights.** https://github.com/chaidiscovery/chai-lab
- **Protenix-v1** Apache 2.0; **Protenix-v2** (ByteDance, Apr 2026, ~464M params, antibody-focused, +9–13 pts DockQ>0.23 over v1) has a **proprietary weights notice that contradicts the repo's own Apache claim** — verify before commercial use. https://github.com/bytedance/Protenix
- **OpenFold3** (AlQuraishi lab / OpenFold Consortium) — **Apache 2.0, academic + commercial, no access request**, but still a *research preview* ("full parity with AF3" listed as future work); low-memory + multi-GPU modes. https://huggingface.co/OpenFold/OpenFold3
- ★ **ESMC + ESMFold2 + ESM Atlas** (Biohub, ex-EvolutionaryScale; May–Jun 2026) — **MIT**, MSA-free, SOTA-claimed on antibody interfaces, plus wet-lab binders. This is the biggest 2026 shift. https://rosettacommons.org/2026/06/09/biohub-releases-open-source-models-that-utilize-evolution-to-design-disease-target-binders/ · https://latent.space/p/esmfold2 (note: ESM-3's open checkpoint is only the 1.4B `esm3_sm_open_v1`; the 98B is API-only, older non-commercial license).

## 2. De novo binder design

- ★ **BindCraft** (Pacesa et al., *Nature* 2025) — 10–100% success, **mean 46.3%** per-target; the usable baseline. https://www.nature.com/articles/s41586-025-09429-6 · https://github.com/martinpacesa/BindCraft
- ★ **BoltzGen: Toward Universal Binder Design** (Stärk et al., MIT Jameel Clinic, Nov 2025) — **MIT, weights + training + inference code, unrestricted commercial**; ~6 GB weights auto-download. Headline ~60–66% nanobody hit rate on novel targets (15 designs/target). https://github.com/HannesStark/boltzgen · https://jclinic.mit.edu/boltzgen/
- **RFdiffusion2** (Baker lab; *Nat Methods* 2025, code Sep 2025, MIT) — atom-level motif scaffolding, solved 41/41 benchmark active sites vs 16 for RFdiffusion. **RFdiffusion3 now appears in Baker-lab repos.** https://github.com/RosettaCommons/RFdiffusion2 · https://www.nature.com/articles/s41592-025-02975-x
- **RFantibody** — honest numbers are brutal: **0–2% per-target hit rate at ~10k designs/target**; AF3 ipTM filtering used to enrich. https://docs.tamarind.bio/tools/rfantibody
- **Chai-2** — 16% fully de novo antibody hit rate (20 designs/target, 52 targets, ≥1 hit for 50% of targets); ~20% VHH / 13.7% scFv. **Preprint + company claims only; no weights.** https://www.biorxiv.org/content/10.1101/2025.07.05.663018v1
- **AlphaProteo** (DeepMind, 2024) — still **closed, API only, not fine-tunable**; failed on TNF-α. New in Oct 2026: **AlphaProtein Novo** (enzyme motif scaffolding, Apache-2.0 code, *non-commercial weights*). https://github.com/google-deepmind/alphaprotein-novo
- **Reality check on all of the above**: in the Adaptyv Nipah NiV-G competition, aggregate hit rates were **RFdiffusion 3/60, BindCraft 1/100, BoltzGen 2/288**. Paper-reported rates do not transfer to blind targets.
- ★ **Meta-analysis of 3,766 experimentally characterised binders** (DigBioLab, bioRxiv 2025) — target-agnostic filters; **AF3 ipSAE_min + structural filters** is the best cheap triage available. https://www.biorxiv.org/content/10.1101/2025.08.14.670059 · https://github.com/DigBioLab/de_novo_binder_scoring
- **Inverse folding**: ProteinMPNN still the default; **LigandMPNN** for ligand/metal/NA contexts. 2026 successors (MoMPNN ICLR'26, HyInv) are self-reported and weight status unverified.

## 3. What is still bad

- **Antibody–antigen**: FoldBench (1,522 low-homology assemblies, *Nat Commun* 2025) — **>50% failure rates**, only AF3 exceeds 40% (45.4%). https://www.nature.com/articles/s41467-025-67127-3
- **Sampling, not scoring, is the bottleneck**: 41–76 of 99 Fv complexes had **no correct sample at any seed**. Better ranking alone would lift AF3 mean DockQ 0.37→0.52; extra sampling barely helps Boltz-1/Chai-1 (0.12→0.14). https://academic.oup.com/bioinformatics/article/42/4/btag136/8533244
- ★ **TCR–pMHC** (Frontiers Immunol. 2026, 265 class-I complexes, 7 tools): AF3 best (iRMSD 3.59 Å, DockQ 0.54), but **post-training-cutoff collapse is severe** — Boltz-2 DockQ 0.88→0.43, Boltz-2/Chai-1/TCRdock high-quality share →~0–3%. Failure modes: α/β chain swaps, CDR3 flexibility, non-canonical docking. Strong memorization signal. https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1869810/full · companion: https://academic.oup.com/bib/article/27/3/bbag289/8703116
- **Affinity ≠ structure**: Boltz-2's affinity head scored **near-random as a binder screen** (3.1% top-1 vs Protenix-v2's 29% on 1-in-50 POISK decoy trials); its confidence scores don't track error (317-cpd BindingDB benchmark, bioRxiv Sep 2026); unreliable >50-atom ligands; **no protein–protein affinity**. https://www.rowansci.com/blog/boltz2-faq
- **ipTM measures plausibility, not binding** — models discriminate wrong *antigen* far better than wrong *interface residues*. Long CDRH3 remains the hardest region.
- **Immunogenicity**: MHC-I roughly solved on common alleles; **class II trails by ~10–15 AUC points**, and TCR–pMHC specificity prediction generalizes **near random to unseen epitope–MHC pairs**. https://academic.oup.com/bib/article/27/6/bbag638/9102968
- **CASP16 verdict**: complex prediction "remains an unsolved challenge"; only modest gains over CASP15; ranking + stoichiometry are the named gaps. **CASP17 ran Apr–Nov 2026; results posted 29 Nov 2026, conference Rome 1–5 Dec 2026** — assessment papers will land in *Proteins* through 2027. https://predictioncenter.org/casp17/

## 4. Competitions you can actually enter

- **Adaptyv Bio / Proteinbase** is the real low-barrier wet-lab loop — free entry, any method, results published openly incl. negatives. Past rounds with full public data: EGFR-1 (2.5% hit), EGFR-2 (14%, best 1.21 nM), Nipah NiV-G (1,200 tested, 9.3%, best 0.37 nM), GEM×Adaptyv RBX1 @ICLR'26 (2.8%, best 23.7 nM). https://proteinbase.com/competitions
- **Anthropic × Adaptyv (Sep–Dec 2026)**: 5 challenges (EGFR, TNF-α, GLP1R agonist, TfR1, **KRAS G12D pMHC** — directly immune-receptor relevant), 5,000+ designs, $1M+ validation. **All challenge windows closed 9 Nov 2026; results pending** — mine it as a dataset, watch for the next round. https://proteinbase.com/competitions/anthropic-adaptyv-2026
- ★ **Crowdsourced Protein Design: Lessons From the Adaptyv EGFR Competition** (bioRxiv 2025) — read before entering any round. https://www.biorxiv.org/content/10.1101/2025.04.17.648362
- Also: **Changjiang Cup 2026 Global AI Protein Design Challenge** (nanobody/minibinder, free, reg. closed 30 Nov 2026) https://aiprotein.sjtu.edu.cn/rules ; **Poreva Open**; **IMMREP** TCR-specificity challenges (pure ML, laptop-scale) ; **Polaris Hub** https://polarishub.io and **PyTDC/TDC** https://arxiv.org/pdf/2505.05577 for standing leaderboards. No active Kaggle/NeurIPS protein competition found for 2026 (BELKA was 2024).
- Caution: **"Auditing widely used biomolecular benchmarks reveals systematic data inconsistencies"** https://pmc.ncbi.nlm.nih.gov/articles/PMC13425739/

## 5. Compute realism

- **Free Colab T4 (16 GB)**: small Boltz-2 predictions (2–10 min/run), trimmed BindCraft test runs, all ProteinMPNN/LigandMPNN, ESMC embeddings, all scoring/triage work. Ready notebooks: https://github.com/JKourelis/Colab_Boltz-2 · https://github.com/amiralito/BindCraft2_colab
- **24–32 GB consumer GPU (3090/4090)**: realistic single-target BindCraft campaigns (official guidance: **≥32 GB**), Boltz-2 on moderate complexes (devs suggest 40 GB ideal, 24–32 GB usually fine), BoltzGen, RFdiffusion2.
- **Cluster territory**: AF3-class Ab-Ag campaigns ≈ **10.8 h/10,000 models (AF3)** to **~40 h (OpenDDE)**; the 6-model POISK comparison cost **~9,000 GPU-hours**. Independent benchmarking is cluster work; *designing and triaging* is not.
- Practical lever: **5 seeds captures most attainable accuracy**; trim the target structure; ranking/filtering (ipSAE/pDockQ2/iPDE ensembles) buys more than extra sampling.

## Open-weights shortlist (all commercially usable unless noted)

| Tool | License | Link |
|---|---|---|
| Boltz-2 | MIT (code+weights) | github.com/jwohlwend/boltz |
| BoltzGen | MIT (code+weights+data) | github.com/HannesStark/boltzgen |
| Chai-1 | Apache 2.0 | github.com/chaidiscovery/chai-lab |
| OpenFold3-preview | Apache 2.0 | huggingface.co/OpenFold/OpenFold3 |
| Protenix-v1 | Apache 2.0 (v2 weights: verify) | github.com/bytedance/Protenix |
| ESMC / ESMFold2 / ESM Atlas | MIT (2026 Biohub release) | per Biohub/HF release |
| RFdiffusion / RFdiffusion2 | MIT | github.com/RosettaCommons/RFdiffusion2 |
| RFantibody | open | github.com/RosettaCommons/RFantibody |
| BindCraft | open | github.com/martinpacesa/BindCraft |
| ProteinMPNN / LigandMPNN | MIT | github.com/dauparas/LigandMPNN |
| **Not open**: AF3 (NC, gated), Chai-2/3, AlphaProteo, IsoDDE, AlphaProtein Novo weights (NC) | | |

**Caveats**: Protenix-v2 and ESM license claims come from conflicting secondary sources — verify against repo LICENSE files. BoltzGen/Chai-2/ESMFold2 hit rates are author-reported; the Adaptyv blind-competition numbers are the honest prior. Several bioRxiv DOIs returned by search use an unusual `10.64898` prefix; treat those specific preprint citations as needing a manual check.
