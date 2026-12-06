# Mathematics of dosing schedules for self-amplifying, transient therapies

*Stage 2 scan, focus area 1. Agent-generated.*

> **Correction recorded at the top of this file.** An earlier summary in this
> project stated that Kim/Mugundu/Singh 2024 found an *inverse* relationship
> between dose/frequency and effect. **That is wrong.** The verbatim result is:
> *"altering the dose directly varied the maximum % CAR expression while an
> inverse relationship was observed between the dose and the difference between
> the peak and trough of the effect."* Dose ↑ → peak %CAR ↑ (direct); dose ↑ →
> peak-to-trough *swing* ↓ (inverse). Shortening the interval does the same.
> Their recommended regimen is **more drug, more often** (2× dose, q5d vs q7d).

## 1. Optimal control in cancer / immunotherapy dosing

**Geometric optimal control (canonical equations).** Ledzewicz & Schättler, *Optimal Bang-Bang Controls for a Two-Compartment Model in Cancer Chemotherapy*, JOTA 114:609–637 (2002), doi:10.1023/A:1016027113579 — singular controls are *not* optimal there; bang-bang is, with transversality conditions at switching surfaces. Book: Schättler & Ledzewicz, *Optimal Control for Mathematical Models of Cancer Therapies*, Springer IAM 42 (2015), doi:10.1007/978-1-4939-2972-6. **Structural lesson: control entering linearly + linear cost → bang-bang; quadratic cost → smooth/singular arcs.** Much of the literature's "metronomic vs MTD" conclusion is an artefact of that cost choice. Increasing tumour heterogeneity shifts optima from upfront bang-bang toward singular sub-maximal arcs.

**Dose density.** Citron et al., *JCO* 21:1431–1439 (2003), doi:10.1200/JCO.2003.09.081 (CALGB 9741: DFS RR 0.74, OS RR 0.69). Theory is Norton–Simon: kill rate ∝ instantaneous Gompertzian growth rate, so compress intervals rather than raise dose.

**Metronomic vs MTD.** Benzekry & Hahnfeldt, *J Theor Biol* 335:235–244 (2013), doi:10.1016/j.jtbi.2013.06.036 — MTD vs metronomic at matched total dose. Review: *Semin Cancer Biol* 35:53–61 (2015). Optimal-control extension of the Hahnfeldt angiogenesis model: Bodzioch, Bajger & Foryś, *J Cancer Res Clin Oncol* (2021), doi:10.1007/s00432-021-03657-9 — reframes the objective as *maintenance, not eradication*, and gets low-dose continuous as optimal.

**Adaptive therapy.** Gatenby, Silva, Gillies & Frieden, *Cancer Res* 69:4894 (2009), doi:10.1158/0008-5472.CAN-08-3658. Prostate trial: Zhang, Cunningham, Brown & Gatenby, *Nat Commun* 8:1816 (2017), doi:10.1038/s41467-017-01968-5 (Lotka–Volterra, 3 subpopulations); follow-up *eLife* 11:e76284 (2022) (median TTP 33 vs 14.3 mo; OS 58.5 vs 31.3 mo). **Read the critique:** Mistry, Matters Arising, *Nat Commun* 11:6435 (2020), doi:10.1038/s41467-020-20174-4.

**The theory paper that matters most.** Viossat & Noble, *A theoretical analysis of tumour containment*, *Nat Ecol Evol* 5:826–835 (2021), doi:10.1038/s41559-021-01428-w — proves containment is optimal/near-optimal for *time-to-progression* but MTD wins for *rapid burden reduction*, and degenerates to MTD when Cmax is too low to stabilise. Extended: Alvarez & Viossat, *J Math Biol* (2024), doi:10.1007/s00285-024-02062-3. Related: Strobl et al., *Cancer Res* 81:1135 (2021); West et al., *Cancer Res* 80:1578 (2020); **Strobl et al., *Cell Syst* 15:510 (2024), doi:10.1016/j.cels.2024.04.003 (modulate vs skip — directly relevant to dose-vs-interval).**

**MPC and RL.** Chen, Kirkby & Jena, *Comput Methods Programs Biomed* 108:973 (2012) (MPC + moving-horizon estimation). Noble et al., *J Theor Biol* 264:990 (2010) (adaptive MPC, ALL maintenance). **Eastman, Przedborski & Kohandel, *Sci Rep* 11:17882 (2021), doi:10.1038/s41598-021-97028-6 (RL schedules more robust to parameter misspecification than optimal control).** Gallagher et al., *Cancer Res* 84:1929 (2024) (model-driven deep RL, "virtual twin"). Brady-Nicholls et al., *Neoplasia* 23:851 (2021).

## 2. The self-amplifying/transient oddity

**No published model currently couples transient mRNA delivery to antigen-driven CAR-T expansion.** Kim 2024 models expression only; the CAR-T expansion models model cells only. That is the gap.

Cell-side models with usable equations: Stein et al., *CPT:PSP* 8:285 (2019) (expansion→biexponential contraction — canonical self-amplifying-drug PK form). Singh et al., *MAbs* 12:1688616 (2020). **Kimmel, Locke & Altrock, *Proc R Soc B* 288:20210229 (2021), doi:10.1098/rspb.2021.0229 — ecological competition between CAR-T, normal T cells and tumour, with stochastic extinction; predicts a second infusion needs renewed lymphodepletion to expand.** Paixão et al., *Cancers* 14:5576 (2022) (CARTmath, single vs fractionated dosing). Santurio et al., *PLoS Comput Biol* 21:e1012908 (2025) (CRS timeline). Sahoo et al., *J R Soc Interface* 17:20190734 (2020). Derippe et al., *Cancer Res Commun* 2:1532 (2022).

**Conceptual framework purpose-built for this question:** Hu, Zhu & Zheng, *In vivo CAR-T cell generation: a production-rate framework linking vector and cellular pharmacology*, *Front Immunol* 17:1939127 (2026), doi:10.3389/fimmu.2026.1939127, PMC13631744. Defines r_app,c(t)=dN_CAR,c/dt = p_c(t)+q_c(t), an emergent boundary condition C₀^emergent = N_CAR,c(τ_g), and functionally weighted exposure E_functional = ∫₀ᵀ N_CAR,c(t)·η(t)dt. Three constraints: **niche competition without lymphodepletion, founding-state lock-in, antigen-encounter timing mismatch** — plus four falsifiable predictions (Prediction 1: nominal vector dose is a weak predictor of cellular output). **Equations are definitional, not fitted; the authors say so.**

**Oncolytic virus (closest self-amplifying analogue).** Dividing total dose across injections lowers peak viral load and reaches eradication at much lower total dose; ~10-day spacing dominated single bolus (arXiv:1911.12876). Impulsive + feedback control of an adenovirus model: PMC7428268.

**Prime-boost interval (best-studied boost-timing mathematics).** Garg/Mittal et al., *Front Immunol* 12:776933 (2021), doi:10.3389/fimmu.2021.776933 — stochastic germinal-centre model; low-dose prime + delayed boost raises selection stringency; **predicts an intermediate optimal antigen half-life, i.e. a genuine interior optimum.** Castiglione et al., *Comput Math Methods Med* 2012:842329 (boost must arrive after prime-induced contraction). Pasin et al., *J Virol* 93:e00579-19 (2019) (Ebola Ad26/MVA ODEs, fitted). Voutouri et al., *PNAS* 120:e2211132120 (2023).

## 3. Kim SJ, Mugundu GM, Singh AP — full detail

*Clin Transl Sci* 17:e70101 (2024), doi:10.1111/cts.70101, **PMC11655386** (open access; Appendix S1 full equations/initial conditions, **Appendix S2 the mrgSolve simulation code**). Takeda Cell Therapy Clinical Pharmacology.

**Structure.** Two sequentially fitted layers. (a) *In vitro cell-level*: anti-CD8 antibody-conjugated **polymeric** NP binds CD8 (k_on, k_off) → internalises (k_int) → releases free intracellular mRNA → mRNA degrades (k_deg_trans, lumping intracellular degradation *and* endosomal escape) and drives surface CAR formation via a **Hill/Emax** term plus protein degradation k_deg; untransduced CD8 T cells proliferate at kg_cell. (b) *In vivo*: NP PK as a 2-compartment model with linear central elimination, **fitted to a different nanoparticle's %ID data** (Guo et al. 2013), then fixed and linked to the cell layer. Monolix 2023R1 (SAEM), simulated in mrgSolve.

**Parameters (Table 2).** k_deg_trans 0.0370 /h (est., RSE 10.5%); k_int 0.0133 /h, k_on 0.00202 /pM/h, k_off 3.60 /h, kg_cell 0.0134 /h, R_total 2483 pM (literature-fixed); Emax fixed 1. *In vitro*: EC50 941 pM, **Hill n1 = 13.09** (near-switch), k_deg 1.45 /h. *In vivo*: EC50 124 pM, **n1 = 1.71**, k_deg 0.0780 /h. NP PK: k 0.0860 /h, k12 0.640, k21 0.610, V1 7.87 mL. **IIV RSEs on in vivo EC50/n1/k_deg are 80–93% — weak.**

**Data.** In vitro from Parayath et al., *Nat Commun* 11:6080 (2020). In vivo: NSG mice, 1×10⁶ Raji-ffluc, reconstituted with 1×10⁷ CD3+ human T cells, **six weekly 50 µg doses**, flow 2 d after each dose. Efficacy target = the measured **10.7 ± 3.6% CAR+ of CD8+** at which survival was statistically indistinguishable (p=0.45) from 1.2×10⁷ CAR-T/kg ex vivo product.

**Simulations.** Dose 0.5–10×, interval q3d–q14d. Original q7d gives complete loss of CAR expression before re-dosing. **Proposed optimum: 2× dose, q5d.** GSA (Sobol + PRCC, 50,000 samples, AUC₀₋₁₄d output): k_deg_trans, k_deg and EC50 most sensitive, all negatively correlated.

**Mechanism of the peak–trough compression (agent's reading, not the authors'):** saturating Emax with finite Hill coefficient — raising dose pushes the peak into saturation while the trough still rises along the steep part, so the swing narrows. **There is no feedback, no amplification, no antigen, no tumour compartment and no anti-PEG/ADA term anywhere in the model.** The effect is a property of a saturating static nonlinearity driven by linear PK.

**Stated limitations.** Single dose level only (nonlinear PK untestable); no translation time delay (Mager–Jusko transduction fit worse); endosomal escape lumped; NP PK borrowed from a different particle.

**Follow-ups (18 citations, no rebuttals).** Most useful: **Odujinrin & McClelland, *Clin Transl Sci* (2026), doi:10.1111/cts.70756, PMC13741396** — scoping review of mechanistic CAR-T dose modelling against ICH M15; classifies Kim 2024 as "direct, preclinical, no human evaluation," and concludes across 20+ models that **expansion is driven more by tumour burden, antigen engagement, product attributes and lymphodepletion than by nominal dose**. Also: Desai et al., *AAPS J* (2026), PMID 42760488; Park, Mugundu & Singh, *Clin Transl Sci* (2025), doi:10.1111/cts.70146 (CD19 CAR-T in SLE); Zhou et al., *Clin Pharmacol Ther* (2025), PMID 40083288. Predecessor LNP-mRNA platform model: **Miyazawa, Liu & Bazzazi, *Front Nanotechnol* 6:1330406 (2024) — separates intracellular mRNA degradation (0.1232 /h) from endosomal escape (0.0056 /h)**; whole-body version: *J Pharmacokinet Pharmacodyn* (2026), doi:10.1007/s10928-026-10052-9.

## 4. Constraints that break naive schedules

**Anti-PEG / accelerated blood clearance (ABC).** Ishida & Kiwada, *Biol Pharm Bull* 38:417–424 (2015), doi:10.1248/bpb.b14-00653 — complement activation rises **linearly** with anti-PEG IgM, but hepatic uptake **saturates**; hepatic uptake, not IgM binding, is rate-limiting; only 15–17% of circulating anti-PEG IgM binds the second dose. No IgM→IgG class switch on repeated injection. Seroprevalence is a mess: 0.2% (1984) to >90% (2019), ~44% in Han Chinese adults, titres 1:12–1:3,000 — assay-dependent, not comparable across studies. Modern mRNA-LNP: Hassanel et al., *Nanoscale Horiz* 10:3396 (2025).

**The two most schedule-relevant papers (Macfarlane/Perrie):** *Int J Pharm* 706:127567 (2026), doi:10.1016/j.ijpharm.2026.127567 — reduced expression after prior LNP exposure occurs with **empty/polyA LNPs too**, so it is carrier- not payload-driven; and *Eur J Pharm Biopharm* (2026), doi:10.1016/j.ejpb.2026.115315 — **explicit interval sweep: 1-week prime-boost gives low antibody and suppressed repeat-dose expression; ≥2 weeks recovers; at 3 weeks SM-102 expression still suppressed at 6 and 24 h while MC3 recovers by 24 h.** This is the quantitative interval-dependence the control problem needs, and **it says shorter is worse — directly opposing Kim's q5d recommendation.**

**Complement / CARPA.** Szebeni's framework: C5a as the acute-reaction mediator; **pig is the sensitive model, rodents are not** (so NSG-mouse schedules cannot see this term at all); activation depends on surface chemistry, charge and size. Reviews: doi:10.1515/ejnm-2012-0002, doi:10.1515/ejnm-2015-0002. No published dose-rate or infusion-rate threshold for LNPs.

**Viral-vector re-administration.** Petry et al., *Gene Ther* 15:54 (2008), doi:10.1038/sj.gt.3303037 (NAb titre vs viral dose vs re-administration expression — closest thing to a dose-response curve). Halbert et al., *J Virol* 72:9795 (1998) and Manning et al., *Hum Gene Ther* 9:477 (1998) (transient immunosuppression at *first* exposure enables redosing). Meliani et al., *Nat Commun* 9:4098 (2018) (tolerogenic rapamycin NPs enable re-administration). **No repeat-dose NAb data findable for UB-VV111 or Interius.**

**Target-cell / niche depletion.** Kimmel, Locke & Altrock is the explicit model: a second infusion fails without renewed lymphodepletion because the homeostatic niche is occupied. Empirically: Hirayama et al., *Blood* 133:1876 (2019); Gauthier et al., *Blood* 137:323 (2021) (outcomes after a *second* CD19 CAR-T infusion). For CD8-targeted LNPs **the self-depletion term is structural — the CD8 pool is both the substrate and the effector**; the fratricide literature for T-cell-antigen CARs (CD7, CD5, SLAMF7) is the closest formalisable analogue. **A second, underappreciated loop: a CD19 CAR depletes the B cells that make anti-PEG IgM, so the ABC term may *decay* with successful dosing — no paper models this.**

**Clinical precedent for fractionation:** obe-cel (Aucatzyl, 2024) uses a fixed total dose delivered split, scheduled on bone-marrow blast burden — Jabbour et al., *Haematologica* 111:1999 (2026), doi:10.3324/haematol.2025.288587.

## 5. Immunological memory and timing

**Weber et al., *Science* 372:eaba1786 (2021), doi:10.1126/science.aba1786, PMC8049103 (Mackall lab):** rest induced either by FKBP destabilising-domain CAR downregulation or by dasatinib. **4 days of rest suffices:** 4-day rest windows (D7–11 or D11–15) produced ~19,000 and ~15,500 ATAC peak changes versus ~2,300 and ~2,000 in continuously-ON cells — **rest is a larger epigenetic perturbation than continued signalling.** AP-1 family motifs (BATF, JUNB, NFATC2) close; TCF7/TCF7L2, LEF1, RUNX, FOXO open; TOX and T-bet down, TCF1/LEF1/CD62L/CD45RA up. Duration of rest correlates with degree of reversal. **Pulse schedules in vivo: a 3-day dasatinib / 4-day off cycle gave more durable responses and better survival in Nalm6 and 143B than vehicle *or* every-other-day dasatinib — a real duty-cycle optimum, not monotone in drug exposure.** Follow-on: Rouce, *Blood* (2025), doi:10.1182/blood.2025029272. Related: Hou et al., *Cancer Immunol Res* 13:47 (2025); Chen et al., *Transl Oncol* (2024).

Hu et al. (2026)'s **"antigen-encounter timing mismatch"** — nascent CAR-T engaging antigen before CAR density and signalling competence are established — is the in-vivo-CAR-T-specific version of this, mapped to their η(t) term.

## Unanswered questions

1. Is the Kim peak–trough compression an artefact of the saturating Emax, or would it survive addition of an amplification term? **No one has tested this.**
2. Macfarlane/Perrie say short intervals suppress repeat-dose expression; Kim's model (no ABC term) recommends q5d. **Which wins at q5d in vivo, and at what dose?**
3. Does the ABC/anti-PEG term apply at all when the payload is a B-cell-depleting CAR? Does successful dosing erode its own clearance barrier?
4. What is the actual functional form of CAR-T amplification downstream of transient mRNA expression — does a 48-hour CAR window produce enough antigen engagement to trigger self-sustaining expansion, and is there a threshold %CAR below which it does not?
5. Is there an interior optimum in the dosing interval from the exhaustion/rest mechanism (too short → exhaustion; too long → loss of the expanded pool), and where is it relative to the mRNA half-life (~19 h at k_deg_trans = 0.037/h)?
6. What does the CD8-targeted LNP do to the CD8 compartment itself across six doses? Is substrate depletion a first-order term?
7. Does the control problem have bang-bang or singular structure once amplification and ABC are both present, and does the linear-vs-quadratic cost artefact decide the answer here as it does in chemotherapy models?
8. Is the in vivo Hill coefficient really 1.71 (vs 13.09 in vitro)? **If the true in vivo response is switch-like, interval matters far more than dose, and the optimum changes qualitatively.**
9. Can CARPA be modelled at all from rodent data, given rodents do not show it?
10. Does adaptive-therapy logic (containment, Viossat–Noble) apply when the effector is manufactured in situ and the "resistance" is immunity to the vector rather than to the drug?
11. Is any of this identifiable? Kim's own IIV RSEs are 80–93%, p_c(t)/q_c(t) in Hu et al. are explicitly non-identifiable from peripheral blood, and there is still **only one dose level in the published record**.
12. No one has written down a model containing both the mRNA PK and the antigen-driven expansion-contraction. **Is that because it is hard, or because nobody has had both datasets?**
