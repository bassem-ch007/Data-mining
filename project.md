# Data Mining — Dataset Selection and Academic Project

> **Status (2026-12-08): NO DATASET FROZEN.** Email-purpose classification with UC Berkeley Enron is an **academic fallback**, not a match for the desired medical data. The first Enron Colab audit completed, but clinical-source suitability failed. For a reliable new-session handoff, **read [PROJECT_STATE.md](PROJECT_STATE.md) first**.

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

**Current selection: NOT FROZEN.** Phase 1 initial read-only Enron audit in the saved Drive Colab: **1,702** emails, **207** multi-genre cases, **111** exact-content duplicates beyond the first instance, **66** missing subjects. Single-substantive-genre count **1,456 before dedup**, with strong class skew (personal only **30**). Original source/ZIP mirror equivalence, annotation resolution and independent split not established. See [detailed observed audit](research/berkeley-enron-audit.md).

| Candidate | Ground truth and unit | Practical outcome |
| --- | --- | --- |
| UC Berkeley annotated Enron | 1 authentic **corporate email** per row, coarse genre | **Academic fallback only**; fails preferred medical source |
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

**Active Phase 1:** verify a medical-domain source, faithful labels, usable independent samples, privacy and non-confounded split. Freeze only when evidence supports it. Do not train a classifier or claim transfer now.

**Future phases:** dataset theory/EDA → quality and safe split → features/selection → ≥2 predictive algorithms and balancing → evaluation/overfitting → complete graded Colab notebook. Detailed [phase roadmap](research/email-classification-roadmap.md) is **provisional** until the dataset/unit/label definition is frozen.

**GitHub notebook:** [notebooks/email_classification.ipynb](notebooks/email_classification.ipynb), kept under one filename across Git commits, with no raw records published.  
**Working Colab Drive copy:** [saved Drive notebook](https://colab.research.google.com/drive/1jSpDoVnMwD_Yo5kqf6W0ZO8RSnd0W8Xj); GitHub and Drive are separate copies, and saved outputs are not a live kernel.  
**Collaboration protocol:** [research/colab-workflow.md](research/colab-workflow.md). Prefer an incremental cell update over rerunning all previous analyses. Preserve results, notebook formatting and source credentials carefully.

## 6. Source hierarchy and cleanup policy

- Primary task source: `Project.pdf`; future business source: `Cahier_des_charges_Module_Indexation_Emails_DentalFlow (1).docx`.
- Course source router: [.agents/skills/INDEX.md](.agents/skills/INDEX.md), with original PDF page references; these PDFs are not in this public repo.
- **Before dataset freeze:** keep prior candidate research and implementation plans, but label obsolete hypotheses historical; avoid copying their entire contents into new sessions.
- **After dataset freeze:** remove/archive obsolete active-task noise, preserve evidence and the winner's reproducible record, and update the authoritative handoff and notebook without suffix filenames.
