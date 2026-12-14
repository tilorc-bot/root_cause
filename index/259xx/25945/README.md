# 25945: [feat] divide function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25945](https://github.com/sympy/sympy/issues/25945) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2023-12-01 |
| **Updated** | 2023-12-05 |

## Body

`apart` does not quite do what I am sometimes wanting to do with an expression: just write `p/q` as `w + r/q`. If the expression is univarite then `apart` works, but if it is not, an error is raised.

```python
>>> eq = (x**2+2*y*x-y)/(x-2)
...
NotImplementedError: multivariate partial fraction decomposition

>>> divide = lambda x: (d:=div(*(p:=x.as_numer_denom())))[0]+d[1]/p[1]
>>> divide(eq)
x + 2*y + 2 + (3*y + 4)/(x - 2)
```

Such a function would round-trip with `together` so that `divide(together(divide(eq))) == eq`

After some testing, something more like this might be the direction to go:
```python
def divide(e):
    """
    >>> divide((x**4+2*x+y)/(y-1)/(x-1)/x)
    (x**2 + x + 1)/(y - 1) + 3/((x - 1)*(y - 1)) + y/(x*(x - 1)*(y - 1))

    >>> divide((x**2+2*x+y)/(y-1)/(x-1)/z)
    (x + 3)/(z*(y - 1)) + (y + 3)/(z*(x - 1)*(y - 1))

    >>> divide(((x**2+2*x+y**2)*(x-1))/y/(x-2)/z/x)
    (x + 3)/(y*z) + (y**2 + 4)/(y*z*(x - 2)) - y/(x*z*(x - 2))
    """
    n, d = e.as_numer_denom()
    d = factor(d)
    dargs = Mul.make_args(d)
    r = []
    skip = []
    for d in dargs:
        ni, ri = div(n, d)
        if not ni:
            skip.append(d)
            continue
        r.append(ri)
        r = [i/d for i in r]
        n = ni
    d = Mul(*skip)
    return n/d + sum([i/d for i in r])
```
Here is a 3rd iteration where now a potential definition of what is happening is apparent: the expression is being split into a sum of rational expressions wherein neither numerator nor denominator have symbols in common (when the recursive version is run).
```python
def divide(e, recurse=True):
    """
    >>> eq = (x**4+2*x+y)/(y-1)/(x-1)/x
    >>> divide(eq)
    (x**2 + x + 1)/(y - 1) + 3/((x - 1)*(y - 1)) + 1/(x*(x - 1)) + 1/(x*(x - 1)*(y - 1))
    >>> divide(eq, False)
    (x**2 + x + 1)/(y - 1) + 3/((x - 1)*(y - 1)) + y/(x*(x - 1)*(y - 1))

    >>> eq = (x**2+2*x+y)/(y-1)/(x-1)/z
    >>> divide(eq)
    (x + 3)/(z*(y - 1)) + 1/(z*(x - 1)) + 4/(z*(x - 1)*(y - 1))
    >>> divide(eq, False)
    (x + 3)/(z*(y - 1)) + (y + 3)/(z*(x - 1)*(y - 1))

    >>> eq = ((x**2+2*x+y**2)*(x-1))/y/(x-2)/z/x
    >>> divide(eq)
    y/(z*(x - 2)) + (x + 3)/(y*z) + 4/(y*z*(x - 2)) - y/(x*z*(x - 2))
    >>> divide(eq, False)
    (x + 3)/(y*z) + (y**2 + 4)/(y*z*(x - 2)) - y/(x*z*(x - 2))

    >>> eq = (x**2+y)/(x+1)/y-2
    >>> divide(eq)
    -2 + 1/(x + 1) + (x - 1)/y + 1/(y*(x + 1))
    >>> divide(eq, False)
    x**2/(y*(x + 1)) - 2 + 1/(x + 1)
    """
    if len(e.free_symbols) == 1:
        return apart(e)
    n, d = e.as_numer_denom()
    d = factor(d)
    dargs = Mul.make_args(d)
    r = []
    skip = []
    for d in dargs:
        # quo(x-2*y**2-y,y) = 0 while
        # quo(y-2*x**2-x,x) = -2x - 1 but if you include the gen in the first
        # then quo(x-2*y**2-y,y,y) = -2*y - 1
        # so that's why the free symbols of d are included
        ni, ri = div(n, d, *d.free_symbols)
        if not ni:
            skip.append(d)
            continue
        r.append(ri)
        r = [i/d for i in r]
        n = ni
    d = Mul(*skip)
    _r = []
    if recurse:
        for i in r:
            ni, di = fraction(i)
            r = ni/d/di
            if (di.free_symbols | d.free_symbols) & i.free_symbols:
                _r.extend(Add.make_args(divide(r)))
            else:
                _r.append(r)
    else:
        _r = [i/d for i in r]
    return n/d + sum(_r)
```
Asked about this form [here on MSE](https://math.stackexchange.com/questions/4818467/is-there-a-special-name-for-symbolic-ratios-that-share-no-common-symbol-in-numer)
