---
status: active
topic: index of the context files: what each holds, its status, and where old names went
as-of: {{DATE}} · {{ZONE}}
read-when: first, when looking for context; then read only the files you need
superseded-by: —
---

# Context files: index

The files here follow the context standard (`{{STANDARD}}`): read a file's
7-line header before its body, then only the sections you need. Session logs
are in `../logs/` (headers, no rows here).

One table per area. The first cell of each row is a path relative to
`context/`: a file, or a folder ending in `/` that covers everything below it.
Every file here except this one is covered by a row.

Add one section per area, like this (then delete this example):

```markdown
## <area>

| Path | Status | What |
|---|---|---|
| `<area>/state.md` | active | Where things stand. First stop. |
| `<area>/old/` | history | Superseded files. |
```

## Old names

Older documents use these names. The lint skips this section.

| Old | Now |
|---|---|
