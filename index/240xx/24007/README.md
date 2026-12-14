# 24007: Should linear indexing of Array behave like Matrix?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24007](https://github.com/sympy/sympy/issues/24007) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2022-09-02 |
| **Updated** | 2022-10-15 |

## Body

Suppose `M` is a Matrix (Mutable or Immutable).  Is it intended that `M[0]` is the same as `M[0, 0]`?.  That is loop over linear indexing of a Matrix visits the entries in some order (column-major, row-major is not important for the question).


Example:
```
>>> M = Matrix(2, 3, range(10, 16))
>>> M[0]
10
>>> M[0,0]
10
>>> M[1]
11
>>> M[0, 1]
11
```


### *update**

~~I found no mention of this [in the docs](https://docs.sympy.org/latest/modules/matrices/matrices.html) so I suppose it might be unsupported (?)~~
*gah* it was right there under Basic Manipulation!
```
M = Matrix(2, 3, [1, 2, 3, 4, 5, 6])
M[4]
5
```


### background

I notice that `Array` does NOT behave like this (while porting code viz https://docs.sympy.org/latest/explanation/active-deprecations.html#deprecated-non-expr-in-matrix), instead it gives you the 0th row, the 1st row etc.  I'm wondering which behaviour is intended... 

### going forward

If not intended, maybe we should raise exception on linear index of Matrix?
