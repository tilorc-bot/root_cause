# Parameter derivatives of formal power series

On SymPy master `3de2294ddc`, `FormalPowerSeries._eval_derivative` differentiates the stored function and separate terms in the requested variable, but treats the remaining series as powers of that variable. This gives 11 wrong results. Five more checks fail earlier because the method assumes that any coefficient formula containing the differentiation variable has the structure of a `Piecewise`.

I ran all 27 checks against the clean tree and repeated them with `sys.settrace` on `FormalPowerSeries._eval_derivative`. I recorded the differentiation symbol, the exponent, both sequences, the separate terms and the line of each exception. All line numbers below refer to `sympy/series/formal.py` unless otherwise indicated.

## Why the derivative keeps the parameter

In `FormalPowerSeries._eval_derivative` (1143–1150, 1160–1164), the argument named `x` is the requested differentiation symbol. For `diff(f, a)` it is `a`, while `self.x` is still `x`.

```python
def _eval_derivative(self, x):
    f = self.function.diff(x)
    ind = self.ind.diff(x)

    pow_xk = self._get_pow_x(self.xk.formula)
    ak = self.ak
    k = ak.variables[0]
    if ak.formula.has(x):
        ...
    else:
        ak = sequence((ak.formula * pow_xk).subs(k, k + 1),
                      (k, ak.start - 1, ak.stop))

    return self.func(f, self.x, self.x0, self.dir, (ak, self.xk, ind))
```

`_get_pow_x` (1052–1057) extracts the exponent relative to the **expansion** variable.

```python
xterm, pow_x = term.as_independent(self.x)[1].as_base_exp()
if not xterm.has(self.x):
    return S.Zero
return pow_x
```

Write the sequence part as terms `A(k) X(k)`, with `A = ak` and `X = xk`. For exponent `k`, the else branch turns input term `j` into `j A(j) X(j-1)`. It never differentiates `X(j)` in the requested symbol. For instance, `a*x` contributes `a` at index zero even when the requested derivative is in `a`, for which its derivative is `x` at index one.

For `f = fps(a*exp(x), x)`, I found `A(k) = 1/k!` for integer `k >= 1`, `X(k) = a*x**k`, and `ind = a`. The trace showed that `ak.formula.has(a)` was false. I compared `f.diff(a)` and `f.diff(x)` directly. The two results had identical sequences. In both, `ak.start` moved from 1 to 0 and the first four coefficients in `ak` were `1, 1, 1/2, 1/6`. The separate term was `1` for differentiation in `a` and `0` for differentiation in `x`.

The result is already wrong before truncation. `FormalPowerSeries._eval_term` (1109–1131) combines the sequences and adds the applicable terms from `ind`.

```python
pt_xk = self.xk.coeff(pt)
pt_ak = self.ak.coeff(pt).simplify()  # Simplify the coefficients
# ... after the IndexError handler, on success ...
term = (pt_ak * pt_xk)
# ... after selecting the terms of self.ind at this index ...
term += ind
```

Thus at zero the new sequence contributes `1*a` in addition to the correctly differentiated constant `1`. At positive indices it contributes `a*x**k/k!` instead of `x**k/k!`. The stored `.function` is independently correct. This accounts for the **scaled exponential** checks for derivative truncation, independence of `a`, terms 0–3 and the method with parameter `y`. Differentiation in `x` passed. Differentiation in an absent symbol gave zero without entering `_eval_derivative`.

The same trace explained the other four wrong results.

* **Scaled exponential, both second derivative checks.** For `s = fps(y*exp(x), x)`, `s.diff(y, 2)` entered the method twice. The second call shifted the start from 0 to −1, retained `y*x**k` and again gave `1, 1, 1/2, 1/6` at indices 0–3. Both `.function` and `ind` were zero, yet the returned series still gave `y + x*y + x**2*y/2 + x**3*y/6`.
* **Scaled cosine, parameter derivative.** I observed the same new coefficients `0, -1, 0, 1/6` for differentiation in either `a` or `x`. With `ind = 1` the parameter derivative gave `1 - a*x + a*x**3/6`. The shift changes even powers into odd ones, as appropriate for the passing derivative in `x`.
* **Variable exponent, log factor or unevaluated.** For `fps(x**y*exp(x), x)` the exponent was `k+y`. The shifted sequence contributed `(k+1+y)*x**(k+y)/(k+1)!` starting at zero. Only the separate `x**y` acquired `log(x)` in the series. Direct differentiation of `x**(k+y)/k!` in `y` gives `x**(k+y)*log(x)/k!` at the same index.

## Why five cases raise TypeError

The other branch of `_eval_derivative` (1150–1159) uses a symbol occurrence test to select a loop over expression-condition pairs.

```python
if ak.formula.has(x):
    form = []
    for e, c in ak.formula.args:
        temp = S.Zero
        for t in Add.make_args(e):
            pow_x = self._get_pow_x(t)
            temp += t * (pow_xk + pow_x)
        form.append((temp, c))
    form = Piecewise(*form)
    ak = sequence(form.subs(k, k + 1), (k, ak.start - 1, ak.stop))
```

All five exceptions occurred at line 1152, on the first argument, before any coefficient arithmetic. The trace gave the following values. Each row identifies one failing check.

| Check | Outer type of `ak.formula` | First argument being unpacked |
|---|---|---|
| Scaled exponential, multiply after construction | `Mul` | `a` (Symbol) |
| Polynomial, derivative of `y*x**2` | `Coeff` | `x**2*y` (Mul) |
| Additive parameter, derivative of `y + exp(x)` | `Add` | `Coeff(y, x, k)` |
| Scalar product, derivative of `s*y` | `Mul` | `y` (Symbol) |
| Mixed sum, parameter derivative | `Add` | `y` times the cosine coefficient formula (Mul) |

For the polynomial, `_compute_fps` (819) constructs `ak = sequence(Coeff(f, x, k), (k, 1, oo))`. For a symbolic factor in the exponential input it instead uses `xk_formula = powsimp(x**k * symb)` (877). Multiplication after construction uses `ak = self.ak.coeff_mul(other)` in `FormalPowerSeries.__mul__` (1484). These representations explain how the same function reaches different branches.

I compared `f` with `g = fps(exp(x))*a`. Their stored functions and terms 0–5 agreed. Differentiating those terms directly gave the first six exponential terms. Differentiating the series gave the wrong coefficients for `f` and an exception for `g`. For all five exception cases I also differentiated the original `.polynomial(3)` in the parameter. All five gave the expected expressions through degree two.

To isolate the unpacking assumption, I rebuilt `g` with only its coefficient formula rewritten by `piecewise_fold(g.ak.formula)`, keeping the sequence bounds and other fields. This moved the factor `a` inside the branches. Terms 0–5 still agreed with `g`. Now the loop could unpack the pairs and the derivative gave the same erroneous `1 + a + a*x + a*x**2/2 + a*x**3/6` as for `f`, through degree three. The loop itself also applies the index shift.

## Related issues

**#31282 P7, derivative examples only — shared cause.** I ran the following cases and compared the sequence contribution from each input index `j = 1, 2, 3` with both `j A(j) X(j-1)` and the direct derivative of `A(j) X(j)`. In every case, including #31767, the returned contribution matched the shifted expression. The table shows the first index.

| Series and differentiation variable | `X(k)` | Input term at 1 | Returned contribution at 0 | Direct derivative |
|---|---|---|---|---|
| `fps(a*exp(x), x)`, in `a` | `a*x**k` | `a*x` | `a` | `x` |
| `fps(exp(2*x), x, dir=-1)`, in `x` | `(-x)**k` | `2*x` | `-2` | `2` |
| `fps(1/(1+x), x, oo)`, in `x` | `(1/x)**k` | `1/x` | `1` | `-1/x**2` |
| `fps(1/(1+x), x, -oo)`, in `x` | `(-1/x)**k` | `1/x` | `-1` | `-1/x**2` |

In each run `pow_xk` was `k` and the test at line 1150 was false. Lines 1161–1164 implicitly use `dX(j)/dz = j X(j-1)` for the requested symbol `z`. This loses the derivative of the prefactor here and the chain rule factor for the reversed or reciprocal variable in P7. Changing only `dir` to 1 for the exponential restored the correct `2 + 4*x + 4*x**2` through degree two. I ruled out a duplicate because P7 differentiates in the expansion variable itself. Its transformed powers would still expose the faulty shift even if parameter derivatives worked correctly.

### Other candidates

I monitored calls to `FormalPowerSeries._eval_derivative` while running the following examples. None entered it.

* **#31282 P7, integrals.** The reversed exponential gave `1/2 + x - x**2 + O(x**3)` from the separate `integrate` method (1166–1209).
* **#31282 P4 and P6.** Both ways of adding `b*exp(x)` and `sin(x)` in P4 already lost the cubic term. P6 left `exp(b*x)` in the terms of `fps(exp(b*x)*sin(x), x)`. These are construction or addition errors. In **#31275 V210**, I expanded `x**(n-2)*sin(x) + x**n*exp(x)` with `fps` and then set `n=3`. The quartic coefficient was already 1. Substituting first and using `series` gave `5/6`.
* **#29027.** The product of the series for `a*exp(x)` and `b*exp(x)` lost `b` in `.product(...).polynomial(5)`. That operation combines two series by convolution. The scalar multiplication here gives the correct series before differentiation.
* **#31259** gave constant 2 for the inverse of `2+x` in the reciprocal calculation. **#24196** gave both `x` and `-1` in the expansion of `log(x)` about 1, together forming the correct linear term.

I also screened reports by their text. **#31282 P1** concerns extracting polynomial coefficients before differentiation and **P9** concerns assigning degrees during term evaluation. The failures here are visible in the returned sequences or occur before term evaluation. **#12310** and **#26039** concern failure to construct a series for polynomial or power inputs. **#26626** concerns the form of parity conditions, and **#26824** asks how to construct a series from a known expansion. **#9885** concerns integration dispatch. The matching unpacking errors in **#18634** and **#22654** have tracebacks in `piecewise_simplify` and a random domain's `as_boolean`, respectively.

### Scope and limits

I searched titles, bodies and comments of issues in both local trackers for `fps`, formal power series, `formal.py`, coefficient and power sequence attributes, derivative calls near truncation or polynomial extraction, and the unpacking errors. I excluded pull requests and discussions. I did not inspect external links or images, run every textual match or test older releases. I checked finite sets of terms on master. I did not examine convergence, arbitrary custom sequences or parameter-dependent expansion points.
