#!/usr/bin/env python3
"""QA checks for CAD Lisp AutoLISP downloads + logic unit tests.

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
  - total area summation       (12 + 6 = 18.00 m2)
  - NumInc label sequence      (prefix/number/suffix with step)
  - CoordExport CSV formatting (XY vs YX header and column order)
  - DimAudit manual-override predicate (group 1 text)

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


def total_area(areas):
    """Mirror c:TAREA summation and report formatting."""
    return "Total area = %.2f m2" % sum(areas)


def numinc_labels(prefix, start, suffix, step, count):
    """Mirror numinc:label sequence: label, then number += step."""
    return ["%s%d%s" % (prefix, start + i * step, suffix)
            for i in range(count)]


def coorx_header(convention):
    """Mirror coorx:header."""
    return "Point,Y,X" if convention == "YX" else "Point,X,Y"


def coorx_row(name, pt, convention):
    """Mirror coorx:row: XY = X first as picked, YX swaps columns."""
    x, y = pt
    if convention == "YX":
        return "%s,%.3f,%.3f" % (name, y, x)
    return "%s,%.3f,%.3f" % (name, x, y)


def dim_manual_p(txt):
    """Mirror dimaudit:manual-p: group 1 present, non-empty, not '<>'."""
    return txt is not None and txt != "" and txt != "<>"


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

    t("total area 12+6", total_area([12.0, 6.0]), "Total area = 18.00 m2")
    t("total area single", total_area([12.5]), "Total area = 12.50 m2")
    t("total area empty", total_area([]), "Total area = 0.00 m2")

    t("numinc plain", numinc_labels("", 1, "", 1, 3), ["1", "2", "3"])
    t("numinc prefix/suffix",
      numinc_labels("D-", 101, "A", 1, 3), ["D-101A", "D-102A", "D-103A"])
    t("numinc step 5", numinc_labels("P", 0, "", 5, 3),
      ["P0", "P5", "P10"])
    t("numinc negative step", numinc_labels("", 10, "", -2, 3),
      ["10", "8", "6"])

    t("csv header XY", coorx_header("XY"), "Point,X,Y")
    t("csv header YX", coorx_header("YX"), "Point,Y,X")
    t("csv row XY", coorx_row("P1", (123.4567, 78.9), "XY"),
      "P1,123.457,78.900")
    t("csv row YX swapped", coorx_row("P1", (123.4567, 78.9), "YX"),
      "P1,78.900,123.457")
    t("csv row negative", coorx_row("P2", (-4.735, -2.597), "XY"),
      "P2,-4.735,-2.597")

    t("dim override empty", dim_manual_p(""), False)
    t("dim override placeholder", dim_manual_p("<>"), False)
    t("dim override manual", dim_manual_p("3500"), True)
    t("dim override absent", dim_manual_p(None), False)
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
