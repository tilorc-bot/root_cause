# 8150: The expectation of Bin(n, 1/2)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8150](https://github.com/sympy/sympy/issues/8150) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2014-09-30 |
| **Updated** | 2019-03-24 |

## Body

This is related to #8128 (and perhaps obsoletes it).

I've expected that the expectation of a binomial random variables with n trials (n is a positive integer symbol) and success probability 1/2 will have expectation n/2. However, trying to calculate it raises the following:

``` pytb
Traceback (most recent call last):
  File "<ipython-input-19-d6702db5f9ba>", line 1, in <module>
    E(b)
  File "sympy/stats/rv.py", line 573, in expectation
    result = pspace(expr).integrate(expr)
  File "sympy/stats/frv.py", line 269, in integrate
    rvs = rvs or self.values
  File "sympy/stats/rv.py", line 151, in values
    return frozenset(RandomSymbol(self, sym) for sym in self.domain.symbols)
  File "sympy/stats/frv.py", line 318, in domain
    return SingleFiniteDomain(self.symbol, self.distribution.set)
  File "sympy/stats/frv.py", line 187, in set
    return list(self.dict.keys())
  File "sympy/core/cache.py", line 93, in wrapper
    retval = func(*args, **kwargs)
  File "sympy/stats/frv_types.py", line 196, in dict
    binomial(n, k) * p**k * (1 - p)**(n - k)) for k in range(0, n + 1))
  File "sympy/core/expr.py", line 180, in __int__
    r = self.round(2)
  File "sympy/core/expr.py", line 3022, in round
    raise TypeError('%s is not a number' % x)
TypeError: n + 1 is not a number
```

The thing is that whenever the expectation is known (such as in the case of binomial distribution), I believe it should be returned without integrating the probability space. This works like that with Bernoulli distribution that has a symbol as its only parameter (I checked expectation and variance).

