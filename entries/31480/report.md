# SymPy #31480 — LLL accepts a single zero row

All four failures share one cause in `_ddm_lll` in
`sympy/polys/matrices/lll.py`. The routine computes the zero row's squared
Gram–Schmidt norm correctly. It detects dependence only when a division
raises `ZeroDivisionError`. With one row, neither division runs, so the
routine returns a rank-zero matrix as a one-row basis. This violates the
`DMRankError` contract in `DomainMatrix.lll` for linearly dependent rows.

## Where the zero norm goes

At commit `3de2294ddce7`, lines 47–57 of `_ddm_lll` compute projections
onto earlier rows and then the current squared norm.

```python
    for i in range(m):
        y_star[i] = [QQ.convert_from(z, ZZ) for z in y[i]]
        for j in range(i):
            row_dot = dot_rows(y, y_star, (i, j))
            try:
                mu[i][j] = row_dot / g_star[j]
            except ZeroDivisionError:
                raise DMRankError(linear_dependent_error)
            y_star[i] = [y_star[i][z] - mu[i][j] * y_star[j][z] for z in range(n)]
        g_star[i] = dot_rows(y_star, y_star, (i, i))
    while k < m:
```

The only row has `i = 0`, so `range(i)` is empty. Line 56 assigns
`g_star[0] = 0` for an all-zero row of any positive width. No later row
uses that norm as a divisor. Since line 18 initializes `k = 1` and
`m = 1`, the reduction loop also skips the second rank check, in the
swap branch at lines 66–71.

```python
            nu = mu[k][k - 1]
            alpha = g_star[k] + nu ** 2 * g_star[k - 1]
            try:
                beta = g_star[k - 1] / alpha
            except ZeroDivisionError:
                raise DMRankError(linear_dependent_error)
```

Both final assertions quantify over pairs of rows. With no such pairs,
both pass vacuously (lines 84–86).

```python
    assert all(lovasz_condition(i) for i in range(1, m))
    assert all(mu_small(i, j) for i in range(m) for j in range(i))
    return y, T
```

Thus `y` is still the input copy from line 19 and `T` is still the
identity when requested (line 24).

## Experimental evidence

I ran the unchanged `repro.py` on clean master with
`SYMPY_GROUND_TYPES=python` and used `sys.settrace` to record the call
stack, line numbers, locals and exceptions in `_ddm_lll`.

* `lll zero 1x1` and `lll zero 1x2` passed through `RepMatrix.lll`,
  `DomainMatrix.lll`, `SDM.lll`, `DDM.lll` and `ddm_lll`.
  `DomainMatrix lll zero 1x1` went directly from `DomainMatrix.lll` to
  `DDM.lll` and `ddm_lll`. All three returned the original zero row.
* `lll_transform zero 1x1` followed the corresponding transform methods
  through `ddm_lll_transform` to the same routine with
  `return_transform=True`. It returned the zero row and `[[1]]`.
* In all four traces, line 57 had `g_star = [0]` and `k = m = 1`.
  Execution proceeded to lines 84–86 without visiting line 52 or 69.
  The nonzero controls `[[1]]` and `[[0, 2]]` took the same path with
  squared norms 1 and 4 respectively. Those rows already form valid bases.

The two-row controls exercised both ways of raising the documented error.

| Rows | Observed in the trace |
| --- | --- |
| `[[0, 0], [0, 1]]` | Line 52 divided 0 by the first norm, 0. Line 54 raised `DMRankError`. |
| `[[1, 0], [0, 0]]` | Line 52 divided 0 by 1. With norms `[1, 0]` and `nu = 0`, line 69 divided 1 by zero and line 71 raised `DMRankError`. |
| `[[1, 2], [2, 4]]` | The projection coefficient was 2. Size reduction brought it to 0, leaving `alpha = 0`. Lines 69–71 raised the same error. |

I also called `_ddm_lll` directly on dense integer matrices at widths
1, 2, 3 and 8. Both a single zero row and a single final unit vector
came back unchanged at every width. At widths 2, 3 and 8, combining those
two rows in either order raised `DMRankError`. This reproduces the
distinction independently of the public wrappers and sparse conversion.
I tested the default delta on Python ground types only. I did not test
FLINT, gmpy, other releases or arbitrary higher-dimensional dependencies.

## Related issues

I found no other issue with evidence of this cause. I searched the local
SymPy and mpmath issue bodies and comments, plus mirrored discussions,
for LLL and its function names, `DMRankError`, `g_star`, lattice reduction,
single or zero rows and rank deficiency. I also searched SymPy's Python
sources for callers of the LLL routines.

* **SymPy #31479** also uses Python ground types. I traced
  `Matrix([[1, 0], [2**60 + 1, 1]]).lll()` on master. Both squared norms
  were 1, size reduction ran and the result was the identity. That report
  concerns rounding a large projection coefficient in a full-rank basis.
* **SymPy #22379** uses LLL to shorten Diophantine solution coefficients.
  I reconstructed the transposed coefficient matrix from its example.
  It had shape 3 by 4 and rank 3. Its reduced rows all gave zero when
  dotted with the equation coefficients `(-118, 989, 918, -512)`.
* **SymPy #22400** discusses a separate LLL prototype for minimal
  polynomials. **#13432** mentions lattice reduction in another system's
  optimization method, and **#15355** mentions LLL in a link while
  reporting a polynomial root problem. **mpmath #1130** uses LLL as an
  independent cross-check for PSLQ. None reports this SymPy LLL failure.
* The rank and zero-row examples in **SymPy #19017**, **#23410** and
  **#31289 (M6)** concern QR decomposition, Hermite normal form and
  `clear_denoms_rowwise`, respectively. Those operations do not call
  `_ddm_lll`.

#31483 and #31741 are pull requests about single-row LLL cases. I excluded
pull requests from the issue list. I did not run the unrelated algorithms,
search external links or inspect unmirrored review comments. The text
search could miss reports that omit the operation and describe the input
in different terms.
