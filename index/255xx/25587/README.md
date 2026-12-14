# 25587: revisit Piecewise auto-simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25587](https://github.com/sympy/sympy/issues/25587) |
| **State** | open |
| **Labels** | `core.relational`, `functions.elementary.piecewise` |
| **Opened** | 2023-08-24 |
| **Updated** | 2023-08-24 |

## Body

Consider the following two Piecewise expresions: one with mostly nonstrict relationships:
```python
p1 = Piecewise(
(nan, x <= 0), 
(20*x - 3*(x - 6)**2/2 - 176, (x >= 0) & (x >= 2) & (x>= 4) & (x >= 6) & (x < 10)), 
(100 - 26*x, (x >= 0) & (x >= 2) & (x >= 4) & (x < 10)), 
    (16*x - 3*(x - 6)**2/2 - 176, (x >= 2) & (x >= 4) & (x >= 6) & (x < 10)), 
    (100 - 30*x, (x >= 2) & (x >= 4) & (x < 10)), 
(30*x - 3*(x - 6)**2/2 - 196, (x>= 0) & (x >= 4) & (x >= 6) & (x < 10)), 
(80 - 16*x, (x >= 0) & (x >= 4) & (x <10)), 
    (26*x - 3*(x - 6)**2/2 - 196, (x >= 4) & (x >= 6) & (x < 10)), 
    (80 - 20*x, (x >= 4) & (x < 10)), 
(40*x - 3*(x - 6)**2/2 - 256, (x >= 0) & (x >= 2) & (x >= 6) & (x < 10)), 
(20 - 6*x, (x >= 0) & (x >= 2) & (x < 10)), 
    (36*x - 3*(x - 6)**2/2 - 256, (x >= 2) & (x >= 6) & (x < 10)), 
    (20 - 10*x, (x >= 2) & (x < 10)), 
(50*x - 3*(x - 6)**2/2 - 276, (x >= 0) & (x >= 6) & (x < 10)), 
(4*x, (x >= 0) & (x < 10)), 
    (46*x - 3*(x - 6)**2/2 - 276, (x >= 6) & (x < 10)), 
    (0, x < 10), 
(nan,True))

p2 = Piecewise(
(nan, x <= 0), 
(20*x - 3*(x - 6)**2/2 - 176, (x > 0) & (x > 2) & (x> 4) & (x > 6) & (x < 10)), 
(100 - 26*x, (x > 0) & (x > 2) & (x > 4) & (x < 10)), 
    (16*x - 3*(x - 6)**2/2 - 176, (x > 2) & (x > 4) & (x > 6) & (x < 10)), 
    (100 - 30*x, (x > 2) & (x > 4) & (x < 10)), 
(30*x - 3*(x - 6)**2/2 - 196, (x> 0) & (x > 4) & (x > 6) & (x < 10)), 
(80 - 16*x, (x > 0) & (x > 4) & (x <10)), 
    (26*x - 3*(x - 6)**2/2 - 196, (x > 4) & (x > 6) & (x < 10)), 
    (80 - 20*x, (x > 4) & (x < 10)), 
(40*x - 3*(x - 6)**2/2 - 256, (x > 0) & (x > 2) & (x > 6) & (x < 10)), 
(20 - 6*x, (x > 0) & (x > 2) & (x < 10)), 
    (36*x - 3*(x - 6)**2/2 - 256, (x > 2) & (x > 6) & (x < 10)), 
    (20 - 10*x, (x > 2) & (x < 10)), 
(50*x - 3*(x - 6)**2/2 - 276, (x > 0) & (x > 6) & (x < 10)), 
(4*x, (x > 0) & (x < 10)), 
    (46*x - 3*(x - 6)**2/2 - 276, (x > 6) & (x < 10)), 
    (0, x < 10), 
(nan,True))

>>> [len(i.args) for i in (p1,p2)]
[18, 10]
```
Notice that in p1 there is no collapsing of redundant args (the ones that are indented). This leads to a spurious "0 expression" near the end that prevents solve from solving this expression for `x = 10/3`.

If simple univariate clauses like `(x > 0) & (x > 6) & (x < 10)` would auto-simplify to `(x > 6) & (x < 10)` this would help. Is that too much automatic evaluation, however?

Also, I see that boolalg.simplify_univariate and piecewise.piecewise_simplify_arguments have some overlap and one can perhaps use the other.
