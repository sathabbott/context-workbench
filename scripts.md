# The scripts

Use this reference for the scripts' inputs, checks and exit codes.

| I want to… | Command | Exit codes |
|---|---|---|
| Find the root for a folder | [`context-root [dir]`](#context-root-dir) | 0 found or absent (silence means absent), 2 error |
| Check a root or specific changed files | [`context-lint [PATH...]`](#context-lint---audit-path) | 0 clean, 1 problems, 2 error |
| Find stale files, broken links or permission markers in a root | [`context-lint --audit`](#audit-findings) | 0 clean, 1 findings, 2 error |
| Find permission markers in a global instruction file | [`context-lint --audit-permissions ABSOLUTE_INSTRUCTION_FILE`](#context-lint---audit-permissions-absolute_instruction_file) | 0 none, 1 markers, 2 error |
| Check named project folders (or the known roots) and the installation | [`context-audit [FOLDER...]`](#context-audit-folder) | 0 passed, 1 findings or no root, 2 check unavailable |
| Check whether a memory directory and its original project still exist | [`context-audit --memory DIRECTORY [--original-project PROJECT]`](#context-audit---memory-directory---original-project-project) | 0 both present, 1 project absent with parent present, 2 unavailable |
| Create the context files for a project | [`context-init [dir]`](#context-init-dir) | 0 completed, 2 error |
| Install, check or remove the Workbench wiring | [`install [--check \| --uninstall]`](#install---check----uninstall) | 0 completed or healthy, 1 check findings, 2 error |

The scripts use Python 3.11 or later and only its standard library, one
file each, with no network and no bytecode written. `context-root` and
`context-lint` run Git read-only (with `GIT_OPTIONAL_LOCKS=0`), and only
inside a checkout; `context-init` doesn't run Git. The installed copy lives
in `~/.agents/context-workbench/bin/`. `context-init` and `context-lint` find
their installation's files (`templates/`, `CHANGELOG.md`) from their own real
path, so a development clone or the tests' fake home uses its own.

## `context-root [dir]`

- Walks up from `dir` (default: the working directory) to the first folder,
  `dir` included, holding a `context/README.md` whose first line is `---` and
  whose header has a `status:` line. Prints that folder's absolute path. The
  nearest root wins, so a repository's own root inside another root is found
  first from inside the repository.
- If that finds nothing and `dir` is in a linked Git worktree, it walks up
  from the main worktree instead: the first entry of
  `git worktree list --porcelain -z`. It never derives the checkout from
  Git's metadata folder and never picks another linked worktree. A bare or
  missing main worktree means no root.
- It never follows a symlink. A symlinked `context/` or `context/README.md`
  is an error, and so is a `dir` or main worktree reached through a symlink
  (on macOS `/tmp` is one: pass real paths).
- Only no output with exit 0 means "no root". An error is a message on
  stderr and exit 2, never "no root": also a folder or file it can't read,
  or a Git command that fails inside a checkout.

## `context-lint [--audit] [PATH...]`

- **Which root.** `context-lint PATH...` takes the absolute paths a change
  touched, including old paths of moved or deleted files. It assigns each
  path to the nearest folder above it holding a `context/README.md`, whatever
  that index's header says, so a broken header can't hide its project. From
  a linked worktree outside any root, it goes through the main worktree, as
  `context-root` does. A path that reaches its root through a symlink, a path
  with no root, or a relative path is an error. Without paths, it checks the
  whole root holding the working directory.
- **The size budget** is the top-level `project_doc_max_bytes` in Codex's
  `config.toml` (in `$CODEX_HOME`, by default `~/.codex`) when that key is
  set, otherwise 32768 bytes, Codex's default (checked in Codex 0.166). A
  value that isn't a positive integer is a problem, and the budget is then
  unknown; invalid TOML is an error. No other configuration file is read.
- **What it checks**, for each path:
  - a file in `context/`: covered by the index; if it is Markdown, a valid
    header, `superseded-by` paths that exist (a value without spaces is
    paths, separated by commas; with a space, a description, not checked),
    and within the budget;
  - a Markdown file in `logs/`: a valid header, `superseded-by` paths that
    exist, within the budget;
  - the root's `AGENTS.md`: present, a regular file (a symlink is never
    followed), within the budget. Its first line names the root: when the
    root is the top of a Git repository (a `.git` entry beside it, folder or
    file), `Context root: .`, never the absolute path, which would be private
    in a tracked file and wrong on every other clone; otherwise
    `Context root: <the root's absolute path>`. When the
    line ends with ` · change N`, N is a whole number without leading zeros,
    no later than the CHANGELOG's latest change. Every row of its
    *Third-party checkouts* section names a checkout: one relative path,
    without `..`, not the root, an existing folder holding a `.git` entry.
    Its *Frozen instruction copies* section is checked once per root in every
    run (below);
  - another `AGENTS.md` or `AGENTS.override.md` (changed, moved or deleted),
    under the root or in a worktree of a repository under it: every set of
    instruction files Codex loads together that it affects fits the budget,
    with `AGENTS.override.md` taking precedence, each branch separately;
  - a path that no longer exists: no index row names it;
  - a path below a symlinked folder under the root: the symlink, as a
    problem, and nothing through it;
  - a folder: everything below it, as for each file in it; the root's own
    folder means the whole root;
  - `context/README.md`: a valid header; every row names something that
    exists (a folder row a folder, a file row a file); every file is covered.
    An index it can't use (a symlink) is a problem wherever the index is
    needed, never read as an empty index; one it can't read is an error.

  Other paths are ignored. `notes/` is never read. Everything in a listed
  third-party checkout, or in a worktree it covers, is out of these checks.
  A repository top below the root that holds its own `context/README.md`
  (a repository's own root inside a workspace root) is another root: a run
  for this root never enters it, and paths inside it are checked under it.
- **Frozen instruction copies.** Each row of the section names a file by its
  path relative to the root (first cell, in backticks or bare) and its
  SHA256 (second cell: 64 lowercase hexadecimal digits). A row is eligible
  only if the path is plain (no empty, `.` or `..` parts, no trailing `/`),
  names a file called `AGENTS.md` or `AGENTS.override.md` strictly below the
  root, outside `context/`, `logs/` and `notes/` (in any spelling the
  filesystem could take for them), with no symlink on the way, not inside a
  Git checkout below the root, and the root itself is not a repository.
  Rows naming the same file (a case alias counts) grant nothing. An
  ineligible row's file is never opened; an eligible one is hashed, never
  parsed. A missing file, an ineligible row, a duplicate or a hash mismatch
  is a problem; a file it can't read is an error. A matching copy skips only
  its own instruction-size check (in a plain folder, where Codex loads it
  alone), and `--audit` reports it.
- **Worktrees outside the root** are checked under the root the resolver maps
  them to. A whole-root run checks the linked worktrees of repositories in
  the root that sit outside every root, aren't reached through a symlink,
  and whose main worktree belongs to this root.
- **Boundaries:** it reads only the roots' `AGENTS.md`, `context/` and
  `logs/`, Codex's `config.toml`, and its installation's `CHANGELOG.md`
  (whenever it checks a root's `AGENTS.md`). Of other instruction files it
  reads only names and sizes, plus the bytes of eligible listed frozen
  copies, which it hashes and never parses. `--audit`'s link check also
  looks up whether link targets exist (never under `notes/`), and reads
  anchors only in the root's `AGENTS.md`, `context/` and `logs/`. It never
  follows a symlink, except to size an instruction file as Codex reads it.
  A symlink in `context/` or `logs/`, or a symlinked folder a path goes
  through below the root, is a problem.
- **Output:** clean is no output and exit 0. Problems: one line each
  (`path: problem`, with paths under the home folder written `~/…`), at most
  ten, then `… N more`, exit 1. An error: a message on stderr, exit 2. Errors
  include invalid TOML, a path with no root, a folder or file it can't read,
  an unusable `CHANGELOG.md` (a heading starting `## Change` that breaks the
  rules at its top, or no numbered change), and a Git command that fails in
  a checkout. A check that couldn't run never looks clean; a crash is an
  error too.

### Audit findings

`--audit` adds findings labelled `audit:` and prints every line. A clean
lint means the files are well-formed. Verify a claim against its source.

- **Age.** `active` files whose `as-of` is over 30 days old.
- **Size.** Files and instruction sets over 75% of the budget. Also
  instruction sets over the budget in third-party checkouts, the
  repositories nested in them and the worktrees they cover.
- **Frozen copies.** Every listed frozen instruction copy whose hash
  matches.
- **Adoption.** A missing checkpoint
  (`audit: adoption unrecorded; the latest change is M`) or one older than the
  CHANGELOG's latest (`audit: adoption recorded through change N; changes N+1 to M since`).
- **Permission markers.** In the root's `AGENTS.md`, it checks one line at
  a time outside fenced code, comments, quotes and code spans.
  - A line holding one
    `Permission duration: indefinite; user-confirmed: YYYY-MM-DD` with a real
    calendar date yields `audit: line L: indefinite permission marker (user-confirmed DATE)`.
  - Every other line holding the label `Permission duration:` in any letter
    case or spacing, including a line with two, yields
    `audit: line L: malformed permission marker …`.
  - It reads no other prose for this check and never ends or renews a
    permission.
- **Links.** [Audit link checks](#audit-link-checks) describes what it reads
  and how it reports a broken link.

### Audit link checks

- **Where it looks.** The root's `AGENTS.md` and Markdown files in
  `context/`, apart from `history` files and the index's *Old names*
  section. It skips links in logs.
- **Links it reads.**
  - Inline links `[text](target)`. The text may wrap within a paragraph,
    which a list item or a table row ends. Images inside it count. `\[`
    is plain text. Backslash escapes in the target are undone.
  - Reference definitions on a whole line `[label]: target` starting a
    paragraph, optionally with a title. It skips footnotes (`[^1]:`).
  - It skips fenced code blocks (indented more than 3 spaces only inside a
    list, closed by a fence at most 3 spaces deeper), HTML comments (one
    starting a line may run over several), code spans and lines starting
    `>` (whose links belong to where the quote came from).
- **Targets it checks.**
  - A target written `file:12`, `file:12:3`, `file:12-20` or `file:L12`
    counts as `file` when only that exists. A colon followed by a line
    number, as in `name:12`, denotes a file and line.
  - It checks a `#anchor` when the target (or the file itself, for
    `#anchor` alone) is the root's `AGENTS.md` or a Markdown file in
    `context/` or `logs/`. It must match, ignoring case, a heading's
    GitHub-style anchor (lower case, entities decoded, punctuation
    dropped, spaces as `-`, a repeated heading getting `-1`, `-2`, …) or
    an HTML `id` or `name` attribute outside fenced code blocks. This
    includes `#` headings and lines underlined with `=` or `-`.
  - It skips URLs and other targets with a scheme, absolute paths,
    targets under `notes/` (in any spelling the filesystem could take for
    it), targets reached through a symlink, and anchors in other files.
- **How it reports a finding.** Control characters in messages are escaped.
  - A relative target doesn't exist or the system can't look up its name
    (`PATH` is relative to the root when it is inside it).
    `audit: line L: broken link (TARGET): PATH does not exist`
  - A heading or anchor is missing.
    `audit: line L: broken link (TARGET): PATH has no heading or anchor 'A'`
  - A target inside the root resolves only because file names ignore case.
    `audit: line L: broken link (TARGET): on disk it is PATH; the link works only where file names ignore case`
  - A lookup that fails for another reason (such as permissions) is an
    error naming the linking file and line. Plain lint skips link checks.

## `context-lint --audit-permissions ABSOLUTE_INSTRUCTION_FILE`

Find indefinite and malformed permission markers in the one instruction file
you name, using the same rules as `--audit` for a root. Use this for a global
instruction file. Pass a regular file by its real path. The result gives
marker line numbers and confirmation dates. Read the record at each marker
to see which grants it covers. This mode reads only the named file. Check
the source of the grant separately. It exits 0 with no markers, 1 with
marker findings, or 2 if the file can't be checked.

## `context-audit [FOLDER...]`

Pass the real paths to the project folders you want to check. With no
folders, it checks every folder on the [list of known
roots](#the-list-of-known-roots); without that list, or with an empty one,
it says so and exits 2. Tilde paths
expand and relative paths are taken from your working directory. Paths
that cross a symlink or contain `..` are reported as unavailable. Pass
the real folder path without a parent-directory step. Use `workbench-check`
for the full multi-project report.

- Finds the root for each folder with `context-root`. For a named folder
  that holds a regular `context/README.md` with an invalid header, it
  audits that folder so the damaged index can be reported.
- Runs `context-lint --audit` on each distinct root. A second path to
  the same root is reported as already checked. A missing or inaccessible
  folder or a resolver or lint error is reported and the next check runs.
- Runs `install --check` once from the same installation. The skill
  handles global grant records, settings and session evidence separately.
- Changes no files. It exits 0 when every check passed, 1 when lint or
  installation produced findings or a folder had no root, and 2 when some
  check was unavailable. The report keeps any diagnostics from the
  individual commands.

## `context-audit --memory DIRECTORY [--original-project PROJECT]`

Check a memory directory and its verified original project folder by their
absolute paths. Get the path pair from reliable metadata or the user.
Omit the project path if the mapping is unknown. The script checks
directory paths only and stops at symlinks. It never opens memory files.
It exits 0 when both folders are present, 1 when the original project
folder is absent and its parent is present, or 2 when the check can't
establish either result. Check for offline or moved storage before using
an absent path to propose cleanup.

## `context-init [dir]`

Scaffolds a context root in `dir` (default: the working directory) from the
templates. The new index labels its calendar date with the local UTC
offset, for example `as-of: 2026-11-17 · UTC-0600`. Set `TZ` for the
invocation if the user chooses a different time zone. Two kinds:

- **A plain folder** (a workspace that holds checkouts): `AGENTS.md` whose
  first line is `Context root: <dir> · standard: …`, `CLAUDE.md`
  (`@AGENTS.md`), `context/README.md`, `logs/` and `notes/`.
- **The top folder of a Git repository** (tracked, shareable context): the
  same, but the first line is `Context root: . · standard: …`, because the
  absolute path differs on every clone, and there is no `notes/`, because
  private writing never goes into a repository.

In a folder that held nothing, the first line ends with ` · change M`, the
CHANGELOG's latest change: a new root has nothing to adopt. Counted as
nothing: `.DS_Store`; at a repository top, `.git`, `.gitignore`,
`.gitattributes` and `.gitmodules`; and, in either kind of root, a real
`.claude` folder (not a symlink) holding nothing but `settings.json`
and/or `settings.local.json` at its top, empty folders and `.DS_Store`
files, as Claude Code can leave before setup runs. Anything else in it, or
a symlink anywhere in it, counts as something. (A folder that can't be read
stops `context-init` with an error, except one named `.git` inside
`.claude`, which counts as something.) In a folder that already held
something (a migration), it never writes this checkpoint, and the to-do
says the migration records it at the end, with the `workbench-maintain`
skill's *Upgrade a project*.

It never overwrites: existing files stay as they are, and it prints what to
add by hand. An existing `AGENTS.md` whose first line is the marker, with or
without a valid checkpoint, needs nothing; otherwise the to-do names the
marker without a checkpoint.

Before writing anything, it refuses (exit 2): a folder reached through a
symlink (pass the real path); a folder inside Git's own metadata (a `.git`
folder, or a bare repository: a file `HEAD` and folders `objects/` and
`refs/`); a folder inside a Git checkout but not at its
top; a plain folder inside another root; a repository inside a repository
root, or inside another root's `context/`, `logs/` or `notes/` (in any
letter case); a folder holding a root, except that a plain folder may hold
repositories that are roots of their own outside its `context/` and
`logs/`; a repository top holding any root; a symlinked
`context/`, `logs/` or `notes/`; and an unusable `CHANGELOG.md`. A fresh
scaffold lints clean.

Last, it adds the root to the list of known roots, unless it is there
already. If it can't write the list, it prints a to-do to add the root by
hand, and still exits 0.

### The list of known roots

`~/.agents/context-workbench-roots.txt` holds one absolute path per line:
every root `context-init` has set up or completed on this machine. It is
private to you and sits outside the clone, so `install --check` never
reports it and `install --uninstall` leaves it. Edit it by hand to add a
root set up before the list existed or a repository root you cloned rather
than set up, or to drop one you no longer want checked. `context-audit` with no folders reads it, skipping blank lines; a
folder that is gone is reported as missing.

## `install [--check | --uninstall]`

Find `install` at the repository's top. People run it to install, update
and uninstall the wiring. Agents run `install --check` to check it.
Both `install` and `install --check` run only from
the clone at `~/.agents/context-workbench` (the same folder, not a symlink
to it). Elsewhere they stop and say where to clone. `install --uninstall`
can run from another copy. It still removes wiring for
`~/.agents/context-workbench`.

Install and check detect each tool by its home folder. Claude Code's is
`$CLAUDE_CONFIG_DIR` (default `~/.claude`) and Codex's is `$CODEX_HOME`
(default `~/.codex`). Both commands stop if neither folder exists. Use
absolute paths for either variable when set. When both skill folders are
the same folder, there is one link per skill.

For a detected Codex installation, `install` warns and `install --check`
reports a finding if `<codex home>/AGENTS.override.md` exists, including an
empty file or a dangling link. Codex chooses the first nonempty
instruction file, checking `AGENTS.override.md` before `AGENTS.md`.

- **`install`** links each of the Workbench's skills (a folder in the
  clone's `skills/` holding a `SKILL.md`) as `<claude home>/skills/<name>`
  and `~/.agents/skills/<name>` (where Codex reads personal skills), and
  removes links to skills the clone no longer has (any link whose target is
  directly in the clone's `skills/` counts as install's); adds the line
  `@~/.agents/context-workbench/rules.md` to `<claude home>/CLAUDE.md`
  unless it is already there (outside fenced code blocks, not indented as
  code); and writes `rules.md` into `<codex home>/AGENTS.md` between
  `<!-- BEGIN context-workbench: … -->` and
  `<!-- END context-workbench -->`, replacing an existing block in place or
  appending one after a blank line. It works out every change first. These
  checks stop it before any changes (exit 2, naming the path).
  - A link's place holds something else (say, one of your own skills with
    a Workbench skill's name), or its parent isn't a folder.
  - A file it needs isn't UTF-8 text or isn't a regular file.
  - A place it must write can't be written.
  - `CLAUDE.md` or `AGENTS.md` is a symlink and needs a write.
  - The clone's `skills/` is missing or can't be listed.
  - `CLAUDE.md` ends inside an unclosed code block.
  - The markers are malformed or repeated.

  Files keep their own line endings and modes. Writes go through a
  temporary file renamed into place, only if the file still holds what was
  read. It prints each change as it makes it. If a later write fails, the
  changes it already printed have been made. The command is idempotent.
- **`install --check`** changes nothing. It reports, one line each: local
  changes in the clone (`git status`, listing the paths; Git's own
  environment variables are ignored), a missing or foreign skill link, a
  leftover link to a skill the clone no longer has, a missing import line, a
  missing or out-of-date Codex block, and a global Codex override path.
  No output and exit 0 means healthy. Findings exit 1. Errors exit 2.
- **`install --uninstall`** removes only what install adds: links into the
  clone's `skills/` (current or retired), the import line (with the blank
  line install put before it), the Codex block (with its blank line). A file
  left empty is removed. It checks everything first, as install does.
  The clone and the list of known roots stay on disk.
