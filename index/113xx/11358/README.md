# 11358: Fu module doesn't have tan half identity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11358](https://github.com/sympy/sympy/issues/11358) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2016-07-08 |
| **Updated** | 2016-07-08 |

## Body

tan(x/2) = sin(x)/(1 + cos(x)), as can be verified the hard way:

``` py
In [62]: tan(x/2).rewrite(exp).simplify()
Out[62]:
  ⎛   ⅈ⋅x    ⎞
ⅈ⋅⎝- ℯ    + 1⎠
──────────────
    ⅈ⋅x
   ℯ    + 1

In [63]: (sin(x)/(1 + cos(x))).rewrite(exp).simplify()
Out[63]:
  ⎛   ⅈ⋅x    ⎞
ⅈ⋅⎝- ℯ    + 1⎠
──────────────
    ⅈ⋅x
   ℯ    + 1
```

(I couldn't find a way to get SymPy to rewrite one into the other)

It doesn't look like any of the functions in the fu module handle this (unless I misunderstood the `FU` object)

```
In [64]: for f in FU:
    print(f, FU[f](tan(x/2)))
   ....:
TR10 tan(x/2)
TR111 tan(x/2)
TR2i tan(x/2)
TR12i tan(x/2)
TR12 tan(x/2)
TR16 tan(x/2)
TR14 tan(x/2)
TR8 tan(x/2)
TR22 tan(x/2)
TR9 tan(x/2)
TR10i tan(x/2)
TRmorrie tan(x/2)
TR15 tan(x/2)
TR0 tan(x/2)
TR2 sin(x/2)/cos(x/2)
L 1
TR11 tan(x/2)
TR3 tan(x/2)
TR6 tan(x/2)
TR13 tan(x/2)
TR1 tan(x/2)
TR5 tan(x/2)
TR7 tan(x/2)
TR4 tan(x/2)
```

There are actually a few identities for tan(x/2) (it also equals (1 - cos(x))/sin(x), see http://mathworld.wolfram.com/Half-AngleFormulas.html), so probably multiple functions are needed. 

