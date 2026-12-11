---
status: active
topic: upkeep log for this repository's own context root, newest last
as-of: 2026-12-10 · America/Chicago
read-when: before upgrading, moving or retiring this repository's context files; append an entry after each upkeep change
superseded-by: —
---

# Upkeep log: this repository's context root

Every upkeep change appends an entry at the end: the date, what changed and
what didn't apply. When this file nears the size budget, its oldest entries
move to `context/old/upkeep-log-<YYYY-MM>.md` (with a header and an index
row).

## 2026-11-19 · America/Chicago · project upkeep

The maintainer updated the installation and verified `install --check`.
The repository had no references to the retired plugin, no repeated planning
or readiness rules and no pending transfer. Repository lint passed.

## 2026-12-10 · America/Chicago · v0.4.0 upgrade steps

The repository uses the candidate checkout directly. It has no separate
project installation to refresh. Its root remains repository-relative.
The earlier upkeep covered the legacy baseline. The versioned changelog and
upgrade instructions now cover adoption. The first-line marker records the
version adopted by this repository.
