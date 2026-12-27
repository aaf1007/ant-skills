"""Check the committed PR diff or preview it with the current index."""
import argparse
import subprocess
import sys

COMMIT_REVIEW = 200
PR_WARNING = 400
PR_LIMIT = 600


def git(*args):
    return subprocess.check_output(["git", *args])


def count_changes(label, *revisions):
    # Without -z Git quotes unusual paths and keeps renames on a single line.
    stats = git(
        "diff", "--numstat", "--no-relative", "--find-renames",
        "--no-ext-diff", "--no-textconv", *revisions, "--",
    )
    lines = binaries = 0
    for row in stats.splitlines():
        added, removed, _ = row.split(b"\t", 2)
        if added == b"-":
            binaries += 1
        else:
            lines += int(added) + int(removed)
    print(f"{label}: {lines} changed lines")
    if binaries:
        print(f"Review {binaries} binary changes separately.")
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", help="Actual PR target ref, e.g. origin/main")
    parser.add_argument("--staged", action="store_true", help="Preview the staged snapshot")
    args = parser.parse_args()
    try:
        base = git("merge-base", "--", args.base, "HEAD").decode().strip()
        if args.staged:
            if git("ls-files", "--unmerged", "--full-name", "--", ":/"):
                parser.error("Resolve index conflicts before measuring staged work.")
            if count_changes("Staged commit", "--cached", "HEAD") >= COMMIT_REVIEW:
                print("Check whether the commit contains independently reversible changes.")
            total = count_changes("Proposed PR", "--cached", base)
        else:
            total = count_changes("Committed PR", base, "HEAD")
    except (OSError, subprocess.CalledProcessError) as error:
        parser.error(f"Could not measure the PR against {args.base}: {error}")

    if total > PR_LIMIT:
        print(f"Over {PR_LIMIT} lines. Split before publishing or get explicit approval.")
        return 1
    if total >= PR_WARNING:
        print(f"Plan the next PR now. {PR_LIMIT - total} lines remaining.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
