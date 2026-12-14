# 26847: bug in `simplify_logic`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26847](https://github.com/sympy/sympy/issues/26847) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2024-07-22 |
| **Updated** | 2024-07-23 |

## Body

Issue identified [at SO](https://stackoverflow.com/questions/78779780/is-sympys-simplify-to-be-used-on-unknown-functions):
```python
>>> simplify(Eq(f(1),x*f(2)))
Eq(f(1), 0)
```
A potential fix is to move the definition of `variables` out of the `if`-block and remove the initial expression:
```
    variables = expr.atoms(Relational) - {expr}
    if deep:
        from sympy.simplify.simplify import simplify
        s = tuple(map(simplify, variables))
        expr = expr.xreplace(dict(zip(variables, s)))
    if not isinstance(expr, BooleanFunction):
        return expr
```
