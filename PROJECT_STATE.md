# PROJECT_STATE.md — canonical handoff for every session

**Updated:** 2026-12-08  
**Academic dataset choice: FROZEN — UC Berkeley annotated Enron email corpus (Option B: message-content/purpose classification).**  
**Modeling cohort: NOT YET FROZEN** — five-class filtering, exact-text group checks and the final split need the last Colab result.  
**Immediate action:** Run the new **P1.7** code cell from [the GitHub notebook](notebooks/email_classification.ipynb) in the existing Drive Colab session; optionally run **P1.8** to save a private checkpoint. **No earlier cells need rerunning while `df` and `source_info` are alive.**  
**No model has been trained. No patient data has been used.**

## 1. Sources, professor's requirements and task

- Primary academic source: `Project.pdf` (FIGL-3, 2026/2027): **a dataset of our choice**, 20-point grading: context 1; features/meaning 1; qualitative + quantitative EDA 3; data quality 3; feature selection 3; predictive task with ≥2 algorithms 1; transform/balance if needed 2; evaluation 1; overfitting 2; organized Colab 3.
- Course knowledge: **[.agents/skills/INDEX.md](.agents/skills/INDEX.md)**; read relevant `dm-foundations`, `dm-eda`, `dm-quality`, `dm-features` skill *before each phase*. Skills summarize user-provided learning PDFs with source page mappings. Only reopen original PDFs when precise definitions/figures/formula checks are needed; do not misattribute external NLP tooling to lecture slides.
- Secondary business motivation: DentalFlow's incoming laboratory/radiology-result emails. This academic Enron experiment **does not classify medical reports** and cannot validate a medical deployment.
- Final academic deliverable: **one graded master Google Colab notebook**, `notebooks/email_classification.ipynb`.

**Research question:** How do justified text preparation, class imbalance, representation, selection and model complexity affect generalization of **authentic email-purpose classification**? Prediction unit = **one email**, not sender, attachment or other clinical document.

## 2. Locked dataset choice vs still-open modeling details

**Dataset and problem frozen:** Berkeley human-annotated Enron email subset; authentic workplace correspondence; Option B predicts **what an email is about**, never the identity/role of the sender. The preferred medical-domain condition is deliberately relaxed *for this academic experiment*, since the professor allows any suitable dataset. **Do not reopen medical-first selection unless user explicitly requests it.**

**Original coarse genres:** 1.1 company business, 1.2 purely personal, 1.3 personal in professional context, 1.4 logistics, 1.5 employment, 1.6 document editing, 1.7 empty due to missing attachment, 1.8 empty message.

**Proposed five-class mapping, awaiting P1.7 output:**
1. Business (1.1)
2. Personal / Social (merge 1.2 + 1.3)
3. Logistics (1.4)
4. Employment (1.5)
5. Document editing (1.6)

Exclude ambiguity/empty-message cases under an explicit policy, and exact normalized-text duplicate groups with contradictory original genre sets. Keep one record per exact normalized email; investigate near-duplicate/thread and sender leakage before freezing split. **Don't claim P1.7 class counts before it executes.**

**Data provenance:** User's Colab downloaded a **third-party ZIP mirror**, not the original publisher archive; the archive was 5,597,727 bytes. Original publisher: https://bebop.berkeley.edu/enron_email.html . Verify original-to-mirror equivalence and archive full SHA-256 when available, and respect real-email privacy/source terms. Do not publish raw correspondence.

## 3. Verified observations from the saved Colab run

- Saved executed **Google Drive** notebook: https://colab.research.google.com/drive/1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj , Drive ID `1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj`; this is not automatically synchronized with GitHub.
- Original inventory: **1,702 emails with 1,702 paired .cats files**, **207 multi-genre IDs**, **111 extra exact normalized-content duplicates**, **66 missing subjects**, **51 assigned an empty genre**. No missing text/annotation pairs in the executed audit.
- A subsequent executed label diagnostic identified **32 exact text groups with conflicting annotations**, **1,344 distinct-text observations under six-class unique-label filtering**, and **965 under stricter vote counting**. Some vote counts exceed 2; do not interpret every frequency as straightforward two-rater consensus.
- 1,456 initial single-substantive-genre rows before deduplication: Business 740, Purely personal 30, Professional personal 80, Logistics 411, Employment 62, Document editing 133.
- Word count highly skewed: median 196, mean 997.3, maximum 35,263.
- The **GitHub source notebook is newer** and contains unexecuted P1.7 and optional P1.8 cells; never interpret their *code* as results. Historical supporting notes: [research/berkeley-enron-audit.md](research/berkeley-enron-audit.md).

## 4. Implementation phases — one complete phase at a time

- **Phase 1 CURRENT:** data provenance/annotations, label policies, class size and duplicate-group checks; **P1.7 five-class cohort**, optional **P1.8 private Drive cache**. Need independent-class viability and leakage-safe splitting plan before modeling.
- **Phase 2 NEXT:** theory + data/feature description, qualitative/quantitative EDA: class frequencies, mean/median/mode, quartiles/IQR/variance/std, distribution/skew, missingness and interesting text patterns, with explanation for every figure (skills: foundations + EDA).
- **Phase 3:** missingness/outlier/duplicate and noise treatments with evidence; define leakage-resistant split (skills: quality + EDA).
- **Phase 4:** meaningful transformations + feature selection. Count/TF-IDF and text-specific selectors are external NLP techniques; professor's skill covers feature concepts, redundancy and categorical/numeric transformations (skills: features + quality).
- **Phase 5:** ≥2 classical predictive algorithms and, only if justified, training-fold-only balancing (scikit-learn; candidate Naive Bayes / Logistic Regression / Linear SVM).
- **Phase 6:** macro/per-class F1, confusion matrices, validation-vs-training/overfitting checks, one final holdout evaluation.
- **Phase 7:** polish the complete Colab notebook with theory, interpretation, limits, references and reproducibility. Keep filenames identical.

**Planned experiments:** raw vs cleaned; Count vs TF-IDF; all vs selected features; no-balance vs justified balanced training; simple vs regularized configurations. All claims await measured evidence. Preprocessing learned parameters, selection and resampling must be fitted **inside training folds**, not test.

## 5. Working agreement (important for every future agent)

**GitHub notebook is the only artifact updated on *every implementation phase*.** The user **authorizes updating** `notebooks/email_classification.ipynb` and commits after completing a phase; do not demand permission again for routine notebook edits. Update `PROJECT_STATE.md` / `project.md` / `AGENTS.md` only at meaningful **milestones**, dataset/task decisions or when user asks — do **not** rewrite all research documents after every Colab result.

**Colab is the execution surface:** user keeps working in the saved Drive notebook above. For small updates, GitHub cells are labeled **P#.#** and each handoff says exactly **INSERT / REPLACE / REMOVE**, dependencies, cells to run. User copies just those cells from GitHub into Drive, executes only changed cells and saves. ChatGPT reads saved Drive outputs through connected Google Drive, validates results, then edits the source notebook for the next full phase. Large phase additions may use a merged version but don't destroy saved results.

**Efficiency:** CPU runtime; do not rerun downloads, extraction, parser, full audit or model training unnecessarily. Keep `df` in active Colab RAM; P1.8 can save JSONL cohort/metadata privately to Google Drive (raw archive optional and OFF by default). Run only dependent cells after an edit. Outputs stay in Drive; public GitHub notebook stays clean. No automatic live-kernel access. No checkboxes.

## 6. Historical research: do not carry as active noise

Previous medical-first dataset alternatives, MTSamples rejection, and broader DentalFlow-oriented investigations remain *historical* in `research/` for provenance. Dataset choice is made for the academic experiment; **do not reopen that comparison without user instruction**. Keep repo navigation simple: read this file → [AGENTS.md](AGENTS.md) → one relevant skill → current source notebook → only necessary earlier audit/roadmap. Long historical alternatives are not default context.

**Next user-facing instruction:** GitHub has new **P1.7 cohort** and **P1.8 cache**. Ask user to run **P1.7 only**, then save Drive notebook; consider P1.8 only if user wants private caching. Inspect results without rerunning old cells; then proceed to the full Phase 2 package.
