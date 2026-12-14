# 27349: IndexError on Variance of Sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27349](https://github.com/sympy/sympy/issues/27349) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2024-12-06 |
| **Updated** | 2025-01-31 |

## Body

Sympy 1.13.3
Python 3.12.1

``` python
from sympy.stats import Poisson, Normal
from sympy.stats import variance as var
from sympy.stats.rv import RandomSymbol

A = RandomSymbol('A')
B = Normal('R', 1, 1)

print(var(A))
# Variance(A)
print(var(B))
# 1
print(var(A + B))
# IndexError
```

Expected output is `Variance(A) + 1`.  I also see the same behavior for expectation of product.

<details><summary>Traceback</summary>
<p>

```
>>> %run /tmp/symp.py
Variance(A)
1
---------------------------------------------------------------------------
IndexError                                Traceback (most recent call last)
File /tmp/symp.py:14
     12 print(var(B))
     13 # Variance(B)
---> 14 print(var(A + B))
     15 # IndexError

File ~/miniconda3/lib/python3.12/site-packages/sympy/stats/rv_interface.py:76, in variance(X, condition, **kwargs)
     53 def variance(X, condition=None, **kwargs):
     54     """
     55     Variance of a random expression.
     56 
   (...)
     74     p*(1 - p)
     75     """
---> 76     if is_random(X) and pspace(X) == PSpace():
     77         from sympy.stats.symbolic_probability import Variance
     78         return Variance(X, condition)

File ~/miniconda3/lib/python3.12/site-packages/sympy/stats/rv.py:657, in pspace(expr)
    655         return rv.pspace
    656 # Otherwise make a product space
--> 657 return IndependentProductPSpace(*[rv.pspace for rv in rvs])

File ~/miniconda3/lib/python3.12/site-packages/sympy/stats/rv.py:399, in IndependentProductPSpace.__new__(cls, *spaces)
    397 rs_space_dict = {}
    398 for space in spaces:
--> 399     for value in space.values:
    400         rs_space_dict[value] = space
    402 symbols = FiniteSet(*[val.symbol for val in rs_space_dict.keys()])

File ~/miniconda3/lib/python3.12/site-packages/sympy/stats/rv.py:214, in PSpace.values(self)
    212 @property
    213 def values(self):
--> 214     return frozenset(RandomSymbol(sym, self) for sym in self.symbols)

File ~/miniconda3/lib/python3.12/site-packages/sympy/stats/rv.py:218, in PSpace.symbols(self)
    216 @property
    217 def symbols(self):
--> 218     return self.domain.symbols

File ~/miniconda3/lib/python3.12/site-packages/sympy/stats/rv.py:206, in PSpace.domain(self)
    204 @property
    205 def domain(self):
--> 206     return self.args[0]

IndexError: tuple index out of range
```

</p>
</details> 
