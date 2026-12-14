# 18348: Refactor the ODE module using classes for solvers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18348](https://github.com/sympy/sympy/issues/18348) |
| **State** | open |
| **Labels** | `GSoC`, `Performance`, `solvers.dsolve` |
| **Opened** | 2020-01-15 |
| **Updated** | 2021-03-28 |

## Body

This is a suitable GSOC idea.

Currently the ODE module (sympy/solvers/ode.py) which implements the `dsolve` function is messy. The code there would be easier to understand and maintain if each of the separate solvers was implemented as a class.

The idea here is to have classes like
```python
class Solver:
    def __init__(self, eq, func):
        # Store the inputs passed to dsolve
        self.eq = eq
        self.func = func

class FirstLinear(Solver):
    def match(self):
        # return True if this method can solve the equation

    def get_general_solution(self):
        # return the general solution
```

The `dsolve` can be rewritten so it looks more like this:
```python
all_solvers = [
    FirstLinear,
    ...
]

def dsolve(eq, func):
    solvers = []
    for solvercls in all_solvers:
        solver = solvercls(eq, func)
        if solver.matches():
            solvers.append(solver)

    # Get the first solver that matched and use it to return the solution
    return solvers[0].get_general_solution()
```
Rewriting the code like this will make it much easier to understand and maintain. This can be done one solver at a time so if interested in this as a GSOC idea you could start beforehand by doing one or two solvers.

The real benefit of doing this will come at the end when `dsolve` can be written like
```python
def dsolve(eq, func):
    solvers = []
    for solvercls in all_solvers:
        solver = solvercls(eq, func)
        if solver.matches():
            # Shortcut this loop and return the solution immediately
            return solver.get_general_solution()
```
This will make dsolve *much* faster for most ODEs.
