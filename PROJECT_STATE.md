# Project State — read first in every new session

**As of:** 2026-12-08  
**Decision:** **NO DATASET FREEZE**. UC Berkeley's Enron emails are a *methodology/academic fallback*, **not** the selected primary medical email/report dataset.  
**Academic deliverable:** one complete, clear, reproducible and graded Google Colab notebook.  
**Active task:** find and verify a single ethically usable dataset with medical laboratory/radiology reports **or emails conveying medical results**, while retaining a consistent observation unit.  
**Phase:** selection gate (Phase 1); **no model training**.

## What the user wants

The academic requirement comes from the 3-page `Project.pdf` (FIGL-3, Hasna NJAH, 2026/2027), which explicitly allows **a dataset of our choice**. The secondary DentalFlow context comes from the separate functional specification: inbound **laboratory and radiology result emails and attachments**; patient matching, multilingual content, and human review are a future application, **not part of the academic grading**.

User's **preferred dataset** (not imposed by professor):
- **Source/domain:** authentic lab reports **or** authentic radiology reports **or** authentic emails containing medical results (one qualifying family is enough); no fake "lab/radiology" labels inferred from unrelated corpora. **A radiology-only corpus is acceptable** if it has genuine *other* categories to predict; we must not pretend it supports lab-vs-radiology classification.
- **One unit per record:** either one medical document or one email, never a mixture of both as if equivalent.
- **Predictors where genuinely available:** report/email text, email subject/body, optional attachment metadata, language, length and other non-leaking metadata.
- **Truthful labels:** report/document family or email category; check source-level supervision, annotation agreement and class meaning.
- **Natural issues:** class imbalance, missing or empty fields, duplicate/near-duplicate records, numeric skew, noisy/redundant features.
- **Viable quantity:** enough *independent*, group-safe examples per class for defensible evaluation.
- **Privacy:** openly licensed/de-identified or explicitly authorized and usable under dataset access terms; never put raw private medical data in the public repo.

## Decision evidence — saved Colab run

**Primary observation source:** User's connected Drive Colab file, ID `1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj`, title **Copy of email_classification.ipynb**, modified **2026-12-08T01:04:51Z**. The actual saved notebook was read; **17 cells, 6 code cells, all six executed successfully**; GitHub has a newer **18-cell source notebook with a seventh *unexecuted* extension**. These are different copies and do **not** auto-sync.

Executed dataset: third-party Berkeley Enron ZIP mirror **5,597,727 bytes** with **1,702 .txt + 1,702 .cats**; exact publisher archive equivalence is not established. Observed **207 multi-genre IDs**, **111 extra exact normalized-content duplicates**, **66 missing subjects**, **51 emails tagged with an empty-message genre**, 0 missing .txt/.cats and 0 invalid annotation lines. Candidate single-substantive-genre rows before duplicate group handling: **1,456**, of which business **740** vs purely personal **30**. Word-count median **196**, mean **997.3**, max **35,263**. Detailed observed audit is [berkeley-enron-audit.md](research/berkeley-enron-audit.md).

**Fit verdict:** Enron has authentic **non-medical** email genres, not medical result emails or clinical report categories. It satisfies several *methodological* criteria and could earn an academic mark (the professor allows any dataset) but **FAILS the user's preferred clinical-source condition**. Therefore **NOT FROZEN AS PRIMARY**. Extended audit cell for Enron exists but should not consume execution effort unless the user decides to relax clinical-source preference or reactivates it as fallback. Nothing trained/deployed.

## Research experiments to preserve

1. Raw text vs cleaned text — identify whether justified signature/forward removal helps.
2. Count vectors vs TF-IDF — compare text representations.
3. All features vs selected features — assess selection accuracy/dimensionality.
4. Original class balance vs **training-fold-only** balancing — assess minority recall.
5. Simple vs regularized models — assess generalization, train/validation gap.

These are **hypotheses, not experimental findings**. Only run comparisons that make sense for the final dataset. Fit learned transforms, vocabulary, selectors, resampling and tuning **within training folds**; never let duplicate patients, documents or threads cross evaluation splits.

## Current dataset search (no invented matches)

- **Berkeley Enron:** authentic labeled emails; suitable academic fallback only. Clinical domain **does not match**.
- **MTSamples:** audited: substantial cross-specialty repeated transcriptions; specialty not a reliable lab-vs-radiology report label. Rejected as primary, documented in [mtsamples-audit.md](research/mtsamples-audit.md).
- **Meddies PII:** candidate synthetic medical documents, not authentic incoming emails; class/template frequencies still unverified. Cannot silently satisfy authentic-data preference.
- **MIMIC-IV-Note:** genuine de-identified radiology reports, but **credentialed/DUA-controlled**; its tables do not directly provide two report families lab-vs-radiology. Original source: https://physionet.org/content/mimic-iv-note/2.2/
- **MIMIC-IV-Ext Note Extract:** labeled clinical **passages/blocks**, not independent source reports/emails; controlled access. Source: https://physionet.org/content/mimic-iv-ext-note-extract/1.0/
- **No source has yet been verified** to supply a legally usable, non-confounded, sufficiently sized set of authentic lab report and radiology report examples under one consistent observation unit.

Prior medical lead inventory: [dataset-candidates.md](research/dataset-candidates.md) (historical, do not assume claims verified). **Do not construct an artificial "lab versus radiology versus other" dataset by mixing unrelated sources and then interpret domain differences as document-type learning.**

## Immediate continuation and gate

**Next action:** re-screen medical-first candidates for source-unit-label-access match, independently verify primary publisher's counts, label provenance and license/access, and where feasible do a **read-only class/dedup audit**. Compare candidates transparently against the user's requirements. If no medical dataset passes, preserve the choice between: (A) relaxed/authentic general-email academic fallback, or (B) controlled-access real medical data with appropriate credentialing; don't claim a dataset frozen without explicit evidence and user agreement on relaxing a key criterion.

**Dataset FREEZE requires:** exact immutable download/version/checksum + legitimate rights; consistent observation unit; grounded label map; enough independent per-class groups; documented duplicate and imbalance policy; split plan; stated clinical-domain coverage and gaps. Record **GO / CONDITIONAL / NO-GO** and update this state and [project.md](project.md).

**After freeze (only then):** keep the winning dataset audit, active notebook, project state, academic rubric, course skills, and implementation roadmap. Move/archive obsolete candidate research and historical debates so new sessions don't re-litigate them; preserve provenance without clutter. Adjust notebook title/label schema and only then implement full EDA, quality, features, two ML algorithms, balancing if needed, evaluation, overfitting and final Colab.

## How sessions and execution work

- **Canonical GitHub source:** [notebooks/email_classification.ipynb](notebooks/email_classification.ipynb). Filename stays unchanged and Git commit history versions changes. The source notebook has code + interpretations and generally cleared outputs.
- **Interactive saved Drive notebook:** `https://colab.research.google.com/drive/1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj` — saved **executed evidence** from before the latest Git commit. Saved outputs persist, but a Python runtime can reset and `/content` data is ephemeral.
- **No live Colab-kernel remote control:** use Drive to inspect *saved* copies only. Changes to GitHub do not automatically modify the working Drive Colab, and new saved Colab outputs do not automatically commit to GitHub.
- Small changes: send **exact new/replaced cell IDs** to paste into the same Drive Colab, execute only those and dependencies; large changes: hand over a merged notebook. Later add private Drive dataset/cache checkpoint so runtime resets do not force network download and preprocessing repeats.
- **Do not automatically rerun earlier cells** if their objects are still alive. Don't report new results from source code only.
- Maintain academic notebook as a coherent narrative with prose, figures, tables, justifications and reproducibility. No checkboxes.

## Read order for future agents

1. THIS `PROJECT_STATE.md`, then [project.md](project.md) (academic rubric/scope).
2. [AGENTS.md](AGENTS.md) and [.agents/skills/INDEX.md](.agents/skills/INDEX.md) to choose course-specific knowledge.
3. Active candidate audit and [implementation roadmap](research/email-classification-roadmap.md) **only if relevant**.
4. Original professor PDFs / DentalFlow cahier des charges when exact methods or domain constraints matter; never pretend they were committed publicly.
5. Inspect **current** GitHub `main` and, for runtime results, the **current saved Drive copy** before suggesting the next action. Use source-specific citations and don't conflate runtime with Git revisions.
