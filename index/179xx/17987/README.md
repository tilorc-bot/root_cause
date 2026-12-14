# 17987: global_evaluate not applying on MatAdd

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17987](https://github.com/sympy/sympy/issues/17987) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2019-12-02 |
| **Updated** | 2019-12-05 |

## Body

Let's say that we have
```
>>> a,b = ImmutableDenseMatrix([1,2]), ImmutableDenseMatrix([x,y])
```

With this, `a+b` gives [1+x, 2+y], and `MatAdd(a,b)` gives [1,2]+[x,y].

However, using `with evaluate(False)` context still gives [1+x, 2+y].
Shouldn't it give [1,2]+[x,y]?
