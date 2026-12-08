# AGENTS.md — Data Mining project instructions for every session

## Read this context BEFORE proposing work

1. [PROJECT_STATE.md](PROJECT_STATE.md) — **authoritative live status, dataset decision gate, current Drive evidence and immediate next step**. Read afresh every session.
2. [project.md](project.md) — academic rubric, preferred data structure, planned experiments.
3. [.agents/skills/INDEX.md](.agents/skills/INDEX.md) — professor-lecture knowledge router; read only relevant `SKILL.md`.
4. Relevant [dataset audit](research/berkeley-enron-audit.md), [roadmap](research/email-classification-roadmap.md) and [Colab handoff](research/colab-workflow.md) when needed. Historical [candidate research](research/dataset-candidates.md) is **not** a final decision.

## Non-negotiable project state (2026-12-08)

**DATASET CHOICE FROZEN: UC Berkeley annotated Enron (Option B: authentic email-purpose prediction)** for the professor's academic project. It is **not medical data** and makes no lab/radiology transfer claim. The six-class diagnostic has been executed in the Drive Colab. The final **five-class modeling cohort** and split are pending new **P1.7** (and optional **P1.8** private cache) GitHub cells. **No fitting/training/deployment** has occurred.

Professor's `Project.pdf` allows **dataset of choice**, so distinguish academic feasibility from preferred DentalFlow-relevant domain. DentalFlow concerns incoming real **laboratory and radiology** exam result emails/attachments, not supplier invoice routing.

## Decisions and dataset safety

- One prediction unit per row: email OR medical document, **never mix units**. Keep labels grounded in real annotation; no invented clinical labels or unvalidated merging of separate-source class corpora.
- No private clinical/patient data or raw original emails in public GitHub. Verify privacy, access terms, class counts, duplicate groups and provenance before freeze.
- For controlled MIMIC data, observe credentialing/DUA; never upload/share restricted clinical records into this repository or a public notebook.
- Do not confuse an email corpus with radiology report passages or other non-email medical note samples.
- User **accepted Enron despite the medical-domain mismatch** to meet the academic data-mining task; no new dataset search unless explicitly requested. DentalFlow is future motivation only.
- Perform fitted preprocessing, vectorizer/selection, balancing and tuning **inside training folds** after split is frozen. Don't leak duplicate group members across train/test.

## Notebook and collaboration

- **Authorized per phase:** update and commit the same canonical GitHub notebook `notebooks/email_classification.ipynb` (no new approval needed). **Do not rewrite unrelated Git files every iteration**; update state/rules only at milestones. Git commits version history; no `_v2`, `_final` copies.
- Saved **executed** Colab Drive copy: `https://colab.research.google.com/drive/1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj`. It may lag GitHub and its saved outputs do not imply kernel access.
- Read **actual saved output** for user results via Drive (or uploaded executed notebook); do not infer outcomes from GitHub source.
- For small changes, send exact cell IDs with **INSERT / REPLACE / REMOVE** and their dependencies; run only changed cells where runtime persists. For large revisions provide a compatible merged notebook. Improve privacy-safe Drive checkpoints when ready.
- Notebook must be fully graded: precise methods, readable English/French as agreed, empirical tables, plots, interpretations, limitations, and reproducible Colab setup.
- User preference: **no checkboxes**; preserve artifact filenames/output paths; avoid unnecessary questions and repetitive reruns.

## Files and maintenance

- `PROJECT_STATE.md` is the single first entrypoint; update at each **important decision** or phase result.
- `project.md` is the concise academic scope and rubric; `research/email-classification-roadmap.md` holds detailed future work.
- `research/berkeley-enron-audit.md` contains the real audit observations; its earlier *no-freeze* opinion was superseded by user's **academic Enron selection**. Cohort/split verification remains open.
- `research/dataset-candidates.md` preserves older medical-first research **historically**. Do not treat it as the active plan or repeat the old debate.
- Course skills remain source-based and may be edited only to reflect added actual course knowledge; never attribute external NLP methods to a professor slide without proof.
- Re-fetch latest GitHub `main` and relevant Drive copy before writing; update only scoped files, no force pushes or unwanted parallel changes.
