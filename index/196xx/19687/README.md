# 19687: Sum.doit() doesn't work with Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19687](https://github.com/sympy/sympy/issues/19687) |
| **State** | open |
| **Labels** | `concrete`, `functions.elementary.piecewise` |
| **Opened** | 2020-07-02 |
| **Updated** | 2021-08-22 |

## Body

While working on #8150 as:
```python
>>> from sympy.stats import *
>>> from sympy import symbols, Sum, binomial
>>> n, x = symbols('n x', positive=True, integer=True)
>>> B = Binomial('B', n, S(1)/2)
>>> density(B)(x)
Piecewise((2**(-x)*2**(-n + x)*binomial(n, x), Contains(x, Integers) & (n >= x)), (0, True))
>>> E(B)
Sum(Piecewise((2**(-_k)*2**(_k - n)*_k*binomial(n, _k), _k <= n), (0, True)), (_k, 0, n))
>>> E(B).doit()  # I expect this to be n/2
Sum(Piecewise((2**(-_k)*2**(_k - n)*_k*binomial(n, _k), _k <= n), (0, True)), (_k, 0, n))
```

By taking the expression out of Piecewise it worked as follows:
```python
>>> Sum(2**(-x)*2**(x - n)*x*binomial(n, x), (x, 0, n))
Sum(2**(-x)*2**(-n + x)*x*binomial(n, x), (x, 0, n))
>>> Sum(2**(-x)*2**(x - n)*x*binomial(n, x), (x, 0, n)).doit()
2**(-n)*2**(n - 1)*factorial(n)/factorial(n - 1)
>>> Sum(2**(-x)*2**(x - n)*x*binomial(n, x), (x, 0, n)).doit().simplify() # This the expected answer
n/2
```
Hence, I expect that `E(B).doit() == n/2`
