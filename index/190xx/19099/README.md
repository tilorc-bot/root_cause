# 19099: Nested sum of binomials gives nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19099](https://github.com/sympy/sympy/issues/19099) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-04-10 |
| **Updated** | 2020-04-11 |

## Body

From stackoverflow:
https://stackoverflow.com/questions/61142239/nested-sums-in-sympy
```
t=Symbol('t')
s=Symbol('s')
a=Symbol('a')
k=Symbol('k')
k=2
Sum(binomial(k-t+s,a), (a,s+1,k-1), (s,0,k-2), (t,0,k-1) ).doit()
```
The Sum evaluates to nan.
