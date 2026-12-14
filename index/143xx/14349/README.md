# 14349: Shouldn't be QQ.algebraic_field(I) == QQ.frac_field(I)?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14349](https://github.com/sympy/sympy/issues/14349) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-27 |
| **Updated** | 2019-02-26 |

## Body

FracField doesn't assume any algebraic relations among generators, yet in similar cases it sounds odd if we will consider ``I`` just as a symbol, ignoring ``I**2 == -1``.
