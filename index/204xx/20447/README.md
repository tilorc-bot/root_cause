# 20447: `FiniteRV` don't work if the size of the statespace is only symbolically known

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20447](https://github.com/sympy/sympy/issues/20447) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-11-18 |
| **Updated** | 2020-11-20 |

## Body

> Does `FiniteRV` work if the size of the statespace is only symbolically known e.g.:

No, they don't seem to in current `master`.

```python
In [1]: from sympy.stats import *

In [2]: n = Symbol('n', integer=True, positive=True)

In [3]: B = Binomial('B', n, S.Half)

In [4]: P(B > 2)
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
<ipython-input-4-aacaa9e50781> in <module>
----> 1 P(B > 2)

~/sympy_project/sympy/sympy/stats/rv.py in probability(condition, given_condition, numsamples, evaluate, **kwargs)
    812     from sympy.stats.symbolic_probability import Probability
    813     if evaluate:
--> 814         return Probability(condition, given_condition).doit(**kwargs)
    815     ### TODO: Remove the user warnings in the future releases
    816     message = ("Since version 1.7, using `evaluate=False` returns `Probability` "

~/sympy_project/sympy/sympy/stats/symbolic_probability.py in doit(self, **hints)
    109             return Probability(condition, given_condition)
    110 
--> 111         result = pspace(condition).probability(condition)
    112         if hasattr(result, 'doit') and for_rewrite:
    113             return result.doit()

~/sympy_project/sympy/sympy/stats/frv.py in probability(self, condition)
    542         if self._is_symbolic:
    543             #TODO: Implement the mechanism for handling queries for symbolic sized distributions.
--> 544             raise NotImplementedError("Currently, probability queries are not "
    545             "supported for random variables with symbolic sized distributions.")
    546         condition = rv_subs(condition)

NotImplementedError: Currently, probability queries are not supported for random variables with symbolic sized distributions.
```

_Originally posted by @czgdp1807 in https://github.com/sympy/sympy/issues/20102#issuecomment-729754713_

See https://github.com/sympy/sympy/issues/16961 as well for some PRs which referred a similar issue.
