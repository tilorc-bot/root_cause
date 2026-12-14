# 15369: Derivative of Indexed w.r.t a constant power gives wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15369](https://github.com/sympy/sympy/issues/15369) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2018-10-10 |
| **Updated** | 2019-01-30 |

## Body

Considered the following example:

```python
>>> i = Idx('i')
>>> x = IndexedBase('x')
>>> c = symbols('c')
>>> f = x[i]**c
>>> f.diff(c)
log(x[i]) * x[i]**c
>>> get_indices(f)
({i},{})
>>> get_indices(f.diff(c))
({},{})
```

This is the wrong result, since deriving w.r.t. to c should not change the contraction structure. The derivative `log(x[i]) * x[i]**c` is still a vector, no sum over `i`.

This highlights a deeper problem I keep running into as a physicist when using the tensor module: there seems to be some inconsistency when an index is considered contracted or not. For example,

```python
x[i] * x[i]
```
still considers `i` a free index. I understand this choice, but what if I mean to construct a dot product? Not only is it impossible to define such a dot-product to my knowledge, but it is also not consistent with the derivative example above.

At the time of writing, I do not know if this is a bug with `get_indices`, or actually expected behavior?
