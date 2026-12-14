# 12180: Confusing output from sympy.solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12180](https://github.com/sympy/sympy/issues/12180) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2017-02-15 |
| **Updated** | 2019-03-12 |

## Body

I've come across this rather puzzling problem with how `sympy.solve` works.

## Problem setup

```python
import sympy as SY
f1, f2, a, b = SY.symbols('f_1 f_2 alpha beta')

SY.solve(f1 - f2, [f1, f2], dict=True)
# >> [{f_1: f_2}]

SY.solve(f1 * a - f2 * b, [f1, f2], dict=True)
# >> [{f_1: beta*f_2/alpha}]
```

## Problematic behavior

So far, so good. However, I see the following outputs which I cannot explain
in light of the solutions given above:

```python
# Actual output

SY.solve(f1 - f2 * b, [f1, f2], dict=True)
# >> [{f_2: 0, f_1: 0}]

SY.solve(f1 * a - f2, [f1, f2], dict=True)
# >> [{f_1: 0, f_2: 0}]
```

Technically, I guess one can say that these are valid solutions. However, one
obvious atomic solution seems to be missing from this case.

### Expected output

```python
# Expected output

SY.solve(f1 - f2 * b, [f1, f2], dict=True)
# >> [{f_1: beta*f_2}]

SY.solve(f1 * a - f2, [f1, f2], dict=True)
# >> [{f_1: f_2/alpha}]
```

----

Can someone please shed some light on what is going on here?

The following except from the docstring of `sympy.solve` suggests that the output is somewhat expected:

```python
#    * when undetermined coefficients are identified
#
#        * that are linear

>>> solve((a + b)*x - b + 2, a, b)
{a: -2, b: 2}
```

Is there somewhere I can read more about when to expect this behavior/output (i.e. when/how are _undetermined coefficients_ identified)?

