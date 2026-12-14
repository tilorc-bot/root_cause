# 22142: Errors when adding two substitutions where no substitution took place

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22142](https://github.com/sympy/sympy/issues/22142) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-09-23 |
| **Updated** | 2021-10-04 |

## Body

If I attempt to substitute a value for a variable into two expressions where their value is constant, I get a bunch of assorted and seemingly unrelated error messages:
* `BooleanAtom not allowed in this context`
* `unsupported operand type(s) for -: 'StrictGreaterThan' and 'StrictLessThan'`

To reproduce:
```py
>>> import sympy
>>> n = sympy.symbols("n")
>>> x = sympy.Subs(1.0, n, 1)
>>> y = sympy.Subs(1.0, n, 2)
>>> x + y
Traceback (most recent call last):
# Trimmed for simplicity
TypeError: BooleanAtom not allowed in this context.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
# Trimmed for simplicity
TypeError: BooleanAtom not allowed in this context.
```

```py
>>> import sympy
>>> n = sympy.symbols("n")
>>> m = sympy.symbols("m")
>>> x = sympy.Subs(1.0, n, 1)
>>> y = sympy.Subs(1.0, m, 2)
>>> x + y
Traceback (most recent call last):
# Trimmed for simplicity
TypeError: unsupported operand type(s) for -: 'StrictGreaterThan' and 'StrictLessThan'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
# Trimmed for simplicity
TypeError: unsupported operand type(s) for -: 'StrictGreaterThan' and 'StrictLessThan'
```

I know it seems pointless to perform a substitution into a constant statement, but in my project, the value that I'm substituting into isn't known, so it could be constant or not. Considering the variety and unrelatedness of the error messages, I think that this is either a bug, or an edge case where a more descriptive error message might be helpful for users.

Thanks!
