# 24008: Matrix: what is supposed to happen if you applyfunc yourself out of the domain?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24008](https://github.com/sympy/sympy/issues/24008) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2022-09-02 |
| **Updated** | 2022-09-02 |

## Body

One is [not supposed to put non-Expr in Matrix](https://docs.sympy.org/latest/explanation/active-deprecations.html#deprecated-non-expr-in-matrix).

But suppose I do `M.applyfunc(...)` and return something that is not an Expr?  Will this just be an exception in the future?  Or is it supposed to fall-back to something?  If so what?  I've been thinking `Array` but I'm [not sure that is quite right](https://github.com/sympy/sympy/issues/23305)

### examples
```
>>> M = Matrix(2, 3, range(10, 16))
>>> M
⎡10  11  12⎤
⎢          ⎥
⎣13  14  15⎦

>>> A = M.applyfunc(lambda m: m == 10)
.... SymPyDeprecationWarning:  non-Expr objects in a Matrix is deprecated....

>>> A
⎡True   False  False⎤
⎢                   ⎥
⎣False  False  False⎦
```

```
>>> var('x')
>>> B = M.applyfunc(lambda m: Eq(m, x))
.... SymPyDeprecationWarning:  non-Expr objects in a Matrix is deprecated....

>>> B
⎡10 = x  11 = x  12 = x⎤
⎢                      ⎥
⎣13 = x  14 = x  15 = x⎦
```

