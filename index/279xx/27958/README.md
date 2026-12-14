# 27958: ```ask(Q.prime(x))``` returns ```None``` for some floats that clearly aren't prime

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27958](https://github.com/sympy/sympy/issues/27958) |
| **State** | open |
| **Labels** | `assumptions`, `floats` |
| **Opened** | 2025-04-16 |
| **Updated** | 2025-04-17 |

## Body

**Description**
When querying ```ask(Q.prime(x))``` on certain non-integer floats that round to non-primes, the result is ```None``` instead of ```False```.

**Minimal Examples**

```
from sympy import Q, ask
print(ask(Q.prime(2.0)))  # None (acceptable, float not strictly integer)
print(ask(Q.prime(2.1)))  # False  (correct and the desired answer)
print(ask(Q.prime(4.0)))  # None  (expected: False, since 4 is not prime)
print(ask(Q.prime(6.0)))  # None  (expected: False, since 6 is not prime)
```

**Expected Behavior**
For ```ask(Q.prime(x))```:

If x is not an integer, but can safely be converted to one (e.g., 4.0 → 4), and that integer is not prime, it should return ```False```.

Currently, it returns ```None``` even when the float clearly maps to a composite number.
Note it is not a bug but more of an enhancement needed for the prime handler.
