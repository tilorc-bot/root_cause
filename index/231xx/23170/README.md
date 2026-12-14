# 23170: Safe parsing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23170](https://github.com/sympy/sympy/issues/23170) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2022-02-26 |
| **Updated** | 2022-02-28 |

## Body

SymPy should have a new `parse` function, designed to be safe.

**NOTE:** This is separate from the issue (#10805) of trying to remove `eval` from `sympify`.
Eventually this could play a role in a solution there, but for now it should be seen as independent.
Thus, there is no issue of backwards compatibility here.

As described [here](https://github.com/sympy/sympy/issues/10805#issuecomment-1048324846), the new `parse` function would be an alternative to `sympify`, designed to serve

> use-cases like having a website where someone types in an expression and the backend uses sympy to do some calculations. SymPy is not usable in that context right now. Most people who want to do something like this only want a tiny fraction of what is in the SymPy namespace.


## Proposed mechanism

We could use a custom AST node visitor like the one in #23147.
It should not support any more features of the Python language than absolutely necessary.

This allows us to parse the basic Python syntax in which SymPy expressions are written, while:

* blocking any callables except those on an explicit whitelist, and
* blocking calls unless the arguments are of expected types.

Thus, a whitelist might look something like (copied from [here](https://github.com/sympy/sympy/issues/10805#issuecomment-1048061760)):

```python
functions = {
    # The cos function can be called with a single Expr argument.
    'cos': (sympy.cos, (Expr,)),
    ...
}
```


## Whitelisted callables

What goes on the whitelist, and how can it grow over time?

As discussed [here](https://github.com/sympy/sympy/issues/10805#issuecomment-1048351065),

> We can provide multiple stable sets of functions e.g.:

```python
from sympy.parsing import parse, elementary_function, special_functions
functions = elementary_functions | special_functions
expression = parse(string, functions=functions)
```

> We should start though from a limited set that is known to be useful and safe. That should be the default. The provided sets of functions for users to use should be stable across versions but it should also be possible for them to add their own like

```python
functions = elementary_functions | {'erf':sympy.erf}
```

