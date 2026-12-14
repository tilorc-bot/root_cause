# 28147: Combine lra_satask and satask

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28147](https://github.com/sympy/sympy/issues/28147) |
| **State** | open |
| **Labels** | `assumptions`, `assumptions.satask` |
| **Opened** | 2025-06-13 |
| **Updated** | 2025-09-23 |

## Body

As part of my GSoC work two years ago, I created [`lra_satask`](https://github.com/sympy/sympy/blob/master/sympy/assumptions/lra_satask.py#L13), an alternative to `satask` that uses an [SMT theory solver](https://en.wikipedia.org/wiki/Satisfiability_modulo_theories) to handle inequalities. Ideally, we would have just added this functionality to the existing `satask` function. However, `satask` sort of already has a "theory" of its own — defined in [facts.py](https://github.com/sympy/sympy/blob/master/sympy/assumptions/facts.py) and [sathandlers.py](https://github.com/sympy/sympy/blob/master/sympy/assumptions/sathandlers.py).

The intersection between the symbolic logic used by `satask` and the SMT-based theory in `lra_satask` is problematic. For instance, consider assuming a variable is prime and also between 8 and 10. These assumptions are contradictory, but without proper theory integration, the system may fail to detect the inconsistency, leading to incorrect results. This makes naive combination of the two approaches unsafe.

I'm not sure what the best way to safely combine these approaches is yet, but I think there should be a way to do it.

Because these two approaches are not combined, some queries that should would ideally give None give True/False instead. For example: 

```python
from sympy.abc import x, y
from sympy import ask, Q

ask(Q.prime(x), Q.prime(x) & (x > 8) & (x < 10)) # gives True
```
