# Session entrypoint — Data Mining

> **Instruction for every new session:** Read this file first, then exactly the files below in order. Do **not** infer the current task from legacy discussion or reopen prior dataset decisions.

## Minimal reading path

1. **[project.md](project.md)** — *fixed professor's rules + accepted academic scope*. Never rewrite the scoring or add unsupported requirements.
2. **[PLAN.md](PLAN.md)** — *stable notebook phase structure and acceptance criteria*. Never rename/reorder the phase skeleton.
3. **[CURRENT_STEP.md](CURRENT_STEP.md)** — *last explicit progress checkpoint, verified results and next action*.
4. **[.agents/skills/INDEX.md](.agents/skills/INDEX.md)** — choose **only the skills relevant to the current phase**. The nine original professor PDFs are stored byte-for-byte in [`course/`](course), and the academic assignment is [`course/Project.pdf`](course/Project.pdf). Read the relevant skill first, then the linked original PDF pages when a precise method or formula is needed; distinguish external/web research from taught material.
5. **[notebooks/email_classification.ipynb](notebooks/email_classification.ipynb)** — inspect the **current GitHub source** and section/cell IDs before editing. If the user says a cell was run, check the **saved Google Drive Colab outputs**, not GitHub.

**Only if needed for evidence:** [research/berkeley-enron-audit.md](research/berkeley-enron-audit.md). **Do not read by default:** [FUTURE_IDEAS.md](FUTURE_IDEAS.md), [research/archive/](research/archive/).

## Core decisions

- The professor explicitly allows **a dataset of our choice**. Chosen academic corpus: **UC Berkeley annotated Enron workplace email messages**.
- **Option B** predicts the **purpose/content of one email**, not sender identity or medical-result categories. Historical business domain is a limitation, not a reason to restart dataset search.
- Proposed final target: **five classes** Business, Personal/Social (merge 1.2+1.3), Logistics, Employment, Document editing. The **cohort and evaluation split are not yet frozen**. Do not claim a model or unobserved result exists.
- One email per record; do not expose raw email, attachments, personal addresses or confidential correspondence in public GitHub.
- Maintain data provenance/label ambiguity/duplicates and leakage controls; preprocess, select, balance and tune using **training folds only**. The final test holdout remains untouched.

## Notebook: professional academic artifact, never a chat log

**Canonical unchanged path:** `notebooks/email_classification.ipynb`.

- Notebook is what **the professor reads**. It must contain **academic context, method, code, real observed tables/figures, interpretations and limitations**.
- **Never include internal collaboration notes, ChatGPT prompts, Git/Drive sync instructions, 'copy this cell', version commentary, session IDs, task checklists, or unverified experimental conclusions** inside the notebook. Operational instructions live here and in `CURRENT_STEP.md`.
- **Preserve notebook phase/chapter skeleton and stable cell IDs.** For changes to an existing phase, insert/replace **only necessary cells**; do not duplicate sections. Make the notebook executable top-to-bottom in a clean runtime, apart from legitimate external dataset access.
- Keep source notebook outputs clear in GitHub unless the user explicitly wants outputs committed; the **executed Drive copy** holds runtime evidence. Do not write raw private data to outputs.

## Authorized per-phase workflow

1. Inspect relevant skills, current source notebook and actual saved Drive outputs. Develop a **complete current phase**, not isolated speculative fragments.
2. **After each implementation phase or iteration, update only the same GitHub `.ipynb`** and verify the remote file. No new approval is needed for routine notebook edits.
3. Tell user exactly which cells to **INSERT / REPLACE / REMOVE** in their already-running Drive Colab, with dependencies and whether previous objects (`df`, `cohort`) can be reused. **Do not ask to rerun the whole notebook** if only new cells are needed.
4. User executes **one set of changed cells once**, saves Drive; inspect saved outputs, validate, then build the next phase on them. There is **no live Colab kernel access** and no automatic GitHub↔Drive sync. CPU is generally adequate.
5. **All other GitHub files (`.md`, skills, research)** are **NOT synchronized per iteration**. Modify them only upon the user's explicit instruction or when session/context limits require a durable handoff. `project.md` and `PLAN.md` are meant to remain stable.
6. Respect parallel changes: re-fetch latest file SHA, make scoped edits, no unrelated deletes or force push. Preserve filenames and paths. Do not present interactive checklists.

## Sources and conflicts

- The authoritative assignment is the exact user-supplied `Project.pdf`, not previous assistant prose. Consult it if scoring/requirements become unclear.
- Course skills: `dm-foundations` (context/KDD), `dm-eda` (descriptive analysis), `dm-quality` (missing/outliers/duplicates/redundancy), `dm-features` (encoding, dimensionality/selection concepts). **Read exact skill content as relevant**, and do not attribute TF-IDF or model-specific details to a lecture unless supported.
- `research/archive/` preserves superseded dataset searches, long old plans and decision traces solely for audit/history. It must not override `project.md`, `PLAN.md` or `CURRENT_STEP.md`.
