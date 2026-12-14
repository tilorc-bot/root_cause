# 18112: Substitution of functions in sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18112](https://github.com/sympy/sympy/issues/18112) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2019-12-23 |
| **Updated** | 2020-01-02 |

## Body

Suppose we have a complicated expression, say

F(x) = f(g(x)) * h(x).

Here f,g,h are some functions defined, for instance, as
f=lambda x: someexpression(x).

I want to differentiate in x and then substitute expressions for derivatives of f,g,h.

How to do this?


