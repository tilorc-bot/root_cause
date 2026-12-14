# 15707: `dsolve` output/return value is unclear

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15707](https://github.com/sympy/sympy/issues/15707) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2018-12-29 |
| **Updated** | 2020-03-05 |

## Body

I ran into a bug while solving a system of odes, not covered by any of unit tests. While trying to fix it, I realised I don't understand what `dsolve` actually returns -- lots of existing code just assumes it returns a single solution, however that doesn't always seem to be the case.

First, the [documentation](https://github.com/sympy/sympy/blob/master/sympy/solvers/ode.py#L533-L537) claims:
```
:py:meth:`~sympy.solvers.ode.dsolve` always returns an
          :py:class:`~sympy.core.relational.Equality` class (except for the
          case when the hint is ``all`` or ``all_Integral``).  If possible, it
          solves the solution explicitly for the function being solved for.
          Otherwise, it returns an implicit solution.    
```
However, that's not always true: if you try that `dsolve(Eq(diff(f(x), x), x / f(x)))`, you get two solutions: `sqrt(C + x^2)` and `-sqrt(C + x^2)`. Is it the specific solver's fault? If it is, what is it meant to do, return an arbitrary solution? That sounds pretty wrong.

Next, it's unclear what should be the return value for the systems of ODE. In most cases currently it is a list, where solutions are orderered according to the `func` argument. However, some solvers [return a set ](https://github.com/sympy/sympy/blob/54d7726c182065fc25df69b5d1030e568931d82f/sympy/solvers/ode.py#L8336) (I believe that's just a bug in implementation), and again, it's unclear what happens if the system admits multiple solutions.

Another thing is: if by default `dsolve` returns a single ('default') solution to ODE, and we use `dsolve` within solvers internally, wouldn't it potentially lose some of the solutions? Can't come up to the example/test quickly, but maybe I'm just missing something. Perhaps `dsolve` is only meant for users of the module and developers should instead use some other internal function with standartized output that always returns a list of solutions? 

Also somewhat related: https://github.com/sympy/sympy/issues/8006
