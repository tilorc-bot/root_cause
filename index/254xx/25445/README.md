# 25445: Poly.unit: AttributeError: 'DMP' object has no attribute 'unit'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25445](https://github.com/sympy/sympy/issues/25445) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-29 |
| **Updated** | 2023-07-29 |

## Body

When running the below code I get an attribute error:
```python
x = symbols("x")
Poly(x, x, domain=FF(7)).unit
```

```python
Traceback (most recent call last):
  File "...", line 110, in test_divpoly
    divpoly(self.secp128r1.curve, 11, 1)
  File "...", line 163, in divpoly
    Poly(x, x, domain=FF(7)).unit
  File "sympy/polys/polytools.py", line 441, in unit
    return self.new(self.rep.unit(self.rep.lev, self.rep.dom), *self.gens)
                    ^^^^^^^^^^^^^
AttributeError: 'DMP' object has no attribute 'unit'
```

It appears the `unit` property on the `Poly` class is broken because the internal representations do not have the API.
The `zero` and `one` properties work, as they call the internal rep API and it has those methods. This was highlighted
in a previous version of the function:
https://github.com/sympy/sympy/blob/4bf9e366382ca8be8b968cddbc429282d988c69a/sympy/polys/polytools.py#L568-L571

The comment got lost at some point. It is not clear to me what the method should do for multivariate polynomials, so just dropping it seems the best. It is broken for a long time anyway.
