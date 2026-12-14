# 19940: Guarantees of numerical approximation with N/evalf?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19940](https://github.com/sympy/sympy/issues/19940) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2020-08-10 |
| **Updated** | 2020-08-23 |

## Body

I am trying to understand the guarantees of numerical approximation in sympy.
```python
>>> from sympy import *
>>> e1 = 1/(sqrt(2)-1) - sqrt(2)
>>> simplify(e1)
1
>>> f1 = N(e1); f1
1.00000000000000
>>> f1._prec
53
```
Does that mean that we have the guarantee `abs(e1 - 1) <= 0.5*10**(-53)`?

Second example:
```python
>>> e0 = e1 - 1
>>> simplify(e0)
0
>>> f0 = N(e0); f0
0.e-122
>>> f0._prec
1
```
Does that mean that we have the guarantee `abs(e0) <= 0.5*10**(-122)`? Where do the differences in accuracy/precision for `e1` and `e0` come from?

And what does the option `strict = True` add to the result?
```python
>>> N(e1, strict=True)
1.00000000000000
>>> N(e0, strict=True)
...
sympy.core.evalf.PrecisionExhausted: Failed to distinguish the expression: 

-sqrt(2) - 1 + 1/(-1 + sqrt(2))

from zero. Try simplifying the input, using chop=True, or providing a higher maxn for evalf
```
Why does the approximation of `e0` raise this exception, while the approximation of `e1` does not? It seems that any expression equal to `0` will result in this exception when setting `strict=True`. From the proposed solutions for avoiding `PrecisionExhausted` none seems to be satisfactory:
* simplifying `e0` works in this case, but there are expressions equal to `0` that sympy cannot simplify
* setting `chop=True` will destroy the precision guarantees?
* increasing `maxn` will only work for expressions not exactly equal to `0`

Can anyone shed some light on this?
