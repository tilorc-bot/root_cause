# 26579: sympy.integrate gives inconsistent results on a mathematically equivalent expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26579](https://github.com/sympy/sympy/issues/26579) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2024-05-08 |
| **Updated** | 2024-05-14 |

## Body

Here is my code:

```
import sympy as sp

u, b, x = sp.symbols('u, b, x', real=True)

sp.integrate(sp.sinh(x / u + b / u)**2 + 1, x)

sp.integrate(sp.sinh((x + b) / u)**2 + 1, x)
```

SymPy evaluates the first integral but it gives back the second one unevaluated. 

The only difference is that the argument of the sinh in the first integral is written as `x / u + b / u` and in the second one as `(x + b) / u`.

`sympy.__version__`  returns  `1.12`

I would expect that both expressions return the same result.
