# 26376: Adding other solvers to solveset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26376](https://github.com/sympy/sympy/issues/26376) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-20 |
| **Updated** | 2024-03-20 |

## Body

I was reading through the Gsoc 24 ideas where i saw this issues. I am a complete beginner to open source and contributions to it. So, i looked into the problem and came up with a relatively easy solution but as i said, i may be overlooking some problems. So, i just wanted a code review. Please let me know problems and suggestions, you have for me, so i could improve.
  
```
    if isinstance(f, list):
        solver_decide = []
        for i in f:
            if isinstance(i, str):
                solver_decide.append(i)
                f.remove(i)
        if len(solver_decide) > 1:
            raise ValueError("Wrong Format, Single Solver required.")
        else:
            if solver_decide[0] == "linsolve":
                solver = sympy.solvers.linsolve
            elif solver_decide[0] == 'nonlinsolve':
                solver = sympy.solvers.nonlinsolve
            else:
                raise ValueError("Invalid Solver.")
        if all(isinstance(i, (sympy.core.Eq, sympy.core.Symbol)) for i in f):
            equations = [i for i in f if isinstance(i, sympy.core.Eq)]
            symbols = [i for i in f if isinstance(i, sympy.core.Symbol)]
            return solver(equations, symbols)
        elif all(isinstance(i, (sympy.matrices.dense.MutableDenseMatrix, sympy.core.Symbol)) for i in f):
            equations = [i for i in f if isinstance(i, sympy.matrices.dense.MutableDenseMatrix)]
            symbols = [i for i in f if isinstance(i, sympy.core.Symbol)]
            return solver(equations, symbols)
    else:
        ..... #Sympify(f) and move through with the usual solveset method
  ```
  
 This would work as such :-
 ```
solveset([eq_lin1, eq_lin2, x, y, "linsolve"])
solveset([eq_lin1, eq_lin2, x, y, "nonlinsolve"])
```

This is just a prototype, so ofc, the over use of list comprehensions can be replaced with a single loop so it takes lesser time.
