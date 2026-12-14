# 23575: better support for series of generating function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23575](https://github.com/sympy/sympy/issues/23575) |
| **State** | open |
| **Labels** | `Could Close`, `series` |
| **Opened** | 2022-06-04 |
| **Updated** | 2022-06-22 |

## Body

I am not aware of a special method in SymPy to expand `1/(1 - x**e1)/(1-x**e2)/.../(1-x**en)/(1-x**(a*e1*e2*...*en)`. Series does not detect this special case and times increase dramatically as the number of terms requested is increased. Something like the following might be added to handle this case. This would make working with a generating function in combinatorics much more doable (e.g. in the classroom):
```python
def gseries(*e, n=100):
    """return series expansion to order n at 0 of 1/Mul(*[(1-x**i) for
    i in (e1, e2, e3, ..., G)]) where ei | G.

    Examples
    ========

    >>> from sympy import series, Mul
    >>> from sympy.abc import x
    >>> Mul(*[1 - x**i for i in (1, 2, 6)])
    (1 - x)*(1 - x**2)*(1 - x**6)
    >>> series(1/_, n=8)
    1 - x - x**2 + x**3 - x**6 + x**7 + O(x**8)
    >>> _ - gseries(1, 2, 6, n=8)
    O(x**8)
    """
    from sympy.abc import x
    from sympy import Poly, Mul, Add, quo, expand
    k = max(e)
    assert not any(k%i for i in e)
    d = [1 - x**i for i in sorted(e)]
    lcm = d[-1]
    m = len(e)
    num = Poly(Mul(*[quo(lcm, di) for di in d])).as_expr()
    den = Add(*[binomial(m-1+i,i)*x**(k*i) for i in range(n//k + 1)])
    a = expand(num*den).args
    ex = Add(*[i for i in a if i.is_Number or i.as_independent(x)[1].as_base_exp()[1] < n])
    return ex
```
Here were some timing results for the [making change generator](https://math.stackexchange.com/questions/15521/making-change-for-a-dollar-and-other-number-partitioning-problems):
```console
gseries(1,5,10,25,50,n=n)
n   time/s
10, 1.29
20, 0.04
30, 0.08
40, 0.07
50, 0.56
60, 0.18
70, 0.1
80, 0.08
90, 0.05

series(1/Mul(*[(1-x**i) for i in (1,5,10,25,50)]),n=n)
10, 0.54
20, 0.74
30, 1.79
40, 4.18
50, 8.33
60, 25.58
70, 36.88
```
