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

## 7. Knowledge organization (to create progressively; do not generate empty files)

Current root: **project.md** = first stop for scope, progress and decision history.

When lecture material arrives, build:
- **knowledge/00-index.md** — small navigation: questions → course chapter/page → relevant step → external reference when needed.
- **knowledge/01-context-data.md** — dataset vocabulary, collection, feature meanings.
- **knowledge/02-eda-quality.md** — descriptive statistics, distributions, missingness, outliers, duplicates, justified preprocessing.
- **knowledge/03-feature-engineering.md** — transformation, selection, extraction, leakage precautions.
- **knowledge/04-predictive-evaluation.md** — algorithms, balancing, splits/CV, metrics, overfitting.
- **knowledge/05-dentalflow-mapping.md** — exact business requirements versus academic experiments, boundaries and future reuse.
- **research/dataset-candidates.md** — evidence-based dataset comparison, rejections and selection decision.
- **decisions.md** — dated decisions with motivation, alternatives and evidence (create when first decision is frozen).
- **notebooks/** — future Colab notebooks; do not create now.

Each knowledge page should be **concise and retrievable**, not a copy of full course files:
1. Purpose / stage and keywords.
2. Course-backed definitions, source filename, chapter and page.
3. When and *when not* to use the technique.
4. Hypotheses or decisions relevant to our dataset.
5. Small examples, metrics and pitfalls.
6. Clearly separate professor content from external research or our own engineering hypotheses.
7. Cross-link to adjacent stages and open questions.

**Source priority / retrieval protocol:**
1. Read this project.md and knowledge/00-index.md (once it exists).
2. Open the most relevant **specific** knowledge stage file, not every document.
3. If it answers the question, use it with original course references. If insufficient, inspect the **original** professor/source document.
4. For missing facts or up-to-date research, use web / academic papers and record URLs plus access dates. External research expands the course; it does not silently replace it.
5. Update the appropriate knowledge stage and decisions log only with verified, durable insights. Avoid dumping raw sources and redundant text.

## 8. Immediate next interaction — WAITING FOR COURSE PAPERS

When the user supplies the professor's course PDFs/TDs:
1. Process **one document at a time**, identifying chapters, terminology, techniques and professor-specific constraints.
2. Create/update its concise revision notes under the correct methodological stage with page references.
3. Maintain the index and cross-link requirements to lessons; avoid large mixed notes.
4. Identify methods that are mandatory, optional or unjustified for the future data.
5. Revisit dataset feasibility and scope **after** course digestion.
6. Only after agreeing on the dataset and experiment design, start the academic notebook / model training.

### Current state
- [Established] GitHub repository initially empty; this planning document is first persistent artifact.
- [Read] Academic Project.pdf and DentalFlow functional specification.
- [Provisional] Email/document classification is a candidate academic task, **not** a frozen dataset or label list.
- [Blocked by design] Course-material review, dataset choice, EDA coding, model training, fine-tuning and app integration.
- [Next input] Professor's course documents, supplied one by one.
