# 11844: Improve Power inverse

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11844](https://github.com/sympy/sympy/issues/11844) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2016-11-12 |
| **Updated** | 2019-03-13 |

## Body

Hi all!

Well this is something i think is missed here, and we don't have (or i can't found) an operation for the inverse os power, actually the similar function for **2 can be sqrt, but don't is the inverse because is restricted with the function definition, and this don't is the same as roots, lets see this with some examples and lets use inv(expr, power) to have some tmp expressions to it:

```
inv(x**2, 2) = x
inv((-x)**2, 2) = -x
inv(x**2, 3) = same expr, can't be simplified
inv(x**n, n) = x
inv((-x)**n, n) = -x
inv(x, 2) = Or(x, -x)
```

This can seems minor but is very very important specially with solvers, because with the actual behavior we get for example ```sqrt((-1)**2)``` returns 1 if we simplify it, and returns -1 and 1 in solvers, while the result should be -1.

If I analyze the actual behavior of sqrt i think is implemented in the wrong way, in first place sqrt should be the inverse of **2, the cases where we use it as a function are restricted to some conditions, like jacobian, or norm of vectors (obvs can exist others), in all other cases should have the both solutions when we can't simplify the expressions, or simplify if is possible. The point of positive sqrt should be user work to know how interpret the solution, not a CAS work.

Thx. Cya.
