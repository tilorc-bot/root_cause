# 8147: Recursion depth exceeded in as_int(Rational(0, 0))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8147](https://github.com/sympy/sympy/issues/8147) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2014-09-29 |
| **Updated** | 2019-03-24 |

## Body

while using as_int(Rational(0, 0)) combined there is a recursion depth exceeded, the 0/0 form causes runtime error is as_int

