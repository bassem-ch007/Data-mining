---
name: dm-eda
description: Use to understand a selected dataset quantitatively and qualitatively before changing it; diagnose class frequencies, skew, data types, distribution, missingness, duplicate records, and outliers with correctly interpreted plots.
---

# Skill: Dataset Understanding and Exploratory Data Analysis

**Goal:** Produce evidence and hypotheses that justify subsequent cleaning and feature decisions. EDA is a **diagnosis phase**, not permission to manipulate the whole dataset using learned preprocessing.

## Course coverage
- [`3 Exploratory data analysis(1).pdf`](../../../course/3%20Exploratory%20data%20analysis(1).pdf) (17 pages): EDA goals **pp.2–3 (slides 45–46)**; instances/features/labels **pp.4–6 (47–49)**; data layouts **pp.7–8 (50–51)**; nominal/ordinal/continuous/discrete/binary **pp.9–12 (52–55)**; quality dimensions **pp.13–15 (56–58)**; preprocessing concept **pp.16–17 (59–60)**.
- [`4 data understanding(1).pdf`](../../../course/4%20data%20understanding(1).pdf) (43 pages): qualitative frequencies/count vs pie **pp.1–15 (slides 61–75)**; numerical center (mode, median, mean) **pp.16–28 (76–88)**; outliers **pp.29–30 (89–90)**; dispersion range/IQR/variance/std **pp.31–43 (91–103)**.
- Closely related: [`5 Missing values imputation(1).pdf`](../../../course/5%20Missing%20values%20imputation(1).pdf) **pp.4–12 (slides 107–115)** provides missingness types; [`6 outliers handling(1).pdf`](../../../course/6%20outliers%20handling(1).pdf) **pp.2–4 (slides 127–129)** explains actions after detection.

## Course-grounded operational sequence
1. **Describe the data unit and schema:** sample count, features, label definition, row identity, data type, units, language, source, time.
2. **Qualitative profile:** counts, unique values, proportions, rare categories, invalid placeholders (e.g. `?`), class imbalance; prefer count plots when category comparisons matter. Course: 4 pp.3–14.
3. **Quantitative profile:** min/max, mean, median, mode, range, quartiles/IQR, variance, standard deviation, histograms and boxplots. Course: 4 pp.16–43.
4. **Skewness:** compare mean/median/mode and histogram or quantile plots. A large mean–median difference is **clue**, not proof or enough to mandate transformation.
5. **Outliers:** locate candidates with boxplot/IQR and domain checks. A rare extreme observation is not automatically corrupted. See [quality skill](../dm-quality/SKILL.md).
6. **Duplicates and leakage:** count exact/near duplicates; check whether different rows belong to same email, document template, sender or patient before splitting; distinguish legitimate repeats from accidental duplicates.
7. **Interpret each plot:** write observation → plausible cause → verification needed → only then proposed action.

## DentalFlow examples for later dataset inspection
- If **email-level** data: counts by lab/radiology/acknowledgment/out-of-scope; sender/folder language and attachment presence; message length distributions; multi-attachment cases.
- If **document-level** data: report family, OCR text completeness, source/template grouping, language/script, document length, repeated boilerplate. These are **candidate fields** only; confirm availability.
- A report without text may be an image whose proper handling relies on its email metadata; do not label it invalid just because its OCR output is empty.
- Medical terminology and patient names are sensitive; de-identify only with authorization and do not commit original records publicly.

## Outputs expected before moving on
- Data dictionary and label map.
- Counts and percentages **per class**, including smallest class.
- Categorical frequency plots and numerical summary tables.
- Documented distributions/skew, candidate outliers, missingness and duplicate profile.
- Evidence-based hypotheses and recorded limitations (source, templates, language mix, quality).
- Identification of groups that must not be split across train and test.

## Split / leakage caution (engineering protocol, **not** claimed as a specific professor slide)
A raw, non-adaptive dataset overview can precede partitioning to understand its schema and risks. **All fitted transformations**, learned vocabulary/feature selection, outlier thresholds chosen from outcomes, resampling and tuning must operate on training data/folds; test remains untouched until final evaluation. Avoid repeatedly using test summaries to optimize preprocessing.

## Cross-skill connections
- [Foundations](../dm-foundations/SKILL.md) — **2/3**: label/instance definitions.
- [Data quality](../dm-quality/SKILL.md) — **3/3**: every cleaning technique must follow these diagnostics.
- [Feature engineering](../dm-features/SKILL.md) — **2/3**: skew/correlation/sparsity determine transformations.
- [Index](../INDEX.md).
