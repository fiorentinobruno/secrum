# Vacation roadmap: backend + AI

**Period:** 2026-12-14 to 2027-03-07 (12 weeks)

**Goal:** 15h per week (2h per weekday and 5h on the weekend, with one weekend day free). **Minimum:** 10h. Hitting the minimum counts as a completed week.

**Success in March:** write, without AI, a FastAPI service with authentication, PostgreSQL, tests and Docker, and explain every stage of a RAG pipeline.

## Phases

| Phase | When | What to learn | Done when you, without AI |
|---|---|---|---|
| 1. Base | Dec 14 to Jan 3 | Python (types and async), HTTP and REST, FastAPI from scratch, SQL (joins, indexes, `EXPLAIN`, transactions and isolation), SQLAlchemy | write a CRUD with two related tables |
| 2. Complete service | Jan 4 to Jan 17 | Authentication, pytest, Docker and Compose, logs, errors, concurrency (processes, threads, event loop), a first look at an LLM API | bring the service up with Docker, with login and tests |
| 3. Microservices | Jan 18 to Jan 31 | Redis, queues and workers, retries and idempotency, communication between services, failures (timeouts, service down, duplicate message), non-relational database | move a slow task out of the API and process it in a worker |
| 4. AI in the backend | Feb 1 to Feb 21 | Tool calling, embeddings, vector search, RAG, evaluating answers, MCP | explain and build each stage of a RAG |
| 5. Node and TypeScript | Feb 22 to Mar 7 | TypeScript, asynchrony, an API in Node revisiting the earlier concepts | redo in Node a small service built in Python |

## How to study

- In learning projects, you write the code. Claude explains, proposes exercises and reviews.
- Delivery projects (a dashboard, for example), where Claude can code almost everything, do not count toward the hours.

## Projects

- Theme: college agent, described in [PROJECT.md](PROJECT.md).
- A single backend that grows from phase 1 to 4 (CRUD, login and Docker, worker, AI). In phase 5 the phone bot comes in, in Node.

## Adjustments

- Phase 1 covers Christmas and New Year.
- If something slips, shorten phase 5 instead of skipping the base. If the internship tasks are in Node, Node moves up to phase 2 and stops being the slack.

## After the vacation

Interview algorithms, cloud and an in-depth look at system design.
