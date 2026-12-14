# 15228: potential infinite recursion in limits

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15228](https://github.com/sympy/sympy/issues/15228) |
| **State** | open |
| **Labels** | `Could Close`, `limits` |
| **Opened** | 2018-09-13 |
| **Updated** | 2022-03-18 |

## Body

See #14574 for an example.
Equivalently, consider `limit(sqrt(1/x)*cos(1/x - 1/x**2) / (1 + 1/x), x, 0)`.
`heuristics` in `limits.py` can't evaluate it directly so tries finding the limit of `ratsimp(e)` instead.
```
>>> ratsimp(sqrt(1/x)*cos(1/x - 1/x**2)/(1 + 1/x))
sqrt(1/x)*cos(1/x - 1/x**2) - sqrt(1/x)*cos(1/x - 1/x**2)/(x + 1)
```
But to compute the limit of `Add`, `heuristics` factorises it which leads back to `sqrt(1/x)*cos(1/x - 1/x**2)/(1 + 1/x)` (or rather `sqrt(1/x)*cos((-1 + 1/x)/x)/(1 + 1/x)` but it's the same thing).

The PR in the original issue solves it for this specific case (and others similar to it) but it seems that the problem could arise again with a different expression. It would be good to prevent this from happening.
