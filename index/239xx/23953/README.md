# 23953: `reduce_inequalities` fails when using `&` to combine relationals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23953](https://github.com/sympy/sympy/issues/23953) |
| **State** | open |
| **Labels** | `simplify`, `solvers` |
| **Opened** | 2022-08-22 |
| **Updated** | 2025-10-14 |

## Body

From SO:
https://stackoverflow.com/questions/73433477/sympy-check-satisfiability-of-statement-involving-symbols/73433752?noredirect=1#comment129690767_73433752

I would expect these to both give `x = 3`:
```python
In [6]: reduce_inequalities([(x > 0), Eq(x,3)])
Out[6]: x = 3

In [7]: reduce_inequalities((x > 0) & Eq(x,3))
Out[7]: False
```
