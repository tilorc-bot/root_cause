# 23322: make order of solving equations more judicious

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23322](https://github.com/sympy/sympy/issues/23322) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve`, `solvers.solve` |
| **Opened** | 2022-04-05 |
| **Updated** | 2025-08-03 |

## Body

The complexity of the solution one gets from `solve` and `nonlinsolve` for a series of equations depends on the order that the variables are presented. Would it be better to make the result canonical? Would it be better to pick a canonical order that is more likely to give smaller results? e.g. `x` appearing linearly in only one equation should be solved last with the values of `d` and `p` determined from the other equations.
```python
var('d p x k')
i = (d + p - x, d**2 + k**2 - y**2, -k**2 - p**2 + z**2)
s = [d, p, x]
for pr in permutations(s): (pr,count_ops(nonlinsolve(i,pr)))

((d, p, x), 494)
((d, x, p), 89)
((p, d, x), 494)
((p, x, d), 89)
((x, d, p), 89)
((x, p, d), 89)
```
Although these equations represent a connected system, `x` only appears in one equation. So a finer separation of equations to solve might entail removing equations in which a variable appears in only one equation and solve those last using values determined from the equations which must be solved simultaneously.
