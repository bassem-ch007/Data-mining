# UC Berkeley Enron — Phase 1 observed audit (executed Colab evidence)

> **Historical decision override — 2026-12-08:** User has **selected the Enron corpus for the academic Option B email-purpose classifier** despite its non-medical domain. Earlier *do not freeze primary medical dataset* conclusions below are retained as audit history, **not the current academic dataset decision**. Five-class candidate cohort / split still pending P1.7 execution. See [PROJECT_STATE.md](../PROJECT_STATE.md).

**Status:** REAL-DATA AUDIT **PARTIALLY COMPLETED**; original provenance, label resolution and group-safe split **NOT APPROVED**.  
**Evidence snapshot:** 2026-12-08, Colab Drive copy titled `Copy of email_classification.ipynb` (user-provided), executed cells `setup` through `report`, with outputs saved. The GitHub source notebook keeps output cells clear for safe versioning.  
**Prediction unit:** authentic email message. **Task under consideration:** coarse-genre/message-purpose prediction, NOT lab/radiology reporting.  
**Method:** read-only parsing, aggregations and plots; **no fitting, data alteration, model training or validation**.

## 1. Provenance and limitations

- Original publisher: https://bebop.berkeley.edu/enron_email.html ; original format/annotation instructions: https://courses.ischool.berkeley.edu/i290-2/f04/assignments/assignment4.html
- Executed notebook acquired **third-party mirror** `https://raw.githubusercontent.com/SurajKumarMondal/Multiclass-Email-Classification-using-NLP/main/Data.zip`; not the original publisher archive, because the original-source attempt did not succeed.
- Colab printed archive size **5,597,727 bytes**, format ZIP, date **2026-12-08T01:04:20Z**. It calculated a SHA-256, but the saved pandas output truncates the digest; **full digest is not available in the notebook output and is NOT claimed verified.**
- Publisher says the selected messages were **business-biased**, focused partly on California energy topics and later records. Two students annotated each, and the publisher disclaims consistency, comprehensiveness and generality. The original 2004 annotation guide explicitly allows multiple category assignments and stores assignment frequency (`top,sub,count`) in `.cats`.
- Third-party mirror content provenance, distribution terms, and correspondence with original archive **remain to be checked**. These aggregate figures describe the exact *executed mirror*, not an independently verified publisher download. Do not commit raw email text/archives to this public repo.

## 2. Observed inventory — executed notebook outputs

| Diagnostic | Observed count |
| --- | ---: |
| Unique filename-based email IDs | 1,702 |
| Email `.txt` files | 1,702 |
| Paired annotation `.cats` files | 1,702 |
| Missing text files / annotation files | 0 / 0 |
| Missing parsed subject | 66 |
| Missing parsed body | 0 |
| IDs assigned multiple coarse genres | **207** |
| IDs assigned at least one empty-message genre | **51** |
| Identical ID with conflicting copies/annotations | 0 / 0 |
| Invalid category lines | 0 |
| Extra exact content duplicates (normalized subject + body fingerprint) | **111** |
| Parsed reply/reference header indicators | 0 |

**Important:** Zero parsed reply/reference headers is an *observed parser result*, not proof that there are no reply chains. Need inspect original format and non-sensitive structural evidence. Likewise “no missing body” does **not** prove all bodies are informative.

### Genre assignments

Counts below are **overlapping supports** (not a partition), because some emails have more than one genre.

| Genre code | Meaning | Any assignment | Exactly one genre + body present |
| --- | --- | ---: | ---: |
| 1.1 | Company business | 855 | 740 |
| 1.2 | Purely personal | 49 | 30 |
| 1.3 | Personal in professional context | 165 | 80 |
| 1.4 | Logistics | 533 | 411 |
| 1.5 | Employment | 96 | 62 |
| 1.6 | Document editing | 176 | 133 |
| 1.7 | Empty due to missing attachment | 25 | 0 by definition of substantive subset |
| 1.8 | Empty message | 26 | 0 by definition of substantive subset |

- **1,456** observed records have one of the six substantive genres as their **only** assigned coarse genre, and a non-empty parsed body (`740+30+80+411+62+133`). This is a **candidate count before cross-record deduplication and annotation-policy review**, **not a training-set size**.
- Of the 1,702 records, **207** have multiple genre assignments; the remainder include empty-message-only cases. The `empty_genre_ids` count may overlap multi-genre assignments; do not add the counts as if disjoint.
- The smallest single-substantive-genre group is **30 personal emails**, before deduplication and group-safe splitting. A fair six-class model comparison may be statistically unstable for minority classes. Class reduction, merging or multi-label formulation must be justified by annotations and academic aims rather than by a desired score.

### Numeric observations (body words)

| Metric | Value |
| --- | ---: |
| Minimum | 1 |
| 25th percentile | 83 |
| Median | 196 |
| Mean | 997.3 |
| 75th percentile | 394 |
| Maximum | 35,263 |
| Standard deviation | 3,573.2 |

**Interpretation:** A strong right tail is indicated by mean much larger than median; inspect forwarded chains/quoted text/boilerplate or parser behavior before deleting or truncating long messages. Some very large messages may be legitimate.

## 3. Phase 1 conclusion (provisional)

**Acquisition + initial parser: PASS** — 1,702 paired annotated emails loaded and aggregate descriptive audit completed without saved execution errors.

**Dataset freeze + prediction label protocol: PENDING** — the observable label overlap, class imbalance and repeated text require follow-up. No sound justification yet for treating all 1,702 emails as independently labeled six-class examples.

**External provenance and privacy: PENDING** — executed file came from a third-party ZIP. Use original publisher path/known-good checksum if possible, record license/redistribution assumptions and never republish private correspondence.

**Recommendation:** proceed with *Phase 1 extended audit* inside the **same** `notebooks/email_classification.ipynb`: cross-genre co-occurrence, vote counts, exact duplicate group label collisions, provisional dedup class supports, parser/header sanity checks, and a documented GO/REVISE/FALLBACK decision. Keep phases 2–7 and training on hold.

## 4. Evidence vs pending

- **Observed, from executed Colab notebook:** all numerical values in Section 2.
- **From Berkeley public documentation:** corpus selection bias, annotator count, original folder/`.cats` meanings.
- **Derived arithmetic:** 1,456 single-substantive-genre rows, before deduplication.
- **Not yet verified:** original-to-mirror checksum/data equivalence, raw privacy/license terms, between-genre exact-duplicate conflicts, group/near-duplicate split integrity, per-class usable independent messages, adjudicated label policy, and genuine predictive performance.

**Next review gate:** update this report with extended Colab output and decide if six-class/multilabel/merged-class classification is defensible. No model has been trained.

## 5. Primary-dataset suitability decision (2026-12-08)

**Decision: DO NOT FREEZE Enron as the project's primary dataset under the user's preferred medical-data structure.** Its successful Colab execution is sufficient evidence for an academically useful **non-medical email-genre fallback**, but **NOT** for medical laboratory/radiology emails or clinical reports.

| User preferred criterion | Berkeley Enron finding | Verdict |
| --- | --- | --- |
| Source is lab/radiology reports or medical-results emails | Historic corporate correspondence (Enron) | **FAIL primary domain** |
| One document OR email per record | One email per record; matched .txt/.cats pairs | PASS unit |
| Text/subject/body, optional attachment/language metadata | Parsed body/subject; 66 missing subjects; clinical attachments/FR-AR-EN not established | PARTIAL |
| Honest classification labels | Coarse email genres, not medical types; 207 multi-genre cases | PASS email-purpose task only; target policy unresolved |
| Missingness, skew, duplicates, imbalance | 66 missing subjects, 111 extra exact duplicates, heavy length skew and class imbalance | PASS methodological issues |
| Enough independent examples per class | Only 30 single-genre personal messages before duplicate-group resolution | **NOT YET DEMONSTRATED** |
| Legal / ethical / privacy | Public historical corpus from third-party mirror; redistribution and direct-source checksum not verified | PENDING |

The grading document `Project.pdf` explicitly permits a dataset of choice, so this is **not a claim Enron fails academic grading**. The domain mismatch is a separate user preference tied to DentalFlow. Keep Enron as a **methodological fallback** without further execution until a decision to relax domain requirements. The extra extended-audit cell exists in GitHub but has **not** been run in the saved Drive copy. No model has been trained.

For active state, refer to [PROJECT_STATE.md](../PROJECT_STATE.md), not the early provisional recommendations above. Before choosing another source, audit its actual observation unit, verified label provenance, permitted access, per-class independent samples and cross-source leakage risk.
