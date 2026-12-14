# 26380: Relational simplification isn't necessarily simplification of its arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26380](https://github.com/sympy/sympy/issues/26380) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-21 |
| **Updated** | 2024-03-21 |

## Body

Consider:

```py
dx = sympy.Symbol("dx", positive=True)
dy = sympy.Symbol("dy", positive=True)
r0 = sympy.Symbol("r0", positive=True)
r1 = sympy.Symbol("r1", positive=True)
r3 = sympy.Symbol("r3", positive=True)
```

And we create this expression:

```py
e = (r0 + r1)*(dx*(dx - dy*r3) + dy*(dx*r3 + dy))
```

Now it turns out that in order for sympy to prove that this expression is different from zero, we'd better do an expansion, which transforms the expression into a sum of positive terms:
```py
assert sympy.StrictGreaterThan(e, 0).expand() # OK
```

Whereas the simplification, whose goal is to reduce the length of the expression, leads to a shorter LHS but an unprovable relational, causing the overall relational expression to not be simplified.

I'm sorry I'm not proposing a general strategy, this is mostly to leave breadcrumbs around.
