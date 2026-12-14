# 17292: Simplify for Abs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17292](https://github.com/sympy/sympy/issues/17292) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-07-29 |
| **Updated** | 2019-08-01 |

## Body

See https://github.com/sympy/sympy/pull/17289#issuecomment-515919937_ (and earlier discussion).

Probably it would be useful to introduce an `abssimplify` step if an expression has `Abs` in it. The purpose would be to include as many "adjacent" `Abs` as possible (and terms which can be included), so that 

`x*Abs(1+x)*Abs(1- x)` becomes `x*Abs((1+x)*(1-x))` (or `Abs(x*(1+x)*(1-x))` if `x.is_nonnegative`) and then perform simplify on the contents of the `Abs` before returning. Note that this can be done for multiplication and division, but that division is implemented as multiplication by a negative power.

I think that basically one would have to look for `Mul` expressions that `.has(Abs)` (probably on the top level) and then iterate over the arguments there. Note the difference between `...*Abs(sin(x))`/`...*sin(Abs(x))`, where the `Abs` should be on the top level, and `..*Abs(Pow(x, -1))`/`...*Pow(Abs(x), -1)` where one need to identify that the `Pow` should be included even though the `Abs` is not on the top level. Not sure if it holds for more than `Pow` though. Probably one approach is to simply use `.is_nonnegative` on the arguments once one have identified that the multiplication can be rewritten with an Abs on one of the arguments.

At least one would hope that 
```
In [30]: (abs(x**2-1)/abs(x-1)).simplify()
Out[30]: 
│ 2    │
│x  - 1│
────────
│x - 1│ 
```
instead would give `|x + 1|` with such a function.
