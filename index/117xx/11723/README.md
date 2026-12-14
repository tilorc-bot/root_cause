# 11723: linsolve never completes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11723](https://github.com/sympy/sympy/issues/11723) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-10-14 |
| **Updated** | 2021-02-14 |

## Body

I've ran this in a sympy shell, and on my computer and linsolve never completes for the following problem:
```
(c1, r_t1, r_t, r_b, r_m1, r_m, r31, c23, c24, vin, s, v0, v1, v2, v3, v4, v5, v6) = symbols('c1, r_t1, r_t, r_b, r_m1, r_m, r31, c23, c24, vin, s, v0, v1, v2, v3, v4, v5, v6')

S= Matrix([[1, 0, 0, 0, 0, 0, 0, vin], [-c1_s, c1_s + 1/r_t1, -1/r_t1, 0, 0, 0, 0, 0], [0, -1/r_t1, 1/r_t1 + 1/r_t, -1/r_t, 0, 0, 0, 0], [0, 0, -1/r_t, c23_s + 1/r_t + 1/r_b, -1/r_b, 0, -c23_s, 0], [0, 0, 0, -1/r_b, 1/r_m1 + 1/r_b, -1/r_m1, 0, 0], [0, 0, 0, 0, -1/r_m1, c24_s + 1/r_m1 + 1/r_m, -c24_s, 0], [-1/r31, 0, 0, -c23_s, 0, -c24_s, c23_s + c24_s + 1/r31, 0]])

from sympy.solvers.solveset import linsolve

print linsolve(S, (c1, r_t1, r_t, r_b, r_m1, r_m, r31, c23, c24, vin, s, v0, v1, v2, v3, v4, v5, v6))
```
sympy shell reports: Error: Operation timed out.

Just as an fyi, sage does not have a problem solving this system almost instantaneously.

