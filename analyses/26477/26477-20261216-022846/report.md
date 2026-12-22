The Meijer G integrator splits `(-t)**q` into `(-1)**q * t**q` in a primitive centered at 1. In the interior of the integration interval `t = z - 1` is negative, so this introduces a factor of `exp(2*pi*I*q)`. The split happens during substitution for the definite integrals and inside `_split_mul` for the direct calls with a real symbol.

## Where the two paths diverge

Write the integrand as `z**p * (1-z)**q`. For the shift by 1 it becomes `(1+t)**p * (-t)**q`. If `t = -u` with `0 < u < 1`, the original power is `u**q`. On principal branches both factors in the split contribute an argument of π before exponentiation. Their product is `exp(2*pi*I*q) * u**q`. This accounts for the minus sign at `q = 1/2` and the complex factor `(-1)**(2/3)` at `q = 1/3`.

In `sympy/integrals/meijerint.py`, `meijerint_indefinite` tries centers 0 and 1 using the **same symbol** for the original and translated coordinates (1668–1676, 1686–1687).

```python
for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
    if not res:
        continue
    res = res.subs(x, x - a)
    if _has(res, hyper, meijerg):
        results.append(res)
    else:
        return res
# ...
if results:
    return next(ordered(results))
```

**Definite integrals.** In `sympy/integrals/integrals.py`, `Integral.doit` uses the bounds to choose a dummy (749–761). Its `_eval_integral` calls `h = meijerint_indefinite(g, x)` (1342), and `doit` evaluates the primitive with `evalued = Add(*others)._eval_interval(x, a, b)` (954).

```python
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
# ...
if d:
    reps[x] = d
# ...
did = self.xreplace(reps).doit(**hints)
```

Positivity holds in the interior for `z`, but fails there for `z - 1`. During `f.subs(x, x + 1)`, rational powers of the resulting product evaluate using that positivity. In `sympy/core/mul.py`, `Mul._eval_power` (779–782) calls the ordinary power expansion.

```python
p = Pow(self, expt, evaluate=False)

if expt.is_Rational or expt.is_Float:
    return p._eval_expand_power_base()
```

I wrapped `_meijerint_indefinite_1` to record its inputs on master (`3de2294ddc`). At center 1 it already received `I*sqrt(t)*(t+1)**p` in both **square root** failures and **exact half: definite integral**. For **exact half: cube root instead of square root** it received `(-1)**(1/3)*t**(1/3)*(t+1)**p`. Those identities hold for positive `t`. Substituting back applies them on the opposite side of zero.

**Direct helper calls.** In **exact half: meijerint_indefinite endpoints** and **exact half: candidate centered at one**, the real symbol has no sign assumption. Substitution preserves `sqrt(-t)`. In `sympy/integrals/meijerint.py`, `_meijerint_indefinite_1` calls `gs = _rewrite1(f, x)` (1695), which runs `fac, po, g = _split_mul(f, x)` (1618). After `f = expand_power_base(f)` (445) the root was still intact. Then `_split_mul` separates the coefficient whenever the remaining base is the variable (454–461).

```python
if a.is_Pow and x not in a.exp.free_symbols:
    c, t = a.base.as_coeff_mul(x)
    if t != (x,):
        c, t = expand_mul(a.base).as_coeff_mul(x)
    if t == (x,):
        po *= x**a.exp
        fac *= unpolarify(polarify(c**a.exp, subs=False))
        continue
```

Here `c = -1`. I obtained `(I, sqrt(t), (1+t)**(x-1/2))` even with a **negative** shifted symbol. At `x = 1, t = -1/2`, the input is `1/2` and the product of those outputs is `-1/2`. This isolates the second route independently of the positive dummy. The coefficient carries through `fac_ = fac * C * x**(1 + c) / b` and `res += powdenest(fac_*r, polar=True)` (1709, 1740).

## Which candidate wins

I recorded the returned primitive and compared it with each translated candidate. Both contain `hyper`, so the default keys in `sympy/core/sorting.py`, `ordered` (306–307), decide the result.

```python
value = ordered(value, (_nodes, default_sort_key,),
                default=False, warn=warn)
```

The first key alone decided every row. These are the measured `_nodes` scores after translating back.

| Powers `p, q` | Center 0 | Center 1 | Chosen center |
|---|---:|---:|---:|
| `x-0.5, 1/2` | 31.5 | 25.5 | 1 |
| `x-1, 1/2` | 27 | 26 | 1 |
| `x-1/2, 1/2` (definite and direct) | 34 | 26 | 1 |
| `x-1/2, 1/3` | 34 | 33 | 1 |
| `x-0.5, y-1` | 35.5 | 39.5 | 0 |
| `1/2, x-1/2` (reflected) | 22 | 46 | 0 |

For the exact square root I obtained the following center-1 primitive.

```python
2*I*(z - 1)**(3/2)*hyper((3/2, 1/2 - x), (5/2,), (z - 1)*exp_polar(I*pi))/3
```

At `z = 1` it vanishes. At `z = 0`, `(-1)**(3/2) = -I`, so subtracting the lower value gives `-2*hyper((3/2, 1/2-x), (5/2,), 1)/3` before simplification. The center-0 endpoint difference gave the positive gamma quotient. I also differentiated the center-1 primitives and divided by the integrand at `x = 1, z = 1/2`. The ratios were `-1` for all three square-root powers and approximately `-0.5 + 0.866025*I` for the cube root. The error is present inside the interval.

As a diagnostic, I temporarily conjugated only the constant returned by `_split_mul` for these center-1 inputs, leaving the variable power and the G-function calculation alone. All four definite results and both helper endpoint differences then agreed with Euler's beta integral. This experiment uses the known side of the branch for this interval.

For symbolic `y`, the discarded center-1 answer still has the reported factor `(-1)**y*exp(I*pi*y)`, equal to `exp(2*pi*I*(y-1))`. I repeated the trace on SymPy 1.12. The center-0 expression then contained an extra `gamma(1.0-y)/gamma(1-y)` and scored 48.5 against 39.5. Center 1 won. Master selects center 0, which also explains why setting `y = 3/2` after integration succeeds.

I did not bisect the change in the symbolic candidate, test all possible parameter assumptions, or check analytic continuation outside the real unit interval.

## Related issues

I searched the local SymPy titles, bodies and comments for beta integrals, roots of linear factors, fractional powers, wrong signs, branch errors, the helper names and issue references. I compared the inputs and outputs of the shifted helper and `_split_mul` for the closest matches. I count an erroneous beta integral on the unit interval with this same phase as a duplicate. A different integral that independently exhibits one of the two faulty operations shares the cause.

### Duplicates

- **#29751.** I integrated both examples, with `(p,q) = (1/3,1/2)` and `(-3/4,-1/2)`. In both runs center 1 beat center 0 by 22 to 23. Its input contained `I*sqrt(t)` or `-I/sqrt(t)`. The derivative divided by the integrand was `-1` at the midpoint and the results were `-B(4/3,3/2)` and `-B(1/4,1/2)`. These are numerical parameters in the same beta family.
- **#31365.** I ran the three examples with `(z-1)**2` and the squared derivative example. The results were `-5*pi/128`, `-7*pi/256`, `-7*pi/1024` and `-7*pi/256`. The even powers contribute no phase. The shifted inputs already contain `I*t**(5/2)`, `-I*t**(7/2)` or its multiple by 4. With a real symbol the same factors appeared in `_split_mul` for the minimal and derivative examples. Here center 0 yielded no primitive, leaving the same wrong-sign beta calculation at center 1.
- **#7098.** The reciprocal-root beta integral gives `pi` on master. I also ran it at `c86aa77c4d`, the Python 3 compatible conversion shortly after 0.7.3, with compatibility aliases for removed Python APIs. I checked that the split and selection logic matched the release. With `PYTHONHASHSEED=1`, center 0 came first and gave `pi`. With seed 2, center 1 came first, `_split_mul` returned `(-I, 1/sqrt(t), 1/sqrt(t+1))`, and `-2*I*asinh(sqrt(z-1))` gave `-pi`. That version iterated an unordered set and returned the first elementary candidate. The bad candidate still gives the same primitive when called directly on master.

### Shared causes

- **#29792.** I obtained `-1` for the product of `sqrt(2-z)` and `sqrt(1/(2-z))` on `[0,1]`. At center 2 the positive dummy caused the entire input to collapse to `-1` before the helper ran. With a real symbol it remained `sqrt(-t)*sqrt(-1/t)`, which is 1 at `t = -3/2`, and the helper returned no primitive. This shares the invalid sign assumption across a shift, here with two roots of reciprocal arguments.
- **#30404.** I got zero for `sqrt(1-z)*log(1-z)`. The same positive dummy produces `I*sqrt(t)*log(-t)` at center 1. It also lets the zero branch of the primitive have condition `(z < 2) & (1/(z-1) < 1)`, true throughout the interval. With a real symbol the condition instead compares both `Abs(z-1)` and its reciprocal with 1, and the zero branch is inactive. The split still introduces the wrong sign and the log contributes an additional branch error. At the midpoint the derivative ratio changed from zero to about `-1 + 9.06472*I`. The incorrect zero depends on reusing the sign assumption, with extra branch conditions specific to this example.
- **#30430, forced Meijer G evaluation of `x*sqrt(Abs(x))`.** I got `2/5` on `[-1,0]` with `meijerg=True` and `-2/5` by default. For negative `x` the forced path sent `x*sqrt(-x)` to `_split_mul`, which returned `(I, x**(3/2), 1)`. This isolates the identical coefficient split at center 0, without any translation. The shifted-power example `(b+x)**(-a)` elsewhere in #30430 went through center 0 with the entire power in the remainder. I excluded that example.
- **#31287, I1, negative intervals and the negative symbol.** I ran the first four definite integrals and compared `meijerint_indefinite` with negative and real symbols. For example, shifting `sqrt(x+1)*(x+2)` by −2 makes the local variable `x+2` positive on `(-1/2,0)`. Reusing a negative symbol changed the first branch condition from `Abs(x+2) > 1` to `x < -3`. The midpoint derivative ratios for the four examples were `-1, -1, -1, exp(2*pi*I/3)` numerically, all 1 with a real symbol. These share the invalid assumption during translation, here acting on a piecewise condition. I excluded I1's positive-interval example. Its selected center was 2, the split preserved the input value, and the derivative still had the wrong sign with a real symbol.

### Other candidates considered

- **#21549 and #21166.** On 1.8 the reported default calls returned the incorrect values without calling `meijerint_indefinite`. The historical change `fe3a757854` was in `heurisch`. Only the separately reported forced case in #30430 above showed this split. I used a version-comparison shim for the removed `distutils` import on 1.8.
- **#23494, #22126 and #30484.** I traced the float power of `1-x**2`, the square root of `1+x**4` and the forced reciprocal-root integral respectively. Each selected center 0 with the radical left in the remainder. In #30484 the center-1 attempt did split a root but supplied no returned primitive.
- **#25786 and #25949.** On 1.12 I reproduced the Gaussian and hyperbolic cosine errors directly in `_meijerint_indefinite_1` on a negative variable without any translation or fractional coefficient extraction. The same happened for the sine-squared example in a **#25052** comment. Its original absolute-cosine report concerns piecewise evaluation.
- **#26525 and #25123** compare `hyperexpand` on explicit G functions, bypassing the two operations here. **#11877** concerns the direction of an endpoint limit and **#31760** an interior jump. Here even the derivative at an ordinary interior point is wrong.
- **#23596** concerns the limit of an exponential integral at infinity, **#28485** a Gaussian on the whole real line with a negative parameter, and **#31017 C12** a precision exception in `floor`. I found no evidence that the shifted power split explains any of those results.
- **#6115, #11169 and #14549** describe hangs on beta integrals. **#14431 and #17119** report exceptions with floating powers. **#23502 and #28945** report unevaluated integrals. I found no evidence tying those symptoms to this phase.

I screened the last three groups from the tracker text. I did not search mpmath, external links or unmirrored review threads, replay every example in multi-issue surveys, or run the exact Python 2 source of 0.7.3.
