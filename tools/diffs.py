"""Read a fix (a unified diff, optionally after a description) and show it as HTML, like a pull request's
"Files changed" view. A fix is model-written text: everything from it is escaped."""

import re
from html import escape

HUNK = re.compile(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(.*)")


def e(value):
    return escape(str(value), quote=True)


def plain_start(lines, n):
    """Whether line n starts a plain unified diff: "--- ", then "+++ ", then a hunk header."""
    return (lines[n].startswith("--- ") and n + 2 < len(lines) and lines[n + 1].startswith("+++ ")
            and HUNK.match(lines[n + 2]) is not None)


def split_fix(text):
    """(description, diff): the description is the text before the first line that starts a diff ("diff --git",
    or "--- " and "+++ " followed by a hunk header); a word "diff" or such lines in the prose do not count."""
    lines = text.split("\n")
    for n, line in enumerate(lines):
        if line.startswith("diff --git ") or plain_start(lines, n):
            return "\n".join(lines[:n]).strip(), "\n".join(lines[n:])
    return text.strip(), ""


def path_of(raw):
    """A path from a ---/+++ line or a diff --git header: without a/ or b/, None for /dev/null."""
    raw = raw.split("\t")[0].strip()
    if raw == "/dev/null":
        return None
    return raw[2:] if raw[:2] in ("a/", "b/") else raw


def is_test_file(path):
    parts = (path or "").split("/")
    return "tests" in parts[:-1] or parts[-1].startswith("test_")


def parse_diff(diff):
    """The files a unified diff changes: [{"old", "new", "path", "status", "added", "removed", "hunks"}], where
    status is "modified", "added", "deleted" or "renamed", and each hunk is {"header", "lines"} with lines
    (kind, old number, new number, text) and kind one of " ", "+", "-", "\\\\"."""
    files, current, hunk, old_no, new_no = [], None, None, 0, 0

    def start(old=None, new=None):
        f = {"old": old, "new": new, "status": "modified", "added": 0, "removed": 0, "hunks": []}
        files.append(f)
        return f

    lines = diff.split("\n")
    header = False  # between "diff --git" and the first hunk: ---, +++ and the other header lines belong there
    for n, line in enumerate(lines):
        if hunk is not None and (hunk["left"] > 0 or hunk["right"] > 0) and line[:1] in (" ", "+", "-", ""):
            kind = line[:1] or " "  # an empty line inside a hunk is an empty context line
            if kind == " ":
                hunk["lines"].append((" ", old_no, new_no, line[1:]))
                old_no, new_no = old_no + 1, new_no + 1
                hunk["left"], hunk["right"] = hunk["left"] - 1, hunk["right"] - 1
            elif kind == "-":
                hunk["lines"].append(("-", old_no, None, line[1:]))
                old_no, hunk["left"] = old_no + 1, hunk["left"] - 1
                current["removed"] += 1
            else:
                hunk["lines"].append(("+", None, new_no, line[1:]))
                new_no, hunk["right"] = new_no + 1, hunk["right"] - 1
                current["added"] += 1
            continue
        if hunk is not None and line.startswith("\\"):
            hunk["lines"].append(("\\", None, None, line[1:].strip()))
            continue
        hunk = None
        if line.startswith("diff --git "):
            m = re.match(r"diff --git (\S+) (\S+)", line)
            current, header = (start(*(path_of(x) for x in m.groups())) if m else start()), True
        elif line.startswith("--- ") and (header or plain_start(lines, n)):
            if not header:
                current = start()
            current["old"] = path_of(line[4:])
            if current["old"] is None:
                current["status"] = "added"
        elif line.startswith("+++ ") and current is not None:
            current["new"] = path_of(line[4:])
            if current["new"] is None:
                current["status"] = "deleted"
        elif line.startswith("@@") and current is not None:
            m = HUNK.match(line)
            header = False
            if m:
                old_no, new_no = int(m.group(1)), int(m.group(3))
                left = 1 if m.group(2) is None else int(m.group(2))
                right = 1 if m.group(4) is None else int(m.group(4))
                hunk = {"header": line, "lines": [], "left": left, "right": right}
                current["hunks"].append(hunk)
        elif current is not None and line.startswith("new file mode"):
            current["status"] = "added"
        elif current is not None and line.startswith("deleted file mode"):
            current["status"] = "deleted"
        elif current is not None and line.startswith("rename from "):
            current["old"], current["status"] = line[len("rename from "):], "renamed"
        elif current is not None and line.startswith("rename to "):
            current["new"], current["status"] = line[len("rename to "):], "renamed"
    for f in files:
        if f["status"] == "added":
            f["old"] = None
        if f["status"] == "deleted":
            f["new"] = None
        if f["status"] == "modified" and f["old"] and f["new"] and f["old"] != f["new"]:
            f["status"] = "renamed"
        f["path"] = f["new"] or f["old"] or "?"
        for h in f["hunks"]:
            h.pop("left"), h.pop("right")
    # Source files first, then tests, each in the order of the diff.
    return sorted(files, key=lambda f: is_test_file(f["path"]))


def changed_lines(files):
    """The added and removed lines of parsed files, as text to search."""
    return "\n".join(text for f in files for h in f["hunks"] for kind, _, _, text in h["lines"] if kind in "+-")


def paths(files):
    """Every path a fix touches: both the old and the new path of a renamed file."""
    return sorted({p for f in files for p in (f["old"], f["new"]) if p})


def modules(files):
    """The SymPy subpackages the files are in ("sympy" for a file directly in sympy/); files in tests/ folders and
    outside sympy/ (such as doc/) are left out."""
    areas = set()
    for path in paths(files):
        parts = path.split("/")
        if parts[0] == "sympy" and "tests" not in parts[:-1]:
            areas.add(parts[1] if len(parts) > 2 else "sympy")
    return areas


def file_anchor(n):
    return f"file-{n}"


def render_files(files):
    """The list of changed files and then each file's diff, with old and new line numbers."""
    out = ['<table class="dfiles"><tbody>']
    for n, f in enumerate(files, 1):
        label = f"{f['old']} → {f['new']}" if f["status"] == "renamed" else f["path"]
        status = "" if f["status"] == "modified" else f' <span class="dstatus">{e(f["status"])}</span>'
        out.append(f'<tr><td><a href="#{file_anchor(n)}"><code>{e(label)}</code></a>{status}</td>'
                   f'<td class="num"><span class="dadd">+{f["added"]}</span> '
                   f'<span class="ddel">−{f["removed"]}</span></td></tr>')
    out.append("</tbody></table>\n")
    for n, f in enumerate(files, 1):
        label = f"{f['old']} → {f['new']}" if f["status"] == "renamed" else f["path"]
        status = "" if f["status"] == "modified" else f' <span class="dstatus">{e(f["status"])}</span>'
        out.append(f'<section class="dfile" id="{file_anchor(n)}"><div class="dhead"><code>{e(label)}</code>'
                   f'{status} <span class="dadd">+{f["added"]}</span> <span class="ddel">−{f["removed"]}</span></div>'
                   '<div class="dbody"><table class="diff"><tbody>')
        for h in f["hunks"]:
            out.append(f'<tr class="hunk"><td class="ln"></td><td class="ln"></td><td class="code">{e(h["header"])}'
                       "</td></tr>")
            for kind, old, new, text in h["lines"]:
                cls = {"+": "add", "-": "del", " ": "ctx", "\\": "note"}[kind]
                sign = "" if kind == "\\" else kind
                out.append(f'<tr class="{cls}"><td class="ln">{"" if old is None else old}</td>'
                           f'<td class="ln">{"" if new is None else new}</td>'
                           f'<td class="code">{e(sign)}{e(text)}</td></tr>')
        if not f["hunks"]:
            out.append('<tr class="note"><td class="ln"></td><td class="ln"></td><td class="code">No changed lines '
                       "shown (for example a file that is only renamed).</td></tr>")
        out.append("</tbody></table></div></section>\n")
    return "".join(out)
