# 16813: exponential of MatrixSymbol only has very limited working operator set(undocumented)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16813](https://github.com/sympy/sympy/issues/16813) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2019-05-12 |
| **Updated** | 2021-11-20 |

## Body

A few examples in live.sympy.org with sympy 1.4:

    A = MatrixSymbol('A', 2, 2)
    B = MatrixSymbol('B', 2, 2)
    exp(A)*B

leads to:

```
[...]
File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/matrices/expressions/matexpr.py", line 117, in __rmul__ return MatMul(other, self).doit()
File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/matrices/expressions/matmul.py", line 43, in __new__ factor, matrices = obj.as_coeff_matrices()
File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/matrices/expressions/matmul.py", line 93, in as_coeff_matrices raise 
NotImplementedError("noncommutative scalars in MatMul are not supported.") 
NotImplementedError: noncommutative scalars in MatMul are not supported.`
```

Trace(exp(A))

```
Traceback (most recent call last):
File "<string>", line 4, in <module>
File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/matrices/expressions/trace.py", line 28, in __new__ raise TypeError("input to Trace, %s, is not a matrix" % str(mat))
TypeError: input to Trace, exp(A), is not a matrix
```
