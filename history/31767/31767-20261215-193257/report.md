# Parameter derivatives of formal power series

At `3de2294ddce7`, `FormalPowerSeries._eval_derivative` differentiates the stored function and the separate initial terms with respect to the requested symbol. For the infinite tail it applies a power rule in the expansion variable. The two branches of that calculation account for all 15 failures. Ten checks get incorrect terms and five raise an exception before a derivative is returned.

## Where the calculations diverge

All line numbers refer to `sympy/series/formal.py`. Write the series as
`ind + sum(A(k)*X(k), k >= ak.start)`, where `A` is the coefficient sequence `ak` and `X` the power sequence `xk` (see `infinite`, lines 1043–1050). A parameter can occur in either sequence. In `_eval_derivative` the argument named `x` is the requested differentiation symbol, called `s` below. The expansion variable is `self.x`.

For the parameters here, the derivative of the term at index `k` is
`diff(A(k), s)*X(k) + A(k)*diff(X(k), s)`. The index stays fixed. In lines 1143–1152 the only use of the requested symbol in the tail calculation is the test for its presence in `ak.formula`.

```python
    def _eval_derivative(self, x):
        f = self.function.diff(x)
        ind = self.ind.diff(x)

        pow_xk = self._get_pow_x(self.xk.formula)
        ak = self.ak
        k = ak.variables[0]
        if ak.formula.has(x):
            form = []
            for e, c in ak.formula.args:
```

The exponent comes from `_get_pow_x` (line 1054), which examines the expansion variable regardless of `s`.

```python
        xterm, pow_x = term.as_independent(self.x)[1].as_base_exp()
```

The end of `_eval_derivative` (lines 1158–1164) shows the index shift and reuse of the original power sequence.

```python
            form = Piecewise(*form)
            ak = sequence(form.subs(k, k + 1), (k, ak.start - 1, ak.stop))
        else:
            ak = sequence((ak.formula * pow_xk).subs(k, k + 1),
                          (k, ak.start - 1, ak.stop))

        return self.func(f, self.x, self.x0, self.dir, (ak, self.xk, ind))
```

I used `sys.settrace` on this method in the clean checkout to record the requested symbol, `pow_xk`, the condition at line 1150, the returned sequences and the line of any exception. I also compared the first four input terms differentiated individually with the terms of the returned series.

## Wrong terms when A is independent of s

The false branch acts as if `diff(X(j), s) = p(j)*X(j-1)`, where `p(j)` is the extracted exponent. This identity holds for `X(j) = a*x**j` when differentiating in `x`. For differentiation in `a`, the left side is `x**j` and the right side is `j*a*x**(j-1)`.

* **`parameter derivative truncation`, `parameter derivative term 0` through `3`, `method derivative in y`.** For `F = fps(a*exp(x), x)`, I observed `ind = a`, `X(k) = a*x**k` and `A(k) = 1/k!` on integers starting at 1. Both `F.diff(a)` and `F.diff(x)` took the false branch with exponent `k`. Both returned the same tail starting at 0, with coefficient `(k+1)/(k+1)! = 1/k!` and the original `X`. Only the function and `ind` differed. For `a`, the new `ind` is 1. In `_eval_term`, lines 1116 and 1129, `term = (pt_ak * pt_xk)` and then `term += ind` give `a + 1` at index 0. The next terms are `a*x, a*x**2/2, a*x**3/6`. Differentiating `F[:4]` individually gave `1, x, x**2/2, x**3/6`. The discrepancy is visible before truncation. With an absent symbol, `F.diff(y)` returned zero without entering this method.
* **`second derivative in y`, `second derivative through cubic`.** For `fps(y*exp(x), x).diff(y, 2)` I saw two calls with starts changing from 1 to 0 to −1. The second returned zero for both `function` and `ind`, but retained `y*x**k` with coefficient `(k+1)*(k+2)/(k+2)!`. Its terms at indices 0 through 3 reproduce the original series.
* **`sine parameter derivative`.** For `fps(a*sin(x), x)`, `ind` changed from `a*x` to `x`, and the tail start fell from 2 to 1. The cubic term became `-a*x**2/2` in place of the parameter derivative `-x**3/6`.
* **`parameter in exponent residual`.** For `fps(x**y*exp(x), x)`, the exponent was `k+y`. The returned tail starts at 0 with `(k+1+y)*x**(k+y)/(k+1)!`. Direct differentiation gives `x**(k+y)*log(x)/k!` at each original index. Only `ind` supplied a logarithm. I verified that subtracting this `ind` and the first three returned sequence products from `polynomial(3)` gives zero. The error is already in the tail.

## Exceptions when A contains s

Line 1150 tests symbol occurrence. Line 1152 then assumes each top-level argument is an expression–condition pair as in a `Piecewise`. The trace showed the following first arguments. Each raised `TypeError` on unpacking at line 1152, even though lines 1144–1145 had succeeded.

| Check | Outer form of `ak.formula` | First argument |
| --- | --- | --- |
| `polynomial parameter` | `Coeff(y*x**2, x, k)` | `y*x**2` (Mul) |
| `additive parameter` | Add | `Coeff(y, x, k)` |
| `product with y` | Mul | `y` (Symbol) |
| `mixed series derivative` | Add | a Mul containing `y` and a Piecewise |
| `multiply after constructing series` | Mul | `a` (Symbol) |

I varied only the order of construction. The first four terms of `fps(a*exp(x), x)` and `fps(exp(x), x)*a` agreed. The former puts the factor in `X` via `xk_formula = powsimp(x**k * symb)` (`_compute_fps`, line 877). The latter puts it in `A` via `ak = self.ak.coeff_mul(other)` (`__mul__`, line 1484), switching the wrong result to an exception. Similarly, `fps(y + exp(x), x)` contains a symbolic `Coeff` even though the contribution of `y` vanishes at every positive integer index. Adding `y` after constructing `fps(exp(x), x)` leaves it only in `ind` and the function. That derivative took the false branch and began `2, x, x**2/2` instead of giving 1. No failing call reached a derivative of `Coeff` itself.

## Related issues

**#31282, P7, derivative examples only.** I traced `fps(1/(1+x), x, oo).diff(x)` and `fps(exp(2*x), x, dir=-1).diff(x)`. Both reached lines 1161–1164 with exponent `k` and unchanged `xk`. For each, and for the main example here, I checked at indices 0 through 3 that the returned sequence product was exactly `(k+1)*A(k+1)*X(k)`. The same false identity for the derivative of a power explains all three outputs.

| Input power `X(2)` | Symbol | Actual derivative | Assumed `2*X(1)` |
| --- | --- | --- | --- |
| `a*x**2` | `a` | `x**2` | `2*a*x` |
| `(1/x)**2` | `x` | `-2/x**3` | `2/x` |
| `(-x)**2` | `x` | `2*x` | `-2*x` |

P7 differentiates in the expansion variable, but the transformed bases invalidate the same shortcut. I got `1 - 2/x + ...` at infinity and `-2 - 4*x + ...` for the reverse direction. With the ordinary direction the exponential gave `2 + 4*x + ...`. P7's integrals use a separate method. Neither derivative example involves the unpacking failure.

I searched issue text and comments in both tracker copies for `fps`, formal power series, class and module names, coefficient and power formula references, #31767 and the unpacking errors. I rejected these candidates.

* **#31282 P4 and #31275 V210** combine different power sequences during addition. **#31282 P6** leaves a factor such as `exp(b*x)` unexpanded during construction. **P9** assigns degrees during term retrieval. I profiled both P4 addition examples, the V210 symbolic sum, the P6 sine product and P9's `fps(cos(x)+log(x), x)[:2]`. Each exhibited the reported problem with zero calls to `FormalPowerSeries._eval_derivative`.
* **#29027** loses a factor during a series product. **#31259** uses the original constant during inversion. I got `a + 2*a*x + 2*a*x**2` for the product of the two scaled exponentials through degree two and `2 - x/4 + O(x**2)` for the inverse of `2+x`. Neither entered the derivative method.
* **#26626** concerns the form of parity conditions in generated coefficients. **#12310** and **#26039** concern whether construction returns a series. **#24196** concerns the displayed expansion of `log(x)` at 1. None reports a parameter derivative.
* **#29503** concerns FFT selection during convolution. **#17889** discusses extracting polynomial coefficients. Neither exercises the series derivative.
* **#18634** and **#22654** contain matching unpacking errors. Their tracebacks point to separate loops in `piecewise_simplify` and `FiniteDomain.as_boolean` respectively.

I checked the supplied master only. I did not run the full test suite, test arbitrary coefficient formulas or survey other expansion points beyond the comparisons above. The search did not cover discussions, external links, image-only examples or reports without matching text. I did not run every example in the multi-part reports.
