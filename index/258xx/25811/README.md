# 25811: Equations of shape "y = exp(a * x)" not solveable for "x" given certain values of "a"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25811](https://github.com/sympy/sympy/issues/25811) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-10-20 |
| **Updated** | 2023-12-08 |

## Body

Given an equation of the shape `y = exp(a * x)` where `a` is a known constant, `solve` falls into some infinite loop, but only for SOME values of `a`.

Code to reproduce, using sympy 1.12 -- it will never terminate:

```python
from sympy import solve, Eq, sympify

a = 3.6  # change this to see difference in behaviour

eq = Eq(sympify("y"), sympify(f"exp({a} * x)"))
solve(eq, sympify("x"), rational=True)
```

Below are some durations of `solve` given different values for `a`.  Terminated early if it took longer than 60s.

```
a= 0.0: time= 0.1s
a= 0.1: time= 0.5s
a= 0.2: time= 0.5s
a= 0.3: time= 0.8s
a= 0.4: time= 0.5s
a= 0.5: time= 0.4s
a= 0.6: time= 1.0s
a= 0.7: time=13.2s
a= 0.8: time= 0.4s
a= 0.9: time=23.5s
a= 1.0: time= 0.4s
a= 1.1: time=60.0s
a= 1.2: time= 1.2s
a= 1.3: time=60.0s
a= 1.4: time=15.4s
a= 1.5: time= 0.7s
a= 1.6: time= 1.1s
a= 1.7: time=60.0s
a= 1.8: time=21.7s
a= 1.9: time=60.0s
a= 2.0: time= 0.5s
a= 2.1: time=60.0s
a= 2.2: time=60.0s
a= 2.3: time=60.0s
a= 2.4: time= 1.3s
a= 2.5: time= 1.3s
a= 2.6: time=60.0s
a= 2.7: time=60.0s
a= 2.8: time=60.0s
a= 2.9: time=60.0s
a= 3.0: time= 0.6s
a= 3.1: time=60.0s
a= 3.2: time= 2.8s
a= 3.3: time=60.0s
a= 3.4: time=60.0s
a= 3.5: time=15.3s
a= 3.6: time=60.0s
a= 3.7: time=60.0s
a= 3.8: time=60.0s
a= 3.9: time=60.0s
a= 4.0: time= 0.9s
a= 4.1: time=60.0s
a= 4.2: time=60.0s
a= 4.3: time=60.0s
a= 4.4: time=60.0s
a= 4.5: time=27.6s
a= 4.6: time=60.0s
a= 4.7: time=60.0s
a= 4.8: time= 5.0s
a= 4.9: time=60.0s
a= 5.0: time= 1.4s
a= 5.1: time=60.0s
a= 5.2: time=60.0s
a= 5.3: time=60.0s
a= 5.4: time=60.0s
a= 5.5: time=60.0s
a= 5.6: time=60.0s
a= 5.7: time=60.0s
a= 5.8: time=60.0s
a= 5.9: time=60.0s
a= 6.0: time= 1.3s
a= 6.1: time=60.0s
a= 6.2: time=60.0s
a= 6.3: time=60.0s
a= 6.4: time=60.0s
a= 6.5: time=60.0s
a= 6.6: time=60.0s
a= 6.7: time=60.0s
a= 6.8: time=60.0s
a= 6.9: time=60.0s
a= 7.0: time=12.3s
a= 7.1: time=60.0s
a= 7.2: time=60.0s
a= 7.3: time=60.0s
a= 7.4: time=60.0s
a= 7.5: time=60.0s
a= 7.6: time=60.0s
a= 7.7: time=60.0s
a= 7.8: time=60.0s
a= 7.9: time=60.0s
a= 8.0: time= 0.8s
a= 8.1: time=60.0s
a= 8.2: time=60.0s
a= 8.3: time=60.0s
a= 8.4: time=60.0s
a= 8.5: time=60.0s
a= 8.6: time=60.0s
a= 8.7: time=60.0s
a= 8.8: time=60.0s
a= 8.9: time=60.0s
a= 9.0: time=18.0s
a= 9.1: time=60.0s
a= 9.2: time=60.0s
a= 9.3: time=60.0s
a= 9.4: time=60.0s
a= 9.5: time=60.0s
a= 9.6: time=60.0s
a= 9.7: time=60.0s
a= 9.8: time=60.0s
a= 9.9: time=60.0s
a=10.0: time= 1.4s
```

Integer-values of `a` seem to cooperate, but not always either -- try `a = 30`.

Thanks for your time
-- Rijk
