# Project: college agent

An agent, built first for myself, that holds the whole semester and keeps it up to date. The name has not been chosen yet.

## Pain points it solves

- Missing assignments during a busy semester.
- Studying for an exam at the last minute.
- Wasting time looking for material.
- Downloading and re-uploading the same files to several AIs.
- Notes scattered across a notepad, Notion and WhatsApp.

## First version

1. Import the course plan as a PDF, with confirmation of the extracted dates.
2. See deadlines, exams and activities per subject.
3. Store each material and note only once, under its subject.
4. Through chat, create, change and delete items and ask about the material, with the source cited.

## Design decisions

- Registering an activity announced mid-semester must be fast (e.g., "calculus problem set 3 for Friday").
- An MCP server exposes the material, so Claude and other compatible AIs can query it without a new upload.
- The value is not in the calendar, which Google Calendar already covers, but in the agent filling in and maintaining everything.

## Fit with the roadmap

| Phase | What goes in |
|---|---|
| 1 and 2 | Subjects, activities and deadlines, with login; the AI reads the course plan PDF and I confirm the dates |
| 3 | Material upload and a worker that processes files and sends reminders |
| 4 | Chat that changes items and answers about each subject citing the source; MCP |
| 5 | Phone bot, in Node |

## Left for later

Automatic import from Notion, WhatsApp and Moodle, voice, proactive routines, tutor, other users and paid plans.

## Suggested architecture

Modular monolith: one repository and one API organized by topic. No microservices for now.

```
app/
  subjects/     router, service, repository, models, schemas
  activities/   (same layout)
  materials/    upload and search                (phase 3)
  agent/        chat and tools                   (phase 4)
  core/         config, database, authentication
worker/         processes files and reminders    (phase 3)
mcp/            exposes the material to other AIs (phase 4)
bot/            Node, separate service           (phase 5)
```

- Everything is in English: code, file and folder names, routes, tables, fields and docs. Only the chat with Claude is in Portuguese.
- A route calls a service, a service calls a repository.
- The agent and the MCP server use the same services as the API, never the database directly.
- Every main table is tied to a user from the start.
- PostgreSQL (with pgvector in phase 4), Redis for the queue, files in a local folder at first.
- Start with a single `main.py` and split into layers when it starts to get in the way.

## Day 1 (planned for 2026-12-15, 2h)

1. On paper, design `subject` and `activity`: fields, types and relationship (30 min).
2. `uv init` and `uv add "fastapi[standard]"` (15 min).
3. Write by hand `GET /health`, `POST /subjects` and `GET /subjects`, with an in-memory list (60 min).
4. Test in `/docs` (`uv run fastapi dev main.py`), commit, and note where I got stuck (15 min).

Try alone for 15 minutes before asking, and ask for an explanation or a hint, not the code.

Extended on 2026-12-19: day 1 now covers the whole subjects CRUD, so `GET /subjects/{id_subj}`, update and `DELETE` are part of it.

## Day 2

The whole activities CRUD, with the route tied to a subject. More activity endpoints stay open for later.

## Milestone

Use it from the first day of classes, in March 2027. Until then, test it with last semester's material.
