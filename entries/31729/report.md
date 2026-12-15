# Why solving a dense matrix disequality depends on input order

On SymPy `3de2294ddce790c550e4439ec7a61b4a0c094bfd`, let `x` be real and
`c = Ne(Matrix([x, -x]), zeros(2, 1))`. Matrix disequality means at least
one pair of entries differs. Substituting 0 and 1 in `c` gives `False` and
`True` respectively. The two entries vanish together only at 0.

I used `sys.settrace` to record local variables and return values in
`solve`, the inequality routines and `Poly`. The first surviving relational
in the input triggers an immediate return from the preprocessing loop.
That determines which of two interpretations the matrix gets.

| Failing checks | What happens |
| --- | --- |
| `matrix Ne alone`, `standalone solution satisfies matrix Ne`, `1x1 Ne alone` | `solve` turns disequality into simultaneous equations. |
| `matrix Ne first`, `1x1 Ne first` | The same conversion also leaves a numeric zero that short-circuits the inequality reducer. |
| `scalar bound first`, `scalar bound first at one`, `scalar bound before Ne with no common zero`, `reduce_inequalities with matrix Ne` | The reducer interprets the entries as polynomial coefficients. |

## When solve visits the matrix first

In `sympy/solvers/solvers.py`, `solve` (946–949, 970, 974–981, 993–1002,
abridged) processes and dispatches within the same loop.

```python
for i, fi in enumerate(f):
    if isinstance(fi, (Eq, Ne)):
        if 'ImmutableDenseMatrix' in [type(a).__name__ for a in fi.args]:
            fi = fi.lhs - fi.rhs
        # ...
        f[i] = fi
    if fi.is_Relational:
        # ...
        return reduce_inequalities(f, symbols=symbols)
    # ...
    if f[i].is_Matrix:
        # ...
        bare_f = False
        f.extend(list(f[i]))
        f[i] = S.Zero
```

Both operands of `c` were `ImmutableDenseMatrix`. At line 974, `fi` was
already a matrix, with no trace of the comparison operator. I ran both
`solve(c, x)` and `solve(c.negated, x)` (the corresponding equality).
Both produced the same internal list `[0, x, -x]`. The constant filter
in `solve` (1092–1095, `if fi.is_zero: continue`) discarded the zero.
At line 1199, `linear, solution = _solve_system(f, symbols, **flags)`
received `[x, -x]` in both runs. The linear solver returned `{x: 0}`,
the common zero and precisely the point excluded by `c`. With a 1×1
column the system was just `[x]`, with the same result.

### Why adding the bound gives False

For `solve([c, x >= 0], x)`, line 981 instead passed
`[0, x >= 0, x, -x]` to the reducer before the constant filter ran.
The 1×1 case passed `[0, x >= 0, x]`. In
`sympy/solvers/inequalities.py`, `reduce_inequalities` (1053–1059) uses
equality with Python booleans twice.

```python
for i in inequalities:
    if not isinstance(i, Relational) and i not in (True, False):
        i = Eq(i, 0)
    if i == True:
        continue
    elif i == False:
        return S.false
```

For `i = S.Zero`, membership succeeds and the equality with `False`
succeeds. The trace went directly from 1054 to 1056, 1058 and 1059,
without reaching `_reduce_inequalities`. Replaying the list directly
gave `False`. Removing just the leading zero gave `Eq(x, 0)`, exposing
the earlier loss of `Ne`. Conversely, adding `S.Zero` to the working
scalar system `[x >= 0, Ne(x, 0)]` changed `0 < x` to `False` even
without a matrix.

## When the reducer gets the intact relation

With `x >= 0` first, line 981 passed the original pair to
`reduce_inequalities` before `solve` visited `c`. Calling the reducer
directly in **either** order gave the same spurious exclusion of 1.

In `sympy/solvers/inequalities.py`, `_reduce_inequalities` (973, 999–1008)
computes `expr, rel = inequality.lhs - inequality.rhs, inequality.rel_op`.
For the column, `expr.is_polynomial(x)` returned `None`. The trace took
`other.append(_solve_inequality(inequality, gen))` at 1008.
`_solve_inequality` (888–895) assumes the difference can represent a
scalar polynomial.

```python
expr = ie.lhs - ie.rhs
try:
    p = Poly(expr, s)
    if p.degree() == 0:
        rv = ie.func(p.as_expr(), 0)
    elif not linear and p.degree() > 1:
        # handle in except clause
        raise NotImplementedError
```

In `sympy/polys/polytools.py`, `Poly.__new__` (187–191) takes the
`elif iterable(rep, exclude=str):` branch and, for this non-dictionary,
executes `return cls._from_list(list(rep), opt)`. I observed `[x, -x]`
at entry to `_from_list`. Directly constructing `Poly(c.lhs - c.rhs, x)`
gave those same coefficients over `ZZ[x]`. Its formal degree is **one**,
so the degree check above passes. In `_solve_inequality` (921–940),
`e = p.as_expr()` combines the coefficient symbol and the generator into
`x**2 - x`. After factoring, `rv = ie.func(e, rhs)` returned
`Ne(x*(x - 1), 0)`. Intersecting with the bound preserves that extra hole.

I varied the column and compared `p.as_expr()` with the bound-first
solution. For each extra excluded point below, direct substitution made
the matrix disequality true and the returned set excluded the point.

| Entries | Scalar expression | Extra excluded positive point |
| --- | --- | --- |
| `[x, -x]` | `x**2 - x` | 1 |
| `[x, -2*x]` | `x**2 - 2*x` | 2 |
| `[-2*x, x]` | `x - 2*x**2` | 1/2 |
| `[x, x - 1]` | `x**2 + x - 1` | `(sqrt(5) - 1)/2` |
| `[x]` | `x` | None |
| `[x, 0]` | `x**2` | None |

Swapping two rows moves the extra root despite leaving the common zeros
unchanged. The last two controls pass because their scalar expressions
vanish exactly when the column does. The entries `x` and `x - 1` never
vanish together, so that example admits all nonnegative reals.

## Related issues

I searched SymPy issue titles, bodies and comments for matrix terms with
`Ne`, `Unequality`, `solve` and the inequality routines, order dependence,
explicit zeros in systems, `Poly` list and matrix inputs, and comparisons
between integers and booleans. I found one shared mechanism and no
duplicate of the whole report.

**#26519 shares the zero comparison in the two matrix-first systems.**
I reproduced `S(0) == False` giving `True`, while `S(0) == S.false` gave
`False`. The trace showed the same method returning `True` for the same
operands at both 1054 and 1058 above. In `sympy/core/numbers.py`,
`Integer.__eq__` (2079–2081) accepts the Python boolean because
`bool` subclasses `int`.

```python
def __eq__(self, other: object) -> bool:
    if isinstance(other, int):
        return (self.p == other)
```

In a separate process I temporarily forced only the comparison of
`self is S.Zero` with `other is False` to return false, delegating all
others to the original method. Both matrix-first systems changed from
`False` to `Eq(x, 0)`. Standalone and bound-first answers stayed
unchanged. This establishes the limited overlap regardless of the
general equality convention discussed in #26519.

I excluded the following candidates.

- **#23953 and #28462** also return `False` in the prefilter. I ran both
  examples. Each `And` fails membership in `(True, False)` and becomes
  false via `Eq(i, 0)`, the line skipped for the numeric zero.
- **#20796 and #26817** concern floating zero compared with a SymPy
  boolean or a numeric zero. Both directions in #20796 gave false here.
  **#20143** quotes the zero comparison in a code comment but reports
  an attribute error on a metaclass. **#4918** concerns conversion by
  `_sympify`, which returned Boolean atoms for me.
- **#13348 and #13349** concern explicit Boolean operands of scalar
  `Eq`. I got `False` for `Eq(True, 1)` and `True` for
  `solve(Eq(x, True))`. **#10408** uses two scalar unknowns and hit
  the one-symbol restriction. **#11662** uses a scalar cubic with a
  bound and returned a real root for the negative interval here.
- **#7379, #11124, #15050 and #28523** concern solving equations in
  matrix symbols. **#27854** hangs iterating a symbolic shape.
  **#8832** compares a scalar with a matrix symbol and raised
  `TypeError` on constructing `x < A` here. None passes an explicit
  matrix disequality through these branches.
- **#18555** substitutes a matrix for a polynomial generator.
  **#5583** supplies an intentional coefficient list and reports number
  coercion failure. **#31286 (I2)** and **#22186** concern scalar
  disequalities at non-real or undefined values. The columns here have
  finite, real entries everywhere on the real line.

I did not search mpmath, discussions or external links, or run every
textual match. For #31729 I tested this checkout with one real unknown
and explicit dense columns. I did not test these matrix disequalities on
older releases, with sparse matrices, symbolic shapes or multiple unknowns.
