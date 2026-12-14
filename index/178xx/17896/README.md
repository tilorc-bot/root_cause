# 17896: Complement with ImageSet is not simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17896](https://github.com/sympy/sympy/issues/17896) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-11-13 |
| **Updated** | 2019-11-17 |

## Body

Is it possible to simplify `Complement` with `Imageset`?
`Interval.open(-pi, pi) \ Union({0}, ImageSet(Lambda(_n, 2*_n*pi + pi/2), Integers), ImageSet(Lambda(_n, 2*_n*pi + 3*pi/2), Integers))` to `FiniteSet(0, pi/2, -pi/2)`?
