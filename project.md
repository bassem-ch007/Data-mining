# Data Mining × DentalFlow — Interim Project Plan

> Status: planning / source intake. Version: 0.1 (2026-12-08). This is the working navigation and decision document, **not** a frozen ML solution.
>
> Current rule: **Do not train, fine-tune, generate synthetic training data, deploy, or choose a final model yet.** Wait for the course documents and complete dataset feasibility analysis first.

## 1. Purpose and two separate scopes

### Academic project (authoritative: Project.pdf, FIGL-3, 2026/2027)
Apply a justified theoretical/practical Data Mining methodology and submit an organized **Google Colab notebook**. The assignment grades:
- Context study and feature/data descriptions (2 points).
- Quantitative and qualitative exploratory data analysis (3 points).
- Data-quality diagnosis and justified treatment (3 points).
- Necessary feature selection procedures with justification (3 points).
- Predictive task definition and at least two algorithms **per chosen task** (1 point).
- Suitable feature transformation and balancing **if needed** (2 points).
- Prediction evaluation with suitable metrics (1 point).
- Detect and mitigate overfitting (2 points).
- Notebook organization, explanations, figures, tables and reproducibility (3 points).

The academic deliverable **does include predictive model experiments eventually**. In this **current planning phase** there is no training or model generation.

### Business context (authoritative: Cahier_des_charges_Module_Indexation_Emails_DentalFlow (1).docx)
DentalFlow manages dental/orthodontic patient records. Its email-indexation module ingests messages and attachments from **medical analysis laboratories and medical imaging/radiology centers**, extracts information, identifies source/patient, normalizes data, applies confidence/quality checks, and routes uncertain cases to human validation.

Relevant functional requirements and sections:
- EF-07: unrelated/spam/unsupported emails must be flagged or excluded without blocking processing.
- EF-08 to EF-10: source laboratory/radiology-center recognition, including new senders.
- EF-11 to EF-13: separate result-bearing messages from acknowledgments/follow-up, remove irrelevant boilerplate.
- EF-14 to EF-17: heterogeneous attachments and OCR for scanned documents.
- EF-18 to EF-21: robustness to unfamiliar layouts and safe manual fallback.
- EF-22 to EF-25: French / Arabic / English and mixed-language documents.
- EF-26 to EF-29: patient matching with safe handling of ambiguity.
- EF-33 to EF-36: confidence, configurable review thresholds, manual corrections.
- Section 9: medical confidentiality; sections 11 and 15: quality and acceptance criteria.

**Boundary correction:** supplier invoices, commercial price lists and generic business-document indexing are **outside the initial DentalFlow scope** (section 3.2). Medical claims, diagnosis, patient matching and clinical decision-making are **not** targets of this academic classifier.

## 2. Current research hypothesis (provisional)

Study whether lightweight, explainable classification of *medical-result email/document types* can benefit from principled EDA, feature transformation, feature selection, class-imbalance handling, cross-validation and overfitting controls.

Research focus: **How do preprocessing and feature-selection choices affect generalization, especially for minority categories and unseen sources/layouts?**

Potential future use: a small optional classifier before the DentalFlow extraction/human-validation stages. It would **suggest a route**, never directly attach a record to a patient or authorize a medical action.

## 3. Candidate prediction units and labels — NOT frozen

Choose **one prediction unit** before choosing datasets; mixing units creates invalid labels:
- **Email-level**: classify a message (potentially with attachment metadata or extracted text).
- **Document-level**: classify one attachment or OCR-extracted report. A single email can contain multiple documents.

Two candidate tasks:
1. **Document-family classification** (preferred *if labeled data exists*): laboratory analysis result / radiology-imaging report / out-of-scope document.
2. **Email-triage classification** (fallback *if appropriate email labels exist*): result-bearing laboratory message / result-bearing radiology message / acknowledgment or follow-up without result / unrelated message.

Unknown or low-confidence inputs should trigger a **review/abstain policy**; this is not automatically a properly labeled training class. Source/sender recognition, language detection and patient matching may be later separate tasks, not extra labels forced into one classifier.

Data requirements: representative labeled examples per class, text or sensible numerical metadata, traceable provenance/usage rights, no sensitive patient identifiers, enough samples for meaningful splits and minority-class validation. Evaluate genuine mixed-language examples only if they are present. Do not assert French/Arabic generalization from English-only training.

## 4. Dataset-selection gate (no final decision before course review)

For each candidate dataset collect: original publisher/link, license/access conditions, original purpose, exact row count, prediction unit, labels and prevalence, per-class counts, text/metadata fields, missing values, duplicates, length/feature skew, possible group or template IDs, language distribution, document-source overlap, privacy risk, and approximate Colab/CPU cost.

Candidate **families to research**, not approved datasets:
- Public de-identified medical report datasets with genuine report-family labels; check whether lab and radiology labels really exist and whether access is permissible.
- Public document/email datasets with relevance labels; verify whether the labels actually correspond to laboratory/radiology messages.
- Permissioned or fully de-identified samples from DentalFlow partners *only after formal authorization*, if available.
- Synthetic/mock reports **only** for parser or integration tests, **not** as evidence of real-world model accuracy.
- Generic commercial invoice datasets are not primary candidates for the DentalFlow-aligned task.

Dataset can be rejected if it lacks credible labels, makes template/source leakage unavoidable, is heavily generated and unrepresentative, or cannot be used legally. If no suitable data exists, reconsider the prediction task instead of inventing an artificially convenient dataset.

Selection criteria: clinical-domain fit, label integrity, actual data-quality opportunities, usable minority-class size, honest generalization test, reproducibility, privacy/license and modest compute.

## 5. Methodology (academic stages; implementation later)

### Stage 0 — Context & source register
- Read assignment and DentalFlow requirements; build the problem statement and data dictionary.
- Read professor's lecture/TD documents **one by one**, preserve course definitions and distinguish them from external methods.
- Freeze an auditable source register, unresolved questions and terminology.

### Stage 1 — Dataset collection and description
- Choose prediction unit, label taxonomy and sample provenance.
- Record shape, column definitions, label frequencies, privacy/license, language, source/template families and class representation.
- Write a brief theoretical context study.

### Stage 2 — EDA / descriptive knowledge
- Quantitative: missingness, duplicates, class proportions, word/document lengths, frequency distributions, feature skew, outliers, relationships and redundancy.
- Qualitative: representative *de-identified* examples, wording/layout variability, boilerplate, language/source differences, OCR noise.
- Interpret what each observation means; do not perform transformations only because a technique appears in a course.
- Basic raw-data inventory may describe the source dataset; all **fitted** preprocessing/feature selection and model-driven choices use training data only.

### Stage 3 — Leakage-resistant split and data-quality treatment
- Reserve **one untouched test set** before fitted cleaning, vectorization, scaling, feature selection, balancing and tuning.
- Prefer grouping by message thread, document template, sender/source or near-duplicate cluster when possible; keep related examples in one split.
- Stratify if compatible with groups and the target; document constraints.
- Fit imputation, normalization and filtering on training folds; apply learned transformations to validation/test without refitting.
- Investigate removal vs retention of outliers and redundant/correlated features rather than assuming deletion always helps.

### Stage 4 — Feature engineering
- For text: compare simple word/count representations, TF-IDF and possibly compact hand-engineered metadata features.
- Consider document length, token counts, language/script indicators and OCR-quality proxies if actually available; examine skew and appropriate transformations for numerical metadata.
- Compare justified selection methods (e.g. chi-square / mutual information; a wrapper or embedded method only where feasible). Feature extraction is distinct from feature selection.
- Sparse text is not ordinary continuous tabular data: avoid blanket standardization, naive SMOTE on TF-IDF and unjustified normality assumptions.

### Stage 5 — Predictive experiments (LATER; not part of this planning step)
- Use at least two justified algorithms for each chosen task. Possible *future candidates*: Multinomial Naive Bayes, Logistic Regression, Linear SVM. Final choice must follow course review and dataset inspection.
- Compare a reproducible baseline with controlled preprocessing/feature-selection changes.
- Consider class weighting, random oversampling and other resampling **only inside training folds**, and only if suitable for the representation.
- Track per-class precision/recall/F1, macro-F1, confusion matrix, accuracy as secondary, calibration/abstention when appropriate.
- Evaluate training vs validation gaps, regularization/complexity and learning curves; test exactly once after final selection.

### Stage 6 — Interpretation, notebook and limits
- Explain which features contribute to predictions and where errors concentrate (especially minority classes, unfamiliar sources/languages).
- State dataset limitations, leakage controls and uncertainty honestly.
- Produce the **Colab notebook** with Markdown rationale, code, plots, tables and final conclusions.
- Optional future research: XAI, model packaging, runtime latency, on-device deployment, generative AI, fine-tuning and integrated DentalFlow routing. **Not current deliverables.**

## 6. Execution environments

- Official academic artifact: **Google Colab notebook**.
- Optional local exploration: Windows/WSL2 on RTX 4050 Laptop 6 GiB VRAM; CPU-friendly scikit-learn pipelines are the default. Do not require GPU for baseline classical ML; use GPU only when justified and after measuring memory.
- Reproducible seeds, library versions, split strategy, dataset source/checksums, notebook outputs and metrics are essential.
- Never push real patient data, private emails, credentials or sensitive documents to this **public** repository or public Colab artifacts.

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

## 8. Current milestone — Stage 1 dataset feasibility (2026-12-08)

- **Completed:** Academic `Project.pdf` and DentalFlow business requirements understood; 9 uploaded lecture PDFs consolidated into 4 linked Agent Skills with a source/page-index and collision map in [the skills index](.agents/skills/INDEX.md). Course PDFs are source authority; they were not published to the repository.
- **Research record:** [dataset-candidates.md](research/dataset-candidates.md) contains a sourced feasibility matrix. Primary current leads: credentialed MIMIC-IV-Ext result blocks and synthetic Meddies PII (not representative of real clinical documents). **MTSamples was audited on 2026-12-08 and rejected as the primary document-type training dataset** because 2,147 distinct transcriptions appear under multiple specialty labels (4,756 records); retain it only as an EDA/label-quality example. See [the audit](research/mtsamples-audit.md).
- **Key finding:** No verified single *unrestricted authentic* dataset currently matches laboratory/radiology result **emails**, out-of-scope/follow-up messages, and three-language handling. Do not claim task transfer without validating the data.
- **Unfrozen:** Prediction unit (email/document/result passage), exact class taxonomy, dataset, data split. No baseline experiment, balancing, model training, fine-tuning or deployment performed.
- **Next decision gate:** Audit Meddies `document_type` labels, real-vs-synthetic provenance, per-language class counts, template repetition and license; independently verify the advertised medical OCR corpus; determine whether any authentic ethically usable lab/radiology document corpus exists. Agree on a valid task/dataset only after those checks.
- **Future academic phase after approval:** read-only EDA → leakage-resistant split → justified cleaning/feature engineering/resampling on training folds → at least two algorithms, validation, overfitting study → final Colab notebook with explanations/figures.
