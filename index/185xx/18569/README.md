# 18569: Should lambdify check if the expression has variables not included in the args?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18569](https://github.com/sympy/sympy/issues/18569) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2020-02-04 |
| **Updated** | 2020-02-07 |

## Body

See the discussion at _Originally posted by @asmeurer in https://github.com/sympy/sympy/issues/15037#issuecomment-582147459_

Right now things like `lambdify([m[0, 0], m[0, 1]], m)` and `lambdify(x, y)` are allowed. lambdify doesn't have any checks if the expression is meaningful. Things are a bit muddled here as well because lambdify currently allows retuning SymPy expressions and `sympy` as a module is actually supported. So I think we would need to remove that before we could really change this in any way. Perhaps such a check if the modules list explicitly doesn't include sympy might be useful. Right now we have

```py
>>> x, y = symbols('x y')
>>> func = lambdify(x, y, 'numpy')
>>> func(0)
y
```


