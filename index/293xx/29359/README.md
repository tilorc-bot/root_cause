# 29359: Add all the inferable assumptions to sympy.stats.RandomSymbol.symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29359](https://github.com/sympy/sympy/issues/29359) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2026-03-09 |
| **Updated** | 2026-03-15 |

## Body

Consider an example like this:

```python
from sympy import Symbol
from sympy.stats import Poisson, pspace

rate = Symbol('lambda', positive=True, real=True)

rv = Poisson('y', rate)
```

Now, when I look at:

```python
rv.symbol.assumptions0 
```

I get the output:

```python
{'commutative': True}
```

However, note that `pspace(rv).domain.set is Naturals0`. This means, we can infer the additional following assumptions on `rv.symbol`, that I would expect to also be included in the output:

```python
{'nonnegative': True, 'integer': True}
```

(as well as anything that logically follows, of course)

