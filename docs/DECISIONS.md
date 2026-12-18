# Decisions

Record of the project's important decisions, with date and reason. The most recent ones go at the end of each section.

## Project

- **2026-12-14: code is in English.** Applies to files, folders, routes, tables and fields.
- **2026-12-18: everything is in English, including the docs and file names.** Only the chat with Claude stays in Portuguese. Changed from the 2026-12-14 rule, which kept docs in Portuguese. `PROJETO.md` became `PROJECT.md` and `DECISOES.md` became `DECISIONS.md`.
- **2026-12-14: everything goes into git, including `docs/`.** Only `.venv`, `__pycache__`, `.DS_Store` and, once they exist, secrets (`.env`) are left out. `uv.lock`, `pyproject.toml` and `.python-version` are committed so any machine builds the same environment. **Revisit** if the repository becomes public, because the study plan would go with it.
- **2026-12-18: commits follow Conventional Commits and are short.** Format `type: verb + what changed`, in English (e.g., `feat: add health route`, `fix: ...`, `docs: ...`). One subject per commit, a single line, no body. The code is the documentation, so there is no need to go into detail.
- **2026-12-18: pushes and merges are always Bruno's.** Claude never pushes or merges.

## Modeling (day 1)

Designed on 2026-12-14. Not code yet.

**Relationship:** a `subject` has many `activity`, linked by `activity.id_subj`.

| `subject` | type | can be empty? |
|---|---|---|
| `id_subj` | int | no |
| `name` | str | no |
| `classroom_code` | str | yes |
| `passing_grade` | float | yes |
| `avg_formula` | str | no |

| `activity` | type | can be empty? |
|---|---|---|
| `id_act` | int | no |
| `id_subj` (FK) | int | no |
| `name` | str | no |
| `type` | str (exam, problem set or project) | no |
| `date` | date | no |
| `grade` | float | yes |
| `complete` | bool | no |
| `formula_symbol` | str | no (revisit) |

- **`passing_grade`, not `final_avg`:** the old name looked like the average the student got, but the field holds the average needed to pass.
- **`avg_formula` is just text for now:** computing the average from it is left for after phase 1.
- **`formula_symbol` links the activity to the formula:** the formula only knows symbols (`P1`, `P2`, `L`), never `name` or `id_act`. An activity with symbol `P1` is the grade of P1, and several activities with the same symbol (`L`) form a group.
- **`name` cannot link to the formula** because it is free text meant to be read ("Problem set 3", "PS3" and "integrals set" may be the same thing).
- **`complete` exists for the main pain point (missing activities):** a problem set with no grade may or may not have been handed in, and `grade` alone does not show that.

## Open questions

- Should some activity be allowed to stay out of the average (a practice set)? If so, `formula_symbol` can be empty.
- How to compute a group (`L`) with a missing grade and more than one activity? The rule will be chosen when the calculation is built.
- Does `type` accept any text, or only exam, problem set and project? Decide when coding `activity`.
- Who picks `id_subj` when creating a subject: the caller or the server? Decide in `POST /subjects`.
