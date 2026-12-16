import re

from diffs import changed_lines, is_test_file, modules, parse_diff, paths, render_files, split_fix

FIX = """Fix the diff of two things.

This description talks about a diff --git in prose, and about
--- dashes that do not start a diff.

--- a/not/a/file.py
+++ b/nor/this.py
is prose too, as no hunk header follows.

diff --git a/sympy/core/mul.py b/sympy/core/mul.py
index 1..2 100644
--- a/sympy/core/mul.py
+++ b/sympy/core/mul.py
@@ -10,4 +10,5 @@ def f(x):
     a = 1
-    b = 2
+    b = 3
+    c = 4

     return a
diff --git a/sympy/core/tests/test_mul.py b/sympy/core/tests/test_mul.py
new file mode 100644
--- /dev/null
+++ b/sympy/core/tests/test_mul.py
@@ -0,0 +1,2 @@
+def test_x():
+    assert "<script>alert(1)</script>"
diff --git a/sympy/old.py b/sympy/old.py
deleted file mode 100644
--- a/sympy/old.py
+++ /dev/null
@@ -1,1 +0,0 @@
-x = 1
\\ No newline at end of file
diff --git a/sympy/a.py b/sympy/b.py
similarity index 90%
rename from sympy/a.py
rename to sympy/b.py
--- a/sympy/a.py
+++ b/sympy/b.py
@@ -1,2 +1,2 @@
--- a comment that starts with dashes
+++ a line that starts with plusses
--- a/sympy/phantom/x.py
+++ b/sympy/phantom/y.py
"""


def test_description_and_diff_are_split_at_the_first_diff_line():
    description, diff = split_fix(FIX)
    assert description.startswith("Fix the diff of two things.") and "in prose" in description
    assert "+++ b/nor/this.py" in description
    assert diff.startswith("diff --git a/sympy/core/mul.py")
    assert split_fix("Only prose, no diff.") == ("Only prose, no diff.", "")
    plain = "Title\n\n--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n-a\n+b\n"
    assert split_fix(plain) == ("Title", "--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n-a\n+b\n")


def test_files_statuses_counts_and_line_numbers():
    files = parse_diff(split_fix(FIX)[1])
    # Source files first, then tests.
    assert [(f["path"], f["status"], f["added"], f["removed"]) for f in files] == [
        ("sympy/core/mul.py", "modified", 2, 1),
        ("sympy/old.py", "deleted", 0, 1),
        ("sympy/b.py", "renamed", 2, 2),
        ("sympy/core/tests/test_mul.py", "added", 2, 0),
    ]
    mul = files[0]["hunks"][0]["lines"]
    assert mul[:4] == [(" ", 10, 10, "    a = 1"), ("-", 11, None, "    b = 2"), ("+", None, 11, "    b = 3"),
                       ("+", None, 12, "    c = 4")]
    assert mul[4] == (" ", 12, 13, "")  # an empty line inside a hunk is context
    assert files[1]["hunks"][0]["lines"][-1] == ("\\", None, None, "No newline at end of file")
    assert files[2]["old"] == "sympy/a.py" and files[2]["new"] == "sympy/b.py"
    # A removed line that starts with "--" and an added one with "++" are lines, not headers.
    assert files[2]["hunks"][0]["lines"] == [("-", 1, None, "-- a comment that starts with dashes"),
                                             ("+", None, 1, "++ a line that starts with plusses"),
                                             ("-", 2, None, "-- a/sympy/phantom/x.py"),
                                             ("+", None, 2, "++ b/sympy/phantom/y.py")]
    # A renamed file counts under both paths; lines that look like headers name no file or module.
    assert paths(files) == ["sympy/a.py", "sympy/b.py", "sympy/core/mul.py", "sympy/core/tests/test_mul.py",
                            "sympy/old.py"]
    assert modules(files) == {"core", "sympy"}
    assert is_test_file("sympy/core/tests/test_mul.py") and is_test_file("test_x.py")
    assert not is_test_file("sympy/core/mul.py")


def test_rendering_escapes_everything():
    hostile = FIX.replace("sympy/old.py", 'sympy/<img src=x onerror="a()">.py')
    html = render_files(parse_diff(split_fix(hostile)[1]))
    assert "<script>" not in html and "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    assert "<img" not in html and "&lt;img src=x onerror=&quot;a()&quot;&gt;.py" in html
    assert re.findall(r'<section class="dfile" id="(file-\d+)">', html) == ["file-1", "file-2", "file-3", "file-4"]
    assert '<tr class="del"><td class="ln">11</td><td class="ln"></td><td class="code">-    b = 2</td></tr>' in html
    assert '<tr class="add"><td class="ln"></td><td class="ln">12</td><td class="code">+    c = 4</td></tr>' in html
    assert '<tr class="hunk">' in html and "sympy/a.py → sympy/b.py" in html


def test_changed_lines_for_searching():
    text = changed_lines(parse_diff(split_fix(FIX)[1]))
    assert "    b = 3" in text and "    b = 2" in text and "    a = 1" not in text
    assert "sympy/core/mul.py" not in text
    assert "-- a/sympy/phantom/x.py" in text  # a removed line, even when it looks like a header
