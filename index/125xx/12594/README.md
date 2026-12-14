# 12594: Document and warn when solve_poly_system misses solutions not expressible by radicals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12594](https://github.com/sympy/sympy/issues/12594) |
| **State** | open |
| **Labels** | `Documentation`, `polys` |
| **Opened** | 2017-04-27 |
| **Updated** | 2019-03-09 |

## Body

Currently there is no documentation at all of the fact that `solve_poly_system` will throw away solutions not expressible by radicals. This results in confusion: for example bug #11179 shows some people are unaware.

Furthermore it would be a good idea to emit a warning in that case: `roots()` could accept an optional argument such as `warn=True`. Maybe it should even be the default when calling `roots()`?
