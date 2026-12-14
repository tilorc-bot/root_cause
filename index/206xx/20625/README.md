# 20625: Remove nonstandard Python string parsing from sympify()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20625](https://github.com/sympy/sympy/issues/20625) |
| **State** | open |
| **Labels** | `Needs Decision`, `core.sympify`, `parsing` |
| **Opened** | 2020-12-18 |
| **Updated** | 2020-12-21 |

## Body

Now that `parse_expr()` is officially part of the public API, we should consider removing the nonstandard string parsing from `sympify()` and require people to go through `parse_expr()`. Specifically, sympify() extends Python syntax to support `!` as factorials, and `[]` notation for repeated decimals (see the `standard_transformations` in `sympy_parser.py`). For example:

```py
>>> sympify('x!')
factorial(x)
>>> sympify('0.[3]')
1/3
```

I would suggest a deprecation warning, and eventually an error, when an expression uses these extensions, saying to use `parse_expr` instead. 

The motivations for making this change are:

- It would be cleaner if `sympify()` only parses valid Python syntax, and all extensions go through `parse_expr`.
- `sympify()` has no option to disable these transformations, but with `parse_expr()` you have full control over what transformations are used, including adding additional ones like implicit multiplication. 

sympify() also has the ability to parse `^` as exponentiation, which unlike these other ones is controlled by a flag. So it might be harder to justify removing it. 

What do people think? Is this a good idea? 
