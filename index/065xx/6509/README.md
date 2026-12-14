# 6509: Make ImmutableMatrix default

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6509](https://github.com/sympy/sympy/issues/6509) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `imported`, `matrices` |
| **Opened** | 2012-09-30 |
| **Updated** | 2021-11-19 |

## Body

```
Should we make the following change to SymPy in a future release?

Matrix = MutableMatrix
-> 
Matrix = ImmutableMatrix 

There are a lot of questions like "Why doesn't simplify work with Matrix?" that would go away. 

It would stop the following behavior however

M = ones(3, 3)
for i in range(3):
    for j in range(3):
        M[i,j] = i -j

Because we would no longer allow the `M[i,j] = ` syntax. 

Alternatively, M[i,j] could return a new ImmutableMatrix (this would be very slow) or could return a new MutableMatrix (this would be sneaky). 

I'm not pushing hard for this. I just think it would simplify a few things.
```

Original issue for #6509: http://code.google.com/p/sympy/issues/detail?id=3410
Original author: https://code.google.com/u/109882876523836932473/

