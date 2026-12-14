# 30842: integrate(log(x)/(x+2), x) returns a wrong antiderivative with spurious imaginary terms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30842](https://github.com/sympy/sympy/issues/30842) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-25 |
| **Updated** | 2026-10-25 |

## Body

`integrate(log(x)/(x+2), x)` returns a closed form whose derivative is not the integrand.

```python
from sympy import symbols, log, integrate, diff
x = symbols('x')
g = log(x)/(x + 2)
F = integrate(g, x)

(diff(F, x) - g).subs(x, 2).evalf()      # 3.14159...*I   -- should be 0
integrate(g, (x, 1, 3)).evalf()          # 0.307682 + 6.41922*I   -- should be real (approx 0.307682)
```

`diff(F, x) - g` is a nonzero, purely-imaginary, x-dependent quantity (`4.189*I` at x=1, exactly `pi*I` at x=2, `1.795*I` at x=5), so `F` is not a valid antiderivative -- not just a complex form of a real one. The correct antiderivative is `log(x)*log(1 + x/2) + polylog(2, -x/2)`; sympy's result instead uses `polylog(2, x/2 + 1)`, whose argument lies on the dilogarithm branch cut `[1, oo)`.

**Scope:** `log(x)/(x+1)`, `log(x)/(x+3)`, `log(x)/(2*x+1)`, `log(x+1)/(x+2)` are all affected; `log(x)/(x**2+2)` is fine.

**Localization:** the closed form comes from the Meijer-G path (`_meijerint_indefinite_1`); `hyperexpand(meijerg([1,1],[],[1],[0,0], x/2+1))` already contains `exp_polar(I*pi)`, and the spurious `I*pi` terms appear to accumulate when that polar branch is unpolarified. `risch=True`/`heurisch=True` return the integral unevaluated.

Reproduced on master (1.15.0.dev, bfb177e) and 1.14.0. Found via an automated `diff(integrate(f)) == f` check; apologies if it duplicates a known case -- I searched open and closed issues and didn't find one.
