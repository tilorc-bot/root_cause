# 24084: Converting subnormal IEEE 754 value to sympy Float gives incorrect precision

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24084](https://github.com/sympy/sympy/issues/24084) |
| **State** | open |
| **Labels** | `floats` |
| **Opened** | 2022-09-26 |
| **Updated** | 2022-10-11 |

## Body

The `_prec` value here should be 3, but instead it is 53 just like for a non-subnormal IEEE754 double.

```python
In [24]: d = 5 * np.finfo(np.float64).smallest_subnormal

In [27]: Float(d)._mpf_
Out[27]: (0, mpz(5697116953585955), -1124, 53)

In [28]: Float(d)._prec
Out[28]: 53
```

_Originally posted by @chatcannon in https://github.com/sympy/sympy/issues/24071#issuecomment-1257123422_
      
