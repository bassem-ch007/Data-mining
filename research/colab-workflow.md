# Colab ↔ GitHub ↔ ChatGPT Iteration Protocol

> **Current data decision (2026-12-08):** **Enron + Option B selected for the academic project**; proposed five-class modeling cohort/split still await P1.7. The original Drive Colab holds saved outputs, GitHub holds new source cells; **there is no automatic synchronization**. Per user agreement, update and commit the GitHub master notebook after each phase, copy only new/changed labeled cells into Drive and run dependencies only when necessary. See [PROJECT_STATE.md](../PROJECT_STATE.md).

**Agreed 2026-12-08.** Single graded master notebook: [`notebooks/email_classification.ipynb`](../notebooks/email_classification.ipynb). Maintain its **exact filename** throughout. Every meaningful revision is versioned by **Git commits** rather than files named `_v2`, `_final`, etc.

## Execution responsibility and limits

- ChatGPT can author, inspect and update the GitHub notebook through the linked repository, but **cannot directly execute or inspect a live Google Colab kernel** in this chat. No claim of Colab runtime access.
- **Student:** open the latest notebook in Colab, execute the current phase, note errors and upload the **executed** `.ipynb` in this conversation. For large logs, return sanitized tracebacks or the `phase1_audit_summary.json` produced by Phase 1.
- **ChatGPT:** inspect actual executed outputs and exceptions, separate observed results from assumptions, improve the **same** notebook using the professor's method and rubric, run local offline/fixture checks when possible, commit scoped changes to `main`, verify remote Git state, and send the next run instructions.
- **Colab first, local fallback:** if an error is caused by Colab network/runtime/library constraints, reproduce the cell locally using a **non-sensitive** fixture or locally available legal data; fix in Git and retry in Colab. Do not claim that a local fixture validates the real dataset.
- **No asynchronous execution:** all work happens in the active conversation and tool calls; user runs Colab and returns outcomes.

## Open and execute

1. View the canonical file in GitHub: https://github.com/bassem-ch007/Data-mining/blob/main/notebooks/email_classification.ipynb ; use **Open in Colab** if offered, or Colab **File → Open notebook → GitHub** and select `bassem-ch007/Data-mining` / `notebooks/email_classification.ipynb`.
2. Make sure the latest GitHub version is opened. Execute **Phase 1** cells from top to bottom; later sections explicitly say `Not implemented yet`.
3. Phase 1 first attempts the original Berkeley `enron_with_categories.tar.gz`; if unavailable it tries a third-party ZIP mirror. The mirror must be treated as independently auditable. If both fail, manually upload the **authorized original archive** to Colab's private session and set `ARCHIVE_PATH = '/content/...tar.gz'`. Do **not** paste real email bodies into chat or commit the raw archive.
4. Inspect tables and plots, and save the **executed** notebook with outputs visible. **File → Download → Download .ipynb** and attach it to our conversation; include any sanitized error messages if stopped.
5. The generated `phase1_audit_summary.json` is an optional aggregate-only handoff. It may be uploaded privately as well. It contains no raw correspondence by design.

## Notebook structure / grading

Keep one scientific narrative, not seven disconnected notebooks:
- Cover with question, provenance, status and limits
- Theoretical context / dataset dictionary (**2 points**)
- Quantitative + qualitative EDA (**3**)
- Data quality and justified treatments (**3**)
- Feature selection (**3**)
- Task and ≥2 algorithms (**1**), transformations/balancing (**2**)
- Evaluation (**1**) and overfitting controls (**2**)
- Organization, plots, discussion and reproduction (**3**)

Total: **20 points** based on `Project.pdf`. A phase must contain code, figures and **interpretations**, not just executed outputs. No metric is claimed until it is measured on the selected valid data.

## Clean Git version versus executed evidence

- **GitHub canonical:** runnable **source** notebook, generally with saved outputs cleared to limit diffs, accidental personal-data disclosure and merge conflicts. Add code and Markdown corrections incrementally with targeted Git commits.
- **Private exchanged artifact:** executed notebook (with **only safe aggregate outputs**, no raw email contents), returned to chat to support actual observations; it is **not automatically pushed publicly**.
- Never publish authentication tokens, real patient information, personal email addresses, raw email bodies or private attachments. Review original dataset usage/redistribution conditions.
- Phase progress / acceptance decisions go in [roadmap](email-classification-roadmap.md); Phase 1 verified audit findings go in `research/berkeley-enron-audit.md` when real archive outputs exist.
- If parallel Git changes are present, re-read `main` and update only relevant files; avoid force pushes and unnecessary changes to existing course skills.

## Current verified status

- Phase 0 project planning complete.
- Phase 1 acquisition and initial parser **executed on 1,702 emails in Colab** using a third-party ZIP mirror; results documented in [berkeley-enron-audit.md](berkeley-enron-audit.md). The **new extended label/duplicate audit** is committed but not yet run. Original source equivalence and dataset freeze remain pending.
- Full Berkeley dataset not executed/verified in Colab in this chat. The Phase 1 GO/REVISE/FALLBACK gate remains open. Phases 2–7 are placeholders.

**One iteration =** obtain current notebook → run present phase → return results → interpret and revise → update the same Git file → verify `main` → continue.
