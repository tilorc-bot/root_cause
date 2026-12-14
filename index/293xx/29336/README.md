# 29336: fourier_series(constant) returns Integer instead of FourierSeries object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29336](https://github.com/sympy/sympy/issues/29336) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-03-06 |
| **Updated** | 2026-11-24 |

## Body

`fourier_series()` returns an integer instead of a `FourierSeries` object when the input function is a constant. This breaks associated method calls.

```python
from sympy import fourier_series, pi
from sympy.abc import x
from sympy.series.fourier import FourierSeries

s = fourier_series(3, (x, -pi, pi))

print(type(s))            # <class 'sympy.core.numbers.Integer'> — expected FourierSeries

s.truncate()              # AttributeError: 'Integer' object has no attribute 'truncate'
s.shift(1)                # AttributeError
s.scale(5)                # AttributeError
```

Also the docstring for `fourier_series()` states the return type is `FourierSeries`, which is violated for constant inputs.

## Environment

Tested on SymPy 1.14.0
