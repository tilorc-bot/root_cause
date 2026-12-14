# 25159: Power series expansion involving polylog

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25159](https://github.com/sympy/sympy/issues/25159) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2023-05-22 |
| **Updated** | 2023-12-03 |

## Body

```
x = symbols("x")
series(polylog(Rational(3,2), exp(-x)), x, n = 2)
```

The returned result is
zeta(3/2) - x*zeta(1/2) + x**2 * zeta(-1/2)/2 + ...

Sympy gets almost everything, but misses the leading sqrt(x) term in this expansion.  The correct result should be
zeta(3/2) __- gamma(-1/2)*sqrt(x)__ - x*zeta(1/2) + x**2 * zeta(-1/2)/2 + ...

See, for example, [wiki page on polylog](https://en.wikipedia.org/wiki/Polylogarithm) for the formula.
