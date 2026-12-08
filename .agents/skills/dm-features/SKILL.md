---
name: dm-features
description: Use when converting heterogeneous features into model-ready representations, encoding categories, treating feature-scale differences, selecting redundant features, or deciding whether dimension reduction is justified.
---

# Skill: Feature Transformation, Redundancy and Dimensionality

**Purpose:** Choose and justify a feature representation that preserves useful information and supports a later predictive model; don't transform data simply to apply a technique.

## Sources and boundaries
- [`9 features encoding and dimension reduction(1).pdf`](../../../course/9%20features%20encoding%20and%20dimension%20reduction(1).pdf) (22 PDF pages; course slides 162–183):
  - descriptive context and transformation/selection/extraction map **pp.2–5 (163–166)**
  - nominal/dummy/special-category/statistic/ordinal encoding **pp.6–15 (167–176)**
  - scaling and distribution transformation **pp.16–19 (177–180)**
  - dimensionality and challenges **pp.20–22 (181–183)**.
- [`8 handling redundancy(1).pdf`](../../../course/8%20handling%20redundancy(1).pdf) (11 pages): duplicated examples **pp.2–3**, feature-level semantic redundancy **p.4**, chi-square association **pp.5–10**, Pearson correlation **p.11**.
- Supporting dataset taxonomy: [`3 Exploratory data analysis(1).pdf`](../../../course/3%20Exploratory%20data%20analysis(1).pdf) **pp.9–12** and [`4 data understanding(1).pdf`](../../../course/4%20data%20understanding(1).pdf) **pp.1–2, 16–43**.
- **Content limitation:** Despite filename/title, the provided `9` PDF ends at dimensionality *challenges*; it does **not** teach full PCA, LDA, wrapper/embedded selector algorithms, or detailed selection procedures. Do not misattribute these to it.

## Course-grounded concepts
- Feature engineering includes **feature transformation**, **feature selection** (retain original subset) and **feature extraction** (construct new representation) (09 p.4). They are distinct.
- **One-hot encoding** makes one binary indicator per categorical value; **dummy encoding** uses N−1 indicators (09 pp.7–8).
- One-hot/dummy can expand width and introduce sparsity/collinearity in high-cardinality data; discuss applicability, memory burden and redundant encodings (09 pp.9–11).
- Course options: mark/merge special or rare categories (09 pp.12–13), statistical mappings (09 p.14), encode ordinal values by meaningful order (09 p.15).
- Scaling is important for distance-based models and affects coefficient-based/gradient-based models (09 pp.16–18); lecture compares Min-Max, Standard and Robust scalers.
- Normality/transformation discussion includes Q-Q plots (09 p.19), but don't assert all models require normally distributed predictors.
- Dimensionality means number of attributes; very high dimensions can harm interpretability and resource use (09 pp.20–22).
- For redundancy, chi-square analyzes association between categorical variables; Pearson measures **linear** association between numeric ones (08 pp.5–11). Neither automatically proves interchangeability.

## Project decision flow
1. Inventory raw features and types: text vs numerical metadata vs categorical language/source vs date, with availability at inference time.
2. Separate label and identifiers from genuine predictive inputs; audit source/template leakage.
3. Pick representation based on data: categorical → one-hot/dummy or appropriate ordinal mapping; numeric → optional scaling based on model; text → propose TF-IDF/counts **as later external-method research**, not as covered by these PDFs.
4. Measure resulting dimensions, sparsity, cardinality and numerical skew.
5. Test feature redundancy without assuming correlation means deletion.
6. For selection/extraction algorithms not covered in current sources, mark `PENDING: predictive/dimension-reduction lecture or external reference`.
7. Fit encoders, scalers and any learned selectors **inside training folds**; never fit on holdout.
8. Compare an untouched baseline against feature-engineered candidates with identical evaluation protocol (later work).

## Important source-reproduction caveat
A formula/range displayed on `9 features...`, PDF p.18 (slide 179), is inconsistent with standard descriptions of StandardScaler (the printed denominator/range). **Do not reproduce the slide formula uncritically as correct code.** Preserve the professor's slide as provenance and explicitly verify operational formulas against official implementation documentation **when implementation begins**.

## DentalFlow connection
- Candidate feature groups, only if data supports them: OCR text, attachment count, file type, message length, language/script, origin metadata, detected report terms.
- Do not use real patient names/IDs, emails or center names as a shortcut that produces high scores but fails on unseen hospitals/centers; test grouped holdouts when possible.
- Static feature representations may later feed a tiny routing classifier; this is **not** authorization to train/deploy one now.

## Related skills
- [EDA](../dm-eda/SKILL.md) — **2/3**: numerical scale/skew and categorical types guide representation.
- [Data quality](../dm-quality/SKILL.md) — **3/3 for the redundancy PDF**, otherwise **1/3**: clean before engineering and keep cross-links for correlation.
- [Foundations](../dm-foundations/SKILL.md) — **1/3**: KDD transformation.
- [Index](../INDEX.md).
