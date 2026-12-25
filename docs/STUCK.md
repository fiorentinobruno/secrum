# Stuck

Only the topics that matter, for a quick re-read: where I got stuck, why, and what to remember.

## Day 1: subjects

### 1. `id_subj` and the model classes

- **Stuck:** I wanted to put `id_subj` on an object of type `CreateSubject`, and Pydantic complained.
- **Why:** a model only accepts the fields it declares. And a new subject has no id yet, so the client cannot send one: the server generates it and returns it.
- **Remember:**
  - Three classes: `SubjectBase` (fields the client sends, no id), `SubjectIn` (same fields, for the `POST` input) and `SubjectOut` (adds `id_subj`).
  - A child class can only add fields, never remove them. So the class without the id is the parent.
  - Two different ids: `subject.id_subj` is created by the server. `activity.id_subj` is a foreign key the client already holds, sent when creating an activity.
- **Docs:** [Extra Models](https://fastapi.tiangolo.com/tutorial/extra-models/)

### 2. `subjects` as a dict, to get sequential ids

- **Stuck:** I needed to keep the list of subjects and also generate ids. A tuple failed (`TypeError`), and random ids could repeat or loop forever.
- **Why:** a tuple cannot be changed, and with random ids you have to check every existing id on each call.
- **Remember:**
  - `subjects = {"last_id": 0, "data": {}}`: one variable, two named parts, both changeable. `data` is a dict keyed by `id_subj`, so finding, updating and deleting a subject is a lookup by key, not a loop over a list. The key must be the id value, not the word `"id_subj"`.
  - `last_id` only goes up, so ids come out in sequence and never repeat.
  - On `DELETE`, never decrease `last_id`. Otherwise the next id repeats one already used.

### 3. `PATCH`: a missing field is not a `null` field

- **Stuck:** `PATCH` with `{"name": null}` returned 500 instead of an error for the client.
- **Why:** `name: str | None = None` accepts both a missing field and an explicit `null`. `exclude_unset` counts a `null` that was sent as "set", `model_copy` puts it in without validating, and the validation at the end of the route fails inside the function, which FastAPI reports as 500.
- **Remember:**
  - Missing (`{}`) means "do not change it". `null` is a value the client sent, and here it is a client error, so it must be a 4xx.
  - Reject it in the input model with a `@field_validator("*")` in `SubjectUpdate`: if the value is `None`, `raise ValueError`; otherwise `return value`. It is a gatekeeper: it blocks or lets the incoming value pass, and never needs the old value.
  - Pydantic does not validate default values, so a missing field never reaches the validator, and `{}` still works.
- **Docs:** [Pydantic: Validators](https://docs.pydantic.dev/latest/concepts/validators/)
