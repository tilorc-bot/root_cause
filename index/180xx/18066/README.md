# 18066: Deprecate string fallback in sympify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18066](https://github.com/sympy/sympy/issues/18066) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `core.sympify` |
| **Opened** | 2019-12-17 |
| **Updated** | 2020-09-22 |

## Body

Currently if everything else fails in sympify(), it takes `str(expr)` and tries to parse it. We should deprecate and remove this feature. It is problematic for a few reasons:

- It can affect performance in major ways. See for instance https://github.com/sympy/sympy/issues/18056 and https://github.com/sympy/sympy/issues/15416 where it's caused up to 100x slowdowns. The issue is that whenever a function, and hence sympify is passed something it doesn't know how to sympify, for instance, a Python function type, it passes the string to parse_expr. This is significantly slower than the direct conversions that happen by default. This occurs specifically whenever `sympify()` is used in library code instead of `_sympify()` (or equivalently `sympify(strict=True)`), but presently this is done a lot. We should ultimately stop using strict=True in library code, but this is a harder change to make.

- It can cause security issues, since strings are evaled, and objects can return whatever string they want in their `__repr__`. See also https://github.com/sympy/sympy/pull/12524.

- It really isn't very useful to begin with. Just because an object's string form can be parsed into a SymPy expression doesn't mean it should be parsed that way. This is usually correct for custom numeric types, but an object's repr could be anything. For instance, if the string form of an object looks like a valid Python identifier, it will parse as a Symbol.

There are plenty of ways to make custom objects work inside of sympify(). 

- Firstly, if an object is intended to work alongside other SymPy expressions, it should subclass from Basic (or Expr). If it does, sympify() will just return it unchanged because it will already be a valid SymPy object.

- For objects that you control, you can add the `_sympy_` method. The [sympify docstring](https://docs.sympy.org/latest/modules/core.html#sympy.core.sympify.sympify) has an example of this.

- For objects that you don't control, you can add a custom converter to the `sympy.core.sympify.converter` dictionary (the docstring also has an example of this).


