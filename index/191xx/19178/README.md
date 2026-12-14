# 19178: Tracking changes and tasks in systems.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19178](https://github.com/sympy/sympy/issues/19178) |
| **State** | open |
| **Labels** | `GSoC`, `solvers.dsolve.system` |
| **Opened** | 2020-04-23 |
| **Updated** | 2020-08-30 |

## Body

This issue is created in order to keep track of the tasks that are needed to be done to extend the ODE module of SymPy. The solvers and methods to be added and that are already added are tracked below:

n-equations linear first order solvers:

- [x] constant coefficient homogeneous solver.

- [x] constant coefficient non-homogeneous solver.

- [x] non-constant coefficient homogeneous solver.

- [x] non-constant coefficient non-homogeneous solver.

Other functionalities:

- [x] Higher order to first order reduction.

- [x] Weakly and Strongly connected components. 

- [ ] Special case non-linear solver where the independent variable can be eliminated.

- [ ] Undetermined coefficients solver.

But, before incorporating weakly and strongly connected components in solving the systems of ODEs, one of the main things that is needed is to add a main function named ```dsolve_system```, which takes a system of ODEs as input and accordingly matches the system to one of the solvers or divides the system of ODEs if it is divisible using the concept of strongly and weakly connected components. 

- [x] Adding the ```dsolve_system``` function along with the necessary helper functions.

Open PRs:
1. [Simplification Strategies](https://github.com/sympy/sympy/pull/19998)

Merged PRs:
1. [Constant coefficient homogeneous solver](https://github.com/sympy/sympy/pull/18720)
2. [Non-constant coefficient homogeneous solver](https://github.com/sympy/sympy/pull/19185)
3. [Constant coefficient non-homogeneous solver](https://github.com/sympy/sympy/pull/19341)
4. [Non-constant coefficient non-homogeneous solver](https://github.com/sympy/sympy/pull/19594)
5. [API change for the newly added solvers](https://github.com/sympy/sympy/pull/19653)
6. [dsolve_system function](https://github.com/sympy/sympy/pull/19695)
7.  [Tasks related to `checksysodesol`, `constants_renumber` and `linear_ode_to_matrix`](https://github.com/sympy/sympy/pull/19733)
8. [Strongly and weakly connected components to solve systems of ODEs](https://github.com/sympy/sympy/pull/19762)
9. [Higher-order to first-order reduction](https://github.com/sympy/sympy/pull/19838)


More information about the tasks given in:
https://github.com/sympy/sympy/wiki/ODE-Systems-roadmap
