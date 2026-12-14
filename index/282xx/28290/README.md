# 28290: use of apart in summation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28290](https://github.com/sympy/sympy/issues/28290) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2025-08-05 |
| **Updated** | 2025-08-07 |

## Body

In eval_sum_symbolic and eval_sum_direct there is an attempt to break a rational function into a sum of rational terms with
```python
    try:
        f = apart(f, i)
    except PolynomialError:
        pass
```

If `f` is multivariate this fails even though simple expansion could succeed. For example:

```python
f = (x**2 + y)/(x**2*(x + 2)*(x + 4))
>>> summation(f:= (x**2 + y)/(x**2*(x + 2)*(x + 4)),(x,1,oo))
-oo*y + pi**2*y/48 + oo*(-y/32 - 1/2) + oo*(y/8 + 1/2)
>>> sum(summation(i,(x,1,oo)) for i in f.expand().args)
y*(-47/384 + pi**2/48) + 7/24
```
