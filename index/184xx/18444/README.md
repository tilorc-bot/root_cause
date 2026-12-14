# 18444: TensorProduct(only immutable matrices) doesn't get evaluated.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18444](https://github.com/sympy/sympy/issues/18444) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2020-01-24 |
| **Updated** | 2026-01-20 |

## Body

https://github.com/sympy/sympy/issues/10734 was raised which is partly resolved. The remaining part is the evaluation of `TensorProduct` when all immutable matrices are given as input. https://github.com/sympy/sympy/pull/10735 can be referenced for fixing the issue.
See the example below,
```python
>>> M = eye(2).as_immutable()
>>> N = eye(2).as_immutable()
>>> MN = TensorProduct(M, N)
>>> MN
⎡1  0⎤  ⎡1  0⎤
⎢    ⎥⨂ ⎢    ⎥
⎣0  1⎦  ⎣0  1⎦
>>> MN
Matrix([
[1, 0, 0, 0],
[0, 1, 0, 0],
[0, 0, 1, 0],
[0, 0, 0, 1]]) # expected output
```
