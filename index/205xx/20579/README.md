# 20579: precision of float  inaccurate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20579](https://github.com/sympy/sympy/issues/20579) |
| **State** | open |
| **Labels** | `Could Close`, `floats`, `parsing.latex` |
| **Opened** | 2020-12-11 |
| **Updated** | 2020-12-13 |

## Body

e = parse_latex("6.1-6")
e = e.doit()
print(e)

0.0999999999999996
---------------------------------------------------------------
is this a bug？can "e" be 0.1 rather than 0.0999999999999996?
