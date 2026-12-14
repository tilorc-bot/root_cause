# 24391: Add atan2 simplifications to simplify and trigsimp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24391](https://github.com/sympy/sympy/issues/24391) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-12-15 |
| **Updated** | 2022-12-15 |

## Body

I'm not familiar with the implementation of `trigsimp`, so instead of making a PR I'll propose two additions that could be possibly useful (and that aren't performed by any of the available options for the `method` parameter).

First, an arguably common assumption (that can be useful for symbolic analysis) is that:
```math
\operatorname{atan_2}(\sin(\theta), \cos(\theta)) = \theta
```
Which also gives:
```math
\operatorname{atan_2}(\cos(\theta), \sin(\theta)) = \pi/2 - \theta
```
For comparison, calling `simplify(asin(sin(alpha)), inverse=True)` ignores possible set problems and returns `alpha`, as explained on the [docs](https://docs.sympy.org/latest/modules/simplify/simplify.html). This `inverse` parameter is not available on `trigsimp` (no internal call to `inversecombine`), and calling `simplify(atan2(sin(alpha), cos(alpha)), inverse=True)` does not return `alpha` as could be expected. 

This could be implemented, for example, as:
```
def simp1(theta):
    if type(theta) is not sp.atan2:
        return theta

    b, a = theta.args

    if type(b) == sp.sin and type(a) == sp.cos and b.args[0] == a.args[0]:
        return a.args[0]
    elif type(b) == sp.cos and type(a) == sp.sin and b.args[0] == a.args[0]:
        return sp.pi/2 - a.args[0]
    else:
        return theta
```
The following full table of relationships could also be implemented:
```math
\begin{cases} 
\operatorname{atan_2}(\sin(\theta), \cos(\theta)) &= + \theta \\
\operatorname{atan_2}(-\sin(\theta), \cos(\theta)) &= - \theta \\
\operatorname{atan_2}(\sin(\theta), -\cos(\theta)) &= +\pi - \theta \\
\operatorname{atan_2}(-\sin(\theta), -\cos(\theta)) &= -\pi + \theta
\end{cases}
```
```math
\begin{cases}
\operatorname{atan_2}(\cos(\theta), \sin(\theta)) &= \pi/2 - \theta \\
\operatorname{atan_2}(-\cos(\theta), \sin(\theta)) &= -  \pi/2 + \theta \\
\operatorname{atan_2}(\cos(\theta), -\sin(\theta)) &= \pi/2 + \theta \\
\operatorname{atan_2}(-\cos(\theta), -\sin(\theta)) &= -\pi/2 - \theta
\end{cases}
```

Second, consider the symbolic expression $\theta = \operatorname{atan_{2}}(b, a)$

When $|b| = |a|$, the expression can be simplified to:  $\theta = \operatorname{atan_{2}}(\operatorname{sign}(b), \operatorname{sign}(a))$ which has only 4 possible values:

```math
\operatorname{atan_{2}}(1, 1) = \pi/4
```
```math
\operatorname{atan_{2}}(1, -1) = 3\pi/4
```
```math
\operatorname{atan_{2}}(-1, 1) = -\pi/4
```
```math
\operatorname{atan_{2}}(-1, -1) = -3\pi/4
```
This can be reduced to the following formula:
```math
\operatorname{atan_{2}}(\operatorname{sign}(b), \operatorname{sign}(a)) = \operatorname{sign}(b) \times (2 - \operatorname{sign}(a)) \times \pi/4
```
Which can be implemented, for example, as:
```
def simp2(theta):
    if type(theta) is not sp.atan2:
        return theta

    b, a = theta.args

    if sp.Abs(a) == sp.Abs(b):
        return sp.sign(b)*(2 - sp.sign(a))*sp.pi/4
    else:
        return theta
```

