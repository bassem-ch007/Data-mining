# Berkeley Enron corpus — evidence ledger

**Evidence status:** real dataset audit executed; **academic dataset source selected**, final five-class modeling cohort and split still pending. This file records **observations and methodological constraints only**, not session instructions or future feature plans. Detailed legacy audit and old medical-domain discussion are preserved in [the historical archive](archive/berkeley-enron-audit-legacy.md).

## Provenance and units

- **Original corpus publisher:** [UC Berkeley Enron Email Analysis](https://bebop.berkeley.edu/enron_email.html); [annotation instructions](https://courses.ischool.berkeley.edu/i290-2/f04/assignments/assignment4.html).
- **Executed source:** third-party ZIP mirror `https://raw.githubusercontent.com/SurajKumarMondal/Multiclass-Email-Classification-using-NLP/main/Data.zip` (not independently verified byte-equivalent to the original publisher archive).
- Download format **ZIP**, **5,597,727 bytes**, execution timestamp `2026-12-08T01:04:20Z`.
- **Full SHA-256:** calculated by notebook but truncated in saved display; **not yet transcribed/verified**.
- Observation before cleaning: filename-associated original **email** (`.txt`) plus annotation (`.cats`); one email is the intended prediction unit. Duplicate normalized texts are considered before final cohort construction.
- Label provenance: Berkeley's coarse genre annotation codes `1.1`–`1.8`. Multiple genre assignments occur; vote-count semantics must be interpreted carefully.
- **Saved evidence:** executed Colab Drive notebook `1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj`, six original audit code cells plus a user-added diagnostic code cell, all executed successfully. Saved Drive outputs **do not** imply a live accessible runtime.

## Observed raw inventory and quality indicators

| Observation | Count/value |
| --- | ---: |
| Filename-based email IDs | **1,702** |
| `.txt` / `.cats` files | **1,702 / 1,702** |
| Missing text / annotation pair | **0 / 0** |
| Missing parsed subject | **66** |
| Missing parsed body | **0** |
| Emails with multiple coarse genre assignments | **207** |
| IDs assigned an empty-message genre (`1.7` or `1.8`) | **51** |
| Extra exact normalized-content duplicates | **111** |
| Exact text groups with different original genre sets | **32** |
| Invalid `.cats` lines | **0** |
| Parsed reply/reference headers | **0** (parser result, not proof there are no threads) |
| Body word count: median / mean / maximum | **196 / 997.3 / 35,263** |
| Body word count: Q1 / Q3 | **83 / 394** |

**Important:** Average much greater than median indicates a long right tail; do not automatically delete lengthy legitimate messages. Missing parsed subject/body/header is a property of this extraction method and must be interpreted in context.

## Genre annotations

| Original code | Meaning | All annotated IDs (overlap possible) | Single-substantive-genre rows, before dedup |
| --- | --- | ---: | ---: |
| `1.1` | Company business | 855 | 740 |
| `1.2` | Purely personal | 49 | 30 |
| `1.3` | Professional personal | 165 | 80 |
| `1.4` | Logistics | 533 | 411 |
| `1.5` | Employment | 96 | 62 |
| `1.6` | Document editing | 176 | 133 |
| `1.7` | Empty attachment | 25 | excluded from substantive candidate |
| `1.8` | Empty message | 26 | excluded from substantive candidate |

**Total one-substantive-genre rows with body before dedup: 1,456.** All-annotated supports overlap; do not add them as independent row counts.

### Saved diagnostic: alternative six-class policies

| Genre | Unique-label policy, distinct normalized texts | Stricter vote-based policy, distinct normalized texts |
| --- | ---: | ---: |
| Business | 670 | 485 |
| Purely personal | 25 | 22 |
| Professional personal | 73 | 54 |
| Logistics | 394 | 260 |
| Employment | 60 | 48 |
| Document editing | 122 | 96 |
| **Total** | **1,344** | **965** |

These are **diagnostic counts, not final five-class cohort sizes**. The original diagnostic excludes conflicting labels inside each policy's selected subset; the final cohort check additionally excludes all exact-text groups with conflicting original annotations in the **full** corpus.

Frequent cross-genre pairs include Business + Logistics (**56**) and Professional personal + Logistics (**43**). Counts of category annotation votes **3 and 4** appear, so a count of two or more must not automatically be called verified two-rater agreement.

## Label policy under validation

The **academic corpus and Option B prediction task are fixed**. The *proposed* five-class target is:
- Business (`1.1`);
- Personal / Social (`1.2` or `1.3`, merged);
- Logistics (`1.4`);
- Employment (`1.5`);
- Document editing (`1.6`).

Predefined filtering: substantive, exactly one original genre; has text and annotation and parsed body; reject ambiguous/empty original categories; exclude entire exact-text groups with conflicting original genre sets; deduplicate normalized subject + body hash. Group-aware near-duplicate/thread and sender leakage risks require separate assessment prior to evaluation.

**Pending evidence:** actual counts from the final five-class cohort cell `p17-cohort`; full SHA-256; source equivalence/usage permission; near-duplicate/related-thread grouping and leakage-resistant split. No classifier has been trained and no predictive performance measured.

## Limitations relevant to interpretation

This is **nonmedical historical corporate correspondence**, selected with topic and era bias. Its results cannot establish accuracy on laboratory/radiology results, contemporary mail, other organizations or languages. Some labels are overlapping, small or imperfect. Ethical handling matters because messages are real correspondence; never publish raw subjects, email bodies, addresses or attachments to a public repository. Archive download URLs are not, by themselves, a license grant.
