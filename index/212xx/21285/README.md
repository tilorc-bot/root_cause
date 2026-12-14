# 21285: Improve as_relational for Integers and Naturals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21285](https://github.com/sympy/sympy/issues/21285) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2021-04-10 |
| **Updated** | 2021-04-11 |

## Body

`Integers.as_relational(x)` gives the following output:
```python
>>> Integers.as_relational(x)  # and similar for Naturals and Naturals0
(-oo < x) & (x < oo) & Eq(floor(x), x) 
```
But it should be:
```python
>>> Integers.as_relational(x)  # and similar for Naturals and Naturals0
(-oo < x) & (x < oo) & Eq(Mod(x, 1), 0)
```
Same for the `Naturals`.
Because `floor` is defined on complex numbers and the relationals required input to be real.

_Originally posted by @smichr in https://github.com/sympy/sympy/pull/21259#discussion_r611004406_
