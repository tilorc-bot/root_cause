# 16983: Expectation of PERT RV is taking forever

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16983](https://github.com/sympy/sympy/issues/16983) |
| **State** | open |
| **Labels** | `integrals`, `stats` |
| **Opened** | 2019-06-06 |
| **Updated** | 2019-06-06 |

## Body

I have the following implementation of PERT distribution (see PR (https://github.com/sympy/sympy/pull/16970) and https://github.com/sympy/sympy/pull/16970#discussion_r290782910)
```python3
class PERTDistribution(SingleContinuousDistribution):
    _argnames = ('a', 'b', 'c')

    @property
    def set(self):
        return Interval(self.a, self.c)

    @staticmethod
    def check(a, b, c):
        _value_check((b > a, b < c),
            "Parameter b must be in range (%s, %s). b = %s"%(a, c, b))
        _value_check((a < c),
            "Parameter a must be less than Parameter c. a = %s, c = %s"%(a, c))

    def pdf(self, x):
        a, b, c = self.a, self.b, self.c
        alpha = (4*b + c - 5*a)/(c - a)
        beta = (5*c - a - 4*b)/(c - a)
        num = (x - a)**(alpha - 1)*(c - x)**(beta - 1)
        den = beta_fn(alpha, beta)*(c - a)**5
        return num/den

    # def expectation(self, expr, var, **kwargs):
    #     a, b, c = self.args
    #     return (a + 4*b + c)/6
```
But the following takes forever
```python3
>>> from sympy.stats import *
>>> froms sympy import symbols
>>> a, b, c = symbols('a b c')
>>> X = PERT('x', a, b, c)
>>> E(X) # takes forever without explicit definition of method `expectation`
```
**Reason:** Might be an issue with integrals (see https://github.com/sympy/sympy/pull/16970#discussion_r291090305)
