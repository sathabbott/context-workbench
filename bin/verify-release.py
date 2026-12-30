"""Check a Workbench release from the trusted starting copy. Use python3 -IB."""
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
