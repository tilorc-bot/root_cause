# 10120: Default value of simplify flag of rref() should be True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10120](https://github.com/sympy/sympy/issues/10120) |
| **State** | open |
| **Labels** | `Needs Decision` |
| **Opened** | 2015-11-05 |
| **Updated** | 2016-12-28 |

## Body

The default value of the `simplify` flag of `rref()` is False, which is confusing because it means some symbolic calculations do not work by default. This was recently highlighted in #10056 , which was caused by `linsolve` not setting the flag correctly. I notice in matrices.py both `rank` and `QRDecomposition` call `rref` without simplify by default, which also risks causing problems. 

In [this stackoverflow question](http://stackoverflow.com/questions/19072700/why-does-sympy-give-me-the-wrong-answer-when-i-row-reduce-a-symbolic-matrix) about this issue @asmeurer says:

> The option is off by default because in general such simplification can be expensive, through this can be controlled by passing in a less general simplify function than simplify (for rational functions, use cancel). The defaults here could probably be smarter.

Indeed, you would think it should be an option which you could turn off for speed if you knew it was safe, rather than the other way around, as users (like the stackoverflow user) might not know about the flag.

@aktech 

