# 12495: Matrix: cholesky_solve bug?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12495](https://github.com/sympy/sympy/issues/12495) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2017-04-06 |
| **Updated** | 2019-03-10 |

## Body

Just noticed:

```python
m = Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
b = Matrix([[1], [0], [-1]])
```

```python
In [5]: m.solve_least_squares(b) 
---------------------------------------------------------------------------
TypeError: Matrix must be non-singular.
```

```python
In [6]: m.solve_least_squares(b, method=None) 
Out[6]: 
Matrix([
[ 1],
[-1],
[ 0]])
```

Should output 5 give the same result as output 6?
