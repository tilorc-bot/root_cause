# 8341: Calculus cheatsheet is misleading regarding limit directions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8341](https://github.com/sympy/sympy/issues/8341) |
| **State** | open |
| **Labels** | `Documentation`, `cheatsheet` |
| **Opened** | 2014-10-28 |
| **Updated** | 2022-03-01 |

## Body

Related: #8165 and #8175.

In the cheatsheet, `limit(f, x, a)` refers to `\lim_{x->a}f(x)`, as opposed to `limit(f, x, a, dir='+')`, which refers to `\lim_{x->a^+}f(x)`. This is misleading, as one (like me) may think that these are two different calls, and the first calculated the biderectional limit (which is not true).

