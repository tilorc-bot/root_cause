# 5198: integrate(2*cos(2*x)/log(1 + tan(x)) - (1 + tan(x)**2)*sin(2*x)/((1 + tan(x))*log(1 + tan(x))**2)) does not integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5198](https://github.com/sympy/sympy/issues/5198) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2010-11-06 |
| **Updated** | 2021-11-19 |

## Body

```
Differentiate f(x)=(sin(2*x)/log(1+tan(x))
diff(sin(2*x)/log(1+tan(x)), x)
2*cos(2*x)/log(1 + tan(x)) - (1 + tan(x)**2)*sin(2*x)/((1 + tan(x))*log(1 + tan(x))**2)

Now integrate the result:
integrate(2*cos(2*x)/log(1 + tan(x)) - (1 + tan(x)**2)*sin(2*x)/((1 + tan(x))*log(1 + tan(x))**2))

This returns:
Integral(2*cos(2*x)/log(1 + tan(x)) - (1 + tan(x)**2)*sin(2*x)/((1 + tan(x))*log(1 + tan(x))**2), x)
```

Original issue for #5198: http://code.google.com/p/sympy/issues/detail?id=2099
Original author: https://code.google.com/u/mfmdevine@gmail.com/

