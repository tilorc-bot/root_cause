# 27993: `solve(Eq(x-pi-pi**2, 0))` gives incorrect solution for when x is assumed algebraic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27993](https://github.com/sympy/sympy/issues/27993) |
| **State** | open |
| **Labels** | `assumptions`, `solvers.solve` |
| **Opened** | 2025-04-25 |
| **Updated** | 2025-05-01 |

## Body

```python
from sympy import symbols, solve
x = symbols("x", algebraic=True)
print(solve(Eq(x-E, 0, evaluate=False))) # expected: [] 
print(solve(Eq(x-pi-E, 0))) # unexpected: [E + pi]
print(solve(Eq(x-pi-pi**2, 0))) # unexpected: [pi*(1 + pi)]
```

$\pi*(1 + \pi)$ is transcendental so giving `[pi*(1 + pi)]` as a solution when x is algebraic is incorrect. Similarly, it's an open question whether $e +\pi$ is transcendental, so giving `[E + pi]` may or may not be correct. I'm not exactly sure what should be returned by `solve(Eq(x-pi-E, 0))` — neither `[]` nor `[E + pi]` should be returned as the answer is unknown. Perhaps we could raise a not implemented exception in that case?

Edit: It seems like solve doesn't promise to find all solutions, so giving `[]` is probably fine. 
Edit2: It seems like `Eq(x-E, 0)` automatically simplifies to False when x is assumed algebraic. `solve(Eq(x-E, 0, evaluate=False))` still gives [] though. Maybe it forces a simplification at some point? `solveset` which is not supposed to take assumptions into consideration doesn't as expected here:
```python
x = symbols("x", rational=True)
print(solveset(Eq(x-E, 0, evaluate=False))) # gives {E} as expected
```
