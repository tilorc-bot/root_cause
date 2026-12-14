# 29805: stats: `conditional_space` raises `UnboundLocalError` when `normalize=False`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29805](https://github.com/sympy/sympy/issues/29805) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2026-05-28 |
| **Updated** | 2026-05-31 |

## Body

## Description

Running `pylint --enable=E0606` on `sympy/stats/` reveals two instances
where the variable `density` is used before assignment in `conditional_space`:

```
sympy/stats/rv.py:541:  E0606: Possibly using variable 'density' before assignment
sympy/stats/crv.py:463: E0606: Possibly using variable 'density' before assignment
```

In both cases, `density` is only assigned inside the `if normalize:` block
but is used in the `return` statement unconditionally. When `normalize=False`,
this raises `UnboundLocalError`.

## Reproduction

```python
from sympy.stats import Normal
from sympy.stats.rv import pspace

X = Normal('X', 0, 1)
pspace(X).conditional_space(X > 0, normalize=False)
# UnboundLocalError: cannot access local variable 'density'
# where it is not associated with a value
```

The same bug exists in both `ProductPSpace.conditional_space` (`rv.py`)
and `ContinuousPSpace.conditional_space` (`crv.py`).

## Proposed fix

Add an `else` branch that sets `density` to the original pdf
without normalization:

```python
if normalize:
    ...
    density = Lambda(tuple(domain.symbols), pdf)
else:
    density = Lambda(tuple(domain.symbols), self.pdf)
```

I'd like to work on this if that approach makes sense.
