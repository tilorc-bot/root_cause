# 18044: Doctest for sym_expr looks incorrect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18044](https://github.com/sympy/sympy/issues/18044) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2019-12-13 |
| **Updated** | 2019-12-28 |

## Body

I've corrected the doctest to match what is actually printed but I don't think it's actually correct. It looks to me like there should be quotes around `a`, `integer` etc and also I think `c` and `d` should of type `float` rather than `integer`.

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/pull/17952_
