# 29833: The same integral is only sometimes evaluated by .evalf()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29833](https://github.com/sympy/sympy/issues/29833) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals` |
| **Opened** | 2026-06-05 |
| **Updated** | 2026-06-06 |

## Body

```py
x = symbols('x')
(x**x).integrate((x,2,5)).evalf() # returns an unevaluated integral
Integral(x**x,(x,2,5)).evalf() # correctly evaluates it
```

I might just be holding it wrong here but I see no reason why the first expression wouldn't work given it's the exact same integral.

sympy version: 1.14.0
