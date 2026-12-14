# 8192: Should have a `BooleanSymbol` type (or something like it)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8192](https://github.com/sympy/sympy/issues/8192) |
| **State** | open |
| **Labels** | `Needs Decision`, `logic` |
| **Opened** | 2014-10-03 |
| **Updated** | 2014-10-05 |

## Body

For codegen, and lots of other things too, it'd be nice to have a symbol that _is_ a boolean. Currently only expressions can be `Boolean`, what the leaf nodes are can be anything. Ideally there'd be a symbolic type that can only be `True` or `False`, not `1` or `Derivative` or whatever.

```
>>> a, b = symbols('a, b')
>>> And(a + b, b)        # What does this even mean?
>>> And(1, 3)              # SymPy says non-zero is truthy
True
>>> a.is_Boolean
False
>>> And(a + b, b).is_Boolean
True
```

Ideal case:

```
>>> a, b = symbols('a, b', boolean=True)
>>> And(a + b, b)
Some_error_about_can't_add_booleans
>>> And(1, 3)
Some_error_about_integers_aren't_booleans
>>> a.is_boolean
True
>>> And(a + b, b).is_boolean
True
```

In the above "ideal" example, `boolean` is an assumption. Could also just have a `Boolean` type, that acts as a `Symbol` would, but can only be `True` or `False`. I can see pros/cons of either method. People that know more about this than me probably have better opinions. Thoughts?

Related issue: #5355

