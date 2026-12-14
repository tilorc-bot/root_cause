# 14671: Performance regression in lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14671](https://github.com/sympy/sympy/issues/14671) |
| **State** | open |
| **Labels** | `Performance`, `utilities.lambdify` |
| **Opened** | 2018-04-29 |
| **Updated** | 2019-11-28 |

## Body

Offending PRs:

- https://github.com/sympy/sympy/pull/11312
- https://github.com/sympy/sympy/pull/12808
- https://github.com/sympy/sympy/pull/13822

Benchmarks:

- http://www.moorepants.info/misc/sympy-asv/#lambdify.TimeLambdifyEvaluate.time_lambdify_evaluate
- http://www.moorepants.info/misc/sympy-asv/#lambdify.TimeLambdifyCreation.time_lambdify_create
