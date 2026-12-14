# 8412: Sum(1/x**2, (x, a, b)) should return Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8412](https://github.com/sympy/sympy/issues/8412) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2014-11-09 |
| **Updated** | 2014-11-09 |

## Body

```
>>> Sum(1/x**2,(x,1,a)).doit()
harmonic(a, 2)
>>> Sum(1/x**2,(x,a,oo)).doit()
lerchphi(1, 2, a)
>>> Sum(1/x**2,(x,a,b)).doit()
lerchphi(1, 2, a) - (b**2 + 2*b + 1)*lerchphi(1, 2, b + 1)/(b + 1)**2
>>> _.subs(b,oo)
nan
```

Something like this might be better

```
Piecewise((harmonic(b, 2), a == 1), (-Piecewise((0, b == oo), ((b**2 +
2*b + 1)*lerchphi(1, 2, b + 1)/(b + 1)**2, True)) + lerchphi(1, 2, a),
True))
```

