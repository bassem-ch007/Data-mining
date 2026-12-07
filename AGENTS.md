# Repository guidance for AI assistants

This is the **Data Mining × DentalFlow** academic knowledge repository.

## Start here — efficient context loading
1. Read [project.md](project.md) for scope, constraints, phase/status and unanswered decisions.
2. Read [.agents/skills/INDEX.md](.agents/skills/INDEX.md) to select the **one** most relevant skill by task.
3. Read that skill's `SKILL.md`; follow its related links only if the question crosses methodological stages.
4. Consult original professor PDFs (when available in project resources) for detailed formulas/figures and verified course page references.
5. Use external research only when source skills and originals do not answer the question, or when up-to-date claims/datasets need verification. Clearly label external research versus lecture content.

## Knowledge hygiene
- Keep concise, source-grounded notes rather than duplicating PDFs or every answer.
- Preserve exact PDF filenames, 1-based **PDF page** numbers and optionally printed lecture slide number.
- Assign each method a **primary owner skill**, cross-link when overlap is high, and update the overlap matrix.
- Do not merge different prediction units (email vs attachment) or assume missing target labels.
- Academic grading requirements are from `Project.pdf`, not from the business specification.
- Current project context is **DentalFlow laboratory/radiology result emails**, not generic commercial invoices.
- Splits, transformations, selection and balancing must be leakage-resistant when implementation starts.
- **Planning stage only**: no dataset frozen, training, model generation, fine-tuning, deployment or public patient data.
- When the user provides another course PDF, update appropriate skills and index; never silently overwrite authoritative definitions.

## Repository path conventions
- `project.md`: canonical plan and current status.
- `.agents/skills/INDEX.md`: concept-to-skill navigation and overlap matrix.
- `.agents/skills/<slug>/SKILL.md`: reusable domain skill with YAML frontmatter and page-cited methods.
- `research/` (later): dataset verification and external-source register.
- `notebooks/` (later): academic Colab deliverables.
- No copies of original professor PDFs or private DentalFlow records are committed to this public repository.
