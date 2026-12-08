# Data Mining Course Skills — Navigation and Collision Map

> Source digest v1 · 2026-12-08 · Source of truth remains the **original professor PDFs** and the academic `Project.pdf`. These are **original source-grounded skill notes**, not substitutes for the full lectures. For any formula, exact slide detail, or conflict, reopen the specified PDF page. Never confuse course material with our own engineering advice.
>
> **Project-status information is intentionally not maintained in this course knowledge index.** Read [CURRENT_STEP.md](../../CURRENT_STEP.md) for active progress and [AGENTS.md](../../AGENTS.md) for the session workflow. Course content below remains source-grounded.

## Skill router — open only what is needed

| You need to ... | Read this skill | Primary PDFs |
| --- | --- | --- |
| Define problem, identify KDD/CRISP-DM stages, classify descriptive/predictive requirements | [dm-foundations](./dm-foundations/SKILL.md) | 01, 02 |
| Inspect a dataset, explain distributions, class skew, statistical summaries, data types, visualizations | [dm-eda](./dm-eda/SKILL.md) | 03, 04 |
| Diagnose/justify missingness, outliers, noise, duplicates, smoothing or correction | [dm-quality](./dm-quality/SKILL.md) | 05, 06, 07, 08 |
| Encode/scale features, inspect redundant attributes, discuss dimensionality, avoid feature leakage | [dm-features](./dm-features/SKILL.md) | 08, 09 |

The **same PDF can support multiple skills** when its concepts are inseparable from two steps: PDF 08 participates in quality cleaning and feature redundancy/selection.

## Collision / shared-knowledge scores

Interpret this as **editorial overlap (0 = independent, 1 = conceptual bridge, 2 = shared concepts/decision inputs, 3 = directly shared workflow)**, **not** statistical similarity from an embedding model.

|  | Foundations | EDA | Quality | Features |
| --- | ---: | ---: | ---: | ---: |
| Foundations | — | **2** | **1** | **1** |
| EDA | **2** | — | **3** | **2** |
| Quality | **1** | **3** | — | **3** |
| Features | **1** | **2** | **3** | — |

**High-overlap routing:**
- **EDA ↔ Quality (3):** descriptions and distributions diagnose issues; treatment must depend on diagnosis.
- **Quality ↔ Features (3):** duplicate-row removal is cleaning, but categorical/numeric redundant columns also inform selection. **PDF 08 must be read from both lenses.**
- **Foundations ↔ EDA (2):** row/feature/label and data type concepts cross Chapter 1/2.
- **EDA ↔ Features (2):** skew, cardinality and scale determine representation choices.

**Do not multiply techniques by overlap**: each method has a primary owner; cross-references connect skills without duplicating explanations.

## Original source register (PDF page numbers are 1-based)

| ID | Exact uploaded title | PDF pages | Primary skill | Shared use |
| --- | --- | ---: | --- | --- |
| 01 | [`01 Course overview(1).pdf`](../../course/01%20Course%20overview(1).pdf) | 5 | Foundations | high-level academic outline |
| 02 | [`02 Introductory chapter(1).pdf`](../../course/02%20Introductory%20chapter(1).pdf) | 38 | Foundations | EDA data types, workflow |
| 03 | [`3 Exploratory data analysis(1).pdf`](../../course/3%20Exploratory%20data%20analysis(1).pdf) | 17 | EDA | Foundations definitions, Quality diagnosis |
| 04 | [`4 data understanding(1).pdf`](../../course/4%20data%20understanding(1).pdf) | 43 | EDA | Quality: skew/outlier detection, Features: scaling signals |
| 05 | [`5 Missing values imputation(1).pdf`](../../course/5%20Missing%20values%20imputation(1).pdf) | 22 | Quality | EDA: missingness taxonomy |
| 06 | [`6 outliers handling(1).pdf`](../../course/6%20outliers%20handling(1).pdf) | 11 | Quality | EDA: unusual data |
| 07 | [`7 data smoothing(1).pdf`](../../course/7%20data%20smoothing(1).pdf) | 14 | Quality | EDA: noisy feature diagnosis |
| 08 | [`8 handling redundancy(1).pdf`](../../course/8%20handling%20redundancy(1).pdf) | 11 | Quality **and** Features | exact/semantic redundancy, chi-square, Pearson |
| 09 | [`9 features encoding and dimension reduction(1).pdf`](../../course/9%20features%20encoding%20and%20dimension%20reduction(1).pdf) | 22 | Features | EDA type/scale interpretation |

**Total:** 9 PDFs, 183 PDF pages. Printed *lecture slide numbers* can differ from PDF page indices. Each skill specifies PDF page and, when useful, printed slide number.

**Repository originals:** All nine PDF files are committed byte-for-byte in [`course/`](../../course), using their exact original filenames. The authoritative graded assignment is [`course/Project.pdf`](../../course/Project.pdf). The original slides are primary evidence; the skill summaries are navigation aids. These lecture PDFs are publicly visible in this GitHub repository, so repository visibility and redistribution permissions should be reviewed by its owner.

## Academic / business context

- [Fixed academic requirements](../../project.md) and [original assignment](../../course/Project.pdf) determine the grading. [Current checkpoint](../../CURRENT_STEP.md) determines progress.
- DentalFlow initial scope: **laboratory-analysis and radiology-result emails**, not generic supplier invoices/quotations. Scope source: `Cahier_des_charges_Module_Indexation_Emails_DentalFlow (1).docx` section 3.
- The assignment expects a **Colab notebook**, feature selection, predictive algorithms and evaluation. The selected Enron dataset is in Phase 1 cohort validation; model training starts in a later phase only after evaluation split decisions.
- Course gap after these nine PDFs: detailed **class balancing**, **predictive algorithm comparisons**, **cross-validation and metric selection**, **overfitting treatments**, and complete feature-selection/extraction algorithms are not yet documented. Record them as pending further course PDFs, or later independent research that is clearly labeled as such.
- The PDF named [`9 features encoding and dimension reduction(1).pdf`](../../course/9%20features%20encoding%20and%20dimension%20reduction(1).pdf) **does not yet contain full dimension-reduction methods**. It ends on dimensionality challenges.
- Some course equations may contain slide-notation inconsistencies; compare the authoritative slide image and verified implementation reference before applying them. Keep course claims and corrections separate.

## How to consume future professor PDFs

1. Read each PDF individually, page by page; inspect diagrams/tables in ambiguous pages.
2. Extract exact concepts and page references **before** summarizing; do not infer a method based only on the PDF title.
3. Classify each concept by **purpose and data type**, compare collision/overlap with existing skills, and either enrich a skill or create a new one if it solves a genuinely different methodological step.
4. Record in the skill: purpose, covered concepts, **when / when not**, source/page, data-type compatibility, pros/cons, pitfalls, links and DentalFlow applicability.
5. Update this router and collision matrix after any merge/split. Avoid nine almost-identical skills for nine PDFs.
6. Keep decisions and dataset research separate from stable course facts. Add a new skill only when it has useful trigger conditions.
7. Search/open only the most relevant skill first; consult another on high overlap; then inspect original PDFs; use web when current or external facts are actually needed.

## Academic workflow boundary

The **dataset source is selected**; the five-class cohort and leakage-safe split still require validation. Follow [PLAN.md](../../PLAN.md) and [CURRENT_STEP.md](../../CURRENT_STEP.md). Skills provide learning context; they do not replace the observed evidence, give permission to leak data, or justify out-of-phase model fitting.
