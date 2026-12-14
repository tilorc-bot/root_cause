# 17463: wrong results for as_leading_term()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17463](https://github.com/sympy/sympy/issues/17463) |
| **State** | open |
| **Labels** | `functions`, `series` |
| **Opened** | 2019-08-20 |
| **Updated** | 2021-10-16 |

## Body

The docstring for `as_leading_term()` says that
> Returns the leading (nonzero) term of the series expansion of self

Hence I imagine that the return value should be a term of type `a * x**n` with `n` integer value (positive or negative).

In the case `exp(x**(-2)).as_leading_term(x)` the return value is `exp(x**(-2))`, i.e. the original function. `exp(x**(-2))` does not admit a leading term in the series expansion; thus a probably better result is `None`: unfortunately, this causes a lot of test failings.
Similar situations happen with trigonometric functions. For example, `cos(1/x).as_leading_term(x)` returns `cos(1/x)`.

In the case of `factorial`, the situation is similar, but also a wrong result is present. Indeed `factorial(1/x).as_leading_term(x)` and `factorial(1 + 1/x).as_leading_term(x)` both return `factorial(1/x)`. However the second one is wrong, since `factorial(1/x)` and `factorial(1 + 1/x)` are not asymptotic as `x` tends to `0`.

