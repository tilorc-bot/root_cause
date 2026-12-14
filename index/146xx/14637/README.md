# 14637: Incorrect integral with floats

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14637](https://github.com/sympy/sympy/issues/14637) |
| **State** | open |
| **Labels** | `Wrong Result`, `integrals` |
| **Opened** | 2018-04-16 |
| **Updated** | 2018-11-10 |

## Body

Reported to me on Twitter.

```
>>> integral = Integral(9.06603243541811e-6 * v**2 * exp(-2.26650810885453e-6 * v**2),(v,10360.5809078537,oo))
>>> integral.evalf()
4.56264732150554e-102
>>> integral.doit().evalf()
-3.14853237286403e-11
>>> nsimplify(integral, rational=True).doit().evalf()
4.54464220319700e-102
```

as the integrand is positive, I believe the 4.56264732150554e-102 answer is correct. 
