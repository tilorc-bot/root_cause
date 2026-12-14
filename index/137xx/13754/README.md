# 13754: Challenging trig expression for solve/simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13754](https://github.com/sympy/sympy/issues/13754) |
| **State** | open |
| **Labels** | `simplify`, `solvers.solveset` |
| **Opened** | 2017-12-17 |
| **Updated** | 2019-02-27 |

## Body

Take the following

```
>>> expr = -1 + (cos(pi*(2*n - 2)/(2*n)) + 1)*(cos(pi*(2*n - 4)/(2*(n - 1))) + 1)/((-cos(pi*(2*n - 2)/(2*n)) + 1)*(-cos(pi*(2*n - 4)/(2*(n - 1))) + 1))
>>> pprint(expr)
       ⎛   ⎛π⋅(2⋅n - 2)⎞    ⎞ ⎛   ⎛π⋅(2⋅n - 4)⎞    ⎞
       ⎜cos⎜───────────⎟ + 1⎟⋅⎜cos⎜───────────⎟ + 1⎟
       ⎝   ⎝    2⋅n    ⎠    ⎠ ⎝   ⎝  2⋅n - 2  ⎠    ⎠
-1 + ─────────────────────────────────────────────────
     ⎛     ⎛π⋅(2⋅n - 2)⎞    ⎞ ⎛     ⎛π⋅(2⋅n - 4)⎞    ⎞
     ⎜- cos⎜───────────⎟ + 1⎟⋅⎜- cos⎜───────────⎟ + 1⎟
     ⎝     ⎝    2⋅n    ⎠    ⎠ ⎝     ⎝  2⋅n - 2  ⎠    ⎠
```

The goal is to solve the expression for `n`. 

The solution is `GoldenRatio`. simplify has a hard time simplifying this when plugged in, either in `GoldenRatio` form or `(sqrt(5) - 1)/2` form. I was able to manually simplify it

```
>>> simplify(expr.subs(n, GoldenRatio).subs(1/GoldenRatio, GoldenRatio - 1)).subs(GoldenRatio - 1, 1/GoldenRatio)
0
```

There are probably other complex solutions as well. 

I'm not able to get this from `solve` or `solveset`. `solveset` gets close when given the simplified version:

```
>>> pprint(solveset(simplify(expr)))
⎧               ⎛π⎞      ⎛ π⋅n ⎞    ⎫   ⎧               ⎛π⎞    ⎛ π⋅n ⎞      ⎛π⎞      ⎛ π⋅n ⎞        ⎫
⎨n | n ∊ ℂ ∧ cos⎜─⎟ - cos⎜─────⎟ = 0⎬ \ ⎨n | n ∊ ℂ ∧ cos⎜─⎟⋅cos⎜─────⎟ - cos⎜─⎟ + cos⎜─────⎟ - 1 = 0⎬
⎩               ⎝n⎠      ⎝n - 1⎠    ⎭   ⎩               ⎝n⎠    ⎝n - 1⎠      ⎝n⎠      ⎝n - 1⎠        ⎭
```

You can get the golden ratio with

```
>>> solveset(pi/n - pi*n/(n - 1) + 2*pi)
{1/2 + sqrt(5)/2, -sqrt(5)/2 + 1/2}
```


