# 14118: cse fails when given matrices in a Tuple

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14118](https://github.com/sympy/sympy/issues/14118) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-02-08 |
| **Updated** | 2019-02-26 |

## Body

Originally reported by @stewpend0us [here](https://github.com/bjodah/sympy/pull/2):
```python
>>> x0 = Symbol('x0')
>>> m1, m2 = Matrix([[x, sin(y)],[3, 4]]), Matrix([[sin(y), 2*sin(y)], [sin(y)**2, 7]])
>>> t = Tuple(m1, m2)  # the error only occurs then wrapping these in tuple, e.g. list is fine
>>> cse(t)
...
TypeError: Data type not understood
```
note that this works as expected:
```python
>>> cse(list(t))
⎛                ⎡         ⎡x₀   2⋅x₀⎤⎤⎞
⎜                ⎢⎡x  x₀⎤  ⎢         ⎥⎥⎟
⎜[(x₀, sin(y))], ⎢⎢     ⎥, ⎢  2      ⎥⎥⎟
⎝                ⎣⎣3  4 ⎦  ⎣x₀    7  ⎦⎦⎠
```
