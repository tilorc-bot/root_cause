# Why the order of the constraints changes the answer

`solve` processes its input list from left to right and returns as soon as a relation survives preprocessing. If it visits the dense matrix `Ne` first, it erases the distinction between equality and inequality. If it visits `x >= 0` first, a scalar inequality solver reads the untouched matrix's entries as polynomial coefficients.

I used `sys.settrace` to inspect locals on clean master `3de2294ddc` and replayed intermediate calls directly. Here `x` is real, `v = Matrix([x, -x])`, `z = zeros(2, 1)` and `c = Ne(v, z)`. Both operands of `c` are already `ImmutableDenseMatrix` objects. The matrices differ if at least one entry differs, which here means exactly `x != 0`.

## Standalone and matrix first

In `sympy/solvers/solvers.py`, `solve` lines 946–949, 970–981 and 993–1002 contain the following steps, with intervening lines omitted.

```python
for i, fi in enumerate(f):
    if isinstance(fi, (Eq, Ne)):
        if 'ImmutableDenseMatrix' in [type(a).__name__ for a in fi.args]:
            fi = fi.lhs - fi.rhs
        # ...
        f[i] = fi
    # ...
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

**Both failing Standalone checks** (`matrix Ne` and `1 by 1 matrix Ne`) solve for simultaneous zeros. For both `solve(c, x)` and the passing control `solve(Eq(v, z), x)`, the trace showed the same matrix at line 970 and `[0, x, -x]` after expansion. The numeric zero is discarded at lines 1092–1095 (`if fi.is_zero: continue`). At line 1199, `_solve_system(f, symbols, **flags)` receives `[x, -x]`, or just `[x]` for the one-entry column. The answer `{x: 0}` satisfies equality and makes `c.subs({x: 0})` false.

**Both Matrix first checks** also lose `Ne`, but a second error determines why the result is `False`. At line 981, the next iteration sends `[0, x >= 0, x, -x]` or `[0, x >= 0, x]` to `reduce_inequalities` before the zero can be discarded. Its prefilter in `sympy/solvers/inequalities.py` lines 1054–1059 reads

```python
if not isinstance(i, Relational) and i not in (True, False):
    i = Eq(i, 0)
if i == True:
    continue
elif i == False:
    return S.false
```

At line 1059, `i` was still `S.Zero`. Python's `bool` subclasses `int`, so `Integer.__eq__` in `sympy/core/numbers.py` lines 2080–2081 takes this branch

```python
if isinstance(other, int):
    return (self.p == other)
```

Thus `S.Zero in (True, False)` and `S.Zero == False` both give `True`. The reducer skips `Eq(i, 0)` and stops before examining the other constraints. I got `False` even for `reduce_inequalities([0, x >= 0], x)`. Removing only the placeholder from the traced two-entry system gave `reduce_inequalities([x >= 0, x, -x], x) == Eq(x, 0)`. This isolates the false result from the earlier loss of `Ne`.

## Scalar first

The three failing Scalar first checks, `x >= 0 then matrix Ne`, `result at one` and `second entry -2*x`, all arise after line 981 passes `[x >= 0, c]` through unchanged. Calling `reduce_inequalities` directly on either order gave the same `(0 <= x) & Ne(x*(x - 1), 0)`. Even `reduce_inequalities(c, x)` alone gave `Ne(x*(x - 1), 0)`.

In `sympy/solvers/inequalities.py`, `_reduce_inequalities` tests `if expr.is_polynomial(gen):` (999). For the matrix difference this returned `None`. The absolute-value case also did not apply, so line 1008 ran `other.append(_solve_inequality(inequality, gen))`. In `_solve_inequality` (888–895)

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

The matrix is iterable. In `sympy/polys/polytools.py`, `Poly.__new__` (187–191) interprets it as a coefficient sequence.

```python
elif iterable(rep, exclude=str):
    if isinstance(rep, dict):
        return cls._from_dict(rep, opt)
    else:
        return cls._from_list(list(rep), opt)
```

I traced the argument to `_from_list` and compared `Poly(d, x)` with `Poly(list(d), x)` for each matrix difference `d`. Both constructions produced the same scalar expressions.

| Coefficients | `p.degree()` | `p.as_expr()` | Direct `_solve_inequality` result |
|---|---:|---|---|
| `[x, -x]` | 1 | `x**2 - x` | `Ne(x*(x - 1), 0)` |
| `[x, -2*x]` | 1 | `x**2 - 2*x` | `Ne(x*(x - 2), 0)` |
| `[x]` | 0 | `x` | `Ne(x, 0)` |

The coefficients themselves contain `x` in the domain `ZZ[x]`. Two coefficients give formal degree one, so the degree check passes. Lines 921, 930 and 942 use `e = p.as_expr()`, `ef = factor_terms(e)` and `rv = ie.reversed.func(e, rhs)`. Once expressed with the same `x` in the coefficients and generator, the polynomial has an extra root at 1 or 2. At 1 the original `c` is true and the first result is false. The one-entry control happens to work through the degree-zero branch.

I did not test sparse matrices, symbolic dimensions, multiple unknowns or non-real domains for this report.

## Related issues

I searched open and closed SymPy issue titles, bodies and comments for combinations of matrix and vector terms with `solve`, `Ne`, `Eq` and inequality reduction, for zero versus Boolean comparisons, and for matrix iteration, `as_poly`, `Poly` and coefficient-list conversion. I found four issues sharing part of the failure and no duplicate. For the older runs I used local git snapshots with Python 3.13 compatibility aliases for removed APIs in `collections`, `distutils.version`, `inspect` and `fractions`.

* **#10567** reports a scalar antiderivative for a column vector. On `313b89b696`, before that issue's merge, I traced `Integral(Matrix([a*t, b, c]), t).doit()` through `Poly.__new__` to `_from_list([a*t, b, c], ...)`. It gave `a*t**4/3 + b*t**2/2 + c*t`. On master it returns the entrywise integral. The historical integration path shares the matrix-to-coefficients conversion with the scalar-first case.
* **#17988**, comment 560483111, identifies a second problem behind the reported multiplication error. On SymPy 1.4, with `p = poly(x - 1)` and `M = Matrix([[poly(x + 1), poly(x + 1)]])`, `p*M` failed earlier on `is_Poly`. With `p*sympify(M)` I traced both entries into `_from_list` and got a scalar `Poly`. Only that conversion is shared. On master both original multiplication orders gave matrices.
* **#18445**, comment 584401323, gives a direct constructor example. On master I traced `Poly(Matrix([[1, 2]]), x)` and its immutable equivalent to line 191 with coefficients `[1, 2]`. Both yielded `Poly(x + 2, x, domain='ZZ')`. This is the same conversion in isolation, independent of solving.
* **#26519** reports `S(0) == False`. I traced both that expression and the matrix-first reducer's comparisons at 1054 and 1058 to `Integer.__eq__` line 2081 with `other=False` and return value `True`. This shares the zero/Boolean comparison only. The issue leaves the general equality convention open. The solver's error is using that comparison to classify an equation as a false constraint.

### Other candidates ruled out

* **#23953 and #28462** also return `False` in the prefilter. I traced both `And` examples through line 1055, where `Eq(i, 0)` produced `S.false`. The numeric placeholder here skips that line.
* **#19048 and #20796** involve `Float(0)` and SymPy's `S.false`. On master both `S(0.0) == S.false` and `S(0) == S.false` were false. **#11659, #14632 and #16138** supply actual Boolean true values. Their examples now give `{x: y}`, `{x: -y}` and `[{x: 0}]` respectively, without entering the reducer.
* **#10203** uses scalar `Ne(0, x-y)`, which reduced to `Ne(x, y)` for real symbols. **#10408** requests two unknowns and raised the one-symbol `ValueError` before reduction. **#31286 I2** concerns the real domain of scalar roots and logs.
* **#3870** concerns matrix equality, for which the entry equations are appropriate. Its `Eq(A*B, C)` example gave the four expected values. **#8832** failed while constructing `x < A`. **#11124, #15050, #19034 and #28523** concern solving for matrix symbols. **#18165** concerns a nonlinear matrix power. None reports a lost `Ne` or a matrix sent to the inequality reducer as coefficients.
* **#18692 and #29689** concern vector objects. For #29689 I reproduced the vector `TypeError` with `(a-2*b)*N.i`, while equality of the corresponding dense columns gave `{a: 2*b}`.
* **#18555** substitutes a matrix for a polynomial generator. I observed no list conversion there. **#5583** explicitly supplies a coefficient list. **#23673** flattens a matrix inside `posify`, outside the polynomial constructor.

I did not search mpmath, pull requests or discussions, follow external links, or replay every historical version of the rejected candidates. The searches may miss examples expressed only through aliases or images.
