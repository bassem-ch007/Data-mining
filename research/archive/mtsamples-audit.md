# MTSamples: read-only CSV audit (2026-12-08)

**Status:** verified data-quality audit of one publicly accessible CSV copy. **Not a dataset freeze, training run, or evaluation of a classifier.**

## Provenance and reproducibility

- File inspected through the GitHub connector (read-only): https://github.com/ummadiviany/pds_final_projects/blob/main/data/medical_transcriptions/mtsamples.csv
- Repository: `ummadiviany/pds_final_projects`.
- **Blob SHA:** `8e0707a57b9c3d368b28a6be08db76b32fea988e` (fixes the exact inspected version).
- Original published dataset: MTSamples samples, rehosted at https://huggingface.co/datasets/tchebonenko/MedicalTranscriptions and Kaggle https://www.kaggle.com/datasets/tboyle10/medicaltranscriptions .
- Measurement method: parse full CSV including quoted multiline entries; trim whitespace; count missing strings among empty/NaN/null/none/?/n-a; for duplicate-text analysis lower-case and remove punctuation plus normalize whitespace, ignoring empty texts. **Near-duplicate semantic paraphrases were not assessed**.
- No source medical text or training artifacts have been committed to this public project repository.

## Dataset structure

- CSV records: **4,999** valid data rows, 6 columns (including unnamed original row index); 40 distinct `medical_specialty` values.
- Fields: unnamed index, `description`, `medical_specialty`, `sample_name`, `transcription`, `keywords`.
- Missing as parsed: `description` **6**, `medical_specialty` **0**, `sample_name` **0**, `transcription` **33**, `keywords` **1,149**.
- Nonempty transcriptions: **4,966**.
- Transcription character lengths among nonempty values: **median 2,667; p90 5,543; p99 9,827; maximum 18,425; minimum 11**.
- This is primarily English medical transcription text, **not** emails, OCR scans or Tunisian lab/radiology center documents. Language must still be verified if claiming multilingual coverage.

## Original specialty labels: selected counts (before excluding empty transcriptions)

| Specialty | Rows |
| --- | ---: |
| Surgery | 1,103 |
| Consult - History and Phy. | 516 |
| Cardiovascular / Pulmonary | 372 |
| Orthopedic | 355 |
| Radiology | 273 |
| General Medicine | 259 |
| Gastroenterology | 230 |
| Neurology | 223 |
| Dentistry | 27 |
| Lab Medicine - Pathology | 8 |
| Allergy / Immunology | 7 |
| Hospice - Palliative Care | 6 |

**Implication:** Class imbalance is genuine; Lab Medicine–Pathology (8) is far too small and semantically different from general routine lab-results documents. `Radiology` denotes specialty rather than a guaranteed original imaging-result email.

## CRITICAL: severe cross-label duplication (content-based)

Across 4,966 nonempty transcription rows:
- **2,355** distinct normalized transcription texts.
- **2,149** normalized-text clusters appear more than once.
- **4,760** rows occur in clusters containing >1 instance (some are within-label or across-label).
- **2,611** *extra repeated rows* beyond first occurrence across those clusters.
- **2,147** distinct normalized texts appear under **more than one specialty label**.
- **4,756** rows belong to those multi-label text clusters.
- Radiology: **273** nonempty rows / 273 unique within-category normalized texts, but **262** also appear under another specialty label.
- Lab Medicine–Pathology: 8 rows / 8 unique within-category texts, **7** also appear under another label.
- Dentistry: 27 rows / 27 unique within-category texts, **27** also appear under another label.

Common multi-label cluster pairs (distinct normalized transcriptions):
- Cardiovascular / Pulmonary + Surgery: **157**.
- Orthopedic + Surgery: **155**.
- Gastroenterology + Surgery: **140**.
- Cardiovascular / Pulmonary + Radiology: **68**.
- Neurology + Radiology: **54**.

**Interpretation:** Although the CSV presents **one label per row**, the same text is repeatedly cross-listed under several medical specialties. The original classification relation is substantially **multi-label**, or at least non-mutually-exclusive. Do not treat row-level `medical_specialty` as reliable ground truth for a mutually exclusive document-type classifier.

A random row-wise train/test split risks **massive text leakage**. Even a group split by normalized transcription cannot resolve fundamentally ambiguous *single-label* ground truth. If explored for teaching, consider a carefully redefined multi-label task or a single-label subset with documented exclusions, neither equivalent to laboratory-vs-radiology email routing.

## Suitability versus current academic/DentalFlow objectives

**What MTSamples does well:**
- EDA of categorical imbalance, missingness, duplicate and redundant entries; skew in document lengths; high-cardinality text features; label-integrity diagnostics and a challenging split decision.
- Good example of why quality checking should precede balancing and feature selection.

**What it cannot honestly establish:**
- Recognition of real lab-result vs radiology-result emails/attachments.
- Robustness to Tunisian French/Arabic/mixed-language lab/radiology communications.
- Generalization to unseen medical centers or document templates.
- Reliable three-class `lab` / `radiology` / `other` prediction by remapping specialty labels directly.

**Decision:** **Do not choose MTSamples as the primary DentalFlow-aligned document-classification dataset.** Retain as a **secondary academic EDA / label-quality case study** or controlled proxy *only if we change and explicitly name the task*.

## Recommended next step (still research only)

1. Seek directly documented **document-family labels**, not specialty or clinical diagnosis labels. Consider a synthetic labeled dataset only as a controlled academic experiment with a clearly separated real-world generalization limitation.
2. Verify the synthetic Meddies `document_type` categories, per-language class counts, licensing, and template-grouping if chosen for secondary inspection.
3. Investigate any permissible authentic lab/radiology result text (official/research publisher or explicitly authorized de-identified partner examples); do not assume access.
4. Compare with restricted MIMIC-IV-Ext result passages only if credentialed access is feasible and legally compliant.
5. Preserve original task specification, use grouped holds and implement fitted cleaning/feature selection only inside training folds **after dataset approval**.

**No model training / no balancing / no Colab notebook created in this step.**
