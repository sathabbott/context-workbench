---
status: active
topic: session log for {{TOPIC}}, newest last
as-of: {{DATE}} · {{ZONE}}
read-when: at the start of a session, read the last few entries; append one at the end of every session
superseded-by: —
---

# Session log: {{TOPIC}}

Every session appends an entry at the end: the date, what changed, decisions
and where they are recorded, open questions. When this file nears the size
budget, its oldest entries move to `context/old/{{TOPIC}}-log-<YYYY-MM>.md`
(with a header and an index row).

## {{DATE}} · {{ZONE}} · `<what this session did>`

- <what changed, with paths, PRs and commits>
- <decisions, and where they are recorded>
- `<open questions>`
