# Project requirements — fixed contract

> **Source authority:** [`course/Project.pdf`](course/Project.pdf), Hasna NJAH, Data Mining, FIGL-3, academic year **2026/2027** (three pages). The **professor's requirements and point allocations below must not be silently changed**. This file is a stable specification, not a status report.

## 1. Professor's assignment (20 points)

The professor asks us to collect **a dataset of our choice** and apply an appropriate theoretical and practical data-mining methodology, culminating in a **Google Colab notebook** containing supported answers, figures, tables, analyses and justifications.

| Required work, faithfully paraphrased from `Project.pdf` | Points |
| --- | ---: |
| Brief theoretical study enabling correct understanding of the project context | 1 |
| Dataset description and explanation of the features' meaning | 1 |
| Quantitative **and** qualitative data understanding (exploratory data analysis, as seen in chapter 2) | 3 |
| Diagnose and handle dataset quality problems (e.g., missing values, outliers, duplicates), explaining and justifying methods | 3 |
| Determine and apply necessary **feature-selection** procedures/algorithms, with justification | 3 |
| Define relevant predictive task(s) and **name at least two algorithms for each** | 1 |
| Apply necessary feature transformation and **balancing if needed** to prepare predictive inputs | 2 |
| Evaluate predictive algorithms with appropriate metrics | 1 |
| Detect overfitting and take measures to handle it | 2 |
| Organize the Colab notebook and present answers supported by figures, tables, justifications and analysis | 3 |
| **Total** | **20** |

The assignment discusses **feature transformation**, **selection**, and **extraction** as distinct strategies. It does not require a deployed system or medical data. Any additional EDA/quality steps should be motivated by evidence, rather than added mechanically.

## 2. Fixed academic scope chosen for this project

- **Dataset:** UC Berkeley annotated **Enron workplace email** subset, authentic historical corporate correspondence; this dataset source is selected for the academic project.
- **Problem (Option B):** classify an email's **content/purpose (coarse genre)**. **Do not** classify senders or invent lab/radiology labels.
- **Observation unit:** one distinct email; attachments are not a second mixed unit of analysis.
- **Target plan:** five-purpose taxonomy, provisional until exact cohort audit: Business (1.1), Personal/Social (merge 1.2 and 1.3), Logistics (1.4), Employment (1.5), Document editing (1.6). Exclude/justify ambiguous and empty categories.
- **Research question:** How do justified text cleaning, feature representation/selection, class-balance measures and model complexity influence generalization to unseen emails?
- **Limit:** experiments concern historical corporate emails. No claim of medical-report accuracy or direct transfer to DentalFlow.

The **corpus/task choice is frozen**. The exact usable five-class rows and group-safe evaluation split are **not yet frozen**; see [CURRENT_STEP.md](CURRENT_STEP.md). Academic work must still test and report provenance, label quality, missingness, duplicates, class independence and leakage.

## 3. Academic method and presentation constraints

- Use the actual course sources through [.agents/skills/INDEX.md](.agents/skills/INDEX.md); name outside methods (e.g., TF-IDF, text-specific classifiers) as external techniques rather than invent lecture attribution.
- State each method's purpose, assumptions, evidence, alternatives, results and limitations. Distinguish **observed results** from provisional hypotheses or intended experiments.
- Use data-safe evaluation: split at appropriate duplicate/thread groups where possible; learn vocabulary, transformation, feature selection, balancing and tuning **only from training data**. Keep final holdout untouched until the selected model is fixed.
- Real correspondence needs privacy-aware handling. Avoid committing raw email content, addresses, archives or sensitive excerpts to public GitHub.
- The notebook must be a coherent stand-alone academic report with professional headings, narratives, code, figures, tables and interpretations—**no collaborator messages, internal TODO chatter, workflow or Git/Drive handoff instructions inside the professor-facing artifact**.

See [PLAN.md](PLAN.md) for implementation stages; it is a plan, not a substitute for these fixed requirements.
