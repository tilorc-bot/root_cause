# 21851: Use of \limits in latex(Integral)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21851](https://github.com/sympy/sympy/issues/21851) |
| **State** | open |
| **Labels** | `printing`, `printing.latex` |
| **Opened** | 2021-08-10 |
| **Updated** | 2021-08-11 |

## Body

latex(Integral) for definite integrals always uses `\limits` unless `mode='inline'`. This causes the limits to be put above and below the integral sign, rather than to the right (see https://tex.stackexchange.com/questions/83545/int-with-limits-or-without). 

I think we should have some heuristics to remove \limits in simple cases, because it looks bad when it isn't needed. One instance where it likely is needed is for multiple integrals. It may also be better if the limits are large expressions (although I suppose this is debatable).
