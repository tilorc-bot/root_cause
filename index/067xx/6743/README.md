# 6743: use of random should not modify the global random state

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6743](https://github.com/sympy/sympy/issues/6743) |
| **State** | open |
| **Labels** | `Bug`, `Uncategorised`, `imported` |
| **Opened** | 2013-02-16 |
| **Updated** | 2021-11-19 |

## Body

There is discussion of this at https://github.com/sympy/sympy/pull/1785 Basically, all random functions should be derived from a random.Random(SYMPY_RANDOM_SEED). So, for example, `from random import randint` should be replaced with 

```
from random import Random
rng = Random(SYMPY_RANDOM_SEED)
randint = rng.randint
```

But perhaps it would be better to leave the `rng` in place in the code so it's clear that the call to randint is using rng rather than the global random module.  Similarily, calls to `random.random()` would be replace with `rng.random()`


Original issue for #6743: http://code.google.com/p/sympy/issues/detail?id=3644
Original author: https://code.google.com/u/117933771799683895267/

