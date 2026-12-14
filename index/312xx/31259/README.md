# 31259: FormalPowerSeries.inverse() returns the wrong constant term

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31259](https://github.com/sympy/sympy/issues/31259) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-11-23 |

## Body

Truncating the reciprocal of `2 + x` gives the wrong constant term.

```python
from sympy import fps, symbols

x = symbols("x")
print(fps(2 + x).inverse().truncate(2))
# 2 - x/4 + O(x**2)
```

Expected `1/2 - x/4 + O(x**2)`. Multiplying the returned series by `2 + x` gives a constant term of `4`. A reciprocal must give `1`.

`_eval_terms()` initializes the result with `ffps.zero_coeff()`. It should use `1 / ffps.zero_coeff()`. 

Reproduced on SymPy 1.14.0 and master at `6e759c59f`.
