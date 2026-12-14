# 16285: Adding the Hamiltonian Approach to Getting Equations of Motion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16285](https://github.com/sympy/sympy/issues/16285) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2019-03-17 |
| **Updated** | 2019-03-17 |

## Body

There is already a function in `sympy.calculus.euler.euler_equations` that gets the set of Euler-Lagrange equations for a given Lagrangian.
I believe we should have a corresponding function that takes in the **Hamiltonian** and outputs the 2N Hamilton's equations for that particle.
