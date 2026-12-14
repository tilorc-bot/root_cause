# 30199: SciPyPrinter needs parentheses around composite lower/upper gamma and incomplete beta expansions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30199](https://github.com/sympy/sympy/issues/30199) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-03 |
| **Updated** | 2026-08-13 |

## Body

## Summary

`SciPyPrinter` expands several specials to multi-operator Python expressions **without parentheses**. In algebraic contexts (e.g. reciprocal / product), `lambdify(..., modules=["scipy", "numpy"])` therefore binds the outer operator to only the last operand. The result is **finite but wrong**, so crash/NaN oracles miss it.

This is the same precedence class as #27655 (`harmonic` → `digamma + euler_gamma`).

Affected custom rewrites include:

- `lowergamma(a, x)` → `gamma(a) * gammainc(a, x)`
- `uppergamma(a, x)` → `gamma(a) * gammaincc(a, x)`
- `betainc(a, b, z1, z2)` → `(I(z2) - I(z1)) * beta(a, b)`
- `betainc_regularized(...)` → `I(z2) - I(z1)`

## Minimal repro (SymPy 1.14.0)

```python
import inspect
import sympy as sp

x = sp.symbols("x", positive=True)
expr = x / sp.betainc(2, 3, 0, x)
ref = complex(expr.subs({x: 0.4}).evalf(30))
fn = sp.lambdify([x], expr, modules=["scipy", "numpy"])
got = complex(fn(0.4))
print("ref", ref)
print("got", got)
print("err", abs(got - ref))
print(inspect.getsource(fn))
```


Typical printed form (precedence bug):

```python
return x/(betainc(2, 3, x) - betainc(2, 3, 0))*beta(2, 3)
# binds as (x / (betainc(...) - betainc(...))) * beta(...)
# expected: x / ((betainc(...) - betainc(...)) * beta(...))
```

Additional short checks

```python
a, x = sp.symbols("a x", positive=True)

# lowergamma reciprocal
lo = sp.lowergamma(a, x)
f = sp.lambdify((a, x), 1 / lo, modules=["scipy", "numpy"])
print(inspect.getsource(f))
# often: gamma(a)*gammainc(a, x)**(-1.0)  instead of 1/(gamma(a)*gammainc(a, x))

# uppergamma square
up = sp.uppergamma(a, x)
g = sp.lambdify((a, x), up**2, modules=["scipy", "numpy"])
print(inspect.getsource(g))
# often: gamma(a)*gammaincc(a, x)**2  instead of (gamma(a)*gammaincc(a, x))**2
```
Bare identity forms often agree with evalf; the failure is in algebraic contexts.

## Controls

- Identity (bare special) often matches evalf
- Parenthesizing the full printer expansion restores agreement
- Related open report for the same class: #27655

## Suggested fix

Parenthesize complete multi-operator outputs in `sympy/printing/numpy.py`
for `_print_lowergamma`, `_print_uppergamma`, `_print_betainc`, and
`_print_betainc_regularized` (same approach as needed for #27655).

The pull request #30235 contains the fix of it.

##Environment

- SymPy 1.14.0 (still reproduces); also seen on 1.12 / 1.13.3
- Python 3.12
- SciPy / NumPy via modules=`["scipy", "numpy"]`


