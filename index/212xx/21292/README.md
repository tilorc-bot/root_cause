# 21292: Comparison of matrices and arrays

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21292](https://github.com/sympy/sympy/issues/21292) |
| **State** | open |
| **Labels** | `matrices`, `tensor` |
| **Opened** | 2021-04-11 |
| **Updated** | 2021-04-11 |

## Body

Should the operator `==` return `True` when comparing a matrix and an array object of the same dimensions and elements?

Currently, it's behaving like:
```python
In [2]: M = eye(3)

In [3]: A = Array(M)

In [4]: M == A

In [5]: A == M
Out[5]: False

In [6]: A
Out[6]:
⎡1  0  0⎤
⎢       ⎥
⎢0  1  0⎥
⎢       ⎥
⎣0  0  1⎦

In [7]: M
Out[7]:
⎡1  0  0⎤
⎢       ⎥
⎢0  1  0⎥
⎢       ⎥
⎣0  0  1⎦
```
