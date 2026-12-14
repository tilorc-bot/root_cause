# 11577: cse improvement possibilities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11577](https://github.com/sympy/sympy/issues/11577) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2016-09-02 |
| **Updated** | 2021-08-27 |

## Body

The better results are listed as comments in the following:

``` python
def test():
    def check(eq):
        from sympy.core.function import count_ops
        r, c = cse(eq)
        assert eq.count_ops() >= \
            len(r) + sum([i[1].count_ops() for i in r]) + \
            count_ops(c)

    eq = x**5*y**2 + x**5*y + x**5
    assert cse(eq) == (
        [(x0, x**4), (x1, x*y)], [x**5 + x0*x1*y + x0*x1]) 
        # ([(x0, x**5*y)], [x0*y + x0 + x**5]) or 
        # ([(x0, x**5)], [x0*y**2 + x0*y + x0])
    check(eq)

    eq = x**2/(y + 1)**2 + x/(y + 1)
    assert cse(eq) == (
        [(x0, y + 1)], [x**2/x0**2 + x/x0])
        # ([(x0, x/(y + 1))], [x0**2 + x0])
    check(eq)
```

