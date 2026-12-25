# Decisions

Record of the project's important decisions, with date and reason. The most recent ones go at the end of each section.

## Project

- **2026-12-14: code is in English.** Applies to files, folders, routes, tables and fields.
- **2026-12-18: everything is in English, including the docs and file names.** Only the chat with Claude stays in Portuguese. Changed from the 2026-12-14 rule, which kept docs in Portuguese. `PROJETO.md` became `PROJECT.md` and `DECISOES.md` became `DECISIONS.md`.
- **2026-12-14: everything goes into git, including `docs/`.** Only `.venv`, `__pycache__`, `.DS_Store` and, once they exist, secrets (`.env`) are left out. `uv.lock`, `pyproject.toml` and `.python-version` are committed so any machine builds the same environment. **Revisit** if the repository becomes public, because the study plan would go with it.
- **2026-12-18: commits follow Conventional Commits and are short.** Format `type: verb + what changed`, in English (e.g., `feat: add health route`, `fix: ...`, `docs: ...`). One subject per commit, a single line, no body. The code is the documentation, so there is no need to go into detail.
- **2026-12-18: pushes and merges are always Bruno's.** Claude never pushes or merges.
- **2026-12-19: one branch per feature, small commits inside it.** Each feature gets a short-lived branch named `type/topic` (e.g. `feat/subjects`, `feat/activities`, `feat/auth`) that delivers something working end to end. Inside it, one commit per step that makes sense alone and leaves the code working (e.g. models, create route, list route), not one per big change. The merge is a normal merge, not a squash, so the small commits stay in the history. The main branch only receives features that run. Docs follow the same logic: docs that belong to a feature go in that feature's branch, in a separate `docs:` commit; small standalone docs changes (a typo, a saved link) are committed straight to the main branch; large independent docs work (e.g. a full translation) gets its own `docs/topic` branch. Relaxed on 2026-12-19: docs changes do not need to be split by subject. All the docs changes of a work session can go together in one `docs:` commit, because organizing docs history is not worth the effort.
- **2026-12-19: day 1 is extended to the whole subjects CRUD, and day 2 is the whole activities CRUD.** More activity endpoints stay open for later. Reason: the phase 1 goal is writing a CRUD with two related tables, and finishing the subjects CRUD first gives a model to follow for activities.

## Modeling (day 1)

Designed on 2026-12-14. Not code yet.

**Relationship:** a `subject` has many `activity`, linked by `activity.id_subj`.

| `subject` | type | can be empty? |
|---|---|---|
| `id_subj` | int | no |
| `name` | str | no |
| `code` | str | no |
| `classroom_code` | str | no |
| `passing_grade` | float | no |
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
| `formula_symbol` | str | no |

- **`passing_grade`, not `final_avg`:** the old name looked like the average the student got, but the field holds the average needed to pass.
- **`code` is the course code, required (added 2026-12-19):** at college a subject is always referred to by its code. It is not the same as `classroom_code`. Kept required for now.
- **`avg_formula` is just text for now:** computing the average from it is left for after phase 1.
- **`formula_symbol` links the activity to the formula:** the formula only knows symbols (`P1`, `P2`, `L`), never `name` or `id_act`. An activity with symbol `P1` is the grade of P1, and several activities with the same symbol (`L`) form a group.
- **`name` cannot link to the formula** because it is free text meant to be read ("Problem set 3", "PS3" and "integrals set" may be the same thing).
- **`complete` exists for the main pain point (missing activities):** a problem set with no grade may or may not have been handed in, and `grade` alone does not show that.

- **2026-12-18: every activity counts toward the average.** No activity stays out of it (no practice sets), so `formula_symbol` is required and the "revisit" note is gone.
- **2026-12-18: the server generates `id_subj` in `POST /subjects`.** The caller does not send it, and the response returns it so the front can keep it. Changed from the first choice of the same day, where the caller picked it: a new subject has no id yet, and the id the front already holds (from `GET`) is only used later, as the FK when creating an activity under that subject.

## API (day 1)

- **2026-12-20: subjects are updated with `PATCH`.** The client sends only the fields it wants to change, and the rest stay as they are. Reason: the update should be free, without resending the whole subject, which also fits chat commands like "change the passing grade to 6". Consequence: it needs a model where every field is optional (the id is not one of them), and the route only applies the fields that were actually sent.
- **2026-12-25: an explicit `null` in a `PATCH` is rejected with 422.** A field may be left out, but it cannot be sent as `null`, because every subject field is required to have a value. Reason: a `null` is a mistake by the client, so it should get a clear 4xx instead of a 500 from a validation error deep inside the route. The rule lives in the input model (`SubjectUpdate`), not in the route.

## Open questions

- How to compute a group (`L`) with a missing grade and more than one activity? The rule will be chosen when the calculation is built.
- Does `type` accept any text, or only exam, problem set and project? Decide when coding `activity`.
