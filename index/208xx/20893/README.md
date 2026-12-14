# 20893: Force lambdify not to return tf.Variable 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20893](https://github.com/sympy/sympy/issues/20893) |
| **State** | open |
| **Labels** | `printing.tensorflow`, `utilities.lambdify` |
| **Opened** | 2021-02-01 |
| **Updated** | 2023-11-29 |

## Body

I would like to generate a tensorflow function by using `lambdify`. A simple code is given in the following.

```python
import inspect
import tensorflow as tf
from sympy import Matrix, MatrixSymbol, lambdify, cos

x = MatrixSymbol('x', 2, 1)

A = Matrix([[cos(x[0]), x[0]*x[1]],
            [1., 2*x[1]]])

func = lambdify(x, A, 'tensorflow')

print(inspect.getsource(func))

a = tf.ones((2, 1))
b = func(a)

print(b)
```

But the generated function returns `tf.Variable`.

```python
def _lambdifygenerated(x):
    return (Variable([[cos(x[0, 0]), x[0, 0]*x[1, 0]], [1.0, 2*x[1, 0]]]))

<tf.Variable 'Variable:0' shape=(2, 2) dtype=float32, numpy=
array([[0.5403023, 1.       ],
       [1.       , 2.       ]], dtype=float32)>
```

How do I let sympy know that `x` is fixed, so that it returns `tf.Tensor`?

I tried to look at the source code of printing, and found this line [https://github.com/sympy/sympy/blob/master/sympy/printing/tensorflow.py#L172]() which is 

```python
    def _print_MatrixBase(self, expr):
        tensorflow_f = "tensorflow.Variable" if expr.free_symbols else "tensorflow.constant"
        data = "["+", ".join(["["+", ".join([self._print(j) for j in i])+"]" for i in expr.tolist()])+"]"
        return "%s(%s)" % (
            self._module_format(tensorflow_f),
            data,
        )
```

Seems like I have to remove the `free_symbols` from `A` or `x`. But how to do that??
