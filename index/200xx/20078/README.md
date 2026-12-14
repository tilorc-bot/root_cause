# 20078: Expressions containing stochastic processes are not simplifiable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20078](https://github.com/sympy/sympy/issues/20078) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-09-13 |
| **Updated** | 2020-12-11 |

## Body

I have a concern for two of the operations related to `sympy.stats.stochastic_process_types.py`.

The two operations are simplification and differentiation.

```python
from sympy import *
from sympy.stats import *

# other SPs should be similar
W = WienerProcess('W')
t = symbols('t', positive=True)

# AttributeError: 'function' object has no attribute 'is_Rational'
print((2*W(t)).simplify())

# should raise an error
print(W(t).diff(t))
```
Simplification seems to fail when called on an expression containing a stochastic process. `W(t).simplify()` works though.

The Wiener Process is nowhere differentiable with probability 1. I think differentiation should raise an error in that case.
There are many sources on this but here are some quick ones. [1](https://en.wikipedia.org/wiki/Wiener_process) [2](https://quant.stackexchange.com/questions/10861/how-can-the-wiener-process-be-nowhere-differentiable-but-still-continuous) [3](http://www.math.uchicago.edu/~may/VIGRE/VIGRE2009/REUPapers/McKnight.pdf).

A bit off-topic, but I also feel that the core of stats such as `rv.py` where designed for uni-variate distributions. At least that's why I think there are many issues related to joint distributions. Maybe `rv.py` and `joint_rv.py` and others should be redesigned with this is mind. It would be great to have an ML estimator approach and hopefully be able to incorporate known theorems with expressions of random variables. For example, that the sample mean and sample variance are independent for any normal random variable.

