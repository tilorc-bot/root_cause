# 6572: Remove "#doctest: +SKIP" comments on valid docstrings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6572](https://github.com/sympy/sympy/issues/6572) |
| **State** | open |
| **Labels** | `Bug`, `Easy to Fix`, `Testing`, `imported` |
| **Opened** | 2012-11-01 |
| **Updated** | 2026-12-14 |

## Body

```
In docstrings, we have examples from a python prompt, with input and output, e.g.

>>> x + x
2*x

The command bin/doctest is used to check that the output is consistent with the input. We sometimes have

>>> x + x  #doctest: +SKIP
3*x

Such a comment means that the docstring tester is not required to check the consistency of input/output. It is expected that the test fails even though, quite often, in an ideal world, it should really pass. As development continues, it's possible for the test to become valid and pass without the programmer removing the "#doctest: +SKIP" comment, perhaps because it wasn't noticed. One should investigate which docstring with "#doctest: +SKIP" comments are really valid and passing docstrings under all architecture, and remove the "#doctest: +SKIP" comment in those docstrings.
```

Original issue for #6572: http://code.google.com/p/sympy/issues/detail?id=3473
Original author: https://code.google.com/u/102137482174297837682/

