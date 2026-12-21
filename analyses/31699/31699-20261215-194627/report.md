# SymPy #31699 — A restriction on x discards attainable function values

All five failures have one cause in `sympy/solvers/solveset.py` at
`3de2294ddce7`. For an equation `P(g(x)) = 0` with `x` in a domain
`D`, the substitution `y = g(x)` gives values in the image `g(D)`.
There is no general implication that `y` belongs to `D`. For example,
`3*pi/2` belongs to `[0, 2*pi]` even though its sine is outside that interval.

## Where the roots disappear

`_solveset` dispatches these equations to `_solve_trig` (lines 1311–1313).
The traversal at lines 814–824 counts two occurrences of the same function
application in each case. A single occurrence takes the direct inversion
path at line 825. For repeated occurrences, lines 838–845 read

```python
    elif count:
        # solve by change of variable
        y = Dummy('y')
        f_cov = f.subs(trig_expr, y)
        sol_cov = solveset(f_cov, y, domain)
        if isinstance(sol_cov, FiniteSet):
            return Union(
                *[_solve_trig(trig_expr-s, symbol, domain) for s in sol_cov])
```

Line 842 passes the domain of `x` to the solver for `y`. The polynomial
solver `_solve_as_poly` correctly applies the restriction it was given
(lines 1094–1098).

```python
        if isinstance(result, FiniteSet) and domain != S.Complexes:
            # Avoid adding gratuitous intersections with S.Complexes. Actual
            # conditions should be handled elsewhere.
            result = result.intersection(domain)
        return result
```

In every failure, the intersection leaves the singleton `{0}`. This passes
the `FiniteSet` test, so the union returns immediately after solving only
`g(x) = 0` in the original domain. The other equation never reaches inversion.

## Experiments

I ran the unchanged `repro.py` against clean master with `sys.settrace`,
recording `result` around line 1097, `sol_cov` at line 843 and the recursive
calls. The two integer checks solve the same equation independently.

| Check | Domain of x | Roots before intersection | After | Missing x |
| --- | --- | --- | --- | --- |
| sine on closed interval | `[0, 2*pi]` | `{-1, 0}` | `{0}` | `3*pi/2` |
| cosine on closed interval | `[0, 2*pi]` | `{-1, 0}` | `{0}` | `pi` |
| integer sine contains 12*n + 1 | integers | `{0, 1/2}` | `{0}` | `12*n + 1` |
| integer sine contains 12*n + 5 | integers | `{0, 1/2}` | `{0}` | `12*n + 5` |
| hyperbolic sine up to 1.5 | `[0, 3/2]` | `{0, 2}` | `{0}` | `asinh(2)` |

For a controlled rerun I wrapped the module's `solveset` in memory. Only
when called from line 842 with a result of `{0}`, the wrapper restored
the one discarded polynomial root shown above. I left the domain, recursive
calls and membership tests unchanged. All 12 checks passed. In particular,
the same integer inverter and `contains` calls recovered both residue classes.

The trace also explains why opening the sine interval gives the right
answer. Both `-1` and `0` drop out, leaving `EmptySet`, which fails the
`isinstance(sol_cov, FiniteSet)` test. Line 850 then calls `_solve_trig1`
on the original equation and returns `{pi, 3*pi/2}`. The complex-shift
control takes the same route after the real domain excludes `3*I/4`.
In contrast, widening the hyperbolic interval to `[0, 2]` lets both
polynomial roots survive and both inversions run.

I also ran the four distinct failing equations on the parent `7dd0b234ef96`
and on `c77d8b865006`, which added the quoted substitution branch. The parent
found every expected root, expressing `asinh(2)` as `log(2 + sqrt(5))`.
The latter commit lost all the roots in the table. Its sine and cosine
outputs also extended beyond the interval, a separate historical difference
I did not investigate. I did not test symbolic parameters, arbitrary domains
or the full solver suite.

## Related issues

I found no other issue demonstrating this cause. I searched issue bodies
and comments in both tracker copies for solver names, trigonometric and
hyperbolic calls, powers, intervals and integer domains. I also checked
references to `_solve_trig`, `sol_cov` and #31699. The direct match #31701
is a pull request about this issue.

I traced these nearby examples on master to distinguish their execution paths.

* **#9824** and the same sine quadratic in **#12340** concern
  `sin(x)**2 - 2*sin(x) + 1`. Over the reals the sine and cosine
  quadratics in #9824 both retained their sole auxiliary root `1`.
  #12340 uses the unrestricted complex domain.
* **#10671** (`sin(x)`), **#12527** (`1/tan(x)`), **#16870**
  (`sin(pi*x/180) - 1/2`), **#20798** (`cos(2*x) - 0.5`) and **#25768**
  (`sin(x) = 0.5`) each had a single occurrence. All took direct inversion.
  For #20798 both floating-point and exact halves yielded four roots.
* **#17579** and **#29674** use `sin(log(x))` and `sin(exp(x))`.
  Neither solve entered `_solve_trig` because the arguments are nonlinear.
* **#30401** uses `sin(4*x) + sin(3*x)`. **#30386** concerns the stationary
  points of `cos(x)*cos(4*x)`. Solving the first expression and the derivative
  of the second gave `count == 0` for distinct function applications.
  Both reached `_solve_trig2` without running line 842.
* **#27573** and **#31286, I3** concern `sin(x) > 0`, and **#19997**
  concerns `sin(x) < cos(x)`. Their inequality calculations searched one
  period. The traced trigonometric calls had counts of one or zero.

I also ruled out **#17334** by inspection. Its repeated hyperbolic example
calls `_solve_as_poly` directly over the complexes. **#26076** and **#28486**
discuss a derivative containing both `tan(x)` and `tan(3*x)`, which fails
the identical-expression test. I did not rerun those examples, reconstruct
historical versions of the related reports, search discussions or external
links, or exhaustively test indirect callers of `solveset`.
