---
name: dm-quality
description: Use when EDA exposes missing/incorrect values, unusual observations, noisy numerical signals, duplicates or semantic redundancy. Select justified repairs without leakage or automatic deletion.
---

# Skill: Data Quality Diagnosis and Remediation

**Goal:** Link the reason for a quality concern to a minimally destructive correction. The course presents missingness, outliers, smoothing and redundancy as parts of data cleaning.

## Direct source map
- [`5 Missing values imputation(1).pdf`](../../../course/5%20Missing%20values%20imputation(1).pdf) (22 pages, course slides 104–125): cleaning overview **pp.1–3**; structural/MCAR/MAR/MNAR **pp.4–12**; Adult-data worked imputation **pp.13–22**.
- [`6 outliers handling(1).pdf`](../../../course/6%20outliers%20handling(1).pdf) (11 pages, slides 126–136): outlier definitions and methods **pp.2–4**; Adult-data decisions and before/after plots **pp.5–11**.
- [`7 data smoothing(1).pdf`](../../../course/7%20data%20smoothing(1).pdf) (14 pages, slides 137–150): noise diagnosis **pp.2–7**; bin, kernel, locally weighted regression **pp.8–14**.
- [`8 handling redundancy(1).pdf`](../../../course/8%20handling%20redundancy(1).pdf) (11 pages, slides 151–161): duplicated rows and distortion **pp.2–3**; semantic redundancy **p.4**; chi-square dependence **pp.5–10**; numeric correlation/Pearson **p.11**. This PDF is ALSO an authoritative input to [feature engineering](../dm-features/SKILL.md).
- Parent course EDA: [`3 Exploratory data analysis(1).pdf`](../../../course/3%20Exploratory%20data%20analysis(1).pdf) **pp.13–16** and [`4 data understanding(1).pdf`](../../../course/4%20data%20understanding(1).pdf) **pp.29–43**.

## Decision pathway

### Missing values (05)
- Course distinguishes **structurally missing**, **MCAR**, **MAR**, **MNAR** (05 pp.4–12).
- Structural absence means not applicable; a missing value can itself be information. Do not fill with mean indiscriminately.
- Under MCAR (as presented in the course), compare mean for symmetric numerical and median for skewed numerical fields; for categorical, mode or frequency-based sampling (05 pp.7–9).
- For MAR, course discusses regression/classification/KNN guided by related attributes (05 pp.10–11).
- For MNAR, missingness can be meaningful; preserve it via an informative category/indicator where justified (05 p.12). The course's examples are instructional: do **not** claim an observational dataset is conclusively MCAR/MAR/MNAR from simple histograms alone.
- Always fit imputation statistics within **training folds**, using deterministic random seeds where applicable.

### Outliers (06)
- First check for impossible values vs meaningful rare cases. Course candidates: robust covariance, one-class SVM, isolation forest, LOF; simpler decisions: keep, trim, quantile cap/floor, replace with median/mean or KNN (06 pp.3–4).
- The Adult example chooses **different treatments by attribute**, not one global rule (06 pp.5–11).
- Removing a rare minority-class example may distort the label distribution. Compare impact rather than aiming for a perfectly clean-looking plot.
- Outlier detection/capping parameters are estimated **on training data only**.

### Noise and smoothing (07)
- Course: visual plots and statistical tests such as Z-score, modified Z/MAD, Mahalanobis and Cook's distance are candidates for identifying unusual numerical behavior (07 pp.2–7).
- Methods taught: **bin means/medians/boundaries**, **kernel smoothing**, **local weighted regression** (07 pp.9–14).
- Applicability: measured noisy numerical curves/attributes; **not** default preprocessing of OCR text, TF-IDF columns or small sparse text datasets.
- Noise ≠ rare signal. Do not smooth away the anomalous cases we need to detect.
- Some formula renderings in slides deserve verification against their diagrams/reference mathematics before direct implementation; record discrepancies rather than copying blindly.

### Redundancy (08)
- Distinguish exact/near duplicate **observations** from redundant **features**.
- Course shows duplicate rows can bias class proportions and reduce generalization (08 pp.2–3).
- Semantic redundancy occurs when features encode nearly the same information (08 p.4).
- The course uses chi-square tests for associations of categorical attributes (08 pp.5–10) and Pearson correlation for continuous numeric variables (08 p.11).
- **Association is not automatically redundancy or proof a feature should be dropped**; inspect semantics and compare validation performance; connect to [feature engineering](../dm-features/SKILL.md).

## Apply-to-project protocol
For each detected issue create a small decision note: `feature / issue / evidence / candidate handling / risk of information loss / training-only fitting / validation criterion`. Prefer a control (unchanged) and a justified transformation, not an entire battery of arbitrary methods.

DentalFlow-specific cautions: repeated forwarded emails, duplicate attachments, changed laboratory templates and multipart reports can create near-duplicates with different meanings. Do not delete medical records, alter patient findings or normalize clinical measurement values in an academic experiment. Only work with legitimate public/de-identified datasets.

## Connections and overlap
- [EDA](../dm-eda/SKILL.md) — **3/3**: diagnosing quality is inseparable from EDA.
- [Feature engineering](../dm-features/SKILL.md) — **3/3 for redundancy**, **1/3 for missing/outlier/noise**: link because redundant features affect selection and encoding.
- [Foundations](../dm-foundations/SKILL.md) — **1/3**: preprocessing in KDD.
- [Index](../INDEX.md).

## Present-course limitations
These files do **not** teach class resampling/SMOTE or predictive validation metrics in detail. Keep those in a pending-source section and distinguish later research from the professor's methods.
