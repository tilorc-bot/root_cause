# 16059: Matmul not working as intended (Works in Numpy)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16059](https://github.com/sympy/sympy/issues/16059) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-02-24 |
| **Updated** | 2022-11-10 |

## Body

Matmul seems to work with numpy

```
A = np.random.randn(3,3,4)
b = np.random.randn(3,4,1)
print np.matmul(A,b)
But Fails with Sympy

```
```
A = Array(Matrix([
	[1,1,1,1,1,1,1,1,1,1,1,1],
	[1,1,1,1,1,1,1,1,1,1,1,1],
	[1,1,1,1,1,1,1,1,1,1,1,1]
	])).reshape(3,3,4)

b = Array(Matrix([
	[1,1,1,1],
	[1,1,1,1],
	[1,1,1,1]
	])).reshape(3,4,1)

MatMul(A,b)

```
Giving an error 'AttributeError: 'ImmutableDenseNDimArray' object has no attribute 'as_base_exp''

Why does this happen?
