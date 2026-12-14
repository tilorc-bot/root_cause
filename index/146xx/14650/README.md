# 14650: lambdify with tensorflow: NameError: name 'ImmutableDenseMatrix' is not defined

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14650](https://github.com/sympy/sympy/issues/14650) |
| **State** | open |
| **Labels** | `printing.tensorflow`, `utilities.lambdify` |
| **Opened** | 2018-04-20 |
| **Updated** | 2018-11-11 |

## Body

I'm trying to convert a sympy-Matrix/Vector expression to tensorflow. My minimal code example below doesn't work for me, is this a usage problem or bug?
```
tf 1.4.1
sympy 1.1.1
```
```
import tensorflow as tf
from sympy import *

# create list of symbols vector
x_dim = 2
xl = []
for d in range(x_dim):
    xl.append(Symbol('x{}'.format(d)))
print (xl)
### out: [x0, x1]

# create symbolic vector
x = Matrix(xl)
print(x)
### out: Matrix([[x0], [x1]])

# create vector function
h = Matrix([sin(2*x[0]), x[0], x[1], (3*x[0])**2])
print (h)
### out: Matrix([[sin(2*x0)], [x0], [x1], [9*x0**2]])

# numpy lambdify works
func = lambdify(x, h, 'numpy')
print (func)
### out: <function <lambda> at 0x7fcc7c29e488>
print (func(1.0, 3.0))
### out: [[0.90929743]
[1.        ]
[3.        ]
[9.        ]]

# tensorflow lambdify doesn't
tf_func = lambdify(x, h, 'tensorflow')
print (tf_func)
### out: <function <lambda> at 0x7fcc7c2631e0>
result = tf_func(tf.constant(1.0), tf.constant(3.0))
### >>> Exception, see below
print (result)
sess = tf.Session()
sess.run(result) # compute result
```
Exception:
```
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
<ipython-input-5-2f7de293b630> in <module>()
      1 tf_func = lambdify(x, h, 'tensorflow')
      2 print (tf_func)
----> 3 result = tf_func(tf.constant(1.0), tf.constant(3.0))
      4 print (result)
      5 sess = tf.Session()

/volume/USERSTORE/ried_sa/software/common/conda3/envs/tf/lib/python3.6/site-packages/tensorflow/__init__.py in <lambda>(_Dummy_23, _Dummy_24)

NameError: name 'ImmutableDenseMatrix' is not defined
```
