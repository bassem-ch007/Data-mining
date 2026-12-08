# Implementation Roadmap — Authentic Email-Purpose Data Mining

> **DATASET GATE UPDATE — 2026-12-08:** **NO DATASET FROZEN.** The initial Berkeley Enron Colab run succeeded (1,702 emails), but its corporate-email source **fails the user's preferred lab/radiology/medical-result source criterion**. Treat this email-purpose roadmap as a **methodology reference and academic fallback**, not an active commitment to train Enron. The next action is medical-first source verification, followed by a unit/label/access/independent-class-count gate. The experiment designs and grading stages below are **retained and must be adapted to the winning dataset**. See [current project state](../PROJECT_STATE.md).

**Date:** 2026-12-08  
**Status:** Phase 0 complete; Phase 1 initial audit **executed in Colab** using a third-party ZIP mirror (1,702 emails). Initial results recorded in [berkeley-enron-audit.md](berkeley-enron-audit.md); **extended audit and dataset-freeze gate remain pending**.  
**Academic research direction:** classify the **purpose / coarse genre of authentic email messages**.  
**Primary provisional dataset:** UC Berkeley Enron Email Analysis, an approximately 1,700-message human-annotated subset; final dataset and label mapping depend on Phase 1 audit.  
**Future transfer context only:** DentalFlow laboratory/radiology-result email triage; not an evaluation claim for the academic Enron classifier.

## Colab execution and Git versioning\n\n- Graded source notebook: [notebooks/email_classification.ipynb](../notebooks/email_classification.ipynb). Phase 1 acquisition/basic audit has been executed in Colab, and a new extension cell was committed for annotation-vote and duplicate-label analysis. Phases 2–7 are intentionally not yet implemented.\n- Run in Colab first, local fallback only for failures. Return the executed notebook and optionally an aggregate JSON, then revise the **same** notebook file.\n- Detailed [Colab ↔ GitHub ↔ ChatGPT workflow](colab-workflow.md), privacy controls and review process.\n- Git commits version the constant filename; do not commit raw Enron email archives or publish private correspondence.\n\n## Source authority and constraints

- `Project.pdf` (FIGL-3, 2026/2027) determines grading: context and data description **2**; quantitative/qualitative EDA **3**; data-quality treatment **3**; feature selection **3**; predictive task and at least two algorithms **1**; transformation/balancing if needed **2**; evaluation **1**; overfitting investigation/correction **2**; organized Colab **3**. Total **20 points**.
- Professor lecture PDFs and [linked course skills](../.agents/skills/INDEX.md) govern methods where covered. External methods must be distinguished from course content.
- Berkeley primary page: https://bebop.berkeley.edu/enron_email.html
- Berkeley original assignment and file conventions: https://courses.ischool.berkeley.edu/i290-2/f04/assignments/assignment4.html
- Original archive includes email `.txt` and `.cats` files organized in directories 1–8. Annotation rows use `n1,n2,n3`: taxonomy dimension, category code and assignment count. **Do not treat directories or a single assignment as indisputable ground truth.**
- Coarse-genre codes **1.1–1.6** describe substantive message genres (company business, purely personal, personal in professional context, logistics, employment, document editing); **1.7–1.8** are empty-message categories. Other annotation dimensions cover forwarded information, topics and tone, and should **not** be conflated with genre.
- Dataset is a non-random, business-leaning selection; each message was annotated by two people and the publisher does not guarantee consistency/general applicability. Test both single-label feasibility and possible overlaps. Source URLs are **not** license grants: determine acceptable use and handling before reproducing or publishing raw emails.
- The final academic artifact is a reproducible **Google Colab notebook**. Keep identifiable raw emails and unnecessary attachments out of this public repo. The current plan authorizes no model training or data publication.

## Prediction definition (provisional)

- **Observation / prediction unit:** one complete email message, not attachment or sender.
- **Target:** email coarse genre / purpose as annotated in the Berkeley dataset.
- **Initial class candidates:** 1.1 through 1.6. Never invent a `lab`, `radiology`, `supplier`, or `client` label from Enron data.
- **Key open decision:** do overlapping human labels justify a single-label subset with documented resolution/exclusion rules, or does the corpus support a better multi-label framing? Choose from the actual annotation audit, not convenience.
- **Inputs for later experiments:** subject/body text; optional non-identifying metadata only if verified. Remove label-derived paths, category filenames, and obviously leaked label indicators.
- **Future transfer** needs new, authorized, representative medical email data, new labels, appropriate retraining and external testing; it is **not** model deployment from Enron into DentalFlow.

## Work protocol — finish entire phase before advancing

For **each phase**: (a) inspect course/source support, (b) implement its complete reproducible analysis/code, (c) write plots/tables and explanations, (d) verify outputs and assumptions, (e) commit only the scoped changes, (f) re-read current remote `main` to confirm sync. Never change unrelated concurrent work. Do not start the next phase before completing and reporting the current phase's acceptance gate.

### Phase 0 — Project plan and GitHub sync (CURRENT)
**Goal:** freeze the academic direction and incremental work protocol, without freezing a dataset.

**Outputs:** updated `project.md`, this roadmap, documented historical dataset screening, consistent `AGENTS.md`.  
**Gate:** repository source of truth explicitly says Berkeley is provisional and first implementation is an audit, **not ML training**.

### Phase 1 — Original dataset acquisition, annotation audit and feasibility gate (NEXT)
**Goal:** establish an authentic, usable, reproducible labeled corpus and defensible prediction target.

**Complete work package:**
1. Confirm primary publisher, retrieve/archive the original files when accessible; otherwise trace a byte-identifiable mirror to the original. Record exact source URL, version/download date, SHA-256, usage restrictions, and size.
2. Parse the actual `.txt` headers/body and `.cats` codes without inferring labels from folder alone. Validate file pairing, unique message IDs and malformed records.
3. Build a read-only inventory of row counts, per-class annotation assignments, ambiguity/disagreement, 1.7/1.8 empty categories, missing text/subject/headers, language, text length and class prevalences.
4. Measure exact content duplicates, forwarded/thread repetitions, near duplicates, and potential source/author/topic confounding. Record whether enough independent groups exist for holdout and model comparison.
5. Define and **justify** label policy: inclusion/exclusion of 1.7/1.8, handling multiple assigned genres and vote counts, single-label vs multi-label target, and honest minority-class limits. Keep originals immutable.
6. Check lawful academic use, privacy and which raw examples/derived data may be distributed. Avoid putting raw personal correspondence in GitHub or a public Colab.
7. Decide **GO / REVISE TASK / FALLBACK** using evidence. Consider a genuine alternate authentic-email corpus only if this task is infeasible; preserve task-label integrity rather than inventing classes.
8. Specify a future group-/duplicate-safe split protocol and holdout policy **without training a model**.

**Outputs:** reproducible loading/audit code; dataset provenance and schema manifest; data dictionary; class/label-conflict/duplicate tables; feasibility report; explicit decision and split strategy. Proposed research document: `research/berkeley-enron-audit.md` (create only after real data inspection).

**Acceptance gate:** verified source and permissions; faithful label mapping; usable per-class sample/group counts; documented data-quality issues; viable leakage-resistant evaluation. No acceptance merely from approximate published totals.

### Phase 2 — Theoretical context, data understanding and EDA
**Goal:** satisfy context/data description + quantitative and qualitative understanding (2 + 3 points).

**Complete work package:** articulate task and feature meaning; descriptive statistics for categorical/numerical attributes; class frequencies, length/metadata distributions, missingness, outliers and skews; text and communication-pattern examples consistent with privacy; interpret all plots and hypotheses.

**Outputs:** Colab theory/data-dictionary/EDA sections, figures, descriptive tables, observation-to-hypothesis notes.

**Gate:** every important distribution/issue interpreted and linked to a subsequent decision; no data leakage or unqualified claims of representativeness.

### Phase 3 — Data-quality decisions and leakage-resistant experimental split
**Goal:** satisfy quality treatment (3 points) while preserving unbiased evaluation.

**Complete work package:** reserve an untouched holdout using Phase 1 group policy; resolve ambiguous/empty labels per frozen definition; investigate missing fields, duplicates, noise/boilerplate and meaningful length outliers; compare treatments without destroying minority signal; fit any learned statistics **only on training folds**. Define validation protocol.

**Outputs:** reproducible quality decisions with before/after diagnostic evidence; frozen split IDs and fold rules; decisions log.

**Gate:** no same-message or related-thread leakage across splits; test holdout untouched during development; treatments justified.

### Phase 4 — Feature transformation, extraction and selection
**Goal:** satisfy feature selection (3 points) and prepare appropriate model inputs.

**Complete work package:** word counts or TF-IDF (external NLP techniques, not directly specified by existing professor slides); derive only available non-leaking metadata; inspect sparsity, dimensions, redundancy and skew; compare justified univariate selection (e.g. chi-square / mutual information) and optional embedded/wrapper methods; feature extraction only if justified.

**Outputs:** reproducible transformation/selection pipelines fit within training folds, feature-statistics tables and documented comparisons.

**Gate:** no label/filename leakage; selection performed inside cross-validation; explain how and why selected features matter.

### Phase 5 — Predictive experiments and imbalance handling
**Goal:** task justification + at least two algorithms per chosen task (1 point), and suitable transformation/balancing if needed (2 points).

**Complete work package:** establish simple baseline; compare at least two feasible classical algorithms (candidate: Multinomial Naive Bayes, Logistic Regression; optional linear SVM); handle class imbalance only if data supports it and within training folds; control random seeds/parameters and computational costs.

**Outputs:** repeatable experiment matrix, training/validation results, clear decision rationale.

**Gate:** all chosen algorithms evaluated with equivalent splits; imbalance mitigation justified rather than added automatically.

### Phase 6 — Performance evaluation and overfitting study
**Goal:** model assessment (1 point) and detect/mitigate overfitting (2 points).

**Complete work package:** per-class precision/recall/F1, macro-F1, confusion matrix, baseline comparison; training vs validation gaps, regularization/complexity, learning curves and targeted error analysis; finalize configuration from validation, assess holdout once and document limitations.

**Outputs:** reproducible metrics/plots, overfitting evidence and correction, concise evidence-backed conclusion.

**Gate:** no test-based hyperparameter tuning, no unsupported claims about medical-domain performance.

### Phase 7 — Final Colab narrative, reproducibility and academic submission
**Goal:** notebook organization and presentation (3 points).

**Complete work package:** merge the methodological story into a readable Colab notebook with theory, rationale, code, figures, tables, experiment controls, references, limitations and future DentalFlow adaptation as a clearly separate perspective; verify fresh-run execution and data access instructions.

**Outputs:** final `.ipynb` and minimal README/reproduction notes as needed.

**Gate:** notebook runs in a fresh Colab environment when the dataset is legally accessible; all assignment requirements addressed explicitly; repo and deliverable synced.

## Current state

- **Done:** 9 course PDFs summarized in four skills; `Project.pdf` and DentalFlow requirements mapped; MTSamples quality audit completed and original direct medical document classification dataset rejected.
- **Chosen direction:** authentic email-purpose classification, with UC Berkeley Enron **as candidate**, rather than forcing clinical document categories onto nonmatching corpora.
- **Not yet done:** Berkeley archive audit, final label choice, dataset freeze, split, EDA for selected dataset, fitted preprocessing, training, evaluation, Colab submission.
- **Immediate next action:** reopen the updated [Phase 1 notebook](../notebooks/email_classification.ipynb), run the **new extension cell**, and return the saved executed notebook; use [observed audit](berkeley-enron-audit.md) to decide GO/REVISE/FALLBACK before Phase 2.
