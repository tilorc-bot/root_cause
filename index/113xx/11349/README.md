# 11349: horner doesn't factor a term

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11349](https://github.com/sympy/sympy/issues/11349) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-07-05 |
| **Updated** | 2020-06-28 |

## Body

I'm not sure if this is really a bug or not, as I'm a little unclear on what `horner` is supposed to do on multivariate polynomials. Take this example, taken from https://stackoverflow.com/questions/38168922/python-list-algebraic-simplification:

```
In [10]: print(expr)
A1*B1*D1*KD*Ka - A1*B1*D1*Ka*Kc + A1*B1*D2*Ka*Kc + A1*B1*Ka*Kc - B1*C1*D1*KF*Ka*Kc + B1*D1*F1*Kc*Kl*Kz

In [11]: horner(expr)
Out[11]: A₁⋅B₁⋅(D₁⋅(KD⋅Ka - Ka⋅Kc) + D₂⋅Ka⋅Kc + Ka⋅Kc) + B₁⋅(-C₁⋅D₁⋅KF⋅Ka⋅Kc + D₁⋅F₁⋅Kc⋅Kl⋅Kz)
```

`D1` and `Kc` are not factored out of the last terms.

