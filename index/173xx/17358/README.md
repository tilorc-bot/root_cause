# 17358: _solve_trig2 gives wrong result for domain=S.Complexes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17358](https://github.com/sympy/sympy/issues/17358) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.solveset` |
| **Opened** | 2019-08-06 |
| **Updated** | 2020-06-04 |

## Body

According to the code and its comments, `_solve_trig2` is intended to solve those equations which, for some reason, can't be solved by `_solve_trig1`. (This "dispatching" is handled by `_solve_trig` which itself is called by `_solveset`).

But it is in fact a completely independent solver (based on tangent-half-angle substitution + polynomial/rational solving). As such it should always return mathematically correct solution sets (even if they're unresolved ConditionSets). However this is not the case for `domain=S.Complexes`:

```
In [19]: from sympy.solvers.solveset import _solve_trig1, _solve_trig2

In [20]: _solve_trig2(sin(x) - 2, x, S.Complexes)
Out[20]: ∅

In [21]: simplify(_solve_trig1(sin(x) - 2, x, S.Complexes))
Out[21]:
⎛    ⎧        π                        ⎫⎞   ⎛    ⎧        π                        ⎫⎞
⎜ℂ ∩ ⎨2⋅n⋅π + ─ - ⅈ⋅log(√3 + 2) | n ∊ ℤ⎬⎟ ∪ ⎜ℂ ∩ ⎨2⋅n⋅π + ─ - ⅈ⋅log(2 - √3) | n ∊ ℤ⎬⎟
⎝    ⎩        2                        ⎭⎠   ⎝    ⎩        2                        ⎭⎠
```

Do note that in this particular case, `_solve_trig` wouldn't actually call `_solve_trig2`, but I'm confident there are cases, where `solveset_complex` will end up using `_solve_trig2`.

I noticed this because in some parts of the algorithm there's a hardcoded `S.Reals` that made me suspicious. The original PR and review discussion can be found here: #13941.

As far as I can tell, there are no specific test cases targeting `domain=S.Complexes` for `_solve_trig2`.
