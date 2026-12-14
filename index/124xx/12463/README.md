# 12463: dummify argument in lambdify should be smarter

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12463](https://github.com/sympy/sympy/issues/12463) |
| **State** | open |
| **Labels** | `Easy to Fix`, `codegen`, `utilities.lambdify` |
| **Opened** | 2017-03-30 |
| **Updated** | 2026-03-30 |

## Body

The default option in `lambdify` is dummy=True, which is handles names that aren't valid Python identifiers, like functions, or symbols with weird symbols in them. 

However, this option breaks introspection for the lambdified function.

```py
>>> x, y = symbols('x, y')
>>> f = lambdify((x, y), x + y**2)
>>> help(f)
```

Shows

```
Help on function <lambda> in module numpy:

<lambda> lambda _Dummy_123, _Dummy_124
    Created with lambdify. Signature:

    func(x, y)

    Expression:

    x + y**2
```

Whereas with 

```py
>>> f = lambdify((x, y), x + y**2, dummify=False)
>>> help(f)
```

you get

```
Help on function <lambda> in module numpy:

<lambda> lambda x, y
    Created with lambdify. Signature:

    func(x, y)

    Expression:

    x + y**2
```

I think the default should be to dummify only if the names are not valid Python identifiers. 
