# 18719: .equals returns None instead of bool

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18719](https://github.com/sympy/sympy/issues/18719) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-02-24 |
| **Updated** | 2020-02-27 |

## Body

```
assert sympy.__version__ == '1.5.1'

expr1 = sympy.sympify('x*x', evaluate=False)
expr2 = sympy.sympify('x**2')
expr3 = sympy.sympify('x**2.0')

assert expr1.equals(expr2) 
assert expr1.equals(expr3) 
```

last one: AssertionError (returns: None)
