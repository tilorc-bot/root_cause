# SymPy #31711 — `solve` discards a contradiction

All four failures have one cause. When an equation contains only parameters,
`solve` treats an inconclusive constancy test as grounds to discard it. Here
the discarded equation requires either `1 = 0` or `2 = 0` everywhere it is
defined. The remaining system consists solely of `x = 0`.

## Where the equation disappears

In `sympy/solvers/solvers.py`, `solve` builds a new list of equations
(lines 1088–1102 at `3de2294ddce7`).

```python
ok = False
if fi.free_symbols & symset:
    ok = True
else:
    if fi.is_number:
        if fi.is_Number:
            if fi.is_zero:
                continue
            return []
        ok = True
    else:
        if fi.is_constant():
            ok = True
if ok:
    newf.append(fi)
```

For the second expression, `fi.free_symbols` is `{c}`, `symset` is `{x}`
and `fi.is_number` is false. At line 1099, `None` has the same truth value
as `False`, leaving `ok` false. Line 1107 replaces the input with
`f = newf`. By line 1199, `linear, solution = _solve_system(f, symbols, **flags)`
passes only `[x]` to the system solver.

The distinction between `None` and `False` matters here. The docstring of
`Expr.is_constant` in `sympy/core/expr.py` (lines 629–631) explicitly allows
`None` when constancy is inconclusive. The method simplifies a local copy,
recognizes zero early, and ultimately checks the denominators of the
**original** expression (lines 725, 730–731 and 783–784, intervening code omitted).

```python
    expr = expr.simplify()
# ...
if expr.is_zero:
    return True
# ...
from sympy.solvers.solvers import denoms
return fuzzy_not(fuzzy_or(den.is_zero for den in denoms(self)))
```

For `r = 1/(c + 1) + c/(c + 1)`, the simplified `expr` is 1 and its
derivative is zero. But `denoms(self)` still contains `c + 1`, whose
`is_zero` is unknown for unrestricted `c`. The fuzzy operations propagate
that uncertainty. The possible pole at `c = -1` gives no way to satisfy
the equation.

## Experiments

I used `sys.settrace` on the clean master checkout to record the locals and
return value of `is_constant`, the contents of `newf`, and the arguments
and returns of `_solve_system`. Each row reached line 784 with derivative
zero, returned `None` and left `newf == [x]`.

| Failing check | Second expression | Local `expr` | Denominator with unknown zero status |
| --- | --- | --- | --- |
| rational identity | `r` | 1 | `c + 1` |
| rational identity with dict=True | `r` | 1 | `c + 1` |
| difference of squares | `(c**2 - 1)/(c - 1) - c` | 1 | `c - 1` |
| rational sum plus one | `r + 1` | 2 | `c + 1` |

In every case `_solve_system([x], [x], ...)` returned `(True, [{x: 0}])`.
The default output unpacked the mapping, while `dict=True` kept the list.

To isolate the decision, I temporarily wrapped `Expr.is_constant` in memory.
I returned `True` only for the second expression when the immediate caller
was `solve` at line 1099. All other calls used the original method. In all
four runs the **unchanged** second expression now reached `_solve_system`.
It formed a separate component with no requested symbols (lines 1805–1839).
The recursive call returned `(True, [])` from this branch (lines 1799–1803).

```python
if not symbols:
    u = Dummy()
    if all(e.is_zero or checksol(u, u, e) for e in exprs):
        return True, [{}]
    return True, []
```

The Cartesian product with that empty component had no solutions. All four
public calls returned `[]`. This isolates the loss to the filter before
system solving.

I also traced the unmodified controls. The trigonometric identity had no
denominators, and with positive `p`, `(p + 1).is_zero` was `False`. Both
constancy tests returned `True` and both systems returned `[]`. For `r - 1`,
the simplified zero triggered line 731. Its component returned `(True, [{}])`,
preserving `{x: 0}`. Asking for both `x` and `c` retained `r` by symbol
intersection alone and returned `[]`.

## Related issues

I found no other issue demonstrating the same loss of an equation on an
inconclusive constancy test. The closest comparisons were as follows.

- **#24835, problem 1 and the general case.** I ran `solve(..., dict=True)`
  on both the rational and polynomial systems for all 31 nonempty subsets
  of `(a, b, c, d, x)`. Across 62 calls, all 28 tests at line 1099 returned
  `False`. For instance, `a/b - 5` and `c/d - 5` genuinely vary with their
  parameters. This exercises the same filter but concerns its treatment
  of known nonconstant constraints. The polynomial zero identity in the
  last comment returned `True` and survived. In **#11654** the analogous
  `solve([Eq(y, 1), Eq(x + y, 1)], x)` also dropped a known nonconstant
  expression, `y - 1`. Its other three examples all involve the requested
  symbols in every equation.
- **#25849.** I traced the reported two equations on master and on
  `77a1e4c87bff`, the parent of the merge of PR #30886. On both revisions
  the rational expression simplified to zero, `is_constant()` returned
  `True`, and both equations reached `_solve_system`. The component with
  no symbols returned `(False, [])` on the older revision and
  `(True, [{}])` on master. That explains the older empty result and
  master's `{x: 0}`. The original exception traceback also reaches polynomial
  conversion inside `_solve_system`.
- **#20610 and #26504.** I traced `solve([x + y, sqrt(2)], [x, y])` and
  the reduced call `solve([3*log(2) + 7*log(3)], dict=True, exclude=(x,))`.
  Both constants had `is_number == True` and reached the system solver.
  The historical tracebacks concern polynomial conversion and matrix
  indexing there, respectively.
- **#31730 and #31286 S4.** I reproduced `[{y: 0}]` for both inconsistent
  exponential systems and `[{x: 1}]` for S4. Each trace showed that every
  equation reached `_solve_system`. The missing constraints arise later.
  The matrix example V10 in #31286 concerns mismatched dimensions in
  `linsolve`. **#28713** concerns literal constants in `nonlinsolve`, whose
  two examples both returned `EmptySet` on master.
- **#19576 and #19584.** The radical quotient in those reports gave
  `False` from `is_constant()` in my runs. They concern simplification and
  the predicate itself. Neither report demonstrates `solve` dropping an
  equation on `None`. **#11444 and #12091** mention the exact conditional,
  but their tracebacks show substitution raising a `TypeError` inside
  `is_constant` before it returns.
- **#26080** concerns the representation of unconstrained solutions.
  I got `[]` for each of `[]`, `[0]` and `[1]` with `dict=True` and unknowns
  `[x, y, z]`. None requires a symbolic constancy test.

I searched the SymPy tracker titles, bodies and comments for issue links,
`fi.is_constant`, `_solve_system`, constant or ignored equations, inconsistent
systems and examples of `solve` with rational expressions in lists. I used
PRs #25857, #30886 and #31727 as context only. I did not search mpmath,
discussions or external links, or run every matched example. Apart from
the #25849 comparison, I did not reproduce historical versions or date the
regression. The experiments do not establish what happens for arbitrary
expressions where both constancy and the subsequent zero test are inconclusive.
