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
