# 11826: Poly.set_modulus( some_polynomial ) not implemented

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11826](https://github.com/sympy/sympy/issues/11826) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-11-08 |
| **Updated** | 2019-03-29 |

## Body

Is this implemented somewhere else?

```py
>>> from sympy import Poly
>>> from sympy.abc import x
>>> p = Poly(x)
>>> q = Poly(x**2)
>>> p.set_modulus(q)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.5/site-packages/sympy/polys/polytools.py", line 450, in set_modulus
    modulus = options.Modulus.preprocess(modulus)
  File "/usr/lib/python3.5/site-packages/sympy/polys/polyoptions.py", line 576, in preprocess
    "'modulus' must a positive integer, got %s" % modulus)
sympy.polys.polyerrors.OptionError: 'modulus' must a positive integer, got Poly(x**2, x, domain='ZZ')
```
