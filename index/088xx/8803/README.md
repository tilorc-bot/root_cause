# 8803: New (definite-related) assumptions for matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8803](https://github.com/sympy/sympy/issues/8803) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2015-01-11 |
| **Updated** | 2015-01-13 |

## Body

The following new assumptions for matrices are not implemented:

``` python
ask(Q.square(x*transpose(x)))  # returns None, should return True
ask(Q.positive_definite(x*transpose(x)), Q.invertible(x))  # returns None, should return True
```

and a couple of more stuff to think about:
- `Q.positive_semidefinite`
- `Q.negative_definite`
- `Q.negative_semidefinite`
- `Q.indefeinite`

