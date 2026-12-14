# 23163: solveset freezes on `Eq(sin(x)+tan(x),1)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23163](https://github.com/sympy/sympy/issues/23163) |
| **State** | open |
| **Labels** | `Performance`, `solvers.solveset` |
| **Opened** | 2022-02-25 |
| **Updated** | 2023-12-16 |

## Body

solveset freezes in code
```python
x=symbols('x', real=True)

eq = Eq(sin(x) + tan(x), 1)

# hangs
solveset(eq, domain=S.Reals)
```

Solution is however,
```python3
n=symbols('n', integer=True)
x_solution=2*(n*pi - atan( 1/sqrt(2) + sqrt(1/2*(2*sqrt(2)-1)) ))
```
