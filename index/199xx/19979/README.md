# 19979: End of GSoC 2020: code quality checks for sympy.stats

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19979](https://github.com/sympy/sympy/issues/19979) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-08-18 |
| **Updated** | 2020-12-12 |

## Body

Issue to keep track of code quality checks to perform on `sympy.stats` before the end of GSoC 2020.

- [ ] check that every newly created class works with `P`, `E`, `var`, `cov`, `moment`, ...
- [ ] check that every newly created class works with `.rewrite(Integral)`, `.rewrite(Sum)`.
- [ ] check that conditional expressions work on `P`, `E`, `var`, `cov`, ... for every newly defined class.
