# 29267: solve_decomposition raises UnboundLocalError when y_s is an unevaluated Intersection [DeepTest]

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29267](https://github.com/sympy/sympy/issues/29267) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-27 |
| **Updated** | 2026-02-28 |

## Body

   ## Description

   `solve_decomposition` crashes with `UnboundLocalError: cannot access local variable 'iter_iset'`
   when the intermediate set `y_s` evaluates to an unevaluated `Intersection` (rather than
   `ImageSet`, `Union`, `FiniteSet`, or `EmptySet`).

   ## Reproducer

   ```python
   from sympy import symbols, S, exp, sin
   from sympy.solvers.solveset import solve_decomposition

   x, a = symbols('x a', real=True)
   solve_decomposition(exp(sin(x) + a) - 1, x, S.Reals)

  Traceback

   UnboundLocalError: cannot access local variable 'iter_iset' where it is not associated with a value

  at line 1222 in sympy/solvers/solveset.py.

  Root Cause

  In solve_decomposition, the expression decomposes into [x*exp(a)-1, exp(x), sin(x)]. On the 3rd iteration (g =
  sin(x)):

   - y_s = Intersection(frange, result) evaluates to Intersection({-a}, Interval(-1, 1))
   - This is an unevaluated Intersection because SymPy cannot determine symbolically whether -a ∈ [-1, 1].
   - The else branch checks isinstance(y_s, ImageSet), isinstance(y_s, Union),
   and y_s is S.EmptySet, but not Intersection or any other set type.
   - iter_iset is never assigned → UnboundLocalError.

  Suggested Fix

  Add a fallback in the else branch, e.g., return a ConditionSet when y_s is an unhandled set type:

   else:
       if isinstance(y_s, ImageSet):
           iter_iset = (y_s,)
       elif isinstance(y_s, Union):
           iter_iset = y_s.args
       elif y_s is S.EmptySet:
           return S.EmptySet
       else:
           # Unhandled set type (e.g. Intersection with symbolic parameters)
           return ConditionSet(symbol, Eq(f, 0), domain)

  Environment

   - SymPy version:
    1.14.0
   - Python version:
    3.13

