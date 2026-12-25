> **DRAFT v0.3 — Journal of Safety Research (Elsevier) internal review draft; author block and declarations to be finalised.** Prepared 2026-12-25 for round-011 candidate 1 (light revision of v0.2 addressing the four P2 items of Gate B re-review 对抗自审_v02.md). Author-date citations, 7 tables (Table 6 reduced; full subgroup table in Supplementary Table S3), 5 figure legends, 3 Journal of Safety Research self-citations. Descriptive ecological analysis; no causal claims.

# Workstation type composition of non-fatal and fatal occupational accidents in 31 European countries, 2014–2024: a descriptive ecological analysis

**Running title:** WORKSTATION TYPE IN EUROPEAN ACCIDENTS

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Information on the type of workstation where occupational accidents occur across European countries is sparse. We analysed the Eurostat European Statistics on Accidents at Work table hsw_ph3_01 (all industries; sex and age totals) for 31 countries, 2014–2024. Shares of three classified workstation categories (usual workplace or within the establishment; occasional or mobile workstation, including travel on behalf of the employer; other) were calculated with their sum as the main denominator, restricted to country-years with a no-information share of at most 20%, and the reported total served as an alternative denominator. In 2024, the main sample comprised 22 countries for non-fatal accidents with more than three calendar days of absence (D_GE4) and 23 for fatal accidents (FAT). In the main sample, the median country share of occasional or mobile workstations within the three classified categories was 23.56% for D_GE4 and 58.33% for FAT (reported-total denominator: 23.56% and 56.00%); within the same country-year, the FAT share exceeded the D_GE4 share by a median of 28.77 percentage points (bootstrap 95% CI 19.45–36.12; 19 of 22 countries positive), and the corresponding difference in 2014 was +17.00 points (17 of 18 countries). Between 2014 and 2024, the median paired change was +6.45 points for FAT and −0.68 for D_GE4, with confidence intervals including zero. Results were consistent under the reported-total denominator, alternative completeness thresholds, a fatal-count restriction and worst-case allocation of unclassified accidents. The workstation composition of recorded fatal accidents differs markedly from that of non-fatal accidents.

**Key words:** Occupational accidents; Workstation; Severity; Eurostat; ESAW; Europe

---

## 1. Introduction

Occupational injuries remain a substantial component of the burden of work-related disease and death (Takala et al., 2023). Information on the type of workstation at which accidents occur is directly relevant to prevention, inspection and safety management, yet comparable cross-country descriptions of how recorded occupational accidents are distributed across workstation types are scarce.

National accident statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents with more than three calendar days of absence and fatal accidents, and codes the working environment, the deviation that preceded the accident, the contact mode, the body part injured and the type of injury alongside a set of workplace variables (European Commission, Eurostat, 2013). Eurostat publishes the aggregate table hsw_ph3_01 on accidents at work by workstation and severity for 31 countries from 2014 onward, covering all economic activities (NACE Rev. 2 total) (Eurostat, 2022). The workstation variable records the type of workstation at which the accident occurred: a usual workstation or within the establishment, an occasional or mobile workstation including travel on behalf of the employer, another workstation, or no information. It is distinct from the working-environment variable, which records the physical place where the accident occurred (for example industrial premises, a construction site or a public area), and from the deviation, contact mode and injury type variables. In the hsw_ph3_01 table, countries report counts for four workstation categories (usual workplace or within the establishment, USU_IN; occasional or mobile workstation including travel on behalf of the employer, OCC_MOB_JRNY; other, OTH; no information, NSP) together with a total. The ESAW workstation variable (wrkstat) is published as counts for these four categories and the total. Country-year cells may carry a break-in-series flag (b) when a series is not comparable over time or an estimated flag (e); a country-year-severity was flagged when any workstation cell of that severity carried the flag, and neither 2014 nor 2024 carried a flag. The residual count was defined as TOTAL minus the three-category sum minus NSP and is reported separately from NSP: NSP counts accidents coded as no information for the workstation variable, whereas the residual captures remaining counts not allocated to the four published categories (0 or 1 accident per main-sample country-year).

The official Statistics Explained product on causes and circumstances of accidents at work reports a workstation composition for the European Union aggregate in 2023 and for five selected activity sectors, and notes that a high proportion of no-information responses makes shares lower-bound estimates (Eurostat, 2025). It does not describe the country-level distribution of workstation shares, the dispersion between countries, the paired contrast between fatal and non-fatal profiles within the same country-year, or changes over time at the country level. Analyses of European accident statistics have described overall counts and rates and their cross-country variation (Castaldo et al., 2023; Coelho, 2017, 2020; Isik, 2026), the reliability and validity of ESAW variable coding (Molinero-Ruiz et al., 2015), under-reporting of non-fatal injuries (Kreshpaj et al., 2021) and approaches to exploring national accident databases (Räsänen et al., 2022), alongside work on data quality in occupational injury surveillance coding (Scott et al., 2022).

Evidence on the circumstances of work-related accidents also comes from single-country and sector studies. Studies have compared fatal and non-fatal accidents with respect to their causation (Salminen et al., 1992), described fatal occupational accidents in Spain (Fuentes-Bargues et al., 2023), in the Nordic countries (Gústafsson and Tómasson, 2011), in Sweden (Jarl, 1980) and in Chile (Bachelet, 2018), profiled accidents in construction sites from European accident databases (Lombardi et al., 2019), and examined work-related motor vehicle crashes and workers who drive as part of their job (Rodríguez-Acosta et al., 2025). These studies describe workstation and circumstance patterns in particular countries or sectors, while a cross-country description of the workstation type composition of recorded fatal and non-fatal accidents across the available categories in Europe has not been reported.

The present study describes the workstation type composition of recorded occupational accidents in 31 European countries during 2014–2024. It asked: (i) what share of recorded non-fatal and fatal accidents occurred at occasional or mobile workstations, including travel on behalf of the employer, in 2024 and 2014; (ii) whether the fatal and non-fatal workstation type profiles differ within the same country-year; (iii) how the composition changed between 2014 and 2024 within countries; and (iv) how the composition was sensitive to the choice of denominator, reporting-completeness thresholds, small fatal counts, break-in-series flags, the country set and 2020. The analysis is descriptive and ecological. A preceding data check showed that several countries that appeared to report a zero share for occasional or mobile workstations had in fact recorded all accidents as no information; the main analysis therefore separates non-reporting from true zeros and uses the three classified workstation categories as the main denominator.

---

## 2. Methods

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset hsw_ph3_01, "Accidents at work by sex, age, severity, NACE Rev. 2 activity and workstation" (DOI 10.2908/HSW_PH3_01), last updated on October 21, 2026 (Eurostat, 2022). Definitions and recording rules follow the ESAW summary methodology (European Commission, Eurostat, 2013). Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 25, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes (EU27_2020, EU27_2007, EU28) were excluded.

The main analysis used counts in unit NR, with nace_r2 = TOTAL, sex = T and age = TOTAL, for the years 2014–2024. The workstation dimension has five codes: USU_IN (usual workplace or within the establishment), OCC_MOB_JRNY (occasional or mobile workstation, including travel on behalf of the employer), OTH (other workstation), NSP (no information) and TOTAL. Two severity categories were analysed: non-fatal accidents with more than three calendar days of absence (D_GE4) and fatal accidents (FAT). One-digit NACE sector counts (A–U and unknown), sex (M, F) and age (under 25, 25–54, 55 and over) were retrieved for 2014 and 2024 for the sector, sex and age subgroup analyses.

For each classified category c (USU_IN, OCC_MOB_JRNY, OTH), the main share was calculated with the sum of the three classified categories as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{N_{\text{USU\_IN}} + N_{\text{OCC\_MOB\_JRNY}} + N_{\text{OTH}}}$$

An alternative share used the official reported total as the denominator:

$$\text{Share}^{TOTAL}_{c} = \frac{N_{c}}{\text{TOTAL}}$$

Secondary indicators were the no-information share (NSP divided by TOTAL), the coverage ratio (three-category sum divided by TOTAL) and the residual share (one minus the coverage ratio minus the no-information share). Unless stated otherwise, shares describe the composition within the three classified workstation categories of recorded accidents of the relevant severity and are not percentages of all reported accidents; shares under the reported-total denominator are reported separately.

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its three-category sum was greater than zero. The main sample comprised valid country-years whose no-information share (NSP divided by TOTAL) was at most 0.20. The 2014 Polish fatal country-year was retained in the main sample because its zero count for OCC_MOB_JRNY (0 of 263 fatal accidents) is a recorded value rather than missing information; its influence was assessed by exclusion (S9). Threshold sensitivity samples used no-information shares of at most 0.10 and at most 0.05. A fatal-count sensitivity subset restricted the main FAT sample to country-years with a reported total of at least 20 fatal accidents (and, alternatively, at least 10).

The dataset covered 2014–2024. The years 2014 and 2024 were selected as the main comparison years because neither year carried a break-in-series flag; 2020, in which most country-years carried a break-in-series flag, was reported separately, and country-years flagged in other years were retained in the main sample and examined in sensitivity analyses. A fixed-panel sensitivity restricted the comparison to countries that entered the main sample in both 2014 and 2024.

### 2.3 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), together with the number of country-years contributing (n). Percentile 95% confidence intervals (CIs) for medians and median differences were obtained by a nonparametric bootstrap that resampled countries with replacement within year (2,000 replicates, seed 20261225); the same replicates were used across categories.

Three primary outcomes were defined in a dated analysis plan (25 December 2026; provided in the supplementary material) prepared before the outcome analysis, but the analysis plan was not registered in a public registry: P1, the 2024 within-country-year FAT minus D_GE4 difference in the share of occasional or mobile workstations including travel on behalf of the employer (main paired sample); P2, the 2014 to 2024 within-country paired change in the FAT share of that category; and P3, the 2014 to 2024 within-country paired change in the D_GE4 share of that category. Secondary outcomes were the 2014 repeat of P1 (S1), the USU_IN paired differences and changes, the country-level composition and dispersion (S3), the 2024 NACE one-digit sector gradient (S4) and sex and age subgroup composition (S5). Paired differences and paired changes were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation test (20,000 permutations), and the sign test, all two-sided. Benjamini–Hochberg q values were computed within the three-category family for paired differences and paired changes using the Wilcoxon p values. For pooled paired contrasts, in which a country contributed several country-years, the unit of testing was the country mean. The OTH category is small and is reported in tables but not interpreted separately.

Sensitivity analyses covered the alternative reported-total denominator, the no-information thresholds of 10% and 5%, the fatal-count thresholds of at least 20 and at least 10 fatal accidents, exclusion of country-years with a break-in-series flag, separate reporting of 2020, the fixed panel of countries in the main sample in both 2014 and 2024, exclusion of the countries that started reporting during the period (DE from 2018, IS from 2020 and IT from 2023), exclusion of the 2014 fatal zero-share country (PL), inclusion of countries with a no-information share above 20% in the valid sample, stability of subgroup composition across thresholds, and count weighting of the 2024 paired differences by the fatal total. The main no-information threshold of 20% was set a priori as the point above which fewer than four-fifths of reported accidents have a classified workstation type; among the 239 valid D_GE4 country-years, the median no-information share was 0.24% (Q1 0.00%; Q3 2.04%) and 92.9% had a no-information share of at most 20%, so the threshold excluded only the 17 country-years in which the workstation variable was largely unclassified (Supplementary Table S4, Panel A). Thresholds of 10% and 5% and inclusion of all valid country-years were examined as sensitivities. Missing-information bounds were computed by assigning all no-information and residual counts to OCC_MOB_JRNY (upper bound) or to USU_IN (lower bound) for each main-sample country-year under the reported-total denominator; the resulting median shares and the conservative bounds for the FAT minus D_GE4 paired difference (FAT lower bound minus D_GE4 upper bound, and FAT upper bound minus D_GE4 lower bound) were summarised with the same bootstrap procedure. Wilson score 95% intervals were computed for the country-level fatal OCC_MOB_JRNY proportion (fatal OCC_MOB_JRNY accidents divided by the reported fatal total) for every main-sample country-year (Supplementary Tables S1 and S2). Country-level agreement between classified-denominator and reported-total denominator shares was assessed with Spearman rank correlation in each year and severity group. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a valid workstation distribution were included; no a priori sample size or power calculation was performed. In 2024, the main sample included 22 countries for D_GE4 and 23 countries for FAT; in 2014 it included 19 countries for each severity category. Potential sources of bias include differences between national reporting systems in the recording and classification of workstation type, the proportion of accidents coded as no information, break-in-series flags, small fatal accident counts, changes in reporting practice over time (countries entering or leaving the reporting frame), differences in self-employment coverage, and ecological confounding by national employment structure and activity composition. Missing values were not imputed. The study is reported in line with the STROBE statement (von Elm et al., 2007).

---

## 3. Results

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 11 years = 341 potential country-years, of which the United Kingdom had no data from 2019 onward (6 country-years without data). A valid workstation distribution was present in 20 to 23 countries per year for each severity category, giving 239 D_GE4 country-years in 23 countries and 238 FAT country-years in 23 countries. The main sample (no-information share of at most 20%) comprised 222 D_GE4 country-years in 22 countries and 217 FAT country-years in 23 countries. In 2024 the main sample comprised 22 countries for D_GE4 and 23 for FAT; in 2014 it comprised 19 countries for each severity. The same 19 countries entered the main sample in both 2014 and 2024. Additional countries entered the main D_GE4 sample over time: DE from 2018, IS from 2020 and IT from 2023. Country-years that were not reporting or had all workstation categories recorded as no information (the Not reporting or all NSP column of Table 1) numbered 11 in 2014 (CH, DE, FI, IE, IS, IT, LT, MT, PT, SE, UK) and 7 in 2024 (CH, FI, IE, LT, MT, PT, SE); NO had a no-information share above 20% in both years for D_GE4 and FR in 2014 for FAT, and these country-years were excluded from the main sample. Country-level counts, shares and reporting completeness for every main-sample country in 2014 and 2024 are given in Supplementary Tables S1 and S2.

Table 1 summarises coverage and sample counts. For the main D_GE4 sample, the coverage ratio (three-category sum divided by TOTAL) had a median of 99.85% (Q1 98.40%; Q3 100.00%), and the no-information share had a median of 0.15% (Q1 0.00%; Q3 1.60%) with a maximum of 19.08% (FR 2024). For the main FAT sample, the coverage ratio had a median of 100.00% (Q1 98.00%; Q3 100.00%) and the no-information share had a median of 0.00% (Q1 0.00%; Q3 1.88%) with a maximum of 18.84% (DE 2024). Across all valid country-years, the no-information share exceeded 20% in 17 D_GE4 and 21 FAT country-years, and the coverage ratio fell below 0.95 in 15.90% and 18.07% of valid country-years, respectively. A break-in-series flag was present in 29 country-years in 2020 for both severity categories; outside 2020, 7 country-years carried a flag (DE, FR and IT in 2017; ES in 2019; FR in 2022; NO in 2023 for D_GE4; EL and NO in 2023 for FAT). Neither 2014 nor 2024 carried any flag.

In the 2024 main FAT sample, the reported fatal total had a median of 48.0 fatal accidents (range 4 to 830); 5 countries recorded fewer than 20 fatal accidents (CY, EE, IS, LU, SI) and 3 recorded fewer than 10 (CY, IS, LU). In 2014, the median fatal total was 45.0 (range 5 to 280), with 3 countries below 20 (CY, EE, LU) and 1 below 10 (CY); the proportions of reported fatal accidents at occasional or mobile workstations were CY 80.00% (4 of 5; Wilson 95% interval 37.55–96.38), EE 43.75% (7 of 16; 23.10–66.82) and LU 30.00% (3 of 10; 10.78–60.32), all expressed on the reported fatal total denominator rather than the three-classified-category denominator used for the main shares. Wilson 95% intervals on the reported fatal total denominator for all main-sample countries in both years are reported in Supplementary Tables S1 and S2. The only true zero share for occasional or mobile workstations in the main samples occurred in 2014 for FAT in Poland (0 of 263); this country-year was retained in the main sample because the zero is a recorded count rather than missing information.

### 3.2 Workstation type composition in 2024 and 2014

Table 2 and Figure 2 show the composition of the main samples. In 2024, the median share of occasional or mobile workstations including travel on behalf of the employer (OCC_MOB_JRNY) was 23.56% for D_GE4 (Q1 13.43%; Q3 31.04%; bootstrap 95% CI 15.02–26.59; n = 22) and 58.33% for FAT (Q1 26.09%; Q3 68.75%; CI 36.00–62.16; n = 23). The median share of usual workstations or work within the establishment (USU_IN) was 73.91% for D_GE4 (67.96–81.31; CI 69.33–79.75) and 40.00% for FAT (29.69–69.23; CI 33.95–63.69). The OTH category had a median share of 0.44% for D_GE4 and 0.00% for FAT.

In 2014, the median OCC_MOB_JRNY share was 21.36% for D_GE4 (Q1 13.45%; Q3 28.16%; CI 14.76–26.71; n = 19) and 40.00% for FAT (Q1 27.08%; Q3 57.14%; CI 27.50–53.33; n = 19); the median USU_IN share was 76.88% for D_GE4 and 52.00% for FAT. In D_GE4 the lowest 2024 OCC_MOB_JRNY shares were in CZ (4.98%) and IT (5.07%), and the highest were in LU (43.68%), EL (41.59%) and AT (41.09%); in FAT the lowest were in HR (4.35%), CZ (10.00%) and BE (12.80%), and the highest were in EL (90.91%), LU (75.00%) and HU (70.90%). In 2014, the corresponding extremes were AT (4.03%) and EL (40.96%) for D_GE4 and PL (0.00%) and CY (80.00%) for FAT.

With the official reported total as the denominator, the median OCC_MOB_JRNY share in 2024 was 23.56% for D_GE4 (Q1 13.43%; Q3 29.39%) and 56.00% for FAT (Q1 24.00%; Q3 65.05%). The country-level Spearman rank correlation between the classified-denominator and reported-total denominator shares was 0.9947 in 2014 D_GE4 (n = 19), 0.9982 in 2014 FAT (n = 19), 0.9977 in 2024 D_GE4 (n = 22) and 0.9792 in 2024 FAT (n = 23), showing that country ordering was nearly unchanged by the choice of denominator (Table 7; Supplementary Table S4, Panel D). Across the pooled main samples (2014–2024), the median OCC_MOB_JRNY share was 22.43% for D_GE4 (n = 222 country-years in 22 countries; Q1 14.39%; Q3 29.11%; CI 15.84–26.03) and 45.45% for FAT (n = 217 country-years in 23 countries; Q1 26.04%; Q3 64.37%; CI 32.56–58.33).

### 3.3 Fatal versus non-fatal workstation type profile within country-years

Table 3 and Figure 3 show the within-country-year difference between the FAT share and the D_GE4 share. The pre-specified primary outcome P1, the FAT minus D_GE4 difference in the share of occasional or mobile workstations including travel on behalf of the employer in 2024, was +28.77 percentage points (Q1 15.81; Q3 37.57; bootstrap 95% CI 19.45–36.12), with a higher FAT share in 19 of 22 paired country-years and a lower share in 3 (BE, CY, HR). The difference was statistically significant by the Wilcoxon signed-rank test (p < 0.001), the sign-flip permutation test (p < 0.001 for the median and p < 0.001 for the mean) and the sign test (p < 0.001); the Benjamini–Hochberg q value within the three-category family was < 0.001. The same applied to USU_IN (q < 0.001). The mirror category USU_IN had a median difference of −31.10 percentage points (Q1 −41.82; Q3 −20.37; CI −38.27 to −21.31; higher FAT share in 2 of 22 pairs; p < 0.001). The secondary outcome S1, the 2014 paired difference, showed the same direction: +17.00 percentage points for OCC_MOB_JRNY (Q1 13.86; Q3 32.64; CI 13.98–29.63; 17 of 18 pairs positive; Wilcoxon p = 0.002; q = 0.002), against −19.30 points for USU_IN (0 of 18 pairs positive; p < 0.001; q < 0.001). Excluding the 2014 Polish fatal country-year (S9) gave a 2014 paired difference of +17.81 percentage points (bootstrap 95% CI 14.06–32.64; 17 of 17 paired country-years positive; Wilcoxon p < 0.001) and a 2014–2024 fatal paired change of +6.35 points (n = 18; Wilcoxon p = 0.306).

In the subset with a reported fatal total of at least 20 fatal accidents in 2024 (17 paired country-years), the median FAT minus D_GE4 difference in the OCC_MOB_JRNY share was +31.24 percentage points (15 positive, 2 negative), and in 2014 (15 paired country-years) it was +16.18 percentage points (14 positive, 1 negative). Across the pooled main paired country-years excluding 2020 (190 country-years in 22 countries; unit of testing the country mean), the country-mean difference had a median of +21.50 percentage points (bootstrap 95% CI 12.34–29.62; Wilcoxon p < 0.001). Among the five 2024 FAT main-sample countries with fewer than 20 fatal accidents, the proportions of reported fatal accidents at occasional or mobile workstations (reported fatal total denominator) were CY 20.00% (1 of 5; Wilson 95% interval 3.62–62.45), EE 50.00% (7 of 14; 26.80–73.20), IS 20.00% (1 of 5; 3.62–62.45), LU 75.00% (3 of 4; 30.06–95.44) and SI 30.77% (4 of 13; 12.68–57.63).

### 3.4 Changes between 2014 and 2024

Table 4 and Figure 4 (Panel A) show the within-country change between 2014 and 2024 for the 19 countries in the main sample in both years. The pre-specified primary outcome P2, the change in the FAT share of occasional or mobile workstations, was +6.45 percentage points (Q1 −9.23; Q3 30.83; bootstrap 95% CI −5.85 to 24.45), with 12 countries increasing and 7 decreasing (Wilcoxon p = 0.184; sign-flip permutation p = 0.295 for the median and p = 0.230 for the mean; sign test p = 0.359). The pre-specified primary outcome P3, the change in the D_GE4 share of that category, was −0.68 percentage points (Q1 −1.56; Q3 3.73; CI −1.36 to 2.99), with 9 countries increasing and 10 decreasing (Wilcoxon p = 0.687; permutation p = 0.624 for the median; sign test p = 1.000). Both confidence intervals included zero, so the 2014–2024 changes are reported descriptively. For the subset of countries with at least 20 fatal accidents in both years (15 countries), the median FAT change was +7.78 percentage points (10 increasing, 5 decreasing; Wilcoxon p = 0.100). The largest country-level changes included AT (D_GE4 +37.05 points and FAT +60.29 points), PL (FAT +70.00 points) and HR (FAT −47.65 points), which changed alongside reporting and coding practice; LU changed in the opposite direction for D_GE4 (−27.54 points).

### 3.5 Annual trajectory, 2014–2024

Table 5 and Figure 4 (Panel B) show the annual median OCC_MOB_JRNY shares in the main samples by year, with 2020 reported separately because all 29 country-years carried a break-in-series flag. For D_GE4 the annual median was 21.36% in 2014 (n = 19), ranged between 20.77% and 23.56% across 2015–2024, and was 23.56% in 2024 (n = 22). For FAT the annual median was 40.00% in 2014 (n = 19), ranged between 39.64% and 58.33% across 2015–2024, and was 58.33% in 2024 (n = 23). The EU27 aggregate for 2024 was 22.10% for D_GE4 and 50.96% for FAT, with a no-information share of 15.04% and 11.38% of the reported total; in 2014 the corresponding EU27 values were 18.77% and 39.51%, with no-information shares of 52.20% and 46.21%. The share of no information in the EU27 aggregate fell as DE, IS and IT began reporting, so the EU aggregate time series reflects changes in the reporting country composition and is reported for context only; the paired within-country analysis in Section 3.4 is the appropriate basis for change.

### 3.6 Sector, sex and age subgroups in 2024

Table 6, Figure 5 and Supplementary Table S3 show the 2024 OCC_MOB_JRNY shares by NACE one-digit sector, sex and age group, with each subgroup restricted to its own no-information share of at most 20%; Table 6 reports sex, age and the 12 sectors with at least 10 main-sample countries in both severity categories, and the full 22-sector table is given in Supplementary Table S3. Among the NACE sectors with at least 10 main-sample countries, the highest median D_GE4 shares were in construction (F, 55.49%, n = 22), water supply and waste management (E, 44.89%, n = 22), transportation and storage (H, 44.78%, n = 21), information and communication (J, 41.22%, n = 21) and electricity and gas (D, 36.39%, n = 20). Sector J has 8 main-sample countries for FAT, below the Table 6 criterion of at least 10 countries in both severity categories, so it appears in Supplementary Table S3 rather than in Table 6. The lowest were in accommodation and food service (I, 5.49%, n = 21) and manufacturing (C, 8.11%, n = 22). For FAT, among the 13 sectors with at least 10 main-sample countries, the highest median shares were in transportation and storage (H, 75.00%, n = 22), professional and technical activities (M, 65.15%, n = 12), administrative support (N, 59.70%, n = 16), construction (F, 50.00%, n = 23), public administration (O, 50.00%, n = 18) and water supply and waste management (E, 50.00%, n = 13). By sex, the median D_GE4 OCC_MOB_JRNY share was 30.08% in men (n = 22) and 11.15% in women (n = 22), and the median FAT share was 54.55% in men (n = 23) and 50.00% in women (n = 18). By age, the 2024 D_GE4 share was 18.55% among workers aged under 25 (n = 21), 24.57% at ages 25–54 (n = 22) and 23.48% at ages 55 and over (n = 22); the corresponding FAT shares were 64.58% (n = 18), 50.00% (n = 23) and 50.00% (n = 22).

### 3.7 Sensitivity analyses

Table 7 summarises the sensitivity analyses. Under the official reported-total denominator, the 2024 FAT minus D_GE4 paired difference was +27.91 percentage points (n = 22; Wilcoxon p < 0.001) and the 2014 difference was +17.07 points (n = 18; p = 0.002); the 2014 to 2024 paired change was +6.25 points for FAT (p = 0.198) and −0.65 points for D_GE4 (p = 0.658). With a no-information threshold of 10%, the 2024 D_GE4 and FAT main samples included 21 and 22 countries with median OCC_MOB_JRNY shares of 23.86% and 54.17%, and the paired difference was +28.77 points (n = 20); with a threshold of 5%, the samples included 20 and 20 countries with median shares of 23.56% and 58.85%, and the paired difference was +28.77 points (n = 20). With a fatal-count threshold of at least 20 fatal accidents, the 2024 paired difference was +31.24 points (n = 17; p < 0.001) and the 2014 difference was +16.18 points (n = 15; p = 0.005); with at least 10 fatal accidents the corresponding values were +29.20 points (n = 19; p < 0.001) and +16.18 points (n = 17; p = 0.003).

Excluding country-years with a break-in-series flag gave a pooled country-mean paired difference of +21.50 points in the non-2020 main paired sample (190 country-years, 22 countries; p < 0.001). In the fixed panel of 19 countries in the main sample in both years, the 2024 D_GE4 median OCC_MOB_JRNY share was 23.86% (2014: 21.36%); the 2024 paired difference among the 18 countries paired in both years was +28.77 points (n = 18; p < 0.001). After excluding the three countries that started reporting during the period (DE, IT and IS), the 2024 D_GE4 sample included 19 countries with a median share of 23.86% and a paired difference of +28.34 points (n = 19; p < 0.001). Excluding PL (the 2014 FAT true-zero country) gave a 2014 paired difference of +17.81 points (n = 17; p < 0.001) and a 2014–2024 FAT change of +6.35 points (n = 18; p = 0.306). Including valid country-years with a no-information share above 20% gave 2014 D_GE4 and 2024 D_GE4 medians of 21.22% and 23.26%, with paired differences of +17.00 points (n = 20) and +28.34 points (n = 23). The count-weighted mean paired difference in 2024 was +31.18 points (bootstrap 95% CI 21.17–38.05; unweighted mean +25.36, unweighted median +28.77); in 2014 the count-weighted mean was +26.94 points (CI −1.68 to 43.09). Subgroup composition was stable across threshold and count restrictions as reported in Table 7 and the supplementary subgroup table. Under worst-case allocation of all no-information and residual counts, the 2024 median OCC_MOB_JRNY share ranged from 23.56% (lower bound) to 24.35% (upper bound) for D_GE4 and from 56.00% to 59.38% for FAT (reported-total denominator; observed 2024 medians 23.56% and 58.33%; Supplementary Table S4, Panel B). The conservative 2024 paired-difference bounds were +25.45 percentage points (FAT lower bound minus D_GE4 upper bound; bootstrap 95% CI 11.46–33.99) and +29.08 points (FAT upper bound minus D_GE4 lower bound; 21.46–36.74), with the lower bound positive in 19 of 22 pairs; in 2014 the bounds were +16.79 (CI 10.17–28.74) and +18.24 (15.20–30.05), positive in 17 of 18 pairs. The direction of the fatal-versus-non-fatal difference therefore does not depend on how unclassified accidents were allocated.

---

## 4. Discussion

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the workstation type composition of recorded occupational injuries differed markedly by severity. In 2024, among recorded accidents with a classified workstation type in the main sample of countries reporting no information for at most 20% of accidents, the median country share of occasional or mobile workstations within the three classified categories was 23.56% for non-fatal accidents with more than three days of absence and 58.33% for fatal accidents; expressed as a share of the reported total, the corresponding medians were 23.56% and 56.00%. Within the same country-year, the fatal share was higher than the non-fatal share by 28.77 percentage points in 2024 (19 of 22 paired countries positive) and by 17.00 points in 2014 (17 of 18). Between 2014 and 2024, the median paired change was +6.45 points for fatal accidents and −0.68 points for non-fatal accidents, with confidence intervals including zero. The pattern was stable across denominators, completeness thresholds, the fatal-count restriction, exclusion of break-flagged country-years, the fixed country panel and worst-case allocation of unclassified accidents.

The contrast between fatal and non-fatal workstation profiles is the central finding. Within the three classified workstation categories, occasional or mobile workstations including travel on behalf of the employer accounted for a median country share of 23.56% among recorded non-fatal accidents and 58.33% among recorded fatal accidents in the 2024 main sample; as a share of the reported total, the median was 23.56% for non-fatal accidents and 56.00% for fatal accidents. This difference describes the composition of recorded accidents of different severity and does not estimate the risk of a fatal accident per worker at a given workstation type, because the counts have no employment denominator and the fatal and non-fatal categories follow different recording criteria (death within one year and more than three days of absence). Within those limits, the pattern is consistent with the recognition that work-related road traffic and travel on behalf of the employer contribute heavily to fatal occupational injuries (Rodríguez-Acosta et al., 2025) and with comparisons of fatal and non-fatal accident circumstances (Salminen et al., 1992). It also aligns with the official EU-level statement that the workstation composition differs between non-fatal and fatal accidents (Eurostat, 2025), while adding the country-level distribution, the within-country-year paired contrast and its stability across countries and years.

The country-level distribution shows substantial heterogeneity. In 2024 the median D_GE4 OCC_MOB_JRNY share was 23.56% with an interquartile range from 13.43% to 31.04%, and the country range extended from 4.98% in CZ to 43.68% in LU. For fatal accidents the median was 58.33% with an interquartile range from 26.09% to 68.75% and a country range from 4.35% in HR to 90.91% in EL. The interquartile ranges overlap between the two severity categories, and some countries recorded a lower fatal than non-fatal share (BE, CY and HR in 2024). The direction of the paired difference was nevertheless positive in 19 of 22 countries in 2024 and in 17 of 18 countries in 2014, with the same direction in the 2014 comparison and across the fatal-count, denominator and fixed-panel sensitivity analyses. The cross-country heterogeneity in the size of the paired difference may reflect differences in economic structure (sectors with mobile work), in recording and classification practice, and in the completeness of the workstation variable.

The composition varied strongly by sector and by sex in 2024. Non-fatal OCC_MOB_JRNY shares were highest in construction (median 55.49%), water supply and waste management (44.89%), transportation and storage (44.78%), information and communication (41.22%) and electricity and gas (36.39%), and lowest in accommodation and food service (5.49%) and manufacturing (8.11%). Fatal shares were highest in transportation and storage (75.00%) and construction (50.00%). The sector gradient shows that the overall composition is a mixture of sectors with different shares of mobile and occasional work, so the national composition reflects both the sector structure of the covered economy and within-sector practices. By sex, the median D_GE4 share was higher in men (30.08%) than in women (11.15%), whereas the median FAT shares were closer (54.55% and 50.00%). Age-group differences were small for D_GE4 and moderate for FAT. These subgroup contrasts are descriptive and were not tested for significance across subgroups.

The 2014 to 2024 change was modest for non-fatal accidents and uncertain for fatal accidents. For D_GE4 the median paired change in the OCC_MOB_JRNY share was −0.68 points with half of countries increasing and half decreasing, and for FAT it was +6.45 points with 12 countries increasing and 7 decreasing; both intervals included zero. Several explanations are possible and cannot be distinguished with these data: changes in reporting and coding practice, the entry of new reporting countries over the period, the 2020 break in series, changes in sector composition, and genuine changes in the distribution of accident types. The annual country medians show a broad range for FAT (40.00% to 58.33%) without a monotonic direction, so the trajectory is described rather than interpreted as a trend. The EU27 aggregate for FAT rose from 39.51% in 2014 to 50.96% in 2024 while its no-information share fell from 46.21% to 11.38%, and the share of no information is substantially higher than the country-median shares in the main sample; the EU aggregate time series cannot be interpreted as a change in composition because the reporting country composition changed with DE, IS and IT entering during the period.

The data-check correction is part of the measurement contribution. Countries in which all workstation categories were recorded as no information have zero counts for OCC_MOB_JRNY, USU_IN and OTH. When these country-years are included in a four-category denominator (including NSP) or when the zero OCC_MOB_JRNY count is read as a zero share, the country median is pulled towards zero. The main analysis therefore uses the three classified categories as the denominator and restricts the main sample to country-years with a no-information share of at most 20%, reporting the no-information share and the excluded countries in full. The main sample covers 19 to 23 countries over the period, and the 2014 and 2024 samples are not the same set of countries (DE, IS and IT enter later and NO and FR are excluded in some years). The sensitivity analyses with fixed panels, the exclusion of new reporting countries and the inclusion of excluded country-years addressed this composition change. The no-information share in the EU27 aggregate (15.04% for D_GE4 and 11.38% for FAT in 2024) also shows that the official aggregate is not directly comparable to the main-sample country medians.

Several aspects of measurement limit what can be concluded. First, the workstation variable records the type of workstation in national reporting practice, and the no-information category was not imputed. Second, the reliability and validity of ESAW variable coding have been questioned (Molinero-Ruiz et al., 2015), and the completeness of coding varies between countries and over time, in line with evidence from occupational injury surveillance coding (Scott et al., 2022). Third, a break-in-series flag was present in all 29 country-years of 2020 for both severity categories, and in 7 further country-years, so 2020 was reported separately and the flagged years were examined in sensitivity analyses. Fourth, the counts have no employment denominator, and shares describe the composition of recorded accidents rather than accident risk or incidence per worker. Fifth, the fatal and non-fatal definitions refer to death within one year and more than three calendar days of absence, respectively, so the two severity categories are not interchangeable measures of severity. Sixth, the main analysis covers all economic activities combined, and the sector, sex and age analyses were conducted for the two comparison years only; the subgroup counts are small in some sectors. Seventh, several fatal shares rest on small counts, and the fatal-count restriction of at least 20 fatal accidents left 17 paired countries in 2024 and 15 in 2014; the direction and magnitude of the paired difference were similar in those subsets (2024 +31.24 points; 2014 +16.18 points). Eighth, national reporting systems differ in how the workstation type is recorded and classified, and self-employment coverage and reporting practices differ across countries.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. The workstation classification is limited to three classified categories (with other and no information), and the activity dimension in the main analysis is the all-industry total. The main sample includes only countries reporting a no-information share of at most 20%, and the country set changes over the period. Coverage of the workstation variable was incomplete in some countries and years, and the 2020 break-in-series flag affected all reporting countries. No information on reporting-system quality, employment structure, self-employment coverage or accident mechanism was included. The dated analysis plan was prepared before the outcome analysis and is provided as supplementary material, but the analysis was not registered in a public registry; STROBE reporting was followed where applicable (von Elm et al., 2007). Worst-case bounds for unclassified accidents did not change the direction of the main paired difference, but they cannot recover the true allocation of no-information accidents.

### Conclusions

Across 31 European countries in 2014–2024, recorded non-fatal occupational injuries with more than three days of absence were concentrated at usual workstations or within the establishment (median 73.91% in 2024), whereas recorded fatal accidents were concentrated at occasional or mobile workstations, including travel on behalf of the employer (median country share 58.33% within the three classified categories in the main sample). Within the same country-year, the fatal workstation profile differed markedly from the non-fatal profile: the occasional or mobile workstation share was higher for fatal than non-fatal accidents by a median of 28.77 percentage points in 2024 and 17.00 points in 2014, in the same direction across the large majority of reporting countries and across denominator, completeness and fatal-count sensitivity analyses. Between 2014 and 2024, no clear change was detected in the within-country composition. Comparisons of occupational accidents by workstation type should report the no-information share, the excluded countries, small fatal counts and break-in-series flags on which composition shares rest.

---

## Declarations

**Ethics approval and consent to participate:** Not applicable; the study used published aggregate statistics without individual-level data. [To be confirmed at submission]

**Consent for publication:** Not applicable.

**Data availability:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicator hsw_ph3_01). Code availability: derived data, analysis scripts, result files, figure source data, the dated analysis plan (25 December 2026) and Supplementary Tables S1–S4 will be deposited in a public repository [repository link to be added; to be confirmed at submission].

**Competing interests:** None declared. [To be confirmed at submission]

**Funding:** None. [To be confirmed at submission]

**Author contributions (CRediT):** [To be confirmed at submission]

**Acknowledgements:** None. [To be confirmed at submission]

**Declaration of generative AI and AI-assisted technologies in the manuscript preparation process:** [To be completed at submission]

**Reporting guideline:** The study is reported in line with the STROBE statement for cross-sectional studies (von Elm et al., 2007); the completed checklist is provided as a supplement. The data availability and code availability statements are provided above, and the analysis scripts are deposited for reproducibility.

---

## References

- Bachelet, V.C. (2018). Work-related injuries resulting in death in Chile: a cross-sectional study on 2014 and 2015 registries. *BMJ Open* 8(6), e020393. https://doi.org/10.1136/bmjopen-2017-020393
- Castaldo, A., Germani, A.R., Marrocco, A., Forti, M., & Salustri, A. (2023). Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. *Applied Economics* 56(24), 2931–2946. https://doi.org/10.1080/00036846.2023.2203458
- Coelho, D.A. (2017). European countries social and working conditions association with fatal and non-fatal occupational accidents. In *Advances in Safety Management and Human Factors* (pp. 86–98). Springer. https://doi.org/10.1007/978-3-319-60525-8_10
- Coelho, D.A. (2020). Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. *Sigurnost* 62(3). https://doi.org/10.31306/s.62.3.5
- European Commission, Eurostat (2013). *European Statistics on Accidents at Work (ESAW): summary methodology*. Publications Office of the European Union, Luxembourg. https://doi.org/10.2785/40882
- Eurostat (2022). *Accidents at work by sex, age, severity, NACE Rev. 2 activity and workstation (hsw_ph3_01)* [online database]. Data updated 2026-10-21; accessed 2026-12-25. https://doi.org/10.2908/HSW_PH3_01
- Eurostat (2025). *Accidents at work – statistics on causes and circumstances*. Statistics Explained. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances
- Fuentes-Bargues, J.L., Sánchez-Lite, A., González-Gaya, C., & Artacho-Ramírez, M.A. (2023). Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain. *Heliyon* 9(11), e22219. https://doi.org/10.1016/j.heliyon.2023.e22219
- Gústafsson, L., & Tómasson, K. (2011). *Fatal occupational accidents in the Nordic countries 2003–2008*. TemaNord 2011:501. Nordic Council of Ministers. https://doi.org/10.6027/tn2011-501
- Isik, V. (2026). Fatal occupational injuries in cross-national perspective: panel evidence from 46 countries, 2008–2024. *Safety and Health at Work* 17(4), 521–529. https://doi.org/10.1016/j.shaw.2026.08.006
- Jarl, T. (1980). Fatal occupational accidents in Sweden. *Accident Analysis & Prevention* 12(3), 185–188. https://doi.org/10.1016/0001-4575(80)90017-2
- Kreshpaj, B., Bodin, T., Wegman, D.H., Matilla-Santander, N., Burström, B., Kjellberg, K., Davis, L.K., Hemmingsson, T., Jonsson, J., Håkansta, C., & Orellana, C. (2021). Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. *Occupational and Environmental Medicine* 79(1), 3–9. https://doi.org/10.1136/oemed-2021-107856
- Lombardi, M., Fargnoli, M., & Parise, G. (2019). Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. *International Journal of Environmental Research and Public Health* 16(23), 4748. https://doi.org/10.3390/ijerph16234748
- Molinero-Ruiz, E., Pitarque, S., Fondevila-McDonald, Y., & Martín-Bustamante, M. (2015). How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. *Safety Science* 79, 72–79. https://doi.org/10.1016/j.ssci.2015.05.005
- Räsänen, T., Reiman, A., Puolamäki, K., Savvides, R., Oikarinen, E., & Lantto, E. (2022). Finding statistically significant high accident counts in exploration of occupational accident data. *Journal of Safety Research* 82, 28–37. https://doi.org/10.1016/j.jsr.2022.04.003
- Rodríguez-Acosta, R.L., Byler, C.G., & Pratt, S.G. (2025). Fatal work-related motor vehicle crashes in the United States, 2011–2014: analysis of matched data from the Census of Fatal Occupational Injuries and the Fatality Analysis Reporting System. *Journal of Safety Research* 93, 354–364. https://doi.org/10.1016/j.jsr.2025.03.009
- Salminen, S., Saari, J., Saarela, K.L., & Räsänen, T. (1992). Fatal and non-fatal occupational accidents: identical versus differential causation. *Safety Science* 15(2), 109–118. https://doi.org/10.1016/0925-7535(92)90011-N
- Scott, E., Hirabayashi, L., Luschen, K., Krupa, N., & Jenkins, P. (2022). Ensuring data quality and maximizing efficiency in coding agricultural and forestry injuries: lessons to improve occupational injury surveillance. *Journal of Safety Research* 83, 323–328. https://doi.org/10.1016/j.jsr.2022.09.006
- Takala, J., Hämäläinen, P., Sauni, R., Nygård, C.-H., Gagliardi, D., & Neupane, S. (2023). Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. *Scandinavian Journal of Work, Environment & Health* 50(2), 73–82. https://doi.org/10.5271/sjweh.4132
- von Elm, E., Altman, D.G., Egger, M., Pocock, S.J., Gøtzsche, P.C., & Vandenbroucke, J.P. (2007). The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. *The Lancet* 370(9596), 1453–1457. https://doi.org/10.1016/S0140-6736(07)61602-X

---

## Tables

### Table 1. Sample flow and reporting completeness, by year (Eurostat ESAW hsw_ph3_01; 31 countries, 2014–2024)

Panel A. Country-year counts by year (main denominator: three classified workstation categories; main sample: no-information share ≤ 20%)

| Year | Valid D_GE4 | Valid FAT | Main D_GE4 | Main FAT | NSP≤10% D_GE4 | NSP≤10% FAT | NSP≤5% D_GE4 | NSP≤5% FAT | Main pairs | FAT ≥20 | Break-flag pairs | No data |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2014 | 20 | 20 | 19 | 19 | 17 | 19 | 17 | 18 | 18 | 16 | 0 | 0 |
| 2015 | 20 | 20 | 19 | 18 | 18 | 18 | 18 | 17 | 18 | 15 | 0 | 0 |
| 2016 | 20 | 20 | 19 | 19 | 18 | 19 | 17 | 18 | 18 | 17 | 0 | 0 |
| 2017 | 21 | 20 | 19 | 17 | 18 | 16 | 18 | 15 | 17 | 14 | 3 | 0 |
| 2018 | 21 | 21 | 20 | 19 | 19 | 18 | 18 | 18 | 19 | 15 | 0 | 0 |
| 2019 | 22 | 22 | 20 | 19 | 19 | 18 | 18 | 17 | 19 | 15 | 1 | 1 |
| 2020 | 23 | 23 | 21 | 20 | 20 | 20 | 18 | 18 | 20 | 15 | 29 | 1 |
| 2021 | 23 | 23 | 21 | 21 | 20 | 20 | 18 | 18 | 21 | 16 | 0 | 1 |
| 2022 | 23 | 23 | 20 | 21 | 20 | 20 | 19 | 17 | 20 | 16 | 1 | 1 |
| 2023 | 23 | 23 | 22 | 21 | 22 | 21 | 20 | 19 | 21 | 17 | 2 | 1 |
| 2024 | 23 | 23 | 22 | 23 | 21 | 22 | 20 | 20 | 22 | 18 | 0 | 1 |

Panel B. Country sets, 2014 and 2024

| Year | Severity | Main sample (n) | Main sample countries | Excluded (NSP > 20%) | Not reporting or all NSP |
|---|---|---|---|---|---|
| 2014 | D_GE4 | 19 | AT, BE, BG, CY, CZ, DK, EE, EL, ES, FR, HR, HU, LU, LV, NL, PL, RO, SI, SK | NO | CH, DE, FI, IE, IS, IT, LT, MT, PT, SE, UK |
| 2014 | FAT | 19 | AT, BE, BG, CY, CZ, DK, EE, EL, ES, HR, HU, LU, LV, NL, NO, PL, RO, SI, SK | FR | CH, DE, FI, IE, IS, IT, LT, MT, PT, SE, UK |
| 2024 | D_GE4 | 22 | AT, BE, BG, CY, CZ, DE, DK, EE, EL, ES, FR, HR, HU, IS, IT, LU, LV, NL, PL, RO, SI, SK | NO | CH, FI, IE, LT, MT, PT, SE |
| 2024 | FAT | 23 | AT, BE, BG, CY, CZ, DE, DK, EE, EL, ES, FR, HR, HU, IS, IT, LU, LV, NL, NO, PL, RO, SI, SK | None | CH, FI, IE, LT, MT, PT, SE |

Panel C. Reporting completeness in valid and main samples, 2014–2024

| Sample | Severity | Country-years | Countries | Median coverage ratio (Q1–Q3) | Median NSP share (Q1–Q3) | Maximum NSP share (country-year) | Valid country-years with NSP > 20% |
|---|---|---|---|---|---|---|---|
| Valid | D_GE4 | 239 | 23 | 99.76% (97.97–100.00) | 0.24% (0.00–2.04) | 99.98% (DE 2017) | 17 |
| Valid | FAT | 238 | 23 | 100.00% (96.88–100.00) | 0.00% (0.00–3.03) | 88.64% (NO 2017) | 21 |
| Main | D_GE4 | 222 | 22 | 99.85% (98.40–100.00) | 0.15% (0.00–1.60) | 19.08% (FR 2024) | 0 |
| Main | FAT | 217 | 23 | 100.00% (98.00–100.00) | 0.00% (0.00–1.88) | 18.84% (DE 2024) | 0 |

Note. Coverage ratio = sum of USU_IN, OCC_MOB_JRNY and OTH divided by TOTAL. NSP share = no information divided by TOTAL. Main sample = valid country-year with NSP share ≤ 0.20. Main pairs = country-years with both D_GE4 and FAT in the main sample. FAT ≥20 = main FAT country-years with reported TOTAL ≥ 20 fatal accidents. Break-flag pairs = paired country-years with a break-in-series flag. The United Kingdom had no data from 2019 onward (6 country-years). The 2014 FAT true zero for OCC_MOB_JRNY was Poland (0 of 263).

### Table 2. Workstation type composition in the main samples, 2024 and 2014 (median share, %, of the three classified categories)

Panel A. D_GE4

| Year | Category | n | Median | Q1–Q3 | Bootstrap 95% CI | Lowest country | Highest country |
|---|---|---|---|---|---|---|---|
| 2014 | USU_IN | 19 | 76.88 | 69.48–84.52 | 70.35–83.93 | EL 59.01 | AT 95.90 |
| 2014 | OCC_MOB_JRNY | 19 | 21.36 | 13.45–28.16 | 14.76–26.71 | AT 4.03 | EL 40.96 |
| 2014 | OTH | 19 | 0.31 | 0.00–2.63 | 0.00–2.14 | CZ 0.00 | NL 8.30 |
| 2024 | USU_IN | 22 | 73.91 | 67.96–81.31 | 69.33–79.75 | LU 55.96 | CZ 95.02 |
| 2024 | OCC_MOB_JRNY | 22 | 23.56 | 13.43–31.04 | 15.02–26.59 | CZ 4.98 | LU 43.68 |
| 2024 | OTH | 22 | 0.44 | 0.00–3.51 | 0.04–2.69 | CZ 0.00 | NL 10.49 |

Panel B. FAT

| Year | Category | n | Median | Q1–Q3 | Bootstrap 95% CI | Lowest country | Highest country |
|---|---|---|---|---|---|---|---|
| 2014 | USU_IN | 19 | 52.00 | 34.15–72.50 | 40.00–70.00 | PL 0.00 | NO 98.36 |
| 2014 | OCC_MOB_JRNY | 19 | 40.00 | 27.08–57.14 | 27.50–53.33 | PL 0.00 | CY 80.00 |
| 2014 | OTH | 19 | 0.00 | 0.00–6.17 | 0.00–2.56 | AT 0.00 | PL 100.00 |
| 2024 | OCC_MOB_JRNY | 23 | 58.33 | 26.09–68.75 | 36.00–62.16 | HR 4.35 | EL 90.91 |
| 2024 | USU_IN | 23 | 40.00 | 29.69–69.23 | 33.95–63.69 | EL 9.09 | HR 95.65 |
| 2024 | OTH | 23 | 0.00 | 0.00–5.00 | 0.00–4.17 | AT 0.00 | IS 20.00 |

Panel C. Pooled main sample, 2014–2024

| Severity | Category | Country-years | Countries | Median | Q1–Q3 | Bootstrap 95% CI |
|---|---|---|---|---|---|---|
| D_GE4 | USU_IN | 222 | 22 | 73.66 | 67.62–83.93 | 71.19–81.59 |
| D_GE4 | OCC_MOB_JRNY | 222 | 22 | 22.43 | 14.39–29.11 | 15.84–26.03 |
| D_GE4 | OTH | 222 | 22 | 0.59 | 0.02–3.17 | 0.06–2.47 |
| FAT | USU_IN | 217 | 23 | 47.62 | 34.11–69.23 | 38.09–61.06 |
| FAT | OCC_MOB_JRNY | 217 | 23 | 45.45 | 26.04–64.37 | 32.56–58.33 |
| FAT | OTH | 217 | 23 | 0.00 | 0.00–6.61 | 0.00–3.57 |

Note. Shares use the three classified categories (USU_IN, OCC_MOB_JRNY, OTH) as denominator. Bootstrap CIs are country-cluster percentile intervals (2,000 replicates, seed 20261225). With the official reported total as denominator, the 2024 median OCC_MOB_JRNY share was 23.56% (Q1 13.43%; Q3 29.39%) for D_GE4 and 56.00% (Q1 24.00%; Q3 65.05%) for FAT; country-level Spearman rank correlations between the two denominators were 0.9947 (2014 D_GE4, n = 19), 0.9982 (2014 FAT, n = 19), 0.9977 (2024 D_GE4, n = 22) and 0.9792 (2024 FAT, n = 23). USU_IN = usual workplace or within the establishment; OCC_MOB_JRNY = occasional or mobile workstation, including travel on behalf of the employer; OTH = other workstation. The country-level Spearman rank correlations are computed across countries between the classified-denominator and reported-total denominator shares; an earlier working-draft value derived from category medians was not submitted or published and is superseded by the country-level values reported here.

### Table 3. Within-country-year FAT minus D_GE4 difference in workstation category shares (percentage points), 2024 and 2014

| Year | Category | n pairs | Median difference (pp) | Q1–Q3 | Pos/Neg/Zero | Bootstrap 95% CI | Wilcoxon p | Permutation p (median) | Sign test p |
|---|---|---|---|---|---|---|---|---|---|
| 2014 | USU_IN | 18 | −19.30 | −36.52 to −14.06 | 0/18/0 | −34.58 to −14.29 | <0.001 | 0.002 | <0.001 |
| 2014 | OCC_MOB_JRNY | 18 | +17.00 | +13.86 to +32.64 | 17/1/0 | +13.98 to +29.63 | 0.002 | 0.013 | <0.001 |
| 2014 | OTH | 18 | 0.00 | −0.31 to +0.43 | 5/8/5 | −0.21 to +0.21 | 0.861 | 1.000 | 0.581 |
| 2024 | USU_IN | 22 | −31.10 | −41.82 to −20.37 | 2/20/0 | −38.27 to −21.31 | <0.001 | <0.001 | <0.001 |
| 2024 | OCC_MOB_JRNY | 22 | +28.77 | +15.81 to +37.57 | 19/3/0 | +19.45 to +36.12 | <0.001 | <0.001 | <0.001 |
| 2024 | OTH | 22 | 0.00 | −0.04 to +2.79 | 9/7/6 | −0.02 to +1.77 | 0.079 | 1.000 | 0.804 |

Note. Within-country-year difference = FAT share minus D_GE4 share, each share expressed as a percentage of the three classified categories. Positive values indicate a higher share among fatal than non-fatal accidents. P1 (2024 OCC_MOB_JRNY) and S1 (2014 OCC_MOB_JRNY) are pre-specified outcomes. p values are two-sided. Benjamini–Hochberg q values within the three-category family (Wilcoxon p): 2024 USU_IN q < 0.001, OCC_MOB_JRNY q < 0.001, OTH q = 0.079; 2014 USU_IN q < 0.001, OCC_MOB_JRNY q = 0.002, OTH q = 0.861. The sign-flip permutation test used 20,000 permutations (p for the mean was < 0.001 in all three 2024 rows and 0.001 or lower for OCC_MOB_JRNY in 2014). Pooled non-2020 main pairs (190 country-years, 22 countries, country mean as unit): median OCC_MOB_JRNY difference +21.50 pp (bootstrap 95% CI 12.34–29.62; Wilcoxon p < 0.001). With a reported fatal total of at least 20: 2024 n = 17, median +31.24 pp; 2014 n = 15, median +16.18 pp. Excluding the 2014 Polish fatal country-year: 2014 n = 17, median +17.81 pp (bootstrap 95% CI 14.06–32.64; 17/17 positive; Wilcoxon p < 0.001). Country-level shares and Wilson 95% intervals are in Supplementary Tables S1 and S2.

### Table 4. Within-country paired change in workstation category shares, 2014 to 2024 (percentage points; 19 countries in the main sample in both years)

| Severity | Category | n | Median change (pp) | Q1–Q3 | % up / % down / % unchanged | Bootstrap 95% CI | Wilcoxon p | Permutation p (median) | Sign test p |
|---|---|---|---|---|---|---|---|---|---|
| D_GE4 | USU_IN | 19 | −0.57 | −3.77 to +1.76 | 9/10/0 | −2.83 to +1.56 | 0.546 | 1.000 | 1.000 |
| D_GE4 | OCC_MOB_JRNY | 19 | −0.68 | −1.56 to +3.73 | 9/10/0 | −1.36 to +2.99 | 0.687 | 0.624 | 1.000 |
| D_GE4 | OTH | 19 | 0.00 | −0.03 to +0.25 | 9/6/4 | −0.02 to +0.07 | 0.307 | 1.000 | 0.607 |
| FAT | USU_IN | 19 | −6.05 | −33.77 to +10.34 | 8/11/0 | −24.45 to +5.85 | 0.334 | 0.295 | 0.648 |
| FAT | OCC_MOB_JRNY | 19 | +6.45 | −9.23 to +30.83 | 12/7/0 | −5.85 to +24.45 | 0.184 | 0.295 | 0.359 |
| FAT | OTH | 19 | 0.00 | 0.00 to +2.44 | 5/4/10 | 0.00 to 0.00 | 0.678 | 1.000 | 1.000 |

Note. Change = 2024 share minus 2014 share in percentage points, each share expressed as a percentage of the three classified categories. P2 = FAT OCC_MOB_JRNY change; P3 = D_GE4 OCC_MOB_JRNY change. p values are two-sided. Benjamini–Hochberg q values within the three-category family (Wilcoxon p): D_GE4 all three categories q = 0.687; FAT OCC_MOB_JRNY q = 0.501, USU_IN q = 0.501, OTH q = 0.678. In the subset with at least 20 fatal accidents in both years (15 countries), the median FAT OCC_MOB_JRNY change was +7.78 pp (10 up, 5 down; Wilcoxon p = 0.100).

### Table 5. Annual median OCC_MOB_JRNY share (%) in the main sample, by year, 2014–2024

| Year | D_GE4 n | D_GE4 median (Q1–Q3) | FAT n | FAT median (Q1–Q3) | Break-flag pairs |
|---|---|---|---|---|---|
| 2014 | 19 | 21.36 (13.45–28.16) | 19 | 40.00 (27.08–57.14) | 0 |
| 2015 | 19 | 21.48 (14.74–27.50) | 18 | 39.64 (29.03–65.38) | 0 |
| 2016 | 19 | 20.77 (14.36–26.75) | 19 | 51.50 (24.14–69.59) | 0 |
| 2017 | 19 | 22.82 (14.92–26.75) | 17 | 44.77 (26.63–60.65) | 3 |
| 2018 | 20 | 22.83 (13.39–29.11) | 19 | 41.85 (26.19–60.92) | 0 |
| 2019 | 20 | 23.07 (12.92–28.85) | 19 | 48.72 (25.00–65.52) | 1 |
| 2020 | 21 | 23.17 (14.82–34.84) | 20 | 47.62 (26.64–68.83) | 29 |
| 2021 | 21 | 22.32 (13.90–34.40) | 21 | 53.53 (21.65–65.83) | 0 |
| 2022 | 20 | 22.03 (13.44–31.26) | 21 | 45.00 (24.07–64.33) | 1 |
| 2023 | 22 | 22.66 (15.79–29.27) | 21 | 45.45 (21.83–62.14) | 2 |
| 2024 | 22 | 23.56 (13.43–31.04) | 23 | 58.33 (26.09–68.75) | 0 |

Note. Main sample: valid country-year with no-information share ≤ 20%, three classified categories as denominator. 2020 is reported for completeness and not interpreted because 29 country-years carried a break-in-series flag. EU27 aggregate (no-information share of TOTAL in parentheses): 2024 D_GE4 22.10% (15.04%), FAT 50.96% (11.38%); 2014 D_GE4 18.77% (52.20%), FAT 39.51% (46.21%).

### Table 6. 2024 OCC_MOB_JRNY shares (%) by NACE sector (selected), sex and age group (subgroup-specific main sample)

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

### Table 7. Summary of sensitivity analyses

| Analysis | Main analysis | Sensitivity result | Direction |
|---|---|---|---|
| S1 Reported-total denominator | 2024 paired difference +28.77 pp (n = 22), p < 0.001 | +27.91 pp (n = 22), p < 0.001; 2014 +17.07 pp (n = 18), p = 0.002 | Same |
| S2 NSP threshold 10% | 2024 D_GE4/FAT n = 22/23, medians 23.56%/58.33% | n = 21/22, medians 23.86%/54.17%; paired difference +28.77 pp (n = 20) | Narrower sample |
| S2 NSP threshold 5% | As above | n = 20/20, medians 23.56%/58.85%; paired difference +28.77 pp (n = 20) | Narrower sample |
| S3 FAT ≥ 20 fatal accidents | 2024 paired difference +28.77 pp (n = 22) | +31.24 pp (n = 17), p < 0.001; 2014 +16.18 pp (n = 15) | Same, larger |
| S4 Excluding break-flagged country-years | Pooled non-2020 main pairs | 190 country-years, 22 countries; country-mean difference median +21.50 pp, p < 0.001 | Same |
| S5 Fixed common panel | 2024 D_GE4 n = 22, median 23.56% | 19 common countries, median 23.86%; paired difference +28.77 pp (n = 18) | Small change |
| S6 Excluding DE, IT, IS | 2024 D_GE4 n = 22, median 23.56% | n = 19, median 23.86%; paired difference +28.34 pp | Small change |
| S7 Country-level rank correlation between denominators | Main vs reported-total denominator | Spearman ρ = 0.9947 (2014 D_GE4, n = 19), 0.9982 (2014 FAT, n = 19), 0.9977 (2024 D_GE4, n = 22), 0.9792 (2024 FAT, n = 23) | Near-identical ordering |
| S8 Cross-year direction consistency | 2024 paired difference +28.77 pp | 2014 +17.00 pp | Same direction |
| S9 Excluding PL (2014 FAT zero) | 2014 paired difference +17.00 pp (n = 18) | +17.81 pp (n = 17; bootstrap 95% CI 14.06–32.64; 17/17 positive; p < 0.001); 2014–2024 FAT change +6.35 pp (n = 18; p = 0.306) | Change +0.81 pp |
| S10 Including excluded country-years | 2014 D_GE4 median 21.36% | Valid sample median 21.22%; paired difference +17.00 pp (n = 20); 2024 valid median 23.26%, paired +28.34 pp (n = 23) | Similar |
| S11 Subgroup threshold stability | 2024 sex and age subgroups | Direction stable across thresholds; female FAT 20% threshold n = 18, 10% threshold n = 17, FAT ≥ 20 n = 3 | Stable |
| S12 Count-weighted paired difference | 2024 equal-weight median +28.77 pp, mean +25.36 pp | Weighted mean +31.18 pp (bootstrap 95% CI 21.17–38.05); 2014 weighted mean +26.94 pp (CI −1.68 to 43.09) | Same direction |
| S13 Worst-case allocation of NSP and residual | 2024 paired difference +28.77 pp; 2024 medians 23.56% (D_GE4) and 58.33% (FAT) | Median shares 23.56–24.35% (D_GE4) and 56.00–59.38% (FAT, reported-total denominator); 2024 paired difference bounds +25.45 to +29.08 pp (19/22 lower-bound positive); 2014 bounds +16.79 to +18.24 pp (17/18 positive) | Same direction |

Note. pp = percentage points. Main analysis: three classified categories as denominator, main sample NSP share ≤ 20%. p values are two-sided Wilcoxon signed-rank tests unless stated otherwise. The 20% threshold was set a priori; among 239 valid D_GE4 country-years the median NSP share was 0.24% (Q1 0.00%; Q3 2.04%) and 92.9% were at or below 20% (Supplementary Table S4, Panel A). S13 assigns all NSP and residual counts to OCC_MOB_JRNY (upper) or USU_IN (lower) under the reported-total denominator.

---

## Figure legends

**Figure 1.** Sample flow and reporting completeness, 2014–2024. Panel A: number of valid and main-sample countries by year for non-fatal accidents with more than three days of absence (D_GE4) and fatal accidents (FAT); the grey band marks 2020, when 29 country-years carried a break-in-series flag. Panel B: median and maximum no-information (NSP) share of the reported total among valid country-years by year; the horizontal line marks the 20% main-sample threshold. Source data: Figure1_source.csv.

**Figure 2.** Workstation type composition in 2024 and 2014 (main samples). Median and interquartile range of the three classified category shares for D_GE4 and FAT with the three classified categories as denominator; the white diamond shows the median under the official reported-total denominator. Source data: Figure2_source.csv.

**Figure 3.** Within-country-year FAT minus D_GE4 difference in the OCC_MOB_JRNY share, 2024 and 2014 (main paired samples). Each point is a paired country-year; blue = positive difference, orange = negative difference; the dashed line and label mark the median paired difference. Source data: Figure3_source.csv.

**Figure 4.** Within-country paired change in the OCC_MOB_JRNY share, 2014 to 2024, and annual trajectory. Panel A: paired change for 19 countries in the main sample in both years (D_GE4 and FAT; blue = increase, orange = decrease; source data Figure4_source.csv). Panel B: annual median OCC_MOB_JRNY share in the main sample, 2014–2024 (D_GE4 and FAT), with interquartile ranges and the number of countries per year; the 2020 break-flagged year is shown as an open point (source data Figure4_trajectory_source.csv).

**Figure 5.** 2024 OCC_MOB_JRNY shares by subgroup. Panel A: NACE one-digit sectors (only sectors with at least 10 main-sample countries for both severity categories are shown; labels give n for D_GE4/FAT). Panel B: sex. Panel C: age group. Median and interquartile range. Source data: Figure5_source.csv.

---

## Supplementary material

- **Supplementary Table S1.** Country-level workstation composition, main samples, 2024 (D_GE4 and FAT): counts, reporting completeness, category shares, worst-case bounds and Wilson 95% intervals (Supplementary_Table_S1_2024_country_level.md).
- **Supplementary Table S2.** Country-level workstation composition, main samples, 2014 (D_GE4 and FAT): same layout as S1 (Supplementary_Table_S2_2014_country_level.md).
- **Supplementary Table S3.** 2024 OCC_MOB_JRNY shares (%) by NACE one-digit sector (all 22 categories), sex and age group (Supplementary_Table_S3_full_subgroups_2024.md).
- **Supplementary Table S4.** Data-quality thresholds, worst-case bounds, denominator rank agreement and the 2014 Polish fatal country-year (Supplementary_Table_S4_threshold_bounds.md).
- **Dated analysis plan (25 December 2026).** Prepared before the outcome analysis (Supplementary_Analysis_plan_20261225.md).

---

*Internal working draft v0.3. Numbers traceable to `阶段2-Eurostat工位类型/results_stage2.json`, `wrkstat_panel.csv` and `results_v02_addendum.json`; see Numbers_traceability.md, check_numbers_v03.py and 门禁核验_v0.3.md.*
