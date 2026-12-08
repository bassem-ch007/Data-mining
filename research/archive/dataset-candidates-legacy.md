# Dataset Feasibility — DentalFlow-Aligned Data Mining Project

> **HISTORICAL CANDIDATE RESEARCH — 2026-12-08:** The academic Enron alternative was executed and rejected **as the primary medical-domain dataset**. A medical-first source search is active again, but **NO DATASET HAS BEEN FROZEN**. This file is a historical feasibility register, not the current decision or the next action. See [PROJECT_STATE.md](../PROJECT_STATE.md). Previous pivot note follows for traceability.
>
> **EARLIER INTERIM PIVOT — 2026-12-08:** This document preserves our **historical medical document dataset search**, not the current primary academic dataset decision. The academic project now studies **authentic email-purpose/coarse-genre classification**; **UC Berkeley's annotated Enron subset is the primary provisional candidate**. This does NOT claim transfer to real laboratory/radiology email classification. For current phases and acceptance gates see [email-classification-roadmap.md](email-classification-roadmap.md) and [project.md](../project.md). The previous clinical corpus findings, including the MTSamples rejection, remain valuable historical evidence. **Next gate:** audit the Berkeley original `.txt`/`.cats` archive, label overlap, per-class independent counts, duplicates, bias, privacy, and split feasibility before freezing a dataset.\n\n**Status:** Stage 1 research screening / NOT a dataset decision. **MTSamples audited; rejected as a direct document-family training source.**  
**Checked:** 2026-12-08  
**Source priority:** `project.md` → `.agents/skills/INDEX.md` → EDA/quality/features skills → professor PDFs → publisher dataset cards and primary sources.

## 1. The task to select (not yet frozen)

The DentalFlow business specification concerns inbound **medical laboratory analysis and radiology/imaging results** from emails/attachments. It also requires ignoring irrelevant emails (EF-07), distinguishing messages with actual results vs acknowledgments (EF-13), handling variable layouts (EF-18–21), and French/Arabic/English mixed inputs (EF-22–25). The academic assignment requires **EDA, quality remediation, feature selection, future predictive experiments (2+ algorithms per task), assessment and overfitting** in a Colab notebook.

Candidate **unit of observation**, to decide *before* labeling:
- **Medical document** (attachment's OCR/native extracted text): candidate target `laboratory_result` / `radiology_report` / `other`.
- **Email** (body/subject/attachment metadata): `lab_results_email` / `radiology_results_email` / `acknowledgment_or_followup` / `unrelated`.

These are **project-derived design candidates**, not preexisting labels in any dataset below. A dataset labeling clinical specialty, patient findings, PII spans or medical-note sections is *not* automatically valid training data for either target.

**Do not confuse**: (a) lab analysis report vs Lab Medicine–Pathology *specialty*, (b) a report vs a passage of a discharge summary, (c) diagnosis/clinical finding classification vs document type, or (d) synthetic labels vs deployment quality.

## 2. Evidence-based candidates and decision gates

### A — MTSamples / Medical Transcriptions — accessible academic FALLBACK

- **Official sample provider:** https://www.mtsamples.com/ ; Radiology https://www.mtsamples.com/site/pages/browse.asp?type=95-Radiology ; Lab Medicine–Pathology https://www.mtsamples.com/site/pages/browse.asp?Type=92-Lab+Medicine+-+Pathology
- **Dataset wrapper / downloadable table:** https://huggingface.co/datasets/tchebonenko/MedicalTranscriptions ; Kaggle metadata https://www.kaggle.com/tboyle10/medicaltranscriptions/metadata
- **Reported size:** around 5k rows; **columns:** medical_specialty, transcription, sample_name, description, keywords (wrapper viewer).
- **Key class counts from MTSamples category pages:** Radiology **273**, Lab Medicine–Pathology **8**. Counts can vary among mirrors and derived versions; **verify counts in the exact dataset revision we choose**.
- **Prediction task actually supported:** **medical-specialty classification**, perhaps radiology vs selected other specialties. **Cannot honestly claim** a statistically robust lab-report class from 8 Pathology samples; pathology specialty does not equal clinical lab-result document type.
- **Academic opportunities:** severe multi-class imbalance, text length variation, duplicate/similar medical notes, high dimensional sparse vocabulary, source/section boilerplate, feature selection, classification baselines, minority-class precision/recall.
- **Risks:** repeated/overlapping notes, disease/procedure phrases trivially identifying a specialty, source scraping and terms, US clinical English only, no email metadata, no dental/lab/radiology email family equivalence.
- **Licensing:** Kaggle reports CC0 for its distribution; upstream transcriptions originate on mtsamples.com. **Check upstream terms and redistribution permissions before copying text**. Never publish raw snippets unless permitted.
- **Verdict:** **shortlist for academic demonstration only**; future DentalFlow integration requires representative, authorized training/validation samples.

> **2026-12-08 audited outcome:** The complete CSV at Git blob `8e0707a57b9c3d368b28a6be08db76b32fea988e` has **4,999** rows and **40** label values, but **2,147 normalized transcription texts are cross-listed under multiple specialties, spanning 4,756 records**; **33** transcriptions and **1,149** keyword fields are missing. Thus the row-level label is not naturally mutually exclusive; a random row split would leak source text. **Reject as primary lab/radiology document-family classifier**, retain only as a quality/EDA case study or an explicitly redefined multilabel academic task. See [full read-only audit](mtsamples-audit.md). The earlier generic “shortlist” status is superseded by this finding.
>
### B — MIMIC-IV-Ext MIMIC Note Extract v1.0 — strongest semantics but RESTRICTED

- **Publisher:** https://www.physionet.org/content/mimic-iv-ext-note-extract/1.0/
- **Why relevant:** `pertinent_results.csv` carries extracted passages from discharge summaries with result categories **LABORATORY_RESULTS**, **IMAGING_STUDY**, **MICROBIOLOGY_RESULTS**, **PATHOLOGY_REPORT**, etc.
- **What it actually labels:** **a passage/result block within a discharge summary**, not an emailed lab report or original standalone imaging report.
- **Scale:** hundreds of thousands of underlying admissions; must inspect passage-level per-class frequencies and sample provenance **after permitted access**.
- **Access:** PhysioNet **Credentialed Health Data License**; user account/credentialing/DUA required. No public GitHub upload of data, even if deidentified. Research must comply with all terms and applicable privacy rules.
- **Academic relevance:** rich class labels, natural variability, class frequencies, passage lengths, textual feature selection, grouping by patient/admission, leakage-risk studies.
- **Risks:** block extraction method/source label noise, repeated passages, English-only US hospital text; clinical and task mismatch; not immediately accessible.
- **Verdict:** **conditional candidate only if access is permitted and practical**. Do not route DUA-restricted text to public notebooks or services without authorization.

### C — MIMIC-IV-Note v2.2 — RESTRICTED related comparator

- **Publisher:** https://www.physionet.org/content/mimic-iv-note/2.2/
- **Data:** radiology notes and discharge summaries (not a ready three-class lab/radiology/other email dataset).
- **Access:** credentialed PhysioNet, DUA.
- **Verdict:** useful background/reference, **not an immediate academic choice**.

### D — Meddies PII — closest names, SYNTHETIC (NOT preferred primary evidence)

> **Additional publisher-card inspection, 2026-12-08:** The 17 public language configurations include `english` (**47,744 rows**) and `french` (**49,757**), **but not Arabic**. The `raw` text and coarse `document_type` field are distinct from the **actual primary PII extraction label**, which is a seven-entity JSON taxonomy; `document_type` is a generated conditioning attribute and could be repurposed only with clearly stated methodology. Language-specific configurations report 16 document types and 10 text formats, including `LAB_RESULT` and `IMAGING_REPORT`. License is `cc-by-nc-4.0`; no automatic use in future commercial DentalFlow integration. Counts for selected document types and template/source group independence remain **unverified**. Official card: https://huggingface.co/datasets/Meddies/meddies-pii .
>


- **Dataset card:** https://huggingface.co/datasets/Meddies/meddies-pii
- **Labels include:** `LAB_RESULT`, `IMAGING_REPORT` and other document types in multilingual **synthetic** clinical/administrative text.
- **Many configs and overlapping derived splits:** never sum reported sizes or assume all train/eval/test configs independent. May contain diagnostic label cues in heading/templates.
- **License shown:** **CC BY-NC 4.0**, and publisher explicitly warns about commercial-use arrangements.
- **Pros:** document-type labels aligned semantically with our candidate classes; French subset; controlled document-format/length variability; no need for private clinical emails.
- **Cons:** generated texts, not evidence of real hospital layout/distribution or patient-email relevance; no verified Tunisia-style Arabic/French bilingual subset; artificially controlled labels and templates may drive deceptively high scores.
- **Verdict:** **possible optional controlled/synthetic comparison or integration test**, not a primary claim about real-world generalization or an automatic choice for training. Requires explicit user agreement on synthetic data in the academic study.

### E — MedSecId — annotation access ≠ raw notes access

- **Paper:** https://aclanthology.org/2022.coling-1.326/
- **Annotations:** https://zenodo.org/records/14736865
- **Replication repository:** https://github.com/uic-nlp-lab/medsecid
- **Data:** 2,002 MIMIC-III notes annotated for clinical-section identification, not independent laboratory/radiology email document categories. Repository requires **MIMIC-III NOTEEVENTS.csv** to reproduce text parsing.
- **Verdict:** **not suitable as immediate ready-to-classify document corpus** without restricted base data.

### F — Medical OCR benchmark (research lead only)

- **Claimed dataset:** https://github.com/DrAbdulmalek/medical-ocr-ground-truth/blob/main/DATASET_CARD.md
- **Card claims:** 10,000 page transcriptions, English/Arabic, medical domain and document-type fields.
- **Unverified:** actual downloadable dataset, per-class counts/availability, whether real/synthetic, dataset rights/quality, and whether it provides document-family labels rather than specialty labels.
- **Verdict:** **unverified lead**; do not choose from a dataset card alone.

### G — Authorized DentalFlow partner data — best task match, currently unavailable

- **Source:** business specification Section 14 Phase 1 recommends collecting representative authentic emails from existing lab and radiology partners across French/Arabic/English.
- **Critical conditions:** explicit organizational approval, lawful use, appropriate de-identification, retained grouping by source and document, secure environment, strict access, no public repo/Colab upload of sensitive data.
- **If available:** strongest later out-of-sample benchmark for practical transfer; can also support eventual labeling and human-review task design.
- **Verdict:** **ideal future external validation**, **not assumed to exist**.

## 3. Feasibility scorecard (qualitative; NOT measured statistics)

High = closer to academic + DentalFlow goal; 'restricted'/'synthetic' are constraints, not penalties for technical quality.

| Candidate | Medical lab-vs-radiology semantics | Accessible now | Natural labeled imbalance | Realistic deployment transfer | Provisional result |
| --- | --- | --- | --- | --- | --- |
| MTSamples | **Partial** (specialty != report type) | Likely (confirm upstream rights) | Yes; lab class only 8 in original | Low | **EDA-only / proxy after task redefinition** |
| MIMIC-IV-Ext Note Extract | **Partial-high** (result passages) | No; credentialing | TBD | Medium-low | **Access gate** |
| MIMIC-IV-Note | Partial (radiology vs discharge) | No; credentialing | TBD | Low | Restricted comparator |
| Meddies PII | **High label-name match**, synthetic | Yes under NC terms | TBD; verify slices | Low | Controlled comparison only |
| MedSecId | Low (section labels) | Not full note text | TBD | Low | Not primary |
| Medical OCR Ground Truth | Unknown | **Unverified** | Unknown | Unknown | Investigate |
| Authorized partner samples | High | Not established | Unknown | High if representative | Future validation |

**No justified primary-dataset winner yet.** The MTSamples raw-label audit makes it unsuitable as the direct lab/radiology document-type classifier, although valuable for demonstrating label leakage and redundancy. If an approved real corpus is unavailable, decide explicitly whether the academic experiment should use (a) available **medical-specialty** classification as a methodological proxy or (b) a carefully qualified **synthetic document-type** experiment. Don't relabel 8 Pathology reports as though they represented a broad lab-result class.

## 4. Academic EDA/data-quality gate (no data modification yet)

Before choosing a dataset, collect publisher/terms/revision and run **read-only inventory** (no model fitting):
- n rows, exact column meanings, real vs generated status, nulls/invalid placeholders, duplicates/near duplicates, label counts, document lengths, language/script distribution, source/template groups;
- check if label leaks through `medical_specialty`, explicit headers, `keywords`, filename, metadata, source names, or document templates;
- inspect whether rare classes have enough **independent groups** for train/validation/test;
- check numerical metadata distributions (length, section count, OCR confidence if present) for true skew, **without inventing normality requirements**;
- avoid pre-split fitting, global feature vocabulary selection, global balancing, oversampling or tuned threshold selection;
- preserve a pristine holdout and fit transformations only inside future training folds; group split by author/source/template/thread/patient when possible.

The professor course skills:
- [Foundations](../.agents/skills/dm-foundations/SKILL.md)
- [EDA](../.agents/skills/dm-eda/SKILL.md)
- [Data quality](../.agents/skills/dm-quality/SKILL.md)
- [Feature engineering](../.agents/skills/dm-features/SKILL.md)

## 5. Current decision status after academic pivot (2026-12-08)

The medically oriented dataset screen above remains **historical** and is not the current academic training source. MTSamples remains rejected as the primary lab/radiology document-type classifier. Synthetic Meddies and restricted MIMIC cannot establish authentic incoming-email genre classification.

**Academic direction chosen:** authentic message-purpose classification, independent of deployment target. **Primary provisional dataset:** UC Berkeley annotated Enron email subset. No data freeze, label-resolution policy, training or evaluation yet.

**Immediate next action:** Phase 1 in [the active roadmap](email-classification-roadmap.md): obtain and audit original Berkeley `.txt`/`.cats`, verify per-class usable counts and annotation conflicts, assess duplicate/thread leakage and source terms, then record GO / REVISE / FALLBACK. If unsuitable, choose a genuinely labeled authentic-email alternative rather than fabricate lab/radiology categories.

## 6. Citation/source note

All links above point to public dataset publisher/distribution pages or primary papers, searched **2026-12-08**. Claims about MIMIC should prioritize PhysioNet; license/contents must be rechecked at use time. Counts on mirrors may differ, and sample counts in public descriptions are **not** substitutes for per-revision dataset profiling. The **original PDFs** and **DentalFlow cahier des charges** remain the authoritative task and domain sources, respectively.
