# 25135: revisit `contains`, `_contains`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25135](https://github.com/sympy/sympy/issues/25135) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2023-05-13 |
| **Updated** | 2023-12-04 |

## Body

There is perhaps some cleaning up of how the `contains` and `_contains` routines do their respective jobs per discussion in #25133. It is not clear when where unevaluated Contains and re-expressed containment expression should be constructed and which routines should do that. 

Following `subs`, `_subs` and `_eval_subs` sort of segregation, I suspect it should be something like:

`contains` calls `_contains` which. if it returns None, causes `contains` to make an unevaluated `Contains`
`_contains` sees if the containment is True, False or unknown/symbolic. If the latter, it returns whatever `_eval_contains` returns. And iff an object has no `_eval_contains` then None is returned.
`_eval_contains` returns either an equivalent (but not identical) expression which must be true for the containment to be true or else None, e.g. `ConditionSet(x, x>0).contains(y) -> y > 0`
