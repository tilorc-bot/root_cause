# 6698: Apply 2to3 "idioms" fixer to code base

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6698](https://github.com/sympy/sympy/issues/6698) |
| **State** | open |
| **Labels** | `Code quality`, `Dropping Python 2`, `Easy to Fix`, `imported` |
| **Opened** | 2013-01-20 |
| **Updated** | 2022-09-21 |

## Body

See http://docs.python.org/2/library/2to3.html#2to3fixer-idioms .  If you run "2to3 -f idioms sympy", it will spit out a diff file with all the changes (note, make sure your 2to3 is the one that comes with Python 3, as the one with Python 2 is slower. Just check the shebang of the file at "which 2to3".  For me, though, even the Python 3 one is slow).

You'll need to go through each change individually and make sure it is correct.  It seems to do three things, change "type(x) is A" to "isinstance(x, A)", "while 1" to "while True", and "x = list(stuff); s.sort()" to "x = sorted(stuff)".  The first is usually correct, but it isn't correct when a test file is checking the exact type of an object (note that isinstance(x, A) differs from "type(x) is A" in that the former also works if x is an instance of a subclass of A).  The while loop fixer should always be applied.  The list sorting fixer should be applied unless it would change the API (i.e., it really does need x to be a list, as maybe it returns it, or maybe it later indexes it).  If it just indexes it, check if it's really necessary.  So just remove the ones that don't seem relevant, and apply the diff using git apply or something.

Another relevant optional 2to3 fixer is ws_comma, which removes extra whitespace around commas, but I think most of those have already been fixed by recent PEP 8 PRs.  The other two skipped fixers are buffer, which doesn't apply (we don't use buffer), and set_literal, which we can't use because set literals are Python 2.7+ only.

Original issue for #6698: http://code.google.com/p/sympy/issues/detail?id=3599
Original author: https://code.google.com/u/asmeurer@gmail.com/

