# Mathematical models of CAR-T cell dynamics: a technical inventory

*Stage 2 scan, focus area 1. Agent-generated. Section 6 (code availability) and
section 7 (open problems) are the operative parts.*

## 1. Population cellular-kinetic models (empirical, NLME)

**Stein et al. 2019** — *Tisagenlecleucel Model-Based Cellular Kinetic Analysis of CAR-T Cells*, CPT:PSP 8(5):285–295, doi:10.1002/psp4.12388 (PMC6539725). Not a compartmental ODE: an **analytic closed-form expansion/bi-exponential-decline curve** (solution of a De Boer–Perelson two-state effector→memory system). Parameters: fold-expansion, T_max, C_max, α (fast decline), F_B (fraction declining slowly), β (terminal). Tocilizumab/steroid effects enter as multiplicative scalars on expansion rate ρ. Data: **n=90** paediatric/young-adult r/r B-ALL from ELIANA + ENSIGN; **836 qPCR transgene-copy observations** (43 BLQ). Monolix NLME, log-proportional residual error, censored BLQ handling, 500-sample bootstrap. ~26 estimated quantities. **Weaknesses:** terminal t½ of 220 d extrapolated beyond ~1 yr follow-up; β has 82% η-shrinkage/23% RSE, F_B 53% shrinkage; several covariate RSEs >100%; authors concede the functional form is reachable from several distinct semi-mechanistic structures (structurally non-unique). **Code: partial** — `.mlxtran` model file plus a *simulated* dataset in Supplement S1.

**Mueller-Schoell et al. 2021** — *Early Survival Prediction Framework in CD19-Specific CAR-T Cell Immunotherapy Using a QSP Model*, Cancers 13(11):2782, doi:10.3390/cancers13112782. **5 ODEs**: T_N, T_CM, T_EM, T_Eff and CD19+ metabolic tumour volume. Expansion **Michaelis–Menten**; killing **MM in tumour**; differentiation strictly **first-order linear**; tumour grows logistically. Data: 24 (19 analysed) r/r LBCL, axi-cel; flow phenotype + PET metabolic tumour volume at baseline/1 mo/3 mo; 1,943 cytokine values tested only as **covariates** (none retained). NONMEM 7.4.3, FOCE-I, SIR, mixture model for bimodal expansion. **Explicit identifiability failures:** k5, K0, homeostatic proliferation and T_N/T_CM/T_EM death rates unidentifiable and fixed; fractional expansion RSEs 130–583% forced a shared expansion rate across three subsets; RUV 59–120% CV. **Code: on request.**

**Liu C. et al. 2021** — *Model-based Cellular Kinetic Analysis of CAR-T Cells in Humans*, Clin Pharmacol Ther 109(3):716–727 — meta-analysis across **217 patients, 7 trials**. **Derippe et al. 2023** — *Mechanistic Modeling of the Interplay Between Host Immune System, IL-7 and UCART19*, Cancer Res Commun 3(5), PMC10036133 — allogeneic elimination by host T cells + IL-7 kinetics (CALM trial).

## 2. Translational multiscale PK-PD / QSP (industry)

**Singh et al. 2019** — *Development of a quantitative relationship between CAR-affinity, antigen abundance, tumor cell depletion and CAR-T cell expansion*, mAbs 12(1):1688616, doi:10.1080/19420862.2019.1688616 (PMC6927769). Three nested layers: cell-level (~8 ODEs), PBPK (~19 ODEs across blood/lung/liver/spleen/kidney/GI/brain/other/tumour/LN), integrated (~24 ODEs with 4 signal-transduction transit states). **Binding = mass action**; **killing = hyperbolic/MM in complexes-per-cell** (Hill exponent γ in vivo); expansion = Hill in complexes; cytokine = saturating hyperbolic; tumour growth exponential→linear switch. Fitted to anti-EGFR and anti-HER2 affinity panels, xenograft biodistribution and TGI. Monolix SAEM, staged/sequential with many parameters fixed between stages. No formal identifiability analysis (CV% + PRCC only). **No code.** Key result: peak blood CAR-T driven more by tumour burden than by dose.

**Singh et al. 2021** — anti-BCMA bench-to-bedside, CPT:PSP 10(4):362–376, doi:10.1002/psp4.12598. Clinical layer: blood + bone marrow, effector and memory CAR-T with separate elimination, tumour burden linked to **sBCMA and serum M-protein**. Data: in vitro panel; RPMI-8226 NSG xenograft; **n=33 phase 1 MM (Raje NEJM 2019)**, 50–800 × 10⁶. Sequential fitting, ~17 estimated parameters, global SA only, **no code**. Internal inconsistency: transit time τ = 47.4 h in Table 1 vs 7.84 d in Results.

**Salem, Mugundu & Singh 2023** — CPT:PSP 12(9):1285–1304, doi:10.1002/psp4.13009: extends to CD4+/CD8+ and four immunophenotypes, two affinity variants (FMC63 vs CAT19).

**Hardiansyah & Ng 2019** — *Quantitative Systems Pharmacology Model of CAR T-Cell Therapy*, Clin Transl Sci 12(4):343–349, doi:10.1111/cts.12636. ~8 states: CAR-T effector and memory in blood and tissue, CLL B cells, IL-6, IL-10, IFN-γ. Cytokines zero-order secretion + first-order decay, **IL-10 inhibiting IFN-γ**. **Fitted to n=2 CLL patients** digitised from figures. 7 parameters; software unnamed; no identifiability analysis; **no code**. Smallest data/parameter ratio in the field.

**Kim SJ, Mugundu GM, Singh AP 2024** — *Translational PK–PD model for in vivo CAR-T-cell therapy delivered using CAR mRNA-loaded polymeric nanoparticle vector*, Clin Transl Sci 17(12), doi:10.1111/cts.70101. **The only in vivo CAR-T dosing model.** Tracks NP disposition → intracellular free mRNA → transient surface CAR on circulating T cells, with literature binding kinetics. Fitted jointly to in vitro + in vivo; unknown parameters CV<30%; **global SA identifies intracellular mRNA stability as the dominant driver**. No code; no clinical data.

## 3. Mechanistic T-cell-state models

**Kirouac, Zmurchok, Zandstra et al. 2023** — *Deconvolution of clinical variance in CAR-T cell pharmacology and response*, Nat Biotechnol 41(11):1606–1617, doi:10.1038/s41587-023-01687-x (PMC10635825). The most carefully specified clinical model. **8 states**: two dose compartments, T_M, T_E1 (non-killing effector), T_E2 (killing effector), T_X (exhausted), tumour B cells, and a transient **antigen** compartment B_A that *delays* fate decisions. All four fate transitions are **Hill functions of B_A** with shared half-max B50 and state-specific exponents — the "antigen-driven toggle switch". Effector proliferation uses a **2^N doublings source term** rather than a transit chain. Data: Kymriah/CLL digitised group means (Fraietta 2018: CR n=8, PR n=5, NR n=25) and Abecma phase 1 MM (n=33; Pearson r = 0.59 PK, 0.74 tumour). **Particle swarm optimisation** (MATLAB SimBiology, 100 particles × 100 iterations, 12 runs per group → 36 parameter sets). **27 parameters.** Authors **explicitly state the parameters are non-identifiable**, mitigating with 12-run ensembles, PCA on log-parameters, and 10% local SA. Held-out comparison: Stein n=91, Locke ZUMA-1 covariates, Abecma phase 2 n=128 extrapolated to 1 yr. **Code: YES — MATLAB + R at Zenodo 10.5281/zenodo.6886414; parameter matrices in Supplementary Data 1; scRNA-seq GSE197215/GSE197268.** Best transparency of any clinical CAR-T model.

**Varakunan, Stadt & Kohandel 2025/26** — arXiv:2509.19536 (v2 Mar 2026). Minimal extension of Kirouac adding explicit CD4 helper → CD8 proliferation/cytotoxicity/memory-regeneration; virtual patients + parameter noise + feed-forward NN to test prediction limits.

## 4. Applied-mathematics models (MOLAB and others)

**León-Triana et al. 2021** — *CAR T cell therapy in B-cell ALL: Insights from mathematical models*, CNSNS 94:105570, arXiv:2003.10236. **5 ODEs**: C (CAR-T), L (leukaemic), B (mature B), P (CD19− HSC), I (CD19+ B progenitors). **Everything bilinear mass action, no Hill or MM anywhere.** Deliberate design choices: **no spontaneous CAR-T proliferation** (expansion strictly antigen-driven) and **no death-on-killing term**. Parameters *taken from literature ranges*; **no fitting to patient data and no parameter estimation procedure.** Analytic result: closed-form max CAR-T expansion; prediction that infused dose does not critically affect outcome. **No code.**

**Martínez-Rubio et al. 2021** — *A Mathematical Description of the Bone Marrow Dynamics during CAR T-Cell Therapy in B-Cell Childhood ALL*, IJMS 22(12):6371. **7 ODEs** (B0 Pro-B CD19− not killed, B1 Pre-BI, B2 Pre-BII, B3 immature B, L, C_A activated, C_M memory). Activation **is MM** in total CD19+ load; killing remains **mass action**. No formal fitting; 4,000 virtual patients; Sobol global SA; **Data Availability = "Not applicable"**.

**Pérez-García et al. 2021** — *CAR T cells for T-cell leukemias*, arXiv:2004.14291, CNSNS. **Fratricide** as the central nonlinearity; reproduces ex vivo expansion failure; predicts control but not eradication. Qualitative.

**Owens & Bozic 2021** — *Modeling CAR T-Cell Therapy with Patient Preconditioning*, Bull Math Biol 83:42, doi:10.1007/s11538-021-00869-5. Four populations: tumour, endogenous T cells, CAR T cells, lymphodepleting chemotherapy concentration. **The point of the model is the schedule** — same dose and same total chemotherapy delivered differently gives different outcomes. **Not fitted to patient data. Code: "contact the authors".**

**Barros et al. 2021 (CARTmath)** — Cancers 13(12):2941. Three ODEs for immunodeficient mice; calibrated to CAR-T123/HDLM-2 and CAR-T19/RAJI. **Code: YES — github.com/tmglncc/CARTmath + web simulator at cartmath.lncc.br.**

**Sahoo et al. 2020 (CARRGO)** — J R Soc Interface 17(162):20190734. Lotka–Volterra predator–prey with logistic glioma growth; 5 parameters; fitted to real-time cell analyser traces. De facto baseline in vitro model.

**Kimmel, Locke & Altrock 2021** — hybrid deterministic/stochastic, switching to Gillespie CME below ~100 tumour cells; **stochastic cure alone cannot explain patient heterogeneity**. (Venue from secondary citation, unverified.)

**Liu L, Ma C, Zhang Z, Witkowski MT, Aifantis I, Ghassemi S, Chen W 2022** — *Computational model of CAR T-cell immunotherapy dynamics in B-ALL*, J Immunother Cancer 10(12):e005360, doi:10.1136/jitc-2022-005360. **4 states**: CD19+ tumour, CD19− tumour, activated CAR-T, non-activated. Logistic growth; **MM-saturating killing, proliferation and activation**; antigen loss as a **mutation flux k_m**; bystander killing of CD19−. Exhaustion *not* modelled. Data: **209 B-ALL patients from 10 trials**, binned into 32 cohorts. **Monolix SAEM.** Genuine held-out validation: 6 reserved patients, 74.38% overall accuracy; 1,600 virtual patients. **Formal identifiability: SIAN says all parameters globally structurally identifiable; Monolix FIM correlations max ~0.8.** **Code + data: YES — github.com/Lunan12/CAR-T-model.** With Kirouac, the strongest reproducibility package in the field.

**Farman, Walker, Pule & Page 2026** — arXiv:2608.17955. **BEAM model** (Blast, Effector, Activated, Memory), calibrated against the **FELIX trial of obe-cel**. Memory persistence covers low-burden residual disease while effector persistence clears blasts from immune-privileged sites; cytotoxicity-vs-surveillance trade-off.

**Chulián, Niño-López, Picón-González & Rosa 2026** — arXiv:2607.07261. Head-to-head **ODE vs PDE** with *bidirectional* phenotypic switching driven by CAR-T activity. Explicitly qualitative, **not calibrated**.

**Mostolizadeh, Afsharnezhad & Marciniak-Czochra 2018** — Numerical Algebra, Control and Optimization 8(1):63–80, doi:10.3934/naco.2018004. Earliest CRS-aware ODE model. Analytical, not data-fitted.

**George & Levine 2023 (TEAL)** — eLife 12:e82786. **Note: TEAL is not a CAR-T model** — a **discrete-time stochastic process** on the number of targets visible to an adaptive immune system, where antigen-loss rate is either fixed or *chosen optimally by the tumour*. eLife reviewers criticised the penalty term as insufficiently grounded. Useful as a conceptual frame for CD19− relapse; no CAR-T pharmacology, no fitting.

## 5. Review and critique literature

- **Sant'Anna LE, Roy R, Schwab JC, Perez JI, Mayalu MN.** *CAR T Cells from Code to Clinic*, arXiv:2511.03873; published in **Cell Systems 2026**, S2405-4712(26)00198-5. Organises by *translational goal*. Central critique: *"One of the central challenges to many of the studies covered in this perspective was the inability to fully constrain model parameters due to a lack of supporting data."* Table 2 lists three structural challenges — changing cell states, interactions with Tregs/MDSCs/TAMs, spatial dynamics. Box 2 discusses AIC/BIC and **SINDy** as a data-driven alternative to hypothesis-driven structures "vulnerable to author bias."
- **Kirouac DC, Zmurchok C, Morris D.** *Making drugs from T cells*, npj Syst Biol Appl 10:31 (2024), doi:10.1038/s41540-024-00355-3. Criticisms: empirical models are "constrained to interpolation within the bounds of the training data"; patient-level data is withheld and population averages "obscure individual variability"; raw cell counts are "highly dependent upon specifics of the assay design" (rate constants are the invariant quantity); the transcriptomic small-N/large-P problem; product-intrinsic and patient-intrinsic factors are confounded because the product is made from the patient's cells.
- **Chaudhury A, Zhu X, Chu L, Goliaei A, June CH, Kearns JD, Stein AM.** *CAR-T Cell Therapies: A Review of Cellular Kinetic-Pharmacodynamic Modeling Approaches*, J Clin Pharmacol 60(S1):S147–S159 (2020) — original taxonomy paper.
- **Putignano G et al.** *Mathematical models and computational approaches in CAR-T therapeutics*, Front Immunol 16:1581210 (2025). **Its Table 1 is the single most useful artefact: 31 studies, 2019–2024, with parameter counts ranging from 5 (Sahoo) to 59 (Shah).** Argues "less is often more"; most Table-1 studies are purely in silico with no model-to-trial comparison; bone-marrow dynamics largely unmeasured because clinical data are peripheral blood.
- **González Vázquez A & Villaverde AF.** *Analysing the Structural Identifiability and Observability of Mechanistic Models of Tumour Growth*, Bioengineering 12(10):1048 (2025), doi:10.3390/bioengineering12101048. **The hard quantitative critique.** 20 ODE models analysed with STRIKE-GOLDD. Immunotherapy models are "the weakest family, largely due to overparameterisation." Two CAR-T models: the **CRS model (Santurio et al.) — only 13 of 23 parameters identifiable and *none* of the state variables observable**; the **HCART model (Barros et al.) — ϕ, ρ, γ unidentifiable; effector and memory states unobservable.** **Code: model files in github.com/afvillaverde/strike-goldd v4.2.2 — directly reusable.**
- A PAGE 2025 abstract makes the same practical-identifiability argument: structural richness is outrunning data, which is "sparse and limited to a few peripheral readouts".

## 6. Code and parameter-table availability

| Model | Public code | Public parameter table |
|---|---|---|
| Kirouac 2023 | **Yes** — Zenodo 10.5281/zenodo.6886414 (MATLAB+R, non-commercial) | **Yes** — Table 1 (27 params + PSO bounds), Suppl. Data 1 (36 sets × 4 groups) |
| Liu 2022 JITC | **Yes** — github.com/Lunan12/CAR-T-model (code **and** data) | Yes — Tables S5–S6 |
| CARTmath (Barros 2021) | **Yes** — github.com/tmglncc/CARTmath + web simulator | Yes |
| Stein 2019 | **Partial** — `.mlxtran` + *simulated* dataset only | Yes — Table 1 |
| Villaverde identifiability suite | **Yes** — STRIKE-GOLDD `models/` | n/a |
| Mueller-Schoell 2021 | On request | Yes — Table 1 (~31 entries) |
| Owens & Bozic 2021 | On request | Yes |
| Singh 2019 / 2021 / Salem 2023 | **No** | Yes — Table 1/2 with RSE% |
| Hardiansyah & Ng 2019 | **No** | Yes — Table S2 |
| MOLAB (CNSNS 2021, IJMS 2021, T-ALL) | **No** | Yes — ranges, not point estimates |
| Kim/Mugundu/Singh 2024 | **No** | Yes |

## 7. Open problems and known weaknesses

1. **Structural non-identifiability is documented, not hypothetical.** Villaverde shows published CAR-T models with 10/23 parameters unidentifiable and *zero* observable states. Kirouac state their own 27-parameter model is non-identifiable and substitute an ensemble of 36 PSO solutions for a unique fit. Mueller-Schoell had to fix 6+ parameters outright.
2. **Observability, not just identifiability, is the binding constraint.** Clinical observables are essentially: qPCR vector copies (or flow CAR+), one tumour-burden surrogate, and sometimes B-cell counts. Memory/effector/exhausted subsets are latent. Models with 4–8 T-cell states fitted to 1–2 observable channels are **unobservable by construction**.
3. **Parameters vs data points.** Stein: ~26 estimated quantities from 836 observations across 90 patients (best ratio in the field). Hardiansyah & Ng: 7 parameters from 2 digitised patients. Kirouac: 27 parameters from digitised *group means*. Across the literature: 5 to 59 parameters.
4. **Digitised group-mean data.** Many models fit curves extracted from published figures because patient-level data are not released. **Group averaging destroys exactly the inter-patient variance these models claim to explain.**
5. **Almost no held-out validation.** Liu 2022 (6 held-out patients, 74% accuracy) and Kirouac's extrapolation to Abecma phase 2 are the exceptions. Most "validation" is virtual-patient simulation using parameters from the same fit.
6. **Functional forms are unconstrained by data.** Mass action (MOLAB), Michaelis–Menten (Mueller-Schoell, Liu), and Hill with fitted exponents (Kirouac, Singh) are all used for the *same* couplings, with **no study discriminating between them on clinical data.**
7. **Cytokines are either absent, covariates, or fitted to n≈2.** Mueller-Schoell measured 1,943 cytokine values and retained none.
8. **Exhaustion is modelled, rarely measured.** Inferred from population kinetics, not from exhaustion-marker time courses.
9. **Bone marrow and tissue compartments are structurally present but empirically empty.** Blood→marrow conversion factors are assumed.
10. **Spatial and well-mixed models have not been reconciled.** Chulián 2026 is the first explicit ODE-vs-PDE comparison, and it is uncalibrated.
11. **Antigen-loss mechanism is unresolved:** mutation flux (Liu 2022), basal + CAR-T-driven switching, bidirectional plasticity (Chulián 2026), optimal adaptive strategy (TEAL). Mutually inconsistent; no study discriminates them on patient data.
12. **Fratricide, trogocytosis and allogeneic rejection** are each handled by exactly one model and not integrated with anything else.
13. **Reproducibility is the exception.** Three repositories across roughly thirty published models. Industry QSP models (Singh family), which carry the most regulatory weight, release no code.
14. **Model selection is ad hoc.** Only Kirouac is reported to have applied AIC/BIC; SINDy-style structure discovery has been applied to in vitro assays only, never to clinical CAR-T data.

**Caveats:** venue details for Kimmel/Locke/Altrock taken from secondary citations. "Mueller-Schoell" is the axi-cel/NHL Cancers 2021 QSP model, not a tisagenlecleucel popPK paper (that is Stein et al. 2019). "TEAL" is George & Levine's tumour-evasion framework and is not a CAR-T model.
