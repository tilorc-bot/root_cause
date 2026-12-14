# 25429: log(x, a) (log in any base) is turn in log(x) when printing latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25429](https://github.com/sympy/sympy/issues/25429) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2023-07-26 |
| **Updated** | 2023-08-29 |

## Body

I'm trying to print some logarithms. I tried with sympy 1.11 and 1.12 and the same issue. I don't get the base, I mean I know that, if I want to print log(x, 3), I should get log(x)/log(3) which is fine, but I'm only getting log(x)
