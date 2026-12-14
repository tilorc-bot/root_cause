# 19644: srepr() and .args() lose modulus & domain of Poly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19644](https://github.com/sympy/sympy/issues/19644) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-06-25 |
| **Updated** | 2020-06-25 |

## Body

I'm not sure if it's intended behavior, but I find the following highly unexpected:
```
In [17]: poly(x**2 + 1, modulus=3)
Out[17]: Poly(x**2 + 1, x, modulus=3)

In [18]: srepr(_)
Out[18]: "Poly(Add(Pow(Symbol('x'), Integer(2)), Integer(1)), Symbol('x'))"

In [19]: S(_)
Out[19]: Poly(x**2 + 1, x, domain='ZZ')

In [20]: _17.args
Out[20]:
⎛ 2       ⎞
⎝x  + 1, x⎠

In [21]: poly(x**2 + 1, x, domain=QQ)
Out[21]: Poly(x**2 + 1, x, domain='QQ')

In [22]: srepr(_)
Out[22]: "Poly(Add(Pow(Symbol('x'), Integer(2)), Integer(1)), Symbol('x'))"

In [23]: _21.args
Out[23]:
⎛ 2       ⎞
⎝x  + 1, x⎠
```
I'm (mostly) fine with `print`/`pprint` losing a bit of information (e.g. `print(Rational(1, 2))` dropping the `Rational()`, which is annoying when creating tests), but it's a different matter when it comes to `srepr` or `args`.

If neither `print`/`pprint` nor `srepr` or `func`/`args` allow for reconstructing a SymPy object, is there even a universal way to study the internal representation of SymPy objects?
