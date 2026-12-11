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
| Install, check or remove the Workbench wiring | [`./install [--check \| --uninstall]`](#install---check----uninstall) | 0 completed or healthy, 1 check findings, 2 error |
| See which version a checkout is | [`./install --version`](#version) | 0 printed, 2 error |

The scripts use Python 3.11 or later and its standard library. They make no
network requests and write no bytecode. Git queries are read-only.
Use the context scripts in the selected Workbench’s `bin/`. Run `./install`
from the top of the checkout. Bare `install` may run a system utility. Templates and the
CHANGELOG come from that checkout.

## Filesystem scope

- Pass `--within DIR` to `context-root`, `context-init`, `context-lint` or
  `context-audit` to limit project-data access to a real absolute directory.
  Repeat it to allow multiple directories. A project installation uses the
  directory of its instructions as its normal boundary. Pass it explicitly
  in terminal commands. Inside a project-wired folder, even a personal
  checkout can detect the project scope and leave the personal list alone.
- The runtime can further restrict these directories. When a required
  path or Git metadata is outside scope, the affected check is
  unavailable. A separately permitted checkout supplies Workbench
  software only. A path in the known-roots list supplies neither
  filesystem access nor trust in a checkout.
- Scoped Git index and ignore checks report unavailable for a repository
  with local config includes, sparse checkout or alternate object stores.
  A readable, empty regular file at `.git/objects/info/alternates` names
  no store. If Workbench cannot verify that the file is empty, it stops.
  The diagnostic names the configuration that prevented the check.
- Scoped lint and audit use a 32,768-byte budget without reading personal
  Codex configuration. Pass `--budget-bytes N` to use a different positive
  integer. Audit forwards the scope and budget to lint.
- Recursive scoped instruction checks skip the project's top-level
  `.workbench-tmp/`. Keep disposable runtime files and caches there.

## `context-root [dir]`

- Walks up from `dir` (default: the working directory) to the first folder,
  `dir` included, holding a `context/README.md` whose first line is `---` and
  whose header has a `status:` line. Prints that folder's absolute path. The
  nearest root wins for plain workspaces and repositories. A plain root's
  `AGENTS.md` marker must name its physical folder. Discovery stops if a
  marked Workbench root has a missing or unrecognizable index, if a plain
  workspace marker names a different path, or if a repository marker
  needs unavailable Git metadata.
- If that finds nothing and `dir` is in a linked Git worktree, it walks up
  from the main checkout. Personal discovery uses the first entry from
  `git worktree list --porcelain -z`. Scoped discovery checks the metadata
  and the main checkout within the declared directories. Required metadata
  or parent rules outside scope make discovery unavailable.
- It never follows a symlink. A symlinked `context/` or `context/README.md`
  is an error, and so is a `dir` or main worktree reached through a symlink
  (on macOS `/tmp` is one: pass real paths).
- Only no output with exit 0 means "no root". An error is a message on
  stderr and exit 2, never "no root": also a folder or file it can't read,
  or a Git command that fails inside a checkout.

## `context-lint [--audit] [PATH...]`

- **Which root**
  - `context-lint PATH...` takes the absolute paths a change
    touched, including old paths of moved or deleted files. It assigns each
    path to its nearest Workbench boundary. A root marker in `AGENTS.md`
    keeps that boundary even when its index is broken or missing. From
    a linked worktree outside any root, it goes through the main worktree, as
    `context-root` does, if it can inspect the required paths. A symlink, a path
    with no root, or a relative path is an error. Without paths, it checks the
    whole root holding the working directory. Parent lint checks the index
    header and marker at each child boundary, then leaves the child's files
    to child lint. Parent audit and frozen-copy references also respect
    that boundary.
- **The size budget**
  - Outside scope, lint uses the top-level
    `project_doc_max_bytes` in Codex's `config.toml` (in `$CODEX_HOME`, by
    default `~/.codex`) when that key is set, otherwise 32,768 bytes. A
    value that isn't a positive integer is a problem, and the budget is then
    unknown. Invalid TOML is an error. See [Filesystem scope](#filesystem-scope)
    for the scoped default and explicit override.
- **What it checks for each path**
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
    `Context root: <the root's absolute path>`. The standard field selects
    personal or project wiring. A project marker requires the configured
    project source and confirmed placement. The adopted version uses
    ` · version vMAJOR.MINOR.PATCH` with whole numbers and no leading zeros.
    Lint accepts legacy ` · change N` for N from zero to three and reports
    adoption beyond the checkout's current minor as a problem. Every row of its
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
  A child root can be a plain workspace or a repository top. Parent lint
  checks only the boundary. Lint the child's own files from its root.
- **Frozen instruction copies**
  - Each row of the section names a file by its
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
- **Worktrees outside the root**
  - Lint checks them under the root the resolver maps
    them to. A whole-root run checks the linked worktrees of repositories in
    the root that sit outside every root, aren't reached through a symlink,
    and whose main worktree belongs to this root. In scoped mode, Git
    metadata and worktrees needed for the check must be available in scope.
- **Boundaries**
  - Its inputs include the root's `AGENTS.md`, `context/`,
    `logs/`, the selected source's `CHANGELOG.md` and any required local
    placement and Git metadata. Personal lint can also read Codex's
    `config.toml`. Of other instruction files it normally
    reads only names and sizes, plus the bytes of eligible listed frozen
    copies, which it hashes and never parses. `--audit`'s link check also
    looks up whether link targets exist (never under `notes/`), and reads
    anchors only in the root's `AGENTS.md`, `context/` and `logs/`. It never
    follows a symlink, except to size an instruction file as Codex reads it.
    A symlink in `context/` or `logs/`, or a symlinked folder a path goes
    through below the root, is a problem.
- **Output**
  - Clean is no output and exit 0. Problems: one line each
    (`path: problem`, with paths under the home folder written `~/…`), at most
    ten, then `… N more`, exit 1. An error: a message on stderr, exit 2. Errors
    include invalid TOML, a path with no root, a folder or file it can't read,
    an unusable `CHANGELOG.md` (for example a malformed release heading
    or a missing baseline), and a Git command that fails in
    a checkout. A check that couldn't run never looks clean; a crash is an
    error too.

### Audit findings

`--audit` adds findings labelled `audit:` and prints every line. A clean
lint means the files are well-formed. Verify a claim against its source.

- **Age**
  - `active` files whose `as-of` is over 30 days old.
- **Size**
  - Files and instruction sets over 75% of the budget. Also
    instruction sets over the budget in third-party checkouts, the
    repositories nested in them and the worktrees they cover.
- **Frozen copies**
  - Every listed frozen instruction copy whose hash matches.
- **Adoption**
  - A missing or older adopted version, or a legacy number. The result gives the
    current target and says when to start at the baseline. These findings
    appear in audit.
- **Permission markers**
  - In the root's `AGENTS.md`, it checks one line at
    a time outside fenced code, comments, quotes and code spans.
  - A line holding one
    `Permission duration: indefinite; user-confirmed: YYYY-MM-DD` with a real
    calendar date yields `audit: line L: indefinite permission marker (user-confirmed DATE)`.
  - Every other line holding the label `Permission duration:` in any letter
    case or spacing, including a line with two, yields
    `audit: line L: malformed permission marker …`.
  - It reads no other prose for this check and never ends or renews a
    permission.
- **Links**
  - [Audit link checks](#audit-link-checks) describes what it reads
    and how it reports a broken link.

### Audit link checks

- **Where it looks**
  - The root's `AGENTS.md` and Markdown files in
    `context/`, apart from `history` files and the index's *Old names*
    section. It skips links in logs.
- **Links it reads**
  - Inline links `[text](target)`. The text may wrap within a paragraph,
    which a list item or a table row ends. Images inside it count. `\[`
    is plain text. Backslash escapes in the target are undone.
  - Reference definitions on a whole line `[label]: target` starting a
    paragraph, optionally with a title. It skips footnotes (`[^1]:`).
  - It skips fenced code blocks (indented more than 3 spaces only inside a
    list, closed by a fence at most 3 spaces deeper), HTML comments (one
    starting a line may run over several), code spans and lines starting
    `>` (whose links belong to where the quote came from).
- **Targets it checks**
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
    Scoped audit also skips link targets outside the permitted directories.
- **How it reports a finding**
  - Control characters in messages are escaped.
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

Pass the real project folder paths, or omit folders to use the
[known-roots list](#the-list-of-known-roots). Named folders bypass the
list. Tilde paths expand and relative paths start at the working
directory. Paths that cross a symlink or contain `..` are unavailable.

- Finds the root for each folder with `context-root`. An ordinary
  `context/README.md` without a Workbench header or root marker doesn't
  hide the enclosing root. A marked folder with a missing or unrecognizable
  index stops discovery for that folder. Repair it before auditing again.
- Runs `context-lint --audit` once per distinct root. It continues with
  the remaining entries after a missing folder, denied read, malformed
  path, scope exclusion or child error.
- Checks each project installation with `./install --project DIR --check`
  when the root confirms the invoking checkout as its source. Projects
  sharing that checkout get separate wiring checks. If a project uses
  a different checkout, run its audit from that trusted copy. The
  calling audit reports the project unavailable and only runs its own
  checkout's programs.
  A confirmed plain project can still run file lint when its sandbox
  shows an empty, read-only `.git` mount. The project installation check
  needs Git tracking and ignore information. In that session the audit
  reports the wiring check unavailable and exits 2. Run the full audit
  from the normal terminal that set up the project.
- Checks personal wiring once when needed in an unconfined audit.
  Scoped audits leave the tool homes alone and report personal
  installation health as unavailable.
- Reports lint, installation health and, when using a list, all-roots
  coverage. It changes no files and preserves child diagnostics. Exit 0
  means every requested check passed. Exit 1 means there were findings
  or a named folder had no root. Exit 2 means some check was unavailable
  or a list entry went unchecked, even if other projects passed.

## `context-audit --memory DIRECTORY [--original-project PROJECT]`

Check a memory directory and its verified original project folder by their
absolute paths. Get the path pair from reliable metadata or the user.
Omit the project path if the mapping is unknown. The script checks
directory paths only and stops at symlinks. It never opens memory files.
With `--within`, a location outside the permitted directories is
unavailable and the script skips its lookup.
It exits 0 when both folders are present, 1 when the original project
folder is absent and its parent is present, or 2 when the check can't
establish either result. Check for offline or moved storage before using
an absent path to propose cleanup.

## `context-init [dir]`

Scaffolds a context root in `dir` (default: the working directory) from the
selected checkout's templates. For project setup, pass `--within DIR`
and the root path. Use the installed placement confirmation, or pass
`--standalone` or `--parent-rules RELPATH` when scaffolding first.
The new index labels its calendar date with the local UTC
offset, for example `as-of: 2026-11-17 · UTC-0600`. Set `TZ` for the
invocation if the user chooses a different time zone. Two kinds:

- **A plain folder (a workspace that holds checkouts)**
  - The folder gets `AGENTS.md` whose
    first line is `Context root: <dir> · standard: …`, `CLAUDE.md`
    (`@AGENTS.md`), `context/README.md`, `logs/` and `notes/`.
- **The top folder of a Git repository (tracked, shareable context)**
  - It gets the same files, but the first line is `Context root: . · standard: …`, because the
    absolute path differs on every clone, and there is no `notes/`, because
    private writing never goes into a repository.

In a folder that held nothing, the first line ends with the current
project upgrade target, such as ` · version v0.4.0`. Counted as
nothing: `.DS_Store`; at a repository top, `.git`, `.gitignore`,
`.gitattributes` and `.gitmodules`; and, in either kind of root, a real
`.claude` folder (not a symlink) holding nothing but `settings.json`
and/or `settings.local.json` at its top, empty folders and `.DS_Store`
files, as Claude Code can leave before setup runs. Verified project wiring
and the selected internal source, including a custom checkout, also count
as installation material. Discovery skips that source when looking for
nested roots. In a migration, record adoption after the migration using
the `workbench-maintain` skill's *Upgrade a project*.

Init preserves existing user files and prints what to add by hand. If
`AGENTS.md` holds exactly the installer-created material, init completes
the template around it. An already valid root marker needs no edit.
When a move or scope change needs a marker update, keep the
adopted version or legacy number.

Before writing anything, it refuses (exit 2): a folder reached through a
symlink (pass the real path); a folder inside Git's own metadata (a `.git`
folder, or a bare repository: a file `HEAD` and folders `objects/` and
`refs/`); a folder inside a Git checkout below its top; a root inside a
repository root or inside another root's `context/`, `logs/` or `notes/`
(in any letter case); a repository top holding any root; a symlinked
`context/`, `logs/` or `notes/`; an unconfirmed project placement,
unavailable required Git metadata or an unusable `CHANGELOG.md`.
After wiring and scaffold are both in place, whole-root lint should exit
0 with no output.

Last, init registers the root if a list is enabled. It reports an omitted
registration separately and can still exit 0 when local setup succeeded.

### The list of known roots

- The personal default is `~/.agents/context-workbench-roots.txt`. It
  holds one absolute root path per line and is private to you. Install,
  check and uninstall preserve the list and its selection. When entering a root by hand, use
  the full path from `pwd -P`. A literal `~/` in a list entry is reported
  as unchecked. Tilde expansion is available when naming a folder on
  the command line.
- Scoped setup and audit default to no list access. Save a choice with
  `./install --roots-file PATH` or `./install --roots-file none`. In project
  mode add `--project DIR`. Show the setting privately with
  `./install --show-roots-file` and restore the mode's default with
  `./install --reset-roots-file` in the same mode. A saved choice belongs
  to one account, and in project mode to its confirmed installation.
- **Using a saved choice on another Linux node**
  - A new save can follow the same NFSv4 directory at the same path.
    Both nodes must verify the server address, port, mount source
    (`server:/export` as written) and directory identity. An older choice
    still works where you saved it. Save it again there to use it across
    nodes.
  - A node that can't verify NFS cannot replace a version-2 record.
    To choose a different list there, reset the saved choice first.
    Run `./install --reset-roots-file` in the checkout, adding `--project DIR`
    for project settings. This leaves the list itself in place.
  - v0.3.0 ignores saved roots-list choices. Older readers that know only
    the previous format cannot use, replace or clear a new NFS record.
    Before downgrading, use the newer installer to reset the choice if
    needed. [Personal skill settings](#personal-skill-settings) have a
    separate reset.
- Run a project script through its installed `.agents/context-workbench`
  path to use that project's saved choice. With a direct checkout path,
  use a single `--within` directory for the project. If you need additional
  permitted directories, use the installed project path. The working
  folder and named audit folders do not select a settings record.
- Use `--roots-file PATH` or `--roots-file none` on init or audit for a
  one-call choice. A failed selection stays unavailable. Discovery
  and explicitly named audits work independently of the list.
- Init reads the list to deduplicate before it creates or appends.
  A read-only list that already contains the root needs no write.
  A selected list inside Git must be ignored and untracked.
- Rerun init with the same list selection to register after a
  migration. If the current session can't register, a permitted user
  can edit the private list separately. Preserve its existing entries.
- An audit without folders reports the selected list and skips blank
  lines. Scoped audits count out-of-scope entries as unchecked and omit
  their paths. A disabled, missing, unreadable or empty list yields exit 2.

## `install [--check | --uninstall]`

Run `./install` from the top of the trusted Workbench checkout. Use
`--project DIR` to wire one project. Omit it for personal wiring.
Both modes support `--check` (read-only) and `--uninstall`. A clean
check exits 0 with no output. Findings exit 1 and errors exit 2.

### Personal wiring

`~/.agents/context-workbench` must be the selected checkout or a
compatibility link to it. For a custom location, put the link in place
before running `./install` or `./install --check`. To relocate an existing
checkout, verify it is clean, move it deliberately, add the compatibility
link and rerun install and its check. Install diagnoses an occupied or
incorrect slot. The checkout stays where you put it.

Install and check detect each tool by its home folder. Claude Code's is
`$CLAUDE_CONFIG_DIR` (default `~/.claude`) and Codex's is `$CODEX_HOME`
(default `~/.codex`). Both commands stop if neither folder exists. Use
absolute paths for either variable when set. When both skill folders are
the same folder, there is one link per skill.

For a detected Codex installation, `./install` warns and `./install --check`
reports a finding if `<codex home>/AGENTS.override.md` exists, including an
empty file or a dangling link. Codex chooses the first nonempty
instruction file, checking `AGENTS.override.md` before `AGENTS.md`.

- **`install`**
  - It links each of the Workbench's skills (a folder in the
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
- **`./install --check`**
  - It changes nothing. It reports, one line each: local
    changes in the clone (`git status`, listing the paths; Git's own
    environment variables are ignored), a missing or foreign skill link, a
    leftover link to a skill the clone no longer has, a missing import line, a
    missing or out-of-date Codex block, and a global Codex override path.
    No output and exit 0 means healthy. Findings exit 1. Errors exit 2.
- **`./install --uninstall`**
  - It removes only what install adds: links into the
    clone's `skills/` (current or retired), the import line (with the blank
    line install put before it), the Codex block (with its blank line). A file
    left empty is removed. It checks everything first, as install does.
    The clone and the list of known roots stay on disk.

### Project wiring

Use the checkout you chose for this project. For example, from a standalone
project with its checkout already at `.agents/context-workbench`:

```sh
project="$(pwd -P)"
src="$project/.agents/context-workbench"
"$src/install" --project "$project" --standalone
"$src/bin/context-init" --within "$project" "$project"
# Complete the scaffold's printed to-dos before lint.
"$src/install" --project "$project" --check
"$src/bin/context-lint" --within "$project"
```

Fill in the scaffold and complete its to-dos before the final lint. For
a custom source, set `src` to the actual checkout. Choose
`--parent-rules RELPATH` in place of `--standalone` when applicable
rules can be read from a file inside the project. If you run init
first, pass the placement option to both init and install. A new
location or checkout needs its own confirmation. [Project placement](standard.md#project-placement-and-filesystem-scope)

| Command | What it does |
|---|---|
| `./install --project DIR` | Keeps the selected source at the project's `.agents/context-workbench`, as a checkout or link. Adds the marked rules block to `AGENTS.md`, ensures `CLAUDE.md` imports it and links skills under `.agents/skills/` and `.claude/skills/`. Writes the local placement confirmation. |
| `./install --project DIR --check` | Checks the project wiring and placement without looking in the tool homes. Can pass before init. Use whole-root lint to check the scaffold. |
| `./install --project DIR --uninstall` | Removes local placement, generated skill links and the source link it owns. Removes the managed rules from private or untracked instructions. A Git-tracked `AGENTS.md` stays intact. The checkout, context, adopted version, ignore protection and Claude imports stay in place. |

- Project setup preflights conflicting paths and Git visibility.
  A custom internal checkout must already be ignored. Keep the source
  link, generated links and local placement record out of Git.
  With a linked worktree, pass repeatable `--within DIR` to the installer
  for additional permitted Git metadata directories as needed.
- If an `AGENTS.override.md` blocks setup, merge the required
  instructions into `AGENTS.md` and have the owner move the override
  aside. Then rerun the installer.
- To update a shared checkout, pull in that checkout, then rerun install
  and check for each project that uses it. If a tracked Workbench block
  differs, select a matching checkout or use `--update-rules` during an
  intentional update for project review.
- After uninstall, rerun project setup to keep using project wiring.
  To switch a shared project to personal wiring, review removal of the
  tracked project block with its maintainers, restore the personal standard
  field in the root marker and keep its adopted version.

#### Personal skill settings

Project installs use project skills only unless you opt in. These settings
actions need existing project wiring. Use one at a time, separately from
installation, `--check` and uninstallation.

| Command | What it does |
|---|---|
| `./install --project DIR --show-personal-skills` | Read-only. Prints your saved directories as a JSON array, in order. `[]` means project skills only. An unverifiable record also reads as `[]`. |
| `./install --project DIR --personal-skill-dir ABS ...` | Replaces your saved ordered list with the absolute directories given. Repeat the option for each one. Paths are saved without being opened. |
| `./install --project DIR --no-personal-skills` | Clears your saved list. |

- The list is one private file per OS account under
  `.agents/workbench-personal-skills/`, ignored by Git and kept apart from
  the shared placement record. Agents ask `--show-personal-skills` for it
  and never read the file. Install, check, init, lint and audit never open
  the saved directories and never add them to `--within`.
- **Before returning to an older installer**
  - The [same NFS checks](#the-list-of-known-roots) apply to this setting.
    An older installer such as v0.3.0 cannot use, replace or clear a new
    NFS personal skill record. Its project uninstall stops too.
  - Note your choices privately. To clear them, run
    `./install --project DIR --no-personal-skills` with the newer installer
    before switching back. Clear them first too if you need to replace a
    new record on a node that cannot verify its NFS identity.
- A normal install keeps a valid list. Uninstall removes yours, so a
  reinstall starts with project skills only.
- When a task calls for a personal skill, the Workbench scans the saved
  directories in order, only as far as the tool allows. A refused read ends
  the scan and further personal lookup that session, and the report names
  what went unchecked. A required skill that is unavailable blocks its step
  and dependent steps, not independent project checks.
- If clear or uninstall reports an invalid or unsafe record, the effective
  setting is project skills only. Workbench preserves the file and stops
  before changing the wiring. In a permitted terminal, the owner can move
  their own unexpected record to a private backup, or restore owner-only
  permissions on a recognized record, then run the settings command again.
  Leave another account's entry alone.
- Private settings require verifiable account ownership and permissions on
  Linux or macOS. Personal paths stay out of shared files, logs and check output.

### Version

`./install --version` shows the checkout and its project upgrade target
without making changes.

```text
Checkout: v0.4.0
Project upgrade target: v0.4.0
```

Run it from the Workbench checkout you use, including the checkout reached
through a project's source link. See [Workbench versions](versioning.md) for
examples and how to upgrade.

| Checkout state | Reported checkout |
|---|---|
| Clean, exactly at the matching annotated tag | `v0.4.0` |
| Past an annotated tag | `v0.4.0-2-g1a2b3c4` |
| No reachable annotated tag | Short commit, such as `1a2b3c4` |
| Changed or untracked files | Git description with `-dirty` |
| Git unavailable or check failed | `unknown` with the reason |

Git reads only the checkout's own metadata. It ignores inherited Git
variables and personal or system Git config and ignore files. It skips
lightweight tags and tags whose ref or tag object has a non-release name.
It does not inspect files inside submodules. Git can refresh a shared index
timestamp when reading a split index.

`--version` takes no other options. A missing or unusable changelog and a
conflicting exact tag both exit 2 with a diagnostic. The tag must match
the newest release heading even with uncommitted edits. When only Git is unavailable or fails, the command
still exits zero if it can report a validated project target.
