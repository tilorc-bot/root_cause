# 8039: implemented_functions of same name return same hash

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8039](https://github.com/sympy/sympy/issues/8039) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2014-09-15 |
| **Updated** | 2019-03-24 |

## Body

The `implemented_function` function returns an instance of `UndefinedFunction`, with the implementation stored in a dynamically created `_imp_` method. In reality, this should probably be a type itself. As the `_imp_` is not one of the `args`, weird things can happen:

```
>>> f1 = implemented_function('f', Lambda((a, b, c), a + b + c))
>>> f2 = implemented_function('f', Lambda((a, b, c), 0))
>>> f1 == f2
True
>>> f1(a, b, c) == f2(a, b, c)
True
>>> hash(f1(a, b, c)) == hash(f2(a, b, c))
True
```

For things like codegen, where this method is used for printing (rather than the function name `f`), this will produce different results. Further, for any operation that's cached, calling with a different implemented function with same name string, and args will give the wrong result:

```
>>> ccode(3*f1(a, b, c)**2)
'3*pow(a + b + c, 2)'
>>> ccode(3*f2(a, b, c)**2)
'3*pow(a + b + c, 2)'
```

