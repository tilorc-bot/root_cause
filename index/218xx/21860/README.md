# 21860: xreplace hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21860](https://github.com/sympy/sympy/issues/21860) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2021-08-12 |
| **Updated** | 2021-08-19 |

## Body

`(-3*t + y**3 + sin(2*t + y)).subs({t: Rational(7,125), y: -1.23516983720720999822e+472802}, simultaneous=True)` hangs or takes too long.

Same thing with `(3*2**Rational(66666666667,200000000000)*3**Rational(16666666667,50000000000)*x**Rational(66666666667, 200000000000))`.xreplace({x: Rational(3,8)})`.
