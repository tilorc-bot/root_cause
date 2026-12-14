# 30688: track condition on denominators introduced during `reduce_inequalities`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30688](https://github.com/sympy/sympy/issues/30688) |
| **State** | open |
| **Labels** | `solvers.inequalities` |
| **Opened** | 2026-10-06 |
| **Updated** | 2026-10-08 |

## Body

In `reduce_inequalities` there is a test that any factor to be removed from one side of an ordered relational must have the sign as not registering None for both positive and negative. So that prevents division by `y` in 
```python
>>> solve(x*y<1,x)
x*y < 1
```
But it allows it for the case
```python
>>> var('x y')
(x, y)
>>> reduce_inequalities(Ge(x**2*y + y, 1),y)
(-oo < y) & (y <= 1/(x**2 + 1))
```
because all symbols were replaced with real values at the outset.

This raises two issues: 
1) why assume symbols must be real
2) fix the divisor suitability test

If instead of testing that divisor `a` not given None for both positive and negative checks we change it to
```python
if (a.is_zero is not False or
        ie.rel_op not in ('!=', '==') and
        a.is_positive is not True and
        a.is_negative is not True):
    e = ef
    a = S.One
```
or (I think clearer)
```python
can_divide = (
    a.is_zero is False and
    (
        ie.rel_op in ('!=', '==') or
        a.is_positive is True or
        a.is_negative is True
    )
)

if not can_divide:
    e = ef
    a = S.One
```

Then master gives
```
>>> reduce_inequalities(Ge(x**2*y + y, 1),y)
y*(x**2 + 1) >= 1
```
*But* I suspect that the expectation of `reduce_inequalities` is that it would isolate the symbol of interest and append conditions for which it was found. So the better thing to do, perhaps, is to solve with conditions:

```
(((x**2 + 1 > 0) & (y >= 1/(x**2 + 1))) |
((x**2 + 1 < 0) & (y <= 1/(x**2 + 1)))) & Ne(x**2+1,0)
```
With further resolution/reduction, could give `(y >= 1/(x**2 + 1)) & Ne(x, I) & Ne(x, -I)`. If `reduce_inequalities` does not do this then perhaps a layer above that should handle it like `solve_inequalites`?

cf #25627
