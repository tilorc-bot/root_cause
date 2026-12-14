# 8435: Computation runs forever for integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8435](https://github.com/sympy/sympy/issues/8435) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-11-12 |
| **Updated** | 2019-03-24 |

## Body

Hi.

I tried to compute one integral, and sympy runs forever :

> integrate(sqrt(1 - cos(theta) \* cos(theta)) \* sin(theta), (theta, 0, pi), (phi, 0, 2 \* pi))

(Wolfram says answer is pi ^ 2)

