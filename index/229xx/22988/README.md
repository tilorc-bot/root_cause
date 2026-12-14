# 22988: Evalf and round odd behaviour

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22988](https://github.com/sympy/sympy/issues/22988) |
| **State** | open |
| **Labels** | `floats`, `polys` |
| **Opened** | 2022-02-01 |
| **Updated** | 2022-02-03 |

## Body

`round_fun = lambda n: n.round(15)`

Suppose I have the following simple polynomial:
```
poly=S.One * 88341*x**2/100000
evaled = poly.evalf(n=25)
(evaled.xreplace({f: round_fun(f) for f in evaled.atoms(Float)})).as_poly()
```
The output is `Poly(0.88341*x**2, x, domain='RR')`.

But for the following poly:
```
poly=S.One * 88341*x**2/100000 - S.One*688*x*y/125 + S.One*2439*x/312500 + S.One*643*y**2/50 - S.One*29013*y/3125 + S.One*9766278/1953125
evaled = poly.evalf(n=25)
(evaled.xreplace({f: round_fun(f) for f in evaled.atoms(Float)})).as_poly()
```
the output is `Poly(0.88341000000000003*x**2 - 5.504*x*y + 0.0078048000000000006*x + 12.86*y**2 - 9.28416*y + 5.000334336, x, y, domain='RR')`.

Notice 0.88341000000000003 instead of 0.88341.

Why is that and how to avoid it?

