# 5246: Remove dependence on Python's doctest

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5246](https://github.com/sympy/sympy/issues/5246) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2011-01-10 |
| **Updated** | 2021-11-19 |

## Body

Right now the doctesting code in runtests.py is basically half of the code from Python's doctest.py copied over, with some modifications.  The code uses a lot of monkey-patching and class inheritance to make the rest of the code that isn't copied over still work.  But every time we come across a bug in the doctest runner, it has been fixed in Python 2.6 from 2.5, or was introduced in some Python version, and the way to fix it is to copy some more code over.  c.f., issue 5140 and issue 4686 .

So I think we should just copy all the code over already and just check the doctest file for bug fixes to forward port with each Python release.

Original issue for #5246: http://code.google.com/p/sympy/issues/detail?id=2147
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5140, #4686
Original owner: https://code.google.com/u/asmeurer@gmail.com/

