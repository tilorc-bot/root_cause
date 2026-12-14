# 21494: deprecate `expr_free_symbols`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21494](https://github.com/sympy/sympy/issues/21494) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `core` |
| **Opened** | 2021-05-20 |
| **Updated** | 2021-10-14 |

## Body

This is a general property that was added to solve a very
specific problem but it adds a layer of abstraction that is
not necessary in general.

1. objects that have structural "non-expression" nodes already
   allow one to focus on on the expression node if desired, e.g.
```python
   >>> Derivative(f(x), x).expr
   f(x)
```
   introduction of this property encourages imprecise thinking
   when requesting free_symbols since it allows one to get
   symbols from a specific node of an object without specifying
   the node

2. it incorrectly added the property to AtomicExpr so numbers
   are returned as expr_free_symbols
```python
   >>> S(2).expr_free_symbols
   2
```
3. the application of the concept was misapplied to define
   Subs.expr_free_symbols: it added in expr_free_symbols of
   the point but the point is a Tuple so nothing was added

4. it is not used anywhere else in the code base except in the
   context of differentiating a Subs object which suggests that
   it is not something of general use, this is also confirmed by
   the fact that,

5. it was added without specific tests except for test of the
   derivatives of the Subs object for which it was introduced

