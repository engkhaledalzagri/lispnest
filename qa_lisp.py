#!/usr/bin/env python3
"""QA checks for LispNest AutoLISP downloads + logic unit tests.

Checks every .lsp in downloads/ for:
  - pure ASCII
  - balanced parentheses (ignoring strings and ; comments)
  - balanced quotes (no unterminated string)
  - defines at least one c: command
  - no QSAVE / SAVEAS / startapp / vl-file-delete
  - version header (Version : x.y.z  or  v x.y.z in the header block)

Also runs Python simulations of the routines' core logic:
  - area label formatting      (12.5 -> "A = 12.50 m2")
  - find/replace counting      (case-sensitive, non-overlapping)
  - closed-flag bit math       (DXF group 70, bit 1)

Exit code 0 only if every file passes every check and all tests pass.
"""
import glob
import os
import re
import sys

DOWNLOADS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")
FORBIDDEN = ["qsave", "saveas", "startapp", "vl-file-delete"]
# Documented exception: Khaled-DimMaster deletes only the temporary DCL
# file it creates itself in the temp folder; it never deletes user files.
EXCEPTIONS = {"Khaled-DimMaster.lsp": ["vl-file-delete"]}


def scan(text):
    """Return (paren_depth_end, min_depth, unterminated_string)."""
    depth = 0
    min_depth = 0
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == ";":                      # comment to end of line
            while i < n and text[i] != "\n":
                i += 1
        elif ch == '"':                    # string literal
            i += 1
            closed = False
            while i < n:
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == '"':
                    closed = True
                    i += 1
                    break
                if text[i] == "\n":
                    break
                i += 1
            if not closed:
                return depth, min_depth, True
        elif ch == "(":
            depth += 1
            i += 1
        elif ch == ")":
            depth -= 1
            min_depth = min(min_depth, depth)
            i += 1
        else:
            i += 1
    return depth, min_depth, False


def check_file(path):
    raw = open(path, "rb").read()
    results = {}
    results["pure ASCII"] = all(b < 128 for b in raw)
    text = raw.decode("ascii", errors="replace")
    depth, min_depth, unterminated = scan(text)
    results["balanced parentheses"] = (depth == 0 and min_depth >= 0)
    results["balanced quotes"] = not unterminated
    results["defines c: command"] = bool(
        re.search(r"\(defun\s+c:[A-Za-z0-9_-]+", text, re.I))
    low = text.lower()
    allowed = EXCEPTIONS.get(os.path.basename(path), [])
    hits = [w for w in FORBIDDEN if w in low and w not in allowed]
    results["no forbidden calls"] = not hits
    header = "\n".join(text.splitlines()[:25])
    results["version header"] = bool(
        re.search(r"(Version\s*:\s*|v)\d+\.\d+\.\d+", header))
    return results, hits


# ---- logic simulations -------------------------------------------------

def area_label(area):
    return "A = %.2f m2" % area


def find_replace(s, find, repl):
    """Mirror tfr:replace: case-sensitive, left-to-right, non-overlapping."""
    count = 0
    out = ""
    while True:
        pos = s.find(find)
        if pos < 0:
            break
        out += s[:pos] + repl
        s = s[pos + len(find):]
        count += 1
    return out + s, count


def is_closed(flags):
    return bool(flags & 1)


def close_flags(flags):
    return flags | 1


def logic_tests():
    tests = []

    def t(name, got, want):
        tests.append((name, got == want, got, want))

    t("area 12.5", area_label(12.5), "A = 12.50 m2")
    t("area 0", area_label(0), "A = 0.00 m2")
    t("area rounding", area_label(123.456), "A = 123.46 m2")

    t("replace basic", find_replace("ROOM 101 ROOM 102", "ROOM", "HALL"),
      ("HALL 101 HALL 102", 2))
    t("replace case-sensitive", find_replace("Room room ROOM", "room", "hall"),
      ("Room hall ROOM", 1))
    t("replace overlapping-safe", find_replace("aaaa", "aa", "b"), ("bb", 2))
    t("replace overlapping odd", find_replace("aaa", "aa", "b"), ("ba", 1))
    t("replace delete", find_replace("A-B-A", "A", ""), ("-B-", 2))
    t("replace no match", find_replace("abc", "x", "y"), ("abc", 0))
    t("replace with spaces", find_replace("living room", "living room", "majlis"),
      ("majlis", 1))

    t("flags 0 open", is_closed(0), False)
    t("flags 1 closed", is_closed(1), True)
    t("flags 128 open (plinegen)", is_closed(128), False)
    t("close 0 -> 1", close_flags(0), 1)
    t("close 128 -> 129 keeps plinegen", close_flags(128), 129)
    t("close 1 -> 1 idempotent", close_flags(1), 1)
    return tests


def main():
    files = sorted(glob.glob(os.path.join(DOWNLOADS, "*.lsp")))
    all_ok = True
    print("== File checks (%d .lsp files) ==" % len(files))
    for path in files:
        results, hits = check_file(path)
        failed = [k for k, v in results.items() if not v]
        status = "PASS" if not failed else "FAIL"
        if failed:
            all_ok = False
        print("%-24s %6d bytes  %s" % (os.path.basename(path),
                                       os.path.getsize(path), status))
        for name, ok in results.items():
            if not ok:
                extra = (" (found: %s)" % ", ".join(hits)
                         if name == "no forbidden calls" else "")
                print("    FAIL: %s%s" % (name, extra))
    print("\n== Logic unit tests ==")
    for name, ok, got, want in logic_tests():
        print("%s %-34s got=%r" % ("PASS" if ok else "FAIL", name, got))
        if not ok:
            all_ok = False
            print("     want=%r" % (want,))
    print("\nOVERALL:", "PASS" if all_ok else "FAIL (see above)")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
