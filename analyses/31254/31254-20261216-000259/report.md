`_solve_logarithm` treats a forced combination of principal logarithms as an equivalent equation, losing multiples of `2*pi*I` and points where the logs are undefined. The shifted sum also exposes unchecked inversion of a single log. The scaled argument fails earlier, when expansion erases a singularity.

I ran the 21 checks on SymPy `3de2294ddce7` and reproduced eight wrong results. I used Python's `sys.settrace` to capture the arguments, intermediate expressions and returns in `sympy/solvers/solveset.py`. Line numbers below refer to that file unless otherwise stated.

## Forced combination

For the four failing **Log of a square** checks, both failing **Log sum** checks and `Shifted log sum: target 2*pi*I`, the trace reaches `_solve_logarithm`. The public calls go through `_solveset` and `_transolve` (1370, 2380–2381). The docstring check calls the helper directly. Its entire computation at 2032–2035 is

```python
new_lhs = logcombine(lhs, force=True)
new_f = new_lhs - rhs

return _solveset(new_f, symbol, domain)
```

None of the log arguments is known to be strictly positive. In `sympy/simplify/simplify.py`, `logcombine` accepts them under `force=True` (1074) and moves coefficients into powers before multiplying arguments (1134–1136).

```python
return a.is_positive or force and a.is_nonpositive is not False
```

```python
log1[Mul(*k)] = log(logcombine(Mul(*[
    l.args[0]**Mul(*c) for c, l in log1.pop(k)]),
    force=force), evaluate=False)
```

I compared both left sides with and without forcing. Ordinary `logcombine` and `expand()` left both unchanged.

* **Log of a square** — Tracing the forced rewrite showed `2*log(x)` becoming `log(x**2)`, cancelling the other term exactly. For target zero the inner `_solveset` receives zero and returns the supplied domain (1298–1299). This explains **real solutions**, **negative domain** and **nonnegative domain**. At negative inputs the original residual is `2*pi*I`, and at zero substitution gives `nan`. The positive-domain control passes because every point in that interval is a solution. For `target 2*pi*I` the helper instead passes the nonzero constant `-2*pi*I`. After removing the constant factor, `_solveset` sees `1` and returns `EmptySet` (1300–1301), losing every negative solution.
* **Log sum** — For **real solutions** and `_solve_logarithm docstring example`, the helper gets `log((x-3)*(x+3))` and the recursive call solves `(x-3)*(x+3) = 1`. At `-sqrt(10)` I measured zero for the combined log and `2*pi*I` for the original sum because both arguments are negative. At `sqrt(10)` both expressions give zero. The two-root output printed at 1987–1992 reproduces the helper's error. The identity in the accompanying proof (2021–2027) fails at that negative root.

The public call sets `_check=True` (2583). The final filter in `_solveset` (1420–1424) is

```python
if isinstance(result, FiniteSet):
    # check the result for invalid solutions
    result = FiniteSet(*[s for s in result
              if isinstance(s, RootOf)
              or domain_check(fx, symbol, s)])
```

The interval results bypass it. For both targets of the log sum, `fx` was the symbol-dependent sum alone (1414–1416). The trace showed `domain_check` returning true at both roots. It checks for infinities in subexpressions (669–697), so a finite nonzero residual passes. Calling it directly on the square expression at zero gave false.

## Inverting the shifted sum

`Shifted log sum: target 2*pi*I` involves a second loss of information. Combining the logs changes the value at the valid negative root to zero. No principal log can equal `2*pi*I`. Yet `_invert_real` applies the function's inverse to every target (231–239), with `log.inverse()` returning `exp` (`sympy/functions/elementary/exponential.py`, 721–725).

```python
return _invert_real(f.args[0],
                    imageset(Lambda(n, f.inverse()(n)), g_ys),
                    symbol)
```

I called `invert_real(log(P), target, x)` with `P = (x-3)*(x+3)`. Targets zero and `2*pi*I` both gave `(P, {1})`. Thus the shifted sum regains the negative root and also accepts the positive root, whose original shifted residual is `-2*pi*I`. The control target `pi*I` gave `(P, {-1})`, where exactly one argument is negative and both candidates are valid. In isolation, `solveset(log(x) - 2*pi*I, x, S.Reals)` gave `{1}` without invoking `_solve_logarithm`.

## Expansion before solver dispatch

**Scaled argument: real solutions** takes the early return in the outer `_solveset` at 1285 and 1298–1301.

```python
expanded = f.expand()
```

```python
if expanded.is_zero:
    return domain
elif not expanded.has(symbol):
    return S.EmptySet
```

For `f = log(x) - log(2*x) + log(2)`, `log._eval_expand_log` extracts the positive factor 2 (`sympy/functions/elementary/exponential.py`, 891–907). I obtained `log(2) + log(x)` from `log(2*x).expand()`, zero from `f.expand()` and the original expression from `f.expand(log=False)`. Substituting zero before expansion gave `nan`. Expanding first gave zero even at that point. The early return bypasses even the finite-set check. With domain `{-1, 0, 1}` I got all three points despite `domain_check(f, x, 0)` being false. Excluding zero from the real domain gave the correct set.

To separate the paths, I temporarily replaced `_solve_logarithm` in memory with a function returning the input equation as a `ConditionSet`. The square and sum cases at both targets became unevaluated. The scaled case still gave `Reals` and the single shifted log still gave `{1}`. I did not test general complex domains, symbolic parameters, arbitrary coefficients or older releases.

## Related issues

* **#31017 W8 — duplicate.** I ran `solveset(log(x) + log(x-1) - log(2), x, S.Reals)` with a plain symbol. The trace showed the same forced combination into `log(x*(x-1))`, solution of `x*(x-1) = 2` and successful domain checks at both `-1` and `2`. Substitution gave `2*pi*I` and zero respectively. This reproduces the extra negative root from two negative log arguments. Only W8 is included.
* **#30114 — shared cause.** I ran all ten real-domain equations with `asin`, `acos`, `atan`, `acot`, `asec`, `acsc`, `acosh` and `asech`. All reached the same generic inverse call at 237–239 with targets outside the principal range. Each returned a singleton with nonzero residual. For example, `asin(x) = 2` gave `{sin(2)}` with residual `pi - 4`, and `acosh(x) = -1` gave `{cosh(1)}` with residual 2. This shares the shifted sum's inversion error alone. Those examples involve no log combination.

### Candidates excluded

* **#7190** reports a historical `NotImplementedError` in `solve` for the same sum. I got `[sqrt(10)]` without entering the helper. **#6248** concerns an older failure of `solve` to combine logs in an implicit ODE solution.
* **#31283 S7** concerns `logcombine` itself accepting *known negative* arguments. I reproduced `log(p*q)` with negative symbols. Here `is_nonpositive` was `None` for each argument. Forced combination for unknown signs is documented, and the solver relies on that conditional identity over the whole domain.
* **#16648**, cited in W8, takes the product branch. At `-2`, `(x**2-4)*sqrt(x)` really is zero. **#23028** and **#23858** concern complex intermediate square roots. **#31286 V1** loses polynomial roots for a quintic in `log(x)`, while **V2** passes radical candidates through an unevaluated intersection. Neither example used the combination helper.
* **#23611** proposes an API for multivalued inverses. **#29674** inverts `exp` in its separate branch at 226–229. **#10085** also concerns that branch, and I got an empty inverse set for target zero. **#17579** concerns intersecting an infinite image with an interval. Its log targets are real multiples of pi, within range.
* **#23254** and **#31341** reached rational solving and correctly excluded 1 on master. **#9522** concerns cancellation across an equality with a finite candidate. **#25709** and **#25711** concern the same real-root expression involving `sign` and `Abs`. My trace reached the finite filter with zero among the candidates. None returned early on expansion to zero.
* **#12527** and **#17324** concern trigonometric singularities in infinite solution sets. **#22186** concerns `Ne` at poles. Replacing the plain symbol with a real dummy made `Ne(1/x, 0)` true before `_solveset` ran. **#30582** and **#30584** involve symbol-independent inequalities. For **#11878**, **#12429**, **#12466** and **#12559** I tested the single-log inequalities as SymPy expressions and got the correct intervals on master.

I searched the SymPy issue index, bodies and comments for the helper names, log combinations, the example expressions, and solver mentions alongside logarithms, inverse functions, cancellation, singularities and domain errors. I followed references including PR #31084 to W8. #10733 is a pull request with an empty file in this copy. I did not systematically search pull requests, discussions, attachments or mpmath, or replay every search hit.
