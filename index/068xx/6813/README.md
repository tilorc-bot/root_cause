# 6813: as_real_imag (and friends) for noncommutatives

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6813](https://github.com/sympy/sympy/issues/6813) |
| **State** | open |
| **Labels** | `Bug`, `NonCommutative`, `assumptions`, `imported` |
| **Opened** | 2013-03-25 |
| **Updated** | 2015-04-17 |

## Body

```
See the discussion at https://github.com/sympy/sympy/pull/1923 . To quote:

Me: "If as_real_imag and friends never makes sense for non-commutative objects, it should fail in Expr.as_real_imag."

Sergey: "I'm not sure if this never makes sense. Why not? E.g. for complex matrices."

Me: "This requires some thought.  Abuses of terms like "real" lead to inconsistencies in the assumptions. For example, if re() works for matrices, and re(A).is_real is always True, then the "real" assumption doesn't really mean element of the real numbers. But then we can't assert real**2 == nonnegative."

(by the way, "and friends" means expand_complex(), expand(complex=True), re(), and im(), which all call as_real_imag() internally)
```

Original issue for #6813: http://code.google.com/p/sympy/issues/detail?id=3714
Original author: https://code.google.com/u/asmeurer@gmail.com/

