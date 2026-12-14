# 14588: Simplification for multiplication theorem of gamma function not performed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14588](https://github.com/sympy/sympy/issues/14588) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-04-01 |
| **Updated** | 2019-02-26 |

## Body

The docstring for `gammasimp` reads:
```
    Then the following two steps are performed.

    1. Reduce the number of gammas by applying the reflection theorem
       gamma(x)*gamma(1-x) == pi/sin(pi*x).
    2. Reduce the number of gammas by applying the multiplication theorem
       gamma(x)*gamma(x+1/n)*...*gamma(x+(n-1)/n) == C*gamma(n*x).
```

For point 1, `simplify` and `gammasimp` both give consistent results:
```python
In [1]: gammasimp(gamma(p)*gamma(1-p))
Out[1]: pi/sin(pi*p)

In [2]: (gamma(p)*gamma(1-p)).simplify()
Out[2]: pi/sin(pi*p)
```

For point 2 (with `n=2`), `simplify` is not able to apply the reduction:
```python
In [3]: gammasimp(gamma(p)*gamma(p+S(1)/2))
Out[3]: 2*sqrt(2)*2**(-2*p - 1/2)*sqrt(pi)*gamma(2*p)

In [4]: (gamma(p)*gamma(p + S(1)/2)).simplify()
Out[4]: gamma(p)*gamma(p + 1/2)
```
