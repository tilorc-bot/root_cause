# 8153: symbols are commutative by default; also make them finite or nonzero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8153](https://github.com/sympy/sympy/issues/8153) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2014-09-30 |
| **Updated** | 2019-03-24 |

## Body

If the expression is not known to be finite then it is probably better to return an unevaluated expression

```
>>> e = (1 + x**2 + (1 - x)*(1 + x))
>>> e.as_real_imag()
(2, 0)  <-- should be (-re(x)**2 + re(x)**2 - im(x)**2 + im(x)**2 + 2, -2*re(x)*im(x) + 2*re(x)*im(x))
>>> e.subs(x,oo)
nan
```

