# 15361: RuntimeWarning from plot encountered while building sphinx docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15361](https://github.com/sympy/sympy/issues/15361) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2018-10-08 |
| **Updated** | 2019-01-30 |

## Body

While running `make html` from doc,
```
/sympy/sympy/plotting/plot.py:1133: RuntimeWarning: invalid value encountered in double_scalars
  cos_theta = dot_product / (vector_a_norm * vector_b_norm)
```

I think it may be related to the recent plotting doc implementations in #15310 and #15347
