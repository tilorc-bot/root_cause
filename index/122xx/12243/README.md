# 12243: implementing transcendental equation solver for solveset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12243](https://github.com/sympy/sympy/issues/12243) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2017-03-03 |
| **Updated** | 2019-03-12 |

## Body

`solveset` has grown a lot to become as powerful as `solve`. To make it more efficient I wish to implement the `transcendental equation solver(equations solvable by LambertW)` in `solveset`. This could be one of my `GSoC` project if I get selected.
At present `solve` solves transcendental equations using `_tsolve` and `bivariate.py` module. While I was going through the code I found it a bit messy and complicated, so I thought implementing this thing in `solveset` should be in a more efficient and easy manner.
Therefore I require ideas and references to implement it, where do I start from.
@kshitij10496 @Shekharrajak @smichr @asmeurer @aktech. Could you all please help me implementing it.

At present `solveset` returns a `ConditionSet`:
In `complex` domain
```
>>> solveset(log(x) + 2*x, x)
ConditionSet(x, Eq(2*x + log(x), 0), Complexes((-oo, oo) x (-oo, oo), False))
```
In `real` domain
```
>>>solveset(log(x), x, S.Reals)
ConditionSet(x, Eq(2*x + log(x), 0), (-oo, oo))
```
It should actually return
`[LambertW(2)/2]`
