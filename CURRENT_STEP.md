# Current step — working checkpoint

> **Checkpoint date: 2026-12-08.** This file is intentionally short. The **GitHub notebook** is authoritative for the latest *source cells*; the **saved Drive notebook** is authoritative for *executed outputs*. These two files do not automatically synchronize. Update this checkpoint **only when explicitly requested or at a necessary session handoff**, not after every cell.

## Position

- **Academic dataset/task selected:** UC Berkeley annotated Enron email corpus, **Option B: classify message purpose/content**, not sender and not medical reports.
- **Phase 1 (dataset/label integrity) remains active.** The *five-class candidate cohort* is awaiting its last executed integrity check; **no train/validation/test split or model exists**.
- **Next phase after a successful gate:** Phase 2 full qualitative + quantitative EDA, using the corresponding course skills.
- **Master source:** [notebooks/email_classification.ipynb](notebooks/email_classification.ipynb). **Execution copy:** [Drive Colab](https://colab.research.google.com/drive/1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj), ID `1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj`.

## Verified saved execution (do not rerun needlessly)

The saved Colab notebook was inspected directly. Original audit executed successfully: **1,702 email records**, **1,702 corresponding `.cats` annotations**, **207 multi-genre IDs**, **111 extra exact normalized-content duplicates**, **66 missing parsed subjects**, **51 emails assigned an empty genre**, no missing file pairs. Word counts: median **196**, mean **997.3**, max **35,263**.

The follow-up diagnostic, also executed and saved in Drive, produced:
- **32 exact-text groups with disagreeing genre annotations** across original data.
- Unique-label six-class policy: **1,344** distinct eligible text groups (Business 670, Personal 25, Professional personal 73, Logistics 394, Employment 60, Document editing 122).
- Stricter vote-based six-class policy: **965** eligible distinct text groups (485, 22, 54, 260, 48, 96 respectively).
- Genre vote counts of **3 or 4** occur; do not blindly equate count ≥2 to verified two-annotator consensus.

**Proposed final label policy:** merge personal labels 1.2+1.3 into `Personal / Social`; keep Business, Logistics, Employment and Document editing separate; exclude multiply assigned/empty categories, plus complete exact-text groups with conflicting original annotations; keep one normalized text record per group.

**Not yet executed/verified:** the source notebook's final five-class cohort cell (cell ID `p17-cohort`); resulting five-class counts/total; full archive SHA-256 (output was visually truncated); near-duplicate/thread/author leakage analysis; official-original vs third-party ZIP equivalence/usage terms. The third-party archive in Colab was **5,597,727 bytes**. Do not invent any of these results.

## Immediate action for the next session

1. Read [AGENTS.md](AGENTS.md) and the task-specific course skills, then check GitHub notebook cell IDs and the **current Drive modified time**.
2. If `p17-cohort` has **not** been executed in Drive, tell the user exactly which single **new code cell** to copy and run from GitHub. It uses existing `df` and `source_info`; **do not rerun downloads** while these are in the active runtime.
3. Inspect the saved Drive results, determine whether the five-class cohort is scientifically viable, and decide whether Phase 1 is finished. If yes, implement the **complete Phase 2 notebook package** in the same GitHub filename; then send an exact INSERT/REPLACE/REMOVE handoff.
4. Only synchronize **non-notebook** Markdown again on explicit instruction or at the session limit/handoff. Do not rewrite project state in every iteration.

**Background evidence:** [research/berkeley-enron-audit.md](research/berkeley-enron-audit.md). Preserve raw email privacy. CPU Colab is sufficient.
