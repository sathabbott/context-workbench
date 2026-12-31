# The scripts

Start with what you want to check. Use the Workbench checkout selected
for the project. Run its installer as `./install` from the checkout.
**Bare `install` can run a system utility.** The table uses short names
for the context scripts in `bin/`. Use their paths as in [Two checks you can
run now](#two-checks-you-can-run-now). Replace the capitalized arguments
with your actual paths.

| I want to… | Use |
|---|---|
| Find the [folder that owns these files](#context-root-dir) | `context-root` |
| [Find tasks and holds in one project](#current-work) | `context-status [dir]` |
| [Check a project or a changed file](#context-lint---audit-path) | `context-lint` |
| [Check links, dates, sizes and permissions](#audit-findings) | `context-lint --audit` |
| [Review permission markers in one instruction file](#context-lint---audit-permissions-absolute_instruction_file) | `context-lint --audit-permissions ABSOLUTE_INSTRUCTION_FILE` |
| [Check several projects and their installations](#context-audit-folder) | `context-audit` |
| [Check a memory folder and its original project](#context-audit---memory-directory---original-project-project) | `context-audit --memory DIRECTORY --original-project PROJECT` |
| [Create the context files](#context-init-dir) | `context-init` |
| [Install, check or remove Workbench](#install---check----uninstall) | `./install` |
| [Preview an upgrade with a personal installation](#preview-an-upgrade) | `./install --check-upgrade ROOT` |
| [Preview an upgrade with a project installation](#preview-an-upgrade) | `./install --project DIR --check-upgrade` |
| [Preview selected projects](#preview-an-upgrade) | `context-audit --check-upgrade [FOLDER...]` |
| [Compare a project with the tools](#version) | `./install --compatibility ROOT` |
| [Verify a release before switching](versioning.md#verify-the-release-on-main) | `python3 -IB bin/verify-release.py URL latest` |
| [Find the checkout release and upgrade target](#version) | `./install --version` |

## How to read the result

The *exit status* is the number the command returns. In Bash or Zsh,
run `echo "$?"` immediately afterwards to see it. **2** means an
error or an unavailable check. Keep any results you got and check what
failed before continuing.

- **`context-root`**
  - 0 with a path identifies the root. Silence with 0 means **no root**.
- **`context-status`**
  - 0 can include gaps to review. A 1 means a broken record. Read the
    [last line](#current-work) to check for missing output.
- **`context-lint`**
  - Plain lint is silent on 0. A 1 means a violation.
  - With `--audit-permissions`, 0 means no markers. A 1 means review
    the markers, including valid ones.
- **`context-lint --audit` and `context-audit`**
  - **0 can include reminders.** A matching [frozen copy](#how-frozen-copies-are-checked)
    passes. A project can pass and still need an upgrade.
  - 1 means a violation, such as a changed hash. Check the original.
    A missing root gives 2 whether you named the folder or listed it.
  - [Run audits from a script?](#automated-audits)
- **`context-audit --memory`**
  - 0 means both folders exist. A 1 means the original project is
    absent and its parent exists.
- **`context-init`**
  - 0 means the command finished. Read `created:`, `to do:` and
    `known roots:` when present. A project can still need edits,
    registration or [release verification](skills/workbench-maintain/SKILL.md#verify-a-release).
- **`./install`**
  - 0 means it finished. A clean `--check` is silent. A 1 means
    `--check` found something to fix or `--check-upgrade` found
    a blocker such as a size excess or edited rules. With `--compatibility`,
    1 means stop project work.
  - With `--version`, read all three lines even on success. A 0 means
    Workbench could report the target, even if Git couldn’t identify
    the checkout.

The scripts use Python 3.9.25 or later and its standard library.
Run as shown, they write no bytecode. The installer and context
scripts work offline. Their Git queries are read-only.
Templates and the changelog come from the same checkout.

**`verify-release.py` contacts `origin`.** It fetches main and the
requested tag. With `--local-tag` it fetches only main. Local Git
references can change even on failure. Only `--check-fetch` works
offline and makes no changes.

## Two checks you can run now

Start in the *context root*, the project folder holding `context/README.md`.
Use the chosen installation throughout. If you chose another checkout,
use its `bin/` directory. Keep all approved [scope options](#filesystem-scope)
on both commands.

**Before you start**, confirm [project placement](standard.md#project-placement-and-filesystem-scope)
for a project installation. Check access to [what lint can read](#what-can-lint-read).
Whole-root lint can list names throughout the project and inspect linked
worktrees. Even a single-file check can read [frozen copies](#how-frozen-copies-are-checked)
elsewhere in that root. If access is unclear, stop and ask the owner.

1. **Which project will the check read?**

   - **Personal installation**
     - `~/.agents/context-workbench/bin/context-root "$(pwd -P)"`
   - **Project installation**
     - `.agents/context-workbench/bin/context-root --within "$(pwd -P)" "$(pwd -P)"`

   Expect the physical path of the folder holding `context/README.md`.
   If the path is missing or wrong, check [which rules apply](standard.md#how-an-agent-finds-the-root)
   before continuing.

2. **Are the context files in order?**

   If you changed the [size budget](#whats-the-size-budget), add
   `--budget-bytes N` to the lint command below and to any later
   `context-audit`. Replace `N` with your limit in bytes. Leave it
   off `context-root`.

   - **Personal installation**
     - `~/.agents/context-workbench/bin/context-lint`
   - **Project installation**
     - `.agents/context-workbench/bin/context-lint --within "$(pwd -P)" "$(pwd -P)"`

   A clean check prints nothing and exits 0. If it lists findings,
   [read the lint result](#read-the-lint-result).

[Project wiring](#project-wiring) · [Personal wiring](#personal-wiring) · [List of known roots](#the-list-of-known-roots) · [Personal skills](#personal-skill-settings)

## Filesystem scope

- Pass `--within DIR` to `context-root`, `context-init`, `context-lint` or
  `context-audit` to limit project-data access to a real absolute directory.
  Repeat it to allow multiple directories. A project installation uses the
  directory of its instructions as its normal boundary. Pass it explicitly
  in terminal commands. Inside a project-wired folder, even a personal
  checkout can detect the project scope and leave the personal list alone.
  Listing a subfolder as well as its parent still lets the tools find
  the project above it. A separate installation in that subfolder keeps
  its own boundary, even before you create a context root.
- **Creating a root with `context-init`?**
  - Passing `--within` selects project setup, even from a personal
    checkout. Confirm the parent rules and follow [Install inside one
    project](getting-started.md#install-inside-one-project). If the
    project selects personal setup, use its personal installation
    and omit `--within`. Stop if the installation or parent
    instructions are unclear.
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
    Audit counts skipped home links and rows under *Third-party checkouts*
    and *Frozen instruction copies*. It never probes those destinations
    or checks those hashes. A named or listed child resolving only to home is
    unchecked even if home already passed. Check global client wiring
    separately with `~/.agents/context-workbench/install --check`.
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

**Need all enclosing roots?** Add `--chain`. The command checks the full
route before printing it, outermost first. Each `Root` or `Home` is followed
by the instruction paths to read separately. A child skips home’s index
body, topics and logs. For a Git root the next search starts above its
main checkout. For a submodule use its checkout, never the metadata
folder. If the main repository is bare, use the rooted worktree’s
own parent. For a project installation first confirm placement and
parent rules, then keep `--within`. The chain stops at the confirmed
boundary. Check the task root, installation and any listed boundaries.
The list identifies required files. It cannot tell which ones you’ve
read. Read any missing instructions separately. An error returns 2
with no partial chain.

- **Which folder wins?**
  - The search starts in `dir` and works upward. It looks for
    `context/README.md` starting with `---` and a `status:` line in
    the header. In a plain workspace, a marker must name the physical
    folder. With a personal installation, `--chain` uses that folder’s
    parent even if a sandbox shows an empty, read-only `.git`. A saved
    repository placement still needs Git metadata. A marked root with
    a missing or unrecognisable index stops discovery.
  - A path alone doesn’t verify the instructions. [Lint the root](#two-checks-you-can-run-now)
    to check the marker, including `Context root: .` at a Git
    repository top. Scoped project discovery also needs access to
    required Git metadata and saved placement.
- **What if you’re in a linked Git worktree?**
  - If the first search finds only home or no context root, it tries the
    main checkout before falling back to home.
    Personal discovery uses the first entry from
    `git worktree list --porcelain -z`. Scoped discovery checks the
    metadata and main checkout inside the declared directories.
  - A submodule with its own root wins. Otherwise the tools check
    whether the containing checkout tracks it as a submodule before
    following that checkout to its main project. A directory inside
    Git metadata can’t supply project rules.
  - Required metadata may be outside the allowed folders. This can be
    normal for Git. Stop and use a permitted checkout, request narrow
    read access where allowed or set up a self-contained copy.
    An owner can point you to the expected `WORKBENCH.md` for diagnosis.
    Verify the relationship within the approved scope before continuing.
- **What else can stop the search?**
  - The command never follows a symlink. It reports an error for a
    symlinked `context/` or `context/README.md`, or if the path to
    `dir` or the main worktree crosses a symlink.
  - An unreadable file or folder, or a failed Git command inside a
    checkout, also yields exit 2.

## Current work

Run `bin/context-status [--within DIR]... [dir]` **after startup** in a
private session with permission to read the whole project’s active context.
For a project installation keep `--within` and its other approved directories.
Use the selected installation’s script. In a personal project run

```bash
~/.agents/context-workbench/bin/context-status
```

It uses [root discovery](#context-root-dir) from the named or current folder.
It checks just that root’s index and headers and reads active Markdown in
`context/`, including folders listed as a group. For enabled home select
home itself. Finding only home from another folder stops the scan.
It never follows links to other records, reads logs, searches a list of
projects or changes files.

Use a physical path outside `notes/`. Inside `context/`, names such
as `notes`, `logs`, `context`, `.agents`, `.git` or a project instruction
file stop the scan. Even a lint-clean folder can look like private
material or a nested project. Check the boundary with the owner.
Get approval before moving anything and preserve links and history.

Each [record](standard.md#current-work) appears with its source and line
numbers. Tables include the column names. Checked steps and closed
sections are history. Inspect surviving holds, unchecked steps and pending
transfers there. Keep numbered plans outside task bullets. Indent wrapped
steps and their owners under the step number. Follow a `Next` pointer to
check the original step and owner. Review gaps at the source, including
missing owners, unlabelled restrictions and suspected hidden or misspelled
fields. Indent a wrapped line two more spaces. Fence examples. Put a literal
`<!--` in backticks so it cannot hide later records. A search can miss
unusual wording.

**Read the last line** for active files (including the index), entries,
gaps and exit status. Missing lines, mismatched totals or a missing footer
mean incomplete evidence. Reopen the named files. A complete scan can
still miss a rule, an unwritten decision or a newer change. Read the
instructions separately. This report gives no permission to act.

| Exit | What to do |
|---|---|
| 0 | Account for each review notice, even if no entries appeared. |
| 1 | Fix empty or misplaced fields, duplicate owners or broken labelled rows. |
| 2 | Resolve incomplete checks first. Check access, headers, index coverage, links on disk, nested projects and unclosed fences or comments. |

Status applies these checks even before verification. In `context-lint`,
new record findings are audit reminders only until the project records
`verified` for v0.6 or later, including a v0.6 candidate. Then definite
errors fail plain lint and incomplete checks return 2. Missing owners
and ambiguous prose remain reminders. Lint and aggregate audits give
locations and reasons without printing the records.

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
- **Root instructions**
  - `AGENTS.md` must be a regular file within budget. It points to
    `WORKBENCH.md`, which holds the [first line](#the-roots-agentsmd).
    An older inline layout keeps the marker in `AGENTS.md`.
- **Another `AGENTS.md` or `AGENTS.override.md`**
  - Each set of instructions affected by adding, changing, moving or
    deleting the file must fit the budget. Lint checks each branch
    separately. A nonempty `AGENTS.override.md` takes precedence.
- **A path that no longer exists**
  - No index row should still name it.
- **A folder**
  - Lint checks files below it. At a [child root](#where-does-lint-stop),
    the scan stops. Check that root separately with its own installation
    and approved scope.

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
From the checkout, leave it off `./install --check` and `./install --version`.

To use your limit every time, add the option to your usual commands
or put a reminder in your [personal rules](make-it-yours.md#where-things-go)
outside the installer’s block. Keep personal limits out of shared project
files. [What counts toward the limit](standard.md#the-size-budget)

<a id="the-roots-agentsmd"></a>

### The root’s AGENTS.md and WORKBENCH.md

The pointer names the sibling `WORKBENCH.md`. Pass either file to lint
to check the pair. Lint measures instruction bytes in `AGENTS.md`.
Audit checks links in both files. A legacy root can keep its inline
instructions until migration. If the pair is damaged or the two files
disagree, stop. Check the approved originals with the owner before
restoring either file.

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
    zeros, with N starting at 1. From v0.6, verification requires a
    `Requires Workbench` minimum. A newer verified final in the same
    major can work here if the tools meet that minimum. A malformed
    or extra field, another major or a newer minor without a supported
    minimum is a violation. Lint accepts older ` · version vMAJOR.MINOR.PATCH`
    fields and ` · change N` for N from 0 to 3. For verified releases
    from the second v0.5 candidate onward, lint also checks for the
    two-file layout. [Check the exact releases separately](versioning.md#2-check-your-project).
- **Third-party checkouts**
  - Each row names one existing folder with a `.git` entry. Use a path
    relative to the root. Leave out `..` and the root itself.
- **Frozen instruction copies**
  - Outside [home](#home-checks), lint checks this section once per root in every run.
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
  - Use a path like `snapshots/run-1/AGENTS.md`. Avoid whitespace,
    backticks, empty components, `.` and `..` components and a trailing
    slash. Keep the file outside child roots and the Workbench
    installation. Listing the same file twice, even under a case
    alias, disqualifies both rows.
- **What does lint read?**
  - The hash check reads eligible files as bytes. During child-root
    discovery, lint can also inspect an `AGENTS.md` for a marker or
    pointer. For new archives, [save snapshots under a different name](standard.md#frozen-instruction-copies)
    if Codex doesn’t need to load them. If a preserved copy causes
    a discovery error, keep it intact and report the conflict.
  - A missing file, ineligible row, duplicate or hash mismatch is a
    finding. An unreadable file is an error.
  - A matching copy skips only its own instruction-size check in
    the plain folder where Codex loads it alone. `--audit` reports it.

### What can lint read?

- The root’s instruction pair (or legacy `AGENTS.md`), `context/`,
  `logs/`, the selected checkout’s `CHANGELOG.md` and required local
  placement and Git metadata.
- Lint enumerates names for instruction sizing, reads child instructions
  to identify boundaries and hashes eligible frozen copies. Unscoped lint
  can follow a link to measure a selected instruction file. Scoped lint
  rejects that link. Check permission for the names and files before a
  whole-root scan. Check each child root separately.
- Audit also looks up [relative link targets](#audit-link-checks).
  Confirm access for targets in scope and report any unchecked scope.

### Read the lint result

- **Exit 0**
  - Silence means no findings. With `--audit`, output means advisories
    only. For example, if a file uses over 75% of the size budget,
    consider splitting it.
- **Exit 1**
  - Plain lint prints up to ten `path: problem` lines, then
    `… N more`. Home paths start with `~/`. Fix findings your change
    introduced and rerun lint. Report unrelated findings to their
    owner. Use `--audit` to see all lines.
  - If plain lint finds a file or set of instructions over budget,
    [make room](standard.md#the-size-budget) before continuing.
- **Exit 2**
  - Read the error on standard error. Common causes include a path
    with no root, unreadable files, an unusable changelog
    (a malformed release heading or missing baseline) or a failed Git
    command inside a checkout. A crash is an error too. Report any
    findings printed before lint stopped. Even if it printed none,
    leave the overall result and upgrade status unknown until a
    complete check.

### Audit findings

On a completed check, `--audit` prints every finding in scope. Of the
extra checks labelled `audit:`, only a **malformed permission marker**
is a violation. The rest are advisories. Run it on the **whole root** to include
permission markers in the root’s `AGENTS.md`. [Check a global
instruction file separately](#context-lint---audit-permissions-absolute_instruction_file).
Verify each claim against its source.

- **Age**
  - `active` files whose `as-of` is over 30 days old.
- **Size**
  - Files and instruction sets over 75% of the budget. Also
    instruction sets over the budget in third-party checkouts, the
    repositories nested in them and the worktrees they cover.
- **Frozen copies**
  - Each [checked copy](#how-frozen-copies-are-checked) whose hash matches.
- **Instruction pair**
  - Audit the root or either file. At a Git root, audit checks the
    current index, including staged changes. If Git tracks only one
    file, another clone may lack the other. Check privacy before
    sharing either. You may intend to keep both files private, or
    keep just the pointer and its target local. If this index check
    fails, read the other findings on standard output and the error
    on standard error. Exit 2 means the audit is incomplete.
- **Verification**
  - Check missing or legacy fields, missed upgrades, pending checks
    and newer compatible releases. Audit can also recognize old
    startup text left under a newer minimum and verification. It
    can’t confirm custom wording or distinguish fresh setup from
    an interruption. It never changes files or stages them.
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
  - For `file:12`, `file:12:3`, `file:12-20` or `file:L12`,
    audit first looks for that exact filename. If it’s missing,
    an existing `file` is enough. Audit doesn’t check the line number.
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
  - If it can’t list a directory, it skips the filename case comparison.
- **How it reports a finding**
  - Control characters in messages are escaped.
  - A relative target doesn't exist or the system can't look up its name
    (`PATH` is relative to the root when it is inside it).
    `audit: line L: broken link (TARGET): PATH does not exist`
  - A heading or anchor is missing.
    `audit: line L: broken link (TARGET): PATH has no heading or anchor 'A'`
  - A target inside the root resolves only because file names ignore case.
    `audit: line L: broken link (TARGET): on disk it is PATH; the link works only where file names ignore case`
  - If a required lookup fails, for example due to permissions, you get
    an error naming the linking file and line. Plain lint skips link checks.

After moving a file, open links in the moved text and follow existing
links to its old headings. Check links from logs and history yourself,
even when the audit passes.

## `context-lint --audit-permissions ABSOLUTE_INSTRUCTION_FILE`

Find indefinite and malformed permission markers in the one instruction file
you name, using the same rules as `--audit` for a root. Use this for a global
instruction file. Pass the absolute path to a regular file with one hard
link and no symlinks along the way. The result gives marker line numbers
and confirmation dates. Read the record at each marker to see which grants
it covers and check each claim separately. Only the named file is checked
for markers. The script can also read local instructions to determine its
scope. It exits 0 with no markers, 1 with marker findings, or 2 if the file
can’t be checked. A valid marker alone gives **1 here** and **0 with
`--audit`**. Review the grant in either case.

## `context-audit [FOLDER...]`

Pass the real project folder paths, or omit folders to use the
[known-roots list](#the-list-of-known-roots). Named folders bypass the
list. Tilde paths expand and relative paths start at the working
directory. Paths that cross a symlink or contain `..` are unavailable.

Confirm access for [what lint can read](#what-can-lint-read) in each
root and for the installation checks. Keep your [size limit](#whats-the-size-budget).

- **Personal installation**
  - Run `~/.agents/context-workbench/bin/context-audit` from outside
    project installations.
- **Project installation**
  - Run `.agents/context-workbench/bin/context-audit --within "$(pwd -P)"`
    from the project top with any extra approved `--within` paths.
    Pass the absolute paths you want to check within the approved
    scope, or choose a [private roots list](#the-list-of-known-roots).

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
  If a sandbox shows an empty, read-only `.git` in a confirmed plain
  project, you can still find the root, compare versions, read current
  work and run file lint. Without Git tracking and ignore information,
  the audit reports the installation check as unavailable and exits 2.
  Run the full audit in the terminal where you set up the project.
- Checks personal wiring once when an unconfined audit reaches a
  non-home context root using the personal installation. For other
  requests, check personal wiring separately when needed. An invalid,
  inaccessible or linked target is identified by position so the
  diagnostic can omit its path.
  Scoped audits leave the tool homes alone and report personal
  installation health as unavailable.
- **Did the audit cover your list?**
  - Compare `Checking root` lines with the projects you expected.
    Two entries can resolve to the same root. If lint was unavailable
    the first time, an alias doesn’t retry it.
  - Only list mode prints `All-roots coverage` and separate totals for
    root and installation checks. It shows blocked entries separately
    when no root could be confirmed. Complete coverage can include
    findings. Read the exit status too.
- **What finished?**
  - The command changes no files. Read each root’s findings and the
    separate installation results. An error in one leaves the other
    completed reports available.
  - On 0, read the last line. On 1, check for violations in both the
    files and the installation. Any unavailable required check gives 2,
    even alongside violations. Keep the diagnostics and resolve the gap.

### Automated audits

**Before switching from v0.5**, check every job that runs either audit.
The installation owner checks shared jobs. With v0.5, reminders and
named folders without a root can both give 1. A job watching only for 1
will miss upgrade reminders after the switch.

| `context-lint --audit` on 0 | Last line of `context-audit` on 0 |
|---|---|
| Silent | `Audit result: no findings` |
| Prints reminders | `Audit result: advisories only` |

1. **Save the exit status, standard output and standard error separately**
   on every run. Stop dependent work on 2, an unexpected status, any
   standard error or 1 with no standard output. Otherwise 1 means
   a violation with the new commands.
2. **On 0, check the output.** For `context-audit` use only the exact
   last line. If it’s missing or unfamiliar, treat the result as unknown.
   That includes every successful v0.5 `context-audit` until you switch.
   Show reminders. Flag them too if your job requires a clean run.
   A [home-only audit](#home-checks) skips global wiring. If authorized,
   check it separately with `~/.agents/context-workbench/install --check`.
3. **Do you track upgrades?** Use [compatibility](#version) per root.
   Check software against the minimum and verification against the
   required steps. Read all three version lines. If a root already has a reminder, a new upgrade won’t
   change the last line of `context-audit`. Keep completed results even on 1
   or 2. Leave unchecked projects marked unknown.
4. **Before the switch**, record “callers updated” or “no callers” with
   each project’s upgrade checklist. Resolve gaps with the owner. Already
   switched? Check for missed reminders before relying on the jobs.

## `context-audit --memory DIRECTORY [--original-project PROJECT]`

Check a memory directory and its verified original project folder by their
absolute paths. Get the path pair from reliable metadata or the user.
If you don’t know the original path, omit `--original-project`.
With a usable memory folder, expect exit 2 and the message
`Original project path unknown. Confirm the mapping.` This leaves the project’s
location and existence unchecked. The script checks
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

In an empty folder, both get `AGENTS.md` with a pointer, `WORKBENCH.md`
with the standard field, `CLAUDE.md` containing `@AGENTS.md`,
`context/README.md` and `logs/`. The index date uses the local UTC
offset, for example `as-of: 2026-11-17 · UTC-0600`. Set `TZ` for
the command if the user chooses another time zone.

- **What happens to existing files?**
  - If the installer created the pair, init adds the marker and
    version guidance in `WORKBENCH.md`. It fills `AGENTS.md` if
    that file still contains just the original pointer. Both completed
    files can appear under `created:`.
  - **Existing user instructions?** For a project install, preview
    and install first. For a personal install, init creates the sibling.
    Approve and add the exact printed pointer to `AGENTS.md`, then rerun
    init to register the completed pair. Keep `@AGENTS.md` on its own
    line outside code in `CLAUDE.md`.
  - Init stops before writing over an occupied index or converting
    [inline Workbench instructions](upgrade-v0.6.md#v050-recovery).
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
- **Check the location first**
  - Scoped setup can inspect only permitted ancestors. Confirm that this
    is a repository top or a plain folder outside Git. Keep it outside
    any parent’s `context/`, `logs/` and `notes/`.
- **What stops init before it writes (exit 2)?**
  - A symlink in the path, a linked `context/` or `logs/` folder,
    a linked workspace `notes/` folder or an `AGENTS.override.md`
    at the root.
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
- **Choose a list**
  - Scoped setup and audit start with no list. Save an absolute path
    with `./install --roots-file PATH` or disable the list with
    `./install --roots-file none`. This saves your account’s choice.
    You can register roots later.
  - Show the choice privately with `./install --show-roots-file` or
    restore the default with `./install --reset-roots-file`.
  - For a project installation, add `--project DIR` and the original
    extra `--within` options to each command. The choice belongs to
    this installation.
- **Do you keep your home folder in Git?**
  - Keep the list itself untracked and ignored, including the default
    `.agents/context-workbench-roots.txt`. Choose a private location
    outside the repository if needed.
  - The installer saves your choice separately. It refuses to save it
    if the settings entry under `.agents/workbench-personal-roots-settings/`
    is tracked or missing ignore protection. You can still name a list
    for one run.
- **Does the installer say `No module named 'workbench_roots'`?**
  - Check that you have the complete Workbench checkout. Keep any
    [local changes](versioning.md#recover-from-local-changes-in-the-installed-copy)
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
- With approval for that root and list, add an existing root without
  rerunning setup. Append its physical path on a new line in the
  permitted private list. Preserve the other entries. Stop on a denial.
  For home, follow [Optional registration after verification](#home-checks).
- Outside home, rerunning init with the same list selection also
  attempts registration. It can create missing project files.
  Check the result before auditing.
- An audit without folders reports the selected list and skips blank
  lines. Scoped audits count out-of-scope entries as unchecked and omit
  their paths. A disabled, missing, unreadable or empty list yields exit 2.

## `install [--check | --uninstall]`

Run `./install` from the top of the trusted Workbench checkout. Use
`--project DIR` to wire one project. Omit it for personal wiring.
Both modes support `--check` (read-only) and `--uninstall`. A clean
check exits 0 with no output. Findings exit 1 and errors exit 2.

### Preview an upgrade

Confirm the selected checkout and release. [Check inline instructions
before switching](upgrade-v0.6.md#v050-recovery).
Check the [path and list restrictions](CHANGELOG.md#optional-home-context)
even if you skip home setup.

Before any project edit or shared refresh, preview every affected root.
Confirm permission to list names, read instructions and inspect link
destinations first. If any required part is unavailable, stop before
writing. Keep the original settings and [size limit](#whats-the-size-budget).

**Several roots** · Run `bin/context-audit --check-upgrade` from the
trusted installation. Name the folders or use its [private list](#the-list-of-known-roots).
It checks each resolved root once. Compare coverage with the projects
you expect. A listed path never selects a different executable. For
other installations repeat from their trusted checkout. Keep the project
scope. A scoped run can’t check personal wiring.

Read the version action, guidance, wiring and size results separately.
If **Minimum** changes, update collaborators on older tools before sharing.
0 means the requested previews finished. Pending edits or reviews can
remain. 1 means a known blocker. 2 means incomplete coverage
and takes precedence. Resolve any stop before refreshing. Run the
[regular audit](#context-audit-folder) separately.

- **Personal installation**
  - Set `root` to the project’s absolute path. Run
    `./install --check-upgrade "$root"`. Every personal preview includes
    the [home action](#updating-home), even when you name a different
    root. The installer leaves other projects’ instructions alone.
    The preview reports a change to
    the personal Codex file separately. If that file alone would
    exceed the limit, pause and ask its owner. Moving project
    instructions can’t help. If the personal file would also
    change a project instruction chain, the preview stops.
    Check the selected tool home with the owner before proceeding.
- **Project installation**
  - **Existing project** · Confirm [saved placement](standard.md#project-placement-and-filesystem-scope)
    before running project code. Use the absolute project path and
    repeat any extra `--within` flags. A fresh clone needs its own
    placement and matching tools.

    ```bash
    ./install --project "$project" --check-upgrade
    ```

  - **First setup** · If there’s no Workbench root, index, pointer,
    block or placement yet, add the confirmed `--standalone` or
    `--parent-rules FILE`. Ordinary user instructions can stay.
    Keep `--update-rules` off every preview.

**Review privately** · With permission, add `--diff` to either
single-root installer command. It lists wiring actions and shows
each changed instruction line, including its ending. Treat quoted
text as data. `-` removes and `+` adds. Keep the output out of shared
logs. Placement and settings contents stay private.

- **Project install**
  - Review `AGENTS.md`, `WORKBENCH.md` and `CLAUDE.md` changes.
    The installer also shortens the exact v0.5 project startup text
    above an older block. It flags custom startup text for review even
    after refresh. Keep local policy and resolve obsolete steps.
    [Edited block?](upgrade-v0.6.md#review-the-project-rules)
    A comparison marked *at risk* cannot be applied.
- **Personal install**
  - Review changes to both clients’ instructions and any enabled home
    edit. A proposed personal project edit needs separate approval.
    Compare the result with the proposed SHA-256, for example with
    `shasum -a 256 WORKBENCH.md`. A match checks the complete bytes.
    It never approves a change.

The preview writes nothing. Read **Automatic files** for the chain
that leaves the least room for the root file. A child adding 3,000
bytes at the default limit leaves 32,768 − 3,000 = 29,768 bytes.
The peak counts the larger of the current and planned totals. A lower
client limit or extra fallback files can still cut off instructions.
Check the [effective budget](#whats-the-size-budget). If anything is
missing, read the full files in parts before proceeding.

- **Which size decides?**
  - `Refresh` must fit, even if `Current` already exceeds the limit.
    A changing personal Codex file has its own check.
- **What about the other files?**
  - Read `WORKBENCH.md` separately. Its current, proposed and possible
    verification sizes are outside the automatic chain. An older
    personal inline file counts at its real size until adoption.

- **0 · The preview fits**
  - Have `workbench-maintain` [check the actual text](skills/workbench-maintain/SKILL.md#check-sizes-before-an-upgrade)
    before continuing. Include earlier upgrade steps, local wording
    and any replacements.
- **1 · The preview found a blocker**
  - Resolve version and instruction stops before changing files.
    For a size problem, check the actual text here too. A replacement can be smaller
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

- **Is there an `AGENTS.override.md` in your Codex home?**
  - If the installer detects Codex, that path stops personal install
    and upgrade preview with exit 2, even for an empty file or dangling
    link. Neither tool is set up by that run. `./install --check`
    reports the path as a finding.
  - Codex reads the first nonempty instruction file, checking the
    override first. Preserve the rules you need in `AGENTS.md` outside
    the Workbench block. Have the owner move the override aside.
    Repeat the stopped preview or install with the original options,
    then run `./install --check` after installation.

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
    Both clients use `<!-- BEGIN context-workbench: global pointer -->`
    through `<!-- END context-workbench -->`. Keep your own rules
    outside those lines. The installer updates a recognized previous
    v0.5.0-rc.4 pointer in place. An older block or active Claude
    import stops the command. Imports in code examples don’t count.
- **Skills**
  - The installer links each folder directly under `skills/` that
    contains `SKILL.md` and whose name doesn’t start with a dot.
    It removes links to retired skills. It treats any link targeting
    a direct child of this checkout’s `skills/` as its own.
- **Before the first change**
  - The installer works out every change first. It stops with exit 2
    and names the path if any of these checks fail.
    - A skill link’s place is taken by something else, its parent
      isn’t a folder or the checkout’s `skills/` is missing or unreadable.
    - A needed file isn’t a regular UTF-8 file, or a destination
      can’t be written.
    - A detected tool’s `CLAUDE.md` or `AGENTS.md` is a symlink.
      Even `./install --check` stops. If you want Workbench to manage
      the file, have the owner preserve the target and put a regular
      copy in the link’s place.
    - Either instruction file ends inside an unclosed code block or has
      malformed or repeated Workbench markers.
- **While it writes**
  - Files keep their line endings and modes. Install uses a temporary
    file and renames it into place only if the original contents still
    match. It prints each change as it goes.
  - A later failure leaves the changes already printed in place.
    Fix the problem and rerun the command. Running it twice is fine.

#### Updating home

Personal installation, check and preview inspect home’s instruction
paths and index for signs of setup. They check the expected directories
and, for interrupted setup, the staged index and empty folders. They
never walk home or read notes. They never activate or finish setup.
Project installs skip this check.

| Home alone | `--check` | Either preview |
|---|---|---|
| Absent, safely incomplete or current | 0 | 0, no change |
| Supported older text in an active home | 1 | 0, backup and edit pending |
| Damaged, ambiguous or unreadable | 2 | 2, resolve first |

For a backup, use a real `~/.agents` folder you own outside Git. If
its mode allows group or other writes, check who shares it. Only for
your own private folder, `chmod go-w ~/.agents` removes that access.

Other findings still count. Checks and previews need read access.
Only `./install` checks write access and makes the edit. With one
writer and permission for the file, it saves the original to a new
private `~/.agents/WORKBENCH.*.bak`, verifies it and prints the path.
It replaces only the exact generated prefix in `~/WORKBENCH.md`,
preserving line one, line endings and appended text. A pending first
verification stays pending. An edited prefix needs manual review.
Use the [transition guide](upgrade-v0.6.md) even if already switched.

The installer rechecks the file and backup just before an atomic
replacement. A concurrent write can still race that last check. Keep
other writers paused. If a later wiring step fails, the home edit can
already be complete. Check the files and any later edits before
retrying. Keep the verified backup for manual recovery. A failed write
can leave a partial backup. Use only a copy verified by the installer.

#### Check or remove a personal installation

**`unrecognized or edited block`?** Stop and back up the entire
instruction file before changing it.

- **You know what you changed in the current block**
  - Keep your text outside the block. Restore the exact original
    block from a known good copy and rerun `./install --check`.
    Review any remaining findings before continuing.
- **The block came from an older installer**
  - Confirm which release wrote it. Follow [v0.5.0 recovery](upgrade-v0.6.md#v050-recovery).
    Leave `rules.md` available to clients with the older import.
- **Unsure which block you have?**
  - Leave the file in place and ask its owner for the original.

- **`./install --check`**
  - It runs `git status` on the installed checkout. It ignores
    inherited Git location settings such as `GIT_DIR` and
    `GIT_WORK_TREE`. Other Git settings can still affect this check.
  - It lists missing, foreign or obsolete skill links, missing or
    outdated marked pointers and a global Codex override path.
    It prints one line per finding.
- **`./install --uninstall`**
  - To see local changes and link problems first, run
    `./install --check` separately. Removal checks what it can
    safely change.
  - It removes links it owns and supported pointers
    in both clients. It removes a preceding blank separator if the
    block ends the file. It deletes an instruction file left empty.
    The checkout and private list of known roots stay in place.

### Project wiring

For a first install, follow [Install inside one project](getting-started.md#install-inside-one-project)
or [Custom setup from your terminal](getting-started.md#custom-setup-from-your-terminal).
Keep the chosen checkout. Skip `context-init` for an existing root.

- **New clone, linked worktree or move**
  - [Confirm placement](standard.md#project-placement-and-filesystem-scope).
    On the install command use `--standalone` only if no parent rules
    apply. Otherwise use `--parent-rules RELPATH` for a permitted,
    self-contained copy inside the project. If the rules are unavailable,
    stop before setup. If you run init first, give it the same choice.
- **Linked Git worktree**
  - Ask the owner which Git paths you may inspect. If permitted, run
    `git rev-parse --absolute-git-dir` and
    `git rev-parse --path-format=absolute --git-common-dir` from the
    worktree top to identify its own and the shared Git directories.
    If you lack access or your Git can’t report them, ask the owner
    for the paths.
  - Whole-root lint may also need the main checkout and other linked
    worktrees. Confirm the scope first. If a required path is
    unavailable, stop the affected check.
  - For install, preview, check, settings and removal, keep
    `--project DIR`. On each context script keep `--within DIR`
    for the project. On both, repeat `--within PATH` for each
    additional approved physical directory. Run `./install --version` alone.

| Command | What it does |
|---|---|
| `./install --project DIR` | Keeps the chosen checkout or a link at `.agents/context-workbench`. Adds the rules to `WORKBENCH.md`, puts its pointer in `AGENTS.md` and ensures `CLAUDE.md` contains `@AGENTS.md`. Links skills under `.agents/skills/` and `.claude/skills/`. Records local placement. In Git it can add entries to `.gitignore`. |
| `./install --project DIR --check` | Checks the project wiring and placement without looking in the tool homes. Can pass before init. Use whole-root lint to check the scaffold. |
| `./install --project DIR --uninstall` | Removes generated skill links, the source link it owns, your [personal skill setting](#personal-skill-settings) and the Git placement record. Removes an untracked starter pair the installer owns. Tracked or initialized pairs stay, **including placement in an initialized plain folder**. The checkout, context, version field, Git ignore rules and Claude imports stay. |

- Project setup preflights conflicting paths and Git visibility.
  A custom internal checkout must already be ignored. Keep the source
  link, generated links and local placement record out of Git.
- If an `AGENTS.override.md` blocks setup, merge the required
  instructions into `AGENTS.md` and have the owner move the override
  aside. Then rerun the installer.
- **[Updating a shared checkout](versioning.md#update)?**
  - [Preview each affected project](#preview-an-upgrade) before the
    first refresh. Run install and its check for each project using
    this checkout.
  - Review the exact change if either instruction file is tracked
    or managed rules differ. Add `--update-rules` only to the approved
    install command. It cannot replace an unknown block or convert
    [inline rules](upgrade-v0.6.md#v050-recovery).
- **After project uninstall**
  - If you still want project tools here, reinstall the local wiring.
    Switching the root to personal tools is a separate change.
    [Review the whole switch with the owner](standard.md#what-travels-with-a-clone).

#### Personal skill settings

Project installs use project skills only unless you opt in. These settings
actions need existing project wiring. Use one at a time, separately from
installation, `--check` and uninstallation.

| Command | What it does |
|---|---|
| `./install --project DIR --show-personal-skills` | Read-only. Prints your saved directories as a JSON array, in order. `[]` means project skills only for now. Check for a warning too. If the setting can’t be verified, the installer can print `[]` and still exit 0. |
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
- **How does the agent choose?**
  - The [personal skill rules](standard.md#personal-skills-in-a-project)
    tell the agent to check each eligible directory in order, one
    lookup at a time. It asks privately if several directories contain
    a match. A denial, approval prompt or unclear error ends personal
    lookup for the session. The agent tells you privately what it
    couldn’t check. A missing required skill blocks that step and its
    dependents. Independent project checks can continue.
- If clear or uninstall reports an invalid or unsafe record, the effective
  setting is project skills only. Workbench preserves the file and stops
  before changing the wiring. In a permitted terminal, the owner can move
  their own unexpected record to a private backup, or restore owner-only
  permissions on a recognized record, then run the settings command again.
  Leave another account's entry alone.
- Private settings require verifiable account ownership and permissions on
  Linux or macOS. Personal paths stay out of shared files, logs and check output.

### Version

After placement, instruction reads, ownership and holds, use
`./install --compatibility ROOT` for a personal root. For a project
installation use `./install --project DIR --compatibility` with the
original `--within` flags. The command reads the marker and minimum.
It reports the three version lines plus a [version action](standard.md#project-upgrades-and-verification).
0 allows independent work within existing limits. 1 means stop for a
known incompatibility. 2 means the check failed. This neither checks
the rest of the installation nor approves a change. No network or writes.

`./install --version` reports three facts. Here an optional minor
release added features without changing the last required checklist.

```text
Checkout: v0.7.2
Project upgrade target: v0.6.0
Software minor: v0.7
```

Run it from the Workbench checkout you use, including the checkout reached
through a project's source link. Read the labels in order. A missing
third line can mean truncated output. Only accept two lines from
independently identified v0.5 tools. A v0.5.0 target alone can’t
identify them. See [Workbench versions](versioning.md).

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
still exits zero if it can validate the target and software minor
from the [local changelog](CONTRIBUTING.md#writing-a-release-entry).
