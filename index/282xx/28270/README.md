# 28270: Proposal: Add default_dps in sympy.core.numbers to control default Float precision

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28270](https://github.com/sympy/sympy/issues/28270) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-07-27 |
| **Updated** | 2025-07-28 |

## Body

### Summary

Currently, the default decimal precision (`dps`) for `sympy.Float` is hardcoded to 15. This proposal suggests adding a configurable global variable (e.g., `sympy.core.numbers.default_dps`) to allow users to set the default precision globally.

### Motivation

SymPy is often used for arbitrary precision numerical work, especially in combination with symbolic expressions. While it is possible to manually set precision using `Float(x, dps)`, there are many implicit Float creations where the user has no control over the precision unless they explicitly wrap every numeric input.

For example:
```python
from sympy import Matrix, Float

# This uses dps=15 implicitly, even if I want more precision:
M = Matrix([[1.1, 2.2], [3.3, 4.4]])
````

In applications involving high-precision geometry, numerical linear algebra, or transformations (e.g., using 4x4 matrices in graphics), the hardcoded default of 15 digits becomes a limiting factor — and hard to work around cleanly.

### Proposed Solution

Introduce a global variable such as:

```python
sympy.core.numbers.default_dps = 15
```

Then modify the `Float` constructor logic:

```python
def __new__(cls, num, dps=None, precision=None):
    ...
    if dps is None and precision is None:
            dps = default_dps
            if isinstance(num, Float):
                return num
            if isinstance(num, str) and _literal_float(num):
                try:
                    Num = decimal.Decimal(num)
                except decimal.InvalidOperation:
                    pass
                else:
                    isint = '.' not in num
                    num, dps = _decimal_to_Rational_prec(Num)
                    if num.is_Integer and isint:
                        dps = max(dps, len(str(num).lstrip('-')))
                    dps = max(default_dps, dps)
                    precision = dps_to_prec(dps)
    ...

```

I believe this would maintain backward compatibility while enabling opt-in global control of Float precision without breaking any other features.

### Benefits

* Easy to implement (literally 3 lines of code changed).
* Non-breaking, default behavior remains unchanged (dps=15 unless explicitly changed).
* Improves ergonomics for arbitrary precision use cases.
* More consistent with user expectations when using SymPy for numeric-heavy work.

### Additional Thoughts

I've already patched my local SymPy to include this behavior with success. I would be happy to contribute a pull request for this change, as it appears very low-risk and potentially useful to others. 

