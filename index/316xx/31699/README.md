# 31699: solveset can miss roots of trigonometric equations on restricted domains

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31699](https://github.com/sympy/sympy/issues/31699) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-11 |
| **Updated** | 2026-12-11 |

## Body

## Reproducer

```python
from sympy import Interval, pi, sin, solveset, symbols

x = symbols("x")
s = sin(x)
solveset(s**2 + s, x, domain=Interval(0, 2*pi))
```

Actual result is `{0, pi, 2*pi}`. Expected result is `{0, pi, 3*pi/2, 2*pi}`. The missing root satisfies `sin(3*pi/2) = -1`.


## Cause and scope

When a trig or hyperbolic expression `g(x)` occurs repeatedly, `_solve_trig` can substitute `y = g(x)` and use the original domain of `x` to solve for `y`. In this example it solves `y**2 + y = 0` over `[0, 2*pi]`, which discards `y = -1` before back-substitution. 

The same mistake affects integer domains. With `g = sin(pi*x/6)`, solving `g**2 - g/2` over `S.Integers` loses the roots congruent to `1` or `5` modulo `12` because their intermediate value is `1/2`.

## Proposed fix

Use `S.Reals` for the auxiliary solve when the trig argument is provably real. Back-substitution already enforces the original domain on `x`. Keep the existing auxiliary domain when the argument is complex or its realness is unknown.

```diff
diff --git a/sympy/solvers/solveset.py b/sympy/solvers/solveset.py
--- a/sympy/solvers/solveset.py
+++ b/sympy/solvers/solveset.py
@@ -834,7 +834,8 @@ def _solve_trig(f, symbol, domain):
         # solve by change of variable
         y = Dummy('y')
         f_cov = f.subs(trig_expr, y)
-        sol_cov = solveset(f_cov, y, domain)
+        y_domain = S.Reals if trig_expr.args[0].is_real else domain
+        sol_cov = solveset(f_cov, y, y_domain)
         if isinstance(sol_cov, FiniteSet):
             return Union(
                 *[_solve_trig(trig_expr-s, symbol, domain) for s in sol_cov])
```

The guard matters. For `g = sin(x + I*log(2))` and `c = 3*I/4`, clean master returns all integer multiples of `2*pi` for `solveset(g**2 - 2*c*g + c**2, x, S.Reals)`. Using `S.Complexes` for the auxiliary solve in this case makes the real sine inverter reject `c`, producing `EmptySet`. The guarded patch preserves the original result.


