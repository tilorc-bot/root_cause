# 20735: cancel() does not work with fractional exponents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20735](https://github.com/sympy/sympy/issues/20735) |
| **State** | open |
| **Labels** | `Could Close`, `gotcha` |
| **Opened** | 2021-01-04 |
| **Updated** | 2021-01-10 |

## Body

`cancel((x**(1/1) + x)/(x))` results in `(x + x**1.0)/x` instead of resulting in 2. This does not happen with `(x+x)/x` or `(x**(1)+x)/x`.
