# Data Mining — Authentic Email-Purpose Classification

> **Status (2026-12-08):** academic direction **agreed**, Berkeley dataset **initially audited in an executed Colab copy but NOT frozen**. The mirror contains 1,702 annotated emails; ambiguity, duplicates, provenance and group-safe evaluation remain open. The revised Phase 1 notebook includes an extended audit; no model has been trained.
>
> **Workflow:** complete each implementation phase as one reproducible work package; report its evidence and acceptance gate, commit scoped changes, verify current GitHub `main`, then proceed.

## 1. Academic scope versus future DentalFlow transfer

### Primary academic task — authoritative: `Project.pdf` (FIGL-3, 2026/2027)

Investigate **classification of the content/purpose (coarse genre) of authentic workplace emails** using a justified KDD/data-mining process. We will study how data understanding, quality treatment, feature representations/selection, class imbalance and overfitting affect generalization.

**Assignment / points:** context & feature description **2**; quantitative/qualitative EDA **3**; data-quality treatment **3**; justified feature selection **3**; define predictive task and name at least two algorithms for each task **1**; transformation and balancing if needed **2**; evaluation **1**; overfitting detection and mitigation **2**; organized Colab notebook **3** (**20 total**). Deliverable: a supported **Google Colab notebook**.

### Secondary business motivation — DentalFlow requirements (NOT the academic ground truth)

DentalFlow's initial email-indexing requirements cover **medical laboratories and radiology/imaging centers**: identifying result-bearing messages, handling attachments, uncertain sources and human review. Clinical patient matching, diagnoses, medical integration and email attachment processing are **not** evaluated by this academic classifier.

**Transfer is a later research/application level:** a future DentalFlow classifier would need genuine, lawfully usable medical emails, separate `lab`/`radiology`/follow-up labels, domain-specific training and fresh validation. **Do not deploy an Enron-trained genre model as though it recognizes medical result emails.** Supplier invoices and generic commercial documents are outside DentalFlow's original scope.

## 2. Provisional data and prediction definition

- **Chosen research direction:** Option B — message **content/purpose**, **not sender identity**.
- **Observation:** one authentic email; not an attachment, a clinical note, or a sender profile.
- **Primary provisional corpus:** [UC Berkeley Enron Email Analysis](https://bebop.berkeley.edu/enron_email.html), about 1,700 real workplace emails annotated by two people, originally selected with business-related bias. [Original assignment / file convention](https://courses.ischool.berkeley.edu/i290-2/f04/assignments/assignment4.html).
- **Provisional target:** coarse genre `1.1` company business, `1.2` purely personal, `1.3` personal in professional context, `1.4` logistical arrangements, `1.5` employment arrangements, `1.6` document editing/checking. `1.7` and `1.8` are empty-message genres requiring a documented decision.
- **IMPORTANT LABEL INTEGRITY:** `.cats` entries can record multiple assignments/vote counts. A path under a coarse-genre folder does not guarantee a unique gold label; inspect cross-label ambiguity and disagreement before committing to multiclass versus multilabel classification. Report usable group/sample counts.
- **Possible inputs after audit:** message body, subject, selected nonidentifying header metadata if present and nonleaking. Category folders/annotation files/label-related filenames are never model inputs.
- **Data protection:** historical real emails can include sensitive names/addresses; do not commit unnecessary original messages, private emails, credentials or patient records. Verify source terms, permitted processing and redistribution; record exact dataset revision/checksum.

**Dataset status:** **PROVISIONAL**, not a final approved dataset. The final unit/label policy/split will be frozen only on passing Phase 1.

## 3. Research question and methodological commitments

**Research question:** *How do data quality, text feature representation, feature selection and class imbalance influence classification and generalization of authentic email-purpose labels?*

Potential comparisons: raw vs appropriately cleaned text; count vectors vs TF-IDF; no selection vs statistically selected features; baseline vs justified imbalance handling; simpler vs more regularized models. These are **proposed experiments, not measured conclusions**.

Avoid leakage from duplicates, replies, senders, category folders or topics; choose a duplicate/thread/group-aware evaluation where possible. Fit learned cleaning statistics, vectorizers, encoders, feature selectors, resampling and tuning **inside training folds only**. Do not revisit the final untouched holdout for model choice.

## 4. Implementation phases

**Detailed source of truth:** [research/email-classification-roadmap.md](research/email-classification-roadmap.md). **Runnable graded master notebook:** [notebooks/email_classification.ipynb](notebooks/email_classification.ipynb). **Iteration/handoff workflow:** [research/colab-workflow.md](research/colab-workflow.md).

| Phase | Work package | Acceptance / output |
| --- | --- | --- |
| **0 — Current** | Plan + GitHub sync | Scope, roadmap and source guidance aligned; no training |
| **1 — Next** | Original Berkeley archive, parse `.txt` + `.cats`, audit labels/duplicates/privacy | GO / REVISE / FALLBACK report; valid labels and planned split |
| 2 | Theory, dataset description, qualitative + quantitative EDA | Explained distributions, charts and data dictionary |
| 3 | Quality remediation + duplicate/group-safe split | Documented treatment and untouched holdout |
| 4 | Feature representation + selection | Leak-safe feature pipeline and justified comparisons |
| 5 | Two+ predictive algorithms and imbalance experiments | Comparable controlled validation results |
| 6 | Evaluation, errors and overfitting | Per-class metrics, learning/gap evidence, one final test |
| 7 | Colab integration and academic handoff | Fresh-run reproducible notebook with justified analysis |

**No fitting, sampling, model comparison, or Colab solution during Phase 0/1.** Finish each phase's code + evidence + explanation + verification + scoped Git commit before proceeding.

## 5. Source and dataset research history

Earlier candidate research targeted lab/radiology **documents** to fit DentalFlow directly. The authentic-data and class-label mismatch led us to separate the academic task from deployment context.

- [Previous medical dataset screen](research/dataset-candidates.md) remains as historical evidence, **not active selection guidance**.
- [MTSamples exact data-quality audit](research/mtsamples-audit.md) found multi-specialty duplicate transcriptions and rejected that dataset for a direct lab/radiology document-family classifier; retain the audit as a methodological lesson.
- Berkeley Enron is the **active** candidate. If its labels prove unusable, evaluate an alternative **real email dataset with defensible labels**; any fallback may require redefining the academic task and updating this plan.

## 6. Environments and reproducibility

Final output is a **Google Colab notebook**. Simple Python/scikit-learn and CPU-friendly experiments are preferred; RTX 4050 GPU is optional, not necessary. Record seeds, library versions, source URLs, hashes, split IDs, labels and evaluation choices. No raw email corpora or confidential medical data committed to public GitHub. Professor lectures remain authoritative for taught content; distinguish outside NLP techniques where lecture coverage ends.

## 7. Knowledge as linked Agent Skills (created 2026-12-08)

**Start at [.agents/skills/INDEX.md](.agents/skills/INDEX.md).** This is the project-wide concept router and 0–3 collision/overlap matrix. Repository AI workflows are described in [AGENTS.md](AGENTS.md).

Instead of copying the course PDFs or keeping one page for each of the nine uploads, we consolidated source-grounded knowledge by workflow into **four reusable skills**:

1. [Data Mining foundations and scoping](.agents/skills/dm-foundations/SKILL.md) — course PDFs 01/02, with 03 conceptual links.
2. [Data understanding and exploratory analysis](.agents/skills/dm-eda/SKILL.md) — PDFs 03/04.
3. [Data quality and cleaning](.agents/skills/dm-quality/SKILL.md) — PDFs 05/06/07/08.
4. [Feature transformation, redundancy and dimensions](.agents/skills/dm-features/SKILL.md) — PDFs 08/09.

**Collision rule:** Related course concepts may share a skill; a source such as **PDF 08 handling redundancy** legitimately appears in two skills where it informs cleaning and feature selection. Each technique has one primary knowledge owner, with explicit cross-links. Do not duplicate an entire lesson into several files.

**Priority / retrieval rule:** Read project.md → skill index → most relevant skill → linked skill only when the same question crosses a boundary → original course PDF for exact page/formula/figure → web for information missing from the course or needing current verification. Original professor PDFs remain authoritative. External interpretations must be labeled and may not silently replace lecture material.

**Knowledge maintenance:** When a new lecture arrives, read it individually, cite PDF page and printed slide number when available, consolidate into an existing skill if conceptually overlapping, otherwise create a distinct skill; update skill index, source register, collision scores and research gaps. Avoid turning the repository into a dump of source PDFs or generic ML techniques.

**Uncovered course topics (current upload):** detailed resampling/class balancing, predictive algorithms, predictive metrics/overfitting and complete dimensionality/selection algorithms remain pending later course resources. The academic PDF still requires predictive modeling in a later phase; **current phase intentionally has no training**.

Potential future folders: `research/` for verified dataset evidence and `notebooks/` for the eventual Colab notebook. Create only after a concrete need, and never commit confidential clinical samples.

## 8. Current milestone — Phase 0 completed in planning (2026-12-08)

- **Academic direction:** real email **purpose/coarse genre** prediction; DentalFlow is motivation for a **separate later adaptation**, not an Enron training label.
- **Selected primary candidate:** UC Berkeley annotated Enron subset, **pending original archive, label ambiguity, provenance/privacy and independent-group audit**.
- **Observed:** [Phase 1 initial execution findings](research/berkeley-enron-audit.md) from a Colab Drive copy: 1,702 `.txt`/`.cats` pairs; 207 multiply assigned genre labels, 111 extra exact-content duplicates, 66 missing subjects, and severe minority class imbalance. Publisher source was not obtained; mirror provenance remains unverified.
- **Next:** execute the [Phase 1 extended label/duplicate audit](notebooks/email_classification.ipynb) in the revised notebook, then decide GO / REVISE / FALLBACK. **Dataset freeze still pending.**
- **Historical:** MTSamples unsuitable for original lab/radiology classification; previous medical dataset research preserved for traceability.
- **Not performed:** verified original Berkeley archive matching, final label/split strategy, dataset freeze, feature fitting, baseline model, balancing, predictive experiments, external evaluation, deployment. The master Colab notebook contains an executed-evidence interpretation and a *new unexecuted extended Phase 1 code cell*; subsequent sections are marked planned.

