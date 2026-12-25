# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.2.md from v0.1 with assertion-checked replacements.

Also writes:
  - Supplementary_Table_S3_full_subgroups_2024.md (old Table 6 moved to supplement)
  - make_v02_check.json (assertion record)
"""
import json, os, re, shutil

S3 = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(os.path.dirname(S3), "阶段2-Eurostat工位类型")
src = open(os.path.join(S3, "Manuscript_draft_v0.1.md"), encoding="utf-8").read()
add = json.load(open(os.path.join(S3, "results_v02_addendum.json"), encoding="utf-8"))
t = src
log = []

def rep(old, new, tag):
    global t
    c = t.count(old)
    if c != 1:
        raise AssertionError(f"[{tag}] expected 1 occurrence, found {c}: {old[:90]}")
    t = t.replace(old, new)
    log.append(tag)

# ---------------- Supplementary Table S3 (old Table 6) ----------------
i6 = src.index("### Table 6.")
i7 = src.index("### Table 7.")
old_t6 = src[i6:i7].rstrip()
s3 = old_t6.replace("### Table 6.", "# Supplementary Table S3.", 1)
s3 = s3.replace("Panel A. NACE sector (D_GE4 and FAT)", "Panel A. NACE one-digit sector (all 22 categories; D_GE4 and FAT)", 1)
s3 = s3.replace("Note. Each subgroup is restricted to its own no-information share of at most 20%",
                "Note. Full subgroup table of 2024 OCC_MOB_JRNY shares. Each subgroup is restricted to its own no-information share of at most 20%", 1)
open(os.path.join(S3, "Supplementary_Table_S3_full_subgroups_2024.md"), "w", encoding="utf-8").write(s3 + "\n")

# ---------------- Header ----------------
rep("> **DRAFT v0.1 — Journal of Safety Research (Elsevier) internal review draft; author block and declarations to be finalised.** Prepared 2026-12-25 for round-011 candidate 1. Author-date citations, 7 tables, 5 figure legends, 3 Journal of Safety Research self-citations. Descriptive ecological analysis; no causal claims.",
    "> **DRAFT v0.2 — Journal of Safety Research (Elsevier) internal review draft; author block and declarations to be finalised.** Prepared 2026-12-25 for round-011 candidate 1 (revision of v0.1 against Gate B review 对抗自审_v01.md). Author-date citations, 7 tables (Table 6 reduced; full subgroup table in Supplementary Table S3), 5 figure legends, 3 Journal of Safety Research self-citations. Descriptive ecological analysis; no causal claims.",
    "header")

# ---------------- Abstract ----------------
rep("The median share of occasional or mobile workstations was 23.56% for D_GE4 and 58.33% for FAT; within the same country-year, the FAT share exceeded the D_GE4 share by a median of 28.77 percentage points (bootstrap 95% CI 19.45–36.12; 19 of 22 countries positive), and the corresponding difference in 2014 was +17.00 points (17 of 18 countries). Between 2014 and 2024, the median paired change was +6.45 points for FAT and −0.68 for D_GE4, with confidence intervals including zero. Results were consistent under the reported-total denominator, alternative completeness thresholds and a fatal-count restriction.",
    "In the main sample, the median country share of occasional or mobile workstations within the three classified categories was 23.56% for D_GE4 and 58.33% for FAT (reported-total denominator: 23.56% and 56.00%); within the same country-year, the FAT share exceeded the D_GE4 share by a median of 28.77 percentage points (bootstrap 95% CI 19.45–36.12; 19 of 22 countries positive), and the corresponding difference in 2014 was +17.00 points (17 of 18 countries). Between 2014 and 2024, the median paired change was +6.45 points for FAT and −0.68 for D_GE4, with confidence intervals including zero. Results were consistent under the reported-total denominator, alternative completeness thresholds, a fatal-count restriction and worst-case allocation of unclassified accidents.",
    "abstract")

# ---------------- 1 Introduction (compress global burden sentence, P2-1) ----------------
rep("Occupational injuries remain a substantial component of the burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work-related causes, including 0.32 million from occupational injuries (Takala et al., 2023). Information on the type of workstation",
    "Occupational injuries remain a substantial component of the burden of work-related disease and death (Takala et al., 2023). Information on the type of workstation",
    "intro_p2_1")

# ---------------- 2.1 variable codes, flags, residual (P2-2, P2-4) ----------------
rep("In the hsw_ph3_01 table, countries report counts for four workstation categories (usual workplace or within the establishment, USU_IN; occasional or mobile workstation including travel on behalf of the employer, OCC_MOB_JRNY; other, OTH; no information, NSP) together with a total.",
    "In the hsw_ph3_01 table, countries report counts for four workstation categories (usual workplace or within the establishment, USU_IN; occasional or mobile workstation including travel on behalf of the employer, OCC_MOB_JRNY; other, OTH; no information, NSP) together with a total. The ESAW workstation variable (wrkstat) is published as counts for these four categories and the total. Country-year cells may carry a break-in-series flag (b) when a series is not comparable over time or an estimated flag (e); a country-year-severity was flagged when any workstation cell of that severity carried the flag, and neither 2014 nor 2024 carried a flag. The residual count was defined as TOTAL minus the three-category sum minus NSP and is reported separately from NSP: NSP counts accidents coded as no information for the workstation variable, whereas the residual captures remaining counts not allocated to the four published categories (0 or 1 accident per main-sample country-year).",
    "methods_codes_flags_residual")

# ---------------- 2.2 PL retention rule (P0-4) ----------------
rep("A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its three-category sum was greater than zero. The main sample comprised valid country-years with a no-information share of at most 0.20 (NSP divided by TOTAL, compared at four decimal places).",
    "A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its three-category sum was greater than zero. The main sample comprised valid country-years whose no-information share (NSP divided by TOTAL) was at most 0.20. The 2014 Polish fatal country-year was retained in the main sample because its zero count for OCC_MOB_JRNY (0 of 263 fatal accidents) is a recorded value rather than missing information; its influence was assessed by exclusion (S9).",
    "sample_pl_rule")

# ---------------- 2.3 pre-specified vs pre-registered (P1-4), threshold rationale (P1-2), bounds & Wilson & rank (P0-3, P1-3) ----------------
rep("Three primary outcomes were specified in the analysis plan before the analysis: P1, the 2024 within-country-year FAT minus D_GE4 difference in the share of occasional or mobile workstations including travel on behalf of the employer (main paired sample);",
    "Three primary outcomes were defined in a dated analysis plan (25 December 2026; provided in the supplementary material) prepared before the outcome analysis, but the analysis plan was not registered in a public registry: P1, the 2024 within-country-year FAT minus D_GE4 difference in the share of occasional or mobile workstations including travel on behalf of the employer (main paired sample);",
    "methods_pre_spec")

rep("Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.",
    "The main no-information threshold of 20% was set a priori as the point above which fewer than four-fifths of reported accidents have a classified workstation type; among the 239 valid D_GE4 country-years, the median no-information share was 0.24% (Q1 0.00%; Q3 2.04%) and 92.9% had a no-information share of at most 20%, so the threshold excluded only the 17 country-years in which the workstation variable was largely unclassified (Supplementary Table S4, Panel A). Thresholds of 10% and 5% and inclusion of all valid country-years were examined as sensitivities. Missing-information bounds were computed by assigning all no-information and residual counts to OCC_MOB_JRNY (upper bound) or to USU_IN (lower bound) for each main-sample country-year under the reported-total denominator; the resulting median shares and the conservative bounds for the FAT minus D_GE4 paired difference (FAT lower bound minus D_GE4 upper bound, and FAT upper bound minus D_GE4 lower bound) were summarised with the same bootstrap procedure. Wilson score 95% intervals were computed for the country-level fatal OCC_MOB_JRNY proportion (fatal OCC_MOB_JRNY accidents divided by the reported fatal total) for every main-sample country-year (Supplementary Tables S1 and S2). Country-level agreement between classified-denominator and reported-total denominator shares was assessed with Spearman rank correlation in each year and severity group. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.",
    "methods_threshold_bounds_wilson_rank")

# ---------------- 3.1 full country tables + 2014 small-count Wilson intervals (P1-1, P1-3) ----------------
rep("NO had a no-information share above 20% in both years for D_GE4 and FR in 2014 for FAT, and these country-years were excluded from the main sample.",
    "NO had a no-information share above 20% in both years for D_GE4 and FR in 2014 for FAT, and these country-years were excluded from the main sample. Country-level counts, shares and reporting completeness for every main-sample country in 2014 and 2024 are given in Supplementary Tables S1 and S2.",
    "results_full_country_tables_pointer")

rep("In 2014, the median fatal total was 45.0 (range 5 to 280), with 3 countries below 20 (CY, EE, LU) and 1 below 10 (CY). The only true zero share for occasional or mobile workstations in the main samples occurred in 2014 for FAT in Poland (0 of 263).",
    "In 2014, the median fatal total was 45.0 (range 5 to 280), with 3 countries below 20 (CY, EE, LU) and 1 below 10 (CY); their fatal OCC_MOB_JRNY shares were CY 80.00% (4 of 5; Wilson 95% interval 37.55–96.38), EE 43.75% (7 of 16; 23.10–66.82) and LU 30.00% (3 of 10; 10.78–60.32). Wilson 95% intervals for all main-sample countries in both years are reported in Supplementary Tables S1 and S2. The only true zero share for occasional or mobile workstations in the main samples occurred in 2014 for FAT in Poland (0 of 263); this country-year was retained in the main sample because the zero is a recorded count rather than missing information.",
    "results_small_2014_wilson_pl")

# ---------------- 3.2 rank correlation correction (P0-2) ----------------
rep("With the official reported total as the denominator, the median OCC_MOB_JRNY share in 2024 was 23.56% for D_GE4 (Q1 13.43%; Q3 29.39%) and 56.00% for FAT (Q1 24.00%; Q3 65.05%); the country-level rank correlation between the two denominators was 1.0 for both severity categories in both years (Table 7).",
    "With the official reported total as the denominator, the median OCC_MOB_JRNY share in 2024 was 23.56% for D_GE4 (Q1 13.43%; Q3 29.39%) and 56.00% for FAT (Q1 24.00%; Q3 65.05%). The country-level Spearman rank correlation between the classified-denominator and reported-total denominator shares was 0.9947 in 2014 D_GE4 (n = 19), 0.9982 in 2014 FAT (n = 19), 0.9977 in 2024 D_GE4 (n = 22) and 0.9792 in 2024 FAT (n = 23), showing that country ordering was nearly unchanged by the choice of denominator (Table 7; Supplementary Table S4, Panel D).",
    "results_rank_correction")

# ---------------- 3.3 PL impact statistic (P0-4) ----------------
rep("against −19.30 points for USU_IN (0 of 18 pairs positive; p < 0.001; q < 0.001).",
    "against −19.30 points for USU_IN (0 of 18 pairs positive; p < 0.001; q < 0.001). Excluding the 2014 Polish fatal country-year (S9) gave a 2014 paired difference of +17.81 percentage points (bootstrap 95% CI 14.06–32.64; 17 of 17 paired country-years positive; Wilcoxon p < 0.001) and a 2014–2024 fatal paired change of +6.35 points (n = 18; Wilcoxon p = 0.306).",
    "results_pl_impact")

# ---------------- 3.6 reduced Table 6, full table in S3 (P1-5) ----------------
rep("Table 6 and Figure 5 show the 2024 OCC_MOB_JRNY shares by NACE one-digit sector, sex and age group, with each subgroup restricted to its own no-information share of at most 20%.",
    "Table 6, Figure 5 and Supplementary Table S3 show the 2024 OCC_MOB_JRNY shares by NACE one-digit sector, sex and age group, with each subgroup restricted to its own no-information share of at most 20%; Table 6 reports sex, age and the 12 sectors with at least 10 main-sample countries in both severity categories, and the full 22-sector table is given in Supplementary Table S3.",
    "results_table6_pointer")

# ---------------- 3.7 worst-case bounds (P0-3) ----------------
rep("Subgroup composition was stable across threshold and count restrictions as reported in Table 7 and the supplementary subgroup table.",
    "Subgroup composition was stable across threshold and count restrictions as reported in Table 7 and the supplementary subgroup table. Under worst-case allocation of all no-information and residual counts, the 2024 median OCC_MOB_JRNY share ranged from 23.56% (lower bound) to 24.35% (upper bound) for D_GE4 and from 56.00% to 59.38% for FAT (reported-total denominator; observed 2024 medians 23.56% and 58.33%; Supplementary Table S4, Panel B). The conservative 2024 paired-difference bounds were +25.45 percentage points (FAT lower bound minus D_GE4 upper bound; bootstrap 95% CI 11.46–33.99) and +29.08 points (FAT upper bound minus D_GE4 lower bound; 21.46–36.74), with the lower bound positive in 19 of 22 pairs; in 2014 the bounds were +16.79 (CI 10.17–28.74) and +18.24 (15.20–30.05), positive in 17 of 18 pairs. The direction of the fatal-versus-non-fatal difference therefore does not depend on how unclassified accidents were allocated.",
    "results_worstcase")

# ---------------- 4 Discussion (P0-1) ----------------
rep("This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the workstation type composition of recorded occupational injuries differed markedly by severity. In 2024, 23.56% of recorded non-fatal accidents with more than three days of absence and 58.33% of fatal accidents occurred at occasional or mobile workstations, including travel on behalf of the employer (country medians). Within the same country-year, the fatal share exceeded the non-fatal share by 28.77 percentage points in 2024 (19 of 22 paired countries positive) and by 17.00 points in 2014 (17 of 18). Between 2014 and 2024, the median paired change was +6.45 points for fatal accidents and −0.68 points for non-fatal accidents, with confidence intervals including zero. The pattern was stable across denominators, completeness thresholds, the fatal-count restriction, exclusion of break-flagged country-years and the fixed country panel.",
    "This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the workstation type composition of recorded occupational injuries differed markedly by severity. In 2024, among recorded accidents with a classified workstation type in the main sample of countries reporting no information for at most 20% of accidents, the median country share of occasional or mobile workstations within the three classified categories was 23.56% for non-fatal accidents with more than three days of absence and 58.33% for fatal accidents; expressed as a share of the reported total, the corresponding medians were 23.56% and 56.00%. Within the same country-year, the fatal share was higher than the non-fatal share by 28.77 percentage points in 2024 (19 of 22 paired countries positive) and by 17.00 points in 2014 (17 of 18). Between 2014 and 2024, the median paired change was +6.45 points for fatal accidents and −0.68 points for non-fatal accidents, with confidence intervals including zero. The pattern was stable across denominators, completeness thresholds, the fatal-count restriction, exclusion of break-flagged country-years, the fixed country panel and worst-case allocation of unclassified accidents.",
    "discussion_p1")

rep("The contrast between fatal and non-fatal workstation profiles is the central finding. Occasional or mobile workstations, including travel on behalf of the employer, accounted for a minority of recorded non-fatal accidents (median 23.56%) and a majority of recorded fatal accidents (median 58.33%).",
    "The contrast between fatal and non-fatal workstation profiles is the central finding. Within the three classified workstation categories, occasional or mobile workstations including travel on behalf of the employer accounted for a median country share of 23.56% among recorded non-fatal accidents and 58.33% among recorded fatal accidents in the 2024 main sample; as a share of the reported total, the median was 23.56% for non-fatal accidents and 56.00% for fatal accidents.",
    "discussion_p2")

rep("The analysis was not pre-registered, and STROBE reporting was followed where applicable (von Elm et al., 2007).",
    "The dated analysis plan was prepared before the outcome analysis and is provided as supplementary material, but the analysis was not registered in a public registry; STROBE reporting was followed where applicable (von Elm et al., 2007). Worst-case bounds for unclassified accidents did not change the direction of the main paired difference, but they cannot recover the true allocation of no-information accidents.",
    "limitations_prereg_bounds")

rep("recorded fatal accidents were concentrated at occasional or mobile workstations, including travel on behalf of the employer (median 58.33%).",
    "recorded fatal accidents were concentrated at occasional or mobile workstations, including travel on behalf of the employer (median country share 58.33% within the three classified categories in the main sample).",
    "conclusions_scope")

# ---------------- Declarations ----------------
rep("**Data availability:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicator hsw_ph3_01). Code availability: derived data, analysis scripts, result files, figure source data and the supplementary tables will be deposited in a public repository [repository link to be added; to be confirmed at submission].",
    "**Data availability:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicator hsw_ph3_01). Code availability: derived data, analysis scripts, result files, figure source data, the dated analysis plan (25 December 2026) and Supplementary Tables S1–S4 will be deposited in a public repository [repository link to be added; to be confirmed at submission].",
    "declarations_data")

# ---------------- Table 2 note ----------------
rep("the country-level rank correlation between the two denominators was 1.0. USU_IN = usual workplace",
    "country-level Spearman rank correlations between the two denominators were 0.9947 (2014 D_GE4, n = 19), 0.9982 (2014 FAT, n = 19), 0.9977 (2024 D_GE4, n = 22) and 0.9792 (2024 FAT, n = 23). USU_IN = usual workplace",
    "table2_note")

# ---------------- Table 3 note ----------------
rep("With a reported fatal total of at least 20: 2024 n = 17, median +31.24 pp; 2014 n = 15, median +16.18 pp.",
    "With a reported fatal total of at least 20: 2024 n = 17, median +31.24 pp; 2014 n = 15, median +16.18 pp. Excluding the 2014 Polish fatal country-year: 2014 n = 17, median +17.81 pp (bootstrap 95% CI 14.06–32.64; 17/17 positive; Wilcoxon p < 0.001). Country-level shares and Wilson 95% intervals are in Supplementary Tables S1 and S2.",
    "table3_note")

# ---------------- Table 6 replacement (P1-5) ----------------
new_t6 = """### Table 6. 2024 OCC_MOB_JRNY shares (%) by NACE sector (selected), sex and age group (subgroup-specific main sample)

Panel A. NACE sectors with at least 10 main-sample countries in both severity categories (12 sectors; full 22-sector table in Supplementary Table S3)

| Sector | Name | D_GE4 n | D_GE4 median (Q1–Q3) | FAT n | FAT median (Q1–Q3) |
|---|---|---|---|---|---|
| C | Manufacturing | 22 | 8.11 (5.17–12.88) | 21 | 33.33 (3.85–39.79) |
| D | Electricity and gas | 20 | 36.39 (19.70–57.53) | 10 | 27.78 (0.00–100.00) |
| E | Water supply and waste management | 22 | 44.89 (21.74–55.02) | 13 | 50.00 (29.17–87.50) |
| F | Construction | 22 | 55.49 (30.47–72.17) | 23 | 50.00 (22.22–83.33) |
| G | Wholesale and retail trade | 21 | 11.33 (6.84–16.77) | 20 | 48.08 (12.50–66.81) |
| H | Transportation and storage | 21 | 44.78 (17.34–55.43) | 22 | 75.00 (42.86–91.67) |
| I | Accommodation and food service | 21 | 5.49 (2.06–11.42) | 14 | 12.50 (0.00–100.00) |
| M | Professional and technical activities | 21 | 31.68 (20.45–47.85) | 12 | 65.15 (0.00–100.00) |
| N | Administrative support | 21 | 34.12 (19.52–43.28) | 16 | 59.70 (48.81–97.50) |
| O | Public administration | 22 | 33.22 (20.43–38.33) | 18 | 50.00 (0.00–100.00) |
| P | Education | 21 | 10.40 (6.79–14.22) | 11 | 33.33 (0.00–100.00) |
| Q | Health and social work | 22 | 12.89 (8.63–27.03) | 12 | 26.36 (0.00–90.91) |

Panel B. Sex

| Group | D_GE4 n | D_GE4 median (Q1–Q3) | FAT n | FAT median (Q1–Q3) |
|---|---|---|---|---|
| Men | 22 | 30.08 (17.14–36.83) | 23 | 54.55 (20.00–70.11) |
| Women | 22 | 11.15 (6.54–16.83) | 18 | 50.00 (25.24–66.67) |

Panel C. Age group

| Group | D_GE4 n | D_GE4 median (Q1–Q3) | FAT n | FAT median (Q1–Q3) |
|---|---|---|---|---|
| Under 25 | 21 | 18.55 (11.57–27.47) | 18 | 64.58 (39.13–100.00) |
| 25–54 | 22 | 24.57 (13.64–32.02) | 23 | 50.00 (28.57–70.95) |
| 55 and over | 22 | 23.48 (13.14–29.27) | 22 | 50.00 (27.27–64.93) |

Note. Each subgroup is restricted to its own no-information share of at most 20% (three classified categories as denominator). n = number of countries in the subgroup main sample. Subgroup estimates are descriptive and were not tested for differences between subgroups. Table 6 is restricted to sex, age and the 12 NACE sectors with at least 10 main-sample countries in both severity categories (C, D, E, F, G, H, I, M, N, O, P, Q); the full 22-sector table, including sectors with smaller samples, is Supplementary Table S3. D_GE4 sectors with at least 10 countries are the basis for the sector ranking reported in the text (F 55.49%, E 44.89%, H 44.78%, J 41.22%, D 36.39%); for FAT, the 13 sectors with at least 10 countries are A, C, D, E, F, G, H, I, M, N, O, P and Q.

"""
i6n = t.index("### Table 6.")
i7n = t.index("### Table 7.")
t = t[:i6n] + new_t6 + t[i7n:]
log.append("table6_replaced")

# ---------------- Table 7 rows ----------------
rep("| S7 Country-level rank correlation between denominators | Main vs reported-total denominator | Spearman ρ = 1.0 for D_GE4 and FAT, both years | Stable ordering |",
    "| S7 Country-level rank correlation between denominators | Main vs reported-total denominator | Spearman ρ = 0.9947 (2014 D_GE4, n = 19), 0.9982 (2014 FAT, n = 19), 0.9977 (2024 D_GE4, n = 22), 0.9792 (2024 FAT, n = 23) | Near-identical ordering |",
    "table7_s7")
rep("| S9 Excluding PL (2014 FAT zero) | 2014 paired difference +17.00 pp (n = 18) | +17.81 pp (n = 17) | Change +0.81 pp |",
    "| S9 Excluding PL (2014 FAT zero) | 2014 paired difference +17.00 pp (n = 18) | +17.81 pp (n = 17; bootstrap 95% CI 14.06–32.64; 17/17 positive; p < 0.001); 2014–2024 FAT change +6.35 pp (n = 18; p = 0.306) | Change +0.81 pp |",
    "table7_s9")
rep("| S12 Count-weighted paired difference | 2024 equal-weight median +28.77 pp, mean +25.36 pp | Weighted mean +31.18 pp (bootstrap 95% CI 21.17–38.05); 2014 weighted mean +26.94 pp (CI −1.68 to 43.09) | Same direction |",
    "| S12 Count-weighted paired difference | 2024 equal-weight median +28.77 pp, mean +25.36 pp | Weighted mean +31.18 pp (bootstrap 95% CI 21.17–38.05); 2014 weighted mean +26.94 pp (CI −1.68 to 43.09) | Same direction |\n| S13 Worst-case allocation of NSP and residual | 2024 paired difference +28.77 pp; 2024 medians 23.56% (D_GE4) and 58.33% (FAT) | Median shares 23.56–24.35% (D_GE4) and 56.00–59.38% (FAT, reported-total denominator); 2024 paired difference bounds +25.45 to +29.08 pp (19/22 lower-bound positive); 2014 bounds +16.79 to +18.24 pp (17/18 positive) | Same direction |",
    "table7_s13")
rep("Note. pp = percentage points. Main analysis: three classified categories as denominator, main sample NSP share ≤ 20%. p values are two-sided Wilcoxon signed-rank tests unless stated otherwise.",
    "Note. pp = percentage points. Main analysis: three classified categories as denominator, main sample NSP share ≤ 20%. p values are two-sided Wilcoxon signed-rank tests unless stated otherwise. The 20% threshold was set a priori; among 239 valid D_GE4 country-years the median NSP share was 0.24% (Q1 0.00%; Q3 2.04%) and 92.9% were at or below 20% (Supplementary Table S4, Panel A). S13 assigns all NSP and residual counts to OCC_MOB_JRNY (upper) or USU_IN (lower) under the reported-total denominator.",
    "table7_note")

# ---------------- Supplementary material section + footer ----------------
rep("---\n\n*Internal working draft. Numbers traceable to `阶段2-Eurostat工位类型/results_stage2.json` and `wrkstat_panel.csv`; see Numbers_traceability.md and check_numbers_v01.py.*",
    "---\n\n## Supplementary material\n\n- **Supplementary Table S1.** Country-level workstation composition, main samples, 2024 (D_GE4 and FAT): counts, reporting completeness, category shares, worst-case bounds and Wilson 95% intervals (Supplementary_Table_S1_2024_country_level.md).\n- **Supplementary Table S2.** Country-level workstation composition, main samples, 2014 (D_GE4 and FAT): same layout as S1 (Supplementary_Table_S2_2014_country_level.md).\n- **Supplementary Table S3.** 2024 OCC_MOB_JRNY shares (%) by NACE one-digit sector (all 22 categories), sex and age group (Supplementary_Table_S3_full_subgroups_2024.md).\n- **Supplementary Table S4.** Data-quality thresholds, worst-case bounds, denominator rank agreement and the 2014 Polish fatal country-year (Supplementary_Table_S4_threshold_bounds.md).\n- **Dated analysis plan (25 December 2026).** Prepared before the outcome analysis (Supplementary_Analysis_plan_20261225.md).\n\n---\n\n*Internal working draft v0.2. Numbers traceable to `阶段2-Eurostat工位类型/results_stage2.json`, `wrkstat_panel.csv` and `results_v02_addendum.json`; see Numbers_traceability.md, check_numbers_v02.py and 门禁核验_v0.2.md.*",
    "supp_material_footer")

open(os.path.join(S3, "Manuscript_draft_v0.2.md"), "w", encoding="utf-8").write(t)

# copy dated analysis plan into stage3 as supplementary material (verbatim)
shutil.copyfile(os.path.join(S2, "分析计划.md"), os.path.join(S3, "Supplementary_Analysis_plan_20261225.md"))

# quick structural assertions
assert t != src
assert len(re.findall(r"^### Table \d+\.", t, re.M)) == 7, len(re.findall(r"^### Table \d+\.", t, re.M))
assert len(re.findall(r"^\*\*Figure \d+\.\*\*", t, re.M)) == 5
m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Key words", t, re.S)
aw = len(m.group(1).split())
assert 150 <= aw <= 250, aw
assert "ρ = 1.0" not in t and "rank correlation between the two denominators was 1.0" not in t
assert "accounted for a minority of recorded" not in t
assert "58.33% of fatal accidents occurred" not in t
assert "S13 Worst-case allocation" in t
assert "Supplementary Table S3" in t and "Supplementary Table S4" in t
for fn in ["Supplementary_Table_S1_2024_country_level.md", "Supplementary_Table_S2_2014_country_level.md",
           "Supplementary_Table_S3_full_subgroups_2024.md", "Supplementary_Table_S4_threshold_bounds.md",
           "Supplementary_Analysis_plan_20261225.md"]:
    assert os.path.exists(os.path.join(S3, fn)), fn

json.dump({"replacements": log, "replacements_n": len(log), "chars": len(t),
           "lines": t.count("\n") + 1, "abstract_words": aw, "tables": 7, "figures": 5},
          open(os.path.join(S3, "make_v02_check.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK", len(log), "replacements; chars", len(t), "abstract_words", aw)
