# 23281: Simplify integral expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23281](https://github.com/sympy/sympy/issues/23281) |
| **State** | open |
| **Labels** | `integrals`, `simplify` |
| **Opened** | 2022-03-24 |
| **Updated** | 2022-04-03 |

## Body

With
```
x, a, b, c = symbols ('x a b c')
f = Function ('f') (x)
```
is there a way to simplify
```
integrate (f, (x, a, b)) + integrate (f, (x, b, a))
```
and
```
integrate (f, (x, a, c)) + integrate (f, (x, c, b)) - integrate (f, (x, a, b))
```
to zero?
