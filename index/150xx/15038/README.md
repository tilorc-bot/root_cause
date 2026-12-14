# 15038: Incorrect notation when converting log with base to latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15038](https://github.com/sympy/sympy/issues/15038) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-08-05 |
| **Updated** | 2024-10-21 |

## Body

Issue comes when you try to get the latex equivalent of an expression like this `log(x, 3)` which should return `\log_{3}(x)` but instead you get `\log{\left (x \right )}`

    function = log(x, 3)
    print(latex(function))

prints the following

    \log{\left (x \right )}


