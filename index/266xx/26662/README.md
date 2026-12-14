# 26662: Sympy results are int, not Integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26662](https://github.com/sympy/sympy/issues/26662) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-06-03 |
| **Updated** | 2024-06-03 |

## Body

**TL;DR: Since `sympy.factor(1)` returns `sympy.Integer(1)`, it's inconsistent that `sympy.divisors(1)` (and even `sympy.divisors(sympy.Integer(1))`) does not return `[sympy.Integer(1)]`, but `[int(1)]`.**

I noticed something potentially confusing that should at least be better documented, if not changed: 

I was programming a function involving something along the lines of `sum(divisor_sigma(n/d)) for d in divisors(n)`. Instead of a list of a few integers, the result was horribly long and looked like:
```
[..., divisor_sigma(1.0) + divisor_sigma(3.0) - 3, divisor_sigma(2.0) + divisor_sigma(4.0) - 4, ...]
```
Obviously, because I should have used integer division `//` instead of `/`. But on a second thought, users should have the right to expect that results of `sympy` functions should be `sympy` objects, unless told otherwise. If the result of the `divisors()` function was a list of elements of type `sympy.Integer`, then the result would have been as expected.

Now I understand well that it could be a big performance hit, in some situations, to always return unconditionally (and consistently) `sympy.Integer`s instead of `int`s. 

So, IMO, the best would be to provide an option to keep the current behaviour if desired (e.g., for performance reasons -- I guess there isn't any other reason?), or (which IMO should be the default -- maybe after some depreciation period), to return `sympy` objects as result. 

If that isn't feasable / desired, then the documentation of the functions that ***don't*** return `sympy` objects should clearly say so (in the documentation of every instance), because IMO it's an **inconsistency**: For example, `sympy.factor(1)` returns `sympy.Integer(1)`, so "why" doesn't `sympy.divisors(1)` (and even  `sympy.divisors(sympy.Integer(1))`) return `[sympy.Integer(1)]`, but `[int(1)]`? Looking at the documentation (`help()`) of the two functions, nothing lets guess that it would be that way. [Yes, I know that `factorint` also returns a `dict` of `int`. And I understand that the result of `factor()` is (in general) a polynomial, even if it may happen to be just an integer. But again, isn't it inconsistent that `sympy` functions don't return `sympy` objects in general, unless otherwise mentioned?]

