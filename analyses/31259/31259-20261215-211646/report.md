# The inverse polynomial inherits the input constant

All seven failures come from the first summand in
`FormalPowerSeriesInverse._eval_terms`. For a series with nonzero constant
`a`, the constant of its reciprocal is determined by `a*b = 1`. SymPy puts
`a` in the inverse polynomial, so the product has constant `a**2`. For
`2 + x` this gives 4.

## Where the constant enters

Line numbers refer to `sympy/series/formal.py` at `3de2294ddc`.
`FormalPowerSeries.inverse` returns `FormalPowerSeriesInverse(self)`
(line 1424). Its `ffps` property is the original series (lines 1499–1501).
The inverse's `function` property returns `1 / f` (line 1725), but
`FiniteFormalPowerSeries.truncate` adds an order term to a separately
computed polynomial (lines 1527–1535).

```python
    def polynomial(self, n):
        return self._eval_terms(n)

    def truncate(self, n=6):
        ffps = self.ffps
        pt_xk = ffps.xk.coeff(n)
        x, x0 = ffps.x, ffps.x0

        return self.polynomial(n) + Order(pt_xk, (x, x0))
```

`FormalPowerSeriesInverse._eval_terms` builds that polynomial at lines
1771–1779.

```python
        ffps = self.ffps
        terms = [ffps.zero_coeff()]

        for i in range(1, n):
            bell_seq = ffps.coeff_bell(i)
            seq = (self.aux_seq * bell_seq)
            terms.append(Add(*(seq[:i])) / ffps.fact_seq[i-1] * ffps.xk.coeff(i))

        return Add(*terms)
```

`zero_coeff()` returns `self._eval_term(0)` (lines 1106–1107), here evaluated
on the input. The loop starts at 1. Only its positive-degree terms use the
reciprocal powers in `FormalPowerSeriesInverse.__init__` (lines 1717–1719).

```python
        inv = ffps.zero_coeff()
        inv_seq = sequence(inv ** (-(k + 1)), (k, 1, oo))
        self.aux_seq = ffps.sign_seq * ffps.fact_seq * inv_seq
```

## Evidence on master

For `g = fps(2 + x).inverse()`, I got `1/2` from `g.function.subs(x, 0)`
and `2 - x/4` from `g.polynomial(2)`. The discrepancy is already present
before adding `O(x**2)`. At order 1 the loop runs zero times and
`g.polynomial(1)` is still 2.

I used `sys.settrace` to record `terms` just before line 1779 during
`truncate(n)`. For each input I compared the result with
`(1/f).series(x, 0, n)` after removing both order terms. In every case
the difference was exactly `a - 1/a`.

| Input `f` | `n` | Summands before addition | Inverse minus reference |
|---|---:|---|---:|
| `2 + x` | 1 | `[2]` | `3/2` |
| `2 + x` | 2 | `[2, -x/4]` | `3/2` |
| `1/2 + x` | 2 | `[1/2, -4*x]` | `-3/2` |
| `-2 + x` | 2 | `[-2, -x/4]` | `-3/2` |
| `2*exp(x)` | 3 | `[2, -x/2, x**2/4]` | `3/2` |
| `1 + x` | 2 | `[1, -x]` | 0 |
| `-1 + x` | 2 | `[-1, -x]` | 0 |

To isolate the first summand, I repeated each truncation on the same inverse
object and set `frame.f_locals['terms'][0] = 17` at line 1774 in the trace
callback. Every result changed by exactly `17 - a`. For example, the scaled
exponential became `17 - x/2 + x**2/4 + O(x**3)`. The loop neither consumes
the initial value in computing later coefficients nor corrects it.

This accounts for `reported truncation`, `constant coefficient`,
`product constant`, `constant only`, `fractional constant`,
`negative constant` and `scaled exponential`. The `linear coefficient`
check passes because the loop supplies `-x/4` independently. The two
remaining controls pass because 1 and −1 are their own reciprocals.
I also ran `test_fps__inverse` in `sympy/series/tests/test_formal.py`.
It passes. Both successful inversion examples there, `exp(x)` and `cos(x)`,
have constant 1.

I did not test other expansion points, symbolic constants or the general
correctness of the higher-degree formula. I did not run the full suite.

## Related issues

I found no other issue demonstrating this cause. I searched the local SymPy
and mpmath issue text, including comments, for `FormalPowerSeriesInverse`,
`zero_coeff`, `#31259`, combinations of `fps` or “formal power series” with
inversion or reciprocal terms, and calls to `.inverse(` alongside
`.truncate(` or `.polynomial(`. The direct references in #31263 and #31392
are pull requests.

- **#31282 P8** reaches the same method. I traced
  `fps(1 + x*log(1 + x)).inverse(x).truncate(4)` and saw
  `[1, zoo*x, nan, nan]`. The constant is correct, and truncation at order
  1 gives `1 + O(x)`. The input's `ak.start` is 2. Its `_eval_term(1)` is
  zero, but `coeff_bell(1)[:1]` gives `[zoo]`. The failure begins in the
  loop. The two composition examples also gave `nan` through a separate
  composition method.
- **#29027** concerns formal series multiplication. I ran
  `fps(log(1 + x)).product(fps(exp(x)), x)`. The result was a
  `FormalPowerSeriesProduct` with `coeff1[:3] == [zoo, 1, -1/2]` and
  `truncate(4)` equal to `nan`. Neither product example calls the inverse.
- **#26824** asks about constructing a series from known coefficients.
  I reconstructed the Bessel denominator series in the comment. Its
  `zero_coeff()` is 1 and its inverse gives `1 + O(t)` at order 1.
- **#26039** concerns constructing a series before inversion. I got a
  `Pow` from `fps((1 + x)**3.5)` and a `FormalPowerSeries` with the exact
  exponent `Rational(7, 2)`. The failing call never builds an inverse.
- **#31767** also reports a wrong constant for a scaled exponential, but
  its example differentiates a series with respect to a parameter. It
  never constructs a reciprocal.
- **#24251** concerns compositional reversion in `sympy.polys.ring_series`.
  The series inversion examples in **#31289** use polynomial ring and
  series ring implementations. Neither invokes this inverse class.
- **#16975** discusses the design of inversion and composition.
  **#18808** and **#17619** concern documentation formatting and links.
  None reports a wrong reciprocal coefficient.

I screened the last three bullets by reading the issue text. I did not
run their examples, examine external attachments, search discussions or
check every series report lacking the search terms.
