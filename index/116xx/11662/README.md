# 11662: Solve: If exist an imaginary value in the solutions and we send a ineq we get False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11662](https://github.com/sympy/sympy/issues/11662) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, well when we have a mix of eq + ineq, but the eq (or maybe too the ineq), have imaginary values (not alls) we always will get `False`:

```
>>> solve([Eq(-x**3+x-1,0), x<0])
False
the solution should be:
{x: -(3*sqrt(69)/2 + 27/2)**(1/3)/3 - 1/(3*sqrt(69)/2 + 27/2)**(1/3)}
>>> solve([Eq(-x**3+x-1,0), x>0])
False
The solutions should be:
[{x: -1/((-1/2 - sqrt(3)*I/2)*(3*sqrt(69)/2 + 27/2)**(1/3)) - (-1/2 - sqrt(3)*I/2)*(3*sqrt(69)/2 + 27/2)**(1/3)/3}, {x: -(-1/2 + sqrt(3)*I/2)*(3*sqrt(69)/2 + 27/2)**(1/3)/3 - 1/((-1/2 + sqrt(3)*I/2)*(3*sqrt(69)/2 + 27/2)**(1/3))}]
```

Thx. Cya.

