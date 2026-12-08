# Data Mining — Dataset Selection and Academic Project

> **Status (2026-12-08): ENRON DATASET CHOICE FROZEN FOR ACADEMIC OPTION B.** We classify authentic emails by **message purpose**, not sender type. **Five-class modeling cohort and leakage-safe split still require final P1.7 evidence**. Read [PROJECT_STATE.md](PROJECT_STATE.md) first.

## 1. Academic assignment: authority and grading

The FIGL-3 `Project.pdf` (Hasna NJAH, 2026/2027) says **collect a dataset of your choice** and justify your data-mining methods. It does **not** require healthcare data. Total: **20 points**.

| Work | Points |
| --- | ---: |
| Brief theoretical context | 1 |
| Dataset/features description and meaning | 1 |
| Quantitative + qualitative EDA | 3 |
| Missing/outlier/duplicate/other quality issues and justified handling | 3 |
| Necessary feature-selection methods, application and justification | 3 |
| Define important predictive task(s), name ≥2 algorithms per task | 1 |
| Input transformation and balancing if needed | 2 |
| Evaluate predictive performance | 1 |
| Diagnose/mitigate overfitting | 2 |
| Clear, organized **Google Colab** notebook with explanations, charts, tables | 3 |

Target is an **academically defensible experiment**, not a deployed application. Distinguish what the professor teaches from external techniques (e.g. CountVectorizer/TF-IDF).

## 2. Preferred dataset and relationship to DentalFlow

The user strongly prefers a dataset of real medical **laboratory reports**, **radiology reports**, **or emails containing medical results** to retain a future connection to DentalFlow. **A source covering just one of these families can qualify**, provided the target categories are real, meaningful and sufficiently populated; it need not support lab-vs-radiology unless both families actually exist. Use exactly **one observation type per row**: a report/document OR an email, not an unlabeled mixture. Predict meaningful document/email **category**, and measure existing text/subject, optional attachment metadata/language/length when actually provided. Seek natural data-quality challenges, enough independent examples per class, and lawful public/de-identified/authorized data.

**DentalFlow** is a future application with inbound **lab/radiology results**, patient-record matching, attachments, FR/AR/EN and human review. The academic notebook does **not** have to implement this system. Medical report passages, real emails, and email attachments are different observation units; do not conflate them.

## 3. Dataset selection verdict

**Current selection: ENRON CHOSEN FOR THE ACADEMIC PROJECT; exact five-class cohort/split PENDING.** Phase 1 initial read-only Enron audit in the saved Drive Colab: **1,702** emails, **207** multi-genre cases, **111** exact-content duplicates beyond the first instance, **66** missing subjects. Single-substantive-genre count **1,456 before dedup**, with strong class skew (personal only **30**). Original source/ZIP mirror equivalence, annotation resolution and independent split not established. See [detailed observed audit](research/berkeley-enron-audit.md).

| Candidate | Ground truth and unit | Practical outcome |
| --- | --- | --- |
| UC Berkeley annotated Enron | 1 authentic **corporate email** per row, coarse genre | **Selected academic task**; explicitly non-medical, does not validate DentalFlow |
| MTSamples | medical transcription + specialty labels | Rejected for lab/radiology document typing (cross-label duplication) |
| Synthetic medical collections | simulated reports or PII examples | Do not pass authentic source criterion by default |
| MIMIC-IV notes / derived blocks | real medical notes / passages with credentialing | Radiology source exists, but access/label/unit mismatch needs investigation |

Read [PROJECT_STATE.md](PROJECT_STATE.md) for exact source provenance, other candidates and next gate. Preserve earlier [medical dataset screening](research/dataset-candidates.md) as **historical evidence**, not current selection guidance.

## 4. Research questions to keep after data freeze

- Raw versus justified cleaned text: are signatures, replies, boilerplate or OCR noise helpful/harmful?
- Count features versus TF-IDF for relevant text.
- All versus selected features; explain accuracy/dimensionality tradeoff.
- With versus without justified training-only imbalance mitigation; evaluate minority classes.
- Simple versus regularized models; training/validation generalization gap.

These are **proposed comparisons**, not findings; adapt to the final corpus.

## 5. Phase plan and reproducibility

**Active Phase 1:** Enron corpus is chosen. Validate five-class cohort (Business, Personal/Social, Logistics, Employment, Document editing), exact duplicate/annotation conflicts, source checksum and independent split feasibility. Run P1.7 in the existing Drive Colab; no training yet.

**Future phases:** dataset theory/EDA → quality and safe split → features/selection → ≥2 predictive algorithms and balancing → evaluation/overfitting → complete graded Colab notebook. Detailed [phase roadmap](research/email-classification-roadmap.md) is **provisional** until the dataset/unit/label definition is frozen.

**GitHub notebook:** [notebooks/email_classification.ipynb](notebooks/email_classification.ipynb), updated and committed *each phase* with copy-paste-friendly numbered cells; the existing Drive Colab holds actual executions. Keep one filename, no raw records published.  
**Working Colab Drive copy:** [saved Drive notebook](https://colab.research.google.com/drive/1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj); GitHub and Drive are separate copies, and saved outputs are not a live kernel.  
**Collaboration protocol:** [research/colab-workflow.md](research/colab-workflow.md). Prefer an incremental cell update over rerunning all previous analyses. Preserve results, notebook formatting and source credentials carefully.

## 6. Source hierarchy and cleanup policy

- Primary task source: `Project.pdf`; future business source: `Cahier_des_charges_Module_Indexation_Emails_DentalFlow (1).docx`.
- Course source router: [.agents/skills/INDEX.md](.agents/skills/INDEX.md), with original PDF page references; these PDFs are not in this public repo.
- **Now that the academic corpus is selected:** keep past medical-first dataset debates in historical `research/` for provenance only; do not make them active again. The notebook is the only file routinely updated each phase; core project-state files change only on significant milestones. Avoid filename suffixes and needless repetition.
