# From "inject a nanoparticle" to "a CAR-T cell exists": what is actually measured

*Stage 2 scan, focus area 1. Agent-generated. The most important section is the
last one: the steps with no usable quantitative data.*

## 1. Biodistribution of targeted LNPs after IV dosing

Best mechanistic dataset: **Parhiz et al., *Mol Ther Nucleic Acids* 2024;35:102175, doi:10.1016/j.omtn.2024.102175** — the only published PBPK model built specifically on antibody-conjugated LNPs. Mice, 8 µg mRNA/mouse, ¹²⁵I-labelled LNP, n=3/timepoint. Fitted organ uptake clearances (mL/h), bare vs IgG-coated: liver 16.3 → 5.64; spleen 0.656 → 1.41; lung 0.134 → 0.272; kidney 0.428 → 0.836; blood 1.96 → 5.32. Intracellular LNP degradation k_deg = 1.00–1.21 h⁻¹. Conjugation (~80 mAb/LNP) grew particles 82.5 → 100 nm. ICAM-targeted LNPs put **~100 %ID/g in lung**.

Two numbers worth flagging:
- **Total recovery of injected dose at the first timepoint was only 54.6% (bare), 72.4% (PECAM), 84.2% (IgG)** — 15–45% of the dose is unaccounted for.
- IgG coating *lowered* the luciferase production rate constant **3- to 17-fold** versus bare LNP despite similar or better organ exposure — antibody conjugation appears to degrade per-particle escape/translation efficiency. Peak luciferase 4.5 h post-injection.

Untargeted comparators: ALC-0315 ≈60% of dose to liver (peak 294 µg/g at 3 h, 25% of peak still present at 2 weeks); ALC-0159 ≈20%; initial plasma t½ 1.62 h, terminal 139 h (rat, 1 mg/kg). Human mRNA-1944: mRNA t½ ≈80 h, ionizable lipid ≈7 h. Mouse mRNA blood t½ 8.6 h (range 10.1–22.1 h). Liver:spleen protein expression ratio ≈5–20 for IV MC3. ApoE adsorption after PEG-lipid shedding → LDLR-mediated hepatocyte uptake is the canonical default route; **PEG-shedding half-lives and ApoE stoichiometry are not quantified anywhere.** Antibody conjugation is *thought* to block ApoE adsorption and redirect to Fc-dependent uptake — hypothesis, stated as such by Parhiz.

**No quantitative data at all:** the fraction of an injected targeted-LNP dose that physically lands on a T cell. Every published biodistribution is organ-level.

## 2. Binding and uptake into T cells

**Receptor numbers.** Only CD3 and CD8 have published absolute figures, and they disagree by 10-fold across methods: ABC assays give CD3 46,000–134,000 and CD8 191,000–269,000 sites/cell (Denny et al., *Cytometry* 1996;26:265); kinetic-titration gives CD3 6.6–7.8×10⁵ and CD8 5×10⁵–2.1×10⁶. **CD5 and CD7 absolute copy numbers are unpublished.** Relative only: CD2 ≈3× CD5 and ≈2× CD7 by flow.

**Zeng et al., *J Control Release* 2026;396:115043, doi:10.1016/j.jconrel.2026.115043** compared aCD2/aCD4/aCD5/aCD7/aCD8/aCD4+8 tLNPs head-to-head:
- Internalisation (IncuCyte FabFluor-pH, activated human T cells, 0.5 µg/well, 4 h): aCD7 66,873 ± 10,075 A.U. vs aCD2 17,329 ± 7,052 A.U. (~4-fold), aCD5 intermediate.
- Internalisation ↔ Cy5-mRNA uptake: **r = 0.894**. Cy5-mRNA ↔ ZsGreen protein per cell: **r = 0.374**. The uptake→expression step is where the correlation breaks.
- In vitro (1 µg mRNA/10⁵ activated T cells, 24 h): aCD5 83.3±1.3% ZsGreen⁺, aCD2 80.6±1.7%, aCD7 76.4±2.6%, aCD4/aCD4+8 ~60%, **aCD8 only 17.0±1.0%**; but MFI ranked aCD7 (25,583) > aCD5 (18,970) > aCD2 (5,742).
- Unstimulated PBMCs, aCD7: 42.7±0.9% CD4⁺ and 27.0±3.4% CD8⁺ ZsGreen⁺ (and ~30% of NK cells — an off-target).
- hu-PBMC-NSG mice, 2.5 µg mRNA retro-orbital, 24 h: spleen 59.3% CD4⁺ / 88.7% CD8⁺ ZsGreen⁺; CAR⁺ 33.3% CD4⁺ / 50.6% CD8⁺ (vs aCD2 11.5%/20.2%). Splenic CD20⁺ B cells 4.1% → 0.5%.
- Conclusion: **internalisation rate, not receptor abundance, governs delivery**, and it is largely clone-independent. **No rate constants or half-times are reported — only arbitrary-unit integrals.**

Independent confirmation: **Cevaal et al., *Nat Commun* 2026;17:8204, doi:10.1038/s41467-026-74981-2** — internalisation scores at 180 min: CD7 61.8±4.0, CD2 56.6±4.3, CCR5 71.3±7.6, PD-1 46.3±7.2; **CD3 and CD5 reduced/absent in primary CD4⁺ T cells (contradicting Zeng on CD5)**. Particles/cell: CD2 99.6±14.4, CD7 21.1±7.2. Whole blood, CD2: 98% of T cells associated, 151±31 particles/cell, but NK association rose 66 points. HIS mice (10 µg mScarlet mRNA, 16 h): CD2 33±6.3% / CD7 32±4.2% of circulating CD4⁺ T cells; spleen 27% / 37%; **lymph node lower than blood and spleen, value not given.**

**Endosomal escape.** Primary source for 1–2%: **Gilleron et al., *Nat Biotechnol* 2013;31:638–646, doi:10.1038/nbt.2612** (colloidal-gold siRNA, HeLa/hepatocytes). Companion: **Sahay et al., *Nat Biotechnol* 2013;31:653–658** — ~70% of internalised LNP-siRNA is exocytosed. **Wittrup et al., *Nat Biotechnol* 2015;33:870–876** is a different quantity (~2,000 cytosolic siRNA/cell suffices for max knockdown). For **mRNA** the figure is higher and formulation-dependent: SNAPSwitch estimates ~10% (SM-102), ~5% (MC3), ~4% (ALC-0315) in HeLa; up to ~15% for optimised lipids. Escape window ~5–15 min post-endocytosis. **So the 1–2% figure holds for siRNA/MC3 in hepatocyte-like cells, does not transfer to mRNA, and has never been measured in a primary T cell.** The only T-cell-adjacent measurement (Jurkat SNAPswitch, Cevaal 2025) found a 10.5-fold protein gain came from 2.5× better association and 4.1× better post-escape translation — **not** from improved escape.

## 3. mRNA translation and CAR protein kinetics

Parhiz's model uses k_mRNA = 0.115 h⁻¹ (t½ ≈6 h), taken from *in vitro* modified-mRNA turnover, not measured in vivo. Surface CAR peaks 4–24 h after electroporation and decays over ~3–7 days (one report ≥10 days at 50 µg/mL input); LNP delivery gives longer persistence than electroporation (~7 days). Clinically, **HN2301 (anti-CD8 tLNP, SLE): CAR⁺ T cells detectable and peaking at 6 h, back to baseline within 2–3 days.** Rurik: no FAPCAR detectable at 1 week.

**CAR surface density is the single worst-measured link.** The only absolute numbers come from ex vivo lentiviral work: 109,426 ± 15,911 CAR/cell (EF1A promoter) vs 15,542 ± 3,241 (MND), by Quantum Simply Cellular beads (*Mol Ther Methods Clin Dev* 2021). Function-vs-density is known only on the *target* side: ~200 antigens/target cell for lysis, ~10× more for cytokine release (Watanabe et al., *J Immunol* 2015;194:911, doi:10.4049/jimmunol.1402346). **No published study measures CAR molecules/cell after in vivo LNP transfection, and nothing relates CAR density to function for mRNA-generated cells.** mRNA copies delivered per cell is not measured anywhere.

## 4. Does a transfected resting T cell become a functional CAR-T?

**Rurik et al., *Science* 2022;375:91–96, doi:10.1126/science.abm0594** shows the key discrepancy directly. In Ai6 Cre-reporter mice, 30 µg CD5/LNP-Cre gave ZsGreen in **81.1% of CD4⁺ and 75.6% of CD8⁺ splenocytes**. But 10 µg CD5/LNP-FAPCAR gave only **17.5–24.7% FAPCAR⁺ T cells** at 48 h. Cre is an irreversible amplifying reporter (one molecule suffices); CAR surface protein requires sustained translation. **The gap between those two numbers *is* the unmeasured translation/escape bottleneck.** Of FAPCAR⁺ cells, 87% were CD4⁺, 9–10% CD8⁺, and 25–37% of Tregs were FAPCAR⁺. In vitro on *activated* murine T cells the same particles gave 81% GFP⁺/83% FAPCAR⁺ (89–93% human); IgG-isotype LNPs ~7%.

Resting-cell resistance is real and formulation-dependent: patisiran-like LNP transfected **2.1 ± 0.4%** of resting CD4⁺ T cells vs up to 51 ± 5.1% pre-stimulated; SM-102/β-sitosterol "LNP X" reached **76 ± 3.8% without any stimulation** (Cevaal et al., *Nat Commun* 2025;16:4979, doi:10.1038/s41467-025-60001-2). **Tilsed et al., *PNAS* 2024;121:e2319856121, doi:10.1073/pnas.2319856121** states plainly that IV CD5/tLNP yields only **4–20%** protein-expressing T cells, and found anti-CD3 activation improved expression in vitro **but not in vivo**; IL-7 pre-treatment raised it by increasing translational capacity (IL-2 and IL-15 did not).

**Patel et al., *Biomaterials* 2026;336:124429, doi:10.1016/j.biomaterials.2026.124429** co-presents signal 3: LNPs carrying ~40.3 aCD3, ~20.4 aCD28 and ~4.9 IL-7 per tri-ligand particle — though only **3.7% of particles carried detectable IL-7 and only 0.63% carried all three ligands**. Two 10 µg doses 24 h apart gave CAR expression in **2–5% of splenic and 1–2% of lymph-node T cells**; B-cell depletion 20.1% spleen, 76.8% lung, 54.6% liver vs 12.6%/42.1% for aCD3/aCD28 alone. Whole-organ biodistribution unchanged; liver T-cell transfection fell.

**No quantitative data at all:** whether in vivo-generated CAR-T cells divide, and how many times. Bot et al. assert CAR decay is *accelerated* by T cell proliferation but publish no division or expansion numbers. **There is no fold-expansion figure for any LNP-generated CAR-T.**

## 5. Target cell availability

~5 × 10¹¹ T cells in a 73 kg adult (95% CI 3–7 × 10¹¹); lymphocytes ~7.6 × 10¹¹, ~80% in the lymphatic system; **blood holds ~2% of immune cells and <2–3% of T cells** (Sender et al., *PNAS* 2023;120:e2308511120; Thome et al., *Cell* 2014;159:814–828). Targeted LNPs demonstrably reach splenic T cells (27–88% transfected depending on study) and, less well, lymph node T cells (1–2% CAR⁺ in Patel; "lower than blood and spleen, no value" in Cevaal 2026; 5–15% in Tilsed). **Whether LNPs reach tissue-resident memory T cells in gut, skin or lung has never been measured.** Given >95% of the T cell pool is extravascular and LN access is already weak, this is arguably the largest unquantified term in the whole chain.

## 6. Viral vectors

VSV-G pseudotyped lentivirus: **circulating t½ ≈0.55 h (~33 min) in mice**, extended ~5× to 2.84 h by PEGylation, which also cut serum inactivation ~1,000-fold (Croyle et al., *J Virol* 2004;78:912–921). Human complement inactivates VSV-G, hence Cocal (Umoja VivoVec) and Nipah/paramyxovirus fusogens (Interius INT2104, Sana). Dose: Kelonia's iGPS achieved complete B-cell depletion >2 months in NHP at **10⁸ viral particles/kg**; Umoja reports **up to 65% of circulating T cells CAR⁺** after a single NHP infusion, with secondary CAR-T expansion months later. AAV NAb seroprevalence: AAV2 30–86%, AAV9 ~15–63%. Anti-PEG antibodies (relevant to LNP re-dosing): **~43% of 2,404 healthy donors positive for IgM and/or IgG** (26.4% IgM, 25% IgG, 8.3% both; Tenchov et al., *ACS Nano* 2021, doi:10.1021/acsnano.1c05922), other cohorts <1% to >70%. **No quantitative data at all:** transduction efficiency per vector genome, vector PK in humans, or time-to-transgene-expression for any in vivo CAR lentiviral product.

## 7. Existing PBPK/mechanistic models

**Zhou J et al., *Clin Pharmacol Ther* 2025;118:1329–1339, doi:10.1002/cpt.3641** (Pfizer-authored) is the inventory. It describes: Miyazawa (QSP-PBPK, liver with Kupffer + hepatocyte subcompartments, captures second plasma peak; **omits ApoE adsorption and LDLR endocytosis**); Parhiz (above); Wang (QM/PBPK linking ionizable-lipid chemistry to uptake and escape rates); Desai (adds opsonin binding, LDLR endocytosis, exocytosis); Abdelhady (Cas9 QSP calibrated on FIH data); **Selvaggio and Giorgi (IM vaccine QSP with APCs; predicted 7–8 week optimal booster interval)**; Attarwala (mRNA-3927), Kaushal (mRNA-0184, protein modelled as a *linear function of plasma mRNA with delay*), Apgar (hUGT1A1). Patisiran models are three-compartment population PK only.

The review states explicitly that: blood concentration is a poor surrogate for intracellular liver mRNA; human mechanistic PK/PD is "largely unexplored"; **no pharmacometric model of anti-PEG antibodies exists for mRNA-LNP**; and **PBPK models relating nanoparticle properties to extrahepatic disposition do not exist**. Parhiz's own listed limitations: all processes first-order (no saturation), no resolution of cell types within an organ, IV only, and endosomal escape not modelled explicitly (LNP degradation is *assumed* equal to escape). A 2026 whole-body PBPK extension adds saturable endothelial transport (*J Pharmacokinet Pharmacodyn*, doi:10.1007/s10928-026-10052-9).

## Steps with no usable quantitative data

1. Fraction of injected targeted-LNP dose reaching T cells (and 15–45% of ID unrecovered in the best study).
2. PEG-shedding kinetics and ApoE binding stoichiometry.
3. Absolute CD5 and CD7 copy numbers; internalisation *rate constants* (only arbitrary-unit scores exist).
4. Endosomal escape fraction in primary T cells, for mRNA, with a targeted LNP.
5. mRNA copies delivered per cell; intracellular mRNA half-life in T cells in vivo.
6. CAR molecules per cell after in vivo transfection, and the CAR-density/function relationship for mRNA CARs.
7. Whether in vivo-generated CAR-T cells proliferate, and by how much.
8. LNP access to tissue-resident T cells (>95% of the pool) and quantitative lymph-node penetration.
9. Human LNP biodistribution of any kind.
10. Viral vectors: transduction per vector genome, human vector PK, time to transgene expression.

**The one step measured end-to-end is organ-level LNP PK in mice.** Everything between "LNP in the spleen" and "functional CAR on a T cell surface" is covered by reporter-gene proxies with wildly different amplification properties (Cre: 81%; CAR protein: 17–25%, same animal model, same particle).
