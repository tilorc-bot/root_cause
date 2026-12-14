# 29462: `subs()` on `Symbol("m")` corrupts `meter` quantity abbreviation and breaks LaTeX rendering

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29462](https://github.com/sympy/sympy/issues/29462) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2026-03-20 |
| **Updated** | 2026-03-22 |

## Body

### Summary

In `sympy.physics.units`, substituting a symbol named `m` can unintentionally affect the unit `meter`.

The issue appears to be that `meter` stores its abbreviation as the SymPy symbol `m`, so a substitution like `subs({Symbol("m"): 950*kilogram})` descends into the unit metadata. As a result, the `meter` quantity itself is no longer rendered correctly, even though the mathematical expression still appears to contain `meter`.

This is particularly problematic in physics/mechanics code, where `m` is the natural choice for a mass variable.

### Minimal reproducer

```python
from sympy import Symbol
from sympy.physics.units import kilogram, meter, second
from sympy.printing.latex import latex

m = Symbol("m")

q = meter.subs({m: 950 * kilogram})
print("repr(q):", repr(q))
print("str(q):", str(q))
print("latex(q):", latex(q))
print("q == meter:", q == meter)
print("q.abbrev:", repr(q.abbrev))

expr = 18639 * kilogram * meter / (2 * second**2)
print("latex(expr):", latex(expr))
print("latex(expr.subs(...)):", latex(expr.subs({m: 950 * kilogram})))
```

```text
repr(q): meter
str(q): meter
latex(q): \text{950*kilogram}
q == meter: False
q.abbrev: 950*kilogram
latex(expr): \frac{18639 \text{kg} \text{m}}{2 \text{s}^{2}}
latex(expr.subs(...)): \frac{18639 \text{kg} \text{950*kilogram}}{2 \text{s}^{2}}
```

### Environment

SymPy: 1.14.0
Python: 3.14.3
OS: macOS
