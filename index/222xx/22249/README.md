# 22249: Substitution for powers should be like polynomial division

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22249](https://github.com/sympy/sympy/issues/22249) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-10-10 |
| **Updated** | 2022-07-31 |

## Body

I think that there are some uses of defining custom substitutions to recognize syntactic integer powers and
what is corresponding to the polynomial division.

So for the cases below, I'd expect `(x**3).subs(x**2, y)` to return `x*y` instead of returning `x**3`, but I'm not sure if there is any option from `Expr` to perform this sort of substitution.

```python3
from sympy import *

x = Symbol('x')
y = Symbol('y')

print((x**1).subs(x**2, y))
# expect x
print((x**2).subs(x**2, y))
# expect y
print((x**3).subs(x**2, y))
# expect x*y
print((x**4).subs(x**2, y))
# expect y**2
print((x**5).subs(x**3, y))
# expect x**2*y
```

I think that algebraic substitution for `expr.subs(origin, dest)` could be defined as a rewriting that applies in top-down order

- If `origin` is identical to `expr`, the substitution occurs like in usual `xreplace`
- If `origin` is `Pow(b, n)`, where `n` is positive integer, and if `expr` is `Pow(b, m)` where `m` is positive integer, then `Pow(base, n)` should be replaced with `Pow(dest, m // n) * Pow(b, m % n)`
- Otherwise, `.subs(origin, dest)` is applied recursively for its arguments.

However, in these cases, `b` don't need to be restricted for single symbols like `x, y` (like we expect how polynomial should usually be), but also to any expressions like `x + y, log(x + y), ...`, that occurs in the the base of powers as the monomial.

Although these options can be powerful, I doubt if the algebraic substitution options can be made easily compatible each other if we extend this more (to negative powers, fractional powers, real powers, exponentials, ...), so my idea is that we can first provide many different substitution APIs that deals with different algebraic options if there is request. But I would rather question how the idea of replacing the only occurances of `m % n == 0` came from.

(Although some may argue that this can be replaced with `subs(x, sqrt(y))`, I don't think that this is mathematically correct for the cases where the radical can take arbitrary value than principal root)
