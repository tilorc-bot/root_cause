# 9650: Inconsistent 'order' setting in StrPrinter _default_settings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9650](https://github.com/sympy/sympy/issues/9650) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2015-07-11 |
| **Updated** | 2019-03-21 |

## Body

`StrPrinter` uses `None` as a default for the 'order' kwarg for some member functions but then checks for `'none'` (the string).

You can see it here: https://github.com/sympy/sympy/blob/00308454b0ebcf48a6400d9e4314087ce2478eca/sympy/printing/str.py#L47-L48

The naive fix seems to be to add a check for `self.order is None` but I'm concerned that this will alter default behavior and perhaps break code in unpredictable ways. @jcrist?

