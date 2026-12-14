# 31365: Wrong sign (negative result for strictly positive integrand) in definite integrate() via meijerg on (x - 1)**2 * sqrt(x) * sqrt(1 - x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31365](https://github.com/sympy/sympy/issues/31365) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-26 |
| **Updated** | 2026-12-12 |

## Body

### Summary
In SymPy `1.14.0`, `sympy.integrate` silently returns a **strictly negative** definite integral for manifestly nonnegative algebraic integrands on `[0, 1]` whenever an even power `(x - 1)**2` (or `(2*x - 2)**2`, e.g. from `diff((1 - x)**2, x)**2`) co-occurs with `sqrt(x) * sqrt(1 - x)`.

The wrong sign comes specifically from the `meijerg` backend (`meijerg=True`, the default); both `meijerg=False` and `manual=True` return the correct positive value.

### Minimal 3-Line Reproducer
```python
import sympy as sp

x = sp.Symbol("x", real=True)
print(sp.integrate((x - 1)**2 * sp.sqrt(x) * sp.sqrt(1 - x), (x, 0, 1)))
# Actual:   -5*pi/128  (negative!)
# Expected: +5*pi/128  (strictly positive on (0, 1))
```

### Algebraically Identical Comparison & Backend Isolation
The bug occurs even with `x = sp.Symbol("x", positive=True)` and naturally arises when integrating derivatives such as `diff((1 - x)**2, x)**2`:

```python
import sympy as sp

x = sp.Symbol("x", real=True)
expr_bug = x * (1 - x) * sp.diff((1 - x)**2, x)**2 * sp.sqrt(x) * sp.sqrt(1 - x)
expr_ok  = 4 * x * (1 - x)**3 * sp.sqrt(x) * sp.sqrt(1 - x)

assert sp.simplify(expr_bug - expr_ok) == 0

print("expr_bug (default):      ", sp.integrate(expr_bug, (x, 0, 1)))                # -7*pi/256  (WRONG)
print("expr_ok  (default):      ", sp.integrate(expr_ok, (x, 0, 1)))                 #  7*pi/256  (RIGHT)
print("expr_bug (meijerg=True): ", sp.integrate(expr_bug, (x, 0, 1), meijerg=True))  # -7*pi/256  (WRONG)
print("expr_bug (meijerg=False):", sp.integrate(expr_bug, (x, 0, 1), meijerg=False)) #  7*pi/256  (RIGHT)
print("expr_bug (manual=True):  ", sp.integrate(expr_bug, (x, 0, 1), manual=True))   #  7*pi/256  (RIGHT)
```

### Additional Minimal Cases Observed in `1.14.0`
- `integrate((x - 1)**2 * sqrt(x) * sqrt(1 - x), (x, 0, 1))` -> `-5*pi/128` (expected `+5*pi/128 = B(3/2, 7/2)`)
- `integrate((1 - x) * (x - 1)**2 * sqrt(x) * sqrt(1 - x), (x, 0, 1))` -> `-7*pi/256` (expected `+7*pi/256 = B(3/2, 9/2)`)
- `integrate(x * (1 - x) * (x - 1)**2 * sqrt(x) * sqrt(1 - x), (x, 0, 1))` -> `-7*pi/1024` (expected `+7*pi/1024 = B(5/2, 9/2)`)

All three integrands are strictly positive on `(0, 1)` (with `expr_ok` matching `4 * B(5/2, 9/2) = 7*pi/256` via `x = sin^2(u)`).

### Suggested Regression Test
```python
def test_meijerg_even_power_x_minus_1_sign():
    x = sp.Symbol("x", real=True)
    assert sp.integrate((x - 1)**2 * sp.sqrt(x) * sp.sqrt(1 - x), (x, 0, 1)) == 5*sp.pi/128
    assert sp.integrate(x*(1 - x)*sp.diff((1 - x)**2, x)**2 * sp.sqrt(x)*sp.sqrt(1 - x), (x, 0, 1)) == 7*sp.pi/256
```

### Environment
- SymPy: `1.14.0`
- Python: `3.14.10` (Windows)
