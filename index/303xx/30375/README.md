# 30375: Improve post-processing of rewrites in manualintegrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30375](https://github.com/sympy/sympy/issues/30375) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-31 |
| **Updated** | 2026-09-03 |

## Body

Currently the rewriting code lies at the end as:

```python
    # If we got Piecewise with two parts, put generic first
    if isinstance(result, Piecewise) and len(result.args) == 2:
        cond = result.args[0][1]
        if isinstance(cond, Eq) and result.args[1][1] == True:
            result = result.func(
                (result.args[1][0], Ne(*cond.args)),
                (result.args[0][0], True))
    # Factor terms like erf(x)*sin(x) that may have been expanded
    def _has_erf_trig_mul(expr):
        for sub in expr.find(Mul):
            if sub.has(erf, erfc, erfi) and sub.has(sin, cos, sinh, cosh):
                return True
        return False
    if _has_erf_trig_mul(f) and _has_erf_trig_mul(result):
        result = factor_terms(result)
```

The Piecewise parts could only be relevant if we called rules including `PiecewiseRule` or `_add_degenerate_steps`. The erf/trig parts could only be relevant if `trig_cmplx_exp_rule` was called. I believe it is not immediately obvious why such code exists this way for a new reader and in my opinion this is architecturally not sound. The reason post-processing is written this way is because there used to be no way to check if a rule was called. However, now in the new `manualintegrate` architecture such task could be done easily and more cleanly. We could pass flags to the manual integration solver class `IntegrationSolver` through yield statements with a new named tuple. The desired approach is to be general and extensible for future rules if any other flags were needed for whatever reason, not just post-processing.

@asmeurer @Upabjojr 
