# 24582: Support for CSE in `lambdify` when an expression has already been CSE'd

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24582](https://github.com/sympy/sympy/issues/24582) |
| **State** | open |
| **Labels** | `CZI: Codegen/Biomech`, `utilities.lambdify` |
| **Opened** | 2023-01-24 |
| **Updated** | 2023-02-14 |

## Body

Consider the following example:

```python
>>> from sympy import symbols, exp, sin, cse, lambdify
>>> x1, x2 = symbols('x1 x2')
>>> y_expr = (x1/x2 + sin(x1/x2) - exp(x2))*(sin(x1/x2) - exp(x2))
>>> y_cse = cse(y_expr)
>>> y_cse
([(x0, exp(x2)), (x3, x1/x2), (x4, sin(x3))], [(-x0 + x4)*(-x0 + x3 + x4)])
```

If one then wants to lambdify `y_expr` and use CSE, one is currently unable to reuse `y_cse` and is forced to do:

```python
>>> y_callable = lambdify([x1, x2], y_expr, cse=True)
```

One option would be allow CSE pairs to be passed to the `cse` kwarg of `lambdify` so that one can use:

```python
>>> y_callable = lambdify([x1, x2], y_cse[1][0], cse=y_cse[0])
```

This would require a trivial change to `lambdify`, and would not result in any breaking behaviour. The [current implementation](https://github.com/sympy/sympy/blob/26f7bdbe3f860e7b4492e102edec2d6b429b5aaf/sympy/utilities/lambdify.py#L856-L862) enters the `else` block in this instance (due to the `cse` argument being neither equal to `False` nor callable).

However, having to slice up the tuple-of-lists returned by the `cse` function call isn't clean. An alternative could be to introduce a new data type that mimics the current tuple-of-lists returned by the `cse` function:

```python
class CseExpr(tuple):

    @classmethod
    def from_expr_and_mapping(cls, exprs, mapping):
        # Better error handling almost certainly needed
        if not isinstance(exprs, list):
            exprs = [exprs]
        # Do the pairs in `mapping` need topological sorting?
        return cls((list(mapping.items()), expr))

    @property
    def cses(self):
        return self[0]

    @property
    def exprs(self):
        # Could argue that a `list` should still be returned here
        if len(self[1]) == 1:
            return self[1][0]
        return self[1]

    def cse_mapping(self):
        return dict(self.cses)
```

The `cse` function could return an instance of `CseExpr`. One could also be created by:

```python
>>> y_cse_expr = CseExpr(y_cse)
>>> y_cse_expr
([(x0, exp(x2)), (x3, x1/x2), (x4, sin(x3))], [(-x0 + x4)*(-x0 + x3 + x4)])
```

This could then be passed to `lambdify` using:

```python
>>> y_callable = lambdify([x1, x2], y_cse_expr.exprs, cse=y_cse_expr.cses)
```

Alternatively, `lambdify` could be modified to directly handle `CseExpr` objects like:

```python 
y_callable = lambdify([x1, x2], y_cse_expr)  # Unclear what the `cse` kwarg would do in this case
```

Another place where this would be beneficial is when one wants to define a set of mappings between symbols and equations. Consider:

```python
>>> u, w = symbols('u, w')
>>> u_expr = x1/x2
>>> w_expr = sin(u) - exp(x2)
>>> z_expr = (u + w) * w
```

This pattern is useful in instances where large expressions are being constructed, but there is no real benefit of ever seeing the "true" fully-substituted expression in full. If the expressions can remain as a system of symbols-to-expressions then this would significantly save computation during codegen workflows where effort is wasted constructing large expressions trees that are only going to be CSE'd again shortly after. With `CseExpr`, one could then do:

```python
>>> z_cse_expr = CseExpr.from_exprs_and_mapping(z_expr, {u: u_expr, w: w_expr})
>>> z_cse_expr
([(u, x1/x2), (w, -exp(x2) + sin(u))], [w*(u + w)])
```

This could then be passed to `lambdify` itself.

Feedback on these ideas would be greatly appreciated before I begin constructing a PR.
