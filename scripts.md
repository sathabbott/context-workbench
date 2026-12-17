# The scripts

Start with what you want to check. Use the Workbench checkout selected
for the project. Run its installer as `./install` from the checkout.
**Bare `install` can run a system utility.** The other four scripts live
in that checkout’s `bin/` directory.

| I want to… | Use |
|---|---|
| Find the [folder that owns these files](#context-root-dir) | `context-root` |
| [Check a project or a changed file](#context-lint---audit-path) | `context-lint` |
| [Check links, dates, sizes and permissions](#audit-findings) | `context-lint --audit` |
| [Review permission markers in one instruction file](#context-lint---audit-permissions-absolute_instruction_file) | `context-lint --audit-permissions` |
| [Check several projects and their installations](#context-audit-folder) | `context-audit` |
| [Check a tool’s memory folder](#context-audit---memory-directory---original-project-project) | `context-audit --memory` |
| [Create the context files](#context-init-dir) | `context-init` |
| [Install, check or remove Workbench](#install---check----uninstall) | `./install` |
| [Check instruction sizes before upgrading](#preview-an-upgrade) | `./install --check-upgrade` |
| [Find the checkout release and upgrade target](#version) | `./install --version` |

## How to read the result

Read the exit status before interpreting the output. An error or an
unavailable check returns **2**. Look for which part couldn’t run,
even if you got some results.

- **`context-root`**
  - 0 with a path identifies the root. Silence with 0 means **no root**.
- **`context-lint`, including both audit options**
  - 0 means clean. Plain lint is silent. A 1 means problems, audit
    findings or permission markers, depending on the option.
- **`context-audit`**
  - 0 means the checks passed. A 1 means findings or a named folder
    with no root.
  - With `--memory`, 0 means both folders exist. A 1 means the original
    project is absent and its parent exists.
- **`context-init`**
  - 0 means setup finished. Read any `to do:` lines.
- **`./install`**
  - 0 means it finished. A clean `--check` is silent. A 1 means
    `--check` found something to fix or `--check-upgrade` found an
    instruction set that would exceed the limit.
  - With `--version`, read both lines even on success. A 0 means
    Workbench could report the target, even if Git couldn’t identify
    the checkout.

A matching frozen instruction copy alone gives plain lint exit 0 and
audit exit 1. Keep the matching copy. A hash mismatch gives exit 1 in
both and calls for checking the original. A valid permission marker
prompts a review of the grant and its scope. If a required check is
unavailable, preserve the completed results and report exit 2 without
calling the audit complete. Verify the intended folder if discovery
finds no root. A named folder with no root gives 1, and an entry without
a root on a known-roots list gives 2.

The scripts use Python 3.9.25 or later and its standard library. They make
no network requests and write no bytecode. Git queries are read-only.
Templates and the changelog come from the same checkout.

## Two checks you can run now

Start at the top of a project that already has context files.
Choose your installation in each step. These examples use the default
checkout locations. If you chose another checkout, use its `bin/`
directory. Include any extra approved `--within` paths on both commands.

1. **Which project will the check read?**

   - **Personal installation**
     - `~/.agents/context-workbench/bin/context-root "$(pwd -P)"`
   - **Project installation**
     - `.agents/context-workbench/bin/context-root --within "$(pwd -P)" "$(pwd -P)"`

   Expect the physical path of the folder holding `context/README.md`.
   If the path is missing or wrong, check [which rules apply](standard.md#how-an-agent-finds-the-root)
   before continuing.

2. **Are the context files in order?**

   - **Personal installation**
     - `~/.agents/context-workbench/bin/context-lint`
   - **Project installation**
     - `.agents/context-workbench/bin/context-lint --within "$(pwd -P)" "$(pwd -P)"`

   A clean check prints nothing and exits 0. If it lists findings,
   [read what each message means](#context-lint---audit-path).

[Project wiring](#project-wiring) · [Personal wiring](#personal-wiring) · [List of known roots](#the-list-of-known-roots) · [Personal skills](#personal-skill-settings)

## Filesystem scope

- Pass `--within DIR` to `context-root`, `context-init`, `context-lint` or
  `context-audit` to limit project-data access to a real absolute directory.
  Repeat it to allow multiple directories. A project installation uses the
  directory of its instructions as its normal boundary. Pass it explicitly
  in terminal commands. Inside a project-wired folder, even a personal
  checkout can detect the project scope and leave the personal list alone.
- Scoped tools always exclude the account’s top-level notes folder,
  even without a home context root. They cannot inspect home for
  activation. Keep project placements and linked checkouts outside
  that folder. Confirm any move with the owner before upgrading.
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
- The [size budget](#whats-the-size-budget) is the same for every root
  in an audit. The label describes the scope of the whole audit.
  A scoped audit prints `Scoped lint budget` and passes its scope to
  lint. An unscoped audit prints `Lint budget` but still passes
  `--within` to lint for each root with a project installation.
- Recursive scoped instruction checks skip the project's top-level
  `.workbench-tmp/`. Keep disposable runtime files and caches there.

### Home checks

Use only the trusted personal installation at the physical account home
with matching `HOME`. Before setup, review known local tools, scheduled
checks and private list readers with the owner. Older versions can walk
all of home even through a stale child entry. Exclude those routes first.
Defer activation if unsure. Follow [the setup guide](getting-started.md#optional-home-context).

- **Creation** · `~/.agents/context-workbench/bin/context-init --home "$HOME"`
  - Ordinary init refuses home. The explicit command requires unused
    paths. It stages the real index at `~/context/README.md.new`, writes
    the home marker without `verified`, the conditional pointer and the
    Claude import in that order, then creates empty logs and notes folders.
    It checks the generated files before an exclusive rename activates
    `context/README.md`. Unsupported exclusive rename stops setup.
    Clients can see the instructions before discovery finds an active home.
    Preserve the generated guidance. Append approved rules after it.
    Keep extra imports out of both client files. Use regular files
    without hard links in the managed trees.
- **Discovery** · `context-root`
  - The exact staged index and a pristine prefix starting with
    `WORKBENCH.md` are inactive. The search continues. A staged index
    alone is ambiguous. An active index requires valid home instructions,
    with or without verification. Lost markers or indexes, conflicting
    evidence and a verified home without an index stop the check.
    Respect prior evidence of activation even if a restored snapshot
    looks fresh. [Troubleshooting](getting-started.md#personal-home-setup-stopped)
- **Lint and audit** · `context-lint "$HOME"` and `context-audit "$HOME"`
  - Home lint checks the three instructions and the context and log
    trees. Notes stay closed. Give other context roots separately.
    Audit counts skipped home references without naming or probing the
    destinations. A named or listed child resolving only to home is
    unchecked even if home already passed. Check global client wiring
    separately with `install --check`.
- **Optional registration after verification**
  - Recheck every list consumer first. If safe and approved, use
    `~/.agents/context-workbench/bin/context-init --home --register-home "$HOME"`.
    Respect a disabled list. Leave home unlisted when uncertain.
    Use a private file with one link and no symlinks in its path.
    Keep lists and scoped commands outside home’s private notes.
    Scoped tools cannot check home for activation, so they always
    exclude that notes folder.

## `context-root [dir]`

Ask `context-root` for the project that owns a folder. Omit `dir` to
start in your working directory.

| Result | Meaning |
|---|---|
| Absolute path, exit 0 | This is the nearest root. |
| No output, exit 0 | There’s no root here. |
| Message on standard error, exit 2 | Discovery failed. Check the reason before continuing. |

Use the real path. On macOS, `/tmp` is a symlink. `pwd -P` prints the
physical path. Run `context-root --help` or `context-root -h` on its own
for help on standard output and exit 0. An invalid call exits 2.

- **Which folder wins?**
  - The search starts with `dir` itself and works upward. A
    `context/README.md` starting with `---` and a `status:` line in the
    header identifies a root. The nearest one wins for workspaces
    and repositories.
  - A marked Workbench root with a missing or unrecognisable index
    stops discovery. So does a workspace marker in `WORKBENCH.md` naming
    a different physical path, or a repository marker that needs
    unavailable Git metadata.
- **What if you’re in a linked Git worktree?**
  - If the first search finds only home or no context root, it tries the
    main checkout before falling back to home.
    Personal discovery uses the first entry from
    `git worktree list --porcelain -z`. Scoped discovery checks the
    metadata and main checkout inside the declared directories.
  - Discovery is unavailable if required metadata or parent rules are
    outside the scope.
- **What else can stop the search?**
  - The command never follows a symlink. It reports an error for a
    symlinked `context/` or `context/README.md`, or if the path to
    `dir` or the main worktree crosses a symlink.
  - An unreadable file or folder, or a failed Git command inside a
    checkout, also yields exit 2.

## `context-lint [--audit] [PATH...]`

### Which files will lint check?

For home the [bounded checks](#home-checks) take precedence over all
general traversal, changed-path, link and installation checks below.

| You give it… | It checks… |
|---|---|
| No paths | The whole root containing the working directory |
| Absolute file paths | The changed files, under each one’s own root |
| An absolute folder path | The folder and its contents, respecting child roots |
| A move or deletion | Include the old paths too so it can check the index |

A relative path or a path with no root is an error. Use a physical
path to the root. Lint assigns each path to its nearest
Workbench root. The marker in `WORKBENCH.md` keeps that boundary even
if the index is broken or missing.

### What gets checked?

- **`context/README.md`**
  - The index needs a valid header. Each row must point to an existing
    file or folder of the right kind. Every other context file needs coverage.
- **Other files in `context/`**
  - The index must cover them. Markdown files also need a valid header
    and must fit the size budget.
- **Markdown files in `logs/`**
  - The same header and size rules apply. Logs stay out of the index.
- **The root’s `AGENTS.md`**
  - It must be a regular file within budget, with the right
    [first line and sections](#the-roots-agentsmd).
- **Another `AGENTS.md` or `AGENTS.override.md`**
  - Each set of instructions affected by adding, changing, moving or
    deleting the file must fit the budget. Lint checks each branch
    separately. A nonempty `AGENTS.override.md` takes precedence.
- **A path that no longer exists**
  - No index row should still name it.
- **A folder**
  - Lint checks the files below it. A child root gets its own check.

- **Which paths in a header get checked?**
  - Lint checks that each `superseded-by` path pointing into this
    root’s `context/` or `logs/` exists. It skips paths outside those
    folders. Separate multiple paths with commas and no spaces.
    A value with a space counts as a description.
- **What if the index is a symlink?**
  - Lint reports a problem wherever it needs the index. It never
    treats the index as empty. An unreadable index is an error.

### What’s the size budget?

Both installations use **32,768 bytes (32 KiB)**. Lint no longer reads
Codex’s `config.toml`. If you lowered `project_doc_max_bytes`, a file
can pass the default check and still be too long for Codex.

Pass your limit as a positive whole number of bytes. For 16 KiB add
`--budget-bytes 16384` to the [upgrade preview](#preview-an-upgrade),
the install step, `context-lint` and `context-audit`. Keep any
`--within` flags and paths. The option applies to that call only.
Leave it off `install --check` and `install --version`.

To use your limit every time, add the option to your usual commands
or put a reminder in your [personal rules](make-it-yours.md#where-things-go)
outside the installer’s block. Keep personal limits out of shared project
files. [What counts toward the limit](standard.md#the-size-budget)

### The root’s AGENTS.md

The pointer names the sibling `WORKBENCH.md`. Pass either file to lint
to check the pair. Lint measures instruction bytes in `AGENTS.md`.
Audit inspects its permission markers and checks links in both files.
A legacy root can keep its inline instructions until migration.
A missing or conflicting pair is an error.

- **First line of `WORKBENCH.md` (legacy `AGENTS.md`)**
  - Use `Context root: .` at the top of a Git repository with a
    `.git` file or directory beside the instructions. An absolute path
    there would be private and wrong in other clones.
  - Use `Context root: <absolute path>` in a workspace context root. Lint
    never follows a symlink for the root’s instructions.
  - The standard field selects personal or project wiring. Project
    wiring requires the configured source and confirmed placement.
  - After [verification](versioning.md), the final field is
    ` · verified vMAJOR.MINOR.PATCH` or ` · verified vMAJOR.MINOR.0-rc.N`
    for a private release candidate. Use whole numbers without leading
    zeros, with N starting at 1. Lint compares only major and minor.
    It accepts an old ` · version vMAJOR.MINOR.PATCH` or
    ` · change N` for 0 through 3. A newer major or minor, malformed
    field or extra field is a finding. Patches in the same minor pass.
- **Third-party checkouts**
  - Each row names one existing folder with a `.git` entry. Use a path
    relative to the root. Leave out `..` and the root itself.
- **Frozen instruction copies**
  - Lint checks this section once per root in every run.
    [Check the list and hashes](#how-frozen-copies-are-checked)

### Where does lint stop?

- **Child roots**
  - The parent checks the marker and index header at each child
    boundary, whether the child is a workspace context root or a repository.
    Run lint in the child for its own files. Parent audit and
    frozen-copy references respect the same boundary.
- **Linked worktrees**
  - For a worktree outside every root, lint uses the main checkout
    as [root discovery](#context-root-dir) does.
  - Whole-root lint includes such linked worktrees when the main
    checkout belongs to this root and the path crosses no symlink.
    Scoped checks need access to the relevant worktrees and Git metadata.
- **Other paths**
  - Normal checks exclude listed third-party checkouts and their
    covered worktrees. Other unrelated paths are ignored. Lint never
    reads `notes/`.
  - A symlink in `context/` or `logs/`, or a symlinked folder below
    the root on the way to a path, is a problem. Lint checks the
    symlink itself and stops there.

### How frozen copies are checked

List one file per row in *Frozen instruction copies*. The first cell
holds a relative path, bare or in backticks. The second holds its
SHA256 hash in 64 lowercase hexadecimal digits.

- **Which files qualify?**
  - Use a workspace context root. The file must be named `AGENTS.md` or
    `AGENTS.override.md` and sit strictly below the root, outside any
    nested Git checkout.
  - Stay outside `context/`, `logs/` and `notes/`, including aliases
    your filesystem recognises. No symlink may appear along the way.
  - Use a plain path with no empty, `.` or `..` components and no
    trailing slash. A second row for the same file, even under a
    case alias, disqualifies both rows.
- **What does lint read?**
  - It opens only eligible files for hashing. It never parses them.
    A missing file, ineligible row, duplicate or hash mismatch is a
    finding. An unreadable file is an error.
  - A matching copy skips only its own instruction-size check in
    the plain folder where Codex loads it alone. `--audit` reports it.

### What can lint read?

- The root’s instruction pair (or legacy `AGENTS.md`), `context/`,
  `logs/`, the selected checkout’s `CHANGELOG.md` and required local
  placement and Git metadata.
- Lint enumerates names for instruction sizing, reads child instructions
  to identify boundaries and hashes eligible frozen copies. The one
  exception to the symlink rule is sizing an instruction file as Codex
  reads it. Check permission for the names and files before a whole-root
  scan. Check each child root separately.
- Audit also looks up [relative link targets](#audit-link-checks).
  Confirm access for targets in scope and report any unchecked scope.

### Read the lint result

- **Exit 0**
  - No output. The requested checks passed.
- **Exit 1**
  - One `path: problem` line per finding. Home paths start with `~/`.
    After ten lines you’ll see `… N more`. Use `--audit` for the full list
    and the additional checks below.
- **Exit 2**
  - Read the error on standard error. Common causes include a path
    with no root, unreadable files, an unusable changelog
    (a malformed release heading or missing baseline) or a failed Git
    command inside a checkout. A crash is an error too.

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
- **Verification**
  - Audit reports a missing field, an older minor or a legacy record.
    It can’t determine whether a fresh setup was interrupted. It never
    advances a version or compares patch levels.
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
  - The root's instruction pair (legacy `AGENTS.md`), home
    `CLAUDE.md` during a home check, and Markdown files in `context/`.
    It skips `history` files, logs and the index's *Old names* as sources.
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
    `#anchor` alone) is a file in the root's instruction pair
    (legacy `AGENTS.md`) or Markdown in `context/` or `logs/`.
    History and logs can supply anchors even when skipped as sources.
    The fragment must match, ignoring case, a heading's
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
- Checks personal wiring once when an unconfined audit reaches a
  non-home context root using the personal installation. For other
  requests, check personal wiring separately when needed. An invalid,
  inaccessible or linked target is identified by position so the
  diagnostic can omit its path.
  Scoped audits leave the tool homes alone and report personal
  installation health as unavailable.
- Reports lint, installation health and, when using a list, all-roots
  coverage with separate counts of completed and unavailable root and
  installation checks. It shows blocked entries separately when no
  root could be confirmed. An alias shares the root's earlier lint outcome.
  The command changes no files and preserves child diagnostics. Exit 0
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

For home, use [Home checks](#home-checks) instead. Elsewhere create
the files for a context root from the selected checkout’s
templates. Omit `dir` for the current folder. With a project
installation, pass `--within DIR` and the root path. Use the placement
confirmed by the installer. If you run init first, give both commands
`--standalone` or `--parent-rules RELPATH` as appropriate.

- **Workspace context root**
  - The first line of `WORKBENCH.md` starts with `Context root: <absolute path>`.
    Use `notes/` for private writing.
- **Top of a Git repository**
  - The first line starts with `Context root: .`. Keep private writing
    outside the repository.

Both get `AGENTS.md` with a pointer, `WORKBENCH.md` with the standard field, `CLAUDE.md` containing
`@AGENTS.md`, `context/README.md` and `logs/`. The index date uses
the local UTC offset, for example `as-of: 2026-11-17 · UTC-0600`.
Set `TZ` for the command if the user chooses another time zone.

- **What happens to existing files?**
  - Init preserves your files and prints what’s left to do. If
    the installer created the pair, init adds the marker and version
    guidance in `WORKBENCH.md` and fills an untouched `AGENTS.md`.
  - Leave a valid root marker alone. If a move or scope change needs
    a marker correction, keep the [version field](versioning.md#2-check-your-project).
- **When does setup record the version?**
  - Init leaves a new root unverified. Keep the `Fresh setup:` line
    and project path if you pause. When the target on that line matches
    the current project upgrade target, finish that root with [Verify a
    release](skills/workbench-maintain/SKILL.md#verify-a-release).
    For `Existing work:`, missing evidence or a changed target, use
    [Upgrade a project](skills/workbench-maintain/SKILL.md#upgrade-a-project).
  - A Python environment such as `.venv/` counts as existing work.
    The items below can be present in an otherwise empty project.
    - `.DS_Store` and, at a repository top, `.git`, `.gitignore`,
      `.gitattributes` and `.gitmodules`.
    - A real `.claude/` directory containing only `settings.json` or
      `settings.local.json` or both at its top, empty folders and
      `.DS_Store` files.
    - Verified project wiring and the selected internal checkout,
      even at a custom location. Discovery skips that checkout when
      checking for nested roots.
- **What stops init before it writes (exit 2)?**
  - A path through a symlink, or a symlinked `context/`, `logs/` or
    `notes/`. Use real paths.
  - A folder inside Git metadata, including `.git/` and bare repositories
    identified by a `HEAD` file and `objects/` and `refs/` directories.
  - A folder below a Git checkout’s top, a root inside a repository
    root, or a repository top already holding another root.
  - A folder inside another root’s `context/`, `logs/` or `notes/`,
    in any letter case.
  - Unconfirmed project placement, unavailable required Git metadata
    or an unusable `CHANGELOG.md`.
- **What do I check afterwards?**
  - Read the to-do list and the registration result. If a
    [list of known roots](#the-list-of-known-roots) is enabled, init
    tries to register the root last. Local setup can succeed with exit
    0 even if registration was skipped.
  - After the installation and context files are in place, lint the
    whole root. Expect no output and exit 0.

### The list of known roots

- **For either installation, even if you skip home setup**, use a regular
  private file with one hard link. Give its real path without symlinks,
  including the parent directories. Choose another list if necessary
  and confirm its contents before registration. Keep it outside the
  home notes folder.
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
  to one account, and with a project installation to its confirmed installation.
- **Do you keep your home folder in Git?**
  - The installer saves a personal choice separately from the list.
    Keep `.agents/workbench-personal-roots-settings/` untracked and
    ignored in that repository. Otherwise the installer refuses to
    save the choice. You can still name a list for one run.
- **Does the installer say `No module named 'workbench_roots'`?**
  - Check that you have the complete Workbench checkout. Keep any
    [local changes](README.md#recover-from-local-changes-in-the-installed-copy)
    before restoring missing files. The module comes with the Workbench.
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

### Preview an upgrade

Before changing project files, use the selected release’s installer
to check whether the [instructions will fit](standard.md#the-size-budget).
Check each affected root before refreshing a shared installation.
Use the original settings and [size limit](#whats-the-size-budget).

- **Personal installation**
  - Set `root` to the project’s absolute path. Run
    `./install --check-upgrade "$root"`. The refresh leaves that
    project’s instructions alone. The preview reports a change to
    the personal Codex file separately. If that file alone would
    exceed the limit, pause and ask its owner. Moving project
    instructions can’t help. If the personal file would also
    change a project instruction chain, the preview stops.
    Check the selected tool home with the owner before proceeding.
- **Project installation**
  - [Confirm placement](getting-started.md#install-inside-one-project)
    before running project code. Set `project` to the project’s
    absolute path. Use the original `--within` flags with this command.

    ```bash
    ./install --project "$project" --check-upgrade
    ```

  - This previews tracked rules too.
    Use `--update-rules` only on the approved install step.

The preview writes nothing. It reports the limit and the directory
that leaves the least room in the root’s `AGENTS.md`. For example,
if a subdirectory adds 3,000 bytes, the root can use at most
32,768 − 3,000 = 29,768 bytes at the default limit. Compare Current
and Refresh for that instruction chain. For a legacy split, the preview
measures the text the installer would move. For an existing pair, it
measures the planned refresh of that pair. Separate totals show all of
`WORKBENCH.md`, including the size if its field advances. Check the
exact owner-approved text and any intermediate changes before editing.

- **0 · The preview fits**
  - Have `workbench-maintain` [check the actual text](skills/workbench-maintain/SKILL.md#check-sizes-before-an-upgrade)
    before continuing. Include earlier upgrade steps, local wording
    and any replacements.
- **1 · The preview goes over**
  - Check the actual text here too. A replacement can be smaller
    than an addition. If you need more space, review
    [one plan for the moves](skills/workbench-maintain/SKILL.md#make-room-during-an-upgrade).
    Without agreement or a safe fit, keep the originals and pause.
- **2 · The check couldn’t finish**
  - Stop before writing and resolve the error. For example, a
    subdirectory’s instructions might link back to a file that will
    change during the upgrade, or the link might only start working
    after installation. Counting the old size could hide an overflow.
    Keep the link and review it with the owner.

A project refresh that changes the instructions checks the existing
version field against the selected checkout's changelog and measures
its own proposed rules before changing any wiring. A later reduction can’t make an oversized
refresh safe. After the update run the usual `--check` and project
checks with `workbench-maintain`.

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

#### What will the installer change?

- **Claude Code**
  - Adds a marked pointer to `<claude home>/CLAUDE.md`.
  - Links each skill at `<claude home>/skills/<name>`.
- **Codex**
  - Adds the same pointer in a marked block in `<codex home>/AGENTS.md`.
  - Links each skill at `~/.agents/skills/<name>`.

- **Rules**
  - The managed pointer tells both clients to select the project's mode
    from its instructions before opening the home template. A project
    installation skips the home pointer. For personal use, the client
    reads `~/.agents/context-workbench/templates/WORKBENCH.md` separately.
    An old Claude import counts only outside fenced and indented code.
    Codex’s block runs from `<!-- BEGIN context-workbench: … -->`
    to `<!-- END context-workbench -->`. Install replaces it in place or
    appends one after a blank line.
- **Skills**
  - Each checkout folder under `skills/` with a `SKILL.md` gets a link.
    The installer removes links to retired skills. It treats any link
    targeting a direct child of this checkout’s `skills/` as its own.
- **Before the first change**
  - The installer works out every change first. It stops with exit 2
    and names the path if any of these checks fail.
    - A skill link’s place is taken by something else, its parent
      isn’t a folder or the checkout’s `skills/` is missing or unreadable.
    - A needed file isn’t a regular UTF-8 file, or a destination
      can’t be written.
    - `CLAUDE.md` or `AGENTS.md` is a symlink and needs a write.
    - `CLAUDE.md` ends inside an unclosed code block, or the markers
      in `AGENTS.md` are malformed or repeated.
- **While it writes**
  - Files keep their line endings and modes. Install uses a temporary
    file and renames it into place only if the original contents still
    match. It prints each change as it goes.
  - A later failure leaves the changes already printed in place.
    Fix the problem and rerun the command. Running it twice is fine.

#### Check or remove a personal installation

- **`./install --check`**
  - This read-only check reports local changes in the clone using
    `git status`, with Git’s own environment variables ignored.
  - It lists missing, foreign or obsolete skill links, missing or
    outdated marked pointers and a global Codex override path.
    It prints one line per finding.
- **`./install --uninstall`**
  - After the same checks, it removes the skill links it owns and
    the recognized marked pointers or legacy wiring in both clients.
    It removes the blank lines it added. If the block was edited and
    the installer cannot recognize it, stop and follow its message.
  - It removes an instruction file left empty. The checkout and
    private list of known roots stay where they are.

### Project wiring

Use the checkout you chose for this project. In a fresh standalone
project, start in the project folder with the checkout already at
`.agents/context-workbench`.

- **An enclosing workspace sets rules**
  - Replace `--standalone` with `--parent-rules RELPATH` pointing to
    the current permitted rules inside this project. If the rules
    aren’t available, stop before setup.
- **The context files already exist**
  - Keep them. Skip `context-init`.
- **You chose another checkout**
  - Set `src` to its actual path. For shared checkouts or linked
    worktrees, use the original permitted [scope](#filesystem-scope).

```sh
project="$(pwd -P)"
src="$project/.agents/context-workbench"
"$src/install" --project "$project" --standalone &&
  "$src/install" --project "$project" --check
```

Stop if installation or the check fails. Only for a new root, run

```sh
"$src/bin/context-init" --within "$project" "$project"
```

Complete the printed to-dos, then lint the root.

```sh
"$src/bin/context-lint" --within "$project" "$project"
```

If you run init first, pass the placement option to both init and
install. A new location or checkout needs its own confirmation.
[Project placement](standard.md#project-placement-and-filesystem-scope)

| Command | What it does |
|---|---|
| `./install --project DIR` | Keeps the selected source at the project's `.agents/context-workbench`, as a checkout or link. Adds the marked rules block to `WORKBENCH.md` and its pointer to `AGENTS.md`, ensures `CLAUDE.md` imports it and links skills under `.agents/skills/` and `.claude/skills/`. Writes the local placement confirmation. |
| `./install --project DIR --check` | Checks the project wiring and placement without looking in the tool homes. Can pass before init. Use whole-root lint to check the scaffold. |
| `./install --project DIR --uninstall` | Removes local placement, generated skill links and the source link it owns. Removes an owned installer-only pair. Tracked or initialized pairs stay intact. The checkout, context, version field, ignore protection and Claude imports stay in place. |

- Project setup preflights conflicting paths and Git visibility.
  A custom internal checkout must already be ignored. Keep the source
  link, generated links and local placement record out of Git.
  With a linked worktree, pass repeatable `--within DIR` to the installer
  for additional permitted Git metadata directories as needed.
- If an `AGENTS.override.md` blocks setup, merge the required
  instructions into `AGENTS.md` and have the owner move the override
  aside. Then rerun the installer.
- To [update a shared checkout](README.md#update), preview each affected
  project before the first refresh. Rerun install and check for each
  project that uses it. If either file is tracked or a managed rules block
  differs, select a matching checkout or use `--update-rules` during an
  intentional update for project review.
- After uninstall, rerun project setup to keep using project wiring.
  To switch a shared project to personal wiring, review removal of the
  tracked project block with its maintainers, restore the personal standard
  field in the root marker and keep its version field.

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
