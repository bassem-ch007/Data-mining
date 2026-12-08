---
name: dm-foundations
description: Use when interpreting the Data Mining assignment, defining a research problem, identifying data/task types, separating descriptive from predictive work, or structuring a KDD/CRISP-DM study. Source-backed overview and introduction.
---

# Skill: Data Mining Foundations and Research Framing

**Purpose:** Translate the academic assignment and the DentalFlow case into a defensible Data Mining question before selecting methods. This is a study/reference skill, **not** an instruction to train models.

## Authoritative course sources
- [`01 Course overview(1).pdf`](../../../course/01%20Course%20overview(1).pdf) — 5 PDF pages. Course outline on **PDF p.2**, objectives on **p.3**: intro, EDA, dimension reduction, descriptive, predictive, visualization.
- [`02 Introductory chapter(1).pdf`](../../../course/02%20Introductory%20chapter(1).pdf) — 38 PDF pages. KDD **PDF pp.9–16 (slides 14–21)**; data structures **pp.18–21 (slides 23–26)**; descriptive/predictive tasks **pp.22–25 (slides 27–30)**; KDD vs ML **pp.26–27 (slides 31–32)**; CRISP-DM **pp.28–34 (slides 33–39)**.
- Supporting course: [`3 Exploratory data analysis(1).pdf`](../../../course/3%20Exploratory%20data%20analysis(1).pdf) **PDF pp.3–5 (slides 46–48)** clarifies datasets, attributes, labels. Do not duplicate full EDA content here.
- Separate authorities: [`Project.pdf`](../../../course/Project.pdf) (academic rubric) and `Cahier_des_charges_Module_Indexation_Emails_DentalFlow (1).docx` (business case); consult their actual source text for precise requirements.

## Core concepts from the lectures
- Data Mining seeks valid, novel, useful, understandable patterns; **KDD is an iterative process**, not synonymous with training a classifier.
- KDD flow: raw data → preprocessing → selecting target data → transformation → data mining → evaluation/representation → knowledge; loop back if evidence demands it (02 p.11).
- The course distinguishes structured, semi-structured and unstructured data (02 p.18) and treats text/sequences as data whose structure must be considered (02 p.20).
- **Descriptive tasks:** understand/characterize data and discover similarities or groups. **Predictive tasks:** infer labels or other outcomes from observations; do not pretend that describing distributions alone fulfills prediction (02 pp.22–25; 01 p.3).
- CRISP-DM starts from **business understanding**, then data understanding, data preparation, modeling, evaluation and deployment; the *academic* project need not implement a deployed service (02 pp.28–34).
- The course notes both waterfall and agile CRISP-DM arrangements, so iterations are legitimate (02 pp.33–34).

## How to use this skill
1. Separate **domain/business problem** from **academic task** and **future product aspirations**.
2. Define the observation unit *before* classes: email vs attachment vs report vs event. Do not mix units in a single prediction table.
3. Identify what is known at decision time and avoid post-outcome variables.
4. Choose candidate target labels **only if ground truth can be collected**. Unlabeled data supports descriptive analysis but not ordinary supervised classification evaluation.
5. Write one falsifiable question: *Which justifiable data preparation methods improve generalization for the chosen task?*
6. Tie every planned technique to a required academic deliverable; no forced noise smoothing, balancing, PCA or deep learning.

## DentalFlow-specific implications (design hypothesis; not claims from the course)
The business specification concerns emails from **medical analysis laboratories and radiology/imaging centers**; it includes relevance classification, acknowledgment/follow-up distinction, sender detection, multilingual content and safe human fallback. Supplier invoices and price cards are excluded from the initial scope. A small routing/document-family classifier is only a **candidate academic task** pending labeled data. Patient identification or clinical judgment is not a permissible shortcut for this project.

## Decision output to record
- Source and license; exact unit of analysis; proposed labels; whether class definitions overlap; target availability; evidence for using descriptive and predictive methods; data privacy; expected split strategy; what remains an unverified hypothesis.

## Links / overlap
- [EDA and data understanding](../dm-eda/SKILL.md) — **overlap 2/3**: data types, label definitions and initial investigation.
- [Data quality and cleaning](../dm-quality/SKILL.md) — **overlap 1/3**: KDD preprocessing and iterative quality improvement.
- [Feature engineering](../dm-features/SKILL.md) — **overlap 1/3**: KDD transformation and high-dimensional data.
- [Skill index](../INDEX.md) — authoritative entrypoint and source priority.

## Boundaries and gaps
These introductory PDFs do **not** teach detailed SMOTE, cross-validation, model scoring, or specific prediction classifiers. Record these as gaps until later professor lectures or clearly labeled external resources arrive. No direct patient data should enter a public repository.
