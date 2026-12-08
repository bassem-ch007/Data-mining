# AGENTS.md — Data Mining project instructions for every session

## Read this context BEFORE proposing work

1. [PROJECT_STATE.md](PROJECT_STATE.md) — **authoritative live status, dataset decision gate, current Drive evidence and immediate next step**. Read afresh every session.
2. [project.md](project.md) — academic rubric, preferred data structure, planned experiments.
3. [.agents/skills/INDEX.md](.agents/skills/INDEX.md) — professor-lecture knowledge router; read only relevant `SKILL.md`.
4. Relevant [dataset audit](research/berkeley-enron-audit.md), [roadmap](research/email-classification-roadmap.md) and [Colab handoff](research/colab-workflow.md) when needed. Historical [candidate research](research/dataset-candidates.md) is **not** a final decision.

## Non-negotiable project state (2026-12-08)

**NO DATASET FROZEN.** Enron (1,702 authentic **nonmedical** corporate emails, annotated genres) is academically plausible but **fails user's preferred clinical-data source**. It remains a fallback; don't silently treat Enron as a lab/radiology dataset. The first Colab six-cell audit succeeded, but the newest GitHub notebook has a seventh *unexecuted* extended-audit cell. **No model fitting/training/deployment** has occurred.

Professor's `Project.pdf` allows **dataset of choice**, so distinguish academic feasibility from preferred DentalFlow-relevant domain. DentalFlow concerns incoming real **laboratory and radiology** exam result emails/attachments, not supplier invoice routing.

## Decisions and dataset safety

- One prediction unit per row: email OR medical document, **never mix units**. Keep labels grounded in real annotation; no invented clinical labels or unvalidated merging of separate-source class corpora.
- No private clinical/patient data or raw original emails in public GitHub. Verify privacy, access terms, class counts, duplicate groups and provenance before freeze.
- For controlled MIMIC data, observe credentialing/DUA; never upload/share restricted clinical records into this repository or a public notebook.
- Do not confuse an email corpus with radiology report passages or other non-email medical note samples.
- User prefers authentic medical lab reports **OR** radiology reports **OR** emails with result data. **One authentic family may suffice** if it supports meaningful genuine categories; do not invent a lab-vs-radiology task when only radiology exists. If no source is suitable, make the tradeoff explicit.
- Perform fitted preprocessing, vectorizer/selection, balancing and tuning **inside training folds** after split is frozen. Don't leak duplicate group members across train/test.

## Notebook and collaboration

- Canonical GitHub source (one filename): `notebooks/email_classification.ipynb`; Git commits provide version history; no `_v2`, `_final` copies.
- Saved **executed** Colab Drive copy: `https://colab.research.google.com/drive/1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj`. It may lag GitHub and its saved outputs do not imply kernel access.
- Read **actual saved output** for user results via Drive (or uploaded executed notebook); do not infer outcomes from GitHub source.
- For small changes, send exact cell IDs with **INSERT / REPLACE / REMOVE** and their dependencies; run only changed cells where runtime persists. For large revisions provide a compatible merged notebook. Improve privacy-safe Drive checkpoints when ready.
- Notebook must be fully graded: precise methods, readable English/French as agreed, empirical tables, plots, interpretations, limitations, and reproducible Colab setup.
- User preference: **no checkboxes**; preserve artifact filenames/output paths; avoid unnecessary questions and repetitive reruns.

## Files and maintenance

- `PROJECT_STATE.md` is the single first entrypoint; update at each **important decision** or phase result.
- `project.md` is the concise academic scope and rubric; `research/email-classification-roadmap.md` holds detailed future work.
- `research/berkeley-enron-audit.md` contains verified **earlier fallback dataset** observations, not proof that a medical dataset has been selected.
- `research/dataset-candidates.md` preserves prior research; when a dataset is FROZEN, archive/reduce superseded candidate noise and update broken links.
- Course skills remain source-based and may be edited only to reflect added actual course knowledge; never attribute external NLP methods to a professor slide without proof.
- Re-fetch latest GitHub `main` and relevant Drive copy before writing; update only scoped files, no force pushes or unwanted parallel changes.
