# 14213: Problems with diff(Sum((-1)**(n - 1)*x**n/n, (n,1,oo)).doit(),x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14213](https://github.com/sympy/sympy/issues/14213) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-15 |
| **Updated** | 2019-02-26 |

## Body

```
>>> (diff(Sum((-1)**(n - 1)*x**n/n, (n,1,oo)).doit(),x)
 ⎛⎧     -1                             ⎞
 ⎜⎪    ─────       for │x│ ≤ 1 ∧ -x ≠ 1⎟
 ⎜⎪    x + 1                           ⎟
 ⎜⎪                                    ⎟
 ⎜⎪  ∞                                 ⎟
 ⎜⎪ ____                               ⎟
 ⎜⎪ ╲                                  ⎟
-⎜⎨  ╲       n  n                      ⎟
 ⎜⎪   ╲  (-1) ⋅x                       ⎟
 ⎜⎪   ╱  ────────       otherwise      ⎟
 ⎜⎪  ╱      x                          ⎟
 ⎜⎪ ╱                                  ⎟
 ⎜⎪ ‾‾‾‾                               ⎟
 ⎜⎪n = 1                               ⎟
 ⎝⎩                                    ⎠
```
There is a minus sign outside the left brace, I have never seen that notation
I think it would be better if the 2 conditions at the top had brackets around them, 
```
for (│x│ ≤ 1) ∧ (-x ≠ 1)
```
Problem with the bottom term too
