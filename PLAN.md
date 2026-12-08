# Project plan — stable phase contract

**Scope:** Berkeley annotated Enron emails; **Option B**, classification by message purpose. Dataset source selected, exact five-class cohort and split under validation. **Phase numbers/headings and their order in the master notebook stay stable** throughout the project.

The professor's scoring and requirements live only in [project.md](project.md). For current progress use [CURRENT_STEP.md](CURRENT_STEP.md). **Do not store iteration status or a chat transcript in this plan or the graded notebook.**

| Phase | Notebook chapter | Required deliverable and completion gate | Knowledge sources |
| --- | --- | --- | --- |
| **1. Dataset and label integrity** | **2. Dataset acquisition and validation** | Source/provenance; one-email unit; real `.txt/.cats` labels; annotation ambiguity, empty categories, duplicate/conflicting text groups; defensible five-class cohort and split constraints; archive SHA | `dm-foundations`, `dm-eda`, `dm-quality` |
| **2. Data understanding / EDA** | **3. Exploratory data analysis** | Data dictionary and feature types, qualitative frequencies, quantitative statistics (mean/median/mode, variance/std, quartiles/IQR), distribution and class plots, missingness, skew/outliers and interpreted findings | `dm-eda`, `dm-foundations` |
| **3. Quality and leakage-safe preparation** | **4. Data quality and preprocessing** | Justified handling of empty/missing/duplicate/text noise/length issues, before/after evidence; train/validation/holdout grouping with no duplicate leakage; preserve rare-class signal | `dm-quality`, `dm-eda` |
| **4. Transformation and selection** | **5. Feature engineering and selection** | Valid predictors; Count vs TF-IDF; optional numeric/categorical features; feature-selection procedures with explicit reasoning, leakage-safe fit inside training folds | `dm-features`, `dm-quality` and identified external NLP references |
| **5. Predictive methods and balance** | **6. Predictive modeling** | At least two algorithms for email classification; comparable baselines; class imbalance treatment where justified; reproducible hyperparameters/CV | Course context, appropriate model references |
| **6. Evaluation and overfitting** | **7. Performance and generalization** | Accuracy with macro/per-class F1, confusion matrices, train/validation gaps, regularization/complexity, one untouched holdout and honest error analysis | Course context, appropriate evaluation references |
| **7. Final academic presentation** | **8. Discussion and reproducibility** | Conclusions supported by measured evidence; limitations, replicable environment/seed, coherent notebook narration, tables, plots, academic references | `Project.pdf` + relevant skills |

**Introduction/chapter 1** defines the problem and feature meaning. It stays at the front and is not renamed as another implementation phase.

## Planned experiment matrix (not observed results)

1. **Raw vs cleaned text:** Does justified signature/forward/boilerplate removal help?
2. **Count vs TF-IDF:** Which representation separates message purposes better?
3. **All vs selected features:** Can selection reduce dimensionality without sacrificing generalization?
4. **Without vs with training-only imbalance treatment:** How does minority-class recall change?
5. **Simple vs regularized configurations:** Which generalizes better to unseen messages?

Only implement an experiment when the final cohort actually supports it. Keep preprocessing and selection inside training folds. Use the **same split and metric definitions** for comparable models.

## Definition of done for any phase

A phase is complete when its source is committed to the **same** `notebooks/email_classification.ipynb`, the user has copied and executed changed cells in their Drive notebook, actual outputs have been inspected, and the conclusions are defensible. A source-only commit is **not evidence of an executed experiment**.

**Scope control:** implement the complete current phase before moving ahead. No wholesale notebook rewrite, renaming of major sections, or unsolicited side work. Proposed extra experiments belong in [FUTURE_IDEAS.md](FUTURE_IDEAS.md) and are **not** binding.
