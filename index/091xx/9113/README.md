# 9113: Defer unicode testing until first use

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9113](https://github.com/sympy/sympy/issues/9113) |
| **State** | open |
| **Labels** | `Testing`, `printing`, `printing.pretty` |
| **Opened** | 2015-03-09 |
| **Updated** | 2019-03-22 |

## Body

`sympy/printing/pretty/__init__.py` calls `pprint_try_use_unicode()`, accessing and initializing the Unicode printing facilities at load time. This means that the caller does not get a chance to prevent Unicode initialization (and maybe set up their own). It also means that if Unicode initialization raises an exception (as has recently happened under mod_wsgi), the user has no way to fix this except by modifying SymPy.

This should be fixed by deferring the call to `pprint_try_use_unicode()` until the first use of Unicode stuff.
Challenges:
1) Identify all places that need to have Unicode initialized. A good place to start would be to look inside `pprint_try_use_unicode`, see what variables it sets, and find the places in SymPy that access these variables.
2) Avoid peppering the printing code with Unicode initialization checks.

