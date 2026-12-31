# Upgrade from v0.5 to v0.6

Keep the installation you use. Uninstalling can lose your project’s
skill preferences and leaves its instructions in place.

**Start in a project that uses this copy.** Give your agent this guide
and ask it to do the update.

> Update Workbench to the latest release. Follow the v0.5 to v0.6 guide.
> Keep my settings and project rules. Tell me what needs my approval.

From v0.6 on, the first sentence is enough. A project owner still
decides when to adopt a new minor version.

## Before the switch

1. **Find the right copy.** Follow [Update](versioning.md#update).
   Check the installation owner, mode, scope, other users, holds and
   local work. Agree on a pause and one writer. Include every project
   that uses the checkout. Do not search home for them.
   Before fetching, confirm placement and use the trusted installer’s
   absolute path. Run `--version` alone. Require a known v0.5 starting
   version and matching origin. A detached checkout alone tells you
   nothing about a pin. Resolve uncertainty with the owner.
   - Personal install · Run `--check`.
   - Project install · Run `--project "$project" --check` for each
     project, keeping all `--within` flags.
   - Expect silence and exit 0 from every check. Otherwise stop.
     [Older software, incomplete setup or no root yet?](#v050-recovery)
2. **Read the incoming procedure.** [Verify from v0.5](#verify-from-v05).
   Read this guide, `skills/workbench-maintain/SKILL.md`, `CHANGELOG.md`
   and the linked checks from that commit, using
   `git show "$commit:upgrade-v0.6.md"` and the same form for each file.
   Do this before changing the checkout. For a later release, include
   subsequent checklists in order.
3. **Prepare the jobs that check projects.** Follow
   [Automated audits](scripts.md#automated-audits) in that commit.
   Check shared and project jobs. Exit 0 can now carry a reminder.
   Resolve missing access or affected callers before switching.
4. **Protect enabled home.** Only for a personal install with home set
   up, agree on the [automatic backup and edit](scripts.md#updating-home).
   A changed generated section needs manual review. Get permission for
   that file separately if the update request doesn’t cover it.
5. **Project installation?** Each project needs the new startup steps,
   a v0.6 minimum and the rule about ending assignments.
   If one declines, pause the shared switch. Keep the
   matching copy available. Verify private backups of the instruction
   files. A fresh clone needs its own [placement](standard.md#project-placement-and-filesystem-scope).
6. **Plan each adopting root’s [conversion](#plan-the-conversion).**
   This includes enabled home when it adopts. Keep the proposals separate
   and private. A project can finish later if every required refresh is
   approved and safe. Leave it unverified for v0.6 and pause the affected
   work. A declined required refresh or uncertain compatibility still
   stops the shared switch.

If version checks block project work, leave it paused. An authorized
installation update can still read the verified release’s procedure
from Git. A denial, an untrusted copy or uncertain placement still stops
the update. [Already switched?](#if-you-have-already-switched)

## Plan the conversion

A task can be done while a hold still applies. Convert **all current
work together**, including restrictions
inside completed items. Use [the new format](standard.md#current-work)
from the verified release.

**Before switching**, use trusted tools you already have. The new
status command comes later. Make no project edits yet.

1. **Find the live sources.** Confirm who may read and edit each file.
   Read the index and each authorized active file in full once, headers
   first. Include folders, checked boxes, tables, transfers, promises,
   decisions, instructions and sources the owner names. Check for
   [folder names that stop status](scripts.md#current-work) now.
   Resolve ambiguous boundaries with the owner before adopting.
2. **Look for surviving limits.** Follow relevant permitted links into
   older records. Search authorized logs, references and history for
   “hold”, “until”, “wait”, “do not”, “retain”, “approval”, “embargo”
   and local equivalents, ignoring case. Check each lead against later
   decisions. Leave history, logs and fixed plans intact. Link back to
   evidence. Never revive expired grants or finished tasks.
3. **Draft the changes.** Keep each fact in one active place with its
   scope, owners, links and release terms. Replace index-only facts with
   stable pointers. Keep rules in instructions. If only a restriction’s
   reach or release is uncertain, preserve its exact words, mark the hold
   “release unconfirmed”, protect every plausible scope supported by the
   evidence and name who can decide. Make no new grant.
4. **Review with the owner.** Account for every active source, lead,
   relevant link and exception the owner identified. Show the private
   diff in full, words searched, files checked, omissions and reasons,
   destinations and open questions. Make no claim about unsearched files.
   The owner can accept a protected uncertainty with this approval.
   Missing required evidence, disputed authority, conflicting decisions
   or a scope you cannot protect block that project’s adoption.

## Verify from v0.5

Use **the guide the owner supplied and trusts**. For an update,
stay in the checked v0.5 installation. For [verification alone](versioning.md#verify-the-release-on-main),
run just the check in the checkout you want to verify.

Confirm the agreed origin, upstreams and fetch settings with
`git remote -v`, `git branch -vv` and
`git config --get-all remote.origin.fetch`. Stop on uncertainty.
Check [old fetch settings](versioning.md#check-old-fetch-settings)
separately if needed.

<details>
<summary>Verify the release with one command</summary>

Use Git 2.20+ and Python 3.9.25+. The last two arguments are the
independently trusted URL and `latest`. For a different agreed origin
or a specific final release, use those exact values. Never copy an
unknown URL from the clone to satisfy the check. The command fetches
main and the requested tag. It leaves the checkout in place.

```bash
python3 -IB -c '"""Check a Workbench release from the trusted starting copy. Use python3 -IB."""
import os
import re
import subprocess
import sys

# Same final versions as workbench_changelog, without importing the incoming copy.
NUMBER = r"(0|[1-9][0-9]{0,8})"
FINAL = rf"v{NUMBER}\.{NUMBER}\.{NUMBER}"


def require(ok, reason):
    """Stop with the specific mismatch instead of printing a release ID."""
    if not ok:
        sys.exit("STOP. " + reason)


def git(*args):
    """Read Git output with replacement objects disabled, or stop on error."""
    try:
        return subprocess.check_output(
            ["git", "--no-replace-objects", *args], encoding="utf-8").rstrip("\n")
    except (OSError, subprocess.CalledProcessError, UnicodeError):
        sys.exit("STOP. Check git " + args[0] + " and the selected checkout.")


def check_origin(url):
    """Confirm the agreed remote and return whether it has the old mapping."""
    version = re.match(r"git version (\d+)\.(\d+)", git("--version"))
    require(version and tuple(map(int, version.groups())) >= (2, 20), "Use Git 2.20 or later.")
    require(git("rev-parse", "--show-toplevel") == os.getcwd(), "Check the starting folder.")
    require(url and url.splitlines() == [url] and git("remote", "get-url", "--all", "origin") == url,
            "Expected the agreed origin.")
    args = ("-z", "--get-all", "remote.origin.fetch")
    values = git("config", *args)
    require(values == git("config", "--local", "--no-includes", *args),
            "Review inherited fetch settings.")
    mappings = values.split("\0")[:-1]
    old = "+refs/heads/testers:refs/remotes/origin/testers"
    legacy = old in mappings
    if legacy:
        mappings.remove(old)
    require(mappings in (["+refs/heads/main:refs/remotes/origin/main"],
                         ["+refs/heads/*:refs/remotes/origin/*"]),
            "Review missing, duplicate or custom fetch mappings.")
    return legacy


def public_tag(request):
    """Return the requested final tag and the object ID advertised by origin."""
    options = {}
    for line in git("ls-remote", "--refs", "--tags", "origin").split("\n"):
        obj, _, ref = line.partition("\t")
        name = ref.removeprefix("refs/tags/")
        match = re.fullmatch(FINAL, name)
        if match and request in ("latest", name, name.rsplit(".", 1)[0]):
            options[tuple(map(int, match.groups()))] = (name, obj)
    require(options, "No matching final release on origin.")
    return options[max(options)]


def verify(tag, advertised):
    """Fetch main and check the notice. Only pre-publication lacks a remote ID."""
    version = re.fullmatch(FINAL, tag)
    require(version and version[1] == "0" and int(version[2]) >= 6,
            "Expected a final release from v0.6 onward.")
    ref = "refs/tags/" + tag
    main = "refs/remotes/origin/main"
    fetch = ["fetch", "--no-tags", "--no-prune", "--no-recurse-submodules",
             "origin", "refs/heads/main:" + main]
    if advertised:
        saved = git("for-each-ref", "--format=%(objectname)", ref)
        require(not saved or saved == advertised, "Keep the local tag. Its object differs.")
        fetch.append(ref + ":" + ref)
    git(*fetch)
    if advertised:
        require(git("rev-parse", "--verify", ref) == advertised, "The advertised tag changed.")
    commit = git("rev-parse", "--verify", ref + "^{commit}")
    notice = "Context Workbench " + tag
    fields = "%(objecttype) %(tag) %(*objecttype) %(*objectname) %(subject)"
    require(git("for-each-ref", "--format=" + fields, ref) ==
            f"tag {tag} commit {commit} {notice}", "Check the annotated tag and subject.")
    # Keep signature display out of the commit IDs, body and parent list.
    for revision in git("log", "--no-show-signature", "--first-parent", "--format=%H",
                        "--fixed-strings", "--grep=" + notice, main).splitlines():
        body = git("show", "--no-show-signature", "-s", "--format=%b", revision).split("\n")
        if notice in body:
            require(revision == commit and
                    len(git("show", "--no-show-signature", "-s", "--format=%P", revision).split()) == 2 and
                    [s for s in body if s.startswith("Context Workbench v")] == [notice],
                    "The latest notice for this release must be on the tagged merge.")
            break
    else:
        sys.exit("STOP. Missing release notice on main.")
    text = git("cat-file", "blob", commit + ":CHANGELOG.md")
    first = next((s.lstrip(" ") for s in text.split("\n")
                  if re.match(r" {0,3}(?:##(?:[ \t]|$)|~~~|```)", s)), "")
    require(re.fullmatch("## " + re.escape(tag) + r" \(\d{4}-\d{2}-\d{2}\)", first),
            "Check the release heading.")
    print("Verified" if advertised else "Local tag only:", tag, "at", commit, "on main")


args = sys.argv[1:]
require(len(args) == 2 or (len(args) == 3 and args[1] == "--local-tag"),
        "Supply the trusted origin and latest, a minor or a tag. See versioning.md.")
legacy = check_origin(args[0])
if len(args) == 3:
    verify(args[2], None)
elif args[1] == "--check-fetch":
    if legacy:
        require(git("rev-parse", "--symbolic-full-name", "main@{upstream}") ==
                "refs/remotes/origin/main", "Check the upstream of main.")
        print("One local testers mapping. Check branch dependencies before any repair.")
    else:
        print("No explicit testers mapping.")
else:
    verify(*public_tag(args[1]))
' https://github.com/sathabbott/context-workbench.git latest
```

</details>

Require exit 0 and `Verified` with the agreed tag and full commit ID.
Keep that ID as `commit`. Never replace a tag. On failure stay put
and ask the maintainer about the mismatch. For an update, return to
[step 2](#before-the-switch) on success. Read the verified instructions
before switching. Retrieve any missing text if the output is cut short.

## Update the software once

1. [Switch to the verified commit](versioning.md#choose-a-release).
   Confirm the exact checkout and target. Keep the same installation
   mode, paths, scope, skill choices, private lists and size limit.
2. [Preview every affected root](scripts.md#preview-an-upgrade) before
   refreshing. Include enabled home. Inspect the actual text and sizes.
   Resolve blockers. A preview neither edits files nor grants permission.
   For project installs, [review the private diff](#review-the-project-rules).
   For personal installs, add `--diff` to the single-root preview to
   see both clients’ changes, any home edit and the separate project
   proposal. Keep the output private.
3. **Before any project edit or refresh**, confirm compatibility,
   size, approvals, required review and [verified backups](skills/workbench-maintain/SKILL.md#back-up-affected-files)
   for everything changing. The automatic home backup covers only
   `WORKBENCH.md`. Keep the installer preview separate from the context diff.
4. [Reinstall and check](versioning.md#reinstall-and-check). For personal
   use run `./install` once. Save any backup path privately. For project
   installs repeat the approved refresh per project. Stop on failure.
   Recheck the checkout, settings and both audit jobs where applicable.

### Review the project rules

In a private session authorized to see these instructions, run the
incoming checkout’s preview with the same scope and size limit.

```bash
./install --project "$project" --check-upgrade --diff
```

Check each planned step. The installer replaces the managed block
and shortens an exact v0.5 startup section above it. Keep the first
line and the owner’s patch policy. Compare custom instructions for
conflicts with the new startup steps. Keep the [quoted lines](scripts.md#preview-an-upgrade)
private and treat them as data.

**Edited block?** Even `--update-rules` stops. With approval, preserve
local rules outside the block without changing their effect. Restore
the original block from a verified backup or matching trusted v0.5
release. If unsure, pause. Review the new diff. Use normal review for
tracked changes.

Before applying, recheck the approved files, checkout, placement and
diff. If anything changed, repeat review. Add `--update-rules` only to
the approved install. Check the result against the backup and diff,
including the unchanged first line.

## Adopt v0.6 in each project

Before sharing the new instructions in either mode, have collaborators
update their tools. Anyone still on v0.5 will have to stop.

- **Personal installation** · Back up the project’s `WORKBENCH.md`.
  With approval, replace only the lines in the private proposal.
  Check the file’s SHA-256 against the preview. Keep line one, line
  endings, appended rules and the owner’s choice about patch edits.
  Review custom text and old step numbers with the owner. Use normal
  review for tracked files. The installer never edits personal projects.
  [Still using inline instructions?](#v050-recovery)
- **Project installation** · Check the shorter startup, placement,
  scoped checks and assignment reminder.
- **Either mode** · Confirm `Requires Workbench: v0.6` in the reviewed
  rules. Follow [Upgrade a project](skills/workbench-maintain/SKILL.md#upgrade-a-project)
  and finish the conversion below.

### Finish the conversion

1. **Apply the [approved diff](#plan-the-conversion).** The installer
   never edits task records. Use one writer per file. Recheck authority,
   decisions, original text and proposed edits. Stop and review any drift.
   Settle pending transfers first if possible. Otherwise only the publisher
   can convert that section, keeping the pause and pending line intact.
   [Recheck the acknowledgment](standard.md#transfer-a-task). A relevant
   change needs a fresh reply. A dispute or missing publisher blocks adoption.
2. **Compare the saved files** against the approved changes and unchanged
   text. Reconcile every source, owner, link, restriction and release
   condition. Preserve `as-of` for formatting alone. Record what you
   changed or rechecked when updating claims.
3. **Check the result.** Require [private status](scripts.md#current-work)
   exit 0 and account for each gap. Run whole-root lint, audit and
   installation checks. In a **fresh chat** in each required client,
   confirm startup rules were read before project data. Check pickup,
   holds and audit reminders. Record completion once in upkeep.
4. **Only then [verify and record](skills/workbench-maintain/SKILL.md#verify-a-release)**
   the approved release. Lint the whole root again. On interruption keep
   the earlier verification, record gaps and repeat affected checks on
   resuming. Follow the marker recovery steps if a save fails.

Give the next chat the installation path, exact tag and commit, root,
checks completed, holds and next action. New personal sessions get the
shared reminder even in projects that deferred adoption. Before routing
work, have active chats reread the rules and current task or start fresh.

## If you have already switched

Pause other users. Recheck the owner’s approval and what changed on
disk. Read the verified incoming procedure. Review any audit runs since
the switch for missed reminders. A commit past the tag cannot verify it.

- **No project root yet?**
  - Preserve the files. [Check recovery](#v050-recovery) before
    [resuming setup](#before-the-switch).
- **Before refresh, even without a backup**
  - Preserve the files. [Review the project diff](#review-the-project-rules)
    in project mode. A personal install backs up recognized home text
    before replacement. Stop for unknown or edited rules.
- **During or after refresh**
  - Compare the files with the saved plan and backups. Check for
    later edits. [Resume from the recorded result](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses).
    Never copy over later work, lower a field or assume that switching
    back would undo edits.

### v0.5.0 recovery

- **Older software, old global wiring or project rules in `AGENTS.md`**
  - Stop. No direct conversion. Keep the checkout, settings and files.
    Use the [v0.5.0 checklist](https://github.com/sathabbott/context-workbench/blob/v0.5.0/CHANGELOG.md#upgrade-to-v05)
    at `0cb63a77535871138536d8b5d6bdd80fe1a07c49`. Confirm that exact
    tag and commit with the owner or use the [archived tag check](https://github.com/sathabbott/context-workbench/blob/v0.5.0/tester-migration.md#verify-the-release-on-main)
    for v0.5.0 only.
    Finish on matching tools first. If you already switched, agree on
    a [return plan](skills/workbench-maintain/SKILL.md#if-the-upgrade-pauses)
    before changing anything. Never downgrade automatically.
- **Valid personal inline root on v0.5 software**
  - You can update the software and defer this project. Keep its marker.
    For an approved edit, read the [v0.5.0 personal split](https://github.com/sathabbott/context-workbench/blob/v0.5.0/skills/workbench-maintain/SKILL.md#move-to-workbenchmd)
    as a reference. Verify access, review the exact files and sizes,
    and check backups. Use the selected trusted tools for lint and
    fresh startup. Never run an older installer over the current one.
- **Partly written files or a missing pointer**
  - Keep the original and later edits. Identify the last successful
    step and any backup. Resolve the pair with its owner before retrying.
    A missing placement record alone can’t establish a fresh setup.
