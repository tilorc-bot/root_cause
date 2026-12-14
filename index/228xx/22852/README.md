# 22852: Domain for many combinations of surds

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22852](https://github.com/sympy/sympy/issues/22852) |
| **State** | open |
| **Labels** | `Performance`, `polys`, `solvers.linsolve`, `solvers.solve` |
| **Opened** | 2022-01-12 |
| **Updated** | 2023-01-17 |

## Body

### Discussed in https://github.com/sympy/sympy/discussions/22848

<div type='discussions-op-text'>

<sup>Originally posted by **mariogeiger** January 12, 2022</sup>
Hi,

I have `sympy 1.9` installed and I try to solve the following system of linear equations:

```python
variables = ["x0", "x1", "x2", "x3", "x4", "x5"]
constraints = [
    "-sqrt(6)*x1/210 + sqrt(33)*x2/2310 - sqrt(33)*x4/13860 + sqrt(4290)*x5/8316",
    "sqrt(11)*(x2 - x4)/660",
    "sqrt(11)*(-x2 + x4)/660",
    "sqrt(11)*x2/660 + sqrt(10)*x3/90 + 7*sqrt(11)*x4/1980 - sqrt(1430)*x5/5940",
    "-sqrt(6)*x1/210 + 13*sqrt(33)*x2/13860 - 2*sqrt(33)*x4/3465 + sqrt(4290)*x5/8316",
    "sqrt(33)*(x2 - x4)/990",
    "sqrt(33)*(-x2 + x4)/1980",
    "-sqrt(10)*x0/90 - sqrt(11)*x2/495 + sqrt(10)*x3/90 + sqrt(11)*x4/495",
    "-sqrt(10)*x0/90 + 2*sqrt(11)*x2/495 + sqrt(10)*x3/90 - 2*sqrt(11)*x4/495",
    "-sqrt(6)*x1/210 - 2*sqrt(33)*x2/3465 + 13*sqrt(33)*x4/13860 + sqrt(4290)*x5/8316",
    "sqrt(10)*x0/90 - sqrt(2)*x1/105 + 17*sqrt(11)*x2/3465 + sqrt(11)*x4/1155 + sqrt(1430)*x5/13860",
    "sqrt(10)*x0/90 + 2*sqrt(11)*x2/495 - sqrt(10)*x3/90 - 2*sqrt(11)*x4/495",
]

constraints = [sympy.simplify(x) for x in constraints]
variables = [sympy.simplify(x) for x in variables]
```

Some lines in this system are equivalent. For instance if I solve the 10 first line I get the correct solution in **less than 3 seconds**:
```python
sol = sympy.solve(constraints[:10], variables)
assert all(sympy.simplify(x.subs(sol)) == 0 for x in constraints)
```

Here is my problem, if I try to solve the full system with `sympy.solve(constraints, variables)` the algorithm is still running after few minutes of executions.

Using the git version `1.10.dev` does not solve the problem.</div>
