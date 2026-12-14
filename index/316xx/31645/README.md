# 31645: stats: conditioning on a zero-probability event silently returns 0 instead of nan or raising an error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31645](https://github.com/sympy/sympy/issues/31645) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-09 |
| **Updated** | 2026-12-10 |

## Body

### Description

In `sympy.stats`, conditioning on an impossible (zero-probability) event silently evaluates to `0` (or shifts by any additive constant) instead of returning `nan` or raising a `ValueError`.

### Reproducer

```python
from sympy import oo
from sympy.stats import Die, Normal, E, P, variance, given, density

D = Die('D', 6)
P(D > 6, D > 6)                # 0
P(D > 3, D > 6)                # 0
E(D, D > 6)                    # 0
E(D + 10, D > 6)               # 10
variance(D, D > 6)             # 0
density(given(D, D > 6)).dict  # {}

N = Normal('N', 0, 1)
P(N > 0, N > oo)               # 0
E(N, N > oo)                   # 0
```

### Root cause

In `sympy/stats/frv.py`, `FinitePSpace.conditional_space` computes `prob = self.probability(condition)` and builds `density` via:

```python
density = {key: val / prob
           for key, val in self._density.items() if domain._test(key)}
return FinitePSpace(domain, density)
```

When `condition` is impossible (`prob == 0`), `domain._test(key)` is `False` for every outcome, so the division never runs and an empty `FinitePSpace(Domain: False, {})` is returned. Downstream calls to `P`, `E`, and `variance` then sum over `{}` and return `0` (and linearity turns `E(D + 10, D > 6)` into `0 + 10 = 10`).

### Expected behavior

Conditioning on an event with probability `0` is undefined (`0/0`). Should `conditional_space` raise a `ValueError` when `prob == 0`, or should `P` / `E` / `variance` return `nan`?

Happy to open a PR once the preferred behavior is confirmed.

### Environment

- SymPy: `master` (`0c350c42ae`)
- Python: 3.12.10
