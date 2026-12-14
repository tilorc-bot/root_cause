# 22912: Explicit example of problem with simplify involving hyperbolic trig functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22912](https://github.com/sympy/sympy/issues/22912) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-01-24 |
| **Updated** | 2022-02-03 |

## Body

I was able to find the explicit expressions that are being passed to simplify.  Interestingly enough, it will simplify the 00 component of the Ricci Tensor, but will not simplify the others.  

https://github.com/GeoffCope/General_Relativity_Python/blob/main/Colliding_Plane_Waves_Metric_Problem_With_Simplification.ipynb
